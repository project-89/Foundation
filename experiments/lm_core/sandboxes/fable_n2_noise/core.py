"""Small symmetric two-slot memory used by the N2 noise toy lane.

The model deliberately isolates one mechanism: temporal pairs are presented
as a previous-state/live-state conjunction and consolidated into a symmetric
coupling matrix.  There is no claim that this is the full lattice runtime.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Mapping

import numpy as np


STATES = (-1, 0, 1)
FORWARD = {-1: 0, 0: 1, 1: -1}
REVERSE = {value: key for key, value in FORWARD.items()}


@dataclass(frozen=True)
class Model:
    nodes_per_slot: int
    gain: float
    dt: float
    cue_strength: float
    relax_steps: int
    block_gains: tuple[float, float, float]

    @property
    def node_count(self) -> int:
        return 2 * self.nodes_per_slot


def make_codes(nodes_per_slot: int, seed: int) -> dict[int, tuple[np.ndarray, np.ndarray]]:
    """Make separated Fourier phase codes with seeded global phases."""
    if nodes_per_slot < 7:
        raise ValueError("nodes_per_slot must be at least 7")
    rng = np.random.default_rng(seed)
    index = np.arange(nodes_per_slot)
    frequencies = {-1: 1, 0: 2, 1: 3}
    return {
        state: (
            2.0 * np.pi * frequencies[state] * index / nodes_per_slot
            + rng.uniform(0.0, 2.0 * np.pi),
            2.0 * np.pi * frequencies[state] * index / nodes_per_slot
            + rng.uniform(0.0, 2.0 * np.pi),
        )
        for state in STATES
    }


def block_weights(model: Model) -> np.ndarray:
    g11, g22, cross = model.block_gains
    n = model.nodes_per_slot
    weights = np.empty((2 * n, 2 * n), dtype=np.float64)
    weights[:n, :n] = g11
    weights[n:, n:] = g22
    weights[:n, n:] = cross
    weights[n:, :n] = cross
    return weights


def training_pairs(
    arm: str,
    laps: int,
    rng: np.random.Generator,
) -> list[tuple[int, int]]:
    """Return the frozen teaching events for one arm.

    Scrambled teaching keeps the cue counts fixed but samples a non-self
    target independently at each opportunity.  It is scored against the
    forward map as a negative control, never relabelled after observation.
    """
    if arm not in {"forward", "reverse", "scrambled"}:
        raise ValueError(f"unknown arm: {arm}")
    mapping = FORWARD if arm == "forward" else REVERSE
    pairs: list[tuple[int, int]] = []
    for _ in range(laps):
        for current in (0, 1, -1):
            if arm == "scrambled":
                candidates = sorted(state for state in STATES if state != current)
                target = candidates[int(rng.integers(0, len(candidates)))]
            else:
                target = mapping[current]
            pairs.append((current, target))
    return pairs


def learn(
    model: Model,
    codes: Mapping[int, tuple[np.ndarray, np.ndarray]],
    pairs: Iterable[tuple[int, int]],
    learning_rate: float,
) -> np.ndarray:
    """Consolidate ordered observations with an exactly symmetric rule."""
    coupling = np.zeros((model.node_count, model.node_count), dtype=np.float64)
    weights = block_weights(model)
    for current, target in pairs:
        phase = np.concatenate((codes[current][0], codes[target][1]))
        delta = phase[:, None] - phase[None, :]
        desired = weights * (model.gain * np.cos(delta))
        coupling += learning_rate * (desired - coupling)
        np.fill_diagonal(coupling, 0.0)
        coupling = 0.5 * (coupling + coupling.T)
        if not np.array_equal(coupling, coupling.T):
            raise AssertionError("learned coupling lost exact symmetry")
    return coupling


def query(
    model: Model,
    coupling: np.ndarray,
    codes: Mapping[int, tuple[np.ndarray, np.ndarray]],
    current: int,
    cue_noise_sigma: float,
    dynamics_noise_sigma: float,
    rng: np.random.Generator,
) -> tuple[int, float]:
    """Relax from a noisy cue and return the slot-two state and overlap."""
    n = model.nodes_per_slot
    phase = rng.uniform(0.0, 2.0 * np.pi, model.node_count)
    cue = codes[current][0]
    phase[:n] = cue + cue_noise_sigma * rng.normal(size=n)
    noise_scale = dynamics_noise_sigma * np.sqrt(model.dt)
    for _ in range(model.relax_steps):
        differences = phase[None, :] - phase[:, None]
        flow = (coupling * np.sin(differences)).sum(axis=1)
        flow[:n] += model.cue_strength * np.sin(cue - phase[:n])
        phase += model.dt * flow
        if dynamics_noise_sigma:
            phase += noise_scale * rng.normal(size=model.node_count)

    overlaps = {
        state: float(abs(np.mean(np.exp(1j * (phase[n:] - codes[state][1])))))
        for state in STATES
    }
    ranked = sorted(overlaps.items(), key=lambda item: (-item[1], item[0]))
    return ranked[0][0], ranked[0][1]


def expected_map(arm: str) -> Mapping[int, int]:
    if arm == "forward":
        return FORWARD
    if arm == "reverse":
        return REVERSE
    if arm == "scrambled":
        return FORWARD
    raise ValueError(f"unknown arm: {arm}")
