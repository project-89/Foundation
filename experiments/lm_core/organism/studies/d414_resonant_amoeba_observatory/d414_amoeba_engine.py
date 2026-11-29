"""
Unified Continuous-Time Coupled-Oscillator Organism (`d414_amoeba_engine.py`).

Unifies the verified Stage 0/1 coherence-physics mechanisms into ONE dynamical substrate:
  1. `d413` Stuart-Landau sensory/hidden/motor body (`DT=0.01`, `TEMP=0.05`,
     `onset_mode=1` zero-`-8`-gap sensory-onset pulse, `refrac_mode=6` flux-gated
     FHN homeostat, `wc_mode=1` bistable working-context latch, `bc_mode=1`
     self-gated branch-commit latch, `elig_mode=1` continuous ODE eligibility
     `tau_e=38.0`, 64-oscillator pacemaker `g_roll`).
  2. `d411_v4` centered two-phase Boltzmann EP contrast (`C1` exclusion invariants +
     `SG4` pre-EP settle protocol) and action-conditioned forward Successor
     Representation (`M_SR[a]`, `w_R`) for instant policy-level revaluation.
  3. `d412` shared-frame (`V == U`) non-abelian Lie transport (`Sp2_ch2` / `SO4_ch4`)
     and continuous bidirectional energy-resonance projective planner (`E_plan`)
     generating candidate feeler trajectories during `Think/Wait` pauses before
     latching pseudopod `Act` motion.
  4. `C4` slow homeostatic structural coupling clock updating inter-oscillator
     coupling filaments (growth, thickening, shimmer torque, pruning) strictly
     outside `C1` EP measurement phases.

Zero AI, zero neural networks, zero fake animations, zero bare `assert` statements.
"""
from __future__ import annotations

import copy
import math
import os
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("ORGANISM_SPARSE", "0")
os.environ.setdefault("ORGANISM_NOISE_THREAD", "0")
os.environ.setdefault("ORGANISM_KERNEL", "exact")

_PKG_ROOT = Path(__file__).resolve().parent
_CACHE_DIR = _PKG_ROOT / ".numba_cache"
_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("NUMBA_CACHE_DIR", str(_CACHE_DIR))

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402


def _require(cond: bool, msg: str) -> None:
    """Runtime invariant guard immune to `python3 -O` (zero bare `assert`s)."""
    if not cond:
        raise ValueError(msg)


# ---------------------------------------------------------------------------
# Frozen Physical Constants
# ---------------------------------------------------------------------------
BODY_WIDTH = 16
BODY_REGISTERS = 16
UNITS_PER_REGISTER = 2
N_SENSORY = BODY_WIDTH
N_MOTOR = BODY_WIDTH
FIRST_HIDDEN = N_SENSORY + N_MOTOR
N_HIDDEN = BODY_REGISTERS * UNITS_PER_REGISTER
N_BODY = FIRST_HIDDEN + N_HIDDEN  # 64
D_T2 = 16
MANIFOLD_START = N_BODY           # 64..79
PM_UNITS = 64
PM_START = MANIFOLD_START + D_T2  # 80..143
N_TOTAL = PM_START + PM_UNITS     # 144

N_ACTIONS = 4
SR_DIM = 2 * N_SENSORY            # 32

EXCITABILITY_IO = 1.0
EXCITABILITY_HIDDEN = -0.2
CUBIC_HIDDEN = 1.0
QUINTIC_HIDDEN = 1.0
INIT_PH = 0.3
DT = 0.01
TEMP = 0.05
CLAMP = 6.0
ENTRY_CAP = 6.0
AMP_MAX = 6.0
LATERAL_STRENGTH = 0.06
LIT_THRESHOLD = 2.0 * (0.526 ** 2)

