"""Primitives for the frozen PLM contrast-convergence diagnostic.

The module keeps every stochastic trajectory in memory and exposes only compact
aggregate metrics and digests.  All edge vectors use each reciprocal edge once,
with ``i < j`` in lexicographic order.
"""

from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass
from typing import Any, Iterable, Mapping, Sequence

import numpy as np

from experiments.lm_core.nursery_npd_capacity_surface_v1 import model as base
from experiments.lm_core.nursery_plm_write_readout_bridge_v1 import model as bridge


N = base.N_NODES
N_INPUT = base.N_INPUT
N_OUTPUT = base.N_OUTPUT
ASSOCIATIONS = 4
CHAINS = 32
CONFIGURATIONS = {
    "LL": (3424, 3424),
    "FL": (856, 3424),
    "LS": (3424, 856),
}
FREE_BURNS = (856, 3424)
SIGNED_BURNS = (856, 3424)
COLLECTION_STEPS = 1024
SAMPLE_STRIDE = 4
SAMPLE_COUNT = 256
CLAMP_STRENGTH = 6.0
NUDGE = 0.1
DT = 0.01
BETA = 20.0
RHO = 0.05
ROLES = ("ALL", "NONSS", "SO", "OO", "SS")
ARMS = (
    "unwritten",
    "ep_nonss_plus",
    "ep_nonss_minus",
    "ep_all_plus",
    "sparse_stationary_oracle",
    "dense_stationary_oracle",
)

TERMINAL_TOKENS = {
    "INVALID_ASSAY",
    "OUTPUT_OUTPUT_SAMPLING_VARIANCE",
    "SOURCE_OUTPUT_SAMPLING_VARIANCE",
    "MULTIROLE_SAMPLING_VARIANCE",
    "MULTIPHASE_SETTLING_LIMITED",
    "FREE_SETTLING_LIMITED",
    "SIGNED_BRANCH_VARIANCE_OR_DECOHERENCE",
    "WRITE_DIRECTION_OR_OBSERVABLE_MISMATCH",
    "CONVERGED_CONTRACTIVE_EP_UPDATE",
    "EP_UPDATE_ALIGNMENT_BOTTLENECK",
    "SPARSE_SUPPORT_AFFINE_RANGE_FLOOR",
    "SPARSE_SUPPORT_NORM_FLOOR",
    "SPARSE_SUPPORT_BASIN_GEOMETRY_BOTTLENECK",
    "ONE_STEP_NORM_BUDGET_BELOW_STATIONARITY_FLOOR",
    "ONE_STEP_VEHICLE_BASIN_BOTTLENECK",
}
SECONDARY_TOKENS = {None, "CLAMPED_SOURCE_EDGE_CONTAMINATION"}


