"""Frozen seedless P2/P4 output-latch by coupling factorial.

Every diagnostic branch begins at an exact predecessor teacher endpoint.  The
only new completion mechanisms are persistence of the already-present
pre-presentation association field and a seven-cell local teacher-phase trace.
Fresh recall always starts at full h_d and never receives the trace.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from statistics import median
import time
from typing import Any, Mapping, Sequence

import numpy as np

from experiments.lm_core.nursery_cue_association_completion_gate_v1 import (
    model as completion,
)


cue = completion.cue
predecessor = completion.predecessor

DIAGNOSTIC_ID = "NURSERY_CUE_ASSOCIATION_OUTPUT_LATCH_FACTORIAL_V1"
SCHEMA = "nursery-cue-association-output-latch-factorial-v1-diagnostic-v1"
PREFIXES = (2, 4)
COMPLETION_ARMS = ("A20", "S20", "D40", "C20", "L20", "CL20")
FACTORIAL_ARMS = ("S20", "C20", "L20", "CL20")
FIELD_NAMES = ("D40", "C20", "L20", "CL20")
CONDITIONS = ("correct", "no_cue")
PAIR_ORDER = tuple(
    (prefix, target, distractor)
    for prefix in PREFIXES
    for target in range(1, prefix + 1)
    for distractor in range(1, prefix + 1)
    if target != distractor
)
NO_CUE_ORDER = tuple(
    (prefix, distractor)
    for prefix in PREFIXES
    for distractor in range(1, prefix + 1)
)

COMPLETION_DURATION = 20.0
LONG_COMPLETION_DURATION = 40.0
PULSE_DURATION = 20.0
RELEASE_DURATION = 20.0
LATCH_STRENGTH = 8.0
COUPLING_STRENGTH = 8.0
ENDPOINT_ERROR_MAX = 0.25
FIDELITY_MIN = 0.75
FIDELITY_DROP_MAX = 0.05
COMPARATOR_ADVANTAGE_MIN = 0.30
FALSE_TARGET_FIDELITY_MAX = 0.25
MAP_CROSSTALK_MAX = 0.25
MAP_GAIN_MIN = 0.75
NORM_MULTIPLIER_MAX = 2.0
ALGEBRA_TOLERANCE = 1e-12

EXPECTED_TEACHER_ENDPOINT_COUNT = 24
EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT = 144
EXPECTED_DYNAMIC_CELL_COUNT = 80
EXPECTED_DYNAMIC_ENDPOINT_RECEIPT_COUNT = 160
EXPECTED_TOTAL_ENDPOINT_RECEIPT_COUNT = 328

TERMINAL_TOKENS = (
    "INVALID_OUTPUT_LATCH_FACTORIAL",
    "FROZEN_TEACHER_ENDPOINT_REPLAY_MISMATCH",
    "AUTONOMOUS_SOURCE_HELD_REPLAY_MISMATCH",
    "SOURCE_HELD_40S_MIDPOINT_MISMATCH",
    "INHERITED_HD_BLS_CONTROL_BINDING_MISMATCH",
    "LOCAL_TEACHER_LATCH_CONTRACT_FAILED",
    "COMPLETION_CNLMS_UPDATE_FAILED",
    "P2_MECHANISM_NONREGRESSION_FAILED",
    "SOURCE_HELD_40S_DURATION_REPAIR_SUPPORTED",
    "SOURCE_HELD_DURATION_EFFECT_AMBIGUOUS",
    "COUPLING_AND_LATCH_INDEPENDENTLY_SUFFICIENT",
    "CONTINUED_SOURCE_OUTPUT_COUPLING_REPAIR_SUPPORTED",
    "OUTPUT_TEACHER_LATCH_REPAIR_SUPPORTED",
    "COUPLING_LATCH_SYNERGY_REQUIRED",
    "OUTPUT_LATCH_PASSAGE_NO_COMMAND_MAP",
    "OUTPUT_LATCH_MAP_NO_DYNAMIC_TRANSPORT",
    "OUTPUT_TEACHER_LATCH_FAILED",
    "MECHANISM_NOT_LOCALIZED",
)


class OutputLatchError(RuntimeError):
    """A frozen output-latch factorial invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise OutputLatchError(message)


