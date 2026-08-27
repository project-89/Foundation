"""Frozen seedless P2/P4 event-written decaying output-trace diagnostic.

The candidate is exactly one seven-complex-state exponential trace.  Source-
held no-trace, ideal latch, and BLS remain controls.  Fresh recall always
starts at a full carrier mode and never receives the teacher or trace.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from statistics import median
import time
from typing import Any, Mapping, Sequence

import numpy as np

from experiments.lm_core.nursery_cue_association_output_latch_factorial_v1 import (
    model as latch,
)


cue = latch.cue
completion = latch.completion
predecessor = latch.predecessor

DIAGNOSTIC_ID = "NURSERY_CUE_ASSOCIATION_DECAYING_TRACE_V1"
SCHEMA = "nursery-cue-association-decaying-trace-v1-diagnostic-v1"
PREFIXES = (2, 4)
COMPLETION_ARMS = ("S20", "E20", "L20")
FIELD_NAMES = ("S20", "E20", "L20", "BLS")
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
PULSE_DURATION = 20.0
RELEASE_DURATION = 20.0
TRACE_HALF_LIFE = COMPLETION_DURATION
TRACE_TAU = TRACE_HALF_LIFE / math.log(2.0)
TRACE_RHO = 2.0 ** (-cue.DT / TRACE_HALF_LIFE)
TRACE_RHO_HALF = math.sqrt(TRACE_RHO)
TRACE_STRENGTH = 8.0
TRACE_AUDIT_TIMES = (0.0, 5.0, 10.0, 20.0)
TRACE_EXPECTED_AMPLITUDES = tuple(
    2.0 ** (-value / TRACE_HALF_LIFE) for value in TRACE_AUDIT_TIMES
)
TRACE_INTEGRATED_EXPOSURE = TRACE_TAU * (
    1.0 - math.exp(-COMPLETION_DURATION / TRACE_TAU)
)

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
EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT = 72
EXPECTED_DYNAMIC_CELL_COUNT = 80
EXPECTED_DYNAMIC_ENDPOINT_RECEIPT_COUNT = 160
EXPECTED_TOTAL_ENDPOINT_RECEIPT_COUNT = 256

TERMINAL_TOKENS = (
    "INVALID_DECAYING_OUTPUT_TRACE_DIAGNOSTIC",
    "FROZEN_TEACHER_ENDPOINT_REPLAY_MISMATCH",
    "SOURCE_HELD_NO_LATCH_CONTROL_MISMATCH",
    "IDEAL_LATCH_CEILING_REPLAY_MISMATCH",
    "CARRIER_COMPATIBLE_HD_RETENTION_FAILED",
    "BOUNDED_BLS_CEILING_FAILED",
    "LOCAL_TRACE_WRITE_CONTRACT_FAILED",
    "LOCAL_TRACE_DECAY_CONTRACT_FAILED",
    "COMPLETION_CNLMS_UPDATE_FAILED",
    "P2_DECAYING_TRACE_NONREGRESSION_FAILED",
    "DECAYING_TRACE_COMPLETION_SOURCE_CONTROL_FAILED",
    "DECAYING_TRACE_COMPLETION_PASSAGE_FAILED",
    "DECAYING_TRACE_PASSAGE_NO_COMMAND_MAP",
    "DECAYING_TRACE_MAP_NO_DYNAMIC_TRANSPORT",
    "DECAYING_OUTPUT_ELIGIBILITY_TRACE_REPAIR_SUPPORTED",
    "MECHANISM_NOT_LOCALIZED",
)


class DecayingTraceError(RuntimeError):
    """A frozen decaying-trace invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise DecayingTraceError(message)


