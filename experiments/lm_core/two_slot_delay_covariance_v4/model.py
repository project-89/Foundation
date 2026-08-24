#!/usr/bin/env python3
"""Deterministic V4 oscillator mechanism and seed-bank consumption.

The scientific entry point lives in ``runner.py``.  This module contains no
default execution and never opens the frozen seed manifest on import.
"""

from __future__ import annotations

import hashlib
import math
import stat
import struct
from dataclasses import dataclass
from typing import Any, Iterable, Mapping

from common import (
    AppendOnlyStore,
    Authorization,
    I64_ARRAY_MAGIC,
    MANIFEST_PATH,
    V4Error,
    f64le_bytes,
    jcs_bytes,
    jcs_sha256,
    parse_json_bytes,
    pcg64_state_sha256,
    require,
    sha256_bytes,
    _lease_claim,
)


LABELS = (-2, -1, 0, 1, 2)
FORWARD = {-2: -1, -1: 0, 0: 1, 1: 2, 2: -2}
REVERSE = {-2: 2, -1: -2, 0: -1, 1: 0, 2: 1}
CUE_PERM = {-2: -1, -1: -2, 0: 1, 1: 2, 2: 0}
UNLABELED = 99
SWAP = tuple(range(16, 32)) + tuple(range(16))
TRAINED_ARMS = (
    "V4_H_FWD",
    "V4_E_FWD",
    "V4_H_REV",
    "V4_E_REV",
    "V4_H_SIMULTANEOUS",
    "V4_E_SIMULTANEOUS",
    "V4_H_TRAIN_ONLY",
    "V4_E_TRAIN_ONLY",
    "V4_H_LIVE_LIVE",
    "V4_E_LIVE_LIVE",
    "V4_H_TIME_SHUFFLE",
    "V4_E_TIME_SHUFFLE",
)
SEMANTIC_TRAINING_ARMS = (
    "V4_H_FWD",
    "V4_E_FWD",
    "V4_H_REV",
    "V4_E_REV",
    "V4_H_TRAIN_ONLY",
    "V4_E_TRAIN_ONLY",
    "V4_H_LIVE_LIVE",
    "V4_E_LIVE_LIVE",
    "V4_H_TIME_SHUFFLE",
    "V4_E_TIME_SHUFFLE",
)
SCORED_ARMS = (
    "V4_H_FWD",
    "V4_E_FWD",
    "V4_H_REV",
    "V4_E_REV",
    "V4_H_SIMULTANEOUS",
    "V4_E_SIMULTANEOUS",
    "V4_H_TRAIN_ONLY",
    "V4_E_TRAIN_ONLY",
    "V4_H_READ_ONLY",
    "V4_E_READ_ONLY",
    "V4_H_LIVE_LIVE",
    "V4_E_LIVE_LIVE",
    "V4_H_TIME_SHUFFLE",
    "V4_E_TIME_SHUFFLE",
    "V4_H_CUE_PERM",
    "V4_E_CUE_PERM",
    "V4_NO_WRITE",
)


@dataclass(frozen=True)
class SeedDraw:
    row_id: str
    array: Any
    blob: dict[str, Any]
    state_before_sha256: str
    state_after_sha256: str


