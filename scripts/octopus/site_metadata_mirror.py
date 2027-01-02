"""Verify immutable official npm metadata; serve it only to an isolated worker."""
from __future__ import annotations

import contextlib
import datetime as dt
import hashlib
import http.server
import ipaddress
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import threading
import urllib.parse

REGISTRY = "https://registry.npmjs.org/"
HASH = re.compile(r"[0-9a-f]{64}")
PACKAGE_PIN = re.compile(r"((?:@[a-z0-9._-]+/)?[a-z0-9._-]+)@([0-9][0-9A-Za-z.+-]*)")
ATTEST = "-/npm/v1/attestations/"
MAX_PAYLOAD = 64 * 1024 * 1024


def unique_json(data):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate metadata object key")
            result[key] = value
        return result
    return json.loads(data, object_pairs_hook=unique)


def official_path(url, expected=None):
    u = urllib.parse.urlsplit(url)
    path = urllib.parse.unquote(u.path.lstrip("/"))
    if (u.scheme != "https" or u.netloc != "registry.npmjs.org" or
            u.query or u.fragment or not path or
            (expected is not None and path != expected)):
        raise ValueError("unexpected official metadata origin")
    return path


def timestamp(value):
    parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("metadata timestamp must have timezone")
    return parsed


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def checked_blob(root, kind, record):
    digest = record["sha256"]
    if not HASH.fullmatch(digest) or record["file"] != digest + ".json":
        raise ValueError("invalid mirror blob identity")
    path = root / kind / record["file"]
    if path.is_symlink() or path.resolve() != path or not path.is_file():
        raise ValueError("missing or escaped mirror blob")
    if not 0 < path.stat().st_size <= MAX_PAYLOAD or path.stat().st_size != record["bytes"]:
        raise ValueError("mirror blob size mismatch")
    body = path.read_bytes()
    if sha256(body) != digest:
        raise ValueError("mirror blob digest mismatch")
    return body


def locked_packages(data):
    # Only the explicit mirror lane needs PyYAML; strict offline mode remains stdlib-only.
    import yaml

    class UniqueLoader(yaml.SafeLoader):
        pass

    def mapping(loader, node):
        result = {}
        for key, value in node.value:
            k = loader.construct_object(key)
            if k in result:
                raise ValueError("duplicate lockfile key")
            result[k] = loader.construct_object(value)
        return result

    UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)
    pins = {}
    for doc in yaml.load_all(data, Loader=UniqueLoader):
        for key, entry in doc["packages"].items():
            match = PACKAGE_PIN.fullmatch(key)
            if not match or set(entry["resolution"]) != {"integrity"}:
                raise ValueError("unsupported package lock resolution")
            integrity = entry["resolution"]["integrity"]
            if not isinstance(integrity, str) or not re.fullmatch(r"sha512-[A-Za-z0-9+/]+={0,2}", integrity):
                raise ValueError("invalid npm lock integrity")
            name, version = match.groups()
            if (name, version) in pins:
                raise ValueError("duplicate package lock pin")
            pins[name, version] = integrity
    if not pins:
        raise ValueError("empty package lock")
    return pins


