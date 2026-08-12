"""Content-bound causal events and an independent structural walker."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
from typing import Iterable, Mapping, Sequence

from .public_contract import ContractError, canonical_json_bytes


TRACE_KIND = "foundation.gsmcc.causal_trace.v1"


@dataclass(frozen=True, slots=True)
class Event:
    sequence: int
    kind: str
    actor: str
    parents: tuple[str, ...]
    data: Mapping[str, object]
    event_id: str

    def substance(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "data": dict(self.data),
            "kind": self.kind,
            "parents": list(self.parents),
            "sequence": self.sequence,
            "trace_kind": TRACE_KIND,
        }

    def to_record(self) -> dict[str, object]:
        return {**self.substance(), "event_id": self.event_id}


def event_digest(substance: Mapping[str, object]) -> str:
    return hashlib.sha256(canonical_json_bytes(substance)).hexdigest()


class TraceBuilder:
    def __init__(self) -> None:
        self._events: list[Event] = []

    def append(
        self, kind: str, actor: str, data: Mapping[str, object], parents: Iterable[str] = ()
    ) -> Event:
        sequence = len(self._events)
        parent_tuple = tuple(parents)
        substance = {
            "actor": actor,
            "data": dict(data),
            "kind": kind,
            "parents": list(parent_tuple),
            "sequence": sequence,
            "trace_kind": TRACE_KIND,
        }
        event = Event(sequence, kind, actor, parent_tuple, dict(data), event_digest(substance))
        self._events.append(event)
        return event

    @property
    def events(self) -> tuple[Event, ...]:
        return tuple(self._events)


REQUIRED_ORDER = {
    "orientation_commit": 0,
    "public_build_history": 1,
    "model_seal": 2,
    "public_probe": 3,
    "carrier_seal": 4,
    "intervention": 5,
    "worker_return": 6,
    "world_transition": 7,
    "private_score": 8,
    "orientation_reveal": 9,
}


def walk(records: Sequence[Mapping[str, object]]) -> dict[str, object]:
    """Validate hashes, DAG, chronology, and load-bearing parent links."""
    seen: dict[str, Mapping[str, object]] = {}
    last_stage = -1
    kinds: list[str] = []
    for expected_sequence, record in enumerate(records):
        if set(record) != {
            "actor", "data", "event_id", "kind", "parents", "sequence", "trace_kind"
        }:
            raise ContractError("trace event fields are noncanonical")
        if record["trace_kind"] != TRACE_KIND or record["sequence"] != expected_sequence:
            raise ContractError("trace sequence or kind drift")
        if not isinstance(record["kind"], str) or not isinstance(record["actor"], str):
            raise ContractError("trace strings are malformed")
        if not isinstance(record["data"], dict) or not isinstance(record["parents"], list):
            raise ContractError("trace data or parents are malformed")
        substance = {key: record[key] for key in record if key != "event_id"}
        if record["event_id"] != event_digest(substance):
            raise ContractError("trace event was not content-bound")
        for parent in record["parents"]:
            if parent not in seen:
                raise ContractError("trace parent is missing or noncausal")
        event_id = record["event_id"]
        if event_id in seen:
            raise ContractError("duplicate trace event")
        kind = record["kind"]
        if kind in REQUIRED_ORDER:
            stage = REQUIRED_ORDER[kind]
            if stage < last_stage:
                raise ContractError("trace chronology moved backward")
            last_stage = stage
        kinds.append(kind)
        seen[event_id] = record

    by_kind = {kind: [r for r in records if r["kind"] == kind] for kind in REQUIRED_ORDER}
    for singleton in ("orientation_commit", "model_seal", "public_probe", "orientation_reveal"):
        if len(by_kind[singleton]) != 1:
            raise ContractError(f"trace requires exactly one {singleton}")
    for kind in ("carrier_seal", "worker_return", "world_transition", "private_score"):
        if len(by_kind[kind]) != 1:
            raise ContractError(f"trace requires exactly one {kind}")
    carrier = by_kind["carrier_seal"][0]
    build_histories = by_kind["public_build_history"]
    model = by_kind["model_seal"][0]
    commit = by_kind["orientation_commit"][0]
    probe = by_kind["public_probe"][0]
    intervention = by_kind["intervention"][0]
    worker = by_kind["worker_return"][0]
    world = by_kind["world_transition"][0]
    score = by_kind["private_score"][0]
    reveal = by_kind["orientation_reveal"][0]
    if len(build_histories) != 16:
        raise ContractError("trace requires all 16 public build histories")
    if set(model["parents"]) != {record["event_id"] for record in build_histories}:
        raise ContractError("model seal is not parented by every public build history")
    if any(record["parents"] != [commit["event_id"]] for record in build_histories):
        raise ContractError("public build history is not parented by orientation commitment")
    if probe["parents"] != [model["event_id"]] or carrier["parents"] != [probe["event_id"]]:
        raise ContractError("score probe or carrier parent chain is malformed")
    if intervention["parents"] != [carrier["event_id"]]:
        raise ContractError("intervention is not parented by sealed carrier")
    if set(worker["parents"]) != {
        model["event_id"], carrier["event_id"], intervention["event_id"]
    }:
        raise ContractError("worker return parent set is malformed")
    if world["parents"] != [worker["event_id"]]:
        raise ContractError("world transition is not parented by worker return")
    if score["parents"] != [world["event_id"], commit["event_id"]]:
        raise ContractError("score is not parented by world transition")
    if reveal["parents"] != [score["event_id"]]:
        raise ContractError("orientation was revealed before outputs were sealed")
    return {
        "event_count": len(records),
        "root_event_ids": [r["event_id"] for r in records if not r["parents"]],
        "terminal_event_id": records[-1]["event_id"] if records else None,
    }


def records(events: Sequence[Event]) -> list[dict[str, object]]:
    return [event.to_record() for event in events]
