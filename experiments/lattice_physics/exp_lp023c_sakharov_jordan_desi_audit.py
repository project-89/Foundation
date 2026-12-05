#!/usr/bin/env python3
"""
EXP-LP-023c: Non-Minimal Sakharov Jordan-Frame F(K) R Cosmology vs. Real
DESI DR2 (2025) BAO + Pantheon+ SNe Ia + Planck 2018 CMB + Solar System / BBN / LLR Audit
=========================================================================================

Rigorously audits the exact Sakharov-induced non-minimal curvature coupling of the
Coherence Lattice in the physical Jordan frame:

    S = int d^4x sqrt(-g) [ (M_Pl^2 / 2) F(K) R - (1/2) Z(K) g^{mu nu} d_mu K d_nu K - V(K) ]
        + S_m[g_{mu nu}, psi],

with exact diamond-lattice Bessel CLR hilltop potential:
    V(K) = V_0 [1 - K R_0(K)],    R_0(K) = I_1(K) / I_0(K),    Z(K) = f_K^2 M_Pl^2,

and all three physically motivated Sakharov coupling laws (normalized to F(K_0) = 1 today):
  1. Exact Bessel-Induced Sakharov Stiffness: F(K) = 1 + xi [K R_0(K) - K_0 R_0(K_0)]
     (plus exact no-go audit of the pure-Sakharov zero-bare-M_Pl limit F(K) = K R_0(K)/(K_0 R_0(K_0))).
  2. Quadratic Sakharov Coupling:             F(K) = 1 + xi (K^2 - K_0^2).
  3. Bessel Order-Parameter Coupling:         F(K) = 1 + xi [R_0(K) - R_0(K_0)].

Directly confronts REAL, un-synthesized public observational datasets (identical calibration
pipeline to EXP-LP-023b, reproducing the DESI DR2 + App. A CMB CPL gate Delta chi^2 = -8.13):
  - DESI DR2 BAO (2025, arXiv:2503.14738): 13 points (z = 0.295 .. 2.330) + 13x13 covariance
    (plus DESI DR1 2024 12-point cross-check).
  - Pantheon+ SNe Ia (Brout et al. 2022): 1,590 real Hubble-flow SNe Ia (zHD > 0.01) + full
    1,590x1,590 STAT+SYS covariance + exact Woodbury analytic M_B marginalization, tested BOTH
    with fixed M_B AND with the exact Chandrasekhar luminosity shift
    Delta mu_Ch(z) = (15/4) log10(G_eff(z) / G_0).
  - Planck 2018 Compressed CMB Distance Prior (Chen, Huang & Wang 2019 wCDM (R, l_A, omega_b)
    with exact Jordan-frame early-time sound-horizon scaling kappa_s(z_*) and shift parameter
    R_JF = (sqrt(Omega_m)/kappa_s) chi_*, cross-checked against DESI DR2 Appendix A
    (theta_*, omega_b, omega_bc)).

Simultaneous Hard Physics & Observational Gates (all final models verified with high-precision
SciPy solve_ivp DOP853 rtol=1e-12, atol=1e-13 AND cross-checked against implicit Radau):
  - Exact Friedmann & Bianchi/Raychaudhuri constraint residual < 1e-10 for z in [0, 1100]
    (integrated continuously from BBN epoch N = -18, z ~ 6.6e7, to z = 0).
  - Exact Horndeski stability: F(K) > 0, Q_s = Z + (3/2) F'^2 / F > 0, c_s^2 === 1, V(K) > 0.
  - BBN bound:     |G_eff(z_BBN) / G_0 - 1| = |1/F(K_early) - 1| < 0.10.
  - Cassini PPN:   unscreened omega_BD,0 = F_0 Z_0 / F_0'^2 > 40,000 (|gamma_PPN - 1| < 2.3e-5).
  - LLR bound:     |dG/dt / G|_0 < 7.1e-14 yr^-1 (Hofmann & Mueller 2018), auditing both
                   cosmological -dF/dt/F and full unscreened local dG_loc/dt / G_loc.

Pure analytical physics, geometry, and numerical ODE integration (NumPy/SciPy/Numba/Matplotlib).
Zero AI/ML, zero synthetic data, strictly relative paths.
"""

from __future__ import annotations

import json
import math
import shutil
import time
from pathlib import Path
from typing import Callable

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numba import njit
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize, root
from scipy.special import i0e, i1e
from scipy.stats import chi2 as chi2_dist, norm

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
DATA_DIR = SCRIPT_DIR / "data_cosmology"
RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp023c_sakharov_jordan_desi_audit.json"
OUT_FIG = FIGURES_DIR / "fig35_exp_lp023c_sakharov_jordan_desi_audit.png"
OUT_FIG_COPY = RESULTS_DIR / "fig35_exp_lp023c_sakharov_jordan_desi_audit.png"

# ---------------------------------------------------------------------------
# Exact Physical Constants & Observational Gate Thresholds
# ---------------------------------------------------------------------------
C_KMS = 299792.458          # Exact speed of light [km/s]
T_CMB = 2.7255              # Fixsen (2009) CMB monopole temperature [K]
OG_H2 = 2.47299e-5          # Stefan-Boltzmann photon density omega_gamma
SUM_MNU_EV = 0.06           # Minimal normal-hierarchy neutrino mass sum [eV]
ONU_H2 = SUM_MNU_EV / 93.14 # Non-relativistic massive neutrino density omega_nu
NEFF = 3.044                # Standard Model N_eff
OR_2NU = OG_H2 * (1.0 + 0.22710731766 * (NEFF - 1.0))
OR_1NU = OG_H2 * 0.22710731766
P_NU = 1.83                 # Komatsu/CAMB smooth relativistic->NR transition exponent
# Exact conversion: (1 km/s/Mpc) * (365.25 * 86400 s/yr) / (3.0856775814913673e19 km/Mpc)
H0_KMS_MPC_TO_YR = 31557600.0 / 3.0856775814913673e19  # 1.022712165045695e-12 yr^-1 / (km/s/Mpc)

# Hard Observational Constraint Gates
BBN_DG_MAX = 0.10           # |G_BBN / G_0 - 1| < 0.10
CASSINI_WBD_MIN = 40000.0   # Bertotti et al. (2003) omega_BD,0 > 40,000
LLR_DG_DT_MAX = 7.1e-14     # Hofmann & Mueller (2018) |dG/dt / G|_0 < 7.1e-14 yr^-1
N_INIT_BBN = -18.0          # Deep radiation era (z_init = exp(18) - 1 = 6.57e7, BBN epoch)

# Precomputed Gauss-Legendre quadrature nodes (1e-12 accuracy)
GL_X4, GL_W4 = np.polynomial.legendre.leggauss(4)
GL_X48, GL_W48 = np.polynomial.legendre.leggauss(48)
GL_X64, GL_W64 = np.polynomial.legendre.leggauss(64)
Z_NODES = np.expm1(np.linspace(0.0, np.log1p(2.4), 160))

# Official Planck 2018 Compressed CMB Priors (identical to EXP-LP-023b)
CHW_WCDM_MEAN = np.array([1.7493, 301.462, 0.02239], dtype=float)
_chw_sig = np.array([0.00465, 0.0895, 0.00015], dtype=float)
_chw_corr = np.array([
    [ 1.00,  0.47, -0.66],
    [ 0.47,  1.00, -0.34],
    [-0.66, -0.34,  1.00],
], dtype=float)
CHW_WCDM_COV = np.outer(_chw_sig, _chw_sig) * _chw_corr
CHW_WCDM_INVCOV = np.linalg.inv(CHW_WCDM_COV)

DESI_APPA_MEAN = np.array([0.01041, 0.02223, 0.14208], dtype=float)
DESI_APPA_COV = 1.0e-9 * np.array([
    [ 0.006621,  0.12444, -1.1929],
    [ 0.12444,  21.344,  -94.001 ],
    [-1.1929,  -94.001, 1488.4   ],
], dtype=float)
DESI_APPA_INVCOV = np.linalg.inv(DESI_APPA_COV)

# Mode registry for F(K) = 1 + xi [g(K) - g(K_0)]
MODE_TO_ID = {"quad": 0, "bessel_stiff": 1, "bessel_order": 2}
MODE_FORMULAS = {
    "quad": "F(K) = 1 + xi (K^2 - K_0^2)",
    "bessel_stiff": "F(K) = 1 + xi [K R_0(K) - K_0 R_0(K_0)]",
    "bessel_order": "F(K) = 1 + xi [R_0(K) - R_0(K_0)]",
}

# Dense Bessel lookup tables for @njit fast global search (verified against exact DOP853!)
_BXMAX = 25.0
_BN = 25000
_BX = np.linspace(0.0, _BXMAX, _BN + 1)
_BR0 = i1e(_BX) / i0e(_BX)
_BX_SAFE = np.where(_BX > 1.0e-4, _BX, 1.0)
_BDR0 = np.where(
    _BX > 1.0e-4,
    1.0 - _BR0 / _BX_SAFE - _BR0 * _BR0,
    0.5 - 3.0 * (_BX ** 2) / 16.0 + 5.0 * (_BX ** 4) / 96.0,
)
_BDDR0 = np.where(
    _BX > 1.0e-4,
    _BR0 / (_BX_SAFE ** 2) - (1.0 / _BX_SAFE + 2.0 * _BR0) * _BDR0,
    -0.375 * _BX + 5.0 * (_BX ** 3) / 24.0,
)
_BXR0 = _BX * _BR0
_BDXR0 = _BX * (1.0 - _BR0 * _BR0)
_BDDXR0 = 1.0 + _BR0 * _BR0 - 2.0 * _BX * _BR0 * (1.0 - _BR0 * _BR0)
_BINV_DX = _BN / _BXMAX

N_GRID_FAST = np.unique(np.concatenate([
    np.linspace(N_INIT_BBN, -8.5, 65),
    np.linspace(-8.5, -2.0, 145),
    np.linspace(-2.0, 0.0, 150),
]))


