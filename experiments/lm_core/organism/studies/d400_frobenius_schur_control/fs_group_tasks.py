"""
Part 2: Frobenius-Schur Group-Family Falsifier (`frobenius_schur_control/`)
Exact Cayley tables, algebraic & Frobenius-Schur verification, central-quotient cosets,
strictly balanced stratified split generators (witnessed AND 1-orientation-only),
Latin-square baselines, BinaryRewardOracle, and shared orthonormal R^32 codebooks
for matched-order group pairs:
  - Order 12 (N=12, Z={e, r^3}, G/Z ~= D3):
      * Dic3 (dicyclic order 12, FS = -1, embeds faithfully in SU(2))
      * D6   (dihedral order 12, FS = +1, NO faithful SU(2) embedding)
      * random_12 (balanced 12x12 leak detector, chance = 1/12)
  - Order 16 (N=16, Z={e, r^4}, G/Z ~= D4):
      * Q16  (generalized quaternion Dic4 order 16, FS = -1, embeds faithfully in SU(2))
      * D8   (dihedral order 16, FS = +1, NO faithful SU(2) embedding)
      * random_16 (balanced 16x16 leak detector, chance = 1/16)

Strictly isolated inside `/Users/parzival/workspace/foundation-scratch/frobenius_schur_control/`.
"""
from __future__ import annotations

import hashlib
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix


# =============================================================================
# Exact Group Cayley Tables & Algebraic Verification
# =============================================================================

def _make_dic_table(n: int) -> np.ndarray:
    """Dic_n of order 4n: <r, s | r^{2n}=1, s^2=r^n, s r s^{-1} = r^{-1}>, encoded f*(2n) + k."""
    m = 2 * n
    N = 2 * m
    T = np.zeros((N, N), dtype=np.int64)
    for a in range(N):
        f1, k1 = a // m, a % m
        for b in range(N):
            f2, k2 = b // m, b % m
            f = f1 ^ f2
            k = ((n if (f1 == 1 and f2 == 1) else 0) + (-k1 if f2 == 1 else k1) + k2) % m
            T[a, b] = f * m + k
    return T


def _make_dih_table(m: int) -> np.ndarray:
    """D_m of order 2m: <r, s | r^m=1, s^2=1, s r s^{-1} = r^{-1}>, encoded f*m + k."""
    N = 2 * m
    T = np.zeros((N, N), dtype=np.int64)
    for a in range(N):
        f1, k1 = a // m, a % m
        for b in range(N):
            f2, k2 = b // m, b % m
            f = f1 ^ f2
            k = ((-k1 if f2 == 1 else k1) + k2) % m
            T[a, b] = f * m + k
    return T


def _verify_su2_embedding_dic(T: np.ndarray, n: int) -> None:
    """Numerically verify exact faithful SU(2) quaternion embedding of Dic_n."""
    m = 2 * n
    N = 2 * m
    theta = np.pi / float(n)

    def qmul(p, q):
        return np.array([
            p[0] * q[0] - p[1] * q[1] - p[2] * q[2] - p[3] * q[3],
            p[0] * q[1] + p[1] * q[0] + p[2] * q[3] - p[3] * q[2],
            p[0] * q[2] - p[1] * q[3] + p[2] * q[0] + p[3] * q[1],
            p[0] * q[3] + p[1] * q[2] - p[2] * q[1] + p[3] * q[0],
        ], dtype=np.float64)

    r_q = np.array([np.cos(theta), np.sin(theta), 0.0, 0.0], dtype=np.float64)
    s_q = np.array([0.0, 0.0, 1.0, 0.0], dtype=np.float64)
    emb = np.zeros((N, 4), dtype=np.float64)
    for a in range(N):
        f, k = a // m, a % m
        rk = np.array([np.cos(k * theta), np.sin(k * theta), 0.0, 0.0], dtype=np.float64)
        emb[a] = qmul(s_q, rk) if f == 1 else rk
    # Faithfulness: all N quaternions distinct & unit norm
    assert np.allclose(np.linalg.norm(emb, axis=-1), 1.0, atol=1e-12)
    for a in range(N):
        for b in range(a + 1, N):
            assert np.linalg.norm(emb[a] - emb[b]) > 1e-6
    # Homomorphism: emb[a] * emb[b] == emb[T[a, b]]
    for a in range(N):
        for b in range(N):
            prod = qmul(emb[a], emb[b])
            assert np.linalg.norm(prod - emb[T[a, b]]) < 1e-12


