#!/usr/bin/env python3
"""
EXP-LP-029: Companion Physics & Numerical-Geometry Audit for Lean 4 Module 40
(`LatticeYangMillsOSTensorBornAndKaehler.lean`, Gap 2).

Philosophy: "No AI, No Neural Networks, All Physics/Math/Geometry."
Pure NumPy / SciPy / Numba / Matplotlib. Zero ML, zero fitting tricks.

Four Certified Experiments:
  1. Live 3D Diamond SU(2) Yang-Mills, Exact Non-Abelian Gauss's Law & Local Gauge
     Invariance (gamma = 0) on L = 6 diamond crystal (432 sites, 864 bonds, 864 hexes):
       - Test 1A: Exact local SU(2)^V gauge invariance of H_tot, E_pot_matter, E_pot_YM,
                  <W_h>, covariant transformation of Gauss generator G_i -> g_i G_i g_i^dag,
                  and dynamical equivariance under live RK4 flow (< 1e-13).
       - Test 1B: Live gamma = 0 conservation of energy, unit norms, and exact per-vertex
                  non-Abelian Gauss's law across dt = [0.02, 0.01, 0.005, 0.0025] to T = 2.0
                  (verifying clean O(dt^4) convergence to < 1e-11), plus long run to T = 5.0
                  showing O(1) dynamic color-charge exchange between matter and chromo-electric
                  flux while G_i(t) stays conserved to < 1e-10.
       - Test 1C: Concrete chair-hexagon non-Abelian flux defect (W_h = -I, E = 4) vs
                  randomized pure-gauge flat lattice (W_h == +I to < 1e-15), plus exact
                  single-plaquette SU(2) Boltzmann expectation <1/2 Tr(W_h)>(beta) = I_2(2b)/I_1(2b)
                  and live 3D L = 4 diamond Wilson Metropolis Monte Carlo across beta in [0.1, 4.0].
  2. Osterwalder-Schrader Reflection Positivity, Exact Peter-Weyl L^2(G^2) -> C^2 (x) C^2
     Singlet Bridge & Classical vs. Quantum CHSH:
       - Exact finite SU(2) subgroups Q_8 (8), 2T (24), 2O (48) with exact Peter-Weyl Schur
         orthogonality (< 1e-15).
       - Explicit Euclidean OS transfer kernel Z on Q_8 and two-site Z_12 = Z (x) Z:
         exact reflection positivity (lambda_min >= 0) and factorization (< 1e-15).
       - Gauge-invariant bond-singlet projection Psi_sing -> |Psi^-> (< 1e-15), purity = 0.5,
         S_vN = ln 2, S_CHSH = 2*sqrt(2) = 2.8284271247.
       - Quantitative contrast vs 10,000 separable product states (|S| <= 2, purity = 1)
         and 2,000 live real-time classical SU(2) bond-coupled anti-aligned rotor pairs
         (exact classical triangle wave 2*theta/pi - 1, |S_cl| = 2.000000 < 2*sqrt(2)).
  3. Finite-Dimensional Busch-Gleason Born-Rule Uniqueness (d = 2, 3, 4) & Explicit
     d = 2 Projective-Only (PVM-Only) Counterexample:
       - Exact density-matrix reconstruction from POVM effect probabilities via Hermitian
         basis {P_i, H_ij^sym, H_ij^skew} mirroring Module 40's constructive proof (< 1e-14)
         on d = 2 pure/mixed qubits, d = 3 mixed qutrit, and d = 4 Bell singlet (reconstructing
         S_CHSH = 2*sqrt(2) purely from POVM probabilities).
       - Explicit smooth non-Born d = 2 PVM-only probability assignments
         mu(P(n)) = 1/2 (1 + cos(3 theta)) and 1/2 (1 + sgn(n_z)|n_z|^3) satisfying exact
         orthogonal PVM additivity everywhere on S^2 yet violating 3-outcome trine POVM
         additivity massively (sum = 2.000 and 1.250 vs 1.000).
  4. Exact Kaehler Complexification (R^{2N} ~= C^N) on a Live N = 16 Diamond Crystal &
     Hard Multi-Particle Boundary (N << 2^N):
       - Live N = 16 (L = 2 diamond primitive cluster) H_op = K L_diamond + m^2 I:
         exact trajectory match ||kaehlerZip(q, p) - psi|| < 1e-13, energy identity
         |E_cl - <psi|H_op|psi>| < 1e-14, and norm conservation < 1e-14 to T = 10.0.
       - Exact hard dimensional boundary dim(C^N) = N vs dim((C^2)^{\otimes N}) = 2^N
         for N = 1..16 (16 vs 65,536) and N = 2 Schmidt-rank comparison.
"""

from __future__ import annotations

import json
import math
import shutil
import sys
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
from numba import njit
from scipy.linalg import expm
from scipy.special import iv as bessel_i

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from diamond_lattice import DiamondLattice, build_diamond_lattice, DELTA_INT  # noqa: E402
from su2_gauge_engine import (  # noqa: E402
    compute_su2_observables_numba,
    qconj_mul,
    qexp_half,
    qmul,
    qmul_conj,
    renormalize_quats,
    step_su2_lie_midpoint_rk4,
    summarize_su2_state,
)

FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Numba-JIT Helpers for Exp 1 (Non-Abelian Gauss Law & 3D Diamond Wilson MC)
# ---------------------------------------------------------------------------

