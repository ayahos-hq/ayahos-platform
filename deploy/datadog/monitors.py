#!/usr/bin/env python3
"""Publish the AyahOS Datadog monitors defined in monitors.json.

validate  offline, no credentials
plan      read-only: reports what apply would create or update
apply     creates or updates only monitors that carry our marker tag

plan and apply need DD_API_KEY, DD_APP_KEY and DD_MONITOR_NOTIFY (for example
"@you@example.com"). A monitor with no recipient alerts nobody, and recipients
are personal data, so the handle comes from the environment and never from git.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

DEFINITIONS = Path(__file__).with_name("monitors.json")
MARKER = "ayahos-managed:monitors-v1"
SCOPE = ("env:production", "service:dual-lineage-api")
FIELDS = ("name", "type", "query", "message", "tags", "options")
# Keys are only ever sent to a known Datadog host.
SITES = frozenset(
    {"datadoghq.com", "us3.datadoghq.com", "us5.datadoghq.com", "datadoghq.eu", "ap1.datadoghq.com"}
)
RECIPIENT = re.compile(r"@[A-Za-z0-9_.+@-]{2,200}")


class MonitorError(Exception):
    pass


def load(path: Path = DEFINITIONS) -> list[dict]:
    monitors = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(monitors, list) or not monitors:
        raise MonitorError("definitions must be a non-empty list")
    names: set[str] = set()
    for monitor in monitors:
        if any(field not in monitor for field in FIELDS):
            raise MonitorError("a definition is missing a required field")
        name = monitor["name"]
        if name in names:
            raise MonitorError(f"duplicate monitor name: {name}")
        names.add(name)
        if MARKER not in monitor["tags"]:
            raise MonitorError(f"{name}: missing marker tag {MARKER}")
        if any(part not in monitor["query"] for part in SCOPE):
            raise MonitorError(f"{name}: query must be scoped to production")
        if "@" in monitor["message"]:
            raise MonitorError(f"{name}: set recipients with DD_MONITOR_NOTIFY, not in git")
        # Incident counts are sparse: with no data Datadog skips the evaluation and keeps
        # the last state, so an alert never clears. "default" evaluates missing as 0.
        options = monitor["options"]
        if options.get("on_missing_data") != "default" or "notify_no_data" in options:
            raise MonitorError(f'{name}: count monitors need on_missing_data "default"')
        critical = options["thresholds"]["critical"]
        if not monitor["query"].endswith(f"> {critical}"):
            raise MonitorError(f"{name}: query threshold and options.thresholds differ")
    return monitors


def _error_reason(exc: HTTPError) -> str:
    """Datadog's own error strings (e.g. "Forbidden"), never the raw body: it can echo the request."""
    try:
        errors = json.loads(exc.read(2048).decode("utf-8", "replace")).get("errors")
    except (OSError, ValueError, AttributeError):
        return ""
    if not isinstance(errors, list):
        return ""
    texts = [str(e)[:120] for e in errors[:3] if isinstance(e, str)]
    return f" ({'; '.join(texts)})" if texts else ""


def check_credentials(api) -> None:
    """Tell a bad API key apart from a bad or under-scoped application key."""
    try:
        valid = api.request("GET", "/api/v1/validate").get("valid")
    except MonitorError as exc:
        raise MonitorError(f"DD_API_KEY was rejected for this DD_SITE: {exc}") from None
    if valid is not True:
        raise MonitorError("DD_API_KEY was rejected for this DD_SITE")


class Datadog:
    def __init__(self, api_key: str, app_key: str, site: str) -> None:
        if site not in SITES:
            raise MonitorError("DD_SITE is not a known Datadog site")
        self.base = f"https://api.{site}"
        self.headers = {
            "DD-API-KEY": api_key,
            "DD-APPLICATION-KEY": app_key,
            "Content-Type": "application/json",
        }

    def request(self, method: str, path: str, body: dict | None = None):
        data = None if body is None else json.dumps(body).encode("utf-8")
        request = Request(self.base + path, data=data, headers=self.headers, method=method)
        label = f"Datadog {method} {path.split('?')[0]}"
        try:
            with urlopen(request, timeout=20) as response:
                return json.load(response)
        except HTTPError as exc:
            reason = _error_reason(exc)
            raise MonitorError(f"{label} returned HTTP {exc.code}{reason}") from None
        except (URLError, TimeoutError, ValueError) as exc:
            raise MonitorError(f"{label} failed: {type(exc).__name__}") from None


def _matches(current: dict, wanted: dict) -> bool:
    options = current.get("options") or {}
    return (
        all(current.get(field) == wanted[field] for field in ("type", "query", "message"))
        and sorted(current.get("tags") or []) == sorted(wanted["tags"])
        # Datadog adds default options, so compare only the ones we set.
        and all(options.get(key) == value for key, value in wanted["options"].items())
    )


def plan(api, monitors: list[dict], recipient: str) -> list[tuple[str, int | None, dict]]:
    if not RECIPIENT.fullmatch(recipient):
        raise MonitorError('DD_MONITOR_NOTIFY must be one handle such as "@you@example.com"')
    query = urlencode({"monitor_tags": MARKER, "page": 0, "page_size": 1000})
    existing = api.request("GET", f"/api/v1/monitor?{query}")
    changes = []
    for monitor in monitors:
        wanted = {**monitor, "message": f"{monitor['message']} {recipient}"}
        found = [
            item
            for item in existing
            if item.get("name") == wanted["name"] and MARKER in (item.get("tags") or [])
        ]
        if len(found) > 1:
            raise MonitorError(f"{wanted['name']}: more than one managed monitor has this name")
        if not found:
            changes.append(("create", None, wanted))
        else:
            action = "unchanged" if _matches(found[0], wanted) else "update"
            changes.append((action, found[0]["id"], wanted))
    return changes


def apply(api, changes: list[tuple[str, int | None, dict]]) -> None:
    # Have Datadog check every definition before the first write.
    for _, _, monitor in changes:
        api.request("POST", "/api/v1/monitor/validate", monitor)
    for action, monitor_id, monitor in changes:
        if action == "create":
            api.request("POST", "/api/v1/monitor", monitor)
        elif action == "update":
            api.request("PUT", f"/api/v1/monitor/{monitor_id}", monitor)


def main(argv: list[str], env=os.environ) -> int:
    mode = argv[0] if argv else ""
    if mode not in {"validate", "plan", "apply"}:
        print("usage: monitors.py {validate|plan|apply}", file=sys.stderr)
        return 2
    try:
        monitors = load()
        if mode == "validate":
            print(f"OK: {len(monitors)} monitor definitions are valid")
            return 0
        api_key, app_key = env.get("DD_API_KEY", ""), env.get("DD_APP_KEY", "")
        if not api_key or not app_key:
            raise MonitorError("DD_API_KEY and DD_APP_KEY are required")
        api = Datadog(api_key, app_key, env.get("DD_SITE") or "datadoghq.com")
        check_credentials(api)
        try:
            changes = plan(api, monitors, env.get("DD_MONITOR_NOTIFY", ""))
        except MonitorError as exc:
            if "HTTP 403" not in str(exc):
                raise
            raise MonitorError(
                f"{exc}: DD_API_KEY is valid, so DD_APP_KEY is revoked, from another org, "
                "or lacks monitors_read/monitors_write"
            ) from None
        if mode == "apply":
            apply(api, changes)
        for action, _, monitor in changes:
            print(f"{action}: {monitor['name']}")
        return 0
    except (MonitorError, OSError, ValueError, KeyError) as exc:
        print(f"monitors: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
