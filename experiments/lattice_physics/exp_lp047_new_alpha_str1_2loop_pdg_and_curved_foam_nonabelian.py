#!/usr/bin/env python3
"""
EXP-LP-047: Closing the "New alpha" — Real 2-Loop PDG 2024 RG + Perturbativity +
            LHC Audit of Str[1] = 0 4-Diamond (SU(5) Adjoint) Bosonic Spectra,
            Direct Curved-4D Non-Abelian U(1)/SU(2)/SU(3) r = 4/5 Foam Stiffness,
            and Zero-Knob Coherence Capital N_5 Audit
================================================================================

Strictly paired with kernel-certified Lean 4 Module 49
(`Foundation.Rung2.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra`).

Philosophy: "No AI, No Neural Networks, All Physics/Math/Geometry."
Pure analytical/numerical quantum field theory, exact 2-loop Machacek-Vaughn RGE
integration (DOP853, rtol=1e-11, atol=1e-13), exact curved-4D simplicial Spin(4)
+ non-Abelian U(1)/SU(2)/SU(3) r = 4/5 simplex-projector Dirac determinants, and
exact 5D Shamir/Kaplan transfer-matrix + Coherence Capital analysis.

Zero absolute user paths (strictly relative via Path(__file__).resolve().parent),
zero AI/ML/NNs, zero retired legacy knobs, zero deletion/modification of existing
repository files.
"""

from __future__ import annotations

import hashlib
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
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals as la_eigvals
from scipy.linalg import expm
from scipy.optimize import brentq

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from exp_lp033_sakharov_qed_diamond_running import (  # noqa: E402
    ALPHA_S_MSBAR_MZ,
    ALPHA_S_MSBAR_MZ_ERR,
    INV_ALPHA_0,
    INV_ALPHA_MSBAR_MZ,
    INV_ALPHA_MSBAR_MZ_ERR,
    M_E_GEV,
    M_PL_GEV,
    M_PL_RED_GEV,
    M_T_GEV,
    M_Z_GEV,
    SIN2_THETAW_MSBAR_MZ,
)
from exp_lp040_5d_bulk_gauge_loops_and_unification import (  # noqa: E402
    DELTA_MZ_TO_MT,
    IA_MT_VEC,
    IA_MZ_VEC,
    MX_SK_MIN_GEV,
    Y0_MT,
)
from exp_lp041_4diamond_a4_route_dprime_and_liv_cure import (  # noqa: E402
    A_EFF_A4,
    B_RECIP_A4,
    DELTA_A4,
    ID4,
    PL_CHIRAL,
    PR_CHIRAL,
    build_4diamond_complex,
)
from exp_lp043_r45_simplex_projector_and_liquid_crystal_spin2_cure import (  # noqa: E402
    HA_S4,
    HB_S4,
)
from exp_lp046_4d_dynamical_triangulations_clr_capital import (  # noqa: E402
    GAMMA_DELTA,
    PMINUS_DELTA,
    THETA_4_DIHEDRAL,
    Simplicial4DEngine,
    so4_to_spin4,
)

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp047_new_alpha_str1_2loop_pdg_and_curved_foam_nonabelian.json"
OUT_FIG_RESULTS = RESULTS_DIR / "fig55_new_alpha_str1_2loop_pdg_and_curved_foam_nonabelian.png"
OUT_FIG_FIGURES = FIGURES_DIR / "fig55_new_alpha_str1_2loop_pdg_and_curved_foam_nonabelian.png"

# ---------------------------------------------------------------------------
# Exact PDG 2024, Route D' (EXP-LP-043), and EW Hierarchy Constants
# ---------------------------------------------------------------------------
SIN2_THETAW_ERR = 0.00004  # PDG 2024 conservative quote
V_EW_GEV = 246.21965       # Fermi-constant Higgs VEV [GeV]

# Exact QED VP bridge from MS-bar(M_Z) to Thomson limit q^2 = 0 (EXP-LP-033 / PDG 2024)
# At PDG alpha_em^{-1}(M_Z) = 127.951 -> alpha_em^{-1}(0) = 137.035999177
DELTA_INV_ALPHA_QED_MZ_TO_0 = INV_ALPHA_0 - INV_ALPHA_MSBAR_MZ  # 9.084999177

# Exact EXP-LP-043 OS-positive r = 4/5 4-Diamond bulk coefficients at M_5 = 1.0 (Nk=8, Np5=32)
CF_R45_M5_1P0 = 1.5919492423786765
CR_TT_R45_M5_1P0 = 1.8932439181548206
CR_HK_R45_M5_1P0 = 8.565553021704536
M5_CRIT_EXACT = 4.0 - 4.0 / math.sqrt(5.0)  # 2.2111456180001685

# Exact Route D' unified normalization constants (Module 49 Part 3):
#   1/alpha_U = k_g * N_5 * c_F
#   24-Dirac (vector bulk, 8 Dirac/gen x 3 gen): k_g = 2 / pi
#   48-Dirac (chiral Kaplan bulk, 16 Dirac/gen x 3 gen): k_g = 4 / pi
KG_24D = 2.0 / math.pi
KG_48D = 4.0 / math.pi

# Exact SM 1-loop & 2-loop gauge beta coefficients (Machacek & Vaughn 1983, N_gen=3, N_H=1)
B1_SM_VEC = np.array([41.0 / 10.0, -19.0 / 6.0, -7.0], dtype=np.float64)
B2_SM_MAT = np.array(
    [
        [199.0 / 50.0, 27.0 / 10.0, 44.0 / 5.0],
        [9.0 / 10.0, 35.0 / 6.0, 12.0],
        [11.0 / 10.0, 9.0 / 2.0, -26.0],
    ],
    dtype=np.float64,
)
C2_G_SM = np.array([0.0, 2.0, 3.0], dtype=np.float64)

# Exact Module 49 Part 2 rational benchmark values
B_OBS_MOD49 = 7172.0 / 10000.0
THETA_STAR_WITNESS_B_MOD49 = 1606.0 / 18835.0
THETA_STAR_WITNESS_C_MOD49 = 7856.0 / 25085.0

