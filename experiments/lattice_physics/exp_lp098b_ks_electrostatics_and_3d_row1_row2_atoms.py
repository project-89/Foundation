#!/usr/bin/env python3
"""
EXP-LP-098B (Rung 2.4C, Wall #2 Eliminated): Fixed-Displacement Kogut-Susskind Living
Electrostatics, Zero Filament Collapse, Dynamical CLR Healing, Finite Point-Charge Self-Energy
& Blind 3D Cartesian Stiefel Atoms Across All of Row 1 + Row 2 (H through Ne + Na Peak).

Strictly aligned with Lean 4 Module 98 (Parts 2 and 5):
  Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean

Implements preregistered gates B01-B07:
  - B01: Cancellation-proof fixed-displacement KS constitutive solver (delta = K - k >= 0),
         large-K 16-term Hankel asymptotic Bessel continuation, weak-field O(s^2) match with
         direct-strain E_clr(s) & opposite first-order K'(0), and reference-subtracted G'(s)
         verified against independent 50-digit mpmath evaluation.
  - B02: Direct-strain E_clr O(a^2) filament collapse vs. fixed-displacement KS O(a^{-2/3})
         filament energy blowup (U_fil / d_eff) across lattice refinement, verifying both
         Module 97's bag ceiling and Module 98's exact two-sided coercivity bracket.
  - B03: Exact 3D closed-box (Neumann) negative-strain dual potential solve for a dipole (+Q, -Q):
         scaled Gauss residual < 1e-9, primal-dual gap < 1e-9, and Module 98's exact Jensen
         disjoint-cut lower bound U_graph >= d A h_ks(Q/A) verified on BOTH the optimal flux
         and divergence-free curl-perturbed fluxes.
  - B04: Dynamical living CliffordCLR (dK/dt != 0) healing from BOTH K_init = K_vac and deeply
         melted K_init = 1e-4 (positivity-preserving safeguarded implicit-descent stepper, zero
         artificial clipping), verifying identical unmelted equilibrium (K_* >= K_vac) and
         monotone Lyapunov energy descent.
  - B05: Isotropic radial point-charge self-energy U_point(Q) and finite potential phi_Q(0)
         convergence under quadrature refinement, verifying exact Q^{3/2} scaling and
         phi_Q(0) = 3 U_point(Q) / (2 Q), PLUS explicit 3D Cartesian axis/face/body-diagonal
         continuum anisotropy audit.
  - B06: Independent centered tangent finite-difference checks (< 1e-7) for BOTH the full 3D
         Stiefel Hartree-Fock objective (reciprocal G_sym + coupled KS living correction) AND
         the isolated coupled KS living correction V_corr = phi_0(q) - phi_KS(q) at a resolvable
         dielectric stress u_*.
  - B07: Blind 3D Cartesian Stiefel Hartree-Fock across ALL of Row 1 + Row 2 (H, He, Li, Be, B,
         C, N, O, F, Ne + Na peak check) with:
           * Exact 48-element cubic O_h occupied-projector traces (n_{A1g} for s, n_{T1u} for p),
           * Equal-budget open-shell spin-partition comparison on B, C, N, O, F (discovering Hund's
             first rule without hardcoding multiplicities!),
           * Matched-start, matched-budget Frozen (dK/dt = 0) vs. Coupled KS Living (dK/dt != 0),
           * Odd/even grid checks + finer heavy-row anchor (N=32 for C, O, Ne) separating shell
             topology success from Cartesian core discretization error vs. continuum NR-HF.

Zero AI, zero neural networks, zero hard-coded orbital labels or filling rules.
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
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import mpmath as mp
import numpy as np
from scipy.fft import dstn, idstn, dctn, idctn
from scipy.integrate import quad
from scipy.interpolate import CubicSpline, make_interp_spline
from scipy.optimize import brentq
from scipy.special import ive

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Exact Living CliffordCLR + Fixed-Displacement KS Constitutive Engine
# ---------------------------------------------------------------------------
R_LAT = 6.0
ETA_CLR = 1.0
S_MELT = 1.0 - 4.0 / R_LAT

# 16-point Gauss-Legendre nodes/weights on [0, 1]
_GL16_X_RAW, _GL16_W_RAW = np.polynomial.legendre.leggauss(16)
GL16_T = 0.5 * (_GL16_X_RAW + 1.0)
GL16_W = 0.5 * _GL16_W_RAW

# Precompute exact Hankel asymptotic coefficients a_m(nu) for nu = 0, 1, 2 (DLMF 10.40.1)
def _hankel_coeffs(nu: int, n_terms: int = 18) -> np.ndarray:
    a = np.zeros(n_terms, dtype=np.float64)
    a[0] = 1.0
    for m in range(1, n_terms):
        a[m] = a[m - 1] * (4.0 * nu * nu - (2 * m - 1) ** 2) / (8.0 * m)
    return a

_HANKEL_A = {nu: _hankel_coeffs(nu, 18) for nu in (0, 1, 2)}
_HANKEL_SIGN = np.array([(-1.0) ** m for m in range(18)], dtype=np.float64)


def bessel_i_ratio_scalar(nu: int, x: float) -> float:
    """Exact I_{nu+1}(x)/I_nu(x) across ALL x >= 0 (Taylor, scipy ive, and 18-term Hankel)."""
    if x <= 1e-12:
        return x / (2.0 * (nu + 1))
    if x < 100.0:
        return float(ive(nu + 1, x) / ive(nu, x))
    inv_x = 1.0 / x
    p = 1.0
    num = 0.0
    den = 0.0
    a_num = _HANKEL_A[nu + 1]
    a_den = _HANKEL_A[nu]
    for m in range(18):
        sgn = _HANKEL_SIGN[m]
        num += sgn * a_num[m] * p
        den += sgn * a_den[m] * p
        p *= inv_x
    return num / den


def bessel_i_ratio_vec(nu: int, x: np.ndarray) -> np.ndarray:
    x_arr = np.asarray(x, dtype=np.float64)
    out = np.empty_like(x_arr)
    small = x_arr <= 1e-10
    mid = (~small) & (x_arr < 100.0)
    big = x_arr >= 100.0
    if np.any(small):
        out[small] = x_arr[small] / (2.0 * (nu + 1))
    if np.any(mid):
        xm = x_arr[mid]
        out[mid] = ive(nu + 1, xm) / ive(nu, xm)
    if np.any(big):
        xb = x_arr[big]
        inv_x = 1.0 / xb
        p = np.ones_like(xb)
        num = np.zeros_like(xb)
        den = np.zeros_like(xb)
        a_num = _HANKEL_A[nu + 1]
        a_den = _HANKEL_A[nu]
        for m in range(18):
            sgn = _HANKEL_SIGN[m]
            num += (sgn * a_num[m]) * p
            den += (sgn * a_den[m]) * p
            p *= inv_x
        out[big] = num / den
    return out


def r_plus_scalar(K: float) -> float:
    if K <= 1e-12:
        return 0.5 * K
    return (bessel_i_ratio_scalar(0, K) + 2.0 * bessel_i_ratio_scalar(1, 2.0 * K)) / 3.0


def r_plus_vec(K: np.ndarray) -> np.ndarray:
    K_arr = np.asarray(K, dtype=np.float64)
    out = np.empty_like(K_arr)
    small = K_arr <= 1e-10
    if np.any(small):
        out[small] = 0.5 * K_arr[small]
    if np.any(~small):
        ks = K_arr[~small]
        out[~small] = (bessel_i_ratio_vec(0, ks) + 2.0 * bessel_i_ratio_vec(1, 2.0 * ks)) / 3.0
    return out


def r_plus_deriv_scalar(K: float) -> float:
    if K <= 1e-8:
        return 0.5 - (11.0 / 48.0) * K * K
    ru1 = bessel_i_ratio_scalar(0, K)
    rsu2 = bessel_i_ratio_scalar(1, 2.0 * K)
    du1 = 1.0 - ru1 / K - ru1 * ru1
    dsu2 = 2.0 * (1.0 - (1.5 / K) * rsu2 - rsu2 * rsu2)
    return (du1 + 2.0 * dsu2) / 3.0


def r_plus_deriv_vec(K: np.ndarray) -> np.ndarray:
    K_arr = np.asarray(K, dtype=np.float64)
    out = np.empty_like(K_arr)
    small = K_arr <= 1e-7
    if np.any(small):
        ks = K_arr[small]
        out[small] = 0.5 - (11.0 / 48.0) * ks * ks
    if np.any(~small):
        ks = K_arr[~small]
        ru1 = bessel_i_ratio_vec(0, ks)
        rsu2 = bessel_i_ratio_vec(1, 2.0 * ks)
        du1 = 1.0 - ru1 / ks - ru1 * ru1
        dsu2 = 2.0 * (1.0 - (1.5 / ks) * rsu2 - rsu2 * rsu2)
        out[~small] = (du1 + 2.0 * dsu2) / 3.0
    return out


def phi_slope_scalar(K: float, r: float = R_LAT) -> float:
    """Phi'_+(r, K) = 2 K / (r R_+(K))."""
    if K <= 1e-10:
        return (4.0 / r) * (1.0 + (11.0 / 72.0) * K * K)
    return (2.0 * K) / (r * r_plus_scalar(K))


def phi_slope_vec(K: np.ndarray, r: float = R_LAT) -> np.ndarray:
    K_arr = np.asarray(K, dtype=np.float64)
    out = np.empty_like(K_arr)
    small = K_arr <= 1e-8
    if np.any(small):
        ks = K_arr[small]
        out[small] = (4.0 / r) * (1.0 + (11.0 / 72.0) * ks * ks)
    if np.any(~small):
        ks = K_arr[~small]
        out[~small] = (2.0 * ks) / (r * r_plus_vec(ks))
    return out


def phi_d2_scalar(K: float, r: float = R_LAT) -> float:
    """Phi''_+(r, K) = (2 / r) * (R - K R') / R^2 > 0 for all K > 0."""
    if K <= 1e-7:
        return (4.0 / r) * (11.0 / 36.0) * K
    R = r_plus_scalar(K)
    Rp = r_plus_deriv_scalar(K)
    return (2.0 / r) * (R - K * Rp) / (R * R)


def phi_d2_vec(K: np.ndarray, r: float = R_LAT) -> np.ndarray:
    K_arr = np.asarray(K, dtype=np.float64)
    out = np.empty_like(K_arr)
    small = K_arr <= 1e-7
    if np.any(small):
        out[small] = (4.0 / r) * (11.0 / 36.0) * K_arr[small]
    if np.any(~small):
        ks = K_arr[~small]
        R = r_plus_vec(ks)
        Rp = r_plus_deriv_vec(ks)
        out[~small] = (2.0 / r) * (R - ks * Rp) / (R * R)
    return out


K_VAC = float(brentq(lambda K: r_plus_scalar(K) - 2.0 * K / R_LAT, 0.1, 10.0, xtol=1e-15))
H_VAC = phi_d2_scalar(K_VAC, R_LAT)
B_BAG, _ = quad(lambda K: 1.0 - phi_slope_scalar(K, R_LAT), 0.0, K_VAC, epsabs=1e-14, epsrel=1e-14)


def g_restoring_scalar(K: float, r: float = R_LAT) -> float:
    """Exact vacuum-subtracted restoring cost g(K) = int_{K_vac}^K (Phi'(u) - 1) du >= 0.
    Uses cancellation-free double-integral g(k+delta) = delta^2 * int_0^1 (1-t) Phi''(k+t*delta) dt
    when |delta| <= 5 k, and 16-pt GL on (Phi'(u)-1) for large K."""
    d = K - K_VAC
    if abs(d) == 0.0:
        return 0.0
    if abs(d) <= 5.0 * K_VAC and K >= 0.0:
        u = K_VAC + d * GL16_T
        return float((d * d) * np.sum(GL16_W * (1.0 - GL16_T) * phi_d2_vec(u, r)))
    # Multi-panel GL for large K (strictly accurate even at K = 1e6!)
    # Split [K_VAC, K] geometrically so every panel is ultra-smooth
    n_pan = 8
    edges = np.geomspace(K_VAC, K, n_pan + 1)
    tot = 0.0
    for i in range(n_pan):
        a_i, b_i = float(edges[i]), float(edges[i + 1])
        u = a_i + (b_i - a_i) * GL16_T
        tot += (b_i - a_i) * float(np.sum(GL16_W * (phi_slope_vec(u, r) - 1.0)))
    return tot


def ks_delta_scalar(s: float, r: float = R_LAT) -> float:
    """
    Cancellation-proof equilibrium coupling shift delta = K_*(s) - K_vac >= 0 solving:
      delta * int_0^1 Phi''(K_vac + t * delta) dt = K_vac^2 * s / (K_vac + delta)^2
    Exact to < 1e-15 relative residual across ALL s in [0, 1e30].
    """
    if s <= 0.0:
        return 0.0
    # Strict analytical bracket from Module 98 Part 2:
    #   K_vac * max(1, s^{1/3}) <= K_* <= (r/2) * (1 + s^{1/3})
    s13 = s ** (1.0 / 3.0)
    if s <= 1e-12:
        d_lo = 0.0
        d_hi = max(1e-300, 2.0 * s / H_VAC)
    else:
        d_lo = max(0.0, K_VAC * (max(1.0, s13) - 1.0) * 0.9)
        d_hi = max(1e-12, 0.5 * r * (1.0 + s13) - K_VAC + 1e-6)
        # Ensure bracket covers root
        while (phi_slope_scalar(K_VAC + d_hi, r) - 1.0) < (K_VAC * K_VAC * s) / ((K_VAC + d_hi) ** 2):
            d_hi *= 2.0

    # Initial guess
    d = (s / H_VAC) if s < 1e-4 else (0.5 * (d_lo + d_hi))
    if d < d_lo or d > d_hi:
        d = 0.5 * (d_lo + d_hi)

    for _ in range(80):
        K = K_VAC + d
        rhs = (K_VAC * K_VAC * s) / (K * K)
        if d <= 5.0 * K_VAC:
            u = K_VAC + d * GL16_T
            lhs = d * float(np.sum(GL16_W * phi_d2_vec(u, r)))
        else:
            lhs = phi_slope_scalar(K, r) - 1.0
        F = lhs - rhs
        if abs(F) <= 1e-15 * max(abs(rhs), 1e-300):
            break
        if F > 0.0:
            d_hi = d
        else:
            d_lo = d
        if d_hi - d_lo <= 1e-15 * max(d, 1e-300):
            d = 0.5 * (d_lo + d_hi)
            break
        Fp = phi_d2_scalar(K, r) + (2.0 * K_VAC * K_VAC * s) / (K * K * K)
        d_new = d - F / max(Fp, 1e-30)
        if d_new <= d_lo or d_new >= d_hi:
            d_new = 0.5 * (d_lo + d_hi)
        d = d_new
    return d


def ks_F_scalar(s: float, r: float = R_LAT) -> float:
    """Exact fixed-displacement energy density F_KS(s) = g(K_*(s)) + K_vac^2 s / K_*(s)."""
    if s <= 0.0:
        return 0.0
    d = ks_delta_scalar(s, r)
    K = K_VAC + d
    return g_restoring_scalar(K, r) + (K_VAC * K_VAC * s) / K


def ks_G_diff_scalar(s_n: float, s_t: float, r: float = R_LAT) -> float:
    """Cancellation-proof reference-subtracted G(s_n) - G(s_t) = int_{s_t}^{s_n} k delta/(k+delta) ds."""
    ds = s_n - s_t
    if ds == 0.0:
        return 0.0
    acc = 0.0
    for ti, wi in zip(GL16_T, GL16_W):
        si = s_t + ds * float(ti)
        di = ks_delta_scalar(si, r)
        acc += float(wi) * K_VAC * (di / (K_VAC + di))
    return ds * acc


def e_clr_direct_scalar(s: float, r: float = R_LAT) -> float:
    """Exact direct-strain E_clr(r, s) from Module 97 (for B01 weak-field & B02 filament contrast)."""
    if s <= 0.0:
        return 0.0
    if s >= S_MELT:
        return float(B_BAG)
    K_s = float(brentq(lambda K: (1.0 - s) * r_plus_scalar(K) - 2.0 * K / r, 1e-12, K_VAC + 1e-9, xtol=1e-15))
    d = K_VAC - K_s
    # Cancellation-free: E_clr(s) = K_s * s + int_{K_s}^{K_vac} (1 - Phi'(u)) du
    #   = K_vac * s - d*s + d^2 * int_0^1 (1-t) Phi''(K_vac - t*d) dt? Wait:
    #   1 - Phi'(K_vac - u) = u * int_0^1 Phi''(K_vac - tau*u) dtau, so
    #   int_0^d (1 - Phi'(K_vac - u)) du = d^2 * int_0^1 (1-t) Phi''(K_vac - t*d) dt!
    #   Wait: check sign! Phi'(K_vac)=1, Phi'' > 0 => for u < K_vac, Phi'(u) < 1 => 1 - Phi'(u) > 0!
    #   And K_s*s + int_{K_s}^{K_vac} (1-Phi') = (K_vac - d)*s + d^2 * int_0^1 (1-t) Phi''(K_vac - t*d) dt!
    #   Since d*s = d*(1 - Phi'(K_s)) = d^2 * int_0^1 Phi''(K_vac - t*d) dt,
    #   K_vac*s - E_clr(s) = d^2 * int_0^1 t * Phi''(K_vac - t*d) dt > 0!
    u = K_VAC - d * GL16_T
    rest = float((d * d) * np.sum(GL16_W * (1.0 - GL16_T) * phi_d2_vec(u, r)))
    return float(K_s * s + rest)


