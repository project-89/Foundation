#!/usr/bin/env python3
"""
Numba-JIT 3D Diamond Inertial Kuramoto + Deterministic Bessel CLR Simulation Engine.

Implements the exact coupled physics formalized in Modules 28, 29A, and 29B:
  1. Inertial Kuramoto phase wave dynamics (Module 29A):
       dθ_i / dt = ω_i
       I_0 * dω_i / dt = -γ * ω_i + sum_{j ~ i} K_ij * sin(θ_j - θ_i)
  2. Deterministic Bessel CLR bond dynamics (LT-105 / LT-183):
       dK_ij / dt = η_K * (R_0(K_ij) * cos(θ_j - θ_i) - (2 / r) * K_ij),   K_ij >= 0
     where R_0(K) = I_1(K) / I_0(K) is evaluated to float64 machine precision
     via Gauss's exact continued fraction (zero overflow, zero LUT error).
  3. Exact Module 29A local continuity observables:
       c_i = -((1/2) I_0 ω_i^2 - (1/2) sum_{j~i} K_ij cos(θ_j - θ_i))
       J_ij = (1/2) K_ij (ω_i + ω_j) sin(θ_j - θ_i)
       local_production_i = dc_i/dt + sum_{j~i} J_ij  (== +γ ω_i^2 for fixed K)
  4. Exact Module 29B emergent spatial stiffness & acoustic metrics per A-tetrahedron:
       G_◇^aff(K)   = sum_a K_a δ_a δ_a^T,  det = 16 e_3(K)
       G_◇^relax(K) = G_◇^aff(K) - w(K) w(K)^T / S(K),  det = 256 K_0 K_1 K_2 K_3 / S(K)
       including T_2 off-diagonal shear, second-order E diagonal splitting, and (111) cleavage.
  5. Exact self-dual closed vortex loop & ring tracer on the 3D diamond dual lattice
     (discrete Stokes / Kirchhoff conservation verified at every adamantane cage).
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import numpy as np
from numba import njit

from diamond_lattice import DiamondLattice, DELTA_INT, A_PRIM_INT


# ---------------------------------------------------------------------------
# 1. Exact Machine-Precision Bessel Ratio R_0(K) = I_1(K) / I_0(K)
# ---------------------------------------------------------------------------

@njit(cache=True)
def bessel_r0_scalar(K: float) -> float:
    """
    Exact I_1(K) / I_0(K) for K >= 0 via backward evaluation of Gauss's continued fraction:
        I_n(K) / I_{n-1}(K) = K / (2n + K * (I_{n+1}(K) / I_n(K))).
    Overflow-free and accurate to < 1e-15 across all K >= 0.
    """
    if K <= 0.0:
        return 0.0
    n_max = int(2.0 * K) + 32
    if n_max < 40:
        n_max = 40
    r = 0.0
    for n in range(n_max, 0, -1):
        r = K / (2.0 * n + K * r)
    return r


@njit(cache=True)
def bessel_r0_array(K: np.ndarray) -> np.ndarray:
    out = np.empty_like(K)
    for i in range(K.shape[0]):
        out[i] = bessel_r0_scalar(K[i])
    return out


def bulk_clr_equilibrium(r: float) -> float:
    """
    Exact bulk fixed point K*(r) > 0 of R_0(K) = (2 / r) * K for aligned bonds (cos Δθ = 1).
    Returns 0.0 if r <= 4.0 (below the linear instability threshold).
    """
    if r <= 4.0:
        return 0.0
    lo, hi = 1e-12, max(2.0 * r, 10.0)
    while bessel_r0_scalar(hi) - (2.0 / r) * hi > 0.0:
        hi *= 2.0
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if bessel_r0_scalar(mid) - (2.0 / r) * mid > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------
# 2. Numba-JIT Force Evaluation & Symplectic / RK4 Integrators
# ---------------------------------------------------------------------------

@njit(cache=True)
def compute_rhs(
    theta: np.ndarray,
    omega: np.ndarray,
    K: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    I0: float,
    gamma: float,
    eta_K: float,
    r_clr: float,
    dtheta: np.ndarray,
    domega: np.ndarray,
    dK: np.ndarray,
) -> None:
    """Exact ODE right-hand side for coupled inertial Kuramoto + Bessel CLR on 3D diamond."""
    n_sites = theta.shape[0]
    n_bonds = K.shape[0]
    inv_I0 = 1.0 / I0

    for i in range(n_sites):
        dtheta[i] = omega[i]
        domega[i] = -gamma * omega[i] * inv_I0

    two_over_r = (2.0 / r_clr) if r_clr > 0.0 else 0.0

    for b in range(n_bonds):
        u = bond_u[b]
        v = bond_v[b]
        diff = theta[v] - theta[u]
        Kb = K[b]
        if Kb > 0.0:
            torque = Kb * math.sin(diff) * inv_I0
            domega[u] += torque
            domega[v] -= torque
        if eta_K > 0.0:
            r0 = bessel_r0_scalar(Kb)
            dK[b] = eta_K * (r0 * math.cos(diff) - two_over_r * Kb)
        else:
            dK[b] = 0.0


@njit(cache=True)
def step_rk4(
    theta: np.ndarray,
    omega: np.ndarray,
    K: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    dt: float,
    n_steps: int,
    I0: float,
    gamma: float,
    eta_K: float,
    r_clr: float,
    K_floor: float = 0.0,
) -> None:
    """In-place 4th-order Runge-Kutta integration for n_steps."""
    n_sites = theta.shape[0]
    n_bonds = K.shape[0]

    k1_th = np.empty(n_sites, dtype=np.float64)
    k1_om = np.empty(n_sites, dtype=np.float64)
    k1_K = np.empty(n_bonds, dtype=np.float64)

    k2_th = np.empty(n_sites, dtype=np.float64)
    k2_om = np.empty(n_sites, dtype=np.float64)
    k2_K = np.empty(n_bonds, dtype=np.float64)

    k3_th = np.empty(n_sites, dtype=np.float64)
    k3_om = np.empty(n_sites, dtype=np.float64)
    k3_K = np.empty(n_bonds, dtype=np.float64)

    k4_th = np.empty(n_sites, dtype=np.float64)
    k4_om = np.empty(n_sites, dtype=np.float64)
    k4_K = np.empty(n_bonds, dtype=np.float64)

    tmp_th = np.empty(n_sites, dtype=np.float64)
    tmp_om = np.empty(n_sites, dtype=np.float64)
    tmp_K = np.empty(n_bonds, dtype=np.float64)

    half_dt = 0.5 * dt
    sixth_dt = dt / 6.0

    for _ in range(n_steps):
        compute_rhs(theta, omega, K, bond_u, bond_v, I0, gamma, eta_K, r_clr, k1_th, k1_om, k1_K)

        for i in range(n_sites):
            tmp_th[i] = theta[i] + half_dt * k1_th[i]
            tmp_om[i] = omega[i] + half_dt * k1_om[i]
        if eta_K > 0.0:
            for b in range(n_bonds):
                val = K[b] + half_dt * k1_K[b]
                tmp_K[b] = val if val > K_floor else K_floor
        else:
            for b in range(n_bonds):
                tmp_K[b] = K[b]

        compute_rhs(tmp_th, tmp_om, tmp_K, bond_u, bond_v, I0, gamma, eta_K, r_clr, k2_th, k2_om, k2_K)

        for i in range(n_sites):
            tmp_th[i] = theta[i] + half_dt * k2_th[i]
            tmp_om[i] = omega[i] + half_dt * k2_om[i]
        if eta_K > 0.0:
            for b in range(n_bonds):
                val = K[b] + half_dt * k2_K[b]
                tmp_K[b] = val if val > K_floor else K_floor

        compute_rhs(tmp_th, tmp_om, tmp_K, bond_u, bond_v, I0, gamma, eta_K, r_clr, k3_th, k3_om, k3_K)

        for i in range(n_sites):
            tmp_th[i] = theta[i] + dt * k3_th[i]
            tmp_om[i] = omega[i] + dt * k3_om[i]
        if eta_K > 0.0:
            for b in range(n_bonds):
                val = K[b] + dt * k3_K[b]
                tmp_K[b] = val if val > K_floor else K_floor

        compute_rhs(tmp_th, tmp_om, tmp_K, bond_u, bond_v, I0, gamma, eta_K, r_clr, k4_th, k4_om, k4_K)

        for i in range(n_sites):
            theta[i] += sixth_dt * (k1_th[i] + 2.0 * k2_th[i] + 2.0 * k3_th[i] + k4_th[i])
            omega[i] += sixth_dt * (k1_om[i] + 2.0 * k2_om[i] + 2.0 * k3_om[i] + k4_om[i])
        if eta_K > 0.0:
            for b in range(n_bonds):
                val = K[b] + sixth_dt * (k1_K[b] + 2.0 * k2_K[b] + 2.0 * k3_K[b] + k4_K[b])
                K[b] = val if val > K_floor else K_floor


@njit(cache=True)
def compute_rhs_site_gamma(
    theta: np.ndarray,
    omega: np.ndarray,
    K: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    I0: float,
    gamma_site: np.ndarray,
    eta_K: float,
    r_clr: float,
    dtheta: np.ndarray,
    domega: np.ndarray,
    dK: np.ndarray,
) -> None:
    """Exact ODE RHS with per-site damping γ_i (e.g. γ_i=0 interior + absorbing sponge shell)."""
    n_sites = theta.shape[0]
    n_bonds = K.shape[0]
    inv_I0 = 1.0 / I0

    for i in range(n_sites):
        dtheta[i] = omega[i]
        domega[i] = -gamma_site[i] * omega[i] * inv_I0

    two_over_r = (2.0 / r_clr) if r_clr > 0.0 else 0.0

    for b in range(n_bonds):
        u = bond_u[b]
        v = bond_v[b]
        diff = theta[v] - theta[u]
        Kb = K[b]
        if Kb > 0.0:
            torque = Kb * math.sin(diff) * inv_I0
            domega[u] += torque
            domega[v] -= torque
        if eta_K > 0.0:
            r0 = bessel_r0_scalar(Kb)
            dK[b] = eta_K * (r0 * math.cos(diff) - two_over_r * Kb)
        else:
            dK[b] = 0.0


@njit(cache=True)
def step_rk4_site_gamma(
    theta: np.ndarray,
    omega: np.ndarray,
    K: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    dt: float,
    n_steps: int,
    I0: float,
    gamma_site: np.ndarray,
    eta_K: float,
    r_clr: float,
    K_floor: float = 1e-12,
) -> None:
    """In-place RK4 with per-site damping γ_i for open-vacuum (γ=0 interior + absorbing shell) tests."""
    n_sites = theta.shape[0]
    n_bonds = K.shape[0]

    k1_th = np.empty(n_sites, dtype=np.float64)
    k1_om = np.empty(n_sites, dtype=np.float64)
    k1_K = np.empty(n_bonds, dtype=np.float64)
    k2_th = np.empty(n_sites, dtype=np.float64)
    k2_om = np.empty(n_sites, dtype=np.float64)
    k2_K = np.empty(n_bonds, dtype=np.float64)
    k3_th = np.empty(n_sites, dtype=np.float64)
    k3_om = np.empty(n_sites, dtype=np.float64)
    k3_K = np.empty(n_bonds, dtype=np.float64)
    k4_th = np.empty(n_sites, dtype=np.float64)
    k4_om = np.empty(n_sites, dtype=np.float64)
    k4_K = np.empty(n_bonds, dtype=np.float64)
    tmp_th = np.empty(n_sites, dtype=np.float64)
    tmp_om = np.empty(n_sites, dtype=np.float64)
    tmp_K = np.empty(n_bonds, dtype=np.float64)

    half_dt = 0.5 * dt
    sixth_dt = dt / 6.0

    for _ in range(n_steps):
        compute_rhs_site_gamma(theta, omega, K, bond_u, bond_v, I0, gamma_site, eta_K, r_clr, k1_th, k1_om, k1_K)
        for i in range(n_sites):
            tmp_th[i] = theta[i] + half_dt * k1_th[i]
            tmp_om[i] = omega[i] + half_dt * k1_om[i]
        if eta_K > 0.0:
            for b in range(n_bonds):
                val = K[b] + half_dt * k1_K[b]
                tmp_K[b] = val if val > K_floor else K_floor
        else:
            for b in range(n_bonds):
                tmp_K[b] = K[b]

        compute_rhs_site_gamma(tmp_th, tmp_om, tmp_K, bond_u, bond_v, I0, gamma_site, eta_K, r_clr, k2_th, k2_om, k2_K)
        for i in range(n_sites):
            tmp_th[i] = theta[i] + half_dt * k2_th[i]
            tmp_om[i] = omega[i] + half_dt * k2_om[i]
        if eta_K > 0.0:
            for b in range(n_bonds):
                val = K[b] + half_dt * k2_K[b]
                tmp_K[b] = val if val > K_floor else K_floor
        else:
            for b in range(n_bonds):
                tmp_K[b] = K[b]

        compute_rhs_site_gamma(tmp_th, tmp_om, tmp_K, bond_u, bond_v, I0, gamma_site, eta_K, r_clr, k3_th, k3_om, k3_K)
        for i in range(n_sites):
            tmp_th[i] = theta[i] + dt * k3_th[i]
            tmp_om[i] = omega[i] + dt * k3_om[i]
        if eta_K > 0.0:
            for b in range(n_bonds):
                val = K[b] + dt * k3_K[b]
                tmp_K[b] = val if val > K_floor else K_floor
        else:
            for b in range(n_bonds):
                tmp_K[b] = K[b]

        compute_rhs_site_gamma(tmp_th, tmp_om, tmp_K, bond_u, bond_v, I0, gamma_site, eta_K, r_clr, k4_th, k4_om, k4_K)
        for i in range(n_sites):
            theta[i] += sixth_dt * (k1_th[i] + 2.0 * k2_th[i] + 2.0 * k3_th[i] + k4_th[i])
            omega[i] += sixth_dt * (k1_om[i] + 2.0 * k2_om[i] + 2.0 * k3_om[i] + k4_om[i])
        if eta_K > 0.0:
            for b in range(n_bonds):
                val = K[b] + sixth_dt * (k1_K[b] + 2.0 * k2_K[b] + 2.0 * k3_K[b] + k4_K[b])
                K[b] = val if val > K_floor else K_floor


@njit(cache=True)
def step_verlet_undamped(
    theta: np.ndarray,
    omega: np.ndarray,
    K: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    dt: float,
    n_steps: int,
    I0: float,
) -> None:
    """Symplectic velocity-Verlet integrator for exact undamped (γ=0, η_K=0) energy conservation."""
    n_sites = theta.shape[0]
    n_bonds = K.shape[0]
    inv_I0 = 1.0 / I0
    half_dt = 0.5 * dt
    acc = np.zeros(n_sites, dtype=np.float64)

    for b in range(n_bonds):
        u = bond_u[b]
        v = bond_v[b]
        f = K[b] * math.sin(theta[v] - theta[u]) * inv_I0
        acc[u] += f
        acc[v] -= f

    for _ in range(n_steps):
        for i in range(n_sites):
            omega[i] += half_dt * acc[i]
            theta[i] += dt * omega[i]
            acc[i] = 0.0
        for b in range(n_bonds):
            u = bond_u[b]
            v = bond_v[b]
            f = K[b] * math.sin(theta[v] - theta[u]) * inv_I0
            acc[u] += f
            acc[v] -= f
        for i in range(n_sites):
            omega[i] += half_dt * acc[i]


# ---------------------------------------------------------------------------
# 3. Module 29A Exact Local Continuity & Energy Observables
# ---------------------------------------------------------------------------

@njit(cache=True)
def compute_site_coherence_and_flux(
    theta: np.ndarray,
    omega: np.ndarray,
    K: np.ndarray,
    bond_u: np.ndarray,
    bond_v: np.ndarray,
    I0: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Exact Module 29A site-local quantities:
      - site_c[i]  = -((1/2) I0 ω_i^2 - (1/2) sum_{j~i} K_ij cos(θ_j - θ_i))
      - bond_J[b]  = (1/2) K_b (ω_u + ω_v) sin(θ_v - θ_u)   (oriented u -> v)
      - div_J[i]   = sum_{j~i} J_ij
    """
    n_sites = theta.shape[0]
    n_bonds = K.shape[0]
    site_c = np.empty(n_sites, dtype=np.float64)
    div_J = np.zeros(n_sites, dtype=np.float64)
    bond_J = np.empty(n_bonds, dtype=np.float64)

    for i in range(n_sites):
        site_c[i] = -0.5 * I0 * omega[i] * omega[i]

    for b in range(n_bonds):
        u = bond_u[b]
        v = bond_v[b]
        diff = theta[v] - theta[u]
        Kb = K[b]
        half_pot = 0.5 * Kb * math.cos(diff)
        site_c[u] += half_pot
        site_c[v] += half_pot

        Juv = 0.5 * Kb * (omega[u] + omega[v]) * math.sin(diff)
        bond_J[b] = Juv
        div_J[u] += Juv
        div_J[v] -= Juv

    return site_c, bond_J, div_J


