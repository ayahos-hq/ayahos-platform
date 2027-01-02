"""Exercise the actual CLI in isolated synthetic repositories and toolchains."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "docs/release-candidates/hq-candidate-20270102.json"


class SiteCandidateLaneTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.site, self.platform, self.store, self.bin, self.cache = [
            self.root / name for name in ("site", "platform", "store", "bin", "cache")]
        for path in (self.site, self.platform, self.store, self.bin, self.cache):
            path.mkdir()
        for path in (self.site, self.platform):
            subprocess.run(["git", "init", "-q", str(path)], check=True)
        (self.site / ".gitignore").write_text("apps/site/out/\n")
        (self.site / "package.json").write_text(json.dumps({"packageManager": "pnpm@12.15.0"}))
        self.site_sha = self.commit(self.site)
        self.platform_pin = self.commit(self.platform)
        self.manifest = json.loads((ROOT / MANIFEST).read_text())
        self.manifest["components"]["ayahos-site"]["git_sha"] = self.site_sha
        self.manifest["components"]["ayahos-platform"]["git_sha"] = self.platform_pin
        script = self.platform / "scripts/octopus/verify-site-candidate.py"
        script.parent.mkdir(parents=True)
        shutil.copy(ROOT / "scripts/octopus/verify-site-candidate.py", script)
        shutil.copy(ROOT / "scripts/verify-release-manifest.py", script.parent.parent)
        self.script = script
        (self.platform / MANIFEST).parent.mkdir(parents=True)
        self.write_manifest()
        self.tool("node", 'echo v24.1.0')
        self.pnpm_tool("12.15.0")
        self.output = self.root / "out"

    def pnpm_tool(self, version):
        self.tool("pnpm", """
case "$1" in
  --version) echo VERSION ;;
  install) test "$2" = --offline && test "$3" = --frozen-lockfile && test -z "${CLOUDFLARE_API_TOKEN:-}" ;;
  migration:verify|lint:site|type-check:site|test:site) test -z "${CF_PAGES_BRANCH:-}" && test -z "${AYAHOS_DEPLOYMENT_PLATFORM:-}" ;;
  build:site) test "$CF_PAGES_BRANCH" = candidate-verification && test "$AYAHOS_DEPLOYMENT_PLATFORM" = cloudflare-pages && test -n "$CF_PAGES_COMMIT_SHA"; mkdir -p apps/site/out; echo html > apps/site/out/index.html ;;
  --filter) test "$CF_PAGES_BRANCH" = candidate-verification && test "$AYAHOS_DEPLOYMENT_PLATFORM" = cloudflare-pages; for arg in "$@"; do final="$arg"; done; echo functions > "$final" ;;
  *) exit 1 ;;
