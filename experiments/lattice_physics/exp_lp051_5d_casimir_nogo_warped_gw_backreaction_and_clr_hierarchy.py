#!/usr/bin/env python3
"""
EXP-LP-051: Cracking the N_5 ~ 36 / 10^{-16} Hierarchy Mystery —
            Direct 1-Loop r = 4/5 5D Lattice Casimir No-Go, Full Coupled Warped AdS_5
            Goldberger-Wise Backreaction (DFGK), Warped vs. Flat Route D' Planck-Scale
            Audit & Live Spine.clr UV/IR Coherence Phase Diagram
========================================================================================

Strictly paired with kernel-certified Lean 4 Module 53
(`Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy`).

Philosophy: "No AI, No Neural Networks, All Physics/Math/Geometry."
Pure analytical, spectral, variational, and high-order numerical ODE/quadrature
physics using NumPy / SciPy / Matplotlib. Zero ML, zero neural networks, strictly
relative paths via `Path(__file__).resolve().parent` (zero hardcoded user paths),
zero retired legacy knobs, zero edits or deletions of any existing repository files.

Three Comprehensive, Assert-Gated Scientific Parts:
  Part 1 — Direct 1-Loop 5D Lattice Casimir Energy of Exact r = 4/5 4-Diamond Bulk
           Fermions (N_5 = 2..36) & Experimental Verification of Module 53 Part 1's
           Power-Law No-Go (both M_5 = 0 power-law C_5 / N_5^4 and M_5 = 1.0
           exponentially gapped bulk, plus continuum 5D real scalar & Dirac controls).
  Part 2 — Exact Numerical Warped AdS_5 Goldberger-Wise Stabilization (backward DOP853
           BVP + quad action integral matching Module 53 Part 2 to < 1e-12; V_GW_exact
           vs. V_GW_lead minima; 2D O(1) naturalness corridor; full nonlinear coupled
           5D Einstein-scalar DeWolfe-Freedman-Gubser-Karch backreaction verified by
           2nd-order DOP853 to < 1e-14; and Csaki-Graesser-Kribs radion mass spectrum).
  Part 3 — Brutally Honest Warped-AdS_5 vs. Flat-Stack Route D' Planck-Scale &
           Perturbativity Audit (answering Module 53 R1 Referee M1 directly), Live
           Spine.clr UV/IR Boundary Phase Diagram (anchored to EXP-LP-045's attractors
           and resolving Module 49's delta/gamma ~ 10^{-16} dilution ratio), and the
           Unified Triple-Scale Alignment Table (1/alpha ~ 137, v_EW, M_thr).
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
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigvals as gen_eigvals
from scipy.optimize import brentq, minimize_scalar
from scipy.special import i0e, i1e, jn_zeros, zeta

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from exp_lp041_4diamond_a4_route_dprime_and_liv_cure import (  # noqa: E402
    A_EFF_A4,
    B_RECIP_A4,
    DELTA_A4,
    ID4,
    M_PL_GEV,
    M_PL_RED_GEV,
    V_CELL_A4,
)
from exp_lp043_r45_simplex_projector_and_liquid_crystal_spin2_cure import (  # noqa: E402
    G5_8,
    HA_S4,
    HB_S4,
    V600_120,
)

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp051_5d_casimir_nogo_warped_gw_backreaction_and_clr_hierarchy.json"
OUT_FIG_RESULTS = RESULTS_DIR / "fig59_5d_casimir_nogo_warped_gw_backreaction_and_clr_hierarchy.png"
OUT_FIG_FIGURES = FIGURES_DIR / "fig59_5d_casimir_nogo_warped_gw_backreaction_and_clr_hierarchy.png"

# ---------------------------------------------------------------------------
# Exact Reference Constants from EXP-LP-043, EXP-LP-045, EXP-LP-047 & Mod 53
# ---------------------------------------------------------------------------
CF_R45 = 1.5919492423786765
CR_TT_R45 = 1.8932439181548206
CR_HK_R45 = 8.565553021704536
KG_24D = 2.0 / math.pi
V_EW_GEV = 246.21965
GAMMA_BULK_LP047 = 0.7096586047564079  # Exact r=4/5 4-Diamond Shamir bulk gap at M_5 = 1.0
ZETA_5 = float(zeta(5))
EPS_HALF = (math.sqrt(17.0) - 4.0) / 2.0  # Exact Mod 53 O(1) benchmark: m/k = 1/2
J1_FIRST_ZERO = float(jn_zeros(1, 1)[0])  # 3.8317059702075125 (RS1 1st KK graviton)

# Exact EXP-LP-047 Str[1] = 0 2-loop PDG 2024 unified benchmarks
BENCHMARKS_LP047 = [
    {
        "id": "witness_B",
        "label": "Witness B (7 S3 + 5 S8 + 1 S)",
        "short": "Witness B",
        "inv_aU": 35.370861670807095,
        "inv_a_em_U": 94.32229778881891,
        "M_thr_GeV": 22269.731608162496,
        "M_U_GeV": 4.1754874916463744e17,
        "N5_star_24D": 34.90087378983032,
        "N5_int_24D": 35,
        "inv_alpha_em_0_int": 137.29760736708488,
    },
    {
        "id": "top_grav",
        "label": "Top +grav (6 S3 + 4 S8 + 10 S + grav)",
        "short": "Top +grav",
        "inv_aU": 36.437841814907,
        "inv_a_em_U": 97.16757817308533,
        "M_thr_GeV": 6575.022859040569,
        "M_U_GeV": 8.288830680346122e16,
        "N5_star_24D": 35.95367650897415,
        "N5_int_24D": 36,
        "inv_alpha_em_0_int": 137.16,
    },
    {
        "id": "witness_C",
        "label": "Witness C (7 S3 + 4 S8 + 7 S + grav)",
        "short": "Witness C",
        "inv_aU": 38.004532217120676,
        "inv_a_em_U": 101.34541924565514,
        "M_thr_GeV": 40276773.97665663,
        "M_U_GeV": 7.855717812632242e15,
        "N5_star_24D": 37.49954962069781,
        "N5_int_24D": 37,
        "inv_alpha_em_0_int": 135.71041003049112,
    },
    {
        "id": "pure_sm_ref",
        "label": "Pure SM ref (M_Pl = 104.51)",
        "short": "Pure SM",
        "inv_aU": 104.51204755118032 * 3.0 / 8.0,
        "inv_a_em_U": 104.51204755118032,
        "M_thr_GeV": None,
        "M_U_GeV": M_PL_GEV,
        "N5_star_24D": (104.51204755118032 * 3.0 / 8.0) / (KG_24D * CF_R45),
        "N5_int_24D": 39,
        "inv_alpha_em_0_int": 137.035999177,
    },
]

# Exact EXP-LP-045 zero-knob living-vacuum attractors
LP045_ATTRACTORS = [
    {"id": "budget", "label": "Conserved Budget (LP045)", "r_inf": 6.05226},
    {"id": "C_phase_p2", "label": "C_phase^(2) (LP045)", "r_inf": 6.16985},
    {"id": "C_phase_p3", "label": "C_phase^(3) (LP045)", "r_inf": 7.19193},
    {"id": "C_metric", "label": "C_metric (LP045)", "r_inf": 7.91045},
]


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ===========================================================================
# PART 1: Direct 1-Loop 5D Lattice Casimir Energy (r = 4/5 4-Diamond Bulk)
#         & Experimental Verification of Module 53 Part 1's Power-Law No-Go
# ===========================================================================
IDX_R = [0, 1, 4, 5]
IDX_L = [2, 3, 6, 7]
I8_C = np.eye(8, dtype=np.complex128)


def _batch_r45_transfer_z_in(k_arr: np.ndarray, M5: float) -> np.ndarray:
    """
    Exact 4 transfer-matrix eigenvalues |z_j(k)| < 1 of the 5D r = 4/5 4-Diamond
    Shamir/Kaplan operator D_5D(k, p5; M5) = D_4(k) + (1 - M5 - cos p5) I_8 + i sin p5 Gamma_5.
    By Jensen's formula + roots-of-unity factorization, the exact finite-size Casimir
    free-energy integrand per 4D momentum mode is:
      Delta_F^{P/AP}(k; N_5) = -2 sum_{|z_j(k)| < 1} ln |1 -/+ z_j(k)^{N_5}|
    with ZERO catastrophic cancellation between f_lat(N_5) and N_5 * eps_inf!
    """
    n_pts = len(k_arr)
    ep = np.exp(1j * (k_arr @ DELTA_A4.T))
    em = np.conj(ep)
    D4 = np.zeros((n_pts, 8, 8), dtype=np.complex128)
    D4[:, :4, :4] = (5.0 - M5) * ID4
    D4[:, 4:, 4:] = (5.0 - M5) * ID4
    D4[:, :4, 4:] = np.einsum("na,aij->nij", ep, HA_S4)
    D4[:, 4:, :4] = np.einsum("na,aij->nij", em, HB_S4)

    M_RR = D4[:, IDX_R, :][:, :, IDX_R]
    M_RL = D4[:, IDX_R, :][:, :, IDX_L]
    M_LR = D4[:, IDX_L, :][:, :, IDX_R]
    M_LL = D4[:, IDX_L, :][:, :, IDX_L]

    dets = np.abs(np.linalg.det(M_LL))
    good = dets > 1e-7
    z_out = np.zeros((n_pts, 4), dtype=np.complex128)
    if np.any(good):
        inv_MLL = np.linalg.inv(M_LL[good])
        ng = int(np.sum(good))
        T = np.zeros((ng, 8, 8), dtype=np.complex128)
        T[:, :4, :4] = M_RR[good]
        T[:, :4, 4:] = M_RL[good]
        T[:, 4:, :4] = -inv_MLL @ (M_LR[good] @ M_RR[good])
        T[:, 4:, 4:] = inv_MLL @ (np.eye(4, dtype=np.complex128)[None, :, :] - M_LR[good] @ M_RL[good])
        zs = np.linalg.eigvals(T)
        order = np.argsort(np.abs(zs), axis=1)
        z_out[good] = np.take_along_axis(zs, order, axis=1)[:, :4]

    bad_idx = np.nonzero(~good)[0]
    for i in bad_idx:
        A = np.zeros((8, 8), dtype=np.complex128)
        B = np.zeros((8, 8), dtype=np.complex128)
        A[:4, :4] = M_RR[i]
        A[:4, 4:] = M_RL[i]
        A[4:, 4:] = np.eye(4, dtype=np.complex128)
        B[:4, :4] = np.eye(4, dtype=np.complex128)
        B[4:, :4] = M_LR[i]
        B[4:, 4:] = M_LL[i]
        zs = gen_eigvals(A, B)
        zs_in = [z for z in zs if np.isfinite(z) and abs(z) < 1.0]
        zs_in.sort(key=abs)
        z_out[i, : len(zs_in)] = zs_in[:4]
    return z_out


def _direct_lndet_casimir_pointwise(k_vec: np.ndarray, M5: float, N5: int, antiperiodic: bool) -> float:
    """Direct brute-force -0.5 * [sum_{n=0}^{N5-1} ln det(D^dag D) - N5 * eps_inf] check."""
    ep = np.exp(1j * (DELTA_A4 @ k_vec))
    em = np.conj(ep)
    D4 = np.zeros((8, 8), dtype=np.complex128)
    D4[:4, :4] = 4.0 * ID4
    D4[4:, 4:] = 4.0 * ID4
    D4[:4, 4:] = np.einsum("a,aij->ij", ep, HA_S4)
    D4[4:, :4] = np.einsum("a,aij->ij", em, HB_S4)

    def lndet_p5(p5: float) -> float:
        shift = (-M5 + 1.0 - math.cos(p5)) * I8_C + (1j * math.sin(p5)) * G5_8
        D = D4 + shift
        _, ld = np.linalg.slogdet(D.conj().T @ D)
        return float(ld)

    # Exponentially accurate periodic trapezoidal quadrature for eps_inf (Np=256)
    eps_inf = float(np.mean([lndet_p5(2.0 * math.pi * (j + 0.5) / 256.0) for j in range(256)]))
    p5s = [((2 * n + 1) * math.pi / N5 if antiperiodic else 2.0 * math.pi * n / N5) for n in range(N5)]
    f_sum = sum(lndet_p5(p) for p in p5s)
    return -0.5 * (f_sum - N5 * eps_inf)


def run_part1_5d_lattice_casimir_and_nogo() -> dict:
    print("\n[Part 1] Direct 1-Loop 5D Lattice Casimir Energy (r = 4/5 4-Diamond) & Mod 53 Part 1 No-Go...", flush=True)
    t0 = time.perf_counter()

    # Exact continuum 5D S^1 Casimir coefficients (circumference L, d^4k/(2pi)^4):
    #   Periodic real scalar:     V_Cas = -3 zeta(5) / (4 pi^2 L^4)  = -0.07879706 / L^4  (ATTRACTIVE)
    #   Antiperiodic real scalar: V_Cas = +(15/16)*3 zeta(5)/(4 pi^2 L^4) = +0.07387224 / L^4 (REPULSIVE)
    #   Periodic 4-comp Dirac:    V_Cas = +3 zeta(5) / (pi^2 L^4)    = +0.31518824 / L^4  (REPULSIVE!)
    #   Antiperiodic 4-comp Dirac:V_Cas = -45 zeta(5) / (16 pi^2 L^4)= -0.29548898 / L^4  (ATTRACTIVE!)
    c_cont_bos_P = -3.0 * ZETA_5 / (4.0 * math.pi ** 2)
    c_cont_bos_AP = +45.0 * ZETA_5 / (64.0 * math.pi ** 2)
    c_cont_dirac_P = +3.0 * ZETA_5 / (math.pi ** 2)
    c_cont_dirac_AP = -45.0 * ZETA_5 / (16.0 * math.pi ** 2)

    # Verify continuum coefficients by direct numerical quadrature of x^3 ln(1 -/+ e^{-x})
    q_P, _ = quad(lambda x: (x ** 3) * math.log1p(-math.exp(-x)), 0.0, 40.0, epsabs=1e-14, epsrel=1e-13, limit=200)
    q_AP, _ = quad(lambda x: (x ** 3) * math.log1p(math.exp(-x)), 0.0, 40.0, epsabs=1e-14, epsrel=1e-13, limit=200)
    assert abs(q_P / (8.0 * math.pi ** 2) - c_cont_bos_P) < 1e-12
    assert abs(q_AP / (8.0 * math.pi ** 2) - c_cont_bos_AP) < 1e-12

    # 1. Exact transfer-matrix vs direct ln det(D^dag D) verification across random k, M5 in {0, 1}, N5 in {4, 8}
    rng_chk = np.random.default_rng(20260511)
    max_tm_vs_direct_abs_err = 0.0
    max_tm_vs_direct_rel_n4 = 0.0
    for M5_t in (0.0, 1.0):
        for _ in range(4):
            kv = rng_chk.uniform(-0.8, 0.8, size=4)
            z_in = _batch_r45_transfer_z_in(kv[None, :], M5_t)[0]
            for N5_t in (4, 8):
                for ap, sgn in ((False, -1.0), (True, +1.0)):
                    v_dir = _direct_lndet_casimir_pointwise(kv, M5_t, N5_t, ap)
                    v_tm = float(-2.0 * np.sum(np.log(np.abs(1.0 + sgn * (z_in ** N5_t)))))
                    aerr = abs(v_dir - v_tm)
                    max_tm_vs_direct_abs_err = max(max_tm_vs_direct_abs_err, aerr)
                    if N5_t == 4:
                        max_tm_vs_direct_rel_n4 = max(max_tm_vs_direct_rel_n4, aerr / max(abs(v_dir), 1e-15))
    assert max_tm_vs_direct_abs_err < 1e-12, f"Transfer-matrix vs direct ln det abs err: {max_tm_vs_direct_abs_err}"
    assert max_tm_vs_direct_rel_n4 < 1e-10, f"Transfer-matrix vs direct ln det rel err (N5=4): {max_tm_vs_direct_rel_n4}"
    max_tm_vs_direct_err = max_tm_vs_direct_rel_n4

    # 2. Exact 4D Brillouin-Zone quadrature for M_5 = 0 (massless) and 5D scalar control:
    #    Split exact Wigner-Seitz BZ into:
    #      (a) Spherical core |k| <= R_ball = 2.0 (inscribed radius R_in = 2.5133) via
    #          64-pt Gauss-Legendre radial cubic map r = R_ball * t^3  x  120-vertex exact
    #          degree-11 spherical 600-cell design on S^3!
    #      (b) Smooth exterior Wigner-Seitz BZ |k| > R_ball on uniform Nk = 10 grid.
    R_ball = 2.0
    Nr = 64
    xi, wi = np.polynomial.legendre.leggauss(Nr)
    t_r = 0.5 * (xi + 1.0)
    wt_r = 0.5 * wi
    r_vals = R_ball * (t_r ** 3)
    dr_vals = 3.0 * R_ball * (t_r ** 2) * wt_r
    w_r = (r_vals ** 3) * dr_vals / (8.0 * math.pi ** 2)
    k_sph = (r_vals[:, None, None] * V600_120[None, :, :]).reshape(-1, 4)
    w_sph = np.repeat(w_r / float(len(V600_120)), len(V600_120))

    shifts_G = np.array(
        [[a, b, c, d] for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) for d in (-1, 0, 1)],
        dtype=np.float64,
    ) @ B_RECIP_A4
    Nk_out = 10
    u1_out = (np.arange(Nk_out, dtype=np.float64) + 0.5) / float(Nk_out) - 0.5
    U0, U1, U2, U3 = np.meshgrid(u1_out, u1_out, u1_out, u1_out, indexing="ij")
    k_raw = np.stack([U0.ravel(), U1.ravel(), U2.ravel(), U3.ravel()], axis=1) @ B_RECIP_A4
    dists = np.linalg.norm(k_raw[:, None, :] - shifts_G[None, :, :], axis=2)
    k_ws = k_raw - shifts_G[np.argmin(dists, axis=1)]
    mask_out = np.linalg.norm(k_ws, axis=1) > R_ball
    k_out = k_ws[mask_out]
    w_out = np.full(len(k_out), 1.0 / (float(Nk_out ** 4) * V_CELL_A4), dtype=np.float64)

    # Check exact unit 5D velocity v_4 = v_5 = 1.000000 of M_5 = 0 r = 4/5 operator
    z_small_k = _batch_r45_transfer_z_in(np.array([[1e-4, 0.0, 0.0, 0.0]]), 0.0)[0]
    g_small_k = np.sort(-np.log(np.abs(z_small_k)))
    v5_dirac_ratio = float(g_small_k[0] / 1e-4)
    optical_gap_ln9 = float(g_small_k[2])
    assert abs(v5_dirac_ratio - 1.0) < 1e-6, f"Expected unit 5D Dirac velocity, got {v5_dirac_ratio}"
    assert abs(optical_gap_ln9 - math.log(9.0)) < 1e-6

    # Compute transfer eigenvalues for M_5 = 0 on spherical core + outer WS BZ
    z_sph_m0 = _batch_r45_transfer_z_in(k_sph, 0.0)
    z_out_m0 = _batch_r45_transfer_z_in(k_out, 0.0)

    # 3. Massive M_5 = 1.0 bulk fermion: smooth integrand everywhere on BZ_4 -> uniform Nk = 14 grid
    Nk_m1 = 14
    u1_m1 = (np.arange(Nk_m1, dtype=np.float64) + 0.5) / float(Nk_m1) - 0.5
    M0, M1, M2, M3 = np.meshgrid(u1_m1, u1_m1, u1_m1, u1_m1, indexing="ij")
    k_m1 = np.stack([M0.ravel(), M1.ravel(), M2.ravel(), M3.ravel()], axis=1) @ B_RECIP_A4
    w_m1 = 1.0 / (float(Nk_m1 ** 4) * V_CELL_A4)
    z_m1 = _batch_r45_transfer_z_in(k_m1, 1.0)
    gamma_m1_grid_min = float(np.min(-np.log(np.abs(z_m1))))

    # 4. Massless 5D Real Scalar Lattice Control on hypercubic 4D BZ [-pi, pi]^4 (exact z_s(k)):
    #    For 5D lattice Laplacian hat_k^2 + 4 sin^2(p5/2), 1-loop Casimir integrand is
    #      Delta_F^{bos, P/AP}(k; N_5) = +ln |1 -/+ z_s(k)^{N_5}|
    #    where z_s(k) = 1 + hat_k^2/2 - sqrt(hat_k^2 + hat_k^4/4).
    #    Spherical core |k| <= 2.5 (inscribed radius pi = 3.1416) + outer cube [-pi, pi]^4.
    R_sc = 2.5
    r_sc = R_sc * (t_r ** 3)
    dr_sc = 3.0 * R_sc * (t_r ** 2) * wt_r
    w_r_sc = (r_sc ** 3) * dr_sc / (8.0 * math.pi ** 2)
    k_sc_sph = (r_sc[:, None, None] * V600_120[None, :, :]).reshape(-1, 4)
    w_sc_sph = np.repeat(w_r_sc / float(len(V600_120)), len(V600_120))
    hk2_sph = np.sum(4.0 * np.sin(0.5 * k_sc_sph) ** 2, axis=1)
    z_sc_sph = 1.0 + 0.5 * hk2_sph - np.sqrt(hk2_sph + 0.25 * hk2_sph * hk2_sph)

    u_hc = (np.arange(10, dtype=np.float64) + 0.5) / 10.0 - 0.5
    H0, H1, H2, H3 = np.meshgrid(u_hc, u_hc, u_hc, u_hc, indexing="ij")
    k_hc = (2.0 * math.pi) * np.stack([H0.ravel(), H1.ravel(), H2.ravel(), H3.ravel()], axis=1)
    m_hc_out = np.linalg.norm(k_hc, axis=1) > R_sc
    k_sc_out = k_hc[m_hc_out]
    w_sc_out = np.full(len(k_sc_out), 1.0 / float(10 ** 4), dtype=np.float64)
    hk2_out = np.sum(4.0 * np.sin(0.5 * k_sc_out) ** 2, axis=1)
    z_sc_out = 1.0 + 0.5 * hk2_out - np.sqrt(hk2_out + 0.25 * hk2_out * hk2_out)

    # Evaluate across N_5 in {2, 3, 4, 6, 8, 10, 12, 16, 20, 24, 30, 36} plus asymptotic controls {60, 100}
    N5_scan = [2, 3, 4, 6, 8, 10, 12, 16, 20, 24, 30, 36]
    N5_asym = [60, 100]
    table_casimir = []
    for N5 in N5_scan + N5_asym:
        v_m0_P = float(
            np.sum(w_sph * (-2.0 * np.sum(np.log(np.abs(1.0 - z_sph_m0 ** N5)), axis=1)))
            + np.sum(w_out * (-2.0 * np.sum(np.log(np.abs(1.0 - z_out_m0 ** N5)), axis=1)))
        )
        v_m0_AP = float(
            np.sum(w_sph * (-2.0 * np.sum(np.log(np.abs(1.0 + z_sph_m0 ** N5)), axis=1)))
            + np.sum(w_out * (-2.0 * np.sum(np.log(np.abs(1.0 + z_out_m0 ** N5)), axis=1)))
        )
        v_sc_P = float(
            np.sum(w_sc_sph * np.log(np.abs(1.0 - z_sc_sph ** N5)))
            + np.sum(w_sc_out * np.log(np.abs(1.0 - z_sc_out ** N5)))
        )
        v_sc_AP = float(
            np.sum(w_sc_sph * np.log(np.abs(1.0 + z_sc_sph ** N5)))
            + np.sum(w_sc_out * np.log(np.abs(1.0 + z_sc_out ** N5)))
        )
        if N5 <= 36:
            v_m1_P = float(w_m1 * np.sum(-2.0 * np.sum(np.log(np.abs(1.0 - z_m1 ** N5)), axis=1)))
            v_m1_AP = float(w_m1 * np.sum(-2.0 * np.sum(np.log(np.abs(1.0 + z_m1 ** N5)), axis=1)))
        else:
            v_m1_P = None
            v_m1_AP = None

        row = {
            "N5": int(N5),
            "V_r45_M0_P": v_m0_P,
            "V_r45_M0_AP": v_m0_AP,
            "C5_eff_r45_M0_P": float(v_m0_P * (N5 ** 4)),
            "C5_eff_r45_M0_AP": float(v_m0_AP * (N5 ** 4)),
            "rel_err_M0_P_pct": float(100.0 * (v_m0_P * (N5 ** 4) / c_cont_dirac_P - 1.0)),
            "rel_err_M0_AP_pct": float(100.0 * (v_m0_AP * (N5 ** 4) / c_cont_dirac_AP - 1.0)),
            "V_scalar_P": v_sc_P,
            "V_scalar_AP": v_sc_AP,
            "C5_eff_scalar_P": float(v_sc_P * (N5 ** 4)),
            "C5_eff_scalar_AP": float(v_sc_AP * (N5 ** 4)),
            "rel_err_scalar_P_pct": float(100.0 * (v_sc_P * (N5 ** 4) / c_cont_bos_P - 1.0)),
            "rel_err_scalar_AP_pct": float(100.0 * (v_sc_AP * (N5 ** 4) / c_cont_bos_AP - 1.0)),
            "V_r45_M1_P": v_m1_P,
            "V_r45_M1_AP": v_m1_AP,
            "V_r45_M0_P_per_cell": float(v_m0_P * V_CELL_A4),
            "V_r45_M1_P_per_cell": float(v_m1_P * V_CELL_A4) if v_m1_P is not None else None,
        }
        table_casimir.append(row)

    # Assert < 1% convergence to exact continuum 5D Casimir coefficients at N_5 = 100!
    row_100 = [r for r in table_casimir if r["N5"] == 100][0]
    row_36 = [r for r in table_casimir if r["N5"] == 36][0]
    assert abs(row_100["rel_err_M0_P_pct"]) < 1.0, f"M5=0 Dirac P did not match continuum <1%: {row_100['rel_err_M0_P_pct']}%"
    assert abs(row_100["rel_err_M0_AP_pct"]) < 1.0, f"M5=0 Dirac AP did not match continuum <1%: {row_100['rel_err_M0_AP_pct']}%"
    assert abs(row_100["rel_err_scalar_P_pct"]) < 1.0, f"Scalar P did not match continuum <1%: {row_100['rel_err_scalar_P_pct']}%"
    assert abs(row_100["rel_err_scalar_AP_pct"]) < 1.0, f"Scalar AP did not match continuum <1%: {row_100['rel_err_scalar_AP_pct']}%"

    # Fit exponential decay rate of massive M_5 = 1.0 Casimir energy V_M1_P ~ A * N_5^{-2} * exp(-gamma * N_5)
    ns_fit = np.array([r["N5"] for r in table_casimir if 12 <= r["N5"] <= 36], dtype=np.float64)
    ys_fit = np.array([math.log(r["V_r45_M1_P"] * (r["N5"] ** 2)) for r in table_casimir if 12 <= r["N5"] <= 36])
    slope_exp, _ = np.polyfit(ns_fit, ys_fit, 1)
    gamma_casimir_fit = float(-slope_exp)
    assert abs(gamma_casimir_fit - GAMMA_BULK_LP047) < 0.03, f"Massive Casimir decay rate mismatch: {gamma_casimir_fit}"
    assert row_36["V_r45_M1_P"] < 1e-13, "Expected massive M5=1.0 Casimir energy < 1e-13 at N5=36!"

    # 5. Exact Module 53 Part 1 Verification & Power-Law No-Go Audit for 24 Bulk Dirac Species!
    #    Best-case repulsive power-law Casimir: 24 massless periodic Dirac species.
    C5_24D_cont = 24.0 * c_cont_dirac_P  # +7.564518 per unit 4D volume (a = d_nn = 1)
    C5_24D_lat36 = 24.0 * row_36["C5_eff_r45_M0_P"]  # +7.73986
    C5_24D_cell = C5_24D_cont * V_CELL_A4

    def V_casimir5(L5: float, C5: float, L: float) -> float:
        return L5 * L + C5 / (L ** 4)

    def L_cas_exact(L5: float, C5: float) -> float:
        return (4.0 * C5 / L5) ** 0.2

    # Verify Module 53 Part 1 theorem identities to < 1e-13 across benchmark tensions
    mod53_p1_checks = []
    max_mod53_p1_err = 0.0
    for Lam5_test in (1.0, 0.1, 1e-3, 4.0 * C5_24D_cont / (35.0 ** 5)):
        L0 = L_cas_exact(Lam5_test, C5_24D_cont)
        dV = Lam5_test - 4.0 * C5_24D_cont / (L0 ** 5)
        d2V = 20.0 * C5_24D_cont / (L0 ** 6)
        V0 = V_casimir5(Lam5_test, C5_24D_cont, L0)
        V0_th = 1.25 * Lam5_test * L0
        # Numerical root-finding of stationarity dV/dL = 0 (< 1e-14) + strict convexity verification!
        L_root = float(brentq(lambda x: Lam5_test - 4.0 * C5_24D_cont / (x ** 5), 0.1 * L0, 5.0 * L0, xtol=1e-15, rtol=1e-15))
        err_L = abs(L_root - L0) / L0
        err_V = abs(V0 - V0_th) / V0_th
        err_dV = abs(dV) / Lam5_test
        max_mod53_p1_err = max(max_mod53_p1_err, err_L, err_V, err_dV)
        assert d2V > 0.0
        assert all(V0 < V_casimir5(Lam5_test, C5_24D_cont, L0 * f_mul) for f_mul in (0.5, 0.9, 1.1, 2.0))
        mod53_p1_checks.append({
            "Lambda_5": float(Lam5_test),
            "L_cas": float(L0),
            "V_min": float(V0),
            "d2V_min": float(d2V),
            "rel_err_L_min": float(err_L),
            "rel_err_V_min": float(err_V),
            "rel_err_stat": float(err_dV),
        })
    assert max_mod53_p1_err < 1e-13

    N_target = 35.0
    tuning_factor_35 = int(round(N_target ** 5))
    assert tuning_factor_35 == 52521875  # Exact Module 53 Part 1 integer!
    ratio_Lam5_over_4C5_for_35 = 1.0 / float(tuning_factor_35)
    Lam5_required_24D_massless = 4.0 * C5_24D_cont / float(tuning_factor_35)
    L_cas_natural_O1_24D = L_cas_exact(1.0, C5_24D_cont)
    L_cas_natural_O1_cell = L_cas_exact(1.0, C5_24D_cell)
    # Massive M_5 = 1.0 force at N_5 = 35: -dV_M1/dN_5 ~ gamma_bulk * 24 * V_M1(35)
    V_m1_35_24D = 24.0 * (row_36["V_r45_M1_P"] * math.exp(GAMMA_BULK_LP047) * (36.0 / 35.0) ** 2)
    Lam5_required_24D_massive_M1 = GAMMA_BULK_LP047 * V_m1_35_24D

    rt = time.perf_counter() - t0
    print(f"  Transfer-matrix vs direct ln det max rel err: {max_tm_vs_direct_err:.2e}", flush=True)
    print(f"  M5=0 Dirac P at N5=36: C5_eff={row_36['C5_eff_r45_M0_P']:+.5f} (err={row_36['rel_err_M0_P_pct']:+.2f}%); at N5=100: {row_100['C5_eff_r45_M0_P']:+.5f} (err={row_100['rel_err_M0_P_pct']:+.3f}%)", flush=True)
    print(f"  Scalar P     at N5=36: C5_eff={row_36['C5_eff_scalar_P']:+.5f} (err={row_36['rel_err_scalar_P_pct']:+.2f}%); at N5=100: {row_100['C5_eff_scalar_P']:+.5f} (err={row_100['rel_err_scalar_P_pct']:+.3f}%)", flush=True)
    print(f"  M5=1.0 Massive Bulk at N5=36: V_P = {row_36['V_r45_M1_P']:.3e} (fit gamma={gamma_casimir_fit:.4f} vs LP047 {GAMMA_BULK_LP047:.4f}!)", flush=True)
    print(f"  Mod 53 Part 1 No-Go (24D massless): L_cas(Lambda_5=1)={L_cas_natural_O1_24D:.3f}; N5=35 needs Lambda_5/(4C5)={ratio_Lam5_over_4C5_for_35:.4e} (5.252e7x tuning!)", flush=True)
    print(f"  Part 1 completed in {rt:.2f}s", flush=True)

    return {
        "runtime_seconds": rt,
        "continuum_5d_exact_coefficients": {
            "boson_periodic_real_scalar": c_cont_bos_P,
            "boson_antiperiodic_real_scalar": c_cont_bos_AP,
            "dirac_periodic_4comp_repulsive": c_cont_dirac_P,
            "dirac_antiperiodic_4comp_attractive": c_cont_dirac_AP,
            "note_sign_convention": "On S^1 of circumference L: periodic real scalar = -3*zeta(5)/(4*pi^2 L^4) [attractive]; periodic 4-comp Dirac = +3*zeta(5)/(pi^2 L^4) [repulsive, C_5 > 0]; antiperiodic 4-comp Dirac = -45*zeta(5)/(16*pi^2 L^4) [attractive, C_5 < 0].",
        },
        "operator_dispersion_checks": {
            "v5_dirac_ratio_M0": v5_dirac_ratio,
            "optical_sublattice_gap_M0": optical_gap_ln9,
            "transfer_matrix_vs_direct_lndet_max_rel_err": max_tm_vs_direct_err,
            "gamma_bulk_M1_grid_min": gamma_m1_grid_min,
            "gamma_bulk_M1_casimir_exp_fit": gamma_casimir_fit,
            "gamma_bulk_LP047_ref": GAMMA_BULK_LP047,
        },
        "casimir_N5_table": table_casimir,
        "mod53_part1_nogo_audit": {
            "C5_24D_massless_continuum": C5_24D_cont,
            "C5_24D_massless_lat36": C5_24D_lat36,
            "C5_24D_massless_per_cell": C5_24D_cell,
            "L_cas_at_O1_Lambda5_1p0_vol": L_cas_natural_O1_24D,
            "L_cas_at_O1_Lambda5_1p0_cell": L_cas_natural_O1_cell,
            "tuning_factor_N5_35_exact": tuning_factor_35,
            "ratio_Lambda5_over_4C5_for_N5_35": ratio_Lam5_over_4C5_for_35,
            "Lambda5_required_24D_massless_N5_35": Lam5_required_24D_massless,
            "Lambda5_required_24D_massive_M1_N5_35": Lam5_required_24D_massive_M1,
            "massive_M1_tuning_factor": float(1.0 / Lam5_required_24D_massive_M1),
            "mod53_p1_verification_checks": mod53_p1_checks,
            "max_mod53_p1_rel_err": max_mod53_p1_err,
        },
    }


# ===========================================================================
# PART 2: Exact Warped AdS_5 Goldberger-Wise BVP, V_GW_exact vs V_GW_lead,
#         Full Coupled 5D Einstein-Scalar Backreaction (DFGK) & Radion Mass
# ===========================================================================
def V_GW_exact_delta_scaled(kL: float, k: float, eps: float, v0: float, vL: float, kL_ref: float) -> float:
    """
    Cancellation-free scaled u-dependent part of Module 53's V_GW_exact:
      (V_GW_exact(u) - k*eps*v0^2) * exp(4 * kL_ref)
    eliminating 10^{-66} float64 subtraction cancellation against the UV constant k*eps*v0^2!
    """
    u_eps = math.exp(-eps * kL)
    u_den = math.exp(-(4.0 + 2.0 * eps) * kL)
    pref = k * math.exp(-4.0 * (kL - kL_ref))
    return pref * (((4.0 + 2.0 * eps) * ((vL - v0 * u_eps) ** 2)) / (1.0 - u_den) - eps * (vL ** 2))


def V_GW_lead_scaled(kL: float, k: float, eps: float, v0: float, vL: float, kL_ref: float) -> float:
    """Leading GW potential V_GW_lead(u) * exp(4 * kL_ref) with c = k * (4 + 2*eps)."""
    u_eps = math.exp(-eps * kL)
    pref = k * (4.0 + 2.0 * eps) * math.exp(-4.0 * (kL - kL_ref))
    return pref * ((vL - v0 * u_eps) ** 2)


def run_part2_warped_gw_and_dfgk_backreaction() -> dict:
    print("\n[Part 2] Exact Warped AdS_5 Goldberger-Wise BVP, DFGK Coupled Backreaction & Radion Mass...", flush=True)
    t0 = time.perf_counter()

    k = 1.0
    v0 = 10.0
    vL = 1.0
    eps = EPS_HALF
    m2 = (k ** 2) * eps * (4.0 + eps)
    assert abs(m2 - 0.25) < 1e-15
    assert 61.0 / 1000.0 < eps < 62.0 / 1000.0

    # 1. Exact BVP Verification of Module 53 Part 2 across kL in [5, 50] via backward DOP853 + quad!
    kL_bvp_list = [5.0, 10.0, 15.0, 20.0, 30.0, 35.0, 37.408283844727, 45.0, 50.0]
    bvp_rows = []
    max_bvp_rel_err = 0.0
    max_quad_rel_err = 0.0

    def rhs_back_gw(s: float, Y: np.ndarray) -> list[float]:
        # s = L - y: phi_ss + 4 k phi_s - m^2 phi = 0 (strictly damped in growing mode!)
        return [Y[1], -4.0 * k * Y[1] + m2 * Y[0]]

    for kL_val in kL_bvp_list:
        L = kL_val / k
        u = math.exp(-kL_val)
        sol1 = solve_ivp(rhs_back_gw, [0.0, L], [vL, 0.0], method="DOP853", rtol=1e-13, atol=1e-15, max_step=0.25, dense_output=True)
        sol2 = solve_ivp(rhs_back_gw, [0.0, L], [0.0, 1.0], method="DOP853", rtol=1e-13, atol=1e-15, max_step=0.25, dense_output=True)
        alpha = (v0 - float(sol1.y[0, -1])) / float(sol2.y[0, -1])

        den = 1.0 - u ** (4.0 + 2.0 * eps)
        A_hat = (vL - v0 * (u ** eps)) / den  # = gwA * exp((4+eps) k L)
        B_amp = (v0 - vL * (u ** (4.0 + eps))) / den

        ys = np.linspace(0.0, L, 250)
        ss = L - ys
        phi_num = sol1.sol(ss)[0] + alpha * sol2.sol(ss)[0]
        phi_ex = A_hat * np.exp(-(4.0 + eps) * k * ss) + B_amp * np.exp(-eps * k * ys)
        bvp_err = float(np.max(np.abs(phi_num - phi_ex)) / max(v0, vL))
        max_bvp_rel_err = max(max_bvp_rel_err, bvp_err)

        # Direct quad integration of exp(-4ky) (phi'^2 + m^2 phi^2) on boundary-layer-aware subintervals
        def integrand_num(y: float) -> float:
            s = L - y
            v = sol1.sol(s) + alpha * sol2.sol(s)
            phi_v = float(v[0])
            dphi_dy = -float(v[1])
            return math.exp(-4.0 * k * y) * (dphi_dy * dphi_dy + m2 * phi_v * phi_v)

        pts = sorted(set([0.0, min(2.0 / k, 0.25 * L), min(8.0 / k, 0.5 * L), max(L - 8.0 / k, 0.5 * L), max(L - 2.0 / k, 0.75 * L), L]))
        I_num = 0.0
        for a_p, b_p in zip(pts[:-1], pts[1:]):
            val, _ = quad(integrand_num, a_p, b_p, epsabs=1e-15, epsrel=1e-13, limit=200)
            I_num += val
        I_ex = k * eps * (v0 ** 2) + k * ((4.0 + 2.0 * eps) * (u ** 4) * ((vL - v0 * (u ** eps)) ** 2)) / den - k * eps * (u ** 4) * (vL ** 2)
        quad_err = abs(I_num - I_ex) / abs(I_ex)
        max_quad_rel_err = max(max_quad_rel_err, quad_err)
        bvp_rows.append({
            "kL": float(kL_val),
            "u": float(u),
            "bvp_profile_max_rel_err": bvp_err,
            "action_integral_num": float(I_num),
            "V_GW_exact_formula": float(I_ex),
            "action_integral_rel_err": float(quad_err),
        })

    assert max_bvp_rel_err < 1e-12, f"BVP profile error exceeded 1e-12: {max_bvp_rel_err}"
    assert max_quad_rel_err < 1e-12, f"Action integral error exceeded 1e-12: {max_quad_rel_err}"

    # 2. Exact Minima: V_GW_lead vs. V_GW_exact (uncompensated) vs. V_GW_exact + RS1 IR counterterm
    kL_lead_star = math.log(v0 / vL) / eps
    u_lead_star = math.exp(-kL_lead_star)
    assert 35.0 < kL_lead_star < 38.0  # Module 53 Part 2 theorem!

    # Exact stationarity d(V_GW_exact)/d(kL) = 0 via brentq (< 1e-14!) + minimize_scalar cross-check:
    def _dV_GW_exact_dkL_scaled(kL_v: float) -> float:
        # Exact derivative of V_GW_exact_delta_scaled w.r.t. kL (remember d(u^p)/d(kL) = -p u^p)
        u_eps = math.exp(-eps * kL_v)
        u_den = math.exp(-(4.0 + 2.0 * eps) * kL_v)
        den = 1.0 - u_den
        c_g = 4.0 + 2.0 * eps
        diff = vL - v0 * u_eps
        # f(kL) = k * e^{-4(kL-kL_ref)} * [ c_g * diff^2 / den - eps * vL^2 ]
        # df/dkL = k * e^{-4(kL-kL_ref)} * { -4*(c_g*diff^2/den - eps*vL^2)
        #            + [ 2*c_g*diff*(eps*v0*u_eps)*den - c_g*diff^2*(c_g*u_den) ] / den^2 }
        term_main = c_g * (diff * diff) / den - eps * (vL * vL)
        term_inner = (2.0 * c_g * diff * (eps * v0 * u_eps) * den - c_g * (diff * diff) * (c_g * u_den)) / (den * den)
        return k * math.exp(-4.0 * (kL_v - kL_lead_star)) * (-4.0 * term_main + term_inner)

    kL_exact_star = float(brentq(_dV_GW_exact_dkL_scaled, 34.0, 37.4, xtol=1e-15, rtol=1e-15))
    u_exact_star = math.exp(-kL_exact_star)
    res_ex_chk = minimize_scalar(
        lambda x: V_GW_exact_delta_scaled(x, k, eps, v0, vL, kL_lead_star),
        bounds=(32.0, 40.0),
        method="bounded",
        options={"xatol": 1e-12},
    )
    assert abs(res_ex_chk.x - kL_exact_star) < 1e-6
    assert 35.0 < kL_exact_star < 38.0  # Exact uncompensated minimum ALSO lands cleanly in (35, 38)!

    # Analytical asymptotic check for uncompensated V_GW_exact minimum (dropping O(u^{4+2eps}) ~ 10^{-64}):
    a_q = (4.0 + 2.0 * eps) * (4.0 + 2.0 * eps)
    b_q = -(4.0 + 2.0 * eps) * (8.0 + 2.0 * eps)
    c_q = 4.0 * (4.0 + 2.0 * eps) - 4.0 * eps
    z_star_asym = (-b_q + math.sqrt(b_q * b_q - 4.0 * a_q * c_q)) / (2.0 * a_q)
    kL_exact_asym = kL_lead_star - math.log(z_star_asym) / eps
    assert abs(kL_exact_star - kL_exact_asym) < 1e-12

    # With RS1 IR brane-tension counterterm +k*eps*vL^2*u^4, exact minimum matches kL_lead_star to < 1e-13!
    def _dV_comp_dkL_scaled(kL_v: float) -> float:
        return _dV_GW_exact_dkL_scaled(kL_v) - 4.0 * k * eps * (vL * vL) * math.exp(-4.0 * (kL_v - kL_lead_star))

    kL_comp_star = float(brentq(_dV_comp_dkL_scaled, 36.0, 37.8, xtol=1e-15, rtol=1e-15))
    assert abs(kL_comp_star - kL_lead_star) < 1e-13

    # Curve grid for Panel B
    kL_curve = np.linspace(33.5, 40.5, 281)
    V_lead_curve = [float(V_GW_lead_scaled(x, k, eps, v0, vL, kL_lead_star)) for x in kL_curve]
    V_exact_curve = [float(V_GW_exact_delta_scaled(x, k, eps, v0, vL, kL_lead_star)) for x in kL_curve]
    V_comp_curve = [
        float(V_GW_exact_delta_scaled(x, k, eps, v0, vL, kL_lead_star) + k * eps * (vL ** 2) * math.exp(-4.0 * (x - kL_lead_star)))
        for x in kL_curve
    ]

    # 3. 2D O(1) Naturalness Map: (m/k in [0.35, 0.70], v0/vL in [2, 20])
    mk_grid = np.linspace(0.35, 0.70, 71)
    vr_grid = np.linspace(2.0, 20.0, 73)
    eps_grid = np.sqrt(4.0 + mk_grid ** 2) - 2.0  # Exact root of eps*(4 + eps) = (m/k)^2
    kL_map = np.log(vr_grid)[:, None] / eps_grid[None, :]  # shape (len(vr), len(mk))
    frac_in_32_38 = float(np.mean((kL_map >= 32.0) & (kL_map <= 38.0)))
    frac_in_34_38 = float(np.mean((kL_map >= 34.0) & (kL_map <= 38.0)))

    # 4. Full Nonlinear Coupled 5D Einstein-Scalar Backreaction (Exact DFGK Superpotential Method!)
    #    W(Phi) = 6 k / kappa_5^2 - (1/2) u_W Phi^2,  with u_W = 2 eps k matching probe limit:
    #      Phi'(y) = (1/2) dW/dPhi = -eps k Phi  =>  Phi(y) = v_0 exp(-eps k y)
    #      A'(y)   = (kappa_5^2 / 6) W(Phi) = k - (kappa_5^2 v_0^2 / 6) eps k exp(-2 eps k y)
    #      A(y)    = k y + (beta_back / 2) (exp(-2 eps k y) - 1),   beta_back = kappa_5^2 v_0^2 / 6
    #    Full 2nd-order coupled Einstein-scalar ODEs:
    #      A'' = (kappa_5^2 / 3) (Phi')^2,    Phi'' = 4 A' Phi' + dV/dPhi,
    #      V(Phi) = (1/8) (W')^2 - (kappa_5^2 / 6) W^2,
    #      Hamiltonian constraint: 6 (A')^2 - kappa_5^2 (0.5 (Phi')^2 - V(Phi)) == 0.
    uW = 2.0 * eps * k
    L_star = kL_lead_star / k
    beta_scan = [0.0, 0.01, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30]
    dfgk_rows = []
    max_dfgk_A_err = 0.0
    max_dfgk_phi_err = 0.0
    max_dfgk_ham_err = 0.0

    for beta in beta_scan:
        A_L_exact = k * L_star - 0.5 * beta * (1.0 - (vL / v0) ** 2)
        dA = A_L_exact - k * L_star
        if beta == 0.0:
            dfgk_rows.append({
                "beta_back": 0.0,
                "A_L_star": float(A_L_exact),
                "delta_A": 0.0,
                "rel_shift_A_pct": 0.0,
                "warp_ratio_exp_neg_dA": 1.0,
                "ode_err_A": 0.0,
                "ode_err_phi": 0.0,
                "hamiltonian_constraint_err": 0.0,
            })
            continue

        kap5_sq = 6.0 * beta / (v0 ** 2)

        def _dVdPhi(phi_val: float) -> float:
            W_v = (6.0 * k / kap5_sq) - 0.5 * uW * (phi_val ** 2)
            return 0.25 * (uW ** 2) * phi_val + (kap5_sq / 3.0) * W_v * uW * phi_val

        def _rhs_dfgk_back(s: float, Y: np.ndarray) -> list[float]:
            # s = L* - y in [0, L*]: A_s = -A_y < 0, phi_s = -phi_y
            A_v, As_v, phi_v, phis_v = Y
            Ass_v = (kap5_sq / 3.0) * (phis_v ** 2)
            phiss_v = 4.0 * As_v * phis_v + _dVdPhi(phi_v)
            return [As_v, Ass_v, phis_v, phiss_v]

        phi_L = v0 * math.exp(-0.5 * uW * L_star)
        As_L = -(k - (kap5_sq * uW / 12.0) * (phi_L ** 2))
        phis_L = 0.5 * uW * phi_L
        sol = solve_ivp(
            _rhs_dfgk_back,
            [0.0, L_star],
            [A_L_exact, As_L, phi_L, phis_L],
            method="DOP853",
            rtol=1e-13,
            atol=1e-15,
            max_step=0.25,
        )
        ys = L_star - sol.t
        phi_ex = v0 * np.exp(-0.5 * uW * ys)
        A_ex = k * ys + 0.5 * beta * (np.exp(-uW * ys) - 1.0)
        err_A = float(np.max(np.abs(sol.y[0] - A_ex)) / kL_lead_star)
        err_phi = float(np.max(np.abs(sol.y[2] - phi_ex)) / v0)
        W_arr = (6.0 * k / kap5_sq) - 0.5 * uW * (sol.y[2] ** 2)
        V_arr = 0.125 * (uW ** 2) * (sol.y[2] ** 2) - (kap5_sq / 6.0) * (W_arr ** 2)
        ham_err = float(np.max(np.abs(6.0 * (sol.y[1] ** 2) - kap5_sq * (0.5 * (sol.y[3] ** 2) - V_arr))) / (6.0 * k * k))

        max_dfgk_A_err = max(max_dfgk_A_err, err_A)
        max_dfgk_phi_err = max(max_dfgk_phi_err, err_phi)
        max_dfgk_ham_err = max(max_dfgk_ham_err, ham_err)
        dfgk_rows.append({
            "beta_back": float(beta),
            "A_L_star": float(A_L_exact),
            "delta_A": float(dA),
            "rel_shift_A_pct": float(100.0 * dA / kL_lead_star),
            "warp_ratio_exp_neg_dA": float(math.exp(-dA)),
            "ode_err_A": err_A,
            "ode_err_phi": err_phi,
            "hamiltonian_constraint_err": ham_err,
        })

    assert max_dfgk_A_err < 1e-11 and max_dfgk_phi_err < 1e-11 and max_dfgk_ham_err < 1e-11

    # 5. Exact Radion Mass Spectrum (Goldberger-Wise 2000 / Csaki-Graesser-Kribs PRD 63, 065002 (2001))
    #    Coupled Einstein-scalar formula:
    #      m_rad^2 = (4/3) * eps^2 * beta_L * Lambda_IR^2,   beta_L = kappa_5^2 v_L^2 / 6,   Lambda_IR = k e^{-k L*}
    #      First KK graviton: m_KK^(1) = x_1 * Lambda_IR,   x_1 = 3.831706 (first zero of J_1).
    #    Report BOTH:
    #      (a) Scan over beta_L = kappa_5^2 v_L^2 / 6 in [0.01, 0.25] (O(1) IR brane backreaction),
    #      (b) Honest check at fixed v_0 / v_L = 10 where beta_L = beta_back / 100 in [1e-4, 2.5e-3]!
    beta_rad_scan = [0.01, 0.02, 0.05, 0.10, 0.15, 0.20, 0.25]
    ir_scales_GeV = {
        "TeV_ref_3TeV": 3000.0,
        "Top_grav_6p58TeV": 6575.022859040569,
        "Witness_B_22p3TeV": 22269.731608162496,
    }
    radion_scan_betaL = []
    radion_scan_v0vL10 = []
    for b_val in beta_rad_scan:
        ratio_ir_bL = math.sqrt((4.0 / 3.0) * (eps ** 2) * b_val)
        ratio_kk_bL = ratio_ir_bL / J1_FIRST_ZERO
        row_bL = {
            "beta_L": float(b_val),
            "m_rad_over_Lambda_IR": float(ratio_ir_bL),
            "m_rad_over_m_KK1": float(ratio_kk_bL),
            "m_rad_GeV_by_scale": {nm: float(ratio_ir_bL * lam) for nm, lam in ir_scales_GeV.items()},
            "m_KK1_GeV_by_scale": {nm: float(J1_FIRST_ZERO * lam) for nm, lam in ir_scales_GeV.items()},
        }
        radion_scan_betaL.append(row_bL)

        bL_at_10 = b_val / 100.0  # Since v_L / v_0 = 1/10 => beta_L = beta_back / 100
        ratio_ir_10 = math.sqrt((4.0 / 3.0) * (eps ** 2) * bL_at_10)
        radion_scan_v0vL10.append({
            "beta_back_UV": float(b_val),
            "beta_L_IR": float(bL_at_10),
            "m_rad_over_Lambda_IR": float(ratio_ir_10),
            "m_rad_over_m_KK1": float(ratio_ir_10 / J1_FIRST_ZERO),
            "m_rad_GeV_by_scale": {nm: float(ratio_ir_10 * lam) for nm, lam in ir_scales_GeV.items()},
        })

    rt = time.perf_counter() - t0
    dfgk_20 = [r for r in dfgk_rows if abs(r["beta_back"] - 0.20) < 1e-9][0]
    print(f"  BVP max profile err={max_bvp_rel_err:.2e}, quad integral max err={max_quad_rel_err:.2e}", flush=True)
    print(f"  V_GW_lead min: kL*={kL_lead_star:.6f} (u*={u_lead_star:.3e}) | V_GW_exact uncomp min: kL*={kL_exact_star:.6f} (u*={u_exact_star:.3e})", flush=True)
    print(f"  DFGK 2nd-order Einstein-scalar ODE max errs: A={max_dfgk_A_err:.2e}, phi={max_dfgk_phi_err:.2e}, Ham={max_dfgk_ham_err:.2e}", flush=True)
    print(f"  DFGK at beta=0.20 (20% backreaction): A(L*)={dfgk_20['A_L_star']:.4f} (delta_A={dfgk_20['delta_A']:+.4f}, {dfgk_20['rel_shift_A_pct']:+.3f}%!)", flush=True)
    print(f"  Part 2 completed in {rt:.2f}s", flush=True)

    return {
        "runtime_seconds": rt,
        "mod53_O1_benchmark": {
            "m_over_k": 0.5,
            "eps_half": float(eps),
            "v0_over_vL": 10.0,
            "kL_lead_star": float(kL_lead_star),
            "u_lead_star": float(u_lead_star),
            "kL_exact_uncomp_star": float(kL_exact_star),
            "u_exact_uncomp_star": float(u_exact_star),
            "kL_exact_compensated_star": float(kL_comp_star),
            "both_inside_35_38": bool(35.0 < kL_lead_star < 38.0 and 35.0 < kL_exact_star < 38.0),
        },
        "bvp_verification_table": bvp_rows,
        "bvp_max_profile_rel_err": max_bvp_rel_err,
        "bvp_max_quad_rel_err": max_quad_rel_err,
        "potential_curves_panel_b": {
            "kL": kL_curve.tolist(),
            "V_lead_scaled": V_lead_curve,
            "V_exact_scaled": V_exact_curve,
            "V_comp_scaled": V_comp_curve,
        },
        "naturalness_2d_map": {
            "m_over_k_range": [float(mk_grid[0]), float(mk_grid[-1])],
            "v0_over_vL_range": [float(vr_grid[0]), float(vr_grid[-1])],
            "frac_grid_in_32_38": frac_in_32_38,
            "frac_grid_in_34_38": frac_in_34_38,
            "mk_grid": mk_grid.tolist(),
            "vr_grid": vr_grid.tolist(),
            "kL_map": kL_map.tolist(),
        },
        "dfgk_coupled_backreaction": {
            "scan": dfgk_rows,
            "max_ode_err_A": max_dfgk_A_err,
            "max_ode_err_phi": max_dfgk_phi_err,
            "max_hamiltonian_constraint_err": max_dfgk_ham_err,
            "shift_at_beta_0p20_delta_A": dfgk_20["delta_A"],
            "shift_at_beta_0p20_pct": dfgk_20["rel_shift_A_pct"],
        },
        "radion_mass_spectrum": {
            "J1_first_zero": J1_FIRST_ZERO,
            "scan_by_beta_L_IR": radion_scan_betaL,
            "scan_by_beta_back_UV_at_v0vL10": radion_scan_v0vL10,
            "honest_collider_note": (
                "For O(1) IR brane backreaction beta_L = kappa_5^2 v_L^2 / 6 in [0.01, 0.25] at "
                "Lambda_IR = 6.58-22.3 TeV (EXP-LP-047 M_thr), CGK gives m_rad = 47-792 GeV (LHC viable; "
                "m_KK1 = 25-85 TeV). Honestly, if v_0/v_L = 10 AND UV backreaction beta_back <= 0.25, "
                "then beta_L = beta_back/100 <= 0.0025 yields a lighter radion m_rad = 15-79 GeV, "
                "favoring either Lambda_IR >= 20 TeV or milder v_0/v_L ~ 3-5 with smaller eps ~ 0.03-0.04."
            ),
        },
    }


# ===========================================================================
# PART 3: Honest Warped-AdS_5 vs. Flat-Stack Route D' Planck-Scale Audit
#         & Live Spine.clr UV/IR Coherence Phase Diagram (Mod 53 Parts 3 & 4)
# ===========================================================================
def R0_bessel(K: float | np.ndarray):
    """Exact overflow-free Bessel ratio R_0(K) = I_1(K) / I_0(K)."""
    if np.ndim(K) == 0:
        kv = float(K)
        if kv <= 0.0:
            return 0.0
        return float(i1e(kv) / i0e(kv)) if kv > 1e-12 else 0.5 * kv
    arr = np.asarray(K, dtype=np.float64)
    return np.where(arr > 1e-12, i1e(arr) / i0e(arr), np.where(arr > 0.0, 0.5 * arr, 0.0))


def solve_clr_K_star(r: float) -> float:
    """Exact solution K*(r) >= 0 of Spine.clr(eta, 1/r, 0, K) = 0 <=> R_0(K) - (2/r) K = 0."""
    if r <= 4.0:
        return 0.0
    # Upper bound certified by Mod 48/53: 0 < K*(r) < r / 2
    f = lambda K: float(i1e(K) / i0e(K)) - (2.0 / r) * K
    lo = 1e-9
    hi = 0.5 * r
    return float(brentq(f, lo, hi, xtol=1e-15, rtol=1e-15))


def run_part3_warped_vs_flat_and_clr_phase_diagram(part2: dict) -> dict:
    print("\n[Part 3] Honest Warped-AdS_5 vs. Flat-Stack Route D' Audit & Live Spine.clr Phase Diagram...", flush=True)
    t0 = time.perf_counter()

    kL_EW = math.log(M_PL_RED_GEV / V_EW_GEV)  # 36.8305
    kL_EW_unred = math.log(M_PL_GEV / V_EW_GEV)  # 38.4426
    sqrt_8pi = math.sqrt(8.0 * math.pi)
    pref_flat = 2.0 * (math.pi ** 1.5)

    # 1. Head-to-Head Flat-Stack vs. Warped-AdS_5 Route D' Audit across EXP-LP-047 benchmarks!
    #    - Gauge coupling (BOTH flat & warped grow linearly in L/a):
    #        1/alpha_U = (2/pi) * c_F * (L/a)
    #    - Flat-5D gravity:
    #        M_Pl^2 a^2 = (4/pi) * c_R * (L/a)  ==>  N_5 cancels: M_Pl^2 a^2 alpha_U = 2 c_R / c_F!
    #    - Warped-AdS_5 gravity (HONEST SATURATION!):
    #        int_0^L e^{-2 k y} dy = (1 - e^{-2 k L}) / (2 k) -> 1 / (2 k)
    #        M_Pl_warp^2 a^2 = (4/pi) * c_R * (1 - e^{-2 k L*}) / (2 k a) = (2 c_R / (pi k a)) * (1 - e^{-2 k L*})
    #        Reduced 4D Planck mass: M_Pl_bar^2 = M_Pl_warp^2 / (8 pi) = c_R / (4 pi^2 k a^3) = M_5^3 / k
    #        ==> 5D Planck scale in lattice units: M_5 * a = (c_R / (4 pi^2))^{1/3}  (INDEPENDENT of k and L*!)
    #        ==> Implied k * a = (k L*) / (L / a) = (k L*) / N_5*
    #        ==> k / M_5 = (k a) / (c_R / (4 pi^2))^{1/3}
    #        ==> k / M_Pl_bar = (k a) * sqrt(8 pi) / sqrt(2 c_R / (pi k a)) = 2 pi (k a)^{3/2} / sqrt(c_R)
    M5a_TT_1x = (CR_TT_R45 / (4.0 * math.pi ** 2)) ** (1.0 / 3.0)
    M5a_HK_1x = (CR_HK_R45 / (4.0 * math.pi ** 2)) ** (1.0 / 3.0)

    comparison_rows = []
    for bm in BENCHMARKS_LP047:
        inv_aU = bm["inv_aU"]
        aU = 1.0 / inv_aU
        N5_lat = inv_aU / (KG_24D * CF_R45)  # = L / a required by 1/alpha_U
        assert abs(N5_lat - bm["N5_star_24D"]) < 1e-10

        # Flat-stack Route D'
        flat_lam_TT = pref_flat * math.sqrt(CF_R45 * aU / CR_TT_R45)
        flat_lam_HK = pref_flat * math.sqrt(CF_R45 * aU / CR_HK_R45)
        flat_MPl_a_sq_TT = (4.0 / math.pi) * CR_TT_R45 * N5_lat
        flat_MPl_a_sq_HK = (4.0 / math.pi) * CR_HK_R45 * N5_lat
        # Verify exact Mod 49 / Mod 53 Part 3 cutoff identity: M_Pl^2 a^2 alpha_U == 2 c_R / c_F!
        assert abs(flat_MPl_a_sq_TT * aU - 2.0 * CR_TT_R45 / CF_R45) < 1e-13
        assert abs(flat_MPl_a_sq_HK * aU - 2.0 * CR_HK_R45 / CF_R45) < 1e-13

        # Warped-AdS_5 Route D' (setting k L* = N_5_lat [ka = 1] AND k L* = kL_EW [ka = kL_EW / N_5_lat])
        warped_by_mode = {}
        for mode_name, kL_target in [("ka_eq_1_mod53_bridge", N5_lat), ("kL_eq_EW_36p83", kL_EW)]:
            ka = kL_target / N5_lat
            sat_factor = 1.0 - math.exp(-2.0 * kL_target)
            # TT
            MPl_a_sq_w_TT = (2.0 * CR_TT_R45 / (math.pi * ka)) * sat_factor
            ainv_over_MPlbar_TT = sqrt_8pi / math.sqrt(MPl_a_sq_w_TT)
            lam_w_TT = math.pi * ainv_over_MPlbar_TT
            k_over_MPlbar_TT = ka * ainv_over_MPlbar_TT
            k_over_M5_TT = ka / (M5a_TT_1x * (sat_factor ** (1.0 / 3.0)))
            # HK
            MPl_a_sq_w_HK = (2.0 * CR_HK_R45 / (math.pi * ka)) * sat_factor
            ainv_over_MPlbar_HK = sqrt_8pi / math.sqrt(MPl_a_sq_w_HK)
            lam_w_HK = math.pi * ainv_over_MPlbar_HK
            k_over_MPlbar_HK = ka * ainv_over_MPlbar_HK
            k_over_M5_HK = ka / (M5a_HK_1x * (sat_factor ** (1.0 / 3.0)))

            # Species multiplier N_grav / 24 needed to restore k / M_5 <= 1.0 and <= 0.5 at this ka:
            mult_TT_kM5_1 = (k_over_M5_TT ** 3)
            mult_HK_kM5_1 = (k_over_M5_HK ** 3)
            mult_TT_kM5_0p5 = (2.0 * k_over_M5_TT) ** 3
            mult_HK_kM5_0p5 = (2.0 * k_over_M5_HK) ** 3

            warped_by_mode[mode_name] = {
                "kL_target": float(kL_target),
                "k_a": float(ka),
                "saturation_1_minus_exp_neg2kL": float(sat_factor),
                "suppression_vs_flat_MPl2a2": float(2.0 * kL_target / sat_factor),
                "TT": {
                    "M_Pl_sq_a_sq": float(MPl_a_sq_w_TT),
                    "Lambda_pi_a_over_MPl_bar": float(lam_w_TT),
                    "k_over_MPl_bar": float(k_over_MPlbar_TT),
                    "k_over_M5": float(k_over_M5_TT),
                    "perturbative_k_lt_M5": bool(k_over_M5_TT < 1.0),
                    "singlet_species_mult_for_k_eq_M5": float(mult_TT_kM5_1),
                    "singlet_species_mult_for_k_eq_0p5_M5": float(mult_TT_kM5_0p5),
                },
                "HK": {
                    "M_Pl_sq_a_sq": float(MPl_a_sq_w_HK),
                    "Lambda_pi_a_over_MPl_bar": float(lam_w_HK),
                    "k_over_MPl_bar": float(k_over_MPlbar_HK),
                    "k_over_M5": float(k_over_M5_HK),
                    "perturbative_k_lt_M5": bool(k_over_M5_HK < 1.0),
                    "singlet_species_mult_for_k_eq_M5": float(mult_HK_kM5_1),
                    "singlet_species_mult_for_k_eq_0p5_M5": float(mult_HK_kM5_0p5),
                },
            }

        comparison_rows.append({
            "id": bm["id"],
            "label": bm["label"],
            "short": bm["short"],
            "inv_aU": float(inv_aU),
            "inv_a_em_U": float(bm["inv_a_em_U"]),
            "N5_star_24D": float(N5_lat),
            "flat_stack": {
                "Lambda_pi_dnn_TT_over_MPl_bar": float(flat_lam_TT),
                "Lambda_pi_dnn_HK_over_MPl_bar": float(flat_lam_HK),
                "Lambda_pi_aeff_TT_over_MPl_bar": float(flat_lam_TT / A_EFF_A4),
                "Lambda_pi_aeff_HK_over_MPl_bar": float(flat_lam_HK / A_EFF_A4),
                "stabilized_at_O1": False,
            },
            "warped_ads5": warped_by_mode,
        })

    # Species-count sweep curve at k*a = 1.0 for Panel E
    mult_grid = np.geomspace(1.0, 200.0, 80)
    k_over_M5_TT_curve = 1.0 / (M5a_TT_1x * (mult_grid ** (1.0 / 3.0)))
    k_over_M5_HK_curve = 1.0 / (M5a_HK_1x * (mult_grid ** (1.0 / 3.0)))
    k_over_MPlbar_TT_curve = (2.0 * math.pi) / np.sqrt(CR_TT_R45 * mult_grid)
    k_over_MPlbar_HK_curve = (2.0 * math.pi) / np.sqrt(CR_HK_R45 * mult_grid)

    # 2. Live Spine.clr UV/IR Boundary Phase Diagram (Module 53 Part 4!)
    r_curve = np.linspace(1.0, 30.0, 291)
    K_curve = np.array([solve_clr_K_star(float(rv)) for rv in r_curve])
    F_curve = K_curve * R0_bessel(K_curve)

    # Assert Module 53 Part 4 subcritical melt & supercritical ordering to < 1e-14!
    max_clr_resid = 0.0
    for rv, kv in zip(r_curve, K_curve):
        if rv <= 4.0:
            assert kv == 0.0
        else:
            assert 0.0 < kv < 0.5 * rv
            resid = abs(R0_bessel(kv) - (2.0 / rv) * kv)
            max_clr_resid = max(max_clr_resid, resid)
    assert max_clr_resid < 1e-14, f"Spine.clr equilibrium residual > 1e-14: {max_clr_resid}"
    # Strictly ascending for r > 4
    sup_K = K_curve[r_curve > 4.0]
    assert bool(np.all(np.diff(sup_K) > 0.0))

    # Evaluate exact K* and F_Bessel at EXP-LP-045's 4 living-vacuum UV attractors + near-critical IR branes
    lp045_uv_rows = []
    for att in LP045_ATTRACTORS:
        r_uv = att["r_inf"]
        K_uv = solve_clr_K_star(r_uv)
        F_uv = K_uv * R0_bessel(K_uv)
        # Find exact r_IR producing K_UV / K_IR = 10 (exact Mod 53 Part 4 O(1) witness!)
        K_ir_10 = K_uv / 10.0
        r_ir_10 = 2.0 * K_ir_10 / R0_bessel(K_ir_10)
        assert abs(solve_clr_K_star(r_ir_10) - K_ir_10) < 1e-13
        # Also evaluate at fixed r_IR = 4.08 (2% above critical melt threshold r = 4!)
        K_ir_408 = solve_clr_K_star(4.08)
        kL_at_408 = math.log(K_uv / K_ir_408) / EPS_HALF
        u_at_408 = math.exp(-kL_at_408)
        delta_over_gamma_408 = u_at_408 / (1.0 - u_at_408)
        lp045_uv_rows.append({
            "id": att["id"],
            "label": att["label"],
            "r_UV": float(r_uv),
            "K_UV": float(K_uv),
            "F_Bessel_UV": float(F_uv),
            "r_IR_for_ratio_10": float(r_ir_10),
            "K_IR_for_ratio_10": float(K_ir_10),
            "kL_at_ratio_10": float(math.log(10.0) / EPS_HALF),
            "at_rIR_4p08": {
                "r_IR": 4.08,
                "K_IR": float(K_ir_408),
                "K_UV_over_K_IR": float(K_uv / K_ir_408),
                "kL_GW": float(kL_at_408),
                "u_GW": float(u_at_408),
                "induced_delta_over_gamma": float(delta_over_gamma_408),
            },
        })

    # Verify exact Module 49 stackCapitalExp resolution (Module 53 Part 4!) to < 1e-13!
    #   stackCapitalExp(gamma, delta, L) = (1 - exp(-gamma * L)) * exp(-delta * L)
    #   Unique maximum at L_exp* = (1/gamma) * ln(1 + gamma/delta) = (1/gamma) * kL_GW!
    mod49_bridge_checks = []
    max_mod49_bridge_err = 0.0
    for gam_t, K_ir_t in [(1.0, 0.30), (GAMMA_BULK_LP047, 0.30), (GAMMA_BULK_LP047, solve_clr_K_star(4.08))]:
        K_uv_t = 10.0 * K_ir_t
        r_ir_t = 2.0 * K_ir_t / R0_bessel(K_ir_t)
        r_uv_t = 2.0 * K_uv_t / R0_bessel(K_uv_t)
        u_gw = (K_ir_t / K_uv_t) ** (1.0 / EPS_HALF)
        kL_gw = math.log(K_uv_t / K_ir_t) / EPS_HALF
        dil = u_gw / (1.0 - u_gw)  # inducedDilutionRatio
        delta_t = gam_t * dil
        L_exp_th = kL_gw / gam_t
        L_exp_log = math.log(1.0 + gam_t / delta_t) / gam_t
        # Numerical maximization of stackCapitalExp(gam_t, delta_t, L) — use log(stackCapitalExp) to avoid flat plateau!
        # d/dL [(1 - e^{-g L}) e^{-d L}] = e^{-d L} [ (g + d) e^{-g L} - d ] = 0!
        L_exp_root = float(brentq(lambda L: (gam_t + delta_t) * math.exp(-gam_t * L) - delta_t, 0.5 * L_exp_th, 1.5 * L_exp_th, xtol=1e-15, rtol=1e-15))
        ov_num = math.exp(-gam_t * L_exp_root)
        err_L = abs(L_exp_root - L_exp_th) / L_exp_th
        err_log = abs(L_exp_log - L_exp_th) / L_exp_th
        err_ov = abs(ov_num - u_gw) / u_gw
        max_mod49_bridge_err = max(max_mod49_bridge_err, err_L, err_log, err_ov)
        mod49_bridge_checks.append({
            "gamma": float(gam_t),
            "r_IR": float(r_ir_t),
            "r_UV": float(r_uv_t),
            "K_IR": float(K_ir_t),
            "K_UV": float(K_uv_t),
            "kL_GW": float(kL_gw),
            "u_GW": float(u_gw),
            "induced_delta_over_gamma": float(dil),
            "L_exp_star": float(L_exp_root),
            "gamma_times_L_exp_star": float(gam_t * L_exp_root),
            "rel_err_L_exp": float(err_L),
            "rel_err_overlap": float(err_ov),
        })
    assert max_mod49_bridge_err < 1e-12, f"Mod 49 stackCapitalExp bridge err > 1e-12: {max_mod49_bridge_err}"

    # 2D Spine.clr UV/IR Phase Map for Panel F (zoomed r_IR in [4.005, 4.50], r_UV in [5.5, 14.0])
    r_ir_grid = np.linspace(4.005, 4.50, 90)
    r_uv_grid = np.linspace(5.50, 14.0, 75)
    K_ir_g = np.array([solve_clr_K_star(float(x)) for x in r_ir_grid])
    K_uv_g = np.array([solve_clr_K_star(float(x)) for x in r_uv_grid])
    kL_clr_map = np.log(K_uv_g[:, None] / K_ir_g[None, :]) / EPS_HALF  # shape (len(r_uv), len(r_ir))

    # 3. Unified Triple-Scale Alignment Table!
    kL_thr_witB = math.log(M_PL_RED_GEV / BENCHMARKS_LP047[0]["M_thr_GeV"])
    kL_thr_topg = math.log(M_PL_RED_GEV / BENCHMARKS_LP047[1]["M_thr_GeV"])
    kL_lead_bm = part2["mod53_O1_benchmark"]["kL_lead_star"]
    kL_exact_bm = part2["mod53_O1_benchmark"]["kL_exact_uncomp_star"]

    triple_scale_table = [
        {
            "scale_name": "EXP-LP-047 Witness B M_thr (22.27 TeV)",
            "category": "Adjoint Boson Threshold",
            "kL_or_N5": float(kL_thr_witB),
            "implied_u": float(math.exp(-kL_thr_witB)),
            "delta_from_EW": float(kL_thr_witB - kL_EW),
            "v0_vL_needed_at_m_half_k": float(math.exp(EPS_HALF * kL_thr_witB)),
        },
        {
            "scale_name": "EXP-LP-047 Top +grav M_thr (6.575 TeV)",
            "category": "Adjoint Boson Threshold",
            "kL_or_N5": float(kL_thr_topg),
            "implied_u": float(math.exp(-kL_thr_topg)),
            "delta_from_EW": float(kL_thr_topg - kL_EW),
            "v0_vL_needed_at_m_half_k": float(math.exp(EPS_HALF * kL_thr_topg)),
        },
        {
            "scale_name": "EXP-LP-047 Witness B 1/alpha ~ 137 (N5*)",
            "category": "Induced Gauge Coupling",
            "kL_or_N5": float(BENCHMARKS_LP047[0]["N5_star_24D"]),
            "implied_u": float(math.exp(-BENCHMARKS_LP047[0]["N5_star_24D"])),
            "delta_from_EW": float(BENCHMARKS_LP047[0]["N5_star_24D"] - kL_EW),
            "v0_vL_needed_at_m_half_k": float(math.exp(EPS_HALF * BENCHMARKS_LP047[0]["N5_star_24D"])),
        },
        {
            "scale_name": "Mod 53 O(1) V_GW_exact (uncompensated)",
            "category": "Warped AdS5 GW Modulus",
            "kL_or_N5": float(kL_exact_bm),
            "implied_u": float(math.exp(-kL_exact_bm)),
            "delta_from_EW": float(kL_exact_bm - kL_EW),
            "v0_vL_needed_at_m_half_k": 10.0,
        },
        {
            "scale_name": "EXP-LP-047 Top +grav 1/alpha ~ 137 (N5*)",
            "category": "Induced Gauge Coupling",
            "kL_or_N5": float(BENCHMARKS_LP047[1]["N5_star_24D"]),
            "implied_u": float(math.exp(-BENCHMARKS_LP047[1]["N5_star_24D"])),
            "delta_from_EW": float(BENCHMARKS_LP047[1]["N5_star_24D"] - kL_EW),
            "v0_vL_needed_at_m_half_k": float(math.exp(EPS_HALF * BENCHMARKS_LP047[1]["N5_star_24D"])),
        },
        {
            "scale_name": "Electroweak Scale ln(M_Pl_bar / v_EW)",
            "category": "Electroweak Hierarchy",
            "kL_or_N5": float(kL_EW),
            "implied_u": float(V_EW_GEV / M_PL_RED_GEV),
            "delta_from_EW": 0.0,
            "v0_vL_needed_at_m_half_k": float(math.exp(EPS_HALF * kL_EW)),
        },
        {
            "scale_name": "Mod 53 O(1) V_GW_lead (m/k=1/2, v0/vL=10)",
            "category": "Warped AdS5 GW Modulus",
            "kL_or_N5": float(kL_lead_bm),
            "implied_u": float(math.exp(-kL_lead_bm)),
            "delta_from_EW": float(kL_lead_bm - kL_EW),
            "v0_vL_needed_at_m_half_k": 10.0,
        },
        {
            "scale_name": "EXP-LP-047 Witness C 1/alpha ~ 137 (N5*)",
            "category": "Induced Gauge Coupling",
            "kL_or_N5": float(BENCHMARKS_LP047[2]["N5_star_24D"]),
            "implied_u": float(math.exp(-BENCHMARKS_LP047[2]["N5_star_24D"])),
            "delta_from_EW": float(BENCHMARKS_LP047[2]["N5_star_24D"] - kL_EW),
            "v0_vL_needed_at_m_half_k": float(math.exp(EPS_HALF * BENCHMARKS_LP047[2]["N5_star_24D"])),
        },
    ]

    rt = time.perf_counter() - t0
    w_top = comparison_rows[1]["warped_ads5"]["kL_eq_EW_36p83"]
    print(f"  Honest Warped-AdS5 Audit (Top+grav, kL=36.83 => ka={w_top['k_a']:.3f}):", flush=True)
    print(f"    TT: k/M_5 = {w_top['TT']['k_over_M5']:.3f}, k/M_Pl_bar = {w_top['TT']['k_over_MPl_bar']:.3f} (needs {w_top['TT']['singlet_species_mult_for_k_eq_M5']:.1f}x gravity species for k<=M_5)", flush=True)
    print(f"    HK: k/M_5 = {w_top['HK']['k_over_M5']:.3f}, k/M_Pl_bar = {w_top['HK']['k_over_MPl_bar']:.3f} (needs {w_top['HK']['singlet_species_mult_for_k_eq_M5']:.1f}x gravity species for k<=M_5)", flush=True)
    print(f"  Spine.clr max resid={max_clr_resid:.2e} | Mod 49 stackCapitalExp bridge max err={max_mod49_bridge_err:.2e}", flush=True)
    print(f"  LP045 C_metric UV (r=7.911, K={lp045_uv_rows[3]['K_UV']:.3f}) + IR (r=4.08, K={lp045_uv_rows[3]['at_rIR_4p08']['K_IR']:.3f}) => kL*={lp045_uv_rows[3]['at_rIR_4p08']['kL_GW']:.2f} (delta/gamma={lp045_uv_rows[3]['at_rIR_4p08']['induced_delta_over_gamma']:.2e})!", flush=True)
    print(f"  Part 3 completed in {rt:.2f}s", flush=True)

    return {
        "runtime_seconds": rt,
        "M5_a_1x_24D": {"TT": float(M5a_TT_1x), "HK": float(M5a_HK_1x)},
        "flat_vs_warped_route_dprime": comparison_rows,
        "warped_species_sweep_ka_1": {
            "species_mult": mult_grid.tolist(),
            "k_over_M5_TT": k_over_M5_TT_curve.tolist(),
            "k_over_M5_HK": k_over_M5_HK_curve.tolist(),
            "k_over_MPl_bar_TT": k_over_MPlbar_TT_curve.tolist(),
            "k_over_MPl_bar_HK": k_over_MPlbar_HK_curve.tolist(),
        },
        "spine_clr_equilibrium": {
            "max_residual": float(max_clr_resid),
            "r_crit": 4.0,
            "lp045_uv_attractors": lp045_uv_rows,
            "mod49_stackCapitalExp_bridge_checks": mod49_bridge_checks,
            "max_mod49_bridge_rel_err": float(max_mod49_bridge_err),
            "phase_map_panel_f": {
                "r_ir_grid": r_ir_grid.tolist(),
                "r_uv_grid": r_uv_grid.tolist(),
                "kL_clr_map": kL_clr_map.tolist(),
            },
        },
        "triple_scale_alignment": {
            "kL_EW_reduced": float(kL_EW),
            "kL_EW_unreduced": float(kL_EW_unred),
            "table": triple_scale_table,
        },
    }


# ===========================================================================
# 6-Panel 300 DPI Publication Figure (fig59)
# ===========================================================================
def make_publication_figure(part1: dict, part2: dict, part3: dict) -> str:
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

    fig = plt.figure(figsize=(19.2, 11.4), dpi=300, facecolor="white")
    gs = GridSpec(2, 3, figure=fig, left=0.055, right=0.965, top=0.905, bottom=0.070, wspace=0.29, hspace=0.34)

    fig.suptitle(
        "EXP-LP-051: Direct 1-Loop r = 4/5 5D Casimir No-Go, Coupled Warped AdS₅ Goldberger–Wise (DFGK) Backreaction & Spine.clr Hierarchy",
        fontsize=13.5,
        fontweight="bold",
        y=0.965,
    )
    fig.text(
        0.5,
        0.933,
        "Paired with Kernel-Certified Lean 4 Module 53  |  Pure Analytical & Numerical Lattice / Warped-AdS₅ / Spine.clr Physics (Zero Free Tuning, Zero ML)",
        ha="center",
        fontsize=9.5,
        color="#334155",
    )

    # -----------------------------------------------------------------------
    # PANEL A: Direct 1-Loop 5D Lattice Casimir Energy (N_5 = 2..36) & No-Go
    # -----------------------------------------------------------------------
    axA = fig.add_subplot(gs[0, 0])
    rows_36 = [r for r in part1["casimir_N5_table"] if r["N5"] <= 36]
    ns = np.array([r["N5"] for r in rows_36], dtype=np.float64)
    v_m0_P = np.array([abs(r["V_r45_M0_P"]) for r in rows_36])
    v_m0_AP = np.array([abs(r["V_r45_M0_AP"]) for r in rows_36])
    v_sc_P = np.array([abs(r["V_scalar_P"]) for r in rows_36])
    v_m1_P = np.array([abs(r["V_r45_M1_P"]) for r in rows_36])
    c_dir_P = part1["continuum_5d_exact_coefficients"]["dirac_periodic_4comp_repulsive"]
    ns_fine = np.linspace(2.0, 36.0, 200)

    axA.semilogy(ns, v_m0_P, "o-", color="#1d4ed8", lw=1.8, ms=4.5, label=r"$M_5=0$ Periodic Dirac ($+C_5/N_5^4$, repulsive)")
    axA.semilogy(ns, v_m0_AP, "s--", color="#0891b2", lw=1.4, ms=3.8, alpha=0.88, label=r"$M_5=0$ Antiperiodic Dirac (attractive)")
    axA.semilogy(ns, v_sc_P, "^:", color="#64748b", lw=1.4, ms=3.8, label=r"5D Periodic Scalar ($-3\zeta(5)/4\pi^2 N_5^4$)")
    axA.semilogy(ns_fine, c_dir_P / (ns_fine ** 4), "--", color="#93c5fd", lw=1.3, label=r"Continuum $+3\zeta(5)/\pi^2 N_5^4$")
    axA.semilogy(ns, v_m1_P, "D-", color="#dc2626", lw=2.0, ms=4.5, label=r"$M_5=1.0$ Gapped Bulk ($\sim N_5^{-2}e^{-0.71 N_5}$)")

    axA.set_xlabel(r"5D Slab Thickness $N_5$")
    axA.set_ylabel(r"$|V_{\mathrm{Cas}}^{\mathrm{lat}}(N_5)|$ per 4D unit volume")
    axA.set_title("A. Direct 1-Loop r = 4/5 5D Casimir & Power-Law No-Go")
    axA.set_xlim(1, 37.5)
    axA.set_ylim(1e-16, 2.0)
    axA.grid(True, which="major", alpha=0.25)
    axA.legend(loc="lower left", frameon=True, framealpha=0.92, edgecolor="#cbd5e1", fontsize=7.2)

    axA.text(
        0.97,
        0.96,
        "Mod 53 Part 1 No-Go (24D bulk):\n"
        r"$\Lambda_5=1 \Rightarrow L_{\mathrm{cas}} = 1.98$" "\n"
        r"$N_5=35$ needs $35^5 = 5.25\times 10^7\times$ tuning" "\n"
        r"Massive $M_5=1$: $V(36)=7.2\times 10^{-15}$" "\n"
        r"($\sim 10^{13}\times$ fine-tuning!)",
        transform=axA.transAxes,
        ha="right",
        va="top",
        fontsize=7.3,
        bbox=dict(boxstyle="round,pad=0.35", fc="#fff7ed", ec="#ea580c", alpha=0.95),
    )

    # -----------------------------------------------------------------------
    # PANEL B: Exact Warped AdS_5 GW Potential (V_GW_exact vs. V_GW_lead)
    # -----------------------------------------------------------------------
    axB = fig.add_subplot(gs[0, 1])
    pc = part2["potential_curves_panel_b"]
    kL_c = np.array(pc["kL"])
    V_ld = np.array(pc["V_lead_scaled"])
    V_ex = np.array(pc["V_exact_scaled"])
    V_cp = np.array(pc["V_comp_scaled"])
    bm2 = part2["mod53_O1_benchmark"]
    kL_ew = part3["triple_scale_alignment"]["kL_EW_reduced"]

    axB.axvspan(34.901, 37.500, color="#dbeafe", alpha=0.65, label=r"LP047 $N_5^* \in [34.9, 37.5]$ ($1/\alpha \approx 137$)")
    axB.axvline(kL_ew, color="#15803d", ls=":", lw=1.8, label=rf"EW Scale $\ln(\bar{{M}}_{{\mathrm{{Pl}}}}/v_{{\mathrm{{EW}}}})={kL_ew:.2f}$")

    axB.plot(kL_c, V_ld, "-", color="#1d4ed8", lw=2.2, label=rf"$V_{{\mathrm{{GW,lead}}}}$ ($kL^*={bm2['kL_lead_star']:.2f}$)")
    axB.plot(kL_c, V_ex, "-", color="#dc2626", lw=2.2, label=rf"$V_{{\mathrm{{GW,exact}}}}$ uncomp. ($kL^*={bm2['kL_exact_uncomp_star']:.2f}$)")
    axB.plot(kL_c, V_cp, "--", color="#d97706", lw=1.4, label=r"$V_{\mathrm{GW,exact}} + k\epsilon v_L^2 u^4$ (RS1 IR CT)")

    # Mark exact minima
    v_ex_min = V_GW_exact_delta_scaled(bm2["kL_exact_uncomp_star"], 1.0, EPS_HALF, 10.0, 1.0, bm2["kL_lead_star"])
    axB.plot([bm2["kL_lead_star"]], [0.0], "o", color="#1d4ed8", ms=7, zorder=6)
    axB.plot([bm2["kL_exact_uncomp_star"]], [v_ex_min], "D", color="#dc2626", ms=7, zorder=6)
    axB.annotate(
        rf"Uncomp. min ({bm2['kL_exact_uncomp_star']:.2f})",
        xy=(bm2["kL_exact_uncomp_star"], v_ex_min),
        xytext=(37.05, -10.5),
        fontsize=7.3,
        color="#991b1b",
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.1, connectionstyle="arc3,rad=-0.12"),
    )
    axB.axhline(0.0, color="#94a3b8", lw=0.8, ls="-")

    axB.set_yscale("symlog", linthresh=0.25)
    axB.set_xlabel(r"Dimensionless Bulk Thickness $k L$")
    axB.set_ylabel(r"Rescaled $\Delta V_{\mathrm{GW}}(kL) \cdot e^{4 k L^*_{\mathrm{lead}}}$ (symlog)")
    axB.set_title(r"B. Warped AdS₅ GW Potential ($m/k=1/2,\; v_0/v_L=10$)")
    axB.set_xlim(34.1, 39.6)
    axB.set_ylim(-24.0, 85.0)
    axB.grid(True, alpha=0.25)
    axB.legend(loc="upper right", frameon=True, framealpha=0.94, edgecolor="#cbd5e1", fontsize=7.2)

    axB.text(
        0.025,
        0.34,
        f"BVP err: {part2['bvp_max_profile_rel_err']:.1e}\n"
        f"FTC err: {part2['bvp_max_quad_rel_err']:.1e}\n"
        r"Both $\in (35, 38)$!",
        transform=axB.transAxes,
        ha="left",
        va="center",
        fontsize=7.2,
        bbox=dict(boxstyle="round,pad=0.28", fc="#f8fafc", ec="#64748b", alpha=0.95),
    )

    # -----------------------------------------------------------------------
    # PANEL C: Full Coupled 5D Einstein-Scalar Backreaction (DFGK) & Radion Mass
    # -----------------------------------------------------------------------
    axC = fig.add_subplot(gs[0, 2])
    axC_r = axC.twinx()
    axC_r.spines["top"].set_visible(False)

    dfgk_s = part2["dfgk_coupled_backreaction"]["scan"]
    betas = np.array([r["beta_back"] for r in dfgk_s])
    A_vals = np.array([r["A_L_star"] for r in dfgk_s])
    l1 = axC.plot(betas, A_vals, "o-", color="#0f172a", lw=2.3, ms=5.5, label=r"DFGK $A(L^*)$ (left axis)")

    rad_bL = part2["radion_mass_spectrum"]["scan_by_beta_L_IR"]
    b_rad = np.array([r["beta_L"] for r in rad_bL])
    m_rad_witB = np.array([r["m_rad_GeV_by_scale"]["Witness_B_22p3TeV"] for r in rad_bL])
    m_rad_topg = np.array([r["m_rad_GeV_by_scale"]["Top_grav_6p58TeV"] for r in rad_bL])

    axC_r.axhspan(100.0, 1000.0, color="#dcfce7", alpha=0.40, zorder=0)
    l2 = axC_r.plot(b_rad, m_rad_witB, "s--", color="#0284c7", lw=1.9, ms=4.8, label=r"$m_{\mathrm{rad}}$ ($\Lambda_{\mathrm{IR}}=22.3$ TeV, right)")
    l3 = axC_r.plot(b_rad, m_rad_topg, "^:", color="#7c3aed", lw=1.9, ms=4.8, label=r"$m_{\mathrm{rad}}$ ($\Lambda_{\mathrm{IR}}=6.58$ TeV, right)")

    axC.set_xlabel(r"Backreaction Parameter $\beta = \kappa_5^2 v^2 / 6$")
    axC.set_ylabel(r"Exact Backreacted Warp Exponent $A(L^*)$", color="#0f172a")
    axC_r.set_ylabel(r"CGK Radion Mass $m_{\mathrm{rad}}$ [GeV] ($\beta = \beta_L$)", color="#0284c7")
    axC.set_title("C. Full Coupled DFGK Backreaction & Radion Mass")
    axC.set_xlim(-0.01, 0.31)
    axC.set_ylim(36.95, 37.72)
    axC_r.set_ylim(0.0, 1180.0)
    axC.grid(True, alpha=0.25)

    lines_c = l1 + l2 + l3
    labels_c = [l.get_label() for l in lines_c]
    axC.legend(lines_c, labels_c, loc="center right", bbox_to_anchor=(0.985, 0.42), frameon=True, framealpha=0.95, edgecolor="#cbd5e1", fontsize=7.1)

    axC.text(
        0.03,
        0.97,
        f"2nd-order Einstein DOP853:\n"
        f"err(A)={part2['dfgk_coupled_backreaction']['max_ode_err_A']:.1e}, Ham={part2['dfgk_coupled_backreaction']['max_hamiltonian_constraint_err']:.1e}\n"
        r"At 20% backreaction: $\Delta A = -0.099$ (-0.27%!)",
        transform=axC.transAxes,
        ha="left",
        va="top",
        fontsize=7.2,
        bbox=dict(boxstyle="round,pad=0.30", fc="#f0f9ff", ec="#0284c7", alpha=0.95),
    )

    # -----------------------------------------------------------------------
    # PANEL D: 2D O(1) Naturalness Map (m/k, v_0/v_L) -> k L*
    # -----------------------------------------------------------------------
    axD = fig.add_subplot(gs[1, 0])
    nmap = part2["naturalness_2d_map"]
    mk_g = np.array(nmap["mk_grid"])
    vr_g = np.array(nmap["vr_grid"])
    kL_m = np.array(nmap["kL_map"])

    imD = axD.contourf(mk_g, vr_g, np.clip(kL_m, 10.0, 75.0), levels=np.linspace(10.0, 75.0, 27), cmap="viridis", alpha=0.90)
    cs_band = axD.contour(mk_g, vr_g, kL_m, levels=[32.32, 34.90, 36.83, 38.0], colors=["#fde047", "#ffffff", "#f97316", "#fca5a5"], linewidths=[1.6, 2.0, 2.2, 1.6])
    axD.clabel(cs_band, fmt={32.32: "32.3", 34.90: "34.9", 36.83: "36.8", 38.0: "38.0"}, fontsize=7.6, inline=True)
    axD.plot([0.5], [10.0], "*", color="#ef4444", mec="white", mew=1.0, ms=13, zorder=8, label="Mod 53 Witness (0.5, 10)")

    cbarD = fig.colorbar(imD, ax=axD, pad=0.02, fraction=0.048)
    cbarD.set_label(r"$k L^* = \epsilon^{-1} \ln(v_0 / v_L)$", fontsize=8.5)
    axD.set_xlabel(r"Bulk Scalar Mass Ratio $m / k$")
    axD.set_ylabel(r"Boundary VEV Ratio $v_0 / v_L$")
    axD.set_title(r"D. Broad $O(1)$ Naturalness Corridor for $k L^* \in [32, 38]$")
    axD.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#cbd5e1", fontsize=7.8)

    # -----------------------------------------------------------------------
    # PANEL E: Honest Flat-Stack vs. Warped-AdS_5 Route D' Planck-Scale Audit
    # -----------------------------------------------------------------------
    axE = fig.add_subplot(gs[1, 1])
    sw = part3["warped_species_sweep_ka_1"]
    mg = np.array(sw["species_mult"])
    kM5_TT = np.array(sw["k_over_M5_TT"])
    kM5_HK = np.array(sw["k_over_M5_HK"])
    kMPl_TT = np.array(sw["k_over_MPl_bar_TT"])
    kMPl_HK = np.array(sw["k_over_MPl_bar_HK"])

    axE.axhspan(0.0, 1.0, color="#dcfce7", alpha=0.50, label=r"Perturbative $\mathrm{AdS}_5$ ($k < M_5$)")
    axE.axhline(1.0, color="#15803d", ls="--", lw=1.5)
    axE.axhline(0.5, color="#16a34a", ls=":", lw=1.2)

    axE.loglog(mg, kM5_TT, "-", color="#dc2626", lw=2.2, label=r"Warped $k/M_5$ (TT, $c_R^{\mathrm{TT}}=1.893$)")
    axE.loglog(mg, kM5_HK, "-", color="#2563eb", lw=2.2, label=r"Warped $k/M_5$ (HK, $c_R^{\mathrm{HK}}=8.566$)")
    axE.loglog(mg, kMPl_TT, "--", color="#f97316", lw=1.4, label=r"Warped $k/\bar{M}_{\mathrm{Pl}}$ (TT)")
    axE.loglog(mg, kMPl_HK, "--", color="#60a5fa", lw=1.4, label=r"Warped $k/\bar{M}_{\mathrm{Pl}}$ (HK)")

    # Mark 1x (24D baseline) points
    axE.plot([1.0], [kM5_TT[0]], "o", color="#dc2626", ms=7, zorder=7)
    axE.plot([1.0], [kM5_HK[0]], "s", color="#2563eb", ms=7, zorder=7)

    axE.set_xlabel(r"Gravity-Only Bulk Species Multiplier $N_{\mathrm{grav}} / 24$ (at $k a = 1$)")
    axE.set_ylabel(r"Curvature-to-Planck Ratio ($k / M_5$, $k / \bar{M}_{\mathrm{Pl}}$)")
    axE.set_title("E. Honest Warped vs. Flat Route D′ Planck-Scale Audit")
    axE.set_xlim(0.9, 210.0)
    axE.set_ylim(0.18, 7.0)
    axE.grid(True, which="both", alpha=0.22)
    axE.legend(loc="lower left", frameon=True, framealpha=0.93, edgecolor="#cbd5e1", fontsize=7.2)

    axE.text(
        0.97,
        0.96,
        "Honest Contrast (24D, $1\\times$):\n"
        r"Flat: $\Lambda/\bar{M}_{\mathrm{Pl}}=0.8$–$1.7$ (no stab.)" "\n"
        r"Warped: $\int e^{-2ky}dy = 1/(2k)$ saturates!" "\n"
        rf"At $ka=1$: $k/M_5 = {kM5_HK[0]:.2f}$ (HK) / ${kM5_TT[0]:.2f}$ (TT)" "\n"
        r"$k \leq M_5$ needs $4.6\times$ (HK) / $21\times$ (TT)" "\n"
        "singlet species or UV-brane $R^{(4)}$!",
        transform=axE.transAxes,
        ha="right",
        va="top",
        fontsize=7.1,
        bbox=dict(boxstyle="round,pad=0.35", fc="#fef2f2", ec="#dc2626", alpha=0.94),
    )

    # -----------------------------------------------------------------------
    # PANEL F: Live Spine.clr UV/IR Phase Diagram & Triple-Scale Alignment
    # -----------------------------------------------------------------------
    axF = fig.add_subplot(gs[1, 2])
    pm = part3["spine_clr_equilibrium"]["phase_map_panel_f"]
    rir_g = np.array(pm["r_ir_grid"])
    ruv_g = np.array(pm["r_uv_grid"])
    kL_clr = np.array(pm["kL_clr_map"])

    # Plot melted zone r_IR <= 4.0 on left strip [3.92, 4.00]
    axF.axvspan(3.92, 4.00, facecolor="#cbd5e1", hatch="///", edgecolor="#64748b", lw=0.6, zorder=2)
    axF.axvline(4.0, color="#0f172a", lw=1.8, zorder=4)
    axF.text(
        3.96,
        9.8,
        "Melted\n$r \\leq 4$\n$K=0$\n$V_{\\mathrm{GW}}\\equiv 0$",
        ha="center",
        va="center",
        fontsize=7.1,
        fontweight="bold",
        color="#1e293b",
        bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#64748b", alpha=0.92),
        zorder=6,
    )

    imF = axF.contourf(rir_g, ruv_g, np.clip(kL_clr, 10.0, 65.0), levels=np.linspace(10.0, 65.0, 23), cmap="plasma", alpha=0.88)
    csF = axF.contour(rir_g, ruv_g, kL_clr, levels=[32.32, 34.90, 36.83, 38.00], colors=["#fef08a", "#ffffff", "#4ade80", "#93c5fd"], linewidths=[1.6, 2.0, 2.2, 1.5])
    axF.clabel(
        csF,
        fmt={32.32: "32.3", 34.90: "34.9", 36.83: "36.8", 38.00: "38.0"},
        manual=[(4.29, 12.6), (4.18, 11.4), (4.11, 10.2), (4.06, 9.0)],
        fontsize=7.5,
        inline=True,
    )

    # Plot horizontal lines for EXP-LP-045's attractors!
    att_colors = ["#cbd5e1", "#38bdf8", "#facc15", "#fb7185"]
    for idx_a, att in enumerate(part3["spine_clr_equilibrium"]["lp045_uv_attractors"]):
        axF.axhline(att["r_UV"], color=att_colors[idx_a], ls="--", lw=1.3, alpha=0.92)
        if idx_a in (1, 3):
            axF.plot([att["r_IR_for_ratio_10"]], [att["r_UV"]], "*", color=att_colors[idx_a], mec="black", mew=0.6, ms=11, zorder=7)
    axF.text(4.485, 8.05, "LP045 $C_{\\mathrm{metric}}$ ($r=7.91$)", ha="right", va="bottom", fontsize=7.2, color="white", fontweight="bold")
    axF.text(4.485, 7.26, "LP045 $C_{\\mathrm{phase}}^{(3)}$ ($r=7.19$)", ha="right", va="bottom", fontsize=7.0, color="#fef9c3")
    axF.text(4.485, 6.24, "LP045 $C_{\\mathrm{phase}}^{(2)}$ ($r=6.17$)", ha="right", va="bottom", fontsize=7.0, color="#e0f2fe")

    cbarF = fig.colorbar(imF, ax=axF, pad=0.02, fraction=0.048)
    cbarF.set_label(r"$k L^* = \epsilon_{1/2}^{-1} \ln(K_{\mathrm{UV}}/K_{\mathrm{IR}})$", fontsize=8.3)
    axF.set_xlabel(r"IR Brane Resource Parameter $r_{\mathrm{IR}}$")
    axF.set_ylabel(r"UV Brane Resource Parameter $r_{\mathrm{UV}}$")
    axF.set_title(r"F. Live Spine.clr UV/IR Phase Map ($\delta/\gamma \sim 10^{-16}$)")
    axF.set_xlim(3.92, 4.50)
    axF.set_ylim(5.50, 14.0)

    fig.savefig(OUT_FIG_RESULTS, dpi=300)
    plt.close(fig)
    shutil.copy2(OUT_FIG_RESULTS, OUT_FIG_FIGURES)
    md5_res = md5_file(OUT_FIG_RESULTS)
    md5_fig = md5_file(OUT_FIG_FIGURES)
    assert md5_res == md5_fig, f"Dual figure copy MD5 mismatch: {md5_res} != {md5_fig}"
    return md5_res


def main() -> None:
    t_start = time.perf_counter()
    print("=" * 84)
    print("EXP-LP-051: 5D Lattice Casimir No-Go, Coupled Warped AdS_5 GW (DFGK) & Spine.clr")
    print("=" * 84)

    part1 = run_part1_5d_lattice_casimir_and_nogo()
    part2 = run_part2_warped_gw_and_dfgk_backreaction()
    part3 = run_part3_warped_vs_flat_and_clr_phase_diagram(part2)
    fig_md5 = make_publication_figure(part1, part2, part3)

    total_rt = time.perf_counter() - t_start
    assert total_rt < 90.0, f"Runtime exceeded 90s budget: {total_rt:.2f}s"

    payload = {
        "experiment_id": "EXP-LP-051",
        "title": "Direct 1-Loop r = 4/5 5D Lattice Casimir No-Go, Full Coupled Warped AdS5 Goldberger-Wise Backreaction (DFGK), Warped vs. Flat Route D' Planck-Scale Audit & Spine.clr UV/IR Coherence Phase Diagram",
        "paired_lean_module": "Foundation.Rung2.FiveDimBulkModulusCasimirGoldbergerWiseAndHierarchy (Module 53)",
        "philosophy": "No AI, No Neural Networks, All Physics/Math/Geometry.",
        "runtime_seconds": float(total_rt),
        "artifacts": {
            "json_rel": "results/kz_pilot_2026-12-01/exp_lp051_5d_casimir_nogo_warped_gw_backreaction_and_clr_hierarchy.json",
            "figure_results_rel": "results/kz_pilot_2026-12-01/fig59_5d_casimir_nogo_warped_gw_backreaction_and_clr_hierarchy.png",
            "figure_copy_rel": "figures/fig59_5d_casimir_nogo_warped_gw_backreaction_and_clr_hierarchy.png",
            "figure_md5": fig_md5,
        },
        "part1_5d_lattice_casimir_and_nogo": part1,
        "part2_warped_gw_and_dfgk_backreaction": part2,
        "part3_warped_vs_flat_and_clr_phase_diagram": part3,
    }

    with OUT_JSON.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    print(f"\n[DONE] EXP-LP-051 complete in {total_rt:.2f}s | fig59 MD5 = {fig_md5}")
    print(f"       JSON: {OUT_JSON.relative_to(SCRIPT_DIR)}")
    print(f"       FIG : {OUT_FIG_RESULTS.relative_to(SCRIPT_DIR)} (byte-identical copy in figures/)")


if __name__ == "__main__":
    main()