def validate_scientific_seed_plan(freeze: Mapping[str, Any]) -> dict[str, Any]:
    """Prove the runner's pure row-ID plan equals the frozen manifest census."""

    arms = {arm["id"]: arm for arm in freeze["arms"]}
    planned: list[str] = []
    for unit in freeze["seed_contract"]["unit_ids"]:
        for role, stop in (
            ("code_offset", 10),
            ("teacher_training_initial", 40),
            ("teacher_query_initial", 50),
            ("query_student_initial", 50),
            ("query_student_langevin", 50),
        ):
            planned.extend(
                f"{unit}/UNIT_SHARED/SHARED/{role}/{counter}"
                for counter in range(stop)
            )
        for arm_id in SEMANTIC_TRAINING_ARMS:
            arm = arms[arm_id]
            scope, owner = arm["seed_scope"], arm["seed_owner"]
            for counter in range(40):
                planned.append(f"{unit}/{scope}/{owner}/training_initial/{counter}")
                if arm["rule"] == "HEBB":
                    planned.append(f"{unit}/{scope}/{owner}/hebb_langevin/{counter}")
                elif arm["rule"] == "CENTERED_EP":
                    planned.append(f"{unit}/{scope}/{owner}/ep_free_langevin/{counter}")
                    planned.append(f"{unit}/{scope}/{owner}/ep_signed_langevin/{counter}")
                else:
                    raise V4Error(f"seed plan encountered unsupported rule: {arm['rule']}")
    planned.extend(
        f"ALL/COMPARISON/{comparison_id}/unit_bootstrap/0"
        for comparison_id in freeze["statistics"]["bootstrap_comparison_ids"]
    )
    require(len(planned) == len(set(planned)) == 28824, "runner seed plan is not 28,824 unique rows")

    manifest_ids: list[str] = []
    for number, line in enumerate(MANIFEST_PATH.read_bytes().splitlines(keepends=True), 1):
        require(line.endswith(b"\n"), f"seed manifest line {number} lacks newline")
        row = parse_json_bytes(line, f"seed manifest line {number}")
        require(isinstance(row, dict) and isinstance(row.get("row_id"), str), "seed manifest row ID is malformed")
        manifest_ids.append(row["row_id"])
    require(
        len(manifest_ids) == len(set(manifest_ids)) == 28824,
        "seed manifest is not 28,824 unique rows",
    )
    require(set(planned) == set(manifest_ids), "runner seed plan differs from frozen manifest")
    ordered = sorted(planned)
    return {
        "planned_rows": len(ordered),
        "planned_row_ids_sha256": jcs_sha256(ordered),
        "scientific_seed_instantiated": False,
    }


def _i64le_bytes(array: Any) -> bytes:
    import numpy as np

    value = np.asarray(array, dtype="<i8", order="C")
    require(value.flags.c_contiguous, "integer array is not C-contiguous")
    header = bytearray(I64_ARRAY_MAGIC)
    header.extend(struct.pack(">Q", value.ndim))
    for dimension in value.shape:
        header.extend(struct.pack(">Q", dimension))
    return bytes(header) + value.tobytes(order="C")


def seed_row_receipt_preimage(row: Mapping[str, Any]) -> dict[str, Any]:
    """Encode the 63-bit seed losslessly inside V4's closed JCS domain."""

    u63 = row.get("u63")
    require(
        isinstance(u63, int) and not isinstance(u63, bool) and 0 <= u63 < 2**63,
        "seed-row u63 is not an unsigned 63-bit integer",
    )
    preimage = dict(row)
    preimage["u63"] = str(u63)
    return preimage


def seed_row_receipt_sha256(row: Mapping[str, Any]) -> str:
    return jcs_sha256(seed_row_receipt_preimage(row))


