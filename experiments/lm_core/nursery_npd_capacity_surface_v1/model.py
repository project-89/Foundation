"""Matched sparse reciprocal substrates and sequential PLM-capacity assay."""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass
from typing import Any, Iterable, Mapping, Sequence

import numpy as np


N_NODES = 32
N_INPUT = 16
N_OUTPUT = 16
N_PATTERNS = 10
ARMS = ("flat", "shallow", "deep", "scrambled")
EXPECTED_COMPONENT_TRACES = {
    "flat": (1, 1, 1),
    "shallow": (2, 2, 1),
    "deep": (8, 2, 1),
    "scrambled": (1, 1, 1),
}
WEIGHT_RATIOS = {"high": 1.5, "mid": 0.75, "low": 0.25}
EXPECTED_CLASS_EDGES = {"high": 48, "mid": 48, "low": 32}
EXPECTED_CLASS_DEGREES = {"high": 3, "mid": 3, "low": 2}


class CapacitySurfaceError(RuntimeError):
    """A frozen capacity-surface invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CapacitySurfaceError(message)


def stable_seed(master_seed: int, purpose: str) -> int:
    raw = hashlib.sha256(
        f"NURSERY_NPD_CAPACITY_SURFACE_V1/{master_seed}/{purpose}".encode("utf-8")
    ).digest()
    return int.from_bytes(raw[:8], "big") & ((1 << 63) - 1)


def rng_for(master_seed: int, purpose: str) -> np.random.Generator:
    return np.random.Generator(np.random.PCG64(stable_seed(master_seed, purpose)))


def wrap(value: Any) -> Any:
    array = np.asarray(value, dtype=np.float64)
    return (array + np.pi) % (2.0 * np.pi) - np.pi


def canonical_edge(left: int, right: int) -> tuple[int, int]:
    require(left != right, "self edge")
    return (left, right) if left < right else (right, left)


def cycle_edges(nodes: Sequence[int], distance: int) -> set[tuple[int, int]]:
    values = tuple(nodes)
    result = {
        canonical_edge(values[index], values[(index + distance) % len(values)])
        for index in range(len(values))
    }
    return result


def matching_edges(pairs: Iterable[tuple[int, int]]) -> set[tuple[int, int]]:
    return {canonical_edge(left, right) for left, right in pairs}


def flat_edge_classes() -> dict[str, set[tuple[int, int]]]:
    nodes = tuple(range(N_NODES))
    high = cycle_edges(nodes, 1) | matching_edges((i, i + 16) for i in range(16))
    mid = cycle_edges(nodes, 3) | matching_edges(
        [(i, i + 8) for i in range(8)] + [(i, i + 8) for i in range(16, 24)]
    )
    low = cycle_edges(nodes, 5)
    return {"high": high, "mid": mid, "low": low}


def cross_half_edges() -> set[tuple[int, int]]:
    return {
        canonical_edge(left, 16 + ((left + offset) % 16))
        for left in range(16)
        for offset in (0, 1)
    }


def shallow_edge_classes() -> dict[str, set[tuple[int, int]]]:
    high: set[tuple[int, int]] = set()
    mid: set[tuple[int, int]] = set()
    for base in (0, 16):
        half = tuple(range(base, base + 16))
        high |= cycle_edges(half, 1)
        high |= matching_edges((base + i, base + i + 8) for i in range(8))
        mid |= cycle_edges(half, 3)
        mid |= matching_edges(
            [(base + i, base + i + 4) for i in range(4)]
            + [(base + 8 + i, base + 12 + i) for i in range(4)]
        )
    return {"high": high, "mid": mid, "low": cross_half_edges()}


def deep_edge_classes() -> dict[str, set[tuple[int, int]]]:
    high: set[tuple[int, int]] = set()
    for base in range(0, N_NODES, 4):
        high |= {
            (left, right)
            for left in range(base, base + 4)
            for right in range(left + 1, base + 4)
        }
    mid: set[tuple[int, int]] = set()
    for half in (0, 16):
        for residue in range(4):
            quartet_cycle = tuple(half + residue + 4 * q for q in range(4))
            mid |= cycle_edges(quartet_cycle, 1)
        mid |= matching_edges((half + i, half + i + 8) for i in range(8))
    return {"high": high, "mid": mid, "low": cross_half_edges()}


def node_degrees(edges: set[tuple[int, int]]) -> tuple[int, ...]:
    degree = [0] * N_NODES
    for left, right in edges:
        degree[left] += 1
        degree[right] += 1
    return tuple(degree)


def validate_edge_classes(classes: Mapping[str, set[tuple[int, int]]]) -> None:
    require(set(classes) == set(WEIGHT_RATIOS), "edge class names drift")
    occupied: set[tuple[int, int]] = set()
    for name in ("high", "mid", "low"):
        edges = classes[name]
        require(len(edges) == EXPECTED_CLASS_EDGES[name], f"{name} edge count drift")
        require(node_degrees(edges) == (EXPECTED_CLASS_DEGREES[name],) * N_NODES, f"{name} degree drift")
        require(not (occupied & edges), f"{name} overlaps another weight class")
        occupied |= edges
    require(len(occupied) == 128, "total edge count drift")
    require(node_degrees(occupied) == (8,) * N_NODES, "total degree drift")


def swapped_edge_class(
    edges: set[tuple[int, int]],
    occupied_other: set[tuple[int, int]],
    rng: np.random.Generator,
    attempts: int,
) -> set[tuple[int, int]]:
    result = set(edges)
    for _ in range(attempts):
        rows = sorted(result)
        first, second = rng.choice(len(rows), size=2, replace=False)
        a, b = rows[int(first)]
        c, d = rows[int(second)]
        if len({a, b, c, d}) != 4:
            continue
        if bool(rng.integers(0, 2)):
            proposed = {canonical_edge(a, c), canonical_edge(b, d)}
        else:
            proposed = {canonical_edge(a, d), canonical_edge(b, c)}
        old = {rows[int(first)], rows[int(second)]}
        if len(proposed) != 2 or proposed & (result - old) or proposed & occupied_other:
            continue
        result.difference_update(old)
        result.update(proposed)
    require(node_degrees(result) == node_degrees(edges), "edge swap changed class degree")
    return result


def connected_component_count(edges: set[tuple[int, int]]) -> int:
    adjacency = [set() for _ in range(N_NODES)]
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(range(N_NODES))
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            node = stack.pop()
            discovered = adjacency[node] & unseen
            unseen.difference_update(discovered)
            stack.extend(discovered)
    return count


def class_component_trace(classes: Mapping[str, set[tuple[int, int]]]) -> tuple[int, int, int]:
    high = set(classes["high"])
    high_mid = high | set(classes["mid"])
    full = high_mid | set(classes["low"])
    return (
        connected_component_count(high),
        connected_component_count(high_mid),
        connected_component_count(full),
    )


def collapsed_depth(trace: Sequence[int]) -> int:
    collapsed: list[int] = []
    for value in trace:
        if not collapsed or collapsed[-1] != value:
            collapsed.append(int(value))
    require(collapsed[-1] == 1, "scaffold is disconnected at the full threshold")
    return len(collapsed)


def scrambled_edge_classes(master_seed: int) -> dict[str, set[tuple[int, int]]]:
    original = deep_edge_classes()
    for restart in range(16):
        rng = rng_for(master_seed, f"scramble/restart={restart}")
        result: dict[str, set[tuple[int, int]]] = {}
        occupied: set[tuple[int, int]] = set()
        for name in ("high", "mid", "low"):
            swapped = swapped_edge_class(original[name], occupied, rng, attempts=6000)
            result[name] = swapped
            occupied |= swapped
        validate_edge_classes(result)
        if class_component_trace(result) == (1, 1, 1):
            return result
    raise CapacitySurfaceError("degree-preserving scramble did not destroy the hierarchy")


def physical_permutation(master_seed: int) -> np.ndarray:
    return rng_for(master_seed, "topology/physical-permutation").permutation(N_NODES)


def relabel_classes(
    classes: Mapping[str, set[tuple[int, int]]], permutation: np.ndarray
) -> dict[str, set[tuple[int, int]]]:
    require(tuple(sorted(int(x) for x in permutation)) == tuple(range(N_NODES)), "invalid relabeling")
    return {
        name: {
            canonical_edge(int(permutation[left]), int(permutation[right]))
            for left, right in edges
        }
        for name, edges in classes.items()
    }


@dataclass(frozen=True)
class Scaffold:
    arm: str
    coupling: np.ndarray
    edge_mask: np.ndarray
    class_masks: Mapping[str, np.ndarray]
    component_trace: tuple[int, int, int]
    tier_depth: int


def build_scaffold(master_seed: int, arm: str, gain: float) -> Scaffold:
    require(arm in ARMS, "unknown topology arm")
    require(gain > 0.0, "scaffold gain must be positive")
    if arm == "flat":
        classes = flat_edge_classes()
    elif arm == "shallow":
        classes = shallow_edge_classes()
    elif arm == "deep":
        classes = deep_edge_classes()
    else:
        classes = scrambled_edge_classes(master_seed)
    validate_edge_classes(classes)
    classes = relabel_classes(classes, physical_permutation(master_seed))
    validate_edge_classes(classes)
    coupling = np.zeros((N_NODES, N_NODES), dtype=np.float64)
    class_masks: dict[str, np.ndarray] = {}
    for name in ("high", "mid", "low"):
        mask = np.zeros_like(coupling, dtype=bool)
        for left, right in classes[name]:
            mask[left, right] = mask[right, left] = True
            coupling[left, right] = coupling[right, left] = gain * WEIGHT_RATIOS[name]
        class_masks[name] = mask
    edge_mask = class_masks["high"] | class_masks["mid"] | class_masks["low"]
    trace = class_component_trace(classes)
    require(trace == EXPECTED_COMPONENT_TRACES[arm], f"{arm} component trace drift")
    expected_depth = {"flat": 1, "shallow": 2, "deep": 3, "scrambled": 1}[arm]
    require(collapsed_depth(trace) == expected_depth, f"{arm} scaffold depth drift")
    require(exact_reciprocity(coupling), "scaffold lost reciprocity")
    return Scaffold(arm, coupling, edge_mask, class_masks, trace, expected_depth)


def exact_reciprocity(coupling: np.ndarray) -> bool:
    value = np.asarray(coupling, dtype=np.float64)
    return bool(
        value.shape == (N_NODES, N_NODES)
        and np.isfinite(value).all()
        and np.array_equal(value, value.T)
        and np.array_equal(np.diag(value), np.zeros(N_NODES, dtype=np.float64))
    )


def phase_codebook(master_seed: int, purpose: str) -> np.ndarray:
    rng = rng_for(master_seed, f"codes/{purpose}")
    codes: list[np.ndarray] = []
    attempts = 0
    while len(codes) < N_PATTERNS and attempts < 100_000:
        attempts += 1
        candidate = rng.uniform(-np.pi, np.pi, N_INPUT)
        candidate = wrap(candidate - candidate[0])
        if all(
            abs(np.exp(1j * (candidate - prior)).mean()) <= 0.45
            for prior in codes
        ):
            codes.append(candidate)
    require(len(codes) == N_PATTERNS, f"{purpose} codebook rejection sampler exhausted")
    result = np.asarray(codes, dtype=np.float64)
    require(result.shape == (N_PATTERNS, N_INPUT), "codebook shape drift")
    return result


def drift(theta: np.ndarray, coupling: np.ndarray) -> np.ndarray:
    return (coupling * np.sin(theta[None, :] - theta[:, None])).sum(axis=1)


def evolve(
    initial: np.ndarray,
    coupling: np.ndarray,
    noise: np.ndarray,
    *,
    source_code: np.ndarray | None = None,
    clamp_strength: float = 0.0,
    target_code: np.ndarray | None = None,
    signed_nudge: float = 0.0,
    dt: float = 0.01,
    beta: float = 20.0,
    sample_count: int = 0,
    sample_stride: int = 1,
) -> tuple[np.ndarray, np.ndarray]:
    state = np.asarray(initial, dtype=np.float64).copy()
    matrix = np.asarray(coupling, dtype=np.float64)
    increments = np.asarray(noise, dtype=np.float64)
    require(exact_reciprocity(matrix), "evolution coupling is not reciprocal")
    require(increments.ndim == 2 and increments.shape[1] == N_NODES, "noise shape drift")
    if source_code is not None:
        require(source_code.shape == (N_INPUT,), "source code shape drift")
    if target_code is not None:
        require(target_code.shape == (N_OUTPUT,), "target code shape drift")
    first_sample = len(increments) - sample_count * sample_stride
    require(first_sample >= 0, "sample schedule exceeds evolution")
    scale = math.sqrt(2.0 * dt / beta)
    samples: list[np.ndarray] = []
    for step, xi in enumerate(increments, 1):
        flow = drift(state, matrix)
        if source_code is not None and clamp_strength:
            flow[:N_INPUT] += clamp_strength * np.sin(source_code - state[:N_INPUT])
        if target_code is not None and signed_nudge:
            flow[N_INPUT:] -= (signed_nudge / N_OUTPUT) * np.sin(
                state[N_INPUT:] - target_code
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
    scaffold: Scaffold,
    residual: np.ndarray,
    *,
    source_code: np.ndarray,
    target_code: np.ndarray,
    master_seed: int,
    ordinal: int,
    passes: int = 8,
) -> np.ndarray:
    proposal = np.asarray(residual, dtype=np.float64).copy()
    require(exact_reciprocity(proposal), "entry residual is not reciprocal")
    require(not np.any(proposal[~scaffold.edge_mask]), "entry residual contains nonedge writes")
    dt = 0.01
    total_steps = 856
    sample_count = 64
    sample_stride = 4
    nudge = 0.1
    for pass_index in range(passes):
        prefix = f"write={ordinal}/pass={pass_index}"
        initial = rng_for(master_seed, prefix + "/initial").standard_normal(N_NODES)
        free_noise = rng_for(master_seed, prefix + "/free").standard_normal((total_steps, N_NODES))
        signed_noise = rng_for(master_seed, prefix + "/signed").standard_normal((total_steps, N_NODES))
        total = scaffold.coupling + proposal
        free_terminal, _ = evolve(
            initial,
            total,
            free_noise,
            source_code=source_code,
            clamp_strength=6.0,
            dt=dt,
        )
        _, minus = evolve(
            free_terminal,
            total,
            signed_noise,
            source_code=source_code,
            clamp_strength=6.0,
            target_code=target_code,
            signed_nudge=nudge,
            dt=dt,
            sample_count=sample_count,
            sample_stride=sample_stride,
        )
        _, plus = evolve(
            free_terminal,
            total,
            signed_noise,
            source_code=source_code,
            clamp_strength=6.0,
            target_code=target_code,
            signed_nudge=-nudge,
            dt=dt,
            sample_count=sample_count,
            sample_stride=sample_stride,
        )
        contrast = (mean_observable(minus) - mean_observable(plus)) / (2.0 * nudge)
        delta = -0.05 * contrast - 0.0005 * proposal
        opposing = delta * total < 0.0
        delta[opposing] /= 1.0 + 8.0 * np.abs(total[opposing])
        delta *= scaffold.edge_mask
        updated_total = np.clip(total + delta, -6.0, 6.0)
        proposal = (updated_total - scaffold.coupling) * scaffold.edge_mask
        proposal = (proposal + proposal.T) / 2.0
        np.fill_diagonal(proposal, 0.0)
    require(exact_reciprocity(proposal), "trained residual lost reciprocity")
    require(not np.any(proposal[~scaffold.edge_mask]), "training densified the sparse carrier")
    return proposal


def decode_output(theta: np.ndarray, targets: np.ndarray) -> tuple[int, float]:
    scores = np.abs(np.exp(1j * (theta[N_INPUT:][None, :] - targets)).mean(axis=1))
    order = np.argsort(scores)
    return int(order[-1]), float(scores[order[-1]] - scores[order[-2]])


def phase_lock_score(samples: np.ndarray) -> float:
    relative = wrap(samples[:, 1:] - samples[:, :1])
    return float(np.abs(np.exp(1j * relative).mean(axis=0)).mean())


@dataclass(frozen=True)
class QueryResult:
    decoded: int
    margin: float
    phase_lock: float
    perturbed: bool


def query(
    coupling: np.ndarray,
    *,
    source_code: np.ndarray,
    targets: np.ndarray,
    master_seed: int,
    association: int,
    replicate: int,
    perturbed: bool,
) -> QueryResult:
    family = "perturbed" if perturbed else "ordinary"
    prefix = f"query/association={association}/{family}/replicate={replicate}"
    initial = rng_for(master_seed, prefix + "/initial").standard_normal(N_NODES)
    cue_noise = rng_for(master_seed, prefix + "/cue").standard_normal((800, N_NODES))
    release_noise = rng_for(master_seed, prefix + "/release").standard_normal((400, N_NODES))
    state, _ = evolve(
        initial,
        coupling,
        cue_noise,
        source_code=source_code,
        clamp_strength=6.0,
    )
    if perturbed:
        displacement = rng_for(master_seed, prefix + "/perturbation").standard_normal(N_NODES)
        state = wrap(state + 0.35 * displacement)
    state, samples = evolve(
        state,
        coupling,
        release_noise,
        sample_count=64,
        sample_stride=4,
    )
    decoded, margin = decode_output(state, targets)
    return QueryResult(decoded, margin, phase_lock_score(samples), perturbed)


def evaluate_prefix(
    scaffold: Scaffold,
    residual: np.ndarray,
    *,
    source_codes: np.ndarray,
    target_codes: np.ndarray,
    stored_count: int,
    master_seed: int,
) -> dict[str, Any]:
    before_scaffold = scaffold.coupling.tobytes(order="C")
    before_residual = residual.tobytes(order="C")
    total = scaffold.coupling + residual
    by_association: dict[str, Any] = {}
    all_results: list[QueryResult] = []
    for association in range(stored_count):
        results = [
            query(
                total,
                source_code=source_codes[association],
                targets=target_codes,
                master_seed=master_seed,
                association=association,
                replicate=replicate,
                perturbed=perturbed,
            )
            for perturbed in (False, True)
            for replicate in range(2)
        ]
        all_results.extend(results)
        correct = sum(row.decoded == association for row in results)
        perturbed_rows = [row for row in results if row.perturbed]
        by_association[str(association)] = {
            "decoded": [row.decoded for row in results],
            "fidelity": correct / len(results),
            "mean_margin": float(np.mean([row.margin for row in results])),
            "mean_phase_lock": float(np.mean([row.phase_lock for row in results])),
            "perturbed_fidelity": sum(row.decoded == association for row in perturbed_rows)
            / len(perturbed_rows),
        }
    require(before_scaffold == scaffold.coupling.tobytes(order="C"), "query mutated scaffold")
    require(before_residual == residual.tobytes(order="C"), "query mutated residual")
    correct = sum(
        row.decoded == association
        for association in range(stored_count)
        for row in all_results[4 * association : 4 * (association + 1)]
    )
    perturbed_pairs = [
        (association, row)
        for association in range(stored_count)
        for row in all_results[4 * association : 4 * (association + 1)]
        if row.perturbed
    ]
    # A fixed-point-free cyclic relabeling of the same physical query outcomes.
    # This is an outcome-label null, not a second trained topology arm.
    shuffled_correct = sum(
        row.decoded == ((association + 1) % N_PATTERNS)
        for association in range(stored_count)
        for row in all_results[4 * association : 4 * (association + 1)]
    )
    return {
        "by_association": by_association,
        "mean_margin": float(np.mean([row.margin for row in all_results])),
        "mean_phase_lock": float(np.mean([row.phase_lock for row in all_results])),
        "pooled_fidelity": correct / len(all_results),
        "perturbed_fidelity": sum(row.decoded == association for association, row in perturbed_pairs)
        / len(perturbed_pairs),
        "shuffled_target_fidelity": shuffled_correct / len(all_results),
        "worst_association_fidelity": min(row["fidelity"] for row in by_association.values()),
    }


def evaluate_unwritten(
    scaffold: Scaffold,
    source_codes: np.ndarray,
    target_codes: np.ndarray,
    master_seed: int,
) -> float:
    total = scaffold.coupling
    results = [
        query(
            total,
            source_code=source_codes[association],
            targets=target_codes,
            master_seed=master_seed,
            association=association,
            replicate=0,
            perturbed=False,
        )
        for association in range(N_PATTERNS)
    ]
    return sum(row.decoded == association for association, row in enumerate(results)) / len(results)


def run_surface(master_seed: int, arm: str, gain: float) -> dict[str, Any]:
    scaffold = build_scaffold(master_seed, arm, gain)
    source_codes = phase_codebook(master_seed, "source")
    target_codes = phase_codebook(master_seed, "target")
    residual = np.zeros((N_NODES, N_NODES), dtype=np.float64)
    unwritten = evaluate_unwritten(scaffold, source_codes, target_codes, master_seed)
    first_fidelity: dict[int, float] = {}
    prefix_open = unwritten <= 0.20
    capacity = 0
    stages: list[dict[str, Any]] = []
    for ordinal in range(N_PATTERNS):
        residual = train_association(
            scaffold,
            residual,
            source_code=source_codes[ordinal],
            target_code=target_codes[ordinal],
            master_seed=master_seed,
            ordinal=ordinal,
        )
        evaluation = evaluate_prefix(
            scaffold,
            residual,
            source_codes=source_codes,
            target_codes=target_codes,
            stored_count=ordinal + 1,
            master_seed=master_seed,
        )
        for association in range(ordinal + 1):
            first_fidelity.setdefault(
                association, evaluation["by_association"][str(association)]["fidelity"]
            )
        max_drop = max(
            first_fidelity[association]
            - evaluation["by_association"][str(association)]["fidelity"]
            for association in range(ordinal + 1)
        )
        predicates = {
            "interference": max_drop <= 0.25,
            "margin": evaluation["mean_margin"] >= 0.05,
            "phase_lock": evaluation["mean_phase_lock"] >= 0.85,
            "pooled": evaluation["pooled_fidelity"] >= 0.80,
            "perturbed": evaluation["perturbed_fidelity"] >= 0.75,
            "shuffled_null": evaluation["shuffled_target_fidelity"] <= 0.20,
            "unwritten_null": unwritten <= 0.20,
            "worst_association": evaluation["worst_association_fidelity"] >= 0.50,
        }
        passed = all(predicates.values())
        if prefix_open and passed:
            capacity = ordinal + 1
        else:
            prefix_open = False
        stages.append(
            {
                "by_association": evaluation["by_association"],
                "maximum_prior_drop": max_drop,
                "mean_margin": evaluation["mean_margin"],
                "mean_phase_lock": evaluation["mean_phase_lock"],
                "passed": passed,
                "perturbed_fidelity": evaluation["perturbed_fidelity"],
                "pooled_fidelity": evaluation["pooled_fidelity"],
                "predicates": predicates,
                "prefix": ordinal + 1,
                "shuffled_target_fidelity": evaluation["shuffled_target_fidelity"],
                "worst_association_fidelity": evaluation["worst_association_fidelity"],
            }
        )
    upper = np.triu_indices(N_NODES, 1)
    return {
        "arm": arm,
        "capacity": capacity,
        "component_trace": list(scaffold.component_trace),
        "final_residual_rms": float(np.sqrt(np.mean(residual[upper] ** 2))),
        "gain": gain,
        "scaffold_tier_depth": scaffold.tier_depth,
        "seed": master_seed,
        "stages": stages,
        "target_relabel_control": "score identical physical outcomes against expected target (association + 1) mod 10",
        "unwritten_fidelity": unwritten,
    }


def fairness_record(master_seed: int, gain: float) -> dict[str, Any]:
    scaffolds = [build_scaffold(master_seed, arm, gain) for arm in ARMS]
    upper = np.triu_indices(N_NODES, 1)
    spectra = [np.sort(scaffold.coupling[upper]) for scaffold in scaffolds]
    degree = [scaffold.edge_mask.sum(axis=1).tolist() for scaffold in scaffolds]
    strength = [scaffold.coupling.sum(axis=1).tolist() for scaffold in scaffolds]
    return {
        "all_edge_multisets_equal": all(np.array_equal(spectra[0], row) for row in spectra[1:]),
        "all_node_degrees_equal": all(row == degree[0] for row in degree[1:]),
        "all_node_strengths_equal": all(np.allclose(row, strength[0], atol=1e-15, rtol=0.0) for row in strength[1:]),
        "depths": {scaffold.arm: scaffold.tier_depth for scaffold in scaffolds},
        "edge_count": int(scaffolds[0].edge_mask.sum() // 2),
        "node_degree": degree[0],
        "node_strength": strength[0],
        "passed": all(
            (
                all(np.array_equal(spectra[0], row) for row in spectra[1:]),
                all(row == degree[0] for row in degree[1:]),
                all(np.allclose(row, strength[0], atol=1e-15, rtol=0.0) for row in strength[1:]),
                {scaffold.arm: scaffold.tier_depth for scaffold in scaffolds}
                == {"flat": 1, "shallow": 2, "deep": 3, "scrambled": 1},
            )
        ),
    }
