"""Frozen four-rule mechanics for the deterministic P2 learning-rule probe."""

from __future__ import annotations

from dataclasses import dataclass
import math
import time
from typing import Any, Mapping, Sequence

import numpy as np

from experiments.lm_core.nursery_cue_association_frontier_v1 import model as cue
from experiments.lm_core.nursery_cue_p2_field_alignment_v1_diagnostic import (
    run as predecessor,
)


DIAGNOSTIC_ID = "NURSERY_CUE_ASSOCIATION_RULE_PROBE_V1"
SCHEMA = "nursery-cue-association-rule-probe-v1-diagnostic-v1"
PREFIX = 2
TARGETS = (1, 2)
PRESENTATION_ORDER = tuple(
    (float(clamp), target)
    for clamp in cue.TRAIN_TARGET_CLAMP_SCHEDULE
    for target in TARGETS
)
RULE_NAMES = ("TRM", "CRM", "TNLMS", "CNLMS")
FIELD_NAMES = ("A0", *RULE_NAMES, "A_STAR")
PULSE_DURATION = 20.0
RELEASE_DURATION = 20.0
ENDPOINT_ERROR_MAX = 0.25
MAP_CROSSTALK_MAX = 0.25
ALGEBRA_TOLERANCE = 1e-12
EXPECTED_BASELINE_DIGEST = (
    "c0af8eaae2c726a50677ba8777e34737d91a1ce6e108b58ea9f02b0e62d15865"
)
EXPECTED_ENDPOINT_DIGESTS = (
    "4f09e3cbeafda3d2bf5efc9e4ebe8b1cc237e34d4ae910c7413a8ac7f55d5d68",
    "c0180f5ef1aa9d2e2e9c0500f7a97ebb0aed907993046ed5e8e6cacf64b48172",
    "6b6fbd1f8c2f05c7bbb9c2f4815d8a148d7502ec9c275d4a9703f82b96ae5afd",
    "a20475f40f92579942e377e3d75c2820abacaa49e9b9712a2e92cafda13a9e2b",
    "525df03214fd301b56ee1245d3661060584d32905a27921897aa7a6596e4fd25",
    "14ec00ce8a257881726df5d7afd3af3107b7519aabbe55acd657dfc467aaeddb",
    "060866d8dcae4dd6621a5077222e1ab1fce02dad498c9815ad61716d84162077",
    "34c33c885d5979adc0bdc15f2f35aad604b5048c669299b0baf1ffa6c4a71f08",
)
TERMINAL_TOKENS = (
    "INVALID_P2_RULE_PROBE",
    "P2_RULE_ENDPOINT_REPLAY_MISMATCH",
    "P2_RULE_ZERO_A_CONTROL_FAILED",
    "P2_RULE_IDEAL_SHARED_FIELD_FAILED",
    "P2_RULE_COMPLETION_LABEL_CONTROL_FAILED",
    "P2_RULE_BASELINE_FAILURE_NOT_REPRODUCED",
    "P2_RULE_INTERACTION_NONMONOTONE",
    "P2_RULE_NO_LOCAL_REPAIR",
    "P2_RULE_TRANSIENT_LABEL_CHOICE_DOMINANT",
    "P2_RULE_RUNNING_MEAN_INTERFERENCE_DOMINANT",
    "P2_RULE_EITHER_SINGLE_FACTOR_REPAIR_SUFFICIENT",
    "P2_RULE_LABEL_MEAN_INTERACTION_REQUIRES_DUAL_REPAIR",
    "P2_RULE_MECHANISM_NOT_LOCALIZED",
)


