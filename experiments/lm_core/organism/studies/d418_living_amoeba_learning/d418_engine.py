"""
Stage 4 Living Amoeba Coupled-Oscillator Learning Engine (`d418_engine.py`).

Pure coherence physics & analytical geometry (zero AI/ML libraries, zero bare `assert`s):
  1. True Tabula Rasa at birth (`t = 0`): `body_C[motor, hidden] == 0.0` identically;
     `body_C[hidden, sensory]` is an unlabeled bank-identical retinotopic relay across
     all 4 sensory banks (Gold, Green, Red, Rim). Permuting entity colors at `t = 0`
     produces bit-exact identical initial motor distributions `[0.25, 0.25, 0.25, 0.25]`.
  2. Quadrature U(1)/SO(2) Complex Phase Equivariance across `N_BODY = 64` Stuart-Landau
     oscillators (16 sensory + 16 motor + 32 hidden, plus 16 Lie-manifold readout nodes
     and 64 pacemaker oscillators = `144` nodes matching the 3D Observatory brain).
  3. Exact Centered Two-Phase `±beta` Boltzmann Equilibrium Propagation (`_nb_body_ep_contrast`)
     on the Hermitian Hamiltonian `E_body(z; C, D)` with persistent bond eligibility trace
     `elig_ep = gamma_e * elig_ep + grad_ep` and strict `C1` EP-exclusion invariants.
  4. Gauge-Covariant Chiral Repulsion Curl + Learned Rim Proprioception (`bank 3`) +
     Value-Driven `Sp(2)` `E_plan` Projective Feelers (targeting the organism's OWN
     highest-valued learned bank, never hardcoded to Gold at birth) — solving `d414`'s
     Wall-vs-Toxin local-minimum trap cleanly via physics.
  5. Immortal Homeostasis: Huber-clipped ambient metabolic baseline centering on TD error,
     smooth Frobenius homeostatic synaptic scaling on `body_C`, bounded eligibility traces
     (`elig_ep`, `e_ctx`), and bounded `W_ctx` / `w_r` / `M_sr` across `2,000+` ticks.
"""
from __future__ import annotations

import copy
import math
import os
import sys
from dataclasses import dataclass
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
# Frozen Physical Topology Constants (Exact 144-Node 3D Brain Compatibility)
# ---------------------------------------------------------------------------
BODY_WIDTH = 16
BODY_REGISTERS = 16
UNITS_PER_REGISTER = 2
N_SENSORY = BODY_WIDTH             # 0..15  (4 banks x 4 quadrature oscillators)
N_MOTOR = BODY_WIDTH               # 16..31 (4 quadrature phases x 4 copies)
FIRST_HIDDEN = N_SENSORY + N_MOTOR # 32
N_HIDDEN = BODY_REGISTERS * UNITS_PER_REGISTER  # 32..63
N_BODY = FIRST_HIDDEN + N_HIDDEN   # 64
D_T2 = 16
MANIFOLD_START = N_BODY            # 64..79
PM_UNITS = 64
PM_START = MANIFOLD_START + D_T2   # 80..143
N_TOTAL = PM_START + PM_UNITS      # 144

N_BANKS = 4
N_ENTITY_BANKS = 3                 # 0: Gold, 1: Green, 2: Red; 3: Rim proprioception
N_ACTIONS = 4
SR_DIM = 2 * N_SENSORY             # 32

DT = 0.01
TEMP = 0.02
CLAMP = 2.6
ENTRY_CAP = 6.0
AMP_MAX = 6.0
LATERAL_STRENGTH = 0.03
LIT_THRESHOLD = 0.16

# Strictly convex damped Stuart-Landau body potentials for unique global EP equilibria
EXCITABILITY_SENSORY = -2.00
CUBIC_SENSORY = -0.80
QUINTIC_SENSORY = 0.0

EXCITABILITY_MOTOR = -1.80
CUBIC_MOTOR = -0.80
QUINTIC_MOTOR = 0.0

EXCITABILITY_HIDDEN = -1.80
CUBIC_HIDDEN = -0.80
QUINTIC_HIDDEN = 0.0

# Exact U(1) / SO(2) quadrature motor basis:
# B_{a, o} = (1 / sqrt(16)) * exp(i * (a*pi/2 + (o % 4)*pi/2))
ACTION_ANGLES = np.array([0.0, 0.5 * math.pi, math.pi, 1.5 * math.pi], dtype=np.float64)
MOTOR_QUAD_PHASES = np.array([(o % 4) * 0.5 * math.pi for o in range(N_MOTOR)], dtype=np.float64)
SENSORY_QUAD_PHASES = np.array([(k % 4) * 0.5 * math.pi for k in range(4)], dtype=np.float64)
ACTION_BASIS_C = np.ascontiguousarray(
    np.exp(1j * (ACTION_ANGLES[:, None] + MOTOR_QUAD_PHASES[None, :])) / math.sqrt(float(N_MOTOR)),
    dtype=np.complex128,
)
MOTOR_DEMOD_C = np.ascontiguousarray(
    np.exp(-1j * MOTOR_QUAD_PHASES) / math.sqrt(float(N_MOTOR)),
    dtype=np.complex128,
)

# Unit direction vectors corresponding to generator actions m in {0, 1, 2, 3}
GENERATOR_DIRS = np.array([
    [+1.0,  0.0],
    [ 0.0, +1.0],
    [-1.0,  0.0],
    [ 0.0, -1.0],
], dtype=np.float64)

CONSTELLATION_NAMES = (
    "memory",
    "working_context",
    "sensory_onset",
    "eligibility",
    "projective_rollout",
)


def coset_to_grid_gray(coset_id: int) -> tuple[int, int]:
    """Invert Gray-code 4x4 grid coset index back to spatial (ix, iy) in {0..3}^2."""
    c16 = int(coset_id) % 16
    gx, gy = c16 // 4, c16 % 4
    return gx ^ (gx >> 1), gy ^ (gy >> 1)


def heading_to_action_simplex(angle_rad: float) -> np.ndarray:
    """
    Map any 2D heading angle to an exact convex distribution p in Delta^3 over the
    4 cardinal axes such that sum_a p_a * exp(i * phi_a) has exact angle `angle_rad`.
    """
    w = np.maximum(0.0, np.cos(float(angle_rad) - ACTION_ANGLES))
    s = float(np.sum(w))
    if s <= 1e-12:
        return np.array([1.0, 0.0, 0.0, 0.0], dtype=np.float64)
    return w / s


# ---------------------------------------------------------------------------
# Extraspecial Order-32 Group Algebras (E_- and E_+) & Shared-Frame Lie Transport
# ---------------------------------------------------------------------------
TRANS_MU = -0.35
TRANS_G = -1.0
TRANS_K1 = 1.0
TRANS_K2 = 1.0
PROD_DT = 0.10
PROD_MOM = 0.90
PROD_BETA = 0.004
PROD_FREE_STEPS = 400
PROD_TOL = 1e-5

J4 = np.array([
    [0.0, -1.0, 0.0, 0.0],
    [1.0,  0.0, 0.0, 0.0],
    [0.0,  0.0, 0.0, -1.0],
    [0.0,  0.0, 1.0,  0.0],
], dtype=np.complex128)

TRANSPORT_META: dict[str, dict[str, Any]] = {
    "SO4": {"d_ch": 4, "gram_R": 1.0},
    "Sp2": {"d_ch": 8, "gram_R": 2.0},
}

ARM_SPECS: dict[str, dict[str, Any]] = {
    "SO4_ch4": {"transport": "SO4", "n_ch": 4},
    "Sp2_ch2": {"transport": "Sp2", "n_ch": 2},
}

