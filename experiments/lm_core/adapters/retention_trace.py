"""Private causal state trace for the RETENTION v1.4--v1.6 experiment.

The existing :mod:`lm_core.rig` state store deliberately freezes the BODY-only
chassis used by the sealed substrate experiment.  RETENTION needs more keys,
three owners, and narrowly enumerated cross-organ grants.  Widening that old
store would change the validator beneath already-sealed evidence, so this
module reproduces its event envelope in a versioned, experiment-local store.

This is instrumentation, not a scientific mechanism.  Numeric replay and the
independent semantic walker live in separate modules and do not import it.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import re
from dataclasses import dataclass
from typing import Any, Iterable, Mapping

import numpy as np


TRACE_ID = "lm-core-retention-private-trace-v1.6"
SCHEMA_VERSION = 1
HEX64 = re.compile(r"[0-9a-f]{64}")


class TraceError(RuntimeError):
    """A trace operation violates the frozen causal contract."""


def jsonable(value: Any) -> Any:
    """Convert to strict JSON without silently widening non-finite values."""

    if isinstance(value, np.ndarray):
        return [jsonable(item) for item in value.tolist()]
    if isinstance(value, np.generic):
        return jsonable(value.item())
    if isinstance(value, dict):
        if any(type(key) is not str for key in value):
            raise TraceError("trace mappings require string keys")
        return {key: jsonable(item) for key, item in sorted(value.items())}
    if isinstance(value, (list, tuple)):
        return [jsonable(item) for item in value]
    if value is None or type(value) in {bool, int, str}:
        return value
    if isinstance(value, (float, np.floating)):
        result = float(value)
        if not math.isfinite(result):
            raise TraceError("non-finite floating-point values are forbidden")
        return result
    raise TraceError(f"value is not trace-serializable: {type(value).__name__}")


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(
        jsonable(value),
        allow_nan=False,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


@dataclass(frozen=True)
class ReadGrant:
    owner: str
    key: str
    requester: str
    clock: str


@dataclass(frozen=True)
class ReadReceipt:
    run_id: str
    requester: str
    owner: str
    key: str
    version: int
    value_sha256: str
    source_write_event_id: str
    read_event_id: str


@dataclass(frozen=True)
class Observation:
    value: Any
    receipt: ReadReceipt


@dataclass(frozen=True)
class _Cell:
    value: Any
    value_sha256: str
    version: int
    write_event_id: str


class TraceStore:
    """Append-only state with exact read-from and data-parent provenance."""

    def __init__(
        self,
        *,
        run_id: str,
        process_nonce: str,
        organ_clocks: Mapping[str, Iterable[str]],
        read_grants: Iterable[ReadGrant],
    ) -> None:
        if type(run_id) is not str or not run_id:
            raise TraceError("run_id must be a non-empty string")
        if type(process_nonce) is not str or HEX64.fullmatch(process_nonce) is None:
            raise TraceError("process_nonce must be a 64-character lowercase digest")
        self.run_id = run_id
        self.process_nonce = process_nonce
        self.organ_clocks = {
            organ: frozenset(clocks) for organ, clocks in organ_clocks.items()
        }
        if not self.organ_clocks or any(
            type(organ) is not str
            or not organ
            or not clocks
            or any(type(clock) is not str or not clock for clock in clocks)
            for organ, clocks in self.organ_clocks.items()
        ):
            raise TraceError("organ clock schedule is malformed")
        self.read_grants = frozenset(read_grants)
        for grant in self.read_grants:
            if (
                grant.owner not in self.organ_clocks
                or grant.requester not in self.organ_clocks
                or grant.clock not in self.organ_clocks[grant.requester]
            ):
                raise TraceError("read grant references an unknown owner/requester/clock")
        self._cells: dict[str, dict[str, _Cell]] = {
            organ: {} for organ in self.organ_clocks
        }
        self._events: list[dict[str, Any]] = []
        self._consumed_reads: set[str] = set()

    @property
    def events(self) -> list[dict[str, Any]]:
        return copy.deepcopy(self._events)

    @property
    def consumed_read_event_ids(self) -> frozenset[str]:
        return frozenset(self._consumed_reads)

    def snapshot(self) -> dict[str, dict[str, dict[str, Any]]]:
        return {
            organ: {
                key: {
                    "value": copy.deepcopy(cell.value),
                    "value_sha256": cell.value_sha256,
                    "version": cell.version,
                    "write_event_id": cell.write_event_id,
                }
                for key, cell in sorted(cells.items())
            }
            for organ, cells in sorted(self._cells.items())
        }

    def _schedule(self, organ: str, clock: str) -> None:
        if organ not in self.organ_clocks or clock not in self.organ_clocks[organ]:
            raise TraceError(f"{organ} is not scheduled on {clock}")

    def _event(self, core: dict[str, Any]) -> dict[str, Any]:
        clean = jsonable(core)
        return {**clean, "event_id": sha256_bytes(canonical_bytes(clean))}

    def write(
        self,
        *,
        actor: str,
        owner: str,
        key: str,
        value: Any,
        clock: str,
        stream_id: str,
        data_receipts: Mapping[str, ReadReceipt] | None = None,
    ) -> str:
        if actor != owner:
            raise TraceError(f"{actor} cannot write {owner}.{key}")
        if type(key) is not str or not key:
            raise TraceError("state key must be a non-empty string")
        if type(stream_id) is not str or HEX64.fullmatch(stream_id) is None:
            raise TraceError("write stream_id must be a lowercase SHA-256 digest")
        self._schedule(owner, clock)
        clean_value = jsonable(value)
        value_sha = sha256_bytes(canonical_bytes(clean_value))
        prior = self._cells[owner].get(key)
        receipts = data_receipts or {}
        data_parents: list[dict[str, str]] = []
        event_by_id = {event["event_id"]: event for event in self._events}
        pending_consumption: set[str] = set()
        for role, receipt in sorted(receipts.items()):
            if type(role) is not str or not role:
                raise TraceError("data-parent roles must be non-empty strings")
            if not isinstance(receipt, ReadReceipt):
                raise TraceError("data parent is not a read receipt")
            if receipt.run_id != self.run_id or receipt.requester != actor:
                raise TraceError("foreign or wrong-requester read receipt")
            if (
                receipt.read_event_id in self._consumed_reads
                or receipt.read_event_id in pending_consumption
            ):
                raise TraceError("a read receipt may be consumed by exactly one write")
            event = event_by_id.get(receipt.read_event_id)
            if event is None or event.get("kind") != "state_read":
                raise TraceError("read receipt does not resolve to an earlier read event")
            if (
                event["payload"]["source_write_event_id"]
                != receipt.source_write_event_id
                or event["payload"]["value_sha256"] != receipt.value_sha256
            ):
                raise TraceError("read receipt does not match its traced source")
            pending_consumption.add(receipt.read_event_id)
            data_parents.append(
                {"role": role, "read_event_id": receipt.read_event_id}
            )
        index = len(self._events)
        core = {
            "process_nonce": self.process_nonce,
            "schema_version": SCHEMA_VERSION,
            "run_id": self.run_id,
            "index": index,
            "kind": "state_write",
            "clock": clock,
            "organ": owner,
            "state_key": key,
            "sequence_parent": self._events[-1]["event_id"] if self._events else None,
            "state_parent": None if prior is None else prior.write_event_id,
            "data_parents": data_parents,
            "payload": {
                "value": clean_value,
                "value_sha256": value_sha,
                "version": 1 if prior is None else prior.version + 1,
                "stream_id": stream_id,
            },
        }
        event = self._event(core)
        self._events.append(event)
        self._cells[owner][key] = _Cell(
            value=copy.deepcopy(clean_value),
            value_sha256=value_sha,
            version=core["payload"]["version"],
            write_event_id=event["event_id"],
        )
        self._consumed_reads.update(pending_consumption)
        return event["event_id"]

    def read(
        self, *, requester: str, owner: str, key: str, clock: str
    ) -> Observation:
        self._schedule(requester, clock)
        if owner not in self._cells:
            raise TraceError("state read references an unknown owner")
        if requester != owner and ReadGrant(owner, key, requester, clock) not in self.read_grants:
            raise TraceError(f"undeclared cross-organ read: {requester} <- {owner}.{key}")
        cell = self._cells[owner].get(key)
        if cell is None:
            raise TraceError(f"missing state: {owner}.{key}")
        index = len(self._events)
        core = {
            "process_nonce": self.process_nonce,
            "schema_version": SCHEMA_VERSION,
            "run_id": self.run_id,
            "index": index,
            "kind": "state_read",
            "clock": clock,
            "organ": requester,
            "state_key": f"{owner}.{key}",
            "sequence_parent": self._events[-1]["event_id"] if self._events else None,
            "state_parent": None,
            "data_parents": [
                {"role": "source", "write_event_id": cell.write_event_id}
            ],
            "payload": {
                "owner": owner,
                "key": key,
                "value": copy.deepcopy(cell.value),
                "value_sha256": cell.value_sha256,
                "version": cell.version,
                "source_write_event_id": cell.write_event_id,
            },
        }
        event = self._event(core)
        self._events.append(event)
        receipt = ReadReceipt(
            run_id=self.run_id,
            requester=requester,
            owner=owner,
            key=key,
            version=cell.version,
            value_sha256=cell.value_sha256,
            source_write_event_id=cell.write_event_id,
            read_event_id=event["event_id"],
        )
        return Observation(value=copy.deepcopy(cell.value), receipt=receipt)

    def assert_all_reads_consumed(self) -> None:
        read_ids = {
            event["event_id"] for event in self._events if event["kind"] == "state_read"
        }
        if read_ids != self._consumed_reads:
            missing = sorted(read_ids - self._consumed_reads)
            extra = sorted(self._consumed_reads - read_ids)
            raise TraceError(
                f"read receipt consumption mismatch: missing={missing}, extra={extra}"
            )


def validate_structure(
    events: Any,
    *,
    run_id: str,
    process_nonce: str,
    organ_clocks: Mapping[str, Iterable[str]],
    read_grants: Iterable[ReadGrant],
    require_all_reads_consumed: bool = True,
) -> None:
    """Rewalk structural/hash/read-from integrity without trusting TraceStore."""

    if not isinstance(events, list):
        raise TraceError("events must be a list")
    clocks = {organ: frozenset(values) for organ, values in organ_clocks.items()}
    grants = frozenset(read_grants)
    seen: dict[str, dict[str, Any]] = {}
    cells: dict[str, dict[str, dict[str, Any]]] = {organ: {} for organ in clocks}
    consumed: set[str] = set()
    previous: str | None = None
    for index, event in enumerate(events):
        if not isinstance(event, dict):
            raise TraceError("event must be an object")
        if event.get("process_nonce") != process_nonce:
            raise TraceError("event process nonce mismatch")
        if (
            event.get("schema_version") != SCHEMA_VERSION
            or event.get("run_id") != run_id
            or event.get("index") != index
            or event.get("sequence_parent") != previous
        ):
            raise TraceError("event sequence identity mismatch")
        organ = event.get("organ")
        clock = event.get("clock")
        if organ not in clocks or clock not in clocks[organ]:
            raise TraceError("event organ/clock schedule mismatch")
        core = {key: value for key, value in event.items() if key != "event_id"}
        if event.get("event_id") != sha256_bytes(canonical_bytes(core)):
            raise TraceError("event ID mismatch")
        parents = event.get("data_parents")
        if not isinstance(parents, list):
            raise TraceError("event data_parents must be a list")
        kind = event.get("kind")
        payload = event.get("payload")
        if not isinstance(payload, dict):
            raise TraceError("event payload must be an object")
        if kind == "state_write":
            if set(payload) != {"value", "value_sha256", "version", "stream_id"}:
                raise TraceError("write payload has unexpected fields")
            key = event.get("state_key")
            if type(key) is not str or not key:
                raise TraceError("write state key is invalid")
            if HEX64.fullmatch(str(payload.get("stream_id"))) is None:
                raise TraceError("write stream ID is invalid")
            clean_value = jsonable(payload.get("value"))
            if payload.get("value") != clean_value or payload.get("value_sha256") != sha256_bytes(
                canonical_bytes(clean_value)
            ):
                raise TraceError("write value or digest is not canonical")
            prior = cells[organ].get(key)
            expected_version = 1 if prior is None else prior["version"] + 1
            expected_parent = None if prior is None else prior["write_event_id"]
            if (
                payload.get("version") != expected_version
                or event.get("state_parent") != expected_parent
            ):
                raise TraceError("write state lineage mismatch")
            roles: set[str] = set()
            for parent in parents:
                if not isinstance(parent, dict) or set(parent) != {"role", "read_event_id"}:
                    raise TraceError("write data parent has an invalid schema")
                role = parent["role"]
                read_id = parent["read_event_id"]
                if type(role) is not str or not role or role in roles:
                    raise TraceError("write parent roles must be unique")
                if read_id in consumed:
                    raise TraceError("read receipt was consumed more than once")
                source = seen.get(read_id)
                if source is None or source.get("kind") != "state_read" or source.get("organ") != organ:
                    raise TraceError("write parent is not this organ's earlier read")
                roles.add(role)
                consumed.add(read_id)
            cells[organ][key] = {
                "value": copy.deepcopy(clean_value),
                "value_sha256": payload["value_sha256"],
                "version": payload["version"],
                "write_event_id": event["event_id"],
            }
        elif kind == "state_read":
            if set(payload) != {
                "owner",
                "key",
                "value",
                "value_sha256",
                "version",
                "source_write_event_id",
            }:
                raise TraceError("read payload has unexpected fields")
            owner = payload.get("owner")
            key = payload.get("key")
            cell = cells.get(owner, {}).get(key)
            if cell is None:
                raise TraceError("read has no preceding source state")
            if organ != owner and ReadGrant(owner, key, organ, clock) not in grants:
                raise TraceError("read lacks an exact grant")
            if (
                event.get("state_key") != f"{owner}.{key}"
                or event.get("state_parent") is not None
                or parents
                != [{"role": "source", "write_event_id": cell["write_event_id"]}]
                or payload.get("source_write_event_id") != cell["write_event_id"]
                or payload.get("version") != cell["version"]
                or payload.get("value_sha256") != cell["value_sha256"]
                or payload.get("value") != cell["value"]
            ):
                raise TraceError("read-from provenance mismatch")
        else:
            raise TraceError("unknown event kind")
        seen[event["event_id"]] = event
        previous = event["event_id"]
    if require_all_reads_consumed:
        reads = {eid for eid, event in seen.items() if event["kind"] == "state_read"}
        if reads != consumed:
            raise TraceError("not every read receipt was consumed exactly once")
