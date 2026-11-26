"""
Living Mind Physics Experiment 1: Rank-Matched Lie-Group Control (`nonabelian_rank_control/`)
Group Composition Tasks (Q8, D4, Abelian Z4xZ2, Random 8x8),
Strictly Stratified Balanced Splits (exact 8-pair and 12-pair strata with explicit
center_x_center_held assertion and exact 64-bit mask encoding),
Strict BinaryRewardOracle, and Shared Orthonormal R^32 Codebook.

Strictly isolated inside `/Users/parzival/workspace/foundation-scratch/nonabelian_rank_control/`.
Zero target leakage: learners only receive (g1_idx, g2_idx) and binary reward in {0, 1}.
"""
from __future__ import annotations

import hashlib
import numpy as np


# =============================================================================
# Exact Order-8 Group Cayley Tables: Q8, D4, and Abelian Z4 x Z2
# =============================================================================

Q8_NAMES = ("+1", "-1", "+i", "-i", "+j", "-j", "+k", "-k")
_Q8_QUATS = np.array(
    [
        [ 1,  0,  0,  0],  # 0: +1
        [-1,  0,  0,  0],  # 1: -1
        [ 0,  1,  0,  0],  # 2: +i
        [ 0, -1,  0,  0],  # 3: -i
        [ 0,  0,  1,  0],  # 4: +j
        [ 0,  0, -1,  0],  # 5: -j
        [ 0,  0,  0,  1],  # 6: +k
        [ 0,  0,  0, -1],  # 7: -k
    ],
    dtype=np.int64,
)


def _qmul_int(p: np.ndarray, q: np.ndarray) -> np.ndarray:
    return np.array(
        [
            p[0] * q[0] - p[1] * q[1] - p[2] * q[2] - p[3] * q[3],
            p[0] * q[1] + p[1] * q[0] + p[2] * q[3] - p[3] * q[2],
            p[0] * q[2] - p[1] * q[3] + p[2] * q[0] + p[3] * q[1],
            p[0] * q[3] + p[1] * q[2] - p[2] * q[1] + p[3] * q[0],
        ],
        dtype=np.int64,
    )


def verify_group_table(T: np.ndarray, expected_noncomm: int, expected_order2: int) -> None:
    """Algebraically verify Latin square, associativity, identity=0, non-commuting count, order-2 count."""
    n = T.shape[0]
    assert T.shape == (n, n)
    assert np.all(T[0, :] == np.arange(n))
    assert np.all(T[:, 0] == np.arange(n))
    for i in range(n):
        assert set(T[i, :].tolist()) == set(range(n))
        assert set(T[:, i].tolist()) == set(range(n))
    for a in range(n):
        for b in range(n):
            for c in range(n):
                assert T[T[a, b], c] == T[a, T[b, c]]
    noncomm = int(np.sum(T != T.T))
    assert noncomm == expected_noncomm, f"Expected {expected_noncomm} non-commuting pairs, got {noncomm}"
    order2 = int(np.sum([(T[g, g] == 0 and g != 0) for g in range(n)]))
    assert order2 == expected_order2, f"Expected {expected_order2} elements of order 2, got {order2}"


def make_q8_table() -> np.ndarray:
    """Return exact 8x8 Cayley table T[g1, g2] = g1 * g2 for Q8. Center Z(Q8) = {0, 1} (+1, -1)."""
    lookup = {tuple(row.tolist()): idx for idx, row in enumerate(_Q8_QUATS)}
    T = np.zeros((8, 8), dtype=np.int64)
    for a in range(8):
        for b in range(8):
            T[a, b] = lookup[tuple(_qmul_int(_Q8_QUATS[a], _Q8_QUATS[b]).tolist())]
    verify_group_table(T, expected_noncomm=24, expected_order2=1)
    return T


D4_NAMES = ("e", "r", "r2", "r3", "s", "sr", "sr2", "sr3")