esac
""".replace("VERSION", version))

    def set_site_pin(self, value):
        (self.site / "package.json").write_text(json.dumps({"packageManager": value}))
        self.site_sha = self.commit(self.site)
        self.manifest["components"]["ayahos-site"]["git_sha"] = self.site_sha
        self.write_manifest()

    def commit(self, path):
        subprocess.run(["git", "-C", str(path), "add", "."], check=True)
        subprocess.run(["git", "-C", str(path), "-c", "user.name=Test",
                        "-c", "user.email=test@example.invalid", "commit",
                        "--allow-empty", "-qm", "fixture"], check=True)
        return subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"],
                                       text=True).strip()

    def write_manifest(self):
        (self.platform / MANIFEST).write_text(json.dumps(self.manifest))
        self.platform_sha = self.commit(self.platform)

    def tool(self, name, body):
        path = self.bin / name
        path.write_text("#!/bin/sh\nset -eu\n" + body + "\n")
        path.chmod(0o755)

    def invoke(self, **overrides):
        args = {"site": self.site, "output": self.output, "store": self.store,
                "platform-sha": self.platform_sha, "manifest": MANIFEST,
                "metadata-cache": self.cache}
        args.update(overrides)
        command = [sys.executable, str(self.script)]
        for key, value in args.items():
            command += ["--" + key, str(value)]
        env = dict(os.environ, PATH=str(self.bin) + os.pathsep + os.environ["PATH"],
                   CLOUDFLARE_API_TOKEN="must-not-be-forwarded")
        return subprocess.run(command, env=env, capture_output=True, text=True)

    def assert_failed(self, **kwargs):
        result = self.invoke(**kwargs)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertFalse(self.output.exists())
        self.assertNotIn("must-not-be-forwarded", result.stderr)

    def test_actual_subprocess_receipt(self):
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        receipt = json.loads((self.output / "receipt.json").read_text())
        self.assertFalse(receipt["release_approved"])
        self.assertEqual(receipt["site_sha"], self.site_sha)
        self.assertEqual(receipt["platform_sha"], self.platform_sha)
        self.assertEqual(receipt["preview_acceptance"], "pending")
        self.assertEqual(receipt["pnpm_version"], "12.15.0")
        records = receipt["files"]
        canonical = (json.dumps(records, sort_keys=True, separators=(",", ":")) + "\n").encode()
        self.assertEqual(receipt["artifact_inventory_sha256"], hashlib.sha256(canonical).hexdigest())
        self.assertEqual({r["path"] for r in records}, {"static/index.html", "functions.js"})
        for record in records:
            self.assertEqual(record["sha256"], hashlib.sha256(
                (self.output / record["path"]).read_bytes()).hexdigest())

    def test_exact_upgraded_pnpm_pin(self):
        self.set_site_pin("pnpm@12.22.0")
        self.pnpm_tool("12.22.0")
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        receipt = json.loads((self.output / "receipt.json").read_text())
        self.assertEqual(receipt["pnpm_version"], "12.22.0")
        self.assertEqual(receipt["site_sha"], self.site_sha)
        self.assertFalse(receipt["release_approved"])

    def test_actual_pnpm_version_mismatch(self):
        self.set_site_pin("pnpm@12.22.0")
        self.assert_failed()

    def test_nonexact_or_unsupported_pnpm_pins(self):
        for pin in ("pnpm@^12.22.0", "pnpm@12.x", "pnpm@12.22.0+sha512.invalid",
                    "pnpm@https://registry.npmjs.org/pnpm", "npm@12.22.0",
                    "pnpm@13.0.0", "pnpm@12.022.0", None):
            with self.subTest(pin=pin):
                self.set_site_pin(pin)
                self.assert_failed()

    def test_duplicate_project_manager_pin(self):
        (self.site / "package.json").write_text(
            '{"packageManager":"pnpm@12.15.0","packageManager":"pnpm@12.22.0"}')
        self.site_sha = self.commit(self.site)
        self.manifest["components"]["ayahos-site"]["git_sha"] = self.site_sha
        self.write_manifest()
        self.assert_failed()

    def test_dirty_site(self):
        (self.site / "unexpected").write_text("x")
        self.assert_failed()

    def test_wrong_site_sha(self):
        self.commit(self.site)
        self.assert_failed()

    def test_wrong_platform_sha(self):
        self.assert_failed(**{"platform-sha": "0" * 40})

    def test_dirty_manifest(self):
        (self.platform / MANIFEST).write_text("{}")
        self.assert_failed()

    def test_duplicate_manifest_key(self):
        (self.platform / MANIFEST).write_text('{"schema_version":1,"schema_version":1}')
        self.platform_sha = self.commit(self.platform)
        self.assert_failed()

    def test_digest_mismatch(self):
        self.manifest["components"]["ayahos-site"]["artifact_sha256"] = "0" * 64
        self.write_manifest()
        self.assert_failed()

    def test_missing_artifact(self):
        self.tool("pnpm", 'if test "$1" = --version; then echo 12.15.0; fi')
        self.assert_failed()

    def test_missing_command(self):
        self.tool("pnpm", 'exit 127')
        self.assert_failed()

    def test_invalid_path(self):
        self.assert_failed(manifest="release-manifest.json")

    def test_wrong_node(self):
        self.tool("node", "echo v22.0.0")
        self.assert_failed()

    def test_preexisting_output(self):
        self.output.mkdir()
        result = self.invoke()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(self.output.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
