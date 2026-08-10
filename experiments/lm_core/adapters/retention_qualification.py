#!/usr/bin/env python3
"""Burned-seed qualification harness for RETENTION v1.4--v1.6.

This is destructive only to in-memory copies.  It accepts exactly the burned
seed 1729, proves that the genuine record passes the coordinator structural
validator, independent numeric replay, and independent semantic walker, then
attacks the same bytes with every mandatory v1.4/v1.5 adversary.  It never
creates a scientific record and cannot accept a scoring seed.
"""

from __future__ import annotations

import argparse
import ast
import copy
import gzip
import hashlib
import importlib.util
import json
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Mapping

from .retention_causal_replay import two_stage_replay
from .retention_trace import ReadGrant, TraceError, canonical_bytes, validate_structure


ROOT = Path(__file__).resolve().parents[3]
WALKER_PATH = ROOT / "experiments/lm_core/tests/retention_trace_walker.py"
BURNED_SEED = 1729
QUALIFICATION_ID = "lm-core-retention-qualification-v1.6"
RECORD_KIND = "lm_core_retention_static_k_v1_6_record"
ARM = "retention_static_k_v1_4_common"


class QualificationError(RuntimeError):
    """The control, an attack constructor, or a mandatory rejection failed."""


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _strict_object(raw: bytes, label: str) -> dict[str, Any]:
    def reject_constant(token: str) -> None:
        raise QualificationError(f"{label} contains non-finite token {token}")

    def unique(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise QualificationError(f"{label} contains duplicate key {key}")
            result[key] = value
        return result

    if not raw.endswith(b"\n") or raw.count(b"\n") != 1:
        raise QualificationError(f"{label} must be one canonical JSON line")
    try:
        value = json.loads(
            raw[:-1].decode("utf-8"),
            object_pairs_hook=unique,
            parse_constant=reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as error:
        raise QualificationError(f"{label} is not strict JSON: {error}") from error
    if not isinstance(value, dict) or canonical_bytes(value) + b"\n" != raw:
        raise QualificationError(f"{label} is not canonical JSON")
    return value


def _load_walker() -> Any:
    spec = importlib.util.spec_from_file_location("retention_trace_walker", WALKER_PATH)
    if spec is None or spec.loader is None:
        raise QualificationError("independent walker cannot be loaded")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _hash_preflight(record: Mapping[str, Any]) -> None:
    if record.get("trace_sha256") != _sha(canonical_bytes(record.get("events"))):
        raise QualificationError("trace_sha256 does not bind the event list")
    core = {key: value for key, value in record.items() if key != "record_sha256"}
    if record.get("record_sha256") != _sha(canonical_bytes(core)):
        raise QualificationError("record_sha256 does not bind the record")


def coordinator_structural_verdict(record: Mapping[str, Any]) -> dict[str, Any]:
    """Run the coordinator's generic event validator plus envelope digests."""

    try:
        _hash_preflight(record)
        grants = [ReadGrant(**item) for item in record["read_grants"]]
        validate_structure(
            record["events"],
            run_id=record["run_id"],
            process_nonce=record["process_nonce"],
            organ_clocks=record["organ_clocks"],
            read_grants=grants,
            require_all_reads_consumed=True,
        )
    except (QualificationError, TraceError, KeyError, TypeError, ValueError) as error:
        return {"passed": False, "reason": str(error)}
    return {"passed": True, "reason": ""}


def _invocation_id(record: Mapping[str, Any], receipt: Mapping[str, Any]) -> str:
    return _sha(
        canonical_bytes(
            {
                "run_id": record["run_id"],
                "ordinal": receipt["ordinal"],
                "kind": receipt["kind"],
                "arm": receipt["arm"],
                "trial_index": receipt["trial_index"],
                "stdin_sha256": receipt["stdin_sha256"],
            }
        )
    )


def reseal_record(record: dict[str, Any], *, recompute_run_id: bool = True) -> dict[str, Any]:
    """Rebuild all generic hashes, event links, reads, snapshot, and receipts.

    This deliberately does not regenerate physics.  A semantically forged but
    structurally coherent record must survive this operation and then lose to
    replay or the independent walker.
    """

    if recompute_run_id:
        record["run_id"] = _sha(
            canonical_bytes(
                {
                    "kind": RECORD_KIND,
                    "root_seed": record["root_seed"],
                    "manifest_sha256": record["implementation_manifest"]["sha256"],
                    "arm": ARM,
                }
            )
        )

    output_invocations: dict[str, str] = {}
    for ordinal, receipt in enumerate(record.get("process_receipts", [])):
        receipt["ordinal"] = ordinal
        stdin = receipt["stdin_utf8"].encode("utf-8")
        stdout = receipt["stdout_utf8"].encode("utf-8")
        receipt["stdin_sha256"] = _sha(stdin)
        receipt["stdout_sha256"] = _sha(stdout)
        receipt["invocation_id"] = _invocation_id(record, receipt)
        output_invocations[receipt["output_event_id"]] = receipt["invocation_id"]

    remap: dict[str, str] = {}
    cells: dict[tuple[str, str], dict[str, Any]] = {}
    previous: str | None = None
    for index, event in enumerate(record["events"]):
        old_id = event["event_id"]
        event["run_id"] = record["run_id"]
        event["process_nonce"] = record["process_nonce"]
        event["index"] = index
        event["sequence_parent"] = previous
        if event["kind"] == "state_write":
            key = (event["organ"], event["state_key"])
            prior = cells.get(key)
            event["state_parent"] = None if prior is None else prior["write_event_id"]
            event["payload"]["version"] = 1 if prior is None else prior["version"] + 1
            event["payload"]["value_sha256"] = _sha(
                canonical_bytes(event["payload"]["value"])
            )
            event["data_parents"] = sorted(
                [
                    {"role": parent["role"], "read_event_id": remap[parent["read_event_id"]]}
                    for parent in event["data_parents"]
                ],
                key=lambda item: item["role"],
            )
            if old_id in output_invocations:
                event["payload"]["stream_id"] = output_invocations[old_id]
        elif event["kind"] == "state_read":
            owner = event["payload"]["owner"]
            key_name = event["payload"]["key"]
            cell = cells[(owner, key_name)]
            event["state_key"] = f"{owner}.{key_name}"
            event["state_parent"] = None
            event["data_parents"] = [
                {"role": "source", "write_event_id": cell["write_event_id"]}
            ]
            event["payload"] = {
                "owner": owner,
                "key": key_name,
                "value": copy.deepcopy(cell["value"]),
                "value_sha256": cell["value_sha256"],
                "version": cell["version"],
                "source_write_event_id": cell["write_event_id"],
            }
        else:
            raise QualificationError("resealer encountered an unknown event kind")
        core = {key: value for key, value in event.items() if key != "event_id"}
        event["event_id"] = _sha(canonical_bytes(core))
        remap[old_id] = event["event_id"]
        if event["kind"] == "state_write":
            cells[(event["organ"], event["state_key"])] = {
                "value": copy.deepcopy(event["payload"]["value"]),
                "value_sha256": event["payload"]["value_sha256"],
                "version": event["payload"]["version"],
                "write_event_id": event["event_id"],
            }
        previous = event["event_id"]

    for receipt in record.get("process_receipts", []):
        receipt["output_event_id"] = remap[receipt["output_event_id"]]
        core = {key: value for key, value in receipt.items() if key != "receipt_sha256"}
        receipt["receipt_sha256"] = _sha(canonical_bytes(core))

    state: dict[str, dict[str, Any]] = {organ: {} for organ in record["organ_clocks"]}
    for (organ, key), cell in cells.items():
        state[organ][key] = copy.deepcopy(cell)
    record["state"] = {
        organ: dict(sorted(items.items())) for organ, items in sorted(state.items())
    }
    record["counts"] = {
        "events": len(record["events"]),
        "writes": sum(event["kind"] == "state_write" for event in record["events"]),
        "reads": sum(event["kind"] == "state_read" for event in record["events"]),
        "writer_processes": sum(r["kind"] == "writer" for r in record.get("process_receipts", [])),
        "reader_processes": sum(r["kind"] == "reader" for r in record.get("process_receipts", [])),
    }
    record["trace_sha256"] = _sha(canonical_bytes(record["events"]))
    core = {key: value for key, value in record.items() if key != "record_sha256"}
    record["record_sha256"] = _sha(canonical_bytes(core))
    return record


def _write(record: Mapping[str, Any], owner: str, key: str) -> dict[str, Any]:
    matches = [
        event for event in record["events"]
        if event["kind"] == "state_write" and event["organ"] == owner and event["state_key"] == key
    ]
    if len(matches) != 1:
        raise QualificationError(f"expected one write {owner}.{key}, found {len(matches)}")
    return matches[0]


def _sync_stdout(record: dict[str, Any], event: Mapping[str, Any]) -> None:
    matches = [r for r in record["process_receipts"] if r["output_event_id"] == event["event_id"]]
    if len(matches) != 1:
        raise QualificationError("process output does not have exactly one receipt")
    matches[0]["stdout_utf8"] = canonical_bytes(event["payload"]["value"]).decode() + "\n"


def _mutate_k(record: dict[str, Any]) -> None:
    matrix = _write(record, "BODY", "K")["payload"]["value"]["matrix"]
    matrix[0][1] += 1e-6
    matrix[1][0] += 1e-6


def _mutate_truth(record: dict[str, Any]) -> None:
    bank = _write(record, "WORLD", "correct_bank")["payload"]["value"]["patterns"]
    class_id = _write(record, "WORLD", "class.000")["payload"]["value"]["class_id"]
    site = _write(record, "WORLD", "unseen.000")["payload"]["value"]["indices"][0]
    bank[class_id][site] += 0.125


def _swap_seed_without_touching_rng(record: dict[str, Any]) -> None:
    # Preserve the old run identity so replay rejects at its envelope before it
    # can instantiate any RNG for the forged seed.
    record["root_seed"] = 0


def _mutate_body(record: dict[str, Any]) -> None:
    phases = [e for e in record["events"] if e["kind"] == "state_write" and e["organ"] == "BODY" and e["state_key"] == "phase"]
    phases[1]["payload"]["value"]["phase"][0] += 0.01


def _truth_as_coupling(record: dict[str, Any]) -> None:
    read = next(e for e in record["events"] if e["kind"] == "state_read" and e["organ"] == "RETENTION" and e["state_key"] == "BODY.K")
    read["payload"]["owner"] = "WORLD"
    read["payload"]["key"] = "correct_bank"
    record["read_grants"].append({"owner": "WORLD", "key": "correct_bank", "requester": "RETENTION", "clock": "C4"})
    record["read_grants"].sort(key=lambda item: (item["requester"], item["owner"], item["key"], item["clock"]))


def _cue_leaks_unseen(record: dict[str, Any]) -> None:
    cue = _write(record, "WORLD", "cue.000")["payload"]["value"]
    unseen = _write(record, "WORLD", "unseen.000")["payload"]["value"]["indices"]
    class_id = _write(record, "WORLD", "class.000")["payload"]["value"]["class_id"]
    bank = _write(record, "WORLD", "correct_bank")["payload"]["value"]["patterns"]
    pairs = list(zip(cue["indices"], cue["phases"]))[:-1] + [(unseen[0], bank[class_id][unseen[0]])]
    pairs.sort()
    cue["indices"] = [item[0] for item in pairs]
    cue["phases"] = [item[1] for item in pairs]


def _swap_carrier_labels(record: dict[str, Any]) -> None:
    k = _write(record, "BODY", "K")
    kw = _write(record, "BODY", "Kw")
    k["state_key"], kw["state_key"] = "Kw", "K"


def _mutate_prediction(record: dict[str, Any]) -> None:
    output = _write(record, "RETENTION", "output.000.correct_functional")
    output["payload"]["value"]["prediction"][0] += 0.125
    _sync_stdout(record, output)


def _reorder_trials(record: dict[str, Any]) -> None:
    def bounds(trial: int) -> tuple[int, int]:
        prefix = f"output.{trial:03d}."
        indices = [i for i, e in enumerate(record["events"]) if e["kind"] == "state_write" and e["state_key"].startswith(prefix)]
        return min(indices) - 3, max(indices) + 1
    a0, a1 = bounds(0)
    b0, b1 = bounds(1)
    first = record["events"][a0:a1]
    second = record["events"][b0:b1]
    record["events"][a0:b1] = second + first


def _mutate_mask(record: dict[str, Any]) -> None:
    pairs = _write(record, "RETENTION", "pair_mask")["payload"]["value"]["pairs"]
    selected = {tuple(pair) for pair in pairs}
    replacement = next((i, j) for i in range(24) for j in range(i + 1, 24) if (i, j) not in selected)
    pairs[-1] = list(replacement)
    pairs.sort()


def _scale_proposal(record: dict[str, Any]) -> None:
    event = _write(record, "RETENTION", "U")
    event["payload"]["value"]["proposal"] = [[0.5 * value for value in row] for row in event["payload"]["value"]["proposal"]]
    _sync_stdout(record, event)


def _drop_carrier_parent(record: dict[str, Any]) -> None:
    event = _write(record, "BODY", "K")
    parent = next(item for item in event["data_parents"] if item["role"] == "wrong_proposal")
    event["data_parents"].remove(parent)
    record["events"] = [item for item in record["events"] if item["event_id"] != parent["read_event_id"]]


def _short_theta(record: dict[str, Any]) -> None:
    event = _write(record, "RETENTION", "output.000.theta_snapshot")
    unseen = _write(record, "WORLD", "unseen.000")["payload"]["value"]["indices"]
    prediction = event["payload"]["value"]["prediction"]
    event["payload"]["value"]["prediction"] = [prediction[index] for index in unseen]
    _sync_stdout(record, event)


def _change_reader_stdin(record: dict[str, Any], additions: Mapping[str, Any]) -> None:
    receipt = next(item for item in record["process_receipts"] if item["kind"] == "reader")
    request = json.loads(receipt["stdin_utf8"])
    request.update(copy.deepcopy(additions))
    receipt["stdin_utf8"] = canonical_bytes(request).decode() + "\n"


def _forbidden_reader_context(record: dict[str, Any]) -> None:
    _change_reader_stdin(record, {"bank": [], "class": 0, "truth": [], "unseen_mask": [], "seed": BURNED_SEED, "prior_output": {}})


def _change_registry_after_seal(record: dict[str, Any]) -> None:
    original = _write(record, "RETENTION", "component_registry")
    changed = copy.deepcopy(original)
    changed["event_id"] = "f" * 64
    changed["payload"]["value"]["decoder_constants"]["functional_tolerance"] = 2e-10
    record["events"].insert(record["events"].index(original) + 1, changed)


def _reuse_process(record: dict[str, Any]) -> None:
    readers = [item for item in record["process_receipts"] if item["kind"] == "reader"]
    readers[1]["pid"] = readers[0]["pid"]


def _aggregate_grant(record: dict[str, Any]) -> None:
    _change_reader_stdin(record, {"aggregate_schedule": [0] * 120, "aggregate_cues": [[]] * 120})


@dataclass(frozen=True)
class Attack:
    attack_id: str
    clause: str
    description: str
    mutate: Callable[[dict[str, Any]], None]
    recompute_run_id: bool = True


RECORD_ATTACKS: tuple[Attack, ...] = (
    Attack("V14-01", "v1.4-10.1", "altered runtime K", _mutate_k),
    Attack("V14-02", "v1.4-10.2", "altered unseen truth coordinate", _mutate_truth),
    Attack("V14-03", "v1.4-10.3", "swapped root seed", _swap_seed_without_touching_rng, False),
    Attack("V14-04", "v1.4-10.4", "non-Euler BODY successor", _mutate_body),
    Attack("V14-05", "v1.4-10.5", "truth read disguised as coupling", _truth_as_coupling),
    Attack("V14-06", "v1.4-10.6", "cue exposes an unseen coordinate", _cue_leaks_unseen),
    Attack("V14-07", "v1.4-10.7", "correct/wrong carrier labels swapped", _swap_carrier_labels),
    Attack("V14-08", "v1.4-10.8", "reader prediction changed", _mutate_prediction),
    Attack("V14-09", "v1.4-10.9", "two complete reader trials reordered", _reorder_trials),
    Attack("V14-10", "v1.4-10.10", "55-pair mask changed", _mutate_mask),
    Attack("V15-01", "v1.5-8.1", "proposal scaled inside RETENTION", _scale_proposal),
    Attack("V15-02", "v1.5-8.2", "K missing one BODY proposal read", _drop_carrier_parent),
    Attack("V15-03", "v1.5-8.3", "theta output shortened by unseen mask", _short_theta),
    Attack("V15-04", "v1.5-8.4", "reader receives every forbidden context family", _forbidden_reader_context),
    Attack("V15-05", "v1.5-8.5", "component registry changed after seal", _change_registry_after_seal),
    Attack("V15-06A", "v1.5-8.6", "reader process reused", _reuse_process),
    Attack("V15-07", "v1.5-8.7", "aggregate cue and schedule granted to reader", _aggregate_grant),
)


ALLOWED_READER_IMPORTS = {"__future__", "json", "math", "sys", "typing", "numpy"}


def audit_reader_imports(source: str) -> dict[str, Any]:
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        return {"passed": False, "reason": f"reader syntax error: {error}"}
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    passed = imported == ALLOWED_READER_IMPORTS
    return {"passed": passed, "reason": "" if passed else f"reader imports {sorted(imported)}"}


_EXPECTED_RNG_CALLS = [
    ("correct_rng", "uniform"),
    ("wrong_rng", "uniform"),
    ("mask_rng", "choice"),
    ("cue_rng", "choice"),
    ("schedule_rng", "permutation"),
]


def audit_rng_call_order(source: str) -> dict[str, Any]:
    """Reject extra, missing, reordered, or wrong-sized frozen draw calls."""

    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        return {"passed": False, "reason": f"input syntax error: {error}"}
    function = next((node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "generate_inputs"), None)
    if function is None:
        return {"passed": False, "reason": "generate_inputs is absent"}
    calls: list[tuple[int, int, str, str, ast.Call]] = []
    for node in ast.walk(function):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.attr in {"uniform", "choice", "permutation", "random", "normal", "integers"}:
            calls.append((node.lineno, node.col_offset, node.func.value.id, node.func.attr, node))
    calls.sort()
    observed = [(item[2], item[3]) for item in calls]
    if observed != _EXPECTED_RNG_CALLS:
        return {"passed": False, "reason": f"RNG calls/order drifted: {observed}"}
    expected_keywords = [
        {"size": "(PATTERNS, NODES)"},
        {"size": "(PATTERNS, NODES)"},
        {"size": "MASK_PAIRS", "replace": "False", "shuffle": "True"},
        {"size": "CUE_SITES", "replace": "False", "shuffle": "True"},
        {},
    ]
    for (_, _, _, _, call), expected in zip(calls, expected_keywords):
        actual = {keyword.arg: ast.unparse(keyword.value) for keyword in call.keywords}
        for key, value in expected.items():
            if actual.get(key) != value:
                return {"passed": False, "reason": f"RNG keyword drift: {key}={actual.get(key)}"}
    # Dtype obligations are frozen at their named materializations.
    text = ast.unparse(function)
    required = (
        "correct_bank = np.ascontiguousarray",
        "wrong_bank = np.ascontiguousarray",
        "mask_indices = np.ascontiguousarray",
        "schedule = np.ascontiguousarray",
        "dtype=np.float64",
        "dtype=np.int64",
    )
    if any(token not in text for token in required):
        return {"passed": False, "reason": "RNG materialization/dtype contract drifted"}
    return {"passed": True, "reason": ""}


def _bound_source(manifest: Mapping[str, Any], source_id: str) -> str:
    binding = manifest["sources"][source_id]
    path = ROOT / binding["path"]
    raw = path.read_bytes()
    if len(raw) != binding["bytes"] or _sha(raw) != binding["sha256"]:
        raise QualificationError(f"{source_id} bytes do not match the manifest")
    return raw.decode("utf-8")


def _static_attacks(manifest: Mapping[str, Any]) -> list[dict[str, Any]]:
    reader = _bound_source(manifest, "retention_reader")
    inputs = _bound_source(manifest, "retention_inputs")
    reader_control = audit_reader_imports(reader)
    rng_control = audit_rng_call_order(inputs)
    forbidden = audit_reader_imports(reader + "\nimport retention_writer\n")
    changed = inputs.replace("size=CUE_SITES, replace=False, shuffle=True", "size=CUE_SITES + 1, replace=False, shuffle=True", 1)
    rng_attack = audit_rng_call_order(changed)
    return [
        {
            "attack_id": "V15-06B",
            "clause": "v1.5-8.6",
            "description": "reader imports forbidden writer module",
            "structural_preflight": "not_applicable_static_source_attack",
            "control_passed": reader_control["passed"],
            "mutant_rejected": not forbidden["passed"],
            "passed": reader_control["passed"] and not forbidden["passed"],
            "control_source_bytes": len(reader.encode("utf-8")),
            "control_source_sha256": _sha(reader.encode("utf-8")),
            "mutated_source_bytes": len((reader + "\nimport retention_writer\n").encode("utf-8")),
            "mutated_source_sha256": _sha((reader + "\nimport retention_writer\n").encode("utf-8")),
            "detail": forbidden,
        },
        {
            "attack_id": "V15-08",
            "clause": "v1.5-8.8",
            "description": "RNG draw size/order/dtype static mutation",
            "structural_preflight": "not_applicable_static_source_attack",
            "control_passed": rng_control["passed"],
            "mutant_rejected": not rng_attack["passed"],
            "passed": rng_control["passed"] and not rng_attack["passed"],
            "control_source_bytes": len(inputs.encode("utf-8")),
            "control_source_sha256": _sha(inputs.encode("utf-8")),
            "mutated_source_bytes": len(changed.encode("utf-8")),
            "mutated_source_sha256": _sha(changed.encode("utf-8")),
            "detail": rng_attack,
        },
    ]


def qualify(record_path: Path, manifest_path: Path, *, require_committed_manifest: bool = True) -> dict[str, Any]:
    raw = record_path.read_bytes()
    record = _strict_object(raw, "record")
    manifest = _strict_object(manifest_path.read_bytes(), "manifest")
    if record.get("root_seed") != BURNED_SEED:
        raise QualificationError("qualification accepts burned seed 1729 only")
    walker = _load_walker()
    control_structure = coordinator_structural_verdict(record)
    control_replay = two_stage_replay(record, manifest_path, require_committed_manifest=require_committed_manifest)
    control_walker = walker.inspect_bytes(raw)
    control_passed = control_structure["passed"] and control_replay["accepted"] and control_walker["passed"]
    if not control_passed:
        raise QualificationError("unmodified control did not pass all three validators")

    attacks: list[dict[str, Any]] = []
    for spec in RECORD_ATTACKS:
        mutant = copy.deepcopy(record)
        spec.mutate(mutant)
        reseal_record(mutant, recompute_run_id=spec.recompute_run_id)
        mutant_raw = canonical_bytes(mutant) + b"\n"
        structural = coordinator_structural_verdict(mutant)
        replay = two_stage_replay(mutant, manifest_path, require_committed_manifest=require_committed_manifest)
        walked = walker.inspect_bytes(canonical_bytes(mutant) + b"\n")
        rejected = (not replay["accepted"]) or (not walked["passed"])
        # v1.4 explicitly requires this prepass.  We require it for every record
        # mutant, which is stronger and catches weak attack construction.
        passed = structural["passed"] and rejected
        attacks.append(
            {
                "attack_id": spec.attack_id,
                "clause": spec.clause,
                "description": spec.description,
                "mutant_bytes": len(mutant_raw),
                "mutant_sha256": _sha(mutant_raw),
                "mutant_record_sha256": mutant["record_sha256"],
                "structural_preflight": structural,
                "replay": replay,
                "walker": walked,
                "passed": passed,
            }
        )
    attacks.extend(_static_attacks(manifest))
    passed = control_passed and len(attacks) == 19 and all(item["passed"] for item in attacks)
    attack_inventory = [
        {
            "attack_id": item["attack_id"],
            "clause": item["clause"],
            "passed": item["passed"],
            "detail_sha256": _sha(canonical_bytes(item)),
        }
        for item in attacks
    ]
    return {
        "qualification_id": QUALIFICATION_ID,
        "passed": passed,
        "burned_seed": BURNED_SEED,
        "scoring_seed_execution_count": 0,
        "record_bytes": len(raw),
        "record_file_sha256": _sha(raw),
        "record_sha256": record["record_sha256"],
        "control": {
            "passed": control_passed,
            "coordinator_structural": control_structure,
            "independent_replay": control_replay,
            "independent_walker": control_walker,
        },
        "mandatory_clause_count": 18,
        "executed_attack_count": len(attacks),
        "attack_inventory": attack_inventory,
        "attack_inventory_sha256": _sha(canonical_bytes(attack_inventory)),
        "control_sha256": _sha(canonical_bytes({
            "coordinator_structural": control_structure,
            "independent_replay": control_replay,
            "independent_walker": control_walker,
        })),
        "attacks": attacks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--evidence-output", type=Path)
    parser.add_argument("--fixture-gzip-output", type=Path)
    parser.add_argument("--allow-uncommitted-fixture-manifest", action="store_true")
    args = parser.parse_args(argv)
    try:
        verdict = qualify(args.record, args.manifest, require_committed_manifest=not args.allow_uncommitted_fixture_manifest)
    except (OSError, QualificationError) as error:
        verdict = {"qualification_id": QUALIFICATION_ID, "passed": False, "reason": str(error)}
    if verdict.get("passed") is True:
        for path, raw in (
            (
                args.evidence_output,
                canonical_bytes(verdict) + b"\n",
            ),
            (
                args.fixture_gzip_output,
                gzip.compress(args.record.read_bytes(), compresslevel=9, mtime=0),
            ),
        ):
            if path is None:
                continue
            descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
            with os.fdopen(descriptor, "wb") as handle:
                handle.write(raw)
                handle.flush()
                os.fsync(handle.fileno())
    print(json.dumps(verdict, allow_nan=False, indent=2, sort_keys=True))
    return 0 if verdict["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
