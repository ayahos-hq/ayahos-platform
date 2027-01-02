from __future__ import annotations

import hashlib
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import rehearse_recovery
from restore_verify import RestoreError, verify_schema


class RestoredSchemaTests(unittest.TestCase):
    BASE = {"dual_lineage_spine_requests", "dual_lineage_spine_events",
            "dual_lineage_spine_events_archive", "ruby_workflow_jobs",
            "rag_documents", "rag_chunks"}
    V23 = BASE | {"dual_lineage_free_quota_accounts", "dual_lineage_free_token_reservations"}
    V24 = V23 | {"dual_lineage_agent_memory"}
    V25 = V24 | {"conversations"}
    V28 = V25 | {"dual_lineage_spine_epistemic_head", "dual_lineage_spine_epistemic_events"}
    V29 = V28 | {"dual_lineage_action_claims"}
    V30 = V29 | {"dual_lineage_external_operations"}

    def verify(self, version, tables, history="t", disabled=()):
        rows = [name + "|t" for name in tables] + [name + "|f" for name in disabled]
        query = mock.Mock(side_effect=[str(version), "\n".join(rows), history])
        return verify_schema(query)

    def test_hq_migration_boundaries(self):
        for version, tables in ((22, self.BASE), (23, self.V23), (24, self.V24),
                                (25, self.V25), (28, self.V28), (29, self.V29), (30, self.V30)):
            with self.subTest(version=version):
                self.assertEqual(self.verify(version, tables), (version, len(tables)))

    def test_missing_or_disabled_protection_fails(self):
        for table in self.V30:
            with self.subTest(table=table), self.assertRaises(RestoreError):
                self.verify(30, self.V30 - {table}, disabled=[table])
        with self.assertRaises(RestoreError):
            self.verify(30, self.V29)

    def test_conversation_policy_and_column_inventory_required(self):
        for result in ("", "f", "error"):
            with self.subTest(result=result), self.assertRaises(RestoreError):
                self.verify(25, self.V25, history=result)

    def test_mixed_history_requires_both_legacy_tables_protected(self):
        with self.assertRaises(RestoreError):
            self.verify(28, self.V28 | {"ayahos_conversations"}, disabled=["ayahos_messages"])
        with self.assertRaises(RestoreError):
            self.verify(28, self.V28 | {"ayahos_messages"})
        self.assertEqual(self.verify(28, self.V28 | {"ayahos_messages", "ayahos_conversations"}),
                         (28, 14))

    def test_bad_or_unreviewed_ledger_fails(self):
        for ledger in (0, 31, "", "30\n30"):
            with self.subTest(ledger=ledger), self.assertRaises(RestoreError):
                self.verify(ledger, self.V30)


class RecoveryContractTest(unittest.TestCase):
    def test_rejects_without_disposable_acknowledgement(self) -> None:
        with self.assertRaises(rehearse_recovery.RehearsalError):
            rehearse_recovery.rehearse({})

    def test_rejects_local_or_traversal_object_sources(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            identity = Path(directory) / "identity.txt"
            identity.write_text("operator escrow placeholder", encoding="utf-8")
            identity.chmod(0o600)
            env = {
                "AYAHOS_DISPOSABLE_RESTORE": "1",
                "AYAHOS_RESTORE_PROJECT_REF": "xgomhbuzawoqnwlzvavx",
                "AYAHOS_RESTORE_ARCHIVE_NAME": "ayahos-xgomhbuzawoqnwlzvavx-20261023T044912Z-a4bfe609.dump.age",
                "AYAHOS_RESTORE_SHA256": hashlib.sha256(b"archive").hexdigest(),
                "AYAHOS_RESTORE_AGE_IDENTITY_FILE": str(identity),
                "AYAHOS_RESTORE_DATABASE_URL": "postgresql://restore@localhost/ayahos_restore_rehearsal01",
            }
            for remote in ("local:/tmp/archive", "private-r2:bucket/../escape"):
                with self.subTest(remote=remote):
                    with self.assertRaises(rehearse_recovery.RehearsalError):
                        rehearse_recovery.rehearse({**env, "AYAHOS_RESTORE_RCLONE_REMOTE": remote})

    def test_missing_remote_does_not_invoke_rclone(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            with self.assertRaises(rehearse_recovery.RehearsalError):
                rehearse_recovery.rehearse({"AYAHOS_DISPOSABLE_RESTORE": "1"})


if __name__ == "__main__":
    unittest.main()
