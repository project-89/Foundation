"""
Stage 1A (`d412_harness_free_projective_planning`):
Self-Contained Algebraic Structures, Balanced HiGHS MILP 1-Hop Splits, Zero-Shot Multi-Hop Word Suites
(with per-word held-in vs. unseen constituent-hop stratification), and Deterministic Cayley-Graph
Projective Planning Benchmarks across all five algebraic structures:
  - `E_minus` = 2^{1+4}_- ~= Q_8 o D_4  (order 32, Z={0,16}, FS=-1; embeds in Sp(2), NOT SO(4); K=4 gens (1,2,4,8), diam=4)
  - `E_plus`  = 2^{1+4}_+ ~= D_4 o D_4  (order 32, Z={0,16}, FS=+1; embeds in SO(4), NOT Sp(2); K=4 gens (1,2,4,8), diam=4)
  - `2T`      ~= SL(2, 3)               (order 24, Z={0,12}; embeds in SO(4); K=2 gens (16,17), diam=5)
  - `S_4`     ~= O                      (order 24, trivial center; embeds in SO(4); K=2 gens (3,9), diam=5)
  - `quasigroup_24`                     (order 24 verified non-group normalized Latin loop; K=2 gens (2,6), 432 queries d in 2..4)

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`.
  - ZERO bare `assert` statements anywhere (uses `_require(...)` raising `RuntimeError`, active under `-O`).
  - Multi-hop words draw strictly non-identity elements `g_k in {1, ..., N-1}`.
  - Planning generator sets contain strictly non-identity elements (zero identity-symbol privilege).
"""
from __future__ import annotations

import collections
import hashlib
import itertools
from pathlib import Path
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix

MULTIHOP_LENGTHS = (3, 4, 6, 8)
SCRAMBLE_LENGTHS = (4, 6, 8)
MULTIHOP_N_WORDS = 500

PLANNING_DEPTHS = (2, 3, 4)
PLANNING_GENERATORS: dict[str, tuple[int, ...]] = {
    "E_minus":       (1, 2, 4, 8),  # K=4 minimal generating set, diam=4, 864 queries across d in {2,3,4}
    "E_plus":        (1, 2, 4, 8),  # K=4 minimal generating set, diam=4, 864 queries across d in {2,3,4}
    "2T":            (16, 17),      # K=2 Hurwitz pair, diam=5, 456 queries across d in {2,3,4}
    "S_4":           (3, 9),        # K=2 order-3 + order-4 pair, diam=5, 456 queries across d in {2,3,4}
    "quasigroup_24": (2, 6),        # K=2 right-translation pair reaching all 24 states from every start, 432 queries
}


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


# =============================================================================
# Order-32 Extraspecial Pair: E_+ = 2^{1+4}_+ and E_- = 2^{1+4}_-
# =============================================================================

def _make_d4_table() -> tuple[np.ndarray, int]:
    T = np.zeros((8, 8), dtype=np.int64)
    for x in range(8):
        f1, k1 = x // 4, x % 4
        for y in range(8):
            f2, k2 = y // 4, y % 4
            f = f1 ^ f2
            k = ((-k1 if f2 == 1 else k1) + k2) % 4
            T[x, y] = f * 4 + k
    return T, 2


def _make_q8_table() -> tuple[np.ndarray, int]:
    T = np.zeros((8, 8), dtype=np.int64)
    for x in range(8):
        f1, k1 = x // 4, x % 4
        for y in range(8):
            f2, k2 = y // 4, y % 4
            f = f1 ^ f2
            k = ((2 if (f1 == 1 and f2 == 1) else 0) + (-k1 if f2 == 1 else k1) + k2) % 4
            T[x, y] = f * 4 + k
    return T, 2


def _make_central_product(T1: np.ndarray, z1: int, T2: np.ndarray, z2: int) -> tuple[np.ndarray, int, list[tuple[int, int]]]:
    _require(T1.shape == (8, 8) and T2.shape == (8, 8), "Expected 8x8 factor tables")
    reps1 = [0, 1, 4, 5]
    reps2 = [0, 1, 4, 5]
    elem_to_pair: list[tuple[int, int]] = []
    pair_to_elem: dict[tuple[int, int], int] = {}
    for s in range(2):
        for i1, r1 in enumerate(reps1):
            a1 = int(T1[z1, r1]) if s == 1 else r1
            for i2, r2 in enumerate(reps2):
                idx = s * 16 + i1 * 4 + i2
                elem_to_pair.append((a1, r2))
                pair_to_elem[(a1, r2)] = idx
                pair_to_elem[(int(T1[z1, a1]), int(T2[z2, r2]))] = idx
    _require(len(elem_to_pair) == 32 and len(pair_to_elem) == 64, "Central product size mismatch")
    T = np.zeros((32, 32), dtype=np.int64)
    for g in range(32):
        a1, a2 = elem_to_pair[g]
        for h in range(32):
            b1, b2 = elem_to_pair[h]
            T[g, h] = pair_to_elem[(int(T1[a1, b1]), int(T2[a2, b2]))]
    z_idx = 16
    _require(int(T[z_idx, 0]) == z_idx and int(T[z_idx, z_idx]) == 0, "Invalid z in central product")
    for y in range(32):
        _require(int(T[z_idx, y]) == (y ^ 16), "Central involution XOR indexing violated")
    return T, z_idx, elem_to_pair


