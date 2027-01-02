#!/usr/bin/env bash
# Octopus verification lane for ayahos-workloads apps/ayahos-rails (ADR 0001).
#
# Runs in a ruby:4.0.10 execution container (see .octopus/deployment_process.ocl)
# so this lane is the Ruby 4.0.10 runtime gate Phase 1 left unverified: it
# clones ayahos-workloads at a pinned SHA, asserts the Ruby pin, installs the
# bundle, and runs the app's bin/ci (RuboCop, bundler-audit, Brakeman, tests).
# It does not build the Docker image (no daemon in the execution container),
# deploy anything, or touch a database.
#
# Required Octopus variable (sensitive, set server-side, never in git):
#   HQ_GIT_READ_TOKEN — read-only credential able to clone the private
#   ayahos-hq/ayahos-workloads repository: either an SSH private key for a
#   read-only deploy key on that repo (preferred, least privilege, no
#   expiry) or an HTTPS GitHub token. Without it the clone fails closed.
# Required Octopus variable:
#   AYAHOS_RAILS_WORKLOADS_SHA — exact workloads commit to verify.
#   Candidate-scoped evidence: bump the .octopus/variables.ocl
#   pin per candidate, exactly like release-manifest.json component pins.
# Local proof override (not used by Octopus):
#   AYAHOS_WORKLOADS_SOURCE_DIR — existing workloads checkout to verify in a
#   scratch copy instead of cloning.
#   AYAHOS_RAILS_ALLOW_RUBY_MISMATCH=1 — local toolchains older than the pin;
#   never set this in Octopus.
set -euo pipefail

