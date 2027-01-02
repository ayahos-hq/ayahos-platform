"""Site mirror evidence and actual read-only HTTP request regressions."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/octopus"))
import site_metadata_mirror as mirror

SHA = "a" * 40
LOCK = b"packages:\n  'test-package@1.2.3':\n    resolution: {integrity: sha512-YQ==}\n"
STAMP = "2026-01-01T00:00:00Z"
ATTEST = mirror.ATTEST + "test-package@1.2.3"
PREDICATE = "https://slsa.dev/provenance/v1"


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        # Exercising snapshot validation and HTTP does not add PyYAML to the
        # mandatory HQ offline worker. The actual lock parser is tested below
        # on dedicated workers with the reviewed dependency.
        parser = mock.patch.object(mirror, "locked_packages", return_value={("test-package", "1.2.3"): "sha512-YQ=="})
        parser.start(); self.addCleanup(parser.stop)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "packuments").mkdir()
        (self.root / "attestations").mkdir()
        self.package = {"name": "test-package", "versions": {"1.2.3": {"dist": {
            "integrity": "sha512-YQ==", "tarball": mirror.REGISTRY + "test-package/-/test-package-1.2.3.tgz",
            "attestations": {"url": mirror.REGISTRY + ATTEST, "provenance": {"predicateType": PREDICATE}}
        }}}, "time": {"1.2.3": STAMP}}
        self.attestation = {"attestations": [{"predicateType": PREDICATE, "bundle": {"proof": "fixture"}}]}
        self.p = {"name": "test-package", "origin": mirror.REGISTRY + "test-package",
                  "retrieved_at": "2026-02-01T00:00:00Z", "versions": [{"version": "1.2.3",
                  "integrity": "sha512-YQ==", "published_at": STAMP,
                  "tarball": self.package["versions"]["1.2.3"]["dist"]["tarball"]}]}
        self.a = {"path": ATTEST, "origin": mirror.REGISTRY + ATTEST, "http_status": 200,
                  "retrieved_at": "2026-02-01T00:00:00Z"}
        self.blob("packuments", self.p, self.package)
        self.blob("attestations", self.a, self.attestation)
        self.m = {"schema": 1, "source_sha": SHA, "lock_sha256": mirror.sha256(LOCK),
                  "pnpm_version": "12.15.0", "node_major": 24, "official_registry": mirror.REGISTRY,
                  "packages": [self.p], "attestations": [self.a], "failures": []}

    def blob(self, kind, record, payload):
        raw = json.dumps(payload).encode()
        digest = hashlib.sha256(raw).hexdigest()
        record.update(sha256=digest, file=digest+".json", bytes=len(raw))
        (self.root / kind / record["file"]).write_bytes(raw)

    def load(self, **kwargs):
        raw = json.dumps(self.m).encode()
        (self.root / "mirror-manifest.json").write_bytes(raw)
        args = {"root": self.root, "expected_digest": mirror.sha256(raw), "lock": LOCK,
                "site_sha": SHA, "pnpm_version": "12.15.0"}
        args.update(kwargs)
        return mirror.load_snapshot(**args)

    def test_snapshot_and_actual_http(self):
        routes = self.load()
        self.assertEqual(set(routes), {"test-package", ATTEST})
        with mirror.serve_snapshot(self.root, routes) as (url, stats):
            self.assertEqual(json.load(urllib.request.urlopen(url+"test-package")), self.package)
            self.assertEqual(json.load(urllib.request.urlopen(url+ATTEST)), self.attestation)
            with self.assertRaises(urllib.error.HTTPError):
                urllib.request.urlopen(url+"unknown")
        self.assertEqual(stats, {"packuments": 1, "attestations": 1, "rejected": 1})

    def test_wrong_reviewed_digest(self):
        with self.assertRaises(ValueError): self.load(expected_digest="0"*64)

    def test_wrong_lock(self):
        with self.assertRaises(ValueError): self.load(lock=LOCK+b" ")

    def test_wrong_site_or_pnpm_pin(self):
        with self.assertRaises(ValueError): self.load(site_sha="b"*40)
        with self.assertRaises(ValueError): self.load(pnpm_version="12.22.0")

    def test_wrong_origin(self):
        self.p["origin"] = "https://example.invalid/test-package"
        with self.assertRaises(ValueError): self.load()

    def test_wrong_payload_digest(self):
        (self.root/"packuments"/self.p["file"]).write_bytes(b"{}")
        with self.assertRaises(ValueError): self.load()

    def test_missing_declared_attestation(self):
        self.m["attestations"] = []
        with self.assertRaises(ValueError): self.load()

    def test_unknown_or_false_404_attestation(self):
        self.a["path"] = mirror.ATTEST+"different@1.2.3"
        with self.assertRaises(ValueError): self.load()
        self.a["path"] = ATTEST; self.a["http_status"] = 404
        with self.assertRaises(ValueError): self.load()

    def test_wrong_integrity_or_publication(self):
        self.p["versions"][0]["integrity"] = "sha512-Yg=="
        with self.assertRaises(ValueError): self.load()
        self.p["versions"][0]["integrity"] = "sha512-YQ=="
        self.p["versions"][0]["published_at"] = "2026-02-01T00:00:00Z"
        with self.assertRaises(ValueError): self.load()

    def test_missing_pin(self):
        self.m["packages"] = []
        with self.assertRaises(ValueError): self.load()

    def test_serving_tampered_blob_fails_closed(self):
        routes = self.load()
        (self.root/"attestations"/self.a["file"]).write_bytes(b"{}")
        with mirror.serve_snapshot(self.root, routes) as (url, stats):
            with self.assertRaises(urllib.error.HTTPError):
                urllib.request.urlopen(url+ATTEST)
        self.assertEqual(stats["rejected"], 1)


class LockParserTests(unittest.TestCase):
    def test_parser_or_missing_dependency_fails_closed(self):
        if importlib.util.find_spec("yaml") is None:
            with self.assertRaises(ImportError):
                mirror.locked_packages(LOCK)
            return
        self.assertEqual(mirror.locked_packages(LOCK), {("test-package", "1.2.3"): "sha512-YQ=="})
        with self.assertRaises(ValueError):
            mirror.locked_packages(LOCK + LOCK)
        with self.assertRaises(ValueError):
            mirror.locked_packages(LOCK.replace(b"integrity", b"tarball"))


class NetworkTests(unittest.TestCase):
    @mock.patch.object(mirror.Path, "read_text", return_value="0 1000 1\n")
    @mock.patch.object(mirror.os, "readlink", return_value="net:[123]")
    @mock.patch.object(mirror.socket, "if_nameindex", return_value=[(1, "lo"), (2, "eth0")])
    def test_external_adapter_rejected(self, *_):
        with self.assertRaises(ValueError): mirror.network_proof()

    @mock.patch.object(mirror.Path, "read_text", return_value="0 0 4294967295\n")
    @mock.patch.object(mirror.os, "readlink", return_value="net:[123]")
    def test_nonisolated_namespace_rejected(self, *_):
        with self.assertRaises(ValueError): mirror.network_proof()

    @mock.patch.object(mirror.Path, "read_text", return_value="0 1000 1\n")
    @mock.patch.object(mirror.os, "readlink", return_value="net:[123]")
    @mock.patch.object(mirror.socket, "if_nameindex", return_value=[(1, "lo")])
    @mock.patch.object(mirror.subprocess, "check_output",
                       return_value='[{"dst":"default","dev":"lo","type":"unicast"}]')
    def test_default_route_rejected(self, *_):
        with self.assertRaises(ValueError): mirror.network_proof()


if __name__ == "__main__":
    unittest.main()