def _d4_rep_o2(x: int) -> np.ndarray:
    f, k = x // 4, x % 4
    a = np.array([[0.0, -1.0], [1.0, 0.0]], dtype=np.float64)
    b = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.float64)
    M = np.eye(2, dtype=np.float64)
    for _ in range(k):
        M = M @ a
    if f == 1:
        M = b @ M
    return M


def _q8_rep_su2(x: int) -> np.ndarray:
    f, k = x // 4, x % 4
    im = np.array([[1j, 0.0], [0.0, -1j]], dtype=np.complex128)
    jm = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=np.complex128)
    M = np.eye(2, dtype=np.complex128)
    for _ in range(k):
        M = M @ im
    if f == 1:
        M = jm @ M
    return M


def verify_extraspecial32_algebra(
    T: np.ndarray,
    group_name: str,
    elem_to_pair: list[tuple[int, int]],
    expected_fs: float,
    expected_order2: int,
    expected_order4: int,
) -> dict:
    N = T.shape[0]
    _require(N == 32 and T.shape == (32, 32), f"Bad shape for {group_name}")
    _require(bool(np.all(T[0, :] == np.arange(N)) and np.all(T[:, 0] == np.arange(N))), "Identity axiom failed")
    for i in range(N):
        _require(set(T[i, :].tolist()) == set(range(N)) and set(T[:, i].tolist()) == set(range(N)), "Latin axiom failed")
    for a in range(N):
        for b in range(N):
            ab = int(T[a, b])
            for c in range(N):
                _require(int(T[ab, c]) == int(T[a, int(T[b, c])]), "Associativity failed")

    inv = np.array([int(np.where(T[g] == 0)[0][0]) for g in range(N)], dtype=np.int64)
    center = [z for z in range(N) if bool(np.all(T[z, :] == T[:, z]))]
    _require(center == [0, 16], f"Expected center [0,16], got {center}")
    z_idx = 16
    comms = sorted({int(T[T[a, b], inv[T[b, a]]]) for a in range(N) for b in range(N)})
    _require(comms == [0, 16], f"Expected G'=[0,16], got {comms}")

    orders: dict[int, int] = {}
    for g in range(N):
        cur, k = g, 1
        while cur != 0:
            cur = int(T[cur, g])
            k += 1
        orders[k] = orders.get(k, 0) + 1
    _require(orders == {1: 1, 2: expected_order2, 4: expected_order4}, f"Unexpected orders: {orders}")

    rho4 = np.zeros((N, 4, 4), dtype=np.complex128)
    for g, (a1, a2) in enumerate(elem_to_pair):
        rho4[g] = np.kron(_d4_rep_o2(a1), _d4_rep_o2(a2)) if group_name == "E_plus" else np.kron(_q8_rep_su2(a1), _d4_rep_o2(a2))
    for g in range(N):
        _require(bool(np.allclose(rho4[g].conj().T @ rho4[g], np.eye(4), atol=1e-12)), "rho4 non-unitary")
        for h in range(N):
            _require(bool(np.allclose(rho4[g] @ rho4[h], rho4[int(T[g, h])], atol=1e-12)), "rho4 non-hom")
    _require(bool(np.allclose(rho4[z_idx], -np.eye(4), atol=1e-12)), "rho4(z) != -I")
    chi = np.array([np.trace(rho4[g]) for g in range(N)], dtype=np.complex128)
    _require(abs(float(np.mean(np.abs(chi) ** 2)) - 1.0) < 1e-12, "rho4 not irreducible")
    fs_val = float(np.real(np.mean([chi[int(T[g, g])] for g in range(N)])))
    _require(abs(fs_val - expected_fs) < 1e-12, f"Expected FS={expected_fs}, got {fs_val}")

    A_bilin = np.vstack([np.kron(rho4[g].T, rho4[g].T) - np.eye(16) for g in range(N)])
    _, svals, Vh = np.linalg.svd(A_bilin)
    _require(int(np.sum(svals < 1e-10)) == 1, "Expected 1D invariant bilinear form space")
    B_inv = Vh[-1].reshape(4, 4)
    B_inv = B_inv / np.linalg.norm(B_inv)
    is_sym = bool(np.allclose(B_inv, B_inv.T, atol=1e-10))
    is_skew = bool(np.allclose(B_inv, -B_inv.T, atol=1e-10))
    if group_name == "E_plus":
        _require(is_sym and not is_skew and float(np.max(np.abs(rho4.imag))) < 1e-12, "E_+ real SO(4) form failed")
    else:
        _require(is_skew and not is_sym, "E_- skew Sp(2) form failed")

    return {
        "group": group_name,
        "order": N,
        "center": center,
        "z_idx": z_idx,
        "element_orders": orders,
        "frobenius_schur_indicator": round(fs_val, 6),
        "invariant_bilinear_form": "symmetric" if is_sym else "skew-symmetric",
        "faithful_embeddings": {"Sp2": bool(group_name == "E_minus"), "SO4": bool(group_name == "E_plus")},
        "table_sha256": hashlib.sha256(T.tobytes()).hexdigest(),
    }


