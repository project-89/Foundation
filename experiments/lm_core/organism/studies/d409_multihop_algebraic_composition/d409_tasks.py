"""
Wave 6 Track 6A (`d409_multihop_algebraic_composition`):
Algebraic Structures, Balanced HiGHS MILP 1-Hop Splits, Zero-Shot Multi-Hop Word Suites,
and Canonical 2-Generator Cayley-Graph Counterfactual Planning Benchmarks.

Five verified algebraic structures:
  - `2T` ~= SL(2, 3) (order 24, unique central involution z=12, 2T/Z ~= A_4; embeds in SU(2), SO(4); NOT SO(3)+1)
  - `S_4` ~= O       (order 24, trivial center, minimal normal V_4; embeds in SO(3)+1, SO(4); NOT SU(2))
  - `quasigroup_24`  (order 24 verified non-group normalized Latin loop via Jacobson-Matthews;
                      non-associativity proves non-isotopy by Albert's theorem; Brandt/Frolov quadrangle witness logged)
  - `E_plus`  = 2^{1+4}_+ ~= D_4 o D_4 (order 32, Z={0,16}, FS=+1, 19 involutions; embeds in SO(4); NOT Sp(2))
  - `E_minus` = 2^{1+4}_- ~= Q_8 o D_4 (order 32, Z={0,16}, FS=-1, 11 involutions; embeds in Sp(2); NOT SO(4))

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`.
  - ZERO bare `assert` statements anywhere (uses `_require(...)` raising `RuntimeError`, active under `-O`).
  - Multi-hop words draw strictly non-identity elements `g_k in {1, ..., N-1}` so every hop is non-trivial.
  - Identity element `e = 0` is verified uniquely identifiable from held-in 1-hop adaptation pairs alone.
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

# Canonical 2-generator sets for counterfactual multi-hop planning (M4):
# Both have exact Cayley-graph diameter = 5, 19/24 elements at shortest distance d in {2,3,4} (456 queries),
# 62 total candidate words of length l in 1..5, and exact matched depth-agnostic random-plan chance = 0.0390!
PLANNING_GENERATORS: dict[str, tuple[int, int]] = {
    "2T":  (16, 17),  # order-3 Hurwitz pair: a^3 = b^3 = e, (ab)^2 = z=12, diam=5
    "S_4": (3, 9),    # order-3 + order-4 permutation pair generating S_4, diam=5
}
PLANNING_DEPTHS = (2, 3, 4)
PLANNING_MAX_LEN = 5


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

    conj_classes = []
    seen = set()
    for g in range(N):
        if g not in seen:
            cls = sorted({int(T[T[x, g], inv[x]]) for x in range(N)})
            conj_classes.append(cls)
            seen.update(cls)
    _require(len(conj_classes) == 17, f"Expected 17 conjugacy classes, got {len(conj_classes)}")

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

    # Verify unique invariant bilinear form (symmetric for E_+ => SO(4); skew-symmetric for E_- => Sp(2))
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
        "commutator_subgroup": comms,
        "n_conjugacy_classes": len(conj_classes),
        "irrep_degrees_verified": "1^16, 4^1",
        "element_orders": orders,
        "frobenius_schur_indicator": round(fs_val, 6),
        "invariant_bilinear_form": "symmetric" if is_sym else "skew-symmetric",
        "faithful_embeddings": {
            "Sp2": bool(group_name == "E_minus"),
            "SO4": bool(group_name == "E_plus"),
        },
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
        "faithful_embeddings": {"SU2": True, "SO3pad1": False, "SO4": True},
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
    # V_4 non-identity elements: double transpositions (0 fixed points, order 2)
    v4_nonid = [g for g, p in enumerate(perms) if g != 0 and int(T[g, g]) == 0 and all(p[i] != i for i in range(4))]
    _require(len(v4_nonid) == 3, f"Expected 3 V4 non-id elements, got {v4_nonid}")
    nc_ord = int(np.sum(T != T.T))
    _require(nc_ord == 456, f"Expected 456 NC ordered in S4, got {nc_ord}")
    return T, {
        "group": "S_4", "order": 24, "center": [0], "z_idx": None,
        "v4_nonid": v4_nonid, "nc_ord": nc_ord, "nc_unord": nc_ord // 2,
        "faithful_embeddings": {"SU2": False, "SO3pad1": True, "SO4": True},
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
    """
    Canonical verified non-group order-24 normalized Latin loop (`quasigroup_24`):
      - Exact 24x24 normalized loop (row 0 = col 0 = 0..23; every row & col is a permutation).
      - By Albert's theorem, any loop isotopic to a group is isomorphic to it, so non-associativity
        directly proves non-isotopy to every group of order 24.
      - Redundant Brandt/Frolov quadrangle-criterion violation scan at r1=0 also logged.
    """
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

    inv_row = np.zeros((N, N), dtype=np.int64)
    inv_col = np.zeros((N, N), dtype=np.int64)
    for r in range(N):
        for c in range(N):
            v = int(Q[r, c])
            inv_row[r, v] = c
            inv_col[c, v] = r
    quad_checked = 0
    quad_failed = 0
    quad_witness = None
    r1 = 0
    for r2 in range(1, N):
        for c1 in range(1, N):
            c2 = int(inv_row[r2, int(Q[r1, c1])])
            for c3 in range(1, N):
                if c3 == c1:
                    continue
                c4 = int(inv_row[r2, int(Q[r1, c3])])
                for r3 in range(1, N):
                    if r3 == r2:
                        continue
                    r4 = int(inv_col[c2, int(Q[r3, c1])])
                    quad_checked += 1
                    if int(Q[r3, c3]) != int(Q[r4, c4]):
                        quad_failed += 1
                        if quad_witness is None:
                            quad_witness = {
                                "r": [r1, r2, r3, r4], "c": [c1, c2, c3, c4],
                                "eq1": int(Q[r1, c1]), "eq2": int(Q[r1, c3]), "eq3": int(Q[r3, c1]),
                                "Q_r3_c3": int(Q[r3, c3]), "Q_r4_c4": int(Q[r4, c4]),
                            }
    _require(quad_witness is not None and quad_failed > 0, "Brandt/Frolov quadrangle criterion did not fail")
    intercalates = 0
    for ra in range(N):
        for rb in range(ra + 1, N):
            for ca in range(N):
                for cb in range(ca + 1, N):
                    if Q[ra, ca] == Q[rb, cb] and Q[ra, cb] == Q[rb, ca]:
                        intercalates += 1
    is_group_isotopic = bool(nonid_assoc_cnt == nonid_total and quad_failed == 0)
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
        "quadrangles_checked_r1_0": int(quad_checked),
        "quadrangles_failed_r1_0": int(quad_failed),
        "quadrangle_fail_rate": float(quad_failed / float(quad_checked)),
        "quadrangle_witness": quad_witness,
        "intercalates": int(intercalates),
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
    """
    Identify the right-identity symbol strictly from held-in 1-hop adaptation pairs `(g, h) -> table[g, h]`
    (without reading any held-out pairs or assuming `e == 0`). Verifies uniqueness and equality with 0.
    """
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
    rng = np.random.default_rng([20261127, 40900, g_tag, int(seed)])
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
# Zero-Shot Multi-Hop Word Suites (L in {3, 4, 6, 8}) & Counterfactual Planning
# =============================================================================

def eval_left_associated_words(table: np.ndarray, words: np.ndarray) -> np.ndarray:
    """
    Evaluate left-associated products `(((g_1 * g_2) * g_3) ... * g_L)`.
    For associative groups this equals the unambiguous product; for `quasigroup_24` it defines
    the exact left-associated sequential transport ground truth matching hop-by-hop chaining.
    """
    w = np.asarray(words, dtype=np.int64)
    _require(w.ndim == 2 and w.shape[1] >= 2, f"Bad word array shape: {w.shape}")
    cur = w[:, 0].copy()
    for k in range(1, w.shape[1]):
        cur = table[cur, w[:, k]]
    return cur


def make_multihop_word_suite(
    table: np.ndarray,
    group_name: str,
    seed: int,
    lengths: tuple[int, ...] = MULTIHOP_LENGTHS,
    n_words: int = MULTIHOP_N_WORDS,
) -> dict[int, dict]:
    """
    Deterministic seed-paired suite of strictly non-identity length-L words `g_k in {1, ..., N-1}`
    (so ZERO hop is a trivial identity multiplication!). Shared across all arms on the same `(group, seed)`.
    """
    N = table.shape[0]
    g_tag = sum(ord(c) for c in group_name)
    out: dict[int, dict] = {}
    for L in lengths:
        rng = np.random.default_rng([20261127, 40955, int(N), g_tag, int(seed), int(L)])
        words = rng.integers(1, N, size=(int(n_words), int(L)), dtype=np.int64)
        _require(bool(np.all(words >= 1) and np.all(words < N)), "Non-identity word invariant failed")
        targets = eval_left_associated_words(table, words)
        # Also record prefix products g_1 * ... * g_{L-1} (used for L-step internal state drift diagnostic)
        prefixes = eval_left_associated_words(table, words[:, :-1])
        # Deterministic derangement for exact distribution-matched batch permutation in mid-chain scramble control
        perm = np.arange(int(n_words), dtype=np.int64)
        rng_p = np.random.default_rng([20261127, 40977, int(N), g_tag, int(seed), int(L)])
        for _ in range(20):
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


def make_planning_spec(table: np.ndarray, group_name: str) -> dict:
    """
    Build the exact deterministic Cayley-graph counterfactual planning benchmark for `2T` or `S_4`:
      - Canonical 2-generator alphabet `{a, b}` verified to generate the full order-24 group with diameter 5.
      - Exact shortest directed word distance `d*(x, y) = d*(e, x^{-1} y)` for all `x, y in G`.
      - All `456` multi-hop queries `(x, y)` at exact shortest distances `d in {2, 3, 4}`.
      - Exact analytical random-plan chance baselines for BOTH:
          (a) depth-agnostic planning over all `62` candidate plans of length `l in {1..5}` (`chance = 0.0390`),
          (b) fixed-depth planning over the `2^d` candidate plans of length `d` (`d in {2, 3, 4}`).
    """
    _require(group_name in PLANNING_GENERATORS, f"Planning only defined for {list(PLANNING_GENERATORS)}, got {group_name}")
    N = table.shape[0]
    _require(N == 24, f"Expected N=24 for planning, got {N}")
    a, b = PLANNING_GENERATORS[group_name]

    dist = {0: 0}
    q = collections.deque([0])
    while q:
        u = q.popleft()
        for g in (a, b):
            v = int(table[u, g])
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    _require(len(dist) == N, f"Generators {(a, b)} do not generate {group_name}")
    diam = max(dist.values())
    _require(diam == PLANNING_MAX_LEN, f"Expected diameter {PLANNING_MAX_LEN} for {group_name}, got {diam}")

    hist = {int(d): int(sum(1 for dd in dist.values() if dd == d)) for d in range(diam + 1)}
    targets_by_d = {int(d): sorted(x for x, dd in dist.items() if dd == d) for d in PLANNING_DEPTHS}
    n_rel_234 = sum(len(v) for v in targets_by_d.values())
    _require(n_rel_234 == 19, f"Expected 19 relative targets at d in 2..4, got {n_rel_234}")

    # Enumerate all candidate generator words of lengths 1..diam (2+4+8+16+32 = 62)
    cand_words_by_len: dict[int, np.ndarray] = {}
    cand_rel_endpoint_by_len: dict[int, np.ndarray] = {}
    all_counts = collections.Counter()
    fixed_chance: dict[int, float] = {}
    total_words = 0

    for l in range(1, diam + 1):
        n_seq = 1 << l
        total_words += n_seq
        seqs = np.zeros((n_seq, l), dtype=np.int64)
        ends = np.zeros(n_seq, dtype=np.int64)
        cnt_l = collections.Counter()
        for m in range(n_seq):
            cur = 0
            for bit in range(l):
                sym = a if ((m >> bit) & 1) == 0 else b
                seqs[m, bit] = sym
                cur = int(table[cur, sym])
            ends[m] = cur
            cnt_l[cur] += 1
            all_counts[cur] += 1
        cand_words_by_len[l] = seqs
        cand_rel_endpoint_by_len[l] = ends
        if l in PLANNING_DEPTHS:
            fixed_chance[l] = float(np.mean([cnt_l[x] / float(n_seq) for x in targets_by_d[l]]))

    _require(total_words == 62, f"Expected 62 candidate plans for l=1..5, got {total_words}")
    # Verify every element AND its z-partner (for 2T) are reachable in l=1..5
    _require(len(all_counts) == N, "Not all elements reachable in l=1..5")

    da_chance_by_d: dict[int, float] = {}
    for d in PLANNING_DEPTHS:
        da_chance_by_d[d] = float(np.mean([all_counts[x] / float(total_words) for x in targets_by_d[d]]))
    # Query-weighted and depth-macro-averaged depth-agnostic chance across d in {2, 3, 4}
    all_rel_234 = [x for d in PLANNING_DEPTHS for x in targets_by_d[d]]
    da_chance_micro = float(np.mean([all_counts[x] / float(total_words) for x in all_rel_234]))
    da_chance_macro = float(np.mean([da_chance_by_d[d] for d in PLANNING_DEPTHS]))
    fixed_chance_macro = float(np.mean([fixed_chance[d] for d in PLANNING_DEPTHS]))

    # Build exact query tables (x, y, d) across all 24 starts
    queries_by_d: dict[int, np.ndarray] = {}
    for d in PLANNING_DEPTHS:
        qs = []
        for x in range(N):
            for rel_y in targets_by_d[d]:
                qs.append((x, int(table[x, rel_y])))
        queries_by_d[d] = np.asarray(qs, dtype=np.int64)

    return {
        "group": group_name,
        "generators": [int(a), int(b)],
        "diameter": int(diam),
        "distance_histogram": hist,
        "n_candidate_plans_da": int(total_words),
        "n_queries_by_d": {int(d): int(len(queries_by_d[d])) for d in PLANNING_DEPTHS},
        "n_queries_total_234": int(sum(len(queries_by_d[d]) for d in PLANNING_DEPTHS)),
        "da_chance_by_d": da_chance_by_d,
        "da_chance_micro": da_chance_micro,
        "da_chance_macro": da_chance_macro,
        "fixed_chance_by_d": fixed_chance,
        "fixed_chance_macro": fixed_chance_macro,
        "cand_words_by_len": cand_words_by_len,
        "cand_rel_endpoint_by_len": cand_rel_endpoint_by_len,
        "queries_by_d": queries_by_d,
    }


def make_shared_codebook(seed: int, n_classes: int, unit_norm_scale: float = 0.8) -> np.ndarray:
    real_dim = int(n_classes)
    _require(real_dim % 4 == 0, f"n_classes must be divisible by 4, got {n_classes}")
    rng = np.random.default_rng([20261127, 40927, int(n_classes), int(seed)])
    A = rng.standard_normal((real_dim, n_classes))
    Q, _ = np.linalg.qr(A)
    scale = np.sqrt(real_dim / 4.0) * float(unit_norm_scale)
    codes = (Q.T * scale).astype(np.float64)
    G = codes @ codes.T
    _require(float(np.max(np.abs(G - (scale ** 2) * np.eye(n_classes)))) < 1e-11, "Codebook orthogonality failed")
    return np.ascontiguousarray(codes)


def file_sha256(path: str | Path) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


if __name__ == "__main__":
    import json
    import time

    t0 = time.time()
    T2t, m2t = make_2t_table()
    Ts4, ms4 = make_s4_table()
    Tq24, mq24 = make_quasigroup24_table()
    Tep, mep = make_e_plus_table()
    Tem, mem = make_e_minus_table()
    for name, meta in [("2T", m2t), ("S_4", ms4), ("quasigroup_24", mq24), ("E_plus", mep), ("E_minus", mem)]:
        print(f"=== {name} ==="); print(json.dumps(meta, indent=2))
    for gname, tab in [("2T", T2t), ("S_4", Ts4)]:
        ps = make_planning_spec(tab, gname)
        print(
            f"PLAN {gname:3s}: gens={ps['generators']} diam={ps['diameter']} "
            f"n_q={ps['n_queries_total_234']} ({ps['n_queries_by_d']}) "
            f"da_chance_macro={ps['da_chance_macro']:.4f} da_chance_micro={ps['da_chance_micro']:.4f} "
            f"fixed_chance_macro={ps['fixed_chance_macro']:.4f}"
        )
    for gname, tab in [("2T", T2t), ("S_4", Ts4), ("quasigroup_24", Tq24), ("E_plus", Tep), ("E_minus", Tem)]:
        sp = make_task_split(tab, gname, 101)
        lb = latin_square_baseline(tab, sp["mask"])
        ws = make_multihop_word_suite(tab, gname, 101)
        print(
            f"TASK {gname:13s}: tr={len(sp['train_pairs'])} ho={len(sp['heldout_pairs'])} "
            f"id={sp['identity_from_heldin']} forced={lb['latin_forced_acc']:.4f} unif={lb['latin_uniform_cand_acc']:.4f} "
            f"words={[len(ws[L]['words']) for L in MULTIHOP_LENGTHS]}"
        )
    print(f"ALL d409 ALGEBRAIC TASKS, SPLITS, MULTI-HOP SUITES & PLANNING SPECS VERIFIED in {time.time()-t0:.2f}s!")
