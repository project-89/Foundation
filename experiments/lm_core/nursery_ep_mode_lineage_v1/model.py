"""Generalized shared-carrier dynamics for Nursery EP Mode Lineage V1."""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass
from typing import Any, Mapping, Sequence

import numpy as np


LABELS = (-2, -1, 0, 1, 2)
FORWARD = {-2: -1, -1: 0, 0: 1, 1: 2, 2: -2}


class ModeLineageError(RuntimeError):
    """A frozen experiment invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ModeLineageError(message)


def wrap(value: Any) -> Any:
    array = np.asarray(value, dtype=np.float64)
    return (array + np.pi) % (2.0 * np.pi) - np.pi


def derived_seed(master_seed: int, purpose: str) -> int:
    raw = hashlib.sha256(f"NURSERY_EP_MODE_LINEAGE_V1/{master_seed}/{purpose}".encode()).digest()
    return int.from_bytes(raw[:8], "big") & ((1 << 63) - 1)


def rng_for(master_seed: int, purpose: str) -> np.random.Generator:
    return np.random.Generator(np.random.PCG64(derived_seed(master_seed, purpose)))


def topology_query_normal(
    master_seed: int,
    purpose: str,
    n: int,
    leading_shape: tuple[int, ...] = (),
) -> np.ndarray:
    """Draw a query bank whose original logical coordinates survive growth exactly."""

    require(n >= 32, "query topology is smaller than the logical carrier")
    base = rng_for(master_seed, purpose + "/logical-base").standard_normal(leading_shape + (32,))
    if n == 32:
        return base
    extra = rng_for(master_seed, purpose + f"/topology-extra-count={n - 32}").standard_normal(
        leading_shape + (n - 32,)
    )
    return np.concatenate((base, extra), axis=-1)


def codebook(master_seed: int) -> np.ndarray:
    offsets = rng_for(master_seed, "code-offsets").uniform(0.0, 2.0 * np.pi, 10)
    result = np.empty((2, 5, 16), dtype=np.float64)
    grid = np.arange(16, dtype=np.float64)
    for slot in range(2):
        for label_index, frequency in enumerate((1, 2, 3, 4, 5)):
            result[slot, label_index] = wrap(
                2.0 * np.pi * frequency * grid / 16.0 + offsets[5 * slot + label_index]
            )
    return result


def base_groups() -> tuple[tuple[int, ...], ...]:
    return tuple((index,) for index in range(32))


def exact_reciprocity(coupling: np.ndarray) -> bool:
    value = np.asarray(coupling, dtype=np.float64)
    return bool(
        value.ndim == 2
        and value.shape[0] == value.shape[1]
        and np.isfinite(value).all()
        and np.array_equal(value, value.T)
        and np.array_equal(np.diag(value), np.zeros(value.shape[0], dtype=np.float64))
    )


def drift(theta: np.ndarray, coupling: np.ndarray) -> np.ndarray:
    return (coupling * np.sin(theta[None, :] - theta[:, None])).sum(axis=1)


def target_members(
    groups: Sequence[Sequence[int]], target_code: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    indices: list[int] = []
    targets: list[float] = []
    weights: list[float] = []
    for base_index in range(16, 32):
        members = tuple(groups[base_index])
        for member in members:
            indices.append(member)
            targets.append(float(target_code[base_index - 16]))
            weights.append(1.0 / (16.0 * len(members)))
    return (
        np.asarray(indices, dtype=np.int64),
        np.asarray(targets, dtype=np.float64),
        np.asarray(weights, dtype=np.float64),
    )


def evolve(
    initial: np.ndarray,
    coupling: np.ndarray,
    noise: np.ndarray,
    *,
    groups: Sequence[Sequence[int]],
    dt: float,
    beta: float,
    source_code: np.ndarray | None = None,
    clamp_strength: float = 0.0,
    target_code: np.ndarray | None = None,
    signed_nudge: float = 0.0,
    sample_count: int = 0,
    sample_stride: int = 1,
) -> tuple[np.ndarray, np.ndarray]:
    state = np.asarray(initial, dtype=np.float64).copy()
    matrix = np.asarray(coupling, dtype=np.float64)
    increments = np.asarray(noise, dtype=np.float64)
    require(increments.ndim == 2 and increments.shape[1] == len(state), "noise shape drift")
    require(matrix.shape == (len(state), len(state)), "coupling/state shape drift")
    require(exact_reciprocity(matrix), "coupling is not exactly reciprocal")
    input_indices = np.asarray([group[0] for group in groups[:16]], dtype=np.int64)
    require(all(len(group) == 1 for group in groups[:16]), "input boundary may not be split")
    if source_code is not None:
        require(source_code.shape == (16,), "source code shape drift")
    if target_code is not None:
        loss_indices, loss_targets, loss_weights = target_members(groups, target_code)
    else:
        loss_indices = loss_targets = loss_weights = None
    scale = math.sqrt(2.0 * dt / beta)
    samples: list[np.ndarray] = []
    first_sample = len(increments) - sample_count * sample_stride
    require(first_sample >= 0, "sample schedule exceeds evolution length")
    for step, xi in enumerate(increments, 1):
        flow = drift(state, matrix)
        if source_code is not None and clamp_strength:
            flow[input_indices] += clamp_strength * np.sin(source_code - state[input_indices])
        if target_code is not None and signed_nudge:
            require(loss_indices is not None and loss_targets is not None and loss_weights is not None, "loss map absent")
            flow[loss_indices] -= signed_nudge * loss_weights * np.sin(
                state[loss_indices] - loss_targets
            )
        state = wrap(state + dt * flow + scale * xi)
        if sample_count and step > first_sample and (step - first_sample) % sample_stride == 0:
            samples.append(state.copy())
    require(len(samples) == sample_count, "sample count drift")
    return state, np.asarray(samples, dtype=np.float64)


def mean_observable(samples: np.ndarray) -> np.ndarray:
    values = np.asarray(samples, dtype=np.float64)
    require(values.ndim == 2 and len(values) > 0, "observable samples absent")
    delta = values[:, :, None] - values[:, None, :]
    return np.cos(delta).mean(axis=0)


def train_association(
    coupling: np.ndarray,
    *,
    groups: Sequence[Sequence[int]],
    source: int,
    target: int,
    codes: np.ndarray,
    master_seed: int,
    stage: str,
    passes: int = 8,
    conflict_protection_strength: float = 0.0,
    innovation_base_size: int | None = None,
    base_update_scale: float = 0.0,
) -> np.ndarray:
    proposal = np.asarray(coupling, dtype=np.float64).copy()
    n = proposal.shape[0]
    dt = 0.01
    beta = 20.0
    total_steps = 856
    sample_count = 64
    sample_stride = 4
    nudge = 0.1
    require(conflict_protection_strength >= 0.0, "conflict protection strength is negative")
    if innovation_base_size is not None:
        require(0 < innovation_base_size < n, "innovation base size does not expose new nodes")
        require(0.0 <= base_update_scale <= 1.0, "base update scale is outside [0,1]")
    protected_before = proposal[:innovation_base_size, :innovation_base_size].copy() if innovation_base_size else None
    for pass_index in range(passes):
        prefix = f"{stage}/source={source}/target={target}/pass={pass_index}/n={n}"
        initial = rng_for(master_seed, prefix + "/initial").standard_normal(n)
        free_noise = rng_for(master_seed, prefix + "/free").standard_normal((total_steps, n))
        signed_noise = rng_for(master_seed, prefix + "/signed").standard_normal((total_steps, n))
        source_code = codes[0, LABELS.index(source)]
        target_code = codes[1, LABELS.index(target)]
        free_terminal, _ = evolve(
            initial,
            proposal,
            free_noise,
            groups=groups,
            dt=dt,
            beta=beta,
            source_code=source_code,
            clamp_strength=6.0,
        )
        _, minus = evolve(
            free_terminal,
            proposal,
            signed_noise,
            groups=groups,
            dt=dt,
            beta=beta,
            source_code=source_code,
            clamp_strength=6.0,
            target_code=target_code,
            signed_nudge=nudge,
            sample_count=sample_count,
            sample_stride=sample_stride,
        )
        _, plus = evolve(
            free_terminal,
            proposal,
            signed_noise,
            groups=groups,
            dt=dt,
            beta=beta,
            source_code=source_code,
            clamp_strength=6.0,
            target_code=target_code,
            signed_nudge=-nudge,
            sample_count=sample_count,
            sample_stride=sample_stride,
        )
        contrast = (mean_observable(minus) - mean_observable(plus)) / (2.0 * nudge)
        for left in range(n):
            for right in range(left + 1, n):
                delta = -0.05 * contrast[left, right] - 0.05 * 0.01 * proposal[left, right]
                if delta * proposal[left, right] < 0.0:
                    delta /= 1.0 + conflict_protection_strength * abs(proposal[left, right])
                if innovation_base_size is not None and left < innovation_base_size and right < innovation_base_size:
                    delta *= base_update_scale
                value = float(np.clip(proposal[left, right] + delta, -6.0, 6.0))
                proposal[left, right] = proposal[right, left] = value
        np.fill_diagonal(proposal, 0.0)
        if innovation_base_size is not None and base_update_scale == 0.0:
            require(
                np.array_equal(proposal[:innovation_base_size, :innovation_base_size], protected_before),
                "post-growth write changed the protected base carrier",
            )
    require(exact_reciprocity(proposal), "trained proposal lost reciprocity")
    return proposal


def coarse_state(theta: np.ndarray, groups: Sequence[Sequence[int]]) -> np.ndarray:
    state = np.asarray(theta, dtype=np.float64)
    coarse = []
    for group in groups:
        z = np.exp(1j * state[np.asarray(group, dtype=np.int64)]).mean()
        require(abs(z) > 1e-12, "a topology group has undefined circular mean")
        coarse.append(float(np.angle(z)))
    return np.asarray(coarse, dtype=np.float64)


def decode_output(coarse: np.ndarray, candidate_codes: np.ndarray) -> tuple[int, float, list[float]]:
    scores = np.abs(
        np.mean(np.exp(1j * (coarse[16:32][None, :] - candidate_codes)), axis=1)
    )
    order = np.argsort(scores)
    margin = float(scores[order[-1]] - scores[order[-2]])
    return LABELS[int(order[-1])], margin, [float(value) for value in scores]


def fingerprint(coarse: np.ndarray) -> list[float]:
    """Frozen topology-relative harmonic signature of the output cycle."""

    phase = np.asarray(coarse, dtype=np.float64)
    require(phase.shape == (32,), "fingerprint expects the 32-node logical quotient")
    result: list[float] = []
    recalled = phase[16:32]
    edge_delta = wrap(np.roll(recalled, -1) - recalled)
    for harmonic in (1, 2, 3, 4):
        value = np.exp(1j * harmonic * edge_delta).mean()
        result.extend((float(value.real), float(value.imag)))
    return result


def fingerprint_distance(left: Sequence[float], right: Sequence[float]) -> float:
    return float(np.linalg.norm(np.asarray(left) - np.asarray(right)))


def phase_lock_score(samples: np.ndarray, groups: Sequence[Sequence[int]]) -> float:
    coarse = np.stack([coarse_state(row, groups) for row in samples], axis=0)
    relative = wrap(coarse[:, 1:] - coarse[:, :1])
    concentration = np.abs(np.exp(1j * relative).mean(axis=0))
    return float(concentration.mean())


@dataclass(frozen=True)
class QueryResult:
    decoded: int
    fingerprint: tuple[float, ...]
    margin: float
    phase_lock_score: float


def query(
    coupling: np.ndarray,
    *,
    groups: Sequence[Sequence[int]],
    source: int,
    codes: np.ndarray,
    master_seed: int,
    replicate: int,
    cue_steps: int,
    release_steps: int,
    release_sample_count: int,
    release_sample_stride: int,
) -> QueryResult:
    n = coupling.shape[0]
    prefix = f"query/source={source}/replicate={replicate}"
    initial = topology_query_normal(master_seed, prefix + "/initial", n)
    pulse_noise = topology_query_normal(
        master_seed, prefix + f"/pulse={cue_steps}", n, (cue_steps,)
    )
    release_noise = topology_query_normal(
        master_seed, prefix + f"/release={release_steps}", n, (release_steps,)
    )
    state, _ = evolve(
        initial,
        coupling,
        pulse_noise,
        groups=groups,
        dt=0.01,
        beta=20.0,
        source_code=codes[0, LABELS.index(source)],
        clamp_strength=6.0,
    )
    state, samples = evolve(
        state,
        coupling,
        release_noise,
        groups=groups,
        dt=0.01,
        beta=20.0,
        sample_count=release_sample_count,
        sample_stride=release_sample_stride,
    )
    coarse = coarse_state(state, groups)
    decoded, margin, _ = decode_output(coarse, codes[1])
    return QueryResult(
        decoded=decoded,
        fingerprint=tuple(fingerprint(coarse)),
        margin=margin,
        phase_lock_score=phase_lock_score(samples, groups),
    )


def select_split_nodes(coupling: np.ndarray, count: int) -> tuple[int, ...]:
    require(coupling.shape == (32, 32), "split selection requires base carrier")
    strength = np.abs(coupling).sum(axis=1)
    eligible = list(range(16, 32))
    eligible.sort(key=lambda index: (-float(strength[index]), index))
    return tuple(sorted(eligible[:count]))


def split_carrier(
    coupling: np.ndarray, *, count: int, sibling_coupling: float
) -> tuple[np.ndarray, tuple[tuple[int, ...], ...], tuple[int, ...]]:
    base = np.asarray(coupling, dtype=np.float64)
    selected = select_split_nodes(base, count)
    groups = [list(group) for group in base_groups()]
    for base_index in selected:
        groups[base_index].append(32 + len([i for i in selected if i < base_index]))
    n = 32 + count
    grown = np.zeros((n, n), dtype=np.float64)
    for left in range(32):
        for right in range(left + 1, 32):
            value = base[left, right] / (len(groups[left]) * len(groups[right]))
            for physical_left in groups[left]:
                for physical_right in groups[right]:
                    grown[physical_left, physical_right] = grown[physical_right, physical_left] = value
    for base_index in selected:
        left, right = groups[base_index]
        grown[left, right] = grown[right, left] = sibling_coupling
    frozen_groups = tuple(tuple(group) for group in groups)
    require(exact_reciprocity(grown), "grown carrier lost reciprocity")
    for left in range(32):
        for right in range(left + 1, 32):
            carried = sum(grown[i, j] for i in groups[left] for j in groups[right])
            require(carried == base[left, right], "split coupling conservation failed")
    return grown, frozen_groups, selected


def merge_carrier(
    coupling: np.ndarray, groups: Sequence[Sequence[int]]
) -> np.ndarray:
    grown = np.asarray(coupling, dtype=np.float64)
    merged = np.zeros((32, 32), dtype=np.float64)
    for left in range(32):
        for right in range(left + 1, 32):
            value = float(sum(grown[i, j] for i in groups[left] for j in groups[right]))
            merged[left, right] = merged[right, left] = value
    require(exact_reciprocity(merged), "merged carrier lost reciprocity")
    return merged


def scrambled_carrier(coupling: np.ndarray, master_seed: int) -> np.ndarray:
    value = np.asarray(coupling, dtype=np.float64)
    indices = np.triu_indices(len(value), 1)
    edges = value[indices].copy()
    rng_for(master_seed, "mode-scramble").shuffle(edges)
    result = np.zeros_like(value)
    result[indices] = edges
    result[(indices[1], indices[0])] = edges
    require(exact_reciprocity(result), "scrambled carrier lost reciprocity")
    return result