def make_d4_table() -> np.ndarray:
    """
    Return exact 8x8 Cayley table T[g1, g2] = g1 * g2 for D4 (order 8).
    Elements encoded as 4*f + k = s^f r^k, with r*s = s*r^3.
    Center Z(D4) = {e, r2} = {0, 2}.
    """
    T = np.zeros((8, 8), dtype=np.int64)
    for a in range(8):
        f1, k1 = a // 4, a % 4
        for b in range(8):
            f2, k2 = b // 4, b % 4
            f = f1 ^ f2
            k = ((-k1 if f2 == 1 else k1) + k2) % 4
            T[a, b] = 4 * f + k
    verify_group_table(T, expected_noncomm=24, expected_order2=5)
    return T


Z4XZ2_NAMES = ("(0,0)", "(0,1)", "(1,0)", "(1,1)", "(2,0)", "(2,1)", "(3,0)", "(3,1)")


def make_z4xz2_table() -> np.ndarray:
    """
    Return exact 8x8 Cayley table for the Abelian control group Z4 x Z2 (order 8).
    Elements encoded as 2*a + b with a in {0,1,2,3}, b in {0,1}.
    Non-commuting pairs = 0; elements of order 2 = 3 ((0,1), (2,0), (2,1)).
    """
    T = np.zeros((8, 8), dtype=np.int64)
    for x in range(8):
        a1, b1 = x // 2, x % 2
        for y in range(8):
            a2, b2 = y // 2, y % 2
            T[x, y] = 2 * ((a1 + a2) % 4) + ((b1 + b2) % 2)
    verify_group_table(T, expected_noncomm=0, expected_order2=3)
    return T


def make_random_table(seed: int, split_idx: int = 0) -> np.ndarray:
    """
    Balanced 8x8 random table (exact 8 occurrences of each class 0..7) -- leak detector.
    No algebraic group structure; any genuine learner must score near 1/8 = 0.125 held-out.
    """
    rng = np.random.default_rng([20261125, 77702, int(seed), int(split_idx)])
    vals = np.repeat(np.arange(8, dtype=np.int64), 8)
    rng.shuffle(vals)
    return vals.reshape(8, 8)


def group_center_indices(table: np.ndarray) -> list[int]:
    """Return all elements z such that z*g == g*z for all g."""
    n = table.shape[0]
    return [z for z in range(n) if np.all(table[z, :] == table[:, z])]


def group_nonidentity_central_idx(group_name: str) -> int | None:
    """Return the unique non-identity central element z in Z(G) \\ {e} for Q8 (-1 -> 1) and D4 (r2 -> 2)."""
    if group_name == "Q8":
        return 1
    if group_name == "D4":
        return 2
    return None


