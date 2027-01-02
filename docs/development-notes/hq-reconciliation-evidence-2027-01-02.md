# AyahOS HQ reconciliation evidence — 2027-01-02

Status: source-only / HOLD. No runtime promotion, branch deletion, donor transplant, or production change is authorized by this snapshot.

## Exact source pins

| Repository | Observed main commit |
|---|---|
| ayahos-site | `e422de53666091e7eb903f8eeace5d37a695f8ac` |
| ayahos-core | `0dc6e9ca095f370fa68315601166b4ccecbddf76` |
| ayahos-admin | `394ab00ef3a0c00453a2fcbafc7ba4c417b96688` |
| ayahos-platform | `2b24b9608375d7343cdd65c971cf0a6509e11abc` |
| ayahos-workloads | `f79c62d74e9fadca2b58e2a9aca8b47c93897470` |
| Legacy donor | `97ad888059095ffb123810af57b35b3075306750` |

## Branch inventory

All 91 pre-existing non-main branches, compared with exact pinned main heads. 474 PR records checked. Newly opened remediation PRs #82 (Site) and #197 (Core) are not part of this pre-change snapshot.

- 8 contained in main history; deletion candidate only after owner authorization.
- 2 exact PR-merged changed-path sets match current main objects (including mode/type); preserve unless an owner approves cleanup.
- 6 exact merged PR head SHAs with later changed-path drift; do not revert current main or delete from this evidence alone.
- 75 retained for semantic review, including 5 Core branches with no associated PR and one active Workloads PR.

A GitHub compare file list is relative to the merge base, not a semantic delta against current main. Exact-path match includes object SHA, Git mode and type. Differing paths may contain newer main behavior; branch-only paths may be obsolete, unsafe, or genuinely missing. This is not patch-id equivalence, a transplant authorization, or a completed code review.

