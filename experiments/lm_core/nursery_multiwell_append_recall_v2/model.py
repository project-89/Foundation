"""Frozen mechanics for the shared local multiwell PLM carrier.

All graph edges are held once, with the lower node index first.  All state
operations accept an arbitrary leading batch shape and keep no trajectories.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import math
import time
from typing import Any, Callable, Iterable, Sequence

import numpy as np


EXPERIMENT_ID = "NURSERY_MULTIWELL_APPEND_RECALL_V2"
PROTOCOL_ID = "NURSERY_MULTIWELL_APPEND_RECALL_V2_GOVERNED"
N = 14
N_SOURCE = 7
N_OUTPUT = 7
STORED_ADDRESSES = (1, 2, 3, 4, 5)
UNWRITTEN_ADDRESS = 6
EDGE_STIFFNESS = 0.2
DT = 0.005
DIRECT_DURATION = 12.0
CUE_DURATION = 20.0
WITHDRAW_DURATION = 20.0
CUE_STRENGTH = 8.0
TRANSVERSE_GATE = 0.15
EXPECTED_GLOBAL_TRANSVERSE_MIN = 0.16924273363184097
EXPECTED_FINAL_TRANSVERSE_MIN = 0.1848682174308479
EXPECTED_STRUCTURAL_CENSUS_SHA256 = (
    "74e4e06a96f866d0e35ef4b956957b05e18fdd22a307cec423d889fe5cbfa985"
)
DEGREE_VECTOR = (5, 4, 5, 4, 4, 4, 4, 3, 5, 4, 5, 4, 4, 5)
TERMINAL_TOKENS = (
    "MULTIWELL_BOTH_HARD_CONTROLS_FAILED",
    "MULTIWELL_OVERWRITE_CONTROL_FAILED",
    "MULTIWELL_SCRAMBLE_CONTROL_FAILED",
    "MULTIWELL_NONERASURE_FAILURE",
    "STATIONARY_WITHOUT_TRANSVERSE_MARGIN",
    "SUPPORTED_TRANSVERSE_MODES_NO_DIRECT_RETURN",
    "SUPPORTED_LOCAL_FIVE_MODE_CARRIER_NO_SOURCE_CAPTURE",
    "SUPPORTED_SOURCE_CAPTURE_NO_CUE_WITHDRAWAL",
    "SUPPORTED_CUE_RECALL_NOT_APPEND_RETAINED",
    "SUPPORTED_FIVE_MODE_APPEND_RECALL_UNSPECIFIC",
    "SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL",
)
INVALID_ASSAY_TOKEN = "INVALID_ASSAY"


class MultiwellError(RuntimeError):
    """A frozen scientific or source invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise MultiwellError(message)


