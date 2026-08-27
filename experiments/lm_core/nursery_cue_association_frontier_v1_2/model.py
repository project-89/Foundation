"""V1.2 decaying-trace trainer over the immutable V1.1 protocol surface."""

from __future__ import annotations

import hashlib
import math
import time
from typing import Any

import numpy as np

from experiments.lm_core.nursery_cue_association_frontier_v1_1 import model as v1


EXPERIMENT_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2"
PROTOCOL_ID = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_GOVERNED"
COMMAND_ID = "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_SCIENTIFIC"

# Textual custody only. Conversion remains guarded behind executor custody.
SCIENTIFIC_SEED_TEXT = (
    "2026083101",
    "2026083102",
    "2026083103",
    "2026083104",
)
SYNTHETIC_SEED = v1.SYNTHETIC_SEED

# The public observation gate remains available for compatibility, but V1.2's
# production trainer now owns the minimal repair supported by the seedless E20
# mechanism diagnostic.  Inference and every other V1.1 mechanic remain direct
# delegates; the predecessor's train_association object is never aliased.
completion_gated_observation = v1.completion_gated_observation
TRAIN_COMPLETION_DURATION = 20.0
OUTPUT_TEACHER_TRACE_HALF_LIFE = 20.0
OUTPUT_TEACHER_TRACE_TAU = OUTPUT_TEACHER_TRACE_HALF_LIFE / math.log(2.0)
OUTPUT_TEACHER_TRACE_RHO = 2.0 ** (-v1.DT / OUTPUT_TEACHER_TRACE_HALF_LIFE)
OUTPUT_TEACHER_TRACE_RHO_HALF = math.sqrt(OUTPUT_TEACHER_TRACE_RHO)
OUTPUT_TEACHER_TRACE_STRENGTH = 8.0
ALGEBRA_TOLERANCE = 1e-12
TRAINING_LEARNING_RULE = (
    "source_held_decaying_output_teacher_trace_half_life_20_then_literal_cnlms_mu_1"
)

AssociationError = v1.AssociationError
require = v1.require
sha256_bytes = v1.sha256_bytes
v2 = v1.v2
N = v1.N


def capture_output_teacher_trace(teacher_state: np.ndarray) -> np.ndarray:
    """Event-write the seven output-local teacher phasors."""

    state = np.asarray(teacher_state, dtype=np.float64)
    require(state.shape == (v1.N,), "teacher trace source shape drift")
    trace = np.exp(1j * state[v1.N_SOURCE :])
    require(
        trace.shape == (v1.N_OUTPUT,) and bool(np.isfinite(trace).all()),
        "teacher trace write drift",
    )
    return trace


def _decay_output_teacher_trace(trace: np.ndarray) -> np.ndarray:
    """Apply one exact exponential trace step without renormalization."""

    value = np.asarray(trace, dtype=np.complex128)
    require(value.shape == (v1.N_OUTPUT,), "teacher trace width drift")
    return OUTPUT_TEACHER_TRACE_RHO * value


def _output_teacher_drive(state: np.ndarray, trace: np.ndarray) -> np.ndarray:
    """Seven local phase-detector drives, with the diagnostic's exact sign."""

    theta = np.asarray(state, dtype=np.float64)
    value = np.asarray(trace, dtype=np.complex128)
    require(theta.shape[-1] == v1.N, "teacher-drive state width drift")
    require(value.shape == (v1.N_OUTPUT,), "teacher-drive trace width drift")
    return OUTPUT_TEACHER_TRACE_STRENGTH * np.imag(
        value * np.exp(-1j * theta[..., v1.N_SOURCE :])
    )


