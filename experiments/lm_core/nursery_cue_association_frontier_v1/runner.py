#!/usr/bin/env python3
"""Run the frozen governed cue-association plasticity frontier assay."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import signal
import stat
import subprocess
import sys
import time
from typing import Any, Mapping, Sequence

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_frontier_v1 import model


INTERNAL_TIMEOUT_SECONDS = 480
OUTPUT_LIMIT_BYTES = 5_000_000
OUTPUT_FILES = (
    "result.json",
    "EXPERIMENT_JOURNAL.md",
    "output-manifest.json",
    "COMPLETE.json",
)
CLAIM_SCHEMA = "nursery-cue-association-frontier-v1-execution-claim-v1"
RESULT_SCHEMA = "nursery-cue-association-frontier-v1-result-v1"
OUTPUT_MANIFEST_SCHEMA = "nursery-cue-association-frontier-v1-output-manifest-v1"
COMPLETE_SCHEMA = "nursery-cue-association-frontier-v1-complete-v1"
JOURNAL_TITLE = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1"
VALIDATION_PASS_TOKEN = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_RESULT_PASS"
GOVERNED_OUTPUT = Path(
    "experiments/lm_core/results/nursery_cue_association_frontier_v1/governed-v1"
)
GOVERNED_CLAIM = Path(
    "experiments/lm_core/execution_leases/nursery_cue_association_frontier_v1/governed-v1.json"
)
PREREG_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_frontier_v1/scientific_preregistration.json"
)
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_DESIGN_2026-08-26.md"
)
HYPOTHESIS_RELATIVE = Path("experiments/lm_core/hypotheses/LMHYP-0035.json")
THEORY_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_frontier_v1/"
    "NURSERY_ATTRACTOR_VS_CUE_ASSOCIATION_PLASTICITY_2026-08-26.md"
)
FAILED_RUN_SCAR_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_frontier_v1/"
    "FAILED_RUN_CUSTODY_AND_LEASE_REPAIR_2026-08-26.md"
)
FORMAL_RELATIVE = Path("Foundation/Rung0_Substrate/CueWithdrawalRecall.lean")
V2_MODEL_RELATIVE = Path("experiments/lm_core/nursery_multiwell_append_recall_v2/model.py")
V2_RESULT_RELATIVE = Path(
    "experiments/lm_core/results/nursery_multiwell_append_recall_v2/governed-v2/result.json"
)
V2_RESULT_REVIEW_RELATIVE = Path(
    "experiments/lm_core/reconciliation/v2_receipts/"
    "lmw2-0f845171e9ed11b4153ac7a9d373ae79/"
    "NURSERY_MULTIWELL_APPEND_RECALL_V2_RESULT_REVIEW_2026-08-26.md"
)
SOURCE_PATHS = (
    HYPOTHESIS_RELATIVE.as_posix(),
    DESIGN_RELATIVE.as_posix(),
    THEORY_RELATIVE.as_posix(),
    FAILED_RUN_SCAR_RELATIVE.as_posix(),
    "experiments/lm_core/nursery_cue_association_frontier_v1/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/validate_results.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/source_contract_check.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/scientific_preregistration.json",
    "experiments/lm_core/nursery_cue_association_frontier_v1/requirements-science.lock",
    "experiments/lm_core/nursery_cue_association_frontier_v1/README.md",
    "experiments/lm_core/nursery_cue_association_frontier_v1/tests/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/tests/test_cue_association_frontier.py",
    V2_MODEL_RELATIVE.as_posix(),
    FORMAL_RELATIVE.as_posix(),
    V2_RESULT_RELATIVE.as_posix(),
    V2_RESULT_REVIEW_RELATIVE.as_posix(),
)


@dataclass(frozen=True)
class ProtocolRuntimeBinding:
    """Identity/custody shell around the frozen cue-association mechanics."""

    model_module: Any
    governed_output: Path
    governed_claim: Path
    prereg_relative: Path
    design_relative: Path
    source_paths: tuple[str, ...]
    claim_schema: str
    result_schema: str
    output_manifest_schema: str
    complete_schema: str
    journal_title: str
    validation_pass_token: str


V1_RUNTIME_BINDING = ProtocolRuntimeBinding(
    model_module=model,
    governed_output=GOVERNED_OUTPUT,
    governed_claim=GOVERNED_CLAIM,
    prereg_relative=PREREG_RELATIVE,
    design_relative=DESIGN_RELATIVE,
    source_paths=SOURCE_PATHS,
    claim_schema=CLAIM_SCHEMA,
    result_schema=RESULT_SCHEMA,
    output_manifest_schema=OUTPUT_MANIFEST_SCHEMA,
    complete_schema=COMPLETE_SCHEMA,
    journal_title=JOURNAL_TITLE,
    validation_pass_token=VALIDATION_PASS_TOKEN,
)


@contextmanager
def use_runtime_binding(binding: ProtocolRuntimeBinding):
    """Temporarily bind one versioned envelope; mechanics functions stay shared."""

    replacements = {
        "model": binding.model_module,
        "GOVERNED_OUTPUT": binding.governed_output,
        "GOVERNED_CLAIM": binding.governed_claim,
        "PREREG_RELATIVE": binding.prereg_relative,
        "DESIGN_RELATIVE": binding.design_relative,
        "SOURCE_PATHS": binding.source_paths,
        "CLAIM_SCHEMA": binding.claim_schema,
        "RESULT_SCHEMA": binding.result_schema,
        "OUTPUT_MANIFEST_SCHEMA": binding.output_manifest_schema,
        "COMPLETE_SCHEMA": binding.complete_schema,
        "JOURNAL_TITLE": binding.journal_title,
        "VALIDATION_PASS_TOKEN": binding.validation_pass_token,
    }
    previous = {name: globals()[name] for name in replacements}
    globals().update(replacements)
    try:
        yield
    finally:
        globals().update(previous)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def load_json(path: Path, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise model.AssociationError(f"cannot read {label}: {exc}") from exc
    model.require(isinstance(value, dict), f"{label} is not an object")
    return value


def source_manifest() -> dict[str, str]:
    result: dict[str, str] = {}
    for relative in SOURCE_PATHS:
        path = ROOT / relative
        model.require(path.is_file(), f"reviewed source path absent: {relative}")
        result[relative] = sha256_file(path)
    return result


def _write_closed(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    try:
        with os.fdopen(descriptor, "wb", closefd=True) as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        try:
            path.unlink()
        except FileNotFoundError:
            pass
        raise


def write_closed_json(path: Path, value: Any) -> bytes:
    raw = model.stable_json_bytes(value)
    _write_closed(path, raw)
    return raw


def write_governed_claim(
    claim_path: Path,
    activity: Mapping[str, Any],
    *,
    preregistration_sha256: str,
) -> dict[str, Any]:
    spec = activity.get("spec")
    model.require(isinstance(spec, Mapping), "active scientific WorkSpec is malformed")
    work_id = spec.get("work_id")
    work_spec_sha256 = spec.get("object_sha256")
    model.require(
        isinstance(work_id, str)
        and work_id.startswith("lmw2-")
        and len(work_id) == 37
        and all(character in "0123456789abcdef" for character in work_id[5:]),
        "active scientific Work identity drift",
    )
    model.require(
        isinstance(work_spec_sha256, str)
        and len(work_spec_sha256) == 64
        and all(character in "0123456789abcdef" for character in work_spec_sha256),
        "active scientific WorkSpec identity drift",
    )
    model.require(
        len(preregistration_sha256) == 64
        and all(character in "0123456789abcdef" for character in preregistration_sha256),
        "scientific preregistration digest drift",
    )
    model.require(
        not claim_path.exists() and not claim_path.is_symlink(),
        "lease claim already exists",
    )
    claim = {
        "credit": False,
        "experiment_id": model.EXPERIMENT_ID,
        "output_directory": GOVERNED_OUTPUT.as_posix(),
        "preregistration_sha256": preregistration_sha256,
        "protocol_evidence_id": model.PROTOCOL_ID,
        "schema": CLAIM_SCHEMA,
        "work_id": work_id,
        "work_spec_sha256": work_spec_sha256,
    }
    write_closed_json(claim_path, claim)
    _sealed_artifact(claim_path, GOVERNED_CLAIM.as_posix())
    return claim


def _sealed_artifact(path: Path, relative: str) -> dict[str, Any]:
    info = path.stat(follow_symlinks=False)
    model.require(stat.S_ISREG(info.st_mode), f"output is not regular: {relative}")
    model.require(info.st_nlink == 1, f"output is linked: {relative}")
    model.require(info.st_mode & 0o222 == 0, f"output is writable: {relative}")
    return {"bytes": info.st_size, "path": relative, "sha256": sha256_file(path)}


def _activity_work(activity: Mapping[str, Any]) -> dict[str, Any]:
    active = activity.get("active")
    model.require(isinstance(active, list), "Foundation activity projection is malformed")
    matches: list[dict[str, Any]] = []
    for row in active:
        if not isinstance(row, dict):
            continue
        work_id = row.get("work_id")
        object_sha = row.get("object_sha256")
        if not isinstance(work_id, str) or not isinstance(object_sha, str):
            continue
        path = ROOT / f"program/living_mind/work_objects/{work_id}/work_spec/{object_sha}.json"
        if not path.is_file():
            continue
        spec = load_json(path, "active cue-association WorkSpec")
        if spec.get("question", {}).get("protocol_evidence_id") == model.PROTOCOL_ID:
            matches.append({**row, "spec": spec})
    model.require(len(matches) == 1, "exactly one active cue-association scientific Work is required")
    selected = matches[0]
    model.require(
        selected.get("actor") == "foundation-ci",
        "governed scientific execution requires packet-assigned executor custody",
    )
    commands = selected["spec"].get("exact_commands")
    model.require(
        isinstance(commands, list)
        and len(commands) == 1
        and isinstance(commands[0], dict)
        and commands[0].get("command_id") == model.COMMAND_ID,
        "governed scientific command identity drift",
    )
    return selected


def require_governed_executor_custody() -> dict[str, Any]:
    result = subprocess.run(
        [str(ROOT / "foundationctl"), "lm-work-activity-list"],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        timeout=120,
    )
    model.require(result.returncode == 0, "Foundation activity projection failed")
    try:
        activity = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise model.AssociationError("Foundation activity projection is not JSON") from exc
    return _activity_work(activity)


def _append_envelope(
    rows: list[np.ndarray], masks: list[np.ndarray], kinds: list[bool], carrier: model.Carrier
) -> None:
    row, mask, kind = model.padded_carrier(carrier)
    rows.append(row)
    masks.append(mask)
    kinds.append(kind)


def _base_batch(
    initial: Sequence[np.ndarray],
    carriers: Sequence[model.Carrier],
    *,
    duration: float,
    deadline: float,
) -> np.ndarray:
    model.require(bool(initial) and len(initial) == len(carriers), "base batch census drift")
    rows: list[np.ndarray] = []
    active: list[np.ndarray] = []
    additive: list[bool] = []
    for carrier in carriers:
        _append_envelope(rows, active, additive, carrier)
    return model.v2.evolve_rk4_batched_carriers(
        np.stack(initial),
        np.stack(rows),
        np.stack(active),
        np.asarray(additive, dtype=bool),
        duration=duration,
        dt=model.DT,
        deadline=deadline,
    )


def _association_batch(
    initial: Sequence[np.ndarray],
    carriers: Sequence[model.Carrier],
    associations: Sequence[np.ndarray],
    cue_targets: Sequence[np.ndarray],
    cue_strengths: Sequence[float],
    source_masks: Sequence[Sequence[bool]],
    association_strengths: Sequence[float],
    *,
    duration: float,
    deadline: float,
) -> np.ndarray:
    count = len(initial)
    model.require(
        count > 0
        and all(
            len(rows) == count
            for rows in (
                carriers,
                associations,
                cue_targets,
                cue_strengths,
                source_masks,
                association_strengths,
            )
        ),
        "association pulse census drift",
    )
    rows: list[np.ndarray] = []
    active: list[np.ndarray] = []
    additive: list[bool] = []
    for carrier in carriers:
        _append_envelope(rows, active, additive, carrier)
    return model.evolve_association_rk4_batched(
        np.stack(initial),
        np.stack(rows),
        np.stack(active),
        np.asarray(additive, dtype=bool),
        np.stack(associations),
        duration=duration,
        cue_targets=np.stack(cue_targets),
        cue_strengths=np.asarray(cue_strengths, dtype=float),
        source_masks=np.asarray(source_masks, dtype=float),
        association_strengths=np.asarray(association_strengths, dtype=float),
        deadline=deadline,
    )


def _trials(seed: int) -> list[dict[str, Any]]:
    result = [
        {
            "checksum_only": True,
            "distractor": model.P1_SENTINEL,
            "perturbation": model.pair_perturbation(seed, 1, model.P1_SENTINEL),
            "prefix": 1,
            "target": 1,
        }
    ]
    for prefix in model.FRONTIER_PREFIXES:
        for target, distractor in model.pair_addresses(prefix):
            result.append(
                {
                    "checksum_only": False,
                    "distractor": distractor,
                    "perturbation": model.pair_perturbation(seed, target, distractor),
                    "prefix": prefix,
                    "target": target,
                }
            )
    return result


PULSE_ARMS = (
    "target_specific_oracle",
    "learned_correct",
    "untrained_correct",
    "learned_wrong",
    "learned_no_cue",
    "learned_half_strength",
    "learned_dropout",
)


def run_unit(
    seed: int,
    associations_by_prefix: Mapping[int, np.ndarray],
    *,
    pulse_duration: float,
    release_duration: float,
    direct_duration: float,
    direct_replicates: int,
    deadline: float,
    unit_index: int,
) -> dict[str, Any]:
    trials = _trials(seed)
    records: dict[tuple[int, int, int], dict[str, Any]] = {}

    pulse_initial: list[np.ndarray] = []
    pulse_carriers: list[model.Carrier] = []
    pulse_associations: list[np.ndarray] = []
    pulse_targets: list[np.ndarray] = []
    pulse_strengths: list[float] = []
    pulse_masks: list[Sequence[bool]] = []
    pulse_association_strengths: list[float] = []
    pulse_meta: list[tuple[tuple[int, int, int], str]] = []

    all_sources = (True,) * model.N_SOURCE
    zero = model.zero_association()
    for trial in trials:
        prefix = int(trial["prefix"])
        target = int(trial["target"])
        distractor = int(trial["distractor"])
        perturbation = np.asarray(trial["perturbation"], dtype=np.float64)
        key = (prefix, target, distractor)
        shared = model.shared_carrier(prefix)
        learned = associations_by_prefix[prefix]
        mixed = model.cue_initial_state(target, distractor, perturbation)
        records[key] = {
            "arms": {},
            "checksum_only": bool(trial["checksum_only"]),
            "mixed_initial_sha256": model.digest_float64(mixed),
            "perturbation_sha256": model.digest_float64(perturbation),
            "shared_carrier_sha256": shared.bank.digest(),
            "trained_association_sha256": model.association_digest(learned),
        }
        arm_specs = (
            (
                "target_specific_oracle",
                model.target_oracle_carrier(target),
                zero,
                target,
                model.CUE_STRENGTH,
                all_sources,
                0.0,
            ),
            (
                "learned_correct",
                shared,
                learned,
                target,
                model.CUE_STRENGTH,
                all_sources,
                model.ASSOCIATION_DRIVE_STRENGTH,
            ),
            (
                "untrained_correct",
                shared,
                zero,
                target,
                model.CUE_STRENGTH,
                all_sources,
                model.ASSOCIATION_DRIVE_STRENGTH,
            ),
            (
                "learned_wrong",
                shared,
                learned,
                distractor,
                model.CUE_STRENGTH,
                all_sources,
                model.ASSOCIATION_DRIVE_STRENGTH,
            ),
            (
                "learned_no_cue",
                shared,
                learned,
                target,
                0.0,
                all_sources,
                model.ASSOCIATION_DRIVE_STRENGTH,
            ),
            (
                "learned_half_strength",
                shared,
                learned,
                target,
                model.HALF_CUE_STRENGTH,
                all_sources,
                model.ASSOCIATION_DRIVE_STRENGTH,
            ),
            (
                "learned_dropout",
                shared,
                learned,
                target,
                model.CUE_STRENGTH,
                model.DROPOUT_SOURCE_MASK,
                model.ASSOCIATION_DRIVE_STRENGTH,
            ),
        )
        for arm, carrier, association, cue_address, strength, mask, association_strength in arm_specs:
            pulse_initial.append(mixed)
            pulse_carriers.append(carrier)
            pulse_associations.append(association)
            pulse_targets.append(model.harmonic_state(cue_address))
            pulse_strengths.append(strength)
            pulse_masks.append(mask)
            pulse_association_strengths.append(association_strength)
            pulse_meta.append((key, arm))

    pulse_terminal = _association_batch(
        pulse_initial,
        pulse_carriers,
        pulse_associations,
        pulse_targets,
        pulse_strengths,
        pulse_masks,
        pulse_association_strengths,
        duration=pulse_duration,
        deadline=deadline,
    )
    release_carriers = [model.shared_carrier(key[0]) for key, _arm in pulse_meta]
    release_terminal = _base_batch(
        list(pulse_terminal),
        release_carriers,
        duration=release_duration,
        deadline=deadline,
    )
    for (key, arm), cue_state, release_state in zip(
        pulse_meta, pulse_terminal, release_terminal, strict=True
    ):
        prefix, target, _ = key
        records[key]["arms"][arm] = {
            "cue_end": model.endpoint_receipt(cue_state, prefix, target),
            "release_end": model.endpoint_receipt(release_state, prefix, target),
        }

    direct_initial: list[np.ndarray] = []
    direct_carriers: list[model.Carrier] = []
    direct_meta: list[tuple[int, int, slice, np.ndarray]] = []
    cursor = 0
    for prefix in model.ALL_PREFIXES:
        carrier = model.shared_carrier(prefix)
        for target in model.prefix_addresses(prefix):
            perturbations = model.direct_perturbations(seed, target, direct_replicates)
            initial = model.wrap(model.harmonic_state(target)[None, :] + perturbations)
            direct_initial.extend(initial)
            direct_carriers.extend([carrier] * direct_replicates)
            direct_meta.append(
                (prefix, target, slice(cursor, cursor + direct_replicates), perturbations)
            )
            cursor += direct_replicates
    direct_terminal = _base_batch(
        direct_initial,
        direct_carriers,
        duration=direct_duration,
        deadline=deadline,
    )
    direct_by_prefix: dict[int, dict[int, dict[str, Any]]] = {
        prefix: {} for prefix in model.ALL_PREFIXES
    }
    initial_array = np.stack(direct_initial)
    for prefix, target, row_slice, perturbations in direct_meta:
        summary = model.direct_summary(
            initial_array[row_slice], direct_terminal[row_slice], prefix, target
        )
        summary["perturbation_sha256"] = model.digest_float64(perturbations)
        direct_by_prefix[prefix][target] = summary

    prefixes: dict[str, Any] = {}
    for prefix in model.ALL_PREFIXES:
        targets: dict[str, Any] = {}
        for target in model.prefix_addresses(prefix):
            matching = [
                (key, row)
                for key, row in records.items()
                if key[0] == prefix and key[1] == target
            ]
            if not matching:
                continue
            distractors = {str(key[2]): row for key, row in matching}

            def receipts(arm: str, endpoint: str) -> list[dict[str, Any]]:
                return [row["arms"][arm][endpoint] for _key, row in matching]

            no_cue = receipts("learned_no_cue", "cue_end")
            untrained = receipts("untrained_correct", "cue_end")
            summary = {
                "direct": direct_by_prefix[prefix][target],
                "learned": model.transport_summary(
                    receipts("learned_correct", "cue_end"),
                    receipts("learned_correct", "release_end"),
                    no_cue,
                    untrained,
                ),
                "learned_dropout": model.transport_summary(
                    receipts("learned_dropout", "cue_end"),
                    receipts("learned_dropout", "release_end"),
                    no_cue,
                    untrained,
                ),
                "learned_half_strength": model.transport_summary(
                    receipts("learned_half_strength", "cue_end"),
                    receipts("learned_half_strength", "release_end"),
                    no_cue,
                    untrained,
                ),
                "oracle": model.transport_summary(
                    receipts("target_specific_oracle", "cue_end"),
                    receipts("target_specific_oracle", "release_end"),
                    no_cue,
                    None,
                ),
                "untrained": model.transport_summary(
                    untrained,
                    receipts("untrained_correct", "release_end"),
                    no_cue,
                    None,
                ),
                "wrong_cue": model.wrong_cue_summary(
                    receipts("learned_wrong", "release_end")
                ),
            }
            targets[str(target)] = {"distractors": distractors, "summary": summary}

        prefix_summary = {
            "checksum_only": prefix == 1,
            "direct_passed": all(row["summary"]["direct"]["passed"] for row in targets.values()),
            "learned_dropout_retained_passed": all(
                row["summary"]["learned_dropout"]["retained_entry_passed"]
                for row in targets.values()
            ),
            "learned_entry_passed": all(
                row["summary"]["learned"]["entry_passed"] for row in targets.values()
            ),
            "learned_half_strength_retained_passed": all(
                row["summary"]["learned_half_strength"]["retained_entry_passed"]
                for row in targets.values()
            ),
            "learned_retained_entry_passed": all(
                row["summary"]["learned"]["retained_entry_passed"]
                for row in targets.values()
            ),
            "oracle_entry_passed": all(
                row["summary"]["oracle"]["entry_passed"] for row in targets.values()
            ),
            "oracle_retention_passed": all(
                row["summary"]["oracle"]["retained_entry_passed"]
                for row in targets.values()
            ),
            "untrained_retained_passed": all(
                row["summary"]["untrained"]["retained_entry_passed"]
                for row in targets.values()
            ),
            "wrong_cue_passed": all(
                row["summary"]["wrong_cue"]["passed"] for row in targets.values()
            ),
        }
        prefixes[str(prefix)] = {
            "addresses": list(model.prefix_addresses(prefix)),
            "carrier_sha256": model.shared_carrier(prefix).bank.digest(),
            "summary": prefix_summary,
            "targets": targets,
        }

    entry = [
        prefixes[str(prefix)]["summary"]["learned_entry_passed"]
        for prefix in model.FRONTIER_PREFIXES
    ]
    retained = [
        prefixes[str(prefix)]["summary"]["learned_retained_entry_passed"]
        for prefix in model.FRONTIER_PREFIXES
    ]
    controls = {
        "direct_passed": all(
            prefixes[str(prefix)]["summary"]["direct_passed"]
            for prefix in model.ALL_PREFIXES
        ),
        "oracle_entry_passed": all(
            prefixes[str(prefix)]["summary"]["oracle_entry_passed"]
            for prefix in model.FRONTIER_PREFIXES
        ),
        "oracle_retention_passed": all(
            prefixes[str(prefix)]["summary"]["oracle_retention_passed"]
            for prefix in model.FRONTIER_PREFIXES
        ),
        "wrong_cue_passed": all(
            prefixes[str(prefix)]["summary"]["wrong_cue_passed"]
            for prefix in model.FRONTIER_PREFIXES
        ),
    }
    degraded = {
        "dropout_retained_pass": [
            prefixes[str(prefix)]["summary"]["learned_dropout_retained_passed"]
            for prefix in model.FRONTIER_PREFIXES
        ],
        "half_strength_retained_pass": [
            prefixes[str(prefix)]["summary"]["learned_half_strength_retained_passed"]
            for prefix in model.FRONTIER_PREFIXES
        ],
    }
    return {
        "controls": controls,
        "degraded_cue": degraded,
        "entry_pass": entry,
        "prefixes": prefixes,
        "retained_entry_pass": retained,
        "seed_commitment_sha256": model.seed_commitment(str(seed)),
        "unit_index": unit_index,
    }


def _aggregate(units: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    model.require(bool(units), "empty unit census")
    controls = {
        key: all(bool(unit["controls"][key]) for unit in units)
        for key in (
            "direct_passed",
            "oracle_entry_passed",
            "oracle_retention_passed",
            "wrong_cue_passed",
        )
    }
    entry = [all(bool(unit["entry_pass"][index]) for unit in units) for index in range(4)]
    retained = [
        all(bool(unit["retained_entry_pass"][index]) for unit in units)
        for index in range(4)
    ]
    degraded = {
        key: [
            all(bool(unit["degraded_cue"][key][index]) for unit in units)
            for index in range(4)
        ]
        for key in ("dropout_retained_pass", "half_strength_retained_pass")
    }
    token = model.classify_terminal(
        direct_passed=controls["direct_passed"],
        oracle_entry_passed=controls["oracle_entry_passed"],
        oracle_retention_passed=controls["oracle_retention_passed"],
        wrong_cue_passed=controls["wrong_cue_passed"],
        entry_pass=entry,
        retained_entry_pass=retained,
    )
    return {
        "controls": controls,
        "degraded_cue": degraded,
        "entry_pass": entry,
        "retained_entry_pass": retained,
        "terminal_token": token,
    }


def build_result(
    seed_values: Sequence[int],
    *,
    governed: bool,
    pulse_duration: float,
    release_duration: float,
    direct_duration: float,
    direct_replicates: int,
    deadline: float,
    activity: Mapping[str, Any] | None,
    prereg: Mapping[str, Any],
) -> dict[str, Any]:
    associations: dict[int, np.ndarray] = {}
    training_receipts: dict[str, Any] = {}
    for prefix in model.ALL_PREFIXES:
        association, receipt = model.train_association(prefix, deadline=deadline)
        associations[prefix] = association
        training_receipts[str(prefix)] = receipt
    units = [
        run_unit(
            seed,
            associations,
            pulse_duration=pulse_duration,
            release_duration=release_duration,
            direct_duration=direct_duration,
            direct_replicates=direct_replicates,
            deadline=deadline,
            unit_index=index,
        )
        for index, seed in enumerate(seed_values)
    ]
    summary = _aggregate(units)
    structural = model.validate_structural_census()
    return {
        "claim_ceiling": prereg["claim_ceiling"],
        "command_id": model.COMMAND_ID,
        "configuration": {
            "association_drive_strength": model.ASSOCIATION_DRIVE_STRENGTH,
            "cue_strength": model.CUE_STRENGTH,
            "direct_duration": direct_duration,
            "direct_perturbation_rms": model.DIRECT_PERTURBATION_RMS,
            "direct_replicates": direct_replicates,
            "dropout_source_mask": list(model.DROPOUT_SOURCE_MASK),
            "frontier_prefixes": list(model.FRONTIER_PREFIXES),
            "half_cue_strength": model.HALF_CUE_STRENGTH,
            "master_seed_text": list(model.SCIENTIFIC_SEED_TEXT) if governed else [str(model.SYNTHETIC_SEED)],
            "pair_perturbation_rms": model.PAIR_PERTURBATION_RMS,
            "prefixes": list(model.ALL_PREFIXES),
            "pulse_duration": pulse_duration,
            "release_duration": release_duration,
            "rk4_dt": model.DT,
            "training_stage_duration": model.TRAIN_STAGE_DURATION,
            "training_target_clamp_schedule": list(model.TRAIN_TARGET_CLAMP_SCHEDULE),
            "unit_count": len(units),
        },
        "custody": {
            "design_sha256": sha256_file(ROOT / DESIGN_RELATIVE),
            "formal_cue_receipt_sha256": sha256_file(ROOT / FORMAL_RELATIVE),
            "hypothesis_sha256": sha256_file(ROOT / HYPOTHESIS_RELATIVE),
            "preregistration_sha256": sha256_file(ROOT / PREREG_RELATIVE),
            "source_manifest": source_manifest(),
            "theory_sha256": sha256_file(ROOT / THEORY_RELATIVE),
            "v2_model_sha256": sha256_file(ROOT / V2_MODEL_RELATIVE),
            "v2_result_review_sha256": sha256_file(ROOT / V2_RESULT_REVIEW_RELATIVE),
            "v2_result_sha256": sha256_file(ROOT / V2_RESULT_RELATIVE),
            "work_id": activity["spec"]["work_id"] if activity is not None else None,
            "work_spec_sha256": activity["spec"]["object_sha256"] if activity is not None else None,
        },
        "experiment_id": model.EXPERIMENT_ID,
        "governed": governed,
        "protocol_id": model.PROTOCOL_ID,
        "schema": RESULT_SCHEMA,
        "scientific_credit": False,
        "source_guards": {
            "graph": model.graph_census(),
            "structural_census_sha256": model.sha256_bytes(model.stable_json_bytes(structural)),
            "v2_carrier_mechanics_imported_directly": True,
        },
        "status": "scientific_execution_complete" if governed else "synthetic_source_check",
        "summary": summary,
        "training": training_receipts,
        "units": units,
    }


def _journal(result: Mapping[str, Any], elapsed: float) -> bytes:
    return (
        f"# {JOURNAL_TITLE} experiment journal\n\n"
        f"- Terminal: `{result['summary']['terminal_token']}`\n"
        f"- Scientific credit at execution: `{str(result['scientific_credit']).lower()}`\n"
        f"- Units completed: `{len(result['units'])}`\n"
        f"- Runtime: `{elapsed:.6f}` seconds\n"
        "- Bulk states retained: `false`\n\n"
        "The machine result separates direct basin return, target-conditioned oracle entry, and "
        "a learned cue-association pathway. It records exact interference and degraded-cue outcomes. "
        "No state or trajectory was retained. Fresh result Review and a distinct Decision are required.\n"
    ).encode("utf-8")


def write_corpus(out: Path, result: Mapping[str, Any], *, elapsed: float) -> None:
    model.require(not out.exists(), "output directory already exists")
    out.mkdir(parents=True)
    result_raw = write_closed_json(out / "result.json", result)
    _write_closed(out / "EXPERIMENT_JOURNAL.md", _journal(result, elapsed))
    covered = [
        _sealed_artifact(out / "EXPERIMENT_JOURNAL.md", "EXPERIMENT_JOURNAL.md"),
        _sealed_artifact(out / "result.json", "result.json"),
    ]
    covered.sort(key=lambda row: row["path"])
    manifest_raw = write_closed_json(
        out / "output-manifest.json",
        {
            "covered_bytes": sum(row["bytes"] for row in covered),
            "credit": False,
            "exclusions": ["output-manifest.json", "COMPLETE.json"],
            "file_count": len(covered),
            "files": covered,
            "result_path": "result.json",
            "result_sha256": model.sha256_bytes(result_raw),
            "schema": OUTPUT_MANIFEST_SCHEMA,
        },
    )
    write_closed_json(
        out / "COMPLETE.json",
        {
            "credit": False,
            "output_manifest_sha256": model.sha256_bytes(manifest_raw),
            "result_sha256": model.sha256_bytes(result_raw),
            "schema": COMPLETE_SCHEMA,
            "terminal_token": result["summary"]["terminal_token"],
        },
    )
    actual = sorted(path.name for path in out.iterdir())
    model.require(actual == sorted(OUTPUT_FILES), "output path census drift")
    rows = [_sealed_artifact(out / name, name) for name in actual]
    model.require(sum(row["bytes"] for row in rows) <= OUTPUT_LIMIT_BYTES, "output exceeds byte ceiling")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("governed", "synthetic"), required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--lease-claim", type=Path)
    args = parser.parse_args()
    governed = args.mode == "governed"
    activity: Mapping[str, Any] | None = None
    claim_path: Path | None = None
    if governed:
        model.require(args.out_dir == GOVERNED_OUTPUT, "governed output path drift")
        model.require(args.lease_claim == GOVERNED_CLAIM, "governed claim path drift")
        out = ROOT / args.out_dir
        claim_path = ROOT / GOVERNED_CLAIM
        activity = require_governed_executor_custody()
        pulse_duration = model.CUE_DURATION
        release_duration = model.RELEASE_DURATION
        direct_duration = model.v2.DIRECT_DURATION
        direct_replicates = model.DIRECT_REPLICATES
    else:
        model.require(args.out_dir.is_absolute(), "synthetic output must be absolute")
        model.require(args.lease_claim is None, "synthetic mode cannot issue a lease claim")
        out = args.out_dir
        pulse_duration = 0.02
        release_duration = 0.02
        direct_duration = 0.02
        direct_replicates = 2

    model.require(sys.version_info[:3] == (3, 12, 11), "exact CPython 3.12.11 is required")
    model.require(np.__version__ == "2.2.6", "exact NumPy 2.2.6 is required")
    prereg = load_json(ROOT / PREREG_RELATIVE, "scientific preregistration")
    model.require(prereg["protocol_evidence_id"] == model.PROTOCOL_ID, "protocol identity drift")
    model.require(prereg["execution"]["master_seed_text"] == list(model.SCIENTIFIC_SEED_TEXT), "seed text custody drift")
    model.require(prereg["execution"]["synthetic_seed"] == model.SYNTHETIC_SEED, "synthetic seed drift")
    model.require(not out.exists(), "output directory already exists")
    if governed:
        model.require(activity is not None and claim_path is not None, "governed custody vanished")
        write_governed_claim(
            claim_path,
            activity,
            preregistration_sha256=sha256_file(ROOT / PREREG_RELATIVE),
        )
        seed_values = model.scientific_seed_values(executor_custody=True)
    else:
        seed_values = (model.SYNTHETIC_SEED,)
    started = time.monotonic()
    deadline = started + INTERNAL_TIMEOUT_SECONDS

    def timed_out(_signum: int, _frame: Any) -> None:
        raise TimeoutError("cue-association experiment exceeded 480-second internal wall")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(INTERNAL_TIMEOUT_SECONDS)
    try:
        result = build_result(
            seed_values,
            governed=governed,
            pulse_duration=pulse_duration,
            release_duration=release_duration,
            direct_duration=direct_duration,
            direct_replicates=direct_replicates,
            deadline=deadline,
            activity=activity,
            prereg=prereg,
        )
        model.require(model.all_finite(result), "result contains a nonfinite or unsupported value")
        write_corpus(out, result, elapsed=time.monotonic() - started)
        print(
            json.dumps(
                {
                    "result_sha256": sha256_file(out / "result.json"),
                    "terminal_token": result["summary"]["terminal_token"],
                },
                sort_keys=True,
            )
        )
        return 0
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (model.AssociationError, TimeoutError) as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)
