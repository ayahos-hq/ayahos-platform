#!/usr/bin/env python3
"""Build a pinned Site candidate locally; never grant release authority."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
SHA = re.compile(r"[0-9a-f]{40}")
DIGEST = re.compile(r"[0-9a-f]{64}")
# This lane uses the pnpm 12 metadata cache format. Other majors need review.
PNPM_PIN = re.compile(r"pnpm@(12\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*))")
STEPS = (
    ("migration:verify",), ("lint:site",), ("type-check:site",),
    ("test:site",), ("build:site",),
    ("--filter", "@ayahos/site", "exec", "wrangler", "pages", "functions",
     "build", "--compatibility-date", "2026-10-01", "--compatibility-flags",
     "nodejs_compat", "--compatibility-flags", "enable_request_signal",
     "--outfile"),
)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate manifest object key")
        result[key] = value
    return result


def digest_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


class StageError(ValueError):
    """Only fixed labels, never subprocess stderr or candidate-supplied values."""


def run(command, cwd, env, *, capture=False):
    try:
        result = subprocess.run(command, cwd=cwd, env=env, check=True,
                                timeout=240, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
    except (OSError, subprocess.SubprocessError) as exc:
        if command[0] == "git":
            stage = "Git source verification"
        elif command[0] == "node":
            stage = "Node version"
        elif command[0] == "pnpm":
            stage = {"--version": "pnpm version", "install": "offline install",
                     "--filter": "Pages Functions build"}.get(command[1], command[1])
        else:
            stage = "candidate manifest verification"
        raise StageError(f"{stage}: {type(exc).__name__}") from None
    return result.stdout if capture else None


def git(path, env, *args):
    return run(["git", *args], path, env, capture=True)


def clean_sha(path, env):
    if not path.is_dir() or path.resolve() != path:
        raise ValueError("source must be a real repository directory")
    if Path(git(path, env, "rev-parse", "--show-toplevel").decode().strip()) != path:
        raise ValueError("source must be an exact Git working-tree root")
    if git(path, env, "status", "--porcelain=v1", "--untracked-files=all"):
        raise ValueError("dirty or untracked source")
    return git(path, env, "rev-parse", "HEAD").decode().strip()


def inventory(root):
    records = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise ValueError("artifact contains an unsupported file type")
        if path.is_file():
            records.append({"path": path.relative_to(root).as_posix(),
                            "sha256": digest_file(path), "size": path.stat().st_size})
    # An exact, canonical inventory identifies the built tree, not provider deployment.
    data = (json.dumps(records, sort_keys=True, separators=(",", ":")) + "\n").encode()
    return records, hashlib.sha256(data).hexdigest()


def verify(args):
    site, output, store = (Path(x).absolute() for x in (args.site, args.output, args.store))
    mirror_mode = args.dependency_mode == "mirror"
    if mirror_mode:
        if args.metadata_cache or not args.mirror_snapshot or not args.mirror_manifest_sha256:
            raise ValueError("mirror mode requires only a reviewed mirror snapshot and digest")
        cache = Path(args.mirror_snapshot).absolute()
        from site_metadata_mirror import load_snapshot, network_proof, serve_snapshot
        proof = network_proof(bring_up=True)
    else:
        if not args.metadata_cache or args.mirror_snapshot or args.mirror_manifest_sha256:
            raise ValueError("offline mode requires only the offline metadata cache")
        cache = Path(args.metadata_cache).absolute()
    if output.exists() or output.is_symlink() or not output.parent.is_dir():
        raise ValueError("output must be new, with an existing parent")
    if output.resolve() != output or any(output.is_relative_to(p) for p in (ROOT, site, store, cache)):
        raise ValueError("output must be outside source repos and dependency store")
    if not store.is_dir() or store.resolve() != store:
        raise ValueError("offline dependency store is missing or not a real directory")
    if not cache.is_dir() or cache.resolve() != cache:
        raise ValueError("package metadata cache is missing or not a real directory")
    if not SHA.fullmatch(args.platform_sha):
        raise ValueError("invalid expected Platform SHA")
    manifest = Path(args.manifest)
    if (manifest.parent != Path("docs/release-candidates") or
            manifest.suffix != ".json" or not (ROOT / manifest).is_file()):
        raise ValueError("manifest must be a committed release candidate path")
    # Do not forward credentials, runtime keys, proxy settings, Git configuration,
    # or developer home. The dedicated worker must additionally disable egress.
    with tempfile.TemporaryDirectory(prefix=".site-candidate-", dir=output.parent) as tmp:
        temp = Path(tmp)
        home = temp / "home"
        home.mkdir()
        # pnpm 12 verifies supply-chain policy from its local metadata mirror.
        # Retain the policy; copy the dedicated trusted cache, not the user home.
        if not mirror_mode:
            inventory(cache)
            shutil.copytree(cache, home / ".cache/pnpm/v12", symlinks=False)
        env = {"PATH": os.environ.get("PATH", os.defpath), "HOME": str(home),
               "CI": "true", "NEXT_TELEMETRY_DISABLED": "1",
               "WRANGLER_SEND_METRICS": "false", "GIT_CONFIG_NOSYSTEM": "1",
               "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_NO_REPLACE_OBJECTS": "1",
               "GIT_TERMINAL_PROMPT": "0", "npm_config_offline": "true"}
        if clean_sha(ROOT, env) != args.platform_sha:
            raise ValueError("Platform HEAD differs from expected SHA")
        data = (ROOT / manifest).read_bytes()
        if data != git(ROOT, env, "show", f"HEAD:{manifest.as_posix()}"):
            raise ValueError("manifest differs from committed bytes")
        candidate = json.loads(data, object_pairs_hook=unique_object)
        # Reuse the existing five-component manifest contract rather than invent a schema.
        run([sys.executable, str(ROOT / "scripts/verify-release-manifest.py"),
             "--manifest", str(ROOT / manifest)], ROOT, env)
        pin = candidate["components"]["ayahos-site"]
        sha = pin["git_sha"]
        if not SHA.fullmatch(sha) or clean_sha(site, env) != sha:
            raise ValueError("Site HEAD differs from exact candidate pin")
        platform_pin = candidate["components"]["ayahos-platform"]["git_sha"]
        git(ROOT, env, "merge-base", "--is-ancestor", platform_pin, args.platform_sha)
        # Fresh local clone excludes all ignored/cache/build files from input source.
        checkout = temp / "site"
        run(["git", "-c", "core.hooksPath=/dev/null", "clone", "--no-local",
             "--no-checkout", "--", str(site), str(checkout)], temp, env)
        git(checkout, env, "-c", "core.hooksPath=/dev/null", "checkout", "--detach", sha)
        if clean_sha(checkout, env) != sha:
            raise ValueError("fresh Site checkout identity mismatch")
        if run(["node", "--version"], checkout, env, capture=True).decode().strip().split(".")[0] != "v24":
            raise ValueError("Node 24 is required")
        package = json.loads(git(checkout, env, "show", "HEAD:package.json"),
                             object_pairs_hook=unique_object)
        manager = package.get("packageManager")
        pin_match = PNPM_PIN.fullmatch(manager) if isinstance(manager, str) else None
        if pin_match is None:
            raise ValueError("Site packageManager must be an exact supported pnpm 12 pin")
        pnpm_version = pin_match.group(1)
        if run(["pnpm", "--version"], checkout, env, capture=True).decode().strip() != pnpm_version:
            raise ValueError("pnpm version differs from committed Site pin")
        # Unit tests use the same credential-free, local runtime as Site CI.
        # Preview identity is only a build-time input, not a runtime environment
        # for tests that deliberately exercise production and preview separately.
        build_env = {**env, "CF_PAGES_COMMIT_SHA": sha,
                     "CF_PAGES_BRANCH": "candidate-verification",
                     "AYAHOS_DEPLOYMENT_PLATFORM": "cloudflare-pages"}
        artifact = temp / "artifact"
        artifact.mkdir()
        if mirror_mode:
            lock = git(checkout, env, "show", "HEAD:pnpm-lock.yaml")
            routes = load_snapshot(cache, args.mirror_manifest_sha256, lock, sha, pnpm_version)
            with serve_snapshot(cache, routes) as (registry, stats):
                install_env = {**env, "npm_config_offline": "false", "npm_config_registry": registry}
                result = run(["pnpm", "install", "--registry", registry, "--frozen-lockfile",
                              "--no-trust-lockfile", "--store-dir", str(store)],
                             checkout, install_env, capture=True)
                if (stats["rejected"] or not stats["packuments"] or
                        b"Lockfile passes supply-chain policies" not in result):
                    raise ValueError("mirror did not complete trusted supply-chain verification")
            if network_proof() != proof:
                raise ValueError("mirror network isolation changed")
        else:
            run(["pnpm", "install", "--offline", "--frozen-lockfile", "--store-dir", str(store)],
                checkout, env)
        for step in STEPS:
            step_env = build_env if step[0] in ("build:site", "--filter") else env
            run(["pnpm", *step, *([str(artifact / "functions.js")] if step[-1] == "--outfile" else [])], checkout, step_env)
        if clean_sha(checkout, env) != sha:
            raise ValueError("build modified tracked source")
        export = checkout / "apps/site/out"
        # Reject symlinks before copying so a build cannot include outside files.
        if export.is_symlink() or not export.is_dir():
            raise ValueError("missing static export directory")
        inventory(export)
        if not (export / "index.html").is_file() or not (export / "index.html").stat().st_size:
            raise ValueError("missing static export")
        functions = artifact / "functions.js"
        if functions.is_symlink() or not functions.is_file() or not functions.stat().st_size:
            raise ValueError("missing Pages Functions build")
        shutil.copytree(export, artifact / "static")
        files, digest = inventory(artifact)
        expected = pin["artifact_sha256"]
        if expected is not None and (not DIGEST.fullmatch(expected) or expected != digest):
            raise ValueError("candidate artifact digest mismatch")
        receipt = {"schema_version": 1, "release_id": candidate["release_id"],
                   "platform_sha": args.platform_sha, "site_sha": sha,
                   "manifest_sha256": hashlib.sha256(data).hexdigest(),
                   "artifact_inventory_sha256": digest, "files": files,
                   "node_major": 24, "pnpm_version": pnpm_version,
                   "verification": "local-source-build-only",
                   "release_approved": False, "preview_acceptance": "pending",
                   "octopus_release_authorization": "pending",
                   "rollback_rehearsal": "pending"}
        if mirror_mode:
            if network_proof() != proof:
                raise ValueError("mirror network isolation changed")
            receipt.update({"verification": "local-mirror-backed-source-build-only",
                            "mirror_manifest_sha256": args.mirror_manifest_sha256,
                            "network_isolation": proof,
                            "mirror_requests": stats})
        (artifact / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
        artifact.rename(output)
    print("Site candidate source build verified; release approval remains false.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("site", "output", "store", "platform-sha", "manifest"):
        parser.add_argument("--" + name, required=True)
    parser.add_argument("--dependency-mode", choices=("offline", "mirror"), default="offline")
    parser.add_argument("--metadata-cache")
    parser.add_argument("--mirror-snapshot")
    parser.add_argument("--mirror-manifest-sha256")
    try:
        verify(parser.parse_args())
    except StageError as exc:
        print(f"SITE CANDIDATE VERIFICATION FAILED ({exc})", file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError, TypeError, ImportError, subprocess.SubprocessError) as exc:
        # Do not emit subprocess logs, invalid inputs, or configuration values.
        print(f"SITE CANDIDATE VERIFICATION FAILED ({type(exc).__name__})", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
