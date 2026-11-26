"""
Wave 4 Track 4F (`d406_octahedral_2T_vs_S4`):
Unified Tight-Tolerance Lie-Group Equilibrium Propagation Engine for the
Matched-Order-24 Universal-Cover Pair (`2T ~= SL(2,3)` vs `S_4 ~= O`) across 4 clean compact Lie-group arms:
  - `SU2_ch4`: 4 channels of SU(2) acting on 4 x R^4 (D_T2=16, Lie dim=12, rank=4)  [embeds 2T ONLY; ZERO non-abelian S_4!]
  - `SO3_ch4`: 4 channels of SO(3) acting on 4 x R^3 (D_T2=12, Lie dim=12, rank=4)  [EXACT Lie-algebra su(2) ~= so(3), Lie dim=12, rank=4 match to SU2_ch4! Embeds S_4 ONLY; kills 2T center z -> +I!]
  - `SO4_ch4`: 4 channels of SO(4) acting on 4 x R^4 (D_T2=16, Lie dim=24, rank=8)  [state-width-matched positive control: embeds BOTH 2T and S_4!]
  - `U1_ch8`:  8 channels of U(1)  acting on 8 x R^2 (D_T2=16, Lie dim=8,  rank=8)  [state-width-matched abelian control: embeds NEITHER non-abelianly!]

All 4 Lie-group arms share:
  - ONE unified Numba damped-inertial oscillator relaxation kernel parameterized by `d_ch`
  - Identical radial quartic oscillator wells V(x) = -mu/2 ||x||^2 - g/4 ||x||^4
  - Identical R^24 orthonormal mouth codebook (6 quartic R^4 output blocks)
  - Exact Riemannian tangent-space projections, exact first-order polar retractions, and exact embedding-Gram normalization
  - Pure supervised target-nudged two-phase symmetric Equilibrium Propagation (ZERO dead code!)
  - Exact finite-difference EP gradchecks (both ideal and finite_beta_prod; consistent threshold min_cos >= 0.9999, max_rel <= 0.015)
  - Joint same-channel homomorphism diagnostics (faithful lift & quotient homomorphism detection on BOTH 2T and S_4)
  - C1 feedforward / clamped-o0 antipodality diagnostics
  - Pure classical coupled-oscillator physics (NumPy + Numba; no AI, no neural networks, no backprop).
"""
from __future__ import annotations

import os

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/octahedral_2T_vs_S4"
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402

from oct24_group_tasks import group_z_idx, s4_v4_nonid_indices  # noqa: E402

TRANS_MU = -0.35
TRANS_G = -1.0
PROD_DT = 0.10
PROD_MOM = 0.90
PROD_BETA = 0.004
PROD_FREE_STEPS = 4000
PROD_NUDGE_STEPS = 4000
PROD_TOL = 5e-7
EVAL_MAX_STEPS = 4000
EVAL_TOL = 5e-7

IDEAL_DT = 0.08
IDEAL_MOM = 0.90
IDEAL_MAX_STEPS = 12000
IDEAL_TOL = 1e-12

GRADCHECK_COS_THRESHOLD = 0.9999
GRADCHECK_REL_THRESHOLD = 0.015

TRANSPORT_META: dict[str, dict] = {
    "SU2": {"d_ch": 4, "rank_per_ch": 1, "lie_dim_per_ch": 3, "gram_R": 4.0},
    "SO3": {"d_ch": 3, "rank_per_ch": 1, "lie_dim_per_ch": 3, "gram_R": 1.0},
    "SO4": {"d_ch": 4, "rank_per_ch": 2, "lie_dim_per_ch": 6, "gram_R": 1.0},
    "U1":  {"d_ch": 2, "rank_per_ch": 1, "lie_dim_per_ch": 1, "gram_R": 2.0},
}

ARM_SPECS: dict[str, dict] = {
    "SU2_ch4": {"transport": "SU2", "n_ch": 4},
    "SO3_ch4": {"transport": "SO3", "n_ch": 4},
    "SO4_ch4": {"transport": "SO4", "n_ch": 4},
    "U1_ch8":  {"transport": "U1",  "n_ch": 8},
}

PRIMARY_ARMS = ["SU2_ch4", "SO3_ch4", "SO4_ch4", "U1_ch8"]
S4_V4_NONID = s4_v4_nonid_indices()


# =============================================================================
# Exact Lie-Group Embeddings, Pullbacks, Projections & Retractions
# =============================================================================

def vec_normalize(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), eps)


def polar_retract_so(Y: np.ndarray) -> np.ndarray:
    """Exact Kabsch/SVD polar retraction onto SO(d) (det = +1)."""
    U, _, Vt = np.linalg.svd(Y)
    M = U @ Vt
    neg = np.linalg.det(M) < 0.0
    if np.any(neg):
        U_fix = U.copy()
        U_fix[neg, :, -1] *= -1.0
        M = U_fix @ Vt
    return M


def random_haar_so(rng: np.random.Generator, shape: tuple[int, ...], d: int) -> np.ndarray:
    Z = rng.standard_normal(shape + (d, d))
    Q, R = np.linalg.qr(Z)
    diag = np.diagonal(R, axis1=-2, axis2=-1)
    sgn = np.where(diag >= 0.0, 1.0, -1.0)
    Q = (Q * sgn[..., None, :]).astype(np.float64)
    neg = np.linalg.det(Q) < 0.0
    if np.any(neg):
        Q[neg, :, -1] *= -1.0
    return Q