def verify_group_properties(
    T: np.ndarray,
    expected_n: int,
    expected_z: int,
    expected_order2: int,
    expected_nc_ord: int,
    expected_z_anti_ord: int,
    expected_fs: float,
) -> dict:
    """Full algebraic verification: Latin square, identity, associativity, center, commutators, FS indicator."""
    N = T.shape[0]
    assert T.shape == (expected_n, expected_n)
    assert np.all(T[0, :] == np.arange(N)) and np.all(T[:, 0] == np.arange(N))
    for i in range(N):
        assert set(T[i, :].tolist()) == set(range(N))
        assert set(T[:, i].tolist()) == set(range(N))
    for a in range(N):
        for b in range(N):
            for c in range(N):
                assert T[T[a, b], c] == T[a, T[b, c]]

    inv = np.array([int(np.where(T[g] == 0)[0][0]) for g in range(N)], dtype=np.int64)
    center = [z for z in range(N) if np.all(T[z, :] == T[:, z])]
    assert center == [0, expected_z], f"Expected center [0, {expected_z}], got {center}"
    assert T[expected_z, expected_z] == 0

    order2 = [g for g in range(1, N) if T[g, g] == 0]
    assert len(order2) == expected_order2, f"Expected {expected_order2} ord2, got {len(order2)}"

    nc_ord = int(np.sum(T != T.T))
    assert nc_ord == expected_nc_ord, f"Expected {expected_nc_ord} nc_ord, got {nc_ord}"

    z_anti_ord = int(np.sum((T != T.T) & (T == T[expected_z, T.T])))
    assert z_anti_ord == expected_z_anti_ord, f"Expected {expected_z_anti_ord} z_anti_ord, got {z_anti_ord}"

    comms = sorted({int(T[T[a, b], inv[T[b, a]]]) for a in range(N) for b in range(N)})

    # Faithful 2D irrep character chi(r^k) = 2 cos(2*pi*k/m), chi(s r^k) = 0 -> exact FS = mean_g chi(g^2)
    m = N // 2
    chi = np.zeros(N, dtype=np.float64)
    for k in range(m):
        chi[k] = 2.0 * np.cos(2.0 * np.pi * k / float(m))
    fs_val = float(np.mean([chi[int(T[g, g])] for g in range(N)]))
    assert abs(fs_val - expected_fs) < 1e-12, f"Expected FS={expected_fs}, got {fs_val}"

    return {
        "order": N,
        "center": center,
        "z_idx": expected_z,
        "n_order2": len(order2),
        "nc_ord": nc_ord,
        "nc_unord": nc_ord // 2,
        "z_anti_ord": z_anti_ord,
        "z_anti_unord": z_anti_ord // 2,
        "commutator_subgroup": comms,
        "frobenius_schur_indicator": round(fs_val, 6),
    }


def make_dic3_table() -> np.ndarray:
    T = _make_dic_table(3)
    verify_group_properties(T, expected_n=12, expected_z=3, expected_order2=1,
                            expected_nc_ord=72, expected_z_anti_ord=0, expected_fs=-1.0)
    _verify_su2_embedding_dic(T, 3)
    return T


def make_d6_table() -> np.ndarray:
    T = _make_dih_table(6)
    verify_group_properties(T, expected_n=12, expected_z=3, expected_order2=7,
                            expected_nc_ord=72, expected_z_anti_ord=0, expected_fs=+1.0)
    return T


def make_q16_table() -> np.ndarray:
    T = _make_dic_table(4)
    verify_group_properties(T, expected_n=16, expected_z=4, expected_order2=1,
                            expected_nc_ord=144, expected_z_anti_ord=48, expected_fs=-1.0)
    _verify_su2_embedding_dic(T, 4)
    return T


def make_d8_table() -> np.ndarray:
    T = _make_dih_table(8)
    verify_group_properties(T, expected_n=16, expected_z=4, expected_order2=9,
                            expected_nc_ord=144, expected_z_anti_ord=48, expected_fs=+1.0)
    return T


def make_random_table(n: int, seed: int, split_idx: int = 0) -> np.ndarray:
    """Balanced n x n random table (exact n occurrences of each class 0..n-1) -- leak detector."""
    rng = np.random.default_rng([20261126, 77703, int(n), int(seed), int(split_idx)])
    vals = np.repeat(np.arange(n, dtype=np.int64), n)
    rng.shuffle(vals)
    return vals.reshape(n, n)


def group_z_idx(group_name: str) -> int | None:
    if group_name in ("Dic3", "D6"):
        return 3
    if group_name in ("Q16", "D8"):
        return 4
    return None


