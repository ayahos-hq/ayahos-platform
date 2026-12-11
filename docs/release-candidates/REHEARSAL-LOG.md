# Release rehearsal log

Durable record of rollback and database-restore rehearsals for the AyahOS HQ
release lane. The release manifest (`release-manifest.json`) stays fail-closed
by design; this log is where rehearsal evidence lives. Append an entry for
every rehearsal, pass or fail.

## 2026-12-11 — Rollback rehearsal (core, Production) — PASS after two fixes

Goal: prove production can roll back to the previous Octopus release and
return, through the normal lane (provenance, preflight, AI approval,
attestation, Fly canary).

- Attempt 1 (Deployments-854): FAILED at AI approval. Root cause: the
  release approver rejected any SHA that was not the current main head, so
  redeploying a previous release was impossible. Production untouched.
  Fix: approver rollback mode — requested SHA must be a strict ancestor of
  main with required checks green on that SHA; fresh preflight and AI
  verdict still required; evidence records `mode: rollback`
  (ayahos-release-approver PR #6, tests 13/13).
- Attempt 2 (Deployments-857): FAILED at attestation verification —
  `policy_version rejected`. Root cause: existing Octopus release
  snapshots pin `HQ_CORE_APPROVER_POLICY_VERSION=2026-11-22.1` exactly;
  the approver had been bumped to 2026-12-10.1. Fix: restore compat pin
  (ayahos-release-approver PR #7). Boundary: bump policy_version only
  together with the core `.octopus-fly` pin, and rollback targets are
  releases whose snapshots carry a pin the approver still emits.
- Attempt 3 (Deployments-858): SUCCESS. Production 0.0.21 (`f3eb242`) ->
  0.0.20 (`34a22c6`), verified live via `/v1/runtime/status` build_sha.
- Restore (Deployments-859): SUCCESS. Production back to 0.0.21
  (`f3eb242`), verified live, health OK.

Rollback procedure (proven): Octopus portal -> AyahOS HQ Core Fly Release ->
deploy existing previous release to Production -> verify served build_sha ->
deploy current release -> verify again. ~2.5 min per leg.

## 2026-12-11 — Database restore rehearsal (Supabase -> scratch PG17) — PASS

Goal: prove the production database (Supabase `supabase-copper-island`,
PG17.11, Free plan — **no provider backups, no PITR**) can be dumped and
restored. Logical dump is the backup mechanism.

- Access: read-only role `ayahos_backup` (LOGIN, read-only transactions,
  SELECT on public schema). Connection string held only on the operator
  desktop (`C:\Users\Admin\ayahos-backup-conn.txt`, ACL-restricted); never
  in git or chat.
- Dump: `pg_dump --schema=public --no-owner --no-privileges -Fc` ->
  2,264,947 bytes, ~4s, no warnings.
- Restore: scratch PG17.11 cluster on the desktop (WSL Ubuntu-24.04),
  `pg_restore` ~1s, one benign error (`schema "public" already exists`).
- Verification, exact match prod vs restored: 26 public tables (identical
  list), 28,247 total rows, `dual_lineage_spine_events` 18,165,
  `rag_chunks` 3, `dual_lineage_schema_migrations` max version 25,
  32 RLS policies, extensions plpgsql + vector 0.8.7.
- Finding (first pass): restoring into vanilla PG17 without pgvector
  pre-created loses `rag_chunks` entirely (vector(1024) column cascades);
  RLS policies fail without Supabase roles (`anon`, `authenticated`,
  `goblin_runtime`) and an `auth.uid()` stub.
  **Runbook requirement: pre-create pgvector + those roles + auth stub
  before `pg_restore`.**
- Cleanup: scratch cluster and dump deleted after verification.

Open follow-up: schedule recurring logical backups (dump + offsite copy +
periodic restore check); tonight proved the mechanism, not a schedule.
