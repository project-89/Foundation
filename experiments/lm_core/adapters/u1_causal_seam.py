"""Online causal stepping seam over the verified U(1) reciprocal body.

Preregistered by `dev/SUBSTRATE_SEAM_PREREG_V2.md` (@ 00ff9fa), its v2.1
amendment (@ 00d2870) and the A4 clarification (@ 0930d6b).  This module
REPLACES the transcribed seam `u1_substrate_seam` for scoring purposes.  The
transcribed seam is retained unchanged as the reviewed negative boundary and as
the independent walker's negative fixture; nothing here imports it.

What is new is not the physics.  The step rule is unchanged and is not
re-derived here: it is `u1_body.runtime_drift`, the Foundation-canonical
reciprocal drift (`Foundation.Rung0.EngineEnergySnapshot.runtimeKuramotoDriftAt`,
equal to `-kuramotoGrad` under the mandatory `K_energy = K_runtime / 2`
normalisation), applied with an explicit step size.  What is new is that the
court witnesses each step: the successor state is computed FROM A TRACED READ of
its predecessor and FROM A TRACED READ of the coupling, and the successor write
carries exactly those two read receipts as its data parents.

Frozen grammar (A4, as clarified): per run exactly
  1 coupling-initialization write
+ 1 initial-state write
+ step_count x (1 predecessor-state read + 1 coupling read + 1 successor write)
and each successor write's `data_parents` is exactly
  {"role": "previous_state", "read_event_id": ...}
  {"role": "coupling",       "read_event_id": ...}

Honest scope, unchanged from the transcribed seam: float64 finite-step
conformance in a development lane.  Nothing here is a real-number theorem, a
discrete descent lemma, a convergence proof, or any kind of capability.  The
seam also cannot distinguish a genuine online run from an exact offline
reenactment of the same map (A6); that residual is carried by the custody layer,
not by this code.
"""

from __future__ import annotations

import hashlib
import math
from pathlib import Path
from typing import Any

import numpy as np

from .u1_body import (
    U1FormulaError,
    kuramoto_energy,
    kuramoto_gradient,
    runtime_drift,
    runtime_to_energy_coupling,
    validate_runtime_coupling,
)


CAUSAL_SEAM_ID = "lm-core-u1-causal-seam-v2"
DIRECTIONS = ("descend", "ascend")
COUPLING_OPERATION = "substrate_runtime_coupling"
PHASE_OPERATION = "substrate_initial_phase"
TRAJECTORY_DIGEST_KIND = "lm_core_causal_trajectory_v2"
FOUNDATION_LIPSCHITZ_DECLARATION = "Foundation.Rung0.kuramotoGrad_lipschitz"
FOUNDATION_DRIFT_DECLARATION = (
    "Foundation.Rung0.EngineEnergySnapshot.runtimeKuramotoDriftAt"
)
FOUNDATION_ASCENT_LAW_DECLARATION = "Foundation.Rung0.kuramoto_converges_to_PLMs"
CAUSAL_SEAM_BOUNDARIES = (
    "Float64 finite-step conformance is not a real-number theorem and proves no "
    "discrete descent lemma.",
    "The ascent law is a continuous-flow statement; a finite-step run can only be "
    "checked for consistency with it, never validate it.",
    "Reaching the critical set is not reaching a stable phase-locked mode; no "
    "second-order condition is evaluated here.",
    "The step bound uses Foundation's explicitly non-sharp Lipschitz constant, so "
    "it is conservative by an unquantified margin.",
    "Traced causation proves that each recorded step was derived from a read of "
    "its recorded predecessor; it does not prove the run happened online rather "
    "than as an exact offline reenactment of the same map (prereg v2.1 A6).",
    "No learning, no cross-organ coupling, no task, no capability.",
)


class CausalSeamError(U1FormulaError):
    """Fail-closed causal-seam input, stability, or provenance error."""


