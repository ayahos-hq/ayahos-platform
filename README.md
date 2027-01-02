# AyahOS Platform — provisional source extraction

**Status: public by owner decision, provisional source extraction, not deployed and not production authority.** This repository is a staging home for CI/CD orchestration, Octopus project definitions, deployment templates, release checks and infrastructure records. Do not connect Octopus, GitHub webhooks, Cloudflare or any production service to this repo until the migration gates are complete. Treat all repository contents as public; secrets belong exclusively in managed secret stores.

## Pinned import

- Original: `fuaadabdullah/AyahOS_Dual_Lineage` at `a7ef41fe1ec6a680bc734a5d54890fb13972d3a3`.
- **61 source blobs** copied exactly with original executable modes under `.octopus/`, `deploy/`, `scripts/ci/`, `docs/infrastructure/`; LICENSE and NOTICE carried over.
- Source file identities and Git modes are recorded in `SOURCE-PROVENANCE.json`.
- This snapshot **retains legacy monorepo-relative script paths and service references**; it is not a deployable multi-repo pipeline.
- Existing Cloudflare Pages and Vercel rollback remain unchanged; Overmind/Undermind/Spine authority stays in the source backend.

## Live operations amendment — November 20, 2026

The suspended legacy Render `oracle-cloud-control-mcp` service was physically deleted after owner authorization and verified absent from the Render API and CLI. [Read the deletion and preservation evidence](LIVE-RENDER-RETIREMENT-2026-11-20.md). The pinned deployment inventory under `deploy/` is a **historical extraction**, not an authoritative current Render account inventory; keep its recorded Git blobs immutable. The two independent Oracle node `/health` surfaces remained HTTP 200 after deletion, but do not replace the former MCP API.

## Live operations amendment — November 21, 2026

The deployed `ayahos-hq-verification-bridge` Worker cron was changed from every minute to every 2 minutes (`*/2 * * * *`) through the Cloudflare API and verified by read-back. Each reconcile tick makes one KV list call, so the per-minute cron burned 1,440 lists/day against the free 1,000/day cap and stalled `octopus/hq-operator-verified` outcome posts until the daily reset. The production cron exists only on the deployed Worker; the committed HQ config stays cron-free by design. [Read the full record, including the legacy-config deploy trap](docs/verification-bridge-cron.md).

## Live operations amendment — November 22, 2026

Owner decision on issue #47: the `octopus/hq-operator-verified` commit status is **candidate-scoped**. It attests the five-repository HQ release candidate and the Octopus machinery, not the source integrity of the platform PR head it is posted on — a 2026-11-21 probe PR with deliberately broken provenance still received an Octopus success while GitHub `verify` correctly failed and blocked the merge. PR-head integrity is gated by the required GitHub `verify` check; the Octopus status is not a required context and must not be treated as a merge gate. [Read the full record and the revisit condition](docs/verification-bridge-scope.md).

## Safe independent checks

From this repository:
```sh
python3 scripts/verify-platform.py
node --test deploy/octopus-github-bridge/test/worker.test.js
find scripts/ci -type f -name '*.sh' -exec bash -n '{}' \;
```
These inspect source identity, CI topology and the webhook bridge's local mocked behavior. They do **not** create Octopus releases, connect to GitHub status APIs, deploy containers, load secrets, test PostgreSQL, or certify the source's complete eight-lane Octopus runtime. That remains a separate authenticated integration/release gate.

The upstream `deploy/octopus-github-bridge/wrangler.jsonc` still targets the original monorepo; **do not run `wrangler deploy` from here.** Even if documentation describes an existing deployed Worker, that refers to an earlier service configuration, not deployment from this new repository.

## Live bridge ownership (checked 2026-10-23)

