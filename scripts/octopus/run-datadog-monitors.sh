#!/usr/bin/env bash
# Operator-only wrapper for the Datadog alert monitor publisher.
# DD_API_KEY, DD_APP_KEY and DD_MONITOR_NOTIFY come from the Octopus
# project's sensitive variables; their values are never printed here.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"

mode="${DD_MONITORS_MODE:-plan}"
case "$mode" in
    validate|plan|apply) ;;
    *) echo "Octopus runbook error: DD_MONITORS_MODE must be validate, plan or apply (got: $mode)" >&2; exit 2 ;;
esac

if [ "$mode" != "validate" ]; then
    : "${DD_API_KEY:?DD_API_KEY is not set - add it as a sensitive variable on the Octopus project}"
    : "${DD_APP_KEY:?DD_APP_KEY is not set - add it as a sensitive variable on the Octopus project}"
    : "${DD_MONITOR_NOTIFY:?DD_MONITOR_NOTIFY is not set - add it as a sensitive variable on the Octopus project}"
    export DD_API_KEY DD_APP_KEY DD_MONITOR_NOTIFY
fi
export DD_SITE="${DD_SITE:-datadoghq.com}"

exec python3 deploy/datadog/monitors.py "$mode"
