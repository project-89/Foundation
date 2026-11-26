"""
Living Mind Physics Experiment 1: Rank-Matched Lie-Group Control (`nonabelian_rank_control/`)
Tight-Tolerance EP Engine for the Exact 2x2 Rank-Matched + Abelian Control Design
at fixed neutral unconstrained readout (`R_lin` for SU(2)/SO(4); `U1_lin` for U(1)):

  Rank = 4 family (4 commuting phases total):
    1. SU2_ch4__R_lin  : 4 channels of SU(2), rank=4, R Lie-dim=12, D_T2=16
    2. SO4_ch2__R_lin  : 2 channels of SO(4), rank=4, R Lie-dim=12, D_T2=8   [EXACT rank & R-dim match!]
    3. U1_ch4          : 4 channels of U(1),  rank=4, R Lie-dim=4,  D_T2=8   [Abelian rank-4 control]

  Rank = 8 family (8 commuting phases total):
    4. SU2_ch8__R_lin  : 8 channels of SU(2), rank=8, R Lie-dim=24, D_T2=32
    5. SO4_ch4__R_lin  : 4 channels of SO(4), rank=8, R Lie-dim=24, D_T2=16  [EXACT rank & R-dim match!]
    6. U1_ch8          : 8 channels of U(1),  rank=8, R Lie-dim=8,  D_T2=16  [Abelian rank-8 control]

Reuses the exact proven EP physics from `d392_nonabelian_so4_centerpiece/ep_centerpiece.py`:
  - `tol = 1e-6`, `beta = 0.01`, `free_steps = 2500`, `nudge_steps = 2500`, `eval_max_steps = 3000`
  - Exact ambient-metric embedding-Gram normalization (SU2 -> 4.0, SO4 -> 1.0, U1 -> 1.0; R_lin/U1_lin -> 1.0)
  - Exact Kabsch/SVD polar retraction onto SO(4) (`det = +1`) & Riemannian tangent projection
  - Exact per-sweep cap-hit counters (`free_cap_hits`, `nudge_cap_hits`)
  - Exact hidden-state `b(g,h)` vs `b(h,g)` and mouth-state `o(g,h)` vs `o(h,g)` antipodality diagnostics
  - Pure NumPy + Numba classical damped inertial oscillator physics (no neural networks, no backprop).
"""
from __future__ import annotations

import os

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/nonabelian_rank_control"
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


# =============================================================================
# Arm Registry (Exact Rank-4 & Rank-8 Matched Design)
# =============================================================================

ARM_SPECS: dict[str, dict] = {
    "SU2_ch4__R_lin": {"transport": "SU2", "n_ch": 4, "readout": "R_lin",  "rank_per_ch": 1, "lie_dim_per_ch": 3},
    "SO4_ch2__R_lin": {"transport": "SO4", "n_ch": 2, "readout": "R_lin",  "rank_per_ch": 2, "lie_dim_per_ch": 6},
    "U1_ch4":         {"transport": "U1",  "n_ch": 4, "readout": "U1_lin", "rank_per_ch": 1, "lie_dim_per_ch": 1},
    "SU2_ch8__R_lin": {"transport": "SU2", "n_ch": 8, "readout": "R_lin",  "rank_per_ch": 1, "lie_dim_per_ch": 3},
    "SO4_ch4__R_lin": {"transport": "SO4", "n_ch": 4, "readout": "R_lin",  "rank_per_ch": 2, "lie_dim_per_ch": 6},
    "U1_ch8":         {"transport": "U1",  "n_ch": 8, "readout": "U1_lin", "rank_per_ch": 1, "lie_dim_per_ch": 1},
}

ALL_ARMS: list[str] = list(ARM_SPECS.keys())

GRAM_FACTOR_R = {
    "SU2": 4.0,
    "SO4": 1.0,
    "U1": 1.0,
}

GRAM_FACTOR_W = {
    "R_lin": 1.0,
    "U1_lin": 1.0,
}


def arm_name(transport: str, n_ch: int, readout: str) -> str:
    if transport == "U1":
        return f"U1_ch{int(n_ch)}"
    return f"{transport}_ch{int(n_ch)}__{readout}"


# =============================================================================
# Exact Manifolds & Embeddings: SU(2) < SO(4) on R^4
# =============================================================================

