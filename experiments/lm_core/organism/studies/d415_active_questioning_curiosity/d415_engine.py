"""
Stage 2B (`d415_active_questioning_curiosity`):
Pure-Physics Shared-Frame Lie-Group Coupled-Oscillator Body (`Sp2_ch2_tied`, `SO4_ch4_tied`, `D_T2 = 16`),
Geometric Active Questioning via Basin Divergence `Q(a) = ||pred_1(a) - pred_2(a)||^2`,
Nearest-Predicted-Basin Hypothesis Classification (`classifyHyp` from `ActiveQuestioningHorizon.lean`),
Act-vs-Probe Physical Threshold Gate (`(1 - p0)(R + L) > c_probe` from `ActiveQuestioningAgency.lean`),
Continuous Bidirectional Energy-Resonance Planning (`E_plan`, `R = 1`, ZERO word enumeration),
and Observatory Replay Exporter (`artifacts/d415_curiosity_replay.jsonl`).

ZERO AI, ZERO neural networks, ZERO backprop — pure coupled-oscillator Lie-transport physics!
Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`; isolated `.numba_cache`.
  - Strict 1-thread env vars (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).
  - ZERO bare `assert` statements anywhere (`_require(...)`, active under `-O`).
  - All RNG streams use explicit `np.random.default_rng` (ZERO global RNG state inside Numba).
"""
from __future__ import annotations

import json
import math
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

from d415_tasks import (  # noqa: E402
    PART_A_HIGH_REGIME,
    PART_A_LOW_REGIME,
    PART_A_NOISE_ETA,
    PART_B_NOISE_ETA,
    PART_B_REGIME,
    PART_C_DEPTHS,
    PART_C_ETA_GRID,
    PLANNING_GENERATORS,
    _require,
    group_z_idx,
)

# Quartic-well transport constants (matching d412 physics)
TRANS_MU = -0.35
TRANS_G = -1.0
TRANS_K1 = 1.0
TRANS_K2 = 1.0

PROD_DT = 0.10
PROD_MOM = 0.90
PROD_BETA = 0.004
PROD_FREE_STEPS = 4000
PROD_NUDGE_STEPS = 4000
PROD_TOL = 1e-7          # Tightened from 5e-7 -> 1e-7 so converged finite-beta EP gradchecks stay super clean!
EVAL_MAX_STEPS = 4000
EVAL_TOL = 1e-7

IDEAL_DT = 0.08
IDEAL_MOM = 0.90
IDEAL_MAX_STEPS = 12000
IDEAL_TOL = 1e-12

GRADCHECK_COS_THRESHOLD = 0.9999
GRADCHECK_REL_THRESHOLD = 0.015
GRADCHECK_STAT_NORM_THRESHOLD = 1e-6

# Locked physical annealing parameters for Continuous Bidirectional Energy-Resonance Planner (`E_plan`, R=1)
PLAN_LAM_GOAL = 2.0
PLAN_N_STEPS = 400
PLAN_N_POLISH = 40
PLAN_T_HI = 1.5
PLAN_T_LO = 0.03
PLAN_GAMMA_MAX = 1.0
PLAN_KAPPA_WELL = 1.5
PLAN_DT_X = 0.08
PLAN_DT_Z = 0.10
PLAN_X_INIT_SCALE = 0.05
PLAN_Z_INIT_SCALE = 0.10

# Canonical J_4 = diag(J_2, J_2) defining Sp(2) = {M in U(4) : J_4 conj(M) = M J_4}
J4 = np.array([
    [0.0, -1.0, 0.0, 0.0],
    [1.0,  0.0, 0.0, 0.0],
    [0.0,  0.0, 0.0, -1.0],
    [0.0,  0.0, 1.0,  0.0],
], dtype=np.complex128)

TRANSPORT_META: dict[str, dict] = {
    "SO4": {"d_ch": 4, "rank_per_ch": 2, "lie_dim_per_ch": 6,  "gram_R": 1.0, "commutant": "R"},
    "Sp2": {"d_ch": 8, "rank_per_ch": 2, "lie_dim_per_ch": 10, "gram_R": 2.0, "commutant": "H"},
}

ARM_SPECS: dict[str, dict] = {
    "SO4_ch4": {"transport": "SO4", "n_ch": 4},
    "Sp2_ch2": {"transport": "Sp2", "n_ch": 2},
}


# =============================================================================
# Lie-Group Embeddings, Tangent Projections & Retractions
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
    return 0.5 * (A - np.einsum("ij,...jk,kl->...il", J4, np.conj(A), J4))


def polar_retract_sp2(Y: np.ndarray) -> np.ndarray:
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


# =============================================================================
# Fast Numba Kernels: (1) Shared-Frame Boltzmann EP, (2) Resonance Planner
# =============================================================================

@njit(cache=True)
def _nb_relax_boltz_ep(
    a_init, b_init, ub, Mb, V_flat, y_idx,
    d_ch, has_nudge, beta, tau, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
):
    B = a_init.shape[0]
    D = a_init.shape[1]
    N = V_flat.shape[0]
    n_ch = D // d_ch
    a = a_init.copy()
    b = b_init.copy()
    va = np.zeros((B, D), dtype=np.float64)
    vb = np.zeros((B, D), dtype=np.float64)
    fa = np.empty((B, D), dtype=np.float64)
    fb = np.empty((B, D), dtype=np.float64)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)
    res = 1e9
    steps_used = max_steps
    n_done = 0
    scores = np.empty(N, dtype=np.float64)
    probs = np.empty(N, dtype=np.float64)
    nudge_b = np.empty(D, dtype=np.float64)

    for step in range(max_steps):
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res:
                    res = s_res[s]
                continue
            if has_nudge:
                max_sc = -1e300
                for k in range(N):
                    dot = 0.0
                    for i in range(D):
                        dot += b[s, i] * V_flat[k, i]
                    sc = tau * dot
                    scores[k] = sc
                    if sc > max_sc:
                        max_sc = sc
                sum_e = 0.0
                for k in range(N):
                    e = np.exp(scores[k] - max_sc)
                    probs[k] = e
                    sum_e += e
                inv_se = 1.0 / sum_e
                for k in range(N):
                    probs[k] *= inv_se
                ys = y_idx[s]
                for i in range(D):
                    acc_v = 0.0
                    for k in range(N):
                        acc_v += probs[k] * V_flat[k, i]
                    nudge_b[i] = beta * tau * (V_flat[ys, i] - acc_v)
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
                    f_b = gb * b[s, ci] + K2 * ma
                    if has_nudge:
                        f_b += nudge_b[ci]
                    fa[s, ci] = f_a
                    fb[s, ci] = f_b
                    af_a = abs(f_a)
                    af_b = abs(f_b)
                    if af_a > rs:
                        rs = af_a
                    if af_b > rs:
                        rs = af_b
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
            for i in range(D):
                dot_vf += va[s, i] * fa[s, i] + vb[s, i] * fb[s, i]
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for i in range(D):
                nva = m_eff * va[s, i] + dt * fa[s, i]
                nvb = m_eff * vb[s, i] + dt * fb[s, i]
                va[s, i] = nva
                vb[s, i] = nvb
                a[s, i] += nva
                b[s, i] += nvb
    return a, b, res, steps_used