| Repository | Branch | Exact head | Ahead/behind | Paths: equal / differing / branch-only / removed | PR disposition | Classification |
|---|---|---|---:|---:|---|---|
| ayahos-site | `chore/ayahos-ayah-brand-20261113` | `91bfe06c48d9b309ca6bdbc424aa2660331f1ea3` | 8/101 | 0/5/0/0 | #36 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `chore/octopus-gemini-org-review-20261023` | `3662ab0021de8513c268a588c07db4b666819652` | 2/112 | 0/0/1/0 | #15 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `ci/pages-deploy-from-hq-20261113` | `2bc678385c41a6f67a16a1738151550314140a7d` | 1/99 | 0/0/1/0 | #38 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `codex/alpha-chat-smoke` | `b4b49da28f3909108ac83c2f2cc181e6d68c14dd` | 7/101 | 3/6/2/0 | #43 closed (other head) | PRESERVE_REVIEW |
| ayahos-site | `codex/site-octopus-lane-20261029` | `a56dabec7a9a1b41ff9b84f3c11351cfd66a8f52` | 1/108 | 0/5/8/0 | #28 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `codex/strict-free-public-current` | `e3a3fefdc5df02386a9fee7f45cbdcd97b493b73` | 3/61 | 0/6/0/0 | #56 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `fix/public-knowledge-citations` | `94990651bcbf7274547eb30c7ee18dbd983392f9` | 0/3 | 0/0/0/0 | #80 merged (exact) | CONTAINED_HISTORY |
| ayahos-site | `fix/ws-transitive-override` | `0f3dc6d8335d8e16b00100a977c1c1f4aa017df7` | 0/1 | 0/0/0/0 | #81 merged (exact) | CONTAINED_HISTORY |
| ayahos-site | `p0/release-admission-runbook` | `f65390952990cf6f745eb9eca6e4fe0014019f86` | 1/110 | 0/0/1/0 | #20 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `p0/site-ci-hygiene` | `b8367db8dfd8423aac48029353173cef9bb8dd70` | 2/109 | 0/4/0/0 | #19 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `p0/site-toolchain-pin` | `41aabe43cfbe0c65557eaf99760e094153776655` | 1/110 | 2/2/0/0 | #18 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `p1/site-citation-guard` | `4a021252e4b8df220897acc2bd259fb83914e814` | 1/110 | 0/3/0/0 | #21 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `p1/site-env-ratelimit-log` | `d15bb7cdb374d0c395b8f995d6278bad0a01eafe` | 2/109 | 0/3/0/0 | #22 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `p1/site-fix-flaky-resilience` | `32b31a191fe004458f8594bcf84b97eba2ff1c47` | 1/109 | 0/3/0/0 | #27 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `p1/site-fly-api-url` | `151282c3c8324bdc45b89689023df722dad3aa94` | 2/110 | 0/5/0/0 | #24 closed (exact) | PRESERVE_REVIEW |
| ayahos-site | `p1/site-functions-compile-gate` | `e7ef9317cc4019a9e740bc89f1d1fb06c4cae194` | 1/110 | 0/2/0/0 | #23 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `audit/core-db-integrity-20261025` | `a0291b45c3df5011bf099dd91ae3d849cff108cc` | 5/456 | 28/34/20/0 | No PR | PRESERVE_REVIEW |
| ayahos-core | `ci/core-deterministic-policy-smoke` | `34708f0e3b150d238069086ada02e8727f0de9c2` | 1/461 | 0/1/0/0 | #3 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `ci/g3-durable-claim-verify-20261108` | `36e2c40b4f5d93e78c5121c1f7fe304ab6b7d9f8` | 17/403 | 0/6/1/0 | #78 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `codex/alpha-fallback-current` | `cd7ec2637bd1fce70b3f569abbeb27c6100207d2` | 2/338 | 0/6/1/0 | No PR | PRESERVE_REVIEW |
| ayahos-core | `feat/agent-plans-list` | `ab667f45bbfbde41f37ebbb2719165ba7a753d6d` | 2/138 | 6/1/0/0 | #174 merged (other head) | PRESERVE_REVIEW |
| ayahos-core | `feat/coder-phase1-execution-guard` | `dd537b8fe0305af4572051ac79f3fcc3a2e16a45` | 15/309 | 1/9/0/0 | #124 merged (other head) | PRESERVE_REVIEW |
| ayahos-core | `feat/devpilot-phase2-submission` | `b4a0d120c4820da55bd97b97937e31d5a64e36c4` | 3/267 | 4/2/0/0 | #130 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `feat/dye-package-replacement` | `b7a27c29712dce37a53397b119c583a0aab7cc6e` | 2/413 | 0/2/10/0 | #45 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `feat/dye-practical-criteria` | `897e1671cf1a9b46bc45a73ec230f7e03512fa6a` | 1/433 | 0/1/0/0 | #27 merged (other head) | PRESERVE_REVIEW |
| ayahos-core | `feat/fly-core-runtime-20261027` | `5f0e986286b4845c924b2443be7ed54c2c6b37ae` | 1/413 | 0/2/2/0 | #47 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `feat/g3-durable-external-operation-registry-20261108` | `5cd7ec0e7958e2f6b843aa2ec7e69f1b5d934a60` | 18/372 | 0/7/5/0 | #84 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `feat/g3-service-attested-command-gate-20261108` | `b6a35dfc230a02daa2c57280825abb815fb40d01` | 29/372 | 0/8/9/0 | #85 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `feat/hq-epistemic-gates-shadow-p3` | `5003ed4009f570d5b899382609f331896d94aa82` | 5/406 | 3/1/0/0 | #65 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `fix/core-g3-durable-claim-refreshed-20261108` | `1c2638f6c020cd74fb67b7f63471e8ebea18eb0f` | 9/372 | 0/6/2/0 | #83 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `fix/core-g3-nonidempotent-replay-20261107` | `36e2c40b4f5d93e78c5121c1f7fe304ab6b7d9f8` | 17/403 | 0/6/1/0 | #75 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `fix/core-g3-postgres-claim-rebased-20261108` | `d3562205d2adbe0bbd48f28b84d831a488fda384` | 26/397 | 0/6/2/0 | #79 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `fix/core-provenance-dashboard-20261027` | `795c00e9d7a8b0ca0b5637699471123b296e9f7e` | 1/413 | 0/2/2/0 | No PR | PRESERVE_REVIEW |
| ayahos-core | `fix/dye-operator-source-attestation-20261024` | `a71bced4e032671cff5c085035a5fe14c7de7351` | 4/437 | 0/2/0/0 | No PR | PRESERVE_REVIEW |
| ayahos-core | `fix/dye-operator-source-provenance-20261024` | `3a36810843aa88c9c62e94444f1a8843480f0b7c` | 3/437 | 0/1/1/0 | #28 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `fix/epistemic-shadow-freshness-57` | `3cc615e1253610dd2195b9910d456d6264bc7723` | 11/372 | 0/4/0/0 | #72 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `fix/observability-evidence-health-20261028` | `048bfa35d6fd7551a34b3cbd365bd9d49fba74ad` | 24/372 | 0/9/2/0 | #49 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `fix/oracle-model-align` | `2fc87050c54fb7ccbcbb6bed23251c403015b393` | 0/3 | 0/0/0/0 | #195 merged (exact) | CONTAINED_HISTORY |
| ayahos-core | `p1/advisory-critical-path-20261026` | `7fca92318a65c25ec60a727a4a8b929bb3d93fa9` | 13/429 | 3/6/0/0 | #35 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `p1/spine-throughput-20261026-current` | `5884ee1183e9cef6ca182fac9e49b55a853b502a` | 4/423 | 0/4/0/0 | #37 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `p1/spine-throughput-20261026` | `e43975d8115685a44342d7e6570390ccd7ba7323` | 5/429 | 0/3/0/0 | #34 closed (exact) | PRESERVE_REVIEW |
| ayahos-core | `wip/local-agent-orchestrator-20261120` | `bcded9902c9386bc8474de75e1306f78aaf8c837` | 3/433 | 10/29/9/0 | No PR | PRESERVE_REVIEW |
| ayahos-admin | `chore/octopus-gemini-org-review-20261023` | `5f0b3e679add1568aba1a2d9ec70fba68304c58d` | 2/138 | 0/0/1/0 | #8 closed (exact) | PRESERVE_REVIEW |
| ayahos-admin | `docs/reconcile-missing-operator-evidence-20270101` | `3414c72ba352a1e30ceb244d75141545464a896f` | 1/1 | 1/0/0/0 | #72 merged (exact) | EXACT_CHANGED_PATHS_MERGED |
| ayahos-admin | `feat/agent-plans` | `5ece430fa3fab9a12aea25124f28d662e555dea3` | 1/33 | 2/3/0/0 | #57 merged (other head) | PRESERVE_REVIEW |
| ayahos-admin | `feat/observability-health-20261028` | `dd254861c69efb278a01edcb3f2a260b04529cc9` | 26/133 | 0/10/3/0 | #19 closed (exact) | PRESERVE_REVIEW |
| ayahos-admin | `fix/auth-matcher-deny-by-default` | `575a9f53c941820e0528fc72dc719cb70e45bbcb` | 1/99 | 0/3/0/0 | #36 closed (exact) | PRESERVE_REVIEW |
| ayahos-admin | `fix/hq-admin-auth-parity-20261024` | `08bc7520e101b9d267a3d8db56063b8c4d631212` | 1/137 | 0/27/6/0 | #11 closed (exact) | PRESERVE_REVIEW |
| ayahos-admin | `fix/release-readiness-auth` | `28ce68a9802b90a7af1c9239d89e335528c34afb` | 4/94 | 0/3/0/0 | #39 closed (exact) | PRESERVE_REVIEW |
| ayahos-admin | `fix/semver-transitive-override` | `7d3f63b8907e2948b001b90dad6e8371a91b9dbe` | 0/2 | 0/0/0/0 | #71 merged (exact) | CONTAINED_HISTORY |
| ayahos-admin | `p0/admin-toolchain-pin` | `5c877b696be96f70f1ed0cf573e47d9c6477a903` | 2/133 | 2/1/0/0 | #16 closed (exact) | PRESERVE_REVIEW |
| ayahos-admin | `p1/admin-fail-closed` | `ae0832b04640e08fd03449d18023fee35695e29d` | 3/133 | 0/11/0/0 | #18 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `chore/monorepo-merge-20261113` | `19579a9b3d53a4bd1b45c7dd18ffb7c3240c7ba2` | 11/39 | 1/30/172/0 | #57 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `chore/octopus-gemini-org-review-20261023` | `62fe6186cacbb1dabe7169409433316c07ba4173` | 6/44 | 0/2/4/0 | #30 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `chore/platform-repin-workloads-update` | `6d9fc65ab10b336abf284d62af02547b9460393d` | 5/39 | 0/1/0/0 | #39 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `chore/rails-workloads-pin-4ff7dc3` | `bbbff8af4099c61191e9dcc85bd4e50c80a64887` | 2/6 | 0/2/0/0 | #96 merged (exact) | EXACT_PR_MERGED_LATER_DRIFT |
| ayahos-platform | `chore/refresh-manifest-pins-20261116` | `182c66310f823ffff7c6bd9eb110c5aa16663fda` | 2/39 | 0/1/0/0 | #58 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `codex/fly-multi-app-guard` | `d028919e19cb0d8a21cf7b9c3412620ce08d1477` | 13/39 | 1/9/16/0 | #60 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `codex/goblinos-migration-platform` | `d54e9589ac1581dadc1ebd07ed3266e1a0ad53d9` | 1/39 | 0/1/2/0 | #48 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `codex/octopus-gaps-20261027` | `bb03185a71066f986e8a65cb70e8281a8fd0214c` | 5/39 | 1/9/5/0 | #42 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `codex/oracle-multimodel-docs` | `fb02c54928eb263d672fb0111ed29ae2d86c9c66` | 3/39 | 0/4/0/0 | #59 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `docs/accuracy-checkpoint-20261025` | `535fa8191209e9b08d9de7bccafee98fe2e089d8` | 3/39 | 0/2/0/0 | #37 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `docs/ayahos-ayah-naming-contract-20261113` | `eeee147db65ec0b2784cabcdacd3754717975a09` | 2/39 | 0/1/1/0 | #54 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `docs/hq-canonical` | `03e61c88efd38b8560288fb7fe7c6712c780787f` | 33/39 | 1/19/11/0 | #50 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `docs/hq-mainline-evidence-baseline-20270101` | `aefb2e46470c26c6daae401a1d5f771e48b62de3` | 3/2 | 1/0/0/0 | #97 merged (exact) | EXACT_CHANGED_PATHS_MERGED |
| ayahos-platform | `docs/observability-live-evidence-20261028` | `4607c33652ba8d96dc4664ed753e88aabee27b0e` | 7/39 | 0/2/1/0 | #45 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `feat/datadog-runbook` | `d394eb3086699fab52243085f1b4dca3db00dbc1` | 1/25 | 1/3/0/0 | #77 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `feat/fly-budget-guard-20261026` | `3625777b640b8e5c503c00820ac75fc2bb2b2224` | 9/39 | 1/9/16/0 | #41 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `feat/fly-five-dollar-budget-20261026` | `24f43c55f5b55507ca73dd1855808d83fc3ed4af` | 2/39 | 0/2/6/0 | #40 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `feat/pinned-hq-artifact-assembly-20261025` | `781d4dd0a7707f15b484b1a1ad3d48393f8881a0` | 48/39 | 0/7/11/0 | #36 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `feature/google-registry-keyless-gateway` | `8cb511e050569c6d620483f43a86c44c9de6b970` | 12/44 | 0/0/6/0 | #17 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `fix/access-reliability-20261025` | `84337c9bb78a36af8087faaf8ac31bd7ae6bca7c` | 23/39 | 1/4/4/0 | #38 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `fix/fly-staging-worker-preview-20261027` | `3ff666f847852ed68a3013fe4244cd8ea05fd259` | 10/39 | 1/9/17/0 | #43 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `fix/hq-verification-bridge-build-47` | `846bf4be28d49338dc2513369ae34cfec510973f` | 12/39 | 0/0/6/0 | #53 closed (exact); #52 closed (other head) | PRESERVE_REVIEW |
| ayahos-platform | `fix/octopus-ocl-comment-syntax` | `33b3848011812deae07eb8d3d26b64ea9487bb2d` | 2/10 | 0/2/0/0 | #92 merged (exact) | EXACT_PR_MERGED_LATER_DRIFT |
| ayahos-platform | `fix/octopus-ocl-remove-comment` | `e5d3c618193c5fd9c428fafd6de7429d531a674b` | 1/9 | 0/2/0/0 | #93 merged (exact) | EXACT_PR_MERGED_LATER_DRIFT |
| ayahos-platform | `fix/octopus-offline-exec-bit` | `141413491756472331ee8e0b200ea61f7eb6e09b` | 1/8 | 1/1/0/0 | #94 merged (exact) | EXACT_PR_MERGED_LATER_DRIFT |
| ayahos-platform | `fix/octopus-rails-full-ruby-image` | `104dcfd43fe977b787c6941d2f927025a24753ad` | 1/7 | 2/1/0/0 | #95 merged (exact) | EXACT_PR_MERGED_LATER_DRIFT |
| ayahos-platform | `fix/oracle-model-align` | `04382d697858f23eba102b7834edd25330fa6d0c` | 2/5 | 8/1/0/0 | #98 merged (exact) | EXACT_PR_MERGED_LATER_DRIFT |
| ayahos-platform | `fix/scoped-hq-checkout-keys` | `0ebe5ad72905105818a2c7f63ead418a2a892df1` | 1/56 | 0/2/2/0 | #15 closed (exact) | PRESERVE_REVIEW |
| ayahos-platform | `sync/platform-monorepo-c30c0817` | `e5fe4b9d9ad372c9cee613627915c2a4d8d7ddc3` | 5/66 | 8/13/0/0 | #3 closed (exact) | PRESERVE_REVIEW |
| ayahos-workloads | `dependabot/bundler/apps/rag-ruby/puma-8.0.4` | `3f6eaade12901ca26b51cbfeba3fc2e44b3a969b` | 1/15 | 0/1/0/0 | #42 closed (exact) | PRESERVE_REVIEW |
| ayahos-workloads | `fabric-node001` | `886af9cf2e87ae19b2a6ab046520c6eeaf19f591` | 0/11 | 0/0/0/0 | #49 merged (exact) | CONTAINED_HISTORY |
| ayahos-workloads | `fix/ml-requirements-path-dep` | `f2aa509128acb8a4d8e4a456ab194b65ad83b112` | 0/7 | 0/0/0/0 | #47 merged (exact) | CONTAINED_HISTORY |
| ayahos-workloads | `fix/oracle-model-align` | `0be2abc5c8c60c0d02dd62dc1c16b10e0a690cf0` | 0/3 | 0/0/0/0 | #52 merged (exact) | CONTAINED_HISTORY |
| ayahos-workloads | `fix/rag-abstention-threshold` | `f6f7988c9ec51caf3a701ff360fd6c698f5085e1` | 1/0 | 0/4/1/0 | #55 open (exact) | PRESERVE_REVIEW |
| ayahos-workloads | `fix/rag-rack-3.2.9` | `be14673ac3974634e71323c8e44e1e759952f3c5` | 0/5 | 0/0/0/0 | #50 merged (exact) | CONTAINED_HISTORY |
| ayahos-workloads | `fix/rag-ruby-rack-3.2.9-20270101` | `a75507a667c4588e7f93f200eef2da0bff3d3bc1` | 2/6 | 1/1/0/0 | #51 closed (exact) | PRESERVE_REVIEW |
| ayahos-workloads | `fix/workloads-ruby-encoding-and-provenance` | `4057b7f13084f08f0053bc22d042856d854c57ed` | 2/53 | 0/2/1/0 | #21 closed (exact) | PRESERVE_REVIEW |
| ayahos-workloads | `migration/phase5d-ruby-worker-source` | `a732c5373acfc3a7402b48dbd8bec1d00e064060` | 8/57 | 34/17/2/0 | #4 closed (exact) | PRESERVE_REVIEW |
| ayahos-workloads | `migration/rails-api-adoption` | `c1a3aa64456d3e5ba6fdf7f69824c863e7d52869` | 1/19 | 0/0/1/0 | #37 closed (exact) | PRESERVE_REVIEW |

