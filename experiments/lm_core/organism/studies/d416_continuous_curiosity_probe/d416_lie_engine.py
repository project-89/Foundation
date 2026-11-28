"""
Stage 3A (`d416_continuous_curiosity_probe`):
Part C Engine — 3-Geometry Capacity Decomposition (`Sp2_ch2` 8D H vs. `SO8_ch2` 8D R vs. `SO4_ch4` 4D R)
on `E_- = 2^{1+4}_-` (`FS = -1`) and `E_+ = 2^{1+4}_+` (`FS = +1`).

Pure-physics shared-frame Lie-group coupled-oscillator bodies (`D_T2 = 16`):
  - `Sp2_ch2`: `2 x H^2 ~= 2 x R^8`, `Sp(2) subset SO(8)`, `lie_dim_per_ch = 10` (`20/symbol`), `gram_R = 2.0`, commutant `H`
  - `SO8_ch2`: `2 x R^8`, `SO(8)`, `lie_dim_per_ch = 28` (`56/symbol`), `gram_R = 1.0`, commutant `R`
  - `SO4_ch4`: `4 x R^4`, `SO(4)`, `lie_dim_per_ch = 6` (`24/symbol`), `gram_R = 1.0`, commutant `R`

Adapted strictly on 1-hop (`L = 2`) pairs via two-phase symmetric `+/- beta` Boltzmann-contrast EP,
evaluated on Part C hidden-polarity commutator active questioning (`Q(a)` + `classifyHyp` + single-trajectory
`R = 1` continuous bidirectional `E_plan` resonance planner, ZERO word enumeration, ZERO neural networks).
Gauge-fixed central trace `R_c(0)^T R_c(z)` is logged consistently everywhere.
"""
from __future__ import annotations

import math
import os
from pathlib import Path
from typing import Any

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

from d416_tasks import (  # noqa: E402
    PART_C_NOISE_ETA,
    PART_C_REGIME,
    PLANNING_GENERATORS,
    _require,
    group_z_idx,
)

# Quartic-well transport constants (matching d412/d415 physics)
TRANS_MU = -0.35
TRANS_G = -1.0
TRANS_K1 = 1.0
TRANS_K2 = 1.0

PROD_DT = 0.10
PROD_MOM = 0.90
PROD_BETA = 0.004
PROD_FREE_STEPS = 4000
PROD_NUDGE_STEPS = 4000
PROD_TOL = 1e-7
EVAL_MAX_STEPS = 4000
EVAL_TOL = 1e-7

IDEAL_DT = 0.08
IDEAL_MOM = 0.90
IDEAL_MAX_STEPS = 12000
IDEAL_TOL = 1e-12

GRADCHECK_COS_THRESHOLD = 0.9999
GRADCHECK_REL_THRESHOLD = 0.015
GRADCHECK_STAT_NORM_THRESHOLD = 1e-6

# Locked physical annealing parameters for Continuous Bidirectional Resonance Planner (`E_plan`, R=1)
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

TRANSPORT_META: dict[str, dict[str, Any]] = {
    "SO4": {"d_ch": 4, "rank_per_ch": 2, "lie_dim_per_ch": 6,  "gram_R": 1.0, "commutant": "R"},
    "SO8": {"d_ch": 8, "rank_per_ch": 4, "lie_dim_per_ch": 28, "gram_R": 1.0, "commutant": "R"},
    "Sp2": {"d_ch": 8, "rank_per_ch": 2, "lie_dim_per_ch": 10, "gram_R": 2.0, "commutant": "H"},
}

ARM_SPECS: dict[str, dict[str, Any]] = {
    "Sp2_ch2": {"transport": "Sp2", "n_ch": 2},
    "SO8_ch2": {"transport": "SO8", "n_ch": 2},
    "SO4_ch4": {"transport": "SO4", "n_ch": 4},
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
# Fast Numba Kernels: Shared-Frame Boltzmann EP & R=1 Resonance Planner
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
    U_start, U_goal, M_gens, x_init, z_init,
    d, lam_goal, n_steps, n_polish, T_hi, T_lo, gamma_max, kappa_well, dt_x, dt_z,
):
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
# 3-Geometry Shared-Frame Coupled-Oscillator Lie-Transport Body (`D_T2 = 16`)
# =============================================================================

