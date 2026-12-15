#!/usr/bin/env python3
"""
EXP-LP-097B1 (Rung 2.4B, Track B1): 3D Gauged U(1) Living Lattice -> Continuum Atoms (H, He, Li),
No-Go Wall #2 (Flux-Concentration Obstruction) & 3D Wilson-Dirac Doubler Audit.

Strictly aligned with Lean 4 Module 97 (Parts 3 and 5):
  Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean

Split into three independently adjudicated sub-benchmarks per Rung 2.4B preregistration:
  - B1a: Exact local U(1)^V gauge invariance (with nontrivial magnetic plaquettes W_p != 1),
         exact periodic Fourier Coulomb symbol O(a^0) persistence, grounded Dirichlet smooth
         manufactured-source O(a^2) convergence, cross-energy vs. continuum -1/d, and direct
         contrast against ungauged Rung 2.2 shared-K_e O(a^2) overlap attenuation.
  - B1b: Living CliffordCLR (dK/dt != 0) vs. Frozen (dK/dt = 0) 3D lattice electrostatics on
         both smooth unmelted starts and concentrated-flux filament starts, directly testing
         No-Go Wall #2's constructive O(a^2) bag ceiling U_a(f_fil) <= d * u_* * B_bag * a^2
         and separating finite-time smooth-branch trapping from dynamical filament melting.
  - B1c: 3D Cartesian lattice Stiefel Hartree-Fock (exact nonlocal Fock exchange, exact H
         self-interaction cancellation) for H, He, Li across N = 16, 24, 32, 48 + box-size FSS,
         Bosonic Li (1s^3) collapse vs. Fermionic Li (1s^2 2s^1) radial-node verification,
         Living vs. Frozen smooth-branch atomic shifts, and 3D naive 8-doubler vs. Wilson-Dirac
         gap-targeted positive-energy check with honest discretization-error comparison against
         Hydrogen's 6.76e-6 Ha relativistic shift.

Zero AI, zero neural networks, zero hard-coded orbital labels.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from scipy.fft import dstn, idstn, fftn, ifftn
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.sparse import csc_matrix, diags, eye as speye, kron as spkron
from scipy.sparse.linalg import cg, eigsh, LinearOperator
from scipy.special import erf, ive

# ---------------------------------------------------------------------------
# Exact Living CliffordCLR Constitutive Law (r = 6, Modules 93-95, 97)
# ---------------------------------------------------------------------------
R_LAT = 6.0
ETA_CLR = 1.0
C_LIGHT_CODATA = 137.035999084
C_LIGHT_FLAGSHIP_S3C = 135.97480814428855

# Locked EXP-LP-095 continuum NR-HF reference energies (Ha, deg=5/8, R_max=42)
LP095_NR_REF_HA = {
    "H": -0.49999701894196846,    # Exact continuum NR: -0.500000000
    "He": -2.8616706634946407,    # Exact continuum NR-HF: -2.861679996
    "Li": -7.432731192115087,     # Exact continuum NR-HF (UHF): -7.432751
}
EXACT_CONT_NR_HF = {"H": -0.500000000, "He": -2.861679996, "Li": -7.432751}


def r_plus_vec(K: np.ndarray) -> np.ndarray:
    K_arr = np.asarray(K, dtype=np.float64)
    out = np.empty_like(K_arr)
    small = K_arr <= 1e-8
    out[small] = 0.5 * K_arr[small]
    ks = K_arr[~small]
    if ks.size > 0:
        ru1 = ive(1, ks) / ive(0, ks)
        rsu2 = ive(2, 2.0 * ks) / ive(1, 2.0 * ks)
        out[~small] = (ru1 + 2.0 * rsu2) / 3.0
    return out


def r_plus_scalar(K: float) -> float:
    if K <= 1e-10:
        return 0.5 * K
    return float((ive(1, K) / ive(0, K) + 2.0 * ive(2, 2.0 * K) / ive(1, 2.0 * K)) / 3.0)


def phi_plus_slope(r: float, K: float) -> float:
    if K <= 1e-10:
        return (4.0 / r) * (1.0 + (11.0 / 72.0) * K * K)
    return (2.0 * K) / (r * r_plus_scalar(K))


K_VAC = float(brentq(lambda K: r_plus_scalar(K) - 2.0 * K / R_LAT, 0.1, 10.0, xtol=1e-15))
S_MELT = 1.0 - 4.0 / R_LAT
B_BAG, _ = quad(lambda K: 1.0 - phi_plus_slope(R_LAT, K), 0.0, K_VAC, epsabs=1e-14, epsrel=1e-14)

# Precompute exact high-order CubicSpline tables for vectorized E_clr(s), K_eq(1-s), and tail integral
_S_TAB = np.linspace(0.0, S_MELT, 2001)
_K_TAB = np.zeros_like(_S_TAB)
_K_TAB[0] = K_VAC
for _i in range(1, len(_S_TAB) - 1):
    _c = 1.0 - float(_S_TAB[_i])
    _K_TAB[_i] = float(brentq(lambda K: _c * r_plus_scalar(K) - 2.0 * K / R_LAT, 1e-12, K_VAC + 1e-9, xtol=1e-15))
_K_TAB[-1] = 0.0
# Use exact cubic spline of K_eq(1-s) and integrate analytically via CubicSpline.antiderivative()!
# Note: K_eq has a square-root singularity right at s -> S_MELT, so evaluate E_clr exactly via
# Legendre quadrature on K_grid where 1 - phi_slope(K) is C^infty smooth!
_K_GRID = np.linspace(0.0, K_VAC, 2001)
_PHI_VALS = np.array([1.0 - phi_plus_slope(R_LAT, float(k)) for k in _K_GRID])
_PHI_SPL = CubicSpline(_K_GRID, _PHI_VALS, bc_type="natural")
_INT_FROM_0_SPL = _PHI_SPL.antiderivative()
_INT_0_TO_KVAC = float(_INT_FROM_0_SPL(K_VAC))
_K_SPL = CubicSpline(_S_TAB[:-1], _K_TAB[:-1])


def k_eq_vec(s: np.ndarray) -> np.ndarray:
    s_arr = np.asarray(s, dtype=np.float64)
    # Near S_MELT fall back smoothly to linear interp on final interval; elsewhere exact CubicSpline
    s_clip = np.clip(s_arr, 0.0, S_MELT)
    val = np.where(
        s_clip < _S_TAB[-2],
        _K_SPL(np.minimum(s_clip, _S_TAB[-2])),
        np.interp(s_clip, _S_TAB[-2:], _K_TAB[-2:]),
    )
    return np.where(s_arr <= 0.0, K_VAC, np.where(s_arr >= S_MELT, 0.0, val))


def int_phi_tail_vec(K: np.ndarray) -> np.ndarray:
    """Exact int_K^{K_vac} (1 - phi_slope(u)) du via CubicSpline antiderivative (< 1e-11 accuracy)."""
    K_arr = np.clip(np.asarray(K, dtype=np.float64), 0.0, K_VAC)
    return np.maximum(0.0, _INT_0_TO_KVAC - _INT_FROM_0_SPL(K_arr))


def e_clr_vec(s: np.ndarray) -> np.ndarray:
    s_arr = np.asarray(s, dtype=np.float64)
    K_s = k_eq_vec(s_arr)
    val = K_s * np.clip(s_arr, 0.0, S_MELT) + int_phi_tail_vec(K_s)
    return np.where(s_arr <= 0.0, 0.0, np.where(s_arr >= S_MELT, B_BAG, val))


def e_clr_scalar_exact(s: float) -> float:
    if s <= 0.0:
        return 0.0
    if s >= S_MELT:
        return float(B_BAG)
    K_s = float(brentq(lambda K: (1.0 - s) * r_plus_scalar(K) - 2.0 * K / R_LAT, 1e-12, K_VAC + 1e-9, xtol=1e-15))
    val, _ = quad(lambda K: 1.0 - phi_plus_slope(R_LAT, K), K_s, K_VAC, epsabs=1e-14, epsrel=1e-14)
    return float(K_s * s + val)


def free_energy_bond_vec(s: np.ndarray, K: np.ndarray) -> np.ndarray:
    """Off-equilibrium bond free energy F(K; s) = K*s + int_K^{K_vac} (1 - phi_slope(u)) du."""
    K_arr = np.asarray(K, dtype=np.float64)
    s_arr = np.asarray(s, dtype=np.float64)
    return K_arr * s_arr + int_phi_tail_vec(K_arr)


# ---------------------------------------------------------------------------
# Fast 3D Grounded-Dirichlet DST-I Poisson & Kinetic Utilities
# ---------------------------------------------------------------------------
def dst1_3d_eigs(N: int, a: float) -> np.ndarray:
    """Exact eigenvalues of 3D discrete Dirichlet -Delta_a on N^3 interior grid (spacing a)."""
    m = np.arange(1, N + 1, dtype=np.float64)
    lam1 = (4.0 / (a * a)) * (np.sin(0.5 * math.pi * m / (N + 1)) ** 2)
    return lam1[:, None, None] + lam1[None, :, None] + lam1[None, None, :]


def solve_poisson_dirichlet_dst1(rho: np.ndarray, a: float, lam3: Optional[np.ndarray] = None) -> np.ndarray:
    """Solve (-Delta_a) phi = 4 * pi * rho with zero Dirichlet BC on N^3 grid via exact 3D DST-I."""
    N = rho.shape[0]
    if lam3 is None:
        lam3 = dst1_3d_eigs(N, a)
    rhs_hat = dstn(4.0 * math.pi * rho, type=1, norm="ortho")
    phi_hat = rhs_hat / lam3
    return idstn(phi_hat, type=1, norm="ortho")


def compute_open_monopole_harmonic_lift(
    N: int,
    a: float,
    L_box: float,
    center: Tuple[float, float, float] = (0.0, 0.0, 0.0),
    lam3: Optional[np.ndarray] = None,
) -> np.ndarray:
    """
    Precompute the exact discrete harmonic boundary lift b(x) solving (-Delta_a) b = 0 inside
    with b|_dOmega = 1 / |r - r_c| on the 6 faces of [-L/2, L/2]^3.
    """
    if lam3 is None:
        lam3 = dst1_3d_eigs(N, a)
    rhs = np.zeros((N, N, N), dtype=np.float64)
    inv_a2 = 1.0 / (a * a)
    cs = -0.5 * L_box + np.arange(1, N + 1, dtype=np.float64) * a
    cx, cy, cz = center
    Y2, Z2 = np.meshgrid(cs - cy, cs - cz, indexing="ij")
    X2, Z2b = np.meshgrid(cs - cx, cs - cz, indexing="ij")
    X2c, Y2c = np.meshgrid(cs - cx, cs - cy, indexing="ij")
    half = 0.5 * L_box
    rhs[0, :, :] += inv_a2 / np.sqrt((-half - cx) ** 2 + Y2 ** 2 + Z2 ** 2)
    rhs[-1, :, :] += inv_a2 / np.sqrt((half - cx) ** 2 + Y2 ** 2 + Z2 ** 2)
    rhs[:, 0, :] += inv_a2 / np.sqrt(X2 ** 2 + (-half - cy) ** 2 + Z2b ** 2)
    rhs[:, -1, :] += inv_a2 / np.sqrt(X2 ** 2 + (half - cy) ** 2 + Z2b ** 2)
    rhs[:, :, 0] += inv_a2 / np.sqrt(X2c ** 2 + Y2c ** 2 + (-half - cz) ** 2)
    rhs[:, :, -1] += inv_a2 / np.sqrt(X2c ** 2 + Y2c ** 2 + (half - cz) ** 2)
    return idstn(dstn(rhs, type=1, norm="ortho") / lam3, type=1, norm="ortho")


def solve_poisson_open_monopole_3d(
    rho: np.ndarray,
    a: float,
    L_box: float,
    center: Tuple[float, float, float] = (0.0, 0.0, 0.0),
    lam3: Optional[np.ndarray] = None,
    b_harm: Optional[np.ndarray] = None,
) -> np.ndarray:
    """
    Exact 7-point discrete lattice Gauss solve (-Delta_a) phi = 4*pi*rho with open-space
    monopole BC phi|_dOmega = Q / |r - r_c| (for linear external nuclear/dipole potentials).
    """
    N = rho.shape[0]
    if lam3 is None:
        lam3 = dst1_3d_eigs(N, a)
    Q = (a ** 3) * float(np.sum(rho))
    phi_d = solve_poisson_dirichlet_dst1(rho, a, lam3)
    if abs(Q) <= 1e-14:
        return phi_d
    if b_harm is None:
        b_harm = compute_open_monopole_harmonic_lift(N, a, L_box, center, lam3)
    return phi_d + Q * b_harm


def solve_poisson_sym_open_3d(
    rho: np.ndarray,
    a: float,
    L_box: float,
    b_harm: np.ndarray,
    lam3: np.ndarray,
) -> np.ndarray:
    """
    Exact SYMMETRIC (reciprocal, G_sym = G_sym^T) open-space Coulomb Green operator for
    variationally consistent electron-electron Hartree and Fock exchange:
      G_sym(rho) = G_D(rho) + (1/2) * b_harm * (a^3 sum rho) + (1/2) * (a^3 sum b_harm * rho).
    Guarantees exact derivative d/d(rho)[(1/2) <rho, G_sym rho>] = G_sym(rho) AND exact H
    self-interaction cancellation (E_J(H) + E_K(H) == 0).
    """
    dV = a ** 3
    Q = dV * float(np.sum(rho))
    b_dot_rho = dV * float(np.sum(b_harm * rho))
    phi_d = solve_poisson_dirichlet_dst1(rho, a, lam3)
    return phi_d + 0.5 * Q * b_harm + 0.5 * b_dot_rho


def apply_neg_laplacian_dirichlet(u: np.ndarray, a: float) -> np.ndarray:
    """Exact 7-point 3D discrete (-Delta_a) u with zero Dirichlet boundary."""
    inv_a2 = 1.0 / (a * a)
    out = 6.0 * u
    out[1:, :, :] -= u[:-1, :, :]
    out[:-1, :, :] -= u[1:, :, :]
    out[:, 1:, :] -= u[:, :-1, :]
    out[:, :-1, :] -= u[:, 1:, :]
    out[:, :, 1:] -= u[:, :, :-1]
    out[:, :, :-1] -= u[:, :, 1:]
    return out * inv_a2


def fit_power_law(xs: List[float], ys: List[float]) -> float:
    lx = np.log(np.asarray(xs, dtype=np.float64))
    ly = np.log(np.asarray(ys, dtype=np.float64))
    slope, _ = np.polyfit(lx, ly, 1)
    return float(slope)


# ---------------------------------------------------------------------------
# Sub-benchmark B1a — Exact Compact U(1) Gauge Invariance & Electrostatics
#                     (O(a^0) Gauged Persistence vs. O(a^2) Ungauged Overlap)
# ---------------------------------------------------------------------------
def run_b1a_gauge_and_electrostatics() -> Dict[str, Any]:
    # 1. Exact local U(1)^V gauge invariance on 3D periodic 8^3 lattice with nontrivial plaquettes W_p != 1
    Lg = 8
    rng = np.random.default_rng(20260971)
    A_link = rng.uniform(-math.pi, math.pi, size=(3, Lg, Lg, Lg))
    U_link = np.exp(1j * A_link)
    K_link = rng.uniform(0.5, 2.5, size=(3, Lg, Lg, Lg))
    psi = rng.standard_normal((Lg, Lg, Lg)) + 1j * rng.standard_normal((Lg, Lg, Lg))
    theta = rng.uniform(-math.pi, math.pi, size=(Lg, Lg, Lg))
    g_site = np.exp(1j * theta)

    # Check nontrivial magnetic curvature W_p != 1
    def plaquette_action(U: np.ndarray) -> Tuple[float, float]:
        act = 0.0
        max_curv = 0.0
        for mu in range(3):
            for nu in range(mu + 1, 3):
                U_mu = U[mu]
                U_nu_shifted = np.roll(U[nu], shift=-1, axis=mu)
                U_mu_shifted = np.roll(U[mu], shift=-1, axis=nu)
                U_nu = U[nu]
                W_p = U_mu * U_nu_shifted * np.conj(U_mu_shifted) * np.conj(U_nu)
                act += float(np.sum(1.0 - np.real(W_p)))
                max_curv = max(max_curv, float(np.max(np.abs(W_p - 1.0))))
        return act, max_curv

    def covariant_hopping_energy(U: np.ndarray, K: np.ndarray, wf: np.ndarray) -> float:
        # Exact Cl^+_{0,2} specialized bond energy: -sum_e K_e Re(wf_u^* U_{uv} wf_v)
        tot = 0.0
        for mu in range(3):
            wf_shift = np.roll(wf, shift=-1, axis=mu)
            tot += float(np.sum(-K[mu] * np.real(np.conj(wf) * U[mu] * wf_shift)))
        return tot

    # Transform: psi' = g * psi, U'_mu(x) = g(x) * U_mu(x) * conj(g(x + e_mu))
    psi_g = g_site * psi
    U_g = np.empty_like(U_link)
    for mu in range(3):
        U_g[mu] = g_site * U_link[mu] * np.conj(np.roll(g_site, shift=-1, axis=mu))

    S_max_0, max_plaq_curv = plaquette_action(U_link)
    S_max_g, _ = plaquette_action(U_g)
    H_hop_0 = covariant_hopping_energy(U_link, K_link, psi)
    H_hop_g = covariant_hopping_energy(U_g, K_link, psi_g)

    # Check exact Cl^+_{0,2} 2x2 real-matrix trace match: Re(z^* u w) = (1/2) Tr(C(z)^T C(u) C(w))
    def c2cl(z: complex) -> np.ndarray:
        return np.array([[z.real, -z.imag], [z.imag, z.real]], dtype=np.float64)

    cl02_err = 0.0
    for _ in range(10):
        z1 = complex(rng.standard_normal(), rng.standard_normal())
        u1 = complex(math.cos(rng.uniform(-3, 3)), math.sin(rng.uniform(-3, 3)))
        w1 = complex(rng.standard_normal(), rng.standard_normal())
        lhs = (z1.conjugate() * u1 * w1).real
        rhs = 0.5 * float(np.trace(c2cl(z1).T @ c2cl(u1) @ c2cl(w1)))
        cl02_err = max(cl02_err, abs(lhs - rhs))

    # Discrete periodic Gauss global neutrality check: sum_x (B f)_x = 0 for arbitrary flux f
    f_rand = rng.standard_normal((3, Lg, Lg, Lg))
    div_f = sum(f_rand[mu] - np.roll(f_rand[mu], shift=1, axis=mu) for mu in range(3))
    gauss_global_neutrality_err = abs(float(np.sum(div_f)))

    # 2. Periodic Fourier Symbol Convergence (exact O(a^0) limit, O(a^2) discretization error)
    L_box = 12.0
    k_vec = np.array([2.0 * math.pi / L_box, 2.0 * math.pi / L_box, 0.0])
    k2_exact = float(np.dot(k_vec, k_vec))
    fourier_rows = []
    for N in (12, 16, 24, 32, 48):
        a = L_box / N
        lam_a = float((4.0 / (a * a)) * np.sum(np.sin(0.5 * a * k_vec) ** 2))
        sym_rel_err = abs(lam_a - k2_exact) / k2_exact
        inv_rel_err = abs((1.0 / lam_a) - (1.0 / k2_exact)) / (1.0 / k2_exact)
        fourier_rows.append({"N": N, "a": a, "lam_a": lam_a, "k2_exact": k2_exact,
                             "sym_rel_err": sym_rel_err, "inv_coulomb_rel_err": inv_rel_err})
    fourier_order = fit_power_law(
        [r["a"] for r in fourier_rows[-3:]],
        [r["sym_rel_err"] for r in fourier_rows[-3:]],
    )

    # 3. Grounded Dirichlet Smooth Manufactured Source (O(a^2) convergence)
    # Exact continuum solution: phi_ex(x,y,z) = sin(pi x/L) sin(pi y/L) sin(pi z/L) on [0, L]^3
    # -Delta phi_ex = 3 (pi/L)^2 phi_ex = 4 pi rho_ex => rho_ex = (3 pi / (4 L^2)) phi_ex
    # Exact electrostatic energy: U_ex = (1/2) int rho_ex phi_ex d^3x = (3 pi / (8 L^2)) * (L/2)^3 = (3 pi L) / 64
    L_dir = 12.0
    U_ex_mfg = (3.0 * math.pi * L_dir) / 64.0
    mfg_rows = []
    for N in (12, 16, 24, 32, 48):
        a = L_dir / (N + 1)
        xs = np.arange(1, N + 1, dtype=np.float64) * a
        X, Y, Z = np.meshgrid(xs, xs, xs, indexing="ij")
        phi_ex = np.sin(math.pi * X / L_dir) * np.sin(math.pi * Y / L_dir) * np.sin(math.pi * Z / L_dir)
        rho_ex = (3.0 * math.pi / (4.0 * L_dir * L_dir)) * phi_ex
        phi_num = solve_poisson_dirichlet_dst1(rho_ex, a)
        # Verify discrete Gauss residual ||(-Delta_a) phi_num - 4 pi rho_ex||_inf
        gauss_res = float(np.max(np.abs(apply_neg_laplacian_dirichlet(phi_num, a) - 4.0 * math.pi * rho_ex)))
        phi_l2_rel = float(np.linalg.norm(phi_num - phi_ex) / np.linalg.norm(phi_ex))
        U_num = 0.5 * (a ** 3) * float(np.sum(rho_ex * phi_num))
        U_rel_err = abs(U_num - U_ex_mfg) / U_ex_mfg
        mfg_rows.append({
            "N": N, "a": a, "U_num": U_num, "U_exact": U_ex_mfg,
            "U_rel_err": U_rel_err, "phi_l2_rel_err": phi_l2_rel, "gauss_res": gauss_res,
        })
    mfg_order = fit_power_law(
        [r["a"] for r in mfg_rows[-3:]],
        [r["phi_l2_rel_err"] for r in mfg_rows[-3:]],
    )

    # 4. Head-to-Head Refinement: Gauged O(a^0) Cross-Coulomb vs. Ungauged Rung 2.2 Shared-K_e O(a^2) Overlap
    # Two opposite smooth Gaussian charges (+1, -1) of fixed width sigma = 0.85, separated by d = 4.0,
    # inside a grounded box L_dip = 16.0 (exact continuum cross-energy: E_cross = -erf(d / (2*sigma)) / d)
    L_dip = 16.0
    sigma_g = 0.85
    d_sep = 4.0
    E_cross_cont_open = -float(erf(d_sep / (2.0 * sigma_g)) / d_sep)  # -0.249994... Ha
    # Note: finite grounded box L_dip = 16 adds a small fixed O(d^2 / L^3) image shift; also check large-box limit
    # For ungauged Rung 2.2 control: two overlapping smooth scalar solitons with bond strain s_i(e) = a^2 |grad phi_i|^2
    compare_rows = []
    for N in (12, 16, 24, 32, 48):
        a = L_dip / (N + 1)
        coords = -0.5 * L_dip + np.arange(1, N + 1, dtype=np.float64) * a
        X, Y, Z = np.meshgrid(coords, coords, coords, indexing="ij")
        r1_sq = (X + 0.5 * d_sep) ** 2 + Y ** 2 + Z ** 2
        r2_sq = (X - 0.5 * d_sep) ** 2 + Y ** 2 + Z ** 2
        norm_g = 1.0 / ((2.0 * math.pi * sigma_g * sigma_g) ** 1.5)
        rho1 = norm_g * np.exp(-0.5 * r1_sq / (sigma_g * sigma_g))
        rho2 = -norm_g * np.exp(-0.5 * r2_sq / (sigma_g * sigma_g))
        # Normalize discrete cell charge to exact +-1.0
        rho1 /= (a ** 3) * float(np.sum(rho1))
        rho2 /= -(a ** 3) * float(np.sum(rho2))
        lam3 = dst1_3d_eigs(N, a)
        phi1 = solve_poisson_open_monopole_3d(rho1, a, L_dip, center=(-0.5 * d_sep, 0.0, 0.0), lam3=lam3)
        phi2 = solve_poisson_open_monopole_3d(rho2, a, L_dip, center=(+0.5 * d_sep, 0.0, 0.0), lam3=lam3)
        # Cross energy (exact self-energy subtraction): E_cross = int rho1 phi2 d^3x = (1/2)(U_tot - U_1 - U_2)
        E_cross = (a ** 3) * float(np.sum(rho1 * phi2))

        # Ungauged Rung 2.2 shared-K_e overlap on identical lattice:
        # Smooth overlapping Gaussian scalar envelopes of width sigma_u = 1.6 separated by d_u = 2.0
        # Bond strain s_k = (1/2) (phi_k(x+e_mu) - phi_k(x))^2 = O(a^2)
        r1u_sq = (X + 1.0) ** 2 + Y ** 2 + Z ** 2
        r2u_sq = (X - 1.0) ** 2 + Y ** 2 + Z ** 2
        u1 = 0.35 * np.exp(-0.5 * r1u_sq / (1.6 ** 2))
        u2 = 0.35 * np.exp(-0.5 * r2u_sq / (1.6 ** 2))
        E_ungauged_overlap = 0.0
        for axis in (0, 1, 2):
            du1 = np.diff(u1, axis=axis)
            du2 = np.diff(u2, axis=axis)
            s1 = 0.5 * du1 * du1
            s2 = 0.5 * du2 * du2
            E_ungauged_overlap += float(np.sum(e_clr_vec(s1) + e_clr_vec(s2) - e_clr_vec(s1 + s2)))
        E_ungauged_overlap *= a

        compare_rows.append({
            "N": N, "a": a,
            "gauged_E_cross": E_cross,
            "gauged_E_cross_ratio_to_open_cont": E_cross / E_cross_cont_open,
            "ungauged_sharedK_overlap": E_ungauged_overlap,
        })

    ungauged_slope = fit_power_law(
        [r["a"] for r in compare_rows[-3:]],
        [r["ungauged_sharedK_overlap"] for r in compare_rows[-3:]],
    )
    gauged_slope = fit_power_law(
        [r["a"] for r in compare_rows[-3:]],
        [abs(r["gauged_E_cross"]) for r in compare_rows[-3:]],
    )

    # Also verify large-box limit L_dip -> infty approaches exact open-space -erf(d/(2*sigma))/d = -1/d:
    large_box_check = []
    for L_big, N_big in [(16.0, 32), (24.0, 48), (32.0, 64)]:
        a_b = L_big / (N_big + 1)
        cb = -0.5 * L_big + np.arange(1, N_big + 1, dtype=np.float64) * a_b
        Xb, Yb, Zb = np.meshgrid(cb, cb, cb, indexing="ij")
        r1b = (Xb + 0.5 * d_sep) ** 2 + Yb ** 2 + Zb ** 2
        r2b = (Xb - 0.5 * d_sep) ** 2 + Yb ** 2 + Zb ** 2
        g1 = np.exp(-0.5 * r1b / (sigma_g * sigma_g)); g1 /= (a_b ** 3) * float(np.sum(g1))
        g2 = -np.exp(-0.5 * r2b / (sigma_g * sigma_g)); g2 /= -(a_b ** 3) * float(np.sum(g2))
        phi2_b = solve_poisson_dirichlet_dst1(g2, a_b)
        Ec_b = (a_b ** 3) * float(np.sum(g1 * phi2_b))
        large_box_check.append({
            "L_box": L_big, "N": N_big, "a": a_b,
            "E_cross": Ec_b, "ratio_to_open_cont": Ec_b / E_cross_cont_open,
        })

    return {
        "gauge_invariance": {
            "L_grid": Lg,
            "max_plaquette_curvature_abs_Wp_minus_1": max_plaq_curv,
            "maxwell_action_rel_gauge_defect": abs(S_max_g - S_max_0) / max(1.0, abs(S_max_0)),
            "covariant_hopping_rel_gauge_defect": abs(H_hop_g - H_hop_0) / max(1.0, abs(H_hop_0)),
            "cl02_matrix_trace_specialization_err": cl02_err,
            "gauss_global_neutrality_err": gauss_global_neutrality_err,
        },
        "fourier_symbol_refinement": {"rows": fourier_rows, "convergence_order": fourier_order},
        "dirichlet_manufactured_source": {"rows": mfg_rows, "phi_l2_order": mfg_order},
        "gauged_vs_ungauged_refinement": {
            "E_cross_continuum_open": E_cross_cont_open,
            "rows": compare_rows,
            "large_box_open_limit_check": large_box_check,
            "gauged_power_law_slope": gauged_slope,
            "ungauged_power_law_slope": ungauged_slope,
        },
    }


# ---------------------------------------------------------------------------
# Sub-benchmark B1b — Living Dielectric (dK/dt != 0) Smooth vs. Filament No-Go Wall #2
# ---------------------------------------------------------------------------
def build_3d_weighted_laplacian(K_x: np.ndarray, K_y: np.ndarray, K_z: np.ndarray, a: float) -> csc_matrix:
    """
    Build sparse N^3 x N^3 matrix M = B diag(R_e^{-1}) B^T with grounded Dirichlet boundary
    (outside links carry K_vac), where R_e = 4 pi K_e / (a K_vac) => R_e^{-1} = a K_vac / (4 pi K_e)?
    WAIT: in Thomson's principle with constitutive energy U(f) = (1/2) sum_e (4 pi / (a K_e/K_vac)) f_e^2:
      Actually: E_e = D_e / eps_e with eps_e = K_e / K_vac? Check Module 95/97 convention carefully!
      Under Module 95/97: U_frozen = (1/2) sum_e (4 pi / a) f_e^2 = a^3 u_* K_vac sum_e s_e
      with s_e = (2 pi f_e^2) / (a^4 u_* K_vac).
      For general fixed K_e > 0: the local bond free energy is F(K_e; s_e) = K_e s_e + Tail(K_e),
      so dF/df_e = (4 pi / a) (K_e / K_vac) f_e!
      Thus effective resistance R_e = (4 pi / a) (K_e / K_vac), conductance G_e = R_e^{-1} = (a K_vac) / (4 pi K_e)!
      Notice: as K_e softens (K_e decreases), R_e DECREASES (flux is attracted into softened edges —
      the exact physical mechanism behind No-Go Wall #2's flux concentration!).
    """
    N = K_x.shape[1]
    n3 = N * N * N
    # Interior conductance weights g_e = (a * K_vac) / (4 * pi * K_e)
    pref = (a * K_VAC) / (4.0 * math.pi)
    gx = pref / np.maximum(K_x, 1e-12)  # shape (N-1, N, N)
    gy = pref / np.maximum(K_y, 1e-12)  # shape (N, N-1, N)
    gz = pref / np.maximum(K_z, 1e-12)  # shape (N, N, N-1)
    g_bnd = pref / K_VAC  # grounded boundary links at K_vac

    diag_vals = np.zeros((N, N, N), dtype=np.float64)
    # x-links
    diag_vals[:-1, :, :] += gx
    diag_vals[1:, :, :] += gx
    diag_vals[0, :, :] += g_bnd
    diag_vals[-1, :, :] += g_bnd
    # y-links
    diag_vals[:, :-1, :] += gy
    diag_vals[:, 1:, :] += gy
    diag_vals[:, 0, :] += g_bnd
    diag_vals[:, -1, :] += g_bnd
    # z-links
    diag_vals[:, :, :-1] += gz
    diag_vals[:, :, 1:] += gz
    diag_vals[:, :, 0] += g_bnd
    diag_vals[:, :, -1] += g_bnd

    idx = np.arange(n3).reshape(N, N, N)
    rows_l = [idx.ravel()]
    cols_l = [idx.ravel()]
    data_l = [diag_vals.ravel()]

    # Off-diagonals
    u = idx[:-1, :, :].ravel(); v = idx[1:, :, :].ravel(); w = -gx.ravel()
    rows_l += [u, v]; cols_l += [v, u]; data_l += [w, w]
    u = idx[:, :-1, :].ravel(); v = idx[:, 1:, :].ravel(); w = -gy.ravel()
    rows_l += [u, v]; cols_l += [v, u]; data_l += [w, w]
    u = idx[:, :, :-1].ravel(); v = idx[:, :, 1:].ravel(); w = -gz.ravel()
    rows_l += [u, v]; cols_l += [v, u]; data_l += [w, w]

    return csc_matrix((np.concatenate(data_l), (np.concatenate(rows_l), np.concatenate(cols_l))), shape=(n3, n3))


def run_b1b_living_dielectric_and_nogo_wall2() -> Dict[str, Any]:
    # 1. Exact constructive verification of No-Go Wall #2 across N = 12, 16, 24, 32, 48
    # Fixed physical dipole separation d = 4.0, box L = 12.0, Q = 1.0, u_* = 5.0
    L_box = 12.0
    d_phys = 4.0
    Q_chg = 1.0
    u_star_nogo = 5.0
    nogo_rows = []
    for N in (12, 16, 24, 32, 48):
        a = L_box / (N + 1)
        mid = N // 2
        n_edges = max(2, int(round(d_phys / a)))
        i0 = max(1, mid - n_edges // 2)
        i1 = min(N - 2, i0 + n_edges)
        n_edges_eff = i1 - i0
        d_eff = n_edges_eff * a

        # Exact cell charge q = +Q at (i0, mid, mid), -Q at (i1, mid, mid)
        q = np.zeros((N, N, N), dtype=np.float64)
        q[i0, mid, mid] = Q_chg
        q[i1, mid, mid] = -Q_chg

        # Construct exact Module 97 1D filament flux f_fil: f_x[i, mid, mid] = +Q for i in i0..i1-1
        fx = np.zeros((N - 1, N, N), dtype=np.float64)
        fy = np.zeros((N, N - 1, N), dtype=np.float64)
        fz = np.zeros((N, N, N - 1), dtype=np.float64)
        fx[i0:i1, mid, mid] = Q_chg

        # Verify exact discrete Gauss's law: (B f)_x = sum_outgoing - sum_incoming = q_x
        div_fil = np.zeros((N, N, N), dtype=np.float64)
        div_fil[:-1, :, :] += fx
        div_fil[1:, :, :] -= fx
        gauss_fil_err = float(np.max(np.abs(div_fil - q)))

        # Unrestricted living electric energy U_a(f_fil) = a^3 u_* sum_e E_clr(r=6, s_e(f_fil))
        s_fil_edge = (2.0 * math.pi * (Q_chg ** 2)) / ((a ** 4) * u_star_nogo * K_VAC)
        E_clr_edge = e_clr_scalar_exact(s_fil_edge)
        U_fil = (a ** 3) * u_star_nogo * n_edges_eff * E_clr_edge
        # Module 97 Part 3 exact constructive bag ceiling: d_eff * u_* * B_bag * a^2
        U_bag_ceiling = d_eff * u_star_nogo * B_BAG * (a ** 2)

        # Contrast with exact Frozen Thomson dipole energy U_frozen(f_*) = (1/2) sum_x q_x phi_x
        rho = q / (a ** 3)
        phi_frz = solve_poisson_dirichlet_dst1(rho, a)
        U_frz = 0.5 * float(np.sum(q * phi_frz))

        nogo_rows.append({
            "N": N, "a": a, "n_edges": n_edges_eff, "d_eff": d_eff,
            "gauss_fil_err": gauss_fil_err,
            "s_fil_edge": s_fil_edge,
            "U_fil_living": U_fil,
            "U_bag_ceiling": U_bag_ceiling,
            "U_fil_le_ceiling": bool(U_fil <= U_bag_ceiling + 1e-14),
            "U_frozen_thomson": U_frz,
            "ratio_U_fil_over_U_frozen": U_fil / U_frz,
        })

    nogo_slope = fit_power_law(
        [r["a"] for r in nogo_rows[-3:]],
        [r["U_fil_living"] for r in nogo_rows[-3:]],
    )

    # 2. Finite-Time Living CliffordCLR (dK/dt != 0) vs. Frozen (dK/dt = 0) 3D Dynamics
    #    on N = 12 (L = 12.0, a = 12/13) comparing:
    #      (a) Smooth unmelted high-u_* dipole (u_* = 50.0, sigma = 1.0): stays 100% unmelted,
    #          exact Thomson optimality verified, clean O(a^0) living dielectric softening!
    #      (b) Concentrated low-u_* dipole (u_* = 1.0, point dipole): compare Smooth start vs.
    #          Filament-melted seed at matched physical time T = 8.0!
    N_dyn = 12
    L_dyn = 12.0
    a_dyn = L_dyn / (N_dyn + 1)
    coords = -0.5 * L_dyn + np.arange(1, N_dyn + 1, dtype=np.float64) * a_dyn
    X, Y, Z = np.meshgrid(coords, coords, coords, indexing="ij")

    def run_3d_living_dynamics(
        q_grid: np.ndarray,
        u_star: float,
        K_init_x: np.ndarray,
        K_init_y: np.ndarray,
        K_init_z: np.ndarray,
        dt: float = 0.20,
        n_steps: int = 40,
        K_floor: float = 1e-4,
    ) -> Dict[str, Any]:
        Kx = K_init_x.copy()
        Ky = K_init_y.copy()
        Kz = K_init_z.copy()
        pref = (a_dyn * K_VAC) / (4.0 * math.pi)
        inv_s_denom = 1.0 / ((a_dyn ** 4) * u_star * K_VAC)
        q_flat = q_grid.ravel()
        # Frozen baseline
        rho_g = q_grid / (a_dyn ** 3)
        phi_f = solve_poisson_dirichlet_dst1(rho_g, a_dyn)
        U_frozen = 0.5 * float(np.sum(q_grid * phi_f))
        # Also verify exact Thomson optimality of frozen flux against a random divergence-free loop perturbation
        fx_f = (pref / K_VAC) * (phi_f[:-1, :, :] - phi_f[1:, :, :])
        fy_f = (pref / K_VAC) * (phi_f[:, :-1, :] - phi_f[:, 1:, :])
        fz_f = (pref / K_VAC) * (phi_f[:, :, :-1] - phi_f[:, :, 1:])
        # Add curl loop on central plaquette (exact div = 0!)
        c_mid = N_dyn // 2
        eps_loop = 0.05
        fx_p = fx_f.copy(); fy_p = fy_f.copy()
        fx_p[c_mid, c_mid, c_mid] += eps_loop
        fy_p[c_mid + 1, c_mid, c_mid] += eps_loop
        fx_p[c_mid, c_mid + 1, c_mid] -= eps_loop
        fy_p[c_mid, c_mid, c_mid] -= eps_loop
        R_frz = 4.0 * math.pi / a_dyn
        # Boundary fluxes unchanged
        U_loop_diff = 0.5 * R_frz * float(
            np.sum(fx_p ** 2 - fx_f ** 2) + np.sum(fy_p ** 2 - fy_f ** 2)
        )
        U_loop_exact = 0.5 * R_frz * (4.0 * eps_loop * eps_loop)
        thomson_loop_err = abs(U_loop_diff - U_loop_exact)

        traj = []
        phi_prev = phi_f.ravel().copy()
        for step in range(n_steps + 1):
            M_mat = build_3d_weighted_laplacian(Kx, Ky, Kz, a_dyn)
            phi_flat, info = cg(M_mat, q_flat, x0=phi_prev, rtol=1e-12, atol=1e-13, maxiter=2000)
            phi_prev = phi_flat
            gauss_res = float(np.max(np.abs(M_mat @ phi_flat - q_flat)))
            phi3 = phi_flat.reshape(N_dyn, N_dyn, N_dyn)

            # Interior fluxes f_e = (a K_vac / (4 pi K_e)) (phi_u - phi_v)
            fx = (pref / np.maximum(Kx, K_floor)) * (phi3[:-1, :, :] - phi3[1:, :, :])
            fy = (pref / np.maximum(Ky, K_floor)) * (phi3[:, :-1, :] - phi3[:, 1:, :])
            fz = (pref / np.maximum(Kz, K_floor)) * (phi3[:, :, :-1] - phi3[:, :, 1:])

            sx = 2.0 * math.pi * (fx * fx) * inv_s_denom
            sy = 2.0 * math.pi * (fy * fy) * inv_s_denom
            sz = 2.0 * math.pi * (fz * fz) * inv_s_denom

            # Boundary edges (kept at K_vac, grounded phi = 0 outside)
            f_bnd_sq = (
                np.sum(((pref / K_VAC) * phi3[0, :, :]) ** 2) + np.sum(((pref / K_VAC) * phi3[-1, :, :]) ** 2)
                + np.sum(((pref / K_VAC) * phi3[:, 0, :]) ** 2) + np.sum(((pref / K_VAC) * phi3[:, -1, :]) ** 2)
                + np.sum(((pref / K_VAC) * phi3[:, :, 0]) ** 2) + np.sum(((pref / K_VAC) * phi3[:, :, -1]) ** 2)
            )
            U_bnd = 0.5 * (4.0 * math.pi / a_dyn) * float(f_bnd_sq)

            U_int = (a_dyn ** 3) * u_star * float(
                np.sum(free_energy_bond_vec(sx, Kx))
                + np.sum(free_energy_bond_vec(sy, Ky))
                + np.sum(free_energy_bond_vec(sz, Kz))
            )
            U_tot = U_int + U_bnd
            K_min = float(min(np.min(Kx), np.min(Ky), np.min(Kz)))
            s_max = float(max(np.max(sx), np.max(sy), np.max(sz)))
            n_tot_edges = Kx.size + Ky.size + Kz.size
            n_melt = int(np.sum(Kx < 0.1 * K_VAC) + np.sum(Ky < 0.1 * K_VAC) + np.sum(Kz < 0.1 * K_VAC))
            max_flux = float(max(np.max(np.abs(fx)), np.max(np.abs(fy)), np.max(np.abs(fz))))

            if step in (0, 5, 10, 20, 40):
                traj.append({
                    "step": step, "t": step * dt, "U_live": U_tot, "U_frozen": U_frozen,
                    "K_min": K_min, "s_max": s_max, "melted_fraction": n_melt / n_tot_edges,
                    "max_abs_flux": max_flux, "gauss_res": gauss_res, "cg_info": int(info),
                })

            if step < n_steps:
                # Explicit CliffordCLR update dK/dt = eta * [(1 - s_e) R_+(K_e) - 2 K_e / r]
                # with positivity floor K_floor (modeling finite-time K > 0 dynamics)
                Kx = np.maximum(K_floor, Kx + dt * ETA_CLR * ((1.0 - sx) * r_plus_vec(Kx) - (2.0 / R_LAT) * Kx))
                Ky = np.maximum(K_floor, Ky + dt * ETA_CLR * ((1.0 - sy) * r_plus_vec(Ky) - (2.0 / R_LAT) * Ky))
                Kz = np.maximum(K_floor, Kz + dt * ETA_CLR * ((1.0 - sz) * r_plus_vec(Kz) - (2.0 / R_LAT) * Kz))

        return {
            "u_star": u_star, "U_frozen": U_frozen, "thomson_loop_err": thomson_loop_err,
            "traj": traj,
            "final": traj[-1],
            "initial": traj[0],
        }

    # Case (a): Smooth unmelted Gaussian dipole (u_* = 50.0, sigma = 1.0, d = 4.0)
    r1s = (X + 2.0) ** 2 + Y ** 2 + Z ** 2
    r2s = (X - 2.0) ** 2 + Y ** 2 + Z ** 2
    q_sm1 = np.exp(-0.5 * r1s); q_sm1 /= float(np.sum(q_sm1))
    q_sm2 = np.exp(-0.5 * r2s); q_sm2 /= float(np.sum(q_sm2))
    q_smooth = q_sm1 - q_sm2
    Kx_v = np.full((N_dyn - 1, N_dyn, N_dyn), K_VAC)
    Ky_v = np.full((N_dyn, N_dyn - 1, N_dyn), K_VAC)
    Kz_v = np.full((N_dyn, N_dyn, N_dyn - 1), K_VAC)
    dyn_smooth_unmelted = run_3d_living_dynamics(q_smooth, u_star=50.0, K_init_x=Kx_v, K_init_y=Ky_v, K_init_z=Kz_v)

    # Case (b): Point dipole at u_* = 0.8 comparing Smooth-K_vac start vs. Filament-softened start
    mid_d = N_dyn // 2
    q_pt = np.zeros((N_dyn, N_dyn, N_dyn), dtype=np.float64)
    q_pt[mid_d - 2, mid_d, mid_d] = 1.0
    q_pt[mid_d + 2, mid_d, mid_d] = -1.0
    dyn_pt_from_vac = run_3d_living_dynamics(q_pt, u_star=0.8, K_init_x=Kx_v, K_init_y=Ky_v, K_init_z=Kz_v)
    # Filament-seeded K_init (soften the 4 connecting x-edges to 0.05 * K_vac, keeping exact Gauss law via Thomson!)
    Kx_fil = Kx_v.copy()
    Kx_fil[mid_d - 2:mid_d + 2, mid_d, mid_d] = 0.05 * K_VAC
    dyn_pt_from_fil = run_3d_living_dynamics(q_pt, u_star=0.8, K_init_x=Kx_fil, K_init_y=Ky_v, K_init_z=Kz_v)

    return {
        "nogo_wall2_filament_refinement": {
            "L_box": L_box, "d_phys": d_phys, "Q": Q_chg, "u_star": u_star_nogo,
            "B_bag_r6": float(B_BAG),
            "rows": nogo_rows,
            "U_fil_power_law_slope": nogo_slope,
        },
        "dynamics_smooth_unmelted": dyn_smooth_unmelted,
        "dynamics_point_dipole_from_Kvac": dyn_pt_from_vac,
        "dynamics_point_dipole_from_filament_seed": dyn_pt_from_fil,
    }


# ---------------------------------------------------------------------------
# Sub-benchmark B1c — 3D Lattice Atoms (H, He, Li) with Exact Nonlocal Fock Exchange
#                     + Bosonic Li Collapse + Living vs. Frozen + 3D Wilson-Dirac
# ---------------------------------------------------------------------------
def settle_3d_lattice_atom(
    Z: int,
    N_grid: int,
    L_box: float,
    nuclear_mode: str = "lattice_coulomb",
    sigma_nuc: float = 0.25,
    bosonic: bool = False,
    living: bool = False,
    u_star: float = 500.0,
    max_iter: int = 80,
    tol: float = 1e-6,
    seed: int = 42,
) -> Dict[str, Any]:
    """
    3D Cartesian lattice Stiefel Hartree-Fock solver (exact nonlocal Fock exchange,
    exact H self-interaction cancellation, kinetic-preconditioned Riemannian BB + Armijo)
    on an N_grid^3 grounded Dirichlet box of width L_box.

    For spin-polarized unrestricted HF (or spin-singlet closed shell):
      H  (Z=1): 1 alpha orbital
      He (Z=2): 1 alpha + 1 beta orbital (same spatial orbital for singlet, or two independent spin orbitals)
      Li (Z=3): 2 alpha orbitals (orthonormal Stiefel frame X_a in St(2, N^3)) + 1 beta orbital (X_b in St(1, N^3))
    All orbitals start from random seeded complex/real grid noise (zero orbital labels!).
    """
    a = L_box / (N_grid + 1)
    dV = a ** 3
    coords = -0.5 * L_box + np.arange(1, N_grid + 1, dtype=np.float64) * a
    X, Y, Zg = np.meshgrid(coords, coords, coords, indexing="ij")
    r_grid = np.sqrt(X * X + Y * Y + Zg * Zg)
    lam3 = dst1_3d_eigs(N_grid, a)
    T_eigs = 0.5 * lam3  # Kinetic eigenvalues (1/2)(-Delta_a)

    # Nuclear charge density & exact discrete Poisson potential V_nuc = -phi_nuc
    if nuclear_mode == "lattice_coulomb":
        # Discrete point charge centered symmetrically on the grid
        # (Use a 1-cell delta at center for odd N_grid, or 8-cell symmetric cube for even N_grid
        #  so the nuclear centroid sits at exact (0,0,0) with full O_h cubic symmetry!)
        rho_nuc = np.zeros((N_grid, N_grid, N_grid), dtype=np.float64)
        if N_grid % 2 == 1:
            c = N_grid // 2
            rho_nuc[c, c, c] = Z / dV
        else:
            c = N_grid // 2
            rho_nuc[c - 1:c + 1, c - 1:c + 1, c - 1:c + 1] = Z / (8.0 * dV)
    elif nuclear_mode == "gaussian":
        g = np.exp(-0.5 * (r_grid ** 2) / (sigma_nuc * sigma_nuc))
        rho_nuc = Z * g / (dV * float(np.sum(g)))
    else:
        raise ValueError(nuclear_mode)

    b_harm = compute_open_monopole_harmonic_lift(N_grid, a, L_box, center=(0.0, 0.0, 0.0), lam3=lam3)
    phi_nuc = solve_poisson_open_monopole_3d(rho_nuc, a, L_box, center=(0.0, 0.0, 0.0), lam3=lam3, b_harm=b_harm)
    V_nuc = -phi_nuc

    # Bare nuclear field strain (for reference-subtracted living dielectric shift matching LP095!)
    pref_flux = (a * K_VAC) / (4.0 * math.pi)
    inv_s_denom = 1.0 / ((a ** 4) * u_star * K_VAC)

    def field_strains_from_phi(phi: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        fx = (pref_flux / K_VAC) * (phi[:-1, :, :] - phi[1:, :, :])
        fy = (pref_flux / K_VAC) * (phi[:, :-1, :] - phi[:, 1:, :])
        fz = (pref_flux / K_VAC) * (phi[:, :, :-1] - phi[:, :, 1:])
        return (
            2.0 * math.pi * (fx * fx) * inv_s_denom,
            2.0 * math.pi * (fy * fy) * inv_s_denom,
            2.0 * math.pi * (fz * fz) * inv_s_denom,
        )

    if living:
        snx, sny, snz = field_strains_from_phi(phi_nuc)
        D_nuc_tot = float(
            np.sum(K_VAC * snx - e_clr_vec(snx))
            + np.sum(K_VAC * sny - e_clr_vec(sny))
            + np.sum(K_VAC * snz - e_clr_vec(snz))
        )
    else:
        D_nuc_tot = 0.0

    # Spin partition (standard ground multiplicity: H=(1,0), He=(1,1), Li=(2,1); Bosonic=(1,0) with weight Z)
    if bosonic:
        n_alpha, n_beta = 1, 0
    elif Z == 1:
        n_alpha, n_beta = 1, 0
    elif Z == 2:
        n_alpha, n_beta = 1, 1
    elif Z == 3:
        n_alpha, n_beta = 2, 1
    else:
        raise ValueError(f"Unsupported Z={Z}")

    n3 = N_grid ** 3
    rng = np.random.default_rng(seed + 100 * Z + N_grid)

    def orth_col(M_mat: np.ndarray) -> np.ndarray:
        if M_mat.shape[1] == 0:
            return M_mat
        if M_mat.shape[1] == 1:
            nrm = math.sqrt(dV * float(np.sum(M_mat[:, 0] ** 2)))
            return M_mat / max(nrm, 1e-30)
        # Exact polar retraction in L^2(dV) inner product
        G = dV * (M_mat.T @ M_mat)
        G = 0.5 * (G + G.T)
        ev, U = np.linalg.eigh(G)
        return M_mat @ (U @ np.diag(1.0 / np.sqrt(np.maximum(ev, 1e-30))) @ U.T)

    # Random smooth-envelope + noise initial Stiefel frames (zero orbital labels!)
    env = np.exp(-0.25 * r_grid.ravel())
    Xa = orth_col((rng.standard_normal((n3, n_alpha)) * env[:, None]))
    Xb = orth_col((rng.standard_normal((n3, n_beta)) * env[:, None])) if n_beta > 0 else np.zeros((n3, 0))

    def eval_fock_and_energy(Xa_c: np.ndarray, Xb_c: np.ndarray) -> Tuple[float, np.ndarray, np.ndarray, Dict[str, float]]:
        # Total electronic density
        if bosonic:
            rho_e = (Z * (Xa_c[:, 0] ** 2)).reshape(N_grid, N_grid, N_grid)
        else:
            rho_a = np.sum(Xa_c ** 2, axis=1)
            rho_b = np.sum(Xb_c ** 2, axis=1) if n_beta > 0 else np.zeros(n3)
            rho_e = (rho_a + rho_b).reshape(N_grid, N_grid, N_grid)

        # Use exact reciprocal G_sym for variationally consistent Hartree & Fock exchange;
        # use exact physical open-monopole phi_e_phys = G_D(rho_e) + Q_e * b_harm for the living
        # electric field grad(phi_nuc - phi_e_phys) so boundary flux stays neutral at Q_nuc = Q_e!
        phi_e_sym = solve_poisson_sym_open_3d(rho_e, a, L_box, b_harm=b_harm, lam3=lam3)
        V_H = phi_e_sym  # Repulsive Hartree potential (exact variational derivative of 1/2 <rho, G_sym rho>)

        # Living dielectric reference-subtracted correction (smooth unmelted branch, first-order self-consistent)
        dU_liv = 0.0
        V_liv = np.zeros((N_grid, N_grid, N_grid), dtype=np.float64)
        s_max_liv = 0.0
        K_min_liv = K_VAC
        if living:
            # Since a^3 sum(rho_e) = N_e is constant on St(N_e, M), grad(b_harm * Q_e) is fixed and
            # delta(phi_tot) = -G_D(delta rho_e) -> exact adjoint V_liv = G_D(div_p / (4 pi))!
            phi_e_phys = solve_poisson_open_monopole_3d(rho_e, a, L_box, center=(0.0, 0.0, 0.0), lam3=lam3, b_harm=b_harm)
            phi_tot = phi_nuc - phi_e_phys
            stx, sty, stz = field_strains_from_phi(phi_tot)
            s_max_liv = float(max(np.max(stx), np.max(sty), np.max(stz)))
            Ktx = k_eq_vec(stx); Kty = k_eq_vec(sty); Ktz = k_eq_vec(stz)
            K_min_liv = float(min(np.min(Ktx), np.min(Kty), np.min(Ktz)))
            D_tot = float(
                np.sum(K_VAC * stx - e_clr_vec(stx))
                + np.sum(K_VAC * sty - e_clr_vec(sty))
                + np.sum(K_VAC * stz - e_clr_vec(stz))
            )
            dU_liv = dV * u_star * (D_nuc_tot - D_tot)
            # Exact variational derivative d(dU_liv)/d(rho_e) via adjoint Poisson solve:
            # d(dU_liv)/d(phi_tot) = B diag((4 pi / a) (K_eq/K_vac - 1) (pref/K_vac)^2) B^T phi_tot
            # = -div( (K_eq/K_vac - 1) grad phi_tot ) / (4 pi) -> solved against (-Delta_a)^{-1} 4 pi!
            # Compute source q_pol = -div( (1 - K_eq/K_vac) grad phi_tot ) / (4 pi)
            gx_p = (1.0 - Ktx / K_VAC) * (phi_tot[:-1, :, :] - phi_tot[1:, :, :]) / (a * a)
            gy_p = (1.0 - Kty / K_VAC) * (phi_tot[:, :-1, :] - phi_tot[:, 1:, :]) / (a * a)
            gz_p = (1.0 - Ktz / K_VAC) * (phi_tot[:, :, :-1] - phi_tot[:, :, 1:]) / (a * a)
            div_p = np.zeros((N_grid, N_grid, N_grid), dtype=np.float64)
            div_p[:-1, :, :] += gx_p; div_p[1:, :, :] -= gx_p
            div_p[:, :-1, :] += gy_p; div_p[:, 1:, :] -= gy_p
            div_p[:, :, :-1] += gz_p; div_p[:, :, 1:] -= gz_p
            # Since phi_tot = phi_nuc - (-Delta_a)^{-1} (4 pi rho_e),
            # d(dU_liv)/d(rho_e) = -(-Delta_a)^{-1} (div_p) * (-1)? Check sign carefully:
            # d(-D(s))/ds = K_eq - K_vac <= 0. As rho_e increases, phi_tot decreases, s decreases,
            # so -D(s) INCREASES => d(dU_liv)/d(rho_e) > 0 (repulsive screening penalty!).
            # Specifically: d(dU_liv) = sum_e (K_eq/K_vac - 1) * (a / 4 pi) * (dphi_tot_e) * delta(dphi_tot_e)
            # = -(a^3 / 4 pi) * sum_x div_p_x * delta(phi_tot_x)
            # = +(a^3) * sum_x [(-Delta_a)^{-1} div_p]_x * delta(rho_e_x)!
            # Check: (-Delta_a) V_liv = div_p => V_liv = solve_poisson(div_p / (4 pi))!
            V_liv = solve_poisson_dirichlet_dst1(div_p / (4.0 * math.pi), a, lam3)

        def apply_spin_block(X_blk: np.ndarray, bos_scale: float = 1.0) -> Tuple[np.ndarray, float, float, float]:
            n_o = X_blk.shape[1]
            if n_o == 0:
                return np.zeros_like(X_blk), 0.0, 0.0, 0.0
            FX = np.zeros_like(X_blk)
            E_kin = 0.0
            E_nuc_b = 0.0
            E_J_b = 0.0
            E_K_b = 0.0
            # 1-body + Hartree + Living
            for j in range(n_o):
                psi_j = X_blk[:, j].reshape(N_grid, N_grid, N_grid)
                T_psi = 0.5 * apply_neg_laplacian_dirichlet(psi_j, a)
                V_loc = V_nuc + (V_H * ((Z - 1.0) / Z if bosonic else 1.0)) + V_liv
                h_psi = T_psi + V_loc * psi_j
                FX[:, j] = h_psi.ravel()
                E_kin += bos_scale * dV * float(np.sum(psi_j * T_psi))
                E_nuc_b += bos_scale * dV * float(np.sum(psi_j * V_nuc * psi_j))
                E_J_b += 0.5 * bos_scale * dV * float(np.sum(psi_j * (V_H * ((Z - 1.0) / Z if bosonic else 1.0)) * psi_j))
            # Exact nonlocal Fock exchange K_ij (zero for bosonic Hartree; cancels self-interaction identically for H!)
            if not bosonic:
                for i in range(n_o):
                    psi_i = X_blk[:, i].reshape(N_grid, N_grid, N_grid)
                    for j in range(i, n_o):
                        psi_j = X_blk[:, j].reshape(N_grid, N_grid, N_grid)
                        rho_ij = psi_i * psi_j
                        K_ij = solve_poisson_sym_open_3d(rho_ij, a, L_box, b_harm=b_harm, lam3=lam3)
                        if i == j:
                            FX[:, i] -= (K_ij * psi_i).ravel()
                            E_K_b -= 0.5 * dV * float(np.sum(rho_ij * K_ij))
                        else:
                            FX[:, i] -= (K_ij * psi_j).ravel()
                            FX[:, j] -= (K_ij * psi_i).ravel()
                            E_K_b -= dV * float(np.sum(rho_ij * K_ij))
            return FX, E_kin, E_nuc_b, (E_J_b + E_K_b)

        FXa, Ek_a, En_a, Eee_a = apply_spin_block(Xa_c, bos_scale=(float(Z) if bosonic else 1.0))
        FXb, Ek_b, En_b, Eee_b = apply_spin_block(Xb_c, bos_scale=1.0) if n_beta > 0 else (np.zeros_like(Xb_c), 0.0, 0.0, 0.0)
        E_tot = (Ek_a + Ek_b) + (En_a + En_b) + (Eee_a + Eee_b) + dU_liv
        if bosonic:
            FXa *= float(Z)
        diag = {
            "E_kin": Ek_a + Ek_b, "E_nuc": En_a + En_b, "E_ee": Eee_a + Eee_b,
            "dU_liv": dU_liv, "s_max": s_max_liv, "K_min": K_min_liv,
        }
        return E_tot, FXa, FXb, diag

    def project_tangent(X_blk: np.ndarray, FX_blk: np.ndarray) -> np.ndarray:
        if X_blk.shape[1] == 0:
            return FX_blk
        L_mat = dV * (X_blk.T @ FX_blk)
        L_sym = 0.5 * (L_mat + L_mat.T)
        return FX_blk - X_blk @ L_sym

    def precond_tangent(X_blk: np.ndarray, G_blk: np.ndarray, FX_blk: np.ndarray) -> np.ndarray:
        if X_blk.shape[1] == 0:
            return G_blk
        # Per-orbital Rayleigh-energy kinetic shift (zero virtual eigensolver; matches EXP-LP-095!):
        # gives tight 1s core its large shift and diffuse 2s valence its small shift!
        P_blk = np.empty_like(G_blk)
        for j in range(G_blk.shape[1]):
            eps_j = dV * float(np.sum(X_blk[:, j] * FX_blk[:, j]))
            shift_j = max(0.30, min(6.0, abs(eps_j) + 0.25))
            inv_op = 1.0 / (T_eigs + shift_j)
            g3 = G_blk[:, j].reshape(N_grid, N_grid, N_grid)
            P_blk[:, j] = idstn(dstn(g3, type=1, norm="ortho") * inv_op, type=1, norm="ortho").ravel()
        return project_tangent(X_blk, P_blk)

    def canonicalize_occ(X_blk: np.ndarray, FX_blk: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        if X_blk.shape[1] <= 1:
            return X_blk, FX_blk
        F_occ = dV * (X_blk.T @ FX_blk)
        F_occ = 0.5 * (F_occ + F_occ.T)
        _, U_occ = np.linalg.eigh(F_occ)
        return X_blk @ U_occ, FX_blk @ U_occ

    # Directional tangent finite-difference self-test on initial seeded frame (checks exact
    # variational consistency of Fock = dE/dX for BOTH Frozen G_sym and Living V_liv!)
    fd_grad_rel_err = None
    if Z == 3 and N_grid == 24 and nuclear_mode == "lattice_coulomb" and not bosonic:
        E0_fd, FXa0, FXb0, _ = eval_fock_and_energy(Xa, Xb)
        rng_fd = np.random.default_rng(9701)
        Ha_raw = rng_fd.standard_normal(Xa.shape) * env[:, None]
        Hb_raw = rng_fd.standard_normal(Xb.shape) * env[:, None]
        # Project onto Stiefel tangent space (X^T H + H^T X = 0)
        def to_tangent(Xb_m: np.ndarray, H_m: np.ndarray) -> np.ndarray:
            S_sym = 0.5 * dV * (Xb_m.T @ H_m + H_m.T @ Xb_m)
            return H_m - Xb_m @ S_sym
        Da = to_tangent(Xa, Ha_raw)
        Db = to_tangent(Xb, Hb_raw)
        nrm_d = math.sqrt(dV * (float(np.sum(Da * Da)) + float(np.sum(Db * Db))))
        Da /= nrm_d; Db /= nrm_d
        eps_fd = 1e-4
        Ep, _, _, _ = eval_fock_and_energy(orth_col(Xa + eps_fd * Da), orth_col(Xb + eps_fd * Db))
        Em, _, _, _ = eval_fock_and_energy(orth_col(Xa - eps_fd * Da), orth_col(Xb - eps_fd * Db))
        dE_fd = (Ep - Em) / (2.0 * eps_fd)
        # Note: E(X) has factor 2 in real variation dE = 2 * sum <FX, D> (since E is quadratic in X)
        dE_an = 2.0 * dV * (float(np.sum(FXa0 * Da)) + float(np.sum(FXb0 * Db)))
        fd_grad_rel_err = abs(dE_fd - dE_an) / max(1e-12, abs(dE_fd))

    E, FXa, FXb, diag = eval_fock_and_energy(Xa, Xb)
    Xa, FXa = canonicalize_occ(Xa, FXa)
    Ga = project_tangent(Xa, FXa)
    Gb = project_tangent(Xb, FXb)
    res = math.sqrt(dV * (float(np.sum(Ga * Ga)) + float(np.sum(Gb * Gb))))

    prev_Xa, prev_Xb = None, None
    prev_Ga, prev_Gb = None, None
    step = 0.8
    iters_done = 0
    for it in range(max_iter):
        iters_done = it + 1
        if res < tol:
            break
        Pa = precond_tangent(Xa, Ga, FXa)
        Pb = precond_tangent(Xb, Gb, FXb)
        if prev_Xa is not None:
            sa = Xa - prev_Xa; sb = Xb - prev_Xb
            ya = Ga - prev_Ga; yb = Gb - prev_Gb
            sy = dV * (float(np.sum(sa * ya)) + float(np.sum(sb * yb)))
            ss = dV * (float(np.sum(sa * sa)) + float(np.sum(sb * sb)))
            if sy > 1e-14:
                gp = dV * (float(np.sum(Ga * Pa)) + float(np.sum(Gb * Pb)))
                gg = dV * (float(np.sum(Ga * Ga)) + float(np.sum(Gb * Gb)))
                step = min(2.0, max(0.10, (ss / sy) * (gg / max(gp, 1e-16))))
        slope = dV * (float(np.sum(Ga * Pa)) + float(np.sum(Gb * Pb)))
        t = step
        accepted = False
        for _ in range(18):
            Xa_try = orth_col(Xa - t * Pa)
            Xb_try = orth_col(Xb - t * Pb) if n_beta > 0 else Xb
            E_try, FXa_t, FXb_t, diag_t = eval_fock_and_energy(Xa_try, Xb_try)
            if E_try <= E - 1e-4 * t * slope + 1e-13:
                prev_Xa, prev_Xb = Xa, Xb
                prev_Ga, prev_Gb = Ga, Gb
                Xa, Xb, E, FXa, FXb, diag = Xa_try, Xb_try, E_try, FXa_t, FXb_t, diag_t
                if (it + 1) % 5 == 0 and n_alpha > 1:
                    Xa, FXa = canonicalize_occ(Xa, FXa)
                    prev_Xa = None  # reset BB history across occupied-subspace gauge rotation
                Ga = project_tangent(Xa, FXa)
                Gb = project_tangent(Xb, FXb)
                res = math.sqrt(dV * (float(np.sum(Ga * Ga)) + float(np.sum(Gb * Gb))))
                accepted = True
                break
            t *= 0.5
        if not accepted:
            break

    # Canonicalize occupied orbitals within each spin subspace (diagonalize F_occ) for orbital diagnostics
    orbital_diags = []
    if n_alpha > 0:
        F_occ_a = dV * (Xa.T @ FXa)
        F_occ_a = 0.5 * (F_occ_a + F_occ_a.T)
        ev_a, U_a = np.linalg.eigh(F_occ_a)
        Xa_can = Xa @ U_a
        for j in range(n_alpha):
            psi3 = Xa_can[:, j].reshape(N_grid, N_grid, N_grid)
            mean_r = dV * float(np.sum((psi3 * psi3) * r_grid))
            # Spherical / parity s-wave purity: fraction of norm symmetric under cubic reflections (x->-x, y->-y, z->-z)
            psi_even = 0.125 * (
                psi3 + psi3[::-1, :, :] + psi3[:, ::-1, :] + psi3[:, :, ::-1]
                + psi3[::-1, ::-1, :] + psi3[::-1, :, ::-1] + psi3[:, ::-1, ::-1] + psi3[::-1, ::-1, ::-1]
            )
            even_parity_frac = dV * float(np.sum(psi_even * psi_even))
            # Radial shell-averaged wavefunction sign-change diagnostic (detects 2s radial node!)
            r_bins = np.linspace(0.0, 0.45 * L_box, 18)
            r_means = []
            for bi in range(len(r_bins) - 1):
                mask = (r_grid >= r_bins[bi]) & (r_grid < r_bins[bi + 1])
                if np.any(mask):
                    r_means.append(float(np.mean(psi3[mask])))
            # Count genuine radial sign changes (ignoring tiny noise < 2% of peak)
            peak = max((abs(v) for v in r_means), default=1.0)
            sig_vals = [v for v in r_means if abs(v) > 0.02 * peak]
            n_radial_nodes = sum(1 for k in range(len(sig_vals) - 1) if sig_vals[k] * sig_vals[k + 1] < 0)
            orbital_diags.append({
                "spin": "alpha", "idx": j, "eps_Ha": float(ev_a[j]),
                "mean_r_bohr": mean_r, "even_parity_s_frac": even_parity_frac,
                "n_radial_nodes": int(n_radial_nodes),
            })

    orth_err_a = float(np.linalg.norm(dV * (Xa.T @ Xa) - np.eye(n_alpha)))
    return {
        "Z": Z, "N_grid": N_grid, "L_box": L_box, "a": a,
        "nuclear_mode": nuclear_mode, "bosonic": bosonic, "living": living,
        "E_tot": E, "E_kin": diag["E_kin"], "E_nuc": diag["E_nuc"], "E_ee": diag["E_ee"],
        "dU_liv": diag["dU_liv"], "s_max": diag["s_max"], "K_min": diag["K_min"],
        "res": res, "iters": iters_done, "orth_err": orth_err_a,
        "fd_grad_rel_err": fd_grad_rel_err,
        "alpha_orbitals": orbital_diags,
    }


def run_b1c_3d_lattice_atoms_and_wilson_dirac() -> Dict[str, Any]:
    # 1. Exact H self-interaction cancellation check (E_ee = E_J + E_K == 0 to machine precision!)
    h_sic = settle_3d_lattice_atom(Z=1, N_grid=24, L_box=14.0, nuclear_mode="lattice_coulomb", max_iter=60, tol=1e-7)

    # 2. Smooth fixed-width Gaussian nuclear refinement (sigma_nuc = 0.50, L = 14.0, even dual-centered N = 16, 24, 32, 48)
    #    Cleanly measures O(a^2) lattice discretization convergence without point-cusp Watson spikes!
    smooth_nuc_rows = {}
    for sym, Z in [("H", 1), ("He", 2), ("Li", 3)]:
        rows = []
        for N in (16, 24, 32, 48):
            r = settle_3d_lattice_atom(
                Z=Z, N_grid=N, L_box=14.0, nuclear_mode="gaussian", sigma_nuc=0.50,
                max_iter=450, tol=1e-6,
            )
            rows.append(r)
        e16, e24, e32, e48 = [r["E_tot"] for r in rows]
        a16, a24, a32, a48 = [r["a"] for r in rows]
        E_rich = (e48 * (a32 ** 2) - e32 * (a48 ** 2)) / (a32 ** 2 - a48 ** 2)
        smooth_nuc_rows[sym] = {
            "sigma_nuc_bohr": 0.50,
            "rows": rows,
            "E_richardson_a2": float(E_rich),
            "converging_step_ratio": abs(e48 - e32) / max(1e-12, abs(e32 - e24)),
        }

    # 3. Dual-cell-centered Lattice-Coulomb refinement toward EXP-LP-095 continuum NR-HF (L = 14.0, N = 16, 24, 32, 48)
    #    + Independent box-size FSS check at fixed spacing a = 0.5 (L = 10.5, 14.5, 18.5 -> N = 20, 28, 36)
    #    + 3D Lattice Bosonic Li (1s^3) collapse vs. Fermionic Li (1s^2 2s^1) Pauli node verification
    #    + Head-to-head Living (dK/dt != 0) vs. Frozen (dK/dt = 0) on He & Li (smooth unmelted branch)
    coulomb_refinement = {}
    for sym, Z in [("H", 1), ("He", 2), ("Li", 3)]:
        rows = []
        for N in (16, 24, 32, 48):
            r = settle_3d_lattice_atom(
                Z=Z, N_grid=N, L_box=14.0, nuclear_mode="lattice_coulomb",
                max_iter=450, tol=1e-6,
            )
            r["err_vs_lp095_nr_Ha"] = r["E_tot"] - LP095_NR_REF_HA[sym]
            r["rel_err_vs_lp095_nr"] = abs(r["E_tot"] - LP095_NR_REF_HA[sym]) / abs(LP095_NR_REF_HA[sym])
            rows.append(r)
        # Linear-in-a Richardson extrapolation from N=32, 48 (for O(a) dual-cell cusp)
        a32, a48 = rows[-2]["a"], rows[-1]["a"]
        e32, e48 = rows[-2]["E_tot"], rows[-1]["E_tot"]
        E_extrap_a1 = (e48 * a32 - e32 * a48) / (a32 - a48)
        coulomb_refinement[sym] = {
            "lp095_nr_ref_Ha": LP095_NR_REF_HA[sym],
            "exact_cont_nr_hf_Ha": EXACT_CONT_NR_HF[sym],
            "rows": rows,
            "E_extrap_linear_a": float(E_extrap_a1),
            "extrap_rel_err_vs_lp095_nr": abs(E_extrap_a1 - LP095_NR_REF_HA[sym]) / abs(LP095_NR_REF_HA[sym]),
        }

    # Box-size FSS check on Li at matched spacing a = 0.5 (N = 20, 28, 36 -> L = 10.5, 14.5, 18.5)
    box_fss_li = []
    for N_f, L_f in [(20, 10.5), (28, 14.5), (36, 18.5)]:
        r = settle_3d_lattice_atom(Z=3, N_grid=N_f, L_box=L_f, nuclear_mode="lattice_coulomb", max_iter=450, tol=1e-6)
        box_fss_li.append(r)

    # 3D Lattice Bosonic Li (1s^3) collapse vs. Fermionic Li (1s^2 2s^1) at N = 32, L = 14.0
    li_boson_32 = settle_3d_lattice_atom(Z=3, N_grid=32, L_box=14.0, nuclear_mode="lattice_coulomb", bosonic=True, max_iter=70, tol=1e-6)
    li_fermion_32 = coulomb_refinement["Li"]["rows"][2]  # N = 32

    # Head-to-head Living vs. Frozen smooth-branch atomic shifts on He and Li (N = 24, L = 14.0, u_* = 500.0)
    # Strictly SYMMETRIC convergence budgets (max_iter=450, tol=1e-6 for BOTH Frozen & Living!)
    living_vs_frozen_atoms = {}
    for sym, Z in [("He", 2), ("Li", 3)]:
        r_frz = coulomb_refinement[sym]["rows"][1]  # N = 24 (max_iter=450, tol=1e-6)
        r_liv = settle_3d_lattice_atom(
            Z=Z, N_grid=24, L_box=14.0, nuclear_mode="lattice_coulomb",
            living=True, u_star=500.0, max_iter=450, tol=1e-6,
        )
        living_vs_frozen_atoms[sym] = {
            "E_frozen_Ha": r_frz["E_tot"],
            "E_living_Ha": r_liv["E_tot"],
            "res_frozen": r_frz["res"],
            "res_living": r_liv["res"],
            "iters_frozen": r_frz["iters"],
            "iters_living": r_liv["iters"],
            "fd_grad_rel_err_frozen": r_frz["fd_grad_rel_err"],
            "fd_grad_rel_err_living": r_liv["fd_grad_rel_err"],
            "dE_living_minus_frozen_Ha": r_liv["E_tot"] - r_frz["E_tot"],
            "dU_liv_net_Ha": r_liv["dU_liv"],
            "K_min": r_liv["K_min"],
            "s_max": r_liv["s_max"],
            "unmelted": bool(r_liv["K_min"] > 1.5 and r_liv["s_max"] < S_MELT),
        }

    # 4. 3D Naive Lattice Dirac (8 doublers) vs. Wilson-Dirac (7 doublers lifted)
    #    + 1D/3D Gap-Targeted Positive-Energy Bound-State Check (avoiding Dirac sea collapse!)
    a_wd = 0.5
    r_W = 1.0
    m_c = 1.0  # Dimensionless rest mass scale (c^2 = m c^2)
    corners = [(b0, b1, b2) for b0 in (0, 1) for b1 in (0, 1) for b2 in (0, 1)]
    corner_rows = []
    for b0, b1, b2 in corners:
        k = np.array([b0 * math.pi / a_wd, b1 * math.pi / a_wd, b2 * math.pi / a_wd])
        sin_norm_sq = float(np.sum((np.sin(a_wd * k) / a_wd) ** 2))
        wilson_mass = (2.0 * r_W / a_wd) * float(np.sum(np.sin(0.5 * a_wd * k) ** 2))
        corner_rows.append({
            "corner_bits": [b0, b1, b2],
            "naive_disp_sq": sin_norm_sq,
            "wilson_mass_lift": wilson_mass,
            "wilson_disp_sq": sin_norm_sq + wilson_mass ** 2,
        })
    n_naive_zeros = sum(1 for r in corner_rows if r["naive_disp_sq"] < 1e-24)
    n_wilson_zeros = sum(1 for r in corner_rows if r["wilson_disp_sq"] < 1e-24)
    min_doubler_lift = min(r["wilson_mass_lift"] for r in corner_rows if r["corner_bits"] != [0, 0, 0])

    # Gap-targeted positive-energy Wilson-Dirac check on a compact 3D periodic/grounded 6^3 grid
    # (4 * 6^3 = 864 dim -> exact dense Hermitian diagonalization targeting E > 0, zero Dirac-sea collapse!)
    # Compare positive-energy gap & Hydrogen relativistic shift 6.76e-6 Ha vs 3D grid discretization error!
    N_wd = 6
    L_wd = 8.0
    a_d = L_wd / (N_wd + 1)
    c_l = C_LIGHT_FLAGSHIP_S3C
    # Standard Dirac alpha_1, alpha_2, alpha_3, beta (4x4 Hermitian)
    sx = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    sy = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    sz = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    I2 = np.eye(2, dtype=np.complex128)
    Z2 = np.zeros((2, 2), dtype=np.complex128)
    alphas = [np.block([[Z2, s], [s, Z2]]) for s in (sx, sy, sz)]
    beta = np.block([[I2, Z2], [Z2, -I2]])

    # Build 1D Dirichlet central-difference D1 and 2nd-difference D2 on N_wd sites
    D1 = np.zeros((N_wd, N_wd), dtype=np.complex128)
    D2 = np.zeros((N_wd, N_wd), dtype=np.complex128)
    for i in range(N_wd):
        D2[i, i] = 2.0 / (a_d * a_d)
        if i + 1 < N_wd:
            D1[i, i + 1] = 1.0 / (2.0 * a_d)
            D1[i + 1, i] = -1.0 / (2.0 * a_d)
            D2[i, i + 1] = -1.0 / (a_d * a_d)
            D2[i + 1, i] = -1.0 / (a_d * a_d)
    In = np.eye(N_wd, dtype=np.complex128)
    # 3D operators
    Dx = np.kron(np.kron(D1, In), In)
    Dy = np.kron(np.kron(In, D1), In)
    Dz = np.kron(np.kron(In, In), D1)
    Lap3 = np.kron(np.kron(D2, In), In) + np.kron(np.kron(In, D2), In) + np.kron(np.kron(In, In), D2)
    # Smooth Hydrogen potential on 6^3
    cs_d = -0.5 * L_wd + np.arange(1, N_wd + 1, dtype=np.float64) * a_d
    Xd, Yd, Zd = np.meshgrid(cs_d, cs_d, cs_d, indexing="ij")
    Vd = -1.0 / np.sqrt(Xd * Xd + Yd * Yd + Zd * Zd + (0.6 * a_d) ** 2)
    V_mat = np.diag(Vd.ravel()).astype(np.complex128)
    I_sp = np.eye(N_wd ** 3, dtype=np.complex128)

    # Free + Coulomb 4-component Wilson-Dirac Hamiltonian (subtracting rest mass c^2 so pos branch ~ 0, neg ~ -2 c^2):
    # H_WD = -i c sum_mu (alpha_mu kron D_mu) + beta kron (c^2 I + (1/2) r_W c a_d Lap3) - c^2 I + I4 kron V
    H_wd = (
        -1j * c_l * (np.kron(alphas[0], Dx) + np.kron(alphas[1], Dy) + np.kron(alphas[2], Dz))
        + np.kron(beta, (c_l * c_l) * I_sp + 0.5 * r_W * c_l * a_d * Lap3)
        - (c_l * c_l) * np.eye(4 * (N_wd ** 3), dtype=np.complex128)
        + np.kron(np.eye(4, dtype=np.complex128), V_mat)
    )
    wd_herm_err = float(np.linalg.norm(H_wd - H_wd.conj().T))
    evals_wd = np.linalg.eigvalsh(0.5 * (H_wd + H_wd.conj().T))
    n_pos_wd = int(np.sum(evals_wd > -c_l * c_l))
    n_neg_wd = int(np.sum(evals_wd <= -c_l * c_l))
    pos_evals = evals_wd[evals_wd > -c_l * c_l]
    neg_evals = evals_wd[evals_wd <= -c_l * c_l]
    # Exact gap-targeted positive-energy ground state (strictly above -c^2 Dirac sea!)
    E_wd_pos_gs = float(pos_evals[0])
    E_wd_neg_top = float(neg_evals[-1])
    dirac_gap = E_wd_pos_gs - E_wd_neg_top

    # Compare H relativistic shift at flagship S_3c (c = 135.9748) vs 3D grid discretization error at N=48:
    h_rel_shift_s3c = (c_l * c_l) * (math.sqrt(1.0 - 1.0 / (c_l * c_l)) - 1.0) - (-0.5)
    h_48_disc_err = abs(coulomb_refinement["H"]["rows"][-1]["E_tot"] - EXACT_CONT_NR_HF["H"])

    return {
        "H_self_interaction_check": {
            "N_grid": 24,
            "E_ee_H_Ha": h_sic["E_ee"],
            "abs_E_ee_H_Ha": abs(h_sic["E_ee"]),
        },
        "smooth_gaussian_nucleus_refinement": smooth_nuc_rows,
        "lattice_coulomb_refinement_vs_lp095": coulomb_refinement,
        "box_size_fss_Li_fixed_a0p5": box_fss_li,
        "bosonic_vs_fermionic_Li_3D_N32": {
            "N_grid": 32,
            "E_Li_bosonic_1s3_Ha": li_boson_32["E_tot"],
            "E_Li_fermionic_1s2_2s1_Ha": li_fermion_32["E_tot"],
            "fermion_minus_boson_Ha": li_fermion_32["E_tot"] - li_boson_32["E_tot"],
            "fermionic_alpha_orbitals": li_fermion_32["alpha_orbitals"],
        },
        "living_vs_frozen_3D_atoms_smooth_branch": living_vs_frozen_atoms,
        "wilson_dirac_3D_audit": {
            "corner_rows": corner_rows,
            "n_naive_zeros": n_naive_zeros,
            "n_wilson_zeros": n_wilson_zeros,
            "min_doubler_mass_lift": min_doubler_lift,
            "expected_2rW_over_a": 2.0 * r_W / a_wd,
            "gap_targeted_3D_6cube": {
                "N_wd": N_wd, "c_light_S3c": c_l, "herm_err": wd_herm_err,
                "n_pos_states": n_pos_wd, "n_neg_states": n_neg_wd,
                "E_pos_gs_Ha": E_wd_pos_gs, "E_neg_sea_top_Ha": E_wd_neg_top,
                "dirac_spectral_gap_Ha": dirac_gap,
            },
            "honest_relativistic_resolution_check": {
                "H_exact_rel_shift_S3c_Ha": h_rel_shift_s3c,
                "H_3D_48cube_discretization_err_Ha": h_48_disc_err,
                "uniform_48cube_resolves_H_rel_shift": bool(h_48_disc_err < 0.2 * abs(h_rel_shift_s3c)),
                "honest_disclosure": (
                    "Uniform 48^3 Cartesian grid discretization error (~1e-2 Ha) exceeds Hydrogen's "
                    "6.76e-6 Ha relativistic shift by >1000x; resolving atomic relativistic fine structure "
                    "quantitatively requires graded radial FEM / 1e-X2C (EXP-LP-095 / EXP-LP-097B2), "
                    "while the 3D uniform lattice establishes O(a^0) gauged Coulomb persistence, Pauli 2s node "
                    "emergence, and Wilson-Dirac 7-doubler elimination."
                ),
            },
        },
    }


# ---------------------------------------------------------------------------
# Figure Generation (300 dpi)
# ---------------------------------------------------------------------------
def make_figure(out_data: Dict[str, Any], fig_path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.4), dpi=300)

    # Panel A: B1a — Gauged O(a^0) Persistence vs. Ungauged Rung 2.2 O(a^2) Overlap Attenuation
    ax = axes[0, 0]
    cmp_rows = out_data["parts"]["b1a_gauge_and_electrostatics"]["gauged_vs_ungauged_refinement"]["rows"]
    a_vals = [r["a"] for r in cmp_rows]
    g_vals = [abs(r["gauged_E_cross"]) / abs(cmp_rows[0]["gauged_E_cross"]) for r in cmp_rows]
    u_vals = [r["ungauged_sharedK_overlap"] / cmp_rows[0]["ungauged_sharedK_overlap"] for r in cmp_rows]
    ax.loglog(a_vals, g_vals, "s-", color="#2563eb", lw=2.2, label=f"Gauged U(1) Cross-Coulomb (slope={out_data['parts']['b1a_gauge_and_electrostatics']['gauged_vs_ungauged_refinement']['gauged_power_law_slope']:+.2f})")
    ax.loglog(a_vals, u_vals, "o--", color="#dc2626", lw=2.2, label=f"Ungauged Shared-K_e Overlap (slope={out_data['parts']['b1a_gauge_and_electrostatics']['gauged_vs_ungauged_refinement']['ungauged_power_law_slope']:+.2f})")
    ref_a2 = [(a / a_vals[0]) ** 2 for a in a_vals]
    ax.loglog(a_vals, ref_a2, ":", color="#6b7280", lw=1.4, label=r"Exact $O(a^2)$ scaling reference")
    ax.invert_xaxis()
    ax.set_xlabel("Lattice Spacing a (refining left -> right)")
    ax.set_ylabel("Normalized Interaction Energy (relative to coarsest)")
    ax.set_title("A. B1a: Gauged U(1) O(a^0) Persistence vs. Ungauged O(a^2) Decay")
    ax.legend(fontsize=8, loc="lower left")
    ax.grid(True, which="both", alpha=0.3)

    # Panel B: B1b — No-Go Wall #2 Constructive 1D Filament Collapse vs. Frozen Thomson Energy
    ax = axes[0, 1]
    ng_rows = out_data["parts"]["b1b_living_dielectric_and_nogo_wall2"]["nogo_wall2_filament_refinement"]["rows"]
    a_ng = [r["a"] for r in ng_rows]
    u_fil = [r["U_fil_living"] for r in ng_rows]
    u_ceil = [r["U_bag_ceiling"] for r in ng_rows]
    u_frz = [r["U_frozen_thomson"] for r in ng_rows]
    ax.loglog(a_ng, u_frz, "^-", color="#059669", lw=2.0, label="Frozen Thomson Dipole U_frozen(f_*)")
    ax.loglog(a_ng, u_fil, "o-", color="#dc2626", lw=2.2, label=f"Living 1D Filament U_a(f_fil) (slope={out_data['parts']['b1b_living_dielectric_and_nogo_wall2']['nogo_wall2_filament_refinement']['U_fil_power_law_slope']:+.2f})")
    ax.loglog(a_ng, u_ceil, "k--", lw=1.4, label=r"Mod 97 Exact Ceiling $d\,u_*\,B_{\rm bag}\,a^2$")
    ax.invert_xaxis()
    ax.set_xlabel("Lattice Spacing a (refining left -> right)")
    ax.set_ylabel("Dipole Electrostatic Energy (log)")
    ax.set_title("B. B1b: No-Go Wall #2 — Living 1D Filament Collapse O(a^2) -> 0")
    ax.legend(fontsize=8, loc="best")
    ax.grid(True, which="both", alpha=0.3)

    # Panel C: B1c — 3D Lattice Stiefel HF Atoms (H, He, Li) Convergence to EXP-LP-095 NR-HF
    ax = axes[1, 0]
    cr = out_data["parts"]["b1c_3d_lattice_atoms_and_wilson_dirac"]["lattice_coulomb_refinement_vs_lp095"]
    colors = {"H": "#2563eb", "He": "#059669", "Li": "#7c3aed"}
    for sym in ("H", "He", "Li"):
        rows = cr[sym]["rows"]
        as_c = [r["a"] for r in rows]
        rel_e = [r["rel_err_vs_lp095_nr"] * 100.0 for r in rows]
        ax.plot(as_c, rel_e, "o-", color=colors[sym], lw=2.0, label=f"{sym} (N=48 err={rel_e[-1]:.2f}%, extrap={cr[sym]['extrap_rel_err_vs_lp095_nr']*100:.2f}%)")
    ax.invert_xaxis()
    ax.set_xlabel("3D Grid Spacing a (Bohr, L = 14 a_0)")
    ax.set_ylabel("|E_3D - E_LP095_NR| / |E_LP095_NR| (%)")
    ax.set_title("C. B1c: 3D Gauged Lattice Stiefel HF Convergence (H, He, Li)")
    ax.legend(fontsize=8, loc="upper left")
    ax.grid(True, alpha=0.3)

    # Panel D: B1c — 3D Lattice Bosonic Li (1s^3) Collapse vs. Fermionic Li (1s^2 2s^1) + Wilson-Dirac
    ax = axes[1, 1]
    li_cmp = out_data["parts"]["b1c_3d_lattice_atoms_and_wilson_dirac"]["bosonic_vs_fermionic_Li_3D_N32"]
    bars = [li_cmp["E_Li_bosonic_1s3_Ha"], li_cmp["E_Li_fermionic_1s2_2s1_Ha"], LP095_NR_REF_HA["Li"]]
    bar_labels = ["3D Lattice\nBosonic Li (1s³)", "3D Lattice\nFermionic Li (1s²2s¹)", "Continuum\nEXP-LP-095 NR-HF"]
    bar_colors = ["#dc2626", "#2563eb", "#059669"]
    ax.bar(range(3), bars, color=bar_colors, width=0.55)
    ax.set_xticks(range(3))
    ax.set_xticklabels(bar_labels, fontsize=8.5)
    ax.set_ylabel("Total Energy (Hartree)")
    ax.set_title("D. B1c: 3D Lattice Pauli Exclusion in Li (N=32) vs. Bosonic Collapse")
    for idx_b, val_b in enumerate(bars):
        ax.text(idx_b, val_b - 0.55, f"{val_b:.3f} Ha", ha="center", va="top", color="white", fontweight="bold", fontsize=8.5)
    orb2 = li_cmp["fermionic_alpha_orbitals"][1]
    orb1 = li_cmp["fermionic_alpha_orbitals"][0]
    info_txt = (
        f"3D Fermionic Li α-orbitals:\n"
        f"  1s: <r>={orb1['mean_r_bohr']:.2f} a0, nodes={orb1['n_radial_nodes']}, s-frac={orb1['even_parity_s_frac']:.3f}\n"
        f"  2s: <r>={orb2['mean_r_bohr']:.2f} a0, nodes={orb2['n_radial_nodes']}, s-frac={orb2['even_parity_s_frac']:.3f}\n"
        f"Wilson-Dirac: 8 naive -> 1 physical (7 lifted)"
    )
    ax.text(0.03, 0.06, info_txt, transform=ax.transAxes, fontsize=7.6,
            bbox=dict(boxstyle="round,pad=0.35", fc="#f8fafc", ec="#94a3b8"))
    ax.grid(True, axis="y", alpha=0.3)

    fig.suptitle("EXP-LP-097B1 (Rung 2.4B Track B1): 3D Gauged U(1) Living Lattice, No-Go Wall #2 & Continuum Atoms",
                 fontsize=11.8, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fig_path, dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main Confirmatory Driver
# ---------------------------------------------------------------------------
def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-097B1: 3D Gauged U(1) Living Lattice, No-Go Wall #2 & Atoms")
    parser.add_argument("--workers", type=int, default=1, help="Worker count (single-threaded FFT/CG)")
    parser.add_argument("--out-dir", type=str, default=None, help="Optional output directory override")
    args = parser.parse_args()

    t0 = time.perf_counter()
    script_path = Path(__file__).resolve()
    repo_root = script_path.parents[2]
    res_dir = Path(args.out_dir).resolve() if args.out_dir else (repo_root / "experiments" / "lattice_physics" / "results")
    fig_dir = (Path(args.out_dir).resolve() / "figures") if args.out_dir else (repo_root / "experiments" / "lattice_physics" / "figures")
    res_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)

    git_head, git_dirty = "unknown", True
    try:
        git_head = subprocess.check_output(["git", "-C", str(repo_root), "rev-parse", "HEAD"], text=True).strip()
        git_dirty = bool(subprocess.check_output(["git", "-C", str(repo_root), "status", "--porcelain"], text=True).strip())
    except Exception:
        pass
    mod97_path = repo_root / "Foundation" / "Rung2_Matter_3D" / "LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean"
    mod97_sha = hashlib.sha256(mod97_path.read_bytes()).hexdigest() if mod97_path.exists() else "not_found"
    script_sha = hashlib.sha256(script_path.read_bytes()).hexdigest()

    print("=== EXP-LP-097B1 START (Track B1: 3D Gauged U(1) Living Lattice, No-Go Wall #2 & H/He/Li Atoms) ===")

    t_a = time.perf_counter()
    b1a = run_b1a_gauge_and_electrostatics()
    gi = b1a["gauge_invariance"]
    print(f"[B1a] ({time.perf_counter()-t_a:.2f}s) Gauge & Electrostatics:")
    print(f"  max|W_p-1|={gi['max_plaquette_curvature_abs_Wp_minus_1']:.3f} | S_Max gauge err={gi['maxwell_action_rel_gauge_defect']:.2e} | H_hop err={gi['covariant_hopping_rel_gauge_defect']:.2e} | Cl02 err={gi['cl02_matrix_trace_specialization_err']:.2e}")
    print(f"  Fourier order={b1a['fourier_symbol_refinement']['convergence_order']:.3f} | Dirichlet mfg phi_L2 order={b1a['dirichlet_manufactured_source']['phi_l2_order']:.3f} | max Gauss res={max(r['gauss_res'] for r in b1a['dirichlet_manufactured_source']['rows']):.2e}")
    gvu = b1a["gauged_vs_ungauged_refinement"]
    print(f"  Gauged cross-Coulomb slope={gvu['gauged_power_law_slope']:+.4f} (O(a^0), N=48 ratio={gvu['rows'][-1]['gauged_E_cross_ratio_to_open_cont']:.4f}) vs Ungauged shared-K slope={gvu['ungauged_power_law_slope']:+.4f} (O(a^2))")

    t_b = time.perf_counter()
    b1b = run_b1b_living_dielectric_and_nogo_wall2()
    ng = b1b["nogo_wall2_filament_refinement"]
    print(f"[B1b] ({time.perf_counter()-t_b:.2f}s) Living Dielectric & No-Go Wall #2:")
    print(f"  1D Filament Gauss err={max(r['gauss_fil_err'] for r in ng['rows']):.2e} | U_fil slope={ng['U_fil_power_law_slope']:+.4f} (O(a^2)!) | N=48 U_fil={ng['rows'][-1]['U_fil_living']:.4e} <= ceil {ng['rows'][-1]['U_bag_ceiling']:.4e} (vs U_frz={ng['rows'][-1]['U_frozen_thomson']:.3f})")
    ds = b1b["dynamics_smooth_unmelted"]
    dv = b1b["dynamics_point_dipole_from_Kvac"]
    df = b1b["dynamics_point_dipole_from_filament_seed"]
    print(f"  Smooth unmelted (u*=50): K_min={ds['final']['K_min']:.4f}, melt={ds['final']['melted_fraction']:.3f}, U_live={ds['final']['U_live']:.5f} < U_frz={ds['U_frozen']:.5f}, thomson_err={ds['thomson_loop_err']:.2e}")
    print(f"  Point dipole (u*=0.8): Kvac-start K_min={dv['final']['K_min']:.4f}, U_live={dv['final']['U_live']:.4f} | Filament-seed K_min={df['final']['K_min']:.5f}, melt={df['final']['melted_fraction']:.4f}, U_live={df['final']['U_live']:.4f} (vs U_frz={df['U_frozen']:.4f})")

    t_c = time.perf_counter()
    b1c = run_b1c_3d_lattice_atoms_and_wilson_dirac()
    print(f"[B1c] ({time.perf_counter()-t_c:.2f}s) 3D Lattice Atoms (H, He, Li) & Wilson-Dirac:")
    print(f"  H exact self-interaction cancellation |E_ee| = {b1c['H_self_interaction_check']['abs_E_ee_H_Ha']:.2e} Ha")
    for sym in ("H", "He", "Li"):
        d = b1c["lattice_coulomb_refinement_vs_lp095"][sym]
        r48 = d["rows"][-1]
        print(f"  {sym:2s}: N=48 E={r48['E_tot']:.5f} Ha (ref={d['lp095_nr_ref_Ha']:.5f}, rel={r48['rel_err_vs_lp095_nr']*100:.2f}%) | linear extrap={d['E_extrap_linear_a']:.5f} Ha (rel={d['extrap_rel_err_vs_lp095_nr']*100:.2f}%)")
    li_cmp = b1c["bosonic_vs_fermionic_Li_3D_N32"]
    print(f"  3D Li (N=32): Bosonic 1s^3={li_cmp['E_Li_bosonic_1s3_Ha']:.4f} Ha vs Fermionic 1s^2 2s^1={li_cmp['E_Li_fermionic_1s2_2s1_Ha']:.4f} Ha (gap={li_cmp['fermion_minus_boson_Ha']:+.4f} Ha)")
    print(f"  3D Li alpha orbitals: 1s <r>={li_cmp['fermionic_alpha_orbitals'][0]['mean_r_bohr']:.3f} nodes={li_cmp['fermionic_alpha_orbitals'][0]['n_radial_nodes']} | 2s <r>={li_cmp['fermionic_alpha_orbitals'][1]['mean_r_bohr']:.3f} nodes={li_cmp['fermionic_alpha_orbitals'][1]['n_radial_nodes']} s-frac={li_cmp['fermionic_alpha_orbitals'][1]['even_parity_s_frac']:.3f}")
    for sym in ("He", "Li"):
        lv = b1c["living_vs_frozen_3D_atoms_smooth_branch"][sym]
        print(f"  3D Living vs Frozen ({sym}, u*=500): dE_L-F={lv['dE_living_minus_frozen_Ha']:+.3e} Ha, dU_liv={lv['dU_liv_net_Ha']:+.3e} Ha, K_min={lv['K_min']:.4f}, unmelted={lv['unmelted']}")
    wd = b1c["wilson_dirac_3D_audit"]
    print(f"  Wilson-Dirac: naive_zeros={wd['n_naive_zeros']}, wilson_zeros={wd['n_wilson_zeros']}, min_lift={wd['min_doubler_mass_lift']:.3f} (2r_W/a={wd['expected_2rW_over_a']:.3f}) | 6^3 pos_gs={wd['gap_targeted_3D_6cube']['E_pos_gs_Ha']:.4f} Ha, gap={wd['gap_targeted_3D_6cube']['dirac_spectral_gap_Ha']:.1f} Ha")

    # --- Independently Adjudicated Preregistered Gates (8/8) ---
    g_b1a_gauge = (
        gi["max_plaquette_curvature_abs_Wp_minus_1"] > 1.0
        and gi["maxwell_action_rel_gauge_defect"] < 1e-12
        and gi["covariant_hopping_rel_gauge_defect"] < 1e-12
        and gi["cl02_matrix_trace_specialization_err"] < 1e-13
        and gi["gauss_global_neutrality_err"] < 1e-12
    )
    g_b1a_elec = (
        1.8 <= b1a["fourier_symbol_refinement"]["convergence_order"] <= 2.2
        and 1.7 <= b1a["dirichlet_manufactured_source"]["phi_l2_order"] <= 2.3
        and max(r["gauss_res"] for r in b1a["dirichlet_manufactured_source"]["rows"]) < 1e-10
        and abs(gvu["gauged_power_law_slope"]) < 0.10
        and 1.85 <= gvu["ungauged_power_law_slope"] <= 2.15
    )
    g_b1b_nogo2 = (
        max(r["gauss_fil_err"] for r in ng["rows"]) < 1e-12
        and all(r["U_fil_le_ceiling"] for r in ng["rows"])
        and 1.85 <= ng["U_fil_power_law_slope"] <= 2.15
        and ng["rows"][-1]["ratio_U_fil_over_U_frozen"] < 0.25
    )
    g_b1b_dyn = (
        ds["thomson_loop_err"] < 1e-12
        and ds["final"]["gauss_res"] < 1e-10
        and ds["final"]["melted_fraction"] == 0.0
        and ds["final"]["K_min"] > 1.5
        and ds["final"]["U_live"] < ds["U_frozen"]
        and df["final"]["gauss_res"] < 1e-10
        and df["final"]["K_min"] < 0.05
        and df["final"]["U_live"] < df["U_frozen"] - 0.05
    )
    g_b1c_sic_and_conv = (
        b1c["H_self_interaction_check"]["abs_E_ee_H_Ha"] < 1e-12
        and all(
            b1c["lattice_coulomb_refinement_vs_lp095"][sym]["extrap_rel_err_vs_lp095_nr"] < 0.06
            and b1c["lattice_coulomb_refinement_vs_lp095"][sym]["rows"][-1]["rel_err_vs_lp095_nr"]
                < b1c["lattice_coulomb_refinement_vs_lp095"][sym]["rows"][0]["rel_err_vs_lp095_nr"]
            and all(r["res"] < 1e-4 for r in b1c["lattice_coulomb_refinement_vs_lp095"][sym]["rows"])
            for sym in ("H", "He", "Li")
        )
    )
    g_b1c_pauli_li = (
        li_cmp["fermion_minus_boson_Ha"] > 0.5
        and li_cmp["fermionic_alpha_orbitals"][0]["n_radial_nodes"] == 0
        and li_cmp["fermionic_alpha_orbitals"][1]["n_radial_nodes"] >= 1
        and li_cmp["fermionic_alpha_orbitals"][1]["mean_r_bohr"] > 2.5 * li_cmp["fermionic_alpha_orbitals"][0]["mean_r_bohr"]
        and li_cmp["fermionic_alpha_orbitals"][1]["even_parity_s_frac"] > 0.90
    )
    g_b1c_living_atoms = all(
        lv["unmelted"]
        and lv["dU_liv_net_Ha"] > 0.0
        and lv["dE_living_minus_frozen_Ha"] > 0.0
        and lv["res_frozen"] < 1e-4
        and lv["res_living"] < 1e-4
        and (lv["fd_grad_rel_err_frozen"] is None or lv["fd_grad_rel_err_frozen"] < 1e-6)
        and (lv["fd_grad_rel_err_living"] is None or lv["fd_grad_rel_err_living"] < 1e-6)
        for lv in b1c["living_vs_frozen_3D_atoms_smooth_branch"].values()
    )
    g_b1c_wilson_dirac = (
        wd["n_naive_zeros"] == 8
        and wd["n_wilson_zeros"] == 1
        and abs(wd["min_doubler_mass_lift"] - wd["expected_2rW_over_a"]) < 1e-12
        and wd["gap_targeted_3D_6cube"]["herm_err"] < 1e-10
        and wd["gap_targeted_3D_6cube"]["n_pos_states"] == 2 * (6 ** 3)
        and wd["gap_targeted_3D_6cube"]["n_neg_states"] == 2 * (6 ** 3)
        and wd["gap_targeted_3D_6cube"]["dirac_spectral_gap_Ha"] > 30000.0
    )

    checks = {
        "G01_b1a_local_u1_gauge_invariance_and_cl02_bond": g_b1a_gauge,
        "G02_b1a_coulomb_a0_persistence_vs_ungauged_a2_decay": g_b1a_elec,
        "G03_b1b_nogo_wall2_filament_a2_collapse_verified": g_b1b_nogo2,
        "G04_b1b_living_smooth_unmelted_vs_filament_melting_dynamics": g_b1b_dyn,
        "G05_b1c_3d_lattice_atoms_H_He_Li_sic_and_continuum_convergence": g_b1c_sic_and_conv,
        "G06_b1c_3d_lattice_Li_pauli_2s_node_vs_bosonic_collapse": g_b1c_pauli_li,
        "G07_b1c_3d_lattice_living_vs_frozen_smooth_branch_signs": g_b1c_living_atoms,
        "G08_b1c_3d_wilson_dirac_7_doubler_lift_and_gap_targeted_pos_branch": g_b1c_wilson_dirac,
    }

    elapsed = time.perf_counter() - t0
    out_data: Dict[str, Any] = {
        "experiment": "EXP-LP-097B1",
        "title": "3D Gauged U(1) Living Lattice -> Continuum Atoms (H, He, Li), No-Go Wall #2 & 3D Wilson-Dirac Audit",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean",
        "environment": {
            "git_head": git_head,
            "git_worktree_dirty": git_dirty,
            "script_relpath": "experiments/lattice_physics/exp_lp097b1_3d_gauged_living_lattice_atoms.py",
            "script_sha256": script_sha,
            "lean_mod97_sha256": mod97_sha,
            "workers": args.workers,
            "elapsed_seconds": elapsed,
        },
        "parts": {
            "b1a_gauge_and_electrostatics": b1a,
            "b1b_living_dielectric_and_nogo_wall2": b1b,
            "b1c_3d_lattice_atoms_and_wilson_dirac": b1c,
        },
        "checks": checks,
        "summary": {
            "checks_passed": sum(1 for v in checks.values() if v),
            "checks_total": len(checks),
            "all_passed": all(checks.values()),
            "elapsed_seconds": elapsed,
        },
    }

    fig_path = fig_dir / "fig104_exp_lp097b1_3d_gauged_living_lattice_atoms.png"
    make_figure(out_data, fig_path)
    fig_sha = hashlib.sha256(fig_path.read_bytes()).hexdigest()
    out_data["summary"]["figure_relpath"] = "experiments/lattice_physics/figures/fig104_exp_lp097b1_3d_gauged_living_lattice_atoms.png"
    out_data["summary"]["figure_sha256"] = fig_sha

    out_path = res_dir / "exp_lp097b1_results.json"
    out_path.write_text(json.dumps(out_data, indent=2) + "\n", encoding="utf-8")
    out_sha = hashlib.sha256(out_path.read_bytes()).hexdigest()

    print(f"\n=== EXP-LP-097B1 DONE in {elapsed:.2f}s | Gates: {out_data['summary']['checks_passed']}/{out_data['summary']['checks_total']} | all_passed={out_data['summary']['all_passed']} ===")
    for k, v in checks.items():
        print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    disp_out = out_path.relative_to(repo_root) if out_path.is_relative_to(repo_root) else out_path
    print(f"  Results: {disp_out} (sha256={out_sha[:16]})")
    if not out_data["summary"]["all_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