if [[ $# -gt 1 ]] || { [[ $# -eq 1 ]] && [[ ! "$1" =~ ^[0-9a-fA-F]{64}$ ]]; }; then
  printf '%s\n' "Invalid Octopus source digest arguments" >&2
  exit 2
fi

fail() { printf 'ayahos-rails lane: %s\n' "$*" >&2; exit 2; }

octopus_var() {
  if command -v get_octopusvariable >/dev/null 2>&1; then
    get_octopusvariable "$1" 2>/dev/null || true
  fi
}

if [[ $# -eq 1 ]] || command -v get_octopusvariable >/dev/null 2>&1; then
  [[ -z "${AYAHOS_WORKLOADS_SOURCE_DIR:-}" && "${AYAHOS_RAILS_ALLOW_RUBY_MISMATCH:-}" != "1" ]] ||
    fail "local overrides are forbidden in the Octopus lane"
fi
WORKLOADS_SHA="${AYAHOS_RAILS_WORKLOADS_SHA:-$(octopus_var AYAHOS_RAILS_WORKLOADS_SHA)}"
[[ "$WORKLOADS_SHA" =~ ^[0-9a-f]{40}$ ]] || fail "AYAHOS_RAILS_WORKLOADS_SHA must be a full 40-hex commit SHA"

scratch="$(mktemp -d)"
trap 'rm -rf "$scratch"' EXIT
source_dir="$scratch/ayahos-workloads"

if [[ -n "${AYAHOS_WORKLOADS_SOURCE_DIR:-}" ]]; then
  [[ -d "$AYAHOS_WORKLOADS_SOURCE_DIR/apps/ayahos-rails" ]] ||
    fail "AYAHOS_WORKLOADS_SOURCE_DIR has no apps/ayahos-rails"
  actual="$(git -C "$AYAHOS_WORKLOADS_SOURCE_DIR" rev-parse --verify HEAD)" ||
    fail "local source must be a Git checkout"
  [[ "$actual" == "$WORKLOADS_SHA" ]] || fail "checked out $actual, expected $WORKLOADS_SHA"
  changes="$(git -C "$AYAHOS_WORKLOADS_SOURCE_DIR" status --porcelain --untracked-files=all)" ||
    fail "cannot verify local checkout"
  [[ -z "$changes" ]] || fail "local checkout is dirty"
  # Export the object, never ignored local files or a mutable working copy.
  mkdir "$source_dir"
  git -C "$AYAHOS_WORKLOADS_SOURCE_DIR" archive "$WORKLOADS_SHA" |
    tar -x -C "$source_dir"
else
  token="${HQ_GIT_READ_TOKEN:-$(octopus_var HQ_GIT_READ_TOKEN)}"
  # Execution container (ruby slim) may lack git/ssh; install before clone.
  if ! command -v git >/dev/null 2>&1 || { [[ "$token" == *"PRIVATE KEY"* ]] && ! command -v ssh >/dev/null 2>&1; }; then
    if command -v apt-get >/dev/null 2>&1; then
      apt-get update -qq
      DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
        git openssh-client >/dev/null
    fi
  fi
  command -v git >/dev/null 2>&1 || fail "git unavailable in execution container"
  if [[ "$token" == *"PRIVATE KEY"* ]]; then
    # Read-only deploy key: key file in scratch (trap-deleted), GitHub host
    # key pinned (api.github.com/meta ssh-ed25519), never argv or logs.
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
    # Token travels via environment + credential helper, never argv or logs.
    HQ_GIT_READ_TOKEN="$token" git -c credential.helper='!f() { echo username=x-access-token; echo "password=$HQ_GIT_READ_TOKEN"; }; f' \
      clone --quiet --no-checkout https://github.com/ayahos-hq/ayahos-workloads.git "$source_dir" ||
      fail "clone of ayahos-hq/ayahos-workloads failed (check HQ_GIT_READ_TOKEN scope)"
  else
    git clone --quiet --no-checkout https://github.com/ayahos-hq/ayahos-workloads.git "$source_dir" ||
      fail "clone failed and HQ_GIT_READ_TOKEN is unset: set it as a sensitive Octopus variable (read-only, ayahos-workloads)"
  fi
  unset token
  git -C "$source_dir" checkout --detach --quiet "$WORKLOADS_SHA" ||
    fail "workloads SHA $WORKLOADS_SHA not found"
  actual="$(git -C "$source_dir" rev-parse HEAD)"
  [[ "$actual" == "$WORKLOADS_SHA" ]] || fail "checked out $actual, expected $WORKLOADS_SHA"
fi

app_dir="$source_dir/apps/ayahos-rails"
[[ -f "$app_dir/Gemfile" && -x "$app_dir/bin/ci" ]] || fail "apps/ayahos-rails missing Gemfile or bin/ci at $WORKLOADS_SHA"
# The control ingestion parity test skips when its sibling worker is missing.
[[ -f "$source_dir/apps/ruby_worker/lib/goblin_workflow/ingestion_api.rb" ]] ||
  fail "ruby_worker is required for Rails ingestion parity"

expected_ruby="$(tr -d '[:space:]' < "$app_dir/.ruby-version")"
actual_ruby="$(ruby -e 'print RUBY_VERSION')"
printf 'ayahos-rails lane: workloads %s, ruby %s (pin %s)\n' "$WORKLOADS_SHA" "$actual_ruby" "$expected_ruby"
if [[ "$actual_ruby" != "$expected_ruby" && "${AYAHOS_RAILS_ALLOW_RUBY_MISMATCH:-}" != "1" ]]; then
  fail "Ruby $actual_ruby does not match pin $expected_ruby; this lane must run the pinned runtime"
fi

# Native gems (puma, bootsnap) need a compiler; slim images lack one.
if ! command -v make >/dev/null 2>&1 && command -v apt-get >/dev/null 2>&1; then
  apt-get update -qq
  DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
    build-essential git pkg-config libyaml-dev >/dev/null
fi

cd "$app_dir"
bundle config set --local path vendor/bundle
bundle install --jobs 1
bin/ci

if [[ "$actual_ruby" != "$expected_ruby" ]]; then
  fail "local diagnostics completed on Ruby $actual_ruby; pinned Ruby $expected_ruby still required"
fi

printf 'ayahos-rails lane PASSED for workloads %s on Ruby %s (bin/ci green; image build/deploy not covered)\n' \
  "$WORKLOADS_SHA" "$actual_ruby"