def quotient_coset_id(group_name: str, y: np.ndarray) -> np.ndarray | None:
    """
    Map group elements y to their commutator-quotient G / [G, G] = G / Z(G) coset (0..3)
    for Q8 and D4. Returns None for Abelian Z4xZ2 or random_table.
      - Q8: Z(Q8) = {0, 1} (+1, -1) -> coset = y // 2
            (0: {+1,-1}, 1: {+i,-i}, 2: {+j,-j}, 3: {+k,-k})
      - D4: Z(D4) = {0, 2} (e, r2)  -> coset = (y // 4) * 2 + (y % 2)
            (0: {e,r2}, 1: {r,r3}, 2: {s,sr2}, 3: {sr,sr3})
    """
    y_arr = np.asarray(y, dtype=np.int64)
    if group_name == "Q8":
        return y_arr // 2
    if group_name == "D4":
        return (y_arr // 4) * 2 + (y_arr % 2)
    return None


def encode_mask_uint64(mask: np.ndarray) -> int:
    """Lossless exact 64-bit integer encoding of an 8x8 boolean mask for bit-for-bit verification."""
    flat = np.asarray(mask, dtype=bool).reshape(64)
    val = 0
    for i, bit in enumerate(flat):
        if bit:
            val |= (1 << i)
    return int(val)


def decode_mask_uint64(val: int) -> np.ndarray:
    """Inverse of encode_mask_uint64: returns exact (8, 8) boolean array."""
    flat = np.array([(int(val) >> i) & 1 for i in range(64)], dtype=bool)
    return flat.reshape(8, 8)


# =============================================================================
# Strictly Stratified Balanced 48/16 Split Generator
# =============================================================================

def _find_one_balanced_split(
    table: np.ndarray,
    rng: np.random.Generator,
    exact_rev_noncomm: int | None = None,
    enforce_class_balance: bool = True,
    used_masks: set[bytes] | None = None,
) -> np.ndarray:
    """
    Construct a boolean mask `held[8, 8]` with exactly 16 True entries (48 train, 16 held-out):
      - Every row g1 has exactly 2 held-out entries (6 train)
      - Every col g2 has exactly 2 held-out entries (6 train)
      - If enforce_class_balance: every output class y in 0..7 has exactly 2 held-out entries
      - NEVER holds out both (g1, g2) and (g2, g1) for any non-commuting pair
      - If exact_rev_noncomm is not None: guarantees EXACTLY `exact_rev_noncomm` held-out
        non-commuting pairs (exact 8-pair or exact 12-pair stratum!).
    """
    noncomm_mask = (table != table.T)
    nc_unordered = [(a, b) for a in range(8) for b in range(a + 1, 8) if noncomm_mask[a, b]]

    for _attempt in range(8000):
        held = np.zeros((8, 8), dtype=bool)
        row_cnt = np.zeros(8, dtype=np.int64)
        col_cnt = np.zeros(8, dtype=np.int64)
        cls_cnt = np.zeros(8, dtype=np.int64)
        nc_cnt = 0

        if exact_rev_noncomm is not None and exact_rev_noncomm > 0:
            order = list(nc_unordered)
            rng.shuffle(order)
            for a, b in order:
                if nc_cnt >= exact_rev_noncomm:
                    break
                orient = (a, b) if rng.random() < 0.5 else (b, a)
                for r, c in (orient, (orient[1], orient[0])):
                    y = int(table[r, c])
                    if row_cnt[r] < 2 and col_cnt[c] < 2 and (not enforce_class_balance or cls_cnt[y] < 2):
                        held[r, c] = True
                        row_cnt[r] += 1
                        col_cnt[c] += 1
                        cls_cnt[y] += 1
                        nc_cnt += 1
                        break
            if nc_cnt != exact_rev_noncomm:
                continue

        def backtrack(r: int, cur_nc: int) -> bool:
            if r == 8:
                if int(np.sum(held)) != 16:
                    return False
                if enforce_class_balance and not np.all(cls_cnt == 2):
                    return False
                if exact_rev_noncomm is not None and cur_nc != exact_rev_noncomm:
                    return False
                if used_masks is not None and held.tobytes() in used_masks:
                    return False
                return True
            need = 2 - int(row_cnt[r])
            if need == 0:
                return backtrack(r + 1, cur_nc)
            cands = []
            for c in range(8):
                if held[r, c] or col_cnt[c] >= 2:
                    continue
                is_nc = bool(noncomm_mask[r, c])
                if is_nc:
                    if held[c, r]:
                        continue
                    if exact_rev_noncomm is not None and cur_nc >= exact_rev_noncomm:
                        continue
                y = int(table[r, c])
                if enforce_class_balance and cls_cnt[y] >= 2:
                    continue
                cands.append(c)
            if len(cands) < need:
                return False
            rng.shuffle(cands)
            if need == 1:
                for c in cands:
                    is_nc = bool(noncomm_mask[r, c])
                    y = int(table[r, c])
                    held[r, c] = True
                    row_cnt[r] += 1
                    col_cnt[c] += 1
                    cls_cnt[y] += 1
                    if backtrack(r + 1, cur_nc + (1 if is_nc else 0)):
                        return True
                    held[r, c] = False
                    row_cnt[r] -= 1
                    col_cnt[c] -= 1
                    cls_cnt[y] -= 1
                return False
            else:  # need == 2
                for i in range(len(cands)):
                    c1 = cands[i]
                    nc1 = 1 if noncomm_mask[r, c1] else 0
                    y1 = int(table[r, c1])
                    held[r, c1] = True
                    row_cnt[r] += 1
                    col_cnt[c1] += 1
                    cls_cnt[y1] += 1
                    for j in range(i + 1, len(cands)):
                        c2 = cands[j]
                        nc2 = 1 if noncomm_mask[r, c2] else 0
                        if exact_rev_noncomm is not None and (cur_nc + nc1 + nc2) > exact_rev_noncomm:
                            continue
                        y2 = int(table[r, c2])
                        if enforce_class_balance and cls_cnt[y2] >= 2:
                            continue
                        held[r, c2] = True
                        row_cnt[r] += 1
                        col_cnt[c2] += 1
                        cls_cnt[y2] += 1
                        if backtrack(r + 1, cur_nc + nc1 + nc2):
                            return True
                        held[r, c2] = False
                        row_cnt[r] -= 1
                        col_cnt[c2] -= 1
                        cls_cnt[y2] -= 1
                    held[r, c1] = False
                    row_cnt[r] -= 1
                    col_cnt[c1] -= 1
                    cls_cnt[y1] -= 1
                return False

        if backtrack(0, nc_cnt):
            assert int(np.sum(held)) == 16
            assert np.all(np.sum(held, axis=1) == 2)
            assert np.all(np.sum(held, axis=0) == 2)
            if enforce_class_balance:
                for y in range(8):
                    assert int(np.sum(held & (table == y))) == 2
            assert not np.any(held & held.T & noncomm_mask)
            if exact_rev_noncomm is not None:
                assert int(np.sum(held & noncomm_mask)) == exact_rev_noncomm
            return held

    raise RuntimeError(f"Failed to find balanced split (exact_rev_noncomm={exact_rev_noncomm}).")


def _pack_split(
    table: np.ndarray,
    mask: np.ndarray,
    split_idx: int,
    split_type: str,
    expected_center_x_center: int | None = None,
) -> dict:
    noncomm_mask = (table != table.T)
    train_pairs = np.argwhere(~mask).astype(np.int64)
    heldout_pairs = np.argwhere(mask).astype(np.int64)
    rev_nc = np.array(
        [bool(noncomm_mask[r, c] and (not mask[c, r])) for r, c in heldout_pairs],
        dtype=bool,
    )
    center = set(group_center_indices(table))
    center_x_center_held = int(sum(1 for r, c in heldout_pairs if (int(r) in center and int(c) in center)))
    if expected_center_x_center is not None:
        assert center_x_center_held == expected_center_x_center, (
            f"Expected center_x_center_held={expected_center_x_center}, got {center_x_center_held}"
        )
    return {
        "split_idx": int(split_idx),
        "split_type": str(split_type),
        "mask": mask,
        "mask_uint64": encode_mask_uint64(mask),
        "train_pairs": train_pairs,
        "heldout_pairs": heldout_pairs,
        "heldout_is_rev_noncomm": rev_nc,
        "n_rev_noncomm": int(np.sum(rev_nc)),
        "center_x_center_held": center_x_center_held,
    }


def make_stratified_nonabelian_splits(
    table: np.ndarray,
    group_name: str,
    seed: int,
    n_8pair: int = 2,
    n_12pair: int = 2,
) -> list[dict]:
    """
    Generate EXACTLY `n_8pair` balanced 8-pair splits (center_x_center_held == 2) AND
    `n_12pair` balanced 12-pair splits (center_x_center_held == 4) for Q8 or D4.
    """
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261125, 42415, g_tag, int(seed)])
    used: set[bytes] = set()
    splits = []
    idx = 0
    for _ in range(n_8pair):
        mask = _find_one_balanced_split(table, rng, exact_rev_noncomm=8, enforce_class_balance=True, used_masks=used)
        used.add(mask.tobytes())
        splits.append(_pack_split(table, mask, idx, "8-pair", expected_center_x_center=2))
        idx += 1
    for _ in range(n_12pair):
        mask = _find_one_balanced_split(table, rng, exact_rev_noncomm=12, enforce_class_balance=True, used_masks=used)
        used.add(mask.tobytes())
        splits.append(_pack_split(table, mask, idx, "12-pair", expected_center_x_center=4))
        idx += 1
    return splits