## Legacy donor inventory

Current comparison against all five exact main trees: 954 donor objects, 459 exact path/mode/type/blob matches, 280 same-path divergent, 215 legacy-only; 706 HQ-only distinct paths. Compared with Dec 19, divergent paths increased by 7 and exact matches fell by 7 while legacy-only remained unchanged; HQ-only paths expanded from 605 to 706. These observations do not in themselves indicate regressions.

Triage below applies to *every* legacy-only path; classifications are preliminary ownership review, not permission to transplant. Same-path divergent paths remain subject to semantic review against newer HQ source. Never read or copy credential-bearing config simply because it is in Git history.

| Review class | Count |
|---|---:|
| DB_OPERATION_REVIEW | 15 |
| HISTORICAL_EVIDENCE | 37 |
| INFRA_SOURCE_REVIEW | 33 |
| KNOWLEDGE_REVIEW | 3 |
| REFERENCE_REVIEW | 8 |
| REPO_POLICY_REVIEW | 9 |
| RUNBOOK_REVIEW | 41 |
| SECURITY_CONFIG_REVIEW | 5 |
| SECURITY_SENSITIVE_SOURCE_REVIEW | 4 |
| SOURCE_REVIEW | 13 |
| SUPERSESSION_REVIEW | 4 |
| TEST_TRANSPLANT_REVIEW | 40 |
| WORKLOAD_SOURCE_REVIEW | 3 |

