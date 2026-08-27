#!/usr/bin/env python3
"""Run the bounded, deterministic P2 cue-field localization probe."""

from __future__ import annotations

import argparse
import hashlib
import math
import os
from pathlib import Path
import signal
import sys
import time
from typing import Any, Mapping, Sequence

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_frontier_v1 import model as cue


DIAGNOSTIC_ID = "NURSERY_CUE_P2_FIELD_ALIGNMENT_V1_DIAGNOSTIC"
SCHEMA = "nursery-cue-p2-field-alignment-v1-diagnostic-v1"
RESULT_LIMIT_BYTES = 256 * 1024
INTERNAL_WALL_SECONDS = 30
PREFIX = 2
PAIRS = ((1, 2), (2, 1))
ARMS = (
    "zero_a",
    "learned_shared_a",
    "target_rank_one_a",
    "shared_least_squares_a",
)
PULSE_DURATION = cue.CUE_DURATION
RELEASE_DURATION = cue.RELEASE_DURATION
LABEL_ERROR_MAX = 0.25
ENDPOINT_OUTPUT_ERROR_MAX = cue.CUE_OUTPUT_ERROR_MAX
FIELD_ALGEBRA_TOLERANCE = 1e-12
CROSSTALK_THRESHOLD = 0.25
SEALED_V1_RESULT_SHA256 = (
    "66037d807bd7e91427638307cb3addd6e22248483b755f13930cb82006a453bb"
)
EXPECTED_LEARNED_ASSOCIATION_SHA256 = (
    "c0af8eaae2c726a50677ba8777e34737d91a1ce6e108b58ea9f02b0e62d15865"
)
EXPECTED_TRAINING_ENDPOINT_SHA256 = (
    "4f09e3cbeafda3d2bf5efc9e4ebe8b1cc237e34d4ae910c7413a8ac7f55d5d68",
    "c0180f5ef1aa9d2e2e9c0500f7a97ebb0aed907993046ed5e8e6cacf64b48172",
    "6b6fbd1f8c2f05c7bbb9c2f4815d8a148d7502ec9c275d4a9703f82b96ae5afd",
    "a20475f40f92579942e377e3d75c2820abacaa49e9b9712a2e92cafda13a9e2b",
    "525df03214fd301b56ee1245d3661060584d32905a27921897aa7a6596e4fd25",
    "14ec00ce8a257881726df5d7afd3af3107b7519aabbe55acd657dfc467aaeddb",
    "060866d8dcae4dd6621a5077222e1ab1fce02dad498c9815ad61716d84162077",
    "34c33c885d5979adc0bdc15f2f35aad604b5048c669299b0baf1ffa6c4a71f08",
)
EXPECTED_SYNTHETIC_FIXTURES = {
    1: {
        "distractor": 2,
        "initial_sha256": "76b2513629249bdf114ac9f5a3fe0c6b539af8b3ef925e808a4b0eade0bbee66",
        "perturbation_sha256": "0afb6898472ec65080f684e47da9b7ec5d6c3304c6267b6205682230c8a4e63b",
    },
    2: {
        "distractor": 1,
        "initial_sha256": "87282ba5bb4b33f1c36bf605f02925d76b460088d07dd0bd174fdb6257c152bd",
        "perturbation_sha256": "90fa573dac8a22423b9c4d6cf87f595a4361b90047e2fa99ab704777d97e9c58",
    },
}
TERMINAL_TOKENS = (
    "INVALID_PROBE",
    "P2_ZERO_A_BASELINE_FAILED",
    "P2_TARGET_RANK_ONE_PATH_FAILED",
    "P2_SHARED_LS_FIELD_SPAN_FAILED",
    "P2_TEACHER_ENDPOINT_OUTSIDE_TARGET_BASIN",
    "P2_LEARNED_FIELD_WRONG_SIGN",
    "P2_LEARNED_FIELD_MIXED_SIGN",
    "P2_CLAMP_CONTAMINATED_LABELS",
    "P2_LEARNED_FIELD_CROSSTALK_CANCELLATION",
    "P2_LEARNED_FIELD_TOO_WEAK",
    "P2_LEARNED_TRANSPORT_PRESENT",
)
PACKAGE_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_p2_field_alignment_v1_diagnostic"
)
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_CUE_P2_FIELD_ALIGNMENT_V1_DIAGNOSTIC_DESIGN_2026-08-26.md"
)
RESULT_RELATIVE = PACKAGE_RELATIVE / "diagnostic_summary.json"
SOURCE_PATHS = (
    (PACKAGE_RELATIVE / "README.md").as_posix(),
    (PACKAGE_RELATIVE / "__init__.py").as_posix(),
    (PACKAGE_RELATIVE / "run.py").as_posix(),
    (PACKAGE_RELATIVE / "source_contract_check.py").as_posix(),
    (PACKAGE_RELATIVE / "tests/__init__.py").as_posix(),
    (PACKAGE_RELATIVE / "tests/test_p2_field_alignment.py").as_posix(),
    DESIGN_RELATIVE.as_posix(),
)