def quat_to_mat4(q: np.ndarray) -> np.ndarray:
    """Embed unit quaternion q in S^3 = SU(2) into SO(4) (isomorphic to left H-multiplication)."""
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


def u1_to_mat2(u: np.ndarray) -> np.ndarray:
    """Embed unit vector (c, s) in S^1 = U(1) into SO(2)."""
    c, s = u[..., 0], u[..., 1]
    out = np.empty(u.shape[:-1] + (2, 2), dtype=np.float64)
    out[..., 0, 0] = c; out[..., 0, 1] = -s
    out[..., 1, 0] = s; out[..., 1, 1] = c
    return out


def mat2_grad_to_u1(G: np.ndarray) -> np.ndarray:
    gc = G[..., 0, 0] + G[..., 1, 1]
    gs = G[..., 1, 0] - G[..., 0, 1]
    return np.stack([gc, gs], axis=-1)


# =============================================================================
# Unified Numba Oscillator Relaxation Kernels (Pure Target-Nudged EP)
# =============================================================================

@njit(cache=True)
def _nb_relax_target_ep(
    a_init, b_init, o_init, ub, Mb, W, Wt, cc,
    d_ch, has_nudge, beta, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
):
    B = a_init.shape[0]
    D_t2 = a_init.shape[1]
    D_out = o_init.shape[1]
    n_ch = D_t2 // d_ch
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
    res = 1e9; steps_used = max_steps; n_done = 0
    for step in range(max_steps):
        ow = o @ W
        bw = b @ Wt
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res:
                    res = s_res[s]
                continue
            rs = 0.0
            for c in range(n_ch):
                cb = d_ch * c
                na2 = 0.0
                nb2 = 0.0
                for j in range(d_ch):
                    aj = a[s, cb + j]
                    bj = b[s, cb + j]
                    na2 += aj * aj
                    nb2 += bj * bj
                ga = mu_v + g_v * na2
                gb = mu_v + g_v * nb2
                for i in range(d_ch):
                    ci = cb + i
                    mtb = 0.0
                    ma = 0.0
                    for j in range(d_ch):
                        mtb += Mb[s, c, j, i] * b[s, cb + j]
                        ma += Mb[s, c, i, j] * a[s, cb + j]
                    f_a = ga * a[s, ci] + K1 * ub[s, ci] + K2 * mtb
                    f_b = gb * b[s, ci] + K2 * ma + ow[s, ci]
                    fa[s, ci] = f_a
                    fb[s, ci] = f_b
                    af_a = abs(f_a)
                    af_b = abs(f_b)
                    if af_a > rs:
                        rs = af_a
                    if af_b > rs:
                        rs = af_b
            for l in range(n_out):
                lb = 4 * l
                o0 = o[s, lb]; o1 = o[s, lb + 1]; o2 = o[s, lb + 2]; o3 = o[s, lb + 3]
                go = mu_v + g_v * (o0 * o0 + o1 * o1 + o2 * o2 + o3 * o3)
                for k in range(4):
                    lk = lb + k
                    f_o = go * o[s, lk] + bw[s, lk]
                    if has_nudge:
                        f_o -= beta * (o[s, lk] - cc[s, lk])
                    fo[s, lk] = f_o
                    af_o = abs(f_o)
                    if af_o > rs:
                        rs = af_o
            s_res[s] = rs
            if rs > res:
                res = rs
            if rs < tol:
                done[s] = 1
                n_done += 1
        if n_done == B:
            steps_used = step
            break
        for s in range(B):
            if done[s]:
                continue
            dot_vf = 0.0
            for i in range(D_t2):
                dot_vf += va[s, i] * fa[s, i] + vb[s, i] * fb[s, i]
            for k in range(D_out):
                dot_vf += vo[s, k] * fo[s, k]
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
def _nb_relax_clamped_o0(ub, Mb, d_ch, K1, K2, mu_v, g_v, dt, mom, max_steps, tol):
    B = ub.shape[0]; D_t2 = ub.shape[1]; n_ch = D_t2 // d_ch
    a = np.zeros((B, D_t2), dtype=np.float64); b = np.zeros((B, D_t2), dtype=np.float64)
    va = np.zeros((B, D_t2), dtype=np.float64); vb = np.zeros((B, D_t2), dtype=np.float64)
    fa = np.empty((B, D_t2), dtype=np.float64); fb = np.empty((B, D_t2), dtype=np.float64)
    done = np.zeros(B, dtype=np.uint8); s_res = np.full(B, 1e9, dtype=np.float64)
    res = 1e9; steps_used = max_steps; n_done = 0
    for step in range(max_steps):
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res:
                    res = s_res[s]
                continue
            rs = 0.0
            for c in range(n_ch):
                cb = d_ch * c
                na2 = 0.0; nb2 = 0.0
                for j in range(d_ch):
                    aj = a[s, cb + j]; bj = b[s, cb + j]
                    na2 += aj * aj; nb2 += bj * bj
                ga = mu_v + g_v * na2
                gb = mu_v + g_v * nb2
                for i in range(d_ch):
                    ci = cb + i
                    mtb = 0.0; ma = 0.0
                    for j in range(d_ch):
                        mtb += Mb[s, c, j, i] * b[s, cb + j]
                        ma += Mb[s, c, i, j] * a[s, cb + j]
                    f_a = ga * a[s, ci] + K1 * ub[s, ci] + K2 * mtb
                    f_b = gb * b[s, ci] + K2 * ma
                    fa[s, ci] = f_a; fb[s, ci] = f_b
                    af_a = abs(f_a); af_b = abs(f_b)
                    if af_a > rs: rs = af_a
                    if af_b > rs: rs = af_b
            s_res[s] = rs
            if rs > res: res = rs
            if rs < tol: done[s] = 1; n_done += 1
        if n_done == B:
            steps_used = step
            break
        for s in range(B):
            if done[s]: continue
            dot_vf = 0.0
            for i in range(D_t2):
                dot_vf += va[s, i] * fa[s, i] + vb[s, i] * fb[s, i]
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for i in range(D_t2):
                nva = m_eff * va[s, i] + dt * fa[s, i]
                nvb = m_eff * vb[s, i] + dt * fb[s, i]
                va[s, i] = nva; vb[s, i] = nvb
                a[s, i] += nva; b[s, i] += nvb
    return a, b, res, steps_used