def stable_json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    ).encode("utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def digest_float64(value: Any) -> str:
    array = np.ascontiguousarray(np.asarray(value, dtype="<f8"))
    require(bool(np.isfinite(array).all()), "cannot digest nonfinite float array")
    return sha256_bytes(array.tobytes(order="C"))


def all_finite(value: Any) -> bool:
    if isinstance(value, bool) or value is None or isinstance(value, str):
        return True
    if isinstance(value, (int, float, np.integer, np.floating)):
        return math.isfinite(float(value))
    if isinstance(value, dict):
        return all(isinstance(key, str) and all_finite(row) for key, row in value.items())
    if isinstance(value, (list, tuple)):
        return all(all_finite(row) for row in value)
    return False


def wrap(value: Any) -> np.ndarray:
    array = np.asarray(value, dtype=np.float64)
    return (array + np.pi) % (2.0 * np.pi) - np.pi


def node_color(node: int) -> int:
    require(0 <= node < N, "node outside frozen graph")
    return node % 7


def _raw_edges() -> list[tuple[int, int]]:
    edges: list[tuple[int, int]] = []
    for color in range(7):
        edges.append((color, (color + 1) % 7))
    for color in range(7):
        edges.append((7 + color, 7 + (color + 2) % 7))
    for color in range(7):
        edges.append((color, 7 + (color + 1) % 7))
    for color in (0, 1, 2, 4, 6):
        edges.append((color, 7 + (color + 2) % 7))
    for color in (0, 2, 3, 5):
        edges.append((color, 7 + (color + 3) % 7))
    return [tuple(sorted(edge)) for edge in edges]


EDGES = tuple(sorted(_raw_edges()))
EDGE_U = np.asarray([edge[0] for edge in EDGES], dtype=np.int64)
EDGE_V = np.asarray([edge[1] for edge in EDGES], dtype=np.int64)
INCIDENCE = np.zeros((N, len(EDGES)), dtype=np.float64)
INCIDENCE[EDGE_U, np.arange(len(EDGES))] = 1.0
INCIDENCE[EDGE_V, np.arange(len(EDGES))] = -1.0
ALL_PAIRS = tuple((left, right) for left in range(N) for right in range(left + 1, N))
OUTPUT_PAIRS = tuple(
    (left, right)
    for left in range(N_SOURCE, N)
    for right in range(left + 1, N)
)


def graph_census() -> dict[str, Any]:
    degree = [0] * N
    for left, right in EDGES:
        degree[left] += 1
        degree[right] += 1
    edge_rows = [[int(left), int(right)] for left, right in EDGES]
    return {
        "degree_vector": degree,
        "edge_count": len(EDGES),
        "edge_rows": edge_rows,
        "edge_rows_sha256": sha256_bytes(stable_json_bytes(edge_rows)),
        "proper_z7": all(node_color(left) != node_color(right) for left, right in EDGES),
    }


def validate_graph() -> None:
    census = graph_census()
    require(len(EDGES) == 30 and len(set(EDGES)) == 30, "edge census drift")
    require(all(left < right for left, right in EDGES), "edge orientation drift")
    require(list(DEGREE_VECTOR) == census["degree_vector"], "degree vector drift")
    require(bool(census["proper_z7"]), "graph is not properly Z7 colored")


def harmonic_state(address: int) -> np.ndarray:
    require(address in (*STORED_ADDRESSES, UNWRITTEN_ADDRESS), "unknown harmonic address")
    colors = np.asarray([node_color(node) for node in range(N)], dtype=np.float64)
    return wrap(2.0 * np.pi * float(address) * colors / 7.0)


def desired_gap_row(address: int) -> np.ndarray:
    state = harmonic_state(address)
    return wrap(state[EDGE_V] - state[EDGE_U])


def desired_gap_rows(addresses: Sequence[int] = STORED_ADDRESSES) -> np.ndarray:
    rows = np.stack([desired_gap_row(int(address)) for address in addresses])
    require(rows.shape == (len(addresses), len(EDGES)), "gap-row shape drift")
    return rows


@dataclass(frozen=True)
class MemoryBank:
    addresses: tuple[int, ...]
    rows: np.ndarray

    def __post_init__(self) -> None:
        rows = np.asarray(self.rows, dtype=np.float64)
        require(self.addresses, "empty memory bank")
        require(tuple(sorted(self.addresses)) == self.addresses, "memory order drift")
        require(len(set(self.addresses)) == len(self.addresses), "duplicate memory address")
        require(rows.shape == (len(self.addresses), len(EDGES)), "memory row shape drift")
        require(bool(np.isfinite(rows).all()), "nonfinite memory row")

    @classmethod
    def prefix(cls, count: int) -> "MemoryBank":
        require(1 <= count <= len(STORED_ADDRESSES), "memory prefix outside frozen bank")
        addresses = STORED_ADDRESSES[:count]
        return cls(addresses, desired_gap_rows(addresses))

    def append(self, address: int) -> "MemoryBank":
        require(address == len(self.addresses) + 1, "append is not the next frozen address")
        require(address in STORED_ADDRESSES, "append address outside frozen bank")
        old = np.ascontiguousarray(self.rows, dtype="<f8").tobytes(order="C")
        rows = np.concatenate((self.rows.copy(), desired_gap_row(address)[None, :]), axis=0)
        result = MemoryBank((*self.addresses, address), rows)
        new_prefix = np.ascontiguousarray(result.rows[:-1], dtype="<f8").tobytes(order="C")
        require(old == new_prefix, "append mutated existing gap rows")
        return result

    def row_receipts(self) -> list[dict[str, Any]]:
        return [
            {
                "address": int(address),
                "bytes": int(np.ascontiguousarray(row, dtype="<f8").nbytes),
                "sha256": digest_float64(row),
            }
            for address, row in zip(self.addresses, self.rows, strict=True)
        ]

    def digest(self) -> str:
        return digest_float64(self.rows)


@dataclass(frozen=True)
class Carrier:
    kind: str
    bank: MemoryBank

    def __post_init__(self) -> None:
        require(self.kind in {"product", "additive"}, "unknown carrier kind")


def scramble_bank(bank: MemoryBank) -> MemoryBank:
    permutation = np.asarray([(23 * index + 25) % 30 for index in range(30)])
    require(len(set(int(value) for value in permutation)) == 30, "scramble is not a permutation")
    rows = np.empty_like(bank.rows)
    rows[:, permutation] = bank.rows
    return MemoryBank(bank.addresses, rows)


def overwrite_bank() -> MemoryBank:
    return MemoryBank((5,), desired_gap_rows((5,)))


def _gap(state: np.ndarray) -> np.ndarray:
    theta = np.asarray(state, dtype=np.float64)
    require(theta.shape[-1] == N, "state width drift")
    require(bool(np.isfinite(theta).all()), "nonfinite state")
    return wrap(theta[..., EDGE_V] - theta[..., EDGE_U])


def _product_terms(gap: np.ndarray, rows: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    delta = wrap(gap[..., :, None] - rows.T)
    residual = 1.0 - np.cos(delta)
    return delta, residual


def carrier_energy(state: np.ndarray, carrier: Carrier) -> np.ndarray:
    gap = _gap(state)
    delta, residual = _product_terms(gap, carrier.bank.rows)
    del delta
    if carrier.kind == "product":
        edge_energy = EDGE_STIFFNESS * np.prod(residual, axis=-1)
    else:
        edge_energy = EDGE_STIFFNESS * np.sum(residual, axis=-1)
    value = np.sum(edge_energy, axis=-1)
    require(bool(np.isfinite(value).all()), "nonfinite carrier energy")
    return value


def _edge_first_derivative(gap: np.ndarray, carrier: Carrier) -> np.ndarray:
    delta, residual = _product_terms(gap, carrier.bank.rows)
    sine = np.sin(delta)
    if carrier.kind == "additive":
        return EDGE_STIFFNESS * np.sum(sine, axis=-1)
    count = residual.shape[-1]
    derivative = np.zeros(residual.shape[:-1], dtype=np.float64)
    for index in range(count):
        product = np.ones(residual.shape[:-1], dtype=np.float64)
        for other in range(count):
            if other != index:
                product *= residual[..., other]
        derivative += sine[..., index] * product
    return EDGE_STIFFNESS * derivative


def _edge_second_derivative(gap: np.ndarray, carrier: Carrier) -> np.ndarray:
    delta, residual = _product_terms(gap, carrier.bank.rows)
    sine = np.sin(delta)
    cosine = np.cos(delta)
    if carrier.kind == "additive":
        return EDGE_STIFFNESS * np.sum(cosine, axis=-1)
    count = residual.shape[-1]
    second = np.zeros(residual.shape[:-1], dtype=np.float64)
    for index in range(count):
        product = np.ones(residual.shape[:-1], dtype=np.float64)
        for other in range(count):
            if other != index:
                product *= residual[..., other]
        second += cosine[..., index] * product
    for left in range(count):
        for right in range(left + 1, count):
            product = np.ones(residual.shape[:-1], dtype=np.float64)
            for other in range(count):
                if other not in (left, right):
                    product *= residual[..., other]
            second += 2.0 * sine[..., left] * sine[..., right] * product
    return EDGE_STIFFNESS * second


def carrier_drift(
    state: np.ndarray,
    carrier: Carrier,
    *,
    cue_target: np.ndarray | None = None,
    cue_strength: float = 0.0,
) -> np.ndarray:
    theta = np.asarray(state, dtype=np.float64)
    derivative = _edge_first_derivative(_gap(theta), carrier)
    drift = derivative @ INCIDENCE.T
    if cue_target is not None:
        target = np.asarray(cue_target, dtype=np.float64)
        require(
            target.shape == (N,) or target.shape == theta.shape,
            "cue-target shape drift",
        )
        require(cue_strength >= 0.0 and math.isfinite(cue_strength), "invalid cue strength")
        drift[..., :N_SOURCE] += cue_strength * np.sin(
            target[..., :N_SOURCE] - theta[..., :N_SOURCE]
        )
    require(bool(np.isfinite(drift).all()), "nonfinite carrier drift")
    return drift


def hessian(state: np.ndarray, carrier: Carrier) -> np.ndarray:
    theta = np.asarray(state, dtype=np.float64)
    require(theta.shape == (N,), "Hessian requires one state")
    weights = _edge_second_derivative(_gap(theta), carrier)
    matrix = (INCIDENCE * weights[None, :]) @ INCIDENCE.T
    require(bool(np.allclose(matrix, matrix.T, atol=1e-13, rtol=0.0)), "Hessian lost symmetry")
    return matrix


def helmert_basis(size: int = N) -> np.ndarray:
    require(size >= 2, "Helmert basis requires two coordinates")
    basis = np.zeros((size, size - 1), dtype=np.float64)
    for k in range(1, size):
        basis[:k, k - 1] = 1.0 / math.sqrt(k * (k + 1.0))
        basis[k, k - 1] = -k / math.sqrt(k * (k + 1.0))
    require(
        bool(np.allclose(basis.T @ basis, np.eye(size - 1), atol=1e-14, rtol=0.0)),
        "Helmert basis is not orthonormal",
    )
    require(
        bool(np.allclose(basis.T @ np.ones(size), 0.0, atol=1e-14, rtol=0.0)),
        "Helmert basis retained gauge",
    )
    return basis


HELMERT = helmert_basis()


def structural_metrics(carrier: Carrier, address: int) -> dict[str, float]:
    target = harmonic_state(address)
    gradient = -carrier_drift(target, carrier)
    reduced = HELMERT.T @ hessian(target, carrier) @ HELMERT
    eigenvalues = np.linalg.eigvalsh(reduced)
    return {
        "energy_abs": abs(float(carrier_energy(target, carrier))),
        "gradient_rms": float(np.sqrt(np.mean(gradient**2))),
        "transverse_min_eigenvalue": float(eigenvalues[0]),
        "transverse_max_eigenvalue": float(eigenvalues[-1]),
    }


def structural_census() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for prefix in range(1, 6):
        carrier = Carrier("product", MemoryBank.prefix(prefix))
        for address in carrier.bank.addresses:
            rows.append({"prefix": prefix, "address": address, **structural_metrics(carrier, address)})
    return rows


def validate_structural_census() -> list[dict[str, Any]]:
    rows = structural_census()
    require(
        sha256_bytes(stable_json_bytes(rows)) == EXPECTED_STRUCTURAL_CENSUS_SHA256,
        "full structural census digest drift",
    )
    observed = min(row["transverse_min_eigenvalue"] for row in rows)
    final = min(
        row["transverse_min_eigenvalue"] for row in rows if row["prefix"] == 5
    )
    require(abs(observed - EXPECTED_GLOBAL_TRANSVERSE_MIN) <= 1e-12, "prefix curvature census drift")
    require(abs(final - EXPECTED_FINAL_TRANSVERSE_MIN) <= 1e-12, "final curvature census drift")
    require(all(row["energy_abs"] <= 1e-12 for row in rows), "stored energy is nonzero")
    require(all(row["gradient_rms"] <= 1e-11 for row in rows), "stored gradient is nonzero")
    return rows


def evolve_rk4(
    initial: np.ndarray,
    carrier: Carrier,
    *,
    duration: float,
    dt: float = DT,
    cue_target: np.ndarray | None = None,
    cue_strength: float = 0.0,
    deadline: float | None = None,
) -> np.ndarray:
    require(duration > 0.0 and dt > 0.0, "invalid integration interval")
    steps = int(round(duration / dt))
    require(abs(steps * dt - duration) <= 1e-12, "duration is not an exact step multiple")
    state = wrap(np.asarray(initial, dtype=np.float64)).copy()
    require(state.shape[-1] == N, "initial state width drift")
    for step in range(steps):
        if deadline is not None and step % 64 == 0:
            require(time.monotonic() < deadline, "scientific phase exceeded internal deadline")
        k1 = carrier_drift(state, carrier, cue_target=cue_target, cue_strength=cue_strength)
        k2 = carrier_drift(
            wrap(state + 0.5 * dt * k1),
            carrier,
            cue_target=cue_target,
            cue_strength=cue_strength,
        )
        k3 = carrier_drift(
            wrap(state + 0.5 * dt * k2),
            carrier,
            cue_target=cue_target,
            cue_strength=cue_strength,
        )
        k4 = carrier_drift(
            wrap(state + dt * k3),
            carrier,
            cue_target=cue_target,
            cue_strength=cue_strength,
        )
        state = wrap(state + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
    require(bool(np.isfinite(state).all()), "integrator produced nonfinite state")
    return state


def padded_carrier(carrier: Carrier) -> tuple[np.ndarray, np.ndarray, bool]:
    """Represent one carrier in the fixed five-factor batched envelope."""

    count = len(carrier.bank.addresses)
    require(1 <= count <= 5, "batched carrier factor count drift")
    rows = np.zeros((5, len(EDGES)), dtype=np.float64)
    rows[:count] = carrier.bank.rows
    active = np.zeros(5, dtype=bool)
    active[:count] = True
    return rows, active, carrier.kind == "additive"


def batched_carrier_drift(
    state: np.ndarray,
    rows: np.ndarray,
    active: np.ndarray,
    additive: np.ndarray,
    *,
    cue_target: np.ndarray | None = None,
    cue_strength: float = 0.0,
) -> np.ndarray:
    """Negative-gradient drift with one frozen carrier envelope per state row."""

    theta = np.asarray(state, dtype=np.float64)
    desired = np.asarray(rows, dtype=np.float64)
    enabled = np.asarray(active, dtype=bool)
    is_additive = np.asarray(additive, dtype=bool)
    require(theta.ndim == 2 and theta.shape[1] == N, "batched state shape drift")
    batch = theta.shape[0]
    require(desired.shape == (batch, 5, len(EDGES)), "batched desired-row shape drift")
    require(enabled.shape == (batch, 5), "batched active-mask shape drift")
    require(is_additive.shape == (batch,), "batched carrier-kind shape drift")
    gap = wrap(theta[:, EDGE_V] - theta[:, EDGE_U])
    delta = wrap(gap[:, :, None] - np.transpose(desired, (0, 2, 1)))
    residual = 1.0 - np.cos(delta)
    sine = np.sin(delta)
    mask = enabled[:, None, :]
    additive_derivative = EDGE_STIFFNESS * np.sum(np.where(mask, sine, 0.0), axis=-1)
    product_residual = np.where(mask, residual, 1.0)
    product_derivative = np.zeros((batch, len(EDGES)), dtype=np.float64)
    for index in range(5):
        factor = np.where(mask[..., index], sine[..., index], 0.0)
        for other in range(5):
            if other != index:
                factor = factor * product_residual[..., other]
        product_derivative += factor
    product_derivative *= EDGE_STIFFNESS
    derivative = np.where(is_additive[:, None], additive_derivative, product_derivative)
    drift = derivative @ INCIDENCE.T
    if cue_target is not None:
        target = np.asarray(cue_target, dtype=np.float64)
        require(target.shape == theta.shape, "batched cue target shape drift")
        require(cue_strength >= 0.0 and math.isfinite(cue_strength), "invalid cue strength")
        drift[:, :N_SOURCE] += cue_strength * np.sin(
            target[:, :N_SOURCE] - theta[:, :N_SOURCE]
        )
    require(bool(np.isfinite(drift).all()), "nonfinite batched carrier drift")
    return drift


def evolve_rk4_batched_carriers(
    initial: np.ndarray,
    rows: np.ndarray,
    active: np.ndarray,
    additive: np.ndarray,
    *,
    duration: float,
    dt: float = DT,
    cue_target: np.ndarray | None = None,
    cue_strength: float = 0.0,
    deadline: float | None = None,
) -> np.ndarray:
    """RK4 evolution for a heterogeneous, fixed-custody carrier batch."""

    require(duration > 0.0 and dt > 0.0, "invalid batched integration interval")
    steps = int(round(duration / dt))
    require(abs(steps * dt - duration) <= 1e-12, "duration is not an exact step multiple")
    state = wrap(np.asarray(initial, dtype=np.float64)).copy()
    desired = np.asarray(rows, dtype=np.float64)
    enabled = np.asarray(active, dtype=bool)
    kinds = np.asarray(additive, dtype=bool)
    for step in range(steps):
        if deadline is not None and step % 64 == 0:
            require(time.monotonic() < deadline, "scientific phase exceeded internal deadline")
        k1 = batched_carrier_drift(
            state,
            desired,
            enabled,
            kinds,
            cue_target=cue_target,
            cue_strength=cue_strength,
        )
        k2 = batched_carrier_drift(
            wrap(state + 0.5 * dt * k1),
            desired,
            enabled,
            kinds,
            cue_target=cue_target,
            cue_strength=cue_strength,
        )
        k3 = batched_carrier_drift(
            wrap(state + 0.5 * dt * k2),
            desired,
            enabled,
            kinds,
            cue_target=cue_target,
            cue_strength=cue_strength,
        )
        k4 = batched_carrier_drift(
            wrap(state + dt * k3),
            desired,
            enabled,
            kinds,
            cue_target=cue_target,
            cue_strength=cue_strength,
        )
        state = wrap(state + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
    require(bool(np.isfinite(state).all()), "batched integrator produced nonfinite state")
    return state


def stable_seed(master_seed: int, purpose: str) -> int:
    lowered = purpose.lower()
    for forbidden in ("arm", "prefix", "outcome", "terminal", "passed", "failed"):
        require(forbidden not in lowered, f"RNG purpose contains forbidden factor {forbidden}")
    raw = hashlib.sha256(f"{PROTOCOL_ID}/{master_seed}/{purpose}".encode()).digest()
    return int.from_bytes(raw[:8], "big") & ((1 << 63) - 1)


def rng_for(master_seed: int, purpose: str) -> np.random.Generator:
    return np.random.Generator(np.random.PCG64(stable_seed(master_seed, purpose)))


def gauge_center(value: np.ndarray) -> np.ndarray:
    array = np.asarray(value, dtype=np.float64)
    return array - np.mean(array, axis=-1, keepdims=True)


def exact_rms_perturbations(
    master_seed: int,
    purpose: str,
    count: int,
    rms: float,
) -> np.ndarray:
    require(count > 0 and rms > 0.0, "invalid perturbation bank")
    raw = rng_for(master_seed, purpose).standard_normal((count, N))
    centered = gauge_center(raw)
    norms = np.sqrt(np.mean(centered**2, axis=-1, keepdims=True))
    require(bool(np.all(norms > 1e-15)), "degenerate perturbation")
    result = centered * (rms / norms)
    require(
        bool(np.allclose(np.sqrt(np.mean(result**2, axis=-1)), rms, atol=1e-14, rtol=0.0)),
        "perturbation RMS drift",
    )
    return result


def _pair_error(state: np.ndarray, target: np.ndarray, pairs: Sequence[tuple[int, int]]) -> np.ndarray:
    theta = np.asarray(state, dtype=np.float64)
    reference = np.asarray(target, dtype=np.float64)
    left = np.asarray([pair[0] for pair in pairs], dtype=np.int64)
    right = np.asarray([pair[1] for pair in pairs], dtype=np.int64)
    residual = wrap(
        (theta[..., right] - theta[..., left])
        - (reference[right] - reference[left])
    )
    return np.sqrt(np.mean(residual**2, axis=-1))


def relational_error(state: np.ndarray, target: np.ndarray) -> np.ndarray:
    return _pair_error(state, target, ALL_PAIRS)


def output_error(state: np.ndarray, target: np.ndarray) -> np.ndarray:
    return _pair_error(state, target, OUTPUT_PAIRS)


def classify_modes(
    state: np.ndarray,
    addresses: Iterable[int],
    *,
    output_only: bool,
    requested: int,
    tie_tolerance: float = 1e-12,
) -> tuple[np.ndarray, np.ndarray]:
    bank = tuple(int(address) for address in addresses)
    require(bank, "classifier has no stored modes")
    scorer: Callable[[np.ndarray, np.ndarray], np.ndarray]
    scorer = output_error if output_only else relational_error
    errors = np.stack([scorer(state, harmonic_state(address)) for address in bank], axis=-1)
    order = np.argsort(errors, axis=-1)
    best = order[..., 0]
    if len(bank) == 1:
        unique = np.ones_like(best, dtype=bool)
    else:
        second = np.take_along_axis(errors, order[..., 1, None], axis=-1)[..., 0]
        first = np.take_along_axis(errors, order[..., 0, None], axis=-1)[..., 0]
        unique = (second - first) > tie_tolerance
    correct = unique & (np.asarray(bank, dtype=np.int64)[best] == requested)
    requested_index = bank.index(requested) if requested in bank else None
    requested_error = (
        errors[..., requested_index]
        if requested_index is not None
        else scorer(state, harmonic_state(requested))
    )
    return correct, requested_error


def cue_initial_state(target: int, distractor: int, perturbation: np.ndarray) -> np.ndarray:
    desired = harmonic_state(target)
    other = harmonic_state(distractor)
    initial = desired.copy()
    initial[N_SOURCE:] = other[N_SOURCE:]
    return wrap(initial + np.asarray(perturbation, dtype=np.float64))


def finite_difference_gradient(state: np.ndarray, carrier: Carrier, epsilon: float = 1e-6) -> np.ndarray:
    theta = np.asarray(state, dtype=np.float64)
    result = np.empty(N, dtype=np.float64)
    for index in range(N):
        direction = np.zeros(N, dtype=np.float64)
        direction[index] = epsilon
        result[index] = float(
            (carrier_energy(wrap(theta + direction), carrier) - carrier_energy(wrap(theta - direction), carrier))
            / (2.0 * epsilon)
        )
    return result


def validate_force_sign() -> dict[str, float]:
    carrier = Carrier("product", MemoryBank.prefix(5))
    state = wrap(harmonic_state(3) + np.linspace(-0.17, 0.19, N))
    analytic = -carrier_drift(state, carrier)
    numeric = finite_difference_gradient(state, carrier)
    error = float(np.max(np.abs(analytic - numeric)))
    before = float(carrier_energy(state, carrier))
    after = float(carrier_energy(wrap(state + 1e-4 * carrier_drift(state, carrier)), carrier))
    require(error <= 2e-7, "analytic drift disagrees with finite-difference gradient")
    require(after < before, "negative-gradient step did not lower energy")
    return {
        "finite_difference_max_abs_error": error,
        "small_step_energy_before": before,
        "small_step_energy_after": after,
    }


def cosine(left: np.ndarray, right: np.ndarray) -> float:
    a = np.asarray(left, dtype=np.float64)
    b = np.asarray(right, dtype=np.float64)
    denominator = float(np.linalg.norm(a) * np.linalg.norm(b))
    require(denominator > 1e-15, "cosine has a vanishing vector")
    return float(np.dot(a, b) / denominator)


validate_graph()