# Simplex-equidistant K=4 action phase codes across W=16 mouth oscillators
_BASE_ACTION_CODES_4 = np.array([
    [+0.5 * math.pi, -0.5 * math.pi, -0.5 * math.pi, -0.5 * math.pi],
    [-0.5 * math.pi, +0.5 * math.pi, -0.5 * math.pi, -0.5 * math.pi],
    [-0.5 * math.pi, -0.5 * math.pi, +0.5 * math.pi, -0.5 * math.pi],
    [-0.5 * math.pi, -0.5 * math.pi, -0.5 * math.pi, +0.5 * math.pi],
], dtype=np.float64)
ACTION_CODES = np.tile(_BASE_ACTION_CODES_4, (1, BODY_WIDTH // 4))
_ACTION_BASIS_C = np.exp(1j * ACTION_CODES)

# Unit direction vectors corresponding to generator actions m in {0, 1, 2, 3}
GENERATOR_DIRS = np.array([
    [+1.0,  0.0],
    [ 0.0, +1.0],
    [-1.0,  0.0],
    [ 0.0, -1.0],
], dtype=np.float64)


def coset_to_grid_gray(coset_id: int) -> tuple[int, int]:
    """Invert Gray-code 4x4 grid coset index back to spatial (ix, iy) in {0..3}^2."""
    c16 = int(coset_id) % 16
    gx, gy = c16 // 4, c16 % 4
    return gx ^ (gx >> 1), gy ^ (gy >> 1)

# Lie-transport & E_plan constants (d412)
TRANS_MU = -0.35
TRANS_G = -1.0
TRANS_K1 = 1.0
TRANS_K2 = 1.0
PROD_DT = 0.10
PROD_MOM = 0.90
PROD_BETA = 0.004
PROD_FREE_STEPS = 400
PROD_NUDGE_STEPS = 400
PROD_TOL = 1e-5
EVAL_MAX_STEPS = 1000
EVAL_TOL = 5e-7

J4 = np.array([
    [0.0, -1.0, 0.0, 0.0],
    [1.0,  0.0, 0.0, 0.0],
    [0.0,  0.0, 0.0, -1.0],
    [0.0,  0.0, 1.0,  0.0],
], dtype=np.complex128)

TRANSPORT_META: dict[str, dict[str, Any]] = {
    "SO4": {"d_ch": 4, "rank_per_ch": 2, "lie_dim_per_ch": 6,  "gram_R": 1.0, "commutant": "R"},
    "Sp2": {"d_ch": 8, "rank_per_ch": 2, "lie_dim_per_ch": 10, "gram_R": 2.0, "commutant": "H"},
}

ARM_SPECS: dict[str, dict[str, Any]] = {
    "SO4_ch4": {"transport": "SO4", "n_ch": 4},
    "Sp2_ch2": {"transport": "Sp2", "n_ch": 2},
}

PLANNING_GENERATORS: dict[str, tuple[int, ...]] = {
    "E_minus": (1, 2, 4, 8),
    "E_plus":  (1, 2, 4, 8),
}

CONSTELLATION_NAMES = (
    "memory",
    "working_context",
    "sensory_onset",
    "eligibility",
    "projective_rollout",
)


# ---------------------------------------------------------------------------
# Extraspecial Order-32 Group Algebras (E_- and E_+) for Lie Transport
# ---------------------------------------------------------------------------
def _make_d4_table() -> tuple[np.ndarray, int]:
    T = np.zeros((8, 8), dtype=np.int64)
    for x in range(8):
        f1, k1 = x // 4, x % 4
        for y in range(8):
            f2, k2 = y // 4, y % 4
            f = f1 ^ f2
            k = ((-k1 if f2 == 1 else k1) + k2) % 4
            T[x, y] = f * 4 + k
    return T, 2


def _make_q8_table() -> tuple[np.ndarray, int]:
    T = np.zeros((8, 8), dtype=np.int64)
    for x in range(8):
        f1, k1 = x // 4, x % 4
        for y in range(8):
            f2, k2 = y // 4, y % 4
            f = f1 ^ f2
            k = ((2 if (f1 == 1 and f2 == 1) else 0) + (-k1 if f2 == 1 else k1) + k2) % 4
            T[x, y] = f * 4 + k
    return T, 2


def _make_central_product(T1: np.ndarray, z1: int, T2: np.ndarray, z2: int) -> np.ndarray:
    reps = [0, 1, 4, 5]
    elem_to_pair: list[tuple[int, int]] = []
    pair_to_elem: dict[tuple[int, int], int] = {}
    for s in range(2):
        for r1 in reps:
            a1 = int(T1[z1, r1]) if s == 1 else r1
            for r2 in reps:
                idx = len(elem_to_pair)
                elem_to_pair.append((a1, r2))
                pair_to_elem[(a1, r2)] = idx
                pair_to_elem[(int(T1[z1, a1]), int(T2[z2, r2]))] = idx
    T = np.zeros((32, 32), dtype=np.int64)
    for g in range(32):
        a1, a2 = elem_to_pair[g]
        for h in range(32):
            b1, b2 = elem_to_pair[h]
            T[g, h] = pair_to_elem[(int(T1[a1, b1]), int(T2[a2, b2]))]
    return T


def make_group_table(group_name: str) -> np.ndarray:
    _require(group_name in ("E_minus", "E_plus"), f"Unsupported group_name: {group_name!r}")
    Td4, zd4 = _make_d4_table()
    if group_name == "E_plus":
        return _make_central_product(Td4, zd4, Td4, zd4)
    Tq8, zq8 = _make_q8_table()
    return _make_central_product(Tq8, zq8, Td4, zd4)


# ---------------------------------------------------------------------------
# Lie-Group Embeddings & Retractions
# ---------------------------------------------------------------------------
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


# ---------------------------------------------------------------------------
# Fast Exact Numba Kernels (No fastmath, bit-exact under python3 vs -O)
# ---------------------------------------------------------------------------
@njit(cache=True, nogil=True)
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


@njit(cache=True, nogil=True)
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


@njit(cache=True, nogil=True)
def _nb_resonance_plan_advance(
    U_start,    # (n_ch, d_ch)
    U_goal,     # (n_ch, d_ch)
    M_gens,     # (K, n_ch, d_ch, d_ch)
    x_state,    # (R, d+1, n_ch, d_ch) modified in place
    z_state,    # (R, d, K) modified in place
    alpha_out,  # (R, d, K) modified in place
    energy_out, # (R,) modified in place
    step_start,
    n_substeps,
    n_steps,
    n_polish,
    lam_goal,
    bwd_on,
    T_hi,
    T_lo,
    gamma_max,
    kappa_well,
    dt_x,
    dt_z,
):
    n_rep = x_state.shape[0]
    d = z_state.shape[1]
    K = z_state.shape[2]
    n_ch = U_start.shape[0]
    d_ch = U_start.shape[1]

    Mbar = np.zeros((d, n_ch, d_ch, d_ch), dtype=np.float64)
    fx = np.zeros((d + 1, n_ch, d_ch), dtype=np.float64)
    h_bond = np.zeros((d, K), dtype=np.float64)

    total_steps = n_steps + n_polish
    end_step = step_start + n_substeps
    if end_step > total_steps:
        end_step = total_steps

    for r in range(n_rep):
        for c in range(n_ch):
            for i in range(d_ch):
                x_state[r, 0, c, i] = U_start[c, i]

        for step in range(step_start, end_step):
            if step < n_steps:
                frac = step / float(max(n_steps - 1, 1))
                T = T_hi * ((T_lo / T_hi) ** frac)
                gam = gamma_max * frac
            else:
                T = T_lo
                gam = gamma_max

            for t in range(d):
                mz = -1e300
                for m in range(K):
                    v = z_state[r, t, m] / T
                    if v > mz:
                        mz = v
                se = 0.0
                for m in range(K):
                    e = np.exp(z_state[r, t, m] / T - mz)
                    alpha_out[r, t, m] = e
                    se += e
                inv_se = 1.0 / se
                for m in range(K):
                    alpha_out[r, t, m] *= inv_se

            for t in range(d):
                for c in range(n_ch):
                    for i in range(d_ch):
                        for j in range(d_ch):
                            acc = 0.0
                            for m in range(K):
                                acc += alpha_out[r, t, m] * M_gens[m, c, i, j]
                            Mbar[t, c, i, j] = acc

            for t in range(1, d + 1):
                for c in range(n_ch):
                    n2 = 0.0
                    for i in range(d_ch):
                        n2 += x_state[r, t, c, i] * x_state[r, t, c, i]
                    wc = kappa_well * (n2 - 1.0)
                    for i in range(d_ch):
                        fwd = 0.0
                        for j in range(d_ch):
                            fwd += Mbar[t - 1, c, i, j] * x_state[r, t - 1, c, j]
                        if t < d:
                            bwd = 0.0
                            if bwd_on:
                                for j in range(d_ch):
                                    bwd += Mbar[t, c, j, i] * x_state[r, t + 1, c, j]
                        else:
                            bwd = lam_goal * U_goal[c, i]
                        fx[t, c, i] = fwd + bwd - wc * x_state[r, t, c, i]

            for t in range(d):
                for m in range(K):
                    dot = 0.0
                    for c in range(n_ch):
                        for i in range(d_ch):
                            mx = 0.0
                            for j in range(d_ch):
                                mx += M_gens[m, c, i, j] * x_state[r, t, c, j]
                            dot += x_state[r, t + 1, c, i] * mx
                    h_bond[t, m] = dot

            for t in range(1, d + 1):
                for c in range(n_ch):
                    for i in range(d_ch):
                        x_state[r, t, c, i] += dt_x * fx[t, c, i]

            for t in range(d):
                mean_z = 0.0
                for m in range(K):
                    z_state[r, t, m] += dt_z * (h_bond[t, m] + gam * alpha_out[r, t, m] - z_state[r, t, m])
                    mean_z += z_state[r, t, m]
                mean_z /= float(K)
                for m in range(K):
                    z_state[r, t, m] -= mean_z

        # Evaluate current energy and normalized alpha at end of substep batch
        step_eval = max(end_step - 1, 0)
        if step_eval < n_steps:
            frac = step_eval / float(max(n_steps - 1, 1))
            T_ev = T_hi * ((T_lo / T_hi) ** frac)
            gam_ev = gamma_max * frac
        else:
            T_ev = T_lo
            gam_ev = gamma_max

        E_cur = 0.0
        for t in range(d):
            mz = -1e300
            for m in range(K):
                v = z_state[r, t, m] / T_ev
                if v > mz:
                    mz = v
            se = 0.0
            for m in range(K):
                e = np.exp(z_state[r, t, m] / T_ev - mz)
                alpha_out[r, t, m] = e
                se += e
            inv_se = 1.0 / se
            for m in range(K):
                a_tm = alpha_out[r, t, m] * inv_se
                alpha_out[r, t, m] = a_tm
                if a_tm > 1e-30:
                    E_cur += T_ev * a_tm * np.log(a_tm)
                E_cur -= 0.5 * gam_ev * a_tm * a_tm
                dot = 0.0
                for c in range(n_ch):
                    for i in range(d_ch):
                        mx = 0.0
                        for j in range(d_ch):
                            mx += M_gens[m, c, i, j] * x_state[r, t, c, j]
                        dot += x_state[r, t + 1, c, i] * mx
                E_cur -= a_tm * dot
        for t in range(1, d + 1):
            for c in range(n_ch):
                n2 = 0.0
                for i in range(d_ch):
                    n2 += x_state[r, t, c, i] * x_state[r, t, c, i]
                E_cur += 0.25 * kappa_well * (n2 - 1.0) * (n2 - 1.0)
        for c in range(n_ch):
            for i in range(d_ch):
                E_cur -= lam_goal * x_state[r, d, c, i] * U_goal[c, i]
        energy_out[r] = E_cur

    return end_step


@njit(cache=True, nogil=True)
def _amoeba_substeps_nb(
    state,               # (64,) complex128
    s_from_h,            # (16, 32) complex128
    m_from_h,            # (16, 32) complex128
    h_from_s,            # (32, 16) complex128
    h_from_m,            # (32, 16) complex128
    within_reg,          # (16, 2, 2) complex128
    excitability,        # (64,) float64
    cubic,               # (64,) float64
    quintic,             # (64,) float64
    drive,               # (64,) complex128
    lateral_rate,        # float64
    lit_threshold,       # float64
    frozen_field,        # (32,) float64
    field_is_frozen,     # bool
    dt,                  # float64
    noise,               # (n_steps, 2, 64) float64
    noise_size,          # float64
    amp_max,             # float64
    feedforward_gain,    # float64
    feedforward_floor,   # float64
    key_row_norms,       # (32,) float64
    sensory_hidden_scale,# float64
    sensory_fb_scale,    # float64
    mouth_hidden_scale,  # float64
    hidden_mouth_scale,  # float64
    # Intrinsic substrate FHN + power EMA
    refrac,              # (2,) float64 [u, v]
    power_ema,           # (16,) float64
    refrac_mode,         # int64
    refrac_charge,
    refrac_decay,
    refrac_strength,
    refrac_thresh,
    refrac_off_thresh,
    refrac_tau_v,
    refrac_arousal_gain,
    refrac_flux_tau,
    refrac_flux_thresh,
    refrac_flux_gain,
    refrac_freeze,
    # Sensory-onset pulse
    onset_state,         # (2,) float64 [E_sens_ema, r_onset]
    onset_mode,
    onset_ema_tau,
    onset_edge_thresh,
    onset_charge,
    onset_decay,
    onset_inh_thresh,
    onset_strength,
    onset_freeze,
    # Working-context latch wc, branch-commit latch bc, eligibility e_ctx
    wc,                  # (16,) float64
    bc,                  # (16,) float64
    e_ctx,               # (16, 16) float64
    wc_mode,
    wc_well,
    wc_theta,
    wc_write_gain,
    wc_occ_inh,
    wc_lat_inh,
    wc_clear_rate,
    wc_freeze,
    wc_zero_clamp,
    bc_mode,
    bc_write_gain,
    bc_flux_thresh,
    bc_flux_half,
    elig_mode,
    elig_tau,
    elig_kappa,
    elig_active,
    elig_zero_clamp,
    # Directed C2 overlay
    W_seq_c,             # (16, 2, 16, 2) complex128
    W_ctx,               # (16, 16) float64
    seq_scale,
    ctx_gain,
    ctx_min,
    ctx_max,
    # Pacemaker state
    pm_zr,               # (64,) float64
    pm_zi,               # (64,) float64
    pm_phase,            # (1,) float64
    pm_omega,            # float64
    pm_mu,               # float64
    pm_coupling,         # float64
    pm_noise,            # (n_steps, 2, 64) float64
    pm_noise_size,       # float64
    pm_noisy,            # bool
    pm_gate_thresh,      # float64
    pm_gate_width,       # float64
    pm_gate_floor,       # float64
    pm_gate_state,       # (1,) float64
    in_c1_ep,            # bool
):
    n_steps = noise.shape[0]
    n_units = state.shape[0]
    n_sensory = s_from_h.shape[0]
    n_mouth = m_from_h.shape[0]
    first_hidden = n_sensory + n_mouth
    n_hidden = n_units - first_hidden
    n_registers = within_reg.shape[0]
    per_reg = within_reg.shape[1]
    pm_n = pm_zr.shape[0]

    push = np.empty(n_units, dtype=np.complex128)
    power_reg = np.empty(n_registers, dtype=np.float64)
    power_above = np.empty(n_registers, dtype=np.float64)
    flux_pos_reg = np.empty(n_registers, dtype=np.float64)
    lit_ind_reg = np.empty(n_registers, dtype=np.float64)
    inhibition = np.empty(n_hidden, dtype=np.float64)
    key_re = np.empty(n_hidden, dtype=np.float64)
    key_im = np.empty(n_hidden, dtype=np.float64)
    ctx_mod = np.empty(n_registers, dtype=np.float64)
    wc_next = np.empty(n_registers, dtype=np.float64)
    bc_next = np.empty(n_registers, dtype=np.float64)

    rail_safe = (amp_max * (1.0 - 1e-9)) ** 2
    alpha_ema = dt / refrac_flux_tau if refrac_flux_tau > 1e-6 else 1.0
    if alpha_ema > 1.0:
        alpha_ema = 1.0
    alpha_esens = dt / onset_ema_tau if onset_ema_tau > 1e-6 else 1.0
    if alpha_esens > 1.0:
        alpha_esens = 1.0
    inv_elig_tau = (1.0 / elig_tau) if elig_tau > 1e-6 else 0.0
    need_key_sums = (sensory_hidden_scale > 0.0) or (feedforward_gain > 0.0)

    max_gate_c2 = 0.0
    max_refrac_inh = 0.0
    max_onset_inh = 0.0
    max_onset_r = 0.0
    max_flux = 0.0
    sum_flux = 0.0
    max_g_self = 0.0

    for t in range(n_steps):
        # 0a. Pacemaker mean field -> g_roll
        pm_mr = 0.0
        pm_mi = 0.0
        for j in range(pm_n):
            pm_mr += pm_zr[j]
            pm_mi += pm_zi[j]
        pm_mr /= float(pm_n)
        pm_mi /= float(pm_n)

        raw_g = (-pm_mi - pm_gate_thresh) / pm_gate_width
        if raw_g <= 0.0:
            g_roll = pm_gate_floor
        elif raw_g >= 1.0:
            g_roll = 1.0
        else:
            g_roll = pm_gate_floor + (1.0 - pm_gate_floor) * raw_g
        pm_gate_state[0] = g_roll

        eff_seq_scale = 0.0 if in_c1_ep else (seq_scale * g_roll)
        if eff_seq_scale > max_gate_c2:
            max_gate_c2 = eff_seq_scale

        # 0b. Register powers and transition flux Phi(t)
        total_above = 0.0
        flux_t = 0.0
        for m in range(n_registers):
            p = 0.0
            base = first_hidden + m * per_reg
            for u in range(per_reg):
                z = state[base + u]
                p += z.real * z.real + z.imag * z.imag
            power_reg[m] = p
            pa = p - lit_threshold if p > lit_threshold else 0.0
            power_above[m] = pa
            lit_ind_reg[m] = (pa / (pa + 0.25)) if pa > 0.0 else 0.0
            total_above += pa

            pe = power_ema[m]
            diff_p = p - pe
            flux_pos_reg[m] = diff_p if diff_p > 0.0 else 0.0
            flux_t += diff_p if diff_p >= 0.0 else -diff_p
            if not refrac_freeze:
                power_ema[m] = pe + alpha_ema * diff_p

        sum_flux += flux_t
        if flux_t > max_flux:
            max_flux = flux_t

        # 0b-2. Sensory energy E_sens and sensory-onset pulse ODE
        s_pow = 0.0
        for j in range(n_sensory):
            zs = state[j]
            s_pow += zs.real * zs.real + zs.imag * zs.imag
        e_sens = (s_pow / float(n_sensory)) - 1.5
        if e_sens < 0.0:
            e_sens = 0.0

        if onset_mode == 1 and not onset_freeze:
            es_ema = onset_state[0]
            r_on = onset_state[1]
            d_es = e_sens - es_ema - onset_edge_thresh
            if d_es < 0.0:
                d_es = 0.0
            dr_on = onset_charge * d_es * (1.0 - r_on) - onset_decay * r_on
            r_on = r_on + dt * dr_on
            if r_on < 0.0:
                r_on = 0.0
            elif r_on > 1.0:
                r_on = 1.0
            es_ema = es_ema + alpha_esens * (e_sens - es_ema)
            onset_state[0] = es_ema
            onset_state[1] = r_on
            if r_on > max_onset_r:
                max_onset_r = r_on

        # 0f. Flux-gated FHN global homeostat (mode 6)
        if refrac_mode == 6 and not refrac_freeze:
            tot_ind = total_above / (total_above + 0.25) if total_above > 0.0 else 0.0
            u_val = refrac[0]
            v_val = refrac[1]
            v_down = 0.0 if v_val <= 0.0 else (1.0 if v_val >= 1.0 else v_val)
            up_act = tot_ind * (1.0 - v_down)
            phi_ex = flux_t - refrac_flux_thresh
            flux_term = refrac_flux_gain * phi_ex * (1.0 - v_down) if phi_ex > 0.0 else 0.0
            du = (
                refrac_charge * up_act * (1.0 - u_val)
                - (refrac_decay * (1.0 - up_act) + refrac_arousal_gain * e_sens + flux_term) * u_val
            )
            u_val = u_val + dt * du
            if u_val < 0.0:
                u_val = 0.0
            elif u_val > 1.0:
                u_val = 1.0
            u_mid = 0.5 * (refrac_thresh + refrac_off_thresh)
            du_half = 0.5 * (refrac_thresh - refrac_off_thresh)
            if du_half < 1e-4:
                du_half = 1e-4
            gamma_v = 0.04811252243246881 / du_half
            dv = (v_val * (1.0 - v_val) * (v_val - 0.5) + gamma_v * (u_val - u_mid)) / refrac_tau_v
            v_val = v_val + dt * dv
            if v_val < -0.5:
                v_val = -0.5
            elif v_val > 1.5:
                v_val = 1.5
            refrac[0] = u_val
            refrac[1] = v_val

        v_down_clear = 0.0
        vc = refrac[1]
        if vc > 0.5:
            v_down_clear = (vc - 0.5) / 0.5
            if v_down_clear > 1.0:
                v_down_clear = 1.0

        # 0g. Working-context latch wc
        if wc_zero_clamp:
            for m in range(n_registers):
                wc[m] = 0.0
        elif wc_mode == 1 and not wc_freeze:
            w_tot = 0.0
            for m in range(n_registers):
                w_tot += wc[m]
            for m in range(n_registers):
                wm = wc[m]
                w_other = w_tot - wm
                lit_m = lit_ind_reg[m]
                occ_gate = 1.0 - wc_occ_inh * w_other
                if occ_gate < 0.0:
                    occ_gate = 0.0
                i_write = wc_write_gain * lit_m * occ_gate * (1.0 - wm)
                dw = (
                    wc_well * wm * (1.0 - wm) * (wm - wc_theta)
                    - wc_lat_inh * w_other * wm
                    + i_write
                    - wc_clear_rate * v_down_clear * wm
                )
                wn = wm + dt * dw
                if wn < 0.0:
                    wn = 0.0
                elif wn > 1.0:
                    wn = 1.0
                wc_next[m] = wn
            for m in range(n_registers):
                wc[m] = wc_next[m]

        # 0h. Branch-commit latch bc and self-gated continuous ODE eligibility e_ctx
        g_self_t = 0.0
        if bc_mode == 1 and not wc_freeze:
            b_tot = 0.0
            for m in range(n_registers):
                b_tot += bc[m]
            for m in range(n_registers):
                bm = bc[m]
                b_other = b_tot - bm
                fp = flux_pos_reg[m]
                fp_ind = (fp / (fp + bc_flux_half)) if fp > bc_flux_thresh else 0.0
                occ_b = 1.0 - wc_occ_inh * b_other
                if occ_b < 0.0:
                    occ_b = 0.0
                i_write_b = bc_write_gain * g_roll * fp_ind * occ_b * (1.0 - bm)
                db = (
                    wc_well * bm * (1.0 - bm) * (bm - wc_theta)
                    - wc_lat_inh * b_other * bm
                    + i_write_b
                    - (wc_clear_rate * v_down_clear + 0.35 * (1.0 - g_roll)) * bm
                )
                bn = bm + dt * db
                if bn < 0.0:
                    bn = 0.0
                elif bn > 1.0:
                    bn = 1.0
                bc_next[m] = bn
                if db > 0.0:
                    g_self_t += db
            for m in range(n_registers):
                bc[m] = bc_next[m]
            if g_self_t > max_g_self:
                max_g_self = g_self_t

        if elig_zero_clamp:
            for j in range(n_registers):
                for i in range(n_registers):
                    e_ctx[j, i] = 0.0
        elif elig_active and not wc_freeze and elig_mode == 1:
            dec_e = 1.0 - dt * inv_elig_tau
            if dec_e < 0.0:
                dec_e = 0.0
            drive_coeff = dt * elig_kappa * g_self_t
            for j in range(n_registers):
                lj = lit_ind_reg[j]
                for i in range(n_registers):
                    if i == j:
                        e_ctx[j, i] = 0.0
                    else:
                        e_ctx[j, i] = dec_e * e_ctx[j, i] + drive_coeff * lj * wc[i]

        # 1. Stuart-Landau drift + drive + FHN & onset inhibition
        for i in range(n_units):
            z = state[i]
            a2 = z.real * z.real + z.imag * z.imag
            exc_i = excitability[i]
            if i >= first_hidden:
                if refrac_mode == 6 and refrac_strength > 0.0 and not refrac_freeze:
                    v_cur = refrac[1]
                    if v_cur > 0.5:
                        r_inh = refrac_strength * ((v_cur - 0.5) / 0.5)
                        if r_inh > refrac_strength * 1.5:
                            r_inh = refrac_strength * 1.5
                        exc_i -= r_inh
                        if r_inh > max_refrac_inh:
                            max_refrac_inh = r_inh
                if onset_mode == 1 and onset_strength > 0.0 and not onset_freeze:
                    r_on_cur = onset_state[1]
                    if r_on_cur > onset_inh_thresh:
                        o_inh = onset_strength * ((r_on_cur - onset_inh_thresh) / (1.0 - onset_inh_thresh))
                        exc_i -= o_inh
                        if o_inh > max_onset_inh:
                            max_onset_inh = o_inh
            push[i] = (exc_i + cubic[i] * a2 - quintic[i] * a2 * a2) * z + drive[i]

        # 1b. Context-gating modulation from W_ctx @ wc (strictly off during C1 EP)
        if in_c1_ep or wc_zero_clamp or elig_zero_clamp or ctx_gain <= 0.0:
            for j in range(n_registers):
                ctx_mod[j] = 1.0
        else:
            for j in range(n_registers):
                cscore = 0.0
                for k in range(n_registers):
                    if k != j:
                        cscore += W_ctx[j, k] * wc[k]
                mval = 1.0 + 6.0 * ctx_gain * cscore
                if mval < 0.02:
                    mval = 0.02
                elif mval > 3.2:
                    mval = 3.2
                ctx_mod[j] = mval

        # 2. Hermitian body couplings
        if sensory_fb_scale > 0.0:
            for i in range(n_sensory):
                acc = 0j
                for k in range(n_hidden):
                    acc += s_from_h[i, k] * state[first_hidden + k]
                push[i] += sensory_fb_scale * acc

        if mouth_hidden_scale > 0.0:
            for i in range(n_mouth):
                acc = 0j
                for k in range(n_hidden):
                    acc += m_from_h[i, k] * ctx_mod[k // per_reg] * state[first_hidden + k]
                push[n_sensory + i] += mouth_hidden_scale * acc

        if need_key_sums:
            for k in range(n_hidden):
                acc = 0j
                for j in range(n_sensory):
                    acc += h_from_s[k, j] * state[j]
                key_re[k] = acc.real
                key_im[k] = acc.imag
                if sensory_hidden_scale > 0.0:
                    push[first_hidden + k] += sensory_hidden_scale * ctx_mod[k // per_reg] * acc

        if hidden_mouth_scale > 0.0:
            for k in range(n_hidden):
                acc = 0j
                for j in range(n_mouth):
                    acc += h_from_m[k, j] * state[n_sensory + j]
                push[first_hidden + k] += hidden_mouth_scale * acc

        for m in range(n_registers):
            base = first_hidden + m * per_reg
            for a in range(per_reg):
                acc = 0j
                for b in range(per_reg):
                    acc += within_reg[m, a, b] * state[base + b]
                push[base + a] += acc

        # 2b. C2 directed overlay (strictly 0 when eff_seq_scale == 0.0 / in_c1_ep)
        if eff_seq_scale > 0.0:
            for j in range(n_registers):
                if ctx_gain > 0.0:
                    cscore = 0.0
                    for k in range(n_registers):
                        if k != j:
                            cscore += W_ctx[j, k] * wc[k]
                    mval = 1.0 + ctx_gain * cscore
                    if mval < ctx_min:
                        mval = ctx_min
                    elif mval > ctx_max:
                        mval = ctx_max
                    ctx_mod[j] = mval
                else:
                    ctx_mod[j] = 1.0

            for j in range(n_registers):
                scale_j = eff_seq_scale * ctx_mod[j]
                base_j = first_hidden + j * per_reg
                for u in range(per_reg):
                    acc = 0j
                    for i in range(n_registers):
                        if i == j:
                            continue
                        base_i = first_hidden + i * per_reg
                        for v in range(per_reg):
                            w_juv = W_seq_c[j, u, i, v]
                            if w_juv.real != 0.0 or w_juv.imag != 0.0:
                                acc += w_juv * state[base_i + v]
                    push[base_j + u] += scale_j * acc

        # 3. Inhibition
        if field_is_frozen:
            for k in range(n_hidden):
                inhibition[k] = frozen_field[k]
        else:
            for m in range(n_registers):
                inh_m = lateral_rate * (total_above - power_above[m])
                base = m * per_reg
                for u in range(per_reg):
                    inhibition[base + u] = inh_m

        if feedforward_gain > 0.0:
            s_norm = 0.0
            for j in range(n_sensory):
                z = state[j]
                s_norm += z.real * z.real + z.imag * z.imag
            s_norm = math.sqrt(s_norm)
            total_match = 0.0
            for m in range(n_registers):
                match = 0.0
                for u in range(per_reg):
                    k = m * per_reg + u
                    cur = math.sqrt(key_re[k] * key_re[k] + key_im[k] * key_im[k])
                    match += cur / (key_row_norms[k] * s_norm + 1e-12)
                match = match / float(per_reg) - feedforward_floor
                if match > 0.0:
                    total_match += match
            ff_inh = feedforward_gain * total_match
            for k in range(n_hidden):
                inhibition[k] += ff_inh

        # 4. State integration with exact shrinkage
        for i in range(first_hidden):
            state[i] = state[i] + dt * push[i]
        for m in range(n_registers):
            base = first_hidden + m * per_reg
            shrink = math.exp(-dt * inhibition[m * per_reg])
            for u in range(per_reg):
                state[base + u] = (state[base + u] + dt * push[base + u]) * shrink

        # 5. Thermal noise + safety rail
        for i in range(n_units):
            z = state[i] + noise_size * (noise[t, 0, i] + 1j * noise[t, 1, i])
            a2 = z.real * z.real + z.imag * z.imag
            if not (a2 <= rail_safe):
                a = abs(z)
                if a > amp_max:
                    z = z * (amp_max / max(a, 1e-300))
            state[i] = z

        # 6. Step Pacemaker cluster
        new_r = 0.0
        new_i = 0.0
        for j in range(pm_n):
            a = pm_zr[j]
            b = pm_zi[j]
            growth = pm_mu - (a * a + b * b)
            da = growth * a - pm_omega * b + pm_coupling * (pm_mr - a)
            db = growth * b + pm_omega * a + pm_coupling * (pm_mi - b)
            a += dt * da
            b += dt * db
            if pm_noisy:
                a += pm_noise_size * pm_noise[t, 0, j]
                b += pm_noise_size * pm_noise[t, 1, j]
            pm_zr[j] = a
            pm_zi[j] = b
            new_r += a
            new_i += b
        new_r /= float(pm_n)
        new_i /= float(pm_n)
        pm_phase[0] += math.atan2(
            new_i * pm_mr - new_r * pm_mi,
            new_r * pm_mr + new_i * pm_mi,
        )

    mean_flux = sum_flux / float(max(n_steps, 1))
    return max_gate_c2, max_refrac_inh, max_onset_inh, max_onset_r, mean_flux, max_flux, max_g_self


# ---------------------------------------------------------------------------
# Shared-Frame Lie Transport System (d412)
# ---------------------------------------------------------------------------
class SharedFrameLieTransportSystem:
    """Shared-frame (V == U) Lie-group transport on D_T2 = 16 (`Sp2_ch2` or `SO4_ch4`)."""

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
        _require(arm in ARM_SPECS, f"Unknown Lie arm: {arm!r}")
        spec = ARM_SPECS[arm]
        self.arm = arm
        self.tied = bool(tied)
        self.transport = str(spec["transport"])
        self.n_ch = int(spec["n_ch"])
        tmeta = TRANSPORT_META[self.transport]
        self.d_ch = int(tmeta["d_ch"])
        self.gram_R = float(tmeta["gram_R"])
        self.D_t2 = self.n_ch * self.d_ch
        _require(self.D_t2 == D_T2, f"Expected D_T2=16, got {self.D_t2}")
        self.n_symbols = int(n_symbols)
        self.tau = float(tau)
        self.beta = float(beta)
        self.K1 = float(K1)
        self.K2 = float(K2)

        tag = sum((i + 1) * ord(c) for i, c in enumerate(arm))
        self.rng = np.random.default_rng([20261127, 41401, int(n_symbols), int(seed), tag, 1 if self.tied else 0])

        self.U = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))
        self.V = None if self.tied else vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))
        if self.transport == "SO4":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 4)
        else:
            self.R = random_haar_sp2(self.rng, (n_symbols, self.n_ch))

    def clone(self) -> "SharedFrameLieTransportSystem":
        obj = copy.copy(self)
        obj.U = self.U.copy()
        obj.V = None if self.V is None else self.V.copy()
        obj.R = self.R.copy()
        obj.rng = copy.deepcopy(self.rng)
        return obj

    def V_frame(self) -> np.ndarray:
        return self.U if self.tied else self.V

    def materialize_R_real(self, R_sub: np.ndarray | None = None) -> np.ndarray:
        arr = self.R if R_sub is None else R_sub
        if self.transport == "SO4":
            return np.ascontiguousarray(arr, dtype=np.float64)
        return np.ascontiguousarray(c4_to_r8_mat(arr), dtype=np.float64)

    def _pullback_M_to_R(self, gM: np.ndarray) -> np.ndarray:
        return gM if self.transport == "SO4" else r8_grad_to_c4(gM)

    def relax(
        self, g1_idx, g2_idx, y_idx=None, beta: float = 0.0, x_init=None,
        dt: float = PROD_DT, mom: float = PROD_MOM, max_steps: int = PROD_FREE_STEPS, tol: float = PROD_TOL,
    ):
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        B = len(g1)
        ub = np.ascontiguousarray(self.U[g1].reshape(B, self.D_t2), dtype=np.float64)
        Mb = self.materialize_R_real(self.R[g2])
        has_nudge = bool(beta != 0.0 and y_idx is not None)
        Vf = np.ascontiguousarray(self.V_frame().reshape(self.n_symbols, self.D_t2), dtype=np.float64)
        if x_init is None:
            a0 = np.zeros((B, self.D_t2), dtype=np.float64)
            b0 = np.zeros((B, self.D_t2), dtype=np.float64)
        else:
            a0, b0 = [np.ascontiguousarray(x, dtype=np.float64) for x in x_init]
        yi = np.ascontiguousarray(y_idx, dtype=np.int64) if has_nudge else np.zeros(B, dtype=np.int64)
        return _nb_relax_boltz_ep(
            a0, b0, ub, Mb, Vf, yi, self.d_ch, has_nudge, float(beta), self.tau, self.K1, self.K2,
            TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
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

    def adapt_step(self, g1_idx, g2_idx, y_targets, lr_u: float, lr_r: float) -> float:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        yt = np.asarray(y_targets, dtype=np.int64)
        B = len(g1)
        a0, b0, _, _ = self.relax(g1, g2, beta=0.0)
        acc = float(np.mean(self.readout_predict(b0) == yt))

        ap, bp, _, _ = self.relax(g1, g2, y_idx=yt, beta=+self.beta, x_init=(a0, b0))
        am, bm, _, _ = self.relax(g1, g2, y_idx=yt, beta=-self.beta, x_init=(a0, b0))
        ap_c = ap.reshape(B, self.n_ch, self.d_ch)
        am_c = am.reshape(B, self.n_ch, self.d_ch)
        bp_c = bp.reshape(B, self.n_ch, self.d_ch)
        bm_c = bm.reshape(B, self.n_ch, self.d_ch)

        gu_s = -self.K1 * (ap_c - am_c) / (2.0 * self.beta)
        gM_s = -self.K2 * (
            np.einsum("sci,scj->scij", bp_c, ap_c) - np.einsum("sci,scj->scij", bm_c, am_c)
        ) / (2.0 * self.beta)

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
        gV = ((self.tau / (2.0 * float(B))) * ((pp - oh).T @ bp + (pm - oh).T @ bm)).reshape(
            self.n_symbols, self.n_ch, self.d_ch
        )
        gU = (gU_in + gV) if self.tied else gU_in
        gR = self._pullback_M_to_R(gM)

        gU_tan = gU - np.sum(gU * self.U, axis=-1, keepdims=True) * self.U
        self.U = vec_normalize(self.U - float(lr_u) * gU_tan)
        if not self.tied and self.V is not None:
            gV_tan = gV - np.sum(gV * self.V, axis=-1, keepdims=True) * self.V
            self.V = vec_normalize(self.V - float(lr_u) * gV_tan)

        gR_s = gR / self.gram_R
        if self.transport == "SO4":
            gR_tan = 0.5 * (gR_s - self.R @ np.swapaxes(gR_s, -2, -1) @ self.R)
            self.R = polar_retract_so(self.R - float(lr_r) * gR_tan)
        else:
            gQ = project_quaternionic_c4(gR_s)
            Rh_gQ = np.swapaxes(np.conj(self.R), -2, -1) @ gQ
            X = 0.5 * (Rh_gQ - np.swapaxes(np.conj(Rh_gQ), -2, -1))
            self.R = polar_retract_sp2(self.R - float(lr_r) * (self.R @ X))
        return acc


# ---------------------------------------------------------------------------
# AmoebaConfig Dataclass
# ---------------------------------------------------------------------------
@dataclass
class AmoebaConfig:
    # --- Body Topology (d413) ---
    width: int = BODY_WIDTH
    registers: int = BODY_REGISTERS
    per_register: int = UNITS_PER_REGISTER
    dt: float = DT
    temp: float = TEMP
    substeps_per_tick: int = 10
    feedforward_gain: float = 0.6
    feedforward_floor: float = 0.2
    lateral_strength: float = LATERAL_STRENGTH
    lit_threshold: float = LIT_THRESHOLD
    clamp_strength: float = CLAMP
    entry_cap: float = ENTRY_CAP
    amp_max: float = AMP_MAX
    init_ph: float = INIT_PH

    # --- Sensory-Onset Fast Refractory Pulse (d413, onset_mode=1) ---
    onset_mode: int = 1
    onset_ema_tau: float = 0.30
    onset_edge_thresh: float = 0.45
    onset_charge: float = 20.0
    onset_decay: float = 4.5
    onset_inh_thresh: float = 0.15
    onset_strength: float = 22.0

    # --- Flux-Gated FHN Global Homeostat (d413, refrac_mode=6) ---
    refrac_mode: int = 6
    refrac_charge: float = 0.04
    refrac_decay: float = 0.0
    refrac_strength: float = 6.0
    refrac_thresh: float = 0.58
    refrac_off_thresh: float = 0.15
    refrac_tau_v: float = 0.05
    refrac_arousal_gain: float = 4.0
    refrac_flux_tau: float = 0.50
    refrac_flux_thresh: float = 2.0
    refrac_flux_gain: float = 0.45

    # --- Bistable Working-Context & Branch-Commit Latches (d413) ---
    wc_mode: int = 1
    wc_well: float = 0.25
    wc_theta: float = 0.40
    wc_write_gain: float = 1.60
    wc_occ_inh: float = 2.20
    wc_lat_inh: float = 1.00
    wc_clear_rate: float = 0.033

    bc_mode: int = 1
    bc_write_gain: float = 7.00
    bc_flux_thresh: float = 0.20
    bc_flux_half: float = 0.40

    # --- Continuous ODE Eligibility & Centered EP + SR (d413 + d411_v4) ---
    elig_mode: int = 1
    elig_tau: float = 38.0
    elig_kappa: float = 1.0
    elig_lr: float = 1.85
    elig_w_decay: float = 0.01
    gamma_e: float = 0.80
    ep_lr: float = 0.04
    ep_nudge: float = 0.12
    ep_beta: float = 0.002
    t_act: float = 0.50
    ep_steps: int = 80
    ep_settle_gap_steps: int = 50
    ep_settle_cue_steps: int = 220
    ep_settle_max_extra_steps: int = 250
    branch_guard_rad: float = 0.25
    gamma_sr: float = 0.95
    alpha_sr_m: float = 0.22
    alpha_sr_r: float = 0.22
    reval_offline_sweeps: int = 12

    # --- 64-Oscillator Pacemaker (d413) ---
    pm_units: int = PM_UNITS
    pm_mu: float = 25.0
    pm_coupling: float = 5.0
    pm_noise: bool = True
    pm_half_cycle_steps: int = 100
    pm_gate_thresh: float = 0.16
    pm_gate_width: float = 0.14
    pm_gate_floor: float = 0.0
    seq_scale: float = 26.0
    ctx_gain: float = 0.90
    ctx_min: float = 0.45
    ctx_max: float = 1.55
    w_ctx_max: float = 1.0
    w_seq_max: float = 1.0

    # --- Non-Abelian Lie Transport & E_plan Projective Planner (d412) ---
    world_group: str = "E_minus"
    lie_tau: float = 2.5
    lie_lr_u: float = 5.5
    lie_lr_r: float = 15.0
    lie_adapt_sweeps: int = 180
    plan_horizon: int = 3
    plan_n_rep: int = 4
    plan_n_steps: int = 400
    plan_n_polish: int = 40
    plan_substeps_per_tick: int = 260
    plan_T_hi: float = 1.5
    plan_T_lo: float = 0.03
    plan_gamma_max: float = 1.0
    plan_kappa_well: float = 1.5
    plan_lam_goal: float = 2.0
    plan_dt_x: float = 0.08
    plan_dt_z: float = 0.10
    plan_x_init_scale: float = 0.05
    plan_z_init_scale: float = 0.10
    plan_latch_sharpness: float = 0.82
    think_wait_cost: float = 0.0025
    act_thrust_cost: float = 0.0120
    act_commit_ticks: int = 4

    # --- Slow Clock C4 Structural Coupling Dynamics ---
    c4_tau: float = 15.0
    c4_alpha_grow: float = 1.20
    c4_gamma_decay: float = 0.15
    c4_gamma_prune: float = 0.80
    c4_s_target: float = 0.25
    c4_birth_thresh: float = 0.08
    c4_prune_thresh: float = 0.04
    c4_max_edges: int = 240

    def __post_init__(self) -> None:
        _require(self.width > 0 and self.registers > 0 and self.per_register > 0, "Topology dimensions must be > 0")
        _require(math.isfinite(self.dt) and self.dt > 0.0, f"dt must be finite and > 0, got {self.dt!r}")
        _require(self.substeps_per_tick > 0, f"substeps_per_tick must be > 0, got {self.substeps_per_tick!r}")
        _require(math.isfinite(self.c4_tau) and self.c4_tau > 0.0, f"c4_tau must be finite and > 0, got {self.c4_tau!r}")
        _require(math.isfinite(self.elig_tau) and self.elig_tau > 0.0, f"elig_tau must be finite and > 0, got {self.elig_tau!r}")
        _require(math.isfinite(self.t_act) and self.t_act > 0.0, f"t_act must be finite and > 0, got {self.t_act!r}")
        _require(math.isfinite(self.ep_nudge) and self.ep_nudge > 0.0, f"ep_nudge must be finite and > 0, got {self.ep_nudge!r}")
        _require(math.isfinite(self.onset_ema_tau) and self.onset_ema_tau > 0.0, "onset_ema_tau must be > 0")
        _require(math.isfinite(self.refrac_flux_tau) and self.refrac_flux_tau > 0.0, "refrac_flux_tau must be > 0")
        _require(math.isfinite(self.refrac_tau_v) and self.refrac_tau_v > 0.0, "refrac_tau_v must be > 0")
        _require(math.isfinite(self.pm_gate_width) and self.pm_gate_width > 0.0, "pm_gate_width must be > 0")
        _require(self.pm_units >= 2 and self.pm_half_cycle_steps > 0, "Pacemaker dimensions invalid")
        _require(self.ep_settle_max_extra_steps >= 0, "ep_settle_max_extra_steps must be >= 0")
        _require(self.act_commit_ticks >= 1, "act_commit_ticks must be >= 1")
        _require(self.plan_horizon > 0 and self.plan_n_rep > 0 and self.plan_n_steps > 0, "Planner dimensions must be > 0")
        _require(self.c4_max_edges >= 0, "c4_max_edges must be >= 0")
        _require(self.world_group in ("E_minus", "E_plus"), f"Invalid world_group: {self.world_group!r}")


# ---------------------------------------------------------------------------
# Unified Resonant Amoeba Organism
# ---------------------------------------------------------------------------
class UnifiedResonantAmoeba:
    """
    Single continuous-time coupled-oscillator organism driving both headless Stage 2
    confirmatory rungs and the live 3D observatory.
    """

    def __init__(self, seed: int, config: AmoebaConfig | None = None):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else AmoebaConfig()
        cfg = self.cfg
        cfg.__post_init__()
        _require(cfg.width == BODY_WIDTH and cfg.registers == BODY_REGISTERS, "Fixed 16x16 body topology required")

        ss = np.random.SeedSequence([20261127, 41400, self.seed])
        c_struct, c_body, c_pm, c_plan, c_ep = ss.spawn(5)
        self._rng_struct = np.random.default_rng(c_struct)
        self._rng_body = np.random.default_rng(c_body)
        self._rng_pm = np.random.default_rng(c_pm)
        self._rng_plan = np.random.default_rng(c_plan)
        self._rng_ep = np.random.default_rng(c_ep)

        # --- 1. Stuart-Landau Body Matrix C (64x64 Hermitian) & Allowed Bonds ---
        allowed = np.ones((N_BODY, N_BODY), dtype=bool)
        np.fill_diagonal(allowed, False)
        reg_of_h = np.arange(N_HIDDEN) // UNITS_PER_REGISTER
        allowed[FIRST_HIDDEN:, FIRST_HIDDEN:] &= (reg_of_h[:, None] == reg_of_h[None, :])
        allowed[:N_SENSORY, N_SENSORY:FIRST_HIDDEN] = False
        allowed[N_SENSORY:FIRST_HIDDEN, :N_SENSORY] = False
        self.allowed_bonds = allowed

        re_p = self._rng_struct.standard_normal((N_BODY, N_BODY))
        im_p = self._rng_struct.standard_normal((N_BODY, N_BODY))
        U_rand = (re_p + 1j * im_p) / math.sqrt(2.0)
        U_rand = np.triu(U_rand, 1)
        U_rand = U_rand + np.conj(U_rand.T)

        scale = np.zeros((N_BODY, N_BODY), dtype=np.float64)
        scale[:N_SENSORY, FIRST_HIDDEN:] = 0.04 * cfg.init_ph
        scale[FIRST_HIDDEN:, :N_SENSORY] = 0.04 * cfg.init_ph
        scale[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:] = 0.02 * cfg.init_ph
        scale[FIRST_HIDDEN:, N_SENSORY:FIRST_HIDDEN] = 0.02 * cfg.init_ph
        self.c1_audit: dict[str, Any] = {
            "max_refrac_inh_during_ep": 0.0,
            "max_onset_pulse_during_ep": 0.0,
            "max_gate_during_ep": 0.0,
            "max_c4_delta_during_ep": 0.0,
            "ep_grad_rel_err": 0.0,
            "max_hermiticity_error": 0.0,
            "ep_invariant_ok": True,
        }
        self.body_C = np.where(allowed, scale * U_rand, 0.0).astype(np.complex128)
        self._reg_anchor_phases = np.array([(m % 4) * 0.5 * math.pi for m in range(BODY_REGISTERS)], dtype=np.float64)
        self._init_directional_resonance()
        self._enforce_body_coupling_rules()

        self.excitability = np.full(N_BODY, EXCITABILITY_IO, dtype=np.float64)
        self.cubic = np.full(N_BODY, -1.0, dtype=np.float64)
        self.quintic = np.zeros(N_BODY, dtype=np.float64)
        self.excitability[FIRST_HIDDEN:] = EXCITABILITY_HIDDEN
        self.cubic[FIRST_HIDDEN:] = CUBIC_HIDDEN
        self.quintic[FIRST_HIDDEN:] = QUINTIC_HIDDEN

        self.state = 0.5 * (
            self._rng_struct.standard_normal(N_BODY) + 1j * self._rng_struct.standard_normal(N_BODY)
        )
        self.manifold_osc = np.zeros(D_T2, dtype=np.complex128)

        # --- 2. Intrinsics: FHN, Onset Pulse, WC, BC, e_ctx, W_ctx, W_seq ---
        self.refrac = np.zeros(2, dtype=np.float64)
        self.power_ema = np.zeros(BODY_REGISTERS, dtype=np.float64)
        self.onset_state = np.zeros(2, dtype=np.float64)
        self.wc = np.zeros(BODY_REGISTERS, dtype=np.float64)
        self.bc = np.zeros(BODY_REGISTERS, dtype=np.float64)
        self.e_ctx = np.zeros((BODY_REGISTERS, BODY_REGISTERS), dtype=np.float64)
        self.W_ctx = np.zeros((BODY_REGISTERS, BODY_REGISTERS), dtype=np.float64)
        self.W_seq_c = np.zeros(
            (BODY_REGISTERS, UNITS_PER_REGISTER, BODY_REGISTERS, UNITS_PER_REGISTER),
            dtype=np.complex128,
        )
        # Seed mild symmetric sequential ring structure so free-roll & C4 filaments have genuine initial coupling
        for m in range(BODY_REGISTERS):
            nxt = (m + 1) % BODY_REGISTERS
            self.W_seq_c[nxt, 0, m, 0] = 0.03 + 0.0j
            self.W_seq_c[nxt, 1, m, 1] = 0.03 + 0.0j

        # --- 3. 64-Oscillator Pacemaker ---
        self._pm_cycle_steps = 2 * cfg.pm_half_cycle_steps
        turn = 2.0 * math.pi / float(self._pm_cycle_steps)
        self._pm_omega = math.sin(turn) / cfg.dt
        r0 = math.sqrt(cfg.pm_mu + (1.0 - math.cos(turn)) / cfg.dt)
        self.pm_zr = np.full(cfg.pm_units, r0, dtype=np.float64)
        self.pm_zi = np.zeros(cfg.pm_units, dtype=np.float64)
        self.pm_phase = np.array([0.0], dtype=np.float64)
        self.pm_gate_state = np.array([0.0], dtype=np.float64)

        # --- 4. Forward SR (M_SR[4, 32, 32], w_R[32]) & Centered EP Eligibility ---
        self.M_sr = np.broadcast_to(np.eye(SR_DIM, dtype=np.float64), (N_ACTIONS, SR_DIM, SR_DIM)).copy()
        self.w_r = np.zeros(SR_DIM, dtype=np.float64)
        self.elig_ep = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        self._last_z_phasor = np.zeros(SR_DIM, dtype=np.float64)
        self._last_action = 0
        self._last_probs = np.full(N_ACTIONS, 0.25, dtype=np.float64)
        self._has_prev_transition = False
        self._transition_credited = False
        self._sensory_ema_z = np.zeros(SR_DIM, dtype=np.float64)
        self._sensory_coherence = 0.0
        self._coh_streak = 0

        # --- 5. Non-Abelian Lie Transport & E_plan Projective Planner (d412) ---
        self.group_table = make_group_table(cfg.world_group)
        self.generators = np.asarray(PLANNING_GENERATORS[cfg.world_group], dtype=np.int64)
        self.lie_sp2 = SharedFrameLieTransportSystem(
            "Sp2_ch2", n_symbols=32, seed=self.seed, tied=True, tau=cfg.lie_tau,
        )
        self.lie_so4 = SharedFrameLieTransportSystem(
            "SO4_ch4", n_symbols=32, seed=self.seed, tied=True, tau=cfg.lie_tau,
        )
        self._adapt_lie_systems()

        self._interventions: dict[str, Any] = {
            "wc_zero": False,
            "manifold_mode": "matched",
            "elig_zero": False,
        }
        self._active_lie = self._select_lie_system("matched")

        self._plan_step = 0
        self._active_horizon = int(cfg.plan_horizon)
        self._x_plan = np.zeros(
            (cfg.plan_n_rep, cfg.plan_horizon + 1, self._active_lie.n_ch, self._active_lie.d_ch),
            dtype=np.float64,
        )
        self._z_plan = np.zeros((cfg.plan_n_rep, cfg.plan_horizon, N_ACTIONS), dtype=np.float64)
        self._alpha_plan = np.full((cfg.plan_n_rep, cfg.plan_horizon, N_ACTIONS), 0.25, dtype=np.float64)
        self._plan_energies = np.zeros(cfg.plan_n_rep, dtype=np.float64)
        self._reset_planner_buffers(start_sector=0, goal_sector_id=0)

        # --- 6. Behavioral Mode, Viability, Telemetry & C1 Audit Stats ---
        self.step_count = 0
        self.t = 0.0
        self.mode = "think"
        self.viability = 1.0
        self._think_cost_total = 0.0
        self._act_cost_total = 0.0
        self._act_burst_remaining = 0
        self._committed_action = 0
        self._plan_attempts = 0
        self._plan_successes = 0
        self._last_plan_sharpness = 0.25
        self._last_plan_energy = 0.0
        self._last_novelty = 0.0
        self._last_fhn_flux = 0.0
        self._last_max_onset_inh = 0.0
        self._last_max_refrac_inh = 0.0
        self._last_feelers: list[dict[str, Any]] = []
        self._last_obs_phasor = np.zeros(N_SENSORY, dtype=np.float64)

        # --- 7. Slow Clock C4 Candidate Edge Table (<= 240 edges) & 3D Positions ---
        self._c4_edges = self._build_c4_edge_table()
        self._c4_g = np.zeros(len(self._c4_edges), dtype=np.float64)
        self._c4_delta = np.zeros(len(self._c4_edges), dtype=np.float64)
        self._c4_torque = np.zeros(len(self._c4_edges), dtype=np.float64)
        self._c4_active = np.zeros(len(self._c4_edges), dtype=bool)
        self._init_c4_weights()

        self._prev_constellation_intensities = np.zeros(5, dtype=np.float64)
        self._flash_events: list[dict[str, Any]] = []
        self._pos_3d = self._build_3d_positions(self._interventions["manifold_mode"])

    # -----------------------------------------------------------------------
    # Initialization & Cloning Helpers
    # -----------------------------------------------------------------------
    def _select_lie_system(self, manifold_mode: str) -> SharedFrameLieTransportSystem:
        _require(manifold_mode in ("matched", "wrong"), f"Invalid manifold_mode: {manifold_mode!r}")
        if self.cfg.world_group == "E_minus":
            return self.lie_sp2 if manifold_mode == "matched" else self.lie_so4
        return self.lie_so4 if manifold_mode == "matched" else self.lie_sp2

    def _adapt_lie_systems(self) -> None:
        # Full 1-hop Cayley table (1024 pairs for N=32) for clean Sp(2) vs SO(4) convergence
        T = self.group_table
        N = T.shape[0]
        g1 = np.repeat(np.arange(N, dtype=np.int64), N)
        g2 = np.tile(np.arange(N, dtype=np.int64), N)
        yt = T[g1, g2]
        sweeps = int(self.cfg.lie_adapt_sweeps)
        for _ in range(sweeps):
            self.lie_sp2.adapt_step(g1, g2, yt, lr_u=self.cfg.lie_lr_u, lr_r=self.cfg.lie_lr_r)
            self.lie_so4.adapt_step(g1, g2, yt, lr_u=self.cfg.lie_lr_u, lr_r=self.cfg.lie_lr_r)

    def clone(self, new_seed: int | None = None) -> "UnifiedResonantAmoeba":
        """Fast deep clone preserving adapted Lie manifolds and exact body state."""
        obj = copy.deepcopy(self)
        if new_seed is not None:
            obj.seed = int(new_seed)
            ss = np.random.SeedSequence([20261127, 41400, obj.seed])
            c_struct, c_body, c_pm, c_plan, c_ep = ss.spawn(5)
            obj._rng_struct = np.random.default_rng(c_struct)
            obj._rng_body = np.random.default_rng(c_body)
            obj._rng_pm = np.random.default_rng(c_pm)
            obj._rng_plan = np.random.default_rng(c_plan)
            obj._rng_ep = np.random.default_rng(c_ep)
        return obj

    def _enforce_body_coupling_rules(self) -> None:
        C = np.where(self.allowed_bonds, self.body_C, 0.0)
        C = 0.5 * (C + np.conj(C.T))
        sz = np.abs(C)
        big = sz > self.cfg.entry_cap
        if np.any(big):
            C = np.where(big, C * (self.cfg.entry_cap / np.maximum(sz, 1e-300)), C)
        np.fill_diagonal(C, 0.0)
        self.body_C = np.ascontiguousarray(C, dtype=np.complex128)
        self.c1_audit["max_hermiticity_error"] = max(
            float(self.c1_audit["max_hermiticity_error"]),
            float(np.max(np.abs(self.body_C - np.conj(self.body_C.T)))),
        )

    def _body_views(self):
        s_from_h = np.ascontiguousarray(self.body_C[:N_SENSORY, FIRST_HIDDEN:], dtype=np.complex128)
        m_from_h = np.ascontiguousarray(self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:], dtype=np.complex128)
        h_from_s = np.ascontiguousarray(self.body_C[FIRST_HIDDEN:, :N_SENSORY], dtype=np.complex128)
        h_from_m = np.ascontiguousarray(self.body_C[FIRST_HIDDEN:, N_SENSORY:FIRST_HIDDEN], dtype=np.complex128)
        within = np.zeros((BODY_REGISTERS, UNITS_PER_REGISTER, UNITS_PER_REGISTER), dtype=np.complex128)
        for m in range(BODY_REGISTERS):
            b = FIRST_HIDDEN + m * UNITS_PER_REGISTER
            within[m] = self.body_C[b:b + UNITS_PER_REGISTER, b:b + UNITS_PER_REGISTER]
        key_row_norms = np.maximum(np.linalg.norm(h_from_s, axis=1), 1e-12)
        return s_from_h, m_from_h, h_from_s, h_from_m, within, key_row_norms

    def _init_directional_resonance(self) -> None:
        """
        Wire 4 directional sensory/hidden/motor quadrature banks (goal, nutrient,
        toxin-repulsion, holonomy-context) with exact push-pull phase anchoring.
        """
        bank_offsets = (
            [0.30 * (k - 1.5) + 0.14 for k in range(4)],
            [0.30 * (k - 1.5) + 0.14 for k in range(4)],
            [0.30 * (k - 1.5) - 0.08 for k in range(4)],
            [0.0 for _ in range(4)],
        )
        w_sh_banks = (0.26, 0.09, 0.12, 0.02)
        w_mh_banks = (0.48, 0.24, 0.24, 0.08)

        for m in range(BODY_REGISTERS):
            bank = m // 4
            d_dir = m % 4
            psi_m = float(self._reg_anchor_phases[m])
            act_target = d_dir if bank != 2 else ((d_dir + 2) % 4)
            h0 = FIRST_HIDDEN + 2 * m
            h1 = h0 + 1
            s_base = 4 * bank
            w_sh = w_sh_banks[bank]
            w_mh = w_mh_banks[bank]

            for k in range(4):
                s_idx = s_base + k
                off_k = bank_offsets[bank][k]
                c_sh = w_sh * np.exp(-1j * off_k)
                self.body_C[h0, s_idx] += c_sh
                self.body_C[s_idx, h0] += np.conj(c_sh)

            for o in range(N_MOTOR):
                m_idx = N_SENSORY + o
                c_mh = w_mh * np.exp(1j * (ACTION_CODES[act_target, o] - psi_m))
                self.body_C[m_idx, h0] += c_mh
                self.body_C[h0, m_idx] += np.conj(c_mh)
                self.body_C[m_idx, h1] += 0.35 * c_mh
                self.body_C[h1, m_idx] += np.conj(0.35 * c_mh)

            self.body_C[h0, h1] += 0.25
            self.body_C[h1, h0] += 0.25

    def _hidden_anchor_drive(self, occluded: bool = False) -> np.ndarray:
        drv = np.zeros(N_BODY, dtype=np.complex128)
        base_amp = 1.10
        wc_eff = np.zeros(BODY_REGISTERS, dtype=np.float64) if self._interventions["wc_zero"] else self.wc
        for m in range(BODY_REGISTERS):
            psi_m = float(self._reg_anchor_phases[m])
            if self._interventions["wc_zero"] or self._interventions["elig_zero"]:
                cmod = 1.0
            else:
                cscore = float(np.dot(self.W_ctx[m], wc_eff) - self.W_ctx[m, m] * wc_eff[m])
                cmod = float(np.clip(1.0 + 6.0 * self.cfg.ctx_gain * cscore, 0.02, 2.5))
            if occluded and not self._interventions["wc_zero"]:
                cmod *= float(1.0 + 0.65 * wc_eff[m])
            drv[FIRST_HIDDEN + 2 * m] = (base_amp * cmod) * np.exp(1j * psi_m)
        return drv

    def _mouth_continuous_dir(self, state_vec: np.ndarray | None = None) -> np.ndarray:
        st = self.state if state_vec is None else state_vec
        m_state = st[N_SENSORY:FIRST_HIDDEN]
        proj = np.maximum(0.0, np.real(_ACTION_BASIS_C.conj() @ m_state))
        dv = proj @ GENERATOR_DIRS
        nrm = float(np.linalg.norm(dv))
        if nrm > 1e-8:
            return dv / nrm
        _, probs = self.mouth_action_costs_and_probs(st)
        dv2 = probs @ GENERATOR_DIRS
        nrm2 = float(np.linalg.norm(dv2))
        if nrm2 > 1e-8:
            return dv2 / nrm2
        return GENERATOR_DIRS[int(np.argmax(probs))].copy()

    def _effective_plan_horizon(self, sector_id: int, goal_sector_id: int) -> int:
        sx, sy = coset_to_grid_gray(sector_id)
        gx, gy = coset_to_grid_gray(goal_sector_id)
        mdist = abs(sx - gx) + abs(sy - gy)
        if mdist == 1:
            return 1
        if mdist == 0 or (mdist % 2 == 0):
            return min(int(self.cfg.plan_horizon), 2)
        return min(int(self.cfg.plan_horizon), 3)

    def _lie_spatial_dir(self, sector_id: int) -> np.ndarray:
        lie = self._active_lie
        best_r = int(np.argmin(self._plan_energies))
        x1 = self._x_plan[best_r, 1].reshape(D_T2)
        U_flat = lie.U.reshape(lie.n_symbols, D_T2)
        logits = lie.tau * (U_flat @ x1)
        logits -= np.max(logits)
        p32 = np.exp(logits)
        p32 /= np.sum(p32)
        p16 = p32[:16] + p32[16:]
        sx, sy = coset_to_grid_gray(sector_id)
        dv = np.zeros(2, dtype=np.float64)
        for c in range(16):
            cx, cy = coset_to_grid_gray(c)
            dx, dy = cx - sx, cy - sy
            if abs(dx) + abs(dy) == 1:
                dv[0] += float(p16[c]) * float(dx)
                dv[1] += float(p16[c]) * float(dy)
        nrm = float(np.linalg.norm(dv))
        if nrm > 1e-8:
            return dv / nrm
        return np.zeros(2, dtype=np.float64)

    def _reset_planner_buffers(self, start_sector: int = 0, goal_sector_id: int | None = None) -> None:
        cfg = self.cfg
        lie = self._active_lie
        R = cfg.plan_n_rep
        d = cfg.plan_horizon if goal_sector_id is None else self._effective_plan_horizon(start_sector, goal_sector_id)
        self._active_horizon = int(d)
        n_ch, d_ch = lie.n_ch, lie.d_ch
        self._x_plan = np.zeros((R, d + 1, n_ch, d_ch), dtype=np.float64)
        self._x_plan[:, 0] = lie.U[start_sector % lie.n_symbols]
        self._x_plan[:, 1:] = cfg.plan_x_init_scale * self._rng_plan.standard_normal((R, d, n_ch, d_ch))
        self._z_plan = cfg.plan_z_init_scale * self._rng_plan.standard_normal((R, d, N_ACTIONS))
        self._alpha_plan = np.full((R, d, N_ACTIONS), 1.0 / float(N_ACTIONS), dtype=np.float64)
        self._plan_energies = np.zeros(R, dtype=np.float64)
        self._plan_step = 0

    def _build_3d_positions(self, manifold_mode: str) -> np.ndarray:
        pos = np.zeros((N_TOTAL, 3), dtype=np.float64)
        # 0..15 sensory: anterior ring
        for j in range(N_SENSORY):
            a = 2.0 * math.pi * j / float(N_SENSORY)
            pos[j] = [2.2 * math.cos(a), 0.3 * math.sin(2.0 * a), 3.2 + 0.35 * math.sin(a)]
        # 16..31 motor: posterior ring
        for o in range(N_MOTOR):
            a = 2.0 * math.pi * o / float(N_MOTOR)
            pos[N_SENSORY + o] = [2.2 * math.cos(a), -0.3 * math.sin(2.0 * a), -3.2 - 0.35 * math.sin(a)]
        # 32..63 hidden: 16 register pairs on Fibonacci sphere r=2.4
        golden = math.pi * (3.0 - math.sqrt(5.0))
        for m in range(BODY_REGISTERS):
            y_c = 1.0 - (2.0 * (m + 0.5) / float(BODY_REGISTERS))
            r_xy = math.sqrt(max(0.0, 1.0 - y_c * y_c))
            theta = golden * m
            cx, cy, cz = 2.4 * r_xy * math.cos(theta), 2.4 * y_c, 2.4 * r_xy * math.sin(theta)
            tx, tz = -math.sin(theta), math.cos(theta)
            pos[FIRST_HIDDEN + 2 * m] = [cx - 0.25 * tx, cy, cz - 0.25 * tz]
            pos[FIRST_HIDDEN + 2 * m + 1] = [cx + 0.25 * tx, cy, cz + 0.25 * tz]
        # 64..79 manifold crown: 2x8 quaternionic rings (Sp2) vs 4x4 orthogonal tetrahedra (SO4)
        is_sp2 = ((self.cfg.world_group == "E_minus" and manifold_mode == "matched")
                  or (self.cfg.world_group == "E_plus" and manifold_mode == "wrong"))
        if is_sp2:
            for c in range(2):
                x_off = -1.1 if c == 0 else 1.1
                for k in range(8):
                    ang = 2.0 * math.pi * k / 8.0
                    pos[MANIFOLD_START + 8 * c + k] = [
                        x_off + 0.65 * math.cos(ang),
                        2.8 + 0.25 * math.sin(2.0 * ang),
                        0.65 * math.sin(ang),
                    ]
        else:
            tet = np.array([
                [1.0, 1.0, 1.0],
                [1.0, -1.0, -1.0],
                [-1.0, 1.0, -1.0],
                [-1.0, -1.0, 1.0],
            ], dtype=np.float64) * 0.38
            centers = [[-1.2, 2.8, -1.0], [1.2, 2.8, -1.0], [-1.2, 2.8, 1.0], [1.2, 2.8, 1.0]]
            for c in range(4):
                for k in range(4):
                    pos[MANIFOLD_START + 4 * c + k] = np.array(centers[c]) + tet[k]
        # 80..143 pacemaker: ventral torus at y=-2.6
        for p in range(PM_UNITS):
            phi = 2.0 * math.pi * (p % 16) / 16.0
            psi = 2.0 * math.pi * (p // 16) / 4.0
            r_maj, r_min = 1.25, 0.35
            pos[PM_START + p] = [
                (r_maj + r_min * math.cos(psi)) * math.cos(phi),
                -2.6 + r_min * math.sin(psi),
                (r_maj + r_min * math.cos(psi)) * math.sin(phi),
            ]
        return pos

    def _build_c4_edge_table(self) -> list[tuple[int, int, int]]:
        """Deterministic <=240 candidate filament table: (i, j, role_constellation)."""
        edges: list[tuple[int, int, int]] = []
        seen: set[tuple[int, int]] = set()

        def _add(i: int, j: int, cid: int) -> None:
            a, b = (i, j) if i < j else (j, i)
            if a == b or (a, b) in seen or len(edges) >= self.cfg.c4_max_edges:
                return
            seen.add((a, b))
            edges.append((a, b, cid))

        # 1. Within-register pairs (16 edges, role=0 memory)
        for m in range(BODY_REGISTERS):
            _add(FIRST_HIDDEN + 2 * m, FIRST_HIDDEN + 2 * m + 1, 0)

        # 2. Top sensory <-> hidden key bonds (48 edges: 3 per register, role=0/2)
        for m in range(BODY_REGISTERS):
            h_idx = FIRST_HIDDEN + 2 * m
            mags = np.abs(self.body_C[:N_SENSORY, h_idx])
            top_s = np.argsort(-mags)[:3]
            for s in top_s:
                _add(int(s), h_idx, 0)

        # 3. Hidden <-> motor answer bonds (48 edges: 3 per register, role=0 memory)
        for m in range(BODY_REGISTERS):
            h_idx = FIRST_HIDDEN + 2 * m + 1
            for k in range(3):
                m_idx = N_SENSORY + ((m + k * 5) % N_MOTOR)
                _add(h_idx, m_idx, 0)

        # 4. Hidden <-> hidden working-context/sequential bonds (64 edges, role=1 working_context / 3 eligibility)
        for m in range(BODY_REGISTERS):
            u0 = FIRST_HIDDEN + 2 * m
            _add(u0, FIRST_HIDDEN + 2 * ((m + 1) % BODY_REGISTERS), 1)
            _add(u0, FIRST_HIDDEN + 2 * ((m + 3) % BODY_REGISTERS), 1)
            _add(u0 + 1, FIRST_HIDDEN + 2 * ((m + 5) % BODY_REGISTERS) + 1, 3)
            _add(u0 + 1, FIRST_HIDDEN + 2 * ((m + 7) % BODY_REGISTERS), 3)

        # 5. Hidden <-> manifold & manifold <-> manifold bonds (64 edges, role=4 projective_rollout)
        for m in range(BODY_REGISTERS):
            _add(FIRST_HIDDEN + 2 * m, MANIFOLD_START + m, 4)
            _add(MANIFOLD_START + m, MANIFOLD_START + ((m + 1) % D_T2), 4)
            _add(MANIFOLD_START + m, N_SENSORY + m, 4)
            _add(PM_START + m * 4, MANIFOLD_START + m, 4)

        edges.sort(key=lambda t: (t[0], t[1]))
        return edges[:self.cfg.c4_max_edges]

    def _init_c4_weights(self) -> None:
        for idx, (i, j, _) in enumerate(self._c4_edges):
            c_mag = abs(self.body_C[i, j]) if (i < N_BODY and j < N_BODY) else 0.12
            val = float(np.clip(0.15 + 0.5 * c_mag, 0.09, 0.45))
            self._c4_g[idx] = val
            self._c4_active[idx] = val >= self.cfg.c4_birth_thresh

    # -----------------------------------------------------------------------
    # Phasor & Mouth Helpers
    # -----------------------------------------------------------------------
    @staticmethod
    def sensory_phasor_features(phi_in: np.ndarray) -> np.ndarray:
        """Normalized boundary phasor z in R^{32}, ||z||_2 = 1."""
        inv_s = 1.0 / math.sqrt(float(N_SENSORY))
        z = np.empty(SR_DIM, dtype=np.float64)
        z[:N_SENSORY] = np.cos(phi_in) * inv_s
        z[N_SENSORY:] = np.sin(phi_in) * inv_s
        return z

    def mouth_action_costs_and_probs(self, state_vec: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
        st = self.state if state_vec is None else state_vec
        th_m = np.angle(st[N_SENSORY:FIRST_HIDDEN])
        costs = np.sum(1.0 - np.cos(th_m[None, :] - ACTION_CODES), axis=1)
        sc = -(costs - np.min(costs)) / self.cfg.t_act
        ex = np.exp(sc)
        probs = ex / np.sum(ex)
        return costs, probs

    def register_powers(self) -> np.ndarray:
        h = self.state[FIRST_HIDDEN:].reshape(BODY_REGISTERS, UNITS_PER_REGISTER)
        return np.sum(h.real * h.real + h.imag * h.imag, axis=1)

    # -----------------------------------------------------------------------
    # Sub-step Integration Helper & C1 EP Contrast + SG4 Audit
    # -----------------------------------------------------------------------
    def _run_body_window(
        self,
        n_steps: int,
        cue_phases: np.ndarray | None,
        drive_override: np.ndarray | None = None,
        sensory_hidden_scale: float = 1.0,
        sensory_fb_scale: float = 0.0,
        mouth_hidden_scale: float = 0.0,
        hidden_mouth_scale: float = 0.0,
        feedforward_gain: float | None = None,
        frozen_field: np.ndarray | None = None,
        refrac_freeze: bool = False,
        onset_freeze: bool = False,
        wc_freeze: bool = False,
        elig_active: bool = True,
        in_c1_ep: bool = False,
        noise_rng: np.random.Generator | None = None,
        pm_rng: np.random.Generator | None = None,
    ) -> dict[str, float]:
        cfg = self.cfg
        n_rng = self._rng_body if noise_rng is None else noise_rng
        p_rng = self._rng_pm if pm_rng is None else pm_rng

        drive = np.zeros(N_BODY, dtype=np.complex128)
        if cue_phases is not None:
            drive[:N_SENSORY] = cfg.clamp_strength * np.exp(1j * np.asarray(cue_phases, dtype=np.float64))
        if drive_override is not None:
            drive += drive_override

        noise = n_rng.standard_normal((n_steps, 2, N_BODY))
        pm_noise = p_rng.standard_normal((n_steps, 2, cfg.pm_units)) if cfg.pm_noise else np.zeros(
            (n_steps, 2, cfg.pm_units), dtype=np.float64
        )
        noise_size = math.sqrt(2.0 * cfg.temp * cfg.dt)
        pm_noise_size = noise_size

        s_from_h, m_from_h, h_from_s, h_from_m, within, key_row_norms = self._body_views()
        ff_gain = cfg.feedforward_gain if feedforward_gain is None else float(feedforward_gain)
        ff_arr = np.zeros(N_HIDDEN, dtype=np.float64) if frozen_field is None else np.ascontiguousarray(frozen_field, dtype=np.float64)

        max_gate_c2, max_r_inh, max_o_inh, max_o_r, mean_flux, max_flux, max_g_self = _amoeba_substeps_nb(
            self.state, s_from_h, m_from_h, h_from_s, h_from_m, within,
            self.excitability, self.cubic, self.quintic, drive,
            2.0 * cfg.lateral_strength, cfg.lit_threshold,
            ff_arr, bool(frozen_field is not None),
            cfg.dt, noise, noise_size, cfg.amp_max,
            ff_gain, cfg.feedforward_floor, key_row_norms,
            float(sensory_hidden_scale), float(sensory_fb_scale),
            float(mouth_hidden_scale), float(hidden_mouth_scale),
            self.refrac, self.power_ema,
            int(cfg.refrac_mode), cfg.refrac_charge, cfg.refrac_decay, cfg.refrac_strength,
            cfg.refrac_thresh, cfg.refrac_off_thresh, cfg.refrac_tau_v,
            cfg.refrac_arousal_gain, cfg.refrac_flux_tau, cfg.refrac_flux_thresh, cfg.refrac_flux_gain,
            bool(refrac_freeze),
            self.onset_state, int(cfg.onset_mode), cfg.onset_ema_tau, cfg.onset_edge_thresh,
            cfg.onset_charge, cfg.onset_decay, cfg.onset_inh_thresh, cfg.onset_strength,
            bool(onset_freeze),
            self.wc, self.bc, self.e_ctx,
            int(cfg.wc_mode), cfg.wc_well, cfg.wc_theta, cfg.wc_write_gain,
            cfg.wc_occ_inh, cfg.wc_lat_inh, cfg.wc_clear_rate,
            bool(wc_freeze), bool(self._interventions["wc_zero"]),
            int(cfg.bc_mode), cfg.bc_write_gain, cfg.bc_flux_thresh, cfg.bc_flux_half,
            int(cfg.elig_mode), cfg.elig_tau, cfg.elig_kappa,
            bool(elig_active), bool(self._interventions["elig_zero"]),
            self.W_seq_c, self.W_ctx,
            float(cfg.seq_scale), float(cfg.ctx_gain), float(cfg.ctx_min), float(cfg.ctx_max),
            self.pm_zr, self.pm_zi, self.pm_phase,
            float(self._pm_omega), float(cfg.pm_mu), float(cfg.pm_coupling),
            pm_noise, pm_noise_size, bool(cfg.pm_noise),
            float(cfg.pm_gate_thresh), float(cfg.pm_gate_width), float(cfg.pm_gate_floor),
            self.pm_gate_state, bool(in_c1_ep),
        )
        return {
            "max_gate_c2": float(max_gate_c2),
            "max_refrac_inh": float(max_r_inh),
            "max_onset_inh": float(max_o_inh),
            "max_onset_r": float(max_o_r),
            "mean_flux": float(mean_flux),
            "max_flux": float(max_flux),
            "max_g_self": float(max_g_self),
        }

    def _current_frozen_inhibition(self) -> np.ndarray:
        p = self.register_powers()
        pa = np.maximum(0.0, p - self.cfg.lit_threshold)
        tot = float(np.sum(pa))
        lat = 2.0 * self.cfg.lateral_strength * (tot - pa)
        inh = np.repeat(lat, UNITS_PER_REGISTER)
        if self.cfg.feedforward_gain > 0.0:
            s_norm = float(np.linalg.norm(self.state[:N_SENSORY]))
            h_from_s = self.body_C[FIRST_HIDDEN:, :N_SENSORY]
            key_norms = np.maximum(np.linalg.norm(h_from_s, axis=1), 1e-12)
            dot_s = np.abs(h_from_s @ self.state[:N_SENSORY]) / (key_norms * s_norm + 1e-12)
            match = np.mean(dot_s.reshape(BODY_REGISTERS, UNITS_PER_REGISTER), axis=1) - self.cfg.feedforward_floor
            ff_inh = self.cfg.feedforward_gain * float(np.sum(np.maximum(0.0, match)))
            inh += ff_inh
        return inh

    def _settle_sg4_quiet(
        self,
        cue_phases: np.ndarray | None,
        *,
        refrac_freeze: bool = False,
        onset_freeze: bool = False,
        noise_rng: np.random.Generator,
        pm_rng: np.random.Generator,
    ) -> None:
        cfg = self.cfg
        if cfg.ep_settle_gap_steps > 0:
            self._run_body_window(
                cfg.ep_settle_gap_steps, cue_phases=None,
                sensory_hidden_scale=0.0, sensory_fb_scale=0.0,
                mouth_hidden_scale=0.0, hidden_mouth_scale=0.0,
                feedforward_gain=0.0,
                refrac_freeze=refrac_freeze, onset_freeze=onset_freeze,
                wc_freeze=True, elig_active=False, in_c1_ep=True,
                noise_rng=noise_rng, pm_rng=pm_rng,
            )
        if cfg.ep_settle_cue_steps > 0:
            self._run_body_window(
                cfg.ep_settle_cue_steps, cue_phases=cue_phases,
                sensory_hidden_scale=1.0 if cue_phases is not None else 0.0,
                sensory_fb_scale=0.0,
                mouth_hidden_scale=1.0, hidden_mouth_scale=1.0,
                feedforward_gain=cfg.feedforward_gain,
                refrac_freeze=refrac_freeze, onset_freeze=onset_freeze,
                wc_freeze=True, elig_active=False, in_c1_ep=True,
                noise_rng=noise_rng, pm_rng=pm_rng,
            )
        extra_done = 0
        max_extra = int(cfg.ep_settle_max_extra_steps)
        while extra_done < max_extra and (
            self.onset_state[1] > 0.5 * cfg.onset_inh_thresh or self.refrac[1] > 0.45
        ):
            chunk = min(20, max_extra - extra_done)
            self._run_body_window(
                chunk, cue_phases=cue_phases,
                sensory_hidden_scale=1.0 if cue_phases is not None else 0.0,
                sensory_fb_scale=0.0,
                mouth_hidden_scale=1.0, hidden_mouth_scale=1.0,
                feedforward_gain=cfg.feedforward_gain,
                refrac_freeze=refrac_freeze, onset_freeze=onset_freeze,
                wc_freeze=True, elig_active=False, in_c1_ep=True,
                noise_rng=noise_rng, pm_rng=pm_rng,
            )
            extra_done += chunk

    def _record_ep_audit(self, ep_res: dict[str, Any], rel_err: float | None = None) -> None:
        self.c1_audit["max_refrac_inh_during_ep"] = max(
            float(self.c1_audit["max_refrac_inh_during_ep"]),
            float(ep_res["max_refrac_inh_during_ep"]),
        )
        self.c1_audit["max_onset_pulse_during_ep"] = max(
            float(self.c1_audit["max_onset_pulse_during_ep"]),
            float(ep_res["max_onset_pulse_during_ep"]),
        )
        self.c1_audit["max_gate_during_ep"] = max(
            float(self.c1_audit["max_gate_during_ep"]),
            float(ep_res["max_gate_during_ep"]),
        )
        self.c1_audit["max_c4_delta_during_ep"] = max(
            float(self.c1_audit["max_c4_delta_during_ep"]),
            float(ep_res.get("max_c4_delta_during_ep", 0.0)),
        )
        if rel_err is not None:
            self.c1_audit["ep_grad_rel_err"] = max(
                float(self.c1_audit["ep_grad_rel_err"]),
                float(rel_err),
            )
        herm_err = float(np.max(np.abs(self.body_C - np.conj(self.body_C.T))))
        self.c1_audit["max_hermiticity_error"] = max(
            float(self.c1_audit["max_hermiticity_error"]),
            herm_err,
        )
        self.c1_audit["ep_invariant_ok"] = bool(
            self.c1_audit["max_refrac_inh_during_ep"] == 0.0
            and self.c1_audit["max_onset_pulse_during_ep"] == 0.0
            and self.c1_audit["max_gate_during_ep"] == 0.0
            and self.c1_audit["max_c4_delta_during_ep"] == 0.0
            and self.c1_audit["ep_grad_rel_err"] <= 1e-12
            and self.c1_audit["max_hermiticity_error"] <= 1e-12
        )

    def ep_measure_contrast(
        self,
        phi_in: np.ndarray,
        action_idx: int,
        probs: np.ndarray | None = None,
        *,
        refrac_freeze: bool = False,
        onset_freeze: bool = False,
        noise_seed: int | None = None,
        run_sg4_settle: bool = True,
    ) -> dict[str, Any]:
        """
        Compute exact centered two-phase Boltzmann EP gradient on a cloned working state,
        preceded by SG4 pre-EP settle (silent gap + constant cue settle) and with C2/C4 off.
        """
        cfg = self.cfg
        work = self.clone()
        base_seed = int(self._rng_ep.integers(0, 2**31 - 1)) if noise_seed is None else int(noise_seed)

        if run_sg4_settle:
            settle_rng = np.random.default_rng([20261127, 41411, base_seed])
            settle_pm = np.random.default_rng([20261127, 41412, base_seed])
            work._settle_sg4_quiet(
                phi_in,
                refrac_freeze=refrac_freeze,
                onset_freeze=onset_freeze,
                noise_rng=settle_rng,
                pm_rng=settle_pm,
            )

        if probs is None:
            _, probs = work.mouth_action_costs_and_probs()
        else:
            probs = np.asarray(probs, dtype=np.float64)

        v_cent = np.exp(1j * ACTION_CODES[int(action_idx)]) - np.sum(
            probs[:, None] * np.exp(1j * ACTION_CODES), axis=0
        )
        frozen = work._current_frozen_inhibition()

        # Paired + and - EP phases with identical noise trajectory for variance cancellation
        work_p = work.clone()
        work_m = work.clone()
        drive_p = np.zeros(N_BODY, dtype=np.complex128)
        drive_m = np.zeros(N_BODY, dtype=np.complex128)
        drive_p[N_SENSORY:FIRST_HIDDEN] = +cfg.ep_nudge * v_cent
        drive_m[N_SENSORY:FIRST_HIDDEN] = -cfg.ep_nudge * v_cent

        wp = work_p._run_body_window(
            cfg.ep_steps, cue_phases=phi_in, drive_override=drive_p,
            sensory_hidden_scale=1.0, sensory_fb_scale=1.0,
            mouth_hidden_scale=1.0, hidden_mouth_scale=1.0,
            feedforward_gain=0.0, frozen_field=frozen,
            refrac_freeze=refrac_freeze, onset_freeze=onset_freeze,
            wc_freeze=True, elig_active=False, in_c1_ep=True,
            noise_rng=np.random.default_rng([20261127, 41421, base_seed]),
            pm_rng=np.random.default_rng([20261127, 41422, base_seed]),
        )
        wm = work_m._run_body_window(
            cfg.ep_steps, cue_phases=phi_in, drive_override=drive_m,
            sensory_hidden_scale=1.0, sensory_fb_scale=1.0,
            mouth_hidden_scale=1.0, hidden_mouth_scale=1.0,
            feedforward_gain=0.0, frozen_field=frozen,
            refrac_freeze=refrac_freeze, onset_freeze=onset_freeze,
            wc_freeze=True, elig_active=False, in_c1_ep=True,
            noise_rng=np.random.default_rng([20261127, 41421, base_seed]),
            pm_rng=np.random.default_rng([20261127, 41422, base_seed]),
        )

        # Pair correlations at end of EP settle
        corr_p = np.outer(work_p.state, np.conj(work_p.state))
        corr_m = np.outer(work_m.state, np.conj(work_m.state))
        max_disp = float(max(
            np.max(np.abs(work_p.state[N_SENSORY:] - work.state[N_SENSORY:])),
            np.max(np.abs(work_m.state[N_SENSORY:] - work.state[N_SENSORY:])),
        ))

        if self._interventions["elig_zero"]:
            grad = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        else:
            grad = (corr_p - corr_m) / (2.0 * cfg.ep_nudge * cfg.t_act)
            grad = np.where(self.allowed_bonds, grad, 0.0)
            grad = 0.5 * (grad + np.conj(grad.T))
            np.fill_diagonal(grad, 0.0)

        max_refrac_inh = max(wp["max_refrac_inh"], wm["max_refrac_inh"])
        max_onset_inh = max(wp["max_onset_inh"], wm["max_onset_inh"])
        max_gate_c2 = max(wp["max_gate_c2"], wm["max_gate_c2"])
        return {
            "grad": grad,
            "max_disp": max_disp,
            "max_refrac_inh_during_ep": float(max_refrac_inh),
            "max_onset_pulse_during_ep": float(max_onset_inh),
            "max_gate_during_ep": float(max_gate_c2),
            "max_c4_delta_during_ep": 0.0,
        }

    def audit_c1_ep_invariance(self, phi_in: np.ndarray | None = None, action_idx: int = 0) -> dict[str, Any]:
        """Verify SG4 + C1 EP-exclusion: active vs frozen homeostat produces <= 1e-12 rel err."""
        phi = self._last_obs_phasor if phi_in is None else np.asarray(phi_in, dtype=np.float64)
        probe_seed = 9001 + self.seed

        # Execute SG4 pre-EP settle once before comparing active vs frozen C1 EP window
        settled = self.clone()
        settle_rng = np.random.default_rng([20261127, 41411, probe_seed])
        settle_pm = np.random.default_rng([20261127, 41412, probe_seed])
        settled._settle_sg4_quiet(
            phi,
            refrac_freeze=False,
            onset_freeze=False,
            noise_rng=settle_rng,
            pm_rng=settle_pm,
        )

        res_act = settled.ep_measure_contrast(
            phi, action_idx, refrac_freeze=False, onset_freeze=False, noise_seed=probe_seed, run_sg4_settle=False,
        )
        res_frz = settled.ep_measure_contrast(
            phi, action_idx, refrac_freeze=True, onset_freeze=True, noise_seed=probe_seed, run_sg4_settle=False,
        )
        g_a = res_act["grad"]
        g_f = res_frz["grad"]
        rel_err = float(np.linalg.norm(g_a - g_f) / (np.linalg.norm(g_f) + 1e-12))
        self._record_ep_audit(res_act, rel_err=rel_err)
        herm_err = float(np.max(np.abs(self.body_C - np.conj(self.body_C.T))))
        ok = bool(
            res_act["max_refrac_inh_during_ep"] == 0.0
            and res_act["max_onset_pulse_during_ep"] == 0.0
            and res_act["max_gate_during_ep"] == 0.0
            and res_act["max_c4_delta_during_ep"] == 0.0
            and rel_err <= 1e-12
            and herm_err <= 1e-12
        )
        return {
            "max_refrac_inh_during_ep": float(res_act["max_refrac_inh_during_ep"]),
            "max_onset_pulse_during_ep": float(res_act["max_onset_pulse_during_ep"]),
            "max_gate_during_ep": float(res_act["max_gate_during_ep"]),
            "max_c4_delta_during_ep": float(res_act["max_c4_delta_during_ep"]),
            "ep_grad_rel_err": rel_err,
            "max_hermiticity_error": herm_err,
            "ep_invariant_ok": ok,
        }

    # -----------------------------------------------------------------------
    # Forward SR (M_SR[a], w_R) & Offline Revaluation
    # -----------------------------------------------------------------------
    def _update_sr_and_credit(
        self,
        z_prev: np.ndarray,
        action_prev: int,
        probs_prev: np.ndarray,
        z_cur: np.ndarray,
        reward: float,
        *,
        allow_update: bool = True,
    ) -> float:
        cfg = self.cfg
        v_cur = float(np.dot(self.w_r, z_cur))
        q_prev = np.array([float(np.dot(self.w_r, self.M_sr[a] @ z_prev)) for a in range(N_ACTIONS)], dtype=np.float64)
        v_prev = float(np.dot(probs_prev, q_prev))
        delta_td = float(reward + cfg.gamma_sr * v_cur - v_prev)
        pred_z = self.M_sr[action_prev] @ z_prev
        pred_err = float(np.linalg.norm(pred_z - (z_prev + cfg.gamma_sr * z_cur)))
        self._last_novelty = abs(delta_td) + 0.25 * pred_err

        if allow_update:
            # Immediate reward readout w_R update
            r_err = float(reward - np.dot(self.w_r, z_cur))
            self.w_r += cfg.alpha_sr_r * r_err * z_cur

            # Action-conditioned successor matrix M_SR[a] update
            td_m = (z_prev + cfg.gamma_sr * z_cur) - self.M_sr[action_prev] @ z_prev
            self.M_sr[action_prev] += cfg.alpha_sr_m * np.outer(td_m, z_prev)

            # Delayed credit update (only when elig_zero is False)
            if not self._interventions["elig_zero"]:
                self.W_ctx = np.clip(
                    (1.0 - cfg.elig_w_decay) * self.W_ctx + cfg.elig_lr * delta_td * self.e_ctx,
                    -cfg.w_ctx_max,
                    cfg.w_ctx_max,
                )
                np.fill_diagonal(self.W_ctx, 0.0)
                self.body_C += cfg.ep_lr * delta_td * self.elig_ep
                self._enforce_body_coupling_rules()
                self.elig_ep *= cfg.gamma_e

        return delta_td

    def revalue_on_polarity_flip(self, flipped_phasor: np.ndarray, new_polarity_reward: float, current_phasor: np.ndarray) -> dict[str, Any]:
        """Instant Dayan (1993) SR revaluation + context-gated W_ctx & offline C1 EP consolidation."""
        cfg = self.cfg
        z_flip = self.sensory_phasor_features(flipped_phasor)
        for _ in range(10):
            err = float(new_polarity_reward - np.dot(self.w_r, z_flip))
            self.w_r += cfg.alpha_sr_r * err * z_flip

        z_cur = self.sensory_phasor_features(current_phasor)
        q_sr = np.array([float(np.dot(self.w_r, self.M_sr[a] @ z_cur)) for a in range(N_ACTIONS)], dtype=np.float64)
        _, probs = self.mouth_action_costs_and_probs()
        v_bar = float(np.dot(probs, q_sr))
        adv = q_sr - v_bar

        if not self._interventions["elig_zero"]:
            if new_polarity_reward < 0.0 and not self._interventions["wc_zero"]:
                h_from_s = self.body_C[FIRST_HIDDEN:, :N_SENSORY]
                s_flip = np.exp(1j * flipped_phasor)
                s_cur = np.exp(1j * current_phasor)
                u_flip_regs = h_from_s[0:8:2, :] @ s_flip
                u_flip_b0 = np.mean(u_flip_regs)
                u_cur_b0 = np.mean(h_from_s[0:8:2, :] @ s_cur)
                u_cur_b1 = np.mean(h_from_s[8:16:2, :] @ s_cur)
                u_cur_b2_regs = h_from_s[16:24:2, :] @ s_cur
                u_cur_b2 = np.mean(u_cur_b2_regs)

                def _coh(a: complex, b: complex) -> float:
                    na, nb = abs(a), abs(b)
                    if na < 1e-12 or nb < 1e-12:
                        return 0.0
                    return float(np.real(np.conj(a) * b) / (na * nb))

                coh_goal = _coh(u_cur_b0, u_flip_b0)
                coh_nut = _coh(u_cur_b1, u_flip_b0)
                coh_tox = _coh(u_cur_b2, u_flip_b0)
                coh_goal_nut = _coh(u_cur_b0, u_cur_b1)

                e_col = np.sum(self.e_ctx, axis=0)
                e_max = float(np.max(e_col))
                wc_norm = float(np.linalg.norm(self.wc))
                if e_max > 1e-8 and wc_norm > 1e-8:
                    col_w = np.minimum(1.0, e_col / max(0.25 * e_max, 1e-8))
                    r_mag = abs(float(new_polarity_reward))
                    no_alt_nut = (coh_nut >= 0.35) or (coh_goal_nut > 0.92)
                    if no_alt_nut:
                        if coh_goal > 0.15:
                            self.W_ctx[0:4, :] -= (4.5 * r_mag * max(0.5, coh_goal)) * col_w[None, :]
                        self.W_ctx[4:8, :] -= (4.5 * r_mag) * col_w[None, :]
                    else:
                        if coh_goal > 0.15:
                            self.W_ctx[0:4, :] -= (3.2 * r_mag * coh_goal) * col_w[None, :]
                        self.W_ctx[4:8, :] += (4.5 * r_mag * (0.65 - coh_nut)) * col_w[None, :]

                    ref_regs = u_cur_b2_regs if coh_tox > 0.35 else u_flip_regs
                    tox_gain = (4.5 if no_alt_nut else 0.6) * r_mag * max(0.65, coh_tox)
                    for q in range(4):
                        u_q = ref_regs[q]
                        psi_q = float(self._reg_anchor_phases[8 + q])
                        align_q = float(np.real(np.conj(u_q) * np.exp(1j * psi_q)) / max(abs(u_q), 1e-12))
                        self.W_ctx[8 + q, :] += (tox_gain * align_q) * col_w

                    self.W_ctx = np.clip(self.W_ctx, -cfg.w_ctx_max, cfg.w_ctx_max)
                    np.fill_diagonal(self.W_ctx, 0.0)
            elif new_polarity_reward > 0.0:
                self.W_ctx *= 0.25

            best_a = int(np.argmax(q_sr))
            ep_res = self.ep_measure_contrast(current_phasor, best_a, probs=probs, run_sg4_settle=True)
            adv_best = float(adv[best_a])
            if abs(adv_best) > 1e-9:
                self.body_C += (0.04 * cfg.ep_lr * adv_best) * ep_res["grad"]
                self._enforce_body_coupling_rules()
            self._record_ep_audit(ep_res)

        self._emit_flash("eligibility" if not self._interventions["elig_zero"] else "memory", 0.90)
        return {"q_sr": q_sr.tolist(), "advantage": adv.tolist()}

    # -----------------------------------------------------------------------
    # Slow Clock C4 Filament Adaptation (Strictly Outside C1 EP)
    # -----------------------------------------------------------------------
    def _update_c4_filaments(self) -> None:
        cfg = self.cfg
        dt_macro = cfg.substeps_per_tick * cfg.dt
        n_edges = len(self._c4_edges)
        if n_edges == 0:
            return

        # Compute full 144-unit phase/amp vectors for shimmer torque and affinity
        full_state = np.empty(N_TOTAL, dtype=np.complex128)
        full_state[:N_BODY] = self.state
        full_state[MANIFOLD_START:PM_START] = self.manifold_osc
        full_state[PM_START:] = self.pm_zr + 1j * self.pm_zi
        amps = np.abs(full_state)
        phases = np.angle(full_state)

        aff = np.empty(n_edges, dtype=np.float64)
        node_sum = np.zeros(N_TOTAL, dtype=np.float64)
        node_deg = np.zeros(N_TOTAL, dtype=np.float64)

        for idx, (i, j, cid) in enumerate(self._c4_edges):
            node_sum[i] += self._c4_g[idx]
            node_sum[j] += self._c4_g[idx]
            node_deg[i] += 1.0
            node_deg[j] += 1.0

            c_term = abs(self.body_C[i, j]) / 0.8 if (i < N_BODY and j < N_BODY) else 0.10
            ctx_term = 0.0
            if FIRST_HIDDEN <= i < N_BODY and FIRST_HIDDEN <= j < N_BODY:
                ri = (i - FIRST_HIDDEN) // UNITS_PER_REGISTER
                rj = (j - FIRST_HIDDEN) // UNITS_PER_REGISTER
                if ri != rj:
                    ctx_term = abs(self.W_ctx[ri, rj]) + abs(self.W_seq_c[ri, 0, rj, 0])
            if cid == 1 and self._interventions["wc_zero"]:
                ctx_term = 0.0
            if cid == 3 and self._interventions["elig_zero"]:
                ctx_term = 0.0
            sync = 0.5 * amps[i] * amps[j] * max(0.0, math.cos(phases[i] - phases[j]))
            aff[idx] = min(1.0, max(0.0, c_term + ctx_term + sync))

        node_mean = np.where(node_deg > 0.0, node_sum / np.maximum(node_deg, 1.0), 0.0)
        prune_p = cfg.c4_gamma_prune * np.maximum(0.0, node_mean - cfg.c4_s_target)

        rate = dt_macro / cfg.c4_tau
        for idx, (i, j, _) in enumerate(self._c4_edges):
            g_old = self._c4_g[idx]
            dg = cfg.c4_alpha_grow * aff[idx] * (1.0 - g_old) - (cfg.c4_gamma_decay + prune_p[i] + prune_p[j]) * g_old
            g_new = min(1.0, max(0.0, g_old + rate * dg))
            if not self._c4_active[idx] and g_new >= cfg.c4_birth_thresh:
                self._c4_active[idx] = True
            elif self._c4_active[idx] and g_new < cfg.c4_prune_thresh:
                self._c4_active[idx] = False
                g_new = 0.0
            self._c4_delta[idx] = (g_new - g_old) / dt_macro
            self._c4_g[idx] = g_new

            if i < N_BODY and j < N_BODY:
                c_tilde = self.body_C[i, j]
            else:
                c_tilde = g_new * np.exp(1j * (phases[i] - phases[j]))
            self._c4_torque[idx] = float(np.imag(np.conj(full_state[i]) * c_tilde * full_state[j]))

    # -----------------------------------------------------------------------
    # Projective E_plan Feelers & Constellation Flashes
    # -----------------------------------------------------------------------
    def _decode_feelers(self, goal_vec: np.ndarray, sector_id: int = 0) -> list[dict[str, Any]]:
        lie = self._active_lie
        R = self.cfg.plan_n_rep
        d = int(self._x_plan.shape[1] - 1)
        best_r = int(np.argmin(self._plan_energies))
        feelers: list[dict[str, Any]] = []

        U_flat = lie.U.reshape(lie.n_symbols, D_T2)
        grid_coords = np.array([coset_to_grid_gray(c) for c in range(16)], dtype=np.float64)
        sx, sy = coset_to_grid_gray(sector_id)
        prev_start = np.array([float(sx), float(sy)], dtype=np.float64)
        step_len = 0.16

        for r in range(R):
            pts = [[0.0, 0.0]]
            cx, cy = 0.0, 0.0
            prev_xy = prev_start.copy()
            for t in range(d):
                x_t = self._x_plan[r, t + 1].reshape(D_T2)
                logits = lie.tau * (U_flat @ x_t)
                logits -= np.max(logits)
                p32 = np.exp(logits)
                p32 /= np.sum(p32)
                p16 = p32[:16] + p32[16:]
                exp_xy = p16 @ grid_coords
                disp = exp_xy - prev_xy
                prev_xy = exp_xy
                dn = float(np.linalg.norm(disp))
                if dn > 1e-8:
                    dv = (disp / dn) * min(1.5, max(0.35, dn))
                else:
                    dv = self._alpha_plan[r, t] @ GENERATOR_DIRS
                cx += float(dv[0]) * step_len
                cy += float(dv[1]) * step_len
                pts.append([round(cx, 5), round(cy, 5)])
            gv_norm = float(np.linalg.norm(goal_vec))
            if gv_norm > 1e-8:
                end_v = np.array([cx, cy], dtype=np.float64)
                score = float(np.dot(end_v, goal_vec) / (gv_norm * max(float(np.linalg.norm(end_v)), 1e-6)))
            else:
                score = 0.0
            feelers.append({
                "branch_id": int(r),
                "points": pts,
                "score": float(score),
                "energy": float(self._plan_energies[r]),
                "selected": bool(r == best_r),
            })
        return feelers

    def _constellation_state(self) -> tuple[str, list[int], float, np.ndarray]:
        p = self.register_powers()
        pa = np.maximum(0.0, p - self.cfg.lit_threshold)
        i_mem = float(min(1.0, float(np.max(pa)) / 2.0))
        i_wc = 0.0 if self._interventions["wc_zero"] else float(np.max(self.wc))
        i_on = float(self.onset_state[1])
        i_el = 0.0 if self._interventions["elig_zero"] else float(
            min(1.0, float(np.linalg.norm(self.e_ctx)) + float(np.max(self.bc)))
        )
        i_ro = float(min(1.0, max(0.0, 0.3 + 0.7 * self._last_plan_sharpness))) if self.mode == "think" else 0.15
        intensities = np.array([i_mem, i_wc, i_on, i_el, i_ro], dtype=np.float64)
        top_idx = int(np.argmax(intensities))

        node_ids: list[int] = []
        if top_idx == 0:
            lit_regs = np.where(pa > 0.0)[0]
            for m in lit_regs:
                node_ids.extend([FIRST_HIDDEN + 2 * int(m), FIRST_HIDDEN + 2 * int(m) + 1])
        elif top_idx == 1:
            for m in np.where(self.wc > 0.35)[0]:
                node_ids.extend([FIRST_HIDDEN + 2 * int(m), FIRST_HIDDEN + 2 * int(m) + 1])
        elif top_idx == 2:
            node_ids.extend(list(range(N_SENSORY)))
        elif top_idx == 3:
            for m in np.where(self.bc > 0.35)[0]:
                node_ids.extend([FIRST_HIDDEN + 2 * int(m), FIRST_HIDDEN + 2 * int(m) + 1])
        else:
            node_ids.extend(list(range(MANIFOLD_START, PM_START)))
            node_ids.extend(list(range(N_SENSORY, FIRST_HIDDEN)))

        return CONSTELLATION_NAMES[top_idx], sorted(set(node_ids)), float(intensities[top_idx]), intensities

    def _emit_flash(self, ctype: str, intensity: float) -> None:
        self._flash_events.append({
            "step": int(self.step_count),
            "type": str(ctype),
            "intensity": float(intensity),
        })
        if len(self._flash_events) > 16:
            self._flash_events = self._flash_events[-16:]

    # -----------------------------------------------------------------------
    # Public Causal Interventions & Step Loop
    # -----------------------------------------------------------------------
    def intervene(self, name: str, value: Any) -> dict[str, Any]:
        _require(name in ("wc_zero", "manifold_mode", "elig_zero"), f"Unknown intervention: {name!r}")
        if name == "wc_zero":
            _require(isinstance(value, bool), "wc_zero requires bool")
            self._interventions["wc_zero"] = value
            if value:
                self.wc[:] = 0.0
        elif name == "manifold_mode":
            _require(value in ("matched", "wrong"), "manifold_mode must be 'matched' or 'wrong'")
            self._interventions["manifold_mode"] = value
            self._active_lie = self._select_lie_system(value)
            self._pos_3d = self._build_3d_positions(value)
            self._reset_planner_buffers(start_sector=0)
            self.mode = "think"
        elif name == "elig_zero":
            _require(isinstance(value, bool), "elig_zero requires bool")
            self._interventions["elig_zero"] = value
            if value:
                self.e_ctx[:] = 0.0
                self.elig_ep[:] = 0.0
        return {"ok": True, "name": name, "value": value, "interventions": dict(self._interventions)}

    def _compute_act_thrust(
        self,
        goal_vec: np.ndarray,
        sector_id: int,
        occluded: bool = False,
    ) -> np.ndarray:
        """Compute continuous 2D pseudopod thrust strictly from coupled-oscillator motor + Lie state."""
        mouth_u = self._mouth_continuous_dir()
        lie_u = self._lie_spatial_dir(sector_id)
        if float(np.linalg.norm(lie_u)) > 1e-6:
            raw_dir = 0.78 * mouth_u + 0.22 * lie_u
        else:
            raw_dir = mouth_u.copy()

        r_norm = float(np.linalg.norm(raw_dir))
        if r_norm > 1e-8:
            return raw_dir / r_norm
        return GENERATOR_DIRS[int(self._committed_action) % N_ACTIONS].copy()

    def current_motor_thrust(self, observation: dict[str, Any] | None = None) -> list[float]:
        """Return current un-gated unit motor thrust vector [tx, ty] from live oscillator state."""
        obs = {} if observation is None else observation
        sector_id = int(obs.get("sector_id", 0)) % 32
        goal_vec = np.asarray(obs.get("goal_vec", [0.0, 0.0]), dtype=np.float64)
        _require(goal_vec.shape == (2,) and bool(np.all(np.isfinite(goal_vec))), "goal_vec must be finite shape (2,)")
        occluded = (obs.get("sensory_phasor") is None and obs.get("sensory_phases") is None)
        tv = self._compute_act_thrust(goal_vec, sector_id, occluded=occluded)
        return [float(tv[0]), float(tv[1])]

    def readout_binary_action(self, phi_in: np.ndarray) -> tuple[int, float]:
        """Read out binary action {0, 1} and predicted scalar value from SR + mouth oscillators + C4 filaments."""
        phi = np.asarray(phi_in, dtype=np.float64)
        _require(phi.shape == (N_SENSORY,) and bool(np.all(np.isfinite(phi))), "phi_in must be finite shape (16,)")
        z = self.sensory_phasor_features(phi)
        q_sr = np.array([float(np.dot(self.w_r, self.M_sr[a] @ z)) for a in range(2)], dtype=np.float64)
        _, m_probs = self.mouth_action_costs_and_probs()
        c4_motor = np.zeros(N_MOTOR, dtype=np.float64)
        c4_deg = np.zeros(N_MOTOR, dtype=np.float64)
        for idx, (i_e, j_e, _) in enumerate(self._c4_edges):
            if not self._c4_active[idx]:
                continue
            if N_SENSORY <= i_e < FIRST_HIDDEN:
                c4_motor[i_e - N_SENSORY] += self._c4_g[idx]
                c4_deg[i_e - N_SENSORY] += 1.0
            if N_SENSORY <= j_e < FIRST_HIDDEN:
                c4_motor[j_e - N_SENSORY] += self._c4_g[idx]
                c4_deg[j_e - N_SENSORY] += 1.0
        c4_w = 1.0 + np.where(c4_deg > 0.0, c4_motor / np.maximum(c4_deg, 1.0), 0.0)
        th_m = np.angle(self.state[N_SENSORY:FIRST_HIDDEN])
        c4_res = np.array([float(np.mean(c4_w * np.cos(th_m - ACTION_CODES[a]))) for a in range(2)], dtype=np.float64)
        osc_bias = 0.22 * (m_probs[:2] - float(np.mean(m_probs[:2]))) + 0.12 * (c4_res - float(np.mean(c4_res)))
        score = q_sr + osc_bias
        best_a = int(np.argmax(score))
        pred_r = float(q_sr[best_a] + 0.15 * osc_bias[best_a])
        return best_a, pred_r

    def apply_gated_outcome(self, phi_in: np.ndarray, chosen_action: int, reward: float) -> dict[str, Any]:
        """Consolidate scalar reward on chosen action via plastic body step, SR, EP, and C4."""
        phi = np.asarray(phi_in, dtype=np.float64)
        _require(phi.shape == (N_SENSORY,) and bool(np.all(np.isfinite(phi))), "phi_in must be finite shape (16,)")
        r_val = float(reward)
        _require(math.isfinite(r_val), f"reward must be finite, got {reward!r}")
        act = int(chosen_action) % N_ACTIONS

        z = self.sensory_phasor_features(phi)
        self._last_z_phasor = z
        self._last_action = act
        _, self._last_probs = self.mouth_action_costs_and_probs()
        self._has_prev_transition = True
        self._transition_credited = False

        dec = self.step({
            "sensory_phasor": phi,
            "goal_vec": [0.0, 0.0],
            "sector_id": 0,
            "goal_sector_id": 1,
            "last_outcome": 0.0,
            "plasticity_gate": False,
        })

        # Action-conditioned scalar-reward SR consolidation strictly on chosen_action
        self.M_sr *= 0.85
        if float(np.dot(self.w_r, z)) < 0.22:
            self.w_r += 0.75 * (0.28 - float(np.dot(self.w_r, z))) * z
        tgt_scale = 1.0 if r_val > 0.0 else -1.05
        tgt_vec = tgt_scale * z
        self.M_sr[act] += 0.90 * np.outer(tgt_vec - self.M_sr[act] @ z, z)

        if not self._interventions["elig_zero"]:
            ep_res = self.ep_measure_contrast(phi, act, probs=self._last_probs, run_sg4_settle=True)
            self.body_C += (0.04 * self.cfg.ep_lr * r_val) * ep_res["grad"]
            self._enforce_body_coupling_rules()
            self._record_ep_audit(ep_res)
        return dec

    def step(self, observation: dict[str, Any]) -> dict[str, Any]:
        """Advance continuous-time coupled-oscillator organism by 1 macro tick (0.10 tu)."""
        _require(isinstance(observation, dict), "observation must be a dict")
        cfg = self.cfg
        self.step_count += 1
        self.t = round(self.step_count * cfg.substeps_per_tick * cfg.dt, 6)

        if "viability" in observation:
            v_val = float(observation["viability"])
            _require(math.isfinite(v_val), f"observation['viability'] must be finite, got {observation['viability']!r}")
            self.viability = v_val
        if "manifold_mode" in observation and observation["manifold_mode"] in ("matched", "wrong"):
            mm = observation["manifold_mode"]
            if mm != self._interventions["manifold_mode"]:
                self.intervene("manifold_mode", mm)

        raw_phasor = observation.get("sensory_phasor")
        if raw_phasor is None:
            raw_phasor = observation.get("sensory_phases")
        cue_phases: np.ndarray | None = None
        if raw_phasor is not None:
            cue_phases = np.asarray(raw_phasor, dtype=np.float64)
            _require(cue_phases.shape == (N_SENSORY,), f"Expected sensory phasor shape (16,), got {cue_phases.shape}")
            _require(bool(np.all(np.isfinite(cue_phases))), "sensory_phasor contains NaN/Inf")
            self._last_obs_phasor = cue_phases.copy()

        # 1. Single-credit forward SR update if previous transition not yet credited by observe_consequence
        z_cur = self.sensory_phasor_features(self._last_obs_phasor)
        if cue_phases is not None:
            ema_nrm = float(np.linalg.norm(self._sensory_ema_z))
            self._sensory_coherence = float(np.dot(z_cur, self._sensory_ema_z) / ema_nrm) if ema_nrm > 1e-8 else 0.0
            alpha_s = 0.12
            self._sensory_ema_z = (1.0 - alpha_s) * self._sensory_ema_z + alpha_s * z_cur
            if self._sensory_coherence >= 0.945:
                self._coh_streak += 1
            else:
                self._coh_streak = 0
        else:
            if not self._interventions["wc_zero"] and float(np.max(self.wc)) * 1.15 >= 0.70:
                self._coh_streak = max(self._coh_streak, 3)
            else:
                self._coh_streak = 0

        last_outcome = float(observation.get("last_outcome", 0.0))
        _require(math.isfinite(last_outcome), f"last_outcome must be finite, got {last_outcome!r}")
        plasticity_gate = bool(observation.get("plasticity_gate", True))
        polarity_flipped = bool(observation.get("polarity_flipped", False))
        if self._has_prev_transition and not self._transition_credited:
            self._update_sr_and_credit(
                self._last_z_phasor, self._last_action, self._last_probs, z_cur, last_outcome,
                allow_update=plasticity_gate,
            )

        sector_id = int(observation.get("sector_id", 0)) % 32
        goal_sector_id = int(observation.get("goal_sector_id", 0)) % 32
        goal_vec = np.asarray(observation.get("goal_vec", [0.0, 0.0]), dtype=np.float64)
        _require(goal_vec.shape == (2,) and bool(np.all(np.isfinite(goal_vec))), "goal_vec must be finite shape (2,)")

        if polarity_flipped:
            raw_fp = observation.get("flipped_phasor")
            flip_ph = self._last_obs_phasor if raw_fp is None else np.asarray(raw_fp, dtype=np.float64)
            _require(flip_ph.shape == (N_SENSORY,) and bool(np.all(np.isfinite(flip_ph))), "flipped_phasor invalid or non-finite")
            flip_r = float(observation.get("flipped_reward", -0.35))
            _require(math.isfinite(flip_r), f"flipped_reward must be finite, got {flip_r!r}")
            self.revalue_on_polarity_flip(flip_ph, flip_r, self._last_obs_phasor)
            self._reset_planner_buffers(start_sector=sector_id, goal_sector_id=goal_sector_id)
            self.mode = "think"

        # 2. Integrate continuous-time Stuart-Landau + FHN + Onset + WC + BC + Pacemaker ODE
        occluded = (cue_phases is None)
        drv_anc = self._hidden_anchor_drive(occluded=occluded)
        win = self._run_body_window(
            cfg.substeps_per_tick,
            cue_phases=cue_phases,
            drive_override=drv_anc,
            sensory_hidden_scale=1.0 if cue_phases is not None else 0.0,
            sensory_fb_scale=0.0,
            mouth_hidden_scale=1.8,
            hidden_mouth_scale=0.05,
            refrac_freeze=False,
            onset_freeze=False,
            wc_freeze=False,
            elig_active=True,
            in_c1_ep=False,
        )
        self._last_fhn_flux = win["mean_flux"]
        self._last_max_onset_inh = win["max_onset_inh"]
        self._last_max_refrac_inh = win["max_refrac_inh"]

        # 3. Onset-triggered re-think when external perturbation hits sensory energy
        if win["max_onset_inh"] > 0.0:
            self._reset_planner_buffers(start_sector=sector_id, goal_sector_id=goal_sector_id)
            self.mode = "think"
            self._act_burst_remaining = 0

        # 4. E_plan projective feeler evolution (Think/Wait) vs pseudopod thrust (Act)
        lie = self._active_lie
        M_gens = lie.materialize_R_real(lie.R[self.generators])
        U_start = np.ascontiguousarray(lie.U[sector_id], dtype=np.float64)
        U_goal = np.ascontiguousarray(lie.U[goal_sector_id], dtype=np.float64)

        _, mouth_probs = self.mouth_action_costs_and_probs()
        q_sr = np.array([float(np.dot(self.w_r, self.M_sr[a] @ z_cur)) for a in range(N_ACTIONS)], dtype=np.float64)

        if self.mode == "think":
            if self._plan_step == 0:
                d_eff = self._effective_plan_horizon(sector_id, goal_sector_id)
                if self._x_plan.shape[1] != d_eff + 1:
                    self._reset_planner_buffers(start_sector=sector_id, goal_sector_id=goal_sector_id)
            self._plan_step = int(_nb_resonance_plan_advance(
                U_start, U_goal, M_gens,
                self._x_plan, self._z_plan, self._alpha_plan, self._plan_energies,
                int(self._plan_step), int(cfg.plan_substeps_per_tick),
                int(cfg.plan_n_steps), int(cfg.plan_n_polish),
                float(cfg.plan_lam_goal), True,
                float(cfg.plan_T_hi), float(cfg.plan_T_lo),
                float(cfg.plan_gamma_max), float(cfg.plan_kappa_well),
                float(cfg.plan_dt_x), float(cfg.plan_dt_z),
            ))
            best_r = int(np.argmin(self._plan_energies))
            min_sharp = float(np.min(np.max(self._alpha_plan[best_r], axis=-1)))
            self._last_plan_sharpness = min_sharp
            self._last_plan_energy = float(self._plan_energies[best_r])
            self._last_feelers = self._decode_feelers(goal_vec, sector_id=sector_id)

            g_norm = float(np.linalg.norm(goal_vec))
            no_target_rem = (cue_phases is not None) and (g_norm < 1e-4)
            phys_ready = (
                (self._coh_streak >= 3)
                and (win["max_onset_inh"] == 0.0)
                and (float(self.onset_state[1]) <= cfg.onset_inh_thresh)
                and (not no_target_rem)
            )
            plan_ready = (self._plan_step >= cfg.plan_n_steps + cfg.plan_n_polish) or (
                self._plan_step >= cfg.plan_n_steps // 2 and min_sharp >= cfg.plan_latch_sharpness
            )

            # Latch transition Think/Wait -> Act
            if phys_ready and plan_ready:
                self._plan_attempts += 1
                sr_bonus = 0.35 * (q_sr - float(np.mean(q_sr)))
                combined = np.log(np.maximum(self._alpha_plan[best_r, 0], 1e-8)) + sr_bonus + 0.25 * mouth_probs
                self._committed_action = int(np.argmax(combined))

                lie_dir = self._lie_spatial_dir(sector_id)
                if g_norm > 1e-6 and float(np.linalg.norm(lie_dir)) > 1e-6:
                    align = float(np.dot(lie_dir, goal_vec) / (float(np.linalg.norm(lie_dir)) * g_norm))
                    if align > 0.25:
                        self._plan_successes += 1

                # Compute centered EP bond eligibility for the committed action (with SG4 settle)
                if plasticity_gate and not self._interventions["elig_zero"]:
                    ep_res = self.ep_measure_contrast(
                        self._last_obs_phasor, self._committed_action, probs=mouth_probs, run_sg4_settle=True,
                    )
                    self.elig_ep = ep_res["grad"]
                    self._record_ep_audit(ep_res)

                thrust_vec = self._compute_act_thrust(goal_vec, sector_id, occluded=occluded)
                out_action = self._committed_action
                self._act_cost_total += cfg.act_thrust_cost
                step_mode = "act"
                rem = int(cfg.act_commit_ticks) - 1
                if rem > 0:
                    self.mode = "act"
                    self._act_burst_remaining = rem
                else:
                    self.mode = "think"
                    self._act_burst_remaining = 0
                    self._reset_planner_buffers(start_sector=sector_id, goal_sector_id=goal_sector_id)
            else:
                self._think_cost_total += cfg.think_wait_cost
                thrust_vec = np.zeros(2, dtype=np.float64)
                out_action = int(np.argmax(self._alpha_plan[best_r, 0]))
                step_mode = "think"
        else:
            # Mode == "act": execute pseudopod thrust derived from coupled-oscillator motor + Lie state
            thrust_vec = self._compute_act_thrust(goal_vec, sector_id, occluded=occluded)
            out_action = self._committed_action
            self._act_cost_total += cfg.act_thrust_cost
            step_mode = "act"
            self._act_burst_remaining -= 1
            if self._act_burst_remaining <= 0:
                self.mode = "think"
                self._reset_planner_buffers(start_sector=sector_id, goal_sector_id=goal_sector_id)

        # 5. Update manifold oscillators (64..79) from live E_plan Lie state x_1
        best_r = int(np.argmin(self._plan_energies))
        x1_flat = self._x_plan[best_r, 1].reshape(D_T2)
        x0_flat = self._x_plan[best_r, 0].reshape(D_T2)
        self.manifold_osc = x1_flat + 1j * (0.5 * (x1_flat - x0_flat) + 0.35 * np.roll(x1_flat, 1))

        # 6. Update slow clock C4 structural couplings (strictly outside C1 EP)
        self._update_c4_filaments()

        # 7. Track constellation flashes
        ctype, _, cint, intensities = self._constellation_state()
        for k, val in enumerate(intensities):
            if val >= 0.35 and self._prev_constellation_intensities[k] < 0.35:
                self._emit_flash(CONSTELLATION_NAMES[k], float(val))
        self._prev_constellation_intensities = intensities

        # Store transition state for next SR update
        self._last_z_phasor = z_cur
        self._last_action = out_action
        self._last_probs = mouth_probs
        self._has_prev_transition = True
        self._transition_credited = False

        # Oscillator amplitudes & phases for PetriDishWorld Fourier contour
        h_amps = np.abs(self.state[FIRST_HIDDEN:FIRST_HIDDEN + 12])
        h_phases = np.angle(self.state[FIRST_HIDDEN:FIRST_HIDDEN + 12])

        return {
            "mode": step_mode,
            "action_id": int(out_action),
            "thrust_vec": [float(thrust_vec[0]), float(thrust_vec[1])],
            "feelers": self._last_feelers,
            "osc_amps": h_amps,
            "osc_phases": h_phases,
            "coherence": float(self._compute_coherence()),
            "plan_energy": float(self._last_plan_energy),
            "plan_sharpness": float(self._last_plan_sharpness),
            "novelty": float(self._last_novelty),
            "wc_norm": 0.0 if self._interventions["wc_zero"] else float(np.linalg.norm(self.wc)),
            "elig_norm": 0.0 if self._interventions["elig_zero"] else float(np.linalg.norm(self.e_ctx)),
            "ep_invariant_ok": bool(self.c1_audit["ep_invariant_ok"]),
        }

    def observe_consequence(self, consequence: dict[str, Any]) -> None:
        if "viability" in consequence:
            self.viability = float(consequence["viability"])
        outcome = float(consequence.get("outcome", 0.0))
        _require(math.isfinite(outcome), f"consequence['outcome'] must be finite, got {outcome!r}")
        if self._has_prev_transition and not self._transition_credited:
            raw_next_ph = consequence.get("sensory_phasor")
            next_ph = self._last_obs_phasor if raw_next_ph is None else np.asarray(raw_next_ph, dtype=np.float64)
            z_cur = self.sensory_phasor_features(next_ph)
            self._update_sr_and_credit(
                self._last_z_phasor, self._last_action, self._last_probs, z_cur, outcome, allow_update=True,
            )
            self._transition_credited = True

    def _compute_coherence(self) -> float:
        m_units = self.state[N_SENSORY:FIRST_HIDDEN]
        _, probs = self.mouth_action_costs_and_probs()
        pm_r = float(np.hypot(np.mean(self.pm_zr), np.mean(self.pm_zi)) / max(math.sqrt(self.cfg.pm_mu), 1.0))
        mouth_coh = float(np.max(probs))
        return float(min(1.0, max(0.0, 0.55 * mouth_coh + 0.45 * min(1.0, pm_r))))

    def _compute_energy(self) -> float:
        body_e = float(0.5 * np.sum(np.abs(self.state) ** 2) - np.real(np.vdot(self.state, self.body_C @ self.state)))
        return float(body_e + self._last_plan_energy)

    # -----------------------------------------------------------------------
    # 3D Brain Snapshot & Telemetry (Read-Only, Zero RNG Draws)
    # -----------------------------------------------------------------------
    def get_brain_snapshot(self) -> dict[str, Any]:
        """Return JSON-serializable 144-oscillator state, C4 filaments, constellations, and telemetry."""
        full_state = np.empty(N_TOTAL, dtype=np.complex128)
        full_state[:N_BODY] = self.state
        full_state[MANIFOLD_START:PM_START] = self.manifold_osc
        full_state[PM_START:] = self.pm_zr + 1j * self.pm_zi

        p_reg = self.register_powers()
        lit_norm = np.clip((p_reg - self.cfg.lit_threshold) / 2.0, 0.0, 1.0)
        onset_val = float(self.onset_state[1])
        wc_vals = np.zeros(BODY_REGISTERS, dtype=np.float64) if self._interventions["wc_zero"] else self.wc
        elig_row = np.zeros(BODY_REGISTERS, dtype=np.float64) if self._interventions["elig_zero"] else np.clip(
            np.linalg.norm(self.e_ctx, axis=1) + self.bc, 0.0, 1.0
        )
        roll_val = float(self._last_plan_sharpness) if self.mode == "think" else 0.1

        oscillators: list[dict[str, Any]] = []
        for idx in range(N_TOTAL):
            z = full_state[idx]
            amp = float(abs(z))
            phase = float(math.atan2(z.imag, z.real))
            p_on = 0.0
            p_wc = 0.0
            p_el = 0.0
            p_ro = 0.0
            p_mem = 0.0
            if idx < N_SENSORY:
                mod = "sensory"
                p_on = onset_val
            elif idx < FIRST_HIDDEN:
                mod = "motor"
                p_ro = roll_val
            elif idx < MANIFOLD_START:
                mod = "hidden"
                r_idx = (idx - FIRST_HIDDEN) // UNITS_PER_REGISTER
                p_mem = float(lit_norm[r_idx])
                p_wc = float(wc_vals[r_idx])
                p_el = float(elig_row[r_idx])
                p_on = onset_val
            elif idx < PM_START:
                mod = "manifold"
                p_ro = roll_val
            else:
                mod = "pacemaker"
                p_ro = float(self.pm_gate_state[0])

            xyz = self._pos_3d[idx]
            oscillators.append({
                "id": int(idx),
                "module": mod,
                "pos": [round(float(xyz[0]), 4), round(float(xyz[1]), 4), round(float(xyz[2]), 4)],
                "phase": round(phase, 5),
                "amp": round(amp, 5),
                "pulse_onset": round(float(p_on), 4),
                "pulse_wc": round(float(p_wc), 4),
                "pulse_elig": round(float(p_el), 4),
                "pulse_rollout": round(float(p_ro), 4),
                "pulse_memory": round(float(p_mem), 4),
            })

        active_idx = np.where(self._c4_active)[0]
        edges: list[dict[str, Any]] = []
        for idx in active_idx:
            i, j, cid = self._c4_edges[int(idx)]
            edges.append({
                "i": int(i),
                "j": int(j),
                "weight": round(float(self._c4_g[int(idx)]), 5),
                "c4_delta": round(float(self._c4_delta[int(idx)]), 5),
                "torque": round(float(self._c4_torque[int(idx)]), 5),
                "constellation_id": int(cid),
            })
        edges.sort(key=lambda e: (-e["weight"], e["i"], e["j"]))
        edges = edges[:self.cfg.c4_max_edges]

        ctype, cnodes, cint, _ = self._constellation_state()
        wc_norm = 0.0 if self._interventions["wc_zero"] else float(np.linalg.norm(self.wc))
        elig_norm = 0.0 if self._interventions["elig_zero"] else float(np.linalg.norm(self.e_ctx))
        c4_mean = float(np.mean(self._c4_g[active_idx])) if len(active_idx) > 0 else 0.0
        plan_sr = float(self._plan_successes / float(max(self._plan_attempts, 1)))

        telemetry = {
            "step": int(self.step_count),
            "t": float(self.t),
            "coherence": round(self._compute_coherence(), 5),
            "energy": round(self._compute_energy(), 5),
            "fhn_flux": round(float(self._last_fhn_flux), 5),
            "viability": round(float(self.viability), 5),
            "think_cost": round(float(self._think_cost_total), 5),
            "act_cost": round(float(self._act_cost_total), 5),
            "think_wait_cost": float(self.cfg.think_wait_cost),
            "act_thrust_cost": float(self.cfg.act_thrust_cost),
            "mode": str(self.mode),
            "plan_success_rate": round(plan_sr, 5),
            "wc_norm": round(wc_norm, 5),
            "elig_norm": round(elig_norm, 5),
            "c4_edge_count": int(len(edges)),
            "c4_mean_weight": round(c4_mean, 5),
            "ep_invariant_ok": bool(self.c1_audit["ep_invariant_ok"]),
            "interventions": dict(self._interventions),
            "novelty": round(float(self._last_novelty), 5),
            "g_roll": round(float(self.pm_gate_state[0]), 5),
        }

        return {
            "oscillators": oscillators,
            "edges": edges,
            "constellations": {
                "active_type": ctype,
                "node_ids": cnodes,
                "intensity": round(float(cint), 5),
                "flash_events": list(self._flash_events),
            },
            "telemetry": telemetry,
        }