def phasors(state: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    return latch.phasors(state)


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
    return latch.common_hd_initial(distractor)


def effect_gate(fidelity_lift: float, paired_advantage: float) -> bool:
    return bool(
        fidelity_lift >= COMPARATOR_ADVANTAGE_MIN
        and paired_advantage >= COMPARATOR_ADVANTAGE_MIN
    )


def release_drop_gate(drop: float) -> bool:
    return bool(drop <= FIDELITY_DROP_MAX)


def map_target_gate(*, signed_gain: float, error: float, crosstalk: float) -> bool:
    return bool(
        signed_gain >= MAP_GAIN_MIN
        and error <= ENDPOINT_ERROR_MAX
        and crosstalk <= MAP_CROSSTALK_MAX
    )


def association_norm_gate(norm: float, limit: float) -> bool:
    return bool(norm <= limit)


def capture_local_teacher_trace(teacher_state: np.ndarray) -> np.ndarray:
    """Event-write seven local output-teacher phasors, without an address."""

    state = np.asarray(teacher_state, dtype=np.float64)
    require(state.shape == (cue.N,), "teacher trace source shape drift")
    captured = np.exp(1j * state[cue.N_SOURCE :])
    require(captured.shape == (cue.N_OUTPUT,), "teacher trace width drift")
    require(
        float(np.max(np.abs(np.abs(captured) - 1.0))) <= ALGEBRA_TOLERANCE,
        "teacher trace write lost unit modulus",
    )
    return captured


def trace_digest(trace: np.ndarray) -> str:
    value = np.asarray(trace, dtype=np.complex128)
    require(value.shape == (cue.N_OUTPUT,), "trace digest shape drift")
    return cue.digest_float64(np.stack((value.real, value.imag), axis=-1))


def trace_step(trace: np.ndarray) -> np.ndarray:
    """One exact exponential update; deliberately no modulus normalization."""

    value = np.asarray(trace, dtype=np.complex128)
    require(value.shape == (cue.N_OUTPUT,), "trace step shape drift")
    return TRACE_RHO * value


def _trace_target(captured: np.ndarray) -> np.ndarray:
    value = np.asarray(captured, dtype=np.complex128)
    require(value.shape == (cue.N_OUTPUT,), "trace target shape drift")
    target = np.zeros(cue.N, dtype=np.float64)
    target[cue.N_SOURCE :] = np.angle(value)
    return target


def _trace_contract(
    captured: np.ndarray, checkpoints: Mapping[float, np.ndarray]
) -> dict[str, Any]:
    amplitudes: list[float] = []
    phase_errors: list[float] = []
    sample_errors: list[float] = []
    monotone = True
    previous = math.inf
    for audit_time, expected in zip(
        TRACE_AUDIT_TIMES, TRACE_EXPECTED_AMPLITUDES, strict=True
    ):
        value = np.asarray(checkpoints[audit_time], dtype=np.complex128)
        amplitude = float(np.mean(np.abs(value)))
        spread = float(np.max(np.abs(np.abs(value) - amplitude)))
        phase_error = float(np.max(np.abs(np.angle(value * np.conj(captured)))))
        amplitudes.append(amplitude)
        phase_errors.append(phase_error)
        sample_errors.append(abs(amplitude - expected))
        monotone = bool(monotone and amplitude <= previous + ALGEBRA_TOLERANCE)
        previous = amplitude
        require(spread <= ALGEBRA_TOLERANCE, "trace cell amplitudes diverged")
    write_error = float(np.max(np.abs(np.abs(captured) - 1.0)))
    write_pass = bool(write_error <= ALGEBRA_TOLERANCE)
    decay_pass = bool(
        monotone
        and max(sample_errors) <= ALGEBRA_TOLERANCE
        and max(phase_errors) <= ALGEBRA_TOLERANCE
        and max(amplitudes) <= 1.0 + ALGEBRA_TOLERANCE
        and abs(amplitudes[-1] - 0.5) <= ALGEBRA_TOLERANCE
    )
    return {
        "amplitudes": amplitudes,
        "audit_times": list(TRACE_AUDIT_TIMES),
        "decay_pass": decay_pass,
        "integrated_exposure": TRACE_INTEGRATED_EXPOSURE,
        "max_drive": TRACE_STRENGTH * max(amplitudes),
        "monotone": monotone,
        "phase_error_max": max(phase_errors),
        "sample_error_max": max(sample_errors),
        "terminal_amplitude": amplitudes[-1],
        "terminal_trace_sha256": trace_digest(checkpoints[COMPLETION_DURATION]),
        "write_modulus_error_max": write_error,
        "write_pass": write_pass,
    }


def decaying_trace_completion(
    transient: np.ndarray,
    carrier: cue.Carrier,
    source_cue: np.ndarray,
    captured_trace: np.ndarray,
    *,
    deadline: float,
) -> tuple[np.ndarray, dict[str, Any]]:
    """Complete with one source-local cue and one event-written leaky trace."""

    source = np.asarray(source_cue, dtype=np.float64)
    captured = np.asarray(captured_trace, dtype=np.complex128)
    require(source.shape == (cue.N_SOURCE,), "source-only cue shape drift")
    require(captured.shape == (cue.N_OUTPUT,), "captured trace shape drift")
    require(
        float(np.max(np.abs(np.abs(captured) - 1.0))) <= ALGEBRA_TOLERANCE,
        "captured trace is not unit written",
    )
    cue_target = np.zeros(cue.N, dtype=np.float64)
    cue_target[: cue.N_SOURCE] = source
    output_target = _trace_target(captured)
    carrier_row, carrier_active, carrier_additive = latch._carrier_envelope(carrier)
    carrier_rows = carrier_row[None, ...]
    carrier_masks = carrier_active[None, ...]
    carrier_kinds = np.asarray([carrier_additive], dtype=bool)
    associations = cue.zero_association()[None, ...]
    cue_targets = cue_target[None, :]
    cue_strengths = np.asarray([cue.CUE_STRENGTH], dtype=np.float64)
    source_masks = np.ones((1, cue.N_SOURCE), dtype=np.float64)
    association_strengths = np.asarray([0.0], dtype=np.float64)
    output_targets = output_target[None, :]
    state = cue.wrap(np.asarray(transient, dtype=np.float64))[None, :]
    trace = captured.copy()
    steps = int(round(COMPLETION_DURATION / cue.DT))
    require(
        abs(steps * cue.DT - COMPLETION_DURATION) <= ALGEBRA_TOLERANCE,
        "completion is not an exact step multiple",
    )
    checkpoint_steps = {
        int(round(value / cue.DT)): value for value in TRACE_AUDIT_TIMES
    }
    checkpoints: dict[float, np.ndarray] = {0.0: trace.copy()}

    def drift(value: np.ndarray, local_trace: np.ndarray) -> np.ndarray:
        amplitudes = np.abs(local_trace)
        require(
            float(np.max(amplitudes) - np.min(amplitudes)) <= ALGEBRA_TOLERANCE,
            "trace amplitude is not cell local and uniform",
        )
        return cue.association_drift_batched(
            value,
            carrier_rows,
            carrier_masks,
            carrier_kinds,
            associations,
            cue_targets=cue_targets,
            cue_strengths=cue_strengths,
            source_masks=source_masks,
            association_strengths=association_strengths,
            output_targets=output_targets,
            output_clamp_strengths=np.asarray(
                [TRACE_STRENGTH * float(amplitudes[0])], dtype=np.float64
            ),
        )

    for step in range(steps):
        if step % 64 == 0:
            require(time.monotonic() < deadline, "decaying completion exceeded wall")
        half_trace = TRACE_RHO_HALF * trace
        end_trace = trace_step(trace)
        k1 = drift(state, trace)
        k2 = drift(cue.wrap(state + 0.5 * cue.DT * k1), half_trace)
        k3 = drift(cue.wrap(state + 0.5 * cue.DT * k2), half_trace)
        k4 = drift(cue.wrap(state + cue.DT * k3), end_trace)
        state = cue.wrap(
            state + (cue.DT / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        )
        trace = end_trace
        if step + 1 in checkpoint_steps:
            checkpoints[checkpoint_steps[step + 1]] = trace.copy()
    require(bool(np.isfinite(state).all()), "decaying completion became nonfinite")
    require(tuple(sorted(checkpoints)) == TRACE_AUDIT_TIMES, "trace audit census drift")
    return state[0], _trace_contract(captured, checkpoints)


def ideal_latch_completion(
    transient: np.ndarray,
    carrier: cue.Carrier,
    source_cue: np.ndarray,
    captured_trace: np.ndarray,
    *,
    deadline: float,
) -> np.ndarray:
    """Replay the exact constant-amplitude ideal latch ceiling."""

    source = np.asarray(source_cue, dtype=np.float64)
    captured = np.asarray(captured_trace, dtype=np.complex128)
    require(source.shape == (cue.N_SOURCE,), "ideal source cue shape drift")
    require(captured.shape == (cue.N_OUTPUT,), "ideal trace shape drift")
    cue_target = np.zeros(cue.N, dtype=np.float64)
    cue_target[: cue.N_SOURCE] = source
    row, active, additive = latch._carrier_envelope(carrier)
    return cue.evolve_association_rk4_batched(
        np.asarray(transient, dtype=np.float64)[None, :],
        row[None, ...],
        active[None, ...],
        np.asarray([additive], dtype=bool),
        cue.zero_association()[None, ...],
        duration=COMPLETION_DURATION,
        cue_targets=cue_target[None, :],
        cue_strengths=np.asarray([cue.CUE_STRENGTH], dtype=np.float64),
        source_masks=np.ones((1, cue.N_SOURCE), dtype=np.float64),
        association_strengths=np.asarray([0.0], dtype=np.float64),
        output_targets=_trace_target(captured)[None, :],
        output_clamp_strengths=np.asarray([TRACE_STRENGTH], dtype=np.float64),
        deadline=deadline,
    )[0]


@dataclass(frozen=True)
class ReplayData:
    associations: Mapping[str, np.ndarray]
    states: Mapping[str, tuple[np.ndarray, ...]]
    prefix: int
    records: tuple[dict[str, Any], ...]
    teacher_replay_matches: bool
    s20_replay_matches: bool
    l20_replay_matches: bool
    trace_write_contract_pass: bool
    trace_decay_contract_pass: bool


def replay_trace_branches(
    prefix: int,
    *,
    deadline: float,
    fixtures: Mapping[str, Any],
) -> ReplayData:
    """Replay one frozen teacher stream and branch only after each transient."""

    require(prefix in PREFIXES, "trace prefix drift")
    carrier = cue.shared_carrier(prefix)
    carrier_digest = carrier.bank.digest()
    baseline_crm = cue.zero_association()
    learned = {arm: cue.zero_association() for arm in COMPLETION_ARMS}
    states: dict[str, list[np.ndarray]] = {arm: [] for arm in COMPLETION_ARMS}
    records: list[dict[str, Any]] = []
    write_pass = True
    decay_pass = True
    presentation = 0
    for clamp_strength in cue.TRAIN_TARGET_CLAMP_SCHEDULE:
        for target in range(1, prefix + 1):
            require(time.monotonic() < deadline, "teacher replay exceeded wall")
            presentation += 1
            distractor = target % prefix + 1
            teacher_state = cue.harmonic_state(target)
            captured = capture_local_teacher_trace(teacher_state)
            initial = cue.cue_initial_state(
                target, distractor, np.zeros(cue.N, dtype=np.float64)
            )
            row, active, additive = latch._carrier_envelope(carrier)
            baseline_before = baseline_crm.copy()
            transient = cue.evolve_association_rk4_batched(
                initial[None, :],
                row[None, ...],
                active[None, ...],
                np.asarray([additive], dtype=bool),
                baseline_before[None, ...],
                duration=cue.TRAIN_STAGE_DURATION,
                cue_targets=teacher_state[None, :],
                cue_strengths=np.asarray([cue.CUE_STRENGTH], dtype=np.float64),
                source_masks=np.ones((1, cue.N_SOURCE), dtype=np.float64),
                association_strengths=np.asarray(
                    [cue.ASSOCIATION_DRIVE_STRENGTH], dtype=np.float64
                ),
                output_targets=teacher_state[None, :],
                output_clamp_strengths=np.asarray([clamp_strength], dtype=np.float64),
                deadline=deadline,
            )[0]
            # This autonomous observation advances only the immutable teacher
            # stream.  It is not a candidate branch and emits no receipt.
            _autonomous, autonomous_label = cue.completion_gated_observation(
                transient, carrier, deadline=deadline
            )
            s20 = completion.source_held_completion(
                transient, carrier, target, deadline=deadline
            )
            e20, trace_audit = decaying_trace_completion(
                transient,
                carrier,
                teacher_state[: cue.N_SOURCE].copy(),
                captured,
                deadline=deadline,
            )
            l20 = ideal_latch_completion(
                transient,
                carrier,
                teacher_state[: cue.N_SOURCE].copy(),
                captured,
                deadline=deadline,
            )
            endpoints = {"S20": s20, "E20": e20, "L20": l20}
            baseline_crm += (autonomous_label - baseline_crm) / float(presentation)
            branches: dict[str, Any] = {}
            for arm in COMPLETION_ARMS:
                learned[arm], residual = update_cnlms(learned[arm], endpoints[arm])
                branches[arm] = {
                    "association_sha256_after": cue.association_digest(learned[arm]),
                    "interpolation_residual": residual,
                    "output": latch._output_compact(endpoints[arm], prefix, target),
                    "source": latch._source_compact(endpoints[arm], prefix, target),
                    "state_sha256": cue.digest_float64(endpoints[arm]),
                }
                states[arm].append(endpoints[arm])
            write_pass = bool(write_pass and trace_audit["write_pass"])
            decay_pass = bool(decay_pass and trace_audit["decay_pass"])
            records.append(
                {
                    "baseline_association_sha256_after": cue.association_digest(
                        baseline_crm
                    ),
                    "baseline_association_sha256_before": cue.association_digest(
                        baseline_before
                    ),
                    "branches": branches,
                    "clamp_strength": float(clamp_strength),
                    "distractor": distractor,
                    "presentation": presentation,
                    "target": target,
                    "teacher_trace_sha256": trace_digest(captured),
                    "trace_audit": trace_audit,
                    "transient_endpoint_sha256": cue.digest_float64(transient),
                }
            )
    transient_digests = tuple(row["transient_endpoint_sha256"] for row in records)
    before_digests = tuple(
        row["baseline_association_sha256_before"] for row in records
    )
    after_digests = tuple(
        row["baseline_association_sha256_after"] for row in records
    )
    teacher_match = bool(
        transient_digests == tuple(fixtures["transient_endpoint_digests"])
        and before_digests == tuple(fixtures["baseline_before_digests"])
        and after_digests == tuple(fixtures["baseline_after_digests"])
    )
    s20_match = bool(
        tuple(row["branches"]["S20"]["state_sha256"] for row in records)
        == tuple(fixtures["s20_completion_digests"])
        and cue.association_digest(learned["S20"])
        == fixtures["s20_cnlms_digest"]
    )
    l20_match = bool(
        tuple(row["branches"]["L20"]["state_sha256"] for row in records)
        == tuple(fixtures["l20_completion_digests"])
        and cue.association_digest(learned["L20"])
        == fixtures["l20_cnlms_digest"]
    )
    require(carrier.bank.digest() == carrier_digest, "trace replay mutated carrier")
    return ReplayData(
        associations={arm: learned[arm] for arm in COMPLETION_ARMS},
        states={arm: tuple(states[arm]) for arm in COMPLETION_ARMS},
        prefix=prefix,
        records=tuple(records),
        teacher_replay_matches=teacher_match,
        s20_replay_matches=s20_match,
        l20_replay_matches=l20_match,
        trace_write_contract_pass=write_pass,
        trace_decay_contract_pass=decay_pass,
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
    coherence = float(np.max(np.abs(gram - np.diag(np.diag(gram)))))
    source_fidelity = sum(source_pass) / len(source_pass)
    output_fidelity = sum(output_pass) / len(output_pass)
    fit_fidelity = sum(value <= ENDPOINT_ERROR_MAX for value in residuals) / len(
        residuals
    )
    return {
        "arm": arm,
        "final_fit_fidelity": fit_fidelity,
        "final_fit_pass": bool(
            fit_fidelity >= FIDELITY_MIN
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
    result = latch.static_field_metrics(prefix, association)
    # Re-evaluate the gates locally so boundary behavior is source-custodied.
    command = all(
        map_target_gate(
            signed_gain=float(row["signed_target_gain"]),
            error=float(row["response_error"]),
            crosstalk=float(row["cross_leakage_ratio"]),
        )
        for row in result["targets"]
    )
    limit = NORM_MULTIPLIER_MAX * cue.N_SOURCE * math.sqrt(prefix)
    result["association_norm_limit"] = float(limit)
    result["bounded_norm_pass"] = association_norm_gate(
        float(result["association_frobenius_norm"]), limit
    )
    result["command_map_pass"] = bool(command)
    result["map_pass"] = bool(
        command
        and result["s0_response_norm"] <= MAP_CROSSTALK_MAX
        and result["bounded_norm_pass"]
    )
    return result


def evaluate_dynamics(
    associations: Mapping[int, Mapping[str, np.ndarray]], *, deadline: float
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Run 56 correct and 24 deduplicated no-cue full-h_d cells."""

    initial: list[np.ndarray] = []
    carriers: list[cue.Carrier] = []
    matrices: list[np.ndarray] = []
    cue_targets: list[np.ndarray] = []
    cue_strengths: list[float] = []
    metadata: list[dict[str, Any]] = []
    for prefix, target, distractor in PAIR_ORDER:
        for field in FIELD_NAMES:
            latch._append_dynamic_cell(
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
            latch._append_dynamic_cell(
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
    require(len(metadata) == EXPECTED_DYNAMIC_CELL_COUNT, "dynamic cell census drift")
    for record in metadata:
        record["teacher_active"] = False
        record["trace_active"] = False
    carrier_rows: list[np.ndarray] = []
    carrier_active: list[np.ndarray] = []
    carrier_additive: list[bool] = []
    for carrier in carriers:
        row, active, additive = latch._carrier_envelope(carrier)
        carrier_rows.append(row)
        carrier_active.append(active)
        carrier_additive.append(additive)
    count = len(metadata)
    pulse = cue.evolve_association_rk4_batched(
        np.stack(initial),
        np.stack(carrier_rows),
        np.stack(carrier_active),
        np.asarray(carrier_additive, dtype=bool),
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
        np.stack(carrier_rows),
        np.stack(carrier_active),
        np.asarray(carrier_additive, dtype=bool),
        duration=RELEASE_DURATION,
        dt=cue.DT,
        deadline=deadline,
    )
    internal: list[dict[str, Any]] = []
    compact: list[dict[str, Any]] = []
    for record, pulse_state, release_state in zip(metadata, pulse, release, strict=True):
        prefix = int(record["prefix"])
        requested = int(record["requested_address"])
        pulse_full = predecessor.endpoint_receipt(pulse_state, prefix, requested)
        release_full = predecessor.endpoint_receipt(release_state, prefix, requested)
        internal.append({**record, "pulse_full": pulse_full, "release_full": release_full})
        compact.append(
            {
                **record,
                "pulse_endpoint": latch._output_compact(
                    pulse_state, prefix, requested
                ),
                "release_endpoint": latch._output_compact(
                    release_state, prefix, requested
                ),
            }
        )
    return internal, compact


def summarize_dynamics(
    cells: Sequence[Mapping[str, Any]], prefix: int, field: str
) -> dict[str, Any]:
    return latch.summarize_dynamics(cells, prefix, field)


def branch_effect(records: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    baseline_errors = [
        float(row["branches"]["S20"]["output"]["requested_error"])
        for row in records
    ]
    candidate_errors = [
        float(row["branches"]["E20"]["output"]["requested_error"])
        for row in records
    ]
    baseline_fidelity = sum(
        bool(row["branches"]["S20"]["output"]["requested_pass"])
        for row in records
    ) / len(records)
    candidate_fidelity = sum(
        bool(row["branches"]["E20"]["output"]["requested_pass"])
        for row in records
    ) / len(records)
    advantage = float(
        median(
            1.0 - candidate / max(baseline, 1e-15)
            for baseline, candidate in zip(
                baseline_errors, candidate_errors, strict=True
            )
        )
    )
    lift = float(candidate_fidelity - baseline_fidelity)
    return {
        "branch": "E20",
        "fidelity_lift_over_s20": lift,
        "paired_error_advantage_over_s20": advantage,
        "passed": effect_gate(lift, advantage),
    }


def classifier(inputs: Mapping[str, Any]) -> str:
    if not bool(inputs.get("probe_valid")):
        return TERMINAL_TOKENS[0]
    if not bool(inputs.get("teacher_endpoint_replay_matches")):
        return TERMINAL_TOKENS[1]
    if not bool(inputs.get("s20_control_matches")):
        return TERMINAL_TOKENS[2]
    if not bool(inputs.get("l20_ceiling_matches")):
        return TERMINAL_TOKENS[3]
    if not bool(inputs.get("carrier_hd_retention_pass")):
        return TERMINAL_TOKENS[4]
    if not bool(inputs.get("bls_ceiling_pass")):
        return TERMINAL_TOKENS[5]
    if not bool(inputs.get("trace_write_contract_pass")):
        return TERMINAL_TOKENS[6]
    if not bool(inputs.get("trace_decay_contract_pass")):
        return TERMINAL_TOKENS[7]
    if not bool(inputs.get("cnlms_update_pass")):
        return TERMINAL_TOKENS[8]
    if not bool(inputs.get("p2_nonregression_pass")):
        return TERMINAL_TOKENS[9]
    if not bool(inputs.get("p4_source_control_pass")):
        return TERMINAL_TOKENS[10]
    if not bool(inputs.get("candidate_passage_pass")):
        return TERMINAL_TOKENS[11]
    if not bool(inputs.get("candidate_map_pass")):
        return TERMINAL_TOKENS[12]
    if not bool(inputs.get("candidate_transport_pass")):
        return TERMINAL_TOKENS[13]
    if bool(inputs.get("candidate_full_repair_pass")):
        return TERMINAL_TOKENS[14]
    return TERMINAL_TOKENS[15]


def build_core(
    *,
    deadline: float,
    predecessor_controls_pass: bool,
    predecessor_fixtures: Mapping[int, Mapping[str, Any]],
) -> dict[str, Any]:
    require(time.monotonic() < deadline, "trace deadline already expired")
    cue.validate_graph()
    cue.validate_structural_census()
    require(tuple(sorted(predecessor_fixtures)) == PREFIXES, "fixture prefix drift")
    replays = {
        prefix: replay_trace_branches(
            prefix, deadline=deadline, fixtures=predecessor_fixtures[prefix]
        )
        for prefix in PREFIXES
    }
    training_metrics: dict[str, dict[str, dict[str, Any]]] = {}
    field_maps: dict[str, dict[str, dict[str, Any]]] = {}
    associations: dict[int, dict[str, np.ndarray]] = {}
    bls_audits: dict[str, dict[str, Any]] = {}
    effects: dict[str, dict[str, Any]] = {}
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
        bls, audit = completion.ideal_bls(prefix)
        bls_audits[str(prefix)] = audit
        associations[prefix] = {
            "S20": replay.associations["S20"],
            "E20": replay.associations["E20"],
            "L20": replay.associations["L20"],
            "BLS": bls,
        }
        field_maps[str(prefix)] = {
            field: static_field_metrics(prefix, associations[prefix][field])
            for field in FIELD_NAMES
        }
        effects[str(prefix)] = branch_effect(replay.records)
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
    teacher_match = all(replay.teacher_replay_matches for replay in replays.values())
    s20_match = all(replay.s20_replay_matches for replay in replays.values())
    l20_match = all(replay.l20_replay_matches for replay in replays.values())
    trace_write = all(
        replay.trace_write_contract_pass for replay in replays.values()
    )
    trace_decay = all(
        replay.trace_decay_contract_pass for replay in replays.values()
    )
    cnlms_update = all(
        float(record["branches"][arm]["interpolation_residual"])
        <= ALGEBRA_TOLERANCE
        for replay in replays.values()
        for record in replay.records
        for arm in COMPLETION_ARMS
    )
    carrier_hd = bool(
        predecessor_controls_pass
        and all(
            row["initial_sha256"]
            == cue.digest_float64(cue.harmonic_state(int(row["distractor"])))
            and row["trace_active"] is False
            and row["teacher_active"] is False
            for row in compact_cells
        )
    )
    bls_ceiling = bool(
        predecessor_controls_pass
        and all(
            bls_audits[str(prefix)]["passed"]
            and field_maps[str(prefix)]["BLS"]["map_pass"]
            and dynamics[str(prefix)]["BLS"]["dynamic_pass"]
            for prefix in PREFIXES
        )
    )
    p2_s20 = training_metrics["2"]["S20"]
    p2_e20 = training_metrics["2"]["E20"]
    p2_nonregression = bool(
        p2_e20["source_control_pass"]
        and p2_e20["output_fidelity"]
        >= p2_s20["output_fidelity"] - FIDELITY_DROP_MAX
        and p2_e20["output_error_median"] <= ENDPOINT_ERROR_MAX
        and p2_e20["geometry_pass"]
        and p2_e20["final_fit_pass"]
        and field_maps["2"]["E20"]["map_pass"]
        and dynamics["2"]["E20"]["dynamic_pass"]
    )
    p4_e20 = training_metrics["4"]["E20"]
    p4_source = bool(p4_e20["source_control_pass"])
    candidate_passage = bool(
        p4_source and p4_e20["output_latch_pass"] and effects["4"]["passed"]
    )
    candidate_map = bool(
        candidate_passage
        and all(
            training_metrics[str(prefix)]["E20"]["geometry_pass"]
            and training_metrics[str(prefix)]["E20"]["final_fit_pass"]
            and field_maps[str(prefix)]["E20"]["map_pass"]
            for prefix in PREFIXES
        )
    )
    candidate_transport = bool(
        candidate_map
        and all(
            dynamics[str(prefix)]["E20"]["dynamic_pass"] for prefix in PREFIXES
        )
    )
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
        "bls_ceiling_pass": bls_ceiling,
        "candidate_full_repair_pass": candidate_transport,
        "candidate_map_pass": candidate_map,
        "candidate_passage_pass": candidate_passage,
        "candidate_transport_pass": candidate_transport,
        "carrier_hd_retention_pass": carrier_hd,
        "cnlms_update_pass": cnlms_update,
        "l20_ceiling_matches": l20_match,
        "p2_nonregression_pass": p2_nonregression,
        "p4_source_control_pass": p4_source,
        "probe_valid": probe_valid,
        "s20_control_matches": s20_match,
        "teacher_endpoint_replay_matches": teacher_match,
        "trace_decay_contract_pass": trace_decay,
        "trace_write_contract_pass": trace_write,
    }
    terminal = classifier(inputs)
    return {
        "classification_inputs": inputs,
        "configuration": {
            "completion_arms": list(COMPLETION_ARMS),
            "completion_duration": COMPLETION_DURATION,
            "completion_endpoint_receipt_count": EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT,
            "conditions": list(CONDITIONS),
            "dt": cue.DT,
            "dynamic_cell_count": len(compact_cells),
            "dynamic_endpoint_receipt_count": 2 * len(compact_cells),
            "fields": list(FIELD_NAMES),
            "latch_cell_count": cue.N_OUTPUT,
            "no_trace_at_recall": True,
            "output_limit_bytes": 512 * 1024,
            "rng_calls": 0,
            "scientific_seed_instantiation": False,
            "teacher_endpoint_count": sum(
                len(replay.records) for replay in replays.values()
            ),
            "total_endpoint_receipt_count": EXPECTED_TOTAL_ENDPOINT_RECEIPT_COUNT,
            "trace_half_life": TRACE_HALF_LIFE,
            "trace_integrated_exposure": TRACE_INTEGRATED_EXPOSURE,
            "trace_rho": TRACE_RHO,
            "trace_strength": TRACE_STRENGTH,
            "trace_tau": TRACE_TAU,
            "wall_seconds": 120,
            "zero_perturbation": True,
        },
        "controls": {
            "bls_audits": bls_audits,
            "bls_ceiling_pass": bls_ceiling,
            "carrier_compatible_hd_retention_pass": carrier_hd,
            "ideal_latch_ceiling_matches": l20_match,
            "source_held_no_latch_matches": s20_match,
            "teacher_endpoint_replay_matches": teacher_match,
        },
        "diagnostic_id": DIAGNOSTIC_ID,
        "dynamics_cells": compact_cells,
        "dynamics_summary": dynamics,
        "effects": effects,
        "field_maps": field_maps,
        "schema": SCHEMA,
        "scientific_credit": False,
        "status": "diagnostic_complete",
        "terminal_token": terminal,
        "trace_contract": {
            "audit_times": list(TRACE_AUDIT_TIMES),
            "decay_pass": trace_decay,
            "expected_amplitudes": list(TRACE_EXPECTED_AMPLITUDES),
            "half_life": TRACE_HALF_LIFE,
            "integrated_exposure": TRACE_INTEGRATED_EXPOSURE,
            "no_modulus_renormalization": True,
            "rho": TRACE_RHO,
            "tau": TRACE_TAU,
            "write_pass": trace_write,
        },
        "training": {
            str(prefix): {
                "arm_association_sha256": {
                    arm: cue.association_digest(replays[prefix].associations[arm])
                    for arm in COMPLETION_ARMS
                },
                "completion_metrics": training_metrics[str(prefix)],
                "ideal_latch_ceiling_matches": replays[prefix].l20_replay_matches,
                "presentations": list(replays[prefix].records),
                "source_held_no_latch_matches": replays[prefix].s20_replay_matches,
                "teacher_replay_matches": replays[prefix].teacher_replay_matches,
                "trace_decay_contract_pass": replays[prefix].trace_decay_contract_pass,
                "trace_write_contract_pass": replays[prefix].trace_write_contract_pass,
            }
            for prefix in PREFIXES
        },
    }