The existing endpoint is `https://ayahos-octopus-github-bridge.fuaadabdullah.workers.dev`.
Its live `GITHUB_REPOSITORY` is `fuaadabdullah/AyahOS_Dual_Lineage`; its Octopus project
`AyahOS` sources that monorepo and deploys to `Development`. The Worker has encrypted
`OCTOPUS_API_KEY` and `GITHUB_WEBHOOK_SECRET` bindings. After rotating the webhook secret,
pings from both the monorepo and `ayahos-hq/ayahos-platform` returned HTTP 200. A ping proves
webhook delivery, **not** that a push was accepted or a release ran. HQ pushes are currently
ignored by the shared Worker, and no HQ Octopus release or passing `octopus/verify` status
was established. The copied bridge README is pinned source evidence, not current HQ operating
instructions.

Do not repoint or redeploy the shared Worker for HQ: doing so would interrupt the monorepo
release path. HQ needs a separate Octopus project connected to this repository, checks that
fetch exact manifest-pinned component SHAs rather than assuming a monorepo checkout, and a
separate Worker with its own KV and scoped credentials. Sealed credentials cannot be copied
out of the existing Worker; provision new values directly in the new secret store. Until
those gates pass, the existing endpoint's `/status/<sha>` is not HQ release evidence. Review
exact-SHA results manually before merge or cutover; no enforced HQ required-check gate has
been demonstrated.

## Operator-only three-way drift evidence (no new CI credential)

The four HQ sibling repos are private. Do not add a broad persistent Actions
token merely to audit them. With an existing authenticated `gh` operator login,
run from this repository:

```sh
python3 -m unittest discover -s scripts -p 'test_audit_repo_drift.py' -v
python3 scripts/audit-repo-drift.py --auth gh --output drift-report.json
python3 scripts/audit-repo-drift.py --auth gh --enforce
```

The `--auth gh` option uses the operator's existing GitHub CLI identity and
does not accept or print credentials. CI tests the read-only client with mocks,
not private repository reads. A nonzero exit blocks source promotion, and zero
only establishes the scanned Git tree state, **never** Octopus/live release
acceptance. Do not commit generated private-repository path reports to the public
platform repo.

## Fly organization cost evidence (operator-only, non-deployable)

The historical Fly budget-guard branches carried an October price table and an
optional executable deploy wrapper. Neither is current release authority.
Recover only the offline admission evidence check, with no credentials, live
requests, machine changes, price assumptions, or deployment path.

The private JSON snapshot must be independently filled from authenticated Fly
billing **and complete organization resource inventory**, using current provider
pricing for the proposed change and all existing resources. Never commit it.
The required schema is: `organization`, `source` (exact value
`authenticated_fly_billing_and_inventory`), timezone-aware `observed_at`
(UTC calendar month, at most six hours old), `month` (YYYY-MM), `currency`
(USD), `attested_by_operator`, `inventory_complete`, and `invoice_clear`
(all must be true after direct verification); nonnegative integer USD cent
fields `accrued_cents` (billed current month), `pending_cents`
(unbilled current month), `future_resources_cents` (all future organization
costs, including the proposed change), and `reserve_cents` (uncertainty cushion).
Avoid double-counting current charges. If any projection is unknown, invoice
clearance cannot be verified, or any cost component is unavailable, HOLD.

```sh
python3 -m unittest discover -s scripts -p 'test_verify_fly_budget_evidence.py' -v
python3 scripts/verify-fly-budget-evidence.py --snapshot /private/fly-cost-evidence.json \
  --organization APPROVED_ORG --ceiling-cents APPROVED_CEILING_CENTS
```

The ceiling is explicit; pass zero only when the approved policy is no spend.
Duplicate JSON object keys at any depth are contradictory evidence and HOLD,
even when they contain the same value. A structural pass is organization-only,
not cryptographically bound to a specific candidate (`candidate_bound: false`);
the operator must independently verify that the snapshot covers the proposed
change. It is neither independent authentication of the evidence nor a
provider-enforced budget cap or release approval. The tool cannot deploy, retry
billing, change provider settings, or override Octopus or owner authorization.