# =============================================================================
# Order-24 Universal-Cover Coupled-Oscillator EP System
# =============================================================================

class OctahedralTransportEP:
    """Pure supervised target-nudged two-phase symmetric EP oscillator module for compact Lie groups."""

    def __init__(
        self,
        arm: str,
        codebook_r24: np.ndarray,
        seed: int,
        n_symbols: int = 24,
        K1: float = 1.0,
        K2: float = 1.0,
        beta: float = PROD_BETA,
        w_init_scale: float = 0.12,
    ):
        assert arm in ARM_SPECS, f"Unknown arm: {arm}"
        spec = ARM_SPECS[arm]
        self.arm = arm
        self.transport = str(spec["transport"])
        self.n_ch = int(spec["n_ch"])
        tmeta = TRANSPORT_META[self.transport]
        self.d_ch = int(tmeta["d_ch"])
        self.rank_per_ch = int(tmeta["rank_per_ch"])
        self.lie_dim_per_ch = int(tmeta["lie_dim_per_ch"])
        self.gram_R = float(tmeta["gram_R"])
        self.gram_W = 1.0
        self.D_t2 = self.n_ch * self.d_ch
        self.n_symbols = int(n_symbols)
        self.K1 = float(K1); self.K2 = float(K2)
        self.beta = float(beta)

        tag = sum((i + 1) * ord(c) for i, c in enumerate(arm))
        self.rng = np.random.default_rng([20261126, 40624, int(n_symbols), int(seed), tag, self.n_ch * 31])

        self.codes_r24 = np.ascontiguousarray(codebook_r24, dtype=np.float64)
        self.n_classes, self.real_mouth_dim = self.codes_r24.shape
        assert self.n_classes == self.n_symbols and self.real_mouth_dim == 24
        self.n_out_4d = 6

        self.free_res_log: list[float] = []
        self.nudge_res_log: list[float] = []
        self.free_steps_log: list[int] = []
        self.nudge_steps_log: list[int] = []
        self.eval_res_log: list[float] = []
        self.eval_steps_log: list[int] = []
        self.free_cap_hits: int = 0
        self.nudge_cap_hits: int = 0

        # Unit-sphere input state vectors U in (S^{d_ch - 1})^{n_ch}
        self.U = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))

        # Haar-random transport operators R on the target compact Lie group
        if self.transport == "SO3":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 3)
        elif self.transport == "SO4":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 4)
        elif self.transport == "SU2":
            self.R = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))
        elif self.transport == "U1":
            self.R = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 2)))
        else:
            raise ValueError(self.transport)

        # Linear readout coupling W: R^{D_t2} -> R^{24}
        self.W = (w_init_scale / np.sqrt(float(self.D_t2))) * self.rng.standard_normal((self.real_mouth_dim, self.D_t2))
        self.W = np.ascontiguousarray(self.W, dtype=np.float64)

    def param_counts(self) -> dict:
        max_torus_rank = self.n_ch * self.rank_per_ch
        r_lie_dim_per_sym = self.n_ch * self.lie_dim_per_ch
        u_dof_per_sym = self.n_ch * (self.d_ch - 1)
        w_params = self.real_mouth_dim * self.D_t2
        op_dof_total = self.n_symbols * (u_dof_per_sym + r_lie_dim_per_sym)
        return {
            "arm": self.arm, "n_symbols": self.n_symbols,
            "transport": self.transport, "n_ch": self.n_ch, "d_ch": self.d_ch,
            "max_torus_rank": max_torus_rank, "r_lie_dim_per_sym": r_lie_dim_per_sym,
            "u_dof_per_sym": u_dof_per_sym, "t2_real_dim": self.D_t2,
            "mouth_real_dim": self.real_mouth_dim, "op_dof_total": op_dof_total,
            "w_params": w_params, "total_params": op_dof_total + w_params,
            "gram_R": self.gram_R, "gram_W": self.gram_W,
        }

    def materialize_R_real(self, R_sub: np.ndarray | None = None) -> np.ndarray:
        """Materialize R as real orthogonal (..., d_ch, d_ch) matrices in SO(d_ch)."""
        arr = self.R if R_sub is None else R_sub
        if self.transport in ("SO3", "SO4"):
            return np.ascontiguousarray(arr, dtype=np.float64)
        if self.transport == "SU2":
            return np.ascontiguousarray(quat_to_mat4(arr), dtype=np.float64)
        if self.transport == "U1":
            return np.ascontiguousarray(u1_to_mat2(arr), dtype=np.float64)
        raise ValueError(self.transport)

    def _materialize_transport_batch(self, g1: np.ndarray, g2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        B = len(g1)
        ub = np.ascontiguousarray(self.U[g1].reshape(B, self.D_t2), dtype=np.float64)
        Mb = self.materialize_R_real(self.R[g2])
        return ub, Mb

    def relax(
        self, g1_idx, g2_idx, target_idx=None, beta=0.0, x_init=None,
        dt=PROD_DT, mom=PROD_MOM, max_steps=PROD_FREE_STEPS, tol=PROD_TOL,
    ):
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        B = len(g1)
        has_nudge = bool(beta != 0.0 and target_idx is not None)
        ub, Mb = self._materialize_transport_batch(g1, g2)
        W_mat = self.W
        Wt = np.ascontiguousarray(W_mat.T, dtype=np.float64)
        if x_init is None:
            a0 = np.zeros((B, self.D_t2), dtype=np.float64)
            b0 = np.zeros((B, self.D_t2), dtype=np.float64)
            o0 = np.zeros((B, self.real_mouth_dim), dtype=np.float64)
        else:
            a0, b0, o0 = [np.ascontiguousarray(x, dtype=np.float64) for x in x_init]
        cc = np.ascontiguousarray(self.codes_r24[target_idx], dtype=np.float64) if has_nudge else np.zeros((B, self.real_mouth_dim), dtype=np.float64)
        return _nb_relax_target_ep(
            a0, b0, o0, ub, Mb, W_mat, Wt, cc,
            self.d_ch, has_nudge, float(beta), self.K1, self.K2,
            TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
        )

    def relax_clamped_o0(self, g1_idx, g2_idx, dt=PROD_DT, mom=PROD_MOM, max_steps=EVAL_MAX_STEPS, tol=EVAL_TOL):
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        ub, Mb = self._materialize_transport_batch(g1, g2)
        return _nb_relax_clamped_o0(
            ub, Mb, self.d_ch, self.K1, self.K2, TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
        )

    def mouth_energies(self, o: np.ndarray) -> np.ndarray:
        diff = o[:, None, :] - self.codes_r24[None, :, :]
        return 0.5 * np.sum(diff * diff, axis=-1) / float(self.n_out_4d)

    def predict(self, g1_idx, g2_idx, tol=EVAL_TOL, max_steps=EVAL_MAX_STEPS, log_eval=True) -> np.ndarray:
        _, _, o_eq, res, steps = self.relax(g1_idx, g2_idx, beta=0.0, max_steps=max_steps, tol=tol)
        if log_eval:
            self.eval_res_log.append(float(res)); self.eval_steps_log.append(int(steps))
        return np.argmin(self.mouth_energies(o_eq), axis=-1).astype(np.int64)

    def compute_ep_gradients(
        self, g1_idx, g2_idx, y_targets, beta=None,
        dt=PROD_DT, mom=PROD_MOM, free_steps=PROD_FREE_STEPS, nudge_steps=PROD_NUDGE_STEPS,
        tol=PROD_TOL, x0_cache=None,
    ) -> dict:
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        yt = np.asarray(y_targets, dtype=np.int64)
        B = len(g1)
        b_val = self.beta if beta is None else float(beta)
        if x0_cache is None:
            a0, b0, o0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=dt, mom=mom, max_steps=free_steps, tol=tol)
        else:
            a0, b0, o0, r0, s0 = x0_cache
        ap, bp, op, rp, sp = self.relax(
            g1, g2, target_idx=yt, beta=+b_val,
            x_init=(a0, b0, o0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol,
        )
        am, bm, om, rm, sm = self.relax(
            g1, g2, target_idx=yt, beta=-b_val,
            x_init=(a0, b0, o0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol,
        )
        denom = 2.0 * b_val * B
        gW = -(op.T @ bp - om.T @ bm) / denom

        ap_c = ap.reshape(B, self.n_ch, self.d_ch)
        am_c = am.reshape(B, self.n_ch, self.d_ch)
        bp_c = bp.reshape(B, self.n_ch, self.d_ch)
        bm_c = bm.reshape(B, self.n_ch, self.d_ch)
        gu_s = -self.K1 * (ap_c - am_c) / (2.0 * b_val)
        gM_s = -self.K2 * (
            np.einsum("sci,scj->scij", bp_c, ap_c) - np.einsum("sci,scj->scij", bm_c, am_c)
        ) / (2.0 * b_val)

        gU = np.zeros((self.n_symbols, self.n_ch, self.d_ch), dtype=np.float64)
        gM = np.zeros((self.n_symbols, self.n_ch, self.d_ch, self.d_ch), dtype=np.float64)
        for s in range(self.n_symbols):
            m1 = (g1 == s)
            if np.any(m1):
                gU[s] = np.sum(gu_s[m1], axis=0) / B
            m2 = (g2 == s)
            if np.any(m2):
                gM[s] = np.sum(gM_s[m2], axis=0) / B

        if self.transport in ("SO3", "SO4"):
            gR = gM
        elif self.transport == "SU2":
            gR = mat4_grad_to_quat(gM)
        elif self.transport == "U1":
            gR = mat2_grad_to_u1(gM)
        else:
            raise ValueError(self.transport)

        return {
            "gW": gW, "gU": gU, "gR": gR,
            "free_res": float(r0), "pos_res": float(rp), "neg_res": float(rm),
            "free_steps": int(s0), "pos_steps": int(sp), "neg_steps": int(sm),
        }

    def project_tangent_U(self, U: np.ndarray, gU: np.ndarray) -> np.ndarray:
        return gU - np.sum(gU * U, axis=-1, keepdims=True) * U

    def retract_U(self, U: np.ndarray, step: np.ndarray) -> np.ndarray:
        return vec_normalize(U - step)

    def project_tangent_R(self, R: np.ndarray, gR: np.ndarray) -> np.ndarray:
        if self.transport in ("SO3", "SO4"):
            return 0.5 * (gR - R @ np.swapaxes(gR, -2, -1) @ R)
        if self.transport in ("SU2", "U1"):
            return gR - np.sum(gR * R, axis=-1, keepdims=True) * R
        raise ValueError(self.transport)

    def retract_R(self, R: np.ndarray, step: np.ndarray) -> np.ndarray:
        Y = R - step
        if self.transport in ("SO3", "SO4"):
            return polar_retract_so(Y)
        if self.transport in ("SU2", "U1"):
            return vec_normalize(Y)
        raise ValueError(self.transport)

    def adapt_step_target_ep(
        self, g1_idx, g2_idx, y_targets, lr_W, lr_op, wd_W,
        beta=None, tol=PROD_TOL, free_steps=PROD_FREE_STEPS, nudge_steps=PROD_NUDGE_STEPS,
    ) -> float:
        """
        Pure two-phase symmetric Equilibrium Propagation (Scellier & Bengio) with
        canonical quadratic target nudge C(o, y*) = 1/2 ||o - c_{y*}||^2 on observed pairs.
        """
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        yt = np.asarray(y_targets, dtype=np.int64)
        a0, b0, o0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=PROD_DT, max_steps=free_steps, tol=tol)
        preds = np.argmin(self.mouth_energies(o0), axis=-1)
        acc = float(np.mean(preds == yt))
        grads = self.compute_ep_gradients(
            g1, g2, yt, beta=beta,
            dt=PROD_DT, free_steps=free_steps, nudge_steps=nudge_steps, tol=tol,
            x0_cache=(a0, b0, o0, r0, s0),
        )
        nres = max(grads["pos_res"], grads["neg_res"])
        self.free_res_log.append(grads["free_res"]); self.nudge_res_log.append(nres)
        self.free_steps_log.append(grads["free_steps"]); self.nudge_steps_log.append(max(grads["pos_steps"], grads["neg_steps"]))
        if grads["free_res"] >= tol: self.free_cap_hits += 1
        if nres >= tol: self.nudge_cap_hits += 1

        self.W = self.W - lr_W * (grads["gW"] / self.gram_W + wd_W * self.W)
        gU_tan = self.project_tangent_U(self.U, grads["gU"])
        gR_tan = self.project_tangent_R(self.R, grads["gR"] / self.gram_R)
        self.U = self.retract_U(self.U, lr_op * gU_tan)
        self.R = self.retract_R(self.R, lr_op * gR_tan)
        return acc

    def manifold_integrity(self) -> dict:
        u_err = float(np.max(np.abs(np.linalg.norm(self.U, axis=-1) - 1.0)))
        R_real = self.materialize_R_real()
        I_d = np.eye(self.d_ch, dtype=np.float64)
        orth_err = float(np.max(np.abs(np.swapaxes(R_real, -2, -1) @ R_real - I_d)))
        dets = np.linalg.det(R_real)
        det_err = float(np.max(np.abs(dets - 1.0)))
        min_det_real = float(np.min(dets))
        max_spec = float(max(np.max(np.linalg.svd(R_real, compute_uv=False)), np.max(np.linalg.norm(self.U, axis=-1))))
        return {
            "max_u_norm_err": u_err,
            "max_orth_err": orth_err,
            "max_det_err": det_err,
            "min_det_real": min_det_real,
            "max_op_spec_norm": max_spec,
        }


# =============================================================================
# Diagnostics: Joint Same-Channel Homomorphism & C1 Antipodality
# =============================================================================

def compute_homomorphism_diagnostics(system: OctahedralTransportEP, table: np.ndarray, group_name: str) -> dict:
    """
    Compute gauge-invariant anti-homomorphism residuals AND faithfulness/quotient witnesses
    on the EXACT SAME channel c:
      - On `2T`: center_trace = Tr(R_hat(z))/d_ch;
          * Faithful lift:   opt_res < 0.25 AND center_trace < -0.50 (z -> -I)
          * Quotient hom:    opt_res < 0.25 AND center_trace > +0.50 (z -> +I; A_4 if comm_norm > 0.50!)
      - On `S_4`: v4_dev_norm = min_{v in V_4 \\ {e}} ||R_hat(v) - I_d||_F / sqrt(d_ch);
          * Faithful lift:   opt_res < 0.25 AND v4_dev_norm > 0.50 (ker = {e} since V_4 is the unique minimal normal subgroup!)
          * Quotient hom:    opt_res < 0.25 AND v4_dev_norm <= 0.50 (ker >= V_4: S_3 or abelian sgn)
    """
    N = table.shape[0]
    N2 = float(N * N)
    d = system.d_ch
    sqrt_d = float(np.sqrt(float(d)))
    I_d = np.eye(d, dtype=np.float64)
    z_idx = group_z_idx(group_name)
    R_all = system.materialize_R_real()  # (N, n_ch, d, d)

    per_channel = []
    for c in range(system.n_ch):
        Rc = R_all[:, c, :, :]  # (N, d, d)
        rms_frob = float(np.sqrt(np.mean(np.sum(Rc * Rc, axis=(-2, -1)))))
        R_hat = np.einsum("ij,gjk->gik", Rc[0].T, Rc)  # gauge-fixed so R_hat(e) = I_d
        Rh_Rg = np.einsum("hij,gjk->ghik", R_hat, R_hat)
        Rg_Rh = np.einsum("gij,hjk->ghik", R_hat, R_hat)
        R_gh = R_hat[table]
        orth_anti = float(np.mean(np.linalg.norm(Rh_Rg - R_gh, axis=(-2, -1))))
        comm_norm = float(np.mean(np.linalg.norm(Rg_Rh - Rh_Rg, axis=(-2, -1))))
        z_tr = float(np.trace(R_hat[z_idx]) / float(d)) if z_idx is not None else None
        v4_dev = (
            float(min(np.linalg.norm(R_hat[v] - I_d) / sqrt_d for v in S4_V4_NONID))
            if group_name == "S_4"
            else None
        )

        # Closed-form exact optimal-gauge anti-homomorphism fit on SO(d):
        # G_anti = (1/N^2) sum_{g,h} Rc[h]^T Rc[T[g,h]] Rc[g]^T
        Rc_gh = Rc[table]
        G_anti = np.einsum("hai,ghab,gjb->ij", Rc, Rc_gh, Rc) / N2
        pred = np.einsum("hip,pq,gqj->ghij", Rc, G_anti, Rc)
        diff = pred - Rc_gh
        opt_rel_anti = float(np.sqrt(np.mean(np.sum(diff * diff, axis=(-2, -1)))) / max(rms_frob, 1e-12))

        if group_name == "2T":
            is_faithful = bool(opt_rel_anti < 0.25 and z_tr is not None and z_tr < -0.50)
            is_quotient = bool(opt_rel_anti < 0.25 and z_tr is not None and z_tr > +0.50)
            is_nonab_quotient = bool(is_quotient and comm_norm > 0.50)
        elif group_name == "S_4":
            is_faithful = bool(opt_rel_anti < 0.25 and v4_dev is not None and v4_dev > 0.50)
            is_quotient = bool(opt_rel_anti < 0.25 and v4_dev is not None and v4_dev <= 0.50)
            is_nonab_quotient = bool(is_quotient and comm_norm > 0.50)
        else:
            is_faithful, is_quotient, is_nonab_quotient = False, False, False

        per_channel.append({
            "ch": int(c),
            "orth_gauge_anti_res": orth_anti,
            "opt_gauge_rel_anti_res": opt_rel_anti,
            "commutator_norm": comm_norm,
            "center_trace": z_tr,
            "v4_dev_norm": v4_dev,
            "is_faithful_lift": is_faithful,
            "is_quotient_hom": is_quotient,
            "is_nonab_quotient_hom": is_nonab_quotient,
        })

    best_ch = min(per_channel, key=lambda x: x["opt_gauge_rel_anti_res"])
    return {
        "per_channel": per_channel,
        "orth_gauge_anti_res_mean": float(np.mean([x["orth_gauge_anti_res"] for x in per_channel])),
        "orth_gauge_anti_res_min": float(np.min([x["orth_gauge_anti_res"] for x in per_channel])),
        "opt_gauge_rel_anti_res_mean": float(np.mean([x["opt_gauge_rel_anti_res"] for x in per_channel])),
        "opt_gauge_rel_anti_res_min": float(best_ch["opt_gauge_rel_anti_res"]),
        "best_channel_idx": int(best_ch["ch"]),
        "best_channel_center_trace": best_ch["center_trace"],
        "best_channel_v4_dev_norm": best_ch["v4_dev_norm"],
        "best_channel_commutator_norm": float(best_ch["commutator_norm"]),
        "commutator_norm_mean": float(np.mean([x["commutator_norm"] for x in per_channel])),
        "center_trace_mean": float(np.mean([x["center_trace"] for x in per_channel])) if z_idx is not None else None,
        "center_trace_min": float(np.min([x["center_trace"] for x in per_channel])) if z_idx is not None else None,
        "v4_dev_norm_max": float(np.max([x["v4_dev_norm"] for x in per_channel])) if group_name == "S_4" else None,
        "has_faithful_lift": bool(any(x["is_faithful_lift"] for x in per_channel)),
        "has_quotient_hom": bool(any(x["is_quotient_hom"] for x in per_channel)),
        "has_nonab_quotient_hom": bool(any(x["is_nonab_quotient_hom"] for x in per_channel)),
    }


def _cos_vec(u: np.ndarray, v: np.ndarray) -> float:
    nu = float(np.linalg.norm(u)); nv = float(np.linalg.norm(v))
    if nu < 1e-12 or nv < 1e-12:
        return 0.0
    return float(np.dot(u, v) / (nu * nv))


def compute_c1_antipodality_diagnostics(
    system: OctahedralTransportEP,
    table: np.ndarray,
    split_dict: dict,
) -> dict:
    N = table.shape[0]
    g1_all = np.repeat(np.arange(N, dtype=np.int64), N)
    g2_all = np.tile(np.arange(N, dtype=np.int64), N)

    ub, Mb = system._materialize_transport_batch(g1_all, g2_all)
    ff_ch = np.einsum("bcij,bcj->bci", Mb, ub.reshape(N * N, system.n_ch, system.d_ch)).reshape(N, N, system.n_ch, system.d_ch)
    ff_flat = ff_ch.reshape(N, N, -1)

    _, b_c0, res_c0, steps_c0 = system.relax_clamped_o0(g1_all, g2_all, max_steps=EVAL_MAX_STEPS, tol=EVAL_TOL)
    b0_flat = b_c0.reshape(N, N, -1)
    wb0_r = (b_c0 @ system.W.T).reshape(N, N, 24)

    _, b_fr, o_fr, res_fr, steps_fr = system.relax(g1_all, g2_all, beta=0.0, max_steps=EVAL_MAX_STEPS, tol=EVAL_TOL)
    bf_flat = b_fr.reshape(N, N, -1)
    of_flat = o_fr.reshape(N, N, 24)

    ho = split_dict["heldout_pairs"]
    rev_nc = split_dict["heldout_is_rev_noncomm"]
    rev_za = split_dict["heldout_is_rev_z_anti"]

    def _agg(pairs):
        if len(pairs) == 0:
            return None
        ff_v, b0_v, wb0_v, bf_v, of_v = [], [], [], [], []
        for g, h in pairs:
            gi, hi = int(g), int(h)
            ff_v.append(_cos_vec(ff_flat[gi, hi], ff_flat[hi, gi]))
            b0_v.append(_cos_vec(b0_flat[gi, hi], b0_flat[hi, gi]))
            wb0_v.append(_cos_vec(wb0_r[gi, hi], wb0_r[hi, gi]))
            bf_v.append(_cos_vec(bf_flat[gi, hi], bf_flat[hi, gi]))
            of_v.append(_cos_vec(of_flat[gi, hi], of_flat[hi, gi]))
        return {
            "n_pairs": int(len(pairs)),
            "ff_cos": float(np.mean(ff_v)),
            "b_o0_cos": float(np.mean(b0_v)),
            "wb_o0_cos": float(np.mean(wb0_v)),
            "b_free_cos": float(np.mean(bf_v)),
            "o_free_cos": float(np.mean(of_v)),
        }

    comm_off = [(g, h) for g in range(N) for h in range(g + 1, N) if int(table[g, h]) == int(table[h, g])]
    return {
        "clamped_o0_res": float(res_c0), "clamped_o0_steps": int(steps_c0),
        "free_res": float(res_fr), "free_steps": int(steps_fr),
        "rev_nc": _agg(ho[rev_nc]),
        "rev_z_anti": _agg(ho[rev_za]),
        "comm_offdiag": _agg(comm_off),
    }


# =============================================================================
# Exact Finite-Difference EP Gradcheck (W, U_tan, R_tan)
# =============================================================================

def _real_inner(A: np.ndarray, B: np.ndarray) -> float:
    return float(np.sum(A * B))


def _loss_scalar(system: OctahedralTransportEP, o_eq: np.ndarray, y_targets: np.ndarray) -> float:
    diff = o_eq - system.codes_r24[y_targets]
    return float(0.5 * np.mean(np.sum(diff * diff, axis=-1)))


def run_ep_gradcheck_on_system(
    system: OctahedralTransportEP,
    regime: str = "ideal",
    checkpoint_label: str = "init",
    n_dirs: int = 10,
    seed: int = 42,
    batch: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
) -> dict:
    rng = np.random.default_rng([20261126, 40699, system.n_symbols, seed])
    N = system.n_symbols
    if batch is None:
        g1 = np.arange(16, dtype=np.int64) % N
        g2 = (np.arange(16, dtype=np.int64) * 5 + 3) % N
        y_targets = rng.integers(0, N, size=16, dtype=np.int64)
        batch_source = f"synthetic_16_N{N}"
    else:
        g1, g2, y_targets = [np.asarray(x, dtype=np.int64) for x in batch]
        batch_source = f"real_train_batch_{len(g1)}_N{N}"

    if regime == "ideal":
        beta, dt, mom, fcap, ncap, tol = 1e-3, IDEAL_DT, IDEAL_MOM, IDEAL_MAX_STEPS, IDEAL_MAX_STEPS, IDEAL_TOL
    elif regime == "finite_beta_prod":
        beta, dt, mom, fcap, ncap, tol = float(system.beta), PROD_DT, PROD_MOM, PROD_FREE_STEPS, PROD_NUDGE_STEPS, PROD_TOL
    else:
        raise ValueError(regime)
    eps = 1e-6

    grads = system.compute_ep_gradients(
        g1, g2, y_targets, beta=beta, dt=dt, mom=mom, free_steps=fcap, nudge_steps=ncap, tol=tol,
    )

    def eval_loss_exact() -> float:
        _, _, o_eq, _, _ = system.relax(g1, g2, beta=0.0, dt=IDEAL_DT, mom=IDEAL_MOM, max_steps=IDEAL_MAX_STEPS, tol=IDEAL_TOL)
        return _loss_scalar(system, o_eq, y_targets)

    blocks = {}
    ep_W = grads["gW"]
    ep_vals, fd_vals = [], []
    W_orig = system.W.copy()
    for _ in range(n_dirs):
        D = rng.standard_normal(W_orig.shape)
        D = D / np.sqrt(max(_real_inner(D, D), 1e-15))
        system.W = W_orig + eps * D; lp = eval_loss_exact()
        system.W = W_orig - eps * D; lm = eval_loss_exact()
        system.W = W_orig.copy()
        fd_vals.append((lp - lm) / (2.0 * eps))
        ep_vals.append(_real_inner(ep_W, D))
    ep_v = np.array(ep_vals); fd_v = np.array(fd_vals)
    blocks["W"] = {
        "n_dirs": n_dirs,
        "cosine": float(np.dot(ep_v, fd_v) / max(np.linalg.norm(ep_v) * np.linalg.norm(fd_v), 1e-15)),
        "rel_err": float(np.linalg.norm(ep_v - fd_v) / max(np.linalg.norm(fd_v), 1e-15)),
    }

    for bname, attr, g_amb, proj_fn, retr_fn in [
        ("U_tan", "U", grads["gU"], system.project_tangent_U, system.retract_U),
        ("R_tan", "R", grads["gR"], system.project_tangent_R, system.retract_R),
    ]:
        X_orig = getattr(system, attr).copy()
        g_tan = proj_fn(X_orig, g_amb)
        ep_vals, fd_vals = [], []
        for _ in range(n_dirs):
            D = proj_fn(X_orig, rng.standard_normal(X_orig.shape))
            D = D / np.sqrt(max(_real_inner(D, D), 1e-15))
            setattr(system, attr, retr_fn(X_orig, -eps * D)); lp = eval_loss_exact()
            setattr(system, attr, retr_fn(X_orig, +eps * D)); lm = eval_loss_exact()
            setattr(system, attr, X_orig.copy())
            fd_vals.append((lp - lm) / (2.0 * eps))
            ep_vals.append(_real_inner(g_tan, D))
        ep_v = np.array(ep_vals); fd_v = np.array(fd_vals)
        blocks[bname] = {
            "n_dirs": n_dirs,
            "cosine": float(np.dot(ep_v, fd_v) / max(np.linalg.norm(ep_v) * np.linalg.norm(fd_v), 1e-15)),
            "rel_err": float(np.linalg.norm(ep_v - fd_v) / max(np.linalg.norm(fd_v), 1e-15)),
        }

    return {
        "arm": system.arm, "n_symbols": N, "transport": system.transport, "n_ch": system.n_ch, "d_ch": system.d_ch,
        "checkpoint": checkpoint_label, "batch_source": batch_source, "regime": regime,
        "beta": beta, "tol": tol,
        "free_res": grads["free_res"], "pos_res": grads["pos_res"], "neg_res": grads["neg_res"],
        "free_steps": grads["free_steps"], "pos_steps": grads["pos_steps"], "neg_steps": grads["neg_steps"],
        "manifold": system.manifold_integrity(),
        "blocks": blocks,
    }


if __name__ == "__main__":
    import time
    from oct24_group_tasks import make_shared_codebook

    print("=== Verifying Exact EP Gradchecks & Manifold Integrity Across ALL 4 Lie Groups ===")
    cb = make_shared_codebook(42, 24)
    t0 = time.time()
    for arm in PRIMARY_ARMS:
        m = OctahedralTransportEP(arm, cb, seed=42, n_symbols=24, w_init_scale=0.25)
        mi = m.manifold_integrity()
        gc_id = run_ep_gradcheck_on_system(m, "ideal", "init", n_dirs=10, seed=42)
        gc_pr = run_ep_gradcheck_on_system(m, "finite_beta_prod", "init", n_dirs=10, seed=42)
        id_c = min(v["cosine"] for v in gc_id["blocks"].values())
        id_r = max(v["rel_err"] for v in gc_id["blocks"].values())
        pr_c = min(v["cosine"] for v in gc_pr["blocks"].values())
        pr_r = max(v["rel_err"] for v in gc_pr["blocks"].values())
        print(
            f"{arm:8s} ({m.transport:3s}, d={m.d_ch}, D={m.D_t2:2d}, lie={m.n_ch*m.lie_dim_per_ch:2d}, rk={m.n_ch*m.rank_per_ch}) | "
            f"ideal: cos>={id_c:.7f} rel<={id_r:.6f} | prod: cos>={pr_c:.6f} rel<={pr_r:.5f} | "
            f"orth<={mi['max_orth_err']:.1e} det_err<={mi['max_det_err']:.1e}"
        )
        assert id_c >= 0.99999 and id_r <= 1e-3, f"Ideal gradcheck failed on {arm}: {gc_id}"
        assert pr_c >= GRADCHECK_COS_THRESHOLD and pr_r <= GRADCHECK_REL_THRESHOLD, f"Prod gradcheck failed on {arm}: {gc_pr}"
        assert mi["max_orth_err"] < 1e-12 and mi["max_det_err"] < 1e-12
    print(f"ALL 4 LIE GROUPS PASSED STRICT GRADCHECK & MANIFOLD INTEGRITY in {time.time() - t0:.2f}s!")
