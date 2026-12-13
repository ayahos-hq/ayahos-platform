"""Offline tests: a fake API stands in for Datadog."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import monitors  # noqa: E402

RECIPIENT = "@oncall@example.com"


class FakeApi:
    def __init__(self, existing=()):
        self.existing = list(existing)
        self.calls = []

    def request(self, method, path, body=None):
        self.calls.append((method, path.split("?")[0]))
        return self.existing if method == "GET" else {}

    def writes(self):
        return [c for c in self.calls if c[0] != "GET" and not c[1].endswith("/validate")]


def published(definitions):
    return [
        {**m, "id": index, "message": f"{m['message']} {RECIPIENT}"}
        for index, m in enumerate(definitions, start=1)
    ]


class MonitorTests(unittest.TestCase):
    def setUp(self):
        self.definitions = monitors.load()

    def load_modified(self, **changes):
        broken = [{**self.definitions[0], **changes}]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "monitors.json"
            path.write_text(json.dumps(broken), encoding="utf-8")
            return monitors.load(path)

    def test_count_monitors_evaluate_missing_data_as_zero(self):
        # A sparse incident count reports nothing when nothing fails. Without this,
        # Datadog skips the evaluation and the monitor stays in Alert forever.
        for monitor in self.definitions:
            self.assertEqual(monitor["options"].get("on_missing_data"), "default", monitor["name"])
            self.assertNotIn("notify_no_data", monitor["options"], monitor["name"])

    def test_count_monitor_without_missing_data_rule_is_rejected(self):
        options = {"thresholds": self.definitions[0]["options"]["thresholds"], "notify_no_data": False}
        with self.assertRaises(monitors.MonitorError):
            self.load_modified(options=options)

    def test_recipient_in_git_is_rejected(self):
        with self.assertRaises(monitors.MonitorError):
            self.load_modified(message="ping @someone@example.com")

    def test_unmarked_definition_is_rejected(self):
        with self.assertRaises(monitors.MonitorError):
            self.load_modified(tags=["env:production"])

    def test_plan_is_read_only(self):
        api = FakeApi()
        changes = monitors.plan(api, self.definitions, RECIPIENT)
        self.assertEqual({c[0] for c in changes}, {"create"})
        self.assertEqual(api.writes(), [])
        self.assertTrue(all(c[2]["message"].endswith(RECIPIENT) for c in changes))

    def test_missing_recipient_stops_before_any_call(self):
        api = FakeApi()
        with self.assertRaises(monitors.MonitorError):
            monitors.plan(api, self.definitions, "")
        self.assertEqual(api.calls, [])

    def test_apply_writes_only_what_changed(self):
        existing = published(self.definitions)
        existing[0]["query"] = "old query"
        api = FakeApi(existing)
        monitors.apply(api, monitors.plan(api, self.definitions, RECIPIENT))
        self.assertEqual(api.writes(), [("PUT", "/api/v1/monitor/1")])

    def test_unmarked_monitor_with_same_name_is_never_updated(self):
        stranger = {**published(self.definitions)[0], "tags": []}
        api = FakeApi([stranger])
        monitors.apply(api, monitors.plan(api, self.definitions[:1], RECIPIENT))
        self.assertEqual(api.writes(), [("POST", "/api/v1/monitor")])

    def test_duplicate_managed_monitors_stop_the_run(self):
        first = published(self.definitions)[0]
        api = FakeApi([first, {**first, "id": 99}])
        with self.assertRaises(monitors.MonitorError):
            monitors.plan(api, self.definitions[:1], RECIPIENT)

    def test_keys_are_not_sent_to_unknown_hosts(self):
        with self.assertRaises(monitors.MonitorError):
            monitors.Datadog("k", "a", "example.com")


if __name__ == "__main__":
    unittest.main()
