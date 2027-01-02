#!/usr/bin/env bash
# Production Undermind corpus refresh (operator runbook step).
#
# Fail-closed by design: this script does nothing unless every credential
# is provisioned as a sensitive Octopus variable. The RAG service token
# currently lives only in place on the ayahos-rag Fly app; it is never
# extracted into Octopus or git. Provisioning a scoped ingest credential
# here is Fuaad's explicit decision (docs/infrastructure/undermind-corpus.md).
# Until then the operator route is: build the payload locally with
# ayahos-workloads scripts/undermind_corpus_sync.py (dry-run), then apply
# with the token used inside the Fly machine.
#
# Modes (UNDERMIND_CORPUS_MODE): check (default) | dry-run | apply.
set -euo pipefail

fail() { printf 'undermind-corpus refresh: %s\n' "$*" >&2; exit 2; }

octopus_var() {
  if command -v get_octopusvariable >/dev/null 2>&1; then
    get_octopusvariable "$1" 2>/dev/null || true
  fi
}

mode="${UNDERMIND_CORPUS_MODE:-$(octopus_var UNDERMIND_CORPUS_MODE)}"
mode="${mode:-check}"
case "$mode" in check|dry-run|apply) ;; *) fail "UNDERMIND_CORPUS_MODE must be check, dry-run or apply" ;; esac

rag_token="${DUAL_LINEAGE_RAG_SERVICE_TOKEN:-$(octopus_var DUAL_LINEAGE_RAG_SERVICE_TOKEN)}"
git_token="${HQ_GIT_READ_TOKEN:-$(octopus_var HQ_GIT_READ_TOKEN)}"
[[ -n "$rag_token" ]] || fail "DUAL_LINEAGE_RAG_SERVICE_TOKEN not provisioned in Octopus (deliberate gate; see docs/infrastructure/undermind-corpus.md)"
[[ -n "$git_token" ]] || fail "HQ_GIT_READ_TOKEN not provisioned in Octopus"

# Credential present: delegate to the verification lane's clone discipline
# for workloads, then run the pipeline. Source roots for the other
# ayahos-hq repos require their own read credentials; the pipeline
# reports any missing root instead of silently shrinking the corpus.
printf 'undermind-corpus refresh: mode=%s (credentials provisioned)\n' "$mode"
fail "refresh execution path not yet enabled in Octopus; use the operator route in docs/infrastructure/undermind-corpus.md"