def q_normalize(q: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    n = np.linalg.norm(q, axis=-1, keepdims=True)
    return q / np.maximum(n, eps)


def polar_retract_so4(Y: np.ndarray) -> np.ndarray:
    """
    Exact SVD polar retraction onto SO(4) (det = +1) via Kabsch/Umeyama sign correction
    on the smallest singular vector whenever det(U V^T) < 0. Input/output shape: (..., 4, 4).
    """
    U, _, Vt = np.linalg.svd(Y)
    M = U @ Vt
    det = np.linalg.det(M)
    neg = det < 0.0
    if np.any(neg):
        U_fix = U.copy()
        U_fix[neg, :, -1] *= -1.0
        M = U_fix @ Vt
    return M


def random_haar_so4(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    """Exact Haar-uniform random matrices on SO(4) with det = +1."""
    Z = rng.standard_normal(shape + (4, 4))
    Q, R = np.linalg.qr(Z)
    diag = np.diagonal(R, axis1=-2, axis2=-1)
    sgn = np.where(diag >= 0.0, 1.0, -1.0)
    Q = (Q * sgn[..., None, :]).astype(np.float64)
    det = np.linalg.det(Q)
    neg = det < 0.0
    if np.any(neg):
        Q[neg, :, -1] *= -1.0
    return Q


def quat_to_mat4(q: np.ndarray) -> np.ndarray:
    """
    Exact embedding Phi_C(Psi(q)) in M_4(R) for quaternion q = (q0, q1, q2, q3).
    Gram matrix: ||quat_to_mat4(q)||_F^2 == 4 * ||q||_2^2.
    For ||q|| = 1, quat_to_mat4(q) in Phi_C(SU(2)) < SO(4).
    """
    q0, q1, q2, q3 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    out = np.empty(q.shape[:-1] + (4, 4), dtype=np.float64)
    out[..., 0, 0] = q0;  out[..., 0, 1] = -q1; out[..., 0, 2] = q2;  out[..., 0, 3] = -q3
    out[..., 1, 0] = q1;  out[..., 1, 1] = q0;  out[..., 1, 2] = q3;  out[..., 1, 3] = q2
    out[..., 2, 0] = -q2; out[..., 2, 1] = -q3; out[..., 2, 2] = q0;  out[..., 2, 3] = q1
    out[..., 3, 0] = q3;  out[..., 3, 1] = -q2; out[..., 3, 2] = -q1; out[..., 3, 3] = q0
    return out


def mat4_grad_to_quat(G: np.ndarray) -> np.ndarray:
    """Exact chain-rule adjoint of quat_to_mat4: G (..., 4, 4) -> gq (..., 4)."""
    g0 = G[..., 0, 0] + G[..., 1, 1] + G[..., 2, 2] + G[..., 3, 3]
    g1 = -G[..., 0, 1] + G[..., 1, 0] + G[..., 2, 3] - G[..., 3, 2]
    g2 = G[..., 0, 2] + G[..., 1, 3] - G[..., 2, 0] - G[..., 3, 1]
    g3 = -G[..., 0, 3] + G[..., 1, 2] - G[..., 2, 1] + G[..., 3, 0]
    return np.stack([g0, g1, g2, g3], axis=-1)


# =============================================================================
# Unified BLAS-Accelerated Numba Damped Inertial Oscillator Relaxation Kernels
# =============================================================================

@njit(cache=True)
def _nb_relax_r4_unified(
    a_init, b_init, o_init, ub, Mb, W, Wt, cc, rew,
    has_nudge, beta, neg_scale, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
):
    """
    Unified damped inertial oscillator relaxation kernel shared BIT-FOR-BIT across
    all R^4-channel arms (SU2_ch4, SO4_ch2, SU2_ch8, SO4_ch4).
    Supports arbitrary n_ch = D_t2 // 4 with exact per-sample early freezing once ||f_s||_inf < tol.
    """
    B = a_init.shape[0]
    D_t2 = a_init.shape[1]
    D_out = o_init.shape[1]
    n_ch = D_t2 // 4
    n_out = D_out // 4

    a = a_init.copy()
    b = b_init.copy()
    o = o_init.copy()
    va = np.zeros((B, D_t2), dtype=np.float64)
    vb = np.zeros((B, D_t2), dtype=np.float64)
    vo = np.zeros((B, D_out), dtype=np.float64)
    fa = np.empty((B, D_t2), dtype=np.float64)
    fb = np.empty((B, D_t2), dtype=np.float64)
    fo = np.empty((B, D_out), dtype=np.float64)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)

    res = 1e9
    steps_used = max_steps
    bn = beta * neg_scale
    n_done = 0

    for step in range(max_steps):
        ow = o @ W    # (B, D_t2)
        bw = b @ Wt   # (B, D_out)
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res:
                    res = s_res[s]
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
                    mtb = (
                        Mb[s, c, 0, i] * b0 + Mb[s, c, 1, i] * b1
                        + Mb[s, c, 2, i] * b2 + Mb[s, c, 3, i] * b3
                    )
                    ma = (
                        Mb[s, c, i, 0] * a0 + Mb[s, c, i, 1] * a1
                        + Mb[s, c, i, 2] * a2 + Mb[s, c, i, 3] * a3
                    )
                    f_a = ga * a[s, ci] + K1 * ub[s, ci] + K2 * mtb
                    f_b = gb * b[s, ci] + K2 * ma + ow[s, ci]
                    fa[s, ci] = f_a
                    fb[s, ci] = f_b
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
                        if rw == 1:
                            f_o -= beta * (o[s, lk] - cc[s, lk])
                        else:
                            f_o -= bn * cc[s, lk]
                    fo[s, lk] = f_o
                    if abs(f_o) > rs: rs = abs(f_o)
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
                va[s, i] = nva
                vb[s, i] = nvb
                a[s, i] += nva
                b[s, i] += nvb
            for k in range(D_out):
                nvo = m_eff * vo[s, k] + dt * fo[s, k]
                vo[s, k] = nvo
                o[s, k] += nvo

    return a, b, o, res, steps_used


@njit(cache=True)
def _nb_relax_u1_fast(
    a_init, b_init, o_init, Ub, Rb, W_conj, Wt, cc, rew,
    has_nudge, beta, neg_scale, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
):
    """
    Commutative U(1) damped inertial oscillator relaxation (R^2-pair quartic),
    supporting arbitrary n_ch (4 or 8), with identical per-sample exact early freezing.
    """
    B = a_init.shape[0]
    n_ch = a_init.shape[1]
    n_out = o_init.shape[1]
    a = a_init.copy()
    b = b_init.copy()
    o = o_init.copy()
    va = np.zeros((B, n_ch), dtype=np.complex128)
    vb = np.zeros((B, n_ch), dtype=np.complex128)
    vo = np.zeros((B, n_out), dtype=np.complex128)
    fa = np.empty((B, n_ch), dtype=np.complex128)
    fb = np.empty((B, n_ch), dtype=np.complex128)
    fo = np.empty((B, n_out), dtype=np.complex128)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)
    res = 1e9
    steps_used = max_steps
    bn = beta * neg_scale
    n_done = 0

    for step in range(max_steps):
        ow = o @ W_conj   # (B, n_ch)
        bw = b @ Wt       # (B, n_out)
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res:
                    res = s_res[s]
                continue
            rw = rew[s] if has_nudge else 0
            rs = 0.0
            for c in range(n_ch):
                xa = a[s, c]; yb = b[s, c]
                rc = K2 * Rb[s, c]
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
                    if rw == 1:
                        f_o -= beta * (zo - cc[s, l])
                    else:
                        f_o -= bn * cc[s, l]
                fo[s, l] = f_o
                if abs(f_o.real) > rs: rs = abs(f_o.real)
                if abs(f_o.imag) > rs: rs = abs(f_o.imag)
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
            for c in range(n_ch):
                dot_vf += (
                    va[s, c].real * fa[s, c].real + va[s, c].imag * fa[s, c].imag
                    + vb[s, c].real * fb[s, c].real + vb[s, c].imag * fb[s, c].imag
                )
            for l in range(n_out):
                dot_vf += vo[s, l].real * fo[s, l].real + vo[s, l].imag * fo[s, l].imag
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for c in range(n_ch):
                nva = m_eff * va[s, c] + dt * fa[s, c]
                nvb = m_eff * vb[s, c] + dt * fb[s, c]
                va[s, c] = nva
                vb[s, c] = nvb
                a[s, c] += nva
                b[s, c] += nvb
            for l in range(n_out):
                nvo = m_eff * vo[s, l] + dt * fo[s, l]
                vo[s, l] = nvo
                o[s, l] += nvo

    return a, b, o, res, steps_used


