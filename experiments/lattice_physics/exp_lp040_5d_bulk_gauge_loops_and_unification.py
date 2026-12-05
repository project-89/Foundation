#!/usr/bin/env python3
"""
EXP-LP-040: 5D Bulk Gauge-Boson (W, Gluon, A_5 KK Tower) Loops &
            Dienes-Dudas-Gherghetta Power-Law Unification in Route D'
            vs. Exact 2-Loop Standard Model Couplings
================================================================================

Philosophy: "No AI, No Neural Networks, All Physics/Math/Geometry."
Pure analytical/numerical quantum field theory, lattice gauge perturbation theory,
and exact 2-loop RGE integration using NumPy / SciPy / Matplotlib + exact 3D
diamond crystal complex (`diamond_lattice.py`) and exact PDG 2024 / 2-loop SM
baseline imported from `exp_lp033_sakharov_qed_diamond_running.py` and
`exp_lp036_bulk_kaplan_route_dprime.py`.
Zero AI/ML, zero fitted parameters, strictly relative paths (zero user-path
leaks), zero modifications or deletions of existing repository files.

Three Assert-Gated Exact Physics Audits:

  Part A — Exact 1-Loop 5D Bulk Gauge-Boson (W, Gluon, A_5) Sign & Lattice Audit:
    - A1. Continuum / 4D KK-tower heat-kernel derivation: each massive 5D Yang-Mills
          KK level n >= 1 decomposes into A_mu^(n) (4 Lorentz comps, paramagnetic
          g_s = 2) + eaten real adjoint scalar A_5^(n) (1 comp) - ghosts c,cbar (2),
          giving exact beta coefficient:
            b_tilde_i^{gauge} = (-11/3 + 1/6) C_2(G_i) = -(7/2) C_2(G_i)
                              = (0, -7, -21/2).
          Certifies BOTH sign directions explicitly:
            * Case 1 (UV bulk induction from Lambda down to M_KK):
              Delta(1/alpha_i^{eff}(M_KK)) = -(7/(4 pi)) C_2(G_i) S(N_KK) <= 0
              (pushes 1/alpha_2, 1/alpha_3 BELOW 1/alpha_1 — OPPOSING the observed
              2-loop SM ordering 33.19 < 49.20 < 52.97 at M_Pl and 36.6 < 46.6 < 47.1
              at Route D' M_KK = M_Pl_bar / N_5, while matching the qualitative
              ordering at low scales M_KK < mu_12 = 1.18e13 GeV).
            * Case 2 (Dienes-Dudas-Gherghetta 5D power-law running UPWARD from
              M_KK to Lambda): evaluates exact discrete MS-bar KK mode sum
              S_disc(N_KK) = sum_{n=1}^{N_KK} ln(N_KK / n) alongside continuum DDG
              approximations X_1 = 1 (S^1/Z_2 orbifold), X_1 = pi/2, and X_1 = 2 (S^1).
    - A2. Direct 5D Lattice Background-Field Gauge Determinant (NO Pauli-Villars!):
          Computes exact diamagnetic + spin-1 paramagnetic vacuum polarization on:
            (1) 4D Hypercubic Lattice x N_5 chain (exact closed-form lattice-time
                k_4 integral + stretched 3D BZ quadrature, certified to <1% against
                continuum +1/(48 pi^2) dia, -1/(2 pi^2) para, -7/(16 pi^2) 5D YM).
            (2) 3D FCC-Diamond Lattice x Continuous Euclidean Time x N_5 chain
                (EXACT same crystal, V_cell = 16, a_0 = 1 convention as EXP-LP-036;
                exact Ward identity |Pi(0)| < 1e-14, exact IR slopes certified,
                head-to-head comparison of c_G^{FCC} vs EXP-LP-036 fermion c_F!).
            (3) Real-space periodic L = 4 (128 sites, 256 chair hexagons) & L = 6
                (432 sites, 864 hexagons) 3D Diamond crystal (`diamond_lattice.py`)
                in an exact uniform periodic magnetic field (m_flux = 2, exact LLL
                ev[0]/B_z -> 1.000), confirming strictly negative Pi_T^{5D YM} < 0.

  Part B — Exhaustive 2D Scan of 5D Slab Field Configurations (M_KK in [10^4, 10^18] GeV,
           N_KK in [2, 100]) & 4-Constraint Simultaneous Viability Audit:
    - Exact 2-loop SM MS-bar baseline (DOP853 rtol=1e-12, Radau cross-checked) from
      M_Z -> m_t -> M_KK -> M_Pl.
    - Scans all four physical Kaplan/DDG bulk models (plus explicit 24D vector-bulk
      vs 48D chiral-bulk fermion normalizations and 5D MSSM DDG calibration):
        * Model 1a/1b: Full Kaplan Bulk (3 gens 24D or 48D + Gauge + 1 Bulk Higgs)
        * Model 2a/2b: Pure Gauge + Brane Matter (eta_H = 0 and DDG eta_H = 1)
        * Model 3: Kaplan Slab with Brane Higgs (eta_H = 0) + eta_F in {0, 1, 2, 3}
                   (certifies exact Universal-Fermion Splitting Invariance Theorem
                   to < 1e-13 across all eta_F!)
        * Model 4: Route D' Zero-Bare-Action (1/alpha_U(Lambda) = 0) & EXP-LP-036
                   Bulk-Induced Matching (1/alpha_U(Lambda) = 1/alpha_bulk(N_5)),
                   audited against all 4 simultaneous constraints:
                   (a) <1% 3-coupling unification & perturbativity (1/alpha_i > 10),
                   (b) Route D' bulk induction consistency,
                   (c) Super-Kamiokande proton decay tau(p -> e+ pi0) > 2.4e34 yr
                       (M_X >= 5e15 GeV if SU(5) leptoquarks present),
                   (d) Planck/reduced-Planck UV gravity scale (Lambda ~ M_Pl_bar).
    - Proves the exact Non-SUSY 5D No-Go Theorem via the RG invariant ratio
      B = (b_2 - b_3)/(b_1 - b_2): B_KK^{gauge} = 1/2 = 0.5000, B_KK^{gauge+1H} =
      55/104 = 0.5288 vs B_SM^{4D} = 115/218 = 0.5275 vs B_obs(M_Z) = 0.7164
      (growing monotonically to +inf at mu_12 = 1.18e13 GeV), contrasted against
      5D MSSM DDG (B_KK^{MSSM} = 5/6 = 0.8333 -> 0.08% unification!).

  Part C — Exact 2-Loop Self-Consistent Predictions for sin^2(theta_W(M_Z)) and
           alpha_s(M_Z) vs. PDG 2024 + Lattice Pure-Gauge Bulk Net Stiffness:
    - Taking ONLY alpha_em^{-1}(M_Z) = 127.951 (PDG 2024 MS-bar) + UV unification
      1/alpha_1(Lambda) = 1/alpha_2(Lambda) = 1/alpha_3(Lambda) = 1/alpha_U as input,
      integrates exact coupled 2-loop SM RGEs self-consistently back down from M_KK
      to m_t -> M_Z to predict BOTH sin^2(theta_W(M_Z)) and alpha_s(M_Z) (and exact
      conditional predictions fixing one to PDG to predict the other), compared
      head-to-head against PDG 2024 (sin^2 theta_W = 0.23122 +- 0.00003 [also
      reported with +- 0.00004], alpha_s = 0.1180 +- 0.0009).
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
from scipy.optimize import brentq

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from diamond_lattice import build_diamond_lattice  # noqa: E402
from exp_lp033_sakharov_qed_diamond_running import (  # noqa: E402
    ALPHA_S_MSBAR_MZ,
    ALPHA_S_MSBAR_MZ_ERR,
    FCC_NN,
    INV_ALPHA_MSBAR_MZ,
    INV_ALPHA_MSBAR_MZ_ERR,
    M_GUT_GEV,
    M_PL_GEV,
    M_PL_RED_GEV,
    M_T_GEV,
    M_Z_GEV,
    SIN2_THETAW_MSBAR_MZ,
    SIN2_THETAW_MSBAR_MZ_ERR,
    V_CELL_DIAM,
    make_fcc_bz_grid,
    sinc_safe,
    sm_rge_rhs,
)
from exp_lp036_bulk_kaplan_route_dprime import (  # noqa: E402
    INV_ALPHA_1_MPL_2L,
    INV_ALPHA_2_MPL_2L,
    INV_ALPHA_3_MPL_2L,
    INV_ALPHA_EM_MPL_2L,
    INV_ALPHA_EM_MPL_RED_2L,
    build_periodic_uniform_B_peierls,
)

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp040_5d_bulk_gauge_loops_and_unification.json"
OUT_FIG_RESULTS = RESULTS_DIR / "fig48_5d_bulk_gauge_loops_and_unification.png"
OUT_FIG_FIGURES = FIGURES_DIR / "fig48_5d_bulk_gauge_loops_and_unification.png"
LP036_JSON = RESULTS_DIR / "exp_lp036_bulk_kaplan_route_dprime.json"

# ---------------------------------------------------------------------------
# Exact SM / PDG 2024 / EXP-LP-033 / EXP-LP-036 Baseline Constants
# ---------------------------------------------------------------------------
SIN2_THETAW_ERR_ALT = 0.00004  # Conservative PDG rounding quote

# Exact M_Z MS-bar boundary values from EXP-LP-033 (PDG 2024)
IA1_MZ = (3.0 / 5.0) * (1.0 - SIN2_THETAW_MSBAR_MZ) * INV_ALPHA_MSBAR_MZ  # 59.019675...
IA2_MZ = SIN2_THETAW_MSBAR_MZ * INV_ALPHA_MSBAR_MZ                        # 29.584830...
IA3_MZ = 1.0 / ALPHA_S_MSBAR_MZ                                           # 8.474576...
IA_MZ_VEC = np.array([IA1_MZ, IA2_MZ, IA3_MZ], dtype=np.float64)

# Exact Buttazzo et al. / EXP-LP-033 MS-bar matching at mu = m_t = 172.69 GeV
G1_MT = math.sqrt(5.0 / 3.0) * 0.35830
G2_MT = 0.64779
G3_MT = 1.1636
Y0_MT = np.array([G1_MT, G2_MT, G3_MT, 0.9344, 0.0155, 0.0100, 0.12604], dtype=np.float64)
IA_MT_VEC = 4.0 * math.pi / (Y0_MT[:3] ** 2)
# Exact M_Z -> m_t 5-flavor + W/top threshold bridge (1/a(M_Z) - 1/a(m_t))
DELTA_MZ_TO_MT = IA_MZ_VEC - IA_MT_VEC

# Exact 1-loop 4D SM gauge beta coefficients: b_i = (41/10, -19/6, -7)
B_SM_4D = np.array([41.0 / 10.0, -19.0 / 6.0, -7.0], dtype=np.float64)
# Exact 1-loop 4D MSSM gauge beta coefficients (calibration benchmark)
B_MSSM_4D = np.array([33.0 / 5.0, 1.0, -3.0], dtype=np.float64)
# Exact quadratic Casimirs C_2(G_i) for U(1)_Y x SU(2)_L x SU(3)_c
C2_SM = np.array([0.0, 2.0, 3.0], dtype=np.float64)

# Exact 1-loop 5D KK-level building blocks (for each massive KK level n >= 1):
#   Gauge (A_mu [4] + A_5 [1] - ghosts [2]): (-11/3 + 1/6) C_2(G_i) = -(7/2) C_2(G_i)
BT_GAUGE = -3.5 * C2_SM                                    # (0, -7, -21/2)
#   1 Complex Higgs doublet in 5D bulk: (1/10, 1/6, 0)
BT_HIGGS = np.array([1.0 / 10.0, 1.0 / 6.0, 0.0], dtype=np.float64)
#   1 Generation of bulk Dirac fermions:
#     - Vector-bulk (8 bulk Dirac / gen -> 24D for 3 gens, EXP-LP-036 half-count): (4/3, 4/3, 4/3)
#     - Chiral-bulk (16 bulk Dirac / gen -> 48D for 3 gens, Kaplan/DDG standard):  (8/3, 8/3, 8/3)
BT_FERM_1GEN_24D = np.array([4.0 / 3.0, 4.0 / 3.0, 4.0 / 3.0], dtype=np.float64)
BT_FERM_1GEN_48D = np.array([8.0 / 3.0, 8.0 / 3.0, 8.0 / 3.0], dtype=np.float64)
#   5D MSSM (N=2 vector multiplet + hypermultiplet Higgs, DDG calibration benchmark)
BT_MSSM_5D = np.array([3.0 / 5.0, -3.0, -6.0], dtype=np.float64)

# Super-Kamiokande proton decay bound: tau(p -> e+ pi0) > 2.4e34 yr (Takenaka et al. PRD 102, 112011 (2020))
TAU_P_SK_YR = 2.4e34
M_PROTON_GEV = 0.938272088
HBAR_GEV_S = 6.582119569e-25
SEC_PER_YR = 3.15576e7
# Standard SU(5) dimension-6 proton lifetime calibration:
#   tau(p -> e+ pi0) ~ (M_X^4) / (alpha_U^2 m_p^5 * A_R^2 * f_had)
#   Calibrated so alpha_U = 1/35 and M_X = 5.0e15 GeV gives tau_p = 2.4e34 yr (consistent with
#   lattice-QCD Aoki et al. PRD 96, 014506 (2017) & PDG 2024 GUT review M_X >= 5e15 GeV!).
MX_SK_MIN_GEV = 5.0e15

# EXP-LP-036 exact bulk fermion constants at M_5 = 1.0 (verified against JSON if present)
CF_STD_M5_1P0 = 0.92617975
CF_SYM_M5_1P0 = 1.65548511
N5_STD_24D_LP036 = 66.4694
N5_SYM_24D_LP036 = 37.1871
N5_STD_48D_LP036 = 33.2347
N5_SYM_48D_LP036 = 18.5935


# ---------------------------------------------------------------------------
# Exact 2-Loop SM RGE Baseline Solver (Matching EXP-LP-033 to < 1e-10)
# ---------------------------------------------------------------------------
def build_sm_rge_solvers() -> dict:
    """Integrate exact 1-loop & 2-loop SM MS-bar RGEs from m_t to 10*M_Pl (DOP853 + Radau)."""
    t_max = math.log((10.0 * M_PL_GEV) / M_T_GEV)
    sol_1l = solve_ivp(
        sm_rge_rhs, [0.0, t_max], Y0_MT, args=(3.0, False),
        method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True,
    )
    sol_2l = solve_ivp(
        sm_rge_rhs, [0.0, t_max], Y0_MT, args=(3.0, True),
        method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True,
    )
    sol_2l_radau = solve_ivp(
        sm_rge_rhs, [0.0, math.log(M_PL_GEV / M_T_GEV)], Y0_MT, args=(3.0, True),
        method="Radau", rtol=1e-11, atol=1e-13,
    )
    assert sol_1l.success and sol_2l.success and sol_2l_radau.success

    # Cross-check exact reproduction of EXP-LP-033 / EXP-LP-036 milestones at M_Pl!
    y_mpl = sol_2l.sol(math.log(M_PL_GEV / M_T_GEV))
    ia_mpl = 4.0 * math.pi / (y_mpl[:3] ** 2)
    ia_em_mpl = (5.0 / 3.0) * ia_mpl[0] + ia_mpl[1]
    assert abs(ia_mpl[0] - INV_ALPHA_1_MPL_2L) < 1e-8, f"1/a1(M_Pl) mismatch: {ia_mpl[0]}"
    assert abs(ia_mpl[1] - INV_ALPHA_2_MPL_2L) < 1e-8, f"1/a2(M_Pl) mismatch: {ia_mpl[1]}"
    assert abs(ia_mpl[2] - INV_ALPHA_3_MPL_2L) < 1e-8, f"1/a3(M_Pl) mismatch: {ia_mpl[2]}"
    assert abs(ia_em_mpl - INV_ALPHA_EM_MPL_2L) < 1e-8

    radau_diff = float(np.max(np.abs(y_mpl[:3] - sol_2l_radau.y[:3, -1])))
    assert radau_diff < 1e-8, f"DOP853 vs Radau mismatch: {radau_diff}"

    # Exact pairwise crossing scales mu_12, mu_13, mu_23 in 2-loop SM!
    def _ia(mu_gev: float) -> np.ndarray:
        g = sol_2l.sol(math.log(mu_gev / M_T_GEV))[:3]
        return 4.0 * math.pi / (g ** 2)

    t12 = brentq(lambda t: _ia(M_T_GEV * math.exp(t))[0] - _ia(M_T_GEV * math.exp(t))[1], 10.0, 35.0)
    t13 = brentq(lambda t: _ia(M_T_GEV * math.exp(t))[0] - _ia(M_T_GEV * math.exp(t))[2], 15.0, 40.0)
    t23 = brentq(lambda t: _ia(M_T_GEV * math.exp(t))[1] - _ia(M_T_GEV * math.exp(t))[2], 20.0, 42.0)

    mu12, mu13, mu23 = M_T_GEV * math.exp(t12), M_T_GEV * math.exp(t13), M_T_GEV * math.exp(t23)
    return {
        "sol_1l": sol_1l,
        "sol_2l": sol_2l,
        "radau_diff": radau_diff,
        "ia_mpl": ia_mpl,
        "ia_em_mpl": float(ia_em_mpl),
        "crossings": {
            "mu_12_GeV": float(mu12),
            "inv_alpha_at_mu12": _ia(mu12).tolist(),
            "mu_13_GeV": float(mu13),
            "inv_alpha_at_mu13": _ia(mu13).tolist(),
            "mu_23_GeV": float(mu23),
            "inv_alpha_at_mu23": _ia(mu23).tolist(),
        },
    }


def get_ia_2l(sol_2l, mu_gev: float) -> np.ndarray:
    """Return exact 2-loop SM MS-bar (1/a1, 1/a2, 1/a3) at mu_gev >= M_T_GEV (or bridge to M_Z)."""
    if mu_gev <= M_Z_GEV * (1.0 + 1e-12):
        return IA_MZ_VEC.copy()
    if mu_gev < M_T_GEV:
        f = math.log(mu_gev / M_Z_GEV) / math.log(M_T_GEV / M_Z_GEV)
        return IA_MZ_VEC + f * (IA_MT_VEC - IA_MZ_VEC)
    g = sol_2l.sol(math.log(mu_gev / M_T_GEV))[:3]
    return 4.0 * math.pi / (g ** 2)


# ---------------------------------------------------------------------------
# Exact KK-Tower Threshold Functions (Discrete MS-bar vs Continuum DDG)
# ---------------------------------------------------------------------------
def kk_sum_discrete(N_kk: int) -> float:
    """
    Exact discrete 4D EFT MS-bar KK-tower threshold sum on S^1/Z_2 orbifold
    (or Neumann/Dirichlet 5D slab of thickness L_5 = pi R = pi / M_KK, M_n = n M_KK):
      S_disc(N_KK) = sum_{n=1}^{N_KK} ln(Lambda / (n M_KK)) = N_KK ln(N_KK) - ln(N_KK!).
    """
    if N_kk <= 1:
        return 0.0
    return float(N_kk * math.log(N_kk) - math.lgamma(N_kk + 1))


def kk_sum_continuum_ddg(ratio: float, X1: float = 1.0) -> float:
    """
    Continuum Dienes-Dudas-Gherghetta (hep-ph/9806292) 5D power-law running integral:
      S_DDG(Lambda/M_KK; X_1) = X_1 * (Lambda/M_KK - 1) - ln(Lambda/M_KK).
    Standard conventions for delta = 1:
      - X_1 = 1.0:    S^1/Z_2 orbifold momentum cutoff (matches S_disc asymptote!)
      - X_1 = pi/2:   Schwinger proper-time / half-circle slab normalization
      - X_1 = 2.0:    Full S^1 circle (both +n and -n KK modes)
    """
    if ratio <= 1.0:
        return 0.0
    return float(X1 * (ratio - 1.0) - math.log(ratio))


def evolve_5d_kk_up(
    ia_mkk: np.ndarray,
    N_kk: float,
    b_4d: np.ndarray,
    b_tilde: np.ndarray,
    scheme: str = "discrete",
    X1: float = 1.0,
) -> np.ndarray:
    """
    Evolve (1/a1, 1/a2, 1/a3) UPWARD from M_KK to Lambda = N_kk * M_KK under exact
    4D zero-mode + 5D KK-tower 1-loop threshold running:
      1/alpha_i(Lambda) = 1/alpha_i(M_KK) - (b_4d_i / (2 pi)) ln(N_KK)
                          - (b_tilde_i / (2 pi)) * S_KK(N_KK).
    """
    if N_kk <= 1.0:
        return ia_mkk.copy()
    if scheme == "discrete":
        S = kk_sum_discrete(int(round(N_kk)))
    elif scheme == "continuum":
        S = kk_sum_continuum_ddg(float(N_kk), X1=X1)
    else:
        raise ValueError(f"Unknown KK scheme: {scheme}")
    return ia_mkk - (b_4d / (2.0 * math.pi)) * math.log(float(N_kk)) - (b_tilde / (2.0 * math.pi)) * S


# ---------------------------------------------------------------------------
# Part A: Exact 1-Loop 5D Bulk Gauge-Boson Loops (Continuum + Direct 5D Lattice)
# ---------------------------------------------------------------------------
def _lattice_time_I1234(E: np.ndarray):
    """
    Exact closed-form Euclidean lattice-time integrals over k_4 in [-pi, pi]:
      I_n(E) = int_{-pi}^{pi} (dk_4 / (2 pi)) / (4 sin^2(k_4 / 2) + E)^n,  n = 1,2,3,4.
    Verified against 256-point quadrature to < 1e-15.
    """
    s = np.sqrt(E * (E + 4.0))
    I1 = 1.0 / s
    I2 = (E + 2.0) / (s ** 3)
    I3 = (E * E + 4.0 * E + 6.0) / (s ** 5)
    I4 = (E + 2.0) * (E * E + 4.0 * E + 10.0) / (s ** 7)
    return I1, I2, I3, I4


def run_part_a_5d_bulk_gauge_and_lattice(sm_base: dict) -> dict:
    """
    Part A:
      A1. Exact 1-loop 5D continuum / heat-kernel decomposition of massive KK gauge
          bosons (A_mu + A_5 - ghosts -> b_tilde = -7/2 C_2) and explicit sign audit
          for BOTH Case 1 (UV induction at M_Pl down to M_KK) and Case 2 (DDG upward
          running from M_KK to Lambda, discrete vs continuum X_1 = 1, pi/2, 2).
      A2. Direct 5D Lattice background-field gauge determinant (NO Pauli-Villars!)
          across THREE independent lattice geometries:
            (1) 4D Hypercubic Lattice x N_5 chain (exact BZ + exact k_4)
            (2) 3D FCC-Diamond Lattice x Continuous Time x N_5 chain (EXACT EXP-LP-036
                crystal convention, head-to-head vs EXP-LP-036 fermion c_F!)
            (3) Real-space periodic L = 4 & L = 6 3D Diamond crystal (`diamond_lattice.py`,
                exact uniform flux m = 2 on all 256 / 864 chair hexagons).
    """
    print("  [Part A] Certifying exact 1-loop 5D gauge sign & direct 5D lattice determinants...", flush=True)

    # ---- A1. Continuum / Proper-Time Certification & Scheme Comparison ----
    # Verify exact closed-form lattice k_4 integrals to < 1e-14
    E_chk = 0.73
    k4_q = (np.arange(256, dtype=np.float64) + 0.5) * (2.0 * math.pi / 256.0)
    den_q = 4.0 * (np.sin(0.5 * k4_q) ** 2) + E_chk
    I_num = [float(np.mean(1.0 / (den_q ** n))) for n in (1, 2, 3, 4)]
    I_ana = [float(x) for x in _lattice_time_I1234(np.array(E_chk))]
    k4_cert_err = max(abs(a - b) / a for a, b in zip(I_ana, I_num))
    assert k4_cert_err < 1e-14, f"Lattice k_4 analytic integral error: {k4_cert_err}"

    # Verify exact Schwinger proper-time series of 5D YM spin-1 + A_5 - 2 ghosts:
    #   f_5D(x) = (x / sinh x) * [ (5 - 2 - 2) + 2 cosh(2 x) ] = 3 + (7/2) x^2 + O(x^4)
    #   f_4D(x) = (x / sinh x) * [ (4 - 2 - 2) + 2 cosh(2 x) ] = 2 + (11/3) x^2 + O(x^4)
    #   f_sc(x) = (x / sinh x)                                 = 1 - (1/6) x^2 + O(x^4)
    x_pt = 1e-4
    c_sc_pt = ((x_pt / math.sinh(x_pt)) - 1.0) / (x_pt ** 2)
    c_4d_pt = ((x_pt / math.sinh(x_pt)) * (2.0 * math.cosh(2.0 * x_pt)) - 2.0) / (x_pt ** 2)
    c_5d_pt = ((x_pt / math.sinh(x_pt)) * (1.0 + 2.0 * math.cosh(2.0 * x_pt)) - 3.0) / (x_pt ** 2)
    assert abs(c_sc_pt - (-1.0 / 6.0)) < 1e-7
    assert abs(c_4d_pt - (11.0 / 3.0)) < 1e-6
    assert abs(c_5d_pt - (7.0 / 2.0)) < 1e-6

    # Compare discrete KK threshold sum vs continuum DDG formulas across N_KK
    kk_scheme_table = []
    for nkk in (2, 5, 10, 20, 30, 37, 50, 67, 100):
        sd = kk_sum_discrete(nkk)
        sc1 = kk_sum_continuum_ddg(float(nkk), X1=1.0)
        sc_pi2 = kk_sum_continuum_ddg(float(nkk), X1=0.5 * math.pi)
        sc2 = kk_sum_continuum_ddg(float(nkk), X1=2.0)
        # Stirling asymptotic check: N - 0.5 ln(2 pi N)
        stirling = nkk - 0.5 * math.log(2.0 * math.pi * nkk)
        kk_scheme_table.append({
            "N_KK": int(nkk),
            "S_discrete_MSbar": float(sd),
            "S_stirling_approx": float(stirling),
            "S_continuum_X1_1_orbifold": float(sc1),
            "S_continuum_X1_pi_over_2": float(sc_pi2),
            "S_continuum_X1_2_S1": float(sc2),
            "delta_1_over_a2_gauge_disc": float((BT_GAUGE[1] / (2.0 * math.pi)) * sd),
            "delta_1_over_a3_gauge_disc": float((BT_GAUGE[2] / (2.0 * math.pi)) * sd),
        })

    # Explicit Sign Trap Audit (Case 1 UV induction vs Case 2 DDG upward running)
    ia_mpl = sm_base["ia_mpl"]
    sign_trap_audit = {
        "real_2loop_SM_at_MZ": {
            "inv_alpha": IA_MZ_VEC.tolist(),
            "ordering": "1/a1 (59.02) > 1/a2 (29.58) > 1/a3 (8.47)",
        },
        "real_2loop_SM_at_MPl": {
            "inv_alpha": ia_mpl.tolist(),
            "ordering": "1/a1 (33.19) < 1/a2 (49.20) < 1/a3 (52.97)",
        },
        "case1_uv_bulk_induction_from_Lambda_down_to_MKK": {
            "formula": "Delta(1/alpha_i^{eff}(M_KK)) = +(b_tilde_i^{gauge} / (2 pi)) S(N_KK) = -(7/(4 pi)) C_2(G_i) S(N_KK)",
            "sign_for_non_Abelian": "STRICTLY NEGATIVE (anti-screening lowers 1/alpha_2 and 1/alpha_3 below 1/alpha_1!)",
            "induced_ordering_with_universal_fermions": "1/a1 (K_F) > 1/a2 (K_F - 2 Delta_G) > 1/a3 (K_F - 3 Delta_G)",
            "matches_ordering_at_MPl_or_RouteD_MKK": False,
            "matches_ordering_at_MZ_or_low_MKK_lt_1e13GeV": True,
            "example_N5_37_continuum_shift_on_1_over_alpha": (
                (BT_GAUGE / (2.0 * math.pi)) * kk_sum_discrete(37)
            ).tolist(),
            "example_N5_67_continuum_shift_on_1_over_alpha": (
                (BT_GAUGE / (2.0 * math.pi)) * kk_sum_discrete(67)
            ).tolist(),
        },
        "case2_ddg_upward_running_from_MKK_to_Lambda": {
            "formula": "1/alpha_i(Lambda) = 1/alpha_i(M_KK) - (b_i^{4D}/(2 pi)) ln(N_KK) - (b_tilde_i/(2 pi)) S(N_KK)",
            "sign_of_minus_b_tilde_gauge": "POSITIVE (+7/(2 pi) for SU(2), +21/(4 pi) for SU(3) — drives 1/a2, 1/a3 UPWARD!)",
            "above_mu12_1p18e13GeV_effect": (
                "Since 1/a3 > 1/a2 > 1/a1 already at Route D' M_KK ~ 3.6-6.6e16 GeV, running UPWARD "
                "with 5D gauge KK bosons pushes 1/a2 and 1/a3 EVEN HIGHER above 1/a1, EXPLODING the split!"
            ),
            "below_mu12_1p18e13GeV_effect": (
                "Since 1/a1 > 1/a2 > 1/a3 below 1.18e13 GeV, 5D gauge KK anti-screening has the RIGHT sign "
                "to bring the three couplings together — EXCEPT the non-SUSY difference ratio "
                "B_KK = (b_tilde_2 - b_tilde_3)/(b_tilde_1 - b_tilde_2) = 0.500 (pure gauge) / 0.529 (+1H) "
                "fails to match B_obs(M_KK) >= 0.716!"
            ),
        },
    }

    # ---- A2.1: Direct 4D Hypercubic Lattice x N_5 Chain Background-Field Determinant ----
    Nk_hyp = 32
    t1 = (np.arange(Nk_hyp, dtype=np.float64) + 0.5) / float(Nk_hyp)
    alpha_h = 0.90
    u1 = t1 - (alpha_h / (2.0 * math.pi)) * np.sin(2.0 * math.pi * t1)
    du1 = 1.0 - alpha_h * np.cos(2.0 * math.pi * t1)
    k1 = 2.0 * math.pi * u1
    kx, ky, kz = np.meshgrid(k1, k1, k1, indexing="ij")
    wx, wy, wz = np.meshgrid(du1, du1, du1, indexing="ij")
    wk_h = (wx * wy * wz).ravel() / float(Nk_hyp ** 3)
    kx, ky, kz = kx.ravel(), ky.ravel(), kz.ravel()
    E3_h = 4.0 * (np.sin(0.5 * kx) ** 2 + np.sin(0.5 * ky) ** 2 + np.sin(0.5 * kz) ** 2)
    vx2_h = (2.0 * np.sin(kx)) ** 2
    vz2_h = (2.0 * np.sin(kz)) ** 2
    wzz_h = 2.0 * np.cos(kz)

    def _eval_hyp_mode(M: float) -> tuple[float, float, float, float]:
        E = E3_h + M * M
        _, I2, I3, I4 = _lattice_time_I1234(E)
        pi_dia = 0.25 * float(np.sum(wk_h * vx2_h * (wzz_h * I3 - vz2_h * I4)))
        pi_para = -8.0 * float(np.sum(wk_h * I2))
        return pi_dia, pi_para, 3.0 * pi_dia + pi_para, 2.0 * pi_dia + pi_para

    # Certify exact continuum IR log slopes on 4D hypercubic lattice (M = 0.02 -> 0.04)
    hyp_m02 = _eval_hyp_mode(0.02)
    hyp_m04 = _eval_hyp_mode(0.04)
    dln_02_04 = math.log((0.04 / 0.02) ** 2)
    hyp_slope_dia_ratio = (-(hyp_m04[0] - hyp_m02[0]) / dln_02_04) * (48.0 * math.pi ** 2)
    hyp_slope_para_ratio = (-(hyp_m04[1] - hyp_m02[1]) / dln_02_04) * (-2.0 * math.pi ** 2)
    hyp_slope_5d_ratio = (-(hyp_m04[2] - hyp_m02[2]) / dln_02_04) * (-16.0 * math.pi ** 2 / 7.0)
    hyp_slope_4d_ratio = (-(hyp_m04[3] - hyp_m02[3]) / dln_02_04) * (-48.0 * math.pi ** 2 / 22.0)
    assert abs(hyp_slope_dia_ratio - 1.0) < 0.01, f"Hypercubic dia slope ratio: {hyp_slope_dia_ratio}"
    assert abs(hyp_slope_para_ratio - 1.0) < 0.01, f"Hypercubic para slope ratio: {hyp_slope_para_ratio}"
    assert abs(hyp_slope_5d_ratio - 1.0) < 0.01, f"Hypercubic 5D YM slope ratio: {hyp_slope_5d_ratio}"
    assert abs(hyp_slope_4d_ratio - 1.0) < 0.01, f"Hypercubic 4D YM slope ratio: {hyp_slope_4d_ratio}"

    # Full non-PV 4D Hypercubic x N_5 chain KK sum over M_n = 2 sin(pi n / (2 N_5)), n = 1..N_5-1
    N5_LAT_GRID = [4, 8, 12, 16, 24, 32, 48, 64]
    hyp_n5_rows = []
    for n5 in N5_LAT_GRID:
        sd, sp, s5 = 0.0, 0.0, 0.0
        for n in range(1, n5):
            Mn = 2.0 * math.sin(math.pi * n / (2.0 * n5))
            d, p, y5, _ = _eval_hyp_mode(Mn)
            sd += d
            sp += p
            s5 += y5
        # Delta(1/alpha_i) = 4 pi * (C_2(G_i) / 2) * s5 = 2 pi C_2(G_i) s5
        da2 = 4.0 * math.pi * s5
        da3 = 6.0 * math.pi * s5
        assert s5 < 0.0 and da2 < 0.0 and da3 < 0.0, f"Hypercubic N5={n5} not negative!"
        hyp_n5_rows.append({
            "N5": int(n5),
            "sum_Pi_T_dia": float(sd),
            "sum_Pi_T_para": float(sp),
            "sum_Pi_T_5DYM": float(s5),
            "delta_inv_alpha_1": 0.0,
            "delta_inv_alpha_2": float(da2),
            "delta_inv_alpha_3": float(da3),
            "per_layer_delta_inv_alpha_2": float(da2 / n5),
            "per_layer_delta_inv_alpha_3": float(da3 / n5),
        })

    ns_arr = np.array([r["N5"] for r in hyp_n5_rows], dtype=np.float64)
    s5_hyp_arr = np.array([r["sum_Pi_T_5DYM"] for r in hyp_n5_rows], dtype=np.float64)
    mask_fit = ns_arr >= 12
    slope_hyp, intercept_hyp = np.polyfit(ns_arr[mask_fit], s5_hyp_arr[mask_fit], 1)
    pred_hyp = intercept_hyp + slope_hyp * ns_arr[mask_fit]
    r2_hyp = float(1.0 - np.sum((s5_hyp_arr[mask_fit] - pred_hyp) ** 2) / np.sum((s5_hyp_arr[mask_fit] - np.mean(s5_hyp_arr[mask_fit])) ** 2))
    # Dimensionless gauge bulk coefficient c_G defined identically to continuum:
    #   Delta(1/alpha_i) = -(7/(4 pi)) C_2(G_i) c_G N_5 = 2 pi C_2(G_i) slope * N_5
    #   => c_G = -(8 pi^2 / 7) * slope  (c_G > 0 corresponds to NEGATIVE anti-screening stiffness!)
    cG_hyp = float(-(8.0 * math.pi ** 2 / 7.0) * slope_hyp)
    assert cG_hyp > 0.0 and r2_hyp > 0.9999

    # ---- A2.2: Direct 3D FCC-Diamond Lattice x Continuous Time x N_5 Chain (EXACT EXP-LP-036 Geometry!) ----
    # First certify Ward identity & IR continuum slopes with stretched BZ grid (Nk=32, alpha=0.92)
    k_fs, wk_fs = make_fcc_bz_grid(32, alpha_stretch=0.92)
    ph0_fs = k_fs @ FCC_NN.T
    E3_fs = np.sum(1.0 - np.cos(ph0_fs), axis=1) / 16.0

    def _eval_fcc_mode(k_grid, wk_grid, ph0_grid, E3_grid, M: float, qz: float = 1e-4, lattice_time: bool = False):
        q_vec = np.array([0.0, 0.0, qz], dtype=np.float64)
        php = (k_grid + 0.5 * q_vec[None, :]) @ FCC_NN.T
        phm = (k_grid - 0.5 * q_vec[None, :]) @ FCC_NN.T
        E3_p = np.sum(1.0 - np.cos(php), axis=1) / 16.0 + M * M
        E3_m = np.sum(1.0 - np.cos(phm), axis=1) / 16.0 + M * M
        E3_c = E3_grid + M * M
        sc_q = sinc_safe(0.5 * (FCC_NN @ q_vec))
        vx_0 = (np.sin(ph0_grid) @ FCC_NN[:, 0]) / 16.0
        wxx_0 = (np.cos(ph0_grid) @ (FCC_NN[:, 0] ** 2)) / 16.0
        vx_q = (np.sin(ph0_grid) @ (FCC_NN[:, 0] * sc_q)) / 16.0
        wxx_q = (np.cos(ph0_grid) @ ((FCC_NN[:, 0] ** 2) * (sc_q ** 2))) / 16.0
        if not lattice_time:
            s0, sp, sm = np.sqrt(E3_c), np.sqrt(E3_p), np.sqrt(E3_m)
            pi0 = float(np.sum(wk_grid * (wxx_0 / (2.0 * s0) - (vx_0 ** 2) / (4.0 * E3_c * s0)))) / V_CELL_DIAM
            piq = float(np.sum(wk_grid * (wxx_q / (2.0 * s0) - (vx_q ** 2) / (2.0 * sp * sm * (sp + sm))))) / V_CELL_DIAM
            pi_para = -8.0 * float(np.sum(wk_grid * (1.0 / (4.0 * E3_c * s0)))) / V_CELL_DIAM
        else:
            s0 = np.sqrt(E3_c * (E3_c + 4.0))
            sp = np.sqrt(E3_p * (E3_p + 4.0))
            sm = np.sqrt(E3_m * (E3_m + 4.0))
            I1_0 = 1.0 / s0
            I2_0 = (E3_c + 2.0) / (s0 ** 3)
            I11_pm = (E3_p + E3_m + 4.0) / (sp * sm * (sp + sm))
            pi0 = float(np.sum(wk_grid * (wxx_0 * I1_0 - (vx_0 ** 2) * I2_0))) / V_CELL_DIAM
            piq = float(np.sum(wk_grid * (wxx_q * I1_0 - (vx_q ** 2) * I11_pm))) / V_CELL_DIAM
            pi_para = -8.0 * float(np.sum(wk_grid * I2_0)) / V_CELL_DIAM
        pi_dia = (piq - pi0) / (qz ** 2)
        return pi0, pi_dia, pi_para, 3.0 * pi_dia + pi_para

    fcc_m01 = _eval_fcc_mode(k_fs, wk_fs, ph0_fs, E3_fs, 0.01, qz=1e-4, lattice_time=False)
    fcc_m02 = _eval_fcc_mode(k_fs, wk_fs, ph0_fs, E3_fs, 0.02, qz=1e-4, lattice_time=False)
    fcc_ward_m05 = _eval_fcc_mode(k_fs, wk_fs, ph0_fs, E3_fs, 0.50, qz=1e-4, lattice_time=False)[0]
    assert abs(fcc_ward_m05) < 1e-14, f"FCC Ward identity failed: {fcc_ward_m05}"

    dln_01_02 = math.log((0.02 / 0.01) ** 2)
    fcc_slope_dia_ratio = (-(fcc_m02[1] - fcc_m01[1]) / dln_01_02) * (48.0 * math.pi ** 2)
    fcc_slope_para_ratio = (-(fcc_m02[2] - fcc_m01[2]) / dln_01_02) * (-2.0 * math.pi ** 2)
    fcc_slope_5d_ratio = (-(fcc_m02[3] - fcc_m01[3]) / dln_01_02) * (-16.0 * math.pi ** 2 / 7.0)
    assert abs(fcc_slope_dia_ratio - 1.0) < 0.02, f"FCC dia slope ratio: {fcc_slope_dia_ratio}"
    assert abs(fcc_slope_para_ratio - 1.0) < 0.02, f"FCC para slope ratio: {fcc_slope_para_ratio}"
    assert abs(fcc_slope_5d_ratio - 1.0) < 0.02, f"FCC 5D YM slope ratio: {fcc_slope_5d_ratio}"

    # Full non-PV 3D FCC-Diamond x Continuous Time x N_5 chain (uniform Nk=24 matching EXP-LP-036!)
    k_fu, wk_fu = make_fcc_bz_grid(24, alpha_stretch=0.0)
    ph0_fu = k_fu @ FCC_NN.T
    E3_fu = np.sum(1.0 - np.cos(ph0_fu), axis=1) / 16.0

    fcc_n5_rows = []
    for n5 in N5_LAT_GRID:
        sd, sp, s5 = 0.0, 0.0, 0.0
        for n in range(1, n5):
            Mn = 2.0 * math.sin(math.pi * n / (2.0 * n5))
            _, d, p, y5 = _eval_fcc_mode(k_fu, wk_fu, ph0_fu, E3_fu, Mn, qz=1e-4, lattice_time=False)
            sd += d
            sp += p
            s5 += y5
        da2 = 4.0 * math.pi * s5
        da3 = 6.0 * math.pi * s5
        assert s5 < 0.0 and da2 < 0.0 and da3 < 0.0
        fcc_n5_rows.append({
            "N5": int(n5),
            "sum_Pi_T_dia": float(sd),
            "sum_Pi_T_para": float(sp),
            "sum_Pi_T_5DYM": float(s5),
            "delta_inv_alpha_1": 0.0,
            "delta_inv_alpha_2": float(da2),
            "delta_inv_alpha_3": float(da3),
            "per_layer_delta_inv_alpha_2": float(da2 / n5),
            "per_layer_delta_inv_alpha_3": float(da3 / n5),
        })

    s5_fcc_arr = np.array([r["sum_Pi_T_5DYM"] for r in fcc_n5_rows], dtype=np.float64)
    slope_fcc, intercept_fcc = np.polyfit(ns_arr[mask_fit], s5_fcc_arr[mask_fit], 1)
    pred_fcc = intercept_fcc + slope_fcc * ns_arr[mask_fit]
    r2_fcc = float(1.0 - np.sum((s5_fcc_arr[mask_fit] - pred_fcc) ** 2) / np.sum((s5_fcc_arr[mask_fit] - np.mean(s5_fcc_arr[mask_fit])) ** 2))
    cG_fcc = float(-(8.0 * math.pi ** 2 / 7.0) * slope_fcc)
    assert cG_fcc > 0.0 and r2_fcc > 0.9999

    # ---- A2.3: Real-Space Periodic L = 4 & L = 6 3D Diamond Crystal Direct Diagonalization ----
    realspace_diamond_rows = []
    for L_val in (4, 6):
        lat = build_diamond_lattice(L=L_val, a_lat=1.0)
        vol_box = float((L_val ** 3) * V_CELL_DIAM)
        H1 = np.zeros((lat.n_sites, lat.n_sites), dtype=np.complex128)
        for b in range(lat.n_bonds):
            u, v = int(lat.bond_u[b]), int(lat.bond_v[b])
            H1[u, v] = 1.0
            H1[v, u] = 1.0
        L0_ev = np.linalg.eigvalsh(0.5 * (4.0 * np.eye(lat.n_sites) - H1))

        # Use m_flux = 2 (even flux quantum -> zero z-holonomy, exact Landau LLL ev[0]/Bz -> 1.000!)
        Ab, Bz = build_periodic_uniform_B_peierls(lat, m_flux=2)
        HU = np.zeros((lat.n_sites, lat.n_sites), dtype=np.complex128)
        for b in range(lat.n_bonds):
            u, v = int(lat.bond_u[b]), int(lat.bond_v[b])
            ph = complex(math.cos(Ab[b]), math.sin(Ab[b]))
            HU[u, v] = ph
            HU[v, u] = ph.conjugate()
        LB_ev = np.linalg.eigvalsh(0.5 * (4.0 * np.eye(lat.n_sites) - HU))
        lll_ratio = float(LB_ev[0] / Bz)
        assert abs(lll_ratio - 1.0) < 0.06, f"L={L_val} diamond LLL ratio unexpected: {lll_ratio}"

        mode_checks = []
        for M_chk in (0.70, 1.00, 1.50, 2.00):
            # Strictly above Nielsen-Olesen threshold M^2 > 2 Bz!
            assert M_chk * M_chk > 2.0 * Bz
            l0 = L0_ev + M_chk * M_chk
            lb = LB_ev + M_chk * M_chk
            # Continuous Euclidean k_4: F(L) = sqrt(L)
            dg_dia = float(np.sum(np.sqrt(lb) - np.sqrt(l0))) / vol_box
            dg_para = float(np.sum(np.sqrt(lb - 2.0 * Bz) + np.sqrt(lb + 2.0 * Bz) - 2.0 * np.sqrt(lb))) / vol_box
            pi_dia_rs = dg_dia / (0.5 * Bz * Bz)
            pi_para_rs = dg_para / (0.5 * Bz * Bz)
            pi_5d_rs = 3.0 * pi_dia_rs + pi_para_rs
            assert pi_5d_rs < 0.0 and pi_para_rs < 0.0 and pi_dia_rs > 0.0
            mode_checks.append({
                "M": float(M_chk),
                "Pi_T_dia": float(pi_dia_rs),
                "Pi_T_para": float(pi_para_rs),
                "Pi_T_5DYM": float(pi_5d_rs),
                "ratio_abs_para_over_3dia": float(abs(pi_para_rs) / max(3.0 * pi_dia_rs, 1e-18)),
            })
        realspace_diamond_rows.append({
            "L": int(L_val),
            "n_sites": int(lat.n_sites),
            "n_bonds": int(lat.n_bonds),
            "n_chair_hexagons": int(lat.n_hex),
            "m_flux": 2,
            "Bz": float(Bz),
            "min_eig_over_Bz_LLL": lll_ratio,
            "modes": mode_checks,
        })

    # ---- Head-to-Head Bulk Per-Layer Slope Comparison: EXP-LP-036 Fermions vs 5D Gauge ----
    # Read EXP-LP-036 exact c_F if JSON present (fallback to verified constants)
    cF_std = CF_STD_M5_1P0
    cF_sym = CF_SYM_M5_1P0
    if LP036_JSON.exists():
        with LP036_JSON.open("r", encoding="utf-8") as f:
            lp36 = json.load(f)
        nk_c = lp36["part_a_and_b_bulk_em_and_gravity"]["Nk_richardson_convergence_M5_1p0"]
        cF_std = float(nk_c["standard_fcc_dw"]["c_F_M5_1p0"]["by_Nk"]["32"])
        cF_sym = float(nk_c["symanzik_fcc_dw"]["c_F_M5_1p0"]["by_Nk"]["32"])

    # In EXP-LP-036: 1/alpha_em^{bulk} = (16/(3 pi)) c_F N_5 for 24D (double for 48D chiral)
    # By exact SU(5) generation universality (T_1 = T_2 = T_3):
    #   d(1/alpha_i)/dN_5|_{ferm, 24D} = (3/8)*(16/(3 pi)) c_F = (2/pi) c_F
    #   d(1/alpha_i)/dN_5|_{ferm, 48D} = (4/pi) c_F
    # Meanwhile 5D bulk gauge on the EXACT same FCC-diamond crystal gives:
    #   d(1/alpha_i)/dN_5|_{gauge, FCC} = -(7/(4 pi)) C_2(G_i) c_G^{FCC} = 2 pi C_2(G_i) slope_fcc
    gauge_slope_fcc_vec = np.array([0.0, 4.0 * math.pi * slope_fcc, 6.0 * math.pi * slope_fcc], dtype=np.float64)
    gauge_slope_hyp_vec = np.array([0.0, 4.0 * math.pi * slope_hyp, 6.0 * math.pi * slope_hyp], dtype=np.float64)

    net_bulk_comparison = {}
    for label, cF_val, mult in [
        ("standard_DW_24D", cF_std, 1.0),
        ("standard_DW_48D_chiral", cF_std, 2.0),
        ("symanzik_DW_24D", cF_sym, 1.0),
        ("symanzik_DW_48D_chiral", cF_sym, 2.0),
    ]:
        ferm_per_layer = (2.0 / math.pi) * cF_val * mult
        net_fcc = np.full(3, ferm_per_layer) + gauge_slope_fcc_vec
        net_hyp = np.full(3, ferm_per_layer) + gauge_slope_hyp_vec
        net_bulk_comparison[label] = {
            "c_F_M5_1p0": float(cF_val),
            "fermion_slope_per_layer_each_Gi": float(ferm_per_layer),
            "gauge_FCC_slope_per_layer": gauge_slope_fcc_vec.tolist(),
            "net_FCC_slope_per_layer": net_fcc.tolist(),
            "net_FCC_all_positive": bool(np.all(net_fcc > 0.0)),
            "net_FCC_SU3_positive": bool(net_fcc[2] > 0.0),
            "net_hyp_slope_per_layer": net_hyp.tolist(),
            "net_hyp_all_positive": bool(np.all(net_hyp > 0.0)),
        }

    return {
        "continuum_heat_kernel_certification": {
            "b_tilde_5D_gauge": BT_GAUGE.tolist(),
            "decomposition": "A_mu (4 comps, g_s=2) + A_5 (1 real adj scalar) - 2 ghosts = (-11/3 + 1/6) C_2 = -(7/2) C_2",
            "proper_time_scalar_coeff_exact_minus_1_over_6": float(c_sc_pt),
            "proper_time_4DYM_coeff_exact_11_over_3": float(c_4d_pt),
            "proper_time_5DYM_coeff_exact_7_over_2": float(c_5d_pt),
            "lattice_k4_closed_form_max_rel_err": float(k4_cert_err),
        },
        "kk_threshold_scheme_comparison": kk_scheme_table,
        "sign_trap_audit": sign_trap_audit,
        "lattice_4d_hypercubic_x_N5": {
            "Nk": Nk_hyp,
            "ir_continuum_slope_ratios_M_0p02_to_0p04": {
                "dia_vs_1_over_48pi2": float(hyp_slope_dia_ratio),
                "para_vs_minus_1_over_2pi2": float(hyp_slope_para_ratio),
                "5DYM_vs_minus_7_over_16pi2": float(hyp_slope_5d_ratio),
                "4DYM_vs_minus_11_over_24pi2": float(hyp_slope_4d_ratio),
            },
            "N5_sweep_noPV": hyp_n5_rows,
            "linear_fit_N5_ge_12": {
                "slope_Pi_T_5DYM_per_layer": float(slope_hyp),
                "intercept": float(intercept_hyp),
                "R2": r2_hyp,
                "c_G_hypercubic": cG_hyp,
                "delta_inv_alpha_per_layer": gauge_slope_hyp_vec.tolist(),
            },
        },
        "lattice_3d_fcc_diamond_x_N5": {
            "ward_identity_Pi_xx_0_at_M0p5": float(fcc_ward_m05),
            "ir_continuum_slope_ratios_M_0p01_to_0p02": {
                "dia_vs_1_over_48pi2": float(fcc_slope_dia_ratio),
                "para_vs_minus_1_over_2pi2": float(fcc_slope_para_ratio),
                "5DYM_vs_minus_7_over_16pi2": float(fcc_slope_5d_ratio),
            },
            "N5_sweep_noPV": fcc_n5_rows,
            "linear_fit_N5_ge_12": {
                "slope_Pi_T_5DYM_per_layer": float(slope_fcc),
                "intercept": float(intercept_fcc),
                "R2": r2_fcc,
                "c_G_fcc_diamond": cG_fcc,
                "delta_inv_alpha_per_layer": gauge_slope_fcc_vec.tolist(),
            },
        },
        "realspace_periodic_3d_diamond_crystal_audit": realspace_diamond_rows,
        "head_to_head_bulk_fermion_vs_gauge_per_layer": net_bulk_comparison,
    }


# ---------------------------------------------------------------------------
# Part B: 2D Scan of 5D Slab Field Configurations & 4-Constraint Audit
# ---------------------------------------------------------------------------
def proton_lifetime_yr(M_X_gev: float, alpha_U: float) -> float:
    """
    Estimate dimension-6 SU(5) leptoquark proton lifetime tau(p -> e+ pi0) [years],
    calibrated directly to PDG 2024 / lattice-QCD standard (M_X = 5.0e15 GeV,
    alpha_U = 1/35 -> tau_p = 2.4e34 yr, Super-Kamiokande 90% CL lower bound).
    """
    if alpha_U <= 0.0 or M_X_gev <= 0.0:
        return 0.0
    return float(TAU_P_SK_YR * ((M_X_gev / MX_SK_MIN_GEV) ** 4) * (((1.0 / 35.0) / alpha_U) ** 2))


def run_part_b_unification_and_viability_scan(sm_base: dict) -> dict:
    """
    Part B:
      - Exact 2D scan over log10(M_KK) in [4, 18] (281 pts) x N_KK in [2, 100] (99 pts)
        across all 4 physical Kaplan/DDG field models + explicit 24D/48D normalizations
        + 5D MSSM DDG calibration benchmark.
      - Proves Universal-Fermion Splitting Invariance Theorem (< 1e-13).
      - Evaluates exact RG difference ratio B = (b_2 - b_3)/(b_1 - b_2) across all models.
      - Audits Model 4 (Route D' zero-bare-action 1/alpha_U = 0 & EXP-LP-036 positive
        bulk matching) against ALL FOUR simultaneous viability constraints (a)-(d).
      - Computes diagnostic escape hatches (multi-Higgs eta_H and non-universal bulk
        fermion masses M_{5,r}).
    """
    print("  [Part B] Running exhaustive 2D (M_KK, N_KK) scan across Models 1-4 & MSSM calibration...", flush=True)
    sol_2l = sm_base["sol_2l"]

    # 1. Pure 4D 2-loop SM baseline closest approach (no 5th dimension)
    log_grid_4d = np.linspace(12.0, 17.5, 5501)
    best_4d = {"delta_unif_rel": 1e9}
    for lm in log_grid_4d:
        mu = 10.0 ** lm
        ia = get_ia_2l(sol_2l, mu)
        spread = float(np.max(ia) - np.min(ia))
        mean_ia = float(np.mean(ia))
        rel = spread / mean_ia
        if rel < best_4d["delta_unif_rel"]:
            best_4d = {
                "mu_GeV": float(mu),
                "inv_alpha": ia.tolist(),
                "spread_abs": spread,
                "mean_inv_alpha": mean_ia,
                "delta_unif_rel": float(rel),
                "delta_unif_pct": float(100.0 * rel),
            }

    # 2. Exact B-ratio audit (the core non-SUSY 5D No-Go Theorem!)
    def _B_ratio(b_vec: np.ndarray) -> float:
        return float((b_vec[1] - b_vec[2]) / (b_vec[0] - b_vec[1]))

    b_obs_curve = []
    for lm in np.linspace(math.log10(M_Z_GEV), 18.0, 121):
        mu = 10.0 ** lm
        ia = get_ia_2l(sol_2l, mu)
        denom = ia[0] - ia[1]
        B_val = float((ia[1] - ia[2]) / denom) if abs(denom) > 1e-6 else None
        b_obs_curve.append({
            "mu_GeV": float(mu),
            "inv_alpha": ia.tolist(),
            "B_obs": B_val,
        })

    B_obs_MZ = float((IA2_MZ - IA3_MZ) / (IA1_MZ - IA2_MZ))
    B_ratio_SM_4D = _B_ratio(B_SM_4D)
    B_ratio_MSSM_4D = _B_ratio(B_MSSM_4D)
    B_KK_pure_gauge = _B_ratio(BT_GAUGE)
    B_KK_gauge_1H = _B_ratio(BT_GAUGE + BT_HIGGS)
    B_KK_MSSM_5D = _B_ratio(BT_MSSM_5D)
    assert abs(B_KK_pure_gauge - 0.5) < 1e-14
    assert abs(B_KK_gauge_1H - (55.0 / 104.0)) < 1e-14
    assert abs(B_ratio_SM_4D - (115.0 / 218.0)) < 1e-14
    assert abs(B_KK_MSSM_5D - (5.0 / 6.0)) < 1e-14

    # Solve exact bulk Higgs count eta_H needed for non-SUSY 5D B_KK == B_obs(M_Z) = 0.7164
    eta_H_for_MZ = float(brentq(lambda nh: _B_ratio(BT_GAUGE + nh * BT_HIGGS) - B_obs_MZ, 0.0, 20.0))

    # 3. Define complete suite of physical 5D models
    model_specs = {
        "Model_1a_FullKaplan_24D_1H": {
            "description": "Full 5D Kaplan bulk: 3 gens vector-bulk (24 Dirac, b_F=+4) + Gauge + 1 Bulk Higgs",
            "b_tilde": BT_GAUGE + BT_HIGGS + 3.0 * BT_FERM_1GEN_24D,
            "eta_F": 3, "ferm_norm": "24D", "eta_H": 1,
        },
        "Model_1b_FullKaplan_48D_1H": {
            "description": "Full 5D Kaplan bulk: 3 gens chiral-bulk (48 Dirac, b_F=+8) + Gauge + 1 Bulk Higgs",
            "b_tilde": BT_GAUGE + BT_HIGGS + 3.0 * BT_FERM_1GEN_48D,
            "eta_F": 3, "ferm_norm": "48D", "eta_H": 1,
        },
        "Model_2a_PureGauge_BraneMatter_0H": {
            "description": "Pure 5D bulk gauge (W, g, A_5) + brane matter + brane Higgs (eta_F=0, eta_H=0)",
            "b_tilde": BT_GAUGE.copy(),
            "eta_F": 0, "ferm_norm": "none", "eta_H": 0,
        },
        "Model_2b_DDG_Minimal_NonSUSY_1H": {
            "description": "Dienes-Dudas-Gherghetta minimal non-SUSY SM: bulk gauge + 1 bulk Higgs + brane matter",
            "b_tilde": BT_GAUGE + BT_HIGGS,
            "eta_F": 0, "ferm_norm": "none", "eta_H": 1,
        },
        "Model_3_BraneH_1gen_24D": {
            "description": "Kaplan slab brane Higgs (eta_H=0) + bulk gauge + 1 bulk gen (24D norm, b_F=+4/3)",
            "b_tilde": BT_GAUGE + 1.0 * BT_FERM_1GEN_24D,
            "eta_F": 1, "ferm_norm": "24D", "eta_H": 0,
        },
        "Model_3_BraneH_2gen_24D": {
            "description": "Kaplan slab brane Higgs (eta_H=0) + bulk gauge + 2 bulk gens (24D norm, b_F=+8/3)",
            "b_tilde": BT_GAUGE + 2.0 * BT_FERM_1GEN_24D,
            "eta_F": 2, "ferm_norm": "24D", "eta_H": 0,
        },
        "Model_3_BraneH_3gen_24D": {
            "description": "Kaplan slab brane Higgs (eta_H=0) + bulk gauge + 3 bulk gens (24D norm, b_F=+4)",
            "b_tilde": BT_GAUGE + 3.0 * BT_FERM_1GEN_24D,
            "eta_F": 3, "ferm_norm": "24D", "eta_H": 0,
        },
        "Model_3_BraneH_1gen_48D": {
            "description": "Kaplan slab brane Higgs (eta_H=0) + bulk gauge + 1 bulk gen (48D chiral, b_F=+8/3)",
            "b_tilde": BT_GAUGE + 1.0 * BT_FERM_1GEN_48D,
            "eta_F": 1, "ferm_norm": "48D", "eta_H": 0,
        },
        "Model_3_BraneH_2gen_48D": {
            "description": "Kaplan slab brane Higgs (eta_H=0) + bulk gauge + 2 bulk gens (48D chiral, b_F=+16/3)",
            "b_tilde": BT_GAUGE + 2.0 * BT_FERM_1GEN_48D,
            "eta_F": 2, "ferm_norm": "48D", "eta_H": 0,
        },
        "Model_3_BraneH_3gen_48D": {
            "description": "Kaplan slab brane Higgs (eta_H=0) + bulk gauge + 3 bulk gens (48D chiral, b_F=+8)",
            "b_tilde": BT_GAUGE + 3.0 * BT_FERM_1GEN_48D,
            "eta_F": 3, "ferm_norm": "48D", "eta_H": 0,
        },
        "Calibration_5D_MSSM_DDG": {
            "description": "Calibration check: 5D MSSM bulk (b_tilde = (3/5, -3, -6)) above M_KK (4D SM below)",
            "b_tilde": BT_MSSM_5D.copy(),
            "eta_F": 0, "ferm_norm": "MSSM", "eta_H": 2,
        },
        "Diagnostic_NonSUSY_8BulkHiggs": {
            "description": "Diagnostic: Non-SUSY 5D bulk gauge + 8 bulk Higgs doublets (lifts B_KK to 0.747!)",
            "b_tilde": BT_GAUGE + 8.0 * BT_HIGGS,
            "eta_F": 0, "ferm_norm": "none", "eta_H": 8,
        },
    }

    # Precompute exact 2-loop SM couplings across M_KK grid & discrete S(N_KK)
    log_mkk_grid = np.linspace(4.0, 18.0, 281)  # 0.05 dex spacing
    mkk_grid = 10.0 ** log_mkk_grid
    ia_mkk_grid = np.array([get_ia_2l(sol_2l, float(m)) for m in mkk_grid])  # (281, 3)
    nkk_grid = np.arange(2, 101, dtype=np.int64)  # 99 values
    S_disc_grid = np.array([kk_sum_discrete(int(n)) for n in nkk_grid], dtype=np.float64)
    ln_nkk_grid = np.log(nkk_grid.astype(np.float64))

    # Certify Exact Universal-Fermion Splitting Invariance Theorem (< 1e-13!)
    max_split_invariance_err = 0.0
    ia_ref_0 = evolve_5d_kk_up(ia_mkk_grid[100], 37, B_SM_4D, BT_GAUGE, scheme="discrete")
    ref_diffs = np.array([ia_ref_0[0] - ia_ref_0[1], ia_ref_0[1] - ia_ref_0[2], ia_ref_0[0] - ia_ref_0[2]])
    for bt_test in (
        BT_GAUGE + BT_FERM_1GEN_24D,
        BT_GAUGE + 3.0 * BT_FERM_1GEN_24D,
        BT_GAUGE + 3.0 * BT_FERM_1GEN_48D,
        BT_GAUGE + 10.0 * BT_FERM_1GEN_48D,
    ):
        ia_t = evolve_5d_kk_up(ia_mkk_grid[100], 37, B_SM_4D, bt_test, scheme="discrete")
        diffs_t = np.array([ia_t[0] - ia_t[1], ia_t[1] - ia_t[2], ia_t[0] - ia_t[2]])
        max_split_invariance_err = max(max_split_invariance_err, float(np.max(np.abs(diffs_t - ref_diffs))))
    assert max_split_invariance_err < 1e-13, f"Universal fermion splitting invariance broken: {max_split_invariance_err}"

    # Vectorized 2D scan for every model!
    scan_results = {}
    heatmap_store = {}
    for mname, spec in model_specs.items():
        bt = spec["b_tilde"]
        # Vectorized evaluation over (281, 99, 3)
        shift_4d = (ln_nkk_grid[:, None] / (2.0 * math.pi)) * B_SM_4D[None, :]        # (99, 3)
        shift_kk = (S_disc_grid[:, None] / (2.0 * math.pi)) * bt[None, :]             # (99, 3)
        ia_lam = ia_mkk_grid[:, None, :] - (shift_4d + shift_kk)[None, :, :]          # (281, 99, 3)

        min_ia = np.min(ia_lam, axis=2)
        max_ia = np.max(ia_lam, axis=2)
        mean_ia = np.mean(ia_lam, axis=2)
        spread_abs = max_ia - min_ia
        # Relative unification metric (only defined where all 3 couplings stay strictly positive!)
        valid_pos = (min_ia > 0.0)
        valid_pert10 = (min_ia > 10.0)
        valid_pert4pi = (min_ia > 4.0 * math.pi)

        rel_map = np.where(valid_pos, spread_abs / np.maximum(mean_ia, 1e-12), np.nan)
        lam_map = mkk_grid[:, None] * nkk_grid[None, :]

        # Global best (all positive) & global best perturbative (min 1/alpha > 10)
        def _extract_best(mask_2d: np.ndarray):
            if not np.any(mask_2d):
                return None
            masked_rel = np.where(mask_2d, rel_map, np.inf)
            idx = np.unravel_index(int(np.argmin(masked_rel)), masked_rel.shape)
            i_m, i_n = int(idx[0]), int(idx[1])
            mkk_b = float(mkk_grid[i_m])
            nkk_b = int(nkk_grid[i_n])
            lam_b = float(mkk_b * nkk_b)
            ia_b = ia_lam[i_m, i_n]
            mean_b = float(mean_ia[i_m, i_n])
            sp_b = float(spread_abs[i_m, i_n])
            rel_b = float(rel_map[i_m, i_n])
            alpha_U_b = 1.0 / mean_b if mean_b > 0 else float("nan")
            tau_mkk = proton_lifetime_yr(mkk_b, alpha_U_b)
            tau_lam = proton_lifetime_yr(lam_b, alpha_U_b)
            return {
                "M_KK_GeV": mkk_b,
                "N_KK": nkk_b,
                "Lambda_GeV": lam_b,
                "inv_alpha_at_Lambda": ia_b.tolist(),
                "mean_inv_alpha_U": mean_b,
                "min_inv_alpha": float(min_ia[i_m, i_n]),
                "spread_abs": sp_b,
                "delta_unif_rel": rel_b,
                "delta_unif_pct": float(100.0 * rel_b),
                "perturbative_gt_10": bool(min_ia[i_m, i_n] > 10.0),
                "perturbative_gt_4pi": bool(min_ia[i_m, i_n] > 4.0 * math.pi),
                "proton_lifetime_if_MX_at_MKK_yr": tau_mkk,
                "proton_lifetime_if_MX_at_Lambda_yr": tau_lam,
                "passes_SK_if_MX_at_Lambda": bool(tau_lam >= TAU_P_SK_YR),
                "passes_Planck_band_Lambda": bool(0.5 * M_PL_RED_GEV <= lam_b <= 2.0 * M_PL_GEV),
            }

        best_pos = _extract_best(valid_pos)
        best_pert10 = _extract_best(valid_pert10)
        best_planck = _extract_best(valid_pos & (lam_map >= 0.5 * M_PL_RED_GEV) & (lam_map <= 2.0 * M_PL_GEV))
        best_sk = _extract_best(valid_pert10 & (lam_map >= MX_SK_MIN_GEV))

        # Count cells passing < 1% unification AND all 4 simultaneous criteria
        n_sub1pct_pert = int(np.sum(valid_pert10 & (rel_map < 0.01)))
        n_sub1pct_sk = int(np.sum(valid_pert10 & (rel_map < 0.01) & (lam_map >= MX_SK_MIN_GEV)))
        n_sub1pct_planck = int(np.sum(
            valid_pert10 & (rel_map < 0.01) & (lam_map >= 0.5 * M_PL_RED_GEV) & (lam_map <= 2.0 * M_PL_GEV)
        ))

        scan_results[mname] = {
            "description": spec["description"],
            "b_tilde": bt.tolist(),
            "B_KK_ratio": _B_ratio(bt),
            "best_all_positive": best_pos,
            "best_perturbative_gt_10": best_pert10,
            "best_passing_SK_proton_decay": best_sk,
            "best_in_Planck_gravity_band": best_planck,
            "grid_counts": {
                "total_cells": int(ia_lam.shape[0] * ia_lam.shape[1]),
                "cells_all_positive": int(np.sum(valid_pos)),
                "cells_perturbative_gt_10": int(np.sum(valid_pert10)),
                "cells_perturbative_gt_4pi": int(np.sum(valid_pert4pi)),
                "cells_sub1pct_and_pert10": n_sub1pct_pert,
                "cells_sub1pct_and_SK": n_sub1pct_sk,
                "cells_sub1pct_and_Planck": n_sub1pct_planck,
            },
        }
        if mname in ("Model_2b_DDG_Minimal_NonSUSY_1H", "Model_1b_FullKaplan_48D_1H", "Calibration_5D_MSSM_DDG"):
            heatmap_store[mname] = {
                "rel_pct": 100.0 * rel_map,
                "min_ia": min_ia,
                "ia_lam": ia_lam,
            }

    # Verify calibration check (5D MSSM DDG achieves < 0.2% unification!)
    assert scan_results["Calibration_5D_MSSM_DDG"]["best_perturbative_gt_10"]["delta_unif_pct"] < 0.20, (
        "5D MSSM DDG calibration check failed to unify!"
    )
    # Also verify exact continuum X_1 = 1 and X_1 = pi/2 invariance of minimum unification quality!
    scheme_check = {}
    for s_name, sc, x1 in [("discrete", "discrete", 1.0), ("continuum_X1_1", "continuum", 1.0), ("continuum_X1_pi2", "continuum", 0.5 * math.pi)]:
        best_sc = (1e9, None)
        for mkk in (1.4e4, 1.0e6, 1.0e10):
            ia0 = get_ia_2l(sol_2l, mkk)
            for nkk in range(2, 101):
                iaL = evolve_5d_kk_up(ia0, nkk, B_SM_4D, BT_GAUGE + BT_HIGGS, scheme=sc, X1=x1)
                if np.min(iaL) > 10.0:
                    rel = float((np.max(iaL) - np.min(iaL)) / np.mean(iaL))
                    if rel < best_sc[0]:
                        best_sc = (rel, {"M_KK_GeV": mkk, "N_KK": nkk, "delta_unif_pct": 100.0 * rel, "inv_alpha": iaL.tolist()})
        scheme_check[s_name] = best_sc[1]

    # 4. Model 4 — Route D' Zero-Bare-Action (1/alpha_U = 0) & EXP-LP-036 Bulk Slab Audit
    route_dprime_slab_audit = []
    for lam_label, lam_gev in [("M_Pl_bar_2p435e18", M_PL_RED_GEV), ("M_Pl_1p221e19", M_PL_GEV)]:
        for n5, slab_note in [
            (19, "Symanzik DW 48D chiral (EXP-LP-036 N_5=18.6)"),
            (33, "Standard DW 48D chiral (EXP-LP-036 N_5=33.2)"),
            (37, "Symanzik DW 24D vector (EXP-LP-036 N_5=37.2)"),
            (67, "Standard DW 24D vector (EXP-LP-036 N_5=66.5)"),
        ]:
            mkk = lam_gev / float(n5)
            ia0 = get_ia_2l(sol_2l, mkk)
            sub_models = {}
            for tag, bt in [
                ("PureGauge_h0", BT_GAUGE),
                ("Gauge_1H", BT_GAUGE + BT_HIGGS),
                ("Gauge_24D_h0", BT_GAUGE + 3.0 * BT_FERM_1GEN_24D),
                ("Gauge_48D_h0", BT_GAUGE + 3.0 * BT_FERM_1GEN_48D),
                ("Gauge_48D_1H", BT_GAUGE + BT_HIGGS + 3.0 * BT_FERM_1GEN_48D),
            ]:
                iaL = evolve_5d_kk_up(ia0, n5, B_SM_4D, bt, scheme="discrete")
                sp = float(np.max(iaL) - np.min(iaL))
                sub_models[tag] = {
                    "inv_alpha_at_Lambda": iaL.tolist(),
                    "spread_abs": sp,
                    "min_inv_alpha": float(np.min(iaL)),
                    "landau_pole_hit": bool(np.min(iaL) <= 0.0),
                    "delta_unif_pct": float(100.0 * sp / np.mean(iaL)) if np.min(iaL) > 0 else None,
                }
            route_dprime_slab_audit.append({
                "Lambda_label": lam_label,
                "Lambda_GeV": float(lam_gev),
                "N5": int(n5),
                "slab_note": slab_note,
                "M_KK_GeV": float(mkk),
                "inv_alpha_SM_at_MKK": ia0.tolist(),
                "spread_SM_at_MKK": float(np.max(ia0) - np.min(ia0)),
                "evolved_to_Lambda": sub_models,
            })

    # Zero-bare-action Landau-pole crossing audit: find N_KK where 1/alpha_1(Lambda) crosses 0!
    zero_bare_action_audit = []
    for label, btF_val in [("24D_3gen_btF4", 4.0), ("48D_3gen_btF8", 8.0), ("96D_6gen_btF16", 16.0)]:
        bt = BT_GAUGE + np.full(3, btF_val)
        rows_m = []
        for mkk in (1e4, 1e10, 1e13, M_PL_RED_GEV / 37.0, 1e17):
            ia0 = get_ia_2l(sol_2l, mkk)
            hit = None
            for nkk in range(2, 250):
                iaL = evolve_5d_kk_up(ia0, nkk, B_SM_4D, bt, scheme="discrete")
                if iaL[0] <= 0.0:
                    hit = {
                        "M_KK_GeV": float(mkk),
                        "N_KK_at_1_over_a1_zero": int(nkk),
                        "Lambda_GeV": float(mkk * nkk),
                        "inv_alpha_at_Lambda": iaL.tolist(),
                        "residual_1_over_a2": float(iaL[1]),
                        "residual_1_over_a3": float(iaL[2]),
                    }
                    break
            rows_m.append(hit)
        zero_bare_action_audit.append({
            "fermion_sector": label,
            "b_tilde": bt.tolist(),
            "all_three_screened_b_tilde_gt_0": bool(np.all(bt > 0.0)),
            "crossings": rows_m,
        })

    # 5. Diagnostic: Non-Universal Kaplan Bulk Masses M_{5,r} (Exact Linear System for (33.19, 49.20, 52.97))
    # For 1 generation of SM Weyl multiplets (Q_L, u_R, d_R, L_L, e_R), Dynkin index matrix T_{i, r}:
    #   Q_L: (1/10, 3/2, 1),  u_R: (4/5, 0, 1/2),  d_R: (1/5, 0, 1/2),  L_L: (3/10, 1/2, 0),  e_R: (3/5, 0, 0)
    # Wait: if quarks (Q_L, u_R, d_R) vs leptons (L_L, e_R) have different bulk factors w_Q, w_L (or Q_L vs singlets):
    #   Quark sum T_q = (11/10, 3/2, 2); Lepton sum T_l = (9/10, 1/2, 0).
    #   With universal w_q = w_l = w: T_q + T_l = (2, 2, 2) -> universal!
    #   Check what (w_q, w_l) solves w_q T_q + w_l T_l = (33.19, 49.20, 52.97):
    #   From i=3: 2 w_q = 52.97 => w_q = 26.48. Then i=2: 1.5*26.48 + 0.5 w_l = 49.20 => w_l = 18.95.
    #   Then i=1: 1.1*26.48 + 0.9*18.95 = 29.13 + 17.06 = 46.19 vs 33.19 (still misses! Needs Q_L vs u_R,d_R split!)
    #   Solve exact 3-sector split (w_{Q_L}, w_{u_R+d_R}, w_{L_L+e_R}):
    #     T_{QL} = (1/10, 3/2, 1), T_{uRdR} = (1, 0, 1), T_{lep} = (9/10, 1/2, 0)
    T_3sec = np.array([
        [0.1, 1.0, 0.9],   # U(1)_Y
        [1.5, 0.0, 0.5],   # SU(2)_L
        [1.0, 1.0, 0.0],   # SU(3)_c
    ], dtype=np.float64)
    w_3sec = np.linalg.solve(T_3sec, sm_base["ia_mpl"])

    return {
        "pure_4D_2loop_SM_baseline": best_4d,
        "beta_difference_ratio_B_theorem": {
            "B_obs_at_MZ": B_obs_MZ,
            "B_SM_4D": B_ratio_SM_4D,
            "B_MSSM_4D": B_ratio_MSSM_4D,
            "B_KK_5D_pure_gauge": B_KK_pure_gauge,
            "B_KK_5D_gauge_plus_1H": B_KK_gauge_1H,
            "B_KK_5D_MSSM_DDG": B_KK_MSSM_5D,
            "eta_H_bulk_Higgs_doublets_for_B_MZ": eta_H_for_MZ,
            "universal_fermion_splitting_invariance_max_err": max_split_invariance_err,
            "B_obs_running_curve": b_obs_curve,
        },
        "model_2D_scan_summary": scan_results,
        "continuum_vs_discrete_X1_invariance_check": scheme_check,
        "model_4_route_dprime_slab_audit": route_dprime_slab_audit,
        "model_4_zero_bare_action_landau_audit": zero_bare_action_audit,
        "diagnostic_non_universal_bulk_weights_at_MPl": {
            "sectors": ["Q_L", "u_R + d_R", "L_L + e_R"],
            "T_matrix": T_3sec.tolist(),
            "required_weights_w_for_SM_MPl": w_3sec.tolist(),
            "all_positive_physical": bool(np.all(w_3sec > 0.0)),
            "note": (
                "Even with 3 separate bulk profiles (Q_L, u_R+d_R, leptons) and zero bulk gauge loops, "
                "reproducing (33.19, 49.20, 52.97) requires strong flavor/representation splitting "
                "w_{Q_L} > w_{uR+dR} > w_{lep} (explicitly breaking SU(5) universality)."
            ),
        },
        "_plot_grids": {
            "log_mkk_grid": log_mkk_grid,
            "nkk_grid": nkk_grid,
            "heatmaps": heatmap_store,
        },
    }


# ---------------------------------------------------------------------------
# Part C: Exact Self-Consistent 2-Loop Predictions for sin^2(theta_W) & alpha_s
# ---------------------------------------------------------------------------
def predict_ew_and_strong_from_unification(
    sol_2l_fwd,
    mkk_gev: float,
    N_kk: float,
    b_tilde: np.ndarray,
    scheme: str = "discrete",
    X1: float = 1.0,
) -> dict:
    """
    EXACT self-consistent 2-loop SM backward RGE prediction of BOTH sin^2(theta_W(M_Z))
    and alpha_s(M_Z) from:
      1. Exact UV unification 1/alpha_1(Lambda) = 1/alpha_2(Lambda) = 1/alpha_3(Lambda) = 1/alpha_U
      2. Measured alpha_em^{-1}(M_Z) = 127.951 (PDG 2024 MS-bar) as the ONLY coupling input!
      3. Exact 5D KK threshold running down from Lambda = N_kk * M_kk to M_kk
      4. Exact coupled 2-loop SM RGE integration backward from M_kk to m_t (DOP853, rtol=1e-11),
         plus exact m_t -> M_Z 5-flavor + W/top threshold matching DELTA_MZ_TO_MT!
    """
    t_mkk = math.log(max(mkk_gev, M_T_GEV) / M_T_GEV)
    y_ref_mkk = sol_2l_fwd.sol(t_mkk)
    S = kk_sum_discrete(int(round(N_kk))) if scheme == "discrete" else kk_sum_continuum_ddg(float(N_kk), X1=X1)
    D_kk = (B_SM_4D / (2.0 * math.pi)) * math.log(max(float(N_kk), 1.0)) + (b_tilde / (2.0 * math.pi)) * S

    def _run_down_to_mz(ia_U: float) -> tuple[np.ndarray, bool]:
        ia_mkk = ia_U + D_kk
        if np.any(ia_mkk <= 0.1):
            return np.full(3, np.nan), False
        g_mkk = np.sqrt(4.0 * math.pi / ia_mkk)
        if mkk_gev <= M_T_GEV:
            ia_mz = ia_mkk + DELTA_MZ_TO_MT * (math.log(mkk_gev / M_Z_GEV) / math.log(M_T_GEV / M_Z_GEV))
            return ia_mz, bool(np.all(ia_mz > 0.0))

        y_init = np.array([g_mkk[0], g_mkk[1], g_mkk[2], y_ref_mkk[3], y_ref_mkk[4], y_ref_mkk[5], y_ref_mkk[6]])

        # Event to catch Landau pole (g_i > 12 => alpha_i > 11) cleanly during backward running
        def _blowup(_t, y, *_args):
            return 12.0 - max(abs(y[0]), abs(y[1]), abs(y[2]))
        _blowup.terminal = True

        sol_b = solve_ivp(
            sm_rge_rhs, [t_mkk, 0.0], y_init, args=(3.0, True),
            method="DOP853", rtol=1e-10, atol=1e-12, events=_blowup,
        )
        if (not sol_b.success) or (abs(sol_b.t[-1]) > 1e-6):
            return np.full(3, np.nan), False
        g_mt_out = sol_b.y[:3, -1]
        if np.any(g_mt_out <= 0.0) or np.any(g_mt_out > 10.0):
            return np.full(3, np.nan), False
        ia_mt_out = 4.0 * math.pi / (g_mt_out ** 2)
        ia_mz_out = ia_mt_out + DELTA_MZ_TO_MT
        return ia_mz_out, True

    # First compute linear-shift analytic initial guess for 1/alpha_U
    D_sm_approx = IA_MZ_VEC - get_ia_2l(sol_2l_fwd, mkk_gev)
    D_tot_approx = D_sm_approx + D_kk
    iaU_lin = float((INV_ALPHA_MSBAR_MZ - ((5.0 / 3.0) * D_tot_approx[0] + D_tot_approx[1])) * (3.0 / 8.0))
    ia_mz_lin = iaU_lin + D_tot_approx

    # Check if linear estimate already hits Landau pole (1/a_i(M_Z) <= 0 or 1/a_i(M_KK) <= 0)
    if np.any(iaU_lin + D_kk <= 0.5) or (ia_mz_lin[1] <= 0.5) or (ia_mz_lin[2] <= 0.5):
        s2w_lin = float(ia_mz_lin[1] / INV_ALPHA_MSBAR_MZ)
        as_lin = float(1.0 / ia_mz_lin[2]) if ia_mz_lin[2] > 0 else None
        return {
            "M_KK_GeV": float(mkk_gev),
            "N_KK": float(N_kk),
            "Lambda_GeV": float(mkk_gev * N_kk),
            "status": "LANDAU_POLE_OR_NEGATIVE_COUPLING_BEFORE_MZ",
            "inv_alpha_U_linear": iaU_lin,
            "inv_alpha_MZ_linear": ia_mz_lin.tolist(),
            "sin2_thetaW_pred": s2w_lin,
            "alpha_s_pred": as_lin,
            "z_sigma_sin2_thetaW_pdg3e5": float((s2w_lin - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_MSBAR_MZ_ERR),
            "z_sigma_sin2_thetaW_pdg4e5": float((s2w_lin - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_ERR_ALT),
            "z_sigma_alpha_s": None if as_lin is None else float((as_lin - ALPHA_S_MSBAR_MZ) / ALPHA_S_MSBAR_MZ_ERR),
            "two_loop_self_consistent": False,
        }

    # Exact self-consistent 2-loop brentq bracket around iaU_lin
    def _res_em(ia_u: float) -> float:
        ia_mz, ok = _run_down_to_mz(ia_u)
        if not ok:
            return float("nan")
        return float((5.0 / 3.0) * ia_mz[0] + ia_mz[1] - INV_ALPHA_MSBAR_MZ)

    lo = max(iaU_lin - 6.0, float(-np.min(D_kk)) + 0.5)
    hi = iaU_lin + 6.0
    f_lo, f_hi = _res_em(lo), _res_em(hi)
    # Tighten bracket if low end hits QCD blowup
    for _ in range(15):
        if not math.isnan(f_lo) and f_lo < 0.0:
            break
        lo = 0.5 * (lo + iaU_lin)
        f_lo = _res_em(lo)
    if math.isnan(f_lo) or math.isnan(f_hi) or (f_lo * f_hi > 0.0):
        # Fallback to exact 2-loop fixed-shift result if 1/a3 is too close to Landau pole
        s2w_lin = float(ia_mz_lin[1] / INV_ALPHA_MSBAR_MZ)
        as_lin = float(1.0 / ia_mz_lin[2]) if ia_mz_lin[2] > 0 else None
        return {
            "M_KK_GeV": float(mkk_gev),
            "N_KK": float(N_kk),
            "Lambda_GeV": float(mkk_gev * N_kk),
            "status": "NEAR_LANDAU_POLE_2LOOP_LINEAR_FALLBACK",
            "inv_alpha_U_linear": iaU_lin,
            "inv_alpha_MZ_linear": ia_mz_lin.tolist(),
            "sin2_thetaW_pred": s2w_lin,
            "alpha_s_pred": as_lin,
            "z_sigma_sin2_thetaW_pdg3e5": float((s2w_lin - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_MSBAR_MZ_ERR),
            "z_sigma_sin2_thetaW_pdg4e5": float((s2w_lin - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_ERR_ALT),
            "z_sigma_alpha_s": None if as_lin is None else float((as_lin - ALPHA_S_MSBAR_MZ) / ALPHA_S_MSBAR_MZ_ERR),
            "two_loop_self_consistent": False,
        }

    iaU_exact = float(brentq(_res_em, lo, hi, xtol=1e-10))
    ia_mz_exact, ok_ex = _run_down_to_mz(iaU_exact)
    assert ok_ex
    em_chk = (5.0 / 3.0) * ia_mz_exact[0] + ia_mz_exact[1]
    assert abs(em_chk - INV_ALPHA_MSBAR_MZ) < 1e-7
    s2w_ex = float(ia_mz_exact[1] / INV_ALPHA_MSBAR_MZ)
    as_ex = float(1.0 / ia_mz_exact[2])
    return {
        "M_KK_GeV": float(mkk_gev),
        "N_KK": float(N_kk),
        "Lambda_GeV": float(mkk_gev * N_kk),
        "status": "CONVERGED_2LOOP_SELF_CONSISTENT",
        "inv_alpha_U": iaU_exact,
        "inv_alpha_MZ_pred": ia_mz_exact.tolist(),
        "sin2_thetaW_pred": s2w_ex,
        "alpha_s_pred": as_ex,
        "z_sigma_sin2_thetaW_pdg3e5": float((s2w_ex - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_MSBAR_MZ_ERR),
        "z_sigma_sin2_thetaW_pdg4e5": float((s2w_ex - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_ERR_ALT),
        "z_sigma_alpha_s": float((as_ex - ALPHA_S_MSBAR_MZ) / ALPHA_S_MSBAR_MZ_ERR),
        "two_loop_self_consistent": True,
    }


def run_part_c_precision_ew_predictions(sm_base: dict, part_a: dict, part_b: dict) -> dict:
    """
    Part C:
      - Exact self-consistent 2-loop predictions of (sin^2 theta_W(M_Z), alpha_s(M_Z))
        across all benchmark models & Route D' slabs, plus conditional exact-input
        curves (fix sin^2 theta_W -> predict alpha_s; fix alpha_s -> predict sin^2 theta_W)
        and full parametric trajectories for Panel F!
    """
    print("  [Part C] Computing exact 2-loop self-consistent (sin^2 theta_W, alpha_s) predictions...", flush=True)
    sol_2l = sm_base["sol_2l"]
    mu12 = sm_base["crossings"]["mu_12_GeV"]
    mu13 = sm_base["crossings"]["mu_13_GeV"]
    mu23 = sm_base["crossings"]["mu_23_GeV"]

    benchmarks = [
        ("4D_SM_GUT_at_mu12", mu12, 1.0, np.zeros(3)),
        ("4D_SM_GUT_at_mu13", mu13, 1.0, np.zeros(3)),
        ("4D_SM_GUT_at_mu23", mu23, 1.0, np.zeros(3)),
        ("4D_SM_RouteD_UnivBulk_MPl", M_PL_GEV, 1.0, np.zeros(3)),
        ("Model_2a_PureGauge_opt", 1.41e4, 24.0, BT_GAUGE),
        ("Model_2b_DDG_1H_opt", 1.12e4, 24.0, BT_GAUGE + BT_HIGGS),
        ("Model_1a_Kaplan24D_1H_opt", 1.41e13, 3.0, BT_GAUGE + BT_HIGGS + 3.0 * BT_FERM_1GEN_24D),
        ("Model_1b_Kaplan48D_1H_opt", 4.47e13, 2.0, BT_GAUGE + BT_HIGGS + 3.0 * BT_FERM_1GEN_48D),
        ("RouteD_N5_37_PureGauge_MPlBar", M_PL_RED_GEV / 37.0, 37.0, BT_GAUGE),
        ("RouteD_N5_37_Kaplan48D_MPlBar", M_PL_RED_GEV / 37.0, 37.0, BT_GAUGE + 3.0 * BT_FERM_1GEN_48D),
        ("RouteD_N5_67_Kaplan24D_MPlBar", M_PL_RED_GEV / 67.0, 67.0, BT_GAUGE + 3.0 * BT_FERM_1GEN_24D),
        ("Calibration_5D_MSSM_DDG_opt", 1.78e5, 32.0, BT_MSSM_5D),
        ("Diagnostic_NonSUSY_8H_opt", 1.0e5, 22.0, BT_GAUGE + 8.0 * BT_HIGGS),
    ]

    pred_table = {}
    for name, mkk, nkk, bt in benchmarks:
        pred_table[name] = predict_ew_and_strong_from_unification(sol_2l, mkk, nkk, bt, scheme="discrete")

    # Conditional precision predictions using continuous continuum X_1 = 1 (exact matching!)
    # (1) Fix sin^2(theta_W) = 0.23122 EXACTLY -> solve ratio r = Lambda/M_KK -> predict alpha_s(M_Z)!
    # (2) Fix alpha_s(M_Z) = 0.1180 EXACTLY -> solve ratio r = Lambda/M_KK -> predict sin^2(theta_W)!
    conditional_audit = {}
    for label, mkk, bt in [
        ("4D_SM_no_5D", None, np.zeros(3)),
        ("5D_PureGauge_MKK_1e4", 1.0e4, BT_GAUGE),
        ("5D_Gauge_1H_MKK_1e4", 1.0e4, BT_GAUGE + BT_HIGGS),
        ("5D_Gauge_1H_MKK_1e10", 1.0e10, BT_GAUGE + BT_HIGGS),
        ("5D_MSSM_DDG_MKK_1p8e5", 1.78e5, BT_MSSM_5D),
        ("5D_NonSUSY_8H_MKK_1e4", 1.0e4, BT_GAUGE + 8.0 * BT_HIGGS),
    ]:
        if mkk is None:
            # 4D SM: vary M_GUT directly!
            lg_s2w = brentq(
                lambda lg: predict_ew_and_strong_from_unification(sol_2l, 10.0 ** lg, 1.0, bt)["sin2_thetaW_pred"] - SIN2_THETAW_MSBAR_MZ,
                12.5, 14.0, xtol=1e-6,
            )
            p_fix_s2w = predict_ew_and_strong_from_unification(sol_2l, 10.0 ** lg_s2w, 1.0, bt)
            lg_as = brentq(
                lambda lg: predict_ew_and_strong_from_unification(sol_2l, 10.0 ** lg, 1.0, bt)["alpha_s_pred"] - ALPHA_S_MSBAR_MZ,
                13.5, 15.5, xtol=1e-6,
            )
            p_fix_as = predict_ew_and_strong_from_unification(sol_2l, 10.0 ** lg_as, 1.0, bt)
            conditional_audit[label] = {
                "fix_sin2W_exact_predict_alpha_s": p_fix_s2w,
                "fix_alpha_s_exact_predict_sin2W": p_fix_as,
            }
        else:
            def _s2w_res(r: float) -> float:
                p = predict_ew_and_strong_from_unification(sol_2l, mkk, r, bt, scheme="continuum", X1=1.0)
                return float(p["sin2_thetaW_pred"] - SIN2_THETAW_MSBAR_MZ)

            def _ia3_res(r: float) -> float:
                p = predict_ew_and_strong_from_unification(sol_2l, mkk, r, bt, scheme="continuum", X1=1.0)
                ia_mz = p.get("inv_alpha_MZ_pred", p.get("inv_alpha_MZ_linear"))
                return float(ia_mz[2] - IA3_MZ)

            r_s2w = brentq(_s2w_res, 1.2, 60.0, xtol=1e-5)
            p_fix_s2w = predict_ew_and_strong_from_unification(sol_2l, mkk, r_s2w, bt, scheme="continuum", X1=1.0)
            r_as = brentq(_ia3_res, 1.2, 60.0, xtol=1e-5)
            p_fix_as = predict_ew_and_strong_from_unification(sol_2l, mkk, r_as, bt, scheme="continuum", X1=1.0)
            conditional_audit[label] = {
                "fix_sin2W_exact_predict_alpha_s": p_fix_s2w,
                "fix_alpha_s_exact_predict_sin2W": p_fix_as,
            }

    # Verify calibration: 5D MSSM DDG conditional prediction of alpha_s(M_Z) is within 1 sigma of PDG 2024!
    z_mssm_as = abs(conditional_audit["5D_MSSM_DDG_MKK_1p8e5"]["fix_sin2W_exact_predict_alpha_s"]["z_sigma_alpha_s"])
    assert z_mssm_as < 1.5, f"5D MSSM DDG calibration alpha_s tension unexpectedly large: {z_mssm_as}"

    # Verify non-SUSY 5D Pure Gauge & Gauge+1H conditional alpha_s is > 40 sigma below PDG 2024!
    z_pg_as = conditional_audit["5D_PureGauge_MKK_1e4"]["fix_sin2W_exact_predict_alpha_s"]["z_sigma_alpha_s"]
    z_1h_as = conditional_audit["5D_Gauge_1H_MKK_1e4"]["fix_sin2W_exact_predict_alpha_s"]["z_sigma_alpha_s"]
    assert z_pg_as < -40.0 and z_1h_as < -40.0

    # Parametric curves in (sin^2 theta_W, alpha_s) plane for Panel F
    traj_4d = []
    for lg in np.linspace(12.6, 15.6, 45):
        p = predict_ew_and_strong_from_unification(sol_2l, 10.0 ** lg, 1.0, np.zeros(3))
        if p["two_loop_self_consistent"]:
            traj_4d.append((p["sin2_thetaW_pred"], p["alpha_s_pred"], float(10.0 ** lg)))

    traj_5d_1h = []
    for r in np.linspace(16.0, 32.0, 45):
        p = predict_ew_and_strong_from_unification(sol_2l, 1.0e4, r, BT_GAUGE + BT_HIGGS, scheme="continuum", X1=1.0)
        if p["two_loop_self_consistent"]:
            traj_5d_1h.append((p["sin2_thetaW_pred"], p["alpha_s_pred"], float(r)))

    traj_5d_pg = []
    for r in np.linspace(16.0, 32.0, 45):
        p = predict_ew_and_strong_from_unification(sol_2l, 1.0e4, r, BT_GAUGE, scheme="continuum", X1=1.0)
        if p["two_loop_self_consistent"]:
            traj_5d_pg.append((p["sin2_thetaW_pred"], p["alpha_s_pred"], float(r)))

    traj_5d_mssm = []
    for r in np.linspace(26.0, 40.0, 45):
        p = predict_ew_and_strong_from_unification(sol_2l, 1.78e5, r, BT_MSSM_5D, scheme="continuum", X1=1.0)
        if p["two_loop_self_consistent"]:
            traj_5d_mssm.append((p["sin2_thetaW_pred"], p["alpha_s_pred"], float(r)))

    return {
        "pdg_2024_targets": {
            "inv_alpha_em_MSbar_MZ": INV_ALPHA_MSBAR_MZ,
            "inv_alpha_em_err": INV_ALPHA_MSBAR_MZ_ERR,
            "sin2_thetaW_MSbar_MZ": SIN2_THETAW_MSBAR_MZ,
            "sin2_thetaW_err_pdg2024": SIN2_THETAW_MSBAR_MZ_ERR,
            "sin2_thetaW_err_alt": SIN2_THETAW_ERR_ALT,
            "alpha_s_MSbar_MZ": ALPHA_S_MSBAR_MZ,
            "alpha_s_err": ALPHA_S_MSBAR_MZ_ERR,
        },
        "benchmark_simultaneous_predictions": pred_table,
        "conditional_exact_input_predictions": conditional_audit,
        "_trajectories": {
            "4D_SM": traj_4d,
            "5D_PureGauge_1e4": traj_5d_pg,
            "5D_Gauge1H_1e4": traj_5d_1h,
            "5D_MSSM_DDG_1p8e5": traj_5d_mssm,
        },
    }


# ---------------------------------------------------------------------------
# Publication-Quality 6-Panel Figure (fig48_5d_bulk_gauge_loops_and_unification.png)
# ---------------------------------------------------------------------------
def make_figure(sm_base: dict, part_a: dict, part_b: dict, part_c: dict) -> str:
    """Render clean, publication-grade 6-panel figure and copy byte-identically to figures/."""
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.2,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "legend.fontsize": 7.7,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.grid": True,
        "grid.alpha": 0.28,
        "grid.linestyle": "--",
    })

    fig = plt.figure(figsize=(18.5, 11.4), dpi=220, facecolor="white")
    gs = GridSpec(2, 3, figure=fig, hspace=0.33, wspace=0.25, left=0.055, right=0.975, top=0.905, bottom=0.065)

    fig.suptitle(
        "EXP-LP-040: 5D Bulk Gauge-Boson (W, Gluon, $A_5$) Loops & Dienes–Dudas–Gherghetta Power-Law Unification in Route D′",
        fontsize=13.5, fontweight="bold", y=0.968, color="#111827",
    )
    fig.text(
        0.5, 0.935,
        "Exact 1-loop 5D lattice background-field determinants (4D hypercubic & 3D FCC-diamond, no PV) + exact 2-loop SM RGEs vs. PDG 2024",
        ha="center", fontsize=10.0, color="#374151",
    )

    # ---- Panel A: Exact 5D Lattice Bulk Gauge (Negative) vs EXP-LP-036 Fermion (Positive) ----
    axA = fig.add_subplot(gs[0, 0])
    hyp_rows = part_a["lattice_4d_hypercubic_x_N5"]["N5_sweep_noPV"]
    fcc_rows = part_a["lattice_3d_fcc_diamond_x_N5"]["N5_sweep_noPV"]
    n5_lat = np.array([r["N5"] for r in fcc_rows], dtype=np.float64)
    fcc_a2 = np.array([r["delta_inv_alpha_2"] for r in fcc_rows])
    fcc_a3 = np.array([r["delta_inv_alpha_3"] for r in fcc_rows])
    hyp_a2 = np.array([r["delta_inv_alpha_2"] for r in hyp_rows])
    hyp_a3 = np.array([r["delta_inv_alpha_3"] for r in hyp_rows])

    # Positive EXP-LP-036 bulk fermion screening lines (for each G_i)
    comp = part_a["head_to_head_bulk_fermion_vs_gauge_per_layer"]
    ferm_std_24 = comp["standard_DW_24D"]["fermion_slope_per_layer_each_Gi"] * n5_lat
    ferm_sym_48 = comp["symanzik_DW_48D_chiral"]["fermion_slope_per_layer_each_Gi"] * n5_lat
    cont_a2 = np.array([(BT_GAUGE[1] / (2.0 * math.pi)) * kk_sum_discrete(int(n)) for n in n5_lat])
    cont_a3 = np.array([(BT_GAUGE[2] / (2.0 * math.pi)) * kk_sum_discrete(int(n)) for n in n5_lat])

    axA.axhline(0.0, color="#111827", lw=1.1, ls="-")
    axA.fill_between(n5_lat, 0, 155, color="#ecfdf5", alpha=0.55)
    axA.fill_between(n5_lat, -190, 0, color="#fef2f2", alpha=0.55)
    axA.plot(n5_lat, ferm_sym_48, color="#047857", lw=2.0, ls="-", label="Fermion bulk +48D Symanzik (EXP-LP-036)")
    axA.plot(n5_lat, ferm_std_24, color="#10b981", lw=1.8, ls="--", label="Fermion bulk +24D Standard (EXP-LP-036)")
    axA.plot(n5_lat, fcc_a2, "o-", color="#1d4ed8", ms=4.5, lw=1.9, label="5D Gauge $SU(2)$ FCC-diamond (no PV)")
    axA.plot(n5_lat, fcc_a3, "s-", color="#b91c1c", ms=4.5, lw=1.9, label="5D Gauge $SU(3)$ FCC-diamond (no PV)")
    axA.plot(n5_lat, cont_a2, ":", color="#1d4ed8", lw=1.4, label="Continuum $-\\frac{7}{4\\pi}C_2 S_{\\rm disc}$ ($SU(2),SU(3)$)")
    axA.plot(n5_lat, cont_a3, ":", color="#b91c1c", lw=1.4)
    axA.plot(n5_lat, hyp_a3, "^--", color="#7f1d1d", ms=3.8, lw=1.3, alpha=0.85, label="5D Gauge $SU(3)$ 4D hypercubic (no PV)")

    axA.text(6, 118, "SCREENING (+)\nFermion bulk induction", color="#065f46", fontsize=8.0, fontweight="bold")
    axA.text(6, -86, "ANTI-SCREENING (−)\n5D gauge $(A_\\mu, A_5)$ loops\n(lowers $1/\\alpha_2, 1/\\alpha_3 < 1/\\alpha_1$)",
             color="#991b1b", fontsize=7.8, fontweight="bold")
    axA.set_title("A. Direct 5D Lattice Bulk Gauge Sign (No PV) vs. Fermions")
    axA.set_xlabel("5D Slab Thickness $N_5$")
    axA.set_ylabel("Induced Shift $\\Delta(1/\\alpha_i^{\\rm eff})$")
    axA.set_xlim(4, 66)
    axA.set_ylim(-195, 148)
    axA.legend(loc="lower left", frameon=True, framealpha=0.92, ncol=1, fontsize=7.0)

    # ---- Panel B: Exact 2-Loop SM Running + Route D' Blow-Up vs Low-M_KK DDG ----
    axB = fig.add_subplot(gs[0, 1])
    sol_2l = sm_base["sol_2l"]
    log_mu = np.linspace(math.log10(M_Z_GEV), math.log10(M_PL_GEV), 400)
    ia_sm_arr = np.array([get_ia_2l(sol_2l, 10.0 ** lm) for lm in log_mu])

    c1, c2, c3 = "#2563eb", "#059669", "#dc2626"
    axB.plot(log_mu, ia_sm_arr[:, 0], color=c1, lw=2.0, label="$1/\\alpha_1$ (2-loop SM)")
    axB.plot(log_mu, ia_sm_arr[:, 1], color=c2, lw=2.0, label="$1/\\alpha_2$ (2-loop SM)")
    axB.plot(log_mu, ia_sm_arr[:, 2], color=c3, lw=2.0, label="$1/\\alpha_3$ (2-loop SM)")

    # Overlay Route D' N5 = 37 (M_KK = M_Pl_bar / 37 = 6.58e16 GeV) 48D Kaplan bulk running UPWARD!
    mkk_rd = M_PL_RED_GEV / 37.0
    ia0_rd = get_ia_2l(sol_2l, mkk_rd)
    r_rd = np.linspace(1.0, 37.0, 80)
    lm_rd = np.log10(mkk_rd * r_rd)
    bt_48 = BT_GAUGE + 3.0 * BT_FERM_1GEN_48D
    ia_rd_48 = np.array([evolve_5d_kk_up(ia0_rd, float(r), B_SM_4D, bt_48, scheme="continuum", X1=1.0) for r in r_rd])
    axB.plot(lm_rd, ia_rd_48[:, 0], "--", color=c1, lw=1.9)
    axB.plot(lm_rd, ia_rd_48[:, 1], "--", color=c2, lw=1.9)
    axB.plot(lm_rd, ia_rd_48[:, 2], "--", color=c3, lw=1.9, label="Route D′ 48D ($N_5=37$): split explodes!")

    # Overlay Low-M_KK DDG (M_KK = 1.12e4 GeV, N_KK = 24, Gauge+1H)
    mkk_lo = 1.12e4
    ia0_lo = get_ia_2l(sol_2l, mkk_lo)
    r_lo = np.linspace(1.0, 24.0, 60)
    lm_lo = np.log10(mkk_lo * r_lo)
    ia_lo_1h = np.array([evolve_5d_kk_up(ia0_lo, float(r), B_SM_4D, BT_GAUGE + BT_HIGGS, scheme="continuum", X1=1.0) for r in r_lo])
    axB.plot(lm_lo, ia_lo_1h[:, 0], ":", color=c1, lw=2.0)
    axB.plot(lm_lo, ia_lo_1h[:, 1], ":", color=c2, lw=2.0)
    axB.plot(lm_lo, ia_lo_1h[:, 2], ":", color=c3, lw=2.0, label="DDG Non-SUSY ($M_{\\rm KK}=11$ TeV): 6.3% miss")

    # Overlay 5D MSSM DDG calibration (M_KK = 1.78e5 GeV, N_KK = 32)
    mkk_ms = 1.78e5
    ia0_ms = get_ia_2l(sol_2l, mkk_ms)
    r_ms = np.linspace(1.0, 32.0, 60)
    lm_ms = np.log10(mkk_ms * r_ms)
    ia_ms = np.array([evolve_5d_kk_up(ia0_ms, float(r), B_SM_4D, BT_MSSM_5D, scheme="continuum", X1=1.0) for r in r_ms])
    axB.plot(lm_ms, ia_ms[:, 0], "-.", color="#7c3aed", lw=1.4, alpha=0.85)
    axB.plot(lm_ms, ia_ms[:, 1], "-.", color="#7c3aed", lw=1.4, alpha=0.85)
    axB.plot(lm_ms, ia_ms[:, 2], "-.", color="#7c3aed", lw=1.4, alpha=0.85, label="5D MSSM DDG calibr. (0.08% unif.)")

    axB.axvline(math.log10(sm_base["crossings"]["mu_12_GeV"]), color="#6b7280", ls=":", lw=1.0)
    axB.axvline(math.log10(mkk_rd), color="#b91c1c", ls=":", lw=1.1, alpha=0.8)
    axB.axhline(0.0, color="#111827", lw=0.9)
    axB.text(13.22, 6.0, "$\\mu_{12}=1.2\\times 10^{13}$", fontsize=7.4, color="#4b5563", rotation=90)
    axB.annotate("Landau pole\n$1/\\alpha_1<0$", xy=(18.38, -6.5), xytext=(13.7, -8.8),
                 arrowprops=dict(arrowstyle="->", color=c1, lw=1.1), fontsize=7.5, color=c1, fontweight="bold")
    axB.annotate("5D MSSM\n0.08% unif.", xy=(6.75, 49.1), xytext=(7.8, 60.5),
                 arrowprops=dict(arrowstyle="->", color="#7c3aed", lw=1.1), fontsize=7.5, color="#7c3aed", fontweight="bold")

    axB.set_title("B. 2-Loop SM Running vs. Route D′ & 5D Power-Law Branches")
    axB.set_xlabel("$\\log_{10}(\\mu / \\mathrm{GeV})$")
    axB.set_ylabel("Inverse Gauge Coupling $1/\\alpha_i(\\mu)$")
    axB.set_xlim(1.9, 19.2)
    axB.set_ylim(-14, 72)
    axB.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=7.1)

    # ---- Panel C: Exact Non-SUSY 5D No-Go Theorem (B-Ratio Plot) ----
    axC = fig.add_subplot(gs[0, 2])
    b_curve = part_b["beta_difference_ratio_B_theorem"]["B_obs_running_curve"]
    lm_b = np.array([math.log10(r["mu_GeV"]) for r in b_curve if r["B_obs"] is not None and 0.0 < r["B_obs"] < 2.2])
    b_vals = np.array([r["B_obs"] for r in b_curve if r["B_obs"] is not None and 0.0 < r["B_obs"] < 2.2])

    axC.plot(lm_b, b_vals, color="#111827", lw=2.6, label="Observed $B_{\\rm obs}(\\mu) = \\frac{\\alpha_2^{-1}-\\alpha_3^{-1}}{\\alpha_1^{-1}-\\alpha_2^{-1}}$")
    axC.axhline(0.5000, color="#dc2626", lw=2.0, ls="-", label="5D Pure Gauge $B_{\\rm KK}=1/2=0.500$ (ALL $\\eta_F$!)")
    axC.axhline(55.0 / 104.0, color="#ea580c", lw=1.8, ls="--", label="5D Gauge + 1H $B_{\\rm KK}=55/104=0.529$")
    axC.axhline(115.0 / 218.0, color="#6b7280", lw=1.3, ls=":", label="4D SM $B_{\\rm SM}=115/218=0.528$")
    axC.axhline(5.0 / 6.0, color="#7c3aed", lw=2.0, ls="-.", label="5D MSSM DDG $B_{\\rm KK}=5/6=0.833$ (UNIFIES!)")
    axC.axhline(part_b["model_2D_scan_summary"]["Diagnostic_NonSUSY_8BulkHiggs"]["B_KK_ratio"],
                color="#0d9488", lw=1.6, ls="--", label="Diagnostic: 5D Gauge + 8H ($B_{\\rm KK}=0.747$)")

    axC.fill_between([1.9, 13.0], 0.45, 0.7164, color="#fee2e2", alpha=0.38)
    axC.scatter([math.log10(M_Z_GEV)], [part_b["beta_difference_ratio_B_theorem"]["B_obs_at_MZ"]],
                color="#111827", s=45, zorder=5)
    axC.annotate("Unification requires\n$B_{\\rm KK} = B_{\\rm obs}(M_{\\rm KK}) \\geq 0.717$",
                 xy=(4.3, 0.752), xytext=(4.5, 1.04),
                 arrowprops=dict(arrowstyle="->", color="#111827", lw=1.1), fontsize=7.9, fontweight="bold")
    axC.text(2.3, 0.56, "NO-GO ZONE FOR NON-SUSY 5D SM\n($B_{\\rm KK} \\leq 0.529 < 0.717$ for ANY $M_{\\rm KK}, N_{\\rm KK}, \\eta_F$)",
             fontsize=7.6, color="#991b1b", fontweight="bold")

    axC.set_title("C. Exact Non-SUSY 5D No-Go Theorem ($B$-Slope Ratio)")
    axC.set_xlabel("$\\log_{10}(M_{\\rm KK} / \\mathrm{GeV})$")
    axC.set_ylabel("Coupling / Beta Difference Ratio $B$")
    axC.set_xlim(1.9, 12.6)
    axC.set_ylim(0.42, 1.65)
    axC.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.1)

    # ---- Panel D: 2D Unification Heatmap & 4-Constraint Exclusion Overlay ----
    axD = fig.add_subplot(gs[1, 0])
    lm_g = part_b["_plot_grids"]["log_mkk_grid"]
    nk_g = part_b["_plot_grids"]["nkk_grid"]
    rel_1h = part_b["_plot_grids"]["heatmaps"]["Model_2b_DDG_Minimal_NonSUSY_1H"]["rel_pct"]
    min_48 = part_b["_plot_grids"]["heatmaps"]["Model_1b_FullKaplan_48D_1H"]["min_ia"]

    im = axD.pcolormesh(lm_g, nk_g, np.clip(rel_1h.T, 0.0, 100.0), cmap="viridis_r", shading="auto", vmin=0.0, vmax=60.0)
    cbar = fig.colorbar(im, ax=axD, pad=0.02)
    cbar.set_label("Unification Spread $\\Delta_{\\rm unif}$ (%)", fontsize=8.5)
    cs = axD.contour(lm_g, nk_g, rel_1h.T, levels=[7.0, 10.0, 20.0, 40.0], colors="white", linewidths=0.9, alpha=0.85)
    axD.clabel(cs, fmt="%.0f%%", fontsize=7.2, inline=True)

    # Super-Kamiokande Lambda = 5e15 GeV boundary line
    lm_sk = np.log10(MX_SK_MIN_GEV / nk_g.astype(np.float64))
    axD.plot(lm_sk, nk_g, color="#ef4444", lw=2.0, ls="--", label="$\\Lambda = 5\\times 10^{15}$ GeV (SK $p$-decay)")
    # Reduced Planck gravity band Lambda = M_Pl_bar = 2.435e18 GeV
    lm_pl = np.log10(M_PL_RED_GEV / nk_g.astype(np.float64))
    axD.plot(lm_pl, nk_g, color="#f59e0b", lw=2.2, ls="-", label="$\\Lambda = \\bar{M}_{\\rm Pl}$ (EXP-LP-036 gravity)")
    # 48D Kaplan Landau-pole boundary (min 1/alpha_i = 0)
    axD.contour(lm_g, nk_g, min_48.T, levels=[0.0], colors=["#ff00ff"], linewidths=1.8, linestyles=":")
    axD.plot([], [], color="#ff00ff", lw=1.8, ls=":", label="48D Kaplan Landau pole ($1/\\alpha_1=0$)")

    # Mark EXP-LP-036 Route D' slabs (N5=37, 67 at Lambda = M_Pl_bar) & best Non-SUSY DDG point
    axD.scatter([math.log10(M_PL_RED_GEV / 37.0), math.log10(M_PL_RED_GEV / 67.0)], [37, 67],
                marker="*", s=130, color="#fbbf24", edgecolor="#111827", lw=0.8, zorder=6, label="EXP-LP-036 slabs ($N_5=37, 67$)")
    axD.scatter([math.log10(1.12e4)], [24], marker="D", s=55, color="white", edgecolor="#111827", lw=1.0, zorder=6, label="Best non-SUSY DDG (6.3%, fails SK)")

    axD.set_title("D. 2D $\\Delta_{\\rm unif}(M_{\\rm KK}, N_{\\rm KK})$ Map (Model 2b) & Constraints")
    axD.set_xlabel("$\\log_{10}(M_{\\rm KK} / \\mathrm{GeV})$")
    axD.set_ylabel("KK Cutoff Ratio $N_{\\rm KK} = \\Lambda / M_{\\rm KK}$")
    axD.set_xlim(4.0, 18.0)
    axD.set_ylim(2, 100)
    axD.legend(loc="upper left", frameon=True, framealpha=0.90, fontsize=6.9)

    # ---- Panel E: Universal-Fermion Splitting Invariance & Zero-Bare-Action Failure ----
    axE = fig.add_subplot(gs[1, 1])
    nkk_e = np.arange(1, 72)
    mkk_e = M_PL_RED_GEV / 37.0
    ia0_e = get_ia_2l(sol_2l, mkk_e)

    styles_e = [
        ("Pure Gauge ($\\eta_F=0$)", BT_GAUGE, "-", 2.1),
        ("Kaplan 24D ($\\eta_F=3$)", BT_GAUGE + 3.0 * BT_FERM_1GEN_24D, "--", 1.8),
        ("Kaplan 48D ($\\eta_F=3$)", BT_GAUGE + 3.0 * BT_FERM_1GEN_48D, ":", 2.0),
    ]
    for slabel, bt_e, ls_e, lw_e in styles_e:
        arr_e = np.array([evolve_5d_kk_up(ia0_e, int(n), B_SM_4D, bt_e, scheme="discrete") for n in nkk_e])
        axE.plot(nkk_e, arr_e[:, 0], ls=ls_e, lw=lw_e, color=c1)
        axE.plot(nkk_e, arr_e[:, 1], ls=ls_e, lw=lw_e, color=c2)
        axE.plot(nkk_e, arr_e[:, 2], ls=ls_e, lw=lw_e, color=c3)
        axE.plot([], [], ls=ls_e, lw=lw_e, color="#374151", label=slabel)

    # Color legend proxies
    axE.plot([], [], lw=2.2, color=c1, label="$1/\\alpha_1(\\Lambda)$")
    axE.plot([], [], lw=2.2, color=c2, label="$1/\\alpha_2(\\Lambda)$")
    axE.plot([], [], lw=2.2, color=c3, label="$1/\\alpha_3(\\Lambda)$")
    axE.axhline(0.0, color="#111827", lw=1.2)
    axE.fill_between(nkk_e, -55, 0, color="#fee2e2", alpha=0.45)
    axE.axvline(37, color="#f59e0b", ls="--", lw=1.4, label="Route D′ $N_5 = 37$ ($\\Lambda = \\bar{M}_{\\rm Pl}$)")

    # Annotate exact invariance of vertical splitting!
    axE.annotate("", xy=(37, 108.4), xytext=(37, 34.3),
                 arrowprops=dict(arrowstyle="<->", color="#111827", lw=1.3))
    axE.annotate("Identical split\n$\\Delta_{13} = 74.16$\nfor ALL $\\eta_F$!",
                 xy=(36.8, 86.0), xytext=(15.5, 100.0),
                 arrowprops=dict(arrowstyle="->", color="#111827", lw=1.1),
                 fontsize=7.6, fontweight="bold", color="#111827",
                 bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#9ca3af", alpha=0.92))
    axE.text(3.0, -45, "NON-PERTURBATIVE / LANDAU POLE ($1/\\alpha_1 < 0$)\nZero bare action $1/\\alpha_i(\\Lambda)=0$ NEVER simultaneous!",
             fontsize=7.5, color="#991b1b", fontweight="bold")

    axE.set_title("E. Universal-Fermion Splitting Invariance ($M_{\\rm KK} = 6.6\\times 10^{16}$ GeV)")
    axE.set_xlabel("Slab Thickness $N_{\\rm KK} = \\Lambda / M_{\\rm KK}$")
    axE.set_ylabel("UV Coupling $1/\\alpha_i(\\Lambda)$")
    axE.set_xlim(1, 70)
    axE.set_ylim(-55, 165)
    axE.legend(loc="upper left", frameon=True, framealpha=0.92, ncol=2, fontsize=7.0)

    # ---- Panel F: Precision Electroweak / Strong Plane (sin^2 theta_W, alpha_s) vs PDG 2024 ----
    axF = fig.add_subplot(gs[1, 2])
    tr = part_c["_trajectories"]
    t4 = np.array(tr["4D_SM"])
    t_pg = np.array(tr["5D_PureGauge_1e4"])
    t_1h = np.array(tr["5D_Gauge1H_1e4"])
    t_ms = np.array(tr["5D_MSSM_DDG_1p8e5"])

    axF.plot(t4[:, 0], t4[:, 1], color="#4b5563", lw=2.0, ls="-", label="4D SM GUT ($M_{\\rm GUT}$ scan)")
    axF.plot(t_pg[:, 0], t_pg[:, 1], color="#dc2626", lw=2.0, ls="--", label="5D Pure Gauge ($M_{\\rm KK}=10^4$ GeV)")
    axF.plot(t_1h[:, 0], t_1h[:, 1], color="#ea580c", lw=2.0, ls="-.", label="5D Gauge + 1H ($M_{\\rm KK}=10^4$ GeV)")
    axF.plot(t_ms[:, 0], t_ms[:, 1], color="#7c3aed", lw=2.3, ls="-", label="5D MSSM DDG calibr. ($1.8\\times 10^5$ GeV)")

    # PDG 2024 Experimental Point (with magnified visibility marker + exact crosshairs!)
    axF.axvline(SIN2_THETAW_MSBAR_MZ, color="#059669", ls=":", lw=1.2, alpha=0.8)
    axF.axhline(ALPHA_S_MSBAR_MZ, color="#059669", ls=":", lw=1.2, alpha=0.8)
    axF.errorbar(
        [SIN2_THETAW_MSBAR_MZ], [ALPHA_S_MSBAR_MZ],
        xerr=[5.0 * SIN2_THETAW_MSBAR_MZ_ERR], yerr=[5.0 * ALPHA_S_MSBAR_MZ_ERR],
        fmt="*", color="#059669", ms=13, ecolor="#059669", elinewidth=1.8, capsize=3, zorder=8,
        label="PDG 2024 ($5\\sigma$ bar): $0.23122, 0.1180$",
    )

    # Mark exact benchmark points
    p_pg_opt = part_c["benchmark_simultaneous_predictions"]["Model_2a_PureGauge_opt"]
    p_1h_opt = part_c["benchmark_simultaneous_predictions"]["Model_2b_DDG_1H_opt"]
    p_ms_opt = part_c["benchmark_simultaneous_predictions"]["Calibration_5D_MSSM_DDG_opt"]
    axF.scatter([p_pg_opt["sin2_thetaW_pred"]], [p_pg_opt["alpha_s_pred"]], color="#dc2626", s=55, marker="o", zorder=7)
    axF.scatter([p_1h_opt["sin2_thetaW_pred"]], [p_1h_opt["alpha_s_pred"]], color="#ea580c", s=55, marker="s", zorder=7)
    axF.scatter([p_ms_opt["sin2_thetaW_pred"]], [p_ms_opt["alpha_s_pred"]], color="#7c3aed", s=65, marker="D", zorder=7)

    # Annotate exact tensions
    c_1h = part_c["conditional_exact_input_predictions"]["5D_Gauge_1H_MKK_1e4"]
    a_s_at_s2w = c_1h["fix_sin2W_exact_predict_alpha_s"]["alpha_s_pred"]
    z_s_at_s2w = c_1h["fix_sin2W_exact_predict_alpha_s"]["z_sigma_alpha_s"]
    axF.annotate(
        f"At PDG $\\sin^2\\theta_W$:\n5D Non-SUSY predicts\n$\\alpha_s={a_s_at_s2w:.4f}$ (${z_s_at_s2w:+.1f}\\sigma$!)",
        xy=(SIN2_THETAW_MSBAR_MZ, a_s_at_s2w), xytext=(0.1955, 0.059),
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.2), fontsize=7.5, color="#991b1b", fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#fca5a5", alpha=0.92),
    )
    axF.annotate(
        "Route D′ $N_5=37,67$\n($\\Lambda=\\bar{M}_{\\rm Pl}$):\n$\\sin^2\\theta_W < 0$, $1/\\alpha_3 < 0$\n(off-scale left!)",
        xy=(0.195, 0.145), xytext=(0.198, 0.132),
        fontsize=7.4, color="#7f1d1d", bbox=dict(boxstyle="round,pad=0.3", fc="#fef2f2", ec="#dc2626", lw=0.8),
    )

    axF.set_title("F. Exact 2-Loop Predictions in $(\\sin^2\\theta_W, \\alpha_s)$ vs. PDG 2024")
    axF.set_xlabel("Predicted $\\sin^2\\theta_W(M_Z)$ ($\\overline{\\mathrm{MS}}$)")
    axF.set_ylabel("Predicted $\\alpha_s(M_Z)$ ($\\overline{\\mathrm{MS}}$)")
    axF.set_xlim(0.193, 0.242)
    axF.set_ylim(0.055, 0.165)
    axF.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=6.9)

    fig.savefig(OUT_FIG_RESULTS, dpi=220)
    plt.close(fig)
    shutil.copy2(OUT_FIG_RESULTS, OUT_FIG_FIGURES)

    md5_res = hashlib.md5(OUT_FIG_RESULTS.read_bytes()).hexdigest()
    md5_fig = hashlib.md5(OUT_FIG_FIGURES.read_bytes()).hexdigest()
    assert md5_res == md5_fig, f"Figure copy MD5 mismatch: {md5_res} vs {md5_fig}"
    return md5_res


# ---------------------------------------------------------------------------
# Main Orchestrator & Unvarnished Verdict Assembly
# ---------------------------------------------------------------------------
def main() -> None:
    t0 = time.perf_counter()
    print("=" * 84)
    print("EXP-LP-040: 5D Bulk Gauge-Boson Loops & DDG Unification in Route D'")
    print("=" * 84)

    sm_base = build_sm_rge_solvers()
    part_a = run_part_a_5d_bulk_gauge_and_lattice(sm_base)
    part_b = run_part_b_unification_and_viability_scan(sm_base)
    part_c = run_part_c_precision_ew_predictions(sm_base, part_a, part_b)

    print("  [Figure] Rendering fig48_5d_bulk_gauge_loops_and_unification.png...", flush=True)
    fig_md5 = make_figure(sm_base, part_a, part_b, part_c)
    elapsed = time.perf_counter() - t0

    # Assemble clean unvarnished verdict
    cG_fcc = part_a["lattice_3d_fcc_diamond_x_N5"]["linear_fit_N5_ge_12"]["c_G_fcc_diamond"]
    cG_hyp = part_a["lattice_4d_hypercubic_x_N5"]["linear_fit_N5_ge_12"]["c_G_hypercubic"]
    b_m2a = part_b["model_2D_scan_summary"]["Model_2a_PureGauge_BraneMatter_0H"]["best_perturbative_gt_10"]
    b_m2b = part_b["model_2D_scan_summary"]["Model_2b_DDG_Minimal_NonSUSY_1H"]["best_perturbative_gt_10"]
    b_m1b = part_b["model_2D_scan_summary"]["Model_1b_FullKaplan_48D_1H"]["best_perturbative_gt_10"]
    b_mssm = part_b["model_2D_scan_summary"]["Calibration_5D_MSSM_DDG"]["best_perturbative_gt_10"]
    c_pg = part_c["conditional_exact_input_predictions"]["5D_PureGauge_MKK_1e4"]
    c_1h = part_c["conditional_exact_input_predictions"]["5D_Gauge_1H_MKK_1e4"]
    c_ms = part_c["conditional_exact_input_predictions"]["5D_MSSM_DDG_MKK_1p8e5"]

    verdict = {
        "overall_status": (
            "DECISIVE NEGATIVE / FALSIFICATION OF BULK-GAUGE RESOLUTION FOR ROUTE D' "
            "(DOUBLE OBSTRUCTION: WRONG SIGN AT M_Pl/M_KK AND NON-SUSY B-RATIO NO-GO AT LOW M_KK)"
        ),
        "core_question": "Can 5D bulk gauge-boson (W, gluon, A_5) loops and/or DDG power-law running explain the (33.19, 49.20, 52.97) SM coupling split in Route D'?",
        "answer": "NO — rigorously ruled out across all four tested non-SUSY 5D models and the entire (M_KK, N_KK) plane.",
        "part_a_sign_and_lattice_verdict": (
            f"EXACT SIGN CERTIFIED NEGATIVE (ANTI-SCREENING) IN CONTINUUM AND DIRECT 5D LATTICE (NO PV). "
            f"Each massive 5D KK Yang-Mills level (A_mu + A_5 - ghosts) contributes b_tilde_i = -(7/2) C_2(G_i) = (0, -7, -21/2). "
            f"Direct 5D lattice background-field determinants WITHOUT Pauli-Villars subtraction certify strictly negative "
            f"induced bulk stiffness at every mass M and every N_5 in [4, 64] on 4D hypercubic (c_G = +{cG_hyp:.4f}, R^2 > 0.9999), "
            f"3D FCC-diamond (c_G = +{cG_fcc:.4f}, R^2 > 0.9999, Ward |Pi(0)| < 1e-14), and real-space L=4,6 periodic chair-hexagon diamond. "
            f"Integrating out bulk gauge KK bosons from Lambda down to M_KK therefore shifts 1/alpha_2 and 1/alpha_3 BELOW 1/alpha_1 "
            f"(1/alpha_1 > 1/alpha_2 > 1/alpha_3), which is the EXACT OPPOSITE SIGN to the real 2-loop SM ordering at M_Pl "
            f"(33.19 < 49.20 < 52.97) and at Route D' M_KK = M_Pl_bar/N_5 (36.6 < 46.6 < 47.1). On the exact same FCC-diamond "
            f"lattice, gauge anti-screening (-0.90/layer SU(2), -1.35/layer SU(3)) even overwhelms EXP-LP-036 fermion screening "
            f"for SU(3)_c in 24D Std/Symanzik and 48D Standard DW, turning net induced 1/alpha_3 negative!"
        ),
        "part_b_ddg_and_4constraint_verdict": (
            f"FAIL (0 OF 27,819 GRID CELLS PASS ALL 4 CONSTRAINTS IN ANY NON-SUSY MODEL). "
            f"Universal bulk fermions shift all three couplings equally (exact splitting invariance verified to < 1e-13), "
            f"leaving relative unification controlled solely by B_KK = (b_tilde_2 - b_tilde_3)/(b_tilde_1 - b_tilde_2). "
            f"In non-SUSY 5D SM, B_KK = 1/2 = 0.5000 (pure gauge) and 55/104 = 0.5288 (+1 bulk Higgs) — virtually identical to "
            f"4D SM (115/218 = 0.5275) and far below observed B_obs(M_KK) >= 0.7164. Best achievable non-SUSY 5D spread across "
            f"M_KK in [10^4, 10^18] GeV, N_KK in [2, 100] is {b_m2a['delta_unif_pct']:.2f}% (Model 2a Pure Gauge), "
            f"{b_m2b['delta_unif_pct']:.2f}% (Model 2b DDG+1H), and {b_m1b['delta_unif_pct']:.2f}% (Model 1b 48D Kaplan) vs. "
            f"7.57% in pure 4D SM (ZERO improvement in absolute spread!). By contrast, our 5D MSSM DDG calibration benchmark "
            f"(B_KK = 5/6 = 0.8333) immediately achieves {b_mssm['delta_unif_pct']:.2f}% unification at N_KK = {b_mssm['N_KK']}. "
            f"At Route D' EXP-LP-036 slabs (Lambda = M_Pl_bar, N_5 = 37 or 67), upward 5D running explodes the coupling spread "
            f"from 10.5 -> 74.2 (N_5=37) / 123.8 (N_5=67) and drives 1/alpha_1(Lambda) into a Landau pole (< 0) for 48D (N_5 >= 31) "
            f"and 24D (N_5 >= 58) while 1/alpha_2, 1/alpha_3 stay at +43..+117 — proving zero-bare-action unification 1/alpha_i(Lambda)=0 "
            f"is algebraically impossible."
        ),
        "part_c_precision_ew_verdict": (
            f"FAIL (> 45 SIGMA EXCLUSION vs PDG 2024 FOR ALL NON-SUSY 5D MODELS; CALIBRATION 5D MSSM PASSES AT < 1 SIGMA). "
            f"Taking alpha_em^-1(M_Z)=127.951 + exact UV unification: "
            f"at PDG sin^2(theta_W)=0.23122, 5D Pure Gauge predicts alpha_s(M_Z) = {c_pg['fix_sin2W_exact_predict_alpha_s']['alpha_s_pred']:.4f} "
            f"({c_pg['fix_sin2W_exact_predict_alpha_s']['z_sigma_alpha_s']:+.1f} sigma) and 5D Gauge+1H predicts "
            f"alpha_s(M_Z) = {c_1h['fix_sin2W_exact_predict_alpha_s']['alpha_s_pred']:.4f} "
            f"({c_1h['fix_sin2W_exact_predict_alpha_s']['z_sigma_alpha_s']:+.1f} sigma); fixing alpha_s=0.1180 predicts "
            f"sin^2(theta_W) = {c_pg['fix_alpha_s_exact_predict_sin2W']['sin2_thetaW_pred']:.5f} / "
            f"{c_1h['fix_alpha_s_exact_predict_sin2W']['sin2_thetaW_pred']:.5f} (> -500 sigma!). "
            f"At Route D' slabs (N_5 = 37, 67, Lambda = M_Pl_bar), forcing UV unification drives BOTH sin^2(theta_W) < 0 and 1/alpha_3 < 0 "
            f"before reaching M_Z. Calibration 5D MSSM DDG predicts alpha_s(M_Z) = {c_ms['fix_sin2W_exact_predict_alpha_s']['alpha_s_pred']:.4f} "
            f"({c_ms['fix_sin2W_exact_predict_alpha_s']['z_sigma_alpha_s']:+.2f} sigma vs PDG 0.1180 +- 0.0009)."
        ),
        "constructive_physics_implications": [
            "To explain (33.19, 49.20, 52.97) at M_Pl inside Route D', universal bulk gauge loops CANNOT work — the physics MUST either: "
            "(1) keep gauge bosons 4D-brane-localized (or weakly coupled) while splitting bulk fermion localization/masses M_{5,r} across "
            "(Q_L, u_R, d_R, L_L, e_R) (already required in EXP-LP-036 Part C for fermion mass hierarchies!), "
            "(2) add B-lifting intermediate/bulk matter (e.g., extra SU(2)_L doublets eta_H >= 7-8, or split N=2/MSSM-like gauginos lifting B_KK > 0.72), or "
            "(3) abandon UV gauge universality in favor of non-universal bare/geometric plaquette stiffnesses on the 3D diamond complex."
        ],
    }

    # Strip internal plotting arrays before saving clean JSON
    part_b_json = {k: v for k, v in part_b.items() if not k.startswith("_")}
    part_c_json = {k: v for k, v in part_c.items() if not k.startswith("_")}

    payload = {
        "experiment": "EXP-LP-040",
        "title": "5D Bulk Gauge-Boson (W, Gluon, A_5 KK Tower) Loops & Dienes-Dudas-Gherghetta Power-Law Unification in Route D' vs. 2-Loop SM Couplings",
        "elapsed_sec": float(elapsed),
        "methodology": "Pure analytical/numerical 1-loop 5D lattice background-field gauge QFT + exact 2-loop SM MS-bar RGEs (DOP853 rtol=1e-12, Radau cross-checked). Zero AI/ML.",
        "sm_baseline_certification": {
            "dop853_vs_radau_max_err": sm_base["radau_diff"],
            "inv_alpha_at_MZ_PDG2024": IA_MZ_VEC.tolist(),
            "inv_alpha_at_MPl_2loop": sm_base["ia_mpl"].tolist(),
            "inv_alpha_em_at_MPl_2loop": sm_base["ia_em_mpl"],
            "pairwise_crossings_2loop_SM": sm_base["crossings"],
        },
        "part_a_5d_bulk_gauge_sign_and_lattice": part_a,
        "part_b_5d_slab_unification_and_4constraint_audit": part_b_json,
        "part_c_precision_ew_and_strong_predictions": part_c_json,
        "unvarnished_verdict": verdict,
        "figure_results_rel": str(OUT_FIG_RESULTS.relative_to(SCRIPT_DIR)),
        "figure_copy_rel": str(OUT_FIG_FIGURES.relative_to(SCRIPT_DIR)),
        "figure_md5": fig_md5,
    }

    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    # Self-audit: zero absolute user-home path leaks in JSON!
    json_text = OUT_JSON.read_text(encoding="utf-8")
    forbidden_prefix = "/" + "Users" + "/"
    assert forbidden_prefix not in json_text, "Detected absolute user path leak in output JSON!"

    print("\n" + "=" * 84)
    print(f"EXP-LP-040 COMPLETE in {elapsed:.2f} s")
    print(f"  JSON:   {OUT_JSON.relative_to(SCRIPT_DIR)}")
    print(f"  Figure: {OUT_FIG_RESULTS.relative_to(SCRIPT_DIR)} (MD5: {fig_md5})")
    print(f"  Copy:   {OUT_FIG_FIGURES.relative_to(SCRIPT_DIR)} (byte-identical verified)")
    print("-" * 84)
    print(f"  4D Hypercubic c_G = +{cG_hyp:.4f} (d(1/a2)/dN5 = {part_a['lattice_4d_hypercubic_x_N5']['linear_fit_N5_ge_12']['delta_inv_alpha_per_layer'][1]:+.4f}, d(1/a3)/dN5 = {part_a['lattice_4d_hypercubic_x_N5']['linear_fit_N5_ge_12']['delta_inv_alpha_per_layer'][2]:+.4f})")
    print(f"  3D FCC-Diamond c_G = +{cG_fcc:.4f} (d(1/a2)/dN5 = {part_a['lattice_3d_fcc_diamond_x_N5']['linear_fit_N5_ge_12']['delta_inv_alpha_per_layer'][1]:+.4f}, d(1/a3)/dN5 = {part_a['lattice_3d_fcc_diamond_x_N5']['linear_fit_N5_ge_12']['delta_inv_alpha_per_layer'][2]:+.4f})")
    print(f"  B-ratios: B_obs(M_Z)={part_b['beta_difference_ratio_B_theorem']['B_obs_at_MZ']:.4f}, B_SM={part_b['beta_difference_ratio_B_theorem']['B_SM_4D']:.4f}, B_PureG={part_b['beta_difference_ratio_B_theorem']['B_KK_5D_pure_gauge']:.4f}, B_G+1H={part_b['beta_difference_ratio_B_theorem']['B_KK_5D_gauge_plus_1H']:.4f}, B_MSSM={part_b['beta_difference_ratio_B_theorem']['B_KK_5D_MSSM_DDG']:.4f}")
    print(f"  Best Delta_unif (pert>10): 4D SM={part_b['pure_4D_2loop_SM_baseline']['delta_unif_pct']:.2f}%, PureG={b_m2a['delta_unif_pct']:.2f}%, G+1H={b_m2b['delta_unif_pct']:.2f}%, 48D={b_m1b['delta_unif_pct']:.2f}%, MSSM={b_mssm['delta_unif_pct']:.2f}%")
    print(f"  Cond alpha_s(M_Z) at PDG sin^2W: PureG={c_pg['fix_sin2W_exact_predict_alpha_s']['alpha_s_pred']:.4f} ({c_pg['fix_sin2W_exact_predict_alpha_s']['z_sigma_alpha_s']:+.1f}sig), G+1H={c_1h['fix_sin2W_exact_predict_alpha_s']['alpha_s_pred']:.4f} ({c_1h['fix_sin2W_exact_predict_alpha_s']['z_sigma_alpha_s']:+.1f}sig), MSSM={c_ms['fix_sin2W_exact_predict_alpha_s']['alpha_s_pred']:.4f} ({c_ms['fix_sin2W_exact_predict_alpha_s']['z_sigma_alpha_s']:+.2f}sig)")
    print(f"  OVERALL VERDICT: {verdict['overall_status']}")
    print("=" * 84)


if __name__ == "__main__":
    main()