class ContrastConvergenceError(RuntimeError):
    """A frozen diagnostic invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ContrastConvergenceError(message)


def stable_seed(master_seed: int, purpose: str) -> int:
    raw = hashlib.sha256(
        f"NURSERY_PLM_CONTRAST_CONVERGENCE_V1/{master_seed}/{purpose}".encode()
    ).digest()
    return int.from_bytes(raw[:8], "big") & ((1 << 63) - 1)


def rng_for(master_seed: int, purpose: str) -> np.random.Generator:
    return np.random.Generator(np.random.PCG64(stable_seed(master_seed, purpose)))


def wrap(value: Any) -> np.ndarray:
    array = np.asarray(value, dtype=np.float64)
    return (array + np.pi) % (2.0 * np.pi) - np.pi


def trajectory_purpose(master_seed: int, association: int, chain: int, kind: str) -> str:
    require(kind in {"initial", "free", "signed"}, "unknown trajectory stream kind")
    require(0 <= association < ASSOCIATIONS, "association outside frozen bank")
    require(chain >= 0, "negative chain ID")
    # ``branch_noise`` names the sole stream shared by the attractive and
    # repulsive forks without smuggling branch sign into the RNG purpose.
    stream_label = {
        "initial": "initial",
        "free": "free_noise",
        "signed": "branch_noise",
    }[kind]
    purpose = f"seed={master_seed}/association={association}/chain={chain}/stream={stream_label}"
    lowered = purpose.lower()
    for forbidden in ("sign", "horizon", "role", "arm"):
        require(forbidden not in lowered, "trajectory purpose contains forbidden factor")
    return purpose


def digest_float64(vector: np.ndarray) -> str:
    value = np.ascontiguousarray(np.asarray(vector, dtype="<f8"))
    require(bool(np.isfinite(value).all()), "cannot digest nonfinite vector")
    return hashlib.sha256(value.tobytes(order="C")).hexdigest()


def balanced_codes(master_seed: int) -> tuple[np.ndarray, np.ndarray]:
    source, target = bridge.balanced_codes(master_seed)
    require(source.shape == (ASSOCIATIONS, N_INPUT), "source code shape drift")
    require(target.shape == (ASSOCIATIONS, N_OUTPUT), "target code shape drift")
    return source.copy(), target.copy()


def joint_state(source: np.ndarray, target: np.ndarray) -> np.ndarray:
    value = np.concatenate((source, target)).astype(np.float64, copy=False)
    require(value.shape == (N,), "joint-state shape drift")
    return value


@dataclass(frozen=True)
class Carrier:
    coupling: np.ndarray
    edge_mask: np.ndarray


def build_carrier(master_seed: int) -> Carrier:
    scaffold = base.build_scaffold(master_seed, "deep", 0.01)
    coupling = scaffold.coupling.copy()
    edge_mask = scaffold.edge_mask.copy()
    require(base.exact_reciprocity(coupling), "carrier is not reciprocal")
    require(int(np.count_nonzero(np.triu(edge_mask, 1))) == 128, "edge census drift")
    return Carrier(coupling, edge_mask)


@dataclass(frozen=True)
class EdgeCustody:
    upper_i: np.ndarray
    upper_j: np.ndarray
    role_columns: Mapping[str, np.ndarray]
    role_masks: Mapping[str, np.ndarray]

    def counts(self) -> dict[str, int]:
        return {name: int(len(self.role_columns[name])) for name in ROLES}


def edge_custody(edge_mask: np.ndarray) -> EdgeCustody:
    mask = np.asarray(edge_mask, dtype=bool)
    require(mask.shape == (N, N), "edge-mask shape drift")
    require(np.array_equal(mask, mask.T), "edge mask lost reciprocity")
    require(not bool(np.any(np.diag(mask))), "edge mask contains diagonal")
    upper_i, upper_j = np.where(np.triu(mask, 1))
    require(len(upper_i) > 0, "edge custody is empty")
    ss = (upper_i < N_INPUT) & (upper_j < N_INPUT)
    oo = (upper_i >= N_INPUT) & (upper_j >= N_INPUT)
    so = ~(ss | oo)
    nonss = so | oo
    all_columns = np.ones(len(upper_i), dtype=bool)
    require(not bool(np.any(ss & so)) and not bool(np.any(ss & oo)), "role overlap")
    require(not bool(np.any(so & oo)), "role overlap")
    require(bool(np.all(ss | so | oo)), "role union incomplete")
    roles = {"ALL": all_columns, "NONSS": nonss, "SO": so, "OO": oo, "SS": ss}
    columns = {name: np.flatnonzero(value) for name, value in roles.items()}
    role_masks: dict[str, np.ndarray] = {}
    for name, column_mask in roles.items():
        role_mask = np.zeros((N, N), dtype=bool)
        left = upper_i[column_mask]
        right = upper_j[column_mask]
        role_mask[left, right] = True
        role_mask[right, left] = True
        role_masks[name] = role_mask
    require(len(columns["ALL"]) == len(columns["SS"]) + len(columns["SO"]) + len(columns["OO"]), "role count mismatch")
    require(len(columns["NONSS"]) == len(columns["SO"]) + len(columns["OO"]), "NONSS count mismatch")
    require(all(len(columns[name]) > 0 for name in ROLES), "empty edge role")
    return EdgeCustody(upper_i, upper_j, columns, role_masks)


def _drift_batch(states: np.ndarray, coupling: np.ndarray) -> np.ndarray:
    """Kuramoto drift for a batch, using the exact base-model convention."""

    theta = np.asarray(states, dtype=np.float64)
    matrix = np.asarray(coupling, dtype=np.float64)
    sine = np.sin(theta)
    cosine = np.cos(theta)
    return cosine * (sine @ matrix.T) - sine * (cosine @ matrix.T)


def _wrap_in_place(states: np.ndarray) -> None:
    states += np.pi
    np.remainder(states, 2.0 * np.pi, out=states)
    states -= np.pi


def generate_streams(
    master_seed: int,
    *,
    associations: int = ASSOCIATIONS,
    chains: int = CHAINS,
    max_free: int = FREE_BURNS[-1],
    max_signed: int = SIGNED_BURNS[-1] + COLLECTION_STEPS,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, list[str]]:
    """Generate the sole initial/free/signed stream for every frozen chain."""

    require(associations == ASSOCIATIONS, "association census must remain four")
    require(chains > 0 and chains % 2 == 0, "chain count must be positive and even")
    require(max_free > 0 and max_signed > 0, "stream horizon must be positive")
    rows = associations * chains
    initial = np.empty((rows, N), dtype=np.float64)
    free = np.empty((max_free, rows, N), dtype=np.float64)
    signed = np.empty((max_signed, rows, N), dtype=np.float64)
    digests: list[str] = []
    for association in range(associations):
        for chain in range(chains):
            row = association * chains + chain
            values: list[np.ndarray] = []
            for kind, target in (("initial", initial[row]), ("free", free[:, row]), ("signed", signed[:, row])):
                purpose = trajectory_purpose(master_seed, association, chain, kind)
                draw = rng_for(master_seed, purpose).standard_normal(target.shape)
                target[...] = draw
                values.append(draw)
            digest = hashlib.sha256()
            for value in values:
                digest.update(np.ascontiguousarray(value, dtype="<f8").tobytes())
            digests.append(digest.hexdigest())
    return initial, free, signed, digests


def _evolve_free_batch(
    initial: np.ndarray,
    coupling: np.ndarray,
    noise: np.ndarray,
    source_codes: np.ndarray,
    burns: Sequence[int],
    *,
    dt: float = DT,
    beta: float = BETA,
) -> dict[int, np.ndarray]:
    state = np.asarray(initial, dtype=np.float64).copy()
    increments = np.asarray(noise, dtype=np.float64)
    codes = np.asarray(source_codes, dtype=np.float64)
    frozen_burns = tuple(sorted(set(int(value) for value in burns)))
    require(frozen_burns and frozen_burns[-1] <= len(increments), "free burn exceeds stream")
    require(codes.shape == (len(state), N_INPUT), "batched source-code shape drift")
    scale = math.sqrt(2.0 * dt / beta)
    snapshots: dict[int, np.ndarray] = {}
    for step in range(1, frozen_burns[-1] + 1):
        flow = _drift_batch(state, coupling)
        flow[:, :N_INPUT] += CLAMP_STRENGTH * np.sin(codes - state[:, :N_INPUT])
        state += dt * flow + scale * increments[step - 1]
        _wrap_in_place(state)
        if step in frozen_burns:
            snapshots[step] = state.copy()
    require(set(snapshots) == set(frozen_burns), "free snapshots incomplete")
    return snapshots


def _evolve_signed_pair(
    initial: np.ndarray,
    coupling: np.ndarray,
    noise: np.ndarray,
    source_codes: np.ndarray,
    target_codes: np.ndarray,
    upper_i: np.ndarray,
    upper_j: np.ndarray,
    burns: Sequence[int],
    *,
    collection_steps: int = COLLECTION_STEPS,
    stride: int = SAMPLE_STRIDE,
    dt: float = DT,
    beta: float = BETA,
) -> dict[int, np.ndarray]:
    """Fork +/- branches with byte-identical noise and collect contrasts."""

    start = np.asarray(initial, dtype=np.float64)
    batch = len(start)
    state = np.concatenate((start.copy(), start.copy()), axis=0)
    increments = np.asarray(noise, dtype=np.float64)
    sources = np.asarray(source_codes, dtype=np.float64)
    targets = np.asarray(target_codes, dtype=np.float64)
    require(sources.shape == (batch, N_INPUT), "signed source-code shape drift")
    require(targets.shape == (batch, N_OUTPUT), "signed target-code shape drift")
    frozen_burns = tuple(sorted(set(int(value) for value in burns)))
    last_step = frozen_burns[-1] + collection_steps
    require(last_step <= len(increments), "signed horizon exceeds maximum stream")
    require(collection_steps > 0 and collection_steps % stride == 0, "invalid collection schedule")
    expected_count = collection_steps // stride
    accumulators = {
        burn: np.zeros((2 * batch, len(upper_i)), dtype=np.float64)
        for burn in frozen_burns
    }
    counts = {burn: 0 for burn in frozen_burns}
    scale = math.sqrt(2.0 * dt / beta)
    for step in range(1, last_step + 1):
        flow = _drift_batch(state, coupling)
        flow[:batch, :N_INPUT] += CLAMP_STRENGTH * np.sin(
            sources - state[:batch, :N_INPUT]
        )
        flow[batch:, :N_INPUT] += CLAMP_STRENGTH * np.sin(
            sources - state[batch:, :N_INPUT]
        )
        flow[:batch, N_INPUT:] -= (NUDGE / N_OUTPUT) * np.sin(
            state[:batch, N_INPUT:] - targets
        )
        flow[batch:, N_INPUT:] += (NUDGE / N_OUTPUT) * np.sin(
            state[batch:, N_INPUT:] - targets
        )
        state += dt * flow
        state[:batch] += scale * increments[step - 1]
        state[batch:] += scale * increments[step - 1]
        _wrap_in_place(state)
        for burn in frozen_burns:
            if burn < step <= burn + collection_steps and (step - burn) % stride == 0:
                accumulators[burn] += np.cos(
                    state[:, upper_i] - state[:, upper_j]
                )
                counts[burn] += 1
    result: dict[int, np.ndarray] = {}
    for burn in frozen_burns:
        require(counts[burn] == expected_count, "signed sample-count drift")
        means = accumulators[burn] / counts[burn]
        result[burn] = (means[:batch] - means[batch:]) / (2.0 * NUDGE)
    return result


def contrast_ensemble(
    master_seed: int,
    carrier: Carrier,
    *,
    chains: int = CHAINS,
    free_burns: Sequence[int] = FREE_BURNS,
    signed_burns: Sequence[int] = SIGNED_BURNS,
    collection_steps: int = COLLECTION_STEPS,
    stride: int = SAMPLE_STRIDE,
) -> tuple[dict[str, np.ndarray], list[str]]:
    """Return chain-level edge contrasts for LL/FL/LS, without pooling cells."""

    short_free, long_free = tuple(free_burns)
    short_signed, long_signed = tuple(signed_burns)
    custody = edge_custody(carrier.edge_mask)
    initial, free_noise, signed_noise, stream_digests = generate_streams(
        master_seed,
        chains=chains,
        max_free=long_free,
        max_signed=long_signed + collection_steps,
    )
    sources, targets = balanced_codes(master_seed)
    batched_sources = np.repeat(sources, chains, axis=0)
    batched_targets = np.repeat(targets, chains, axis=0)
    free = _evolve_free_batch(
        initial,
        carrier.coupling,
        free_noise,
        batched_sources,
        (short_free, long_free),
    )
    from_long = _evolve_signed_pair(
        free[long_free],
        carrier.coupling,
        signed_noise,
        batched_sources,
        batched_targets,
        custody.upper_i,
        custody.upper_j,
        (short_signed, long_signed),
        collection_steps=collection_steps,
        stride=stride,
    )
    from_short = _evolve_signed_pair(
        free[short_free],
        carrier.coupling,
        signed_noise,
        batched_sources,
        batched_targets,
        custody.upper_i,
        custody.upper_j,
        (long_signed,),
        collection_steps=collection_steps,
        stride=stride,
    )
    return {
        "LL": from_long[long_signed],
        "FL": from_short[long_signed],
        "LS": from_long[short_signed],
    }, stream_digests


def _cosine(left: np.ndarray, right: np.ndarray) -> float:
    denominator = float(np.linalg.norm(left) * np.linalg.norm(right))
    require(denominator > 1e-24, "cosine denominator vanished")
    return float(np.dot(left, right) / denominator)


def ensemble_metrics(chains: np.ndarray) -> dict[str, Any]:
    values = np.asarray(chains, dtype=np.float64)
    require(values.ndim == 2 and len(values) >= 2 and len(values) % 2 == 0, "invalid ensemble")
    require(values.shape[1] > 0 and bool(np.isfinite(values).all()), "invalid role values")
    mean_all = values.mean(axis=0)
    mean_a = values[0::2].mean(axis=0)
    mean_b = values[1::2].mean(axis=0)
    norm = float(np.linalg.norm(mean_all))
    norm_a = float(np.linalg.norm(mean_a))
    norm_b = float(np.linalg.norm(mean_b))
    valid = bool(min(norm, norm_a, norm_b) > 1e-12)
    sample_variance = values.var(axis=0, ddof=1)
    noise_norm = float(np.sqrt(np.sum(sample_variance / len(values))))
    snr = norm / max(noise_norm, 1e-15)
    half_cosine = _cosine(mean_a, mean_b) if valid else 0.0
    return {
        "chain_count": int(len(values)),
        "edge_count": int(values.shape[1]),
        "half_a_norm": norm_a,
        "half_b_norm": norm_b,
        "half_cosine": half_cosine,
        "mean_digest_sha256": digest_float64(mean_all),
        "mean_norm": norm,
        "relative_half_distance": float(
            np.linalg.norm(mean_a - mean_b) / max(norm, 1e-15)
        ),
        "snr": snr,
        "valid": valid,
    }


def horizon_metrics(left: np.ndarray, right: np.ndarray) -> dict[str, Any]:
    lhs = np.asarray(left, dtype=np.float64)
    rhs = np.asarray(right, dtype=np.float64)
    require(lhs.shape == rhs.shape and lhs.ndim == 1, "horizon vector shape drift")
    norm_left = float(np.linalg.norm(lhs))
    norm_right = float(np.linalg.norm(rhs))
    valid = bool(
        lhs.size > 0
        and np.isfinite(lhs).all()
        and np.isfinite(rhs).all()
        and min(norm_left, norm_right) > 1e-12
    )
    return {
        "cosine": _cosine(lhs, rhs) if valid else 0.0,
        "left_norm": norm_left,
        "relative_distance": float(
            np.linalg.norm(lhs - rhs) / max(norm_right, 1e-15)
        ),
        "right_norm": norm_right,
        "valid": valid,
    }


def summarize_cell_ensemble(
    contrasts: Mapping[str, np.ndarray],
    custody: EdgeCustody,
    association: int,
    *,
    chains: int = CHAINS,
) -> tuple[dict[str, Any], dict[str, np.ndarray]]:
    row_slice = slice(association * chains, (association + 1) * chains)
    means: dict[str, np.ndarray] = {}
    by_configuration: dict[str, Any] = {}
    for configuration in ("LL", "FL", "LS"):
        by_role: dict[str, Any] = {}
        cell_rows = np.asarray(contrasts[configuration])[row_slice]
        require(cell_rows.shape[0] == chains, "cell chain census drift")
        for role in ROLES:
            role_rows = cell_rows[:, custody.role_columns[role]]
            by_role[role] = ensemble_metrics(role_rows)
            means[f"{configuration}/{role}"] = role_rows.mean(axis=0)
        by_configuration[configuration] = by_role
    horizons: dict[str, Any] = {}
    for role in ROLES:
        horizons[role] = {
            "free_FL_LL": horizon_metrics(
                means[f"FL/{role}"], means[f"LL/{role}"]
            ),
            "signed_LS_LL": horizon_metrics(
                means[f"LS/{role}"], means[f"LL/{role}"]
            ),
        }
    return {"configurations": by_configuration, "horizons": horizons}, means


def role_gates(summary: Mapping[str, Any]) -> dict[str, dict[str, bool]]:
    result: dict[str, dict[str, bool]] = {}
    for role in ROLES:
        ll = summary["configurations"]["LL"][role]
        fl = summary["configurations"]["FL"][role]
        ls = summary["configurations"]["LS"][role]
        free = summary["horizons"][role]["free_FL_LL"]
        signed = summary["horizons"][role]["signed_LS_LL"]
        sampling = bool(ll["valid"] and ll["half_cosine"] >= 0.80 and ll["snr"] >= 2.0)
        free_pass = bool(
            ll["valid"] and fl["valid"] and free["valid"] and free["cosine"] >= 0.80
        )
        signed_pass = bool(
            ll["valid"] and ls["valid"] and signed["valid"] and signed["cosine"] >= 0.80
        )
        result[role] = {
            "all": sampling and free_pass and signed_pass,
            "free": free_pass,
            "sampling": sampling,
            "signed": signed_pass,
        }
    return result


def vector_to_matrix(
    vector: np.ndarray, upper_i: np.ndarray, upper_j: np.ndarray
) -> np.ndarray:
    values = np.asarray(vector, dtype=np.float64)
    require(values.shape == upper_i.shape == upper_j.shape, "edge-vector shape drift")
    matrix = np.zeros((N, N), dtype=np.float64)
    matrix[upper_i, upper_j] = values
    matrix[upper_j, upper_i] = values
    require(base.exact_reciprocity(matrix), "edge-vector expansion lost reciprocity")
    return matrix


def normalized_update(
    mean_vector: np.ndarray,
    custody: EdgeCustody,
    role: str,
    *,
    rho: float = RHO,
) -> tuple[np.ndarray, np.ndarray]:
    require(role in ROLES, "unknown update role")
    columns = custody.role_columns[role]
    projected = np.zeros(len(custody.upper_i), dtype=np.float64)
    projected[columns] = np.asarray(mean_vector, dtype=np.float64)[columns]
    norm = float(np.linalg.norm(projected))
    require(norm > 1e-12 and np.isfinite(norm), "update direction vanished")
    projected *= rho / norm
    require(abs(float(np.linalg.norm(projected)) - rho) <= 1e-12, "update norm drift")
    matrix = vector_to_matrix(projected, custody.upper_i, custody.upper_j)
    require(not bool(np.any(matrix[~custody.role_masks[role]])), "update left role support")
    return matrix, projected


def kuramoto_energy(theta: np.ndarray, coupling: np.ndarray) -> float:
    upper = np.triu_indices(N, 1)
    delta = np.asarray(theta)[upper[1]] - np.asarray(theta)[upper[0]]
    return float(-np.sum(np.asarray(coupling)[upper] * np.cos(delta)))


def drift_rms(theta: np.ndarray, coupling: np.ndarray) -> float:
    return float(np.sqrt(np.mean(base.drift(theta, coupling) ** 2)))


def transverse_basis() -> np.ndarray:
    # Deterministic Helmert coordinates for the subspace perpendicular to 1.
    basis = np.zeros((N, N - 1), dtype=np.float64)
    for column, k in enumerate(range(1, N)):
        scale = math.sqrt(k * (k + 1.0))
        basis[:k, column] = 1.0 / scale
        basis[k, column] = -k / scale
    require(basis.shape == (N, N - 1), "transverse basis shape drift")
    require(float(np.max(np.abs(basis.T @ np.ones(N)))) <= 1e-12, "basis retained gauge")
    require(float(np.max(np.abs(basis.T @ basis - np.eye(N - 1)))) <= 1e-12, "basis not orthonormal")
    return basis


TRANSVERSE_BASIS = transverse_basis()


def tangent_hessian(theta: np.ndarray, coupling: np.ndarray) -> np.ndarray:
    state = np.asarray(theta, dtype=np.float64)
    matrix = np.asarray(coupling, dtype=np.float64)
    delta = state[None, :] - state[:, None]
    weights = matrix * np.cos(delta)
    return np.diag(weights.sum(axis=1)) - weights


def tangent_hessian_min(theta: np.ndarray, coupling: np.ndarray) -> float:
    hessian = tangent_hessian(theta, coupling)
    reduced = TRANSVERSE_BASIS.T @ hessian @ TRANSVERSE_BASIS
    return float(np.linalg.eigvalsh(reduced)[0])


def update_metrics(
    target: np.ndarray,
    base_coupling: np.ndarray,
    update: np.ndarray,
    support_mask: np.ndarray,
) -> dict[str, Any]:
    written = np.asarray(base_coupling) + np.asarray(update)
    require(base.exact_reciprocity(written), "written coupling lost reciprocity")
    require(not bool(np.any(np.asarray(update)[~support_mask])), "update support escaped")
    upper_i, upper_j = np.where(np.triu(support_mask, 1))
    update_vector = np.asarray(update)[upper_i, upper_j]
    descent = np.cos(np.asarray(target)[upper_j] - np.asarray(target)[upper_i])
    norm = float(np.linalg.norm(update_vector))
    descent_norm = float(np.linalg.norm(descent))
    alignment = float(np.dot(update_vector, descent) / max(norm * descent_norm, 1e-15))
    energy_before = kuramoto_energy(target, base_coupling)
    energy_after = kuramoto_energy(target, written)
    drift_before = drift_rms(target, base_coupling)
    drift_after = drift_rms(target, written)
    return {
        "alignment_cosine": alignment,
        "drift_after_rms": drift_after,
        "drift_before_rms": drift_before,
        "drift_delta_rms": drift_after - drift_before,
        "drift_ratio": drift_after / max(drift_before, 1e-15),
        "energy_after": energy_after,
        "energy_before": energy_before,
        "energy_delta": energy_after - energy_before,
        "tangent_hessian_min_eigenvalue": tangent_hessian_min(target, written),
        "unique_edge_norm": norm,
        "update_digest_sha256": digest_float64(update_vector),
    }


def complete_graph_mask() -> np.ndarray:
    return ~np.eye(N, dtype=bool)


def drift_map(
    target: np.ndarray, variable_mask: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Linear map from unique symmetric edge weights to target drift."""

    mask = np.asarray(variable_mask, dtype=bool)
    require(mask.shape == (N, N), "oracle support shape drift")
    require(np.array_equal(mask, mask.T), "oracle support is not reciprocal")
    require(not bool(np.any(np.diag(mask))), "oracle support contains diagonal")
    upper_i, upper_j = np.where(np.triu(mask, 1))
    require(len(upper_i) > 0, "oracle variable support is empty")
    delta = np.asarray(target)[upper_j] - np.asarray(target)[upper_i]
    sine = np.sin(delta)
    matrix = np.zeros((N, len(upper_i)), dtype=np.float64)
    columns = np.arange(len(upper_i))
    matrix[upper_i, columns] = sine
    matrix[upper_j, columns] = -sine
    return matrix, upper_i, upper_j