def make_abelian_splits(
    table: np.ndarray,
    seed: int,
    n_splits: int = 2,
) -> list[dict]:
    """Generate `n_splits` distinct balanced 48/16 splits for Abelian Z4xZ2."""
    rng = np.random.default_rng([20261125, 52415, int(seed)])
    used: set[bytes] = set()
    splits = []
    for idx in range(n_splits):
        mask = _find_one_balanced_split(table, rng, exact_rev_noncomm=None, enforce_class_balance=True, used_masks=used)
        used.add(mask.tobytes())
        splits.append(_pack_split(table, mask, idx, "abelian"))
    return splits


def make_random_table_splits(seed: int, n_splits: int = 2) -> list[tuple[np.ndarray, dict]]:
    """Generate `n_splits` independent balanced 8x8 random tables and 48/16 splits (leak detector)."""
    out = []
    for idx in range(n_splits):
        table = make_random_table(seed, split_idx=idx)
        rng = np.random.default_rng([20261125, 62415, int(seed), int(idx)])
        mask = _find_one_balanced_split(table, rng, exact_rev_noncomm=None, enforce_class_balance=True, used_masks=None)
        out.append((table, _pack_split(table, mask, idx, "random_table")))
    return out


# =============================================================================
# Strict Binary Reward Oracle (Zero Target Leakage!)
# =============================================================================