def compute_total_energy(theta: np.ndarray, omega: np.ndarray, K: np.ndarray, lat: DiamondLattice, I0: float) -> tuple[float, float, float]:
    """Return (E_total, E_kinetic, E_potential) with E_pot = -sum_bonds K_b cos(Δθ_b)."""
    e_kin = 0.5 * I0 * float(np.sum(omega * omega))
    dth = theta[lat.bond_v] - theta[lat.bond_u]
    e_pot = -float(np.sum(K * np.cos(dth)))
    return e_kin + e_pot, e_kin, e_pot


# ---------------------------------------------------------------------------
# 4. Module 29B Live Emergent Affine & Relaxed Acoustic Metrics (Per Tetrahedron)
# ---------------------------------------------------------------------------

def compute_tetrahedral_metrics(K: np.ndarray, lat: DiamondLattice) -> dict[str, np.ndarray]:
    """
    Compute exact Module 29B clamped affine (`G_◇^aff`) and sublattice-relaxed
    bipartite acoustic (`G_◇^relax`) metrics on all L^3 A-sublattice tetrahedra.

    Returns dict of per-tetrahedron arrays (length n_cells = L^3):
      - S:             A_1 scalar breathing mode K0+K1+K2+K3
      - det_aff:       16 * e_3(K)
      - det_relax:     256 * K0*K1*K2*K3 / S  (0 where S <= 1e-12)
      - norm_det_relax: det_relax / (64 * (S/4)^3) in [0, 1] (0 = exact (111) cleavage, 1 = isotropic)
      - shear_T2:      sqrt(2 * (q01^2 + q02^2 + q12^2)) (first-order T_2 off-diagonal shear)
      - shear_E_diag:  std(diag(G_◇^relax)) (second-order E diagonal splitting; 0 identically for G_◇^aff!)
      - cleavage_mask: boolean mask where norm_det_relax < 0.05 (one or more bonds near-cleaved)
    """
    K4 = K.reshape(lat.n_cells, 4)
    K0, K1, K2, K3 = K4[:, 0], K4[:, 1], K4[:, 2], K4[:, 3]

    S = K0 + K1 + K2 + K3
    q01 = K0 - K1 - K2 + K3
    q02 = K0 - K1 + K2 - K3
    q12 = K0 + K1 - K2 - K3

    det_aff = 16.0 * (K0 * K1 * K2 + K0 * K1 * K3 + K0 * K2 * K3 + K1 * K2 * K3)
    safe_S = np.where(S > 1e-12, S, 1.0)
    det_relax = np.where(S > 1e-12, 256.0 * K0 * K1 * K2 * K3 / safe_S, 0.0)

    # Normalized determinant relative to isotropic tetrahedron of same S: det_iso = 64*(S/4)^3 = S^3
    iso_det = S ** 3
    norm_det_relax = np.where(iso_det > 1e-12, det_relax / np.where(iso_det > 1e-12, iso_det, 1.0), 0.0)

    # First-order T_2 off-diagonal shear Frobenius norm
    shear_T2 = np.sqrt(2.0 * (q01 * q01 + q02 * q02 + q12 * q12))

    # Diagonal entries of G_◇^relax: S - w_μ^2 / S with w = (q12, q02, q01)
    d0 = np.where(S > 1e-12, S - (q12 * q12) / safe_S, 0.0)
    d1 = np.where(S > 1e-12, S - (q02 * q02) / safe_S, 0.0)
    d2 = np.where(S > 1e-12, S - (q01 * q01) / safe_S, 0.0)
    d_mean = (d0 + d1 + d2) / 3.0
    # Second-order E diagonal splitting norm: sqrt((d0-mean)^2 + (d1-mean)^2 + (d2-mean)^2)
    shear_E_diag = np.sqrt((d0 - d_mean) ** 2 + (d1 - d_mean) ** 2 + (d2 - d_mean) ** 2)

    cleavage_mask = (S <= 1e-12) | (norm_det_relax < 0.05)
    return {
        "S": S,
        "det_aff": det_aff,
        "det_relax": det_relax,
        "norm_det_relax": norm_det_relax,
        "shear_T2": shear_T2,
        "shear_E_diag": shear_E_diag,
        "cleavage_mask": cleavage_mask,
    }


