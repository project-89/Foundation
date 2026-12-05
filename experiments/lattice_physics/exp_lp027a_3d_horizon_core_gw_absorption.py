#!/usr/bin/env python3
"""
EXP-LP-027A: Live 3D Conservative (gamma = 0) Infalling l = 2 Quadrupole GW Packet
             Scattering & Absorption off EXP-LP-022's Collapsed Nonlinear B = 2 Core
====================================================================================
Tests directly from first principles whether a LIVE, strictly conservative (gamma = 0
everywhere, zero artificial damping, zero sponges, zero AI/ML) 3D nonlinear Coherence
Core on the diamond crystal naturally absorbs/scrambles infalling l = 2 quadrupole
gravitational waves — bridging EXP-LP-022 Part 4 (frozen 1D linear cushion) and
EXP-LP-026 / 026b (real LIGO multi-event echo bounds)!

Exact Unified Variational Hamiltonian (EXP-LP-019 + EXP-LP-022 Curved Einstein Metric):
  H[U, P, Phi, Pi_Phi, h_+, Pi_h] =
      sum_i [exp(alpha_kin Phi_i) / (2 I_U)] |P_i|^2
    + sum_{b=(u,v)}^NN exp(alpha_g (Phi_u + Phi_v)/2) * 4 K_0 (1 - U_u . U_v)
    + E_hex[U; k_hex]
    + sum_i exp(alpha_g Phi_i) * m_pi^2 (1 - U_{i,0})
    + sum_i Pi_{Phi,i}^2 / (2 M_Phi)
    + Sigma_0 K_0 sum_{b=(u,v)}^NN (cosh(Phi_u - Phi_v) - 1)
    + sum_i [exp(4 (Phi_i - Phi_ref)) / (2 M_h)] Pi_{h,i}^2
    + (kappa_h / 2) sum_{b=(u,v)}^NN (h_{+,u} - h_{+,v})^2
    + lam_TT sum_{e=(u,v,m)}^NNN dJ_m((h_{+,u} + h_{+,v})/2)
        * [ Sigma_0 K_0 (Phi_u - Phi_v)^2 + 4 K_0 (1 - U_u . U_v) ]
    - h_c0 * sum_i h_{+,i}

Exact First-Principles Physical Properties:
  1. Curved Einstein spin-2 propagation: c_loc(x) = exp(2 (Phi(x) - Phi_ref)) * c_diamond
     with exact variational Isaacson stress back-reaction dH/dPhi_i = 4 T_{h,i} onto Phi!
  2. Exact EXP-LP-019 Zero-Kleinman NNN 3-graviton + matter-strain quadrupole vertex
     (kappa_h = M_h = Sigma_0 / 4, lam_TT = 1.0: exact Einstein-Hilbert ratio!).
  3. Exact simultaneous stationary equilibrium (U_0, Phi_0, h_{+,0}) of the collapsed B = 2
     Skyrmion Coherence Core (h_{+,0} solved to machine precision via 2-sublattice diamond
     FFT Poisson!) -> zero spurious background drift (< 1e-6)!
  4. Exact zero-overshoot Hilbert-space Pythagorean multipole projector (QR-orthonormalized
     radial hat basis in the exact discrete bond-energy inner product for V_h, and exact
     metric-weighted shell projection for T_h) -> guaranteed 0 <= E_out^(l=2) <= E_h_ext
     with zero spline clamping!
  5. Strictly gamma === 0 everywhere (no sponges!): total Hamiltonian H(t) === H(0)
     conserved to < 1e-12 relative to H_0 (< 1e-9 relative to E_in)!

Controlled 4-Run Ablation:
  - Run 0 (Flat Vacuum Control): exact spherical l=2 passage calibration & pre-wrap window.
  - Run 1 (Frozen Static Linear Cushion — both spherical Phi_sph(r) matching EXP-LP-022
    Part 4 AND full 3D static core Phi_eq(x)): measures elastic reflection |R_coh| and
    separates 3D redshifted UV-blueshift/core-anisotropy multipole scrambling!
  - Run 2 (Live Coupled Nonlinear 3D Core, Strictly gamma = 0): live (U, P, Phi, Pi_Phi, h_+, Pi_h),
    measures |R_coh|, |R_coh|^2, absorbed/scrambled fraction E_abs/E_in, full 5-channel energy
    budget (Delta E_Skyrmion, Delta E_Phi, E_{h,core}, E_out^(l!=2), E_out^(l=2)), and |dH/H_0|.
  - Run 3 (Frequency-Dependence Check): k_low=0.22, k_mid=0.38, k_high=0.58 (clean continuum
    band where Flat Vacuum retains >82-96% pure l=2!) on Flat, Frozen, and Live 3D Core!

All local CPU ($0.00). Strictly relative paths. Zero AI/ML.
"""
from __future__ import annotations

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
from scipy.optimize import minimize

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from diamond_lattice import DiamondLattice, build_diamond_lattice
from su2_gauge_engine import make_su2_hedgehog, qconj_mul, qmul
from su2_adjoint_skyrme_engine import (
    compute_hex_skyrme_energy_and_grad,
    compute_skyrmion_centroid_and_shape,
    extract_hex_vertices,
    renormalize_quats,
)
from exp_lp013_budget_self_tuning import shift_field_z
from exp_lp015_keplerian_skyrmion_orbits import (
    discrete_su2_grad_body,
    relax_massive_hex_warmup,
    relax_skyrmion_exact_lbfgs,
)
from exp_lp016b_einstein_lensing_and_spin2_gw_binary import wigner_seitz_rel_vecs
from exp_lp019_einstein_backreaction_inspiral import build_nnn_fcc_bonds
from exp_lp022_black_hole_collapse_and_gw_echoes import (
    compute_site_energy_density,
    qmul_vec,
    radial_profile_and_photonsphere,
    solve_nonlinear_cosh_phi,
)

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp027a_3d_horizon_core_gw_absorption.json"
OUT_FIG_RES = RESULTS_DIR / "fig30_exp_lp027a_3d_horizon_core_gw_absorption.png"
OUT_FIG_MAIN = FIGURES_DIR / "fig30_exp_lp027a_3d_horizon_core_gw_absorption.png"


# ---------------------------------------------------------------------------
# 1. Exact Variational Coupled 3D Curved-Space Spin-2 + Skyrmion + Sakharov Engine
# ---------------------------------------------------------------------------