class ScientificSeedBank:
    """Single-use materialization of every frozen manifest row.

    Constructing this class requires a previously validated Authorization and a
    lease-consumption receipt.  Synthetic tests use ``SyntheticSeedBank`` below.
    """

    def __init__(
        self,
        authorization: Authorization,
        lease_consumption: Mapping[str, Any],
        store: AppendOnlyStore,
    ):
        require(isinstance(authorization, Authorization), "scientific seed bank lacks Authorization")
        require(
            lease_consumption.get("authorization_sha256") == authorization.sha256,
            "scientific seed bank lacks matching consumed lease",
        )
        require(
            authorization.lease_claim_path.exists()
            and not authorization.lease_claim_path.is_symlink(),
            "lease receipt disappeared before seed-bank opening",
        )
        expected_claim = _lease_claim(authorization)
        lease_keys = {*expected_claim, "path", "sha256", "bytes"}
        require(set(lease_consumption) == lease_keys, "lease receipt fields drifted")
        lease_info = authorization.lease_claim_path.stat(follow_symlinks=False)
        require(
            stat.S_ISREG(lease_info.st_mode)
            and lease_info.st_nlink == 1
            and lease_info.st_mode & 0o222 == 0,
            "lease receipt is not a sealed singly linked regular file",
        )
        lease_preimage = {
            key: lease_consumption[key]
            for key in lease_consumption
            if key not in {"path", "sha256", "bytes"}
        }
        require(
            lease_preimage == expected_claim,
            "lease receipt fields differ from the consumed authority",
        )
        lease_raw = jcs_bytes(lease_preimage) + b"\n"
        require(
            lease_consumption["path"]
            == authorization.value["lease"]["lease_claim_path"]
            and lease_consumption["sha256"] == sha256_bytes(lease_raw)
            and lease_consumption["bytes"] == len(lease_raw)
            and authorization.lease_claim_path.read_bytes() == lease_raw,
            "lease receipt bytes differ from the consumed authority",
        )
        self.store = store
        raw = MANIFEST_PATH.read_bytes()
        require(
            sha256_bytes(raw) == authorization.value["bindings"]["seed_manifest_sha256"],
            "seed manifest changed after authorization",
        )
        rows: dict[str, dict[str, Any]] = {}
        for number, line in enumerate(raw.splitlines(keepends=True), 1):
            require(line.endswith(b"\n"), f"manifest line {number} lacks newline")
            value = parse_json_bytes(line, f"seed manifest line {number}")
            require(isinstance(value, dict), f"manifest line {number} is not an object")
            expected = {
                "counter",
                "draw_count",
                "draw_distribution",
                "namespace",
                "owner",
                "role",
                "row_id",
                "schema",
                "scope",
                "u63",
                "unit",
            }
            require(set(value) == expected, f"manifest row {number} schema drift")
            require(value["row_id"] not in rows, "duplicate seed manifest row_id")
            rows[value["row_id"]] = value
        require(len(rows) == authorization.value["bindings"]["seed_manifest_rows"], "manifest row count drift")
        self.rows = rows
        self.consumed: dict[str, dict[str, Any]] = {}

    def draw(self, row_id: str) -> SeedDraw:
        require(row_id in self.rows, f"undeclared seed row: {row_id}")
        require(row_id not in self.consumed, f"seed row reused: {row_id}")
        row = self.rows[row_id]
        import numpy as np

        generator = np.random.Generator(np.random.PCG64(row["u63"]))
        before = pcg64_state_sha256(generator.bit_generator.state)
        count = row["draw_count"]
        distribution = row["draw_distribution"]
        if distribution == "uniform_float64_[0,2pi)":
            array = generator.uniform(0.0, 2.0 * np.pi, size=count).astype(np.float64, copy=False)
            payload = f64le_bytes(array)
            kind = "seed-f64-uniform"
        elif distribution in {
            "standard_normal_float64",
            "standard_normal_float64_reused_identically_for_minus_and_plus",
        }:
            array = generator.standard_normal(size=count, dtype=np.float64)
            payload = f64le_bytes(array)
            kind = "seed-f64-normal"
        elif distribution == "integer_[0,24)_row_major":
            array = generator.integers(0, 24, size=count, dtype=np.int64)
            payload = _i64le_bytes(array)
            kind = "seed-i64-bootstrap"
        else:
            raise V4Error(f"unsupported frozen draw distribution: {distribution}")
        after = pcg64_state_sha256(generator.bit_generator.state)
        blob = self.store.put_blob(payload, kind=kind)
        receipt = {
            "row_id": row_id,
            "row_sha256": seed_row_receipt_sha256(row),
            "u63_sha256": sha256_bytes(str(row["u63"]).encode("ascii")),
            "draw_distribution": distribution,
            "draw_count": count,
            "state_before_sha256": before,
            "state_after_sha256": after,
            "raw_array": blob,
        }
        self.consumed[row_id] = receipt
        return SeedDraw(row_id, array, blob, before, after)

    def assert_complete(self) -> None:
        missing = sorted(set(self.rows) - set(self.consumed))
        require(not missing, f"seed manifest was not consumed exactly: {len(missing)} rows missing")

    def consumption_chunks(self, batch_size: int = 64) -> Iterable[list[dict[str, Any]]]:
        require(batch_size > 0, "seed receipt batch_size must be positive")
        rows = [self.consumed[row_id] for row_id in sorted(self.consumed)]
        for start in range(0, len(rows), batch_size):
            yield rows[start : start + batch_size]


