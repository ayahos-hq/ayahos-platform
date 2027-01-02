"""Verify an encrypted app-schema archive only in an empty local disposable DB."""

from __future__ import annotations

from collections.abc import Callable
import hashlib
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit

from postgres_env import isolated_postgres_environment


class RestoreError(RuntimeError):
    """Sanitized restore refusal."""


def target_environment(url: str) -> dict[str, str]:
    try:
        parts = urlsplit(url)
        host = parts.hostname
        port = parts.port or 5432
        database = unquote(parts.path.lstrip("/"))
        user = unquote(parts.username or "")
        password = unquote(parts.password or "")
    except (ValueError, TypeError) as exc:
        raise RestoreError("invalid isolated restore database URL") from exc
    if (
        parts.scheme not in ("postgresql", "postgres")
        or parts.query
        or parts.fragment
        or host not in ("localhost", "127.0.0.1", "::1")
        or port != 5432
        or not re.fullmatch(r"ayahos_restore_[a-z0-9_]{4,48}", database)
        or not user
        or "/" in parts.path.lstrip("/")
    ):
        raise RestoreError("restore target must be an explicitly named localhost disposable database")
    return {
        "PGHOST": host,
        "PGPORT": str(port),
        "PGDATABASE": database,
        "PGUSER": user,
        "PGPASSWORD": password,
        "PGCONNECT_TIMEOUT": "5",
        "PGSSLMODE": "prefer",
    }


def _run(command: list[str], env: dict[str, str]) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(command, env=env, capture_output=True, check=False, timeout=30)


def _restore_ids(toc: bytes) -> bytes:
    """Keep every dump ID except CREATE SCHEMA public on the prepared target."""
    ids = []
    skipped = False
    for line in toc.split(b"\n"):
        if not line.strip() or line.startswith(b";"):
            continue
        match = re.fullmatch(rb"([0-9]+); [0-9]+ [0-9]+ (.+)", line)
        if not match:
            raise RestoreError("unrecognized archive table of contents")
        if re.fullmatch(rb"SCHEMA - public(?: .*)?", match[2]):
            if skipped:
                raise RestoreError("duplicate public schema in archive")
            skipped = True
            continue
        ids.append(match[1] + b";\n")
    if not ids:
        raise RestoreError("empty archive selection")
    return b"".join(ids)


def _stream_archive(
    archive: Path, identity: Path, env: dict[str, str], options: list[str]
) -> bytes:
    with subprocess.Popen(
        ["age", "-d", "-i", str(identity), str(archive)],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    ) as decrypt:
        assert decrypt.stdout is not None
        result = subprocess.run(
            ["pg_restore", *options], env=env, stdin=decrypt.stdout,
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False,
        )
        # --list may stop at the TOC. Drain the remaining bytes so age verifies
        # the final encrypted chunk before any data reaches the target.
        if not result.returncode:
            while decrypt.stdout.read(1024 * 1024):
                pass
        decrypt.stdout.close()
        if result.returncode or decrypt.wait():
            raise RestoreError("isolated restore failed; disposable target requires teardown")
        return result.stdout