PLANNING_GENERATORS: dict[str, tuple[int, ...]] = {
    "E_minus": (1, 2, 4, 8),
    "E_plus":  (1, 2, 4, 8),
}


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
# Fast Exact Numba Kernels (No fastmath, bit-exact under python3 vs python3 -O)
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
def _nb_resonance_plan_advance(
    U_start, U_goal, M_gens, x_state, z_state, alpha_out, energy_out,
    step_start, n_substeps, n_steps, n_polish, lam_goal, bwd_on,
    T_hi, T_lo, gamma_max, kappa_well, dt_x, dt_z,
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
def _nb_bessel_log_i0_and_ratio(kappa: float) -> tuple[float, float]:
    """
    Compute (log(I_0(kappa)), I_1(kappa) / (kappa * I_0(kappa))) to ~1e-15 accuracy
    for all kappa >= 0 with zero overflow and exact smooth limit 0.5 at kappa -> 0.
    """
    if kappa < 1e-8:
        k2 = kappa * kappa
        return 0.25 * k2, 0.5 - k2 / 16.0
    if kappa <= 18.0:
        half = 0.5 * kappa
        h2 = half * half
        s0 = 1.0
        s1_over_k = 0.5  # I_1(k)/k = sum_{m>=0} (k/2)^{2m} / (2 * m! * (m+1)!)
        term0 = 1.0
        term1 = 0.5
        for m in range(1, 50):
            fm = float(m)
            term0 *= h2 / (fm * fm)
            term1 *= h2 / (fm * (fm + 1.0))
            s0 += term0
            s1_over_k += term1
            if term0 < 1e-16 * s0:
                break
        return math.log(s0), s1_over_k / s0
    # Asymptotic series (A&S 9.7.1) for kappa > 18: accuracy < 1e-14, overflow-free
    inv_8k = 1.0 / (8.0 * kappa)
    p0 = 1.0
    p1 = 1.0
    t0 = 1.0
    t1 = 1.0
    for m in range(1, 10):
        odd2 = float(2 * m - 1)
        t0 *= (odd2 * odd2) * inv_8k / float(m)
        t1 *= (4.0 - odd2 * odd2) * inv_8k / float(m)
        p0 += t0
        p1 += t1
    log_i0 = kappa - 0.5 * math.log(2.0 * math.pi * kappa) + math.log(p0)
    ratio_over_k = (p1 / p0) / kappa
    return log_i0, ratio_over_k


@njit(cache=True, nogil=True)
def _nb_relax_body_ep_phase(
    z_init,        # (64,) complex128
    body_C,        # (64, 64) complex128 Hermitian
    excitability,  # (64,) float64
    cubic,         # (64,) float64
    quintic,       # (64,) float64
    drive,         # (64,) complex128
    frozen_inh,    # (32,) float64 applied to hidden 32..63
    motor_demod,   # (16,) complex128  exp(-i*psi_o)/sqrt(16)
    target_dir,    # complex128 unit phasor exp(i*theta_exec)
    beta,          # float64 (0.0 for free phase, +/-beta for nudged)
    t_act,         # float64
    dt,            # float64
    mom,           # float64
    max_steps,     # int64
    tol,           # float64
):
    """
    Exact deterministic gradient-flow relaxation of the Hermitian Stuart-Landau
    energy F(z; C, beta) = E_body(z; C, D) + beta * ell_vonMises(z_motor; target_dir)
    where ell_vonMises(z_m; u) = -Re(conj(u) * z_bar)/T_act + log(2*pi*I_0(|z_bar|/T_act))
    is the exact SO(2)-invariant continuous Boltzmann negative log-likelihood on S^1.
    Strictly C1-pure: zero FHN, zero onset, zero W_ctx/W_seq, zero C4, zero noise.
    """
    N = z_init.shape[0]
    n_s = 16
    n_m = 16
    first_h = 32
    inv_t = 1.0 / t_act

    z = z_init.copy()
    v = np.zeros(N, dtype=np.complex128)
    f = np.empty(N, dtype=np.complex128)
    has_nudge = (beta != 0.0)

    res = 1e9
    steps_used = max_steps
    c_f2 = 0.0
    for i in range(N):
        for j in range(N):
            cij = body_C[i, j]
            c_f2 += cij.real * cij.real + cij.imag * cij.imag
    c_norm_est = math.sqrt(c_f2)
    # Per-oscillator diagonal Jacobi preconditioner keeps fixed point f(z*)=0 100% EXACT
    # while guaranteeing fast, unconditional stability for any frozen_inh or ||body_C||_F!
    inv_diag = np.empty(N, dtype=np.float64)
    for i in range(N):
        d_i = abs(excitability[i]) + 1.5 + c_norm_est
        if i >= first_h:
            d_i += abs(frozen_inh[i - first_h])
        inv_diag[i] = min(dt, 0.50 / d_i)
    rail_z = 6.0

    for step in range(max_steps):
        nudge_coeff = 0.0 + 0.0j
        if has_nudge:
            zbar_r = 0.0
            zbar_i = 0.0
            for o in range(n_m):
                dm = motor_demod[o]
                zm = z[n_s + o]
                zbar_r += dm.real * zm.real - dm.imag * zm.imag
                zbar_i += dm.real * zm.imag + dm.imag * zm.real
            z_mag = math.hypot(zbar_r, zbar_i)
            kappa = z_mag * inv_t
            _, r_over_k = _nb_bessel_log_i0_and_ratio(kappa)
            scale_mean = r_over_k * inv_t
            diff_r = target_dir.real - scale_mean * zbar_r
            diff_i = target_dir.imag - scale_mean * zbar_i
            nudge_coeff = (beta * inv_t) * (diff_r + 1j * diff_i)

        res = 0.0
        for i in range(N):
            zi = z[i]
            a2 = zi.real * zi.real + zi.imag * zi.imag
            exc_i = excitability[i]
            if i >= first_h:
                exc_i -= frozen_inh[i - first_h]
            acc_r = (exc_i + cubic[i] * a2 - quintic[i] * a2 * a2) * zi.real + drive[i].real
            acc_i = (exc_i + cubic[i] * a2 - quintic[i] * a2 * a2) * zi.imag + drive[i].imag
            for j in range(N):
                cij = body_C[i, j]
                if cij.real != 0.0 or cij.imag != 0.0:
                    zj = z[j]
                    acc_r += cij.real * zj.real - cij.imag * zj.imag
                    acc_i += cij.real * zj.imag + cij.imag * zj.real
            if has_nudge and n_s <= i < first_h:
                dm = motor_demod[i - n_s]
                acc_r += dm.real * nudge_coeff.real + dm.imag * nudge_coeff.imag
                acc_i += dm.real * nudge_coeff.imag - dm.imag * nudge_coeff.real
            f[i] = acc_r + 1j * acc_i
            mag = math.hypot(acc_r, acc_i)
            if mag > res:
                res = mag

        if res < tol:
            steps_used = step
            break

        dot_vf = 0.0
        for i in range(N):
            dot_vf += v[i].real * f[i].real + v[i].imag * f[i].imag
        m_eff = 0.0 if dot_vf < 0.0 else mom
        for i in range(N):
            nv = m_eff * v[i] + inv_diag[i] * f[i]
            v[i] = nv
            zn = z[i] + nv
            az = math.hypot(zn.real, zn.imag)
            if az > rail_z:
                zn = zn * (rail_z / az)
                v[i] = 0.0 + 0.0j
            z[i] = zn

    return z, res, steps_used


@njit(cache=True, nogil=True)
def _nb_body_ep_contrast(
    z_start,
    body_C,
    allowed_bonds,
    excitability,
    cubic,
    quintic,
    drive,
    frozen_inh,
    motor_demod,
    target_dir,
    beta,
    t_act,
    dt,
    mom,
    max_steps,
    tol,
):
    """
    Compute exact centered two-phase +/-beta von Mises Boltzmann EP gradient:
      g_EP[i, j] = (z_p[i] * conj(z_p[j]) - z_m[i] * conj(z_m[j])) / (2 * beta)
    matching +d(log p_vM(theta_exec | z^0)) / d(C_{ij}) to O(beta^2).
    """
    z0, res0, st0 = _nb_relax_body_ep_phase(
        z_start, body_C, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, 0.0, t_act, dt, mom, max_steps, tol,
    )
    zp, resp, stp = _nb_relax_body_ep_phase(
        z0, body_C, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, +beta, t_act, dt, mom, max_steps, tol,
    )
    zm, resm, stm = _nb_relax_body_ep_phase(
        z0, body_C, excitability, cubic, quintic, drive, frozen_inh,
        motor_demod, target_dir, -beta, t_act, dt, mom, max_steps, tol,
    )
    N = z0.shape[0]
    grad = np.zeros((N, N), dtype=np.complex128)
    inv_2b = 1.0 / (2.0 * beta)
    for i in range(N):
        zpi = zp[i]
        zmi = zm[i]
        for j in range(i + 1, N):
            if allowed_bonds[i, j]:
                gp = zpi * np.conj(zp[j]) - zmi * np.conj(zm[j])
                val = gp * inv_2b
                grad[i, j] = val
                grad[j, i] = np.conj(val)
    max_res = res0
    if resp > max_res:
        max_res = resp
    if resm > max_res:
        max_res = resm
    return z0, grad, max_res, st0 + stp + stm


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
    sensory_hidden_scale,
    sensory_fb_scale,
    mouth_hidden_scale,
    hidden_mouth_scale,
    # FHN + power EMA
    refrac,              # (2,) float64
    power_ema,           # (16,) float64
    refrac_mode,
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
    onset_state,         # (2,) float64
    onset_mode,
    onset_ema_tau,
    onset_edge_thresh,
    onset_charge,
    onset_decay,
    onset_inh_thresh,
    onset_strength,
    onset_freeze,
    # WC, BC, e_ctx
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
    # C2 overlay
    W_seq_c,             # (16, 2, 16, 2) complex128
    W_ctx,               # (16, 16) float64
    seq_scale,
    ctx_gain,
    ctx_min,
    ctx_max,
    # Pacemaker
    pm_zr,               # (64,) float64
    pm_zi,               # (64,) float64
    pm_phase,            # (1,) float64
    pm_omega,
    pm_mu,
    pm_coupling,
    pm_noise,            # (n_steps, 2, 64) float64
    pm_noise_size,
    pm_noisy,
    pm_gate_thresh,
    pm_gate_width,
    pm_gate_floor,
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
    ctx_mod = np.empty(n_registers, dtype=np.float64)
    wc_next = np.empty(n_registers, dtype=np.float64)
    bc_next = np.empty(n_registers, dtype=np.float64)

    rail_safe = (amp_max * (1.0 - 1e-9)) ** 2
    alpha_ema = min(1.0, dt / refrac_flux_tau) if refrac_flux_tau > 1e-6 else 1.0
    alpha_esens = min(1.0, dt / onset_ema_tau) if onset_ema_tau > 1e-6 else 1.0
    inv_elig_tau = (1.0 / elig_tau) if elig_tau > 1e-6 else 0.0

    max_gate_c2 = 0.0
    max_refrac_inh = 0.0
    max_onset_inh = 0.0
    max_onset_r = 0.0
    max_flux = 0.0
    sum_flux = 0.0
    max_g_self = 0.0

    for t in range(n_steps):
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
            lit_ind_reg[m] = (pa / (pa + 0.15)) if pa > 0.0 else 0.0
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

        s_pow = 0.0
        for j in range(n_sensory):
            zs = state[j]
            s_pow += zs.real * zs.real + zs.imag * zs.imag
        e_sens = (s_pow / float(n_sensory)) - 0.55
        if e_sens < 0.0:
            e_sens = 0.0

        if onset_mode == 1 and not onset_freeze:
            es_ema = onset_state[0]
            r_on = onset_state[1]
            d_es = e_sens - es_ema - onset_edge_thresh
            if d_es < 0.0:
                d_es = 0.0
            dr_on = onset_charge * d_es * (1.0 - r_on) - onset_decay * r_on
            r_on = min(1.0, max(0.0, r_on + dt * dr_on))
            es_ema = es_ema + alpha_esens * (e_sens - es_ema)
            onset_state[0] = es_ema
            onset_state[1] = r_on
            if r_on > max_onset_r:
                max_onset_r = r_on

        if refrac_mode == 6 and not refrac_freeze:
            tot_ind = total_above / (total_above + 0.25) if total_above > 0.0 else 0.0
            u_val = refrac[0]
            v_val = refrac[1]
            v_down = min(1.0, max(0.0, v_val))
            up_act = tot_ind * (1.0 - v_down)
            phi_ex = flux_t - refrac_flux_thresh
            flux_term = refrac_flux_gain * phi_ex * (1.0 - v_down) if phi_ex > 0.0 else 0.0
            du = (
                refrac_charge * up_act * (1.0 - u_val)
                - (refrac_decay * (1.0 - up_act) + refrac_arousal_gain * e_sens + flux_term) * u_val
            )
            u_val = min(1.0, max(0.0, u_val + dt * du))
            u_mid = 0.5 * (refrac_thresh + refrac_off_thresh)
            du_half = max(1e-4, 0.5 * (refrac_thresh - refrac_off_thresh))
            gamma_v = 0.04811252243246881 / du_half
            dv = (v_val * (1.0 - v_val) * (v_val - 0.5) + gamma_v * (u_val - u_mid)) / refrac_tau_v
            v_val = min(1.5, max(-0.5, v_val + dt * dv))
            refrac[0] = u_val
            refrac[1] = v_val

        v_down_clear = 0.0
        vc = refrac[1]
        if vc > 0.5:
            v_down_clear = min(1.0, (vc - 0.5) / 0.5)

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
                occ_gate = max(0.0, 1.0 - wc_occ_inh * w_other)
                i_write = wc_write_gain * lit_m * occ_gate * (1.0 - wm)
                dw = (
                    wc_well * wm * (1.0 - wm) * (wm - wc_theta)
                    - wc_lat_inh * w_other * wm
                    + i_write
                    - wc_clear_rate * v_down_clear * wm
                )
                wc_next[m] = min(1.0, max(0.0, wm + dt * dw))
            for m in range(n_registers):
                wc[m] = wc_next[m]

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
                occ_b = max(0.0, 1.0 - wc_occ_inh * b_other)
                i_write_b = bc_write_gain * g_roll * fp_ind * occ_b * (1.0 - bm)
                db = (
                    wc_well * bm * (1.0 - bm) * (bm - wc_theta)
                    - wc_lat_inh * b_other * bm
                    + i_write_b
                    - (wc_clear_rate * v_down_clear + 0.35 * (1.0 - g_roll)) * bm
                )
                bn = min(1.0, max(0.0, bm + dt * db))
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
            dec_e = max(0.0, 1.0 - dt * inv_elig_tau)
            drive_coeff = dt * elig_kappa * (g_self_t + 0.20)
            for j in range(n_registers):
                lj = lit_ind_reg[j]
                for i in range(n_registers):
                    if i == j:
                        e_ctx[j, i] = 0.0
                    else:
                        e_ctx[j, i] = dec_e * e_ctx[j, i] + drive_coeff * lj * wc[i]

        # 1. Stuart-Landau drift + drive + FHN & onset inhibition (strictly off in_c1_ep)
        for i in range(n_units):
            z = state[i]
            a2 = z.real * z.real + z.imag * z.imag
            exc_i = excitability[i]
            if i >= first_hidden and not in_c1_ep:
                if refrac_mode == 6 and refrac_strength > 0.0 and not refrac_freeze:
                    v_cur = refrac[1]
                    if v_cur > 0.5:
                        r_inh = min(refrac_strength * 1.5, refrac_strength * ((v_cur - 0.5) / 0.5))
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

        # 1b. Working-context modulation (strictly 1.0 during C1 EP)
        if in_c1_ep or wc_zero_clamp or elig_zero_clamp or ctx_gain <= 0.0:
            for j in range(n_registers):
                ctx_mod[j] = 1.0
        else:
            for j in range(n_registers):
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

        if sensory_hidden_scale > 0.0:
            for k in range(n_hidden):
                acc = 0j
                for j in range(n_sensory):
                    acc += h_from_s[k, j] * state[j]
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

        # 2b. C2 directed overlay (strictly 0 during C1 EP)
        if eff_seq_scale > 0.0:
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

        # 3. Lateral inhibition
        if field_is_frozen:
            for k in range(n_hidden):
                inhibition[k] = frozen_field[k]
        else:
            for m in range(n_registers):
                inh_m = lateral_rate * (total_above - power_above[m])
                base = m * per_reg
                for u in range(per_reg):
                    inhibition[base + u] = inh_m

        # 4. Integration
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

        # 6. Pacemaker cluster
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
# Shared-Frame Lie Transport System (Sp(2) vs SO(4) on E_-)
# ---------------------------------------------------------------------------
class SharedFrameLieTransportSystem:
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
        self.rng = np.random.default_rng([20261128, 41801, int(n_symbols), int(seed), tag, 1 if self.tied else 0])

        self.U = vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))
        self.V = None if self.tied else vec_normalize(self.rng.standard_normal((n_symbols, self.n_ch, self.d_ch)))
        if self.transport == "SO4":
            self.R = random_haar_so(self.rng, (n_symbols, self.n_ch), 4)
        else:
            self.R = random_haar_sp2(self.rng, (n_symbols, self.n_ch))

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

    def adapt_step(self, g1_idx, g2_idx, y_targets, lr_u: float, lr_r: float) -> float:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        yt = np.asarray(y_targets, dtype=np.int64)
        B = len(g1)
        a0, b0, _, _ = self.relax(g1, g2, beta=0.0)
        Vf = self.V_frame().reshape(self.n_symbols, self.D_t2)
        acc = float(np.mean(np.argmax(b0 @ Vf.T, axis=-1) == yt))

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
# D418Config Dataclass
# ---------------------------------------------------------------------------
@dataclass
class D418Config:
    # --- Body Topology ---
    width: int = BODY_WIDTH
    registers: int = BODY_REGISTERS
    per_register: int = UNITS_PER_REGISTER
    dt: float = DT
    temp: float = TEMP
    substeps_per_tick: int = 110
    lateral_strength: float = LATERAL_STRENGTH
    lit_threshold: float = LIT_THRESHOLD
    clamp_strength: float = 3.2
    entry_cap: float = ENTRY_CAP
    amp_max: float = AMP_MAX

    # --- Retinotopic Sensory Relay (Bank-Identical, ZERO Pre-Wired Valence!) ---
    w_sh0_init: float = 0.55
    w_sh1_init: float = 0.25
    w_within_init: float = 0.20

    # --- Sensory-Onset Pulse ---
    onset_mode: int = 1
    onset_ema_tau: float = 0.35
    onset_edge_thresh: float = 0.45
    onset_charge: float = 16.0
    onset_decay: float = 4.5
    onset_inh_thresh: float = 0.18
    onset_strength: float = 8.0

    # --- Flux-Gated FHN Homeostat ---
    refrac_mode: int = 6
    refrac_charge: float = 0.008
    refrac_decay: float = 0.0
    refrac_strength: float = 1.5
    refrac_thresh: float = 0.62
    refrac_off_thresh: float = 0.15
    refrac_tau_v: float = 0.06
    refrac_arousal_gain: float = 3.5
    refrac_flux_tau: float = 0.50
    refrac_flux_thresh: float = 2.0
    refrac_flux_gain: float = 0.45

    # --- Bistable Working-Context & Branch-Commit Latches ---
    wc_mode: int = 1
    wc_well: float = 0.25
    wc_theta: float = 0.38
    wc_write_gain: float = 1.60
    wc_occ_inh: float = 2.00
    wc_lat_inh: float = 0.90
    wc_clear_rate: float = 0.033

    bc_mode: int = 1
    bc_write_gain: float = 6.50
    bc_flux_thresh: float = 0.12
    bc_flux_half: float = 0.30

    # --- Centered +/-beta von Mises Boltzmann EP & Persistent Eligibility ---
    elig_mode: int = 1
    elig_tau: float = 30.0
    elig_kappa: float = 0.14
    elig_lr: float = 0.75
    elig_w_decay: float = 0.018
    gamma_e: float = 0.90
    ep_lr: float = 0.30
    ep_beta: float = 0.002
    ep_lateral_strength: float = 60.0
    t_act: float = 0.14
    ep_relax_dt: float = 0.14
    ep_relax_mom: float = 0.70
    ep_relax_max_steps: int = 160
    ep_relax_tol: float = 1e-6

    # --- Gauge-Covariant Repulsion Curl & Rim Proprioception ---
    use_rim_proprioception: bool = True
    curl_angle_rad: float = 0.42
    wall_nociception: float = -0.05

    # --- Forward SR (M_SR[4, 32, 32], w_R[32]) & Learned-Valence E_plan ---
    use_sr: bool = True
    gamma_sr: float = 0.85
    alpha_sr_m: float = 0.10
    alpha_sr_r: float = 0.14
    sr_thrust_gain: float = 0.04
    use_eplan_thrust: bool = True
    eplan_thrust_gain: float = 0.22

    # --- Immortal Homeostasis Controls (Ablated in L4 NoHomeostasis_Ablation) ---
    use_homeostasis: bool = True
    baseline_ema_alpha: float = 0.05
    baseline_huber_clip: float = 0.020
    c_bank_fro_target: float = 0.68
    c_mh_homeo_leak: float = 0.0
    c_sh_homeo_pull: float = 0.25
    c_within_homeo_pull: float = 0.35
    elig_ep_max_fro: float = 4.5
    e_ctx_max_fro: float = 2.5
    sr_homeo_decay: float = 0.003

    # --- Plasticity / Null Controls ---
    plasticity_enabled: bool = True
    shuffle_outcome_signs: bool = False

    # --- 64-Oscillator Pacemaker ---
    pm_units: int = PM_UNITS
    pm_mu: float = 25.0
    pm_coupling: float = 5.0
    pm_noise: bool = True
    pm_half_cycle_steps: int = 80
    pm_gate_thresh: float = 0.16
    pm_gate_width: float = 0.14
    pm_gate_floor: float = 0.0
    seq_scale: float = 4.0
    ctx_gain: float = 0.70
    ctx_min: float = 0.10
    ctx_max: float = 1.55
    w_ctx_max: float = 1.0

    # --- Non-Abelian Lie Transport & E_plan Projective Planner ---
    world_group: str = "E_minus"
    lie_tau: float = 2.5
    lie_lr_u: float = 5.5
    lie_lr_r: float = 15.0
    lie_adapt_sweeps: int = 120
    plan_horizon: int = 3
    plan_n_rep: int = 3
    plan_n_steps: int = 180
    plan_n_polish: int = 20
    plan_substeps_per_tick: int = 200
    plan_T_hi: float = 1.5
    plan_T_lo: float = 0.03
    plan_gamma_max: float = 1.0
    plan_kappa_well: float = 1.5
    plan_lam_goal: float = 2.0
    plan_dt_x: float = 0.08
    plan_dt_z: float = 0.10
    plan_x_init_scale: float = 0.05
    plan_z_init_scale: float = 0.10
    plan_latch_sharpness: float = 0.78
    think_wait_cost: float = 0.0025
    act_thrust_cost: float = 0.0120
    act_commit_ticks: int = 4

    # --- Slow Clock C4 Structural Coupling Dynamics ---
    c4_tau: float = 10.0
    c4_alpha_grow: float = 1.30
    c4_gamma_decay: float = 0.14
    c4_gamma_prune: float = 0.75
    c4_s_target: float = 0.28
    c4_birth_thresh: float = 0.07
    c4_prune_thresh: float = 0.035
    c4_max_edges: int = 240

    def __post_init__(self) -> None:
        _require(self.width == BODY_WIDTH and self.registers == BODY_REGISTERS, "Fixed 16x16 body topology required")
        _require(math.isfinite(self.dt) and self.dt > 0.0, f"Invalid dt: {self.dt!r}")
        _require(self.substeps_per_tick >= 1, f"substeps_per_tick must be >= 1, got {self.substeps_per_tick!r}")
        _require(math.isfinite(self.ep_beta) and self.ep_beta > 0.0, f"ep_beta must be > 0, got {self.ep_beta!r}")
        _require(math.isfinite(self.t_act) and self.t_act > 0.0, f"t_act must be > 0, got {self.t_act!r}")
        _require(0.0 <= self.gamma_e < 1.0, f"gamma_e must be in [0, 1), got {self.gamma_e!r}")
        _require(self.world_group in ("E_minus", "E_plus"), f"Invalid world_group: {self.world_group!r}")
        _require(self.act_commit_ticks >= 1, f"act_commit_ticks must be >= 1, got {self.act_commit_ticks!r}")
        _require(self.c4_max_edges >= 0, f"c4_max_edges must be >= 0, got {self.c4_max_edges!r}")


