"""
Exact Bit-for-Bit Isolated Replay Library for d395 Mechanism Audit (C1, C2, C4).
Strictly isolated inside `/Users/parzival/workspace/foundation-scratch/frobenius_schur_control/`
with its own `.numba_cache` (ZERO writes to `nonabelian_rank_control/` or any git repo).
Adds:
  - `_nb_relax_r4_clamped_o0` and `_nb_relax_u1_clamped_o0` (o == 0 clamped relaxation, ZERO W^T o feedback)
  - `compute_c1_feedforward_and_clamped_diagnostics` (pure feedforward M(R(h))U(g), o=0 clamped b, and free b/o)
  - Exact per-cell prediction & mouth-energy diagnostics for C2
"""
from __future__ import annotations

import os

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/frobenius_schur_control"
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402

TRANS_MU = -0.35
TRANS_G = -1.0
PROD_DT = 0.10
PROD_MOM = 0.90
PROD_BETA = 0.01
PROD_FREE_STEPS = 2500
PROD_NUDGE_STEPS = 2500
PROD_TOL = 1e-6
EVAL_MAX_STEPS = 3000
EVAL_TOL = 1e-6

IDEAL_DT = 0.08
IDEAL_MOM = 0.90
IDEAL_MAX_STEPS = 12000
IDEAL_TOL = 1e-12

ARM_SPECS: dict[str, dict] = {
    "SU2_ch4__R_lin": {"transport": "SU2", "n_ch": 4, "readout": "R_lin",  "rank_per_ch": 1, "lie_dim_per_ch": 3},
    "SO4_ch2__R_lin": {"transport": "SO4", "n_ch": 2, "readout": "R_lin",  "rank_per_ch": 2, "lie_dim_per_ch": 6},
    "U1_ch4":         {"transport": "U1",  "n_ch": 4, "readout": "U1_lin", "rank_per_ch": 1, "lie_dim_per_ch": 1},
    "SU2_ch8__R_lin": {"transport": "SU2", "n_ch": 8, "readout": "R_lin",  "rank_per_ch": 1, "lie_dim_per_ch": 3},
    "SO4_ch4__R_lin": {"transport": "SO4", "n_ch": 4, "readout": "R_lin",  "rank_per_ch": 2, "lie_dim_per_ch": 6},
    "U1_ch8":         {"transport": "U1",  "n_ch": 8, "readout": "U1_lin", "rank_per_ch": 1, "lie_dim_per_ch": 1},
}
ALL_ARMS = list(ARM_SPECS.keys())
GRAM_FACTOR_R = {"SU2": 4.0, "SO4": 1.0, "U1": 1.0}
GRAM_FACTOR_W = {"R_lin": 1.0, "U1_lin": 1.0}

Q8_NAMES = ("+1", "-1", "+i", "-i", "+j", "-j", "+k", "-k")
_Q8_QUATS = np.array(
    [
        [ 1,  0,  0,  0], [-1,  0,  0,  0],
        [ 0,  1,  0,  0], [ 0, -1,  0,  0],
        [ 0,  0,  1,  0], [ 0,  0, -1,  0],
        [ 0,  0,  0,  1], [ 0,  0,  0, -1],
    ],
    dtype=np.int64,
)
D4_NAMES = ("e", "r", "r2", "r3", "s", "sr", "sr2", "sr3")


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


def make_q8_table() -> np.ndarray:
    lookup = {tuple(row.tolist()): idx for idx, row in enumerate(_Q8_QUATS)}
    T = np.zeros((8, 8), dtype=np.int64)
    for a in range(8):
        for b in range(8):
            T[a, b] = lookup[tuple(_qmul_int(_Q8_QUATS[a], _Q8_QUATS[b]).tolist())]
    return T


def make_d4_table() -> np.ndarray:
    T = np.zeros((8, 8), dtype=np.int64)
    for a in range(8):
        f1, k1 = a // 4, a % 4
        for b in range(8):
            f2, k2 = b // 4, b % 4
            f = f1 ^ f2
            k = ((-k1 if f2 == 1 else k1) + k2) % 4
            T[a, b] = 4 * f + k
    return T


def group_center_indices(table: np.ndarray) -> list[int]:
    n = table.shape[0]
    return [z for z in range(n) if np.all(table[z, :] == table[:, z])]


