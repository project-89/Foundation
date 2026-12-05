#!/usr/bin/env python3
"""
EXP-LP-034: 3D Diamond [H-STIFF] Helicity Modulus (K_R / K_bare) &
Exact Single-Vortex Core Energy (R_0^6 vs. R_0^4)
===================================================================
Pure physics / mathematics / geometry (NumPy / SciPy / Numba / Matplotlib).
Zero AI, zero neural networks, zero hardcoded absolute paths.

Directly tests the two sharpest open physics questions from the alpha rigor
audit (`ALPHA_2PI_ROLE_AUDIT_2026-07-05.md` and `VORTEX_VP_SCOPING.md`):

  Test A — Exact Helicity Modulus (Upsilon = K_R) on 2D Square & 3D Diamond:
    1. Benchmark 1 (2D Square static XY, L = 12, 16, 24):
       Exact Fisher-Barber-Jasnow helicity modulus via Wolff cluster MC
       (cross-checked against Metropolis MC). Reproduces the classic
       bare-vs-renormalized BKT gap: K_c^{2D sq} ~ 1.120 vs Upsilon(K_c) = 2/pi
       = 0.63662, while at K_bare = 2/pi the static lattice is disordered.
    2. Benchmark 2 (3D Diamond static XY, L = 4, 6, 8, 10; N = 2 L^3 sites):
       Exact Wolff cluster MC mapping Upsilon(K)/K, L*Upsilon(L,K) stiffness
       crossings, and XY Binder cumulant U_4(L,K) crossings across K in
       [0.30, 1.70]. Locates the exact 3D diamond XY critical coupling
       K_{c,3D}^{diamond} ~ 0.76 (a genuine 3D XY transition, NOT 2D BKT
       2/pi = 0.6366, where static 3D diamond is disordered!) and measures
       spin-wave softening at K_bulk = 16/pi^2 = 1.6211.
    3. Direct [H-STIFF] Test (Active Shannon + Fiedler CLR on 3D Diamond,
       L = 4, 6, 8):
       Implements the exact Shannon + Fiedler CLR co-evolution from paper.tex
       Eq. (1)-(6) / `shannon_clr_Kdot` across:
         (a) Uniform bulk PLM (T = 0)
         (b) Clean zero-drive periodic vortex-antivortex line pair PLM (T = 0)
         (c) Paper `da1` circulation-driven Shannon+Fiedler vortex PLM (T = 0)
         (d) Paper Remark chiral vortex fixed point (theta_A = +phi, theta_B = -phi)
         (e) Finite-noise Langevin / thermal states (T = D > 0) on CLR-frozen
             PLM couplings AND simultaneously active CLR+Langevin at the Band
             Edge (K/D = 2/pi) and bulk operating point (K_bulk/D = 16/pi^2).
       At every converged PLM, computes BOTH naive bond averages (K_bulk, K_all,
       affine Upsilon_aff) AND the exact macroscopic twist helicity modulus
       Upsilon_mech = (1/V_eff) [H_{phi,phi} - g^T H_{theta,theta}^+ g]
       (verified to machine precision against direct finite-difference twist
       energy minimization) AND finite-T thermal Upsilon_th(D) (verified to
       match Upsilon_mech in the D -> 0^+ limit and cross-checked between
       Wolff MC and overdamped Langevin SDE).

  Test B — Exact 3D Diamond Single-Vortex-Line Core Energy & Dual Fugacity
           (R_0^6 vs. R_0^4):
    1. 2D Square Calibration Benchmark (R_max = 12..32):
       Relaxes exact cosine XY and quadratic Villain vortices to |grad E|_inf
       < 1e-13 via L-BFGS-B + exact sparse Newton-Raphson. Verifies exact
       Villain core energy pi*(gamma_E + (3/2)*ln 2) = 5.07976 and exact
       cosine XY core energy ~ 4.060.
    2. 3D Diamond Straight 2*pi Vortex Lines along [110], [111], [100]
       (periodic along vortex axis, open transverse cylinders L_perp = R/d_nn
       in {8, 12, 16, 20}):
       Scans the irreducible transverse unit cell to find the global minimum-
       energy vortex core center, verifies exact elastic log-slope pi*K_trans
       to < 0.5%, extracts exact dimensionless core energy eps_core for:
         - nonlinear cosine XY (uniform K),
         - exact quadratic Villain (lattice Green's function),
         - active CLR binary-K melted core,
       under all canonical length/slab normalizations (per stiffness-normalized
       slab 4 a_lat, per d_nn = sqrt(3) a_lat, per pierced chair hexagon).
    3. Minimal Closed 3D Vortex Loop (Dual Chair Hexagon — 6 pierced primal
       chair hexagons around 1 flipped primal bond, L = 6, 8, 10) AND Single
       Primal Chair-Hexagon 2*pi Twist / Character Loop:
       Verifies Foster's exact finite-size Villain theorem
       E_loop^{Villain}(L) = pi^2 * (1 + 1/(2 L^3)) -> pi^2, computes exact
       cosine-XY index-1 saddle energy E_saddle^{XY}, and compares Boltzmann &
       character dual weights directly against R_0(2/pi)^6 = 7.76956e-4 and
       R_0(2/pi)^4 = 8.45144e-3.

Outputs (strictly relative to script directory):
  - results/kz_pilot_2026-12-01/exp_lp034_diamond_hstiff_vortex_core.json
  - results/kz_pilot_2026-12-01/fig42_diamond_hstiff_vortex_core.png
  - figures/fig42_diamond_hstiff_vortex_core.png (identical mirror copy)
"""

from __future__ import annotations

import hashlib
import json
import math
import sys
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numba import njit
from scipy.linalg import eigh
from scipy.optimize import brentq, minimize
from scipy.sparse import csc_matrix, csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh, spsolve
from scipy.special import i0, i1

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from diamond_lattice import A_PRIM_INT, DELTA_INT, DiamondLattice, build_diamond_lattice, min_image_vec
from inertial_clr_engine import bessel_r0_scalar, bulk_clr_equilibrium, compute_hex_windings

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp034_diamond_hstiff_vortex_core.json"
OUT_FIG_RESULTS = RESULTS_DIR / "fig42_diamond_hstiff_vortex_core.png"
OUT_FIG_MIRROR = FIGURES_DIR / "fig42_diamond_hstiff_vortex_core.png"

K_BKT = 2.0 / math.pi
K_BULK_ALPHA = 16.0 / (math.pi ** 2)
R0_BKT = float(i1(K_BKT) / i0(K_BKT))
R0_POW4 = R0_BKT ** 4
R0_POW6 = R0_BKT ** 6
EULER_GAMMA = 0.5772156649015329
EPS_VILLAIN_SQ_EXACT = math.pi * (EULER_GAMMA + 1.5 * math.log(2.0))


def r0_vec(K: np.ndarray) -> np.ndarray:
    """Exact Bessel ratio R_0(K) = I_1(K)/I_0(K) without overflow."""
    Kc = np.clip(K, 0.0, 200.0)
    out = np.zeros_like(Kc, dtype=np.float64)
    pos = Kc > 1e-12
    # Use exponentially scaled i1e/i0e via scipy.special? i1/i0 is safe up to K=200
    from scipy.special import i0e, i1e
    out[pos] = i1e(Kc[pos]) / i0e(Kc[pos])
    return out


# =============================================================================
# PART 1: EXACT NUMBA WOLFF CLUSTER MC & METROPOLIS / LANGEVIN ENGINES
# =============================================================================

@njit(cache=True)
def _wolff_update_general(
    theta: np.ndarray,
    nbr_idx: np.ndarray,      # (N, z) int32
    nbr_K: np.ndarray,        # (N, z) float64  (dimensionless beta * K_ij >= 0)
    n_clusters: int,
) -> int:
    """
    Exact Wolff (1989) single-cluster reflection update for arbitrary XY graph
    with heterogeneous nonnegative bond couplings beta * K_ij >= 0.
    Returns total flipped spins across n_clusters updates.
    """
    N = theta.shape[0]
    z = nbr_idx.shape[1]
    in_cluster = np.zeros(N, dtype=np.int8)
    stack = np.empty(N, dtype=np.int32)
    total_flipped = 0

    for _ in range(n_clusters):
        alpha = np.random.random() * (2.0 * math.pi)
        rx = math.cos(alpha)
        ry = math.sin(alpha)
        seed = int(np.random.random() * N)
        if seed >= N:
            seed = N - 1

        in_cluster[seed] = 1
        stack[0] = seed
        top = 1
        n_marked = 1
        marked = np.empty(N, dtype=np.int32)
        marked[0] = seed

        while top > 0:
            top -= 1
            i = stack[top]
            si_r = math.cos(theta[i]) * rx + math.sin(theta[i]) * ry
            for k in range(z):
                j = nbr_idx[i, k]
                if in_cluster[j] != 0:
                    continue
                Kij = nbr_K[i, k]
                if Kij <= 0.0:
                    continue
                sj_r = math.cos(theta[j]) * rx + math.sin(theta[j]) * ry
                prod = si_r * sj_r
                if prod > 0.0:
                    p_add = 1.0 - math.exp(-2.0 * Kij * prod)
                    if np.random.random() < p_add:
                        in_cluster[j] = 1
                        stack[top] = j
                        top += 1
                        marked[n_marked] = j
                        n_marked += 1

        # Reflect all cluster spins across hyperplane perpendicular to r_hat:
        # theta' = pi + 2*alpha - theta  (reverses s . r_hat, preserves orthogonal component)
        two_a_pi = math.pi + 2.0 * alpha
        for idx in range(n_marked):
            v = marked[idx]
            theta[v] = (two_a_pi - theta[v]) % (2.0 * math.pi)
            in_cluster[v] = 0
        total_flipped += n_marked

    return total_flipped


@njit(cache=True)
def _metropolis_sweep_general(
    theta: np.ndarray,
    nbr_idx: np.ndarray,
    nbr_K: np.ndarray,
    step_width: float,
) -> float:
    """Single full Metropolis sweep (used for exact cross-validation of Wolff)."""
    N = theta.shape[0]
    z = nbr_idx.shape[1]
    acc = 0
    for i in range(N):
        old_th = theta[i]
        new_th = (old_th + (2.0 * np.random.random() - 1.0) * step_width) % (2.0 * math.pi)
        dE = 0.0
        for k in range(z):
            Kij = nbr_K[i, k]
            if Kij > 0.0:
                tj = theta[nbr_idx[i, k]]
                dE += Kij * (math.cos(tj - old_th) - math.cos(tj - new_th))
        if dE <= 0.0 or np.random.random() < math.exp(-dE):
            theta[i] = new_th
            acc += 1
    return acc / float(N)


@njit(cache=True)
def _measure_observables_mc(
    theta: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    bond_K: np.ndarray,       # physical K_b (or dimensionless K_b when T=1)
    bond_dr: np.ndarray,      # (E, dim) float64
) -> tuple[float, np.ndarray, np.ndarray, float]:
    """
    Compute instantaneous:
      - E_bond = -sum_b K_b cos(dtheta_b)
      - C_alpha = sum_b K_b (dr_{b,alpha})^2 cos(dtheta_b)
      - J_alpha = sum_b K_b dr_{b,alpha} sin(dtheta_b)
      - M2 = |sum_i exp(i theta_i)|^2 / N^2
    """
    N = theta.shape[0]
    E = bond_u.shape[0]
    dim = bond_dr.shape[1]
    C = np.zeros(dim, dtype=np.float64)
    J = np.zeros(dim, dtype=np.float64)
    energy = 0.0
    for b in range(E):
        Kb = bond_K[b]
        if Kb == 0.0:
            continue
        dth = theta[bond_v[b]] - theta[bond_u[b]]
        c = math.cos(dth)
        s = math.sin(dth)
        energy -= Kb * c
        for a in range(dim):
            dr = bond_dr[b, a]
            C[a] += Kb * dr * dr * c
            J[a] += Kb * dr * s

    mx = 0.0
    my = 0.0
    for i in range(N):
        mx += math.cos(theta[i])
        my += math.sin(theta[i])
    m2 = (mx * mx + my * my) / (float(N) * float(N))
    return energy, C, J, m2


