"""Contract: the ayahos-rails Octopus lane stays wired and fail-closed."""
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OCL = (ROOT / ".octopus" / "deployment_process.ocl").read_text()
VARIABLES = (ROOT / ".octopus" / "variables.ocl").read_text()
SCRIPT = ROOT / "scripts" / "octopus" / "verify-ayahos-rails.sh"


class OctopusRailsLaneTests(unittest.TestCase):
    def test_step_is_required_and_pinned_to_ruby_4_0_10(self):
        self.assertIn('step "hq-rails-verification"', OCL)
        step = OCL.split('step "hq-rails-verification"', 1)[1]
        self.assertIn("is_required = true", step)
        self.assertIn("scripts/octopus/verify-ayahos-rails.sh", step)
        self.assertIn('image = "ruby:4.0.10-slim"', step)
        self.assertIn('environments = ["development"]', step)

    def test_variables_are_prompts_without_committed_secrets(self):
        self.assertIn('variable "AYAHOS_RAILS_WORKLOADS_SHA"', VARIABLES)
        # Sensitive token lives server-side in the Octopus database only
        # (same pattern as DD_API_KEY); it must not be declared in git,
        # where a String prompt would shadow the sensitive value.
        self.assertNotIn('variable "HQ_GIT_READ_TOKEN"', VARIABLES)

    def test_script_is_executable_and_fail_closed(self):
        self.assertTrue(SCRIPT.stat().st_mode & 0o111)
        body = SCRIPT.read_text()
        self.assertIn("set -euo pipefail", body)
        self.assertIn("bin/ci", body)
        self.assertIn("HQ_GIT_READ_TOKEN is unset", body)
        self.assertNotIn("##octopus[", body)
        # Read-only deploy-key path: pinned GitHub host key, strict checking.
        self.assertIn("PRIVATE KEY", body)
        self.assertIn("StrictHostKeyChecking=yes", body)
        self.assertIn("git@github.com:ayahos-hq/ayahos-workloads.git", body)

    def test_bad_digest_argument_is_rejected(self):
        result = subprocess.run(
            ["bash", str(SCRIPT), "not-a-digest"], cwd=ROOT, text=True, capture_output=True
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Invalid Octopus source digest", result.stderr)

    def test_bad_workloads_sha_is_rejected(self):
        result = subprocess.run(
            ["bash", str(SCRIPT)],
            cwd=ROOT,
            text=True,
            capture_output=True,
            env={"PATH": "/usr/bin:/bin", "AYAHOS_RAILS_WORKLOADS_SHA": "main"},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("full 40-hex", result.stderr)


if __name__ == "__main__":
    unittest.main()