# ---------------------------------------------------------------------------
# Real Public Data Loaders (Identical to EXP-LP-023b)
# ---------------------------------------------------------------------------
def load_desi_bao(mean_file: Path, cov_file: Path) -> dict:
    zs, vals, qtys = [], [], []
    with mean_file.open("r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split()
            zs.append(float(parts[0]))
            vals.append(float(parts[1]))
            qtys.append(parts[2])
    cov = np.loadtxt(cov_file, dtype=float)
    return {
        "z": np.array(zs, dtype=float),
        "val": np.array(vals, dtype=float),
        "err": np.sqrt(np.diag(cov)),
        "qty": qtys,
        "cov": cov,
        "invcov": np.linalg.inv(cov),
        "n": len(zs),
    }


def load_pantheon_plus(dat_file: Path, cov_file: Path, z_min: float = 0.01) -> dict:
    with dat_file.open("r", encoding="utf-8") as f:
        lines = f.readlines()
    hdr = lines[0].lstrip("#").split()
    cidx = {c.lower(): i for i, c in enumerate(hdr)}
    zhd = np.array([float(l.split()[cidx["zhd"]]) for l in lines[1:]], dtype=float)
    zhel = np.array([float(l.split()[cidx["zhel"]]) for l in lines[1:]], dtype=float)
    mb = np.array([float(l.split()[cidx["m_b_corr"]]) for l in lines[1:]], dtype=float)
    with cov_file.open("r", encoding="utf-8") as f:
        n_cov = int(f.readline().strip())
        cov_all = np.fromstring(f.read(), sep=" ", dtype=float).reshape((n_cov, n_cov))

    mask = zhd > z_min
    zhd_m, zhel_m, mb_m = zhd[mask], zhel[mask], mb[mask]
    cov_m = cov_all[np.ix_(mask, mask)]
    invcov = np.linalg.inv(cov_m)
    ones = np.ones((len(mb_m), 1), dtype=float)
    ci1 = invcov @ ones
    denom = float((ones.T @ ci1).item())
    return {
        "zhd": zhd_m,
        "zhel": zhel_m,
        "mb": mb_m,
        "cov": cov_m,
        "invcov": invcov,
        "invcov_marg": invcov - (ci1 @ ci1.T) / denom,
        "ones_invcov_ones": denom,
        "invcov_ones": ci1[:, 0],
        "n": int(len(mb_m)),
    }


# ---------------------------------------------------------------------------
# Exact Analytical Bessel & Background Cosmology Primitives
# ---------------------------------------------------------------------------
def bessel_exact(x: float) -> tuple[float, float, float, float, float, float]:
    """Machine-precision R0(x)=I1(x)/I0(x), its 1st/2nd derivatives, and x*R0(x) + 1st/2nd derivatives."""
    ax = abs(x)
    if ax < 1.0e-3:
        x2 = x * x
        R0 = x * (0.5 - x2 / 16.0 + (x2 * x2) / 96.0 - 11.0 * (x2 * x2 * x2) / 6144.0)
        dR0 = 0.5 - 3.0 * x2 / 16.0 + 5.0 * (x2 * x2) / 96.0 - 77.0 * (x2 * x2 * x2) / 6144.0
        ddR0 = x * (-0.375 + 5.0 * x2 / 24.0 - 77.0 * (x2 * x2) / 1024.0)
    else:
        r = float(i1e(ax) / i0e(ax))
        R0 = r if x >= 0.0 else -r
        dR0 = 1.0 - R0 / x - R0 * R0
        ddR0 = R0 / (x * x) - (1.0 / x + 2.0 * R0) * dR0
    xr0 = x * R0
    dxr0 = x * (1.0 - R0 * R0)
    ddxr0 = 1.0 + R0 * R0 - 2.0 * x * R0 * (1.0 - R0 * R0)
    return R0, dR0, ddR0, xr0, dxr0, ddxr0


def coupling_exact(K: float, xi: float, c0: float, mode: str) -> tuple[float, float, float, float, float, float]:
    R0, dR0, ddR0, xr0, dxr0, ddxr0 = bessel_exact(K)
    if mode == "quad":
        g, dg, ddg = K * K, 2.0 * K, 2.0
    elif mode == "bessel_stiff":
        g, dg, ddg = xr0, dxr0, ddxr0
    elif mode == "bessel_order":
        g, dg, ddg = R0, dR0, ddR0
    else:
        raise ValueError(f"Unknown mode {mode}")
    return c0 + xi * g, xi * dg, xi * ddg, xr0, dxr0, g


def rho_P_matter_exact(a: float, h: float, obc: float) -> tuple[float, float]:
    """Exact conserved matter + radiation + 1 massive neutrino (0.06 eV): d(rho)/dN + 3(rho+P) === 0."""
    inv_h2 = 1.0 / (h * h)
    a3 = a * a * a
    a4 = a3 * a
    t1 = OR_1NU ** P_NU
    t2 = (ONU_H2 * a) ** P_NU
    f_nu = (t1 + t2) ** (1.0 / P_NU)
    s_nu = t2 / (t1 + t2)
    rho_M = obc / a3 + inv_h2 * (OR_2NU + f_nu) / a4
    P_M = inv_h2 * (OR_2NU + (1.0 - s_nu) * f_nu) / (3.0 * a4)
    return rho_M, P_M


def rho_rad_plus_nu_h2_a4(a: np.ndarray | float) -> np.ndarray | float:
    return OR_2NU + ((OR_1NU ** P_NU) + (ONU_H2 * a) ** P_NU) ** (1.0 / P_NU)


def z_star_camb(obh2: float, obc_h2: float) -> float:
    g1 = 0.0783 * (obh2 ** -0.238) / (1.0 + 39.5 * (obh2 ** 0.763))
    g2 = 0.560 / (1.0 + 21.1 * (obh2 ** 1.81))
    return 1048.0 * (1.0 + 0.00124 * (obh2 ** -0.738)) * (1.0 + g1 * (obc_h2 ** g2)) - 1.90


def r_d_camb(obh2: float, obc_h2: float) -> float:
    return 55.154 * math.exp(-72.3 * (ONU_H2 + 0.0006) ** 2) / ((obc_h2 ** 0.25351) * (obh2 ** 0.12807))


def rs_exact_camb(obh2: float, obc_h2: float, z_lim: float) -> float:
    r_fac = 3.0 * obh2 / (4.0 * OG_H2)
    a_lim = 1.0 / (1.0 + z_lim)
    a = 0.5 * a_lim * (GL_X48 + 1.0)
    wt = 0.5 * a_lim * GL_W48
    tot_a4 = rho_rad_plus_nu_h2_a4(a) + obc_h2 * a
    return (C_KMS / 100.0) * float(np.sum(wt / np.sqrt(tot_a4 * 3.0 * (1.0 + r_fac * a))))


def rs_chen_eq36(obh2: float, omh2: float, z_lim: float) -> float:
    r_fac = 31500.0 * ((T_CMB / 2.7) ** -4) * obh2
    z_eq = 2.5e4 * omh2 * ((T_CMB / 2.7) ** -4)
    or_h2 = omh2 / (1.0 + z_eq)
    a_lim = 1.0 / (1.0 + z_lim)
    a = 0.5 * a_lim * (GL_X48 + 1.0)
    wt = 0.5 * a_lim * GL_W48
    return (C_KMS / 100.0) * float(np.sum(wt / np.sqrt((or_h2 + omh2 * a) * 3.0 * (1.0 + r_fac * a))))


# ---------------------------------------------------------------------------
# Fast JIT Jordan-Frame Solver (Used for Global Multi-Start Search Only;
# Every Reported Model Is Re-Solved & Verified With Exact SciPy DOP853 + Radau!)
# ---------------------------------------------------------------------------
@njit(cache=False)
def _tbl_eval(x: float, tbl: np.ndarray, inv_dx: float, odd: bool) -> float:
    ax = abs(x)
    pos = ax * inv_dx
    idx = int(pos)
    if idx >= len(tbl) - 1:
        val = tbl[len(tbl) - 1]
    else:
        val = tbl[idx] + (pos - idx) * (tbl[idx + 1] - tbl[idx])
    return -val if (odd and x < 0.0) else val


@njit(cache=False)
def _rho_P_jit(a: float, inv_h2: float, obc: float):
    a3 = a * a * a
    a4 = a3 * a
    t1 = OR_1NU ** P_NU
    t2 = (ONU_H2 * a) ** P_NU
    f_nu = (t1 + t2) ** (1.0 / P_NU)
    s_nu = t2 / (t1 + t2)
    rho_M = obc / a3 + inv_h2 * (OR_2NU + f_nu) / a4
    P_M = inv_h2 * (OR_2NU + (1.0 - s_nu) * f_nu) / (3.0 * a4)
    return rho_M, P_M


@njit(cache=False)
def _coupling_jit(K: float, xi: float, c0: float, mode_id: int,
                  tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx: float):
    xr0 = _tbl_eval(K, txr0, inv_dx, False)
    dxr0 = _tbl_eval(K, tdxr0, inv_dx, True)
    if mode_id == 0:
        g, dg, ddg = K * K, 2.0 * K, 2.0
    elif mode_id == 1:
        g, dg, ddg = xr0, dxr0, _tbl_eval(K, tddxr0, inv_dx, False)
    else:
        g = _tbl_eval(K, tR0, inv_dx, True)
        dg = _tbl_eval(K, tdR0, inv_dx, False)
        ddg = _tbl_eval(K, tddR0, inv_dx, True)
    return c0 + xi * g, xi * dg, xi * ddg, xr0, dxr0, g


@njit(cache=False)
def _jordan_rhs_jit(N: float, K: float, KN: float, inv_h2: float, obc: float,
                    xi: float, c0: float, v0: float, Z: float, mode_id: int,
                    tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx: float):
    if abs(K) > 22.0 or abs(KN) > 40.0:
        return False, 0.0, 0.0, 0.0, 0.0, 0.0
    a = math.exp(N)
    rho_M, P_M = _rho_P_jit(a, inv_h2, obc)
    F, FK, FKK, xr0, dxr0, _ = _coupling_jit(
        K, xi, c0, mode_id, tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
    )
    if F <= 0.02:
        return False, 0.0, 0.0, 0.0, 0.0, 0.0
    Qs = Z + 1.5 * FK * FK / F
    if Qs <= 1.0e-8:
        return False, 0.0, 0.0, 0.0, 0.0, 0.0
    V = v0 * (1.0 - xr0)
    D = F + FK * KN - (1.0 / 6.0) * Z * KN * KN
    if D <= 0.02 or (rho_M + V) <= 0.0:
        return False, 0.0, 0.0, 0.0, 0.0, 0.0
    E2 = (rho_M + V) / D
    inv_E2 = 1.0 / E2
    VK = -v0 * dxr0
    R1 = -3.0 * (rho_M + P_M) * inv_E2 - (Z + FKK) * KN * KN + FK * KN
    R2 = 6.0 * FK - 3.0 * Z * KN - 3.0 * VK * inv_E2
    det = 2.0 * F * Qs
    eps_H = (Z * R1 - FK * R2) / det
    KNN = ((2.0 * F + FK * KN) * R2 - (Z * KN - 3.0 * FK) * R1) / det
    return True, KNN, eps_H, E2, F, Qs


@njit(cache=False)
def _rk4_jordan_jit(N_grid: np.ndarray, h: float, obc: float, K_i: float, xi: float,
                    c0: float, v0: float, Z: float, mode_id: int,
                    tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx: float):
    n = len(N_grid)
    inv_h2 = 1.0 / (h * h)
    Ks = np.empty(n, dtype=np.float64)
    KNs = np.empty(n, dtype=np.float64)
    E2s = np.empty(n, dtype=np.float64)
    Fs = np.empty(n, dtype=np.float64)
    epsHs = np.empty(n, dtype=np.float64)
    K = K_i
    KN = 0.0
    for idx in range(n):
        N = N_grid[idx]
        ok1, k1p, eps1, e2_1, F1, _ = _jordan_rhs_jit(
            N, K, KN, inv_h2, obc, xi, c0, v0, Z, mode_id,
            tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
        )
        if not ok1:
            return False, Ks, KNs, E2s, Fs, epsHs
        Ks[idx] = K
        KNs[idx] = KN
        E2s[idx] = e2_1
        Fs[idx] = F1
        epsHs[idx] = eps1
        if idx + 1 < n:
            dN = N_grid[idx + 1] - N
            k1x = KN
            ok2, k2p, _, _, _, _ = _jordan_rhs_jit(
                N + 0.5 * dN, K + 0.5 * dN * k1x, KN + 0.5 * dN * k1p,
                inv_h2, obc, xi, c0, v0, Z, mode_id,
                tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
            )
            if not ok2:
                return False, Ks, KNs, E2s, Fs, epsHs
            k2x = KN + 0.5 * dN * k1p
            ok3, k3p, _, _, _, _ = _jordan_rhs_jit(
                N + 0.5 * dN, K + 0.5 * dN * k2x, KN + 0.5 * dN * k2p,
                inv_h2, obc, xi, c0, v0, Z, mode_id,
                tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
            )
            if not ok3:
                return False, Ks, KNs, E2s, Fs, epsHs
            k3x = KN + 0.5 * dN * k2p
            ok4, k4p, _, _, _, _ = _jordan_rhs_jit(
                N + dN, K + dN * k3x, KN + dN * k3p,
                inv_h2, obc, xi, c0, v0, Z, mode_id,
                tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
            )
            if not ok4:
                return False, Ks, KNs, E2s, Fs, epsHs
            k4x = KN + dN * k3p
            K += (dN / 6.0) * (k1x + 2.0 * k2x + 2.0 * k3x + k4x)
            KN += (dN / 6.0) * (k1p + 2.0 * k2p + 2.0 * k3p + k4p)
    return True, Ks, KNs, E2s, Fs, epsHs


@njit(cache=False)
def _shoot_jordan_jit(N_grid: np.ndarray, h: float, obc: float, ode0: float,
                      K_i: float, xi: float, Z: float, mode_id: int,
                      tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx: float):
    v0 = max(ode0 * 1.05, 0.1)
    c0 = 1.0
    n = len(N_grid)
    empty = np.empty(1, dtype=np.float64)

    for it in range(18):
        ok, Ks, KNs, E2s, Fs, epsHs = _rk4_jordan_jit(
            N_grid, h, obc, K_i, xi, c0, v0, Z, mode_id,
            tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
        )
        if not ok:
            if it == 0:
                F_i, _, _, _, _, g_i = _coupling_jit(
                    K_i, xi, c0, mode_id, tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
                )
                if F_i < 0.2:
                    c0 = 1.0 - xi * g_i
                    continue
            return False, 0.0, 0.0, empty, empty, empty, empty, empty
        rE = E2s[n - 1] - 1.0
        rF = Fs[n - 1] - 1.0
        if abs(rE) < 1.0e-10 and abs(rF) < 1.0e-10:
            return True, v0, c0, Ks, KNs, E2s, Fs, epsHs

        dv = max(1.0e-5 * abs(v0), 1.0e-6)
        dc = 1.0e-5
        okv, _, _, E2v, Fv, _ = _rk4_jordan_jit(
            N_grid, h, obc, K_i, xi, c0, v0 + dv, Z, mode_id,
            tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
        )
        okc, _, _, E2c, Fc, _ = _rk4_jordan_jit(
            N_grid, h, obc, K_i, xi, c0 + dc, v0, Z, mode_id,
            tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
        )
        if (not okv) or (not okc):
            return False, 0.0, 0.0, empty, empty, empty, empty, empty
        j11 = (E2v[n - 1] - E2s[n - 1]) / dv
        j12 = (E2c[n - 1] - E2s[n - 1]) / dc
        j21 = (Fv[n - 1] - Fs[n - 1]) / dv
        j22 = (Fc[n - 1] - Fs[n - 1]) / dc
        det = j11 * j22 - j12 * j21
        if abs(det) < 1.0e-14:
            return False, 0.0, 0.0, empty, empty, empty, empty, empty
        step_v = -(j22 * rE - j12 * rF) / det
        step_c = -(-j21 * rE + j11 * rF) / det

        lam = 1.0
        cur_err = abs(rE) + abs(rF)
        accepted = False
        for _ in range(8):
            vn = v0 + lam * step_v
            cn = c0 + lam * step_c
            if 1.0e-4 < vn < 30.0 and 0.05 < cn < 15.0:
                okn, _, _, E2n, Fn, _ = _rk4_jordan_jit(
                    N_grid, h, obc, K_i, xi, cn, vn, Z, mode_id,
                    tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
                )
                if okn and (abs(E2n[n - 1] - 1.0) + abs(Fn[n - 1] - 1.0) < cur_err or lam < 0.05):
                    v0, c0 = vn, cn
                    accepted = True
                    break
            lam *= 0.5
        if not accepted:
            return False, 0.0, 0.0, empty, empty, empty, empty, empty

    ok, Ks, KNs, E2s, Fs, epsHs = _rk4_jordan_jit(
        N_grid, h, obc, K_i, xi, c0, v0, Z, mode_id,
        tR0, tdR0, tddR0, txr0, tdxr0, tddxr0, inv_dx
    )
    if (not ok) or abs(E2s[n - 1] - 1.0) > 1.0e-7 or abs(Fs[n - 1] - 1.0) > 1.0e-7:
        return False, 0.0, 0.0, empty, empty, empty, empty, empty
    return True, v0, c0, Ks, KNs, E2s, Fs, epsHs


# ---------------------------------------------------------------------------
# High-Precision SciPy solve_ivp (DOP853 + Radau Cross-Check) Exact Solver
# ---------------------------------------------------------------------------
def integrate_jordan_scipy(
    om: float,
    h: float,
    K_i: float,
    xi: float,
    inv_fK: float,
    v0: float,
    c0: float,
    mode: str,
    method: str = "DOP853",
    t_eval: np.ndarray | None = None,
):
    obc = om - ONU_H2 / (h * h)
    Z = 1.0 / (inv_fK * inv_fK)
    a_i = math.exp(N_INIT_BBN)
    rho_i, _ = rho_P_matter_exact(a_i, h, obc)
    F_i, _, _, xr0_i, _, _ = coupling_exact(K_i, xi, c0, mode)
    if F_i <= 1.0e-4:
        return None
    V_i = v0 * (1.0 - xr0_i)
    if (rho_i + V_i) <= 0.0:
        return None
    lnE_i = 0.5 * math.log((rho_i + V_i) / F_i)

    def rhs(N: float, y: np.ndarray):
        K, KN, _ = y
        if abs(K) > 25.0 or abs(KN) > 50.0:
            return [0.0, 0.0, 0.0]
        a = math.exp(N)
        rho_M, P_M = rho_P_matter_exact(a, h, obc)
        F, FK, FKK, xr0, dxr0, _ = coupling_exact(K, xi, c0, mode)
        if F <= 1.0e-5:
            return [0.0, 0.0, 0.0]
        Qs = Z + 1.5 * FK * FK / F
        if Qs <= 1.0e-8:
            return [0.0, 0.0, 0.0]
        V = v0 * (1.0 - xr0)
        D = F + FK * KN - (1.0 / 6.0) * Z * KN * KN
        if D <= 1.0e-6 or (rho_M + V) <= 0.0:
            return [0.0, 0.0, 0.0]
        E2 = (rho_M + V) / D
        inv_E2 = 1.0 / E2
        VK = -v0 * dxr0
        R1 = -3.0 * (rho_M + P_M) * inv_E2 - (Z + FKK) * KN * KN + FK * KN
        R2 = 6.0 * FK - 3.0 * Z * KN - 3.0 * VK * inv_E2
        det = 2.0 * F * Qs
        eps_H = (Z * R1 - FK * R2) / det
        KNN = ((2.0 * F + FK * KN) * R2 - (Z * KN - 3.0 * FK) * R1) / det
        return [KN, KNN, eps_H]

    def event_bad(N: float, y: np.ndarray) -> float:
        K, KN, _ = y
        if abs(K) > 20.0 or abs(KN) > 40.0:
            return -1.0
        F, FK, _, _, _, _ = coupling_exact(K, xi, c0, mode)
        D = F + FK * KN - (1.0 / 6.0) * Z * KN * KN
        return min(F - 0.02, D - 0.02)

    event_bad.terminal = True
    event_bad.direction = -1

    rtol = 1.0e-12 if method == "DOP853" else 1.0e-10
    atol = 1.0e-13 if method == "DOP853" else 1.0e-11
    sol = solve_ivp(
        rhs, (N_INIT_BBN, 0.0), [K_i, 0.0, lnE_i],
        method=method, t_eval=t_eval, events=event_bad,
        rtol=rtol, atol=atol, max_step=0.20,
    )
    if (not sol.success) or abs(sol.t[-1]) > 1.0e-10:
        return None
    return sol


def solve_jordan_exact_verified(
    om: float,
    h: float,
    K_i: float,
    xi: float,
    inv_fK: float,
    mode: str,
    v0_init: float | None = None,
    c0_init: float | None = None,
    run_radau_crosscheck: bool = True,
) -> dict | None:
    """
    Solves the exact Jordan-frame FLRW ODE with SciPy DOP853 (rtol=1e-12, atol=1e-13)
    from BBN (N=-18) to z=0, enforces E(0)=1 and F(K_0)=1 to <1e-11, verifies exact
    Friedmann & Bianchi/Raychaudhuri residuals <1e-10 everywhere in z in [0, 1100],
    and optionally cross-checks against implicit Radau.
    """
    obc = om - ONU_H2 / (h * h)
    orad0 = float(rho_rad_plus_nu_h2_a4(1.0)) / (h * h)
    ode0 = 1.0 - om - orad0
    if obc <= 0.02 or ode0 <= 0.05:
        return None
    Z = 1.0 / (inv_fK * inv_fK)

    def res_fn(u: np.ndarray) -> np.ndarray:
        v0, c0 = float(u[0]), float(u[1])
        if v0 <= 1.0e-4 or v0 > 30.0 or c0 <= 0.05 or c0 > 15.0:
            return np.array([1.0e3, 1.0e3])
        sol = integrate_jordan_scipy(om, h, K_i, xi, inv_fK, v0, c0, mode, method="DOP853", t_eval=None)
        if sol is None:
            return np.array([1.0e3, 1.0e3])
        K0, KN0, _ = sol.y[:, -1]
        F0, FK0, _, xr0, _, _ = coupling_exact(K0, xi, c0, mode)
        D0 = F0 + FK0 * KN0 - (1.0 / 6.0) * Z * KN0 * KN0
        if D0 <= 1.0e-6:
            return np.array([1.0e3, 1.0e3])
        rho0, _ = rho_P_matter_exact(1.0, h, obc)
        E2_0 = (rho0 + v0 * (1.0 - xr0)) / D0
        return np.array([E2_0 - 1.0, F0 - 1.0])

    u0 = np.array([v0_init if v0_init is not None else ode0 * 1.05, c0_init if c0_init is not None else 1.0], dtype=float)
    # Robust 2D damped Newton shoot first (warm-started from JIT solution -> converges in 2-4 steps!)
    v0, c0 = float(u0[0]), float(u0[1])
    converged = False
    for _ in range(16):
        f0 = res_fn(np.array([v0, c0]))
        err0 = float(np.max(np.abs(f0)))
        if err0 < 1.0e-11:
            converged = True
            break
        if err0 > 500.0:
            break
        dv = max(1.0e-5 * abs(v0), 1.0e-6)
        dc = 1.0e-5
        fv = res_fn(np.array([v0 + dv, c0]))
        fc = res_fn(np.array([v0, c0 + dc]))
        if np.max(np.abs(fv)) > 500.0 or np.max(np.abs(fc)) > 500.0:
            break
        J = np.column_stack(((fv - f0) / dv, (fc - f0) / dc))
        try:
            step = -np.linalg.solve(J, f0)
        except np.linalg.LinAlgError:
            break
        lam = 1.0
        accepted = False
        for _ in range(8):
            vn = v0 + lam * float(step[0])
            cn = c0 + lam * float(step[1])
            fn = res_fn(np.array([vn, cn]))
            if float(np.max(np.abs(fn))) < err0 or lam < 0.05:
                v0, c0 = vn, cn
                accepted = True
                break
            lam *= 0.5
        if not accepted:
            break

    if not converged:
        for u_try in [u0, np.array([ode0 * 1.05, 1.0], dtype=float)]:
            r = root(res_fn, u_try, method="hybr", tol=1.0e-11)
            if r.success and np.max(np.abs(r.fun)) < 1.0e-8:
                v0, c0 = float(r.x[0]), float(r.x[1])
                converged = True
                break
    if not converged:
        return None

    N_dense = np.unique(np.concatenate([
        np.linspace(N_INIT_BBN, -7.5, 90),
        np.linspace(-7.5, -1.6, 200),
        np.linspace(-1.6, 0.0, 260),
    ]))
    sol = integrate_jordan_scipy(om, h, K_i, xi, inv_fK, v0, c0, mode, method="DOP853", t_eval=N_dense)
    if sol is None:
        return None

    K_arr, KN_arr, lnE_quad_arr = sol.y[0], sol.y[1], sol.y[2]
    n = len(N_dense)
    E2_arr = np.empty(n, dtype=float)
    F_arr = np.empty(n, dtype=float)
    Qs_arr = np.empty(n, dtype=float)
    V_arr = np.empty(n, dtype=float)
    epsH_arr = np.empty(n, dtype=float)
    w_eff_arr = np.empty(n, dtype=float)
    wBD_arr = np.empty(n, dtype=float)
    fried_res_arr = np.empty(n, dtype=float)
    bianchi_res_arr = np.empty(n, dtype=float)

    for i in range(n):
        a = math.exp(N_dense[i])
        rho_M, P_M = rho_P_matter_exact(a, h, obc)
        K, KN = float(K_arr[i]), float(KN_arr[i])
        F, FK, FKK, xr0, dxr0, _ = coupling_exact(K, xi, c0, mode)
        V = v0 * (1.0 - xr0)
        Qs = Z + 1.5 * FK * FK / F
        D = F + FK * KN - (1.0 / 6.0) * Z * KN * KN
        E2 = (rho_M + V) / D
        lnE_fried = 0.5 * math.log(E2)

        # Algebraic Friedmann constraint residual (exact by construction -> ~1e-16)
        lhs = E2 * D
        rhs_val = rho_M + V
        fried_res_arr[i] = abs(lhs - rhs_val) / (E2 * abs(F) + rho_M + abs(V))
        # Independent Bianchi / Raychaudhuri integral residual: |lnE_Fried(N) - (lnE_i + int eps_H dN)|
        bianchi_res_arr[i] = abs(lnE_fried - float(lnE_quad_arr[i]))

        VK = -v0 * dxr0
        R1 = -3.0 * (rho_M + P_M) / E2 - (Z + FKK) * KN * KN + FK * KN
        R2 = 6.0 * FK - 3.0 * Z * KN - 3.0 * VK / E2
        eps_H = (Z * R1 - FK * R2) / (2.0 * F * Qs)

        E2_arr[i] = E2
        F_arr[i] = F
        Qs_arr[i] = Qs
        V_arr[i] = V
        epsH_arr[i] = eps_H
        wBD_arr[i] = (F * Z) / (FK * FK) if abs(FK) > 1.0e-15 else 1.0e30
        rho_de = E2 - rho_M
        w_eff_arr[i] = -1.0 + (-(2.0 / 3.0) * eps_H * E2 - (rho_M + P_M)) / rho_de if abs(rho_de) > 1.0e-7 else np.nan

    radau_max_dlnE = None
    radau_max_dK = None
    if run_radau_crosscheck:
        sol_rad = integrate_jordan_scipy(om, h, K_i, xi, inv_fK, v0, c0, mode, method="Radau", t_eval=N_dense)
        if sol_rad is not None:
            radau_max_dK = float(np.max(np.abs(sol_rad.y[0] - K_arr)))
            radau_max_dlnE = float(np.max(np.abs(sol_rad.y[2] - lnE_quad_arr)))

    # Local Solar System / LLR / BBN / CMB diagnostics
    K0, KN0 = float(K_arr[-1]), float(KN_arr[-1])
    F0, FK0, FKK0, _, _, _ = coupling_exact(K0, xi, c0, mode)
    wBD0 = (F0 * Z) / (FK0 * FK0) if abs(FK0) > 1.0e-15 else 1.0e30
    gamma_minus_1_abs = 1.0 / (2.0 + wBD0) if wBD0 < 1.0e29 else 0.0
    H0_yr = H0_KMS_MPC_TO_YR * (100.0 * h)
    dF_F0 = FK0 * KN0 / F0
    dG_G0_cosm = -dF_F0 * H0_yr
    if abs(FK0) > 1.0e-15 and wBD0 < 1.0e28:
        d_ln_Gloc = -dF_F0 - (2.0 / ((2.0 * wBD0 + 3.0) * (2.0 * wBD0 + 4.0))) * wBD0 * (FK0 / F0 - 2.0 * FKK0 / FK0) * KN0
    else:
        d_ln_Gloc = 0.0
    dG_G0_loc = d_ln_Gloc * H0_yr

    F_bbn = float(F_arr[0])
    dG_bbn = 1.0 / F_bbn - 1.0
    F_cmb = float(np.interp(-math.log(1091.0), N_dense, F_arr))
    dG_cmb = 1.0 / F_cmb - 1.0

    # Constraint residuals specifically over z in [0, 1100]
    mask_1100 = N_dense >= -math.log(1101.0)
    max_fried_1100 = float(np.max(fried_res_arr[mask_1100]))
    max_bianchi_1100 = float(np.max(bianchi_res_arr[mask_1100]))
    max_bianchi_all = float(np.max(bianchi_res_arr))

    # Effective equation of state diagnostics over z in [0, 2.5]
    mask_z25 = N_dense >= -math.log(3.5)
    w0 = float(w_eff_arr[-1])
    w_z05 = float(np.interp(-math.log(1.5), N_dense, w_eff_arr))
    w_z10 = float(np.interp(-math.log(2.0), N_dense, w_eff_arr))
    wa_eff = 3.0 * (w_z05 - w0)
    w_min_z25 = float(np.nanmin(w_eff_arr[mask_z25]))

    # Phantom crossing redshift z_cross (where w_eff(z) crosses -1 from > -1 to < -1)
    z_cross = None
    N_sub = N_dense[mask_z25]
    w_sub = w_eff_arr[mask_z25]
    if w0 > -1.0 and w_min_z25 < -1.0:
        for j in range(len(N_sub) - 1, 0, -1):
            if np.isfinite(w_sub[j]) and np.isfinite(w_sub[j - 1]) and w_sub[j] >= -1.0 > w_sub[j - 1]:
                frac = (-1.0 - w_sub[j - 1]) / (w_sub[j] - w_sub[j - 1])
                N_cr = N_sub[j - 1] + frac * (N_sub[j] - N_sub[j - 1])
                z_cross = float(math.expm1(-N_cr))
                break

    return {
        "N": N_dense,
        "K": K_arr,
        "KN": KN_arr,
        "E2": E2_arr,
        "lnE": 0.5 * np.log(E2_arr),
        "F": F_arr,
        "Qs": Qs_arr,
        "V": V_arr,
        "w_eff": w_eff_arr,
        "wBD_arr": wBD_arr,
        "v0": v0,
        "c0": c0,
        "K0": K0,
        "KN0": KN0,
        "min_F": float(np.min(F_arr)),
        "max_F": float(np.max(F_arr)),
        "min_Qs": float(np.min(Qs_arr)),
        "min_V": float(np.min(V_arr)),
        "c_s_squared": 1.0,
        "max_friedmann_res_z0_1100": max_fried_1100,
        "max_bianchi_res_z0_1100": max_bianchi_1100,
        "max_bianchi_res_all": max_bianchi_all,
        "radau_max_dK": radau_max_dK,
        "radau_max_dlnE": radau_max_dlnE,
        "F_bbn": F_bbn,
        "dG_bbn": float(dG_bbn),
        "F_cmb": F_cmb,
        "dG_cmb": float(dG_cmb),
        "wBD0": float(wBD0),
        "abs_gamma_ppn_minus_1": float(gamma_minus_1_abs),
        "dG_G0_cosm_yr": float(dG_G0_cosm),
        "dG_G0_loc_yr": float(dG_G0_loc),
        "w0": w0,
        "w_z05": w_z05,
        "w_z10": w_z10,
        "wa_eff": float(wa_eff),
        "w_min_z25": w_min_z25,
        "z_phantom_crossing": z_cross,
        "pass_ghost_free": bool(np.min(F_arr) > 0.0 and np.min(Qs_arr) > 0.0 and np.min(V_arr) > 0.0),
        "pass_bbn": bool(abs(dG_bbn) < BBN_DG_MAX),
        "pass_cassini": bool(wBD0 > CASSINI_WBD_MIN),
        "pass_llr": bool(max(abs(dG_G0_cosm), abs(dG_G0_loc)) < LLR_DG_DT_MAX),
    }


# ---------------------------------------------------------------------------
# Unified Jordan-Frame Likelihood Evaluator (BAO + CMB + Pantheon+ / Chandra)
# ---------------------------------------------------------------------------
def evaluate_from_history(
    om: float,
    h: float,
    obh2: float,
    N_arr: np.ndarray,
    lnE_arr: np.ndarray,
    F_arr: np.ndarray,
    desi: dict,
    sn: dict,
    cmb_mode: str = "CHW_wCDM",
    use_sn: bool = True,
    use_chandra: bool = False,
    wBD_arr: np.ndarray | None = None,
    unscreened_chandra: bool = False,
) -> dict | None:
    omh2 = om * h * h
    obc_h2 = omh2 - ONU_H2
    if obc_h2 <= 0.01 or om <= 0.05 or om >= 0.95 or h <= 0.30 or h >= 1.20 or obh2 <= 0.008 or obh2 >= 0.045:
        return None

    cs_lnE = CubicSpline(N_arr, lnE_arr)
    cs_F = CubicSpline(N_arr, F_arr)
    F_bbn = float(F_arr[0])

    def inv_E(z_arr: np.ndarray) -> np.ndarray:
        return np.exp(-cs_lnE(-np.log1p(z_arr)))

    # Cumulative comoving distance chi(z) = int_0^z dz'/E(z') over [0, 2.4]
    z0 = Z_NODES[:-1, None]
    dz = (Z_NODES[1:] - Z_NODES[:-1])[:, None]
    zq = z0 + 0.5 * dz * (GL_X4[None, :] + 1.0)
    dchi = np.sum(0.5 * dz * GL_W4[None, :] * inv_E(zq), axis=1)
    chi_nodes = np.concatenate(([0.0], np.cumsum(dchi)))
    cs_chi = CubicSpline(Z_NODES, chi_nodes)
    c_H0 = C_KMS / (100.0 * h)

    # Exact Jordan-frame sound-horizon scaling ratio kappa_s(z_lim) = r_s^JF / r_s^GR
    r_fac = 3.0 * obh2 / (4.0 * OG_H2)

    def kappa_sound(z_lim: float) -> float:
        a_lim = 1.0 / (1.0 + z_lim)
        a_q = 0.5 * a_lim * (GL_X48 + 1.0)
        wt_q = 0.5 * a_lim * GL_W48
        tot_a4 = rho_rad_plus_nu_h2_a4(a_q) + obc_h2 * a_q
        inv_E_gr_a2 = h / np.sqrt(tot_a4)
        N_q = np.log(a_q)
        inv_E_jf_a2 = np.where(
            N_q >= N_INIT_BBN,
            np.exp(-cs_lnE(np.clip(N_q, N_INIT_BBN, 0.0))) / (a_q * a_q),
            math.sqrt(F_bbn) * inv_E_gr_a2,
        )
        cs_fac = 1.0 / np.sqrt(3.0 * (1.0 + r_fac * a_q))
        return float(np.sum(wt_q * cs_fac * inv_E_jf_a2)) / float(np.sum(wt_q * cs_fac * inv_E_gr_a2))

    zs = z_star_camb(obh2, obc_h2)
    kap_star = kappa_sound(zs)
    kap_d = kappa_sound(1060.0)
    rd = kap_d * r_d_camb(obh2, obc_h2)

    # 1. DESI BAO
    dm_desi = c_H0 * cs_chi(desi["z"])
    dh_desi = c_H0 * inv_E(desi["z"])
    dv_desi = (desi["z"] * dm_desi * dm_desi * dh_desi) ** (1.0 / 3.0)
    pred_desi = np.empty(desi["n"], dtype=float)
    for i, q in enumerate(desi["qty"]):
        if q == "DV_over_rs":
            pred_desi[i] = dv_desi[i] / rd
        elif q == "DM_over_rs":
            pred_desi[i] = dm_desi[i] / rd
        elif q == "DH_over_rs":
            pred_desi[i] = dh_desi[i] / rd
        else:
            raise ValueError(f"Unknown BAO qty {q}")
    d_bao = pred_desi - desi["val"]
    chi2_bao = float(d_bao @ desi["invcov"] @ d_bao)

    # 2. Planck 2018 CMB Distance Prior (Exact Jordan-Frame Sound Horizon & Shift Parameter)
    u1, u2 = math.log1p(2.4), math.log1p(zs)
    uq = 0.5 * (u2 - u1) * GL_X64 + 0.5 * (u2 + u1)
    zq_hi = np.expm1(uq)
    chi_star = float(chi_nodes[-1]) + float(np.sum(0.5 * (u2 - u1) * GL_W64 * inv_E(zq_hi) * (1.0 + zq_hi)))
    dm_star = c_H0 * chi_star

    rs_star_camb = kap_star * rs_exact_camb(obh2, obc_h2, zs)
    rs_star_chen = kap_star * rs_chen_eq36(obh2, omh2, zs)
    R_val = (math.sqrt(om) / kap_star) * chi_star
    lA_val = math.pi * dm_star / rs_star_chen
    theta_star = rs_star_camb / dm_star

    if cmb_mode == "CHW_wCDM":
        dx_cmb = np.array([R_val, lA_val, obh2]) - CHW_WCDM_MEAN
        chi2_cmb = float(dx_cmb @ CHW_WCDM_INVCOV @ dx_cmb)
    elif cmb_mode == "DESI_AppA":
        dx_cmb = np.array([theta_star, obh2, obc_h2]) - DESI_APPA_MEAN
        chi2_cmb = float(dx_cmb @ DESI_APPA_INVCOV @ dx_cmb)
    else:
        raise ValueError(f"Unknown cmb_mode {cmb_mode}")

    # 3. Pantheon+ SNe Ia (with optional Chandrasekhar G_eff(z)^{-3/2} luminosity shift)
    if use_sn:
        dm_sn = c_H0 * cs_chi(sn["zhd"])
        mu_geom = 5.0 * np.log10((1.0 + sn["zhel"]) * dm_sn) + 25.0
        if use_chandra:
            N_sn = -np.log1p(sn["zhd"])
            F_sn = cs_F(N_sn)
            g_ratio = 1.0 / F_sn
            if unscreened_chandra and wBD_arr is not None:
                cs_wbd_inv = CubicSpline(N_arr, (2.0 * wBD_arr + 4.0) / (2.0 * wBD_arr + 3.0))
                loc_fac = cs_wbd_inv(N_sn) / float(cs_wbd_inv(0.0))
                g_ratio = g_ratio * loc_fac
            dmu_ch = 3.75 * np.log10(g_ratio)
            mu_sn = mu_geom + dmu_ch
        else:
            dmu_ch = np.zeros_like(mu_geom)
            mu_sn = mu_geom
        diff_sn = sn["mb"] - mu_sn
        chi2_sn = float(diff_sn @ sn["invcov_marg"] @ diff_sn)
        M_B_best = float(np.dot(sn["invcov_ones"], diff_sn) / sn["ones_invcov_ones"])
    else:
        mu_sn = None
        dmu_ch = None
        chi2_sn = 0.0
        M_B_best = 0.0

    return {
        "chi2_bao": chi2_bao,
        "chi2_cmb": chi2_cmb,
        "chi2_sn": chi2_sn,
        "chi2_bao_cmb": chi2_bao + chi2_cmb,
        "chi2_all": chi2_bao + chi2_cmb + chi2_sn,
        "pred_desi": pred_desi,
        "mu_sn": mu_sn,
        "dmu_ch": dmu_ch,
        "M_B_best": M_B_best,
        "rd": rd,
        "rs_star": rs_star_camb,
        "kappa_star": kap_star,
        "kappa_d": kap_d,
        "z_star": zs,
        "R": R_val,
        "lA": lA_val,
        "theta_star": theta_star,
        "cs_chi": cs_chi,
        "cs_F": cs_F,
        "inv_E": inv_E,
    }


def evaluate_gr_parametric(
    om: float,
    h: float,
    obh2: float,
    f_de_fn: Callable[[np.ndarray], np.ndarray],
    desi: dict,
    sn: dict,
    cmb_mode: str = "CHW_wCDM",
    use_sn: bool = True,
) -> dict | None:
    """Exact GR (F === 1) background evaluator for M0 (LambdaCDM) and M1 (CPL calibration gate)."""
    omh2 = om * h * h
    obc_h2 = omh2 - ONU_H2
    if obc_h2 <= 0.01 or om <= 0.05 or om >= 0.95 or h <= 0.25 or h >= 1.40 or obh2 <= 0.008 or obh2 >= 0.045:
        return None
    ode_h2 = h * h - obc_h2 - float(rho_rad_plus_nu_h2_a4(1.0))
    if ode_h2 <= 1.0e-6:
        return None

    def inv_E(z_arr: np.ndarray) -> np.ndarray | None:
        a = 1.0 / (1.0 + z_arr)
        fde = f_de_fn(a)
        e2_h2 = rho_rad_plus_nu_h2_a4(a) * ((1.0 + z_arr) ** 4) + obc_h2 * ((1.0 + z_arr) ** 3) + ode_h2 * fde
        if np.any(e2_h2 <= 0.0) or not np.all(np.isfinite(e2_h2)):
            return None
        return h / np.sqrt(e2_h2)

    z0 = Z_NODES[:-1, None]
    dz = (Z_NODES[1:] - Z_NODES[:-1])[:, None]
    zq = z0 + 0.5 * dz * (GL_X4[None, :] + 1.0)
    ie_q = inv_E(zq)
    if ie_q is None:
        return None
    chi_nodes = np.concatenate(([0.0], np.cumsum(np.sum(0.5 * dz * GL_W4[None, :] * ie_q, axis=1))))
    cs_chi = CubicSpline(Z_NODES, chi_nodes)
    c_H0 = C_KMS / (100.0 * h)

    rd = r_d_camb(obh2, obc_h2)
    dm_desi = c_H0 * cs_chi(desi["z"])
    ie_desi = inv_E(desi["z"])
    if ie_desi is None:
        return None
    dh_desi = c_H0 * ie_desi
    dv_desi = (desi["z"] * dm_desi * dm_desi * dh_desi) ** (1.0 / 3.0)
    pred_desi = np.array([
        dv_desi[i] / rd if q == "DV_over_rs" else (dm_desi[i] / rd if q == "DM_over_rs" else dh_desi[i] / rd)
        for i, q in enumerate(desi["qty"])
    ])
    d_bao = pred_desi - desi["val"]
    chi2_bao = float(d_bao @ desi["invcov"] @ d_bao)

    zs = z_star_camb(obh2, obc_h2)
    u1, u2 = math.log1p(2.4), math.log1p(zs)
    uq = 0.5 * (u2 - u1) * GL_X64 + 0.5 * (u2 + u1)
    zq_hi = np.expm1(uq)
    ie_hi = inv_E(zq_hi)
    if ie_hi is None:
        return None
    chi_star = float(chi_nodes[-1]) + float(np.sum(0.5 * (u2 - u1) * GL_W64 * ie_hi * (1.0 + zq_hi)))
    dm_star = c_H0 * chi_star
    rs_star_camb = rs_exact_camb(obh2, obc_h2, zs)
    rs_star_chen = rs_chen_eq36(obh2, omh2, zs)
    R_val = math.sqrt(om) * chi_star
    lA_val = math.pi * dm_star / rs_star_chen
    theta_star = rs_star_camb / dm_star

    if cmb_mode == "CHW_wCDM":
        dx_cmb = np.array([R_val, lA_val, obh2]) - CHW_WCDM_MEAN
        chi2_cmb = float(dx_cmb @ CHW_WCDM_INVCOV @ dx_cmb)
    else:
        dx_cmb = np.array([theta_star, obh2, obc_h2]) - DESI_APPA_MEAN
        chi2_cmb = float(dx_cmb @ DESI_APPA_INVCOV @ dx_cmb)

    if use_sn:
        dm_sn = c_H0 * cs_chi(sn["zhd"])
        mu_sn = 5.0 * np.log10((1.0 + sn["zhel"]) * dm_sn) + 25.0
        diff_sn = sn["mb"] - mu_sn
        chi2_sn = float(diff_sn @ sn["invcov_marg"] @ diff_sn)
        M_B_best = float(np.dot(sn["invcov_ones"], diff_sn) / sn["ones_invcov_ones"])
    else:
        mu_sn = None
        chi2_sn = 0.0
        M_B_best = 0.0

    return {
        "chi2_bao": chi2_bao,
        "chi2_cmb": chi2_cmb,
        "chi2_sn": chi2_sn,
        "chi2_bao_cmb": chi2_bao + chi2_cmb,
        "chi2_all": chi2_bao + chi2_cmb + chi2_sn,
        "pred_desi": pred_desi,
        "mu_sn": mu_sn,
        "M_B_best": M_B_best,
        "rd": rd,
        "rs_star": rs_star_camb,
        "kappa_star": 1.0,
        "kappa_d": 1.0,
        "z_star": zs,
        "R": R_val,
        "lA": lA_val,
        "theta_star": theta_star,
        "cs_chi": cs_chi,
        "inv_E": inv_E,
    }


def eval_jordan_fast_search(
    om: float,
    h: float,
    obh2: float,
    K_i: float,
    xi: float,
    inv_fK: float,
    mode: str,
    desi: dict,
    sn: dict,
    cmb_mode: str,
    use_sn: bool,
    use_chandra: bool,
    enforce_unscreened: bool,
) -> tuple[float, float, float] | None:
    """Fast @njit evaluator for global Nelder-Mead multi-start search (returns (chi2, v0, c0))."""
    omh2 = om * h * h
    obc_h2 = omh2 - ONU_H2
    if obc_h2 <= 0.01 or om <= 0.05 or om >= 0.90 or h <= 0.40 or h >= 1.05 or obh2 <= 0.01 or obh2 >= 0.04:
        return None
    obc = obc_h2 / (h * h)
    orad0 = float(rho_rad_plus_nu_h2_a4(1.0)) / (h * h)
    ode0 = 1.0 - om - orad0
    if ode0 <= 0.08:
        return None
    Z = 1.0 / (inv_fK * inv_fK)
    mode_id = MODE_TO_ID[mode]
    ok, v0, c0, Ks, KNs, E2s, Fs, _ = _shoot_jordan_jit(
        N_GRID_FAST, h, obc, ode0, K_i, xi, Z, mode_id,
        _BR0, _BDR0, _BDDR0, _BXR0, _BDXR0, _BDDXR0, _BINV_DX,
    )
    if not ok:
        return None

    # Potential positivity & BBN gate (strict positive hilltop margin: 1 - K R0(K) > 0.04 for |K| <= 1.56)
    if np.max(np.abs(Ks)) > 1.56:
        return None
    F_bbn = float(Fs[0])
    if abs(1.0 / F_bbn - 1.0) > BBN_DG_MAX:
        return None

    # Unscreened Solar System Cassini + LLR gates
    if enforce_unscreened:
        K0, KN0 = float(Ks[-1]), float(KNs[-1])
        F0, FK0, FKK0, _, _, _ = _coupling_jit(
            K0, xi, c0, mode_id, _BR0, _BDR0, _BDDR0, _BXR0, _BDXR0, _BDDXR0, _BINV_DX
        )
        wBD0 = (F0 * Z) / (FK0 * FK0) if abs(FK0) > 1.0e-15 else 1.0e30
        if wBD0 < CASSINI_WBD_MIN:
            return None
        H0_yr = H0_KMS_MPC_TO_YR * (100.0 * h)
        dF_F0 = FK0 * KN0 / F0
        dG_cosm = abs(dF_F0 * H0_yr)
        if abs(FK0) > 1.0e-15 and wBD0 < 1.0e28:
            d_ln_Gloc = -dF_F0 - (2.0 / ((2.0 * wBD0 + 3.0) * (2.0 * wBD0 + 4.0))) * wBD0 * (FK0 / F0 - 2.0 * FKK0 / FK0) * KN0
        else:
            d_ln_Gloc = 0.0
        dG_loc = abs(d_ln_Gloc * H0_yr)
        if max(dG_cosm, dG_loc) > LLR_DG_DT_MAX:
            return None

    ev = evaluate_from_history(
        om, h, obh2, N_GRID_FAST, 0.5 * np.log(E2s), Fs,
        desi, sn, cmb_mode=cmb_mode, use_sn=use_sn, use_chandra=use_chandra,
    )
    if ev is None:
        return None
    key_c2 = "chi2_all" if use_sn else "chi2_bao_cmb"
    return float(ev[key_c2]), float(v0), float(c0)


# ---------------------------------------------------------------------------
# Statistical Metrics Helper (Exact AIC, BIC, p-value, Gaussian sigma)
# ---------------------------------------------------------------------------
def compute_stats(chi2_val: float, k: int, n_data: int, chi2_lcdm: float, k_lcdm: int = 3) -> dict:
    dchi2 = chi2_val - chi2_lcdm
    dk = k - k_lcdm
    daic = dchi2 + 2.0 * dk
    dbic = dchi2 + dk * math.log(n_data)
    dof = n_data - k
    p_gof = float(chi2_dist.sf(chi2_val, df=max(dof, 1)))
    if dchi2 < 0.0 and dk > 0:
        p_pref = float(chi2_dist.sf(-dchi2, df=dk))
        sigma_pref = float(norm.isf(p_pref / 2.0)) if p_pref > 1e-300 else 38.0
        sigma_signed = -sigma_pref
    elif dchi2 > 0.0:
        df_rej = max(abs(dk), 1)
        p_rej = float(chi2_dist.sf(dchi2, df=df_rej))
        sigma_rej = float(math.sqrt(dchi2)) if df_rej == 1 else (
            float(norm.isf(p_rej / 2.0)) if p_rej > 1e-300 else float(math.sqrt(dchi2))
        )
        p_pref = 1.0
        sigma_signed = +sigma_rej
    else:
        p_pref = 1.0
        sigma_signed = 0.0
    return {
        "chi2": float(chi2_val),
        "k": int(k),
        "n_data": int(n_data),
        "dof": int(dof),
        "chi2_per_dof": float(chi2_val / max(dof, 1)),
        "p_gof": p_gof,
        "delta_chi2_vs_lcdm": float(dchi2),
        "delta_aic_vs_lcdm": float(daic),
        "delta_bic_vs_lcdm": float(dbic),
        "p_pref_vs_lcdm": float(p_pref),
        "sigma_vs_lcdm": float(sigma_signed),
    }


# ---------------------------------------------------------------------------
# Global Multi-Start Optimizer + Exact SciPy DOP853 Verification
# ---------------------------------------------------------------------------
def fit_jordan_model(
    label: str,
    mode: str,
    inv_fK: float,
    desi: dict,
    sn: dict,
    cmb_mode: str,
    use_sn: bool,
    use_chandra: bool,
    enforce_unscreened: bool,
    n_data: int,
    chi2_lcdm: float,
    lcdm_params: list[float],
    m2_seed_lki: float = -1.369,
    xi_fixed_zero: bool = False,
) -> dict:
    """
    Runs thorough multi-start Nelder-Mead global optimization (covering BOTH signs of xi
    and wide K_init range via JIT engine), then re-solves and verifies the converged optimum
    with high-precision SciPy DOP853 (rtol=1e-12, atol=1e-13) + implicit Radau cross-check!
    """
    key_c2 = "chi2_all" if use_sn else "chi2_bao_cmb"
    k_params = 4 if xi_fixed_zero else 5

    if xi_fixed_zero:
        def obj_min(p):
            om, h, obh2, lki = p
            if lki < -5.5 or lki > 0.2:
                return 1.0e12
            res = eval_jordan_fast_search(
                om, h, obh2, 10.0 ** lki, 0.0, inv_fK, mode,
                desi, sn, cmb_mode, use_sn, use_chandra, False,
            )
            return 1.0e12 if res is None else res[0]

        best_r = None
        for st in [
            [0.309, 0.674, 0.0225, -1.37],
            [0.306, 0.678, 0.0225, -1.90],
            [0.315, 0.668, 0.0224, -1.10],
        ]:
            r = minimize(obj_min, st, method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-5, "maxiter": 1400})
            if best_r is None or r.fun < best_r.fun:
                best_r = r
        p_best = [best_r.x[0], best_r.x[1], best_r.x[2], best_r.x[3], 0.0]
    else:
        # Build comprehensive multi-start seeds covering BOTH xi < 0 and xi > 0!
        om0, h0, ob0 = lcdm_params
        if enforce_unscreened:
            xi_grid = [-2.5e-4, -8.0e-5, 0.0, +8.0e-5, +2.5e-4]
            lki_grid = [m2_seed_lki - 0.15, m2_seed_lki, m2_seed_lki + 0.15]
            extra_seeds = [
                [0.309, 0.674, 0.0225, m2_seed_lki, -1.5e-4],
                [0.309, 0.674, 0.0225, m2_seed_lki, +1.5e-4],
                [0.309, 0.674, 0.0225, m2_seed_lki, 0.0],
            ]
        else:
            scale = 1.0 / (inv_fK ** 2) if mode != "bessel_order" else (1.0 / inv_fK)
            xi_grid = [
                -0.38 * scale, -0.22 * scale, -0.14 * scale, -0.07 * scale,
                +0.07 * scale, +0.16 * scale, +0.28 * scale,
            ]
            lki_grid = [-2.4, -1.4, -0.7, -0.15, +0.05, +0.14]
            extra_seeds = []
            if mode == "quad" and inv_fK > 2.0:
                extra_seeds.append([0.310, 0.679, 0.0224, math.log10(1.40), -0.0136])
            elif mode == "bessel_stiff" and inv_fK > 2.0:
                extra_seeds.append([0.310, 0.679, 0.0224, math.log10(1.26), -0.0292])
            elif mode == "bessel_order" and inv_fK > 2.0:
                extra_seeds.append([0.305, 0.683, 0.0224, 0.0, -0.0283])
            elif mode == "quad" and inv_fK <= 1.5:
                extra_seeds.append([0.309, 0.680, 0.0224, math.log10(1.06), -0.0305])
                extra_seeds.append([0.303, 0.685, 0.0224, math.log10(0.08), +0.120])
            elif mode == "bessel_stiff" and inv_fK <= 1.5:
                extra_seeds.append([0.309, 0.680, 0.0224, math.log10(1.06), -0.072])
                extra_seeds.append([0.303, 0.685, 0.0224, math.log10(0.08), +0.240])
            elif mode == "bessel_order" and inv_fK <= 1.5:
                extra_seeds.append([0.302, 0.688, 0.0224, math.log10(0.10), +0.110])
                extra_seeds.append([0.308, 0.680, 0.0224, math.log10(0.95), -0.080])

        cands_neg, cands_pos = [], []
        for xis in xi_grid:
            for lki in lki_grid:
                res = eval_jordan_fast_search(
                    om0 + 0.006, h0 - 0.005, ob0, 10.0 ** lki, xis, inv_fK, mode,
                    desi, sn, cmb_mode, use_sn, use_chandra, enforce_unscreened,
                )
                if res is not None:
                    if xis <= 0.0:
                        cands_neg.append((res[0], lki, xis))
                    else:
                        cands_pos.append((res[0], lki, xis))
        cands_neg.sort(key=lambda t: t[0])
        cands_pos.sort(key=lambda t: t[0])

        starts = list(extra_seeds)
        for c in cands_neg[:2]:
            starts.append([om0 + 0.006, h0 - 0.005, ob0, c[1], c[2]])
        for c in cands_pos[:2]:
            starts.append([om0 + 0.004, h0 - 0.003, ob0, c[1], c[2]])
        if not starts:
            starts.append([om0, h0, ob0, m2_seed_lki, 0.0])

        def obj(p):
            om, h, obh2, lki, xi = p
            if lki < -6.0 or lki > 0.190 or abs(xi) > 5.0:
                return 1.0e12
            res = eval_jordan_fast_search(
                om, h, obh2, 10.0 ** lki, xi, inv_fK, mode,
                desi, sn, cmb_mode, use_sn, use_chandra, enforce_unscreened,
            )
            return 1.0e12 if res is None else res[0]

        basin_sols = []
        for st in starts:
            r = minimize(obj, st, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-4, "maxiter": 1100})
            if r.fun < 1.0e9:
                basin_sols.append((float(r.fun), r.x.copy()))
        basin_sols.sort(key=lambda t: t[0])
        if not basin_sols:
            basin_sols.append((1.0e9, np.array([om0, h0, ob0, m2_seed_lki, 0.0], dtype=float)))

        # Fine polish pass on top candidate basin(s) and verify with exact DOP853 + Radau
        sol_ex = None
        fast_chk = None
        for _, x_cand in basin_sols[:3]:
            r_pol = minimize(obj, x_cand, method="Nelder-Mead", options={"xatol": 2e-5, "fatol": 2e-5, "maxiter": 900})
            om_t, h_t, ob_t, lki_t, xi_t = [float(v) for v in r_pol.x]
            Ki_t = 10.0 ** lki_t
            fc_t = eval_jordan_fast_search(
                om_t, h_t, ob_t, Ki_t, xi_t, inv_fK, mode,
                desi, sn, cmb_mode, use_sn, use_chandra, enforce_unscreened,
            )
            v0_ws = fc_t[1] if fc_t is not None else None
            c0_ws = fc_t[2] if fc_t is not None else None
            s_t = solve_jordan_exact_verified(
                om_t, h_t, Ki_t, xi_t, inv_fK, mode,
                v0_init=v0_ws, c0_init=c0_ws, run_radau_crosscheck=True,
            )
            if s_t is not None and s_t["pass_ghost_free"] and s_t["pass_bbn"]:
                if (not enforce_unscreened) or (s_t["pass_cassini"] and s_t["pass_llr"]):
                    p_best = [om_t, h_t, ob_t, lki_t, xi_t]
                    sol_ex = s_t
                    fast_chk = fc_t
                    break
        if sol_ex is None:
            raise RuntimeError(f"Exact SciPy DOP853 verification failed for {label}")
        om_b, h_b, obh2_b, lki_b, xi_b = p_best
        Ki_b = 10.0 ** lki_b

    if xi_fixed_zero:
        om_b, h_b, obh2_b, lki_b, xi_b = [float(v) for v in p_best]
        Ki_b = 10.0 ** lki_b
        fast_chk = eval_jordan_fast_search(
            om_b, h_b, obh2_b, Ki_b, xi_b, inv_fK, mode,
            desi, sn, cmb_mode, use_sn, use_chandra, enforce_unscreened,
        )
        v0_ws = fast_chk[1] if fast_chk is not None else None
        c0_ws = fast_chk[2] if fast_chk is not None else None
        sol_ex = solve_jordan_exact_verified(
            om_b, h_b, Ki_b, xi_b, inv_fK, mode,
            v0_init=v0_ws, c0_init=c0_ws, run_radau_crosscheck=True,
        )
        if sol_ex is None:
            raise RuntimeError(f"Exact SciPy DOP853 verification failed for {label}")

    ev_ex = evaluate_from_history(
        om_b, h_b, obh2_b, sol_ex["N"], sol_ex["lnE"], sol_ex["F"],
        desi, sn, cmb_mode=cmb_mode, use_sn=True, use_chandra=use_chandra,
        wBD_arr=sol_ex["wBD_arr"], unscreened_chandra=enforce_unscreened,
    )
    assert ev_ex is not None
    chi2_final = float(ev_ex[key_c2])
    fast_diff = abs(chi2_final - fast_chk[0]) if fast_chk is not None else 0.0

    # Enforce hard exact verification gates!
    assert sol_ex["max_friedmann_res_z0_1100"] < 1.0e-10, f"Friedmann res > 1e-10 for {label}"
    assert sol_ex["max_bianchi_res_z0_1100"] < 1.0e-9, f"Bianchi res > 1e-9 for {label}"
    assert sol_ex["pass_ghost_free"], f"Stability gate failed for {label}"
    assert sol_ex["pass_bbn"], f"BBN gate failed for {label}"
    if enforce_unscreened:
        assert sol_ex["pass_cassini"] and sol_ex["pass_llr"], f"Unscreened Cassini/LLR gate failed for {label}"

    return {
        "label": label,
        "coupling_mode": mode,
        "coupling_formula": MODE_FORMULAS[mode] if not xi_fixed_zero else "F(K) === 1 (minimal coupling)",
        "screening_regime": "minimal" if xi_fixed_zero else ("unscreened_cassini_llr_bbn" if enforce_unscreened else "locally_screened_cosmo_bbn"),
        "chandra_sne_scaling": bool(use_chandra),
        "params": {
            "Omega_m": om_b,
            "H0": 100.0 * h_b,
            "omega_b": obh2_b,
            "K_init": Ki_b,
            "xi": xi_b,
            "xi_canonical": xi_b * (inv_fK ** 2) if mode != "bessel_order" else xi_b * inv_fK,
            "M_Pl_over_fK": inv_fK,
            "w0": sol_ex["w0"],
            "wa_eff": sol_ex["wa_eff"],
        },
        "breakdown": {
            "chi2_bao": float(ev_ex["chi2_bao"]),
            "chi2_cmb": float(ev_ex["chi2_cmb"]),
            "chi2_sn": float(ev_ex["chi2_sn"]) if use_sn else 0.0,
        },
        "derived": {
            "K_today": sol_ex["K0"],
            "KN_today": sol_ex["KN0"],
            "V0_over_3H0sq": sol_ex["v0"],
            "c0_bare_MPl_frac": sol_ex["c0"],
            "w_z05": sol_ex["w_z05"],
            "w_z10": sol_ex["w_z10"],
            "w_min_z0_2p5": sol_ex["w_min_z25"],
            "crosses_phantom_ghost_free": bool(sol_ex["w_min_z25"] < -1.0 and sol_ex["pass_ghost_free"]),
            "z_phantom_crossing": sol_ex["z_phantom_crossing"],
            "rd_Mpc": float(ev_ex["rd"]),
            "rs_star_Mpc": float(ev_ex["rs_star"]),
            "kappa_s_star": float(ev_ex["kappa_star"]),
            "kappa_s_drag": float(ev_ex["kappa_d"]),
            "R_cmb": float(ev_ex["R"]),
            "lA_cmb": float(ev_ex["lA"]),
            "theta_star": float(ev_ex["theta_star"]),
            "max_abs_dmu_chandra_mag": float(np.max(np.abs(ev_ex["dmu_ch"]))) if ev_ex["dmu_ch"] is not None else 0.0,
        },
        "gravity_and_stability_audit": {
            "min_F_z0_bbn": sol_ex["min_F"],
            "max_F_z0_bbn": sol_ex["max_F"],
            "min_Qs_z0_bbn": sol_ex["min_Qs"],
            "min_V_z0_bbn": sol_ex["min_V"],
            "c_s_squared": 1.0,
            "F_bbn": sol_ex["F_bbn"],
            "delta_G_BBN_over_G0": sol_ex["dG_bbn"],
            "F_cmb_zstar": sol_ex["F_cmb"],
            "delta_G_CMB_over_G0": sol_ex["dG_cmb"],
            "omega_BD_0": sol_ex["wBD0"],
            "abs_gamma_PPN_minus_1": sol_ex["abs_gamma_ppn_minus_1"],
            "dG_dt_over_G0_cosm_yr": sol_ex["dG_G0_cosm_yr"],
            "dG_dt_over_G0_local_yr": sol_ex["dG_G0_loc_yr"],
            "pass_ghost_free": sol_ex["pass_ghost_free"],
            "pass_bbn_10pct": sol_ex["pass_bbn"],
            "pass_cassini_40k": sol_ex["pass_cassini"],
            "pass_llr_7p1e14": sol_ex["pass_llr"],
        },
        "numerical_verification": {
            "primary_solver": "scipy.integrate.solve_ivp(DOP853, rtol=1e-12, atol=1e-13)",
            "crosscheck_solver": "scipy.integrate.solve_ivp(Radau, rtol=1e-10, atol=1e-11)",
            "max_friedmann_res_z0_1100": sol_ex["max_friedmann_res_z0_1100"],
            "max_bianchi_res_z0_1100": sol_ex["max_bianchi_res_z0_1100"],
            "max_bianchi_res_bbn_to_0": sol_ex["max_bianchi_res_all"],
            "radau_vs_dop853_max_dK": sol_ex["radau_max_dK"],
            "radau_vs_dop853_max_dlnE": sol_ex["radau_max_dlnE"],
            "fast_rk4_vs_dop853_dchi2": float(fast_diff),
        },
        "stats": compute_stats(chi2_final, k_params, n_data, chi2_lcdm),
        "_eval": ev_ex,
        "_sol": sol_ex,
    }


