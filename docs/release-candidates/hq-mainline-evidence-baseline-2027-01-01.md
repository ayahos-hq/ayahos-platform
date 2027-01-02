# AyahOS HQ mainline evidence baseline — 2027-01-01

**Classification:** source-state inventory only; not a release manifest or deployment attestation.
**Disposition:** `HOLD` for release promotion until every required gate below is evidenced against the exact candidate SHAs.

## Canonical HQ source heads observed

| Repository | Branch | Observed commit |
| --- | --- | --- |
| `ayahos-site` | `main` | `e422de53666091e7eb903f8eeace5d37a695f8ac` |
| `ayahos-core` | `main` | `35319e1634927826dae334b3462b2590ffccbc0f` |
| `ayahos-admin` | `main` | `3c740c1c11de5e6488f07f7fc2929a06dc83c8aa` |
| `ayahos-platform` | `main` | `60eafea7e163841b4f42a980f04641c896f19059` |
| `ayahos-workloads` | `main` | `389b6da220e679891dddf3438033cda465a8657f` |

These are source refs observed during the audit. They are not claimed to be deployed SHAs.

## Historical manifest boundary

The root `release-manifest.json` remains the historical `hq-candidate-20261210-production-current` snapshot recorded at `2026-12-11T04:43:00Z`. It must not be rewritten to substitute newer `main` SHAs: that would conflate source state with production-serving state and invalidate the historical evidence record.

## Current release gates

| Gate | State for the five observed mainline SHAs |
| --- | --- |
| Exact production-serving SHA for each component | `UNKNOWN` — not freshly probed |
| Independent artifact/build digests | `PENDING` — not established for this source baseline |
| Cross-repository API and artifact acceptance | `PENDING` |
| Authenticated live smoke | `NOT RE-RUN` against these SHAs |
| Database restore rehearsal | `NOT RE-RUN` against these SHAs |
| Octopus exact-SHA attestation | `NOT RE-RUN` against these SHAs |
| Rollback rehearsal | `NOT RE-RUN` against these SHAs |

Historical December rehearsal records remain useful historical evidence, but they do not attest the January source heads.

## Required next step

Create a new candidate manifest only after the intended component SHAs are selected. Build and independently verify artifacts, run the cross-repository contract and release checks, and record fresh authenticated/live, database-restore, Octopus exact-SHA, and rollback evidence. Missing or stale evidence remains `HOLD`; no deployment is implied by this document.