def make_e_plus_table() -> tuple[np.ndarray, dict]:
    Td4, zd4 = _make_d4_table()
    T, _, e2p = _make_central_product(Td4, zd4, Td4, zd4)
    meta = verify_extraspecial32_algebra(T, "E_plus", e2p, expected_fs=+1.0, expected_order2=19, expected_order4=12)
    return T, meta


def make_e_minus_table() -> tuple[np.ndarray, dict]:
    Tq8, zq8 = _make_q8_table()
    Td4, zd4 = _make_d4_table()
    T, _, e2p = _make_central_product(Tq8, zq8, Td4, zd4)
    meta = verify_extraspecial32_algebra(T, "E_minus", e2p, expected_fs=-1.0, expected_order2=11, expected_order4=20)
    return T, meta


# =============================================================================
# Order-24 Pair: 2T ~= SL(2,3) and S_4 ~= O
# =============================================================================

def _qmul(p: np.ndarray, q: np.ndarray) -> np.ndarray:
    return np.array([
        p[0] * q[0] - p[1] * q[1] - p[2] * q[2] - p[3] * q[3],
        p[0] * q[1] + p[1] * q[0] + p[2] * q[3] - p[3] * q[2],
        p[0] * q[2] - p[1] * q[3] + p[2] * q[0] + p[3] * q[1],
        p[0] * q[3] + p[1] * q[2] - p[2] * q[1] + p[3] * q[0],
    ], dtype=np.float64)


def _quat_to_so3(q: np.ndarray) -> np.ndarray:
    w, x, y, z = q
    return np.array([
        [1.0 - 2.0 * (y * y + z * z), 2.0 * (x * y - w * z),       2.0 * (x * z + w * y)],
        [2.0 * (x * y + w * z),       1.0 - 2.0 * (x * x + z * z), 2.0 * (y * z - w * x)],
        [2.0 * (x * z - w * y),       2.0 * (y * z + w * x),       1.0 - 2.0 * (x * x + y * y)],
    ], dtype=np.float64)


def _quat_left_mat4(q: np.ndarray) -> np.ndarray:
    q0, q1, q2, q3 = q
    return np.array([
        [q0, -q1, -q2, -q3],
        [q1,  q0, -q3,  q2],
        [q2,  q3,  q0, -q1],
        [q3, -q2,  q1,  q0],
    ], dtype=np.float64)


def _hurwitz_2t_elements() -> np.ndarray:
    reps = [
        np.array([1.0, 0.0, 0.0, 0.0]),
        np.array([0.0, 1.0, 0.0, 0.0]),
        np.array([0.0, 0.0, 1.0, 0.0]),
        np.array([0.0, 0.0, 0.0, 1.0]),
    ]
    for s1, s2, s3 in itertools.product((1.0, -1.0), repeat=3):
        reps.append(0.5 * np.array([1.0, s1, s2, s3], dtype=np.float64))
    arr = np.asarray(reps + [-r for r in reps], dtype=np.float64)
    _require(arr.shape == (24, 4), "Bad 2T quaternion shape")
    return arr


def make_2t_table() -> tuple[np.ndarray, dict]:
    quats = _hurwitz_2t_elements()
    keys = [tuple(int(round(2.0 * x)) for x in q) for q in quats]
    key_to_idx = {k: i for i, k in enumerate(keys)}
    _require(len(key_to_idx) == 24, "2T duplicate key")
    T = np.zeros((24, 24), dtype=np.int64)
    for g in range(24):
        for h in range(24):
            k = tuple(int(round(2.0 * x)) for x in _qmul(quats[g], quats[h]))
            T[g, h] = key_to_idx[k]
    _require(bool(np.all(T[0, :] == np.arange(24)) and np.all(T[:, 0] == np.arange(24))), "2T identity failed")
    for y in range(24):
        _require(int(T[12, y]) == (y + 12) % 24, "2T z-indexing failed")
    rho4 = np.array([_quat_left_mat4(q) for q in quats], dtype=np.float64)
    rho3 = np.array([_quat_to_so3(q) for q in quats], dtype=np.float64)
    for g in range(24):
        for h in range(24):
            _require(bool(np.allclose(rho4[g] @ rho4[h], rho4[int(T[g, h])], atol=1e-12)), "2T SO4 hom failed")
            _require(bool(np.allclose(rho3[g] @ rho3[h], rho3[int(T[g, h])], atol=1e-12)), "2T A4 hom failed")
    _require(bool(np.allclose(rho4[12], -np.eye(4), atol=1e-12) and np.allclose(rho3[12], np.eye(3), atol=1e-12)), "2T z rep failed")
    nc_ord = int(np.sum(T != T.T))
    _require(nc_ord == 408, f"Expected 408 NC ordered in 2T, got {nc_ord}")
    return T, {
        "group": "2T", "order": 24, "center": [0, 12], "z_idx": 12,
        "nc_ord": nc_ord, "nc_unord": nc_ord // 2,
        "faithful_embeddings": {"SO4": True},
        "table_sha256": hashlib.sha256(T.tobytes()).hexdigest(),
    }


