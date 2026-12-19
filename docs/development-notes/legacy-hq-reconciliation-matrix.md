# Legacy AyahOS → HQ reconciliation inventory

Generated: 2026-12-19 (UTC date)
Mode: read-only Git object inventory; no file contents were copied and no runtime/deployment configuration was changed.

## Scope and source snapshots

| Repository | Branch | Commit | Files |
|---|---|---|---:|
| ayahos-site | main | 56b776abbe3e0bd8528537f52dfe5419a83d5437 | 183 |
| ayahos-core | main | f8f1c2608e3a831eac7d416eeb75f300f8589987 | 693 |
| ayahos-admin | main | 48bb8b35a0bd9926494b4cc592a6de8149b51803 | 229 |
| ayahos-platform | main | 036521047385356d435e7d04c9b9d94e38c0d8cf | 144 |
| ayahos-workloads | main | 55f180e28acc1f7819241fde0fe0dfce9ba7e171 | 173 |
| AyahOS_Dual_Lineage (archived) | main | 97ad888059095ffb123810af57b35b3075306750 | 954 |

Tree API reported complete, non-truncated recursive listings for all six snapshots.

## Summary

- Legacy files inventoried: **954**
- Legacy paths already present somewhere in HQ: **739**
- Exact Git blob matches at the same path in at least one HQ repo: **466**
- Same path exists in HQ but all located versions differ: **273**
- Legacy paths absent from all five HQ repos: **215**
- HQ paths absent from the legacy tree: **605**

These are path/blob comparisons, not semantic equivalence checks. An exact blob match proves byte-identical file content at that path, not that imports, workflows, deployment wiring, history, or runtime behavior are fully migrated. A divergent blob may be an intentional evolution or an unresolved delta. A legacy-only file may be obsolete, sensitive, generated, or a missing capability; it is not automatically approved for copying.

## Reconciliation policy

1. Preserve the legacy repository and its Git history as an immutable donor until reconciliation is signed off.
2. Do not bulk-copy by path or merge the entire monorepo into a single HQ repository.
3. Route each candidate to the correct bounded repo; keep Overmind, Undermind, and Shared Spine responsibilities distinct.
4. Review all same-path divergent files semantically, including tests and migration files. Do not overwrite newer HQ implementations with legacy versions.
5. Treat secrets, local editor/MCP configuration, .env examples, generated artifacts, old deployment manifests, and stale release evidence as special review classes. Never copy real secrets.
6. Before any code transplant, preserve source commit/blob provenance, inspect licensing/model rights, resolve dependency and CI ownership, add regression tests, and stage as small PRs.
7. Merge history only after a tested, auditable strategy is agreed. This inventory alone does not authorize a merge, deploy, unarchive, or delete.

## Suggested migration waves

- Wave A — missing tests and security/contract checks: identify high-value tests in legacy-only paths; port selectively into the owning HQ repo after confirming behavior and current architecture.
- Wave B — operational scripts and runbooks: validate live provider/deployment relevance, secrets handling, and owner before porting.
- Wave C — admin/web surfaces: map each route/component to ayahos-admin versus ayahos-site; review auth and ownership boundaries.
- Wave D — docs, research, knowledge, and artifacts: retain current decision records and reproducible evidence; archive stale snapshots rather than presenting them as current.
- Wave E — repository-level config and CI: reconcile workflows and branch protections deliberately; do not import editor settings or obsolete CI providers blindly.

## Full legacy path matrix

Status definitions:
- `EXACT_BLOB_PRESENT`: same path and identical Git blob exists in one or more HQ repositories.
- `SAME_PATH_DIVERGENT`: same path exists in HQ, but none of those blobs match the legacy blob.
- `LEGACY_ONLY`: path does not exist in any HQ repository.

