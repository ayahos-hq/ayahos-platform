# AyahOS database restore rehearsal

The canonical recovery runner is `scripts/db/rehearse_recovery.py`. It is a
schema and RLS gate, not a claim that production data has been recovered.

The operator must provision an empty PostgreSQL 17 target on `localhost`,
retrieve the age identity from independent escrow into an owner-only file, and
provide authenticated private-object-storage access through the trusted local
environment. The identity, database URL, provider credentials, and R2
credentials must never be committed, passed as command arguments, or printed.

Prepare the empty target with the existing public schema, pgvector, a local
`auth.uid()` stub and the four NOLOGIN roles listed below. The encrypted
runner checks these prerequisites before restoring. It streams the archive
twice. The first pass authenticates the entire ciphertext and reads the
archive inventory. The second pass restores all entries except the redundant
`CREATE SCHEMA public` in a single transaction. Only numeric entry IDs are
written to an owner-only temporary selection file. No plaintext dump is saved.

Required environment variables:

```text
AYAHOS_DISPOSABLE_RESTORE=1
AYAHOS_RESTORE_PROJECT_REF=<20-character project ref>
AYAHOS_RESTORE_RCLONE_REMOTE=<private-rclone-remote>:<bucket>/<prefix>
AYAHOS_RESTORE_ARCHIVE_NAME=ayahos-<project>-<UTC timestamp>-<short hash>.dump.age
AYAHOS_RESTORE_SHA256=<64 lowercase hex characters>
AYAHOS_RESTORE_AGE_IDENTITY_FILE=<owner-only local path>
AYAHOS_RESTORE_DATABASE_URL=postgresql://<user>:<password>@localhost/ayahos_restore_<name>
```

Run from the repository root:

```text
python scripts/db/rehearse_recovery.py
```

The runner downloads only to a mode-0700 temporary directory, verifies the
encrypted checksum, streams age decryption into `pg_restore`, refuses a
non-local or non-empty target, and checks contiguous migrations plus required
RLS tables. It deletes the temporary ciphertext before exit. A successful
result still requires separate source-versus-restored row-count comparison and
operator sign-off before backup scheduling or recovery alerts are activated.

## HQ logical backup compatibility

The separate offsite logical dump rehearsal uses a disposable PostgreSQL 17
cluster and a public-schema dump. Pre-create pgvector and the NOLOGIN roles
`anon`, `authenticated`, `goblin_runtime` and `ayahos_retention` in the
scratch cluster. Supply the local `auth.uid()` stub required by the policies.
Keep the existing public schema and omit its CREATE SCHEMA entry from the
restore list. Retain every table, policy and data entry. Use a single
transaction with stop-on-error. Compare the archive checksum, selected TOC
entry count and restored totals to the inventory for the same backup.

Validate the restored ledger and row-level security before applying any
candidate migrations to the disposable copy. In HQ Core, migration 23 adds
quota tables, 24 adds agent memory and 25 adds public.conversations with
owner_id and messages_json. The verifier checks the five conversation
policy names, commands and roles. That inventory cannot establish policy
semantics or replace authenticated access tests. Migrations 28 through 30
add the epistemic, action claim and external operation tables. For a newer
schema, review the migration requirements before extending the verifier.

Record the exact backup time, the candidate commit and both schema versions.
Compare existing application table counts before and after the upgrade.
Destroy the disposable cluster after verification. This rehearsal does not
exercise the encrypted R2 transport, its escrow identity or live cutover.