class SyntheticSeedBank:
    """Small development-only seed bank with a disjoint namespace."""

    def __init__(self, store: AppendOnlyStore, namespace: str = "v4-synthetic-never-scientific"):
        require("synthetic" in namespace and "frozen" not in namespace, "synthetic namespace is not visibly disposable")
        self.store = store
        self.namespace = namespace
        self.used: set[str] = set()

    def draw(self, role: str, counter: int, count: int, distribution: str) -> SeedDraw:
        require(count <= 4096, "synthetic draw is too large")
        row_id = f"synthetic/{role}/{counter}"
        require(row_id not in self.used, "synthetic row reused")
        self.used.add(row_id)
        seed = int.from_bytes(
            hashlib.sha256(f"{self.namespace}\0{role}\0{counter}".encode()).digest()[:8], "big"
        ) & 0x7FFF_FFFF_FFFF_FFFF
        import numpy as np

        generator = np.random.Generator(np.random.PCG64(seed))
        before = pcg64_state_sha256(generator.bit_generator.state)
        if distribution == "normal":
            array = generator.standard_normal(count, dtype=np.float64)
            blob = self.store.put_blob(f64le_bytes(array), kind="synthetic-f64-normal")
        elif distribution == "uniform":
            array = generator.uniform(0.0, 2.0 * np.pi, count).astype(np.float64)
            blob = self.store.put_blob(f64le_bytes(array), kind="synthetic-f64-uniform")
        elif distribution == "integer":
            array = generator.integers(0, 24, count, dtype=np.int64)
            blob = self.store.put_blob(_i64le_bytes(array), kind="synthetic-i64")
        else:
            raise V4Error("unknown synthetic distribution")
        after = pcg64_state_sha256(generator.bit_generator.state)
        return SeedDraw(row_id, array, blob, before, after)


def wrap(phases: Any) -> Any:
    import numpy as np

    return (phases + np.pi) % (2.0 * np.pi) - np.pi


def slot_swap_vector(vector: Any) -> Any:
    import numpy as np

    value = np.asarray(vector)
    require(value.shape[-1] == 32, "slot swap expects a trailing dimension of 32")
    return value[..., np.asarray(SWAP)]


def slot_swap_matrix(matrix: Any) -> Any:
    import numpy as np

    value = np.asarray(matrix)
    require(value.shape[-2:] == (32, 32), "matrix slot swap expects 32x32")
    order = np.asarray(SWAP)
    return value[..., order, :][..., :, order]


def codebook_from_offsets(offsets: Any) -> Any:
    import numpy as np

    value = np.asarray(offsets, dtype=np.float64)
    require(value.shape == (10,), "code offset bank must have ten entries")
    result = np.empty((2, 5, 16), dtype=np.float64)
    frequencies = (1, 2, 3, 4, 5)
    grid = np.arange(16, dtype=np.float64)
    for slot in range(2):
        for label_index, frequency in enumerate(frequencies):
            result[slot, label_index] = wrap(
                2.0 * np.pi * frequency * grid / 16.0 + value[5 * slot + label_index]
            )
    return result