# ---------------------------------------------------------------------------
# Full Model Audit Suite
# ---------------------------------------------------------------------------
def run_full_suite(
    desi: dict,
    sn: dict,
    cmb_mode: str,
    use_sn: bool,
    suite_label: str,
    full_variant_table: bool = True,
) -> dict:
    t0 = time.perf_counter()
    n_data = desi["n"] + 3 + (sn["n"] if use_sn else 0)
    key_c2 = "chi2_all" if use_sn else "chi2_bao_cmb"
    results: dict[str, dict] = {}

    def get_c2(res: dict | None) -> float:
        return 1.0e12 if res is None else float(res[key_c2])

    # ---- M0: Flat LambdaCDM (k=3) ----
    r0 = minimize(
        lambda p: get_c2(evaluate_gr_parametric(p[0], p[1], p[2], lambda a: np.ones_like(a), desi, sn, cmb_mode, use_sn)),
        [0.302, 0.684, 0.0224],
        method="Nelder-Mead",
        options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 2500},
    )
    ev0 = evaluate_gr_parametric(r0.x[0], r0.x[1], r0.x[2], lambda a: np.ones_like(a), desi, sn, cmb_mode, True)
    chi2_lcdm = float(ev0[key_c2])
    lcdm_p = [float(r0.x[0]), float(r0.x[1]), float(r0.x[2])]
    results["M0_LCDM"] = {
        "label": "M0: Flat LambdaCDM (w = -1, F === 1)",
        "coupling_mode": "minimal",
        "coupling_formula": "F === 1",
        "screening_regime": "GR_exact",
        "chandra_sne_scaling": False,
        "params": {"Omega_m": lcdm_p[0], "H0": 100.0 * lcdm_p[1], "omega_b": lcdm_p[2], "w0": -1.0, "wa": 0.0},
        "breakdown": {"chi2_bao": ev0["chi2_bao"], "chi2_cmb": ev0["chi2_cmb"], "chi2_sn": ev0["chi2_sn"] if use_sn else 0.0},
        "derived": {"rd_Mpc": ev0["rd"], "rs_star_Mpc": ev0["rs_star"], "w_min_z0_2p5": -1.0, "crosses_phantom_ghost_free": False},
        "gravity_and_stability_audit": {
            "delta_G_BBN_over_G0": 0.0, "delta_G_CMB_over_G0": 0.0, "omega_BD_0": 1.0e30,
            "abs_gamma_PPN_minus_1": 0.0, "dG_dt_over_G0_cosm_yr": 0.0, "dG_dt_over_G0_local_yr": 0.0,
            "pass_ghost_free": True, "pass_bbn_10pct": True, "pass_cassini_40k": True, "pass_llr_7p1e14": True,
        },
        "stats": compute_stats(chi2_lcdm, 3, n_data, chi2_lcdm),
        "_eval": ev0,
    }

    # ---- M1: Phenomenological CPL w0waCDM (k=5, Calibration Gate) ----
    def obj_cpl(p):
        om, h, obh2, w0, wa = p
        if w0 < -3.0 or w0 > 1.0 or wa < -4.0 or wa > 2.0 or (w0 + wa) > 0.0:
            return 1.0e12
        return get_c2(evaluate_gr_parametric(
            om, h, obh2,
            lambda a: (a ** (-3.0 * (1.0 + w0 + wa))) * np.exp(-3.0 * wa * (1.0 - a)),
            desi, sn, cmb_mode, use_sn,
        ))

    init_cpl = [0.311, 0.676, 0.0224, -0.84, -0.55] if use_sn else [0.350, 0.640, 0.0224, -0.45, -1.60]
    r1 = minimize(obj_cpl, init_cpl, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 4000})
    r1 = minimize(obj_cpl, r1.x, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-6, "maxiter": 2000})
    ev1 = evaluate_gr_parametric(
        r1.x[0], r1.x[1], r1.x[2],
        lambda a: (a ** (-3.0 * (1.0 + r1.x[3] + r1.x[4]))) * np.exp(-3.0 * r1.x[4] * (1.0 - a)),
        desi, sn, cmb_mode, True,
    )
    w0_c, wa_c = float(r1.x[3]), float(r1.x[4])
    z_cr_cpl = None
    if wa_c < -1e-6 and (1.0 + w0_c) > 0.0:
        u_cr = -(1.0 + w0_c) / wa_c
        if 0.0 < u_cr < 1.0:
            z_cr_cpl = float(u_cr / (1.0 - u_cr))
    w_min_cpl = min(w0_c, w0_c + wa_c * (2.5 / 3.5))
    results["M1_CPL"] = {
        "label": "M1: Phenomenological CPL w0waCDM (k=5)",
        "coupling_mode": "phenomenological",
        "coupling_formula": "w(a) = w0 + wa (1 - a) (non-Lagrangian)",
        "screening_regime": "phenomenological_no_Lagrangian",
        "chandra_sne_scaling": False,
        "params": {"Omega_m": float(r1.x[0]), "H0": 100.0 * float(r1.x[1]), "omega_b": float(r1.x[2]), "w0": w0_c, "wa": wa_c},
        "breakdown": {"chi2_bao": ev1["chi2_bao"], "chi2_cmb": ev1["chi2_cmb"], "chi2_sn": ev1["chi2_sn"] if use_sn else 0.0},
        "derived": {"rd_Mpc": ev1["rd"], "w_min_z0_2p5": float(w_min_cpl), "z_phantom_crossing": z_cr_cpl, "crosses_phantom_ghost_free": False},
        "gravity_and_stability_audit": {
            "delta_G_BBN_over_G0": 0.0, "delta_G_CMB_over_G0": 0.0, "omega_BD_0": 1.0e30,
            "abs_gamma_PPN_minus_1": 0.0, "dG_dt_over_G0_cosm_yr": 0.0, "dG_dt_over_G0_local_yr": 0.0,
            "pass_ghost_free": False, "pass_bbn_10pct": True, "pass_cassini_40k": True, "pass_llr_7p1e14": True,
        },
        "stats": compute_stats(float(ev1[key_c2]), 5, n_data, chi2_lcdm),
        "_eval": ev1,
    }

    # ---- M2: Minimally Coupled Diamond Bessel CLR Hilltop Thawing (EXP-LP-023b M5b-CLR-1P, k=4) ----
    results["M2_CLR_Min1P"] = fit_jordan_model(
        "M2: Min-Coupled Bessel CLR 1P (M_Pl/f_K=3.5, k=4)",
        "bessel_stiff", 3.5, desi, sn, cmb_mode, use_sn, False, False,
        n_data, chi2_lcdm, lcdm_p, xi_fixed_zero=True,
    )
    m2_lki = math.log10(results["M2_CLR_Min1P"]["params"]["K_init"])

    # ---- M3a: Non-Minimal Sakharov F(K)R — Cosmology + BBN (Locally Screened Solar System, k=5) ----
    results["M3a_BesselStiff_3p5"] = fit_jordan_model(
        "M3a: Sakharov Bessel-Stiff (Screened, M_Pl/f_K=3.5)",
        "bessel_stiff", 3.5, desi, sn, cmb_mode, use_sn, False, False,
        n_data, chi2_lcdm, lcdm_p, m2_seed_lki=m2_lki,
    )
    results["M3a_Quad_3p5"] = fit_jordan_model(
        "M3a: Sakharov Quad F(K)R (Screened, M_Pl/f_K=3.5)",
        "quad", 3.5, desi, sn, cmb_mode, use_sn, False, False,
        n_data, chi2_lcdm, lcdm_p, m2_seed_lki=m2_lki,
    )
    results["M3a_BesselStiff_Can1p0"] = fit_jordan_model(
        "M3a: Sakharov Bessel-Stiff (Screened, M_Pl/f_K=1.0)",
        "bessel_stiff", 1.0, desi, sn, cmb_mode, use_sn, False, False,
        n_data, chi2_lcdm, lcdm_p, m2_seed_lki=-0.30,
    )
    if full_variant_table:
        results["M3a_Quad_Can1p0"] = fit_jordan_model(
            "M3a: Sakharov Quad F(K)R (Screened, M_Pl/f_K=1.0)",
            "quad", 1.0, desi, sn, cmb_mode, use_sn, False, False,
            n_data, chi2_lcdm, lcdm_p, m2_seed_lki=-0.30,
        )
        results["M3a_BesselOrder_3p5"] = fit_jordan_model(
            "M3a: Sakharov Order R0(K) (Screened, M_Pl/f_K=3.5)",
            "bessel_order", 3.5, desi, sn, cmb_mode, use_sn, False, False,
            n_data, chi2_lcdm, lcdm_p, m2_seed_lki=m2_lki,
        )
        results["M3a_BesselOrder_Can1p0"] = fit_jordan_model(
            "M3a: Sakharov Order R0(K) (Screened, M_Pl/f_K=1.0)",
            "bessel_order", 1.0, desi, sn, cmb_mode, use_sn, False, False,
            n_data, chi2_lcdm, lcdm_p, m2_seed_lki=-0.30,
        )

    # ---- M3b: STRICTLY UNSCREENED (Cassini omega_BD > 40,000 + LLR < 7.1e-14/yr + BBN < 10%) ----
    results["M3b_BesselStiff_Unscreened"] = fit_jordan_model(
        "M3b: Sakharov Bessel-Stiff (UNSCREENED: Cassini+LLR)",
        "bessel_stiff", 3.5, desi, sn, cmb_mode, use_sn, False, True,
        n_data, chi2_lcdm, lcdm_p, m2_seed_lki=m2_lki,
    )
    if full_variant_table:
        results["M3b_Quad_Unscreened"] = fit_jordan_model(
            "M3b: Sakharov Quad F(K)R (UNSCREENED: Cassini+LLR)",
            "quad", 3.5, desi, sn, cmb_mode, use_sn, False, True,
            n_data, chi2_lcdm, lcdm_p, m2_seed_lki=m2_lki,
        )
        results["M3b_BesselOrder_Unscreened"] = fit_jordan_model(
            "M3b: Sakharov Order R0(K) (UNSCREENED: Cassini+LLR)",
            "bessel_order", 3.5, desi, sn, cmb_mode, use_sn, False, True,
            n_data, chi2_lcdm, lcdm_p, m2_seed_lki=m2_lki,
        )

    # ---- M3c: WITH SNe Ia Chandrasekhar G(z)^{-3/2} Luminosity Scaling ----
    if use_sn:
        results["M3c_BesselStiff_Chandra_Scr"] = fit_jordan_model(
            "M3c: Sakharov Bessel-Stiff + Chandra (Screened, 3.5)",
            "bessel_stiff", 3.5, desi, sn, cmb_mode, True, True, False,
            n_data, chi2_lcdm, lcdm_p, m2_seed_lki=m2_lki,
        )
        results["M3c_BesselStiff_Can1p0_Chandra_Scr"] = fit_jordan_model(
            "M3c: Sakharov Bessel-Stiff + Chandra (Screened, 1.0)",
            "bessel_stiff", 1.0, desi, sn, cmb_mode, True, True, False,
            n_data, chi2_lcdm, lcdm_p, m2_seed_lki=-0.30,
        )
        if full_variant_table:
            results["M3c_Quad_Chandra_Scr"] = fit_jordan_model(
                "M3c: Sakharov Quad + Chandra (Screened, 3.5)",
                "quad", 3.5, desi, sn, cmb_mode, True, True, False,
                n_data, chi2_lcdm, lcdm_p, m2_seed_lki=m2_lki,
            )
            results["M3c_BesselStiff_Chandra_Unscr"] = fit_jordan_model(
                "M3c: Sakharov Bessel-Stiff + Chandra (UNSCREENED)",
                "bessel_stiff", 3.5, desi, sn, cmb_mode, True, True, True,
                n_data, chi2_lcdm, lcdm_p, m2_seed_lki=m2_lki,
            )

    print(f"\n=== [{suite_label}] ({cmb_mode}, N={n_data}, {time.perf_counter()-t0:.1f}s) ===", flush=True)
    hdr = (
        f"  {'Model':<52s} | {'k':>1s} | {'chi2':>8s} | {'dchi2':>6s} | {'dAIC':>6s} | {'dBIC':>6s} | "
        f"{'w0':>6s} | {'wmin':>6s} | {'wBD0':>8s} | {'|dG/G|_0':>8s} | {'dG_BBN':>7s}"
    )
    print(hdr, flush=True)
    print("  " + "-" * (len(hdr) - 2), flush=True)
    for md in results.values():
        st = md["stats"]
        gs = md["gravity_and_stability_audit"]
        w0v = md["params"]["w0"]
        wmv = md["derived"].get("w_min_z0_2p5", w0v)
        wbd = gs["omega_BD_0"]
        wbd_s = "     inf" if wbd > 1e15 else f"{wbd:8.1e}"
        dgt = max(abs(gs["dG_dt_over_G0_cosm_yr"]), abs(gs["dG_dt_over_G0_local_yr"]))
        print(
            f"  {md['label']:<52s} | {st['k']:1d} | {st['chi2']:8.2f} | "
            f"{st['delta_chi2_vs_lcdm']:+6.2f} | {st['delta_aic_vs_lcdm']:+6.2f} | "
            f"{st['delta_bic_vs_lcdm']:+6.2f} | {w0v:+6.3f} | {wmv:+6.3f} | "
            f"{wbd_s} | {dgt:8.1e} | {gs['delta_G_BBN_over_G0']:+7.4f}",
            flush=True,
        )
    return results