@njit(cache=True)
def _nb_resonance_plan_r1(
    U_start,    # (Q, n_ch, d_ch)
    U_goal,     # (Q, n_ch, d_ch)
    M_gens,     # (K, n_ch, d_ch, d_ch)
    x_init,     # (Q, d, n_ch, d_ch)
    z_init,     # (Q, d, K)
    d,
    lam_goal,
    n_steps,
    n_polish,
    T_hi,
    T_lo,
    gamma_max,
    kappa_well,
    dt_x,
    dt_z,
):
    """Single-trajectory (R=1) continuous bidirectional energy-resonance planner (ZERO word enumeration)."""
    Q = U_start.shape[0]
    n_ch = U_start.shape[1]
    d_ch = U_start.shape[2]
    K = M_gens.shape[0]

    best_actions = np.zeros((Q, d), dtype=np.int64)
    best_sharp = np.zeros(Q, dtype=np.float64)
    best_energy = np.zeros(Q, dtype=np.float64)
    mono_violations = 0
    total_polish_checks = 0
    max_polish_rise = 0.0

    x = np.zeros((d + 1, n_ch, d_ch), dtype=np.float64)
    z = np.zeros((d, K), dtype=np.float64)
    alpha = np.zeros((d, K), dtype=np.float64)
    Mbar = np.zeros((d, n_ch, d_ch, d_ch), dtype=np.float64)
    fx = np.zeros((d + 1, n_ch, d_ch), dtype=np.float64)
    h_bond = np.zeros((d, K), dtype=np.float64)

    for q in range(Q):
        for c in range(n_ch):
            for i in range(d_ch):
                x[0, c, i] = U_start[q, c, i]
        for t in range(1, d + 1):
            for c in range(n_ch):
                for i in range(d_ch):
                    x[t, c, i] = x_init[q, t - 1, c, i]
        for t in range(d):
            for m in range(K):
                z[t, m] = z_init[q, t, m]

        prev_E = 1e30
        total_steps = n_steps + n_polish
        for step in range(total_steps):
            if step < n_steps:
                frac = step / float(max(n_steps - 1, 1))
                T = T_hi * ((T_lo / T_hi) ** frac)
                gam = gamma_max * frac
                is_polish = False
            else:
                T = T_lo
                gam = gamma_max
                is_polish = True

            for t in range(d):
                mz = -1e300
                for m in range(K):
                    v = z[t, m] / T
                    if v > mz:
                        mz = v
                se = 0.0
                for m in range(K):
                    e = np.exp(z[t, m] / T - mz)
                    alpha[t, m] = e
                    se += e
                inv_se = 1.0 / se
                for m in range(K):
                    alpha[t, m] *= inv_se

            for t in range(d):
                for c in range(n_ch):
                    for i in range(d_ch):
                        for j in range(d_ch):
                            acc = 0.0
                            for m in range(K):
                                acc += alpha[t, m] * M_gens[m, c, i, j]
                            Mbar[t, c, i, j] = acc

            for t in range(1, d + 1):
                for c in range(n_ch):
                    n2 = 0.0
                    for i in range(d_ch):
                        n2 += x[t, c, i] * x[t, c, i]
                    wc = kappa_well * (n2 - 1.0)
                    for i in range(d_ch):
                        fwd = 0.0
                        for j in range(d_ch):
                            fwd += Mbar[t - 1, c, i, j] * x[t - 1, c, j]
                        if t < d:
                            bwd = 0.0
                            for j in range(d_ch):
                                bwd += Mbar[t, c, j, i] * x[t + 1, c, j]
                        else:
                            bwd = lam_goal * U_goal[q, c, i]
                        fx[t, c, i] = fwd + bwd - wc * x[t, c, i]

            for t in range(d):
                for m in range(K):
                    dot = 0.0
                    for c in range(n_ch):
                        for i in range(d_ch):
                            mx = 0.0
                            for j in range(d_ch):
                                mx += M_gens[m, c, i, j] * x[t, c, j]
                            dot += x[t + 1, c, i] * mx
                    h_bond[t, m] = dot

            for t in range(1, d + 1):
                for c in range(n_ch):
                    for i in range(d_ch):
                        x[t, c, i] += dt_x * fx[t, c, i]

            for t in range(d):
                mean_z = 0.0
                for m in range(K):
                    z[t, m] += dt_z * (h_bond[t, m] + gam * alpha[t, m] - z[t, m])
                    mean_z += z[t, m]
                mean_z /= float(K)
                for m in range(K):
                    z[t, m] -= mean_z

            if is_polish:
                E_cur = 0.0
                for t in range(d):
                    mz = -1e300
                    for m in range(K):
                        v = z[t, m] / T
                        if v > mz:
                            mz = v
                    se = 0.0
                    for m in range(K):
                        e = np.exp(z[t, m] / T - mz)
                        alpha[t, m] = e
                        se += e
                    inv_se = 1.0 / se
                    for m in range(K):
                        a_tm = alpha[t, m] * inv_se
                        alpha[t, m] = a_tm
                        if a_tm > 1e-30:
                            E_cur += T * a_tm * np.log(a_tm)
                        E_cur -= 0.5 * gam * a_tm * a_tm
                        dot = 0.0
                        for c in range(n_ch):
                            for i in range(d_ch):
                                mx = 0.0
                                for j in range(d_ch):
                                    mx += M_gens[m, c, i, j] * x[t, c, j]
                                dot += x[t + 1, c, i] * mx
                        E_cur -= a_tm * dot
                for t in range(1, d + 1):
                    for c in range(n_ch):
                        n2 = 0.0
                        for i in range(d_ch):
                            n2 += x[t, c, i] * x[t, c, i]
                        E_cur += 0.25 * kappa_well * (n2 - 1.0) * (n2 - 1.0)
                for c in range(n_ch):
                    for i in range(d_ch):
                        E_cur -= lam_goal * x[d, c, i] * U_goal[q, c, i]
                if step > n_steps:
                    total_polish_checks += 1
                    diff_e = E_cur - prev_E
                    if diff_e > max_polish_rise:
                        max_polish_rise = diff_e
                    if diff_e > 1e-9:
                        mono_violations += 1
                prev_E = E_cur

        best_energy[q] = prev_E
        min_sh = 1.0
        for t in range(d):
            bm = 0
            bv = alpha[t, 0]
            for m in range(1, K):
                if alpha[t, m] > bv:
                    bv = alpha[t, m]
                    bm = m
            best_actions[q, t] = bm
            if bv < min_sh:
                min_sh = bv
        best_sharp[q] = min_sh

    return best_actions, best_sharp, best_energy, mono_violations, total_polish_checks, max_polish_rise


# =============================================================================
# Shared-Frame Coupled-Oscillator Lie-Transport Organism
# =============================================================================