@dataclass(frozen=True)
class OracleResult:
    evidence: Mapping[str, Any]
    update: np.ndarray | None


def stationarity_oracle(
    target: np.ndarray,
    base_coupling: np.ndarray,
    variable_mask: np.ndarray,
    *,
    rho: float = RHO,
    dense_all_pair: bool = False,
) -> OracleResult:
    """Construct a target-knowing fixed-sphere stationarity instrument."""

    state = np.asarray(target, dtype=np.float64)
    base_matrix = np.asarray(base_coupling, dtype=np.float64)
    require(state.shape == (N,), "oracle target shape drift")
    require(base.exact_reciprocity(base_matrix), "oracle base coupling invalid")
    design, upper_i, upper_j = drift_map(state, variable_mask)
    variable_edges = len(upper_i)
    if dense_all_pair:
        require(variable_edges == N * (N - 1) // 2, "dense oracle is not all-pair")
    d0 = base.drift(state, base_matrix)

    # Directly verify the linear drift convention against the dynamics function.
    probe = np.linspace(-0.01, 0.01, variable_edges, dtype=np.float64)
    probe_matrix = vector_to_matrix(probe, upper_i, upper_j)
    direct = base.drift(state, base_matrix + probe_matrix) - d0
    linear_map_error = float(np.linalg.norm(direct - design @ probe))
    require(linear_map_error <= 1e-12, "oracle drift-map convention mismatch")

    pseudo = np.linalg.pinv(design, rcond=1e-12)
    minimum = pseudo @ (-d0)
    minimum_norm = float(np.linalg.norm(minimum))
    affine_residual = float(np.linalg.norm(d0 + design @ minimum))
    affine_range_feasible = bool(affine_residual <= 1e-10)
    norm_feasible = bool(minimum_norm <= rho + 1e-12)
    singular_values = np.linalg.svd(design, compute_uv=False)
    cutoff = 1e-12 * float(singular_values[0]) if len(singular_values) else 0.0
    rank = int(np.count_nonzero(singular_values > cutoff))
    nullity = variable_edges - rank
    evidence: dict[str, Any] = {
        "affine_range_feasible": affine_range_feasible,
        "affine_residual_l2": affine_residual,
        "fixed_sphere_feasible": False,
        "linear_map_check_l2": linear_map_error,
        "matrix_nullity": nullity,
        "matrix_rank": rank,
        "minimum_norm_digest_sha256": digest_float64(minimum),
        "minimum_stationarity_correction_norm": minimum_norm,
        "norm_feasible": norm_feasible,
        "stationarity_floor_ratio": minimum_norm / rho,
        "variable_edge_count": variable_edges,
    }
    if dense_all_pair and not affine_range_feasible:
        evidence["infeasibility_reason"] = "dense_affine_range_contradiction"
        return OracleResult(evidence, None)
    if not affine_range_feasible:
        evidence["infeasibility_reason"] = "affine_range"
        return OracleResult(evidence, None)
    if not norm_feasible:
        evidence["infeasibility_reason"] = "norm_budget"
        return OracleResult(evidence, None)

    remaining = math.sqrt(max(0.0, rho * rho - minimum_norm * minimum_norm))
    if remaining > 1e-14 and nullity == 0:
        evidence["infeasibility_reason"] = "fixed_sphere_nullspace"
        return OracleResult(evidence, None)
    descent = np.cos(state[upper_j] - state[upper_i])
    null_descent = descent - pseudo @ (design @ descent)
    null_descent_norm = float(np.linalg.norm(null_descent))
    if remaining <= 1e-14:
        positive = minimum.copy()
        negative = minimum.copy()
        completion_mode = "minimum_on_sphere"
    elif null_descent_norm > 1e-12:
        direction = null_descent / null_descent_norm
        positive = minimum + remaining * direction
        negative = minimum - remaining * direction
        completion_mode = "energy_descent_null_component"
    else:
        _, _, vh = np.linalg.svd(design, full_matrices=True)
        require(nullity > 0, "oracle cannot complete fixed norm without nullspace")
        direction = vh[rank].copy()
        direction /= np.linalg.norm(direction)
        positive = minimum + remaining * direction
        negative = minimum - remaining * direction
        completion_mode = "degenerate_null_component"
    selected = positive if float(np.dot(descent, positive)) >= float(np.dot(descent, negative)) else negative
    opposite = negative if selected is positive else positive
    update = vector_to_matrix(selected, upper_i, upper_j)
    update_norm = float(np.linalg.norm(selected))
    residual_drift = float(np.linalg.norm(base.drift(state, base_matrix + update)))
    require(abs(update_norm - rho) <= 1e-12, "oracle fixed-sphere norm drift")
    require(residual_drift <= 1e-10, "oracle did not cancel target drift")
    require(not bool(np.any(update[~np.asarray(variable_mask, dtype=bool)])), "oracle escaped variable support")
    selected_energy = kuramoto_energy(state, base_matrix + update)
    opposite_update = vector_to_matrix(opposite, upper_i, upper_j)
    opposite_energy = kuramoto_energy(state, base_matrix + opposite_update)
    require(selected_energy <= opposite_energy + 1e-12, "oracle chose worse nullspace sign")
    metrics = update_metrics(state, base_matrix, update, np.asarray(variable_mask, dtype=bool))
    evidence.update(
        {
            "completion_mode": completion_mode,
            "fixed_sphere_feasible": True,
            "infeasibility_reason": None,
            "null_descent_norm": null_descent_norm,
            "opposite_energy_delta": opposite_energy - kuramoto_energy(state, base_matrix),
            "residual_drift_l2": residual_drift,
            "selected_metrics": metrics,
            "vector_digest_sha256": digest_float64(selected),
        }
    )
    return OracleResult(evidence, update)


def relational_error(theta: np.ndarray, target: np.ndarray) -> float:
    delta = wrap(np.asarray(theta) - np.asarray(target))
    gauge = float(np.angle(np.exp(1j * delta).mean()))
    return float(np.sqrt(np.mean(wrap(delta - gauge) ** 2)))


def _deterministic_evolution(
    initial: np.ndarray,
    coupling: np.ndarray,
    *,
    steps: int = 800,
    sample_count: int = 64,
    sample_stride: int = 4,
) -> tuple[np.ndarray, np.ndarray]:
    states = np.asarray(initial, dtype=np.float64).copy()
    first_sample = steps - sample_count * sample_stride
    require(first_sample >= 0, "deterministic sample schedule exceeds evolution")
    samples: list[np.ndarray] = []
    for step in range(1, steps + 1):
        states += DT * _drift_batch(states, coupling)
        _wrap_in_place(states)
        if step > first_sample and (step - first_sample) % sample_stride == 0:
            samples.append(states.copy())
    require(len(samples) == sample_count, "deterministic sample-count drift")
    return states, np.asarray(samples, dtype=np.float64)


def phase_lock_score(samples: np.ndarray) -> np.ndarray:
    values = np.asarray(samples, dtype=np.float64)
    require(values.ndim == 3 and values.shape[2] == N, "batched phase-lock shape drift")
    relative = wrap(values[:, :, 1:] - values[:, :, :1])
    return np.abs(np.exp(1j * relative).mean(axis=0)).mean(axis=1)


def contraction_assay(
    master_seed: int,
    association: int,
    target: np.ndarray,
    coupling: np.ndarray,
    *,
    replicates: int = 8,
    steps: int = 800,
    sample_count: int = 64,
    sample_stride: int = 4,
) -> dict[str, Any]:
    perturbed: list[np.ndarray] = []
    initial_errors: list[float] = []
    displacement_digest = hashlib.sha256()
    for replicate in range(replicates):
        purpose = (
            f"contraction/seed={master_seed}/association={association}/"
            f"replicate={replicate}/displacement"
        )
        displacement = rng_for(master_seed, purpose).standard_normal(N)
        displacement -= displacement.mean()
        displacement_digest.update(
            np.ascontiguousarray(displacement, dtype="<f8").tobytes()
        )
        state = wrap(np.asarray(target) + 0.35 * displacement)
        perturbed.append(state)
        initial_errors.append(relational_error(state, target))
    require(min(initial_errors) > 1e-12, "contraction initial separation vanished")
    initial_perturbed = np.asarray(perturbed, dtype=np.float64)
    initial_reference = np.repeat(np.asarray(target)[None, :], replicates, axis=0)
    initial_batch = np.concatenate((initial_perturbed, initial_reference), axis=0)
    terminal, samples = _deterministic_evolution(
        initial_batch,
        coupling,
        steps=steps,
        sample_count=sample_count,
        sample_stride=sample_stride,
    )
    terminal_perturbed = terminal[:replicates]
    terminal_reference = terminal[replicates:]
    terminal_errors = [relational_error(row, target) for row in terminal_perturbed]
    terminal_ratios = [
        relational_error(terminal_perturbed[index], terminal_reference[index])
        / max(initial_errors[index], 1e-15)
        for index in range(replicates)
    ]
    window_ratios: list[float] = []
    window_errors: list[float] = []
    for sample in samples:
        for index in range(replicates):
            window_errors.append(relational_error(sample[index], target))
            window_ratios.append(
                relational_error(sample[index], sample[replicates + index])
                / max(initial_errors[index], 1e-15)
            )
    locks = phase_lock_score(samples[:, :replicates, :])
    return {
        "displacement_digest_sha256": displacement_digest.hexdigest(),
        "initial_target_error_mean": float(np.mean(initial_errors)),
        "phase_lock_mean": float(np.mean(locks)),
        "terminal_contraction_ratio_mean": float(np.mean(terminal_ratios)),
        "terminal_target_error_mean": float(np.mean(terminal_errors)),
        "window_contraction_ratio_mean": float(np.mean(window_ratios)),
        "window_target_error_mean": float(np.mean(window_errors)),
    }


def contraction_gate(
    metrics: Mapping[str, float], unwritten: Mapping[str, float]
) -> dict[str, bool]:
    return {
        "error_reduced_from_initial": bool(
            metrics["terminal_target_error_mean"]
            <= 0.90 * metrics["initial_target_error_mean"]
        ),
        "error_better_than_unwritten": bool(
            metrics["terminal_target_error_mean"]
            <= 0.90 * unwritten["terminal_target_error_mean"]
        ),
        "incremental_contraction_better_than_unwritten": bool(
            metrics["terminal_contraction_ratio_mean"]
            <= 0.90 * unwritten["terminal_contraction_ratio_mean"]
        ),
        "phase_lock": bool(metrics["phase_lock_mean"] >= 0.90),
    }


def classifier(result: Mapping[str, Any]) -> tuple[str, str | None]:
    if not bool(result["validity_passed"]):
        return "INVALID_ASSAY", None
    aggregate = result["gates"]["by_role"]
    primary = aggregate["NONSS"]
    if not primary["sampling"]:
        if aggregate["SO"]["sampling"] and not aggregate["OO"]["sampling"]:
            return "OUTPUT_OUTPUT_SAMPLING_VARIANCE", None
        if aggregate["OO"]["sampling"] and not aggregate["SO"]["sampling"]:
            return "SOURCE_OUTPUT_SAMPLING_VARIANCE", None
        return "MULTIROLE_SAMPLING_VARIANCE", None
    if not primary["free"] and not primary["signed"]:
        return "MULTIPHASE_SETTLING_LIMITED", None
    if not primary["free"]:
        return "FREE_SETTLING_LIMITED", None
    if not primary["signed"]:
        return "SIGNED_BRANCH_VARIANCE_OR_DECOHERENCE", None
    secondary = None
    if (
        primary["all"]
        and not aggregate["ALL"]["all"]
        and aggregate["SO"]["all"]
        and aggregate["OO"]["all"]
        and not aggregate["SS"]["all"]
    ):
        secondary = "CLAMPED_SOURCE_EDGE_CONTAMINATION"
    if not bool(result["gates"]["sign_all_cells"]):
        return "WRITE_DIRECTION_OR_OBSERVABLE_MISMATCH", secondary
    arms = result["arms"]
    if arms["ep_nonss_plus"]["global_pass"]:
        return "CONVERGED_CONTRACTIVE_EP_UPDATE", secondary
    sparse = arms["sparse_stationary_oracle"]
    dense = arms["dense_stationary_oracle"]
    if sparse["feasible_all_cells"] and sparse["global_pass"]:
        return "EP_UPDATE_ALIGNMENT_BOTTLENECK", secondary
    if (not sparse["affine_range_all_cells"]) and dense["feasible_all_cells"] and dense["global_pass"]:
        return "SPARSE_SUPPORT_AFFINE_RANGE_FLOOR", secondary
    if (
        sparse["affine_range_all_cells"]
        and not sparse["norm_feasible_all_cells"]
        and dense["feasible_all_cells"]
        and dense["global_pass"]
    ):
        return "SPARSE_SUPPORT_NORM_FLOOR", secondary
    if sparse["feasible_all_cells"] and (not sparse["global_pass"]) and dense["global_pass"]:
        return "SPARSE_SUPPORT_BASIN_GEOMETRY_BOTTLENECK", secondary
    if not dense["feasible_all_cells"]:
        return "ONE_STEP_NORM_BUDGET_BELOW_STATIONARITY_FLOOR", secondary
    return "ONE_STEP_VEHICLE_BASIN_BOTTLENECK", secondary


def all_finite(value: Any) -> bool:
    if isinstance(value, bool) or value is None or isinstance(value, (str, int)):
        return True
    if isinstance(value, float):
        return math.isfinite(value)
    if isinstance(value, list):
        return all(all_finite(row) for row in value)
    if isinstance(value, dict):
        return all(all_finite(row) for row in value.values())
    return False


def mean(values: Iterable[float]) -> float:
    rows = list(values)
    require(bool(rows), "mean rows absent")
    return float(np.mean(rows))
