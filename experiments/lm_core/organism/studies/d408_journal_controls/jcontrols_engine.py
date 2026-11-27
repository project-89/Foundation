"""
Wave 5 Track 5E (`d408_journal_controls`):
Unified Coupled-Oscillator Lie-Group EP + Exact Feedforward Bilinear Riemannian-GD Engine
for ALL Four PRR Journal Controls (`J1-J4`) on Matched State Width `D_T2 = 16` (`4 x R^4`, `S^3` inputs!):
  - `SU2_ch4`:     4 x SU(2) on 4 x R^4      (D=16, Lie dim=12, rank=4, commutant H, gram_R=4.0)
  - `U2_ch4`:      4 x U(2)  on 4 x C^2=R^4  (D=16, Lie dim=16, rank=8, commutant C, gram_R=2.0; EXACT chain SU(2) subset U(2) subset SO(4)!)
  - `SO3pad1_ch4`: 4 x (SO(3) + 1) on 4 x R^4(D=16, Lie dim=12, rank=4, gram_R=1.0; EXACT width/param/Lie-algebra match to SU2_ch4!)
  - `SO4_ch4`:     4 x SO(4) on 4 x R^4      (D=16, Lie dim=24, rank=8, commutant R, gram_R=1.0)

Supports BOTH dynamics modes on the EXACT same manifolds, Frobenius metrics, tangent projections, retractions, and codebooks:
  1. `ep`: pure supervised target-nudged two-phase symmetric Equilibrium Propagation (Numba-accelerated damped-inertial relaxation).
  2. `ff`: exact feedforward bilinear Riemannian gradient descent (`b = M(h) U(g)`, `o = W b`, zero iterative relaxation!).

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`.
  - Strict 1-thread env vars & isolated `.numba_cache`.
  - ZERO bare `assert` statements anywhere (uses `_require(...)` active under both `python3` and `python3 -O`).
  - Full finite-difference gradchecks for BOTH EP (`ideal` and `finite_beta_prod`) AND FF (`ff_exact`).
"""
from __future__ import annotations

import os
from pathlib import Path

OUT_ROOT = Path(__file__).resolve().parent
CACHE_DIR = OUT_ROOT / ".numba_cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = str(CACHE_DIR)
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402

from jcontrols_tasks import _require, group_z_idx, s4_v4_nonid_indices  # noqa: E402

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
    "SU2":     {"d_ch": 4, "rank_per_ch": 1, "lie_dim_per_ch": 3, "gram_R": 4.0, "commutant": "H"},
    "U2":      {"d_ch": 4, "rank_per_ch": 2, "lie_dim_per_ch": 4, "gram_R": 2.0, "commutant": "C"},
    "SO3pad1": {"d_ch": 4, "rank_per_ch": 1, "lie_dim_per_ch": 3, "gram_R": 1.0, "commutant": "R+R"},
    "SO4":     {"d_ch": 4, "rank_per_ch": 2, "lie_dim_per_ch": 6, "gram_R": 1.0, "commutant": "R"},
}

ARM_SPECS: dict[str, dict] = {
    "SU2_ch4":     {"transport": "SU2",     "n_ch": 4},
    "U2_ch4":      {"transport": "U2",      "n_ch": 4},
    "SO3pad1_ch4": {"transport": "SO3pad1", "n_ch": 4},
    "SO4_ch4":     {"transport": "SO4",     "n_ch": 4},
}

ALL_ARMS = ["SU2_ch4", "U2_ch4", "SO3pad1_ch4", "SO4_ch4"]
ES32_ARMS = ["SU2_ch4", "U2_ch4", "SO4_ch4"]
OCT24_ARMS = ["SU2_ch4", "SO3pad1_ch4", "SO4_ch4"]
S4_V4_NONID = s4_v4_nonid_indices()


# =============================================================================
# Exact Lie-Group Embeddings, Adjoint Pullbacks, Tangent Projections & Retractions
# =============================================================================

def vec_normalize(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), eps)


def polar_retract_so(Y: np.ndarray) -> np.ndarray:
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


def polar_retract_u2(Y: np.ndarray) -> np.ndarray:
    """Exact closest-unitary polar retraction onto U(2) subset C^{2x2}."""
    U, _, Vh = np.linalg.svd(Y)
    return U @ Vh