def make_s4_table() -> tuple[np.ndarray, dict]:
    perms = list(itertools.permutations(range(4)))
    p2i = {p: i for i, p in enumerate(perms)}
    T = np.zeros((24, 24), dtype=np.int64)
    for g, p in enumerate(perms):
        for h, q in enumerate(perms):
            T[g, h] = p2i[tuple(p[q[x]] for x in range(4))]
    V = np.array([[1., 1., 1.], [1., -1., -1.], [-1., 1., -1.], [-1., -1., 1.]], dtype=np.float64)
    rho3 = np.zeros((24, 3, 3), dtype=np.float64)
    for g, p in enumerate(perms):
        inv_cnt = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
        sg = -1.0 if (inv_cnt % 2 == 1) else 1.0
        Vp = sg * np.array([V[p[i]] for i in range(4)], dtype=np.float64)
        R = 0.25 * (Vp.T @ V)
        _require(bool(np.allclose(R.T @ R, np.eye(3), atol=1e-12) and abs(np.linalg.det(R) - 1.0) < 1e-12), "S4 SO3 failed")
        rho3[g] = R
    for g in range(24):
        for h in range(24):
            _require(bool(np.allclose(rho3[g] @ rho3[h], rho3[int(T[g, h])], atol=1e-12)), "S4 hom failed")
    v4_nonid = [g for g, p in enumerate(perms) if g != 0 and int(T[g, g]) == 0 and all(p[i] != i for i in range(4))]
    _require(len(v4_nonid) == 3, f"Expected 3 V4 non-id elements, got {v4_nonid}")
    nc_ord = int(np.sum(T != T.T))
    _require(nc_ord == 456, f"Expected 456 NC ordered in S4, got {nc_ord}")
    return T, {
        "group": "S_4", "order": 24, "center": [0], "z_idx": None,
        "v4_nonid": v4_nonid, "nc_ord": nc_ord, "nc_unord": nc_ord // 2,
        "faithful_embeddings": {"SO4": True},
        "table_sha256": hashlib.sha256(T.tobytes()).hexdigest(),
    }


def s4_v4_nonid_indices() -> list[int]:
    _, meta = make_s4_table()
    return list(meta["v4_nonid"])


# =============================================================================
# Verified Non-Group Order-24 Latin Loop (`quasigroup_24`) via Jacobson-Matthews
# =============================================================================

def _jacobson_matthews_latin_square(n: int = 24, n_proper_steps: int = 25000, seed: int = 20261127) -> np.ndarray:
    rng = np.random.default_rng([seed, n, n_proper_steps])
    L = np.array([[(r + c) % n for c in range(n)] for r in range(n)], dtype=np.int64)
    A = np.zeros((n, n, n), dtype=np.int8)
    for r in range(n):
        for c in range(n):
            A[r, c, L[r, c]] = 1

    proper = True
    imp = (0, 0, 0)
    steps = 0
    while steps < n_proper_steps:
        if proper:
            r0 = int(rng.integers(0, n))
            c0 = int(rng.integers(0, n))
            s0 = int(rng.integers(0, n))
            while A[r0, c0, s0] == 1:
                r0 = int(rng.integers(0, n))
                c0 = int(rng.integers(0, n))
                s0 = int(rng.integers(0, n))
            r1 = int(np.flatnonzero(A[:, c0, s0] == 1)[0])
            c1 = int(np.flatnonzero(A[r0, :, s0] == 1)[0])
            s1 = int(np.flatnonzero(A[r0, c0, :] == 1)[0])
        else:
            r0, c0, s0 = imp
            r_cands = np.flatnonzero(A[:, c0, s0] == 1)
            c_cands = np.flatnonzero(A[r0, :, s0] == 1)
            s_cands = np.flatnonzero(A[r0, c0, :] == 1)
            r1 = int(r_cands[int(rng.integers(0, len(r_cands)))])
            c1 = int(c_cands[int(rng.integers(0, len(c_cands)))])
            s1 = int(s_cands[int(rng.integers(0, len(s_cands)))])

        A[r0, c0, s0] += 1
        A[r0, c1, s1] += 1
        A[r1, c0, s1] += 1
        A[r1, c1, s0] += 1
        A[r0, c0, s1] -= 1
        A[r0, c1, s0] -= 1
        A[r1, c0, s0] -= 1
        A[r1, c1, s1] -= 1

        if A[r1, c1, s1] == -1:
            proper = False
            imp = (r1, c1, s1)
        else:
            proper = True
            steps += 1

    Q = np.argmax(A, axis=2).astype(np.int64)
    col_perm = np.argsort(Q[0, :])
    Q = Q[:, col_perm]
    row_perm = np.argsort(Q[:, 0])
    Q = Q[row_perm, :]
    return np.ascontiguousarray(Q, dtype=np.int64)