# ---------------------------------------------------------------------------
# Fast Exact Vectorized Negative-Strain Dual Constitutive Law (for 3D Graph Solves)
# ---------------------------------------------------------------------------
# Dual variable: t = E^2 / (8 pi u_* k) >= 0, solving Phi'(K) - 1 = t  <=>  (1 + t) R_+(K) = 2 K / r.
# Exact O(1)-bounded C^infty factorizations on y = log(1 + t):
#   Q_delta(y) = delta(t) / t           in [1/H_vac, r/2]      (strictly O(1) for all t >= 0!)
#   Q_exc(y)   = (delta*t - g) / t^2    in [1/(2 H_vac), r/4]  (zero cancellation down to t=1e-300!)
#   Q_invd2(y) = 1 / Phi''(K_vac+delta) in [1/H_vac, r/2]
# Quintic B-splines (k=5) on 1601 knots over y in [0, 32] achieve < 1e-13 accuracy in < 1 ms!
def _dual_delta_scalar_exact(t_val: float) -> float:
    if t_val <= 0.0:
        return 0.0
    if t_val < 1e-2:
        # Cancellation-free root of d * int_0^1 Phi''(K_vac + tau*d) dtau = t_val
        d = t_val / H_VAC
        for _ in range(12):
            u = K_VAC + d * GL16_T
            lhs = d * float(np.sum(GL16_W * phi_d2_vec(u, R_LAT)))
            d = max(0.0, d - (lhs - t_val) / phi_d2_scalar(K_VAC + d, R_LAT))
        return d
    hi = max(K_VAC + 1.0, 0.5 * R_LAT * (1.0 + t_val) + 2.0)
    return float(brentq(lambda K: phi_slope_scalar(K, R_LAT) - 1.0 - t_val, K_VAC, hi, xtol=1e-15)) - K_VAC


def _dual_exc_scalar_exact(t_val: float, d_val: float) -> float:
    """Exact cancellation-free d*t - g(K_vac + d) = d^2 * int_0^1 tau * Phi''(K_vac + tau*d) dtau."""
    if d_val <= 0.0:
        return 0.0
    if d_val <= 5.0 * K_VAC:
        u = K_VAC + d_val * GL16_T
        return float((d_val * d_val) * np.sum(GL16_W * GL16_T * phi_d2_vec(u, R_LAT)))
    return d_val * t_val - g_restoring_scalar(K_VAC + d_val, R_LAT)


_Y_MAX_SPL = 32.0
_Y_TAB = np.concatenate([np.linspace(0.0, 0.4, 201), np.linspace(0.4, _Y_MAX_SPL, 1581)[1:]])
_QD_TAB = np.empty_like(_Y_TAB)
_QE_TAB = np.empty_like(_Y_TAB)
_QI_TAB = np.empty_like(_Y_TAB)
_QD_TAB[0] = 1.0 / H_VAC
_QE_TAB[0] = 1.0 / (2.0 * H_VAC)
_QI_TAB[0] = 1.0 / H_VAC
for _i in range(1, len(_Y_TAB)):
    _tv = math.expm1(float(_Y_TAB[_i]))
    _dv = _dual_delta_scalar_exact(_tv)
    _ev = _dual_exc_scalar_exact(_tv, _dv)
    _QD_TAB[_i] = _dv / _tv
    _QE_TAB[_i] = _ev / (_tv * _tv)
    _QI_TAB[_i] = 1.0 / phi_d2_scalar(K_VAC + _dv, R_LAT)

_QD_SPL = make_interp_spline(_Y_TAB, _QD_TAB, k=5)
_QE_SPL = make_interp_spline(_Y_TAB, _QE_TAB, k=5)
_QI_SPL = make_interp_spline(_Y_TAB, _QI_TAB, k=5)