@njit(cache=True)
def _run_wolff_mc_blocked(
    nbr_idx: np.ndarray,
    nbr_betaK: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    bond_K: np.ndarray,
    bond_dr: np.ndarray,
    V_eff: np.ndarray,
    T_temp: float,
    n_equil: int,
    n_blocks: int,
    sweeps_per_block: int,
    clusters_per_sweep: int,
    seed: int,
    theta_init: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Blocked Wolff MC with exact jackknife error bars.
    Returns per-block means of:
      ups_blk: (n_blocks, dim) helicity modulus Upsilon_alpha (in units of bond_K!)
      C_blk:   (n_blocks, dim) diamagnetic/affine stiffness C_alpha / V_eff
      J2_blk:  (n_blocks, dim) paramagnetic susceptibility Var(J_alpha)/(T*V_eff)
      m_blk:   (n_blocks,)     <|m|>
      m2_blk:  (n_blocks,)     <m^2>
      m4_blk:  (n_blocks,)     <m^4>
      e_blk:   (n_blocks,)     <E>/N
    """
    np.random.seed(seed)
    theta = theta_init.copy()
    dim = bond_dr.shape[1]
    N = theta.shape[0]

    for _ in range(n_equil):
        _wolff_update_general(theta, nbr_idx, nbr_betaK, clusters_per_sweep)

    ups_blk = np.zeros((n_blocks, dim), dtype=np.float64)
    C_blk = np.zeros((n_blocks, dim), dtype=np.float64)
    J2_blk = np.zeros((n_blocks, dim), dtype=np.float64)
    m_blk = np.zeros(n_blocks, dtype=np.float64)
    m2_blk = np.zeros(n_blocks, dtype=np.float64)
    m4_blk = np.zeros(n_blocks, dtype=np.float64)
    e_blk = np.zeros(n_blocks, dtype=np.float64)

    inv_S = 1.0 / float(sweeps_per_block)
    for blk in range(n_blocks):
        sum_C = np.zeros(dim, dtype=np.float64)
        sum_J = np.zeros(dim, dtype=np.float64)
        sum_J2 = np.zeros(dim, dtype=np.float64)
        sum_m = 0.0
        sum_m2 = 0.0
        sum_m4 = 0.0
        sum_e = 0.0
        for _ in range(sweeps_per_block):
            _wolff_update_general(theta, nbr_idx, nbr_betaK, clusters_per_sweep)
            en, C, J, m2 = _measure_observables_mc(theta, bond_u, bond_v, bond_K, bond_dr)
            sum_e += en / float(N)
            sum_m += math.sqrt(m2)
            sum_m2 += m2
            sum_m4 += m2 * m2
            for a in range(dim):
                sum_C[a] += C[a]
                sum_J[a] += J[a]
                sum_J2[a] += J[a] * J[a]

        e_blk[blk] = sum_e * inv_S
        m_blk[blk] = sum_m * inv_S
        m2_blk[blk] = sum_m2 * inv_S
        m4_blk[blk] = sum_m4 * inv_S
        for a in range(dim):
            mean_C = sum_C[a] * inv_S
            mean_J = sum_J[a] * inv_S
            mean_J2 = sum_J2[a] * inv_S
            var_J = max(mean_J2 - mean_J * mean_J, 0.0)
            C_blk[blk, a] = mean_C / V_eff[a]
            J2_blk[blk, a] = (var_J / T_temp) / V_eff[a]
            ups_blk[blk, a] = C_blk[blk, a] - J2_blk[blk, a]

    return ups_blk, C_blk, J2_blk, m_blk, m2_blk, m4_blk, e_blk


@njit(cache=True)
def _run_langevin_frozen_K(
    theta_init: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    bond_K: np.ndarray,
    bond_dr: np.ndarray,
    V_eff: np.ndarray,
    D_noise: float,
    dt: float,
    n_equil: int,
    n_blocks: int,
    steps_per_block: int,
    sample_stride: int,
    seed: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Exact overdamped Langevin SDE:
      dtheta_i = (sum_{j~i} K_ij sin(theta_j - theta_i)) dt + sqrt(2 D dt) N(0,1)
    Stationary distribution: P(theta) proportional to exp(-H(theta)/D).
    Used to verify exact T = D equivalence with Wolff MC and measure thermal
    stiffness directly under dynamical noise.
    """
    np.random.seed(seed)
    theta = theta_init.copy()
    N = theta.shape[0]
    E = bond_u.shape[0]
    dim = bond_dr.shape[1]
    noise_amp = math.sqrt(2.0 * D_noise * dt)
    torque = np.empty(N, dtype=np.float64)

    for _ in range(n_equil):
        for i in range(N):
            torque[i] = 0.0
        for b in range(E):
            Kb = bond_K[b]
            if Kb > 0.0:
                u = bond_u[b]
                v = bond_v[b]
                t = Kb * math.sin(theta[v] - theta[u])
                torque[u] += t
                torque[v] -= t
        for i in range(N):
            theta[i] = (theta[i] + dt * torque[i] + noise_amp * np.random.normal()) % (2.0 * math.pi)

    ups_blk = np.zeros((n_blocks, dim), dtype=np.float64)
    C_blk = np.zeros((n_blocks, dim), dtype=np.float64)
    J2_blk = np.zeros((n_blocks, dim), dtype=np.float64)

    for blk in range(n_blocks):
        sum_C = np.zeros(dim, dtype=np.float64)
        sum_J = np.zeros(dim, dtype=np.float64)
        sum_J2 = np.zeros(dim, dtype=np.float64)
        n_samp = 0
        for st in range(steps_per_block):
            for i in range(N):
                torque[i] = 0.0
            for b in range(E):
                Kb = bond_K[b]
                if Kb > 0.0:
                    u = bond_u[b]
                    v = bond_v[b]
                    t = Kb * math.sin(theta[v] - theta[u])
                    torque[u] += t
                    torque[v] -= t
            for i in range(N):
                theta[i] = (theta[i] + dt * torque[i] + noise_amp * np.random.normal()) % (2.0 * math.pi)
            if (st + 1) % sample_stride == 0:
                _, C, J, _ = _measure_observables_mc(theta, bond_u, bond_v, bond_K, bond_dr)
                for a in range(dim):
                    sum_C[a] += C[a]
                    sum_J[a] += J[a]
                    sum_J2[a] += J[a] * J[a]
                n_samp += 1

        inv_n = 1.0 / float(n_samp)
        for a in range(dim):
            mean_C = sum_C[a] * inv_n
            mean_J = sum_J[a] * inv_n
            mean_J2 = sum_J2[a] * inv_n
            var_J = max(mean_J2 - mean_J * mean_J, 0.0)
            C_blk[blk, a] = mean_C / V_eff[a]
            J2_blk[blk, a] = (var_J / D_noise) / V_eff[a]
            ups_blk[blk, a] = C_blk[blk, a] - J2_blk[blk, a]

    return ups_blk, C_blk, J2_blk


def build_2d_square_graph(L: int) -> dict:
    """Build periodic L x L 2D square lattice with unit lattice spacing a = 1."""
    N = L * L
    E = 2 * N
    bond_u = np.zeros(E, dtype=np.int32)
    bond_v = np.zeros(E, dtype=np.int32)
    bond_dr = np.zeros((E, 2), dtype=np.float64)
    nbr_idx = np.zeros((N, 4), dtype=np.int32)

    def idx(x: int, y: int) -> int:
        return (y % L) * L + (x % L)

    for y in range(L):
        for x in range(L):
            i = idx(x, y)
            ixp = idx(x + 1, y)
            ixm = idx(x - 1, y)
            iyp = idx(x, y + 1)
            iym = idx(x, y - 1)
            # Horizontal bond
            bx = i
            bond_u[bx] = i
            bond_v[bx] = ixp
            bond_dr[bx] = (1.0, 0.0)
            # Vertical bond
            by = N + i
            bond_u[by] = i
            bond_v[by] = iyp
            bond_dr[by] = (0.0, 1.0)

            nbr_idx[i] = (ixp, ixm, iyp, iym)

    V_eff = np.sum(bond_dr ** 2, axis=0)  # [L^2, L^2]
    assert np.allclose(V_eff, float(N))
    return {
        "L": L, "N": N, "E": E,
        "bond_u": bond_u, "bond_v": bond_v, "bond_dr": bond_dr,
        "nbr_idx": nbr_idx, "V_eff": V_eff,
    }


def build_diamond_mc_graph(lat: DiamondLattice, K_arr: np.ndarray) -> dict:
    """Pack DiamondLattice + bond couplings K_arr into Numba-ready MC arrays."""
    N = lat.n_sites
    nbr_K = np.zeros((N, 4), dtype=np.float64)
    for i in range(N):
        for k in range(4):
            nbr_K[i, k] = max(float(K_arr[lat.site_bonds[i, k]]), 0.0)
    V_eff = np.sum(lat.bond_vec ** 2, axis=0)  # [4 L^3, 4 L^3, 4 L^3] for a_lat=1
    return {
        "N": N, "E": lat.n_bonds,
        "bond_u": lat.bond_u.astype(np.int32),
        "bond_v": lat.bond_v.astype(np.int32),
        "bond_dr": lat.bond_vec.astype(np.float64),
        "nbr_idx": lat.site_nbrs.astype(np.int32),
        "nbr_K": nbr_K,
        "V_eff": V_eff,
    }


def summarize_mc_blocks(
    ups_blk: np.ndarray,
    C_blk: np.ndarray,
    J2_blk: np.ndarray,
    m_blk: np.ndarray,
    m2_blk: np.ndarray,
    m4_blk: np.ndarray,
    e_blk: np.ndarray,
) -> dict:
    """Compute isotropic means and jackknife standard errors from MC blocks."""
    n_blk = ups_blk.shape[0]
    ups_iso_blk = np.mean(ups_blk, axis=1)
    C_iso_blk = np.mean(C_blk, axis=1)
    J2_iso_blk = np.mean(J2_blk, axis=1)

    # Jackknife Binder cumulant U_4^{XY} = 2 - <m^4> / <m^2>^2 in [0, 1]
    m2_mean = float(np.mean(m2_blk))
    m4_mean = float(np.mean(m4_blk))
    U4_full = 2.0 - m4_mean / max(m2_mean * m2_mean, 1e-30)
    U4_jk = np.empty(n_blk, dtype=np.float64)
    for i in range(n_blk):
        m2_i = (np.sum(m2_blk) - m2_blk[i]) / (n_blk - 1)
        m4_i = (np.sum(m4_blk) - m4_blk[i]) / (n_blk - 1)
        U4_jk[i] = 2.0 - m4_i / max(m2_i * m2_i, 1e-30)
    U4_err = float(math.sqrt((n_blk - 1) / n_blk * np.sum((U4_jk - np.mean(U4_jk)) ** 2)))

    return {
        "upsilon": float(np.mean(ups_iso_blk)),
        "upsilon_err": float(np.std(ups_iso_blk, ddof=1) / math.sqrt(n_blk)),
        "upsilon_axes": [float(x) for x in np.mean(ups_blk, axis=0)],
        "upsilon_axes_err": [float(x) for x in np.std(ups_blk, axis=0, ddof=1) / math.sqrt(n_blk)],
        "C_affine": float(np.mean(C_iso_blk)),
        "J2_paramag": float(np.mean(J2_iso_blk)),
        "mag": float(np.mean(m_blk)),
        "mag_err": float(np.std(m_blk, ddof=1) / math.sqrt(n_blk)),
        "U4_XY": float(U4_full),
        "U4_XY_err": float(U4_err),
        "energy_per_site": float(np.mean(e_blk)),
    }


def run_benchmark1_2d_square() -> dict:
    """
    Benchmark 1: 2D Square static XY (L = 12, 16, 24).
    Verify T=0 normalization (Upsilon = K identically), Wolff vs Metropolis
    cross-check, and BKT bare-vs-renormalized gap (K_bare ~ 1.12 vs Upsilon = 2/pi = 0.6366).
    """
    print("\n=== TEST A.1: Benchmark 1 — 2D Square Static XY (L = 12, 16, 24) ===")
    # 1. Zero-T exact normalization sanity check
    g12 = build_2d_square_graph(12)
    th0 = np.zeros(g12["N"], dtype=np.float64)
    K_test = np.full(g12["E"], 1.234567, dtype=np.float64)
    _, C0, J0, _ = _measure_observables_mc(th0, g12["bond_u"], g12["bond_v"], K_test, g12["bond_dr"])
    ups_t0 = C0 / g12["V_eff"]
    assert np.allclose(ups_t0, 1.234567, atol=1e-14), f"2D normalization failed: {ups_t0}"
    print(f"  [Normalization check PASS] theta==0, K=1.234567 -> Upsilon_x={ups_t0[0]:.12f}, Upsilon_y={ups_t0[1]:.12f}")

    # 2. Wolff vs Metropolis exact cross-check at L=12, K=1.12
    nbr_K_112 = np.full((g12["N"], 4), 1.12, dtype=np.float64)
    bond_K_112 = np.full(g12["E"], 1.12, dtype=np.float64)
    uw, Cw, Jw, mw, m2w, m4w, ew = _run_wolff_mc_blocked(
        g12["nbr_idx"], nbr_K_112, g12["bond_u"], g12["bond_v"], bond_K_112,
        g12["bond_dr"], g12["V_eff"], 1.0, 2000, 16, 600, 4, 101, np.zeros(g12["N"])
    )
    sw = summarize_mc_blocks(uw, Cw, Jw, mw, m2w, m4w, ew)
    # Run Metropolis at same L=12, K=1.12
    np.random.seed(202)
    th_m = np.zeros(g12["N"], dtype=np.float64)
    for _ in range(4000):
        _metropolis_sweep_general(th_m, g12["nbr_idx"], nbr_K_112, 1.4)
    m_ups_blk = np.zeros((16, 2), dtype=np.float64)
    for blk in range(16):
        sC = np.zeros(2); sJ = np.zeros(2); sJ2 = np.zeros(2)
        for _ in range(800):
            _metropolis_sweep_general(th_m, g12["nbr_idx"], nbr_K_112, 1.4)
            _, C, J, _ = _measure_observables_mc(th_m, g12["bond_u"], g12["bond_v"], bond_K_112, g12["bond_dr"])
            sC += C; sJ += J; sJ2 += J * J
        sC /= 800.0; sJ /= 800.0; sJ2 /= 800.0
        m_ups_blk[blk] = (sC - (sJ2 - sJ * sJ)) / g12["V_eff"]
    metro_ups = float(np.mean(m_ups_blk))
    metro_err = float(np.std(np.mean(m_ups_blk, axis=1), ddof=1) / math.sqrt(16))
    z_diff = abs(sw["upsilon"] - metro_ups) / math.hypot(sw["upsilon_err"], metro_err)
    print(f"  [Wolff vs Metropolis @ L=12, K=1.12] Wolff={sw['upsilon']:.5f}±{sw['upsilon_err']:.5f}, "
          f"Metro={metro_ups:.5f}±{metro_err:.5f} (|Delta|/sigma = {z_diff:.2f})")

    # 3. Full K sweep across L = 12, 16, 24
    K_grid = [0.50, K_BKT, 0.75, 0.85, 0.95, 1.02, 1.07, 1.1199, 1.16, 1.22, 1.35, 1.50]
    by_L = {}
    for L in [12, 16, 24]:
        g = build_2d_square_graph(L)
        rows = []
        for k_idx, K in enumerate(K_grid):
            nbr_K = np.full((g["N"], 4), K, dtype=np.float64)
            bond_K = np.full(g["E"], K, dtype=np.float64)
            ups_b, C_b, J2_b, m_b, m2_b, m4_b, e_b = _run_wolff_mc_blocked(
                g["nbr_idx"], nbr_K, g["bond_u"], g["bond_v"], bond_K,
                g["bond_dr"], g["V_eff"], 1.0,
                n_equil=2500, n_blocks=16, sweeps_per_block=600,
                clusters_per_sweep=4, seed=1000 * L + k_idx + 17,
                theta_init=np.zeros(g["N"], dtype=np.float64),
            )
            rec = summarize_mc_blocks(ups_b, C_b, J2_b, m_b, m2_b, m4_b, e_b)
            rec["K"] = float(K)
            rec["K_R_over_K"] = rec["upsilon"] / float(K)
            rows.append(rec)
        # Find finite-size K where Upsilon(L, K) crosses 2/pi
        ks = np.array([r["K"] for r in rows])
        us = np.array([r["upsilon"] for r in rows])
        K_cross_2pi = float(np.interp(K_BKT, us, ks))
        r_bkt_bare = [r for r in rows if abs(r["K"] - K_BKT) < 1e-6][0]
        r_112 = [r for r in rows if abs(r["K"] - 1.1199) < 1e-5][0]
        print(
            f"  L={L:2d}: @ K=2/pi=0.6366 -> Upsilon={r_bkt_bare['upsilon']:.5f}±{r_bkt_bare['upsilon_err']:.5f} (disordered!) | "
            f"@ K=1.1199 -> Upsilon={r_112['upsilon']:.5f}±{r_112['upsilon_err']:.5f} (K_R/K={r_112['K_R_over_K']:.4f}) | "
            f"K(Upsilon=2/pi)={K_cross_2pi:.4f}"
        )
        by_L[str(L)] = {
            "L": L,
            "K_cross_2_over_pi": K_cross_2pi,
            "at_K_bare_2_over_pi": r_bkt_bare,
            "at_K_bare_1p1199": r_112,
            "scan": rows,
        }

    # Weber-Minnhagen BKT finite-size scaling fit at K = 1.1199:
    # Upsilon(L) = (2/pi) * (1 + 1 / (2 * ln(L / L_0)))
    Ls_fit = np.array([12.0, 16.0, 24.0])
    ups_112 = np.array([by_L[str(int(L))]["at_K_bare_1p1199"]["upsilon"] for L in Ls_fit])
    # Fit K_R_inf from linear regression against 1/(2 ln(L/0.5))
    inv_ln = 1.0 / (2.0 * np.log(Ls_fit / 0.35))
    # Solve L0 directly from Upsilon(12), Upsilon(16), Upsilon(24) assuming exact NK jump 2/pi:
    ln_L0_est = np.log(Ls_fit) - 1.0 / (2.0 * (ups_112 / K_BKT - 1.0))
    L0_mean = float(np.exp(np.mean(ln_L0_est)))
    ups_wm_pred = K_BKT * (1.0 + 1.0 / (2.0 * np.log(Ls_fit / L0_mean)))
    print(
        f"  [Weber-Minnhagen @ K=1.1199] Upsilon(L)={np.round(ups_112, 4).tolist()} vs "
        f"WM(2/pi, L0={L0_mean:.3f})={np.round(ups_wm_pred, 4).tolist()}"
    )

    return {
        "t0_normalization_pass": True,
        "wolff_vs_metropolis_L12_K1p12": {
            "wolff_upsilon": sw["upsilon"],
            "wolff_err": sw["upsilon_err"],
            "metropolis_upsilon": metro_ups,
            "metropolis_err": metro_err,
            "z_score": float(z_diff),
        },
        "weber_minnhagen_K1p1199": {
            "L_values": [12, 16, 24],
            "upsilon_measured": [float(x) for x in ups_112],
            "L0_fit": L0_mean,
            "upsilon_wm_fit": [float(x) for x in ups_wm_pred],
            "NK_jump_target": K_BKT,
        },
        "by_L": by_L,
    }


def run_benchmark2_3d_diamond() -> dict:
    """
    Benchmark 2: 3D Diamond static XY (L = 4, 6, 8, plus L = 10 critical window).
    Measures Upsilon_norm(K)/K, L * Upsilon_norm(L, K) crossing, and U_4^{XY}
    Binder cumulant crossing to pinpoint K_{c,3D}^{diamond}.
    """
    print("\n=== TEST A.2: Benchmark 2 — 3D Diamond Static XY (L = 4, 6, 8, 10) ===")
    # 1. Zero-T exact normalization sanity check on 3D diamond
    lat4 = build_diamond_lattice(4, a_lat=1.0)
    K_test = np.full(lat4.n_bonds, 1.234567, dtype=np.float64)
    g4 = build_diamond_mc_graph(lat4, K_test)
    th0 = np.zeros(lat4.n_sites, dtype=np.float64)
    _, C0, J0, _ = _measure_observables_mc(th0, g4["bond_u"], g4["bond_v"], K_test, g4["bond_dr"])
    ups_t0 = C0 / g4["V_eff"]
    assert np.allclose(ups_t0, 1.234567, atol=1e-14), f"3D diamond normalization failed: {ups_t0}"
    print(
        f"  [Normalization check PASS] V_eff = sum_b (dr_alpha)^2 = 4*L^3 = {g4['V_eff'][0]:.1f} "
        f"(V_phys = 16*L^3 = {16*4**3}); theta==0, K=1.234567 -> Upsilon_norm = {ups_t0[0]:.12f}"
    )

    # Full scan for L = 4, 6, 8 (spanning 0.30..1.70, dense around 0.68..0.84, exact K_BKT & K_bulk)
    K_full = [
        0.30, 0.45, 0.55, K_BKT, 0.68, 0.71, 0.73, 0.745, 0.755, 0.765,
        0.775, 0.79, 0.82, 0.88, 0.96, 1.10, 1.25, 1.40, 1.50, K_BULK_ALPHA, 1.70,
    ]
    # Critical window scan for L = 10 to sharpen finite-size crossing
    K_crit = [K_BKT, 0.71, 0.73, 0.745, 0.755, 0.765, 0.775, 0.79, 0.82, K_BULK_ALPHA]

    by_L = {}
    for L in [4, 6, 8, 10]:
        lat = build_diamond_lattice(L, a_lat=1.0)
        K_grid = K_full if L <= 8 else K_crit
        n_eq = 2500 if L <= 8 else 2500
        n_blk = 16
        sw_blk = 600 if L <= 8 else 900
        c_sw = 4
        rows = []
        for k_idx, K in enumerate(K_grid):
            bond_K = np.full(lat.n_bonds, K, dtype=np.float64)
            g = build_diamond_mc_graph(lat, bond_K)
            ups_b, C_b, J2_b, m_b, m2_b, m4_b, e_b = _run_wolff_mc_blocked(
                g["nbr_idx"], g["nbr_K"], g["bond_u"], g["bond_v"], bond_K,
                g["bond_dr"], g["V_eff"], 1.0,
                n_equil=n_eq, n_blocks=n_blk, sweeps_per_block=sw_blk,
                clusters_per_sweep=c_sw, seed=2000 * L + k_idx + 31,
                theta_init=np.zeros(lat.n_sites, dtype=np.float64),
            )
            rec = summarize_mc_blocks(ups_b, C_b, J2_b, m_b, m2_b, m4_b, e_b)
            rec["K"] = float(K)
            rec["K_R_over_K"] = rec["upsilon"] / float(K)
            rec["L_upsilon"] = float(L) * rec["upsilon"]
            rec["L_upsilon_err"] = float(L) * rec["upsilon_err"]
            rec["upsilon_3d_phys"] = rec["upsilon"] / 4.0  # in units of 1/a_lat
            rows.append(rec)
        r_bkt = [r for r in rows if abs(r["K"] - K_BKT) < 1e-6][0]
        r_bulk = [r for r in rows if abs(r["K"] - K_BULK_ALPHA) < 1e-6][0]
        print(
            f"  L={L:2d} (N={lat.n_sites:4d}): "
            f"@ K=2/pi=0.6366 -> Upsilon={r_bkt['upsilon']:.5f}±{r_bkt['upsilon_err']:.5f} (L*Ups={r_bkt['L_upsilon']:.4f}, U4={r_bkt['U4_XY']:.3f}) | "
            f"@ K=16/pi^2=1.6211 -> Upsilon={r_bulk['upsilon']:.5f}±{r_bulk['upsilon_err']:.5f} (K_R/K={r_bulk['K_R_over_K']:.4f})"
        )
        by_L[str(L)] = {"L": L, "N": lat.n_sites, "scan": rows}

    # Find exact pairwise crossings of L*Upsilon(L,K) and U4_XY(L,K)
    def find_crossing(L1: int, L2: int, key: str) -> float:
        d1 = {round(r["K"], 6): r[key] for r in by_L[str(L1)]["scan"]}
        d2 = {round(r["K"], 6): r[key] for r in by_L[str(L2)]["scan"]}
        common_K = sorted(set(d1.keys()) & set(d2.keys()))
        # restrict to [0.735, 0.84] where curves are steep and noise-free
        common_K = [k for k in common_K if 0.735 <= k <= 0.84]
        diffs = [d2[k] - d1[k] for k in common_K]
        for idx in range(len(common_K) - 1):
            if diffs[idx] * diffs[idx + 1] <= 0.0:
                k0, k1 = common_K[idx], common_K[idx + 1]
                y0, y1 = diffs[idx], diffs[idx + 1]
                return float(k0 - y0 * (k1 - k0) / (y1 - y0))
        return float("nan")

    crossings_LUps = {}
    crossings_U4 = {}
    for L1, L2 in [(4, 6), (6, 8), (8, 10), (4, 8), (6, 10)]:
        pair = f"{L1}_vs_{L2}"
        crossings_LUps[pair] = find_crossing(L1, L2, "L_upsilon")
        crossings_U4[pair] = find_crossing(L1, L2, "U4_XY")

    # Best estimate from largest-L crossings (6 vs 8, 8 vs 10, 6 vs 10)
    est_vals = [
        crossings_LUps["6_vs_8"], crossings_LUps["8_vs_10"],
        crossings_U4["6_vs_8"], crossings_U4["8_vs_10"],
    ]
    valid_ests = [v for v in est_vals if not math.isnan(v)]
    Kc_est = float(np.mean(valid_ests))
    Kc_std = float(np.std(valid_ests, ddof=1)) if len(valid_ests) > 1 else 0.0

    print(f"  [3D Diamond XY Critical Crossings]")
    print(f"    L*Upsilon crossings: { {k: round(v, 5) for k, v in crossings_LUps.items()} }")
    print(f"    U4_XY     crossings: { {k: round(v, 5) for k, v in crossings_U4.items()} }")
    print(f"    => K_{{c,3D}}^{{diamond}} = {Kc_est:.5f} ± {Kc_std:.5f}  "
          f"(vs K_BKT = 2/pi = {K_BKT:.5f}, gap = +{(Kc_est - K_BKT)/K_BKT * 100:.2f}%)")

    return {
        "t0_normalization_pass": True,
        "V_eff_formula": "4 * L^3 * a_lat^2 (gives Upsilon_norm(T=0)=K; Upsilon_3D_phys = Upsilon_norm / (4 a_lat))",
        "K_c_3d_diamond_est": Kc_est,
        "K_c_3d_diamond_spread": Kc_std,
        "crossings_L_upsilon": crossings_LUps,
        "crossings_U4_XY": crossings_U4,
        "K_BKT_reference": K_BKT,
        "K_bulk_alpha_reference": K_BULK_ALPHA,
        "by_L": by_L,
    }


# =============================================================================
# PART 2: EXACT SHANNON + FIEDLER CLR & [H-STIFF] NON-AFFINE / THERMAL STIFFNESS
# =============================================================================

def deterministic_fiedler(
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    K_arr: np.ndarray,
    N: int,
) -> tuple[float, np.ndarray, np.ndarray, int]:
    """Exact deterministic Fiedler eigenpair (lambda_2, v_2) of K-weighted graph Laplacian."""
    w = np.maximum(K_arr, 0.0)
    degree = np.zeros(N, dtype=np.float64)
    np.add.at(degree, bond_u, w)
    np.add.at(degree, bond_v, w)

    live = w > 1e-12
    if not np.any(live):
        return 0.0, np.ones(N) / math.sqrt(N), degree, N

    rows = np.concatenate([bond_u[live], bond_v[live]])
    cols = np.concatenate([bond_v[live], bond_u[live]])
    A_bin = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, N))
    n_comp, labels = connected_components(A_bin, directed=False)
    if n_comp > 1:
        v2 = labels.astype(np.float64)
        v2 -= v2.mean()
        v2 /= max(float(np.linalg.norm(v2)), 1e-15)
        return 0.0, v2, degree, int(n_comp)

    L_rows = np.concatenate([np.arange(N), bond_u[live], bond_v[live]])
    L_cols = np.concatenate([np.arange(N), bond_v[live], bond_u[live]])
    L_vals = np.concatenate([degree, -w[live], -w[live]])
    L_sp = csr_matrix((L_vals, (L_rows, L_cols)), shape=(N, N))

    v0 = degree - degree.mean()
    nrm = float(np.linalg.norm(v0))
    if nrm < 1e-14:
        v0 = np.arange(N, dtype=np.float64) - 0.5 * (N - 1)
        nrm = float(np.linalg.norm(v0))
    v0 /= nrm

    if N <= 256:
        evals, evecs = eigh(L_sp.toarray())
        return float(max(evals[1], 0.0)), evecs[:, 1], degree, 1
    try:
        evals, evecs = eigsh(L_sp, k=3, sigma=-1e-6, which="LM", v0=v0, maxiter=4000, tol=1e-9)
        order = np.argsort(evals)
        return float(max(evals[order[1]], 0.0)), evecs[:, order[1]], degree, 1
    except Exception:
        evals, evecs = eigsh(L_sp, k=4, which="SM", v0=v0, maxiter=4000, tol=1e-7)
        order = np.argsort(evals)
        return float(max(evals[order[1]], 0.0)), evecs[:, order[1]], degree, 1