def make_quasigroup24_table() -> tuple[np.ndarray, dict]:
    Q = _jacobson_matthews_latin_square(n=24, n_proper_steps=25000, seed=20261127)
    N = 24
    _require(Q.shape == (N, N), "Bad Q24 shape")
    _require(bool(np.all(Q[0, :] == np.arange(N)) and np.all(Q[:, 0] == np.arange(N))), "Q24 not normalized loop")
    for i in range(N):
        _require(set(Q[i, :].tolist()) == set(range(N)) and set(Q[:, i].tolist()) == set(range(N)), "Q24 not Latin")

    assoc_cnt = 0
    nonid_assoc_cnt = 0
    nonid_total = (N - 1) ** 3
    first_nonassoc = None
    for a in range(N):
        for b in range(N):
            ab = int(Q[a, b])
            for c in range(N):
                lhs = int(Q[ab, c])
                rhs = int(Q[a, int(Q[b, c])])
                if lhs == rhs:
                    assoc_cnt += 1
                    if a != 0 and b != 0 and c != 0:
                        nonid_assoc_cnt += 1
                elif first_nonassoc is None:
                    first_nonassoc = {"a": a, "b": b, "c": c, "(ab)c": lhs, "a(bc)": rhs}
    nonid_assoc_frac = nonid_assoc_cnt / float(nonid_total)
    _require(nonid_assoc_frac < 0.08 and first_nonassoc is not None, f"quasigroup_24 non-id assoc too high: {nonid_assoc_frac}")
    is_group_isotopic = bool(nonid_assoc_cnt == nonid_total)
    _require(not is_group_isotopic, "quasigroup_24 must not be group-isotopic")
    return Q, {
        "group": "quasigroup_24",
        "order": N,
        "is_normalized_loop": True,
        "is_group_isotopic": is_group_isotopic,
        "assoc_triples": int(assoc_cnt),
        "total_triples": int(N ** 3),
        "assoc_fraction": float(assoc_cnt / float(N ** 3)),
        "nonid_assoc_triples": int(nonid_assoc_cnt),
        "nonid_total_triples": int(nonid_total),
        "nonid_assoc_fraction": float(nonid_assoc_frac),
        "nonassoc_witness": first_nonassoc,
        "table_sha256": hashlib.sha256(Q.tobytes()).hexdigest(),
    }


def group_z_idx(group_name: str) -> int | None:
    if group_name in ("E_plus", "E_minus"):
        return 16
    if group_name == "2T":
        return 12
    return None


def central_quotient_coset_id(group_name: str, y: np.ndarray) -> np.ndarray | None:
    if group_name in ("E_plus", "E_minus"):
        return np.asarray(y, dtype=np.int64) % 16
    if group_name == "2T":
        return np.asarray(y, dtype=np.int64) % 12
    return None


def encode_mask_hex(mask: np.ndarray) -> str:
    flat = np.asarray(mask, dtype=bool).reshape(-1)
    val = 0
    for i, bit in enumerate(flat):
        if bit:
            val |= (1 << i)
    width = (len(flat) + 3) // 4
    return f"{val:0{width}x}"


# =============================================================================
# Balanced HiGHS MILP 1-Hop Split Solver (Order 32 k=12; Order 24 k=9)
# =============================================================================