class ThreeGeometryLieOscillatorBody:
    """Shared-Frame (`V == U`) Lie-group coupled-oscillator body supporting `Sp2_ch2`, `SO8_ch2`, `SO4_ch4`."""

    def __init__(
        self,
        arm: str,
        n_symbols: int,
        seed: int,
        tau: float = 2.0,
        beta: float = PROD_BETA,
        K1: float = TRANS_K1,
        K2: float = TRANS_K2,
    ) -> None:
        _require(arm in ARM_SPECS, f"Unknown arm: {arm}")
        spec = ARM_SPECS[arm]
        self.arm = arm
        self.tied = True
        self.transport = str(spec["transport"])
        self.n_ch = int(spec["n_ch"])
        tmeta = TRANSPORT_META[self.transport]
        self.d_ch = int(tmeta["d_ch"])
        self.lie_dim_per_ch = int(tmeta["lie_dim_per_ch"])
        self.total_lie_dim_per_symbol = self.n_ch * self.lie_dim_per_ch
        self.gram_R = float(tmeta["gram_R"])
        self.commutant = str(tmeta["commutant"])
        self.D_t2 = self.n_ch * self.d_ch
        _require(self.D_t2 == 16, f"Expected D_T2=16, got {self.D_t2}")
        self.n_symbols = int(n_symbols)
        self.tau = float(tau)
        self.beta = float(beta)
        self.K1 = float(K1)
        self.K2 = float(K2)

        tag = sum((i + 1) * ord(c) for i, c in enumerate(arm))
        self.rng = np.random.default_rng([20261128, 41660, int(n_symbols), int(seed), tag])

        self.free_res_log: list[float] = []
        self.nudge_res_log: list[float] = []
        self.free_steps_log: list[int] = []
        self.nudge_steps_log: list[int] = []
        self.eval_res_log: list[float] = []
        self.eval_steps_log: list[int] = []
        self.free_cap_hits: int = 0
        self.nudge_cap_hits: int = 0

        self.U = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))
        if self.transport in ("SO4", "SO8"):
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), self.d_ch)
        elif self.transport == "Sp2":
            self.R = random_haar_sp2(self.rng, (n_symbols, self.n_ch))
        else:
            raise ValueError(f"Unsupported transport: {self.transport}")

    def materialize_R_real(self, R_sub: np.ndarray | None = None) -> np.ndarray:
        arr = self.R if R_sub is None else R_sub
        if self.transport in ("SO4", "SO8"):
            return np.ascontiguousarray(arr, dtype=np.float64)
        if self.transport == "Sp2":
            return np.ascontiguousarray(c4_to_r8_mat(arr), dtype=np.float64)
        raise ValueError(f"Unsupported transport: {self.transport}")

    def _pullback_M_to_R(self, gM: np.ndarray) -> np.ndarray:
        if self.transport in ("SO4", "SO8"):
            return gM
        if self.transport == "Sp2":
            return r8_grad_to_c4(gM)
        raise ValueError(f"Unsupported transport: {self.transport}")

    def u_unit_sphere(self) -> np.ndarray:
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
    ) -> dict[str, Any]:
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
        if self.transport in ("SO4", "SO8"):
            return 0.5 * (gR - R @ np.swapaxes(gR, -2, -1) @ R)
        if self.transport == "Sp2":
            gQ = project_quaternionic_c4(gR)
            Rh_gQ = np.swapaxes(np.conj(R), -2, -1) @ gQ
            X = 0.5 * (Rh_gQ - np.swapaxes(np.conj(Rh_gQ), -2, -1))
            return R @ X
        raise ValueError(f"Unsupported transport: {self.transport}")

    def retract_R(self, R: np.ndarray, step: np.ndarray) -> np.ndarray:
        Y = R - step
        if self.transport in ("SO4", "SO8"):
            return polar_retract_so(Y)
        if self.transport == "Sp2":
            return polar_retract_sp2(Y)
        raise ValueError(f"Unsupported transport: {self.transport}")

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

    def manifold_integrity(self) -> dict[str, Any]:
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

    def _plan_batch_r1(
        self,
        xs: np.ndarray,
        ys: np.ndarray,
        group_name: str,
        plan_depth: int,
        seed_tag: int,
        seed: int,
    ) -> tuple[np.ndarray, float, int, int, float]:
        gens = np.asarray(PLANNING_GENERATORS[group_name], dtype=np.int64)
        K = len(gens)
        R_all = self.materialize_R_real()
        M_gens = np.ascontiguousarray(R_all[gens], dtype=np.float64)
        Q = len(xs)
        g_tag = sum(ord(c) for c in group_name)
        arm_tag = sum((i + 1) * ord(c) for i, c in enumerate(self.arm))
        rng_p = np.random.default_rng([20261128, int(seed_tag), g_tag, int(seed), arm_tag])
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
    ) -> dict[str, float]:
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

    def eval_part_c_polarity(
        self,
        episodes: dict[str, Any],
        table: np.ndarray,
        seed: int,
        noise_eta: float = PART_C_NOISE_ETA,
        regime: dict[str, float] | None = None,
    ) -> dict[str, Any]:
        """Evaluate hidden-polarity commutator active questioning on `E_-` or `E_+`."""
        reg = PART_C_REGIME if regime is None else regime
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
        probe_a = episodes["probe_a"]
        is_anti = episodes["is_anticomm"]
        y_1 = episodes["y_1"]
        y_2 = episodes["y_2"]
        noise_dirs = episodes["noise_dirs"]
        rand_choice = episodes["rand_probe_choice"]
        blind_choice = episodes["blind_hyp_choice"]

        ux = u_hat[x0]
        Ma_ux = np.einsum("ekcij,ecj->ekci", R_all[probe_a], ux)
        pred_1 = np.einsum("ecij,ekcj->ekci", R_all[s_star], Ma_ux).reshape(E, K, 16)

        Ms_ux = np.einsum("ecij,ecj->eci", R_all[s_star], ux)
        pred_2 = np.einsum("ekcij,ecj->ekci", R_all[probe_a], Ms_ux).reshape(E, K, 16)

        Q_mat = np.sum((pred_1 - pred_2) ** 2, axis=-1)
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

        acts_g1, sh1, v1, c1, r1 = self._plan_batch_r1(x0, goal_1, group_name, d_plan, 41671, seed)
        acts_g2, sh2, v2, c2, r2 = self._plan_batch_r1(x0, goal_2, group_name, d_plan, 41672, seed)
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

        # Gauge-fixed z-trace consistently using R_c(0)^T R_c(z) (matching homomorphism diagnostics!)
        z_idx = group_z_idx(group_name)
        Id = np.eye(self.d_ch, dtype=np.float64)
        z_traces_gf = [float(np.trace(R_all[0, c].T @ R_all[z_idx, c]) / float(self.d_ch)) for c in range(self.n_ch)]
        id_err = float(np.mean([np.linalg.norm(R_all[0, c] - Id) / math.sqrt(float(self.d_ch)) for c in range(self.n_ch)]))
        u_flat = u_hat.reshape(self.n_symbols, 16)
        u_z_partner = u_flat[table[z_idx, np.arange(self.n_symbols)]]
        mean_u_z_dist = float(np.mean(np.linalg.norm(u_flat - u_z_partner, axis=-1)))

        # 1-hop transport error across all 1024 pairs
        N = self.n_symbols
        pred_1hop = np.einsum("gcij,xcj->xgci", R_all, u_hat).reshape(N, N, 16)
        true_1hop = u_hat[table].reshape(N, N, 16)
        eps_mat = np.linalg.norm(pred_1hop - true_1hop, axis=-1)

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
            "gauge_fixed_z_trace_mean": float(np.mean(z_traces_gf)),
            "gauge_fixed_z_trace_min": float(np.min(z_traces_gf)),
            "emergent_id_err": id_err,
            "mean_u_z_sep": mean_u_z_dist,
            "eps_1hop_mean": float(np.mean(eps_mat)),
            "eps_1hop_p95": float(np.percentile(eps_mat, 95)),
        }