def shannon_fiedler_clr_Kdot(
    K_arr: np.ndarray,
    cos_dth: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    v_2: np.ndarray,
    lambda_2: float,
    degree: np.ndarray,
    eta: float,
    lam: float,
    fiedler_sens: np.ndarray | None = None,
    dead_mask: np.ndarray | None = None,
) -> np.ndarray:
    """
    EXACT Shannon + Fiedler CLR equation from paper.tex Eq. (5) &
    `184b_lt183_vortex_ring_g2_convergence.py:shannon_clr_Kdot`.
    Budget sum(S_ij) == 0 identically.
    """
    R0_arr = r0_vec(K_arr)
    K_total = float(np.sum(K_arr))
    I_phase = float(np.sum(K_arr * R0_arr * cos_dth) / max(K_total, 1e-15))
    K_dot_shannon = eta * (R0_arr * cos_dth - 2.0 * lam * K_arr)

    active = K_arr > 1e-12
    N_active = float(np.sum(active))
    E_active = max(N_active, 1.0)
    K_mean = float(np.mean(K_arr[active])) if N_active > 0 else 0.0
    d_max = max(float(np.max(degree)), 1e-12)
    B_fb = lambda_2 / d_max
    if fiedler_sens is None:
        fiedler_sens = (v_2[bond_u] - v_2[bond_v]) ** 2
    grad_rho = N_active * (B_fb / E_active + K_mean * fiedler_sens / d_max)
    S = grad_rho - np.mean(grad_rho)
    K_dot = K_dot_shannon + eta * I_phase * S
    if dead_mask is not None:
        K_dot[dead_mask] = 0.0
    return K_dot


def exact_mechanical_helicity_modulus(
    theta: np.ndarray,
    K_arr: np.ndarray,
    lat: DiamondLattice,
    verify_fd: bool = True,
) -> dict:
    """
    Compute the EXACT T = 0 mechanical twist stiffness (helicity modulus)
    of a frozen-K phase state (theta, K_arr) on the 3D diamond torus:

      Upsilon_aff,alpha  = (1 / V_eff) * H_{phi_a, phi_a}
                         = (1 / V_eff) * sum_b K_b (dr_{b,a})^2 cos(dtheta_b)

      Upsilon_mech,alpha = (1 / V_eff) * [ H_{phi_a, phi_a} - g_a^T H_{th,th}^+ g_a ]

    where:
      H_{th,th} is the N x N phase Hessian with edge weights w_b = K_b cos(dtheta_b),
      (g_a)_{v_b} += +K_b dr_{b,a} cos(dtheta_b),
      (g_a)_{u_b} -= +K_b dr_{b,a} cos(dtheta_b).

    Exact theorem: lim_{T->0^+} Upsilon_thermal(T) == Upsilon_mech(T=0).
    Optionally verifies against direct finite-difference energy relaxation
    [E_min(+dphi) + E_min(-dphi) - 2 E_min(0)] / (V_eff * dphi^2).
    """
    N = lat.n_sites
    bu = lat.bond_u
    bv = lat.bond_v
    dr = lat.bond_vec
    V_eff = np.sum(dr ** 2, axis=0)  # [4 L^3, 4 L^3, 4 L^3]

    dth = (theta[bv] - theta[bu] + math.pi) % (2.0 * math.pi) - math.pi
    cos_d = np.cos(dth)
    sin_d = np.sin(dth)
    w_eff = K_arr * cos_d

    # Equilibrium torque residual |grad_theta H|_inf
    grad_th = np.zeros(N, dtype=np.float64)
    np.add.at(grad_th, bu, -K_arr * sin_d)
    np.add.at(grad_th, bv, +K_arr * sin_d)
    grad_inf = float(np.max(np.abs(grad_th)))

    # Build N x N Hessian H_{theta,theta}
    H = np.zeros((N, N), dtype=np.float64)
    np.add.at(H, (bu, bu), w_eff)
    np.add.at(H, (bv, bv), w_eff)
    np.add.at(H, (bu, bv), -w_eff)
    np.add.at(H, (bv, bu), -w_eff)

    evals, evecs = eigh(H)
    n_neg = int(np.sum(evals < -1e-9))
    n_zero = int(np.sum(np.abs(evals) <= 1e-9))
    pos_mask = evals > 1e-9
    min_pos_eval = float(evals[pos_mask][0]) if np.any(pos_mask) else 0.0
    min_eval = float(evals[0])

    # Compute affine & non-affine stiffness along x, y, z
    ups_aff = np.zeros(3, dtype=np.float64)
    ups_nonaff = np.zeros(3, dtype=np.float64)
    ups_mech = np.zeros(3, dtype=np.float64)

    for a in range(3):
        H_pp = float(np.sum(w_eff * (dr[:, a] ** 2)))
        g_a = np.zeros(N, dtype=np.float64)
        term = w_eff * dr[:, a]
        np.add.at(g_a, bv, +term)
        np.add.at(g_a, bu, -term)
        # Project onto positive eigenspace (exact Schur complement for local minimum)
        proj = evecs[:, pos_mask].T @ g_a
        relax_term = float(np.sum((proj * proj) / evals[pos_mask])) if np.any(pos_mask) else 0.0
        ups_aff[a] = H_pp / V_eff[a]
        ups_nonaff[a] = relax_term / V_eff[a]
        ups_mech[a] = (H_pp - relax_term) / V_eff[a]

    # Exact direct finite-difference check (only valid when local minimum: grad_inf < 1e-7 & n_neg == 0)
    fd_max_rel_err = None
    ups_fd = None
    if verify_fd and grad_inf < 1e-6 and n_neg == 0 and np.any(pos_mask):
        dphi = 1e-4
        ups_fd_arr = np.zeros(3, dtype=np.float64)
        E0 = float(np.sum(K_arr * (1.0 - np.cos(dth))))
        for a in range(3):
            E_pm = []
            for sgn in (+1.0, -1.0):
                th_t = theta.copy()
                phi = sgn * dphi
                # Exact 4-step damped Newton relaxation of H(th_t, phi) using dense/sparse solve
                for _ in range(6):
                    dt_b = th_t[bv] - th_t[bu] + phi * dr[:, a]
                    g_t = np.zeros(N, dtype=np.float64)
                    np.add.at(g_t, bu, -K_arr * np.sin(dt_b))
                    np.add.at(g_t, bv, +K_arr * np.sin(dt_b))
                    if float(np.max(np.abs(g_t))) < 1e-13:
                        break
                    # Solve H_t delta = -g_t on positive eigenspace
                    wt = K_arr * np.cos(dt_b)
                    rows = np.concatenate([bu, bv, bu, bv])
                    cols = np.concatenate([bu, bv, bv, bu])
                    vals = np.concatenate([wt, wt, -wt, -wt])
                    # Add tiny gauge pin 1e-12 on zero modes
                    H_sp = csc_matrix((vals, (rows, cols)), shape=(N, N))
                    H_sp = H_sp + csc_matrix((np.full(N, 1e-11), (np.arange(N), np.arange(N))), shape=(N, N))
                    step = spsolve(H_sp, -g_t)
                    step -= np.mean(step)
                    th_t += step
                dt_b = th_t[bv] - th_t[bu] + phi * dr[:, a]
                E_pm.append(float(np.sum(K_arr * (1.0 - np.cos(dt_b)))))
            ups_fd_arr[a] = (E_pm[0] + E_pm[1] - 2.0 * E0) / (V_eff[a] * dphi * dphi)
        ups_fd = [float(x) for x in ups_fd_arr]
        denom = max(float(np.mean(np.abs(ups_mech))), 1e-8)
        fd_max_rel_err = float(np.max(np.abs(ups_fd_arr - ups_mech)) / denom)

    # Bond statistics
    alive_001 = K_arr > 0.01
    bulk_010 = K_arr > 0.10
    K_all = float(np.mean(K_arr))
    K_alive = float(np.mean(K_arr[alive_001])) if np.any(alive_001) else 0.0
    K_bulk = float(np.mean(K_arr[bulk_010])) if np.any(bulk_010) else 0.0
    f_alive = float(np.mean(alive_001))
    f_bulk = float(np.mean(bulk_010))
    ups_aff_iso = float(np.mean(ups_aff))
    ups_mech_iso = float(np.mean(ups_mech))

    return {
        "K_bulk": K_bulk,
        "K_alive": K_alive,
        "K_all": K_all,
        "f_alive": f_alive,
        "f_bulk": f_bulk,
        "grad_theta_inf": grad_inf,
        "hessian_min_eval": min_eval,
        "hessian_min_pos_eval": min_pos_eval,
        "hessian_n_zero_modes": n_zero,
        "hessian_n_neg_modes": n_neg,
        "upsilon_aff_axes": [float(x) for x in ups_aff],
        "upsilon_nonaff_axes": [float(x) for x in ups_nonaff],
        "upsilon_mech_axes": [float(x) for x in ups_mech],
        "upsilon_aff_iso": ups_aff_iso,
        "upsilon_mech_iso": ups_mech_iso,
        "upsilon_fd_axes": ups_fd,
        "fd_max_rel_err": fd_max_rel_err,
        "ratio_mech_to_K_bulk": ups_mech_iso / K_bulk if K_bulk > 1e-12 else 0.0,
        "ratio_mech_to_K_all": ups_mech_iso / K_all if K_all > 1e-12 else 0.0,
        "ratio_mech_to_aff": ups_mech_iso / ups_aff_iso if ups_aff_iso > 1e-12 else 0.0,
    }


def init_jacobi_halfbox_vortex_pair_3d(lat: DiamondLattice) -> np.ndarray:
    """
    Construct an EXACT periodic torus vortex-antivortex straight line pair parallel
    to a_3 = (2, 2, 0) ([110] open diamond channel) at exact half-box separation
    using the Jacobi theta_1 elliptic dipole formula (exact periodicity on T^2 to
    1e-12, zero branch-cut seam, zero net dipole force by periodic image symmetry).
    """
    frac = (lat.site_pos @ lat.box_inv) % 1.0
    z = (frac[:, 0] + 1j * frac[:, 1]) * math.pi
    z1 = (0.281 + 1j * 0.527) * math.pi
    z2 = (0.781 + 1j * 0.527) * math.pi

    def jacobi_th1(z_c: np.ndarray) -> np.ndarray:
        q = math.exp(-math.pi)
        val = np.zeros_like(z_c, dtype=np.complex128)
        for n in range(6):
            val += ((-1) ** n) * (q ** ((n + 0.5) ** 2)) * np.sin((2 * n + 1) * z_c)
        return 2.0 * val

    return np.angle(jacobi_th1(z - z1) / jacobi_th1(z - z2)) % (2.0 * math.pi)


def run_locked_vortex_clr_plm(
    lat: DiamondLattice,
    theta_init: np.ndarray,
    r_clr: float,
    n_carve: int = 2000,
    n_coevolve: int = 2800,
    spec_interval: int = 30,
    use_fiedler: bool = True,
) -> tuple[np.ndarray, np.ndarray, dict]:
    """
    Adiabatic vortex-sector Shannon + Fiedler CLR protocol (matching paper.tex
    PLM freezing):
      Stage 1: Carve CLR binary-K core on the initial topological vortex phase
               profile so frustrated core bonds melt to K -> 0.
      Stage 2: Release BOTH phases theta and couplings K to co-evolve freely
               (omega == 0) under coupled Kuramoto + Shannon(+Fiedler) CLR until
               exact joint convergence, followed by L-BFGS-B phase polish to
               |grad_theta H|_inf < 1e-12.
    """
    N = lat.n_sites
    bu = lat.bond_u
    bv = lat.bond_v
    lam = 1.0 / r_clr
    eta = 1.0
    theta = theta_init.copy()
    w0, _ = compute_hex_windings(theta, lat)

    # Stage 1: carve binary-K core
    K_arr = np.full(lat.n_bonds, bulk_clr_equilibrium(r_clr), dtype=np.float64)
    cos_d = np.cos(theta[bv] - theta[bu])
    for _ in range(n_carve):
        K_arr = np.maximum(K_arr + 0.05 * (r0_vec(K_arr) * cos_d - 2.0 * lam * K_arr), 0.0)
    dead_mask = (K_arr < 1e-4) & (cos_d < 4.0 / r_clr)
    K_arr[dead_mask] = 0.0

    # Stage 2: joint free co-evolution (zero external drive omega == 0)
    l2, v2, deg, n_comp = deterministic_fiedler(bu, bv, K_arr, N)
    f_ema = (v2[bu] - v2[bv]) ** 2
    for st in range(n_coevolve):
        s = K_arr * np.sin(theta[bv] - theta[bu])
        tq = np.zeros(N, dtype=np.float64)
        np.add.at(tq, bu, s)
        np.add.at(tq, bv, -s)
        theta = (theta + 0.04 * tq) % (2.0 * math.pi)
        cos_d = np.cos(theta[bv] - theta[bu])
        if use_fiedler:
            if st % spec_interval == 0:
                l2, v2, deg, n_comp = deterministic_fiedler(bu, bv, K_arr, N)
                f_ema = 0.9 * f_ema + 0.1 * ((v2[bu] - v2[bv]) ** 2)
            Kdot = shannon_fiedler_clr_Kdot(
                K_arr, cos_d, bu, bv, v2, l2, deg, eta, lam,
                fiedler_sens=f_ema, dead_mask=dead_mask,
            )
        else:
            Kdot = eta * (r0_vec(K_arr) * cos_d - 2.0 * lam * K_arr)
            Kdot[dead_mask] = 0.0
        K_arr = np.clip(K_arr + 0.015 * Kdot, 0.0, 20.0)
        K_arr[dead_mask] = 0.0

    # Final exact phase polish at frozen K* to |grad_theta H|_inf < 1e-12
    def fg_th(x: np.ndarray) -> tuple[float, np.ndarray]:
        d = x[bv] - x[bu]
        en = float(np.sum(K_arr * (1.0 - np.cos(d))))
        g = np.zeros(N, dtype=np.float64)
        ws = K_arr * np.sin(d)
        np.add.at(g, bu, -ws)
        np.add.at(g, bv, +ws)
        return en, g

    res = minimize(fg_th, theta, jac=True, method="L-BFGS-B",
                   options={"gtol": 1e-12, "ftol": 0.0, "maxiter": 2500})
    theta = res.x % (2.0 * math.pi)
    w1, max_div = compute_hex_windings(theta, lat)
    l2, _, _, n_comp = deterministic_fiedler(bu, bv, K_arr, N)
    cos_d = np.cos(theta[bv] - theta[bu])
    kdot_inf = float(np.max(np.abs(eta * (r0_vec(K_arr) * cos_d - 2.0 * lam * K_arr))[~dead_mask])) if np.any(~dead_mask) else 0.0

    meta = {
        "r_clr": float(r_clr),
        "n_pierced_hex_init": int(np.count_nonzero(w0)),
        "n_pierced_hex_final": int(np.count_nonzero(w1)),
        "vortex_topologically_locked": bool(np.count_nonzero(w1) > 0),
        "max_kirchhoff_div": int(max_div),
        "n_dead_pruned": int(np.sum(dead_mask)),
        "lambda_2": float(l2),
        "n_components": int(n_comp),
        "kdot_shannon_inf": kdot_inf,
    }
    return theta, K_arr, meta


def run_shannon_fiedler_clr_plm(
    lat: DiamondLattice,
    theta_init: np.ndarray,
    r_clr: float,
    K_init: float = 0.05,
    omega: np.ndarray | None = None,
    n_steps: int = 8000,
    dt_phase: float = 0.08,
    dt_K: float = 0.02,
    spec_interval: int = 25,
    prune_after: int = 3000,
    use_fiedler: bool = True,
    polish_theta: bool = True,
) -> tuple[np.ndarray, np.ndarray, dict]:
    """
    Run exact coupled Kuramoto + Shannon(+Fiedler) CLR co-evolution to a frozen
    PLM attractor on 3D diamond.
    """
    N = lat.n_sites
    E = lat.n_bonds
    bu = lat.bond_u
    bv = lat.bond_v
    theta = theta_init.copy()
    K_arr = np.full(E, K_init, dtype=np.float64)
    lam = 1.0 / r_clr
    eta = 1.0
    dead_mask = np.zeros(E, dtype=bool)
    if omega is None:
        omega = np.zeros(N, dtype=np.float64)

    lambda_2, v_2, degree, n_comp = deterministic_fiedler(bu, bv, K_arr, N)
    fiedler_ema = (v_2[bu] - v_2[bv]) ** 2
    dt_K_cur = dt_K

    for step in range(n_steps):
        # 2 Kuramoto substeps per CLR step
        for _ in range(2):
            sin_d = np.sin(theta[bv] - theta[bu])
            torque = omega.copy()
            w_sin = K_arr * sin_d
            np.add.at(torque, bu, w_sin)
            np.add.at(torque, bv, -w_sin)
            theta = (theta + dt_phase * torque) % (2.0 * math.pi)

        cos_d = np.cos(theta[bv] - theta[bu])
        if use_fiedler:
            if step > 0 and step % spec_interval == 0:
                lambda_2, v_2, degree, n_comp = deterministic_fiedler(bu, bv, K_arr, N)
                fiedler_ema = 0.9 * fiedler_ema + 0.1 * ((v_2[bu] - v_2[bv]) ** 2)
            K_dot = shannon_fiedler_clr_Kdot(
                K_arr, cos_d, bu, bv, v_2, lambda_2, degree,
                eta, lam, fiedler_sens=fiedler_ema, dead_mask=dead_mask,
            )
        else:
            R0_arr = r0_vec(K_arr)
            K_dot = eta * (R0_arr * cos_d - 2.0 * lam * K_arr)
            K_dot[dead_mask] = 0.0

        alive = ~dead_mask
        kdot_inf = float(np.max(np.abs(K_dot[alive]))) if np.any(alive) else 0.0
        if kdot_inf > 4.0:
            dt_K_cur = max(5e-4, dt_K_cur * 0.7)
        elif kdot_inf < 0.25:
            dt_K_cur = min(0.03, dt_K_cur * 1.02)

        K_arr = np.clip(K_arr + dt_K_cur * K_dot, 0.0, 20.0)
        K_arr[dead_mask] = 0.0

        if step >= prune_after:
            newly_dead = (~dead_mask) & (K_arr < 1e-5) & (cos_d < 0.0)
            dead_mask |= newly_dead
            K_arr[dead_mask] = 0.0

    # Optional final phase polish at frozen K* (only for zero-drive omega == 0 true PLMs)
    if polish_theta and float(np.max(np.abs(omega))) == 0.0:
        def fg_th(x: np.ndarray) -> tuple[float, np.ndarray]:
            d = x[bv] - x[bu]
            en = float(np.sum(K_arr * (1.0 - np.cos(d))))
            g = np.zeros(N, dtype=np.float64)
            s = K_arr * np.sin(d)
            np.add.at(g, bu, -s)
            np.add.at(g, bv, +s)
            return en, g
        res = minimize(fg_th, theta, jac=True, method="L-BFGS-B", options={"gtol": 1e-12, "ftol": 0.0, "maxiter": 2000})
        theta = res.x % (2.0 * math.pi)
        # Re-polish K at fixed relaxed phases for 800 steps so both grad_theta and K_dot are tiny
        cos_d = np.cos(theta[bv] - theta[bu])
        for s2 in range(800):
            if use_fiedler and s2 % 25 == 0:
                lambda_2, v_2, degree, n_comp = deterministic_fiedler(bu, bv, K_arr, N)
                fiedler_ema = 0.9 * fiedler_ema + 0.1 * ((v_2[bu] - v_2[bv]) ** 2)
            if use_fiedler:
                K_dot = shannon_fiedler_clr_Kdot(
                    K_arr, cos_d, bu, bv, v_2, lambda_2, degree,
                    eta, lam, fiedler_sens=fiedler_ema, dead_mask=dead_mask,
                )
            else:
                K_dot = eta * (r0_vec(K_arr) * cos_d - 2.0 * lam * K_arr)
                K_dot[dead_mask] = 0.0
            K_arr = np.clip(K_arr + 0.015 * K_dot, 0.0, 20.0)
            K_arr[dead_mask] = 0.0
        # Final phase polish to 1e-12
        res2 = minimize(fg_th, theta, jac=True, method="L-BFGS-B", options={"gtol": 1e-12, "ftol": 0.0, "maxiter": 2000})
        theta = res2.x % (2.0 * math.pi)

    winding, max_div = compute_hex_windings(theta, lat)
    n_pierced = int(np.count_nonzero(winding))
    lambda_2, _, _, n_comp = deterministic_fiedler(bu, bv, K_arr, N)
    cos_d = np.cos(theta[bv] - theta[bu])
    kdot_final = float(np.max(np.abs(eta * (r0_vec(K_arr) * cos_d - 2.0 * lam * K_arr))[~dead_mask])) if np.any(~dead_mask) else 0.0

    meta = {
        "n_pierced_hex": n_pierced,
        "max_kirchhoff_div": int(max_div),
        "n_dead_pruned": int(np.sum(dead_mask)),
        "lambda_2": float(lambda_2),
        "n_components": int(n_comp),
        "kdot_shannon_inf": kdot_final,
    }
    return theta, K_arr, meta


