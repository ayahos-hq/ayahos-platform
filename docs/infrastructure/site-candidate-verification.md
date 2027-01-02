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

## Explicit mirror-backed mode (no external egress)

The default remains strict `--offline` with the existing cache argument. A
separate reviewed preproduction worker may opt in to mirror-backed verification
when pnpm's offline metadata implementation cannot consume its own cache.
This is **not** strict offline mode. It does not change release authority.

Prepare the immutable snapshot separately on a credential-free, connected
worker against the exact reviewed Site lock. Fetch full packuments from the
official HTTPS npm registry, record each exact locked version, integrity,
publish timestamp, tarball origin, retrieval time, body SHA-256 and body size;
preserve the raw response. Include every attestation declared by those locked
versions, with its official URL, HTTP 200 response, retrieval time, raw body
and digest. The validated directory contains `mirror-manifest.json`,
`packuments/<sha256>.json`, and `attestations/<sha256>.json`. Its manifest
schema 1 binds `source_sha`, `lock_sha256`, `node_major: 24`,
`pnpm_version`, `official_registry`, `packages`, `attestations`, and an
empty `failures` array. Review and authenticate the manifest digest from the
preparation worker separately; the digest alone does not authenticate its
origin. Preserve the existing verified package tarball/content store.

Use a disposable Linux worker with **preinstalled reviewed PyYAML**, Python
3.11+, Node 24, the exact reviewed Site pnpm pin, Git, util-linux `unshare`,
and iproute2. No packages or tools should be installed in the disconnected
worker. The process must enter a dedicated single-ID user/network namespace;
the verifier checks interfaces and IPv4/IPv6 routes and only enables loopback.

```sh
unshare -Urn python3 scripts/octopus/verify-site-candidate.py \
  --dependency-mode mirror \
  --platform-sha "$REVIEWED_PLATFORM_SHA" \
  --manifest docs/release-candidates/hq-candidate-20270102.json \
  --site /isolated/ayahos-site \
  --store /isolated/pnpm-store \
  --mirror-snapshot /isolated/immutable-npm-mirror \
  --mirror-manifest-sha256 "$AUTHENTICATED_MIRROR_MANIFEST_SHA256" \
  --output /isolated/evidence/site-candidate
```

No external registry adapter is configurable. The verifier opens its own
read-only loopback server, rechecks payload digests when served, fails on any
unknown path, missing declared attestation, wrong lock/pin/digest/origin, or
non-loopback interface/route. It runs normal pnpm
`--frozen-lockfile --no-trust-lockfile` against that server and requires the
actual supply-chain pass message; no trust-lockfile override or age policy
bypass is permitted. The server cannot serve tarballs: a missing dependency in
the trusted content store fails closed. The server shuts down before the
remaining build steps. The receipt identifies
`local-mirror-backed-source-build-only`, snapshot digest, namespace/route
proof and actual mirror request counts; `release_approved` remains false.
This is local evidence only, not an Octopus or production acceptance.