# =============================================================================
# Finite-Difference EP Gradchecks & Homomorphism Diagnostics
# =============================================================================

def _real_inner(A: np.ndarray, B: np.ndarray) -> float:
    if np.iscomplexobj(A) or np.iscomplexobj(B):
        return float(np.sum(np.real(np.conj(A) * B)))
    return float(np.sum(A * B))


def _grade_block(ep_v: np.ndarray, fd_v: np.ndarray) -> dict[str, Any]:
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
    near_stationary_pass = bool(
        (not stationary_pass)
        and ep_norm <= 5e-5
        and fd_norm <= 5e-5
        and abs_err <= 5e-7
        and cosine >= 0.999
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
        "near_stationary": near_stationary_pass,
        "passed": bool(relative_pass or stationary_pass or near_stationary_pass),
    }


def run_lie_gradcheck(
    system: ThreeGeometryLieOscillatorBody,
    regime: str = "ideal",
    checkpoint_label: str = "init",
    n_dirs: int = 10,
    seed: int = 42,
    batch: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
) -> dict[str, Any]:
    arm_tag = sum((i + 1) * ord(c) for i, c in enumerate(system.arm))
    rng = np.random.default_rng([20261128, 41695, system.n_symbols, seed, arm_tag])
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
        raise ValueError(f"Unknown gradcheck regime: {regime}")

    grads = system.compute_ep_gradients(
        g1, g2, y_targets, beta=beta, dt=dt, mom=mom, free_steps=fcap, nudge_steps=ncap, tol=tol,
    )

    def eval_loss_exact() -> float:
        _, b_eq, _, _ = system.relax(g1, g2, beta=0.0, dt=IDEAL_DT, mom=IDEAL_MOM, max_steps=IDEAL_MAX_STEPS, tol=IDEAL_TOL)
        loss, _ = system.boltzmann_loss_and_probs(b_eq, y_targets)
        return loss

    def rand_like(arr: np.ndarray) -> np.ndarray:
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
    system: ThreeGeometryLieOscillatorBody, table: np.ndarray, group_name: str,
) -> dict[str, Any]:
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
        neg_eig_frac = float(0.5 * (1.0 - z_tr))
        G_anti = np.einsum("hai,ghab,gjb->ij", Rc, Rc_gh, Rc) / N2
        pred = np.einsum("hip,pq,gqj->ghij", Rc, G_anti, Rc)
        diff = pred - Rc_gh
        opt_rel_anti = float(np.sqrt(np.mean(np.sum(diff * diff, axis=(-2, -1)))) / max(rms_frob, 1e-12))
        is_faithful = bool(opt_rel_anti < 0.25 and z_tr < -0.50)
        is_partial_faithful = bool(opt_rel_anti < 0.25 and z_tr < +0.50 and z_tr >= -0.50)
        is_quotient = bool(opt_rel_anti < 0.25 and z_tr > +0.50)
        per_channel.append({
            "ch": int(c),
            "id_err_rms": id_err,
            "raw_anti_rel_res": raw_anti_rel,
            "opt_gauge_rel_anti_res": opt_rel_anti,
            "center_trace": z_tr,
            "neg_eig_frac": neg_eig_frac,
            "is_faithful_lift": is_faithful,
            "is_partial_faithful_lift": is_partial_faithful,
            "is_quotient_hom": is_quotient,
        })

    best_ch = min(per_channel, key=lambda x: x["opt_gauge_rel_anti_res"])
    n_faithful = sum(1 for x in per_channel if x["is_faithful_lift"])
    n_any_nontrivial_z = sum(1 for x in per_channel if (x["is_faithful_lift"] or x["is_partial_faithful_lift"]))
    return {
        "per_channel": per_channel,
        "id_err_rms_mean": float(np.mean([x["id_err_rms"] for x in per_channel])),
        "raw_anti_rel_res_min": float(min(x["raw_anti_rel_res"] for x in per_channel)),
        "opt_gauge_rel_anti_res_min": float(best_ch["opt_gauge_rel_anti_res"]),
        "best_channel_center_trace": best_ch["center_trace"],
        "mean_neg_eig_frac": float(np.mean([x["neg_eig_frac"] for x in per_channel])),
        "n_faithful_channels": int(n_faithful),
        "n_nontrivial_z_channels": int(n_any_nontrivial_z),
        "has_faithful_lift": bool(n_faithful >= 1),
        "all_channels_faithful": bool(n_faithful == system.n_ch),
        "has_quotient_hom": bool(any(x["is_quotient_hom"] for x in per_channel)),
    }