def teacher_codes() -> dict[int, Any]:
    import numpy as np

    grid = np.arange(10, dtype=np.float64)
    return {label: wrap(2.0 * np.pi * label * grid / 10.0) for label in LABELS}


def teacher_decode(theta: Any, tolerance: float = 0.25) -> int:
    import numpy as np

    winding = float(np.angle(np.exp(1j * (np.roll(theta, -1) - theta))).sum() / (2.0 * np.pi))
    rounded = int(round(winding))
    return rounded if rounded in LABELS and abs(winding - rounded) <= tolerance else UNLABELED


def teacher_relax(theta: Any, *, steps: int, dt: float, coupling: float, target: Any | None, drive: float) -> Any:
    import numpy as np

    state = np.asarray(theta, dtype=np.float64).copy()
    for _ in range(steps):
        flow = coupling * (
            np.sin(np.roll(state, -1) - state) + np.sin(np.roll(state, 1) - state)
        )
        if target is not None:
            flow += drive * np.sin(target - state)
        state = wrap(state + dt * flow)
    return state


def teacher_transition(source: int, target: int | None, initial_noise: Any, freeze: Mapping[str, Any]) -> dict[str, Any]:
    import numpy as np

    contract = freeze["operational_dynamics"]["teacher"]
    codes = teacher_codes()
    state = wrap(codes[source] + contract["initial_offset_sd"] * np.asarray(initial_noise))
    state = teacher_relax(
        state,
        steps=contract["initial_settle_steps"],
        dt=contract["dt"],
        coupling=contract["coupling"],
        target=None,
        drive=0.0,
    )
    before = state.copy()
    if target is not None:
        state = teacher_relax(
            state,
            steps=contract["drive_steps"],
            dt=contract["dt"],
            coupling=contract["coupling"],
            target=codes[target],
            drive=contract["drive_strength"],
        )
    state = teacher_relax(
        state,
        steps=contract["release_steps"],
        dt=contract["dt"],
        coupling=contract["coupling"],
        target=None,
        drive=0.0,
    )
    return {
        "source": source,
        "commanded_target": target,
        "decoded": teacher_decode(state, contract["decoder_tolerance"]),
        "before": before,
        "after": state,
    }


def coupling_mask(freeze: Mapping[str, Any]) -> Any:
    import numpy as np

    student = freeze["operational_dynamics"]["student"]
    mask = np.empty((32, 32), dtype=np.float64)
    mask[:16, :16] = student["within_previous_weight"]
    mask[16:, 16:] = student["within_live_weight"]
    mask[:16, 16:] = student["cross_weight"]
    mask[16:, :16] = student["cross_weight"]
    np.fill_diagonal(mask, 0.0)
    return mask


def student_drift(theta: Any, coupling: Any) -> Any:
    import numpy as np

    state = np.asarray(theta, dtype=np.float64)
    matrix = np.asarray(coupling, dtype=np.float64)
    return (matrix * np.sin(state[None, :] - state[:, None])).sum(axis=1)