class ProbeError(RuntimeError):
    """A deterministic probe invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ProbeError(message)


def stable_bytes(value: Any) -> bytes:
    return cue.stable_json_bytes(value)


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def source_manifest() -> dict[str, str]:
    return {relative: sha256_file(ROOT / relative) for relative in SOURCE_PATHS}


def complex_rms(value: np.ndarray) -> float:
    array = np.asarray(value, dtype=np.complex128)
    require(array.size > 0 and bool(np.isfinite(array).all()), "invalid complex RMS")
    return float(np.sqrt(np.mean(np.abs(array) ** 2)))


def label_response_error(observation: np.ndarray, target_state: np.ndarray) -> float:
    """Relative output-phasor error induced by the commanded ideal source."""

    matrix = np.asarray(observation, dtype=np.complex128)
    target = np.asarray(target_state, dtype=np.float64)
    require(matrix.shape == (cue.N_OUTPUT, cue.N_SOURCE), "label matrix shape drift")
    require(target.shape == (cue.N,), "label target shape drift")
    source = np.exp(1j * target[: cue.N_SOURCE])
    desired_output = np.exp(1j * target[cue.N_SOURCE :])
    response = matrix @ source / cue.N_SOURCE
    error = float(
        np.linalg.norm(response - desired_output) / np.linalg.norm(desired_output)
    )
    require(math.isfinite(error), "nonfinite label response error")
    return error


def _carrier_envelope(count: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    carrier = cue.shared_carrier(PREFIX)
    rows, active, additive = cue.padded_carrier(carrier)
    return (
        np.repeat(rows[None, ...], count, axis=0),
        np.repeat(active[None, ...], count, axis=0),
        np.full(count, additive, dtype=bool),
    )


def _compact_endpoint(state: np.ndarray, target: int) -> dict[str, Any]:
    receipt = cue.endpoint_receipt(state, PREFIX, target)
    passed = bool(
        receipt["requested_output_correct"]
        and receipt["output_requested_error"] <= ENDPOINT_OUTPUT_ERROR_MAX
    )
    return {
        "output_closest_address": receipt["output_closest_address"],
        "output_error": receipt["output_requested_error"],
        "output_unique": receipt["output_unique"],
        "passed": passed,
        "state_sha256": receipt["state_sha256"],
    }


def ideal_operators() -> tuple[dict[int, np.ndarray], np.ndarray, dict[str, Any]]:
    rank_one = {
        target: cue.local_correlation(cue.harmonic_state(target)) for target in (1, 2)
    }
    source = np.stack(
        [np.exp(1j * cue.harmonic_state(target)[: cue.N_SOURCE]) for target in (1, 2)],
        axis=1,
    )
    output = np.stack(
        [np.exp(1j * cue.harmonic_state(target)[cue.N_SOURCE :]) for target in (1, 2)],
        axis=1,
    )
    shared_ls = float(cue.N_SOURCE) * output @ np.linalg.pinv(source, rcond=1e-12)
    require(
        np.max(np.abs(shared_ls - (rank_one[1] + rank_one[2]))) <= FIELD_ALGEBRA_TOLERANCE,
        "shared least-squares operator identity drift",
    )
    rank_errors: dict[str, float] = {}
    shared_errors: dict[str, float] = {}
    for index, target in enumerate((1, 2)):
        source_column = source[:, index]
        output_column = output[:, index]
        rank_errors[str(target)] = float(
            np.max(
                np.abs(rank_one[target] @ source_column / cue.N_SOURCE - output_column)
            )
        )
        shared_errors[str(target)] = float(
            np.max(
                np.abs(shared_ls @ source_column / cue.N_SOURCE - output_column)
            )
        )
    algebra = {
        "field_tolerance": FIELD_ALGEBRA_TOLERANCE,
        "rank_one_max_abs_error_by_target": rank_errors,
        "rank_one_passed": max(rank_errors.values()) <= FIELD_ALGEBRA_TOLERANCE,
        "shared_ls_equals_rank_one_sum_max_abs_error": float(
            np.max(np.abs(shared_ls - (rank_one[1] + rank_one[2])))
        ),
        "shared_ls_max_abs_error_by_target": shared_errors,
        "shared_ls_passed": max(shared_errors.values()) <= FIELD_ALGEBRA_TOLERANCE,
    }
    return rank_one, shared_ls, algebra


def field_coordinates(
    association: np.ndarray, target: int, distractor: int
) -> dict[str, Any]:
    target_output = np.exp(1j * cue.harmonic_state(target)[cue.N_SOURCE :])
    distractor_output = np.exp(1j * cue.harmonic_state(distractor)[cue.N_SOURCE :])
    source = np.exp(1j * cue.harmonic_state(target)[: cue.N_SOURCE])
    mapped = association @ source / cue.N_SOURCE
    denominator = float(np.vdot(target_output, target_output).real)
    alpha = complex(np.vdot(target_output, mapped) / denominator)
    beta = complex(np.vdot(distractor_output, mapped) / denominator)
    signed_gain = float(alpha.real)
    residual = float(
        np.linalg.norm(mapped - signed_gain * target_output)
        / np.linalg.norm(target_output)
    )
    leakage = float(abs(beta) / max(abs(alpha), np.finfo(np.float64).eps))
    return {
        "distractor_leakage": leakage,
        "distractor_mode_coefficient": {
            "imag": float(beta.imag),
            "magnitude": float(abs(beta)),
            "real": float(beta.real),
        },
        "normalized_residual": residual,
        "signed_target_gain": signed_gain,
        "target_mode_coefficient": {
            "imag": float(alpha.imag),
            "magnitude": float(abs(alpha)),
            "real": float(alpha.real),
        },
    }


def instantaneous_field(
    state: np.ndarray, association: np.ndarray, target: int
) -> dict[str, Any]:
    mask = np.ones((1, cue.N_SOURCE), dtype=np.float64)
    field = cue._association_output_drift(
        state[None, :], association[None, ...], mask
    )[0]
    desired = np.sin(
        cue.harmonic_state(target)[cue.N_SOURCE :] - state[cue.N_SOURCE :]
    )
    field_norm = float(np.linalg.norm(field))
    desired_norm = float(np.linalg.norm(desired))
    require(desired_norm > 1e-12, "mixed start has no target-directed output vector")
    if field_norm <= 1e-15:
        cosine: float | None = None
        gain = 0.0
        residual = 0.0
    else:
        gain = float(np.dot(field, desired) / np.dot(desired, desired))
        cosine = float(np.dot(field, desired) / (field_norm * desired_norm))
        residual = float(np.linalg.norm(field - gain * desired) / desired_norm)
    return {
        "cosine_to_target_direction": cosine,
        "field_norm": field_norm,
        "normalized_residual": residual,
        "target_direction_norm": desired_norm,
        "target_projection_gain": gain,
    }


def replay_training(*, deadline: float) -> tuple[np.ndarray, list[dict[str, Any]]]:
    association = cue.zero_association()
    endpoints: list[np.ndarray] = []
    records: list[dict[str, Any]] = []
    rows, active, additive = _carrier_envelope(1)
    presentation = 0
    for clamp_strength in cue.TRAIN_TARGET_CLAMP_SCHEDULE:
        for target in (1, 2):
            distractor = target % PREFIX + 1
            target_state = cue.harmonic_state(target)
            initial = cue.cue_initial_state(
                target, distractor, np.zeros(cue.N, dtype=np.float64)
            )
            endpoint = cue.evolve_association_rk4_batched(
                initial[None, :],
                rows,
                active,
                additive,
                association[None, ...],
                duration=cue.TRAIN_STAGE_DURATION,
                cue_targets=target_state[None, :],
                cue_strengths=np.asarray([cue.CUE_STRENGTH]),
                source_masks=np.ones((1, cue.N_SOURCE), dtype=np.float64),
                association_strengths=np.asarray([cue.ASSOCIATION_DRIVE_STRENGTH]),
                output_targets=target_state[None, :],
                output_clamp_strengths=np.asarray([clamp_strength]),
                deadline=deadline,
            )[0]
            observation = cue.local_correlation(endpoint)
            ideal = cue.local_correlation(target_state)
            epsilon_label = label_response_error(observation, target_state)
            matrix_error = complex_rms(observation - ideal)
            presentation += 1
            association += (observation - association) / presentation
            endpoint_sha256 = cue.digest_float64(endpoint)
            require(
                endpoint_sha256 == EXPECTED_TRAINING_ENDPOINT_SHA256[presentation - 1],
                f"training endpoint fixture {presentation} drift",
            )
            records.append(
                {
                    "clamp_strength": clamp_strength,
                    "distractor": distractor,
                    "endpoint_output_error": float(cue.output_error(endpoint, target_state)),
                    "endpoint_relational_error": float(
                        cue.relational_error(endpoint, target_state)
                    ),
                    "endpoint_sha256": endpoint_sha256,
                    "epsilon_label": epsilon_label,
                    "label_clean": bool(epsilon_label <= LABEL_ERROR_MAX),
                    "observation_matrix_to_ideal_rms_error": matrix_error,
                    "presentation": presentation,
                    "target": target,
                }
            )
            endpoints.append(endpoint)

    learned_sha256 = cue.association_digest(association)
    require(
        learned_sha256 == EXPECTED_LEARNED_ASSOCIATION_SHA256,
        "replayed learned association fixture drift",
    )
    activated_learned, activated_receipt = cue.train_association(PREFIX, deadline=deadline)
    require(
        cue.association_digest(activated_learned) == EXPECTED_LEARNED_ASSOCIATION_SHA256
        and activated_receipt["presentation_count"] == 8
        and np.max(np.abs(activated_learned - association)) == 0.0,
        "replay differs from activated frozen training",
    )
    release_rows, release_active, release_additive = _carrier_envelope(len(endpoints))
    releases = cue.v2.evolve_rk4_batched_carriers(
        np.stack(endpoints),
        release_rows,
        release_active,
        release_additive,
        duration=RELEASE_DURATION,
        dt=cue.DT,
        deadline=deadline,
    )
    for record, release in zip(records, releases, strict=True):
        record["autonomous_release"] = _compact_endpoint(
            release, int(record["target"])
        )
    return association, records


def run_transport_arms(
    learned: np.ndarray,
    rank_one: Mapping[int, np.ndarray],
    shared_ls: np.ndarray,
    *,
    deadline: float,
) -> list[dict[str, Any]]:
    initial_states: list[np.ndarray] = []
    associations: list[np.ndarray] = []
    cue_targets: list[np.ndarray] = []
    metadata: list[dict[str, Any]] = []
    for target, distractor in PAIRS:
        perturbation = cue.pair_perturbation(cue.SYNTHETIC_SEED, target, distractor)
        initial = cue.cue_initial_state(target, distractor, perturbation)
        fixture = EXPECTED_SYNTHETIC_FIXTURES[target]
        require(
            cue.digest_float64(perturbation) == fixture["perturbation_sha256"],
            f"target {target} synthetic perturbation fixture drift",
        )
        require(
            cue.digest_float64(initial) == fixture["initial_sha256"],
            f"target {target} mixed-start fixture drift",
        )
        operators = {
            "zero_a": cue.zero_association(),
            "learned_shared_a": learned,
            "target_rank_one_a": rank_one[target],
            "shared_least_squares_a": shared_ls,
        }
        require(tuple(operators) == ARMS, "transport arm order drift")
        for arm, association in operators.items():
            initial_states.append(initial)
            associations.append(association)
            cue_targets.append(cue.harmonic_state(target))
            metadata.append(
                {
                    "arm": arm,
                    "association_sha256": cue.association_digest(association),
                    "distractor": distractor,
                    "initial_output_error": float(
                        cue.output_error(initial, cue.harmonic_state(target))
                    ),
                    "initial_sha256": cue.digest_float64(initial),
                    "instantaneous_association_field": instantaneous_field(
                        initial, association, target
                    ),
                    "perturbation_sha256": cue.digest_float64(perturbation),
                    "target": target,
                }
            )
    count = len(initial_states)
    require(count == len(PAIRS) * len(ARMS) == 8, "transport cell census drift")
    rows, active, additive = _carrier_envelope(count)
    pulse = cue.evolve_association_rk4_batched(
        np.stack(initial_states),
        rows,
        active,
        additive,
        np.stack(associations),
        duration=PULSE_DURATION,
        cue_targets=np.stack(cue_targets),
        cue_strengths=np.full(count, cue.CUE_STRENGTH, dtype=np.float64),
        source_masks=np.ones((count, cue.N_SOURCE), dtype=np.float64),
        association_strengths=np.full(
            count, cue.ASSOCIATION_DRIVE_STRENGTH, dtype=np.float64
        ),
        deadline=deadline,
    )
    releases = cue.v2.evolve_rk4_batched_carriers(
        pulse,
        rows,
        active,
        additive,
        duration=RELEASE_DURATION,
        dt=cue.DT,
        deadline=deadline,
    )
    for record, pulse_endpoint, release_endpoint in zip(
        metadata, pulse, releases, strict=True
    ):
        target = int(record["target"])
        record["pulse_endpoint"] = _compact_endpoint(pulse_endpoint, target)
        record["release_endpoint"] = _compact_endpoint(release_endpoint, target)
    return metadata


def classifier(inputs: Mapping[str, Any]) -> str:
    """Apply the frozen first-true localization order."""

    if not bool(inputs.get("probe_valid")):
        return TERMINAL_TOKENS[0]
    if not bool(inputs.get("zero_a_baseline_passed")):
        return TERMINAL_TOKENS[1]
    if not bool(inputs.get("target_rank_one_path_passed")):
        return TERMINAL_TOKENS[2]
    if not bool(inputs.get("shared_ls_field_span_passed")):
        return TERMINAL_TOKENS[3]
    if not bool(inputs.get("teacher_releases_all_passed")):
        return TERMINAL_TOKENS[4]
    gains = tuple(float(value) for value in inputs.get("learned_signed_gains", ()))
    require(len(gains) == 2 and all(math.isfinite(value) for value in gains), "gain census drift")
    if all(value < 0.0 for value in gains):
        return TERMINAL_TOKENS[5]
    if any(value < 0.0 for value in gains):
        return TERMINAL_TOKENS[6]
    learned_failed_or_hurt = bool(inputs.get("learned_path_failed")) or bool(
        inputs.get("learned_hurts_zero_a")
    )
    if (
        bool(inputs.get("any_label_dirty"))
        and bool(inputs.get("teacher_releases_all_passed"))
        and learned_failed_or_hurt
    ):
        return TERMINAL_TOKENS[7]
    if (
        bool(inputs.get("all_labels_clean"))
        and all(value > 0.0 for value in gains)
        and bool(inputs.get("ideal_paths_passed"))
        and bool(inputs.get("learned_path_failed"))
        and bool(inputs.get("crosstalk_exceeds_threshold"))
    ):
        return TERMINAL_TOKENS[8]
    if bool(inputs.get("learned_path_failed")):
        return TERMINAL_TOKENS[9]
    return TERMINAL_TOKENS[10]


def _arm_path_passed(records: Sequence[dict[str, Any]], arm: str) -> bool:
    selected = [record for record in records if record["arm"] == arm]
    require(len(selected) == len(PAIRS), f"{arm} cell census drift")
    return all(
        bool(record["pulse_endpoint"]["passed"])
        and bool(record["release_endpoint"]["passed"])
        for record in selected
    )


def build_summary(*, deadline: float | None = None) -> dict[str, Any]:
    deadline = deadline if deadline is not None else time.monotonic() + INTERNAL_WALL_SECONDS
    require(time.monotonic() < deadline, "diagnostic deadline already expired")
    cue.validate_graph()
    cue.validate_structural_census()
    rank_one, shared_ls, algebra = ideal_operators()
    learned, training = replay_training(deadline=deadline)
    transport = run_transport_arms(
        learned, rank_one, shared_ls, deadline=deadline
    )
    learned_fields = [
        {
            "distractor": distractor,
            "target": target,
            **field_coordinates(learned, target, distractor),
        }
        for target, distractor in PAIRS
    ]
    zero_passed = _arm_path_passed(transport, "zero_a")
    target_rank_one_passed = bool(algebra["rank_one_passed"]) and _arm_path_passed(
        transport, "target_rank_one_a"
    )
    shared_ls_passed = bool(algebra["shared_ls_passed"]) and _arm_path_passed(
        transport, "shared_least_squares_a"
    )
    learned_path_passed = _arm_path_passed(transport, "learned_shared_a")
    by_cell = {
        (int(record["target"]), str(record["arm"])): record for record in transport
    }
    learned_hurts_zero = all(
        by_cell[(target, "learned_shared_a")]["pulse_endpoint"]["output_error"]
        > by_cell[(target, "zero_a")]["pulse_endpoint"]["output_error"]
        + FIELD_ALGEBRA_TOLERANCE
        for target, _distractor in PAIRS
    )
    labels = [bool(record["label_clean"]) for record in training]
    teacher_releases_all_passed = all(
        bool(record["autonomous_release"]["passed"]) for record in training
    )
    crosstalk_exceeds = any(
        float(record["normalized_residual"]) > CROSSTALK_THRESHOLD
        or float(record["distractor_leakage"]) > CROSSTALK_THRESHOLD
        for record in learned_fields
    )
    classification_inputs = {
        "all_labels_clean": all(labels),
        "any_label_dirty": not all(labels),
        "crosstalk_exceeds_threshold": crosstalk_exceeds,
        "ideal_paths_passed": bool(target_rank_one_passed and shared_ls_passed),
        "learned_hurts_zero_a": learned_hurts_zero,
        "learned_path_failed": not learned_path_passed,
        "learned_signed_gains": [
            record["signed_target_gain"] for record in learned_fields
        ],
        "probe_valid": True,
        "shared_ls_field_span_passed": shared_ls_passed,
        "target_rank_one_path_passed": target_rank_one_passed,
        "teacher_releases_all_passed": teacher_releases_all_passed,
        "zero_a_baseline_passed": zero_passed,
    }
    terminal = classifier(classification_inputs)
    result = {
        "claim_ceiling": (
            "Deterministic P2 mechanism localization only: no scientific result, "
            "fresh scientific seed access, learned-recall credit, capacity, growth, "
            "Nursery, Living Mind, safety, architecture-rung, or capability claim."
        ),
        "classification_inputs": classification_inputs,
        "configuration": {
            "arms": list(ARMS),
            "association_strength": cue.ASSOCIATION_DRIVE_STRENGTH,
            "cue_strength": cue.CUE_STRENGTH,
            "field_algebra_tolerance": FIELD_ALGEBRA_TOLERANCE,
            "label_error_max": LABEL_ERROR_MAX,
            "long_trajectory_segments": 24,
            "output_error_max": ENDPOINT_OUTPUT_ERROR_MAX,
            "pairs": [list(pair) for pair in PAIRS],
            "prefix": PREFIX,
            "pulse_duration": PULSE_DURATION,
            "release_duration": RELEASE_DURATION,
            "scientific_seed_instantiation": False,
            "short_training_replays": 8,
            "synthetic_seed": cue.SYNTHETIC_SEED,
        },
        "diagnostic_id": DIAGNOSTIC_ID,
        "field_algebra": algebra,
        "learned_association": {
            "association_sha256": cue.association_digest(learned),
            "field_coordinates": learned_fields,
        },
        "schema": SCHEMA,
        "scientific_credit": False,
        "sealed_failed_v1_result_sha256": SEALED_V1_RESULT_SHA256,
        "source_manifest": source_manifest(),
        "status": "diagnostic_complete",
        "terminal_token": terminal,
        "training_presentations": training,
        "transport_cells": transport,
    }
    require(cue.all_finite(result), "diagnostic contains unsupported/nonfinite evidence")
    require(time.monotonic() < deadline, "diagnostic exceeded internal wall")
    return result


def write_exclusive(path: Path, raw: bytes) -> None:
    require(len(raw) <= RESULT_LIMIT_BYTES, "diagnostic exceeds 256 KiB")
    require(path.parent.is_dir(), "diagnostic output parent is absent")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    descriptor = os.open(path, flags, 0o444)
    try:
        with os.fdopen(descriptor, "wb", closefd=False) as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(descriptor)
    path.chmod(0o444)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--timeout-seconds", type=int, default=INTERNAL_WALL_SECONDS)
    args = parser.parse_args()
    require(
        args.timeout_seconds == INTERNAL_WALL_SECONDS,
        "only the frozen 30-second internal wall is allowed",
    )

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("P2 field-alignment diagnostic exceeded 30 seconds")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(INTERNAL_WALL_SECONDS)
    try:
        result = build_summary(deadline=time.monotonic() + INTERNAL_WALL_SECONDS)
        raw = stable_bytes(result)
        write_exclusive(args.out, raw)
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)
    print(f"{result['terminal_token']}: {sha256_bytes(raw)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ProbeError, cue.AssociationError, TimeoutError, OSError, ValueError) as exc:
        print(f"INVALID_PROBE: {exc}", file=sys.stderr)
        raise SystemExit(2)