# ---------------------------------------------------------------------------
# 5. Exact Self-Dual Vortex Winding & Closed 3D Loop / Ring Tracer
# ---------------------------------------------------------------------------

@dataclass
class VortexLoop:
    """Single closed directed vortex filament on the self-dual 3D diamond lattice."""
    hex_indices: list[int]
    cages: list[int]
    length: int
    homology: tuple[int, int, int]
    is_ring: bool                  # True iff homology == (0, 0, 0) (contractible localized torus!)
    centroid: np.ndarray           # (3,) float64
    radius_gyration: float         # float64 (for rings)
    area_vec: np.ndarray           # (3,) float64 magnetic-dipole loop area vector (for rings)
    area_mag: float                # |area_vec|
    unwrapped_pts: np.ndarray      # (length+1, 3) float64 continuous 3D curve (for rings)


def compute_hex_windings(theta: np.ndarray, lat: DiamondLattice) -> tuple[np.ndarray, int]:
    """
    Compute exact integer winding W_h in {-1, 0, +1} on every girth-6 chair hexagon,
    and verify exact Kirchhoff conservation (max |div_c|) across all 2 L^3 adamantane cages.
    """
    dth = (theta[lat.bond_v] - theta[lat.bond_u] + np.pi) % (2.0 * np.pi) - np.pi
    hex_sum = np.sum(dth[lat.hex_bonds] * lat.hex_bond_signs, axis=1)
    winding = np.rint(hex_sum / (2.0 * np.pi)).astype(np.int64)
    cage_div = np.sum(winding[lat.cage_hexes] * lat.cage_hex_signs, axis=1)
    max_div = int(np.max(np.abs(cage_div)))
    return winding, max_div