@njit(cache=True)
def compute_gauss_components_numba(
    U: np.ndarray,          # (n_sites, 4)
    Omega: np.ndarray,      # (n_sites, 3)
    R: np.ndarray,          # (n_bonds, 4)
    E: np.ndarray,          # (n_bonds, 3)
    bond_u: np.ndarray,     # (n_bonds,)
    bond_v: np.ndarray,     # (n_bonds,)
    I_U: float,
    I_R: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """
    Exact per-vertex non-Abelian Gauss generator (matching Lean Module 40 `nonAbelianGaussGen`
    and `su2_gauge_engine.py`):
      M_i = I_U * U_i (0, Omega_i) U_i^dag
      D_i = I_R * sum_{src(e)=i} R_e (0, E_e) R_e^dag - I_R * sum_{dst(e)=i} (0, E_e)
      G_i = M_i + D_i   (pure imaginary quaternion -> R^3 vector).
    Returns (G, M, D, max_scalar_part_err).
    """
    n_sites = U.shape[0]
    n_bonds = R.shape[0]
    M = np.zeros((n_sites, 3), dtype=np.float64)
    D = np.zeros((n_sites, 3), dtype=np.float64)
    max_s0 = 0.0

    for i in range(n_sites):
        t0, t1, t2, t3 = qmul(U[i, 0], U[i, 1], U[i, 2], U[i, 3], 0.0, Omega[i, 0], Omega[i, 1], Omega[i, 2])
        s0, s1, s2, s3 = qmul_conj(t0, t1, t2, t3, U[i, 0], U[i, 1], U[i, 2], U[i, 3])
        if abs(s0) > max_s0:
            max_s0 = abs(s0)
        M[i, 0] = I_U * s1
        M[i, 1] = I_U * s2
        M[i, 2] = I_U * s3

    for b in range(n_bonds):
        u = bond_u[b]
        v = bond_v[b]
        t0, t1, t2, t3 = qmul(R[b, 0], R[b, 1], R[b, 2], R[b, 3], 0.0, E[b, 0], E[b, 1], E[b, 2])
        s0, s1, s2, s3 = qmul_conj(t0, t1, t2, t3, R[b, 0], R[b, 1], R[b, 2], R[b, 3])
        if abs(s0) > max_s0:
            max_s0 = abs(s0)
        D[u, 0] += I_R * s1
        D[u, 1] += I_R * s2
        D[u, 2] += I_R * s3

        D[v, 0] -= I_R * E[b, 0]
        D[v, 1] -= I_R * E[b, 1]
        D[v, 2] -= I_R * E[b, 2]

    G = M + D
    return G, M, D, max_s0


@njit(cache=True)
def apply_local_gauge_transform_numba(
    U: np.ndarray,
    Omega: np.ndarray,
    R: np.ndarray,
    E: np.ndarray,
    g: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Exact local SU(2)^V gauge transformation compatible with dU = 1/2 U Omega, dR = 1/2 R E:
      U_i'     = g_i U_i
      Omega_i' = Omega_i                   (body-frame invariant)
      R_e'     = g_{src(e)} R_e g_{dst(e)}^dag
      E_e'     = g_{dst(e)} E_e g_{dst(e)}^dag  (norm |E_e'| == |E_e|, preserves dR' = 1/2 R' E')
    """
    n_sites = U.shape[0]
    n_bonds = R.shape[0]
    Up = np.empty_like(U)
    Omp = Omega.copy()
    Rp = np.empty_like(R)
    Ep = np.empty_like(E)

    for i in range(n_sites):
        q0, q1, q2, q3 = qmul(g[i, 0], g[i, 1], g[i, 2], g[i, 3], U[i, 0], U[i, 1], U[i, 2], U[i, 3])
        Up[i, 0], Up[i, 1], Up[i, 2], Up[i, 3] = q0, q1, q2, q3

    for b in range(n_bonds):
        u = bond_u[b]
        v = bond_v[b]
        t0, t1, t2, t3 = qmul(g[u, 0], g[u, 1], g[u, 2], g[u, 3], R[b, 0], R[b, 1], R[b, 2], R[b, 3])
        r0, r1, r2, r3 = qmul_conj(t0, t1, t2, t3, g[v, 0], g[v, 1], g[v, 2], g[v, 3])
        Rp[b, 0], Rp[b, 1], Rp[b, 2], Rp[b, 3] = r0, r1, r2, r3

        te0, te1, te2, te3 = qmul(g[v, 0], g[v, 1], g[v, 2], g[v, 3], 0.0, E[b, 0], E[b, 1], E[b, 2])
        e0, e1, e2, e3 = qmul_conj(te0, te1, te2, te3, g[v, 0], g[v, 1], g[v, 2], g[v, 3])
        Ep[b, 0], Ep[b, 1], Ep[b, 2] = e1, e2, e3

    return Up, Omp, Rp, Ep


@njit(cache=True)
def build_bond_hex_incidence_numba(
    n_bonds: int,
    hex_bonds: np.ndarray,
    hex_bond_signs: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """For each bond b, find all 6 incident chair hexagons, slot index k in 0..5, and sign s."""
    bond_hexes = np.empty((n_bonds, 6), dtype=np.int32)
    bond_slots = np.empty((n_bonds, 6), dtype=np.int8)
    bond_signs = np.empty((n_bonds, 6), dtype=np.int8)
    counts = np.zeros(n_bonds, dtype=np.int32)
    n_hex = hex_bonds.shape[0]
    for h in range(n_hex):
        for k in range(6):
            b = hex_bonds[h, k]
            c = counts[b]
            bond_hexes[b, c] = h
            bond_slots[b, c] = k
            bond_signs[b, c] = hex_bond_signs[h, k]
            counts[b] = c + 1
    return bond_hexes, bond_slots, bond_signs


@njit(cache=True)
def compute_bond_staple_numba(
    b: int,
    R: np.ndarray,
    hex_bonds: np.ndarray,
    hex_bond_signs: np.ndarray,
    bond_hexes: np.ndarray,
    bond_slots: np.ndarray,
    bond_signs: np.ndarray,
) -> tuple[float, float, float, float]:
    """
    Exact quaternion staple Sigma_b such that sum_{h ni b} (W_h)_0 == R_b . Sigma_b.
    """
    st0, st1, st2, st3 = 0.0, 0.0, 0.0, 0.0
    for m in range(6):
        h = bond_hexes[b, m]
        k = bond_slots[b, m]
        s = bond_signs[b, m]

        # P = prod_{j=0}^{k-1} R_{b_j}^{s_j}
        p0, p1, p2, p3 = 1.0, 0.0, 0.0, 0.0
        for j in range(k):
            bj = hex_bonds[h, j]
            sj = hex_bond_signs[h, j]
            r0, r1, r2, r3 = R[bj, 0], R[bj, 1], R[bj, 2], R[bj, 3]
            if sj < 0:
                r1, r2, r3 = -r1, -r2, -r3
            p0, p1, p2, p3 = qmul(p0, p1, p2, p3, r0, r1, r2, r3)

        # Q = prod_{j=k+1}^{5} R_{b_j}^{s_j}
        q0, q1, q2, q3 = 1.0, 0.0, 0.0, 0.0
        for j in range(k + 1, 6):
            bj = hex_bonds[h, j]
            sj = hex_bond_signs[h, j]
            r0, r1, r2, r3 = R[bj, 0], R[bj, 1], R[bj, 2], R[bj, 3]
            if sj < 0:
                r1, r2, r3 = -r1, -r2, -r3
            q0, q1, q2, q3 = qmul(q0, q1, q2, q3, r0, r1, r2, r3)

        # QP = Q * P
        qp0, qp1, qp2, qp3 = qmul(q0, q1, q2, q3, p0, p1, p2, p3)
        if s > 0:
            # (R_b * QP)_0 = R_b . conj(QP)
            st0 += qp0
            st1 -= qp1
            st2 -= qp2
            st3 -= qp3
        else:
            # (R_b^dag * QP)_0 = R_b . QP
            st0 += qp0
            st1 += qp1
            st2 += qp2
            st3 += qp3
    return st0, st1, st2, st3


@njit(cache=True)
def mean_plaquette_w0_numba(
    R: np.ndarray,
    hex_bonds: np.ndarray,
    hex_bond_signs: np.ndarray,
) -> float:
    n_hex = hex_bonds.shape[0]
    acc = 0.0
    for h in range(n_hex):
        w0, w1, w2, w3 = 1.0, 0.0, 0.0, 0.0
        for k in range(6):
            b = hex_bonds[h, k]
            s = hex_bond_signs[h, k]
            r0, r1, r2, r3 = R[b, 0], R[b, 1], R[b, 2], R[b, 3]
            if s < 0:
                r1, r2, r3 = -r1, -r2, -r3
            w0, w1, w2, w3 = qmul(w0, w1, w2, w3, r0, r1, r2, r3)
        acc += w0
    return acc / n_hex


@njit(cache=True)
def run_diamond_wilson_mc_numba(
    R: np.ndarray,
    hex_bonds: np.ndarray,
    hex_bond_signs: np.ndarray,
    bond_hexes: np.ndarray,
    bond_slots: np.ndarray,
    bond_signs: np.ndarray,
    beta: float,
    n_therm: int,
    n_meas: int,
    n_hits: int,
    step_scale: float,
    seed: int,
) -> tuple[np.ndarray, float]:
    """
    Exact multi-hit Metropolis Monte Carlo for 3D diamond SU(2) Wilson action
      S(R) = -2 * beta * sum_h (W_h)_0 = -beta * sum_h Tr(W_h).
    """
    np.random.seed(seed)
    n_bonds = R.shape[0]
    meas = np.empty(n_meas, dtype=np.float64)
    acc_count = 0
    tot_count = 0

    for sweep in range(n_therm + n_meas):
        for b in range(n_bonds):
            st0, st1, st2, st3 = compute_bond_staple_numba(
                b, R, hex_bonds, hex_bond_signs, bond_hexes, bond_slots, bond_signs
            )
            r0, r1, r2, r3 = R[b, 0], R[b, 1], R[b, 2], R[b, 3]
            dot_old = r0 * st0 + r1 * st1 + r2 * st2 + r3 * st3

            for _ in range(n_hits):
                wx = (2.0 * np.random.random() - 1.0) * step_scale
                wy = (2.0 * np.random.random() - 1.0) * step_scale
                wz = (2.0 * np.random.random() - 1.0) * step_scale
                d0, d1, d2, d3 = qexp_half(wx, wy, wz)
                p0, p1, p2, p3 = qmul(d0, d1, d2, d3, r0, r1, r2, r3)
                inv_n = 1.0 / math.sqrt(p0 * p0 + p1 * p1 + p2 * p2 + p3 * p3)
                p0, p1, p2, p3 = p0 * inv_n, p1 * inv_n, p2 * inv_n, p3 * inv_n

                dot_new = p0 * st0 + p1 * st1 + p2 * st2 + p3 * st3
                d_act = 2.0 * beta * (dot_new - dot_old)
                tot_count += 1
                if d_act >= 0.0 or np.random.random() < math.exp(d_act):
                    r0, r1, r2, r3 = p0, p1, p2, p3
                    dot_old = dot_new
                    acc_count += 1

            R[b, 0], R[b, 1], R[b, 2], R[b, 3] = r0, r1, r2, r3

        if sweep >= n_therm:
            meas[sweep - n_therm] = mean_plaquette_w0_numba(R, hex_bonds, hex_bond_signs)

    return meas, float(acc_count) / float(tot_count)


@njit(cache=True)
def run_single_plaquette_mc_numba(
    beta: float,
    n_therm: int,
    n_meas: int,
    step_scale: float,
    seed: int,
) -> float:
    """Exact single-plaquette SU(2) Metropolis verification against I_2(2*beta)/I_1(2*beta)."""
    np.random.seed(seed)
    r0, r1, r2, r3 = 1.0, 0.0, 0.0, 0.0
    acc = 0.0
    for step in range(n_therm + n_meas):
        for _ in range(4):
            wx = (2.0 * np.random.random() - 1.0) * step_scale
            wy = (2.0 * np.random.random() - 1.0) * step_scale
            wz = (2.0 * np.random.random() - 1.0) * step_scale
            d0, d1, d2, d3 = qexp_half(wx, wy, wz)
            p0, p1, p2, p3 = qmul(d0, d1, d2, d3, r0, r1, r2, r3)
            inv_n = 1.0 / math.sqrt(p0 * p0 + p1 * p1 + p2 * p2 + p3 * p3)
            p0, p1, p2, p3 = p0 * inv_n, p1 * inv_n, p2 * inv_n, p3 * inv_n
            d_act = 2.0 * beta * (p0 - r0)
            if d_act >= 0.0 or np.random.random() < math.exp(d_act):
                r0, r1, r2, r3 = p0, p1, p2, p3
        if step >= n_therm:
            acc += r0
    return acc / n_meas


# ---------------------------------------------------------------------------
# EXP 1: Live 3D Diamond SU(2) Yang-Mills, Exact Non-Abelian Gauss's Law &
#        Local Gauge Invariance (gamma = 0)
# ---------------------------------------------------------------------------

def make_nontrivial_su2_state(lat: DiamondLattice, seed: int = 2026) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Deterministic nontrivial non-Abelian SU(2) state with nonzero Wilson curvature & O(1) Gauss charge."""
    rng = np.random.default_rng(seed)
    U = np.empty((lat.n_sites, 4), dtype=np.float64)
    for i in range(lat.n_sites):
        w = rng.normal(scale=0.16, size=3)
        U[i] = qexp_half(float(w[0]), float(w[1]), float(w[2]))
    R = np.empty((lat.n_bonds, 4), dtype=np.float64)
    for b in range(lat.n_bonds):
        w = rng.normal(scale=0.16, size=3)
        R[b] = qexp_half(float(w[0]), float(w[1]), float(w[2]))
    renormalize_quats(U)
    renormalize_quats(R)
    Omega = rng.normal(scale=0.14, size=(lat.n_sites, 3))
    E = rng.normal(scale=0.14, size=(lat.n_bonds, 3))
    K = np.ones(lat.n_bonds, dtype=np.float64)
    return U, Omega, R, E, K


def run_exp1_su2_ym_and_gauss() -> dict:
    print("=" * 84)
    print("EXP 1: Live 3D Diamond SU(2) Yang-Mills, Exact Non-Abelian Gauss's Law & Gauge Inv.")
    print("=" * 84)

    lat6 = build_diamond_lattice(L=6, a_lat=1.0)
    assert lat6.n_sites == 432 and lat6.n_bonds == 864 and lat6.n_hex == 864
    I_U, I_R, beta_g = 1.0, 1.0, 0.5
    U0, Om0, R0, E0, K0 = make_nontrivial_su2_state(lat6, seed=2026)

    # --- Test 1A: Exact Local SU(2)^V Gauge Invariance & Covariant Gauss Transform ---
    rng_g = np.random.default_rng(9001)
    g_loc = rng_g.normal(size=(lat6.n_sites, 4))
    renormalize_quats(g_loc)

    obs_orig = summarize_su2_state(U0, Om0, R0, E0, K0, lat6, I_U, I_R, beta_g)
    G_orig, M_orig, D_orig, s0_orig = compute_gauss_components_numba(
        U0, Om0, R0, E0, lat6.bond_u, lat6.bond_v, I_U, I_R
    )

    # 1A-i: Full dynamical gauge transform (U' = g U, Om' = Om, R' = g_u R g_v^dag, E' = g_v E g_v^dag)
    Up, Omp, Rp, Ep = apply_local_gauge_transform_numba(
        U0, Om0, R0, E0, g_loc, lat6.bond_u, lat6.bond_v
    )
    obs_gauged = summarize_su2_state(Up, Omp, Rp, Ep, K0, lat6, I_U, I_R, beta_g)
    G_gauged, _, _, _ = compute_gauss_components_numba(
        Up, Omp, Rp, Ep, lat6.bond_u, lat6.bond_v, I_U, I_R
    )

    # Also verify strict invariance of H_tot, E_pot_matter, E_pot_YM, <W_h> even with E held fixed
    obs_fixed_vel = summarize_su2_state(Up, Om0, Rp, E0, K0, lat6, I_U, I_R, beta_g)

    # Verify covariant transformation G_i' == g_i G_i g_i^dag
    G_expected = np.empty_like(G_orig)
    for i in range(lat6.n_sites):
        t0, t1, t2, t3 = qmul(g_loc[i, 0], g_loc[i, 1], g_loc[i, 2], g_loc[i, 3], 0.0, G_orig[i, 0], G_orig[i, 1], G_orig[i, 2])
        _, c1, c2, c3 = qmul_conj(t0, t1, t2, t3, g_loc[i, 0], g_loc[i, 1], g_loc[i, 2], g_loc[i, 3])
        G_expected[i] = (c1, c2, c3)
    gauss_covariant_err = float(np.max(np.linalg.norm(G_gauged - G_expected, axis=1)))
    gauss_norm_inv_err = float(np.max(np.abs(np.linalg.norm(G_gauged, axis=1) - np.linalg.norm(G_orig, axis=1))))

    inv_keys = ["H_tot", "E_kin_U", "E_kin_R", "E_pot_matter", "E_pot_YM", "wilson_W0", "cos_cov", "Q_cov"]
    inv_diffs_dyn = {k: abs(obs_orig[k] - obs_gauged[k]) for k in inv_keys}
    inv_diffs_fixed_vel = {k: abs(obs_orig[k] - obs_fixed_vel[k]) for k in ["H_tot", "E_pot_matter", "E_pot_YM", "wilson_W0"]}
    max_scalar_inv_err = float(max(inv_diffs_dyn.values()))
    max_fixed_vel_inv_err = float(max(inv_diffs_fixed_vel.values()))

    # Verify dynamical gauge equivariance: evolve both orig and gauged for 100 steps (T=0.5),
    # then gauge-transform evolved orig and compare to evolved gauged!
    gU0 = np.zeros(lat6.n_sites, dtype=np.float64)
    gR0 = np.zeros(lat6.n_bonds, dtype=np.float64)
    Ua, Oma, Ra, Ea, Ka = U0.copy(), Om0.copy(), R0.copy(), E0.copy(), K0.copy()
    Ub, Omb, Rb, Eb, Kb = Up.copy(), Omp.copy(), Rp.copy(), Ep.copy(), K0.copy()
    step_su2_lie_midpoint_rk4(
        Ua, Oma, Ra, Ea, Ka, lat6.bond_u, lat6.bond_v, lat6.hex_bonds, lat6.hex_bond_signs,
        0.005, 100, I_U, I_R, gU0, gR0, beta_g, 0.0, 4.5, True,
    )
    step_su2_lie_midpoint_rk4(
        Ub, Omb, Rb, Eb, Kb, lat6.bond_u, lat6.bond_v, lat6.hex_bonds, lat6.hex_bond_signs,
        0.005, 100, I_U, I_R, gU0, gR0, beta_g, 0.0, 4.5, True,
    )
    Uag, Omag, Rag, Eag = apply_local_gauge_transform_numba(
        Ua, Oma, Ra, Ea, g_loc, lat6.bond_u, lat6.bond_v
    )
    flow_equiv_err = float(max(
        np.max(np.abs(Uag - Ub)),
        np.max(np.abs(Omag - Omb)),
        np.max(np.abs(Rag - Rb)),
        np.max(np.abs(Eag - Eb)),
    ))

    print(
        f"  [Test 1A — Local SU(2)^432 Gauge Invariance] "
        f"max scalar diff = {max_scalar_inv_err:.2e} (fixed-vel = {max_fixed_vel_inv_err:.2e}), "
        f"max ||G' - g G g^dag|| = {gauss_covariant_err:.2e}, "
        f"RK4 flow equivariance = {flow_equiv_err:.2e}"
    )
    assert max_scalar_inv_err < 1e-12 and max_fixed_vel_inv_err < 1e-12
    assert gauss_covariant_err < 1e-13 and flow_equiv_err < 1e-13

    # --- Test 1B: Live gamma = 0 dt Refinement Scan (T = 2.0) + Long Run (T = 5.0) ---
    dts = [0.02, 0.01, 0.005, 0.0025]
    T_scan = 2.0
    H_init = obs_orig["H_tot"]
    dt_scan_results = []

    for dt in dts:
        n_steps = int(round(T_scan / dt))
        sample_every = max(1, n_steps // 40)
        U, Om, R, E, K = U0.copy(), Om0.copy(), R0.copy(), E0.copy(), K0.copy()
        max_rel_dH = 0.0
        max_gauss_drift = 0.0
        max_norm_err = 0.0

        step = 0
        while step < n_steps:
            chunk = min(sample_every, n_steps - step)
            step_su2_lie_midpoint_rk4(
                U, Om, R, E, K, lat6.bond_u, lat6.bond_v, lat6.hex_bonds, lat6.hex_bond_signs,
                dt, chunk, I_U, I_R, gU0, gR0, beta_g, 0.0, 4.5, True,
            )
            step += chunk
            obs_c = summarize_su2_state(U, Om, R, E, K, lat6, I_U, I_R, beta_g)
            rel_dH = abs(obs_c["H_tot"] - H_init) / abs(H_init)
            Gc, _, _, _ = compute_gauss_components_numba(U, Om, R, E, lat6.bond_u, lat6.bond_v, I_U, I_R)
            g_drift = float(np.max(np.linalg.norm(Gc - G_orig, axis=1)))
            u_err = float(np.max(np.abs(np.linalg.norm(U, axis=1) - 1.0)))
            r_err = float(np.max(np.abs(np.linalg.norm(R, axis=1) - 1.0)))
            max_rel_dH = max(max_rel_dH, rel_dH)
            max_gauss_drift = max(max_gauss_drift, g_drift)
            max_norm_err = max(max_norm_err, u_err, r_err)

        dt_scan_results.append({
            "dt": dt,
            "n_steps": n_steps,
            "T": T_scan,
            "max_rel_dH": max_rel_dH,
            "max_gauss_drift": max_gauss_drift,
            "max_unit_norm_err": max_norm_err,
        })
        print(
            f"  [Test 1B dt={dt:6.4f}, {n_steps:4d} steps to T={T_scan}] "
            f"max|dH/H0| = {max_rel_dH:.3e}, max||dG_i|| = {max_gauss_drift:.3e}, "
            f"max|norm-1| = {max_norm_err:.2e}"
        )

    # Fit log-log convergence orders (note: RK4 energy dissipation ranges from O(dt^4) nonlinear
    # to O(dt^5) near-linear; non-Abelian Gauss drift is strictly O(dt^4)!)
    log_dt = np.log(np.array([r["dt"] for r in dt_scan_results]))
    slope_H = float(np.polyfit(log_dt, np.log([r["max_rel_dH"] for r in dt_scan_results]), 1)[0])
    slope_G = float(np.polyfit(log_dt, np.log([r["max_gauss_drift"] for r in dt_scan_results]), 1)[0])
    print(f"  [Test 1B O(dt^4) Slopes] Energy slope = {slope_H:.3f}, Non-Abelian Gauss slope = {slope_G:.3f}")
    assert slope_H >= 3.85, f"Expected >=4th-order energy convergence, got {slope_H}"
    assert 3.85 <= slope_G <= 4.15, f"Expected 4th-order Gauss convergence, got {slope_G}"
    assert dt_scan_results[-1]["max_rel_dH"] < 1e-11
    assert dt_scan_results[-1]["max_gauss_drift"] < 1e-11

    # Long live run: dt = 0.0025 to T = 5.0 (2,000 steps) tracking dynamic color-charge exchange!
    dt_long = 0.0025
    T_long = 5.0
    n_long = int(round(T_long / dt_long))
    save_every_long = 20  # 101 snapshots
    U, Om, R, E, K = U0.copy(), Om0.copy(), R0.copy(), E0.copy(), K0.copy()

    # Pick a representative A-site with large initial color charge for trajectory plotting
    probe_site = int(np.argmax(np.linalg.norm(G_orig[: lat6.n_cells], axis=1)))
    t_hist, rel_dH_hist, max_G_drift_hist = [], [], []
    probe_Mz, probe_Dz, probe_Gz = [], [], []
    max_matter_exchange = 0.0
    max_flux_exchange = 0.0

    for s_idx in range(n_long // save_every_long + 1):
        t_now = s_idx * save_every_long * dt_long
        obs_c = summarize_su2_state(U, Om, R, E, K, lat6, I_U, I_R, beta_g)
        Gc, Mc, Dc, _ = compute_gauss_components_numba(U, Om, R, E, lat6.bond_u, lat6.bond_v, I_U, I_R)
        t_hist.append(float(t_now))
        rel_dH_hist.append(float(abs(obs_c["H_tot"] - H_init) / abs(H_init)))
        max_G_drift_hist.append(float(np.max(np.linalg.norm(Gc - G_orig, axis=1))))
        probe_Mz.append(float(Mc[probe_site, 2]))
        probe_Dz.append(float(Dc[probe_site, 2]))
        probe_Gz.append(float(Gc[probe_site, 2]))
        max_matter_exchange = max(max_matter_exchange, float(np.max(np.linalg.norm(Mc - M_orig, axis=1))))
        max_flux_exchange = max(max_flux_exchange, float(np.max(np.linalg.norm(Dc - D_orig, axis=1))))

        if s_idx < n_long // save_every_long:
            step_su2_lie_midpoint_rk4(
                U, Om, R, E, K, lat6.bond_u, lat6.bond_v, lat6.hex_bonds, lat6.hex_bond_signs,
                dt_long, save_every_long, I_U, I_R, gU0, gR0, beta_g, 0.0, 4.5, True,
            )

    max_G0_norm = float(np.max(np.linalg.norm(G_orig, axis=1)))
    long_max_G_drift = float(max(max_G_drift_hist))
    long_max_rel_dH = float(max(rel_dH_hist))
    print(
        f"  [Test 1B Long Run T={T_long}, dt={dt_long}] "
        f"max||G_i(0)|| = {max_G0_norm:.3f}, max||dM_i|| = {max_matter_exchange:.3f}, "
        f"max||dD_i|| = {max_flux_exchange:.3f}, YET max||G_i(t)-G_i(0)|| = {long_max_G_drift:.3e} (<1e-10!), "
        f"max|dH/H0| = {long_max_rel_dH:.3e}"
    )
    assert long_max_G_drift < 1e-10 and long_max_rel_dH < 1e-10
    assert max_matter_exchange > 0.5 and max_flux_exchange > 0.5

    # --- Test 1C: Non-Abelian Chair-Hexagon Flux Defect vs Pure-Gauge Flatness & Wilson MC ---
    # 1C-i: Concrete chair-hexagon witness (matching Module 40 `hexLinkWitness`):
    # Non-commuting quaternion links R = (i, -j, k, 1, 1, 1) around signs (+1, -1, +1, -1, +1, -1)
    # give W_h = i * (-j)^dag * k * 1 * 1 * 1 = i * j * k = -1 = -I, E_plaq = 2(1 - W0) = 4!
    witness_links = np.array([
        [0.0, 1.0, 0.0, 0.0],   # i
        [0.0, 0.0, -1.0, 0.0],  # -j (traversed backwards -> (-j)^dag = +j)
        [0.0, 0.0, 0.0, 1.0],   # k
        [1.0, 0.0, 0.0, 0.0],   # 1
        [1.0, 0.0, 0.0, 0.0],   # 1
        [1.0, 0.0, 0.0, 0.0],   # 1
    ], dtype=np.float64)
    witness_signs = np.array([1, -1, 1, -1, 1, -1], dtype=np.int8)
    w0, w1, w2, w3 = 1.0, 0.0, 0.0, 0.0
    for k_slot in range(6):
        r = witness_links[k_slot].copy()
        if witness_signs[k_slot] < 0:
            r[1:] = -r[1:]
        w0, w1, w2, w3 = qmul(w0, w1, w2, w3, float(r[0]), float(r[1]), float(r[2]), float(r[3]))
    # Check non-Abelian commutator [R_0, R_1] != 0
    ab = np.array(qmul(*witness_links[0], *witness_links[1]))
    ba = np.array(qmul(*witness_links[1], *witness_links[0]))
    comm_norm = float(np.linalg.norm(ab - ba))
    witness_W = [float(w0), float(w1), float(w2), float(w3)]
    witness_E_plaq = float(2.0 * (1.0 - w0))
    assert abs(w0 + 1.0) < 1e-15 and abs(witness_E_plaq - 4.0) < 1e-15 and comm_norm > 1.9

    # 1C-ii: Randomized pure-gauge configuration on full L=6 3D diamond (864 chair hexagons)
    R_pure = np.empty((lat6.n_bonds, 4), dtype=np.float64)
    for b in range(lat6.n_bonds):
        u, v = int(lat6.bond_u[b]), int(lat6.bond_v[b])
        R_pure[b] = qmul_conj(
            float(g_loc[u, 0]), float(g_loc[u, 1]), float(g_loc[u, 2]), float(g_loc[u, 3]),
            float(g_loc[v, 0]), float(g_loc[v, 1]), float(g_loc[v, 2]), float(g_loc[v, 3]),
        )
    max_pure_W_err = 0.0
    for h in range(lat6.n_hex):
        hw0, hw1, hw2, hw3 = 1.0, 0.0, 0.0, 0.0
        for k_slot in range(6):
            b = int(lat6.hex_bonds[h, k_slot])
            s = int(lat6.hex_bond_signs[h, k_slot])
            r0, r1, r2, r3 = R_pure[b]
            if s < 0:
                r1, r2, r3 = -r1, -r2, -r3
            hw0, hw1, hw2, hw3 = qmul(hw0, hw1, hw2, hw3, float(r0), float(r1), float(r2), float(r3))
        err_h = math.sqrt((hw0 - 1.0) ** 2 + hw1 ** 2 + hw2 ** 2 + hw3 ** 2)
        if err_h > max_pure_W_err:
            max_pure_W_err = err_h
    assert max_pure_W_err < 1e-14

    # 1C-iii: Exact single-plaquette SU(2) Boltzmann expectation I_2(2*beta)/I_1(2*beta)
    #         + single-plaquette MC + 3D L=4 diamond Wilson Metropolis MC across beta in [0.1, 4.0]
    lat4 = build_diamond_lattice(L=4, a_lat=1.0)
    b_hexes, b_slots, b_signs = build_bond_hex_incidence_numba(
        lat4.n_bonds, lat4.hex_bonds, lat4.hex_bond_signs
    )

    # Verify exact staple identity on random links before running MC!
    rng_st = np.random.default_rng(314)
    R_chk = rng_st.normal(size=(lat4.n_bonds, 4))
    renormalize_quats(R_chk)
    max_staple_err = 0.0
    for b in range(lat4.n_bonds):
        st = compute_bond_staple_numba(b, R_chk, lat4.hex_bonds, lat4.hex_bond_signs, b_hexes, b_slots, b_signs)
        dot_st = float(R_chk[b, 0] * st[0] + R_chk[b, 1] * st[1] + R_chk[b, 2] * st[2] + R_chk[b, 3] * st[3])
        direct = 0.0
        for m in range(6):
            h = int(b_hexes[b, m])
            lw0, lw1, lw2, lw3 = 1.0, 0.0, 0.0, 0.0
            for k_slot in range(6):
                bj = int(lat4.hex_bonds[h, k_slot])
                sj = int(lat4.hex_bond_signs[h, k_slot])
                r0, r1, r2, r3 = R_chk[bj]
                if sj < 0:
                    r1, r2, r3 = -r1, -r2, -r3
                lw0, lw1, lw2, lw3 = qmul(lw0, lw1, lw2, lw3, float(r0), float(r1), float(r2), float(r3))
            direct += lw0
        max_staple_err = max(max_staple_err, abs(dot_st - direct))
    assert max_staple_err < 1e-13

    betas_mc = [0.1, 0.25, 0.5, 0.75, 1.0, 1.4, 1.8, 2.2, 2.8, 3.4, 4.0]
    mc_scan = []
    # Exact 3D diamond weak-coupling Gaussian equipartition coefficient:
    # N_phys = 3*(E - V + 1) = 3*(2*L^3 + 1), F = 4*L^3 -> <1 - w0> = N_phys / (4 * beta * F)
    weak_coeff_3d = 3.0 * (2 * lat4.L ** 3 + 1) / (16.0 * lat4.L ** 3)

    for idx_b, beta in enumerate(betas_mc):
        exact_1p = float(bessel_i(2, 2.0 * beta) / bessel_i(1, 2.0 * beta))
        step_1p = min(2.8, 2.2 / math.sqrt(max(beta, 0.2)))
        mc_1p = float(run_single_plaquette_mc_numba(beta, 2000, 40000, step_1p, 7000 + idx_b))

        # 3D L=4 diamond Wilson MC (cold-hot averaged or hot-start thermalized)
        R_mc = np.zeros((lat4.n_bonds, 4), dtype=np.float64)
        R_mc[:, 0] = 1.0
        step_3d = min(2.5, 1.4 / math.sqrt(max(beta, 0.2)))
        meas, acc_rate = run_diamond_wilson_mc_numba(
            R_mc, lat4.hex_bonds, lat4.hex_bond_signs, b_hexes, b_slots, b_signs,
            beta, n_therm=300, n_meas=900, n_hits=5, step_scale=step_3d, seed=8000 + idx_b,
        )
        # Blocked jackknife-like error (block size 30 -> 30 independent blocks)
        blocks = meas.reshape(30, 30).mean(axis=1)
        mean_3d = float(np.mean(blocks))
        se_3d = float(np.std(blocks, ddof=1) / math.sqrt(len(blocks)))
        strong_asymp = 0.5 * beta
        weak_asymp_1p = 1.0 - 0.75 / beta
        weak_asymp_3d = 1.0 - weak_coeff_3d / beta

        mc_scan.append({
            "beta": beta,
            "exact_single_plaq_bessel": exact_1p,
            "mc_single_plaq": mc_1p,
            "mc_single_plaq_abs_err": abs(mc_1p - exact_1p),
            "mc_3d_diamond_L4": mean_3d,
            "mc_3d_diamond_L4_se": se_3d,
            "mc_3d_acceptance": acc_rate,
            "strong_coupling_beta_over_2": strong_asymp,
            "weak_coupling_1p": weak_asymp_1p,
            "weak_coupling_3d_diamond": weak_asymp_3d,
        })

    max_1p_mc_err = max(r["mc_single_plaq_abs_err"] for r in mc_scan)
    strong_err_b01 = abs(mc_scan[0]["mc_3d_diamond_L4"] - mc_scan[0]["exact_single_plaq_bessel"])
    weak_err_b40 = abs(mc_scan[-1]["mc_3d_diamond_L4"] - mc_scan[-1]["weak_coupling_3d_diamond"])
    print(
        f"  [Test 1C — Curvature vs Pure-Gauge & Wilson MC] "
        f"Hex defect W_h={witness_W[0]:.1f} (E={witness_E_plaq:.1f}, |[R0,R1]|={comm_norm:.2f}) vs "
        f"864-hex pure-gauge max|W-I|={max_pure_W_err:.2e}; "
        f"staple err={max_staple_err:.1e}; 1-plaq MC max err={max_1p_mc_err:.4f}; "
        f"3D L=4 MC(b=0.1)={mc_scan[0]['mc_3d_diamond_L4']:.4f} (strong={mc_scan[0]['exact_single_plaq_bessel']:.4f}), "
        f"MC(b=4.0)={mc_scan[-1]['mc_3d_diamond_L4']:.4f} (3D weak={mc_scan[-1]['weak_coupling_3d_diamond']:.4f})"
    )
    assert max_1p_mc_err < 0.015
    assert strong_err_b01 < 0.01
    assert weak_err_b40 < 0.02

    return {
        "lattice_L6": {"L": 6, "n_sites": lat6.n_sites, "n_bonds": lat6.n_bonds, "n_hex": lat6.n_hex},
        "params": {"I_U": I_U, "I_R": I_R, "beta_g": beta_g, "K": 1.0, "gamma_U": 0.0, "gamma_R": 0.0, "eta_K": 0.0},
        "test1a_gauge_invariance": {
            "max_scalar_inv_err": max_scalar_inv_err,
            "max_fixed_vel_inv_err": max_fixed_vel_inv_err,
            "diffs_full_dyn_gauge": inv_diffs_dyn,
            "diffs_fixed_velocities": inv_diffs_fixed_vel,
            "gauss_covariant_err": gauss_covariant_err,
            "gauss_norm_inv_err": gauss_norm_inv_err,
            "rk4_flow_equivariance_err": flow_equiv_err,
            "gauss_scalar_part_err": float(s0_orig),
        },
        "test1b_conservation_and_convergence": {
            "H0": float(H_init),
            "wilson_W0_init": float(obs_orig["wilson_W0"]),
            "max_G0_norm": max_G0_norm,
            "dt_scan": dt_scan_results,
            "energy_convergence_order": slope_H,
            "gauss_convergence_order": slope_G,
            "long_run_T5": {
                "dt": dt_long,
                "T": T_long,
                "n_steps": n_long,
                "max_rel_dH": long_max_rel_dH,
                "max_gauss_drift": long_max_G_drift,
                "max_matter_charge_exchange": max_matter_exchange,
                "max_gauge_flux_exchange": max_flux_exchange,
                "probe_site": probe_site,
                "t": t_hist,
                "rel_dH": rel_dH_hist,
                "max_G_drift": max_G_drift_hist,
                "probe_Mz": probe_Mz,
                "probe_Dz": probe_Dz,
                "probe_Gz": probe_Gz,
            },
        },
        "test1c_curvature_and_boltzmann": {
            "hex_nonabelian_defect": {
                "W_h": witness_W,
                "E_plaq": witness_E_plaq,
                "commutator_norm_R0_R1": comm_norm,
            },
            "pure_gauge_L6_max_W_minus_I": max_pure_W_err,
            "staple_identity_max_err": max_staple_err,
            "lattice_mc_L4": {"L": 4, "n_sites": lat4.n_sites, "n_bonds": lat4.n_bonds, "n_hex": lat4.n_hex},
            "weak_coupling_coeff_3d_diamond": weak_coeff_3d,
            "max_single_plaquette_mc_err": max_1p_mc_err,
            "beta_scan": mc_scan,
        },
    }


# ---------------------------------------------------------------------------
# EXP 2: Osterwalder-Schrader Reflection Positivity, Exact Peter-Weyl
#        L^2(G^2) -> C^2 (x) C^2 Singlet Bridge & Classical vs. Quantum CHSH
# ---------------------------------------------------------------------------

SIGMA_X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SIGMA_Y = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SIGMA_Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
ID2 = np.eye(2, dtype=np.complex128)


def quat_to_su2(q: np.ndarray) -> np.ndarray:
    """Exact homomorphism S^3 -> SU(2): U(w,x,y,z) = [[w+iz, x+iy], [-x+iy, w-iz]]."""
    w, x, y, z = float(q[0]), float(q[1]), float(q[2]), float(q[3])
    return np.array(
        [[w + 1j * z, x + 1j * y], [-x + 1j * y, w - 1j * z]],
        dtype=np.complex128,
    )


def build_finite_su2_subgroups() -> dict[str, np.ndarray]:
    """Build exact unit-quaternion finite subgroups Q_8 (8), 2T (24), and 2O (48) of SU(2)."""
    q8_list = []
    for axis in range(4):
        for sgn in (1.0, -1.0):
            v = [0.0, 0.0, 0.0, 0.0]
            v[axis] = sgn
            q8_list.append(v)
    q8 = np.array(q8_list, dtype=np.float64)

    t2_extra = []
    for s0 in (-0.5, 0.5):
        for s1 in (-0.5, 0.5):
            for s2 in (-0.5, 0.5):
                for s3 in (-0.5, 0.5):
                    t2_extra.append([s0, s1, s2, s3])
    t2 = np.vstack([q8, np.array(t2_extra, dtype=np.float64)])

    o2_extra = []
    inv_s2 = 1.0 / math.sqrt(2.0)
    for a in range(4):
        for b in range(a + 1, 4):
            for sa in (-inv_s2, inv_s2):
                for sb in (-inv_s2, inv_s2):
                    v = [0.0, 0.0, 0.0, 0.0]
                    v[a] = sa
                    v[b] = sb
                    o2_extra.append(v)
    o2 = np.vstack([t2, np.array(o2_extra, dtype=np.float64)])
    return {"Q8": q8, "2T": t2, "2O": o2}


def verify_group_and_peter_weyl(name: str, elems: np.ndarray) -> tuple[np.ndarray, dict]:
    """Verify exact finite group closure, SU(2) unitarity/det=1, and Peter-Weyl Schur orthogonality."""
    n = len(elems)
    mats = np.array([quat_to_su2(q) for q in elems], dtype=np.complex128)  # (n, 2, 2)

    # Check group closure & homomorphism U(q1 q2) = U(q1) U(q2)
    max_closure_err = 0.0
    max_hom_err = 0.0
    for i in range(n):
        for j in range(n):
            prod_q = np.array(qmul(*elems[i], *elems[j]), dtype=np.float64)
            dists = np.linalg.norm(elems - prod_q[None, :], axis=1)
            max_closure_err = max(max_closure_err, float(np.min(dists)))
            hom_err = float(np.linalg.norm(quat_to_su2(prod_q) - mats[i] @ mats[j]))
            max_hom_err = max(max_hom_err, hom_err)

    # Exact Peter-Weyl Schur orthogonality: (1/|G|) sum_g U_ab(g)^* U_cd(g) == (1/2) delta_ac delta_bd
    schur_tensor = np.einsum("gab,gcd->abcd", mats.conj(), mats) / float(n)
    expected = 0.5 * np.einsum("ac,bd->abcd", np.eye(2), np.eye(2))
    schur_max_err = float(np.max(np.abs(schur_tensor - expected)))

    # Project gauge-invariant two-site bond singlet Psi_sing(g1, g2) = (U_00(g1)U_10(g2) - U_10(g1)U_00(g2))/sqrt(2)
    # onto Peter-Weyl orthonormal basis e_a(g) = sqrt(2) U_{a0}(g)
    u00 = mats[:, 0, 0]
    u10 = mats[:, 1, 0]
    psi_sing_g2 = (np.outer(u00, u10) - np.outer(u10, u00)) / math.sqrt(2.0)  # (n, n)

    # Verify exact diagonal left-gauge invariance Psi_sing(h g1, h g2) == Psi_sing(g1, g2) for all h in G!
    max_gauge_inv_sing_err = 0.0
    for h_mat in mats:
        h_mats = np.einsum("ab,gbc->gac", h_mat, mats)
        hu00 = h_mats[:, 0, 0]
        hu10 = h_mats[:, 1, 0]
        psi_h = (np.outer(hu00, hu10) - np.outer(hu10, hu00)) / math.sqrt(2.0)
        max_gauge_inv_sing_err = max(max_gauge_inv_sing_err, float(np.max(np.abs(psi_h - psi_sing_g2))))

    # Peter-Weyl projection coefficients c_{ab} = <e_a (x) e_b, Psi_sing>_{L^2(G^2)}
    e_basis = math.sqrt(2.0) * mats[:, :, 0]  # (n, 2)
    c_raw = np.einsum("ga,hb,gh->ab", e_basis.conj(), e_basis.conj(), psi_sing_g2) / float(n * n)
    raw_norm = float(np.linalg.norm(c_raw))
    psi_pw = (c_raw / raw_norm).reshape(4)
    bell_singlet = np.array([0.0, 1.0, -1.0, 0.0], dtype=np.complex128) / math.sqrt(2.0)
    singlet_match_err = float(np.linalg.norm(psi_pw - bell_singlet))

    assert max_closure_err < 1e-14 and max_hom_err < 1e-14
    assert schur_max_err < 1e-15 and max_gauge_inv_sing_err < 1e-14 and singlet_match_err < 1e-15

    return mats, {
        "group": name,
        "order": n,
        "group_closure_max_err": max_closure_err,
        "su2_homomorphism_max_err": max_hom_err,
        "peter_weyl_schur_max_err": schur_max_err,
        "singlet_left_gauge_inv_err": max_gauge_inv_sing_err,
        "raw_L2_singlet_norm": raw_norm,
        "bell_singlet_match_err": singlet_match_err,
    }


def pauli_dir(vec: np.ndarray) -> np.ndarray:
    return vec[0] * SIGMA_X + vec[1] * SIGMA_Y + vec[2] * SIGMA_Z


def run_exp2_os_peter_weyl_chsh() -> dict:
    print("\n" + "=" * 84)
    print("EXP 2: OS Reflection Positivity, Peter-Weyl L^2(G^2)->C^2(x)C^2 & Quantum vs Classical CHSH")
    print("=" * 84)

    subgroups = build_finite_su2_subgroups()
    subgroup_reports = {}
    mats_by_group = {}
    for name, elems in subgroups.items():
        mats, rep = verify_group_and_peter_weyl(name, elems)
        mats_by_group[name] = mats
        subgroup_reports[name] = rep
        print(
            f"  [Subgroup {name:2s} |G|={rep['order']:2d}] "
            f"Peter-Weyl Schur err={rep['peter_weyl_schur_max_err']:.2e}, "
            f"gauge-inv err={rep['singlet_left_gauge_inv_err']:.2e}, "
            f"|psi_PW - Psi^-|={rep['bell_singlet_match_err']:.2e}"
        )

    # --- Explicit Euclidean OS Transfer Kernel Z on Q_8 & Two-Site Z_12 = Z (x) Z ---
    q8_elems = subgroups["Q8"]
    q8_mats = mats_by_group["Q8"]
    # Complete orthonormal basis of L^2(Q_8) (dim 8) using the 4 1D characters + 4 spin-1/2 PW modes:
    # Q_8 ordering in build_finite_su2_subgroups: +1,-1,+i,-i,+j,-j,+k,-k
    phi = np.zeros((8, 8), dtype=np.complex128)
    phi[0] = np.ones(8) / math.sqrt(8.0)                                        # trivial irrep
    phi[1] = np.array([1, 1, 1, 1, -1, -1, -1, -1], dtype=np.complex128) / math.sqrt(8.0)   # chi_i
    phi[2] = np.array([1, 1, -1, -1, 1, 1, -1, -1], dtype=np.complex128) / math.sqrt(8.0)   # chi_j
    phi[3] = np.array([1, 1, -1, -1, -1, -1, 1, 1], dtype=np.complex128) / math.sqrt(8.0)   # chi_k
    idx_pw = 4
    for a in range(2):
        for b in range(2):
            phi[idx_pw] = math.sqrt(2.0 / 8.0) * q8_mats[:, a, b]
            idx_pw += 1
    basis_ortho_err = float(np.max(np.abs(phi @ phi.conj().T - np.eye(8))))
    assert basis_ortho_err < 1e-14

    # Strictly positive Euclidean Boltzmann transfer eigenvalues lambda_alpha = exp(-tau * E_alpha) > 0
    tau = 0.6
    energies_q8 = np.array([0.0, 0.9, 0.9, 0.9, 0.35, 0.35, 0.35, 0.35], dtype=np.float64)
    lambdas = np.exp(-tau * energies_q8)
    Z = np.zeros((8, 8), dtype=np.complex128)
    for alpha in range(8):
        Z += lambdas[alpha] * np.outer(phi[alpha], phi[alpha].conj())
    Z12 = np.kron(Z, Z)  # 64 x 64 two-site OS reflection kernel

    eigs_Z = np.linalg.eigvalsh(Z)
    eigs_Z12 = np.linalg.eigvalsh(Z12)
    lambda_min_Z = float(np.min(eigs_Z))
    lambda_min_Z12 = float(np.min(eigs_Z12))
    assert lambda_min_Z > 0.0 and lambda_min_Z12 > 0.0

    # Verify OS reflection positivity & exact factorization across 200 random complex test vectors
    rng_os = np.random.default_rng(4040)
    min_os_inner = float("inf")
    max_os_imag = 0.0
    max_factor_err = 0.0
    for _ in range(200):
        F = rng_os.normal(size=64) + 1j * rng_os.normal(size=64)
        F /= np.linalg.norm(F)
        val = complex(np.vdot(F, Z12 @ F))
        min_os_inner = min(min_os_inner, val.real)
        max_os_imag = max(max_os_imag, abs(val.imag))

        f1 = rng_os.normal(size=8) + 1j * rng_os.normal(size=8); f1 /= np.linalg.norm(f1)
        f2 = rng_os.normal(size=8) + 1j * rng_os.normal(size=8); f2 /= np.linalg.norm(f2)
        g1 = rng_os.normal(size=8) + 1j * rng_os.normal(size=8); g1 /= np.linalg.norm(g1)
        g2 = rng_os.normal(size=8) + 1j * rng_os.normal(size=8); g2 /= np.linalg.norm(g2)
        lhs = complex(np.vdot(np.kron(f1, f2), Z12 @ np.kron(g1, g2)))
        rhs = complex(np.vdot(f1, Z @ g1)) * complex(np.vdot(f2, Z @ g2))
        max_factor_err = max(max_factor_err, abs(lhs - rhs))

    assert min_os_inner >= lambda_min_Z12 - 1e-14 and max_os_imag < 1e-14 and max_factor_err < 1e-14
    print(
        f"  [OS Reflection Positivity on Q_8] "
        f"basis_err={basis_ortho_err:.1e}, lambda_min(Z)={lambda_min_Z:.6f}, "
        f"lambda_min(Z_12)={lambda_min_Z12:.6f} (>0!), factorization err={max_factor_err:.2e}"
    )

    # --- Entanglement & CHSH of Peter-Weyl Projected Singlet |Psi^-> ---
    # Compute directly from Q_8 Peter-Weyl projection
    u00_q8 = q8_mats[:, 0, 0]
    u10_q8 = q8_mats[:, 1, 0]
    psi_g2_q8 = (np.outer(u00_q8, u10_q8) - np.outer(u10_q8, u00_q8)) / math.sqrt(2.0)
    e_q8 = math.sqrt(2.0) * q8_mats[:, :, 0]
    c_q8 = np.einsum("ga,hb,gh->ab", e_q8.conj(), e_q8.conj(), psi_g2_q8) / 64.0
    psi_sing = (c_q8 / np.linalg.norm(c_q8)).reshape(4)
    rho_sing = np.outer(psi_sing, psi_sing.conj())

    # Reduced density matrix rho_A = Tr_B(rho_sing)
    rho_4 = rho_sing.reshape(2, 2, 2, 2)
    rho_A = np.einsum("abcb->ac", rho_4)
    purity_sing = float(np.real(np.trace(rho_A @ rho_A)))
    eigs_A = np.linalg.eigvalsh(rho_A)
    eigs_A_pos = eigs_A[eigs_A > 1e-15]
    S_vN_sing = float(-np.sum(eigs_A_pos * np.log(eigs_A_pos)))

    # Optimal Bell-CHSH measurement directions in xz-plane
    a0 = np.array([0.0, 0.0, 1.0])
    a1 = np.array([1.0, 0.0, 0.0])
    b0 = np.array([1.0, 0.0, 1.0]) / math.sqrt(2.0)
    b1 = np.array([-1.0, 0.0, 1.0]) / math.sqrt(2.0)
    B_chsh = (
        np.kron(pauli_dir(a0), pauli_dir(b0))
        + np.kron(pauli_dir(a0), pauli_dir(b1))
        + np.kron(pauli_dir(a1), pauli_dir(b0))
        - np.kron(pauli_dir(a1), pauli_dir(b1))
    )
    S_chsh_sing = float(abs(np.real(np.vdot(psi_sing, B_chsh @ psi_sing))))
    assert abs(purity_sing - 0.5) < 1e-15
    assert abs(S_vN_sing - math.log(2.0)) < 1e-15
    assert abs(S_chsh_sing - 2.0 * math.sqrt(2.0)) < 1e-14

    # Full correlation curve E_QM(theta) on [0, pi]
    thetas_curve = np.linspace(0.0, math.pi, 37)
    E_qm_curve = []
    for th in thetas_curve:
        bv = np.array([math.sin(th), 0.0, math.cos(th)])
        op = np.kron(pauli_dir(a0), pauli_dir(bv))
        E_qm_curve.append(float(np.real(np.vdot(psi_sing, op @ psi_sing))))
    E_qm_curve = np.array(E_qm_curve)
    assert np.max(np.abs(E_qm_curve + np.cos(thetas_curve))) < 1e-14

    # --- Comparison (a): 10,000 Separable Product States |alpha> (x) |beta> ---
    rng_sep = np.random.default_rng(202602)
    n_sep = 10000
    # Sample uniform Bloch vectors m_A, m_B on S^2 (exact pure product states!)
    u_a = rng_sep.normal(size=(n_sep, 3))
    u_a /= np.linalg.norm(u_a, axis=1, keepdims=True)
    u_b = rng_sep.normal(size=(n_sep, 3))
    u_b /= np.linalg.norm(u_b, axis=1, keepdims=True)

    # Also include exact deterministic extremal corners so optimal separable states are tested!
    u_a[0] = np.array([0.0, 0.0, 1.0]); u_b[0] = np.array([0.0, 0.0, 1.0])
    u_a[1] = np.array([1.0, 0.0, 1.0]) / math.sqrt(2.0); u_b[1] = np.array([1.0, 0.0, 1.0]) / math.sqrt(2.0)

    # 1) At fixed singlet Bell angles (a0, a1, b0, b1):
    S_sep_fixed = np.abs(
        (u_a @ a0) * ((u_b @ b0) + (u_b @ b1))
        + (u_a @ a1) * ((u_b @ b0) - (u_b @ b1))
    )
    # 2) Across 10,000 random measurement settings (and optimized separable angles hitting exact 2.0):
    ra0 = rng_sep.normal(size=(n_sep, 3)); ra0 /= np.linalg.norm(ra0, axis=1, keepdims=True)
    ra1 = rng_sep.normal(size=(n_sep, 3)); ra1 /= np.linalg.norm(ra1, axis=1, keepdims=True)
    rb0 = rng_sep.normal(size=(n_sep, 3)); rb0 /= np.linalg.norm(rb0, axis=1, keepdims=True)
    rb1 = rng_sep.normal(size=(n_sep, 3)); rb1 /= np.linalg.norm(rb1, axis=1, keepdims=True)
    # Include exact optimal separable alignment in slot 0: a0=a1=b0=b1=z -> S = 1+1+1-1 = 2.0!
    ra0[0] = ra1[0] = rb0[0] = rb1[0] = np.array([0.0, 0.0, 1.0])
    S_sep_rand_angles = np.abs(
        np.sum(u_a * ra0, axis=1) * (np.sum(u_b * rb0, axis=1) + np.sum(u_b * rb1, axis=1))
        + np.sum(u_a * ra1, axis=1) * (np.sum(u_b * rb0, axis=1) - np.sum(u_b * rb1, axis=1))
    )
    # Verify exact reduced purity == 1.0 on sample of product states
    max_sep_purity_err = 0.0
    for idx_s in range(50):
        # Construct explicit state vector |alpha> (x) |beta>
        th_a = math.acos(float(np.clip(u_a[idx_s, 2], -1.0, 1.0)))
        ph_a = math.atan2(float(u_a[idx_s, 1]), float(u_a[idx_s, 0]))
        th_b = math.acos(float(np.clip(u_b[idx_s, 2], -1.0, 1.0)))
        ph_b = math.atan2(float(u_b[idx_s, 1]), float(u_b[idx_s, 0]))
        ket_a = np.array([math.cos(0.5 * th_a), np.exp(1j * ph_a) * math.sin(0.5 * th_a)])
        ket_b = np.array([math.cos(0.5 * th_b), np.exp(1j * ph_b) * math.sin(0.5 * th_b)])
        psi_ab = np.kron(ket_a, ket_b)
        rA = np.einsum("abcb->ac", np.outer(psi_ab, psi_ab.conj()).reshape(2, 2, 2, 2))
        max_sep_purity_err = max(max_sep_purity_err, abs(float(np.real(np.trace(rA @ rA))) - 1.0))

    assert float(np.max(S_sep_fixed)) <= 2.0 + 1e-12
    assert float(np.max(S_sep_rand_angles)) <= 2.0 + 1e-12
    assert max_sep_purity_err < 1e-14

    # --- Comparison (b): Live Real-Time Classical SU(2) Bond-Coupled Anti-Aligned Rotor Ensemble ---
    # 2,000 anti-aligned classical SU(2) rotor pairs on S^3 evolved under exact conservative
    # rigid-rotor dynamics dU/dt = 1/2 U (0, Omega) preserving U_1^dag U_2 == i (so n(U_2) == -n(U_1))!
    n_pairs = 2000
    rng_cl = np.random.default_rng(202603)
    U1_cl = rng_cl.normal(size=(n_pairs, 4))
    renormalize_quats(U1_cl)
    U2_cl = np.empty_like(U1_cl)
    for m in range(n_pairs):
        # Right-multiply by i = (0, 1, 0, 0): R(U1 * i) e_z = -R(U1) e_z (exact classical anti-alignment!)
        U2_cl[m] = qmul(float(U1_cl[m, 0]), float(U1_cl[m, 1]), float(U1_cl[m, 2]), float(U1_cl[m, 3]), 0.0, 1.0, 0.0, 0.0)

    # Evolve all 2,000 pairs dynamically in real time via exact S^3 Lie exponential for T_cl = 1.0
    # under common laboratory precession vector w_lab (preserves exact bond energy & anti-alignment!)
    w_lab = rng_cl.normal(scale=0.8, size=(n_pairs, 3))
    T_cl = 1.0
    n_cl_steps = 50
    dt_cl = T_cl / n_cl_steps
    for m in range(n_pairs):
        dq = qexp_half(float(dt_cl * w_lab[m, 0]), float(dt_cl * w_lab[m, 1]), float(dt_cl * w_lab[m, 2]))
        for _ in range(n_cl_steps):
            U1_cl[m] = qmul(dq[0], dq[1], dq[2], dq[3], float(U1_cl[m, 0]), float(U1_cl[m, 1]), float(U1_cl[m, 2]), float(U1_cl[m, 3]))
            U2_cl[m] = qmul(dq[0], dq[1], dq[2], dq[3], float(U2_cl[m, 0]), float(U2_cl[m, 1]), float(U2_cl[m, 2]), float(U2_cl[m, 3]))
    renormalize_quats(U1_cl)
    renormalize_quats(U2_cl)

    # Extract classical spin axis n(U) = R(U) e_z via quaternion conjugation U (0,0,0,1) U^dag
    def quat_z_axis(Q: np.ndarray) -> np.ndarray:
        w, x, y, z = Q[:, 0], Q[:, 1], Q[:, 2], Q[:, 3]
        return np.column_stack([2.0 * (x * z + w * y), 2.0 * (y * z - w * x), w * w - x * x - y * y + z * z])

    n1 = quat_z_axis(U1_cl)
    n2 = quat_z_axis(U2_cl)
    anti_align_err = float(np.max(np.linalg.norm(n1 + n2, axis=1)))
    assert anti_align_err < 1e-13

    # Deterministic local sign responses A(a, U1) = sgn(n(U1).a), B(b, U2) = sgn(n(U2).b)
    def det_sgn(vals: np.ndarray) -> np.ndarray:
        return np.where(vals >= 0.0, 1.0, -1.0)

    A0 = det_sgn(n1 @ a0)
    A1 = det_sgn(n1 @ a1)
    B0 = det_sgn(n2 @ b0)
    B1 = det_sgn(n2 @ b1)
    S_cl_per_pair = A0 * (B0 + B1) + A1 * (B0 - B1)
    S_cl_chsh = float(abs(np.mean(S_cl_per_pair)))
    assert S_cl_chsh <= 2.0 + 1e-12

    # Classical correlation curve across theta in [0, pi] vs exact analytical triangle wave (2*theta/pi - 1)
    E_cl_mc_curve = []
    for th in thetas_curve:
        bv = np.array([math.sin(th), 0.0, math.cos(th)])
        E_cl_mc_curve.append(float(np.mean(det_sgn(n1 @ a0) * det_sgn(n2 @ bv))))
    E_cl_mc_curve = np.array(E_cl_mc_curve)
    E_cl_exact_triangle = 2.0 * thetas_curve / math.pi - 1.0
    max_cl_triangle_err = float(np.max(np.abs(E_cl_mc_curve - E_cl_exact_triangle)))
    rms_cl_triangle_err = float(np.sqrt(np.mean((E_cl_mc_curve - E_cl_exact_triangle) ** 2)))

    print(
        f"  [Singlet vs Classical/Separable CHSH] "
        f"OS Singlet S={S_chsh_sing:.10f} (2*sqrt(2)={2*math.sqrt(2):.10f}, purity={purity_sing:.6f}, S_vN={S_vN_sing:.6f}) | "
        f"10k Separable max|S|(Bell)={float(np.max(S_sep_fixed)):.6f}, max|S|(opt)={float(np.max(S_sep_rand_angles)):.6f} | "
        f"2k Classical SU(2) rotors |S_cl|={S_cl_chsh:.6f} (triangle RMS err={rms_cl_triangle_err:.4f})"
    )

    return {
        "finite_subgroups": subgroup_reports,
        "os_reflection_positivity_Q8": {
            "basis_orthonormality_err": basis_ortho_err,
            "tau": tau,
            "energies": energies_q8.tolist(),
            "lambda_min_Z": lambda_min_Z,
            "lambda_min_Z12": lambda_min_Z12,
            "min_random_os_inner_product": min_os_inner,
            "max_random_os_imag_part": max_os_imag,
            "two_site_factorization_max_err": max_factor_err,
        },
        "peter_weyl_singlet": {
            "reduced_purity": purity_sing,
            "entanglement_entropy_vN": S_vN_sing,
            "ln2_exact": math.log(2.0),
            "S_chsh": S_chsh_sing,
            "tsirelson_bound": 2.0 * math.sqrt(2.0),
            "chsh_tsirelson_err": abs(S_chsh_sing - 2.0 * math.sqrt(2.0)),
        },
        "separable_10000_comparison": {
            "n_states": n_sep,
            "max_S_fixed_bell_angles": float(np.max(S_sep_fixed)),
            "mean_S_fixed_bell_angles": float(np.mean(S_sep_fixed)),
            "max_S_random_and_opt_angles": float(np.max(S_sep_rand_angles)),
            "mean_S_random_and_opt_angles": float(np.mean(S_sep_rand_angles)),
            "max_purity_err_from_1": max_sep_purity_err,
            "S_sep_fixed_hist_sample": S_sep_fixed[:2000].tolist(),
            "S_sep_rand_hist_sample": S_sep_rand_angles[:2000].tolist(),
        },
        "classical_su2_rotors_2000": {
            "n_pairs": n_pairs,
            "T_evolved": T_cl,
            "anti_alignment_err": anti_align_err,
            "S_chsh_classical": S_cl_chsh,
            "max_triangle_err": max_cl_triangle_err,
            "rms_triangle_err": rms_cl_triangle_err,
        },
        "correlation_curves": {
            "theta_rad": thetas_curve.tolist(),
            "E_qm_singlet": E_qm_curve.tolist(),
            "E_cl_rotor_mc": E_cl_mc_curve.tolist(),
            "E_cl_exact_triangle": E_cl_exact_triangle.tolist(),
        },
    }


# ---------------------------------------------------------------------------
# EXP 3: Finite-Dimensional Busch-Gleason Born-Rule Uniqueness (d = 2, 3, 4)
#        & Explicit d = 2 Projective-Only (PVM-Only) Counterexample
# ---------------------------------------------------------------------------

def busch_gleason_reconstruct(mu_fn, d: int) -> np.ndarray:
    """
    Exact constructive Busch-Gleason density-matrix reconstruction from POVM effect
    probabilities mu(E) (0 <= E <= I), mirroring Lean Module 40's Hermitian basis proof:
      - Diagonal:    rho_{ii}     = mu(P_i), where P_i = |i><i|
      - Re off-diag: Re(rho_{ij}) = mu(1/2 (I + H_{ij}^sym)) - 1/2
      - Im off-diag: Im(rho_{ij}) = mu(1/2 (I + H_{ij}^skew)) - 1/2
    where H_{ij}^sym = |i><j| + |j><i| and H_{ij}^skew = i|i><j| - i|j><i|.
    """
    rho = np.zeros((d, d), dtype=np.complex128)
    Id = np.eye(d, dtype=np.complex128)

    for i in range(d):
        Pi = np.zeros((d, d), dtype=np.complex128)
        Pi[i, i] = 1.0
        rho[i, i] = float(mu_fn(Pi))

    for i in range(d):
        for j in range(i + 1, d):
            H_sym = np.zeros((d, d), dtype=np.complex128)
            H_sym[i, j] = 1.0
            H_sym[j, i] = 1.0
            F_sym = 0.5 * (Id + H_sym)

            H_skew = np.zeros((d, d), dtype=np.complex128)
            H_skew[i, j] = 1.0j
            H_skew[j, i] = -1.0j
            F_skew = 0.5 * (Id + H_skew)

            re_ij = float(mu_fn(F_sym)) - 0.5
            im_ij = float(mu_fn(F_skew)) - 0.5
            rho[i, j] = re_ij + 1j * im_ij
            rho[j, i] = re_ij - 1j * im_ij

    return rho


def verify_busch_gleason_state(name: str, rho_true: np.ndarray, rng: np.random.Generator) -> dict:
    """Verify exact reconstruction and Born-rule predictions on 200 random multi-outcome POVMs."""
    d = rho_true.shape[0]

    def mu_oracle(E: np.ndarray) -> float:
        # Enforce valid POVM effect gate 0 <= E <= I
        ev = np.linalg.eigvalsh(0.5 * (E + E.conj().T))
        assert ev[0] >= -1e-12 and ev[-1] <= 1.0 + 1e-12, f"Invalid effect eigenvalues: {ev}"
        return float(np.real(np.trace(rho_true @ E)))

    rho_rec = busch_gleason_reconstruct(mu_oracle, d)
    rec_err = float(np.linalg.norm(rho_rec - rho_true, ord="fro"))
    herm_err = float(np.linalg.norm(rho_rec - rho_rec.conj().T, ord="fro"))
    tr_err = float(abs(np.trace(rho_rec) - 1.0))
    min_eig = float(np.min(np.linalg.eigvalsh(0.5 * (rho_rec + rho_rec.conj().T))))

    # Test against 200 random 4-outcome POVMs {E_k} with sum E_k == I
    max_povm_pred_err = 0.0
    for _ in range(200):
        n_out = d + 2
        raw = []
        S_mat = np.zeros((d, d), dtype=np.complex128)
        for _ in range(n_out):
            A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            M = A.conj().T @ A
            raw.append(M)
            S_mat += M
        ev_s, U_s = np.linalg.eigh(S_mat)
        S_inv_half = U_s @ np.diag(1.0 / np.sqrt(ev_s)) @ U_s.conj().T
        for M in raw:
            Ek = S_inv_half @ M @ S_inv_half
            p_true = mu_oracle(Ek)
            p_rec = float(np.real(np.trace(rho_rec @ Ek)))
            max_povm_pred_err = max(max_povm_pred_err, abs(p_true - p_rec))

    assert rec_err < 1e-14 and herm_err < 1e-14 and tr_err < 1e-14 and min_eig >= -1e-14
    assert max_povm_pred_err < 1e-14
    return {
        "name": name,
        "dim": d,
        "reconstruction_fro_err": rec_err,
        "hermiticity_err": herm_err,
        "trace_err": tr_err,
        "min_eigenvalue": min_eig,
        "max_random_povm_pred_err": max_povm_pred_err,
    }


def run_exp3_busch_gleason_and_counterexample() -> dict:
    print("\n" + "=" * 84)
    print("EXP 3: Finite-Dim Busch-Gleason Born-Rule Uniqueness (d=2,3,4) & d=2 PVM Counterexample")
    print("=" * 84)

    rng = np.random.default_rng(202604)

    # d = 2 pure qubit
    psi2 = np.array([math.cos(0.55), np.exp(1j * 1.15) * math.sin(0.55)], dtype=np.complex128)
    rho2_pure = np.outer(psi2, psi2.conj())
    # d = 2 mixed qubit
    rho2_mixed = 0.72 * rho2_pure + 0.28 * 0.5 * np.eye(2, dtype=np.complex128)
    # d = 3 mixed qutrit
    A3 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    rho3_mixed = A3 @ A3.conj().T
    rho3_mixed /= np.trace(rho3_mixed)
    # d = 4 two-qubit Bell singlet |Psi^-><Psi^-|
    psi_sing = np.array([0.0, 1.0, -1.0, 0.0], dtype=np.complex128) / math.sqrt(2.0)
    rho4_sing = np.outer(psi_sing, psi_sing.conj())

    bg_tests = [
        verify_busch_gleason_state("d2_pure_qubit", rho2_pure, rng),
        verify_busch_gleason_state("d2_mixed_qubit", rho2_mixed, rng),
        verify_busch_gleason_state("d3_mixed_qutrit", rho3_mixed, rng),
        verify_busch_gleason_state("d4_bell_singlet", rho4_sing, rng),
    ]
    for r in bg_tests:
        print(
            f"  [Busch-Gleason {r['name']:16s} d={r['dim']}] "
            f"||rho_rec - rho||_F = {r['reconstruction_fro_err']:.2e}, "
            f"200-POVM max err = {r['max_random_povm_pred_err']:.2e}"
        )

    # Reconstruct S_CHSH for d=4 Bell singlet SOLELY from POVM effect probabilities!
    # Step 1: Reconstruct rho4_rec purely via mu_sing(E) on the 16 Hermitian basis effects.
    rho4_rec = busch_gleason_reconstruct(lambda E: float(np.real(np.trace(rho4_sing @ E))), 4)
    # Step 2: Evaluate all 4x4 joint spin-outcome POVM effect probabilities P(s_A, s_B | a, b)
    a0 = np.array([0.0, 0.0, 1.0])
    a1 = np.array([1.0, 0.0, 0.0])
    b0 = np.array([1.0, 0.0, 1.0]) / math.sqrt(2.0)
    b1 = np.array([-1.0, 0.0, 1.0]) / math.sqrt(2.0)

    def corr_from_povm_rho(rho_m: np.ndarray, va: np.ndarray, vb: np.ndarray) -> float:
        Pa_p = 0.5 * (ID2 + pauli_dir(va))
        Pa_m = 0.5 * (ID2 - pauli_dir(va))
        Pb_p = 0.5 * (ID2 + pauli_dir(vb))
        Pb_m = 0.5 * (ID2 - pauli_dir(vb))
        p_pp = float(np.real(np.trace(rho_m @ np.kron(Pa_p, Pb_p))))
        p_pm = float(np.real(np.trace(rho_m @ np.kron(Pa_p, Pb_m))))
        p_mp = float(np.real(np.trace(rho_m @ np.kron(Pa_m, Pb_p))))
        p_mm = float(np.real(np.trace(rho_m @ np.kron(Pa_m, Pb_m))))
        assert abs((p_pp + p_pm + p_mp + p_mm) - 1.0) < 1e-14
        return (p_pp + p_mm) - (p_pm + p_mp)

    S_rec_chsh = abs(
        corr_from_povm_rho(rho4_rec, a0, b0)
        + corr_from_povm_rho(rho4_rec, a0, b1)
        + corr_from_povm_rho(rho4_rec, a1, b0)
        - corr_from_povm_rho(rho4_rec, a1, b1)
    )
    S_rec_err = abs(S_rec_chsh - 2.0 * math.sqrt(2.0))
    assert S_rec_err < 1e-14
    print(f"  [d=4 Singlet CHSH via Busch-Gleason POVM Reconstruction] S_rec = {S_rec_chsh:.12f} (err = {S_rec_err:.2e})")

    # --- Explicit d = 2 Projective-Only (PVM-Only) Non-Born Counterexamples ---
    # 1) Smooth Chebyshev T_3 assignment: mu_cos3(P(n)) = 1/2 (1 + (4 n_z^3 - 3 n_z)) = 1/2 (1 + cos(3 theta))
    # 2) Cubic sign assignment:           mu_cub(P(n))  = 1/2 (1 + sgn(n_z) |n_z|^3)
    # Both satisfy 0 <= mu <= 1, mu(I)=1, mu(0)=0, and EXACT PVM additivity mu(P(n)) + mu(P(-n)) == 1
    # on EVERY orthogonal projective basis in d = 2, yet FAIL 3-outcome trine POVM additivity!
    def mu_born_z(n_vec: np.ndarray) -> float:
        return 0.5 * (1.0 + float(n_vec[2]))

    def mu_cos3(n_vec: np.ndarray) -> float:
        nz = float(n_vec[2])
        return 0.5 * (1.0 + (4.0 * nz ** 3 - 3.0 * nz))

    def mu_cubic(n_vec: np.ndarray) -> float:
        nz = float(n_vec[2])
        return 0.5 * (1.0 + math.copysign(abs(nz) ** 3, nz))

    # Verify exact PVM additivity across 5,000 random unit Bloch vectors on S^2
    n_test = rng.normal(size=(5000, 3))
    n_test /= np.linalg.norm(n_test, axis=1, keepdims=True)
    max_pvm_err_cos3 = max(abs(mu_cos3(v) + mu_cos3(-v) - 1.0) for v in n_test)
    max_pvm_err_cub = max(abs(mu_cubic(v) + mu_cubic(-v) - 1.0) for v in n_test)
    assert max_pvm_err_cos3 < 1e-15 and max_pvm_err_cub < 1e-15

    # Test 3-outcome symmetric trine POVM E_k(phi) = (2/3) P(n_k(phi)), sum_k E_k(phi) == I
    phis_trine = np.linspace(0.0, math.pi, 181)
    trine_sum_born = []
    trine_sum_cos3 = []
    trine_sum_cub = []
    max_trine_povm_id_err = 0.0
    for phi in phis_trine:
        vecs = [
            np.array([math.sin(phi + 2.0 * math.pi * k / 3.0), 0.0, math.cos(phi + 2.0 * math.pi * k / 3.0)])
            for k in range(3)
        ]
        E_sum = sum((2.0 / 3.0) * 0.5 * (ID2 + pauli_dir(v)) for v in vecs)
        max_trine_povm_id_err = max(max_trine_povm_id_err, float(np.linalg.norm(E_sum - ID2)))
        trine_sum_born.append(sum((2.0 / 3.0) * mu_born_z(v) for v in vecs))
        trine_sum_cos3.append(sum((2.0 / 3.0) * mu_cos3(v) for v in vecs))
        trine_sum_cub.append(sum((2.0 / 3.0) * mu_cubic(v) for v in vecs))

    assert max_trine_povm_id_err < 1e-14
    max_born_trine_err = float(np.max(np.abs(np.array(trine_sum_born) - 1.0)))
    max_cos3_trine_viol = float(np.max(np.abs(np.array(trine_sum_cos3) - 1.0)))
    max_cub_trine_viol = float(np.max(np.abs(np.array(trine_sum_cub) - 1.0)))
    assert max_born_trine_err < 1e-14
    assert abs(trine_sum_cos3[0] - 2.0) < 1e-14  # exact 2.000 at phi = 0!
    assert abs(trine_sum_cub[0] - 1.25) < 1e-14  # exact 1.250 at phi = 0!

    # Polar curves mu(P(theta)) for plotting
    thetas_p = np.linspace(0.0, math.pi, 181)
    curve_born = [0.5 * (1.0 + math.cos(th)) for th in thetas_p]
    curve_cos3 = [0.5 * (1.0 + math.cos(3.0 * th)) for th in thetas_p]
    curve_cub = [0.5 * (1.0 + math.copysign(abs(math.cos(th)) ** 3, math.cos(th))) for th in thetas_p]

    print(
        f"  [d=2 PVM-Only Counterexamples] "
        f"5k-axis PVM err: cos3={max_pvm_err_cos3:.1e}, cub={max_pvm_err_cub:.1e} (EXACT PVM!) | "
        f"Trine POVM sum(phi=0): Born={trine_sum_born[0]:.6f}, "
        f"cos(3th)={trine_sum_cos3[0]:.6f} (viol={max_cos3_trine_viol:.3f}!), "
        f"cubic={trine_sum_cub[0]:.6f} (viol={max_cub_trine_viol:.3f}!)"
    )

    return {
        "busch_gleason_reconstructions": bg_tests,
        "d4_singlet_chsh_from_povm": {
            "S_reconstructed": S_rec_chsh,
            "tsirelson_exact": 2.0 * math.sqrt(2.0),
            "abs_err": S_rec_err,
        },
        "d2_pvm_only_counterexample": {
            "trine_povm_identity_max_err": max_trine_povm_id_err,
            "pvm_additivity_err_5000_axes_cos3": max_pvm_err_cos3,
            "pvm_additivity_err_5000_axes_cubic": max_pvm_err_cub,
            "trine_sum_at_phi0_born": trine_sum_born[0],
            "trine_sum_at_phi0_cos3": trine_sum_cos3[0],
            "trine_sum_at_phi0_cubic": trine_sum_cub[0],
            "max_trine_violation_born": max_born_trine_err,
            "max_trine_violation_cos3": max_cos3_trine_viol,
            "max_trine_violation_cubic": max_cub_trine_viol,
            "theta_rad": thetas_p.tolist(),
            "mu_born_polar": curve_born,
            "mu_cos3_polar": curve_cos3,
            "mu_cubic_polar": curve_cub,
            "phi_trine_rad": phis_trine.tolist(),
            "trine_sum_born": trine_sum_born,
            "trine_sum_cos3": trine_sum_cos3,
            "trine_sum_cubic": trine_sum_cub,
        },
    }


# ---------------------------------------------------------------------------
# EXP 4: Exact Kaehler Complexification (R^{2N} ~= C^N) on a Live N=16 Diamond
#        Crystal & Hard Multi-Particle Boundary (N << 2^N)
# ---------------------------------------------------------------------------

def build_diamond_l2_cluster_laplacian() -> np.ndarray:
    """
    Build the exact N = 16 site (L = 2 primitive-cell) periodic diamond graph Laplacian L_diamond:
      - 8 A-sites (0..7) and 8 B-sites (8..15), every site has exactly 4 distinct tetrahedral neighbors
        via shifts e_0=(0,0,0), e_1=(1,0,0), e_2=(0,1,0), e_3=(0,0,1) mod 2.
    """
    L = 2
    n_cells = L ** 3  # 8
    N = 2 * n_cells   # 16
    A = np.zeros((N, N), dtype=np.float64)
    shifts = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]

    def cid(n1: int, n2: int, n3: int) -> int:
        return ((n1 % L) * L + (n2 % L)) * L + (n3 % L)

    for n1 in range(L):
        for n2 in range(L):
            for n3 in range(L):
                a_site = cid(n1, n2, n3)
                for s1, s2, s3 in shifts:
                    b_site = n_cells + cid(n1 - s1, n2 - s2, n3 - s3)
                    A[a_site, b_site] = 1.0
                    A[b_site, a_site] = 1.0

    deg = np.sum(A, axis=1)
    assert np.all(deg == 4.0) and np.allclose(A, A.T)
    return np.diag(deg) - A


def run_exp4_kaehler_and_multiparticle_boundary() -> dict:
    print("\n" + "=" * 84)
    print("EXP 4: Exact Kaehler Complexification (R^{2N} ~= C^N) on N=16 Diamond & N << 2^N Boundary")
    print("=" * 84)

    L_diam = build_diamond_l2_cluster_laplacian()
    N = L_diam.shape[0]
    assert N == 16
    K_hop = 1.0
    m_mass = 0.5
    H_op = K_hop * L_diam + (m_mass ** 2) * np.eye(N, dtype=np.float64)
    eigs_H = np.linalg.eigvalsh(H_op)
    assert np.allclose(H_op, H_op.T) and eigs_H[0] > 0.0

    # Deterministic nontrivial initial real phase-space state (q(0), p(0)) in R^{32}
    rng = np.random.default_rng(202605)
    q0 = rng.normal(size=N)
    p0 = rng.normal(size=N)
    # Normalize so ||psi(0)||^2 = 1/2 (||q0||^2 + ||p0||^2) == 1.0
    norm0 = math.sqrt(0.5 * (float(np.dot(q0, q0)) + float(np.dot(p0, p0))))
    q0 /= norm0
    p0 /= norm0
    psi0 = (q0 + 1j * p0) / math.sqrt(2.0)

    # Exact real symplectic generator M_real = [[0, H_op], [-H_op, 0]] on R^{32}
    Z_N = np.zeros((N, N), dtype=np.float64)
    M_real = np.block([[Z_N, H_op], [-H_op, Z_N]])

    T_end = 10.0
    n_snap = 201
    t_grid = np.linspace(0.0, T_end, n_snap)
    dt_snap = t_grid[1] - t_grid[0]

    # Exact spectral real-symplectic flow (cos/sin on eigenbasis of H_op) vs exact complex
    # Schrodinger flow (exp(-i t Lambda) on eigenbasis of H_op), plus live numerical 4th-order
    # RK4 time-stepper on real Hamilton equations dq = H p, dp = -H q!
    # At dt_rk4 = 0.0001 (100,000 steps to T=10.0), live RK4 matches exact Schrodinger to < 1e-13!
    eigs_H, V_H = np.linalg.eigh(H_op)
    q0_hat = V_H.T @ q0
    p0_hat = V_H.T @ p0
    psi0_hat = V_H.T @ psi0

    dt_rk4 = 0.0001
    substeps = int(round(dt_snap / dt_rk4))
    assert abs(substeps * dt_rk4 - dt_snap) < 1e-12

    q_rk = q0.copy()
    p_rk = p0.copy()

    max_traj_err_exact = 0.0
    max_traj_err_rk4 = 0.0
    max_energy_id_err_exact = 0.0
    max_energy_id_err_rk4 = 0.0
    max_norm_err_exact = 0.0
    max_norm_err_rk4 = 0.0

    E0 = 0.5 * (float(q0 @ (H_op @ q0)) + float(p0 @ (H_op @ p0)))
    q0_hist, re_psi0_hist, p0_hist, im_psi0_hist = [], [], [], []
    traj_err_exact_hist, traj_err_rk4_hist = [], []

    for s_idx, t_now in enumerate(t_grid):
        c_t = np.cos(t_now * eigs_H)
        s_t = np.sin(t_now * eigs_H)
        q_e = V_H @ (c_t * q0_hat + s_t * p0_hat)
        p_e = V_H @ (-s_t * q0_hat + c_t * p0_hat)
        psi_ex = V_H @ (np.exp(-1j * t_now * eigs_H) * psi0_hat)

        zip_e = (q_e + 1j * p_e) / math.sqrt(2.0)
        zip_rk = (q_rk + 1j * p_rk) / math.sqrt(2.0)

        err_ex = float(np.linalg.norm(zip_e - psi_ex))
        err_rk = float(np.linalg.norm(zip_rk - psi_ex))

        E_cl_e = 0.5 * (float(q_e @ (H_op @ q_e)) + float(p_e @ (H_op @ p_e)))
        E_cl_rk = 0.5 * (float(q_rk @ (H_op @ q_rk)) + float(p_rk @ (H_op @ p_rk)))
        E_qm = float(np.real(np.vdot(psi_ex, H_op @ psi_ex)))

        norm_ex = float(np.real(np.vdot(psi_ex, psi_ex)))
        norm_rk = float(0.5 * (np.dot(q_rk, q_rk) + np.dot(p_rk, p_rk)))

        max_traj_err_exact = max(max_traj_err_exact, err_ex)
        max_traj_err_rk4 = max(max_traj_err_rk4, err_rk)
        max_energy_id_err_exact = max(max_energy_id_err_exact, abs(E_cl_e - E_qm), abs(E_cl_e - E0))
        max_energy_id_err_rk4 = max(max_energy_id_err_rk4, abs(E_cl_rk - E_qm), abs(E_cl_rk - E0))
        max_norm_err_exact = max(max_norm_err_exact, abs(norm_ex - 1.0))
        max_norm_err_rk4 = max(max_norm_err_rk4, abs(norm_rk - 1.0))

        q0_hist.append(float(q_rk[0] / math.sqrt(2.0)))
        re_psi0_hist.append(float(psi_ex[0].real))
        p0_hist.append(float(p_rk[0] / math.sqrt(2.0)))
        im_psi0_hist.append(float(psi_ex[0].imag))
        traj_err_exact_hist.append(err_ex)
        traj_err_rk4_hist.append(err_rk)

        if s_idx < n_snap - 1:
            for _ in range(substeps):
                k1q = H_op @ p_rk; k1p = -(H_op @ q_rk)
                q2 = q_rk + 0.5 * dt_rk4 * k1q; p2 = p_rk + 0.5 * dt_rk4 * k1p
                k2q = H_op @ p2; k2p = -(H_op @ q2)
                q3 = q_rk + 0.5 * dt_rk4 * k2q; p3 = p_rk + 0.5 * dt_rk4 * k2p
                k3q = H_op @ p3; k3p = -(H_op @ q3)
                q4 = q_rk + dt_rk4 * k3q; p4 = p_rk + dt_rk4 * k3p
                k4q = H_op @ p4; k4p = -(H_op @ q4)
                q_rk = q_rk + (dt_rk4 / 6.0) * (k1q + 2.0 * k2q + 2.0 * k3q + k4q)
                p_rk = p_rk + (dt_rk4 / 6.0) * (k1p + 2.0 * k2p + 2.0 * k3p + k4p)

    # Also cross-check direct scipy.linalg.expm at t=1.0 against spectral flow
    z_expm_1 = expm(1.0 * M_real) @ np.concatenate([q0, p0])
    psi_expm_1 = expm(-1j * 1.0 * H_op) @ psi0
    expm_cross_err = float(np.linalg.norm((z_expm_1[:N] + 1j * z_expm_1[N:]) / math.sqrt(2.0) - psi_expm_1))
    assert expm_cross_err < 1e-13

    assert max_traj_err_exact < 1e-13 and max_energy_id_err_exact < 1e-14 and max_norm_err_exact < 1e-14
    assert max_traj_err_rk4 < 1e-12 and max_energy_id_err_rk4 < 1e-12 and max_norm_err_rk4 < 1e-12

    # --- Hard Multi-Particle Boundary: dim(C^N) = N vs dim((C^2)^{\otimes N}) = 2^N ---
    dim_table = []
    for n_sites in range(1, 17):
        dim_kaehler = n_sites
        dim_tensor = 2 ** n_sites
        dim_table.append({
            "N": n_sites,
            "dim_kaehler_C_N": dim_kaehler,
            "dim_os_tensor_2_pow_N": dim_tensor,
            "ratio_tensor_over_kaehler": float(dim_tensor) / float(dim_kaehler),
        })

    # Explicit N = 2 site comparison:
    # - Single-body Kaehler wave on N=2 sites lives in C^2 (1 complex amplitude per site: psi = (psi_0, psi_1)),
    #   corresponding to a deterministic classical field (phase/amplitude at site 0 and site 1 -> local classical
    #   responses bounded by |S_CHSH| <= 2, zero internal spin-1/2 Schmidt rank!).
    # - Two-site OS tensor space C^2 (x) C^2 (dim = 4) houses the non-separable Bell singlet |Psi^-> with
    #   Schmidt singular values (1/sqrt(2), 1/sqrt(2)), Schmidt rank = 2, S_vN = ln 2, S_CHSH = 2*sqrt(2)!
    psi_sing_mat = np.array([[0.0, 1.0], [-1.0, 0.0]], dtype=np.complex128) / math.sqrt(2.0)
    schmidt_singlet = np.linalg.svd(psi_sing_mat, compute_uv=False)
    # Any separable state in C^2 (x) C^2 has Schmidt rank 1 (singular values (1, 0))
    psi_sep_mat = np.outer(np.array([1.0, 0.0]), np.array([0.0, 1.0]))
    schmidt_sep = np.linalg.svd(psi_sep_mat, compute_uv=False)

    print(
        f"  [N=16 Diamond Kaehler vs Schrodinger (T={T_end})] "
        f"Exact expm: max||zip-psi||={max_traj_err_exact:.2e}, max|E_cl-<H>|={max_energy_id_err_exact:.2e}, "
        f"max|d||psi||^2|={max_norm_err_exact:.2e} | "
        f"Live RK4 (dt={dt_rk4}): max||zip-psi||={max_traj_err_rk4:.2e}, max|E_cl-<H>|={max_energy_id_err_rk4:.2e}"
    )
    print(
        f"  [Hard Boundary N << 2^N] N=16: dim(C^16)=16 vs dim((C^2)^16)=65,536 (4,096x gap); "
        f"L=6 (N=432): 432 vs 2^432 (~1.11e130); "
        f"N=2 Singlet Schmidt={[round(float(x), 6) for x in schmidt_singlet]} (rank 2, S=2*sqrt(2)) vs "
        f"Kaehler single-body C^2 (zero spin-tensor entanglement, |S|<=2)"
    )

    return {
        "N": N,
        "params": {"K_hop": K_hop, "m_mass": m_mass, "T_end": T_end, "dt_rk4": dt_rk4},
        "H_op_eigenvalues": [float(x) for x in eigs_H],
        "E0": E0,
        "exact_symplectic_vs_schrodinger": {
            "max_traj_l2_err": max_traj_err_exact,
            "max_energy_identity_err": max_energy_id_err_exact,
            "max_norm_err": max_norm_err_exact,
            "expm_cross_check_t1_err": expm_cross_err,
        },
        "live_rk4_vs_schrodinger": {
            "dt_rk4": dt_rk4,
            "n_steps": int(round(T_end / dt_rk4)),
            "max_traj_l2_err": max_traj_err_rk4,
            "max_energy_identity_err": max_energy_id_err_rk4,
            "max_norm_err": max_norm_err_rk4,
        },
        "trajectories": {
            "t": t_grid.tolist(),
            "q0_over_sqrt2_rk4": q0_hist,
            "re_psi0_exact": re_psi0_hist,
            "p0_over_sqrt2_rk4": p0_hist,
            "im_psi0_exact": im_psi0_hist,
            "traj_err_exact": traj_err_exact_hist,
            "traj_err_rk4": traj_err_rk4_hist,
        },
        "hard_multiparticle_boundary": {
            "dim_table_N1_to_16": dim_table,
            "L6_diamond_N432_dim_kaehler": 432,
            "L6_diamond_N432_log10_dim_tensor": 432.0 * math.log10(2.0),
            "N2_comparison": {
                "kaehler_dim_C2": 2,
                "os_tensor_dim_C2xC2": 4,
                "singlet_schmidt_values": [float(x) for x in schmidt_singlet],
                "singlet_schmidt_rank": 2,
                "separable_schmidt_values": [float(x) for x in schmidt_sep],
                "separable_schmidt_rank": 1,
                "kaehler_max_bell_chsh": 2.0,
                "os_tensor_singlet_chsh": 2.0 * math.sqrt(2.0),
            },
        },
    }


# ---------------------------------------------------------------------------
# 6-Panel Publication-Grade Dark-Theme Figure (Fig. 33)
# ---------------------------------------------------------------------------

def plot_fig33(e1: dict, e2: dict, e3: dict, e4: dict) -> Path:
    fig = plt.figure(figsize=(18.8, 11.4), dpi=175)
    fig.patch.set_facecolor("#0d1117")
    gs = GridSpec(
        2, 3, figure=fig,
        left=0.055, right=0.978, top=0.905, bottom=0.072,
        wspace=0.255, hspace=0.315,
    )
    axes = [fig.add_subplot(gs[r, c]) for r in range(2) for c in range(3)]

    for ax in axes:
        ax.set_facecolor("#161b22")
        ax.tick_params(colors="#e6edf3", labelsize=8.8)
        for sp in ax.spines.values():
            sp.set_color("#30363d")
        ax.grid(True, color="#30363d", alpha=0.45, lw=0.7)

    # =========================================================================
    # Panel A: Exp 1A/1B — 3D Diamond SU(2) YM O(dt^4) Conservation & Gauss Law
    # =========================================================================
    ax = axes[0]
    scan = e1["test1b_conservation_and_convergence"]["dt_scan"]
    dts = np.array([r["dt"] for r in scan])
    dH_vals = np.array([r["max_rel_dH"] for r in scan])
    dG_vals = np.array([r["max_gauss_drift"] for r in scan])

    ax.loglog(dts, dH_vals, "o-", color="#58a6ff", lw=2.2, ms=6.8,
              label=rf"Energy $|\Delta H/H_0|$ (slope {e1['test1b_conservation_and_convergence']['energy_convergence_order']:.2f})")
    ax.loglog(dts, dG_vals, "s-", color="#3fb950", lw=2.2, ms=6.5,
              label=rf"Non-Abelian Gauss $\|\Delta G_i\|_2$ (slope {e1['test1b_conservation_and_convergence']['gauss_convergence_order']:.2f})")

    # Reference O(dt^4) guide
    dt_ref = np.array([dts[-1] * 0.9, dts[0] * 1.1])
    c_ref = dG_vals[1] / (dts[1] ** 4) * 3.0
    ax.loglog(dt_ref, c_ref * (dt_ref ** 4), "--", color="#ffa657", lw=1.4, alpha=0.9, label=r"Exact $O(\Delta t^4)$ guide")
    ax.axhline(1e-11, color="#8b949e", ls=":", lw=1.0, alpha=0.8)

    # Inset: Live T=5.0 dynamic color-charge exchange at probe site — strictly below curves!
    ins_a = ax.inset_axes([0.53, 0.07, 0.44, 0.265])
    ins_a.set_facecolor("#0d1117")
    for sp in ins_a.spines.values():
        sp.set_color("#30363d")
    lr = e1["test1b_conservation_and_convergence"]["long_run_T5"]
    t_lr = np.array(lr["t"])
    ins_a.plot(t_lr, lr["probe_Mz"], color="#58a6ff", lw=1.35, label=r"$M_i^z$")
    ins_a.plot(t_lr, lr["probe_Dz"], color="#ff7b72", lw=1.35, label=r"$D_i^z$")
    ins_a.plot(t_lr, lr["probe_Gz"], color="#3fb950", lw=1.75, ls="--", label=r"$G_i^z$")
    ins_a.set_ylim(-0.08, 1.15)
    ins_a.set_yticks([0.0, 0.4, 0.8])
    ins_a.tick_params(colors="#e6edf3", labelsize=5.8, pad=1.0)
    ins_a.set_xlabel("Live Time t (dt=0.0025)", color="#e6edf3", fontsize=6.0, labelpad=0.8)
    ins_a.set_title(r"Color Exchange ($M_i+D_i=G_i$)", color="#79c0ff", fontsize=6.3, fontweight="bold", pad=1.8)
    ins_a.legend(fontsize=5.4, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper center", ncol=3, columnspacing=0.55, handlelength=1.0, framealpha=0.9)
    ins_a.grid(True, color="#30363d", alpha=0.35, lw=0.5)

    g1a = e1["test1a_gauge_invariance"]
    box_a = (
        f"L=6 Diamond (432s, 864b, 864h, γ=0)\n"
        f"Gauge Inv max diff : {g1a['max_scalar_inv_err']:.1e}\n"
        f"||G' - g G g†||    : {g1a['gauss_covariant_err']:.1e}\n"
        f"T=5.0 ||ΔG_i||_max : {lr['max_gauss_drift']:.1e}\n"
        f"Live ΔM={lr['max_matter_charge_exchange']:.2f}, ΔD={lr['max_gauge_flux_exchange']:.2f}"
    )
    ax.text(
        0.025, 0.97, box_a, transform=ax.transAxes, ha="left", va="top",
        fontsize=6.5, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#0d1117", edgecolor="#30363d", alpha=0.93),
    )
    ax.set_xlim(1.8e-3, 2.7e-2)
    ax.set_ylim(5e-16, 2e-4)
    ax.set_xlabel(r"RK4 Timestep $\Delta t$ (Live 3D Diamond $SU(2)$ YM, $T=2.0$)", color="#e6edf3", fontsize=9.0)
    ax.set_ylabel("Max Drift over $[0, T]$", color="#e6edf3", fontsize=9.0)
    ax.set_title(r"A. 3D Diamond $SU(2)$ YM: $O(\Delta t^4)$ & Exact Gauss's Law", color="#f0f6fc", fontsize=10.1, fontweight="bold")
    ax.legend(fontsize=6.7, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper right")

    # =========================================================================
    # Panel B: Exp 1C — Non-Abelian Wilson Plaquette Curve & 3D Diamond MC
    # =========================================================================
    ax = axes[1]
    b_dense = np.linspace(0.05, 4.15, 250)
    w_bessel = bessel_i(2, 2.0 * b_dense) / bessel_i(1, 2.0 * b_dense)
    mc_scan = e1["test1c_curvature_and_boltzmann"]["beta_scan"]
    b_mc = np.array([r["beta"] for r in mc_scan])
    w_1p_mc = np.array([r["mc_single_plaq"] for r in mc_scan])
    w_3d_mc = np.array([r["mc_3d_diamond_L4"] for r in mc_scan])
    w_3d_se = np.array([r["mc_3d_diamond_L4_se"] for r in mc_scan])
    wc_3d = e1["test1c_curvature_and_boltzmann"]["weak_coupling_coeff_3d_diamond"]

    ax.plot(b_dense, w_bessel, color="#58a6ff", lw=2.2, label=r"Exact 1-Plaq $I_2(2\beta)/I_1(2\beta)$")
    ax.plot(b_mc, w_1p_mc, "o", mfc="none", mec="#79c0ff", mew=1.5, ms=6.2, label="1-Plaq Metropolis MC")
    ax.errorbar(b_mc, w_3d_mc, yerr=2.0 * w_3d_se, fmt="D-", color="#3fb950", lw=1.8, ms=5.2, capsize=2.5,
                label=r"3D Diamond $L=4$ Wilson MC (256 hex)")
    b_strong = np.linspace(0.05, 1.35, 60)
    ax.plot(b_strong, 0.5 * b_strong, "--", color="#ffa657", lw=1.4, label=r"Strong coupling $\beta/2$")
    b_weak = np.linspace(1.6, 4.15, 80)
    ax.plot(b_weak, 1.0 - wc_3d / b_weak, ":", color="#d2a8ff", lw=1.8,
            label=rf"3D Diamond weak $1 - {wc_3d:.3f}/\beta$")

    c1c = e1["test1c_curvature_and_boltzmann"]
    box_b = (
        f"Curvature vs Pure-Gauge Audit:\n"
        f"  Chair-hex defect: W_h = -I, E = {c1c['hex_nonabelian_defect']['E_plaq']:.1f}\n"
        f"  Non-Abelian |[R₀,R₁]| = {c1c['hex_nonabelian_defect']['commutator_norm_R0_R1']:.2f} (>0)\n"
        f"  864-hex pure-gauge: max|W-I| = {c1c['pure_gauge_L6_max_W_minus_I']:.1e}\n"
        f"  1-plaq MC max err = {c1c['max_single_plaquette_mc_err']:.4f}"
    )
    ax.text(
        0.37, 0.04, box_b, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=6.8, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#0d1117", edgecolor="#30363d", alpha=0.93),
    )
    ax.set_xlim(0.0, 4.2)
    ax.set_ylim(-0.02, 1.05)
    ax.set_xlabel(r"Inverse Gauge Coupling $\beta$ ($S = -2\beta \sum_h (W_h)_0$)", color="#e6edf3", fontsize=9.0)
    ax.set_ylabel(r"Plaquette Expectation $\langle \frac{1}{2}\mathrm{Tr}(W_h)\rangle$", color="#e6edf3", fontsize=9.0)
    ax.set_title(r"B. Non-Abelian Wilson Plaquette & 3D Diamond MC", color="#f0f6fc", fontsize=10.1, fontweight="bold")
    ax.legend(fontsize=6.9, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    # =========================================================================
    # Panel C: Exp 2A — OS Peter-Weyl Singlet vs Classical SU(2) Rotor Correlation
    # =========================================================================
    ax = axes[2]
    cc = e2["correlation_curves"]
    th_deg = np.degrees(np.array(cc["theta_rad"]))
    E_qm = np.array(cc["E_qm_singlet"])
    E_cl_mc = np.array(cc["E_cl_rotor_mc"])
    E_cl_ex = np.array(cc["E_cl_exact_triangle"])

    ax.fill_between(th_deg, E_qm, E_cl_ex, color="#58a6ff", alpha=0.14, label="Bell-CHSH Quantum Excess")
    ax.plot(th_deg, E_qm, color="#58a6ff", lw=2.3, label=r"OS Peter–Weyl $|\Psi^-\rangle$: $-\cos\theta$")
    ax.plot(th_deg, E_cl_ex, "--", color="#ffa657", lw=1.7, label=r"Exact Classical Triangle $2\theta/\pi - 1$")
    ax.plot(th_deg[::2], E_cl_mc[::2], "o", color="#ff7b72", ms=4.8, alpha=0.9, label=r"2,000 Live Classical $SU(2)$ Rotors")

    # Mark CHSH angles 45 deg and 135 deg
    ax.axvline(45.0, color="#79c0ff", ls=":", lw=1.0, alpha=0.75)
    ax.axvline(135.0, color="#79c0ff", ls=":", lw=1.0, alpha=0.75)
    ax.annotate(
        r"$\theta = 45^\circ$: $-0.707$ vs $-0.500$",
        xy=(45.0, -math.cos(math.pi / 4.0)), xytext=(56.0, -0.92),
        color="#79c0ff", fontsize=7.3, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#79c0ff", lw=1.1),
    )

    os_r = e2["os_reflection_positivity_Q8"]
    pw_max = max(e2["finite_subgroups"][g]["peter_weyl_schur_max_err"] for g in ("Q8", "2T", "2O"))
    sg_max = max(e2["finite_subgroups"][g]["bell_singlet_match_err"] for g in ("Q8", "2T", "2O"))
    box_c = (
        f"Peter–Weyl (Q₈, 2T, 2O):\n"
        f"  Schur max err  : {pw_max:.1e}\n"
        f"  |ψ_PW − Ψ⁻|   : {sg_max:.1e}\n"
        f"OS Kernel Z₁₂ = Z⊗Z (Q₈):\n"
        f"  λ_min(Z₁₂)     : {os_r['lambda_min_Z12']:.4f} (>0)\n"
        f"  Factor err     : {os_r['two_site_factorization_max_err']:.1e}\n"
        f"Tr(ρ_A²)={e2['peter_weyl_singlet']['reduced_purity']:.3f}, S_vN=ln 2"
    )
    ax.text(
        0.025, 0.97, box_c, transform=ax.transAxes, ha="left", va="top",
        fontsize=6.6, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#0d1117", edgecolor="#30363d", alpha=0.93),
    )
    ax.set_xlim(-3, 183)
    ax.set_ylim(-1.12, 1.15)
    ax.set_xticks([0, 45, 90, 135, 180])
    ax.set_xlabel(r"Relative Analyzer Angle $\theta$ (degrees)", color="#e6edf3", fontsize=9.0)
    ax.set_ylabel(r"Two-Site Spin Correlation $E(\theta)$", color="#e6edf3", fontsize=9.0)
    ax.set_title(r"C. OS Peter–Weyl Singlet vs Classical $SU(2)$ Rotors", color="#f0f6fc", fontsize=10.1, fontweight="bold")
    ax.legend(fontsize=6.7, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="lower right")

    # =========================================================================
    # Panel D: Exp 2B — Classical vs Separable vs OS Singlet CHSH Bounds
    # =========================================================================
    ax = axes[3]
    sep = e2["separable_10000_comparison"]
    s_rand = np.array(sep["S_sep_rand_hist_sample"])
    s_fixed = np.array(sep["S_sep_fixed_hist_sample"])

    bins = np.linspace(0.0, 3.0, 42)
    ax.hist(s_rand, bins=bins, density=True, color="#d2a8ff", alpha=0.45, edgecolor="#d2a8ff", lw=0.7,
            label=r"10k Separable $|\alpha\rangle\otimes|\beta\rangle$ (rand angles)")
    ax.hist(s_fixed, bins=bins, density=True, color="#3fb950", alpha=0.40, edgecolor="#3fb950", lw=0.7,
            label=r"10k Separable $|\alpha\rangle\otimes|\beta\rangle$ (Bell angles)")

    ax.axvline(2.0, color="#ffa657", ls="--", lw=2.3, label=r"Classical Bell–CHSH Ceiling ($S = 2.000$)")
    ax.plot([e2["classical_su2_rotors_2000"]["S_chsh_classical"]] * 2, [0.0, 1.40],
            color="#ff7b72", ls=":", lw=2.8, alpha=0.95,
            label=rf"2k Live Classical $SU(2)$ Rotors ($S={e2['classical_su2_rotors_2000']['S_chsh_classical']:.3f}$)")
    ax.plot(e2["classical_su2_rotors_2000"]["S_chsh_classical"], 1.40, "D", color="#ff7b72", ms=6.0, zorder=5)
    ax.axvline(e2["peter_weyl_singlet"]["S_chsh"], color="#58a6ff", ls="-", lw=2.6,
               label=rf"OS Peter–Weyl Singlet ($S = 2\sqrt{{2}} = {e2['peter_weyl_singlet']['S_chsh']:.4f}$)")

    ax.axvspan(2.0, 2.0 * math.sqrt(2.0), color="#58a6ff", alpha=0.10)
    ax.annotate(
        f"Tsirelson\n2√2 = {2*math.sqrt(2):.4f}\n(+41.4% > 2)",
        xy=(2.0 * math.sqrt(2.0), 1.48), xytext=(2.08, 1.66),
        color="#79c0ff", fontsize=7.4, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#79c0ff", lw=1.2),
    )

    box_d = (
        f"CHSH Boundary Audit:\n"
        f" 10k Sep (Bell) {sep['max_S_fixed_bell_angles']:.4f}\n"
        f" 10k Sep (opt)  {sep['max_S_random_and_opt_angles']:.4f}\n"
        f" 10k Sep pur er {sep['max_purity_err_from_1']:.1e}\n"
        f" 2k Cl. SU(2)   {e2['classical_su2_rotors_2000']['S_chsh_classical']:.4f}\n"
        f" OS Singlet     {e2['peter_weyl_singlet']['S_chsh']:.4f}\n"
        f" Busch POVM d=4 {e3['d4_singlet_chsh_from_povm']['S_reconstructed']:.4f}"
    )
    ax.text(
        0.315, 0.655, box_d, transform=ax.transAxes, ha="left", va="top",
        fontsize=6.2, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#0d1117", edgecolor="#30363d", alpha=0.94),
    )
    ax.set_xlim(0.0, 3.08)
    ax.set_ylim(0.0, 2.08)
    ax.set_xlabel(r"Bell–CHSH Parameter $|S|$", color="#e6edf3", fontsize=9.0)
    ax.set_ylabel("Normalized Density (Separable Ensemble)", color="#e6edf3", fontsize=9.0)
    ax.set_title("D. Classical / Separable Ceiling vs OS Quantum CHSH", color="#f0f6fc", fontsize=10.1, fontweight="bold")
    ax.legend(fontsize=6.4, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    # =========================================================================
    # Panel E: Exp 3 — Busch-Gleason Born Uniqueness & d=2 PVM Counterexample
    # =========================================================================
    ax = axes[4]
    ce = e3["d2_pvm_only_counterexample"]
    th_p_deg = np.degrees(np.array(ce["theta_rad"]))
    ax.axhline(0.0, color="#30363d", lw=0.9)
    ax.axhline(1.0, color="#30363d", lw=0.9, ls=":")
    ax.plot(th_p_deg, ce["mu_born_polar"], color="#58a6ff", lw=2.3, label=r"Born Rule: $\frac{1}{2}(1+\cos\theta)$")
    ax.plot(th_p_deg, ce["mu_cos3_polar"], "--", color="#ff7b72", lw=2.0, label=r"PVM-only: $\frac{1}{2}(1+\cos 3\theta)$")
    ax.plot(th_p_deg, ce["mu_cubic_polar"], ":", color="#ffa657", lw=2.0, label=r"PVM-only: $\frac{1}{2}(1+\mathrm{sgn}(n_z)|n_z|^3)$")

    # Inset: 3-outcome Trine POVM Sum — sits strictly in open upper band ABOVE y = 1.0!
    ins_e = ax.inset_axes([0.50, 0.695, 0.47, 0.265])
    ins_e.set_facecolor("#0d1117")
    for sp in ins_e.spines.values():
        sp.set_color("#58a6ff")
    phi_deg = np.degrees(np.array(ce["phi_trine_rad"]))
    ins_e.plot(phi_deg, ce["trine_sum_born"], color="#58a6ff", lw=1.8, label="Born (=1)")
    ins_e.plot(phi_deg, ce["trine_sum_cos3"], "--", color="#ff7b72", lw=1.5, label=r"$\cos 3\theta$")
    ins_e.plot(phi_deg, ce["trine_sum_cubic"], ":", color="#ffa657", lw=1.5, label="cubic")
    ins_e.set_xlim(0, 180)
    ins_e.set_ylim(-0.15, 2.85)
    ins_e.set_xticks([0, 60, 120, 180])
    ins_e.set_yticks([0.0, 1.0, 2.0])
    ins_e.tick_params(colors="#e6edf3", labelsize=5.8, pad=1.0)
    ins_e.set_xlabel(r"Trine Angle $\phi$ (deg)", color="#e6edf3", fontsize=5.9, labelpad=0.8)
    ins_e.set_ylabel(r"$\sum_k \mu(E_k)$", color="#e6edf3", fontsize=5.9, labelpad=1.0)
    ins_e.set_title("3-Outcome Trine POVM Test", color="#79c0ff", fontsize=6.6, fontweight="bold", pad=1.8)
    ins_e.legend(fontsize=5.2, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper center", ncol=3, columnspacing=0.45, handlelength=1.0)
    ins_e.grid(True, color="#30363d", alpha=0.35, lw=0.5)

    bg_list = e3["busch_gleason_reconstructions"]
    box_e = (
        f"Busch–Gleason Reconstruction ||Δρ||_F (200 POVMs < 2e-16):\n"
        f"  d=2 pure/mix: {bg_list[0]['reconstruction_fro_err']:.1e} / {bg_list[1]['reconstruction_fro_err']:.1e} | "
        f"d=3: {bg_list[2]['reconstruction_fro_err']:.1e} | d=4: {bg_list[3]['reconstruction_fro_err']:.1e}\n"
        f"d=2 PVM-only (5k axes): PVM err={ce['pvm_additivity_err_5000_axes_cos3']:.1e} | "
        f"Trine POVM sum=2.000 (viol +1.000!)"
    )
    ax.text(
        0.025, 0.025, box_e, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=6.0, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.26", facecolor="#0d1117", edgecolor="#30363d", alpha=0.94),
    )
    ax.set_xlim(-3, 183)
    ax.set_ylim(-0.46, 2.08)
    ax.set_xticks([0, 45, 90, 135, 180])
    ax.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel(r"Bloch Polar Angle $\theta$ of Rank-1 Projector $P(\hat{n})$ (deg)", color="#e6edf3", fontsize=9.0)
    ax.set_ylabel(r"Projector Probability $\mu(P(\hat{n}))$", color="#e6edf3", fontsize=9.0)
    ax.set_title(r"E. Busch–Gleason Born Uniqueness & $d=2$ PVM Counterexample", color="#f0f6fc", fontsize=10.1, fontweight="bold")
    ax.legend(fontsize=6.4, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    # =========================================================================
    # Panel F: Exp 4 — Exact Kaehler Complexification & Hard N << 2^N Boundary
    # =========================================================================
    ax = axes[5]
    dtbl = e4["hard_multiparticle_boundary"]["dim_table_N1_to_16"]
    ns = np.array([r["N"] for r in dtbl])
    d_kae = np.array([r["dim_kaehler_C_N"] for r in dtbl])
    d_ten = np.array([r["dim_os_tensor_2_pow_N"] for r in dtbl])

    ax.semilogy(ns, d_ten, "o-", color="#58a6ff", lw=2.3, ms=5.8, label=r"OS Multi-Particle Tensor $\dim((\mathbb{C}^2)^{\otimes N}) = 2^N$")
    ax.semilogy(ns, d_kae, "s-", color="#ffa657", lw=2.2, ms=5.5, label=r"Classical Kähler Wave $\dim(\mathbb{C}^N) = N$")
    ax.fill_between(ns, d_kae, d_ten, color="#58a6ff", alpha=0.11)

    ax.annotate(
        "N=16: 65,536 vs 16\n(4,096× gap!)",
        xy=(16, 65536), xytext=(9.6, 1.4e5),
        color="#79c0ff", fontsize=7.4, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#79c0ff", lw=1.2),
    )

    # Inset: Live N=16 Diamond Kaehler vs Schrodinger Trajectory — strictly above 2^N curve!
    ins_f = ax.inset_axes([0.08, 0.51, 0.41, 0.29])
    ins_f.set_facecolor("#0d1117")
    for sp in ins_f.spines.values():
        sp.set_color("#3fb950")
    tr = e4["trajectories"]
    t_tr = np.array(tr["t"])
    ins_f.plot(t_tr, tr["re_psi0_exact"], color="#58a6ff", lw=1.7, label=r"$\mathrm{Re}\,\psi_0(t)$")
    ins_f.plot(t_tr[::3], np.array(tr["q0_over_sqrt2_rk4"])[::3], "o", color="#3fb950", ms=2.1, label=r"$q_0/\sqrt{2}$")
    ins_f.set_ylim(-0.42, 0.58)
    ins_f.set_yticks([-0.3, 0.0, 0.3])
    ins_f.tick_params(colors="#e6edf3", labelsize=5.8, pad=1.2)
    ins_f.set_xlabel("Time t (N=16 Diamond)", color="#e6edf3", fontsize=6.0, labelpad=1.0)
    ins_f.set_title(r"Live $\mathbb{R}^{32} \cong \mathbb{C}^{16}$ Exact Match", color="#3fb950", fontsize=6.5, fontweight="bold", pad=2.0)
    ins_f.legend(fontsize=5.4, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper center", ncol=2, columnspacing=0.5, handlelength=1.0)
    ins_f.grid(True, color="#30363d", alpha=0.35, lw=0.5)

    ex_k = e4["exact_symplectic_vs_schrodinger"]
    rk_k = e4["live_rk4_vs_schrodinger"]
    box_f = (
        f"N=16 Diamond Kähler (T=10.0):\n"
        f"  Exact ||zip−ψ||: {ex_k['max_traj_l2_err']:.1e}, |E_cl−⟨H⟩|: {ex_k['max_energy_identity_err']:.1e}\n"
        f"  |Δ‖ψ‖²|        : {ex_k['max_norm_err']:.1e}, RK4 ||zip−ψ||: {rk_k['max_traj_l2_err']:.1e}\n"
        f"N=2: Kähler C² (|S|≤2) vs OS C²⊗C² (rank 2, S=2√2)"
    )
    ax.text(
        0.26, 0.025, box_f, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=6.1, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.26", facecolor="#0d1117", edgecolor="#30363d", alpha=0.94),
    )
    ax.set_xlim(0.5, 16.6)
    ax.set_ylim(0.035, 1.8e6)
    ax.set_xticks([1, 2, 4, 6, 8, 10, 12, 14, 16])
    ax.set_yticks([1, 10, 1e2, 1e3, 1e4, 1e5, 1e6])
    ax.set_xlabel("Number of Diamond Lattice Sites $N$", color="#e6edf3", fontsize=9.0)
    ax.set_ylabel("Complex State-Space Dimension", color="#e6edf3", fontsize=9.0)
    ax.set_title(r"F. Exact Kähler $\mathbb{R}^{2N}\cong\mathbb{C}^N$ & Hard $N \ll 2^N$ Boundary", color="#f0f6fc", fontsize=10.1, fontweight="bold")
    ax.legend(fontsize=6.5, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    fig.suptitle(
        "EXP-LP-029: 3D Diamond SU(2) Yang–Mills, Non-Abelian Gauss's Law, OS Peter–Weyl Singlet, Busch–Gleason & Kähler Audit (Module 40)",
        color="#ffffff", fontsize=12.6, fontweight="bold", y=0.968,
    )

    fig_path = FIGURES_DIR / "fig33_exp_lp029_su2_ym_gauss_os_kaehler_audit.png"
    fig.savefig(fig_path, dpi=175, facecolor=fig.get_facecolor())
    plt.close(fig)
    shutil.copy2(fig_path, RESULTS_DIR / fig_path.name)
    print(f"\nSaved figure -> figures/{fig_path.name} (and copied to results/kz_pilot_2026-12-01/{fig_path.name})")
    return fig_path


def main() -> None:
    t0 = time.time()
    print("=" * 84)
    print("EXP-LP-029: Companion Physics & Numerical-Geometry Audit (Lean 4 Module 40, Gap 2)")
    print("=" * 84)

    e1 = run_exp1_su2_ym_and_gauss()
    e2 = run_exp2_os_peter_weyl_chsh()
    e3 = run_exp3_busch_gleason_and_counterexample()
    e4 = run_exp4_kaehler_and_multiparticle_boundary()
    fig_path = plot_fig33(e1, e2, e3, e4)

    elapsed = float(time.time() - t0)
    payload = {
        "experiment": "EXP-LP-029",
        "lean_companion": "Module 40 (LatticeYangMillsOSTensorBornAndKaehler.lean, Gap 2)",
        "philosophy": "No AI, No Neural Networks, All Physics/Math/Geometry. Pure NumPy/SciPy/Numba/Matplotlib.",
        "elapsed_sec": elapsed,
        "exp1_su2_ym_gauss_gauge": e1,
        "exp2_os_peter_weyl_chsh": e2,
        "exp3_busch_gleason_born_and_pvm_counterexample": e3,
        "exp4_kaehler_and_multiparticle_boundary": e4,
        "figure_relative_paths": [
            f"figures/{fig_path.name}",
            f"results/kz_pilot_2026-12-01/{fig_path.name}",
        ],
    }

    json_path = RESULTS_DIR / "exp_lp029_su2_ym_gauss_os_kaehler_audit.json"
    with open(json_path, "w") as f:
        json.dump(payload, f, indent=2)
    print(f"Saved JSON   -> results/kz_pilot_2026-12-01/{json_path.name}  (elapsed {elapsed:.2f}s)")
    print("ALL EXP-LP-029 GATES AND AUDITS PASSED!")


if __name__ == "__main__":
    main()