def phasors(state: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    return predecessor.phasors(state)


def update_cnlms(
    association: np.ndarray, state: np.ndarray
) -> tuple[np.ndarray, float]:
    """Literal seven-times-outer over x-H-x CNLMS update, mu=1."""

    source, output = phasors(state)
    matrix = np.asarray(association, dtype=np.complex128)
    require(matrix.shape == (cue.N_OUTPUT, cue.N_SOURCE), "CNLMS shape drift")
    prediction = matrix @ source / float(cue.N_SOURCE)
    denominator = float(np.vdot(source, source).real)
    require(
        abs(denominator - cue.N_SOURCE) <= ALGEBRA_TOLERANCE,
        "CNLMS source norm drift",
    )
    result = matrix + (
        cue.N_SOURCE
        * np.outer(output - prediction, np.conj(source))
        / denominator
    )
    residual = float(
        np.linalg.norm(result @ source / cue.N_SOURCE - output)
        / math.sqrt(cue.N_OUTPUT)
    )
    require(residual <= ALGEBRA_TOLERANCE, "CNLMS interpolation failed")
    return result, residual


def common_hd_initial(distractor: int) -> np.ndarray:
    return completion.common_hd_initial(distractor)


def effect_gate(fidelity_lift: float, paired_advantage: float) -> bool:
    """Inclusive causal-effect gate with no tolerance widening."""

    return bool(
        fidelity_lift >= COMPARATOR_ADVANTAGE_MIN
        and paired_advantage >= COMPARATOR_ADVANTAGE_MIN
    )


def release_drop_gate(drop: float) -> bool:
    """Inclusive release-drop gate with no tolerance widening."""

    return bool(drop <= FIDELITY_DROP_MAX)


def map_target_gate(*, signed_gain: float, error: float, crosstalk: float) -> bool:
    """Inclusive canonical-map gate with no tolerance widening."""

    return bool(
        signed_gain >= MAP_GAIN_MIN
        and error <= ENDPOINT_ERROR_MAX
        and crosstalk <= MAP_CROSSTALK_MAX
    )


def association_norm_gate(norm: float, limit: float) -> bool:
    """Inclusive hard norm bound with no tolerance widening."""

    return bool(norm <= limit)


def duration_terminal_flags(
    repair_pass: Mapping[str, bool]
) -> tuple[bool, bool]:
    """Return exclusive-duration support and D-plus-20s ambiguity flags."""

    any_twenty = any(bool(repair_pass[field]) for field in ("C20", "L20", "CL20"))
    duration = bool(repair_pass["D40"])
    return bool(duration and not any_twenty), bool(duration and any_twenty)


def latch_chain_stage(
    *, passage: bool, command_map: bool, transport: bool
) -> dict[str, bool]:
    """Build one branch-local monotone passage-to-map-to-transport chain."""

    stage_passage = bool(passage)
    stage_map = bool(stage_passage and command_map)
    stage_transport = bool(stage_map and transport)
    return {
        "passage": stage_passage,
        "map": stage_map,
        "transport": stage_transport,
    }


def aggregate_latch_chains(
    chains: Mapping[str, Mapping[str, bool]]
) -> tuple[bool, bool, bool]:
    """Aggregate only already-monotone per-branch chains."""

    require(tuple(chains) == ("L20", "CL20"), "latch chain arm drift")
    return (
        any(bool(row["passage"]) for row in chains.values()),
        any(bool(row["map"]) for row in chains.values()),
        any(bool(row["transport"]) for row in chains.values()),
    )


def _carrier_envelope(carrier: cue.Carrier) -> tuple[np.ndarray, np.ndarray, bool]:
    return completion._carrier_envelope(carrier)


def _source_compact(state: np.ndarray, prefix: int, requested: int) -> dict[str, Any]:
    return completion._source_compact(state, prefix, requested)


def _output_compact(state: np.ndarray, prefix: int, requested: int) -> dict[str, Any]:
    return completion._output_compact(state, prefix, requested)


def local_teacher_trace(teacher_state: np.ndarray) -> np.ndarray:
    """Capture exactly seven local teacher-channel phases as unit phasors."""

    state = np.asarray(teacher_state, dtype=np.float64)
    require(state.shape == (cue.N,), "teacher trace source shape drift")
    trace = np.exp(1j * state[cue.N_SOURCE :])
    require(trace.shape == (cue.N_OUTPUT,), "teacher trace width drift")
    require(
        float(np.max(np.abs(np.abs(trace) - 1.0))) <= ALGEBRA_TOLERANCE,
        "teacher trace lost unit modulus",
    )
    return trace


def trace_digest(trace: np.ndarray) -> str:
    value = np.asarray(trace, dtype=np.complex128)
    require(value.shape == (cue.N_OUTPUT,), "trace digest shape drift")
    return cue.digest_float64(np.stack((value.real, value.imag), axis=-1))


def _latch_target(trace: np.ndarray) -> np.ndarray:
    """Convert only the seven stored local phasors into an output drift target."""

    value = np.asarray(trace, dtype=np.complex128)
    require(value.shape == (cue.N_OUTPUT,), "latch trace shape drift")
    target = np.zeros(cue.N, dtype=np.float64)
    target[cue.N_SOURCE :] = np.angle(value)
    return target


def factorial_completions(
    transient: np.ndarray,
    carrier: cue.Carrier,
    source_cue: np.ndarray,
    baseline_association: np.ndarray,
    teacher_trace: np.ndarray,
    *,
    deadline: float,
) -> dict[str, np.ndarray]:
    """Run C20/L20/CL20 without accepting a target id or target bank."""

    source = np.asarray(source_cue, dtype=np.float64)
    require(source.shape == (cue.N_SOURCE,), "source-only cue shape drift")
    cue_target = np.zeros(cue.N, dtype=np.float64)
    cue_target[: cue.N_SOURCE] = source
    row, active, additive = _carrier_envelope(carrier)
    latch_target = _latch_target(teacher_trace)
    count = 3
    states = cue.evolve_association_rk4_batched(
        np.repeat(np.asarray(transient)[None, :], count, axis=0),
        np.repeat(row[None, ...], count, axis=0),
        np.repeat(active[None, ...], count, axis=0),
        np.full(count, additive, dtype=bool),
        np.stack(
            (
                baseline_association,
                cue.zero_association(),
                baseline_association,
            )
        ),
        duration=COMPLETION_DURATION,
        cue_targets=np.repeat(cue_target[None, :], count, axis=0),
        cue_strengths=np.full(count, cue.CUE_STRENGTH, dtype=np.float64),
        source_masks=np.ones((count, cue.N_SOURCE), dtype=np.float64),
        association_strengths=np.asarray(
            (COUPLING_STRENGTH, 0.0, COUPLING_STRENGTH),
            dtype=np.float64,
        ),
        output_targets=np.repeat(latch_target[None, :], count, axis=0),
        output_clamp_strengths=np.asarray(
            (0.0, LATCH_STRENGTH, LATCH_STRENGTH),
            dtype=np.float64,
        ),
        deadline=deadline,
    )
    return {name: states[index] for index, name in enumerate(("C20", "L20", "CL20"))}


@dataclass(frozen=True)
class ReplayData:
    associations: Mapping[str, np.ndarray]
    states: Mapping[str, tuple[np.ndarray, ...]]
    prefix: int
    records: tuple[dict[str, Any], ...]
    teacher_replay_matches: bool
    predecessor_replay_matches: bool
    d40_midpoint_matches: bool
    local_latch_contract_pass: bool


def replay_factorial(
    prefix: int,
    *,
    deadline: float,
    predecessor_fixtures: Mapping[str, Any],
) -> ReplayData:
    """Replay one immutable teacher stream and branch only after each transient."""

    require(prefix in PREFIXES, "factorial prefix drift")
    carrier = cue.shared_carrier(prefix)
    carrier_digest = carrier.bank.digest()
    baseline_crm = cue.zero_association()
    learned = {arm: cue.zero_association() for arm in COMPLETION_ARMS}
    arm_states: dict[str, list[np.ndarray]] = {arm: [] for arm in COMPLETION_ARMS}
    records: list[dict[str, Any]] = []
    presentation = 0
    latch_contract = True
    midpoint_match = True
    for clamp_strength in cue.TRAIN_TARGET_CLAMP_SCHEDULE:
        for target in range(1, prefix + 1):
            require(time.monotonic() < deadline, "factorial teacher replay exceeded wall")
            presentation += 1
            distractor = target % prefix + 1
            source_target = cue.harmonic_state(target)
            trace = local_teacher_trace(source_target)
            latch_contract = bool(
                latch_contract
                and trace.shape == (cue.N_OUTPUT,)
                and float(np.max(np.abs(np.abs(trace) - 1.0))) <= ALGEBRA_TOLERANCE
            )
            baseline_before = baseline_crm.copy()
            initial = cue.cue_initial_state(
                target, distractor, np.zeros(cue.N, dtype=np.float64)
            )
            row, active, additive = _carrier_envelope(carrier)
            transient = cue.evolve_association_rk4_batched(
                initial[None, :],
                row[None, ...],
                active[None, ...],
                np.asarray([additive], dtype=bool),
                baseline_before[None, ...],
                duration=cue.TRAIN_STAGE_DURATION,
                cue_targets=source_target[None, :],
                cue_strengths=np.asarray([cue.CUE_STRENGTH], dtype=np.float64),
                source_masks=np.ones((1, cue.N_SOURCE), dtype=np.float64),
                association_strengths=np.asarray(
                    [cue.ASSOCIATION_DRIVE_STRENGTH], dtype=np.float64
                ),
                output_targets=source_target[None, :],
                output_clamp_strengths=np.asarray([clamp_strength], dtype=np.float64),
                deadline=deadline,
            )[0]
            a20, autonomous_label = cue.completion_gated_observation(
                transient, carrier, deadline=deadline
            )
            s20 = completion.source_held_completion(
                transient, carrier, target, deadline=deadline
            )
            d40 = completion.source_held_completion(
                s20, carrier, target, deadline=deadline
            )
            factorial = factorial_completions(
                transient,
                carrier,
                source_target[: cue.N_SOURCE].copy(),
                baseline_before,
                trace,
                deadline=deadline,
            )
            endpoints = {
                "A20": a20,
                "S20": s20,
                "D40": d40,
                **factorial,
            }
            baseline_crm += (autonomous_label - baseline_crm) / float(presentation)
            branch_receipts: dict[str, Any] = {}
            for arm in COMPLETION_ARMS:
                learned[arm], residual = update_cnlms(learned[arm], endpoints[arm])
                branch_receipts[arm] = {
                    "association_sha256_after": cue.association_digest(learned[arm]),
                    "interpolation_residual": residual,
                    "output": _output_compact(endpoints[arm], prefix, target),
                    "source": _source_compact(endpoints[arm], prefix, target),
                    "state_sha256": cue.digest_float64(endpoints[arm]),
                }
                arm_states[arm].append(endpoints[arm])
            branch_receipts["D40"]["midpoint_state_sha256"] = cue.digest_float64(s20)
            midpoint_match = bool(
                midpoint_match
                and branch_receipts["D40"]["midpoint_state_sha256"]
                == branch_receipts["S20"]["state_sha256"]
            )
            records.append(
                {
                    "baseline_association_sha256_before": cue.association_digest(
                        baseline_before
                    ),
                    "baseline_association_sha256_after": cue.association_digest(
                        baseline_crm
                    ),
                    "branches": branch_receipts,
                    "clamp_strength": float(clamp_strength),
                    "distractor": distractor,
                    "presentation": presentation,
                    "target": target,
                    "teacher_trace_sha256": trace_digest(trace),
                    "transient_endpoint_sha256": cue.digest_float64(transient),
                }
            )
    actual_transient = tuple(row["transient_endpoint_sha256"] for row in records)
    actual_a20 = tuple(row["branches"]["A20"]["state_sha256"] for row in records)
    actual_s20 = tuple(row["branches"]["S20"]["state_sha256"] for row in records)
    teacher_match = bool(
        actual_transient
        == tuple(predecessor_fixtures["transient_endpoint_digests"])
        and cue.association_digest(baseline_crm)
        == predecessor_fixtures["baseline_crm_digest"]
    )
    predecessor_match = bool(
        actual_a20
        == tuple(predecessor_fixtures["a20_completion_digests"])
        and actual_s20
        == tuple(predecessor_fixtures["s20_completion_digests"])
        and cue.association_digest(learned["A20"])
        == predecessor_fixtures["a20_cnlms_digest"]
        and cue.association_digest(learned["S20"])
        == predecessor_fixtures["s20_cnlms_digest"]
    )
    require(carrier.bank.digest() == carrier_digest, "factorial mutated memory carrier")
    return ReplayData(
        associations={arm: learned[arm] for arm in COMPLETION_ARMS},
        states={arm: tuple(arm_states[arm]) for arm in COMPLETION_ARMS},
        prefix=prefix,
        records=tuple(records),
        teacher_replay_matches=teacher_match,
        predecessor_replay_matches=predecessor_match,
        d40_midpoint_matches=midpoint_match,
        local_latch_contract_pass=latch_contract,
    )


def completion_metrics(
    states: Sequence[np.ndarray],
    records: Sequence[Mapping[str, Any]],
    prefix: int,
    arm: str,
    association: np.ndarray,
) -> dict[str, Any]:
    require(arm in COMPLETION_ARMS, "completion arm drift")
    require(len(states) == len(records) == 4 * prefix, "completion census drift")
    source_pass: list[bool] = []
    output_pass: list[bool] = []
    source_errors: list[float] = []
    output_errors: list[float] = []
    residuals: list[float] = []
    representatives: list[np.ndarray] = []
    for state, record in zip(states, records, strict=True):
        target = int(record["target"])
        source = predecessor.source_receipt(state, prefix, target)
        output = predecessor.endpoint_receipt(state, prefix, target)
        source_pass.append(
            bool(source["requested_correct"])
            and float(source["requested_error"]) <= ENDPOINT_ERROR_MAX
        )
        output_pass.append(bool(output["requested_endpoint_pass"]))
        source_errors.append(float(source["requested_error"]))
        output_errors.append(float(output["output_requested_error"]))
        x, y = phasors(state)
        residuals.append(
            float(
                np.linalg.norm(association @ x / cue.N_SOURCE - y)
                / math.sqrt(cue.N_OUTPUT)
            )
        )
    representative_valid = True
    for target in range(1, prefix + 1):
        rows = [
            phasors(state)[0]
            for state, record in zip(states, records, strict=True)
            if int(record["target"]) == target
        ]
        circular = np.mean(np.stack(rows), axis=0)
        if float(np.min(np.abs(circular))) <= ALGEBRA_TOLERANCE:
            representative_valid = False
            circular = np.ones(cue.N_SOURCE, dtype=np.complex128)
        representatives.append(circular / np.abs(circular))
    matrix = np.stack(representatives, axis=1)
    gram = np.conj(matrix).T @ matrix / cue.N_SOURCE
    singular = np.linalg.svd(matrix / math.sqrt(cue.N_SOURCE), compute_uv=False)
    rank = int(np.count_nonzero(singular > ALGEBRA_TOLERANCE))
    off_diagonal = gram - np.diag(np.diag(gram))
    coherence = float(np.max(np.abs(off_diagonal)))
    source_fidelity = sum(source_pass) / len(source_pass)
    output_fidelity = sum(output_pass) / len(output_pass)
    residual_fidelity = sum(value <= ENDPOINT_ERROR_MAX for value in residuals) / len(
        residuals
    )
    return {
        "arm": arm,
        "final_fit_fidelity": residual_fidelity,
        "final_fit_pass": bool(
            residual_fidelity >= FIDELITY_MIN
            and median(residuals) <= ENDPOINT_ERROR_MAX
        ),
        "final_fit_residual_median": float(median(residuals)),
        "geometry_pass": bool(
            representative_valid and rank == prefix and coherence <= MAP_CROSSTALK_MAX
        ),
        "gram_abs": [[float(abs(value)) for value in row] for row in gram],
        "gram_rank": rank,
        "max_off_diagonal_coherence": coherence,
        "output_error_median": float(median(output_errors)),
        "output_fidelity": output_fidelity,
        "output_latch_pass": bool(
            output_fidelity >= FIDELITY_MIN
            and median(output_errors) <= ENDPOINT_ERROR_MAX
        ),
        "representative_valid": representative_valid,
        "singular_values": [float(value) for value in singular],
        "source_control_pass": bool(
            source_fidelity >= FIDELITY_MIN
            and median(source_errors) <= ENDPOINT_ERROR_MAX
        ),
        "source_error_median": float(median(source_errors)),
        "source_fidelity": source_fidelity,
    }


def static_field_metrics(prefix: int, association: np.ndarray) -> dict[str, Any]:
    result = completion.static_field_metrics(prefix, association)
    limit = NORM_MULTIPLIER_MAX * cue.N_SOURCE * math.sqrt(prefix)
    bounded = association_norm_gate(
        float(result["association_frobenius_norm"]), limit
    )
    command = all(
        map_target_gate(
            signed_gain=float(row["signed_target_gain"]),
            error=float(row["response_error"]),
            crosstalk=float(row["cross_leakage_ratio"]),
        )
        for row in result["targets"]
    )
    s0_pass = float(result["s0_response_norm"]) <= MAP_CROSSTALK_MAX
    result["association_norm_limit"] = float(limit)
    result["bounded_norm_pass"] = bool(bounded)
    result["command_map_pass"] = bool(command)
    result["s0_leakage_pass"] = bool(s0_pass)
    result["map_pass"] = bool(command and s0_pass and bounded)
    return result


def _append_dynamic_cell(
    *,
    prefix: int,
    requested: int,
    distractor: int,
    field: str,
    condition: str,
    association: np.ndarray,
    initial: list[np.ndarray],
    carriers: list[cue.Carrier],
    matrices: list[np.ndarray],
    cue_targets: list[np.ndarray],
    cue_strengths: list[float],
    metadata: list[dict[str, Any]],
) -> None:
    state = common_hd_initial(distractor)
    require(
        float(cue.relational_error(state, cue.harmonic_state(distractor)))
        <= ALGEBRA_TOLERANCE,
        "dynamic initial state is not full h_d",
    )
    initial.append(state)
    carriers.append(cue.shared_carrier(prefix))
    matrices.append(association)
    cue_targets.append(
        cue.harmonic_state(requested)
        if condition == "correct"
        else np.zeros(cue.N, dtype=np.float64)
    )
    cue_strengths.append(cue.CUE_STRENGTH if condition == "correct" else 0.0)
    metadata.append(
        {
            "association_sha256": cue.association_digest(association),
            "condition": condition,
            "distractor": distractor,
            "field": field,
            "initial_address": distractor,
            "initial_sha256": cue.digest_float64(state),
            "prefix": prefix,
            "requested_address": requested,
        }
    )


def evaluate_dynamics(
    associations: Mapping[int, Mapping[str, np.ndarray]], *, deadline: float
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Run exactly 56 correct and 24 deduplicated no-cue h_d cells."""

    initial: list[np.ndarray] = []
    carriers: list[cue.Carrier] = []
    matrices: list[np.ndarray] = []
    cue_targets: list[np.ndarray] = []
    cue_strengths: list[float] = []
    metadata: list[dict[str, Any]] = []
    for prefix, target, distractor in PAIR_ORDER:
        for field in FIELD_NAMES:
            _append_dynamic_cell(
                prefix=prefix,
                requested=target,
                distractor=distractor,
                field=field,
                condition="correct",
                association=associations[prefix][field],
                initial=initial,
                carriers=carriers,
                matrices=matrices,
                cue_targets=cue_targets,
                cue_strengths=cue_strengths,
                metadata=metadata,
            )
    for prefix, distractor in NO_CUE_ORDER:
        for field in FIELD_NAMES:
            _append_dynamic_cell(
                prefix=prefix,
                requested=distractor,
                distractor=distractor,
                field=field,
                condition="no_cue",
                association=associations[prefix][field],
                initial=initial,
                carriers=carriers,
                matrices=matrices,
                cue_targets=cue_targets,
                cue_strengths=cue_strengths,
                metadata=metadata,
            )
    count = len(metadata)
    require(count == EXPECTED_DYNAMIC_CELL_COUNT, "dynamic cell census drift")
    rows: list[np.ndarray] = []
    active: list[np.ndarray] = []
    additive: list[bool] = []
    for carrier in carriers:
        row, mask, kind = _carrier_envelope(carrier)
        rows.append(row)
        active.append(mask)
        additive.append(kind)
    pulse = cue.evolve_association_rk4_batched(
        np.stack(initial),
        np.stack(rows),
        np.stack(active),
        np.asarray(additive, dtype=bool),
        np.stack(matrices),
        duration=PULSE_DURATION,
        cue_targets=np.stack(cue_targets),
        cue_strengths=np.asarray(cue_strengths, dtype=np.float64),
        source_masks=np.ones((count, cue.N_SOURCE), dtype=np.float64),
        association_strengths=np.full(
            count, cue.ASSOCIATION_DRIVE_STRENGTH, dtype=np.float64
        ),
        deadline=deadline,
    )
    release = cue.v2.evolve_rk4_batched_carriers(
        pulse,
        np.stack(rows),
        np.stack(active),
        np.asarray(additive, dtype=bool),
        duration=RELEASE_DURATION,
        dt=cue.DT,
        deadline=deadline,
    )
    internal: list[dict[str, Any]] = []
    compact: list[dict[str, Any]] = []
    for record, pulse_state, release_state in zip(
        metadata, pulse, release, strict=True
    ):
        prefix = int(record["prefix"])
        requested = int(record["requested_address"])
        pulse_full = predecessor.endpoint_receipt(pulse_state, prefix, requested)
        release_full = predecessor.endpoint_receipt(release_state, prefix, requested)
        internal.append(
            {**record, "pulse_full": pulse_full, "release_full": release_full}
        )
        compact.append(
            {
                **record,
                "pulse_endpoint": _output_compact(pulse_state, prefix, requested),
                "release_endpoint": _output_compact(
                    release_state, prefix, requested
                ),
            }
        )
    return internal, compact


def _condition_rows(
    cells: Sequence[Mapping[str, Any]], prefix: int, field: str, condition: str
) -> list[Mapping[str, Any]]:
    rows = [
        row
        for row in cells
        if row["condition"] == condition
        and int(row["prefix"]) == prefix
        and row["field"] == field
    ]
    expected = prefix * (prefix - 1) if condition == "correct" else prefix
    require(len(rows) == expected, f"{condition} dynamic census drift")
    return rows


def summarize_dynamics(
    cells: Sequence[Mapping[str, Any]], prefix: int, field: str
) -> dict[str, Any]:
    correct = _condition_rows(cells, prefix, field, "correct")
    no_cue = _condition_rows(cells, prefix, field, "no_cue")
    no_cue_by_distractor = {int(row["distractor"]): row for row in no_cue}
    pulse_pass = [bool(row["pulse_full"]["requested_endpoint_pass"]) for row in correct]
    release_pass = [
        bool(row["release_full"]["requested_endpoint_pass"]) for row in correct
    ]
    pulse_errors = [float(row["pulse_full"]["output_requested_error"]) for row in correct]
    release_errors = [
        float(row["release_full"]["output_requested_error"]) for row in correct
    ]
    versus_no_cue: list[float] = []
    for row in correct:
        target = int(row["requested_address"])
        distractor = int(row["distractor"])
        error = float(row["pulse_full"]["output_requested_error"])
        no_cue_error = predecessor.selected_error(
            no_cue_by_distractor[distractor]["pulse_full"], target
        )
        versus_no_cue.append(1.0 - error / max(no_cue_error, 1e-15))
    pulse_fidelity = sum(pulse_pass) / len(pulse_pass)
    release_fidelity = sum(release_pass) / len(release_pass)
    correct_pass = bool(
        pulse_fidelity >= FIDELITY_MIN
        and median(pulse_errors) <= ENDPOINT_ERROR_MAX
        and release_fidelity >= FIDELITY_MIN
        and median(release_errors) <= ENDPOINT_ERROR_MAX
        and release_drop_gate(pulse_fidelity - release_fidelity)
        and median(versus_no_cue) >= COMPARATOR_ADVANTAGE_MIN
    )
    no_cue_pulse_pass = [
        bool(row["pulse_full"]["requested_endpoint_pass"]) for row in no_cue
    ]
    no_cue_release_pass = [
        bool(row["release_full"]["requested_endpoint_pass"]) for row in no_cue
    ]
    no_cue_pulse_errors = [
        float(row["pulse_full"]["output_requested_error"]) for row in no_cue
    ]
    no_cue_release_errors = [
        float(row["release_full"]["output_requested_error"]) for row in no_cue
    ]
    false_targets: list[bool] = []
    for row in no_cue:
        distractor = int(row["distractor"])
        for target in range(1, prefix + 1):
            if target != distractor:
                false_targets.append(
                    predecessor.selected_pass(row["release_full"], target)
                )
    no_cue_pulse_fidelity = sum(no_cue_pulse_pass) / len(no_cue_pulse_pass)
    no_cue_release_fidelity = sum(no_cue_release_pass) / len(no_cue_release_pass)
    false_target_fidelity = sum(false_targets) / len(false_targets)
    no_cue_pass = bool(
        no_cue_pulse_fidelity >= FIDELITY_MIN
        and median(no_cue_pulse_errors) <= ENDPOINT_ERROR_MAX
        and no_cue_release_fidelity >= FIDELITY_MIN
        and median(no_cue_release_errors) <= ENDPOINT_ERROR_MAX
        and false_target_fidelity <= FALSE_TARGET_FIDELITY_MAX
    )
    return {
        "correct": {
            "paired_advantage_over_no_cue": float(median(versus_no_cue)),
            "passed": correct_pass,
            "pulse_error_median": float(median(pulse_errors)),
            "pulse_fidelity": pulse_fidelity,
            "release_error_median": float(median(release_errors)),
            "release_fidelity": release_fidelity,
            "release_fidelity_drop": pulse_fidelity - release_fidelity,
        },
        "dynamic_pass": bool(correct_pass and no_cue_pass),
        "field": field,
        "no_cue": {
            "false_requested_target_fidelity": false_target_fidelity,
            "passed": no_cue_pass,
            "pulse_distractor_error_median": float(median(no_cue_pulse_errors)),
            "pulse_distractor_fidelity": no_cue_pulse_fidelity,
            "release_distractor_error_median": float(median(no_cue_release_errors)),
            "release_distractor_fidelity": no_cue_release_fidelity,
        },
        "prefix": prefix,
    }


def branch_effect(
    records: Sequence[Mapping[str, Any]], branch: str
) -> dict[str, Any]:
    require(branch in FIELD_NAMES, "effect branch drift")
    baseline_errors = [
        float(row["branches"]["S20"]["output"]["requested_error"])
        for row in records
    ]
    branch_errors = [
        float(row["branches"][branch]["output"]["requested_error"])
        for row in records
    ]
    baseline_fidelity = sum(
        bool(row["branches"]["S20"]["output"]["requested_pass"])
        for row in records
    ) / len(records)
    branch_fidelity = sum(
        bool(row["branches"][branch]["output"]["requested_pass"])
        for row in records
    ) / len(records)
    advantage = float(
        median(
            1.0 - candidate / max(baseline, 1e-15)
            for baseline, candidate in zip(
                baseline_errors, branch_errors, strict=True
            )
        )
    )
    lift = float(branch_fidelity - baseline_fidelity)
    return {
        "branch": branch,
        "fidelity_lift_over_s20": lift,
        "paired_error_advantage_over_s20": advantage,
        "passed": effect_gate(lift, advantage),
        "signal": bool(
            lift >= COMPARATOR_ADVANTAGE_MIN
            or advantage >= COMPARATOR_ADVANTAGE_MIN
        ),
    }


def branch_repair_pass(
    branch: str,
    training_metrics: Mapping[str, Mapping[str, Mapping[str, Any]]],
    field_maps: Mapping[str, Mapping[str, Mapping[str, Any]]],
    dynamics: Mapping[str, Mapping[str, Mapping[str, Any]]],
    effects: Mapping[str, Mapping[str, Mapping[str, Any]]],
) -> bool:
    require(branch in FIELD_NAMES, "repair branch drift")
    return bool(
        effects["4"][branch]["passed"]
        and all(
            training_metrics[str(prefix)][branch]["source_control_pass"]
            and training_metrics[str(prefix)][branch]["output_latch_pass"]
            and training_metrics[str(prefix)][branch]["geometry_pass"]
            and training_metrics[str(prefix)][branch]["final_fit_pass"]
            and field_maps[str(prefix)][branch]["map_pass"]
            and dynamics[str(prefix)][branch]["dynamic_pass"]
            for prefix in PREFIXES
        )
    )


def classifier(inputs: Mapping[str, Any]) -> str:
    if not bool(inputs.get("probe_valid")):
        return TERMINAL_TOKENS[0]
    if not bool(inputs.get("teacher_endpoint_replay_matches")):
        return TERMINAL_TOKENS[1]
    if not bool(inputs.get("predecessor_replay_matches")):
        return TERMINAL_TOKENS[2]
    if not bool(inputs.get("d40_midpoint_matches")):
        return TERMINAL_TOKENS[3]
    if not bool(inputs.get("inherited_controls_pass")):
        return TERMINAL_TOKENS[4]
    if not bool(inputs.get("local_latch_contract_pass")):
        return TERMINAL_TOKENS[5]
    if not bool(inputs.get("cnlms_update_pass")):
        return TERMINAL_TOKENS[6]
    if not bool(inputs.get("p2_nonregression_pass")):
        return TERMINAL_TOKENS[7]
    d40_full = bool(inputs.get("d40_full_repair"))
    c20_full = bool(inputs.get("coupling_repair_pass"))
    l20_full = bool(inputs.get("latch_repair_pass"))
    cl20_full = bool(inputs.get("combined_repair_pass"))
    any_twenty_full = bool(c20_full or l20_full or cl20_full)
    if d40_full and not any_twenty_full:
        return TERMINAL_TOKENS[8]
    if d40_full and any_twenty_full:
        return TERMINAL_TOKENS[9]
    if c20_full and l20_full:
        return TERMINAL_TOKENS[10]
    if c20_full:
        return TERMINAL_TOKENS[11]
    if l20_full:
        return TERMINAL_TOKENS[12]
    if cl20_full:
        return TERMINAL_TOKENS[13]
    if bool(inputs.get("latch_passage_pass")) and not bool(
        inputs.get("latch_map_pass")
    ):
        return TERMINAL_TOKENS[14]
    if bool(inputs.get("latch_map_pass")) and not bool(
        inputs.get("latch_dynamic_pass")
    ):
        return TERMINAL_TOKENS[15]
    if not bool(inputs.get("latch_passage_pass")):
        return TERMINAL_TOKENS[16]
    return TERMINAL_TOKENS[17]


def build_core(
    *,
    deadline: float,
    inherited_controls_pass: bool,
    predecessor_fixtures: Mapping[int, Mapping[str, Any]],
) -> dict[str, Any]:
    require(time.monotonic() < deadline, "factorial deadline already expired")
    cue.validate_graph()
    cue.validate_structural_census()
    require(tuple(sorted(predecessor_fixtures)) == PREFIXES, "fixture prefix drift")
    replays = {
        prefix: replay_factorial(
            prefix,
            deadline=deadline,
            predecessor_fixtures=predecessor_fixtures[prefix],
        )
        for prefix in PREFIXES
    }
    training_metrics: dict[str, dict[str, dict[str, Any]]] = {}
    field_maps: dict[str, dict[str, dict[str, Any]]] = {}
    associations: dict[int, dict[str, np.ndarray]] = {}
    effects: dict[str, dict[str, dict[str, Any]]] = {}
    for prefix, replay in replays.items():
        training_metrics[str(prefix)] = {
            arm: completion_metrics(
                replay.states[arm],
                replay.records,
                prefix,
                arm,
                replay.associations[arm],
            )
            for arm in COMPLETION_ARMS
        }
        associations[prefix] = {
            field: replay.associations[field] for field in FIELD_NAMES
        }
        field_maps[str(prefix)] = {
            field: static_field_metrics(prefix, associations[prefix][field])
            for field in FIELD_NAMES
        }
        effects[str(prefix)] = {
            field: branch_effect(replay.records, field) for field in FIELD_NAMES
        }
    internal_cells, compact_cells = evaluate_dynamics(
        associations, deadline=deadline
    )
    dynamics = {
        str(prefix): {
            field: summarize_dynamics(internal_cells, prefix, field)
            for field in FIELD_NAMES
        }
        for prefix in PREFIXES
    }
    repair_pass = {
        field: branch_repair_pass(
            field, training_metrics, field_maps, dynamics, effects
        )
        for field in FIELD_NAMES
    }
    teacher_match = all(replay.teacher_replay_matches for replay in replays.values())
    predecessor_match = all(
        replay.predecessor_replay_matches for replay in replays.values()
    )
    midpoint_match = all(replay.d40_midpoint_matches for replay in replays.values())
    latch_contract = all(
        replay.local_latch_contract_pass for replay in replays.values()
    )
    cnlms_update = all(
        float(record["branches"][arm]["interpolation_residual"])
        <= ALGEBRA_TOLERANCE
        for replay in replays.values()
        for record in replay.records
        for arm in COMPLETION_ARMS
    )
    p2_s20 = training_metrics["2"]["S20"]
    branch_p2_pass = {
        field: bool(
            training_metrics["2"][field]["source_control_pass"]
            and training_metrics["2"][field]["output_fidelity"]
            >= p2_s20["output_fidelity"] - FIDELITY_DROP_MAX
            and training_metrics["2"][field]["output_error_median"]
            <= ENDPOINT_ERROR_MAX
            and training_metrics["2"][field]["geometry_pass"]
            and training_metrics["2"][field]["final_fit_pass"]
            and field_maps["2"][field]["map_pass"]
            and dynamics["2"][field]["dynamic_pass"]
        )
        for field in FIELD_NAMES
    }
    # A failed intervention cannot mask a different candidate whose own P2
    # sentinel and P4 repair chain pass.  Terminal 8 fires only when no
    # candidate retains a valid P2 control.
    p2_nonregression = any(branch_p2_pass.values())
    duration_unique, duration_ambiguous = duration_terminal_flags(repair_pass)
    latch_candidates = ("L20", "CL20")
    latch_chain: dict[str, dict[str, bool]] = {}
    for field in latch_candidates:
        passage = bool(
            effects["4"][field]["passed"]
            and branch_p2_pass[field]
            and training_metrics["4"][field]["source_control_pass"]
            and training_metrics["4"][field]["output_latch_pass"]
        )
        command_map = bool(
            passage
            and all(
                training_metrics[str(prefix)][field]["geometry_pass"]
                and training_metrics[str(prefix)][field]["final_fit_pass"]
                and field_maps[str(prefix)][field]["map_pass"]
                for prefix in PREFIXES
            )
        )
        transport = bool(
            command_map
            and all(
                dynamics[str(prefix)][field]["dynamic_pass"]
                for prefix in PREFIXES
            )
        )
        latch_chain[field] = latch_chain_stage(
            passage=passage,
            command_map=command_map,
            transport=transport,
        )
    latch_passage, latch_map, latch_dynamic = aggregate_latch_chains(latch_chain)
    probe_valid = bool(
        len(PAIR_ORDER) == 14
        and len(NO_CUE_ORDER) == 6
        and sum(len(replay.records) for replay in replays.values())
        == EXPECTED_TEACHER_ENDPOINT_COUNT
        and len(compact_cells) == EXPECTED_DYNAMIC_CELL_COUNT
        and all(tuple(associations[prefix]) == FIELD_NAMES for prefix in PREFIXES)
        and cue.all_finite(compact_cells)
    )
    inputs = {
        "cnlms_update_pass": cnlms_update,
        "combined_repair_pass": repair_pass["CL20"],
        "coupling_repair_pass": repair_pass["C20"],
        "d40_full_repair": repair_pass["D40"],
        "d40_midpoint_matches": midpoint_match,
        "duration_effect_ambiguous": duration_ambiguous,
        "duration_repair_pass": duration_unique,
        "inherited_controls_pass": bool(inherited_controls_pass),
        "latch_dynamic_pass": latch_dynamic,
        "latch_map_pass": latch_map,
        "latch_passage_pass": latch_passage,
        "latch_repair_pass": repair_pass["L20"],
        "local_latch_contract_pass": latch_contract,
        "p2_nonregression_pass": p2_nonregression,
        "predecessor_replay_matches": predecessor_match,
        "probe_valid": probe_valid,
        "teacher_endpoint_replay_matches": teacher_match,
    }
    result = {
        "classification_inputs": inputs,
        "configuration": {
            "completion_arms": list(COMPLETION_ARMS),
            "completion_duration": COMPLETION_DURATION,
            "completion_endpoint_receipt_count": EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT,
            "conditions": list(CONDITIONS),
            "coupling_strength": COUPLING_STRENGTH,
            "dt": cue.DT,
            "dynamic_cell_count": len(compact_cells),
            "dynamic_endpoint_receipt_count": 2 * len(compact_cells),
            "factorial_arms": list(FACTORIAL_ARMS),
            "fields": list(FIELD_NAMES),
            "latch_cell_count": cue.N_OUTPUT,
            "latch_strength": LATCH_STRENGTH,
            "long_completion_duration": LONG_COMPLETION_DURATION,
            "no_dynamic_s0": True,
            "no_latch_at_recall": True,
            "output_limit_bytes": 512 * 1024,
            "rng_calls": 0,
            "scientific_seed_instantiation": False,
            "teacher_endpoint_count": sum(
                len(replay.records) for replay in replays.values()
            ),
            "total_endpoint_receipt_count": (
                sum(len(replay.records) for replay in replays.values())
                + EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT
                + 2 * len(compact_cells)
            ),
            "wall_seconds": 120,
            "zero_perturbation": True,
        },
        "controls": {
            "a20_s20_replay_matches": predecessor_match,
            "d40_midpoint_matches": midpoint_match,
            "inherited_hd_bls_control_pass": bool(inherited_controls_pass),
            "local_latch_contract_pass": latch_contract,
            "teacher_endpoint_replay_matches": teacher_match,
        },
        "diagnostic_id": DIAGNOSTIC_ID,
        "dynamics_cells": compact_cells,
        "dynamics_summary": dynamics,
        "factorial_effects": effects,
        "latch_branch_chain": latch_chain,
        "field_maps": field_maps,
        "schema": SCHEMA,
        "scientific_credit": False,
        "status": "diagnostic_complete",
        "terminal_token": classifier(inputs),
        "training": {
            str(prefix): {
                "arm_association_sha256": {
                    arm: cue.association_digest(replays[prefix].associations[arm])
                    for arm in COMPLETION_ARMS
                },
                "completion_metrics": training_metrics[str(prefix)],
                "d40_midpoint_matches": replays[prefix].d40_midpoint_matches,
                "local_latch_contract_pass": replays[
                    prefix
                ].local_latch_contract_pass,
                "predecessor_replay_matches": replays[
                    prefix
                ].predecessor_replay_matches,
                "presentations": list(replays[prefix].records),
                "teacher_replay_matches": replays[prefix].teacher_replay_matches,
            }
            for prefix in PREFIXES
        },
    }
    require(
        result["configuration"]["total_endpoint_receipt_count"]
        == EXPECTED_TOTAL_ENDPOINT_RECEIPT_COUNT,
        "total endpoint receipt census drift",
    )
    require(cue.all_finite(result), "factorial result contains unsupported evidence")
    require(time.monotonic() < deadline, "factorial exceeded internal wall")
    return result