def trace_vortex_loops(theta: np.ndarray, lat: DiamondLattice) -> tuple[list[VortexLoop], np.ndarray, int]:
    """
    Decompose all pierced chair hexagons into exact edge-disjoint closed directed loops
    on the self-dual 3D diamond lattice (guaranteed closed by discrete Stokes' theorem).
    """
    winding, max_div = compute_hex_windings(theta, lat)
    if max_div != 0:
        raise RuntimeError(f"Kirchhoff vortex conservation failed: max |div| = {max_div}")

    pierced = np.nonzero(winding)[0]
    if len(pierced) == 0:
        return [], winding, max_div

    delta_f = lat.a_lat * DELTA_INT.astype(np.float64)

    # Build directed adjacency list of dual edges: each entry = (edge_id, head_cage, h_idx, step_vec, shift)
    outgoing: dict[int, list[tuple[int, int, int, np.ndarray, np.ndarray]]] = {}
    edge_id = 0
    for h in pierced:
        h_int = int(h)
        w = int(winding[h_int])
        d = int(lat.hex_dir[h_int])
        u = int(lat.hex_dual_u[h_int])  # C_B
        v = int(lat.hex_dual_v[h_int])  # C_A
        shift = lat.hex_dual_shift[h_int].astype(np.int64)
        step = delta_f[d]
        mult = abs(w)
        if w > 0:
            tail, head, s_vec, s_shift = u, v, step, shift
        else:
            tail, head, s_vec, s_shift = v, u, -step, -shift
        for _ in range(mult):
            outgoing.setdefault(tail, []).append((edge_id, head, h_int, s_vec, s_shift))
            edge_id += 1

    used = [False] * edge_id
    loops: list[VortexLoop] = []

    # Deterministic straight-through loop decomposition
    for start_cage in sorted(outgoing.keys()):
        while True:
            # Find first unused outgoing edge from start_cage
            first_edge = None
            for e in outgoing[start_cage]:
                if not used[e[0]]:
                    first_edge = e
                    break
            if first_edge is None:
                break

            # Trace until returning to a visited vertex (extract exact simple cycle)
            path_cages: list[int] = [start_cage]
            path_edges: list[tuple[int, int, int, np.ndarray, np.ndarray]] = []
            visited_pos: dict[int, int] = {start_cage: 0}

            cur_edge = first_edge
            while True:
                used[cur_edge[0]] = True
                path_edges.append(cur_edge)
                nxt = cur_edge[1]
                if nxt in visited_pos:
                    # Extract closed cycle starting at visited_pos[nxt]
                    cyc_start = visited_pos[nxt]
                    cyc_edges = path_edges[cyc_start:]
                    cyc_cages = path_cages[cyc_start:]
                    # Release any prefix edges before cyc_start back to unused!
                    for pe in path_edges[:cyc_start]:
                        used[pe[0]] = False
                    loops.append(_build_loop_record(cyc_cages, cyc_edges, lat))
                    break
                visited_pos[nxt] = len(path_cages)
                path_cages.append(nxt)
                # Choose next unused outgoing edge aligned closest with current step direction
                prev_dir = cur_edge[3]
                best_e = None
                best_dot = -1e9
                for cand in outgoing.get(nxt, []):
                    if not used[cand[0]]:
                        dot = float(np.dot(prev_dir, cand[3]))
                        if dot > best_dot:
                            best_dot = dot
                            best_e = cand
                if best_e is None:
                    raise RuntimeError("Open vortex endpoint encountered despite zero Kirchhoff divergence!")
                cur_edge = best_e

    return loops, winding, max_div