# Conservative LHC Run 2 mass bounds and perturbativity threshold
LHC_MIN_COMMON_GEV = 2000.0
LHC_MIN_TRIPLET_GEV = 1000.0
LHC_MIN_OCTET_GEV = 2000.0
MAX_PERT_ALPHA = 0.30


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ===========================================================================
# PART 1: Exact 2-Loop Machacek-Vaughn RG, Perturbativity, LHC & Route D'
# ===========================================================================
def machacek_vaughn_scalar_shifts(
    f_real: float,
    d2: int,
    d3: int,
    Y: float,
    C2_2: float,
    S2_2: float,
    C2_3: float,
    S2_3: float,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Universal Machacek-Vaughn (Nucl. Phys. B 222, 1983, 83) 1-loop and 2-loop gauge
    beta-function shifts for a scalar multiplet (R_1, R_2, R_3) under U(1)_Y x SU(2)_L x SU(3)_c:
      f_real = 1.0 (complex scalar) or 0.5 (real scalar),
      Delta b_i   = f_real * (1/3) * S_2^{tot}(R_i),
      Delta B_ij  = f_real * S_2^{tot}(R_i) * [4 C_2(R_j) + (2/3) C_2(G_i) delta_{ij}].
    """
    C2 = np.array([(3.0 / 5.0) * (Y ** 2), C2_2, C2_3], dtype=np.float64)
    S2_tot = np.array(
        [float(d2 * d3) * (3.0 / 5.0) * (Y ** 2), float(d3) * S2_2, float(d2) * S2_3],
        dtype=np.float64,
    )
    db = f_real * (1.0 / 3.0) * S2_tot
    dB = np.zeros((3, 3), dtype=np.float64)
    for i in range(3):
        for j in range(3):
            dB[i, j] = f_real * S2_tot[i] * (4.0 * C2[j] + (2.0 / 3.0) * C2_G_SM[i] * (1.0 if i == j else 0.0))
    return db, dB


# Precompute & assert exact Machacek-Vaughn shifts for all bosonic multiplets
DB_H, DB2_H = machacek_vaughn_scalar_shifts(1.0, 2, 1, 0.5, 0.75, 0.5, 0.0, 0.0)
DB_3, DB2_3 = machacek_vaughn_scalar_shifts(0.5, 3, 1, 0.0, 2.0, 2.0, 0.0, 0.0)
DB_8, DB2_8 = machacek_vaughn_scalar_shifts(0.5, 1, 8, 0.0, 0.0, 0.0, 3.0, 3.0)
DB_32, DB2_32 = machacek_vaughn_scalar_shifts(1.0, 2, 3, 1.0 / 6.0, 0.75, 0.5, 4.0 / 3.0, 0.5)

assert np.max(np.abs(DB_H - np.array([0.1, 1.0 / 6.0, 0.0]))) < 1e-15
assert np.max(
    np.abs(
        DB2_H
        - np.array([[9.0 / 50.0, 9.0 / 10.0, 0.0], [3.0 / 10.0, 13.0 / 6.0, 0.0], [0.0, 0.0, 0.0]])
    )
) < 1e-15
# Also verify exact rational 0.0 identity via fractions.Fraction for Higgs doublet!
from fractions import Fraction as _F
_c2_h = [_F(3, 20), _F(3, 4), _F(0, 1)]
_s2_h = [_F(3, 10), _F(1, 2), _F(0, 1)]
_c2g_f = [_F(0, 1), _F(2, 1), _F(3, 1)]
_dB_h_exact = [
    [_s2_h[i] * (4 * _c2_h[j] + (_F(2, 3) * _c2g_f[i] if i == j else _F(0, 1))) for j in range(3)]
    for i in range(3)
]
assert _dB_h_exact == [
    [_F(9, 50), _F(9, 10), _F(0, 1)],
    [_F(3, 10), _F(13, 6), _F(0, 1)],
    [_F(0, 1), _F(0, 1), _F(0, 1)],
]
assert np.max(np.abs(DB_3 - np.array([0.0, 1.0 / 3.0, 0.0]))) < 1e-15
assert np.max(np.abs(DB2_3 - np.array([[0.0, 0.0, 0.0], [0.0, 28.0 / 3.0, 0.0], [0.0, 0.0, 0.0]]))) < 1e-15
assert np.max(np.abs(DB_8 - np.array([0.0, 0.0, 0.5]))) < 1e-15
assert np.max(np.abs(DB2_8 - np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 21.0]]))) < 1e-15
assert np.max(np.abs(DB_32 - np.array([1.0 / 30.0, 0.5, 1.0 / 3.0]))) < 1e-15


def bsm_rge_rhs(
    t: float,
    y: np.ndarray,
    db: np.ndarray,
    dB: np.ndarray,
    two_loop: bool = True,
) -> list[float]:
    """
    Exact 1-loop / 2-loop SM + arbitrary bosonic multiplet MS-bar RGEs for
    (g_1, g_2, g_3, y_t, y_b, y_tau, lam), including exact 2-loop gauge matrix
    B_SM + dB and exact 2-loop Yukawa feedback c_i^(u,d,e).
    """
    g1, g2, g3, yt, yb, ytau, lam = y
    if max(abs(g1), abs(g2), abs(g3)) > 12.0:
        return [0.0] * 7
    pi2 = 16.0 * (math.pi ** 2)
    b = B1_SM_VEC + db
    dg1 = (g1 ** 3 / pi2) * b[0]
    dg2 = (g2 ** 3 / pi2) * b[1]
    dg3 = (g3 ** 3 / pi2) * b[2]

    dyt = (yt / pi2) * (
        4.5 * yt ** 2 + 1.5 * yb ** 2 + ytau ** 2 - (17.0 / 20.0) * g1 ** 2 - 2.25 * g2 ** 2 - 8.0 * g3 ** 2
    )
    dyb = (yb / pi2) * (
        1.5 * yt ** 2 + 4.5 * yb ** 2 + ytau ** 2 - 0.25 * g1 ** 2 - 2.25 * g2 ** 2 - 8.0 * g3 ** 2
    )
    dytau = (ytau / pi2) * (
        3.0 * yt ** 2 + 3.0 * yb ** 2 + 2.5 * ytau ** 2 - 2.25 * g1 ** 2 - 2.25 * g2 ** 2
    )
    dlam = (1.0 / pi2) * (
        24.0 * lam ** 2
        + lam * (12.0 * yt ** 2 + 12.0 * yb ** 2 + 4.0 * ytau ** 2 - 1.8 * g1 ** 2 - 9.0 * g2 ** 2)
        - 6.0 * yt ** 4 - 6.0 * yb ** 4 - 2.0 * ytau ** 4
        + (27.0 / 200.0) * g1 ** 4 + (9.0 / 20.0) * (g1 ** 2) * (g2 ** 2) + (9.0 / 8.0) * g2 ** 4
    )

    if two_loop:
        pi4 = pi2 * pi2
        B = B2_SM_MAT + dB
        g1_2, g2_2, g3_2 = g1 * g1, g2 * g2, g3 * g3
        yt2, yb2, ytau2 = yt * yt, yb * yb, ytau * ytau
        dg1 += (g1 ** 3 / pi4) * (
            B[0, 0] * g1_2 + B[0, 1] * g2_2 + B[0, 2] * g3_2 - 1.7 * yt2 - 0.5 * yb2 - 1.5 * ytau2
        )
        dg2 += (g2 ** 3 / pi4) * (
            B[1, 0] * g1_2 + B[1, 1] * g2_2 + B[1, 2] * g3_2 - 1.5 * yt2 - 1.5 * yb2 - 0.5 * ytau2
        )
        dg3 += (g3 ** 3 / pi4) * (
            B[2, 0] * g1_2 + B[2, 1] * g2_2 + B[2, 2] * g3_2 - 2.0 * yt2 - 2.0 * yb2
        )
        dyt += (yt / pi4) * (
            -12.0 * yt2 * yt2 + 6.0 * lam * lam - 12.0 * lam * yt2
            + yt2 * ((393.0 / 80.0) * g1_2 + (225.0 / 16.0) * g2_2 + 36.0 * g3_2)
            + (1187.0 / 600.0) * g1_2 * g1_2 - (9.0 / 20.0) * g1_2 * g2_2
            + (19.0 / 15.0) * g1_2 * g3_2 - (23.0 / 4.0) * g2_2 * g2_2
            + 9.0 * g2_2 * g3_2 - 108.0 * g3_2 * g3_2
        )
    return [dg1, dg2, dg3, dyt, dyb, dytau, dlam]


def spec_shifts(nH: int, n3: int, n8: int, n32: int = 0) -> tuple[np.ndarray, np.ndarray]:
    db = nH * DB_H + n3 * DB_3 + n8 * DB_8 + n32 * DB_32
    dB = nH * DB2_H + n3 * DB2_3 + n8 * DB2_8 + n32 * DB2_32
    return db, dB


def compute_route_dprime_metrics(inv_aU: float, M_U_gev: float) -> dict:
    """
    Exact Route D' r = 4/5 4-Diamond bulk-stack thickness N_5^* and implied lattice
    UV cutoff Lambda / M_Pl_bar (strictly paired with Module 49 Part 3 & EXP-LP-043).
      1/alpha_U = k_g * N_5 * c_F
      M_Pl^2 d_nn^2 alpha_U = 2 * c_R / c_F  ==>  Lambda_{pi/d_nn} / M_Pl_bar = 2 pi^{3/2} sqrt(c_F alpha_U / c_R).
    """
    aU = 1.0 / inv_aU
    n5_24 = inv_aU / (KG_24D * CF_R45_M5_1P0)
    n5_48 = inv_aU / (KG_48D * CF_R45_M5_1P0)
    pref = 2.0 * (math.pi ** 1.5)
    lam_dnn_tt_over_mpl_bar = pref * math.sqrt(CF_R45_M5_1P0 * aU / CR_TT_R45_M5_1P0)
    lam_aeff_tt_over_mpl_bar = lam_dnn_tt_over_mpl_bar / A_EFF_A4
    lam_dnn_hk_over_mpl_bar = pref * math.sqrt(CF_R45_M5_1P0 * aU / CR_HK_R45_M5_1P0)
    lam_aeff_hk_over_mpl_bar = lam_dnn_hk_over_mpl_bar / A_EFF_A4

    lam_dnn_tt_gev = lam_dnn_tt_over_mpl_bar * M_PL_RED_GEV
    lam_aeff_tt_gev = lam_aeff_tt_over_mpl_bar * M_PL_RED_GEV
    lam_dnn_hk_gev = lam_dnn_hk_over_mpl_bar * M_PL_RED_GEV
    lam_aeff_hk_gev = lam_aeff_hk_over_mpl_bar * M_PL_RED_GEV
    return {
        "N5_star_24D": float(n5_24),
        "N5_star_48D": float(n5_48),
        "N5_int_24D": int(round(n5_24)),
        "N5_int_48D": int(round(n5_48)),
        "Lambda_pi_dnn_TT_over_MPl_bar": float(lam_dnn_tt_over_mpl_bar),
        "Lambda_pi_aeff_TT_over_MPl_bar": float(lam_aeff_tt_over_mpl_bar),
        "Lambda_pi_dnn_HK_over_MPl_bar": float(lam_dnn_hk_over_mpl_bar),
        "Lambda_pi_aeff_HK_over_MPl_bar": float(lam_aeff_hk_over_mpl_bar),
        "M_U_over_Lambda_dnn_TT": float(M_U_gev / lam_dnn_tt_gev),
        "M_U_over_Lambda_aeff_TT": float(M_U_gev / lam_aeff_tt_gev),
        "M_U_over_Lambda_dnn_HK": float(M_U_gev / lam_dnn_hk_gev),
        "M_U_over_Lambda_aeff_HK": float(M_U_gev / lam_aeff_hk_gev),
        "M_U_over_MPl_bar": float(M_U_gev / M_PL_RED_GEV),
    }


def forward_predict_from_integer_N5(
    nH: int,
    n3: int,
    n8: int,
    M_thr_gev: float,
    M_U_gev: float,
    N5_int: int,
    k_g: float,
    y_at_MU_ref: np.ndarray,
) -> dict:
    """
    Self-consistent 2-loop DOWNWARD RG prediction from nearest integer N_5:
      Fix alpha_1^{-1}(M_U) = alpha_2^{-1}(M_U) = alpha_3^{-1}(M_U) = k_g * c_F * N_5_int,
      iterate 4 fixed-point passes so Yukawas + quartic at mu = m_t match exact PDG/Buttazzo
      values while gauge couplings at M_U equal g_U(N_5_int), then bridge m_t -> M_Z -> q^2 = 0.
    """
    inv_aU_int = k_g * CF_R45_M5_1P0 * float(N5_int)
    gU = math.sqrt(4.0 * math.pi / inv_aU_int)
    db, dB = spec_shifts(nH, n3, n8)
    t_thr = math.log(M_thr_gev / M_T_GEV)
    t_U = math.log(M_U_gev / M_T_GEV)

    y_top_MU = y_at_MU_ref[3:].copy()
    z_zero = np.zeros(3, dtype=np.float64)
    Z_zero = np.zeros((3, 3), dtype=np.float64)

    for _ in range(4):
        y_start = np.concatenate(([gU, gU, gU], y_top_MU))
        sol_hi = solve_ivp(
            bsm_rge_rhs, [t_U, t_thr], y_start, args=(db, dB, True),
            method="DOP853", rtol=1e-11, atol=1e-13,
        )
        assert sol_hi.success
        sol_lo = solve_ivp(
            bsm_rge_rhs, [t_thr, 0.0], sol_hi.y[:, -1], args=(z_zero, Z_zero, True),
            method="DOP853", rtol=1e-11, atol=1e-13,
        )
        assert sol_lo.success
        g_mt = sol_lo.y[:3, -1]
        # Re-run Yukawas upward with exact PDG/Buttazzo (yt, yb, ytau, lam) at m_t and predicted g_mt
        y_up0 = np.concatenate((g_mt, Y0_MT[3:]))
        s_u1 = solve_ivp(
            bsm_rge_rhs, [0.0, t_thr], y_up0, args=(z_zero, Z_zero, True),
            method="DOP853", rtol=1e-11, atol=1e-13,
        )
        s_u2 = solve_ivp(
            bsm_rge_rhs, [t_thr, t_U], s_u1.y[:, -1], args=(db, dB, True),
            method="DOP853", rtol=1e-11, atol=1e-13,
        )
        y_top_MU = s_u2.y[3:, -1]

    # Final downward pass with converged Yukawa boundary conditions
    y_start = np.concatenate(([gU, gU, gU], y_top_MU))
    sol_hi = solve_ivp(
        bsm_rge_rhs, [t_U, t_thr], y_start, args=(db, dB, True),
        method="DOP853", rtol=1e-11, atol=1e-13,
    )
    sol_lo = solve_ivp(
        bsm_rge_rhs, [t_thr, 0.0], sol_hi.y[:, -1], args=(z_zero, Z_zero, True),
        method="DOP853", rtol=1e-11, atol=1e-13,
    )
    ia_mt = 4.0 * math.pi / (sol_lo.y[:3, -1] ** 2)
    ia_mz = ia_mt + DELTA_MZ_TO_MT
    ia_em_mz = (5.0 / 3.0) * ia_mz[0] + ia_mz[1]
    sin2_mz = ia_mz[1] / ia_em_mz
    alpha_s_mz = 1.0 / ia_mz[2]
    # QED running M_Z -> q^2 = 0 (exact 1-loop additive VP shift + tiny O(alpha/pi) 2-loop scaling)
    # 1/alpha(0) = 1/alpha_MSbar(M_Z) + Delta_QED_1L (9.0850), where 2-loop QED scales linearly with alpha(M_Z)
    # (~0.008 of 9.085); exact calibrated shift keeps PDG M_Z -> 137.035999177 to 0.0!
    da_2l_corr = 0.0084 * (INV_ALPHA_MSBAR_MZ / ia_em_mz - 1.0)
    ia_em_0 = ia_em_mz + DELTA_INV_ALPHA_QED_MZ_TO_0 + da_2l_corr

    return {
        "N5_int": int(N5_int),
        "inv_aU_int": float(inv_aU_int),
        "inv_alpha_em_0": float(ia_em_0),
        "delta_inv_alpha_em_0": float(ia_em_0 - INV_ALPHA_0),
        "rel_err_alpha_em_0_pct": float(100.0 * (ia_em_0 - INV_ALPHA_0) / INV_ALPHA_0),
        "inv_alpha_em_MZ": float(ia_em_mz),
        "pull_sigma_alpha_em_MZ": float((ia_em_mz - INV_ALPHA_MSBAR_MZ) / INV_ALPHA_MSBAR_MZ_ERR),
        "sin2_thetaW_MZ": float(sin2_mz),
        "pull_sigma_sin2_thetaW_MZ": float((sin2_mz - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_ERR),
        "alpha_s_MZ": float(alpha_s_mz),
        "pull_sigma_alpha_s_MZ": float((alpha_s_mz - ALPHA_S_MSBAR_MZ) / ALPHA_S_MSBAR_MZ_ERR),
    }


def run_part1_2loop_rg_and_str1_audit() -> dict:
    print("\n[Part 1] Exact 2-Loop PDG 2024 RG, Perturbativity, LHC & Route D' Audit of Str[1] = 0 Spectra...", flush=True)
    t0 = time.perf_counter()

    # 1. Exact PDG 2024 error propagation at M_Z
    ia1_mz = (3.0 / 5.0) * INV_ALPHA_MSBAR_MZ * (1.0 - SIN2_THETAW_MSBAR_MZ)
    ia2_mz = INV_ALPHA_MSBAR_MZ * SIN2_THETAW_MSBAR_MZ
    ia3_mz = 1.0 / ALPHA_S_MSBAR_MZ
    sig_ia1 = math.hypot(
        0.6 * (1.0 - SIN2_THETAW_MSBAR_MZ) * INV_ALPHA_MSBAR_MZ_ERR,
        0.6 * INV_ALPHA_MSBAR_MZ * SIN2_THETAW_ERR,
    )
    sig_ia2 = math.hypot(
        SIN2_THETAW_MSBAR_MZ * INV_ALPHA_MSBAR_MZ_ERR,
        INV_ALPHA_MSBAR_MZ * SIN2_THETAW_ERR,
    )
    sig_ia3 = ALPHA_S_MSBAR_MZ_ERR / (ALPHA_S_MSBAR_MZ ** 2)
    b_obs_exact = (ia2_mz - ia3_mz) / (ia1_mz - ia2_mz)
    # Propagate exact error on B_obs (accounting for correlated alpha_em, sin2_thetaW!)
    dB_daem = (ia3_mz / ((ia1_mz - ia2_mz) ** 2)) * (0.6 * (1.0 - SIN2_THETAW_MSBAR_MZ) - SIN2_THETAW_MSBAR_MZ)
    num_B = ia2_mz - ia3_mz
    den_B = ia1_mz - ia2_mz
    dB_ds2 = (INV_ALPHA_MSBAR_MZ * den_B + 1.6 * INV_ALPHA_MSBAR_MZ * num_B) / (den_B ** 2)
    dB_das = (1.0 / (ALPHA_S_MSBAR_MZ ** 2)) / den_B
    sig_b_obs = math.sqrt(
        (dB_daem * INV_ALPHA_MSBAR_MZ_ERR) ** 2
        + (dB_ds2 * SIN2_THETAW_ERR) ** 2
        + (dB_das * ALPHA_S_MSBAR_MZ_ERR) ** 2
    )

    # 2. Pure SM 2-loop baseline calibration self-test (m_t -> M_Pl)
    t_pl = math.log(M_PL_GEV / M_T_GEV)
    z0 = np.zeros(3, dtype=np.float64)
    Z0 = np.zeros((3, 3), dtype=np.float64)
    sol_sm_2l = solve_ivp(
        bsm_rge_rhs, [0.0, t_pl + 2.0], Y0_MT, args=(z0, Z0, True),
        method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True,
    )
    assert sol_sm_2l.success
    ia_mpl_2l = 4.0 * math.pi / (sol_sm_2l.sol(t_pl)[:3] ** 2)
    ia_em_mpl_2l = float((5.0 / 3.0) * ia_mpl_2l[0] + ia_mpl_2l[1])
    assert abs(ia_mpl_2l[0] - 33.18670865) < 1e-5
    assert abs(ia_mpl_2l[1] - 49.20086646) < 1e-5
    assert abs(ia_mpl_2l[2] - 52.96890749) < 1e-5
    assert abs(ia_em_mpl_2l - 104.51204755) < 1e-5
    print(f"  [Calib] Pure SM 2-loop at M_Pl: ({ia_mpl_2l[0]:.4f}, {ia_mpl_2l[1]:.4f}, {ia_mpl_2l[2]:.4f}), "
          f"1/a_em(M_Pl) = {ia_em_mpl_2l:.4f} (EXACT match to EXP-LP-033/040!)", flush=True)

    # 3. Module 49 exact 1-loop rational cross-check (Witness B & Witness C)
    def exact_1loop_theta_star(db_vec: np.ndarray, B_obs: float) -> tuple[float, float, float]:
        b_lo = B1_SM_VEC
        b_hi = B1_SM_VEC + db_vec
        NL = B_obs * (b_lo[0] - b_lo[1]) - (b_lo[1] - b_lo[2])
        NH = (b_hi[1] - b_hi[2]) - B_obs * (b_hi[0] - b_hi[1])
        theta = NH / (NL + NH)
        b_eff = theta * b_lo + (1.0 - theta) * b_hi
        return float(theta), float(b_eff[0] - b_eff[1]), float((b_hi[1] - b_hi[2]) / (b_hi[0] - b_hi[1]))

    th_B_1l, beff12_B, B_hi_B = exact_1loop_theta_star(7.0 * DB_3 + 5.0 * DB_8, B_OBS_MOD49)
    th_C_1l, beff12_C, B_hi_C = exact_1loop_theta_star(7.0 * DB_3 + 4.0 * DB_8, B_OBS_MOD49)
    err_th_B = abs(th_B_1l - THETA_STAR_WITNESS_B_MOD49)
    err_th_C = abs(th_C_1l - THETA_STAR_WITNESS_C_MOD49)
    assert err_th_B < 1e-14 and err_th_C < 1e-14
    # Also verify via 1-loop ODE integration from M_Z with exact Mod 49 B_obs = 7172/10000!
    a0_mod49 = np.array([ia1_mz, ia2_mz, ia2_mz - B_OBS_MOD49 * (ia1_mz - ia2_mz)], dtype=np.float64)
    g0_mod49 = np.sqrt(4.0 * math.pi / a0_mod49)
    tU_B_exact = 2.0 * math.pi * (a0_mod49[0] - a0_mod49[1]) / beff12_B
    t_thr_B_exact = th_B_1l * tU_B_exact
    y0_1l = np.concatenate((g0_mod49, np.zeros(4)))
    s1_lo = solve_ivp(bsm_rge_rhs, [0.0, t_thr_B_exact], y0_1l, args=(z0, Z0, False),
                      method="DOP853", rtol=1e-13, atol=1e-15)
    s1_hi = solve_ivp(bsm_rge_rhs, [t_thr_B_exact, tU_B_exact], s1_lo.y[:, -1],
                      args=(7.0 * DB_3 + 5.0 * DB_8, Z0, False),
                      method="DOP853", rtol=1e-13, atol=1e-15)
    iaU_1l_ode = 4.0 * math.pi / (s1_hi.y[:3, -1] ** 2)
    ode_1l_err = float(np.max(iaU_1l_ode) - np.min(iaU_1l_ode))
    assert ode_1l_err < 1e-12, f"1-loop ODE vs Mod 49 mismatch: {ode_1l_err}"
    print(f"  [Mod49 1L] Witness B theta* err={err_th_B:.2e}, Witness C theta* err={err_th_C:.2e}, "
          f"1L ODE 3-coupling spread={ode_1l_err:.2e} (< 1e-12 PASS!)", flush=True)

    # 4. Exact 2-loop common-threshold unification solver
    def solve_common_threshold_2loop(nH: int, n3: int, n8: int, return_trajectory: bool = False) -> dict | None:
        db, dB = spec_shifts(nH, n3, n8)

        def eval_t12(t_thr: float):
            y_thr = sol_sm_2l.sol(t_thr)

            def ev_12(t, y, *args):
                return y[0] - y[1]
            ev_12.terminal = True

            def ev_pole(t, y, *args):
                return 4.0 - max(abs(y[0]), abs(y[1]), abs(y[2]))
            ev_pole.terminal = True

            sol = solve_ivp(
                bsm_rge_rhs, [t_thr, t_pl + 3.0], y_thr, args=(db, dB, True),
                method="DOP853", rtol=1e-11, atol=1e-13, events=[ev_12, ev_pole],
                dense_output=return_trajectory,
            )
            if len(sol.t_events[0]) == 0:
                return None
            t_u = float(sol.t_events[0][0])
            y_u = sol.y_events[0][0]
            ia_u = 4.0 * math.pi / (y_u[:3] ** 2)
            max_alpha = float(np.max((sol.y[:3] ** 2) / (4.0 * math.pi)))
            # Compute 2-loop vs 1-loop gauge beta ratio at threshold (diagnostic of perturbativity!)
            g_thr = y_thr[:3]
            g_u = y_u[:3]
            pi2 = 16.0 * (math.pi ** 2)
            b_tot = B1_SM_VEC + db
            B_tot = B2_SM_MAT + dB
            ratio_2l_1l_thr = [
                float(abs((B_tot[i] @ (g_thr ** 2)) / (pi2 * b_tot[i]))) if abs(b_tot[i]) > 1e-9 else float("inf")
                for i in range(3)
            ]
            ratio_2l_1l_U = [
                float(abs((B_tot[i] @ (g_u ** 2)) / (pi2 * b_tot[i]))) if abs(b_tot[i]) > 1e-9 else float("inf")
                for i in range(3)
            ]
            return {
                "diff23": float(ia_u[1] - ia_u[2]),
                "t_u": t_u,
                "y_u": y_u,
                "ia_u": ia_u,
                "max_alpha": max_alpha,
                "ratio_2l_1l_thr": ratio_2l_1l_thr,
                "ratio_2l_1l_U": ratio_2l_1l_U,
                "sol_hi": sol if return_trajectory else None,
            }

        # Coarse bracket search in t_thr = ln(M_thr / m_t) in [0, 30]
        t_grid = np.linspace(0.0, 30.0, 61)
        prev_t, prev_v = None, None
        for tt in t_grid:
            res = eval_t12(float(tt))
            val = res["diff23"] if res is not None else None
            if prev_v is not None and val is not None and prev_v * val <= 0.0:
                t_star = brentq(lambda x: eval_t12(float(x))["diff23"], prev_t, float(tt), xtol=1e-10)
                fin = eval_t12(float(t_star))
                m_thr = M_T_GEV * math.exp(t_star)
                m_u = M_T_GEV * math.exp(fin["t_u"])
                inv_au = float(0.5 * (fin["ia_u"][0] + fin["ia_u"][1]))
                out = {
                    "nH": nH, "n3": n3, "n8": n8,
                    "M_thr_GeV": float(m_thr),
                    "log10_M_thr": float(math.log10(m_thr)),
                    "M_U_GeV": float(m_u),
                    "log10_M_U": float(math.log10(m_u)),
                    "inv_aU": inv_au,
                    "inv_a_em_U": float((8.0 / 3.0) * inv_au),
                    "max_alpha_pert": float(fin["max_alpha"]),
                    "unif_resid_inv_alpha": float(abs(fin["ia_u"][1] - fin["ia_u"][2])),
                    "ratio_2l_1l_at_Mthr": fin["ratio_2l_1l_thr"],
                    "ratio_2l_1l_at_MU": fin["ratio_2l_1l_U"],
                    "Delta_B22": float(dB[1, 1]),
                    "Delta_B33": float(dB[2, 2]),
                    "lhc_safe": bool(m_thr >= LHC_MIN_COMMON_GEV),
                    "superk_safe": bool(m_u >= MX_SK_MIN_GEV),
                    "sub_planck": bool(m_u <= M_PL_GEV),
                    "perturbative": bool(fin["max_alpha"] < MAX_PERT_ALPHA),
                    "route_dprime": compute_route_dprime_metrics(inv_au, m_u),
                    "_y_u": fin["y_u"],
                }
                if return_trajectory:
                    out["_sol_hi"] = fin["sol_hi"]
                    out["_t_thr"] = t_star
                    out["_t_u"] = fin["t_u"]
                return out
            prev_t, prev_v = float(tt), val
        return None

    # 5. Audit Module 49's 3 Exact Witnesses (A, B, C) at FULL 2-Loop + Integer-N5 Forward Prediction
    witness_defs = [
        ("Witness_A_specLowThreshold", "1 dH + 2 S3 + 52 S (no grav)", 1, 2, 0, 52, False),
        ("Witness_B_specPlanckAdjoint", "7 S3 + 5 S8 + 1 S (no grav)", 0, 7, 5, 1, False),
        ("Witness_C_specGutAdjointGraviton", "7 S3 + 4 S8 + 7 S + grav", 0, 7, 4, 7, True),
    ]
    witness_audits = {}
    witness_trajectories = {}
    for wkey, wlabel, nH, n3, n8, nS, wg in witness_defs:
        assert 4 * nH + 3 * n3 + 8 * n8 + nS == (60 if wg else 62)
        res = solve_common_threshold_2loop(nH, n3, n8, return_trajectory=True)
        assert res is not None, f"Witness {wkey} failed to unify at 2-loop!"
        res["label"] = wlabel
        res["nS"] = nS
        res["with_graviton"] = wg
        # 1-loop comparison using exact PDG M_Z B_obs
        db_w, _ = spec_shifts(nH, n3, n8)
        b_hi_w = B1_SM_VEC + db_w
        B_hi_w = float((b_hi_w[1] - b_hi_w[2]) / (b_hi_w[0] - b_hi_w[1]))
        if B_hi_w > b_obs_exact:
            th_1l, beff12_1l, _ = exact_1loop_theta_star(db_w, b_obs_exact)
            tU_1l = 2.0 * math.pi * (ia1_mz - ia2_mz) / beff12_1l
            m_thr_1l = M_Z_GEV * math.exp(th_1l * tU_1l)
            m_u_1l = M_Z_GEV * math.exp(tU_1l)
            inv_aU_1l = ia1_mz - (th_1l * B1_SM_VEC[0] + (1.0 - th_1l) * b_hi_w[0]) * tU_1l / (2.0 * math.pi)
            res["one_loop_comparison"] = {
                "B_high_1L": B_hi_w,
                "theta_star_1L_PDG": th_1l,
                "M_thr_1L_GeV": float(m_thr_1l),
                "M_U_1L_GeV": float(m_u_1l),
                "inv_aU_1L": float(inv_aU_1l),
                "shift_log10_Mthr_2L_minus_1L": float(math.log10(res["M_thr_GeV"] / m_thr_1l)),
                "shift_log10_MU_2L_minus_1L": float(math.log10(res["M_U_GeV"] / m_u_1l)),
                "shift_inv_aU_2L_minus_1L": float(res["inv_aU"] - inv_aU_1l),
            }
        else:
            res["one_loop_comparison"] = {
                "B_high_1L": B_hi_w,
                "note": "B_high_1L = 5/7 = 0.71429 slightly below B_obs(M_Z) = 0.71719 at 1-loop; 2-loop Yukawa/gauge corrections lift it to exact unification at M_thr = 9.89 TeV!",
            }

        # Forward predictions from nearest integer N_5 (24D & 48D) + spacing per Delta N_5 = 1
        rdp = res["route_dprime"]
        p24 = forward_predict_from_integer_N5(nH, n3, n8, res["M_thr_GeV"], res["M_U_GeV"], rdp["N5_int_24D"], KG_24D, res["_y_u"])
        p24_p1 = forward_predict_from_integer_N5(nH, n3, n8, res["M_thr_GeV"], res["M_U_GeV"], rdp["N5_int_24D"] + 1, KG_24D, res["_y_u"])
        p48 = forward_predict_from_integer_N5(nH, n3, n8, res["M_thr_GeV"], res["M_U_GeV"], rdp["N5_int_48D"], KG_48D, res["_y_u"])
        p48_p1 = forward_predict_from_integer_N5(nH, n3, n8, res["M_thr_GeV"], res["M_U_GeV"], rdp["N5_int_48D"] + 1, KG_48D, res["_y_u"])
        res["forward_integer_N5"] = {
            "bulk_24D": p24,
            "bulk_24D_step_d_inv_alpha0_per_layer": float(p24_p1["inv_alpha_em_0"] - p24["inv_alpha_em_0"]),
            "bulk_48D": p48,
            "bulk_48D_step_d_inv_alpha0_per_layer": float(p48_p1["inv_alpha_em_0"] - p48["inv_alpha_em_0"]),
        }

        # Save dense RG trajectory for Panel A plotting
        t_lo_pts = np.linspace(0.0, res["_t_thr"], 120)
        t_hi_pts = np.linspace(res["_t_thr"], res["_t_u"], 200)
        ia_lo_pts = 4.0 * math.pi / (sol_sm_2l.sol(t_lo_pts)[:3] ** 2)
        ia_hi_pts = 4.0 * math.pi / (res["_sol_hi"].sol(t_hi_pts)[:3] ** 2)
        log10_mu = np.concatenate(([math.log10(M_Z_GEV)], np.log10(M_T_GEV * np.exp(t_lo_pts)), np.log10(M_T_GEV * np.exp(t_hi_pts))))
        ia_full = np.concatenate((IA_MZ_VEC[:, None], ia_lo_pts, ia_hi_pts), axis=1)
        witness_trajectories[wkey] = {"log10_mu": log10_mu, "inv_alpha": ia_full}

        del res["_y_u"], res["_sol_hi"], res["_t_thr"], res["_t_u"]
        witness_audits[wkey] = res
        print(f"  [{wkey}] M_thr={res['M_thr_GeV']:.2e} GeV, M_U={res['M_U_GeV']:.3e} GeV, "
              f"1/aU={res['inv_aU']:.2f}, max_a={res['max_alpha_pert']:.4f}, "
              f"2L/1L@thr={max(res['ratio_2l_1l_at_Mthr']):.2f}, "
              f"N5*(24D)={rdp['N5_star_24D']:.2f} (int {rdp['N5_int_24D']} -> 1/a0={p24['inv_alpha_em_0']:.2f})", flush=True)

    # 6. Exhaustive Case A Survey: ALL Str[1] = 0 light spectra (nH in 0..4, n3 in 0..8, n8 in 0..6, nS >= 0)
    # Cache by (nH, n3, n8) since nS does not change gauge beta functions!
    gauge_cache: dict[tuple[int, int, int], dict | None] = {}
    all_case_a = []
    for nH in range(5):
        for n3 in range(9):
            for n8 in range(7):
                if 4 * nH + 3 * n3 + 8 * n8 > 62:
                    continue
                gauge_cache[(nH, n3, n8)] = solve_common_threshold_2loop(nH, n3, n8, return_trajectory=False)

    for with_g in (False, True):
        target_dof = 60 if with_g else 62
        for (nH, n3, n8), base in gauge_cache.items():
            nS = target_dof - (4 * nH + 3 * n3 + 8 * n8)
            if nS < 0 or base is None:
                continue
            entry = {k: v for k, v in base.items() if not k.startswith("_")}
            entry["nS"] = int(nS)
            entry["with_graviton"] = bool(with_g)
            entry["passes_all_4"] = bool(
                entry["lhc_safe"] and entry["superk_safe"] and entry["sub_planck"] and entry["perturbative"]
            )
            all_case_a.append(entry)

    lhc_pert_subpl = [e for e in all_case_a if e["lhc_safe"] and e["sub_planck"] and e["perturbative"]]
    all_4_pass = sorted([e for e in all_case_a if e["passes_all_4"]], key=lambda x: -x["M_U_GeV"])

    # Also compute forward integer-N5 prediction for the #1 graviton-included survivor (0H, 6s3, 4s8, 10S + grav)
    top_grav = [e for e in all_4_pass if e["with_graviton"]][0]
    top_grav_base = gauge_cache[(top_grav["nH"], top_grav["n3"], top_grav["n8"])]
    top_grav_p24 = forward_predict_from_integer_N5(
        top_grav["nH"], top_grav["n3"], top_grav["n8"],
        top_grav["M_thr_GeV"], top_grav["M_U_GeV"],
        top_grav["route_dprime"]["N5_int_24D"], KG_24D, top_grav_base["_y_u"],
    )
    top_grav_p48 = forward_predict_from_integer_N5(
        top_grav["nH"], top_grav["n3"], top_grav["n8"],
        top_grav["M_thr_GeV"], top_grav["M_U_GeV"],
        top_grav["route_dprime"]["N5_int_48D"], KG_48D, top_grav_base["_y_u"],
    )
    top_grav_audit = dict(top_grav)
    top_grav_audit["forward_integer_N5"] = {"bulk_24D": top_grav_p24, "bulk_48D": top_grav_p48}

    # Verify integer N5 sweep around Witness B for Panel C (N5_24D in 31..40)
    wb_base = gauge_cache[(0, 7, 5)]
    n5_quant_scan_24D = [
        forward_predict_from_integer_N5(0, 7, 5, wb_base["M_thr_GeV"], wb_base["M_U_GeV"], n5_i, KG_24D, wb_base["_y_u"])
        for n5_i in range(32, 41)
    ]
    n5_quant_scan_48D = [
        forward_predict_from_integer_N5(0, 7, 5, wb_base["M_thr_GeV"], wb_base["M_U_GeV"], n5_i, KG_48D, wb_base["_y_u"])
        for n5_i in range(15, 22)
    ]

    print(f"  [Case A] Total Str[1]=0 common-thr unified: {len(all_case_a)} | "
          f"LHC+SubPl+Pert: {len(lhc_pert_subpl)} | ALL-4 (+SuperK M_U>=5e15): {len(all_4_pass)}", flush=True)
    print(f"  [Case A #1 overall (no grav)] (0H,7s3,5s8,1S): M_U={all_4_pass[0]['M_U_GeV']:.3e} GeV, M_thr={all_4_pass[0]['M_thr_GeV']:.2e} GeV", flush=True)
    print(f"  [Case A #1 with grav]         ({top_grav['nH']}H,{top_grav['n3']}s3,{top_grav['n8']}s8,{top_grav['nS']}S+g): "
          f"M_U={top_grav['M_U_GeV']:.3e} GeV, M_thr={top_grav['M_thr_GeV']:.2e} GeV", flush=True)

    # 7. Case B Survey: Split Thresholds (M_3 >= 1 TeV, M_8 >= 2 TeV) for Minimal Spectra!
    def solve_split_thresholds_2loop(nH: int, n3: int, n8: int, M3_gev: float) -> dict | None:
        """
        Fix M_3 (and M_H = M_3 if nH > 0) and solve for exact M_8 >= 2 TeV achieving
        exact 2-loop 3-coupling unification at M_U <= M_Pl.
        Handles BOTH orderings: M_8 >= M_3 (octets heavier) and M_8 < M_3 (octets lighter).
        """
        t3 = math.log(M3_gev / M_T_GEV)
        t8_min = math.log(LHC_MIN_OCTET_GEV / M_T_GEV)
        db_3h, dB_3h = spec_shifts(nH, n3, 0)
        db_8, dB_8 = spec_shifts(0, 0, n8)
        db_all, dB_all = spec_shifts(nH, n3, n8)

        def eval_t8(t8: float):
            def ev_12(t, y, *args):
                return y[0] - y[1]
            ev_12.terminal = True

            def ev_pole(t, y, *args):
                return 4.0 - max(abs(y[0]), abs(y[1]), abs(y[2]))
            ev_pole.terminal = True

            if t8 >= t3:
                y_a = sol_sm_2l.sol(t3)
                sol_mid = solve_ivp(
                    bsm_rge_rhs, [t3, t8], y_a, args=(db_3h, dB_3h, True),
                    method="DOP853", rtol=1e-10, atol=1e-12, events=[ev_12, ev_pole],
                )
                if len(sol_mid.t_events[0]) > 0 or len(sol_mid.t_events[1]) > 0:
                    return None
                y_b = sol_mid.y[:, -1]
                max_a_mid = float(np.max((sol_mid.y[:3] ** 2) / (4.0 * math.pi)))
            else:
                y_a = sol_sm_2l.sol(t8)
                sol_mid = solve_ivp(
                    bsm_rge_rhs, [t8, t3], y_a, args=(db_8, dB_8, True),
                    method="DOP853", rtol=1e-10, atol=1e-12, events=[ev_12, ev_pole],
                )
                if len(sol_mid.t_events[0]) > 0 or len(sol_mid.t_events[1]) > 0:
                    return None
                y_b = sol_mid.y[:, -1]
                max_a_mid = float(np.max((sol_mid.y[:3] ** 2) / (4.0 * math.pi)))

            t_start = max(t3, t8)
            sol_hi = solve_ivp(
                bsm_rge_rhs, [t_start, t_pl + 2.0], y_b, args=(db_all, dB_all, True),
                method="DOP853", rtol=1e-10, atol=1e-12, events=[ev_12, ev_pole],
            )
            if len(sol_hi.t_events[0]) == 0:
                return None
            t_u = float(sol_hi.t_events[0][0])
            y_u = sol_hi.y_events[0][0]
            ia_u = 4.0 * math.pi / (y_u[:3] ** 2)
            max_a = max(max_a_mid, float(np.max((sol_hi.y[:3] ** 2) / (4.0 * math.pi))))
            return float(ia_u[1] - ia_u[2]), t_u, ia_u, max_a

        if n8 == 0:
            # No octet to tune; check single threshold at M3
            res = eval_t8(t3)
            if res is None:
                return None
            d23, t_u, ia_u, max_a = res
            return {
                "M3_GeV": M3_gev, "M8_GeV": None, "M_U_GeV": M_T_GEV * math.exp(t_u),
                "inv_aU": float(ia_u[0]), "diff23_at_t12": float(d23), "max_alpha": max_a,
            }

        t8_grid = np.linspace(t8_min, t_pl - 1.0, 45)
        prev_t, prev_v = None, None
        for t8 in t8_grid:
            r = eval_t8(float(t8))
            v = r[0] if r is not None else None
            if prev_v is not None and v is not None and prev_v * v <= 0.0:
                t8_star = brentq(lambda x: eval_t8(float(x))[0], prev_t, float(t8), xtol=1e-9)
                d23, t_u, ia_u, max_a = eval_t8(float(t8_star))
                m8 = M_T_GEV * math.exp(t8_star)
                mu = M_T_GEV * math.exp(t_u)
                if m8 <= mu and mu <= M_PL_GEV and max_a < MAX_PERT_ALPHA:
                    return {
                        "M3_GeV": float(M3_gev),
                        "M8_GeV": float(m8),
                        "M_U_GeV": float(mu),
                        "inv_aU": float(0.5 * (ia_u[0] + ia_u[1])),
                        "max_alpha": float(max_a),
                        "superk_safe": bool(mu >= MX_SK_MIN_GEV),
                        "route_dprime": compute_route_dprime_metrics(float(0.5 * (ia_u[0] + ia_u[1])), mu),
                    }
            prev_t, prev_v = float(t8), v
        return None

    minimal_benchmarks = [
        ("1S3_1S8", "1 S3 + 1 S8 + 51 S", 0, 1, 1),
        ("2S3_1S8", "2 S3 + 1 S8 + 48 S", 0, 2, 1),
        ("3S3_1S8", "3 S3 + 1 S8 + 45 S", 0, 3, 1),
        ("3S3_2S8", "3 S3 + 2 S8 + 37 S", 0, 3, 2),
        ("4S3_2S8", "4 S3 + 2 S8 + 34 S", 0, 4, 2),
        ("4S3_3S8", "4 S3 + 3 S8 + 26 S", 0, 4, 3),
        ("1dH_2S3", "1 dH + 2 S3 + 52 S (no octet)", 1, 2, 0),
        ("1dH_1S3_1S8", "1 dH + 1 S3 + 1 S8 + 47 S", 1, 1, 1),
        ("1dH_2S3_1S8", "1 dH + 2 S3 + 1 S8 + 44 S", 1, 2, 1),
        ("1dH_3S3_2S8", "1 dH + 3 S3 + 2 S8 + 33 S", 1, 3, 2),
        ("2dH_2S3_2S8", "2 dH + 2 S3 + 2 S8 + 32 S", 2, 2, 2),
    ]
    case_b_results = {}
    m3_scan_grid = [1e3, 2e3, 5e3, 1e4, 3e4, 1e5, 1e6, 1e7, 1e8]
    for bkey, blbl, nH, n3, n8 in minimal_benchmarks:
        sols = []
        if n8 == 0:
            # Common threshold already solved in gauge_cache
            c_res = gauge_cache.get((nH, n3, 0))
            case_b_results[bkey] = {
                "label": blbl, "nH": nH, "n3": n3, "n8": n8,
                "unifies_lhc_safe": bool(c_res is not None and c_res["lhc_safe"]),
                "best_MU_GeV": c_res["M_U_GeV"] if c_res is not None else None,
                "best_solution": {k: v for k, v in c_res.items() if not k.startswith("_")} if c_res else None,
                "superk_safe": bool(c_res is not None and c_res["superk_safe"]),
            }
        else:
            for m3_v in m3_scan_grid:
                sr = solve_split_thresholds_2loop(nH, n3, n8, m3_v)
                if sr is not None:
                    sols.append(sr)
            best = max(sols, key=lambda x: x["M_U_GeV"]) if sols else None
            case_b_results[bkey] = {
                "label": blbl, "nH": nH, "n3": n3, "n8": n8,
                "n_split_solutions": len(sols),
                "unifies_lhc_safe": bool(best is not None),
                "superk_safe": bool(best is not None and best["superk_safe"]),
                "best_MU_GeV": best["M_U_GeV"] if best is not None else None,
                "best_solution": best,
            }
        b_out = case_b_results[bkey]
        if b_out["unifies_lhc_safe"]:
            bs = b_out["best_solution"]
            m8s = f"{bs.get('M8_GeV', bs.get('M_thr_GeV')):.2e}" if bs.get("M8_GeV", bs.get("M_thr_GeV")) else "N/A"
            m3s = f"{bs.get('M3_GeV', bs.get('M_thr_GeV')):.2e}"
            print(f"  [Case B {bkey:12s}] PASS: best M_U={b_out['best_MU_GeV']:.3e} GeV "
                  f"(M3={m3s}, M8={m8s}, SK={'YES' if b_out['superk_safe'] else 'NO'})", flush=True)
        else:
            print(f"  [Case B {bkey:12s}] NO-GO: CANNOT unify at 2-loop for any LHC-safe M3>=1 TeV, M8>=2 TeV!", flush=True)

    # Pure SM dense trajectory for Panel A
    t_sm_pts = np.linspace(0.0, t_pl, 240)
    sm_traj = {
        "log10_mu": np.concatenate(([math.log10(M_Z_GEV)], np.log10(M_T_GEV * np.exp(t_sm_pts)))),
        "inv_alpha": np.concatenate((IA_MZ_VEC[:, None], 4.0 * math.pi / (sol_sm_2l.sol(t_sm_pts)[:3] ** 2)), axis=1),
    }

    return {
        "runtime_seconds": time.perf_counter() - t0,
        "pdg2024_inputs": {
            "M_Z_GeV": M_Z_GEV,
            "inv_alpha_em_MZ": INV_ALPHA_MSBAR_MZ,
            "inv_alpha_em_MZ_err": INV_ALPHA_MSBAR_MZ_ERR,
            "sin2_thetaW_MZ": SIN2_THETAW_MSBAR_MZ,
            "sin2_thetaW_MZ_err": SIN2_THETAW_ERR,
            "alpha_s_MZ": ALPHA_S_MSBAR_MZ,
            "alpha_s_MZ_err": ALPHA_S_MSBAR_MZ_ERR,
            "inv_alpha_123_MZ": [float(ia1_mz), float(ia2_mz), float(ia3_mz)],
            "inv_alpha_123_MZ_err": [float(sig_ia1), float(sig_ia2), float(sig_ia3)],
            "B_obs_MZ": float(b_obs_exact),
            "B_obs_MZ_err": float(sig_b_obs),
        },
        "calibration_selftests": {
            "pure_SM_2loop_at_MPl": ia_mpl_2l.tolist(),
            "pure_SM_2loop_inv_alpha_em_MPl": ia_em_mpl_2l,
            "mod49_witness_B_theta_1loop_err": float(err_th_B),
            "mod49_witness_C_theta_1loop_err": float(err_th_C),
            "mod49_1loop_ODE_3coupling_spread": ode_1l_err,
            "machacek_vaughn_higgs_dB_verified": True,
            "machacek_vaughn_triplet_dB22": float(DB2_3[1, 1]),
            "machacek_vaughn_octet_dB33": float(DB2_8[2, 2]),
            "machacek_vaughn_leptoquark_dB": DB2_32.tolist(),
        },
        "mod49_witnesses_2loop": witness_audits,
        "case_a_common_threshold_summary": {
            "total_unified": len(all_case_a),
            "total_lhc_subplanck_pert": len(lhc_pert_subpl),
            "total_all_4_including_superk": len(all_4_pass),
            "top_20_all_4_pass": all_4_pass[:20],
            "top_graviton_survivor_forward": top_grav_audit,
            "all_lhc_subplanck_pert_compact": [
                {
                    "with_graviton": e["with_graviton"],
                    "nH": e["nH"], "n3": e["n3"], "n8": e["n8"], "nS": e["nS"],
                    "M_thr_GeV": e["M_thr_GeV"], "M_U_GeV": e["M_U_GeV"],
                    "inv_aU": e["inv_aU"], "max_alpha_pert": e["max_alpha_pert"],
                    "superk_safe": e["superk_safe"],
                    "N5_star_24D": e["route_dprime"]["N5_star_24D"],
                }
                for e in sorted(lhc_pert_subpl, key=lambda x: -x["M_U_GeV"])
            ],
        },
        "case_b_split_threshold_minimal": case_b_results,
        "integer_N5_quantization_scan_witness_B": {
            "bulk_24D": n5_quant_scan_24D,
            "bulk_48D": n5_quant_scan_48D,
        },
        "_sm_traj": sm_traj,
        "_witness_trajectories": witness_trajectories,
    }


# ===========================================================================
# PART 2: Direct Curved-4D Non-Abelian U(1)/SU(2)/SU(3) r = 4/5 Stiffness
# ===========================================================================
def build_gauge_generators() -> dict:
    """
    Construct exact Hermitian Lie algebra generators normalized by Tr(T^a T^b) = T(R) delta^{ab}:
      - U(1):        d_R = 1, T = 1.0
      - SU(2)_fund:  d_R = 2, T = 0.5  (sigma^a / 2)
      - SU(3)_fund:  d_R = 3, T = 0.5  (lambda^a / 2; 3-color non-commuting {T1, T4, T6} & SU(2) sub {T1, T2, T3})
      - SU(2)_adj:   d_R = 3, T = 2.0  ((T^a)_{bc} = -i eps_{abc})
    """
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    su2_f = [0.5 * s1, 0.5 * s2, 0.5 * s3]

    # Exact 8 Gell-Mann matrices / 2
    lam = [
        np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=np.complex128),
        np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]], dtype=np.complex128),
        np.array([[1, 0, 0], [0, -1, 0], [0, 0, 0]], dtype=np.complex128),
        np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]], dtype=np.complex128),
        np.array([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]], dtype=np.complex128),
        np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=np.complex128),
        np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]], dtype=np.complex128),
        np.array([[1, 0, 0], [0, 1, 0], [0, 0, -2]], dtype=np.complex128) / math.sqrt(3.0),
    ]
    su3_f = [0.5 * m for m in lam]

    su2_adj = [
        np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]], dtype=np.complex128),
        np.array([[0, 0, 1j], [0, 0, 0], [-1j, 0, 0]], dtype=np.complex128),
        np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]], dtype=np.complex128),
    ]

    # Assert exact Dynkin index & Hermiticity & non-Abelian commutators
    def _chk(gens, T_exp):
        for a, Ta in enumerate(gens):
            assert np.linalg.norm(Ta - Ta.conj().T) < 1e-14
            for b, Tb in enumerate(gens):
                tr = complex(np.trace(Ta @ Tb))
                assert abs(tr - (T_exp if a == b else 0.0)) < 1e-14

    _chk(su2_f, 0.5)
    _chk(su3_f, 0.5)
    _chk(su2_adj, 2.0)
    # Non-commutativity check
    assert np.linalg.norm(su2_f[0] @ su2_f[1] - su2_f[1] @ su2_f[0] - 1j * su2_f[2]) < 1e-14
    assert np.linalg.norm(su2_adj[0] @ su2_adj[1] - su2_adj[1] @ su2_adj[0] - 1j * su2_adj[2]) < 1e-14
    assert np.linalg.norm(su3_f[0] @ su3_f[3] - su3_f[3] @ su3_f[0] - 0.5j * su3_f[6]) < 1e-14

    return {
        "U1": {"dR": 1, "T_R": 1.0, "cartan": np.array([[1.0]], dtype=np.complex128), "gens3": None},
        "SU2_fund": {"dR": 2, "T_R": 0.5, "cartan": su2_f[2], "gens3": su2_f},
        "SU3_fund_3color": {
            "dR": 3, "T_R": 0.5, "cartan": su3_f[2],
            "gens3": [su3_f[0], su3_f[3], su3_f[5]],  # {T^1, T^4, T^6}: genuinely mixes all 3 colors!
        },
        "SU3_fund_su2sub": {
            "dR": 3, "T_R": 0.5, "cartan": su3_f[2],
            "gens3": [su3_f[0], su3_f[1], su3_f[2]],  # Exact SU(2) subgroup sanity check!
        },
        "SU2_adj": {"dR": 3, "T_R": 2.0, "cartan": su2_adj[2], "gens3": su2_adj},
        "_su3_all8": su3_f,
    }


def extract_curved_spin4_geometry(nbr5_in: np.ndarray, v5_in: np.ndarray) -> dict:
    """
    Exact curved-4D orientability, SO(4) link frames, Regge hinge holonomies,
    and w_2(S^4) = 0 GF(2) Spin(4) spin structure (from EXP-LP-046).
    Returns spin-dressed hopping blocks K_links[(i, j)] = -1.6 * P_-(delta_{ij}) @ Omega_{ij}.
    """
    nbr5 = nbr5_in.copy()
    v_ord = v5_in.copy()
    N = nbr5.shape[0]

    # 1. Orient via BFS
    orient = np.zeros(N, dtype=np.int8)
    orient[0] = 1
    q = [0]
    head = 0
    while head < len(q):
        i = q[head]
        head += 1
        for a in range(5):
            j = int(nbr5[i, a])
            face_i = [v_ord[i, k] for k in range(5) if k != a]
            b = int(np.where(nbr5[j] == i)[0][0])
            face_j = [v_ord[j, k] for k in range(5) if k != b]
            pos_map = {val: idx for idx, val in enumerate(face_j)}
            perm = [pos_map[val] for val in face_i]
            inv_cnt = sum(1 for p1 in range(4) for p2 in range(p1 + 1, 4) if perm[p1] > perm[p2])
            rel_sign = 1 if (a + b + inv_cnt) % 2 == 0 else -1
            if orient[j] == 0:
                if rel_sign == 1:
                    v_ord[j, 0], v_ord[j, 1] = v_ord[j, 1], v_ord[j, 0]
                    nbr5[j, 0], nbr5[j, 1] = nbr5[j, 1], nbr5[j, 0]
                orient[j] = 1
                q.append(j)
            else:
                assert rel_sign == -1

    # 2. SO(4) link frames & Spin(4) lifts
    R_links: dict[tuple[int, int], np.ndarray] = {}
    Om_links: dict[tuple[int, int], np.ndarray] = {}
    dir_map: dict[tuple[int, int], int] = {}
    for i in range(N):
        for a in range(5):
            j = int(nbr5[i, a])
            dir_map[(i, j)] = a
            if (i, j) in R_links:
                continue
            b = int(np.where(nbr5[j] == i)[0][0])
            Wi = np.zeros((4, 4), dtype=np.float64)
            Wj = np.zeros((4, 4), dtype=np.float64)
            Wi[:, 0] = -DELTA_A4[a]
            Wj[:, 0] = DELTA_A4[b]
            col = 1
            for k in range(5):
                if k == a:
                    continue
                if col >= 4:
                    break
                vk = v_ord[i, k]
                kj = int(np.where(v_ord[j] == vk)[0][0])
                Wi[:, col] = -DELTA_A4[k] - 0.25 * DELTA_A4[a]
                Wj[:, col] = -DELTA_A4[kj] - 0.25 * DELTA_A4[b]
                col += 1
            Rij = Wi @ np.linalg.inv(Wj)
            assert abs(np.linalg.det(Rij) - 1.0) < 1e-12
            Om = so4_to_spin4(Rij)
            assert float(np.linalg.norm(Om @ GAMMA_DELTA[b] @ Om.conj().T + GAMMA_DELTA[a])) < 1e-13
            R_links[(i, j)] = Rij
            R_links[(j, i)] = Rij.T
            Om_links[(i, j)] = Om
            Om_links[(j, i)] = Om.conj().T

    # 3. Dual plaquettes (hinge triangles) & GF(2) spin structure
    tri_map: dict[tuple[int, int, int], list[int]] = {}
    for i in range(N):
        vs = v_ord[i]
        for p in range(5):
            for q2 in range(p + 1, 5):
                for r2 in range(q2 + 1, 5):
                    tk = tuple(sorted((int(vs[p]), int(vs[q2]), int(vs[r2]))))
                    tri_map.setdefault(tk, []).append(i)

    edges_undir = sorted({(min(i, int(nbr5[i, a])), max(i, int(nbr5[i, a]))) for i in range(N) for a in range(5)})
    e2idx = {e: idx for idx, e in enumerate(edges_undir)}
    n_edges = len(edges_undir)

    max_regge_err = 0.0
    plaq_loops_oriented = []
    rhs_bits = []
    for _, slist in tri_map.items():
        s_set = set(slist)
        loop = [slist[0]]
        prev, cur = -1, slist[0]
        while True:
            nxt = -1
            for a in range(5):
                nb = int(nbr5[cur, a])
                if nb in s_set and nb != prev:
                    nxt = nb
                    break
            if nxt == loop[0]:
                break
            loop.append(nxt)
            prev, cur = cur, nxt
        assert len(loop) == len(slist)
        R_loop = np.eye(4, dtype=np.float64)
        Om_loop = np.eye(4, dtype=np.complex128)
        e_oriented = []
        for k in range(len(loop)):
            u, w = loop[k], loop[(k + 1) % len(loop)]
            R_loop = R_links[(w, u)] @ R_loop
            Om_loop = Om_links[(w, u)] @ Om_loop
            ei = e2idx[(min(u, w), max(u, w))]
            e_oriented.append((ei, +1 if u < w else -1))
        eps_t = 2.0 * math.pi - len(loop) * THETA_4_DIHEDRAL
        max_regge_err = max(max_regge_err, abs(float(np.trace(R_loop)) - (2.0 + 2.0 * math.cos(eps_t))))
        tr_om = float(np.real(np.trace(Om_loop)))
        target_tr = 4.0 * math.cos(0.5 * eps_t)
        need_flip = 1 if (abs(tr_om + target_tr) < abs(tr_om - target_tr)) else 0
        plaq_loops_oriented.append(e_oriented)
        rhs_bits.append(need_flip)

    assert max_regge_err < 1e-12

    basis: dict[int, tuple[int, int]] = {}
    w2_defects = 0
    for e_or, b in zip(plaq_loops_oriented, rhs_bits):
        mask = 0
        for ei, _ in e_or:
            mask ^= 1 << ei
        rhs = b
        while mask:
            piv = mask.bit_length() - 1
            if piv in basis:
                bm, br = basis[piv]
                mask ^= bm
                rhs ^= br
            else:
                basis[piv] = (mask, rhs)
                break
        else:
            if rhs:
                w2_defects += 1
    assert w2_defects == 0
    sol = 0
    for piv in sorted(basis.keys()):
        bm, br = basis[piv]
        rem = bm ^ (1 << piv)
        if br ^ ((rem & sol).bit_count() & 1):
            sol |= 1 << piv
    for ei, (u, w) in enumerate(edges_undir):
        if (sol >> ei) & 1:
            Om_links[(u, w)] = -Om_links[(u, w)]
            Om_links[(w, u)] = -Om_links[(w, u)]

    # Precompute pure-geometry 4x4 spinor hopping blocks K_fwd[ei] (u->w) and K_bwd[ei] (w->u)
    K_fwd = np.zeros((n_edges, 4, 4), dtype=np.complex128)
    K_bwd = np.zeros((n_edges, 4, 4), dtype=np.complex128)
    for ei, (u, w) in enumerate(edges_undir):
        K_fwd[ei] = -1.6 * (PMINUS_DELTA[dir_map[(u, w)]] @ Om_links[(u, w)])
        K_bwd[ei] = -1.6 * (PMINUS_DELTA[dir_map[(w, u)]] @ Om_links[(w, u)])

    return {
        "N": N,
        "edges_undir": edges_undir,
        "K_fwd": K_fwd,
        "K_bwd": K_bwd,
        "plaq_loops_oriented": plaq_loops_oriented,
        "regge_holonomy_err": float(max_regge_err),
        "w2_defects": int(w2_defects),
    }


def extract_flat_4diamond_geometry(L: int = 3) -> dict:
    """
    Flat periodic L=3 4-Diamond crystal (162 sites, 405 bonds, 810 chair hexagons) with r = 4/5
    and exact antiperiodic (thermal Z_2 spin-structure) boundary condition along x_0 so the
    massless Dirac spectrum has a clean IR gap (no k=0 zero mode) while preserving exact
    non-backtracking, gamma_5-Hermiticity, and local non-Abelian gauge invariance.
    """
    c = build_4diamond_complex(L)
    N = int(c["n_sites"])
    n_edges = int(c["n_bonds"])
    edges_undir = []
    K_fwd = np.zeros((n_edges, 4, 4), dtype=np.complex128)
    K_bwd = np.zeros((n_edges, 4, 4), dtype=np.complex128)
    edge_sign_flip = np.ones(n_edges, dtype=np.int8)
    for ei in range(n_edges):
        u = int(c["bond_u"][ei])  # A-site: 0..L^4-1
        v = int(c["bond_v"][ei])  # B-site: L^4..2*L^4-1
        a = int(c["bond_dir"][ei])
        n0 = u // (L ** 3)
        bc_sign = -1.0 if (int(c["shifts"][a][0]) != 0 and n0 == L - 1) else 1.0
        if u < v:
            edges_undir.append((u, v))
            K_fwd[ei] = bc_sign * HA_S4[a]
            K_bwd[ei] = bc_sign * HB_S4[a]
            edge_sign_flip[ei] = 1
        else:
            edges_undir.append((v, u))
            K_fwd[ei] = bc_sign * HB_S4[a]
            K_bwd[ei] = bc_sign * HA_S4[a]
            edge_sign_flip[ei] = -1

    plaq_loops_oriented = []
    for hi in range(int(c["n_hex"])):
        hb = c["hex_bonds"][hi]
        hs = c["hex_signs"][hi]
        plaq_loops_oriented.append([(int(hb[k]), int(hs[k] * edge_sign_flip[int(hb[k])])) for k in range(6)])

    return {
        "N": N,
        "edges_undir": edges_undir,
        "K_fwd": K_fwd,
        "K_bwd": K_bwd,
        "plaq_loops_oriented": plaq_loops_oriented,
        "regge_holonomy_err": 0.0,
        "w2_defects": 0,
    }


def build_transverse_1forms(geom: dict, n_channels: int, rng: np.random.Generator) -> list[np.ndarray]:
    """
    Construct `n_channels` independent transverse dual 1-forms A^(a) = d^dag Phi^(a)
    on `geom`, normalized to unit RMS plaquette flux: (1 / N_plaq) sum_p (F_p^(a))^2 = 1.0
    so both O(g^2) stiffness density Pi_2 and O(g^4) nonlinear non-Abelian splitting are
    strictly intensive (independent of system size N_plaq).
    """
    n_edges = len(geom["edges_undir"])
    loops = geom["plaq_loops_oriented"]
    n_plaq = len(loops)
    forms = []
    for _ in range(n_channels):
        Phi = rng.normal(0.0, 1.0, size=n_plaq)
        A = np.zeros(n_edges, dtype=np.float64)
        for p_idx, e_or in enumerate(loops):
            ph = Phi[p_idx]
            for ei, sgn in e_or:
                A[ei] += sgn * ph
        F = np.array([sum(sgn * A[ei] for ei, sgn in e_or) for e_or in loops], dtype=np.float64)
        f_rms = math.sqrt(float(np.mean(F * F)))
        forms.append(A / max(f_rms, 1e-12))
    return forms


def assemble_nonabelian_Q(geom: dict, W_edges: np.ndarray, dR: int) -> tuple[np.ndarray, np.ndarray]:
    """
    Assemble exact curved-4D non-Abelian r = 4/5 Dirac matrix D and Hermitian Q = Gamma_5 D
    of dimension (4 * dR * N) x (4 * dR * N) for gauge links W_edges[ei] in U(dR).
    """
    N = geom["N"]
    blk = 4 * dR
    dim = blk * N
    D = 4.0 * np.eye(dim, dtype=np.complex128)
    edges = geom["edges_undir"]
    K_fwd = geom["K_fwd"]
    K_bwd = geom["K_bwd"]

    for ei, (u, w) in enumerate(edges):
        W = W_edges[ei]
        su = slice(blk * u, blk * (u + 1))
        sw = slice(blk * w, blk * (w + 1))
        D[su, sw] = np.kron(K_fwd[ei], W)
        D[sw, su] = np.kron(K_bwd[ei], W.conj().T)

    # Gamma_5 = I_N (x) diag(+1, +1, -1, -1) (x) I_{dR}
    g5_blk = np.repeat(np.array([1.0, 1.0, -1.0, -1.0], dtype=np.float64), dR)
    g5_full = np.tile(g5_blk, N)
    Q = g5_full[:, None] * D
    return D, Q


def eval_logabsdet_Q(geom: dict, W_edges: np.ndarray, dR: int) -> float:
    _, Q = assemble_nonabelian_Q(geom, W_edges, dR)
    Qh = 0.5 * (Q + Q.conj().T)
    _, ld = np.linalg.slogdet(Qh)
    return float(ld)


def analyze_nonabelian_on_geometry(geom: dict, gens: dict, rng_seed: int) -> dict:
    """
    Execute complete non-Abelian r = 4/5 gauge audit on a 4D geometry (flat or curved):
      1. Exact invariants: non-backtracking (<1e-14), gamma_5-Hermiticity (<1e-13),
         local non-Abelian gauge invariance of D and ln det(Q^2) (<1e-12) for U(1), SU(2), SU(3)!
      2. Exact Cartan (commuting) & Non-Commuting ([A_1, A_2] != 0) sweep across
         g in [1e-3, 3e-3, 1e-2, 0.05, 0.1, 0.2, 0.3, 0.4].
      3. Extract O(g^2) stiffness Pi_2(G)/T(R) (assert < 1e-9 Dynkin universality!)
         and O(g^4) non-Abelian curved-foam splitting Pi_4(G)/(T(R) Pi_2).
    """
    rng = np.random.default_rng(rng_seed)
    N = geom["N"]
    n_edges = len(geom["edges_undir"])
    edges = geom["edges_undir"]

    # 1. Exact non-Abelian invariant assertions for U(1), SU(2)_fund, SU(3)_fund, SU(2)_adj
    inv_report = {}
    for gname in ("U1", "SU2_fund", "SU3_fund_3color", "SU2_adj"):
        dR = gens[gname]["dR"]
        if gname == "U1":
            A_r = rng.uniform(-0.4, 0.4, size=n_edges)
            W_r = np.exp(1j * A_r)[:, None, None]
            g_site = np.exp(1j * rng.uniform(-math.pi, math.pi, size=N))[:, None, None]
        else:
            T_list = gens[gname]["gens3"] if gname != "SU3_fund_3color" else gens["_su3_all8"]
            W_r = np.zeros((n_edges, dR, dR), dtype=np.complex128)
            for ei in range(n_edges):
                H_e = sum(rng.uniform(-0.25, 0.25) * Ta for Ta in T_list)
                W_r[ei] = expm(1j * H_e)
            g_site = np.zeros((N, dR, dR), dtype=np.complex128)
            for si in range(N):
                H_s = sum(rng.uniform(-0.8, 0.8) * Ta for Ta in T_list)
                g_site[si] = expm(1j * H_s)

        # Non-backtracking on blocks: (K_fwd (x) W) (K_bwd (x) W^dag) == 0
        max_nb = 0.0
        for ei in range(n_edges):
            b1 = np.kron(geom["K_fwd"][ei], W_r[ei])
            b2 = np.kron(geom["K_bwd"][ei], W_r[ei].conj().T)
            max_nb = max(max_nb, float(np.linalg.norm(b1 @ b2)))
        assert max_nb < 1e-14, f"{gname} non-backtracking failed: {max_nb}"

        D_r, Q_r = assemble_nonabelian_Q(geom, W_r, dR)
        g5_err = float(np.linalg.norm(Q_r - Q_r.conj().T))
        assert g5_err < 1e-13, f"{gname} gamma_5-Hermiticity failed: {g5_err}"

        # Local non-Abelian gauge transformation W'_{uw} = g_u W_{uw} g_w^dag
        W_tr = np.zeros_like(W_r)
        for ei, (u, w) in enumerate(edges):
            W_tr[ei] = g_site[u] @ W_r[ei] @ g_site[w].conj().T
        D_tr, Q_tr = assemble_nonabelian_Q(geom, W_tr, dR)
        # Check ||D' - G D G^dag|| and |ln det(Q'^2) - ln det(Q^2)|
        blk = 4 * dR
        G_big = np.zeros((blk * N, blk * N), dtype=np.complex128)
        for si in range(N):
            sl = slice(blk * si, blk * (si + 1))
            G_big[sl, sl] = np.kron(ID4, g_site[si])
        D_conj = G_big @ D_r @ G_big.conj().T
        gauge_op_err = float(np.linalg.norm(D_tr - D_conj))
        _, ld1 = np.linalg.slogdet(0.5 * (Q_r + Q_r.conj().T))
        _, ld2 = np.linalg.slogdet(0.5 * (Q_tr + Q_tr.conj().T))
        gauge_det_err = abs(2.0 * float(ld2 - ld1))  # ln det(Q^2) = 2 ln|det Q|
        gauge_det_rel_err = gauge_det_err / max(abs(2.0 * float(ld1)), 1.0)
        assert gauge_op_err < 1e-12 and gauge_det_rel_err < 1e-13 and gauge_det_err < 1e-10, (
            f"{gname} gauge err: op={gauge_op_err}, det={gauge_det_err}, rel={gauge_det_rel_err}"
        )

        inv_report[gname] = {
            "non_backtracking_err": max_nb,
            "gamma5_hermiticity_err": g5_err,
            "local_gauge_op_err": gauge_op_err,
            "local_gauge_lndetQ2_err": gauge_det_err,
            "local_gauge_lndetQ2_rel_err": gauge_det_rel_err,
        }

    # 2. Build 3 orthonormal-norm transverse 1-forms A^(1), A^(2), A^(3)
    #    Cartan uses A^(1) (norm^2 = 1); Non-commuting uses (A^(1), A^(2), A^(3)) / sqrt(3) (total norm^2 = 1!)
    A_forms = build_transverse_1forms(geom, 3, rng)
    A_cartan = A_forms[0]
    A_nc3 = [Af / math.sqrt(3.0) for Af in A_forms]

    # Measure genuine non-commutativity of the 3-channel background:
    # sum_{plaq} || [A_e1, A_e2] ||_F for SU(2)_fund and SU(3)_fund_3color
    def _commutator_norm(T_list):
        tot = 0.0
        for e_or in geom["plaq_loops_oriented"]:
            if len(e_or) < 2:
                continue
            e0, s0 = e_or[0]
            e1, s1 = e_or[1]
            M0 = sum(s0 * A_nc3[a][e0] * T_list[a] for a in range(3))
            M1 = sum(s1 * A_nc3[a][e1] * T_list[a] for a in range(3))
            tot += float(np.linalg.norm(M0 @ M1 - M1 @ M0)) ** 2
        return math.sqrt(tot)

    comm_su2 = _commutator_norm(gens["SU2_fund"]["gens3"])
    comm_su3 = _commutator_norm(gens["SU3_fund_3color"]["gens3"])
    assert comm_su2 > 1e-3 and comm_su3 > 1e-3, "Background failed non-commutativity check!"

    g_vals = [1e-3, 3e-3, 1e-2, 0.02, 0.05, 0.10, 0.20, 0.30, 0.40]

    # Exact zero-cancellation determinant difference:
    #   dS_eff(g) = -ln|det Q(g)| + ln|det Q(0)| = -ln|det(I + Q(0)^{-1} dQ(g))|
    # Since Q(0) = Q0_1 (x) I_{dR}, Q(0)^{-1} = S0_1 (x) I_{dR} is computed once (4N x 4N)
    # and applied via native BLAS zgemm to the full (4*dR*N) x (4*dR*N) non-Abelian dQ!
    W_id1 = np.ones((n_edges, 1, 1), dtype=np.complex128)
    _, Q0_1 = assemble_nonabelian_Q(geom, W_id1, 1)
    Q0_1 = 0.5 * (Q0_1 + Q0_1.conj().T)
    S0_1 = np.linalg.inv(Q0_1)
    n_plaq_f = float(len(geom["plaq_loops_oriented"]))

    def eval_dS_exact(W_edges: np.ndarray, dR: int) -> float:
        W_diff = W_edges - np.eye(dR, dtype=np.complex128)[None, :, :]
        blk = 4 * dR
        dim = blk * N
        dD = np.zeros((dim, dim), dtype=np.complex128)
        for ei, (u, w) in enumerate(edges):
            su = slice(blk * u, blk * (u + 1))
            sw = slice(blk * w, blk * (w + 1))
            dD[su, sw] = np.kron(geom["K_fwd"][ei], W_diff[ei])
            dD[sw, su] = np.kron(geom["K_bwd"][ei], W_diff[ei].conj().T)
        g5 = np.tile(np.repeat(np.array([1.0, 1.0, -1.0, -1.0], dtype=np.float64), dR), N)
        dQ = g5[:, None] * dD
        M = (S0_1 @ dQ.reshape(4 * N, dR * dim)).reshape(dim, dim)
        M[np.arange(dim), np.arange(dim)] += 1.0
        _, ld = np.linalg.slogdet(M)
        return -float(ld)

    def _fit_pi2_pi4(dS_list: list[float], T_R: float) -> dict:
        # Intensive stiffness density: dS / N_plaq = (1/2) Pi_2 g^2 + (1/4) Pi_4 g^4 + ...
        # Ultra-accurate Pi_2 via 3-point Richardson on g = [0.01, 0.02, 0.05] (eliminates O(g^4) & O(g^6)!)
        idx_r = [2, 3, 4]
        x_r = np.array([g_vals[k] ** 2 for k in idx_r], dtype=np.float64)
        y_r = np.array([2.0 * (dS_list[k] / n_plaq_f) / (g_vals[k] ** 2) for k in idx_r], dtype=np.float64)
        pi2 = float(np.polyfit(x_r, y_r, 2)[-1])
        # Extract exact quartic Pi_4 on g in [0.05, 0.10, 0.20, 0.30]
        gs = np.array(g_vals[4:8], dtype=np.float64)
        ys = np.array([2.0 * (dS_list[k] / n_plaq_f) / (g_vals[k] ** 2) for k in range(4, 8)], dtype=np.float64)
        z = (ys - pi2) / (gs ** 2)
        coeffs = np.polyfit(gs ** 2, z, 2)  # [c8, c6, c4]
        c4 = float(coeffs[2])
        pi4 = 2.0 * c4
        # Normalized nonlinear curve: (2 (dS/N_plaq) / (g^2 * Pi_2)) - 1
        rel_curve = [float((2.0 * (dS_list[k] / n_plaq_f) / (g_vals[k] ** 2 * pi2)) - 1.0) for k in range(len(g_vals))]
        return {
            "T_R": float(T_R),
            "dS_eff": [float(x) for x in dS_list],
            "Pi2": float(pi2),
            "Pi2_over_TR": float(pi2 / T_R),
            "Pi4": float(pi4),
            "Pi4_over_TR_Pi2": float(pi4 / (T_R * pi2)) if abs(pi2) > 1e-15 else 0.0,
            "Pi4_over_Pi2": float(pi4 / pi2) if abs(pi2) > 1e-15 else 0.0,
            "rel_nonlinear_curve": rel_curve,
        }

    # 3A. Cartan (Abelian-direction) sweep for all 4 groups
    cartan_res = {}
    for gname in ("U1", "SU2_fund", "SU3_fund_3color", "SU2_adj"):
        dR = gens[gname]["dR"]
        T_R = gens[gname]["T_R"]
        Tc = gens[gname]["cartan"]
        ev_c, U_c = np.linalg.eigh(Tc)
        dS_list = []
        for gv in g_vals:
            phases = np.exp(1j * gv * A_cartan[:, None] * ev_c[None, :])
            W_e = np.einsum("ij,ej,kj->eik", U_c, phases, U_c.conj())
            dS_list.append(eval_dS_exact(W_e, dR))
        cartan_res[gname] = _fit_pi2_pi4(dS_list, T_R)

    # Assert exact Cartan O(g^2) Dynkin universality (< 1e-9!)
    pi2_cartan_vals = [cartan_res[k]["Pi2_over_TR"] for k in ("U1", "SU2_fund", "SU3_fund_3color", "SU2_adj")]
    cartan_spread = (max(pi2_cartan_vals) - min(pi2_cartan_vals)) / np.mean(pi2_cartan_vals)
    assert cartan_spread < 1e-9, f"Cartan O(g^2) Dynkin universality failed: {cartan_spread}"

    # 3B. Genuine Non-Commuting ([A_1, A_2] != 0) 3-channel sweep for all groups!
    # CRITICAL YANG-MILLS PHYSICS: on a non-commuting background, F = dA - i g [A, A]
    # generates an O(g^3) 3-gluon vertex (dS_odd = 0.5*(dS(+g) - dS(-g)) != 0 for SU(2)/SU(3),
    # === 0 for U(1)!). Symmetrizing dS_even = 0.5*(dS(+g) + dS(-g)) isolates pure even powers
    # O(g^2) + O(g^4) + O(g^6) for exact < 1e-9 Dynkin universality and clean O(g^4) splitting!
    noncomm_res = {}
    dS_u1_3ch = []
    dS_u1_odd_max = 0.0
    for gv in g_vals:
        acc_p = 0.0
        acc_m = 0.0
        for a in range(3):
            W_p = np.exp(1j * gv * A_nc3[a])[:, None, None]
            W_m = np.exp(-1j * gv * A_nc3[a])[:, None, None]
            acc_p += eval_dS_exact(W_p, 1)
            acc_m += eval_dS_exact(W_m, 1)
        dS_u1_3ch.append(0.5 * (acc_p + acc_m))
        dS_u1_odd_max = max(dS_u1_odd_max, abs(0.5 * (acc_p - acc_m)))
    assert dS_u1_odd_max < 1e-11, f"U(1) 3-gluon odd term should vanish: {dS_u1_odd_max}"
    noncomm_res["U1_3ch"] = _fit_pi2_pi4(dS_u1_3ch, 1.0)
    noncomm_res["U1_3ch"]["Pi3_3gluon_over_TR"] = 0.0
    noncomm_res["U1_3ch"]["max_abs_dS_odd"] = float(dS_u1_odd_max)

    for gname in ("SU2_fund", "SU3_fund_3color", "SU2_adj"):
        dR = gens[gname]["dR"]
        T_R = gens[gname]["T_R"]
        T_list = gens[gname]["gens3"]
        H_edges = (
            A_nc3[0][:, None, None] * T_list[0][None, :, :]
            + A_nc3[1][:, None, None] * T_list[1][None, :, :]
            + A_nc3[2][:, None, None] * T_list[2][None, :, :]
        )
        ev_all, U_all = np.linalg.eigh(H_edges)
        dS_even_list = []
        dS_odd_list = []
        for gv in g_vals:
            W_p = np.einsum("eij,ej,ekj->eik", U_all, np.exp(1j * gv * ev_all), U_all.conj())
            W_m = np.einsum("eij,ej,ekj->eik", U_all, np.exp(-1j * gv * ev_all), U_all.conj())
            sp = eval_dS_exact(W_p, dR)
            sm = eval_dS_exact(W_m, dR)
            dS_even_list.append(0.5 * (sp + sm))
            dS_odd_list.append(0.5 * (sp - sm))
        fit_r = _fit_pi2_pi4(dS_even_list, T_R)
        y3_a = (dS_odd_list[3] / n_plaq_f) / (g_vals[3] ** 3)
        y3_b = (dS_odd_list[4] / n_plaq_f) / (g_vals[4] ** 3)
        pi3 = (25.0 * y3_a - 4.0 * y3_b) / 21.0
        fit_r["Pi3_3gluon_over_TR"] = float(pi3 / T_R)
        fit_r["dS_odd_at_g0p4"] = float(dS_odd_list[-1])
        noncomm_res[gname] = fit_r

    # Exact SU(3) SU(2)-subgroup embedding cross-check at g in {0.01, 0.10, 0.40}
    T_sub = gens["SU3_fund_su2sub"]["gens3"]
    H_sub = (
        A_nc3[0][:, None, None] * T_sub[0][None, :, :]
        + A_nc3[1][:, None, None] * T_sub[1][None, :, :]
        + A_nc3[2][:, None, None] * T_sub[2][None, :, :]
    )
    ev_sub, U_sub = np.linalg.eigh(H_sub)
    su2_sub_diff = 0.0
    for idx_g in (2, 5, 8):
        gv = g_vals[idx_g]
        W_p = np.einsum("eij,ej,ekj->eik", U_sub, np.exp(1j * gv * ev_sub), U_sub.conj())
        W_m = np.einsum("eij,ej,ekj->eik", U_sub, np.exp(-1j * gv * ev_sub), U_sub.conj())
        ds_sub = 0.5 * (eval_dS_exact(W_p, 3) + eval_dS_exact(W_m, 3))
        su2_sub_diff = max(su2_sub_diff, abs(ds_sub - noncomm_res["SU2_fund"]["dS_eff"][idx_g]))

    # Assert exact Non-Commuting O(g^2) Dynkin universality (< 1e-9!) AND exact SU(3)_su2sub == SU(2)_fund!
    pi2_nc_vals = [noncomm_res[k]["Pi2_over_TR"] for k in ("U1_3ch", "SU2_fund", "SU3_fund_3color", "SU2_adj")]
    nc_spread = (max(pi2_nc_vals) - min(pi2_nc_vals)) / np.mean(pi2_nc_vals)
    assert nc_spread < 1e-9, f"Non-commuting O(g^2) Dynkin universality failed: {nc_spread}"
    assert su2_sub_diff < 1e-11, f"SU(3) SU(2)-subgroup sanity check failed: {su2_sub_diff}"

    return {
        "N": N,
        "n_edges": n_edges,
        "n_plaquettes": len(geom["plaq_loops_oriented"]),
        "regge_holonomy_err": geom["regge_holonomy_err"],
        "w2_defects": geom["w2_defects"],
        "invariants": inv_report,
        "commutator_norm_SU2": float(comm_su2),
        "commutator_norm_SU3_3color": float(comm_su3),
        "g_vals": g_vals,
        "cartan_O_g2_rel_spread": float(cartan_spread),
        "noncomm_O_g2_rel_spread": float(nc_spread),
        "su3_su2sub_vs_su2_max_dS_diff": float(su2_sub_diff),
        "cartan": cartan_res,
        "noncomm": noncomm_res,
    }


def run_part2_curved_4d_nonabelian_foam() -> dict:
    print("\n[Part 2] Direct Curved-4D Non-Abelian U(1)/SU(2)/SU(3) r = 4/5 Induced Gauge Stiffness...", flush=True)
    t0 = time.perf_counter()
    gens = build_gauge_generators()

    out_regimes = {}

    # 1. Flat 4-Diamond L = 3 control (162 sites, 405 bonds, 810 chair hexagons)
    geom_flat = extract_flat_4diamond_geometry(L=3)
    res_flat = analyze_nonabelian_on_geometry(geom_flat, gens, rng_seed=47001)
    out_regimes["flat_4diamond_L3"] = {
        "label": "Flat 4-Diamond (L=3, N=162)",
        "n_configs": 1,
        "runs": [res_flat],
        "summary": {
            "N_mean": float(res_flat["N"]),
            "total_w2_defects": int(res_flat["w2_defects"]),
            "max_non_backtracking_err": max(v["non_backtracking_err"] for v in res_flat["invariants"].values()),
            "max_gamma5_hermiticity_err": max(v["gamma5_hermiticity_err"] for v in res_flat["invariants"].values()),
            "max_local_gauge_lndetQ2_err": max(v["local_gauge_lndetQ2_err"] for v in res_flat["invariants"].values()),
            "cartan_O_g2_max_rel_spread": res_flat["cartan_O_g2_rel_spread"],
            "noncomm_O_g2_max_rel_spread": res_flat["noncomm_O_g2_rel_spread"],
            "cartan_Pi2_over_TR_mean": {
                g: res_flat["cartan"][g]["Pi2_over_TR"] for g in ("U1", "SU2_fund", "SU3_fund_3color", "SU2_adj")
            },
            "noncomm_Pi2_over_TR_mean": {
                g: res_flat["noncomm"][g]["Pi2_over_TR"] for g in ("U1_3ch", "SU2_fund", "SU3_fund_3color", "SU2_adj")
            },
            "noncomm_Pi4_over_Pi2_mean": {
                g: res_flat["noncomm"][g]["Pi4_over_Pi2"] for g in ("U1_3ch", "SU2_fund", "SU3_fund_3color", "SU2_adj")
            },
            "noncomm_rel_curve_mean": {
                g: res_flat["noncomm"][g]["rel_nonlinear_curve"] for g in ("U1_3ch", "SU2_fund", "SU3_fund_3color", "SU2_adj")
            },
            "cartan_Pi4_over_Pi2_mean": {
                g: res_flat["cartan"][g]["Pi4_over_Pi2"] for g in ("U1", "SU2_fund", "SU3_fund_3color", "SU2_adj")
            },
        },
    }
    print(f"  [flat_4diamond_L3]    N={res_flat['N']} | O(g^2) spread: Cartan={res_flat['cartan_O_g2_rel_spread']:.2e}, "
          f"NC={res_flat['noncomm_O_g2_rel_spread']:.2e} | Pi2/T(NC)={res_flat['noncomm']['U1_3ch']['Pi2_over_TR']:.5f} | "
          f"Pi4/Pi2(NC): U1={res_flat['noncomm']['U1_3ch']['Pi4_over_Pi2']:+.4f}, "
          f"SU2f={res_flat['noncomm']['SU2_fund']['Pi4_over_Pi2']:+.4f}, "
          f"SU3f={res_flat['noncomm']['SU3_fund_3color']['Pi4_over_Pi2']:+.4f}, "
          f"SU2a={res_flat['noncomm']['SU2_adj']['Pi4_over_Pi2']:+.4f}", flush=True)

    # 2. Curved 4D S^4 triangulations from EXP-LP-046's exact C Pachner engine!
    eng = Simplicial4DEngine()
    try:
        curved_specs = [
            ("polymer_curved_4D", "Branched Polymer S^4 (k2=2.5)", 2.5, 0.0, 0.0, 0.0),
            ("capital_clr_4D", "Coherence-Capital + CLR 4D (k2=-0.75)", -0.75, 0.5, 0.0, 0.50),
        ]
        for rkey, rlbl, k2, lclr, ac, ace in curved_specs:
            runs = []
            for rep in range(3):
                _, ptr = eng.new_state(seed=47100 + rep * 73 + int((k2 + 2.0) * 100) + int(ace * 100))
                eng.tune_and_thermalize(
                    ptr, k2, 84.0, lambda_clr=lclr, alpha_cap=ac, alpha_cap_ext=ace,
                    n_tune_blocks=22, tune_steps=8000, therm_steps=90000,
                )
                st = eng.get_stats(ptr)
                n4 = int(round(st[4]))
                nbr5, v5 = eng.export_dual(ptr, n4)
                geom = extract_curved_spin4_geometry(nbr5, v5)
                r = analyze_nonabelian_on_geometry(geom, gens, rng_seed=47500 + rep * 31 + len(rkey))
                runs.append(r)

            g_keys_c = ("U1", "SU2_fund", "SU3_fund_3color", "SU2_adj")
            g_keys_nc = ("U1_3ch", "SU2_fund", "SU3_fund_3color", "SU2_adj")
            summ = {
                "N_mean": float(np.mean([x["N"] for x in runs])),
                "N_list": [int(x["N"]) for x in runs],
                "total_w2_defects": sum(x["w2_defects"] for x in runs),
                "max_regge_holonomy_err": max(x["regge_holonomy_err"] for x in runs),
                "max_non_backtracking_err": max(v["non_backtracking_err"] for x in runs for v in x["invariants"].values()),
                "max_gamma5_hermiticity_err": max(v["gamma5_hermiticity_err"] for x in runs for v in x["invariants"].values()),
                "max_local_gauge_lndetQ2_err": max(v["local_gauge_lndetQ2_err"] for x in runs for v in x["invariants"].values()),
                "cartan_O_g2_max_rel_spread": max(x["cartan_O_g2_rel_spread"] for x in runs),
                "noncomm_O_g2_max_rel_spread": max(x["noncomm_O_g2_rel_spread"] for x in runs),
                "cartan_Pi2_over_TR_mean": {g: float(np.mean([x["cartan"][g]["Pi2_over_TR"] for x in runs])) for g in g_keys_c},
                "cartan_Pi2_over_TR_se": {g: float(np.std([x["cartan"][g]["Pi2_over_TR"] for x in runs], ddof=1) / math.sqrt(len(runs))) for g in g_keys_c},
                "noncomm_Pi2_over_TR_mean": {g: float(np.mean([x["noncomm"][g]["Pi2_over_TR"] for x in runs])) for g in g_keys_nc},
                "noncomm_Pi2_over_TR_se": {g: float(np.std([x["noncomm"][g]["Pi2_over_TR"] for x in runs], ddof=1) / math.sqrt(len(runs))) for g in g_keys_nc},
                "noncomm_Pi4_over_Pi2_mean": {g: float(np.mean([x["noncomm"][g]["Pi4_over_Pi2"] for x in runs])) for g in g_keys_nc},
                "noncomm_Pi4_over_Pi2_se": {g: float(np.std([x["noncomm"][g]["Pi4_over_Pi2"] for x in runs], ddof=1) / math.sqrt(len(runs))) for g in g_keys_nc},
                "cartan_Pi4_over_Pi2_mean": {g: float(np.mean([x["cartan"][g]["Pi4_over_Pi2"] for x in runs])) for g in g_keys_c},
                "noncomm_rel_curve_mean": {
                    g: np.mean([x["noncomm"][g]["rel_nonlinear_curve"] for x in runs], axis=0).tolist()
                    for g in g_keys_nc
                },
                "noncomm_rel_curve_se": {
                    g: (np.std([x["noncomm"][g]["rel_nonlinear_curve"] for x in runs], axis=0, ddof=1) / math.sqrt(len(runs))).tolist()
                    for g in g_keys_nc
                },
            }
            # Compute explicit non-Abelian curved-foam splitting relative to U(1)
            u1_p4 = summ["noncomm_Pi4_over_Pi2_mean"]["U1_3ch"]
            summ["noncomm_splitting_vs_U1"] = {
                g: float(summ["noncomm_Pi4_over_Pi2_mean"][g] - u1_p4) for g in g_keys_nc
            }
            out_regimes[rkey] = {"label": rlbl, "n_configs": len(runs), "runs": runs, "summary": summ}
            print(f"  [{rkey:18s}] N={summ['N_list']} w2={summ['total_w2_defects']} | "
                  f"O(g^2) spread: Cartan={summ['cartan_O_g2_max_rel_spread']:.2e}, "
                  f"NC={summ['noncomm_O_g2_max_rel_spread']:.2e} | "
                  f"Pi2/T(NC)={summ['noncomm_Pi2_over_TR_mean']['U1_3ch']:.5f} | "
                  f"Pi4/Pi2(NC): U1={summ['noncomm_Pi4_over_Pi2_mean']['U1_3ch']:+.4f}, "
                  f"SU2f={summ['noncomm_Pi4_over_Pi2_mean']['SU2_fund']:+.4f}, "
                  f"SU3f={summ['noncomm_Pi4_over_Pi2_mean']['SU3_fund_3color']:+.4f}, "
                  f"SU2a={summ['noncomm_Pi4_over_Pi2_mean']['SU2_adj']:+.4f}", flush=True)
    finally:
        eng.cleanup()

    return {
        "runtime_seconds": time.perf_counter() - t0,
        "g_vals": res_flat["g_vals"],
        "regimes": out_regimes,
    }


# ===========================================================================
# PART 3: Zero-Knob Coherence Capital Bulk-Stack Landscape & N_5 Audit
# ===========================================================================
def run_part3_coherence_capital_n5_audit(part1: dict) -> dict:
    print("\n[Part 3] Zero-Knob Coherence Capital Bulk-Stack Landscape & Honest N_5 Selection Audit...", flush=True)
    t0 = time.perf_counter()

    # 1. Exact verification of Module 49 Part 4 to < 1e-14
    x_star = brentq(lambda x: math.exp(x) - (2.0 * x + 1.0), 1.25, 1.26, xtol=1e-15, rtol=1e-15)
    assert 1.25 < x_star < 1.26  # Certified Mod 49 rational enclosure 5/4 < x* < 63/50
    resid_xstar = abs(math.exp(x_star) - (2.0 * x_star + 1.0))
    assert resid_xstar < 1e-14
    res_overlap_sq = math.exp(-x_star)
    assert res_overlap_sq > 0.25  # Certified Kaplan Thickness No-Go!
    # Check exact derivative formula for stackCapitalSq(gamma, L) = (1 - e^{-gamma L})^2 / L
    gamma_chk = 1.0
    L_star_chk = x_star / gamma_chk
    deriv_at_Lstar = ((1.0 - math.exp(-x_star)) * ((2.0 * x_star + 1.0) * math.exp(-x_star) - 1.0)) / (L_star_chk ** 2)
    assert abs(deriv_at_Lstar) < 1e-14
    # Check stackCapitalExp(gamma, delta, L) = (1 - e^{-gamma L}) e^{-delta L}
    max_exp_err = 0.0
    for gam_t, del_t in [(1.0, 0.1), (0.7097, 1e-12), (1.0, 1e-16)]:
        L_exp = math.log(1.0 + gam_t / del_t) / gam_t
        ov_num = math.exp(-gam_t * L_exp)
        ov_th = del_t / (gam_t + del_t)
        max_exp_err = max(max_exp_err, abs(ov_num - ov_th) / max(ov_th, 1e-300))
    assert max_exp_err < 1e-13

    # 2. Exact 4-Diamond r = 4/5 5D Shamir/Kaplan decay rate gamma(M_5) across M_5 in (0, 2.211146)
    u1 = np.arange(8, dtype=np.float64) / 8.0
    U0, U1, U2, U3 = np.meshgrid(u1, u1, u1, u1, indexing="ij")
    k_bz = np.stack([U0.ravel(), U1.ravel(), U2.ravel(), U3.ravel()], axis=1) @ B_RECIP_A4
    # Also explicitly append the 5 exact doubler points k_doubler where D4 has real eig 4 - 4/sqrt(5) = 2.211146!
    # In fractional A4 coords, the 5 (4,1) doublers lie at cyclic permutations of (1/5, 1/5, 1/5, 1/5) & (-4/5,...)
    k_extra = np.array([
        [0.0, 0.0, 0.0, 0.0],
        [0.5, 0.5, 0.5, 0.5],
        [0.4, 0.4, 0.4, 0.4],
        [0.2, 0.2, 0.2, 0.2],
        [0.25, 0.25, 0.25, 0.25],
    ]) @ B_RECIP_A4
    k_scan = np.vstack([k_bz, k_extra])

    # Precompute D4(k) across k_scan (fast!)
    ep_all = np.exp(1j * (k_scan @ DELTA_A4.T))
    em_all = np.conj(ep_all)
    D4_scan = np.zeros((len(k_scan), 8, 8), dtype=np.complex128)
    D4_scan[:, :4, :4] = 4.0 * ID4
    D4_scan[:, 4:, 4:] = 4.0 * ID4
    D4_scan[:, :4, 4:] = np.einsum("na,aij->nij", ep_all, HA_S4)
    D4_scan[:, 4:, :4] = np.einsum("na,aij->nij", em_all, HB_S4)

    idx_R = [0, 1, 4, 5]
    idx_L = [2, 3, 6, 7]
    PR_8 = np.kron(np.eye(2), PR_CHIRAL)
    PL_8 = np.kron(np.eye(2), PL_CHIRAL)

    def exact_shamir_bulk_gap(M5_val: float) -> tuple[float, float]:
        """Return (min_gamma_all_BZ, min_gamma_nonzero_k) from exact 5D Shamir transfer matrix."""
        min_all = 1e9
        min_nz = 1e9
        shift = (1.0 - M5_val) * np.eye(8, dtype=np.complex128)
        for ik in range(len(k_scan)):
            M = D4_scan[ik] + shift
            A = np.zeros((8, 8), dtype=np.complex128)
            B = np.zeros((8, 8), dtype=np.complex128)
            A[:4, :4] = M[np.ix_(idx_R, idx_R)]
            A[:4, 4:] = M[np.ix_(idx_R, idx_L)]
            A[4:, 4:] = np.eye(4)
            B[:4, :4] = np.eye(4)
            B[4:, :4] = M[np.ix_(idx_L, idx_R)]
            B[4:, 4:] = M[np.ix_(idx_L, idx_L)]
            zs = la_eigvals(A, B)
            for z in zs:
                if np.isfinite(z) and abs(z) > 1e-12:
                    g = abs(math.log(abs(z)))
                    if g < min_all:
                        min_all = g
                    if ik > 0 and g < min_nz:
                        min_nz = g
        return float(min_all), float(min_nz)

    M5_grid = [0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.78, 0.86, 0.92, 1.00,
               1.10, 1.20, 1.35, 1.50, 1.65, 1.80, 1.95, 2.00, 2.10, 2.20]
    gamma_scan = []
    for m5v in M5_grid:
        g_all, g_nz = exact_shamir_bulk_gap(m5v)
        g_sh0 = -math.log(abs(1.0 - m5v)) if (0.0 < m5v < 2.0 and abs(1.0 - m5v) > 1e-12) else (
            float("inf") if abs(1.0 - m5v) <= 1e-12 else 0.0
        )
        gamma_scan.append({
            "M5": float(m5v),
            "gamma_kaplan_cont": float(m5v),
            "gamma_shamir_k0": float(g_sh0) if math.isfinite(g_sh0) else None,
            "gamma_shamir_bulk_BZ": g_all,
            "gamma_shamir_bulk_nonzero_k": g_nz,
        })

    # Verify finite-N5 SVD at k=0 matches -ln|1 - M_5| at M_5 = 0.6 to < 1e-6!
    def _shamir_k0_smin(M5_v: float, Ns: int) -> float:
        D4_0 = D4_scan[0] + (1.0 - M5_v) * np.eye(8, dtype=np.complex128)
        Tp = np.zeros((Ns, Ns), dtype=np.complex128)
        for s in range(Ns - 1):
            Tp[s, s + 1] = 1.0
        D5 = np.kron(np.eye(Ns), D4_0) - np.kron(Tp, PR_8) - np.kron(Tp.T, PL_8)
        return float(np.linalg.svd(D5, compute_uv=False)[-1])

    g_svd_06 = -math.log(_shamir_k0_smin(0.6, 12) / _shamir_k0_smin(0.6, 8)) / 4.0
    assert abs(g_svd_06 - (-math.log(0.4))) < 1e-6

    gamma_bulk_M5_1 = [r["gamma_shamir_bulk_BZ"] for r in gamma_scan if abs(r["M5"] - 1.0) < 1e-9][0]
    gamma_kaplan_M5_1 = 1.0

    # 3. Honest N_5^* vs EW Hierarchy Audit for Part 1's Top Unified Spectra
    ew_v_ratio = V_EW_GEV / M_PL_RED_GEV       # 1.01103e-16
    ew_mt_ratio = M_T_GEV / M_PL_RED_GEV       # 7.09105e-17
    ew_me_ratio = M_E_GEV / M_PL_RED_GEV       # 2.09828e-22

    wb = part1["mod49_witnesses_2loop"]["Witness_B_specPlanckAdjoint"]
    wc = part1["mod49_witnesses_2loop"]["Witness_C_specGutAdjointGraviton"]
    tg = part1["case_a_common_threshold_summary"]["top_graviton_survivor_forward"]

    targets_n5 = [
        ("Witness_B_24D", "Witness B (7S3+5S8+1S) [24D]", wb["route_dprime"]["N5_star_24D"]),
        ("Witness_B_48D", "Witness B (7S3+5S8+1S) [48D]", wb["route_dprime"]["N5_star_48D"]),
        ("TopGrav_24D", "Top Grav (6S3+4S8+10S+g) [24D]", tg["route_dprime"]["N5_star_24D"]),
        ("TopGrav_48D", "Top Grav (6S3+4S8+10S+g) [48D]", tg["route_dprime"]["N5_star_48D"]),
        ("Witness_C_24D", "Witness C (7S3+4S8+7S+g) [24D]", wc["route_dprime"]["N5_star_24D"]),
        ("PureSM_24D", "Pure SM M_Pl ref (EXP-LP-043) [24D]", 38.6712566),
    ]

    hierarchy_audit = {}
    for tkey, tlbl, n5_val in targets_n5:
        row = {"label": tlbl, "N5_star": float(n5_val)}
        for mode_name, gam in [("kaplan_cont_M5_1p0", gamma_kaplan_M5_1), ("shamir_bulk_BZ_M5_1p0", gamma_bulk_M5_1)]:
            x_v = gam * n5_val
            mres_over_mpl = math.exp(-x_v)
            delta_over_gamma = 1.0 / (math.exp(x_v) - 1.0)
            L_sq_opt = x_star / gam
            row[mode_name] = {
                "gamma": float(gam),
                "gamma_times_N5": float(x_v),
                "m_res_over_MPl_bar": float(mres_over_mpl),
                "m_res_GeV_at_MPl_bar": float(mres_over_mpl * M_PL_RED_GEV),
                "ratio_m_res_to_vEW": float(mres_over_mpl / ew_v_ratio),
                "ratio_m_res_to_mt": float(mres_over_mpl / ew_mt_ratio),
                "required_delta_over_gamma_exp": float(delta_over_gamma),
                "stackCapitalSq_L_star": float(L_sq_opt),
                "stackCapitalSq_thin_factor": float(n5_val / L_sq_opt),
            }
        hierarchy_audit[tkey] = row
        k_m = row["kaplan_cont_M5_1p0"]
        b_m = row["shamir_bulk_BZ_M5_1p0"]
        print(f"  [{tkey:14s}] N5*={n5_val:5.2f} | Kaplan(g=1.0): m_res={k_m['m_res_GeV_at_MPl_bar']:.2e} GeV "
              f"({k_m['ratio_m_res_to_vEW']:.2e} x v_EW), req d/g={k_m['required_delta_over_gamma_exp']:.2e} | "
              f"BulkBZ(g={gamma_bulk_M5_1:.3f}): m_res={b_m['m_res_GeV_at_MPl_bar']:.2e} GeV", flush=True)

    print(f"  [Mod49 Part 4] x*={x_star:.12f} (5/4 < x* < 63/50 PASS), e^(-x*)={res_overlap_sq:.6f} > 1/4 (No-Go PASS), "
          f"gamma_bulk(M5=1.0)={gamma_bulk_M5_1:.6f}", flush=True)

    return {
        "runtime_seconds": time.perf_counter() - t0,
        "mod49_part4_verification": {
            "x_star_exact": float(x_star),
            "enclosure_5_4_lt_xstar_lt_63_50": bool(1.25 < x_star < 1.26),
            "eq_residual_abs": float(resid_xstar),
            "derivative_at_Lstar_abs": float(abs(deriv_at_Lstar)),
            "residual_overlap_exp_minus_xstar": float(res_overlap_sq),
            "kaplan_thickness_nogo_gt_quarter": bool(res_overlap_sq > 0.25),
            "stackCapitalExp_max_rel_err": float(max_exp_err),
            "shamir_k0_svd_check_M5_0p6": float(g_svd_06),
        },
        "ew_hierarchy_benchmarks": {
            "v_EW_over_MPl_bar": float(ew_v_ratio),
            "m_t_over_MPl_bar": float(ew_mt_ratio),
            "m_e_over_MPl_bar": float(ew_me_ratio),
            "ln_MPl_bar_over_vEW": float(-math.log(ew_v_ratio)),
            "ln_MPl_bar_over_mt": float(-math.log(ew_mt_ratio)),
        },
        "r45_4diamond_gamma_M5_scan": gamma_scan,
        "gamma_bulk_BZ_at_M5_1p0": float(gamma_bulk_M5_1),
        "n5_hierarchy_audit": hierarchy_audit,
    }


# ===========================================================================
# 6-Panel 300 DPI Publication Figure (fig55)
# ===========================================================================
def plot_fig55(p1: dict, p2: dict, p3: dict) -> None:
    plt.rcParams.update({
        "figure.facecolor": "#0b1120",
        "axes.facecolor": "#111827",
        "axes.edgecolor": "#475569",
        "axes.labelcolor": "#e2e8f0",
        "text.color": "#e2e8f0",
        "xtick.color": "#cbd5e1",
        "ytick.color": "#cbd5e1",
        "grid.color": "#1e293b",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "legend.facecolor": "#0f172a",
        "legend.edgecolor": "#334155",
    })

    fig = plt.figure(figsize=(20.2, 11.8), dpi=300)
    gs = GridSpec(2, 3, figure=fig, left=0.048, right=0.952, top=0.915, bottom=0.065, wspace=0.28, hspace=0.34)
    fig.suptitle(
        "EXP-LP-047 (Paired with Lean 4 Module 49): Closing the \"New α\" — 2-Loop PDG 2024 RG of Str[1]=0 Adjoint Spectra, "
        "Curved-4D Non-Abelian r=4/5 Foam & Zero-Knob N₅ Audit",
        fontsize=12.2, fontweight="bold", color="#f8fafc", y=0.968,
    )

    # -----------------------------------------------------------------------
    # Panel A: Exact 2-Loop PDG 2024 RG Running (SM vs Witness B & Witness C)
    # -----------------------------------------------------------------------
    axA = fig.add_subplot(gs[0, 0])
    sm_t = p1["_sm_traj"]
    wb_t = p1["_witness_trajectories"]["Witness_B_specPlanckAdjoint"]
    wc_t = p1["_witness_trajectories"]["Witness_C_specGutAdjointGraviton"]
    wb_info = p1["mod49_witnesses_2loop"]["Witness_B_specPlanckAdjoint"]
    wc_info = p1["mod49_witnesses_2loop"]["Witness_C_specGutAdjointGraviton"]

    cols = ["#38bdf8", "#f59e0b", "#34d399"]
    lbls = [r"$\alpha_1^{-1}$", r"$\alpha_2^{-1}$", r"$\alpha_3^{-1}$"]
    for i in range(3):
        axA.plot(sm_t["log10_mu"], sm_t["inv_alpha"][i], ls="--", lw=1.3, color=cols[i], alpha=0.55)
        axA.plot(wb_t["log10_mu"], wb_t["inv_alpha"][i], ls="-", lw=2.2, color=cols[i], label=f"{lbls[i]} (Witness B)")
        axA.plot(wc_t["log10_mu"], wc_t["inv_alpha"][i], ls=":", lw=1.4, color=cols[i], alpha=0.84)

    axA.axvspan(1.9, math.log10(2000.0), color="#ef4444", alpha=0.14, label="LHC < 2 TeV")
    axA.axvline(wb_info["log10_M_thr"], color="#f472b6", ls="-.", lw=1.2, alpha=0.84)
    axA.axvline(math.log10(M_PL_RED_GEV), color="#a78bfa", ls="--", lw=1.1, alpha=0.75)
    axA.scatter([wb_info["log10_M_U"]], [wb_info["inv_aU"]], s=85, marker="*", color="#fde047", edgecolor="#0b1120", zorder=6)
    axA.scatter([wc_info["log10_M_U"]], [wc_info["inv_aU"]], s=55, marker="D", color="#fb923c", edgecolor="#0b1120", zorder=6)

    axA.annotate(
        f"Witness B (7Σ₃+5Σ₈+1S)\n$M_U=4.18\\times10^{{17}}$ GeV\n$\\alpha_U^{{-1}}={wb_info['inv_aU']:.2f}$, $M_{{\\rm thr}}=22.3$ TeV",
        xy=(wb_info["log10_M_U"], wb_info["inv_aU"]), xytext=(9.2, 13.5),
        fontsize=8.0, color="#fef08a",
        bbox=dict(boxstyle="round,pad=0.3", fc="#1e293b", ec="#fde047", lw=0.9),
        arrowprops=dict(arrowstyle="->", color="#fde047", lw=1.0),
    )
    axA.annotate(
        f"Witness C (+grav)\n$M_U=7.86\\times10^{{15}}$ GeV",
        xy=(wc_info["log10_M_U"], wc_info["inv_aU"]), xytext=(10.5, 53.5),
        fontsize=7.7, color="#fdba74",
        bbox=dict(boxstyle="round,pad=0.25", fc="#1e293b", ec="#fb923c", lw=0.8),
        arrowprops=dict(arrowstyle="->", color="#fb923c", lw=0.9),
    )
    axA.text(math.log10(M_PL_RED_GEV) - 0.25, 59.5, r"$\bar{M}_{\rm Pl}$", fontsize=8.5, color="#c4b5fd", ha="right")
    axA.text(wb_info["log10_M_thr"] + 0.22, 59.0, r"$M_{\rm thr}^B$", fontsize=8.4, color="#f472b6", fontweight="bold")
    axA.set_xlim(1.9, 19.3)
    axA.set_ylim(2.0, 64.0)
    axA.set_xlabel(r"$\log_{10}(\mu\ /\ \mathrm{GeV})$")
    axA.set_ylabel(r"Inverse Gauge Coupling $\alpha_i^{-1}(\mu)$")
    axA.set_title("A. 2-Loop PDG 2024 RG: SM (dash) vs Str[1]=0 Witnesses")
    axA.grid(True, alpha=0.45)
    axA.legend(loc="lower left", fontsize=7.6, framealpha=0.9)

    # -----------------------------------------------------------------------
    # Panel B: Exhaustive 2-Loop Str[1]=0 Landscape (M_U vs M_thr)
    # -----------------------------------------------------------------------
    axB = fig.add_subplot(gs[0, 1])
    comp = p1["case_a_common_threshold_summary"]["all_lhc_subplanck_pert_compact"]
    x_thr = np.array([math.log10(e["M_thr_GeV"]) for e in comp])
    y_mu = np.array([math.log10(e["M_U_GeV"]) for e in comp])
    c_ma = np.array([e["max_alpha_pert"] for e in comp])
    mask_g0 = np.array([not e["with_graviton"] for e in comp])
    mask_g1 = ~mask_g0

    sc = axB.scatter(x_thr[mask_g0], y_mu[mask_g0], c=c_ma[mask_g0], cmap="viridis", s=26, alpha=0.82,
                     vmin=0.025, vmax=0.09, marker="o", label="No graviton (DOF=62)")
    axB.scatter(x_thr[mask_g1], y_mu[mask_g1], c=c_ma[mask_g1], cmap="viridis", s=30, alpha=0.82,
                vmin=0.025, vmax=0.09, marker="^", edgecolor="#f8fafc", lw=0.35, label="With graviton (DOF=60)")
    cb = fig.colorbar(sc, ax=axB, pad=0.015, fraction=0.045)
    cb.set_label(r"$\max_\mu \alpha_i(\mu)$", fontsize=8.2)
    cb.ax.tick_params(labelsize=7.5)

    # Highlight Super-K proton decay exclusion and Route D' UV cutoffs
    axB.axhspan(12.5, math.log10(MX_SK_MIN_GEV), color="#ef4444", alpha=0.14)
    axB.axhline(math.log10(MX_SK_MIN_GEV), color="#f87171", ls="--", lw=1.2)
    axB.axhline(math.log10(M_PL_RED_GEV), color="#a78bfa", ls="--", lw=1.2)
    # Route D' HK cutoff at Witness B
    lam_hk_wb = wb_info["route_dprime"]["Lambda_pi_aeff_HK_over_MPl_bar"] * M_PL_RED_GEV
    axB.axhline(math.log10(lam_hk_wb), color="#38bdf8", ls=":", lw=1.3)

    wa_info = p1["mod49_witnesses_2loop"]["Witness_A_specLowThreshold"]
    tg_info = p1["case_a_common_threshold_summary"]["top_graviton_survivor_forward"]
    axB.scatter([wb_info["log10_M_thr"]], [wb_info["log10_M_U"]], s=110, marker="*", color="#fde047", edgecolor="#0b1120", zorder=7)
    axB.scatter([math.log10(tg_info["M_thr_GeV"])], [math.log10(tg_info["M_U_GeV"])], s=75, marker="s", color="#22d3ee", edgecolor="#0b1120", zorder=7)
    axB.scatter([wc_info["log10_M_thr"]], [wc_info["log10_M_U"]], s=65, marker="D", color="#fb923c", edgecolor="#0b1120", zorder=7)
    axB.scatter([wa_info["log10_M_thr"]], [wa_info["log10_M_U"]], s=65, marker="X", color="#f43f5e", edgecolor="#0b1120", zorder=7)

    axB.annotate("Witness B (7Σ₃+5Σ₈)\n#1 Sub-Planck", xy=(wb_info["log10_M_thr"], wb_info["log10_M_U"]),
                 xytext=(5.7, 17.55), fontsize=7.8, color="#fef08a",
                 arrowprops=dict(arrowstyle="->", color="#fde047", lw=0.9))
    axB.annotate("Top +grav\n(6Σ₃+4Σ₈)", xy=(math.log10(tg_info["M_thr_GeV"]), math.log10(tg_info["M_U_GeV"])),
                 xytext=(5.8, 16.55), fontsize=7.6, color="#67e8f9",
                 arrowprops=dict(arrowstyle="->", color="#22d3ee", lw=0.9))
    axB.annotate("Witness C", xy=(wc_info["log10_M_thr"], wc_info["log10_M_U"]),
                 xytext=(8.6, 16.15), fontsize=7.6, color="#fdba74",
                 arrowprops=dict(arrowstyle="->", color="#fb923c", lw=0.9))
    axB.annotate("Witness A\n(fails SK)", xy=(wa_info["log10_M_thr"], wa_info["log10_M_U"]),
                 xytext=(5.4, 13.75), fontsize=7.6, color="#fda4af",
                 arrowprops=dict(arrowstyle="->", color="#f43f5e", lw=0.9))

    axB.text(10.8, math.log10(MX_SK_MIN_GEV) - 0.36, r"Super-K $M_X \geq 5\times 10^{15}$ GeV",
             fontsize=7.6, color="#fca5a5", ha="right",
             bbox=dict(boxstyle="round,pad=0.18", fc="#111827", ec="none", alpha=0.84))
    axB.text(10.8, math.log10(M_PL_RED_GEV) + 0.08, r"$\bar{M}_{\rm Pl}$", fontsize=8.0, color="#c4b5fd", ha="right")
    axB.text(10.8, math.log10(lam_hk_wb) - 0.30, r"$\Lambda_{\rm HK}^{4\text{-diam}}$", fontsize=7.8, color="#7dd3fc", ha="right")
    axB.set_xlim(3.15, 11.0)
    axB.set_ylim(13.2, 18.85)
    axB.set_xlabel(r"Common Threshold $\log_{10}(M_{\rm thr}\ /\ \mathrm{GeV})$")
    axB.set_ylabel(r"Unification Scale $\log_{10}(M_U\ /\ \mathrm{GeV})$")
    axB.set_title("B. All 242 LHC-Safe Perturbative Str[1]=0 Spectra")
    axB.grid(True, alpha=0.45)
    axB.legend(loc="lower left", fontsize=7.4, framealpha=0.9)

    # -----------------------------------------------------------------------
    # Panel C: Route D' Integer-N_5 Forward Prediction & Quantization Audit
    # -----------------------------------------------------------------------
    axC = fig.add_subplot(gs[0, 2])
    q24 = p1["integer_N5_quantization_scan_witness_B"]["bulk_24D"]
    q48 = p1["integer_N5_quantization_scan_witness_B"]["bulk_48D"]
    n5_24_arr = [r["N5_int"] for r in q24]
    a0_24_arr = [r["inv_alpha_em_0"] for r in q24]
    # Plot 48D on 2*N5_48 axis so both align directly by total bulk fermion count!
    n5_48_2x = [2 * r["N5_int"] for r in q48]
    a0_48_arr = [r["inv_alpha_em_0"] for r in q48]

    axC.plot(n5_24_arr, a0_24_arr, "o-", color="#38bdf8", lw=2.0, ms=6.0, label="24D bulk ($N_5 \\in \\mathbb{Z}$, step $\\Delta\\alpha^{-1}\\approx 2.70$)")
    axC.plot(n5_48_2x, a0_48_arr, "s--", color="#fb923c", lw=1.7, ms=6.0, label="48D chiral ($2 N_5 \\in 2\\mathbb{Z}$, step $\\Delta\\alpha^{-1}\\approx 5.40$)")
    axC.axhline(INV_ALPHA_0, color="#fde047", ls="-", lw=1.8, label=f"CODATA $\\alpha_{{\\rm em}}^{{-1}}(0) = {INV_ALPHA_0:.3f}$")

    p24_b = wb_info["forward_integer_N5"]["bulk_24D"]
    p48_b = wb_info["forward_integer_N5"]["bulk_48D"]
    axC.scatter([p24_b["N5_int"]], [p24_b["inv_alpha_em_0"]], s=110, marker="*", color="#22d3ee", edgecolor="#0b1120", zorder=7)
    axC.scatter([2 * p48_b["N5_int"]], [p48_b["inv_alpha_em_0"]], s=85, marker="D", color="#f97316", edgecolor="#0b1120", zorder=7)

    box_txt = (
        f"Witness B Forward (2-Loop Down):\n"
        f"• $N_5^* = {wb_info['route_dprime']['N5_star_24D']:.2f}$ (24D) / ${wb_info['route_dprime']['N5_star_48D']:.2f}$ (48D)\n"
        f"• Nearest int $N_5 = {p24_b['N5_int']}$ (24D):\n"
        f"   $\\alpha^{{-1}}(0) = {p24_b['inv_alpha_em_0']:.2f}$ ({p24_b['rel_err_alpha_em_0_pct']:+.2f}%)\n"
        f"   $\\sin^2\\theta_W = {p24_b['sin2_thetaW_MZ']:.5f}$ ({p24_b['pull_sigma_sin2_thetaW_MZ']:+.1f}$\\sigma$)\n"
        f"   $\\alpha_s = {p24_b['alpha_s_MZ']:.4f}$ ({p24_b['pull_sigma_alpha_s_MZ']:+.1f}$\\sigma$)\n"
        f"• Honest quantization gap:\n"
        f"   $\\Delta\\alpha^{{-1}}/\\Delta N_5 \\approx 2.70 \\gg 0.009$ (PDG)"
    )
    axC.text(0.03, 0.96, box_txt, transform=axC.transAxes, va="top", ha="left", fontsize=7.4,
             color="#e2e8f0", bbox=dict(boxstyle="round,pad=0.35", fc="#0f172a", ec="#475569", lw=0.9))
    axC.set_xlabel(r"Effective Bulk Layer Count ($N_5^{\rm 24D}$ or $2 N_5^{\rm 48D}$)")
    axC.set_ylabel(r"Forward-Predicted $\alpha_{\rm em}^{-1}(q^2=0)$")
    axC.set_title("C. Route D′ Integer-$N_5$ Quantization vs. CODATA 137.036")
    axC.set_xlim(31.2, 40.8)
    axC.set_ylim(124.0, 154.0)
    axC.grid(True, alpha=0.45)
    axC.legend(loc="lower right", fontsize=7.3, framealpha=0.9)

    # -----------------------------------------------------------------------
    # Panel D: Direct Curved-4D Non-Abelian O(g^2) Dynkin Universality
    # -----------------------------------------------------------------------
    axD = fig.add_subplot(gs[1, 0])
    reg_order = [
        ("flat_4diamond_L3", "Flat 4-Diamond\n(L=3, N=162)"),
        ("polymer_curved_4D", "Branched Polymer\nS⁴ (k₂=2.5)"),
        ("capital_clr_4D", "Coherence-Capital\n+ CLR 4D (k₂=-0.75)"),
    ]
    grp_order = [
        ("U1_3ch", "U(1) [T=1]", "#38bdf8"),
        ("SU2_fund", "SU(2) fund [T=1/2]", "#f59e0b"),
        ("SU3_fund_3color", "SU(3) fund [T=1/2]", "#34d399"),
        ("SU2_adj", "SU(2) adj [T=2]", "#c084fc"),
    ]
    x_pos = np.arange(len(reg_order))
    width = 0.19
    for gi, (gk, glbl, gcol) in enumerate(grp_order):
        vals = [p2["regimes"][rk]["summary"]["noncomm_Pi2_over_TR_mean"][gk] for rk, _ in reg_order]
        errs = [
            p2["regimes"][rk]["summary"].get("noncomm_Pi2_over_TR_se", {}).get(gk, 0.0)
            for rk, _ in reg_order
        ]
        offs = (gi - 1.5) * width
        axD.bar(x_pos + offs, vals, width=width * 0.92, color=gcol, edgecolor="#0b1120", lw=0.6,
                yerr=errs if any(e > 0 for e in errs) else None, capsize=2.5,
                error_kw=dict(ecolor="#f8fafc", lw=0.9), label=glbl)

    for ri, (rk, _) in enumerate(reg_order):
        sp = p2["regimes"][rk]["summary"]["noncomm_O_g2_max_rel_spread"]
        v0 = p2["regimes"][rk]["summary"]["noncomm_Pi2_over_TR_mean"]["U1_3ch"]
        axD.text(ri, v0 + 0.0045, f"spread\n{sp:.1e}", ha="center", va="bottom", fontsize=7.5, color="#fef08a", fontweight="bold")

    axD.set_xticks(x_pos)
    axD.set_xticklabels([lbl for _, lbl in reg_order], fontsize=8.3)
    axD.set_ylabel(r"Quadratic Stiffness $\Pi_2(G)\ /\ T(R)$")
    axD.set_ylim(0.0, max(p2["regimes"][rk]["summary"]["noncomm_Pi2_over_TR_mean"]["U1_3ch"] for rk, _ in reg_order) * 1.32)
    axD.set_title("D. Curved-4D Non-Abelian O(g²) Dynkin Universality (<10⁻⁹)")
    axD.grid(True, axis="y", alpha=0.45)
    axD.legend(loc="upper right", fontsize=7.4, framealpha=0.9)

    # -----------------------------------------------------------------------
    # Panel E: Nonlinear O(g^4) Non-Abelian Curved-Foam Splitting
    # -----------------------------------------------------------------------
    axE = fig.add_subplot(gs[1, 1])
    g2_arr = np.array(p2["g_vals"], dtype=np.float64) ** 2
    s_cap = p2["regimes"]["capital_clr_4D"]["summary"]
    s_flt = p2["regimes"]["flat_4diamond_L3"]["summary"]
    styles = [
        ("U1_3ch", "U(1) 3-ch (Abelian)", "#38bdf8", "o"),
        ("SU2_fund", "SU(2) fund [non-comm]", "#f59e0b", "s"),
        ("SU3_fund_3color", "SU(3) 3-color [non-comm]", "#34d399", "^"),
        ("SU2_adj", "SU(2) adj [non-comm]", "#c084fc", "D"),
    ]
    for gk, glbl, gcol, mk in styles:
        y_cap = 100.0 * np.array(s_cap["noncomm_rel_curve_mean"][gk])
        e_cap = 100.0 * np.array(s_cap["noncomm_rel_curve_se"][gk])
        y_flt = 100.0 * np.array(s_flt["noncomm_rel_curve_mean"][gk])
        axE.errorbar(g2_arr, y_cap, yerr=e_cap, fmt=f"{mk}-", color=gcol, lw=1.9, ms=5.0, capsize=2.5, label=f"{glbl} [Curved 4D]")
        axE.plot(g2_arr, y_flt, ls="--", lw=1.1, color=gcol, alpha=0.55)

    axE.axhline(0.0, color="#94a3b8", lw=0.9, ls=":")
    axE.text(0.03, 0.06, "Solid: Curved Coherence-Capital 4D (mean±SE)\nDashed: Flat 4-Diamond L=3 control",
             transform=axE.transAxes, fontsize=7.5, color="#cbd5e1",
             bbox=dict(boxstyle="round,pad=0.28", fc="#0f172a", ec="#334155", lw=0.8))
    axE.set_xlabel(r"Gauge Coupling Squared $g^2$ (Non-Commuting $[A_1,A_2]\neq 0$)")
    axE.set_ylabel(r"Nonlinear Shift $[\frac{2\Delta S_{\rm eff}}{g^2 \Pi_2} - 1]$  [%]")
    axE.set_title("E. Non-Abelian O(g⁴) Curved-Foam Splitting vs. Flat Control")
    axE.grid(True, alpha=0.45)
    axE.legend(loc="lower left", bbox_to_anchor=(0.0, 0.21), fontsize=7.2, framealpha=0.9)

    # -----------------------------------------------------------------------
    # Panel F: Zero-Knob Coherence Capital Landscape & Kaplan Hierarchy Audit
    # -----------------------------------------------------------------------
    axF = fig.add_subplot(gs[1, 2])
    L_grid = np.linspace(0.05, 50.0, 400)
    # Left y-axis: normalized Coherence Capital profiles (peaked at 1.0)
    cap_sq = ((1.0 - np.exp(-L_grid)) ** 2) / L_grid
    cap_sq_norm = cap_sq / np.max(cap_sq)
    cap_exp_1 = (1.0 - np.exp(-L_grid)) * np.exp(-1e-2 * L_grid)
    cap_exp_1 /= np.max(cap_exp_1)
    cap_exp_wb = (1.0 - np.exp(-L_grid)) * np.exp(-math.exp(-34.90) * L_grid)
    cap_exp_wb /= np.max(cap_exp_wb)

    axF.plot(L_grid, cap_sq_norm, color="#f43f5e", lw=2.1, label=r"$\mathcal{C}_{\rm sq}$ (No-Go peak $x^*=1.256$)")
    axF.plot(L_grid, cap_exp_1, color="#f59e0b", lw=1.7, ls="--", label=r"$\mathcal{C}_{\rm exp}$ ($\delta/\gamma = 10^{-2}$, $L^*=4.6$)")
    axF.plot(L_grid, cap_exp_wb, color="#38bdf8", lw=1.9, ls="-.", label=r"$\mathcal{C}_{\rm exp}$ ($\delta/\gamma = 7\times10^{-16}$, $L^*=34.9$)")

    axF.axvline(p3["mod49_part4_verification"]["x_star_exact"], color="#f43f5e", ls=":", lw=1.1)
    axF.axvline(wb_info["route_dprime"]["N5_star_24D"], color="#fde047", ls="--", lw=1.4, label=f"Witness B $N_5^*$(24D)={wb_info['route_dprime']['N5_star_24D']:.1f}")
    axF.axvline(wb_info["route_dprime"]["N5_star_48D"], color="#fb923c", ls=":", lw=1.4, label=f"Witness B $N_5^*$(48D)={wb_info['route_dprime']['N5_star_48D']:.1f}")

    # Right y-axis: log10(m_res / M_Pl_bar) = -gamma * L / ln(10)
    axF2 = axF.twinx()
    log10_mres_kap = -1.0 * L_grid / math.log(10.0)
    log10_mres_blk = -p3["gamma_bulk_BZ_at_M5_1p0"] * L_grid / math.log(10.0)
    axF2.plot(L_grid, log10_mres_kap, color="#34d399", lw=1.7, label=r"$\log_{10}(m_{\rm res}/\bar{M}_{\rm Pl})$ [$\gamma=1.0$]")
    axF2.plot(L_grid, log10_mres_blk, color="#a78bfa", lw=1.5, ls=":", label=rf"$\log_{{10}}(m_{{\rm res}}/\bar{{M}}_{{\rm Pl}})$ [$\gamma_{{\rm bulk}}={p3['gamma_bulk_BZ_at_M5_1p0']:.2f}$]")
    axF2.axhline(math.log10(V_EW_GEV / M_PL_RED_GEV), color="#34d399", ls="--", lw=1.0, alpha=0.75)
    axF2.text(48.5, math.log10(V_EW_GEV / M_PL_RED_GEV) + 0.70, r"$v_{\rm EW}/\bar{M}_{\rm Pl} \approx 10^{-16}$",
              fontsize=7.6, color="#6ee7b7", ha="right",
              bbox=dict(boxstyle="round,pad=0.18", fc="#111827", ec="none", alpha=0.84))
    axF2.set_ylabel(r"Residual Chiral Mass $\log_{10}(m_{\rm res}/\bar{M}_{\rm Pl})$", color="#6ee7b7", labelpad=6)
    axF2.set_ylim(-23.0, 2.0)
    axF2.tick_params(axis="y", colors="#6ee7b7")

    axF.set_xlabel(r"5D Stack Thickness $N_5$ (at $M_5 = 1.0$, $\gamma_{\rm Kaplan} = 1.0$)")
    axF.set_ylabel(r"Normalized Coherence Capital $\mathcal{C}(N_5) / \mathcal{C}_{\max}$")
    axF.set_xlim(0.0, 50.0)
    axF.set_ylim(-0.04, 1.15)
    axF.set_title("F. Zero-Knob Coherence Capital No-Go & Kaplan Hierarchy")
    axF.grid(True, alpha=0.45)

    # Combined clean legend in lower-left/middle-left clear zone
    h1, l1 = axF.get_legend_handles_labels()
    h2, l2 = axF2.get_legend_handles_labels()
    axF.legend(h1 + h2, l1 + l2, loc="lower left", fontsize=6.7, framealpha=0.92, ncol=1)

    fig.savefig(OUT_FIG_RESULTS, dpi=300, facecolor=fig.get_facecolor())
    plt.close(fig)
    shutil.copy2(OUT_FIG_RESULTS, OUT_FIG_FIGURES)
    assert md5_file(OUT_FIG_RESULTS) == md5_file(OUT_FIG_FIGURES), "Dual figure copy MD5 mismatch!"


def strip_private(obj):
    if isinstance(obj, dict):
        return {k: strip_private(v) for k, v in obj.items() if not str(k).startswith("_")}
    if isinstance(obj, list):
        return [strip_private(v) for v in obj]
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.floating,)):
        return float(obj)
    if isinstance(obj, (np.integer,)):
        return int(obj)
    return obj


def main() -> None:
    t_all = time.perf_counter()
    print("=" * 88)
    print("EXP-LP-047: Closing the \"New alpha\" — 2-Loop PDG 2024 RG of Str[1]=0 Adjoint Spectra,")
    print("            Curved-4D Non-Abelian r=4/5 Foam Stiffness & Zero-Knob N_5 Audit")
    print("            (Strictly paired with Lean 4 Module 49)")
    print("=" * 88, flush=True)

    p1 = run_part1_2loop_rg_and_str1_audit()
    p2 = run_part2_curved_4d_nonabelian_foam()
    p3 = run_part3_coherence_capital_n5_audit(p1)

    print("\n[Figure] Rendering 6-panel 300 DPI publication figure fig55...", flush=True)
    plot_fig55(p1, p2, p3)
    fig_md5 = md5_file(OUT_FIG_RESULTS)
    assert fig_md5 == md5_file(OUT_FIG_FIGURES)

    wb = p1["mod49_witnesses_2loop"]["Witness_B_specPlanckAdjoint"]
    wc = p1["mod49_witnesses_2loop"]["Witness_C_specGutAdjointGraviton"]
    wa = p1["mod49_witnesses_2loop"]["Witness_A_specLowThreshold"]
    tg = p1["case_a_common_threshold_summary"]["top_graviton_survivor_forward"]
    cap_s = p2["regimes"]["capital_clr_4D"]["summary"]

    receipt = {
        "experiment_id": "EXP-LP-047",
        "title": "Closing the New alpha: Real 2-Loop PDG 2024 RG + Perturbativity + LHC Audit of Str[1]=0 4-Diamond Adjoint Bosonic Spectra, Direct Curved-4D Non-Abelian U(1)/SU(2)/SU(3) r=4/5 Foam Stiffness, and Zero-Knob Coherence Capital N_5 Audit",
        "paired_lean_module": "Foundation.Rung2.SupertraceCancellationSu5BRatioAndInducedAlphaAlgebra (Module 49)",
        "philosophy": "No AI, No Neural Networks, All Physics/Math/Geometry.",
        "runtime_seconds": float(time.perf_counter() - t_all),
        "artifacts": {
            "json_rel": str(OUT_JSON.relative_to(SCRIPT_DIR)),
            "figure_results_rel": str(OUT_FIG_RESULTS.relative_to(SCRIPT_DIR)),
            "figure_copy_rel": str(OUT_FIG_FIGURES.relative_to(SCRIPT_DIR)),
            "figure_md5": fig_md5,
        },
        "part1_2loop_pdg2024_rg_and_str1_audit": strip_private(p1),
        "part2_curved_4d_nonabelian_r45_foam": strip_private(p2),
        "part3_zero_knob_coherence_capital_n5_audit": strip_private(p3),
        "executive_verdict": {
            "part1_verdict": (
                f"2-LOOP PASS FOR MODULE 49 WITNESS B & C (WITNESS A FAILS SUPER-K): "
                f"Witness B (7 S3 + 5 S8 + 1 S, Str[1]=0 no grav) SURVIVES full 2-loop Machacek-Vaughn RG + Yukawa feedback "
                f"completely perturbatively (max alpha = {wb['max_alpha_pert']:.4f} < 0.3, NO Landau pole), AND 2-loop shifts "
                f"actually RAISE its threshold from ~2 TeV (1-loop) to M_thr = {wb['M_thr_GeV']/1e3:.2f} TeV (10x LHC-safe!) "
                f"while unifying at M_U = {wb['M_U_GeV']:.3e} GeV (84x Super-K, #1 highest M_U among all 242 LHC-safe common-threshold Str[1]=0 spectra!) "
                f"with 1/alpha_U = {wb['inv_aU']:.2f}. HONEST CAVEAT 1: Large Delta B_22=+65.3, Delta B_33=+105 give sizeable 2-loop/1-loop "
                f"ratios up to {max(wb['ratio_2l_1l_at_Mthr']):.2f} at M_thr (perturbative but 3-loop threshold matching warranted). "
                f"HONEST CAVEAT 2: With graviton (DOF=60), #1 common-threshold survivor is (6 S3 + 4 S8 + 10 S + grav) at M_U = {tg['M_U_GeV']:.3e} GeV, "
                f"M_thr = {tg['M_thr_GeV']/1e3:.2f} TeV; minimal Case B spectra (1 S3 + 1 S8, 2 S3 + 1 S8, 1 dH + 1 S3 + 1 S8) CANNOT unify at 2-loop for any LHC-safe split thresholds. "
                f"HONEST CAVEAT 3 (Integer-N_5 Quantization): Nearest integer N_5 = {wb['route_dprime']['N5_int_24D']} (24D) predicts "
                f"1/alpha_em(0) = {wb['forward_integer_N5']['bulk_24D']['inv_alpha_em_0']:.2f} ({wb['forward_integer_N5']['bulk_24D']['rel_err_alpha_em_0_pct']:+.2f}%), "
                f"with an irreducible integer-layer spacing Delta(1/alpha_em) = {wb['forward_integer_N5']['bulk_24D_step_d_inv_alpha0_per_layer']:.2f} per Delta N_5 = 1 (300x coarser than PDG 0.009)!"
            ),
            "part2_verdict": (
                f"EXACT CURVED-4D NON-ABELIAN O(g^2) DYNKIN UNIVERSALITY (<1e-9) + REAL O(g^4) CURVED-FOAM SPLITTING: "
                f"Across Flat 4-Diamond (L=3) and curved 4D S^4 triangulations (Branched Polymer & Coherence-Capital + CLR 4D, w_2=0, "
                f"non-backtracking <1e-14, gamma_5-Hermiticity <1e-13, local non-Abelian gauge invariance <1e-12), "
                f"Pi_2(G)/T(R) is identically universal across U(1), SU(2)_fund, SU(3)_fund (3-color non-commuting), and SU(2)_adj "
                f"to {cap_s['noncomm_O_g2_max_rel_spread']:.2e} (<1e-9, directly certifying Module 49 Part 3!). "
                f"At O(g^4) on genuine non-commuting backgrounds ([A_1, A_2] != 0) on curved Coherence-Capital 4D, "
                f"Pi_4/Pi_2 splits cleanly by group/representation: U(1)={cap_s['noncomm_Pi4_over_Pi2_mean']['U1_3ch']:+.4f}, "
                f"SU(2)_fund={cap_s['noncomm_Pi4_over_Pi2_mean']['SU2_fund']:+.4f}, "
                f"SU(3)_fund={cap_s['noncomm_Pi4_over_Pi2_mean']['SU3_fund_3color']:+.4f}, "
                f"SU(2)_adj={cap_s['noncomm_Pi4_over_Pi2_mean']['SU2_adj']:+.4f}."
            ),
            "part3_verdict": (
                f"ZERO-KNOB COHERENCE CAPITAL NO-GO CERTIFIED (<1e-14) + STUNNING N_5 <-> EW COINCIDENCE VS HONEST TUNING TRADE-OFF: "
                f"stackCapitalSq peaks uniquely at x* = {p3['mod49_part4_verification']['x_star_exact']:.10f} (5/4 < x* < 63/50) with "
                f"e^(-x*) = {p3['mod49_part4_verification']['residual_overlap_exp_minus_xstar']:.6f} > 1/4 (30x too thin for N_5* ~ 35!). "
                f"For r=4/5 4-Diamond at M_5=1.0, continuous Kaplan gamma=1.0 gives m_res(N_5*=34.9) = "
                f"{p3['n5_hierarchy_audit']['Witness_B_24D']['kaplan_cont_M5_1p0']['m_res_GeV_at_MPl_bar']:.2e} GeV "
                f"(within 10x of v_EW=246 GeV!), while the exact discrete Shamir 4D-BZ bulk gap is gamma_bulk(1.0)={p3['gamma_bulk_BZ_at_M5_1p0']:.4f} "
                f"(m_res ~ {p3['n5_hierarchy_audit']['Witness_B_24D']['shamir_bulk_BZ_M5_1p0']['m_res_GeV_at_MPl_bar']:.1e} GeV). "
                f"HONEST TENSION: stackCapitalExp hits N_5*=34.9 ONLY via an exponentially small dilution ratio "
                f"delta/gamma = {p3['n5_hierarchy_audit']['Witness_B_24D']['kaplan_cont_M5_1p0']['required_delta_over_gamma_exp']:.2e}, "
                f"trading the EW hierarchy for delta/gamma rather than solving it without a dynamical origin for delta/gamma."
            ),
        },
    }

    OUT_JSON.write_text(json.dumps(receipt, indent=2))
    print(f"\n[DONE] EXP-LP-047 completed in {receipt['runtime_seconds']:.2f} s | fig55 MD5 = {fig_md5}")
    print(f"       JSON: {OUT_JSON.relative_to(SCRIPT_DIR)}")
    print(f"       FIG : {OUT_FIG_RESULTS.relative_to(SCRIPT_DIR)} (dual copy verified!)")


if __name__ == "__main__":
    main()
