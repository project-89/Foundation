#!/usr/bin/env python3
"""Independent walker for the frozen causal trace grammar (prereg v2 T5 / A4).

This file deliberately imports NOTHING from the rig, the seam, or the replay.
Its only shared dependency is the event-log file format, which it re-implements
from scratch: the canonical JSON serialisation rule and the SHA-256 event
identifier.  If the seam's own traversal is wrong, this walker must still be
able to say so, which it cannot do if it borrows the seam's code.

It verifies the grammar frozen by A4 as clarified on 2026-08-06:

    event 0            : state_write  substrate/coupling   (no data parents)
    event 1            : state_write  substrate/step  #0   (no data parents)
    then for k = 1..N  : state_read   BODY.substrate/step
                         state_read   BODY.substrate/coupling
                         state_write  substrate/step  #k, with data parents
                         exactly {"role": "previous_state", "read_event_id": r1}
                         and      {"role": "coupling",      "read_event_id": r2}

and it FOLLOWS THE RECEIPTS: r1 must resolve to a read whose source write is the
step k-1 write and whose observed value is that write's value; r2 must resolve
to a read of the immutable coupling-initialization write, event 0.

A transcribed run -- one that computes the trajectory in memory and writes it
afterwards -- has no reads at all, so it fails here at the first step.  That
negative fixture is what proves this walker has teeth.

Usage:  causal_trace_walker.py PATH [PATH ...]
Exit 0 only if every record passes.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any


WALKER_ID = "lm-core-causal-trace-walker-v2"
COUPLING_KEY = "substrate/coupling"
STEP_KEY = "substrate/step"
ORGAN = "BODY"
CLOCK = "C0"
HEX64 = re.compile(r"[0-9a-f]{64}")
BASE_EVENT_KEYS = {
    "schema_version", "run_id", "index", "kind", "clock", "organ", "state_key",
    "sequence_parent", "state_parent", "data_parents", "payload", "event_id",
}


class GrammarViolation(Exception):
    def __init__(self, reason: str, **detail: Any):
        super().__init__(reason)
        self.reason = reason
        self.detail = detail


def canonical(value: Any) -> bytes:
    """The event-log file format's canonical serialisation rule."""

    return json.dumps(
        value,
        allow_nan=False,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")


def event_identifier(event: dict[str, Any]) -> str:
    core = {key: value for key, value in event.items() if key != "event_id"}
    return hashlib.sha256(canonical(core)).hexdigest()


def _require(condition: Any, reason: str, **detail: Any) -> None:
    if not condition:
        raise GrammarViolation(reason, **detail)


def _events_of(payload: dict[str, Any]) -> list[dict[str, Any]]:
    record = payload.get("rig_record", payload)
    _require(isinstance(record, dict), "file does not contain a trace record")
    events = record.get("events")
    _require(isinstance(events, list) and events, "record has no events")
    return events


def walk(payload: dict[str, Any]) -> dict[str, Any]:
    events = _events_of(payload)

    # --- file-format layer: identifiers, ordering, and owner identification ---
    nonces = set()
    previous_id = None
    by_id: dict[str, dict[str, Any]] = {}
    run_ids = set()
    for index, event in enumerate(events):
        _require(isinstance(event, dict), "event is not an object", at=index)
        keys = set(event)
        extra = keys - BASE_EVENT_KEYS
        _require(
            not (BASE_EVENT_KEYS - keys) and extra <= {"process_nonce"},
            "event has an unexpected field set",
            at=index,
            unexpected=sorted(extra),
        )
        _require(event.get("index") == index, "event index is out of order", at=index)
        _require(
            event.get("sequence_parent") == previous_id,
            "event sequence parent does not chain",
            at=index,
        )
        _require(
            event.get("event_id") == event_identifier(event),
            "event identifier does not match its own content",
            at=index,
        )
        nonces.add(event.get("process_nonce"))
        run_ids.add(event.get("run_id"))
        by_id[event["event_id"]] = event
        previous_id = event["event_id"]
    _require(len(run_ids) == 1, "events span more than one run identifier")
    _require(len(nonces) == 1, "events carry more than one process nonce")
    nonce = nonces.pop()
    _require(
        isinstance(nonce, str) and HEX64.fullmatch(nonce) is not None,
        "the run does not identify its owning process with a nonce",
    )

    # --- grammar layer ---
    coupling_event = events[0]
    _require(
        coupling_event.get("kind") == "state_write"
        and coupling_event.get("state_key") == COUPLING_KEY
        and coupling_event.get("organ") == ORGAN
        and coupling_event.get("clock") == CLOCK,
        "event 0 is not the coupling-initialization write",
    )
    _require(
        coupling_event.get("data_parents") == [],
        "the coupling initialization must have no data parents",
    )
    coupling_value = coupling_event["payload"]["value"]
    declared_steps = coupling_value.get("step_count")
    _require(
        isinstance(declared_steps, int) and not isinstance(declared_steps, bool)
        and declared_steps >= 1,
        "the coupling initialization declares no usable step count",
    )
    expected_events = 2 + 3 * declared_steps
    _require(
        len(events) == expected_events,
        "the event count is not the frozen grammar's",
        recorded=len(events),
        expected=expected_events,
    )

    initial = events[1]
    _require(
        initial.get("kind") == "state_write" and initial.get("state_key") == STEP_KEY,
        "event 1 is not the initial-state write",
    )
    _require(
        initial["payload"]["value"].get("step_index") == 0,
        "the initial-state write is not step 0",
    )
    _require(
        initial.get("data_parents") == [],
        "the initial-state write must have no data parents (A4 totals)",
    )

    predecessor_write = initial
    reads_followed = 0
    for step in range(1, declared_steps + 1):
        base = 2 + 3 * (step - 1)
        state_read, coupling_read, write = events[base], events[base + 1], events[base + 2]

        _require(
            state_read.get("kind") == "state_read"
            and state_read.get("state_key") == f"{ORGAN}.{STEP_KEY}"
            and state_read.get("organ") == ORGAN,
            "the step does not begin with a predecessor-state read",
            step=step,
        )
        _require(
            coupling_read.get("kind") == "state_read"
            and coupling_read.get("state_key") == f"{ORGAN}.{COUPLING_KEY}"
            and coupling_read.get("organ") == ORGAN,
            "the step does not read the coupling after its predecessor",
            step=step,
        )
        _require(
            write.get("kind") == "state_write" and write.get("state_key") == STEP_KEY,
            "the step does not end with a successor write",
            step=step,
        )
        _require(
            write["payload"]["value"].get("step_index") == step,
            "the successor write is not the expected step index",
            step=step,
        )

        parents = write.get("data_parents")
        _require(
            isinstance(parents, list) and len(parents) == 2,
            "the successor write does not carry exactly two data parents",
            step=step,
        )
        roles: dict[str, str] = {}
        for parent in parents:
            _require(
                isinstance(parent, dict) and set(parent) == {"role", "read_event_id"},
                "a data parent is not a read-receipt reference",
                step=step,
            )
            _require(parent["role"] not in roles, "duplicate data-parent role", step=step)
            roles[parent["role"]] = parent["read_event_id"]
        _require(
            set(roles) == {"previous_state", "coupling"},
            "the successor write has the wrong data-parent roles",
            step=step,
            roles=sorted(roles),
        )

        # follow the receipts, do not assume positional identity
        followed_state = by_id.get(roles["previous_state"])
        followed_coupling = by_id.get(roles["coupling"])
        _require(
            followed_state is state_read,
            "the previous_state receipt is not this step's predecessor read",
            step=step,
        )
        _require(
            followed_coupling is coupling_read,
            "the coupling receipt is not this step's coupling read",
            step=step,
        )
        _require(
            state_read.get("data_parents")
            == [{"role": "source", "write_event_id": predecessor_write["event_id"]}]
            and state_read["payload"].get("source_write_event_id")
            == predecessor_write["event_id"],
            "the predecessor read does not source step k-1",
            step=step,
        )
        _require(
            state_read["payload"].get("value") == predecessor_write["payload"]["value"],
            "the predecessor read observed a value its source did not write",
            step=step,
        )
        _require(
            state_read["payload"]["value"].get("step_index") == step - 1,
            "the predecessor read did not observe step k-1",
            step=step,
        )
        _require(
            coupling_read.get("data_parents")
            == [{"role": "source", "write_event_id": coupling_event["event_id"]}]
            and coupling_read["payload"].get("source_write_event_id")
            == coupling_event["event_id"],
            "the coupling read does not source the immutable initialization",
            step=step,
        )
        _require(
            coupling_read["payload"].get("value") == coupling_value,
            "the coupling read observed a coupling the initialization did not write",
            step=step,
        )
        reads_followed += 2
        predecessor_write = write

    return {
        "walker_id": WALKER_ID,
        "passed": True,
        "reason": "",
        "detail": {},
        "counts": {
            "events": len(events),
            "declared_steps": declared_steps,
            "predecessor_reads": declared_steps,
            "coupling_reads": declared_steps,
            "successor_writes": declared_steps,
            "receipts_followed": reads_followed,
        },
    }


def inspect(payload: dict[str, Any]) -> dict[str, Any]:
    """Non-raising form of :func:`walk`; returns an explicit verdict."""

    try:
        return walk(payload)
    except GrammarViolation as violation:
        return {
            "walker_id": WALKER_ID,
            "passed": False,
            "reason": violation.reason,
            "detail": violation.detail,
            "counts": {},
        }


def walk_file(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        return {
            "walker_id": WALKER_ID,
            "passed": False,
            "reason": f"unreadable record: {error}",
            "detail": {},
            "counts": {},
        }
    return inspect(payload)


def main() -> int:
    parser = argparse.ArgumentParser(description="Independent causal-trace walker")
    parser.add_argument("paths", nargs="+")
    arguments = parser.parse_args()
    verdicts = {}
    for raw in arguments.paths:
        path = Path(raw)
        verdicts[str(path)] = walk_file(path)
    json.dump(verdicts, sys.stdout, allow_nan=False, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if all(item["passed"] for item in verdicts.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