def _build_loop_record(
    cyc_cages: list[int],
    cyc_edges: list[tuple[int, int, int, np.ndarray, np.ndarray]],
    lat: DiamondLattice,
) -> VortexLoop:
    L_cyc = len(cyc_edges)
    hex_indices = [e[2] for e in cyc_edges]
    hom = np.zeros(3, dtype=np.int64)
    pts = np.zeros((L_cyc + 1, 3), dtype=np.float64)
    pts[0] = lat.cage_pos[cyc_cages[0]]
    for k, e in enumerate(cyc_edges):
        hom += e[4]
        pts[k + 1] = pts[k] + e[3]

    hom_tuple = (int(hom[0]), int(hom[1]), int(hom[2]))
    is_ring = hom_tuple == (0, 0, 0)
    verts = pts[:-1]
    centroid = np.mean(verts, axis=0)
    rel = verts - centroid
    r_gyr = float(np.sqrt(np.mean(np.sum(rel * rel, axis=1))))

    area_vec = np.zeros(3, dtype=np.float64)
    if is_ring:
        for k in range(L_cyc):
            r_mid = 0.5 * (pts[k] + pts[k + 1]) - centroid
            dl = pts[k + 1] - pts[k]
            area_vec += 0.5 * np.cross(r_mid, dl)
    area_mag = float(np.linalg.norm(area_vec))

    return VortexLoop(
        hex_indices=hex_indices,
        cages=list(cyc_cages),
        length=L_cyc,
        homology=hom_tuple,
        is_ring=is_ring,
        centroid=centroid,
        radius_gyration=r_gyr,
        area_vec=area_vec,
        area_mag=area_mag,
        unwrapped_pts=pts,
    )