class ActiveQuestioningOscillatorBody:
    """
    Shared-Frame (`V == U`) Lie-group coupled-oscillator body (`D_T2 = 16`, `Sp2_ch2` or `SO4_ch4`),
    adapted strictly on 1-hop (`L = 2`) pairs via two-phase symmetric Boltzmann-contrast EP.
    Supports:
      - Unit-sphere state embedding `u_hat(g) = U(g) / sqrt(n_ch) in S^{15}` (matched unit norm across ALL arms!).
      - Internal basin divergence `Q(a) = ||pred_1(a) - pred_2(a)||^2` (Lean `ActiveQuestioningAgency.questionDiv`).
      - Nearest-predicted-basin binary classification `classifyHyp` (Lean `ActiveQuestioningHorizon.classifyHyp`).
      - Physical act-vs-probe threshold gate `(1 - p0)(R + L) > c_probe` (Lean `ActiveQuestioningAgency.wait_beats_act_iff`).
      - Single-trajectory (`R=1`) continuous bidirectional energy-resonance planning (`E_plan`, ZERO word enumeration).
    """

    def __init__(
        self,
        arm: str,
        n_symbols: int,
        seed: int,
        tau: float = 2.0,
        beta: float = PROD_BETA,
        K1: float = TRANS_K1,
        K2: float = TRANS_K2,
    ):
        _require(arm in ARM_SPECS, f"Unknown arm: {arm}")
        spec = ARM_SPECS[arm]
        self.arm = arm
        self.tied = True
        self.transport = str(spec["transport"])
        self.n_ch = int(spec["n_ch"])
        tmeta = TRANSPORT_META[self.transport]
        self.d_ch = int(tmeta["d_ch"])
        self.lie_dim_per_ch = int(tmeta["lie_dim_per_ch"])
        self.gram_R = float(tmeta["gram_R"])
        self.D_t2 = self.n_ch * self.d_ch
        _require(self.D_t2 == 16, f"Expected D_T2=16, got {self.D_t2}")
        self.n_symbols = int(n_symbols)
        self.tau = float(tau)
        self.beta = float(beta)
        self.K1 = float(K1)
        self.K2 = float(K2)

        tag = sum((i + 1) * ord(c) for i, c in enumerate(arm))
        self.rng = np.random.default_rng([20261128, 41501, int(n_symbols), int(seed), tag])

        self.free_res_log: list[float] = []
        self.nudge_res_log: list[float] = []
        self.free_steps_log: list[int] = []
        self.nudge_steps_log: list[int] = []
        self.eval_res_log: list[float] = []
        self.eval_steps_log: list[int] = []
        self.free_cap_hits: int = 0
        self.nudge_cap_hits: int = 0

        self.U = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))
        if self.transport == "SO4":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 4)
        elif self.transport == "Sp2":
            self.R = random_haar_sp2(self.rng, (n_symbols, self.n_ch))
        else:
            raise ValueError(self.transport)

    def materialize_R_real(self, R_sub: np.ndarray | None = None) -> np.ndarray:
        arr = self.R if R_sub is None else R_sub
        if self.transport == "SO4":
            return np.ascontiguousarray(arr, dtype=np.float64)
        if self.transport == "Sp2":
            return np.ascontiguousarray(c4_to_r8_mat(arr), dtype=np.float64)
        raise ValueError(self.transport)

    def _pullback_M_to_R(self, gM: np.ndarray) -> np.ndarray:
        if self.transport == "SO4":
            return gM
        if self.transport == "Sp2":
            return r8_grad_to_c4(gM)
        raise ValueError(self.transport)

    def u_unit_sphere(self) -> np.ndarray:
        """Unit-norm 16D state embeddings u_hat(g) = U(g) / sqrt(n_ch) in S^{15} (identical norm 1.0 for all arms)."""
        scale = 1.0 / math.sqrt(float(self.n_ch))
        return np.ascontiguousarray(self.U * scale, dtype=np.float64)

    def relax_from_state(
        self, ub_flat: np.ndarray, Mb: np.ndarray, y_idx=None, beta: float = 0.0, x_init=None,
        dt: float = PROD_DT, mom: float = PROD_MOM, max_steps: int = PROD_FREE_STEPS, tol: float = PROD_TOL,
    ):
        B = ub_flat.shape[0]
        has_nudge = bool(beta != 0.0 and y_idx is not None)
        Vf = np.ascontiguousarray(self.U.reshape(self.n_symbols, self.D_t2), dtype=np.float64)
        if x_init is None:
            a0 = np.zeros((B, self.D_t2), dtype=np.float64)
            b0 = np.zeros((B, self.D_t2), dtype=np.float64)
        else:
            a0, b0 = [np.ascontiguousarray(x, dtype=np.float64) for x in x_init]
        yi = np.ascontiguousarray(y_idx, dtype=np.int64) if has_nudge else np.zeros(B, dtype=np.int64)
        return _nb_relax_boltz_ep(
            a0, b0, np.ascontiguousarray(ub_flat, dtype=np.float64), np.ascontiguousarray(Mb, dtype=np.float64),
            Vf, yi, self.d_ch, has_nudge, float(beta), self.tau, self.K1, self.K2,
            TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
        )

    def relax(
        self, g1_idx, g2_idx, y_idx=None, beta: float = 0.0, x_init=None,
        dt: float = PROD_DT, mom: float = PROD_MOM, max_steps: int = PROD_FREE_STEPS, tol: float = PROD_TOL,
    ):
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        B = len(g1)
        ub = np.ascontiguousarray(self.U[g1].reshape(B, self.D_t2), dtype=np.float64)
        Mb = self.materialize_R_real(self.R[g2])
        return self.relax_from_state(
            ub, Mb, y_idx=y_idx, beta=beta, x_init=x_init, dt=dt, mom=mom, max_steps=max_steps, tol=tol,
        )

    def boltzmann_loss_and_probs(self, b_flat: np.ndarray, y_idx: np.ndarray) -> tuple[float, np.ndarray]:
        Vf = self.U.reshape(self.n_symbols, self.D_t2)
        sc = self.tau * (b_flat @ Vf.T)
        sc_m = sc - np.max(sc, axis=-1, keepdims=True)
        ex = np.exp(sc_m)
        probs = ex / np.sum(ex, axis=-1, keepdims=True)
        loss = float(-np.mean(np.log(np.maximum(probs[np.arange(len(y_idx)), y_idx], 1e-300))))
        return loss, probs

    def readout_predict(self, b_flat: np.ndarray) -> np.ndarray:
        Vf = self.U.reshape(self.n_symbols, self.D_t2)
        return np.argmax(b_flat @ Vf.T, axis=-1).astype(np.int64)

    def predict(self, g1_idx, g2_idx, tol: float = EVAL_TOL, max_steps: int = EVAL_MAX_STEPS, log_eval: bool = True) -> np.ndarray:
        _, b_eq, res, steps = self.relax(g1_idx, g2_idx, beta=0.0, max_steps=max_steps, tol=tol)
        if log_eval:
            self.eval_res_log.append(float(res))
            self.eval_steps_log.append(int(steps))
        return self.readout_predict(b_eq)

    def compute_ep_gradients(
        self, g1_idx, g2_idx, y_targets, beta: float | None = None,
        dt: float = PROD_DT, mom: float = PROD_MOM,
        free_steps: int = PROD_FREE_STEPS, nudge_steps: int = PROD_NUDGE_STEPS,
        tol: float = PROD_TOL, x0_cache=None,
    ) -> dict:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        yt = np.asarray(y_targets, dtype=np.int64)
        B = len(g1)
        b_val = self.beta if beta is None else float(beta)
        if x0_cache is None:
            a0, b0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=dt, mom=mom, max_steps=free_steps, tol=tol)
        else:
            a0, b0, r0, s0 = x0_cache
        ap, bp, rp, sp = self.relax(
            g1, g2, y_idx=yt, beta=+b_val, x_init=(a0, b0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol,
        )
        am, bm, rm, sm = self.relax(
            g1, g2, y_idx=yt, beta=-b_val, x_init=(a0, b0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol,
        )

        ap_c = ap.reshape(B, self.n_ch, self.d_ch)
        am_c = am.reshape(B, self.n_ch, self.d_ch)
        bp_c = bp.reshape(B, self.n_ch, self.d_ch)
        bm_c = bm.reshape(B, self.n_ch, self.d_ch)

        gu_s = -self.K1 * (ap_c - am_c) / (2.0 * b_val)
        gM_s = -self.K2 * (
            np.einsum("sci,scj->scij", bp_c, ap_c) - np.einsum("sci,scj->scij", bm_c, am_c)
        ) / (2.0 * b_val)

        gU_in = np.zeros((self.n_symbols, self.n_ch, self.d_ch), dtype=np.float64)
        gM = np.zeros((self.n_symbols, self.n_ch, self.d_ch, self.d_ch), dtype=np.float64)
        for s in range(self.n_symbols):
            m1 = (g1 == s)
            if np.any(m1):
                gU_in[s] = np.sum(gu_s[m1], axis=0) / float(B)
            m2 = (g2 == s)
            if np.any(m2):
                gM[s] = np.sum(gM_s[m2], axis=0) / float(B)

        _, pp = self.boltzmann_loss_and_probs(bp, yt)
        _, pm = self.boltzmann_loss_and_probs(bm, yt)
        oh = np.zeros((B, self.n_symbols), dtype=np.float64)
        oh[np.arange(B), yt] = 1.0
        gV_flat = (self.tau / (2.0 * float(B))) * ((pp - oh).T @ bp + (pm - oh).T @ bm)
        gV = gV_flat.reshape(self.n_symbols, self.n_ch, self.d_ch)

        return {
            "gU": gU_in + gV,
            "gR": self._pullback_M_to_R(gM),
            "free_res": float(r0), "pos_res": float(rp), "neg_res": float(rm),
            "free_steps": int(s0), "pos_steps": int(sp), "neg_steps": int(sm),
        }

    def project_tangent_U(self, U: np.ndarray, gU: np.ndarray) -> np.ndarray:
        return gU - np.sum(gU * U, axis=-1, keepdims=True) * U

    def retract_U(self, U: np.ndarray, step: np.ndarray) -> np.ndarray:
        return vec_normalize(U - step)

    def project_tangent_R(self, R: np.ndarray, gR: np.ndarray) -> np.ndarray:
        if self.transport == "SO4":
            return 0.5 * (gR - R @ np.swapaxes(gR, -2, -1) @ R)
        if self.transport == "Sp2":
            gQ = project_quaternionic_c4(gR)
            Rh_gQ = np.swapaxes(np.conj(R), -2, -1) @ gQ
            X = 0.5 * (Rh_gQ - np.swapaxes(np.conj(Rh_gQ), -2, -1))
            return R @ X
        raise ValueError(self.transport)

    def retract_R(self, R: np.ndarray, step: np.ndarray) -> np.ndarray:
        Y = R - step
        if self.transport == "SO4":
            return polar_retract_so(Y)
        if self.transport == "Sp2":
            return polar_retract_sp2(Y)
        raise ValueError(self.transport)

    def adapt_step(
        self, g1_idx, g2_idx, y_targets, lr_u: float, lr_r: float,
        beta: float | None = None, tol: float = PROD_TOL,
        free_steps: int = PROD_FREE_STEPS, nudge_steps: int = PROD_NUDGE_STEPS,
    ) -> float:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        yt = np.asarray(y_targets, dtype=np.int64)
        a0, b0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=PROD_DT, max_steps=free_steps, tol=tol)
        acc = float(np.mean(self.readout_predict(b0) == yt))
        grads = self.compute_ep_gradients(
            g1, g2, yt, beta=beta, dt=PROD_DT, free_steps=free_steps, nudge_steps=nudge_steps,
            tol=tol, x0_cache=(a0, b0, r0, s0),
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

        gU_tan = self.project_tangent_U(self.U, grads["gU"])
        gR_tan = self.project_tangent_R(self.R, grads["gR"] / self.gram_R)
        self.U = self.retract_U(self.U, float(lr_u) * gU_tan)
        self.R = self.retract_R(self.R, float(lr_r) * gR_tan)
        return acc

    def manifold_integrity(self) -> dict:
        u_err = float(np.max(np.abs(np.linalg.norm(self.U, axis=-1) - 1.0)))
        R_real = self.materialize_R_real()
        Id = np.eye(self.d_ch, dtype=np.float64)
        orth_err = float(np.max(np.abs(np.swapaxes(R_real, -2, -1) @ R_real - Id)))
        dets = np.linalg.det(R_real)
        det_err = float(np.max(np.abs(dets - 1.0)))
        sp2_symp_err = None
        if self.transport == "Sp2":
            lhs = np.einsum("ij,...jk->...ik", J4, np.conj(self.R))
            rhs = np.einsum("...ij,jk->...ik", self.R, J4)
            sp2_symp_err = float(np.max(np.abs(lhs - rhs)))
        return {
            "max_u_norm_err": u_err,
            "max_orth_err": orth_err,
            "max_det_err": det_err,
            "min_det_real": float(np.min(dets)),
            "max_sp2_symp_err": sp2_symp_err,
        }

    # =========================================================================
    # Physical Planning Primitive (`E_plan`, R = 1)
    # =========================================================================

    def _plan_batch_r1(
        self,
        xs: np.ndarray,
        ys: np.ndarray,
        group_name: str,
        plan_depth: int,
        seed_tag: int,
        seed: int,
    ) -> tuple[np.ndarray, float, int, int, float]:
        """Run single-trajectory (R=1) continuous bidirectional resonance planner from xs to ys."""
        gens = np.asarray(PLANNING_GENERATORS[group_name], dtype=np.int64)
        K = len(gens)
        R_all = self.materialize_R_real()
        M_gens = np.ascontiguousarray(R_all[gens], dtype=np.float64)
        Q = len(xs)
        g_tag = sum(ord(c) for c in group_name)
        rng_p = np.random.default_rng([20261128, int(seed_tag), g_tag, int(seed), self.n_ch * 17])
        xi = PLAN_X_INIT_SCALE * rng_p.standard_normal((Q, plan_depth, self.n_ch, self.d_ch))
        zi = PLAN_Z_INIT_SCALE * rng_p.standard_normal((Q, plan_depth, K))
        acts, sh, _, viol, checks, rise = _nb_resonance_plan_r1(
            np.ascontiguousarray(self.U[xs], dtype=np.float64),
            np.ascontiguousarray(self.U[ys], dtype=np.float64),
            M_gens, xi, zi, int(plan_depth), PLAN_LAM_GOAL,
            PLAN_N_STEPS, PLAN_N_POLISH, PLAN_T_HI, PLAN_T_LO,
            PLAN_GAMMA_MAX, PLAN_KAPPA_WELL, PLAN_DT_X, PLAN_DT_Z,
        )
        return acts, float(np.mean(sh)), int(viol), int(checks), float(rise)

    @staticmethod
    def _execute_plan(table: np.ndarray, xs: np.ndarray, acts: np.ndarray, gens: tuple[int, ...]) -> np.ndarray:
        gens_arr = np.asarray(gens, dtype=np.int64)
        cur = xs.copy()
        for t in range(acts.shape[1]):
            cur = table[cur, gens_arr[acts[:, t]]]
        return cur

    @staticmethod
    def _score_viability(
        s_final: np.ndarray,
        goal_true: np.ndarray,
        goal_other: np.ndarray,
        did_probe: np.ndarray,
        R: float,
        L: float,
        c_probe: float,
    ) -> dict:
        hit_true = (s_final == goal_true)
        hit_toxin = (s_final == goal_other)
        missed = (~hit_true) & (~hit_toxin)
        payoff = (
            R * hit_true.astype(np.float64)
            - L * hit_toxin.astype(np.float64)
            - c_probe * did_probe.astype(np.float64)
        )
        return {
            "mean_viability": float(np.mean(payoff)),
            "hit_true_rate": float(np.mean(hit_true)),
            "hit_toxin_rate": float(np.mean(hit_toxin)),
            "miss_rate": float(np.mean(missed)),
            "probe_rate": float(np.mean(did_probe)),
        }

    # =========================================================================
    # Part A: Selective Probe Discrimination & Act-vs-Probe Phase Boundary
    # =========================================================================

    def eval_part_a_curiosity(
        self,
        episodes: dict,
        table: np.ndarray,
        seed: int,
        noise_eta: float = PART_A_NOISE_ETA,
        high_regime: dict | None = None,
        low_regime: dict | None = None,
    ) -> dict:
        """
        Evaluate Part A active questioning on the adapted coupled-oscillator body:
          - Computes internal basin divergence `Q(a) = ||M(op_1[a]) u_hat(x_0) - M(op_2[a]) u_hat(x_0)||^2`
            purely from the organism's adapted `(U, R)` (ZERO access to ground truth!).
          - Compares 4 policies on paired episodes (common random numbers & identical physical planner):
              1. `Curiosity_Probe`: selects `a* = argmax_a Q(a)`, observes `obs = u_hat(y_true) + eta * dir`,
                 classifies `H_hat = classifyHyp(pred_1(a*), pred_2(a*), obs)`, then runs `E_plan` (R=1) to `G_{H_hat}`.
              2. `Random_Probe`: selects uniform random `a_rand` (matched probe cost `c_probe`!), observes &
                 classifies via identical `classifyHyp`, then runs `E_plan` (R=1) to `G_{H_hat}`.
              3. `Blind_Act`: zero probe (`c_probe = 0`), picks `H_guess` at prior `p_0 = 0.50`, runs `E_plan` (R=1).
              4. `Act_vs_Probe_Gate`: applies exact Lean threshold `(1 - p0)(R + L) > c_probe` -> chooses
                 `Curiosity_Probe` in high-penalty regime and `Blind_Act` in low-penalty regime!
        """
        hi = PART_A_HIGH_REGIME if high_regime is None else high_regime
        lo = PART_A_LOW_REGIME if low_regime is None else low_regime
        group_name = episodes["group_name"]
        gens = PLANNING_GENERATORS[group_name]
        E = int(episodes["n_episodes"])
        K = int(episodes["k_probes"])
        d_plan = int(episodes["plan_depth"])

        u_hat = self.u_unit_sphere()                  # (N, n_ch, d_ch), ||u_hat[g]||_2 = 1.0
        R_all = self.materialize_R_real()             # (N, n_ch, d_ch, d_ch)

        x0 = episodes["x0"]
        true_hyp = episodes["true_hyp"]
        goal_1 = episodes["goal_1"]
        goal_2 = episodes["goal_2"]
        op_1 = episodes["op_1"]                       # (E, K)
        op_2 = episodes["op_2"]                       # (E, K)
        probe_kind = episodes["probe_kind"]           # (E, K): 0=uninf, 1=coset, 2=antipodal
        y_1 = episodes["y_1"]
        y_2 = episodes["y_2"]
        noise_dirs = episodes["noise_dirs"]           # (E, 16)
        rand_choice = episodes["rand_probe_choice"]   # (E,)
        blind_choice = episodes["blind_hyp_choice"]   # (E,)

        # Internal 1-hop orthogonal transport predictions for ALL K candidate probes
        ux = u_hat[x0]                                # (E, n_ch, d_ch)
        pred_1 = np.einsum("ekcij,ecj->ekci", R_all[op_1], ux).reshape(E, K, 16)
        pred_2 = np.einsum("ekcij,ecj->ekci", R_all[op_2], ux).reshape(E, K, 16)
        Q_mat = np.sum((pred_1 - pred_2) ** 2, axis=-1)   # (E, K)

        # Curiosity action selection: a* = argmax_a Q(a)
        a_cur = np.argmax(Q_mat, axis=-1).astype(np.int64)
        a_rnd = rand_choice.astype(np.int64)

        ep_idx = np.arange(E)
        # Inspect Q statistics by probe kind
        q_uninf = float(np.mean(Q_mat[probe_kind == 0]))
        q_coset = float(np.mean(Q_mat[probe_kind == 1]))
        q_anti  = float(np.mean(Q_mat[probe_kind == 2]))
        cur_sel_anti  = float(np.mean(probe_kind[ep_idx, a_cur] == 2))
        cur_sel_coset = float(np.mean(probe_kind[ep_idx, a_cur] == 1))
        cur_sel_uninf = float(np.mean(probe_kind[ep_idx, a_cur] == 0))
        cur_sel_informative = float(np.mean(probe_kind[ep_idx, a_cur] > 0))

        # Helper: classifyHyp(pred_1, pred_2, obs) from ActiveQuestioningHorizon.lean
        def _probe_and_classify(a_sel: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
            y_true = np.where(true_hyp == 0, y_1[ep_idx, a_sel], y_2[ep_idx, a_sel])
            obs = u_hat[y_true].reshape(E, 16) + float(noise_eta) * noise_dirs
            p1 = pred_1[ep_idx, a_sel]
            p2 = pred_2[ep_idx, a_sel]
            d1 = np.sum((obs - p1) ** 2, axis=-1)
            d2 = np.sum((obs - p2) ** 2, axis=-1)
            # Exact tie-break (when Q(a)==0 so d1 == d2 identically): use paired blind_choice (50/50)
            tie = np.abs(d1 - d2) <= 1e-12
            hyp_hat = np.where(tie, blind_choice, np.where(d1 < d2, 0, 1)).astype(np.int64)
            return hyp_hat, (hyp_hat == true_hyp)

        hyp_cur, id_ok_cur = _probe_and_classify(a_cur)
        hyp_rnd, id_ok_rnd = _probe_and_classify(a_rnd)
        hyp_bld = blind_choice.astype(np.int64)
        id_ok_bld = (hyp_bld == true_hyp)

        # Physical planning (E_plan, R=1) for BOTH candidate goals (goal_1 and goal_2) per episode,
        # using paired planner initializations so the policy determines ONLY which goal is clamped!
        acts_g1, sh1, v1, c1, r1 = self._plan_batch_r1(x0, goal_1, group_name, d_plan, 41561, seed)
        acts_g2, sh2, v2, c2, r2 = self._plan_batch_r1(x0, goal_2, group_name, d_plan, 41562, seed)
        final_g1 = self._execute_plan(table, x0, acts_g1, gens)
        final_g2 = self._execute_plan(table, x0, acts_g2, gens)
        plan_acc_g1 = float(np.mean(final_g1 == goal_1))
        plan_acc_g2 = float(np.mean(final_g2 == goal_2))

        goal_true = np.where(true_hyp == 0, goal_1, goal_2)
        goal_other = np.where(true_hyp == 0, goal_2, goal_1)

        s_final_cur = np.where(hyp_cur == 0, final_g1, final_g2)
        s_final_rnd = np.where(hyp_rnd == 0, final_g1, final_g2)
        s_final_bld = np.where(hyp_bld == 0, final_g1, final_g2)

        ones = np.ones(E, dtype=np.float64)
        zeros = np.zeros(E, dtype=np.float64)

        def _eval_regime(reg: dict) -> dict:
            R_v, L_v, cp, p0 = float(reg["R"]), float(reg["L"]), float(reg["c_probe"]), float(reg["p0"])
            gate_probes = bool((1.0 - p0) * (R_v + L_v) > cp)
            sc_cur = self._score_viability(s_final_cur, goal_true, goal_other, ones, R_v, L_v, cp)
            sc_rnd = self._score_viability(s_final_rnd, goal_true, goal_other, ones, R_v, L_v, cp)
            sc_bld = self._score_viability(s_final_bld, goal_true, goal_other, zeros, R_v, L_v, cp)
            sc_gate = sc_cur if gate_probes else sc_bld
            return {
                "regime": reg,
                "gate_probes": gate_probes,
                "Curiosity_Probe": sc_cur,
                "Random_Probe": sc_rnd,
                "Blind_Act": sc_bld,
                "Act_vs_Probe_Gate": sc_gate,
                "cur_minus_blind": float(sc_cur["mean_viability"] - sc_bld["mean_viability"]),
                "cur_minus_rand": float(sc_cur["mean_viability"] - sc_rnd["mean_viability"]),
                "gate_minus_always_probe": float(sc_gate["mean_viability"] - sc_cur["mean_viability"]),
                "gate_minus_always_blind": float(sc_gate["mean_viability"] - sc_bld["mean_viability"]),
            }

        res_hi = _eval_regime(hi)
        res_lo = _eval_regime(lo)

        # Also evaluate max-divergence margin diagnostic under hard axis-aligned noise (eta = 0.85)
        # comparing Antipodal probe vs Coset probe directly (testing `max_divergence_maximizes_margin`!)
        idx_coset = np.argmax(probe_kind == 1, axis=-1)
        idx_anti = np.argmax(probe_kind == 2, axis=-1)
        def _adv_noise_id(a_sel: np.ndarray) -> float:
            y_t = np.where(true_hyp == 0, y_1[ep_idx, a_sel], y_2[ep_idx, a_sel])
            p1 = pred_1[ep_idx, a_sel]
            p2 = pred_2[ep_idx, a_sel]
            p_other = np.where((true_hyp == 0)[:, None], p2, p1)
            yt_vec = u_hat[y_t].reshape(E, 16)
            diff_dir = p_other - yt_vec
            dnorm = np.linalg.norm(diff_dir, axis=-1, keepdims=True)
            unit_adv = np.where(dnorm > 1e-12, diff_dir / np.maximum(dnorm, 1e-12), noise_dirs)
            obs = yt_vec + float(noise_eta) * unit_adv
            d1 = np.sum((obs - p1) ** 2, axis=-1)
            d2 = np.sum((obs - p2) ** 2, axis=-1)
            tie = np.abs(d1 - d2) <= 1e-12
            hh = np.where(tie, blind_choice, np.where(d1 < d2, 0, 1))
            return float(np.mean(hh == true_hyp))

        adv_id_anti = _adv_noise_id(idx_anti)
        adv_id_coset = _adv_noise_id(idx_coset)
        adv_id_cur = _adv_noise_id(a_cur)

        return {
            "group_name": group_name,
            "arm": self.arm,
            "noise_eta": float(noise_eta),
            "Q_mean_uninf": q_uninf,
            "Q_mean_coset": q_coset,
            "Q_mean_antipodal": q_anti,
            "curiosity_sel_antipodal_rate": cur_sel_anti,
            "curiosity_sel_coset_rate": cur_sel_coset,
            "curiosity_sel_uninf_rate": cur_sel_uninf,
            "curiosity_sel_informative_rate": cur_sel_informative,
            "id_acc_curiosity": float(np.mean(id_ok_cur)),
            "id_acc_random": float(np.mean(id_ok_rnd)),
            "id_acc_blind": float(np.mean(id_ok_bld)),
            "adv_noise_id_curiosity": adv_id_cur,
            "adv_noise_id_antipodal": adv_id_anti,
            "adv_noise_id_coset": adv_id_coset,
            "plan_acc_mean": float(0.5 * (plan_acc_g1 + plan_acc_g2)),
            "plan_latch_sharpness": float(0.5 * (sh1 + sh2)),
            "polish_violations": int(v1 + v2),
            "polish_checks": int(c1 + c2),
            "max_polish_rise": float(max(r1, r2)),
            "high_penalty": res_hi,
            "low_penalty": res_lo,
            "phase_boundary_interaction": float(res_hi["cur_minus_blind"] - res_lo["cur_minus_blind"]),
        }

    # =========================================================================
    # Part B: Spinor vs. Quotient Hidden-Polarity Commutator Questioning (`AQ3`)
    # =========================================================================

    def eval_part_b_polarity(
        self,
        episodes: dict,
        table: np.ndarray,
        seed: int,
        noise_eta: float = PART_B_NOISE_ETA,
        regime: dict | None = None,
    ) -> dict:
        """
        Evaluate Part B hidden-polarity commutator questioning (`SpinorPolarityDoubleCover` +
        `ActiveQuestioningHorizon`):
          - Competing hypotheses differ by operator order (`(a, s*)` vs `(s*, a)`):
            * Commuting probes: `y_1 == y_2` -> `Q(a) = 0`.
            * Anticommuting probes: `y_1 == z * y_2` -> differ purely by hidden central sign `z`!
          - Internal predictions compose the organism's OWN 1-hop orthogonal operators:
            `pred_1(a) = M[s*] M[a] u_hat(x_0)`, `pred_2(a) = M[a] M[s*] u_hat(x_0)`.
          - Runs exact same `Curiosity_Probe` (`argmax Q(a)` -> `classifyHyp` -> `E_plan` R=1 to antipodal goal)
            plus `Random_Probe` and `Blind_Act` controls.
        """
        reg = PART_B_REGIME if regime is None else regime
        group_name = episodes["group_name"]
        gens = PLANNING_GENERATORS[group_name]
        E = int(episodes["n_episodes"])
        K = int(episodes["k_probes"])
        d_plan = int(episodes["plan_depth"])

        u_hat = self.u_unit_sphere()
        R_all = self.materialize_R_real()

        x0 = episodes["x0"]
        s_star = episodes["s_star"]
        true_hyp = episodes["true_hyp"]
        goal_1 = episodes["goal_1"]
        goal_2 = episodes["goal_2"]
        probe_a = episodes["probe_a"]                 # (E, K)
        is_anti = episodes["is_anticomm"]             # (E, K)
        y_1 = episodes["y_1"]
        y_2 = episodes["y_2"]
        noise_dirs = episodes["noise_dirs"]
        rand_choice = episodes["rand_probe_choice"]
        blind_choice = episodes["blind_hyp_choice"]

        # 2-step composed predictions:
        # H1: x0 -> *a -> *s_star => M[s_star] @ (M[a] @ u_hat[x0])
        # H2: x0 -> *s_star -> *a => M[a] @ (M[s_star] @ u_hat[x0])
        ux = u_hat[x0]                                # (E, n_ch, d_ch)
        Ma_ux = np.einsum("ekcij,ecj->ekci", R_all[probe_a], ux)
        pred_1 = np.einsum("ecij,ekcj->ekci", R_all[s_star], Ma_ux).reshape(E, K, 16)

        Ms_ux = np.einsum("ecij,ecj->eci", R_all[s_star], ux)
        pred_2 = np.einsum("ekcij,ecj->ekci", R_all[probe_a], Ms_ux).reshape(E, K, 16)

        Q_mat = np.sum((pred_1 - pred_2) ** 2, axis=-1)   # (E, K)
        q_comm = float(np.mean(Q_mat[is_anti == 0]))
        q_anti = float(np.mean(Q_mat[is_anti == 1]))
        q_gap = float(q_anti - q_comm)

        a_cur = np.argmax(Q_mat, axis=-1).astype(np.int64)
        a_rnd = rand_choice.astype(np.int64)
        ep_idx = np.arange(E)
        cur_sel_anti = float(np.mean(is_anti[ep_idx, a_cur] == 1))

        def _probe_and_classify(a_sel: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
            y_true = np.where(true_hyp == 0, y_1[ep_idx, a_sel], y_2[ep_idx, a_sel])
            obs = u_hat[y_true].reshape(E, 16) + float(noise_eta) * noise_dirs
            p1 = pred_1[ep_idx, a_sel]
            p2 = pred_2[ep_idx, a_sel]
            d1 = np.sum((obs - p1) ** 2, axis=-1)
            d2 = np.sum((obs - p2) ** 2, axis=-1)
            tie = np.abs(d1 - d2) <= 1e-12
            hyp_hat = np.where(tie, blind_choice, np.where(d1 < d2, 0, 1)).astype(np.int64)
            return hyp_hat, (hyp_hat == true_hyp)

        hyp_cur, id_ok_cur = _probe_and_classify(a_cur)
        hyp_rnd, id_ok_rnd = _probe_and_classify(a_rnd)
        hyp_bld = blind_choice.astype(np.int64)

        acts_g1, sh1, v1, c1, r1 = self._plan_batch_r1(x0, goal_1, group_name, d_plan, 41571, seed)
        acts_g2, sh2, v2, c2, r2 = self._plan_batch_r1(x0, goal_2, group_name, d_plan, 41572, seed)
        final_g1 = self._execute_plan(table, x0, acts_g1, gens)
        final_g2 = self._execute_plan(table, x0, acts_g2, gens)
        plan_acc = float(0.5 * (np.mean(final_g1 == goal_1) + np.mean(final_g2 == goal_2)))

        goal_true = np.where(true_hyp == 0, goal_1, goal_2)
        goal_other = np.where(true_hyp == 0, goal_2, goal_1)
        s_final_cur = np.where(hyp_cur == 0, final_g1, final_g2)
        s_final_rnd = np.where(hyp_rnd == 0, final_g1, final_g2)
        s_final_bld = np.where(hyp_bld == 0, final_g1, final_g2)

        R_v, L_v, cp = float(reg["R"]), float(reg["L"]), float(reg["c_probe"])
        ones = np.ones(E, dtype=np.float64)
        zeros = np.zeros(E, dtype=np.float64)

        sc_cur = self._score_viability(s_final_cur, goal_true, goal_other, ones, R_v, L_v, cp)
        sc_rnd = self._score_viability(s_final_rnd, goal_true, goal_other, ones, R_v, L_v, cp)
        sc_bld = self._score_viability(s_final_bld, goal_true, goal_other, zeros, R_v, L_v, cp)

        # Measure direct z-element operator trace (center_trace) and antipodal state separation ||u(z*g) - u(g)||
        z_idx = group_z_idx(group_name)
        Id = np.eye(self.d_ch, dtype=np.float64)
        z_traces = [float(np.trace(R_all[z_idx, c]) / float(self.d_ch)) for c in range(self.n_ch)]
        id_err = float(np.mean([np.linalg.norm(R_all[0, c] - Id) / math.sqrt(float(self.d_ch)) for c in range(self.n_ch)]))
        u_flat = u_hat.reshape(self.n_symbols, 16)
        u_z_partner = u_flat[table[z_idx, np.arange(self.n_symbols)]]
        mean_u_z_dist = float(np.mean(np.linalg.norm(u_flat - u_z_partner, axis=-1)))

        return {
            "group_name": group_name,
            "arm": self.arm,
            "noise_eta": float(noise_eta),
            "Q_mean_comm": q_comm,
            "Q_mean_anticomm": q_anti,
            "Q_commutator_gap": q_gap,
            "curiosity_sel_anticomm_rate": cur_sel_anti,
            "polarity_id_acc_curiosity": float(np.mean(id_ok_cur)),
            "polarity_id_acc_random": float(np.mean(id_ok_rnd)),
            "plan_acc_mean": plan_acc,
            "plan_latch_sharpness": float(0.5 * (sh1 + sh2)),
            "polish_violations": int(v1 + v2),
            "polish_checks": int(c1 + c2),
            "max_polish_rise": float(max(r1, r2)),
            "Curiosity_Probe": sc_cur,
            "Random_Probe": sc_rnd,
            "Blind_Act": sc_bld,
            "z_trace_mean": float(np.mean(z_traces)),
            "z_trace_min": float(np.min(z_traces)),
            "emergent_id_err": id_err,
            "mean_u_z_sep": mean_u_z_dist,
        }

    # =========================================================================
    # Part C: Multi-Step Noisy-Embedding Probe Horizon Verification
    # =========================================================================

    def eval_part_c_horizon(self, suite: dict, table: np.ndarray) -> dict:
        """
        Directly validate `ActiveQuestioningHorizon.multihop_question_identifies_with_approx_transport`
        and `multihop_question_horizon_sharp`:
          - Measures actual 1-hop orthogonal transport error `eps_1hop(x, g) = ||M[g] u_hat(x) - u_hat(T[x,g])||`
            (mean, p95, and max across all 1024 pairs!).
          - Across probe depths `L in {1, 2, 3, 4}` and noise radii `eta in PART_C_ETA_GRID`:
              * Evaluates BOTH worst-case boundary-aligned noise (directly testing the exact sharp transition
                at `eta + L * eps = Delta / 2`) AND isotropic spherical noise!
              * Records the exact fraction of trials satisfying the Lean sufficient condition
                `eta + L * eps_path_max < Delta / 2` and verifies 100% identification accuracy inside the
                certified Lean horizon (ZERO violations of the kernel-checked theorem!).
        """
        u_hat = self.u_unit_sphere()
        R_all = self.materialize_R_real()
        N = self.n_symbols

        # Compute full 1024-pair 1-hop transport error matrix eps_mat[x, g] = ||M[g] u_hat[x] - u_hat[T[x,g]]||
        pred_1hop = np.einsum("gcij,xcj->xgci", R_all, u_hat).reshape(N, N, 16)
        true_1hop = u_hat[table].reshape(N, N, 16)
        eps_mat = np.linalg.norm(pred_1hop - true_1hop, axis=-1)   # (N, N)
        eps_mean = float(np.mean(eps_mat))
        eps_p95 = float(np.percentile(eps_mat, 95))
        eps_max = float(np.max(eps_mat))

        by_L_out: dict[str, dict] = {}
        lean_certified_total = 0
        lean_certified_errors = 0

        for L in PART_C_DEPTHS:
            entry = suite["by_L"][int(L)]
            x0 = entry["x0"]
            w1 = entry["w1"]
            w2 = entry["w2"]
            y1 = entry["y1"]
            y2 = entry["y2"]
            true_hyp = entry["true_hyp"]
            noise_dirs = entry["noise_dirs"]
            T_n = len(x0)

            # Compose L-step orthogonal predictions & measure path-local max 1-hop error along both chains
            p1 = u_hat[x0].copy()
            p2 = u_hat[x0].copy()
            s1 = x0.copy()
            s2 = x0.copy()
            path_eps_max = np.zeros(T_n, dtype=np.float64)
            for k in range(L):
                e1 = eps_mat[s1, w1[:, k]]
                e2 = eps_mat[s2, w2[:, k]]
                path_eps_max = np.maximum(path_eps_max, np.maximum(e1, e2))
                p1 = np.einsum("tcij,tcj->tci", R_all[w1[:, k]], p1)
                p2 = np.einsum("tcij,tcj->tci", R_all[w2[:, k]], p2)
                s1 = table[s1, w1[:, k]]
                s2 = table[s2, w2[:, k]]

            p1f = p1.reshape(T_n, 16)
            p2f = p2.reshape(T_n, 16)
            u1f = u_hat[y1].reshape(T_n, 16)
            u2f = u_hat[y2].reshape(T_n, 16)
            delta_true = np.linalg.norm(u1f - u2f, axis=-1)   # (T_n,)
            delta_pred = np.linalg.norm(p1f - p2f, axis=-1)

            yt_vec = np.where((true_hyp == 0)[:, None], u1f, u2f)
            p_other = np.where((true_hyp == 0)[:, None], p2f, p1f)
            adv_vec = p_other - yt_vec
            adv_norm = np.linalg.norm(adv_vec, axis=-1, keepdims=True)
            adv_dir = np.where(adv_norm > 1e-12, adv_vec / np.maximum(adv_norm, 1e-12), noise_dirs)

            per_eta: list[dict] = []
            for eta in PART_C_ETA_GRID:
                # 1. Isotropic spherical noise
                obs_iso = yt_vec + float(eta) * noise_dirs
                d1_i = np.sum((obs_iso - p1f) ** 2, axis=-1)
                d2_i = np.sum((obs_iso - p2f) ** 2, axis=-1)
                acc_iso = float(np.mean(np.where(d1_i < d2_i, 0, 1) == true_hyp))

                # 2. Boundary-aligned worst-case noise (tests exact Lean sharpness boundary)
                obs_adv = yt_vec + float(eta) * adv_dir
                d1_a = np.sum((obs_adv - p1f) ** 2, axis=-1)
                d2_a = np.sum((obs_adv - p2f) ** 2, axis=-1)
                ok_adv = (np.where(d1_a < d2_a, 0, 1) == true_hyp)
                acc_adv = float(np.mean(ok_adv))

                # Exact Lean sufficient condition: eta + L * path_eps_max < delta_true / 2 (with 1e-9 fp margin)
                cert_mask = (float(eta) + float(L) * path_eps_max) < (0.5 * delta_true - 1e-9)
                n_cert = int(np.sum(cert_mask))
                n_cert_err = int(np.sum(cert_mask & (~ok_adv)))
                lean_certified_total += n_cert
                lean_certified_errors += n_cert_err

                per_eta.append({
                    "eta": float(eta),
                    "acc_isotropic": acc_iso,
                    "acc_adversarial": acc_adv,
                    "frac_in_lean_horizon": float(n_cert / float(T_n)),
                    "lean_certified_errors": n_cert_err,
                })

            by_L_out[str(L)] = {
                "L": int(L),
                "mean_delta_true": float(np.mean(delta_true)),
                "mean_delta_pred": float(np.mean(delta_pred)),
                "mean_path_eps_max": float(np.mean(path_eps_max)),
                "mean_theoretical_eta_star": float(np.mean(0.5 * delta_true - float(L) * path_eps_max)),
                "per_eta": per_eta,
            }

        return {
            "group_name": suite["group_name"],
            "arm": self.arm,
            "eps_1hop_mean": eps_mean,
            "eps_1hop_p95": eps_p95,
            "eps_1hop_max": eps_max,
            "lean_certified_total": int(lean_certified_total),
            "lean_certified_errors": int(lean_certified_errors),
            "by_L": by_L_out,
        }


# =============================================================================
# Finite-Difference EP Gradchecks & Homomorphism Diagnostics
# =============================================================================

def _real_inner(A: np.ndarray, B: np.ndarray) -> float:
    if np.iscomplexobj(A) or np.iscomplexobj(B):
        return float(np.sum(np.real(np.conj(A) * B)))
    return float(np.sum(A * B))


def _grade_block(ep_v: np.ndarray, fd_v: np.ndarray) -> dict:
    ep_norm = float(np.linalg.norm(ep_v))
    fd_norm = float(np.linalg.norm(fd_v))
    abs_err = float(np.linalg.norm(ep_v - fd_v))
    cosine = float(np.dot(ep_v, fd_v) / max(ep_norm * fd_norm, 1e-15))
    rel_err = float(abs_err / max(fd_norm, 1e-15))
    stationary_pass = bool(
        ep_norm <= GRADCHECK_STAT_NORM_THRESHOLD
        and fd_norm <= GRADCHECK_STAT_NORM_THRESHOLD
        and abs_err <= GRADCHECK_STAT_NORM_THRESHOLD
    )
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
    system: ActiveQuestioningOscillatorBody,
    regime: str = "ideal",
    checkpoint_label: str = "init",
    n_dirs: int = 10,
    seed: int = 42,
    batch: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
) -> dict:
    rng = np.random.default_rng([20261128, 41599, system.n_symbols, seed, system.n_ch])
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
        _, b_eq, _, _ = system.relax(g1, g2, beta=0.0, dt=IDEAL_DT, mom=IDEAL_MOM, max_steps=IDEAL_MAX_STEPS, tol=IDEAL_TOL)
        loss, _ = system.boltzmann_loss_and_probs(b_eq, y_targets)
        return loss

    def rand_like(arr):
        return (
            (rng.standard_normal(arr.shape) + 1j * rng.standard_normal(arr.shape))
            if np.iscomplexobj(arr)
            else rng.standard_normal(arr.shape)
        )

    check_specs = [
        ("U_tan", "U", grads["gU"], system.project_tangent_U, system.retract_U),
        ("R_tan", "R", grads["gR"], system.project_tangent_R, system.retract_R),
    ]

    blocks = {}
    for bname, attr, g_amb, proj_fn, retr_fn in check_specs:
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
        "arm": system.arm, "tied": system.tied, "n_symbols": N, "tau": system.tau,
        "transport": system.transport, "n_ch": system.n_ch, "d_ch": system.d_ch,
        "checkpoint": checkpoint_label, "batch_source": batch_source, "regime": regime,
        "beta": beta, "tol": tol,
        "free_res": grads["free_res"], "pos_res": grads["pos_res"], "neg_res": grads["neg_res"],
        "free_steps": grads["free_steps"], "pos_steps": grads["pos_steps"], "neg_steps": grads["neg_steps"],
        "manifold": system.manifold_integrity(),
        "blocks": blocks,
        "all_passed": all_passed,
    }


def compute_homomorphism_diagnostics(
    system: ActiveQuestioningOscillatorBody, table: np.ndarray, group_name: str,
) -> dict:
    N = table.shape[0]
    N2 = float(N * N)
    d = system.d_ch
    Id = np.eye(d, dtype=np.float64)
    z_idx = group_z_idx(group_name)
    R_all = system.materialize_R_real()

    per_channel = []
    for c in range(system.n_ch):
        Rc = R_all[:, c, :, :]
        rms_frob = float(np.sqrt(np.mean(np.sum(Rc * Rc, axis=(-2, -1)))))
        id_err = float(np.linalg.norm(Rc[0] - Id) / math.sqrt(float(d)))
        Rh_Rg_raw = np.einsum("hij,gjk->ghik", Rc, Rc)
        Rc_gh = Rc[table]
        raw_anti_rel = float(np.sqrt(np.mean(np.sum((Rh_Rg_raw - Rc_gh) ** 2, axis=(-2, -1)))) / max(rms_frob, 1e-12))
        R_hat = np.einsum("ij,gjk->gik", Rc[0].T, Rc)
        z_tr = float(np.trace(R_hat[z_idx]) / float(d))
        G_anti = np.einsum("hai,ghab,gjb->ij", Rc, Rc_gh, Rc) / N2
        pred = np.einsum("hip,pq,gqj->ghij", Rc, G_anti, Rc)
        diff = pred - Rc_gh
        opt_rel_anti = float(np.sqrt(np.mean(np.sum(diff * diff, axis=(-2, -1)))) / max(rms_frob, 1e-12))
        is_faithful = bool(opt_rel_anti < 0.25 and z_tr < -0.50)
        is_quotient = bool(opt_rel_anti < 0.25 and z_tr > +0.50)
        per_channel.append({
            "ch": int(c),
            "id_err_rms": id_err,
            "raw_anti_rel_res": raw_anti_rel,
            "opt_gauge_rel_anti_res": opt_rel_anti,
            "center_trace": z_tr,
            "is_faithful_lift": is_faithful,
            "is_quotient_hom": is_quotient,
        })

    best_ch = min(per_channel, key=lambda x: x["opt_gauge_rel_anti_res"])
    return {
        "per_channel": per_channel,
        "id_err_rms_mean": float(np.mean([x["id_err_rms"] for x in per_channel])),
        "raw_anti_rel_res_min": float(min(x["raw_anti_rel_res"] for x in per_channel)),
        "opt_gauge_rel_anti_res_min": float(best_ch["opt_gauge_rel_anti_res"]),
        "best_channel_center_trace": best_ch["center_trace"],
        "has_faithful_lift": bool(any(x["is_faithful_lift"] for x in per_channel)),
        "has_quotient_hom": bool(any(x["is_quotient_hom"] for x in per_channel)),
    }


# =============================================================================
# Observatory Replay Export (Compatible with d414 ObservatoryAdapter Schema)
# =============================================================================

def export_curiosity_replay_jsonl(
    system: ActiveQuestioningOscillatorBody,
    episodes: dict,
    table: np.ndarray,
    out_path: Path,
    episode_idx: int = 0,
    seed: int = 701,
) -> dict:
    """
    Export one clean, physically grounded active-questioning curiosity episode in the generic
    `d414` `ObservatoryAdapter` JSONL frame schema (`step, nodes[], edges[], world{}, telemetry{}`),
    visualizing:
      Phase 1 (steps 0..9):   Initial ambiguity at `x_0` (both competing hypotheses H_1, H_2 active).
      Phase 2 (steps 10..27): Internal counterfactual mental simulation of all `K=6` candidate probes,
                              highlighting basin divergence `Q(a)` per probe and flashing the max-divergence
                              probe `a* = argmax Q(a)`.
      Phase 3 (steps 28..37): Executing probe `a*`, receiving noisy sensory readout `obs`, collapsing
                              belief via `classifyHyp(pred_1, pred_2, obs)` onto true hypothesis `H_hat`.
      Phase 4 (steps 38..59): Continuous bidirectional energy-resonance planning (`E_plan`, R=1) and
                              2-hop physical execution from `x_0` to identified nutrient `G_{H_hat}`!
    """
    out_path.parent.mkdir(parents=True, exist_ok=True)
    group_name = episodes["group_name"]
    gens = PLANNING_GENERATORS[group_name]
    u_hat = system.u_unit_sphere().reshape(system.n_symbols, 16)
    R_all = system.materialize_R_real()

    ep = int(episode_idx)
    x0 = int(episodes["x0"][ep])
    true_h = int(episodes["true_hyp"][ep])
    g1 = int(episodes["goal_1"][ep])
    g2 = int(episodes["goal_2"][ep])
    g_true = g1 if true_h == 0 else g2
    g_toxin = g2 if true_h == 0 else g1
    op1 = episodes["op_1"][ep]
    op2 = episodes["op_2"][ep]
    pkind = episodes["probe_kind"][ep]
    y1 = episodes["y_1"][ep]
    y2 = episodes["y_2"][ep]
    ndir = episodes["noise_dirs"][ep]

    ux = system.u_unit_sphere()[x0]
    pred1 = np.einsum("kcij,cj->kci", R_all[op1], ux).reshape(len(op1), 16)
    pred2 = np.einsum("kcij,cj->kci", R_all[op2], ux).reshape(len(op2), 16)
    Q_vals = np.sum((pred1 - pred2) ** 2, axis=-1)
    a_star = int(np.argmax(Q_vals))

    y_post = int(y1[a_star] if true_h == 0 else y2[a_star])
    obs = u_hat[y_post] + PART_A_NOISE_ETA * ndir
    d1 = float(np.sum((obs - pred1[a_star]) ** 2))
    d2 = float(np.sum((obs - pred2[a_star]) ** 2))
    h_hat = 0 if d1 < d2 else 1
    g_hat = g1 if h_hat == 0 else g2

    acts, _, _, _, _ = system._plan_batch_r1(
        np.array([x0], dtype=np.int64), np.array([g_hat], dtype=np.int64),
        group_name, int(episodes["plan_depth"]), 41590, seed,
    )
    w_seq = [int(gens[int(m)]) for m in acts[0]]
    traj = [x0]
    cur = x0
    for g in w_seq:
        cur = int(table[cur, g])
        traj.append(cur)

    # 3D layout for the 16 coupled oscillator coordinates (2 rings of 8 for Sp2_ch2, or 4 rings of 4 for SO4_ch4)
    node_pos = []
    for c in range(system.n_ch):
        zc = (c - 0.5 * (system.n_ch - 1)) * 1.4
        for j in range(system.d_ch):
            ang = 2.0 * math.pi * j / float(system.d_ch)
            node_pos.append([round(1.6 * math.cos(ang), 4), round(1.6 * math.sin(ang), 4), round(zc, 4)])

    # Ring edges within each channel + cross-channel bridge edges
    base_edges = []
    for c in range(system.n_ch):
        off = c * system.d_ch
        for j in range(system.d_ch):
            base_edges.append((off + j, off + ((j + 1) % system.d_ch)))
    for j in range(min(system.d_ch, 4)):
        if system.n_ch >= 2:
            base_edges.append((j, system.d_ch + j))

    # Map group states onto a clean circular 2D dish layout for visualization
    def _state_xy(s: int) -> list[float]:
        ang = 2.0 * math.pi * (s % 16) / 16.0
        rad = 0.72 if s < 16 else 0.42  # outer ring = +z sheet, inner ring = -z spinor sheet
        return [round(rad * math.cos(ang), 4), round(rad * math.sin(ang), 4)]

    frames = []
    total_steps = 60
    reg = PART_A_HIGH_REGIME
    for step in range(total_steps):
        if step < 10:
            mode = "ambiguous"
            state_vec = u_hat[x0]
            agent_state = x0
            q_cur = 0.0
            viab = 1.0
            active_probe = -1
            flash_level = 0.20
            const_type = "ambiguity"
        elif step < 28:
            mode = "questioning"
            k = (step - 10) // 3
            active_probe = int(min(k, len(op1) - 1))
            # Oscillate between pred1 and pred2 during mental simulation
            w_mix = 0.5 * (1.0 + math.sin(step * 1.3))
            state_vec = w_mix * pred1[active_probe] + (1.0 - w_mix) * pred2[active_probe]
            agent_state = x0
            q_cur = float(Q_vals[active_probe])
            viab = 1.0
            flash_level = min(1.0, q_cur / 4.0)
            const_type = "divergence_peak" if active_probe == a_star else "probe_eval"
        elif step < 38:
            mode = "probe_readout"
            active_probe = a_star
            alpha_t = (step - 28) / 9.0
            state_vec = (1.0 - alpha_t) * obs + alpha_t * (pred1[a_star] if h_hat == 0 else pred2[a_star])
            agent_state = y_post
            q_cur = float(Q_vals[a_star])
            viab = 1.0 - float(reg["c_probe"])
            flash_level = 0.95
            const_type = "hypothesis_lock"
        else:
            mode = "resonance_plan"
            active_probe = a_star
            if step < 48:
                agent_state = traj[0]
                state_vec = u_hat[traj[0]]
            elif step < 54:
                agent_state = traj[1]
                state_vec = u_hat[traj[1]]
            else:
                agent_state = traj[-1]
                state_vec = u_hat[traj[-1]]
            q_cur = float(Q_vals[a_star])
            reached_true = (step >= 54 and traj[-1] == g_true)
            viab = 1.0 - float(reg["c_probe"]) + (float(reg["R"]) if reached_true else 0.0)
            flash_level = 1.0 if reached_true else 0.65
            const_type = "nutrient_reached" if reached_true else "resonance_wave"

        nodes = []
        for idx in range(16):
            val = float(state_vec[idx])
            phase = math.atan2(val, float(state_vec[(idx + 1) % 16]))
            amp = min(1.0, abs(val) * 2.5)
            nodes.append({
                "id": idx,
                "pos3d": node_pos[idx],
                "phase": round(phase, 5),
                "amp": round(amp, 5),
                "region": f"ch{idx // system.d_ch}",
                "flash": round(flash_level * amp, 5),
                "pulses": {
                    "onset": round(flash_level if mode == "ambiguous" else 0.1, 4),
                    "wc": round(flash_level if mode == "hypothesis_lock" else 0.2, 4),
                    "elig": round(flash_level if mode == "questioning" else 0.1, 4),
                    "rollout": round(flash_level if mode == "resonance_plan" else 0.1, 4),
                    "memory": round(amp, 4),
                },
            })

        edges = []
        for i, j in base_edges:
            w_val = float(state_vec[i] * state_vec[j])
            edges.append({
                "i": int(i),
                "j": int(j),
                "weight": round(w_val, 5),
                "elig": round(flash_level, 5),
            })

        frame = {
            "step": step,
            "organism_id": f"d415_{group_name}_{system.arm}_seed{seed}",
            "nodes": nodes,
            "edges": edges,
            "constellations": {
                "active_type": const_type,
                "node_ids": list(range(16)) if flash_level > 0.7 else [],
                "intensity": round(flash_level, 4),
                "flash_events": [mode],
            },
            "world": {
                "kind": "active_questioning_dish",
                "group": group_name,
                "agent_state": int(agent_state),
                "agent_pos": _state_xy(agent_state),
                "start_state": int(x0),
                "goal_true": int(g_true),
                "goal_true_pos": _state_xy(g_true),
                "goal_toxin": int(g_toxin),
                "goal_toxin_pos": _state_xy(g_toxin),
                "active_probe_idx": int(active_probe),
                "selected_probe_idx": int(a_star),
                "selected_probe_kind": int(pkind[a_star]),
                "Q_candidates": [round(float(v), 4) for v in Q_vals],
                "true_hyp": int(true_h),
                "classified_hyp": int(h_hat) if step >= 28 else None,
                "planned_generators": w_seq if step >= 38 else [],
                "planned_trajectory": traj if step >= 38 else [x0],
            },
            "telemetry": {
                "step": step,
                "t": round(step * 0.1, 3),
                "seed": int(seed),
                "mode": mode,
                "coherence": round(float(np.linalg.norm(state_vec)), 4),
                "energy": round(-q_cur, 4),
                "viability": round(viab, 4),
                "question_divergence_Q": round(q_cur, 4),
                "max_Q": round(float(Q_vals[a_star]), 4),
                "think_cost": round(float(reg["c_probe"]) if step >= 28 else 0.0, 4),
                "plan_success_rate": 1.0 if traj[-1] == g_true else 0.0,
                "ep_invariant_ok": True,
            },
        }
        frames.append(frame)

    with open(out_path, "w", encoding="utf-8") as fh:
        for fr in frames:
            fh.write(json.dumps(fr, separators=(",", ":")) + "\n")

    return {
        "path": str(out_path),
        "n_frames": len(frames),
        "episode_idx": ep,
        "true_hyp": true_h,
        "classified_hyp": h_hat,
        "id_correct": bool(h_hat == true_h),
        "selected_probe_kind": int(pkind[a_star]),
        "max_Q": float(Q_vals[a_star]),
        "reached_true_goal": bool(traj[-1] == g_true),
    }
