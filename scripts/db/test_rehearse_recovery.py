from __future__ import annotations

import hashlib
import io
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import rehearse_recovery
from restore_verify import RestoreError, _restore_ids, verify_schema


class RestoreSelectionTests(unittest.TestCase):
    def test_skips_only_existing_public_schema_and_retains_toc_order(self):
        toc = (
            b"; Archive created by pg_dump\n\n"
            b"5; 2615 2200 SCHEMA - public pg_database_owner\n"
            b"4076; 0 0 COMMENT - SCHEMA public pg_database_owner\n"
            b"6; 2615 2201 SCHEMA - public_extra admin\n"
            b"87; 1259 19364 TABLE public conversations admin\n"
            b"321; 0 19364 TABLE DATA public conversations admin\n"
            b"333; 3256 19876 POLICY public conversations conversations_select_own admin\n"
            b"335; 0 19364 ROW SECURITY public conversations admin\n"
        )
        self.assertEqual(_restore_ids(toc), b"4076;\n6;\n87;\n321;\n333;\n335;\n")

    def test_archive_without_schema_entry_keeps_every_id(self):
        self.assertEqual(_restore_ids(b"57; 1259 88 TABLE public sample owner\n"), b"57;\n")

    def test_refuses_malformed_duplicate_or_empty_selection(self):
        public = b"5; 2615 2200 SCHEMA - public pg_database_owner\n"
        for toc in (b"", public, public + public, b"unexpected output\n"):
            with self.subTest(toc=toc), self.assertRaises(RestoreError):
                _restore_ids(toc)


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
    def test_cli_reports_sanitized_restore_failure_without_traceback(self):
        with mock.patch.object(rehearse_recovery, "rehearse", side_effect=RestoreError("restore refused")), \
                mock.patch("sys.stderr", new_callable=io.StringIO) as err:
            self.assertEqual(rehearse_recovery.main(), 1)
            self.assertEqual(err.getvalue(), "AyahOS backup rehearsal: restore refused\n")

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