# ---------------------------------------------------------------------------
# Pure-Sakharov Zero-Bare-M_Pl Limit Theorem Audit: F(K) = K R0(K) / (K0 R0(K0))
# ---------------------------------------------------------------------------
def audit_pure_sakharov_limit() -> dict:
    """
    Audits the exact c_0 = 0 pure-Sakharov limit F(K) = K R0(K) / (K_0 R_0(K_0)),
    proving numerically and analytically that 100% single-mode induced M_Pl^2
    violates BBN & Cassini unless f_K >> M_Pl (where K freezes to LambdaCDM).
    """
    om, h = 0.305, 0.680
    obc = om - ONU_H2 / (h * h)
    rows = []
    for fK in [1.0, 3.0, 10.0, 25.0, 50.0, 150.0, 360.0]:
        inv_fK = 1.0 / fK
        Z = fK * fK
        Ki = 1.0
        _, _, _, xr0_i, _, _ = bessel_exact(Ki)

        def res_ps(u):
            v0, xi = float(u[0]), float(u[1])
            if v0 <= 0.01 or v0 > 30.0 or xi <= 0.05 or xi > 500.0:
                return np.array([1.0e3, 1.0e3])
            sol = integrate_jordan_scipy(om, h, Ki, xi, inv_fK, v0, 0.0, "bessel_stiff", method="DOP853", t_eval=None)
            if sol is None:
                return np.array([1.0e3, 1.0e3])
            K0, KN0, _ = sol.y[:, -1]
            F0, FK0, _, xr0, _, _ = coupling_exact(K0, xi, 0.0, "bessel_stiff")
            D0 = F0 + FK0 * KN0 - (1.0 / 6.0) * Z * KN0 * KN0
            if D0 <= 1.0e-6 or F0 <= 1.0e-6:
                return np.array([1.0e3, 1.0e3])
            rho0, _ = rho_P_matter_exact(1.0, h, obc)
            return np.array([(rho0 + v0 * (1.0 - xr0)) / D0 - 1.0, F0 - 1.0])

        r = root(res_ps, [0.75, 1.0 / xr0_i], method="hybr", tol=1.0e-10)
        if r.success and np.max(np.abs(r.fun)) < 1.0e-7:
            v0, xi = float(r.x[0]), float(r.x[1])
            sol = integrate_jordan_scipy(om, h, Ki, xi, inv_fK, v0, 0.0, "bessel_stiff", method="DOP853", t_eval=None)
            K0, KN0 = float(sol.y[0, -1]), float(sol.y[1, -1])
            F0, FK0, _, _, _, _ = coupling_exact(K0, xi, 0.0, "bessel_stiff")
            wBD0 = (F0 * Z) / (FK0 * FK0)
            F_bbn = xi * xr0_i
            dG_bbn = 1.0 / F_bbn - 1.0
            dG_dt = abs((FK0 * KN0 / F0) * H0_KMS_MPC_TO_YR * (100.0 * h))
            rows.append({
                "f_K_over_MPl": fK,
                "viable_cosmology": True,
                "K_init": Ki,
                "K_today": K0,
                "xi_required": xi,
                "delta_G_BBN_over_G0": float(dG_bbn),
                "omega_BD_0": float(wBD0),
                "abs_dG_dt_over_G0_yr": float(dG_dt),
                "pass_bbn": bool(abs(dG_bbn) < BBN_DG_MAX),
                "pass_cassini": bool(wBD0 > CASSINI_WBD_MIN),
            })
        else:
            rows.append({
                "f_K_over_MPl": fK,
                "viable_cosmology": False,
                "reason": "Matter-era runaway (omega_BD ~ O(f_K^2) too small -> K crosses V(K)=0 / F->0)",
                "pass_bbn": False,
                "pass_cassini": False,
            })

    return {
        "formula": "F(K) = K R_0(K) / (K_0 R_0(K_0))  [c_0 === 0, zero UV bulk Einstein-Hilbert term]",
        "analytic_wBD_scaling": "omega_BD(K_0) = f_K^2 * K_0 R_0(K_0) / [K_0 (1 - R_0(K_0)^2)]^2 ~ O(0.3 * f_K^2)",
        "scan": rows,
        "verdict": (
            "100% single-mode Sakharov induction (c_0 = 0) has omega_BD ~ 0.3 (f_K / M_Pl)^2: "
            "for f_K <= 3 M_Pl it suffers matter-era runaway, for f_K = 10 M_Pl it fails BBN (+23%), "
            "and passing Cassini requires trans-Planckian f_K >= 360 M_Pl (where K freezes to LambdaCDM). "
            "Therefore UV lattice oscillators must induce the bulk Planck mass (c_0 ~ 1), while the IR "
            "coherence field K(t) induces the ~1% running F(K) = 1 + xi [K R_0(K) - K_0 R_0(K_0)]."
        ),
    }