def _rk4_decaying_trace_step(
    state: np.ndarray,
    trace: np.ndarray,
    drift: Any,
) -> tuple[np.ndarray, np.ndarray]:
    """Advance state and analytic trace through the same RK4 substages."""

    half_trace = OUTPUT_TEACHER_TRACE_RHO_HALF * trace
    end_trace = _decay_output_teacher_trace(trace)
    k1 = drift(state, trace)
    k2 = drift(v1.wrap(state + 0.5 * v1.DT * k1), half_trace)
    k3 = drift(v1.wrap(state + 0.5 * v1.DT * k2), half_trace)
    k4 = drift(v1.wrap(state + v1.DT * k3), end_trace)
    terminal = v1.wrap(
        state + (v1.DT / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    )
    return terminal, end_trace


def _source_held_trace_completion(
    transient_endpoint: np.ndarray,
    carrier: v1.Carrier,
    source_cue: np.ndarray,
    captured_trace: np.ndarray,
    *,
    deadline: float | None = None,
) -> np.ndarray:
    """Complete for 20 seconds with source cue and a decaying output trace."""

    source = np.asarray(source_cue, dtype=np.float64)
    trace = np.asarray(captured_trace, dtype=np.complex128).copy()
    require(source.shape == (v1.N_SOURCE,), "source-held cue width drift")
    require(trace.shape == (v1.N_OUTPUT,), "captured trace width drift")
    cue_target = np.zeros(v1.N, dtype=np.float64)
    cue_target[: v1.N_SOURCE] = source
    row, active, additive = v1.padded_carrier(carrier)
    carrier_rows = row[None, ...]
    carrier_active = active[None, ...]
    carrier_additive = np.asarray([additive], dtype=bool)
    zero = v1.zero_association()[None, ...]
    cue_targets = cue_target[None, :]
    cue_strengths = np.asarray([v1.CUE_STRENGTH], dtype=np.float64)
    source_masks = np.ones((1, v1.N_SOURCE), dtype=np.float64)
    association_strengths = np.asarray([0.0], dtype=np.float64)
    state = v1.wrap(np.asarray(transient_endpoint, dtype=np.float64))[None, :]
    steps = int(round(TRAIN_COMPLETION_DURATION / v1.DT))
    require(
        abs(steps * v1.DT - TRAIN_COMPLETION_DURATION) <= ALGEBRA_TOLERANCE,
        "trace completion is not an exact step multiple",
    )

    def drift(value: np.ndarray, local_trace: np.ndarray) -> np.ndarray:
        base = v1.association_drift_batched(
            value,
            carrier_rows,
            carrier_active,
            carrier_additive,
            zero,
            cue_targets=cue_targets,
            cue_strengths=cue_strengths,
            source_masks=source_masks,
            association_strengths=association_strengths,
        )
        base[:, v1.N_SOURCE :] += _output_teacher_drive(value, local_trace)
        return base

    for step in range(steps):
        if deadline is not None and step % 64 == 0:
            require(
                time.monotonic() < deadline,
                "source-held trace completion exceeded internal deadline",
            )
        state, trace = _rk4_decaying_trace_step(state, trace, drift)
    require(bool(np.isfinite(state).all()), "trace completion became nonfinite")
    return state[0]


def _literal_cnlms_update(
    association: np.ndarray, completed_state: np.ndarray
) -> np.ndarray:
    """Literal seven-times-outer over x-H-x CNLMS update with mu=1."""

    matrix = np.asarray(association, dtype=np.complex128)
    state = np.asarray(completed_state, dtype=np.float64)
    require(matrix.shape == (v1.N_OUTPUT, v1.N_SOURCE), "CNLMS shape drift")
    require(state.shape == (v1.N,), "CNLMS endpoint shape drift")
    source = np.exp(1j * state[: v1.N_SOURCE])
    output = np.exp(1j * state[v1.N_SOURCE :])
    prediction = matrix @ source / float(v1.N_SOURCE)
    denominator = float(np.vdot(source, source).real)
    require(
        abs(denominator - v1.N_SOURCE) <= ALGEBRA_TOLERANCE,
        "CNLMS source norm drift",
    )
    result = matrix + (
        v1.N_SOURCE
        * np.outer(output - prediction, np.conj(source))
        / denominator
    )
    residual = float(
        np.linalg.norm(result @ source / v1.N_SOURCE - output)
        / math.sqrt(v1.N_OUTPUT)
    )
    require(residual <= ALGEBRA_TOLERANCE, "CNLMS interpolation failed")
    return result


def train_association(
    prefix: int, *, deadline: float | None = None
) -> tuple[np.ndarray, dict[str, Any]]:
    """Train in fixed order with decaying trace completion and literal CNLMS."""

    carrier = v1.shared_carrier(prefix)
    before = carrier.bank.digest()
    association = v1.zero_association()
    presentations = 0
    endpoint_digests: list[dict[str, Any]] = []
    addresses = v1.prefix_addresses(prefix)
    for clamp_strength in v1.TRAIN_TARGET_CLAMP_SCHEDULE:
        for target in addresses:
            distractor = target % prefix + 1 if prefix > 1 else v1.P1_SENTINEL
            teacher = v1.harmonic_state(target)
            initial = v1.cue_initial_state(
                target, distractor, np.zeros(v1.N, dtype=np.float64)
            )
            row, active, additive = v1.padded_carrier(carrier)
            transient_endpoint = v1.evolve_association_rk4_batched(
                initial[None, :],
                row[None, ...],
                active[None, ...],
                np.asarray([additive], dtype=bool),
                association[None, ...],
                duration=v1.TRAIN_STAGE_DURATION,
                cue_targets=teacher[None, :],
                cue_strengths=np.asarray([v1.CUE_STRENGTH]),
                source_masks=np.ones((1, v1.N_SOURCE), dtype=float),
                association_strengths=np.asarray(
                    [v1.ASSOCIATION_DRIVE_STRENGTH]
                ),
                output_targets=teacher[None, :],
                output_clamp_strengths=np.asarray([clamp_strength]),
                deadline=deadline,
            )[0]
            captured_trace = capture_output_teacher_trace(teacher)
            completed_endpoint = _source_held_trace_completion(
                transient_endpoint,
                carrier,
                teacher[: v1.N_SOURCE].copy(),
                captured_trace,
                deadline=deadline,
            )
            association = _literal_cnlms_update(association, completed_endpoint)
            presentations += 1
            endpoint_digests.append(
                {
                    "clamp_strength": clamp_strength,
                    "endpoint_sha256": v1.digest_float64(transient_endpoint),
                    "presentation": presentations,
                    "target": target,
                }
            )
    require(before == carrier.bank.digest(), "association training mutated memory carrier")
    receipt = {
        "association_sha256": v1.association_digest(association),
        "carrier_bytes_preserved": True,
        "endpoint_receipts": endpoint_digests,
        "learning_rule": TRAINING_LEARNING_RULE,
        "presentation_count": presentations,
        "target_clamp_schedule": list(v1.TRAIN_TARGET_CLAMP_SCHEDULE),
        "target_order": list(addresses),
    }
    return association, receipt


def stable_seed(master_seed: int, purpose: str) -> int:
    lowered = purpose.lower()
    for forbidden in (
        "arm",
        "prefix",
        "outcome",
        "terminal",
        "passed",
        "failed",
    ):
        require(
            forbidden not in lowered,
            f"RNG purpose contains forbidden factor {forbidden}",
        )
    raw = hashlib.sha256(f"{PROTOCOL_ID}/{master_seed}/{purpose}".encode()).digest()
    return int.from_bytes(raw[:8], "big") & ((1 << 63) - 1)


def rng_for(master_seed: int, purpose: str) -> np.random.Generator:
    return np.random.Generator(np.random.PCG64(stable_seed(master_seed, purpose)))


def _exact_rms(master_seed: int, purpose: str, count: int, rms: float) -> np.ndarray:
    require(count > 0 and rms > 0.0, "invalid perturbation request")
    raw = rng_for(master_seed, purpose).standard_normal((count, N))
    centered = v2.gauge_center(raw)
    norms = np.sqrt(np.mean(centered**2, axis=-1, keepdims=True))
    require(bool(np.all(norms > 1e-15)), "degenerate perturbation")
    result = centered * (rms / norms)
    require(
        bool(
            np.allclose(
                np.sqrt(np.mean(result**2, axis=-1)),
                rms,
                atol=1e-14,
                rtol=0.0,
            )
        ),
        "perturbation RMS drift",
    )
    return result


def pair_perturbation(master_seed: int, target: int, distractor: int) -> np.ndarray:
    return _exact_rms(
        master_seed,
        f"target={target}/distractor={distractor}/stream=cue-initial",
        1,
        v1.PAIR_PERTURBATION_RMS,
    )[0]


def direct_perturbations(master_seed: int, target: int, count: int) -> np.ndarray:
    return _exact_rms(
        master_seed,
        f"target={target}/stream=direct-initial",
        count,
        v1.DIRECT_PERTURBATION_RMS,
    )


def seed_commitment(seed_text: str) -> str:
    require(
        seed_text.isdigit() and 6 <= len(seed_text) <= 20,
        "seed text custody drift",
    )
    return sha256_bytes(f"{PROTOCOL_ID}/{seed_text}".encode())


def scientific_seed_values(*, executor_custody: bool) -> tuple[int, ...]:
    require(executor_custody, "scientific seed conversion requires executor custody")
    return tuple(int(value) for value in SCIENTIFIC_SEED_TEXT)


def __getattr__(name: str) -> Any:
    """Delegate every non-identity mechanic directly to immutable V1.1."""

    return getattr(v1, name)
