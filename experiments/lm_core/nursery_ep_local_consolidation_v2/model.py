"""Edge-local metaplasticity layered on the V1 reciprocal carrier."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np

from experiments.lm_core.nursery_ep_mode_lineage_v1.model import (
    LABELS,
    codebook,
    exact_reciprocity,
    evolve,
    mean_observable,
    require,
    rng_for,
    split_carrier,
)


@dataclass(frozen=True)
class ConsolidatedCarrier:
    coupling: np.ndarray
    hardness: np.ndarray
    groups: tuple[tuple[int, ...], ...]


def exact_hardness(hardness: np.ndarray) -> bool:
    value = np.asarray(hardness, dtype=np.float64)
    return bool(
        value.ndim == 2
        and value.shape[0] == value.shape[1]
        and np.isfinite(value).all()
        and (value >= 0.0).all()
        and np.array_equal(value, value.T)
        and np.array_equal(np.diag(value), np.zeros(value.shape[0], dtype=np.float64))
    )


def base_carrier() -> ConsolidatedCarrier:
    zero = np.zeros((32, 32), dtype=np.float64)
    groups = tuple((index,) for index in range(32))
    return ConsolidatedCarrier(zero.copy(), zero.copy(), groups)


def consolidated_delta(delta: float, coupling: float, hardness: float, alpha: float) -> float:
    require(alpha >= 0.0 and hardness >= 0.0, "negative consolidation parameter")
    if delta * coupling < 0.0:
        return delta / (1.0 + alpha * hardness)
    return delta


def train_association(
    carrier: ConsolidatedCarrier,
    *,
    source: int,
    target: int,
    codes: np.ndarray,
    master_seed: int,
    stage: str,
    alpha: float,
    hardness_max: float,
    passes: int = 8,
    innovation_base_size: int | None = None,
    base_update_scale: float = 0.0,
) -> ConsolidatedCarrier:
    proposal = np.asarray(carrier.coupling, dtype=np.float64).copy()
    entry = proposal.copy()
    frozen_hardness = np.asarray(carrier.hardness, dtype=np.float64)
    groups = carrier.groups
    n = proposal.shape[0]
    require(exact_reciprocity(proposal), "entry coupling is not reciprocal")
    require(exact_hardness(frozen_hardness), "entry hardness is invalid")
    require(frozen_hardness.shape == proposal.shape, "hardness/coupling shape drift")
    require(alpha >= 0.0 and hardness_max > 0.0, "invalid consolidation bounds")
    if innovation_base_size is not None:
        require(0 < innovation_base_size < n, "innovation base size does not expose new nodes")
        require(0.0 <= base_update_scale <= 1.0, "base update scale is outside [0,1]")
    dt = 0.01
    beta = 20.0
    total_steps = 856
    sample_count = 64
    sample_stride = 4
    nudge = 0.1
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
                nominal = -0.05 * contrast[left, right] - 0.05 * 0.01 * proposal[left, right]
                delta = consolidated_delta(
                    float(nominal),
                    float(proposal[left, right]),
                    float(frozen_hardness[left, right]),
                    alpha,
                )
                if innovation_base_size is not None and left < innovation_base_size and right < innovation_base_size:
                    delta *= base_update_scale
                value = float(np.clip(proposal[left, right] + delta, -6.0, 6.0))
                proposal[left, right] = proposal[right, left] = value
        np.fill_diagonal(proposal, 0.0)
    committed_work = np.abs(proposal - entry)
    hardness = np.minimum(hardness_max, frozen_hardness + committed_work)
    hardness = (hardness + hardness.T) / 2.0
    np.fill_diagonal(hardness, 0.0)
    require(exact_reciprocity(proposal), "trained proposal lost reciprocity")
    require(exact_hardness(hardness), "committed hardness is invalid")
    require((hardness >= frozen_hardness).all(), "committed hardness softened")
    return ConsolidatedCarrier(proposal, hardness, groups)


def split_consolidated_carrier(
    carrier: ConsolidatedCarrier, *, count: int, sibling_coupling: float
) -> tuple[ConsolidatedCarrier, tuple[int, ...]]:
    grown_k, groups, selected = split_carrier(
        carrier.coupling, count=count, sibling_coupling=sibling_coupling
    )
    n = grown_k.shape[0]
    grown_h = np.zeros((n, n), dtype=np.float64)
    for left in range(32):
        for right in range(left + 1, 32):
            value = carrier.hardness[left, right]
            for physical_left in groups[left]:
                for physical_right in groups[right]:
                    grown_h[physical_left, physical_right] = value
                    grown_h[physical_right, physical_left] = value
    result = ConsolidatedCarrier(grown_k, grown_h, groups)
    require(exact_hardness(result.hardness), "grown hardness is invalid")
    return result, selected


def merge_consolidated_carrier(carrier: ConsolidatedCarrier) -> ConsolidatedCarrier:
    from experiments.lm_core.nursery_ep_mode_lineage_v1.model import merge_carrier

    merged_k = merge_carrier(carrier.coupling, carrier.groups)
    merged_h = np.zeros((32, 32), dtype=np.float64)
    for left in range(32):
        for right in range(left + 1, 32):
            value = max(
                carrier.hardness[i, j]
                for i in carrier.groups[left]
                for j in carrier.groups[right]
            )
            merged_h[left, right] = merged_h[right, left] = value
    groups = tuple((index,) for index in range(32))
    result = ConsolidatedCarrier(merged_k, merged_h, groups)
    require(exact_hardness(result.hardness), "merged hardness is invalid")
    return result


def calibration_codes(master_seed: int) -> np.ndarray:
    return codebook(master_seed)