def student_langevin(
    initial: Any,
    coupling: Any,
    noise: Any,
    *,
    dt: float,
    beta: float,
    clamp_indices: slice,
    clamp_code: Any,
    clamp_strength: float,
    secondary_clamp_indices: slice | None = None,
    secondary_clamp_code: Any | None = None,
    secondary_clamp_strength: float = 0.0,
    loss_code: Any | None = None,
    signed_nudge: float = 0.0,
    burn_in: int | None = None,
    sample_count: int = 0,
    sample_stride: int = 1,
) -> tuple[Any, Any]:
    import numpy as np

    state = np.asarray(initial, dtype=np.float64).copy()
    increments = np.asarray(noise, dtype=np.float64).reshape((-1, 32))
    scale = math.sqrt(2.0 * dt / beta)
    samples: list[Any] = []
    burn = len(increments) if burn_in is None else burn_in
    for step, xi in enumerate(increments, 1):
        flow = student_drift(state, coupling)
        flow[clamp_indices] += clamp_strength * np.sin(clamp_code - state[clamp_indices])
        if secondary_clamp_indices is not None:
            require(secondary_clamp_code is not None, "secondary clamp code is missing")
            flow[secondary_clamp_indices] += secondary_clamp_strength * np.sin(
                secondary_clamp_code - state[secondary_clamp_indices]
            )
        if loss_code is not None and signed_nudge != 0.0:
            # loss=sum_L(1-cos(theta-target))/16; drift includes -signed_nudge*grad(loss).
            flow[16:32] -= signed_nudge * np.sin(state[16:32] - loss_code) / 16.0
        state = wrap(state + dt * flow + scale * xi)
        if sample_count and step > burn and (step - burn) % sample_stride == 0:
            samples.append(state.copy())
    require(len(samples) == sample_count, "Langevin sample schedule mismatch")
    return state, np.asarray(samples, dtype=np.float64)


def decode_slot(theta: Any, candidate_codes: Any) -> tuple[int, bool, list[float]]:
    import numpy as np

    state = np.asarray(theta, dtype=np.float64)
    codes = np.asarray(candidate_codes, dtype=np.float64)
    scores = np.abs(np.mean(np.exp(1j * (state[None, :] - codes)), axis=1))
    ordered = np.sort(scores)
    tie = bool(float(ordered[-1] - ordered[-2]) <= 1e-12)
    return (UNLABELED if tie else LABELS[int(np.argmax(scores))], tie, [float(value) for value in scores])


def live_loss(samples: Any, target_code: Any) -> Any:
    import numpy as np

    values = np.asarray(samples, dtype=np.float64)
    return np.mean(1.0 - np.cos(values[:, 16:32] - target_code[None, :]), axis=1)


def unordered_observables(samples: Any) -> Any:
    import numpy as np

    values = np.asarray(samples, dtype=np.float64)
    pairs = [(left, right) for left in range(32) for right in range(left + 1, 32)]
    return np.stack(
        [np.cos(values[:, left] - values[:, right]) for left, right in pairs], axis=1
    )


def symmetric_from_unordered(values: Any) -> Any:
    import numpy as np

    flat = np.asarray(values, dtype=np.float64)
    require(flat.shape == (496,), "unordered-pair vector must contain 496 entries")
    matrix = np.zeros((32, 32), dtype=np.float64)
    cursor = 0
    for left in range(32):
        for right in range(left + 1, 32):
            matrix[left, right] = flat[cursor]
            matrix[right, left] = flat[cursor]
            cursor += 1
    return matrix


def slot_swap_unordered_observables(values: Any) -> Any:
    """Express canonical unordered-pair observations in swapped physical indices."""

    import numpy as np

    rows = np.asarray(values, dtype=np.float64)
    require(rows.ndim == 2 and rows.shape[1] == 496, "observable bank must have shape (samples,496)")
    pairs = [(left, right) for left in range(32) for right in range(left + 1, 32)]
    pair_index = {pair: index for index, pair in enumerate(pairs)}
    permutation = []
    for physical_left, physical_right in pairs:
        logical_left = SWAP[physical_left]
        logical_right = SWAP[physical_right]
        permutation.append(pair_index[tuple(sorted((logical_left, logical_right)))])
    return rows[:, np.asarray(permutation)]