def central_quotient_coset_id(group_name: str, y: np.ndarray) -> np.ndarray | None:
    """
    Exact central-quotient coset G / Z(G) where each coset is {y, z*y}:
      - Dic3, D6 (N=12, Z={0,3}, G/Z ~= D3): (y // 6) * 3 + (y % 3) in 0..5
      - Q16,  D8 (N=16, Z={0,4}, G/Z ~= D4): (y // 8) * 4 + (y % 4) in 0..7
    """
    y_arr = np.asarray(y, dtype=np.int64)
    if group_name in ("Dic3", "D6"):
        return (y_arr // 6) * 3 + (y_arr % 3)
    if group_name in ("Q16", "D8"):
        return (y_arr // 8) * 4 + (y_arr % 4)
    return None


def verify_quotient_homomorphism(group_name: str, T: np.ndarray) -> None:
    """Verify G -> G/Z(G) is an exact 2-to-1 group homomorphism with fibers {y, z*y}."""
    z = group_z_idx(group_name)
    assert z is not None
    N = T.shape[0]
    c = central_quotient_coset_id(group_name, np.arange(N))
    assert len(set(c.tolist())) == N // 2
    for y in range(N):
        assert c[y] == c[int(T[z, y])]
    # Check well-definedness on quotient
    qmap = {}
    for a in range(N):
        for b in range(N):
            key = (int(c[a]), int(c[b]))
            val = int(c[int(T[a, b])])
            if key in qmap:
                assert qmap[key] == val
            else:
                qmap[key] = val


def encode_mask_hex(mask: np.ndarray) -> str:
    """Lossless exact bit-for-bit hex encoding of an N x N boolean mask."""
    flat = np.asarray(mask, dtype=bool).reshape(-1)
    val = 0
    for i, bit in enumerate(flat):
        if bit:
            val |= (1 << i)
    width = (len(flat) + 3) // 4
    return f"{val:0{width}x}"


def decode_mask_hex(hex_str: str, n: int) -> np.ndarray:
    val = int(hex_str, 16)
    flat = np.array([(val >> i) & 1 for i in range(n * n)], dtype=bool)
    return flat.reshape(n, n)


# =============================================================================
# Exact HiGHS MILP Balanced Split Solver (Row/Col/Class Balanced, 0 Both-Orient NC)
# =============================================================================

def _solve_balanced_split_milp(
    table: np.ndarray,
    rng: np.random.Generator,
    k_per_row: int,
    exact_rev_nc: int | None,
    exact_z_anti: int | None = None,
    z_idx: int | None = None,
    exact_cxc: int | None = None,
    used_masks: list[np.ndarray] | None = None,
) -> np.ndarray:
    """
    Construct an EXACT balanced N x N boolean mask `held` via HiGHS MILP:
      - Every row g1 has exactly `k_per_row` held-out entries
      - Every col g2 has exactly `k_per_row` held-out entries
      - Every output class y in 0..N-1 has exactly `k_per_row` held-out entries
      - NEVER holds out both (g, h) and (h, g) for any non-commuting pair
      - Exact `rev_nc`, `z_anti`, and `center_x_center` counts when specified
      - Guaranteed distinct from any mask in `used_masks` via exact no-good cuts
      - Randomized Gaussian objective seeded deterministically from `rng` for full mask diversity.
    """
    N = table.shape[0]
    nv = N * N
    total_held = N * k_per_row
    noncomm = (table != table.T)
    z_anti_mask = (noncomm & (table == table[z_idx, table.T])) if z_idx is not None else np.zeros((N, N), dtype=bool)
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
        nc_cells = []
        for a in range(N):
            for b in range(a + 1, N):
                if noncomm[a, b]:
                    add_con([a * N + b, b * N + a], 0, 1)
                    nc_cells.extend([a * N + b, b * N + a])
        add_con(nc_cells, exact_rev_nc, exact_rev_nc)

    if exact_z_anti is not None and z_idx is not None:
        za_cells = [r * N + c for r in range(N) for c in range(N) if z_anti_mask[r, c]]
        add_con(za_cells, exact_z_anti, exact_z_anti)

    if exact_cxc is not None and z_idx is not None:
        cxc_cells = [r * N + c for r in (0, z_idx) for c in (0, z_idx)]
        add_con(cxc_cells, exact_cxc, exact_cxc)

    if used_masks:
        for prev in used_masks:
            prev_idxs = [int(i) for i in np.flatnonzero(prev.reshape(nv))]
            add_con(prev_idxs, 0, total_held - 1)

    A = csc_matrix((data, (rows, cols)), shape=(r_idx, nv))
    c_obj = rng.standard_normal(nv)
    res = milp(
        c=c_obj,
        integrality=np.ones(nv, dtype=np.int64),
        bounds=Bounds(0.0, 1.0),
        constraints=LinearConstraint(A, lb, ub),
    )
    if not res.success:
        raise RuntimeError(
            f"MILP failed to find balanced split: N={N}, k={k_per_row}, nc={exact_rev_nc}, za={exact_z_anti}, cxc={exact_cxc} ({res.message})"
        )
    held = np.round(res.x).astype(bool).reshape(N, N)

    # Strict mathematical invariant assertions
    assert int(np.sum(held)) == total_held
    assert np.all(np.sum(held, axis=1) == k_per_row)
    assert np.all(np.sum(held, axis=0) == k_per_row)
    for y in range(N):
        assert int(np.sum(held & (table == y))) == k_per_row
    if exact_rev_nc is not None:
        assert not np.any(held & held.T & noncomm)
        assert int(np.sum(held & noncomm)) == exact_rev_nc
    if exact_z_anti is not None:
        assert int(np.sum(held & z_anti_mask)) == exact_z_anti
    if exact_cxc is not None:
        got_cxc = sum(1 for r in center for c in center if held[r, c])
        assert got_cxc == exact_cxc
    return held


def _pack_split(table: np.ndarray, group_name: str, mask: np.ndarray, split_idx: int, split_type: str) -> dict:
    N = table.shape[0]
    z = group_z_idx(group_name)
    noncomm = (table != table.T)
    z_anti_mask = (noncomm & (table == table[z, table.T])) if z is not None else np.zeros((N, N), dtype=bool)
    center = {0, z} if z is not None else set()

    tr = np.argwhere(~mask).astype(np.int64)
    ho = np.argwhere(mask).astype(np.int64)
    rev_nc = np.array([bool(noncomm[r, c] and (not mask[c, r])) for r, c in ho], dtype=bool)
    rev_za = np.array([bool(z_anti_mask[r, c] and (not mask[c, r])) for r, c in ho], dtype=bool)
    cxc = int(sum(1 for r, c in ho if (int(r) in center and int(c) in center)))
    return {
        "split_idx": int(split_idx),
        "split_type": str(split_type),
        "group_order": int(N),
        "mask": mask,
        "mask_hex": encode_mask_hex(mask),
        "train_pairs": tr,
        "heldout_pairs": ho,
        "heldout_is_rev_noncomm": rev_nc,
        "heldout_is_rev_z_anti": rev_za,
        "n_rev_noncomm": int(np.sum(rev_nc)),
        "n_rev_z_anti": int(np.sum(rev_za)),
        "center_x_center_held": cxc,
    }


def make_order12_splits(
    table: np.ndarray,
    group_name: str,
    seed: int,
    n_witnessed: int = 1,
    n_one_orient: int = 1,
) -> list[dict]:
    """
    Order 12 (Dic3, D6) strictly balanced splits (row=col=class=k; even k required by Hall-Paige theorem
    for Dic3 whose Sylow 2-subgroup Z_4 is cyclic!):
      - `witnessed`:  k=4 (48 held-out = 33.3%, 96 train = 66.7%),
                      exact 24/36 unordered NC pairs held out (12 NC pairs witnessed in BOTH orientations in train),
                      exact 2/4 center x center held out.
      - `1-orient`:   k=6 (72 held-out = 50.0%, 72 train = 50.0%),
                      exact 36/36 ALL unordered NC pairs held out in 1 orientation (0 two-orientation NC witnesses!),
                      exact 4/4 center x center held out.
    """
    assert group_name in ("Dic3", "D6")
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261126, 42412, g_tag, int(seed)])
    used: list[np.ndarray] = []
    splits = []
    idx = 0
    for _ in range(n_witnessed):
        m = _solve_balanced_split_milp(
            table, rng, k_per_row=4, exact_rev_nc=24, exact_z_anti=None, z_idx=3, exact_cxc=2, used_masks=used,
        )
        used.append(m)
        splits.append(_pack_split(table, group_name, m, idx, "witnessed"))
        idx += 1
    for _ in range(n_one_orient):
        m = _solve_balanced_split_milp(
            table, rng, k_per_row=6, exact_rev_nc=36, exact_z_anti=None, z_idx=3, exact_cxc=4, used_masks=used,
        )
        used.append(m)
        splits.append(_pack_split(table, group_name, m, idx, "1-orient"))
        idx += 1
    return splits