def verify_restore(
    archive: Path, expected_checksum: str, identity: Path, target_url: str
) -> dict[str, str | int]:
    if os.environ.get("AYAHOS_DISPOSABLE_RESTORE") != "1":
        raise RestoreError("AYAHOS_DISPOSABLE_RESTORE=1 acknowledgement required")
    env = isolated_postgres_environment(target_environment(target_url))
    if (
        not archive.is_file()
        or archive.is_symlink()
        or not identity.is_file()
        or identity.is_symlink()
        or stat.S_IMODE(identity.stat().st_mode) & 0o077
    ):
        raise RestoreError("archive and encryption identity must be private regular files")
    if not re.fullmatch(r"[0-9a-f]{64}", expected_checksum):
        raise RestoreError("expected encrypted archive checksum required")
    with archive.open("rb") as source:
        actual_checksum = hashlib.file_digest(source, "sha256").hexdigest()
    if actual_checksum != expected_checksum:
        raise RestoreError("encrypted backup checksum mismatch")

    empty = _run(
        [
            "psql",
            "--no-psqlrc",
            "--no-password",
            "-Atc",
            "SELECT count(*) FROM pg_catalog.pg_tables WHERE schemaname = 'public'",
        ],
        env,
    )
    if empty.returncode or empty.stdout.strip() != b"0":
        raise RestoreError("restore target is not empty or not reachable")

    def query(sql: str) -> str:
        result = _run(["psql", "--no-psqlrc", "--no-password", "-Atc", sql], env)
        if result.returncode:
            raise RestoreError("restored schema inspection failed")
        return result.stdout.decode().strip()

    if query("""
        SELECT to_regnamespace('public') IS NOT NULL
           AND to_regprocedure('auth.uid()') IS NOT NULL
           AND EXISTS (SELECT 1 FROM pg_extension WHERE extname = 'vector')
           AND (SELECT count(*) FROM pg_roles WHERE NOT rolcanlogin
                AND rolname IN ('anon','authenticated','goblin_runtime','ayahos_retention')) = 4
    """) != "t":
        raise RestoreError("missing public schema, auth.uid(), pgvector or NOLOGIN restore roles")

    ids = _restore_ids(_stream_archive(archive, identity, env, ["--list"]))
    with tempfile.TemporaryDirectory(prefix="ayahos-restore-") as scratch:
        selection = Path(scratch) / "ids"
        with open(selection, "xb", opener=lambda path, flags: os.open(path, flags, 0o600)) as stream:
            stream.write(ids)
        _stream_archive(archive, identity, env, [
            "--exit-on-error", "--single-transaction", "--no-owner", "--no-acl",
            "--no-password", "--dbname", env["PGDATABASE"], "--use-list", str(selection),
        ])
    versions, critical_rls_tables = verify_schema(query)
    return {
        "status": "isolated_restore_verified",
        "schema_migrations": versions,
        "critical_rls_tables": critical_rls_tables,
        "encrypted_sha256": actual_checksum,
        "target": "local_disposable",
    }


# HQ Core migration numbers are authoritative. A backup can precede the
# candidate, so verify its own ledger before testing the upgrade separately.
RLS_BY_VERSION = {
    1: {"dual_lineage_spine_requests", "dual_lineage_spine_events",
        "dual_lineage_spine_events_archive", "ruby_workflow_jobs", "rag_documents", "rag_chunks"},
    23: {"dual_lineage_free_quota_accounts", "dual_lineage_free_token_reservations"},
    24: {"dual_lineage_agent_memory"},
    25: {"conversations"},
    28: {"dual_lineage_spine_epistemic_head", "dual_lineage_spine_epistemic_events"},
    29: {"dual_lineage_action_claims"},
    30: {"dual_lineage_external_operations"},
}


def verify_schema(query: Callable[[str], str]) -> tuple[int, int]:
    ledger = query("""
        SELECT CASE WHEN count(*) >= 1 AND min(version) = 1
                    AND max(version) = count(*) AND count(DISTINCT version) = count(*)
               THEN count(*) ELSE 0 END
        FROM public.dual_lineage_schema_migrations
    """)
    if not ledger.isdecimal() or not 1 <= int(ledger) <= max(RLS_BY_VERSION):
        raise RestoreError("restored schema migration history is incomplete or unsupported")
    version = int(ledger)
    required = set().union(*(names for n, names in RLS_BY_VERSION.items() if n <= version))
    rows = query("""
        SELECT c.relname, c.relrowsecurity FROM pg_catalog.pg_class c
        JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
        WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
    """).splitlines()
    protected = {row[:-2] for row in rows if row.endswith("|t")}
    # Never ignore an old history table if a mixed archive contains one.
    legacy = {"ayahos_conversations", "ayahos_messages"}
    if any(row.partition("|")[0] in legacy for row in rows):
        required.update(legacy)
    if not required.issubset(protected):
        raise RestoreError("restored critical tables or RLS protection are missing")
    if version >= 25:
        history = query("""
            SELECT
              (SELECT count(*) FROM information_schema.columns
               WHERE table_schema = 'public' AND table_name = 'conversations'
               AND is_nullable = 'NO' AND (column_name, data_type) IN
                 (('owner_id', 'text'), ('messages_json', 'jsonb'))) = 2
            AND
              (SELECT count(*) FROM pg_catalog.pg_policies
               WHERE schemaname = 'public' AND tablename = 'conversations'
               AND (policyname, cmd, roles) IN (
                 ('conversations_deny_anon', 'ALL', ARRAY['anon']::name[]),
                 ('conversations_select_own', 'SELECT', ARRAY['authenticated']::name[]),
                 ('conversations_insert_own', 'INSERT', ARRAY['authenticated']::name[]),
                 ('conversations_update_own', 'UPDATE', ARRAY['authenticated']::name[]),
                 ('conversations_delete_own', 'DELETE', ARRAY['authenticated']::name[])
               )) = 5
        """)
        if history != "t":
            raise RestoreError("restored conversation columns or policy inventory are missing")
    return version, len(required)