| Legacy-only path | Donor object SHA | Git mode/type | Review class | Proposed owner | Disposition |
|---|---|---|---|---|---|
| `.codex/config.toml` | `3f2eef6d80c974ee0fe2b5b630a623c82099f03e` | 100644/blob | SECURITY_CONFIG_REVIEW | Platform / owner | Never copy local/MCP/secret-bearing configuration |
| `.cursor/mcp.json` | `d918f25efe330ec4fecdb4d8ae390f1f35640d28` | 100644/blob | SECURITY_CONFIG_REVIEW | Platform / owner | Never copy local/MCP/secret-bearing configuration |
| `.devcontainer/devcontainer.json` | `75097cc699fb81de1ffc6bbbdd8aca06955ac373` | 100644/blob | REPO_POLICY_REVIEW | Platform / owning repo | Decide applicable standards; do not copy broad old repo config |
| `.drone.yml` | `005e31a4996edc94050161d97fd6eb848b9f4463` | 100644/blob | REPO_POLICY_REVIEW | Platform / owning repo | Decide applicable standards; do not copy broad old repo config |
| `.env.example` | `f4cc4ca427a175e6c96e5e61c037b195b80d8c6b` | 100644/blob | SECURITY_CONFIG_REVIEW | Platform / owner | Never copy local/MCP/secret-bearing configuration |
| `.github/CODEOWNERS` | `0eee3d374d5f1e5e55b1af15f8af297d9b168829` | 100644/blob | REPO_POLICY_REVIEW | Platform / owning repo | Decide applicable standards; do not copy broad old repo config |
| `.github/pull_request_template.md` | `4f76bdd1a9aab9e9ec46464ea6a87ba1649a4ce2` | 100644/blob | REPO_POLICY_REVIEW | Platform / owning repo | Decide applicable standards; do not copy broad old repo config |
| `.mcp.json` | `306e80d6e7f91c0a06f3aa75d5c152b818818396` | 100644/blob | SECURITY_CONFIG_REVIEW | Platform / owner | Never copy local/MCP/secret-bearing configuration |
| `.octopus/runbooks/encrypted-database-backup.ocl` | `ade722744a0d59be86ea580f8d7075faee8e18d9` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `.pre-commit-config.yaml` | `cae67eed42d9cc1de078ced1a4f030122c8d6868` | 100644/blob | REPO_POLICY_REVIEW | Platform / owning repo | Decide applicable standards; do not copy broad old repo config |
| `.vscode/mcp.json` | `3389050f6ede0231182afa25bfdcc12fd9ecc4f8` | 100644/blob | SECURITY_CONFIG_REVIEW | Platform / owner | Never copy local/MCP/secret-bearing configuration |
| `AGENTS.md` | `f11cdb33debf9571db0482c0ea0c4840ac51fb8c` | 100644/blob | REPO_POLICY_REVIEW | Platform / owning repo | Decide applicable standards; do not copy broad old repo config |
| `CLAUDE.md` | `7f5ba5aee5cea518a67a7371f24227d10e1600d2` | 100644/blob | REPO_POLICY_REVIEW | Platform / owning repo | Decide applicable standards; do not copy broad old repo config |
| `apps/api/tests/test_agent_registry_adapter.py` | `62cea42a781fcf74c73ff530cc194e557da58811` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_authorization.py` | `081a247635e6e71c3a70070e42ab8ce402b520e2` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_bootstrap.py` | `95c8ae128660e1508b9ca1629665fb836468a6eb` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_mcp.py` | `5247ae3b6c21416b1cba851f3f747e998aa2ffe2` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_normalizer.py` | `5fbfd1cf02c81689c10ce0bd892601ef83fe4cc1` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_publisher.py` | `dee9e850063df852890d47f36663d0d4a9ffed0c` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_reconcile.py` | `65468da3ab566bf9595af174b840beff2288757e` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_resources.py` | `59ea37b40073ada249068f997decfd7ebc1d0a02` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_rollout.py` | `10e82da45783cd48b4e06b843114e6e95f5fbe6a` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_spine.py` | `6eb27fd1a60f35f350adf5766a8aacb6d1e90f45` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_agent_registry_status.py` | `7293312d2e5921d9f4fd03d3a6b0cd8e137df225` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_aliyun_registration_diagnostics.py` | `10ba9fa32c7238240d00c94cb9b04f291966ecda` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_bootstrap_api_env.py` | `367388fc5522c8eb5ca0e579614d3bc9479dad63` | 100644/blob | TEST_TRANSPLANT_REVIEW | Platform + Core | Review against current DB ownership/runbook; port only missing assertions |
| `apps/api/tests/test_db_backup.py` | `84c43aa4311ffac68e8fb99bdb635e8f075ca4b3` | 100644/blob | TEST_TRANSPLANT_REVIEW | Platform + Core | Review against current DB ownership/runbook; port only missing assertions |
| `apps/api/tests/test_db_backup_freshness.py` | `a59e057007d1cbb893a2d53d76aee8f88020678e` | 100644/blob | TEST_TRANSPLANT_REVIEW | Platform + Core | Review against current DB ownership/runbook; port only missing assertions |
| `apps/api/tests/test_db_rehearse_recovery.py` | `c7ae7a75694f63e87bf91656eb2ef04001fe7040` | 100644/blob | TEST_TRANSPLANT_REVIEW | Platform + Core | Review against current DB ownership/runbook; port only missing assertions |
| `apps/api/tests/test_db_restore_verify.py` | `4f73b7103dddbac19fee9c5c2a3a7ec5d7de97df` | 100644/blob | TEST_TRANSPLANT_REVIEW | Platform + Core | Review against current DB ownership/runbook; port only missing assertions |
| `apps/api/tests/test_oracle_workflow_restart_policy.py` | `0983a26598d7345dea0d81329093b2bc1e1ffd64` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_pg_env_isolation.py` | `47a9c2a7917af0ae154c14d63ae304df093d8d6e` | 100644/blob | TEST_TRANSPLANT_REVIEW | Platform + Core | Review against current DB ownership/runbook; port only missing assertions |
| `apps/api/tests/test_provider_contracts.py` | `d2376581ed3b745750ea0691df2b9951ca75c227` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_rag_embedding_cache.py` | `0255e9ab2ea61ec2a4c8fc2a84fb7a085483e368` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/api/tests/test_runtime_db_targets.py` | `c32658718d7a712e9ad3f5afc1495c3fc7317cfa` | 100644/blob | TEST_TRANSPLANT_REVIEW | Platform + Core | Review against current DB ownership/runbook; port only missing assertions |
| `apps/api/tests/test_security_headers.py` | `0668788b6bade933801a58df8570035d6c05aa8f` | 100644/blob | TEST_TRANSPLANT_REVIEW | Core | Compare current equivalent tests first; port missing assertions only |
| `apps/site/src/components/a11y-polish.contract.test.ts` | `0b5b7e79bb8b7e276fb687f9a485e5946872532c` | 100644/blob | TEST_TRANSPLANT_REVIEW | Site | Review contract tests against current UI and auth behavior |
| `apps/site/src/components/conversation-exit-persistence.contract.test.ts` | `067ec9dc11791a92977aaee8da574f221aa1f22c` | 100644/blob | TEST_TRANSPLANT_REVIEW | Site | Review contract tests against current UI and auth behavior |
| `apps/site/src/components/error-resilience.contract.test.ts` | `815c9e53175b3579a17fccc2b8d86d52b2e0c4ea` | 100644/blob | TEST_TRANSPLANT_REVIEW | Site | Review contract tests against current UI and auth behavior |
| `apps/site/src/components/perf.contract.test.ts` | `e91e16ba6a3934c7290916c5da92b87117ea4a8e` | 100644/blob | TEST_TRANSPLANT_REVIEW | Site | Review contract tests against current UI and auth behavior |
| `apps/site/src/components/retry-consent.contract.test.ts` | `1faf044fc762c7878ab798fb88df7915b5802f7a` | 100644/blob | TEST_TRANSPLANT_REVIEW | Site | Review contract tests against current UI and auth behavior |
| `apps/site/src/components/sprint1-chat.contract.test.ts` | `3aa7e3f4fb6c526c8856b2a25803b2da39ddbb32` | 100644/blob | TEST_TRANSPLANT_REVIEW | Site | Review contract tests against current UI and auth behavior |
| `apps/site/src/components/sprint2-conversation.contract.test.ts` | `a22a3092f9979d7a41a2f1dca1861a0632883804` | 100644/blob | TEST_TRANSPLANT_REVIEW | Site | Review contract tests against current UI and auth behavior |
| `apps/site/src/components/sprint3-metrics.contract.test.ts` | `bdb293b9b7afb30d48d8231593735852d131e26c` | 100644/blob | TEST_TRANSPLANT_REVIEW | Site | Review contract tests against current UI and auth behavior |
| `apps/site/src/components/sprint3-progress.contract.test.ts` | `7e1e2348ccf62d2b164ddd7f652022d68cfac655` | 100644/blob | TEST_TRANSPLANT_REVIEW | Site | Review contract tests against current UI and auth behavior |
| `apps/web/app/api/auth/[...nextauth]/route.test.ts` | `3fadf53f4a4397402c3ce0881681741381dcc64b` | 100644/blob | TEST_TRANSPLANT_REVIEW | Admin | Compare current operator auth negative paths; do not copy obsolete paths |
| `apps/web/app/api/auth/[...nextauth]/route.ts` | `c9721c0ec2812f7c5d3df97a56a082f30fea9f52` | 100644/blob | SECURITY_SENSITIVE_SOURCE_REVIEW | Admin | Compare existing operator boundary; never overwrite newer implementation |
| `apps/web/app/api/operator-auth/flows.test.ts` | `e88304a7bb53f7827a145d56145d56e2506a8d1b` | 100644/blob | TEST_TRANSPLANT_REVIEW | Admin | Compare current operator auth negative paths; do not copy obsolete paths |
| `apps/web/app/control/layout.tsx` | `3e54ccf0b7ced176f05191c8e941f9a0aeace24c` | 100644/blob | SECURITY_SENSITIVE_SOURCE_REVIEW | Admin | Compare existing operator boundary; never overwrite newer implementation |
| `apps/web/app/nodes/layout.tsx` | `19d50912eeb6f148c38934052448101a051fbb5f` | 100644/blob | SECURITY_SENSITIVE_SOURCE_REVIEW | Admin | Compare existing operator boundary; never overwrite newer implementation |
| `apps/web/auth.ts` | `0f979b93a39c0c9e1bd59089197b8df74ccbea41` | 100644/blob | SECURITY_SENSITIVE_SOURCE_REVIEW | Admin | Compare existing operator boundary; never overwrite newer implementation |
| `apps/web/lib/server/admin-guard.test.ts` | `b66da498aae8ade179bcf2dbb272b9b6703e355a` | 100644/blob | TEST_TRANSPLANT_REVIEW | Admin | Compare current operator auth negative paths; do not copy obsolete paths |
| `apps/web/lib/server/admin-roles.test.ts` | `7a563e54b1c5bc12a1ebdfdd896d03ea5f815e83` | 100644/blob | TEST_TRANSPLANT_REVIEW | Admin | Compare current operator auth negative paths; do not copy obsolete paths |
| `apps/web/lib/server/admin-route-inventory.test.ts` | `ee146f99aebae126a8633e3c32690f446c802be3` | 100644/blob | TEST_TRANSPLANT_REVIEW | Admin | Compare current operator auth negative paths; do not copy obsolete paths |
| `apps/web/lib/server/operator-supabase-auth.test.ts` | `b97e4d26ede0a52f3cf7b4ada485f22333c6c7b6` | 100644/blob | TEST_TRANSPLANT_REVIEW | Admin | Compare current operator auth negative paths; do not copy obsolete paths |
| `apps/web/lib/server/operator-supabase-guard.test.ts` | `34f1b177c0e339e20b0e41ad29cfb962b816c5ea` | 100644/blob | TEST_TRANSPLANT_REVIEW | Admin | Compare current operator auth negative paths; do not copy obsolete paths |
| `apps/web/lib/server/operator-supabase-route.test.ts` | `b20027c8833adf7b0da840cfbb96fcd0a4970181` | 100644/blob | TEST_TRANSPLANT_REVIEW | Admin | Compare current operator auth negative paths; do not copy obsolete paths |
| `artifacts/baseline-20260930/api-tests.txt` | `2e8fe341dc969abc05077bca42a0af9241d8bcca` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/ci-api-postgres.log` | `1e0afea8a7e5b9fe5f60f561c13e7c93371e0c79` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/lint.txt` | `1f5f344d054fae10f39140fb7199c99321d9190a` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/ml-verify.txt` | `010e3ac4ce75278911daa3a23b5d214531fc8197` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/mypy.txt` | `0ad468d5fdbd58680a60b4546d8015d6a48b66ee` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/postgres-tests.txt` | `0c61702ee87c36870dc1dd8444829173311a74ab` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/ruby-tests.txt` | `8d513f711da28185a1706f1c1fc2d63acf63c759` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/ruby-version.txt` | `2d2e5fd8cb4f421f6717ca47d0338a8998df4b2e` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/site-tests.txt` | `95769da201e687f9b54f3a703a3832a0fe7dabd0` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/type-check.txt` | `a9aa4d700b9a5d6449876736d386dbb2a6ae8ff2` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/baseline-20260930/web-tests.txt` | `492121c837cdff85b31b2d7052afe62da04dab37` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/chat/local-chat-e2e-20260928.md` | `e6ca6ff83f86e2bfea528fd2adcb04a3c8172c51` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/devpilot/e2e-20261020T043033Z.json` | `0bfd0bf1b4dfdeab8728585fe85d1c837c6f3c5f` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/node-001/milestone-3-live-observation-20260927T165225Z.json` | `33ef64eac165a3fb7532df0474d1ad9dd0ef0e81` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/public-chat-smoke-phase6-refresh.json` | `c298ac380d66488ee915faa4209a0dda786a1313` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/resolved-20260930/api-tests.txt` | `ac78f10cfb6de8fa2b303307bb293e22ab5ef76d` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/resolved-20260930/lint.txt` | `1f5f344d054fae10f39140fb7199c99321d9190a` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/resolved-20260930/ml-verify.txt` | `010e3ac4ce75278911daa3a23b5d214531fc8197` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/resolved-20260930/mypy.txt` | `0ad468d5fdbd58680a60b4546d8015d6a48b66ee` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/resolved-20260930/site-tests.txt` | `7119d8e643b3afc7703c173cc45058d5735a770b` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/resolved-20260930/site-type-check.txt` | `b9a1a595e561702401891b1ce13ac1f2c84e9cc2` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `artifacts/resolved-20260930/type-check.txt` | `7efb0acf1c7133ccad247db3f6027b1da456712b` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `deploy/aliyun/esa-free-runtime/README.md` | `4ccf70a70f178e7c4f8e05e193e2ef5af3e10f14` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/aliyun/esa-free-runtime/esa.jsonc` | `f90c0a4a468ce5eb3c476c59895b058af5faceea` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/aliyun/esa-free-runtime/index.test.mjs` | `35778218aa6915f3567014f0ddaf8b0431fa4a76` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/aliyun/esa-free-runtime/package.json` | `72a474425da88a3c30d71fde6b049337b968e8f1` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/aliyun/esa-free-runtime/src/index.mjs` | `32a7710d09f235a46e28606b60bb5be9433b9ce3` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/cloudflare/node001-rag-gateway/README.md` | `8ac668ac89af3b9815d45179f5271f66548a7982` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/cloudflare/node001-rag-gateway/worker.mjs` | `917ee77857451955cb2114767caa1bae51b59a9a` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/cloudflare/node001-rag-gateway/worker.test.mjs` | `a5f981323040d0677eebd702f53b78f6a04cf11f` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/cloudflare/node001-rag-gateway/wrangler.jsonc` | `0e253b5c6d12f714a840bc2e0331d6c98fcab1ea` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/octopus-github-bridge/d1-schema.sql` | `73c9c5280527fdc99010c89faa661d29e183afca` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/octopus-github-bridge/src/branch_queue.js` | `23fbc24b6a1984353a5bd1f93d50b2125af64e84` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/octopus-github-bridge/src/d1_state.js` | `6a17d52cd8a019a2d453f14434f82acadcf3b992` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/octopus-github-bridge/test/branch_queue.test.js` | `72236b5544eb02e5599a959c45991c46a68d1c56` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `deploy/octopus-github-bridge/test/d1_state.test.js` | `ebdd7b29db8e45a322dcacd166778442c615c42e` | 100644/blob | INFRA_SOURCE_REVIEW | Platform | Evaluate active provider/route and current ownership; no deployment |
| `docs/OPERATING_CONTRACT.md` | `2d1bd41e7ae3afff676602ab62832222df6fd034` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/PROJECT_STATE.md` | `c772043f3c9453424477aa9661a8156932826102` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/ROADMAP.md` | `f5e0741992d17b2c565ee37d191a5c078aa781ff` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/development-autopilot/baseline.md` | `21cbf3ff3c4ed866fe660a90b49cad2386f076bc` | 100644/blob | REFERENCE_REVIEW | Core / Platform | Preserve ideas; review outdated assumptions |
| `docs/development-autopilot/contract.md` | `0427f7218c2aa791cdad11898fda4463827072b9` | 100644/blob | REFERENCE_REVIEW | Core / Platform | Preserve ideas; review outdated assumptions |
| `docs/development-autopilot/task-board.md` | `7359b8235e4d4f7d6f4b88072f193fa7fb046464` | 100644/blob | REFERENCE_REVIEW | Core / Platform | Preserve ideas; review outdated assumptions |
| `docs/infrastructure/linux-release-baseline.md` | `a928c314131ca46f8dfd55e43da547ec1b22a8b1` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/infrastructure/linux-release-gates.md` | `1a826faacf9d757fef012ec2e50204e718eb4daf` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/admin-google-identity-rbac.md` | `c4525c39da5761e5e43ae509a3ef8278ec81c93f` | 100644/blob | RUNBOOK_REVIEW | Admin / Site | Review current auth and service credentials without adopting old values |
| `docs/operations/admin-runtime-evidence.md` | `73c086575ca986b70c1ed64d3fbc0d5200b6a29f` | 100644/blob | RUNBOOK_REVIEW | Admin / Site | Review current auth and service credentials without adopting old values |
| `docs/operations/aliyun-recovery.md` | `9ea3132908f0e3277cdb876c2f3957f9e4e2bf83` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/api-dependency-sync.md` | `159c00e1235e22cd2de2e66f862e0cb2f3fcf1ce` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/cache-performance.md` | `e75249b915ffab27c43832d8ac74bafb24b8ddf1` | 100644/blob | RUNBOOK_REVIEW | Workloads / Core | Check present schema, model and retrieval boundaries |
| `docs/operations/database-authority-2026-10-23.md` | `1a36b986f0e6cdbb5aaf3074fab2ed9356c38a57` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/operations/database-backups-runbook.md` | `4ca387b72eacac9333445c4ac0475b722283ac3c` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/database-restore-rehearsal-2026-10-23.md` | `9a31bc1850875fef6a2e1a1b1228d8913f68ad91` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/operations/google-agent-registry-merge-plan.md` | `fa65299e1c6ad6a1a8a06f561e8c1b5bbc27d001` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/google-agent-registry-pr-handoff.md` | `4c397df381486257b89caa57b253ee61e085b60f` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/google-agent-registry.md` | `ea578588a26ee282e85c95924653a83dbbb457d8` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/jev-cloudflare-free-gateway.md` | `f9fd612668e9d953a32330b7302f5eac685c4573` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/jev-evidence-p3.md` | `90124472a4e5cfc4e620e68472d70b9a2338f557` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/jev-observation-p2.md` | `246372f8fffe22e9a00ea8eab923ab984050e698` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/jev-opencode-zen.md` | `559044a28ce97d652edf219358c1ec0eba966e7b` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/jev-transport-p1.md` | `99a588e77d69846269f0da44593a98103ec1924b` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/jev-vercel-free-credits.md` | `9ecbaa8359b7b76e19922b7137095b57f511c5dc` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/live-rag-verification.md` | `32987a095285198171e61818a9fe8355e710be26` | 100644/blob | RUNBOOK_REVIEW | Workloads / Core | Check present schema, model and retrieval boundaries |
| `docs/operations/migration-phase0-inventory.md` | `4c3f1a94fdef221bee907d1e86406df7a9287be0` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/minilm-drift-prevention.md` | `0da5819163d6bfadb16415ef19b9cb2dae2fc470` | 100644/blob | RUNBOOK_REVIEW | Workloads / Core | Check present schema, model and retrieval boundaries |
| `docs/operations/multi-repo-migration.md` | `81aafa54eae7ce984847240c805fff1cd03fc847` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/node001-registration-recovery-2026-10-26.md` | `9abcd496abe0af31982a5fd913aeb50d0c2620ba` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/operations/observability.md` | `ad20461f505ca80c05a3b14fcd3583d5eb002189` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/oci-workflow-auth-recovery-2026-10-27.md` | `50e3ba08d78fcec81ea8b0d5de559cad8b572341` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/operations/octopus-d1-state-migration.md` | `4a7049ecc99c262d5508e504a4c8ad74fa25226c` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/octopus-database-backups.md` | `75e855ba1ea4033bef02b5022ce93fd2b64202ea` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/operational-route-canary.md` | `9587934356745bc3ba8310b8adaa77ba54165869` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/provider-reliability.md` | `d4e6c97476e2ab7a6373391f8b4698d3057079a5` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/providers.md` | `583acfc7efd332273c50872c3d4a41a3fa7777f4` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/rate-limiting.md` | `c30ac09fb38faa40b3ddcc4a2a500b706fbdaef1` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/route-optimization.md` | `b6cfb231a365df9b81b06e3590d38e4b6c0bc8b0` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/routing-rollout.md` | `f23491aa618fb193daea7dab9510c88f90a25b06` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/shadow-route-review.md` | `a27f3a509647a466faa4c772f0a3268709dd7c49` | 100644/blob | RUNBOOK_REVIEW | Core / Platform | Review current routing/policy contract and free-entitlement requirements |
| `docs/operations/site-key-isolation.md` | `f69f1c7714ceae8e8deb111d94bb13e061a16f84` | 100644/blob | RUNBOOK_REVIEW | Admin / Site | Review current auth and service credentials without adopting old values |
| `docs/operations/verification.md` | `9f53266f0ed396341fb512b15d2b878e00ffbc52` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/operations/web-grounding.md` | `f34ece1bb90b9ebeefca5d0c938f0eafe8a89b4a` | 100644/blob | RUNBOOK_REVIEW | Workloads / Core | Check present schema, model and retrieval boundaries |
| `docs/operations/workflow-database-authority-recovery-20261027.md` | `c8ca7c0e34ed1542f043b3b7d742d8ce249d5586` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/provenance/donor-baseline.md` | `bcbdfa1ba2d25cc08c51aafc2fffcbc87d17b9f8` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/provenance/model-rights-attestation.template.md` | `4afed5a09b98c06f2ed1991406b06587032da632` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/provenance/model-rights-register.md` | `937e02d27a399e67ff386375b104e524019744b8` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/provenance/transplant-manifest.yaml` | `eba6d355591bc08f5d8051c4c8b60856560f341e` | 100644/blob | RUNBOOK_REVIEW | Platform | Compare current runbooks; preserve historical evidence separately |
| `docs/release-baseline-2026-09-30.md` | `00c54b2c9d85bcb9a9f721bc7abd4198e7323c77` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/release-evidence-2026-10-03-postgres.md` | `666db8561d59565adc916df0ffa1b8bf9dffe8b1` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/release-evidence-template.md` | `bf6135b51615b9532ed85523de3c4b5da28b03d1` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/release-handoff-2026-10-01.md` | `d7393012d4025b9fd0873698b499ed67c3eaaa55` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/release-handoff-2026-10-03.md` | `fd736f0d6a8315012bcb9846daaaf04803ae2c8a` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/release-handoff-2026-10-05-phase6.md` | `b54fb1075f1f804d180734c65718d86e56802451` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/release-handoff-2026-10-14-phase6-refresh.md` | `3beba3d54ddbff0b64d27b9d4c55452e0e684dfa` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/release-sprint1-auth-2026-09-30.md` | `2408073cae0e0cb87d10240149eb81bd7a85a80d` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/release-sprint2-public-chat-2026-09-30.md` | `3a8aae965a2441a016baa53da1560ece5f2d7dff` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/release-sprint3-distributed-rate-limiting-2026-09-30.md` | `c28250f0d38b8bad160a3e12c4256c5d76130b9a` | 100644/blob | HISTORICAL_EVIDENCE | Legacy / Platform | Preserve as historical; never use as current proof |
| `docs/research/dual-lineage-bench.md` | `0247100f6521f9f89fb3ddddb552214e5f0d8559` | 100644/blob | REFERENCE_REVIEW | Core / Platform | Preserve ideas; review outdated assumptions |
| `docs/research/learning-data.md` | `8c799a2316e6336bfd7b30e949c8f04510a32c01` | 100644/blob | REFERENCE_REVIEW | Core / Platform | Preserve ideas; review outdated assumptions |
| `docs/research/minilm-training.md` | `b12b61ab71a6c4cfb41011e53c2df3c37f532711` | 100644/blob | REFERENCE_REVIEW | Core / Platform | Preserve ideas; review outdated assumptions |
| `docs/research/operational-learning.md` | `72c9b19fb9be1689aad029e9d95107d55e015dd3` | 100644/blob | REFERENCE_REVIEW | Core / Platform | Preserve ideas; review outdated assumptions |
| `docs/superpowers/plans/2026-09-27-self-aware-documentation.md` | `ce97427a2780b2f903f4d09910671e692a75ed44` | 100644/blob | REFERENCE_REVIEW | Core / Platform | Preserve ideas; review outdated assumptions |
| `knowledge/public/ayahos-compute-v1.md` | `4742ff999f1275532319ee2bbf87e0a977b3c4a3` | 100644/blob | KNOWLEDGE_REVIEW | Workloads + Site | Check current approved knowledge corpus and source rights before ingest |
| `knowledge/public/ayahos-governance-v1.md` | `565e354b29a631983879fd145e30b0341b478d8c` | 100644/blob | KNOWLEDGE_REVIEW | Workloads + Site | Check current approved knowledge corpus and source rights before ingest |
| `knowledge/public/ayahos-retrieval-v1.md` | `b68af7d08eb81b046d12101c30328d38186b7671` | 100644/blob | KNOWLEDGE_REVIEW | Workloads + Site | Check current approved knowledge corpus and source rights before ingest |
| `migration/repositories.json` | `97733990b63f2cc82aaae6f19f92b560551dcee8` | 100644/blob | REPO_POLICY_REVIEW | Platform / owning repo | Decide applicable standards; do not copy broad old repo config |
| `render.yaml` | `ba42ef95b6137e777af31880176e5126750eaea2` | 100644/blob | SUPERSESSION_REVIEW | Platform | Check deprecated vendor/hosting policy; no automatic revival |
| `renovate.json` | `db618987d4919a67c5913652f105c693d21bd295` | 100644/blob | REPO_POLICY_REVIEW | Platform / owning repo | Decide applicable standards; do not copy broad old repo config |
| `scripts/bootstrap_codespace.sh` | `565fe474748bda7a7b52e4e3a894bf91879e67f4` | 100755/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/check_service_inventory.rb` | `62ac778bd12d27cb13e4057eb754affa60c732db` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/ci/bootstrap_api_env.py` | `e9ed7714550058815a7133814c250a41d7ce78e8` | 100755/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/ci/live_chat_gate.py` | `56d98e0d92d99cb6729875fb7b5e61b1131c7710` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/ci/octopus_db_backup.sh` | `c8e209f2d9612268aa3641ae69cd509869aaea1e` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/ci/tests/test_db_schema_bootstrap.py` | `4e8cb7631545966abfaffd17e23aa9c008049c2a` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/ci/tests/test_deployable_container_entrypoint.py` | `f0325c9b6582f50856709b4f7675f81f1b11f9fb` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/ci/tests/test_live_chat_gate.py` | `f63f22c590b058f2bb30444280235fd8ab072bfb` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/ci/tests/test_octopus_db_backup_migration.py` | `01d259bad22116ec632dd2b1423ac2cd3473cd26` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/ci/tests/test_octopus_status_relay.mjs` | `a73dd8d06d5ce30f9c4f278d0b97ba3452d7b44a` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/ci/tests/test_rag_env_bootstrap.py` | `4e7d31a75deccb2a676fd1f17cfeda1299f429ca` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/ci/tests/test_render_db_safety.py` | `17b7593e2799943dec5e41e16d3d55b5c82717fd` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/codespace_status.sh` | `11dac15948bf7cd00b381f18b868c99216057cc5` | 100755/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/control_edge_contract_probe.rb` | `fe844f99b871859d84e0385046c14f298f764a38` | 100644/blob | WORKLOAD_SOURCE_REVIEW | Workloads + Core | Check current workload contracts and model rights |
| `scripts/datadog_dashboard.rb` | `b1d816ddc231f5a2e5299caad47b0338b4c04d45` | 100644/blob | SUPERSESSION_REVIEW | Platform | Check deprecated vendor/hosting policy; no automatic revival |
| `scripts/db/__init__.py` | `5d876185187fe9dd42b0b6a03533561fee4e0c3f` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/db/backup_freshness.py` | `de53aab41bb47032cfd89aef24d43eae120e5ddf` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/db/backup_postgres.py` | `432c7635210ad59a4600c00394afbaf292aa5834` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/db/provision_workflow_db_role.sql` | `7aae8729e7555846c7c46cc6b6a3ae6cf4408a87` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/db/rag_env_bootstrap.sh` | `90b70cc78132e6ad798a7548e851300ef5cfbbcf` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/db/runtime_targets.py` | `594605b27330fbc4186b034dae97cb0f73cbfe89` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/db/schema_startup.sh` | `8bc794db04cae629a82c04c08839d8683fdd5c9d` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/db/verify_workflow_db_role_isolated.sql` | `2a2a1d65c18c6b62e530ecbeba141d6e52e93f82` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/generate_minilm_golden.py` | `8b8e6bf3c839d5458addd0e959f82bdd32e0f44d` | 100644/blob | WORKLOAD_SOURCE_REVIEW | Workloads + Core | Check current workload contracts and model rights |
| `scripts/google_agent_registry_readonly_smoke.py` | `7d5df3aa2eff3980ff0565ea7a6faf516c29fe9f` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/live_rate_limit_smoke.rb` | `1f39326d74cc6e9a1400f98ed9366bfb5f6d2501` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/live_workflow_smoke.rb` | `f52fb6d8a878458cb82767df7d71994f0488a5de` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/migration/README.md` | `04767b6ff1d189f98e7a9c09cd4f3c2819e6d93d` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/migration/create_repositories.py` | `45aaf2f222119638cc186111b497fa6eae250483` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/migration/export_site.py` | `16f479bfc4e060213b0099dda966701a4bfc6a06` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/migration/repositories.py` | `99bfd1998feb993b0df202191f0f134031c3cb05` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/migration/test_create_repositories.py` | `f5eb3d5e1a79c0fbf452eb6d10fa497713a40da0` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/migration/test_export_site.py` | `da1f95830fde646a31b97bf748403811153f7442` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/migration/test_repositories.py` | `fad34337c330c22b7497d68cb3f292c9f86ac1c5` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/performance_gate.rb` | `0dd531246e2295dd4ed7ab539128334cc1b8017f` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/provider_metrics_gate.py` | `cd2115f29f7d1aea7b2edb9897cea9b2607dc601` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/provider_reliability.py` | `170100ca351eb4d834101af2f24b5bf7a014ee77` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/public_chat_smoke.rb` | `f44aa5bc3649fd7e6221cbe4d20f672a9073ffa3` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/publish_release_evidence.rb` | `72498bcdd6d06f860d165d56438d9dd709d1fa82` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/render_datadog_setup.rb` | `f5b4966eb7b0f2844fbfc746dbf677d8a717b54e` | 100644/blob | SUPERSESSION_REVIEW | Platform | Check deprecated vendor/hosting policy; no automatic revival |
| `scripts/sandbox_worker_smoke.py` | `a361f7a69035450315e19ee7aefa2b1a9a482225` | 100644/blob | WORKLOAD_SOURCE_REVIEW | Workloads + Core | Check current workload contracts and model rights |
| `scripts/setup-cloudflare-agent.mjs` | `f54f042ac1bb4f96f04ede645ddd9ffafcb78980` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/start-dual-lineage.sh` | `10691cbb315f87fc8e172d0b42d2549686a4cc86` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/test/datadog_dashboard_test.rb` | `52d20c2fd17cfec032b2424070521c569345be06` | 100644/blob | SUPERSESSION_REVIEW | Platform | Check deprecated vendor/hosting policy; no automatic revival |
| `scripts/test/live_release_smoke_test.rb` | `967a221bf2237581afef160c98128641e2199d14` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/test/smoke_support_test.rb` | `74a0aa632ed59531b707b883908aa9606f9719f5` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/train_first_party_shadow.py` | `825a098ac76c58056d83188b68d18324bccd0a3d` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/verify-postgres.ps1` | `f898d52a8ad4ca8c885813f3b1e1f7da0b4dfc5a` | 100644/blob | DB_OPERATION_REVIEW | Platform + Core | Review least privilege; no production DDL or restore without exact approval |
| `scripts/verify_agent_registry_config.py` | `3075c60ff818dff8af6ad169b28043b8b0740e7e` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/verify_agent_registry_deployment.py` | `fa49c9f3221a63ba1f20e1962f43cf0bf853c11f` | 100644/blob | SOURCE_REVIEW | Core / Platform | Inspect intended behavior and current equivalent before transplant |
| `scripts/verify_cloudflare_zero_spend.rb` | `54352897b6d1e459eade3defd86974de5e19fd97` | 100644/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |
| `scripts/verify_public_site.sh` | `1f2bcb2804b4d7fcc3a8a6e1ff132a7e75c54f2b` | 100755/blob | INFRA_SOURCE_REVIEW | Platform / Site | Review modern pipeline and read-only gates; no automatic execution |

## Next execution gates

1. Prioritize Core no-PR/durable execution, Admin auth, and Site strict-free branches. Review unique behavior and tests, not full old files.
2. Evaluate legacy test candidates against current owner suites; preserve source SHA and reviewed blob provenance; stage one isolated PR per coherent behavior.
3. Keep old deployments and provider scripts reference-only until current free-tier, private transport and exact release verification are proven.
4. No branch removal until any remaining unique work has a verified preservation artifact, ownership disposition, and explicit cleanup approval.
5. Release remains HOLD: select intended component SHAs after pending fixes are reviewed; independently build, verify exact identities, run protected cross-repo/auth/RLS/DB restore/worker parity and rollback checks. Do not rewrite December's release manifest.