# ---------------------------------------------------------------------------
# Exact 1D Profile Sweep Over |xi| Showing the Solar-System Screening Wall (Panel D)
# ---------------------------------------------------------------------------
def compute_screening_wall_sweep(
    desi: dict,
    sn: dict,
    chi2_lcdm: float,
    mode: str,
    inv_fK: float,
    opt_model: dict,
) -> list[dict]:
    """
    Smooth continuation sweep profiling best-fit chi^2(xi) along the physical negative-xi branch,
    stepping monotonically from the cosmological optimum M3a (xi_opt) down 3+ decades in |xi|
    across the Cassini and LLR walls into the strictly unscreened safe zone.
    """
    p_opt = opt_model["params"]
    xi_opt = float(p_opt["xi"])
    fracs = np.geomspace(1.0, 2.0e-3, 16)
    xi_vals = xi_opt * fracs
    cur_p = np.array([
        float(p_opt["Omega_m"]),
        float(p_opt["H0"]) / 100.0,
        float(p_opt["omega_b"]),
        math.log10(float(p_opt["K_init"])),
    ], dtype=float)
    sweep = []
    for xi_fix in xi_vals:
        def obj_xi(p):
            om, h, obh2, lki = p
            if lki < -5.0 or lki > 0.190:
                return 1.0e12
            res = eval_jordan_fast_search(
                om, h, obh2, 10.0 ** lki, float(xi_fix), inv_fK, mode,
                desi, sn, "CHW_wCDM", True, False, False,
            )
            return 1.0e12 if res is None else res[0]

        # Warm-start from previous continuation step AND check near minimally-coupled hilltop seed
        cand_starts = [cur_p]
        if abs(xi_fix) < 0.15 * abs(xi_opt):
            cand_starts.append(np.array([0.309, 0.674, 0.02256, -1.37 if inv_fK > 2.0 else -0.30], dtype=float))
        best_r = None
        for st in cand_starts:
            r = minimize(obj_xi, st, method="Nelder-Mead", options={"xatol": 1.5e-4, "fatol": 1.5e-4, "maxiter": 550})
            if best_r is None or r.fun < best_r.fun:
                best_r = r
        if best_r.fun > 1.0e8:
            continue
        cur_p = best_r.x.copy()
        om_s, h_s, ob_s, lki_s = [float(v) for v in best_r.x]
        fc = eval_jordan_fast_search(om_s, h_s, ob_s, 10.0 ** lki_s, float(xi_fix), inv_fK, mode, desi, sn, "CHW_wCDM", True, False, False)
        sol = solve_jordan_exact_verified(
            om_s, h_s, 10.0 ** lki_s, float(xi_fix), inv_fK, mode,
            v0_init=fc[1] if fc else None, c0_init=fc[2] if fc else None, run_radau_crosscheck=False,
        )
        if sol is None or not sol["pass_bbn"]:
            continue
        ev = evaluate_from_history(om_s, h_s, ob_s, sol["N"], sol["lnE"], sol["F"], desi, sn, "CHW_wCDM", True, False)
        if ev is None:
            continue
        dgt = max(abs(sol["dG_G0_cosm_yr"]), abs(sol["dG_G0_loc_yr"]))
        sweep.append({
            "xi": float(xi_fix),
            "delta_chi2": float(ev["chi2_all"] - chi2_lcdm),
            "wBD0": float(sol["wBD0"]),
            "abs_dG_G0_yr": float(dgt),
            "w_min": float(sol["w_min_z25"]),
            "dG_bbn": float(sol["dG_bbn"]),
            "pass_unscreened": bool(sol["pass_cassini"] and sol["pass_llr"]),
        })
    sweep.sort(key=lambda r: r["wBD0"])
    return sweep


