# Development note: merge the legacy monorepo before retirement

**Status:** Owner-directed requirement; merge work not yet planned or executed.  
**Priority:** P0 for source-of-truth reconciliation; implementation sequencing to be determined.  
**Recorded:** 2026-12-19

## Owner direction

The owner has clarified that the legacy repository `fuaadabdullah/AyahOS_Dual_Lineage` is not simply obsolete or disposable: it **needs to be merged** into the current AyahOS/HQ codebase. Treat this as an explicit development requirement, not as permission to archive, delete, or abandon its remaining content.

## Current evidence and constraints

- The legacy repository is archived on GitHub.
- The HQ repositories are `ayahos-site`, `ayahos-core`, `ayahos-admin`, `ayahos-platform`, and `ayahos-workloads`.
- The platform repository documents a pinned extraction from the legacy monorepo and explicitly warns that its copied source retains legacy monorepo-relative paths and is not, by itself, a deployable multi-repository pipeline.
- Historical migration records describe staged extraction and provenance checks, but their dates and status claims must be revalidated against current repository trees, commit SHAs, CI, and deployed artifacts.
- The live Cloudflare Pages inventory shows both `ayahos.pages.dev` and `ayahos-site.pages.dev` projects in the `AyahOS_HQ` account. The `ayahos.pages.dev` production deployment is pinned to commit `56b776abbe3e0bd8528537f52dfe5419a83d5437` from `ayahos-site/main`, deployed 2026-12-12. This is evidence of a deployed Site artifact, not proof that every legacy monorepo component has been merged or that the entire HQ migration is complete.
- A separate Cloudflare account named `AyahOS-hq` returned no Pages projects during this read-only check. Do not infer that it is the active production account.

## Required work before declaring the legacy repository retired

1. Reconcile the legacy repository's complete tracked tree against all five HQ repositories, including history and executable file modes where relevant.
2. Identify legacy paths, services, scripts, workflows, runtime components, and documentation that were not migrated, were partially migrated, or were copied with stale monorepo assumptions.
3. Build an explicit destination map for every retained component. Preserve the existing boundaries: Overmind, Undermind, and Shared Spine authority remain in Core; Site, Admin, Platform, and Workloads retain their intended responsibilities.
4. Identify duplicate, conflicting, obsolete, or intentionally excluded files. Record the rationale for each exclusion; do not silently discard code.
5. Verify provenance and dependency/build-context changes at exact commit SHAs. Revalidate tests and CI in the destination repositories.
6. Determine whether a coordinated integration repository or release assembly is required. Do not create a second policy authority or duplicate production runtime.
7. Prepare a merge plan with ordered PRs, dependency sequencing, rollback strategy, and explicit acceptance criteria.
8. Only after owner review and successful verification may the legacy repository's archival/retirement status be reconsidered. Do not unarchive, merge, delete, force-push, or change production routing as part of this note.

## Acceptance criteria

- Every legacy tracked file is classified as migrated, intentionally excluded with rationale, or still outstanding.
- Every retained component has one authoritative destination.
- No required runtime, CI, deployment, operational, or documentation behavior is lost.
- Provenance, tests, build context, and integration checks pass at recorded immutable SHAs.
- Production deployment identity and rollback path are verified before any cutover.
- The owner explicitly approves the final merge/cutover plan.

## Phase 0 follow-up

Treat this as a first-class item in `AYAHOS_HQ_DEBUG_BASELINE.md` and the Phase 0 backlog: **legacy monorepo reconciliation and merge is required; repository archival is not equivalent to migration completion.**