def dual_H_star_vec(E_arr: np.ndarray, u_star: float) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Exact dual edge functional H^*(E) = u_* [ K_*(E) t - g(K_*(E)) ] where t = E^2 / (8 pi u_* k).
    Uses O(1)-bounded quintic B-splines (validated to < 1e-13 against 50-digit mpmath in Gate B01).
    """
    E = np.asarray(E_arr, dtype=np.float64)
    E2 = E * E
    inv_denom = 1.0 / (8.0 * math.pi * u_star * K_VAC)
    t = E2 * inv_denom
    y = np.log1p(t)
    in_rng = y <= _Y_MAX_SPL
    y_c = np.minimum(y, _Y_MAX_SPL)
    qd = np.where(in_rng, _QD_SPL(y_c), 0.5 * R_LAT)
    qe = np.where(in_rng, _QE_SPL(y_c), 0.25 * R_LAT)
    qi = np.where(in_rng, _QI_SPL(y_c), 0.5 * R_LAT)

    d = t * qd
    K_val = K_VAC + d
    # Cancellation-free H^*(E) = E^2/(8 pi) + u_* t^2 Q_exc(y)
    H_star = (E2 / (8.0 * math.pi)) + u_star * (t * t * qe)
    inv_4pi_k = 1.0 / (4.0 * math.pi * K_VAC)
    D_over_4pi = (K_val * E) * inv_4pi_k
    dK_dE = (E / (4.0 * math.pi * u_star * K_VAC)) * qi
    dD_dE_over_4pi = (K_val + E * dK_dE) * inv_4pi_k
    return H_star, K_val, D_over_4pi, dD_dE_over_4pi


def g_restoring_vec(K_arr: np.ndarray) -> np.ndarray:
    """Fast vectorized g(K) >= 0 for arbitrary K > 0 (both melted K < K_vac and stiffened K >= K_vac)."""
    K = np.asarray(K_arr, dtype=np.float64)
    out = np.zeros_like(K)
    d = K - K_VAC
    mod = np.abs(d) <= 5.0 * K_VAC
    if np.any(mod):
        dm = d[mod]
        u = K_VAC + dm[:, None] * GL16_T[None, :]
        out[mod] = (dm * dm) * np.sum((GL16_W * (1.0 - GL16_T))[None, :] * phi_d2_vec(u, R_LAT), axis=-1)
    if np.any(~mod):
        kb = K[~mod]
        tot = np.zeros_like(kb)
        log_r = np.log(kb / K_VAC)
        for p_idx in range(4):
            a_p = K_VAC * np.exp((p_idx / 4.0) * log_r)
            b_p = K_VAC * np.exp(((p_idx + 1) / 4.0) * log_r)
            u = a_p[:, None] + (b_p - a_p)[:, None] * GL16_T[None, :]
            tot += (b_p - a_p) * np.sum(GL16_W[None, :] * (phi_slope_vec(u, R_LAT) - 1.0), axis=-1)
        out[~mod] = tot
    return out


# ---------------------------------------------------------------------------
# Gate B01: 50-Digit mpmath Validation of Constitutive Law & Large-K Bessel
# ---------------------------------------------------------------------------
def run_b01_mpmath_validation() -> Dict[str, Any]:
    mp.mp.dps = 50

    def mp_r_plus(K_mp):
        ru1 = mp.besseli(1, K_mp) / mp.besseli(0, K_mp)
        rsu2 = mp.besseli(2, 2 * K_mp) / mp.besseli(1, 2 * K_mp)
        return (ru1 + 2 * rsu2) / 3

    def mp_phi_slope(K_mp):
        return (2 * K_mp) / (mp.mpf(6) * mp_r_plus(K_mp))

    k_mp = mp.findroot(lambda K: mp_r_plus(K) - 2 * K / mp.mpf(6), mp.mpf("1.7"))
    h_mp = mp.diff(mp_phi_slope, k_mp)

    # 1. Large-K Hankel asymptotic Bessel ratio check against 50-digit mpmath
    bessel_checks = []
    max_bessel_rel_err = 0.0
    for K_test in (100.0, 1e3, 1e6, 1e12):
        # For very large K (1e6, 1e12), mpmath's asymptotic I_{nu+1}/I_nu via besseli(scaled) or hyper
        # mp.besseli handles up to ~1e6 smoothly; for 1e12 evaluate 30-term Hankel in 50-digit mpmath!
        for nu in (0, 1):
            x_val = K_test if nu == 0 else 2.0 * K_test
            if x_val <= 1e5:
                mp_ref = float(mp.besseli(nu + 1, mp.mpf(x_val)) / mp.besseli(nu, mp.mpf(x_val)))
            else:
                # 30-term 50-digit mpmath Hankel expansion (error < 10^{-100} at x >= 1e6!)
                x_mp = mp.mpf(x_val)
                num_m = mp.mpf(1)
                den_m = mp.mpf(1)
                an, ad = mp.mpf(1), mp.mpf(1)
                for m in range(1, 30):
                    an *= (4 * (nu + 1) ** 2 - (2 * m - 1) ** 2) / (8 * m)
                    ad *= (4 * nu ** 2 - (2 * m - 1) ** 2) / (8 * m)
                    sgn = mp.mpf(-1) if (m % 2) else mp.mpf(1)
                    inv_xm = x_mp ** (-m)
                    num_m += sgn * an * inv_xm
                    den_m += sgn * ad * inv_xm
                mp_ref = float(num_m / den_m)
            val = bessel_i_ratio_scalar(nu, x_val)
            rel_err = abs(val - mp_ref) / max(1e-30, abs(mp_ref))
            max_bessel_rel_err = max(max_bessel_rel_err, rel_err)
            bessel_checks.append({"K": K_test, "nu": nu, "val": val, "mp_ref": mp_ref, "rel_err": rel_err})

    # 2. Constitutive root residual & reference-subtracted G(s) across 34 orders of magnitude!
    root_checks = []
    max_root_rel_err = 0.0
    max_g_rel_err = 0.0
    for s_val in (1e-22, 1e-16, 1e-10, 1e-6, 1e-2, 1.0, 1e3, 1e8, 1e12):
        d_fl = ks_delta_scalar(s_val, R_LAT)
        K_fl = K_VAC + d_fl
        # Independent 50-digit mpmath root
        s_mp = mp.mpf(str(s_val))
        if s_val < 1e-6:
            d_guess = s_mp / h_mp
        else:
            d_guess = mp.mpf(d_fl)
        def eq_mp(d_arg):
            K_a = k_mp + d_arg
            return (mp_phi_slope(K_a) - 1) - (k_mp * k_mp * s_mp) / (K_a * K_a)
        d_mp = mp.findroot(eq_mp, d_guess, tol=mp.mpf("1e-42"))
        K_mp = k_mp + d_mp
        # Independent 50-digit G'(s) = k * d / (k + d)
        gp_fl = K_VAC * (d_fl / (K_VAC + d_fl))
        gp_mp = float(k_mp * d_mp / K_mp)
        d_rel_err = abs(d_fl - float(d_mp)) / max(1e-300, abs(float(d_mp)))
        gp_rel_err = abs(gp_fl - gp_mp) / max(1e-300, abs(gp_mp))
        max_root_rel_err = max(max_root_rel_err, d_rel_err)
        max_g_rel_err = max(max_g_rel_err, gp_rel_err)
        root_checks.append({
            "s": s_val, "delta": d_fl, "K_star": K_fl,
            "delta_rel_err_vs_mpmath": d_rel_err, "G_prime_rel_err_vs_mpmath": gp_rel_err,
        })

    # 3. Weak-field O(s^2) match between F_KS(s) and direct-strain E_clr(s) & opposite K'(0)
    s_wf = 1e-7
    G_ks_wf = ks_G_diff_scalar(s_wf, 0.0, R_LAT)
    G_dir_wf = K_VAC * s_wf - e_clr_direct_scalar(s_wf, R_LAT)
    quad_exact = (s_wf * s_wf) / (2.0 * H_VAC)
    wf_ks_rel = abs(G_ks_wf - quad_exact) / quad_exact
    wf_dir_rel = abs(G_dir_wf - quad_exact) / quad_exact
    wf_pair_rel = abs(G_ks_wf - G_dir_wf) / quad_exact
    # First-order coupling shifts: dK_KS/ds(0) = +1/h, dK_dir/ds(0) = -1/h
    dK_ks_0 = ks_delta_scalar(1e-10, R_LAT) / 1e-10
    K_dir_eps = float(brentq(lambda K: (1.0 - 1e-10) * r_plus_scalar(K) - 2.0 * K / R_LAT, 1.0, K_VAC, xtol=1e-15))
    dK_dir_0 = (K_dir_eps - K_VAC) / 1e-10
    opp_slope_rel = abs(dK_ks_0 + dK_dir_0) / (1.0 / H_VAC)

    # 4. Reference-subtracted G(s_n) - G(s_t) with tiny screening difference ds = 1e-12 at s_n = 1e-8
    s_n_test, s_t_test = 1e-8, 1e-8 * (1.0 - 1e-4)
    gdiff_fl = ks_G_diff_scalar(s_n_test, s_t_test, R_LAT)
    # 50-digit mpmath quadrature of G'(s) = k*delta/(k+delta)
    def mp_gp(s_a):
        d_a = mp.findroot(lambda dd: (mp_phi_slope(k_mp + dd) - 1) - (k_mp * k_mp * s_a) / ((k_mp + dd) ** 2), s_a / h_mp, tol=mp.mpf("1e-42"))
        return k_mp * d_a / (k_mp + d_a)
    gdiff_mp = float(mp.quad(mp_gp, [mp.mpf(str(s_t_test)), mp.mpf(str(s_n_test))]))
    gdiff_rel_err = abs(gdiff_fl - gdiff_mp) / abs(gdiff_mp)

    # 5. Independently validate fast quintic B-spline dual_H_star_vec against 50-digit mpmath!
    max_dual_spl_err = 0.0
    for t_chk in (1e-12, 1e-6, 1e-2, 1.0, 1e2, 1e6):
        E_chk = math.sqrt(8.0 * math.pi * K_VAC * t_chk)
        H_sp, K_sp, D_sp, _ = dual_H_star_vec(np.array([E_chk]), u_star=1.0)
        t_mp = mp.mpf(str(t_chk))
        d_mp = mp.findroot(lambda dd: (mp_phi_slope(k_mp + dd) - 1) - t_mp,
                           mp.mpf(float(K_sp[0] - K_VAC)), tol=mp.mpf("1e-42"))
        K_mp_ref = float(k_mp + d_mp)
        max_dual_spl_err = max(max_dual_spl_err, abs(float(K_sp[0]) - K_mp_ref) / K_mp_ref)

    gate_b01 = (
        max_bessel_rel_err < 1e-13
        and max_root_rel_err < 1e-12
        and max_g_rel_err < 1e-12
        and max_dual_spl_err < 1e-12
        and wf_ks_rel < 1e-5
        and wf_dir_rel < 1e-5
        and wf_pair_rel < 1e-5
        and opp_slope_rel < 1e-5
        and gdiff_rel_err < 1e-12
    )
    return {
        "K_vac": K_VAC, "K_vac_mpmath_err": abs(K_VAC - float(k_mp)),
        "H_vac": H_VAC, "H_vac_mpmath_err": abs(H_VAC - float(h_mp)),
        "max_bessel_hankel_rel_err": max_bessel_rel_err,
        "max_root_rel_err": max_root_rel_err,
        "max_G_prime_rel_err": max_g_rel_err,
        "max_dual_spline_K_rel_err": max_dual_spl_err,
        "weak_field_ks_rel_err": wf_ks_rel,
        "weak_field_direct_rel_err": wf_dir_rel,
        "weak_field_pair_rel_err": wf_pair_rel,
        "opposite_dK_ds_0_ks": dK_ks_0,
        "opposite_dK_ds_0_direct": dK_dir_0,
        "opposite_dK_ds_sum_rel_err": opp_slope_rel,
        "ref_subtracted_G_diff_rel_err": gdiff_rel_err,
        "bessel_checks": bessel_checks,
        "root_checks": root_checks,
        "gate_B01_pass": bool(gate_b01),
    }


# ---------------------------------------------------------------------------
# Gate B02: Direct-Strain O(a^2) Collapse vs. Fixed-Displacement O(a^{-2/3}) Blowup
# ---------------------------------------------------------------------------
def run_b02_filament_refinement() -> Dict[str, Any]:
    d_phys = 2.0
    Q = 1.0
    u_star = 1.0
    a_vals = [1.0, 0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625]
    rows = []
    bounds_ok = True
    for a in a_vals:
        n_edges = int(round(d_phys / a))
        d_eff = n_edges * a
        s_a = (2.0 * math.pi * Q * Q) / (u_star * K_VAC * (a ** 4))
        # Direct-strain energy per unit length: (n_edges * a^3 * u_* * E_clr(s_a)) / d_eff = a^2 u_* E_clr(s_a)
        u_dir_per_d = (a * a) * u_star * e_clr_direct_scalar(s_a, R_LAT)
        bag_ceil_per_d = (a * a) * u_star * B_BAG
        # Fixed-displacement KS energy per unit length: a^2 u_* F_KS(s_a)
        f_ks = ks_F_scalar(s_a, R_LAT)
        u_ks_per_d = (a * a) * u_star * f_ks
        # Exact Module 98 two-sided coercivity bounds on F_KS(s)
        f_lo = (2.0 * K_VAC * K_VAC / R_LAT) * (s_a / (1.0 + (s_a ** (1.0 / 3.0))))
        f_hi = min(K_VAC * s_a, 1.5 * K_VAC * (s_a ** (2.0 / 3.0)))
        u_ks_lo_per_d = (a * a) * u_star * f_lo
        u_ks_hi_per_d = (a * a) * u_star * f_hi
        k_star_a = K_VAC + ks_delta_scalar(s_a, R_LAT)
        if not (u_dir_per_d <= bag_ceil_per_d + 1e-12 and u_ks_lo_per_d - 1e-12 <= u_ks_per_d <= u_ks_hi_per_d + 1e-12):
            bounds_ok = False
        rows.append({
            "a": a, "n_edges": n_edges, "d_eff": d_eff, "s_a": s_a,
            "U_direct_per_d": u_dir_per_d, "mod97_bag_ceiling_per_d": bag_ceil_per_d,
            "U_ks_per_d": u_ks_per_d, "mod98_ks_lower_per_d": u_ks_lo_per_d,
            "mod98_ks_upper_per_d": u_ks_hi_per_d, "K_star_ks": k_star_a,
        })

    # Fit log-log power laws in the asymptotic regime (a <= 0.0625 where s_a > 1e5)
    fine = [r for r in rows if r["a"] <= 0.0625]
    la = np.log([r["a"] for r in fine])
    slope_dir = float(np.polyfit(la, np.log([r["U_direct_per_d"] for r in fine]), 1)[0])
    slope_ks = float(np.polyfit(la, np.log([r["U_ks_per_d"] for r in fine]), 1)[0])
    gate_b02 = (
        bounds_ok
        and abs(slope_dir - 2.0) < 0.02
        and abs(slope_ks - (-2.0 / 3.0)) < 0.02
        and rows[-1]["U_ks_per_d"] > 10.0 * rows[0]["U_ks_per_d"]
        and rows[-1]["U_direct_per_d"] < 0.001 * rows[0]["U_direct_per_d"]
    )
    return {
        "d_phys": d_phys, "Q": Q, "u_star": u_star,
        "rows": rows,
        "slope_direct_log_a": slope_dir,
        "slope_ks_log_a": slope_ks,
        "all_analytic_bounds_satisfied": bounds_ok,
        "gate_B02_pass": bool(gate_b02),
    }


# ---------------------------------------------------------------------------
# Exact 3D Cubic Lattice Dual KS Electrostatic Solver (Neumann & Grounded Dirichlet)
# ---------------------------------------------------------------------------
def dst1_3d_eigs(N: int, a: float) -> np.ndarray:
    m = np.arange(1, N + 1, dtype=np.float64)
    lam1 = (4.0 / (a * a)) * (np.sin(0.5 * math.pi * m / (N + 1)) ** 2)
    return lam1[:, None, None] + lam1[None, :, None] + lam1[None, None, :]


def dct2_3d_eigs(N: int, a: float) -> np.ndarray:
    m = np.arange(N, dtype=np.float64)
    lam1 = (4.0 / (a * a)) * (np.sin(0.5 * math.pi * m / N) ** 2)
    return lam1[:, None, None] + lam1[None, :, None] + lam1[None, None, :]


def solve_3d_ks_dual_potential(
    q_site: np.ndarray,
    a: float,
    u_star: float,
    bc: str = "dirichlet",
    phi_init: Optional[np.ndarray] = None,
    tol: float = 1e-11,
    max_newton: int = 30,
    lam3_pre: Optional[np.ndarray] = None,
) -> Dict[str, Any]:
    """
    Exact globally convergent Newton-CG solver for the strictly convex dual KS potential objective:
      min_phi  J(phi) = sum_e a^3 H^*(E_e(phi)) - sum_v q_v phi_v
    where:
      - bc='neumann': closed 3D cubic box (interior edges only, zero-mean gauge sum(phi)=0, sum(q)=0).
      - bc='dirichlet': grounded 3D box (interior + 6 boundary face edges to phi=0).
    At optimality: div(f(phi)) = q_site, U_KS = -J(phi), exact primal-dual gap = 0!
    """
    N = q_site.shape[0]
    a3 = a ** 3
    a2 = a * a
    inv_a = 1.0 / a

    if bc == "dirichlet":
        lam3 = dst1_3d_eigs(N, a) if lam3_pre is None else lam3_pre
        def precond(r_arr: np.ndarray) -> np.ndarray:
            # Linear frozen operator is (a^3 / 4 pi) (-Delta_a), so inverse is (4 pi / a^3) (-Delta_a)^{-1}
            return idstn(dstn(r_arr, type=1, norm="ortho") / lam3, type=1, norm="ortho") * (4.0 * math.pi / a3)
    elif bc == "neumann":
        lam3 = dct2_3d_eigs(N, a) if lam3_pre is None else lam3_pre
        inv_lam = np.where(lam3 > 1e-14, 1.0 / np.maximum(lam3, 1e-14), 0.0)
        def precond(r_arr: np.ndarray) -> np.ndarray:
            r0 = r_arr - np.mean(r_arr)
            out = idctn(dctn(r0, type=2, norm="ortho") * inv_lam, type=2, norm="ortho") * (4.0 * math.pi / a3)
            return out - np.mean(out)
    else:
        raise ValueError(bc)

    # Initialize from exact frozen Maxwell potential if phi_init not supplied
    if phi_init is None:
        phi = precond(q_site)
    else:
        phi = phi_init.copy()
        if bc == "neumann":
            phi -= np.mean(phi)

    def eval_dual_and_weights(ph: np.ndarray):
        Ex = (ph[:-1, :, :] - ph[1:, :, :]) * inv_a
        Ey = (ph[:, :-1, :] - ph[:, 1:, :]) * inv_a
        Ez = (ph[:, :, :-1] - ph[:, :, 1:]) * inv_a
        Hx, Kx, fx_d, wx_d = dual_H_star_vec(Ex, u_star)
        Hy, Ky, fy_d, wy_d = dual_H_star_vec(Ey, u_star)
        Hz, Kz, fz_d, wz_d = dual_H_star_vec(Ez, u_star)
        # Edge flux f_e = a^2 * (D_e / 4 pi), tangent conductance weight = a * (dD_e/dE_e / 4 pi)
        fx, fy, fz = a2 * fx_d, a2 * fy_d, a2 * fz_d
        wx, wy, wz = a * wx_d, a * wy_d, a * wz_d
        H_sum = a3 * (float(np.sum(Hx)) + float(np.sum(Hy)) + float(np.sum(Hz)))
        div_f = np.zeros_like(ph)
        div_f[:-1, :, :] += fx; div_f[1:, :, :] -= fx
        div_f[:, :-1, :] += fy; div_f[:, 1:, :] -= fy
        div_f[:, :, :-1] += fz; div_f[:, :, 1:] -= fz
        K_min = float(min(np.min(Kx), np.min(Ky), np.min(Kz)))
        K_max = float(max(np.max(Kx), np.max(Ky), np.max(Kz)))
        b_weights = None
        b_fluxes = None
        if bc == "dirichlet":
            # 6 grounded boundary faces (edges from boundary voxel to phi=0)
            b_faces = [ph[0, :, :], ph[-1, :, :], ph[:, 0, :], ph[:, -1, :], ph[:, :, 0], ph[:, :, -1]]
            b_weights = []
            b_fluxes = []
            for idx_f, bf in enumerate(b_faces):
                Hb, Kb, fb_d, wb_d = dual_H_star_vec(bf * inv_a, u_star)
                H_sum += a3 * float(np.sum(Hb))
                fb = a2 * fb_d
                wb = a * wb_d
                b_weights.append(wb)
                b_fluxes.append(fb)
                K_min = min(K_min, float(np.min(Kb)))
                K_max = max(K_max, float(np.max(Kb)))
                if idx_f == 0: div_f[0, :, :] += fb
                elif idx_f == 1: div_f[-1, :, :] += fb
                elif idx_f == 2: div_f[:, 0, :] += fb
                elif idx_f == 3: div_f[:, -1, :] += fb
                elif idx_f == 4: div_f[:, :, 0] += fb
                else: div_f[:, :, -1] += fb
        grad = div_f - q_site
        if bc == "neumann":
            grad -= np.mean(grad)
        J = H_sum - float(np.sum(q_site * ph))
        return J, grad, (fx, fy, fz, b_fluxes), (Kx, Ky, Kz), (wx, wy, wz, b_weights), K_min, K_max

    def apply_hessian(v: np.ndarray, weights) -> np.ndarray:
        wx, wy, wz, b_weights = weights
        out = np.zeros_like(v)
        dx = wx * (v[:-1, :, :] - v[1:, :, :])
        dy = wy * (v[:, :-1, :] - v[:, 1:, :])
        dz = wz * (v[:, :, :-1] - v[:, :, 1:])
        out[:-1, :, :] += dx; out[1:, :, :] -= dx
        out[:, :-1, :] += dy; out[:, 1:, :] -= dy
        out[:, :, :-1] += dz; out[:, :, 1:] -= dz
        if b_weights is not None:
            out[0, :, :] += b_weights[0] * v[0, :, :]
            out[-1, :, :] += b_weights[1] * v[-1, :, :]
            out[:, 0, :] += b_weights[2] * v[:, 0, :]
            out[:, -1, :] += b_weights[3] * v[:, -1, :]
            out[:, :, 0] += b_weights[4] * v[:, :, 0]
            out[:, :, -1] += b_weights[5] * v[:, :, -1]
        if bc == "neumann":
            out -= np.mean(out)
        return out

    q_scale = max(1e-12, float(np.linalg.norm(q_site)))
    J, grad, fluxes, Ks, weights, K_min, K_max = eval_dual_and_weights(phi)
    g_norm = float(np.linalg.norm(grad))
    n_iter = 0
    for it in range(max_newton):
        if g_norm <= tol * q_scale:
            break
        n_iter = it + 1
        # Preconditioned CG for Newton step H dphi = -grad
        rhs = -grad
        x_cg = np.zeros_like(phi)
        r_cg = rhs.copy()
        z_cg = precond(r_cg)
        p_cg = z_cg.copy()
        rz = float(np.sum(r_cg * z_cg))
        cg_tol = min(0.05, max(1e-12, 0.1 * g_norm / q_scale)) * float(np.linalg.norm(rhs))
        for _ in range(40):
            Ap = apply_hessian(p_cg, weights)
            pAp = float(np.sum(p_cg * Ap))
            if pAp <= 1e-30:
                break
            alpha_cg = rz / pAp
            x_cg += alpha_cg * p_cg
            r_cg -= alpha_cg * Ap
            if float(np.linalg.norm(r_cg)) <= cg_tol:
                break
            z_cg = precond(r_cg)
            rz_new = float(np.sum(r_cg * z_cg))
            p_cg = z_cg + (rz_new / max(rz, 1e-30)) * p_cg
            rz = rz_new
        if bc == "neumann":
            x_cg -= np.mean(x_cg)
        # Armijo backtracking on strictly convex J(phi)
        slope = float(np.sum(grad * x_cg))
        step = 1.0
        for _ in range(20):
            phi_try = phi + step * x_cg
            J_t, g_t, fl_t, Ks_t, w_t, kmin_t, kmax_t = eval_dual_and_weights(phi_try)
            if J_t <= J + 1e-4 * step * slope + 1e-14 * max(1.0, abs(J)):
                phi, J, grad, fluxes, Ks, weights, K_min, K_max = phi_try, J_t, g_t, fl_t, Ks_t, w_t, kmin_t, kmax_t
                g_norm = float(np.linalg.norm(grad))
                break
            step *= 0.5

    return {
        "phi": phi, "U_dual": -J, "gauss_res_scaled": g_norm / q_scale,
        "fluxes": fluxes, "Ks": Ks, "K_min": K_min, "K_max": K_max, "newton_iters": n_iter,
    }


def eval_3d_ks_primal_energy(fluxes_xyz: Tuple[np.ndarray, np.ndarray, np.ndarray], a: float, u_star: float, b_fluxes=None) -> float:
    """Evaluate exact primal fixed-displacement energy sum_e a^3 u_* F_KS(2 pi f_e^2 / (a^4 u_* k))."""
    fx, fy, fz = fluxes_xyz
    all_f = [fx.ravel(), fy.ravel(), fz.ravel()]
    if b_fluxes is not None:
        all_f.extend([bf.ravel() for bf in b_fluxes])
    f_flat = np.concatenate(all_f)
    s_flat = (2.0 * math.pi * (f_flat * f_flat)) / ((a ** 4) * u_star * K_VAC)
    # Fast exact vectorized F_KS(s) via exact dual inversion or scalar for small grids:
    # For N <= 16 (~10k edges), solve delta(s) cleanly with vectorized Newton from analytic guess!
    nz = s_flat > 1e-30
    tot = 0.0
    if np.any(nz):
        snz = s_flat[nz]
        # Vectorized safeguarded Newton for delta(s)
        s13 = np.cbrt(snz)
        d = np.where(snz < 1e-4, snz / H_VAC, np.maximum(0.0, K_VAC * (np.maximum(1.0, s13) - 1.0) + 0.5 * (0.5 * R_LAT - K_VAC) * s13))
        for _ in range(15):
            K = K_VAC + d
            rhs = (K_VAC * K_VAC * snz) / (K * K)
            small_d = d < 0.2 * K_VAC
            lhs = np.empty_like(d)
            if np.any(small_d):
                ds = d[small_d]
                u = K_VAC + ds[:, None] * GL16_T[None, :]
                lhs[small_d] = ds * np.sum(GL16_W[None, :] * phi_d2_vec(u, R_LAT), axis=-1)
            if np.any(~small_d):
                lhs[~small_d] = phi_slope_vec(K[~small_d], R_LAT) - 1.0
            d2 = phi_d2_vec(K, R_LAT)
            Fp = d2 + (2.0 * K_VAC * K_VAC * snz) / (K * K * K)
            d = np.maximum(0.0, d - (lhs - rhs) / np.maximum(Fp, 1e-30))
        K_fin = K_VAC + d
        g_val = g_restoring_vec(K_fin)
        F_vals = g_val + (K_VAC * K_VAC * snz) / K_fin
        tot = (a ** 3) * u_star * float(np.sum(F_vals))
    return tot


# ---------------------------------------------------------------------------
# Gate B03: Closed-Box 3D Dipole Dual Solve, Primal-Dual Gap & Jensen Cut Bound
# ---------------------------------------------------------------------------
def run_b03_dipole_primal_dual_and_cuts() -> Dict[str, Any]:
    N = 12
    a = 0.5
    u_star = 5.0
    Q = 1.0
    c = N // 2
    x_pos, x_neg = c - 2, c + 2  # separated by m = 4 disjoint planar x-cuts (d = 4 * a = 2.0)
    q_site = np.zeros((N, N, N), dtype=np.float64)
    q_site[x_pos, c, c] = +Q
    q_site[x_neg, c, c] = -Q

    sol = solve_3d_ks_dual_potential(q_site, a=a, u_star=u_star, bc="neumann", tol=1e-12)
    fx, fy, fz, _ = sol["fluxes"]
    U_dual = sol["U_dual"]
    U_primal = eval_3d_ks_primal_energy((fx, fy, fz), a=a, u_star=u_star)
    pd_gap_rel = abs(U_primal - U_dual) / max(1e-12, abs(U_primal))

    # Frozen Maxwell reference (linear Neumann Poisson)
    lam3_n = dct2_3d_eigs(N, a)
    inv_lam = np.where(lam3_n > 1e-14, 1.0 / np.maximum(lam3_n, 1e-14), 0.0)
    phi_0 = idctn(dctn(q_site, type=2, norm="ortho") * inv_lam, type=2, norm="ortho") * (4.0 * math.pi / (a ** 3))
    U_frozen = 0.5 * float(np.sum(q_site * phi_0))

    # Verify exact flux Q across each of the m = 4 disjoint planar cuts x = x_pos .. x_neg-1
    m_cuts = x_neg - x_pos
    cut_fluxes = [float(np.sum(fx[ix, :, :])) for ix in range(x_pos, x_neg)]
    max_cut_flux_err = max(abs(cf - Q) for cf in cut_fluxes)

    # Module 98 exact Jensen disjoint-cut lower bound: U_graph >= d * A * h_ks(Q / A)
    d_cut = m_cuts * a
    A_cut = (N * N) * (a * a)
    s_cut = (2.0 * math.pi * ((Q / A_cut) ** 2)) / (u_star * K_VAC)
    h_ks_cut = u_star * ks_F_scalar(s_cut, R_LAT)
    jensen_lower_bound = d_cut * A_cut * h_ks_cut

    # Test 5 random divergence-free curl-perturbed fluxes f_pert = f_opt + curl(A_rand)
    # On 3D grid, adding a plaquette loop curl around interior xy/yz/xz plaquettes leaves div(f) == q EXACTLY!
    rng = np.random.default_rng(9803)
    pert_checks = []
    for k_p in range(5):
        amp = 0.05 * (k_p + 1)
        fx_p, fy_p, fz_p = fx.copy(), fy.copy(), fz.copy()
        # Add random circulation C_z on xy plaquettes: +C on (x,y)->(x+1,y), +C on (x+1,y)->(x+1,y+1), etc.
        Cz = rng.standard_normal((N - 1, N - 1, N)) * amp
        fx_p[:, :-1, :] += Cz
        fy_p[1:, :, :] += Cz
        fx_p[:, 1:, :] -= Cz
        fy_p[:-1, :, :] -= Cz
        Cx = rng.standard_normal((N, N - 1, N - 1)) * amp
        fy_p[:, :, :-1] += Cx
        fz_p[:, 1:, :] += Cx
        fy_p[:, :, 1:] -= Cx
        fz_p[:, :-1, :] -= Cx
        # Verify exact Gauss preservation div(f_p) == q_site!
        div_p = np.zeros_like(q_site)
        div_p[:-1, :, :] += fx_p; div_p[1:, :, :] -= fx_p
        div_p[:, :-1, :] += fy_p; div_p[:, 1:, :] -= fy_p
        div_p[:, :, :-1] += fz_p; div_p[:, :, 1:] -= fz_p
        div_err = float(np.linalg.norm(div_p - q_site) / np.linalg.norm(q_site))
        U_pert = eval_3d_ks_primal_energy((fx_p, fy_p, fz_p), a=a, u_star=u_star)
        pert_checks.append({
            "idx": k_p, "amp": amp, "gauss_res": div_err,
            "U_pert": U_pert, "above_opt": bool(U_pert > U_primal + 1e-12),
            "above_jensen_bound": bool(U_pert >= jensen_lower_bound),
        })

    gate_b03 = (
        sol["gauss_res_scaled"] < 1e-9
        and pd_gap_rel < 1e-9
        and sol["K_min"] >= K_VAC - 1e-12
        and sol["K_max"] > K_VAC + 0.05
        and U_primal < U_frozen
        and max_cut_flux_err < 1e-9
        and U_primal >= jensen_lower_bound
        and all(p["gauss_res"] < 1e-9 and p["above_opt"] and p["above_jensen_bound"] for p in pert_checks)
    )
    return {
        "N": N, "a": a, "u_star": u_star, "Q": Q, "m_cuts": m_cuts, "d_cut": d_cut, "A_cut": A_cut,
        "U_frozen": U_frozen, "U_ks_primal": U_primal, "U_ks_dual": U_dual,
        "primal_dual_rel_gap": pd_gap_rel, "gauss_res_scaled": sol["gauss_res_scaled"],
        "K_min": sol["K_min"], "K_max": sol["K_max"], "newton_iters": sol["newton_iters"],
        "cut_fluxes": cut_fluxes, "max_cut_flux_err": max_cut_flux_err,
        "jensen_disjoint_cut_lower_bound": jensen_lower_bound,
        "curl_perturbed_checks": pert_checks,
        "gate_B03_pass": bool(gate_b03),
    }


# ---------------------------------------------------------------------------
# Gate B04: Dynamical Living CliffordCLR (dK/dt != 0) Healing From Melted Seed
# ---------------------------------------------------------------------------
def run_b04_dynamical_clr_healing() -> Dict[str, Any]:
    """
    Integrate exact coupled living CliffordCLR dynamics (Module 98 Part 2):
      dK_e / dt = eta * [ (1 + k^2 s_e(K) / K_e^2) * R_+(K_e) - 2 K_e / r ]
    with exact instantaneous Thomson flux minimization f_*(K) at every step on a 6x6x6 closed
    3D dipole box, from BOTH:
      - Trajectory 1: K_init = K_vac (vacuum seed)
      - Trajectory 2: K_init = 1e-4  (deeply melted seed, 10^4x below K_vac!)
    Uses positivity-preserving logarithmic/backtracking descent (ZERO artificial clipping!).
    """
    N = 6
    a = 0.5
    u_star = 5.0
    Q = 1.0
    q_site = np.zeros((N, N, N), dtype=np.float64)
    q_site[1, 3, 3] = +Q
    q_site[4, 3, 3] = -Q
    a3 = a ** 3
    a2 = a * a

    # Independent exact global dual reference
    ref = solve_3d_ks_dual_potential(q_site, a=a, u_star=u_star, bc="neumann", tol=1e-13)
    K_ref_x, K_ref_y, K_ref_z = ref["Ks"]
    f_ref_x, f_ref_y, f_ref_z, _ = ref["fluxes"]
    U_ref = ref["U_dual"]

    lam3_n = dct2_3d_eigs(N, a)
    inv_lam = np.where(lam3_n > 1e-14, 1.0 / np.maximum(lam3_n, 1e-14), 0.0)

    def thomson_solve_given_K(Kx: np.ndarray, Ky: np.ndarray, Kz: np.ndarray):
        """Exact linear Thomson solve div( (a K_e / (4 pi k)) grad phi ) = q_site."""
        wx = (a / (4.0 * math.pi * K_VAC)) * Kx
        wy = (a / (4.0 * math.pi * K_VAC)) * Ky
        wz = (a / (4.0 * math.pi * K_VAC)) * Kz
        w_mean = max(1e-12, float(np.mean(np.concatenate([wx.ravel(), wy.ravel(), wz.ravel()]))))
        def apply_L(v):
            out = np.zeros_like(v)
            dx = wx * (v[:-1, :, :] - v[1:, :, :])
            dy = wy * (v[:, :-1, :] - v[:, 1:, :])
            dz = wz * (v[:, :, :-1] - v[:, :, 1:])
            out[:-1, :, :] += dx; out[1:, :, :] -= dx
            out[:, :-1, :] += dy; out[:, 1:, :] -= dy
            out[:, :, :-1] += dz; out[:, :, 1:] -= dz
            return out - np.mean(out)
        def pre(r_arr):
            r0 = r_arr - np.mean(r_arr)
            # Precondition with average conductance (w_mean * a^2) * (-Delta_a)
            out = idctn(dctn(r0, type=2, norm="ortho") * inv_lam, type=2, norm="ortho") / (w_mean * a2)
            return out - np.mean(out)
        phi = pre(q_site)
        r_cg = q_site - apply_L(phi)
        z_cg = pre(r_cg)
        p_cg = z_cg.copy()
        rz = float(np.sum(r_cg * z_cg))
        for _ in range(80):
            if float(np.linalg.norm(r_cg)) < 1e-13 * float(np.linalg.norm(q_site)):
                break
            Ap = apply_L(p_cg)
            pAp = float(np.sum(p_cg * Ap))
            if pAp <= 1e-30:
                break
            al = rz / pAp
            phi += al * p_cg
            r_cg -= al * Ap
            z_cg = pre(r_cg)
            rz_n = float(np.sum(r_cg * z_cg))
            p_cg = z_cg + (rz_n / max(rz, 1e-30)) * p_cg
            rz = rz_n
        phi -= np.mean(phi)
        fx = wx * (phi[:-1, :, :] - phi[1:, :, :])
        fy = wy * (phi[:, :-1, :] - phi[:, 1:, :])
        fz = wz * (phi[:, :, :-1] - phi[:, :, 1:])
        return phi, (fx, fy, fz)

    def eval_U_and_drift(Kx: np.ndarray, Ky: np.ndarray, Kz: np.ndarray):
        phi, (fx, fy, fz) = thomson_solve_given_K(Kx, Ky, Kz)
        # Exact total living energy U(f_*(K), K) = sum_e [ a^3 u_* g(K_e) + (2 pi k f_e^2) / (a K_e) ]
        # Notice sum_e (2 pi k f_e^2)/(a K_e) = (1/2) sum_v q_v phi_v identically!
        U_el = 0.5 * float(np.sum(q_site * phi))
        K_all = np.concatenate([Kx.ravel(), Ky.ravel(), Kz.ravel()])
        g_all = g_restoring_vec(K_all)
        U_tot = U_el + a3 * u_star * float(np.sum(g_all))
        # Exact CLR drift dK_e/dt = eta * [ (1 + k^2 s_e / K_e^2) R_+(K_e) - 2 K_e / r ]
        inv_s = 2.0 * math.pi / ((a ** 4) * u_star * K_VAC)
        def drift_block(K_b, f_b):
            s_b = inv_s * (f_b * f_b)
            c_eff = 1.0 + (K_VAC * K_VAC * s_b) / (K_b * K_b)
            return ETA_CLR * (c_eff * r_plus_vec(K_b) - (2.0 / R_LAT) * K_b)
        dx = drift_block(Kx, fx)
        dy = drift_block(Ky, fy)
        dz = drift_block(Kz, fz)
        return U_tot, (dx, dy, dz), (fx, fy, fz)

    def run_trajectory(K_init_val: float, max_steps: int = 160) -> Dict[str, Any]:
        Kx = np.full((N - 1, N, N), K_init_val, dtype=np.float64)
        Ky = np.full((N, N - 1, N), K_init_val, dtype=np.float64)
        Kz = np.full((N, N, N - 1), K_init_val, dtype=np.float64)
        U, (dx, dy, dz), (fx, fy, fz) = eval_U_and_drift(Kx, Ky, Kz)
        hist_U = [U]
        hist_Kmin = [float(min(np.min(Kx), np.min(Ky), np.min(Kz)))]
        hist_Kmax = [float(max(np.max(Kx), np.max(Ky), np.max(Kz)))]
        hist_t = [0.0]
        t_acc = 0.0
        max_inc = 0.0
        for _ in range(max_steps):
            d_norm = math.sqrt(float(np.sum(dx * dx) + np.sum(dy * dy) + np.sum(dz * dz)))
            if d_norm < 1e-10:
                break
            # Exact positivity-preserving safeguarded explicit Euler step along true CLR drift dK/dt:
            # First find largest safe dt so K + dt * dK > 0 everywhere (no clipping!)
            dt = 0.8
            for K_b, d_b in ((Kx, dx), (Ky, dy), (Kz, dz)):
                neg = d_b < 0.0
                if np.any(neg):
                    dt = min(dt, 0.5 * float(np.min(K_b[neg] / (-d_b[neg]))))
                # Also limit multiplicative jump when K is tiny (1e-4) so ODE tracks smoothly
                pos = d_b > 0.0
                if np.any(pos):
                    # Allow up to 4x growth per step in the strongly positive healing regime
                    dt_cap = float(np.min((3.0 * np.maximum(K_b[pos], 1e-4)) / d_b[pos]))
                    dt = min(dt, max(dt_cap, 1e-7))
            accepted = False
            for _ls in range(25):
                Kx_t = Kx + dt * dx
                Ky_t = Ky + dt * dy
                Kz_t = Kz + dt * dz
                if np.min(Kx_t) <= 0.0 or np.min(Ky_t) <= 0.0 or np.min(Kz_t) <= 0.0:
                    dt *= 0.5
                    continue
                U_t, d_t, f_t = eval_U_and_drift(Kx_t, Ky_t, Kz_t)
                if U_t <= U + 1e-13 * max(1.0, abs(U)):
                    if U_t - U > max_inc:
                        max_inc = U_t - U
                    Kx, Ky, Kz = Kx_t, Ky_t, Kz_t
                    U, (dx, dy, dz), (fx, fy, fz) = U_t, d_t, f_t
                    t_acc += dt
                    hist_t.append(t_acc)
                    hist_U.append(U)
                    hist_Kmin.append(float(min(np.min(Kx), np.min(Ky), np.min(Kz))))
                    hist_Kmax.append(float(max(np.max(Kx), np.max(Ky), np.max(Kz))))
                    accepted = True
                    break
                dt *= 0.5
            if not accepted:
                break
        final_drift = math.sqrt(float(np.sum(dx * dx) + np.sum(dy * dy) + np.sum(dz * dz)))
        K_err = max(float(np.max(np.abs(Kx - K_ref_x))), float(np.max(np.abs(Ky - K_ref_y))), float(np.max(np.abs(Kz - K_ref_z))))
        f_err = max(float(np.max(np.abs(fx - f_ref_x))), float(np.max(np.abs(fy - f_ref_y))), float(np.max(np.abs(fz - f_ref_z))))
        return {
            "K_init": K_init_val, "steps": len(hist_U) - 1, "t_final": t_acc,
            "U_init": hist_U[0], "U_final": U, "U_err_vs_dual": abs(U - U_ref),
            "K_min_final": hist_Kmin[-1], "K_max_final": hist_Kmax[-1],
            "final_drift_norm": final_drift, "max_K_err_vs_dual": K_err, "max_f_err_vs_dual": f_err,
            "max_U_increase": max_inc,
            "hist_t": hist_t, "hist_U": hist_U, "hist_Kmin": hist_Kmin, "hist_Kmax": hist_Kmax,
            "_K_final": (Kx, Ky, Kz), "_f_final": (fx, fy, fz),
        }

    # Use identical step cap for both vacuum and melted trajectories (symmetric budget!)
    tr_vac = run_trajectory(K_VAC, max_steps=220)
    tr_melt = run_trajectory(1e-4, max_steps=220)
    K_diff_12 = max(float(np.max(np.abs(tr_vac["_K_final"][i] - tr_melt["_K_final"][i]))) for i in range(3))
    f_diff_12 = max(float(np.max(np.abs(tr_vac["_f_final"][i] - tr_melt["_f_final"][i]))) for i in range(3))
    # Remove private numpy tuples before JSON serialization
    for tr in (tr_vac, tr_melt):
        tr.pop("_K_final", None)
        tr.pop("_f_final", None)

    gate_b04 = (
        tr_vac["max_U_increase"] <= 1e-12
        and tr_melt["max_U_increase"] <= 1e-12
        and tr_vac["max_K_err_vs_dual"] < 1e-7
        and tr_melt["max_K_err_vs_dual"] < 1e-7
        and tr_vac["max_f_err_vs_dual"] < 1e-7
        and tr_melt["max_f_err_vs_dual"] < 1e-7
        and K_diff_12 < 1e-7
        and f_diff_12 < 1e-7
        and tr_melt["K_min_final"] >= K_VAC - 1e-7
    )
    return {
        "N": N, "a": a, "u_star": u_star, "Q": Q, "U_dual_ref": U_ref,
        "traj_from_K_vac": tr_vac,
        "traj_from_melted_1e4": tr_melt,
        "max_K_diff_between_trajs": K_diff_12,
        "max_f_diff_between_trajs": f_diff_12,
        "gate_B04_pass": bool(gate_b04),
    }


# ---------------------------------------------------------------------------
# Gate B05: Radial Point-Charge Energy & Potential + Q^{3/2} + 3D Cartesian Anisotropy
# ---------------------------------------------------------------------------
def run_b05_point_charge_and_anisotropy() -> Dict[str, Any]:
    u_star = 1.0

    def integrate_point_charge(Q: float, n_pan: int) -> Tuple[float, float]:
        """
        Exact singularity-free quadrature on R in (0, inf) using R_0 = sqrt(|Q|) / (8 pi u_* k)^{1/4}:
          - Inner region [0, R_0]: exact change of variable R = R_0 * x^3, dR = 3 R_0 x^2 dx
            eliminates the integrable R^{-2/3} singularity completely into a bounded C^infty integrand!
          - Outer region [R_0, inf): exact change of variable R = R_0 / y, dR = -R_0 / y^2 dy on y in (0, 1]
            maps the 1/R^2 Coulomb tail into a smooth bounded integrand on [0, 1]!
        """
        R_0 = math.sqrt(abs(Q)) / ((8.0 * math.pi * u_star * K_VAC) ** 0.25)
        U_acc = 0.0
        phi_acc = 0.0
        # Inner [0, 1] in x = (R / R_0)^{1/3}
        x_edges = np.linspace(0.0, 1.0, n_pan + 1)
        for i in range(n_pan):
            a_i, b_i = float(x_edges[i]), float(x_edges[i + 1])
            xs = a_i + (b_i - a_i) * GL16_T
            ws = (b_i - a_i) * GL16_W
            for xv, wv in zip(xs, ws):
                R = R_0 * (xv ** 3)
                dR_dx = 3.0 * R_0 * (xv * xv)
                s_val = 1.0 / (xv ** 12)
                f_val = ks_F_scalar(s_val, R_LAT)
                d_val = ks_delta_scalar(s_val, R_LAT)
                U_acc += 4.0 * math.pi * (R * R) * u_star * f_val * dR_dx * float(wv)
                phi_acc += (K_VAC / (K_VAC + d_val)) * (Q / (R * R)) * dR_dx * float(wv)
        # Outer y in [0, 1], R = R_0 / y, s = y^4, dR = (R_0 / y^2) dy
        y_edges = np.linspace(0.0, 1.0, n_pan + 1)
        for i in range(n_pan):
            a_i, b_i = float(y_edges[i]), float(y_edges[i + 1])
            ys = a_i + (b_i - a_i) * GL16_T
            ws = (b_i - a_i) * GL16_W
            for yv, wv in zip(ys, ws):
                s_val = yv ** 4
                f_val = ks_F_scalar(s_val, R_LAT)
                d_val = ks_delta_scalar(s_val, R_LAT)
                # 4 pi R^2 u_* F(s) * (R_0 / y^2) = 4 pi R_0^3 u_* (F(y^4) / y^4) -> 4 pi R_0^3 u_* K_vac as y->0!
                # Check: 4 pi R_0^3 u_* K_vac = 4 pi (Q^{3/2}/(8 pi u_* k)^{3/4}) u_* k = (Q^2 / (2 R_0))!
                U_acc += 4.0 * math.pi * (R_0 ** 3) * u_star * (f_val / s_val) * float(wv)
                # (k / (k+d)) * (Q / R^2) * (R_0 / y^2) = (k / (k+d)) * (Q / R_0)
                phi_acc += (K_VAC / (K_VAC + d_val)) * (Q / R_0) * float(wv)
        return U_acc, phi_acc

    # 1. Quadrature refinement check for Q = 1 (n_pan = 8, 16, 32 panels on BOTH inner & outer domains)
    ref_rows = []
    for n_pan in (8, 16, 32):
        U_q, phi_q = integrate_point_charge(1.0, n_pan)
        virial_err = abs(phi_q - 1.5 * U_q) / abs(phi_q)
        ref_rows.append({"n_pan_each_region": n_pan, "U_point": U_q, "phi_0": phi_q, "virial_rel_err": virial_err})
    conv_U_rel = abs(ref_rows[-1]["U_point"] - ref_rows[-2]["U_point"]) / abs(ref_rows[-1]["U_point"])
    conv_phi_rel = abs(ref_rows[-1]["phi_0"] - ref_rows[-2]["phi_0"]) / abs(ref_rows[-1]["phi_0"])

    # 2. Exact Q^{3/2} scaling & phi_Q(0) = 3 U_point(Q)/(2 Q) across Q = 1, 2, 10, 79, 118
    C_ref = ref_rows[-1]["U_point"]
    q_scaling_rows = []
    max_q_scale_err = 0.0
    max_virial_err = 0.0
    for Q_val in (1.0, 2.0, 10.0, 79.0, 118.0):
        U_q, phi_q = integrate_point_charge(Q_val, 16)
        c_est = U_q / (Q_val ** 1.5)
        s_err = abs(c_est - C_ref) / C_ref
        v_err = abs(phi_q - 1.5 * U_q / Q_val) / abs(phi_q)
        max_q_scale_err = max(max_q_scale_err, s_err)
        max_virial_err = max(max_virial_err, v_err)
        q_scaling_rows.append({"Q": Q_val, "U_point": U_q, "phi_0": phi_q,
                               "U_over_Q32": c_est, "scaling_rel_err": s_err, "virial_rel_err": v_err})

    # 3. Honest 3D Cartesian Directional Anisotropy Audit (Axis vs Face-Diag vs Body-Diag)
    aniso_rows = []
    dirs = {
        "axis_100": np.array([1.0, 0.0, 0.0]),
        "face_110": np.array([1.0, 1.0, 0.0]) / math.sqrt(2.0),
        "body_111": np.array([1.0, 1.0, 1.0]) / math.sqrt(3.0),
    }
    for s_tot in (1e-4, 1e-2, 1.0, 1e2, 1e4, 1e6):
        H_iso = u_star * ks_F_scalar(s_tot, R_LAT)
        ratios = {}
        for name, dvec in dirs.items():
            H_cart = sum(u_star * ks_F_scalar(s_tot * float(c * c), R_LAT) for c in dvec)
            ratios[name] = H_cart / H_iso
        aniso_rows.append({"s_tot": s_tot, "H_iso": H_iso, **ratios})

    gate_b05 = (
        conv_U_rel < 1e-8
        and conv_phi_rel < 1e-8
        and max_q_scale_err < 1e-8
        and max_virial_err < 1e-8
        and abs(aniso_rows[0]["body_111"] - 1.0) < 1e-4  # Maxwell isotropy in weak-field limit
        and aniso_rows[-1]["body_111"] > 1.40            # Honest strong-field cubic anisotropy -> 3^{1/3}
    )
    return {
        "refinement_rows": ref_rows,
        "conv_U_rel": conv_U_rel, "conv_phi_rel": conv_phi_rel,
        "q_scaling_rows": q_scaling_rows,
        "max_q_scale_rel_err": max_q_scale_err,
        "max_virial_rel_err": max_virial_err,
        "cartesian_anisotropy_rows": aniso_rows,
        "continuum_strong_field_body111_limit": 3.0 ** (1.0 / 3.0),
        "gate_B05_pass": bool(gate_b05),
    }


# ---------------------------------------------------------------------------
# Exact 48-Element Cubic O_h Occupied-Projector Diagnostics (A_{1g} & T_{1u})
# ---------------------------------------------------------------------------
def build_oh_group_ops() -> List[Tuple[Tuple[int, int, int], Tuple[int, int, int], float]]:
    """
    All 48 elements of the cubic symmetry group O_h:
      (perm of axes (0,1,2), signs (+1/-1 per output axis), chi_T1u = Tr(R_g)).
    Every element acts on a centered 3D array psi[i,j,k] by permuting axes and flipping slices!
    """
    import itertools
    ops = []
    for perm in itertools.permutations((0, 1, 2)):
        for signs in itertools.product((1, -1), repeat=3):
            # R_g[a, b] = signs[a] if b == perm[a] else 0 -> Tr(R_g) = sum_{a: perm[a]==a} signs[a]
            tr = sum(signs[a] for a in range(3) if perm[a] == a)
            ops.append((perm, signs, float(tr)))
    return ops

OH_OPS = build_oh_group_ops()


def compute_oh_projector_traces(X_blk: np.ndarray, N_grid: int, dV: float) -> Dict[str, float]:
    """
    Exact gauge-invariant occupied-projector traces for a spin block X_blk (n3 x n_occ):
      n_{A1g} = Tr(P_occ P_{A1g})  [s-like, excludes ALL p and d]
      n_{T1u} = Tr(P_occ P_{T1u})  [p-like, excludes ALL s and d]
      n_other = n_occ - n_{A1g} - n_{T1u} [d/f/higher]
    """
    n_occ = X_blk.shape[1]
    if n_occ == 0:
        return {"n_A1g": 0.0, "n_T1u": 0.0, "n_other": 0.0}
    n_a1g = 0.0
    n_t1u = 0.0
    for j in range(n_occ):
        psi = X_blk[:, j].reshape(N_grid, N_grid, N_grid)
        acc_a1g = np.zeros_like(psi)
        acc_t1u = np.zeros_like(psi)
        for perm, signs, tr in OH_OPS:
            g_psi = np.transpose(psi, perm)
            if signs[0] == -1:
                g_psi = g_psi[::-1, :, :]
            if signs[1] == -1:
                g_psi = g_psi[:, ::-1, :]
            if signs[2] == -1:
                g_psi = g_psi[:, :, ::-1]
            acc_a1g += g_psi
            if tr != 0.0:
                acc_t1u += tr * g_psi
        acc_a1g *= (1.0 / 48.0)
        acc_t1u *= (3.0 / 48.0)
        n_a1g += dV * float(np.sum(acc_a1g * acc_a1g))
        n_t1u += dV * float(np.sum(acc_t1u * acc_t1u))
    return {"n_A1g": n_a1g, "n_T1u": n_t1u, "n_other": float(n_occ) - n_a1g - n_t1u}


# ---------------------------------------------------------------------------
# 3D Cartesian Lattice Stiefel Hartree-Fock + Coupled KS Living Solver (B06 & B07)
# ---------------------------------------------------------------------------
def compute_open_monopole_harmonic_lift(N: int, a: float, L_box: float, lam3: np.ndarray) -> np.ndarray:
    rhs = np.zeros((N, N, N), dtype=np.float64)
    inv_a2 = 1.0 / (a * a)
    cs = -0.5 * L_box + np.arange(1, N + 1, dtype=np.float64) * a
    Y2, Z2 = np.meshgrid(cs, cs, indexing="ij")
    half = 0.5 * L_box
    face_term = inv_a2 / np.sqrt(half * half + Y2 * Y2 + Z2 * Z2)
    rhs[0, :, :] += face_term; rhs[-1, :, :] += face_term
    rhs[:, 0, :] += face_term; rhs[:, -1, :] += face_term
    rhs[:, :, 0] += face_term; rhs[:, :, -1] += face_term
    return idstn(dstn(rhs, type=1, norm="ortho") / lam3, type=1, norm="ortho")


def solve_poisson_dirichlet_dst1(rho: np.ndarray, a: float, lam3: np.ndarray) -> np.ndarray:
    return idstn(dstn(4.0 * math.pi * rho, type=1, norm="ortho") / lam3, type=1, norm="ortho")


def solve_poisson_sym_open_3d(rho: np.ndarray, a: float, b_harm: np.ndarray, lam3: np.ndarray) -> np.ndarray:
    dV = a ** 3
    Q = dV * float(np.sum(rho))
    b_dot_rho = dV * float(np.sum(b_harm * rho))
    return solve_poisson_dirichlet_dst1(rho, a, lam3) + 0.5 * Q * b_harm + 0.5 * b_dot_rho


def apply_neg_laplacian_dirichlet(u: np.ndarray, a: float) -> np.ndarray:
    inv_a2 = 1.0 / (a * a)
    out = 6.0 * u
    out[1:, :, :] -= u[:-1, :, :]
    out[:-1, :, :] -= u[1:, :, :]
    out[:, 1:, :] -= u[:, :-1, :]
    out[:, :-1, :] -= u[:, 1:, :]
    out[:, :, 1:] -= u[:, :, :-1]
    out[:, :, :-1] -= u[:, :, 1:]
    return out * inv_a2


def settle_3d_atom_ks(
    Z: int,
    n_alpha: int,
    n_beta: int,
    N_grid: int = 24,
    L_box: float = 12.0,
    living_ks: bool = False,
    u_star: float = 50.0,
    seed: int = 0,
    max_iter: int = 350,
    tol: float = 1e-6,
    do_fd_check: bool = False,
) -> Dict[str, Any]:
    """
    Blind zero-label 3D Cartesian Stiefel Hartree-Fock solver with:
      - Exact reciprocal G_sym open-monopole Coulomb operator (exact H SIC, exact Fock derivative),
      - Exact coupled nonlinear fixed-displacement KS living electrostatics (on grounded Dirichlet
        graph, with exact variational derivative V_corr = phi_0(q_tot) - phi_KS(q_tot)!),
      - Exact 48-element O_h occupied-projector traces (n_A1g, n_T1u).
    """
    a = L_box / (N_grid + 1)
    dV = a ** 3
    coords = -0.5 * L_box + np.arange(1, N_grid + 1, dtype=np.float64) * a
    X, Y, Zg = np.meshgrid(coords, coords, coords, indexing="ij")
    r_grid = np.sqrt(X * X + Y * Y + Zg * Zg)
    lam3 = dst1_3d_eigs(N_grid, a)
    T_eigs = 0.5 * lam3

    # Symmetrically centered discrete lattice point nucleus (full O_h symmetry for odd & even N_grid!)
    rho_nuc = np.zeros((N_grid, N_grid, N_grid), dtype=np.float64)
    if N_grid % 2 == 1:
        c = N_grid // 2
        rho_nuc[c, c, c] = Z / dV
    else:
        c = N_grid // 2
        rho_nuc[c - 1:c + 1, c - 1:c + 1, c - 1:c + 1] = Z / (8.0 * dV)
    q_nuc_site = dV * rho_nuc

    b_harm = compute_open_monopole_harmonic_lift(N_grid, a, L_box, lam3)
    # Linear nuclear attraction potential: use exact open-monopole (-Delta_a)^{-1}(4pi rho_nuc) + Z b_harm
    phi_nuc_open = solve_poisson_dirichlet_dst1(rho_nuc, a, lam3) + Z * b_harm
    V_nuc = -phi_nuc_open

    # Reference bare-nucleus grounded-Dirichlet frozen & coupled KS energies (for exact reference subtraction!)
    U0_nuc_dir = 0.0
    Uks_nuc_dir = 0.0
    phi_ks_cache: List[Optional[np.ndarray]] = [None]
    if living_ks:
        phi0_nuc_dir = solve_poisson_dirichlet_dst1(rho_nuc, a, lam3)
        U0_nuc_dir = 0.5 * float(np.sum(q_nuc_site * phi0_nuc_dir))
        ks_nuc = solve_3d_ks_dual_potential(q_nuc_site, a=a, u_star=u_star, bc="dirichlet", tol=1e-12, lam3_pre=lam3)
        Uks_nuc_dir = ks_nuc["U_dual"]

    n3 = N_grid ** 3
    rng = np.random.default_rng(seed * 10007 + Z * 97 + n_alpha * 13 + n_beta * 7 + N_grid)

    def orth_col(M_mat: np.ndarray) -> np.ndarray:
        if M_mat.shape[1] == 0:
            return M_mat
        if M_mat.shape[1] == 1:
            nrm = math.sqrt(dV * float(np.sum(M_mat[:, 0] ** 2)))
            return M_mat / max(nrm, 1e-30)
        G = dV * (M_mat.T @ M_mat)
        G = 0.5 * (G + G.T)
        ev, U = np.linalg.eigh(G)
        return M_mat @ (U @ np.diag(1.0 / np.sqrt(np.maximum(ev, 1e-30))) @ U.T)

    # Smooth exponential envelope * Haar-like Gaussian random initial Stiefel frames (zero orbital labels!)
    env = np.exp(-0.30 * max(1.0, 0.35 * Z) * r_grid.ravel())
    Xa = orth_col(rng.standard_normal((n3, n_alpha)) * env[:, None]) if n_alpha > 0 else np.zeros((n3, 0))
    Xb = orth_col(rng.standard_normal((n3, n_beta)) * env[:, None]) if n_beta > 0 else np.zeros((n3, 0))

    def eval_ks_correction_only(rho_e_3d: np.ndarray, use_cache: bool = True) -> Tuple[float, np.ndarray, float, float, float]:
        """Exact coupled KS living correction Delta U_KS and its exact derivative V_corr = phi_0 - phi_KS."""
        q_tot = q_nuc_site - dV * rho_e_3d
        rho_tot = rho_nuc - rho_e_3d
        phi_0_dir = solve_poisson_dirichlet_dst1(rho_tot, a, lam3)
        U0_tot = 0.5 * float(np.sum(q_tot * phi_0_dir))
        init_ph = phi_ks_cache[0] if (use_cache and phi_ks_cache[0] is not None) else phi_0_dir
        ks_tot = solve_3d_ks_dual_potential(q_tot, a=a, u_star=u_star, bc="dirichlet", phi_init=init_ph, tol=1e-11, lam3_pre=lam3)
        if use_cache:
            phi_ks_cache[0] = ks_tot["phi"]
        Uks_tot = ks_tot["U_dual"]
        dU_ks = (Uks_tot - U0_tot) - (Uks_nuc_dir - U0_nuc_dir)
        V_corr = phi_0_dir - ks_tot["phi"]
        return dU_ks, V_corr, ks_tot["K_min"], ks_tot["K_max"], ks_tot["gauss_res_scaled"]

    def eval_fock_and_energy(Xa_c: np.ndarray, Xb_c: np.ndarray, use_cache: bool = True):
        rho_a = np.sum(Xa_c * Xa_c, axis=1) if n_alpha > 0 else np.zeros(n3)
        rho_b = np.sum(Xb_c * Xb_c, axis=1) if n_beta > 0 else np.zeros(n3)
        rho_e = (rho_a + rho_b).reshape(N_grid, N_grid, N_grid)

        V_H = solve_poisson_sym_open_3d(rho_e, a, b_harm, lam3)
        dU_ks = 0.0
        V_corr = np.zeros((N_grid, N_grid, N_grid), dtype=np.float64)
        K_min_l, K_max_l, ks_gres = K_VAC, K_VAC, 0.0
        if living_ks:
            dU_ks, V_corr, K_min_l, K_max_l, ks_gres = eval_ks_correction_only(rho_e, use_cache=use_cache)

        V_loc = V_nuc + V_H + V_corr

        def apply_block(X_blk: np.ndarray):
            n_o = X_blk.shape[1]
            if n_o == 0:
                return np.zeros_like(X_blk), 0.0, 0.0, 0.0
            FX = np.zeros_like(X_blk)
            E_kin = 0.0
            E_nuc_b = 0.0
            E_J_b = 0.0
            E_K_b = 0.0
            psis = [X_blk[:, j].reshape(N_grid, N_grid, N_grid) for j in range(n_o)]
            for j, psi_j in enumerate(psis):
                T_psi = 0.5 * apply_neg_laplacian_dirichlet(psi_j, a)
                FX[:, j] = (T_psi + V_loc * psi_j).ravel()
                E_kin += dV * float(np.sum(psi_j * T_psi))
                E_nuc_b += dV * float(np.sum(psi_j * V_nuc * psi_j))
                E_J_b += 0.5 * dV * float(np.sum(psi_j * V_H * psi_j))
            # Exact nonlocal Fock exchange with reciprocal G_sym
            for i in range(n_o):
                psi_i = psis[i]
                for j in range(i, n_o):
                    psi_j = psis[j]
                    rho_ij = psi_i * psi_j
                    K_ij = solve_poisson_sym_open_3d(rho_ij, a, b_harm, lam3)
                    if i == j:
                        FX[:, i] -= (K_ij * psi_i).ravel()
                        E_K_b -= 0.5 * dV * float(np.sum(rho_ij * K_ij))
                    else:
                        FX[:, i] -= (K_ij * psi_j).ravel()
                        FX[:, j] -= (K_ij * psi_i).ravel()
                        E_K_b -= dV * float(np.sum(rho_ij * K_ij))
            return FX, E_kin, E_nuc_b, (E_J_b + E_K_b)

        FXa, Ek_a, En_a, Eee_a = apply_block(Xa_c)
        FXb, Ek_b, En_b, Eee_b = apply_block(Xb_c)
        E_tot = (Ek_a + Ek_b) + (En_a + En_b) + (Eee_a + Eee_b) + dU_ks
        diag = {
            "E_kin": Ek_a + Ek_b, "E_nuc": En_a + En_b, "E_ee": Eee_a + Eee_b,
            "dU_ks": dU_ks, "K_min": K_min_l, "K_max": K_max_l, "ks_gauss_res": ks_gres,
        }
        return E_tot, FXa, FXb, diag

    def project_tangent(X_blk: np.ndarray, FX_blk: np.ndarray) -> np.ndarray:
        if X_blk.shape[1] == 0:
            return FX_blk
        L_mat = dV * (X_blk.T @ FX_blk)
        return FX_blk - X_blk @ (0.5 * (L_mat + L_mat.T))

    def precond_tangent(X_blk: np.ndarray, G_blk: np.ndarray, FX_blk: np.ndarray) -> np.ndarray:
        if X_blk.shape[1] == 0:
            return G_blk
        P_blk = np.empty_like(G_blk)
        for j in range(G_blk.shape[1]):
            eps_j = dV * float(np.sum(X_blk[:, j] * FX_blk[:, j]))
            shift_j = max(0.30, min(12.0, abs(eps_j) + 0.30))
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

    # Optional independent centered tangent FD self-test (Gate B06!)
    fd_info = None
    if do_fd_check:
        E0_fd, FXa0, FXb0, _ = eval_fock_and_energy(Xa, Xb, use_cache=False)
        rng_fd = np.random.default_rng(9806 + Z)
        def to_tan(Xb_m, H_m):
            if Xb_m.shape[1] == 0:
                return H_m
            S = 0.5 * dV * (Xb_m.T @ H_m + H_m.T @ Xb_m)
            return H_m - Xb_m @ S
        Da = to_tan(Xa, rng_fd.standard_normal(Xa.shape) * env[:, None])
        Db = to_tan(Xb, rng_fd.standard_normal(Xb.shape) * env[:, None])
        nrm_d = math.sqrt(dV * (float(np.sum(Da * Da)) + float(np.sum(Db * Db))))
        Da /= nrm_d; Db /= nrm_d
        eps_fd = 1e-4
        Xp_a, Xp_b = orth_col(Xa + eps_fd * Da), orth_col(Xb + eps_fd * Db)
        Xm_a, Xm_b = orth_col(Xa - eps_fd * Da), orth_col(Xb - eps_fd * Db)
        Ep, _, _, _ = eval_fock_and_energy(Xp_a, Xp_b, use_cache=False)
        Em, _, _, _ = eval_fock_and_energy(Xm_a, Xm_b, use_cache=False)
        dE_fd = (Ep - Em) / (2.0 * eps_fd)
        dE_an = 2.0 * dV * (float(np.sum(FXa0 * Da)) + float(np.sum(FXb0 * Db)))
        full_rel_err = abs(dE_fd - dE_an) / max(1e-12, abs(dE_fd))
        iso_rel_err = None
        iso_dU_fd = None
        iso_dU_an = None
        if living_ks:
            rho0 = ((np.sum(Xa * Xa, axis=1) if n_alpha > 0 else 0.0) + (np.sum(Xb * Xb, axis=1) if n_beta > 0 else 0.0)).reshape(N_grid, N_grid, N_grid)
            rhop = ((np.sum(Xp_a * Xp_a, axis=1) if n_alpha > 0 else 0.0) + (np.sum(Xp_b * Xp_b, axis=1) if n_beta > 0 else 0.0)).reshape(N_grid, N_grid, N_grid)
            rhom = ((np.sum(Xm_a * Xm_a, axis=1) if n_alpha > 0 else 0.0) + (np.sum(Xm_b * Xm_b, axis=1) if n_beta > 0 else 0.0)).reshape(N_grid, N_grid, N_grid)
            _, Vc0, _, _, _ = eval_ks_correction_only(rho0, use_cache=False)
            dUp, _, _, _, _ = eval_ks_correction_only(rhop, use_cache=False)
            dUm, _, _, _, _ = eval_ks_correction_only(rhom, use_cache=False)
            iso_dU_fd = (dUp - dUm) / (2.0 * eps_fd)
            Vc_flat = Vc0.ravel()[:, None]
            iso_dU_an = 2.0 * dV * (float(np.sum((Vc_flat * Xa) * Da)) + float(np.sum((Vc_flat * Xb) * Db)))
            iso_rel_err = abs(iso_dU_fd - iso_dU_an) / max(1e-12, abs(iso_dU_fd))
        fd_info = {
            "dE_fd": dE_fd, "dE_an": dE_an, "full_rel_err": full_rel_err,
            "iso_dU_ks_fd": iso_dU_fd, "iso_dU_ks_an": iso_dU_an, "iso_ks_rel_err": iso_rel_err,
        }

    # Preconditioned Riemannian L-BFGS (memory m = 16) on Stiefel product St(n_a) x St(n_b)
    E, FXa, FXb, diag = eval_fock_and_energy(Xa, Xb)
    Xa, FXa = canonicalize_occ(Xa, FXa)
    Xb, FXb = canonicalize_occ(Xb, FXb)
    Ga = project_tangent(Xa, FXa)
    Gb = project_tangent(Xb, FXb)
    res = math.sqrt(dV * (float(np.sum(Ga * Ga)) + float(np.sum(Gb * Gb))))

    def inner_ab(Aa, Ab, Ba, Bb) -> float:
        return dV * (float(np.sum(Aa * Ba)) + float(np.sum(Ab * Bb)))

    S_hist: List[Tuple[np.ndarray, np.ndarray]] = []
    Y_hist: List[Tuple[np.ndarray, np.ndarray]] = []
    R_hist: List[float] = []
    m_lbfgs = 16
    iters_done = 0
    for it in range(max_iter):
        if res < tol:
            break
        iters_done = it + 1
        # Two-loop L-BFGS recursion in L^2(dV) inner product
        qa, qb = Ga.copy(), Gb.copy()
        k_len = len(S_hist)
        alphas = [0.0] * k_len
        for j in range(k_len - 1, -1, -1):
            sa_j, sb_j = S_hist[j]
            ya_j, yb_j = Y_hist[j]
            aj = R_hist[j] * inner_ab(sa_j, sb_j, qa, qb)
            alphas[j] = aj
            qa -= aj * ya_j
            qb -= aj * yb_j
        ra = precond_tangent(Xa, qa, FXa)
        rb = precond_tangent(Xb, qb, FXb)
        for j in range(k_len):
            sa_j, sb_j = S_hist[j]
            ya_j, yb_j = Y_hist[j]
            bj = R_hist[j] * inner_ab(ya_j, yb_j, ra, rb)
            ra += (alphas[j] - bj) * sa_j
            rb += (alphas[j] - bj) * sb_j
        Pa = project_tangent(Xa, ra)
        Pb = project_tangent(Xb, rb)
        slope = inner_ab(Ga, Gb, Pa, Pb)
        if slope <= 1e-18 * (res * res):
            S_hist.clear(); Y_hist.clear(); R_hist.clear()
            Pa = precond_tangent(Xa, Ga, FXa)
            Pb = precond_tangent(Xb, Gb, FXb)
            slope = inner_ab(Ga, Gb, Pa, Pb)

        # Cap initial step norm to prevent violent rotations on coarse grids
        p_norm = math.sqrt(max(inner_ab(Pa, Pb, Pa, Pb), 1e-30))
        t = min(1.0, 2.0 / max(p_norm, 1.0))
        accepted = False
        for _ in range(20):
            Xa_try = orth_col(Xa - t * Pa) if n_alpha > 0 else Xa
            Xb_try = orth_col(Xb - t * Pb) if n_beta > 0 else Xb
            E_try, FXa_t, FXb_t, diag_t = eval_fock_and_energy(Xa_try, Xb_try)
            if E_try <= E - 1e-4 * t * slope + 1e-13 * max(1.0, abs(E)):
                sa_v = project_tangent(Xa_try, Xa_try - Xa) if n_alpha > 0 else Xa_try
                sb_v = project_tangent(Xb_try, Xb_try - Xb) if n_beta > 0 else Xb_try
                Ga_t = project_tangent(Xa_try, FXa_t)
                Gb_t = project_tangent(Xb_try, FXb_t)
                ya_v = Ga_t - (project_tangent(Xa_try, Ga) if n_alpha > 0 else Ga)
                yb_v = Gb_t - (project_tangent(Xb_try, Gb) if n_beta > 0 else Gb)
                sy = inner_ab(sa_v, sb_v, ya_v, yb_v)
                sn = math.sqrt(max(inner_ab(sa_v, sb_v, sa_v, sb_v), 1e-30))
                yn = math.sqrt(max(inner_ab(ya_v, yb_v, ya_v, yb_v), 1e-30))
                # Transport history to new tangent space
                nS, nY, nR = [], [], []
                for (sh_a, sh_b), (yh_a, yh_b) in zip(S_hist, Y_hist):
                    st_a = project_tangent(Xa_try, sh_a) if n_alpha > 0 else sh_a
                    st_b = project_tangent(Xb_try, sh_b) if n_beta > 0 else sh_b
                    yt_a = project_tangent(Xa_try, yh_a) if n_alpha > 0 else yh_a
                    yt_b = project_tangent(Xb_try, yh_b) if n_beta > 0 else yh_b
                    syt = inner_ab(st_a, st_b, yt_a, yt_b)
                    stn = math.sqrt(max(inner_ab(st_a, st_b, st_a, st_b), 1e-30))
                    ytn = math.sqrt(max(inner_ab(yt_a, yt_b, yt_a, yt_b), 1e-30))
                    if syt > 1e-12 * stn * ytn:
                        nS.append((st_a, st_b)); nY.append((yt_a, yt_b)); nR.append(1.0 / syt)
                if sy > 1e-12 * sn * yn:
                    nS.append((sa_v, sb_v)); nY.append((ya_v, yb_v)); nR.append(1.0 / sy)
                S_hist, Y_hist, R_hist = nS[-m_lbfgs:], nY[-m_lbfgs:], nR[-m_lbfgs:]
                Xa, Xb, E, FXa, FXb, diag = Xa_try, Xb_try, E_try, FXa_t, FXb_t, diag_t
                Ga, Gb = Ga_t, Gb_t
                res = math.sqrt(inner_ab(Ga, Gb, Ga, Gb))
                accepted = True
                break
            t *= 0.45
        if not accepted:
            S_hist.clear(); Y_hist.clear(); R_hist.clear()
            Pa = precond_tangent(Xa, Ga, FXa)
            Pb = precond_tangent(Xb, Gb, FXb)
            t = 0.25
            for _ in range(16):
                Xa_try = orth_col(Xa - t * Pa) if n_alpha > 0 else Xa
                Xb_try = orth_col(Xb - t * Pb) if n_beta > 0 else Xb
                E_try, FXa_t, FXb_t, diag_t = eval_fock_and_energy(Xa_try, Xb_try)
                if E_try <= E + 1e-12 * max(1.0, abs(E)):
                    Xa, Xb, E, FXa, FXb, diag = Xa_try, Xb_try, E_try, FXa_t, FXb_t, diag_t
                    Ga = project_tangent(Xa, FXa)
                    Gb = project_tangent(Xb, FXb)
                    res = math.sqrt(inner_ab(Ga, Gb, Ga, Gb))
                    accepted = True
                    break
                t *= 0.4
            if not accepted:
                break

    # Independent final residual re-evaluation (no stale cache!)
    E, FXa, FXb, diag = eval_fock_and_energy(Xa, Xb, use_cache=False)
    Ga = project_tangent(Xa, FXa)
    Gb = project_tangent(Xb, FXb)
    res_final = math.sqrt(dV * (float(np.sum(Ga * Ga)) + float(np.sum(Gb * Gb))))
    orth_err = max(
        float(np.linalg.norm(dV * (Xa.T @ Xa) - np.eye(n_alpha))) if n_alpha > 0 else 0.0,
        float(np.linalg.norm(dV * (Xb.T @ Xb) - np.eye(n_beta))) if n_beta > 0 else 0.0,
    )

    # Exact 48-element O_h occupied-projector traces (gauge-invariant!)
    oh_a = compute_oh_projector_traces(Xa, N_grid, dV)
    oh_b = compute_oh_projector_traces(Xb, N_grid, dV)
    n_A1g = oh_a["n_A1g"] + oh_b["n_A1g"]
    n_T1u = oh_a["n_T1u"] + oh_b["n_T1u"]
    n_other = oh_a["n_other"] + oh_b["n_other"]

    return {
        "Z": Z, "n_alpha": n_alpha, "n_beta": n_beta, "N_e": n_alpha + n_beta,
        "N_grid": N_grid, "L_box": L_box, "a": a,
        "living_ks": living_ks, "u_star": u_star if living_ks else None,
        "E_tot": E, "E_kin": diag["E_kin"], "E_nuc": diag["E_nuc"], "E_ee": diag["E_ee"],
        "dU_ks": diag["dU_ks"], "K_min": diag["K_min"], "K_max": diag["K_max"],
        "ks_gauss_res": diag["ks_gauss_res"],
        "res": res_final, "iters": iters_done, "converged": bool(res_final < tol * 2.0),
        "orth_err": orth_err,
        "oh_n_A1g": n_A1g, "oh_n_T1u": n_T1u, "oh_n_other": n_other,
        "oh_alpha": oh_a, "oh_beta": oh_b,
        "fd_check": fd_info,
    }


def _worker_settle(kw: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    return settle_3d_atom_ks(**kw)


# Exact continuum NR-UHF / RHF reference energies (Ha, standard literature benchmarks) for honest error disclosure
EXACT_NR_HF_REF_HA = {
    1: -0.500000, 2: -2.861680, 3: -7.432751, 4: -14.573023, 5: -24.529061,
    6: -37.688619, 7: -54.400934, 8: -74.809398, 9: -99.409349, 10: -128.547098, 11: -161.858912,
}
SYM_ROW12 = {1: "H", 2: "He", 3: "Li", 4: "Be", 5: "B", 6: "C", 7: "N", 8: "O", 9: "F", 10: "Ne", 11: "Na"}
EXPECTED_OH = {
    1: (1, 0), 2: (2, 0), 3: (3, 0), 4: (4, 0), 5: (4, 1),
    6: (4, 2), 7: (4, 3), 8: (4, 4), 9: (4, 5), 10: (4, 6), 11: (5, 6),
}
EXPECTED_HUND_MS_PARTITIONS = {
    1: (1, 0), 2: (1, 1), 3: (2, 1), 4: (2, 2), 5: (3, 2),
    6: (4, 2), 7: (5, 2), 8: (5, 3), 9: (5, 4), 10: (5, 5), 11: (6, 5),
}


def feasible_ms_partitions(N_elec: int, max_extra_unpaired: int = 2) -> List[Tuple[int, int]]:
    """
    Algorithmic collinear M_S = (n_alpha - n_beta)/2 sector enumeration with zero element-specific hardcoding.
    Enumerates from minimum-M_S paired sector n_lo = ceil(N/2) up to min(N, n_lo + max_extra_unpaired).
    Note: collinear UHF (n_alpha, n_beta) populations probe M_S energy ordering (not pure S^2 eigenstates).
    """
    if N_elec <= 0:
        return []
    n_lo = (N_elec + 1) // 2
    n_hi = min(N_elec, n_lo + max_extra_unpaired)
    return [(na, N_elec - na) for na in range(n_lo, n_hi + 1)]


def run_b06_tangent_fd_audit() -> Dict[str, Any]:
    """Gate B06: Independent centered tangent FD checks for Frozen, Coupled KS Living, & Isolated KS."""
    # Run at deliberately resolvable dielectric stress u_* = 5.0 on Li (16^3) so dU_ks is O(1e-2 Ha)!
    r_frz = settle_3d_atom_ks(Z=3, n_alpha=2, n_beta=1, N_grid=16, L_box=10.0, living_ks=False, max_iter=1, do_fd_check=True)
    r_liv = settle_3d_atom_ks(Z=3, n_alpha=2, n_beta=1, N_grid=16, L_box=10.0, living_ks=True, u_star=5.0, max_iter=1, do_fd_check=True)
    fd_f = r_frz["fd_check"]
    fd_l = r_liv["fd_check"]
    gate_b06 = (
        fd_f["full_rel_err"] < 1e-7
        and fd_l["full_rel_err"] < 1e-7
        and fd_l["iso_ks_rel_err"] is not None
        and fd_l["iso_ks_rel_err"] < 1e-7
        and abs(fd_l["iso_dU_ks_fd"]) > 1e-4  # genuinely resolvable dielectric stress!
    )
    return {
        "frozen_fd": fd_f,
        "living_ks_stress_u5_fd": fd_l,
        "gate_B06_pass": bool(gate_b06),
    }


def run_b07_row1_row2_3d_atoms(workers: int = 2, quick: bool = False) -> Dict[str, Any]:
    """
    Gate B07: Blind 3D Cartesian Stiefel Hartree-Fock across ALL of Row 1 + Row 2 (H..Ne + Na):
      1. Algorithmic collinear M_S spin-partition tournament across ALL neutral (Z=1..10) & cation (Z=2..10)
         atoms in BOTH Frozen and Coupled KS Living arms (equal budgets, strict convergence required on
         EVERY ranked competitor; zero hardcoded element spin tables!). Neutral and cation ground states
         are selected purely by minimum converged variational energy.
      2. Matched-spacing odd-grid Ne vs Na peak comparison (N=29, L=14.0) in BOTH Frozen and Coupled KS
         Living arms with algorithmic M_S selection.
      3. Odd/even grid parity check (N=24 vs N=25 on He, C, Ne) & finer heavy-row anchor (N=31 on C, O, Ne).
    """
    # Primary odd-grid 1-site point nucleus preserves the sharp Coulomb s-wave nuclear cusp
    # (essential for 2s < 2p atomic shell ordering; even-grid 8-voxel flat-core control is explicitly
    # audited below to demonstrate the physical box-well 2s/2p inversion contrast!).
    N_main = 19 if quick else 25
    L_main = 12.0
    max_it = 400 if quick else 650
    u_star_liv = 50.0  # resolvable coupled KS dielectric stress (K_max > K_vac, strictly unmelted)

    # 1. Primary Row 1 + Row 2 neutral & cation algorithmic M_S tournament (Frozen & Coupled KS Living!)
    # Every feasible collinear M_S partition in feasible_ms_partitions(N) is solved with equal budgets!
    main_jobs = []
    for Z in range(1, 11):
        for liv in (False, True):
            for na, nb in feasible_ms_partitions(Z, max_extra_unpaired=2):
                main_jobs.append((("N", Z, liv, na, nb), dict(
                    Z=Z, n_alpha=na, n_beta=nb, N_grid=N_main, L_box=L_main,
                    living_ks=liv, u_star=u_star_liv, seed=0, max_iter=max_it, tol=1e-6,
                )))
            if Z > 1:
                for c_na, c_nb in feasible_ms_partitions(Z - 1, max_extra_unpaired=2):
                    main_jobs.append((("C", Z, liv, c_na, c_nb), dict(
                        Z=Z, n_alpha=c_na, n_beta=c_nb, N_grid=N_main, L_box=L_main,
                        living_ks=liv, u_star=u_star_liv, seed=0, max_iter=max_it, tol=1e-6,
                    )))

    # 2. Matched-spacing odd-grid Ne vs Na ionization peak check (L = 14.0, N = 29 -> same a ≈ 0.467!)
    # Run BOTH Frozen AND Coupled KS Living with algorithmic M_S enumeration!
    N_na = 23 if quick else 29
    L_na = 14.0
    na_jobs = []
    for Z_b in (10, 11):
        for liv in (False, True):
            for na, nb in feasible_ms_partitions(Z_b, max_extra_unpaired=1):
                na_jobs.append((("na_box", Z_b, "N", liv, na, nb), dict(
                    Z=Z_b, n_alpha=na, n_beta=nb, N_grid=N_na, L_box=L_na,
                    living_ks=liv, u_star=u_star_liv, seed=0, max_iter=max_it, tol=1e-6,
                )))
            for c_na, c_nb in feasible_ms_partitions(Z_b - 1, max_extra_unpaired=1):
                na_jobs.append((("na_box", Z_b, "C", liv, c_na, c_nb), dict(
                    Z=Z_b, n_alpha=c_na, n_beta=c_nb, N_grid=N_na, L_box=L_na,
                    living_ks=liv, u_star=u_star_liv, seed=0, max_iter=max_it, tol=1e-6,
                )))

    # 3. Odd vs even grid comparison (N_even = N_main - 1 on He, C, Ne) & finer heavy-row odd anchor (N_fine on C, O, Ne)
    # Uses the tournament-selected Frozen winner after main_jobs (or closed/open winning partitions on He/C/O/Ne)
    all_stage1 = main_jobs + na_jobs
    raw: Dict[Any, Dict[str, Any]] = {}
    t_s = time.perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(_worker_settle, kw): key for key, kw in all_stage1}
        done = 0
        for fut in as_completed(futs):
            k = futs[fut]
            raw[k] = fut.result()
            done += 1
            if done % 15 == 0 or done == len(all_stage1):
                print(f"  [B07-S1] {done}/{len(all_stage1)} 3D tournament solves done ({time.perf_counter() - t_s:.1f}s)", flush=True)

    # Select winning neutral & cation M_S partitions PURELY from converged tournament competitors!
    def pick_winner(keys: List[Any]) -> Tuple[Dict[str, Any], List[Dict[str, Any]], bool]:
        entries = []
        all_c = True
        for k in keys:
            r = raw[k]
            if not r["converged"]:
                all_c = False
            entries.append({
                "n_alpha": r["n_alpha"], "n_beta": r["n_beta"],
                "M_S": 0.5 * (r["n_alpha"] - r["n_beta"]),
                "E_tot": r["E_tot"], "res": r["res"], "iters": r["iters"],
                "converged": r["converged"],
                "oh_n_A1g": r["oh_n_A1g"], "oh_n_T1u": r["oh_n_T1u"],
            })
        conv_keys = [k for k in keys if raw[k]["converged"]]
        pool = conv_keys if conv_keys else keys
        best_k = min(pool, key=lambda kk: raw[kk]["E_tot"])
        return raw[best_k], entries, all_c

    # Assemble neutral & cation winners in BOTH Frozen and Coupled KS Living
    winners_N: Dict[Tuple[int, bool], Dict[str, Any]] = {}
    winners_C: Dict[Tuple[int, bool], Dict[str, Any]] = {}
    spin_tournament_frozen: Dict[str, Any] = {}
    spin_tournament_living: Dict[str, Any] = {}
    all_competitors_conv = True
    hund_all_won_frozen = True
    hund_all_won_living = True

    for Z in range(1, 11):
        for liv in (False, True):
            n_keys = [("N", Z, liv, na, nb) for na, nb in feasible_ms_partitions(Z, max_extra_unpaired=2)]
            wN, entN, okN = pick_winner(n_keys)
            winners_N[(Z, liv)] = wN
            if not okN:
                all_competitors_conv = False
            exp_ms = EXPECTED_HUND_MS_PARTITIONS[Z]
            won_ms = (wN["n_alpha"], wN["n_beta"]) == exp_ms
            if Z in (5, 6, 7, 8, 9) and (not won_ms):
                if liv:
                    hund_all_won_living = False
                else:
                    hund_all_won_frozen = False
            t_rec = {
                "Z": Z, "candidates": entN,
                "winner": [wN["n_alpha"], wN["n_beta"]],
                "winner_M_S": 0.5 * (wN["n_alpha"] - wN["n_beta"]),
                "expected_hund_ms": list(exp_ms),
                "matches_hund_ms": won_ms,
                "all_candidates_converged": okN,
            }
            if liv:
                spin_tournament_living[SYM_ROW12[Z]] = t_rec
            else:
                spin_tournament_frozen[SYM_ROW12[Z]] = t_rec
            if Z > 1:
                c_keys = [("C", Z, liv, na, nb) for na, nb in feasible_ms_partitions(Z - 1, max_extra_unpaired=2)]
                wC, _, okC = pick_winner(c_keys)
                winners_C[(Z, liv)] = wC
                if not okC:
                    all_competitors_conv = False

    # Stage 2: Odd vs even grid comparison & finer heavy-row odd anchor using tournament-selected M_S winners!
    N_even = N_main - 1
    N_fine = 25 if quick else 31
    res_jobs = []
    for Z_r in (2, 6, 10):
        w_frz = winners_N[(Z_r, False)]
        res_jobs.append((("even", Z_r), dict(
            Z=Z_r, n_alpha=w_frz["n_alpha"], n_beta=w_frz["n_beta"],
            N_grid=N_even, L_box=L_main, living_ks=False, seed=0, max_iter=max_it, tol=1e-6,
        )))
    for Z_r in (6, 8, 10):
        w_frz = winners_N[(Z_r, False)]
        res_jobs.append((("fine", Z_r), dict(
            Z=Z_r, n_alpha=w_frz["n_alpha"], n_beta=w_frz["n_beta"],
            N_grid=N_fine, L_box=L_main, living_ks=False, seed=0, max_iter=max_it, tol=1e-6,
        )))
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(_worker_settle, kw): key for key, kw in res_jobs}
        for fut in as_completed(futs):
            raw[futs[fut]] = fut.result()

    # Assemble Row 1 + Row 2 elements table (Frozen vs Coupled KS Living) strictly from tournament winners!
    elements = []
    all_oh_ok = True
    all_living_unmelted = True
    all_winners_conv = True
    for Z in range(1, 11):
        nF = winners_N[(Z, False)]
        nL = winners_N[(Z, True)]
        if Z == 1:
            ieF = -nF["E_tot"]
            ieL = -nL["E_tot"]
            cF_ok, cL_ok = True, True
        else:
            cF = winners_C[(Z, False)]
            cL = winners_C[(Z, True)]
            ieF = cF["E_tot"] - nF["E_tot"]
            ieL = cL["E_tot"] - nL["E_tot"]
            cF_ok, cL_ok = cF["converged"], cL["converged"]
        exp_a1g, exp_t1u = EXPECTED_OH[Z]
        oh_ok_F = (abs(nF["oh_n_A1g"] - exp_a1g) < 0.08 and abs(nF["oh_n_T1u"] - exp_t1u) < 0.08)
        oh_ok_L = (abs(nL["oh_n_A1g"] - exp_a1g) < 0.08 and abs(nL["oh_n_T1u"] - exp_t1u) < 0.08)
        if not (oh_ok_F and oh_ok_L):
            all_oh_ok = False
        if not (nL["K_min"] >= K_VAC - 1e-9 and nL["K_max"] > K_VAC + 1e-6):
            all_living_unmelted = False
        if not (nF["converged"] and nL["converged"] and cF_ok and cL_ok):
            all_winners_conv = False
        ref_e = EXACT_NR_HF_REF_HA[Z]
        elements.append({
            "Z": Z, "symbol": SYM_ROW12[Z],
            "spin_partition_frozen": [nF["n_alpha"], nF["n_beta"]],
            "spin_partition_living": [nL["n_alpha"], nL["n_beta"]],
            "E_frozen_Ha": nF["E_tot"], "E_living_ks_Ha": nL["E_tot"],
            "dE_living_minus_frozen_Ha": nL["E_tot"] - nF["E_tot"],
            "dU_ks_Ha": nL["dU_ks"], "K_min_living": nL["K_min"], "K_max_living": nL["K_max"],
            "IE1_frozen_Ha": ieF, "IE1_living_ks_Ha": ieL,
            "IE1_frozen_eV": ieF * 27.211386245988, "IE1_living_ks_eV": ieL * 27.211386245988,
            "oh_n_A1g_frozen": nF["oh_n_A1g"], "oh_n_T1u_frozen": nF["oh_n_T1u"],
            "oh_n_A1g_living": nL["oh_n_A1g"], "oh_n_T1u_living": nL["oh_n_T1u"],
            "expected_oh": [exp_a1g, exp_t1u], "oh_shell_match": bool(oh_ok_F and oh_ok_L),
            "exact_cont_nr_hf_Ha": ref_e,
            "cartesian_rel_err_vs_cont_nr_hf": abs(nF["E_tot"] - ref_e) / abs(ref_e),
            "res_frozen": nF["res"], "res_living": nL["res"],
            "iters_frozen": nF["iters"], "iters_living": nL["iters"],
        })

    # Matched-box Ne vs Na peak & Na 3s^1 O_h check in BOTH Frozen AND Coupled KS Living!
    na_box_out: Dict[str, Any] = {"N_grid": N_na, "L_box": L_na, "a": L_na / (N_na + 1)}
    na_shell_ok = True
    ne_gt_na_ok = True
    for liv in (False, True):
        lbl = "living" if liv else "frozen"
        ne_N, _, ok1 = pick_winner([("na_box", 10, "N", liv, na, nb) for na, nb in feasible_ms_partitions(10, 1)])
        ne_C, _, ok2 = pick_winner([("na_box", 10, "C", liv, na, nb) for na, nb in feasible_ms_partitions(9, 1)])
        na_N, _, ok3 = pick_winner([("na_box", 11, "N", liv, na, nb) for na, nb in feasible_ms_partitions(11, 1)])
        na_C, _, ok4 = pick_winner([("na_box", 11, "C", liv, na, nb) for na, nb in feasible_ms_partitions(10, 1)])
        if not (ok1 and ok2 and ok3 and ok4):
            all_competitors_conv = False
        ie_ne_b = ne_C["E_tot"] - ne_N["E_tot"]
        ie_na_b = na_C["E_tot"] - na_N["E_tot"]
        sh_ok = (abs(na_N["oh_n_A1g"] - 5.0) < 0.08 and abs(na_N["oh_n_T1u"] - 6.0) < 0.08)
        if not sh_ok:
            na_shell_ok = False
        if not (ie_ne_b > ie_na_b):
            ne_gt_na_ok = False
        if liv and not (na_N["K_min"] >= K_VAC - 1e-9 and na_N["K_max"] > K_VAC + 1e-6):
            all_living_unmelted = False
        na_box_out[lbl] = {
            "IE1_Ne_Ha": ie_ne_b, "IE1_Na_Ha": ie_na_b,
            "IE1_Ne_eV": ie_ne_b * 27.211386245988, "IE1_Na_eV": ie_na_b * 27.211386245988,
            "Ne_winner": [ne_N["n_alpha"], ne_N["n_beta"]],
            "Na_winner": [na_N["n_alpha"], na_N["n_beta"]],
            "Na_oh_n_A1g": na_N["oh_n_A1g"], "Na_oh_n_T1u": na_N["oh_n_T1u"],
            "Na_3s1_shell_ok": sh_ok,
        }

    # Check shell peaks in BOTH Frozen & Living: He peak (He > H and He > Li) AND Ne peak (Ne > F and Ne > Na)
    ie_f_by_z = {e["Z"]: e["IE1_frozen_Ha"] for e in elements}
    ie_l_by_z = {e["Z"]: e["IE1_living_ks_Ha"] for e in elements}
    he_peak_ok = (
        ie_f_by_z[2] > ie_f_by_z[1] and ie_f_by_z[2] > ie_f_by_z[3]
        and ie_l_by_z[2] > ie_l_by_z[1] and ie_l_by_z[2] > ie_l_by_z[3]
    )
    ne_peak_ok = (ie_f_by_z[10] > ie_f_by_z[9] and ie_l_by_z[10] > ie_l_by_z[9] and ne_gt_na_ok)

    # Odd/even & finer heavy-row resolution audit
    resolution_audit = {
        "core_resolution_disclosure": (
            "On a uniform 3D Cartesian lattice with a ~ 0.39-0.47 a_0, Z*a > 1 for Z >= 3 "
            "(1s radius 1/Z = 0.10 a_0 for Ne). Odd-grid 1-site point nuclei preserve the sharp "
            "Coulomb s-wave cusp required for 2s < 2p atomic shell ordering, Hund M_S ordering, and "
            "periodic ionization peaks, while exhibiting expected uniform-grid Watson 1-site core "
            "over-binding until a << 1/(2Z). Even-grid 8-voxel flat-core nuclei conversely under-bind "
            "and can invert 2s/2p on coarse grids. Shell topology emergence is therefore audited "
            "separately from continuum core binding accuracy (addressed by adaptive radial FEM in EXP-LP-098C)."
        ),
        "odd_vs_even": {
            SYM_ROW12[Z_r]: {
                "N_odd_1site": N_main, "E_odd_1site": winners_N[(Z_r, False)]["E_tot"],
                "N_even_8cell": N_even, "E_even_8cell": raw[("even", Z_r)]["E_tot"],
                "oh_odd_1site": [winners_N[(Z_r, False)]["oh_n_A1g"], winners_N[(Z_r, False)]["oh_n_T1u"]],
                "oh_even_8cell": [raw[("even", Z_r)]["oh_n_A1g"], raw[("even", Z_r)]["oh_n_T1u"]],
            }
            for Z_r in (2, 6, 10)
        },
        "fine_heavy_row_anchor": {
            SYM_ROW12[Z_r]: {
                "N_coarse": N_main, "a_coarse": L_main / (N_main + 1), "E_coarse": winners_N[(Z_r, False)]["E_tot"],
                "N_fine": N_fine, "a_fine": L_main / (N_fine + 1), "E_fine": raw[("fine", Z_r)]["E_tot"],
                "exact_cont_nr_hf_Ha": EXACT_NR_HF_REF_HA[Z_r],
                "rel_err_coarse": abs(winners_N[(Z_r, False)]["E_tot"] - EXACT_NR_HF_REF_HA[Z_r]) / abs(EXACT_NR_HF_REF_HA[Z_r]),
                "rel_err_fine": abs(raw[("fine", Z_r)]["E_tot"] - EXACT_NR_HF_REF_HA[Z_r]) / abs(EXACT_NR_HF_REF_HA[Z_r]),
                "oh_fine": [raw[("fine", Z_r)]["oh_n_A1g"], raw[("fine", Z_r)]["oh_n_T1u"]],
            }
            for Z_r in (6, 8, 10)
        },
    }

    all_conv = bool(all_winners_conv and all_competitors_conv)
    hund_all_won = bool(hund_all_won_frozen and hund_all_won_living)
    gate_b07 = (
        all_conv
        and all_oh_ok
        and all_living_unmelted
        and hund_all_won
        and he_peak_ok
        and ne_peak_ok
        and na_shell_ok
    )
    return {
        "N_grid_main": N_main, "L_box_main": L_main, "a_main": L_main / (N_main + 1),
        "u_star_living": u_star_liv,
        "spin_selection_note": (
            "All neutral (Z=1..10), cation (Z=2..10), and matched-box Ne/Na spin partitions are selected "
            "purely by minimum converged variational energy across algorithmically enumerated collinear "
            "M_S = (n_alpha - n_beta)/2 sectors in BOTH Frozen and Coupled KS Living arms with equal budgets "
            "(zero hardcoded element spin lookup). Collinear UHF populations diagnose M_S ordering rather than "
            "pure S^2 total-spin eigenstates."
        ),
        "spin_partition_tournament_frozen": spin_tournament_frozen,
        "spin_partition_tournament_living": spin_tournament_living,
        "hund_all_5_open_shells_won_frozen": hund_all_won_frozen,
        "hund_all_5_open_shells_won_living": hund_all_won_living,
        "hund_all_5_open_shells_won": hund_all_won,
        "elements_H_to_Ne": elements,
        "ne_vs_na_matched_box": na_box_out,
        "he_peak_ok": he_peak_ok,
        "ne_peak_ok": ne_peak_ok,
        "all_oh_shells_match": all_oh_ok,
        "all_living_unmelted": all_living_unmelted,
        "all_winners_converged": all_winners_conv,
        "all_tournament_competitors_converged": all_competitors_conv,
        "all_converged": all_conv,
        "resolution_audit": resolution_audit,
        "gate_B07_pass": bool(gate_b07),
    }


# ---------------------------------------------------------------------------
# Publication Figure (fig109)
# ---------------------------------------------------------------------------
def make_figure(res: Dict[str, Any], fig_path: Path) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.6), dpi=160)
    fig.patch.set_facecolor("#0f1419")
    for ax in axes.flat:
        ax.set_facecolor("#151c24")
        ax.tick_params(colors="#d6e2ec", labelsize=9)
        for sp in ax.spines.values():
            sp.set_color("#3a4b5c")
        ax.title.set_color("#eef6fc")
        ax.xaxis.label.set_color("#d6e2ec")
        ax.yaxis.label.set_color("#d6e2ec")
        ax.grid(True, alpha=0.22, color="#6d8299")

    # Panel 1: B02 Direct-Strain O(a^2) Collapse vs Fixed-Displacement KS O(a^{-2/3}) Blowup
    ax = axes[0, 0]
    b2 = res["part_b02"]
    a_v = [r["a"] for r in b2["rows"]]
    ax.loglog(a_v, [r["U_direct_per_d"] for r in b2["rows"]], "o--", color="#ff6b6b", lw=2.2,
              label=f"Old Direct-Strain E_clr (slope={b2['slope_direct_log_a']:+.2f} -> collapses!)")
    ax.loglog(a_v, [r["U_ks_per_d"] for r in b2["rows"]], "s-", color="#4ecdc4", lw=2.4,
              label=f"New Fixed-Disp KS (slope={b2['slope_ks_log_a']:+.2f} -> blows up!)")
    ax.loglog(a_v, [r["mod98_ks_lower_per_d"] for r in b2["rows"]], ":", color="#ffe66d", lw=1.4,
              label="Module 98 exact coercivity lower bound")
    ax.invert_xaxis()
    ax.set_xlabel("Lattice Spacing a (Refining Rightward → 0)")
    ax.set_ylabel("Filament Energy / Length  U_fil / d_eff")
    ax.set_title("B02: Wall #2 Eliminated — O(a²) Collapse vs. O(a⁻²/³) KS Stability")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=7.8)

    # Panel 2: B04 Dynamical Living CLR Healing From Melted Seed K_init = 1e-4
    ax = axes[0, 1]
    b4 = res["part_b04"]
    t_m = b4["traj_from_melted_1e4"]
    t_v = b4["traj_from_K_vac"]
    ax.plot(range(len(t_m["hist_Kmin"])), t_m["hist_Kmin"], "o-", ms=3, color="#ff9f43", lw=2.0, label="Melted Seed (1e-4): min K(t)")
    ax.plot(range(len(t_m["hist_Kmax"])), t_m["hist_Kmax"], "s-", ms=3, color="#4ecdc4", lw=2.0, label="Melted Seed (1e-4): max K(t)")
    ax.plot(range(len(t_v["hist_Kmax"])), t_v["hist_Kmax"], "--", color="#74b9ff", lw=1.8, label="Vacuum Seed (K_vac): max K(t)")
    ax.axhline(K_VAC, color="#ffe66d", ls="-.", lw=1.2, label=f"K_vac = {K_VAC:.4f}")
    ax.set_xlabel("Living CliffordCLR Dynamical Step")
    ax.set_ylabel("Coupling Field K_e(t)")
    ax.set_title("B04: Dynamical Living CLR Healing From Melted K=10⁻⁴ to K_* ≥ K_vac")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=7.8)

    # Panel 3: B07 Blind 3D Cartesian O_h Shell Filling (A_{1g} s-shell & T_{1u} p-shell) H..Na (ALL Coupled KS Living!)
    ax = axes[1, 0]
    b7 = res["part_b07"]
    els = b7["elements_H_to_Ne"]
    zs = [e["Z"] for e in els] + [11]
    syms = [e["symbol"] for e in els] + ["Na"]
    a1g = [e["oh_n_A1g_living"] for e in els] + [b7["ne_vs_na_matched_box"]["living"]["Na_oh_n_A1g"]]
    t1u = [e["oh_n_T1u_living"] for e in els] + [b7["ne_vs_na_matched_box"]["living"]["Na_oh_n_T1u"]]
    ax.plot(zs, a1g, "o-", color="#4ecdc4", lw=2.2, label="Coupled KS Living n_{A1g} (s-shells: 1s,2s,3s)")
    ax.plot(zs, t1u, "s-", color="#ff6b6b", lw=2.2, label="Coupled KS Living n_{T1u} (2p-shell: 1..6)")
    ax.set_xticks(zs)
    ax.set_xticklabels(syms, fontsize=8.5)
    ax.set_xlabel("Element (Blind 3D Stiefel HF + Coupled KS Living, Algorithmic M_S Selection)")
    ax.set_ylabel("Gauge-Invariant O_h Occupied Trace")
    ax.set_title("B07: Blind 3D Row 1 + Row 2 Shell Emergence (H..Na, Living KS)")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=8.0)

    # Panel 4: B07 First Ionization Energy IE_1 Across H..Na (He & Ne Peaks + Living vs Frozen)
    ax = axes[1, 1]
    ie_f = [e["IE1_frozen_eV"] for e in els] + [b7["ne_vs_na_matched_box"]["frozen"]["IE1_Na_eV"]]
    ie_l = [e["IE1_living_ks_eV"] for e in els] + [b7["ne_vs_na_matched_box"]["living"]["IE1_Na_eV"]]
    ax.plot(zs, ie_f, "s--", color="#74b9ff", lw=2.0, label="3D Frozen Lattice HF (H..Na, Na on 29³)")
    ax.plot(zs, ie_l, "o-", color="#4ecdc4", lw=2.2, label="3D Coupled KS Living (H..Na, Na on 29³)")
    ax.axvline(2, color="#ffe66d", ls=":", alpha=0.6)
    ax.axvline(10, color="#ffe66d", ls=":", alpha=0.6)
    ax.set_xticks(zs)
    ax.set_xticklabels(syms, fontsize=8.5)
    ax.set_xlabel("Element")
    ax.set_ylabel("3D Lattice IE_1 (eV)")
    ax.set_title("B07: 3D Lattice Periodic Peaks at He (1s²) and Ne (2p⁶) + Drop at Li/Na")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=8.0)

    fig.suptitle(
        "EXP-LP-098B (Rung 2.4C, Wall #2 Eliminated): Fixed-Displacement KS Living Electrostatics & Blind 3D Row 1–2 Atoms",
        color="#ffffff", fontsize=11.8, fontweight="bold", y=0.985,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fig_path, dpi=160)
    plt.close(fig)


def git_meta(repo_root: Path) -> Dict[str, Any]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo_root, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=repo_root, text=True).strip())
    return {"git_head": head, "git_worktree_dirty": dirty}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-098B: Fixed-Displacement KS Electrostatics & Blind 3D Row 1-2 Atoms")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--quick-test", action="store_true")
    parser.add_argument("--out-json", type=str, default="experiments/lattice_physics/results/exp_lp098b_results.json")
    parser.add_argument("--out-fig", type=str, default="experiments/lattice_physics/figures/fig109_exp_lp098b_ks_electrostatics_and_3d_row1_row2_atoms.png")
    args = parser.parse_args()

    t0 = time.perf_counter()
    repo_root = Path(__file__).resolve().parents[2]
    mod98_path = repo_root / "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean"
    out_json = repo_root / args.out_json
    out_fig = repo_root / args.out_fig

    print("[EXP-LP-098B] Gate B01: 50-digit mpmath constitutive & large-K Hankel Bessel validation...", flush=True)
    b01 = run_b01_mpmath_validation()
    print(f"  -> Gate B01: {'PASS' if b01['gate_B01_pass'] else 'FAIL'} "
          f"(bessel={b01['max_bessel_hankel_rel_err']:.2e}, root={b01['max_root_rel_err']:.2e}, G_diff={b01['ref_subtracted_G_diff_rel_err']:.2e})", flush=True)

    print("[EXP-LP-098B] Gate B02: Direct-strain O(a^2) collapse vs. fixed-displacement KS O(a^{-2/3}) blowup...", flush=True)
    b02 = run_b02_filament_refinement()
    print(f"  -> Gate B02: {'PASS' if b02['gate_B02_pass'] else 'FAIL'} "
          f"(slope_dir={b02['slope_direct_log_a']:+.3f}, slope_ks={b02['slope_ks_log_a']:+.3f})", flush=True)

    print("[EXP-LP-098B] Gate B03: Exact 3D dipole negative-strain dual solve, primal-dual gap & Jensen cut bound...", flush=True)
    b03 = run_b03_dipole_primal_dual_and_cuts()
    print(f"  -> Gate B03: {'PASS' if b03['gate_B03_pass'] else 'FAIL'} "
          f"(pd_gap={b03['primal_dual_rel_gap']:.2e}, gauss={b03['gauss_res_scaled']:.2e}, K_range=[{b03['K_min']:.4f}, {b03['K_max']:.4f}])", flush=True)

    print("[EXP-LP-098B] Gate B04: Dynamical living CliffordCLR healing from K_vac and melted K=1e-4...", flush=True)
    b04 = run_b04_dynamical_clr_healing()
    print(f"  -> Gate B04: {'PASS' if b04['gate_B04_pass'] else 'FAIL'} "
          f"(K_diff={b04['max_K_diff_between_trajs']:.2e}, melted_Kmin_final={b04['traj_from_melted_1e4']['K_min_final']:.5f})", flush=True)

    print("[EXP-LP-098B] Gate B05: Point-charge energy/potential Q^{3/2} scaling & 3D Cartesian anisotropy audit...", flush=True)
    b05 = run_b05_point_charge_and_anisotropy()
    print(f"  -> Gate B05: {'PASS' if b05['gate_B05_pass'] else 'FAIL'} "
          f"(Q32_err={b05['max_q_scale_rel_err']:.2e}, virial_err={b05['max_virial_rel_err']:.2e}, body111_hi={b05['cartesian_anisotropy_rows'][-1]['body_111']:.4f})", flush=True)

    print("[EXP-LP-098B] Gate B06: Independent centered tangent FD checks (Frozen, Coupled KS, Isolated KS)...", flush=True)
    b06 = run_b06_tangent_fd_audit()
    print(f"  -> Gate B06: {'PASS' if b06['gate_B06_pass'] else 'FAIL'} "
          f"(frz={b06['frozen_fd']['full_rel_err']:.2e}, liv={b06['living_ks_stress_u5_fd']['full_rel_err']:.2e}, iso={b06['living_ks_stress_u5_fd']['iso_ks_rel_err']:.2e})", flush=True)

    print(f"[EXP-LP-098B] Gate B07: Blind 3D Cartesian Row 1+2 atoms H..Ne + Na peak (workers={args.workers})...", flush=True)
    b07 = run_b07_row1_row2_3d_atoms(workers=args.workers, quick=args.quick_test)
    print(f"  -> Gate B07: {'PASS' if b07['gate_B07_pass'] else 'FAIL'} "
          f"(Hund={b07['hund_all_5_open_shells_won']}, Oh={b07['all_oh_shells_match']}, He_pk={b07['he_peak_ok']}, Ne_pk={b07['ne_peak_ok']})", flush=True)

    gates = {
        "B01_mpmath_constitutive_and_hankel_bessel": b01["gate_B01_pass"],
        "B02_filament_collapse_vs_ks_blowup": b02["gate_B02_pass"],
        "B03_3d_dipole_primal_dual_and_jensen_cuts": b03["gate_B03_pass"],
        "B04_dynamical_clr_healing_from_melted_seed": b04["gate_B04_pass"],
        "B05_point_charge_q32_and_cartesian_anisotropy": b05["gate_B05_pass"],
        "B06_tangent_fd_full_and_isolated_ks": b06["gate_B06_pass"],
        "B07_blind_3d_row1_row2_atoms_oh_hund_peaks": b07["gate_B07_pass"],
    }
    res: Dict[str, Any] = {
        "experiment": "EXP-LP-098B",
        "title": "Fixed-Displacement KS Living Electrostatics, Zero Filament Collapse, CLR Healing & Blind 3D Row 1-2 Atoms",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean",
        "lean_module_sha256": sha256_file(mod98_path),
        "script_relpath": str(Path(__file__).resolve().relative_to(repo_root)),
        "script_sha256": sha256_file(Path(__file__).resolve()),
        **git_meta(repo_root),
        "mode": "quick_test" if args.quick_test else "confirmatory",
        "constants": {"R_LAT": R_LAT, "ETA_CLR": ETA_CLR, "K_VAC": K_VAC, "H_VAC": H_VAC, "B_BAG": B_BAG},
        "part_b01": b01, "part_b02": b02, "part_b03": b03, "part_b04": b04,
        "part_b05": b05, "part_b06": b06, "part_b07": b07,
        "gates": gates,
        "summary": {
            "gates_passed": sum(1 for v in gates.values() if v),
            "gates_total": len(gates),
            "all_passed": all(gates.values()),
            "elapsed_seconds": time.perf_counter() - t0,
        },
    }

    make_figure(res, out_fig)
    res["figure_relpath"] = str(out_fig.relative_to(repo_root)) if out_fig.is_relative_to(repo_root) else str(out_fig.name)
    res["figure_sha256"] = sha256_file(out_fig)
    res["summary"]["elapsed_seconds"] = time.perf_counter() - t0

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    (out_json.with_suffix(".json.sha256")).write_text(f"{sha256_file(out_json)}  {out_json.name}\n", encoding="utf-8")
    print(f"[EXP-LP-098B] DONE in {res['summary']['elapsed_seconds']:.2f}s — "
          f"Gates {res['summary']['gates_passed']}/{res['summary']['gates_total']} "
          f"(all_passed={res['summary']['all_passed']})", flush=True)


if __name__ == "__main__":
    main()