# =============================================================================
# Unified Rank-Control EP Module (6 Arms: SU2_ch4, SO4_ch2, U1_ch4, SU2_ch8, SO4_ch4, U1_ch8)
# =============================================================================

class RankControlTransportEP:
    """
    Two-phase symmetric EP transport module for the 6-arm Rank-Matched Lie-Group Control.
    All non-Abelian arms share the exact neutral unconstrained R_lin readout and unified R^4 kernel;
    Abelian U(1) arms use U1_lin and the R^2-pair kernel.
    """

    def __init__(
        self,
        arm: str,
        codebook_r32: np.ndarray,
        seed: int,
        n_symbols: int = 8,
        K1: float = 1.0,
        K2: float = 1.0,
        beta: float = PROD_BETA,
        neg_scale: float = 0.35,
        mouth_temp: float = 0.10,
        w_init_scale: float = 0.12,
    ):
        assert arm in ARM_SPECS, f"Unknown arm: {arm}"
        spec = ARM_SPECS[arm]
        self.arm = arm
        self.transport = str(spec["transport"])
        self.n_ch = int(spec["n_ch"])
        self.readout = str(spec["readout"])
        self.rank_per_ch = int(spec["rank_per_ch"])
        self.lie_dim_per_ch = int(spec["lie_dim_per_ch"])
        self.n_symbols = int(n_symbols)
        self.K1 = float(K1)
        self.K2 = float(K2)
        self.beta = float(beta)
        self.neg_scale = float(neg_scale)
        self.mouth_temp = float(mouth_temp)
        self.gram_R = float(GRAM_FACTOR_R[self.transport])
        self.gram_W = float(GRAM_FACTOR_W[self.readout])

        tag = sum((i + 1) * ord(c) for i, c in enumerate(arm))
        self.rng = np.random.default_rng([20261125, 31011, int(seed), tag, self.n_ch * 23])

        self.codes_r32 = np.ascontiguousarray(codebook_r32, dtype=np.float64)
        self.n_classes, self.real_mouth_dim = self.codes_r32.shape
        assert self.real_mouth_dim == 32
        self.n_out_4d = 8

        self.free_res_log: list[float] = []
        self.nudge_res_log: list[float] = []
        self.free_steps_log: list[int] = []
        self.nudge_steps_log: list[int] = []
        self.eval_res_log: list[float] = []
        self.eval_steps_log: list[int] = []
        self.free_cap_hits: int = 0
        self.nudge_cap_hits: int = 0

        # --- Initialize Transport Operators (U, R) ---
        if self.transport == "U1":
            ang_u = self.rng.uniform(0.0, 2.0 * np.pi, size=(n_symbols, self.n_ch))
            ang_r = self.rng.uniform(0.0, 2.0 * np.pi, size=(n_symbols, self.n_ch))
            self.U = np.exp(1j * ang_u).astype(np.complex128)
            self.R = np.exp(1j * ang_r).astype(np.complex128)
        else:
            self.U = q_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))
            if self.transport == "SU2":
                self.R = q_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))
            elif self.transport == "SO4":
                self.R = random_haar_so4(self.rng, (n_symbols, self.n_ch))
            else:
                raise ValueError(f"Unexpected transport: {self.transport}")

        # --- Initialize Readout W (matched variance scaling 1/sqrt(D_T2)) ---
        if self.readout == "R_lin":
            self.n_out = self.n_out_4d
            self.W = (w_init_scale / np.sqrt(4 * self.n_ch)) * self.rng.standard_normal((self.n_out, self.n_ch, 4, 4))
        elif self.readout == "U1_lin":
            self.n_out = self.real_mouth_dim // 2
            c_pair = self.codes_r32.reshape(self.n_classes, self.n_out, 2)
            self.codes_u1 = np.ascontiguousarray(c_pair[..., 0] + 1j * c_pair[..., 1])
            sc = w_init_scale / np.sqrt(2 * self.n_ch)
            self.W = sc * (
                self.rng.standard_normal((self.n_out, self.n_ch))
                + 1j * self.rng.standard_normal((self.n_out, self.n_ch))
            )
        else:
            raise ValueError(f"Unexpected readout: {self.readout}")

    def param_counts(self) -> dict:
        max_torus_rank = self.n_ch * self.rank_per_ch
        r_lie_dim_per_sym = self.n_ch * self.lie_dim_per_ch
        if self.transport == "U1":
            u_dof_per_sym = self.n_ch * 1
            t2_dim = 2 * self.n_ch
            w_params = 2 * self.n_out * self.n_ch
        else:
            u_dof_per_sym = self.n_ch * 3
            t2_dim = 4 * self.n_ch
            w_params = 16 * self.n_out * self.n_ch
        op_dof_total = self.n_symbols * (u_dof_per_sym + r_lie_dim_per_sym)
        return {
            "arm": self.arm,
            "transport": self.transport,
            "readout": self.readout,
            "n_ch": self.n_ch,
            "max_torus_rank": max_torus_rank,
            "r_lie_dim_per_sym": r_lie_dim_per_sym,
            "u_dof_per_sym": u_dof_per_sym,
            "t2_real_dim": t2_dim,
            "mouth_real_dim": self.real_mouth_dim,
            "op_dof_total": op_dof_total,
            "w_params": w_params,
            "total_params": op_dof_total + w_params,
            "gram_R": self.gram_R,
            "gram_W": self.gram_W,
        }

    def materialize_R_mat4(self) -> np.ndarray:
        """Return all transport operators R(g) as (n_symbols, n_ch, 4, 4) float64 matrices in M_4(R)."""
        if self.transport == "SU2":
            return np.ascontiguousarray(quat_to_mat4(self.R), dtype=np.float64)
        elif self.transport == "SO4":
            return np.ascontiguousarray(self.R, dtype=np.float64)
        raise ValueError("materialize_R_mat4 not defined for U1")

    def _materialize_W_real(self) -> np.ndarray:
        """Materialize readout W as exact (32, 4*n_ch) float64 matrix for the unified R^4 kernel."""
        W_blk = self.W  # (8, n_ch, 4, 4)
        return np.ascontiguousarray(
            W_blk.transpose(0, 2, 1, 3).reshape(4 * self.n_out, 4 * self.n_ch),
            dtype=np.float64,
        )

    def _materialize_transport_batch(self, g1: np.ndarray, g2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        B = len(g1)
        ub = np.ascontiguousarray(self.U[g1].reshape(B, 4 * self.n_ch), dtype=np.float64)
        if self.transport == "SU2":
            Mb = np.ascontiguousarray(quat_to_mat4(self.R[g2]), dtype=np.float64)
        else:
            Mb = np.ascontiguousarray(self.R[g2], dtype=np.float64)
        return ub, Mb

    def _mouth_to_r32(self, o: np.ndarray) -> np.ndarray:
        B = o.shape[0]
        if self.transport == "U1":
            out = np.empty((B, self.n_out, 2), dtype=np.float64)
            out[..., 0] = o.real
            out[..., 1] = o.imag
            return out.reshape(B, self.real_mouth_dim)
        return o.reshape(B, self.real_mouth_dim)

    def _hidden_to_real_ch(self, x: np.ndarray) -> np.ndarray:
        """Return hidden state (a or b) in shape (B, n_ch, ch_dim) float64."""
        B = x.shape[0]
        if self.transport == "U1":
            out = np.empty((B, self.n_ch, 2), dtype=np.float64)
            out[..., 0] = x.real
            out[..., 1] = x.imag
            return out
        return x.reshape(B, self.n_ch, 4)

    def relax(
        self,
        g1_idx: np.ndarray,
        g2_idx: np.ndarray,
        chosen_idx: np.ndarray | None = None,
        rewards: np.ndarray | None = None,
        beta: float = 0.0,
        neg_scale: float | None = None,
        x_init: tuple | None = None,
        dt: float = PROD_DT,
        mom: float = PROD_MOM,
        max_steps: int = PROD_FREE_STEPS,
        tol: float = PROD_TOL,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, float, int]:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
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
            W_conj = np.ascontiguousarray(np.conj(self.W), dtype=np.complex128)
            Wt = np.ascontiguousarray(self.W.T, dtype=np.complex128)
            return _nb_relax_u1_fast(
                a0, b0, o0, Ub, Rb, W_conj, Wt, cc, rw,
                has_nudge, float(beta), ns, self.K1, self.K2, TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
            )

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
        return _nb_relax_r4_unified(
            a0, b0, o0, ub, Mb, W_mat, Wt, cc, rw,
            has_nudge, float(beta), ns, self.K1, self.K2, TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
        )

    def mouth_energies(self, o: np.ndarray) -> np.ndarray:
        """Exact Euclidean distance^2 / (2 * n_out_4d) in shared R^32 space -> (B, 8)."""
        o_r = self._mouth_to_r32(o)
        diff = o_r[:, None, :] - self.codes_r32[None, :, :]
        return 0.5 * np.sum(diff * diff, axis=-1) / float(self.n_out_4d)

    def predict(
        self,
        g1_idx: np.ndarray,
        g2_idx: np.ndarray,
        tol: float = EVAL_TOL,
        max_steps: int = EVAL_MAX_STEPS,
        log_eval: bool = True,
    ) -> np.ndarray:
        _, _, o_eq, res, steps = self.relax(g1_idx, g2_idx, beta=0.0, max_steps=max_steps, tol=tol)
        if log_eval:
            self.eval_res_log.append(float(res))
            self.eval_steps_log.append(int(steps))
        e = self.mouth_energies(o_eq)
        return np.argmin(e, axis=-1).astype(np.int64)

    def sample_actions(self, o_eq: np.ndarray, temp: float | None = None) -> np.ndarray:
        T = self.mouth_temp if temp is None else float(temp)
        e = self.mouth_energies(o_eq)
        logits = -(e - np.min(e, axis=-1, keepdims=True)) / max(T, 1e-6)
        probs = np.exp(logits)
        probs /= np.sum(probs, axis=-1, keepdims=True)
        cdf = np.cumsum(probs, axis=-1)
        u = self.rng.random(len(o_eq))[:, None]
        return np.argmax(u <= cdf, axis=-1).astype(np.int64)

    def compute_ep_gradients(
        self,
        g1_idx: np.ndarray,
        g2_idx: np.ndarray,
        chosen: np.ndarray,
        rewards: np.ndarray,
        beta: float | None = None,
        neg_scale: float | None = None,
        dt: float = PROD_DT,
        mom: float = PROD_MOM,
        free_steps: int = PROD_FREE_STEPS,
        nudge_steps: int = PROD_NUDGE_STEPS,
        tol: float = PROD_TOL,
        x0_cache: tuple | None = None,
    ) -> dict:
        """Exact two-phase symmetric EP chain-rule gradients (gW, gU, gR) for all 6 arms."""
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        B = len(g1)
        b_val = self.beta if beta is None else float(beta)
        ns = self.neg_scale if neg_scale is None else float(neg_scale)

        if x0_cache is None:
            a0, b0, o0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=dt, mom=mom, max_steps=free_steps, tol=tol)
        else:
            a0, b0, o0, r0, s0 = x0_cache

        ap, bp, op, rp, sp = self.relax(
            g1, g2, chosen_idx=chosen, rewards=rewards, beta=+b_val, neg_scale=ns,
            x_init=(a0, b0, o0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol,
        )
        am, bm, om, rm, sm = self.relax(
            g1, g2, chosen_idx=chosen, rewards=rewards, beta=-b_val, neg_scale=ns,
            x_init=(a0, b0, o0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol,
        )
        denom = 2.0 * b_val * B

        if self.transport == "U1":
            gW = -(op.T @ np.conj(bp) - om.T @ np.conj(bm)) / denom
            gU_s = -self.K1 * (ap - am) / (2.0 * b_val)
            gR_s = -self.K2 * (bp * np.conj(ap) - bm * np.conj(am)) / (2.0 * b_val)
            gU = np.zeros_like(self.U)
            gR = np.zeros_like(self.R)
            for s in range(self.n_symbols):
                m1 = (g1 == s)
                if np.any(m1):
                    gU[s] = np.sum(gU_s[m1], axis=0) / B
                m2 = (g2 == s)
                if np.any(m2):
                    gR[s] = np.sum(gR_s[m2], axis=0) / B
        else:
            gW_mat = -(op.T @ bp - om.T @ bm) / denom  # (32, 4*n_ch)
            gW_blk = gW_mat.reshape(self.n_out, 4, self.n_ch, 4).transpose(0, 2, 1, 3)
            gW = np.ascontiguousarray(gW_blk)         # (n_out, n_ch, 4, 4)

            ap4 = ap.reshape(B, self.n_ch, 4)
            am4 = am.reshape(B, self.n_ch, 4)
            bp4 = bp.reshape(B, self.n_ch, 4)
            bm4 = bm.reshape(B, self.n_ch, 4)

            gu_s = -self.K1 * (ap4 - am4) / (2.0 * b_val)
            gM_s = -self.K2 * (
                np.einsum("sci,scj->scij", bp4, ap4)
                - np.einsum("sci,scj->scij", bm4, am4)
            ) / (2.0 * b_val)

            gu_sym = np.zeros((self.n_symbols, self.n_ch, 4), dtype=np.float64)
            gM_sym = np.zeros((self.n_symbols, self.n_ch, 4, 4), dtype=np.float64)
            for s in range(self.n_symbols):
                m1 = (g1 == s)
                if np.any(m1):
                    gu_sym[s] = np.sum(gu_s[m1], axis=0) / B
                m2 = (g2 == s)
                if np.any(m2):
                    gM_sym[s] = np.sum(gM_s[m2], axis=0) / B

            gU = gu_sym
            if self.transport == "SU2":
                gR = mat4_grad_to_quat(gM_sym)
            else:  # SO4
                gR = gM_sym

        return {
            "gW": gW,
            "gU": gU,
            "gR": gR,
            "free_res": float(r0),
            "pos_res": float(rp),
            "neg_res": float(rm),
            "free_steps": int(s0),
            "pos_steps": int(sp),
            "neg_steps": int(sm),
        }

    def project_tangent_U(self, U: np.ndarray, gU: np.ndarray) -> np.ndarray:
        if self.transport == "U1":
            return gU - np.real(np.conj(gU) * U) * U
        return gU - np.sum(gU * U, axis=-1, keepdims=True) * U

    def retract_U(self, U: np.ndarray, step: np.ndarray) -> np.ndarray:
        Y = U - step
        if self.transport == "U1":
            return Y / np.maximum(np.abs(Y), 1e-12)
        return q_normalize(Y)

    def project_tangent_R(self, R: np.ndarray, gR: np.ndarray) -> np.ndarray:
        if self.transport == "SU2":
            return gR - np.sum(gR * R, axis=-1, keepdims=True) * R
        elif self.transport == "U1":
            return gR - np.real(np.conj(gR) * R) * R
        else:  # SO4
            Gt = np.swapaxes(gR, -2, -1)
            return 0.5 * (gR - R @ Gt @ R)

    def retract_R(self, R: np.ndarray, step: np.ndarray) -> np.ndarray:
        Y = R - step
        if self.transport == "SU2":
            return q_normalize(Y)
        elif self.transport == "U1":
            return Y / np.maximum(np.abs(Y), 1e-12)
        else:  # SO4
            return polar_retract_so4(Y)

    def learn_step(
        self,
        g1_idx: np.ndarray,
        g2_idx: np.ndarray,
        oracle,
        lr_W: float,
        lr_op: float,
        wd_W: float,
        beta: float | None = None,
        neg_scale: float | None = None,
        temp: float | None = None,
        tol: float = PROD_TOL,
        free_steps: int = PROD_FREE_STEPS,
        nudge_steps: int = PROD_NUDGE_STEPS,
    ) -> float:
        """One batch step of strictly binary-reward two-phase symmetric EP with exact Gram normalization."""
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        a0, b0, o0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=PROD_DT, max_steps=free_steps, tol=tol)
        chosen = self.sample_actions(o0, temp=temp)
        rewards = oracle.query_batch(g1, g2, chosen)

        ns = self.neg_scale if neg_scale is None else float(neg_scale)
        if ns == 0.0 and not np.any(rewards == 1):
            return 0.0

        grads = self.compute_ep_gradients(
            g1, g2, chosen, rewards, beta=beta, neg_scale=ns,
            dt=PROD_DT, free_steps=free_steps, nudge_steps=nudge_steps, tol=tol,
            x0_cache=(a0, b0, o0, r0, s0),
        )
        nres = max(grads["pos_res"], grads["neg_res"])
        self.free_res_log.append(grads["free_res"])
        self.nudge_res_log.append(nres)
        self.free_steps_log.append(grads["free_steps"])
        self.nudge_steps_log.append(max(grads["pos_steps"], grads["neg_steps"]))
        if grads["free_res"] >= tol:
            self.free_cap_hits += 1
        if nres >= tol:
            self.nudge_cap_hits += 1

        self.W = self.W - lr_W * (grads["gW"] / self.gram_W + wd_W * self.W)

        gU_tan = self.project_tangent_U(self.U, grads["gU"])
        gR_tan = self.project_tangent_R(self.R, grads["gR"] / self.gram_R)
        self.U = self.retract_U(self.U, lr_op * gU_tan)
        self.R = self.retract_R(self.R, lr_op * gR_tan)

        return float(np.mean(rewards))

    def max_op_spec_norm(self) -> float:
        if self.transport == "SU2":
            return float(max(np.max(np.linalg.norm(self.U, axis=-1)), np.max(np.linalg.norm(self.R, axis=-1))))
        elif self.transport == "U1":
            return float(max(np.max(np.abs(self.U)), np.max(np.abs(self.R))))
        else:
            s_r = np.max(np.linalg.svd(self.R, compute_uv=False))
            s_u = np.max(np.linalg.norm(self.U, axis=-1))
            return float(max(s_r, s_u))

    def min_so4_det(self) -> float | None:
        if self.transport == "SO4":
            return float(np.min(np.linalg.det(self.R)))
        return None


# =============================================================================
# Exact Mechanism Diagnostics: Homomorphism Residuals & b(g,h) vs b(h,g) Antipodality
# =============================================================================

def compute_homomorphism_diagnostics(
    model: RankControlTransportEP,
    table: np.ndarray,
    group_name: str,
) -> dict:
    """
    Exact gauge-invariant representation diagnostics for learned operators R(g).
    For U1, `opt_gauge_rel_anti_res_min` is explicitly None (no silent fallback!).
    """
    if model.transport == "U1":
        R_hat = np.conj(model.R[0:1, :]) * model.R  # (8, n_ch)
        ch_anti = []
        ch_z_tr = []
        z_idx = 1 if group_name == "Q8" else (2 if group_name == "D4" else None)
        for c in range(model.n_ch):
            rh = R_hat[:, c]
            s_err = 0.0
            for g in range(8):
                for h in range(8):
                    gh = int(table[g, h])
                    s_err += abs(rh[h] * rh[g] - rh[gh])
            ch_anti.append(s_err / 64.0)
            if z_idx is not None:
                ch_z_tr.append(float(rh[z_idx].real))
        return {
            "orth_gauge_anti_res_mean": float(np.mean(ch_anti)),
            "orth_gauge_anti_res_min": float(np.min(ch_anti)),
            "orth_gauge_hom_res_mean": float(np.mean(ch_anti)),
            "opt_gauge_rel_anti_res_mean": None,
            "opt_gauge_rel_anti_res_min": None,
            "opt_gauge_rel_hom_res_mean": None,
            "commutator_norm_mean": 0.0,
            "opt_gauge_rel_comm_mean": 0.0,
            "center_trace_mean": float(np.mean(ch_z_tr)) if ch_z_tr else None,
            "center_trace_min": float(np.min(ch_z_tr)) if ch_z_tr else None,
            "center_trace_per_ch": ch_z_tr if ch_z_tr else None,
            "r_rms_frob_mean": 1.0,
        }

    R_all = model.materialize_R_mat4()  # (8, n_ch, 4, 4)
    z_idx = 1 if group_name == "Q8" else (2 if group_name == "D4" else None)

    anti_list, hom_list, comm_list = [], [], []
    opt_anti_list, opt_hom_list, opt_comm_list = [], [], []
    z_tr_list, rms_list = [], []

    for c in range(model.n_ch):
        Rc = R_all[:, c, :, :]  # (8, 4, 4)
        rms_frob = float(np.sqrt(np.mean(np.sum(Rc * Rc, axis=(-2, -1)))))
        rms_list.append(rms_frob)

        Re_inv = Rc[0].T  # exact orthogonal inverse for SU2 and SO4
        R_hat = np.einsum("ij,gjk->gik", Re_inv, Rc)

        e_anti, e_hom, e_comm = 0.0, 0.0, 0.0
        for g in range(8):
            for h in range(8):
                gh = int(table[g, h])
                rh_rg = R_hat[h] @ R_hat[g]
                rg_rh = R_hat[g] @ R_hat[h]
                e_anti += float(np.linalg.norm(rh_rg - R_hat[gh], ord="fro"))
                e_hom += float(np.linalg.norm(rg_rh - R_hat[gh], ord="fro"))
                e_comm += float(np.linalg.norm(rg_rh - rh_rg, ord="fro"))
        anti_list.append(e_anti / 64.0)
        hom_list.append(e_hom / 64.0)
        comm_list.append(e_comm / 64.0)

        if z_idx is not None:
            z_tr_list.append(float(np.trace(R_hat[z_idx]) / 4.0))

        A_anti = np.zeros((16, 16), dtype=np.float64)
        b_anti = np.zeros(16, dtype=np.float64)
        A_hom = np.zeros((16, 16), dtype=np.float64)
        b_hom = np.zeros(16, dtype=np.float64)
        for g in range(8):
            Rg = Rc[g]
            for h in range(8):
                Rh = Rc[h]
                y = Rc[int(table[g, h])].reshape(16)
                K_anti = np.kron(Rh, Rg.T)
                A_anti += K_anti.T @ K_anti
                b_anti += K_anti.T @ y
                K_hom = np.kron(Rg, Rh.T)
                A_hom += K_hom.T @ K_hom
                b_hom += K_hom.T @ y

        G_anti = np.linalg.lstsq(A_anti + 1e-12 * np.eye(16), b_anti, rcond=None)[0].reshape(4, 4)
        G_hom = np.linalg.lstsq(A_hom + 1e-12 * np.eye(16), b_hom, rcond=None)[0].reshape(4, 4)

        sq_anti, sq_hom, sq_comm = 0.0, 0.0, 0.0
        for g in range(8):
            for h in range(8):
                gh = int(table[g, h])
                d_a = Rc[h] @ G_anti @ Rc[g] - Rc[gh]
                d_h = Rc[g] @ G_hom @ Rc[h] - Rc[gh]
                d_c = Rc[h] @ G_anti @ Rc[g] - Rc[g] @ G_anti @ Rc[h]
                sq_anti += float(np.sum(d_a * d_a))
                sq_hom += float(np.sum(d_h * d_h))
                sq_comm += float(np.sum(d_c * d_c))
        denom = max(rms_frob, 1e-12)
        opt_anti_list.append(float(np.sqrt(sq_anti / 64.0) / denom))
        opt_hom_list.append(float(np.sqrt(sq_hom / 64.0) / denom))
        opt_comm_list.append(float(np.sqrt(sq_comm / 64.0) / denom))

    return {
        "orth_gauge_anti_res_mean": float(np.mean(anti_list)),
        "orth_gauge_anti_res_min": float(np.min(anti_list)),
        "orth_gauge_hom_res_mean": float(np.mean(hom_list)),
        "opt_gauge_rel_anti_res_mean": float(np.mean(opt_anti_list)),
        "opt_gauge_rel_anti_res_min": float(np.min(opt_anti_list)),
        "opt_gauge_rel_hom_res_mean": float(np.mean(opt_hom_list)),
        "commutator_norm_mean": float(np.mean(comm_list)),
        "opt_gauge_rel_comm_mean": float(np.mean(opt_comm_list)),
        "center_trace_mean": float(np.mean(z_tr_list)) if z_tr_list else None,
        "center_trace_min": float(np.min(z_tr_list)) if z_tr_list else None,
        "center_trace_per_ch": z_tr_list if z_tr_list else None,
        "r_rms_frob_mean": float(np.mean(rms_list)),
    }


def _cos_vec(u: np.ndarray, v: np.ndarray) -> float:
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu < 1e-12 or nv < 1e-12:
        return 0.0
    return float(np.dot(u, v) / (nu * nv))


def compute_state_antipodality_diagnostics(
    model: RankControlTransportEP,
    table: np.ndarray,
    split_dict: dict,
) -> dict:
    """
    Opus 5.5 Antipodality Diagnostic: measure exact cosine similarity between settled
    hidden states b(g, h) and b(h, g) (and mouth states o(g, h) vs o(h, g)) across:
      - Held-out non-commuting pairs (g, h) vs their trained twin (h, g) (`rev_nc`)
      - All 12 unordered non-commuting pairs `{g, h}` in the group (`all_nc`)
      - Off-diagonal commuting pairs `g < h` with `g*h == h*g` (`comm_offdiag`, symmetry control)
    Directly tests whether SU(2) enforces antipodality (cos ~ -1) while SO(4)/U(1) collapse
    symmetrically (cos ~ +1).
    """
    g1_all = np.repeat(np.arange(8, dtype=np.int64), 8)
    g2_all = np.tile(np.arange(8, dtype=np.int64), 8)
    a_eq, b_eq, o_eq, res64, steps64 = model.relax(
        g1_all, g2_all, beta=0.0, max_steps=EVAL_MAX_STEPS, tol=EVAL_TOL,
    )
    a_ch = model._hidden_to_real_ch(a_eq).reshape(8, 8, model.n_ch, -1)
    b_ch = model._hidden_to_real_ch(b_eq).reshape(8, 8, model.n_ch, -1)
    a_flat = a_ch.reshape(8, 8, -1)
    b_flat = b_ch.reshape(8, 8, -1)
    o_flat = model._mouth_to_r32(o_eq).reshape(8, 8, 32)

    ho = split_dict["heldout_pairs"]
    rev = split_dict["heldout_is_rev_noncomm"]
    ho_rev = ho[rev]

    b_cos_rev, a_cos_rev, o_cos_rev = [], [], []
    b_ch_cos_rev = []
    for g, h in ho_rev:
        g_i, h_i = int(g), int(h)
        b_cos_rev.append(_cos_vec(b_flat[g_i, h_i], b_flat[h_i, g_i]))
        a_cos_rev.append(_cos_vec(a_flat[g_i, h_i], a_flat[h_i, g_i]))
        o_cos_rev.append(_cos_vec(o_flat[g_i, h_i], o_flat[h_i, g_i]))
        for c in range(model.n_ch):
            b_ch_cos_rev.append(_cos_vec(b_ch[g_i, h_i, c], b_ch[h_i, g_i, c]))

    b_cos_all_nc, b_cos_comm = [], []
    o_cos_all_nc, o_cos_comm = [], []
    for g in range(8):
        for h in range(g + 1, 8):
            bc = _cos_vec(b_flat[g, h], b_flat[h, g])
            oc = _cos_vec(o_flat[g, h], o_flat[h, g])
            if int(table[g, h]) != int(table[h, g]):
                b_cos_all_nc.append(bc)
                o_cos_all_nc.append(oc)
            else:
                b_cos_comm.append(bc)
                o_cos_comm.append(oc)

    b_ch_arr = np.array(b_ch_cos_rev, dtype=np.float64) if b_ch_cos_rev else np.array([], dtype=np.float64)
    return {
        "eval_64_res": float(res64),
        "eval_64_steps": int(steps64),
        "b_cos_rev_nc_mean": float(np.mean(b_cos_rev)) if b_cos_rev else None,
        "a_cos_rev_nc_mean": float(np.mean(a_cos_rev)) if a_cos_rev else None,
        "o_cos_rev_nc_mean": float(np.mean(o_cos_rev)) if o_cos_rev else None,
        "b_cos_rev_nc_ch_mean": float(np.mean(b_ch_arr)) if len(b_ch_arr) > 0 else None,
        "b_cos_rev_nc_ch_min": float(np.min(b_ch_arr)) if len(b_ch_arr) > 0 else None,
        "b_cos_rev_nc_frac_antipodal": float(np.mean(b_ch_arr < -0.5)) if len(b_ch_arr) > 0 else None,
        "b_cos_rev_nc_frac_aligned": float(np.mean(b_ch_arr > 0.5)) if len(b_ch_arr) > 0 else None,
        "b_cos_all_nc_mean": float(np.mean(b_cos_all_nc)) if b_cos_all_nc else None,
        "o_cos_all_nc_mean": float(np.mean(o_cos_all_nc)) if o_cos_all_nc else None,
        "b_cos_comm_offdiag_mean": float(np.mean(b_cos_comm)) if b_cos_comm else None,
        "o_cos_comm_offdiag_mean": float(np.mean(o_cos_comm)) if o_cos_comm else None,
    }


# =============================================================================
# Exact Finite-Difference EP Gradcheck (Init AND Real-Training-Batch Checkpoints!)
# =============================================================================

def _real_inner(A: np.ndarray, B: np.ndarray) -> float:
    if np.iscomplexobj(A) or np.iscomplexobj(B):
        return float(np.sum(np.real(np.conj(A) * B)))
    return float(np.sum(A * B))


def _loss_scalar(model: RankControlTransportEP, o_eq: np.ndarray, chosen: np.ndarray, rewards: np.ndarray, neg_scale: float) -> float:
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


def run_ep_gradcheck_on_model(
    model: RankControlTransportEP,
    regime: str = "ideal",
    checkpoint_label: str = "init",
    n_dirs: int = 12,
    seed: int = 42,
    batch: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray] | None = None,
    prod_beta: float | None = None,
    prod_tol: float = PROD_TOL,
    prod_free_steps: int = PROD_FREE_STEPS,
    prod_nudge_steps: int = PROD_NUDGE_STEPS,
) -> dict:
    """
    Exact finite-difference EP gradcheck verifying W, U_tan, and R_tan on ANY
    RankControlTransportEP instance, reporting BOTH cosine and rel_err.
    """
    rng = np.random.default_rng([20261125, 5557, seed])
    if batch is None:
        g1 = np.arange(16, dtype=np.int64) % 8
        g2 = (np.arange(16, dtype=np.int64) * 3 + 1) % 8
        chosen = rng.integers(0, 8, size=16, dtype=np.int64)
        rewards = np.array([1 if i % 3 == 0 else 0 for i in range(16)], dtype=np.int64)
        batch_source = "synthetic_16"
    else:
        g1, g2, chosen, rewards = [np.asarray(x, dtype=np.int64) for x in batch]
        batch_source = f"real_train_batch_{len(g1)}"
    ns = float(model.neg_scale)

    if regime == "ideal":
        beta = 1e-3
        dt = IDEAL_DT
        mom = IDEAL_MOM
        free_steps = IDEAL_MAX_STEPS
        nudge_steps = IDEAL_MAX_STEPS
        tol = IDEAL_TOL
        eps = 1e-6
    elif regime == "finite_beta_prod":
        beta = float(model.beta) if prod_beta is None else float(prod_beta)
        dt = PROD_DT
        mom = PROD_MOM
        free_steps = prod_free_steps
        nudge_steps = prod_nudge_steps
        tol = prod_tol
        eps = 1e-6
    else:
        raise ValueError(f"Unknown regime: {regime}")

    grads = model.compute_ep_gradients(
        g1, g2, chosen, rewards, beta=beta, neg_scale=ns,
        dt=dt, mom=mom, free_steps=free_steps, nudge_steps=nudge_steps, tol=tol,
    )

    def eval_loss_exact() -> float:
        _, _, o_eq, _, _ = model.relax(g1, g2, beta=0.0, dt=IDEAL_DT, mom=IDEAL_MOM, max_steps=IDEAL_MAX_STEPS, tol=IDEAL_TOL)
        return _loss_scalar(model, o_eq, chosen, rewards, ns)

    def rand_like(arr: np.ndarray) -> np.ndarray:
        if np.iscomplexobj(arr):
            return rng.standard_normal(arr.shape) + 1j * rng.standard_normal(arr.shape)
        return rng.standard_normal(arr.shape)

    blocks = {}

    ep_W = grads["gW"]
    ep_vals, fd_vals = [], []
    W_orig = model.W.copy()
    for _ in range(n_dirs):
        D = rand_like(W_orig)
        D = D / np.sqrt(max(_real_inner(D, D), 1e-15))
        model.W = W_orig + eps * D
        lp = eval_loss_exact()
        model.W = W_orig - eps * D
        lm = eval_loss_exact()
        model.W = W_orig.copy()
        fd_vals.append((lp - lm) / (2.0 * eps))
        ep_vals.append(_real_inner(ep_W, D))
    ep_v = np.array(ep_vals); fd_v = np.array(fd_vals)
    blocks["W"] = {
        "n_dirs": n_dirs,
        "fd_norm": float(np.linalg.norm(fd_v)),
        "ep_norm": float(np.linalg.norm(ep_v)),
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
            D_raw = rand_like(X_orig)
            D = proj_fn(X_orig, D_raw)
            D = D / np.sqrt(max(_real_inner(D, D), 1e-15))
            Xp = retr_fn(X_orig, -eps * D)
            Xm = retr_fn(X_orig, +eps * D)
            setattr(model, attr, Xp)
            lp = eval_loss_exact()
            setattr(model, attr, Xm)
            lm = eval_loss_exact()
            setattr(model, attr, X_orig.copy())
            fd_vals.append((lp - lm) / (2.0 * eps))
            ep_vals.append(_real_inner(g_tan, D))
        ep_v = np.array(ep_vals); fd_v = np.array(fd_vals)
        blocks[bname] = {
            "n_dirs": n_dirs,
            "fd_norm": float(np.linalg.norm(fd_v)),
            "ep_norm": float(np.linalg.norm(ep_v)),
            "cosine": float(np.dot(ep_v, fd_v) / max(np.linalg.norm(ep_v) * np.linalg.norm(fd_v), 1e-15)),
            "rel_err": float(np.linalg.norm(ep_v - fd_v) / max(np.linalg.norm(fd_v), 1e-15)),
        }

    return {
        "arm": model.arm,
        "transport": model.transport,
        "n_ch": model.n_ch,
        "readout": model.readout,
        "checkpoint": checkpoint_label,
        "batch_source": batch_source,
        "regime": regime,
        "beta": beta,
        "tol": tol,
        "free_res": grads["free_res"],
        "pos_res": grads["pos_res"],
        "neg_res": grads["neg_res"],
        "free_steps": grads["free_steps"],
        "pos_steps": grads["pos_steps"],
        "neg_steps": grads["neg_steps"],
        "max_op_spec_norm": model.max_op_spec_norm(),
        "min_so4_det": model.min_so4_det(),
        "blocks": blocks,
    }
