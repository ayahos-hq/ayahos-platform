"""Contract: the undermind corpus Octopus lane stays wired and fail-closed."""
import os
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OCL = (ROOT / ".octopus" / "deployment_process.ocl").read_text()
RUNBOOK = (ROOT / ".octopus" / "runbooks" / "undermind-corpus-refresh.ocl").read_text()
VERIFY = ROOT / "scripts" / "octopus" / "verify-undermind-corpus.sh"
REFRESH = ROOT / "scripts" / "octopus" / "refresh-undermind-corpus.sh"


class OctopusUndermindCorpusLaneTests(unittest.TestCase):
    def test_step_is_required_development_only(self):
        self.assertIn('step "hq-undermind-corpus-verification"', OCL)
        step = OCL.split('step "hq-undermind-corpus-verification"', 1)[1]
        self.assertIn("is_required = true", step)
        self.assertIn("scripts/octopus/verify-undermind-corpus.sh", step)
        self.assertIn('environments = ["development"]', step)

    def test_verify_script_is_executable_and_fail_closed(self):
        self.assertTrue(VERIFY.stat().st_mode & 0o111)
        body = VERIFY.read_text()
        self.assertIn("set -euo pipefail", body)
        self.assertIn("test_undermind_corpus", body)
        self.assertIn("deploy/undermind-corpus/manifest.json", body)
        self.assertNotIn("##octopus[", body)
        self.assertIn("StrictHostKeyChecking=yes", body)
        # Verification lane must never ingest into production.
        self.assertNotIn("--apply", body)
        self.assertNotIn("DUAL_LINEAGE_RAG_SERVICE_TOKEN", body)

    def test_bad_workloads_sha_is_rejected(self):
        result = subprocess.run(
            ["bash", str(VERIFY)],
            cwd=ROOT,
            text=True,
            capture_output=True,
            env={"PATH": "/usr/bin:/bin", "AYAHOS_RAILS_WORKLOADS_SHA": "main"},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("full 40-hex", result.stderr)

    def test_refresh_runbook_is_fail_closed_without_credentials(self):
        self.assertIn("undermind-corpus-refresh", RUNBOOK)
        self.assertIn("scripts/octopus/refresh-undermind-corpus.sh", RUNBOOK)
        self.assertTrue(REFRESH.stat().st_mode & 0o111)
        env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin")}
        result = subprocess.run(
            ["bash", str(REFRESH)], cwd=ROOT, text=True, capture_output=True, env=env
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not provisioned", result.stderr)


if __name__ == "__main__":
    unittest.main()