def random_haar_u2(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    Z = rng.standard_normal(shape + (2, 2)) + 1j * rng.standard_normal(shape + (2, 2))
    Q, R = np.linalg.qr(Z)
    diag = np.diagonal(R, axis1=-2, axis2=-1)
    ph = diag / np.maximum(np.abs(diag), 1e-12)
    return (Q * ph[..., None, :]).astype(np.complex128)


def c2_to_r4_mat(M: np.ndarray) -> np.ndarray:
    """
    Exact realification U(2) subset C^{2x2} -> SO(4) subset R^{4x4} via (a + i b) -> [[a, -b], [b, a]].
    NOTE: On SU(2) = {[[q0+iq1, q2+iq3], [-q2+iq3, q0-iq1]]}, this equals quat_to_mat4(q) BIT-FOR-BIT,
    making SU(2) subset U(2) subset SO(4) an EXACT set-theoretic subgroup chain on R^4!
    """
    out = np.empty(M.shape[:-2] + (4, 4), dtype=np.float64)
    Mr = M.real
    Mi = M.imag
    out[..., 0::2, 0::2] = Mr
    out[..., 0::2, 1::2] = -Mi
    out[..., 1::2, 0::2] = Mi
    out[..., 1::2, 1::2] = Mr
    return out


def r4_grad_to_c2(G: np.ndarray) -> np.ndarray:
    """Exact adjoint pullback of c2_to_r4_mat: R^{4x4} -> C^{2x2}."""
    re = G[..., 0::2, 0::2] + G[..., 1::2, 1::2]
    im = -G[..., 0::2, 1::2] + G[..., 1::2, 0::2]
    return re + 1j * im


def quat_to_mat4(q: np.ndarray) -> np.ndarray:
    """Embed unit quaternion q in S^3 = SU(2) into SO(4) (exact image of SU(2) under c2_to_r4_mat!)."""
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


def so3pad1_to_mat4(R3: np.ndarray) -> np.ndarray:
    """Exact width-matched embedding SO(3) -> SO(4) via R |-> diag(R, 1)."""
    out = np.zeros(R3.shape[:-2] + (4, 4), dtype=np.float64)
    out[..., :3, :3] = R3
    out[..., 3, 3] = 1.0
    return out


def mat4_grad_to_so3(G: np.ndarray) -> np.ndarray:
    """Exact adjoint pullback of so3pad1_to_mat4: R^{4x4} -> R^{3x3}."""
    return np.ascontiguousarray(G[..., :3, :3], dtype=np.float64)


# =============================================================================
# Specialized Fast Numba Oscillator Relaxation Kernel for d_ch = 4
# =============================================================================

@njit(cache=True)
def _nb_relax_d4_target_ep(
    a_init, b_init, o_init, ub, Mb, W, Wt, cc,
    has_nudge, beta, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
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
    res = 1e9; steps_used = max_steps; n_done = 0
    ow = np.empty((B, D_t2), dtype=np.float64)
    bw = np.empty((B, D_out), dtype=np.float64)
    act_idx = np.empty(B, dtype=np.int64)
    for step in range(max_steps):
        n_act = B - n_done
        if n_act == B:
            ow = o @ W
            bw = b @ Wt
        elif n_act > 0:
            pos = 0
            for s in range(B):
                if not done[s]:
                    act_idx[pos] = s
                    pos += 1
            o_sub = np.empty((n_act, D_out), dtype=np.float64)
            b_sub = np.empty((n_act, D_t2), dtype=np.float64)
            for p in range(n_act):
                s = act_idx[p]
                for k in range(D_out):
                    o_sub[p, k] = o[s, k]
                for i in range(D_t2):
                    b_sub[p, i] = b[s, i]
            ow_sub = o_sub @ W
            bw_sub = b_sub @ Wt
            for p in range(n_act):
                s = act_idx[p]
                for i in range(D_t2):
                    ow[s, i] = ow_sub[p, i]
                for k in range(D_out):
                    bw[s, k] = bw_sub[p, k]
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res:
                    res = s_res[s]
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
                    mtb = (Mb[s, c, 0, i] * b0 + Mb[s, c, 1, i] * b1
                           + Mb[s, c, 2, i] * b2 + Mb[s, c, 3, i] * b3)
                    ma = (Mb[s, c, i, 0] * a0 + Mb[s, c, i, 1] * a1
                          + Mb[s, c, i, 2] * a2 + Mb[s, c, i, 3] * a3)
                    f_a = ga * a[s, ci] + K1 * ub[s, ci] + K2 * mtb
                    f_b = gb * b[s, ci] + K2 * ma + ow[s, ci]
                    fa[s, ci] = f_a
                    fb[s, ci] = f_b
                    af_a = abs(f_a); af_b = abs(f_b)
                    if af_a > rs: rs = af_a
                    if af_b > rs: rs = af_b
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
                    if af_o > rs: rs = af_o
            s_res[s] = rs
            if rs > res: res = rs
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


# =============================================================================
# Unified EP + Feedforward Bilinear Riemannian-GD Transport Module
# =============================================================================

class JournalControlTransportSystem:
    """
    Classical Lie-group transport system on matched 4 x R^4 state width (D_T2 = 16), supporting:
      - `mode == "ep"`: supervised target-nudged two-phase symmetric Equilibrium Propagation
      - `mode == "ff"`: exact feedforward bilinear Riemannian-GD (`b = M(h) U(g)`, `o = W b`)
    """

    def __init__(
        self,
        arm: str,
        codebook: np.ndarray,
        seed: int,
        n_symbols: int,
        mode: str = "ep",
        K1: float = 1.0,
        K2: float = 1.0,
        beta: float = PROD_BETA,
        w_init_scale: float = 0.12,
    ):
        _require(arm in ARM_SPECS, f"Unknown arm: {arm}")
        _require(mode in ("ep", "ff"), f"Unknown mode: {mode}")
        spec = ARM_SPECS[arm]
        self.arm = arm
        self.mode = mode
        self.transport = str(spec["transport"])
        self.n_ch = int(spec["n_ch"])
        tmeta = TRANSPORT_META[self.transport]
        self.d_ch = int(tmeta["d_ch"])
        _require(self.d_ch == 4, "All d408 arms have matched d_ch = 4")
        self.rank_per_ch = int(tmeta["rank_per_ch"])
        self.lie_dim_per_ch = int(tmeta["lie_dim_per_ch"])
        self.gram_R = float(tmeta["gram_R"])
        self.gram_W = 1.0
        self.D_t2 = self.n_ch * self.d_ch
        self.n_symbols = int(n_symbols)
        self.K1 = float(K1); self.K2 = float(K2)
        self.beta = float(beta)

        tag = sum((i + 1) * ord(c) for i, c in enumerate(arm))
        self.rng = np.random.default_rng([20261127, 40801, int(n_symbols), int(seed), tag, self.n_ch * 31])

        self.codes = np.ascontiguousarray(codebook, dtype=np.float64)
        self.n_classes, self.real_mouth_dim = self.codes.shape
        _require(self.n_classes == self.n_symbols and self.real_mouth_dim == self.n_symbols and self.real_mouth_dim % 4 == 0,
                 f"Bad codebook shape: {self.codes.shape}")
        self.n_out_4d = self.real_mouth_dim // 4

        self.free_res_log: list[float] = []
        self.nudge_res_log: list[float] = []
        self.free_steps_log: list[int] = []
        self.nudge_steps_log: list[int] = []
        self.eval_res_log: list[float] = []
        self.eval_steps_log: list[int] = []
        self.free_cap_hits: int = 0
        self.nudge_cap_hits: int = 0

        # Unit-sphere input state vectors U in (S^3)^4
        self.U = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))

        # Haar-random transport operators R on the target compact Lie group
        if self.transport == "SU2":
            self.R = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))
        elif self.transport == "U2":
            self.R = random_haar_u2(self.rng, (n_symbols, self.n_ch))
        elif self.transport == "SO3pad1":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 3)
        elif self.transport == "SO4":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 4)
        else:
            raise ValueError(self.transport)

        self.W = (w_init_scale / np.sqrt(float(self.D_t2))) * self.rng.standard_normal((self.real_mouth_dim, self.D_t2))
        self.W = np.ascontiguousarray(self.W, dtype=np.float64)

    def param_counts(self) -> dict:
        max_torus_rank = self.n_ch * self.rank_per_ch
        r_lie_dim_per_sym = self.n_ch * self.lie_dim_per_ch
        u_dof_per_sym = self.n_ch * (self.d_ch - 1)
        w_params = self.real_mouth_dim * self.D_t2
        op_dof_total = self.n_symbols * (u_dof_per_sym + r_lie_dim_per_sym)
        return {
            "arm": self.arm, "mode": self.mode, "n_symbols": self.n_symbols,
            "transport": self.transport, "n_ch": self.n_ch, "d_ch": self.d_ch,
            "commutant": TRANSPORT_META[self.transport]["commutant"],
            "max_torus_rank": max_torus_rank, "r_lie_dim_per_sym": r_lie_dim_per_sym,
            "u_dof_per_sym": u_dof_per_sym, "t2_real_dim": self.D_t2,
            "mouth_real_dim": self.real_mouth_dim, "op_dof_total": op_dof_total,
            "w_params": w_params, "total_params": op_dof_total + w_params,
            "gram_R": self.gram_R, "gram_W": self.gram_W,
        }

    def materialize_R_real(self, R_sub: np.ndarray | None = None) -> np.ndarray:
        arr = self.R if R_sub is None else R_sub
        if self.transport == "SU2":
            return np.ascontiguousarray(quat_to_mat4(arr), dtype=np.float64)
        if self.transport == "U2":
            return np.ascontiguousarray(c2_to_r4_mat(arr), dtype=np.float64)
        if self.transport == "SO3pad1":
            return np.ascontiguousarray(so3pad1_to_mat4(arr), dtype=np.float64)
        if self.transport == "SO4":
            return np.ascontiguousarray(arr, dtype=np.float64)
        raise ValueError(self.transport)

    def _pullback_M_to_R(self, gM: np.ndarray) -> np.ndarray:
        if self.transport == "SU2":
            return mat4_grad_to_quat(gM)
        if self.transport == "U2":
            return r4_grad_to_c2(gM)
        if self.transport == "SO3pad1":
            return mat4_grad_to_so3(gM)
        if self.transport == "SO4":
            return gM
        raise ValueError(self.transport)

    def _materialize_transport_batch(self, g1: np.ndarray, g2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        B = len(g1)
        ub = np.ascontiguousarray(self.U[g1].reshape(B, self.D_t2), dtype=np.float64)
        Mb = self.materialize_R_real(self.R[g2])
        return ub, Mb

    # --- Forward / Relaxation ---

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
        cc = np.ascontiguousarray(self.codes[target_idx], dtype=np.float64) if has_nudge else np.zeros((B, self.real_mouth_dim), dtype=np.float64)
        return _nb_relax_d4_target_ep(
            a0, b0, o0, ub, Mb, W_mat, Wt, cc,
            has_nudge, float(beta), self.K1, self.K2,
            TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
        )

    def forward_ff(self, g1_idx, g2_idx) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Exact feedforward bilinear evaluation: b = M(h) U(g), o = W b."""
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        B = len(g1)
        u_c = self.U[g1]                           # (B, n_ch, 4)
        Mb = self.materialize_R_real(self.R[g2])   # (B, n_ch, 4, 4)
        b_c = np.einsum("bcij,bcj->bci", Mb, u_c)  # (B, n_ch, 4)
        b_flat = b_c.reshape(B, self.D_t2)
        o = b_flat @ self.W.T                      # (B, D_out)
        return u_c, Mb, b_flat, o

    def mouth_energies(self, o: np.ndarray) -> np.ndarray:
        diff = o[:, None, :] - self.codes[None, :, :]
        return 0.5 * np.sum(diff * diff, axis=-1) / float(self.n_out_4d)

    def predict(self, g1_idx, g2_idx, tol=EVAL_TOL, max_steps=EVAL_MAX_STEPS, log_eval=True) -> np.ndarray:
        if self.mode == "ff":
            _, _, _, o_eq = self.forward_ff(g1_idx, g2_idx)
            if log_eval:
                self.eval_res_log.append(0.0); self.eval_steps_log.append(0)
            return np.argmin(self.mouth_energies(o_eq), axis=-1).astype(np.int64)
        _, _, o_eq, res, steps = self.relax(g1_idx, g2_idx, beta=0.0, max_steps=max_steps, tol=tol)
        if log_eval:
            self.eval_res_log.append(float(res)); self.eval_steps_log.append(int(steps))
        return np.argmin(self.mouth_energies(o_eq), axis=-1).astype(np.int64)

    # --- Gradients (EP & Exact FF) ---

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
        ap_c = ap.reshape(B, self.n_ch, 4); am_c = am.reshape(B, self.n_ch, 4)
        bp_c = bp.reshape(B, self.n_ch, 4); bm_c = bm.reshape(B, self.n_ch, 4)
        gu_s = -self.K1 * (ap_c - am_c) / (2.0 * b_val)
        gM_s = -self.K2 * (
            np.einsum("sci,scj->scij", bp_c, ap_c) - np.einsum("sci,scj->scij", bm_c, am_c)
        ) / (2.0 * b_val)

        gU = np.zeros((self.n_symbols, self.n_ch, 4), dtype=np.float64)
        gM = np.zeros((self.n_symbols, self.n_ch, 4, 4), dtype=np.float64)
        for s in range(self.n_symbols):
            m1 = (g1 == s)
            if np.any(m1):
                gU[s] = np.sum(gu_s[m1], axis=0) / B
            m2 = (g2 == s)
            if np.any(m2):
                gM[s] = np.sum(gM_s[m2], axis=0) / B

        return {
            "gW": gW, "gU": gU, "gR": self._pullback_M_to_R(gM),
            "free_res": float(r0), "pos_res": float(rp), "neg_res": float(rm),
            "free_steps": int(s0), "pos_steps": int(sp), "neg_steps": int(sm),
        }

    def compute_ff_gradients(self, g1_idx, g2_idx, y_targets) -> dict:
        """Exact analytical gradients of L = 0.5 * mean ||W (M(h) U(g)) - c_{y*}||^2."""
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        yt = np.asarray(y_targets, dtype=np.int64)
        B = len(g1)
        u_c, Mb, b_flat, o = self.forward_ff(g1, g2)
        err = (o - self.codes[yt]) / float(B)          # (B, D_out)
        gW = err.T @ b_flat                            # (D_out, D_t2)
        db = (err @ self.W).reshape(B, self.n_ch, 4)   # (B, n_ch, 4)
        gu_s = np.einsum("bcij,bci->bcj", Mb, db)      # M^T db
        gM_s = np.einsum("bci,bcj->bcij", db, u_c)     # db u^T

        gU = np.zeros((self.n_symbols, self.n_ch, 4), dtype=np.float64)
        gM = np.zeros((self.n_symbols, self.n_ch, 4, 4), dtype=np.float64)
        for s in range(self.n_symbols):
            m1 = (g1 == s)
            if np.any(m1):
                gU[s] = np.sum(gu_s[m1], axis=0)
            m2 = (g2 == s)
            if np.any(m2):
                gM[s] = np.sum(gM_s[m2], axis=0)

        preds = np.argmin(self.mouth_energies(o), axis=-1)
        return {
            "gW": gW, "gU": gU, "gR": self._pullback_M_to_R(gM),
            "train_acc_step": float(np.mean(preds == yt)),
            "free_res": 0.0, "pos_res": 0.0, "neg_res": 0.0,
            "free_steps": 0, "pos_steps": 0, "neg_steps": 0,
        }

    # --- Riemannian Tangent Projections & Retractions ---

    def project_tangent_U(self, U: np.ndarray, gU: np.ndarray) -> np.ndarray:
        return gU - np.sum(gU * U, axis=-1, keepdims=True) * U

    def retract_U(self, U: np.ndarray, step: np.ndarray) -> np.ndarray:
        return vec_normalize(U - step)

    def project_tangent_R(self, R: np.ndarray, gR: np.ndarray) -> np.ndarray:
        if self.transport == "SU2":
            return gR - np.sum(gR * R, axis=-1, keepdims=True) * R
        if self.transport == "U2":
            Rh_g = np.swapaxes(np.conj(R), -2, -1) @ gR
            X = 0.5 * (Rh_g - np.swapaxes(np.conj(Rh_g), -2, -1))
            return R @ X
        if self.transport in ("SO3pad1", "SO4"):
            return 0.5 * (gR - R @ np.swapaxes(gR, -2, -1) @ R)
        raise ValueError(self.transport)

    def retract_R(self, R: np.ndarray, step: np.ndarray) -> np.ndarray:
        Y = R - step
        if self.transport == "SU2":
            return vec_normalize(Y)
        if self.transport == "U2":
            return polar_retract_u2(Y)
        if self.transport in ("SO3pad1", "SO4"):
            return polar_retract_so(Y)
        raise ValueError(self.transport)

    def adapt_step(
        self, g1_idx, g2_idx, y_targets, lr_W, lr_op, wd_W,
        beta=None, tol=PROD_TOL, free_steps=PROD_FREE_STEPS, nudge_steps=PROD_NUDGE_STEPS,
    ) -> float:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        yt = np.asarray(y_targets, dtype=np.int64)
        if self.mode == "ff":
            grads = self.compute_ff_gradients(g1, g2, yt)
            self.free_res_log.append(0.0); self.nudge_res_log.append(0.0)
            self.free_steps_log.append(0); self.nudge_steps_log.append(0)
            acc = grads["train_acc_step"]
        else:
            a0, b0, o0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=PROD_DT, max_steps=free_steps, tol=tol)
            preds = np.argmin(self.mouth_energies(o0), axis=-1)
            acc = float(np.mean(preds == yt))
            grads = self.compute_ep_gradients(
                g1, g2, yt, beta=beta, dt=PROD_DT, free_steps=free_steps, nudge_steps=nudge_steps, tol=tol,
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
        I4 = np.eye(4, dtype=np.float64)
        orth_err = float(np.max(np.abs(np.swapaxes(R_real, -2, -1) @ R_real - I4)))
        dets = np.linalg.det(R_real)
        det_err = float(np.max(np.abs(dets - 1.0)))
        min_det_real = float(np.min(dets))
        u2_unitary_err = None
        if self.transport == "U2":
            RhR = np.swapaxes(np.conj(self.R), -2, -1) @ self.R
            u2_unitary_err = float(np.max(np.abs(RhR - np.eye(2, dtype=np.complex128))))
        so3pad1_pad_err = None
        if self.transport == "SO3pad1":
            e4 = np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float64)
            so3pad1_pad_err = float(max(
                np.max(np.abs(R_real[..., 3, :] - e4)),
                np.max(np.abs(R_real[..., :, 3] - e4)),
            ))
        return {
            "max_u_norm_err": u_err,
            "max_orth_err": orth_err,
            "max_det_err": det_err,
            "min_det_real": min_det_real,
            "max_u2_unitary_err": u2_unitary_err,
            "max_so3pad1_pad_err": so3pad1_pad_err,
        }


# =============================================================================
# Joint Same-Channel Homomorphism Diagnostics
# =============================================================================

def compute_homomorphism_diagnostics(system: JournalControlTransportSystem, table: np.ndarray, group_name: str) -> dict:
    N = table.shape[0]
    N2 = float(N * N)
    I4 = np.eye(4, dtype=np.float64)
    z_idx = group_z_idx(group_name)
    R_all = system.materialize_R_real()  # (N, n_ch, 4, 4)

    per_channel = []
    for c in range(system.n_ch):
        Rc = R_all[:, c, :, :]
        rms_frob = float(np.sqrt(np.mean(np.sum(Rc * Rc, axis=(-2, -1)))))
        R_hat = np.einsum("ij,gjk->gik", Rc[0].T, Rc)
        Rh_Rg = np.einsum("hij,gjk->ghik", R_hat, R_hat)
        Rg_Rh = np.einsum("gij,hjk->ghik", R_hat, R_hat)
        R_gh = R_hat[table]
        orth_anti = float(np.mean(np.linalg.norm(Rh_Rg - R_gh, axis=(-2, -1))))
        comm_norm = float(np.mean(np.linalg.norm(Rg_Rh - Rh_Rg, axis=(-2, -1))))
        z_tr = float(np.trace(R_hat[z_idx]) / 4.0) if z_idx is not None else None
        v4_dev = (
            float(min(np.linalg.norm(R_hat[v] - I4) / 2.0 for v in S4_V4_NONID))
            if group_name == "S_4"
            else None
        )
        Rc_gh = Rc[table]
        G_anti = np.einsum("hai,ghab,gjb->ij", Rc, Rc_gh, Rc) / N2
        pred = np.einsum("hip,pq,gqj->ghij", Rc, G_anti, Rc)
        diff = pred - Rc_gh
        opt_rel_anti = float(np.sqrt(np.mean(np.sum(diff * diff, axis=(-2, -1)))) / max(rms_frob, 1e-12))

        if group_name in ("2T", "E_plus", "E_minus"):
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
            "inv_dist_pmI": (
                float(np.mean([
                    min(np.linalg.norm(R_hat[g] - I4), np.linalg.norm(R_hat[g] + I4)) / 2.0
                    for g in range(N) if g not in (0, z_idx) and int(table[g, g]) == 0
                ]))
                if group_name in ("E_plus", "E_minus") else None
            ),
            "ord4_dist_pmI": (
                float(np.mean([
                    min(np.linalg.norm(R_hat[g] - I4), np.linalg.norm(R_hat[g] + I4)) / 2.0
                    for g in range(N) if int(table[g, g]) == z_idx
                ]))
                if group_name in ("E_plus", "E_minus") else None
            ),
            "is_faithful_lift": is_faithful,
            "is_quotient_hom": is_quotient,
            "is_nonab_quotient_hom": is_nonab_quotient,
        })

    best_ch = min(per_channel, key=lambda x: x["opt_gauge_rel_anti_res"])
    return {
        "per_channel": per_channel,
        "opt_gauge_rel_anti_res_mean": float(np.mean([x["opt_gauge_rel_anti_res"] for x in per_channel])),
        "opt_gauge_rel_anti_res_min": float(best_ch["opt_gauge_rel_anti_res"]),
        "best_channel_idx": int(best_ch["ch"]),
        "best_channel_center_trace": best_ch["center_trace"],
        "best_channel_v4_dev_norm": best_ch["v4_dev_norm"],
        "best_channel_commutator_norm": float(best_ch["commutator_norm"]),
        "inv_dist_pmI_mean": float(np.mean([x["inv_dist_pmI"] for x in per_channel])) if group_name in ("E_plus", "E_minus") else None,
        "ord4_dist_pmI_mean": float(np.mean([x["ord4_dist_pmI"] for x in per_channel])) if group_name in ("E_plus", "E_minus") else None,
        "best_ch_inv_dist_pmI": best_ch["inv_dist_pmI"],
        "best_ch_ord4_dist_pmI": best_ch["ord4_dist_pmI"],
        "has_faithful_lift": bool(any(x["is_faithful_lift"] for x in per_channel)),
        "has_quotient_hom": bool(any(x["is_quotient_hom"] for x in per_channel)),
        "has_nonab_quotient_hom": bool(any(x["is_nonab_quotient_hom"] for x in per_channel)),
    }


# =============================================================================
# Exact Finite-Difference Gradcheck for BOTH EP and Feedforward Riemannian-GD
# =============================================================================

def _real_inner(A: np.ndarray, B: np.ndarray) -> float:
    if np.iscomplexobj(A) or np.iscomplexobj(B):
        return float(np.sum(np.real(np.conj(A) * B)))
    return float(np.sum(A * B))


def _loss_scalar(system: JournalControlTransportSystem, o_eq: np.ndarray, y_targets: np.ndarray) -> float:
    diff = o_eq - system.codes[y_targets]
    return float(0.5 * np.mean(np.sum(diff * diff, axis=-1)))


def run_gradcheck_on_system(
    system: JournalControlTransportSystem,
    regime: str = "ideal",
    checkpoint_label: str = "init",
    n_dirs: int = 10,
    seed: int = 42,
    batch: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
) -> dict:
    rng = np.random.default_rng([20261127, 40899, system.n_symbols, seed])
    N = system.n_symbols
    if batch is None:
        g1 = np.arange(16, dtype=np.int64) % N
        g2 = (np.arange(16, dtype=np.int64) * 5 + 3) % N
        y_targets = rng.integers(0, N, size=16, dtype=np.int64)
        batch_source = f"synthetic_16_N{N}"
    else:
        g1, g2, y_targets = [np.asarray(x, dtype=np.int64) for x in batch]
        batch_source = f"real_train_batch_{len(g1)}_N{N}"

    eps = 1e-6
    if regime == "ff_exact":
        grads = system.compute_ff_gradients(g1, g2, y_targets)
        beta, tol = 0.0, 0.0

        def eval_loss_exact() -> float:
            _, _, _, o_eq = system.forward_ff(g1, g2)
            return _loss_scalar(system, o_eq, y_targets)
    else:
        if regime == "ideal":
            beta, dt, mom, fcap, ncap, tol = 1e-3, IDEAL_DT, IDEAL_MOM, IDEAL_MAX_STEPS, IDEAL_MAX_STEPS, IDEAL_TOL
        elif regime == "finite_beta_prod":
            beta, dt, mom, fcap, ncap, tol = float(system.beta), PROD_DT, PROD_MOM, PROD_FREE_STEPS, PROD_NUDGE_STEPS, PROD_TOL
        else:
            raise ValueError(regime)
        grads = system.compute_ep_gradients(
            g1, g2, y_targets, beta=beta, dt=dt, mom=mom, free_steps=fcap, nudge_steps=ncap, tol=tol,
        )

        def eval_loss_exact() -> float:
            _, _, o_eq, _, _ = system.relax(g1, g2, beta=0.0, dt=IDEAL_DT, mom=IDEAL_MOM, max_steps=IDEAL_MAX_STEPS, tol=IDEAL_TOL)
            return _loss_scalar(system, o_eq, y_targets)

    def rand_like(arr):
        return (rng.standard_normal(arr.shape) + 1j * rng.standard_normal(arr.shape)) if np.iscomplexobj(arr) else rng.standard_normal(arr.shape)

    blocks = {}
    ep_W = grads["gW"]
    ep_vals, fd_vals = [], []
    W_orig = system.W.copy()
    for _ in range(n_dirs):
        D = rand_like(W_orig)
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
            D = proj_fn(X_orig, rand_like(X_orig))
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
        "arm": system.arm, "mode": system.mode, "n_symbols": N, "transport": system.transport,
        "n_ch": system.n_ch, "d_ch": system.d_ch,
        "checkpoint": checkpoint_label, "batch_source": batch_source, "regime": regime,
        "beta": beta, "tol": tol,
        "free_res": grads["free_res"], "pos_res": grads["pos_res"], "neg_res": grads["neg_res"],
        "free_steps": grads["free_steps"], "pos_steps": grads["pos_steps"], "neg_steps": grads["neg_steps"],
        "manifold": system.manifold_integrity(),
        "blocks": blocks,
    }


if __name__ == "__main__":
    import time
    from jcontrols_tasks import make_2t_table, make_e_minus_table, make_shared_codebook, make_task_split

    print("=== Verifying Exact Nested Inclusion SU(2) subset U(2) subset SO(4) & All Gradchecks ===")
    rng = np.random.default_rng(42)
    q = vec_normalize(rng.standard_normal((10, 4)))
    M_su2_in_u2 = np.zeros((10, 2, 2), dtype=np.complex128)
    M_su2_in_u2[:, 0, 0] = q[:, 0] + 1j * q[:, 1]
    M_su2_in_u2[:, 0, 1] = q[:, 2] + 1j * q[:, 3]
    M_su2_in_u2[:, 1, 0] = -q[:, 2] + 1j * q[:, 3]
    M_su2_in_u2[:, 1, 1] = q[:, 0] - 1j * q[:, 1]
    diff_embed = float(np.max(np.abs(quat_to_mat4(q) - c2_to_r4_mat(M_su2_in_u2))))
    _require(diff_embed < 1e-15, f"SU2-in-U2 embedding mismatch: {diff_embed}")
    print(f"EXACT set-theoretic inclusion quat_to_mat4(SU2) == c2_to_r4_mat(SU2 subset U2): max_err = {diff_embed:.2e}")

    cb24 = make_shared_codebook(42, 24)
    for arm in ALL_ARMS:
        m_ep = JournalControlTransportSystem(arm, cb24, seed=42, n_symbols=24, mode="ep", w_init_scale=0.25)
        mi = m_ep.manifold_integrity()
        gc_id = run_gradcheck_on_system(m_ep, "ideal", "init_N24", n_dirs=10, seed=42)
        gc_pr = run_gradcheck_on_system(m_ep, "finite_beta_prod", "init_N24", n_dirs=10, seed=42)
        m_ff = JournalControlTransportSystem(arm, cb24, seed=42, n_symbols=24, mode="ff", w_init_scale=0.25)
        gc_ff = run_gradcheck_on_system(m_ff, "ff_exact", "init_N24", n_dirs=10, seed=42)
        id_c = min(v["cosine"] for v in gc_id["blocks"].values()); id_r = max(v["rel_err"] for v in gc_id["blocks"].values())
        pr_c = min(v["cosine"] for v in gc_pr["blocks"].values()); pr_r = max(v["rel_err"] for v in gc_pr["blocks"].values())
        ff_c = min(v["cosine"] for v in gc_ff["blocks"].values()); ff_r = max(v["rel_err"] for v in gc_ff["blocks"].values())
        print(
            f"{arm:12s} (D={m_ep.D_t2}, lie={m_ep.n_ch*m_ep.lie_dim_per_ch:2d}, rk={m_ep.n_ch*m_ep.rank_per_ch}) | "
            f"EP-id: cos>={id_c:.7f} rel<={id_r:.6f} | EP-pr: cos>={pr_c:.6f} rel<={pr_r:.5f} | "
            f"FF: cos>={ff_c:.7f} rel<={ff_r:.7f} | orth<={mi['max_orth_err']:.1e} det_err<={mi['max_det_err']:.1e}"
        )
        _require(id_c >= 0.99999 and id_r <= 1e-3, f"EP ideal gradcheck failed on {arm}")
        _require(pr_c >= GRADCHECK_COS_THRESHOLD and pr_r <= GRADCHECK_REL_THRESHOLD, f"EP prod gradcheck failed on {arm}")
        _require(ff_c >= 0.999999 and ff_r <= 1e-5, f"FF gradcheck failed on {arm}")
        _require(mi["max_orth_err"] < 1e-12 and mi["max_det_err"] < 1e-12, f"Manifold integrity failed on {arm}")

    # Benchmark 1 exact 600-sweep episode on N=32 (EP & FF) and N=24 (EP & FF)
    Tem, _ = make_e_minus_table()
    sp32 = make_task_split(Tem, "E_minus", 101)
    tr32 = sp32["train_pairs"]; y32 = Tem[tr32[:, 0], tr32[:, 1]]
    cb32 = make_shared_codebook(101, 32)
    t1 = time.time()
    m32_ep = JournalControlTransportSystem("U2_ch4", cb32, seed=101, n_symbols=32, mode="ep")
    for _ in range(600):
        m32_ep.adapt_step(tr32[:, 0], tr32[:, 1], y32, lr_W=0.40, lr_op=11.0, wd_W=0.012)
    t_ep32 = time.time() - t1
    t2 = time.time()
    m32_ff = JournalControlTransportSystem("U2_ch4", cb32, seed=101, n_symbols=32, mode="ff")
    for _ in range(600):
        m32_ff.adapt_step(tr32[:, 0], tr32[:, 1], y32, lr_W=0.40, lr_op=11.0, wd_W=0.012)
    t_ff32 = time.time() - t2

    T2t, _ = make_2t_table()
    sp24 = make_task_split(T2t, "2T", 101)
    tr24 = sp24["train_pairs"]; y24 = T2t[tr24[:, 0], tr24[:, 1]]
    t3 = time.time()
    m24_ep = JournalControlTransportSystem("SO3pad1_ch4", cb24, seed=101, n_symbols=24, mode="ep")
    for _ in range(600):
        m24_ep.adapt_step(tr24[:, 0], tr24[:, 1], y24, lr_W=0.45, lr_op=13.0, wd_W=0.014)
    t_ep24 = time.time() - t3
    t4 = time.time()
    m24_ff = JournalControlTransportSystem("SO3pad1_ch4", cb24, seed=101, n_symbols=24, mode="ff")
    for _ in range(600):
        m24_ff.adapt_step(tr24[:, 0], tr24[:, 1], y24, lr_W=0.45, lr_op=13.0, wd_W=0.014)
    t_ff24 = time.time() - t4
    print(
        f"BENCHMARK (1 CPU, 600 sweeps): N=32 EP={t_ep32:.1f}s FF={t_ff32:.2f}s | "
        f"N=24 EP={t_ep24:.1f}s FF={t_ff24:.2f}s | "
        f"Est 15-seed fresh cohort: {(90*t_ep32 + 135*t_ep24 + 90*t_ff32 + 135*t_ff24)/60.0:.1f} min!"
    )