def _solve_balanced_split_milp(
    table: np.ndarray,
    rng: np.random.Generator,
    k_per_row: int,
    exact_rev_nc: int | None,
    z_idx: int | None = None,
    exact_cxc: int | None = None,
) -> np.ndarray:
    N = table.shape[0]
    nv = N * N
    total_held = N * k_per_row
    noncomm = (table != table.T)
    center = {0, z_idx} if z_idx is not None else set()

    rows: list[int] = []
    cols: list[int] = []
    data: list[float] = []
    lb: list[float] = []
    ub: list[float] = []
    r_idx = 0

    def add_con(idxs: list[int], lo: float, hi: float) -> None:
        nonlocal r_idx
        for i in idxs:
            rows.append(r_idx)
            cols.append(i)
            data.append(1.0)
        lb.append(float(lo))
        ub.append(float(hi))
        r_idx += 1

    for r in range(N):
        add_con([r * N + c for c in range(N)], k_per_row, k_per_row)
    for c in range(N):
        add_con([r * N + c for r in range(N)], k_per_row, k_per_row)
    for y in range(N):
        add_con([r * N + c for r in range(N) for c in range(N) if int(table[r, c]) == y], k_per_row, k_per_row)

    if exact_rev_nc is not None:
        nc_pairs = [(a, b) for a in range(N) for b in range(a + 1, N) if noncomm[a, b]]
        pair_lo = 1 if exact_rev_nc == len(nc_pairs) else 0
        nc_cells = []
        for a, b in nc_pairs:
            add_con([a * N + b, b * N + a], pair_lo, 1)
            nc_cells.extend([a * N + b, b * N + a])
        if pair_lo == 0:
            add_con(nc_cells, exact_rev_nc, exact_rev_nc)

    if exact_cxc is not None and z_idx is not None:
        cxc_cells = [r * N + c for r in (0, z_idx) for c in (0, z_idx)]
        add_con(cxc_cells, exact_cxc, exact_cxc)

    A = csc_matrix((data, (rows, cols)), shape=(r_idx, nv))
    c_obj = rng.standard_normal(nv)
    res = milp(
        c=c_obj,
        integrality=np.ones(nv, dtype=np.int64),
        bounds=Bounds(0.0, 1.0),
        constraints=LinearConstraint(A, lb, ub),
        options={"mip_rel_gap": 0.80, "time_limit": 15.0},
    )
    _require(bool(res.success), f"MILP failed: N={N}, k={k_per_row}, nc={exact_rev_nc}, cxc={exact_cxc} ({res.message})")
    held = np.round(res.x).astype(bool).reshape(N, N)

    _require(int(np.sum(held)) == total_held, "Total held mismatch")
    _require(bool(np.all(np.sum(held, axis=1) == k_per_row)), "Row balance mismatch")
    _require(bool(np.all(np.sum(held, axis=0) == k_per_row)), "Col balance mismatch")
    for y in range(N):
        _require(int(np.sum(held & (table == y))) == k_per_row, f"Class {y} balance mismatch")
    if exact_rev_nc is not None:
        _require(not bool(np.any(held & held.T & noncomm)), "Both orientations of NC pair held out")
        _require(int(np.sum(held & noncomm)) == exact_rev_nc, "rev_nc count mismatch")
    if exact_cxc is not None:
        got_cxc = sum(1 for r in center for c in center if held[r, c])
        _require(got_cxc == exact_cxc, "cxc count mismatch")
    return held


def identify_right_identity_from_heldin(table: np.ndarray, train_pairs: np.ndarray) -> int:
    N = table.shape[0]
    cands = []
    for h in range(N):
        m = (train_pairs[:, 1] == h)
        if np.any(m):
            gs = train_pairs[m, 0]
            if bool(np.all(table[gs, h] == gs)):
                cands.append(h)
    _require(cands == [0], f"Expected unique right-identity [0] from held-in 1-hop pairs, got {cands}")
    return 0


def _pack_split(table: np.ndarray, group_name: str, mask: np.ndarray, split_idx: int, split_type: str) -> dict:
    N = table.shape[0]
    z = group_z_idx(group_name)
    noncomm = (table != table.T)
    center = {0, z} if z is not None else set()

    tr = np.argwhere(~mask).astype(np.int64)
    ho = np.argwhere(mask).astype(np.int64)
    id_sym = identify_right_identity_from_heldin(table, tr)
    rev_nc = np.array([bool(noncomm[r, c] and (not mask[c, r])) for r, c in ho], dtype=bool)
    cxc = int(sum(1 for r, c in ho if (int(r) in center and int(c) in center)))
    return {
        "split_idx": int(split_idx),
        "split_type": str(split_type),
        "group_order": int(N),
        "identity_from_heldin": int(id_sym),
        "mask": mask,
        "mask_hex": encode_mask_hex(mask),
        "train_pairs": tr,
        "heldout_pairs": ho,
        "n_rev_noncomm": int(np.sum(rev_nc)),
        "center_x_center_held": cxc,
    }


def make_task_split(table: np.ndarray, group_name: str, seed: int) -> dict:
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261127, 41200, g_tag, int(seed)])
    if group_name in ("E_plus", "E_minus"):
        m = _solve_balanced_split_milp(table, rng, k_per_row=12, exact_rev_nc=160, z_idx=16, exact_cxc=2)
        return _pack_split(table, group_name, m, 0, "witnessed_k12")
    if group_name == "2T":
        m = _solve_balanced_split_milp(table, rng, k_per_row=9, exact_rev_nc=136, z_idx=12, exact_cxc=2)
        return _pack_split(table, group_name, m, 0, "witnessed_k9")
    if group_name == "S_4":
        m = _solve_balanced_split_milp(table, rng, k_per_row=9, exact_rev_nc=152, z_idx=None, exact_cxc=None)
        return _pack_split(table, group_name, m, 0, "witnessed_k9")
    if group_name == "quasigroup_24":
        m = _solve_balanced_split_milp(table, rng, k_per_row=9, exact_rev_nc=None, z_idx=None, exact_cxc=None)
        return _pack_split(table, group_name, m, 0, "quasigroup_k9")
    raise ValueError(f"Unknown task: {group_name}")


