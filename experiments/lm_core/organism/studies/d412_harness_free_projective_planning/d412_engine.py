"""
Stage 1A (`d412_harness_free_projective_planning`):
Harness-Free Shared-Frame Lie-Group Oscillator Transport (Mechanism 1) &
Continuous Bidirectional Energy-Resonance Projective Planner (Mechanism 2).

Eliminates BOTH outer harness crutches from `d409`:
  1. Crutch #1 Removed (Shared-Frame Gauge-Locked Transport, ZERO `M(e)^T`, ZERO `W`, ZERO `e`, ZERO `vec_normalize`):
     - Readout frame is physically self-tied to the input manifold states `V == U` via the Boltzmann
       free-energy contrast `C(b, U; y) = -tau <b, U(y)> + log sum_k exp(tau <b, U(k)>)`.
     - Exact two-phase symmetric Equilibrium Propagation (`F = E_int + beta * C`) adapts `(U, R)`
       strictly on 1-hop (`L = 2`) pairs and dynamically locks `M_c(e) = +I` without ever revealing
       which symbol is the identity `e`.
     - Raw multi-hop chaining feeds `b_eq` directly into the next hop's input `u_next` with ZERO `M(e)^T`
       and ZERO per-hop `vec_normalize` (the quartic well provides a globally attracting nonzero radial
       fixed point `r_inf > 0`).
     - Untied control (`tied=False`, independent unit-sphere readout frame `V != U`) isolates ONLY
       frame tying with identical Boltzmann energy, temperature `tau`, and EP physics.
  2. Crutch #2 Removed (Continuous Bidirectional Energy-Resonance Planner, ZERO `for`-loop / `argmin` over words):
     - Single coupled continuous-time physical energy functional `E_plan(x_{1..d}, alpha_{1..d}; x_0, U(y), lam_goal)`:
         * Forward wave `Mbar_t x_{t-1}` from start `x_0 = U(x)` meets backward wave `Mbar_{t+1}^T x_{t+1}`
           from weakly clamped goal `-lam_goal <x_d, U(y)>`.
         * Local bond resonance `h_{t,m} = <x_t, M(g_m) x_{t-1}>` pumps continuous action oscillators `alpha_t in Delta^{K-1}`
           under smooth temperature cooling `T: T_hi -> T_lo` and winner-take-all competition `V_wta(alpha_t)`,
           followed by a zero-temperature deterministic polish verifying exact physical energy monotonicity (`Delta E <= 0`).
     - Primary planner endpoint uses `R = 1` (single deterministic continuous ODE trajectory — ZERO replicas,
       ZERO `argmin` over candidate plans or replicas!).
     - Mechanistic causal ablations on identical initializations:
         * `R1_goalOFF` (`lam_goal = 0.0`): removes goal boundary coupling.
         * `R1_bwdOFF` (`bwd_on = False`, `lam_goal > 0` STILL ON at `x_d`): severs ONLY the backward wave
           `Mbar_{t+1}^T x_{t+1}` for `t < d`, testing bidirectional resonance causally.
     - Multi-replica physical annealing (`R = 4` replicas selected strictly by physical energy `E_plan`) is
       evaluated alongside a Matched-`R=4` Random-Plan Energy-Scoring control (`R4_rand_energy`) and `R4_goalOFF`.

Strict Engineering Hygiene:
  - Portable paths via `Path(__file__).resolve().parent`; isolated `.numba_cache`.
  - Strict 1-thread env vars (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`).
  - ZERO bare `assert` statements anywhere (uses `_require(...)`, active under `-O`).
  - All RNG streams use explicit `np.random.default_rng` (ZERO global RNG state inside Numba).
  - Full residual logging across ALL evaluation and diagnostic routines.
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

from d412_tasks import (  # noqa: E402
    MULTIHOP_LENGTHS,
    PLANNING_DEPTHS,
    SCRAMBLE_LENGTHS,
    _require,
    central_quotient_coset_id,
    classify_words_unseen_hops,
    group_z_idx,
    s4_v4_nonid_indices,
)

# Quartic-well transport constants (matching d409 physics)
TRANS_MU = -0.35
TRANS_G = -1.0
TRANS_K1 = 1.0
TRANS_K2 = 1.0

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
GRADCHECK_STAT_NORM_THRESHOLD = 1e-6

# Locked physical annealing parameters for Continuous Bidirectional Energy-Resonance Planner (Mechanism 2)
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
PLAN_MULTI_REP = 4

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

ES32_ARMS = ["Sp2_ch2", "SO4_ch4"]
OCT24_ARMS = ["SO4_ch4"]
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
# Fast Numba Kernels: (1) Shared-Frame Boltzmann EP Relaxation, (2) Resonance Planner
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
def _nb_resonance_plan_batch(
    U_start,    # (Q, n_ch, d_ch)
    U_goal,     # (Q, n_ch, d_ch)
    M_gens,     # (K, n_ch, d_ch, d_ch)
    x_init,     # (Q, n_rep, d, n_ch, d_ch)
    z_init,     # (Q, n_rep, d, K)
    d,
    lam_goal,
    bwd_on,
    n_steps,
    n_polish,
    T_hi,
    T_lo,
    gamma_max,
    kappa_well,
    dt_x,
    dt_z,
):
    """
    Continuous Bidirectional Energy-Resonance Planner (ZERO word enumeration, ZERO external `argmin` over plans).
    Minimizes the single coupled physical energy functional:
      E_plan(x_{1..d}, alpha_{1..d}) =
          -sum_{t=1..d} <x_t, (sum_m alpha_{t,m} M(g_m)) x_{t-1}>
          -lam_goal * <x_d, U_goal>
          +sum_{t=1..d} sum_c (kappa_well/4) * (||x_{t,c}||^2 - 1)^2
          +sum_{t=1..d} [ T * sum_m alpha_{t,m} log(alpha_{t,m}) - (gamma/2) * sum_m alpha_{t,m}^2 ]
    with x_0 = U_start clamped.
    During the final `n_polish` zero-noise fixed-(T_lo, gamma_max) steps, evaluates exact `E_plan` at every step
    and counts any monotonicity violation `E_cur > E_prev + 1e-9`.
    When `n_rep == 1`, there is ZERO replica selection at all; when `n_rep > 1`, selects the lowest-energy replica
    strictly by the physical energy `E_plan`.
    """
    Q = U_start.shape[0]
    n_ch = U_start.shape[1]
    d_ch = U_start.shape[2]
    K = M_gens.shape[0]
    n_rep = x_init.shape[1]

    best_actions = np.zeros((Q, d), dtype=np.int64)
    best_sharp = np.zeros(Q, dtype=np.float64)
    best_energy = np.full(Q, 1e30, dtype=np.float64)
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
        for r in range(n_rep):
            for c in range(n_ch):
                for i in range(d_ch):
                    x[0, c, i] = U_start[q, c, i]
            for t in range(1, d + 1):
                for c in range(n_ch):
                    for i in range(d_ch):
                        x[t, c, i] = x_init[q, r, t - 1, c, i]
            for t in range(d):
                for m in range(K):
                    z[t, m] = z_init[q, r, t, m]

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
                                if bwd_on:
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

            if prev_E < best_energy[q]:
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
# Unified Shared-Frame vs. Untied Lie-Group EP Transport System
# =============================================================================

class SharedFrameLieTransportSystem:
    """
    Quartic-well Lie-group transport system on matched state width `D_T2 = 16` (`Sp2_ch2` or `SO4_ch4`),
    adapted strictly on 1-hop (`L = 2`) pairs via two-phase symmetric Boltzmann-contrast EP.
      - `tied = True`  (Shared-Frame): readout frame `V == U` (ZERO extra readout params; locks `M(e) = I`!).
      - `tied = False` (Untied control): independent unit-sphere readout frame `V != U` (`P != Q`).
    """

    def __init__(
        self,
        arm: str,
        n_symbols: int,
        seed: int,
        tied: bool = True,
        tau: float = 2.5,
        beta: float = PROD_BETA,
        K1: float = TRANS_K1,
        K2: float = TRANS_K2,
    ):
        _require(arm in ARM_SPECS, f"Unknown arm: {arm}")
        spec = ARM_SPECS[arm]
        self.arm = arm
        self.tied = bool(tied)
        self.transport = str(spec["transport"])
        self.n_ch = int(spec["n_ch"])
        tmeta = TRANSPORT_META[self.transport]
        self.d_ch = int(tmeta["d_ch"])
        self.rank_per_ch = int(tmeta["rank_per_ch"])
        self.lie_dim_per_ch = int(tmeta["lie_dim_per_ch"])
        self.gram_R = float(tmeta["gram_R"])
        self.D_t2 = self.n_ch * self.d_ch
        _require(self.D_t2 == 16, f"All d412 arms have matched D_T2=16, got {self.D_t2}")
        self.n_symbols = int(n_symbols)
        self.tau = float(tau)
        self.beta = float(beta)
        self.K1 = float(K1)
        self.K2 = float(K2)

        tag = sum((i + 1) * ord(c) for i, c in enumerate(arm))
        self.rng = np.random.default_rng([20261127, 41201, int(n_symbols), int(seed), tag, 1 if self.tied else 0])

        self.free_res_log: list[float] = []
        self.nudge_res_log: list[float] = []
        self.free_steps_log: list[int] = []
        self.nudge_steps_log: list[int] = []
        self.eval_res_log: list[float] = []
        self.eval_steps_log: list[int] = []
        self.free_cap_hits: int = 0
        self.nudge_cap_hits: int = 0

        self.U = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))
        if self.tied:
            self.V = None
        else:
            self.V = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))

        if self.transport == "SO4":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 4)
        elif self.transport == "Sp2":
            self.R = random_haar_sp2(self.rng, (n_symbols, self.n_ch))
        else:
            raise ValueError(self.transport)

    def V_frame(self) -> np.ndarray:
        return self.U if self.tied else self.V

    def param_counts(self) -> dict:
        r_lie_dim_per_sym = self.n_ch * self.lie_dim_per_ch
        u_dof_per_sym = self.n_ch * (self.d_ch - 1)
        v_dof_per_sym = 0 if self.tied else u_dof_per_sym
        op_dof_total = self.n_symbols * (u_dof_per_sym + r_lie_dim_per_sym)
        v_dof_total = self.n_symbols * v_dof_per_sym
        return {
            "arm": self.arm, "tied": self.tied, "n_symbols": self.n_symbols,
            "transport": self.transport, "n_ch": self.n_ch, "d_ch": self.d_ch,
            "commutant": TRANSPORT_META[self.transport]["commutant"],
            "t2_real_dim": self.D_t2, "u_dof_per_sym": u_dof_per_sym,
            "r_lie_dim_per_sym": r_lie_dim_per_sym, "v_dof_per_sym": v_dof_per_sym,
            "op_dof_total": op_dof_total, "v_dof_total": v_dof_total,
            "total_params": op_dof_total + v_dof_total, "gram_R": self.gram_R,
        }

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

    def relax_from_state(
        self, ub_flat: np.ndarray, Mb: np.ndarray, y_idx=None, beta: float = 0.0, x_init=None,
        dt: float = PROD_DT, mom: float = PROD_MOM, max_steps: int = PROD_FREE_STEPS, tol: float = PROD_TOL,
    ):
        B = ub_flat.shape[0]
        has_nudge = bool(beta != 0.0 and y_idx is not None)
        Vf = np.ascontiguousarray(self.V_frame().reshape(self.n_symbols, self.D_t2), dtype=np.float64)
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
        Vf = self.V_frame().reshape(self.n_symbols, self.D_t2)
        sc = self.tau * (b_flat @ Vf.T)
        sc_m = sc - np.max(sc, axis=-1, keepdims=True)
        ex = np.exp(sc_m)
        probs = ex / np.sum(ex, axis=-1, keepdims=True)
        loss = float(-np.mean(np.log(np.maximum(probs[np.arange(len(y_idx)), y_idx], 1e-300))))
        return loss, probs

    def readout_predict(self, b_flat: np.ndarray) -> np.ndarray:
        Vf = self.V_frame().reshape(self.n_symbols, self.D_t2)
        return np.argmax(b_flat @ Vf.T, axis=-1).astype(np.int64)

    def predict(self, g1_idx, g2_idx, tol: float = EVAL_TOL, max_steps: int = EVAL_MAX_STEPS, log_eval: bool = True) -> np.ndarray:
        _, b_eq, res, steps = self.relax(g1_idx, g2_idx, beta=0.0, max_steps=max_steps, tol=tol)
        if log_eval:
            self.eval_res_log.append(float(res))
            self.eval_steps_log.append(int(steps))
        return self.readout_predict(b_eq)

    # --- Two-Phase Symmetric EP Gradients & Riemannian Retractions ---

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
            "gU": (gU_in + gV) if self.tied else gU_in,
            "gV": None if self.tied else gV,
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
        preds = self.readout_predict(b0)
        acc = float(np.mean(preds == yt))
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
        if not self.tied:
            gV_tan = self.project_tangent_U(self.V, grads["gV"])
            self.V = self.retract_U(self.V, float(lr_u) * gV_tan)
        self.R = self.retract_R(self.R, float(lr_r) * gR_tan)
        return acc

    def manifold_integrity(self) -> dict:
        u_err = float(np.max(np.abs(np.linalg.norm(self.U, axis=-1) - 1.0)))
        v_err = 0.0 if self.tied else float(np.max(np.abs(np.linalg.norm(self.V, axis=-1) - 1.0)))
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
            "max_v_norm_err": v_err,
            "max_orth_err": orth_err,
            "max_det_err": det_err,
            "min_det_real": float(np.min(dets)),
            "max_sp2_symp_err": sp2_symp_err,
        }

    # =========================================================================
    # Mechanism 1: Harness-Free Raw Multi-Hop Chaining (ZERO M(e)^T, ZERO norm)
    # =========================================================================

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
        heldout_mask: np.ndarray,
        id_sym_diag: int = 0,
        tol: float = EVAL_TOL,
        max_steps: int = EVAL_MAX_STEPS,
    ) -> dict:
        """
        Evaluate harness-free raw continuous multi-hop chaining across `L in {3, 4, 6, 8}`:
          - Primary (`raw_unnorm`): u^{(0)} = U(g_1), u^{(k)} = b^*(u^{(k-1)}, M(g_{k+1})) directly,
            ZERO M(e)^T, ZERO symbolic identity e, ZERO per-hop normalization!
          - Unseen-hop stratification of `raw_unnorm` (`all_hops_heldin` vs `has_unseen_hop`).
          - Causal mid-chain controls on `L in {4, 6, 8}`: `mid_scramble` (derangement at floor(L/2)) & `mid_zero`.
          - Diagnostics (ALL residuals tracked!):
              * `raw_norm`: same raw chaining with per-channel sphere normalization (verifies radial fixed-point invariance).
              * `gauge_returned_diag`: inserts M(e)^T (verifies untied models learned the representation and failed ONLY via P != Q!).
        """
        R_all = self.materialize_R_real()
        M_id_T = np.ascontiguousarray(np.swapaxes(R_all[int(id_sym_diag)], -2, -1), dtype=np.float64)
        Id = np.eye(self.d_ch, dtype=np.float64)
        id_frob_per_ch = np.linalg.norm(R_all[int(id_sym_diag)] - Id, axis=(-2, -1)) / np.sqrt(float(self.d_ch))

        per_L: dict[str, dict] = {}
        max_res_all = 0.0
        max_steps_all = 0

        def _track(r: float, st: int) -> None:
            nonlocal max_res_all, max_steps_all
            if r > max_res_all:
                max_res_all = float(r)
            if st > max_steps_all:
                max_steps_all = int(st)

        for L in MULTIHOP_LENGTHS:
            entry = word_suite[int(L)]
            words = entry["words"]
            targets = entry["targets"]
            prefixes = entry["prefixes"]
            perm = entry["scramble_perm"]
            B = len(words)
            mid_hop = L // 2

            # 1. Primary: RAW UNNORMALIZED GAUGE-FREE chaining (ZERO M(e)^T, ZERO vec_normalize, ZERO e!)
            u_cur = np.ascontiguousarray(self.U[words[:, 0]].reshape(B, self.D_t2), dtype=np.float64)
            u_mid_saved = None
            u_prefix_saved = None
            for k in range(1, L):
                _, b_eq, r_k, s_k = self.relax_from_state(u_cur, R_all[words[:, k]], beta=0.0, max_steps=max_steps, tol=tol)
                _track(r_k, s_k)
                u_cur = b_eq
                if L in SCRAMBLE_LENGTHS and k == mid_hop - 1:
                    u_mid_saved = u_cur.copy()
                if k == L - 2:
                    u_prefix_saved = u_cur.copy()

            preds_raw = self.readout_predict(u_cur)
            rec_raw = self._score_predictions(preds_raw, targets, table, group_name)
            final_norm_mean = float(np.mean(np.linalg.norm(u_cur.reshape(B, self.n_ch, self.d_ch), axis=-1)))

            # Prefix state drift (unit-normalized direction vs U(prefix))
            u_pref_dir = vec_normalize(u_prefix_saved.reshape(B, self.n_ch, self.d_ch))
            u_target_prefix = self.U[prefixes]
            drift_best_ch = float(np.min(np.mean(np.linalg.norm(u_pref_dir - u_target_prefix, axis=-1), axis=0)))
            drift_mean_ch = float(np.mean(np.linalg.norm(u_pref_dir - u_target_prefix, axis=-1)))

            # Stratify `raw_unnorm` by held-in vs unseen constituent hops
            has_unseen = classify_words_unseen_hops(table, words, heldout_mask)
            n_unseen = int(np.sum(has_unseen))
            n_all_in = int(B - n_unseen)
            acc_unseen = float(np.mean(preds_raw[has_unseen] == targets[has_unseen])) if n_unseen > 0 else None
            acc_all_in = float(np.mean(preds_raw[~has_unseen] == targets[~has_unseen])) if n_all_in > 0 else None

            # 2. Causal mid-chain controls on L in {4, 6, 8}
            rec_scr = None
            rec_zero = None
            if L in SCRAMBLE_LENGTHS:
                _require(u_mid_saved is not None, f"Missing saved mid state for L={L}")
                u_scr = u_mid_saved[perm].copy()
                u_z = np.zeros_like(u_mid_saved)
                for k in range(mid_hop, L):
                    _, u_scr, r_s, s_s = self.relax_from_state(u_scr, R_all[words[:, k]], beta=0.0, max_steps=max_steps, tol=tol)
                    _track(r_s, s_s)
                    _, u_z, r_z, s_z = self.relax_from_state(u_z, R_all[words[:, k]], beta=0.0, max_steps=max_steps, tol=tol)
                    _track(r_z, s_z)
                rec_scr = self._score_predictions(self.readout_predict(u_scr), targets, table, group_name)
                rec_zero = self._score_predictions(self.readout_predict(u_z), targets, table, group_name)

            # 3. Diagnostic: raw with per-channel unit normalization (still ZERO M(e)^T!)
            u_rn = np.ascontiguousarray(self.U[words[:, 0]].reshape(B, self.D_t2), dtype=np.float64)
            for k in range(1, L):
                _, b_eq, r_k, s_k = self.relax_from_state(u_rn, R_all[words[:, k]], beta=0.0, max_steps=max_steps, tol=tol)
                _track(r_k, s_k)
                u_rn = vec_normalize(b_eq.reshape(B, self.n_ch, self.d_ch)).reshape(B, self.D_t2) if k < L - 1 else b_eq
            rec_rn = self._score_predictions(self.readout_predict(u_rn), targets, table, group_name)

            # 4. Diagnostic: M(e)^T gauge-returned chaining (for verifying untied representation quality!)
            u_gr = self.U[words[:, 0]].copy()
            for k in range(1, L):
                _, b_eq, r_k, s_k = self.relax_from_state(u_gr.reshape(B, self.D_t2), R_all[words[:, k]], beta=0.0, max_steps=max_steps, tol=tol)
                _track(r_k, s_k)
                if k < L - 1:
                    b_hat = vec_normalize(b_eq.reshape(B, self.n_ch, self.d_ch))
                    u_gr = vec_normalize(np.einsum("cij,bcj->bci", M_id_T, b_hat))
                else:
                    b_gr_final = b_eq
            rec_gr = self._score_predictions(self.readout_predict(b_gr_final), targets, table, group_name)

            per_L[str(L)] = {
                "L": int(L),
                "raw_unnorm": rec_raw,
                "raw_norm": rec_rn,
                "gauge_returned_diag": rec_gr,
                "mid_scramble": rec_scr,
                "mid_zero": rec_zero,
                "n_has_unseen_hop": n_unseen,
                "n_all_hops_heldin": n_all_in,
                "acc_has_unseen_hop": acc_unseen,
                "acc_all_hops_heldin": acc_all_in,
                "final_state_norm_mean": final_norm_mean,
                "state_drift_l2_best_ch": drift_best_ch,
                "state_drift_l2_mean_ch": drift_mean_ch,
            }

        mh_raw = float(np.mean([per_L[str(L)]["raw_unnorm"]["acc"] for L in MULTIHOP_LENGTHS]))
        mh_rn = float(np.mean([per_L[str(L)]["raw_norm"]["acc"] for L in MULTIHOP_LENGTHS]))
        mh_gr = float(np.mean([per_L[str(L)]["gauge_returned_diag"]["acc"] for L in MULTIHOP_LENGTHS]))
        mh_intact_468 = float(np.mean([per_L[str(L)]["raw_unnorm"]["acc"] for L in SCRAMBLE_LENGTHS]))
        mh_scr_468 = float(np.mean([per_L[str(L)]["mid_scramble"]["acc"] for L in SCRAMBLE_LENGTHS]))
        mh_zero_468 = float(np.mean([per_L[str(L)]["mid_zero"]["acc"] for L in SCRAMBLE_LENGTHS]))

        sgc_vals = [per_L[str(L)]["raw_unnorm"]["sgc"] for L in MULTIHOP_LENGTHS if per_L[str(L)]["raw_unnorm"]["sgc"] is not None]
        zpr_vals = [per_L[str(L)]["raw_unnorm"]["z_partner_rate"] for L in MULTIHOP_LENGTHS if per_L[str(L)]["raw_unnorm"]["z_partner_rate"] is not None]
        cos_vals = [per_L[str(L)]["raw_unnorm"]["coset_acc"] for L in MULTIHOP_LENGTHS if per_L[str(L)]["raw_unnorm"]["coset_acc"] is not None]

        return {
            "per_L": per_L,
            "mh_raw_mean": mh_raw,
            "mh_raw_norm_mean": mh_rn,
            "mh_gauge_returned_diag_mean": mh_gr,
            "mh_intact_468_mean": mh_intact_468,
            "mh_mid_scramble_468_mean": mh_scr_468,
            "mh_mid_zero_468_mean": mh_zero_468,
            "mh_scramble_drop_468": float(mh_intact_468 - mh_scr_468),
            "mh_zero_drop_468": float(mh_intact_468 - mh_zero_468),
            "mh_sgc_mean": float(np.mean(sgc_vals)) if len(sgc_vals) == len(MULTIHOP_LENGTHS) else None,
            "mh_zpr_mean": float(np.mean(zpr_vals)) if len(zpr_vals) == len(MULTIHOP_LENGTHS) else None,
            "mh_coset_mean": float(np.mean(cos_vals)) if len(cos_vals) == len(MULTIHOP_LENGTHS) else None,
            "emergent_id_err_mean_ch": float(np.mean(id_frob_per_ch)),
            "emergent_id_err_min_ch": float(np.min(id_frob_per_ch)),
            "max_mh_res": float(max_res_all),
            "max_mh_steps": int(max_steps_all),
        }

    # =========================================================================
    # Mechanism 2: Continuous Bidirectional Energy-Resonance Planner
    # =========================================================================

    def _run_resonance_mode(
        self,
        plan_spec: dict,
        table: np.ndarray,
        group_name: str,
        n_rep: int,
        lam_goal: float,
        bwd_on: bool,
        seed_inits_by_d: dict[int, tuple[np.ndarray, np.ndarray]],
    ) -> dict:
        gens = np.asarray(plan_spec["generators"], dtype=np.int64)
        R_all = self.materialize_R_real()
        M_gens = np.ascontiguousarray(R_all[gens], dtype=np.float64)
        z_idx = group_z_idx(group_name)

        by_d: dict[str, dict] = {}
        tot_viol = 0
        tot_checks = 0
        max_rise = 0.0
        sharps = []
        energies = []

        for d in PLANNING_DEPTHS:
            qs = plan_spec["queries_by_d"][d]
            xs = qs[:, 0]
            ys = qs[:, 1]
            n_q = int(len(qs))
            xi_full, zi_full = seed_inits_by_d[d]
            xi = np.ascontiguousarray(xi_full[:, :n_rep], dtype=np.float64)
            zi = np.ascontiguousarray(zi_full[:, :n_rep], dtype=np.float64)

            acts, sh, en, viol, checks, rise = _nb_resonance_plan_batch(
                np.ascontiguousarray(self.U[xs], dtype=np.float64),
                np.ascontiguousarray(self.U[ys], dtype=np.float64),
                M_gens, xi, zi, int(d), float(lam_goal), bool(bwd_on),
                PLAN_N_STEPS, PLAN_N_POLISH, PLAN_T_HI, PLAN_T_LO,
                PLAN_GAMMA_MAX, PLAN_KAPPA_WELL, PLAN_DT_X, PLAN_DT_Z,
            )
            tot_viol += int(viol)
            tot_checks += int(checks)
            if float(rise) > max_rise:
                max_rise = float(rise)
            sharps.append(float(np.mean(sh)))
            energies.append(float(np.mean(en)))

            cur = xs.copy()
            for t in range(d):
                cur = table[cur, gens[acts[:, t]]]
            ok = int(np.sum(cur == ys))
            z_c = int(np.sum(cur == table[z_idx, ys])) if z_idx is not None else None
            by_d[str(d)] = {
                "d": int(d), "n_queries": n_q, "correct": ok, "acc": ok / float(n_q),
                "z_partner_count": z_c, "z_partner_rate": (z_c / float(n_q)) if z_c is not None else None,
                "mean_latch_sharpness": float(np.mean(sh)),
                "min_latch_sharpness": float(np.min(sh)),
                "mean_final_energy": float(np.mean(en)),
                "chance": float(plan_spec["fixed_chance_by_d"][d]),
            }

        macro = float(np.mean([by_d[str(d)]["acc"] for d in PLANNING_DEPTHS]))
        zpr_mac = (
            float(np.mean([by_d[str(d)]["z_partner_rate"] for d in PLANNING_DEPTHS]))
            if z_idx is not None
            else None
        )
        return {
            "n_rep": int(n_rep), "lam_goal": float(lam_goal), "bwd_on": bool(bwd_on),
            "by_d": by_d,
            "macro_acc": macro,
            "zpr_macro": zpr_mac,
            "mean_latch_sharpness": float(np.mean(sharps)),
            "mean_final_energy": float(np.mean(energies)),
            "polish_energy_violations": int(tot_viol),
            "polish_energy_checks": int(tot_checks),
            "max_polish_energy_rise": float(max_rise),
        }

    def _run_matched_random_plan_energy_baseline(
        self, plan_spec: dict, table: np.ndarray, n_rep: int, rng: np.random.Generator,
    ) -> dict:
        """
        Matched-replica-budget random-plan control: draws `n_rep` i.i.d. uniform random length-`d`
        generator words per query, propagates `U(x)` through the adapted `M(g)` along each random word,
        scores final goal alignment `<x_d, U(y)>` (equivalent to lowest `E_plan` among those `n_rep` words),
        and checks if the selected random word reaches `y` in the ground-truth table!
        """
        gens = np.asarray(plan_spec["generators"], dtype=np.int64)
        K = len(gens)
        R_all = self.materialize_R_real()
        M_gens = R_all[gens]
        by_d: dict[str, dict] = {}
        for d in PLANNING_DEPTHS:
            qs = plan_spec["queries_by_d"][d]
            xs = qs[:, 0]
            ys = qs[:, 1]
            Q = len(qs)
            words = rng.integers(0, K, size=(Q, n_rep, d), dtype=np.int64)
            x_cur = np.broadcast_to(self.U[xs][:, None, :, :], (Q, n_rep, self.n_ch, self.d_ch)).copy()
            for t in range(d):
                x_cur = np.einsum("qrcij,qrcj->qrci", M_gens[words[:, :, t]], x_cur)
            align = np.sum(x_cur * self.U[ys][:, None, :, :], axis=(-2, -1))
            chosen = words[np.arange(Q), np.argmax(align, axis=1)]
            cur = xs.copy()
            for t in range(d):
                cur = table[cur, gens[chosen[:, t]]]
            ok = int(np.sum(cur == ys))
            by_d[str(d)] = {"d": int(d), "n_queries": Q, "correct": ok, "acc": ok / float(Q)}
        return {
            "n_rep": int(n_rep),
            "by_d": by_d,
            "macro_acc": float(np.mean([by_d[str(d)]["acc"] for d in PLANNING_DEPTHS])),
        }

    def eval_resonance_planning(
        self, plan_spec: dict, table: np.ndarray, group_name: str, seed: int,
    ) -> dict:
        """
        Full Continuous Bidirectional Energy-Resonance Planning evaluation (ZERO word enumeration!):
          - Primary (`R1_on`): `R = 1` single deterministic continuous settle (`lam_goal = 2.0`, `bwd_on = True`).
          - Causal Ablation 1 (`R1_goalOFF`): `R = 1`, `lam_goal = 0.0` (identical init!).
          - Causal Ablation 2 (`R1_bwdOFF`):  `R = 1`, `lam_goal = 2.0` ON at `x_d`, backward wave severed (`bwd_on = False`)!
          - Multi-Replica Annealing (`R4_on`): `R = 4` replicas selected strictly by physical `E_plan`.
          - Multi-Replica Controls: `R4_goalOFF` (`lam_goal = 0.0`) & `R4_rand_energy` (matched-`R=4` random-plan energy scoring).
        """
        _require(self.tied, "Bidirectional resonance planning requires shared-frame (tied=True) system")
        K = int(plan_spec["n_generators"])
        g_tag = sum(ord(c) for c in group_name)
        rng_init = np.random.default_rng([20261127, 41288, g_tag, int(seed), self.n_ch * 17])
        seed_inits_by_d: dict[int, tuple[np.ndarray, np.ndarray]] = {}
        for d in PLANNING_DEPTHS:
            Q = int(len(plan_spec["queries_by_d"][d]))
            xi = PLAN_X_INIT_SCALE * rng_init.standard_normal((Q, PLAN_MULTI_REP, d, self.n_ch, self.d_ch))
            zi = PLAN_Z_INIT_SCALE * rng_init.standard_normal((Q, PLAN_MULTI_REP, d, K))
            seed_inits_by_d[d] = (xi, zi)

        r1_on = self._run_resonance_mode(plan_spec, table, group_name, 1, PLAN_LAM_GOAL, True, seed_inits_by_d)
        r1_goal_off = self._run_resonance_mode(plan_spec, table, group_name, 1, 0.0, True, seed_inits_by_d)
        r1_bwd_off = self._run_resonance_mode(plan_spec, table, group_name, 1, PLAN_LAM_GOAL, False, seed_inits_by_d)
        r4_on = self._run_resonance_mode(plan_spec, table, group_name, PLAN_MULTI_REP, PLAN_LAM_GOAL, True, seed_inits_by_d)
        r4_goal_off = self._run_resonance_mode(plan_spec, table, group_name, PLAN_MULTI_REP, 0.0, True, seed_inits_by_d)

        rng_rand = np.random.default_rng([20261127, 41289, g_tag, int(seed), self.n_ch * 17])
        r4_rand = self._run_matched_random_plan_energy_baseline(plan_spec, table, PLAN_MULTI_REP, rng_rand)

        return {
            "R1_on": r1_on,
            "R1_goalOFF": r1_goal_off,
            "R1_bwdOFF": r1_bwd_off,
            "R4_on": r4_on,
            "R4_goalOFF": r4_goal_off,
            "R4_rand_energy": r4_rand,
            "R1_macro_acc": float(r1_on["macro_acc"]),
            "R1_goalOFF_macro_acc": float(r1_goal_off["macro_acc"]),
            "R1_bwdOFF_macro_acc": float(r1_bwd_off["macro_acc"]),
            "R1_goal_gain": float(r1_on["macro_acc"] - r1_goal_off["macro_acc"]),
            "R1_bwd_gain": float(r1_on["macro_acc"] - r1_bwd_off["macro_acc"]),
            "R4_macro_acc": float(r4_on["macro_acc"]),
            "R4_goalOFF_macro_acc": float(r4_goal_off["macro_acc"]),
            "R4_rand_energy_macro_acc": float(r4_rand["macro_acc"]),
            "R4_vs_rand_energy_gain": float(r4_on["macro_acc"] - r4_rand["macro_acc"]),
            "fixed_chance_macro": float(plan_spec["fixed_chance_macro"]),
            "total_polish_violations": int(
                r1_on["polish_energy_violations"] + r1_goal_off["polish_energy_violations"]
                + r4_on["polish_energy_violations"] + r4_goal_off["polish_energy_violations"]
            ),
            "total_polish_checks": int(
                r1_on["polish_energy_checks"] + r1_goal_off["polish_energy_checks"]
                + r4_on["polish_energy_checks"] + r4_goal_off["polish_energy_checks"]
            ),
        }


# =============================================================================
# Homomorphism Diagnostics & Finite-Difference EP Gradcheck
# =============================================================================

def compute_homomorphism_diagnostics(system: SharedFrameLieTransportSystem, table: np.ndarray, group_name: str) -> dict:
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
        id_err = float(np.linalg.norm(Rc[0] - Id) / np.sqrt(float(d)))
        # Raw (no gauge return!) anti-homomorphism residual: ||R(h) R(g) - R(g*h)||_rms / rms_frob
        Rh_Rg_raw = np.einsum("hij,gjk->ghik", Rc, Rc)
        Rc_gh = Rc[table]
        raw_anti_rel = float(np.sqrt(np.mean(np.sum((Rh_Rg_raw - Rc_gh) ** 2, axis=(-2, -1)))) / max(rms_frob, 1e-12))

        R_hat = np.einsum("ij,gjk->gik", Rc[0].T, Rc)
        z_tr = float(np.trace(R_hat[z_idx]) / float(d)) if z_idx is not None else None
        v4_dev = (
            float(min(np.linalg.norm(R_hat[v] - Id) / np.sqrt(float(d)) for v in S4_V4_NONID))
            if group_name == "S_4"
            else None
        )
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
            "id_err_rms": id_err,
            "raw_anti_rel_res": raw_anti_rel,
            "opt_gauge_rel_anti_res": opt_rel_anti,
            "center_trace": z_tr,
            "v4_dev_norm": v4_dev,
            "is_faithful_lift": is_faithful,
            "is_quotient_hom": is_quotient,
        })

    best_ch = min(per_channel, key=lambda x: x["opt_gauge_rel_anti_res"])
    return {
        "per_channel": per_channel,
        "id_err_rms_mean": float(np.mean([x["id_err_rms"] for x in per_channel])),
        "id_err_rms_min": float(min(x["id_err_rms"] for x in per_channel)),
        "raw_anti_rel_res_min": float(min(x["raw_anti_rel_res"] for x in per_channel)),
        "opt_gauge_rel_anti_res_mean": float(np.mean([x["opt_gauge_rel_anti_res"] for x in per_channel])),
        "opt_gauge_rel_anti_res_min": float(best_ch["opt_gauge_rel_anti_res"]),
        "n_homomorphic_channels": int(sum(1 for x in per_channel if x["opt_gauge_rel_anti_res"] < 0.25)),
        "best_channel_center_trace": best_ch["center_trace"],
        "has_faithful_lift": bool(any(x["is_faithful_lift"] for x in per_channel)),
        "has_quotient_hom": bool(any(x["is_quotient_hom"] for x in per_channel)),
    }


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
    system: SharedFrameLieTransportSystem,
    regime: str = "ideal",
    checkpoint_label: str = "init",
    n_dirs: int = 10,
    seed: int = 42,
    batch: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
) -> dict:
    rng = np.random.default_rng([20261127, 41299, system.n_symbols, seed, 1 if system.tied else 0])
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
        return (rng.standard_normal(arr.shape) + 1j * rng.standard_normal(arr.shape)) if np.iscomplexobj(arr) else rng.standard_normal(arr.shape)

    check_specs = [
        ("U_tan", "U", grads["gU"], system.project_tangent_U, system.retract_U),
        ("R_tan", "R", grads["gR"], system.project_tangent_R, system.retract_R),
    ]
    if not system.tied:
        check_specs.append(("V_tan", "V", grads["gV"], system.project_tangent_U, system.retract_U))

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
        "arm": system.arm, "tied": system.tied, "n_symbols": N,
        "transport": system.transport, "n_ch": system.n_ch, "d_ch": system.d_ch,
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
    from d412_tasks import make_2t_table, make_e_minus_table, make_multihop_word_suite, make_planning_spec, make_task_split

    print("=== Verifying ALL Arm x Order x Tied Init EP Gradchecks ===")
    for arm, N, tied in [
        ("Sp2_ch2", 32, True),
        ("Sp2_ch2", 32, False),
        ("SO4_ch4", 32, True),
        ("SO4_ch4", 24, True),
        ("SO4_ch4", 24, False),
    ]:
        m = SharedFrameLieTransportSystem(arm, N, seed=42, tied=tied, tau=2.5)
        mi = m.manifold_integrity()
        gc_id = run_gradcheck_on_system(m, "ideal", f"init_N{N}_{'tied' if tied else 'untied'}", n_dirs=10, seed=42)
        gc_pr = run_gradcheck_on_system(m, "finite_beta_prod", f"init_N{N}_{'tied' if tied else 'untied'}", n_dirs=10, seed=42)
        id_c = min(v["cosine"] for v in gc_id["blocks"].values())
        id_r = max(v["rel_err"] for v in gc_id["blocks"].values())
        pr_c = min(v["cosine"] for v in gc_pr["blocks"].values())
        pr_r = max(v["rel_err"] for v in gc_pr["blocks"].values())
        print(
            f"{arm:8s} N={N} tied={str(tied):5s} | EP-id: cos>={id_c:.7f} rel<={id_r:.2e} | "
            f"EP-pr: cos>={pr_c:.6f} rel<={pr_r:.2e} | orth<={mi['max_orth_err']:.1e}"
        )
        _require(gc_id["all_passed"] and gc_pr["all_passed"], f"Init gradcheck failed on {arm} N={N} tied={tied}")
        _require(mi["max_orth_err"] < 1e-12 and mi["max_det_err"] < 1e-12, f"Manifold integrity failed on {arm}")

    # Benchmark 1 full seed runtime estimate on 1 CPU
    t0 = time.time()
    Tem, _ = make_e_minus_table()
    sp32 = make_task_split(Tem, "E_minus", 101)
    ws32 = make_multihop_word_suite(Tem, "E_minus", 101)
    ps32 = make_planning_spec(Tem, "E_minus")
    tr32 = sp32["train_pairs"]; y32 = Tem[tr32[:, 0], tr32[:, 1]]
    m32 = SharedFrameLieTransportSystem("Sp2_ch2", 32, seed=101, tied=True, tau=2.5)
    for _ in range(600):
        m32.adapt_step(tr32[:, 0], tr32[:, 1], y32, lr_u=3.5, lr_r=8.0)
    t_a32 = time.time() - t0
    te = time.time()
    mh32 = m32.eval_multihop_suite(ws32, Tem, "E_minus", sp32["mask"])
    pl32 = m32.eval_resonance_planning(ps32, Tem, "E_minus", seed=101)
    t_e32 = time.time() - te
    _require(mh32["max_mh_res"] < EVAL_TOL, f"MH residual too high: {mh32['max_mh_res']}")
    _require(pl32["total_polish_violations"] == 0, f"Polish violations: {pl32['total_polish_violations']}")

    t1 = time.time()
    T2t, _ = make_2t_table()
    sp24 = make_task_split(T2t, "2T", 101)
    ws24 = make_multihop_word_suite(T2t, "2T", 101)
    ps24 = make_planning_spec(T2t, "2T")
    tr24 = sp24["train_pairs"]; y24 = T2t[tr24[:, 0], tr24[:, 1]]
    m24 = SharedFrameLieTransportSystem("SO4_ch4", 24, seed=101, tied=True, tau=2.0)
    for _ in range(600):
        m24.adapt_step(tr24[:, 0], tr24[:, 1], y24, lr_u=3.5, lr_r=10.0)
    t_a24 = time.time() - t1
    te2 = time.time()
    mh24 = m24.eval_multihop_suite(ws24, T2t, "2T", sp24["mask"])
    pl24 = m24.eval_resonance_planning(ps24, T2t, "2T", seed=101)
    t_e24 = time.time() - te2
    _require(mh24["max_mh_res"] < EVAL_TOL, f"MH24 residual too high: {mh24['max_mh_res']}")
    _require(pl24["total_polish_violations"] == 0, f"Polish24 violations: {pl24['total_polish_violations']}")

    # 1 seed = 5 N=32 episodes (4 tied w/ planning + 1 untied) + 5 N=24 episodes (3 tied w/ planning + 2 untied)
    est_seed_sec = 5 * t_a32 + 4 * t_e32 + 5 * t_a24 + 3 * t_e24
    print(
        f"BENCHMARK (1 CPU, 600 sweeps): N=32 adapt={t_a32:.1f}s eval+plan={t_e32:.1f}s "
        f"(raw_mh={mh32['mh_raw_mean']:.3f}, R1={pl32['R1_macro_acc']:.3f}, R4={pl32['R4_macro_acc']:.3f}, "
        f"viol={pl32['total_polish_violations']}/{pl32['total_polish_checks']}) | "
        f"N=24 adapt={t_a24:.1f}s eval+plan={t_e24:.1f}s "
        f"(raw_mh={mh24['mh_raw_mean']:.3f}, R1={pl24['R1_macro_acc']:.3f}, R4={pl24['R4_macro_acc']:.3f}) | "
        f"Est 15-seed fresh cohort: {15 * est_seed_sec / 60.0:.1f} min!"
    )
