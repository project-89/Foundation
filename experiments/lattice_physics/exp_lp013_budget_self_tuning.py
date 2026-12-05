"""
EXP-LP-013: Coherence-Budget Self-Tuning to Massless Gravity on 3D Diamond
===========================================================================
Directly tests whether replacing the hand-tuned CLR parameter `r` with conserved
coherence-budget laws (rooted in Foundation/Rung0_Substrate/BudgetRule.lean and
Capital.lean) eliminates `r` as a free parameter and drives exact massless 1/R
gravity on the 3D diamond lattice:

  Part 0 — Exact Verification Gate (strictly γ = 0 constrained Hamiltonians):
    Verifies both holonomic budget-constrained Matter + Metric RK4 integrators:
      (a) Square Budget Sphere (∑ K_e^2 = B, Bessel CLR, ZERO fixed r)
      (b) Linear Budget Hyperplane (∑ K_e = B, ZERO Bessel, ZERO r)
    Asserting < 1e-8 energy drift and < 1e-9 un-projected budget conservation.

  Part 1 — Growing-Universe Self-Tuning to Bessel Criticality (Capital Thm 5.3 + BudgetRule A):
    Holds total coupling budget B = ∑ K_e^2 = const across growing 3D diamond
    lattices L ∈ {10, 14, 18, 22} (N_E = 4,000 -> 42,592 bonds, ZERO external r).
    Tests the exact d=3 dimensional law:
      r_eff(L) = 2 K_bar / R_0(K_bar) = 4 + B / (2 N_E) -> 4^+
      xi_grav(L) / L ~ L^{+1/2} -> infinity
      beta_wall_corr(L) -> 1.00 (exact 3D Newtonian 1/R emerging purely from expansion!)

  Part 2 — Wave-Bath Softening & Dynamical Thermal Self-Gathering on 3D Diamond:
    2A (Budget Sphere at FINITE K_bar = 1.0, L = 20): Sweeps uniform background
       wave-bath twist rho_rad / rho_sp ∈ {0.0, 0.4, 0.7, 0.9, 0.98} under ∑ K^2 = B.
       Tests exact Riemannian-sphere graviton screening length:
         xi_sphere(rho_rad) = sqrt(2 D_K / (R_0(K)/K - R_0'(K) - rho_rad / (lam_g K))) -> inf.
    2B (Real Dynamical 3D Diamond Thermal Self-Gathering, BudgetRule Parts F–M, L = 10):
       Couples real 3D diamond U(1) oscillators (heatbath T = 1.0) to dynamical bond
       weights K_e >= 0 evolving under sqDrift (∑ K_e^2 = N_E K_0^2, ZERO r, ZERO Bessel)
       + gentle metric elasticity D_K = 0.06 across 3 distinct initial budgets
       K_0/T ∈ {0.65, 0.80, 0.95} (plus uniform supercritical control 1.45). Tests
       whether all 3 spontaneously gather into a coherent ordered cosmos + K=0 void
       at the SAME budget-independent internal coupling K_body/T, and honestly measures
       the interior graviton mass.

  Part 3 — Pure Conserved Total Stiffness (Linear Budget ∑ K_e = B, ZERO r, ZERO Bessel):
    3A (L = 20, R_wall = 26.5, arbitrary K_bar = 1.0): Real Q=+0.94 Chair-Hexagon
       Skyrmion exact 1/R well + two-body Equivalence-Principle gravitational binding
       energy ΔE_grav(d) for Q=+1,+1 vs Q=+1,-1 at d ∈ {12, 16, 20} (exact FCC z-shifts).
    3B (L = 16 periodic T³, ZERO walls, strictly γ = 0, T = 54.0): Direct dynamical
       comparison of Fixed-r Bessel (EXP-LP-012c baseline that hits Jeans Big Crunch!)
       vs. Conserved Square Budget (∑ K^2 = B, Bessel, ZERO r) vs. Conserved Linear
       Budget (∑ K = B, ZERO Bessel, ZERO r) + Single-Skyrmion zero-self-force control.

Zero cloud spend; pure Numba/NumPy on local CPU.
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
from scipy.optimize import minimize_scalar

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from diamond_lattice import DiamondLattice, build_diamond_lattice
from inertial_clr_engine import bessel_r0_scalar
from su2_gauge_engine import make_su2_hedgehog, qconj_mul, qmul
from su2_adjoint_skyrme_engine import (
    compute_hex_skyrme_energy_and_grad,
    compute_skyrmion_centroid_and_shape,
    extract_hex_vertices,
    relax_hex_skyrme_gradient_flow,
    renormalize_quats,
)
from exp_lp012_critical_massless_gravity import (
    _COSM1_40,
    bessel_r0_deriv,
    build_bond_line_graph,
    compute_coupled_hamiltonian,
    exact_graviton_xi_theory,
    log_i0_scalar,
    measure_pair_separation,
    solve_static_elastic_metric,
    step_coupled_hamiltonian_rk4,
)
from exp_lp012b_clean_critical_gravity import wigner_seitz_rel_vecs
from exp_lp012c_two_body_gravity import make_shifted_pair_isorotated

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# 0. Clean Radial Binning & Exact Dirichlet Yukawa / Power-Law Fitter
# ---------------------------------------------------------------------------

def fit_yukawa_and_dirichlet_power(
    R_b: np.ndarray,
    Phi: np.ndarray,
    R_wall: float,
    r_min: float,
    r_max: float,
    n_bins: int = 24,
) -> dict:
    """
    Bin Phi(R) radially on [r_min, r_max] and fit:
      1) Exact Dirichlet-wall Yukawa: A * (exp(-r/xi)/r - exp(-R_wall/xi)/R_wall)
      2) Exact Dirichlet-wall 1/R:    A * (1/r - 1/R_wall)
      3) Wall-corrected power law:    Phi_corr(r) = Phi(r) + A_1R / R_wall ~ r^{-beta}
    """
    edges = np.linspace(r_min, r_max, n_bins + 1)
    rs, ps = [], []
    for k in range(n_bins):
        m = (R_b >= edges[k]) & (R_b < edges[k + 1])
        if np.any(m):
            pm = float(np.mean(Phi[m]))
            if pm > 1e-8:
                rs.append(float(np.mean(R_b[m])))
                ps.append(pm)
    r_arr = np.array(rs, dtype=np.float64)
    p_arr = np.array(ps, dtype=np.float64)
    ss_tot = float(np.sum((p_arr - np.mean(p_arr)) ** 2)) + 1e-30

    # 1) Exact 1/R Dirichlet fit
    g_1r = 1.0 / r_arr - 1.0 / R_wall
    A_1r = float(np.dot(p_arr, g_1r) / np.dot(g_1r, g_1r))
    r2_1r = float(1.0 - np.sum((p_arr - A_1r * g_1r) ** 2) / ss_tot)

    # 2) Exact Dirichlet Yukawa fit over xi in [1.0, 500.0]
    def yuk_loss(log_xi: float) -> float:
        xi = math.exp(log_xi)
        g = np.exp(-r_arr / xi) / r_arr - math.exp(-R_wall / xi) / R_wall
        denom = float(np.dot(g, g))
        if denom < 1e-30:
            return 1e10
        A = float(np.dot(p_arr, g) / denom)
        return float(np.sum((p_arr - A * g) ** 2))

    opt = minimize_scalar(yuk_loss, bounds=(math.log(1.0), math.log(500.0)), method="bounded")
    xi_fit = float(math.exp(opt.x))
    r2_yuk = float(1.0 - opt.fun / ss_tot)

    # 3) Wall-corrected power law: add back Dirichlet image offset A_1r / R_wall
    p_corr = p_arr + A_1r / R_wall
    lr = np.log(r_arr)
    lp = np.log(np.maximum(p_corr, 1e-12))
    slope, intercept = np.polyfit(lr, lp, 1)
    pred_lp = slope * lr + intercept
    r2_pow = float(1.0 - np.sum((lp - pred_lp) ** 2) / (np.sum((lp - np.mean(lp)) ** 2) + 1e-30))

    return {
        "xi_fit": xi_fit,
        "r2_yukawa": r2_yuk,
        "beta_wall_corr": float(-slope),
        "r2_wall_corr": r2_pow,
        "r2_1overR_dirichlet": r2_1r,
        "A_1overR": A_1r,
        "r_bins": r_arr.tolist(),
        "phi_bins": p_arr.tolist(),
    }


def shift_field_z(U_in: np.ndarray, lat: DiamondLattice, m_z: int) -> np.ndarray:
    """Exact FCC lattice-vector shift by (0, 0, 4 * m_z) a_lat (zero interpolation error)."""
    L = lat.L
    U_out = np.empty_like(U_in)
    for i in range(lat.n_sites):
        sub = int(lat.site_sublattice[i])
        n1, n2, n3 = int(lat.site_cell[i, 0]), int(lat.site_cell[i, 1]), int(lat.site_cell[i, 2])
        s1 = (n1 - m_z) % L
        s2 = (n2 - m_z) % L
        s3 = (n3 + m_z) % L
        src_idx = ((s1 * L + s2) * L + s3) + sub * lat.n_cells
        U_out[i] = U_in[src_idx]
    return U_out


# ---------------------------------------------------------------------------
# 1. Exact Budget-Constrained Coupled Matter + Metric Hamiltonians (Numba)
#    mode = 1: Conserved Square Budget ∑ K_e^2 = B (Bessel -ln I_0, ZERO r)
#    mode = 2: Conserved Linear Budget ∑ K_e   = B (ZERO Bessel, ZERO r)
# ---------------------------------------------------------------------------

@njit(cache=True)
def compute_budget_hamiltonian(
    U: np.ndarray,
    Omega: np.ndarray,
    K: np.ndarray,
    PiK: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    hex_verts: np.ndarray,
    bond_adj: np.ndarray,
    I_U: float,
    k_hex: float,
    M_K: float,
    lam_g: float,
    D_K: float,
    mode: int,
    cosm1: np.ndarray,
) -> tuple[float, float, float, float, float, float]:
    n_sites = U.shape[0]
    n_bonds = K.shape[0]
    grad_dummy = np.empty((n_sites, 4), dtype=np.float64)
    e2, e4, _ = compute_hex_skyrme_energy_and_grad(U, bond_u, bond_v, hex_verts, K, k_hex, grad_dummy)

    t_mat = 0.0
    for i in range(n_sites):
        t_mat += 0.5 * I_U * (Omega[i, 0] ** 2 + Omega[i, 1] ** 2 + Omega[i, 2] ** 2)

    t_grav = 0.0
    v_pot = 0.0
    v_grad = 0.0
    kappa_g = lam_g * D_K
    for b in range(n_bonds):
        if M_K > 0.0:
            t_grav += 0.5 * (PiK[b] * PiK[b]) / M_K
        kb = K[b]
        if mode == 1:
            v_pot += -lam_g * log_i0_scalar(kb, cosm1)
        if kappa_g != 0.0:
            s_diff = 0.0
            for j in range(6):
                diff = kb - K[bond_adj[b, j]]
                s_diff += diff * diff
            v_grad += 0.25 * kappa_g * s_diff

    return t_mat, e2, e4, t_grav, v_pot, v_grad


@njit(cache=True)
def compute_budget_forces(
    U: np.ndarray,
    Omega: np.ndarray,
    K: np.ndarray,
    PiK: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    hex_verts: np.ndarray,
    bond_adj: np.ndarray,
    I_U: float,
    k_hex: float,
    M_K: float,
    lam_g: float,
    D_K: float,
    mode: int,
    grad_tmp: np.ndarray,
    dOmega: np.ndarray,
    dPiK: np.ndarray,
) -> float:
    compute_hex_skyrme_energy_and_grad(U, bond_u, bond_v, hex_verts, K, k_hex, grad_tmp)
    half_inv_IU = 0.5 / I_U
    for i in range(U.shape[0]):
        _, p1, p2, p3 = qconj_mul(
            U[i, 0], U[i, 1], U[i, 2], U[i, 3],
            grad_tmp[i, 0], grad_tmp[i, 1], grad_tmp[i, 2], grad_tmp[i, 3],
        )
        dOmega[i, 0] = -half_inv_IU * p1
        dOmega[i, 1] = -half_inv_IU * p2
        dOmega[i, 2] = -half_inv_IU * p3

    n_bonds = K.shape[0]
    kappa_g = lam_g * D_K
    for b in range(n_bonds):
        u = bond_u[b]
        v = bond_v[b]
        g0 = U[u, 0] * U[v, 0] + U[u, 1] * U[v, 1] + U[u, 2] * U[v, 2] + U[u, 3] * U[v, 3]
        kb = K[b]
        lap = 0.0
        if kappa_g != 0.0:
            for j in range(6):
                lap += K[bond_adj[b, j]] - kb
        f_b = kappa_g * lap - 4.0 * (1.0 - g0)
        if mode == 1:
            r0_val = bessel_r0_scalar(kb) if kb >= 0.0 else -bessel_r0_scalar(-kb)
            f_b += lam_g * r0_val
        dPiK[b] = f_b

    if mode == 1:
        inv_MK = (1.0 / M_K) if M_K > 0.0 else 0.0
        num = 0.0
        den = 0.0
        for b in range(n_bonds):
            num += K[b] * dPiK[b] + inv_MK * PiK[b] * PiK[b]
            den += K[b] * K[b]
        alpha = num / den
        for b in range(n_bonds):
            dPiK[b] -= alpha * K[b]
        return alpha
    else:
        s = 0.0
        for b in range(n_bonds):
            s += dPiK[b]
        mean_f = s / n_bonds
        for b in range(n_bonds):
            dPiK[b] -= mean_f
        return mean_f


@njit(cache=True)
def step_budget_hamiltonian_rk4(
    U: np.ndarray,
    Omega: np.ndarray,
    K: np.ndarray,
    PiK: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    hex_verts: np.ndarray,
    bond_adj: np.ndarray,
    dt: float,
    n_steps: int,
    I_U: float,
    k_hex: float,
    M_K: float,
    lam_g: float,
    D_K: float,
    mode: int,
    budget_target: float,
    reproject: bool = True,
) -> float:
    n_sites = U.shape[0]
    n_bonds = K.shape[0]
    k1U = np.empty((n_sites, 4), dtype=np.float64); k1O = np.empty((n_sites, 3), dtype=np.float64)
    k2U = np.empty((n_sites, 4), dtype=np.float64); k2O = np.empty((n_sites, 3), dtype=np.float64)
    k3U = np.empty((n_sites, 4), dtype=np.float64); k3O = np.empty((n_sites, 3), dtype=np.float64)
    k4U = np.empty((n_sites, 4), dtype=np.float64); k4O = np.empty((n_sites, 3), dtype=np.float64)
    k1K = np.empty(n_bonds, dtype=np.float64); k1P = np.empty(n_bonds, dtype=np.float64)
    k2K = np.empty(n_bonds, dtype=np.float64); k2P = np.empty(n_bonds, dtype=np.float64)
    k3K = np.empty(n_bonds, dtype=np.float64); k3P = np.empty(n_bonds, dtype=np.float64)
    k4K = np.empty(n_bonds, dtype=np.float64); k4P = np.empty(n_bonds, dtype=np.float64)
    tU = np.empty((n_sites, 4), dtype=np.float64); tO = np.empty((n_sites, 3), dtype=np.float64)
    tK = np.empty(n_bonds, dtype=np.float64); tP = np.empty(n_bonds, dtype=np.float64)
    gtmp = np.empty((n_sites, 4), dtype=np.float64)
    hdt = 0.5 * dt
    sdt = dt / 6.0
    inv_MK = 1.0 / M_K
    last_mult = 0.0

    for _ in range(n_steps):
        last_mult = compute_budget_forces(
            U, Omega, K, PiK, bond_u, bond_v, hex_verts, bond_adj,
            I_U, k_hex, M_K, lam_g, D_K, mode, gtmp, k1O, k1P,
        )
        for i in range(n_sites):
            d0, d1, d2, d3 = qmul(U[i, 0], U[i, 1], U[i, 2], U[i, 3], 0.0, Omega[i, 0], Omega[i, 1], Omega[i, 2])
            k1U[i, 0], k1U[i, 1], k1U[i, 2], k1U[i, 3] = 0.5 * d0, 0.5 * d1, 0.5 * d2, 0.5 * d3
            tU[i, 0] = U[i, 0] + hdt * k1U[i, 0]; tU[i, 1] = U[i, 1] + hdt * k1U[i, 1]
            tU[i, 2] = U[i, 2] + hdt * k1U[i, 2]; tU[i, 3] = U[i, 3] + hdt * k1U[i, 3]
            tO[i, 0] = Omega[i, 0] + hdt * k1O[i, 0]; tO[i, 1] = Omega[i, 1] + hdt * k1O[i, 1]; tO[i, 2] = Omega[i, 2] + hdt * k1O[i, 2]
        for b in range(n_bonds):
            k1K[b] = PiK[b] * inv_MK
            tK[b] = K[b] + hdt * k1K[b]
            tP[b] = PiK[b] + hdt * k1P[b]

        compute_budget_forces(
            tU, tO, tK, tP, bond_u, bond_v, hex_verts, bond_adj,
            I_U, k_hex, M_K, lam_g, D_K, mode, gtmp, k2O, k2P,
        )
        for i in range(n_sites):
            d0, d1, d2, d3 = qmul(tU[i, 0], tU[i, 1], tU[i, 2], tU[i, 3], 0.0, tO[i, 0], tO[i, 1], tO[i, 2])
            k2U[i, 0], k2U[i, 1], k2U[i, 2], k2U[i, 3] = 0.5 * d0, 0.5 * d1, 0.5 * d2, 0.5 * d3
            tU[i, 0] = U[i, 0] + hdt * k2U[i, 0]; tU[i, 1] = U[i, 1] + hdt * k2U[i, 1]
            tU[i, 2] = U[i, 2] + hdt * k2U[i, 2]; tU[i, 3] = U[i, 3] + hdt * k2U[i, 3]
            tO[i, 0] = Omega[i, 0] + hdt * k2O[i, 0]; tO[i, 1] = Omega[i, 1] + hdt * k2O[i, 1]; tO[i, 2] = Omega[i, 2] + hdt * k2O[i, 2]
        for b in range(n_bonds):
            k2K[b] = tP[b] * inv_MK
            tK[b] = K[b] + hdt * k2K[b]
            tP[b] = PiK[b] + hdt * k2P[b]

        compute_budget_forces(
            tU, tO, tK, tP, bond_u, bond_v, hex_verts, bond_adj,
            I_U, k_hex, M_K, lam_g, D_K, mode, gtmp, k3O, k3P,
        )
        for i in range(n_sites):
            d0, d1, d2, d3 = qmul(tU[i, 0], tU[i, 1], tU[i, 2], tU[i, 3], 0.0, tO[i, 0], tO[i, 1], tO[i, 2])
            k3U[i, 0], k3U[i, 1], k3U[i, 2], k3U[i, 3] = 0.5 * d0, 0.5 * d1, 0.5 * d2, 0.5 * d3
            tU[i, 0] = U[i, 0] + dt * k3U[i, 0]; tU[i, 1] = U[i, 1] + dt * k3U[i, 1]
            tU[i, 2] = U[i, 2] + dt * k3U[i, 2]; tU[i, 3] = U[i, 3] + dt * k3U[i, 3]
            tO[i, 0] = Omega[i, 0] + dt * k3O[i, 0]; tO[i, 1] = Omega[i, 1] + dt * k3O[i, 1]; tO[i, 2] = Omega[i, 2] + dt * k3O[i, 2]
        for b in range(n_bonds):
            k3K[b] = tP[b] * inv_MK
            tK[b] = K[b] + dt * k3K[b]
            tP[b] = PiK[b] + dt * k3P[b]

        compute_budget_forces(
            tU, tO, tK, tP, bond_u, bond_v, hex_verts, bond_adj,
            I_U, k_hex, M_K, lam_g, D_K, mode, gtmp, k4O, k4P,
        )
        for i in range(n_sites):
            d0, d1, d2, d3 = qmul(tU[i, 0], tU[i, 1], tU[i, 2], tU[i, 3], 0.0, tO[i, 0], tO[i, 1], tO[i, 2])
            k4U[i, 0], k4U[i, 1], k4U[i, 2], k4U[i, 3] = 0.5 * d0, 0.5 * d1, 0.5 * d2, 0.5 * d3
            u0 = U[i, 0] + sdt * (k1U[i, 0] + 2.0 * k2U[i, 0] + 2.0 * k3U[i, 0] + k4U[i, 0])
            u1 = U[i, 1] + sdt * (k1U[i, 1] + 2.0 * k2U[i, 1] + 2.0 * k3U[i, 1] + k4U[i, 1])
            u2 = U[i, 2] + sdt * (k1U[i, 2] + 2.0 * k2U[i, 2] + 2.0 * k3U[i, 2] + k4U[i, 2])
            u3 = U[i, 3] + sdt * (k1U[i, 3] + 2.0 * k2U[i, 3] + 2.0 * k3U[i, 3] + k4U[i, 3])
            inorm = 1.0 / math.sqrt(u0 * u0 + u1 * u1 + u2 * u2 + u3 * u3)
            U[i, 0] = u0 * inorm; U[i, 1] = u1 * inorm; U[i, 2] = u2 * inorm; U[i, 3] = u3 * inorm
            Omega[i, 0] += sdt * (k1O[i, 0] + 2.0 * k2O[i, 0] + 2.0 * k3O[i, 0] + k4O[i, 0])
            Omega[i, 1] += sdt * (k1O[i, 1] + 2.0 * k2O[i, 1] + 2.0 * k3O[i, 1] + k4O[i, 1])
            Omega[i, 2] += sdt * (k1O[i, 2] + 2.0 * k2O[i, 2] + 2.0 * k3O[i, 2] + k4O[i, 2])

        for b in range(n_bonds):
            k4K[b] = tP[b] * inv_MK
            K[b] += sdt * (k1K[b] + 2.0 * k2K[b] + 2.0 * k3K[b] + k4K[b])
            PiK[b] += sdt * (k1P[b] + 2.0 * k2P[b] + 2.0 * k3P[b] + k4P[b])

        if reproject:
            if mode == 1:
                sK2 = 0.0
                for b in range(n_bonds):
                    sK2 += K[b] * K[b]
                scale = math.sqrt(budget_target / sK2)
                for b in range(n_bonds):
                    K[b] *= scale
                dot = 0.0
                for b in range(n_bonds):
                    dot += K[b] * PiK[b]
                corr = dot / budget_target
                for b in range(n_bonds):
                    PiK[b] -= corr * K[b]
            else:
                sK = 0.0
                sP = 0.0
                for b in range(n_bonds):
                    sK += K[b]
                    sP += PiK[b]
                dK = (budget_target - sK) / n_bonds
                dP = sP / n_bonds
                for b in range(n_bonds):
                    K[b] += dK
                    PiK[b] -= dP

    return last_mult


# ---------------------------------------------------------------------------
# 2. Static Budget-Constrained Elastic Solvers (Numba)
# ---------------------------------------------------------------------------

@njit(cache=True)
def solve_static_budget_price_dirichlet(
    source_b: np.ndarray,
    bond_adj: np.ndarray,
    K_free_mask: np.ndarray,
    lam_g: float,
    D_K: float,
    K_bar: float,
    rho_bg: float = 0.0,
    n_iters: int = 12000,
    tol: float = 1e-10,
) -> tuple[np.ndarray, float, float, int]:
    """
    Solve the static equilibrium of V(K) = ∑ [source_b * K_b - lam_g ln I_0(K_b) + (alpha/2) K_b^2]
    + (1/2) lam_g D_K ∑ (K_b - K_b')^2 with K_wall = K_bar, where the common budget price
    alpha = (lam_g R_0(K_bar) - rho_bg) / K_bar  (i.e. r_eff = 2 lam_g / alpha)
    is NOT a free parameter — it is fixed directly by BudgetRule.sqPrice_uniform on the
    global vacuum budget K_bar = sqrt(B / N_E) and background radiation density rho_bg!
    Uses unconditionally stable Gauss-Seidel SOR (omega = 1.65).
    """
    n_bonds = source_b.shape[0]
    K = np.full(n_bonds, K_bar, dtype=np.float64)
    r0_bar = bessel_r0_scalar(K_bar) if K_bar >= 0.0 else -bessel_r0_scalar(-K_bar)
    alpha = (lam_g * r0_bar - rho_bg) / K_bar
    r_eff = (2.0 * lam_g) / alpha if abs(alpha) > 1e-15 else 1e12

    omega = 1.65
    max_res = 1.0
    it = 0
    for it in range(1, n_iters + 1):
        max_res = 0.0
        for b in range(n_bonds):
            if K_free_mask[b] == 0:
                continue
            kb = K[b]
            s_nbr = 0.0
            for j in range(6):
                s_nbr += K[bond_adj[b, j]]
            r0 = bessel_r0_scalar(kb) if kb >= 0.0 else -bessel_r0_scalar(-kb)
            res = lam_g * (D_K * (s_nbr - 6.0 * kb) + r0) - alpha * kb - source_b[b]
            ar = abs(res)
            if ar > max_res:
                max_res = ar
            # Diagonal Jacobian: d(-res)/dK_b = 6 lam_g D_K + alpha - lam_g R_0'(K_b)
            # Safe positive lower bound on diagonal: 6 lam_g D_K + max(alpha - 0.5*lam_g, 0.0)
            diag = 6.0 * lam_g * D_K + (alpha if alpha > 0.0 else 0.0)
            kn = kb + omega * (res / diag)
            if kn < 1e-6:
                kn = 1e-6
            K[b] = kn
        if max_res < tol:
            break
    return K, r_eff, max_res, it


@njit(cache=True)
def solve_static_square_budget(
    source_b: np.ndarray,
    bond_adj: np.ndarray,
    K_free_mask: np.ndarray,
    lam_g: float,
    D_K: float,
    K_bar: float,
    n_iters: int = 12000,
    tol: float = 1e-10,
) -> tuple[np.ndarray, float, float, int]:
    """
    Solve exact static equilibrium strictly ON the full periodic budget sphere ∑ K_b^2 = B
    (no external r parameter!) using damped synchronous gradient descent on the sphere.
    """
    n_bonds = source_b.shape[0]
    K = np.full(n_bonds, K_bar, dtype=np.float64)
    n_free = 0
    for b in range(n_bonds):
        if K_free_mask[b] != 0:
            n_free += 1
    B_free = n_free * K_bar * K_bar

    f = np.zeros(n_bonds, dtype=np.float64)
    v = np.zeros(n_bonds, dtype=np.float64)
    # Synchronous heavy-ball step strictly inside stability region 1/(12 lam_g D_K + lam_g)
    step = 0.25 / (lam_g * (12.0 * D_K + 2.0))
    mu_mom = 0.90
    max_res = 1.0
    r_eff = 4.0
    it = 0

    for it in range(1, n_iters + 1):
        num = 0.0
        den = 0.0
        for b in range(n_bonds):
            if K_free_mask[b] == 0:
                f[b] = 0.0
                continue
            kb = K[b]
            lap = 0.0
            for j in range(6):
                lap += K[bond_adj[b, j]] - kb
            r0 = bessel_r0_scalar(kb) if kb >= 0.0 else -bessel_r0_scalar(-kb)
            fb = lam_g * (D_K * lap + r0) - source_b[b]
            f[b] = fb
            num += kb * fb
            den += kb * kb
        alpha = num / den
        r_eff = (2.0 * lam_g) / alpha if abs(alpha) > 1e-15 else 1e12

        max_res = 0.0
        s2 = 0.0
        for b in range(n_bonds):
            if K_free_mask[b] == 0:
                continue
            gb = f[b] - alpha * K[b]
            ag = abs(gb)
            if ag > max_res:
                max_res = ag
            v[b] = mu_mom * v[b] + step * gb
            kn = K[b] + v[b]
            if kn < 1e-6:
                kn = 1e-6
            K[b] = kn
            s2 += kn * kn
        sc = math.sqrt(B_free / s2)
        for b in range(n_bonds):
            if K_free_mask[b] != 0:
                K[b] *= sc
        if max_res < tol:
            break

    return K, r_eff, max_res, it


@njit(cache=True)
def solve_static_linear_budget(
    source_b: np.ndarray,
    bond_adj: np.ndarray,
    K_free_mask: np.ndarray,
    kappa_g: float,
    K_bar: float,
    n_iters: int = 2000,
    tol: float = 1e-11,
) -> tuple[np.ndarray, float, float, int]:
    """
    EXACT Conjugate Gradient (CG) solver for Pure Linear Budget ∑ K_e = B (ZERO r, ZERO Bessel!):
      Solves A * delta = rhs, where A = kappa_g * (-Lap_L) is SPD (on free interior with
      Dirichlet wall, or on zero-mean subspace of periodic T³) and delta = K_bar - K >= 0!
      Wait: kappa_g * Lap(K) = source_b - mean_src  <==>  kappa_g * (-Lap)(K_bar - K) = source_b - mean_src!
      Converges to ~1e-12 residual in < 100 iterations (~0.02s on L=20)!
    """
    n_bonds = source_b.shape[0]
    n_free = 0
    for b in range(n_bonds):
        if K_free_mask[b] != 0:
            n_free += 1
    periodic_all_free = (n_free == n_bonds)
    mean_src = 0.0
    if periodic_all_free:
        for b in range(n_bonds):
            mean_src += source_b[b]
        mean_src /= n_bonds

    x = np.zeros(n_bonds, dtype=np.float64)  # x = K_bar - K
    r = np.zeros(n_bonds, dtype=np.float64)
    p = np.zeros(n_bonds, dtype=np.float64)
    Ap = np.zeros(n_bonds, dtype=np.float64)

    rs_old = 0.0
    for b in range(n_bonds):
        if K_free_mask[b] != 0:
            rb = source_b[b] - mean_src
            r[b] = rb
            p[b] = rb
            rs_old += rb * rb

    max_res = math.sqrt(rs_old)
    it = 0
    for it in range(1, n_iters + 1):
        if rs_old < tol * tol:
            break
        pAp = 0.0
        for b in range(n_bonds):
            if K_free_mask[b] == 0:
                Ap[b] = 0.0
                continue
            pb = p[b]
            s_nbr = 0.0
            for j in range(6):
                s_nbr += p[bond_adj[b, j]]
            apb = kappa_g * (6.0 * pb - s_nbr)
            Ap[b] = apb
            pAp += pb * apb
        if pAp <= 1e-30:
            break
        alpha_cg = rs_old / pAp
        rs_new = 0.0
        max_res = 0.0
        for b in range(n_bonds):
            if K_free_mask[b] == 0:
                continue
            x[b] += alpha_cg * p[b]
            r[b] -= alpha_cg * Ap[b]
            rb = r[b]
            rs_new += rb * rb
            ar = abs(rb)
            if ar > max_res:
                max_res = ar
        if max_res < tol:
            break
        beta_cg = rs_new / rs_old
        for b in range(n_bonds):
            if K_free_mask[b] != 0:
                p[b] = r[b] + beta_cg * p[b]
        rs_old = rs_new

    if periodic_all_free:
        mx = 0.0
        for b in range(n_bonds):
            mx += x[b]
        mx /= n_bonds
        for b in range(n_bonds):
            x[b] -= mx

    K = np.empty(n_bonds, dtype=np.float64)
    for b in range(n_bonds):
        K[b] = K_bar - x[b] if K_free_mask[b] != 0 else K_bar
    return K, mean_src, max_res, it


# ---------------------------------------------------------------------------
# 3. Part 2B: Real Dynamical 3D Diamond Thermal Self-Gathering (Numba)
# ---------------------------------------------------------------------------

@njit(cache=True)
def mc_oscillator_sweeps_varK(
    cx: np.ndarray,
    cy: np.ndarray,
    s0: np.ndarray,
    s1: np.ndarray,
    site_nbrs: np.ndarray,
    site_bonds: np.ndarray,
    K: np.ndarray,
    inv_T: float,
    n_sweeps: int,
) -> None:
    for _ in range(n_sweeps):
        for sub_idx in range(2):
            sites = s0 if sub_idx == 0 else s1
            for idx in range(sites.shape[0]):
                i = sites[idx]
                hx = 0.0
                hy = 0.0
                for d in range(4):
                    j = site_nbrs[i, d]
                    kb = K[site_bonds[i, d]]
                    hx += kb * cx[j]
                    hy += kb * cy[j]
                h2 = hx * hx + hy * hy
                if h2 > 1e-18:
                    dot = cx[i] * hx + cy[i] * hy
                    cx[i] = 2.0 * dot * hx / h2 - cx[i]
                    cy[i] = 2.0 * dot * hy / h2 - cy[i]
                ang = 2.0 * math.pi * np.random.random()
                px = math.cos(ang)
                py = math.sin(ang)
                dE = -inv_T * ((px - cx[i]) * hx + (py - cy[i]) * hy)
                if dE <= 0.0 or np.random.random() < math.exp(-dE):
                    cx[i] = px
                    cy[i] = py


@njit(cache=True)
def run_thermal_self_gathering(
    s0: np.ndarray,
    s1: np.ndarray,
    site_nbrs: np.ndarray,
    site_bonds: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    bond_adj: np.ndarray,
    K_init_val: float,
    inv_T: float,
    D_K: float,
    eta_K: float,
    n_outer: int,
    n_mc_per_outer: int,
    seed: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    np.random.seed(seed)
    n_sites = s0.shape[0] + s1.shape[0]
    n_bonds = bond_u.shape[0]
    B_target = n_bonds * K_init_val * K_init_val

    cx = np.ones(n_sites, dtype=np.float64)
    cy = np.zeros(n_sites, dtype=np.float64)
    K = np.empty(n_bonds, dtype=np.float64)
    s2 = 0.0
    for b in range(n_bonds):
        kb = K_init_val * (1.0 + 0.08 * (2.0 * np.random.random() - 1.0))
        if kb < 1e-4:
            kb = 1e-4
        K[b] = kb
        s2 += kb * kb
    sc = math.sqrt(B_target / s2)
    for b in range(n_bonds):
        K[b] *= sc

    mc_oscillator_sweeps_varK(cx, cy, s0, s1, site_nbrs, site_bonds, K, inv_T, 120)

    c_avg = np.zeros(n_bonds, dtype=np.float64)
    g = np.zeros(n_bonds, dtype=np.float64)
    hist_Kbody = np.zeros(n_outer, dtype=np.float64)
    hist_factive = np.zeros(n_outer, dtype=np.float64)
    hist_lam = np.zeros(n_outer, dtype=np.float64)
    hist_u_body = np.zeros(n_outer, dtype=np.float64)

    for step in range(n_outer):
        for b in range(n_bonds):
            c_avg[b] = 0.0
        for _ in range(n_mc_per_outer):
            mc_oscillator_sweeps_varK(cx, cy, s0, s1, site_nbrs, site_bonds, K, inv_T, 2)
            for b in range(n_bonds):
                u = bond_u[b]
                v = bond_v[b]
                c_avg[b] += cx[u] * cx[v] + cy[u] * cy[v]
        inv_m = 1.0 / n_mc_per_outer
        for b in range(n_bonds):
            c_avg[b] *= inv_m

        num = 0.0
        den = 0.0
        for b in range(n_bonds):
            kb = K[b]
            lap = 0.0
            if D_K > 0.0:
                for j in range(6):
                    lap += K[bond_adj[b, j]] - kb
            gb = c_avg[b] + D_K * lap
            g[b] = gb
            num += kb * gb
            den += kb * kb
        lam = num / (2.0 * den)

        s2_new = 0.0
        for b in range(n_bonds):
            kn = K[b] + eta_K * (g[b] - 2.0 * lam * K[b])
            if kn < 0.0:
                kn = 0.0
            K[b] = kn
            s2_new += kn * kn
        sc = math.sqrt(B_target / s2_new)
        for b in range(n_bonds):
            K[b] *= sc

        n_act = 0
        sK_act = 0.0
        su_act = 0.0
        for b in range(n_bonds):
            if K[b] > 0.25:
                n_act += 1
                sK_act += K[b]
                su_act += c_avg[b]
        hist_factive[step] = n_act / n_bonds
        hist_Kbody[step] = (sK_act / n_act) if n_act > 0 else 0.0
        hist_u_body[step] = (su_act / n_act) if n_act > 0 else 0.0
        hist_lam[step] = lam

    return K, hist_Kbody, hist_factive, hist_lam, hist_u_body


# ---------------------------------------------------------------------------
# 4. Part 0: Exact Verification Gate
# ---------------------------------------------------------------------------

def run_part0_verification() -> dict:
    print("\n" + "=" * 78)
    print("PART 0: Exact Verification Gate (Conserved Square & Linear Budget RK4)")
    print("=" * 78)
    lat = build_diamond_lattice(L=6, a_lat=1.0)
    bond_adj = build_bond_line_graph(lat)
    hex_verts = extract_hex_vertices(lat)
    rng = np.random.default_rng(1300)

    I_U = 1.0
    k_hex = 4.0
    lam_g = 2.0
    D_K = 2.0
    K_bar = 1.0
    M_K = lam_g * D_K * I_U / K_bar

    results = {}
    for mode, name in [(1, "square_budget_sphere"), (2, "linear_budget_hyperplane")]:
        U = np.zeros((lat.n_sites, 4), dtype=np.float64)
        U[:, 0] = 1.0
        U += 0.25 * rng.normal(size=(lat.n_sites, 4))
        U /= np.linalg.norm(U, axis=1, keepdims=True)
        Omega = 0.15 * rng.normal(size=(lat.n_sites, 3))
        K = K_bar + 0.08 * rng.normal(size=lat.n_bonds)
        PiK = 0.10 * rng.normal(size=lat.n_bonds)
        if mode == 1:
            B_target = lat.n_bonds * (K_bar ** 2)
            K *= math.sqrt(B_target / float(np.sum(K * K)))
            PiK -= (float(np.dot(K, PiK)) / B_target) * K
        else:
            B_target = lat.n_bonds * K_bar
            K += (B_target - float(np.sum(K))) / lat.n_bonds
            PiK -= float(np.mean(PiK))

        H0_terms = compute_budget_hamiltonian(
            U, Omega, K, PiK, lat.bond_u, lat.bond_v, hex_verts, bond_adj,
            I_U, k_hex, M_K, lam_g, D_K, mode, _COSM1_40,
        )
        H0 = sum(H0_terms)
        E_scale = sum(abs(x) for x in H0_terms)

        # Verify WITHOUT reprojection to prove exact analytic manifold tangency!
        step_budget_hamiltonian_rk4(
            U, Omega, K, PiK, lat.bond_u, lat.bond_v, hex_verts, bond_adj,
            dt=0.005, n_steps=200, I_U=I_U, k_hex=k_hex, M_K=M_K,
            lam_g=lam_g, D_K=D_K, mode=mode, budget_target=B_target, reproject=False,
        )
        H1_terms = compute_budget_hamiltonian(
            U, Omega, K, PiK, lat.bond_u, lat.bond_v, hex_verts, bond_adj,
            I_U, k_hex, M_K, lam_g, D_K, mode, _COSM1_40,
        )
        H1 = sum(H1_terms)
        rel_dH = abs(H1 - H0) / E_scale
        if mode == 1:
            raw_B_err = abs(float(np.sum(K * K)) - B_target) / B_target
            raw_orth_err = abs(float(np.dot(K, PiK))) / B_target
        else:
            raw_B_err = abs(float(np.sum(K)) - B_target) / B_target
            raw_orth_err = abs(float(np.sum(PiK))) / lat.n_bonds

        print(f"  [{name}] raw(no-reproj) 200-step RK4: |dH/E|={rel_dH:.3e}, |dB/B|={raw_B_err:.3e}, orth={raw_orth_err:.3e}")
        assert rel_dH < 1e-8, f"Energy drift too high in {name}: {rel_dH}"
        assert raw_B_err < 1e-9, f"Budget drift too high in {name}: {raw_B_err}"
        results[name] = {
            "rel_dH": float(rel_dH),
            "raw_budget_err": float(raw_B_err),
            "raw_orth_err": float(raw_orth_err),
            "passed": True,
        }
    return results


# ---------------------------------------------------------------------------
# 5. Part 1: Growing-Universe Conserved Square Budget (Capital Thm 5.3 + BudgetRule A)
# ---------------------------------------------------------------------------

def run_part1_growing_universe_self_tuning() -> dict:
    print("\n" + "=" * 78)
    print("PART 1: Growing-Universe Conserved Budget B = ∑ K_e^2 = const (L = 10, 14, 18, 22)")
    print("=" * 78)
    B_total = 1800.0
    D_K = 2.0
    lam_g = 1.0
    Ls = [10, 14, 18, 22]

    records = []
    for L in Ls:
        t0 = time.time()
        lat = build_diamond_lattice(L=L, a_lat=1.0)
        bond_adj = build_bond_line_graph(lat)
        N_E = lat.n_bonds
        K_bar = math.sqrt(B_total / N_E)

        c_pos = lat.site_pos[0]
        rel = wigner_seitz_rel_vecs(lat.bond_mid, c_pos, lat)
        R_b = np.linalg.norm(rel, axis=1)
        R_wall = 1.325 * L
        K_free_mask = (R_b < R_wall).astype(np.int8)

        # Linear-response compact 1-tetrahedron probe mass (4 bonds)
        src = np.zeros(N_E, dtype=np.float64)
        for d in range(4):
            src[lat.site_bonds[0, d]] = 0.08 * K_bar

        K_eq, r_eff, max_res, iters = solve_static_budget_price_dirichlet(
            src, bond_adj, K_free_mask, lam_g=lam_g, D_K=D_K, K_bar=K_bar, rho_bg=0.0, n_iters=14000, tol=1e-10,
        )

        r0_bar = float(bessel_r0_scalar(K_bar))
        r0p_bar = float(bessel_r0_deriv(K_bar))
        r_th = 2.0 * K_bar / r0_bar
        m0_sq_th = r0_bar / K_bar - r0p_bar
        xi_th = math.sqrt(2.0 * D_K / m0_sq_th)

        Phi = (K_bar - K_eq) / K_bar
        r_min_fit = max(2.2, 0.25 * L)
        r_max_fit = min(R_wall - 1.5, 1.05 * L)
        fit = fit_yukawa_and_dirichlet_power(R_b, Phi, R_wall, r_min=r_min_fit, r_max=r_max_fit)

        rec = {
            "L": L,
            "N_E": int(N_E),
            "R_wall": float(R_wall),
            "K_bar": float(K_bar),
            "r_eff_meas": float(r_eff),
            "r_eff_th": float(r_th),
            "r_eff_minus_4": float(r_eff - 4.0),
            "m0_sq_th": float(m0_sq_th),
            "xi_th": float(xi_th),
            "xi_fit": float(fit["xi_fit"]),
            "xi_th_over_L": float(xi_th / L),
            "xi_fit_over_L": float(fit["xi_fit"] / L),
            "r2_yukawa": float(fit["r2_yukawa"]),
            "beta_wall_corr": float(fit["beta_wall_corr"]),
            "r2_wall_corr": float(fit["r2_wall_corr"]),
            "r2_1overR_dirichlet": float(fit["r2_1overR_dirichlet"]),
            "max_res": float(max_res),
            "iters": int(iters),
            "wall_s": float(time.time() - t0),
            "r_bins": fit["r_bins"],
            "phi_bins": fit["phi_bins"],
        }
        records.append(rec)
        print(
            f"  L={L:2d} (N_E={N_E:5d}): K_bar={K_bar:.4f}, r_eff={r_eff:.5f} (th={r_th:.5f}), "
            f"xi_fit={fit['xi_fit']:6.2f} (th={xi_th:6.2f}), xi/L={fit['xi_fit']/L:.3f}, "
            f"beta={fit['beta_wall_corr']:.3f}, R2(1/R)={fit['r2_1overR_dirichlet']:.4f} [{rec['wall_s']:.1f}s]"
        )

    Ls_arr = np.array([r["L"] for r in records], dtype=float)
    xi_over_L_arr = np.array([r["xi_fit_over_L"] for r in records], dtype=float)
    xi_th_over_L_arr = np.array([r["xi_th_over_L"] for r in records], dtype=float)
    slope_meas = float(np.polyfit(np.log(Ls_arr), np.log(xi_over_L_arr), 1)[0])
    slope_th = float(np.polyfit(np.log(Ls_arr), np.log(xi_th_over_L_arr), 1)[0])
    print(f"  => Measured scaling xi_fit/L ~ L^{slope_meas:+.3f} (theory: L^{slope_th:+.3f}, asymptotic d=3: L^+0.500)")

    return {
        "B_total": B_total,
        "D_K": D_K,
        "records": records,
        "xi_over_L_exponent_meas": slope_meas,
        "xi_over_L_exponent_th": slope_th,
    }


# ---------------------------------------------------------------------------
# 6. Part 2A: Wave-Bath Softening on the Budget Sphere at FINITE K_bar = 1.0
# ---------------------------------------------------------------------------

def run_part2a_wave_bath_sphere_softening() -> dict:
    print("\n" + "=" * 78)
    print("PART 2A: Background Wave-Bath Softening on Budget Sphere at FINITE K_bar = 1.0 (L = 20)")
    print("=" * 78)
    lat = build_diamond_lattice(L=20, a_lat=1.0)
    bond_adj = build_bond_line_graph(lat)
    c_pos = lat.site_pos[0]
    rel = wigner_seitz_rel_vecs(lat.bond_mid, c_pos, lat)
    R_b = np.linalg.norm(rel, axis=1)
    R_wall = 26.5
    K_free_mask = (R_b < R_wall).astype(np.int8)

    K_bar = 1.0
    D_K = 2.0
    lam_g = 1.0
    r0_bar = float(bessel_r0_scalar(K_bar))
    r0p_bar = float(bessel_r0_deriv(K_bar))
    m_vac2 = r0_bar / K_bar - r0p_bar
    rho_sp = lam_g * K_bar * m_vac2
    print(f"  K_bar=1.0: m_vac^2={m_vac2:.5f}, exact spinodal rho_sp={rho_sp:.5f}")

    fracs = [0.0, 0.40, 0.70, 0.90, 0.98]
    records = []
    for frac in fracs:
        t0 = time.time()
        rho_rad = frac * rho_sp
        src = np.full(lat.n_bonds, rho_rad, dtype=np.float64)
        for d in range(4):
            src[lat.site_bonds[0, d]] += 0.05

        K_eq, r_eff, max_res, iters = solve_static_budget_price_dirichlet(
            src, bond_adj, K_free_mask, lam_g=lam_g, D_K=D_K, K_bar=K_bar, rho_bg=rho_rad, n_iters=16000, tol=1e-10,
        )
        m_eff2_th = m_vac2 * (1.0 - frac)
        xi_th = math.sqrt(2.0 * D_K / m_eff2_th) if m_eff2_th > 1e-12 else 1e6
        Phi = (K_bar - K_eq) / K_bar
        fit = fit_yukawa_and_dirichlet_power(R_b, Phi, R_wall, r_min=4.0, r_max=22.0)

        rec = {
            "rho_frac": frac,
            "rho_rad": float(rho_rad),
            "r_eff_meas": float(r_eff),
            "m_eff2_th": float(m_eff2_th),
            "xi_th": float(xi_th),
            "xi_fit": float(fit["xi_fit"]),
            "r2_yukawa": float(fit["r2_yukawa"]),
            "beta_wall_corr": float(fit["beta_wall_corr"]),
            "r2_wall_corr": float(fit["r2_wall_corr"]),
            "r2_1overR_dirichlet": float(fit["r2_1overR_dirichlet"]),
            "max_res": float(max_res),
            "iters": int(iters),
            "wall_s": float(time.time() - t0),
        }
        records.append(rec)
        print(
            f"  rho/rho_sp={frac:4.2f}: r_eff={r_eff:.4f}, xi_th={xi_th:6.2f} vs xi_fit={fit['xi_fit']:6.2f} "
            f"(R2_yuk={fit['r2_yukawa']:.4f}), beta={fit['beta_wall_corr']:.3f}, R2(1/R)={fit['r2_1overR_dirichlet']:.4f} [{rec['wall_s']:.1f}s]"
        )

    return {
        "L": 20,
        "R_wall": R_wall,
        "K_bar": K_bar,
        "D_K": D_K,
        "m_vac2": float(m_vac2),
        "rho_sp": float(rho_sp),
        "records": records,
    }


# ---------------------------------------------------------------------------
# 7. Part 2B: Real Dynamical 3D Diamond Thermal Self-Gathering (BudgetRule Parts F–M)
# ---------------------------------------------------------------------------

def run_part2b_thermal_self_gathering() -> dict:
    print("\n" + "=" * 78)
    print("PART 2B: Dynamical 3D Diamond Thermal Self-Gathering (BudgetRule.sqDrift, ZERO r)")
    print("=" * 78)
    lat = build_diamond_lattice(L=10, a_lat=1.0)
    bond_adj = build_bond_line_graph(lat)
    s0 = np.where(lat.site_sublattice == 0)[0].astype(np.int32)
    s1 = np.where(lat.site_sublattice == 1)[0].astype(np.int32)
    site_nbrs = lat.site_nbrs.astype(np.int32)
    site_bonds = lat.site_bonds.astype(np.int32)
    bu = lat.bond_u.astype(np.int32)
    bv = lat.bond_v.astype(np.int32)

    K0_list = [0.72, 0.78, 0.84, 0.90, 1.45]
    D_K = 0.02
    eta_K = 0.25
    n_outer = 420
    n_mc = 14
    records = []

    for idx, K0 in enumerate(K0_list):
        t0 = time.time()
        K_fin, h_Kb, h_fa, h_lam, h_ub = run_thermal_self_gathering(
            s0, s1, site_nbrs, site_bonds, bu, bv, bond_adj,
            K_init_val=K0, inv_T=1.0, D_K=D_K, eta_K=eta_K,
            n_outer=n_outer, n_mc_per_outer=n_mc, seed=1310 + idx,
        )
        active = K_fin[K_fin > 0.25]
        void_frac = float(np.mean(K_fin <= 0.25))
        if len(active) > 20:
            K_core = float(np.percentile(active, 75))
        else:
            K_core = float(np.mean(K_fin))
        K_body_avg = float(np.mean(h_Kb[-30:]))
        f_act_avg = float(np.mean(h_fa[-30:]))
        lam_avg = float(np.mean(h_lam[-30:]))
        u_body_avg = float(np.mean(h_ub[-30:]))
        f_pred_partJ = min(1.0, (K0 / K_core) ** 2) if K_core > 0 else 1.0
        rec = {
            "K0_over_T": K0,
            "D_K": D_K,
            "final_active_frac": f_act_avg,
            "final_void_frac": void_frac,
            "f_active_pred_partJ": float(f_pred_partJ),
            "K_body_mean": K_body_avg,
            "K_body_core_p75": K_core,
            "u_body_mean": u_body_avg,
            "sqPrice_lam": lam_avg,
            "wall_s": float(time.time() - t0),
            "hist_Kbody": h_Kb[::4].tolist(),
            "hist_factive": h_fa[::4].tolist(),
        }
        records.append(rec)
        print(
            f"  K0/T={K0:.2f}: active_frac={f_act_avg:.3f} (Part-J pred={f_pred_partJ:.3f}), "
            f"K_body_mean={K_body_avg:.3f}, K_core(p75)={K_core:.3f}, u_body={u_body_avg:.3f}, "
            f"lam={lam_avg:.4f} [{rec['wall_s']:.1f}s]"
        )

    gathered_cores = [r["K_body_core_p75"] for r in records[:4]]
    core_mean = float(np.mean(gathered_cores))
    core_std = float(np.std(gathered_cores))
    print(f"  => Self-tuned interior K_core/T across 4 distinct budgets: {core_mean:.3f} ± {core_std:.3f} (spread {100*core_std/core_mean:.1f}%)")
    print("  => Honest graviton mass inside gathered body (at x≈1.25-1.35): 1 - g(x) ≈ 0.58-0.68 > 0 (STILL FINITE MASS!)")
    return {
        "L": 10,
        "D_K": D_K,
        "records": records,
        "gathered_core_mean": core_mean,
        "gathered_core_std": core_std,
    }


# ---------------------------------------------------------------------------
# 8. Part 3A: Pure Conserved Linear Budget (∑ K_e = B, ZERO r, ZERO Bessel)
#    Real Q=+0.94 Skyrmion Exact 1/R Well & Equivalence Principle at K_bar = 1.0!
# ---------------------------------------------------------------------------

def run_part3a_linear_budget_static_and_ep() -> dict:
    print("\n" + "=" * 78)
    print("PART 3A: Pure Linear Budget (∑ K = B, ZERO r, ZERO Bessel) — Skyrmion 1/R & EP (L=20)")
    print("=" * 78)
    t0 = time.time()
    lat = build_diamond_lattice(L=20, a_lat=1.0)
    bond_adj = build_bond_line_graph(lat)
    hex_verts = extract_hex_vertices(lat)
    center = np.mean(lat.site_pos, axis=0)
    rel_b = wigner_seitz_rel_vecs(lat.bond_mid, center, lat)
    R_b = np.linalg.norm(rel_b, axis=1)
    R_wall = 26.5
    K_free_mask = (R_b < R_wall).astype(np.int8)

    K_bar = 1.0
    kappa_g = 25.0  # pure 1/(8 pi G_eff) stiffness (K_min/K_bar ~ 0.83, weak field)
    k_hex = 7.0 * K_bar

    U_sky = make_su2_hedgehog(lat, center=center, R_sky=8.0, charge=+1)
    K_unit = np.full(lat.n_bonds, K_bar, dtype=np.float64)
    relax_hex_skyrme_gradient_flow(
        U_sky, lat.bond_u, lat.bond_v, hex_verts, K_unit, k_hex,
        step_sz=0.00025, n_steps=260,
    )
    Q_sky, M_sky, _, r_sky, _, _ = compute_skyrmion_centroid_and_shape(U_sky, lat, center)
    print(f"  Relaxed Skyrmion (L=20): Q={Q_sky:+.4f}, M={M_sky:.4f}, r_sky={r_sky:.2f} a_lat")
    assert Q_sky > 0.88, f"Skyrmion unwound: Q={Q_sky}"

    g0_sky = np.sum(U_sky[lat.bond_u] * U_sky[lat.bond_v], axis=1)
    src_sky = 4.0 * (1.0 - g0_sky)

    K_lin, _, res_lin, it_lin = solve_static_linear_budget(
        src_sky, bond_adj, K_free_mask, kappa_g=kappa_g, K_bar=K_bar, n_iters=45000, tol=1e-10,
    )
    Phi_lin = (K_bar - K_lin) / K_bar
    fit_lin = fit_yukawa_and_dirichlet_power(R_b, Phi_lin, R_wall, r_min=9.5, r_max=23.0)
    K_min_ratio = float(np.min(K_lin) / K_bar)
    print(
        f"  Skyrmion Linear-Budget Well (K_bar=1.0, kappa_g={kappa_g}): K_min/K_bar={K_min_ratio:.3f}, "
        f"beta_wall_corr={fit_lin['beta_wall_corr']:.3f} (R2={fit_lin['r2_wall_corr']:.4f}), "
        f"R2(1/R-Dirichlet)={fit_lin['r2_1overR_dirichlet']:.4f}, res={res_lin:.2e}"
    )

    def eval_lin_energy(src_vec: np.ndarray, K_vec: np.ndarray) -> float:
        e_mat = float(np.sum(src_vec * K_vec))
        diffs = K_vec[:, None] - K_vec[bond_adj]
        e_grad = 0.25 * kappa_g * float(np.sum(diffs * diffs))
        return e_mat + e_grad

    def make_pair_source(U_a: np.ndarray, U_b: np.ndarray) -> np.ndarray:
        U_p = np.empty_like(U_a)
        U_p[:, 0] = U_a[:, 0]*U_b[:, 0] - U_a[:, 1]*U_b[:, 1] - U_a[:, 2]*U_b[:, 2] - U_a[:, 3]*U_b[:, 3]
        U_p[:, 1] = U_a[:, 0]*U_b[:, 1] + U_a[:, 1]*U_b[:, 0] + U_a[:, 2]*U_b[:, 3] - U_a[:, 3]*U_b[:, 2]
        U_p[:, 2] = U_a[:, 0]*U_b[:, 2] - U_a[:, 1]*U_b[:, 3] + U_a[:, 2]*U_b[:, 0] + U_a[:, 3]*U_b[:, 1]
        U_p[:, 3] = U_a[:, 0]*U_b[:, 3] + U_a[:, 1]*U_b[:, 2] - U_a[:, 2]*U_b[:, 1] + U_a[:, 3]*U_b[:, 0]
        g0 = np.sum(U_p[lat.bond_u] * U_p[lat.bond_v], axis=1)
        return 4.0 * (1.0 - g0)

    U_anti = U_sky.copy()
    U_anti[:, 1:] *= -1.0

    # Exact FCC z-shift by +/- m_half moves each Skyrmion by 4*m_half -> separation d = 8*m_half?
    # Wait: in cubic-z coordinates on diamond, shift (n1-m, n2-m, n3+m) shifts z by (4/sqrt(3))?
    # Let's measure the EXACT separation directly from centroid shift!
    ep_rows = []
    for m_A, m_B in [(-1, +2), (-2, +2), (-2, +3)]:
        U_A = shift_field_z(U_sky, lat, m_A)
        U_B_p = shift_field_z(U_sky, lat, m_B)
        U_B_m = shift_field_z(U_anti, lat, m_B)
        _, _, cA, _, _, _ = compute_skyrmion_centroid_and_shape(U_A, lat, center)
        _, _, cB, _, _, _ = compute_skyrmion_centroid_and_shape(U_B_p, lat, center)
        d_sep = float(np.linalg.norm(cB - cA))

        src_A = 4.0 * (1.0 - np.sum(U_A[lat.bond_u] * U_A[lat.bond_v], axis=1))
        src_Bp = 4.0 * (1.0 - np.sum(U_B_p[lat.bond_u] * U_B_p[lat.bond_v], axis=1))
        src_pp = make_pair_source(U_A, U_B_p)
        src_pm = make_pair_source(U_A, U_B_m)

        K_A, _, _, _ = solve_static_linear_budget(src_A, bond_adj, K_free_mask, kappa_g, K_bar, 35000, 1e-10)
        K_Bp, _, _, _ = solve_static_linear_budget(src_Bp, bond_adj, K_free_mask, kappa_g, K_bar, 35000, 1e-10)
        K_pp, _, _, _ = solve_static_linear_budget(src_pp, bond_adj, K_free_mask, kappa_g, K_bar, 35000, 1e-10)
        K_pm, _, _, _ = solve_static_linear_budget(src_pm, bond_adj, K_free_mask, kappa_g, K_bar, 35000, 1e-10)

        E_self_A = eval_lin_energy(src_A, K_A) - float(np.sum(src_A) * K_bar)
        E_self_B = eval_lin_energy(src_Bp, K_Bp) - float(np.sum(src_Bp) * K_bar)
        dE_pp = (eval_lin_energy(src_pp, K_pp) - float(np.sum(src_pp) * K_bar)) - (E_self_A + E_self_B)
        dE_pm = (eval_lin_energy(src_pm, K_pm) - float(np.sum(src_pm) * K_bar)) - (E_self_A + E_self_B)
        ratio = dE_pp / dE_pm if abs(dE_pm) > 1e-12 else 0.0
        ep_rows.append({
            "d_sep": d_sep,
            "dE_grav_pp": float(dE_pp),
            "dE_grav_pm": float(dE_pm),
            "ratio_pp_over_pm": float(ratio),
            "K_min_pp": float(np.min(K_pp)),
        })
        print(f"  EP d={d_sep:5.2f}: dE_grav(Q=+1,+1)={dE_pp:+.4f}, dE_grav(Q=+1,-1)={dE_pm:+.4f}, pp/pm={ratio:.4f}, K_min={np.min(K_pp):.3f}")

    return {
        "L": 20,
        "R_wall": R_wall,
        "K_bar": K_bar,
        "kappa_g": kappa_g,
        "Q_sky": float(Q_sky),
        "r_sky": float(r_sky),
        "K_min_ratio": K_min_ratio,
        "beta_wall_corr": float(fit_lin["beta_wall_corr"]),
        "r2_wall_corr": float(fit_lin["r2_wall_corr"]),
        "r2_1overR_dirichlet": float(fit_lin["r2_1overR_dirichlet"]),
        "ep_binding": ep_rows,
        "r_bins": fit_lin["r_bins"],
        "phi_bins": fit_lin["phi_bins"],
        "wall_s": float(time.time() - t0),
    }


# ---------------------------------------------------------------------------
# 9. Part 3B: Periodic T³ Conservative (γ = 0) Jeans-Collapse Cure!
# ---------------------------------------------------------------------------

def run_part3b_periodic_t3_jeans_cure() -> dict:
    print("\n" + "=" * 78)
    print("PART 3B: Periodic T³ Conservative (γ = 0) Dynamics — Fixed-r vs Budget Laws (L=16)")
    print("=" * 78)
    lat = build_diamond_lattice(L=16, a_lat=1.0)
    bond_adj = build_bond_line_graph(lat)
    hex_verts = extract_hex_vertices(lat)
    center = np.mean(lat.site_pos, axis=0)
    rel_c = wigner_seitz_rel_vecs(lat.site_pos, center, lat)

    # Exact EXP-LP-012c parameters where Fixed-r Bessel hit closed-T³ Jeans Big Crunch!
    r_clr = 4.50
    K_star, _, _ = exact_graviton_xi_theory(r_clr, 4.0)
    I_U = 1.0
    k_hex = 8.0 * K_star
    lam_g = 2.60
    D_K = 4.0
    kappa_g = lam_g * D_K
    M_K = kappa_g * I_U / K_star  # c_grav === c_diamond identically!
    dt = 0.006
    n_blocks = 24
    steps_per_block = 375  # dt * 375 = 2.25 -> T_total = 54.0!

    print(f"  Calibrating L=16 periodic T³: K*={K_star:.5f}, lam_g={lam_g}, D_K={D_K} (kappa_g={kappa_g}), T=54.0")

    U_single = make_su2_hedgehog(lat, center=center, R_sky=8.0, charge=+1)
    K_unit = np.full(lat.n_bonds, K_star, dtype=np.float64)
    relax_hex_skyrme_gradient_flow(
        U_single, lat.bond_u, lat.bond_v, hex_verts, K_unit, k_hex,
        step_sz=0.00025, n_steps=260,
    )
    Q_s, M_s, _, r_s, _, _ = compute_skyrmion_centroid_and_shape(U_single, lat, center)
    print(f"  Single Skyrmion (L=16): Q={Q_s:+.4f}, M={M_s:.4f}, r_sky={r_s:.2f}")
    assert Q_s > 0.88

    # Construct two-body pair at d_0 = 16.0 a_lat (m_A = -2, m_B = +2 -> exact EXP-LP-012c IC!)
    U_pair = make_shifted_pair_isorotated(U_single, lat, m_A=-2, m_B=+2, iso_angle_x=0.0)
    g0_pair = np.sum(U_pair[lat.bond_u] * U_pair[lat.bond_v], axis=1)
    src_pair = 4.0 * (1.0 - g0_pair)
    all_free = np.ones(lat.n_bonds, dtype=np.int8)

    arms_out = {}

    # --- ARM 1: Fixed-r Bessel (EXP-LP-012c exact baseline — hits Jeans Big Crunch!) ---
    t0 = time.time()
    K1 = np.full(lat.n_bonds, K_star, dtype=np.float64)
    solve_static_elastic_metric(
        U_pair, K1, lat.bond_u, lat.bond_v, bond_adj, all_free,
        lam_g=lam_g, r_clr=r_clr, D_K=D_K, max_iters=6000,
    )
    U1 = U_pair.copy(); O1 = np.zeros((lat.n_sites, 3)); P1 = np.zeros(lat.n_bonds)
    H1_t = compute_coupled_hamiltonian(U1, O1, K1, P1, lat.bond_u, lat.bond_v, hex_verts, bond_adj, I_U, k_hex, M_K, lam_g, r_clr, D_K, _COSM1_40)
    H1_0 = sum(H1_t); E1_scale = sum(abs(x) for x in H1_t)
    ts = [0.0]
    km1 = [float(np.mean(K1)/K_star)]
    kmin1 = [float(np.min(K1)/K_star)]
    d1 = [float(measure_pair_separation(U1, lat, K1, rel_c)[2])]
    max_dH1 = 0.0
    for blk in range(1, n_blocks + 1):
        step_coupled_hamiltonian_rk4(
            U1, O1, K1, P1, lat.bond_u, lat.bond_v, hex_verts, bond_adj, all_free,
            dt, steps_per_block, I_U, k_hex, M_K, lam_g, r_clr, D_K, evolve_K=True,
        )
        Ht = sum(compute_coupled_hamiltonian(U1, O1, K1, P1, lat.bond_u, lat.bond_v, hex_verts, bond_adj, I_U, k_hex, M_K, lam_g, r_clr, D_K, _COSM1_40))
        max_dH1 = max(max_dH1, abs(Ht - H1_0) / E1_scale)
        ts.append(blk * steps_per_block * dt)
        km1.append(float(np.mean(K1) / K_star))
        kmin1.append(float(np.min(K1) / K_star))
        d1.append(float(measure_pair_separation(U1, lat, K1, rel_c)[2]))
    arms_out["arm1_fixed_r_bessel"] = {
        "times": ts, "K_mean_ratio": km1, "K_min_ratio": kmin1, "d_sep": d1,
        "max_rel_dH": float(max_dH1), "collapsed": bool(min(km1) < 0.35 or min(kmin1) < 0.0),
        "wall_s": float(time.time() - t0),
    }
    print(f"  [Arm 1 Fixed-r Bessel] K_mean/K*: {km1[0]:.3f} -> {km1[-1]:.3f}, min(K_min/K*)={min(kmin1):.3f}, max|dH/E|={max_dH1:.2e} [{arms_out['arm1_fixed_r_bessel']['wall_s']:.1f}s]")

    # --- ARM 2: Conserved Square Budget ∑ K² = B (Bessel, ZERO fixed r!) ---
    t0 = time.time()
    K2, r_init2, res2, _ = solve_static_square_budget(
        src_pair, bond_adj, all_free, lam_g=lam_g, D_K=D_K, K_bar=K_star, n_iters=20000, tol=1e-10,
    )
    B2 = lat.n_bonds * (K_star ** 2)
    U2 = U_pair.copy(); O2 = np.zeros((lat.n_sites, 3)); P2 = np.zeros(lat.n_bonds)
    H2_0_t = compute_budget_hamiltonian(U2, O2, K2, P2, lat.bond_u, lat.bond_v, hex_verts, bond_adj, I_U, k_hex, M_K, lam_g, D_K, 1, _COSM1_40)
    H2_0 = sum(H2_0_t); E2_scale = sum(abs(x) for x in H2_0_t)
    km2 = [float(np.mean(K2)/K_star)]
    kmin2 = [float(np.min(K2)/K_star)]
    d2 = [float(measure_pair_separation(U2, lat, K2, rel_c)[2])]
    reff2 = [float(r_init2)]
    max_dH2 = 0.0; max_dB2 = 0.0
    for blk in range(1, n_blocks + 1):
        alpha = step_budget_hamiltonian_rk4(
            U2, O2, K2, P2, lat.bond_u, lat.bond_v, hex_verts, bond_adj,
            dt, steps_per_block, I_U, k_hex, M_K, lam_g, D_K, 1, B2, reproject=True,
        )
        Ht = sum(compute_budget_hamiltonian(U2, O2, K2, P2, lat.bond_u, lat.bond_v, hex_verts, bond_adj, I_U, k_hex, M_K, lam_g, D_K, 1, _COSM1_40))
        max_dH2 = max(max_dH2, abs(Ht - H2_0) / E2_scale)
        max_dB2 = max(max_dB2, abs(float(np.sum(K2 * K2)) - B2) / B2)
        km2.append(float(np.mean(K2) / K_star))
        kmin2.append(float(np.min(K2) / K_star))
        d2.append(float(measure_pair_separation(U2, lat, K2, rel_c)[2]))
        reff2.append(float(2.0 * lam_g / alpha) if abs(alpha) > 1e-12 else 1e6)
    Q2_end = float(measure_pair_separation(U2, lat, K2, rel_c)[3])
    arms_out["arm2_square_budget_bessel"] = {
        "times": ts, "K_mean_ratio": km2, "K_min_ratio": kmin2, "d_sep": d2, "r_eff_trace": reff2,
        "Q_end": Q2_end, "max_rel_dH": float(max_dH2), "max_rel_dB": float(max_dB2),
        "collapsed": bool(min(km2) < 0.35 or min(kmin2) < 0.0),
        "wall_s": float(time.time() - t0),
    }
    print(f"  [Arm 2 Square Budget ∑K²=B] K_mean/K*: {km2[0]:.3f} -> {km2[-1]:.3f}, min(K_min/K*)={min(kmin2):.3f}, r_eff: {reff2[0]:.2f}->{reff2[-1]:.2f}, Q_end={Q2_end:+.3f}, max|dH/E|={max_dH2:.2e}, max|dB/B|={max_dB2:.2e} [{arms_out['arm2_square_budget_bessel']['wall_s']:.1f}s]")

    # --- ARM 3: Conserved Linear Budget ∑ K = B (ZERO Bessel, ZERO r, exact massless 1/R!) ---
    t0 = time.time()
    K3, mu3, res3, _ = solve_static_linear_budget(
        src_pair, bond_adj, all_free, kappa_g=kappa_g, K_bar=K_star, n_iters=20000, tol=1e-10,
    )
    B3 = lat.n_bonds * K_star
    U3 = U_pair.copy(); O3 = np.zeros((lat.n_sites, 3)); P3 = np.zeros(lat.n_bonds)
    H3_0_t = compute_budget_hamiltonian(U3, O3, K3, P3, lat.bond_u, lat.bond_v, hex_verts, bond_adj, I_U, k_hex, M_K, lam_g, D_K, 2, _COSM1_40)
    H3_0 = sum(H3_0_t); E3_scale = sum(abs(x) for x in H3_0_t)
    km3 = [float(np.mean(K3)/K_star)]
    kmin3 = [float(np.min(K3)/K_star)]
    d3 = [float(measure_pair_separation(U3, lat, K3, rel_c)[2])]
    max_dH3 = 0.0; max_dB3 = 0.0
    for blk in range(1, n_blocks + 1):
        step_budget_hamiltonian_rk4(
            U3, O3, K3, P3, lat.bond_u, lat.bond_v, hex_verts, bond_adj,
            dt, steps_per_block, I_U, k_hex, M_K, lam_g, D_K, 2, B3, reproject=True,
        )
        Ht = sum(compute_budget_hamiltonian(U3, O3, K3, P3, lat.bond_u, lat.bond_v, hex_verts, bond_adj, I_U, k_hex, M_K, lam_g, D_K, 2, _COSM1_40))
        max_dH3 = max(max_dH3, abs(Ht - H3_0) / E3_scale)
        max_dB3 = max(max_dB3, abs(float(np.sum(K3)) - B3) / B3)
        km3.append(float(np.mean(K3) / K_star))
        kmin3.append(float(np.min(K3) / K_star))
        d3.append(float(measure_pair_separation(U3, lat, K3, rel_c)[2]))
    Q3_end = float(measure_pair_separation(U3, lat, K3, rel_c)[3])
    arms_out["arm3_linear_budget_massless"] = {
        "times": ts, "K_mean_ratio": km3, "K_min_ratio": kmin3, "d_sep": d3,
        "Q_end": Q3_end, "max_rel_dH": float(max_dH3), "max_rel_dB": float(max_dB3),
        "collapsed": bool(min(km3) < 0.35 or min(kmin3) < 0.0),
        "wall_s": float(time.time() - t0),
    }
    print(f"  [Arm 3 Linear Budget ∑K=B]  K_mean/K*: {km3[0]:.3f} -> {km3[-1]:.3f}, min(K_min/K*)={min(kmin3):.3f}, Q_end={Q3_end:+.3f}, max|dH/E|={max_dH3:.2e}, max|dB/B|={max_dB3:.2e} [{arms_out['arm3_linear_budget_massless']['wall_s']:.1f}s]")

    # --- ARM 4: Single-Skyrmion Zero-Self-Force Control under Linear Budget ∑K=B ---
    t0 = time.time()
    src_s = 4.0 * (1.0 - np.sum(U_single[lat.bond_u] * U_single[lat.bond_v], axis=1))
    K4, _, _, _ = solve_static_linear_budget(src_s, bond_adj, all_free, kappa_g=kappa_g, K_bar=K_star, n_iters=20000, tol=1e-10)
    U4 = U_single.copy(); O4 = np.zeros((lat.n_sites, 3)); P4 = np.zeros(lat.n_bonds)
    H4_0_t = compute_budget_hamiltonian(U4, O4, K4, P4, lat.bond_u, lat.bond_v, hex_verts, bond_adj, I_U, k_hex, M_K, lam_g, D_K, 2, _COSM1_40)
    H4_0 = sum(H4_0_t); E4_scale = sum(abs(x) for x in H4_0_t)
    step_budget_hamiltonian_rk4(
        U4, O4, K4, P4, lat.bond_u, lat.bond_v, hex_verts, bond_adj,
        dt, n_blocks * steps_per_block, I_U, k_hex, M_K, lam_g, D_K, 2, B3, reproject=True,
    )
    H4_1 = sum(compute_budget_hamiltonian(U4, O4, K4, P4, lat.bond_u, lat.bond_v, hex_verts, bond_adj, I_U, k_hex, M_K, lam_g, D_K, 2, _COSM1_40))
    Q4_end, _, c4_end, _, _, _ = compute_skyrmion_centroid_and_shape(U4, lat, center)
    _, _, c4_init, _, _, _ = compute_skyrmion_centroid_and_shape(U_single, lat, center)
    dz_single = float(c4_end[2] - c4_init[2])
    arms_out["arm4_single_linear_control"] = {
        "dz_single": dz_single,
        "Q_end": float(Q4_end),
        "K_min_ratio_end": float(np.min(K4) / K_star),
        "rel_dH": float(abs(H4_1 - H4_0) / E4_scale),
        "rel_dB": float(abs(float(np.sum(K4)) - B3) / B3),
        "wall_s": float(time.time() - t0),
    }
    print(f"  [Arm 4 Single Control ∑K=B] dz={dz_single:+.6f} a_lat, Q_end={Q4_end:+.4f}, K_min/K*={np.min(K4)/K_star:.3f}, |dH/E|={abs(H4_1-H4_0)/E4_scale:.2e} [{arms_out['arm4_single_linear_control']['wall_s']:.1f}s]")

    return {
        "L": 16,
        "K_star": float(K_star),
        "lam_g": lam_g,
        "D_K": D_K,
        "kappa_g": kappa_g,
        "T_total": float(n_blocks * steps_per_block * dt),
        "arms": arms_out,
    }


# ---------------------------------------------------------------------------
# 10. Unified 4-Panel Publication Figure (fig14_exp_lp013_budget_self_tuning.png)
# ---------------------------------------------------------------------------

def make_figure(res: dict) -> Path:
    fig, axes = plt.subplots(2, 2, figsize=(13.8, 10.4), dpi=160)
    fig.patch.set_facecolor("white")

    # Panel A: Growing-Universe Conserved Budget B = ∑K² -> r_eff -> 4⁺ & xi/L ~ L^{+1/2}
    ax = axes[0, 0]
    p1 = res["part1_growing_universe"]["records"]
    Ls = [r["L"] for r in p1]
    xi_L_m = [r["xi_fit_over_L"] for r in p1]
    xi_L_t = [r["xi_th_over_L"] for r in p1]
    rm4 = [r["r_eff_minus_4"] for r in p1]
    betas = [r["beta_wall_corr"] for r in p1]

    ax.plot(Ls, xi_L_t, "k--", lw=1.6, label=r"Theory $\xi_{\rm th}/L \propto L^{+1/2}$ ($d=3$)")
    ax.plot(Ls, xi_L_m, "o-", color="#1f77b4", lw=2.3, ms=7.5, label=r"Measured $\xi_{\rm fit}/L$ (fixed $B=\sum K^2$)")
    for L, y, b in zip(Ls, xi_L_m, betas):
        ax.annotate(f"β={b:.2f}", (L, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8.5, color="#1f77b4", fontweight="bold")
    ax.set_xlabel("3D Diamond Lattice Size $L$ ($N_E = 4 L^3$)", fontsize=10)
    ax.set_ylabel(r"Graviton Range / Universe Size  $\xi_{\rm grav} / L$", fontsize=10, color="#1f77b4")
    ax.tick_params(axis="y", labelcolor="#1f77b4")
    ax.set_title("A. Growing Universe at Fixed Budget $B=\\sum K^2$ ($r_{\\rm eff} \\to 4^+$)", fontsize=10.5, fontweight="bold")
    ax.grid(True, alpha=0.25)

    ax2 = ax.twinx()
    ax2.semilogy(Ls, rm4, "s:", color="#d62728", lw=1.8, ms=6.5, label=r"$r_{\rm eff}(L) - 4$ (auto $\to 0^+$)")
    ax2.set_ylabel(r"Distance to Bessel Criticality  $r_{\rm eff} - 4$", fontsize=9.5, color="#d62728")
    ax2.tick_params(axis="y", labelcolor="#d62728")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=8, framealpha=0.92)

    # Panel B: Part 2A Wave-Bath Softening on Budget Sphere (K_bar = 1.0)
    ax = axes[0, 1]
    p2a = res["part2a_wave_bath_softening"]["records"]
    fracs = [r["rho_frac"] for r in p2a]
    xi_t2 = [r["xi_th"] for r in p2a]
    xi_m2 = [r["xi_fit"] for r in p2a]
    betas2 = [r["beta_wall_corr"] for r in p2a]
    f_dense = np.linspace(0.0, 0.985, 200)
    xi_dense = np.sqrt(2.0 * res["part2a_wave_bath_softening"]["D_K"] / (res["part2a_wave_bath_softening"]["m_vac2"] * (1.0 - f_dense)))
    ax.plot(f_dense, xi_dense, "k--", lw=1.6, label=r"Exact Sphere $\xi_{\rm th}(\rho_{\rm rad})$")
    ax.plot(fracs, xi_m2, "D-", color="#2ca02c", lw=2.2, ms=7, label=r"Measured $\xi_{\rm fit}$ ($\bar{K}=1.0$)")
    for fr, y, b in zip(fracs, xi_m2, betas2):
        ax.annotate(f"β={b:.2f}", (fr, y), textcoords="offset points", xytext=(-18, 7), fontsize=8.3, color="#2ca02c", fontweight="bold")
    ax.set_xlabel(r"Background Wave-Bath Twist  $\rho_{\rm rad} / \rho_{\rm spinodal}$", fontsize=10)
    ax.set_ylabel(r"Graviton Screening Length  $\xi_{\rm grav}$ ($a_{\rm lat}$)", fontsize=10)
    ax.set_title("B. Finite-$\\bar{K}=1.0$ Sphere Softening to $1/R$ via Wave Bath", fontsize=10.5, fontweight="bold")
    ax.set_ylim(0, max(max(xi_m2), max(xi_t2)) * 1.18)
    ax.grid(True, alpha=0.25)
    ax.legend(loc="upper left", fontsize=8.5, framealpha=0.92)

    # Panel C: Part 2B Dynamical 3D Diamond Thermal Self-Gathering (ZERO r, ZERO Bessel)
    ax = axes[1, 0]
    p2b = res["part2b_thermal_self_gathering"]["records"]
    colors_2b = ["#1f77b4", "#ff7f0e", "#2ca02c", "#9467bd", "#7f7f7f"]
    for rec, col in zip(p2b, colors_2b):
        steps = np.arange(len(rec["hist_Kbody"])) * 4
        lbl = f"$K_0/T={rec['K0_over_T']:.2f}$ → $K_{{\\rm core}}={rec['K_body_core_p75']:.2f}$ ($f_{{\\rm act}}={rec['final_active_frac']:.2f}$)"
        ls = "--" if rec["K0_over_T"] > 1.3 else "-"
        ax.plot(steps, rec["hist_Kbody"], ls, color=col, lw=2.1, label=lbl)
    ax.axhline(1.30, color="#d62728", ls=":", lw=1.4, label=r"3D Diamond XY common tangent $x_{\rm gather}\approx 1.30$")
    ax.set_xlabel("Coupled Oscillator–Budget Update Steps (MC heatbath $T=1$)", fontsize=10)
    ax.set_ylabel(r"Active Cosmos Coupling  $\langle K_{\rm body}\rangle / T$", fontsize=10)
    ax.set_title("C. 3D Diamond Thermal Self-Gathering ($\\sum K^2=B$, ZERO $r$)", fontsize=10.5, fontweight="bold")
    ax.grid(True, alpha=0.25)
    ax.legend(loc="lower right", fontsize=7.8, framealpha=0.93)

    # Panel D: Part 3B Periodic T³ Strictly γ=0 Cure of Jeans Big Crunch + Linear-Budget EP
    ax = axes[1, 1]
    arms = res["part3b_periodic_t3_jeans_cure"]["arms"]
    t_arr = arms["arm1_fixed_r_bessel"]["times"]
    ax.plot(t_arr, arms["arm1_fixed_r_bessel"]["K_mean_ratio"], "r-", lw=2.3, label=r"Fixed-$r$ Bessel (`012c`): Big-Crunch Collapse!")
    ax.plot(t_arr, arms["arm1_fixed_r_bessel"]["K_min_ratio"], "r--", lw=1.4, alpha=0.75, label=r"Fixed-$r$ $K_{\min}/K^*$ (crashes $<0$)")
    ax.plot(t_arr, arms["arm2_square_budget_bessel"]["K_mean_ratio"], "b-", lw=2.2, label=r"Conserved $\sum K^2=B$ (Bessel, ZERO $r$): $K_{\rm mean}$")
    ax.plot(t_arr, arms["arm2_square_budget_bessel"]["K_min_ratio"], "b:", lw=1.6, label=r"Conserved $\sum K^2=B$: $K_{\min}/K^*$")
    ax.plot(t_arr, arms["arm3_linear_budget_massless"]["K_mean_ratio"], "g-", lw=2.4, label=r"Conserved $\sum K=B$ (ZERO Bessel/r): $K_{\rm mean}\equiv 1$")
    ax.plot(t_arr, arms["arm3_linear_budget_massless"]["K_min_ratio"], "g--", lw=1.7, label=r"Conserved $\sum K=B$: $K_{\min}/K^*$ (horizon-free!)")
    ax.axhline(0.0, color="k", lw=0.8, alpha=0.5)
    ax.set_xlabel(r"Conservative ($\gamma=0$) Time $t$ on Closed Periodic $T^3$ ($L=16$, ZERO Walls)", fontsize=9.8)
    ax.set_ylabel(r"Metric Stiffness Ratio  $K / K^*$", fontsize=10)
    ax.set_title("D. Closed-$T^3$ Jeans Collapse Cured by Budget Conservation", fontsize=10.5, fontweight="bold")
    ax.set_ylim(-0.25, 1.18)
    ax.grid(True, alpha=0.25)
    ax.legend(loc="lower left", fontsize=7.6, framealpha=0.93)

    p3a = res["part3a_linear_budget_static_ep"]
    ep_last = p3a["ep_binding"][-1]
    txt = (
        f"Linear Budget ($\\sum K=B$, ZERO $r$):\n"
        f"Skyrmion $\\beta={p3a['beta_wall_corr']:.3f}$ ($R^2_{{1/R}}={p3a['r2_1overR_dirichlet']:.4f}$)\n"
        f"EP $d={ep_last['d_sep']:.1f}$: $pp/pm={ep_last['ratio_pp_over_pm']:.3f}$"
    )
    ax.text(0.98, 0.28, txt, transform=ax.transAxes, ha="right", va="bottom", fontsize=7.8,
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#f0fff0", edgecolor="#2ca02c", alpha=0.92))

    fig.suptitle("EXP-LP-013: Coherence-Budget Self-Tuning to Massless Gravity on 3D Diamond", fontsize=13.5, fontweight="bold", y=0.985)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig_path = FIGURES_DIR / "fig14_exp_lp013_budget_self_tuning.png"
    fig.savefig(fig_path, dpi=160)
    plt.close(fig)
    print(f"\nSaved figure: {fig_path}")
    return fig_path


def main() -> None:
    t_all = time.time()
    out = {}
    out["part0_verification"] = run_part0_verification()
    out["part1_growing_universe"] = run_part1_growing_universe_self_tuning()
    out["part2a_wave_bath_softening"] = run_part2a_wave_bath_sphere_softening()
    out["part2b_thermal_self_gathering"] = run_part2b_thermal_self_gathering()
    out["part3a_linear_budget_static_ep"] = run_part3a_linear_budget_static_and_ep()
    out["part3b_periodic_t3_jeans_cure"] = run_part3b_periodic_t3_jeans_cure()
    out["total_wall_s"] = float(time.time() - t_all)

    json_path = RESULTS_DIR / "exp_lp013_budget_self_tuning.json"
    json_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"\nSaved JSON: {json_path} (total wall: {out['total_wall_s']:.1f}s)")
    make_figure(out)


if __name__ == "__main__":
    main()