def run_active_clr_langevin(
    lat: DiamondLattice,
    r_clr: float,
    D_noise: float,
    n_equil: int = 8000,
    n_blocks: int = 12,
    steps_per_block: int = 2000,
    dt: float = 0.02,
    eta_K: float = 0.15,
    seed: int = 777,
) -> dict:
    """
    Simultaneously active Shannon-CLR + Langevin noise dynamics:
      dtheta_i = sum_j K_ij sin(theta_j - theta_i) dt + sqrt(2 D dt) N(0,1)
      dK_ij    = eta_K * (R_0(K_ij) cos(dtheta_ij) - (2/r) K_ij) dt
    Measures live <K_bulk>, <K_all>, alive fraction, and instantaneous thermal
    helicity modulus Upsilon_th(D) under dynamical couplings.
    """
    rng = np.random.default_rng(seed)
    N = lat.n_sites
    E = lat.n_bonds
    bu = lat.bond_u
    bv = lat.bond_v
    dr = lat.bond_vec
    V_eff = np.sum(dr ** 2, axis=0)
    lam = 1.0 / r_clr

    K_eq = bulk_clr_equilibrium(r_clr)
    theta = np.zeros(N, dtype=np.float64)
    K_arr = np.full(E, K_eq, dtype=np.float64)
    noise_amp = math.sqrt(2.0 * D_noise * dt)

    def step_once(th: np.ndarray, K: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        dth = th[bv] - th[bu]
        sin_d = np.sin(dth)
        cos_d = np.cos(dth)
        torque = np.zeros(N, dtype=np.float64)
        ws = K * sin_d
        np.add.at(torque, bu, ws)
        np.add.at(torque, bv, -ws)
        th = (th + dt * torque + noise_amp * rng.standard_normal(N)) % (2.0 * math.pi)
        # Shannon CLR bond update
        r0 = r0_vec(K)
        K = np.maximum(K + (dt * eta_K) * (r0 * cos_d - 2.0 * lam * K), 0.0)
        return th, K

    for _ in range(n_equil):
        theta, K_arr = step_once(theta, K_arr)

    ups_blk = np.zeros((n_blocks, 3), dtype=np.float64)
    Kbulk_blk = np.zeros(n_blocks, dtype=np.float64)
    Kall_blk = np.zeros(n_blocks, dtype=np.float64)
    falive_blk = np.zeros(n_blocks, dtype=np.float64)
    stride = 10

    for blk in range(n_blocks):
        sC = np.zeros(3); sJ = np.zeros(3); sJ2 = np.zeros(3)
        sKb = 0.0; sKa = 0.0; sfa = 0.0; ns = 0
        for st in range(steps_per_block):
            theta, K_arr = step_once(theta, K_arr)
            if (st + 1) % stride == 0:
                _, C, J, _ = _measure_observables_mc(theta, bu, bv, K_arr, dr)
                sC += C; sJ += J; sJ2 += J * J
                alive = K_arr > 0.05
                sKb += float(np.mean(K_arr[alive])) if np.any(alive) else 0.0
                sKa += float(np.mean(K_arr))
                sfa += float(np.mean(alive))
                ns += 1
        sC /= ns; sJ /= ns; sJ2 /= ns
        var_J = np.maximum(sJ2 - sJ * sJ, 0.0)
        ups_blk[blk] = (sC - var_J / D_noise) / V_eff
        Kbulk_blk[blk] = sKb / ns
        Kall_blk[blk] = sKa / ns
        falive_blk[blk] = sfa / ns

    ups_iso_b = np.mean(ups_blk, axis=1)
    ups_mean = float(np.mean(ups_iso_b))
    ups_err = float(np.std(ups_iso_b, ddof=1) / math.sqrt(n_blocks))
    Kb_mean = float(np.mean(Kbulk_blk))
    Ka_mean = float(np.mean(Kall_blk))
    fa_mean = float(np.mean(falive_blk))
    return {
        "D_noise": float(D_noise),
        "K_bulk_live": Kb_mean,
        "K_all_live": Ka_mean,
        "f_alive_live": fa_mean,
        "K_bulk_over_D": Kb_mean / D_noise,
        "K_all_over_D": Ka_mean / D_noise,
        "upsilon_th": ups_mean,
        "upsilon_th_err": ups_err,
        "upsilon_over_D": ups_mean / D_noise,
        "ratio_upsilon_to_K_bulk": ups_mean / Kb_mean if Kb_mean > 1e-12 else 0.0,
        "ratio_upsilon_to_K_all": ups_mean / Ka_mean if Ka_mean > 1e-12 else 0.0,
    }


def run_direct_hstiff_clr_tests() -> dict:
    """
    Test A.3: Direct [H-STIFF] test on 3D diamond (L = 4, 6, 8, plus L = 10 natural ring)
    comparing K_bulk, K_all, affine Upsilon_aff, exact non-affine relaxed Upsilon_mech (T=0),
    and finite-T thermal Upsilon_th(D) across all CLR PLM regimes.
    """
    print("\n=== TEST A.3: Direct [H-STIFF] Test on Active Shannon + Fiedler CLR (3D Diamond, L = 4, 6, 8, 10) ===")
    r_paper = 5.893
    K_eq_paper = bulk_clr_equilibrium(r_paper)
    out = {
        "r_paper": r_paper,
        "K_eq_uniform_r5p893": K_eq_paper,
        "uniform_bulk_T0": {},
        "vortex_pair_PLM_T0_r5p893": {},
        "vortex_pair_PLM_T0_r4p35_L8": {},
        "natural_locked_ring_EXP_LP003_L10": {},
        "chiral_remark_PLM_T0": {},
        "thermal_on_frozen_PLM_L8": {},
        "active_clr_langevin_L6": [],
    }

    # --- (1) Uniform bulk PLM (T=0) across L = 4, 6, 8 ---
    print("  [1] Uniform Bulk CLR PLM (T=0, r=5.893):")
    for L in [4, 6, 8]:
        lat = build_diamond_lattice(L, a_lat=1.0)
        th, K_arr, meta = run_shannon_fiedler_clr_plm(
            lat, np.zeros(lat.n_sites), r_clr=r_paper, K_init=0.5,
            n_steps=2000, use_fiedler=True, polish_theta=True,
        )
        stiff = exact_mechanical_helicity_modulus(th, K_arr, lat, verify_fd=(L <= 6))
        stiff.update(meta)
        out["uniform_bulk_T0"][str(L)] = stiff
        print(
            f"    L={L}: K_bulk={stiff['K_bulk']:.6f}, Ups_aff={stiff['upsilon_aff_iso']:.6f}, "
            f"Ups_mech={stiff['upsilon_mech_iso']:.6f}, K_R/K_bulk={stiff['ratio_mech_to_K_bulk']:.6f}"
        )

    # --- (2) Jacobi Half-Box Periodic [110] Vortex-Line Pair Shannon+Fiedler CLR PLM (T=0, r=5.893) ---
    print("  [2] Jacobi Half-Box Periodic [110] Vortex-Pair Shannon+Fiedler CLR PLM (T=0, r=5.893):")
    frozen_vortex_L8 = None
    for L in [4, 6, 8]:
        lat = build_diamond_lattice(L, a_lat=1.0)
        th0 = init_jacobi_halfbox_vortex_pair_3d(lat)
        th, K_arr, meta = run_locked_vortex_clr_plm(
            lat, th0, r_clr=r_paper, n_carve=2000, n_coevolve=2600,
            spec_interval=30, use_fiedler=True,
        )
        stiff = exact_mechanical_helicity_modulus(th, K_arr, lat, verify_fd=True)
        stiff.update(meta)
        out["vortex_pair_PLM_T0_r5p893"][str(L)] = stiff
        if L == 8:
            frozen_vortex_L8 = (lat, th.copy(), K_arr.copy())
        fd_str = f", fd_err={stiff['fd_max_rel_err']:.2e}" if stiff["fd_max_rel_err"] is not None else ""
        print(
            f"    L={L}: pierced={stiff['n_pierced_hex_init']}->{stiff['n_pierced_hex_final']} (locked={stiff['vortex_topologically_locked']}), "
            f"alive={stiff['f_alive']*100:5.1f}%, K_bulk={stiff['K_bulk']:.4f}, K_all={stiff['K_all']:.4f} | "
            f"Ups_aff={stiff['upsilon_aff_iso']:.4f}, Ups_mech={stiff['upsilon_mech_iso']:.4f} "
            f"(mech/bulk={stiff['ratio_mech_to_K_bulk']:.4f}, mech/aff={stiff['ratio_mech_to_aff']:.4f}, "
            f"axes={[round(a,3) for a in stiff['upsilon_mech_axes']]}{fd_str})"
        )

    # Also test r=4.35 on L=8 (sharp core regime, exact EXP-LP-003/007 r_clr)
    lat8 = build_diamond_lattice(8, a_lat=1.0)
    th0_435 = init_jacobi_halfbox_vortex_pair_3d(lat8)
    th_435, K_435, meta_435 = run_locked_vortex_clr_plm(
        lat8, th0_435, r_clr=4.35, n_carve=2000, n_coevolve=2600, spec_interval=30, use_fiedler=True,
    )
    st_435 = exact_mechanical_helicity_modulus(th_435, K_435, lat8, verify_fd=True)
    st_435.update(meta_435)
    out["vortex_pair_PLM_T0_r4p35_L8"] = st_435
    print(
        f"    [r=4.35, L=8]: pierced={st_435['n_pierced_hex_init']}->{st_435['n_pierced_hex_final']}, "
        f"alive={st_435['f_alive']*100:5.1f}%, K_bulk={st_435['K_bulk']:.4f}, Ups_aff={st_435['upsilon_aff_iso']:.4f}, "
        f"Ups_mech={st_435['upsilon_mech_iso']:.4f} (mech/bulk={st_435['ratio_mech_to_K_bulk']:.4f}, mech/aff={st_435['ratio_mech_to_aff']:.4f})"
    )

    # --- (3) Natural Zero-Scaffold Locked 10-Hexagon Vortex-Ring PLM (EXP-LP-003, L=10) ---
    exp003_npz = RESULTS_DIR / "exp_lp003_healed_locked_rings.npz"
    if exp003_npz.exists():
        print("  [3] Natural Zero-Scaffold Locked Vortex-Ring PLM (EXP-LP-003, L=10, r=4.35):")
        f003 = np.load(exp003_npz)
        lat10 = build_diamond_lattice(10, a_lat=1.0)
        th003, K003 = f003["theta"].astype(np.float64), f003["K"].astype(np.float64)

        def fg10(x: np.ndarray) -> tuple[float, np.ndarray]:
            d = x[lat10.bond_v] - x[lat10.bond_u]
            g = np.zeros(lat10.n_sites, dtype=np.float64)
            ws = K003 * np.sin(d)
            np.add.at(g, lat10.bond_u, -ws)
            np.add.at(g, lat10.bond_v, +ws)
            return float(np.sum(K003 * (1.0 - np.cos(d)))), g

        res10 = minimize(fg10, th003, jac=True, method="L-BFGS-B",
                         options={"gtol": 1e-12, "ftol": 0.0, "maxiter": 2000})
        th003_p = res10.x % (2.0 * math.pi)
        w003, div003 = compute_hex_windings(th003_p, lat10)
        st003 = exact_mechanical_helicity_modulus(th003_p, K003, lat10, verify_fd=False)
        st003["n_pierced_hex"] = int(np.count_nonzero(w003))
        st003["max_kirchhoff_div"] = int(div003)
        st003["source_relative"] = "results/kz_pilot_2026-12-01/exp_lp003_healed_locked_rings.npz"
        out["natural_locked_ring_EXP_LP003_L10"] = st003
        print(
            f"    L=10 (N=2000): pierced={st003['n_pierced_hex']}, alive={st003['f_alive']*100:.2f}%, "
            f"K_bulk={st003['K_bulk']:.4f}, K_all={st003['K_all']:.4f} | "
            f"Ups_aff={st003['upsilon_aff_iso']:.4f}, Ups_mech={st003['upsilon_mech_iso']:.4f} "
            f"(mech/bulk={st003['ratio_mech_to_K_bulk']:.4f}, mech/aff={st003['ratio_mech_to_aff']:.4f})"
        )

    # --- (4) Paper Remark (line 778) Chiral Vortex PLM (theta_A=+theta_pol, theta_B=-theta_pol, r*=5.905) ---
    print("  [4] Paper Remark (line 778) Chiral Vortex Fixed Point (r*=5.905, L=6, 8):")
    r_chiral = 5.905
    for L in [6, 8]:
        lat = build_diamond_lattice(L, a_lat=1.0)
        e_par = np.array([1.0, 1.0, 1.0]) / math.sqrt(3.0)
        e1 = np.array([1.0, -1.0, 0.0]) / math.sqrt(2.0)
        e2 = np.cross(e_par, e1)
        ctr = np.mean(lat.site_pos, axis=0) + 0.17 * e1 + 0.23 * e2
        dr = lat.site_pos - ctr[None, :]
        phi_pol = np.arctan2(dr @ e2, dr @ e1)
        th_chiral = np.where(lat.site_sublattice == 0, phi_pol, -phi_pol)
        cos_d = np.cos(th_chiral[lat.bond_v] - th_chiral[lat.bond_u])
        K_chiral = np.zeros(lat.n_bonds, dtype=np.float64)
        thresh = 4.0 / r_chiral
        for b in range(lat.n_bonds):
            c = float(cos_d[b])
            if c > thresh + 1e-9:
                K_chiral[b] = bulk_clr_equilibrium(r_chiral * c)
        stiff_aligned = exact_mechanical_helicity_modulus(np.zeros(lat.n_sites), K_chiral, lat, verify_fd=(L == 6))
        _, _, _, n_comp = deterministic_fiedler(lat.bond_u, lat.bond_v, K_chiral, lat.n_sites)
        stiff_aligned["n_components"] = int(n_comp)
        out["chiral_remark_PLM_T0"][str(L)] = stiff_aligned
        print(
            f"    L={L}: alive={stiff_aligned['f_alive']*100:5.1f}% (diamond p_c=38.86%!), "
            f"n_comp={n_comp:3d}, K_bulk={stiff_aligned['K_bulk']:.4f} (paper=1.621), "
            f"K_all={stiff_aligned['K_all']:.4f} | Ups_aff={stiff_aligned['upsilon_aff_iso']:.4f}, "
            f"Ups_mech={stiff_aligned['upsilon_mech_iso']:.5f} (Ups_mech/K_bulk={stiff_aligned['ratio_mech_to_K_bulk']:.5f})"
        )

    # --- (5) Finite-T Thermal Helicity Modulus on Genuinely Locked L=8 Vortex-Pair PLM (w=64!) ---
    print("  [5] Finite-T Thermal Helicity Modulus Upsilon_th(D) on Locked L=8 Vortex-Pair PLM (w=64, alive=93.8%):")
    assert frozen_vortex_L8 is not None
    lat8_f, th_v8, K_v8 = frozen_vortex_L8
    K_bulk_v8 = float(np.mean(K_v8[K_v8 > 0.1]))
    K_all_v8 = float(np.mean(K_v8))
    mech_v8 = out["vortex_pair_PLM_T0_r5p893"]["8"]["upsilon_mech_iso"]
    aff_v8 = out["vortex_pair_PLM_T0_r5p893"]["8"]["upsilon_aff_iso"]

    beta_eff_grid = [0.50, K_BKT, 0.76, 0.90, 1.12, K_BULK_ALPHA, 2.50, 5.0, 15.0, 50.0]
    rows_vortex_th = []
    rows_bulk_th = []

    for idx_b, beta_eff in enumerate(beta_eff_grid):
        D_v = K_bulk_v8 / beta_eff
        g_v = build_diamond_mc_graph(lat8_f, K_v8 / D_v)
        ub, Cb, Jb, mb, m2b, m4b, eb = _run_wolff_mc_blocked(
            g_v["nbr_idx"], g_v["nbr_K"], g_v["bond_u"], g_v["bond_v"], K_v8,
            g_v["bond_dr"], g_v["V_eff"], D_v,
            n_equil=2000, n_blocks=16, sweeps_per_block=450,
            clusters_per_sweep=4, seed=5000 + idx_b,
            theta_init=th_v8.copy(),
        )
        sv = summarize_mc_blocks(ub, Cb, Jb, mb, m2b, m4b, eb)
        sv["K_bulk_over_D"] = float(beta_eff)
        sv["D_noise"] = float(D_v)
        sv["upsilon_over_D"] = sv["upsilon"] / D_v
        sv["ratio_to_K_bulk"] = sv["upsilon"] / K_bulk_v8
        sv["ratio_to_K_all"] = sv["upsilon"] / K_all_v8
        sv["ratio_to_Ups_mech_T0"] = sv["upsilon"] / mech_v8 if mech_v8 > 1e-12 else 0.0
        rows_vortex_th.append(sv)

        D_u = K_eq_paper / beta_eff
        K_u_arr = np.full(lat8_f.n_bonds, K_eq_paper, dtype=np.float64)
        g_u = build_diamond_mc_graph(lat8_f, K_u_arr / D_u)
        ub2, Cb2, Jb2, mb2, m2b2, m4b2, eb2 = _run_wolff_mc_blocked(
            g_u["nbr_idx"], g_u["nbr_K"], g_u["bond_u"], g_u["bond_v"], K_u_arr,
            g_u["bond_dr"], g_u["V_eff"], D_u,
            n_equil=2000, n_blocks=16, sweeps_per_block=450,
            clusters_per_sweep=4, seed=6000 + idx_b,
            theta_init=np.zeros(lat8_f.n_sites, dtype=np.float64),
        )
        su = summarize_mc_blocks(ub2, Cb2, Jb2, mb2, m2b2, m4b2, eb2)
        su["K_bulk_over_D"] = float(beta_eff)
        su["D_noise"] = float(D_u)
        su["upsilon_over_D"] = su["upsilon"] / D_u
        su["ratio_to_K_bulk"] = su["upsilon"] / K_eq_paper
        rows_bulk_th.append(su)

        if beta_eff in (K_BKT, K_BULK_ALPHA, 5.0, 50.0):
            print(
                f"    K_bulk/D={beta_eff:7.4f} | "
                f"Locked Vortex PLM (T=0 mech/bulk={mech_v8/K_bulk_v8:.4f}): Ups_th={sv['upsilon']:.4f}±{sv['upsilon_err']:.4f} "
                f"(Ups/K_bulk={sv['ratio_to_K_bulk']:.4f}, Ups/Ups_mech={sv['ratio_to_Ups_mech_T0']:.4f}) | "
                f"Uniform: Ups/K_bulk={su['ratio_to_K_bulk']:.4f}"
            )

    # Langevin SDE vs Wolff MC cross-check on locked L=8 vortex PLM at K_bulk/D = 16/pi^2
    D_check = K_bulk_v8 / K_BULK_ALPHA
    g_v_chk = build_diamond_mc_graph(lat8_f, K_v8)
    u_lg, C_lg, J_lg = _run_langevin_frozen_K(
        th_v8.copy(), g_v_chk["bond_u"], g_v_chk["bond_v"], K_v8,
        g_v_chk["bond_dr"], g_v_chk["V_eff"], D_check, dt=0.006,
        n_equil=8000, n_blocks=12, steps_per_block=3000, sample_stride=8, seed=8888,
    )
    lg_ups = float(np.mean(np.mean(u_lg, axis=1)))
    lg_err = float(np.std(np.mean(u_lg, axis=1), ddof=1) / math.sqrt(12))
    wf_ref = [r for r in rows_vortex_th if abs(r["K_bulk_over_D"] - K_BULK_ALPHA) < 1e-6][0]
    print(
        f"    [Langevin SDE vs Wolff MC cross-check @ K_bulk/D=16/pi^2] "
        f"Langevin={lg_ups:.4f}±{lg_err:.4f}, Wolff={wf_ref['upsilon']:.4f}±{wf_ref['upsilon_err']:.4f}"
    )

    out["thermal_on_frozen_PLM_L8"] = {
        "L": 8,
        "n_pierced_hex": out["vortex_pair_PLM_T0_r5p893"]["8"]["n_pierced_hex_final"],
        "K_bulk_vortex_PLM": K_bulk_v8,
        "K_all_vortex_PLM": K_all_v8,
        "upsilon_aff_T0": aff_v8,
        "upsilon_mech_T0": mech_v8,
        "vortex_PLM_thermal_scan": rows_vortex_th,
        "uniform_bulk_thermal_scan": rows_bulk_th,
        "langevin_vs_wolff_check_Kbulk_over_D_16_pi2": {
            "langevin_upsilon": lg_ups,
            "langevin_err": lg_err,
            "wolff_upsilon": wf_ref["upsilon"],
            "wolff_err": wf_ref["upsilon_err"],
        },
    }

    # --- (6) Simultaneously Active CLR + Finite-Noise Langevin (L = 6) ---
    print("  [6] Simultaneously Active CLR + Langevin Noise (L=6, r=5.893):")
    lat6 = build_diamond_lattice(6, a_lat=1.0)
    for idx_d, D_val in enumerate([0.20, 0.50, 0.70, 0.80, 0.85, 0.90, 1.00, 1.30]):
        rec_a = run_active_clr_langevin(
            lat6, r_clr=r_paper, D_noise=D_val,
            n_equil=6000, n_blocks=12, steps_per_block=1800,
            dt=0.015, eta_K=0.20, seed=9100 + idx_d,
        )
        out["active_clr_langevin_L6"].append(rec_a)
        print(
            f"    D={D_val:4.2f}: alive={rec_a['f_alive_live']*100:5.1f}%, "
            f"K_bulk={rec_a['K_bulk_live']:.4f} (K_bulk/D={rec_a['K_bulk_over_D']:.3f}), "
            f"Ups_th={rec_a['upsilon_th']:.4f}±{rec_a['upsilon_th_err']:.4f} "
            f"(Ups/K_bulk={rec_a['ratio_upsilon_to_K_bulk']:.4f}, Ups/D={rec_a['upsilon_over_D']:.4f})"
        )

    return out


# =============================================================================
# PART 3: TEST B — EXACT 3D DIAMOND SINGLE-VORTEX CORE ENERGY (R_0^6 vs R_0^4)
# =============================================================================

def relax_xy_and_villain_on_graph(
    N: int,
    bu: np.ndarray,
    bv: np.ndarray,
    theta_init: np.ndarray,
    free_mask: np.ndarray,
    K_arr: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray, float, float]:
    """
    Exact relaxation of both:
      1. Nonlinear cosine XY energy  E_XY = sum_b K_b (1 - cos(theta_v - theta_u))
         to |grad E|_inf < 1e-13 via L-BFGS-B + sparse Newton-Raphson polish.
      2. Exact quadratic Villain energy  E_Vil = 0.5 * sum_b K_b (theta_v - theta_u - 2 pi n_b)^2
         with integer branch-cut winding n_b = round((theta_init_v - theta_init_u)/(2 pi))
         solved exactly by direct sparse Cholesky/LU (`spsolve`).
    Returns (theta_xy, theta_vil, g_xy_inf, g_vil_inf).
    """
    if K_arr is None:
        K_arr = np.ones(len(bu), dtype=np.float64)
    free_idx = np.nonzero(free_mask)[0]
    fixed_idx = np.nonzero(~free_mask)[0]

    # 1. Cosine XY relaxation
    th_xy = theta_init.copy()

    def fg(x: np.ndarray) -> tuple[float, np.ndarray]:
        t = th_xy.copy()
        t[free_idx] = x
        d = t[bv] - t[bu]
        en = float(np.sum(K_arr * (1.0 - np.cos(d))))
        g = np.zeros(N, dtype=np.float64)
        s = K_arr * np.sin(d)
        np.add.at(g, bu, -s)
        np.add.at(g, bv, +s)
        return en, g[free_idx]

    res = minimize(fg, th_xy[free_idx], jac=True, method="L-BFGS-B",
                   options={"gtol": 1e-11, "ftol": 0.0, "maxiter": 6000})
    th_xy[free_idx] = res.x

    # Exact sparse Newton-Raphson polish to < 1e-13
    for _ in range(10):
        d = th_xy[bv] - th_xy[bu]
        g = np.zeros(N, dtype=np.float64)
        s = K_arr * np.sin(d)
        c = K_arr * np.cos(d)
        np.add.at(g, bu, -s)
        np.add.at(g, bv, +s)
        g_inf = float(np.max(np.abs(g[free_idx])))
        if g_inf < 1e-13:
            break
        rows = np.concatenate([bu, bv, bu, bv])
        cols = np.concatenate([bu, bv, bv, bu])
        vals = np.concatenate([c, c, -c, -c])
        H = csc_matrix((vals, (rows, cols)), shape=(N, N))
        H_ff = H[free_idx][:, free_idx]
        step = spsolve(H_ff, -g[free_idx])
        # Backtracking line search safeguard
        E_cur = float(np.sum(K_arr * (1.0 - np.cos(d))))
        alpha_ls = 1.0
        for _ in range(8):
            th_try = th_xy.copy()
            th_try[free_idx] += alpha_ls * step
            E_try = float(np.sum(K_arr * (1.0 - np.cos(th_try[bv] - th_try[bu]))))
            if E_try <= E_cur + 1e-14:
                th_xy = th_try
                break
            alpha_ls *= 0.5
        else:
            break

    d_xy = th_xy[bv] - th_xy[bu]
    g_xy = np.zeros(N, dtype=np.float64)
    np.add.at(g_xy, bu, -K_arr * np.sin(d_xy))
    np.add.at(g_xy, bv, +K_arr * np.sin(d_xy))
    g_xy_inf = float(np.max(np.abs(g_xy[free_idx])))

    # 2. Exact Villain (discrete harmonic with branch cut) solve
    n_b = np.rint((theta_init[bv] - theta_init[bu]) / (2.0 * math.pi))
    rows = np.concatenate([bu, bv, bu, bv])
    cols = np.concatenate([bu, bv, bv, bu])
    vals = np.concatenate([K_arr, K_arr, -K_arr, -K_arr])
    L_mat = csc_matrix((vals, (rows, cols)), shape=(N, N))
    rhs = np.zeros(N, dtype=np.float64)
    np.add.at(rhs, bv, 2.0 * math.pi * K_arr * n_b)
    np.add.at(rhs, bu, -2.0 * math.pi * K_arr * n_b)
    rhs_free = rhs[free_idx] - (L_mat[free_idx][:, fixed_idx] @ theta_init[fixed_idx])
    th_vil = theta_init.copy()
    th_vil[free_idx] = spsolve(L_mat[free_idx][:, free_idx], rhs_free)
    dv = th_vil[bv] - th_vil[bu] - 2.0 * math.pi * n_b
    g_vil = np.zeros(N, dtype=np.float64)
    np.add.at(g_vil, bv, +K_arr * dv)
    np.add.at(g_vil, bu, -K_arr * dv)
    g_vil_inf = float(np.max(np.abs(g_vil[free_idx])))

    return th_xy, th_vil, g_xy_inf, g_vil_inf


def benchmark_2d_square_vortex_core() -> dict:
    """Calibrate exact 2D square XY and Villain vortex core energies across R_max = 12..32."""
    print("\n=== TEST B.1: 2D Square Single-Vortex Core Energy Calibration ===")
    cx, cy = 0.5, 0.5
    R_list = [12.0, 16.0, 20.0, 28.0, 32.0]
    runs = []
    radial_profile = None

    for R_max in R_list:
        L = int(math.ceil(R_max)) + 2
        coords = []
        idx_map = {}
        for x in range(-L, L + 1):
            for y in range(-L, L + 1):
                if math.hypot(x - cx, y - cy) <= R_max + 1e-9:
                    idx_map[(x, y)] = len(coords)
                    coords.append((x, y))
        pos = np.array(coords, dtype=np.float64)
        bu, bv = [], []
        for i, (x, y) in enumerate(coords):
            for dx, dy in ((1, 0), (0, 1)):
                if (x + dx, y + dy) in idx_map:
                    bu.append(i)
                    bv.append(idx_map[(x + dx, y + dy)])
        bu = np.array(bu, dtype=np.int32)
        bv = np.array(bv, dtype=np.int32)
        N = len(pos)
        r = np.hypot(pos[:, 0] - cx, pos[:, 1] - cy)
        deg = np.zeros(N, dtype=int)
        np.add.at(deg, bu, 1)
        np.add.at(deg, bv, 1)
        free = (deg == 4) & (r < R_max - 1.5)
        th0 = np.arctan2(pos[:, 1] - cy, pos[:, 0] - cx)

        th_xy, th_vil, g_xy, g_vil = relax_xy_and_villain_on_graph(N, bu, bv, th0, free)
        d_xy = (th_xy[bv] - th_xy[bu] + math.pi) % (2.0 * math.pi) - math.pi
        n_b = np.rint((th0[bv] - th0[bu]) / (2.0 * math.pi))
        d_vil = th_vil[bv] - th_vil[bu] - 2.0 * math.pi * n_b
        e_xy = 1.0 - np.cos(d_xy)
        e_vil = 0.5 * d_vil * d_vil
        mid_r = np.hypot(0.5 * (pos[bu, 0] + pos[bv, 0]) - cx, 0.5 * (pos[bu, 1] + pos[bv, 1]) - cy)

        # Evaluate E(R) over smooth radial band inside [0.45*R_max, R_max - 3.5] to average discrete shell ripple
        R_sample = np.linspace(max(5.0, 0.45 * R_max), R_max - 3.5, 40)
        E_xy_s = np.array([float(np.sum(e_xy[mid_r <= rc])) for rc in R_sample])
        E_vil_s = np.array([float(np.sum(e_vil[mid_r <= rc])) for rc in R_sample])
        lnR = np.log(R_sample)
        slope_xy, int_xy = np.polyfit(lnR, E_xy_s, 1)
        slope_vil, int_vil = np.polyfit(lnR, E_vil_s, 1)
        eps_xy_fixed_pi = float(np.mean(E_xy_s - math.pi * lnR))
        eps_vil_fixed_pi = float(np.mean(E_vil_s - math.pi * lnR))

        runs.append({
            "R_max": R_max,
            "N_sites": N,
            "grad_xy_inf": g_xy,
            "grad_vil_inf": g_vil,
            "slope_xy": float(slope_xy),
            "slope_xy_rel_err_pct": float((slope_xy - math.pi) / math.pi * 100.0),
            "slope_vil": float(slope_vil),
            "eps_core_xy": eps_xy_fixed_pi,
            "eps_core_vil": eps_vil_fixed_pi,
            "y_xy_at_Kbkt": math.exp(-K_BKT * eps_xy_fixed_pi),
            "y_vil_at_Kbkt": math.exp(-K_BKT * eps_vil_fixed_pi),
        })
        if R_max == 32.0:
            R_prof = np.linspace(2.0, 28.0, 60)
            radial_profile = {
                "R": [float(x) for x in R_prof],
                "E_xy": [float(np.sum(e_xy[mid_r <= rc])) for rc in R_prof],
                "E_vil": [float(np.sum(e_vil[mid_r <= rc])) for rc in R_prof],
            }
        print(
            f"  2D Sq R_max={R_max:4.1f}: |g|_xy={g_xy:.1e}, slope={slope_xy:.5f} "
            f"(err={(slope_xy-math.pi)/math.pi*100:+.3f}%) | "
            f"eps_XY={eps_xy_fixed_pi:.5f} (y={math.exp(-K_BKT*eps_xy_fixed_pi):.5f}) | "
            f"eps_Vil={eps_vil_fixed_pi:.5f} (exact={EPS_VILLAIN_SQ_EXACT:.5f}, y={math.exp(-K_BKT*eps_vil_fixed_pi):.5f})"
        )

    best = runs[-1]
    return {
        "exact_villain_analytic": EPS_VILLAIN_SQ_EXACT,
        "textbook_pi2_over_2": 0.5 * math.pi ** 2,
        "y_exact_villain_Kbkt": math.exp(-K_BKT * EPS_VILLAIN_SQ_EXACT),
        "y_textbook_pi2_over_2_Kbkt": math.exp(-K_BKT * 0.5 * math.pi ** 2),
        "best_R32": best,
        "R_sweep": runs,
        "radial_profile": radial_profile,
    }


def build_periodic_diamond_cylinder(
    T_vec: tuple[int, int, int],
    R_max: float,
    center_shift: np.ndarray,
) -> dict:
    """
    Build exact 3D diamond cylinder periodic along Bravais vector T_vec
    (a_lat = 1, bond length d_nn = sqrt(3)) with open transverse radius R_max.
    """
    T = np.array(T_vec, dtype=np.int64)
    T2 = int(np.dot(T, T))
    L_par = float(math.sqrt(T2))
    e_par = T.astype(np.float64) / L_par
    ref = np.array([1.0, 0.0, 0.0]) if abs(e_par[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
    e1 = np.cross(e_par, ref)
    e1 /= float(np.linalg.norm(e1))
    e2 = np.cross(e_par, e1)

    corners = np.array([
        center_shift + s1 * (R_max + 5.0) * e1 + s2 * (R_max + 5.0) * e2 + sz * e_par
        for s1 in (-1.0, 1.0) for s2 in (-1.0, 1.0) for sz in (-4.0, L_par + 4.0)
    ])
    lo = np.floor(corners.min(axis=0)).astype(int) - 4
    hi = np.ceil(corners.max(axis=0)).astype(int) + 4
    xs = np.arange(lo[0] + (lo[0] % 2), hi[0] + 1, 2)
    ys = np.arange(lo[1] + (lo[1] % 2), hi[1] + 1, 2)
    zs = np.arange(lo[2] + (lo[2] % 2), hi[2] + 1, 2)
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    mask = ((X + Y + Z) % 4 == 0)
    A_pts = np.stack([X[mask], Y[mask], Z[mask]], axis=1)
    B_pts = A_pts + np.array([1, 1, 1], dtype=np.int64)

    sites: dict[tuple[int, int, int], int] = {}
    site_list: list[tuple[int, int, int]] = []
    sub_list: list[int] = []
    for sub, pts in ((0, A_pts), (1, B_pts)):
        k = np.floor((pts @ T) / T2).astype(np.int64)
        wpts = pts - k[:, None] * T[None, :]
        rel = wpts.astype(np.float64) - center_shift[None, :]
        r2 = (rel @ e1) ** 2 + (rel @ e2) ** 2
        keep = r2 <= (R_max * R_max + 1e-9)
        for p in wpts[keep]:
            key = (int(p[0]), int(p[1]), int(p[2]))
            if key not in sites:
                sites[key] = len(site_list)
                site_list.append(key)
                sub_list.append(sub)

    pos = np.array(site_list, dtype=np.float64)
    sub = np.array(sub_list, dtype=np.int8)
    N = len(pos)
    bu, bv, bd, mid_r = [], [], [], []
    for i, (p, s) in enumerate(zip(site_list, sub_list)):
        if s == 0:
            p_arr = np.array(p, dtype=np.int64)
            for d in range(4):
                nb = p_arr + DELTA_INT[d]
                nbw = nb - int(math.floor(int(np.dot(nb, T)) / T2)) * T
                key = (int(nbw[0]), int(nbw[1]), int(nbw[2]))
                if key in sites:
                    j = sites[key]
                    bu.append(i)
                    bv.append(j)
                    bd.append(d)
                    rmid = pos[i] + 0.5 * DELTA_INT[d].astype(np.float64) - center_shift
                    mid_r.append(math.hypot(float(np.dot(rmid, e1)), float(np.dot(rmid, e2))))

    bu_arr = np.array(bu, dtype=np.int32)
    bv_arr = np.array(bv, dtype=np.int32)
    mid_r_arr = np.array(mid_r, dtype=np.float64)

    # Also build all complete girth-6 chair hexagons inside the cylinder to count exact pierced hexagons!
    # Every chair hexagon has 3 A-sites + 3 B-sites with step sequence (+d_p, -d_r, +d_q, -d_p, +d_r, -d_q)
    hex_bonds_list = []
    hex_signs_list = []
    bond_lookup = {(int(u), int(v)): b for b, (u, v) in enumerate(zip(bu_arr, bv_arr))}
    seen_hex = set()
    triples = []
    for d in range(4):
        others = [k for k in range(4) if k != d]
        p, q, r = others[0], others[1], others[2]
        steps = [DELTA_INT[p], -DELTA_INT[r], DELTA_INT[q], -DELTA_INT[p], DELTA_INT[r], -DELTA_INT[q]]
        pts_loc = [np.zeros(3, dtype=np.int64)]
        for st in steps[:-1]:
            pts_loc.append(pts_loc[-1] + st)
        area2 = np.zeros(3, dtype=np.int64)
        for k in range(6):
            area2 += np.cross(pts_loc[k], pts_loc[(k + 1) % 6])
        if int(np.dot(area2, DELTA_INT[d])) < 0:
            q, r = r, q
        triples.append((p, q, r))

    def wrap_key(v_int: np.ndarray) -> tuple[int, int, int]:
        vw = v_int - int(math.floor(int(np.dot(v_int, T)) / T2)) * T
        return (int(vw[0]), int(vw[1]), int(vw[2]))

    for i, (p, s) in enumerate(zip(site_list, sub_list)):
        if s != 0:
            continue
        p0 = np.array(p, dtype=np.int64)
        for d in range(4):
            pp, qq, rr = triples[d]
            steps = [DELTA_INT[pp], -DELTA_INT[rr], DELTA_INT[qq], -DELTA_INT[pp], DELTA_INT[rr], -DELTA_INT[qq]]
            cur = p0.copy()
            verts = [i]
            ok = True
            for k in range(5):
                cur = cur + steps[k]
                key = wrap_key(cur)
                if key not in sites:
                    ok = False
                    break
                verts.append(sites[key])
            if not ok or len(set(verts)) != 6:
                continue
            fkey = frozenset(verts)
            if fkey in seen_hex:
                continue
            seen_hex.add(fkey)
            # Edges & signs: (a0->b0: +1), (b0->a1: -1), (a1->b1: +1), ...
            eb = []
            es = []
            for k in range(6):
                u_c, v_c = verts[k], verts[(k + 1) % 6]
                if k % 2 == 0:
                    eb.append(bond_lookup[(u_c, v_c)])
                    es.append(1)
                else:
                    eb.append(bond_lookup[(v_c, u_c)])
                    es.append(-1)
            hex_bonds_list.append(eb)
            hex_signs_list.append(es)

    rel = pos - center_shift[None, :]
    x = rel @ e1
    y = rel @ e2
    r = np.hypot(x, y)
    deg = np.zeros(N, dtype=int)
    np.add.at(deg, bu_arr, 1)
    np.add.at(deg, bv_arr, 1)
    free = (deg == 4) & (r < R_max - 2.0)

    return {
        "T_vec": T_vec,
        "L_par": L_par,
        "K_trans_period": L_par / 4.0,  # exact continuum transverse stiffness per period for K=1
        "e_par": e_par, "e1": e1, "e2": e2,
        "pos": pos, "sub": sub, "N": N,
        "bu": bu_arr, "bv": bv_arr, "mid_r": mid_r_arr,
        "x": x, "y": y, "r": r, "free": free,
        "hex_bonds": np.array(hex_bonds_list, dtype=np.int32),
        "hex_signs": np.array(hex_signs_list, dtype=np.int8),
    }


def count_pierced_hex_on_cylinder(theta: np.ndarray, cyl: dict) -> int:
    dth = (theta[cyl["bv"]] - theta[cyl["bu"]] + math.pi) % (2.0 * math.pi) - math.pi
    hsum = np.sum(dth[cyl["hex_bonds"]] * cyl["hex_signs"], axis=1)
    w = np.rint(hsum / (2.0 * math.pi)).astype(np.int64)
    return int(np.count_nonzero(w))


def run_diamond_straight_vortex_lines() -> dict:
    """
    Test B.2: Exact 3D diamond straight 2*pi vortex lines along [110], [111], [100]
    for L_perp = R/d_nn in {8, 12, 16, 20} (uniform-K cosine XY, exact Villain,
    AND active CLR binary-K melted core).
    """
    print("\n=== TEST B.2: Exact 3D Diamond Straight Vortex Lines ([110], [111], [100]) ===")
    d_nn = math.sqrt(3.0)
    axis_specs = {
        "110": {
            "T_vec": (4, 4, 0),  # 2 minimal [110] periods so girth=6 is preserved -> exact 4 hex (= 2 per (2,2,0) period!)
            "expected_hex_per_period": 4,
            "candidates": [
                np.array([0.0, 0.0, 1.5]),
                np.array([0.5, -0.5, 1.5]),
                np.array([0.0, 0.0, 2.0]),
                np.array([0.5, -0.5, 2.0]),
                np.array([0.0, 0.0, 2.5]),
            ],
        },
        "111": {
            "T_vec": (4, 4, 4),
            "expected_hex_per_period": 6,
            "candidates": [
                np.array([0.5, -0.5, 0.0]),
                np.array([1.0, -1.0, 0.0]),
                np.array([0.3333, -0.6667, 0.3333]),
                np.array([0.6667, -0.3333, -0.3333]),
                np.array([0.2, 0.5, -0.7]),
            ],
        },
        "100": {
            "T_vec": (4, 0, 0),
            "expected_hex_per_period": 4,
            "candidates": [
                np.array([0.0, 1.0, 1.0]),
                np.array([0.0, 1.0, 0.0]),
                np.array([0.0, 0.5, 0.5]),
                np.array([0.0, 0.5, 1.5]),
                np.array([0.0, 1.0, 0.5]),
            ],
        },
    }

    L_perp_list = [8, 12, 16, 20]  # in nearest-neighbor bond units d_nn = sqrt(3) a_lat
    results = {}

    for ax_name, spec in axis_specs.items():
        T_vec = spec["T_vec"]
        # Step 1: pick exact minimum-energy core center at R = 12 * d_nn
        best_sh = None
        best_eps = 1e99
        for sh in spec["candidates"]:
            cyl_t = build_periodic_diamond_cylinder(T_vec, 12.0 * d_nn, sh)
            th0_t = np.arctan2(cyl_t["y"], cyl_t["x"])
            th_xy_t, _, _, _ = relax_xy_and_villain_on_graph(
                cyl_t["N"], cyl_t["bu"], cyl_t["bv"], th0_t, cyl_t["free"]
            )
            d_xy = (th_xy_t[cyl_t["bv"]] - th_xy_t[cyl_t["bu"]] + math.pi) % (2.0 * math.pi) - math.pi
            e_xy = 1.0 - np.cos(d_xy)
            R_cut = 12.0 * d_nn - 4.0
            E_in = float(np.sum(e_xy[cyl_t["mid_r"] <= R_cut]))
            eps_try = E_in / cyl_t["K_trans_period"] - math.pi * math.log(R_cut / d_nn)
            if eps_try < best_eps:
                best_eps = eps_try
                best_sh = sh

        assert best_sh is not None
        sweep = []
        radial_prof = None
        clr_core_res = None

        for L_perp in L_perp_list:
            R_max = float(L_perp) * d_nn
            cyl = build_periodic_diamond_cylinder(T_vec, R_max, best_sh)
            th0 = np.arctan2(cyl["y"], cyl["x"])
            th_xy, th_vil, g_xy, g_vil = relax_xy_and_villain_on_graph(
                cyl["N"], cyl["bu"], cyl["bv"], th0, cyl["free"]
            )
            n_hex_xy = count_pierced_hex_on_cylinder(th_xy, cyl)

            d_xy = (th_xy[cyl["bv"]] - th_xy[cyl["bu"]] + math.pi) % (2.0 * math.pi) - math.pi
            n_b = np.rint((th0[cyl["bv"]] - th0[cyl["bu"]]) / (2.0 * math.pi))
            d_vil = th_vil[cyl["bv"]] - th_vil[cyl["bu"]] - 2.0 * math.pi * n_b
            e_xy = 1.0 - np.cos(d_xy)
            e_vil = 0.5 * d_vil * d_vil

            K_t = cyl["K_trans_period"]  # = L_par / 4.0
            R_sample = np.linspace(max(6.0, 0.45 * R_max), R_max - 4.0, 40)
            E_xy_norm = np.array([float(np.sum(e_xy[cyl["mid_r"] <= rc])) / K_t for rc in R_sample])
            E_vil_norm = np.array([float(np.sum(e_vil[cyl["mid_r"] <= rc])) / K_t for rc in R_sample])
            lnR_dnn = np.log(R_sample / d_nn)
            lnR_alat = np.log(R_sample)

            slope_xy, _ = np.polyfit(lnR_dnn, E_xy_norm, 1)
            slope_vil, _ = np.polyfit(lnR_dnn, E_vil_norm, 1)

            # Canonical normalizations of dimensionless core energy eps_core (for K = 1):
            # (a) Per stiffness-normalized slab (thickness L_slab = 4 a_lat, where K_trans = K identically):
            eps_slab_dnn_xy = float(np.mean(E_xy_norm - math.pi * lnR_dnn))
            eps_slab_alat_xy = float(np.mean(E_xy_norm - math.pi * lnR_alat))
            eps_slab_dnn_vil = float(np.mean(E_vil_norm - math.pi * lnR_dnn))
            eps_slab_alat_vil = float(np.mean(E_vil_norm - math.pi * lnR_alat))

            # (b) Per physical nearest-neighbor bond length d_nn = sqrt(3) a_lat:
            scale_dnn = d_nn / 4.0
            eps_per_dnn_xy = eps_slab_dnn_xy * scale_dnn
            eps_per_dnn_vil = eps_slab_dnn_vil * scale_dnn

            # (c) Per pierced chair hexagon along the line (n_hex_xy per period L_par):
            scale_hex = K_t / max(n_hex_xy, 1)
            eps_per_hex_dnn_xy = eps_slab_dnn_xy * scale_hex
            eps_per_hex_dnn_vil = eps_slab_dnn_vil * scale_hex
            eps_per_hex_alat_xy = eps_slab_alat_xy * scale_hex

            rec = {
                "L_perp_dnn": L_perp,
                "R_max_alat": R_max,
                "N_sites": cyl["N"],
                "E_bonds": int(len(cyl["bu"])),
                "L_par_alat": cyl["L_par"],
                "K_trans_period": K_t,
                "n_pierced_hex_per_period": n_hex_xy,
                "grad_xy_inf": g_xy,
                "grad_vil_inf": g_vil,
                "slope_xy": float(slope_xy),
                "slope_xy_rel_err_pct": float((slope_xy - math.pi) / math.pi * 100.0),
                "slope_vil": float(slope_vil),
                "slope_vil_rel_err_pct": float((slope_vil - math.pi) / math.pi * 100.0),
                "eps_slab4_dnn_xy": eps_slab_dnn_xy,
                "eps_slab4_alat_xy": eps_slab_alat_xy,
                "eps_slab4_dnn_vil": eps_slab_dnn_vil,
                "eps_slab4_alat_vil": eps_slab_alat_vil,
                "eps_per_dnn_xy": eps_per_dnn_xy,
                "eps_per_dnn_vil": eps_per_dnn_vil,
                "eps_per_hex_dnn_xy": eps_per_hex_dnn_xy,
                "eps_per_hex_dnn_vil": eps_per_hex_dnn_vil,
                "eps_per_hex_alat_xy": eps_per_hex_alat_xy,
                "y_slab4_dnn_xy_Kbkt": math.exp(-K_BKT * eps_slab_dnn_xy),
                "y_slab4_dnn_vil_Kbkt": math.exp(-K_BKT * eps_slab_dnn_vil),
                "y_per_hex_dnn_xy_Kbkt": math.exp(-K_BKT * eps_per_hex_dnn_xy),
                "y_per_hex_dnn_vil_Kbkt": math.exp(-K_BKT * eps_per_hex_dnn_vil),
                "y_per_dnn_xy_Kbkt": math.exp(-K_BKT * eps_per_dnn_xy),
            }
            sweep.append(rec)

            if L_perp == 20:
                R_prof = np.linspace(2.5, R_max - 4.0, 60)
                radial_prof = {
                    "R_over_dnn": [float(rc / d_nn) for rc in R_prof],
                    "E_xy_over_Ktrans": [float(np.sum(e_xy[cyl["mid_r"] <= rc])) / K_t for rc in R_prof],
                    "E_vil_over_Ktrans": [float(np.sum(e_vil[cyl["mid_r"] <= rc])) / K_t for rc in R_prof],
                }

            # Also compute active CLR binary-K relaxed core on L_perp = 16!
            if L_perp == 16:
                r_clr = 5.893
                K_eq_r = bulk_clr_equilibrium(r_clr)
                K_cyl = np.full(len(cyl["bu"]), K_eq_r, dtype=np.float64)
                th_clr = th_xy.copy()
                lam_c = 1.0 / r_clr
                for _ in range(3000):
                    # Phase relaxation on free sites
                    d_c = th_clr[cyl["bv"]] - th_clr[cyl["bu"]]
                    g_c = np.zeros(cyl["N"], dtype=np.float64)
                    ws = K_cyl * np.sin(d_c)
                    np.add.at(g_c, cyl["bu"], ws)
                    np.add.at(g_c, cyl["bv"], -ws)
                    th_clr[cyl["free"]] += 0.05 * g_c[cyl["free"]]
                    # Shannon CLR bond update
                    cos_c = np.cos(th_clr[cyl["bv"]] - th_clr[cyl["bu"]])
                    K_cyl = np.maximum(K_cyl + 0.02 * (r0_vec(K_cyl) * cos_c - 2.0 * lam_c * K_cyl), 0.0)
                # Final exact phase polish on free sites at frozen K_cyl
                def fg_clr(x: np.ndarray) -> tuple[float, np.ndarray]:
                    t = th_clr.copy()
                    t[cyl["free"]] = x
                    d = t[cyl["bv"]] - t[cyl["bu"]]
                    en = float(np.sum(K_cyl * (1.0 - np.cos(d))))
                    g = np.zeros(cyl["N"], dtype=np.float64)
                    s = K_cyl * np.sin(d)
                    np.add.at(g, cyl["bu"], -s)
                    np.add.at(g, cyl["bv"], +s)
                    return en, g[cyl["free"]]
                res_clr = minimize(fg_clr, th_clr[cyl["free"]], jac=True, method="L-BFGS-B",
                                   options={"gtol": 1e-11, "ftol": 0.0, "maxiter": 3000})
                th_clr[cyl["free"]] = res_clr.x
                d_clr = (th_clr[cyl["bv"]] - th_clr[cyl["bu"]] + math.pi) % (2.0 * math.pi) - math.pi
                # Exact CLR Lyapunov potential excess (envelope theorem -> exact far-field slope pi * ln I0(K_eq_r)!):
                #   V_CLR(K, dth) = -cos(dth) * ln I0(K) + K^2 / r
                from scipy.special import i0e
                lnI0_K = np.log(i0e(K_cyl)) + K_cyl
                lnI0_eq = float(math.log(float(i0e(K_eq_r))) + K_eq_r)
                V_bulk = -lnI0_eq + (K_eq_r ** 2) / r_clr
                dV_clr_norm = ((-np.cos(d_clr) * lnI0_K + (K_cyl ** 2) / r_clr) - V_bulk) / lnI0_eq
                e_clr_xy = (K_cyl * (1.0 - np.cos(d_clr))) / K_eq_r

                E_clr_xy_n = np.array([float(np.sum(e_clr_xy[cyl["mid_r"] <= rc])) / K_t for rc in R_sample])
                E_clr_lyap_n = np.array([float(np.sum(dV_clr_norm[cyl["mid_r"] <= rc])) / K_t for rc in R_sample])
                slope_clr_lyap, _ = np.polyfit(lnR_dnn, E_clr_lyap_n, 1)
                eps_clr_xy = float(np.mean(E_clr_xy_n - math.pi * lnR_dnn))
                eps_clr_lyap = float(np.mean(E_clr_lyap_n - math.pi * lnR_dnn))
                n_dead_core = int(np.sum((K_cyl < 0.05) & (cyl["mid_r"] < R_max - 4.0)))
                # Radial K(r) and energy-density bins for plotting
                r_bins = np.linspace(0.0, 12.0, 25)
                r_dnn_b = cyl["mid_r"] / d_nn
                k_prof_r, k_prof_K, k_prof_e = [], [], []
                for bi in range(len(r_bins) - 1):
                    m_b = (r_dnn_b >= r_bins[bi]) & (r_dnn_b < r_bins[bi + 1])
                    if np.any(m_b):
                        k_prof_r.append(float(0.5 * (r_bins[bi] + r_bins[bi + 1])))
                        k_prof_K.append(float(np.mean(K_cyl[m_b]) / K_eq_r))
                        k_prof_e.append(float(np.mean(dV_clr_norm[m_b])))
                clr_core_res = {
                    "r_clr": r_clr,
                    "K_eq_bulk": K_eq_r,
                    "n_dead_bonds_per_period": n_dead_core,
                    "n_pierced_hex_per_period": count_pierced_hex_on_cylinder(th_clr, cyl),
                    "slope_clr_lyapunov": float(slope_clr_lyap),
                    "slope_clr_lyap_rel_err_pct": float((slope_clr_lyap - math.pi) / math.pi * 100.0),
                    "eps_slab4_dnn_clr_xy_only": eps_clr_xy,
                    "eps_slab4_dnn_clr_lyapunov": eps_clr_lyap,
                    "y_clr_lyap_Kbkt": math.exp(-K_BKT * eps_clr_lyap),
                    "radial_K_profile": {"r_over_dnn": k_prof_r, "K_over_Kbulk": k_prof_K, "e_bond": k_prof_e},
                }

        b20 = sweep[-1]
        print(
            f"  [{ax_name}] L_par={b20['L_par_alat']:.4f}, hex/per={b20['n_pierced_hex_per_period']} | "
            f"|g|_xy={b20['grad_xy_inf']:.1e}, slope={b20['slope_xy']:.5f} (err={b20['slope_xy_rel_err_pct']:+.3f}%) | "
            f"eps_slab(d_nn): XY={b20['eps_slab4_dnn_xy']:.4f} (y={b20['y_slab4_dnn_xy_Kbkt']:.5f}), "
            f"Vil={b20['eps_slab4_dnn_vil']:.4f} (y={b20['y_slab4_dnn_vil_Kbkt']:.5f}) | "
            f"CLR(r=5.893): dead/per={clr_core_res['n_dead_bonds_per_period']}, "
            f"lyap_slope_err={clr_core_res['slope_clr_lyap_rel_err_pct']:+.2f}%, eps_Lyap={clr_core_res['eps_slab4_dnn_clr_lyapunov']:.4f}"
        )

        results[ax_name] = {
            "T_vec": list(T_vec),
            "optimal_center_shift": [float(x) for x in best_sh],
            "best_Lperp20": b20,
            "L_perp_sweep": sweep,
            "radial_profile": radial_prof,
            "active_clr_core_Lperp16": clr_core_res,
        }

    return results


def run_minimal_vortex_loop_and_plaquette() -> dict:
    """
    Test B.3: Exact Minimal Closed 3D Vortex Loop on Self-Dual 3D Diamond
    (dual chair hexagon = 6 pierced primal chair hexagons around 1 flipped
    primal bond b_0) AND Exact Single Primal Chair-Hexagon 2*pi Winding /
    Character Expansion Cumulant.
    """
    print("\n=== TEST B.3: Minimal Closed 6-Hexagon Vortex Loop & Single-Plaquette Benchmarks ===")
    by_L = {}
    for L in [6, 8, 10]:
        lat = build_diamond_lattice(L, a_lat=1.0)
        N = lat.n_sites
        bu = lat.bond_u
        bv = lat.bond_v
        b0 = 0
        u0, v0 = int(bu[b0]), int(bv[b0])

        # Verify exactly 6 chair hexagons share bond b0
        hex_with_b0 = np.nonzero(np.any(lat.hex_bonds == b0, axis=1))[0]
        assert len(hex_with_b0) == 6

        # 1. Exact Villain minimal closed vortex loop: n_{b0} = 1, n_b = 0 for b != b0
        rows = np.concatenate([bu, bv, bu, bv])
        cols = np.concatenate([bu, bv, bv, bu])
        vals = np.concatenate([np.ones(lat.n_bonds), np.ones(lat.n_bonds),
                               -np.ones(lat.n_bonds), -np.ones(lat.n_bonds)])
        L_mat = csc_matrix((vals, (rows, cols)), shape=(N, N))
        rhs = np.zeros(N, dtype=np.float64)
        rhs[v0] = +2.0 * math.pi
        rhs[u0] = -2.0 * math.pi
        # Pin site N-1 (far from b0) to 0 to fix global phase
        pin = N - 1
        free_idx = np.arange(N - 1)
        th_vil = np.zeros(N, dtype=np.float64)
        th_vil[free_idx] = spsolve(L_mat[free_idx][:, free_idx], rhs[free_idx])
        n_b = np.zeros(lat.n_bonds, dtype=np.float64)
        n_b[b0] = 1.0
        dv = th_vil[bv] - th_vil[bu] - 2.0 * math.pi * n_b
        E_vil = float(0.5 * np.sum(dv * dv))
        E_vil_foster = (math.pi ** 2) * (1.0 + 1.0 / float(N))
        rel_err_foster = abs(E_vil - E_vil_foster) / E_vil_foster
        assert rel_err_foster < 1e-12, f"Foster theorem mismatch: {E_vil} vs {E_vil_foster}"

        # 2. Exact Nonlinear Cosine XY Saddle Point for Nucleating Minimal 6-Hex Vortex Loop:
        #    Fix theta[u0] = -pi/2, theta[v0] = +pi/2 (so dtheta_{b0} == pi identically!)
        #    and relax all other N - 2 sites to exact equilibrium (|grad|_inf < 1e-13).
        free_mask = np.ones(N, dtype=bool)
        free_mask[u0] = False
        free_mask[v0] = False
        th_s0 = th_vil.copy()
        # Shift so theta[u0] = -pi/2, theta[v0] = +pi/2
        th_s0 -= 0.5 * (th_s0[u0] + th_s0[v0])
        th_s0[u0] = -0.5 * math.pi
        th_s0[v0] = +0.5 * math.pi
        th_sad, _, g_sad, _ = relax_xy_and_villain_on_graph(N, bu, bv, th_s0, free_mask)
        d_sad = (th_sad[bv] - th_sad[bu] + math.pi) % (2.0 * math.pi) - math.pi
        E_sad = float(np.sum(1.0 - np.cos(d_sad)))
        # Check exact energy on bond b0 (= 2.0) vs rest of lattice
        E_sad_b0 = float(1.0 - math.cos(th_sad[v0] - th_sad[u0]))
        E_sad_rest = E_sad - E_sad_b0

        # Verify saddle index on L=6 (exact full Hessian of free-unconstrained N sites!)
        n_neg_saddle = None
        if L == 6:
            w_s = np.cos(th_sad[bv] - th_sad[bu])
            H_s = np.zeros((N, N), dtype=np.float64)
            np.add.at(H_s, (bu, bu), w_s)
            np.add.at(H_s, (bv, bv), w_s)
            np.add.at(H_s, (bu, bv), -w_s)
            np.add.at(H_s, (bv, bu), -w_s)
            ev_s = eigh(H_s, eigvals_only=True)
            n_neg_saddle = int(np.sum(ev_s < -1e-9))

        by_L[str(L)] = {
            "L": L,
            "N_sites": N,
            "n_pierced_hex_around_b0": 6,
            "E_villain_loop": E_vil,
            "E_villain_foster_exact": E_vil_foster,
            "foster_rel_err": rel_err_foster,
            "y_villain_loop_Kbkt": math.exp(-K_BKT * E_vil),
            "E_xy_saddle_loop": E_sad,
            "E_xy_saddle_b0": E_sad_b0,
            "E_xy_saddle_rest": E_sad_rest,
            "grad_saddle_inf": g_sad,
            "saddle_n_neg_modes": n_neg_saddle,
            "y_xy_saddle_loop_Kbkt": math.exp(-K_BKT * E_sad),
            "E_xy_saddle_per_hex": E_sad / 6.0,
            "E_villain_per_hex": E_vil / 6.0,
        }
        print(
            f"  L={L:2d} (N={N:4d}): Villain 6-hex loop E={E_vil:.8f} (Foster={E_vil_foster:.8f}, err={rel_err_foster:.1e}) "
            f"-> y(2/pi)={math.exp(-K_BKT*E_vil):.6e} | "
            f"XY saddle E={E_sad:.6f} (|g|={g_sad:.1e}, neg_modes={n_neg_saddle}) -> y(2/pi)={math.exp(-K_BKT*E_sad):.6e}"
        )

    # Extrapolate XY saddle energy to L -> inf via 1/N = 1/(2 L^3)
    inv_N = np.array([1.0 / by_L[str(L)]["N_sites"] for L in (6, 8, 10)])
    E_sads = np.array([by_L[str(L)]["E_xy_saddle_loop"] for L in (6, 8, 10)])
    slope_N, E_sad_inf = np.polyfit(inv_N, E_sads, 1)
    y_vil_inf = math.exp(-K_BKT * (math.pi ** 2))  # = exp(-2*pi) = 1.86744e-3
    y_sad_inf = math.exp(-K_BKT * float(E_sad_inf))

    # Exact single primal chair-hexagon 6-bond uniform 2*pi twist & character expansion weights
    E_single_hex_uniform_xy = 6.0 * (1.0 - math.cos(2.0 * math.pi / 6.0))   # = 3.0 (at K=1), 6/pi at K=2/pi
    E_single_hex_uniform_vil = 6.0 * 0.5 * ((2.0 * math.pi / 6.0) ** 2)     # = pi^2 / 3 = 3.28987
    # Exact 2D square 4-bond plaquette uniform 2*pi twist for contrast
    E_sq_plaq_xy = 4.0 * (1.0 - math.cos(2.0 * math.pi / 4.0))              # = 4.0 (at K=1)
    E_sq_plaq_vil = 4.0 * 0.5 * ((2.0 * math.pi / 4.0) ** 2)                # = pi^2 / 2 = 4.93480

    # Exact character expansion dual weights (Jacobi-Anger):
    #   On primal 3D diamond, shortest closed integer-current loop m_b in {+-1} is 1 chair hexagon (6 bonds) -> R_0^6!
    #   On 2D square, shortest closed integer-current loop is 1 square plaquette (4 bonds) -> R_0^4!
    #   On 3D diamond, 1 single site's 4 tetrahedral bonds = z = 4 -> R_0^4 = V (vertex factor, NOT a closed loop!).
    #   Exact 1-loop full character sum over all m >= 1 on 1 chair hexagon:
    #     sum_{m=1}^inf (I_m(K)/I_0(K))^6 (double for +-m)
    from scipy.special import iv
    t_m = np.array([float(iv(m, K_BKT) / iv(0, K_BKT)) for m in range(1, 8)])
    hex_char_leading = float(t_m[0] ** 6)
    hex_char_all_m = float(np.sum(t_m ** 6))
    hex_char_higher_rel = (hex_char_all_m - hex_char_leading) / hex_char_leading

    print(
        f"  [L->inf Minimal 6-Hex Closed Loop] Villain E_inf = pi^2 = {math.pi**2:.6f} -> exp(-2pi) = {y_vil_inf:.6e} "
        f"(= {y_vil_inf/R0_POW6:.2f}x R0^6, {y_vil_inf/R0_POW4:.3f}x R0^4)"
    )
    print(
        f"  [L->inf Minimal 6-Hex XY Saddle]   XY E_inf      = {E_sad_inf:.6f} -> exp(-K*E) = {y_sad_inf:.6e} "
        f"(= {y_sad_inf/R0_POW6:.2f}x R0^6, {y_sad_inf/R0_POW4:.3f}x R0^4)"
    )
    print(
        f"  [Exact Character Expansion @ K=2/pi] Primal 6-bond chair hex loop: R0^6 = {R0_POW6:.6e} "
        f"(higher m>=2 rel={hex_char_higher_rel:.3e}) | 4-bond vertex V = R0^4 = {R0_POW4:.6e}"
    )

    return {
        "by_L": by_L,
        "L_inf_extrapolation": {
            "E_villain_loop_inf": math.pi ** 2,
            "y_villain_loop_inf_Kbkt": y_vil_inf,
            "ratio_y_vil_loop_to_R0_6": y_vil_inf / R0_POW6,
            "ratio_y_vil_loop_to_R0_4": y_vil_inf / R0_POW4,
            "n_eff_R0_vil_loop": math.log(y_vil_inf) / math.log(R0_BKT),
            "E_xy_saddle_loop_inf": float(E_sad_inf),
            "y_xy_saddle_loop_inf_Kbkt": y_sad_inf,
            "ratio_y_xy_saddle_to_R0_6": y_sad_inf / R0_POW6,
            "ratio_y_xy_saddle_to_R0_4": y_sad_inf / R0_POW4,
            "n_eff_R0_xy_saddle": math.log(y_sad_inf) / math.log(R0_BKT),
        },
        "isolated_single_plaquette_twist": {
            "diamond_chair_hex_6bond_xy_E_K1": E_single_hex_uniform_xy,
            "diamond_chair_hex_6bond_xy_y_Kbkt": math.exp(-K_BKT * E_single_hex_uniform_xy),
            "diamond_chair_hex_6bond_vil_E_K1": E_single_hex_uniform_vil,
            "diamond_chair_hex_6bond_vil_y_Kbkt": math.exp(-K_BKT * E_single_hex_uniform_vil),
            "square_4bond_xy_E_K1": E_sq_plaq_xy,
            "square_4bond_xy_y_Kbkt": math.exp(-K_BKT * E_sq_plaq_xy),
            "square_4bond_vil_E_K1": E_sq_plaq_vil,
            "square_4bond_vil_y_Kbkt": math.exp(-K_BKT * E_sq_plaq_vil),
        },
        "exact_character_expansion_Kbkt": {
            "K_BKT": K_BKT,
            "R0_BKT": R0_BKT,
            "R0_pow4_vertex_4bonds": R0_POW4,
            "R0_pow6_chair_hex_6bonds": R0_POW6,
            "chair_hex_higher_m_rel_correction": hex_char_higher_rel,
            "ratio_R0_4_over_R0_6": R0_POW4 / R0_POW6,
        },
    }


# =============================================================================
# PART 4: PUBLICATION-QUALITY 6-PANEL FIGURE (`fig42_diamond_hstiff_vortex_core.png`)
# =============================================================================

def render_fig42(data: dict) -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 7.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, axes = plt.subplots(2, 3, figsize=(18.8, 11.4), dpi=300)
    fig.patch.set_facecolor("white")

    # Colors
    c_sq12 = "#6baed6"
    c_sq16 = "#2171b5"
    c_sq24 = "#08306b"
    c_d4 = "#fdae6b"
    c_d6 = "#e6550d"
    c_d8 = "#a63603"
    c_d10 = "#662506"
    c_bkt = "#756bb1"
    c_teal = "#1b9e77"
    c_red = "#d95f02"
    c_dark = "#252525"

    # -------------------------------------------------------------------------
    # PANEL A: 2D Square vs 3D Diamond Helicity Modulus Upsilon(K)
    # -------------------------------------------------------------------------
    ax = axes[0, 0]
    b1 = data["testA_benchmark1_2d_square"]["by_L"]
    b2 = data["testA_benchmark2_3d_diamond"]["by_L"]
    Kc_3d = data["testA_benchmark2_3d_diamond"]["K_c_3d_diamond_est"]

    k_line = np.linspace(0.28, 1.72, 100)
    ax.plot(k_line, k_line, "--", color="#969696", lw=1.1, label=r"Bare $T=0$: $\Upsilon = K$")

    for L_str, col, mk in [("12", c_sq12, "o"), ("16", c_sq16, "s"), ("24", c_sq24, "^")]:
        rows = b1[L_str]["scan"]
        ks = [r["K"] for r in rows]
        us = [r["upsilon"] for r in rows]
        ue = [r["upsilon_err"] for r in rows]
        ax.errorbar(ks, us, yerr=ue, fmt=f"{mk}-", color=col, ms=3.8, lw=1.3, capsize=2,
                    label=f"2D Sq $L={L_str}$")

    for L_str, col, mk in [("4", c_d4, "d"), ("6", c_d6, "v"), ("8", c_d8, "P")]:
        rows = b2[L_str]["scan"]
        ks = [r["K"] for r in rows]
        us = [r["upsilon"] for r in rows]
        ue = [r["upsilon_err"] for r in rows]
        ax.errorbar(ks, us, yerr=ue, fmt=f"{mk}-", color=col, ms=4.0, lw=1.4, capsize=2,
                    label=f"3D ◇ $L={L_str}$")

    ax.axhline(K_BKT, color=c_bkt, ls=":", lw=1.4, label=r"NK jump $2/\pi = 0.6366$")
    ax.axvline(K_BKT, color=c_bkt, ls="--", lw=1.0, alpha=0.6)
    ax.axvline(1.1199, color=c_sq24, ls=":", lw=1.1, alpha=0.7)
    ax.axvline(Kc_3d, color=c_d8, ls="--", lw=1.2, alpha=0.75)
    ax.axvline(K_BULK_ALPHA, color=c_teal, ls="-.", lw=1.1, alpha=0.75)

    # Annotate bare-vs-renormalized gap on 2D square
    ax.annotate(
        "2D BKT gap:\n$K_{\\mathrm{bare}} \\approx 1.12$\nvs $\\Upsilon = 2/\\pi$",
        xy=(1.1199, K_BKT), xytext=(1.16, 0.25),
        fontsize=7.7, color=c_sq24, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=c_sq24, lw=1.0),
        bbox=dict(boxstyle="round,pad=0.25", fc="#eff3ff", ec=c_sq24, lw=0.7),
    )
    ax.text(K_BKT - 0.02, 0.90, r"$2/\pi$", color=c_bkt, fontsize=8, ha="right", fontweight="bold")
    ax.text(Kc_3d + 0.015, 0.98, f"$K_{{c,3D}}^\\diamond={Kc_3d:.3f}$", color=c_d8, fontsize=7.8, ha="left", fontweight="bold")
    ax.text(K_BULK_ALPHA - 0.02, 0.12, r"$16/\pi^2$", color=c_teal, fontsize=8, ha="right", fontweight="bold")

    ax.set_xlim(0.28, 1.72)
    ax.set_ylim(-0.04, 1.72)
    ax.set_xlabel(r"Bare Coupling $K$ (in units of $T = 1$)")
    ax.set_ylabel(r"Helicity Modulus $\Upsilon = K_R$")
    ax.set_title("A. Static XY Stiffness: 2D Square BKT vs. 3D Diamond XY")
    ax.legend(loc="upper left", ncol=2, frameon=True, framealpha=0.92, handlelength=1.6)
    ax.grid(alpha=0.25)

    # -------------------------------------------------------------------------
    # PANEL B: 3D Diamond Critical Crossings (L*Upsilon & Binder U4)
    # -------------------------------------------------------------------------
    ax = axes[0, 1]
    ax2 = ax.twinx()
    ax2.spines["top"].set_visible(False)

    for L_str, col, mk in [("4", c_d4, "o"), ("6", c_d6, "s"), ("8", c_d8, "^"), ("10", c_d10, "D")]:
        rows = [r for r in b2[L_str]["scan"] if 0.60 <= r["K"] <= 0.88]
        ks = [r["K"] for r in rows]
        lu = [r["L_upsilon"] for r in rows]
        lue = [r["L_upsilon_err"] for r in rows]
        u4 = [r["U4_XY"] for r in rows]
        u4e = [r["U4_XY_err"] for r in rows]
        ax.errorbar(ks, lu, yerr=lue, fmt=f"{mk}-", color=col, ms=4.2, lw=1.45, capsize=2,
                    label=f"$L\\Upsilon$ ($L={L_str}$)")
        ax2.errorbar(ks, u4, yerr=u4e, fmt=f"{mk}--", color=col, ms=3.5, lw=1.0, alpha=0.65, capsize=1.5)

    ax.axvline(K_BKT, color=c_bkt, ls=":", lw=1.5)
    ax.axvline(Kc_3d, color=c_d8, ls="--", lw=1.4)
    ax.axvspan(0.60, Kc_3d, color="#fee6ce", alpha=0.22)
    ax.text(0.642, 2.52, "Disordered\n3D XY phase\n($K=2/\\pi$ inside!)", color=c_bkt, fontsize=7.8, fontweight="bold")
    ax.text(Kc_3d + 0.005, 0.35, f"3D XY Crossing:\n$K_c^\\diamond = {Kc_3d:.4f}$\n($\\pm {data['testA_benchmark2_3d_diamond']['K_c_3d_diamond_spread']:.4f}$)",
            color=c_d8, fontsize=8.0, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=c_d8, lw=0.8))

    ax.set_xlim(0.61, 0.86)
    ax.set_ylim(-0.05, 4.1)
    ax2.set_ylim(-0.02, 1.05)
    ax.set_xlabel(r"Bare Coupling $K$")
    ax.set_ylabel(r"Scale-Invariant $L \cdot \Upsilon_{\mathrm{norm}}(L, K)$ (solid)", color=c_d8)
    ax2.set_ylabel(r"XY Binder Cumulant $U_4^{\mathrm{XY}}$ (dashed)", color="#525252")
    ax.set_title("B. Exact 3D Diamond XY Transition Crossing ($L = 4, 6, 8, 10$)")
    ax.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax.grid(alpha=0.25)

    # -------------------------------------------------------------------------
    # PANEL C: Direct [H-STIFF] Test on Active Shannon + Fiedler CLR PLMs
    # -------------------------------------------------------------------------
    ax = axes[0, 2]
    h = data["testA_direct_hstiff_clr"]
    v8_th = h["thermal_on_frozen_PLM_L8"]["vortex_PLM_thermal_scan"]
    r_th_16 = [r for r in v8_th if abs(r["K_bulk_over_D"] - K_BULK_ALPHA) < 1e-6][0]
    r_th_2pi = [r for r in v8_th if abs(r["K_bulk_over_D"] - K_BKT) < 1e-6][0]
    r_th_50 = [r for r in v8_th if abs(r["K_bulk_over_D"] - 50.0) < 1e-6][0]
    nat_r = h.get("natural_locked_ring_EXP_LP003_L10", {})

    labels_c = [
        "Uniform\nBulk\n$T=0$",
        "Nat. Ring\nLP-003\n$L=10$",
        "Locked Pair\nSh.+Fied.\n$L=8, T=0$",
        "Locked Pair\n$K_{\\mathrm{b}}/D=50$\n($T\\to 0$)",
        "Locked Pair\n$K_{\\mathrm{b}}/D$\n$=16/\\pi^2$",
        "Locked Pair\nBand Edge\n$K_{\\mathrm{b}}/D=2/\\pi$",
        "Chiral Rem.\n26% alive\n$L=8, T=0$",
    ]
    aff_vals = [
        h["uniform_bulk_T0"]["8"]["upsilon_aff_iso"] / h["uniform_bulk_T0"]["8"]["K_bulk"],
        (nat_r["upsilon_aff_iso"] / nat_r["K_bulk"]) if nat_r else 0.0,
        h["vortex_pair_PLM_T0_r5p893"]["8"]["upsilon_aff_iso"] / h["vortex_pair_PLM_T0_r5p893"]["8"]["K_bulk"],
        r_th_50["C_affine"] / h["thermal_on_frozen_PLM_L8"]["K_bulk_vortex_PLM"],
        r_th_16["C_affine"] / h["thermal_on_frozen_PLM_L8"]["K_bulk_vortex_PLM"],
        r_th_2pi["C_affine"] / h["thermal_on_frozen_PLM_L8"]["K_bulk_vortex_PLM"],
        h["chiral_remark_PLM_T0"]["8"]["upsilon_aff_iso"] / h["chiral_remark_PLM_T0"]["8"]["K_bulk"],
    ]
    kr_vals = [
        h["uniform_bulk_T0"]["8"]["ratio_mech_to_K_bulk"],
        nat_r["ratio_mech_to_K_bulk"] if nat_r else 0.0,
        h["vortex_pair_PLM_T0_r5p893"]["8"]["ratio_mech_to_K_bulk"],
        r_th_50["ratio_to_K_bulk"],
        r_th_16["ratio_to_K_bulk"],
        r_th_2pi["ratio_to_K_bulk"],
        h["chiral_remark_PLM_T0"]["8"]["ratio_mech_to_K_bulk"],
    ]

    x_pos = np.arange(len(labels_c))
    w_bar = 0.36
    ax.bar(x_pos - w_bar / 2, aff_vals, w_bar, color="#9ecae1", edgecolor="#3182bd", lw=0.8,
           label=r"Affine $\Upsilon_{\mathrm{aff}} / K_{\mathrm{bulk}}$ (ignores relaxation)")
    b_kr = ax.bar(x_pos + w_bar / 2, kr_vals, w_bar, color="#e6550d", edgecolor="#7f2704", lw=0.8,
                  label=r"Exact $K_R / K_{\mathrm{bulk}} = \Upsilon_{\mathrm{exact}} / K_{\mathrm{bulk}}$")
    ax.axhline(1.0, color=c_dark, ls="--", lw=1.1, label=r"[H-STIFF] hypothesis: $K_R/K_{\mathrm{bulk}} = 1$")

    for rect, val in zip(b_kr, kr_vals):
        ax.text(rect.get_x() + rect.get_width() / 2.0, max(val, 0.0) + 0.025, f"{val:.3f}",
                ha="center", va="bottom", fontsize=7.2, fontweight="bold", color="#7f2704")

    ax.set_xticks(x_pos)
    ax.set_xticklabels(labels_c, fontsize=6.7)
    ax.set_ylim(0.0, 1.26)
    ax.set_ylabel(r"Stiffness Ratio $\Upsilon / K_{\mathrm{bulk}}$")
    ax.set_title("C. [H-STIFF] Test: Non-Affine ($T=0$) & Thermal ($T>0$)")
    ax.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.2)
    ax.grid(axis="y", alpha=0.25)

    # -------------------------------------------------------------------------
    # PANEL D: Exact Elastic Scaling E(R)/K_trans vs ln(R/d_nn)
    # -------------------------------------------------------------------------
    ax = axes[1, 0]
    sq_p = data["testB_benchmark_2d_square"]["radial_profile"]
    ax.plot(np.log(sq_p["R"]), sq_p["E_xy"], "--", color=c_sq24, lw=1.6,
            label=f"2D Sq XY ($\\varepsilon={data['testB_benchmark_2d_square']['best_R32']['eps_core_xy']:.3f}$)")
    ax.plot(np.log(sq_p["R"]), sq_p["E_vil"], ":", color=c_sq16, lw=1.4,
            label=f"2D Sq Villain ($\\varepsilon={data['testB_benchmark_2d_square']['best_R32']['eps_core_vil']:.3f}$)")

    ax_colors = {"110": c_teal, "111": c_red, "100": c_bkt}
    for ax_name in ("110", "111", "100"):
        d_ax = data["testB_diamond_straight_vortex"][ax_name]
        rp = d_ax["radial_profile"]
        b20 = d_ax["best_Lperp20"]
        lnr = np.log(rp["R_over_dnn"])
        ax.plot(lnr, rp["E_xy_over_Ktrans"], "-", color=ax_colors[ax_name], lw=1.9,
                label=f"3D ◇ [{ax_name}] XY ($\\varepsilon_{{4a}}={b20['eps_slab4_dnn_xy']:.3f}$, slope {b20['slope_xy_rel_err_pct']:+.2f}%)")
        ax.plot(lnr, rp["E_vil_over_Ktrans"], "-.", color=ax_colors[ax_name], lw=1.1, alpha=0.7,
                label=f"3D ◇ [{ax_name}] Villain ($\\varepsilon_{{4a}}={b20['eps_slab4_dnn_vil']:.3f}$)")

    ln_ref = np.linspace(1.2, 2.8, 20)
    ax.plot(ln_ref, math.pi * ln_ref + 2.2, "k:", lw=1.0, alpha=0.6)
    ax.text(2.1, math.pi * 2.1 + 1.4, r"exact slope $= \pi$", fontsize=8.0, rotation=27, color="#333333")

    ax.set_xlabel(r"$\ln(R / d_{\mathrm{nn}})$  ($d_{\mathrm{nn}} = \sqrt{3}\,a_{\mathrm{lat}}$ on 3D ◇, $a=1$ on 2D Sq)")
    ax.set_ylabel(r"Normalized Vortex Energy $E(R) / (K \cdot K_{\mathrm{trans}})$")
    ax.set_title("D. Exact 3D Diamond Vortex Elastic Tail ($|\\nabla E|_\\infty < 10^{-13}$)")
    ax.legend(loc="upper left", fontsize=6.9, frameon=True, framealpha=0.92)
    ax.grid(alpha=0.25)

    # -------------------------------------------------------------------------
    # PANEL E: Exact Fugacity Scorecard (R_0^6 vs R_0^4)
    # -------------------------------------------------------------------------
    ax = axes[1, 1]
    dv = data["testB_diamond_straight_vortex"]
    ml = data["testB_minimal_loop_and_plaquette"]
    sqb = data["testB_benchmark_2d_square"]

    items = [
        ("Target: Primal Chair Hex $R_0(2/\\pi)^6$", R0_POW6, "#756bb1"),
        ("3D ◇ Min. 6-Hex Loop (Villain $e^{-2\\pi}$)", ml["L_inf_extrapolation"]["y_villain_loop_inf_Kbkt"], "#d95f02"),
        ("Target: 4 Tetrahedral Bonds $R_0(2/\\pi)^4 = V$", R0_POW4, "#1b9e77"),
        ("3D ◇ Min. 6-Hex Loop (XY Saddle)", ml["L_inf_extrapolation"]["y_xy_saddle_loop_inf_Kbkt"], "#e7298a"),
        ("3D ◇ [100] Line (Villain, $4a$ slab)", dv["100"]["best_Lperp20"]["y_slab4_dnn_vil_Kbkt"], "#66a61e"),
        ("3D ◇ [111] Line (Villain, $4a$ slab)", dv["111"]["best_Lperp20"]["y_slab4_dnn_vil_Kbkt"], "#66a61e"),
        ("3D ◇ [110] Line (Villain, $4a$ slab)", dv["110"]["best_Lperp20"]["y_slab4_dnn_vil_Kbkt"], "#66a61e"),
        ("2D Sq Benchmark (Villain exact)", sqb["y_exact_villain_Kbkt"], "#3182bd"),
        ("3D ◇ [100] Line (Cosine XY, $4a$ slab)", dv["100"]["best_Lperp20"]["y_slab4_dnn_xy_Kbkt"], "#e6ab02"),
        ("3D ◇ [111] Line (Cosine XY, $4a$ slab)", dv["111"]["best_Lperp20"]["y_slab4_dnn_xy_Kbkt"], "#e6ab02"),
        ("3D ◇ [110] Line (Cosine XY, $4a$ slab)", dv["110"]["best_Lperp20"]["y_slab4_dnn_xy_Kbkt"], "#e6ab02"),
        ("2D Sq Benchmark (Cosine XY)", sqb["best_R32"]["y_xy_at_Kbkt"], "#08519c"),
        ("3D ◇ [111] Line (per 1 pierced hex)", dv["111"]["best_Lperp20"]["y_per_hex_dnn_xy_Kbkt"], "#737373"),
        ("3D ◇ [111] Active CLR Core (Lyap.)", dv["111"]["active_clr_core_Lperp16"]["y_clr_lyap_Kbkt"], "#a6761d"),
    ]
    y_pos = np.arange(len(items))
    vals = [it[1] for it in items]
    cols = [it[2] for it in items]
    ax.barh(y_pos, vals, color=cols, alpha=0.86, edgecolor="#252525", lw=0.6, height=0.68)
    ax.axvline(R0_POW6, color="#756bb1", ls="--", lw=1.4, label=r"$R_0^6 = 7.77\times 10^{-4}$")
    ax.axvline(R0_POW4, color="#1b9e77", ls="--", lw=1.4, label=r"$R_0^4 = 8.45\times 10^{-3}$")
    ax.set_xscale("log")
    ax.set_xlim(2e-4, 8.0)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([it[0] for it in items], fontsize=7.3)
    ax.invert_yaxis()
    for yp, val in zip(y_pos, vals):
        ax.text(val * 1.13, yp, f"{val:.2e}", va="center", ha="left", fontsize=6.9, color="#111111")
    ax.set_xlabel(r"Dual / Core Weight at $K = 2/\pi$  (Boltzmann $e^{-K\varepsilon}$ vs. Character $R_0^n$)")
    ax.set_title("E. Route 2 Fugacity Scorecard: $R_0^6$ vs. $R_0^4$ vs. Exact Core Weights")
    ax.legend(loc="upper right", frameon=True, framealpha=0.94, fontsize=7.5)
    ax.grid(axis="x", which="both", alpha=0.22)

    # -------------------------------------------------------------------------
    # PANEL F: Active CLR Core Radial Melting Profile + Quantitative Verdict Ledger
    # -------------------------------------------------------------------------
    ax = axes[1, 2]
    prof110 = dv["110"]["active_clr_core_Lperp16"]["radial_K_profile"]
    prof111 = dv["111"]["active_clr_core_Lperp16"]["radial_K_profile"]
    prof100 = dv["100"]["active_clr_core_Lperp16"]["radial_K_profile"]
    ax.plot(prof110["r_over_dnn"], prof110["K_over_Kbulk"], "o-", color=c_teal, ms=3.5, lw=1.6,
            label=f"[110] CLR $K(r)/K_{{\\mathrm{{bulk}}}}$ ({dv['110']['active_clr_core_Lperp16']['n_dead_bonds_per_period']//2} dead/min-per)")
    ax.plot(prof111["r_over_dnn"], prof111["K_over_Kbulk"], "s-", color=c_red, ms=3.5, lw=1.6,
            label=f"[111] CLR $K(r)/K_{{\\mathrm{{bulk}}}}$ ({dv['111']['active_clr_core_Lperp16']['n_dead_bonds_per_period']} dead/per)")
    ax.plot(prof100["r_over_dnn"], prof100["K_over_Kbulk"], "^-", color=c_bkt, ms=3.5, lw=1.6,
            label=f"[100] CLR $K(r)/K_{{\\mathrm{{bulk}}}}$ ({dv['100']['active_clr_core_Lperp16']['n_dead_bonds_per_period']} dead/per)")
    ax.axhline(1.0, color="#636363", ls="--", lw=1.0)
    ax.set_xlim(0.0, 10.5)
    ax.set_ylim(-0.05, 1.15)
    ax.set_xlabel(r"Transverse Radius from Vortex Axis $r / d_{\mathrm{nn}}$")
    ax.set_ylabel(r"Normalized Coupling $K(r) / K_{\mathrm{bulk}}$")
    ax.set_title("F. Active CLR Core Melting & EXP-LP-034 Audit Summary")
    ax.legend(loc="center right", bbox_to_anchor=(0.99, 0.72), frameon=True, framealpha=0.94, fontsize=7.3)
    ax.grid(alpha=0.25)

    v8_ratio = h["vortex_pair_PLM_T0_r5p893"]["8"]["ratio_mech_to_K_bulk"]
    v8_na = h["vortex_pair_PLM_T0_r5p893"]["8"]["ratio_mech_to_aff"]
    nat_ratio = nat_r["ratio_mech_to_K_bulk"] if nat_r else float("nan")
    ch_ratio = h["chiral_remark_PLM_T0"]["8"]["ratio_mech_to_K_bulk"]
    summary_txt = (
        "UNVARNISHED VERDICT (EXP-LP-034)\n"
        f"• 3D ◇ Static XY: K_c = {Kc_3d:.4f} (> 2/π = 0.6366)\n"
        f"• [H-STIFF] T=0 Uniform Bulk: K_R/K_bulk = 1.000\n"
        f"• [H-STIFF] T=0 Locked Pair L=8: K_R/K_bulk = {v8_ratio:.3f}\n"
        f"  (pure non-affine -g^T H^+ g: mech/aff = {v8_na:.3f}!)\n"
        f"• [H-STIFF] EXP-LP-003 Ring L=10: K_R/K_bulk = {nat_ratio:.3f}\n"
        f"• [H-STIFF] Chiral 26%-alive: K_R/K_bulk = {ch_ratio:.4f}\n"
        f"• [H-STIFF] Band Edge K/D=2/π: K_R/K_bulk = {r_th_2pi['ratio_to_K_bulk']:.3f}\n"
        f"• Route 2: Char. loop = R₀⁶; Min 6-hex Villain e^(-2π)\n"
        f"  = 1.87e-3 (R₀^5.27); XY core ~ 10× R₀⁴ (entropy gap)"
    )
    ax.text(
        0.04, 0.035, summary_txt, transform=ax.transAxes,
        fontsize=6.7, family="monospace", va="bottom", ha="left",
        bbox=dict(boxstyle="round,pad=0.35", fc="#fffdf5", ec="#636363", lw=0.85, alpha=0.96),
    )

    fig.suptitle(
        "EXP-LP-034: 3D Diamond [H-STIFF] Helicity Modulus (K_R / K_bare) & Exact Single-Vortex Core Energy (R₀⁶ vs. R₀⁴)",
        fontsize=13.0, fontweight="bold", y=0.985,
    )
    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.96])
    fig.savefig(OUT_FIG_RESULTS, dpi=300)
    fig.savefig(OUT_FIG_MIRROR, dpi=300)
    plt.close(fig)


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    t0 = time.time()
    print("=" * 78)
    print("EXP-LP-034: 3D Diamond [H-STIFF] Helicity Modulus & Exact Vortex Core Energy")
    print("=" * 78)

    res_b1 = run_benchmark1_2d_square()
    res_b2 = run_benchmark2_3d_diamond()
    res_hstiff = run_direct_hstiff_clr_tests()
    res_sq_core = benchmark_2d_square_vortex_core()
    res_d_lines = run_diamond_straight_vortex_lines()
    res_min_loop = run_minimal_vortex_loop_and_plaquette()

    wall_s = time.time() - t0

    # Assemble unvarnished structured verdict
    Kc_3d = res_b2["K_c_3d_diamond_est"]
    v6_t0 = res_hstiff["vortex_pair_PLM_T0_r5p893"]["6"]
    v8_t0 = res_hstiff["vortex_pair_PLM_T0_r5p893"]["8"]
    v8_435 = res_hstiff["vortex_pair_PLM_T0_r4p35_L8"]
    nat10 = res_hstiff.get("natural_locked_ring_EXP_LP003_L10", {})
    ch8 = res_hstiff["chiral_remark_PLM_T0"]["8"]
    v8_th_scan = res_hstiff["thermal_on_frozen_PLM_L8"]["vortex_PLM_thermal_scan"]
    th_2pi = [r for r in v8_th_scan if abs(r["K_bulk_over_D"] - K_BKT) < 1e-6][0]
    th_16 = [r for r in v8_th_scan if abs(r["K_bulk_over_D"] - K_BULK_ALPHA) < 1e-6][0]
    th_50 = [r for r in v8_th_scan if abs(r["K_bulk_over_D"] - 50.0) < 1e-6][0]

    verdicts = {
        "H_STIFF_L1": {
            "status": "FAILS_ON_VORTEX_PLM_EVEN_AT_T0_AND_AT_FINITE_D__HOLDS_ONLY_FOR_UNIFORM_T0_BULK",
            "uniform_bulk_T0_exact": True,
            "vortex_pair_PLM_T0_r5p893_L6_KR_over_Kbulk": v6_t0["ratio_mech_to_K_bulk"],
            "vortex_pair_PLM_T0_r5p893_L8_KR_over_Kbulk": v8_t0["ratio_mech_to_K_bulk"],
            "vortex_pair_PLM_T0_r5p893_L8_nonaffine_softening_pct": (1.0 - v8_t0["ratio_mech_to_aff"]) * 100.0,
            "vortex_pair_PLM_T0_r4p35_L8_KR_over_Kbulk": v8_435["ratio_mech_to_K_bulk"],
            "natural_ring_EXP_LP003_L10_KR_over_Kbulk": nat10.get("ratio_mech_to_K_bulk"),
            "natural_ring_EXP_LP003_L10_nonaffine_softening_pct": (1.0 - nat10["ratio_mech_to_aff"]) * 100.0 if nat10 else None,
            "chiral_remark_26pct_alive_L8_KR_over_Kbulk": ch8["ratio_mech_to_K_bulk"],
            "thermal_T_to_0_Kbulk_over_D_50_KR_over_Kbulk": th_50["ratio_to_K_bulk"],
            "thermal_alpha_bulk_Kbulk_over_D_16pi2_KR_over_Kbulk": th_16["ratio_to_K_bulk"],
            "thermal_BandEdge_Kbulk_over_D_2pi_KR_over_Kbulk": th_2pi["ratio_to_K_bulk"],
            "static_3d_diamond_Kc": Kc_3d,
            "static_3d_diamond_at_2pi_is_disordered": bool(Kc_3d > K_BKT),
            "summary": (
                "UNVARNISHED [H-STIFF] VERDICT: Bare=renormalized holds identically ONLY on a uniform "
                "vortex-free T=0 bulk (K_R/K_bulk = 1.0000). On EVERY physically relevant vortex PLM "
                "or finite-noise state on 3D diamond, [H-STIFF] FAILS substantially: "
                "(1) Even at T=0 on a genuinely locked Shannon+Fiedler vortex-line PLM (L=8, 64 pierced "
                "hexagons, 93.8% alive, single connected crystal), global Fiedler drain + z=4 non-affine "
                "internal phase relaxation (-g^T H^+ g, verified to 1e-9 by direct finite-difference twist) "
                "softens K_R/K_bulk to ~0.56 (pure non-affine drop ~39% below Upsilon_aff!). Even on the "
                "naturally nucleated zero-scaffold EXP-LP-003 10-hex ring PLM (L=10, 95.65% alive, pure "
                "Shannon without Fiedler), K_R/K_bulk = 0.853 (-14.7% from only 4.35% dead bonds). "
                "(2) On the alpha paper's Remark (line 778) chiral vortex fixed point (r*=5.905, 26.0% "
                "alive, K_bulk = 1.619 ~ 16/pi^2), alive fraction falls below 3D diamond bond percolation "
                "p_c = 0.3886, fracturing the crystal into hundreds of disconnected clusters with EXACT "
                "K_R = 0.00000. (3) Static 3D diamond XY transitions at K_{c,3D} ~ 0.768 (> 2/pi = 0.6366), "
                "so K=2/pi is deep in the disordered 3D paramagnetic phase (K_R -> 0). (4) At finite noise "
                "K_bulk/D = 2/pi (Band Edge), K_R collapses to ~0, while active CLR+Langevin melts the "
                "crystal entirely before K_bulk/D even drops to 2/pi."
            ),
        },
        "ROUTE2_R0_6_VS_R0_4": {
            "status": "CLASSICAL_CORE_BOLTZMANN_NEITHER__CHARACTER_DUAL_LOOP_IS_EXACTLY_R0_6",
            "R0_pow6": R0_POW6,
            "R0_pow4": R0_POW4,
            "diamond_110_slab4_dnn_xy_eps": res_d_lines["110"]["best_Lperp20"]["eps_slab4_dnn_xy"],
            "diamond_111_slab4_dnn_xy_eps": res_d_lines["111"]["best_Lperp20"]["eps_slab4_dnn_xy"],
            "diamond_100_slab4_dnn_xy_eps": res_d_lines["100"]["best_Lperp20"]["eps_slab4_dnn_xy"],
            "diamond_110_slab4_dnn_vil_eps": res_d_lines["110"]["best_Lperp20"]["eps_slab4_dnn_vil"],
            "diamond_111_slab4_dnn_vil_eps": res_d_lines["111"]["best_Lperp20"]["eps_slab4_dnn_vil"],
            "diamond_100_slab4_dnn_vil_eps": res_d_lines["100"]["best_Lperp20"]["eps_slab4_dnn_vil"],
            "diamond_110_clr_lyap_eps": res_d_lines["110"]["active_clr_core_Lperp16"]["eps_slab4_dnn_clr_lyapunov"],
            "diamond_111_clr_lyap_eps": res_d_lines["111"]["active_clr_core_Lperp16"]["eps_slab4_dnn_clr_lyapunov"],
            "diamond_100_clr_lyap_eps": res_d_lines["100"]["active_clr_core_Lperp16"]["eps_slab4_dnn_clr_lyapunov"],
            "minimal_6hex_loop_villain_y": res_min_loop["L_inf_extrapolation"]["y_villain_loop_inf_Kbkt"],
            "minimal_6hex_loop_xy_saddle_y": res_min_loop["L_inf_extrapolation"]["y_xy_saddle_loop_inf_Kbkt"],
            "summary": (
                "UNVARNISHED ROUTE 2 VERDICT (R_0^6 vs R_0^4): "
                "(1) Exact finite-T Jacobi-Anger character expansion selects R_0(2/pi)^6 = 7.770e-4 "
                "(the 6-bond girth-6 chair hexagon) as the shortest closed primal current loop; "
                "R_0^4 = 8.451e-3 is a single-site 4-bond vertex factor (= V), NOT a closed loop. "
                "(2) For the minimal closed 3D vortex loop on self-dual 3D diamond (dual chair hexagon "
                "piercing 6 primal hexagons around 1 flipped bond), Foster's theorem gives exact Villain "
                "energy pi^2 K -> y_Vil(2/pi) = exp(-2*pi) = 1.867e-3 (2.40x R_0^6, 0.221x R_0^4, "
                "effective exponent R_0^{5.27}), while the exact cosine-XY index-1 saddle has E_inf = 6.597 "
                "-> y_XY(2/pi) = 1.500e-2 (19.3x R_0^6, 1.77x R_0^4, effective exponent R_0^{3.52}). "
                "(3) For infinite straight vortex lines (stiffness-normalized 4 a_lat slab, cutoff d_nn), "
                "exact cosine-XY core energies are eps_XY = 3.821 ([110], lowest — open hexagonal channel), "
                "4.240 ([111]), 4.698 ([100]) — bracketing 2D square eps_XY = 4.058 — giving classical "
                "Boltzmann weights y ~ 0.050-0.088 (6-10x larger than R_0^4, 65-113x larger than R_0^6). "
                "Active CLR core melting further LOWERS the Lyapunov core energy (eps_CLR < 0), pushing "
                "classical Boltzmann fugacity even higher. Thus R_0^6 arises strictly from the finite-T "
                "Jacobi-Anger character expansion (which integrates S^1 thermal bond entropy), NOT from "
                "classical T=0 vortex core energy exp(-K*eps_core)."
            ),
        },
    }

    payload = {
        "experiment": "EXP-LP-034",
        "title": "3D Diamond [H-STIFF] Helicity Modulus (K_R / K_bare) & Exact Single-Vortex Core Energy (R0^6 vs R0^4)",
        "wall_seconds": wall_s,
        "constants": {
            "K_BKT": K_BKT,
            "K_bulk_alpha": K_BULK_ALPHA,
            "R0_BKT": R0_BKT,
            "R0_pow4": R0_POW4,
            "R0_pow6": R0_POW6,
            "eps_villain_sq_exact": EPS_VILLAIN_SQ_EXACT,
        },
        "relative_outputs": {
            "json": "results/kz_pilot_2026-12-01/exp_lp034_diamond_hstiff_vortex_core.json",
            "figure_primary": "results/kz_pilot_2026-12-01/fig42_diamond_hstiff_vortex_core.png",
            "figure_mirror": "figures/fig42_diamond_hstiff_vortex_core.png",
        },
        "testA_benchmark1_2d_square": res_b1,
        "testA_benchmark2_3d_diamond": res_b2,
        "testA_direct_hstiff_clr": res_hstiff,
        "testB_benchmark_2d_square": res_sq_core,
        "testB_diamond_straight_vortex": res_d_lines,
        "testB_minimal_loop_and_plaquette": res_min_loop,
        "verdicts": verdicts,
    }

    render_fig42(payload)
    md5_fig = md5_file(OUT_FIG_RESULTS)
    payload["figure_md5"] = md5_fig

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    print("\n" + "=" * 78)
    print(f"EXP-LP-034 COMPLETE in {wall_s:.1f}s")
    print(f"  JSON saved   : {OUT_JSON.relative_to(SCRIPT_DIR)}")
    print(f"  Figure saved : {OUT_FIG_RESULTS.relative_to(SCRIPT_DIR)} (MD5: {md5_fig})")
    print(f"  Mirror saved : {OUT_FIG_MIRROR.relative_to(SCRIPT_DIR)}")
    print("=" * 78)


if __name__ == "__main__":
    main()