# ---------------------------------------------------------------------------
# Living Amoeba Organism (Stage 4: Tabula-Rasa Online Learning)
# ---------------------------------------------------------------------------
class LivingAmoebaOrganism:
    """
    Continuous-time coupled-oscillator organism learning strictly from tabula rasa
    via exact centered `+/-beta` Boltzmann Equilibrium Propagation, persistent bond
    eligibility traces, learned rim proprioception, gauge-covariant repulsion curl,
    and immortal homeostatic scaling.
    """

    def __init__(
        self,
        seed: int,
        config: D418Config | None = None,
        *,
        shared_lie_pair: tuple[SharedFrameLieTransportSystem, SharedFrameLieTransportSystem] | None = None,
    ):
        self.seed = int(seed)
        self.cfg = copy.deepcopy(config) if config is not None else D418Config()
        cfg = self.cfg
        cfg.__post_init__()

        ss = np.random.SeedSequence([20261128, 41800, self.seed])
        c_struct, c_body, c_pm, c_plan, c_act, c_shuf = ss.spawn(6)
        self._rng_struct = np.random.default_rng(c_struct)
        self._rng_body = np.random.default_rng(c_body)
        self._rng_pm = np.random.default_rng(c_pm)
        self._rng_plan = np.random.default_rng(c_plan)
        self._rng_act = np.random.default_rng(c_act)
        self._rng_shuf = np.random.default_rng(c_shuf)

        # --- 1. Stuart-Landau Body Matrix C (64x64 Hermitian) & Allowed Bonds ---
        # Modality-labelled sensory->hidden relay (s_bank == h_bank, identical across all 4 banks)
        # + ALL-TO-ALL plastic motor <-> hidden convergence (16 x 32 = 512 bonds, exact 0.0 at t=0!)
        # + within-register hidden pairs. Zero cross-modal sensory scrambling!
        allowed = np.zeros((N_BODY, N_BODY), dtype=bool)
        for m in range(BODY_REGISTERS):
            h0 = FIRST_HIDDEN + 2 * m
            h1 = h0 + 1
            allowed[h0, m] = True
            allowed[m, h0] = True
            allowed[h1, m] = True
            allowed[m, h1] = True
            allowed[h0, h1] = True
            allowed[h1, h0] = True
        allowed[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:] = True
        allowed[FIRST_HIDDEN:, N_SENSORY:FIRST_HIDDEN] = True
        np.fill_diagonal(allowed, False)
        self.allowed_bonds = np.ascontiguousarray(allowed, dtype=np.bool_)

        self.c1_audit: dict[str, Any] = {
            "max_refrac_inh_during_ep": 0.0,
            "max_onset_pulse_during_ep": 0.0,
            "max_gate_during_ep": 0.0,
            "max_c4_delta_during_ep": 0.0,
            "ep_grad_rel_err": 0.0,
            "max_ep_relax_res": 0.0,
            "max_hermiticity_error": 0.0,
            "ep_invariant_ok": True,
        }

        # TRUE TABULA RASA INITIALIZATION:
        #   - Sensory <-> Hidden: bank-identical unlabeled retinotopic relay (identical for Gold/Green/Red/Rim)
        #   - Motor <-> Hidden: EXACT ZERO (0.0 + 0.0j) -> zero pre-wired attraction or repulsion!
        self.body_C = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        for m in range(BODY_REGISTERS):
            h0 = FIRST_HIDDEN + 2 * m
            h1 = h0 + 1
            self.body_C[h0, m] = cfg.w_sh0_init
            self.body_C[m, h0] = cfg.w_sh0_init
            self.body_C[h1, m] = cfg.w_sh1_init
            self.body_C[m, h1] = cfg.w_sh1_init
            self.body_C[h0, h1] = cfg.w_within_init
            self.body_C[h1, h0] = cfg.w_within_init

        self._enforce_body_coupling_rules()
        self.body_C_init = self.body_C.copy()
        self._C_sh_homeo = self.body_C[FIRST_HIDDEN:, :N_SENSORY].copy()
        self._C_within_homeo = self.body_C[FIRST_HIDDEN:, FIRST_HIDDEN:].copy()

        self.excitability = np.empty(N_BODY, dtype=np.float64)
        self.cubic = np.empty(N_BODY, dtype=np.float64)
        self.quintic = np.empty(N_BODY, dtype=np.float64)
        self.excitability[:N_SENSORY] = EXCITABILITY_SENSORY
        self.cubic[:N_SENSORY] = CUBIC_SENSORY
        self.quintic[:N_SENSORY] = QUINTIC_SENSORY
        self.excitability[N_SENSORY:FIRST_HIDDEN] = EXCITABILITY_MOTOR
        self.cubic[N_SENSORY:FIRST_HIDDEN] = CUBIC_MOTOR
        self.quintic[N_SENSORY:FIRST_HIDDEN] = QUINTIC_MOTOR
        self.excitability[FIRST_HIDDEN:] = EXCITABILITY_HIDDEN
        self.cubic[FIRST_HIDDEN:] = CUBIC_HIDDEN
        self.quintic[FIRST_HIDDEN:] = QUINTIC_HIDDEN

        self.state = np.zeros(N_BODY, dtype=np.complex128)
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
        for m in range(BODY_REGISTERS):
            nxt = (m + 1) % BODY_REGISTERS
            self.W_seq_c[nxt, 0, m, 0] = 0.02 + 0.0j
            self.W_seq_c[nxt, 1, m, 1] = 0.02 + 0.0j

        # --- 3. 64-Oscillator Pacemaker ---
        self._pm_cycle_steps = 2 * cfg.pm_half_cycle_steps
        turn = 2.0 * math.pi / float(self._pm_cycle_steps)
        self._pm_omega = math.sin(turn) / cfg.dt
        r0 = math.sqrt(cfg.pm_mu + (1.0 - math.cos(turn)) / cfg.dt)
        self.pm_zr = np.full(cfg.pm_units, r0, dtype=np.float64)
        self.pm_zi = np.zeros(cfg.pm_units, dtype=np.float64)
        self.pm_phase = np.array([0.0], dtype=np.float64)
        self.pm_gate_state = np.array([0.0], dtype=np.float64)

        # --- 4. Forward SR (M_SR[4, 32, 32], w_R[32]) & Persistent EP Eligibility ---
        self.M_sr = np.broadcast_to(np.eye(SR_DIM, dtype=np.float64), (N_ACTIONS, SR_DIM, SR_DIM)).copy()
        self.w_r = np.zeros(SR_DIM, dtype=np.float64)
        self.elig_ep = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        self.r_baseline_ema = -0.008 if cfg.use_homeostasis else 0.0
        self._last_z_sr = np.zeros(SR_DIM, dtype=np.float64)
        self._last_action = 0
        self._last_probs = np.full(N_ACTIONS, 0.25, dtype=np.float64)
        self._last_exec_simplex = np.array([0.25, 0.25, 0.25, 0.25], dtype=np.float64)
        self._last_drive = np.zeros(N_BODY, dtype=np.complex128)
        self._last_grad_ep = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        self._has_prev_transition = False
        self._transition_credited = False

        # --- 5. Non-Abelian Lie Transport & E_plan Projective Planner ---
        self.group_table = make_group_table(cfg.world_group)
        self.generators = np.asarray(PLANNING_GENERATORS[cfg.world_group], dtype=np.int64)
        if shared_lie_pair is not None:
            self.lie_sp2 = copy.deepcopy(shared_lie_pair[0])
            self.lie_so4 = copy.deepcopy(shared_lie_pair[1])
        else:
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
        self._reset_planner_buffers(start_sector=0, target_sector_id=0)

        # --- 6. Behavioral Mode, Learning Telemetry & Exploration Heading ---
        self.step_count = 0
        self.t = 0.0
        self.mode = "think"
        self.viability = 1.0
        self._think_cost_total = 0.0
        self._act_cost_total = 0.0
        self._act_burst_remaining = 0
        self._committed_action = 0
        self._committed_heading = float(self._rng_act.uniform(-math.pi, math.pi))
        self._plan_attempts = 0
        self._plan_successes = 0
        self._last_plan_sharpness = 0.25
        self._last_plan_energy = 0.0
        self._last_novelty = 0.0
        self._last_delta_td = 0.0
        self._last_delta_body_c = 0.0
        self._ep_plasticity_pulse = 0.0
        self._last_fhn_flux = 0.0
        self._last_feelers: list[dict[str, Any]] = []
        self._last_obs_complex = np.zeros(N_SENSORY, dtype=np.complex128)
        self._last_bank_amps = np.zeros(N_BANKS, dtype=np.float64)
        self._last_bank_angles = np.zeros(N_BANKS, dtype=np.float64)
        self._target_bank_idx = -1

        # --- 7. Slow Clock C4 Candidate Edge Table (<= 240 edges) & 3D Positions ---
        self._c4_edges = self._build_c4_edge_table()
        self._c4_i = np.array([e[0] for e in self._c4_edges], dtype=np.int64)
        self._c4_j = np.array([e[1] for e in self._c4_edges], dtype=np.int64)
        self._c4_cid = np.array([e[2] for e in self._c4_edges], dtype=np.int64)
        self._c4_in_body = (self._c4_i < N_BODY) & (self._c4_j < N_BODY)
        self._c4_both_hid = (
            (self._c4_i >= FIRST_HIDDEN) & (self._c4_i < N_BODY)
            & (self._c4_j >= FIRST_HIDDEN) & (self._c4_j < N_BODY)
        )
        self._c4_g = np.zeros(len(self._c4_edges), dtype=np.float64)
        self._c4_delta = np.zeros(len(self._c4_edges), dtype=np.float64)
        self._c4_torque = np.zeros(len(self._c4_edges), dtype=np.float64)
        self._c4_active = np.zeros(len(self._c4_edges), dtype=bool)
        self._init_c4_weights()

        self._prev_constellation_intensities = np.zeros(5, dtype=np.float64)
        self._flash_events: list[dict[str, Any]] = []
        self._pos_3d = self._build_3d_positions(self._interventions["manifold_mode"])

    # -----------------------------------------------------------------------
    # Lie System, Cloning, and Coupling Invariants
    # -----------------------------------------------------------------------
    def _select_lie_system(self, manifold_mode: str) -> SharedFrameLieTransportSystem:
        _require(manifold_mode in ("matched", "wrong"), f"Invalid manifold_mode: {manifold_mode!r}")
        if self.cfg.world_group == "E_minus":
            return self.lie_sp2 if manifold_mode == "matched" else self.lie_so4
        return self.lie_so4 if manifold_mode == "matched" else self.lie_sp2

    def _adapt_lie_systems(self) -> None:
        T = self.group_table
        N = T.shape[0]
        g1 = np.repeat(np.arange(N, dtype=np.int64), N)
        g2 = np.tile(np.arange(N, dtype=np.int64), N)
        yt = T[g1, g2]
        for _ in range(int(self.cfg.lie_adapt_sweeps)):
            self.lie_sp2.adapt_step(g1, g2, yt, lr_u=self.cfg.lie_lr_u, lr_r=self.cfg.lie_lr_r)
            self.lie_so4.adapt_step(g1, g2, yt, lr_u=self.cfg.lie_lr_u, lr_r=self.cfg.lie_lr_r)

    def clone(self, new_seed: int | None = None) -> "LivingAmoebaOrganism":
        obj = copy.deepcopy(self)
        if new_seed is not None:
            obj.seed = int(new_seed)
            ss = np.random.SeedSequence([20261128, 41800, obj.seed])
            c_struct, c_body, c_pm, c_plan, c_act, c_shuf = ss.spawn(6)
            obj._rng_struct = np.random.default_rng(c_struct)
            obj._rng_body = np.random.default_rng(c_body)
            obj._rng_pm = np.random.default_rng(c_pm)
            obj._rng_plan = np.random.default_rng(c_plan)
            obj._rng_act = np.random.default_rng(c_act)
            obj._rng_shuf = np.random.default_rng(c_shuf)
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
        return s_from_h, m_from_h, h_from_s, h_from_m, within

    # -----------------------------------------------------------------------
    # Learned Bank Valence Readout (Directly from Physical Hermitian body_C)
    # -----------------------------------------------------------------------
    def learned_bank_valences(self) -> np.ndarray:
        """
        Read out the coherent attractive/repulsive motor resonance strength of each
        of the 4 sensory banks (0:Gold, 1:Green, 2:Red, 3:Rim) directly from `body_C`.
        Exact 0.0 for all banks at t = 0 (strict tabula rasa).
        """
        vals = np.zeros(N_BANKS, dtype=np.float64)
        for b in range(N_BANKS):
            acc = 0.0
            for k in range(4):
                m_reg = 4 * b + k
                h0 = FIRST_HIDDEN + 2 * m_reg
                h1 = h0 + 1
                phi_k = SENSORY_QUAD_PHASES[k]
                demod_o = np.exp(-1j * (MOTOR_QUAD_PHASES - phi_k))
                c0 = self.body_C[N_SENSORY:FIRST_HIDDEN, h0]
                c1 = self.body_C[N_SENSORY:FIRST_HIDDEN, h1]
                acc += float(np.sum(np.real((c0 + 0.5 * c1) * demod_o)))
            vals[b] = acc / float(N_MOTOR * 4)
        return vals

    def body_c_drift_norm(self) -> float:
        return float(np.linalg.norm(self.body_C - self.body_C_init))

    def body_c_norm(self) -> float:
        return float(np.linalg.norm(self.body_C))

    # -----------------------------------------------------------------------
    # Sensory Drive & Boltzmann Motor Readout
    # -----------------------------------------------------------------------
    def _build_sensory_drive(
        self,
        sensory_amps: np.ndarray,
        sensory_phases: np.ndarray,
    ) -> np.ndarray:
        drive = np.zeros(N_BODY, dtype=np.complex128)
        amps = np.asarray(sensory_amps, dtype=np.float64).copy()
        phases = np.asarray(sensory_phases, dtype=np.float64)
        _require(amps.shape == (N_SENSORY,) and phases.shape == (N_SENSORY,), "Expected (16,) sensory arrays")
        _require(bool(np.all(np.isfinite(amps))) and bool(np.all(np.isfinite(phases))), "Non-finite sensory input")
        # Identical dipole/quartic chemoreceptor transduction across entity banks 0..2:
        # 1.8 / (1 + dist)^4 preserves exact 0.0 tabula-rasa color permutation symmetry,
        # maintains dish-wide visibility for moved Gold, and gives crisp close-range dominance.
        eff_amps = np.zeros(N_SENSORY, dtype=np.float64)
        eff_amps[:12] = 1.85 * (amps[:12] ** 4)
        if self.cfg.use_rim_proprioception:
            eff_amps[12:16] = 1.25 * amps[12:16]
        s_cplx = eff_amps * np.exp(1j * phases)
        self._last_obs_complex = s_cplx
        drive[:N_SENSORY] = self.cfg.clamp_strength * s_cplx
        return drive

    @staticmethod
    def sensory_sr_features(s_cplx: np.ndarray) -> np.ndarray:
        z = np.empty(SR_DIM, dtype=np.float64)
        z[:N_SENSORY] = s_cplx.real
        z[N_SENSORY:] = s_cplx.imag
        nrm = float(np.linalg.norm(z))
        if nrm > 1e-8:
            z /= nrm
        return z

    def mouth_logits_and_probs(self, state_vec: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray, complex]:
        st = self.state if state_vec is None else state_vec
        z_m = st[N_SENSORY:FIRST_HIDDEN]
        z_bar = complex(np.dot(MOTOR_DEMOD_C, z_m))
        logits = np.real(ACTION_BASIS_C.conj() @ z_m) / self.cfg.t_act
        sc = logits - float(np.max(logits))
        ex = np.exp(sc)
        probs = ex / float(np.sum(ex))
        return logits, probs, z_bar

    def register_powers(self) -> np.ndarray:
        h = self.state[FIRST_HIDDEN:].reshape(BODY_REGISTERS, UNITS_PER_REGISTER)
        return np.sum(h.real * h.real + h.imag * h.imag, axis=1)

    def _current_frozen_inhibition(self) -> np.ndarray:
        """
        Compute scale-invariant divisive-normalization lateral inhibition field for C1 EP
        strictly from live hidden register powers: the dominant contact bank sees 0
        inhibition while weaker distant banks are suppressed by up to ~30x, eliminating
        cross-bank credit leakage with exact tabula-rasa color permutation symmetry.
        """
        p = self.register_powers()
        bank_p = np.array([float(np.mean(p[4 * b : 4 * b + 4])) for b in range(N_BANKS)], dtype=np.float64)
        max_ent_p = float(np.max(bank_p[:N_ENTITY_BANKS]))
        inh_reg = np.zeros(BODY_REGISTERS, dtype=np.float64)
        if max_ent_p > 1e-10:
            for b in range(N_ENTITY_BANKS):
                rel_deficit = max(0.0, (max_ent_p - bank_p[b]) / (max_ent_p + 1e-12))
                inh_reg[4 * b : 4 * b + 4] = self.cfg.ep_lateral_strength * rel_deficit
        return np.ascontiguousarray(np.repeat(inh_reg, UNITS_PER_REGISTER), dtype=np.float64)

    # -----------------------------------------------------------------------
    # Startup Symmetry Verification & Exact EP Gradcheck
    # -----------------------------------------------------------------------
    def verify_tabula_rasa_symmetry(self) -> dict[str, Any]:
        """
        Verify programmatically at t=0 that:
          1. Motor<->Hidden couplings are identically 0.0,
          2. Permuting the 3 entity color banks (Gold, Green, Red) produces bit-exact
             identical motor distributions [0.25, 0.25, 0.25, 0.25] and zero directional bias.
        """
        mh_max = float(np.max(np.abs(self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:])))
        # Bank 0, 1, 2 sensory->hidden subblocks must be identical
        sh = self.body_C[FIRST_HIDDEN:, :N_SENSORY]
        b0 = sh[0:8, 0:4]
        b1 = sh[8:16, 4:8]
        b2 = sh[16:24, 8:12]
        bank_sym_err = float(max(np.max(np.abs(b0 - b1)), np.max(np.abs(b0 - b2))))

        # Test all 6 permutations of (Gold, Green, Red) stimuli (side-effect-free)
        saved_obs = self._last_obs_complex.copy()
        base_amps = np.array([0.85, 0.62, 0.41], dtype=np.float64)
        base_angs = np.array([0.45, -1.85, 2.30], dtype=np.float64)
        perms = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
        prob_vecs: list[np.ndarray] = []
        frozen_zero = np.zeros(N_HIDDEN, dtype=np.float64)
        try:
            for perm in perms:
                amps16 = np.zeros(N_SENSORY, dtype=np.float64)
                ph16 = np.zeros(N_SENSORY, dtype=np.float64)
                for b_idx, src_idx in enumerate(perm):
                    for k in range(4):
                        amps16[4 * b_idx + k] = base_amps[src_idx]
                        ph16[4 * b_idx + k] = base_angs[src_idx] + SENSORY_QUAD_PHASES[k]
                drv = self._build_sensory_drive(amps16, ph16)
                z0, _, _ = _nb_relax_body_ep_phase(
                    np.zeros(N_BODY, dtype=np.complex128), self.body_C,
                    self.excitability, self.cubic, self.quintic, drv, frozen_zero,
                    MOTOR_DEMOD_C, complex(1.0, 0.0),
                    0.0, self.cfg.t_act, self.cfg.ep_relax_dt, self.cfg.ep_relax_mom, 400, 1e-12,
                )
                _, probs, _ = self.mouth_logits_and_probs(z0)
                prob_vecs.append(probs)
        finally:
            self._last_obs_complex = saved_obs

        max_perm_diff = float(max(np.max(np.abs(p - prob_vecs[0])) for p in prob_vecs))
        max_unif_err = float(max(np.max(np.abs(p - 0.25)) for p in prob_vecs))
        ok = bool(mh_max == 0.0 and bank_sym_err == 0.0 and max_perm_diff <= 1e-14 and max_unif_err <= 1e-14)
        return {
            "motor_hidden_init_max_abs": mh_max,
            "entity_bank_sh_symmetry_err": bank_sym_err,
            "color_permutation_max_prob_diff": max_perm_diff,
            "uniform_init_max_err": max_unif_err,
            "tabula_rasa_verified": ok,
        }

    def ep_measure_contrast(
        self,
        drive: np.ndarray,
        target_angle: float,
        *,
        beta: float | None = None,
        tol: float | None = None,
        max_steps: int | None = None,
        frozen_inh: np.ndarray | None = None,
    ) -> dict[str, Any]:
        """
        Exact centered two-phase +/-beta SO(2) von Mises Boltzmann EP contrast
        on the Hermitian body Hamiltonian E_body(z; C, D). Strictly C1-pure (zero FHN,
        zero onset pulse, zero C2 gate, zero C4, zero SR, zero E_plan).
        """
        cfg = self.cfg
        b_val = float(cfg.ep_beta if beta is None else beta)
        tol_val = float(cfg.ep_relax_tol if tol is None else tol)
        ms_val = int(cfg.ep_relax_max_steps if max_steps is None else max_steps)
        f_inh = np.zeros(N_HIDDEN, dtype=np.float64) if frozen_inh is None else np.ascontiguousarray(frozen_inh, dtype=np.float64)
        u_dir = complex(math.cos(float(target_angle)), math.sin(float(target_angle)))

        z0, grad, max_res, steps_used = _nb_body_ep_contrast(
            self.state, self.body_C, self.allowed_bonds,
            self.excitability, self.cubic, self.quintic,
            np.ascontiguousarray(drive, dtype=np.complex128), f_inh,
            MOTOR_DEMOD_C, u_dir, b_val, cfg.t_act,
            cfg.ep_relax_dt, cfg.ep_relax_mom, ms_val, tol_val,
        )
        if self._interventions["elig_zero"]:
            grad = np.zeros((N_BODY, N_BODY), dtype=np.complex128)
        self.c1_audit["max_ep_relax_res"] = max(float(self.c1_audit["max_ep_relax_res"]), float(max_res))
        return {
            "z0": z0,
            "grad": grad,
            "max_res": float(max_res),
            "steps_used": int(steps_used),
            "max_refrac_inh_during_ep": 0.0,
            "max_onset_pulse_during_ep": 0.0,
            "max_gate_during_ep": 0.0,
            "max_c4_delta_during_ep": 0.0,
        }

    def verify_ep_gradcheck(
        self,
        betas: tuple[float, ...] = (0.004, 0.002, 0.001),
        eps: float = 1e-6,
    ) -> dict[str, Any]:
        """
        Verify exact centered +/-beta von Mises Boltzmann EP gradient alignment against
        central finite differences (eps=1e-6) on a non-trivial Hermitian body_C across
        motor-hidden, sensory-hidden, and within-register bonds, including O(beta^2) scaling.
        """
        rng = np.random.default_rng([20261128, 41899, self.seed])
        work = self.clone()
        re_p = rng.standard_normal((N_BODY, N_BODY)) * 0.06
        im_p = rng.standard_normal((N_BODY, N_BODY)) * 0.06
        U = np.triu(re_p + 1j * im_p, 1)
        U = U + np.conj(U.T)
        work.body_C = np.where(work.allowed_bonds, work.body_C + U, 0.0)
        work._enforce_body_coupling_rules()
        herm_err = float(np.max(np.abs(work.body_C - np.conj(work.body_C.T))))

        amps = rng.uniform(0.45, 0.95, size=N_SENSORY)
        phases = rng.uniform(-math.pi, math.pi, size=N_SENSORY)
        drv = work._build_sensory_drive(amps, phases)
        f_inh = np.full(N_HIDDEN, 0.05, dtype=np.float64)
        theta_exec = 0.62
        u_dir = complex(math.cos(theta_exec), math.sin(theta_exec))

        def _obj(C_mat: np.ndarray, z_guess: np.ndarray) -> tuple[float, np.ndarray]:
            z_eq, res_eq, _ = _nb_relax_body_ep_phase(
                z_guess, C_mat, work.excitability, work.cubic, work.quintic,
                drv, f_inh, MOTOR_DEMOD_C, u_dir, 0.0, work.cfg.t_act,
                0.14, 0.72, 2500, 1e-13,
            )
            _require(res_eq < 1e-11, f"Gradcheck free relaxation failed to converge: res={res_eq}")
            z_bar = complex(np.dot(MOTOR_DEMOD_C, z_eq[N_SENSORY:FIRST_HIDDEN]))
            kappa = abs(z_bar) / work.cfg.t_act
            log_i0, _ = _nb_bessel_log_i0_and_ratio(kappa)
            log_p = float((u_dir.real * z_bar.real + u_dir.imag * z_bar.imag) / work.cfg.t_act - math.log(2.0 * math.pi) - log_i0)
            return log_p, z_eq

        _, z_ref = _obj(work.body_C, np.zeros(N_BODY, dtype=np.complex128))
        work.state = z_ref.copy()

        mh_pairs = [(N_SENSORY + o, FIRST_HIDDEN + 2 * m) for o in range(0, 16, 2) for m in (0, 5, 10, 15)]
        sh_pairs = [(s, FIRST_HIDDEN + 2 * s) for s in range(0, 16, 2)]
        wr_pairs = [(FIRST_HIDDEN + 2 * m, FIRST_HIDDEN + 2 * m + 1) for m in range(0, 16, 2)]
        probe_pairs = mh_pairs + sh_pairs + wr_pairs

        fd_vec = np.empty(2 * len(probe_pairs), dtype=np.float64)
        for idx, (i, j) in enumerate(probe_pairs):
            _require(bool(work.allowed_bonds[i, j]), f"Probe bond ({i},{j}) not in allowed_bonds")
            Cp = work.body_C.copy()
            Cm = work.body_C.copy()
            Cp[i, j] += eps
            Cp[j, i] += eps
            Cm[i, j] -= eps
            Cm[j, i] -= eps
            fp, _ = _obj(Cp, z_ref)
            fm, _ = _obj(Cm, z_ref)
            fd_vec[2 * idx] = (fp - fm) / (2.0 * eps)

            Cp = work.body_C.copy()
            Cm = work.body_C.copy()
            Cp[i, j] += 1j * eps
            Cp[j, i] -= 1j * eps
            Cm[i, j] -= 1j * eps
            Cm[j, i] += 1j * eps
            fp, _ = _obj(Cp, z_ref)
            fm, _ = _obj(Cm, z_ref)
            fd_vec[2 * idx + 1] = (fp - fm) / (2.0 * eps)

        fd_norm = float(np.linalg.norm(fd_vec))
        beta_rows: list[dict[str, Any]] = []
        errs: list[float] = []
        for b in betas:
            ep_res = work.ep_measure_contrast(drv, theta_exec, beta=float(b), tol=1e-13, max_steps=2500, frozen_inh=f_inh)
            g = ep_res["grad"]
            ep_vec = np.empty(2 * len(probe_pairs), dtype=np.float64)
            for idx, (i, j) in enumerate(probe_pairs):
                ep_vec[2 * idx] = float(g[i, j].real)
                ep_vec[2 * idx + 1] = float(g[i, j].imag)
            cos_sim = float(np.dot(ep_vec, fd_vec) / (float(np.linalg.norm(ep_vec)) * fd_norm + 1e-30))
            err_l2 = float(np.linalg.norm(ep_vec - fd_vec))
            rel_err = float(err_l2 / (fd_norm + 1e-30))
            errs.append(err_l2)
            beta_rows.append({
                "beta": float(b),
                "cosine": cos_sim,
                "l2_err": err_l2,
                "rel_err": rel_err,
                "max_relax_res": float(ep_res["max_res"]),
            })

        ratios = []
        for k in range(len(errs) - 1):
            ratios.append(float(errs[k] / max(errs[k + 1], 1e-30)))

        # Verify ODE C1 exclusion (active vs frozen homeostat during in_c1_ep=True)
        c1_ode = work.audit_c1_ep_invariance()
        all_cos_ok = all(row["cosine"] >= 0.9999 for row in beta_rows)
        all_ratio_ok = all(3.5 <= r <= 4.5 for r in ratios)
        ok = bool(all_cos_ok and all_ratio_ok and herm_err <= 1e-12 and c1_ode["ep_invariant_ok"])
        return {
            "seed": int(self.seed),
            "n_probe_bonds": len(probe_pairs),
            "n_probe_real_params": len(fd_vec),
            "eps_fd": float(eps),
            "hermiticity_error": herm_err,
            "beta_sweep": beta_rows,
            "o_beta2_ratios": ratios,
            "c1_ode_audit": c1_ode,
            "passed": ok,
        }

    def audit_c1_ep_invariance(self) -> dict[str, Any]:
        """Verify strict C1 EP-exclusion inside `_amoeba_substeps_nb(in_c1_ep=True)`."""
        drv = self._last_drive.copy()
        if float(np.linalg.norm(drv)) < 1e-8:
            drv[:N_SENSORY] = self.cfg.clamp_strength * 0.5 * np.exp(1j * np.linspace(-1.0, 1.0, N_SENSORY))
        w_act = self.clone()
        w_frz = self.clone()
        w_act.refrac[:] = np.array([0.85, 0.95], dtype=np.float64)
        w_frz.refrac[:] = np.array([0.85, 0.95], dtype=np.float64)
        w_act.onset_state[:] = np.array([0.0, 0.90], dtype=np.float64)
        w_frz.onset_state[:] = np.array([0.0, 0.90], dtype=np.float64)
        f_inh = np.zeros(N_HIDDEN, dtype=np.float64)

        r_act = w_act._run_body_window(
            40, drv, frozen_field=f_inh, refrac_freeze=False, onset_freeze=False,
            wc_freeze=True, elig_active=False, in_c1_ep=True,
            noise_rng=np.random.default_rng([20261128, 41851, self.seed]),
            pm_rng=np.random.default_rng([20261128, 41852, self.seed]),
        )
        r_frz = w_frz._run_body_window(
            40, drv, frozen_field=f_inh, refrac_freeze=True, onset_freeze=True,
            wc_freeze=True, elig_active=False, in_c1_ep=True,
            noise_rng=np.random.default_rng([20261128, 41851, self.seed]),
            pm_rng=np.random.default_rng([20261128, 41852, self.seed]),
        )
        rel_err = float(np.linalg.norm(w_act.state - w_frz.state) / (np.linalg.norm(w_frz.state) + 1e-12))
        herm_err = float(np.max(np.abs(self.body_C - np.conj(self.body_C.T))))
        self.c1_audit["max_refrac_inh_during_ep"] = max(float(self.c1_audit["max_refrac_inh_during_ep"]), r_act["max_refrac_inh"])
        self.c1_audit["max_onset_pulse_during_ep"] = max(float(self.c1_audit["max_onset_pulse_during_ep"]), r_act["max_onset_inh"])
        self.c1_audit["max_gate_during_ep"] = max(float(self.c1_audit["max_gate_during_ep"]), r_act["max_gate_c2"])
        self.c1_audit["ep_grad_rel_err"] = max(float(self.c1_audit["ep_grad_rel_err"]), rel_err)
        self.c1_audit["max_hermiticity_error"] = max(float(self.c1_audit["max_hermiticity_error"]), herm_err)
        ok = bool(
            r_act["max_refrac_inh"] == 0.0
            and r_act["max_onset_inh"] == 0.0
            and r_act["max_gate_c2"] == 0.0
            and rel_err <= 1e-12
            and herm_err <= 1e-12
        )
        self.c1_audit["ep_invariant_ok"] = bool(self.c1_audit["ep_invariant_ok"] and ok)
        return {
            "max_refrac_inh_during_ep": float(r_act["max_refrac_inh"]),
            "max_onset_pulse_during_ep": float(r_act["max_onset_inh"]),
            "max_gate_during_ep": float(r_act["max_gate_c2"]),
            "max_c4_delta_during_ep": 0.0,
            "ep_grad_rel_err": rel_err,
            "max_hermiticity_error": herm_err,
            "ep_invariant_ok": ok,
        }

    def _run_body_window(
        self,
        n_steps: int,
        drive: np.ndarray,
        *,
        sensory_hidden_scale: float = 1.0,
        sensory_fb_scale: float = 0.0,
        mouth_hidden_scale: float = 1.0,
        hidden_mouth_scale: float = 0.15,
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

        noise = n_rng.standard_normal((n_steps, 2, N_BODY))
        pm_noise = p_rng.standard_normal((n_steps, 2, cfg.pm_units)) if cfg.pm_noise else np.zeros(
            (n_steps, 2, cfg.pm_units), dtype=np.float64
        )
        noise_size = math.sqrt(2.0 * cfg.temp * cfg.dt)
        s_from_h, m_from_h, h_from_s, h_from_m, within = self._body_views()
        ff_arr = np.zeros(N_HIDDEN, dtype=np.float64) if frozen_field is None else np.ascontiguousarray(frozen_field, dtype=np.float64)

        max_gate_c2, max_r_inh, max_o_inh, max_o_r, mean_flux, max_flux, max_g_self = _amoeba_substeps_nb(
            self.state, s_from_h, m_from_h, h_from_s, h_from_m, within,
            self.excitability, self.cubic, self.quintic,
            np.ascontiguousarray(drive, dtype=np.complex128),
            2.0 * cfg.lateral_strength, cfg.lit_threshold,
            ff_arr, bool(frozen_field is not None),
            cfg.dt, noise, noise_size, cfg.amp_max,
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
            pm_noise, noise_size, bool(cfg.pm_noise),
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

    # -----------------------------------------------------------------------
    # Online Three-Factor EP Plasticity + Immortal Homeostatic Regulation
    # -----------------------------------------------------------------------
    def _apply_homeostasis(self) -> None:
        cfg = self.cfg
        if not cfg.use_homeostasis:
            return

        # 1. Per-bank homeostatic synaptic scaling on motor <-> hidden block (identical across all 4 banks!)
        # Prevents any single sensory modality (e.g. rim) from cannibalizing the gain of other banks.
        C_mh = self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:]
        C_mh *= (1.0 - cfg.c_mh_homeo_leak)
        for b in range(N_BANKS):
            h_slice = slice(8 * b, 8 * (b + 1))
            blk = C_mh[:, h_slice]
            nrm_b = float(np.linalg.norm(blk))
            if nrm_b > cfg.c_bank_fro_target:
                C_mh[:, h_slice] = blk * (cfg.c_bank_fro_target / nrm_b)
        self.body_C[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:] = C_mh
        self.body_C[FIRST_HIDDEN:, N_SENSORY:FIRST_HIDDEN] = np.conj(C_mh.T)

        # 2. Homeostatic sensory-receptor & within-register physiological gain restoration
        C_sh = self.body_C[FIRST_HIDDEN:, :N_SENSORY]
        C_sh = (1.0 - cfg.c_sh_homeo_pull) * C_sh + cfg.c_sh_homeo_pull * self._C_sh_homeo
        self.body_C[FIRST_HIDDEN:, :N_SENSORY] = C_sh
        self.body_C[:N_SENSORY, FIRST_HIDDEN:] = np.conj(C_sh.T)

        C_hh = self.body_C[FIRST_HIDDEN:, FIRST_HIDDEN:]
        C_hh = (1.0 - cfg.c_within_homeo_pull) * C_hh + cfg.c_within_homeo_pull * self._C_within_homeo
        self.body_C[FIRST_HIDDEN:, FIRST_HIDDEN:] = C_hh

        # 3. Bounded persistent eligibility traces
        e_ep_nrm = float(np.linalg.norm(self.elig_ep))
        if e_ep_nrm > cfg.elig_ep_max_fro:
            self.elig_ep *= (cfg.elig_ep_max_fro / e_ep_nrm)
        e_ctx_nrm = float(np.linalg.norm(self.e_ctx))
        if e_ctx_nrm > cfg.e_ctx_max_fro:
            self.e_ctx *= (cfg.e_ctx_max_fro / e_ctx_nrm)

        # 4. Mild homeostatic decay on SR readout & W_ctx
        self.w_r *= (1.0 - cfg.sr_homeo_decay)
        self.M_sr = (1.0 - cfg.sr_homeo_decay) * self.M_sr + cfg.sr_homeo_decay * np.eye(SR_DIM, dtype=np.float64)[None, :, :]

    def _update_sr_and_ep_credit(
        self,
        z_prev: np.ndarray,
        action_prev: int,
        probs_prev: np.ndarray,
        z_cur: np.ndarray,
        raw_outcome: float,
        cost_paid: float,
        wall_bump: bool,
    ) -> float:
        cfg = self.cfg
        outcome = float(raw_outcome)
        if cfg.shuffle_outcome_signs and abs(outcome) > 1e-9:
            sgn = 1.0 if float(self._rng_shuf.random()) < 0.5 else -1.0
            outcome = sgn * abs(outcome)

        # Physical rim bump proprioceptive nociception (immediate mechanosensory contact!)
        wall_sig = float(cfg.wall_nociception) if (wall_bump and cfg.use_rim_proprioception) else 0.0
        r_raw = outcome - float(cost_paid)

        if cfg.use_homeostasis:
            # Huber-clipped ambient metabolic baseline EMA eliminates chronic negative transit drift
            r_amb_sample = float(np.clip(r_raw, -cfg.baseline_huber_clip, cfg.baseline_huber_clip))
            self.r_baseline_ema = (1.0 - cfg.baseline_ema_alpha) * self.r_baseline_ema + cfg.baseline_ema_alpha * r_amb_sample
            r_eff = r_raw - self.r_baseline_ema
        else:
            # Uncentered negative metabolic drift (mirrors d414 Bug #3)
            r_eff = r_raw

        # Baseline-centered viability neuromodulator drives local three-factor
        # body_C +/-beta EP plasticity and W_ctx updates cleanly without uncalibrated
        # critic noise on empty transit ticks.
        delta_ep = float(r_eff)
        self._last_delta_td = delta_ep + wall_sig
        self._last_novelty = abs(delta_ep) + abs(wall_sig)

        c_before = self.body_C.copy()
        if cfg.plasticity_enabled:
            if cfg.use_sr:
                r_err = float(r_eff - np.dot(self.w_r, z_cur))
                self.w_r += cfg.alpha_sr_r * r_err * z_cur
                if cfg.use_homeostasis:
                    self.w_r = np.clip(self.w_r, -1.5, 1.5)
                td_m = (z_prev + cfg.gamma_sr * z_cur) - self.M_sr[action_prev] @ z_prev
                self.M_sr[action_prev] += cfg.alpha_sr_m * np.outer(td_m, z_prev)

            if not self._interventions["elig_zero"]:
                # Working-context associative coupling W_ctx update
                w_dec = cfg.elig_w_decay if cfg.use_homeostasis else 0.0
                self.W_ctx = np.clip(
                    (1.0 - w_dec) * self.W_ctx + cfg.elig_lr * delta_ep * self.e_ctx,
                    -cfg.w_ctx_max,
                    cfg.w_ctx_max,
                )
                np.fill_diagonal(self.W_ctx, 0.0)

                # Local three-factor +/-beta EP update on Hermitian body_C:
                #   1. Chemotactic capture & metabolic credit uses persistent trace `elig_ep`
                #      (negative outcomes receive gauge-covariant chiral curl e^{+/-i*theta_curl}
                #      strictly preserving Hermiticity C == C^dag!).
                #   2. Immediate rim-bump mechanosensation acts locally on mechanosensory
                #      Bank 3 bonds (hidden registers 12..15 <-> motor) using instantaneous
                #      `_last_grad_ep`, so touching the glass rim trains tactile rim avoidance
                #      from tabula rasa without corrupting chemosensory Red/Green/Gold valences!
                if delta_ep < 0.0 and cfg.curl_angle_rad != 0.0:
                    rot = complex(math.cos(cfg.curl_angle_rad), math.sin(cfg.curl_angle_rad))
                    dC = cfg.ep_lr * delta_ep * self.elig_ep.copy()
                    dC[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:] *= rot
                    dC[FIRST_HIDDEN:, N_SENSORY:FIRST_HIDDEN] *= np.conj(rot)
                    self.body_C += dC
                else:
                    self.body_C += cfg.ep_lr * delta_ep * self.elig_ep

                if wall_sig != 0.0:
                    h_rim = slice(FIRST_HIDDEN + 24, FIRST_HIDDEN + 32)
                    m_sl = slice(N_SENSORY, FIRST_HIDDEN)
                    d_rim = (cfg.ep_lr * wall_sig) * self._last_grad_ep[m_sl, h_rim]
                    self.body_C[m_sl, h_rim] += d_rim
                    self.body_C[h_rim, m_sl] += np.conj(d_rim.T)

                self._apply_homeostasis()
                self._enforce_body_coupling_rules()

                # Decay persistent eligibility trace (cleanly consume trace upon capture outcome)
                if abs(raw_outcome) > 1e-6:
                    self.elig_ep *= 0.15 if cfg.use_homeostasis else 0.85
                else:
                    decay_e = cfg.gamma_e if cfg.use_homeostasis else min(0.985, cfg.gamma_e + 0.065)
                    self.elig_ep *= decay_e

                if abs(raw_outcome) > 1e-6 or wall_bump:
                    self._ep_plasticity_pulse = min(1.0, max(self._ep_plasticity_pulse, min(1.0, 2.5 * abs(delta_ep + wall_sig))))
                    self._emit_flash("eligibility", float(min(1.0, 0.55 + 1.2 * abs(delta_ep + wall_sig))))

        self._last_delta_body_c = float(np.linalg.norm(self.body_C - c_before))
        return delta_ep

    # -----------------------------------------------------------------------
    # Projective E_plan Feelers & 3D Observatory Layout
    # -----------------------------------------------------------------------
    def _effective_plan_horizon(self, sector_id: int, target_sector_id: int) -> int:
        sx, sy = coset_to_grid_gray(sector_id)
        gx, gy = coset_to_grid_gray(target_sector_id)
        mdist = abs(sx - gx) + abs(sy - gy)
        if mdist <= 1:
            return 1
        if mdist % 2 == 0:
            return min(int(self.cfg.plan_horizon), 2)
        return min(int(self.cfg.plan_horizon), 3)

    def _reset_planner_buffers(self, start_sector: int = 0, target_sector_id: int | None = None) -> None:
        cfg = self.cfg
        lie = self._active_lie
        R = cfg.plan_n_rep
        d = cfg.plan_horizon if target_sector_id is None else self._effective_plan_horizon(start_sector, target_sector_id)
        self._active_horizon = int(d)
        n_ch, d_ch = lie.n_ch, lie.d_ch
        self._x_plan = np.zeros((R, d + 1, n_ch, d_ch), dtype=np.float64)
        self._x_plan[:, 0] = lie.U[start_sector % lie.n_symbols]
        self._x_plan[:, 1:] = cfg.plan_x_init_scale * self._rng_plan.standard_normal((R, d, n_ch, d_ch))
        self._z_plan = cfg.plan_z_init_scale * self._rng_plan.standard_normal((R, d, N_ACTIONS))
        self._alpha_plan = np.full((R, d, N_ACTIONS), 1.0 / float(N_ACTIONS), dtype=np.float64)
        self._plan_energies = np.zeros(R, dtype=np.float64)
        self._plan_step = 0

    def _lie_spatial_dir(self, sector_id: int) -> np.ndarray:
        lie = self._active_lie
        best_r = int(np.argmin(self._plan_energies))
        x1 = self._x_plan[best_r, 1].reshape(D_T2)
        U_flat = lie.U.reshape(lie.n_symbols, D_T2)
        logits = lie.tau * (U_flat @ x1)
        logits -= float(np.max(logits))
        p32 = np.exp(logits)
        p32 /= float(np.sum(p32))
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
        return (dv / nrm) if nrm > 1e-8 else np.zeros(2, dtype=np.float64)

    def _decode_feelers(self, target_vec: np.ndarray, sector_id: int = 0) -> list[dict[str, Any]]:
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
                logits -= float(np.max(logits))
                p32 = np.exp(logits)
                p32 /= float(np.sum(p32))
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
            gv_norm = float(np.linalg.norm(target_vec))
            if gv_norm > 1e-8:
                end_v = np.array([cx, cy], dtype=np.float64)
                score = float(np.dot(end_v, target_vec) / (gv_norm * max(float(np.linalg.norm(end_v)), 1e-6)))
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

    def _select_learned_eplan_target(
        self,
        sector_id: int,
        bank_sectors: list[int],
        bank_vecs: list[list[float]],
        bank_amps: np.ndarray,
    ) -> tuple[int, np.ndarray, float, int]:
        """
        Choose E_plan target strictly from the organism's OWN learned bank valences
        in `body_C` (ZERO hardcoded target bank!). At t=0, confidence is 0.0.
        """
        valences = self.learned_bank_valences()[:N_ENTITY_BANKS]
        best_b = -1
        best_score = 0.0
        for b in range(N_ENTITY_BANKS):
            if float(bank_amps[b]) <= 1e-6:
                continue
            vb = float(valences[b])
            if vb > 0.015:
                sc = vb * (0.45 + 0.55 * float(bank_amps[b]))
                if sc > best_score:
                    best_score = sc
                    best_b = b
        if best_b < 0:
            self._target_bank_idx = -1
            return int(sector_id) % 16, np.zeros(2, dtype=np.float64), 0.0, -1

        self._target_bank_idx = best_b
        conf = float(min(1.0, max(0.0, valences[best_b] / 0.06)))
        tgt_sec = int(bank_sectors[best_b]) % 16
        tgt_vec = np.asarray(bank_vecs[best_b], dtype=np.float64)
        return tgt_sec, tgt_vec, conf, best_b

    # -----------------------------------------------------------------------
    # Continuous Decision, Step Loop, and Consequence Credit
    # -----------------------------------------------------------------------
    def _compute_unified_thrust(
        self,
        sector_id: int,
        z_cur: np.ndarray,
        eplan_conf: float,
        target_vec: np.ndarray,
        bank_amps: np.ndarray,
        sample_new_burst: bool,
    ) -> tuple[np.ndarray, int]:
        cfg = self.cfg
        logits, probs, z_bar = self.mouth_logits_and_probs()
        motor_mag = abs(z_bar)
        motor_vec = np.array([z_bar.real, z_bar.imag], dtype=np.float64)

        # Forward SR directional vector (only when use_sr=True)
        sr_vec = np.zeros(2, dtype=np.float64)
        if cfg.use_sr:
            q_sr = np.array([float(np.dot(self.w_r, self.M_sr[a] @ z_cur)) for a in range(N_ACTIONS)], dtype=np.float64)
            q_cent = q_sr - float(np.mean(q_sr))
            sr_vec = cfg.sr_thrust_gain * (q_cent @ GENERATOR_DIRS)

        # Learned-value E_plan vector (only when use_eplan_thrust=True and learned confidence > 0)
        # Attenuated smoothly when a close-range negative-valence bank is nearby so E_plan
        # never overrides learned obstacle/toxin avoidance!
        lie_vec = np.zeros(2, dtype=np.float64)
        if cfg.use_eplan_thrust and eplan_conf > 0.0:
            valences = self.learned_bank_valences()[:N_ENTITY_BANKS]
            neg_prox = 0.0
            for b in range(N_ENTITY_BANKS):
                if float(valences[b]) < -0.015 and float(bank_amps[b]) > neg_prox:
                    neg_prox = float(bank_amps[b])
            hazard_atten = 1.0 - 0.72 * max(0.0, (neg_prox - 0.55) / 0.45)
            hazard_atten = float(np.clip(hazard_atten, 0.18, 1.0))

            lie_u = self._lie_spatial_dir(sector_id)
            if float(np.linalg.norm(lie_u)) > 1e-6:
                lie_vec = (cfg.eplan_thrust_gain * eplan_conf * hazard_atten) * lie_u
            elif float(np.linalg.norm(target_vec)) > 1e-6:
                # Same grid sector as learned target: smooth short-range convergence
                t_u = target_vec / float(np.linalg.norm(target_vec))
                lie_vec = (0.30 * cfg.eplan_thrust_gain * eplan_conf * hazard_atten) * t_u

        combined_vec = motor_vec + sr_vec + lie_vec
        comb_mag = float(np.linalg.norm(combined_vec))

        # Entropy-driven physical exploration when newborn / uncertain (motor_mag tiny)
        # + biological starvation-agitation tumbling (when internal viability drops low,
        # thermal phase diffusion increases so the amoeba escapes interior saddle points
        # and explores new food sources after mid-life polarity flips!).
        hunger = float(max(0.0, (0.55 - self.viability) / 0.55))
        if sample_new_burst:
            if comb_mag < 0.025 or (hunger > 0.72 and float(self._rng_act.random()) < 0.35 * hunger):
                # Isotropic Boltzmann exploration burst across the dish
                a_idx = int(self._rng_act.choice(N_ACTIONS, p=probs))
                jitter = float(self._rng_act.uniform(-0.75, 0.75))
                ang = float(ACTION_ANGLES[a_idx]) + jitter
                self._committed_heading = ang
                self._committed_action = a_idx
                return np.array([math.cos(ang), math.sin(ang)], dtype=np.float64), a_idx
            unc = float(min(1.0, 0.030 / (comb_mag + 0.030)))
            sigma_ang = 0.34 * unc + 0.65 * (hunger * hunger)
            base_ang = math.atan2(combined_vec[1], combined_vec[0])
            ang = base_ang + float(self._rng_act.normal(0.0, sigma_ang))
            tv = np.array([math.cos(ang), math.sin(ang)], dtype=np.float64)
            a_idx = int(np.argmax(GENERATOR_DIRS @ tv))
            self._committed_heading = ang
            self._committed_action = a_idx
            return tv, a_idx

        # Mid-burst continuation: if hungry-exploring or newborn, sustain the burst heading
        # so the amoeba physically traverses out of saddle points; otherwise steer smoothly!
        if comb_mag < 0.025 or hunger > 0.78:
            ang = self._committed_heading
            tv = np.array([math.cos(ang), math.sin(ang)], dtype=np.float64)
            return tv, int(self._committed_action)

        tv = combined_vec / comb_mag
        a_idx = int(np.argmax(GENERATOR_DIRS @ tv))
        self._committed_heading = math.atan2(tv[1], tv[0])
        self._committed_action = a_idx
        return tv, a_idx

    def step(self, observation: dict[str, Any]) -> dict[str, Any]:
        """Advance coupled-oscillator organism by 1 macro tick (substeps_per_tick * dt = 1.10 tu)."""
        _require(isinstance(observation, dict), "observation must be a dict")
        cfg = self.cfg
        self.step_count += 1
        self.t = round(self.step_count * cfg.substeps_per_tick * cfg.dt, 6)
        self._ep_plasticity_pulse *= 0.82

        if "viability" in observation:
            v_val = float(observation["viability"])
            _require(math.isfinite(v_val), f"Non-finite viability: {v_val!r}")
            self.viability = v_val
        if "manifold_mode" in observation and observation["manifold_mode"] in ("matched", "wrong"):
            mm = str(observation["manifold_mode"])
            if mm != self._interventions["manifold_mode"]:
                self.intervene("manifold_mode", mm)

        sensory_amps = np.asarray(observation["sensory_amps"], dtype=np.float64)
        sensory_phases = np.asarray(observation["sensory_phases"], dtype=np.float64)
        drive = self._build_sensory_drive(sensory_amps, sensory_phases)
        self._last_drive = drive

        bank_amps = np.array([float(sensory_amps[4 * b]) for b in range(N_BANKS)], dtype=np.float64)
        if not cfg.use_rim_proprioception:
            bank_amps[3] = 0.0
        bank_angles = np.array([float(sensory_phases[4 * b]) for b in range(N_BANKS)], dtype=np.float64)
        self._last_bank_amps = bank_amps
        self._last_bank_angles = bank_angles

        z_cur = self.sensory_sr_features(self._last_obs_complex)
        sector_id = int(observation.get("sector_id", 0)) % 32
        bank_sectors = list(observation.get("bank_sectors", [sector_id % 16] * N_ENTITY_BANKS))
        bank_vecs = list(observation.get("bank_vecs", [[0.0, 0.0]] * N_ENTITY_BANKS))

        # 1. Integrate continuous-time Stuart-Landau + FHN + Onset + WC + BC + Pacemaker ODE
        win = self._run_body_window(
            cfg.substeps_per_tick,
            drive=drive,
            sensory_hidden_scale=1.0,
            sensory_fb_scale=0.10,
            mouth_hidden_scale=1.0,
            hidden_mouth_scale=0.15,
            in_c1_ep=False,
        )
        self._last_fhn_flux = win["mean_flux"]

        # 2. Choose E_plan target strictly from learned body_C bank valences
        tgt_sec, tgt_vec, eplan_conf, tgt_bank = self._select_learned_eplan_target(
            sector_id, bank_sectors, bank_vecs, bank_amps,
        )

        # 3. Projective E_plan feelers (Think) vs Pseudopod glide (Act)
        lie = self._active_lie
        M_gens = lie.materialize_R_real(lie.R[self.generators])
        U_start = np.ascontiguousarray(lie.U[sector_id], dtype=np.float64)
        U_goal = np.ascontiguousarray(lie.U[tgt_sec], dtype=np.float64)

        _, mouth_probs, _ = self.mouth_logits_and_probs()
        sample_new = False

        if self.mode == "think":
            if self._plan_step == 0:
                self._reset_planner_buffers(start_sector=sector_id, target_sector_id=tgt_sec)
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
            self._last_feelers = self._decode_feelers(tgt_vec, sector_id=sector_id)

            plan_ready = (self._plan_step >= cfg.plan_n_steps + cfg.plan_n_polish) or (
                self._plan_step >= cfg.plan_n_steps // 2 and min_sharp >= cfg.plan_latch_sharpness
            )
            if plan_ready:
                self._plan_attempts += 1
                lie_dir = self._lie_spatial_dir(sector_id)
                tv_norm = float(np.linalg.norm(tgt_vec))
                if tv_norm > 1e-6 and float(np.linalg.norm(lie_dir)) > 1e-6:
                    align = float(np.dot(lie_dir, tgt_vec) / (float(np.linalg.norm(lie_dir)) * tv_norm))
                    if align > 0.25:
                        self._plan_successes += 1

                sample_new = True
                thrust_vec, out_action = self._compute_unified_thrust(
                    sector_id, z_cur, eplan_conf, tgt_vec, bank_amps, sample_new_burst=True,
                )
                step_mode = "act"
                self._act_cost_total += cfg.act_thrust_cost
                rem = int(cfg.act_commit_ticks) - 1
                if rem > 0:
                    self.mode = "act"
                    self._act_burst_remaining = rem
                else:
                    self.mode = "think"
                    self._act_burst_remaining = 0
                    self._reset_planner_buffers(start_sector=sector_id, target_sector_id=tgt_sec)
            else:
                self._think_cost_total += cfg.think_wait_cost
                thrust_vec = np.zeros(2, dtype=np.float64)
                out_action = int(np.argmax(self._alpha_plan[best_r, 0]))
                step_mode = "think"
        else:
            thrust_vec, out_action = self._compute_unified_thrust(
                sector_id, z_cur, eplan_conf, tgt_vec, bank_amps, sample_new_burst=False,
            )
            step_mode = "act"
            self._act_cost_total += cfg.act_thrust_cost
            self._act_burst_remaining -= 1
            if self._act_burst_remaining <= 0:
                self.mode = "think"
                self._reset_planner_buffers(start_sector=sector_id, target_sector_id=tgt_sec)

        # 4. Accumulate persistent centered +/-beta von Mises EP eligibility trace on Act ticks
        if step_mode == "act" and cfg.plasticity_enabled and not self._interventions["elig_zero"]:
            exec_ang = math.atan2(float(thrust_vec[1]), float(thrust_vec[0]))
            f_inh = self._current_frozen_inhibition()
            ep_res = self.ep_measure_contrast(drive, exec_ang, frozen_inh=f_inh)
            self._last_grad_ep = ep_res["grad"]
            self.elig_ep = cfg.gamma_e * self.elig_ep + ep_res["grad"]
            if cfg.use_homeostasis:
                e_nrm = float(np.linalg.norm(self.elig_ep))
                if e_nrm > cfg.elig_ep_max_fro:
                    self.elig_ep *= (cfg.elig_ep_max_fro / e_nrm)

        # 5. Update manifold oscillators (64..79) from live E_plan Lie state x_1
        best_r = int(np.argmin(self._plan_energies))
        x1_flat = self._x_plan[best_r, 1].reshape(D_T2)
        x0_flat = self._x_plan[best_r, 0].reshape(D_T2)
        self.manifold_osc = x1_flat + 1j * (0.5 * (x1_flat - x0_flat) + 0.35 * np.roll(x1_flat, 1))

        # 6. Update slow clock C4 structural filaments strictly outside C1 EP
        self._update_c4_filaments()

        # 7. Track constellation flashes
        _, _, _, intensities = self._constellation_state()
        for k, val in enumerate(intensities):
            if val >= 0.35 and self._prev_constellation_intensities[k] < 0.35:
                self._emit_flash(CONSTELLATION_NAMES[k], float(val))
        self._prev_constellation_intensities = intensities

        self._last_z_sr = z_cur
        self._last_action = int(out_action)
        self._last_probs = mouth_probs
        self._has_prev_transition = True
        self._transition_credited = False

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
            "target_bank_idx": int(tgt_bank),
            "sample_new_burst": bool(sample_new),
        }

    def observe_consequence(self, consequence: dict[str, Any]) -> None:
        if "viability" in consequence:
            self.viability = float(consequence["viability"])
        outcome = float(consequence.get("outcome", 0.0))
        cost_paid = float(consequence.get("cost_paid", 0.0))
        wall_bump = bool(consequence.get("wall_collision", False))
        _require(math.isfinite(outcome) and math.isfinite(cost_paid), "Non-finite consequence reward/cost")
        if self._has_prev_transition and not self._transition_credited:
            next_amps = np.asarray(consequence["sensory_amps"], dtype=np.float64)
            next_phases = np.asarray(consequence["sensory_phases"], dtype=np.float64)
            if not self.cfg.use_rim_proprioception:
                next_amps = next_amps.copy()
                next_amps[12:16] = 0.0
            z_cur = self.sensory_sr_features(next_amps * np.exp(1j * next_phases))
            self._update_sr_and_ep_credit(
                self._last_z_sr, self._last_action, self._last_probs,
                z_cur, outcome, cost_paid, wall_bump,
            )
            self._transition_credited = True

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

    # -----------------------------------------------------------------------
    # Slow Clock C4 Filaments, Constellations, Energy & 3D Brain Snapshot
    # -----------------------------------------------------------------------
    def _build_3d_positions(self, manifold_mode: str) -> np.ndarray:
        pos = np.zeros((N_TOTAL, 3), dtype=np.float64)
        for j in range(N_SENSORY):
            a = 2.0 * math.pi * j / float(N_SENSORY)
            pos[j] = [2.2 * math.cos(a), 0.3 * math.sin(2.0 * a), 3.2 + 0.35 * math.sin(a)]
        for o in range(N_MOTOR):
            a = 2.0 * math.pi * o / float(N_MOTOR)
            pos[N_SENSORY + o] = [2.2 * math.cos(a), -0.3 * math.sin(2.0 * a), -3.2 - 0.35 * math.sin(a)]
        golden = math.pi * (3.0 - math.sqrt(5.0))
        for m in range(BODY_REGISTERS):
            y_c = 1.0 - (2.0 * (m + 0.5) / float(BODY_REGISTERS))
            r_xy = math.sqrt(max(0.0, 1.0 - y_c * y_c))
            theta = golden * m
            cx, cy, cz = 2.4 * r_xy * math.cos(theta), 2.4 * y_c, 2.4 * r_xy * math.sin(theta)
            tx, tz = -math.sin(theta), math.cos(theta)
            pos[FIRST_HIDDEN + 2 * m] = [cx - 0.25 * tx, cy, cz - 0.25 * tz]
            pos[FIRST_HIDDEN + 2 * m + 1] = [cx + 0.25 * tx, cy, cz + 0.25 * tz]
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
        edges: list[tuple[int, int, int]] = []
        seen: set[tuple[int, int]] = set()

        def _add(i: int, j: int, cid: int) -> None:
            a, b = (i, j) if i < j else (j, i)
            if a == b or (a, b) in seen or len(edges) >= self.cfg.c4_max_edges:
                return
            seen.add((a, b))
            edges.append((a, b, cid))

        for m in range(BODY_REGISTERS):
            _add(FIRST_HIDDEN + 2 * m, FIRST_HIDDEN + 2 * m + 1, 0)
        for m in range(BODY_REGISTERS):
            _add(m, FIRST_HIDDEN + 2 * m, 2)
            _add(m, FIRST_HIDDEN + 2 * m + 1, 0)
            _add((m + 1) % N_SENSORY, FIRST_HIDDEN + 2 * m, 0)
        # Motor <-> Hidden learning filaments (role=3 eligibility so online rewiring lights up!)
        for m in range(BODY_REGISTERS):
            h0 = FIRST_HIDDEN + 2 * m
            for k in range(4):
                m_idx = N_SENSORY + ((m + k * 4) % N_MOTOR)
                _add(m_idx, h0, 3)
        for m in range(BODY_REGISTERS):
            u0 = FIRST_HIDDEN + 2 * m
            _add(u0, FIRST_HIDDEN + 2 * ((m + 1) % BODY_REGISTERS), 1)
            _add(u0, FIRST_HIDDEN + 2 * ((m + 4) % BODY_REGISTERS), 1)
            _add(u0 + 1, FIRST_HIDDEN + 2 * ((m + 5) % BODY_REGISTERS) + 1, 3)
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
            val = float(np.clip(0.08 + 0.45 * c_mag, 0.08, 0.40))
            self._c4_g[idx] = val
            self._c4_active[idx] = val >= self.cfg.c4_birth_thresh

    def _update_c4_filaments(self) -> None:
        cfg = self.cfg
        dt_macro = cfg.substeps_per_tick * cfg.dt
        n_edges = len(self._c4_edges)
        if n_edges == 0:
            return

        full_state = np.empty(N_TOTAL, dtype=np.complex128)
        full_state[:N_BODY] = self.state
        full_state[MANIFOLD_START:PM_START] = self.manifold_osc
        full_state[PM_START:] = self.pm_zr + 1j * self.pm_zi
        amps = np.abs(full_state)
        phases = np.angle(full_state)

        ei = self._c4_i
        ej = self._c4_j
        ecid = self._c4_cid
        in_body = self._c4_in_body

        c_term = np.full(n_edges, 0.12, dtype=np.float64)
        c_term[in_body] = np.minimum(1.0, np.abs(self.body_C[ei[in_body], ej[in_body]]) * 3.5)

        elig_term = np.zeros(n_edges, dtype=np.float64)
        if not self._interventions["elig_zero"]:
            elig_term[in_body] = np.minimum(
                0.65, np.abs(self.elig_ep[ei[in_body], ej[in_body]]) * 2.5 + self._ep_plasticity_pulse * 0.45
            )
        else:
            elig_term[ecid == 3] = 0.0

        ctx_term = np.zeros(n_edges, dtype=np.float64)
        bh = self._c4_both_hid
        if np.any(bh):
            ri = (ei[bh] - FIRST_HIDDEN) // UNITS_PER_REGISTER
            rj = (ej[bh] - FIRST_HIDDEN) // UNITS_PER_REGISTER
            diff_r = ri != rj
            vals = np.zeros(len(ri), dtype=np.float64)
            if np.any(diff_r):
                vals[diff_r] = np.abs(self.W_ctx[ri[diff_r], rj[diff_r]]) + np.abs(self.W_seq_c[ri[diff_r], 0, rj[diff_r], 0])
            ctx_term[bh] = vals
        if self._interventions["wc_zero"]:
            ctx_term[ecid == 1] = 0.0

        sync = 0.45 * np.minimum(2.0, amps[ei] * amps[ej]) * np.maximum(0.0, np.cos(phases[ei] - phases[ej]))
        aff = np.clip(c_term + elig_term + ctx_term + sync, 0.0, 1.0)

        node_sum = np.zeros(N_TOTAL, dtype=np.float64)
        node_deg = np.zeros(N_TOTAL, dtype=np.float64)
        np.add.at(node_sum, ei, self._c4_g)
        np.add.at(node_sum, ej, self._c4_g)
        np.add.at(node_deg, ei, 1.0)
        np.add.at(node_deg, ej, 1.0)
        node_mean = np.where(node_deg > 0.0, node_sum / np.maximum(node_deg, 1.0), 0.0)
        prune_p = cfg.c4_gamma_prune * np.maximum(0.0, node_mean - cfg.c4_s_target)

        rate = dt_macro / cfg.c4_tau
        g_old = self._c4_g
        dg = cfg.c4_alpha_grow * aff * (1.0 - g_old) - (cfg.c4_gamma_decay + prune_p[ei] + prune_p[ej]) * g_old
        g_new = np.clip(g_old + rate * dg, 0.0, 1.0)

        birth = (~self._c4_active) & (g_new >= cfg.c4_birth_thresh)
        prune = self._c4_active & (g_new < cfg.c4_prune_thresh)
        self._c4_active = (self._c4_active | birth) & (~prune)
        g_new = np.where(prune, 0.0, g_new)

        self._c4_delta = (g_new - g_old) / dt_macro
        self._c4_g = g_new

        c_tilde = g_new * np.exp(1j * (phases[ei] - phases[ej]))
        c_tilde[in_body] = self.body_C[ei[in_body], ej[in_body]]
        self._c4_torque = np.imag(np.conj(full_state[ei]) * c_tilde * full_state[ej])

    def _constellation_state(self) -> tuple[str, list[int], float, np.ndarray]:
        p = self.register_powers()
        pa = np.maximum(0.0, p - self.cfg.lit_threshold)
        i_mem = float(min(1.0, float(np.max(pa)) / 1.2))
        i_wc = 0.0 if self._interventions["wc_zero"] else float(np.max(self.wc))
        i_on = float(self.onset_state[1])
        i_el = 0.0 if self._interventions["elig_zero"] else float(
            min(1.0, 0.55 * self._ep_plasticity_pulse + 0.35 * min(1.0, float(np.linalg.norm(self.elig_ep)) / 3.0)
                + 0.35 * min(1.0, float(np.linalg.norm(self.e_ctx)) + float(np.max(self.bc))))
        )
        i_ro = float(min(1.0, max(0.0, 0.25 + 0.70 * self._last_plan_sharpness))) if self.mode == "think" else 0.12
        intensities = np.array([i_mem, i_wc, i_on, i_el, i_ro], dtype=np.float64)
        top_idx = int(np.argmax(intensities))

        node_ids: list[int] = []
        if top_idx == 0:
            for m in np.where(pa > 0.0)[0]:
                node_ids.extend([FIRST_HIDDEN + 2 * int(m), FIRST_HIDDEN + 2 * int(m) + 1])
        elif top_idx == 1:
            for m in np.where(self.wc > 0.25)[0]:
                node_ids.extend([FIRST_HIDDEN + 2 * int(m), FIRST_HIDDEN + 2 * int(m) + 1])
        elif top_idx == 2:
            node_ids.extend(list(range(N_SENSORY)))
        elif top_idx == 3:
            node_ids.extend(list(range(N_SENSORY, FIRST_HIDDEN)))
            for m in range(BODY_REGISTERS):
                node_ids.append(FIRST_HIDDEN + 2 * m)
        else:
            node_ids.extend(list(range(MANIFOLD_START, PM_START)))
            node_ids.extend(list(range(N_SENSORY, FIRST_HIDDEN)))
        return CONSTELLATION_NAMES[top_idx], sorted(set(node_ids)), float(intensities[top_idx]), intensities

    def _emit_flash(self, ctype: str, intensity: float) -> None:
        self._flash_events.append({
            "step": int(self.step_count),
            "type": str(ctype),
            "intensity": round(float(intensity), 5),
        })
        if len(self._flash_events) > 16:
            self._flash_events = self._flash_events[-16:]

    def _compute_coherence(self) -> float:
        _, probs, _ = self.mouth_logits_and_probs()
        pm_r = float(np.hypot(np.mean(self.pm_zr), np.mean(self.pm_zi)) / max(math.sqrt(self.cfg.pm_mu), 1.0))
        mouth_coh = float(np.max(probs))
        return float(min(1.0, max(0.0, 0.60 * mouth_coh + 0.40 * min(1.0, pm_r))))

    def compute_energy(self) -> float:
        """Exact physical Hamiltonian E_body(z; C, D) + E_plan."""
        z = self.state
        a2 = np.abs(z) ** 2
        pot = np.sum(-0.5 * self.excitability * a2 - 0.25 * self.cubic * (a2 ** 2) + (1.0 / 6.0) * self.quintic * (a2 ** 3))
        coup = -0.5 * float(np.real(np.vdot(z, self.body_C @ z)))
        drv = -float(np.real(np.vdot(self._last_drive, z)))
        return float(pot + coup + drv + 0.25 * self._last_plan_energy)

    def get_brain_snapshot(self) -> dict[str, Any]:
        """Return JSON-serializable 144-oscillator state, C4 filaments, constellations, and telemetry."""
        full_state = np.empty(N_TOTAL, dtype=np.complex128)
        full_state[:N_BODY] = self.state
        full_state[MANIFOLD_START:PM_START] = self.manifold_osc
        full_state[PM_START:] = self.pm_zr + 1j * self.pm_zi

        p_reg = self.register_powers()
        lit_norm = np.clip((p_reg - self.cfg.lit_threshold) / 1.2, 0.0, 1.0)
        onset_val = float(self.onset_state[1])
        wc_vals = np.zeros(BODY_REGISTERS, dtype=np.float64) if self._interventions["wc_zero"] else self.wc
        if self._interventions["elig_zero"]:
            elig_reg = np.zeros(BODY_REGISTERS, dtype=np.float64)
            elig_motor = np.zeros(N_MOTOR, dtype=np.float64)
        else:
            ep_h_row = np.linalg.norm(self.elig_ep[FIRST_HIDDEN:, :], axis=1).reshape(BODY_REGISTERS, 2).mean(axis=1)
            elig_reg = np.clip(
                0.55 * np.linalg.norm(self.e_ctx, axis=1) + 0.45 * self.bc + 0.50 * ep_h_row + 0.55 * self._ep_plasticity_pulse,
                0.0, 1.0,
            )
            ep_m_row = np.linalg.norm(self.elig_ep[N_SENSORY:FIRST_HIDDEN, FIRST_HIDDEN:], axis=1)
            elig_motor = np.clip(0.55 * ep_m_row + 0.70 * self._ep_plasticity_pulse, 0.0, 1.0)
        roll_val = float(self._last_plan_sharpness) if self.mode == "think" else 0.12

        oscillators: list[dict[str, Any]] = []
        for idx in range(N_TOTAL):
            z = full_state[idx]
            amp = float(abs(z))
            phase = float(math.atan2(z.imag, z.real))
            p_on = p_wc = p_el = p_ro = p_mem = 0.0
            if idx < N_SENSORY:
                mod = "sensory"
                p_on = min(1.0, onset_val + 0.35 * float(abs(self._last_obs_complex[idx])))
            elif idx < FIRST_HIDDEN:
                mod = "motor"
                p_ro = roll_val
                p_el = float(elig_motor[idx - N_SENSORY])
            elif idx < MANIFOLD_START:
                mod = "hidden"
                r_idx = (idx - FIRST_HIDDEN) // UNITS_PER_REGISTER
                p_mem = float(lit_norm[r_idx])
                p_wc = float(wc_vals[r_idx])
                p_el = float(elig_reg[r_idx])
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
        elig_norm = 0.0 if self._interventions["elig_zero"] else float(
            np.linalg.norm(self.e_ctx) + 0.35 * np.linalg.norm(self.elig_ep)
        )
        c4_mean = float(np.mean(self._c4_g[active_idx])) if len(active_idx) > 0 else 0.0
        plan_sr = float(self._plan_successes / float(max(self._plan_attempts, 1)))
        valences = self.learned_bank_valences()

        telemetry = {
            "step": int(self.step_count),
            "t": float(self.t),
            "coherence": round(self._compute_coherence(), 5),
            "energy": round(self.compute_energy(), 5),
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
            # Stage 4 online learning & homeostasis metrics
            "body_c_norm": round(self.body_c_norm(), 5),
            "body_c_drift": round(self.body_c_drift_norm(), 5),
            "delta_body_c_step": round(float(self._last_delta_body_c), 6),
            "w_ctx_norm": round(float(np.linalg.norm(self.W_ctx)), 5),
            "e_ctx_norm": round(float(np.linalg.norm(self.e_ctx)), 5),
            "elig_ep_norm": round(float(np.linalg.norm(self.elig_ep)), 5),
            "delta_td": round(float(self._last_delta_td), 5),
            "r_baseline_ema": round(float(self.r_baseline_ema), 5),
            "learned_valences": [round(float(v), 5) for v in valences],
            "target_bank_idx": int(self._target_bank_idx),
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