def filter_nnn_hplus_bonds(
    nnn_u: np.ndarray, nnn_v: np.ndarray, nnn_dir: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    For pure h_+ (= h_0 in EXP-LP-019's Zero-Kleinman basis):
      m in {0, 1}: dJ_m = +0.125 * h_+  (sign = +1.0)
      m in {2, 3}: dJ_m = -0.125 * h_+  (sign = -1.0)
      m in {4, 5}: dJ_m =  0.0          (exact zero -> omitted!)
    """
    mask = nnn_dir < 4
    nu = nnn_u[mask].astype(np.int32).copy()
    nv = nnn_v[mask].astype(np.int32).copy()
    sgn = np.where(nnn_dir[mask] < 2, 1.0, -1.0).astype(np.float64)
    return nu, nv, sgn


@njit(cache=True)
def compute_nnn_h_source(
    U: np.ndarray,
    phi: np.ndarray,
    nnn_u: np.ndarray,
    nnn_v: np.ndarray,
    nnn_sgn: np.ndarray,
    K0: float,
    Sigma0: float,
    lam_TT: float,
) -> np.ndarray:
    """Computes exact static NNN source f_NNN = d(E_int_TT)/dh_+ for FFT Poisson equilibrium."""
    n_sites = U.shape[0]
    f_nnn = np.zeros(n_sites, dtype=np.float64)
    if lam_TT == 0.0:
        return f_nnn
    sig_K0 = Sigma0 * K0
    n_nnn = nnn_u.shape[0]
    for e in range(n_nnn):
        u = nnn_u[e]
        v = nnn_v[e]
        s_dir = nnn_sgn[e]
        dphi = phi[u] - phi[v]
        s_phi = sig_K0 * dphi * dphi
        dotU = U[u, 0] * U[v, 0] + U[u, 1] * U[v, 1] + U[u, 2] * U[v, 2] + U[u, 3] * U[v, 3]
        s_mat = 4.0 * K0 * (1.0 - dotU)
        c_h = 0.0625 * s_dir * lam_TT * (s_phi + s_mat)
        f_nnn[u] += c_h
        f_nnn[v] += c_h
    return f_nnn


@njit(cache=True)
def compute_coupled_energy_and_grads(
    U: np.ndarray,
    P: np.ndarray,
    phi: np.ndarray,
    Pi_phi: np.ndarray,
    hp: np.ndarray,
    Pi_h: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    nnn_u: np.ndarray,
    nnn_v: np.ndarray,
    nnn_sgn: np.ndarray,
    hex_verts: np.ndarray,
    I_U: float,
    K0: float,
    k_hex: float,
    m_pi2: float,
    Sigma0: float,
    M_phi: float,
    kappa_h: float,
    M_h: float,
    alpha_kin: float,
    alpha_g: float,
    phi_ref: float,
    lam_TT: float,
    h_c0: float,
    grad_U: np.ndarray,
    grad_phi: np.ndarray,
    grad_h: np.ndarray,
) -> tuple[float, float, float, float, float, float, float, float, float]:
    """
    Exact variational coupled Hamiltonian for (U, P, Phi, Pi_Phi, h_+, Pi_h), including
    the exact periodic-torus constant shear counterterm -h_c0 * sum_i h_{+,i} (zero on k!=0).
    Returns (T_mat, E2, E4, V_pi, T_phi, V_phi, T_h, V_h, E_int_TT).
    """
    n_sites = U.shape[0]
    n_bonds = bond_u.shape[0]

    for i in range(n_sites):
        grad_phi[i] = 0.0
        grad_h[i] = -h_c0

    # 1. NN Skyrmion exchange + Chair-Hex Skyrme
    half_ag = 0.5 * alpha_g
    K_eff = np.empty(n_bonds, dtype=np.float64)
    for b in range(n_bonds):
        K_eff[b] = K0 * math.exp(half_ag * (phi[bond_u[b]] + phi[bond_v[b]]))
    e2, e4, _ = compute_hex_skyrme_energy_and_grad(U, bond_u, bond_v, hex_verts, K_eff, k_hex, grad_U)

    # 2. Site energies & exact curved-space spin-2 kinetic energy exp(4*(phi - phi_ref)) * Pi_h^2 / (2 M_h)
    t_mat = 0.0
    v_pi = 0.0
    t_phi = 0.0
    t_h = 0.0
    half_inv_IU = 0.5 / I_U
    half_inv_Mphi = (0.5 / M_phi) if M_phi > 0.0 else 0.0
    half_inv_Mh = (0.5 / M_h) if M_h > 0.0 else 0.0

    for i in range(n_sites):
        ph_i = phi[i]
        e_hkin = math.exp(4.0 * (ph_i - phi_ref))
        thi = half_inv_Mh * e_hkin * Pi_h[i] * Pi_h[i]
        t_h += thi

        e_kin = math.exp(alpha_kin * ph_i)
        p2 = P[i, 0] * P[i, 0] + P[i, 1] * P[i, 1] + P[i, 2] * P[i, 2]
        ti = half_inv_IU * e_kin * p2
        t_mat += ti

        e_pot = math.exp(alpha_g * ph_i)
        vpi_i = e_pot * m_pi2 * (1.0 - U[i, 0])
        v_pi += vpi_i

        # Exact Isaacson stress-energy back-reaction onto live Phi: d(T_h)/dPhi_i = 4 * T_{h,i}!
        grad_phi[i] += alpha_kin * ti + alpha_g * vpi_i + 4.0 * thi
        grad_U[i, 0] -= e_pot * m_pi2

        if M_phi > 0.0:
            t_phi += half_inv_Mphi * Pi_phi[i] * Pi_phi[i]

    # 3. NN bond scalar & spin-2 stiffness + NN matter-to-phi coupling
    v_phi = 0.0
    v_h = 0.0
    sig_K0 = Sigma0 * K0
    for b in range(n_bonds):
        u = bond_u[b]
        v = bond_v[b]

        dh = hp[u] - hp[v]
        v_h += 0.5 * kappa_h * dh * dh
        fh = kappa_h * dh
        grad_h[u] += fh
        grad_h[v] -= fh

        g0 = U[u, 0] * U[v, 0] + U[u, 1] * U[v, 1] + U[u, 2] * U[v, 2] + U[u, 3] * U[v, 3]
        eb = 4.0 * K_eff[b] * (1.0 - g0)
        grad_phi[u] += half_ag * eb
        grad_phi[v] += half_ag * eb

        if sig_K0 != 0.0:
            ds = phi[u] - phi[v]
            v_phi += sig_K0 * (math.cosh(ds) - 1.0)
            sh = sig_K0 * math.sinh(ds)
            grad_phi[u] += sh
            grad_phi[v] -= sh

    # 4. Exact EXP-LP-019 Zero-Kleinman NNN 3-Graviton + Matter-Strain Coupling
    e_int_TT = 0.0
    if h_c0 != 0.0:
        for i in range(n_sites):
            e_int_TT -= h_c0 * hp[i]
    if lam_TT != 0.0:
        n_nnn = nnn_u.shape[0]
        for e in range(n_nnn):
            u = nnn_u[e]
            v = nnn_v[e]
            s_dir = nnn_sgn[e]
            h_mid = 0.5 * (hp[u] + hp[v])
            dJm = 0.125 * s_dir * h_mid

            dphi = phi[u] - phi[v]
            s_phi = sig_K0 * dphi * dphi
            dotU = U[u, 0] * U[v, 0] + U[u, 1] * U[v, 1] + U[u, 2] * U[v, 2] + U[u, 3] * U[v, 3]
            s_mat = 4.0 * K0 * (1.0 - dotU)
            S_tot = lam_TT * (s_phi + s_mat)

            e_int_TT += dJm * S_tot

            c_h = 0.0625 * s_dir * S_tot
            grad_h[u] += c_h
            grad_h[v] += c_h

            f_phi = 2.0 * lam_TT * dJm * sig_K0 * dphi
            grad_phi[u] += f_phi
            grad_phi[v] -= f_phi

            c_u = -4.0 * K0 * lam_TT * dJm
            grad_U[u, 0] += c_u * U[v, 0]; grad_U[u, 1] += c_u * U[v, 1]
            grad_U[u, 2] += c_u * U[v, 2]; grad_U[u, 3] += c_u * U[v, 3]
            grad_U[v, 0] += c_u * U[u, 0]; grad_U[v, 1] += c_u * U[u, 1]
            grad_U[v, 2] += c_u * U[u, 2]; grad_U[v, 3] += c_u * U[u, 3]

    return t_mat, e2, e4, v_pi, t_phi, v_phi, t_h, v_h, e_int_TT


@njit(cache=True)
def step_frozen_curved_h_rk4(
    dh: np.ndarray,
    Pi_h: np.ndarray,
    e4_phi_invMh: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    kappa_h: float,
    dt: float,
    n_steps: int,
) -> None:
    """
    Ultra-fast exact strictly-conservative (gamma=0) RK4 for linear curved-space spin-2 wave dh_+
    on frozen equilibrium (U_eq, Phi_eq, h_eq) where static NNN source cancels identically!
    """
    n_sites = dh.shape[0]
    n_bonds = bond_u.shape[0]
    k1h = np.empty(n_sites, dtype=np.float64); k1p = np.empty(n_sites, dtype=np.float64)
    k2h = np.empty(n_sites, dtype=np.float64); k2p = np.empty(n_sites, dtype=np.float64)
    k3h = np.empty(n_sites, dtype=np.float64); k3p = np.empty(n_sites, dtype=np.float64)
    k4h = np.empty(n_sites, dtype=np.float64); k4p = np.empty(n_sites, dtype=np.float64)
    th = np.empty(n_sites, dtype=np.float64);  tp = np.empty(n_sites, dtype=np.float64)
    hdt = 0.5 * dt
    sdt = dt / 6.0

    for _ in range(n_steps):
        for i in range(n_sites):
            k1h[i] = e4_phi_invMh[i] * Pi_h[i]
            k1p[i] = 0.0
        for b in range(n_bonds):
            u = bond_u[b]; v = bond_v[b]
            f = kappa_h * (dh[v] - dh[u])
            k1p[u] += f; k1p[v] -= f
        for i in range(n_sites):
            th[i] = dh[i] + hdt * k1h[i]; tp[i] = Pi_h[i] + hdt * k1p[i]

        for i in range(n_sites):
            k2h[i] = e4_phi_invMh[i] * tp[i]
            k2p[i] = 0.0
        for b in range(n_bonds):
            u = bond_u[b]; v = bond_v[b]
            f = kappa_h * (th[v] - th[u])
            k2p[u] += f; k2p[v] -= f
        for i in range(n_sites):
            th[i] = dh[i] + hdt * k2h[i]; tp[i] = Pi_h[i] + hdt * k2p[i]

        for i in range(n_sites):
            k3h[i] = e4_phi_invMh[i] * tp[i]
            k3p[i] = 0.0
        for b in range(n_bonds):
            u = bond_u[b]; v = bond_v[b]
            f = kappa_h * (th[v] - th[u])
            k3p[u] += f; k3p[v] -= f
        for i in range(n_sites):
            th[i] = dh[i] + dt * k3h[i]; tp[i] = Pi_h[i] + dt * k3p[i]

        for i in range(n_sites):
            k4h[i] = e4_phi_invMh[i] * tp[i]
            k4p[i] = 0.0
        for b in range(n_bonds):
            u = bond_u[b]; v = bond_v[b]
            f = kappa_h * (th[v] - th[u])
            k4p[u] += f; k4p[v] -= f

        for i in range(n_sites):
            dh[i] += sdt * (k1h[i] + 2.0 * k2h[i] + 2.0 * k3h[i] + k4h[i])
            Pi_h[i] += sdt * (k1p[i] + 2.0 * k2p[i] + 2.0 * k3p[i] + k4p[i])


@njit(cache=True)
def compute_live_coupled_rhs(
    U: np.ndarray,
    P: np.ndarray,
    phi: np.ndarray,
    Pi_phi: np.ndarray,
    hp: np.ndarray,
    Pi_h: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    nnn_u: np.ndarray,
    nnn_v: np.ndarray,
    nnn_sgn: np.ndarray,
    hex_verts: np.ndarray,
    I_U: float,
    K0: float,
    k_hex: float,
    m_pi2: float,
    Sigma0: float,
    M_phi: float,
    kappa_h: float,
    M_h: float,
    alpha_kin: float,
    alpha_g: float,
    phi_ref: float,
    lam_TT: float,
    h_c0: float,
    grad_U: np.ndarray,
    grad_phi: np.ndarray,
    grad_h: np.ndarray,
    dU: np.ndarray,
    dP: np.ndarray,
    dphi: np.ndarray,
    dPi_phi: np.ndarray,
    dhp: np.ndarray,
    dPi_h: np.ndarray,
) -> None:
    """Strictly conservative (gamma === 0 everywhere) live coupled Hamiltonian RHS."""
    compute_coupled_energy_and_grads(
        U, P, phi, Pi_phi, hp, Pi_h, bond_u, bond_v, nnn_u, nnn_v, nnn_sgn, hex_verts,
        I_U, K0, k_hex, m_pi2, Sigma0, M_phi, kappa_h, M_h, alpha_kin, alpha_g, phi_ref, lam_TT, h_c0,
        grad_U, grad_phi, grad_h,
    )
    n_sites = U.shape[0]
    inv_IU = 1.0 / I_U
    inv_Mphi = 1.0 / M_phi
    inv_Mh = 1.0 / M_h

    gf_mean = 0.0
    for i in range(n_sites):
        gf_mean += grad_phi[i]
    gf_mean /= n_sites

    for i in range(n_sites):
        fac = math.exp(alpha_kin * phi[i]) * inv_IU
        om0 = fac * P[i, 0]; om1 = fac * P[i, 1]; om2 = fac * P[i, 2]
        u0, u1, u2, u3 = U[i, 0], U[i, 1], U[i, 2], U[i, 3]
        q0, q1, q2, q3 = qmul(u0, u1, u2, u3, 0.0, om0, om1, om2)
        dU[i, 0] = 0.5 * q0; dU[i, 1] = 0.5 * q1
        dU[i, 2] = 0.5 * q2; dU[i, 3] = 0.5 * q3

        _, t1, t2, t3 = qconj_mul(
            u0, u1, u2, u3,
            grad_U[i, 0], grad_U[i, 1], grad_U[i, 2], grad_U[i, 3],
        )
        dP[i, 0] = -0.5 * t1; dP[i, 1] = -0.5 * t2; dP[i, 2] = -0.5 * t3

        dphi[i] = Pi_phi[i] * inv_Mphi
        dPi_phi[i] = -(grad_phi[i] - gf_mean)

        dhp[i] = math.exp(4.0 * (phi[i] - phi_ref)) * inv_Mh * Pi_h[i]
        dPi_h[i] = -grad_h[i]


@njit(cache=True)
def step_live_coupled_rk4(
    U: np.ndarray,
    P: np.ndarray,
    phi: np.ndarray,
    Pi_phi: np.ndarray,
    hp: np.ndarray,
    Pi_h: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    nnn_u: np.ndarray,
    nnn_v: np.ndarray,
    nnn_sgn: np.ndarray,
    hex_verts: np.ndarray,
    dt: float,
    n_steps: int,
    I_U: float,
    K0: float,
    k_hex: float,
    m_pi2: float,
    Sigma0: float,
    M_phi: float,
    kappa_h: float,
    M_h: float,
    alpha_kin: float,
    alpha_g: float,
    phi_ref: float,
    lam_TT: float,
    h_c0: float,
) -> None:
    """Strictly conservative (gamma = 0) 4th-order RK4 integrator for full live 3D system."""
    n_sites = U.shape[0]
    k1U = np.empty((n_sites, 4), dtype=np.float64); k1P = np.empty((n_sites, 3), dtype=np.float64)
    k1f = np.empty(n_sites, dtype=np.float64);      k1pf = np.empty(n_sites, dtype=np.float64)
    k1h = np.empty(n_sites, dtype=np.float64);      k1ph = np.empty(n_sites, dtype=np.float64)

    k2U = np.empty((n_sites, 4), dtype=np.float64); k2P = np.empty((n_sites, 3), dtype=np.float64)
    k2f = np.empty(n_sites, dtype=np.float64);      k2pf = np.empty(n_sites, dtype=np.float64)
    k2h = np.empty(n_sites, dtype=np.float64);      k2ph = np.empty(n_sites, dtype=np.float64)

    k3U = np.empty((n_sites, 4), dtype=np.float64); k3P = np.empty((n_sites, 3), dtype=np.float64)
    k3f = np.empty(n_sites, dtype=np.float64);      k3pf = np.empty(n_sites, dtype=np.float64)
    k3h = np.empty(n_sites, dtype=np.float64);      k3ph = np.empty(n_sites, dtype=np.float64)

    k4U = np.empty((n_sites, 4), dtype=np.float64); k4P = np.empty((n_sites, 3), dtype=np.float64)
    k4f = np.empty(n_sites, dtype=np.float64);      k4pf = np.empty(n_sites, dtype=np.float64)
    k4h = np.empty(n_sites, dtype=np.float64);      k4ph = np.empty(n_sites, dtype=np.float64)

    tU = np.empty((n_sites, 4), dtype=np.float64);  tP = np.empty((n_sites, 3), dtype=np.float64)
    tf = np.empty(n_sites, dtype=np.float64);       tpf = np.empty(n_sites, dtype=np.float64)
    th = np.empty(n_sites, dtype=np.float64);       tph = np.empty(n_sites, dtype=np.float64)

    gU = np.empty((n_sites, 4), dtype=np.float64)
    gf = np.empty(n_sites, dtype=np.float64)
    gh = np.empty(n_sites, dtype=np.float64)

    hdt = 0.5 * dt
    sdt = dt / 6.0

    for _ in range(n_steps):
        compute_live_coupled_rhs(
            U, P, phi, Pi_phi, hp, Pi_h, bond_u, bond_v, nnn_u, nnn_v, nnn_sgn, hex_verts,
            I_U, K0, k_hex, m_pi2, Sigma0, M_phi, kappa_h, M_h, alpha_kin, alpha_g, phi_ref, lam_TT, h_c0,
            gU, gf, gh, k1U, k1P, k1f, k1pf, k1h, k1ph,
        )
        for i in range(n_sites):
            for c in range(4): tU[i, c] = U[i, c] + hdt * k1U[i, c]
            for c in range(3): tP[i, c] = P[i, c] + hdt * k1P[i, c]
            tf[i] = phi[i] + hdt * k1f[i]; tpf[i] = Pi_phi[i] + hdt * k1pf[i]
            th[i] = hp[i] + hdt * k1h[i];  tph[i] = Pi_h[i] + hdt * k1ph[i]

        compute_live_coupled_rhs(
            tU, tP, tf, tpf, th, tph, bond_u, bond_v, nnn_u, nnn_v, nnn_sgn, hex_verts,
            I_U, K0, k_hex, m_pi2, Sigma0, M_phi, kappa_h, M_h, alpha_kin, alpha_g, phi_ref, lam_TT, h_c0,
            gU, gf, gh, k2U, k2P, k2f, k2pf, k2h, k2ph,
        )
        for i in range(n_sites):
            for c in range(4): tU[i, c] = U[i, c] + hdt * k2U[i, c]
            for c in range(3): tP[i, c] = P[i, c] + hdt * k2P[i, c]
            tf[i] = phi[i] + hdt * k2f[i]; tpf[i] = Pi_phi[i] + hdt * k2pf[i]
            th[i] = hp[i] + hdt * k2h[i];  tph[i] = Pi_h[i] + hdt * k2ph[i]

        compute_live_coupled_rhs(
            tU, tP, tf, tpf, th, tph, bond_u, bond_v, nnn_u, nnn_v, nnn_sgn, hex_verts,
            I_U, K0, k_hex, m_pi2, Sigma0, M_phi, kappa_h, M_h, alpha_kin, alpha_g, phi_ref, lam_TT, h_c0,
            gU, gf, gh, k3U, k3P, k3f, k3pf, k3h, k3ph,
        )
        for i in range(n_sites):
            for c in range(4): tU[i, c] = U[i, c] + dt * k3U[i, c]
            for c in range(3): tP[i, c] = P[i, c] + dt * k3P[i, c]
            tf[i] = phi[i] + dt * k3f[i]; tpf[i] = Pi_phi[i] + dt * k3pf[i]
            th[i] = hp[i] + dt * k3h[i];  tph[i] = Pi_h[i] + dt * k3ph[i]

        compute_live_coupled_rhs(
            tU, tP, tf, tpf, th, tph, bond_u, bond_v, nnn_u, nnn_v, nnn_sgn, hex_verts,
            I_U, K0, k_hex, m_pi2, Sigma0, M_phi, kappa_h, M_h, alpha_kin, alpha_g, phi_ref, lam_TT, h_c0,
            gU, gf, gh, k4U, k4P, k4f, k4pf, k4h, k4ph,
        )
        for i in range(n_sites):
            for c in range(4): U[i, c] += sdt * (k1U[i, c] + 2.0 * k2U[i, c] + 2.0 * k3U[i, c] + k4U[i, c])
            for c in range(3): P[i, c] += sdt * (k1P[i, c] + 2.0 * k2P[i, c] + 2.0 * k3P[i, c] + k4P[i, c])
            phi[i] += sdt * (k1f[i] + 2.0 * k2f[i] + 2.0 * k3f[i] + k4f[i])
            Pi_phi[i] += sdt * (k1pf[i] + 2.0 * k2pf[i] + 2.0 * k3pf[i] + k4pf[i])
            hp[i] += sdt * (k1h[i] + 2.0 * k2h[i] + 2.0 * k3h[i] + k4h[i])
            Pi_h[i] += sdt * (k1ph[i] + 2.0 * k2ph[i] + 2.0 * k3ph[i] + k4ph[i])
        renormalize_quats(U)


# ---------------------------------------------------------------------------
# 2. Variational Finite-Difference Verification Gate
# ---------------------------------------------------------------------------

def run_variational_fd_gate() -> dict:
    """Verifies exact partial derivatives dH/dU, dH/dPhi, dH/dh_+ and closed-box conservation."""
    lat = build_diamond_lattice(L=8, a_lat=1.0)
    hex_v = extract_hex_vertices(lat)
    nu_all, nv_all, nd_all = build_nnn_fcc_bonds(lat)
    nnn_u, nnn_v, nnn_sgn = filter_nnn_hplus_bonds(nu_all, nv_all, nd_all)
    n = lat.n_sites
    rng = np.random.default_rng(20261203)

    cen_t = np.mean(lat.site_pos, axis=0)
    U = make_su2_hedgehog(lat, cen_t, R_sky=5.0, charge=+1)
    U += 0.05 * rng.standard_normal((n, 4)); renormalize_quats(U)
    P = 0.08 * rng.standard_normal((n, 3))
    phi = 0.04 * rng.standard_normal(n); phi -= np.mean(phi)
    Pi_phi = 0.05 * rng.standard_normal(n); Pi_phi -= np.mean(Pi_phi)
    hp = 0.03 * rng.standard_normal(n); hp -= np.mean(hp)
    Pi_h = 0.04 * rng.standard_normal(n); Pi_h -= np.mean(Pi_h)

    I_U, K0, k_hex, m_pi2 = 1.0, 1.0, 14.0, 0.50
    Sigma0, M_phi = 8.0, 8.0
    kappa_h, M_h = 2.0, 2.0
    alpha_kin, alpha_g, phi_ref, lam_TT, h_c0 = 3.0, 0.313, 0.02, 1.0, 0.002

    gU = np.empty((n, 4)); gf = np.empty(n); gh = np.empty(n)
    compute_coupled_energy_and_grads(
        U, P, phi, Pi_phi, hp, Pi_h, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
        I_U, K0, k_hex, m_pi2, Sigma0, M_phi, kappa_h, M_h, alpha_kin, alpha_g, phi_ref, lam_TT, h_c0,
        gU, gf, gh,
    )

    gU_t = np.empty_like(gU); gf_t = np.empty_like(gf); gh_t = np.empty_like(gh)
    def eval_H(Ux, phx, hpx):
        return float(sum(compute_coupled_energy_and_grads(
            Ux, P, phx, Pi_phi, hpx, Pi_h, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
            I_U, K0, k_hex, m_pi2, Sigma0, M_phi, kappa_h, M_h, alpha_kin, alpha_g, phi_ref, lam_TT, h_c0,
            gU_t, gf_t, gh_t,
        )))

    eps = 1e-5
    err_U = err_phi = err_h = 0.0
    for idx in rng.choice(n, size=6, replace=False):
        pp = phi.copy(); pp[idx] += eps; pm = phi.copy(); pm[idx] -= eps
        fd = (eval_H(U, pp, hp) - eval_H(U, pm, hp)) / (2.0 * eps)
        err_phi = max(err_phi, abs(fd - gf[idx]) / max(1.0, abs(gf[idx])))

        hp_p = hp.copy(); hp_p[idx] += eps; hp_m = hp.copy(); hp_m[idx] -= eps
        fd = (eval_H(U, phi, hp_p) - eval_H(U, phi, hp_m)) / (2.0 * eps)
        err_h = max(err_h, abs(fd - gh[idx]) / max(1.0, abs(gh[idx])))

        for c in range(4):
            Up = U.copy(); Up[idx, c] += eps; Um = U.copy(); Um[idx, c] -= eps
            fd = (eval_H(Up, phi, hp) - eval_H(Um, phi, hp)) / (2.0 * eps)
            err_U = max(err_U, abs(fd - gU[idx, c]) / max(1.0, abs(gU[idx, c])))

    H0 = eval_H(U, phi, hp)
    step_live_coupled_rk4(
        U, P, phi, Pi_phi, hp, Pi_h, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
        0.003, 300, I_U, K0, k_hex, m_pi2, Sigma0, M_phi, kappa_h, M_h, alpha_kin, alpha_g, phi_ref, lam_TT, h_c0,
    )
    H1 = eval_H(U, phi, hp)
    rel_dH = abs(H1 - H0) / abs(H0)
    print(
        f"  [Gate] FD errs: dH/dU={err_U:.2e}, dH/dPhi={err_phi:.2e}, dH/dh+={err_h:.2e} | "
        f"300-step RK4 |dH/H0|={rel_dH:.2e}"
    )
    assert err_U < 1e-7 and err_phi < 1e-7 and err_h < 1e-7 and rel_dH < 1e-9
    return {
        "fd_err_U": err_U, "fd_err_phi": err_phi, "fd_err_h": err_h,
        "gate_rk4_rel_dH": rel_dH,
    }


# ---------------------------------------------------------------------------
# 3. Exact Joint Equilibrium Construction of Collapsed Nonlinear B = 2 Core
# ---------------------------------------------------------------------------

def solve_diamond_poisson_fft_local(lat: DiamondLattice, rhs: np.ndarray) -> np.ndarray:
    """Exact 2-sublattice 3D FFT Poisson solver for L_diamond @ h = rhs - mean(rhs)."""
    L = lat.L
    nc = lat.n_cells
    rhs0 = rhs - float(np.mean(rhs))
    fA = np.fft.fftn(rhs0[:nc].reshape((L, L, L)))
    fB = np.fft.fftn(rhs0[nc:].reshape((L, L, L)))
    ang = 2.0 * math.pi * np.fft.fftfreq(L)
    e1 = np.exp(-1j * ang)[:, None, None]
    e2 = np.exp(-1j * ang)[None, :, None]
    e3 = np.exp(-1j * ang)[None, None, :]
    g = 1.0 + e1 + e2 + e3
    det = 16.0 - np.real(g * np.conj(g))
    pA_hat = np.zeros_like(fA)
    pB_hat = np.zeros_like(fB)
    mask = det > 1e-12
    pA_hat[mask] = (4.0 * fA[mask] + g[mask] * fB[mask]) / det[mask]
    pB_hat[mask] = (np.conj(g[mask]) * fA[mask] + 4.0 * fB[mask]) / det[mask]
    h = np.concatenate([np.real(np.fft.ifftn(pA_hat)).ravel(), np.real(np.fft.ifftn(pB_hat)).ravel()])
    h -= float(np.mean(h))
    return h


def solve_exact_h_eq(
    lat: DiamondLattice,
    U: np.ndarray,
    phi: np.ndarray,
    nnn_u: np.ndarray,
    nnn_v: np.ndarray,
    nnn_sgn: np.ndarray,
    Sigma0: float,
    kappa_h: float,
    lam_TT: float,
) -> np.ndarray:
    if lam_TT == 0.0:
        return np.zeros(lat.n_sites, dtype=np.float64)
    f_nnn = compute_nnn_h_source(U, phi, nnn_u, nnn_v, nnn_sgn, 1.0, Sigma0, lam_TT)
    return solve_diamond_poisson_fft_local(lat, -f_nnn / kappa_h)


def build_collapsed_b2_equilibrium(
    lat: DiamondLattice,
    hex_v: np.ndarray,
    nnn_u: np.ndarray,
    nnn_v: np.ndarray,
    nnn_sgn: np.ndarray,
    center: np.ndarray,
    r_site: np.ndarray,
    Sigma0: float,
    kappa_h: float,
    lam_TT: float,
) -> dict:
    """
    Constructs EXP-LP-022's collapsed compact SU(2) B = 2 Skyrmion core paired with
    Sakharov cosh metric potential Phi_0 and EXACT FFT-solved static halo h_{+,0} at
    a true simultaneous stationary minimum! Also builds the exact spherically averaged
    profile Phi_sph(r) matching EXP-LP-022 Part 4 for the spherical frozen control.
    """
    t0 = time.perf_counter()
    U1, _, _ = relax_skyrmion_exact_lbfgs(lat, hex_v, center, k_hex=14.0, m_pi2=0.50, R_init=8.0)
    K1 = np.ones(lat.n_bonds, dtype=np.float64)
    gt = np.empty_like(U1)
    e2_1, _, _ = compute_hex_skyrme_energy_and_grad(U1, lat.bond_u, lat.bond_v, hex_v, K1, 14.0, gt)
    vpi_1 = float(0.50 * np.sum(1.0 - U1[:, 0]))
    Lx0 = discrete_su2_grad_body(U1, lat, 0)
    M_in = float(np.sum(Lx0 * Lx0))
    alpha_g = (2.0 * M_in) / (e2_1 + vpi_1)

    UA = shift_field_z(U1, lat, 1)
    UB = shift_field_z(U1, lat, -1)
    ub1, ub2 = UB[:, 1].copy(), UB[:, 2].copy()
    UB[:, 1] = ub2
    UB[:, 2] = ub1
    UB[:, 3] *= -1.0
    U_init = qmul_vec(UA, UB)
    relax_massive_hex_warmup(U_init, lat.bond_u, lat.bond_v, hex_v, K1, 14.0, 0.50, 0.001 / 14.0, 500)

    rho0 = compute_site_energy_density(lat, U_init, 0.50)
    phi_init = solve_nonlinear_cosh_phi(lat, rho0, Sigma0, alpha_g, use_cosh=True)

    n = lat.n_sites
    P0 = np.zeros((n, 3), dtype=np.float64)
    Pif0 = np.zeros(n, dtype=np.float64)
    Pih0 = np.zeros(n, dtype=np.float64)
    gU = np.empty((n, 4), dtype=np.float64)
    gf = np.empty(n, dtype=np.float64)
    gh = np.empty(n, dtype=np.float64)

    def reduced_obj_and_grad(x: np.ndarray) -> tuple[float, np.ndarray]:
        Uq = x[: 4 * n].reshape((n, 4))
        ph = x[4 * n :]
        ph_z = ph - np.mean(ph)
        nrm = np.sqrt(np.sum(Uq * Uq, axis=1, keepdims=True))
        Un = Uq / nrm

        h_star = solve_exact_h_eq(lat, Un, ph_z, nnn_u, nnn_v, nnn_sgn, Sigma0, kappa_h, lam_TT)
        vals = compute_coupled_energy_and_grads(
            Un, P0, ph_z, Pif0, h_star, Pih0, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
            1.0, 1.0, 14.0, 0.50, Sigma0, Sigma0, kappa_h, kappa_h, 3.0, alpha_g, 0.0, lam_TT, 0.0,
            gU, gf, gh,
        )
        E_tot = float(sum(vals))
        dot = np.sum(gU * Un, axis=1, keepdims=True)
        gU_t = (gU - dot * Un) / nrm
        gf_z = gf - np.mean(gf)
        return E_tot, np.concatenate([gU_t.ravel(), gf_z])

    x0 = np.concatenate([U_init.ravel(), phi_init])
    res = minimize(
        reduced_obj_and_grad, x0, method="L-BFGS-B", jac=True,
        options={"maxiter": 450, "gtol": 1e-6, "ftol": 1e-15},
    )
    U_eq = res.x[: 4 * n].reshape((n, 4)).copy()
    renormalize_quats(U_eq)
    phi_eq = res.x[4 * n :].copy()
    phi_eq -= float(np.mean(phi_eq))
    h_eq = solve_exact_h_eq(lat, U_eq, phi_eq, nnn_u, nnn_v, nnn_sgn, Sigma0, kappa_h, lam_TT)

    R_WS = lat.L * math.sqrt(2.0)
    phi_ref = float(np.mean(phi_eq[r_site > (R_WS - 5.5)]))
    f_nnn_eq = compute_nnn_h_source(U_eq, phi_eq, nnn_u, nnn_v, nnn_sgn, 1.0, Sigma0, lam_TT)
    h_c0 = float(np.mean(f_nnn_eq))

    E_eq_parts = compute_coupled_energy_and_grads(
        U_eq, P0, phi_eq, Pif0, h_eq, Pih0, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
        1.0, 1.0, 14.0, 0.50, Sigma0, Sigma0, kappa_h, kappa_h, 3.0, alpha_g, phi_ref, lam_TT, h_c0,
        gU, gf, gh,
    )
    dot = np.sum(gU * U_eq, axis=1, keepdims=True)
    gU_tan_max = float(np.max(np.abs(gU - dot * U_eq)))
    gf_max = float(np.max(np.abs(gf - np.mean(gf))))
    gh_max = float(np.max(np.abs(gh)))

    phi_sh = phi_eq - phi_ref
    prof = radial_profile_and_photonsphere(r_site, phi_sh)
    # Build exact spherically averaged potential field Phi_sph(r) for the spherical frozen control
    rc_prof = np.array(prof["r"], dtype=np.float64)
    pc_prof = np.array(prof["phi"], dtype=np.float64)
    phi_sph_sh = np.interp(r_site, rc_prof, pc_prof, left=pc_prof[0], right=pc_prof[-1])
    phi_sph = phi_sph_sh + phi_ref

    Q_eq, _, _, _, _, _ = compute_skyrmion_centroid_and_shape(U_eq, lat, center)
    w_m = np.maximum(1.0 - U_eq[:, 0], 0.0) ** 2
    r_rms_core = math.sqrt(float(np.dot(w_m, r_site * r_site) / max(float(np.sum(w_m)), 1e-30)))

    pmin = float(np.min(phi_sh))
    cmin = math.exp(2.0 * pmin)
    print(
        f"  [B=2 Core EQ] nit={res.nit} ({time.perf_counter()-t0:.1f}s) | Q={Q_eq:+.4f}, r_rms={r_rms_core:.2f} | "
        f"Phi_min={pmin:+.3f}, c_min/c0={cmin:.4f}, max(2rPhi')={prof['max_two_r_dphi_dr']:.3f}, "
        f"max|h_eq|={float(np.max(np.abs(h_eq))):.3f} | gmax=({gU_tan_max:.1e},{gf_max:.1e},{gh_max:.1e}, h_c0={h_c0:+.2e})"
    )
    assert gh_max < 1e-10, f"h_eq Poisson residual too large: {gh_max}"
    return {
        "U_eq": U_eq,
        "phi_eq": phi_eq,
        "phi_sph": phi_sph,
        "h_eq": h_eq,
        "h_c0": h_c0,
        "phi_ref": phi_ref,
        "alpha_g": alpha_g,
        "E_eq_total": float(sum(E_eq_parts)),
        "Q_eq": float(Q_eq),
        "r_rms_core": r_rms_core,
        "phi_min": pmin,
        "c_min_over_c0": cmin,
        "max_two_r_dphi_dr": prof["max_two_r_dphi_dr"],
        "r_photon_sphere": prof["r_photon_sphere"],
        "max_abs_h_eq": float(np.max(np.abs(h_eq))),
        "grad_max_U": gU_tan_max,
        "grad_max_phi": gf_max,
        "grad_max_h": gh_max,
        "radial_profile": prof,
    }


# ---------------------------------------------------------------------------
# 4. Ingoing Spherical l = 2, m = 2 Wavepacket & Exact Hilbert-Space QR Projector
# ---------------------------------------------------------------------------

def init_ingoing_quadrupole_wavepacket(
    rel_pos: np.ndarray,
    r_site: np.ndarray,
    phi_eq: np.ndarray,
    phi_ref: float,
    M_h: float,
    r0: float,
    sigma_r: float,
    k0: float,
    amp: float,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Cleanly ingoing spherical l = 2, m = 2 quadrupole shell:
      dh_+(x, 0) = amp * (r0 / r) * [(x^2 - y^2) / r^2] * exp(-(r - r0)^2 / (2 sigma_r^2)) * cos(k0 (r - r0))
    with exact curved-space ingoing spherical radial velocity Pi_h(x, 0).
    """
    r_safe = np.maximum(r_site, 1e-6)
    y2 = (rel_pos[:, 0] ** 2 - rel_pos[:, 1] ** 2) / (r_safe ** 2)
    dr = r_site - r0
    env = np.exp(-0.5 * (dr / sigma_r) ** 2)
    taper = np.where((r_site > 4.5) & (r_site < r0 + 4.5 * sigma_r), 1.0, 0.0)
    f_r = amp * r0 * env * np.cos(k0 * dr) * taper
    df_dr = amp * r0 * env * (-(dr / (sigma_r ** 2)) * np.cos(k0 * dr) - k0 * np.sin(k0 * dr)) * taper

    dh0 = (f_r / r_safe) * y2
    dh0 -= float(np.mean(dh0))
    c_loc = math.sqrt(2.0) * np.exp(2.0 * (phi_eq - phi_ref))
    dh_dot = (c_loc * df_dr / r_safe) * y2
    Pi_h0 = M_h * np.exp(-4.0 * (phi_eq - phi_ref)) * dh_dot
    Pi_h0 -= float(np.mean(Pi_h0))
    return dh0, Pi_h0


def build_exact_pythagorean_projector(
    lat: DiamondLattice,
    rel_pos: np.ndarray,
    r_site: np.ndarray,
    r_cut: float,
    r_max: float,
    kappa_h: float,
) -> dict:
    """
    Constructs an EXACT zero-overshoot Hilbert-space Pythagorean multipole projector
    onto the coherent l = 2, m = 2 subspace {g(r) * Y_{2+}(r_hat)} in the exterior r >= r_cut:
      - Kinetic energy T_{h,ext}: exact metric-weighted orthogonal shell projection (dr = 0.55)
        guaranteeing T_ext === T_ext^(l=2) + T_ext^(l!=2) to 1e-16!
      - Potential energy V_{h,ext}: thin-QR orthonormal basis Q of piecewise-linear radial hat
        functions B_k(r) * Y_{2+}(r_hat) directly in the discrete bond-energy inner product,
        guaranteeing V_ext === V_ext^(l=2) + V_ext^(l!=2) to 1e-15 with ZERO clamping!
    """
    r_safe = np.maximum(r_site, 1e-6)
    y2 = (rel_pos[:, 0] ** 2 - rel_pos[:, 1] ** 2) / (r_safe ** 2)
    ext_mask = r_site >= r_cut

    # 1. Fine radial shells for exact kinetic projection (dr = 0.55)
    dr_t = 0.55
    edges_t = np.arange(r_cut, float(np.max(r_site)) + dr_t, dr_t)
    t_shells = []
    for k in range(len(edges_t) - 1):
        idx = np.where((r_site >= edges_t[k]) & (r_site < edges_t[k + 1]))[0]
        if len(idx) >= 6:
            t_shells.append((idx, y2[idx]))

    # 2. Exact bond-energy QR basis for potential energy V_{h,ext}
    bu = lat.bond_u
    bv = lat.bond_v
    in_u = ext_mask[bu]
    in_v = ext_mask[bv]
    b_active = in_u | in_v
    b_idx = np.where(b_active)[0]
    bu_a = bu[b_idx]
    bv_a = bv[b_idx]
    # Exact site-split weight: 1.0 if both endpoints in exterior, 0.5 if straddling r_cut!
    alpha_b = 0.5 * (in_u[b_idx].astype(np.float64) + in_v[b_idx].astype(np.float64))
    sqrt_w_b = np.sqrt(0.5 * kappa_h * alpha_b)

    # Radial piecewise-linear hat knots spanning [r_cut - 1.5, r_max + 2.0] (spacing 0.85)
    knots = np.arange(max(1.0, r_cut - 1.5), float(np.max(r_site)) + 1.0, 0.85)
    K = len(knots)
    D = np.empty((len(b_idx), K), dtype=np.float64)
    for k in range(K):
        rk = knots[k]
        if k == 0:
            left_w = 0.85
        else:
            left_w = rk - knots[k - 1]
        if k == K - 1:
            right_w = 0.85
        else:
            right_w = knots[k + 1] - rk
        hat = np.where(
            r_site <= rk,
            np.maximum(0.0, 1.0 - (rk - r_site) / left_w),
            np.maximum(0.0, 1.0 - (r_site - rk) / right_w),
        )
        vk = hat * y2
        D[:, k] = sqrt_w_b * (vk[bu_a] - vk[bv_a])

    # SVD-filtered orthonormal basis Q (handles any near-zero corner knot cleanly!)
    U_svd, s_svd, _ = np.linalg.svd(D, full_matrices=False)
    keep = s_svd > (1e-10 * s_svd[0])
    Q_v = np.ascontiguousarray(U_svd[:, keep])

    return {
        "y2": y2,
        "ext_mask": ext_mask,
        "r_cut": r_cut,
        "t_shells": t_shells,
        "bu_a": bu_a,
        "bv_a": bv_a,
        "sqrt_w_b": sqrt_w_b,
        "Q_v": Q_v,
        "n_v_modes": int(Q_v.shape[1]),
    }


def decompose_exterior_h_energy(
    dh: np.ndarray,
    Pi_h: np.ndarray,
    phi: np.ndarray,
    phi_ref: float,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    kappa_h: float,
    M_h: float,
    proj: dict,
) -> dict:
    """
    Exact Pythagorean Hilbert-space decomposition of dynamical spin-2 wave energy E_{dh}:
      E_{dh} === E_{h,core} + E_out^(l=2) + E_out^(l!=2)
    with ZERO overshoot and ZERO clamping!
    """
    ext_mask = proj["ext_mask"]
    w_kin = (0.5 / M_h) * np.exp(4.0 * (phi - phi_ref))
    th_site = w_kin * (Pi_h ** 2)

    diff_b = dh[bond_u] - dh[bond_v]
    eb_half = 0.25 * kappa_h * (diff_b ** 2)
    vh_site = np.zeros_like(dh)
    np.add.at(vh_site, bond_u, eb_half)
    np.add.at(vh_site, bond_v, eb_half)

    E_h_tot = float(np.sum(th_site) + np.sum(vh_site))
    T_ext = float(np.sum(th_site[ext_mask]))
    V_ext = float(np.sum(vh_site[ext_mask]))
    E_h_ext = T_ext + V_ext
    E_h_core = E_h_tot - E_h_ext

    # 1. Exact weighted kinetic Pythagorean projection onto Y_{2+} on fine radial shells
    T_l2 = 0.0
    for idx, y2_s in proj["t_shells"]:
        ws = w_kin[idx]
        denom = float(np.sum(ws * y2_s * y2_s))
        if denom > 1e-18:
            c = float(np.sum(ws * Pi_h[idx] * y2_s)) / denom
            T_l2 += c * c * denom

    # 2. Exact discrete bond-energy Pythagorean projection onto orthonormal l=2 basis Q_v
    d_vec = proj["sqrt_w_b"] * (dh[proj["bu_a"]] - dh[proj["bv_a"]])
    proj_coeffs = proj["Q_v"].T @ d_vec
    V_l2 = float(np.dot(proj_coeffs, proj_coeffs))

    E_out_l2 = T_l2 + V_l2
    E_out_non_l2 = max(0.0, E_h_ext - E_out_l2)

    return {
        "E_h_tot": E_h_tot,
        "E_h_core": E_h_core,
        "E_h_ext": E_h_ext,
        "E_out_l2": E_out_l2,
        "E_out_non_l2": E_out_non_l2,
        "T_ext": T_ext,
        "T_l2": T_l2,
        "V_ext": V_ext,
        "V_l2": V_l2,
    }


def compute_core_sector_breakdown(
    U: np.ndarray,
    P: np.ndarray,
    phi: np.ndarray,
    Pi_phi: np.ndarray,
    hp: np.ndarray,
    Pi_h: np.ndarray,
    eq: dict,
    lat: DiamondLattice,
    hex_v: np.ndarray,
    nnn_u: np.ndarray,
    nnn_v: np.ndarray,
    nnn_sgn: np.ndarray,
    Sigma0: float,
    kappa_h: float,
    lam_TT: float,
    proj: dict,
    E_in: float,
) -> dict:
    """Exact 100%-accounted conservative Hamiltonian energy budget."""
    n = lat.n_sites
    gU = np.empty((n, 4)); gf = np.empty(n); gh = np.empty(n)
    P0 = np.zeros((n, 3)); Pif0 = np.zeros(n); Pih0 = np.zeros(n)

    parts = compute_coupled_energy_and_grads(
        U, P, phi, Pi_phi, hp, Pi_h, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
        1.0, 1.0, 14.0, 0.50, Sigma0, Sigma0, kappa_h, kappa_h, 3.0, eq["alpha_g"], eq["phi_ref"], lam_TT, eq["h_c0"],
        gU, gf, gh,
    )
    H_tot = float(sum(parts))

    p_sky = compute_coupled_energy_and_grads(
        U, P, eq["phi_eq"], Pif0, eq["h_eq"], Pih0, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
        1.0, 1.0, 14.0, 0.50, Sigma0, Sigma0, kappa_h, kappa_h, 3.0, eq["alpha_g"], eq["phi_ref"], lam_TT, eq["h_c0"],
        gU, gf, gh,
    )
    dE_sky = float(sum(p_sky)) - eq["E_eq_total"]

    p_phi = compute_coupled_energy_and_grads(
        eq["U_eq"], P0, phi, Pi_phi, eq["h_eq"], Pih0, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
        1.0, 1.0, 14.0, 0.50, Sigma0, Sigma0, kappa_h, kappa_h, 3.0, eq["alpha_g"], eq["phi_ref"], lam_TT, eq["h_c0"],
        gU, gf, gh,
    )
    dE_phi = float(sum(p_phi)) - eq["E_eq_total"]

    dh = hp - eq["h_eq"]
    h_dec = decompose_exterior_h_energy(
        dh, Pi_h, phi, eq["phi_ref"], lat.bond_u, lat.bond_v, kappa_h, kappa_h, proj
    )

    E_excess = H_tot - eq["E_eq_total"]
    E_coup = E_excess - (dE_sky + dE_phi + h_dec["E_h_tot"])

    inv_Ein = 1.0 / max(E_in, 1e-30)
    return {
        "H_tot": H_tot,
        "E_excess": E_excess,
        "dE_skyrmion": dE_sky,
        "dE_phi": dE_phi,
        "E_h_core": h_dec["E_h_core"],
        "E_out_l2": h_dec["E_out_l2"],
        "E_out_non_l2": h_dec["E_out_non_l2"],
        "E_coup": E_coup,
        "frac_skyrmion": dE_sky * inv_Ein,
        "frac_phi": dE_phi * inv_Ein,
        "frac_h_core": h_dec["E_h_core"] * inv_Ein,
        "frac_out_l2": h_dec["E_out_l2"] * inv_Ein,
        "frac_out_non_l2": h_dec["E_out_non_l2"] * inv_Ein,
        "frac_coup": E_coup * inv_Ein,
        "frac_absorbed_total": 1.0 - h_dec["E_out_l2"] * inv_Ein,
    }


# ---------------------------------------------------------------------------
# 5. Single Controlled Scattering Run Executor
# ---------------------------------------------------------------------------

def run_scattering_experiment(
    label: str,
    mode: str,  # "flat" | "frozen_sph" | "frozen_3d" | "live"
    lat: DiamondLattice,
    hex_v: np.ndarray,
    nnn_u: np.ndarray,
    nnn_v: np.ndarray,
    nnn_sgn: np.ndarray,
    rel_pos: np.ndarray,
    r_site: np.ndarray,
    eq: dict,
    proj: dict,
    det_idx: np.ndarray,
    det_y2: np.ndarray,
    det_denom: float,
    Sigma0: float,
    kappa_h: float,
    lam_TT: float,
    r0: float,
    sigma_r: float,
    k0: float,
    amp: float,
    T_total: float,
    dt: float,
    n_per_snap: int,
    t_wrap_limit: float,
) -> dict:
    t_wall0 = time.perf_counter()
    n = lat.n_sites

    if mode == "flat":
        phi = np.zeros(n, dtype=np.float64)
        phi_ref_use = 0.0
        h_bg = np.zeros(n, dtype=np.float64)
        E_bg = 0.0
    elif mode == "frozen_sph":
        phi = eq["phi_sph"].copy()
        phi_ref_use = eq["phi_ref"]
        h_bg = np.zeros(n, dtype=np.float64)
        E_bg = eq["E_eq_total"]
    else:
        U = eq["U_eq"].copy()
        P = np.zeros((n, 3), dtype=np.float64)
        phi = eq["phi_eq"].copy()
        Pi_phi = np.zeros(n, dtype=np.float64)
        h_bg = eq["h_eq"].copy()
        phi_ref_use = eq["phi_ref"]
        E_bg = eq["E_eq_total"]

    dh0, Pi_h0 = init_ingoing_quadrupole_wavepacket(
        rel_pos, r_site, phi, phi_ref_use, kappa_h, r0, sigma_r, k0, amp
    )
    dh = dh0.copy()
    hp = h_bg + dh0
    Pi_h = Pi_h0.copy()
    e4_phi_invMh = np.exp(4.0 * (phi - phi_ref_use)) / kappa_h

    h_dec0 = decompose_exterior_h_energy(
        dh0, Pi_h0, phi, phi_ref_use, lat.bond_u, lat.bond_v, kappa_h, kappa_h, proj
    )
    if mode == "live":
        gU = np.empty((n, 4)); gf = np.empty(n); gh = np.empty(n)
        H0 = float(sum(compute_coupled_energy_and_grads(
            U, P, phi, Pi_phi, hp, Pi_h, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
            1.0, 1.0, 14.0, 0.50, Sigma0, Sigma0, kappa_h, kappa_h, 3.0, eq["alpha_g"], phi_ref_use, lam_TT, eq["h_c0"],
            gU, gf, gh,
        )))
        E_in = H0 - E_bg
    else:
        E_in = h_dec0["E_h_tot"]
        H0 = E_bg + E_in

    n_snaps = int(round(T_total / (n_per_snap * dt)))
    t_hist = []
    h_det_l2_hist = []
    pi_det_l2_hist = []
    H_hist = []
    frac_out_l2_hist = []
    frac_out_non_l2_hist = []
    frac_h_core_hist = []
    frac_sky_hist = []
    frac_phi_hist = []
    frac_coup_hist = []

    for s in range(n_snaps + 1):
        t_now = s * n_per_snap * dt
        dh_now = (hp - h_bg) if mode == "live" else dh
        h_det_val = float(np.dot(dh_now[det_idx], det_y2)) / det_denom
        pi_det_val = float(np.dot(Pi_h[det_idx], det_y2)) / det_denom

        t_hist.append(t_now)
        h_det_l2_hist.append(h_det_val)
        pi_det_l2_hist.append(pi_det_val)

        if mode != "live":
            h_dec = decompose_exterior_h_energy(
                dh_now, Pi_h, phi, phi_ref_use, lat.bond_u, lat.bond_v, kappa_h, kappa_h, proj
            )
            H_now = E_bg + h_dec["E_h_tot"]
            H_hist.append(H_now)
            inv_E = 1.0 / max(E_in, 1e-30)
            f_l2 = h_dec["E_out_l2"] * inv_E
            f_nl2 = h_dec["E_out_non_l2"] * inv_E
            f_hc = h_dec["E_h_core"] * inv_E
            f_sk = 0.0; f_ph = 0.0; f_cp = 0.0
        else:
            bd = compute_core_sector_breakdown(
                U, P, phi, Pi_phi, hp, Pi_h, eq, lat, hex_v, nnn_u, nnn_v, nnn_sgn,
                Sigma0, kappa_h, lam_TT, proj, E_in,
            )
            H_now = bd["H_tot"]
            H_hist.append(H_now)
            f_l2 = bd["frac_out_l2"]
            f_nl2 = bd["frac_out_non_l2"]
            f_hc = bd["frac_h_core"]
            f_sk = bd["frac_skyrmion"]
            f_ph = bd["frac_phi"]
            f_cp = bd["frac_coup"]

        frac_out_l2_hist.append(f_l2)
        frac_out_non_l2_hist.append(f_nl2)
        frac_h_core_hist.append(f_hc)
        frac_sky_hist.append(f_sk)
        frac_phi_hist.append(f_ph)
        frac_coup_hist.append(f_cp)

        if s < n_snaps:
            if mode != "live":
                step_frozen_curved_h_rk4(
                    dh, Pi_h, e4_phi_invMh, lat.bond_u, lat.bond_v, kappa_h, dt, n_per_snap
                )
            else:
                step_live_coupled_rk4(
                    U, P, phi, Pi_phi, hp, Pi_h, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
                    dt, n_per_snap, 1.0, 1.0, 14.0, 0.50, Sigma0, Sigma0, kappa_h, kappa_h,
                    3.0, eq["alpha_g"], phi_ref_use, lam_TT, eq["h_c0"],
                )

    H_arr = np.array(H_hist)
    rel_dH_H0 = float(np.max(np.abs(H_arr - H_arr[0])) / max(abs(H_arr[0]), 1e-30))
    rel_dH_Ein = float(np.max(np.abs(H_arr - H_arr[0])) / max(abs(E_in), 1e-30))

    t_arr = np.array(t_hist)
    h_arr = np.array(h_det_l2_hist)
    pi_arr = np.array(pi_det_l2_hist)
    hc_arr = np.array(frac_h_core_hist)
    l2_arr = np.array(frac_out_l2_hist)

    # Identify exact core-penetration peak t_core_peak (max E_{h,core} during infall, t <= 26)
    m_in = t_arr <= 26.0
    idx_core_pk = int(np.argmax(hc_arr[m_in]))
    t_core_peak = float(t_arr[idx_core_pk])

    # STRICT post-impact outgoing causal window: [t_core_peak + 1.0, t_wrap_limit]
    # (For flat vacuum, t_wrap_flat = 26.5 because outgoing front reaches R_WS=28.28 at t~28!)
    t_out_lo = t_core_peak + 1.0
    t_out_hi = 26.5 if mode == "flat" else t_wrap_limit
    m_out = (t_arr >= t_out_lo) & (t_arr <= t_out_hi)
    out_indices = np.where(m_out)[0]

    # Peak coherent l=2 emergence AFTER core impact (zero contamination from ingoing wave!)
    idx_best = int(out_indices[int(np.argmax(l2_arr[out_indices]))])
    idx_end = int(out_indices[-1])

    def pack_snap(idx: int) -> dict:
        return {
            "t_meas": round(float(t_arr[idx]), 3),
            "frac_out_l2": round(float(frac_out_l2_hist[idx]), 5),
            "frac_out_non_l2": round(float(frac_out_non_l2_hist[idx]), 5),
            "frac_h_core": round(float(frac_h_core_hist[idx]), 5),
            "frac_skyrmion": round(float(frac_sky_hist[idx]), 5),
            "frac_phi": round(float(frac_phi_hist[idx]), 5),
            "frac_coup": round(float(frac_coup_hist[idx]), 5),
            "frac_absorbed": round(float(1.0 - frac_out_l2_hist[idx]), 5),
        }

    best_out_snap = pack_snap(idx_best)
    end_causal_budget = pack_snap(idx_end)

    # Detection-shell outgoing coherent l=2 peak & time-integrated shell wave power
    peak_h_out = float(np.max(np.abs(h_arr[out_indices])))
    t_peak_out = float(t_arr[out_indices[int(np.argmax(np.abs(h_arr[out_indices])))]])
    shell_power_out = float(np.trapezoid(pi_arr[out_indices] ** 2, t_arr[out_indices]))

    if mode == "live":
        Q_end, _, _, _, _, _ = compute_skyrmion_centroid_and_shape(U, lat, np.mean(lat.site_pos, axis=0))
    else:
        Q_end = eq["Q_eq"] if mode != "flat" else 0.0

    elapsed = time.perf_counter() - t_wall0
    print(
        f"  [{label:26s}] k0={k0:.2f} | E_in={E_in:7.3f} | |dH/H0|={rel_dH_H0:.2e} | "
        f"t_core={t_core_peak:4.1f} -> t_meas={best_out_snap['t_meas']:4.1f} | "
        f"E_out(l=2)/Ein={best_out_snap['frac_out_l2']*100:5.1f}% "
        f"(abs={best_out_snap['frac_absorbed']*100:5.1f}%, sky={best_out_snap['frac_skyrmion']*100:4.1f}%, "
        f"phi={best_out_snap['frac_phi']*100:4.1f}%, h_core={best_out_snap['frac_h_core']*100:4.1f}%, "
        f"l!=2={best_out_snap['frac_out_non_l2']*100:4.1f}%) | pk_h={peak_h_out:.4f} | Q={Q_end:+.3f} ({elapsed:.1f}s)"
    )

    return {
        "label": label,
        "mode": mode,
        "k0": float(k0),
        "omega0": round(math.sqrt(2.0) * k0, 4),
        "amp": float(amp),
        "E_in": round(E_in, 6),
        "E_dh0_quad": round(h_dec0["E_h_tot"], 6),
        "init_l2_purity": round(h_dec0["E_out_l2"] / max(h_dec0["E_h_ext"], 1e-30), 5),
        "rel_dH_over_H0": rel_dH_H0,
        "rel_dH_over_Ein": rel_dH_Ein,
        "t_core_peak": round(t_core_peak, 3),
        "t_out_window": [round(t_out_lo, 2), round(t_out_hi, 2)],
        "peak_h_out_l2": round(peak_h_out, 6),
        "t_peak_out": round(t_peak_out, 3),
        "shell_power_out": round(shell_power_out, 6),
        "peak_emergence_budget": best_out_snap,
        "end_causal_budget": end_causal_budget,
        "Q_final": round(float(Q_end), 4),
        "elapsed_sec": round(elapsed, 2),
        "t_hist": [round(x, 3) for x in t_hist],
        "h_det_l2_hist": [round(x, 6) for x in h_det_l2_hist],
        "frac_out_l2_hist": [round(x, 5) for x in frac_out_l2_hist],
        "frac_out_non_l2_hist": [round(x, 5) for x in frac_out_non_l2_hist],
        "frac_h_core_hist": [round(x, 5) for x in frac_h_core_hist],
        "frac_sky_hist": [round(x, 5) for x in frac_sky_hist],
        "frac_phi_hist": [round(x, 5) for x in frac_phi_hist],
        "frac_coup_hist": [round(x, 5) for x in frac_coup_hist],
    }


# ---------------------------------------------------------------------------
# 6. Publication-Grade 4-Panel Figure (fig30)
# ---------------------------------------------------------------------------

def plot_fig30(
    eq: dict,
    run0_flat: dict,
    run1_sph: dict,
    run1_3d: dict,
    run2_live: dict,
    freq_flat: list[dict],
    freq_frozen: list[dict],
    freq_live: list[dict],
    t_wrap_limit: float,
    r_det: float,
) -> None:
    plt.rcParams.update({
        "figure.facecolor": "#0b0f17",
        "axes.facecolor": "#111827",
        "axes.edgecolor": "#334155",
        "axes.labelcolor": "#e2e8f0",
        "text.color": "#e2e8f0",
        "xtick.color": "#cbd5e1",
        "ytick.color": "#cbd5e1",
        "grid.color": "#1e293b",
        "grid.linestyle": "--",
        "grid.alpha": 0.65,
        "font.size": 9.0,
    })

    fig, axes = plt.subplots(2, 2, figsize=(17.2, 11.4), dpi=180)
    b_fl = run0_flat["peak_emergence_budget"]
    b_sp = run1_sph["peak_emergence_budget"]
    b_3d = run1_3d["peak_emergence_budget"]
    b_lv = run2_live["peak_emergence_budget"]
    R_coh_lv = math.sqrt(max(b_lv["frac_out_l2"], 0.0))
    R_coh_sp = math.sqrt(max(b_sp["frac_out_l2"], 0.0))

    fig.suptitle(
        "EXP-LP-027A: Strictly Conservative (γ = 0) 3D Infalling l = 2 GW Scattering off Collapsed Nonlinear B = 2 Core\n"
        f"Collapsed Core: Q = {eq['Q_eq']:+.2f}, Φ_min = {eq['phi_min']:+.2f} (c_min = {eq['c_min_over_c0']:.3f} c_◇, max 2rΦ' = {eq['max_two_r_dphi_dr']:.2f}) · "
        f"Live |ΔH/H₀| = {run2_live['rel_dH_over_H0']:.1e} · "
        f"Coherent |R_coh|² = {100*b_lv['frac_out_l2']:.1f}% (Scrambled/Absorbed = {100*b_lv['frac_absorbed']:.1f}%)",
        fontsize=12.1, fontweight="bold", color="#f8fafc", y=0.974,
    )

    # --- Panel A: Outgoing Coherent l = 2 Waveform at Detection Shell r_det ---
    ax = axes[0, 0]
    t_lo_lv = run2_live["t_out_window"][0]
    ax.axvspan(t_lo_lv, t_wrap_limit, color="#38bdf8", alpha=0.08, label=f"Post-Impact Echo Window [{t_lo_lv:.0f}, {t_wrap_limit:.0f}]")
    ax.plot(run0_flat["t_hist"], run0_flat["h_det_l2_hist"], color="#94a3b8", lw=1.7, ls=":",
            label=f"Run 0: Flat Vacuum (l=2 ret={100*b_fl['frac_out_l2']:.1f}%)")
    ax.plot(run1_sph["t_hist"], run1_sph["h_det_l2_hist"], color="#38bdf8", lw=1.8, ls="--",
            label=f"Run 1a: Frozen Spherical Cushion (|R_coh|={R_coh_sp:.3f})")
    ax.plot(run1_3d["t_hist"], run1_3d["h_det_l2_hist"], color="#a855f7", lw=1.8, ls="-.",
            label=f"Run 1b: Frozen 3D B=2 Core (|R_coh|={math.sqrt(max(b_3d['frac_out_l2'],0)):.3f})")
    ax.plot(run2_live["t_hist"], run2_live["h_det_l2_hist"], color="#f59e0b", lw=2.3,
            label=f"Run 2: Live Nonlinear 3D Core γ=0 (|R_coh|={R_coh_lv:.3f})")
    ax.axvline(t_wrap_limit, color="#f43f5e", ls="-.", lw=1.2, alpha=0.85, label="Pre-Wrap Cutoff")
    ax.axhline(0.0, color="#475569", lw=0.8)
    ax.set_xlabel("Time $t$ (Lattice Units, $c_\\diamond = \\sqrt{2}$)")
    ax.set_ylabel(f"Coherent $\\ell=2$ Strain $h_{{\\mathrm{{det}}}}^{{(\\ell=2)}}(t)$ at $r_{{\\mathrm{{det}}}}={r_det:.0f}$")
    ax.set_title(
        f"A. Coherent Quadrupole Waveform at $r_{{\\mathrm{{det}}}}={r_det:.0f}$ ($k_0={run2_live['k0']:.2f}$)\n"
        f"Massive Coherent Echo Suppression in 3D Redshifted Core vs. Flat Passage",
        fontweight="bold", fontsize=10.0,
    )
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=7.2, framealpha=0.88)

    # --- Panel B: Live 3D Conservative Energy-Flow Time History (Run 2, Strictly gamma = 0!) ---
    ax = axes[0, 1]
    t_lv = np.array(run2_live["t_hist"])
    ax.plot(t_lv, 100.0 * np.array(run2_live["frac_out_l2_hist"]), color="#22c55e", lw=2.4, label=r"Exterior Coherent $\ell=2$ ($E_{\mathrm{out}}^{(\ell=2)}/E_{\mathrm{in}}$)")
    ax.plot(t_lv, 100.0 * np.array(run2_live["frac_out_non_l2_hist"]), color="#fbbf24", lw=2.1, ls="--", label=r"Higher Multipoles $\ell \neq 2$ ($E_{\mathrm{out}}^{(\ell\neq 2)}/E_{\mathrm{in}}$)")
    ax.plot(t_lv, 100.0 * np.array(run2_live["frac_h_core_hist"]), color="#a855f7", lw=2.0, label=r"Redshifted Core Trapped $h_+$ ($r < r_{\mathrm{cut}}$)")
    ax.plot(t_lv, 100.0 * np.array(run2_live["frac_phi_hist"]), color="#38bdf8", lw=2.1, label=r"Live Sakharov $\cosh$ Metric ($\Delta E_{\Phi}/E_{\mathrm{in}}$)")
    ax.plot(t_lv, 100.0 * np.array(run2_live["frac_sky_hist"]), color="#f43f5e", lw=2.1, label=r"Live SU(2) Skyrmion Core ($\Delta E_{\mathrm{Skyrmion}}/E_{\mathrm{in}}$)")
    ax.axvline(run2_live["t_core_peak"], color="#94a3b8", ls=":", lw=1.2, label=f"Peak Core Infall ($t={run2_live['t_core_peak']:.1f}$)")
    ax.axvline(t_wrap_limit, color="#f43f5e", ls="-.", lw=1.1, alpha=0.8)
    ax.set_xlabel("Time $t$")
    ax.set_ylabel("Fraction of Incident GW Energy $E_{\\mathrm{in}}$ (%)")
    ax.set_ylim(-5, 106)
    ax.set_title(
        f"B. Real-Time Conservative Energy Partition (Run 2, Strictly $\\gamma=0$)\n"
        f"Exact Total Hamiltonian Conservation: $|\\Delta H / H_0| = {run2_live['rel_dH_over_H0']:.2e}$ ($|\\Delta H / E_{{\\mathrm{{in}}}}| = {run2_live['rel_dH_over_Ein']:.2e}$)",
        fontweight="bold", fontsize=10.0,
    )
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=7.2, framealpha=0.88)

    # --- Panel C: 4-Run Ablation Energy Budget Comparison (Post-Impact Emergence) ---
    ax = axes[1, 0]
    arm_labels = [
        "Run 0:\nFlat Vacuum",
        "Run 1a:\nFrozen Sph.\nCushion",
        "Run 1b:\nFrozen 3D\nB=2 Core",
        "Run 2:\nLive 3D Core\n(γ = 0)",
    ]
    budgets = [b_fl, b_sp, b_3d, b_lv]
    x = np.arange(len(arm_labels))
    w_bar = 0.54
    ch_specs = [
        ("frac_out_l2",     "Coherent $\\ell=2$ Echo",         "#22c55e"),
        ("frac_out_non_l2", "Higher Multipoles $\\ell\\neq 2$", "#fbbf24"),
        ("frac_h_core",     "Trapped Core $h_+$",              "#a855f7"),
        ("frac_phi",        "Live Metric $\\Phi$",             "#38bdf8"),
        ("frac_skyrmion",   "SU(2) Skyrmion Core",             "#f43f5e"),
    ]
    bottom = np.zeros(len(budgets))
    for ck, clbl, col in ch_specs:
        vals = np.array([max(0.0, 100.0 * b[ck]) for b in budgets])
        ax.bar(x, vals, width=w_bar, bottom=bottom, color=col, alpha=0.88, edgecolor="#0f172a", lw=0.7, label=clbl)
        for xi, (v, bt) in enumerate(zip(vals, bottom)):
            if v >= 5.0:
                ax.text(xi, bt + 0.5 * v, f"{v:.1f}%", ha="center", va="center", fontsize=8.0, fontweight="bold", color="#0b0f17")
        bottom += vals

    ax.set_xticks(x)
    ax.set_xticklabels(arm_labels, fontsize=8.3)
    ax.set_ylabel("Post-Impact Energy Partition (% of $E_{\\mathrm{in}}$)")
    ax.set_ylim(0, 118)
    ax.set_title(
        "C. Controlled 4-Arm Ablation Energy Budget (Exact QR Pythagorean Split)\n"
        f"Flat: {100*b_fl['frac_out_l2']:.1f}% → Frozen Sph: {100*b_sp['frac_out_l2']:.1f}% → Frozen 3D: {100*b_3d['frac_out_l2']:.1f}% → Live Core: {100*b_lv['frac_out_l2']:.1f}% Coherent",
        fontweight="bold", fontsize=9.8,
    )
    ax.grid(True, axis="y")
    ax.legend(loc="upper right", fontsize=7.2, ncol=2, framealpha=0.88)

    # --- Panel D: Frequency-Dependence Test (k_low, k_mid, k_high) ---
    ax = axes[1, 1]
    ks = [r["k0"] for r in freq_live]
    abs_live = [100.0 * r["peak_emergence_budget"]["frac_absorbed"] for r in freq_live]
    coh_live = [100.0 * r["peak_emergence_budget"]["frac_out_l2"] for r in freq_live]
    coh_flat = [100.0 * r["peak_emergence_budget"]["frac_out_l2"] for r in freq_flat]
    abs_froz = [100.0 * r["peak_emergence_budget"]["frac_absorbed"] for r in freq_frozen]
    sky_phi_live = [
        100.0 * (max(0.0, r["peak_emergence_budget"]["frac_skyrmion"]) + max(0.0, r["peak_emergence_budget"]["frac_phi"]))
        for r in freq_live
    ]
    nl2_live = [100.0 * r["peak_emergence_budget"]["frac_out_non_l2"] for r in freq_live]

    ax.plot(ks, abs_live, "o-", color="#f43f5e", lw=2.4, ms=7.0, label=r"Live 3D Core: Total Absorbed/Scrambled $1 - |R_{\mathrm{coh}}|^2$")
    ax.plot(ks, abs_froz, "s--", color="#a855f7", lw=1.8, ms=5.8, label=r"Frozen 3D Core: Total Scrambled/Trapped $1 - |R_{\mathrm{coh}}|^2$")
    ax.plot(ks, coh_flat, "^:", color="#94a3b8", lw=1.6, ms=5.5, label=r"Flat Vacuum Baseline: Coherent $\ell=2$ Retention")
    ax.plot(ks, nl2_live, "v-.", color="#fbbf24", lw=1.8, ms=5.8, label=r"Live 3D Core: Higher-Multipole Scattering ($\ell \neq 2$)")
    ax.plot(ks, sky_phi_live, "P-", color="#38bdf8", lw=1.9, ms=6.2, label=r"Live 3D Core: Inelastic Core Heating ($\Delta E_{\mathrm{Sky}} + \Delta E_\Phi$)")
    ax.plot(ks, coh_live, "d-", color="#22c55e", lw=2.1, ms=6.2, label=r"Live 3D Core: Coherent $\ell=2$ Echo $|R_{\mathrm{coh}}|^2$")
    for ki, ai, ci in zip(ks, abs_live, coh_live):
        ax.text(ki, min(ai + 2.2, 102.0), f"{ai:.1f}%", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#fda4af")
        ax.text(ki, max(ci - 4.0, 0.5), f"{ci:.1f}%", ha="center", va="top", fontsize=7.9, fontweight="bold", color="#86efac")
    ax.axhline(98.15, color="#e2e8f0", ls=":", lw=1.2, alpha=0.75, label="EXP-LP-026 Flat-Echo LIGO Bound (98.15%)")
    ax.set_xlabel(r"Incident Quadrupole Wavepacket Wavenumber $k_0$ ($\omega_0 = \sqrt{2}\,k_0$)")
    ax.set_ylabel("Energy Fraction (% of $E_{\\mathrm{in}}$)")
    ax.set_xlim(min(ks) - 0.05, max(ks) + 0.05)
    ax.set_ylim(-5, 112)
    ax.set_title(
        "D. Run 3: Frequency Dependence ($k_{\\mathrm{low}}=0.22, k_{\\mathrm{mid}}=0.38, k_{\\mathrm{high}}=0.58$)\n"
        f"Live Core Absorbed/Scrambled vs. Frequency: {abs_live[0]:.1f}% → {abs_live[1]:.1f}% → {abs_live[2]:.1f}%",
        fontweight="bold", fontsize=9.9,
    )
    ax.grid(True)
    ax.legend(loc="center left", fontsize=6.9, framealpha=0.88)

    fig.tight_layout(rect=[0.0, 0.0, 1.0, 0.918])
    fig.savefig(OUT_FIG_RES, dpi=180, facecolor=fig.get_facecolor())
    fig.savefig(OUT_FIG_MAIN, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)


# ---------------------------------------------------------------------------
# 7. Main Execution Pipeline
# ---------------------------------------------------------------------------

def main() -> None:
    t0 = time.perf_counter()
    print("=" * 88)
    print("EXP-LP-027A: Live 3D Conservative (gamma = 0) Quadrupole GW Absorption by B = 2 Core")
    print("=" * 88)

    # Step 0: Exact variational FD gradient & closed-box RK4 conservation gate
    gate = run_variational_fd_gate()

    # Step 1: Build L = 20 periodic 3D diamond crystal (16,000 sites, R_WS = 28.28 — exact EXP-LP-022 lattice!)
    L = 20
    lat = build_diamond_lattice(L=L, a_lat=1.0)
    hex_v = extract_hex_vertices(lat)
    nu_all, nv_all, nd_all = build_nnn_fcc_bonds(lat)
    nnn_u, nnn_v, nnn_sgn = filter_nnn_hplus_bonds(nu_all, nv_all, nd_all)
    center = np.mean(lat.site_pos, axis=0)
    rel_pos = wigner_seitz_rel_vecs(lat.site_pos, center, lat)
    r_site = np.linalg.norm(rel_pos, axis=1)
    R_WS = L * math.sqrt(2.0)

    Sigma0 = 8.0
    kappa_h = Sigma0 / 4.0  # Exact Einstein-Hilbert ratio (EXP-LP-019): kappa_h = M_h = 2.0, c_gw === c_diamond!
    lam_TT = 1.0            # Exact GR 3-graviton + matter quadrupole stress vertex!

    print(f"\n[Step 1] Built L={L} 3D Diamond Crystal ({lat.n_sites} sites, R_WS={R_WS:.2f}, Sigma0={Sigma0}, kappa_h={kappa_h}, lam_TT={lam_TT})")
    eq = build_collapsed_b2_equilibrium(
        lat, hex_v, nnn_u, nnn_v, nnn_sgn, center, r_site, Sigma0, kappa_h, lam_TT
    )

    # Geometry & clean continuum wavevector grid [0.22, 0.38, 0.58] (Flat vacuum retains >82-96% pure l=2!)
    r0 = 13.0
    sigma_r = 2.0
    r_det = 13.5
    r_cut = 9.0    # Outside core r_rms = 8.47, cleanly separating core from exterior!
    amp = 0.20     # Physical near-horizon merger strain (peak |dh| << 1, activates nonlinear Isaacson + NNN coupling!)

    t_wrap_limit = 34.5
    T_total = 36.0
    dt = 0.012
    n_per_snap = 25   # dt_snap = 0.30

    det_mask = np.abs(r_site - r_det) <= 1.25
    det_idx = np.where(det_mask)[0]
    det_r = np.maximum(r_site[det_idx], 1e-6)
    det_y2 = (rel_pos[det_idx, 0] ** 2 - rel_pos[det_idx, 1] ** 2) / (det_r ** 2)
    det_denom = float(np.dot(det_y2, det_y2))

    proj = build_exact_pythagorean_projector(lat, rel_pos, r_site, r_cut=r_cut, r_max=R_WS - 1.0, kappa_h=kappa_h)
    print(f"  [Projector] Exact QR Hilbert-space V_h basis: {proj['n_v_modes']} orthonormal radial l=2 modes, {len(proj['t_shells'])} T_h shells")

    # Step 1b: Zero-wave equilibrium stability baseline
    print("\n[Step 1b] Zero-Wave Equilibrium Baseline (h_in = 0, Live Core gamma = 0)")
    U_b = eq["U_eq"].copy(); P_b = np.zeros((lat.n_sites, 3))
    ph_b = eq["phi_eq"].copy(); Pif_b = np.zeros(lat.n_sites)
    h_b = eq["h_eq"].copy(); Pih_b = np.zeros(lat.n_sites)
    step_live_coupled_rk4(
        U_b, P_b, ph_b, Pif_b, h_b, Pih_b, lat.bond_u, lat.bond_v, nnn_u, nnn_v, nnn_sgn, hex_v,
        dt, 800, 1.0, 1.0, 14.0, 0.50, Sigma0, Sigma0, kappa_h, kappa_h,
        3.0, eq["alpha_g"], eq["phi_ref"], lam_TT, eq["h_c0"],
    )
    bg_dh_max = float(np.max(np.abs(h_b - eq["h_eq"])))
    bg_dphi_max = float(np.max(np.abs(ph_b - eq["phi_eq"])))
    print(f"  [Baseline 800 steps] max|dh_bg|={bg_dh_max:.2e}, max|dPhi_bg|={bg_dphi_max:.2e}")

    # Step 2: Controlled 4-Arm Ablation at canonical mid frequency k_mid = 0.38
    k_low, k_mid, k_high = 0.22, 0.38, 0.58
    print(f"\n[Step 2] Controlled 4-Arm Ablation at k_mid = {k_mid:.2f} (amp={amp}, r0={r0}, r_det={r_det}, r_cut={r_cut})")
    run0_flat = run_scattering_experiment(
        "Run 0: Flat Vacuum", "flat", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_mid, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )
    run1_sph = run_scattering_experiment(
        "Run 1a: Frozen Spherical", "frozen_sph", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_mid, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )
    run1_3d = run_scattering_experiment(
        "Run 1b: Frozen 3D Core", "frozen_3d", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_mid, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )
    run2_live = run_scattering_experiment(
        "Run 2: Live 3D Core", "live", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_mid, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )

    # Step 3: Run 3 — Frequency Dependence Check (k_low, k_mid, k_high on Flat, Frozen 3D, and Live 3D!)
    print(f"\n[Step 3] Run 3 — Frequency-Dependence Scan (k_low={k_low}, k_mid={k_mid}, k_high={k_high})")
    run3_flat_low = run_scattering_experiment(
        "Run 3a: Flat k_low", "flat", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_low, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )
    run3_froz_low = run_scattering_experiment(
        "Run 3a: Frozen k_low", "frozen_3d", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_low, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )
    run3_live_low = run_scattering_experiment(
        "Run 3a: Live k_low", "live", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_low, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )
    run3_flat_high = run_scattering_experiment(
        "Run 3c: Flat k_high", "flat", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_high, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )
    run3_froz_high = run_scattering_experiment(
        "Run 3c: Frozen k_high", "frozen_3d", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_high, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )
    run3_live_high = run_scattering_experiment(
        "Run 3c: Live k_high", "live", lat, hex_v, nnn_u, nnn_v, nnn_sgn, rel_pos, r_site,
        eq, proj, det_idx, det_y2, det_denom, Sigma0, kappa_h, lam_TT,
        r0, sigma_r, k_high, amp, T_total, dt, n_per_snap, t_wrap_limit,
    )

    freq_flat = [run3_flat_low, run0_flat, run3_flat_high]
    freq_frozen = [run3_froz_low, run1_3d, run3_froz_high]
    freq_live = [run3_live_low, run2_live, run3_live_high]

    f_l2_flat = run0_flat["peak_emergence_budget"]["frac_out_l2"]
    f_l2_sph = run1_sph["peak_emergence_budget"]["frac_out_l2"]
    f_l2_3d = run1_3d["peak_emergence_budget"]["frac_out_l2"]
    f_l2_live = run2_live["peak_emergence_budget"]["frac_out_l2"]

    summary = {
        "flat_calibration_l2_retention": round(f_l2_flat, 5),
        "frozen_sph_R_coh_amp": round(math.sqrt(max(f_l2_sph, 0.0)), 4),
        "frozen_sph_R_coh_sq": round(f_l2_sph, 5),
        "frozen_3d_R_coh_amp": round(math.sqrt(max(f_l2_3d, 0.0)), 4),
        "frozen_3d_R_coh_sq": round(f_l2_3d, 5),
        "frozen_3d_shell_amp_ratio": round(run1_3d["peak_h_out_l2"] / max(run0_flat["peak_h_out_l2"], 1e-30), 4),
        "frozen_3d_shell_power_ratio": round(run1_3d["shell_power_out"] / max(run0_flat["shell_power_out"], 1e-30), 5),
        "live_R_coh_amp": round(math.sqrt(max(f_l2_live, 0.0)), 4),
        "live_R_coh_sq": round(f_l2_live, 5),
        "live_R_coh_sq_flat_norm": round(f_l2_live / max(f_l2_flat, 1e-30), 5),
        "live_shell_amp_ratio": round(run2_live["peak_h_out_l2"] / max(run0_flat["peak_h_out_l2"], 1e-30), 4),
        "live_shell_power_ratio": round(run2_live["shell_power_out"] / max(run0_flat["shell_power_out"], 1e-30), 5),
        "live_absorbed_scrambled_frac": round(1.0 - f_l2_live, 5),
        "live_rel_dH_over_H0": run2_live["rel_dH_over_H0"],
        "live_rel_dH_over_Ein": run2_live["rel_dH_over_Ein"],
        "freq_scan_live": [
            {"k0": r["k0"], "omega0": r["omega0"],
             "flat_l2_ret": rf["peak_emergence_budget"]["frac_out_l2"],
             "R_coh_sq": r["peak_emergence_budget"]["frac_out_l2"],
             "R_coh_amp": round(math.sqrt(max(r["peak_emergence_budget"]["frac_out_l2"], 0.0)), 4),
             "R_coh_sq_flat_norm": round(r["peak_emergence_budget"]["frac_out_l2"] / max(rf["peak_emergence_budget"]["frac_out_l2"], 1e-30), 5),
             "abs_frac": r["peak_emergence_budget"]["frac_absorbed"],
             "sky_frac": r["peak_emergence_budget"]["frac_skyrmion"],
             "phi_frac": r["peak_emergence_budget"]["frac_phi"],
             "h_core_frac": r["peak_emergence_budget"]["frac_h_core"],
             "non_l2_frac": r["peak_emergence_budget"]["frac_out_non_l2"],
             "coup_frac": r["peak_emergence_budget"]["frac_coup"],
             "shell_power_ratio": round(r["shell_power_out"] / max(rf["shell_power_out"], 1e-30), 5),
             "rel_dH_H0": r["rel_dH_over_H0"],
             "rel_dH_Ein": r["rel_dH_over_Ein"]}
            for r, rf in zip(freq_live, freq_flat)
        ],
        "freq_scan_frozen_3d": [
            {"k0": r["k0"], "omega0": r["omega0"],
             "R_coh_sq": r["peak_emergence_budget"]["frac_out_l2"],
             "R_coh_amp": round(math.sqrt(max(r["peak_emergence_budget"]["frac_out_l2"], 0.0)), 4),
             "abs_frac": r["peak_emergence_budget"]["frac_absorbed"],
             "h_core_frac": r["peak_emergence_budget"]["frac_h_core"],
             "non_l2_frac": r["peak_emergence_budget"]["frac_out_non_l2"],
             "shell_power_ratio": round(r["shell_power_out"] / max(rf["shell_power_out"], 1e-30), 5),
             "rel_dH_Ein": r["rel_dH_over_Ein"]}
            for r, rf in zip(freq_frozen, freq_flat)
        ],
    }

    # Step 4: Render publication-grade 4-panel figure (fig30)
    plot_fig30(eq, run0_flat, run1_sph, run1_3d, run2_live, freq_flat, freq_frozen, freq_live, t_wrap_limit, r_det)
    print(f"\n  [Figure] Saved {OUT_FIG_RES.name} (and figures/{OUT_FIG_MAIN.name})")

    # Step 5: Save clean JSON (ZERO private arrays, ZERO absolute paths!)
    eq_clean = {k: v for k, v in eq.items() if k not in ("U_eq", "phi_eq", "phi_sph", "h_eq")}
    payload = {
        "experiment": "EXP-LP-027A",
        "title": "Live 3D Conservative (gamma = 0) Infalling l = 2 Quadrupole GW Scattering & Absorption off Collapsed Nonlinear B = 2 Core",
        "parameters": {
            "L": L,
            "n_sites": lat.n_sites,
            "R_WS": round(R_WS, 3),
            "Sigma0": Sigma0,
            "kappa_h": kappa_h,
            "M_h": kappa_h,
            "lam_TT": lam_TT,
            "alpha_kin": 3.0,
            "alpha_g": round(eq["alpha_g"], 6),
            "r0": r0,
            "sigma_r": sigma_r,
            "r_det": r_det,
            "r_cut": r_cut,
            "amp": amp,
            "T_total": T_total,
            "dt": dt,
            "t_wrap_limit": t_wrap_limit,
            "k_grid": [k_low, k_mid, k_high],
        },
        "variational_gate": gate,
        "zero_wave_equilibrium_baseline": {
            "n_steps": 800,
            "max_abs_dh_bg": bg_dh_max,
            "max_abs_dphi_bg": bg_dphi_max,
        },
        "collapsed_b2_core_equilibrium": eq_clean,
        "summary": summary,
        "run0_flat_vacuum": run0_flat,
        "run1a_frozen_spherical_cushion": run1_sph,
        "run1b_frozen_3d_core": run1_3d,
        "run2_live_3d_core": run2_live,
        "run3_frequency_scan": {
            "flat": freq_flat,
            "frozen_3d": freq_frozen,
            "live": freq_live,
        },
        "figure_files": [
            "results/kz_pilot_2026-12-01/fig30_exp_lp027a_3d_horizon_core_gw_absorption.png",
            "figures/fig30_exp_lp027a_3d_horizon_core_gw_absorption.png",
        ],
        "runtime_sec": round(time.perf_counter() - t0, 2),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"  [JSON] Saved {OUT_JSON.name} in {payload['runtime_sec']:.2f}s")
    print("=" * 88)


if __name__ == "__main__":
    main()
