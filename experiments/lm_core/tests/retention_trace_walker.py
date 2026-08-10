#!/usr/bin/env python3
"""Independent structural walker for RETENTION prereg v1.4--v1.6.

This program intentionally imports no RETENTION coordinator, seam, replay,
writer, reader, state store, or traversal helper.  It reimplements the raw
canonical-JSON, SHA-256, event, read-from, process-receipt, and frozen grammar
checks using only the Python standard library.

It is a structural and custody auditor.  Numerical regeneration and replay are
separate checks; a passing result here says that the recorded causal graph has
the exact preregistered shape and binds its subprocess receipts, not that the
floating-point equations were recomputed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Callable


WALKER_ID = "lm-core-retention-trace-walker-v1.6"
RECORD_KIND = "lm_core_retention_static_k_v1_6_record"
SEAM_ID = "lm-core-retention-causal-seam-v1.6"
AUTHORITY = "development_only_no_claim_rung_or_integration_credit"
ARM = "retention_static_k_v1_4_common"
NODES = 24
PATTERNS = 6
TRIALS = 120
DELAY_STEPS = 200
ARMS = (
    "correct_functional",
    "correct_direct",
    "no_write_functional",
    "theta_snapshot",
    "wrong_content_functional",
)
FUNCTIONAL_ARMS = {
    "correct_functional",
    "no_write_functional",
    "wrong_content_functional",
}
EXPECTED_EVENTS = 6262
EXPECTED_WRITES = 1770
EXPECTED_READS = 4492
EXPECTED_WRITERS = 2
EXPECTED_READERS = 600
HEX64 = re.compile(r"[0-9a-f]{64}")
ORGAN_CLOCKS = {
    "BODY": ["C0", "C2", "C4"],
    "RETENTION": ["C2", "C4"],
    "WORLD": ["C2", "C4", "C5"],
}
EVENT_KEYS = {
    "process_nonce",
    "schema_version",
    "run_id",
    "index",
    "kind",
    "clock",
    "organ",
    "state_key",
    "sequence_parent",
    "state_parent",
    "data_parents",
    "payload",
    "event_id",
}
RECORD_KEYS = {
    "schema_version",
    "kind",
    "authority",
    "seam_id",
    "run_id",
    "root_seed",
    "process_nonce",
    "protocol",
    "implementation_manifest",
    "rng_descriptors",
    "organ_clocks",
    "read_grants",
    "events",
    "process_receipts",
    "state",
    "counts",
    "trace_sha256",
    "record_sha256",
}
RECEIPT_KEYS = {
    "invocation_id",
    "ordinal",
    "kind",
    "arm",
    "trial_index",
    "pid",
    "argv",
    "cwd",
    "environment",
    "stdin_utf8",
    "stdin_sha256",
    "stdout_utf8",
    "stdout_sha256",
    "stderr_utf8",
    "returncode",
    "component_source_sha256",
    "output_event_id",
    "receipt_sha256",
}


class WalkerViolation(Exception):
    """A raw record violates the independent structural contract."""

    def __init__(self, reason: str, **detail: Any) -> None:
        super().__init__(reason)
        self.reason = reason
        self.detail = detail


def _require(condition: Any, reason: str, **detail: Any) -> None:
    if not condition:
        raise WalkerViolation(reason, **detail)


def _reject_constant(token: str) -> None:
    raise WalkerViolation("non-finite JSON token", token=token)


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise WalkerViolation("duplicate JSON key", key=key)
        result[key] = value
    return result


def canonical_bytes(value: Any) -> bytes:
    try:
        return json.dumps(
            value,
            allow_nan=False,
            ensure_ascii=False,
            separators=(",", ":"),
            sort_keys=True,
        ).encode("utf-8")
    except (TypeError, ValueError) as error:
        raise WalkerViolation("value is not canonical finite JSON", error=str(error)) from error


def _sha(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _is_hex64(value: Any) -> bool:
    return type(value) is str and HEX64.fullmatch(value) is not None


def _is_int(value: Any) -> bool:
    return type(value) is int


def _is_float(value: Any) -> bool:
    return type(value) is float and math.isfinite(value)


def _strict_line(raw: bytes, label: str) -> Any:
    _require(raw.endswith(b"\n") and raw.count(b"\n") == 1, f"{label} is not one JSON line")
    try:
        value = json.loads(
            raw[:-1].decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except WalkerViolation:
        raise
    except (UnicodeError, json.JSONDecodeError) as error:
        raise WalkerViolation(f"{label} is not strict JSON", error=str(error)) from error
    _require(canonical_bytes(value) + b"\n" == raw, f"{label} is not canonical JSON")
    return value


def parse_record_bytes(raw: bytes) -> dict[str, Any]:
    value = _strict_line(raw, "record")
    _require(isinstance(value, dict), "record root is not an object")
    return value


def _finite_vector(value: Any, length: int, label: str) -> list[float]:
    _require(isinstance(value, list) and len(value) == length, f"{label} has wrong length")
    _require(all(_is_float(item) for item in value), f"{label} is not a finite float vector")
    return value


def _finite_matrix(value: Any, rows: int, columns: int, label: str) -> list[list[float]]:
    _require(isinstance(value, list) and len(value) == rows, f"{label} has wrong row count")
    for index, row in enumerate(value):
        _finite_vector(row, columns, f"{label} row {index}")
    return value


def _parent_map(event: dict[str, Any]) -> dict[str, str]:
    parents = event.get("data_parents")
    _require(isinstance(parents, list), "event data parents are not a list", at=event.get("index"))
    result: dict[str, str] = {}
    for parent in parents:
        _require(
            isinstance(parent, dict) and set(parent) == {"role", "read_event_id"},
            "write parent has an invalid schema",
            at=event.get("index"),
        )
        role = parent["role"]
        read_id = parent["read_event_id"]
        _require(type(role) is str and role and role not in result, "write parent role is invalid")
        _require(_is_hex64(read_id), "write parent receipt ID is invalid")
        result[role] = read_id
    return result


def _expected_grants() -> set[tuple[str, str, str, str]]:
    grants = {
        ("WORLD", "correct_bank", "RETENTION", "C2"),
        ("WORLD", "wrong_bank", "RETENTION", "C2"),
        ("RETENTION", "U", "BODY", "C2"),
        ("RETENTION", "Uw", "BODY", "C2"),
        ("BODY", "K", "RETENTION", "C4"),
        ("BODY", "K0", "RETENTION", "C4"),
        ("BODY", "Kw", "RETENTION", "C4"),
        ("BODY", "phase", "RETENTION", "C4"),
    }
    for trial in range(TRIALS):
        grants.add(("WORLD", f"cue.{trial:03d}", "RETENTION", "C4"))
        for arm in ARMS:
            grants.add(("RETENTION", f"output.{trial:03d}.{arm}", "WORLD", "C5"))
    return grants


class _Envelope:
    """Rebuild raw event state and receipt use without trusting trace code."""

    def __init__(self, record: dict[str, Any], grants: set[tuple[str, str, str, str]]) -> None:
        self.record = record
        self.events = record["events"]
        self.grants = grants
        self.by_id: dict[str, dict[str, Any]] = {}
        self.cells: dict[str, dict[str, dict[str, Any]]] = {organ: {} for organ in ORGAN_CLOCKS}
        self.consumed_reads: set[str] = set()

    def validate(self) -> None:
        previous: str | None = None
        for index, event in enumerate(self.events):
            _require(isinstance(event, dict) and set(event) == EVENT_KEYS, "event field set is invalid", at=index)
            _require(event["schema_version"] == 1, "event schema version drift", at=index)
            _require(event["run_id"] == self.record["run_id"], "event run identity drift", at=index)
            _require(event["process_nonce"] == self.record["process_nonce"], "event nonce drift", at=index)
            _require(event["index"] == index, "event index is not contiguous", at=index)
            _require(event["sequence_parent"] == previous, "event sequence parent mismatch", at=index)
            organ = event["organ"]
            clock = event["clock"]
            _require(organ in ORGAN_CLOCKS and clock in ORGAN_CLOCKS[organ], "event owner/clock is illegal", at=index)
            core = {key: value for key, value in event.items() if key != "event_id"}
            _require(event["event_id"] == _sha(canonical_bytes(core)), "event digest mismatch", at=index)
            _require(event["event_id"] not in self.by_id, "duplicate event identifier", at=index)
            kind = event["kind"]
            if kind == "state_write":
                self._write(event)
            elif kind == "state_read":
                self._read(event)
            else:
                raise WalkerViolation("unknown event kind", at=index, kind=kind)
            self.by_id[event["event_id"]] = event
            previous = event["event_id"]
        reads = {event_id for event_id, event in self.by_id.items() if event["kind"] == "state_read"}
        _require(reads == self.consumed_reads, "not every read is consumed exactly once")
        rebuilt = {
            organ: {
                key: {
                    "value": cell["value"],
                    "value_sha256": cell["value_sha256"],
                    "version": cell["version"],
                    "write_event_id": cell["write_event_id"],
                }
                for key, cell in sorted(cells.items())
            }
            for organ, cells in sorted(self.cells.items())
        }
        _require(self.record["state"] == rebuilt, "terminal state snapshot does not match event replay")

    def _write(self, event: dict[str, Any]) -> None:
        index = event["index"]
        payload = event["payload"]
        _require(
            isinstance(payload, dict) and set(payload) == {"value", "value_sha256", "version", "stream_id"},
            "write payload field set is invalid",
            at=index,
        )
        key = event["state_key"]
        _require(type(key) is str and key, "write state key is invalid", at=index)
        _require(_is_hex64(payload["stream_id"]), "write stream identity is invalid", at=index)
        _require(payload["value_sha256"] == _sha(canonical_bytes(payload["value"])), "write value digest mismatch", at=index)
        prior = self.cells[event["organ"]].get(key)
        expected_version = 1 if prior is None else prior["version"] + 1
        expected_parent = None if prior is None else prior["write_event_id"]
        _require(payload["version"] == expected_version and event["state_parent"] == expected_parent, "write state lineage mismatch", at=index)
        parents = _parent_map(event)
        for read_id in parents.values():
            _require(read_id not in self.consumed_reads, "read receipt is consumed twice", at=index)
            read = self.by_id.get(read_id)
            _require(
                read is not None and read["kind"] == "state_read" and read["organ"] == event["organ"],
                "write parent is not the owner's earlier read",
                at=index,
            )
            self.consumed_reads.add(read_id)
        self.cells[event["organ"]][key] = {
            "value": payload["value"],
            "value_sha256": payload["value_sha256"],
            "version": payload["version"],
            "write_event_id": event["event_id"],
        }

    def _read(self, event: dict[str, Any]) -> None:
        index = event["index"]
        payload = event["payload"]
        _require(
            isinstance(payload, dict)
            and set(payload)
            == {"owner", "key", "value", "value_sha256", "version", "source_write_event_id"},
            "read payload field set is invalid",
            at=index,
        )
        owner = payload["owner"]
        key = payload["key"]
        _require(owner in self.cells and type(key) is str and key, "read source identity is invalid", at=index)
        source = self.cells[owner].get(key)
        _require(source is not None, "read has no preceding source write", at=index)
        requester = event["organ"]
        if requester != owner:
            _require((owner, key, requester, event["clock"]) in self.grants, "read lacks its exact cross-organ grant", at=index)
        _require(
            event["state_key"] == f"{owner}.{key}"
            and event["state_parent"] is None
            and event["data_parents"] == [{"role": "source", "write_event_id": source["write_event_id"]}]
            and payload["source_write_event_id"] == source["write_event_id"]
            and payload["version"] == source["version"]
            and payload["value_sha256"] == source["value_sha256"]
            and payload["value"] == source["value"],
            "read-from receipt does not reproduce its current source",
            at=index,
        )


class _Grammar:
    def __init__(self, record: dict[str, Any], envelope: _Envelope) -> None:
        self.record = record
        self.events = record["events"]
        self.envelope = envelope
        self.cursor = 0
        self.invocations: list[dict[str, Any]] = []
        self.cues: list[dict[str, Any]] = []
        self.unseen: list[dict[str, Any]] = []
        self.classes: list[dict[str, Any]] = []

    def take_write(
        self,
        owner: str,
        key: str,
        clock: str,
        parents: dict[str, dict[str, Any]] | None = None,
        check: Callable[[Any], None] | None = None,
        stream_id: str | None = None,
    ) -> dict[str, Any]:
        _require(self.cursor < len(self.events), "trace ended before expected write", key=key)
        event = self.events[self.cursor]
        self.cursor += 1
        _require(
            event["kind"] == "state_write"
            and event["organ"] == owner
            and event["state_key"] == key
            and event["clock"] == clock,
            "event is not the expected write",
            at=event["index"],
            expected=f"{owner}.{key}@{clock}",
        )
        expected_parents = {role: item["event_id"] for role, item in (parents or {}).items()}
        _require(_parent_map(event) == expected_parents, "write has wrong parent roles or receipts", at=event["index"], key=key)
        if stream_id is not None:
            _require(event["payload"]["stream_id"] == stream_id, "write uses the wrong stream identity", key=key)
        if check is not None:
            check(event["payload"]["value"])
        return event

    def take_read(
        self, requester: str, owner: str, key: str, clock: str, source: dict[str, Any]
    ) -> dict[str, Any]:
        _require(self.cursor < len(self.events), "trace ended before expected read", key=key)
        event = self.events[self.cursor]
        self.cursor += 1
        _require(
            event["kind"] == "state_read"
            and event["organ"] == requester
            and event["state_key"] == f"{owner}.{key}"
            and event["clock"] == clock
            and event["payload"]["source_write_event_id"] == source["event_id"],
            "event is not the expected source-following read",
            at=event["index"],
            expected=f"{requester}<-{owner}.{key}@{clock}",
        )
        return event

    def validate(self) -> None:
        descriptors = self.record["rng_descriptors"]
        correct_bank = self.take_write(
            "WORLD", "correct_bank", "C2", check=self._bank, stream_id=descriptors["correct_bank"]["stream_id"]
        )
        wrong_bank = self.take_write(
            "WORLD", "wrong_bank", "C2", check=self._bank, stream_id=descriptors["wrong_bank"]["stream_id"]
        )
        for trial in range(TRIALS):
            cue = self.take_write(
                "WORLD",
                f"cue.{trial:03d}",
                "C4",
                check=lambda value, t=trial: self._cue(value, t),
                stream_id=descriptors["cue_masks"]["stream_id"],
            )
            unseen = self.take_write(
                "WORLD",
                f"unseen.{trial:03d}",
                "C4",
                check=lambda value, t=trial: self._unseen(value, t),
                stream_id=descriptors["cue_masks"]["stream_id"],
            )
            class_entry = self.take_write(
                "WORLD",
                f"class.{trial:03d}",
                "C4",
                check=lambda value, t=trial: self._class(value, t),
                stream_id=descriptors["class_schedule"]["stream_id"],
            )
            cue_value = cue["payload"]["value"]
            unseen_value = unseen["payload"]["value"]
            _require(
                sorted(cue_value["indices"] + unseen_value["indices"]) == list(range(NODES))
                and not set(cue_value["indices"]) & set(unseen_value["indices"]),
                "cue and unseen masks do not partition the substrate",
                trial=trial,
            )
            self.cues.append(cue)
            self.unseen.append(unseen)
            self.classes.append(class_entry)
        balance = [sum(item["payload"]["value"]["class_id"] == value for item in self.classes) for value in range(PATTERNS)]
        _require(balance == [20] * PATTERNS, "class schedule is not exactly balanced", counts=balance)

        k0 = self.take_write(
            "BODY", "K0", "C0", check=lambda value: self._carrier(value, base=True), stream_id=descriptors["coupling"]["stream_id"]
        )
        pair_mask = self.take_write(
            "RETENTION", "pair_mask", "C2", check=self._mask, stream_id=descriptors["pair_mask"]["stream_id"]
        )
        registry = self.take_write(
            "RETENTION",
            "component_registry",
            "C2",
            check=self._registry,
            stream_id=self.record["implementation_manifest"]["component_registry_sha256"],
        )
        registry_value = registry["payload"]["value"]

        proposals: dict[str, dict[str, Any]] = {}
        for bank_name, bank_event, output_key, proposal_arm, bank_role in (
            ("correct_bank", correct_bank, "U", "proposal_correct", "bank"),
            ("wrong_bank", wrong_bank, "Uw", "proposal_wrong", "wrong_bank"),
        ):
            bank_read = self.take_read("RETENTION", "WORLD", bank_name, "C2", bank_event)
            mask_read = self.take_read("RETENTION", "RETENTION", "pair_mask", "C2", pair_mask)
            registry_read = self.take_read(
                "RETENTION", "RETENTION", "component_registry", "C2", registry
            )
            request = {
                "bank": bank_read["payload"]["value"]["patterns"],
                "dimensions": {"nodes": NODES, "patterns": PATTERNS},
                "mask": mask_read["payload"]["value"]["pairs"],
            }
            output_event = self._process_write(
                kind="writer",
                arm=proposal_arm,
                trial_index=None,
                owner="RETENTION",
                key=output_key,
                clock="C2",
                parents={bank_role: bank_read, "mask": mask_read, "component_registry": registry_read},
                request=request,
                check=self._proposal,
                component_source_sha256=registry_value["writer"]["source_sha256"],
            )
            proposals[output_key] = output_event

        carriers: dict[str, dict[str, Any]] = {}
        common_doses: list[float] = []
        for key in ("K", "Kw"):
            base_read = self.take_read("BODY", "BODY", "K0", "C2", k0)
            correct_read = self.take_read("BODY", "RETENTION", "U", "C2", proposals["U"])
            wrong_read = self.take_read("BODY", "RETENTION", "Uw", "C2", proposals["Uw"])
            event = self.take_write(
                "BODY",
                key,
                "C2",
                parents={
                    "base_coupling": base_read,
                    "correct_proposal": correct_read,
                    "wrong_proposal": wrong_read,
                },
                check=lambda value: self._carrier(value, base=False),
            )
            common_doses.append(event["payload"]["value"]["common_dose"])
            carriers[key] = event
        _require(common_doses[0] == common_doses[1], "K and Kw do not carry one common dose")

        phase = self.take_write(
            "BODY",
            "phase",
            "C0",
            check=lambda value: self._phase(value, 0),
            stream_id=descriptors["initial_phase"]["stream_id"],
        )
        for step in range(1, DELAY_STEPS + 1):
            previous_read = self.take_read("BODY", "BODY", "phase", "C4", phase)
            coupling_read = self.take_read("BODY", "BODY", "K", "C4", carriers["K"])
            phase = self.take_write(
                "BODY",
                "phase",
                "C4",
                parents={"previous_state": previous_read, "coupling": coupling_read},
                check=lambda value, s=step: self._phase(value, s),
            )

        outputs: dict[tuple[int, str], dict[str, Any]] = {}
        for trial in range(TRIALS):
            for arm in ARMS:
                registry_read = self.take_read(
                    "RETENTION", "RETENTION", "component_registry", "C4", registry
                )
                if arm == "theta_snapshot":
                    phase_read = self.take_read("RETENTION", "BODY", "phase", "C4", phase)
                    request = {
                        "constants": registry_value["decoder_constants"],
                        "decoder": "theta",
                        "payload": {"theta": phase_read["payload"]["value"]["phase"]},
                    }
                    parents = {"final_phase": phase_read, "component_registry": registry_read}
                    decoder = "theta"
                else:
                    carrier_key = {
                        "correct_functional": "K",
                        "correct_direct": "K",
                        "no_write_functional": "K0",
                        "wrong_content_functional": "Kw",
                    }[arm]
                    coupling_read = self.take_read(
                        "RETENTION", "BODY", carrier_key, "C4", k0 if carrier_key == "K0" else carriers[carrier_key]
                    )
                    cue_read = self.take_read(
                        "RETENTION", "WORLD", f"cue.{trial:03d}", "C4", self.cues[trial]
                    )
                    cue_value = cue_read["payload"]["value"]
                    request = {
                        "constants": registry_value["decoder_constants"],
                        "decoder": "direct" if arm == "correct_direct" else "functional",
                        "payload": {
                            "coupling": coupling_read["payload"]["value"]["matrix"],
                            "cue": {"indices": cue_value["indices"], "phases": cue_value["phases"]},
                        },
                    }
                    parents = {
                        "coupling": coupling_read,
                        "cue": cue_read,
                        "component_registry": registry_read,
                    }
                    decoder = request["decoder"]
                output = self._process_write(
                    kind="reader",
                    arm=arm,
                    trial_index=trial,
                    owner="RETENTION",
                    key=f"output.{trial:03d}.{arm}",
                    clock="C4",
                    parents=parents,
                    request=request,
                    check=lambda value, a=arm, d=decoder, t=trial, p=phase: self._reader_output(value, a, d, t, p),
                    component_source_sha256=registry_value["readers"][decoder]["source_sha256"],
                )
                outputs[(trial, arm)] = output

        terminal_start = self.cursor
        for trial in range(TRIALS):
            for arm in ARMS:
                output_read = self.take_read(
                    "WORLD", "RETENTION", f"output.{trial:03d}.{arm}", "C5", outputs[(trial, arm)]
                )
                truth_read = self.take_read("WORLD", "WORLD", "correct_bank", "C5", correct_bank)
                class_read = self.take_read(
                    "WORLD", "WORLD", f"class.{trial:03d}", "C5", self.classes[trial]
                )
                unseen_read = self.take_read(
                    "WORLD", "WORLD", f"unseen.{trial:03d}", "C5", self.unseen[trial]
                )
                self.take_write(
                    "WORLD",
                    f"score.{trial:03d}.{arm}",
                    "C5",
                    parents={
                        "reader_output": output_read,
                        "truth_bank": truth_read,
                        "class_entry": class_read,
                        "unseen_mask": unseen_read,
                    },
                    check=lambda value, a=arm, t=trial, o=output_read, c=class_read: self._score(value, a, t, o, c),
                )
        _require(terminal_start == 3262, "terminal phase begins at the wrong event boundary", at=terminal_start)
        _require(self.cursor == len(self.events) == EXPECTED_EVENTS, "trace has events outside the frozen grammar")
        self._receipts(registry_value)

    def _process_write(
        self,
        *,
        kind: str,
        arm: str,
        trial_index: int | None,
        owner: str,
        key: str,
        clock: str,
        parents: dict[str, dict[str, Any]],
        request: dict[str, Any],
        check: Callable[[Any], None],
        component_source_sha256: str,
    ) -> dict[str, Any]:
        ordinal = len(self.invocations)
        stdin = canonical_bytes(request) + b"\n"
        invocation_id = _sha(
            canonical_bytes(
                {
                    "run_id": self.record["run_id"],
                    "ordinal": ordinal,
                    "kind": kind,
                    "arm": arm,
                    "trial_index": trial_index,
                    "stdin_sha256": _sha(stdin),
                }
            )
        )
        event = self.take_write(owner, key, clock, parents=parents, check=check, stream_id=invocation_id)
        self.invocations.append(
            {
                "kind": kind,
                "arm": arm,
                "trial_index": trial_index,
                "request": request,
                "event": event,
                "invocation_id": invocation_id,
                "component_source_sha256": component_source_sha256,
            }
        )
        return event

    def _receipts(self, registry: dict[str, Any]) -> None:
        receipts = self.record["process_receipts"]
        _require(isinstance(receipts, list) and len(receipts) == EXPECTED_WRITERS + EXPECTED_READERS, "process receipt count is not 602")
        _require(len(self.invocations) == len(receipts), "receipt expectations are incomplete")
        pids: set[int] = set()
        writer_argv: list[str] | None = None
        reader_argv: list[str] | None = None
        shared_cwd: str | None = None
        shared_environment: dict[str, str] | None = None
        previous_output_index = -1
        for ordinal, (receipt, expected) in enumerate(zip(receipts, self.invocations)):
            _require(isinstance(receipt, dict) and set(receipt) == RECEIPT_KEYS, "process receipt field set is invalid", ordinal=ordinal)
            _require(receipt["ordinal"] == ordinal, "process receipt ordinal mismatch", ordinal=ordinal)
            for field in ("kind", "arm", "trial_index", "invocation_id", "component_source_sha256"):
                _require(receipt[field] == expected[field], "process receipt identity mismatch", ordinal=ordinal, field=field)
            _require(_is_int(receipt["pid"]) and receipt["pid"] > 0 and receipt["pid"] not in pids, "process PID was reused or is invalid", ordinal=ordinal)
            pids.add(receipt["pid"])
            argv = receipt["argv"]
            _require(isinstance(argv, list) and len(argv) == 2 and all(type(item) is str and item for item in argv), "process argv is invalid", ordinal=ordinal)
            suffix = "retention_writer.py" if expected["kind"] == "writer" else "retention_reader.py"
            _require(Path(argv[1]).name == suffix, "process executable does not match receipt kind", ordinal=ordinal)
            if expected["kind"] == "writer":
                writer_argv = argv if writer_argv is None else writer_argv
                _require(argv == writer_argv, "writer argv changed between invocations")
            else:
                reader_argv = argv if reader_argv is None else reader_argv
                _require(argv == reader_argv, "reader argv changed between invocations")
            _require(writer_argv is None or reader_argv is None or writer_argv != reader_argv, "writer and reader use one executable")
            cwd = receipt["cwd"]
            environment = receipt["environment"]
            _require(type(cwd) is str and cwd, "process cwd is invalid", ordinal=ordinal)
            _require(isinstance(environment, dict) and set(environment) == {"LANG", "LC_ALL", "PYTHONHASHSEED", "PYTHONNOUSERSITE", "TZ"}, "process environment allowlist drift", ordinal=ordinal)
            _require(
                environment["LANG"] == "C"
                and environment["LC_ALL"] == "C"
                and environment["PYTHONHASHSEED"] == "0"
                and environment["PYTHONNOUSERSITE"] == "1"
                and environment["TZ"] == "UTC",
                "process environment value drift",
                ordinal=ordinal,
            )
            shared_cwd = cwd if shared_cwd is None else shared_cwd
            shared_environment = environment if shared_environment is None else shared_environment
            _require(cwd == shared_cwd and environment == shared_environment, "process runtime changed between invocations")
            stdin_raw = receipt["stdin_utf8"].encode("utf-8") if type(receipt["stdin_utf8"]) is str else b""
            stdout_raw = receipt["stdout_utf8"].encode("utf-8") if type(receipt["stdout_utf8"]) is str else b""
            _require(_strict_line(stdin_raw, "process stdin") == expected["request"], "process stdin does not match causal inputs", ordinal=ordinal)
            output = _strict_line(stdout_raw, "process stdout")
            _require(output == expected["event"]["payload"]["value"], "process stdout does not equal its output event", ordinal=ordinal)
            _require(receipt["stdin_sha256"] == _sha(stdin_raw) and receipt["stdout_sha256"] == _sha(stdout_raw), "process I/O digest mismatch", ordinal=ordinal)
            invocation_core = {
                "run_id": self.record["run_id"],
                "ordinal": ordinal,
                "kind": expected["kind"],
                "arm": expected["arm"],
                "trial_index": expected["trial_index"],
                "stdin_sha256": receipt["stdin_sha256"],
            }
            _require(receipt["invocation_id"] == _sha(canonical_bytes(invocation_core)), "process invocation digest mismatch", ordinal=ordinal)
            _require(
                receipt["stderr_utf8"] == ""
                and receipt["returncode"] == 0
                and receipt["output_event_id"] == expected["event"]["event_id"]
                and expected["event"]["payload"]["stream_id"] == receipt["invocation_id"],
                "process completion or output binding mismatch",
                ordinal=ordinal,
            )
            receipt_core = {key: value for key, value in receipt.items() if key != "receipt_sha256"}
            _require(receipt["receipt_sha256"] == _sha(canonical_bytes(receipt_core)), "process receipt digest mismatch", ordinal=ordinal)
            _require(expected["event"]["index"] > previous_output_index, "process outputs are not in invocation order", ordinal=ordinal)
            previous_output_index = expected["event"]["index"]
        _require(len(pids) == 602, "not every writer/reader invocation has a fresh process")
        _require(registry["writer"]["source_sha256"] != registry["readers"]["functional"]["source_sha256"], "writer and reader component identities collide")

    @staticmethod
    def _bank(value: Any) -> None:
        _require(isinstance(value, dict) and set(value) == {"patterns"}, "bank object field set is invalid")
        _finite_matrix(value["patterns"], PATTERNS, NODES, "pattern bank")

    @staticmethod
    def _cue(value: Any, trial: int) -> None:
        _require(isinstance(value, dict) and set(value) == {"trial_index", "indices", "phases"}, "cue object field set is invalid", trial=trial)
        indices = value["indices"]
        _require(value["trial_index"] == trial and isinstance(indices, list) and len(indices) == 8 and all(_is_int(item) for item in indices) and indices == sorted(set(indices)) and all(0 <= item < NODES for item in indices), "cue indices are invalid", trial=trial)
        _finite_vector(value["phases"], 8, "cue phases")

    @staticmethod
    def _unseen(value: Any, trial: int) -> None:
        _require(isinstance(value, dict) and set(value) == {"trial_index", "indices"}, "unseen object field set is invalid", trial=trial)
        indices = value["indices"]
        _require(value["trial_index"] == trial and isinstance(indices, list) and len(indices) == 16 and all(_is_int(item) for item in indices) and indices == sorted(set(indices)) and all(0 <= item < NODES for item in indices), "unseen indices are invalid", trial=trial)

    @staticmethod
    def _class(value: Any, trial: int) -> None:
        _require(isinstance(value, dict) and set(value) == {"trial_index", "class_id"} and value["trial_index"] == trial and _is_int(value["class_id"]) and 0 <= value["class_id"] < PATTERNS, "class entry is invalid", trial=trial)

    @staticmethod
    def _carrier(value: Any, *, base: bool) -> None:
        expected = {"matrix"} if base else {"matrix", "common_dose"}
        _require(isinstance(value, dict) and set(value) == expected, "carrier object field set is invalid")
        matrix = _finite_matrix(value["matrix"], NODES, NODES, "carrier")
        _require(all(matrix[i][i] == 0.0 for i in range(NODES)), "carrier diagonal is not exactly zero")
        _require(all(matrix[i][j] == matrix[j][i] and matrix[i][j] >= 0.0 for i in range(NODES) for j in range(NODES)), "carrier is not reciprocal nonnegative")
        if not base:
            _require(_is_float(value["common_dose"]) and value["common_dose"] > 0.0, "carrier common dose is invalid")

    @staticmethod
    def _mask(value: Any) -> None:
        _require(isinstance(value, dict) and set(value) == {"pairs"}, "pair-mask object field set is invalid")
        pairs = value["pairs"]
        _require(isinstance(pairs, list) and len(pairs) == 55, "pair mask does not contain 55 pairs")
        tuples: list[tuple[int, int]] = []
        for pair in pairs:
            _require(isinstance(pair, list) and len(pair) == 2 and all(_is_int(item) for item in pair) and 0 <= pair[0] < pair[1] < NODES, "pair mask contains an invalid pair")
            tuples.append((pair[0], pair[1]))
        _require(tuples == sorted(set(tuples)), "pair mask is not unique lexicographic order")

    def _registry(self, value: Any) -> None:
        _require(isinstance(value, dict) and set(value) == {"writer", "readers", "interpreter", "numpy", "protocols", "decoder_constants"}, "component registry field set is invalid")
        _require(_sha(canonical_bytes(value)) == self.record["implementation_manifest"]["component_registry_sha256"], "component registry digest mismatch")
        _require(isinstance(value["writer"], dict) and _is_hex64(value["writer"].get("source_sha256")), "writer registry identity is invalid")
        readers = value["readers"]
        _require(isinstance(readers, dict) and set(readers) == {"functional", "direct", "theta"}, "reader registry is incomplete")
        for decoder, identity in readers.items():
            _require(isinstance(identity, dict) and identity.get("decoder") == decoder and _is_hex64(identity.get("source_sha256")), "reader registry identity is invalid", decoder=decoder)
        constants = value["decoder_constants"]
        _require(
            constants
            == {
                "cue_sites": 8,
                "functional_max_steps": 5000,
                "functional_tolerance": 1e-10,
                "nodes": 24,
                "step_multiplier": 0.5,
            },
            "decoder constants drift",
        )

    @staticmethod
    def _proposal(value: Any) -> None:
        _require(isinstance(value, dict) and set(value) == {"proposal"}, "proposal object field set is invalid")
        _finite_matrix(value["proposal"], NODES, NODES, "proposal")

    @staticmethod
    def _phase(value: Any, step: int) -> None:
        _require(isinstance(value, dict) and set(value) == {"step_index", "phase"} and value["step_index"] == step, "BODY phase step index is invalid", step=step)
        _finite_vector(value["phase"], NODES, "BODY phase")

    def _reader_output(self, value: Any, arm: str, decoder: str, trial: int, final_phase: dict[str, Any]) -> None:
        _require(isinstance(value, dict) and set(value) == {"prediction", "converged", "applied_steps"}, "reader output field set is invalid", trial=trial, arm=arm)
        prediction = _finite_vector(value["prediction"], NODES, "reader prediction")
        _require(type(value["converged"]) is bool and _is_int(value["applied_steps"]), "reader convergence fields are invalid", trial=trial, arm=arm)
        if decoder == "functional":
            _require(1 <= value["applied_steps"] <= 5000 and (value["converged"] or value["applied_steps"] == 5000), "functional reader stopping record is invalid", trial=trial, arm=arm)
        else:
            _require(value["converged"] is True and value["applied_steps"] == 0, "direct/theta reader stopping record is invalid", trial=trial, arm=arm)
        if decoder == "theta":
            _require(prediction == final_phase["payload"]["value"]["phase"], "theta reader output is not the final BODY phase", trial=trial)
        else:
            cue = self.cues[trial]["payload"]["value"]
            _require(all(prediction[index] == phase for index, phase in zip(cue["indices"], cue["phases"])), "reader changed a supplied cue coordinate", trial=trial, arm=arm)

    @staticmethod
    def _score(value: Any, arm: str, trial: int, output_read: dict[str, Any], class_read: dict[str, Any]) -> None:
        _require(isinstance(value, dict) and set(value) == {"arm", "trial_index", "true_class", "predicted_class", "success", "reader_converged"}, "score object field set is invalid", trial=trial, arm=arm)
        output = output_read["payload"]["value"]
        truth = class_read["payload"]["value"]["class_id"]
        _require(
            value["arm"] == arm
            and value["trial_index"] == trial
            and value["true_class"] == truth
            and _is_int(value["predicted_class"])
            and 0 <= value["predicted_class"] < PATTERNS
            and type(value["success"]) is bool
            and value["reader_converged"] == output["converged"],
            "score identity or type is invalid",
            trial=trial,
            arm=arm,
        )
        expected_success = value["predicted_class"] == truth and (
            output["converged"] or arm not in FUNCTIONAL_ARMS
        )
        _require(value["success"] == expected_success, "score success flag contradicts its recorded inputs", trial=trial, arm=arm)


def _record_header(record: dict[str, Any]) -> tuple[set[tuple[str, str, str, str]], dict[str, Any]]:
    _require(set(record) == RECORD_KEYS, "record field set is invalid")
    _require(record["schema_version"] == 1 and record["kind"] == RECORD_KIND, "record schema/kind identity mismatch")
    _require(record["authority"] == AUTHORITY and record["seam_id"] == SEAM_ID, "record authority or seam identity mismatch")
    _require(_is_int(record["root_seed"]) and record["root_seed"] >= 0, "root seed is invalid")
    _require(_is_hex64(record["process_nonce"]), "process nonce is invalid")
    manifest = record["implementation_manifest"]
    _require(
        isinstance(manifest, dict)
        and set(manifest) == {"path", "sha256", "bytes", "component_registry_sha256"}
        and type(manifest["path"]) is str
        and manifest["path"]
        and not Path(manifest["path"]).is_absolute()
        and ".." not in Path(manifest["path"]).parts
        and _is_hex64(manifest["sha256"])
        and _is_hex64(manifest["component_registry_sha256"])
        and _is_int(manifest["bytes"])
        and manifest["bytes"] > 0,
        "implementation manifest binding is invalid",
    )
    expected_run_id = _sha(
        canonical_bytes(
            {
                "kind": RECORD_KIND,
                "root_seed": record["root_seed"],
                "manifest_sha256": manifest["sha256"],
                "arm": ARM,
            }
        )
    )
    _require(record["run_id"] == expected_run_id, "run ID does not bind seed, protocol arm, and manifest")
    _require(
        record["protocol"]
        == {
            "arm": ARM,
            "nodes": NODES,
            "patterns": PATTERNS,
            "trials": TRIALS,
            "delay_steps": DELAY_STEPS,
            "body_direction": "descend",
            "body_allow_unstable_step": False,
            "body_step_size": record["protocol"].get("body_step_size"),
        }
        and _is_float(record["protocol"]["body_step_size"])
        and record["protocol"]["body_step_size"] > 0.0,
        "frozen protocol identity or BODY direction drift",
    )
    _require(record["organ_clocks"] == ORGAN_CLOCKS, "organ clock schedule drift")
    raw_grants = record["read_grants"]
    _require(isinstance(raw_grants, list), "read grant table is not a list")
    grants: set[tuple[str, str, str, str]] = set()
    for grant in raw_grants:
        _require(isinstance(grant, dict) and set(grant) == {"owner", "key", "requester", "clock"}, "read grant has invalid fields")
        grants.add((grant["owner"], grant["key"], grant["requester"], grant["clock"]))
    expected_grants = _expected_grants()
    _require(len(raw_grants) == len(grants) and grants == expected_grants, "read grants are not the exact narrow grant set")
    descriptors = record["rng_descriptors"]
    _require(isinstance(descriptors, dict) and set(descriptors) == {"coupling", "initial_phase", "correct_bank", "wrong_bank", "pair_mask", "cue_masks", "class_schedule"}, "RNG descriptor set is invalid")
    streams = []
    for key, descriptor in descriptors.items():
        _require(isinstance(descriptor, dict) and _is_hex64(descriptor.get("stream_id")), "RNG descriptor lacks a stream identity", descriptor=key)
        streams.append(descriptor["stream_id"])
    _require(len(set(streams)) == 7, "RNG streams are not pairwise distinct")
    _require(isinstance(record["events"], list) and len(record["events"]) == EXPECTED_EVENTS, "event count is not 6262")
    counts = record["counts"]
    _require(
        counts
        == {
            "events": EXPECTED_EVENTS,
            "writes": EXPECTED_WRITES,
            "reads": EXPECTED_READS,
            "writer_processes": EXPECTED_WRITERS,
            "reader_processes": EXPECTED_READERS,
        },
        "declared count table is not the frozen grammar",
    )
    measured_writes = sum(event.get("kind") == "state_write" for event in record["events"] if isinstance(event, dict))
    measured_reads = sum(event.get("kind") == "state_read" for event in record["events"] if isinstance(event, dict))
    _require(measured_writes == EXPECTED_WRITES and measured_reads == EXPECTED_READS, "event kind counts disagree with the frozen grammar")
    _require(record["trace_sha256"] == _sha(canonical_bytes(record["events"])), "trace digest mismatch")
    record_core = {key: value for key, value in record.items() if key != "record_sha256"}
    _require(record["record_sha256"] == _sha(canonical_bytes(record_core)), "record digest mismatch")
    return grants, descriptors


def walk(record: dict[str, Any]) -> dict[str, Any]:
    grants, _ = _record_header(record)
    envelope = _Envelope(record, grants)
    envelope.validate()
    grammar = _Grammar(record, envelope)
    grammar.validate()
    return {
        "walker_id": WALKER_ID,
        "passed": True,
        "reason": "",
        "detail": {},
        "root_seed": record["root_seed"],
        "counts": {
            "events": EXPECTED_EVENTS,
            "writes": EXPECTED_WRITES,
            "reads": EXPECTED_READS,
            "writer_processes": EXPECTED_WRITERS,
            "reader_processes": EXPECTED_READERS,
            "read_receipts_consumed": EXPECTED_READS,
            "terminal_boundary_index": 3262,
        },
    }


def inspect(record: dict[str, Any]) -> dict[str, Any]:
    try:
        return walk(record)
    except WalkerViolation as violation:
        return {
            "walker_id": WALKER_ID,
            "passed": False,
            "reason": violation.reason,
            "detail": violation.detail,
            "counts": {},
        }
    except (AttributeError, IndexError, KeyError, TypeError) as error:
        return {
            "walker_id": WALKER_ID,
            "passed": False,
            "reason": "malformed record structure",
            "detail": {"error": str(error)},
            "counts": {},
        }


def inspect_bytes(raw: bytes) -> dict[str, Any]:
    try:
        return walk(parse_record_bytes(raw))
    except WalkerViolation as violation:
        return {
            "walker_id": WALKER_ID,
            "passed": False,
            "reason": violation.reason,
            "detail": violation.detail,
            "counts": {},
        }
    except (AttributeError, IndexError, KeyError, TypeError) as error:
        return {
            "walker_id": WALKER_ID,
            "passed": False,
            "reason": "malformed record structure",
            "detail": {"error": str(error)},
            "counts": {},
        }


def walk_file(path: Path) -> dict[str, Any]:
    try:
        raw = path.read_bytes()
    except OSError as error:
        return {
            "walker_id": WALKER_ID,
            "passed": False,
            "reason": f"record cannot be read: {error}",
            "detail": {},
            "counts": {},
        }
    return inspect_bytes(raw)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args(argv)
    verdicts = {raw: walk_file(Path(raw)) for raw in args.paths}
    json.dump(verdicts, sys.stdout, allow_nan=False, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if all(item["passed"] for item in verdicts.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
