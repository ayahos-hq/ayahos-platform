#!/usr/bin/env bash
# Operator-only wrapper for the Datadog alert monitor publisher.
# DD_API_KEY, DD_APP_KEY and DD_MONITOR_NOTIFY come from the Octopus
# project's sensitive variables; their values are never printed here.
# Octopus does not export project variables to Bash as environment variables:
# they are read through get_octopusvariable, as scripts/ci/octopus_verify.sh does.
set -euo pipefail
octopus_var() {
    if command -v get_octopusvariable >/dev/null 2>&1; then
        get_octopusvariable "$1" 2>/dev/null || true
    fi
}
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"

mode="${DD_MONITORS_MODE:-$(octopus_var DD_MONITORS_MODE)}"
mode="${mode:-plan}"
case "$mode" in
    validate|plan|apply) ;;
    *) echo "Octopus runbook error: DD_MONITORS_MODE must be validate, plan or apply (got: $mode)" >&2; exit 2 ;;
esac

if [ "$mode" != "validate" ]; then
    DD_API_KEY="${DD_API_KEY:-$(octopus_var DD_API_KEY)}"
    DD_APP_KEY="${DD_APP_KEY:-$(octopus_var DD_APP_KEY)}"
    DD_MONITOR_NOTIFY="${DD_MONITOR_NOTIFY:-$(octopus_var DD_MONITOR_NOTIFY)}"
    : "${DD_API_KEY:?DD_API_KEY is not set - add it as a sensitive variable on the Octopus project}"
    : "${DD_APP_KEY:?DD_APP_KEY is not set - add it as a sensitive variable on the Octopus project}"
    : "${DD_MONITOR_NOTIFY:?DD_MONITOR_NOTIFY is not set - add it as a sensitive variable on the Octopus project}"
    export DD_API_KEY DD_APP_KEY DD_MONITOR_NOTIFY
fi
DD_SITE="${DD_SITE:-$(octopus_var DD_SITE)}"
export DD_SITE="${DD_SITE:-datadoghq.com}"

exec python3 deploy/datadog/monitors.py "$mode"