def _sha256(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def float_vector_sha256(vector: Any) -> str:
    """Digest of the exact float64 bytes of a phase vector."""

    return _sha256(np.ascontiguousarray(vector, dtype=np.float64).tobytes())


def float_matrix_sha256(matrix: Any) -> str:
    """Digest of the exact float64 bytes of a coupling matrix."""

    value = np.ascontiguousarray(matrix, dtype=np.float64)
    if value.ndim != 2:
        raise CausalSeamError("coupling digest requires a rank-2 matrix")
    return _sha256(value.tobytes())


def strict_float64_scalar(value: Any, *, label: str) -> float:
    """Same discipline as ``u1_body``: no booleans, no widening, no rounding."""

    if isinstance(value, (bool, np.bool_)):
        raise CausalSeamError(f"{label} must not be a boolean")
    if isinstance(value, np.ndarray):
        raise CausalSeamError(f"{label} must be a scalar, not an array")
    if isinstance(value, (int, np.integer)):
        integer = int(value)
        try:
            converted = float(integer)
        except (OverflowError, ValueError) as error:
            raise CausalSeamError(
                f"{label} is an integer not representable as float64"
            ) from error
        if not math.isfinite(converted) or int(converted) != integer:
            raise CausalSeamError(
                f"{label} is an integer not exactly representable as float64"
            )
        return converted
    if isinstance(value, (float, np.floating)):
        if isinstance(value, np.floating) and value.dtype.itemsize > 8:
            raise CausalSeamError(f"{label} is a float wider than float64")
        converted = float(value)
        if not math.isfinite(converted):
            raise CausalSeamError(f"{label} must be finite")
        return converted
    raise CausalSeamError(f"{label} must be a real non-boolean scalar")


def strict_step_count(value: Any) -> int:
    if isinstance(value, (bool, np.bool_)):
        raise CausalSeamError("step_count must not be a boolean")
    if not isinstance(value, (int, np.integer)):
        raise CausalSeamError("step_count must be an integer")
    count = int(value)
    if count < 1:
        raise CausalSeamError("step_count must be a positive integer")
    return count


def strict_direction(value: Any) -> str:
    if type(value) is not str or value not in DIRECTIONS:
        raise CausalSeamError(f"direction must be one of {list(DIRECTIONS)}")
    return value


def strict_bool(value: Any, *, label: str) -> bool:
    if type(value) is not bool:
        raise CausalSeamError(f"{label} must be a Python bool")
    return value


def gradient_lipschitz_bound(runtime_coupling: Any, n: int) -> float:
    """Foundation's declared (non-sharp) gradient Lipschitz constant.

    ``kuramotoGrad_lipschitz`` gives ``C = sum_ij 2|K_energy(i,j)| * ||e_i-e_j||``.
    ``||e_i-e_j||`` is ``sqrt 2`` off-diagonal and ``0`` on the diagonal, and
    ``2|K_energy| = |K_runtime|``, so ``C = sqrt 2 * sum_{i!=j} |K_runtime(i,j)|``.
    Taken from the adapter's Foundation basis, not re-derived.
    """

    coupling = validate_runtime_coupling(runtime_coupling, n)
    off_diagonal = np.array(coupling, dtype=np.float64, copy=True)
    np.fill_diagonal(off_diagonal, 0.0)
    with np.errstate(over="raise", invalid="raise"):
        total = float(np.sum(np.abs(off_diagonal), dtype=np.float64))
    bound = math.sqrt(2.0) * total
    if not math.isfinite(bound):
        raise CausalSeamError("gradient Lipschitz bound is not finite")
    if bound <= 0.0:
        raise CausalSeamError(
            "gradient Lipschitz bound is zero; no step bound is defined for a "
            "coupling with no off-diagonal weight"
        )
    return bound


def max_stable_step(bound: float) -> float:
    """Descent-lemma step bound ``h <= 1/L`` for an ``L``-Lipschitz gradient."""

    value = strict_float64_scalar(bound, label="lipschitz bound")
    if value <= 0.0:
        raise CausalSeamError("lipschitz bound must be positive")
    step = 1.0 / value
    if not math.isfinite(step) or step <= 0.0:
        raise CausalSeamError("stability bound is not a usable float64 step")
    return step


def derive_instance(
    *,
    rng_factory: Any,
    organ: str,
    arm: str,
    episode: int,
    replicate: int,
    component: str,
    nodes: int,
) -> dict[str, Any]:
    """The frozen keyed instance derivation (prereg v2 section 2).

    One implementation only.  The rig calls it to build a run; the two-stage
    replay calls it to REGENERATE the instance from the recorded seed alone
    (A3 stage 1), so a swapped seed or a swapped coupling cannot survive.
    """

    if isinstance(nodes, bool) or not isinstance(nodes, int) or nodes < 2:
        raise CausalSeamError("node count must be an integer >= 2")
    coupling_descriptor, coupling_stream = rng_factory.stream(
        organ,
        arm,
        episode,
        replicate,
        component=component,
        operation=COUPLING_OPERATION,
        sample=0,
    )
    raw = coupling_stream.random((nodes, nodes))
    coupling = (raw + raw.T) / 2.0
    np.fill_diagonal(coupling, 0.0)
    phase_descriptor, phase_stream = rng_factory.stream(
        organ,
        arm,
        episode,
        replicate,
        component=component,
        operation=PHASE_OPERATION,
        sample=0,
    )
    phase = phase_stream.uniform(-math.pi, math.pi, size=nodes)
    return {
        "coupling_descriptor": coupling_descriptor,
        "phase_descriptor": phase_descriptor,
        "runtime_coupling": coupling,
        "initial_phase": phase,
    }


def observe(phase: np.ndarray, energy_coupling: np.ndarray) -> tuple[float, float]:
    """Energy and gradient norm of a state, in the Foundation double-sum form."""

    gradient = kuramoto_gradient(phase, energy_coupling)
    with np.errstate(over="raise", invalid="raise"):
        norm = float(np.sqrt(np.sum(gradient * gradient, dtype=np.float64)))
    if not math.isfinite(norm):
        raise CausalSeamError("gradient norm is not finite")
    return kuramoto_energy(phase, energy_coupling), norm


def euler_step(
    phase: np.ndarray, runtime_coupling: np.ndarray, step_size: float, sign: float
) -> np.ndarray:
    """``phi_{k+1} = phi_k + sign * h * drift(phi_k)`` in exact float64."""

    drift = runtime_drift(phase, runtime_coupling)
    with np.errstate(over="raise", invalid="raise"):
        nxt = phase + (sign * step_size) * drift
    if not np.all(np.isfinite(nxt)):
        raise CausalSeamError("finite step produced a non-finite phase")
    return nxt


def direction_sign(direction: str) -> float:
    return 1.0 if strict_direction(direction) == "descend" else -1.0


def step_causal_trajectory(
    *,
    port: Any,
    coupling_key: str,
    step_key: str,
    clock: str,
    episode: int,
    runtime_coupling: Any,
    initial_phase: Any,
    step_size: Any,
    step_count: Any,
    direction: Any,
    allow_unstable_step: Any,
    coupling_stream_id: str,
    phase_stream_id: str,
) -> dict[str, Any]:
    """Run the frozen A4 grammar against an organ port.

    Every successor state is computed from values that came back out of the
    state store through a traced read, never from a Python local carried across
    the step boundary.  That is the whole point of this module.
    """

    resolved_direction = strict_direction(direction)
    resolved_allow = strict_bool(allow_unstable_step, label="allow_unstable_step")
    resolved_step = strict_float64_scalar(step_size, label="step_size")
    if resolved_step <= 0.0:
        raise CausalSeamError("step_size must be strictly positive")
    resolved_count = strict_step_count(step_count)
    sign = direction_sign(resolved_direction)

    seed_phase = np.array(initial_phase, dtype=np.float64, copy=True)
    if seed_phase.ndim != 1 or seed_phase.size < 2:
        raise CausalSeamError("initial phase must be a rank-1 vector of at least two sites")
    node_count = int(seed_phase.size)
    coupling = validate_runtime_coupling(runtime_coupling, node_count)
    bound = gradient_lipschitz_bound(coupling, node_count)
    stable_step = max_stable_step(bound)
    if resolved_step > stable_step and not resolved_allow:
        raise CausalSeamError(
            f"step_size {resolved_step!r} exceeds the Foundation stability bound "
            f"{stable_step!r}; pass allow_unstable_step=True to run it as a control"
        )

    coupling_rows = [[float(item) for item in row] for row in coupling.tolist()]
    seed_phase_list = [float(item) for item in seed_phase.tolist()]

    # 1. coupling-initialization write (immutable for the whole run)
    port.write(
        key=coupling_key,
        value={
            "episode": episode,
            "clock": clock,
            "node_count": node_count,
            "step_size": resolved_step,
            "step_count": resolved_count,
            "direction": resolved_direction,
            "allow_unstable_step": resolved_allow,
            "gradient_lipschitz_bound": bound,
            "max_stable_step": stable_step,
            "runtime_coupling": coupling_rows,
            "runtime_coupling_sha256": float_matrix_sha256(coupling_rows),
            "initial_phase": seed_phase_list,
            "initial_phase_sha256": float_vector_sha256(seed_phase_list),
        },
        clock=clock,
        stream_id=coupling_stream_id,
    )

    # 2. initial-state write.  It has no data parents: A4 freezes the totals at
    #    step_count predecessor reads and step_count coupling reads, so step 0
    #    cannot consume a read without breaking the grammar.  Its content is
    #    still fully accountable -- stage-1 replay regenerates the initial phase
    #    from the seed and stage-2 recomputes its energy and gradient.
    energy_coupling = runtime_to_energy_coupling(coupling, node_count)
    energy, gradient_norm = observe(seed_phase, energy_coupling)
    port.write(
        key=step_key,
        value={
            "episode": episode,
            "clock": clock,
            "step_index": 0,
            "energy": energy,
            "gradient_norm": gradient_norm,
            "phase": seed_phase_list,
        },
        clock=clock,
        stream_id=phase_stream_id,
    )

    # 3. the causal loop
    for index in range(1, resolved_count + 1):
        previous = port.read(owner=port.organ_id, key=step_key, clock=clock)
        coupling_observation = port.read(owner=port.organ_id, key=coupling_key, clock=clock)
        previous_value = previous.value
        if previous_value.get("step_index") != index - 1:
            raise CausalSeamError(
                f"predecessor read returned step {previous_value.get('step_index')!r} "
                f"while stepping to {index}"
            )
        read_phase = np.array(previous_value["phase"], dtype=np.float64, copy=True)
        if read_phase.shape != (node_count,):
            raise CausalSeamError("predecessor read returned a phase of the wrong shape")
        read_coupling = validate_runtime_coupling(
            coupling_observation.value["runtime_coupling"], node_count
        )
        read_energy_coupling = runtime_to_energy_coupling(read_coupling, node_count)
        nxt = euler_step(read_phase, read_coupling, resolved_step, sign)
        energy, gradient_norm = observe(nxt, read_energy_coupling)
        port.write(
            key=step_key,
            value={
                "episode": episode,
                "clock": clock,
                "step_index": index,
                "energy": energy,
                "gradient_norm": gradient_norm,
                "phase": [float(item) for item in nxt.tolist()],
            },
            clock=clock,
            stream_id=phase_stream_id,
            data_receipts={
                "previous_state": previous.receipt,
                "coupling": coupling_observation.receipt,
            },
        )

    return {
        "seam_id": CAUSAL_SEAM_ID,
        "node_count": node_count,
        "step_size": resolved_step,
        "step_count": resolved_count,
        "direction": resolved_direction,
        "allow_unstable_step": resolved_allow,
        "gradient_lipschitz_bound": bound,
        "max_stable_step": stable_step,
    }


def trajectory_digest_core(
    *,
    config: dict[str, Any],
    rng_algorithm_id: str,
    coupling_descriptor: dict[str, Any],
    phase_descriptor: dict[str, Any],
    coupling_cell: dict[str, Any],
    steps: list[dict[str, Any]],
) -> dict[str, Any]:
    """A1: the determinism target, over trajectory SUBSTANCE only.

    Nonce, session, custody metadata, timestamps, file paths and per-run digests
    are deliberately absent, so a fresh process reproduces this exactly while
    `record_sha256` cannot.
    """

    return {
        "kind": TRAJECTORY_DIGEST_KIND,
        "seam_id": CAUSAL_SEAM_ID,
        "root_seed": config["root_seed"],
        "arm": config["arm"],
        "replicate": config["replicate"],
        "episode_count": config["steps"],
        "node_count": coupling_cell["node_count"],
        "step_size": coupling_cell["step_size"],
        "step_count": coupling_cell["step_count"],
        "direction": coupling_cell["direction"],
        "allow_unstable_step": coupling_cell["allow_unstable_step"],
        "gradient_lipschitz_bound": coupling_cell["gradient_lipschitz_bound"],
        "max_stable_step": coupling_cell["max_stable_step"],
        "rng_algorithm_id": rng_algorithm_id,
        "stream_derivation": {
            "coupling": coupling_descriptor,
            "initial_phase": phase_descriptor,
        },
        "runtime_coupling": coupling_cell["runtime_coupling"],
        "initial_phase": coupling_cell["initial_phase"],
        "steps": [
            {
                "step_index": step["step_index"],
                "energy": step["energy"],
                "gradient_norm": step["gradient_norm"],
                "phase": step["phase"],
            }
            for step in steps
        ],
    }


def seam_identity() -> dict[str, str]:
    return {
        "seam_id": CAUSAL_SEAM_ID,
        "seam_sha256": _sha256(Path(__file__).read_bytes()),
        "foundation_drift_declaration": FOUNDATION_DRIFT_DECLARATION,
        "foundation_lipschitz_declaration": FOUNDATION_LIPSCHITZ_DECLARATION,
        "foundation_ascent_law_declaration": FOUNDATION_ASCENT_LAW_DECLARATION,
    }