def hebb_update(coupling: Any, terminal: Any, freeze: Mapping[str, Any]) -> tuple[Any, Any]:
    import numpy as np

    learning = freeze["learning"]["hebb"]
    cap = freeze["operational_dynamics"]["student"]["entry_abs_cap"]
    matrix = np.asarray(coupling, dtype=np.float64)
    state = np.asarray(terminal, dtype=np.float64)
    mask = coupling_mask(freeze)
    target = mask * learning["target_scale"] * np.cos(state[:, None] - state[None, :])
    proposal = matrix.copy()
    for left in range(32):
        for right in range(left + 1, 32):
            value = matrix[left, right] + learning["step_size"] * (
                target[left, right] - matrix[left, right]
            )
            value = min(cap, max(-cap, float(value)))
            proposal[left, right] = proposal[right, left] = value
    np.fill_diagonal(proposal, 0.0)
    return proposal, proposal - matrix


def ep_update(coupling: Any, minus_observables: Any, plus_observables: Any, freeze: Mapping[str, Any]) -> tuple[Any, Any, Any]:
    import numpy as np

    ep = freeze["learning"]["centered_ep"]
    cap = freeze["operational_dynamics"]["student"]["entry_abs_cap"]
    contrast_flat = (
        np.asarray(minus_observables).mean(axis=0) - np.asarray(plus_observables).mean(axis=0)
    ) / (2.0 * ep["nudge"])
    contrast = symmetric_from_unordered(contrast_flat)
    matrix = np.asarray(coupling, dtype=np.float64)
    proposal = matrix.copy()
    for left in range(32):
        for right in range(left + 1, 32):
            delta = -ep["step_size"] * contrast[left, right] - ep["step_size"] * ep["weight_decay"] * matrix[left, right]
            value = min(cap, max(-cap, float(matrix[left, right] + delta)))
            proposal[left, right] = proposal[right, left] = value
    np.fill_diagonal(proposal, 0.0)
    return proposal, proposal - matrix, contrast


def exact_reciprocity(matrix: Any) -> bool:
    import numpy as np

    value = np.asarray(matrix, dtype=np.float64)
    return bool(
        value.shape == (32, 32)
        and np.isfinite(value).all()
        and np.array_equal(value, value.T)
        and np.array_equal(np.diag(value), np.zeros(32, dtype=np.float64))
    )


def adjoint_witness(coupling: Any, codes: Any) -> dict[str, Any]:
    """Mechanically evaluate the frozen real score formula.

    The successor implementation fixes ``c_slot(label)=cos(theta_slot(label))``.
    This convention is implementation evidence only and must be bound by review;
    it does not turn a learned block into the supplied ideal map.
    """

    import numpy as np

    matrix = np.asarray(coupling, dtype=np.float64)
    block = matrix[16:32, 0:16]
    p = np.cos(np.asarray(codes[0], dtype=np.float64))
    live = np.cos(np.asarray(codes[1], dtype=np.float64))
    forward_margins: list[float] = []
    adjoint_margins: list[float] = []
    forward_labels: list[int] = []
    adjoint_labels: list[int] = []
    for source_index, source in enumerate(LABELS):
        f_scores = live @ block @ p[source_index]
        a_scores = p @ block.T @ live[source_index]
        f_order = np.argsort(f_scores)
        a_order = np.argsort(a_scores)
        forward_labels.append(LABELS[int(f_order[-1])])
        adjoint_labels.append(LABELS[int(a_order[-1])])
        forward_margins.append(float(f_scores[f_order[-1]] - f_scores[f_order[-2]]))
        adjoint_margins.append(float(a_scores[a_order[-1]] - a_scores[a_order[-2]]))
    passed = all(
        forward_labels[index] == FORWARD[source]
        and adjoint_labels[index] == REVERSE[source]
        and forward_margins[index] > 0.0
        and adjoint_margins[index] > 0.0
        for index, source in enumerate(LABELS)
    )
    return {
        "code_vector_definition": "c_slot(label)=componentwise cos(theta_slot(label))",
        "canonical_block_sha256": sha256_bytes(f64le_bytes(block)),
        "forward_labels": forward_labels,
        "adjoint_labels": adjoint_labels,
        "forward_margins": forward_margins,
        "adjoint_margins": adjoint_margins,
        "passed": passed,
    }