def latin_square_baseline(table: np.ndarray, mask: np.ndarray) -> dict:
    N = table.shape[0]
    known = np.where(mask, -1, table).copy()
    cands: dict[tuple[int, int], set[int]] = {}
    for r in range(N):
        for c in range(N):
            if known[r, c] == -1:
                used = set(known[r, known[r, :] >= 0].tolist()) | set(known[known[:, c] >= 0, c].tolist())
                cands[(r, c)] = set(range(N)) - used
    changed = True
    while changed:
        changed = False
        for (r, c) in list(cands.keys()):
            if len(cands[(r, c)]) == 1:
                val = next(iter(cands.pop((r, c))))
                known[r, c] = val
                changed = True
                for (r2, c2), s2 in cands.items():
                    if r2 == r or c2 == c:
                        s2.discard(val)
    ho = np.argwhere(mask)
    forced_correct = 0
    uniform_exp = 0.0
    for r, c in ho:
        ri, ci = int(r), int(c)
        if known[ri, ci] != -1:
            if known[ri, ci] == table[ri, ci]:
                forced_correct += 1
                uniform_exp += 1.0
        else:
            s = cands[(ri, ci)]
            if int(table[ri, ci]) in s:
                uniform_exp += 1.0 / float(len(s))
    n_ho = len(ho)
    return {
        "n_heldout": int(n_ho),
        "latin_forced_acc": forced_correct / float(n_ho),
        "latin_uniform_cand_acc": uniform_exp / float(n_ho),
    }


# =============================================================================
# Zero-Shot Multi-Hop Word Suites (L in {3, 4, 6, 8}) & Unseen-Hop Stratification
# =============================================================================

def eval_left_associated_words(table: np.ndarray, words: np.ndarray) -> np.ndarray:
    w = np.asarray(words, dtype=np.int64)
    _require(w.ndim == 2 and w.shape[1] >= 2, f"Bad word array shape: {w.shape}")
    cur = w[:, 0].copy()
    for k in range(1, w.shape[1]):
        cur = table[cur, w[:, k]]
    return cur


def classify_words_unseen_hops(table: np.ndarray, words: np.ndarray, heldout_mask: np.ndarray) -> np.ndarray:
    """
    Return boolean mask `has_unseen_hop` of shape (B,) indicating whether at least one constituent
    1-hop transition `(prefix_{k-1}, g_k)` along the left-associated chain `k = 1..L-1` was held out!
    """
    B, L = words.shape
    cur = words[:, 0].copy()
    has_unseen = np.zeros(B, dtype=bool)
    for k in range(1, L):
        step_held = heldout_mask[cur, words[:, k]]
        has_unseen |= step_held
        cur = table[cur, words[:, k]]
    return has_unseen


def make_multihop_word_suite(
    table: np.ndarray,
    group_name: str,
    seed: int,
    lengths: tuple[int, ...] = MULTIHOP_LENGTHS,
    n_words: int = MULTIHOP_N_WORDS,
) -> dict[int, dict]:
    N = table.shape[0]
    g_tag = sum(ord(c) for c in group_name)
    out: dict[int, dict] = {}
    for L in lengths:
        rng = np.random.default_rng([20261127, 41255, int(N), g_tag, int(seed), int(L)])
        words = rng.integers(1, N, size=(int(n_words), int(L)), dtype=np.int64)
        _require(bool(np.all(words >= 1) and np.all(words < N)), "Non-identity word invariant failed")
        targets = eval_left_associated_words(table, words)
        prefixes = eval_left_associated_words(table, words[:, :-1])
        perm = np.arange(int(n_words), dtype=np.int64)
        rng_p = np.random.default_rng([20261127, 41277, int(N), g_tag, int(seed), int(L)])
        for _ in range(30):
            cand = rng_p.permutation(int(n_words))
            if not bool(np.any(cand == perm)):
                perm = cand
                break
        _require(not bool(np.any(perm == np.arange(int(n_words)))), "Failed to construct derangement")
        out[int(L)] = {
            "words": words,
            "targets": targets,
            "prefixes": prefixes,
            "scramble_perm": perm,
            "words_sha256": hashlib.sha256(words.tobytes()).hexdigest(),
        }
    return out


# =============================================================================
# Deterministic Projective Planning Specs across ALL 5 Structures (d in {2,3,4})
# =============================================================================