def make_order16_splits(
    table: np.ndarray,
    group_name: str,
    seed: int,
    n_witnessed: int = 1,
    n_one_orient: int = 1,
) -> list[dict]:
    """
    Order 16 (Q16, D8) strictly balanced splits (row=col=class=k):
      - `witnessed`:  k=4 (64 held-out = 25.0%, 192 train = 75.0%),
                      exact 40/72 NC pairs held out (exact 12/24 z-anti + 28/48 other NC;
                      32 NC pairs incl. 12 z-anti witnessed in BOTH orientations in train!),
                      exact 2/4 center x center held out.
      - `1-orient`:   k=7 (112 held-out = 43.75%, 144 train = 56.25%),
                      exact 72/72 ALL unordered NC pairs held out in 1 orientation
                      (exact 24/24 ALL z-anti pairs + 48/48 other NC; 0 two-orientation NC witnesses!),
                      exact 4/4 center x center held out.
    """
    assert group_name in ("Q16", "D8")
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261126, 42416, g_tag, int(seed)])
    used: list[np.ndarray] = []
    splits = []
    idx = 0
    for _ in range(n_witnessed):
        m = _solve_balanced_split_milp(
            table, rng, k_per_row=4, exact_rev_nc=40, exact_z_anti=12, z_idx=4, exact_cxc=2, used_masks=used,
        )
        used.append(m)
        splits.append(_pack_split(table, group_name, m, idx, "witnessed"))
        idx += 1
    for _ in range(n_one_orient):
        m = _solve_balanced_split_milp(
            table, rng, k_per_row=7, exact_rev_nc=72, exact_z_anti=24, z_idx=4, exact_cxc=4, used_masks=used,
        )
        used.append(m)
        splits.append(_pack_split(table, group_name, m, idx, "1-orient"))
        idx += 1
    return splits


