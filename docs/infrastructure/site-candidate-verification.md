# Site candidate source verification (preproduction only)

This is an offline source/build evidence lane, not an Octopus release process.
It is deliberately not wired into the existing HQ Development verification
project or the Core release lane. Keep the candidate manifest pending. A
separate reviewed Site preproduction worker can run this tool after the
candidate Platform and Site commits are independently selected.

Prerequisites: a dedicated disposable Linux worker with Node 24, the exact pnpm 12.x version pinned by the reviewed Site
`packageManager` field,
Python 3.11+, Git, an already populated trusted pnpm store and its pnpm 12 metadata mirror, and an isolated
network policy that denies external egress during this command. Fetch the
private repositories and dependency cache in a separate, authorized preparation
step; do not expose Git, Cloudflare, production API, or database credentials to
the verification worker. The script copies the dedicated metadata cache to a temporary home
so the offline supply-chain policy is not disabled, and uses an allowlisted
environment, but is not an OS sandbox. Only run reviewed source and trusted
toolchain/cache on the dedicated worker.

Check out the exact reviewed Platform Git commit and the exact candidate Site
commit, both clean. Use the immutable candidate manifest from Platform itself.

```sh
python3 scripts/octopus/verify-site-candidate.py \
  --platform-sha "$REVIEWED_PLATFORM_SHA" \
  --manifest docs/release-candidates/hq-candidate-20270102.json \
  --site /isolated/ayahos-site \
  --store /isolated/pnpm-store \
  --metadata-cache /isolated/pnpm-cache/v12 \
  --output /isolated/evidence/site-candidate
```

Output must not already exist or be inside either checkout/cache. The tool
validates committed candidate bytes and Platform ancestry, checks Site exact
HEAD and cleanliness, reads the committed exact pnpm version (no range, URL,
or integrity suffix), matches the actual tool and records it in the receipt,
builds in a fresh local clone, installs with
`--offline --frozen-lockfile`, runs migration/source verification, lint,
type-check, unit tests, static export, and local Pages Functions bundling. It
does not run browser tests, live API traffic, Wrangler deploy/upload, or any
Octopus API calls. Missing commands, failed tests, missing output, wrong SHA,
dirty source or mismatching non-null candidate artifact digest prevent receipt
creation.

The output directory includes the static export, Functions bundle and a
receipt. The artifact inventory SHA-256 hashes the canonical UTF-8 JSON array
of relative POSIX paths, file sizes and SHA-256 values, sorted by path, with
sorted object keys, compact separators and a terminal newline. The receipt
itself is excluded from the inventory; the manifest digest hashes its
committed bytes. This hash contract identifies the local artifact; it is not
a Cloudflare deployment ID or a signed approval. Archive the actual artifact
and receipt together in the dedicated preproduction evidence store. Recompute
the inventory before relying on it. An authenticated CI record must separately
identify the trusted worker and exact invocation.

The receipt explicitly records `release_approved: false`. It cannot satisfy
the still-pending isolated staging credential/API smoke, authenticated live
smoke, Octopus exact-candidate release authorization, cross-repository checks,
or rollback rehearsal. Do not deploy from this process. No production
manifest, authoritative acceptance state or live Octopus project is changed.
