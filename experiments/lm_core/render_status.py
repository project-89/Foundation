#!/usr/bin/env python3
"""Render or verify the human Living Mind mechanism board."""

from __future__ import annotations

import argparse
from pathlib import Path

from rig import (
    EVIDENCE_LEDGER_PATH,
    NOOP_IMPLEMENTATION_STATUS,
    load_architecture,
    load_json,
    validate_evidence_ledger,
    validate_mechanism_registry,
)


HERE = Path(__file__).resolve().parent
REGISTRY_PATH = HERE / "mechanisms.json"
STATUS_PATH = HERE / "STATUS.md"


def build_slice_line(records) -> str:
    """Describe the current build slice FROM THE RECORDS, never from hardcoded prose.

    The previous hardcoded sentence ("no-op organ adapters only") silently became false the
    moment the first adapter landed, and the renderer went on asserting it until a reviewer
    caught it. A generated board must not contain a claim that no record can contradict.
    """
    total = len(records)
    noop = sum(1 for r in records if r.get("implementation_status") == NOOP_IMPLEMENTATION_STATUS)
    if total - noop == 0:
        return "Current build slice: deterministic harness and no-op organ adapters only."
    named = ", ".join(
        f"{r['organ_id']} ({r['implementation_status']}, {r['development_status']})"
        for r in sorted(records, key=lambda x: x["organ_id"])
        if r.get("implementation_status") != NOOP_IMPLEMENTATION_STATUS
    )
    return (
        f"Current build slice: deterministic harness; {noop} of {total} organ adapters still "
        f"no-op; wired: {named}."
    )


def render() -> str:
    architecture, identity = load_architecture()
    registry = load_json(REGISTRY_PATH)
    evidence_ledger = load_json(EVIDENCE_LEDGER_PATH)
    validate_mechanism_registry(architecture, identity, registry)
    validate_evidence_ledger(evidence_ledger)
    records = registry["mechanisms"]
    lines = [
        "# Living Mind core rig status",
        "",
        "> IMPLEMENTATION-ONLY compatibility view generated from `mechanisms.json`; do not edit.",
        "> Canonical scientific status is `../../generated/living_mind_status.md`.",
        "> The rig-local review field cannot self-grant review and does not override the central ledger.",
        "> Every row is development-only and counts toward no gate.",
        "",
        f"Architecture: `{identity['id']}` `{identity['version']}`; "
        f"SHA-256 `{identity['sha256']}`; {len(records)} organs.",
        f"Local immutable execution-ledger records: **{len(evidence_ledger.get('records', []))}** "
        "(not the program evidence authority).",
        "",
        "| Organ | Flag | Rungs | Implementation | Development | Independent | Integration |",
        "|---|---|---|---|---|---|---|",
    ]
    for record in records:
        lines.append(
            "| {organ_id} | `{feature_flag}` | {rungs} | {implementation} | "
            "{development_status} | {independent_validation} | {integration_status} |".format(
                organ_id=record["organ_id"],
                feature_flag=record["feature_flag"],
                rungs=", ".join(record["rung_ids"]),
                implementation=record["implementation_status"],
                development_status=record["development_status"],
                independent_validation=record["independent_validation"],
                integration_status=record["integration_status"],
            )
        )
    lines.extend(
        [
            "",
            build_slice_line(records),
            "Program evidence, reviews, negatives, and retractions are recorded only in "
            "`program/living_mind/evidence.json`; this compatibility view never promotes them.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    value = render()
    if args.check:
        current = STATUS_PATH.read_text(encoding="utf-8") if STATUS_PATH.exists() else ""
        if current != value:
            raise SystemExit("STATUS.md is stale; run render_status.py --write")
        print("LM CORE STATUS CURRENT")
        return 0
    if args.write:
        STATUS_PATH.write_text(value, encoding="utf-8")
        print(f"wrote {STATUS_PATH}")
        return 0
    print(value, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