def quotient_coset_id(group_name: str, y: np.ndarray) -> np.ndarray:
    y_arr = np.asarray(y, dtype=np.int64)
    if group_name == "Q8":
        return y_arr // 2
    if group_name == "D4":
        return (y_arr // 4) * 2 + (y_arr % 2)
    raise ValueError(group_name)


def encode_mask_uint64(mask: np.ndarray) -> int:
    flat = np.asarray(mask, dtype=bool).reshape(64)
    val = 0
    for i, bit in enumerate(flat):
        if bit:
            val |= (1 << i)
    return int(val)


def _find_one_balanced_split(table, rng, exact_rev_noncomm=None, enforce_class_balance=True, used_masks=None):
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
                        row_cnt[r] += 1; col_cnt[c] += 1; cls_cnt[y] += 1; nc_cnt += 1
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
                    held[r, c] = True; row_cnt[r] += 1; col_cnt[c] += 1; cls_cnt[y] += 1
                    if backtrack(r + 1, cur_nc + (1 if is_nc else 0)):
                        return True
                    held[r, c] = False; row_cnt[r] -= 1; col_cnt[c] -= 1; cls_cnt[y] -= 1
                return False
            else:
                for i in range(len(cands)):
                    c1 = cands[i]
                    nc1 = 1 if noncomm_mask[r, c1] else 0
                    y1 = int(table[r, c1])
                    held[r, c1] = True; row_cnt[r] += 1; col_cnt[c1] += 1; cls_cnt[y1] += 1
                    for j in range(i + 1, len(cands)):
                        c2 = cands[j]
                        nc2 = 1 if noncomm_mask[r, c2] else 0
                        if exact_rev_noncomm is not None and (cur_nc + nc1 + nc2) > exact_rev_noncomm:
                            continue
                        y2 = int(table[r, c2])
                        if enforce_class_balance and cls_cnt[y2] >= 2:
                            continue
                        held[r, c2] = True; row_cnt[r] += 1; col_cnt[c2] += 1; cls_cnt[y2] += 1
                        if backtrack(r + 1, cur_nc + nc1 + nc2):
                            return True
                        held[r, c2] = False; row_cnt[r] -= 1; col_cnt[c2] -= 1; cls_cnt[y2] -= 1
                    held[r, c1] = False; row_cnt[r] -= 1; col_cnt[c1] -= 1; cls_cnt[y1] -= 1
                return False

        if backtrack(0, nc_cnt):
            return held
    raise RuntimeError("Failed to find split")


def make_stratified_nonabelian_splits(table, group_name, seed, n_8pair=2, n_12pair=2):
    g_tag = sum(ord(c) for c in group_name)
    rng = np.random.default_rng([20261125, 42415, g_tag, int(seed)])
    used: set[bytes] = set()
    splits = []
    idx = 0
    noncomm_mask = (table != table.T)
    center = set(group_center_indices(table))
    for stype, n_req, n_nc in (("8-pair", n_8pair, 8), ("12-pair", n_12pair, 12)):
        for _ in range(n_req):
            mask = _find_one_balanced_split(table, rng, exact_rev_noncomm=n_nc, enforce_class_balance=True, used_masks=used)
            used.add(mask.tobytes())
            tr = np.argwhere(~mask).astype(np.int64)
            ho = np.argwhere(mask).astype(np.int64)
            rev_nc = np.array([bool(noncomm_mask[r, c] and (not mask[c, r])) for r, c in ho], dtype=bool)
            cxc = int(sum(1 for r, c in ho if (int(r) in center and int(c) in center)))
            splits.append({
                "split_idx": idx, "split_type": stype, "mask": mask,
                "mask_uint64": encode_mask_uint64(mask),
                "train_pairs": tr, "heldout_pairs": ho,
                "heldout_is_rev_noncomm": rev_nc,
                "n_rev_noncomm": int(np.sum(rev_nc)),
                "center_x_center_held": cxc,
            })
            idx += 1
    return splits


def make_shared_codebook(seed: int, n_classes: int = 8, real_dim: int = 32, unit_norm_scale: float = 0.8) -> np.ndarray:
    rng = np.random.default_rng([20261125, 27184, int(seed)])
    A = rng.standard_normal((real_dim, n_classes))
    Q, _ = np.linalg.qr(A)
    scale = np.sqrt(real_dim / 4.0) * float(unit_norm_scale)
    return np.ascontiguousarray((Q.T * scale).astype(np.float64))


class BinaryRewardOracle:
    def __init__(self, table: np.ndarray):
        self._table = np.asarray(table, dtype=np.int64).copy()
        self.n_queries = 0

    def query_batch(self, g1_idx, g2_idx, chosen):
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        ch = np.asarray(chosen, dtype=np.int64)
        self.n_queries += len(ch)
        return (ch == self._table[g1, g2]).astype(np.int64)

    def evaluate_accuracy(self, g1_idx, g2_idx, preds):
        targets = self._table[np.asarray(g1_idx, dtype=np.int64), np.asarray(g2_idx, dtype=np.int64)]
        c = int(np.sum(np.asarray(preds, dtype=np.int64) == targets))
        n = int(len(targets))
        return (c / n if n > 0 else 0.0), c, n


def q_normalize(q: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    return q / np.maximum(np.linalg.norm(q, axis=-1, keepdims=True), eps)


def polar_retract_so4(Y: np.ndarray) -> np.ndarray:
    U, _, Vt = np.linalg.svd(Y)
    M = U @ Vt
    neg = np.linalg.det(M) < 0.0
    if np.any(neg):
        U_fix = U.copy()
        U_fix[neg, :, -1] *= -1.0
        M = U_fix @ Vt
    return M


def random_haar_so4(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    Z = rng.standard_normal(shape + (4, 4))
    Q, R = np.linalg.qr(Z)
    diag = np.diagonal(R, axis1=-2, axis2=-1)
    sgn = np.where(diag >= 0.0, 1.0, -1.0)
    Q = (Q * sgn[..., None, :]).astype(np.float64)
    neg = np.linalg.det(Q) < 0.0
    if np.any(neg):
        Q[neg, :, -1] *= -1.0
    return Q


def quat_to_mat4(q: np.ndarray) -> np.ndarray:
    q0, q1, q2, q3 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    out = np.empty(q.shape[:-1] + (4, 4), dtype=np.float64)
    out[..., 0, 0] = q0;  out[..., 0, 1] = -q1; out[..., 0, 2] = q2;  out[..., 0, 3] = -q3
    out[..., 1, 0] = q1;  out[..., 1, 1] = q0;  out[..., 1, 2] = q3;  out[..., 1, 3] = q2
    out[..., 2, 0] = -q2; out[..., 2, 1] = -q3; out[..., 2, 2] = q0;  out[..., 2, 3] = q1
    out[..., 3, 0] = q3;  out[..., 3, 1] = -q2; out[..., 3, 2] = -q1; out[..., 3, 3] = q0
    return out


def mat4_grad_to_quat(G: np.ndarray) -> np.ndarray:
    g0 = G[..., 0, 0] + G[..., 1, 1] + G[..., 2, 2] + G[..., 3, 3]
    g1 = -G[..., 0, 1] + G[..., 1, 0] + G[..., 2, 3] - G[..., 3, 2]
    g2 = G[..., 0, 2] + G[..., 1, 3] - G[..., 2, 0] - G[..., 3, 1]
    g3 = -G[..., 0, 3] + G[..., 1, 2] - G[..., 2, 1] + G[..., 3, 0]
    return np.stack([g0, g1, g2, g3], axis=-1)


@njit(cache=True)
def _nb_relax_r4_unified(
    a_init, b_init, o_init, ub, Mb, W, Wt, cc, rew,
    has_nudge, beta, neg_scale, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
):
    B = a_init.shape[0]
    D_t2 = a_init.shape[1]
    D_out = o_init.shape[1]
    n_ch = D_t2 // 4
    n_out = D_out // 4
    a = a_init.copy(); b = b_init.copy(); o = o_init.copy()
    va = np.zeros((B, D_t2), dtype=np.float64)
    vb = np.zeros((B, D_t2), dtype=np.float64)
    vo = np.zeros((B, D_out), dtype=np.float64)
    fa = np.empty((B, D_t2), dtype=np.float64)
    fb = np.empty((B, D_t2), dtype=np.float64)
    fo = np.empty((B, D_out), dtype=np.float64)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)
    res = 1e9; steps_used = max_steps; bn = beta * neg_scale; n_done = 0
    for step in range(max_steps):
        ow = o @ W
        bw = b @ Wt
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res: res = s_res[s]
                continue
            rw = rew[s] if has_nudge else 0
            rs = 0.0
            for c in range(n_ch):
                cb = 4 * c
                a0 = a[s, cb]; a1 = a[s, cb + 1]; a2 = a[s, cb + 2]; a3 = a[s, cb + 3]
                b0 = b[s, cb]; b1 = b[s, cb + 1]; b2 = b[s, cb + 2]; b3 = b[s, cb + 3]
                ga = mu_v + g_v * (a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3)
                gb = mu_v + g_v * (b0 * b0 + b1 * b1 + b2 * b2 + b3 * b3)
                for i in range(4):
                    ci = cb + i
                    mtb = Mb[s, c, 0, i] * b0 + Mb[s, c, 1, i] * b1 + Mb[s, c, 2, i] * b2 + Mb[s, c, 3, i] * b3
                    ma = Mb[s, c, i, 0] * a0 + Mb[s, c, i, 1] * a1 + Mb[s, c, i, 2] * a2 + Mb[s, c, i, 3] * a3
                    f_a = ga * a[s, ci] + K1 * ub[s, ci] + K2 * mtb
                    f_b = gb * b[s, ci] + K2 * ma + ow[s, ci]
                    fa[s, ci] = f_a; fb[s, ci] = f_b
                    if abs(f_a) > rs: rs = abs(f_a)
                    if abs(f_b) > rs: rs = abs(f_b)
            for l in range(n_out):
                lb = 4 * l
                o0 = o[s, lb]; o1 = o[s, lb + 1]; o2 = o[s, lb + 2]; o3 = o[s, lb + 3]
                go = mu_v + g_v * (o0 * o0 + o1 * o1 + o2 * o2 + o3 * o3)
                for k in range(4):
                    lk = lb + k
                    f_o = go * o[s, lk] + bw[s, lk]
                    if has_nudge:
                        if rw == 1: f_o -= beta * (o[s, lk] - cc[s, lk])
                        else: f_o -= bn * cc[s, lk]
                    fo[s, lk] = f_o
                    if abs(f_o) > rs: rs = abs(f_o)
            s_res[s] = rs
            if rs > res: res = rs
            if rs < tol: done[s] = 1; n_done += 1
        if n_done == B:
            steps_used = step
            break
        for s in range(B):
            if done[s]: continue
            dot_vf = 0.0
            for i in range(D_t2): dot_vf += va[s, i] * fa[s, i] + vb[s, i] * fb[s, i]
            for k in range(D_out): dot_vf += vo[s, k] * fo[s, k]
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for i in range(D_t2):
                nva = m_eff * va[s, i] + dt * fa[s, i]
                nvb = m_eff * vb[s, i] + dt * fb[s, i]
                va[s, i] = nva; vb[s, i] = nvb
                a[s, i] += nva; b[s, i] += nvb
            for k in range(D_out):
                nvo = m_eff * vo[s, k] + dt * fo[s, k]
                vo[s, k] = nvo; o[s, k] += nvo
    return a, b, o, res, steps_used


@njit(cache=True)
def _nb_relax_r4_clamped_o0(ub, Mb, K1, K2, mu_v, g_v, dt, mom, max_steps, tol):
    """Exact damped inertial relaxation of (a, b) with o == 0 clamped (ZERO W^T o feedback!)."""
    B = ub.shape[0]
    D_t2 = ub.shape[1]
    n_ch = D_t2 // 4
    a = np.zeros((B, D_t2), dtype=np.float64)
    b = np.zeros((B, D_t2), dtype=np.float64)
    va = np.zeros((B, D_t2), dtype=np.float64)
    vb = np.zeros((B, D_t2), dtype=np.float64)
    fa = np.empty((B, D_t2), dtype=np.float64)
    fb = np.empty((B, D_t2), dtype=np.float64)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)
    res = 1e9; steps_used = max_steps; n_done = 0
    for step in range(max_steps):
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res: res = s_res[s]
                continue
            rs = 0.0
            for c in range(n_ch):
                cb = 4 * c
                a0 = a[s, cb]; a1 = a[s, cb + 1]; a2 = a[s, cb + 2]; a3 = a[s, cb + 3]
                b0 = b[s, cb]; b1 = b[s, cb + 1]; b2 = b[s, cb + 2]; b3 = b[s, cb + 3]
                ga = mu_v + g_v * (a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3)
                gb = mu_v + g_v * (b0 * b0 + b1 * b1 + b2 * b2 + b3 * b3)
                for i in range(4):
                    ci = cb + i
                    mtb = Mb[s, c, 0, i] * b0 + Mb[s, c, 1, i] * b1 + Mb[s, c, 2, i] * b2 + Mb[s, c, 3, i] * b3
                    ma = Mb[s, c, i, 0] * a0 + Mb[s, c, i, 1] * a1 + Mb[s, c, i, 2] * a2 + Mb[s, c, i, 3] * a3
                    f_a = ga * a[s, ci] + K1 * ub[s, ci] + K2 * mtb
                    f_b = gb * b[s, ci] + K2 * ma
                    fa[s, ci] = f_a; fb[s, ci] = f_b
                    if abs(f_a) > rs: rs = abs(f_a)
                    if abs(f_b) > rs: rs = abs(f_b)
            s_res[s] = rs
            if rs > res: res = rs
            if rs < tol: done[s] = 1; n_done += 1
        if n_done == B:
            steps_used = step
            break
        for s in range(B):
            if done[s]: continue
            dot_vf = 0.0
            for i in range(D_t2): dot_vf += va[s, i] * fa[s, i] + vb[s, i] * fb[s, i]
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for i in range(D_t2):
                nva = m_eff * va[s, i] + dt * fa[s, i]
                nvb = m_eff * vb[s, i] + dt * fb[s, i]
                va[s, i] = nva; vb[s, i] = nvb
                a[s, i] += nva; b[s, i] += nvb
    return a, b, res, steps_used


@njit(cache=True)
def _nb_relax_u1_fast(
    a_init, b_init, o_init, Ub, Rb, W_conj, Wt, cc, rew,
    has_nudge, beta, neg_scale, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
):
    B = a_init.shape[0]
    n_ch = a_init.shape[1]
    n_out = o_init.shape[1]
    a = a_init.copy(); b = b_init.copy(); o = o_init.copy()
    va = np.zeros((B, n_ch), dtype=np.complex128)
    vb = np.zeros((B, n_ch), dtype=np.complex128)
    vo = np.zeros((B, n_out), dtype=np.complex128)
    fa = np.empty((B, n_ch), dtype=np.complex128)
    fb = np.empty((B, n_ch), dtype=np.complex128)
    fo = np.empty((B, n_out), dtype=np.complex128)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)
    res = 1e9; steps_used = max_steps; bn = beta * neg_scale; n_done = 0
    for step in range(max_steps):
        ow = o @ W_conj
        bw = b @ Wt
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res: res = s_res[s]
                continue
            rw = rew[s] if has_nudge else 0
            rs = 0.0
            for c in range(n_ch):
                xa = a[s, c]; yb = b[s, c]; rc = K2 * Rb[s, c]
                ga = mu_v + g_v * (xa.real * xa.real + xa.imag * xa.imag)
                f_a = ga * xa + K1 * Ub[s, c] + np.conj(rc) * yb
                fa[s, c] = f_a
                if abs(f_a.real) > rs: rs = abs(f_a.real)
                if abs(f_a.imag) > rs: rs = abs(f_a.imag)
                gb = mu_v + g_v * (yb.real * yb.real + yb.imag * yb.imag)
                f_b = gb * yb + rc * xa + ow[s, c]
                fb[s, c] = f_b
                if abs(f_b.real) > rs: rs = abs(f_b.real)
                if abs(f_b.imag) > rs: rs = abs(f_b.imag)
            for l in range(n_out):
                zo = o[s, l]
                go = mu_v + g_v * (zo.real * zo.real + zo.imag * zo.imag)
                f_o = go * zo + bw[s, l]
                if has_nudge:
                    if rw == 1: f_o -= beta * (zo - cc[s, l])
                    else: f_o -= bn * cc[s, l]
                fo[s, l] = f_o
                if abs(f_o.real) > rs: rs = abs(f_o.real)
                if abs(f_o.imag) > rs: rs = abs(f_o.imag)
            s_res[s] = rs
            if rs > res: res = rs
            if rs < tol: done[s] = 1; n_done += 1
        if n_done == B:
            steps_used = step
            break
        for s in range(B):
            if done[s]: continue
            dot_vf = 0.0
            for c in range(n_ch):
                dot_vf += (va[s, c].real * fa[s, c].real + va[s, c].imag * fa[s, c].imag
                           + vb[s, c].real * fb[s, c].real + vb[s, c].imag * fb[s, c].imag)
            for l in range(n_out):
                dot_vf += vo[s, l].real * fo[s, l].real + vo[s, l].imag * fo[s, l].imag
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for c in range(n_ch):
                nva = m_eff * va[s, c] + dt * fa[s, c]
                nvb = m_eff * vb[s, c] + dt * fb[s, c]
                va[s, c] = nva; vb[s, c] = nvb
                a[s, c] += nva; b[s, c] += nvb
            for l in range(n_out):
                nvo = m_eff * vo[s, l] + dt * fo[s, l]
                vo[s, l] = nvo; o[s, l] += nvo
    return a, b, o, res, steps_used


