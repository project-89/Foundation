"""
Wave 6 Track 6A (`d409_multihop_algebraic_composition`):
Unified Coupled-Oscillator Lie-Group Equilibrium Propagation (EP) Engine for Zero-Shot Multi-Hop
Algebraic Composition (`M1-M3`) & Internal Counterfactual Multi-Hop Planning (`M4`) on Matched State
Width `D_T2 = 16`:
  - `SU2_ch4`:     4 x SU(2) on 4 x R^4       (D=16, Lie dim=12, rank=4, gram_R=4.0)
  - `SO3pad1_ch4`: 4 x (SO(3)+1) on 4 x R^4   (D=16, Lie dim=12, rank=4, gram_R=1.0; matched width/params to SU2_ch4)
  - `SO4_ch4`:     4 x SO(4) on 4 x R^4       (D=16, Lie dim=24, rank=8, gram_R=1.0)
  - `Sp2_ch2`:     2 x Sp(2) on 2 x H^2=R^8   (D=16, Lie dim=20, rank=4, gram_R=2.0; matched state width to SO4_ch4)

Physical Multi-Hop Chaining Protocol (Adapted ONLY on length-2 1-hop pairs!):
  - Every intermediate hop `k = 1, ..., L-2` settles the coupled-oscillator energy with the mouth
    disconnected (`o == 0`, silent internal transport via `_nb_relax_d4_clamped_o0` / `_nb_relax_d8_clamped_o0`),
    normalizes the settled `b`-register state per channel onto `S^{d_ch - 1}`, and returns it to the
    `a`-register via the fixed orthogonal gauge connection `M(e)^T` (where `e` is identified uniquely
    from held-in 1-hop pairs alone).
  - ONLY at the final hop `k = L-1` is the readout mouth `o` coupled via `W` and settled via full
    coupled-oscillator relaxation (`_nb_relax_d4_target_ep` / `_nb_relax_d8_target_ep`) to read out the product!
  - Zero intermediate symbol decoding, zero lookup tables, zero multi-hop adaptation exposure!

Also implements:
  - Causal mid-chain internal-state scramble control (exact derangement batch-permutation at hop `floor(L/2)`)
    and mid-chain zero-reset control on `L in {4, 6, 8}`.
  - Secondary diagnostics: `o`-live continuous chaining, discrete decode-then-reencode chaining, raw no-gauge control,
    and `L`-step internal oscillator state drift `||u_{L-1} - U(g_1...g_{L-1})||`.
  - Zero-shot internal counterfactual multi-hop planning (`M4`): depth-agnostic (`l in 1..5`, 62 plans) AND
    fixed-depth (`d in {2,3,4}`, `2^d` plans), plus mid-rollout state-scramble planning falsifier!
  - Enhanced finite-difference EP gradchecks logging `ep_norm`, `fd_norm`, `abs_err`, `rel_err`, `cosine`
    with mixed stationary/relative pass criteria (fixing the `d408` stationary-point reporting caveat).

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`.
  - Strict 1-thread env vars & isolated `.numba_cache`.
  - ZERO bare `assert` statements anywhere (uses `_require(...)`, active under `-O`).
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

from d409_tasks import (  # noqa: E402
    MULTIHOP_LENGTHS,
    PLANNING_DEPTHS,
    PLANNING_MAX_LEN,
    SCRAMBLE_LENGTHS,
    _require,
    central_quotient_coset_id,
    group_z_idx,
    s4_v4_nonid_indices,
)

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
GRADCHECK_STAT_NORM_THRESHOLD = 1e-9

# Canonical J_4 = diag(J_2, J_2) defining Sp(2) = {M in U(4) : J_4 conj(M) = M J_4}
J4 = np.array([
    [0.0, -1.0, 0.0, 0.0],
    [1.0,  0.0, 0.0, 0.0],
    [0.0,  0.0, 0.0, -1.0],
    [0.0,  0.0, 1.0,  0.0],
], dtype=np.complex128)

TRANSPORT_META: dict[str, dict] = {
    "SU2":     {"d_ch": 4, "rank_per_ch": 1, "lie_dim_per_ch": 3,  "gram_R": 4.0, "commutant": "H"},
    "SO3pad1": {"d_ch": 4, "rank_per_ch": 1, "lie_dim_per_ch": 3,  "gram_R": 1.0, "commutant": "R+R"},
    "SO4":     {"d_ch": 4, "rank_per_ch": 2, "lie_dim_per_ch": 6,  "gram_R": 1.0, "commutant": "R"},
    "Sp2":     {"d_ch": 8, "rank_per_ch": 2, "lie_dim_per_ch": 10, "gram_R": 2.0, "commutant": "H"},
}

ARM_SPECS: dict[str, dict] = {
    "SU2_ch4":     {"transport": "SU2",     "n_ch": 4},
    "SO3pad1_ch4": {"transport": "SO3pad1", "n_ch": 4},
    "SO4_ch4":     {"transport": "SO4",     "n_ch": 4},
    "Sp2_ch2":     {"transport": "Sp2",     "n_ch": 2},
}

ALL_ARMS = ["SU2_ch4", "SO3pad1_ch4", "SO4_ch4", "Sp2_ch2"]
OCT24_ARMS = ["SU2_ch4", "SO3pad1_ch4", "SO4_ch4"]
ES32_ARMS = ["Sp2_ch2", "SO4_ch4"]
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


def project_quaternionic_c4(A: np.ndarray) -> np.ndarray:
    """Orthogonal projection onto Q_2 = {M in C^{4x4} : J4 conj(M) = M J4} ~= Mat_{2x2}(H)."""
    return 0.5 * (A - np.einsum("ij,...jk,kl->...il", J4, np.conj(A), J4))


def polar_retract_sp2(Y: np.ndarray) -> np.ndarray:
    """Exact polar retraction onto Sp(2) = U(4) cap Q_2 (automatically det = +1)."""
    Yq = project_quaternionic_c4(Y)
    U, _, Vh = np.linalg.svd(Yq)
    M = project_quaternionic_c4(U @ Vh)
    U2, _, Vh2 = np.linalg.svd(M)
    return U2 @ Vh2


def random_haar_sp2(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    Z = rng.standard_normal(shape + (4, 4)) + 1j * rng.standard_normal(shape + (4, 4))
    return polar_retract_sp2(Z)


def c4_to_r8_mat(M: np.ndarray) -> np.ndarray:
    out = np.empty(M.shape[:-2] + (8, 8), dtype=np.float64)
    Mr = M.real
    Mi = M.imag
    out[..., 0::2, 0::2] = Mr
    out[..., 0::2, 1::2] = -Mi
    out[..., 1::2, 0::2] = Mi
    out[..., 1::2, 1::2] = Mr
    return out


def r8_grad_to_c4(G: np.ndarray) -> np.ndarray:
    re = G[..., 0::2, 0::2] + G[..., 1::2, 1::2]
    im = -G[..., 0::2, 1::2] + G[..., 1::2, 0::2]
    return re + 1j * im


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


def so3pad1_to_mat4(R3: np.ndarray) -> np.ndarray:
    out = np.zeros(R3.shape[:-2] + (4, 4), dtype=np.float64)
    out[..., :3, :3] = R3
    out[..., 3, 3] = 1.0
    return out


def mat4_grad_to_so3(G: np.ndarray) -> np.ndarray:
    return np.ascontiguousarray(G[..., :3, :3], dtype=np.float64)


# =============================================================================
# Fast Active-Batch-Sliced Numba Oscillator Relaxation Kernels (d_ch in {4, 8})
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


@njit(cache=True)
def _nb_relax_clamped_o0(ub, Mb, d_ch, K1, K2, mu_v, g_v, dt, mom, max_steps, tol):
    """Silent intermediate-hop coupled-oscillator settling (mouth o disconnected / clamped to 0)."""
    B = ub.shape[0]; D_t2 = ub.shape[1]; n_ch = D_t2 // d_ch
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
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for i in range(D_t2):
                nva = m_eff * va[s, i] + dt * fa[s, i]
                nvb = m_eff * vb[s, i] + dt * fb[s, i]
                va[s, i] = nva; vb[s, i] = nvb
                a[s, i] += nva; b[s, i] += nvb
    return a, b, res, steps_used


# =============================================================================
# Unified Coupled-Oscillator Lie-Group EP Transport System
# =============================================================================

class MultiHopLieTransportSystem:
    """
    Classical coupled-oscillator Lie-group transport system on matched state width `D_T2 = 16`,
    adapted strictly on 1-hop (`L = 2`) pairs via supervised target-nudged two-phase symmetric EP.
    """

    def __init__(
        self,
        arm: str,
        codebook: np.ndarray,
        seed: int,
        n_symbols: int,
        K1: float = 1.0,
        K2: float = 1.0,
        beta: float = PROD_BETA,
        w_init_scale: float = 0.12,
    ):
        _require(arm in ARM_SPECS, f"Unknown arm: {arm}")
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
        _require(self.D_t2 == 16, f"All d409 arms have matched D_T2=16, got {self.D_t2}")
        self.n_symbols = int(n_symbols)
        self.K1 = float(K1); self.K2 = float(K2)
        self.beta = float(beta)

        tag = sum((i + 1) * ord(c) for i, c in enumerate(arm))
        self.rng = np.random.default_rng([20261127, 40901, int(n_symbols), int(seed), tag, self.n_ch * 31])

        self.codes = np.ascontiguousarray(codebook, dtype=np.float64)
        self.n_classes, self.real_mouth_dim = self.codes.shape
        _require(
            self.n_classes == self.n_symbols and self.real_mouth_dim == self.n_symbols and self.real_mouth_dim % 4 == 0,
            f"Bad codebook shape: {self.codes.shape}",
        )
        self.n_out_4d = self.real_mouth_dim // 4

        self.free_res_log: list[float] = []
        self.nudge_res_log: list[float] = []
        self.free_steps_log: list[int] = []
        self.nudge_steps_log: list[int] = []
        self.eval_res_log: list[float] = []
        self.eval_steps_log: list[int] = []
        self.free_cap_hits: int = 0
        self.nudge_cap_hits: int = 0

        # Unit-sphere input oscillator states U in (S^{d_ch - 1})^{n_ch}
        self.U = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))

        # Haar-random transport operators R on the compact Lie group (ALL symbols initialized anonymously!)
        if self.transport == "SU2":
            self.R = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))
        elif self.transport == "SO3pad1":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 3)
        elif self.transport == "SO4":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 4)
        elif self.transport == "Sp2":
            self.R = random_haar_sp2(self.rng, (n_symbols, self.n_ch))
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
            "arm": self.arm, "n_symbols": self.n_symbols,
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
        if self.transport == "SO3pad1":
            return np.ascontiguousarray(so3pad1_to_mat4(arr), dtype=np.float64)
        if self.transport == "SO4":
            return np.ascontiguousarray(arr, dtype=np.float64)
        if self.transport == "Sp2":
            return np.ascontiguousarray(c4_to_r8_mat(arr), dtype=np.float64)
        raise ValueError(self.transport)

    def _pullback_M_to_R(self, gM: np.ndarray) -> np.ndarray:
        if self.transport == "SU2":
            return mat4_grad_to_quat(gM)
        if self.transport == "SO3pad1":
            return mat4_grad_to_so3(gM)
        if self.transport == "SO4":
            return gM
        if self.transport == "Sp2":
            return r8_grad_to_c4(gM)
        raise ValueError(self.transport)

    def _materialize_transport_batch(self, g1: np.ndarray, g2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        B = len(g1)
        ub = np.ascontiguousarray(self.U[g1].reshape(B, self.D_t2), dtype=np.float64)
        Mb = self.materialize_R_real(self.R[g2])
        return ub, Mb

    # --- Relaxation (1-Hop & Arbitrary Input State `ub`) ---

    def relax_from_state(
        self, ub_flat: np.ndarray, Mb: np.ndarray, target_idx=None, beta: float = 0.0, x_init=None,
        dt=PROD_DT, mom=PROD_MOM, max_steps=PROD_FREE_STEPS, tol=PROD_TOL,
    ):
        B = ub_flat.shape[0]
        has_nudge = bool(beta != 0.0 and target_idx is not None)
        W_mat = self.W
        Wt = np.ascontiguousarray(W_mat.T, dtype=np.float64)
        if x_init is None:
            a0 = np.zeros((B, self.D_t2), dtype=np.float64)
            b0 = np.zeros((B, self.D_t2), dtype=np.float64)
            o0 = np.zeros((B, self.real_mouth_dim), dtype=np.float64)
        else:
            a0, b0, o0 = [np.ascontiguousarray(x, dtype=np.float64) for x in x_init]
        cc = (
            np.ascontiguousarray(self.codes[target_idx], dtype=np.float64)
            if has_nudge
            else np.zeros((B, self.real_mouth_dim), dtype=np.float64)
        )
        return _nb_relax_target_ep(
            a0, b0, o0, np.ascontiguousarray(ub_flat, dtype=np.float64),
            np.ascontiguousarray(Mb, dtype=np.float64), W_mat, Wt, cc,
            self.d_ch, has_nudge, float(beta), self.K1, self.K2,
            TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
        )

    def relax_silent_from_state(
        self, ub_flat: np.ndarray, Mb: np.ndarray,
        dt=PROD_DT, mom=PROD_MOM, max_steps=EVAL_MAX_STEPS, tol=EVAL_TOL,
    ):
        return _nb_relax_clamped_o0(
            np.ascontiguousarray(ub_flat, dtype=np.float64),
            np.ascontiguousarray(Mb, dtype=np.float64),
            self.d_ch, self.K1, self.K2, TRANS_MU, TRANS_G,
            float(dt), float(mom), int(max_steps), float(tol),
        )

    def relax(
        self, g1_idx, g2_idx, target_idx=None, beta=0.0, x_init=None,
        dt=PROD_DT, mom=PROD_MOM, max_steps=PROD_FREE_STEPS, tol=PROD_TOL,
    ):
        g1 = np.asarray(g1_idx, dtype=np.int64); g2 = np.asarray(g2_idx, dtype=np.int64)
        ub, Mb = self._materialize_transport_batch(g1, g2)
        return self.relax_from_state(
            ub, Mb, target_idx=target_idx, beta=beta, x_init=x_init,
            dt=dt, mom=mom, max_steps=max_steps, tol=tol,
        )

    def mouth_energies(self, o: np.ndarray) -> np.ndarray:
        diff = o[:, None, :] - self.codes[None, :, :]
        return 0.5 * np.sum(diff * diff, axis=-1) / float(self.n_out_4d)

    def predict(self, g1_idx, g2_idx, tol=EVAL_TOL, max_steps=EVAL_MAX_STEPS, log_eval=True) -> np.ndarray:
        _, _, o_eq, res, steps = self.relax(g1_idx, g2_idx, beta=0.0, max_steps=max_steps, tol=tol)
        if log_eval:
            self.eval_res_log.append(float(res)); self.eval_steps_log.append(int(steps))
        return np.argmin(self.mouth_energies(o_eq), axis=-1).astype(np.int64)

    # --- Two-Phase Symmetric EP Gradients & Riemannian Retractions ---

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
        ap_c = ap.reshape(B, self.n_ch, self.d_ch); am_c = am.reshape(B, self.n_ch, self.d_ch)
        bp_c = bp.reshape(B, self.n_ch, self.d_ch); bm_c = bm.reshape(B, self.n_ch, self.d_ch)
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

        return {
            "gW": gW, "gU": gU, "gR": self._pullback_M_to_R(gM),
            "free_res": float(r0), "pos_res": float(rp), "neg_res": float(rm),
            "free_steps": int(s0), "pos_steps": int(sp), "neg_steps": int(sm),
        }

    def project_tangent_U(self, U: np.ndarray, gU: np.ndarray) -> np.ndarray:
        return gU - np.sum(gU * U, axis=-1, keepdims=True) * U

    def retract_U(self, U: np.ndarray, step: np.ndarray) -> np.ndarray:
        return vec_normalize(U - step)

    def project_tangent_R(self, R: np.ndarray, gR: np.ndarray) -> np.ndarray:
        if self.transport == "SU2":
            return gR - np.sum(gR * R, axis=-1, keepdims=True) * R
        if self.transport in ("SO3pad1", "SO4"):
            return 0.5 * (gR - R @ np.swapaxes(gR, -2, -1) @ R)
        if self.transport == "Sp2":
            gQ = project_quaternionic_c4(gR)
            Rh_gQ = np.swapaxes(np.conj(R), -2, -1) @ gQ
            X = 0.5 * (Rh_gQ - np.swapaxes(np.conj(Rh_gQ), -2, -1))
            return R @ X
        raise ValueError(self.transport)

    def retract_R(self, R: np.ndarray, step: np.ndarray) -> np.ndarray:
        Y = R - step
        if self.transport == "SU2":
            return vec_normalize(Y)
        if self.transport in ("SO3pad1", "SO4"):
            return polar_retract_so(Y)
        if self.transport == "Sp2":
            return polar_retract_sp2(Y)
        raise ValueError(self.transport)

    def adapt_step(
        self, g1_idx, g2_idx, y_targets, lr_W, lr_op, wd_W,
        beta=None, tol=PROD_TOL, free_steps=PROD_FREE_STEPS, nudge_steps=PROD_NUDGE_STEPS,
    ) -> float:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        yt = np.asarray(y_targets, dtype=np.int64)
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
        Id = np.eye(self.d_ch, dtype=np.float64)
        orth_err = float(np.max(np.abs(np.swapaxes(R_real, -2, -1) @ R_real - Id)))
        dets = np.linalg.det(R_real)
        det_err = float(np.max(np.abs(dets - 1.0)))
        min_det_real = float(np.min(dets))
        so3pad1_pad_err = None
        if self.transport == "SO3pad1":
            e4 = np.array([0.0, 0.0, 0.0, 1.0], dtype=np.float64)
            so3pad1_pad_err = float(max(
                np.max(np.abs(R_real[..., 3, :] - e4)),
                np.max(np.abs(R_real[..., :, 3] - e4)),
            ))
        sp2_symp_err = None
        if self.transport == "Sp2":
            lhs = np.einsum("ij,...jk->...ik", J4, np.conj(self.R))
            rhs = np.einsum("...ij,jk->...ik", self.R, J4)
            sp2_symp_err = float(np.max(np.abs(lhs - rhs)))
        return {
            "max_u_norm_err": u_err,
            "max_orth_err": orth_err,
            "max_det_err": det_err,
            "min_det_real": min_det_real,
            "max_so3pad1_pad_err": so3pad1_pad_err,
            "max_sp2_symp_err": sp2_symp_err,
        }

    # =========================================================================
    # Zero-Shot Continuous Internal-State Multi-Hop Chaining & Controls
    # =========================================================================

    def _chain_step_silent(
        self, u_c: np.ndarray, g_hop: np.ndarray, R_all: np.ndarray, M_id_T: np.ndarray | None,
        tol: float = EVAL_TOL, max_steps: int = EVAL_MAX_STEPS,
    ) -> tuple[np.ndarray, float, int]:
        """Single physical silent intermediate transport hop: settle (a, b) with o=0, normalize b, apply M(e)^T."""
        B = len(g_hop)
        ub = np.ascontiguousarray(u_c.reshape(B, self.D_t2), dtype=np.float64)
        Mb = np.ascontiguousarray(R_all[g_hop], dtype=np.float64)
        _, b_eq, res, steps = self.relax_silent_from_state(ub, Mb, max_steps=max_steps, tol=tol)
        b_hat = vec_normalize(b_eq.reshape(B, self.n_ch, self.d_ch))
        if M_id_T is not None:
            u_next = vec_normalize(np.einsum("cij,bcj->bci", M_id_T, b_hat))
        else:
            u_next = b_hat
        return u_next, float(res), int(steps)

    def _chain_step_olive(
        self, u_c: np.ndarray, g_hop: np.ndarray, R_all: np.ndarray, M_id_T: np.ndarray,
        tol: float = EVAL_TOL, max_steps: int = EVAL_MAX_STEPS,
    ) -> tuple[np.ndarray, float, int]:
        """Single continuous intermediate hop with readout mouth o coupled (secondary diagnostic)."""
        B = len(g_hop)
        ub = np.ascontiguousarray(u_c.reshape(B, self.D_t2), dtype=np.float64)
        Mb = np.ascontiguousarray(R_all[g_hop], dtype=np.float64)
        _, b_eq, _, res, steps = self.relax_from_state(ub, Mb, beta=0.0, max_steps=max_steps, tol=tol)
        b_hat = vec_normalize(b_eq.reshape(B, self.n_ch, self.d_ch))
        u_next = vec_normalize(np.einsum("cij,bcj->bci", M_id_T, b_hat))
        return u_next, float(res), int(steps)

    def _final_readout_hop(
        self, u_c: np.ndarray, g_last: np.ndarray, R_all: np.ndarray,
        tol: float = EVAL_TOL, max_steps: int = EVAL_MAX_STEPS,
    ) -> tuple[np.ndarray, np.ndarray, float, int]:
        B = len(g_last)
        ub = np.ascontiguousarray(u_c.reshape(B, self.D_t2), dtype=np.float64)
        Mb = np.ascontiguousarray(R_all[g_last], dtype=np.float64)
        _, _, o_eq, res, steps = self.relax_from_state(ub, Mb, beta=0.0, max_steps=max_steps, tol=tol)
        en = self.mouth_energies(o_eq)
        preds = np.argmin(en, axis=-1).astype(np.int64)
        return preds, en, float(res), int(steps)

    def _score_predictions(self, preds: np.ndarray, targets: np.ndarray, table: np.ndarray, group_name: str) -> dict:
        n = int(len(targets))
        c = int(np.sum(preds == targets))
        acc = c / float(n)
        z_idx = group_z_idx(group_name)
        if z_idx is not None:
            z_partner = table[z_idx, targets]
            z_c = int(np.sum(preds == z_partner))
            z_rate = z_c / float(n)
            q_pred = central_quotient_coset_id(group_name, preds)
            q_true = central_quotient_coset_id(group_name, targets)
            coset_c = int(np.sum(q_pred == q_true))
            coset_acc = coset_c / float(n)
            sgc = (c / float(coset_c)) if coset_c > 0 else None
        else:
            z_c, z_rate, coset_c, coset_acc, sgc = None, None, None, None, None
        return {
            "n": n, "correct": c, "acc": float(acc),
            "coset_acc": coset_acc, "sgc": sgc,
            "z_partner_count": z_c, "z_partner_rate": z_rate,
        }

    def eval_multihop_suite(
        self,
        word_suite: dict[int, dict],
        table: np.ndarray,
        group_name: str,
        id_sym: int = 0,
        tol: float = EVAL_TOL,
        max_steps: int = EVAL_MAX_STEPS,
    ) -> dict:
        """
        Evaluate zero-shot continuous internal-state multi-hop chaining across `L in {3, 4, 6, 8}`:
          - Primary: `silent` (mouth o=0 during hops 1..L-2, M(e)^T gauge return, full EP settle ONLY at final hop L)
          - Causal controls (on L in {4, 6, 8}):
              * `mid_scramble`: exact batch-derangement permutation of settled internal state at hop floor(L/2)
              * `mid_zero`:     zero-reset of internal state at hop floor(L/2)
          - Secondary diagnostics:
              * `raw_no_gauge`: omit M(e)^T gauge return (tests gauge-invariance theorem!)
              * `o_live`:       mouth o coupled during every intermediate hop
              * `discrete`:     decode argmin symbol at every hop and re-encode via U(y_hat)
        """
        R_all = self.materialize_R_real()
        M_id_T = np.ascontiguousarray(np.swapaxes(R_all[int(id_sym)], -2, -1), dtype=np.float64)

        per_L: dict[str, dict] = {}
        max_inter_res = 0.0
        max_final_res = 0.0
        max_eval_steps = 0

        for L in MULTIHOP_LENGTHS:
            entry = word_suite[int(L)]
            words = entry["words"]
            targets = entry["targets"]
            prefixes = entry["prefixes"]
            perm = entry["scramble_perm"]
            B = len(words)
            mid_hop = L // 2  # after processing words[:, 0..mid_hop-1], i.e. hop index k = mid_hop - 1

            # 1. Primary: silent continuous internal-state chaining (+ capture mid-chain state for causal controls)
            u_cur = self.U[words[:, 0]].copy()
            u_mid_saved = None
            for k in range(1, L - 1):
                u_cur, r_k, s_k = self._chain_step_silent(u_cur, words[:, k], R_all, M_id_T, tol=tol, max_steps=max_steps)
                if r_k > max_inter_res: max_inter_res = r_k
                if s_k > max_eval_steps: max_eval_steps = s_k
                if L in SCRAMBLE_LENGTHS and k == mid_hop - 1:
                    u_mid_saved = u_cur.copy()

            # Measure L-step internal state drift vs canonical U(g_1 * ... * g_{L-1})
            u_target_prefix = self.U[prefixes]  # (B, n_ch, d_ch)
            ch_cos = np.sum(u_cur * u_target_prefix, axis=-1)  # (B, n_ch)
            drift_l2 = float(np.mean(np.linalg.norm(u_cur - u_target_prefix, axis=-1)))
            drift_best_ch_l2 = float(np.min(np.mean(np.linalg.norm(u_cur - u_target_prefix, axis=-1), axis=0)))
            prefix_cos_mean = float(np.mean(ch_cos))
            prefix_cos_best_ch = float(np.max(np.mean(ch_cos, axis=0)))

            preds_sil, _, r_f, s_f = self._final_readout_hop(u_cur, words[:, L - 1], R_all, tol=tol, max_steps=max_steps)
            if r_f > max_final_res: max_final_res = r_f
            if s_f > max_eval_steps: max_eval_steps = s_f
            rec_sil = self._score_predictions(preds_sil, targets, table, group_name)

            # 2. Causal mid-chain controls on L in {4, 6, 8}
            rec_scr = None
            rec_zero = None
            if L in SCRAMBLE_LENGTHS:
                _require(u_mid_saved is not None, f"Missing saved mid state for L={L}")
                u_scr = u_mid_saved[perm].copy()
                u_z = np.zeros_like(u_mid_saved)
                for k in range(mid_hop, L - 1):
                    u_scr, r_k, s_k = self._chain_step_silent(u_scr, words[:, k], R_all, M_id_T, tol=tol, max_steps=max_steps)
                    if r_k > max_inter_res: max_inter_res = r_k
                    if s_k > max_eval_steps: max_eval_steps = s_k
                    u_z, r_k2, s_k2 = self._chain_step_silent(u_z, words[:, k], R_all, M_id_T, tol=tol, max_steps=max_steps)
                    if r_k2 > max_inter_res: max_inter_res = r_k2
                    if s_k2 > max_eval_steps: max_eval_steps = s_k2
                preds_scr, _, r_fs, s_fs = self._final_readout_hop(u_scr, words[:, L - 1], R_all, tol=tol, max_steps=max_steps)
                preds_z, _, r_fz, s_fz = self._final_readout_hop(u_z, words[:, L - 1], R_all, tol=tol, max_steps=max_steps)
                max_final_res = max(max_final_res, r_fs, r_fz)
                max_eval_steps = max(max_eval_steps, s_fs, s_fz)
                rec_scr = self._score_predictions(preds_scr, targets, table, group_name)
                rec_zero = self._score_predictions(preds_z, targets, table, group_name)

            # 3. Secondary diagnostic: raw_no_gauge (omit M(e)^T)
            u_raw = self.U[words[:, 0]].copy()
            for k in range(1, L - 1):
                u_raw, _, _ = self._chain_step_silent(u_raw, words[:, k], R_all, None, tol=tol, max_steps=max_steps)
            preds_raw, _, _, _ = self._final_readout_hop(u_raw, words[:, L - 1], R_all, tol=tol, max_steps=max_steps)
            rec_raw = self._score_predictions(preds_raw, targets, table, group_name)

            # 4. Secondary diagnostic: o-live continuous chaining
            u_ol = self.U[words[:, 0]].copy()
            for k in range(1, L - 1):
                u_ol, _, _ = self._chain_step_olive(u_ol, words[:, k], R_all, M_id_T, tol=tol, max_steps=max_steps)
            preds_ol, _, _, _ = self._final_readout_hop(u_ol, words[:, L - 1], R_all, tol=tol, max_steps=max_steps)
            rec_ol = self._score_predictions(preds_ol, targets, table, group_name)

            # 5. Secondary diagnostic: discrete decode-then-reencode chaining
            cur_sym = words[:, 0].copy()
            for k in range(1, L):
                cur_sym = self.predict(cur_sym, words[:, k], tol=tol, max_steps=max_steps, log_eval=False)
            rec_disc = self._score_predictions(cur_sym, targets, table, group_name)

            per_L[str(L)] = {
                "L": int(L),
                "silent": rec_sil,
                "mid_scramble": rec_scr,
                "mid_zero": rec_zero,
                "raw_no_gauge": rec_raw,
                "o_live": rec_ol,
                "discrete": rec_disc,
                "state_drift_l2_mean_ch": drift_l2,
                "state_drift_l2_best_ch": drift_best_ch_l2,
                "prefix_cos_mean_ch": prefix_cos_mean,
                "prefix_cos_best_ch": prefix_cos_best_ch,
            }

        mh_silent_mean = float(np.mean([per_L[str(L)]["silent"]["acc"] for L in MULTIHOP_LENGTHS]))
        mh_olive_mean = float(np.mean([per_L[str(L)]["o_live"]["acc"] for L in MULTIHOP_LENGTHS]))
        mh_discrete_mean = float(np.mean([per_L[str(L)]["discrete"]["acc"] for L in MULTIHOP_LENGTHS]))
        mh_raw_mean = float(np.mean([per_L[str(L)]["raw_no_gauge"]["acc"] for L in MULTIHOP_LENGTHS]))
        mh_intact_468 = float(np.mean([per_L[str(L)]["silent"]["acc"] for L in SCRAMBLE_LENGTHS]))
        mh_scramble_468 = float(np.mean([per_L[str(L)]["mid_scramble"]["acc"] for L in SCRAMBLE_LENGTHS]))
        mh_zero_468 = float(np.mean([per_L[str(L)]["mid_zero"]["acc"] for L in SCRAMBLE_LENGTHS]))

        sgc_vals = [per_L[str(L)]["silent"]["sgc"] for L in MULTIHOP_LENGTHS if per_L[str(L)]["silent"]["sgc"] is not None]
        zpr_vals = [per_L[str(L)]["silent"]["z_partner_rate"] for L in MULTIHOP_LENGTHS if per_L[str(L)]["silent"]["z_partner_rate"] is not None]
        cos_vals = [per_L[str(L)]["silent"]["coset_acc"] for L in MULTIHOP_LENGTHS if per_L[str(L)]["silent"]["coset_acc"] is not None]

        return {
            "per_L": per_L,
            "mh_silent_mean": mh_silent_mean,
            "mh_olive_mean": mh_olive_mean,
            "mh_discrete_mean": mh_discrete_mean,
            "mh_raw_no_gauge_mean": mh_raw_mean,
            "mh_intact_468_mean": mh_intact_468,
            "mh_mid_scramble_468_mean": mh_scramble_468,
            "mh_mid_zero_468_mean": mh_zero_468,
            "mh_scramble_drop_468": float(mh_intact_468 - mh_scramble_468),
            "mh_zero_drop_468": float(mh_intact_468 - mh_zero_468),
            "mh_sgc_mean": float(np.mean(sgc_vals)) if len(sgc_vals) == len(MULTIHOP_LENGTHS) else None,
            "mh_zpr_mean": float(np.mean(zpr_vals)) if len(zpr_vals) == len(MULTIHOP_LENGTHS) else None,
            "mh_coset_mean": float(np.mean(cos_vals)) if len(cos_vals) == len(MULTIHOP_LENGTHS) else None,
            "max_inter_res": float(max_inter_res),
            "max_final_res": float(max_final_res),
            "max_eval_steps": int(max_eval_steps),
        }

    # =========================================================================
    # Zero-Shot Internal Counterfactual Multi-Hop Planning (`M4` — `THOUGHT-3`)
    # =========================================================================

    def eval_counterfactual_planning(
        self,
        plan_spec: dict,
        table: np.ndarray,
        group_name: str,
        seed: int,
        id_sym: int = 0,
        tol: float = EVAL_TOL,
        max_steps: int = EVAL_MAX_STEPS,
    ) -> dict:
        """
        Evaluate zero-shot internal counterfactual multi-hop planning with external world OFF:
          - From every start state `x in G`, internally rolls out the full binary generator tree
            of lengths `l = 1..5` (`2+4+8+16+32 = 62` candidate plans) via physical silent intermediate
            oscillator settling + final mouth readout settling.
          - Primary (`depth_agnostic`): given unseen query `(x, y)` at exact shortest distance `d in {2, 3, 4}`
            WITHOUT telling the system the depth `d`, select the plan `w*` among ALL 62 candidate plans
            minimizing physical mouth energy `E_mouth(o^{(x,w)}, c_y)`, and verify `x * w* == y` in the ground-truth group!
          - Secondary (`fixed_depth`): restrict candidate set to the `2^d` plans of exact length `d`.
          - Causal falsifier (`mid_scrambled`): permute internal rollout state across starts `x` immediately
            before the final rollout hop (proving internal rollout states causally drive plan selection!).
        """
        N = table.shape[0]
        _require(N == 24, "Counterfactual planning is defined on N=24 groups (2T, S_4)")
        R_all = self.materialize_R_real()
        M_id_T = np.ascontiguousarray(np.swapaxes(R_all[int(id_sym)], -2, -1), dtype=np.float64)
        z_idx = group_z_idx(group_name)

        # Deterministic derangement over the 24 starts for the planning scramble falsifier
        rng_p = np.random.default_rng([20261127, 40988, sum(ord(c) for c in group_name), int(seed)])
        start_perm = np.arange(N, dtype=np.int64)
        for _ in range(30):
            cand = rng_p.permutation(N)
            if not bool(np.any(cand == start_perm)):
                start_perm = cand
                break
        _require(not bool(np.any(start_perm == np.arange(N))), "Failed start derangement")

        # Roll out internal tree level-by-level: u_tree[l] has shape (24, 2^l, n_ch, d_ch) BEFORE final hop!
        # Wait: at length l, we start from U[x], apply l-1 silent intermediate hops, then final readout hop with gen l.
        # Even cleaner & faster: maintain `u_prefix[k]` = internal state after k silent hops (for k = 0..4), shape (24, 2^k, n_ch, d_ch)!
        a_gen, b_gen = plan_spec["generators"]
        max_plan_res = 0.0

        u_prefix: dict[int, np.ndarray] = {0: self.U[:, None, :, :].copy()}  # (24, 1, n_ch, d_ch)
        for k in range(1, PLANNING_MAX_LEN):
            # Parent has 2^{k-1} branches; each splits by right-multiplying with a_gen (bit=0) or b_gen (bit=1)
            u_par = u_prefix[k - 1]  # (24, 2^{k-1}, n_ch, d_ch)
            n_par = u_par.shape[1]
            # Order matches mask indexing in d409_tasks.py: bit (k-1) is the new generator!
            # For mask in 0..(2^k - 1): low (k-1) bits index parent, high bit (k-1) selects a_gen (0) vs b_gen (1).
            u_in = np.concatenate([u_par, u_par], axis=1)  # (24, 2^k, n_ch, d_ch)
            g_step = np.concatenate([
                np.full(N * n_par, a_gen, dtype=np.int64),
                np.full(N * n_par, b_gen, dtype=np.int64),
            ])
            # Flatten in (branch_half, start, parent_branch) order carefully:
            u_a_flat = u_par.reshape(N * n_par, self.n_ch, self.d_ch)
            u_b_flat = u_par.reshape(N * n_par, self.n_ch, self.d_ch)
            u_both = np.concatenate([u_a_flat, u_b_flat], axis=0)
            u_next, r_k, _ = self._chain_step_silent(u_both, g_step, R_all, M_id_T, tol=tol, max_steps=max_steps)
            if r_k > max_plan_res: max_plan_res = r_k
            u_a_out = u_next[:N * n_par].reshape(N, n_par, self.n_ch, self.d_ch)
            u_b_out = u_next[N * n_par:].reshape(N, n_par, self.n_ch, self.d_ch)
            u_prefix[k] = np.concatenate([u_a_out, u_b_out], axis=1)  # (24, 2^k, n_ch, d_ch)

        # Now compute final mouth readout energies for every length l = 1..5 (both intact and scrambled!)
        en_by_len: dict[int, np.ndarray] = {}      # (24, 2^l, 24)
        en_scr_by_len: dict[int, np.ndarray] = {}  # (24, 2^l, 24)
        gt_by_len: dict[int, np.ndarray] = {}      # (24, 2^l)

        for l in range(1, PLANNING_MAX_LEN + 1):
            n_par = 1 << (l - 1)
            n_seq = 1 << l
            u_par = u_prefix[l - 1]  # (24, n_par, n_ch, d_ch)
            u_par_scr = u_par[start_perm]  # scramble across start states before final hop!
            g_last = np.concatenate([
                np.full(N * n_par, a_gen, dtype=np.int64),
                np.full(N * n_par, b_gen, dtype=np.int64),
            ])
            u_flat = np.concatenate([
                u_par.reshape(N * n_par, self.n_ch, self.d_ch),
                u_par.reshape(N * n_par, self.n_ch, self.d_ch),
            ], axis=0)
            _, en_flat, r_f, _ = self._final_readout_hop(u_flat, g_last, R_all, tol=tol, max_steps=max_steps)
            if r_f > max_plan_res: max_plan_res = r_f
            en_a = en_flat[:N * n_par].reshape(N, n_par, N)
            en_b = en_flat[N * n_par:].reshape(N, n_par, N)
            en_by_len[l] = np.concatenate([en_a, en_b], axis=1)

            u_flat_scr = np.concatenate([
                u_par_scr.reshape(N * n_par, self.n_ch, self.d_ch),
                u_par_scr.reshape(N * n_par, self.n_ch, self.d_ch),
            ], axis=0)
            _, en_scr_flat, r_fs, _ = self._final_readout_hop(u_flat_scr, g_last, R_all, tol=tol, max_steps=max_steps)
            if r_fs > max_plan_res: max_plan_res = r_fs
            en_sa = en_scr_flat[:N * n_par].reshape(N, n_par, N)
            en_sb = en_scr_flat[N * n_par:].reshape(N, n_par, N)
            en_scr_by_len[l] = np.concatenate([en_sa, en_sb], axis=1)

            # Verify exact ground-truth endpoint for every (x, mask) matches cand_rel_endpoint_by_len[l]
            rel_ends = plan_spec["cand_rel_endpoint_by_len"][l]  # (2^l,)
            gt_mat = table[np.arange(N, dtype=np.int64)[:, None], rel_ends[None, :]]  # (24, 2^l)
            _require(gt_mat.shape == (N, n_seq), "Planning ground-truth shape mismatch")
            gt_by_len[l] = gt_mat

        # Concatenate all 62 candidate plans (l = 1..5) for depth-agnostic planning
        en_all_da = np.concatenate([en_by_len[l] for l in range(1, PLANNING_MAX_LEN + 1)], axis=1)          # (24, 62, 24)
        en_scr_all_da = np.concatenate([en_scr_by_len[l] for l in range(1, PLANNING_MAX_LEN + 1)], axis=1)  # (24, 62, 24)
        gt_all_da = np.concatenate([gt_by_len[l] for l in range(1, PLANNING_MAX_LEN + 1)], axis=1)          # (24, 62)

        da_by_d: dict[str, dict] = {}
        da_scr_by_d: dict[str, dict] = {}
        fixed_by_d: dict[str, dict] = {}

        for d in PLANNING_DEPTHS:
            qs = plan_spec["queries_by_d"][d]  # (n_q, 2) -> (x, y)
            xs = qs[:, 0]; ys = qs[:, 1]
            n_q = int(len(qs))

            # Depth-agnostic intact
            best_w_da = np.argmin(en_all_da[xs, :, ys], axis=-1)
            reached_da = gt_all_da[xs, best_w_da]
            ok_da = int(np.sum(reached_da == ys))
            z_da = int(np.sum(reached_da == table[z_idx, ys])) if z_idx is not None else None

            # Depth-agnostic scrambled
            best_w_scr = np.argmin(en_scr_all_da[xs, :, ys], axis=-1)
            reached_scr = gt_all_da[xs, best_w_scr]
            ok_scr = int(np.sum(reached_scr == ys))

            # Fixed-depth intact
            best_w_fix = np.argmin(en_by_len[d][xs, :, ys], axis=-1)
            reached_fix = gt_by_len[d][xs, best_w_fix]
            ok_fix = int(np.sum(reached_fix == ys))
            z_fix = int(np.sum(reached_fix == table[z_idx, ys])) if z_idx is not None else None

            da_by_d[str(d)] = {
                "d": int(d), "n_queries": n_q, "correct": ok_da, "acc": ok_da / float(n_q),
                "z_partner_count": z_da, "z_partner_rate": (z_da / float(n_q)) if z_da is not None else None,
                "chance": float(plan_spec["da_chance_by_d"][d]),
            }
            da_scr_by_d[str(d)] = {
                "d": int(d), "n_queries": n_q, "correct": ok_scr, "acc": ok_scr / float(n_q),
            }
            fixed_by_d[str(d)] = {
                "d": int(d), "n_queries": n_q, "correct": ok_fix, "acc": ok_fix / float(n_q),
                "z_partner_count": z_fix, "z_partner_rate": (z_fix / float(n_q)) if z_fix is not None else None,
                "chance": float(plan_spec["fixed_chance_by_d"][d]),
            }

        da_macro = float(np.mean([da_by_d[str(d)]["acc"] for d in PLANNING_DEPTHS]))
        da_scr_macro = float(np.mean([da_scr_by_d[str(d)]["acc"] for d in PLANNING_DEPTHS]))
        fixed_macro = float(np.mean([fixed_by_d[str(d)]["acc"] for d in PLANNING_DEPTHS]))
        da_zpr_macro = (
            float(np.mean([da_by_d[str(d)]["z_partner_rate"] for d in PLANNING_DEPTHS]))
            if z_idx is not None
            else None
        )

        return {
            "da_by_d": da_by_d,
            "da_scr_by_d": da_scr_by_d,
            "fixed_by_d": fixed_by_d,
            "da_plan_macro_acc": da_macro,
            "da_plan_scr_macro_acc": da_scr_macro,
            "da_plan_scramble_drop": float(da_macro - da_scr_macro),
            "da_plan_zpr_macro": da_zpr_macro,
            "fixed_plan_macro_acc": fixed_macro,
            "da_chance_macro": float(plan_spec["da_chance_macro"]),
            "fixed_chance_macro": float(plan_spec["fixed_chance_macro"]),
            "max_plan_res": float(max_plan_res),
        }


# =============================================================================
# Joint Same-Channel Homomorphism Diagnostics
# =============================================================================

def compute_homomorphism_diagnostics(system: MultiHopLieTransportSystem, table: np.ndarray, group_name: str) -> dict:
    N = table.shape[0]
    N2 = float(N * N)
    d = system.d_ch
    Id = np.eye(d, dtype=np.float64)
    z_idx = group_z_idx(group_name)
    R_all = system.materialize_R_real()  # (N, n_ch, d, d)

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
        z_tr = float(np.trace(R_hat[z_idx]) / float(d)) if z_idx is not None else None
        v4_dev = (
            float(min(np.linalg.norm(R_hat[v] - Id) / np.sqrt(float(d)) for v in S4_V4_NONID))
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
        elif group_name == "S_4":
            is_faithful = bool(opt_rel_anti < 0.25 and v4_dev is not None and v4_dev > 0.50)
            is_quotient = bool(opt_rel_anti < 0.25 and v4_dev is not None and v4_dev <= 0.50)
        else:
            is_faithful, is_quotient = False, False

        per_channel.append({
            "ch": int(c),
            "orth_gauge_anti_res": orth_anti,
            "opt_gauge_rel_anti_res": opt_rel_anti,
            "commutator_norm": comm_norm,
            "center_trace": z_tr,
            "v4_dev_norm": v4_dev,
            "w_block_norm": float(np.linalg.norm(system.W[:, d * c:d * (c + 1)])),
            "is_faithful_lift": is_faithful,
            "is_quotient_hom": is_quotient,
        })

    best_ch = min(per_channel, key=lambda x: x["opt_gauge_rel_anti_res"])
    return {
        "per_channel": per_channel,
        "opt_gauge_rel_anti_res_mean": float(np.mean([x["opt_gauge_rel_anti_res"] for x in per_channel])),
        "opt_gauge_rel_anti_res_min": float(best_ch["opt_gauge_rel_anti_res"]),
        "n_homomorphic_channels": int(sum(1 for x in per_channel if x["opt_gauge_rel_anti_res"] < 0.25)),
        "best_channel_idx": int(best_ch["ch"]),
        "best_channel_center_trace": best_ch["center_trace"],
        "best_channel_v4_dev_norm": best_ch["v4_dev_norm"],
        "has_faithful_lift": bool(any(x["is_faithful_lift"] for x in per_channel)),
        "has_quotient_hom": bool(any(x["is_quotient_hom"] for x in per_channel)),
    }


# =============================================================================
# Enhanced Finite-Difference EP Gradcheck (Explicit Norms + Mixed Criterion)
# =============================================================================

def _real_inner(A: np.ndarray, B: np.ndarray) -> float:
    if np.iscomplexobj(A) or np.iscomplexobj(B):
        return float(np.sum(np.real(np.conj(A) * B)))
    return float(np.sum(A * B))


def _loss_scalar(system: MultiHopLieTransportSystem, o_eq: np.ndarray, y_targets: np.ndarray) -> float:
    diff = o_eq - system.codes[y_targets]
    return float(0.5 * np.mean(np.sum(diff * diff, axis=-1)))


def _grade_block(ep_v: np.ndarray, fd_v: np.ndarray) -> dict:
    ep_norm = float(np.linalg.norm(ep_v))
    fd_norm = float(np.linalg.norm(fd_v))
    abs_err = float(np.linalg.norm(ep_v - fd_v))
    cosine = float(np.dot(ep_v, fd_v) / max(ep_norm * fd_norm, 1e-15))
    rel_err = float(abs_err / max(fd_norm, 1e-15))
    stationary_pass = bool(ep_norm <= GRADCHECK_STAT_NORM_THRESHOLD and fd_norm <= GRADCHECK_STAT_NORM_THRESHOLD)
    relative_pass = bool(cosine >= GRADCHECK_COS_THRESHOLD and rel_err <= GRADCHECK_REL_THRESHOLD)
    return {
        "n_dirs": int(len(ep_v)),
        "ep_norm": ep_norm,
        "fd_norm": fd_norm,
        "abs_err": abs_err,
        "cosine": cosine,
        "rel_err": rel_err,
        "stationary_zero": stationary_pass,
        "passed": bool(relative_pass or stationary_pass),
    }


def run_gradcheck_on_system(
    system: MultiHopLieTransportSystem,
    regime: str = "ideal",
    checkpoint_label: str = "init",
    n_dirs: int = 10,
    seed: int = 42,
    batch: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
) -> dict:
    rng = np.random.default_rng([20261127, 40999, system.n_symbols, seed])
    N = system.n_symbols
    if batch is None:
        g1 = np.arange(16, dtype=np.int64) % N
        g2 = (np.arange(16, dtype=np.int64) * 5 + 3) % N
        y_targets = rng.integers(0, N, size=16, dtype=np.int64)
        batch_source = f"synthetic_16_N{N}"
    else:
        g1, g2, y_targets = [np.asarray(x, dtype=np.int64) for x in batch]
        batch_source = f"real_heldin_batch_{len(g1)}_N{N}"

    eps = 1e-6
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
    blocks["W"] = _grade_block(np.array(ep_vals), np.array(fd_vals))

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
        blocks[bname] = _grade_block(np.array(ep_vals), np.array(fd_vals))

    all_passed = bool(all(b["passed"] for b in blocks.values()))
    return {
        "arm": system.arm, "n_symbols": N, "transport": system.transport,
        "n_ch": system.n_ch, "d_ch": system.d_ch,
        "checkpoint": checkpoint_label, "batch_source": batch_source, "regime": regime,
        "beta": beta, "tol": tol,
        "free_res": grads["free_res"], "pos_res": grads["pos_res"], "neg_res": grads["neg_res"],
        "free_steps": grads["free_steps"], "pos_steps": grads["pos_steps"], "neg_steps": grads["neg_steps"],
        "manifold": system.manifold_integrity(),
        "blocks": blocks,
        "all_passed": all_passed,
    }


if __name__ == "__main__":
    import time
    from d409_tasks import (
        make_2t_table,
        make_e_minus_table,
        make_multihop_word_suite,
        make_planning_spec,
        make_shared_codebook,
        make_task_split,
    )

    print("=== Verifying All 4 Arms (Matched D_T2=16) Init EP Gradchecks & Silent-Settle Exactness ===")
    cb24 = make_shared_codebook(42, 24)
    cb32 = make_shared_codebook(42, 32)
    for arm, cb, N in [("SU2_ch4", cb24, 24), ("SO3pad1_ch4", cb24, 24), ("SO4_ch4", cb24, 24), ("Sp2_ch2", cb32, 32)]:
        m = MultiHopLieTransportSystem(arm, cb, seed=42, n_symbols=N, w_init_scale=0.25)
        mi = m.manifold_integrity()
        gc_id = run_gradcheck_on_system(m, "ideal", f"init_N{N}", n_dirs=10, seed=42)
        gc_pr = run_gradcheck_on_system(m, "finite_beta_prod", f"init_N{N}", n_dirs=10, seed=42)
        id_c = min(v["cosine"] for v in gc_id["blocks"].values()); id_r = max(v["rel_err"] for v in gc_id["blocks"].values())
        pr_c = min(v["cosine"] for v in gc_pr["blocks"].values()); pr_r = max(v["rel_err"] for v in gc_pr["blocks"].values())
        # Verify silent settle agrees with M @ u to < 1e-5
        R_all = m.materialize_R_real()
        g1 = np.arange(16, dtype=np.int64) % N
        g2 = (np.arange(16, dtype=np.int64) * 3 + 1) % N
        u_sil, r_sil, _ = m._chain_step_silent(m.U[g1], g2, R_all, None)
        u_exact = vec_normalize(np.einsum("bcij,bcj->bci", R_all[g2], m.U[g1]))
        sil_err = float(np.max(np.abs(u_sil - u_exact)))
        print(
            f"{arm:12s} (D={m.D_t2}, n_ch={m.n_ch}, d_ch={m.d_ch}) | "
            f"EP-id: cos>={id_c:.7f} rel<={id_r:.6f} | EP-pr: cos>={pr_c:.6f} rel<={pr_r:.5f} | "
            f"sil_err={sil_err:.2e} (res={r_sil:.2e}) | orth<={mi['max_orth_err']:.1e}"
        )
        _require(gc_id["all_passed"] and gc_pr["all_passed"], f"Init gradcheck failed on {arm}")
        _require(sil_err < 1e-5 and mi["max_orth_err"] < 1e-12 and mi["max_det_err"] < 1e-12, f"Integrity failed on {arm}")

    # Benchmark 1 full 600-sweep episode + full multi-hop + planning eval on 1 CPU!
    T2t, _ = make_2t_table()
    sp24 = make_task_split(T2t, "2T", 101)
    tr24 = sp24["train_pairs"]; y24 = T2t[tr24[:, 0], tr24[:, 1]]
    ws24 = make_multihop_word_suite(T2t, "2T", 101)
    ps24 = make_planning_spec(T2t, "2T")
    t1 = time.time()
    m24 = MultiHopLieTransportSystem("SU2_ch4", make_shared_codebook(101, 24), seed=101, n_symbols=24)
    for _ in range(600):
        m24.adapt_step(tr24[:, 0], tr24[:, 1], y24, lr_W=0.42, lr_op=16.0, wd_W=0.018)
    t_adapt24 = time.time() - t1
    t_e1 = time.time()
    mh24 = m24.eval_multihop_suite(ws24, T2t, "2T")
    pl24 = m24.eval_counterfactual_planning(ps24, T2t, "2T", seed=101)
    t_eval24 = time.time() - t_e1

    Tem, _ = make_e_minus_table()
    sp32 = make_task_split(Tem, "E_minus", 101)
    tr32 = sp32["train_pairs"]; y32 = Tem[tr32[:, 0], tr32[:, 1]]
    ws32 = make_multihop_word_suite(Tem, "E_minus", 101)
    t2 = time.time()
    m32 = MultiHopLieTransportSystem("Sp2_ch2", make_shared_codebook(101, 32), seed=101, n_symbols=32)
    for _ in range(600):
        m32.adapt_step(tr32[:, 0], tr32[:, 1], y32, lr_W=0.35, lr_op=13.0, wd_W=0.016)
    t_adapt32 = time.time() - t2
    t_e2 = time.time()
    mh32 = m32.eval_multihop_suite(ws32, Tem, "E_minus")
    t_eval32 = time.time() - t_e2

    est_min = (135 * (t_adapt24 + t_eval24) + 60 * (t_adapt32 + t_eval32)) / 60.0
    print(
        f"BENCHMARK (1 CPU, 600 sweeps): N=24 SU2_ch4 adapt={t_adapt24:.1f}s eval={t_eval24:.1f}s "
        f"(mh={mh24['mh_silent_mean']:.3f}, scr={mh24['mh_mid_scramble_468_mean']:.3f}, da_plan={pl24['da_plan_macro_acc']:.3f}, scr_plan={pl24['da_plan_scr_macro_acc']:.3f}) | "
        f"N=32 Sp2_ch2 adapt={t_adapt32:.1f}s eval={t_eval32:.1f}s "
        f"(mh={mh32['mh_silent_mean']:.3f}, scr={mh32['mh_mid_scramble_468_mean']:.3f}) | "
        f"Est 15-seed fresh cohort: {est_min:.1f} min!"
    )