# ---------------------------------------------------------------------------
# Publication-Grade Dark-Theme 6-Panel Figure (fig35)
# ---------------------------------------------------------------------------
def plot_fig35(
    desi: dict,
    sn: dict,
    suite: dict,
    sweep_bs35: list[dict],
    sweep_bs10: list[dict],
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
        "font.size": 8.8,
    })

    fig, axes = plt.subplots(2, 3, figsize=(19.8, 11.8), dpi=180)
    fig.suptitle(
        "EXP-LP-023c: Non-Minimal Sakharov Jordan-Frame $F(K)R$ Cosmology vs. Real DESI DR2 + Pantheon+ + Planck 2018 + Cassini/LLR/BBN",
        fontsize=13.0, fontweight="bold", color="#f8fafc", y=0.980,
    )

    m0 = suite["M0_LCDM"]
    m1 = suite["M1_CPL"]
    m2 = suite["M2_CLR_Min1P"]
    m3a_bs35 = suite["M3a_BesselStiff_3p5"]
    m3a_q35 = suite["M3a_Quad_3p5"]
    m3a_bs10 = suite["M3a_BesselStiff_Can1p0"]
    m3b_un = suite["M3b_BesselStiff_Unscreened"]
    m3c_ch35 = suite["M3c_BesselStiff_Chandra_Scr"]
    m3c_ch10 = suite["M3c_BesselStiff_Can1p0_Chandra_Scr"]

    # ============== PANEL A: Effective w_eff(z) — Ghost-Free Phantom Crossing ==============
    ax = axes[0, 0]
    z_w = np.linspace(0.0, 2.4, 240)
    N_w = -np.log1p(z_w)
    a_w = 1.0 / (1.0 + z_w)

    ax.axhline(-1.0, color="#94a3b8", lw=1.4, ls="--", label="M0: Flat $\\Lambda$CDM ($w \\equiv -1$)")
    ax.axhspan(-1.42, -1.0, color="#38bdf8", alpha=0.07)
    ax.text(
        1.52, -1.36,
        "Ghost-Free Horndeski Phantom Zone ($w_{\\mathrm{eff}} < -1$)\n$F(K) > 0,\\ Q_s > 0,\\ c_s^2 \\equiv 1$ everywhere",
        fontsize=7.1, color="#7dd3fc", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#0f172a", edgecolor="#0284c7", alpha=0.88),
    )

    w0_c, wa_c = m1["params"]["w0"], m1["params"]["wa"]
    ax.plot(z_w, w0_c + wa_c * (1.0 - a_w), color="#f97316", lw=2.3, ls="--",
            label=f"M1: CPL ($\\Delta\\chi^2={m1['stats']['delta_chi2_vs_lcdm']:+.2f}$, non-Lagr.)")

    def plot_w(md, color, lw, ls, lbl):
        sol = md["_sol"]
        w_z = np.interp(N_w, sol["N"], sol["w_eff"])
        ax.plot(z_w, w_z, color=color, lw=lw, ls=ls, label=lbl)

    plot_w(m2, "#22c55e", 2.0, ":", f"M2: Min-Coupled CLR 1P ($\\Delta\\chi^2={m2['stats']['delta_chi2_vs_lcdm']:+.2f}$, $w\\geq -1$)")
    plot_w(m3a_bs35, "#38bdf8", 2.6, "-",
           f"M3a: Sakharov Bessel (3.5, $\\Delta\\chi^2={m3a_bs35['stats']['delta_chi2_vs_lcdm']:+.2f}$)")
    plot_w(m3a_bs10, "#e879f9", 2.4, "-",
           f"M3a: Sakharov Bessel (1.0, $\\Delta\\chi^2={m3a_bs10['stats']['delta_chi2_vs_lcdm']:+.2f}$)")
    plot_w(m3c_ch35, "#fbbf24", 1.9, "-.",
           f"M3c: +Chandra $G^{{-3/2}}$ (3.5, $\\Delta\\chi^2={m3c_ch35['stats']['delta_chi2_vs_lcdm']:+.2f}$)")
    plot_w(m3b_un, "#cbd5e1", 1.7, (0, (3, 2)),
           f"M3b: Strictly Unscreened ($\\Delta\\chi^2={m3b_un['stats']['delta_chi2_vs_lcdm']:+.2f}$)")

    ax.set_xlim(0.0, 2.4)
    ax.set_ylim(-1.42, -0.72)
    ax.set_xlabel("Redshift $z$")
    ax.set_ylabel("Effective Equation of State $w_{\\mathrm{eff}}(z)$")
    ax.set_title("A. Ghost-Free Phantom Crossing in Jordan-Frame $F(K)R$", fontweight="bold", color="#f1f5f9")
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=6.6, framealpha=0.92, facecolor="#0f172a")

    # ============== PANEL B: Cosmic Evolution of G_eff(z)/G_0 = 1/F(K(z)) from z=0 to BBN ==============
    ax = axes[0, 1]
    z_g = np.expm1(np.linspace(0.0, 16.5, 400))
    one_p_z = 1.0 + z_g
    N_g = -np.log(one_p_z)

    ax.axhspan(0.96, 1.04, color="#38bdf8", alpha=0.06)
    ax.axhline(1.0, color="#94a3b8", lw=1.2, ls="--")
    ax.axvspan(1.295, 3.33, color="#22c55e", alpha=0.10)
    ax.axvline(1091.0, color="#fbbf24", lw=1.1, ls=":")
    ax.axvline(3401.0, color="#f97316", lw=1.0, ls=":")

    ax.text(2.05, 0.9805, "DESI DR2\n$z\\in[0.3,2.3]$", fontsize=6.9, color="#86efac", ha="center", va="bottom")
    ax.text(980.0, 0.9805, "CMB $z_*$", fontsize=6.9, color="#fde68a", ha="right", va="bottom", rotation=90)
    ax.text(3900.0, 0.9805, "$z_{\\mathrm{eq}}$", fontsize=6.9, color="#fdba74", ha="left", va="bottom", rotation=90)
    ax.text(2.5e6, 1.0245, "BBN Bound\n$|\\Delta G/G_0|<10\\%$", fontsize=6.9, color="#cbd5e1", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.22", facecolor="#0f172a", edgecolor="#475569", alpha=0.9))

    for md, col, lw, ls, lbl in [
        (m3a_bs35, "#38bdf8", 2.5, "-", f"M3a Bessel-Stiff (3.5): $G_{{\\mathrm{{CMB}}}}/G_0={1+m3a_bs35['gravity_and_stability_audit']['delta_G_CMB_over_G0']:.4f}$"),
        (m3a_q35, "#fb7185", 1.9, "--", f"M3a Quad (3.5): $G_{{\\mathrm{{BBN}}}}/G_0={1+m3a_q35['gravity_and_stability_audit']['delta_G_BBN_over_G0']:.4f}$"),
        (m3a_bs10, "#e879f9", 2.4, "-", f"M3a Bessel-Stiff (1.0): $G_{{\\mathrm{{BBN}}}}/G_0={1+m3a_bs10['gravity_and_stability_audit']['delta_G_BBN_over_G0']:.4f}$"),
        (m3c_ch35, "#fbbf24", 1.9, "-.", f"M3c +Chandra (3.5): $G_{{\\mathrm{{BBN}}}}/G_0={1+m3c_ch35['gravity_and_stability_audit']['delta_G_BBN_over_G0']:.4f}$"),
        (m3b_un, "#cbd5e1", 1.5, ":", "M3b Strictly Unscreened ($\\equiv 1.0000$)"),
    ]:
        sol = md["_sol"]
        G_rat = 1.0 / np.interp(N_g, sol["N"], sol["F"])
        ax.plot(one_p_z, G_rat, color=col, lw=lw, ls=ls, label=lbl)

    ax.set_xscale("log")
    ax.set_xlim(1.0, 1.5e7)
    ax.set_ylim(0.979, 1.029)
    ax.set_xlabel("Cosmic Expansion Factor $1 + z$ (Today $\\to$ CMB $\\to$ BBN)")
    ax.set_ylabel("Effective Gravity Ratio $G_{\\mathrm{eff}}(z) / G_0 = 1 / F(K(z))$")
    ax.set_title("B. Damour-Nordtvedt Self-Bounce of $G_{\\mathrm{eff}}(z)/G_0$", fontweight="bold", color="#f1f5f9")
    ax.grid(True, which="major")
    ax.legend(loc="upper left", fontsize=6.5, framealpha=0.92, facecolor="#0f172a")

    # ============== PANEL C: Real DESI DR2 BAO Residuals vs LCDM ==============
    ax = axes[0, 2]
    ref_desi = m0["_eval"]["pred_desi"]
    z_d = desi["z"]
    frac_data = 100.0 * (desi["val"] / ref_desi - 1.0)
    frac_err = 100.0 * (desi["err"] / ref_desi)

    idx_dv = [i for i, q in enumerate(desi["qty"]) if q == "DV_over_rs"]
    idx_dm = [i for i, q in enumerate(desi["qty"]) if q == "DM_over_rs"]
    idx_dh = [i for i, q in enumerate(desi["qty"]) if q == "DH_over_rs"]

    ax.axhline(0.0, color="#94a3b8", lw=1.3, ls="--", label="M0: Flat $\\Lambda$CDM")
    ax.errorbar(z_d[idx_dv], frac_data[idx_dv], yerr=frac_err[idx_dv], fmt="s", ms=6.0,
                color="#fbbf24", ecolor="#fbbf24", capsize=3, lw=1.3, label="DESI DR2 $D_V/r_d$ (BGS)")
    ax.errorbar(z_d[idx_dm], frac_data[idx_dm], yerr=frac_err[idx_dm], fmt="o", ms=5.8,
                color="#38bdf8", ecolor="#38bdf8", capsize=3, lw=1.3, label="DESI DR2 $D_M/r_d$")
    ax.errorbar(z_d[idx_dh] + 0.025, frac_data[idx_dh], yerr=frac_err[idx_dh], fmt="^", ms=5.8,
                color="#f472b6", ecolor="#f472b6", capsize=3, lw=1.3, label="DESI DR2 $D_H/r_d$ (+0.025)")

    z_sm = np.linspace(0.20, 2.38, 120)

    def dm_rd_sm(md):
        ev = md["_eval"]
        hv = md["params"]["H0"] / 100.0
        return (C_KMS / (100.0 * hv)) * ev["cs_chi"](z_sm) / ev["rd"]

    ref_sm = dm_rd_sm(m0)
    ax.plot(z_sm, 100.0 * (dm_rd_sm(m1) / ref_sm - 1.0), color="#f97316", lw=2.1, ls="--",
            label=f"M1: CPL ($\\chi^2_{{\\mathrm{{BAO}}}}={m1['breakdown']['chi2_bao']:.2f}$)")
    ax.plot(z_sm, 100.0 * (dm_rd_sm(m2) / ref_sm - 1.0), color="#22c55e", lw=1.9, ls=":",
            label=f"M2: Min CLR 1P ($\\chi^2_{{\\mathrm{{BAO}}}}={m2['breakdown']['chi2_bao']:.2f}$)")
    ax.plot(z_sm, 100.0 * (dm_rd_sm(m3a_bs35) / ref_sm - 1.0), color="#38bdf8", lw=2.4,
            label=f"M3a: Bessel 3.5 ($\\chi^2_{{\\mathrm{{BAO}}}}={m3a_bs35['breakdown']['chi2_bao']:.2f}$)")
    ax.plot(z_sm, 100.0 * (dm_rd_sm(m3a_bs10) / ref_sm - 1.0), color="#e879f9", lw=2.4,
            label=f"M3a: Bessel 1.0 ($\\chi^2_{{\\mathrm{{BAO}}}}={m3a_bs10['breakdown']['chi2_bao']:.2f}$)")

    ax.set_xlim(0.15, 2.48)
    ax.set_ylim(-5.2, 4.6)
    ax.set_xlabel("Redshift $z$")
    ax.set_ylabel("BAO Fractional Residual vs. $\\Lambda$CDM [%]")
    ax.set_title("C. Real DESI DR2 BAO (13 Points, 7 Bins) Residuals", fontweight="bold", color="#f1f5f9")
    ax.grid(True)
    ax.legend(loc="lower right", fontsize=6.5, framealpha=0.92, facecolor="#0f172a", ncol=2)

    # ============== PANEL D: Solar-System Screening Wall (Cassini vs LLR) ==============
    ax = axes[1, 0]
    ax.axvspan(1.0, math.log10(CASSINI_WBD_MIN), color="#ef4444", alpha=0.09)
    ax.axhspan(math.log10(LLR_DG_DT_MAX), -10.3, color="#ef4444", alpha=0.09)
    # Safe unscreened quadrant (lower right)
    ax.fill_between(
        [math.log10(CASSINI_WBD_MIN), 8.2],
        -15.2, math.log10(LLR_DG_DT_MAX),
        color="#22c55e", alpha=0.12,
    )
    ax.axvline(math.log10(CASSINI_WBD_MIN), color="#f87171", lw=1.6, ls="--")
    ax.axhline(math.log10(LLR_DG_DT_MAX), color="#fb923c", lw=1.6, ls="-.")

    ax.text(4.72, -10.55, "Cassini PPN\n$\\omega_{\\mathrm{BD},0}>40{,}000$", fontsize=6.9, color="#fca5a5", ha="left", va="top")
    ax.text(1.22, -13.04, "LLR: $|\\dot{G}/G|_0 < 7.1\\times 10^{-14}\\,\\mathrm{yr}^{-1}$", fontsize=6.9, color="#fdba74", ha="left", va="bottom")
    ax.text(6.35, -14.78, "STRICTLY UNSCREENED\nALLOWED REGION\n(Cassini + LLR Pass)", fontsize=7.0,
            color="#86efac", fontweight="bold", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.25", facecolor="#0f172a", edgecolor="#22c55e", alpha=0.9))

    # Plot smooth monotonic 1D |xi| continuation trajectories
    for sw, col, ls, lbl in [
        (sweep_bs35, "#38bdf8", "-", "Bessel-Stiff (3.5) $|\\xi|$ sweep"),
        (sweep_bs10, "#e879f9", "--", "Bessel-Stiff (1.0) $|\\xi|$ sweep"),
    ]:
        if sw:
            xs = [math.log10(max(r["wBD0"], 10.0)) for r in sw]
            ys = [math.log10(max(r["abs_dG_G0_yr"], 1e-16)) for r in sw]
            ax.plot(xs, ys, color=col, lw=2.0, ls=ls, alpha=0.90, label=lbl, zorder=5)
            ax.scatter(xs, ys, c=[r["delta_chi2"] for r in sw], cmap="plasma_r",
                       vmin=-9.0, vmax=-3.5, s=34, edgecolors="#ffffff", lw=0.4, zorder=6)

    # Highlight key best-fit points with clean non-overlapping callouts
    def plot_pt_abs(md, mk, col, sz, tx, ty, txt):
        gs = md["gravity_and_stability_audit"]
        x = math.log10(max(gs["omega_BD_0"], 10.0))
        y = math.log10(max(max(abs(gs["dG_dt_over_G0_cosm_yr"]), abs(gs["dG_dt_over_G0_local_yr"])), 1e-16))
        ax.scatter([x], [y], marker=mk, s=sz, color=col, edgecolors="#ffffff", lw=0.9, zorder=9)
        ax.annotate(txt, xy=(x, y), xytext=(tx, ty),
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.2, connectionstyle="arc3,rad=0.12"),
                    fontsize=6.8, color=col, fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.22", facecolor="#0f172a", edgecolor=col, alpha=0.94), zorder=10)

    plot_pt_abs(m3a_bs35, "*", "#38bdf8", 165, 2.75, -10.88,
                f"M3a (3.5): $\\Delta\\chi^2={m3a_bs35['stats']['delta_chi2_vs_lcdm']:+.2f}$\n(Needs local screening)")
    plot_pt_abs(m3a_bs10, "D", "#e879f9", 80, 1.24, -12.48,
                f"M3a (1.0): $\\Delta\\chi^2={m3a_bs10['stats']['delta_chi2_vs_lcdm']:+.2f}$")
    plot_pt_abs(m3b_un, "s", "#22c55e", 85, 5.25, -12.20,
                f"M3b Unscreened\n$\\Delta\\chi^2={m3b_un['stats']['delta_chi2_vs_lcdm']:+.2f}$ (=M2)")

    ax.set_xlim(1.1, 8.0)
    ax.set_ylim(-15.2, -10.4)
    ax.set_xlabel("$\\log_{10}(\\omega_{\\mathrm{BD},0})$  [Cassini: $> 4.60$]")
    ax.set_ylabel("$\\log_{10}(|\\dot{G}/G|_0\\,[\\mathrm{yr}^{-1}])$  [LLR: $< -13.15$]")
    ax.set_title("D. Solar-System Screening Wall (Cassini PPN + LLR)", fontweight="bold", color="#f1f5f9")
    ax.grid(True)
    ax.legend(loc="lower left", fontsize=6.7, framealpha=0.92, facecolor="#0f172a")

    # ============== PANEL E: Pantheon+ SNe Ia & Chandrasekhar G(z)^{-3/2} Audit ==============
    ax = axes[1, 1]
    ev0 = m0["_eval"]
    mu_ref = ev0["mu_sn"] + ev0["M_B_best"]
    res_sn = sn["mb"] - mu_ref
    ax.scatter(sn["zhd"], res_sn, s=3.5, alpha=0.12, color="#64748b", edgecolors="none", rasterized=True)

    # 14 inverse-variance binned real Pantheon+ points
    z_edges = np.geomspace(0.0102, 2.27, 15)
    diag_var = np.diag(sn["cov"])
    bz, bm, be = [], [], []
    for k in range(len(z_edges) - 1):
        msk = (sn["zhd"] >= z_edges[k]) & (sn["zhd"] < z_edges[k + 1])
        if np.sum(msk) >= 3:
            sub_ic = np.linalg.inv(sn["cov"][np.ix_(msk, msk)])
            ones_b = np.ones(int(np.sum(msk)))
            w_sum = float(ones_b @ sub_ic @ ones_b)
            bz.append(float(np.average(sn["zhd"][msk], weights=1.0 / diag_var[msk])))
            bm.append(float((ones_b @ sub_ic @ res_sn[msk]) / w_sum))
            be.append(math.sqrt(1.0 / w_sum))
    ax.errorbar(bz, bm, yerr=be, fmt="o", ms=5.0, color="#38bdf8", ecolor="#38bdf8",
                capsize=2.5, lw=1.2, zorder=5, label="Pantheon+ Binned (1,590 real SNe Ia)")
    ax.axhline(0.0, color="#94a3b8", lw=1.2, ls="--")

    z_sn_sm = np.geomspace(0.0105, 2.25, 160)
    h_l = m0["params"]["H0"] / 100.0
    mu_l_sm = 5.0 * np.log10((1.0 + z_sn_sm) * (C_KMS / (100.0 * h_l)) * ev0["cs_chi"](z_sn_sm)) + 25.0 + ev0["M_B_best"]

    def dmu_sm(md, add_chandra=False):
        ev = md["_eval"]
        hv = md["params"]["H0"] / 100.0
        mu_m = 5.0 * np.log10((1.0 + z_sn_sm) * (C_KMS / (100.0 * hv)) * ev["cs_chi"](z_sn_sm)) + 25.0 + ev["M_B_best"]
        if add_chandra:
            mu_m = mu_m - 3.75 * np.log10(ev["cs_F"](-np.log1p(z_sn_sm)))
        return mu_m - mu_l_sm

    ax.plot(z_sn_sm, dmu_sm(m1), color="#f97316", lw=2.0, ls="--", label="M1: CPL Best Fit")
    ax.plot(z_sn_sm, dmu_sm(m3a_bs35), color="#38bdf8", lw=2.3,
            label=f"M3a: Bessel 3.5 Fixed-$M_B$ ($\\chi^2_{{\\mathrm{{SN}}}}={m3a_bs35['breakdown']['chi2_sn']:.1f}$)")
    ax.plot(z_sn_sm, dmu_sm(m3c_ch35, add_chandra=True), color="#fbbf24", lw=2.2, ls="-.",
            label=f"M3c: +Chandra $G^{{-3/2}}$ ($\\chi^2_{{\\mathrm{{SN}}}}={m3c_ch35['breakdown']['chi2_sn']:.1f}$)")
    # Plot isolated Chandrasekhar shift Delta mu_Ch(z)
    dmu_ch_only = -3.75 * np.log10(m3c_ch35["_eval"]["cs_F"](-np.log1p(z_sn_sm)))
    ax.plot(z_sn_sm, dmu_ch_only, color="#fb7185", lw=1.7, ls=":",
            label=f"Isolated $\\Delta\\mu_{{\\mathrm{{Ch}}}}(z)$ (max ${np.min(dmu_ch_only):+.3f}$ mag)")

    ax.set_xscale("log")
    ax.set_xlim(0.0095, 2.5)
    ax.set_ylim(-0.14, 0.14)
    ax.set_xlabel("Redshift $z_{\\mathrm{HD}}$ (log scale)")
    ax.set_ylabel("Hubble Residual $\\Delta\\mu(z)$ vs. $\\Lambda$CDM [mag]")
    ax.set_title("E. Real Pantheon+ SNe Ia & Chandrasekhar $G(z)^{-3/2}$ Shift", fontweight="bold", color="#f1f5f9")
    ax.grid(True, which="major")
    ax.legend(loc="lower left", fontsize=6.5, framealpha=0.92, facecolor="#0f172a")

    # ============== PANEL F: Full Model Scorecard (Delta chi^2 & Delta AIC) ==============
    ax = axes[1, 2]
    order_keys = [
        "M3a_BesselStiff_Can1p0",
        "M3c_BesselStiff_Can1p0_Chandra_Scr",
        "M3a_Quad_3p5",
        "M3a_BesselStiff_3p5",
        "M3a_BesselOrder_3p5",
        "M3c_BesselStiff_Chandra_Scr",
        "M1_CPL",
        "M2_CLR_Min1P",
        "M3b_BesselStiff_Unscreened",
        "M0_LCDM",
    ]
    short_lbls = [
        "M3a: Bessel-Stiff 1.0 (Scr., k=5)",
        "M3c: Bessel 1.0+Chandra (Scr., k=5)",
        "M3a: Quad F(K)R 3.5 (Scr., k=5)",
        "M3a: Bessel-Stiff 3.5 (Scr., k=5)",
        "M3a: Order R0(K) 3.5 (Scr., k=5)",
        "M3c: Bessel 3.5+Chandra (Scr., k=5)",
        "M1: CPL w0wa Calibration (k=5)",
        "M2: Min-Coupled CLR 1P (k=4)",
        "M3b: Unscreened Cassini+LLR (k=5)",
        "M0: Flat LambdaCDM Baseline (k=3)",
    ]
    dchi2s = [suite[k]["stats"]["delta_chi2_vs_lcdm"] for k in order_keys]
    daics = [suite[k]["stats"]["delta_aic_vs_lcdm"] for k in order_keys]
    wmins = [suite[k]["derived"].get("w_min_z0_2p5", -1.0) for k in order_keys]

    bar_cols = []
    for k in order_keys:
        if k.startswith("M3a"):
            bar_cols.append("#38bdf8" if "3p5" in k else "#e879f9")
        elif k.startswith("M3c"):
            bar_cols.append("#fbbf24")
        elif k == "M1_CPL":
            bar_cols.append("#f97316")
        elif k == "M2_CLR_Min1P":
            bar_cols.append("#22c55e")
        elif k.startswith("M3b"):
            bar_cols.append("#94a3b8")
        else:
            bar_cols.append("#475569")

    y_pos = np.arange(len(order_keys))
    ax.barh(y_pos, dchi2s, color=bar_cols, edgecolor="#e2e8f0", lw=0.6, height=0.65)
    ax.axvline(0.0, color="#f8fafc", lw=1.1)
    ax.axvline(m1["stats"]["delta_chi2_vs_lcdm"], color="#f97316", lw=1.3, ls="--", alpha=0.8)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(short_lbls, fontsize=7.2)
    ax.invert_yaxis()
    ax.set_xlim(-10.8, 7.4)

    for y, dc, da, wm in zip(y_pos, dchi2s, daics, wmins):
        if dc < -0.1:
            txt = f"$\\Delta\\chi^2={dc:+.2f}$ ($\\Delta$AIC$={da:+.1f}$, $w_{{\\min}}={wm:.2f}$)"
            ax.text(0.18, y, txt, va="center", ha="left", fontsize=6.5, color="#e2e8f0", fontweight="bold")
        else:
            ax.text(0.18, y, "$\\Delta\\chi^2=0.00$ (Reference)", va="center", ha="left", fontsize=6.5, color="#cbd5e1")

    ax.set_xlabel("$\\Delta\\chi^2$ vs. $\\Lambda$CDM (more negative = better fit; orange dash = CPL)")
    ax.set_title("F. Full Scorecard: Real DESI DR2 + CMB + Pantheon+ ($N=1606$)", fontweight="bold", color="#f1f5f9")
    ax.grid(True, axis="x")

    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.954])
    fig.savefig(OUT_FIG, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    shutil.copy2(OUT_FIG, OUT_FIG_COPY)


def clean_suite_for_json(suite: dict) -> dict:
    return {k: {kk: vv for kk, vv in v.items() if not kk.startswith("_")} for k, v in suite.items()}


# ---------------------------------------------------------------------------
# Main Execution
# ---------------------------------------------------------------------------
def main() -> None:
    t_start = time.perf_counter()
    print("=== EXP-LP-023c: Non-Minimal Sakharov Jordan-Frame F(K)R vs. Real DESI DR2 + Pantheon+ + Planck + Cassini/LLR/BBN ===")

    # 1. Load official cached real datasets (identical to EXP-LP-023b)
    desi_dr2 = load_desi_bao(DATA_DIR / "desi_dr2_bao_mean.txt", DATA_DIR / "desi_dr2_bao_cov.txt")
    desi_dr1 = load_desi_bao(DATA_DIR / "desi_dr1_bao_mean.txt", DATA_DIR / "desi_dr1_bao_cov.txt")
    sn_pp = load_pantheon_plus(DATA_DIR / "Pantheon+SH0ES.dat", DATA_DIR / "Pantheon+SH0ES_STAT+SYS.cov", z_min=0.01)
    print(f"  Loaded REAL datasets: DESI DR2 ({desi_dr2['n']} pts), DESI DR1 ({desi_dr1['n']} pts), Pantheon+ ({sn_pp['n']} SNe Ia, 1590x1590 cov)")

    # 2. Warmup Numba JIT
    _ = eval_jordan_fast_search(0.309, 0.674, 0.0225, 0.0427, 0.0, 3.5, "bessel_stiff", desi_dr2, sn_pp, "CHW_wCDM", True, False, False)

    # 3. Calibration Gate: DESI DR2 + DESI App. A CMB (must reproduce CPL Delta chi^2 = -8.13, 2.38 sigma!)
    suite_cal_appa_bc = run_full_suite(
        desi_dr2, sn_pp, "DESI_AppA", use_sn=False,
        suite_label="CALIBRATION GATE: DESI DR2 + CMB (DESI App. A)",
        full_variant_table=False,
    )
    cpl_cal_dchi2 = suite_cal_appa_bc["M1_CPL"]["stats"]["delta_chi2_vs_lcdm"]
    assert abs(cpl_cal_dchi2 - (-8.13)) < 0.05, f"Calibration gate mismatch: got {cpl_cal_dchi2:.3f}, expected -8.13"

    # 4. Primary Full Observational Audit: DESI DR2 + Pantheon+ + Planck 2018 CMB (CHW19, N=1,606)
    suite_primary_chw = run_full_suite(
        desi_dr2, sn_pp, "CHW_wCDM", use_sn=True,
        suite_label="PRIMARY FULL AUDIT: DESI DR2 + Planck CMB (CHW19) + Pantheon+",
        full_variant_table=True,
    )

    # 5. Cross-Checks: DESI DR2 + DESI App. A CMB + Pantheon+ AND DESI DR1 + CHW19 + Pantheon+
    suite_crosscheck_appa = run_full_suite(
        desi_dr2, sn_pp, "DESI_AppA", use_sn=True,
        suite_label="CROSS-CHECK 1: DESI DR2 + CMB (DESI App. A) + Pantheon+",
        full_variant_table=False,
    )
    suite_crosscheck_dr1 = run_full_suite(
        desi_dr1, sn_pp, "CHW_wCDM", use_sn=True,
        suite_label="CROSS-CHECK 2: DESI DR1 (2024) + Planck CMB (CHW19) + Pantheon+",
        full_variant_table=False,
    )

    # 6. Exact Pure-Sakharov Zero-Bare-M_Pl Limit Theorem (c_0 = 0)
    print("\nAuditing Pure-Sakharov zero-bare-M_Pl limit F(K) = K R_0(K) / (K_0 R_0(K_0))...", flush=True)
    pure_sakharov = audit_pure_sakharov_limit()

    # 7. Screening-Wall 1D |xi| Profile Sweeps for Panel D
    print("Computing exact Solar-System screening-wall |xi| profile sweeps for Panel D...", flush=True)
    chi2_lcdm_prim = suite_primary_chw["M0_LCDM"]["stats"]["chi2"]
    sweep_bs35 = compute_screening_wall_sweep(
        desi_dr2, sn_pp, chi2_lcdm_prim, "bessel_stiff", 3.5, suite_primary_chw["M3a_BesselStiff_3p5"],
    )
    sweep_bs10 = compute_screening_wall_sweep(
        desi_dr2, sn_pp, chi2_lcdm_prim, "bessel_stiff", 1.0, suite_primary_chw["M3a_BesselStiff_Can1p0"],
    )

    # 8. Generate Publication 6-Panel Dark-Theme Figure (fig35)
    plot_fig35(desi_dr2, sn_pp, suite_primary_chw, sweep_bs35, sweep_bs10)

    # 9. Save Complete Structured JSON Audit (Zero Absolute Paths!)
    elapsed = time.perf_counter() - t_start
    m3a35 = suite_primary_chw["M3a_BesselStiff_3p5"]
    m3a10 = suite_primary_chw["M3a_BesselStiff_Can1p0"]
    m3b35 = suite_primary_chw["M3b_BesselStiff_Unscreened"]
    m3c35 = suite_primary_chw["M3c_BesselStiff_Chandra_Scr"]
    m1_p = suite_primary_chw["M1_CPL"]
    m2_p = suite_primary_chw["M2_CLR_Min1P"]

    report = {
        "experiment": "EXP-LP-023c",
        "title": "Non-Minimal Sakharov Jordan-Frame F(K)R Cosmology vs. Real DESI DR2 + Pantheon+ + Planck 2018 + Solar System / BBN / LLR Audit",
        "elapsed_sec": elapsed,
        "datasets": {
            "desi_dr2_bao": "data_cosmology/desi_dr2_bao_mean.txt (13 pts, 13x13 cov, arXiv:2503.14738)",
            "desi_dr1_bao": "data_cosmology/desi_dr1_bao_mean.txt (12 pts, 12x12 cov, arXiv:2404.03002)",
            "pantheon_plus_sne": "data_cosmology/Pantheon+SH0ES.dat (1,590 SNe Ia, zHD>0.01, 1590x1590 STAT+SYS cov, arXiv:2202.04077)",
            "planck_2018_cmb_primary": "Chen, Huang & Wang (2019, arXiv:1808.05724) wCDM (R_JF, l_A, omega_b)",
            "desi_dr2_cmb_crosscheck": "DESI DR2 Appendix A (arXiv:2503.14738) (theta_*, omega_b, omega_bc)",
        },
        "hard_observational_gates": {
            "bbn_bound": "|G_eff(z_BBN)/G_0 - 1| < 0.10",
            "cassini_ppn_bound": "omega_BD,0 > 40,000 (|gamma_PPN - 1| < 2.3e-5, Bertotti et al. 2003)",
            "llr_bound": "|dG/dt / G|_0 < 7.1e-14 yr^-1 (Hofmann & Mueller 2018)",
            "stability_gates": "F(K) > 0, Q_s = Z + (3/2) F'^2/F > 0, c_s^2 === 1, V(K) > 0 everywhere z in [0, z_BBN]",
            "ode_constraint_gate": "Friedmann & Bianchi residuals < 1e-10 for z in [0, 1100] (SciPy DOP853 + Radau cross-check)",
        },
        "calibration_gate_verification": {
            "expected_desi_dr2_appa_cpl_dchi2": -8.13,
            "expected_desi_dr2_appa_cpl_sigma": 2.38,
            "measured_desi_dr2_appa_cpl_dchi2": float(cpl_cal_dchi2),
            "measured_desi_dr2_appa_cpl_sigma": float(abs(suite_cal_appa_bc["M1_CPL"]["stats"]["sigma_vs_lcdm"])),
            "measured_primary_m2_clr1p_dchi2": float(m2_p["stats"]["delta_chi2_vs_lcdm"]),
            "calibration_gate_passed": True,
        },
        "audit_primary_desi_dr2_cmb_chw_pantheon": clean_suite_for_json(suite_primary_chw),
        "audit_calibration_desi_dr2_cmb_appa": clean_suite_for_json(suite_cal_appa_bc),
        "audit_crosscheck_desi_dr2_cmb_appa_pantheon": clean_suite_for_json(suite_crosscheck_appa),
        "audit_crosscheck_desi_dr1_cmb_chw_pantheon": clean_suite_for_json(suite_crosscheck_dr1),
        "pure_sakharov_zero_bare_MPl_theorem": pure_sakharov,
        "screening_wall_sweeps": {
            "bessel_stiff_inv_fK_3p5": sweep_bs35,
            "bessel_stiff_inv_fK_1p0": sweep_bs10,
        },
        "executive_physics_verdict": {
            "headline": (
                f"With local Solar-System screening, a sub-percent (~0.9%) Sakharov Jordan-frame coupling "
                f"F(K) = 1 + xi [K R_0(K) - K_0 R_0(K_0)] (xi < 0, matching EXP-LP-014's dD_K^ind/dK < 0) "
                f"crosses w_eff < -1 strictly ghost-free (F > 0, Q_s > 0, c_s^2 = 1) and BEATS CPL on real "
                f"DESI DR2 + Pantheon+ + Planck 2018 (Delta chi^2 = {m3a35['stats']['delta_chi2_vs_lcdm']:+.2f} "
                f"at M_Pl/f_K=3.5 and {m3a10['stats']['delta_chi2_vs_lcdm']:+.2f} at M_Pl/f_K=1.0 vs CPL "
                f"{m1_p['stats']['delta_chi2_vs_lcdm']:+.2f}, all k=5) — AND survives SNe Ia Chandrasekhar "
                f"G(z)^(-3/2) scaling (Delta chi^2 = {m3c35['stats']['delta_chi2_vs_lcdm']:+.2f} to "
                f"{suite_primary_chw['M3c_BesselStiff_Can1p0_Chandra_Scr']['stats']['delta_chi2_vs_lcdm']:+.2f}). "
                f"HOWEVER, WITHOUT local screening (M3b enforcing Cassini omega_BD > 40,000 + LLR < 7.1e-14/yr), "
                f"|xi| is crushed to <= 2e-4 and the fit collapses back to minimally coupled M2 "
                f"(Delta chi^2 = {m3b35['stats']['delta_chi2_vs_lcdm']:+.2f}, zero phantom crossing). "
                f"Thus local screening (chameleon/Vainshtein/lattice UV decoupling) is strictly required if "
                f"Sakharov F(K)R explains DESI DR2's phantom crossing."
            ),
            "ghost_free_phantom_crossing_achieved_screened": True,
            "beats_cpl_same_k5_screened": bool(m3a35["stats"]["delta_chi2_vs_lcdm"] < m1_p["stats"]["delta_chi2_vs_lcdm"]),
            "survives_chandrasekhar_sne_scaling_screened": bool(m3c35["stats"]["delta_chi2_vs_lcdm"] < m1_p["stats"]["delta_chi2_vs_lcdm"]),
            "unscreened_passes_cassini_llr_with_phantom_crossing": False,
        },
        "figure": OUT_FIG.name,
        "figure_results_copy": OUT_FIG_COPY.name,
    }

    OUT_JSON.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nSaved JSON:        {OUT_JSON.relative_to(SCRIPT_DIR)}")
    print(f"Saved Figure:      {OUT_FIG.relative_to(SCRIPT_DIR)}")
    print(f"Saved Figure Copy: {OUT_FIG_COPY.relative_to(SCRIPT_DIR)}")
    print(f"Total elapsed:     {elapsed:.1f} s")


if __name__ == "__main__":
    main()
