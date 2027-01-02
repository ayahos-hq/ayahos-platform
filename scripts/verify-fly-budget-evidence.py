#!/usr/bin/env python3
"""Offline, operator-only Fly organization cost-evidence preflight.

This tool checks the declared budget evidence; it does not authenticate a
billing snapshot, fetch account data, enforce a provider cap or deploy.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import sys

MAX_AGE = timedelta(hours=6)
MAX_CLOCK_SKEW = timedelta(minutes=5)
MAX_CENTS = 100_000_000
ORG = re.compile(r"^[a-z][a-z0-9-]{1,62}$")
FIELDS = frozenset({
    "organization", "source", "observed_at", "month", "currency",
    "attested_by_operator", "inventory_complete", "invoice_clear",
    "accrued_cents", "pending_cents", "future_resources_cents",
    "reserve_cents",
})


class EvidenceError(ValueError):
    """Missing or contradictory cost evidence, not cloud authorization."""


@dataclass(frozen=True)
class Decision:
    projected_cents: int
    ceiling_cents: int
    headroom_cents: int


def _strict_json_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    """Reject duplicate names at every JSON object depth before schema evaluation."""
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            # The key itself may contain private evidence; never echo it.
            raise EvidenceError("duplicate JSON object key")
        result[key] = value
    return result


def cents(value: object, field: str) -> int:
    if type(value) is not int or not 0 <= value <= MAX_CENTS:
        raise EvidenceError(f"invalid cents: {field}")
    return value


def evaluate(snapshot: object, *, organization: str, ceiling_cents: int,
             now: datetime) -> Decision:
    """Validate strict evidence and the conservative organization-wide total."""
    if not isinstance(snapshot, dict) or set(snapshot) != FIELDS:
        raise EvidenceError("missing or unknown cost-evidence fields")
    if not isinstance(organization, str) or not ORG.fullmatch(organization):
        raise EvidenceError("invalid expected organization")
    if snapshot["organization"] != organization:
        raise EvidenceError("organization mismatch")
    if snapshot["source"] != "authenticated_fly_billing_and_inventory":
        raise EvidenceError("operator-attested authenticated billing and inventory required")
    if snapshot["currency"] != "USD":
        raise EvidenceError("currency must be USD cents")
    if snapshot["attested_by_operator"] is not True or snapshot["inventory_complete"] is not True:
        raise EvidenceError("operator attestation and complete inventory required")
    if snapshot["invoice_clear"] is not True:
        raise EvidenceError("invoice not confirmed clear; spending remains on hold")
    if now.tzinfo is None or now.utcoffset() is None:
        raise EvidenceError("UTC-aware verification time required")
    observed_at = snapshot["observed_at"]
    if not isinstance(observed_at, str):
        raise EvidenceError("invalid observation timestamp")
    try:
        observed = datetime.fromisoformat(observed_at.replace("Z", "+00:00"))
        if observed.tzinfo is None or observed.utcoffset() is None:
            raise ValueError("timezone missing")
        observed = observed.astimezone(timezone.utc)
    except ValueError:
        raise EvidenceError("invalid observation timestamp") from None
    current = now.astimezone(timezone.utc)
    if not -MAX_CLOCK_SKEW <= current - observed <= MAX_AGE:
        raise EvidenceError("billing observation is stale or in the future")
    month = current.strftime("%Y-%m")
    if snapshot["month"] != month or observed.strftime("%Y-%m") != month:
        raise EvidenceError("billing month mismatch")
    ceiling = cents(ceiling_cents, "ceiling_cents")
    projected = sum(cents(snapshot[key], key) for key in (
        "accrued_cents", "pending_cents", "future_resources_cents", "reserve_cents",
    ))
    if projected > ceiling:
        raise EvidenceError("projected cost plus reserve exceeds explicit ceiling")
    return Decision(projected, ceiling, ceiling - projected)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, required=True, help="private operator evidence JSON")
    parser.add_argument("--organization", required=True)
    parser.add_argument("--ceiling-cents", type=int, required=True,
                        help="explicit operator-approved ceiling in USD cents")
    args = parser.parse_args()
    try:
        snapshot = json.loads(
            args.snapshot.read_text(encoding="utf-8"),
            object_pairs_hook=_strict_json_object,
        )
        decision = evaluate(snapshot, organization=args.organization,
                            ceiling_cents=args.ceiling_cents,
                            now=datetime.now(timezone.utc))
    except (OSError, json.JSONDecodeError, UnicodeError, EvidenceError) as exc:
        message = str(exc) if isinstance(exc, EvidenceError) else "cannot read cost evidence"
        print(f"FLY COST EVIDENCE HOLD: {message}", file=sys.stderr)
        return 1
    print(json.dumps({
        "state": "operator_evidence_structurally_passed",
        "projected_cents": decision.projected_cents,
        "ceiling_cents": decision.ceiling_cents,
        "headroom_cents": decision.headroom_cents,
        "candidate_bound": False,
        "provider_hard_cap": False,
        "release_authority": False,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
