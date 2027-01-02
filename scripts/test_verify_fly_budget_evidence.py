import datetime as dt
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("verify-fly-budget-evidence.py")
spec = importlib.util.spec_from_file_location("fly_budget_evidence", SCRIPT)
budget = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = budget
spec.loader.exec_module(budget)
NOW = dt.datetime(2027, 1, 2, 6, 0, tzinfo=dt.timezone.utc)


def example(**overrides):
    return {
        "organization": "test-org",
        "source": "authenticated_fly_billing_and_inventory",
        "observed_at": NOW.isoformat(),
        "month": "2027-01",
        "currency": "USD",
        "attested_by_operator": True,
        "inventory_complete": True,
        "invoice_clear": True,
        "accrued_cents": 20,
        "pending_cents": 10,
        "future_resources_cents": 90,
        "reserve_cents": 75,
        **overrides,
    }


class BudgetEvidenceTest(unittest.TestCase):
    def assess(self, snapshot, ceiling=200, now=NOW, organization="test-org"):
        return budget.evaluate(snapshot, organization=organization,
                               ceiling_cents=ceiling, now=now)

    def test_exact_sum_and_headroom(self):
        result = self.assess(example())
        self.assertEqual((result.projected_cents, result.headroom_cents), (195, 5))

    def test_zero_requires_every_billable_amount_zero(self):
        snapshot = example(accrued_cents=0, pending_cents=0,
                           future_resources_cents=0, reserve_cents=0)
        self.assertEqual(self.assess(snapshot, ceiling=0).headroom_cents, 0)
        with self.assertRaises(budget.EvidenceError):
            self.assess(dict(snapshot, pending_cents=1), ceiling=0)

    def test_denies_missing_extra_or_unattested_evidence(self):
        missing = example()
        del missing["invoice_clear"]
        for snapshot in (
            missing, example(token="invalid"), example(attested_by_operator=False),
            example(source="unverified"), example(inventory_complete=False),
            example(invoice_clear=False), example(invoice_clear=None),
        ):
            with self.subTest(snapshot=snapshot):
                with self.assertRaises(budget.EvidenceError):
                    self.assess(snapshot)

    def test_rejects_organization_currency_and_month_mismatches(self):
        for snapshot in (
            example(organization="wrong-org"), example(currency="EUR"),
            example(month="2026-12"),
        ):
            with self.assertRaises(budget.EvidenceError):
                self.assess(snapshot)

    def test_denies_stale_future_naive_and_wrong_month_observations(self):
        for stamp in (
            (NOW - dt.timedelta(hours=7)).isoformat(),
            (NOW + dt.timedelta(minutes=6)).isoformat(),
            NOW.replace(tzinfo=None).isoformat(),
            "invalid",
        ):
            with self.assertRaises(budget.EvidenceError):
                self.assess(example(observed_at=stamp))
        first = dt.datetime(2027, 1, 1, 1, tzinfo=dt.timezone.utc)
        with self.assertRaises(budget.EvidenceError):
            self.assess(example(observed_at=(first-dt.timedelta(hours=2)).isoformat()),
                        now=first)

    def test_rejects_negative_bool_fractional_missing_and_overbudget(self):
        for value in (True, -1, 0.5, None, "12"):
            with self.assertRaises(budget.EvidenceError):
                self.assess(example(pending_cents=value))
        with self.assertRaises(budget.EvidenceError):
            self.assess(example(), ceiling=194)

    def test_cli_never_returns_release_or_provider_authority(self):
        now = dt.datetime.now(dt.timezone.utc)
        with tempfile.TemporaryDirectory() as td:
            snapshot = Path(td) / "evidence.json"
            snapshot.write_text(json.dumps(example(
                observed_at=now.isoformat(), month=now.strftime("%Y-%m"))))
            command = [sys.executable, str(SCRIPT), "--snapshot", str(snapshot),
                       "--organization", "test-org", "--ceiling-cents", "200"]
            result = subprocess.run(command, capture_output=True, text=True, check=True)
            outcome = json.loads(result.stdout)
            self.assertEqual(outcome["state"], "operator_evidence_structurally_passed")
            self.assertIs(outcome["release_authority"], False)
            self.assertIs(outcome["provider_hard_cap"], False)
            snapshot.write_text('{"unexpected":"secret-looking-placeholder"}')
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("HOLD", result.stderr)
            self.assertNotIn("secret-looking-placeholder", result.stderr)


    def test_cli_rejects_duplicate_invoice_budget_or_nested_keys_without_echo(self):
        now = dt.datetime.now(dt.timezone.utc)
        normal = example(
            observed_at=now.isoformat(), month=now.strftime("%Y-%m"),
            accrued_cents=0, pending_cents=0, future_resources_cents=0, reserve_cents=0,
        )
        encoded = json.dumps(normal)
        cases = (
            encoded.replace('"invoice_clear": true', '"invoice_clear": false, "invoice_clear": true'),
            encoded.replace('"pending_cents": 0', '"pending_cents": 10000, "pending_cents": 0'),
            encoded.replace('"pending_cents": 0', '"pending_cents": 0, "pending_cents": 0'),
            encoded.replace('"invoice_clear": true', r'"invoice_clear": false, "\u0069nvoice_clear": true'),
            encoded.replace('"pending_cents": 0',
                '"pending_cents": {"private-placeholder": 1, "private-placeholder": 2}'),
        )
        with tempfile.TemporaryDirectory() as td:
            snapshot = Path(td) / "evidence.json"
            command = [sys.executable, str(SCRIPT), "--snapshot", str(snapshot),
                       "--organization", "test-org", "--ceiling-cents", "0"]
            for raw in cases:
                with self.subTest(raw=raw):
                    snapshot.write_text(raw)
                    result = subprocess.run(command, capture_output=True, text=True, check=False)
                    self.assertEqual(result.returncode, 1)
                    self.assertEqual(result.stdout, "")
                    self.assertEqual(result.stderr,
                        "FLY COST EVIDENCE HOLD: duplicate JSON object key\n")
                    self.assertNotIn("private-placeholder", result.stderr)
            snapshot.write_text(encoded)
            result = subprocess.run(command, capture_output=True, text=True, check=True)
            outcome = json.loads(result.stdout)
            self.assertEqual(outcome["projected_cents"], 0)
            self.assertIs(outcome["candidate_bound"], False)
            self.assertIs(outcome["release_authority"], False)


if __name__ == "__main__":
    unittest.main()
