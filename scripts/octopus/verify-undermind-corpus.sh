#!/usr/bin/env bash
# Octopus verification lane for the Undermind RAG corpus infrastructure
# (ayahos-workloads scripts/undermind_corpus_sync.py + manifest).
#
# Development verification only: clones ayahos-workloads at the same pinned
# SHA as the ayahos-rails lane, runs the corpus pipeline unit tests, and
# validates the manifest (taxonomy, caps, probes, unique sources, no secret
# patterns). It never touches production, needs no RAG token, and does not
# embed or ingest anything. Production refresh is the operator runbook
# (.octopus/runbooks/undermind-corpus-refresh.ocl), gated on credentials
# that stay in place (see docs/infrastructure/undermind-corpus.md).
#
# Required Octopus variable (sensitive, server-side, never in git):
#   HQ_GIT_READ_TOKEN — same read-only workloads credential as the rails lane.
# Optional: AYAHOS_RAILS_WORKLOADS_SHA pin (shared candidate pin).
# Local proof override: AYAHOS_WORKLOADS_SOURCE_DIR existing checkout.
set -euo pipefail

fail() { printf 'undermind-corpus lane: %s\n' "$*" >&2; exit 2; }

octopus_var() {
  if command -v get_octopusvariable >/dev/null 2>&1; then
    get_octopusvariable "$1" 2>/dev/null || true
  fi
}

WORKLOADS_SHA="${AYAHOS_RAILS_WORKLOADS_SHA:-$(octopus_var AYAHOS_RAILS_WORKLOADS_SHA)}"
WORKLOADS_SHA="${WORKLOADS_SHA:-ddc1c2a75d1dbd24e9698a6860c463276202deb7}"
[[ "$WORKLOADS_SHA" =~ ^[0-9a-f]{40}$ ]] || fail "AYAHOS_RAILS_WORKLOADS_SHA must be a full 40-hex commit SHA"

scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
source_dir="$scratch/ayahos-workloads"

if [[ -n "${AYAHOS_WORKLOADS_SOURCE_DIR:-}" ]]; then
  [[ -f "$AYAHOS_WORKLOADS_SOURCE_DIR/scripts/undermind_corpus_sync.py" ]] ||
    fail "AYAHOS_WORKLOADS_SOURCE_DIR has no scripts/undermind_corpus_sync.py"
  cp -a "$AYAHOS_WORKLOADS_SOURCE_DIR" "$source_dir"
else
  token="${HQ_GIT_READ_TOKEN:-$(octopus_var HQ_GIT_READ_TOKEN)}"
  if ! command -v git >/dev/null 2>&1 || { [[ "$token" == *"PRIVATE KEY"* ]] && ! command -v ssh >/dev/null 2>&1; }; then
    if command -v apt-get >/dev/null 2>&1; then
      apt-get update -qq
      DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
        git openssh-client >/dev/null
    fi
  fi
  command -v git >/dev/null 2>&1 || fail "git unavailable in execution container"
  if [[ "$token" == *"PRIVATE KEY"* ]]; then
    key_file="$scratch/deploy_key"
    printf '%s\n' "$token" > "$key_file"
    chmod 600 "$key_file"
    printf 'github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl\n' \
      > "$scratch/known_hosts"
    GIT_SSH_COMMAND="ssh -i $key_file -o IdentitiesOnly=yes -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=$scratch/known_hosts" \
      git clone --quiet --no-checkout git@github.com:ayahos-hq/ayahos-workloads.git "$source_dir" ||
      fail "SSH clone of ayahos-hq/ayahos-workloads failed (check deploy key is read-only on that repo)"
    rm -f "$key_file"
  elif [[ -n "$token" ]]; then
    HQ_GIT_READ_TOKEN="$token" git -c credential.helper='!f() { echo username=x-access-token; echo "password=$HQ_GIT_READ_TOKEN"; }; f' \
      clone --quiet --no-checkout https://github.com/ayahos-hq/ayahos-workloads.git "$source_dir" ||
      fail "clone of ayahos-hq/ayahos-workloads failed (check HQ_GIT_READ_TOKEN scope)"
  else
    git clone --quiet --no-checkout https://github.com/ayahos-hq/ayahos-workloads.git "$source_dir" ||
      fail "clone failed and HQ_GIT_READ_TOKEN is unset"
  fi
  unset token
  git -C "$source_dir" checkout --detach --quiet "$WORKLOADS_SHA" ||
    fail "workloads SHA $WORKLOADS_SHA not found"
  actual="$(git -C "$source_dir" rev-parse HEAD)"
  [[ "$actual" == "$WORKLOADS_SHA" ]] || fail "checked out $actual, expected $WORKLOADS_SHA"
fi

command -v python3 >/dev/null 2>&1 || fail "python3 unavailable in execution container"
cd "$source_dir"
[[ -f scripts/undermind_corpus_sync.py && -f deploy/undermind-corpus/manifest.json ]] ||
  fail "corpus pipeline or manifest missing at $WORKLOADS_SHA"

printf 'undermind-corpus lane: workloads %s, %s\n' "$WORKLOADS_SHA" "$(python3 --version)"
python3 -m unittest discover -s scripts -p 'test_undermind_corpus*.py' -v
python3 - <<'PY'
import json, re, sys
m = json.load(open("deploy/undermind-corpus/manifest.json"))
docs = m.get("documents", [])
cats = {"policy-governance","architecture-adr","security","ops-runbooks",
        "rag-control","deployment-octopus","observability","product-surfaces"}
assert 0 < len(docs) <= 80, f"doc count {len(docs)} outside smart cap 1..80"
sources = [d["source"] for d in docs]
assert len(sources) == len(set(sources)), "duplicate sources"
for d in docs:
    assert d["category"] in cats, d
    assert d["source"].startswith("ayahos-hq/") and "@" not in d["source"], d["source"]
    assert len(d.get("rationale", "")) >= 10, d["source"]
probes = m.get("probes", {})
assert len(probes.get("relevant", [])) >= 8, "need >=8 relevant probes"
assert len(probes.get("irrelevant", [])) >= 4, "need >=4 irrelevant probes"
raw = open("deploy/undermind-corpus/manifest.json").read()
assert not re.search(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)", raw), "secret pattern in manifest"
from collections import Counter
print("manifest ok:", len(docs), "docs", dict(Counter(d["category"] for d in docs)))
PY

printf 'undermind-corpus lane PASSED for workloads %s (unit tests + manifest; no prod ingest)\n' "$WORKLOADS_SHA"
