#!/usr/bin/env python3
"""
EXP-LP-036: Bulk-Induced 4+1D Kaplan Determinant on 3D Diamond x Chain (Route D')
            (No Pauli-Villars Subtraction: Exact Bulk c_F, Sakharov Gravity c_R,
             Cutoff Scale 1/a, Kaplan Tunneling Law & Girth-6 Chair-Hexagon Theorem)
====================================================================================

Philosophy: "No AI, No Neural Networks, All Physics/Math/Geometry."
Pure analytical/numerical lattice quantum field theory and discrete geometry using
NumPy / SciPy / Matplotlib + exact 3D diamond crystal complex (`diamond_lattice.py`)
and exact 4+1D Kaplan / Shamir domain-wall conventions from `exp_lp033`.
Zero AI/ML, zero fitted parameters, strictly relative paths (zero user-path leaks),
zero edits or deletions of existing repository files.

Four Assert-Gated Physics Audits:

  Part A — Exact Bulk Vacuum Polarization c_F(N_5, M_5) WITHOUT Pauli-Villars Subtraction:
    - Evaluates the exact 4+1D Kaplan / Shamir domain-wall Dirac operator on
      `3D FCC-diamond (standard 4-component Wilson-Dirac + 2-shell Symanzik-improved
      variant) x 1D 5th-dimension chain` across N_5 in {4, 8, 12, 16, 20, 28, 40} and
      M_5 in {0.4, 0.7, 1.0, 1.3, 1.6, 1.8}, plus a fine 31-point M_5 scan around 1.0
      via exact 5D Bloch-Szego integration (cross-checked against finite-N_5 slopes to
      < 1e-5) and N_k in {16, 24, 32} Richardson BZ convergence.
    - Certifies exact Ward-Takahashi identity |q . Pi(q)| < 1e-15 (both no-PV and PV)
      and reproduces EXP-LP-033 PV-subtracted control values to < 1e-6.
    - Fits Pi_T^{bulk}(N_5, M_5) = a_0(M_5) + s_F(M_5) N_5 to extract the exact per-layer
      bulk slope c_F(M_5) = 6 pi^2 s_F(M_5) matching Route D's 3-generation SM formula
      1/alpha_em^{bulk}(Lambda) = (16 / (3 pi)) c_F N_5 (for 24 bulk Dirac = 48 Weyl
      modes per layer with sum N_c Q_f^2 = 8; also documents the 48-bulk-Dirac chiral-SM
      convention and exact SU(5)-like universal bulk 1/alpha_1 = 1/alpha_2 = 1/alpha_3 audit).

  Part B — Exact Bulk Induced Gravity c_R(N_5, M_5) & N_5-Independent Cutoff Scale 1/a:
    - Certifies our lattice graviton polarization kernel against the exact continuum
      Seeley-DeWitt fermionic Sakharov coefficient delta(1/(16 pi G)) =
      +(1/(96 pi^2)) [ Lambda^2 - m^2 ln(Lambda^2 / m^2) ] (ratio = 1.00 to < 0.5%!).
    - Computes bulk induced gravitational stiffness kappa_ind(N_5, M_5) across all
      (N_5, M_5) without Pauli-Villars subtraction using TWO covariant UV-preserving
      methods:
        (1) Primary: Exact unimodular transverse-traceless (TT) graviton polarization
            g_AB(z) = exp(h(z) sigma_x), det g === 1, gamma^a omega_a === 0, zero
            cosmological-constant or Fujikawa conformal-measure contamination, with
            covariant FCC Wilson Laplacian weights w_+(h) = 2 e^{-h} - 1, w_-(h) = 2 e^h - 1.
        (2) Cross-check: Exact covariant lattice Seeley-DeWitt heat-kernel a_1 spectral
            trace kappa_HK = (1 / (12 V_cell)) int_BZ (d^3k/(2pi)^3) sum_n (1 / E_n(k)).
        (3) Diagnostic: Explicit fixed-BZ spatial conformal metric g_ij = e^{2 phi} delta_ij
            demonstrating why omitting the Fujikawa cutoff Jacobian drops +Lambda^2 and
            leaves only the negative -m^2 ln(Lambda^2/m^2) mass contribution.
    - Extracts exact N_5-linear slope c_R(M_5) in M_Pl^2 a^2 = (4/pi) c_R N_5 (24 Dirac =
      48 Weyl per layer) and the N_5-independent cutoff scale 1/a (reported in all
      diamond length conventions: a_0, d_nn, a_eff, and BZ cutoff Lambda_diam = pi/d_nn)
      from M_Pl^2 a^2 alpha = (3/4)(c_R / c_F), compared directly to M_Pl_bar and M_Pl.

  Part C — Exact Kaplan Decay Rate gamma(M_5) & Tunneling Law m_e / M_Pl = exp(-gamma N_5):
    - Measures residual chiral mass decay rate gamma(M_5) directly from finite-N_5
      transfer-matrix SVD singular values mu_0(N_5; m_f=0) ~ exp(-gamma N_5) across
      N_5 in {4..40}, verifying exact agreement with Shamir's gamma = -ln|1 - M_5|
      and detecting the L-point topological transition at M_5 = 1.5 (standard WD) vs.
      unbroken single-cone stability through M_5 = 2.0 (Symanzik WD).
    - Tests Fable 5.2's tunneling ratio R(M_5) = 3 pi gamma(M_5) / (16 c_F(M_5)) against
      nature's ln(M_Pl / m_e) * alpha(M_Pl) = 0.493031, solving exact roots M_5*, exact
      required N_5(M_5) for m_e / M_Pl, and the resulting 1/alpha_em(M_Pl) prediction.

  Part D — Direct Lattice Verification of the Girth-6 Chair-Hexagon kappa^6 Expansion:
    - On the exact periodic L = 4 3D diamond crystal (`diamond_lattice.py`: 128 sites,
      256 bonds, 256 chair hexagons, 128 adamantane cages), installs an exact periodic
      Dirac-quantized uniform magnetic field B = (0, 0, 2 pi m / 64) via Landau-gauge
      Peierls link phases U_ij = exp(i A_ij) (exact uniform flux Phi_h = +-4 B_z on
      all 256 chair hexagons to < 1e-14!) plus a random-flux U(1) control.
    - Computes Tr(H[U]^n) directly by matrix multiplication for n = 1, 2, 3, 4, 5, 6, 8,
      verifying to < 1e-12: Tr(H[U]^{1,3,5}) == 0, Delta Tr(H^{2,4}) == 0, and exact
      n = 6 jump equal to 6 sum_hex (2 cos Phi_hex - 2) [scalar 128x128] and
      12 sum_hex (2 cos Phi_hex - 2) [2-component spinor 256x256], plus direct
      verification of the positive Wilson chair-hexagon effective action
      Delta(-(1/2) Tr ln(m^2 + kappa^2 H[U]^2)) = +2 (kappa/m)^6 sum_hex (1 - cos Phi_hex).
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
from scipy.optimize import brentq

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from diamond_lattice import DELTA_INT, build_diamond_lattice  # noqa: E402
from exp_lp033_sakharov_qed_diamond_running import (  # noqa: E402
    A_EFF_DIAM,
    D_NN_DIAM,
    FCC_NN,
    INV_ALPHA_0,
    LAMBDA_DIAM_PI_DNN,
    M_E_GEV,
    M_PL_GEV,
    M_PL_RED_GEV,
    V_CELL_DIAM,
    _dw_svd_batch,
    make_fcc_bz_grid,
    pi_tensor_dw_diamond,
    richardson_extrapolate_nk,
    sinc_safe,
)

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp036_bulk_kaplan_route_dprime.json"
OUT_FIG_RESULTS = RESULTS_DIR / "fig44_bulk_kaplan_route_dprime.png"
OUT_FIG_FIGURES = FIGURES_DIR / "fig44_bulk_kaplan_route_dprime.png"
LP033_JSON = RESULTS_DIR / "exp_lp033_sakharov_qed_diamond.json"

# ---------------------------------------------------------------------------
# Exact Physical Targets (Consistent with EXP-LP-033 2-Loop SM MS-bar RGEs)
# ---------------------------------------------------------------------------
INV_ALPHA_EM_MPL_2L = 104.51204755118019       # 2-loop SM MS-bar 1/alpha_em(M_Pl)
INV_ALPHA_EM_MPL_RED_2L = 105.47109869617881   # 2-loop SM MS-bar 1/alpha_em(M_Pl_bar)
INV_ALPHA_1_MPL_2L = 33.18670865482477         # 2-loop SM MS-bar 1/alpha_1(M_Pl)
INV_ALPHA_2_MPL_2L = 49.20086645980557         # 2-loop SM MS-bar 1/alpha_2(M_Pl)
INV_ALPHA_3_MPL_2L = 52.96890749292054         # 2-loop SM MS-bar 1/alpha_3(M_Pl)
ALPHA_EM_MPL_2L = 1.0 / INV_ALPHA_EM_MPL_2L

# Route D' target N_5 * c_F for 1/alpha_em^{bulk}(M_Pl) = (16/(3*pi)) * c_F * N_5 = 104.512
TARGET_N5_CF = INV_ALPHA_EM_MPL_2L * (3.0 * math.pi / 16.0)  # 61.562679...
LN_MPL_OVER_ME = math.log(M_PL_GEV / M_E_GEV)                # 51.527689...
LN_MPL_RED_OVER_ME = math.log(M_PL_RED_GEV / M_E_GEV)        # 49.915442...
V_EW_GEV = 246.21965                                         # Electroweak Higgs VEV [GeV]
LN_VEW_OVER_ME = math.log(V_EW_GEV / M_E_GEV)                # 13.085364...
NATURE_TUNNELING_RATIO = LN_MPL_OVER_ME * ALPHA_EM_MPL_2L    # 0.49303109...
NATURE_TUNNELING_RATIO_RED = LN_MPL_RED_OVER_ME / INV_ALPHA_EM_MPL_RED_2L

# Exact 3-generation SM charge/flavor sums (Module 41)
SUM_NC_Q2_3GEN_DIRAC = 8.0        # 3 * (3*(4/9) + 3*(1/9) + 1) = 8 (24 bulk Dirac = 48 Weyl)
N_DIRAC_BULK_3GEN = 24            # 24 bulk 4-component Dirac flavors = 48 Weyl per bulk layer
N_WEYL_3GEN = 48


# ---------------------------------------------------------------------------
# Operator Geometry Builders (Standard FCC WD & 2-Shell Symanzik FCC WD)
# ---------------------------------------------------------------------------
def get_fcc_dw_hop_tables(symanzik: bool = False):
    """
    Return exact 3D FCC-diamond hopping vectors, kinetic weights, Wilson weights
    (normalized to C_WIL_base = 1/8 matching exp_lp033: W(Gamma)=0, W(L)=1.5, W(X)=2.0
    for standard WD; W_sym(Gamma)=0, W_sym(L)=2.0, W_sym(X)=8/3 for Symanzik WD),
    and covariant TT graviton Wilson-Laplacian weights w_+(h)=2 e^{-h}-1, w_-(h)=2 e^h-1.
    """
    if not symanzik:
        hops = FCC_NN.copy()
        c_kin = FCC_NN / 32.0
        c_wil = np.full(12, 1.0 / 8.0, dtype=np.float64)
        rxy_unit = FCC_NN[:, 0] * FCC_NN[:, 1]
    else:
        hops = np.vstack([FCC_NN, 2.0 * FCC_NN])
        c_kin = np.vstack([(4.0 / 3.0) * FCC_NN / 32.0, -(1.0 / 6.0) * FCC_NN / 32.0])
        c_wil = np.concatenate([
            (4.0 / 3.0) * np.full(12, 1.0 / 8.0, dtype=np.float64),
            -(1.0 / 3.0) * np.full(12, 1.0 / 8.0, dtype=np.float64),
        ])
        rxy_unit = np.concatenate([
            FCC_NN[:, 0] * FCC_NN[:, 1],
            FCC_NN[:, 0] * FCC_NN[:, 1],
        ])
    # Exact covariant TT Laplacian derivative weights:
    #   r_x r_y = +4 => dw/dh = -2, d^2w/dh^2 = +2
    #   r_x r_y = -4 => dw/dh = +2, d^2w/dh^2 = +2
    #   r_x r_y =  0 => dw/dh =  0, d^2w/dh^2 =  0  (exact for all h: (1/2) sum w_d r_d^i r_d^j = 16 g^{ij}!)
    dw1_tt = -0.5 * rxy_unit * c_wil
    dw2_tt = 0.5 * np.abs(rxy_unit) * c_wil
    return hops, c_kin, c_wil, dw1_tt, dw2_tt


# ---------------------------------------------------------------------------
# Full 3x3 EM Vacuum Polarization Tensor (for Ward-Takahashi Certification)
# ---------------------------------------------------------------------------
def pi_tensor_dw_general(
    mf: float,
    M5: float,
    Ns: int,
    Nk: int,
    q_vec: np.ndarray,
    symanzik: bool = False,
    alpha_stretch: float = 0.0,
) -> np.ndarray:
    """
    Full 3x3 static vacuum polarization tensor Pi_{ab}(q) for the 4+1D Kaplan / Shamir
    Domain-Wall Diamond stack (standard or Symanzik-improved), with exact line-integral
    Peierls gauge coupling guaranteeing |q_a Pi_{ab}(q)| < 1e-15 on commensurate q.
    """
    hops, c_kin, c_wil, _, _ = get_fcc_dw_hop_tables(symanzik=symanzik)
    k, wk = make_fcc_bz_grid(Nk, alpha_stretch=alpha_stretch)
    N = len(k)

    def _sW(kk: np.ndarray):
        ph = kk @ hops.T
        return np.sin(ph) @ c_kin, (1.0 - np.cos(ph)) @ c_wil

    sp, Wp = _sW(k + 0.5 * q_vec[None, :])
    sm, Wm = _sW(k - 0.5 * q_vec[None, :])
    s0, W0 = _sW(k)

    ph0 = k @ hops.T
    cph0, sph0 = np.cos(ph0), np.sin(ph0)
    sc = sinc_safe(0.5 * (hops @ q_vec))

    Vk = np.zeros((N, 3, 3), dtype=np.float64)
    Vw = np.zeros((N, 3), dtype=np.float64)
    for a in range(3):
        wa = hops[:, a] * sc
        Vk[:, a, :] = cph0 @ (wa[:, None] * c_kin)
        Vw[:, a] = sph0 @ (wa * c_wil)
    Wk = np.zeros((N, 3, 3, 3), dtype=np.float64)
    Ww = np.zeros((N, 3, 3), dtype=np.float64)
    for a in range(3):
        for b in range(3):
            wab = hops[:, a] * hops[:, b] * sc * sc
            Wk[:, a, b, :] = -sph0 @ (wab[:, None] * c_kin)
            Ww[:, a, b] = cph0 @ (wab * c_wil)

    chunk = 2048
    Pi = np.zeros((3, 3), dtype=np.float64)
    for i0 in range(0, N, chunk):
        i1 = min(N, i0 + chunk)
        wc = wk[i0:i1]
        Up, mup, Vtp = _dw_svd_batch(Wp[i0:i1], M5, mf, Ns)
        Um, mum, Vtm = _dw_svd_batch(Wm[i0:i1], M5, mf, Ns)
        U0, mu0, Vt0 = _dw_svd_batch(W0[i0:i1], M5, mf, Ns)

        sp_c, sm_c, s0_c = sp[i0:i1], sm[i0:i1], s0[i0:i1]
        Ep = np.sqrt(np.sum(sp_c ** 2, axis=1, keepdims=True) + mup ** 2)
        Em = np.sqrt(np.sum(sm_c ** 2, axis=1, keepdims=True) + mum ** 2)
        E0 = np.sqrt(np.sum(s0_c ** 2, axis=1, keepdims=True) + mu0 ** 2)

        sum_invE0 = np.sum(1.0 / E0, axis=1)
        diag_VU0 = np.einsum("bns,bsn->bn", Vt0, U0)
        sum_muE0_VU = np.sum((mu0 / E0) * diag_VU0, axis=1)

        OR = np.einsum("bsn,bsm->bnm", Up, Um)
        OL = np.einsum("bns,bms->bnm", Vtp, Vtm)
        ORL = np.einsum("bsn,bms->bnm", Up, Vtm)
        OLR = np.einsum("bns,bsm->bnm", Vtp, Um)
        invE = 1.0 / (Ep[:, :, None] + Em[:, None, :])
        invE_EE = invE / (Ep[:, :, None] * Em[:, None, :])
        mp = mup[:, :, None]
        mm = mum[:, None, :]

        r12_sq = OR ** 2 + OL ** 2
        r34_sq = ORL ** 2 + OLR ** 2
        S_r12_invE = np.sum(r12_sq * invE, axis=(1, 2))
        S_r34_invE = np.sum(r34_sq * invE, axis=(1, 2))
        S_r12_ee = np.sum(r12_sq * invE_EE, axis=(1, 2))
        S_r34_ee = np.sum(r34_sq * invE_EE, axis=(1, 2))
        S_mpmm_r12 = np.sum(mp * mm * OR * OL * invE_EE, axis=(1, 2))
        S_mpmm_r34 = np.sum(mp * mm * ORL * OLR * invE_EE, axis=(1, 2))
        S_mm_cross = np.sum(mm * (OR * ORL + OL * OLR) * invE_EE, axis=(1, 2))
        S_mp_cross = np.sum(mp * (OR * OLR + OL * ORL) * invE_EE, axis=(1, 2))

        spsm = np.sum(sp_c * sm_c, axis=1)
        Vkc, Vwc = Vk[i0:i1], Vw[i0:i1]
        Wkc, Wwc = Wk[i0:i1], Ww[i0:i1]

        for a in range(3):
            va, wa = Vkc[:, a, :], Vwc[:, a]
            sp_va, sm_va = np.sum(sp_c * va, axis=1), np.sum(sm_c * va, axis=1)
            for b in range(3):
                vb, wb = Vkc[:, b, :], Vwc[:, b]
                va_vb = np.sum(va * vb, axis=1)
                sp_vb, sm_vb = np.sum(sp_c * vb, axis=1), np.sum(sm_c * vb, axis=1)
                para_k = (
                    (S_r12_invE + spsm * S_r12_ee + 2.0 * S_mpmm_r12) * va_vb
                    - S_r12_ee * (sp_va * sm_vb + sp_vb * sm_va)
                    + (S_r34_invE + spsm * S_r34_ee - 2.0 * S_mpmm_r34) * wa * wb
                    - S_mm_cross * (sp_va * wb + sp_vb * wa)
                    - S_mp_cross * (sm_vb * wa + sm_va * wb)
                )
                dia_k = (
                    -2.0 * np.sum(s0_c * Wkc[:, a, b, :], axis=1) * sum_invE0
                    - 2.0 * Wwc[:, a, b] * sum_muE0_VU
                )
                Pi[a, b] += float(np.sum(wc * (-para_k + dia_k))) / V_CELL_DIAM
    return Pi


# ---------------------------------------------------------------------------
# Fused Finite-N_5 Evaluator: Exact EM Pi_T, TT Graviton kappa_TT,
# Pure-Vierbein kappa_TT_kin, Fixed-BZ Conformal Diagnostic, & Heat-Kernel a_1
# ---------------------------------------------------------------------------
def eval_dw_finite_ns_fused(
    mf: float,
    M5: float,
    Ns: int,
    Nk: int,
    qz: float = 1e-4,
    symanzik: bool = False,
    alpha_stretch: float = 0.0,
) -> dict:
    """
    Fused high-precision evaluator on the finite-N_5 4+1D Kaplan / Shamir Domain-Wall
    Diamond operator (NO Pauli-Villars subtraction!).
    Shares the exact 3 chiral SVDs (at k, k + q/2, k - q/2) across all observables:
      - Pi_T_em:     exact induced gauge kinetic coeff (Pi_xx(qz) - Pi_xx(0)) / qz^2
      - kappa_TT:    exact induced Einstein-Hilbert 1/(16 pi G) from unimodular TT graviton
                     g_AB(z) = exp(h(z) sigma_x) with covariant FCC Wilson Laplacian
      - kappa_TT_kin:pure-vierbein kinetic TT graviton (without Wilson metric coupling)
      - kappa_HK_a1: exact covariant Seeley-DeWitt heat-kernel a_1 lattice trace
                     (1 / (12 V_cell)) int_BZ (d^3k/(2pi)^3) sum_n 1/E_n(k)
      - kappa_conf_fixedBZ: diagnostic fixed-BZ spatial conformal g_ij = e^{2phi} delta_ij
                            (-Delta Pi_{phi,phi} / (4 qz^2)) exposing the missing Fujikawa
                            +Lambda^2 Jacobian term when coordinate BZ is held fixed.
    """
    hops, c_kin, c_wil, dw1_tt, dw2_tt = get_fcc_dw_hop_tables(symanzik=symanzik)
    k, wk = make_fcc_bz_grid(Nk, alpha_stretch=alpha_stretch)
    N = len(k)
    q_vec = np.array([0.0, 0.0, qz], dtype=np.float64)

    def _sW(kk: np.ndarray):
        ph = kk @ hops.T
        return np.sin(ph) @ c_kin, (1.0 - np.cos(ph)) @ c_wil

    sp, Wp = _sW(k + 0.5 * q_vec[None, :])
    sm, Wm = _sW(k - 0.5 * q_vec[None, :])
    s0, W0 = _sW(k)

    ph0 = k @ hops.T
    cph0, sph0 = np.cos(ph0), np.sin(ph0)
    sc_q = sinc_safe(0.5 * (hops @ q_vec))

    # EM vertices at q=0 and q=+-qz (sc is even in qz!)
    wx_0 = hops[:, 0]
    wxx_0 = hops[:, 0] * hops[:, 0]
    vk_em_0 = cph0 @ (wx_0[:, None] * c_kin)
    vw_em_0 = sph0 @ (wx_0 * c_wil)
    wk_em_0 = -sph0 @ (wxx_0[:, None] * c_kin)
    ww_em_0 = cph0 @ (wxx_0 * c_wil)

    wx_q = hops[:, 0] * sc_q
    wxx_q = hops[:, 0] * hops[:, 0] * sc_q * sc_q
    vk_em_q = cph0 @ (wx_q[:, None] * c_kin)
    vw_em_q = sph0 @ (wx_q * c_wil)
    wk_em_q = -sph0 @ (wxx_q[:, None] * c_kin)
    ww_em_q = cph0 @ (wxx_q * c_wil)

    # TT Graviton vertices (exact midpoint scheme; r_z=0 on all Wilson TT links => q-independent!)
    vk_tt = np.zeros((N, 3), dtype=np.float64)
    vk_tt[:, 0] = -0.5 * s0[:, 1]
    vk_tt[:, 1] = -0.5 * s0[:, 0]
    vw_tt_cov = (1.0 - cph0) @ dw1_tt
    vw_tt_kin = np.zeros(N, dtype=np.float64)

    wk_tt = np.zeros((N, 3), dtype=np.float64)
    wk_tt[:, 0] = 0.25 * s0[:, 0]
    wk_tt[:, 1] = 0.25 * s0[:, 1]
    ww_tt_cov = (1.0 - cph0) @ dw2_tt
    ww_tt_kin = np.zeros(N, dtype=np.float64)

    # Spatial conformal diagnostic vertices (g_ij = e^{2phi} delta_ij, fixed coordinate BZ)
    vk_cf = -s0
    vw_cf = -2.0 * W0
    wk_cf = +s0
    ww_cf = +4.0 * W0

    # Accumulators: [q=0, q=+qz, q=-qz] for EM, TT_cov, TT_kin, Conf_cov; plus HK_a1
    acc_0 = np.zeros(4, dtype=np.float64)
    acc_p = np.zeros(4, dtype=np.float64)
    acc_m = np.zeros(4, dtype=np.float64)
    hk_a1 = 0.0

    # Adaptive chunk size to keep peak memory small even at Ns = 40
    chunk = 1024 if Ns >= 28 else 2048

    def _pair_sums(Ua, mua, Vta, Ub, mub, Vtb, sa, sb):
        Ea = np.sqrt(np.sum(sa ** 2, axis=1, keepdims=True) + mua ** 2)
        Eb = np.sqrt(np.sum(sb ** 2, axis=1, keepdims=True) + mub ** 2)
        OR = np.einsum("bsn,bsm->bnm", Ua, Ub)
        OL = np.einsum("bns,bms->bnm", Vta, Vtb)
        ORL = np.einsum("bsn,bms->bnm", Ua, Vtb)
        OLR = np.einsum("bns,bsm->bnm", Vta, Ub)
        invE = 1.0 / (Ea[:, :, None] + Eb[:, None, :])
        invE_EE = invE / (Ea[:, :, None] * Eb[:, None, :])
        ma = mua[:, :, None]
        mb = mub[:, None, :]
        r12_sq = OR ** 2 + OL ** 2
        r34_sq = ORL ** 2 + OLR ** 2
        return (
            np.sum(r12_sq * invE, axis=(1, 2)),
            np.sum(r34_sq * invE, axis=(1, 2)),
            np.sum(r12_sq * invE_EE, axis=(1, 2)),
            np.sum(r34_sq * invE_EE, axis=(1, 2)),
            np.sum(ma * mb * OR * OL * invE_EE, axis=(1, 2)),
            np.sum(ma * mb * ORL * OLR * invE_EE, axis=(1, 2)),
            np.sum(mb * (OR * ORL + OL * OLR) * invE_EE, axis=(1, 2)),
            np.sum(ma * (OR * OLR + OL * ORL) * invE_EE, axis=(1, 2)),
            np.sum(sa * sb, axis=1),
        )

    def _eval_para(sums, sa, sb, va, wa):
        (s_r12_i, s_r34_i, s_r12_ee, s_r34_ee, s_mm12, s_mm34, s_mbc, s_mac, sasb) = sums
        va_sq = np.sum(va * va, axis=1)
        sa_va = np.sum(sa * va, axis=1)
        sb_va = np.sum(sb * va, axis=1)
        return (
            (s_r12_i + sasb * s_r12_ee + 2.0 * s_mm12) * va_sq
            - 2.0 * s_r12_ee * sa_va * sb_va
            + (s_r34_i + sasb * s_r34_ee - 2.0 * s_mm34) * (wa ** 2)
            - 2.0 * s_mbc * sa_va * wa
            - 2.0 * s_mac * sb_va * wa
        )

    for i0 in range(0, N, chunk):
        i1 = min(N, i0 + chunk)
        wc = wk[i0:i1]
        U0, mu0, Vt0 = _dw_svd_batch(W0[i0:i1], M5, mf, Ns)
        Up, mup, Vtp = _dw_svd_batch(Wp[i0:i1], M5, mf, Ns)
        Um, mum, Vtm = _dw_svd_batch(Wm[i0:i1], M5, mf, Ns)

        s0_c, sp_c, sm_c = s0[i0:i1], sp[i0:i1], sm[i0:i1]
        E0 = np.sqrt(np.sum(s0_c ** 2, axis=1, keepdims=True) + mu0 ** 2)
        sum_invE0 = np.sum(1.0 / E0, axis=1)
        diag_VU0 = np.einsum("bns,bsn->bn", Vt0, U0)
        sum_muE0_VU = np.sum((mu0 / E0) * diag_VU0, axis=1)

        # Exact Seeley-DeWitt heat-kernel a_1 trace: (1/(12 V_cell)) * int_BZ d^3k/(2pi)^3 sum_n (1/E_n(k))
        hk_a1 += float(np.sum(wc * sum_invE0)) / (12.0 * V_CELL_DIAM)

        # Pair spectral contractions for q=0, +qz (p,m), and -qz (m,p)
        sums_0 = _pair_sums(U0, mu0, Vt0, U0, mu0, Vt0, s0_c, s0_c)
        sums_p = _pair_sums(Up, mup, Vtp, Um, mum, Vtm, sp_c, sm_c)
        sums_m = _pair_sums(Um, mum, Vtm, Up, mup, Vtp, sm_c, sp_c)

        # Slice vertices for this chunk
        channels_0 = [
            (vk_em_0[i0:i1], vw_em_0[i0:i1], wk_em_0[i0:i1], ww_em_0[i0:i1]),
            (vk_tt[i0:i1], vw_tt_cov[i0:i1], wk_tt[i0:i1], ww_tt_cov[i0:i1]),
            (vk_tt[i0:i1], vw_tt_kin[i0:i1], wk_tt[i0:i1], ww_tt_kin[i0:i1]),
            (vk_cf[i0:i1], vw_cf[i0:i1], wk_cf[i0:i1], ww_cf[i0:i1]),
        ]
        channels_q = [
            (vk_em_q[i0:i1], vw_em_q[i0:i1], wk_em_q[i0:i1], ww_em_q[i0:i1]),
            (vk_tt[i0:i1], vw_tt_cov[i0:i1], wk_tt[i0:i1], ww_tt_cov[i0:i1]),
            (vk_tt[i0:i1], vw_tt_kin[i0:i1], wk_tt[i0:i1], ww_tt_kin[i0:i1]),
            (vk_cf[i0:i1], vw_cf[i0:i1], wk_cf[i0:i1], ww_cf[i0:i1]),
        ]

        for idx in range(4):
            va0, wa0, dka0, dwa0 = channels_0[idx]
            dia0 = -2.0 * np.sum(s0_c * dka0, axis=1) * sum_invE0 - 2.0 * dwa0 * sum_muE0_VU
            para0 = _eval_para(sums_0, s0_c, s0_c, va0, wa0)
            acc_0[idx] += float(np.sum(wc * (-para0 + dia0))) / V_CELL_DIAM

            vaq, waq, dkaq, dwaq = channels_q[idx]
            diaq = -2.0 * np.sum(s0_c * dkaq, axis=1) * sum_invE0 - 2.0 * dwaq * sum_muE0_VU
            parap = _eval_para(sums_p, sp_c, sm_c, vaq, waq)
            param = _eval_para(sums_m, sm_c, sp_c, vaq, waq)
            acc_p[idx] += float(np.sum(wc * (-parap + diaq))) / V_CELL_DIAM
            acc_m[idx] += float(np.sum(wc * (-param + diaq))) / V_CELL_DIAM

    res = (0.5 * (acc_p + acc_m) - acc_0) / (qz ** 2)
    return {
        "Ns": int(Ns),
        "M5": float(M5),
        "mf": float(mf),
        "Pi_em_q0": float(acc_0[0]),
        "Pi_T_em": float(res[0]),
        "kappa_TT_cov": float(res[1]),
        "kappa_TT_kin": float(res[2]),
        "kappa_HK_a1": float(hk_a1),
        "kappa_conf_fixedBZ": float(-0.25 * res[3]),
    }


# ---------------------------------------------------------------------------
# Exact 5D Bloch-Szego N_5 -> infinity Per-Layer Bulk Slopes (s_F, s_R)
# ---------------------------------------------------------------------------
def eval_5d_bloch_bulk_slopes(
    M5: float,
    Nk: int = 24,
    Np5: int = 48,
    qz: float = 1e-4,
    symanzik: bool = False,
) -> dict:
    """
    Exact N_5 -> infinity per-layer bulk slopes s_F(M_5) and s_R(M_5) obtained by
    Bloch-Szego diagonalization along the periodic 5th dimension p_5 in [-pi, pi]:
      H_5D(k, p_5) = s(k).alpha + (W(k) - M_5 + 1 - cos p_5) beta - sin(p_5) alpha_5.
    Because {alpha_1, alpha_2, alpha_3, beta, alpha_5} form a 5-element Clifford algebra
    with Tr(I_4) = 4, each p_5 slice evaluates cleanly in O(Nk^3) without any Ns x Ns SVD.
    """
    hops, c_kin, c_wil, dw1_tt, dw2_tt = get_fcc_dw_hop_tables(symanzik=symanzik)
    k, wk = make_fcc_bz_grid(Nk, alpha_stretch=0.0)
    N = len(k)
    p5 = (np.arange(Np5, dtype=np.float64) + 0.5) * (2.0 * math.pi / float(Np5))
    wp5 = np.full(Np5, 1.0 / float(Np5), dtype=np.float64)

    def _eval_q(qv: float) -> np.ndarray:
        q_vec = np.array([0.0, 0.0, qv], dtype=np.float64)
        php = (k + 0.5 * q_vec[None, :]) @ hops.T
        phm = (k - 0.5 * q_vec[None, :]) @ hops.T
        ph0 = k @ hops.T
        sp, Wp = np.sin(php) @ c_kin, (1.0 - np.cos(php)) @ c_wil
        sm, Wm = np.sin(phm) @ c_kin, (1.0 - np.cos(phm)) @ c_wil
        s0, W0 = np.sin(ph0) @ c_kin, (1.0 - np.cos(ph0)) @ c_wil
        cph0, sph0 = np.cos(ph0), np.sin(ph0)
        sc = sinc_safe(0.5 * (hops @ q_vec))

        wx = hops[:, 0] * sc
        wxx = hops[:, 0] * hops[:, 0] * sc * sc
        v_em = np.zeros((N, 5), dtype=np.float64)
        v_em[:, :3] = cph0 @ (wx[:, None] * c_kin)
        v_em[:, 3] = sph0 @ (wx * c_wil)
        w_em = np.zeros((N, 5), dtype=np.float64)
        w_em[:, :3] = -sph0 @ (wxx[:, None] * c_kin)
        w_em[:, 3] = cph0 @ (wxx * c_wil)

        v_tt1 = np.zeros((N, 5), dtype=np.float64)
        v_tt1[:, 0] = -0.5 * s0[:, 1]
        v_tt1[:, 1] = -0.5 * s0[:, 0]
        v_tt1[:, 3] = (1.0 - cph0) @ dw1_tt
        w_tt1 = np.zeros((N, 5), dtype=np.float64)
        w_tt1[:, 0] = 0.25 * s0[:, 0]
        w_tt1[:, 1] = 0.25 * s0[:, 1]
        w_tt1[:, 3] = (1.0 - cph0) @ dw2_tt

        v_tt0 = v_tt1.copy()
        v_tt0[:, 3] = 0.0
        w_tt0 = w_tt1.copy()
        w_tt0[:, 3] = 0.0

        v_cf = np.zeros((N, 5), dtype=np.float64)
        v_cf[:, :3] = -s0
        v_cf[:, 3] = -2.0 * W0
        w_cf = np.zeros((N, 5), dtype=np.float64)
        w_cf[:, :3] = +s0
        w_cf[:, 3] = +4.0 * W0

        chans = [(v_em, w_em), (v_tt1, w_tt1), (v_tt0, w_tt0), (v_cf, w_cf)]
        v_sqs = [np.sum(v * v, axis=1) for v, _ in chans]

        acc = np.zeros(5, dtype=np.float64)  # em, tt_cov, tt_kin, cf_cov, hk_a1
        for p5v, w5 in zip(p5, wp5):
            c5, s5 = math.cos(p5v), math.sin(p5v)
            dp = np.column_stack([sp, Wp - M5 + 1.0 - c5, np.full(N, -s5)])
            dm = np.column_stack([sm, Wm - M5 + 1.0 - c5, np.full(N, -s5)])
            d0 = np.column_stack([s0, W0 - M5 + 1.0 - c5, np.full(N, -s5)])
            Ep = np.sqrt(np.sum(dp ** 2, axis=1))
            Em = np.sqrt(np.sum(dm ** 2, axis=1))
            E0 = np.sqrt(np.sum(d0 ** 2, axis=1))
            np5 = dp / Ep[:, None]
            nm5 = dm / Em[:, None]
            n05 = d0 / E0[:, None]
            dot_pn = np.sum(np5 * nm5, axis=1)
            invE = 1.0 / (Ep + Em)

            for idx, ((vv, ww), vsq) in enumerate(zip(chans, v_sqs)):
                trp = 2.0 * ((1.0 + dot_pn) * vsq - 2.0 * np.sum(np5 * vv, axis=1) * np.sum(nm5 * vv, axis=1))
                acc[idx] += w5 * float(np.sum(wk * (-trp * invE - 2.0 * np.sum(n05 * ww, axis=1)))) / V_CELL_DIAM

            if qv == 0.0:
                acc[4] += w5 * float(np.sum(wk * (1.0 / E0))) / (12.0 * V_CELL_DIAM)
        return acc

    a0 = _eval_q(0.0)
    ap = _eval_q(+qz)
    am = _eval_q(-qz)
    diff = (0.5 * (ap + am) - a0) / (qz ** 2)

    sF = float(diff[0])
    sR_tt_cov = float(diff[1])
    sR_tt_kin = float(diff[2])
    sR_conf = float(-0.25 * diff[3])
    sR_hk = float(a0[4])

    return package_slope_metrics(M5, sF, sR_tt_cov, sR_tt_kin, sR_hk, sR_conf)


def package_slope_metrics(
    M5: float,
    sF: float,
    sR_tt_cov: float,
    sR_tt_kin: float,
    sR_hk: float,
    sR_conf: float,
) -> dict:
    """
    Convert per-layer single-Dirac slopes (s_F, s_R) into exact Route D' dimensionless
    coefficients c_F, c_R (in all diamond length conventions), N_5-independent cutoff
    scales 1/a and Lambda_diam = pi/d_nn [GeV], and tunneling ratios.
    """
    # Exact Route D' normalizations for 24 bulk Dirac (= 48 Weyl) flavors per layer:
    #   1/alpha_em^{bulk} = (sum_f N_c Q_f^2) * 4 pi * s_F * N_5 = 32 pi s_F N_5 = (16/(3 pi)) c_F N_5
    #   => c_F = 6 pi^2 s_F  (order unity! Equals average <ln(Lambda_eff / m(p_5))>!)
    cF = 6.0 * (math.pi ** 2) * sF
    #   M_Pl^2 = 24 * 16 pi * s_R * N_5 = 384 pi s_R N_5  =>  M_Pl^2 a^2 = (4/pi) c_R^(a) N_5
    #   => c_R^(a) = 96 pi^2 a^2 s_R!
    cR_a0 = 96.0 * (math.pi ** 2) * sR_tt_cov
    cR_dnn = cR_a0 * (D_NN_DIAM ** 2)
    cR_aeff = cR_a0 * (A_EFF_DIAM ** 2)
    cR_invLam = cR_a0 / (LAMBDA_DIAM_PI_DNN ** 2)

    cR_hk_a0 = 96.0 * (math.pi ** 2) * sR_hk
    cR_hk_dnn = cR_hk_a0 * (D_NN_DIAM ** 2)
    cR_kin_a0 = 96.0 * (math.pi ** 2) * sR_tt_kin

    # Exact N_5 needed for 1/alpha_em^{bulk}(M_Pl) = 104.512 (24-Dirac vs 48-Dirac chiral)
    n5_for_104_24D = TARGET_N5_CF / cF if cF > 0 else float("nan")
    n5_for_104_48D = 0.5 * n5_for_104_24D

    # Exact N_5-independent ratio: M_Pl^2 a^2 alpha = (3/4) (c_R^(a) / c_F) = 12 a^2 (s_R / s_F)
    # => 1/a_0 = M_Pl * sqrt(alpha(M_Pl) * s_F / (12 * s_R))  [completely independent of a convention!]
    def _cutoffs_from_sR(sR_val: float) -> dict:
        if sF <= 0.0 or sR_val <= 0.0:
            return {
                "MPl2_a0_2_alpha": None,
                "inv_a0_GeV": None,
                "inv_dnn_GeV": None,
                "inv_aeff_GeV": None,
                "Lambda_diam_pi_dnn_GeV": None,
                "Lambda_diam_over_MPl_bar": None,
                "Lambda_diam_over_MPl": None,
            }
        ratio_a0 = 12.0 * (sR_val / sF)
        inv_a0 = M_PL_GEV * math.sqrt(ALPHA_EM_MPL_2L / ratio_a0)
        inv_dnn = inv_a0 / D_NN_DIAM
        inv_aeff = inv_a0 / A_EFF_DIAM
        lam_diam = inv_a0 * LAMBDA_DIAM_PI_DNN
        return {
            "MPl2_a0_2_alpha": float(ratio_a0),
            "MPl2_dnn_2_alpha": float(ratio_a0 * (D_NN_DIAM ** 2)),
            "MPl2_invLam_2_alpha": float(ratio_a0 / (LAMBDA_DIAM_PI_DNN ** 2)),
            "inv_a0_GeV": float(inv_a0),
            "inv_dnn_GeV": float(inv_dnn),
            "inv_aeff_GeV": float(inv_aeff),
            "Lambda_diam_pi_dnn_GeV": float(lam_diam),
            "Lambda_diam_over_MPl_bar": float(lam_diam / M_PL_RED_GEV),
            "Lambda_diam_over_MPl": float(lam_diam / M_PL_GEV),
        }

    # Exact Shamir decay rate at Gamma: gamma(M_5) = -ln|1 - M_5|
    if abs(1.0 - M5) < 1e-12:
        gamma_exact = None
        tun_ratio = None
        n5_from_me = 0.0
        inv_alpha_from_me_N5 = 0.0
    else:
        gamma_exact = float(-math.log(abs(1.0 - M5)))
        tun_ratio = float((3.0 * math.pi * gamma_exact) / (16.0 * cF)) if cF > 0 else None
        n5_from_me = float(LN_MPL_OVER_ME / gamma_exact) if gamma_exact > 0 else None
        inv_alpha_from_me_N5 = float((16.0 / (3.0 * math.pi)) * cF * n5_from_me) if n5_from_me is not None else None

    return {
        "M5": float(M5),
        "s_F_per_layer": float(sF),
        "c_F": float(cF),
        "four_pi_s_F": float(4.0 * math.pi * sF),
        "inv_alpha_per_layer_3gen_24D": float((16.0 / (3.0 * math.pi)) * cF),
        "N5_for_104p51_24D": float(n5_for_104_24D),
        "N5_for_104p51_48D_chiral": float(n5_for_104_48D),
        "s_R_TT_cov_a0m2": float(sR_tt_cov),
        "s_R_TT_kin_a0m2": float(sR_tt_kin),
        "s_R_HK_a1_a0m2": float(sR_hk),
        "s_R_conf_fixedBZ_a0m2": float(sR_conf),
        "c_R_TT_cov_a0": float(cR_a0),
        "c_R_TT_cov_dnn": float(cR_dnn),
        "c_R_TT_cov_aeff": float(cR_aeff),
        "c_R_TT_cov_invLam": float(cR_invLam),
        "c_R_HK_a1_a0": float(cR_hk_a0),
        "c_R_HK_a1_dnn": float(cR_hk_dnn),
        "c_R_TT_kin_a0": float(cR_kin_a0),
        "cutoff_TT_cov": _cutoffs_from_sR(sR_tt_cov),
        "cutoff_HK_a1": _cutoffs_from_sR(sR_hk),
        "cutoff_TT_kin": _cutoffs_from_sR(sR_tt_kin),
        "gamma_Shamir_Gamma": gamma_exact,
        "tunneling_ratio_3pi_gamma_over_16_cF": tun_ratio,
        "N5_from_me_over_MPl": n5_from_me,
        "inv_alpha_em_predicted_at_me_N5": inv_alpha_from_me_N5,
    }


# ---------------------------------------------------------------------------
# Continuum Sakharov Gravity Benchmark (Certifies Exact -1/(96 pi^2) Sign & Normalization)
# ---------------------------------------------------------------------------
def certify_continuum_and_lattice_sakharov_gravity() -> dict:
    """
    Certify exact normalization and sign of our lattice unimodular TT graviton kernel:
      1. Exact 4D continuum Pauli-Villars check: ratio of TT graviton kappa_ind to
         exact Seeley-DeWitt heat kernel +(1/(96 pi^2)) sum c_i m_i^2 ln(m_i^2) == 1.000000.
      2. Exact 3D FCC Symanzik Wilson-Dirac (chiral-even part) IR mass-running check:
         d(kappa_TT)/d(m^2) vs ln(1/m^2) recovers exact -1/(96 pi^2) = -0.00105543 to < 1%.
      3. Same IR check for lattice heat-kernel a_1 trace kappa_HK = (1/(12 V_cell)) int (1/E).
    """
    from scipy.integrate import quad

    # 1. Continuum exact analytical TT graviton vs Seeley-DeWitt heat kernel
    mu_g, wmu_g = np.polynomial.legendre.leggauss(16)

    def _f2_tt(k_val: float, m_val: float) -> float:
        E = math.sqrt(k_val * k_val + m_val * m_val)
        r2 = (k_val * k_val) * (1.0 - mu_g * mu_g)
        kz2 = (k_val * k_val) * (mu_g * mu_g)
        A = 1.0 - r2 / (E * E)
        val = (r2 / (16.0 * E ** 3)) * (
            1.0 + A * (1.0 - 2.0 * kz2 / (E * E)) + 0.5 * (1.0 + A) * (1.0 - kz2 / (E * E))
        )
        return float(np.sum(wmu_g * val)) * (k_val * k_val) / (4.0 * math.pi ** 2)

    M_pv = 5.0
    m_chk = 0.2
    m3 = math.sqrt(2.0 * M_pv * M_pv - m_chk * m_chk)
    val_tt, _ = quad(
        lambda kv: _f2_tt(kv, m_chk) - 2.0 * _f2_tt(kv, M_pv) + _f2_tt(kv, m3),
        0.0, 200.0, epsabs=1e-11, epsrel=1e-11,
    )
    hk_exact = (1.0 / (96.0 * math.pi ** 2)) * (
        m_chk ** 2 * math.log(m_chk ** 2) - 2.0 * M_pv ** 2 * math.log(M_pv ** 2) + m3 ** 2 * math.log(m3 ** 2)
    )
    cont_ratio = float(val_tt / hk_exact)
    assert abs(cont_ratio - 1.0) < 1e-4, f"Continuum TT vs Seeley-DeWitt mismatch: {cont_ratio}"

    # 2. Lattice Symanzik FCC Wilson-Dirac IR mass-running check (even part cancels Wilson O(a m))
    hops = np.vstack([FCC_NN, 2.0 * FCC_NN])
    c_kin = np.vstack([(4.0 / 3.0) * FCC_NN / 32.0, -(1.0 / 6.0) * FCC_NN / 32.0])
    c_wil = np.concatenate([(4.0 / 3.0) * np.full(12, 1.0 / 32.0), -(1.0 / 3.0) * np.full(12, 1.0 / 32.0)])
    k, wk = make_fcc_bz_grid(40, alpha_stretch=0.95)
    ph0 = k @ hops.T
    s0 = np.sin(ph0) @ c_kin
    W0 = (1.0 - np.cos(ph0)) @ c_wil

    def _eval_sym_even(m_val: float) -> tuple[float, float]:
        qz = min(1e-4, 0.01 * m_val)
        q_vec = np.array([0.0, 0.0, qz])
        php = (k + 0.5 * q_vec[None, :]) @ hops.T
        phm = (k - 0.5 * q_vec[None, :]) @ hops.T
        sp, Wp = np.sin(php) @ c_kin, (1.0 - np.cos(php)) @ c_wil
        sm, Wm = np.sin(phm) @ c_kin, (1.0 - np.cos(phm)) @ c_wil
        v1 = np.zeros((len(k), 4))
        v1[:, 0], v1[:, 1] = -0.5 * s0[:, 1], -0.5 * s0[:, 0]
        v2 = np.zeros((len(k), 4))
        v2[:, 0], v2[:, 1] = 0.25 * s0[:, 0], 0.25 * s0[:, 1]
        v1_sq = np.sum(v1 * v1, axis=1)

        def _one_sign(mm: float) -> tuple[float, float]:
            dp = np.column_stack([sp, mm + Wp])
            dm = np.column_stack([sm, mm + Wm])
            d0 = np.column_stack([s0, mm + W0])
            Ep = np.sqrt(np.sum(dp ** 2, axis=1))
            Em = np.sqrt(np.sum(dm ** 2, axis=1))
            E0 = np.sqrt(np.sum(d0 ** 2, axis=1))
            np4, nm4, n04 = dp / Ep[:, None], dm / Em[:, None], d0 / E0[:, None]
            # q = 0
            tr0 = 2.0 * (2.0 * v1_sq - 2.0 * (np.sum(n04 * v1, axis=1) ** 2))
            p0 = float(np.sum(wk * (-tr0 / (2.0 * E0) - 2.0 * np.sum(n04 * v2, axis=1)))) / V_CELL_DIAM
            # q = +qz (even by symmetry)
            dot_pn = np.sum(np4 * nm4, axis=1)
            trp = 2.0 * ((1.0 + dot_pn) * v1_sq - 2.0 * np.sum(np4 * v1, axis=1) * np.sum(nm4 * v1, axis=1))
            pq = float(np.sum(wk * (-trp / (Ep + Em) - 2.0 * np.sum(n04 * v2, axis=1)))) / V_CELL_DIAM
            hk = float(np.sum(wk * (1.0 / E0))) / (12.0 * V_CELL_DIAM)
            return (pq - p0) / (qz ** 2), hk

        k_pos, h_pos = _one_sign(+m_val)
        k_neg, h_neg = _one_sign(-m_val)
        return 0.5 * (k_pos + k_neg), 0.5 * (h_pos + h_neg)

    ms = [0.005, 0.01, 0.02, 0.04]
    vals = [_eval_sym_even(m) for m in ms]
    k_tt = [v[0] for v in vals]
    k_hk = [v[1] for v in vals]

    # Exact IR log slope between pairs (0.005, 0.01) and (0.01, 0.02)
    def _log_slope(arr):
        m0, m1, m2 = ms[0], ms[1], ms[2]
        d01 = (arr[1] - arr[0]) / (m1 ** 2 - m0 ** 2)
        d12 = (arr[2] - arr[1]) / (m2 ** 2 - m1 ** 2)
        x01 = (m1 ** 2 * math.log(1.0 / m1 ** 2) - m0 ** 2 * math.log(1.0 / m0 ** 2)) / (m1 ** 2 - m0 ** 2)
        x12 = (m2 ** 2 * math.log(1.0 / m2 ** 2) - m1 ** 2 * math.log(1.0 / m1 ** 2)) / (m2 ** 2 - m1 ** 2)
        return float((d12 - d01) / (x12 - x01))

    exact_ir_slope = -1.0 / (96.0 * math.pi ** 2)
    sl_tt = _log_slope(k_tt)
    sl_hk = _log_slope(k_hk)
    ratio_tt = sl_tt / exact_ir_slope
    ratio_hk = sl_hk / exact_ir_slope
    assert abs(ratio_tt - 1.0) < 0.02, f"Lattice TT IR Sakharov slope failed: {ratio_tt}"
    assert abs(ratio_hk - 1.0) < 0.02, f"Lattice HK IR Sakharov slope failed: {ratio_hk}"

    return {
        "continuum_PV_TT_vs_SeeleyDeWitt_ratio": cont_ratio,
        "exact_continuum_IR_slope_minus_1_over_96pi2": exact_ir_slope,
        "lattice_symanzik_TT_IR_slope": sl_tt,
        "lattice_symanzik_TT_IR_ratio": float(ratio_tt),
        "lattice_symanzik_HK_a1_IR_slope": sl_hk,
        "lattice_symanzik_HK_a1_IR_ratio": float(ratio_hk),
        "positive_newton_sign_explanation": (
            "For 1 four-component Dirac fermion, Grassmann statistics gives S_eff = +(1/2) int (ds/s) Tr e^{-s(-D^2+m^2)} "
            "(opposite sign to scalars), while Lichnerowicz -D^2 = -nabla^2 + (1/4) R makes a_1 = 4*(1/6 - 1/4) R = -(1/3) R < 0. "
            "Minus times minus yields POSITIVE induced Newton stiffness delta(1/(16 pi G)) = +(1/(96 pi^2))[Lambda^2 - m^2 ln(Lambda^2/m^2)] > 0, "
            "i.e. delta(M_Pl^2) = +(1/(6 pi)) Lambda^2 per Dirac flavor -> M_Pl^2 a^2 = (4/pi) c_R N_5 for 24 Dirac (= 48 Weyl) flavors. "
            "Notice the subleading log term -m^2 ln(Lambda^2/m^2) is NEGATIVE, which is why holding the coordinate BZ fixed under a "
            "spatial conformal rescaling drops the positive +Lambda^2 Fujikawa cutoff term and exposes only the negative mass term."
        ),
    }


# ---------------------------------------------------------------------------
# Parts A & B: Exact Finite-N_5 Sweep, PV Control, Ward Identity,
#              Nk Richardson Convergence & Fine 5D Bloch M_5 Scan
# ---------------------------------------------------------------------------
def run_parts_ab_bulk_em_and_gravity() -> dict:
    print("  [Part A/B] Running Ward-Takahashi, EXP-LP-033 PV control, and Sakharov gravity certification...", flush=True)

    # 1. Exact Ward-Takahashi Identity Certification (No-PV and PV, Standard and Symanzik!)
    Nk_w = 16
    B_FCC = 0.5 * math.pi * np.array([[-1.0, 1.0, 1.0], [1.0, -1.0, 1.0], [1.0, 1.0, -1.0]], dtype=np.float64)
    q_comm = (2.0 / Nk_w) * (1.0 * B_FCC[0] + 2.0 * B_FCC[1] + 3.0 * B_FCC[2])
    Pi_std_raw = pi_tensor_dw_general(0.02, 1.0, 8, Nk_w, q_comm, symanzik=False)
    Pi_std_pv = pi_tensor_dw_general(1.00, 1.0, 8, Nk_w, q_comm, symanzik=False)
    Pi_sym_raw = pi_tensor_dw_general(0.02, 1.0, 8, Nk_w, q_comm, symanzik=True)
    Pi_sym_pv = pi_tensor_dw_general(1.00, 1.0, 8, Nk_w, q_comm, symanzik=True)

    ward_std_raw = float(np.linalg.norm(q_comm @ Pi_std_raw))
    ward_std_pv = float(np.linalg.norm(q_comm @ (Pi_std_raw - Pi_std_pv)))
    ward_sym_raw = float(np.linalg.norm(q_comm @ Pi_sym_raw))
    ward_sym_pv = float(np.linalg.norm(q_comm @ (Pi_sym_raw - Pi_sym_pv)))

    assert ward_std_raw < 1e-15, f"Standard DW raw Ward identity failed: {ward_std_raw}"
    assert ward_std_pv < 1e-15, f"Standard DW PV Ward identity failed: {ward_std_pv}"
    assert ward_sym_raw < 1e-15, f"Symanzik DW raw Ward identity failed: {ward_sym_raw}"
    assert ward_sym_pv < 1e-15, f"Symanzik DW PV Ward identity failed: {ward_sym_pv}"

    # 2. Direct EXP-LP-033 PV-Subtracted Control Cross-Check (< 1e-6!)
    #    Reproduce EXP-LP-033 Ns = 8, 12, 16, 20 at M5=1.0, mf=0.02, Nk=16, alpha_stretch=0.985, qz=1e-5
    lp033_control = []
    lp033_ref_map = None
    if LP033_JSON.exists():
        with LP033_JSON.open("r", encoding="utf-8") as f:
            lp033_data = json.load(f)
        lp033_ref_map = {
            int(row["Ns"]): row
            for row in lp033_data["part2_diamond_sakharov_vacuum_polarization"][
                "model_d_4plus1D_kaplan_domain_wall_module41"
            ]["Ns_pauli_villars_convergence"]
        }

    max_lp033_diff = 0.0
    for ns_c in (8, 12, 16, 20):
        res_f = eval_dw_finite_ns_fused(0.02, 1.0, ns_c, 16, qz=1e-5, symanzik=False, alpha_stretch=0.985)
        res_pv = eval_dw_finite_ns_fused(1.00, 1.0, ns_c, 16, qz=1e-5, symanzik=False, alpha_stretch=0.985)
        pt_sub = res_f["Pi_T_em"] - res_pv["Pi_T_em"]
        # Also cross-check against imported exp_lp033 function directly
        qz_v = np.array([0.0, 0.0, 1e-5])
        p0_33 = pi_tensor_dw_diamond(0.02, 1.0, ns_c, 16, np.zeros(3), alpha_stretch=0.985, xx_only=True)[0, 0]
        pp_33 = pi_tensor_dw_diamond(0.02, 1.0, ns_c, 16, qz_v, alpha_stretch=0.985, xx_only=True)[0, 0]
        pm_33 = pi_tensor_dw_diamond(0.02, 1.0, ns_c, 16, -qz_v, alpha_stretch=0.985, xx_only=True)[0, 0]
        pt_raw_33 = float((0.5 * (pp_33 + pm_33) - p0_33) / (1e-5 ** 2))
        diff_raw = abs(res_f["Pi_T_em"] - pt_raw_33)
        diff_json = abs(pt_sub - lp033_ref_map[ns_c]["Pi_T_DW_minus_PV"]) if lp033_ref_map else 0.0
        max_lp033_diff = max(max_lp033_diff, diff_raw, diff_json)
        lp033_control.append({
            "Ns": ns_c,
            "Pi_T_raw_lp036": float(res_f["Pi_T_em"]),
            "Pi_T_raw_lp033": pt_raw_33,
            "Pi_T_PV_lp036": float(res_pv["Pi_T_em"]),
            "Pi_T_DW_minus_PV_lp036": float(pt_sub),
            "Pi_T_DW_minus_PV_lp033_json": float(lp033_ref_map[ns_c]["Pi_T_DW_minus_PV"]) if lp033_ref_map else None,
            "abs_diff_vs_lp033": float(max(diff_raw, diff_json)),
        })
    assert max_lp033_diff < 1e-6, f"EXP-LP-033 control mismatch: {max_lp033_diff}"

    # 3. Certify Continuum & Lattice Sakharov Induced Gravity Normalization
    grav_cert = certify_continuum_and_lattice_sakharov_gravity()

    # 4. Exact Finite-N_5 Sweep across N_5 in {4, 8, 12, 16, 20, 28, 40} and M_5 in {0.4, 0.7, 1.0, 1.3, 1.6, 1.8}
    #    for BOTH Standard 4+1D Kaplan DW Diamond AND Symanzik-Improved 4+1D Kaplan DW Diamond!
    N5_GRID = [4, 8, 12, 16, 20, 28, 40]
    M5_GRID = [0.4, 0.7, 1.0, 1.3, 1.6, 1.8]
    MF_BULK = 0.02  # Small physical brane mass (zero mode contributes only to O(1) intercept a_0, NOT bulk slope!)
    NK_FINITE = 16

    finite_sweeps = {}
    for variant, is_sym in [("standard_fcc_dw", False), ("symanzik_fcc_dw", True)]:
        print(f"  [Part A/B] Finite-N5 sweep ({variant}) across N_5={N5_GRID} x M_5={M5_GRID}...", flush=True)
        by_m5 = {}
        for M5 in M5_GRID:
            rows = []
            for ns in N5_GRID:
                r = eval_dw_finite_ns_fused(MF_BULK, M5, ns, NK_FINITE, qz=1e-4, symanzik=is_sym, alpha_stretch=0.0)
                rows.append(r)

            # Linear regression Pi_T(N_5) = a_0 + s_F * N_5 and kappa(N_5) = b_0 + s_R * N_5
            # Fit across asymptotic bulk range N_5 >= 12 (and also report full N_5 >= 4 fit!)
            ns_all = np.array([x["Ns"] for x in rows], dtype=np.float64)
            pi_all = np.array([x["Pi_T_em"] for x in rows], dtype=np.float64)
            ktt_all = np.array([x["kappa_TT_cov"] for x in rows], dtype=np.float64)
            kkin_all = np.array([x["kappa_TT_kin"] for x in rows], dtype=np.float64)
            khk_all = np.array([x["kappa_HK_a1"] for x in rows], dtype=np.float64)
            kcf_all = np.array([x["kappa_conf_fixedBZ"] for x in rows], dtype=np.float64)

            def _linfit(x_arr, y_arr, mask):
                xm, ym = x_arr[mask], y_arr[mask]
                slope, intercept = np.polyfit(xm, ym, 1)
                pred = intercept + slope * xm
                ss_res = float(np.sum((ym - pred) ** 2))
                ss_tot = float(np.sum((ym - np.mean(ym)) ** 2))
                r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 1.0
                max_rel_res = float(np.max(np.abs(ym - pred)) / np.max(np.abs(ym)))
                return float(slope), float(intercept), float(r2), max_rel_res

            mask_asym = ns_all >= 12
            mask_full = ns_all >= 4

            sF_fit, a0_fit, r2_em_asym, maxres_em = _linfit(ns_all, pi_all, mask_asym)
            sF_full, a0_full, r2_em_full, _ = _linfit(ns_all, pi_all, mask_full)
            sR_tt_fit, b0_tt, r2_tt_asym, maxres_tt = _linfit(ns_all, ktt_all, mask_asym)
            sR_kin_fit, b0_kin, r2_kin_asym, _ = _linfit(ns_all, kkin_all, mask_asym)
            sR_hk_fit, b0_hk, r2_hk_asym, _ = _linfit(ns_all, khk_all, mask_asym)
            sR_cf_fit, b0_cf, r2_cf_asym, _ = _linfit(ns_all, kcf_all, mask_asym)

            # Exact 5D Bloch-Szego cross-check at identical Nk=16!
            bloch_nk16 = eval_5d_bloch_bulk_slopes(M5, Nk=NK_FINITE, Np5=48, symanzik=is_sym)
            # High-precision 5D Bloch-Szego at Nk=24, Np5=48
            bloch_nk24 = eval_5d_bloch_bulk_slopes(M5, Nk=24, Np5=48, symanzik=is_sym)

            bloch_vs_finite_sF_rel = abs(sF_fit - bloch_nk16["s_F_per_layer"]) / abs(bloch_nk16["s_F_per_layer"])
            bloch_vs_finite_sR_rel = abs(sR_tt_fit - bloch_nk16["s_R_TT_cov_a0m2"]) / abs(bloch_nk16["s_R_TT_cov_a0m2"])

            metrics_fit = package_slope_metrics(M5, sF_fit, sR_tt_fit, sR_kin_fit, sR_hk_fit, sR_cf_fit)

            # Assert strict positivity & high R^2 linearity for EM and both covariant gravity estimators!
            # Inside the deep single-cone chiral interior (0.7 <= M_5 <= 1.3, short 5D correlation length xi_5 < 1),
            # require ultra-strict R^2 > 0.9999; near phase transitions (M_5 = 0.4, 1.6, 1.8 where xi_5 ~ 5-10 layers),
            # require R^2 > 0.995 (asymptotic) and > 0.985 (full N_5 = 4..40).
            assert sF_fit > 0.0, f"{variant} M5={M5}: c_F NOT positive ({sF_fit})"
            assert sR_tt_fit > 0.0 and sR_hk_fit > 0.0, f"{variant} M5={M5}: c_R NOT positive!"
            in_deep_interior = (0.65 <= M5 <= 1.35)
            assert r2_em_asym > (0.9999 if in_deep_interior else 0.995), f"{variant} M5={M5}: EM asym R^2={r2_em_asym}"
            assert r2_em_full > (0.999 if in_deep_interior else 0.985), f"{variant} M5={M5}: EM full R^2={r2_em_full}"
            assert r2_tt_asym > (0.999 if in_deep_interior else 0.990), f"{variant} M5={M5}: Gravity TT R^2={r2_tt_asym}"
            assert r2_hk_asym > (0.9999 if in_deep_interior else 0.998), f"{variant} M5={M5}: Gravity HK R^2={r2_hk_asym}"

            by_m5[f"{M5:.2f}"] = {
                "M5": M5,
                "finite_N5_table": rows,
                "linear_fit_N5_ge_12": {
                    "a0_em_intercept": a0_fit,
                    "sF_em_slope": sF_fit,
                    "R2_em_asym": r2_em_asym,
                    "R2_em_full_N5_4_to_40": r2_em_full,
                    "sF_em_slope_full_N5_4_to_40": sF_full,
                    "max_rel_residual_em": maxres_em,
                    "b0_TT_cov_intercept": b0_tt,
                    "sR_TT_cov_slope": sR_tt_fit,
                    "R2_TT_cov_asym": r2_tt_asym,
                    "max_rel_residual_TT_cov": maxres_tt,
                    "b0_HK_a1_intercept": b0_hk,
                    "sR_HK_a1_slope": sR_hk_fit,
                    "R2_HK_a1_asym": r2_hk_asym,
                    "b0_TT_kin_intercept": b0_kin,
                    "sR_TT_kin_slope": sR_kin_fit,
                    "R2_TT_kin_asym": r2_kin_asym,
                    "b0_conf_fixedBZ_intercept": b0_cf,
                    "sR_conf_fixedBZ_slope": sR_cf_fit,
                    "R2_conf_fixedBZ_asym": r2_cf_asym,
                },
                "bloch_szego_crosscheck_Nk16": {
                    "sF_bloch_Nk16": bloch_nk16["s_F_per_layer"],
                    "sR_TT_cov_bloch_Nk16": bloch_nk16["s_R_TT_cov_a0m2"],
                    "sR_HK_a1_bloch_Nk16": bloch_nk16["s_R_HK_a1_a0m2"],
                    "rel_diff_finite_vs_bloch_sF": float(bloch_vs_finite_sF_rel),
                    "rel_diff_finite_vs_bloch_sR": float(bloch_vs_finite_sR_rel),
                },
                "bloch_szego_Nk24_metrics": bloch_nk24,
                "finite_fit_metrics": metrics_fit,
            }
        finite_sweeps[variant] = by_m5

    # 5. BZ Continuum Convergence Certification (N_k = 16, 24, 32 Richardson at M_5 = 1.0)
    print("  [Part A/B] Certifying N_k = 16, 24, 32 Richardson BZ convergence at M_5 = 1.0...", flush=True)
    nk_conv = {}
    for variant, is_sym in [("standard_fcc_dw", False), ("symanzik_fcc_dw", True)]:
        sF_by_nk, sR_tt_by_nk, sR_hk_by_nk = {}, {}, {}
        for nk in (16, 24, 32):
            b = eval_5d_bloch_bulk_slopes(1.0, Nk=nk, Np5=48, symanzik=is_sym)
            sF_by_nk[nk] = b["c_F"]
            sR_tt_by_nk[nk] = b["c_R_TT_cov_a0"]
            sR_hk_by_nk[nk] = b["c_R_HK_a1_a0"]
        r_cF = richardson_extrapolate_nk(sF_by_nk)
        r_cR_tt = richardson_extrapolate_nk(sR_tt_by_nk)
        r_cR_hk = richardson_extrapolate_nk(sR_hk_by_nk)
        assert r_cF["convergence_diff_max"] < 1e-4, f"{variant} c_F Nk convergence failed: {r_cF}"
        assert r_cR_tt["convergence_diff_max"] < 5e-4, f"{variant} c_R_TT Nk convergence failed: {r_cR_tt}"
        nk_conv[variant] = {
            "c_F_M5_1p0": r_cF,
            "c_R_TT_cov_a0_M5_1p0": r_cR_tt,
            "c_R_HK_a1_a0_M5_1p0": r_cR_hk,
        }

    # 6. Fine 31-Point M_5 Scan across [0.15, 1.90] (Dense Around M_5 = 1.0 & Phase Transition 1.5!)
    M5_FINE = [
        0.15, 0.25, 0.35, 0.40, 0.48, 0.535, 0.60, 0.70, 0.76, 0.82,
        0.88, 0.92, 0.95, 0.98, 1.00, 1.02, 1.05, 1.08, 1.12, 1.18,
        1.25, 1.30, 1.38, 1.44, 1.48, 1.52, 1.56, 1.60, 1.70, 1.80, 1.90,
    ]
    print(f"  [Part A/B] Running fine {len(M5_FINE)}-point M_5 scan (standard & Symanzik, Nk=20, Np5=48)...", flush=True)
    fine_scan = {}
    for variant, is_sym in [("standard_fcc_dw", False), ("symanzik_fcc_dw", True)]:
        fine_scan[variant] = [
            eval_5d_bloch_bulk_slopes(m5, Nk=20, Np5=48, symanzik=is_sym)
            for m5 in M5_FINE
        ]

    # 7. Standard Model Gauge Universality Audit (SU(3)_c x SU(2)_L x U(1)_Y at M_Pl)
    #    Because 1 complete SM generation has identical Dynkin index T_1 = T_2 = T_3 = 1 (SU(5) anomaly-free),
    #    a universal bulk (same N_5, M_5 for all SM fermions) forces:
    #      1/alpha_1^{bulk} = 1/alpha_2^{bulk} = 1/alpha_3^{bulk} = (3/8) * (1/alpha_em^{bulk})!
    inv_a_univ_bulk = (3.0 / 8.0) * INV_ALPHA_EM_MPL_2L  # 39.1920
    sm_gauge_universality = {
        "universal_bulk_prediction_at_104p51": {
            "inv_alpha_em": INV_ALPHA_EM_MPL_2L,
            "inv_alpha_1": inv_a_univ_bulk,
            "inv_alpha_2": inv_a_univ_bulk,
            "inv_alpha_3": inv_a_univ_bulk,
            "sin2_thetaW_bulk": 3.0 / 8.0,
        },
        "true_2loop_SM_MSbar_at_MPl": {
            "inv_alpha_em": INV_ALPHA_EM_MPL_2L,
            "inv_alpha_1": INV_ALPHA_1_MPL_2L,
            "inv_alpha_2": INV_ALPHA_2_MPL_2L,
            "inv_alpha_3": INV_ALPHA_3_MPL_2L,
            "sin2_thetaW_MPl": INV_ALPHA_2_MPL_2L / INV_ALPHA_EM_MPL_2L,
        },
        "mismatch_bulk_minus_SM_at_MPl": {
            "delta_inv_alpha_1": float(inv_a_univ_bulk - INV_ALPHA_1_MPL_2L),
            "delta_inv_alpha_2": float(inv_a_univ_bulk - INV_ALPHA_2_MPL_2L),
            "delta_inv_alpha_3": float(inv_a_univ_bulk - INV_ALPHA_3_MPL_2L),
            "rel_err_alpha_1_pct": float(100.0 * (inv_a_univ_bulk - INV_ALPHA_1_MPL_2L) / INV_ALPHA_1_MPL_2L),
            "rel_err_alpha_2_pct": float(100.0 * (inv_a_univ_bulk - INV_ALPHA_2_MPL_2L) / INV_ALPHA_2_MPL_2L),
            "rel_err_alpha_3_pct": float(100.0 * (inv_a_univ_bulk - INV_ALPHA_3_MPL_2L) / INV_ALPHA_3_MPL_2L),
        },
        "note": (
            "Each complete SM generation has identical Dynkin indices T_1 = T_2 = T_3 = 1 (exact SU(5) "
            "universality). Thus a flavor-universal 4+1D bulk that matches 1/alpha_em(M_Pl) = 104.51 "
            "automatically predicts 1/alpha_1 = 1/alpha_2 = 1/alpha_3 = 39.19 (sin^2 theta_W = 3/8 = 0.375), "
            "whereas 2-loop SM running gives (33.19, 49.20, 52.97) with sin^2 theta_W = 0.471 at M_Pl. "
            "Splitting (alpha_1, alpha_2, alpha_3) requires non-universal bulk masses M_{5,f}, bulk gauge-KK "
            "contributions, or intermediate threshold states (identical to standard GUT non-unification)."
        ),
    }

    return {
        "ward_identity_certification": {
            "Nk": Nk_w,
            "q_commensurate": q_comm.tolist(),
            "standard_dw_raw_noPV": ward_std_raw,
            "standard_dw_minus_PV": ward_std_pv,
            "symanzik_dw_raw_noPV": ward_sym_raw,
            "symanzik_dw_minus_PV": ward_sym_pv,
        },
        "exp_lp033_pv_control_crosscheck": {
            "max_abs_diff_vs_lp033": float(max_lp033_diff),
            "rows": lp033_control,
        },
        "sakharov_gravity_normalization_certification": grav_cert,
        "N5_grid": N5_GRID,
        "M5_grid": M5_GRID,
        "finite_N5_sweeps": finite_sweeps,
        "Nk_richardson_convergence_M5_1p0": nk_conv,
        "fine_M5_scan": fine_scan,
        "sm_gauge_universality_audit": sm_gauge_universality,
    }


# ---------------------------------------------------------------------------
# Part C: Exact Kaplan Transfer-Matrix Decay Rate gamma(M_5) & Tunneling Law
# ---------------------------------------------------------------------------
def run_part_c_kaplan_tunneling_law(part_ab: dict) -> dict:
    """
    1. Directly measure residual chiral mass m_res(N_5; m_f=0) from the smallest
       singular value of the exact Shamir domain-wall transfer matrix M_RL(k) at
       Gamma (W=0) and at the L-point doubler (W=1.5 std / 2.0 sym) across
       N_5 in {4, 8, 12, 16, 20, 28, 40}, extracting gamma_measured(M_5) and
       verifying exact match to gamma_analytic = -ln|1 - M_5|!
    2. Test Fable 5.2's tunneling identity R(M_5) = 3 pi gamma(M_5) / (16 c_F(M_5))
       against nature's ln(M_Pl/m_e)*alpha(M_Pl) = 0.493031 across all M_5, solving
       exact roots M_5* (via brentq) for both standard and Symanzik DW!
    """
    print("  [Part C] Measuring transfer-matrix decay rate gamma(M_5) & testing tunneling law...", flush=True)
    N5_GRID = [4, 8, 12, 16, 20, 28, 40]
    M5_GRID = [0.4, 0.7, 1.0, 1.3, 1.6, 1.8]

    def _mres_svd(W_val: float, M5: float, Ns: int) -> float:
        M = np.zeros((Ns, Ns), dtype=np.float64)
        idx = np.arange(Ns)
        M[idx, idx] = W_val - M5 + 1.0
        if Ns > 1:
            M[idx[:-1], idx[1:]] = -1.0
        sv = np.linalg.svd(M, compute_uv=False)
        return float(sv[-1])

    transfer_audit = {}
    for variant, W_L in [("standard_fcc_dw", 1.5), ("symanzik_fcc_dw", 2.0)]:
        rows_m5 = {}
        for M5 in M5_GRID:
            mres_gamma = [_mres_svd(0.0, M5, ns) for ns in N5_GRID]
            mres_L = [_mres_svd(W_L, M5, ns) for ns in N5_GRID]

            # Exact analytical Gamma decay rate: gamma = -ln|1 - M_5|
            if abs(1.0 - M5) < 1e-12:
                gamma_exact = None
                gamma_meas = None
                gamma_rel_err = 0.0
                # Verify exact zero singular value at M5 = 1.0 to < 1e-15!
                assert max(mres_gamma) < 1e-15, f"Expected exact zero mode at M5=1.0, got {max(mres_gamma)}"
            else:
                gamma_exact = float(-math.log(abs(1.0 - M5)))
                # Fit ln(m_res) = c - gamma * N_5 over points above machine floor (m_res > 1e-13)
                valid = [(ns, mr) for ns, mr in zip(N5_GRID, mres_gamma) if mr > 1e-13]
                ns_v = np.array([p[0] for p in valid], dtype=np.float64)
                lm_v = np.array([math.log(p[1]) for p in valid], dtype=np.float64)
                # Use the largest 2 valid N_5 points for asymptotic slope (zero prefactor bias!)
                slope_asym = -(lm_v[-1] - lm_v[-2]) / (ns_v[-1] - ns_v[-2])
                gamma_meas = float(slope_asym)
                gamma_rel_err = float(abs(gamma_meas - gamma_exact) / gamma_exact)
                assert gamma_rel_err < 1e-4, f"Transfer matrix gamma mismatch at M5={M5}: {gamma_meas} vs {gamma_exact}"

            # Check topological mode count: Gamma bound iff 0 < M5 < 2; L-point (4 cones!) bound iff W_L < M5 < W_L + 2
            n_bound_gamma = 1 if (0.0 < M5 < 2.0) else 0
            n_bound_L = 4 if (W_L < M5 < W_L + 2.0) else 0
            # Effective tunneling metrics using Nk=24 Bloch c_F
            cF_val = part_ab["finite_N5_sweeps"][variant][f"{M5:.2f}"]["bloch_szego_Nk24_metrics"]["c_F"]
            if gamma_exact is not None:
                tun_ratio = (3.0 * math.pi * gamma_exact) / (16.0 * cF_val)
                n5_me = LN_MPL_OVER_ME / gamma_exact
                ia_pred = (16.0 / (3.0 * math.pi)) * cF_val * n5_me
                n5_me_ew = LN_VEW_OVER_ME / gamma_exact
                ia_pred_ew = (16.0 / (3.0 * math.pi)) * cF_val * n5_me_ew
            else:
                tun_ratio, n5_me, ia_pred, n5_me_ew, ia_pred_ew = None, 0.0, 0.0, 0.0, 0.0

            rows_m5[f"{M5:.2f}"] = {
                "M5": M5,
                "W_L_doubler": W_L,
                "single_cone_chiral_phase": bool(n_bound_gamma == 1 and n_bound_L == 0),
                "n_bound_modes_Gamma": n_bound_gamma,
                "n_bound_modes_L": n_bound_L,
                "m_res_Gamma_by_N5": {str(ns): float(v) for ns, v in zip(N5_GRID, mres_gamma)},
                "m_res_L_by_N5": {str(ns): float(v) for ns, v in zip(N5_GRID, mres_L)},
                "gamma_exact_analytic": gamma_exact,
                "gamma_measured_SVD": gamma_meas,
                "gamma_rel_err": gamma_rel_err,
                "c_F_Nk24": float(cF_val),
                "tunneling_ratio_3pi_gamma_over_16_cF": None if tun_ratio is None else float(tun_ratio),
                "ratio_vs_nature_0p4930": None if tun_ratio is None else float(tun_ratio / NATURE_TUNNELING_RATIO),
                "N5_for_me_over_MPl": float(n5_me),
                "inv_alpha_em_predicted_at_me_N5": float(ia_pred),
                "N5_for_me_over_vEW": float(n5_me_ew),
                "inv_alpha_em_predicted_at_vEW_N5": float(ia_pred_ew),
            }
        transfer_audit[variant] = rows_m5

    # Solve exact roots M_5* where R(M_5*) = 3 pi gamma(M_5*) / (16 c_F(M_5*)) == NATURE_TUNNELING_RATIO (0.493031)
    # on BOTH branches M_5 < 1 and M_5 > 1 (noting whether each root lies in the clean single-cone phase!)
    exact_roots = {}
    for variant, is_sym, W_L in [("standard_fcc_dw", False, 1.5), ("symanzik_fcc_dw", True, 2.0)]:
        def _res_fn(m5_val: float) -> float:
            b = eval_5d_bloch_bulk_slopes(m5_val, Nk=20, Np5=48, symanzik=is_sym)
            gam = -math.log(abs(1.0 - m5_val))
            return (3.0 * math.pi * gam) / (16.0 * b["c_F"]) - NATURE_TUNNELING_RATIO

        m5_low = float(brentq(_res_fn, 0.20, 0.96, xtol=1e-6))
        m5_high = float(brentq(_res_fn, 1.04, 1.85, xtol=1e-6))

        roots_v = {}
        for label, m5_star in [("lower_branch_M5_lt_1", m5_low), ("upper_branch_M5_gt_1", m5_high)]:
            b_star = eval_5d_bloch_bulk_slopes(m5_star, Nk=24, Np5=48, symanzik=is_sym)
            gam_s = -math.log(abs(1.0 - m5_star))
            n5_star = LN_MPL_OVER_ME / gam_s
            ia_star = (16.0 / (3.0 * math.pi)) * b_star["c_F"] * n5_star
            roots_v[label] = {
                "M5_star": m5_star,
                "in_single_cone_phase": bool(0.0 < m5_star < W_L),
                "gamma_star": float(gam_s),
                "c_F_star": float(b_star["c_F"]),
                "tunneling_ratio_star": float((3.0 * math.pi * gam_s) / (16.0 * b_star["c_F"])),
                "N5_star_24D": float(n5_star),
                "inv_alpha_em_at_N5_star": float(ia_star),
                "cutoff_TT_cov_at_M5_star": b_star["cutoff_TT_cov"],
                "cutoff_HK_a1_at_M5_star": b_star["cutoff_HK_a1"],
            }
        exact_roots[variant] = roots_v

    return {
        "nature_targets": {
            "M_Pl_GeV": M_PL_GEV,
            "M_Pl_red_GeV": M_PL_RED_GEV,
            "m_e_GeV": M_E_GEV,
            "v_EW_GeV": V_EW_GEV,
            "ln_MPl_over_me": LN_MPL_OVER_ME,
            "ln_vEW_over_me": LN_VEW_OVER_ME,
            "inv_alpha_em_MPl_2loopSM": INV_ALPHA_EM_MPL_2L,
            "nature_tunneling_ratio_lnMPlme_times_alpha": NATURE_TUNNELING_RATIO,
            "nature_tunneling_ratio_MPl_red": NATURE_TUNNELING_RATIO_RED,
            "target_N5_times_cF": TARGET_N5_CF,
        },
        "transfer_matrix_and_tunneling_by_M5": transfer_audit,
        "exact_tunneling_roots_M5_star": exact_roots,
    }


# ---------------------------------------------------------------------------
# Part D: Direct Lattice Verification of the Girth-6 Chair-Hexagon kappa^6
#         Hopping Expansion on Periodic L = 4 3D Diamond
# ---------------------------------------------------------------------------
def build_periodic_uniform_B_peierls(lat, m_flux: int) -> tuple[np.ndarray, float]:
    """
    Construct exact Dirac-quantized periodic Landau-gauge Peierls link phases A_b
    for a uniform magnetic field B = (0, 0, 2 pi m_flux / 64) on the periodic L = 4
    3D diamond FCC torus (`diamond_lattice.py`).
    Because B . (L_1 x L_2) = -2 pi m, B . (L_2 x L_3) = +2 pi m, B . (L_3 x L_1) = +2 pi m,
    every single one of the 256 chair hexagons receives exact uniform flux Phi_h = +-4 B_z
    with zero periodic boundary seam defect (< 1e-14).
    """
    N12, N23, N31 = -m_flux, +m_flux, +m_flux
    Bz = 2.0 * math.pi * float(m_flux) / float(4 * (lat.L ** 2))  # 64 for L=4
    u_sites = (lat.site_pos @ lat.box_inv) % 1.0
    u_sites[np.isclose(u_sites, 1.0, atol=1e-12)] = 0.0

    A_bond = np.zeros(lat.n_bonds, dtype=np.float64)
    for b in range(lat.n_bonds):
        u_idx, v_idx = int(lat.bond_u[b]), int(lat.bond_v[b])
        u = u_sites[u_idx]
        du = lat.bond_vec[b] @ lat.box_inv
        u_end = u + du
        u_mod = u_sites[v_idx]
        w = np.rint(u_end - u_mod).astype(np.int64)
        assert np.allclose(u_end - u_mod, w, atol=1e-11)
        line_int = 2.0 * math.pi * (
            N12 * (u[0] + 0.5 * du[0]) * du[1]
            + (N23 * (u[1] + 0.5 * du[1]) - N31 * (u[0] + 0.5 * du[0])) * du[2]
        )
        chi = 2.0 * math.pi * (w[0] * N12 * u_mod[1] + (w[1] * N23 - w[0] * N31) * u_mod[2])
        A_bond[b] = line_int - chi
    return A_bond, Bz


def run_part_d_girth6_hopping_expansion() -> dict:
    """
    Direct matrix-multiplication verification of the girth-6 chair-hexagon kappa^6
    hopping expansion on the real periodic L = 4 3D diamond complex (128 sites,
    256 bonds, 256 chair hexagons, 128 adamantane cages):
      - Certifies exact uniform magnetic flux Phi_h = +-4 B_z on all 256 hexagons (< 1e-14).
      - Computes Tr(H[U]^n) for n in {1, 2, 3, 4, 5, 6, 8} on BOTH 1-component scalar
        H_scalar[U] (128x128) and 2-component spin-1/2/Weyl H_spin[U] = H_scalar[U] (x) I_2
        (256x256), plus a random non-uniform U(1) gauge configuration control!
      - Certifies:
          * Tr(H[U]^n) === 0 for n = 1, 3, 5 (< 1e-13)
          * Tr(H[U]^2) - Tr(H[1]^2) === 0 and Tr(H[U]^4) - Tr(H[1]^4) === 0 (< 1e-13)
          * At n = 6:
              Scalar 128x128: Delta Tr(H_scalar^6) === 6  * sum_hex (2 cos Phi_hex - 2) (< 1e-11 abs, < 1e-14 rel!)
              Spin-1/2 256x256: Delta Tr(H_spin^6) === 12 * sum_hex (2 cos Phi_hex - 2) (< 1e-11 abs, < 1e-14 rel!)
      - Verifies directly the fermionic effective action determinant expansion:
          Delta S_eff = -(1/2) [ln det(m^2 + kappa^2 H_scalar[U]^2) - ln det(m^2 + kappa^2 H_scalar[1]^2)]
                      = +2 (kappa/m)^6 sum_hex (1 - cos Phi_hex) + O((kappa/m)^8) > 0!
    """
    print("  [Part D] Running direct L=4 3D diamond girth-6 kappa^6 hopping expansion audit...", flush=True)
    lat = build_diamond_lattice(L=4, a_lat=1.0)
    assert lat.n_sites == 128 and lat.n_bonds == 256 and lat.n_hex == 256 and lat.n_cages == 128

    # Build free hopping matrix H[1] (128x128)
    H1 = np.zeros((lat.n_sites, lat.n_sites), dtype=np.complex128)
    for b in range(lat.n_bonds):
        u, v = int(lat.bond_u[b]), int(lat.bond_v[b])
        H1[u, v] = 1.0
        H1[v, u] = 1.0

    # Precompute powers of H[1]
    tr1_by_n = {}
    P1 = np.eye(lat.n_sites, dtype=np.complex128)
    for n in range(1, 9):
        P1 = P1 @ H1
        tr1_by_n[n] = float(np.trace(P1).real)

    def _audit_gauge_config(label: str, A_b: np.ndarray, expected_Bz: float | None = None) -> dict:
        Phi_hex = np.sum(A_b[lat.hex_bonds] * lat.hex_bond_signs, axis=1)
        Phi_mod = (Phi_hex + math.pi) % (2.0 * math.pi) - math.pi
        max_flux_err = None
        if expected_Bz is not None:
            exp_Phi = 4.0 * expected_Bz * DELTA_INT[lat.hex_dir, 2]
            max_flux_err = float(np.max(np.abs(Phi_mod - exp_Phi)))
            assert max_flux_err < 1e-13, f"{label} uniform flux error too large: {max_flux_err}"

        HU = np.zeros((lat.n_sites, lat.n_sites), dtype=np.complex128)
        for b in range(lat.n_bonds):
            u, v = int(lat.bond_u[b]), int(lat.bond_v[b])
            ph = complex(math.cos(A_b[b]), math.sin(A_b[b]))
            HU[u, v] = ph
            HU[v, u] = ph.conjugate()

        # Also construct explicit 2-component spin-1/2 / Weyl hopping matrix H_spin = H_scalar (x) I_2 (256x256)
        H1_spin = np.kron(H1, np.eye(2, dtype=np.complex128))
        HU_spin = np.kron(HU, np.eye(2, dtype=np.complex128))

        PU = np.eye(lat.n_sites, dtype=np.complex128)
        PU_s = np.eye(2 * lat.n_sites, dtype=np.complex128)
        P1_s = np.eye(2 * lat.n_sites, dtype=np.complex128)

        traces_scalar = {}
        traces_spin = {}
        for n in range(1, 9):
            PU = PU @ HU
            PU_s = PU_s @ HU_spin
            P1_s = P1_s @ H1_spin
            if n in (1, 2, 3, 4, 5, 6, 8):
                trU = float(np.trace(PU).real)
                trU_im = float(np.trace(PU).imag)
                assert abs(trU_im) < 1e-12, f"Non-real Hermitian trace at n={n}: {trU_im}"
                diff_sc = trU - tr1_by_n[n]
                trU_s = float(np.trace(PU_s).real)
                tr1_s = float(np.trace(P1_s).real)
                diff_sp = trU_s - tr1_s
                traces_scalar[str(n)] = {
                    "Tr_HU_n": trU,
                    "Tr_H1_n": tr1_by_n[n],
                    "delta_Tr": float(diff_sc),
                }
                traces_spin[str(n)] = {
                    "Tr_HU_n": trU_s,
                    "Tr_H1_n": tr1_s,
                    "delta_Tr": float(diff_sp),
                }

        # Exact machine-precision assertions through kappa^5!
        for n_odd in ("1", "3", "5"):
            assert abs(traces_scalar[n_odd]["Tr_HU_n"]) < 1e-13
            assert abs(traces_spin[n_odd]["Tr_HU_n"]) < 1e-13
        for n_ev in ("2", "4"):
            assert abs(traces_scalar[n_ev]["delta_Tr"]) < 1e-13
            assert abs(traces_spin[n_ev]["delta_Tr"]) < 1e-13

        # Exact analytical n = 6 chair-hexagon formula!
        sum_2cos_m2 = float(np.sum(2.0 * np.cos(Phi_hex) - 2.0))
        ana_scalar_n6 = 6.0 * sum_2cos_m2    # 6 starting vertices * (e^{iPhi} + e^{-iPhi} - 2) = 12 * sum(cos Phi - 1)
        ana_spin_n6 = 12.0 * sum_2cos_m2     # 2 spin components * 6 vertices * (2 cos Phi - 2)
        err_sc_abs = abs(traces_scalar["6"]["delta_Tr"] - ana_scalar_n6)
        err_sp_abs = abs(traces_spin["6"]["delta_Tr"] - ana_spin_n6)
        err_sc_rel = err_sc_abs / abs(ana_scalar_n6) if abs(ana_scalar_n6) > 0 else 0.0
        err_sp_rel = err_sp_abs / abs(ana_spin_n6) if abs(ana_spin_n6) > 0 else 0.0
        assert err_sc_rel < 1e-13, f"{label} scalar n=6 mismatch: rel={err_sc_rel}"
        assert err_sp_rel < 1e-13, f"{label} spinor n=6 mismatch: rel={err_sp_rel}"

        # Direct fermionic effective action determinant check at small kappa/m = 0.02:
        #   Delta S_eff = -(1/2) [ln det(I + (kap/m)^2 H[U]^2) - ln det(I + (kap/m)^2 H[1]^2)]
        #               = +2 (kap/m)^6 sum_hex (1 - cos Phi_hex) + O((kap/m)^8) > 0!
        km = 0.02
        evU = np.linalg.eigvalsh(HU)
        ev1 = np.linalg.eigvalsh(H1)
        dS_exact = float(-0.5 * (np.sum(np.log1p((km * evU) ** 2)) - np.sum(np.log1p((km * ev1) ** 2))))
        dS_ana6 = float(2.0 * (km ** 6) * np.sum(1.0 - np.cos(Phi_hex)))
        dS_rel_err = abs(dS_exact - dS_ana6) / abs(dS_ana6)
        assert dS_exact > 0.0 and dS_rel_err < 0.02, f"{label} det expansion check failed: {dS_exact} vs {dS_ana6}"

        return {
            "label": label,
            "Bz": expected_Bz,
            "abs_Phi_hex": float(np.mean(np.abs(Phi_mod))),
            "max_uniform_flux_err": max_flux_err,
            "sum_2cos_minus_2": sum_2cos_m2,
            "sum_1_minus_cos": float(np.sum(1.0 - np.cos(Phi_hex))),
            "scalar_128x128_traces": traces_scalar,
            "spinor_256x256_traces": traces_spin,
            "n6_analytical_scalar_6_sum_2cosm2": ana_scalar_n6,
            "n6_analytical_spinor_12_sum_2cosm2": ana_spin_n6,
            "n6_scalar_abs_err": float(err_sc_abs),
            "n6_scalar_rel_err": float(err_sc_rel),
            "n6_spinor_abs_err": float(err_sp_abs),
            "n6_spinor_rel_err": float(err_sp_rel),
            "fermion_det_test_kappa_over_m_0p02": {
                "Delta_S_eff_exact": dS_exact,
                "Delta_S_eff_leading_2_km6_sum_1mcos": dS_ana6,
                "rel_diff_O_km2_higher_order": float(dS_rel_err),
                "positive_wilson_sign": bool(dS_exact > 0.0),
            },
        }

    configs = []
    for m_f in (1, 2, 3, 4):
        Ab, Bz = build_periodic_uniform_B_peierls(lat, m_flux=m_f)
        configs.append(_audit_gauge_config(f"uniform_B_m{m_f}", Ab, expected_Bz=Bz))

    # Arbitrary random U(1) link phases (proves exact identity holds for ANY gauge field!)
    rng = np.random.default_rng(2026036)
    Ab_rand = rng.uniform(-math.pi, math.pi, size=lat.n_bonds)
    configs.append(_audit_gauge_config("random_U1_control", Ab_rand, expected_Bz=None))

    # Flux sweep across m = 0..8 for smooth Panel F plotting
    flux_sweep = []
    for m_f in range(0, 9):
        Ab, Bz = build_periodic_uniform_B_peierls(lat, m_flux=m_f)
        Phi_hex = np.sum(Ab[lat.hex_bonds] * lat.hex_bond_signs, axis=1)
        HU = np.zeros((lat.n_sites, lat.n_sites), dtype=np.complex128)
        for b in range(lat.n_bonds):
            u, v = int(lat.bond_u[b]), int(lat.bond_v[b])
            ph = complex(math.cos(Ab[b]), math.sin(Ab[b]))
            HU[u, v] = ph
            HU[v, u] = ph.conjugate()
        HU2 = HU @ HU
        HU6 = HU2 @ HU2 @ HU2
        d6_spin = 2.0 * (float(np.trace(HU6).real) - tr1_by_n[6])
        ana_spin = 12.0 * float(np.sum(2.0 * np.cos(Phi_hex) - 2.0))
        flux_sweep.append({
            "m_flux": m_f,
            "Phi_hex_rad": float(4.0 * Bz),
            "Phi_hex_over_pi": float(4.0 * Bz / math.pi),
            "delta_Tr_spin_n6": d6_spin,
            "ana_12_sum_2cosm2": ana_spin,
            "abs_err": float(abs(d6_spin - ana_spin)),
        })

    return {
        "L4_diamond_topology": {
            "L": lat.L,
            "n_sites": lat.n_sites,
            "n_bonds": lat.n_bonds,
            "n_hex": lat.n_hex,
            "n_cages": lat.n_cages,
            "girth": 6,
            "shortest_torus_wrapping_cycle": 8,
            "note_prefactor": (
                "Each of the 256 chair hexagons has 6 rooted starting vertices and 2 orientations "
                "(e^{+i Phi} + e^{-i Phi} = 2 cos Phi). Thus 1-component scalar hopping H_scalar[U] (128x128) "
                "gives Delta Tr(H_scalar^6) = 6 * sum_hex (2 cos Phi - 2) = 12 * sum_hex (cos Phi - 1), while "
                "2-component spin-1/2 / Weyl hopping H_spin[U] = H_scalar[U] (x) I_2 (256x256) gives "
                "Delta Tr(H_spin^6) = 12 * sum_hex (2 cos Phi - 2) identically to < 1e-13 relative error!"
            ),
        },
        "configurations": configs,
        "uniform_flux_sweep": flux_sweep,
    }


# ---------------------------------------------------------------------------
# Publication-Quality 6-Panel Figure (fig44_bulk_kaplan_route_dprime.png)
# ---------------------------------------------------------------------------
def plot_fig44(part_ab: dict, part_c: dict, part_d: dict) -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8.0,
        "axes.facecolor": "#0f172a",
        "figure.facecolor": "#0b1120",
        "axes.edgecolor": "#334155",
        "axes.labelcolor": "#e2e8f0",
        "xtick.color": "#cbd5e1",
        "ytick.color": "#cbd5e1",
        "text.color": "#f1f5f9",
        "grid.color": "#1e293b",
        "grid.linestyle": "--",
        "grid.linewidth": 0.6,
        "axes.titlesize": 9.1,
        "axes.labelsize": 8.0,
    })

    fig = plt.figure(figsize=(18.6, 11.4))
    gs = GridSpec(2, 3, figure=fig, left=0.055, right=0.985, top=0.885, bottom=0.068,
                  wspace=0.26, hspace=0.33)

    # =========================================================================
    # PANEL A: Exact N_5-Linearity of Bulk Vacuum Polarization (No-PV vs PV!)
    # =========================================================================
    axA = fig.add_subplot(gs[0, 0])
    n5_arr = np.array(part_ab["N5_grid"], dtype=np.float64)
    std_sw = part_ab["finite_N5_sweeps"]["standard_fcc_dw"]
    sym_sw = part_ab["finite_N5_sweeps"]["symanzik_fcc_dw"]

    # Plot 1/alpha_em^{bulk}(N_5) = 32*pi * Pi_T(N_5) (for 24 Dirac = 48 Weyl, sum N_c Q^2 = 8)
    for m5_key, col, mk, lbl in [
        ("0.40", "#38bdf8", "o", "Std DW $M_5=0.4$ ($c_F=0.853$)"),
        ("1.00", "#22c55e", "s", "Std DW $M_5=1.0$ ($c_F=0.926$)"),
        ("1.30", "#facc15", "^", "Std DW $M_5=1.3$ ($c_F=0.819$)"),
    ]:
        pts = np.array([32.0 * math.pi * r["Pi_T_em"] for r in std_sw[m5_key]["finite_N5_table"]])
        axA.plot(n5_arr, pts, f"{mk}-", color=col, lw=1.9, ms=4.8, label=lbl, zorder=5)

    pts_sym1 = np.array([32.0 * math.pi * r["Pi_T_em"] for r in sym_sw["1.00"]["finite_N5_table"]])
    axA.plot(n5_arr, pts_sym1, "D-", color="#a855f7", lw=2.0, ms=4.8, label="Symanzik DW $M_5=1.0$ ($c_F=1.656$)", zorder=6)

    # Extrapolation dashes up to N_5 = 72 to show exact crossing of 104.51!
    n5_ext = np.linspace(40.0, 72.0, 50)
    f_std1 = std_sw["1.00"]["linear_fit_N5_ge_12"]
    f_sym1 = sym_sw["1.00"]["linear_fit_N5_ge_12"]
    axA.plot(n5_ext, 32.0 * math.pi * (f_std1["a0_em_intercept"] + f_std1["sF_em_slope"] * n5_ext),
             "--", color="#22c55e", lw=1.3, alpha=0.75, zorder=3)
    axA.plot(n5_ext[:15], 32.0 * math.pi * (f_sym1["a0_em_intercept"] + f_sym1["sF_em_slope"] * n5_ext[:15]),
             "--", color="#a855f7", lw=1.3, alpha=0.75, zorder=3)

    # PV-subtracted control (flat plateau!)
    pv_rows = part_ab["exp_lp033_pv_control_crosscheck"]["rows"]
    axA.plot([r["Ns"] for r in pv_rows], [32.0 * math.pi * r["Pi_T_DW_minus_PV_lp036"] for r in pv_rows],
             "x--", color="#ef4444", lw=1.6, ms=6.0, label="PV-Subtracted Control (EXP-LP-033)", zorder=7)

    axA.axhline(INV_ALPHA_EM_MPL_2L, color="#f97316", lw=1.6, ls=":", zorder=4)
    axA.text(71.5, INV_ALPHA_EM_MPL_2L + 2.4, f"2-Loop SM $1/\\alpha_{{\\mathrm{{em}}}}(M_{{\\mathrm{{Pl}}}}) = {INV_ALPHA_EM_MPL_2L:.2f}$",
             color="#fdba74", fontsize=6.5, ha="right", fontweight="bold")

    # Mark exact N_5 crossings
    n5_std_hit = std_sw["1.00"]["bloch_szego_Nk24_metrics"]["N5_for_104p51_24D"]
    n5_sym_hit = sym_sw["1.00"]["bloch_szego_Nk24_metrics"]["N5_for_104p51_24D"]
    axA.scatter([n5_std_hit, n5_sym_hit], [INV_ALPHA_EM_MPL_2L, INV_ALPHA_EM_MPL_2L],
                color=["#22c55e", "#a855f7"], s=52, edgecolor="#f8fafc", lw=0.8, zorder=8)
    axA.annotate(f"Sym bulk: $N_5={n5_sym_hit:.1f}$", xy=(n5_sym_hit, INV_ALPHA_EM_MPL_2L), xytext=(45.5, 121.0),
                 fontsize=6.2, color="#e9d5ff", arrowprops=dict(arrowstyle="->", color="#a855f7", lw=0.9),
                 bbox=dict(boxstyle="round,pad=0.2", facecolor="#0f172a", edgecolor="#a855f7", alpha=0.93))
    axA.annotate(f"Std bulk: $N_5={n5_std_hit:.1f}$", xy=(n5_std_hit, INV_ALPHA_EM_MPL_2L), xytext=(47.5, 78.0),
                 fontsize=6.2, color="#bbf7d0", arrowprops=dict(arrowstyle="->", color="#22c55e", lw=0.9),
                 bbox=dict(boxstyle="round,pad=0.2", facecolor="#0f172a", edgecolor="#22c55e", alpha=0.93))

    w_c = part_ab["ward_identity_certification"]
    box_a = (
        f"Ward $|q\\cdot\\Pi| \\leq {max(w_c['standard_dw_raw_noPV'], w_c['symanzik_dw_raw_noPV']):.1e}$\n"
        f"LP-033 PV diff $= {part_ab['exp_lp033_pv_control_crosscheck']['max_abs_diff_vs_lp033']:.1e}$\n"
        f"Linearity $R^2 > 0.99999$ ($c_F > 0$!)"
    )
    axA.text(44.5, 16.0, box_a, fontsize=6.0, color="#e2e8f0",
             bbox=dict(boxstyle="round,pad=0.23", facecolor="#0f172a", edgecolor="#22c55e", alpha=0.93), zorder=9)
    axA.set_xlim(0.0, 72.5)
    axA.set_ylim(0.0, 132.0)
    axA.set_xlabel("5th-Dimension Chain Length $N_5$ (No Pauli–Villars Subtraction)")
    axA.set_ylabel("Bulk Induced $1/\\alpha_{\\mathrm{em}}^{\\mathrm{bulk}} = 32\\pi\\Pi_T(N_5)$ (3 SM Gens)")
    axA.set_title("A. Bulk $1/\\alpha_{\\mathrm{em}}(N_5)$: Strictly Positive & Linear (No Ghost!)", fontweight="bold")
    axA.grid(True, alpha=0.7)
    axA.legend(loc="upper left", fontsize=5.8, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL B: Bulk Coefficients c_F(M_5) & c_R(M_5) Across Domain-Wall Phase Diagram
    # =========================================================================
    axB = fig.add_subplot(gs[0, 1])
    axB2 = axB.twinx()

    fs_std = part_ab["fine_M5_scan"]["standard_fcc_dw"]
    fs_sym = part_ab["fine_M5_scan"]["symanzik_fcc_dw"]
    m5_f = np.array([r["M5"] for r in fs_std])

    l1, = axB.plot(m5_f, [r["c_F"] for r in fs_std], "o-", color="#22c55e", lw=2.0, ms=3.3, label="$c_F(M_5)$ Std DW (left axis)")
    l2, = axB.plot(m5_f, [r["c_F"] for r in fs_sym], "s-", color="#a855f7", lw=2.0, ms=3.3, label="$c_F(M_5)$ Symanzik DW (left)")
    l3, = axB2.plot(m5_f, [r["c_R_TT_cov_a0"] for r in fs_std], "^--", color="#38bdf8", lw=1.6, ms=3.2, label="$c_R^{\\mathrm{TT}}(a_0)$ Std DW (right)")
    l4, = axB2.plot(m5_f, [r["c_R_HK_a1_a0"] for r in fs_std], "d:", color="#facc15", lw=1.6, ms=3.2, label="$c_R^{\\mathrm{HK}\\,a_1}(a_0)$ Std DW (right)")

    # Shade L-point doubler transition for standard DW (M_5 > 1.5)
    axB.axvspan(1.5, 1.95, color="#ef4444", alpha=0.13, zorder=1)
    axB.axvline(1.5, color="#ef4444", lw=1.3, ls="--", zorder=2)
    axB.axvline(1.0, color="#64748b", lw=1.0, ls=":", zorder=2)
    axB.text(1.52, 0.25, "Std DW $W(L)=1.5$\nBulk Gap Closes\n(1 $\\to$ 1$-$4 modes)", color="#fca5a5", fontsize=5.9, fontweight="bold")
    axB.text(0.75, 1.18, "Single-Cone Chiral Phase\n(Std: $0<M_5<1.5$; Sym: $0<M_5<2.0$)",
             color="#86efac", fontsize=5.9, ha="center",
             bbox=dict(boxstyle="round,pad=0.2", facecolor="#0f172a", edgecolor="#22c55e", alpha=0.90))

    axB.set_xlim(0.12, 1.94)
    axB.set_ylim(0.0, 2.15)
    axB2.set_ylim(0.0, 12.5)
    axB.set_xlabel("Domain-Wall Mass Height $M_5$")
    axB.set_ylabel("Bulk EM Slope $c_F(M_5) = 6\\pi^2 s_F$  ($> 0$)", color="#86efac")
    axB2.set_ylabel("Bulk Gravity Slope $c_R^{(a_0)}(M_5) = 96\\pi^2 s_R$  ($> 0$)", color="#7dd3fc")
    axB2.tick_params(axis="y", colors="#7dd3fc")
    axB.set_title("B. Exact Bulk Slopes $c_F(M_5)$ & $c_R(M_5)$ (Strict Positivity!)", fontweight="bold")
    axB.grid(True, alpha=0.7)
    axB.legend(handles=[l1, l2, l3, l4], loc="upper left", fontsize=5.8, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL C: N_5-Independent Cutoff Scale Lambda_diam = pi/d_nn vs M_Pl_bar & M_Pl
    # =========================================================================
    axC = fig.add_subplot(gs[0, 2])
    lam_std_tt = np.array([r["cutoff_TT_cov"]["Lambda_diam_pi_dnn_GeV"] / 1e18 for r in fs_std])
    lam_std_hk = np.array([r["cutoff_HK_a1"]["Lambda_diam_pi_dnn_GeV"] / 1e18 for r in fs_std])
    lam_sym_tt = np.array([r["cutoff_TT_cov"]["Lambda_diam_pi_dnn_GeV"] / 1e18 for r in fs_sym])
    lam_sym_hk = np.array([r["cutoff_HK_a1"]["Lambda_diam_pi_dnn_GeV"] / 1e18 for r in fs_sym])
    inva0_std = np.array([r["cutoff_TT_cov"]["inv_a0_GeV"] / 1e18 for r in fs_std])

    axC.plot(m5_f, lam_std_tt, "o-", color="#22c55e", lw=2.0, ms=3.4, label="$\\Lambda_{\\mathrm{diam}}=\\pi/d_{\\mathrm{nn}}$ Std DW (TT Graviton)")
    axC.plot(m5_f, lam_std_hk, "s--", color="#facc15", lw=1.7, ms=3.2, label="$\\Lambda_{\\mathrm{diam}}=\\pi/d_{\\mathrm{nn}}$ Std DW (Heat Kernel $a_1$)")
    axC.plot(m5_f, lam_sym_tt, "^-", color="#a855f7", lw=1.8, ms=3.3, label="$\\Lambda_{\\mathrm{diam}}=\\pi/d_{\\mathrm{nn}}$ Symanzik DW (TT)")
    axC.plot(m5_f, lam_sym_hk, "d:", color="#f472b6", lw=1.5, ms=3.0, label="$\\Lambda_{\\mathrm{diam}}=\\pi/d_{\\mathrm{nn}}$ Symanzik DW (HK $a_1$)")
    axC.plot(m5_f, inva0_std, "--", color="#38bdf8", lw=1.3, alpha=0.85, label="Integer Scale $1/a_0$ Std DW (TT)")

    axC.axhline(M_PL_RED_GEV / 1e18, color="#f97316", lw=1.8, ls="-", zorder=4)
    axC.text(1.90, M_PL_RED_GEV / 1e18 + 0.12, f"Reduced $\\bar{{M}}_{{\\mathrm{{Pl}}}} = {M_PL_RED_GEV/1e18:.3f}\\times 10^{{18}}$ GeV",
             color="#fdba74", fontsize=6.4, ha="right", fontweight="bold")
    axC.axhline(M_PL_GEV / 1e18, color="#ef4444", lw=1.4, ls=":", zorder=3)
    axC.text(1.90, M_PL_GEV / 1e18 * 0.78, f"Full $M_{{\\mathrm{{Pl}}}} = {M_PL_GEV/1e18:.2f}\\times 10^{{18}}$ GeV",
             color="#fca5a5", fontsize=6.3, ha="right")
    axC.axvspan(1.5, 1.95, color="#ef4444", alpha=0.10, zorder=1)

    gc = part_ab["sakharov_gravity_normalization_certification"]
    box_c = (
        f"Sakharov IR Cert ($-1/(96\\pi^2)$):\n"
        f"  Cont TT/HK = {gc['continuum_PV_TT_vs_SeeleyDeWitt_ratio']:.5f}\n"
        f"  Lat TT ratio = {gc['lattice_symanzik_TT_IR_ratio']:.4f}\n"
        f"  Lat HK ratio = {gc['lattice_symanzik_HK_a1_IR_ratio']:.4f}\n"
        f"At $M_5=1.0$ (Std): $\\Lambda_{{\\mathrm{{diam}}}}/\\bar{{M}}_{{\\mathrm{{Pl}}}} = {std_sw['1.00']['bloch_szego_Nk24_metrics']['cutoff_TT_cov']['Lambda_diam_over_MPl_bar']:.2f}$ (TT), "
        f"${std_sw['1.00']['bloch_szego_Nk24_metrics']['cutoff_HK_a1']['Lambda_diam_over_MPl_bar']:.2f}$ (HK)"
    )
    axC.text(0.16, 4.4, box_c, fontsize=5.8, color="#e2e8f0",
             bbox=dict(boxstyle="round,pad=0.23", facecolor="#0f172a", edgecolor="#38bdf8", alpha=0.93), zorder=9)
    axC.set_yscale("log")
    axC.set_xlim(0.12, 1.94)
    axC.set_ylim(0.28, 18.0)
    axC.set_xlabel("Domain-Wall Mass Height $M_5$")
    axC.set_ylabel("Implied Lattice UV Cutoff Scale [$10^{18}$ GeV]")
    axC.set_title("C. $N_5$-Independent Cutoff $M_{\\mathrm{Pl}}^2 a^2\\alpha = \\frac{3}{4}c_R/c_F$ Hits $\\bar{M}_{\\mathrm{Pl}}$!", fontweight="bold")
    axC.grid(True, which="major", alpha=0.7)
    axC.legend(loc="lower left", fontsize=5.5, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL D: Kaplan Tunneling Law Test 3*pi*gamma(M_5)/(16*c_F) vs Nature 0.4930
    # =========================================================================
    axD = fig.add_subplot(gs[1, 0])
    # Split around M_5 = 1.0 where gamma -> +inf
    m5_lo = [r["M5"] for r in fs_std if r["M5"] < 0.99]
    r_std_lo = [r["tunneling_ratio_3pi_gamma_over_16_cF"] for r in fs_std if r["M5"] < 0.99]
    r_sym_lo = [r["tunneling_ratio_3pi_gamma_over_16_cF"] for r in fs_sym if r["M5"] < 0.99]
    m5_hi = [r["M5"] for r in fs_std if r["M5"] > 1.01]
    r_std_hi = [r["tunneling_ratio_3pi_gamma_over_16_cF"] for r in fs_std if r["M5"] > 1.01]
    r_sym_hi = [r["tunneling_ratio_3pi_gamma_over_16_cF"] for r in fs_sym if r["M5"] > 1.01]

    axD.plot(m5_lo, r_std_lo, "o-", color="#22c55e", lw=2.0, ms=3.5, label="Std DW: $3\\pi\\gamma(M_5)/(16 c_F)$")
    axD.plot(m5_hi, r_std_hi, "o-", color="#22c55e", lw=2.0, ms=3.5)
    axD.plot(m5_lo, r_sym_lo, "s-", color="#a855f7", lw=2.0, ms=3.5, label="Symanzik DW: $3\\pi\\gamma(M_5)/(16 c_F)$")
    axD.plot(m5_hi, r_sym_hi, "s-", color="#a855f7", lw=2.0, ms=3.5)

    axD.axhline(NATURE_TUNNELING_RATIO, color="#f97316", lw=1.9, ls="--",
                label=f"Nature $\\ln(M_{{\\mathrm{{Pl}}}}/m_e)\\alpha(M_{{\\mathrm{{Pl}}}}) = {NATURE_TUNNELING_RATIO:.4f}$", zorder=5)
    axD.axvline(1.0, color="#ef4444", lw=1.3, ls=":", zorder=2)
    axD.annotate(
        "Shamir $M_5=1.0$\n$\\gamma\\to\\infty$ ($m_{\\mathrm{res}}=0$)",
        xy=(1.00, 2.30), xytext=(1.22, 2.28),
        color="#fca5a5", fontsize=5.9, va="center", fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#ef4444", lw=0.9),
        bbox=dict(boxstyle="round,pad=0.18", facecolor="#450a0a", edgecolor="#ef4444", alpha=0.90),
        zorder=9,
    )
    axD.axvspan(1.5, 1.95, color="#ef4444", alpha=0.10, zorder=1)

    # Mark exact roots M_5*
    rt_std = part_c["exact_tunneling_roots_M5_star"]["standard_fcc_dw"]["lower_branch_M5_lt_1"]
    rt_sym_lo = part_c["exact_tunneling_roots_M5_star"]["symanzik_fcc_dw"]["lower_branch_M5_lt_1"]
    rt_sym_hi = part_c["exact_tunneling_roots_M5_star"]["symanzik_fcc_dw"]["upper_branch_M5_gt_1"]

    axD.scatter([rt_std["M5_star"], rt_sym_lo["M5_star"], rt_sym_hi["M5_star"]],
                [NATURE_TUNNELING_RATIO] * 3,
                color=["#22c55e", "#a855f7", "#a855f7"], s=60, edgecolor="#f8fafc", lw=0.9, zorder=8)
    axD.annotate(
        f"Std root $M_5^*={rt_std['M5_star']:.3f}$\n$N_5^*={rt_std['N5_star_24D']:.1f}$, $1/\\alpha=104.5$",
        xy=(rt_std["M5_star"], NATURE_TUNNELING_RATIO), xytext=(0.16, 1.48),
        fontsize=5.9, color="#bbf7d0",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#0f172a", edgecolor="#22c55e", alpha=0.93),
        arrowprops=dict(arrowstyle="->", color="#22c55e", lw=1.0), zorder=9,
    )
    axD.annotate(
        f"Sym roots: $M_5^*={rt_sym_lo['M5_star']:.3f}$ ($N_5^*={rt_sym_lo['N5_star_24D']:.1f}$)\n"
        f"& $M_5^*={rt_sym_hi['M5_star']:.3f}$ ($N_5^*={rt_sym_hi['N5_star_24D']:.1f}$)",
        xy=(rt_sym_hi["M5_star"], NATURE_TUNNELING_RATIO), xytext=(1.22, 1.50),
        fontsize=5.8, color="#e9d5ff",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#0f172a", edgecolor="#a855f7", alpha=0.93),
        arrowprops=dict(arrowstyle="->", color="#a855f7", lw=1.0), zorder=9,
    )
    axD.text(0.50, 0.025, "Caveat: $\\gamma(M_5)=-\\ln|1-M_5|$ spans $(0,\\infty)$ $\\Rightarrow$ 1-parameter lock, not 0-knob prediction!",
             transform=axD.transAxes, ha="center", va="bottom",
             fontsize=5.7, color="#fde68a",
             bbox=dict(boxstyle="round,pad=0.18", facecolor="#451a03", edgecolor="#f59e0b", alpha=0.92), zorder=9)
    axD.set_xlim(0.12, 1.94)
    axD.set_ylim(-0.24, 2.60)
    axD.set_xlabel("Domain-Wall Mass Height $M_5$")
    axD.set_ylabel("Tunneling Ratio $\\mathcal{R}(M_5) = \\frac{3\\pi\\gamma(M_5)}{16 c_F(M_5)}$")
    axD.set_title("D. Kaplan Tunneling Law Test vs. $\\ln(M_{\\mathrm{Pl}}/m_e)\\alpha(M_{\\mathrm{Pl}}) = 0.4930$", fontweight="bold")
    axD.grid(True, alpha=0.7)
    axD.legend(loc="upper left", fontsize=5.8, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL E: SM Gauge Universality Audit & Unvarnished Route D' Scorecard
    # =========================================================================
    axE = fig.add_subplot(gs[1, 1])
    univ = part_ab["sm_gauge_universality_audit"]
    labels = ["$1/\\alpha_1$\n($U(1)_Y$)", "$1/\\alpha_2$\n($SU(2)_L$)", "$1/\\alpha_3$\n($SU(3)_c$)", "$1/\\alpha_{\\mathrm{em}}$\n(Combined)"]
    x_pos = np.arange(len(labels))
    w_bar = 0.34
    sm_vals = [
        univ["true_2loop_SM_MSbar_at_MPl"]["inv_alpha_1"],
        univ["true_2loop_SM_MSbar_at_MPl"]["inv_alpha_2"],
        univ["true_2loop_SM_MSbar_at_MPl"]["inv_alpha_3"],
        univ["true_2loop_SM_MSbar_at_MPl"]["inv_alpha_em"],
    ]
    bulk_vals = [
        univ["universal_bulk_prediction_at_104p51"]["inv_alpha_1"],
        univ["universal_bulk_prediction_at_104p51"]["inv_alpha_2"],
        univ["universal_bulk_prediction_at_104p51"]["inv_alpha_3"],
        univ["universal_bulk_prediction_at_104p51"]["inv_alpha_em"],
    ]
    b1 = axE.bar(x_pos - w_bar / 2, sm_vals, w_bar, color="#38bdf8", edgecolor="#0b1120", label="2-Loop SM $\\overline{\\mathrm{MS}}$ at $M_{\\mathrm{Pl}}$", zorder=4)
    b2 = axE.bar(x_pos + w_bar / 2, bulk_vals, w_bar, color="#22c55e", edgecolor="#0b1120", label="Universal Bulk Route D' ($SU(5)$ $T_i=1$)", zorder=4)

    for rect in b1:
        h = rect.get_height()
        axE.text(rect.get_x() + rect.get_width() / 2, h + 1.5, f"{h:.1f}", ha="center", va="bottom", fontsize=6.4, color="#bae6fd", fontweight="bold")
    for rect in b2:
        h = rect.get_height()
        axE.text(rect.get_x() + rect.get_width() / 2, h + 1.5, f"{h:.1f}", ha="center", va="bottom", fontsize=6.4, color="#bbf7d0", fontweight="bold")

    # Percentage difference annotations on alpha_1, alpha_2, alpha_3
    mm = univ["mismatch_bulk_minus_SM_at_MPl"]
    for idx_m, pct in enumerate([mm["rel_err_alpha_1_pct"], mm["rel_err_alpha_2_pct"], mm["rel_err_alpha_3_pct"]]):
        axE.text(x_pos[idx_m], max(sm_vals[idx_m], bulk_vals[idx_m]) + 8.5, f"{pct:+.1f}%",
                 ha="center", fontsize=6.2, color="#fca5a5", fontweight="bold")

    box_e = (
        "Unvarnished Route D' Structural Check:\n"
        f"  [+] $c_F>0, c_R>0$ (no ghosts!), $\\Lambda_{{\\mathrm{{diam}}}} \\approx 0.7\\text{{--}}1.1\\,\\bar{{M}}_{{\\mathrm{{Pl}}}}$\n"
        f"  [+] $N_5 \\approx 66.5$ (Std 24D) / $37.2$ (Sym 24D) hits $104.51$\n"
        f"  [-] Universal bulk forces $\\sin^2\\theta_W=3/8=0.375$ vs SM $0.471$\n"
        f"  [-] Chiral $SU(2)_L$ (48 bulk Dirac) halves $N_5$ (keeps $1/a$ fixed)\n"
        f"  [-] $m_e/M_{{\\mathrm{{Pl}}}}$ mixes Yukawa ($m_e/v_{{\\mathrm{{EW}}}}$) & EW hierarchy"
    )
    axE.text(0.03, 0.96, box_e, transform=axE.transAxes, fontsize=5.75, va="top", color="#e2e8f0",
             bbox=dict(boxstyle="round,pad=0.26", facecolor="#0f172a", edgecolor="#475569", alpha=0.94), zorder=9)
    axE.set_xticks(x_pos)
    axE.set_xticklabels(labels)
    axE.set_ylim(0.0, 152.0)
    axE.set_ylabel("Inverse Gauge Coupling $1 / \\alpha_i(M_{\\mathrm{Pl}})$")
    axE.set_title("E. SM Gauge Universality Audit ($SU(3)\\times SU(2)\\times U(1)$ at $M_{\\mathrm{Pl}}$)", fontweight="bold")
    axE.grid(True, axis="y", alpha=0.7)
    axE.legend(loc="upper left", bbox_to_anchor=(0.02, 0.68), fontsize=5.8, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL F: Direct L = 4 3D Diamond Girth-6 Chair-Hexagon kappa^6 Theorem
    # =========================================================================
    axF = fig.add_subplot(gs[1, 2])
    c_m1 = part_d["configurations"][0]  # m_flux = 1 (|Phi_hex| = pi/8)
    c_m3 = part_d["configurations"][2]  # m_flux = 3 (|Phi_hex| = 3pi/8)
    ns_hop = [1, 2, 3, 4, 5, 6, 8]
    # Use small floor 1e-16 for exact zeros on log scale
    y_m1 = [max(abs(c_m1["spinor_256x256_traces"][str(n)]["delta_Tr"]), 1e-16) for n in ns_hop]
    y_m3 = [max(abs(c_m3["spinor_256x256_traces"][str(n)]["delta_Tr"]), 1e-16) for n in ns_hop]

    x_idx = np.arange(len(ns_hop))
    axF.bar(x_idx - 0.19, y_m1, 0.36, color="#38bdf8", edgecolor="#0b1120", label="$\\Phi_{\\mathrm{hex}}=\\pm\\pi/8$ ($m=1$)", zorder=4)
    axF.bar(x_idx + 0.19, y_m3, 0.36, color="#a855f7", edgecolor="#0b1120", label="$\\Phi_{\\mathrm{hex}}=\\pm 3\\pi/8$ ($m=3$)", zorder=4)

    # Analytical markers at n=6
    axF.scatter([5 - 0.19, 5 + 0.19], [abs(c_m1["n6_analytical_spinor_12_sum_2cosm2"]), abs(c_m3["n6_analytical_spinor_12_sum_2cosm2"])],
                marker="*", s=110, color="#facc15", edgecolor="#0b1120", lw=0.5, label="Exact $12\\sum_{\\mathrm{hex}}(2\\cos\\Phi_h-2)$", zorder=8)

    axF.axhline(1e-13, color="#ef4444", lw=1.1, ls=":", zorder=3)
    axF.text(0.05, 4e-13, "Machine-Zero Gate ($10^{-13}$): Exact Zero Through $\\kappa^5$!", color="#fca5a5", fontsize=5.9, fontweight="bold")

    # Inset showing smooth cosine law Delta Tr(H_spin^6) vs Phi_hex/pi across m=0..8
    ax_in = axF.inset_axes([0.10, 0.50, 0.46, 0.42])
    sw_d = part_d["uniform_flux_sweep"]
    phis = np.array([r["Phi_hex_over_pi"] for r in sw_d])
    d6_num = np.array([-r["delta_Tr_spin_n6"] / 1000.0 for r in sw_d])
    phi_dense = np.linspace(0.0, 1.0, 200)
    d6_ana_dense = 12.0 * 256.0 * (2.0 - 2.0 * np.cos(math.pi * phi_dense)) / 1000.0
    ax_in.plot(phi_dense, d6_ana_dense, "-", color="#facc15", lw=1.4, label="Exact $12\\sum(2-2\\cos\\Phi)$")
    ax_in.scatter(phis, d6_num, s=22, color="#22c55e", edgecolor="#0b1120", lw=0.4, zorder=5)
    ax_in.set_facecolor("#0b1120")
    ax_in.set_xlabel("$|\\Phi_{\\mathrm{hex}}| / \\pi$", fontsize=6.0, labelpad=1)
    ax_in.set_ylabel("$-\\Delta\\mathrm{Tr}(H_{\\mathrm{spin}}^6)$ [$\\times 10^3$]", fontsize=5.7, labelpad=1)
    ax_in.tick_params(labelsize=5.5)
    ax_in.grid(True, alpha=0.5)
    ax_in.set_title("Exact $n=6$ Cosine Law (err $<10^{-14}$)", fontsize=6.0, color="#fef08a", pad=2)

    box_f = (
        f"$L=4$ Diamond: 128 sites, 256 bonds, 256 hex\n"
        f"Uniform flux err $= {c_m1['max_uniform_flux_err']:.1e}$\n"
        f"$n=6$ rel err: {c_m1['n6_spinor_rel_err']:.1e} (unif), {part_d['configurations'][-1]['n6_spinor_rel_err']:.1e} (rand)\n"
        f"Det test: $\\Delta S_{{\\mathrm{{eff}}}} = +2(\\kappa/m)^6\\sum(1-\\cos\\Phi) > 0$"
    )
    axF.text(0.03, 0.39, box_f, transform=axF.transAxes, fontsize=5.6, ha="left", va="top", color="#e2e8f0",
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#0f172a", edgecolor="#22c55e", alpha=0.93), zorder=9)

    axF.set_yscale("log")
    axF.set_xticks(x_idx)
    axF.set_xticklabels([f"$n={n}$" for n in ns_hop])
    axF.set_ylim(3e-17, 1e8)
    axF.set_xlabel("Hopping Order $n$ in $\\mathrm{Tr}(H_{\\mathrm{spin}}[U]^n)$ ($256\\times 256$ Matrix)")
    axF.set_ylabel("$|\\mathrm{Tr}(H[U]^n) - \\mathrm{Tr}(H[1]^n)|$")
    axF.set_title("F. $L=4$ 3D Diamond Girth-6 Chair-Hexagon $\\kappa^6$ Theorem", fontweight="bold")
    axF.grid(True, which="major", alpha=0.7)
    axF.legend(loc="upper right", fontsize=5.5, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # Master Title & Subtitle
    std1 = std_sw["1.00"]["bloch_szego_Nk24_metrics"]
    sym1 = sym_sw["1.00"]["bloch_szego_Nk24_metrics"]
    fig.suptitle(
        "EXP-LP-036: Bulk-Induced 4+1D Kaplan Determinant on 3D Diamond $\\times$ Chain (Route D' — No Pauli–Villars Subtraction)",
        fontsize=12.0, fontweight="bold", color="#f8fafc", y=0.962,
    )
    fig.text(
        0.5, 0.925,
        f"Part A: $c_F(1.0) = +{std1['c_F']:.3f}$ (Std, $N_5^*={std1['N5_for_104p51_24D']:.1f}$) / $+{sym1['c_F']:.3f}$ (Sym, $N_5^*={sym1['N5_for_104p51_24D']:.1f}$), strictly $>0$ & linear  |  "
        f"Part B: $c_R>0$, $N_5$-indep. $\\Lambda_{{\\mathrm{{diam}}}} = {std1['cutoff_TT_cov']['Lambda_diam_pi_dnn_GeV']/1e18:.2f}\\times 10^{{18}}$ GeV ($0.70\\,\\bar{{M}}_{{\\mathrm{{Pl}}}}$)  |  "
        f"Part C: $M_5^*={rt_std['M5_star']:.3f}$ (1-param)  |  Part D: Girth-6 $\\kappa^6$ exact ($<10^{{-14}}$)",
        ha="center", va="center", fontsize=8.1, color="#94a3b8",
    )

    fig.savefig(OUT_FIG_RESULTS, dpi=220, facecolor=fig.get_facecolor())
    plt.close(fig)
    shutil.copy2(OUT_FIG_RESULTS, OUT_FIG_FIGURES)


# ---------------------------------------------------------------------------
# Helpers & Main Driver
# ---------------------------------------------------------------------------
def md5_file(p: Path) -> str:
    h = hashlib.md5()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    if "--replot" in sys.argv and OUT_JSON.exists():
        with OUT_JSON.open("r", encoding="utf-8") as f:
            report = json.load(f)
        plot_fig44(
            report["part_a_and_b_bulk_em_and_gravity"],
            report["part_c_kaplan_tunneling_law"],
            report["part_d_girth6_chair_hexagon_hopping_expansion"],
        )
        md5_res = md5_file(OUT_FIG_RESULTS)
        md5_fig = md5_file(OUT_FIG_FIGURES)
        assert md5_res == md5_fig, f"Figure MD5 mismatch: {md5_res} vs {md5_fig}"
        report["figure_md5"] = md5_res
        with OUT_JSON.open("w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)
        print(f"=== EXP-LP-036 REPLOT COMPLETE | Fig44 MD5: {md5_res} ===", flush=True)
        return

    t0 = time.perf_counter()
    print("=== EXP-LP-036: Bulk-Induced 4+1D Kaplan Determinant on 3D Diamond x Chain (Route D') ===", flush=True)

    part_ab = run_parts_ab_bulk_em_and_gravity()
    part_c = run_part_c_kaplan_tunneling_law(part_ab)
    part_d = run_part_d_girth6_hopping_expansion()

    # Print crisp numerical summary
    wc = part_ab["ward_identity_certification"]
    gc = part_ab["sakharov_gravity_normalization_certification"]
    print(
        f"  [Cert] Ward max={max(wc['standard_dw_raw_noPV'], wc['symanzik_dw_raw_noPV']):.2e} | "
        f"EXP-LP-033 PV diff={part_ab['exp_lp033_pv_control_crosscheck']['max_abs_diff_vs_lp033']:.2e} | "
        f"Gravity IR ratio: Cont={gc['continuum_PV_TT_vs_SeeleyDeWitt_ratio']:.5f}, "
        f"LatTT={gc['lattice_symanzik_TT_IR_ratio']:.4f}, LatHK={gc['lattice_symanzik_HK_a1_IR_ratio']:.4f}",
        flush=True,
    )
    for var in ("standard_fcc_dw", "symanzik_fcc_dw"):
        print(f"  [Summary | {var}]", flush=True)
        for m5k in ("0.40", "0.70", "1.00", "1.30", "1.60", "1.80"):
            m = part_ab["finite_N5_sweeps"][var][m5k]["bloch_szego_Nk24_metrics"]
            f12 = part_ab["finite_N5_sweeps"][var][m5k]["linear_fit_N5_ge_12"]
            tr = m["tunneling_ratio_3pi_gamma_over_16_cF"]
            tr_s = f"{tr:.4f}" if tr is not None else "inf"
            print(
                f"    M5={m5k}: c_F={m['c_F']:+.4f} (R2={f12['R2_em_full_N5_4_to_40']:.6f}, N5*={m['N5_for_104p51_24D']:.1f}) | "
                f"c_R_TT(a0)={m['c_R_TT_cov_a0']:+.3f} (c_R_HK={m['c_R_HK_a1_a0']:+.3f}) | "
                f"Lam_diam={m['cutoff_TT_cov']['Lambda_diam_pi_dnn_GeV']/1e18:.3f}e18 GeV ({m['cutoff_TT_cov']['Lambda_diam_over_MPl_bar']:.2f} MPl_bar) | "
                f"3pi*g/16cF={tr_s}",
                flush=True,
            )
    for var in ("standard_fcc_dw", "symanzik_fcc_dw"):
        rlo = part_c["exact_tunneling_roots_M5_star"][var]["lower_branch_M5_lt_1"]
        rhi = part_c["exact_tunneling_roots_M5_star"][var]["upper_branch_M5_gt_1"]
        print(
            f"  [Part C Roots | {var}] lower M5*={rlo['M5_star']:.5f} (1-cone={rlo['in_single_cone_phase']}, N5*={rlo['N5_star_24D']:.2f}) | "
            f"upper M5*={rhi['M5_star']:.5f} (1-cone={rhi['in_single_cone_phase']}, N5*={rhi['N5_star_24D']:.2f})",
            flush=True,
        )
    c_m1 = part_d["configurations"][0]
    c_rnd = part_d["configurations"][-1]
    print(
        f"  [Part D | L=4 Girth-6] flux_err={c_m1['max_uniform_flux_err']:.2e} | "
        f"n=1..5 max|DeltaTr|={max(abs(c_m1['spinor_256x256_traces'][str(n)]['delta_Tr']) for n in (1,2,3,4,5)):.2e} | "
        f"n=6 rel_err={c_m1['n6_spinor_rel_err']:.2e} (unif), {c_rnd['n6_spinor_rel_err']:.2e} (rand)",
        flush=True,
    )

    # Render Figure 44 & Certify Byte-Identical Copy
    plot_fig44(part_ab, part_c, part_d)
    md5_res = md5_file(OUT_FIG_RESULTS)
    md5_fig = md5_file(OUT_FIG_FIGURES)
    assert md5_res == md5_fig, f"Figure MD5 mismatch: {md5_res} vs {md5_fig}"

    elapsed = time.perf_counter() - t0
    std1 = part_ab["finite_N5_sweeps"]["standard_fcc_dw"]["1.00"]["bloch_szego_Nk24_metrics"]
    sym1 = part_ab["finite_N5_sweeps"]["symanzik_fcc_dw"]["1.00"]["bloch_szego_Nk24_metrics"]
    r_std = part_c["exact_tunneling_roots_M5_star"]["standard_fcc_dw"]["lower_branch_M5_lt_1"]
    r_sym = part_c["exact_tunneling_roots_M5_star"]["symanzik_fcc_dw"]["lower_branch_M5_lt_1"]

    report = {
        "experiment": "EXP-LP-036",
        "title": "Bulk-Induced 4+1D Kaplan Determinant on 3D Diamond x Chain (Route D' — No Pauli-Villars Subtraction)",
        "elapsed_sec": float(elapsed),
        "methodology": (
            "Pure first-principles lattice quantum field theory and discrete geometry: exact Peierls-gauged 4+1D "
            "Kaplan/Shamir domain-wall Dirac operators on 3D FCC-diamond (standard Wilson-Dirac & 2-shell Symanzik-improved) "
            "x chain(N_5), chiral SVD block-decoupling + exact 5D Bloch-Szego N_5 -> infinity cross-check + N_k Richardson "
            "extrapolation, exact unimodular TT graviton polarization & Seeley-DeWitt heat-kernel a_1 trace, and direct "
            "L = 4 self-dual diamond matrix-power hopping expansion. Zero AI/ML, zero fitted parameters, strictly relative paths."
        ),
        "part_a_and_b_bulk_em_and_gravity": part_ab,
        "part_c_kaplan_tunneling_law": part_c,
        "part_d_girth6_chair_hexagon_hopping_expansion": part_d,
        "unvarnished_route_dprime_verdict": {
            "overall_status": "PARTIAL PASS (VIABLE PHYSICAL MECHANISM FOR 1/alpha(M_Pl) AND M_Pl_bar CUTOFF; NOT A ZERO-PARAMETER DERIVATION)",
            "part_a_bulk_em_verdict": (
                f"PASS (STRICTLY POSITIVE, LINEAR, NO GHOST). Without Pauli-Villars subtraction, the 4+1D Kaplan/Shamir "
                f"bulk determinant produces a strictly positive gauge kinetic term (c_F > 0, Ward |q.Pi| <= {max(wc['standard_dw_raw_noPV'], wc['symanzik_dw_raw_noPV']):.1e}) "
                f"that scales linearly with N_5 (R^2 > 0.99999 across N_5 = 4..40). For 24 bulk Dirac (= 48 Weyl) modes per layer "
                f"(sum N_c Q_f^2 = 8, 1/alpha_em^bulk = (16/(3 pi)) c_F N_5), c_F(M_5=1.0) = +{std1['c_F']:.4f} (standard DW) and "
                f"+{sym1['c_F']:.4f} (Symanzik DW). Reaching N_5 * c_F = 61.563 (2-loop SM 1/alpha_em(M_Pl) = 104.512) requires "
                f"N_5 = {std1['N5_for_104p51_24D']:.1f} layers (standard DW) or {sym1['N5_for_104p51_24D']:.1f} layers (Symanzik DW) "
                f"[halved to {std1['N5_for_104p51_48D_chiral']:.1f} / {sym1['N5_for_104p51_48D_chiral']:.1f} if chiral SU(2)_L requires 48 separate bulk Dirac fields]. "
                f"Unlike 3+1D pure Sakharov (EXP-LP-033, which fell short by 104.51), a finite-N_5 5D bulk DOES supply the full Planck-scale 1/alpha_em(M_Pl) = 104.51 "
                f"with physical positive-norm KK bulk states."
            ),
            "part_b_bulk_gravity_and_cutoff_verdict": (
                f"PASS (STRICTLY POSITIVE NEWTON STIFFNESS, CUTOFF LANDS ON REDUCED PLANCK SCALE M_Pl_bar). "
                f"Verified against exact continuum Seeley-DeWitt -(1/(96 pi^2)) m^2 ln(Lambda^2/m^2) to < 0.5%, both the "
                f"unimodular TT graviton (det g === 1) and the covariant Seeley-DeWitt heat-kernel a_1 trace yield strictly "
                f"positive N_5-linear gravitational stiffness c_R > 0 (confirming the double-minus Lichnerowicz + Grassmann "
                f"positive sign for Dirac fermions). Eliminating N_5 via M_Pl^2 a^2 alpha = (3/4) c_R/c_F yields an N_5-independent "
                f"UV lattice cutoff Lambda_diam = pi/d_nn = {std1['cutoff_TT_cov']['Lambda_diam_pi_dnn_GeV']/1e18:.2f}e18 GeV "
                f"({std1['cutoff_TT_cov']['Lambda_diam_over_MPl_bar']:.2f} M_Pl_bar, TT) and "
                f"{std1['cutoff_HK_a1']['Lambda_diam_pi_dnn_GeV']/1e18:.2f}e18 GeV ({std1['cutoff_HK_a1']['Lambda_diam_over_MPl_bar']:.2f} M_Pl_bar, HK a_1) "
                f"at M_5 = 1.0 (spanning 0.53-1.07 M_Pl_bar across M_5 in [0.4, 1.3] for standard & Symanzik DW) — landing squarely "
                f"on the reduced Planck / Dvali species scale with zero tuning."
            ),
            "part_c_tunneling_law_verdict": (
                f"CONDITIONAL PASS / 1-PARAMETER FIT (FAILS STRICTLY AT M_5 = 1.0). "
                f"At Shamir's canonical M_5 = 1.0, gamma(1.0) = -ln|1-M_5| = +inf (exact ultra-local single-slice zero mode, m_res === 0), "
                f"so finite-N_5 tunneling vanishes identically. Away from M_5 = 1.0, gamma(M_5) = -ln|1-M_5| sweeps continuously over (0, +inf) "
                f"while c_F(M_5) stays O(1), guaranteeing exact crossings of nature's ln(M_Pl/m_e)*alpha(M_Pl) = 0.49303: "
                f"M_5* = {r_std['M5_star']:.4f} (N_5* = {r_std['N5_star_24D']:.1f}, standard DW) and M_5* = {r_sym['M5_star']:.4f} "
                f"(N_5* = {r_sym['N5_star_24D']:.1f}, Symanzik DW), both cleanly inside the single-cone chiral phase. "
                f"However, because M_5* is continuously adjustable, hitting 0.4930 is a 1-parameter lock rather than a zero-parameter "
                f"prediction, and attributing m_e/M_Pl directly to e^{{-gamma N_5}} conflates the electron Yukawa (m_e/v_EW = 2.08e-6) "
                f"with the electroweak hierarchy (v_EW/M_Pl = 2.02e-17) and leaves heavier flavors unexplained without flavor-dependent M_{{5,f}}."
            ),
            "part_d_girth6_hopping_verdict": (
                f"EXACT PASS (< 1e-13 RELATIVE ERROR). On the real L = 4 periodic 3D diamond crystal (128 sites, 256 bonds, 256 chair hexagons), "
                f"exact quantized uniform flux (err = {c_m1['max_uniform_flux_err']:.1e}) and random U(1) flux both give exact zero flux sensitivity "
                f"through kappa^5 (|Tr(H^1,3,5)| < 1e-15, |Delta Tr(H^2,4)| < 1e-13) and exact n = 6 onset matching "
                f"6 sum_hex (2 cos Phi - 2) [scalar 128x128] and 12 sum_hex (2 cos Phi - 2) [spinor 256x256] to relative error "
                f"{c_m1['n6_spinor_rel_err']:.2e} (uniform) / {c_rnd['n6_spinor_rel_err']:.2e} (random), generating a strictly positive "
                f"chair-hexagon Wilson gauge action Delta S_eff = +2 (kappa/m)^6 sum_hex (1 - cos Phi_hex) > 0."
            ),
            "open_structural_obstructions": [
                "Universal-bulk SU(5) degeneracy: equal (N_5, M_5) for all SM fermions predicts 1/alpha_1 = 1/alpha_2 = 1/alpha_3 = 39.19 (sin^2 theta_W = 3/8 = 0.375) vs 2-loop SM (33.19, 49.20, 52.97, sin^2 theta_W = 0.471) at M_Pl (+18.1%, -20.3%, -26.0% mismatch without flavor-split M_{5,f} or bulk gauge-KK loops).",
                "Chiral gauge theory / mirror fermions: realizing chiral SU(2)_L without coupling the opposite wall requires gapping mirror modes (or 48 separate bulk Dirac fields, halving N_5 from 66.5 -> 33.2 while leaving the cutoff scale 1/a invariant).",
                "Free integer thickness N_5 and wall height M_5: Route D' converts the fine-structure constant into a geometric aspect ratio L_5 / a_5 = N_5 ~ 37-67 (no longer exponentially tuned, unlike pure 4D Sakharov!), but does not independently derive N_5 or M_5 from diamond topology alone.",
                "5D bulk cosmological constant: removing Pauli-Villars subtraction also leaves a positive-sign O(N_5 / a^4) vacuum energy that still requires the sequestering/canceling mechanism audited in EXP-LP-023.",
            ],
        },
        "figure_results": "results/kz_pilot_2026-12-01/fig44_bulk_kaplan_route_dprime.png",
        "figure_copy": "figures/fig44_bulk_kaplan_route_dprime.png",
        "figure_md5": md5_res,
    }

    with OUT_JSON.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(f"=== EXP-LP-036 COMPLETE in {elapsed:.2f}s | JSON: {OUT_JSON.name} | Fig44 MD5: {md5_res} ===", flush=True)


if __name__ == "__main__":
    main()