class BinaryRewardOracle:
    """
    Strict binary reward oracle: learners NEVER see ground-truth `table[g1, g2]`.
    Only `query_batch(g1_idx, g2_idx, chosen_actions) -> rewards in {0, 1}` is exposed.
    """

    def __init__(self, table: np.ndarray):
        self._table = np.asarray(table, dtype=np.int64).copy()
        self.n_queries = 0

    def query_batch(self, g1_idx: np.ndarray, g2_idx: np.ndarray, chosen: np.ndarray) -> np.ndarray:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        ch = np.asarray(chosen, dtype=np.int64)
        self.n_queries += len(ch)
        targets = self._table[g1, g2]
        return (ch == targets).astype(np.int64)

    def evaluate_accuracy(
        self,
        g1_idx: np.ndarray,
        g2_idx: np.ndarray,
        preds: np.ndarray,
    ) -> tuple[float, int, int]:
        """Evaluation helper (called ONLY outside learn_step)."""
        targets = self._table[np.asarray(g1_idx, dtype=np.int64), np.asarray(g2_idx, dtype=np.int64)]
        correct = int(np.sum(np.asarray(preds, dtype=np.int64) == targets))
        total = int(len(targets))
        return (correct / total if total > 0 else 0.0), correct, total


# =============================================================================
# Shared Orthonormal 8-Class Codebook in R^32 (Bit-for-Bit Identical Across Arms)
# =============================================================================

def make_shared_codebook(seed: int, n_classes: int = 8, real_dim: int = 32, unit_norm_scale: float = 0.8) -> np.ndarray:
    """
    Generate `n_classes` exact mutually orthogonal codewords in R^{real_dim}.
    Shared bit-for-bit across ALL 6 rank-matched arms for the same seed!
    """
    assert real_dim >= n_classes and real_dim % 4 == 0
    rng = np.random.default_rng([20261125, 27184, int(seed)])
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