@njit(cache=True)
def _nb_relax_u1_clamped_o0(Ub, Rb, K1, K2, mu_v, g_v, dt, mom, max_steps, tol):
    B = Ub.shape[0]
    n_ch = Ub.shape[1]
    a = np.zeros((B, n_ch), dtype=np.complex128)
    b = np.zeros((B, n_ch), dtype=np.complex128)
    va = np.zeros((B, n_ch), dtype=np.complex128)
    vb = np.zeros((B, n_ch), dtype=np.complex128)
    fa = np.empty((B, n_ch), dtype=np.complex128)
    fb = np.empty((B, n_ch), dtype=np.complex128)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)
    res = 1e9; steps_used = max_steps; n_done = 0
    for step in range(max_steps):
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res: res = s_res[s]
                continue
            rs = 0.0
            for c in range(n_ch):
                xa = a[s, c]; yb = b[s, c]; rc = K2 * Rb[s, c]
                ga = mu_v + g_v * (xa.real * xa.real + xa.imag * xa.imag)
                f_a = ga * xa + K1 * Ub[s, c] + np.conj(rc) * yb
                fa[s, c] = f_a
                if abs(f_a.real) > rs: rs = abs(f_a.real)
                if abs(f_a.imag) > rs: rs = abs(f_a.imag)
                gb = mu_v + g_v * (yb.real * yb.real + yb.imag * yb.imag)
                f_b = gb * yb + rc * xa
                fb[s, c] = f_b
                if abs(f_b.real) > rs: rs = abs(f_b.real)
                if abs(f_b.imag) > rs: rs = abs(f_b.imag)
            s_res[s] = rs
            if rs > res: res = rs
            if rs < tol: done[s] = 1; n_done += 1
        if n_done == B:
            steps_used = step
            break
        for s in range(B):
            if done[s]: continue
            dot_vf = 0.0
            for c in range(n_ch):
                dot_vf += (va[s, c].real * fa[s, c].real + va[s, c].imag * fa[s, c].imag
                           + vb[s, c].real * fb[s, c].real + vb[s, c].imag * fb[s, c].imag)
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for c in range(n_ch):
                nva = m_eff * va[s, c] + dt * fa[s, c]
                nvb = m_eff * vb[s, c] + dt * fb[s, c]
                va[s, c] = nva; vb[s, c] = nvb
                a[s, c] += nva; b[s, c] += nvb
    return a, b, res, steps_used