def make_random_table_splits(n: int, seed: int, n_splits: int = 1) -> list[tuple[np.ndarray, dict]]:
    """Balanced random table leak-detector splits matching witnessed held-out k (N=12: k=4; N=16: k=4)."""
    assert n in (12, 16)
    k = 4
    out = []
    for idx in range(n_splits):
        tab = make_random_table(n, seed, split_idx=idx)
        rng = np.random.default_rng([20261126, 62416, int(n), int(seed), int(idx)])
        m = _solve_balanced_split_milp(tab, rng, k_per_row=k, exact_rev_nc=None, used_masks=None)
        out.append((tab, _pack_split(tab, f"random_{n}", m, idx, f"random_{n}")))
    return out


def latin_square_baseline(table: np.ndarray, mask: np.ndarray) -> dict:
    """
    Deterministic iterative Latin-square constraint propagation (naked singles) on held-out mask.
    Returns forced-unique fraction and uniform-candidate expected accuracy.
    """
    N = table.shape[0]
    known = np.where(mask, -1, table).copy()
    cands = {}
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


class BinaryRewardOracle:
    """Strict binary reward oracle: learners NEVER see ground-truth table[g1, g2]."""

    def __init__(self, table: np.ndarray):
        self._table = np.asarray(table, dtype=np.int64).copy()
        self.n_queries = 0

    def query_batch(self, g1_idx, g2_idx, chosen) -> np.ndarray:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        ch = np.asarray(chosen, dtype=np.int64)
        self.n_queries += len(ch)
        return (ch == self._table[g1, g2]).astype(np.int64)

    def evaluate_accuracy(self, g1_idx, g2_idx, preds) -> tuple[float, int, int]:
        targets = self._table[np.asarray(g1_idx, dtype=np.int64), np.asarray(g2_idx, dtype=np.int64)]
        c = int(np.sum(np.asarray(preds, dtype=np.int64) == targets))
        n = int(len(targets))
        return (c / n if n > 0 else 0.0), c, n


def make_shared_codebook(seed: int, n_classes: int, real_dim: int = 32, unit_norm_scale: float = 0.8) -> np.ndarray:
    """Generate `n_classes` exact mutually orthogonal codewords in R^32, shared bit-for-bit across all arms."""
    assert real_dim >= n_classes and real_dim % 4 == 0
    rng = np.random.default_rng([20261126, 27185, int(n_classes), int(seed)])
    A = rng.standard_normal((real_dim, n_classes))
    Q, _ = np.linalg.qr(A)
    scale = np.sqrt(real_dim / 4.0) * float(unit_norm_scale)
    codes = (Q.T * scale).astype(np.float64)
    G = codes @ codes.T
    expected = (scale ** 2) * np.eye(n_classes)
    assert np.max(np.abs(G - expected)) < 1e-11
    return np.ascontiguousarray(codes)


def file_sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()