def make_planning_spec(table: np.ndarray, group_name: str) -> dict:
    """
    Build the exact deterministic multi-hop projective planning benchmark for any of the 5 tasks:
      - Uses strictly non-identity generators `PLANNING_GENERATORS[group_name]`.
      - Computes exact shortest directed path distance `d*(x, y)` from EVERY start `x in 0..N-1`
        (works identically for homogeneous groups AND non-homogeneous `quasigroup_24`!).
      - Collects ALL queries `(x, y)` at exact shortest distances `d in {2, 3, 4}`.
      - Computes exact analytical single-draw random-plan chance at every depth `d` (`fixed_chance_by_d[d]`)
        by exact DP propagation over the `K^d` length-`d` generator words from every start `x`.
    """
    _require(group_name in PLANNING_GENERATORS, f"Unknown planning task: {group_name}")
    gens = list(PLANNING_GENERATORS[group_name])
    _require(all(g > 0 for g in gens), "Planning generators must be strictly non-identity!")
    N = table.shape[0]
    K = len(gens)

    queries_by_d: dict[int, list[tuple[int, int]]] = {d: [] for d in PLANNING_DEPTHS}
    diam_max = 0
    hist_from_0: dict[int, int] = {}

    # Exact DP for random length-d word landing probabilities P_d[x, y]
    P_by_d: dict[int, np.ndarray] = {}
    P_cur = np.eye(N, dtype=np.float64)
    # Transition matrix T_step[u, v] = fraction of generators g with table[u, g] == v
    T_step = np.zeros((N, N), dtype=np.float64)
    for u in range(N):
        for g in gens:
            T_step[u, int(table[u, g])] += 1.0 / float(K)
    for step in range(1, max(PLANNING_DEPTHS) + 1):
        P_cur = P_cur @ T_step
        if step in PLANNING_DEPTHS:
            P_by_d[step] = P_cur.copy()

    for x in range(N):
        dist = {x: 0}
        dq = collections.deque([x])
        while dq:
            u = dq.popleft()
            for g in gens:
                v = int(table[u, g])
                if v not in dist:
                    dist[v] = dist[u] + 1
                    dq.append(v)
        _require(len(dist) == N, f"Generators {gens} do not reach all {N} states from start {x} on {group_name}")
        dm = max(dist.values())
        if dm > diam_max:
            diam_max = dm
        if x == 0:
            hist_from_0 = {int(dd): int(sum(1 for v in dist.values() if v == dd)) for dd in range(dm + 1)}
        for y in range(N):
            dd = dist[y]
            if dd in queries_by_d:
                queries_by_d[dd].append((x, y))

    q_arrays: dict[int, np.ndarray] = {}
    chance_by_d: dict[int, float] = {}
    n_words_by_d: dict[int, int] = {}
    for d in PLANNING_DEPTHS:
        arr = np.asarray(queries_by_d[d], dtype=np.int64)
        _require(len(arr) > 0, f"No queries at depth {d} for {group_name}")
        q_arrays[d] = arr
        chance_by_d[d] = float(np.mean([P_by_d[d][x, y] for x, y in arr]))
        n_words_by_d[d] = int(K ** d)

    chance_macro = float(np.mean([chance_by_d[d] for d in PLANNING_DEPTHS]))
    return {
        "group": group_name,
        "order": int(N),
        "generators": gens,
        "n_generators": int(K),
        "diameter_max": int(diam_max),
        "distance_histogram_from_0": hist_from_0,
        "n_words_by_d": n_words_by_d,
        "n_queries_by_d": {int(d): int(len(q_arrays[d])) for d in PLANNING_DEPTHS},
        "n_queries_total_234": int(sum(len(q_arrays[d]) for d in PLANNING_DEPTHS)),
        "fixed_chance_by_d": chance_by_d,
        "fixed_chance_macro": chance_macro,
        "queries_by_d": q_arrays,
    }


def file_sha256(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


if __name__ == "__main__":
    import json, time
    t0 = time.time()
    builders = [
        ("E_minus", make_e_minus_table),
        ("E_plus", make_e_plus_table),
        ("2T", make_2t_table),
        ("S_4", make_s4_table),
        ("quasigroup_24", make_quasigroup24_table),
    ]
    for gname, fn in builders:
        T, meta = fn()
        ps = make_planning_spec(T, gname)
        sp = make_task_split(T, gname, 101)
        lb = latin_square_baseline(T, sp["mask"])
        ws = make_multihop_word_suite(T, gname, 101)
        unseen_fracs = [round(float(np.mean(classify_words_unseen_hops(T, ws[L]["words"], sp["mask"]))), 3) for L in MULTIHOP_LENGTHS]
        print(
            f"{gname:13s} (N={T.shape[0]}): gens={ps['generators']} diam={ps['diameter_max']} "
            f"n_q={ps['n_queries_total_234']} ({ps['n_queries_by_d']}) "
            f"chance_mac={ps['fixed_chance_macro']:.4f} | unif_lat={lb['latin_uniform_cand_acc']:.3f} | "
            f"unseen_hop_frac_L3..8={unseen_fracs}"
        )
    print(f"ALL d412 TASKS VERIFIED in {time.time()-t0:.2f}s!")