class RuleProbeError(RuntimeError):
    """A frozen rule-probe invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuleProbeError(message)


def complex_parts(value: complex) -> dict[str, float]:
    row = complex(value)
    require(math.isfinite(row.real) and math.isfinite(row.imag), "nonfinite complex value")
    return {"imag": float(row.imag), "real": float(row.real)}


def phasors(state: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    theta = np.asarray(state, dtype=np.float64)
    require(theta.shape == (cue.N,), "phasor state shape drift")
    require(bool(np.isfinite(theta).all()), "nonfinite phasor state")
    return (
        np.exp(1j * theta[: cue.N_SOURCE]),
        np.exp(1j * theta[cue.N_SOURCE :]),
    )


def observation(state: np.ndarray) -> np.ndarray:
    source, output = phasors(state)
    result = np.outer(output, np.conj(source))
    require(result.shape == (cue.N_OUTPUT, cue.N_SOURCE), "observation shape drift")
    require(
        np.max(np.abs(result - cue.local_correlation(state))) <= ALGEBRA_TOLERANCE,
        "observation differs from activated local correlation",
    )
    return result


def ideal_objects() -> tuple[dict[int, np.ndarray], np.ndarray, dict[str, Any]]:
    rank_one: dict[int, np.ndarray] = {}
    algebra_errors: dict[str, float] = {}
    for target in TARGETS:
        state = cue.harmonic_state(target)
        source, output = phasors(state)
        rank_one[target] = np.outer(output, np.conj(source))
        require(
            np.max(np.abs(rank_one[target] - cue.local_correlation(state)))
            <= ALGEBRA_TOLERANCE,
            "rank-one reference differs from activated correlation",
        )
    shared = rank_one[1] + rank_one[2]
    for target in TARGETS:
        source, output = phasors(cue.harmonic_state(target))
        algebra_errors[str(target)] = float(
            np.max(np.abs(shared @ source / 7.0 - output))
        )
    algebra = {
        "max_abs_error_by_target": algebra_errors,
        "passed": max(algebra_errors.values()) <= ALGEBRA_TOLERANCE,
        "tolerance": ALGEBRA_TOLERANCE,
    }
    return rank_one, shared, algebra


def association_norm(association: np.ndarray) -> float:
    matrix = np.asarray(association, dtype=np.complex128)
    require(matrix.shape == (cue.N_OUTPUT, cue.N_SOURCE), "association shape drift")
    require(bool(np.isfinite(matrix).all()), "nonfinite association")
    return float(np.linalg.norm(matrix))


def response_metrics(association: np.ndarray, target: int) -> dict[str, Any]:
    require(target in TARGETS, "response target drift")
    distractor = 3 - target
    source, desired_output = phasors(cue.harmonic_state(target))
    _other_source, distractor_output = phasors(cue.harmonic_state(distractor))
    response = np.asarray(association, dtype=np.complex128) @ source / 7.0
    target_denominator = float(np.vdot(desired_output, desired_output).real)
    distractor_denominator = float(
        np.vdot(distractor_output, distractor_output).real
    )
    alpha = complex(np.vdot(desired_output, response) / target_denominator)
    beta = complex(np.vdot(distractor_output, response) / distractor_denominator)
    error = float(
        np.linalg.norm(response - desired_output) / np.linalg.norm(desired_output)
    )
    leakage = float(abs(beta) / max(abs(alpha), 1e-15))
    require(math.isfinite(error) and math.isfinite(leakage), "nonfinite response metric")
    return {
        "alpha": complex_parts(alpha),
        "beta": complex_parts(beta),
        "leakage": leakage,
        "response_error": error,
        "target": target,
    }


def carrier_envelope(count: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    require(count > 0, "empty carrier envelope")
    rows, active, additive = cue.padded_carrier(cue.shared_carrier(PREFIX))
    return (
        np.repeat(rows[None, ...], count, axis=0),
        np.repeat(active[None, ...], count, axis=0),
        np.full(count, additive, dtype=bool),
    )


def endpoint_receipt(state: np.ndarray, target: int) -> dict[str, Any]:
    receipt = dict(cue.endpoint_receipt(state, PREFIX, target))
    passed = bool(
        receipt["output_unique"]
        and receipt["output_closest_address"] == target
        and receipt["output_requested_error"] <= ENDPOINT_ERROR_MAX
    )
    receipt["endpoint_pass"] = passed
    return receipt


@dataclass(frozen=True)
class ReplayData:
    baseline: np.ndarray
    completed: tuple[np.ndarray, ...]
    records: tuple[dict[str, Any], ...]
    replay_matches: bool
    transient: tuple[np.ndarray, ...]


def replay_dataset(*, deadline: float) -> ReplayData:
    """Generate the fixed transient/completed dataset once, without rule feedback."""

    require(predecessor.cue is cue, "predecessor and cue module identity split")
    baseline = cue.zero_association()
    transient: list[np.ndarray] = []
    rows, active, additive = carrier_envelope(1)
    records: list[dict[str, Any]] = []
    for index, (clamp_strength, target) in enumerate(PRESENTATION_ORDER, start=1):
        distractor = 3 - target
        target_state = cue.harmonic_state(target)
        initial = cue.cue_initial_state(
            target, distractor, np.zeros(cue.N, dtype=np.float64)
        )
        endpoint = cue.evolve_association_rk4_batched(
            initial[None, :],
            rows,
            active,
            additive,
            baseline[None, ...],
            duration=cue.TRAIN_STAGE_DURATION,
            cue_targets=target_state[None, :],
            cue_strengths=np.asarray([cue.CUE_STRENGTH]),
            source_masks=np.ones((1, cue.N_SOURCE), dtype=np.float64),
            association_strengths=np.asarray([cue.ASSOCIATION_DRIVE_STRENGTH]),
            output_targets=target_state[None, :],
            output_clamp_strengths=np.asarray([clamp_strength]),
            deadline=deadline,
        )[0]
        literal_observation = observation(endpoint)
        activated_observation = cue.local_correlation(endpoint)
        require(
            np.max(np.abs(literal_observation - activated_observation))
            <= ALGEBRA_TOLERANCE,
            "literal and activated replay observations diverged",
        )
        # The fixed dataset must reproduce the already-activated replay bytes.
        # Candidate rules below still use the frozen literal outer product.
        baseline = baseline + (activated_observation - baseline) / float(index)
        digest = cue.digest_float64(endpoint)
        records.append(
            {
                "baseline_association_sha256_after": cue.association_digest(baseline),
                "clamp_strength": clamp_strength,
                "distractor": distractor,
                "presentation": index,
                "target": target,
                "transient_endpoint_output_error": float(
                    cue.output_error(endpoint, target_state)
                ),
                "transient_endpoint_relational_error": float(
                    cue.relational_error(endpoint, target_state)
                ),
                "transient_endpoint_sha256": digest,
            }
        )
        transient.append(endpoint)

    release_rows, release_active, release_additive = carrier_envelope(len(transient))
    completed_array = cue.v2.evolve_rk4_batched_carriers(
        np.stack(transient),
        release_rows,
        release_active,
        release_additive,
        duration=RELEASE_DURATION,
        dt=cue.DT,
        deadline=deadline,
    )
    completed = tuple(np.asarray(row, dtype=np.float64) for row in completed_array)
    for record, state in zip(records, completed, strict=True):
        target = int(record["target"])
        record["completed_endpoint"] = endpoint_receipt(state, target)
        record["completed_endpoint_sha256"] = cue.digest_float64(state)

    endpoint_matches = tuple(
        str(record["transient_endpoint_sha256"]) for record in records
    ) == EXPECTED_ENDPOINT_DIGESTS
    baseline_matches = cue.association_digest(baseline) == EXPECTED_BASELINE_DIGEST
    return ReplayData(
        baseline=baseline,
        completed=completed,
        records=tuple(records),
        replay_matches=bool(endpoint_matches and baseline_matches),
        transient=tuple(transient),
    )


def update_rule(
    rule: str, association: np.ndarray, state: np.ndarray, presentation: int
) -> tuple[np.ndarray, float]:
    require(rule in RULE_NAMES and presentation > 0, "rule update identity drift")
    source, output = phasors(state)
    matrix = np.asarray(association, dtype=np.complex128)
    if rule in {"TRM", "CRM"}:
        result = matrix + (observation(state) - matrix) / float(presentation)
    else:
        prediction = matrix @ source / 7.0
        result = matrix + np.outer(output - prediction, np.conj(source))
    interpolation = float(np.max(np.abs(result @ source / 7.0 - output)))
    if rule in {"TNLMS", "CNLMS"}:
        require(
            interpolation <= ALGEBRA_TOLERANCE,
            f"{rule} normalized update lost exact current-sample interpolation",
        )
    return result, interpolation


def train_rule(
    rule: str, replay: ReplayData, *, ideal_norm: float
) -> tuple[np.ndarray, dict[str, Any]]:
    require(rule in RULE_NAMES and ideal_norm > 0.0, "invalid rule training request")
    states = replay.transient if rule in {"TRM", "TNLMS"} else replay.completed
    association = cue.zero_association()
    previous_error = {
        target: float(response_metrics(association, target)["response_error"])
        for target in TARGETS
    }
    seen: set[int] = set()
    updates: list[dict[str, Any]] = []
    prior_regressions: list[float] = []
    for index, (state, (_clamp, target)) in enumerate(
        zip(states, PRESENTATION_ORDER, strict=True), start=1
    ):
        prior_seen = set(seen)
        association, interpolation = update_rule(rule, association, state, index)
        seen.add(target)
        response_rows: list[dict[str, Any]] = []
        for commanded in sorted(seen):
            metrics = response_metrics(association, commanded)
            regression = max(
                0.0,
                float(metrics["response_error"]) - previous_error[commanded],
            )
            was_seen = commanded in prior_seen
            metrics["prior_response_regression"] = regression
            metrics["was_seen_before_update"] = was_seen
            if was_seen:
                prior_regressions.append(regression)
            response_rows.append(metrics)
        for commanded in TARGETS:
            previous_error[commanded] = float(
                response_metrics(association, commanded)["response_error"]
            )
        norm = association_norm(association)
        updates.append(
            {
                "association_frobenius_norm": norm,
                "association_norm_to_ideal": norm / ideal_norm,
                "association_sha256": cue.association_digest(association),
                "presentation": index,
                "response_by_seen_target": response_rows,
                "sample_target": target,
                "training_interpolation_max_abs_residual": interpolation,
            }
        )
    final_response = [response_metrics(association, target) for target in TARGETS]
    final_norm = association_norm(association)
    receipt = {
        "association_frobenius_norm": final_norm,
        "association_norm_to_ideal": final_norm / ideal_norm,
        "association_sha256": cue.association_digest(association),
        "final_response_by_target": final_response,
        "max_prior_response_regression": max(prior_regressions, default=0.0),
        "rule": rule,
        "updates": updates,
    }
    return association, receipt


def instantaneous_field(
    association: np.ndarray, target: int, rank_one: np.ndarray
) -> dict[str, Any]:
    initial = cue.cue_initial_state(
        target, 3 - target, np.zeros(cue.N, dtype=np.float64)
    )
    mask = np.ones((1, cue.N_SOURCE), dtype=np.float64)
    field = cue._association_output_drift(
        initial[None, :], association[None, ...], mask
    )[0]
    reference = cue._association_output_drift(
        initial[None, :], rank_one[None, ...], mask
    )[0]
    reference_norm = float(np.linalg.norm(reference))
    field_norm = float(np.linalg.norm(field))
    require(reference_norm > 1e-15, "rank-one reference field vanished")
    signed_gain = float(np.dot(field, reference) / np.dot(reference, reference))
    cosine = (
        None
        if field_norm <= 1e-15
        else float(np.dot(field, reference) / (field_norm * reference_norm))
    )
    residual = float(
        np.linalg.norm(field - signed_gain * reference) / reference_norm
    )
    return {
        "cosine_to_rank_one": cosine,
        "field_norm": field_norm,
        "orthogonal_residual": residual,
        "rank_one_field_norm": reference_norm,
        "signed_gain": signed_gain,
        "target": target,
    }


def evaluate_dynamics(
    associations: Mapping[str, np.ndarray], *, deadline: float
) -> list[dict[str, Any]]:
    require(tuple(associations) == FIELD_NAMES, "field evaluation order drift")
    initial: list[np.ndarray] = []
    matrices: list[np.ndarray] = []
    targets: list[np.ndarray] = []
    metadata: list[dict[str, Any]] = []
    for target in TARGETS:
        state = cue.cue_initial_state(
            target, 3 - target, np.zeros(cue.N, dtype=np.float64)
        )
        for name, association in associations.items():
            initial.append(state)
            matrices.append(association)
            targets.append(cue.harmonic_state(target))
            metadata.append(
                {
                    "association_sha256": cue.association_digest(association),
                    "field": name,
                    "initial_sha256": cue.digest_float64(state),
                    "target": target,
                }
            )
    count = len(metadata)
    require(count == 12, "dynamics cell census drift")
    rows, active, additive = carrier_envelope(count)
    pulse = cue.evolve_association_rk4_batched(
        np.stack(initial),
        rows,
        active,
        additive,
        np.stack(matrices),
        duration=PULSE_DURATION,
        cue_targets=np.stack(targets),
        cue_strengths=np.full(count, cue.CUE_STRENGTH, dtype=np.float64),
        source_masks=np.ones((count, cue.N_SOURCE), dtype=np.float64),
        association_strengths=np.full(
            count, cue.ASSOCIATION_DRIVE_STRENGTH, dtype=np.float64
        ),
        deadline=deadline,
    )
    release = cue.v2.evolve_rk4_batched_carriers(
        pulse,
        rows,
        active,
        additive,
        duration=RELEASE_DURATION,
        dt=cue.DT,
        deadline=deadline,
    )
    for record, cue_state, release_state in zip(metadata, pulse, release, strict=True):
        target = int(record["target"])
        record["cue_endpoint"] = endpoint_receipt(cue_state, target)
        record["release_endpoint"] = endpoint_receipt(release_state, target)
    return metadata


def transport_pass(cells: Sequence[dict[str, Any]], field: str) -> bool:
    selected = [record for record in cells if record["field"] == field]
    require(len(selected) == 2, f"{field} transport census drift")
    return all(
        bool(record["cue_endpoint"]["endpoint_pass"])
        and bool(record["release_endpoint"]["endpoint_pass"])
        for record in selected
    )


def field_summary(
    association: np.ndarray, rank_one: Mapping[int, np.ndarray], field: str
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for target in TARGETS:
        field_metrics = instantaneous_field(association, target, rank_one[target])
        response = response_metrics(association, target)
        row = {**field_metrics, **response}
        rows.append(row)
    clean = bool(
        field != "A0"
        and all(
            float(row["signed_gain"]) > 0.0
            and float(row["leakage"]) <= MAP_CROSSTALK_MAX
            and float(row["orthogonal_residual"]) <= MAP_CROSSTALK_MAX
            and cue.all_finite(row)
            for row in rows
        )
    )
    return {"field": field, "map_clean": clean, "targets": rows}


def classifier(inputs: Mapping[str, Any]) -> str:
    if not bool(inputs.get("probe_valid")):
        return TERMINAL_TOKENS[0]
    if not bool(inputs.get("endpoint_replay_matches")):
        return TERMINAL_TOKENS[1]
    if not bool(inputs.get("zero_control_pass")):
        return TERMINAL_TOKENS[2]
    if not bool(inputs.get("ideal_control_pass")):
        return TERMINAL_TOKENS[3]
    if not bool(inputs.get("completion_label_control_pass")):
        return TERMINAL_TOKENS[4]
    passed = inputs.get("rule_pass")
    require(
        isinstance(passed, dict) and set(passed) == set(RULE_NAMES),
        "classifier rule census drift",
    )
    baseline = bool(passed["TRM"])
    label = bool(passed["CRM"])
    mean = bool(passed["TNLMS"])
    dual = bool(passed["CNLMS"])
    if baseline:
        return TERMINAL_TOKENS[5]
    if not dual and (label or mean):
        return TERMINAL_TOKENS[6]
    if not label and not mean and not dual:
        return TERMINAL_TOKENS[7]
    if label and not mean and dual:
        return TERMINAL_TOKENS[8]
    if mean and not label and dual:
        return TERMINAL_TOKENS[9]
    if label and mean and dual:
        return TERMINAL_TOKENS[10]
    if not label and not mean and dual:
        return TERMINAL_TOKENS[11]
    return TERMINAL_TOKENS[12]


def build_core(*, deadline: float) -> dict[str, Any]:
    require(time.monotonic() < deadline, "rule-probe deadline already expired")
    cue.validate_graph()
    cue.validate_structural_census()
    rank_one, ideal, algebra = ideal_objects()
    ideal_norm = association_norm(ideal)
    replay = replay_dataset(deadline=deadline)
    trained: dict[str, np.ndarray] = {}
    training_receipts: dict[str, dict[str, Any]] = {}
    for rule in RULE_NAMES:
        matrix, receipt = train_rule(rule, replay, ideal_norm=ideal_norm)
        trained[rule] = matrix
        training_receipts[rule] = receipt

    fields: dict[str, np.ndarray] = {
        "A0": cue.zero_association(),
        "TRM": trained["TRM"],
        "CRM": trained["CRM"],
        "TNLMS": trained["TNLMS"],
        "CNLMS": trained["CNLMS"],
        "A_STAR": ideal,
    }
    dynamics = evaluate_dynamics(fields, deadline=deadline)
    map_receipts = {
        name: field_summary(matrix, rank_one, name)
        for name, matrix in fields.items()
    }
    transport = {name: transport_pass(dynamics, name) for name in FIELD_NAMES}
    rule_pass = {
        rule: bool(transport[rule] and map_receipts[rule]["map_clean"])
        for rule in RULE_NAMES
    }
    completion_control = all(
        bool(record["completed_endpoint"]["endpoint_pass"])
        for record in replay.records
    )
    ideal_control = bool(
        transport["A_STAR"]
        and map_receipts["A_STAR"]["map_clean"]
        and algebra["passed"]
    )
    zero_control = bool(transport["A0"])
    nlms_interpolation = all(
        float(update["training_interpolation_max_abs_residual"])
        <= ALGEBRA_TOLERANCE
        for rule in ("TNLMS", "CNLMS")
        for update in training_receipts[rule]["updates"]
    )
    probe_valid = bool(
        predecessor.cue is cue
        and tuple(fields) == FIELD_NAMES
        and len(dynamics) == 12
        and len(replay.records) == 8
        and algebra["passed"]
        and nlms_interpolation
    )
    inputs = {
        "baseline_failure_reproduced": not rule_pass["TRM"],
        "completion_label_control_pass": completion_control,
        "endpoint_replay_matches": replay.replay_matches,
        "ideal_control_pass": ideal_control,
        "probe_valid": probe_valid,
        "rule_pass": rule_pass,
        "zero_control_pass": zero_control,
    }
    terminal = classifier(inputs)
    result = {
        "classification_inputs": inputs,
        "configuration": {
            "association_strength": cue.ASSOCIATION_DRIVE_STRENGTH,
            "cue_strength": cue.CUE_STRENGTH,
            "fields": list(FIELD_NAMES),
            "nlms_denominator": 7.0,
            "nlms_learning_rate": 1.0,
            "output_error_max": ENDPOINT_ERROR_MAX,
            "prefix": PREFIX,
            "pulse_duration": PULSE_DURATION,
            "release_duration": RELEASE_DURATION,
            "rng_calls": 0,
            "scientific_seed_instantiation": False,
            "targets": list(TARGETS),
            "training_presentations": len(PRESENTATION_ORDER),
            "zero_perturbation": True,
        },
        "controls": {
            "completed_labels": completion_control,
            "ideal_algebra": algebra,
            "ideal_map": map_receipts["A_STAR"],
            "ideal_transport": transport["A_STAR"],
            "zero_transport": transport["A0"],
        },
        "diagnostic_id": DIAGNOSTIC_ID,
        "dynamics_cells": dynamics,
        "rule_receipts": {
            rule: {
                **training_receipts[rule],
                "map": map_receipts[rule],
                "rule_pass": rule_pass[rule],
                "transport_pass": transport[rule],
            }
            for rule in RULE_NAMES
        },
        "schema": SCHEMA,
        "scientific_credit": False,
        "status": "diagnostic_complete",
        "terminal_token": terminal,
        "training_replay": {
            "baseline_association_sha256": cue.association_digest(replay.baseline),
            "endpoint_replay_matches": replay.replay_matches,
            "presentations": list(replay.records),
        },
    }
    require(cue.all_finite(result), "rule probe contains unsupported/nonfinite evidence")
    require(time.monotonic() < deadline, "rule probe exceeded internal wall")
    return result
