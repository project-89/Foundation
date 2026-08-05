"""Finite-step dynamics seam over the verified U(1) reciprocal body.

This module adds exactly one thing the formula adapter deliberately lacks: a
deterministic finite-step integrator.  The step rule is *not* re-derived here.
It is `u1_body.runtime_drift`, the Foundation-canonical reciprocal drift
(`Foundation.Rung0.EngineEnergySnapshot.runtimeKuramotoDriftAt`, equal to
`-kuramotoGrad` under the mandatory `K_energy = K_runtime / 2` normalisation),
applied with an explicit step size for an explicit number of steps.

Honest scope: float64 finite-step conformance in a development lane.  Nothing
here is a real-number theorem, a discrete descent lemma, a convergence proof, or
any kind of capability.  `Foundation.Rung0.kuramoto_converges_to_PLMs` is a
statement about the *continuous* gradient flow; this module can only ever be
checked for consistency with it.

Input discipline mirrors `u1_body`: booleans are never numbers, floats wider
than float64 are refused, integers that are not exactly float64-representable
are refused, non-finite values are refused, and nothing is silently clamped.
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


SEAM_ID = "lm-core-u1-substrate-seam-v1"
DIRECTIONS = ("descend", "ascend")
FOUNDATION_LIPSCHITZ_DECLARATION = "Foundation.Rung0.kuramotoGrad_lipschitz"
FOUNDATION_DRIFT_DECLARATION = (
    "Foundation.Rung0.EngineEnergySnapshot.runtimeKuramotoDriftAt"
)
FOUNDATION_ASCENT_LAW_DECLARATION = "Foundation.Rung0.kuramoto_converges_to_PLMs"
SEAM_BOUNDARIES = (
    "Float64 finite-step conformance is not a real-number theorem and proves no "
    "discrete descent lemma.",
    "The ascent law is a continuous-flow statement; a finite-step run can only be "
    "checked for consistency with it, never validate it.",
    "Reaching the critical set is not reaching a stable phase-locked mode; no "
    "second-order condition is evaluated here.",
    "The step bound uses Foundation's explicitly non-sharp Lipschitz constant, so "
    "it is conservative by an unquantified margin.",
    "No learning, no cross-organ coupling, no task, no capability.",
)


class SubstrateSeamError(U1FormulaError):
    """Fail-closed finite-step seam input or stability error."""


def _sha256(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def strict_float64_scalar(value: Any, *, label: str) -> float:
    """Same discipline as ``u1_body``: no booleans, no widening, no rounding."""

    if isinstance(value, (bool, np.bool_)):
        raise SubstrateSeamError(f"{label} must not be a boolean")
    if isinstance(value, np.ndarray):
        raise SubstrateSeamError(f"{label} must be a scalar, not an array")
    if isinstance(value, (int, np.integer)):
        integer = int(value)
        try:
            converted = float(integer)
        except (OverflowError, ValueError) as error:
            raise SubstrateSeamError(
                f"{label} is an integer not representable as float64"
            ) from error
        if not math.isfinite(converted) or int(converted) != integer:
            raise SubstrateSeamError(
                f"{label} is an integer not exactly representable as float64"
            )
        return converted
    if isinstance(value, (float, np.floating)):
        if isinstance(value, np.floating) and value.dtype.itemsize > 8:
            raise SubstrateSeamError(f"{label} is a float wider than float64")
        converted = float(value)
        if not math.isfinite(converted):
            raise SubstrateSeamError(f"{label} must be finite")
        return converted
    raise SubstrateSeamError(f"{label} must be a real non-boolean scalar")


def strict_step_count(value: Any) -> int:
    if isinstance(value, (bool, np.bool_)):
        raise SubstrateSeamError("step_count must not be a boolean")
    if not isinstance(value, (int, np.integer)):
        raise SubstrateSeamError("step_count must be an integer")
    count = int(value)
    if count < 1:
        raise SubstrateSeamError("step_count must be a positive integer")
    return count


def strict_direction(value: Any) -> str:
    if type(value) is not str or value not in DIRECTIONS:
        raise SubstrateSeamError(f"direction must be one of {list(DIRECTIONS)}")
    return value


def strict_bool(value: Any, *, label: str) -> bool:
    if type(value) is not bool:
        raise SubstrateSeamError(f"{label} must be a Python bool")
    return value


def gradient_lipschitz_bound(runtime_coupling: Any, n: int) -> float:
    """Foundation's declared (non-sharp) gradient Lipschitz constant.

    ``kuramotoGrad_lipschitz`` gives ``C = sum_ij 2|K_energy(i,j)| * ||e_i-e_j||``.
    ``||e_i-e_j||`` is ``sqrt 2`` off-diagonal and ``0`` on the diagonal, and
    ``2|K_energy| = |K_runtime|``, so ``C = sqrt 2 * sum_{i!=j} |K_runtime(i,j)|``.
    This is taken from the adapter's Foundation basis, not re-derived.
    """

    coupling = validate_runtime_coupling(runtime_coupling, n)
    off_diagonal = np.array(coupling, dtype=np.float64, copy=True)
    np.fill_diagonal(off_diagonal, 0.0)
    with np.errstate(over="raise", invalid="raise"):
        total = float(np.sum(np.abs(off_diagonal), dtype=np.float64))
    bound = math.sqrt(2.0) * total
    if not math.isfinite(bound):
        raise SubstrateSeamError("gradient Lipschitz bound is not finite")
    if bound <= 0.0:
        raise SubstrateSeamError(
            "gradient Lipschitz bound is zero; no step bound is defined for a "
            "coupling with no off-diagonal weight"
        )
    return bound


def max_stable_step(bound: float) -> float:
    """Descent-lemma step bound ``h <= 1/L`` for an ``L``-Lipschitz gradient."""

    value = strict_float64_scalar(bound, label="lipschitz bound")
    if value <= 0.0:
        raise SubstrateSeamError("lipschitz bound must be positive")
    step = 1.0 / value
    if not math.isfinite(step) or step <= 0.0:
        raise SubstrateSeamError("stability bound is not a usable float64 step")
    return step


def integrate(
    *,
    phase: Any,
    runtime_coupling: Any,
    step_size: Any,
    step_count: Any,
    direction: Any = "descend",
    allow_unstable_step: Any = False,
) -> dict[str, Any]:
    """Deterministic finite-step run of the Foundation reciprocal drift.

    ``descend``: ``phi_{k+1} = phi_k + h * drift(phi_k)`` (= ``phi_k - h*grad``).
    ``ascend``: ``phi_{k+1} = phi_k - h * drift(phi_k)`` — a deliberately wrong
    step, provided only so that a monotonicity test has something that must fail.
    """

    resolved_direction = strict_direction(direction)
    resolved_allow = strict_bool(allow_unstable_step, label="allow_unstable_step")
    resolved_step = strict_float64_scalar(step_size, label="step_size")
    if resolved_step <= 0.0:
        raise SubstrateSeamError("step_size must be strictly positive")
    resolved_count = strict_step_count(step_count)

    current = runtime_drift(phase, runtime_coupling)  # validates phase+coupling
    node_count = int(current.size)
    coupling = validate_runtime_coupling(runtime_coupling, node_count)
    energy_coupling = runtime_to_energy_coupling(coupling, node_count)
    current = np.array(phase, dtype=np.float64, copy=True).reshape(node_count)

    bound = gradient_lipschitz_bound(coupling, node_count)
    stable_step = max_stable_step(bound)
    if resolved_step > stable_step and not resolved_allow:
        raise SubstrateSeamError(
            f"step_size {resolved_step!r} exceeds the Foundation stability bound "
            f"{stable_step!r}; pass allow_unstable_step=True to run it as a control"
        )

    sign = 1.0 if resolved_direction == "descend" else -1.0
    steps: list[dict[str, Any]] = []

    def observe(index: int, state: np.ndarray) -> None:
        gradient = kuramoto_gradient(state, energy_coupling)
        with np.errstate(over="raise", invalid="raise"):
            norm = float(np.sqrt(np.sum(gradient * gradient, dtype=np.float64)))
        if not math.isfinite(norm):
            raise SubstrateSeamError("gradient norm is not finite")
        steps.append(
            {
                "step_index": index,
                "energy": kuramoto_energy(state, energy_coupling),
                "gradient_norm": norm,
                "phase": [float(item) for item in state.tolist()],
            }
        )

    observe(0, current)
    for index in range(1, resolved_count + 1):
        drift = runtime_drift(current, coupling)
        with np.errstate(over="raise", invalid="raise"):
            nxt = current + (sign * resolved_step) * drift
        if not np.all(np.isfinite(nxt)):
            raise SubstrateSeamError("finite step produced a non-finite phase")
        current = nxt
        observe(index, current)

    return {
        "seam_id": SEAM_ID,
        "node_count": node_count,
        "step_size": resolved_step,
        "step_count": resolved_count,
        "direction": resolved_direction,
        "allow_unstable_step": resolved_allow,
        "gradient_lipschitz_bound": bound,
        "max_stable_step": stable_step,
        "runtime_coupling_sha256": _sha256(np.ascontiguousarray(coupling).tobytes()),
        "initial_phase_sha256": _sha256(
            np.ascontiguousarray(steps[0]["phase"], dtype=np.float64).tobytes()
        ),
        "steps": steps,
    }


def seam_identity() -> dict[str, str]:
    return {
        "seam_id": SEAM_ID,
        "seam_sha256": _sha256(Path(__file__).read_bytes()),
        "foundation_drift_declaration": FOUNDATION_DRIFT_DECLARATION,
        "foundation_lipschitz_declaration": FOUNDATION_LIPSCHITZ_DECLARATION,
        "foundation_ascent_law_declaration": FOUNDATION_ASCENT_LAW_DECLARATION,
    }
