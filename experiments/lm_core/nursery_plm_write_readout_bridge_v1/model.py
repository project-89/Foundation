"""Mechanism-localization primitives for the PLM write/readout bridge."""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass
from typing import Any, Iterable, Mapping

import numpy as np

from experiments.lm_core.nursery_npd_capacity_surface_v1 import model as base


N = base.N_NODES
N_INPUT = base.N_INPUT
N_OUTPUT = base.N_OUTPUT
ASSOCIATIONS = 4
SUPPORTS = ("deep_sparse", "dense_zero")
CODE_GEOMETRIES = ("legacy_random", "balanced_harmonic")
DIRECTIONS = ("legacy_negative", "ep_descent_positive")


class BridgeError(RuntimeError):
    """A frozen bridge invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise BridgeError(message)


def stable_seed(master_seed: int, purpose: str) -> int:
    raw = hashlib.sha256(
        f"NURSERY_PLM_WRITE_READOUT_BRIDGE_V1/{master_seed}/{purpose}".encode("utf-8")
    ).digest()
    return int.from_bytes(raw[:8], "big") & ((1 << 63) - 1)


def rng_for(master_seed: int, purpose: str) -> np.random.Generator:
    return np.random.Generator(np.random.PCG64(stable_seed(master_seed, purpose)))


def wrap(value: Any) -> np.ndarray:
    array = np.asarray(value, dtype=np.float64)
    return (array + np.pi) % (2.0 * np.pi) - np.pi


@dataclass(frozen=True)
class Support:
    name: str
    coupling: np.ndarray
    edge_mask: np.ndarray


def build_support(master_seed: int, name: str) -> Support:
    require(name in SUPPORTS, "unknown support")
    if name == "deep_sparse":
        scaffold = base.build_scaffold(master_seed, "deep", 0.01)
        return Support(name, scaffold.coupling.copy(), scaffold.edge_mask.copy())
    coupling = np.zeros((N, N), dtype=np.float64)
    edge_mask = ~np.eye(N, dtype=bool)
    require(base.exact_reciprocity(coupling), "dense support is not reciprocal")
    return Support(name, coupling, edge_mask)


def balanced_codes(master_seed: int) -> tuple[np.ndarray, np.ndarray]:
    grid = np.arange(N_INPUT, dtype=np.float64)
    offsets = rng_for(master_seed, "balanced-code-offsets").uniform(
        -np.pi, np.pi, 2 * ASSOCIATIONS
    )
    source: list[np.ndarray] = []
    target: list[np.ndarray] = []
    for association in range(ASSOCIATIONS):
        left = wrap(2.0 * np.pi * (association + 1) * grid / N_INPUT + offsets[association])
        right = wrap(
            2.0 * np.pi * (association + 5) * grid / N_OUTPUT
            + offsets[ASSOCIATIONS + association]
        )
        source.append(wrap(left - left[0]))
        target.append(wrap(right - right[0]))
    result = np.asarray(source), np.asarray(target)
    for bank in result:
        require(
            max(abs(np.exp(1j * row).mean()) for row in bank) < 1e-12,
            "balanced code has intrinsic concentration",
        )
        for left in range(ASSOCIATIONS):
            for right in range(left + 1, ASSOCIATIONS):
                require(
                    abs(np.exp(1j * (bank[left] - bank[right])).mean()) < 1e-12,
                    "balanced codebook is not orthogonal",
                )
    return result


def code_pair(master_seed: int, geometry: str) -> tuple[np.ndarray, np.ndarray]:
    require(geometry in CODE_GEOMETRIES, "unknown code geometry")
    if geometry == "balanced_harmonic":
        return balanced_codes(master_seed)
    return (
        base.phase_codebook(master_seed, "source")[:ASSOCIATIONS].copy(),
        base.phase_codebook(master_seed, "target")[:ASSOCIATIONS].copy(),
    )


def joint_state(source: np.ndarray, target: np.ndarray) -> np.ndarray:
    result = np.concatenate((source, target)).astype(np.float64, copy=False)
    require(result.shape == (N,), "joint state shape drift")
    return result


def kuramoto_energy(theta: np.ndarray, coupling: np.ndarray) -> float:
    upper = np.triu_indices(N, 1)
    delta = theta[upper[1]] - theta[upper[0]]
    return float(-np.sum(coupling[upper] * np.cos(delta)))


def drift_rms(theta: np.ndarray, coupling: np.ndarray) -> float:
    return float(np.sqrt(np.mean(base.drift(theta, coupling) ** 2)))


def relational_vector(theta: np.ndarray, output_only: bool) -> np.ndarray:
    state = np.asarray(theta, dtype=np.float64)
    view = state[N_INPUT:] if output_only else state
    return wrap(view[1:] - view[:1])


def relational_error(theta: np.ndarray, target: np.ndarray) -> float:
    delta = wrap(np.asarray(theta) - np.asarray(target))
    gauge = float(np.angle(np.exp(1j * delta).mean()))
    return float(np.sqrt(np.mean(wrap(delta - gauge) ** 2)))


def template_scores(theta: np.ndarray, targets: np.ndarray) -> np.ndarray:
    return np.abs(
        np.exp(1j * (np.asarray(theta)[N_INPUT:][None, :] - np.asarray(targets))).mean(axis=1)
    )


def template_record(theta: np.ndarray, targets: np.ndarray, intended: int) -> dict[str, Any]:
    scores = template_scores(theta, targets)
    order = np.argsort(scores)
    return {
        "correct": bool(int(order[-1]) == intended),
        "intended_score": float(scores[intended]),
        "margin": float(scores[order[-1]] - scores[order[-2]]),
        "winner": int(order[-1]),
        "winner_score": float(scores[order[-1]]),
    }


def circular_centroid(rows: Iterable[np.ndarray]) -> np.ndarray:
    values = np.asarray(list(rows), dtype=np.float64)
    require(values.ndim == 2 and len(values) > 0, "centroid rows absent")
    z = np.exp(1j * values).mean(axis=0)
    require(bool(np.all(np.abs(z) > 1e-8)), "centroid coordinate undefined")
    return np.angle(z)


def centroid_decode(vector: np.ndarray, centroids: list[np.ndarray]) -> tuple[int, float]:
    scores = np.asarray(
        [float(np.cos(wrap(np.asarray(vector) - centroid)).mean()) for centroid in centroids]
    )
    order = np.argsort(scores)
    return int(order[-1]), float(scores[order[-1]] - scores[order[-2]])


def _contrast(
    support: Support,
    residual: np.ndarray,
    source: np.ndarray,
    target: np.ndarray,
    *,
    master_seed: int,
    geometry: str,
    association: int,
    pass_index: int,
    total_steps: int,
) -> np.ndarray:
    prefix = f"write/{geometry}/association={association}/pass={pass_index}"
    initial = rng_for(master_seed, prefix + "/initial").standard_normal(N)
    free_noise = rng_for(master_seed, prefix + "/free").standard_normal((total_steps, N))
    signed_noise = rng_for(master_seed, prefix + "/signed").standard_normal((total_steps, N))
    total = support.coupling + residual
    free_terminal, _ = base.evolve(
        initial,
        total,
        free_noise,
        source_code=source,
        clamp_strength=6.0,
    )
    _, attractive = base.evolve(
        free_terminal,
        total,
        signed_noise,
        source_code=source,
        clamp_strength=6.0,
        target_code=target,
        signed_nudge=0.1,
        sample_count=64,
        sample_stride=4,
    )
    _, repulsive = base.evolve(
        free_terminal,
        total,
        signed_noise,
        source_code=source,
        clamp_strength=6.0,
        target_code=target,
        signed_nudge=-0.1,
        sample_count=64,
        sample_stride=4,
    )
    return (base.mean_observable(attractive) - base.mean_observable(repulsive)) / 0.2


def contrast_settling_cosine(
    support: Support,
    source: np.ndarray,
    target: np.ndarray,
    *,
    master_seed: int,
    geometry: str,
    association: int,
) -> float:
    zero = np.zeros((N, N), dtype=np.float64)
    short = _contrast(
        support,
        zero,
        source,
        target,
        master_seed=master_seed,
        geometry=geometry,
        association=association,
        pass_index=0,
        total_steps=856,
    )[support.edge_mask]
    long = _contrast(
        support,
        zero,
        source,
        target,
        master_seed=master_seed,
        geometry=geometry,
        association=association,
        pass_index=0,
        total_steps=1712,
    )[support.edge_mask]
    denominator = float(np.linalg.norm(short) * np.linalg.norm(long))
    require(denominator > 0.0, "contrast settling vector vanished")
    return float(np.dot(short, long) / denominator)


def train_one(
    support: Support,
    source: np.ndarray,
    target: np.ndarray,
    *,
    master_seed: int,
    geometry: str,
    association: int,
    direction: str,
    passes: int = 8,
) -> np.ndarray:
    require(direction in DIRECTIONS, "unknown write direction")
    proposal = np.zeros((N, N), dtype=np.float64)
    sign = -1.0 if direction == "legacy_negative" else 1.0
    for pass_index in range(passes):
        contrast = _contrast(
            support,
            proposal,
            source,
            target,
            master_seed=master_seed,
            geometry=geometry,
            association=association,
            pass_index=pass_index,
            total_steps=856,
        )
        total = support.coupling + proposal
        delta = sign * 0.05 * contrast - 0.0005 * proposal
        opposing = delta * total < 0.0
        delta[opposing] /= 1.0 + 8.0 * np.abs(total[opposing])
        delta *= support.edge_mask
        updated = np.clip(total + delta, -6.0, 6.0)
        proposal = (updated - support.coupling) * support.edge_mask
        proposal = (proposal + proposal.T) / 2.0
        np.fill_diagonal(proposal, 0.0)
    require(base.exact_reciprocity(proposal), "trained residual lost reciprocity")
    require(not bool(np.any(proposal[~support.edge_mask])), "trained residual left support")
    return proposal


@dataclass
class Trial:
    initial: np.ndarray
    cue: np.ndarray | None
    washout: np.ndarray | None
    terminal: np.ndarray
    phase_lock: float


def planted_trial(
    coupling: np.ndarray,
    target: np.ndarray,
    *,
    master_seed: int,
    geometry: str,
    association: int,
    replicate: int,
) -> Trial:
    displacement = rng_for(
        master_seed, f"planted/{geometry}/association={association}/replicate={replicate}/displacement"
    ).standard_normal(N)
    displacement -= displacement.mean()
    initial = wrap(target + 0.35 * displacement)
    terminal, samples = base.evolve(
        initial,
        coupling,
        np.zeros((800, N), dtype=np.float64),
        sample_count=64,
        sample_stride=4,
    )
    return Trial(initial, None, None, terminal, base.phase_lock_score(samples))


def source_trial(
    coupling: np.ndarray,
    source: np.ndarray,
    *,
    master_seed: int,
    geometry: str,
    association: int,
    replicate: int,
    perturbed: bool,
) -> Trial:
    prefix = f"source/{geometry}/association={association}/replicate={replicate}"
    initial = rng_for(master_seed, prefix + "/initial").standard_normal(N)
    cue_noise = rng_for(master_seed, prefix + "/cue").standard_normal((800, N))
    release_noise = rng_for(master_seed, prefix + "/release").standard_normal((400, N))
    cue, _ = base.evolve(
        initial,
        coupling,
        cue_noise,
        source_code=source,
        clamp_strength=6.0,
    )
    state = cue.copy()
    if perturbed:
        displacement = rng_for(master_seed, prefix + "/perturbation").standard_normal(N)
        state = wrap(state + 0.35 * displacement)
    washout, _ = base.evolve(state, coupling, release_noise[:64])
    terminal, samples = base.evolve(
        washout,
        coupling,
        release_noise[64:],
        sample_count=64,
        sample_stride=4,
    )
    return Trial(initial, cue, washout, terminal, base.phase_lock_score(samples))


def mean(values: Iterable[float]) -> float:
    rows = list(values)
    require(bool(rows), "mean rows absent")
    return float(np.mean(rows))


def fidelity(records: Iterable[dict[str, Any]]) -> float:
    rows = list(records)
    require(bool(rows), "fidelity rows absent")
    return sum(bool(row["correct"]) for row in rows) / len(rows)


def classify(result: Mapping[str, Any]) -> tuple[str, str | None]:
    if not result["decoder_sentinel"]["passed"] or not result["custody_passed"]:
        return "INVALID_ASSAY", None
    primary = result["primary"]
    if primary["contrast_settling_cosine"] < 0.80:
        return "WRITE_ESTIMATOR_SETTLING_BOTTLENECK", None
    sign_confirmed = bool(
        primary["ep_energy_delta"] < 0.0
        and primary["legacy_energy_delta"] > 0.0
        and primary["legacy_energy_delta"] - primary["ep_energy_delta"] >= 0.25
    )
    corrected = primary["corrected"]
    if (
        corrected["planted_error_advantage"] < 0.10
        or corrected["planted_template_fidelity"] < 0.75
        or corrected["planted_phase_lock"] < 0.90
    ):
        remaining = "BASIN_INSTALLATION_BOTTLENECK"
    elif corrected["terminal_full_centroid_fidelity"] >= 0.70 and corrected["terminal_output_centroid_fidelity"] < 0.50:
        remaining = "OUTPUT_BOUNDARY_OBSERVABILITY_BOTTLENECK"
    elif corrected["cue_output_centroid_fidelity"] < 0.75 or corrected["washout_output_centroid_fidelity"] < 0.70:
        remaining = "SOURCE_TO_STATE_BINDING_BOTTLENECK"
    elif corrected["terminal_output_centroid_fidelity"] < 0.70 or corrected["perturbed_terminal_output_centroid_fidelity"] < 0.60:
        remaining = "AUTONOMOUS_RELEASE_ESCAPE_BOTTLENECK"
    elif corrected["terminal_output_centroid_fidelity"] >= 0.70 and corrected["terminal_template_fidelity"] < 0.50:
        remaining = "DECODER_GEOMETRY_BOTTLENECK"
    else:
        remaining = "ONE_WRITE_ADDRESSABILITY_PASS"
    if sign_confirmed:
        return "WRITE_DIRECTION_BOTTLENECK", remaining
    return remaining, None