| Legacy path | Status | Existing HQ location(s) | Suggested owner / disposition | Legacy blob | Bytes |
|---|---|---|---|---|---:|
| `.codex/config.toml` | LEGACY_ONLY | — | unassigned — classify before migration | `3f2eef6d80c974ee0fe2b5b630a623c82099f03e` | 213 |
| `.cursor/mcp.json` | LEGACY_ONLY | — | unassigned — classify before migration | `d918f25efe330ec4fecdb4d8ae390f1f35640d28` | 98 |
| `.devcontainer/devcontainer.json` | LEGACY_ONLY | — | unassigned — classify before migration | `75097cc699fb81de1ffc6bbbdd8aca06955ac373` | 414 |
| `.dockerignore` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-admin | ayahos-core, ayahos-admin | `8ee3d9eb6f665631a2bdd1bcb9a12ebfe588278b` | 141 |
| `.drone.yml` | LEGACY_ONLY | — | unassigned — classify before migration | `005e31a4996edc94050161d97fd6eb848b9f4463` | 1575 |
| `.env.example` | LEGACY_ONLY | — | unassigned — classify before migration | `f4cc4ca427a175e6c96e5e61c037b195b80d8c6b` | 23410 |
| `.gcloudignore` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `0461f43c9a51442219306e7e2e81fc50660c0394` | 405 |
| `.gitattributes` | SAME_PATH_DIVERGENT | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform, ayahos-workloads | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform, ayahos-workloads | `1999f498021ae8b5bd251451c9a96bfd5e4af49d` | 431 |
| `.github/CODEOWNERS` | LEGACY_ONLY | — | unassigned — classify before migration | `0eee3d374d5f1e5e55b1af15f8af297d9b168829` | 298 |
| `.github/pull_request_template.md` | LEGACY_ONLY | — | unassigned — classify before migration | `4f76bdd1a9aab9e9ec46464ea6a87ba1649a4ce2` | 645 |
| `.gitignore` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform | `813b2b3a55f818ee03f981a6ffd9be574f2a3103` | 1038 |
| `.mcp.json` | LEGACY_ONLY | — | unassigned — classify before migration | `306e80d6e7f91c0a06f3aa75d5c152b818818396` | 120 |
| `.octopus/deployment_process.ocl` | SAME_PATH_DIVERGENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `be6ff04e002d1c89cb5d03da9ae6ff1c1e261921` | 5533 |
| `.octopus/deployment_settings.ocl` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `91b44577fd041a9bba7f7486a19ecba5b17a54fb` | 253 |
| `.octopus/runbooks/encrypted-database-backup.ocl` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `ade722744a0d59be86ea580f8d7075faee8e18d9` | 893 |
| `.octopus/schema_version.ocl` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `a4668c76d9811e5bd53fb22c8b3c01b9c55b7fdf` | 12 |
| `.octopus/variables.ocl` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` | 0 |
| `.pre-commit-config.yaml` | LEGACY_ONLY | — | unassigned — classify before migration | `cae67eed42d9cc1de078ced1a4f030122c8d6868` | 1534 |
| `.vscode/mcp.json` | LEGACY_ONLY | — | unassigned — classify before migration | `3389050f6ede0231182afa25bfdcc12fd9ecc4f8` | 117 |
| `AGENTS.md` | LEGACY_ONLY | — | unassigned — classify before migration | `f11cdb33debf9571db0482c0ea0c4840ac51fb8c` | 17419 |
| `CLAUDE.md` | LEGACY_ONLY | — | unassigned — classify before migration | `7f5ba5aee5cea518a67a7371f24227d10e1600d2` | 3335 |
| `Dockerfile` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-admin | ayahos-core, ayahos-admin | `33266467b5d0132271233e60ff8accf7efd1c071` | 792 |
| `Dockerfile.cloudrun` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `6097a415b3dd71dc78339730adabea9671c8af91` | 1223 |
| `LICENSE` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform, ayahos-workloads | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform, ayahos-workloads | `137069b823873b8bcf42979bcf8e9371052d26a2` | 10280 |
| `Makefile` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `5c02775b3877c1a3f8ccf1b6d8deafded4720ec0` | 8401 |
| `NOTICE` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform, ayahos-workloads | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform, ayahos-workloads | `77a1d1c80ffba20e98b473683002d73a9e203f1f` | 200 |
| `README.md` | SAME_PATH_DIVERGENT | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform, ayahos-workloads | ayahos-site, ayahos-core, ayahos-admin, ayahos-platform, ayahos-workloads | `89d33e7cccbf64e9d57585d3babc7d845622b139` | 19702 |
| `apps/api/pyproject.toml` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `a6aba25c52c011d76bbe6a76edd8c306dd368998` | 2010 |
| `apps/api/src/dual_lineage/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `dabde5d3164e93e67a30445b40fbae73eda07e80` | 35 |
| `apps/api/src/dual_lineage/actions/__init__.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `e068c24e80c50d25078a83ade5280ec73f5d6ed6` | 807 |
| `apps/api/src/dual_lineage/actions/contracts.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `17454851dbf09493b7d8dd0d2354bdb83e3a3e7e` | 3358 |
| `apps/api/src/dual_lineage/actions/devpatch.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ff820484ca81abb7e204061796318075cd598704` | 12959 |
| `apps/api/src/dual_lineage/actions/devtools.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `6bb057a58eb620813de79bfcf8ff23327e2cf5a7` | 30822 |
| `apps/api/src/dual_lineage/actions/external.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `70eb904cdbcd18932a1eb1e79b683edf2e1bfc62` | 4087 |
| `apps/api/src/dual_lineage/actions/gateway.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `051a4bb283ced32cebab98920ca0037dc1df8062` | 11067 |
| `apps/api/src/dual_lineage/actions/registry.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d237101662a78d9fcde19c4d99ae707c7d0d5451` | 1075 |
| `apps/api/src/dual_lineage/actions/safe.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `1d497d815b705ca1459f45845b89aad325c387ea` | 4860 |
| `apps/api/src/dual_lineage/agent/__init__.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `6c443b24e5f6a91c7388d9908eded663e646cfbc` | 1431 |
| `apps/api/src/dual_lineage/agent/content.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `fac4f6f93662996d793345fb7b443ef6ca148374` | 5074 |
| `apps/api/src/dual_lineage/agent/contracts.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `150b45e4fad1299d56c938a9fa8a26c59dcaea74` | 7287 |
| `apps/api/src/dual_lineage/agent/criteria.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `63373c5590d32d9c6dbd5a7a7fd3ea5fd8778a6c` | 5527 |
| `apps/api/src/dual_lineage/agent/loop.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `6379360902ee7ebb32a26be1e1b50de1840e6a95` | 59315 |
| `apps/api/src/dual_lineage/agent/planner.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `e9ec52a7f82a1c8e892c0d13c459ebaea60120c8` | 5651 |
| `apps/api/src/dual_lineage/agent/state.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e412267de768ac77d4492dad7ab8ec7738d82595` | 11092 |
| `apps/api/src/dual_lineage/api/__init__.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `be145e002170730eade977555d019ba2b9065fd9` | 594 |
| `apps/api/src/dual_lineage/api/actions.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `b7137e682e924016afd07f4fd2571772b5df96a6` | 5040 |
| `apps/api/src/dual_lineage/api/agent.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `40ea2af7b5877ef9ba6956772a9ec5341164a55f` | 8215 |
| `apps/api/src/dual_lineage/api/cognition.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `ed173520b5d721776c3b62c1e2d9fbc26ce7a2a6` | 18924 |
| `apps/api/src/dual_lineage/api/rag.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ef0f40b2c342503b1838340ace894742c90b0dbf` | 4778 |
| `apps/api/src/dual_lineage/api/rate_limit.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `874943c5beefa9d1d7d51ff919a4a3b63a2d131f` | 2085 |
| `apps/api/src/dual_lineage/api/runtime_status.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `003c76a4110020410650b3a16092b14cd90f688e` | 26657 |
| `apps/api/src/dual_lineage/api/sse.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `64f7049f75d2a896e55a1af4aeaf9e2291c23a84` | 1935 |
| `apps/api/src/dual_lineage/api/workflow.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `0f3111f81d115d4b1f3437432a3f960eaad7b198` | 7190 |
| `apps/api/src/dual_lineage/bench/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `8c851d4841a8003216b5ca65bd8aaa3eea79de81` | 767 |
| `apps/api/src/dual_lineage/bench/gates.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `f334eee3ad04767f64b744a7c8dd88955f9c0f9c` | 7109 |
| `apps/api/src/dual_lineage/bench/models.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `881358e0cedeee92e69b87b676d5a3cf31353011` | 3489 |
| `apps/api/src/dual_lineage/bench/report.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `cbeb7f609eafc5c91c6439f4600e19ceec285bd8` | 396 |
| `apps/api/src/dual_lineage/bench/runner.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `c9219a92f58aa71c76a9c03e16e76fdb5c8cd4a3` | 2644 |
| `apps/api/src/dual_lineage/bench/stats.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `0aa29020203a66a0db1fd08e469b7c37072e06f9` | 3170 |
| `apps/api/src/dual_lineage/bench/summary.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `86807c4b73cb8d50b0173047d6b352c390f36542` | 4293 |
| `apps/api/src/dual_lineage/brains/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `66ca1f66082aec9ceaf189845b4922c6b3142ad1` | 685 |
| `apps/api/src/dual_lineage/brains/contracts.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `59bffe6dca1c9eb80b541a325c53c65cc8355d16` | 6549 |
| `apps/api/src/dual_lineage/brains/overmind.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `c5a83c93b9ad682c1e7e276540097650693dc9ac` | 3216 |
| `apps/api/src/dual_lineage/brains/undermind/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `8a320aa5e1876b5cfc031659d25f1fd86eedeff1` | 1382 |
| `apps/api/src/dual_lineage/brains/undermind/control_graph.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `13845a460ecf5bc5b50325d28699ad5f541ef061` | 2804 |
| `apps/api/src/dual_lineage/brains/undermind/critic.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `137a962df6be48fa09bce0d4cf121d6e70640d82` | 10770 |
| `apps/api/src/dual_lineage/brains/undermind/jev/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `fac7e22de3dd3b356b08f6b0279b71251d503243` | 392 |
| `apps/api/src/dual_lineage/brains/undermind/jev/client.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `ebae0dc9728862248998c29bc5eb60295033a301` | 4751 |
| `apps/api/src/dual_lineage/brains/undermind/jev/contracts.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `f258e1d42322b56c2ec7a2ad127f8b75842fe414` | 6557 |
| `apps/api/src/dual_lineage/brains/undermind/jev/evidence.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e2d5be92617c8a0071ce5a407b7e6780d8f76f48` | 3283 |
| `apps/api/src/dual_lineage/brains/undermind/jev/observation.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `f2c1376491a24a377d929faec837eac8f741f5a5` | 4599 |
| `apps/api/src/dual_lineage/brains/undermind/jev/vercel.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `352eb37cea2a058ea450bbec779d2e6449a47941` | 5760 |
| `apps/api/src/dual_lineage/brains/undermind/policy.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `d96509bcd874e7461c090b83215659df8ee132e6` | 13309 |
| `apps/api/src/dual_lineage/brains/undermind/shadow.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `67f0d6f5100af5da29426c58960305795c0d2b2d` | 25283 |
| `apps/api/src/dual_lineage/compute/__init__.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `de82eee22bc494e8a570ac0ba370f4f79cb545de` | 426 |
| `apps/api/src/dual_lineage/compute/auth.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `b19fc4fbd623c1d20b20ed385dfcb46313e12d26` | 2134 |
| `apps/api/src/dual_lineage/compute/client.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `496ec53621e6312a4572679fbd03b4ee794a5ecf` | 2900 |
| `apps/api/src/dual_lineage/compute/config.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `6dbf7d9a2fdb5459ed255c125b0f2f788d9d20f3` | 3868 |
| `apps/api/src/dual_lineage/compute/dispatch.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `800b91e9a110c25ae4d4b2d299082c746949dc71` | 3883 |
| `apps/api/src/dual_lineage/compute/endpoint_policy.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `b5ec8a76539a7ba39efc9d5c38e8847e47c18540` | 1688 |
| `apps/api/src/dual_lineage/compute/models.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `40fd26ce1b6960289a5bae8c38133f53df1ffafd` | 4848 |
| `apps/api/src/dual_lineage/compute/node_agent.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `a3557e3fdf107815ea2177170119a9b80be329f2` | 23599 |
| `apps/api/src/dual_lineage/compute/pool.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `56ed2d235754bfea6edb400a22fcc2c3b164016d` | 1093 |
| `apps/api/src/dual_lineage/compute/registry.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `2e97ef7810ed575cfb825e16d49ec0b316b4343a` | 6668 |
| `apps/api/src/dual_lineage/compute/router.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `bae59062bb31a3ff7665f7fc0c8d96b420cf9593` | 2032 |
| `apps/api/src/dual_lineage/coordination/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `8e8cad6db7c44ead83f04c4b739454353df06c85` | 225 |
| `apps/api/src/dual_lineage/coordination/execution.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `74709c124f3c479685406b2c8270adafe0bf00cc` | 23569 |
| `apps/api/src/dual_lineage/coordination/models.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `251866bd954d9ca28e8f4e85c8818ccf6e63c826` | 4166 |
| `apps/api/src/dual_lineage/coordination/observation.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `644740d956a4e9f37d02535b55fc524c13a2c788` | 10624 |
| `apps/api/src/dual_lineage/coordination/state.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `54af24ba8cd21274fb987df3112f210151138195` | 1957 |
| `apps/api/src/dual_lineage/coordination/streaming.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `1006ec80ae6dbc7fca1ee4dc65866ab5e9807cde` | 14658 |
| `apps/api/src/dual_lineage/coordination/streams.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `30dbbc53740dac6c6322be0f3ccf9afbe2c143d7` | 687 |
| `apps/api/src/dual_lineage/coordinator.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `b1a52837037e38a890a6dee93a174a8291662c33` | 31738 |
| `apps/api/src/dual_lineage/db/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9dd7190643fdcb5784cbd85a4711e865e77440a7` | 302 |
| `apps/api/src/dual_lineage/db/__main__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e6cf1975620cf9ff92fe240eee48fb6af31ae6c8` | 2222 |
| `apps/api/src/dual_lineage/db/import_sqlite.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `da562de7b99fcbdd544a0ea193fb65c5378b90a2` | 5347 |
| `apps/api/src/dual_lineage/db/migrations.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `381a4684c269da56081d4f4888f9d4e6fa539b87` | 5441 |
| `apps/api/src/dual_lineage/db/migrations/001_initial.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `8ce74eb34a20dc05cd6858a6f953569339de51d0` | 2657 |
| `apps/api/src/dual_lineage/db/migrations/002_ruby_workflow_jobs.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `035ff61835d68e570f991aaf96259e53dc3dd976` | 757 |
| `apps/api/src/dual_lineage/db/migrations/003_enable_private_storage_rls.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ff060934ac7c1fea34309f9c5d5ed0f88f125e85` | 231 |
| `apps/api/src/dual_lineage/db/migrations/004_deny_client_storage_access.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `69f5e0314c91ae890278f9ac6a2a563e25fa56f3` | 1499 |
| `apps/api/src/dual_lineage/db/migrations/005_shared_spine.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `110efedfe351c3f5dc2f50c524059cebc316cb4e` | 3146 |
| `apps/api/src/dual_lineage/db/migrations/006_rate_limit_buckets.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `be6061c7430ede4308a1a93f2e58d80da7567d7e` | 472 |
| `apps/api/src/dual_lineage/db/migrations/007_incident_snapshots.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e79ea5e62529f0244cce4038426fbd707c22acf1` | 1455 |
| `apps/api/src/dual_lineage/db/migrations/008_provider_metrics.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `7a91730048d9b7a2b25449089b03d1eef24a6d7e` | 868 |
| `apps/api/src/dual_lineage/db/migrations/009_provider_metric_cold_start.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `cef26a39002ca08f5a1c5f94f7339038aecc0ec3` | 114 |
| `apps/api/src/dual_lineage/db/migrations/010_performance_metrics.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `f764e848765d6e96b565fad753b620984aca0c9a` | 559 |
| `apps/api/src/dual_lineage/db/migrations/011_workflow_inbox.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `84481e68410963619a524770abd04617ec16a1cb` | 804 |
| `apps/api/src/dual_lineage/db/migrations/012_workflow_retry_policy.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `3f062d64ebcb948655f812ab282642cd437e53d3` | 601 |
| `apps/api/src/dual_lineage/db/migrations/013_workflow_dead_letter_audit.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e1d02ead4e5178a4fe78f55b1cced1d692d3de53` | 992 |
| `apps/api/src/dual_lineage/db/migrations/014_rag_chunks_ruby_writer.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `2aeb487f30b2c0ca3b14386c0ad96f117f6da20b` | 554 |
| `apps/api/src/dual_lineage/db/migrations/015_workflow_inbox_external_event.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `5dbd02b1099f15b58372730bcca40683acadcf1b` | 724 |
| `apps/api/src/dual_lineage/db/migrations/016_enable_private_runtime_rls.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `f4c05e1165e649fe541e93d9145340966cc1bafc` | 1847 |
| `apps/api/src/dual_lineage/db/migrations/017_enable_rag_pgvector.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `a1b2b34f883a6133b0bfc29a2142495e1f268d68` | 1311 |
| `apps/api/src/dual_lineage/db/migrations/018_release_evidence.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `0f6f7357a2dfc0c02d7150afa17a356ffa7aa550` | 532 |
| `apps/api/src/dual_lineage/db/migrations/019_agent_plan_content.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d16864a566159d9b493c06be3a67d1555b48e2c8` | 1555 |
| `apps/api/src/dual_lineage/db/migrations/020_devpilot_task_events.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `36155f9bb44b780f72a7090101bf032ee8807c19` | 2649 |
| `apps/api/src/dual_lineage/db/migrations/021_undermind_rag_tables.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9a512a534efb9bc7036be71e1c133e764319a67f` | 1612 |
| `apps/api/src/dual_lineage/db/migrations/022_route_health_outcomes.sql` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `5cf5b7eb188ed8499772af1c445d85b3a72bc486` | 1541 |
| `apps/api/src/dual_lineage/devpilot/__init__.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `81ba1ff300789ef808d90a36a1b19d3aa0ecbc5c` | 1315 |
| `apps/api/src/dual_lineage/devpilot/contract.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `fda24a9c3f7d9e5b44032c39f855bb2a10b48016` | 8245 |
| `apps/api/src/dual_lineage/devpilot/diagnose.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `a9a88e4ca3827de6df1b243d2456e203104c39a5` | 6577 |
| `apps/api/src/dual_lineage/devpilot/ingest.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `c8e9c5ed2283649a048143d1cdfd3ab9c45ce49f` | 13902 |
| `apps/api/src/dual_lineage/devpilot/lifecycle.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `639bc053b39ca026da248ae19950ebb49106a168` | 7391 |
| `apps/api/src/dual_lineage/devpilot/patching.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `22c7558925de2a3a1fe915a8a11b29e8b54369d0` | 13967 |
| `apps/api/src/dual_lineage/devpilot/review.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `22dd7a096bce5a9fa70d19796abb41e2353c8012` | 9917 |
| `apps/api/src/dual_lineage/devpilot/risk.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `d9bc495f65582b2a2c2115943dbbe2e112ccdc0d` | 7287 |
| `apps/api/src/dual_lineage/devpilot/tasks.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `da68265f1723822a4839133db32c658c091d386a` | 21330 |
| `apps/api/src/dual_lineage/devpilot/workflow.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `5f80492be0cc898a86c871c03cf7f6164d71de42` | 17832 |
| `apps/api/src/dual_lineage/grounding/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `b352febd90d8ea75bf0069ae77df2bdc3a0f7872` | 314 |
| `apps/api/src/dual_lineage/grounding/contracts.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `de2ca031fa090f613fcc9132b2a23ec4d4ea028d` | 2922 |
| `apps/api/src/dual_lineage/grounding/loop.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `13eba7148940c8c798ab1539657c3608cbaa57f8` | 2630 |
| `apps/api/src/dual_lineage/integrations/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `eb13bdd71f91d82d7b6b290f01778427cd9661b9` | 78 |
| `apps/api/src/dual_lineage/integrations/agent_registry/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `c0ec5a61352457972c2f92b3108c6147c2a82630` | 407 |
| `apps/api/src/dual_lineage/integrations/agent_registry/authorization.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d5a51d17f754e6bc06415b0994708ad81422e259` | 2033 |
| `apps/api/src/dual_lineage/integrations/agent_registry/client.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `294157ea6a05497cd6288d4dc79715f0e8ce2e28` | 9153 |
| `apps/api/src/dual_lineage/integrations/agent_registry/contracts.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `5a0ba6d491bea936de6fb65b0d9b441aedf4e321` | 3789 |
| `apps/api/src/dual_lineage/integrations/agent_registry/errors.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `46aa06497416afe09881a3ebd8bf8b9d6a7c39a0` | 322 |
| `apps/api/src/dual_lineage/integrations/agent_registry/execution.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `a220cd38fd401299e9efecb85b262a13278c68a3` | 8427 |
| `apps/api/src/dual_lineage/integrations/agent_registry/normalizer.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `c1b8307371c40911a7f9fbb8b7930763fb79898c` | 3840 |
| `apps/api/src/dual_lineage/integrations/agent_registry/publisher.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `42f367803e17acb4f48e355355d5225877902319` | 6336 |
| `apps/api/src/dual_lineage/integrations/agent_registry/reconcile.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `702b4a38c5672b1a672decad298bbd419670787c` | 3313 |
| `apps/api/src/dual_lineage/integrations/agent_registry/rollout.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9ca780711a42c88fed31626cec42e3683d911fb4` | 2732 |
| `apps/api/src/dual_lineage/integrations/agent_registry/service.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `08cefd5947c3c9da67887958fa2ab7aa032195c6` | 3771 |
| `apps/api/src/dual_lineage/integrations/agent_registry/shadow.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `45488d899a1c27e8cd9cefe2a19d46be18fbb66b` | 2177 |
| `apps/api/src/dual_lineage/integrations/agent_registry/snapshot.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `08c6579db83c008d48d6b10dcc595e44612c1353` | 1693 |
| `apps/api/src/dual_lineage/interrupts.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `3927c28d13ad13e1864a792507e7d44ab7836b9a` | 6480 |
| `apps/api/src/dual_lineage/learning/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `af169aea281e72527d796e3a77ec9e1df1de854a` | 2633 |
| `apps/api/src/dual_lineage/learning/calibration.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `0362e9abac263394dc967d3cda653952d87d2c37` | 2936 |
| `apps/api/src/dual_lineage/learning/export.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `7ba08decc2ebdd0baff2852a161e25e8b484ae4c` | 3250 |
| `apps/api/src/dual_lineage/learning/models.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `b919c56e953185c90c0a588ca0e9cfb02d6e3572` | 2007 |
| `apps/api/src/dual_lineage/learning/operational.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `45f559d41669aede79d1dd16a550d40fbda750fa` | 21018 |
| `apps/api/src/dual_lineage/learning/operational_cli.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `58131ccc0e94f76ff3cf6902ba5ace37e8dbbca7` | 1190 |
| `apps/api/src/dual_lineage/learning/operational_postgres.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `703043f893a56a46d17986acd8120f3492d36570` | 17146 |
| `apps/api/src/dual_lineage/learning/operational_readiness_cli.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ecf5c3bccb6e1873ff07c8243bc39b8e8235fde6` | 906 |
| `apps/api/src/dual_lineage/learning/operational_training.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d019ebb36df40e6db4f1cde2ba4c402472853883` | 20215 |
| `apps/api/src/dual_lineage/learning/operational_training_cli.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `6386ab57c23e51049255f96ee7bf4fe69b620439` | 2667 |
| `apps/api/src/dual_lineage/learning/promotion.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `c8035baba7e111c6a9b873a1a9cb7df39c3f0d12` | 3326 |
| `apps/api/src/dual_lineage/learning/shadow_worker.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `5f5703bcbf5e293146874b33c0f95ca4aff36963` | 4647 |
| `apps/api/src/dual_lineage/learning/synthetic.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `7aae305eaa091c3c456075f3940c488c29dc9fc2` | 9785 |
| `apps/api/src/dual_lineage/learning/training.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `1365e90ccb1f82562b6bc8a0ca14cf4db22caa48` | 22077 |
| `apps/api/src/dual_lineage/learning/training_cli.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `7db4bfb882e117fb030c653f64f958d78678ca28` | 2352 |
| `apps/api/src/dual_lineage/main.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `35f4137299c5d801552fb2890d4e4ae9a2bcf5b4` | 5444 |
| `apps/api/src/dual_lineage/observability/__init__.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `dbfa3d7023a1dddb892b72b4be5e7c721060b68c` | 1521 |
| `apps/api/src/dual_lineage/observability/cache_metrics.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `365a62fe2f3537877395118768bfc9ca06edfb25` | 901 |
| `apps/api/src/dual_lineage/observability/datadog.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `c8549906d9f6d52d19d377c9d3c7c950c42fcb3d` | 7470 |
| `apps/api/src/dual_lineage/observability/performance_metrics.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `ece5d88d1dd3afc03ca21e8951eff7176caab16a` | 10799 |
| `apps/api/src/dual_lineage/observability/provider_metrics.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `e3f926406d72012eaa428e4198f0bf0423d7b99f` | 21284 |
| `apps/api/src/dual_lineage/observability/release_evidence.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `0f1d3d44c0bdd57b53c2f89657477934f1044516` | 2646 |
| `apps/api/src/dual_lineage/observability/reliability.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `87b240bb30597c0b3e9407b678eb5d1b5bcbd5b0` | 6994 |
| `apps/api/src/dual_lineage/observability/runtime.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `a966101085a5f150074a737ca12fa92b25269071` | 18646 |
| `apps/api/src/dual_lineage/operational_route_gate.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `cee10e48abf2e0ce124fab1d2f5c2053495ffe07` | 10394 |
| `apps/api/src/dual_lineage/providers/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `61a5f03c266d71597213919163a511e4d570f02d` | 1243 |
| `apps/api/src/dual_lineage/providers/anthropic.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ad565cfc0daf37ee48e679fbb61054b38339974d` | 12483 |
| `apps/api/src/dual_lineage/providers/base.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `71c89bc93ddc4cda9d00103747a2667705f2a7c7` | 2314 |
| `apps/api/src/dual_lineage/providers/contracts.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `273d4718eefeed5784cb724989e40b13974e16dd` | 2893 |
| `apps/api/src/dual_lineage/providers/factory.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `60ac36bbe32dac6688cb19243ddd43d6923d2810` | 16545 |
| `apps/api/src/dual_lineage/providers/llamacpp.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `6655a22c2b87fa1a0a83b8e476ae79fb6ac5f7f4` | 13424 |
| `apps/api/src/dual_lineage/providers/openai_compatible.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `bedb69491ea7211f53a048d4c88a76f9a3b02af4` | 11941 |
| `apps/api/src/dual_lineage/providers/profiles.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `67d63167817658b1d154b6408cb2117d16335f20` | 4370 |
| `apps/api/src/dual_lineage/providers/registry.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `90821538632df266327a27f70dda51abe05c518c` | 3909 |
| `apps/api/src/dual_lineage/providers/vertex.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9799bd6ff88abc45ed7ff8db968a4184add7a386` | 10930 |
| `apps/api/src/dual_lineage/rag/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `f559bd2edcf6a0103a2952a9cacaf0c804cf77c1` | 209 |
| `apps/api/src/dual_lineage/rag/cache_policy.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `25debf5ca38a3f564f2275df22fcba0c5502ec70` | 630 |
| `apps/api/src/dual_lineage/rag/contracts.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `7060a41a425ba5483ae14c9ec739a5d9447dc49f` | 557 |
| `apps/api/src/dual_lineage/rag/embeddings.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `1ab0b7bb67dcebf5d3a5b7ea10edb1d5c4fc66ea` | 15748 |
| `apps/api/src/dual_lineage/rag/models.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `029db888712d97513ff92bd565f5a1f8c314c6e5` | 1515 |
| `apps/api/src/dual_lineage/rag/remote.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `f9cf4c435813d5b6dc8b5c96475b9b8f3316854f` | 11003 |
| `apps/api/src/dual_lineage/request_lifecycle.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `15ab54386bf706b406eb48a60b60438cfb72ecd3` | 1139 |
| `apps/api/src/dual_lineage/rollout.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `eb195b3c06748f2f117c731f85eb7d3ab86f78de` | 13133 |
| `apps/api/src/dual_lineage/route_health_store.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `102a333aa184d25946c6cf18b11dcff333b35bd7` | 6131 |
| `apps/api/src/dual_lineage/route_optimization.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `e73588e7dc53e5819190e8c3be8a9d3a7d8490d2` | 7738 |
| `apps/api/src/dual_lineage/routing.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `03c9befc3bf11b429b3161dd7eb55d9de748ae0f` | 20845 |
| `apps/api/src/dual_lineage/routing_planner.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `d434d1b75f02f47f33951a8e8b0cc34cc207bbea` | 11649 |
| `apps/api/src/dual_lineage/runtime.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `6bee16af04c2f8c083ea0fb5cc07cc79e1cfbe82` | 24562 |
| `apps/api/src/dual_lineage/sandbox/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `4bf9349f34693a981f619448a37fe9d7e4f0e803` | 2370 |
| `apps/api/src/dual_lineage/sandbox/client.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `13b029c7321efac4e543cab5cc94be0466614bd4` | 6427 |
| `apps/api/src/dual_lineage/sandbox/contracts.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9f93a341118202397d607cc833f2c6ea42add421` | 3889 |
| `apps/api/src/dual_lineage/sandbox/executor.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e22934f23cb9dd7b5ffd6391012d91a185f0e986` | 2037 |
| `apps/api/src/dual_lineage/security/__init__.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `8bdcf0c2245127ebe8636d86e24a6ddf73aab10c` | 452 |
| `apps/api/src/dual_lineage/security/rate_limit.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `014de1dbe2b1be66e2dcee130c29874c94904c7b` | 14190 |
| `apps/api/src/dual_lineage/shadow_route_review.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `91de51c5bddbb200d8c4b9e10912133c3a709c28` | 8661 |
| `apps/api/src/dual_lineage/spine/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d59c15548d2665b97c949f8ecf0a437cf0b7ce1a` | 1443 |
| `apps/api/src/dual_lineage/spine/agent_records.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `0624cdb96af929d6bb12efda922e68309725b83a` | 9548 |
| `apps/api/src/dual_lineage/spine/dev_tasks.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `dce58df1e92659f55bc8a71a249ae55c78d0fab9` | 4094 |
| `apps/api/src/dual_lineage/spine/events.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `c5a05e0993954120401765dbc021b6de74a6c902` | 4838 |
| `apps/api/src/dual_lineage/spine/service.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `531dc7ab0c46790abc42bef2f31b03420951b99b` | 22217 |
| `apps/api/src/dual_lineage/spine/state.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `181671b1a6d06817981b3ace8663cb33c4513dcf` | 7098 |
| `apps/api/src/dual_lineage/spine/store.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `519967b98a27d1c2dc62d2489ef5f4f115d22fa1` | 19456 |
| `apps/api/src/dual_lineage/streaming.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `2292637e72befcf747a2ffde822502af53fda416` | 3858 |
| `apps/api/src/dual_lineage/truth_gateway.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d4e29980b0164f6493b1ccc4ceeb3112d5baaa3c` | 3500 |
| `apps/api/src/provider_resilience/README.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ff72441416761a2afac3c570be0bc055ec88c3fb` | 717 |
| `apps/api/src/provider_resilience/__init__.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `b295d3f4c1c8988ba1297075c5dbaf1ed1c1820d` | 1211 |
| `apps/api/src/provider_resilience/adapter.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `95d9f0b345b5485811cbaafbf1fbeda545ab8a51` | 2660 |
| `apps/api/src/provider_resilience/breaker.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e63d5ace8e4786ccf70f771b743670246d1a68c8` | 5240 |
| `apps/api/src/provider_resilience/deadline.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `432a512fa97c47bfa7769e88f95ebb53ae0d13cd` | 824 |
| `apps/api/src/provider_resilience/errors.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `db4366b55692247fc43203619a867e50404902b6` | 5913 |
| `apps/api/src/provider_resilience/executor.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `639ecd5ec9f6f2f56b27496f586e6ad5d1a339a4` | 13809 |
| `apps/api/tests/conftest.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `3ba64b6c0e5de336a763d94239b715f267a84c36` | 1689 |
| `apps/api/tests/devpilot_support.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `fa8051960b9aced77633ed52f7ab416962265f45` | 2637 |
| `apps/api/tests/routing_support.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `b32bdaae9a2dc108be66ff7d6eda13bd3779080a` | 4790 |
| `apps/api/tests/test_action_confirmation.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `5d4bfc621b2446bfd3c07a19db9fb66c5198ade3` | 4022 |
| `apps/api/tests/test_action_gateway.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `ba49d161919efddefadd4817ffdcab60906a8a69` | 7829 |
| `apps/api/tests/test_actions_api.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `607d137142a8d91b67dc2be5d209053f9f5a368f` | 2395 |
| `apps/api/tests/test_actuator_boundary.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `56acb753cf5be631986aec27b28da363a17b39f4` | 2633 |
| `apps/api/tests/test_agent_api.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `49538f3e0ff861f94a300e87e3d11aaeee209ad2` | 5369 |
| `apps/api/tests/test_agent_loop.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `1860cc00a9782152d11e5289356349aeed364c5e` | 35711 |
| `apps/api/tests/test_agent_planner.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `a660f76308144fda5c52b3893d69440433fc3875` | 10286 |
| `apps/api/tests/test_agent_postgres.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `abc16970eab15fb9eb3ff510768641d24b5f081a` | 6899 |
| `apps/api/tests/test_agent_registry_adapter.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `62cea42a781fcf74c73ff530cc194e557da58811` | 3717 |
| `apps/api/tests/test_agent_registry_authorization.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `081a247635e6e71c3a70070e42ab8ce402b520e2` | 2307 |
| `apps/api/tests/test_agent_registry_bootstrap.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `95c8ae128660e1508b9ca1629665fb836468a6eb` | 562 |
| `apps/api/tests/test_agent_registry_contracts.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `b482f3c423d16f23aab7359372ecd8f71bb49091` | 2796 |
| `apps/api/tests/test_agent_registry_e2e.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9f7f8fb37f212fff4a620fc02adc49847a60c567` | 3566 |
| `apps/api/tests/test_agent_registry_execution.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `27c495a5e927ad2d578336f4e5a983eb9b181a99` | 7218 |
| `apps/api/tests/test_agent_registry_mcp.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `5247ae3b6c21416b1cba851f3f747e998aa2ffe2` | 1497 |
| `apps/api/tests/test_agent_registry_normalizer.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `5fbfd1cf02c81689c10ce0bd892601ef83fe4cc1` | 1137 |
| `apps/api/tests/test_agent_registry_publisher.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `dee9e850063df852890d47f36663d0d4a9ffed0c` | 5052 |
| `apps/api/tests/test_agent_registry_reconcile.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `65468da3ab566bf9595af174b840beff2288757e` | 1870 |
| `apps/api/tests/test_agent_registry_resources.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `59ea37b40073ada249068f997decfd7ebc1d0a02` | 1625 |
| `apps/api/tests/test_agent_registry_rollout.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `10e82da45783cd48b4e06b843114e6e95f5fbe6a` | 1596 |
| `apps/api/tests/test_agent_registry_runtime.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `968bb0ecb44c5de954127a06484b9485febcf174` | 2707 |
| `apps/api/tests/test_agent_registry_service.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `1127b73f560c4017e9828465e8dca75be1796e89` | 3952 |
| `apps/api/tests/test_agent_registry_shadow.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `056ee78055b8651f0f8b6093aa04bef5ed37a627` | 2977 |
| `apps/api/tests/test_agent_registry_spine.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `6eb27fd1a60f35f350adf5766a8aacb6d1e90f45` | 1331 |
| `apps/api/tests/test_agent_registry_status.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `7293312d2e5921d9f4fd03d3a6b0cd8e137df225` | 2513 |
| `apps/api/tests/test_aliyun_registration_diagnostics.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `10ba9fa32c7238240d00c94cb9b04f291966ecda` | 1966 |
| `apps/api/tests/test_anthropic_prompt_cache.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `0f3d6891f629e3f06d33fde76aaeb19c885acacc` | 3259 |
| `apps/api/tests/test_benchmark_runner.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `1dea55f80868f142d198b8f5037c0d67ccdbe5d6` | 3819 |
| `apps/api/tests/test_benchmark_stats.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e64c552ebdae36154c303dc8df5881547dc99cb3` | 995 |
| `apps/api/tests/test_bootstrap_api_env.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `367388fc5522c8eb5ca0e579614d3bc9479dad63` | 1994 |
| `apps/api/tests/test_buffered_result_events.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `78154ce7e6d7fcd015cedd0fe896544884c5397a` | 2294 |
| `apps/api/tests/test_cache_metrics.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `fef775b26b4a46b1d633eff02d0ea2684e2354a3` | 970 |
| `apps/api/tests/test_ci_database_guard.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `acacee510bcf029daa7ddb4b6d0c73d5fc2be134` | 3476 |
| `apps/api/tests/test_cloudflare_zero_spend_audit.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `f0ab8fc9f60c5d85039b639fdfde48e3f7b1f473` | 2516 |
| `apps/api/tests/test_cloudrun_staging_config.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `05b0aff891a5b697d60ca884af8f20cd4e91b875` | 3938 |
| `apps/api/tests/test_cognition_api.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `eef5fc3fdc4146f86bfd9d756d10fdf2f0b2f553` | 15748 |
| `apps/api/tests/test_compute_client.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `fe9d5550c95e265a1ab48eded7b5e21f9093fea7` | 2395 |
| `apps/api/tests/test_compute_pool.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `931536ddca505ebb497f00b9dffb119241b4f4b9` | 1221 |
| `apps/api/tests/test_compute_registry.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `a5804548f164e8fa45b60075f7f2a71854133c3c` | 13793 |
| `apps/api/tests/test_compute_security.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `5c2cb828765b3ec34366732e7def3a1527833ff9` | 6440 |
| `apps/api/tests/test_coordinator.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `f14cfcb4263fd05815714a719faab4e885b0f626` | 26280 |
| `apps/api/tests/test_critic_provider_routing.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `550955a5e42610d8667ec1be5dbd3e35fb689478` | 4479 |
| `apps/api/tests/test_database_migrations.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `f8d88a92313149e554b193eff0a822e3daf5d2c9` | 5776 |
| `apps/api/tests/test_datadog_observability.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `bdd99900758326f46fe2bd3ebcd7c0531df96187` | 5184 |
| `apps/api/tests/test_db_backup.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `84c43aa4311ffac68e8fb99bdb635e8f075ca4b3` | 5211 |
| `apps/api/tests/test_db_backup_freshness.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `a59e057007d1cbb893a2d53d76aee8f88020678e` | 4260 |
| `apps/api/tests/test_db_cli_schema_check.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `10df7e514bc15ce42fdf9b343e43e27322295355` | 1162 |
| `apps/api/tests/test_db_migration_serialization.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `49263ebedd0b75f93d8907c6a7048a13e77266bc` | 2379 |
| `apps/api/tests/test_db_rehearse_recovery.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `c7ae7a75694f63e87bf91656eb2ef04001fe7040` | 5603 |
| `apps/api/tests/test_db_restore_verify.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `4f73b7103dddbac19fee9c5c2a3a7ec5d7de97df` | 4882 |
| `apps/api/tests/test_devpilot_contract.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `545e645470604a77de4d10434e8c3ac8531dbf39` | 20692 |
| `apps/api/tests/test_devpilot_e2e_postgres.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `21b62cb1ce37a23d005ef50bde9b274b5dc65c9b` | 1971 |
| `apps/api/tests/test_devpilot_e2e_script.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9c6c418b3afd1975a93ef390f6e13578241373f6` | 2445 |
| `apps/api/tests/test_devpilot_ingest.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `3af0a60335d2d0d5cc068eaeff3de12d6139cbe5` | 9881 |
| `apps/api/tests/test_devpilot_patch.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `e806d1282f4e099904fa2b8ab0794f1c88ec90ab` | 17586 |
| `apps/api/tests/test_devpilot_review.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `cbba9c3c2d952c7eee5ce9eb109c18fd6a3ee283` | 8526 |
| `apps/api/tests/test_devpilot_tasks.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `275b970951afd443115df7fc555362a6f5f7d5eb` | 14330 |
| `apps/api/tests/test_devpilot_tasks_postgres.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `eb94186cf546290f0061b33417a61a39afe027de` | 5479 |
| `apps/api/tests/test_devpilot_tools.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `9ae54e4513f54b3d49b60a4af22d36a0188dded4` | 17206 |
| `apps/api/tests/test_devpilot_workflow.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e5ff74dc70fe251adcc2abf6a09a6875a6874640` | 7129 |
| `apps/api/tests/test_external_bridge_governance.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `597dd1780db26bf14a730b1c8f29f9143811b096` | 16909 |
| `apps/api/tests/test_first_party_shadow.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `896d8bc707f00c8a3888620e0afbe77897514857` | 967 |
| `apps/api/tests/test_grounding_loop.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e13220de65f8d34e63fc35b1095e8ed6f14f073e` | 4303 |
| `apps/api/tests/test_health.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `a394d9a6de8b2f67fc3c7bc8441efa930b4be381` | 321 |
| `apps/api/tests/test_heavy_failover.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `14c2f681be9ad89f7c4658fb1a113cdefc827072` | 14826 |
| `apps/api/tests/test_heavy_routing.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `21e217bc1b4d0d76ae5df9c53e02692de554e28d` | 7038 |
| `apps/api/tests/test_interrupts.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `7f1eef7675083e6a647a7f0c95b89a2e6efd41c3` | 4448 |
| `apps/api/tests/test_jev_cloudflare_route.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `77b58a36ad05f8a52660dcbed3f8ca8ab3692a7e` | 4073 |
| `apps/api/tests/test_jev_coordinator_audit.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `36c7e426703d5263c77a639db5366d1e645a18dd` | 3749 |
| `apps/api/tests/test_jev_p0_authority_baseline.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `244423fa5c7e04bc8cad9c44a4c17a5b37e61532` | 6626 |
| `apps/api/tests/test_jev_p1_adapter.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `b14681b0ff74cba400b9c80cf87edc69fda242ae` | 6189 |
| `apps/api/tests/test_jev_p2_observation.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `b7f05ed717769b11e8142a8470d463a32ad1d1ba` | 6847 |
| `apps/api/tests/test_jev_p3_evidence.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9ab9b187949b4b7c5fcfba7408da4b2d5e77484a` | 3705 |
| `apps/api/tests/test_jev_spine.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `a004f79e10bb86860494e086d881a92fcf33299f` | 1583 |
| `apps/api/tests/test_jev_vercel_credit_route.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `6d6bb41860efd9ed5a2ffd5e6b61034c52a8724b` | 5350 |
| `apps/api/tests/test_jev_vercel_runtime.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `0d45249abc1ba11ad7694f90621fc61d89a52039` | 2300 |
| `apps/api/tests/test_jev_zen_route.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `86497ea6382fc782556c1f600933cbb3d4573ab4` | 6146 |
| `apps/api/tests/test_learning_data.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `5f166c967a691ccb58832212f96aff6cd1c6a11d` | 4249 |
| `apps/api/tests/test_live_smoke_script.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `08a45df10a95bb082ccac388c71f2b2813ea8f18` | 7113 |
| `apps/api/tests/test_llamacpp_provider.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `1e93d5eea83398f32a7e409975f897d0751f8883` | 6491 |
| `apps/api/tests/test_minilm_drift_check.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `b111ef5208631fec8a360cdae649b92100e9e205` | 15892 |
| `apps/api/tests/test_minilm_promotion.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `bb5e9fb51302e8b9fa7ac4d8cd1ac43a004ca296` | 7086 |
| `apps/api/tests/test_minilm_training.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `1b1be6d46eeccc0a9426e7f3fffab7c31a55a988` | 7119 |
| `apps/api/tests/test_node_agent.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `7b44d722f3e0d9abcd6c868a3c8043599577690e` | 20973 |
| `apps/api/tests/test_observability_postgres.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `77d50ee62d23350cbe9b15109dc3104b71e13fe8` | 3711 |
| `apps/api/tests/test_observability_runtime.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d81cd7ae953288bb008df6a12c8aa224aaf42de1` | 4013 |
| `apps/api/tests/test_octopus_ci_config.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `9530686c2cba30d540d426dc7a9d3d5e4b965457` | 9026 |
| `apps/api/tests/test_openai_compatible_role_provider.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `13496696e913fa5c9e61c78aa62a515778d9c8e5` | 10491 |
| `apps/api/tests/test_operational_learning.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `9fba4072667795118e24e38ca716eefbacf2d07e` | 18802 |
| `apps/api/tests/test_operational_postgres.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `de44854c961c8592f6a47d5fe513d55cc23006cc` | 4759 |
| `apps/api/tests/test_operational_route_gate.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9b28b4aee68f37dd9fa2cda73db2d5d77d65d0f4` | 4843 |
| `apps/api/tests/test_operational_route_gate_cli.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `f874af8f2e1799d967d58b43decbd0da1232c6ab` | 3630 |
| `apps/api/tests/test_operational_training.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `36b256374575d5facad3cdd368bea9add0c8add3` | 5831 |
| `apps/api/tests/test_oracle_mcp_materialization.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `112584079e5f700833986126913b0f9093c14666` | 4739 |
| `apps/api/tests/test_oracle_workflow_restart_policy.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `0983a26598d7345dea0d81329093b2bc1e1ffd64` | 1918 |
| `apps/api/tests/test_performance_metrics.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `6ab4ff00ca6d31d438e8016037ed6473db040c1b` | 1448 |
| `apps/api/tests/test_pg_env_isolation.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `47a9c2a7917af0ae154c14d63ae304df093d8d6e` | 1381 |
| `apps/api/tests/test_provider_contracts.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `d2376581ed3b745750ea0691df2b9951ca75c227` | 932 |
| `apps/api/tests/test_provider_factory.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `4892bbc6fc2ee7e6d69183f0fbe12bdfcb76a418` | 14062 |
| `apps/api/tests/test_provider_failure_contract.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `d7b815c13e937a0806888a859b5ccf6c7f43c5da` | 5256 |
| `apps/api/tests/test_provider_metrics.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `bf94e3b23d5d13827ae18fc63fc43411ede03960` | 6896 |
| `apps/api/tests/test_provider_reliability.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `3f9e86ca0f21a88284b2f21f3e949753c78c8487` | 3973 |
| `apps/api/tests/test_provider_resilience.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e41b40cab90b7144b5013d53bf0abd2bb3f06fa3` | 7255 |
| `apps/api/tests/test_provider_role_registry.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `93fb11e2a7bd3bf558f116d69af8029e331beded` | 3286 |
| `apps/api/tests/test_provision_cloudflare_jev_gateway.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9fc888bd02b04d590d2c3837c39e7b878d05888b` | 4061 |
| `apps/api/tests/test_rag.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d60e9b9e7c02685c03a3a076777450dfa8212d26` | 4050 |
| `apps/api/tests/test_rag_cache_policy.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `3c90cff7d099bb6afa8f32f8db8f1d06d4dff226` | 758 |
| `apps/api/tests/test_rag_embedding_cache.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `0255e9ab2ea61ec2a4c8fc2a84fb7a085483e368` | 2761 |
| `apps/api/tests/test_rag_embeddings.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `952371306e2bf6c1635dbbf2848be2dc3cca44a2` | 17302 |
| `apps/api/tests/test_rag_grounding.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `0463dc869732aa7e316fc5415ed3cf977c51ac4e` | 3667 |
| `apps/api/tests/test_rag_ownership_boundary.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9aea58e01214e1c8d0a5810acf4f043b5695cf61` | 1689 |
| `apps/api/tests/test_rag_remote.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `6935a9aad8957d61a20dc2ca2267f6c51018e57b` | 9981 |
| `apps/api/tests/test_rate_limit.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `38e3b997c34ad69b3e9128446a4d2744d252919c` | 7579 |
| `apps/api/tests/test_rate_limit_postgres.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e2a016bd357fde48c75405b6af13b7e5bb1ab609` | 2500 |
| `apps/api/tests/test_release_gate.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ef6b09f8f438ef1a2b319ba4a6b26d56e6396997` | 2662 |
| `apps/api/tests/test_remote_shadow_runtime.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d6a71a97e3cc02ac3658485c349951eff6ce1c6a` | 5329 |
| `apps/api/tests/test_request_lifecycle.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `bb1563d754a30694e3feb395b3f8154aefe7148f` | 1222 |
| `apps/api/tests/test_resilience_hardening.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `83071db5213f30668f99236363cb0b18d4c0c428` | 6042 |
| `apps/api/tests/test_route_health_postgres.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `0a5fc6b44ab190a2d4bfddd074bc7b0b7ba19e07` | 4177 |
| `apps/api/tests/test_route_optimization.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `e872456188656f46fb4275d2424d9283fe127be7` | 5979 |
| `apps/api/tests/test_routing_api.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ea534d26fc40dbb492f952a8aaaedec4a2faf3ec` | 6375 |
| `apps/api/tests/test_routing_coordinator.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `121f3034275b13515145d1c736ee2053a85d1d15` | 9109 |
| `apps/api/tests/test_routing_fallback.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `cc63854d95446ee0a6af499c6ac49a13d2ebbcf8` | 16505 |
| `apps/api/tests/test_routing_fixes.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `7917c1427579553cf7eee772cdf7c6825f0c4d6e` | 5074 |
| `apps/api/tests/test_routing_policy.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `94cfb2b024dc292a0e4c74efab03c6417a6e1e1b` | 12419 |
| `apps/api/tests/test_routing_rollout.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `cbdb9e940c0d3d4fba0ccf168091e8744fa77320` | 9992 |
| `apps/api/tests/test_ruby_client_contract.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `162c5d2965a0ab4c35f86067e6b815df2a1568e6` | 3619 |
| `apps/api/tests/test_runtime_db_targets.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `c32658718d7a712e9ad3f5afc1495c3fc7317cfa` | 2700 |
| `apps/api/tests/test_runtime_observability_api.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `285ff62a65776e9092379832044149637bc5502b` | 13533 |
| `apps/api/tests/test_runtime_status_api.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `3f86a360bde172f640fa29d4fe7b819399b3d0ef` | 5139 |
| `apps/api/tests/test_safe_tools.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `4816f36d7706e3f20cfa9e158cadf8e8accc6de9` | 2579 |
| `apps/api/tests/test_sandbox_gateway.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `70ec53fb5a399a7fed9ad8f8ba3abeea15b259f6` | 10170 |
| `apps/api/tests/test_sandbox_worker_contract.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `45f102b0ccd0e3bcb929f25156d7e62bf40f5bd1` | 4142 |
| `apps/api/tests/test_security_headers.py` | LEGACY_ONLY | — | ayahos-core (semantic review) | `0668788b6bade933801a58df8570035d6c05aa8f` | 604 |
| `apps/api/tests/test_shadow_route_gate_cli.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `7ca5c7c66d5529b1b94aad25bfaaba458e5888b8` | 3820 |
| `apps/api/tests/test_shadow_route_review.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `46d108d0a1ca732df6d5ee2f313617d488efed9c` | 5500 |
| `apps/api/tests/test_shadow_worker.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `0cfabfed6b0ebb1888d7c2a4b646cb71053210c3` | 3215 |
| `apps/api/tests/test_shared_spine.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `25bc026289639fe835eb7bb938ff93fffe8cde0f` | 9511 |
| `apps/api/tests/test_simplify_regressions.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `daebedaaa8e2f455b63f257a956881a16b610ccb` | 1200 |
| `apps/api/tests/test_spine_postgres.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `d718c3b58f2849b241e10ebb4910cff5daada708` | 9356 |
| `apps/api/tests/test_sse_transport.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `5a01e3241ffcc6954c76ebb9be247b7e61e3b1e3` | 1439 |
| `apps/api/tests/test_statistical_evidence_cli.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `39912bacd322822cb782642bb302c14c327f3565` | 3652 |
| `apps/api/tests/test_statistical_evidence_gates.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `72e267f170484882ebd4af3b5a7095c21a47095c` | 5327 |
| `apps/api/tests/test_streaming_runtime.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `1d633623bd03c9ffae79e4e4de165e8c5a98cbed` | 12157 |
| `apps/api/tests/test_tool_dependency_graph.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ddcbda92f14f6051b2e8d7ad35993a4496a15479` | 10010 |
| `apps/api/tests/test_truth_gateway.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `3caf2692faef0168a1115cf4836897b7ce4e8a5d` | 3050 |
| `apps/api/tests/test_undermind_critic.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `138c9799b790904af5df48b8d44104ef995d6e58` | 5194 |
| `apps/api/tests/test_undermind_policy.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `bb742054c76b2ff4d6cf499d95857044019c01a6` | 5074 |
| `apps/api/tests/test_undermind_rag.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `0dce8d53544991dd0d5f7c6b3e6cb3fb97ff9400` | 13783 |
| `apps/api/tests/test_undermind_shadow.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `a9e3ad2738775a91904af60c902d073985f70dab` | 10513 |
| `apps/api/tests/test_vertex_provider.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `de2ff94fc89ee13e712663ccf4521ab588d2d468` | 1604 |
| `apps/api/tests/test_weight_inventory.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `01ee6b065ba69652d219276a4791803e7245a874` | 7433 |
| `apps/api/tests/test_workflow_inbox_api.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `6b256a9b82dc35431689cb3990bf7b1a0d910363` | 2667 |
| `apps/control-ruby/Gemfile` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `c88087ece7a738955063a438f17284efc05b3f0f` | 189 |
| `apps/control-ruby/Gemfile.lock` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `b664e0531585cee0fa107e6e2b763df29d1a945a` | 970 |
| `apps/control-ruby/Rakefile` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `046ff589457a0100aa85dcb7b279810c0d186cda` | 138 |
| `apps/control-ruby/app.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `80aa0c264fc427d292e9e6a550dc81baf08f3a35` | 6610 |
| `apps/control-ruby/config.ru` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `78d55c31c1216bfe070108080d135db91680a168` | 85 |
| `apps/control-ruby/config/puma.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `0ca481660128838fe00d9a6b7514c170008167cc` | 452 |
| `apps/control-ruby/lib/circuit_breaker.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `8075757383baa4a3238419aaf965cc57a7bb83c7` | 1241 |
| `apps/control-ruby/lib/request_boundary.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `976f28300122a2dd7edfb01cd165491e634959d8` | 1818 |
| `apps/control-ruby/lib/transport_metrics.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `270b74bd51856746d6166ff28b6efad167784cc7` | 1262 |
| `apps/control-ruby/lib/transport_state.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `476d86d660ee55c451ff7474f5d20d152b53a975` | 616 |
| `apps/control-ruby/lib/upstream_client.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `dd2f230e701559471024c10da82811dbd6f90f55` | 7848 |
| `apps/control-ruby/test/controller_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `41116757da0c280dc38bd6439cae10d41f69e5eb` | 8051 |
| `apps/control-ruby/test/request_boundary_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `10446e83d06391de9997d5e0b0c0c3348542ec65` | 2394 |
| `apps/control-ruby/test/transport_edge_test.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `590de4f603362c75a8b2267ab4b192e44df5f354` | 2606 |
| `apps/rag-ruby/.ruby-version` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `7919852fe1049d84c6be9e736751ce61d4ebff7f` | 6 |
| `apps/rag-ruby/Gemfile` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `149ad1157071e41b599a72a0ade840e34520edfa` | 265 |
| `apps/rag-ruby/Gemfile.lock` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `d24bea77b2f0e740b7c2d1cc66e02d706db90c22` | 1182 |
| `apps/rag-ruby/Rakefile` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `b31164684388d95cd86ef9edc42ab171844311e2` | 145 |
| `apps/rag-ruby/app.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `7051b290ba94fb795487690bda1c7c07fa7d4c9c` | 4853 |
| `apps/rag-ruby/config.ru` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `5255355a35625351a45ae8f8c77d4d8fcc3d7f2e` | 39 |
| `apps/rag-ruby/config/puma.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `f115d2429831c1640c32850e8f5d22f25fb5542e` | 101 |
| `apps/rag-ruby/lib/rag_service.rb` | SAME_PATH_DIVERGENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `f8437a0828e9c70e051061a0e8b363c72e534518` | 14311 |
| `apps/rag-ruby/test/live_rag_smoke_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `46b3f8c25334e49918840e60e5cfcf65f3d9322a` | 2577 |
| `apps/rag-ruby/test/migrated_schema_test.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `24b571527a77a8709e5a4808e2f886d37c8fbe0c` | 4699 |
| `apps/rag-ruby/test/pgvector_test.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `a7023e3d750063582e0c70b31ac54e942fa6dbca` | 6143 |
| `apps/rag-ruby/test/rag_test.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `9c09f43227d5c0730f87a639a76a4cf81c38c77c` | 15183 |
| `apps/ruby_worker/Gemfile` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `9f360f470158d60d006cae6d22ea0281638556c8` | 261 |
| `apps/ruby_worker/Gemfile.lock` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `1305bc843f0ffbb62c3196a7f85d7fbeb82af888` | 380 |
| `apps/ruby_worker/README.md` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `0412e8b9f273f8a30b0c6c3dcb029f8fdb9bc623` | 15442 |
| `apps/ruby_worker/Rakefile` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `1c89bb805b369e2ce2b42c3997ee20635a65d9b4` | 178 |
| `apps/ruby_worker/bin/goblin-workflow` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `00af47004643c829527413d9491eea0f89d9a1ce` | 7746 |
| `apps/ruby_worker/config.ru` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `201a31acbfeee3fe89d4b44f42730f01e3b62e0e` | 554 |
| `apps/ruby_worker/contract/openapi.json` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `1dc9c019a28df7c08b85f209caa6a14079af02c2` | 85781 |
| `apps/ruby_worker/lib/goblin_workflow/api_client.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `a12f0a2ef6a67f1dd3989ceee6acf01598f388b9` | 11597 |
| `apps/ruby_worker/lib/goblin_workflow/command_plan.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `5b4871bb59a265a5474c21144150a4d265d2efc4` | 1969 |
| `apps/ruby_worker/lib/goblin_workflow/contract.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `58ad8cd05f0182055ac80926b47ccafae0ae3d44` | 14000 |
| `apps/ruby_worker/lib/goblin_workflow/deployment_verifier.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `e888850c37194253be77f35a6e5d7cc40f3014c5` | 1638 |
| `apps/ruby_worker/lib/goblin_workflow/generated/api_v1.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `e6164c0afcb05d2c9a6f8b81d0ed5603dfd5e860` | 41382 |
| `apps/ruby_worker/lib/goblin_workflow/http_client.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `2a1faaa578e291dc6d37c75211eb9540fdebbdb6` | 1976 |
| `apps/ruby_worker/lib/goblin_workflow/ingestion_api.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `3ebd9dd9a5b272bf37e0a7f9421fad330f3269a1` | 9564 |
| `apps/ruby_worker/lib/goblin_workflow/ingestion_connectors.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `fddd337ba78a6152527e1797c73df9ab99565b2c` | 531 |
| `apps/ruby_worker/lib/goblin_workflow/ingestion_identity.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `17ff4c4697f182ec02edc4f77bbcddcf84b5d685` | 1538 |
| `apps/ruby_worker/lib/goblin_workflow/job.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `1a55b431f78a1c794b6ce242f22d9037450f767b` | 3742 |
| `apps/ruby_worker/lib/goblin_workflow/observability.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `a38b39a040505a5ecb411fce5ef4b856fecf62ff` | 769 |
| `apps/ruby_worker/lib/goblin_workflow/postgres_queue.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `a574d7582a2823e6d8ecaf2d79d6bfa49b73e5db` | 16905 |
| `apps/ruby_worker/lib/goblin_workflow/provider_metrics_gate.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `443aa1cbb55016e389a249f922940fb1086bdc76` | 1094 |
| `apps/ruby_worker/lib/goblin_workflow/queue.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `578f93d0d26431b9e5cf50425941e63084d30714` | 12200 |
| `apps/ruby_worker/lib/goblin_workflow/queue_file_storage.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `d28bbf4f29bb3256d3c2b38657e16b7f327c859e` | 1559 |
| `apps/ruby_worker/lib/goblin_workflow/rag_ingestion.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `d86b8a69277a65c0d064a61b95ff9ecce681d9bb` | 14891 |
| `apps/ruby_worker/lib/goblin_workflow/registry_reconciliation.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `ce2cd21b95b145f833fd781ebf926b9246d1bf0c` | 2163 |
| `apps/ruby_worker/lib/goblin_workflow/retry_policy.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `d586b7d5d86cbffc5ab3316de5a4c605b64af1ee` | 3115 |
| `apps/ruby_worker/lib/goblin_workflow/runner.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `ecb851cc7c6a77221ff4dbab316c500323ae4562` | 16151 |
| `apps/ruby_worker/lib/goblin_workflow/scheduler.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `ebc2bb1a8329d1f6c240744c2e8bc6817c95094e` | 3149 |
| `apps/ruby_worker/lib/goblin_workflow/upload_policy.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `58fbd644a1026def538585e63be6ea56cef60427` | 761 |
| `apps/ruby_worker/lib/goblin_workflow/webhooks.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `410b31ce5ab52cfc285feef37efe80b55b23691b` | 9493 |
| `apps/ruby_worker/lib/goblin_workflow/worker.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `2dba68f2f247b3523ba13943351a583e2afad278` | 2540 |
| `apps/ruby_worker/test/api_client_test.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `8b38f19b3922e5a865a44a267bc2f89c269c4af2` | 6303 |
| `apps/ruby_worker/test/command_plan_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `0acb91983d1ad96abd719c9f2ad4ce3ae7c7cc34` | 2401 |
| `apps/ruby_worker/test/contract_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `2896f0f530f281d87fcd2e141d96e5b10c3779b4` | 15162 |
| `apps/ruby_worker/test/ingestion_api_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `95c1cb7544e01c6abefc3f39337c39aab1257bbe` | 8172 |
| `apps/ruby_worker/test/ingestion_identity_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `8764940cf3666d90d37c5a03b0c4cf91660aa83b` | 2870 |
| `apps/ruby_worker/test/job_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `d89e69b41bd398d84b70cfa0413cb1b7dc791fa9` | 1286 |
| `apps/ruby_worker/test/postgres_queue_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `12ec61ac32e5aa505bb9ef03e126ffe69b693259` | 5523 |
| `apps/ruby_worker/test/python_api_contract_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `e50f97b5d8021ddc3c81d11ff567317865ab3a84` | 4269 |
| `apps/ruby_worker/test/queue_file_storage_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `1cab66d06dd43704b8ccf4663d94db7f999b81fa` | 2684 |
| `apps/ruby_worker/test/queue_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `ba275233a7787ef776a73a65668be926745e5b17` | 13067 |
| `apps/ruby_worker/test/rag_ingestion_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `c12fb5edeecbb43cd1ce215976f9d9d8f10ad61f` | 9045 |
| `apps/ruby_worker/test/registry_reconciliation_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `332920a5f36e9cfea7331416eb9d85c4b0a121f2` | 2350 |
| `apps/ruby_worker/test/runner_test.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `90950a2cf4dd3bb6c460186f2b633d87728a3db4` | 10421 |
| `apps/ruby_worker/test/scheduler_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `baed20d3fd6b1f8322029664a5435f36a13ce109` | 1721 |
| `apps/ruby_worker/test/support/api_stack.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `29936d2a8cb81962f51456cc7212f1e9100ed552` | 5248 |
| `apps/ruby_worker/test/support/integration_gate.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `dc8490f3bf615361c6e1109ac9b00c746fa5f438` | 426 |
| `apps/ruby_worker/test/webhooks_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `569b9e13dcc53bf76d338264fc460b972db67314` | 8037 |
| `apps/ruby_worker/test/workflow_delivery_test.rb` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `c2d0900bfde6c900c73c73fd7c83381a03314e1b` | 5476 |
| `apps/sandbox_worker/pyproject.toml` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `a73bd32cfb9e2c7c51c34ae3d58a8c5810e318dd` | 593 |
| `apps/sandbox_worker/sandbox_worker/__init__.py` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `0dfe5c01caae3bc6a827a8a7cd0701703fa8a85a` | 332 |
| `apps/sandbox_worker/sandbox_worker/docker_backend.py` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `fac5453e03381a918e3e069db9833a8222e61088` | 12377 |
| `apps/sandbox_worker/sandbox_worker/protocol.py` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `37eb2d288aa469e395a4c8ec5fd30f6fe38bd506` | 6530 |
| `apps/sandbox_worker/sandbox_worker/runner.py` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `3406b32b61a4548a4d190f9b6e06da6a4ec08840` | 6859 |
| `apps/sandbox_worker/sandbox_worker/server.py` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `a1dce4028b675c7db27999cad17d05a300c73c43` | 8187 |
| `apps/sandbox_worker/tests/test_docker_backend.py` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `493c43478900bd910e116771340b5d1a22421e90` | 7969 |
| `apps/sandbox_worker/tests/test_e2e_gvisor.py` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `9e75c4397c6ba780feeec184ff18113fcb50522c` | 3935 |
| `apps/sandbox_worker/tests/test_protocol.py` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `c809d4a4e61af5ee03a848bab87c74168a90ba24` | 2799 |
| `apps/sandbox_worker/tests/test_runner.py` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `3d57fcbb5a8251d3ba74636b85ca0656e86c12d2` | 2441 |
| `apps/sandbox_worker/tests/test_server.py` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `381cdd3113d962567fadb902d0f2d4e3561fee83` | 5977 |
| `apps/site/.gitignore` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `6a6ed89b71f2d9ffd2e97f849fb85e21b02b6671` | 681 |
| `apps/site/README.md` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `3322f7df264d9d01edcc39945f24edc848202d62` | 4189 |
| `apps/site/eslint.config.mjs` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `853225fde16d477480f0a0b57fcf8ef18206a15a` | 600 |
| `apps/site/functions/api/build.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `336ba7176ea1f833b3b3bacd6a69a6b127486cbf` | 681 |
| `apps/site/functions/api/chat.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `bf0799a6b11bcda2c46acc71d73737a93763f835` | 963 |
| `apps/site/next.config.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `05eceb6050715b41569cc71cf5e61fe7fd838713` | 411 |
| `apps/site/package.json` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `8309e3f678c5e134edd1dbf585c0c3cdf0eaff83` | 1118 |
| `apps/site/playwright.config.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `f0b0ffef479b841de7cdcbd5aabf42fa6979aed1` | 1031 |
| `apps/site/public/_headers` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `9b73c2f2e11ed287f249150952b6a232c5cfc25f` | 908 |
| `apps/site/public/_redirects` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `ba44441923a668e9b722311d1e574748631524fd` | 211 |
| `apps/site/public/apple-touch-icon.png` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `ae3757e3dcdedddcaf177052043c7750a12b3e70` | 17624 |
| `apps/site/public/dual-lineage-mark.svg` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `4aa3834680da25a2dd2fbcf088450d611554e1f9` | 2480 |
| `apps/site/public/og-image.png` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `0d1212a465866ae7bea9c33185e78317cc1516dd` | 82564 |
| `apps/site/scripts/og-card.html` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `e9abd31d41b95479759d611b3cdfa2f66ac9af43` | 3899 |
| `apps/site/scripts/write-build-info.mjs` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `308f1764cf0fb18e86be911dabe508ccb0645b76` | 1871 |
| `apps/site/src/app/error.tsx` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `6250dc3ac7b707f4d8f04ffd4a3dc33a04b3ac21` | 760 |
| `apps/site/src/app/favicon.ico` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `718d6fea4835ec2d246af9800eddb7ffb276240c` | 25931 |
| `apps/site/src/app/globals.css` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `996d1b0f4f6e4a46f402cd2fbae97903e4d47dd1` | 41722 |
| `apps/site/src/app/layout.tsx` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `9bea5829e5ebd397373de36e7b26adbdb95f93d7` | 2330 |
| `apps/site/src/app/loading.tsx` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `980d5c91a2281e7a03fc5524c48bb7e94e96d32d` | 229 |
| `apps/site/src/app/manifest.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `a5adf7a40ecb802fa9a99b67c5f177187efa1493` | 722 |
| `apps/site/src/app/not-found.tsx` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `2666239c831bd1e7603d176473f9f06abeb45168` | 319 |
| `apps/site/src/app/page.tsx` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `b66d5c19c8ed91cf95c52a9e1643964fb21ebb33` | 203 |
| `apps/site/src/app/robots.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `d7eb2c188b92bf13502332d16033672b65add73f` | 449 |
| `apps/site/src/app/share-metadata.contract.test.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `d8efb0a375b8feab1891fb92f3d5864cc8bfc5b8` | 1720 |
| `apps/site/src/components/ErrorBoundary.tsx` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `4eb77ee48ac0b8862c6c13254d48e1ec46e7175a` | 1571 |
| `apps/site/src/components/PublicChat.tsx` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `fb344764f12a6f0504e35ac9ee9eeaa672e4fea7` | 46772 |
| `apps/site/src/components/ResponseInspector.tsx` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `4109eefa43e0d2377ced26bd38ad58f0ad50c5d9` | 4800 |
| `apps/site/src/components/RichText.test.tsx` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `ea9d16177d6b3bc4fc5cc31ff8acfcff7ae2e591` | 2500 |
| `apps/site/src/components/RichText.tsx` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `844262d595906900d2f48756fa5668a338848f2d` | 8177 |
| `apps/site/src/components/a11y-polish.contract.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `0b5b7e79bb8b7e276fb687f9a485e5946872532c` | 1792 |
| `apps/site/src/components/conversation-exit-persistence.contract.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `067ec9dc11791a92977aaee8da574f221aa1f22c` | 1061 |
| `apps/site/src/components/error-resilience.contract.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `815c9e53175b3579a17fccc2b8d86d52b2e0c4ea` | 1470 |
| `apps/site/src/components/learning-consent.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `5ab18534fa3558a46def221e7761d7692f6193ad` | 1302 |
| `apps/site/src/components/perf.contract.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `e91e16ba6a3934c7290916c5da92b87117ea4a8e` | 1064 |
| `apps/site/src/components/retry-consent.contract.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `1faf044fc762c7878ab798fb88df7915b5802f7a` | 1906 |
| `apps/site/src/components/sprint1-chat.contract.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `3aa7e3f4fb6c526c8856b2a25803b2da39ddbb32` | 2600 |
| `apps/site/src/components/sprint2-conversation.contract.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `a22a3092f9979d7a41a2f1dca1861a0632883804` | 1879 |
| `apps/site/src/components/sprint3-inspector-layout.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `58f003c78db62d008f12bef4e6b2048f4f1062dd` | 796 |
| `apps/site/src/components/sprint3-metrics.contract.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `bdb293b9b7afb30d48d8231593735852d131e26c` | 1844 |
| `apps/site/src/components/sprint3-progress.contract.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `7e1e2348ccf62d2b164ddd7f652022d68cfac655` | 1964 |
| `apps/site/src/lib/backup-fallback.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `9425b363815ce532dc2194120013bf0b6454834e` | 1755 |
| `apps/site/src/lib/backup-fallback.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `4f28d437645e18c0d0b675e32c9f5f828713df56` | 550 |
| `apps/site/src/lib/chat-announcement.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `6e9b0c1711b7938d24b81a06031dcc7bc2502484` | 887 |
| `apps/site/src/lib/chat-announcement.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `79cc64404205338e6cbe7a73526d948831eb43de` | 694 |
| `apps/site/src/lib/chat-inactivity.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `7ca492bc72698147b944032733a042fcef586cc6` | 1647 |
| `apps/site/src/lib/chat-inactivity.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `1c8beb693c43feda5b1e8aa0f320dedc7fb6e78e` | 1001 |
| `apps/site/src/lib/code-copy-feedback.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `726203d01d4f3fa58150b37d6f5dc5d55a8c8b5f` | 770 |
| `apps/site/src/lib/code-copy-feedback.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `9f562e8ad1b4fada2af4e45bcde127ba5d50b1b5` | 385 |
| `apps/site/src/lib/conversation-store.test.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `b8597dea8bdd002a482aec776b449ef3094c3454` | 18952 |
| `apps/site/src/lib/conversation-store.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `992c781980d2b4930a50d3c6c5afe685a1be939d` | 12017 |
| `apps/site/src/lib/inspector-sheet.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `3f7dce52a070ee99b8e7bd14907ab45c7a5c54b0` | 779 |
| `apps/site/src/lib/inspector-sheet.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `d343b924f3cdabcb16cbd5b310144ae855b908dd` | 2202 |
| `apps/site/src/lib/local-chat-metrics.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `adba773d83f4b55efe27f07ec88a2ba10977c9a2` | 1546 |
| `apps/site/src/lib/local-chat-metrics.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `361f9a0dbaeb238045deeeba1b120985c8b9b928` | 1847 |
| `apps/site/src/lib/message-limits.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `f681825c5b805199049cf64ed1b090956c877e49` | 1118 |
| `apps/site/src/lib/message-limits.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `b807a3819700306b85c35bdc7fcdab2c9189cf47` | 1068 |
| `apps/site/src/lib/progressive-display.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `03774999622cc46243a0324c97164a0fce9e1745` | 605 |
| `apps/site/src/lib/progressive-display.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `11e49298a7a67f5b1e27b1769cc2d57a71e6e577` | 298 |
| `apps/site/src/lib/public-chat-deadline.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `bdc1694fa0ea3613ebfc2654d33c3b9fcbc5aeec` | 579 |
| `apps/site/src/lib/public-stream.test.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `9ed97c1866250b2062450779c29438ab21e7aa78` | 7009 |
| `apps/site/src/lib/public-stream.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `e1f18b995c53ac0cefad73b36089006b5e344e33` | 3308 |
| `apps/site/src/lib/rate-limit.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `ff8d30576620e6db58414ea5e85f05346e984be3` | 1637 |
| `apps/site/src/lib/rate-limit.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `b3bceb613af66e34edac90e80ca6e3dbb7ca5217` | 3956 |
| `apps/site/src/lib/request-progress.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `de7d5e40f1817f034eb96b0a055f2fbf21b8a317` | 1066 |
| `apps/site/src/lib/request-progress.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `eda787b28ecc37b8906aff23b31c6dc477315a4b` | 855 |
| `apps/site/src/lib/response-text.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `f86f5647b4d44714cec4f931d93b6a83325b21ae` | 934 |
| `apps/site/src/lib/response-text.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `3bfadf8aba1c3c584ddd6613265dc38372cbe50b` | 481 |
| `apps/site/src/lib/runtime-env.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `dbd8a70d70f7628bcb88ca25c7040d9dd5a166be` | 255 |
| `apps/site/src/lib/runtime-evidence.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `c4632f229c3cdc12d0bdb2ffe1d3a20b65d28f19` | 1491 |
| `apps/site/src/lib/runtime-evidence.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `c47425ac1e143ed40d53993141e76564d4efe3a3` | 1975 |
| `apps/site/src/lib/starter-prompts.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `c26bcf8166b675e6934493e476bfc1007d271d1c` | 3372 |
| `apps/site/src/lib/starter-prompts.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `f84ef44b71d87452c320c22ea19fe3170b55e88d` | 3288 |
| `apps/site/src/lib/stream-outcome.test.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `1831cab6baa1dedf81877b029f1ab923d9b35681` | 1605 |
| `apps/site/src/lib/stream-outcome.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `e65580a161f8fc56ea61ff0d809ab53d1db9cdf0` | 1150 |
| `apps/site/src/lib/theme-init.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `888972e69d94917d3c8bb31229eb9f77d4d40595` | 1583 |
| `apps/site/src/lib/theme-init.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `705875cf390c84a2820562578a8282033962ca25` | 352 |
| `apps/site/src/lib/theme-preference.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `ecd9ac92477e27f7737b7cc43f11501134a14106` | 1218 |
| `apps/site/src/lib/theme-preference.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `10062a01380491681b10416f1705ae4213624782` | 301 |
| `apps/site/src/lib/truth-gateway.test.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `92d58e9e9c4cf246ab51478825654d3323607a06` | 9460 |
| `apps/site/src/lib/truth-gateway.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `beca9506a230a94af0dda9798512dd98be062dc1` | 12318 |
| `apps/site/src/server/api-response.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `374e3f4cc0a415221c5f3069546d724d26835a5e` | 618 |
| `apps/site/src/server/build-info.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `8ee5f6bff6496302eba4ff5148bd61e162c16b50` | 431 |
| `apps/site/src/server/cache-policy.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `13b4d88c34c9a27a8003769af0539db3c6c7f3b6` | 1452 |
| `apps/site/src/server/functions.test.ts` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `657c60ed68f833a007fba6e1a7737188331b9bd0` | 1209 |
| `apps/site/src/server/public-chat.test.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `0e2306fd1e76845feb2494a8e9b8c05220d49ea4` | 32697 |
| `apps/site/src/server/public-chat.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `49950b906003bc087f1fb415d92704984d05477c` | 34917 |
| `apps/site/tests/browser/a11y-polish.pw.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `e190b48ff142a1ff8b4315101811cd377c48a934` | 2679 |
| `apps/site/tests/browser/chat.pw.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `a6e4b9b29940958707d8f61acb59d50100522551` | 11130 |
| `apps/site/tests/browser/multitab.pw.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `dc285bd9956f9ee01d31e14f4c69f02fd05bceb2` | 5855 |
| `apps/site/tests/browser/resilience.pw.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `945d2c2b4d0dfefe1827a89bf5954a9b6965cbc5` | 13872 |
| `apps/site/tests/browser/serve-static.mjs` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `b50da27b17f88ddd3cbd2ab3d09eac0808a86a2a` | 7326 |
| `apps/site/tests/browser/theme-init.pw.ts` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `9b76a7bdf84ba5b54ee5eb8e87776043d40143e5` | 1556 |
| `apps/site/tsconfig.json` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `cf9c65d3e0676a0169374d827f7abb97497789ef` | 670 |
| `apps/site/vercel.json` | EXACT_BLOB_PRESENT | ayahos-site | ayahos-site | `e0d28fbe588184d715a3a6360477d8e457beb386` | 178 |
| `apps/site/wrangler.jsonc` | SAME_PATH_DIVERGENT | ayahos-site | ayahos-site | `966a7caf7d584673f66a94c5e92c01c00901120b` | 1247 |
| `apps/web/app/api/auth/[...nextauth]/route.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `3fadf53f4a4397402c3ce0881681741381dcc64b` | 1855 |
| `apps/web/app/api/auth/[...nextauth]/route.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `c9721c0ec2812f7c5d3df97a56a082f30fea9f52` | 1023 |
| `apps/web/app/api/build/route.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `bdf2b49a4b3f49a840840dc9b20a1e6ed582e36a` | 365 |
| `apps/web/app/api/cognition/[requestId]/cancel/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `0f35031daad1660a8be6df3ae2022953191e7806` | 616 |
| `apps/web/app/api/cognition/[requestId]/feedback/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `0251c0559d12733acf0e0288ceedffbf7731a137` | 597 |
| `apps/web/app/api/cognition/[requestId]/learning-consent/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `a20aae15cc09fa62b1f4358264f9624ec5298ca6` | 990 |
| `apps/web/app/api/cognition/[requestId]/learning-label/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `499858ea8fc254fcbaa301bfca150539d7f18126` | 1089 |
| `apps/web/app/api/cognition/[requestId]/trace/route.test.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `708efbdc0376ef1294031a1edabaee2779556640` | 2765 |
| `apps/web/app/api/cognition/[requestId]/trace/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `4d26c7a099c462d2433c87d7cf41b04f001e4fd5` | 856 |
| `apps/web/app/api/cognition/learning/readiness/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `166982d5e4ee83964f75331e7a144fdb4cbf0bcb` | 914 |
| `apps/web/app/api/cognition/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `c76cc08f8b197d1dbe7f903ab42b60cee6a68d81` | 420 |
| `apps/web/app/api/cognition/stream/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `f6ace75d9c3a74cb9c9871c46c150133245a41e8` | 1194 |
| `apps/web/app/api/nodes/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `68d8798e392f7dfd6211e52e0b167c0ab8063e26` | 435 |
| `apps/web/app/api/operator-auth/callback/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `302519af22f219ee3e762e9fb666a458fac8ddf8` | 1280 |
| `apps/web/app/api/operator-auth/flows.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `e88304a7bb53f7827a145d56145d56e2506a8d1b` | 4764 |
| `apps/web/app/api/operator-auth/signout/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `933a48d52070df12ac29655eaf3ac1c135bc5571` | 936 |
| `apps/web/app/api/operator-auth/start/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `950df9be4e843d1e881cb9cbfb35d4b383eff469` | 1847 |
| `apps/web/app/api/runtime/agent-registry/discover/route.test.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `2a6395f8edf77883cf6e2b4d035cb0a6cb49f7cc` | 942 |
| `apps/web/app/api/runtime/agent-registry/discover/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `561fcd0d23ef26b6d5adc453432b698e864117e6` | 586 |
| `apps/web/app/api/runtime/agent-registry/route.test.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `4b984061972723c8b20c7b59961e3a46b44ab92b` | 914 |
| `apps/web/app/api/runtime/agent-registry/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `dcab90aaa16faa3bb4d68d4307bb0944767f2d0d` | 453 |
| `apps/web/app/api/runtime/feedback/route.test.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `c48e9d6c4691f2e2462edf94fa3b275880028617` | 652 |
| `apps/web/app/api/runtime/feedback/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `fee9f184411eda075b93cdc51c26b6fbfd435113` | 738 |
| `apps/web/app/api/runtime/health/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `1dbb585e37cef29d860599b1368011371b071417` | 429 |
| `apps/web/app/api/runtime/incidents/route.test.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `52f7f9dcca46a0fda52ae478af6a05d7b44156aa` | 906 |
| `apps/web/app/api/runtime/incidents/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `e179a40ccb0e6efea3bab98b911e47391cc1f7d4` | 737 |
| `apps/web/app/api/runtime/provider-metrics/route.test.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `24652dce19313a00a199a60fd8c547616e591d76` | 544 |
| `apps/web/app/api/runtime/provider-metrics/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `8a12b5e2518ed14ce10347cfb99fe19b063d8ef4` | 747 |
| `apps/web/app/api/runtime/release-evidence/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `6a38fb7bb86df33da5b76e0c0512c00ce5242060` | 546 |
| `apps/web/app/api/runtime/route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `67eb505b436a21fd6e9bde38d8aeb878edd3ce2e` | 946 |
| `apps/web/app/control/layout.tsx` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `3e54ccf0b7ced176f05191c8e941f9a0aeace24c` | 290 |
| `apps/web/app/control/page.tsx` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `2e906afed80be909d86f7633b166ee28902de399` | 24245 |
| `apps/web/app/error.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `a9cc943822632bcde309dd9cfb831fd8c295995c` | 729 |
| `apps/web/app/favicon.ico` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `718d6fea4835ec2d246af9800eddb7ffb276240c` | 25931 |
| `apps/web/app/globals.css` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `6daabcce6a7a0a18a81e3d514d840f964bf0b50d` | 58519 |
| `apps/web/app/layout.tsx` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `220fba7316946dfd9d4315f061ea765972dfa477` | 1751 |
| `apps/web/app/loading.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `0478e492ada7b7f7eb4a8126777bcb3414b78c02` | 261 |
| `apps/web/app/manifest.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `28846261c3eaad049085c79f0357524f30cb4e94` | 579 |
| `apps/web/app/nodes/layout.tsx` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `19d50912eeb6f148c38934052448101a051fbb5f` | 286 |
| `apps/web/app/nodes/page.tsx` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `4ee4909fb15db43a046d038f952103611153f140` | 6308 |
| `apps/web/app/not-found.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `0502615a53cedf2646dce2200644f81e4d07c519` | 349 |
| `apps/web/app/operator-login/page.tsx` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `9032247e731735739f04f61b4568e5cb99120582` | 1410 |
| `apps/web/app/page.tsx` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `773a273907a822072d6e5d3050bc59a8e900d36f` | 35760 |
| `apps/web/auth.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `0f979b93a39c0c9e1bd59089197b8df74ccbea41` | 1882 |
| `apps/web/components/a11y-polish.contract.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `961f03f6386309a2fb572c0726bc4947e37a3438` | 2324 |
| `apps/web/components/composer.test.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `d53f042793d9e942aa6a6bb0abd12f4751c124ff` | 1380 |
| `apps/web/components/composer.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `fb9bcbdc5a2fa1d74e7eb4ff924eda597d793e7a` | 2433 |
| `apps/web/components/error-boundary.test.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `2a584d156cf8fc55de205f10e50e8386933bac93` | 2680 |
| `apps/web/components/error-boundary.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `2f4addcae0273d7c6faacc70d4b28fc1358d2c94` | 1567 |
| `apps/web/components/evidence-review.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `aae743db2898b8e16d7c1118ea2e6d386af2505d` | 9132 |
| `apps/web/components/loading-states.contract.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `641da3410ad8cc0ee0f86f649ce73c030e1130be` | 1137 |
| `apps/web/components/message-bubble.test.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `0a11db120e95a21a046d7b2b6806f1ea7fd1b776` | 2812 |
| `apps/web/components/message-bubble.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `dde95991d01ae5bb05769a893306fb7af4066263` | 4668 |
| `apps/web/components/perf.contract.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `03a0c16d0ea039b73a381e6bdedfddee1d49d01d` | 1037 |
| `apps/web/components/product-chrome.test.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `1ee2dd5520114fb3b5111bc33110d090cb16681a` | 688 |
| `apps/web/components/product-chrome.tsx` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `f16218a200ddc9eefaed958829cef558532fd1de` | 3631 |
| `apps/web/components/response-feedback.tsx` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `516b8030d67d4cd3447493b08f529603c3e696be` | 1882 |
| `apps/web/components/rich-text.test.tsx` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `31d6a7f38804c90d4b96968d64a040e70cbb9a0b` | 2501 |
| `apps/web/components/rich-text.tsx` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `844262d595906900d2f48756fa5668a338848f2d` | 8177 |
| `apps/web/components/single-stylesheet.contract.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `b89588b02b07727d480ab904c694bd7f7c34bd12` | 2862 |
| `apps/web/lib/api.test.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `6fe730edafad206a8ffa8186420d682e6c1b46ae` | 2355 |
| `apps/web/lib/api.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `3bee0312cd5967e427ca61ac418441b38cf6723c` | 6097 |
| `apps/web/lib/chat-announcement.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `bbb92b7d0aec28e5e9ed4b1a98bf94c674e7cc8e` | 825 |
| `apps/web/lib/chat-announcement.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `f61452f41ae6e4fbe4e35be145ad54e5dd6282e7` | 820 |
| `apps/web/lib/code-copy-feedback.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `726203d01d4f3fa58150b37d6f5dc5d55a8c8b5f` | 770 |
| `apps/web/lib/code-copy-feedback.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `9f562e8ad1b4fada2af4e45bcde127ba5d50b1b5` | 385 |
| `apps/web/lib/contracts.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `3acff9e484999cfc8941a9b58c46e3d884520dc5` | 11080 |
| `apps/web/lib/deployment-role.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `accb2fcbb724b6fa3d7eb05d223611c65c55caaf` | 298 |
| `apps/web/lib/inspector-sheet.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `0f3e5a3eecf3dcb74dae54bd664ff21fbc201eb0` | 793 |
| `apps/web/lib/inspector-sheet.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `2317358aca20c5a74a605217a722102a258633e7` | 2204 |
| `apps/web/lib/nodes-polling.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `83ad739ba191533be24aa727c463ea68a6ce2c9a` | 3991 |
| `apps/web/lib/nodes-polling.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `0c4c277a8021d28096d020bcba40aceea8b38d14` | 2221 |
| `apps/web/lib/progressive-display.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `03774999622cc46243a0324c97164a0fce9e1745` | 605 |
| `apps/web/lib/progressive-display.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `11e49298a7a67f5b1e27b1769cc2d57a71e6e577` | 298 |
| `apps/web/lib/response-text.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `4958be32b7d3b0763d438e2d9e0bde0f6dcfb693` | 2164 |
| `apps/web/lib/response-text.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `a4049ccbb44524427f4ee661daa9b51d4c8f490a` | 495 |
| `apps/web/lib/server/admin-guard.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `b66da498aae8ade179bcf2dbb272b9b6703e355a` | 5993 |
| `apps/web/lib/server/admin-guard.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `d6fdcc96d8289cfbeaecc9fc7b7f5d9258b05712` | 3880 |
| `apps/web/lib/server/admin-roles.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `7a563e54b1c5bc12a1ebdfdd896d03ea5f815e83` | 2414 |
| `apps/web/lib/server/admin-roles.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `dbb37bee665292a3b1980fa91023ad435cb2bcc5` | 1634 |
| `apps/web/lib/server/admin-route-inventory.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `ee146f99aebae126a8633e3c32690f446c802be3` | 2525 |
| `apps/web/lib/server/backend.test.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `2a4e6db6c8590df4d35052c70a87204d6a34500a` | 3869 |
| `apps/web/lib/server/backend.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `0796090b18d118aade1e71e7ffc158a7f09c472c` | 4272 |
| `apps/web/lib/server/operator-supabase-auth.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `b97e4d26ede0a52f3cf7b4ada485f22333c6c7b6` | 1645 |
| `apps/web/lib/server/operator-supabase-auth.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `c2905a145281afe11c46fde3c2ecdb8c82cb8a89` | 2087 |
| `apps/web/lib/server/operator-supabase-guard.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `34f1b177c0e339e20b0e41ad29cfb962b816c5ea` | 1877 |
| `apps/web/lib/server/operator-supabase-route.test.ts` | LEGACY_ONLY | — | ayahos-site or ayahos-admin (semantic review) | `b20027c8833adf7b0da840cfbb96fcd0a4970181` | 2094 |
| `apps/web/lib/server/operator-supabase-route.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `a25d37cf23fc0edb187115886d9c114b18d702e3` | 1587 |
| `apps/web/lib/sse.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `43198ed071c375ad4052faa9adbb1ce6e893e6d9` | 2645 |
| `apps/web/lib/sse.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `8e7cd88998e89de49531363730bf4ea324ea2274` | 3042 |
| `apps/web/lib/storage-status.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `6ca5dde310675774d901b2c21470b3241e777889` | 1228 |
| `apps/web/lib/storage-status.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `dbc8a9944a0ec1f67f623bceaf636966a93efaa9` | 1128 |
| `apps/web/lib/telemetry.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `78ed18aea4bd3cbca7c2ab964eaab8b197e4976d` | 3043 |
| `apps/web/lib/telemetry.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `44adf51fd945c81301d4abf3bc394b80877d343d` | 3210 |
| `apps/web/lib/theme-init.test.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `855f1e7a7e12937523c2a5b93122afa751c8d49b` | 1461 |
| `apps/web/lib/theme-init.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `fd33aa27d1c45260ac500ea0f7ae2ccefb9421a7` | 246 |
| `apps/web/next-env.d.ts` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `6080addc2d9595896fa4440b16cf51a41bfcfef8` | 81 |
| `apps/web/next.config.mjs` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `9abe0b196fdf969df61354367ecdd7471f0e862e` | 885 |
| `apps/web/package.json` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `449ca8724c002b503a7d207d0bf9b7ed7b6d19a7` | 682 |
| `apps/web/proxy.ts` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `74ee8445363b40ce21969d7b36628d28cd05d00c` | 2166 |
| `apps/web/public/apple-touch-icon.png` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `ae3757e3dcdedddcaf177052043c7750a12b3e70` | 17624 |
| `apps/web/public/dual-lineage-mark.svg` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `4aa3834680da25a2dd2fbcf088450d611554e1f9` | 2480 |
| `apps/web/tsconfig.json` | EXACT_BLOB_PRESENT | ayahos-admin | ayahos-admin | `b6e81094a81c0852162cef9406d1a0c3e9e6f949` | 556 |
| `artifacts/baseline-20260930/api-tests.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `2e8fe341dc969abc05077bca42a0af9241d8bcca` | 351 |
| `artifacts/baseline-20260930/ci-api-postgres.log` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `1e0afea8a7e5b9fe5f60f561c13e7c93371e0c79` | 79409 |
| `artifacts/baseline-20260930/lint.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `1f5f344d054fae10f39140fb7199c99321d9190a` | 19 |
| `artifacts/baseline-20260930/ml-verify.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `010e3ac4ce75278911daa3a23b5d214531fc8197` | 19 |
| `artifacts/baseline-20260930/mypy.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `0ad468d5fdbd58680a60b4546d8015d6a48b66ee` | 44 |
| `artifacts/baseline-20260930/postgres-tests.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `0c61702ee87c36870dc1dd8444829173311a74ab` | 98 |
| `artifacts/baseline-20260930/ruby-tests.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `8d513f711da28185a1706f1c1fc2d63acf63c759` | 163 |
| `artifacts/baseline-20260930/ruby-version.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `2d2e5fd8cb4f421f6717ca47d0338a8998df4b2e` | 69 |
| `artifacts/baseline-20260930/site-tests.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `95769da201e687f9b54f3a703a3832a0fe7dabd0` | 576 |
| `artifacts/baseline-20260930/type-check.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `a9aa4d700b9a5d6449876736d386dbb2a6ae8ff2` | 981 |
| `artifacts/baseline-20260930/web-tests.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `492121c837cdff85b31b2d7052afe62da04dab37` | 651 |
| `artifacts/chat/local-chat-e2e-20260928.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `e6ca6ff83f86e2bfea528fd2adcb04a3c8172c51` | 4504 |
| `artifacts/devpilot/e2e-20261020T043033Z.json` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `0bfd0bf1b4dfdeab8728585fe85d1c837c6f3c5f` | 2651 |
| `artifacts/node-001/milestone-3-live-observation-20260927T165225Z.json` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `33ef64eac165a3fb7532df0474d1ad9dd0ef0e81` | 1921 |
| `artifacts/public-chat-smoke-phase6-refresh.json` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `c298ac380d66488ee915faa4209a0dda786a1313` | 191 |
| `artifacts/resolved-20260930/api-tests.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `ac78f10cfb6de8fa2b303307bb293e22ab5ef76d` | 351 |
| `artifacts/resolved-20260930/lint.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `1f5f344d054fae10f39140fb7199c99321d9190a` | 19 |
| `artifacts/resolved-20260930/ml-verify.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `010e3ac4ce75278911daa3a23b5d214531fc8197` | 19 |
| `artifacts/resolved-20260930/mypy.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `0ad468d5fdbd58680a60b4546d8015d6a48b66ee` | 44 |
| `artifacts/resolved-20260930/site-tests.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `7119d8e643b3afc7703c173cc45058d5735a770b` | 576 |
| `artifacts/resolved-20260930/site-type-check.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `b9a1a595e561702401891b1ce13ac1f2c84e9cc2` | 111 |
| `artifacts/resolved-20260930/type-check.txt` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `7efb0acf1c7133ccad247db3f6027b1da456712b` | 410 |
| `benchmarks/datasets/golden/minilm-shadow-empirical-v1.jsonl` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `88a0a33f005bc7fe8218903ec018413cfec2d1a9` | 423659 |
| `benchmarks/datasets/golden/minilm-shadow-golden-v1.jsonl` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `44ff55324f87e4684217fe56048e7edaae41e30d` | 810653 |
| `benchmarks/datasets/golden/minilm-shadow-v1.baseline.json` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `75b22b8d19a656bbe86a1f18d49a292663036035` | 8226 |
| `benchmarks/dual_lineage_bench/cases.example.jsonl` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `dd23e9f2ad92c81b5b9936053f6b2b002a989b35` | 410 |
| `deploy/aliyun/esa-free-runtime/README.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `4ccf70a70f178e7c4f8e05e193e2ef5af3e10f14` | 6807 |
| `deploy/aliyun/esa-free-runtime/esa.jsonc` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `f90c0a4a468ce5eb3c476c59895b058af5faceea` | 179 |
| `deploy/aliyun/esa-free-runtime/index.test.mjs` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `35778218aa6915f3567014f0ddaf8b0431fa4a76` | 4361 |
| `deploy/aliyun/esa-free-runtime/package.json` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `72a474425da88a3c30d71fde6b049337b968e8f1` | 324 |
| `deploy/aliyun/esa-free-runtime/src/index.mjs` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `32a7710d09f235a46e28606b60bb5be9433b9ce3` | 3083 |
| `deploy/cloudflare/node001-rag-gateway/README.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `8ac668ac89af3b9815d45179f5271f66548a7982` | 3200 |
| `deploy/cloudflare/node001-rag-gateway/worker.mjs` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `917ee77857451955cb2114767caa1bae51b59a9a` | 4936 |
| `deploy/cloudflare/node001-rag-gateway/worker.test.mjs` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `a5f981323040d0677eebd702f53b78f6a04cf11f` | 4388 |
| `deploy/cloudflare/node001-rag-gateway/wrangler.jsonc` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `0e253b5c6d12f714a840bc2e0331d6c98fcab1ea` | 324 |
| `deploy/cloudrun/README.md` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `a1f899373fe2ca20219cbbcca0fdf8c8f834e632` | 7916 |
| `deploy/cloudrun/cloudbuild.yaml` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `3749d922013d9b7633fb49ccb6daeb58dc9ce98d` | 450 |
| `deploy/cloudrun/staging-env.yaml` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `d769b4420540a1eca8c7b9a6fffa3e3067d263a9` | 920 |
| `deploy/cloudrun/staging-target.json` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `1fe9ad96f799b5aa5e53a18f4f7f3222e5152263` | 410 |
| `deploy/datadog/README.md` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `a23b92cade94b6d59b0e6d7a806d823f18ad9b3d` | 5992 |
| `deploy/datadog/ayahos-dashboard.json` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `4300ac78982d0fda011d5ee10c2521ebb78798d2` | 4141 |
| `deploy/node-001/llama-swap-undermind.yaml` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `76dc2689ef3d3e4b195618b318b2a974599b045a` | 733 |
| `deploy/node-001/run-liquid-undermind.ps1` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `1e21b14e3c8b20d378912ef2bee4ddf9cc7cbb99` | 8491 |
| `deploy/node-001/run-qwen3-rag-embedding.ps1` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `f71893b0daa86a87e9ade76718d1b7c7720f45cb` | 4188 |
| `deploy/node-001/start-undermind.ps1` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `20612ff2107f511d553b682e3e96c1ad1a0cfeb3` | 1761 |
| `deploy/node-001/undermind-001.env.example` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `3b7e04f17f397fd6fb17c2815911b3c9c9a0232a` | 1480 |
| `deploy/octopus-github-bridge/README.md` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `af16881d2172b7af3a963f1c3f11a20e47b3bfc5` | 13331 |
| `deploy/octopus-github-bridge/d1-schema.sql` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `73c9c5280527fdc99010c89faa661d29e183afca` | 446 |
| `deploy/octopus-github-bridge/package.json` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `094aa89420109f49d3020f113aeee4b9a50221d4` | 42 |
| `deploy/octopus-github-bridge/src/branch_queue.js` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `23fbc24b6a1984353a5bd1f93d50b2125af64e84` | 3924 |
| `deploy/octopus-github-bridge/src/d1_state.js` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `6a17d52cd8a019a2d453f14434f82acadcf3b992` | 3429 |
| `deploy/octopus-github-bridge/src/worker.js` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `1527d4c74542b06977a36024ff01a3413599a1b1` | 18078 |
| `deploy/octopus-github-bridge/test/branch_queue.test.js` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `72236b5544eb02e5599a959c45991c46a68d1c56` | 4751 |
| `deploy/octopus-github-bridge/test/d1_state.test.js` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `ebdd7b29db8e45a322dcacd166778442c615c42e` | 10505 |
| `deploy/octopus-github-bridge/test/worker.test.js` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `83bfd676b862cc67ceea5698d1d693bca696e250` | 22736 |
| `deploy/octopus-github-bridge/wrangler.jsonc` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `e2e7e1433d23ef447408af26d1558ff638ae707c` | 2113 |
| `deploy/oracle/goblin-learning-worker.service` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `d915c7833e9c9e83921ad02b52c59ba93ca3765f` | 643 |
| `deploy/oracle/goblin-oracle-node.service` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `4c47ae617c7a7a507f3bb1ad03d9d258d6e028a4` | 643 |
| `deploy/oracle/goblin-workflow-scheduler.service` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `d3af9adc3b527c8ff5ee993b291cef1ad882670c` | 1056 |
| `deploy/oracle/goblin-workflow-worker.service` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `98e1ab4feb2eeece256244d7f81788e858831c7d` | 1031 |
| `deploy/oracle/learning-worker.env.example` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `4691fe6776e014b1d3871f6309241aa4c200f1b0` | 548 |
| `deploy/oracle/oracle-node.env.example` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `93ca8b4d3308054e0f33e3cd80db586fc55fbf11` | 1606 |
| `deploy/oracle/workflow.env.example` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `fd0ac0c863d67e688a55927820b57b88e3badf61` | 566 |
| `deploy/sandbox/Caddyfile.example` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `2ec06028ca62b43131d54d66c961b4e59f755ce9` | 331 |
| `deploy/sandbox/Dockerfile` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `82ba4192d73e5fd03b6f0fedd097dda2c17c4962` | 1019 |
| `deploy/sandbox/ayahos-sandbox-worker.service` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `3d9ba2a44a85aa781ffb722387f5f3eeb4cbfdc3` | 1131 |
| `deploy/sandbox/daemon.json` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `03b489803d506508a97054cecb1cb55f7fb995d3` | 249 |
| `deploy/sandbox/requirements.lock` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `677f2c88729b5cec255382d3c14f35c7a2666e02` | 307 |
| `deploy/sandbox/sandbox-worker.env.example` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `06bed153cbfd7b576aecb7e596e6d0ae9cbd7a5e` | 656 |
| `deploy/service-inventory.json` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `d7f74416df037264a55b58ca5f7a0fc92f04fb57` | 4462 |
| `docs/OPERATING_CONTRACT.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `2d1bd41e7ae3afff676602ab62832222df6fd034` | 1171 |
| `docs/PROJECT_STATE.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `c772043f3c9453424477aa9661a8156932826102` | 68501 |
| `docs/ROADMAP.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `f5e0741992d17b2c565ee37d191a5c078aa781ff` | 8995 |
| `docs/architecture/action-gateway.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `1b40df26e3dd95d601039bd218988a11e19eb98e` | 1452 |
| `docs/architecture/adr-001-governed-python-authority-oracle-aliyun-spine-refactor.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `36e7502dbc41d960ac36bc6f2a63142c5cf95a6c` | 18042 |
| `docs/architecture/adr-002-multi-repository-boundaries.md` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `badd2bdc325e46ab1b7315e5f36527d87e86c293` | 4091 |
| `docs/architecture/adr-027-jev-undermind-observer.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `1bf5dad756f25f4faa72c92dc949cb0537ed389f` | 9506 |
| `docs/architecture/agent-loop.md` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `3ddb45046a1b51a2ba2171a538c9d08522bf1a43` | 11636 |
| `docs/architecture/agentic-loop.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d55ef17b2714b433f5c805926a2ea1c04ce86dc1` | 684 |
| `docs/architecture/autonomic-interrupts.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `60c9c45066a31199715851b528cff08d8cbc5ca7` | 970 |
| `docs/architecture/cognitive-api-v1.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `97e38e444585d2239231f5598f8f2297ad49acc2` | 971 |
| `docs/architecture/compute-registry-v1.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `b7b43401d81682627c487c81cdf99f56c5184f1c` | 1396 |
| `docs/architecture/google-agent-registry-integration.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `6c818254b65cecf95a52f0277246d3690dd7b606` | 7241 |
| `docs/architecture/overmind-local-v1.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `1c195a857481536fcd036a924153ac0c38ec5ce3` | 1440 |
| `docs/architecture/rag.md` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `dc1892a29a81c85d0c2408952fa16c6e51e73c8c` | 14109 |
| `docs/architecture/sandbox-worker.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d8686a64de708c18eb85c52e9939ac9d7a999d5b` | 11769 |
| `docs/architecture/shared-spine-v1.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `9983a9d2bc744f2a4bc7d610e4ef8784b2ee3636` | 1227 |
| `docs/architecture/streaming-runtime.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `54aabde8489f76e1c4e67f1a71f24e2ef2c83518` | 1508 |
| `docs/architecture/system-map.md` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `7c01010927c29b3816aff69b4a3e87e7eea43352` | 26616 |
| `docs/architecture/undermind-critic.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `fbd633e469e6ab79282f34044d01be9f6aafddb2` | 1950 |
| `docs/architecture/undermind-shadow.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `23bc124179bc95fdd6783c83f5892588374a3dd5` | 1360 |
| `docs/architecture/undermind-v1.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `d9a7e953817e244ff133ae4fdf32ac7061f0f594` | 959 |
| `docs/development-autopilot/baseline.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `21cbf3ff3c4ed866fe660a90b49cad2386f076bc` | 6762 |
| `docs/development-autopilot/contract.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `0427f7218c2aa791cdad11898fda4463827072b9` | 20402 |
| `docs/development-autopilot/task-board.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `7359b8235e4d4f7d6f4b88072f193fa7fb046464` | 4173 |
| `docs/infrastructure/cloudflare-agent-setup.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `889ec140646f99cfd53ac61eb6d901390fbb433a` | 3168 |
| `docs/infrastructure/cloudflare-pages.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `4c88b1d3343aae4155ab6a407154a0d75da49dd9` | 18187 |
| `docs/infrastructure/dependency-browser-automation.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `eeccf91290d239708dc65b7da308e90294f5eb0d` | 2773 |
| `docs/infrastructure/deployment-audit-2026-09-30.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `4e876edeed975a216ba4da849b8c95c4fbef4759` | 1654 |
| `docs/infrastructure/evidence-2026-10-14.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `8dc7b0c5d2fae3535636273bda7bf87931503691` | 13251 |
| `docs/infrastructure/evidence-2026-10-15.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `73e9ef901f7e32fcf72cb411b3fbfbfa49be5f8a` | 7815 |
| `docs/infrastructure/free-compute.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `a364df095442c5d73f0d250d2f83f32037bf2461` | 2093 |
| `docs/infrastructure/google-agent-registry-bootstrap-2026-10-22.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `c4558044b16878b1eb32a95ebd3eab3336db8877` | 2905 |
| `docs/infrastructure/linux-release-baseline.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `a928c314131ca46f8dfd55e43da547ec1b22a8b1` | 7456 |
| `docs/infrastructure/linux-release-gates.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `1a826faacf9d757fef012ec2e50204e718eb4daf` | 8829 |
| `docs/infrastructure/octopus-ci-verification.md` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `d5812acde3c34bc9a706f98cbffe5ab4b9425f1a` | 16528 |
| `docs/infrastructure/operational-collection.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `b7eb7def54954a951ecb12204d203eeacb00da14` | 12624 |
| `docs/infrastructure/oracle-node-agent.md` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `927eb590efc99daf1100e8043c3e840760012879` | 2094 |
| `docs/infrastructure/render-service-inventory.md` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `a03e50666bc55ec72da310ca0870f9bf15aea954` | 9115 |
| `docs/infrastructure/supabase-ayahos-project.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `af138eaec537d41b5e0a1052f57bdd770c5d5d8d` | 3879 |
| `docs/infrastructure/workflow-delivery-evidence-2026-10-15.md` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `de52a90f3ddbb2199332c69ade3123353a919656` | 5980 |
| `docs/operations/admin-google-identity-rbac.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `c4525c39da5761e5e43ae509a3ef8278ec81c93f` | 5065 |
| `docs/operations/admin-runtime-evidence.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `73c086575ca986b70c1ed64d3fbc0d5200b6a29f` | 2768 |
| `docs/operations/aliyun-recovery.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `9ea3132908f0e3277cdb876c2f3957f9e4e2bf83` | 3659 |
| `docs/operations/api-dependency-sync.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `159c00e1235e22cd2de2e66f862e0cb2f3fcf1ce` | 872 |
| `docs/operations/cache-performance.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `e75249b915ffab27c43832d8ac74bafb24b8ddf1` | 7515 |
| `docs/operations/database-authority-2026-10-23.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `1a36b986f0e6cdbb5aaf3074fab2ed9356c38a57` | 8556 |
| `docs/operations/database-backups-runbook.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `4ca387b72eacac9333445c4ac0475b722283ac3c` | 10523 |
| `docs/operations/database-restore-rehearsal-2026-10-23.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `9a31bc1850875fef6a2e1a1b1228d8913f68ad91` | 4392 |
| `docs/operations/google-agent-registry-merge-plan.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `fa65299e1c6ad6a1a8a06f561e8c1b5bbc27d001` | 5807 |
| `docs/operations/google-agent-registry-pr-handoff.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `4c397df381486257b89caa57b253ee61e085b60f` | 3029 |
| `docs/operations/google-agent-registry.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `ea578588a26ee282e85c95924653a83dbbb457d8` | 5821 |
| `docs/operations/jev-cloudflare-free-gateway.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `f9fd612668e9d953a32330b7302f5eac685c4573` | 11384 |
| `docs/operations/jev-evidence-p3.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `90124472a4e5cfc4e620e68472d70b9a2338f557` | 2429 |
| `docs/operations/jev-observation-p2.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `246372f8fffe22e9a00ea8eab923ab984050e698` | 3674 |
| `docs/operations/jev-opencode-zen.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `559044a28ce97d652edf219358c1ec0eba966e7b` | 3848 |
| `docs/operations/jev-transport-p1.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `99a588e77d69846269f0da44593a98103ec1924b` | 3337 |
| `docs/operations/jev-vercel-free-credits.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `9ecbaa8359b7b76e19922b7137095b57f511c5dc` | 5800 |
| `docs/operations/liquid-undermind-node-001.md` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `a24075f01e2a088bb5d812fffac89cefdc5ded67` | 6203 |
| `docs/operations/live-rag-verification.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `32987a095285198171e61818a9fe8355e710be26` | 1955 |
| `docs/operations/migration-phase0-inventory.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `4c3f1a94fdef221bee907d1e86406df7a9287be0` | 20845 |
| `docs/operations/minilm-drift-prevention.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `0da5819163d6bfadb16415ef19b9cb2dae2fc470` | 9810 |
| `docs/operations/multi-repo-migration.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `81aafa54eae7ce984847240c805fff1cd03fc847` | 23269 |
| `docs/operations/node001-rag-embedding.md` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `6ce9121765738909fefc6f3eb3624e3cc7249be6` | 2953 |
| `docs/operations/node001-registration-recovery-2026-10-26.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `9abcd496abe0af31982a5fd913aeb50d0c2620ba` | 3775 |
| `docs/operations/observability.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `ad20461f505ca80c05a3b14fcd3583d5eb002189` | 11240 |
| `docs/operations/oci-workflow-auth-recovery-2026-10-27.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `50e3ba08d78fcec81ea8b0d5de559cad8b572341` | 4475 |
| `docs/operations/octopus-d1-state-migration.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `4a7049ecc99c262d5508e504a4c8ad74fa25226c` | 10070 |
| `docs/operations/octopus-database-backups.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `75e855ba1ea4033bef02b5022ce93fd2b64202ea` | 6658 |
| `docs/operations/operational-route-canary.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `9587934356745bc3ba8310b8adaa77ba54165869` | 6134 |
| `docs/operations/operator-supabase-auth.md` | SAME_PATH_DIVERGENT | ayahos-admin | ayahos-admin | `c6552d4c6fcfa4ce941531c661d9c25da3e9e76d` | 3263 |
| `docs/operations/physical-node-001-proof.md` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `dcfcb7598561334a07bd438bf0d8fdc0f6bcd47f` | 3686 |
| `docs/operations/provider-reliability.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `d4e6c97476e2ab7a6373391f8b4698d3057079a5` | 2905 |
| `docs/operations/providers.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `583acfc7efd332273c50872c3d4a41a3fa7777f4` | 8690 |
| `docs/operations/rate-limiting.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `c30ac09fb38faa40b3ddcc4a2a500b706fbdaef1` | 2826 |
| `docs/operations/route-optimization.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `b6cfb231a365df9b81b06e3590d38e4b6c0bc8b0` | 2698 |
| `docs/operations/routing-rollout.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `f23491aa618fb193daea7dab9510c88f90a25b06` | 11821 |
| `docs/operations/shadow-route-review.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `a27f3a509647a466faa4c772f0a3268709dd7c49` | 3999 |
| `docs/operations/site-key-isolation.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `f69f1c7714ceae8e8deb111d94bb13e061a16f84` | 728 |
| `docs/operations/verification.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `9f53266f0ed396341fb512b15d2b878e00ffbc52` | 6874 |
| `docs/operations/web-grounding.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `f34ece1bb90b9ebeefca5d0c938f0eafe8a89b4a` | 2823 |
| `docs/operations/workflow-database-authority-recovery-20261027.md` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `c8ca7c0e34ed1542f043b3b7d742d8ce249d5586` | 5401 |
| `docs/provenance/attestations/first-party-shadow-v1.md` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `744c12cfa1e390659feee223ccee8b010d69e16a` | 3871 |
| `docs/provenance/donor-baseline.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `bcbdfa1ba2d25cc08c51aafc2fffcbc87d17b9f8` | 555 |
| `docs/provenance/model-rights-attestation.template.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `4afed5a09b98c06f2ed1991406b06587032da632` | 1005 |
| `docs/provenance/model-rights-register.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `937e02d27a399e67ff386375b104e524019744b8` | 3185 |
| `docs/provenance/transplant-manifest.yaml` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `eba6d355591bc08f5d8051c4c8b60856560f341e` | 1269 |
| `docs/release-baseline-2026-09-30.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `00c54b2c9d85bcb9a9f721bc7abd4198e7323c77` | 4566 |
| `docs/release-evidence-2026-10-03-postgres.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `666db8561d59565adc916df0ffa1b8bf9dffe8b1` | 7132 |
| `docs/release-evidence-template.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `bf6135b51615b9532ed85523de3c4b5da28b03d1` | 2647 |
| `docs/release-handoff-2026-10-01.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `d7393012d4025b9fd0873698b499ed67c3eaaa55` | 2817 |
| `docs/release-handoff-2026-10-03.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `fd736f0d6a8315012bcb9846daaaf04803ae2c8a` | 9694 |
| `docs/release-handoff-2026-10-05-phase6.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `b54fb1075f1f804d180734c65718d86e56802451` | 13170 |
| `docs/release-handoff-2026-10-14-phase6-refresh.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `3beba3d54ddbff0b64d27b9d4c55452e0e684dfa` | 6600 |
| `docs/release-sprint1-auth-2026-09-30.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `2408073cae0e0cb87d10240149eb81bd7a85a80d` | 2536 |
| `docs/release-sprint2-public-chat-2026-09-30.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `3a8aae965a2441a016baa53da1560ece5f2d7dff` | 1708 |
| `docs/release-sprint3-distributed-rate-limiting-2026-09-30.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `c28250f0d38b8bad160a3e12c4256c5d76130b9a` | 1389 |
| `docs/research/dual-lineage-bench.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `0247100f6521f9f89fb3ddddb552214e5f0d8559` | 3912 |
| `docs/research/learning-data.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `8c799a2316e6336bfd7b30e949c8f04510a32c01` | 736 |
| `docs/research/minilm-training.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `b12b61ab71a6c4cfb41011e53c2df3c37f532711` | 3316 |
| `docs/research/operational-learning.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `72c9b19fb9be1689aad029e9d95107d55e015dd3` | 6472 |
| `docs/superpowers/plans/2026-09-27-self-aware-documentation.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `ce97427a2780b2f903f4d09910671e692a75ed44` | 4032 |
| `experiments/minilm-shadow-v1-promotion.json` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `01033489a9c0299ece5fb707e1072a9b84fcb620` | 93 |
| `experiments/minilm-shadow-v1-report.json` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `7fe4939d560c732c5b07587792c67c8a6d8fe47a` | 8422 |
| `experiments/minilm-shadow-v1-sha256.txt` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `daafc2aa5bb80ec1e0a9b191d855debe7bf790aa` | 429 |
| `experiments/release/live-smoke-keyless-2026-10-03.json` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `c31750f2b846735e3ea0d671ca36e3365951234a` | 7990 |
| `experiments/release/live-smoke-keyless-2026-10-05.json` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `bacf2d98775d1a90fc5583e77da8f34a982589c9` | 5300 |
| `experiments/release/release-check-2026-10-03-postgres.log` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `3e27b5fb69e8901c0d24e7bad97b7bd4d7dc4fa0` | 3809 |
| `experiments/release/release-check-2026-10-05-main-baseline.log` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `d5df36cf3231fdff15d0f667af9832159532181d` | 1160 |
| `experiments/release/release-check-2026-10-05-routing-candidate.log` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `cc5310c47897d8c588d6687def422b8cf65d808a` | 1394 |
| `integrations/siliconflow-mcp/requirements.txt` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `8faaf195eeb11f1e2c419659998edb948ce040fb` | 71 |
| `integrations/siliconflow-mcp/siliconflow_mcp_server.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `8a8b94a4e069d8e4c2e07333d680fc7a4259bfc1` | 11138 |
| `knowledge/public/ayahos-compute-v1.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `4742ff999f1275532319ee2bbf87e0a977b3c4a3` | 746 |
| `knowledge/public/ayahos-governance-v1.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `565e354b29a631983879fd145e30b0341b478d8c` | 777 |
| `knowledge/public/ayahos-retrieval-v1.md` | LEGACY_ONLY | — | ayahos-platform (docs/evidence; validate freshness) | `b68af7d08eb81b046d12101c30328d38186b7671` | 734 |
| `migration/repositories.json` | LEGACY_ONLY | — | unassigned — classify before migration | `97733990b63f2cc82aaae6f19f92b560551dcee8` | 10763 |
| `ml-requirements.txt` | EXACT_BLOB_PRESENT | ayahos-workloads | ayahos-workloads | `42412f9b8e9a0e5e76e6c224e4c22c2974ff68b0` | 344 |
| `models/WEIGHTS.md` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `11d9bcdd34504b1dc1c5d0ca193bcc8270b8f497` | 1497 |
| `models/classifiers/first-party-shadow-v1.json` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `8b91245369dcf5c420b3117e27f391a783e9d685` | 144590 |
| `models/classifiers/minilm-shadow-v1.json` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `52ebc90f4cb8628bac620e723c656da5d016fe4e` | 96838 |
| `models/manifests/all-MiniLM-L6-v2.json` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `69f7742e3cb4a1906616926101998ba16b457775` | 2092 |
| `models/weight-inventory.json` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-workloads | ayahos-core, ayahos-workloads | `15b783447328c928aaafff7d7d98ffdf407c0979` | 5411 |
| `oracle-mcp-requirements.txt` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `4aad6f38b84bf5c597cccd109aa4763e45f61100` | 91 |
| `oracle_mcp_server.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `5be26d586a3407dfc606096a5b99ac9fb64e2e2f` | 27304 |
| `package.json` | SAME_PATH_DIVERGENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `2ad30c78d85504fd80d69bc251ddfd2ad74b0560` | 894 |
| `packages/shared/package.json` | SAME_PATH_DIVERGENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `41b9f294ae0495ec722d1556ee6e6a8decbdc51d` | 261 |
| `packages/shared/src/format.test.ts` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `1b53237aa32ab88f79b12b0a373157fd301628d8` | 632 |
| `packages/shared/src/format.ts` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `4dbfe70e9d90e7978e017af62117250d46fb6a3b` | 431 |
| `packages/shared/src/index.ts` | SAME_PATH_DIVERGENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `991930812a2af7d8aebe69df37f5535464562905` | 312 |
| `packages/shared/src/response-text.test.ts` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `422ff5c8f0858a47e9aa27f6996acc6ed78a4bd7` | 2222 |
| `packages/shared/src/response-text.ts` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `0bc1a6a08cedde272ddc94270f6eb5e5df26ce9a` | 1560 |
| `packages/shared/src/theme.test.ts` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `a471469e51d7f01a1541b2a09a96b5ebd1461cd1` | 1933 |
| `packages/shared/src/theme.ts` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `947159de26f29ca3ca05649cddb6e87caebdd874` | 1484 |
| `packages/shared/tsconfig.json` | EXACT_BLOB_PRESENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `0f266d60830cdc2c0487db3e5d9615832ed20cf6` | 229 |
| `pnpm-lock.yaml` | SAME_PATH_DIVERGENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `89990f59621a691f5f57dd5a60213ab6b2fb379a` | 182573 |
| `pnpm-workspace.yaml` | SAME_PATH_DIVERGENT | ayahos-site, ayahos-admin | ayahos-site, ayahos-admin | `56f0ac80d2eb5209606227250dc177735b0f52c2` | 198 |
| `render.yaml` | LEGACY_ONLY | — | unassigned — classify before migration | `ba42ef95b6137e777af31880176e5126750eaea2` | 19404 |
| `renovate.json` | LEGACY_ONLY | — | unassigned — classify before migration | `db618987d4919a67c5913652f105c693d21bd295` | 538 |
| `scripts/bootstrap_codespace.sh` | LEGACY_ONLY | — | unassigned — classify before migration | `565fe474748bda7a7b52e4e3a894bf91879e67f4` | 399 |
| `scripts/bootstrap_google_agent_registry.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `adb42265367b1f241ff09498c695967d3bd79bef` | 1922 |
| `scripts/cache_minilm.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `c4252f1c4768ced044bb80af276699017eccb9c3` | 3469 |
| `scripts/check_service_inventory.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `62ac778bd12d27cb13e4057eb754affa60c732db` | 2498 |
| `scripts/ci/bootstrap_api_env.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `e9ed7714550058815a7133814c250a41d7ce78e8` | 1417 |
| `scripts/ci/canary.sh` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `dd41fd198a830779a7b69676aec24a20148baa58` | 1753 |
| `scripts/ci/container-smoke.sh` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `f4fdaec1a49349dc9fc5221a5d91937a923b9565` | 743 |
| `scripts/ci/deployable-container-smoke.sh` | SAME_PATH_DIVERGENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `d9cba663cc41974ff326f9483c269acc936607bd` | 2106 |
| `scripts/ci/live-release.sh` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `06c9f27dcecedbfb3dd15ab2447ad265f4c00275` | 1583 |
| `scripts/ci/live_chat_gate.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `56d98e0d92d99cb6729875fb7b5e61b1131c7710` | 7249 |
| `scripts/ci/minilm-train.sh` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `1ea4147e23e9243f0e68e40f4e0c2b704228c63a` | 2768 |
| `scripts/ci/octopus_db_backup.sh` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `c8e209f2d9612268aa3641ae69cd509869aaea1e` | 3208 |
| `scripts/ci/octopus_status_relay.mjs` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `4b007ca12e2ab8c08135c65a9611ed923130103c` | 5016 |
| `scripts/ci/octopus_verify.sh` | SAME_PATH_DIVERGENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `ce3be50d7a7711607bd48bffa064c08caecdb2a8` | 8866 |
| `scripts/ci/post-deploy.sh` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `136a123bba403e95b0d05a176ae5af0e8e96ddb7` | 2201 |
| `scripts/ci/production-release.sh` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `f3be41d27f37c77effd95327276d519667832aa2` | 372 |
| `scripts/ci/public_site_browser_smoke.py` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `818c3abdcb085d4dd6a766fb32461af2a052e4cf` | 4716 |
| `scripts/ci/requirements-browser.txt` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `e9493042f5600a9b85c6b52234a323782e6d61c5` | 128 |
| `scripts/ci/resource_diagnostics.sh` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `67766f0ff427544b0215d7bdb7ccca151e113121` | 2230 |
| `scripts/ci/test_database_guard.sh` | EXACT_BLOB_PRESENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `65042c8290f533ee077087a8fd4e5aa161b391f8` | 1127 |
| `scripts/ci/tests/test_db_schema_bootstrap.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `4e8cb7631545966abfaffd17e23aa9c008049c2a` | 3450 |
| `scripts/ci/tests/test_deployable_container_entrypoint.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `f0325c9b6582f50856709b4f7675f81f1b11f9fb` | 2324 |
| `scripts/ci/tests/test_live_chat_gate.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `f63f22c590b058f2bb30444280235fd8ab072bfb` | 6584 |
| `scripts/ci/tests/test_octopus_db_backup_migration.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `01d259bad22116ec632dd2b1423ac2cd3473cd26` | 6757 |
| `scripts/ci/tests/test_octopus_status_relay.mjs` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `a73dd8d06d5ce30f9c4f278d0b97ba3452d7b44a` | 5924 |
| `scripts/ci/tests/test_public_site_target.py` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `7ff0ed2d896bc5f330902e5c7f74261be8558d67` | 6905 |
| `scripts/ci/tests/test_rag_env_bootstrap.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `4e7d31a75deccb2a676fd1f17cfeda1299f429ca` | 2091 |
| `scripts/ci/tests/test_render_db_safety.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `17b7593e2799943dec5e41e16d3d55b5c82717fd` | 1777 |
| `scripts/ci/verify.sh` | SAME_PATH_DIVERGENT | ayahos-core, ayahos-platform | ayahos-core, ayahos-platform | `1a44e80131fb5abf83bfdeb01f3f0f15b5353d2f` | 7112 |
| `scripts/codespace_status.sh` | LEGACY_ONLY | — | unassigned — classify before migration | `11dac15948bf7cd00b381f18b868c99216057cc5` | 426 |
| `scripts/control_edge_contract_probe.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `fe844f99b871859d84e0385046c14f298f764a38` | 2147 |
| `scripts/datadog_dashboard.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `b1d816ddc231f5a2e5299caad47b0338b4c04d45` | 7825 |
| `scripts/db/__init__.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `5d876185187fe9dd42b0b6a03533561fee4e0c3f` | 62 |
| `scripts/db/backup_freshness.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `de53aab41bb47032cfd89aef24d43eae120e5ddf` | 4378 |
| `scripts/db/backup_postgres.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `432c7635210ad59a4600c00394afbaf292aa5834` | 7670 |
| `scripts/db/postgres_env.py` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `07943989ee5a90f780ee478096d6acc38dcfb1ba` | 663 |
| `scripts/db/provision_workflow_db_role.sql` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `7aae8729e7555846c7c46cc6b6a3ae6cf4408a87` | 2569 |
| `scripts/db/rag_env_bootstrap.sh` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `90b70cc78132e6ad798a7548e851300ef5cfbbcf` | 812 |
| `scripts/db/rehearse_recovery.py` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `03038074ab08f003a6924ca23cd59cb577523acc` | 5437 |
| `scripts/db/restore_verify.py` | SAME_PATH_DIVERGENT | ayahos-platform | ayahos-platform | `17fd28f276ca903050a4e842cae1c5716590c77c` | 7589 |
| `scripts/db/runtime_targets.py` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `594605b27330fbc4186b034dae97cb0f73cbfe89` | 2464 |
| `scripts/db/schema_startup.sh` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `8bc794db04cae629a82c04c08839d8683fdd5c9d` | 1015 |
| `scripts/db/verify_workflow_db_role_isolated.sql` | LEGACY_ONLY | — | ayahos-platform (semantic review; runtime assets may belong elsewhere) | `2a2a1d65c18c6b62e530ecbeba141d6e52e93f82` | 663 |
| `scripts/devpilot_e2e.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `f56060c94c4eb9bf611ff8f8a0f62b4826364ff3` | 19208 |
| `scripts/generate_minilm_golden.py` | LEGACY_ONLY | — | unassigned — classify before migration | `8b8e6bf3c839d5458addd0e959f82bdd32e0f44d` | 9734 |
| `scripts/generate_ruby_client.py` | SAME_PATH_DIVERGENT | ayahos-core | ayahos-core | `dd548e414574a76e77f15c71aa37b05e7f0a6323` | 23584 |
| `scripts/google_agent_registry_readonly_smoke.py` | LEGACY_ONLY | — | unassigned — classify before migration | `7d5df3aa2eff3980ff0565ea7a6faf516c29fe9f` | 1865 |
| `scripts/live_e2e.sh` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `ccf60598a8dab10bca2889b994028361236a63fb` | 11216 |
| `scripts/live_rag_smoke.rb` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `6560f3ec2551766b7783a93c0292474c78449596` | 11620 |
| `scripts/live_rate_limit_smoke.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `1f39326d74cc6e9a1400f98ed9366bfb5f6d2501` | 5301 |
| `scripts/live_release_smoke.rb` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `cffc621207f3ca9ffa692ef419157c514e89e9d5` | 18379 |
| `scripts/live_workflow_smoke.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `f52fb6d8a878458cb82767df7d71994f0488a5de` | 4862 |
| `scripts/migration/README.md` | LEGACY_ONLY | — | unassigned — classify before migration | `04767b6ff1d189f98e7a9c09cd4f3c2819e6d93d` | 3957 |
| `scripts/migration/create_repositories.py` | LEGACY_ONLY | — | unassigned — classify before migration | `45aaf2f222119638cc186111b497fa6eae250483` | 4707 |
| `scripts/migration/export_site.py` | LEGACY_ONLY | — | unassigned — classify before migration | `16f479bfc4e060213b0099dda966701a4bfc6a06` | 9295 |
| `scripts/migration/repositories.py` | LEGACY_ONLY | — | unassigned — classify before migration | `99bfd1998feb993b0df202191f0f134031c3cb05` | 7901 |
| `scripts/migration/test_create_repositories.py` | LEGACY_ONLY | — | unassigned — classify before migration | `f5eb3d5e1a79c0fbf452eb6d10fa497713a40da0` | 3765 |
| `scripts/migration/test_export_site.py` | LEGACY_ONLY | — | unassigned — classify before migration | `da1f95830fde646a31b97bf748403811153f7442` | 6402 |
| `scripts/migration/test_repositories.py` | LEGACY_ONLY | — | unassigned — classify before migration | `fad34337c330c22b7497d68cb3f292c9f86ac1c5` | 5783 |
| `scripts/minilm_drift_check.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `5a75c6e299a1051367c26cd696a3e94ad95de415` | 39153 |
| `scripts/operational_route_gate.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `550769d00cc764b97c630e75d2349624c286cba9` | 5626 |
| `scripts/performance_gate.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `0dd531246e2295dd4ed7ab539128334cc1b8017f` | 4595 |
| `scripts/provider_metrics_gate.py` | LEGACY_ONLY | — | unassigned — classify before migration | `cd2115f29f7d1aea7b2edb9897cea9b2607dc601` | 1999 |
| `scripts/provider_reliability.py` | LEGACY_ONLY | — | unassigned — classify before migration | `170100ca351eb4d834101af2f24b5bf7a014ee77` | 1727 |
| `scripts/provision_cloudflare_jev_gateway.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `aaaf45f815aa10c03aefb3d80aec75616484a4b1` | 5602 |
| `scripts/public_chat_smoke.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `f44aa5bc3649fd7e6221cbe4d20f672a9073ffa3` | 2882 |
| `scripts/publish_release_evidence.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `72498bcdd6d06f860d165d56438d9dd709d1fa82` | 1671 |
| `scripts/release_gate.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `41159086d8c1c681f0ba4c53667db3f30e319690` | 5446 |
| `scripts/render_datadog_setup.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `f5b4966eb7b0f2844fbfc746dbf677d8a717b54e` | 3298 |
| `scripts/sandbox_worker_smoke.py` | LEGACY_ONLY | — | unassigned — classify before migration | `a361f7a69035450315e19ee7aefa2b1a9a482225` | 2274 |
| `scripts/setup-cloudflare-agent.mjs` | LEGACY_ONLY | — | unassigned — classify before migration | `f54f042ac1bb4f96f04ede645ddd9ffafcb78980` | 2553 |
| `scripts/shadow_route_gate.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `989cd47ffa96ffe382e829bdc7ce107e31728a9f` | 6155 |
| `scripts/smoke_support.rb` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `3ffcfe0d97a51feaf7b85108390b9cf5984bdb69` | 6676 |
| `scripts/start-dual-lineage.sh` | LEGACY_ONLY | — | unassigned — classify before migration | `10691cbb315f87fc8e172d0b42d2549686a4cc86` | 2491 |
| `scripts/statistical_evidence_gate.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `020dd375d6b760e7b51a2dab2f10dc20b64d0561` | 3213 |
| `scripts/test/datadog_dashboard_test.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `52d20c2fd17cfec032b2424070521c569345be06` | 8500 |
| `scripts/test/live_release_smoke_test.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `967a221bf2237581afef160c98128641e2199d14` | 5150 |
| `scripts/test/smoke_support_test.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `74a0aa632ed59531b707b883908aa9606f9719f5` | 5257 |
| `scripts/train_first_party_shadow.py` | LEGACY_ONLY | — | unassigned — classify before migration | `825a098ac76c58056d83188b68d18324bccd0a3d` | 5278 |
| `scripts/verify-postgres.ps1` | LEGACY_ONLY | — | unassigned — classify before migration | `f898d52a8ad4ca8c885813f3b1e1f7da0b4dfc5a` | 2942 |
| `scripts/verify_agent_registry_config.py` | LEGACY_ONLY | — | unassigned — classify before migration | `3075c60ff818dff8af6ad169b28043b8b0740e7e` | 1709 |
| `scripts/verify_agent_registry_deployment.py` | LEGACY_ONLY | — | unassigned — classify before migration | `fa49c9f3221a63ba1f20e1962f43cf0bf853c11f` | 1186 |
| `scripts/verify_cloudflare_zero_spend.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `3e2e35cafe3eb9217d89ca846a70225b5a5aabe4` | 2632 |
| `scripts/verify_cloudflare_zero_spend.rb` | LEGACY_ONLY | — | unassigned — classify before migration | `54352897b6d1e459eade3defd86974de5e19fd97` | 2180 |
| `scripts/verify_node001_gpu_proof.rb` | EXACT_BLOB_PRESENT | ayahos-platform | ayahos-platform | `45117498c860aa76e12ddfc1ba892d9f1ef1687d` | 13238 |
| `scripts/verify_public_site.sh` | LEGACY_ONLY | — | unassigned — classify before migration | `1f2bcb2804b4d7fcc3a8a6e1ff132a7e75c54f2b` | 1530 |
| `scripts/verify_weight_inventory.py` | EXACT_BLOB_PRESENT | ayahos-core | ayahos-core | `5f5e87cb710d4b14dcb98f246b3db96bc0052111` | 9199 |
| `tests/test_node_rag_embedding_launcher_contract.py` | SAME_PATH_DIVERGENT | ayahos-workloads | ayahos-workloads | `08c5924ffa2ceaa48fbaa26cf04fc3f51c75922c` | 1143 |

## Important limitations / next gate

- The inventory does not inspect file contents or Git ancestry equivalence; only path, blob SHA, and size are compared.
- Git LFS pointers, submodules, symlinks, executable modes, release tags, and commit-history preservation require separate checks before a merge strategy is selected.
- The HQ repository trees overlap heavily in common root files; this report lists every legacy file once and all HQ locations for the same path.
- Next gate: content-level diff review for all 273 divergent paths, classification/owner review for all 215 legacy-only paths, plus history/provenance and executable-mode audit. Only then produce a PR-by-PR transplant plan.