class RankControlTransportEP:
    """Bit-for-bit replay of d395 RankControlTransportEP + clamped-o0 diagnostic."""

    def __init__(self, arm, codebook_r32, seed, n_symbols=8, K1=1.0, K2=1.0, beta=PROD_BETA, neg_scale=0.35, mouth_temp=0.10, w_init_scale=0.12):
        spec = ARM_SPECS[arm]
        self.arm = arm
        self.transport = str(spec["transport"])
        self.n_ch = int(spec["n_ch"])
        self.readout = str(spec["readout"])
        self.n_symbols = int(n_symbols)
        self.K1 = float(K1); self.K2 = float(K2)
        self.beta = float(beta); self.neg_scale = float(neg_scale); self.mouth_temp = float(mouth_temp)
        self.gram_R = float(GRAM_FACTOR_R[self.transport])
        self.gram_W = float(GRAM_FACTOR_W[self.readout])

        tag = sum((i + 1) * ord(c) for i, c in enumerate(arm))
        self.rng = np.random.default_rng([20261125, 31011, int(seed), tag, self.n_ch * 23])

        self.codes_r32 = np.ascontiguousarray(codebook_r32, dtype=np.float64)
        self.n_classes, self.real_mouth_dim = self.codes_r32.shape
        self.n_out_4d = 8
        self.free_res_log = []; self.nudge_res_log = []
        self.free_steps_log = []; self.nudge_steps_log = []
        self.eval_res_log = []; self.eval_steps_log = []
        self.free_cap_hits = 0; self.nudge_cap_hits = 0

        if self.transport == "U1":
            ang_u = self.rng.uniform(0.0, 2.0 * np.pi, size=(n_symbols, self.n_ch))
            ang_r = self.rng.uniform(0.0, 2.0 * np.pi, size=(n_symbols, self.n_ch))
            self.U = np.exp(1j * ang_u).astype(np.complex128)
            self.R = np.exp(1j * ang_r).astype(np.complex128)
        else:
            self.U = q_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))
            if self.transport == "SU2":
                self.R = q_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))
            else:
                self.R = random_haar_so4(self.rng, (n_symbols, self.n_ch))

        if self.readout == "R_lin":
            self.n_out = self.n_out_4d
            self.W = (w_init_scale / np.sqrt(4 * self.n_ch)) * self.rng.standard_normal((self.n_out, self.n_ch, 4, 4))
        else:
            self.n_out = self.real_mouth_dim // 2
            c_pair = self.codes_r32.reshape(self.n_classes, self.n_out, 2)
            self.codes_u1 = np.ascontiguousarray(c_pair[..., 0] + 1j * c_pair[..., 1])
            sc = w_init_scale / np.sqrt(2 * self.n_ch)
            self.W = sc * (self.rng.standard_normal((self.n_out, self.n_ch)) + 1j * self.rng.standard_normal((self.n_out, self.n_ch)))

    def _materialize_W_real(self) -> np.ndarray:
        return np.ascontiguousarray(self.W.transpose(0, 2, 1, 3).reshape(4 * self.n_out, 4 * self.n_ch), dtype=np.float64)

    def _materialize_transport_batch(self, g1, g2):
        B = len(g1)
        ub = np.ascontiguousarray(self.U[g1].reshape(B, 4 * self.n_ch), dtype=np.float64)
        Mb = np.ascontiguousarray(quat_to_mat4(self.R[g2]) if self.transport == "SU2" else self.R[g2], dtype=np.float64)
        return ub, Mb

    def _mouth_to_r32(self, o):
        B = o.shape[0]
        if self.transport == "U1":
            out = np.empty((B, self.n_out, 2), dtype=np.float64)
            out[..., 0] = o.real; out[..., 1] = o.imag
            return out.reshape(B, self.real_mouth_dim)
        return o.reshape(B, self.real_mouth_dim)

    def _hidden_to_real_ch(self, x):
        B = x.shape[0]
        if self.transport == "U1":
            out = np.empty((B, self.n_ch, 2), dtype=np.float64)
            out[..., 0] = x.real; out[..., 1] = x.imag
            return out
        return x.reshape(B, self.n_ch, 4)

    def relax(self, g1_idx, g2_idx, chosen_idx=None, rewards=None, beta=0.0, neg_scale=None, x_init=None,
              dt=PROD_DT, mom=PROD_MOM, max_steps=PROD_FREE_STEPS, tol=PROD_TOL):
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        B = len(g1)
        ns = self.neg_scale if neg_scale is None else float(neg_scale)
        has_nudge = bool(beta != 0.0 and chosen_idx is not None and rewards is not None)
        rw = np.ascontiguousarray(rewards, dtype=np.int64) if has_nudge else np.zeros(B, dtype=np.int64)
        if self.transport == "U1":
            Ub = np.ascontiguousarray(self.U[g1], dtype=np.complex128)
            Rb = np.ascontiguousarray(self.R[g2], dtype=np.complex128)
            if x_init is None:
                a0 = np.zeros((B, self.n_ch), dtype=np.complex128)
                b0 = np.zeros((B, self.n_ch), dtype=np.complex128)
                o0 = np.zeros((B, self.n_out), dtype=np.complex128)
            else:
                a0, b0, o0 = [np.ascontiguousarray(x, dtype=np.complex128) for x in x_init]
            cc = np.ascontiguousarray(self.codes_u1[chosen_idx], dtype=np.complex128) if has_nudge else np.zeros((B, self.n_out), dtype=np.complex128)
            return _nb_relax_u1_fast(a0, b0, o0, Ub, Rb, np.ascontiguousarray(np.conj(self.W)), np.ascontiguousarray(self.W.T),
                                     cc, rw, has_nudge, float(beta), ns, self.K1, self.K2, TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol))
        ub, Mb = self._materialize_transport_batch(g1, g2)
        W_mat = self._materialize_W_real()
        Wt = np.ascontiguousarray(W_mat.T, dtype=np.float64)
        if x_init is None:
            a0 = np.zeros((B, 4 * self.n_ch), dtype=np.float64)
            b0 = np.zeros((B, 4 * self.n_ch), dtype=np.float64)
            o0 = np.zeros((B, self.real_mouth_dim), dtype=np.float64)
        else:
            a0, b0, o0 = [np.ascontiguousarray(x, dtype=np.float64) for x in x_init]
        cc = np.ascontiguousarray(self.codes_r32[chosen_idx], dtype=np.float64) if has_nudge else np.zeros((B, self.real_mouth_dim), dtype=np.float64)
        return _nb_relax_r4_unified(a0, b0, o0, ub, Mb, W_mat, Wt, cc, rw, has_nudge, float(beta), ns, self.K1, self.K2, TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol))

    def relax_clamped_o0(self, g1_idx, g2_idx, dt=PROD_DT, mom=PROD_MOM, max_steps=EVAL_MAX_STEPS, tol=EVAL_TOL):
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        if self.transport == "U1":
            Ub = np.ascontiguousarray(self.U[g1], dtype=np.complex128)
            Rb = np.ascontiguousarray(self.R[g2], dtype=np.complex128)
            return _nb_relax_u1_clamped_o0(Ub, Rb, self.K1, self.K2, TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol))
        ub, Mb = self._materialize_transport_batch(g1, g2)
        return _nb_relax_r4_clamped_o0(ub, Mb, self.K1, self.K2, TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol))

    def mouth_energies(self, o):
        o_r = self._mouth_to_r32(o)
        diff = o_r[:, None, :] - self.codes_r32[None, :, :]
        return 0.5 * np.sum(diff * diff, axis=-1) / float(self.n_out_4d)

    def predict(self, g1_idx, g2_idx, tol=EVAL_TOL, max_steps=EVAL_MAX_STEPS, log_eval=True):
        _, _, o_eq, res, steps = self.relax(g1_idx, g2_idx, beta=0.0, max_steps=max_steps, tol=tol)
        if log_eval:
            self.eval_res_log.append(float(res)); self.eval_steps_log.append(int(steps))
        return np.argmin(self.mouth_energies(o_eq), axis=-1).astype(np.int64)

    def sample_actions(self, o_eq, temp=None):
        T = self.mouth_temp if temp is None else float(temp)
        e = self.mouth_energies(o_eq)
        logits = -(e - np.min(e, axis=-1, keepdims=True)) / max(T, 1e-6)
        probs = np.exp(logits); probs /= np.sum(probs, axis=-1, keepdims=True)
        return np.argmax(self.rng.random(len(o_eq))[:, None] <= np.cumsum(probs, axis=-1), axis=-1).astype(np.int64)

    def compute_ep_gradients(self, g1_idx, g2_idx, chosen, rewards, beta=None, neg_scale=None,
                             dt=PROD_DT, mom=PROD_MOM, free_steps=PROD_FREE_STEPS, nudge_steps=PROD_NUDGE_STEPS,
                             tol=PROD_TOL, x0_cache=None):
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        B = len(g1)
        b_val = self.beta if beta is None else float(beta)
        ns = self.neg_scale if neg_scale is None else float(neg_scale)
        if x0_cache is None:
            a0, b0, o0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=dt, mom=mom, max_steps=free_steps, tol=tol)
        else:
            a0, b0, o0, r0, s0 = x0_cache
        ap, bp, op, rp, sp = self.relax(g1, g2, chosen_idx=chosen, rewards=rewards, beta=+b_val, neg_scale=ns,
                                        x_init=(a0, b0, o0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol)
        am, bm, om, rm, sm = self.relax(g1, g2, chosen_idx=chosen, rewards=rewards, beta=-b_val, neg_scale=ns,
                                        x_init=(a0, b0, o0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol)
        denom = 2.0 * b_val * B
        if self.transport == "U1":
            gW = -(op.T @ np.conj(bp) - om.T @ np.conj(bm)) / denom
            gU_s = -self.K1 * (ap - am) / (2.0 * b_val)
            gR_s = -self.K2 * (bp * np.conj(ap) - bm * np.conj(am)) / (2.0 * b_val)
            gU = np.zeros_like(self.U); gR = np.zeros_like(self.R)
            for s in range(self.n_symbols):
                m1 = (g1 == s)
                if np.any(m1): gU[s] = np.sum(gU_s[m1], axis=0) / B
                m2 = (g2 == s)
                if np.any(m2): gR[s] = np.sum(gR_s[m2], axis=0) / B
        else:
            gW_mat = -(op.T @ bp - om.T @ bm) / denom
            gW = np.ascontiguousarray(gW_mat.reshape(self.n_out, 4, self.n_ch, 4).transpose(0, 2, 1, 3))
            ap4 = ap.reshape(B, self.n_ch, 4); am4 = am.reshape(B, self.n_ch, 4)
            bp4 = bp.reshape(B, self.n_ch, 4); bm4 = bm.reshape(B, self.n_ch, 4)
            gu_s = -self.K1 * (ap4 - am4) / (2.0 * b_val)
            gM_s = -self.K2 * (np.einsum("sci,scj->scij", bp4, ap4) - np.einsum("sci,scj->scij", bm4, am4)) / (2.0 * b_val)
            gu_sym = np.zeros((self.n_symbols, self.n_ch, 4), dtype=np.float64)
            gM_sym = np.zeros((self.n_symbols, self.n_ch, 4, 4), dtype=np.float64)
            for s in range(self.n_symbols):
                m1 = (g1 == s)
                if np.any(m1): gu_sym[s] = np.sum(gu_s[m1], axis=0) / B
                m2 = (g2 == s)
                if np.any(m2): gM_sym[s] = np.sum(gM_s[m2], axis=0) / B
            gU = gu_sym
            gR = mat4_grad_to_quat(gM_sym) if self.transport == "SU2" else gM_sym
        return {
            "gW": gW, "gU": gU, "gR": gR,
            "free_res": float(r0), "pos_res": float(rp), "neg_res": float(rm),
            "free_steps": int(s0), "pos_steps": int(sp), "neg_steps": int(sm),
        }

    def project_tangent_U(self, U, gU):
        if self.transport == "U1": return gU - np.real(np.conj(gU) * U) * U
        return gU - np.sum(gU * U, axis=-1, keepdims=True) * U

    def retract_U(self, U, step):
        Y = U - step
        return Y / np.maximum(np.abs(Y), 1e-12) if self.transport == "U1" else q_normalize(Y)

    def project_tangent_R(self, R, gR):
        if self.transport == "SU2": return gR - np.sum(gR * R, axis=-1, keepdims=True) * R
        if self.transport == "U1": return gR - np.real(np.conj(gR) * R) * R
        return 0.5 * (gR - R @ np.swapaxes(gR, -2, -1) @ R)

    def retract_R(self, R, step):
        Y = R - step
        if self.transport == "SU2": return q_normalize(Y)
        if self.transport == "U1": return Y / np.maximum(np.abs(Y), 1e-12)
        return polar_retract_so4(Y)

    def learn_step(self, g1_idx, g2_idx, oracle, lr_W, lr_op, wd_W, beta=None, neg_scale=None, temp=None,
                   tol=PROD_TOL, free_steps=PROD_FREE_STEPS, nudge_steps=PROD_NUDGE_STEPS, capture_cap_hit=False):
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        a0, b0, o0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=PROD_DT, max_steps=free_steps, tol=tol)
        chosen = self.sample_actions(o0, temp=temp)
        rewards = oracle.query_batch(g1, g2, chosen)
        ns = self.neg_scale if neg_scale is None else float(neg_scale)
        if ns == 0.0 and not np.any(rewards == 1):
            return 0.0, None
        grads = self.compute_ep_gradients(g1, g2, chosen, rewards, beta=beta, neg_scale=ns,
                                          dt=PROD_DT, free_steps=free_steps, nudge_steps=nudge_steps, tol=tol,
                                          x0_cache=(a0, b0, o0, r0, s0))
        nres = max(grads["pos_res"], grads["neg_res"])
        self.free_res_log.append(grads["free_res"]); self.nudge_res_log.append(nres)
        self.free_steps_log.append(grads["free_steps"]); self.nudge_steps_log.append(max(grads["pos_steps"], grads["neg_steps"]))
        hit_free = grads["free_res"] >= tol
        hit_nudge = nres >= tol
        if hit_free: self.free_cap_hits += 1
        if hit_nudge: self.nudge_cap_hits += 1

        cap_snapshot = None
        if capture_cap_hit and (hit_free or hit_nudge):
            cap_snapshot = {
                "W": self.W.copy(), "U": self.U.copy(), "R": self.R.copy(),
                "g1": g1.copy(), "g2": g2.copy(), "chosen": chosen.copy(), "rewards": rewards.copy(),
                "free_res": grads["free_res"], "pos_res": grads["pos_res"], "neg_res": grads["neg_res"],
                "free_steps": grads["free_steps"], "pos_steps": grads["pos_steps"], "neg_steps": grads["neg_steps"],
            }

        self.W = self.W - lr_W * (grads["gW"] / self.gram_W + wd_W * self.W)
        gU_tan = self.project_tangent_U(self.U, grads["gU"])
        gR_tan = self.project_tangent_R(self.R, grads["gR"] / self.gram_R)
        self.U = self.retract_U(self.U, lr_op * gU_tan)
        self.R = self.retract_R(self.R, lr_op * gR_tan)
        return float(np.mean(rewards)), cap_snapshot


def _cos_vec(u: np.ndarray, v: np.ndarray) -> float:
    nu = float(np.linalg.norm(u)); nv = float(np.linalg.norm(v))
    if nu < 1e-12 or nv < 1e-12:
        return 0.0
    return float(np.dot(u, v) / (nu * nv))


def compute_c1_diagnostics(model: RankControlTransportEP, table: np.ndarray, split_dict: dict) -> dict:
    """
    C1 Feedforward & Clamped-Output (o == 0) Antipodality Audit:
      1. Pure feedforward transport: v_c(g, h) = M_c(R(h)) U_c(g) (ZERO relaxation, ZERO W^T o feedback)
      2. Clamped-output (o == 0) relaxed hidden state: b_{o=0}(g, h), a_{o=0}(g, h) (ZERO W^T o feedback)
      3. Full free-relaxed state: b_free(g, h), a_free(g, h), o_free(g, h) (verified vs d395)
      4. Linear readout projection of clamped b_{o=0}: W b_{o=0}(g, h) (what mouth sees before feedback!)
    """
    n = table.shape[0]
    g1_all = np.repeat(np.arange(n, dtype=np.int64), n)
    g2_all = np.tile(np.arange(n, dtype=np.int64), n)

    # 1. Pure feedforward v(g, h) = M(R(h)) U(g)
    if model.transport == "U1":
        ff_c = model.R[g2_all] * model.U[g1_all]  # (N^2, n_ch) complex
        ff_ch = model._hidden_to_real_ch(ff_c).reshape(n, n, model.n_ch, 2)
    else:
        ub, Mb = model._materialize_transport_batch(g1_all, g2_all)
        u_ch = ub.reshape(n * n, model.n_ch, 4)
        ff_ch = np.einsum("bcij,bcj->bci", Mb, u_ch).reshape(n, n, model.n_ch, 4)
    ff_flat = ff_ch.reshape(n, n, -1)

    # 2. Clamped-output o == 0 relaxation
    a_c0, b_c0, res_c0, steps_c0 = model.relax_clamped_o0(g1_all, g2_all, max_steps=EVAL_MAX_STEPS, tol=EVAL_TOL)
    a0_ch = model._hidden_to_real_ch(a_c0).reshape(n, n, model.n_ch, -1)
    b0_ch = model._hidden_to_real_ch(b_c0).reshape(n, n, model.n_ch, -1)
    a0_flat = a0_ch.reshape(n, n, -1)
    b0_flat = b0_ch.reshape(n, n, -1)

    # Linear readout drive W b_{o=0} (no feedback!)
    if model.transport == "U1":
        wb0_c = b_c0 @ model.W.T  # (N^2, n_out)
        wb0_r = model._mouth_to_r32(wb0_c).reshape(n, n, 32)
    else:
        W_mat = model._materialize_W_real()
        wb0_r = (b_c0 @ W_mat.T).reshape(n, n, 32)

    # 3. Full free-relaxed state
    a_fr, b_fr, o_fr, res_fr, steps_fr = model.relax(g1_all, g2_all, beta=0.0, max_steps=EVAL_MAX_STEPS, tol=EVAL_TOL)
    af_ch = model._hidden_to_real_ch(a_fr).reshape(n, n, model.n_ch, -1)
    bf_ch = model._hidden_to_real_ch(b_fr).reshape(n, n, model.n_ch, -1)
    af_flat = af_ch.reshape(n, n, -1)
    bf_flat = bf_ch.reshape(n, n, -1)
    of_flat = model._mouth_to_r32(o_fr).reshape(n, n, 32)

    # Mouth energies from free o_fr and from pure feedforward readout drive W b_{o=0}
    e_free = model.mouth_energies(o_fr).reshape(n, n, model.n_classes)
    p_free = np.argmin(e_free, axis=-1)
    # Cosine similarity of W b_{o=0} against codewords (note W b_{o=0} has arbitrary scale; nearest codeword by dot product)
    wb0_dots = np.einsum("ghd,cd->ghc", wb0_r, model.codes_r32)
    p_wb0 = np.argmax(wb0_dots, axis=-1)

    ho = split_dict["heldout_pairs"]
    rev = split_dict["heldout_is_rev_noncomm"]
    ho_rev = ho[rev]

    def _agg(pairs):
        ff_v, ff_c_all = [], []
        b0_v, b0_c_all, a0_v, wb0_v = [], [], [], []
        bf_v, bf_c_all, of_v, b0_bf_v = [], [], [], []
        for g, h in pairs:
            gi, hi = int(g), int(h)
            ff_v.append(_cos_vec(ff_flat[gi, hi], ff_flat[hi, gi]))
            b0_v.append(_cos_vec(b0_flat[gi, hi], b0_flat[hi, gi]))
            a0_v.append(_cos_vec(a0_flat[gi, hi], a0_flat[hi, gi]))
            wb0_v.append(_cos_vec(wb0_r[gi, hi], wb0_r[hi, gi]))
            bf_v.append(_cos_vec(bf_flat[gi, hi], bf_flat[hi, gi]))
            of_v.append(_cos_vec(of_flat[gi, hi], of_flat[hi, gi]))
            b0_bf_v.append(_cos_vec(b0_flat[gi, hi], bf_flat[gi, hi]))
            for c in range(model.n_ch):
                ff_c_all.append(_cos_vec(ff_ch[gi, hi, c], ff_ch[hi, gi, c]))
                b0_c_all.append(_cos_vec(b0_ch[gi, hi, c], b0_ch[hi, gi, c]))
                bf_c_all.append(_cos_vec(bf_ch[gi, hi, c], bf_ch[hi, gi, c]))
        ff_ca = np.array(ff_c_all) if ff_c_all else np.array([0.0])
        b0_ca = np.array(b0_c_all) if b0_c_all else np.array([0.0])
        bf_ca = np.array(bf_c_all) if bf_c_all else np.array([0.0])
        return {
            "n_pairs": len(pairs),
            "ff_cos_full": float(np.mean(ff_v)) if ff_v else None,
            "ff_cos_ch_mean": float(np.mean(ff_ca)) if ff_c_all else None,
            "ff_frac_anti_lt_m05": float(np.mean(ff_ca < -0.5)) if ff_c_all else None,
            "b_o0_cos_full": float(np.mean(b0_v)) if b0_v else None,
            "b_o0_cos_ch_mean": float(np.mean(b0_ca)) if b0_c_all else None,
            "b_o0_frac_anti_lt_m05": float(np.mean(b0_ca < -0.5)) if b0_c_all else None,
            "a_o0_cos_full": float(np.mean(a0_v)) if a0_v else None,
            "wb_o0_cos_full": float(np.mean(wb0_v)) if wb0_v else None,
            "b_free_cos_full": float(np.mean(bf_v)) if bf_v else None,
            "b_free_cos_ch_mean": float(np.mean(bf_ca)) if bf_c_all else None,
            "b_free_frac_anti_lt_m05": float(np.mean(bf_ca < -0.5)) if bf_c_all else None,
            "o_free_cos_full": float(np.mean(of_v)) if of_v else None,
            "cos_b_o0_vs_b_free": float(np.mean(b0_bf_v)) if b0_bf_v else None,
        }

    all_nc = [(g, h) for g in range(n) for h in range(g + 1, n) if int(table[g, h]) != int(table[h, g])]
    comm_off = [(g, h) for g in range(n) for h in range(g + 1, n) if int(table[g, h]) == int(table[h, g])]

    return {
        "clamped_o0_res": float(res_c0),
        "clamped_o0_steps": int(steps_c0),
        "free_res": float(res_fr),
        "free_steps": int(steps_fr),
        "rev_nc": _agg(ho_rev),
        "all_nc": _agg(all_nc),
        "comm_offdiag": _agg(comm_off),
        "pred_grid_free": p_free,
        "pred_grid_wb_o0": p_wb0,
        "energy_grid_free": e_free,
    }


def _real_inner(A, B) -> float:
    if np.iscomplexobj(A) or np.iscomplexobj(B):
        return float(np.sum(np.real(np.conj(A) * B)))
    return float(np.sum(A * B))


def _loss_scalar(model, o_eq, chosen, rewards, neg_scale) -> float:
    B = len(chosen)
    o_r = model._mouth_to_r32(o_eq)
    c_r = model.codes_r32[chosen]
    tot = 0.0
    for s in range(B):
        if rewards[s] == 1:
            d = o_r[s] - c_r[s]
            tot += 0.5 * float(np.dot(d, d))
        else:
            tot += float(neg_scale) * float(np.dot(o_r[s], c_r[s]))
    return tot / float(B)


def run_ep_gradcheck_custom(
    model: RankControlTransportEP,
    batch: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
    beta: float,
    tol: float,
    free_steps: int,
    nudge_steps: int,
    dt: float,
    mom: float,
    label: str,
    n_dirs: int = 12,
    seed: int = 600,
) -> dict:
    rng = np.random.default_rng([20261125, 5557, seed])
    g1, g2, chosen, rewards = [np.asarray(x, dtype=np.int64) for x in batch]
    ns = float(model.neg_scale)
    eps = 1e-6

    grads = model.compute_ep_gradients(
        g1, g2, chosen, rewards, beta=beta, neg_scale=ns,
        dt=dt, mom=mom, free_steps=free_steps, nudge_steps=nudge_steps, tol=tol,
    )

    def eval_loss_exact() -> float:
        _, _, o_eq, _, _ = model.relax(g1, g2, beta=0.0, dt=IDEAL_DT, mom=IDEAL_MOM, max_steps=IDEAL_MAX_STEPS, tol=IDEAL_TOL)
        return _loss_scalar(model, o_eq, chosen, rewards, ns)

    def rand_like(arr):
        return (rng.standard_normal(arr.shape) + 1j * rng.standard_normal(arr.shape)) if np.iscomplexobj(arr) else rng.standard_normal(arr.shape)

    blocks = {}
    ep_W = grads["gW"]
    ep_vals, fd_vals = [], []
    W_orig = model.W.copy()
    for _ in range(n_dirs):
        D = rand_like(W_orig)
        D = D / np.sqrt(max(_real_inner(D, D), 1e-15))
        model.W = W_orig + eps * D; lp = eval_loss_exact()
        model.W = W_orig - eps * D; lm = eval_loss_exact()
        model.W = W_orig.copy()
        fd_vals.append((lp - lm) / (2.0 * eps))
        ep_vals.append(_real_inner(ep_W, D))
    ep_v = np.array(ep_vals); fd_v = np.array(fd_vals)
    blocks["W"] = {
        "cosine": float(np.dot(ep_v, fd_v) / max(np.linalg.norm(ep_v) * np.linalg.norm(fd_v), 1e-15)),
        "rel_err": float(np.linalg.norm(ep_v - fd_v) / max(np.linalg.norm(fd_v), 1e-15)),
    }

    for bname, attr, g_amb, proj_fn, retr_fn in [
        ("U_tan", "U", grads["gU"], model.project_tangent_U, model.retract_U),
        ("R_tan", "R", grads["gR"], model.project_tangent_R, model.retract_R),
    ]:
        X_orig = getattr(model, attr).copy()
        g_tan = proj_fn(X_orig, g_amb)
        ep_vals, fd_vals = [], []
        for _ in range(n_dirs):
            D = proj_fn(X_orig, rand_like(X_orig))
            D = D / np.sqrt(max(_real_inner(D, D), 1e-15))
            setattr(model, attr, retr_fn(X_orig, -eps * D)); lp = eval_loss_exact()
            setattr(model, attr, retr_fn(X_orig, +eps * D)); lm = eval_loss_exact()
            setattr(model, attr, X_orig.copy())
            fd_vals.append((lp - lm) / (2.0 * eps))
            ep_vals.append(_real_inner(g_tan, D))
        ep_v = np.array(ep_vals); fd_v = np.array(fd_vals)
        blocks[bname] = {
            "cosine": float(np.dot(ep_v, fd_v) / max(np.linalg.norm(ep_v) * np.linalg.norm(fd_v), 1e-15)),
            "rel_err": float(np.linalg.norm(ep_v - fd_v) / max(np.linalg.norm(fd_v), 1e-15)),
        }

    return {
        "label": label,
        "beta": float(beta), "tol": float(tol),
        "free_steps_cap": int(free_steps), "nudge_steps_cap": int(nudge_steps),
        "free_res": grads["free_res"], "pos_res": grads["pos_res"], "neg_res": grads["neg_res"],
        "free_steps": grads["free_steps"], "pos_steps": grads["pos_steps"], "neg_steps": grads["neg_steps"],
        "hit_free_cap": bool(grads["free_res"] >= tol),
        "hit_nudge_cap": bool(max(grads["pos_res"], grads["neg_res"]) >= tol),
        "blocks": blocks,
    }