def load_snapshot(root, expected_digest, lock, site_sha, pnpm_version):
    """Validate the reviewed snapshot, complete lock pins and declared attestations."""
    if root.resolve() != root or not root.is_dir():
        raise ValueError("mirror snapshot must be a real directory")
    path = root / "mirror-manifest.json"
    if path.is_symlink() or path.resolve() != path or not path.is_file():
        raise ValueError("missing mirror manifest")
    raw = path.read_bytes()
    if not HASH.fullmatch(expected_digest) or sha256(raw) != expected_digest:
        raise ValueError("reviewed mirror manifest digest mismatch")
    m = unique_json(raw)
    if (m["schema"] != 1 or m["source_sha"] != site_sha or
        m["lock_sha256"] != sha256(lock) or m["pnpm_version"] != pnpm_version or
        m["node_major"] != 24 or m["official_registry"] != REGISTRY or m["failures"]):
        raise ValueError("mirror snapshot identity or preparation failure")
    pins = locked_packages(lock)
    observed, routes, declared = {}, {}, {}
    for record in m["packages"]:
        name = record["name"]
        if name in routes:
            raise ValueError("duplicate packument route")
        official_path(record["origin"], name)
        acquired = timestamp(record["retrieved_at"])
        package = unique_json(checked_blob(root, "packuments", record))
        if package["name"] != name or not record["versions"]:
            raise ValueError("wrong or empty package metadata")
        routes[name] = ("packuments", record)
        for claim in record["versions"]:
            version = claim["version"]
            key = name, version
            if key in observed or key not in pins or claim["integrity"] != pins[key]:
                raise ValueError("mirror lock pin mismatch")
            dist = package["versions"][version]["dist"]
            published = package["time"][version]
            if (dist["integrity"] != pins[key] or dist["tarball"] != claim["tarball"] or
                    published != claim["published_at"] or timestamp(published) > acquired):
                raise ValueError("metadata integrity or publication timestamp mismatch")
            official_path(dist["tarball"])
            observed[key] = claim["integrity"]
            if dist.get("attestations"):
                target = ATTEST + name + "@" + version
                official_path(dist["attestations"]["url"], target)
                declared[target] = dist["attestations"]["provenance"]["predicateType"]
    if observed != pins:
        raise ValueError("incomplete mirror package pins")
    found = set()
    for record in m["attestations"]:
        path = record["path"]
        if path not in declared or path in found or record["http_status"] != 200:
            raise ValueError("missing, unknown, duplicate or failed attestation")
        official_path(record["origin"], path)
        timestamp(record["retrieved_at"])
        response = unique_json(checked_blob(root, "attestations", record))
        if not any(a.get("predicateType") == declared[path] and a.get("bundle")
                   for a in response["attestations"]):
            raise ValueError("declared attestation response missing bundle")
        routes[path] = ("attestations", record)
        found.add(path)
    if found != set(declared):
        raise ValueError("incomplete declared attestation set")
    return routes


def network_proof(*, bring_up=False):
    """Require Linux unprivileged-user network namespace with only local loopback."""
    namespace = os.readlink("/proc/self/ns/net")
    user_namespace = os.readlink("/proc/self/ns/user")
    mappings = [line.split() for line in Path("/proc/self/uid_map").read_text().splitlines()]
    if len(mappings) != 1 or mappings[0][0] != "0" or mappings[0][2] != "1":
        raise ValueError("mirror requires a dedicated single-ID user namespace")
    if [name for _, name in socket.if_nameindex()] != ["lo"]:
        raise ValueError("external network interface present")
    def ip(*args):
        return json.loads(subprocess.check_output(
            ["ip", "-j", *args], text=True, timeout=10, stderr=subprocess.DEVNULL))
    # Confirm no external routes before enabling loopback, and again afterward.
    def check_routes():
        for family in ("-4", "-6"):
            for route in ip(family, "route", "show", "table", "all"):
                if (route.get("dev") != "lo" or
                    route.get("type") not in ("local", "broadcast") or
                    not ipaddress.ip_network(route["dst"], strict=False).is_loopback):
                    raise ValueError("non-loopback network route present")
    check_routes()
    if bring_up:
        subprocess.run(["ip", "link", "set", "lo", "up"], check=True, timeout=10,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    check_routes()
    links = ip("addr", "show")
    if len(links) != 1 or links[0]["ifname"] != "lo" or "UP" not in links[0]["flags"]:
        raise ValueError("isolated loopback not up")
    addresses = [a["local"] for a in links[0].get("addr_info", [])]
    if "127.0.0.1" not in addresses or not all(ipaddress.ip_address(a).is_loopback for a in addresses):
        raise ValueError("non-loopback address present")
    return {"network_namespace": namespace, "user_namespace": user_namespace,
            "interfaces": ["lo"], "external_routes": False}


@contextlib.contextmanager
def serve_snapshot(root, routes):
    """Only verified exact read-only routes; any unknown request fails the run."""
    stats = {"packuments": 0, "attestations": 0, "rejected": 0}
    lock = threading.Lock()

    class Handler(http.server.BaseHTTPRequestHandler):
        def reject(self):
            with lock:
                stats["rejected"] += 1
            self.send_error(500, "unverified mirror request")

        def do_GET(self):
            u = urllib.parse.urlsplit(self.path)
            name = urllib.parse.unquote(u.path.lstrip("/"))
            if (u.scheme or u.netloc or u.query or u.fragment or
                self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}" or
                name not in routes):
                return self.reject()
            kind, record = routes[name]
            try:
                body = checked_blob(root, kind, record)
            except (OSError, ValueError):
                return self.reject()
            with lock:
                stats[kind] += 1
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            self.reject()

        def do_HEAD(self):
            self.reject()

        def log_message(self, *_args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/", stats
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