# ---------------------------------------------------------------------------
# 6. 100% Deterministic, Zero-RNG, Zero-Scaffold Initial Conditions
# ---------------------------------------------------------------------------

def deterministic_zero_topology_wave_bath(
    lat: DiamondLattice,
    amp_omega: float = 2.8,
    n_modes: int = 24,
    phase_offset: float = 0.0,
) -> tuple[np.ndarray, np.ndarray]:
    """
    100% deterministic, zero-RNG, strictly ZERO-INITIAL-TOPOLOGY initial state:
      - θ_i(0) == 0 everywhere (guarantees ZERO pierced hexagons & ZERO vortex loops at t = 0!)
      - ω_i(0) = zero-mean broadband superposition of exact periodic reciprocal-lattice
        Fourier modes with irrational (golden-ratio / sqrt(2)) phases.
    No random number generator, no planted vortex, no scaffold.
    """
    theta0 = np.zeros(lat.n_sites, dtype=np.float64)
    # Exact reciprocal basis B such that (L * a_lat * A_PRIM) @ B^T = 2*pi * I
    recip_rows = 2.0 * np.pi * lat.box_inv.T  # rows are b_1, b_2, b_3

    # Deterministic list of 3D integer reciprocal wavevectors (m1, m2, m3) spanning multiple shells
    modes: list[tuple[int, int, int]] = []
    max_m = max(2, min(4, lat.L // 2 - 1))
    for m1 in range(-max_m, max_m + 1):
        for m2 in range(-max_m, max_m + 1):
            for m3 in range(-max_m, max_m + 1):
                norm2 = m1 * m1 + m2 * m2 + m3 * m3
                if 1 <= norm2 <= max_m * max_m:
                    # Keep one representative per (+/-m) pair
                    if (m1 > 0) or (m1 == 0 and m2 > 0) or (m1 == 0 and m2 == 0 and m3 > 0):
                        modes.append((m1, m2, m3))
    modes.sort(key=lambda t: (t[0] ** 2 + t[1] ** 2 + t[2] ** 2, t))
    modes = modes[:n_modes]

    phi_gold = 0.5 * (1.0 + math.sqrt(5.0))
    sqrt2 = math.sqrt(2.0)

    omega0 = np.zeros(lat.n_sites, dtype=np.float64)
    for idx, (m1, m2, m3) in enumerate(modes, start=1):
        k_vec = m1 * recip_rows[0] + m2 * recip_rows[1] + m3 * recip_rows[2]
        phase = 2.0 * np.pi * ((idx * phi_gold + phase_offset) % 1.0)
        # Mild sublattice asymmetry in high-k acoustic/optical mix using sqrt(2)
        sub_phase = 0.35 * math.sin(2.0 * np.pi * ((idx * sqrt2) % 1.0)) * lat.site_sublattice
        # Weight inversely with mode shell radius so medium wavelengths carry clean energy
        weight = 1.0 / math.sqrt(float(m1 * m1 + m2 * m2 + m3 * m3))
        omega0 += weight * np.cos(lat.site_pos @ k_vec + phase + sub_phase)

    # Normalize to zero mean and exact RMS = amp_omega
    omega0 -= np.mean(omega0)
    rms = float(np.sqrt(np.mean(omega0 * omega0)))
    if rms > 0.0:
        omega0 *= amp_omega / rms
    return theta0, omega0


def compute_order_parameter(theta: np.ndarray, K: np.ndarray, lat: DiamondLattice) -> tuple[float, float]:
    """Return (global Kuramoto R = |mean(e^{iθ})|, mean bond alignment mean(cos Δθ))."""
    R = float(np.abs(np.mean(np.exp(1j * theta))))
    dth = theta[lat.bond_v] - theta[lat.bond_u]
    mean_cos = float(np.mean(np.cos(dth)))
    return R, mean_cos