## Immutable HQ candidate source assembly (non-deployable)

After resolving a platform release candidate SHA (the **full** 40-character commit
containing the exact `release-manifest.json`), an authorized operator can stage the
five *private* repositories into a **new** temporary workspace using their existing
`gh auth login` identity. No long-lived GitHub token or extra cloud runtime is
created:

```sh
python3 scripts/assemble-hq-workspace.py \
  --manifest release-manifest.json \
  --platform-head FULL_PLATFORM_COMMIT_SHA \
  --workspace /tmp/ayahos-hq-candidate
```

Choose an unused workspace path. The script refuses to overwrite anything, clones
each exact component SHA detached, checks actual `HEAD` and tracked/untracked state,
and verifies that the pinned platform manifest matches the supplied file byte-for-byte.
A partial failure deletes its own staging tree. An atomic completed directory contains
`CANDIDATE-SOURCE-EVIDENCE.json`, which is **source identity evidence only**; it
never claims that release packages have been built, nor that Octopus, database restore,
authenticated chat or rollback checks have passed. Do not put private source reports
in this public repository. This is preparation for an independent HQ Octopus project,
**not** permission to repoint the existing production bridge or deploy.

## Cross-repo PostgreSQL 16 + Ruby RAG contract (not yet attested)

The original monorepo's `apps/rag-ruby/test/migrated_schema_test.rb`
uses `../../api/src/dual_lineage/db/migrations`, which does not exist within
the separate HQ Workloads checkout. Never skip that test or silently substitute
SQLite. The verified overlay copies the small Ruby test source and links the
**exact pinned HQ Core migration directory** without modifying either Git tree:

```sh
python3 scripts/prepare-hq-rag-overlay.py \
  --manifest release-manifest.json \
  --workspace /tmp/ayahos-hq-candidate \
  --output /tmp/ayahos-hq-rag-overlay
```

On an explicitly **disposable, loopback-only PostgreSQL 16 + pgvector** Octopus
verification worker, install pinned Ruby dependencies one job at a time and
run **all** RAG tests against the Core v23 schema:

```sh
# Values below are illustrative TEST-ONLY local credentials, never production.
export TEST_DATABASE_URL='postgresql://ayahos_ci:octopus_ephemeral_test_only@127.0.0.1:5432/ayahos_ci'
export CI_TEST_DATABASE_IS_DISPOSABLE=1 RAG_REQUIRE_PGVECTOR=1
source scripts/ci/test_database_guard.sh
require_test_database rag
psql "$TEST_DATABASE_URL" -v ON_ERROR_STOP=1 -tAc \
  "SELECT count(*) FROM pg_extension WHERE extname='vector'" | grep -qx 1
cd /tmp/ayahos-hq-rag-overlay/apps/rag-ruby
bundle config set path vendor/bundle
bundle install --jobs 1 --retry 1
bundle exec rake test
```

Do not count the gate as passed if there are skipped schema/vector tests, if
the database is not disposable, or if Ruby cannot use the linked HQ Core SQL.
Set small PG shared buffers and serial native-gem installation on memory-bound
workers; investigate exit code 137, never waive it. The overlay evidence is
**candidate-only**, not a passing pgvector result.

For **Octopus Cloud**, create a *separate* `AyahOS HQ Verification` project
and configure its GitHub App connection to exactly the five approved
`ayahos-hq` repositories under Deploy > Manage > GitHub Connections. Octopus
GitHub connections can authenticate additional Git resources without a new PAT;
pin Git resources to the release manifest's immutable revisions. Keep the
existing `AyahOS` monorepo project and its Worker bridge unchanged. The HQ
project itself still needs authenticated dashboard access and real execution:
this repository does **not** claim it exists or has passed.

See `MIGRATION-GATES.md` and master [migration issue #243](https://github.com/fuaadabdullah/AyahOS_Dual_Lineage/issues/243).
