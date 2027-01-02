# Undermind RAG corpus infrastructure

The Undermind corpus is the advisory critic's retrieval memory: real
ayahos-hq documents, embedded with all-MiniLM-L6-v2 (384d), served by
`ayahos-rag` under `/undermind/v1/*` behind bearer auth and Postgres RLS
(`app.corpus='undermind'`, ADR 0002 in ayahos-workloads). Confidence
threshold 0.30. Python Core remains the sole deterministic authority;
this corpus only supplies background notes to the critic.

## Pieces

| Piece | Where |
|---|---|
| Manifest (smart subset, taxonomy, probes) | ayahos-workloads `deploy/undermind-corpus/manifest.json` |
| Sync/check pipeline | ayahos-workloads `scripts/undermind_corpus_sync.py` |
| Runbook (commands, alerts, rollback) | ayahos-workloads `docs/operations/undermind-corpus.md` |
| Development verification lane | this repo, step `hq-undermind-corpus-verification` |
| Production refresh runbook | this repo, `.octopus/runbooks/undermind-corpus-refresh.ocl` |
| Query embedder | ayahos-core `minilm-onnx` backend (quantized ONNX, in-process) |

## Smart-subset rule

Quality over quantity (Fuaad, 2027-01-02: "only if smart"). A document
earns a manifest slot only if it improves Undermind challenge/retrieval:
policy/governance, architecture decisions, security, ops/runbooks,
RAG/control, deployment/Octopus, observability, failure modes.
Excluded: stale evidence matrices, generated files, boilerplate,
marketing, low-signal READMEs, duplicated migration-gate copies.
Caps: at most 80 documents, at most 64 KB per document, dedupe by
content hash, secret-pattern scan fails the document. Every entry
carries a category and a one-line rationale. Expansion is accepted
only if probe precision holds: relevant probes cited, irrelevant
probes abstain, before vs after.

## Refresh automation and the credential gate

Development verification is automated: the Octopus lane clones
ayahos-workloads at the shared pin, runs the pipeline unit tests, and
validates the manifest. No production access, no token.

Production refresh is an operator runbook, fail-closed. The RAG
service token lives in place on the `ayahos-rag` Fly app and is never
extracted into Octopus, git, or chat. The runbook step therefore
refuses to run until Fuaad explicitly approves provisioning a scoped
ingest credential as a sensitive Octopus variable
(`DUAL_LINEAGE_RAG_SERVICE_TOKEN`) plus read access to the source
repos. Until that decision, refresh runs through the operator route:
pipeline dry-run locally, payload applied with the token used inside
the Fly machine, then `--check` probes. Cadence: weekly, and after
any manifest or ADR/policy change. Freshness alert threshold: corpus
`latest_updated_at` older than 14 days.

## Observability

`scripts/undermind_corpus_sync.py --check` is the health contract:
stats reachable, documents == manifest count, embedded == indexed ==
chunks, freshness within 14 days, relevant probes cited, irrelevant
probes abstain. Nonzero exit on any breach; JSON report for evidence.
Core runtime status surfaces `undermind_rag_enabled` and
`undermind_rag_embedding_backend`. There is deliberately no Datadog
monitor yet: corpus stats are not emitted as metrics, and a monitor
on a nonexistent metric would be fake coverage. Wiring a stats metric
into the existing Datadog lane is the follow-up if alerting beyond
the check script is wanted.

## Rollback

- Bad refresh: re-run sync from the previous manifest commit
  (upsert by source + prune restores the prior set), or delete the
  offending documents via `DELETE /undermind/v1/documents/:id`.
- Full disable: unset `DUAL_LINEAGE_UNDERMIND_RAG_ENABLED` on
  ayahos-rag and ayahos-control-api (rolling restart; corpus data and
  RLS remain intact).
- Query embedder: set `DUAL_LINEAGE_UNDERMIND_RAG_EMBEDDING_BACKEND=none`
  on Core; retrieval degrades to lexical, vectors stay stored.
