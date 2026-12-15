#!/usr/bin/env python3
"""
EXP-LP-098C (Rung 2.4C, Walls #2, #3 & #4): Dependency-Stripped 118-Element Periodic Table
Under Fixed-Displacement KS Living Electrostatics, Strict 118/118 Convergence (Zero Plateau
Cheating), Nuclear Ablation Matrix & 140-Attempt Relativistic Au Competing-Basin Crossing Audit.

Strictly aligned with Lean 4 Module 98 (Parts 2, 3, 4, and 5):
  Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean

Implements all preregistered gates C01-C06:
  - C01: ZERO hidden empirical mass/radius lookup (including radial mesh construction & preconditioning!).
         Independent nuclear-source manifests and ablations at Paper 07D flagship c = 135.97480814428855
         (zero CODATA 137.036):
           (1) ks_point_charge: ZERO nuclear radius inputs! Finite KS-regularized nuclear potential
               V_nuc^{KS}(r) in 1e-X2C + non-double-counted residual KS screening (verified by exact FD!).
           (2) packing_B2Z_zero_fit: B = 2Z, R = r_0 (2Z)^{1/3} (explicitly disclosing algebraic
               R_{4,lat} cancellation in r_0 = R_{4,phys} / 4^{1/3}).
           (3) lp094_light_nuclei_B1_to_B4: Locked EXP-LP-094 actual Skyrmion geometry ratios for
               B = 1..4, certifying Module 98 Part 3's upgraded nonlinear KS nuclear-sensitivity
               theorem |dE_N| <= N*(delta_X2C + delta_pol), |dIE_1| <= (2N-1)*(delta_X2C + delta_pol)!
           (4) valley_Bstar_conditional: Module 98 Part 3 continuous fixed-Z symmetry-Coulomb
               minimizer x^6 = Z^2(4 + beta x^2) with fixed independent nuclear beta (zero atomic tuning).
           (5) empirical_angeli_marinova_control: Strongest empirical baseline control (Frozen & Living).
  - C02: Strict 118/118 convergence audit (ZERO plateau early-exit credited as strict convergence!):
         Hager-Zhang approximate-Wolfe Riemannian L-BFGS + safeguarded Pulay/Grassmann DIIS,
         independent post-solve occupied-space gradient re-evaluation, reporting BOTH legacy G02
         AND strict res_final < 1e-6 across every neutral/cation and Frozen/Living solve!
  - C03: Fixed-displacement KS constitutive verification: K_* >= K_vac at EVERY quadrature node of
         EVERY element (zero melting ever!), C99 18-term Hankel Bessel ratio validated against 50-digit
         mpmath at K = 100..1e12, exact C99 tangent FD checks (< 1e-8) for Frozen, Living KS (physical
         + high-field stress u_*), and KS-regularized point charge, plus honest signed-screening audit.
  - C04 & C05: 140-attempt Au (Z=79) competing-basin audit (targeted 5d^10 6s^1 + targeted 5d^9 6s^2
         + 5 fixed Haar starts x 5 full-precision upstream Paper 07D alpha points x Arm 1 fixed a.u.
         & Arm 2 fixed m_e c^2 x Frozen & Living KS), PLUS constrained bidirectional branch continuation
         (125.97 <-> 143.70), j-resolved occupancy, occupied-virtual local stability, deg=5 vs deg=7
         uncertainty check, AND Pt (Z=78) upper-endpoint (c=143.69813753490894) recheck!
         Crossing declared ONLY if both competing branches survive with resolved energy sign reversal.
  - C06: Full NIST ASD (Z=1..108 direct & all) correlation, MAE, and shell-topology scorecard across
         every preregistered arm alongside strongest Frozen and empirical-radius controls, preserving
         full Paper 07D PDG-matching provenance disclosure.

Zero AI, zero neural networks, zero hard-coded orbital filling rules.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import platform
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import erf

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Import EXP-LP-095 read-only ONLY for spinor Gaunt tables, element symbols, and locked Rung 2.3 B=1..4 exports.
# NEVER call lp95.build_fem_mesh or lp95.angeli_marinova_rms_bohr outside the explicitly labeled empirical control!
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
import exp_lp095_periodic_table_stiefel_settling as lp95


def _forbid_lp95_empirical_lookup(*_args: Any, **_kwargs: Any) -> Any:
    raise RuntimeError("GATE C01 VIOLATION: forbidden hidden call to lp95.angeli_marinova_rms_bohr / lp95.build_fem_mesh!")


# Runtime Gate C01 proof: poison lp95 empirical mesh/radius helpers globally across main & all workers!
lp95.angeli_marinova_rms_bohr = _forbid_lp95_empirical_lookup
lp95.build_fem_mesh = _forbid_lp95_empirical_lookup

# ---------------------------------------------------------------------------
# Locked Physical Constants & Full-Precision Paper 07D Upstream Portfolio
# ---------------------------------------------------------------------------
R_LAT = 6.0
ETA_CLR = 1.0
C_CODATA = 137.035999084
HA_TO_EV_CODATA = 27.211386245988
FM_TO_BOHR_CODATA = 1.8897261246257702e-5
HBAR_C_MEV_FM = 197.3269804
C_S_NUCLEAR_MEV = 23.7  # Independent textbook nuclear symmetry energy a_A (never tuned on atoms!)

# Exact full-precision upstream alpha_EM^{-1}(0) values verified verbatim from exp_lp090/091_results.json
UPSTREAM_ALPHA_5PT: List[Dict[str, Any]] = [
    {
        "id": "S3c_xi11p50_livHN",
        "c_light": 125.97366438436136,
        "provenance": "exp_lp091_results.json S3c xi=11.50 living_full_HN (full IEEE-754 precision)",
    },
    {
        "id": "S3c_xi12p50_univ",
        "c_light": 129.31142356718308,
        "provenance": "exp_lp091_results.json S3c xi=12.50 univ (full IEEE-754 precision)",
    },
    {
        "id": "LP090_Coord5D_P2_S3b",
        "c_light": 134.13714139135243,
        "provenance": "exp_lp090_results.json Coord5D xi=9.61 aEM_0_S3b_P4D (full IEEE-754 precision)",
    },
    {
        "id": "S3c_flagship_xi13p39_livHN",
        "c_light": 135.97480814428855,
        "provenance": "exp_lp091_results.json S3c xi=13.39 living_full_HN (flagship, full precision)",
    },
    {
        "id": "S3c_xi17p66_livHN",
        "c_light": 143.69813753490894,
        "provenance": "exp_lp091_results.json S3c xi=17.66 living_full_HN (full IEEE-754 precision)",
    },
]
FLAGSHIP_C = 135.97480814428855
LANDMARK_Z_LIST: List[int] = [1, 2, 3, 6, 10, 18, 19, 20, 21, 29, 36, 47, 54, 78, 79, 80, 86, 103, 118]
STUBBORN_12_Z: List[int] = [61, 65, 67, 68, 69, 70, 91, 99, 100, 101, 102, 111]

# ---------------------------------------------------------------------------
# Portable Strict-C99 Kernel With Fixed-Displacement KS & 18-Term Hankel Bessel
# ---------------------------------------------------------------------------
def build_ks_c99_source(is_darwin: bool) -> str:
    """
    Construct the standalone strict-C99 (-std=c99 -O3 -Wall -Wextra -pedantic -Werror) kernel
    upgrading lp95.C_SOURCE with:
      1. Exact 18-term Hankel asymptotic Bessel ratio for x >= 100.0 (zero M=4000 cap!).
      2. Cancellation-proof fixed-displacement KS equilibrium c_ks_delta(r_lat, K_vac, s) >= 0.
      3. Cancellation-free reference-subtracted c_ks_G_diff(r_lat, K_vac, s_t, ds_nt).
      4. Self-consistent pointwise KS living evaluation inside ghf_fock_and_energy with
         living_mode in {0: frozen, 1: ks_full_finite_nuc, 2: ks_point_non_double_counted}!
      5. Portable macOS Accelerate OR Linux CBLAS/OpenBLAS header + strict #ifndef M_PI.
    """
    src = lp95.C_SOURCE
    # 1. Portable header + M_PI guard
    old_hdr = "#include <Accelerate/Accelerate.h>\n\ntypedef __LAPACK_double_complex z128;"
    if old_hdr not in src:
        raise RuntimeError("Header anchor not found in lp95.C_SOURCE")
    if is_darwin:
        new_hdr = "#ifndef M_PI\n#define M_PI 3.14159265358979323846\n#endif\n#include <Accelerate/Accelerate.h>\n\ntypedef __LAPACK_double_complex z128;"
    else:
        new_hdr = "#ifndef M_PI\n#define M_PI 3.14159265358979323846\n#endif\n#include <cblas.h>\ntypedef double _Complex z128;"
    src = src.replace(old_hdr, new_hdr, 1)

    # 2. Replace bessel_i_ratio with exact 18-term Hankel continuation for x >= 100.0 (zero M=4000 cap!)
    old_bes = """static double bessel_i_ratio(int nu, double x) {
    if (x <= 1e-12) return x / (2.0 * (nu + 1));
    int M = (int)(x + 40.0) + 40;
    if (M < 64) M = 64;
    if (M > 4000) M = 4000;
    double r = 0.0;
    for (int k = M; k >= 1; k--) {
        double a = 2.0 * (nu + k) / x;
        r = 1.0 / (a + r);
    }
    return r;
}"""
    new_bes = """static double bessel_i_ratio(int nu, double x) {
    if (x <= 1e-12) return x / (2.0 * (nu + 1));
    if (x >= 100.0) {
        double inv_x = 1.0 / x;
        double p = 1.0, num = 1.0, den = 1.0;
        double an = 1.0, ad = 1.0;
        double n1_4 = 4.0 * (double)(nu + 1) * (double)(nu + 1);
        double n0_4 = 4.0 * (double)nu * (double)nu;
        double sgn = 1.0;
        for (int m = 1; m < 18; m++) {
            double dm = (double)(2 * m - 1);
            an *= (n1_4 - dm * dm) / (8.0 * (double)m);
            ad *= (n0_4 - dm * dm) / (8.0 * (double)m);
            sgn = -sgn;
            p *= inv_x;
            num += sgn * an * p;
            den += sgn * ad * p;
        }
        return num / den;
    }
    int M = (int)(x + 40.0) + 40;
    if (M < 64) M = 64;
    double r = 0.0;
    for (int k = M; k >= 1; k--) {
        double a = 2.0 * (nu + k) / x;
        r = 1.0 / (a + r);
    }
    return r;
}"""
    if old_bes not in src:
        raise RuntimeError("bessel_i_ratio anchor not found in lp95.C_SOURCE")
    src = src.replace(old_bes, new_bes, 1)

    # 3. Insert exact cancellation-proof KS functions right after c_clr_equil_K
    anchor_k = "double c_clr_equil_ddK("
    if anchor_k not in src:
        raise RuntimeError("c_clr_equil_ddK anchor not found")
    ks_funcs = """
/* 4-point GL on [0, 1] for ultra-fast weak-field delta < 1e-6 * K_vac integration */
static const double GL4_X[4] = {
    0.06943184420297371, 0.33000947820757187, 0.6699905217924281, 0.9305681557970263
};
static const double GL4_W[4] = {
    0.17392742256872693, 0.32607257743127307, 0.32607257743127307, 0.17392742256872693
};

double c_bessel_i_ratio(int nu, double x) {
    return bessel_i_ratio(nu, x);
}

/* Cancellation-proof fixed-displacement KS equilibrium shift delta = K_*(s) - K_vac >= 0 */
double c_ks_delta(double r_lat, double K_vac, double s) {
    if (s <= 0.0) return 0.0;
    double h_vac = phi_plus_slope_deriv(r_lat, K_vac);
    double d_lo = 0.0, d_hi;
    if (s <= 1e-12) {
        d_hi = 2.0 * s / h_vac;
        if (d_hi < 1e-300) d_hi = 1e-300;
    } else {
        double s13 = cbrt(s);
        double m1 = (s13 > 1.0) ? s13 : 1.0;
        d_lo = K_vac * (m1 - 1.0) * 0.9;
        if (d_lo < 0.0) d_lo = 0.0;
        d_hi = 0.5 * r_lat * (1.0 + s13) - K_vac + 1e-4;
        if (d_hi < 1e-12) d_hi = 1e-12;
        while ((c_phi_plus_slope(r_lat, K_vac + d_hi) - 1.0) < (K_vac * K_vac * s) / ((K_vac + d_hi) * (K_vac + d_hi))) {
            d_hi *= 2.0;
        }
    }
    double d = (s < 1e-4) ? (s / h_vac) : (0.5 * (d_lo + d_hi));
    if (d < d_lo || d > d_hi) d = 0.5 * (d_lo + d_hi);
    for (int it = 0; it < 80; it++) {
        double K = K_vac + d;
        double rhs = (K_vac * K_vac * s) / (K * K);
        double lhs;
        if (d <= 1e-6 * K_vac) {
            double avg = 0.0;
            for (int i = 0; i < 4; i++) avg += GL4_W[i] * phi_plus_slope_deriv(r_lat, K_vac + GL4_X[i] * d);
            lhs = d * avg;
        } else if (d <= 5.0 * K_vac) {
            double avg = 0.0;
            for (int i = 0; i < 16; i++) avg += GL16_W[i] * phi_plus_slope_deriv(r_lat, K_vac + GL16_X[i] * d);
            lhs = d * avg;
        } else {
            lhs = c_phi_plus_slope(r_lat, K) - 1.0;
        }
        double F = lhs - rhs;
        double tol_f = 1e-15 * ((rhs > 1e-300) ? rhs : 1e-300);
        if (fabs(F) <= tol_f) break;
        if (F > 0.0) d_hi = d; else d_lo = d;
        if (d_hi - d_lo <= 1e-15 * ((d > 1e-300) ? d : 1e-300)) {
            d = 0.5 * (d_lo + d_hi);
            break;
        }
        double Fp = phi_plus_slope_deriv(r_lat, K) + (2.0 * K_vac * K_vac * s) / (K * K * K);
        double d_new = (Fp > 1e-30) ? (d - F / Fp) : (0.5 * (d_lo + d_hi));
        if (d_new <= d_lo || d_new >= d_hi) d_new = 0.5 * (d_lo + d_hi);
        d = d_new;
    }
    return d;
}

/* Cancellation-free reference-subtracted G(s_n) - G(s_t) with ds_nt = s_n - s_t computed analytically */
double c_ks_G_diff(double r_lat, double K_vac, double s_t, double ds_nt) {
    if (ds_nt == 0.0) return 0.0;
    double acc = 0.0;
    /* Use 8-pt (two 4-pt) or 16-pt GL depending on relative span; 16-pt GL gives 15-digit accuracy everywhere */
    double s_hi = (ds_nt > 0.0) ? (s_t + ds_nt) : s_t;
    if (s_hi < 1e-6) {
        for (int i = 0; i < 4; i++) {
            double si = s_t + ds_nt * GL4_X[i];
            if (si < 0.0) si = 0.0;
            double di = c_ks_delta(r_lat, K_vac, si);
            acc += GL4_W[i] * K_vac * (di / (K_vac + di));
        }
    } else {
        for (int i = 0; i < 16; i++) {
            double si = s_t + ds_nt * GL16_X[i];
            if (si < 0.0) si = 0.0;
            double di = c_ks_delta(r_lat, K_vac, si);
            acc += GL16_W[i] * K_vac * (di / (K_vac + di));
        }
    }
    return ds_nt * acc;
}
"""
    src = src.replace(anchor_k, ks_funcs + "\n" + anchor_k, 1)

    # 4. Upgrade the Living Dielectric block inside ghf_fock_and_energy to EXACT self-consistent KS!
    #    - living_on == 0: Frozen (dK/dt = 0)
    #    - living_on == 1: Fixed-displacement KS (finite nucleus, reference-subtracted Delta U_KS)
    #    - living_on == 2: Fixed-displacement KS for KS-regularized point charge (subtracts the linear
    #                      bare-nucleus KS regularization already folded into h1_X2C so ZERO double counting!)
    #    Note: bare_dK_q stores bare_delta_n = c_ks_delta(r_lat, K_vac, bare_s_q) for living_on == 2!
    #    out_ds_q stores delta_q = K_*(s_t) - K_vac >= 0 so Python directly inspects exact K_min / K_max!
    old_liv = """    /* Living Dielectric CliffordCLR (P0-A exact variational sign, zero-cancellation ddK integral) */
    double dU_liv_net = 0.0;
    double s_max = 0.0;
    if (living_on) {
        double *Q_e = ws->Q_e, *wrho = ws->wrho, *g_q = ws->g_q, *dv_pol = ws->dv_pol;
        double rho_scale = (mode == 3) ? (double)n_boson : 1.0;
        for (int q = 0; q < n_q; q++) wrho[q] = w_q[q] * rho_scale * out_rho_e[q];
        cblas_dgemv(CblasRowMajor, CblasNoTrans, n_q, n_q, 1.0, C_cum, n_q, wrho, 1, 0.0, Q_e, 1);
        const double four_pi = 4.0 * M_PI;
        const double eight_pi = 8.0 * M_PI;
        for (int q = 0; q < n_q; q++) {
            double rq = r_q[q];
            double rq2 = rq * rq;
            double rq4 = rq2 * rq2;
            double Qn = Q_nuc_q[q];
            double Qe = Q_e[q];
            double Qenc = Qn - Qe;
            double sq = (Qenc * Qenc) / (eight_pi * rq4 * u_star * K_vac);
            double ds_q = -(Qe * (2.0 * Qn - Qe)) / (eight_pi * rq4 * u_star * K_vac);
            out_s_q[q] = sq;
            out_ds_q[q] = ds_q;
            if (sq > s_max) s_max = sq;
            double bdKq = bare_dK_q[q];
            double s_nuc = bare_s_q[q];
            double ddKq = ddK_field[q];
            double dKq = bdKq + ddKq;
            double b_ex = c_B_excess_of_ddK(r_lat, K_vac, bdKq, ddKq, s_nuc);
            dU_liv_net += (four_pi * rq2 * w_q[q] * u_star) * b_ex
                          + (w_q[q] / (2.0 * rq2 * K_vac)) * dKq * Qe * (2.0 * Qn - Qe);
            g_q[q] = rho_scale * (dKq / K_vac) * w_q[q] * Qenc / rq2;
        }
        cblas_dgemv(CblasRowMajor, CblasTrans, n_q, n_q, 1.0, C_cum, n_q, g_q, 1, 0.0, dv_pol, 1);
        for (int c = 0; c < n_ch; c++) {
            double *dst = Vpsi + (size_t)c * n_qN * 2;
            const double *src = psi + (size_t)c * n_qN * 2;
            for (int q = 0; q < n_q; q++) {
                double vp = dv_pol[q];
                if (vp == 0.0) continue;
                cblas_daxpy(2 * N, vp, src + (size_t)q * N * 2, 1, dst + (size_t)q * N * 2, 1);
            }
        }
    } else {
        memset(out_s_q, 0, (size_t)n_q * sizeof(double));
        memset(out_ds_q, 0, (size_t)n_q * sizeof(double));
    }"""

    new_liv = """    /* Exact Self-Consistent Fixed-Displacement KS Living Dielectric (Module 98 Parts 2 & 3!)
     * living_on == 0: Frozen (dK/dt = 0)
     * living_on == 1: Full reference-subtracted KS screening (finite nuclei)
     * living_on == 2: Residual KS screening for KS-regularized point charge (zero double-counting with V_nuc_KS!) */
    double dU_liv_net = 0.0;
    double s_max = 0.0;
    (void)bare_s_q;
    (void)ddK_field;
    if (living_on > 0) {
        double *Q_e = ws->Q_e, *wrho = ws->wrho, *g_q = ws->g_q, *dv_pol = ws->dv_pol;
        double rho_scale = (mode == 3) ? (double)n_boson : 1.0;
        for (int q = 0; q < n_q; q++) wrho[q] = w_q[q] * rho_scale * out_rho_e[q];
        cblas_dgemv(CblasRowMajor, CblasNoTrans, n_q, n_q, 1.0, C_cum, n_q, wrho, 1, 0.0, Q_e, 1);
        const double four_pi = 4.0 * M_PI;
        const double eight_pi = 8.0 * M_PI;
        for (int q = 0; q < n_q; q++) {
            double rq = r_q[q];
            double rq2 = rq * rq;
            double rq4 = rq2 * rq2;
            double Qn = Q_nuc_q[q];
            double Qe = Q_e[q];
            double Qenc = Qn - Qe;
            double denom = eight_pi * rq4 * u_star * K_vac;
            double s_t = (Qenc * Qenc) / denom;
            double ds_nt = (Qe * (2.0 * Qn - Qe)) / denom; /* exact s_n - s_t with zero cancellation! */
            double delta_q = c_ks_delta(r_lat, K_vac, s_t);
            double frac_q = delta_q / (K_vac + delta_q);
            out_s_q[q] = s_t;
            out_ds_q[q] = delta_q; /* exact K_q - K_vac >= 0! */
            if (s_t > s_max) s_max = s_t;
            double gdiff = c_ks_G_diff(r_lat, K_vac, s_t, ds_nt);
            double du_node = (four_pi * rq2 * w_q[q] * u_star) * gdiff;
            double g_node = rho_scale * frac_q * w_q[q] * Qenc / rq2;
            if (living_on == 2) {
                /* Subtract exact discrete bare-nucleus KS linearization v_disc = C_cum^T[w*(delta_n/(k+delta_n))*Z/r^2]
                 * so living_mode == 2 has exact zero O(rho_e) quadrature-mismatch residual while V_nuc^{KS} sits in h1_X2C! */
                du_node -= w_q[q] * rho_scale * out_rho_e[q] * bare_dK_q[q];
            }
            dU_liv_net += du_node;
            g_q[q] = g_node;
        }
        cblas_dgemv(CblasRowMajor, CblasTrans, n_q, n_q, 1.0, C_cum, n_q, g_q, 1, 0.0, dv_pol, 1);
        if (living_on == 2) {
            for (int q = 0; q < n_q; q++) dv_pol[q] -= rho_scale * bare_dK_q[q];
        }
        for (int c = 0; c < n_ch; c++) {
            double *dst = Vpsi + (size_t)c * n_qN * 2;
            const double *src = psi + (size_t)c * n_qN * 2;
            for (int q = 0; q < n_q; q++) {
                double vp = dv_pol[q];
                if (vp == 0.0) continue;
                cblas_daxpy(2 * N, vp, src + (size_t)q * N * 2, 1, dst + (size_t)q * N * 2, 1);
            }
        }
    } else {
        memset(out_s_q, 0, (size_t)n_q * sizeof(double));
        memset(out_ds_q, 0, (size_t)n_q * sizeof(double));
    }"""
    if old_liv not in src:
        raise RuntimeError("Living dielectric block anchor not found in lp95.C_SOURCE")
    src = src.replace(old_liv, new_liv, 1)
    return src


_KS_LIB_CACHE: Dict[str, ctypes.CDLL] = {}


def bind_ks_c99(so_path: str) -> ctypes.CDLL:
    if so_path in _KS_LIB_CACHE:
        return _KS_LIB_CACHE[so_path]
    lib = lp95._bind_c99(so_path)
    lib.c_bessel_i_ratio.argtypes = [ctypes.c_int, ctypes.c_double]
    lib.c_bessel_i_ratio.restype = ctypes.c_double
    lib.c_ks_delta.argtypes = [ctypes.c_double, ctypes.c_double, ctypes.c_double]
    lib.c_ks_delta.restype = ctypes.c_double
    lib.c_ks_G_diff.argtypes = [ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double]
    lib.c_ks_G_diff.restype = ctypes.c_double
    _KS_LIB_CACHE[so_path] = lib
    return lib


def compile_ks_c99() -> Tuple[ctypes.CDLL, str, str, str]:
    is_darwin = (platform.system() == "Darwin")
    src = build_ks_c99_source(is_darwin=is_darwin)
    sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    tmp_dir = Path(tempfile.gettempdir()) / "exp_lp098c_ks_c99"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    cpath = tmp_dir / f"lp098c_ks_{sha[:16]}.c"
    sopath = tmp_dir / f"lp098c_ks_{sha[:16]}.so"
    if not sopath.exists():
        cpath.write_text(src, encoding="utf-8")
        if is_darwin:
            cmd_list = [["cc", "-std=c99", "-O3", "-Wall", "-Wextra", "-pedantic", "-Werror",
                         "-DACCELERATE_NEW_LAPACK", "-dynamiclib", "-framework", "Accelerate",
                         str(cpath), "-o", str(sopath)]]
            backend = "macOS-Accelerate"
        else:
            cc = os.environ.get("CC", "gcc")
            cmd_list = [
                [cc, "-std=c99", "-O3", "-Wall", "-Wextra", "-pedantic", "-Werror", "-shared", "-fPIC",
                 str(cpath), "-lopenblas", "-lm", "-o", str(sopath)],
                [cc, "-std=c99", "-O3", "-Wall", "-Wextra", "-pedantic", "-Werror", "-shared", "-fPIC",
                 "-I/usr/include/x86_64-linux-gnu", str(cpath), "-lopenblas", "-lm", "-o", str(sopath)],
                [cc, "-std=c99", "-O3", "-Wall", "-Wextra", "-pedantic", "-Werror", "-shared", "-fPIC",
                 str(cpath), "-lcblas", "-lblas", "-lm", "-o", str(sopath)],
            ]
            backend = "Linux-OpenBLAS"
        last_err = ""
        ok = False
        for cmd in cmd_list:
            p = subprocess.run(cmd, capture_output=True, text=True)
            if p.returncode == 0:
                ok = True
                break
            last_err = f"cmd={' '.join(cmd)}\nstdout={p.stdout}\nstderr={p.stderr}"
        if not ok:
            raise RuntimeError(f"Failed to compile EXP-LP-098C KS C99 kernel:\n{last_err}")
    else:
        backend = "macOS-Accelerate" if is_darwin else "Linux-OpenBLAS"
    return bind_ks_c99(str(sopath)), str(sopath), sha, backend


# ---------------------------------------------------------------------------
# Dual-Unit Scaling & Clean Non-Empirical Nuclear Prescriptions (Gate C01!)
# ---------------------------------------------------------------------------
def compute_unit_scales(c_light: float, arm: str = "arm2_fixed_me_cphys2") -> Dict[str, float]:
    he4 = lp95.RUNG23_NUCLEI_EXPORTS[4]
    a_sky_fm = he4["R_rms_exp_fm"] / he4["R_rms_L"]
    eps_sky_Ha_codata = ((he4["mass_exp_MeV"] * 1e6) / HA_TO_EV_CODATA) / he4["E_L_isolated"]
    u_star_r23_codata = eps_sky_Ha_codata / ((a_sky_fm * FM_TO_BOHR_CODATA) ** 3)
    if arm == "arm1_fixed_au":
        return {
            "ha_to_ev": HA_TO_EV_CODATA,
            "fm_to_bohr": FM_TO_BOHR_CODATA,
            "u_star_r23": u_star_r23_codata,
            "c_ratio": c_light / C_CODATA,
        }
    elif arm == "arm2_fixed_me_cphys2":
        ratio = c_light / C_CODATA
        return {
            "ha_to_ev": HA_TO_EV_CODATA / (ratio ** 2),
            "fm_to_bohr": FM_TO_BOHR_CODATA / ratio,
            "u_star_r23": u_star_r23_codata * (ratio ** 5),
            "c_ratio": ratio,
        }
    raise ValueError(arm)


def solve_valley_b_star(Z: int, beta: float) -> float:
    """Module 98 Part 3 exact continuous fixed-Z symmetry-Coulomb minimizer: x^6 = Z^2(4 + beta x^2), B_* = x^3."""
    # Strict bracket: x^3 > 2 Z => x > (2 Z)^{1/3}
    lo = (2.0 * Z) ** (1.0 / 3.0)
    hi = lo * 2.0 + 1.0
    while (hi ** 6) < (Z * Z) * (4.0 + beta * hi * hi):
        hi *= 2.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if (mid ** 6) > (Z * Z) * (4.0 + beta * mid * mid):
            hi = mid
        else:
            lo = mid
    x = 0.5 * (lo + hi)
    return x ** 3


def compute_nuclear_radius_bohr(
    Z: int,
    nuclear_model: str,
    fm_to_bohr: float,
    c_light: float,
    R_rms_bohr_override: Optional[float] = None,
) -> Tuple[Optional[float], Dict[str, Any]]:
    """
    Explicit, transparent nuclear radius dispatcher (Gate C01: ZERO hidden empirical lookups!).
    """
    if R_rms_bohr_override is not None:
        return float(R_rms_bohr_override), {"source": "explicit_override", "R_rms_bohr": float(R_rms_bohr_override)}
    he4 = lp95.RUNG23_NUCLEI_EXPORTS[4]
    r0_fm = he4["R_rms_exp_fm"] / (4.0 ** (1.0 / 3.0))  # 1.05550 fm (explicit R_{4,lat} cancellation disclosed!)
    if nuclear_model == "ks_point_charge":
        return None, {"source": "zero_radius_ks_point_charge", "R_rms_bohr": None}
    elif nuclear_model == "packing_B2Z_zero_fit":
        B = 2.0 * Z
        R_fm = r0_fm * (B ** (1.0 / 3.0))
        return R_fm * fm_to_bohr, {"source": "packing_B2Z_zero_fit", "B": B, "r0_fm": r0_fm, "R_rms_fm": R_fm}
    elif nuclear_model == "valley_Bstar_conditional":
        c_C_MeV = (math.sqrt(3.0) / (2.0 * math.sqrt(math.pi))) * (HBAR_C_MEV_FM / (c_light * r0_fm))
        beta = c_C_MeV / (3.0 * C_S_NUCLEAR_MEV)
        B_star = solve_valley_b_star(Z, beta)
        R_fm = r0_fm * (B_star ** (1.0 / 3.0))
        return R_fm * fm_to_bohr, {"source": "valley_Bstar_conditional", "B_star": B_star, "beta": beta,
                                   "c_C_MeV": c_C_MeV, "c_s_MeV": C_S_NUCLEAR_MEV, "R_rms_fm": R_fm}
    elif nuclear_model == "empirical_angeli_marinova_control":
        A_val = float(lp95.MASS_A_BY_Z.get(Z, round(2.0 * Z + 0.015 * (Z ** (5.0 / 3.0)))))
        R_fm = 0.8414 if A_val <= 1.5 else (0.836 * (A_val ** (1.0 / 3.0)) + 0.570)
        return R_fm * fm_to_bohr, {"source": "empirical_angeli_marinova_control", "A": A_val, "R_rms_fm": R_fm}
    raise ValueError(f"Unknown nuclear_model: {nuclear_model}")


def build_fem_mesh_clean(
    lib: ctypes.CDLL,
    Z: int,
    c_light: float,
    nuclear_model: str,
    fm_to_bohr: float,
    u_star: float,
    K_vac: float,
    living_ks: bool = False,
    R_max: float = 42.0,
    deg: int = 5,
    n_outer: int = 10,
    l_max: int = 3,
    R_rms_bohr_override: Optional[float] = None,
    edges_override: Optional[np.ndarray] = None,
) -> Dict[str, Any]:
    """
    Clean standalone spectral-FEM + 1e-X2C mesh builder with ZERO calls to angeli_marinova_rms_bohr
    unless nuclear_model == 'empirical_angeli_marinova_control'!
    Supports exact KS-regularized point-charge potential V_nuc^{KS}(r) (zero nuclear radius!).
    """
    R_rms, nuc_meta = compute_nuclear_radius_bohr(Z, nuclear_model, fm_to_bohr, c_light, R_rms_bohr_override)
    if edges_override is not None:
        edges = np.asarray(edges_override, dtype=np.float64)
    elif nuclear_model == "ks_point_charge":
        # Explicit non-empirical geometric radial mesh resolving both R_0_ks (~2e-6..2e-5) and 1s core!
        r_n1 = 2.0e-5
        r_n2 = 2.0e-4
        edges = np.concatenate(([0.0, r_n1], np.geomspace(r_n2, R_max, n_outer + 1)))
    else:
        assert R_rms is not None
        r_n1 = max(2.0 * R_rms, 1e-4)
        r_n2 = max(10.0 * R_rms, 5e-4)
        edges = np.concatenate(([0.0, r_n1], np.geomspace(r_n2, R_max, n_outer + 1)))

    n_elem = len(edges) - 1
    n_gl = deg + 2
    xi_gl, wi_gl = leggauss(n_gl)
    V_loc, D_loc = lp95.lagrange_eval_and_deriv(lp95.lobatto_nodes(deg), xi_gl)

    n_full = n_elem * deg + 1
    n_rad = n_full - 2
    n_p = n_full - 1  # open_bc = True
    n_q = n_elem * n_gl
    r_q = np.zeros(n_q); w_q = np.zeros(n_q)
    Phi_raw = np.zeros((n_q, n_rad)); DPhi_raw = np.zeros((n_q, n_rad))
    Phi_pois = np.zeros((n_q, n_p)); DPhi_pois = np.zeros((n_q, n_p))
    p_stride = deg + 1
    p_start = np.zeros(n_elem, np.int32); p_cnt = np.zeros(n_elem, np.int32)
    Phi_P_proj = np.zeros((n_elem, p_stride, n_gl))
    Phi_P_eval = np.zeros((n_elem, n_gl, p_stride))

    P_at_gl = np.polynomial.legendre.legvander(xi_gl, n_gl - 1)
    P_ext = np.polynomial.legendre.legvander(xi_gl, n_gl)
    Int_P = np.zeros((n_gl, n_gl)); Int_P[:, 0] = xi_gl + 1.0
    for k in range(1, n_gl):
        Int_P[:, k] = (P_ext[:, k + 1] - P_ext[:, k - 1]) / (2 * k + 1)
    M_loc = (Int_P * (0.5 * (2 * np.arange(n_gl) + 1))[None, :]) @ P_at_gl.T
    C_cum = np.zeros((n_q, n_q))

    for e in range(n_elem):
        a_e, b_e = edges[e], edges[e + 1]
        jac = 0.5 * (b_e - a_e)
        rq = 0.5 * (b_e + a_e) + jac * xi_gl
        wq = jac * wi_gl
        q0, q1 = e * n_gl, (e + 1) * n_gl
        r_q[q0:q1] = rq; w_q[q0:q1] = wq
        if q0 > 0:
            C_cum[q0:q1, :q0] = 1.0
        C_cum[q0:q1, q0:q1] = M_loc
        p_idx_list, loc_list = [], []
        for loc in range(deg + 1):
            g = e * deg + loc
            if 1 <= g <= n_rad:
                Phi_raw[q0:q1, g - 1] = V_loc[:, loc]
                DPhi_raw[q0:q1, g - 1] = D_loc[:, loc] / jac
            if 1 <= g <= n_p:
                Phi_pois[q0:q1, g - 1] = V_loc[:, loc]
                DPhi_pois[q0:q1, g - 1] = D_loc[:, loc] / jac
                p_idx_list.append(g - 1); loc_list.append(loc)
        p_start[e] = p_idx_list[0]; p_cnt[e] = len(p_idx_list)
        for ii, loc in enumerate(loc_list):
            Phi_P_proj[e, ii, :] = wq * V_loc[:, loc] / rq
            Phi_P_eval[e, :, ii] = V_loc[:, loc] / rq

    S_raw = (Phi_raw * w_q[:, None]).T @ Phi_raw
    evals_S, evecs_S = np.linalg.eigh(S_raw)
    invS_half = evecs_S @ np.diag(1.0 / np.sqrt(evals_S)) @ evecs_S.T
    Phi_X = np.ascontiguousarray(Phi_raw @ invS_half)
    DPhi_X = np.ascontiguousarray(DPhi_raw @ invS_half)
    Phi_Xw = np.ascontiguousarray((Phi_X * w_q[:, None]).T)

    L_pois_all = np.zeros((2 * l_max + 1, n_p, n_p))
    for k in range(2 * l_max + 1):
        Ak = (DPhi_pois * w_q[:, None]).T @ DPhi_pois
        if k > 0:
            Ak += (k * (k + 1)) * ((Phi_pois * (w_q / (r_q ** 2))[:, None]).T @ Phi_pois)
            Ak[n_p - 1, n_p - 1] += k / R_max
        L_pois_all[k] = np.linalg.cholesky(Ak)

    # Nuclear potential V_nuc(r_q), enclosed charge Q_nuc(r_q), and bare_delta_n (for point KS!)
    bare_delta_n = np.zeros(n_q, dtype=np.float64)
    bare_s_n = np.zeros(n_q, dtype=np.float64)
    if nuclear_model == "ks_point_charge":
        Q_nuc = np.full(n_q, float(Z), dtype=np.float64)
        if living_ks:
            # Exact strictly negative finite KS-regularized nuclear potential:
            #   V_nuc^{KS}(r) = -int_r^inf [K_vac / (K_vac + delta_n(u))] * (Z / u^2) du  < 0 everywhere!
            #   dv_bare_ks(r) = V_nuc^{KS}(r) - (-Z / r) = int_r^inf [delta_n(u)/(K_vac + delta_n(u))] * (Z / u^2) du >= 0
            # Computed by exact geometric sub-panel 16-pt GL integration from R_max inward (ZERO 1/r^2
            # polynomial overshoot!). Passed via bare_delta_n to C99 living_mode==2 for exact
            # non-double-counted residual KS screening!
            gl_x16, gl_w16 = leggauss(16)
            t16 = 0.5 * (gl_x16 + 1.0)
            w16 = 0.5 * gl_w16
            # Integrate exact dv_bare_ks(r_q) = int_{r_q}^{inf} (delta_n/(k+delta_n)) (Z/u^2) du
            # Substitute y = 1/u on [0, 1/r_q]: integral becomes Z * int_0^{1/r_q} (delta_n(s(y))/(k+delta_n)) dy!
            # Wait: check! u = 1/y => du/u^2 = -dy, s(y) = Z^2 y^4 / (8 pi u_* k)!
            # Even cleaner: integrate piecewise between consecutive nodes r_q[n_q-1] down to r_q[0] in y = 1/u!
            dv_bare_ks = np.zeros(n_q, dtype=np.float64)
            # Outer tail [R_max, inf) => y in [0, 1/r_q[-1]]
            def int_dv_y_interval(y_lo: float, y_hi: float) -> float:
                if y_hi <= y_lo:
                    return 0.0
                # Split into 2 geometric/linear panels if wide
                n_sub = 4 if (y_hi > 4.0 * max(y_lo, 1e-12)) else 1
                edges_y = np.linspace(y_lo, y_hi, n_sub + 1)
                acc = 0.0
                for j_s in range(n_sub):
                    ya, yb = float(edges_y[j_s]), float(edges_y[j_s + 1])
                    dy = yb - ya
                    for ti, wi in zip(t16, w16):
                        yv = ya + dy * float(ti)
                        sv = (float(Z) * float(Z) * (yv ** 4)) / (8.0 * math.pi * u_star * K_vac)
                        dn = float(lib.c_ks_delta(R_LAT, K_vac, sv))
                        acc += float(wi) * dy * float(Z) * (dn / (K_vac + dn))
                return acc

            acc_dv = int_dv_y_interval(0.0, 1.0 / float(r_q[n_q - 1]))
            dv_bare_ks[n_q - 1] = acc_dv
            for q in range(n_q - 2, -1, -1):
                acc_dv += int_dv_y_interval(1.0 / float(r_q[q + 1]), 1.0 / float(r_q[q]))
                dv_bare_ks[q] = acc_dv
            V_nuc = (-float(Z) / r_q) + dv_bare_ks
            # Gate C01/C03 P1-2 exact discrete bare linearization subtraction:
            # Keep the exact continuum KS-regularized nuclear potential V_nuc^{KS} in h1_X2C,
            # while subtracting the EXACT discrete linearization of the C99 polarization functional
            # at rho_e = 0:  v_disc = C_cum^T [ w * (delta_n/(K_vac+delta_n)) * Z / r^2 ].
            # This guarantees ZERO spurious O(rho_e) quadrature-mismatch term on the production mesh!
            g_bare_disc = np.zeros(n_q, dtype=np.float64)
            for q in range(n_q):
                rq = float(r_q[q])
                sq = (float(Z) ** 2) / (8.0 * math.pi * (rq ** 4) * u_star * K_vac)
                bare_s_n[q] = sq
                dn = float(lib.c_ks_delta(R_LAT, K_vac, sq))
                g_bare_disc[q] = (dn / (K_vac + dn)) * float(w_q[q]) * float(Z) / (rq * rq)
            bare_delta_n[:] = C_cum.T @ g_bare_disc
        else:
            V_nuc = -float(Z) / r_q
    else:
        assert R_rms is not None
        xi_nuc = 1.5 / (R_rms ** 2)
        sr = math.sqrt(xi_nuc) * r_q
        V_nuc = -Z * erf(sr) / r_q
        Q_nuc = Z * (erf(sr) - (2.0 / math.sqrt(math.pi)) * sr * np.exp(-sr * sr))
        for q in range(n_q):
            rq = float(r_q[q])
            sq = (float(Q_nuc[q]) ** 2) / (8.0 * math.pi * (rq ** 4) * u_star * K_vac)
            bare_s_n[q] = sq
            bare_delta_n[q] = float(lib.c_ks_delta(R_LAT, K_vac, sq))

    # Exact 1e-X2C assembly at explicit c_light
    h1_by_kap: Dict[int, np.ndarray] = {}
    T_by_l: Dict[int, np.ndarray] = {}
    x2c_max_rel_err = 0.0
    for l in range(l_max + 1):
        T_l = 0.5 * ((DPhi_X * w_q[:, None]).T @ DPhi_X)
        if l > 0:
            T_l += (0.5 * l * (l + 1)) * ((Phi_X * (w_q / (r_q ** 2))[:, None]).T @ Phi_X)
        T_by_l[l] = 0.5 * (T_l + T_l.T)

    for l in range(l_max + 1):
        for kap in ([-(l + 1)] if l == 0 else [l, -(l + 1)]):
            V_mat = (Phi_X * (w_q * V_nuc)[:, None]).T @ Phi_X
            V_mat = 0.5 * (V_mat + V_mat.T)
            Pi_q = DPhi_X + (kap / r_q)[:, None] * Phi_X
            T_mat = 0.5 * ((Pi_q * w_q[:, None]).T @ Pi_q)
            T_mat = 0.5 * (T_mat + T_mat.T)
            W_mat = (Pi_q * (w_q * V_nuc)[:, None]).T @ Pi_q
            W_mat = 0.5 * (W_mat + W_mat.T)
            n = n_rad
            H4 = np.zeros((2 * n, 2 * n))
            H4[:n, :n] = V_mat; H4[:n, n:] = T_mat; H4[n:, :n] = T_mat
            H4[n:, n:] = W_mat / (4.0 * c_light * c_light) - T_mat
            ev_t, U_t = np.linalg.eigh(T_mat)
            S4_inv_half = np.zeros((2 * n, 2 * n))
            S4_inv_half[:n, :n] = np.eye(n)
            S4_inv_half[n:, n:] = U_t @ np.diag(math.sqrt(2.0) * c_light / np.sqrt(ev_t)) @ U_t.T
            H4_orth = S4_inv_half @ H4 @ S4_inv_half
            H4_orth = 0.5 * (H4_orth + H4_orth.T)
            evals4, evecs4 = np.linalg.eigh(H4_orth)
            idx_pos = np.where(evals4 > -c_light * c_light)[0]
            if len(idx_pos) != n:
                raise RuntimeError(f"Dirac spurious root at Z={Z}, c={c_light}, kap={kap}: n_pos={len(idx_pos)} != {n}")
            C4 = S4_inv_half @ evecs4[:, idx_pos]
            X_x2c = C4[n:, :] @ np.linalg.inv(C4[:n, :])
            S_tilde = np.eye(n) + X_x2c.T @ (T_mat / (2.0 * c_light * c_light)) @ X_x2c
            S_tilde = 0.5 * (S_tilde + S_tilde.T)
            ev_st, U_st = np.linalg.eigh(S_tilde)
            R_x2c = U_st @ np.diag(1.0 / np.sqrt(ev_st)) @ U_st.T
            H_fold = (V_mat + T_mat @ X_x2c + X_x2c.T @ T_mat
                      + X_x2c.T @ (W_mat / (4.0 * c_light * c_light) - T_mat) @ X_x2c)
            h_x2c = R_x2c @ H_fold @ R_x2c
            h_x2c = 0.5 * (h_x2c + h_x2c.T)
            ev_x2c = np.linalg.eigvalsh(h_x2c)
            ev_4c = evals4[idx_pos]
            rel_e = float(np.max(np.abs(ev_x2c - ev_4c) / (1.0 + np.abs(ev_4c))))
            if rel_e > x2c_max_rel_err:
                x2c_max_rel_err = rel_e
            h1_by_kap[kap] = h_x2c

    return {
        "Z": Z, "c_light": c_light, "nuclear_model": nuclear_model, "nuc_meta": nuc_meta,
        "R_rms": R_rms, "R_max": R_max, "deg": deg, "n_outer": n_outer, "l_max": l_max,
        "n_elem": n_elem, "n_gl": n_gl, "n_rad": n_rad, "n_q": n_q, "n_p": n_p,
        "bw_p": deg, "p_stride": p_stride, "p_start": p_start, "p_cnt": p_cnt,
        "edges": edges, "r_q": r_q, "w_q": w_q, "V_nuc": V_nuc, "Q_nuc": Q_nuc,
        "bare_delta_n": bare_delta_n, "bare_s_n": bare_s_n,
        "C_cum": np.ascontiguousarray(C_cum), "Phi_X": Phi_X, "Phi_Xw": Phi_Xw,
        "Phi_P_proj": np.ascontiguousarray(Phi_P_proj),
        "Phi_P_eval": np.ascontiguousarray(Phi_P_eval),
        "L_pois_all": np.ascontiguousarray(L_pois_all),
        "h1_by_kap": h1_by_kap, "T_by_l": T_by_l,
        "x2c_max_rel_err": x2c_max_rel_err,
    }


def polar_retract(Y: np.ndarray) -> np.ndarray:
    G = Y.conj().T @ Y
    G = 0.5 * (G + G.conj().T)
    ev, U = np.linalg.eigh(G)
    return Y @ (U @ np.diag(1.0 / np.sqrt(np.maximum(ev, 1e-30))) @ U.conj().T)


def polar_unitary_align(A: np.ndarray) -> np.ndarray:
    """Closest unitary matrix U minimizing ||X_k U - X_ref||_F via SVD of A = X_k^H X_ref."""
    U, _, Vh = np.linalg.svd(A, full_matrices=False)
    return U @ Vh


def build_targeted_au_start(mesh: Dict[str, Any], tbl: Dict[str, Any], branch: str) -> np.ndarray:
    """
    Build clean 1-electron X2C eigen-frame starting point for Au (Z=79) in either:
      - '5d10_6s1': exact (s=11, p=24, d=30, f=14)
      - '5d9_6s2':  exact (s=12, p=24, d=29, f=14)
    """
    n_ch = tbl["n_ch"]
    n_rad = mesh["n_rad"]
    M = n_ch * n_rad
    target_l = {0: 11, 1: 24, 2: 30, 3: 14} if branch == "5d10_6s1" else {0: 12, 1: 24, 2: 29, 3: 14}
    cols = []
    for l_val in (0, 1, 2, 3):
        cand = []
        for c_idx, ch in enumerate(tbl["channels"]):
            if ch[1] != l_val:
                continue
            kap = ch[0]
            ev, U = np.linalg.eigh(mesh["h1_by_kap"][kap])
            for k_rad in range(min(8, n_rad)):
                cand.append((float(ev[k_rad]), c_idx, U[:, k_rad]))
        cand.sort(key=lambda t: t[0])
        for _, c_idx, vec in cand[:target_l[l_val]]:
            col = np.zeros((n_ch, n_rad), dtype=np.complex128)
            col[c_idx, :] = vec
            cols.append(col.ravel())
    X = np.stack(cols, axis=1)
    assert X.shape == (M, 79)
    return polar_retract(X)


# ---------------------------------------------------------------------------
# Strict Convergence Stiefel Solver (Hager-Zhang Approx-Wolfe L-BFGS + Grassmann DIIS)
# ---------------------------------------------------------------------------
def settle_atom_ks_strict(
    so_path: str,
    Z: int,
    N: int,
    c_light: float,
    nuclear_model: str,
    living_ks: bool = False,
    u_star: float = 1.822e21,
    fm_to_bohr: float = FM_TO_BOHR_CODATA,
    seed: int = 0,
    deg: int = 5,
    n_outer: int = 10,
    l_max: int = 3,
    max_iter: int = 800,
    tol: float = 1e-6,
    X_init_override: Optional[np.ndarray] = None,
    init_au_branch: Optional[str] = None,
    constrained_l_counts: Optional[Tuple[int, int, int, int]] = None,
    do_saddle_probe: bool = False,
    return_X: bool = False,
    R_rms_bohr_override: Optional[float] = None,
    edges_override: Optional[np.ndarray] = None,
) -> Dict[str, Any]:
    """
    Strict zero-plateau-cheating Riemannian Stiefel solver with:
      - Exact self-consistent fixed-displacement KS living electrostatics in C99,
      - Memory-32 Riemannian L-BFGS with Hager-Zhang approximate-Wolfe line search (immune to
        double-precision cancellation at |E| ~ 50,000 Ha for Z = 61..118!),
      - Safeguarded Pulay/Grassmann DIIS acceleration for near-degenerate open-shell f/d manifolds,
      - Optional exact l-block subspace constraint for bidirectional Au branch continuation,
      - Independent final occupied-space gradient re-evaluation (zero stale cache!).
    """
    t0 = time.perf_counter()
    lib = bind_ks_c99(so_path)
    tbl = lp95.get_spinor_tables(l_max)
    n_ch = tbl["n_ch"]
    K_vac = float(lib.c_clr_equil_K(R_LAT, 1.0))
    mesh = build_fem_mesh_clean(
        lib=lib, Z=Z, c_light=c_light, nuclear_model=nuclear_model,
        fm_to_bohr=fm_to_bohr, u_star=u_star, K_vac=K_vac, living_ks=living_ks,
        deg=deg, n_outer=n_outer, l_max=l_max,
        R_rms_bohr_override=R_rms_bohr_override, edges_override=edges_override,
    )
    n_rad, n_q = mesh["n_rad"], mesh["n_q"]
    M = n_ch * n_rad
    h1_all = np.ascontiguousarray(np.stack([mesh["h1_by_kap"][ch[0]] for ch in tbl["channels"]]))
    living_mode = 0 if (not living_ks) else (2 if nuclear_model == "ks_point_charge" else 1)

    # Exact spherical mean-field radial Fock preconditioner:
    #   H_loc^(kap) = h_1^(kap) + V_H^(0)(rho_e)  (7 tiny n_rad x n_rad symmetric blocks, ~0.3 ms!)
    # Purely local, zero orbital labels, zero virtual filling — dramatically cuts the 1s..6s/4f
    # Riemannian Hessian condition number from ~10^4 down to O(1)!
    ch_l = tbl["ch_l"]
    ch_kap = [ch[0] for ch in tbl["channels"]]
    unique_kaps = sorted(set(ch_kap))
    L0_pois = mesh["L_pois_all"][0]  # (n_p, n_p) lower Cholesky of k=0 radial Poisson operator

    # Initial fallback free-kinetic basis (used only before first density update if needed)
    T_ev, T_U = {}, {}
    c2 = c_light * c_light
    c4 = c2 * c2
    for l_val, T_l in mesh["T_by_l"].items():
        ev, U = np.linalg.eigh(T_l)
        ev_pos = np.maximum(ev, 0.0)
        T_ev[l_val] = np.sqrt(2.0 * c2 * ev_pos + c4) - c2
        T_U[l_val] = np.ascontiguousarray(U)

    Hloc_ev: Dict[int, np.ndarray] = {}
    Hloc_U: Dict[int, np.ndarray] = {}

    def update_spherical_fock_precond(rho_e_cur: np.ndarray) -> None:
        # Solve exact radial k=0 monopole Hartree potential V_H0(r_q) from current rho_e
        n_elem = mesh["n_elem"]
        n_gl = mesh["n_gl"]
        n_p = mesh["n_p"]
        rhs_p = np.zeros(n_p, dtype=np.float64)
        for e in range(n_elem):
            ps = int(mesh["p_start"][e])
            pc = int(mesh["p_cnt"][e])
            rhs_p[ps:ps + pc] += mesh["Phi_P_proj"][e, :pc, :] @ rho_e_cur[e * n_gl:(e + 1) * n_gl]
        # Solve L0 L0^T f_p = rhs_p (n_p ~ 60 -> 0.02 ms!)
        y_p = np.linalg.solve(L0_pois, rhs_p)
        f_p = np.linalg.solve(L0_pois.T, y_p)
        v_h0 = np.zeros(n_q, dtype=np.float64)
        for e in range(n_elem):
            ps = int(mesh["p_start"][e])
            pc = int(mesh["p_cnt"][e])
            v_h0[e * n_gl:(e + 1) * n_gl] = mesh["Phi_P_eval"][e, :, :pc] @ f_p[ps:ps + pc]
        V_H0_mat = (mesh["Phi_X"] * (mesh["w_q"] * v_h0)[:, None]).T @ mesh["Phi_X"]
        V_H0_mat = 0.5 * (V_H0_mat + V_H0_mat.T)
        for kap in unique_kaps:
            H_k = mesh["h1_by_kap"][kap] + V_H0_mat
            H_k = 0.5 * (H_k + H_k.T)
            ev_k, U_k = np.linalg.eigh(H_k)
            Hloc_ev[kap] = ev_k
            Hloc_U[kap] = np.ascontiguousarray(U_k)

    # Optional l-block masks & column slices for constrained branch continuation (Au 5d10 6s1 vs 5d9 6s2)
    l_col_slices: Optional[List[Tuple[int, slice, np.ndarray]]] = None
    if constrained_l_counts is not None:
        assert sum(constrained_l_counts) == N
        l_col_slices = []
        col0 = 0
        for l_val, cnt in enumerate(constrained_l_counts):
            ch_mask = np.array([c_i for c_i, lv in enumerate(ch_l) if lv == l_val], dtype=np.int64)
            l_col_slices.append((l_val, slice(col0, col0 + cnt), ch_mask))
            col0 += cnt

    def project_constraint_X(X_in: np.ndarray) -> np.ndarray:
        if l_col_slices is None:
            return polar_retract(X_in)
        X3 = X_in.reshape(n_ch, n_rad, N).copy()
        out3 = np.zeros_like(X3)
        for _, sl, ch_mask in l_col_slices:
            blk = X3[ch_mask, :, sl].reshape(len(ch_mask) * n_rad, sl.stop - sl.start)
            blk = polar_retract(blk)
            out3[ch_mask, :, sl] = blk.reshape(len(ch_mask), n_rad, sl.stop - sl.start)
        return out3.reshape(M, N)

    def project_constraint_grad(X_cur: np.ndarray, FX_cur: np.ndarray) -> np.ndarray:
        if l_col_slices is None:
            return FX_cur - X_cur @ (X_cur.conj().T @ FX_cur)
        X3 = X_cur.reshape(n_ch, n_rad, N)
        F3 = FX_cur.reshape(n_ch, n_rad, N)
        G3 = np.zeros_like(F3)
        for _, sl, ch_mask in l_col_slices:
            Xb = X3[ch_mask, :, sl].reshape(len(ch_mask) * n_rad, sl.stop - sl.start)
            Fb = F3[ch_mask, :, sl].reshape(len(ch_mask) * n_rad, sl.stop - sl.start)
            Gb = Fb - Xb @ (Xb.conj().T @ Fb)
            G3[ch_mask, :, sl] = Gb.reshape(len(ch_mask), n_rad, sl.stop - sl.start)
        return G3.reshape(M, N)

    def project_constraint_vec(X_cur: np.ndarray, V_in: np.ndarray) -> np.ndarray:
        if l_col_slices is None:
            return V_in - X_cur @ (X_cur.conj().T @ V_in)
        X3 = X_cur.reshape(n_ch, n_rad, N)
        V3 = V_in.reshape(n_ch, n_rad, N)
        P3 = np.zeros_like(V3)
        for _, sl, ch_mask in l_col_slices:
            Xb = X3[ch_mask, :, sl].reshape(len(ch_mask) * n_rad, sl.stop - sl.start)
            Vb = V3[ch_mask, :, sl].reshape(len(ch_mask) * n_rad, sl.stop - sl.start)
            Pb = Vb - Xb @ (Xb.conj().T @ Vb)
            P3[ch_mask, :, sl] = Pb.reshape(len(ch_mask), n_rad, sl.stop - sl.start)
        return P3.reshape(M, N)

    ws = lib.ghf_ws_create(n_ch, n_rad, N, n_q, mesh["n_p"], mesh["n_gl"])
    c_dp, c_ip = ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int)
    dummy_ddk = np.zeros(n_q, dtype=np.float64)

    def eval_state(X_cur: np.ndarray):
        Xc = np.ascontiguousarray(X_cur.reshape(n_ch, n_rad, N), np.complex128)
        FX = np.zeros_like(Xc)
        en = np.zeros(6, dtype=np.float64)
        rho_e = np.zeros(n_q, dtype=np.float64)
        s_q = np.zeros(n_q, dtype=np.float64)
        delta_q = np.zeros(n_q, dtype=np.float64)
        lib.ghf_fock_and_energy(
            ws, 0, 1, mesh["bw_p"], mesh["n_elem"],
            mesh["p_start"].ctypes.data_as(c_ip), mesh["p_cnt"].ctypes.data_as(c_ip),
            mesh["Phi_X"].ctypes.data_as(c_dp), mesh["Phi_Xw"].ctypes.data_as(c_dp),
            mesh["Phi_P_proj"].ctypes.data_as(c_dp), mesh["Phi_P_eval"].ctypes.data_as(c_dp),
            mesh["p_stride"], mesh["L_pois_all"].ctypes.data_as(c_dp), h1_all.ctypes.data_as(c_dp),
            len(tbl["pair_k"]), tbl["pair_k"].ctypes.data_as(c_ip), tbl["pair_m"].ctypes.data_as(c_ip),
            tbl["pair_off"].ctypes.data_as(c_ip), tbl["g_c1"].ctypes.data_as(c_ip),
            tbl["g_c2"].ctypes.data_as(c_ip), tbl["g_val"].ctypes.data_as(c_dp),
            tbl["ch_w_up"].ctypes.data_as(c_dp), tbl["ch_w_dn"].ctypes.data_as(c_dp),
            len(tbl["sp_c1"]), tbl["sp_c1"].ctypes.data_as(c_ip),
            tbl["sp_c2"].ctypes.data_as(c_ip), tbl["sp_w_up_off"].ctypes.data_as(c_dp),
            0.0, len(tbl["dip_val"]), tbl["dip_c1"].ctypes.data_as(c_ip),
            tbl["dip_c2"].ctypes.data_as(c_ip), tbl["dip_val"].ctypes.data_as(c_dp),
            int(living_mode), R_LAT, float(u_star), K_vac,
            mesh["r_q"].ctypes.data_as(c_dp), mesh["w_q"].ctypes.data_as(c_dp),
            mesh["Q_nuc"].ctypes.data_as(c_dp), mesh["bare_delta_n"].ctypes.data_as(c_dp),
            mesh["bare_s_n"].ctypes.data_as(c_dp), mesh["C_cum"].ctypes.data_as(c_dp),
            dummy_ddk.ctypes.data_as(c_dp),
            Xc.ctypes.data_as(c_dp), FX.ctypes.data_as(c_dp), en.ctypes.data_as(c_dp),
            rho_e.ctypes.data_as(c_dp), s_q.ctypes.data_as(c_dp), delta_q.ctypes.data_as(c_dp),
        )
        return en, FX.reshape(M, N), rho_e, s_q, delta_q

    def apply_precond(Q_mat: np.ndarray, sigmas: np.ndarray) -> np.ndarray:
        Q3 = Q_mat.reshape(n_ch, n_rad, N)
        out = np.empty_like(Q3)
        for c_i in range(n_ch):
            lv = ch_l[c_i]
            U = T_U[lv]
            tmp = U.T @ Q3[c_i]
            tmp /= (T_ev[lv][:, None] + sigmas[None, :])
            out[c_i] = U @ tmp
        return out.reshape(M, N)

    def apply_spherical_fock_precond(Q_mat: np.ndarray, eps_cur: np.ndarray, delta_shift: float) -> np.ndarray:
        """SPD level-shifted spherical Fock Riemannian preconditioner: (sqrt((lam_i - eps_a)^2 + d^2))^{-1}."""
        Q3 = Q_mat.reshape(n_ch, n_rad, N)
        out = np.empty_like(Q3)
        d2 = delta_shift * delta_shift
        for c_i in range(n_ch):
            kap = ch_kap[c_i]
            U = Hloc_U[kap]
            ev_k = Hloc_ev[kap]
            tmp = U.T @ Q3[c_i]
            diff = ev_k[:, None] - eps_cur[None, :]
            denom = np.sqrt(diff * diff + d2)
            tmp /= denom
            out[c_i] = U @ tmp
        return out.reshape(M, N)

    def apply_block_schur(Q_mat: np.ndarray, X_cur: np.ndarray, sigma_scalar: float) -> np.ndarray:
        sig_vec = np.full(N, sigma_scalar, dtype=np.float64)
        AQ = apply_precond(Q_mat, sig_vec)
        AX = apply_precond(X_cur, sig_vec)
        Cm = X_cur.conj().T @ AX
        Cm = 0.5 * (Cm + Cm.conj().T)
        out = AQ - AX @ np.linalg.solve(Cm, X_cur.conj().T @ AQ)
        return project_constraint_vec(X_cur, out)

    def canonicalize(X_cur: np.ndarray, FX_cur: np.ndarray):
        if l_col_slices is None:
            Fo = X_cur.conj().T @ FX_cur
            Fo = 0.5 * (Fo + Fo.conj().T)
            eps_c, U = np.linalg.eigh(Fo)
            return X_cur @ U, FX_cur @ U, eps_c, U
        # Block-canonicalize inside each l-block separately so l-slices never mix!
        X_out = X_cur.copy()
        FX_out = FX_cur.copy()
        eps_out = np.zeros(N, dtype=np.float64)
        U_full = np.eye(N, dtype=np.complex128)
        for _, sl, _ in l_col_slices:
            Xb = X_cur[:, sl]
            Fb = FX_cur[:, sl]
            Fo = Xb.conj().T @ Fb
            Fo = 0.5 * (Fo + Fo.conj().T)
            ev_b, U_b = np.linalg.eigh(Fo)
            X_out[:, sl] = Xb @ U_b
            FX_out[:, sl] = Fb @ U_b
            eps_out[sl] = ev_b
            U_full[sl, sl] = U_b
        return X_out, FX_out, eps_out, U_full

    if X_init_override is not None:
        X = project_constraint_X(X_init_override)
    elif init_au_branch is not None:
        X = project_constraint_X(build_targeted_au_start(mesh, tbl, init_au_branch))
    else:
        rng = np.random.default_rng(seed * 100003 + Z * 997 + N * 31)
        X = project_constraint_X(rng.standard_normal((M, N)) + 1j * rng.standard_normal((M, N)))

    en, FX, rho_e, s_q, delta_q = eval_state(X)
    X, FX, eps, _ = canonicalize(X, FX)
    update_spherical_fock_precond(rho_e)
    G = project_constraint_grad(X, FX)
    res = float(np.linalg.norm(G))
    n_evals = 1

    S_h: List[np.ndarray] = []
    Y_h: List[np.ndarray] = []
    R_h: List[float] = []
    diis_X: List[np.ndarray] = []
    diis_G: List[np.ndarray] = []
    m_lbfgs = 24
    is_targeted = (X_init_override is not None) or (init_au_branch is not None)
    in_lbfgs = is_targeted
    neg_reset = is_targeted
    term_reason = "max_iter"
    it_done = 0

    for it in range(1, max_iter + 1):
        if res < tol:
            term_reason = "strict_tol"
            break
        it_done = it
        has_pos_eps = (float(np.max(eps)) > 2.0)
        if (not has_pos_eps) and (not neg_reset):
            neg_reset = True
            S_h.clear(); Y_h.clear(); R_h.clear()
            update_spherical_fock_precond(rho_e)
        elif it % 20 == 0 and res > 1e-4:
            update_spherical_fock_precond(rho_e)

        # Safeguarded Pulay/Grassmann DIIS trial every 5 iterations once res < 5e-2!
        if in_lbfgs and res < 5e-2 and len(diis_X) >= 3 and (it % 5 == 0):
            # Align all stored DIIS frames to current X gauge via polar_unitary_align!
            m_d = len(diis_X)
            X_al = []
            G_al = []
            for Xk, Gk in zip(diis_X, diis_G):
                Uk = polar_unitary_align(Xk.conj().T @ X)
                X_al.append(Xk @ Uk)
                G_al.append(Gk @ Uk)
            B = np.zeros((m_d + 1, m_d + 1), dtype=np.float64)
            for i_d in range(m_d):
                for j_d in range(i_d, m_d):
                    v = float(np.real(np.vdot(G_al[i_d], G_al[j_d])))
                    B[i_d, j_d] = v; B[j_d, i_d] = v
            B[:m_d, m_d] = -1.0; B[m_d, :m_d] = -1.0
            rhs_d = np.zeros(m_d + 1, dtype=np.float64); rhs_d[m_d] = -1.0
            try:
                # Tiny Tikhonov diagonal regularization for ill-conditioned DIIS basis
                scale_B = max(1e-24, float(np.max(np.abs(np.diag(B[:m_d, :m_d])))))
                B_reg = B.copy()
                for i_d in range(m_d):
                    B_reg[i_d, i_d] += 1e-10 * scale_B
                coeff = np.linalg.solve(B_reg, rhs_d)[:m_d]
                if np.all(np.isfinite(coeff)) and float(np.max(np.abs(coeff))) < 20.0:
                    X_mix = sum(float(coeff[k_d]) * X_al[k_d] for k_d in range(m_d))
                    X_diis = project_constraint_X(X_mix)
                    en_d, FX_d, rho_d, s_d, del_d = eval_state(X_diis)
                    n_evals += 1
                    G_d = project_constraint_grad(X_diis, FX_d)
                    res_d = float(np.linalg.norm(G_d))
                    # Accept DIIS step only if residual drops cleanly AND energy does not rise significantly!
                    if res_d < 0.90 * res and en_d[4] <= en[4] + 1e-10 * max(1.0, abs(en[4])):
                        X_new, FX_new, eps_new, U = canonicalize(X_diis, FX_d)
                        G_new = G_d @ U
                        X, FX, eps, G, en, rho_e, s_q, delta_q = X_new, FX_new, eps_new, G_new, en_d, rho_d, s_d, del_d
                        res = res_d
                        S_h.clear(); Y_h.clear(); R_h.clear()
                        diis_X.append(X.copy()); diis_G.append(G.copy())
                        diis_X = diis_X[-8:]; diis_G = diis_G[-8:]
                        continue
            except np.linalg.LinAlgError:
                pass

        # Compute Riemannian search direction D
        if (not is_targeted) and it <= 3 and has_pos_eps:
            D = -apply_block_schur(G, X, max(1.0, 0.05 * Z * Z))
            slope = 2.0 * float(np.real(np.vdot(G, D)))
            max_col = float(np.max(np.linalg.norm(D, axis=0)))
            step = min(1.0, 2.0 / max(max_col, 1e-12))
        else:
            if not in_lbfgs:
                in_lbfgs = True
                S_h.clear(); Y_h.clear(); R_h.clear()
            q_vec = G.copy()
            k_len = len(S_h)
            alphas = [0.0] * k_len
            for j in range(k_len - 1, -1, -1):
                a_j = R_h[j] * float(np.real(np.vdot(S_h[j], q_vec)))
                alphas[j] = a_j
                q_vec = q_vec - a_j * Y_h[j]
            pre_shift = 0.04 if res < 1e-2 else 0.15
            if has_pos_eps:
                r_vec = apply_block_schur(q_vec, X, max(1.0, 0.02 * Z * Z))
            else:
                r_vec = apply_spherical_fock_precond(q_vec, eps, pre_shift)
                r_vec = project_constraint_vec(X, r_vec)
            for j in range(k_len):
                b_j = R_h[j] * float(np.real(np.vdot(Y_h[j], r_vec)))
                r_vec = r_vec + (alphas[j] - b_j) * S_h[j]
            D = -project_constraint_vec(X, r_vec)
            slope = 2.0 * float(np.real(np.vdot(G, D)))
            if slope >= -1e-18 * (res * res):
                S_h.clear(); Y_h.clear(); R_h.clear()
                if has_pos_eps:
                    D = -apply_block_schur(G, X, max(1.0, 0.02 * Z * Z))
                else:
                    D = -project_constraint_vec(X, apply_spherical_fock_precond(G, eps, pre_shift))
                slope = 2.0 * float(np.real(np.vdot(G, D)))
            max_col = float(np.max(np.linalg.norm(D, axis=0)))
            step = min(1.0, 1.8 / max(max_col, 1e-12))

        E_old = float(en[4])
        # Hager-Zhang Approximate-Wolfe line search:
        # When |E_try - E_old| enters floating-point cancellation floor (~1e-12 * |E_old| for Z > 60!),
        # switch cleanly to exact directional gradient curvature (which retains full 16-digit precision!).
        e_floor = 2.0e-12 * max(1.0, abs(E_old))
        accepted = False
        for _ in range(20):
            X_try = project_constraint_X(X + step * D)
            en_try, FX_try, rho_try, s_try, del_try = eval_state(X_try)
            n_evals += 1
            E_t = float(en_try[4])
            G_try = project_constraint_grad(X_try, FX_try)
            # Standard Armijo sufficient decrease
            if E_t <= E_old + 1e-4 * step * slope:
                accepted = True
                break
            # Approximate-Wolfe criterion at floating-point floor (Hager & Zhang 2006)!
            if E_t <= E_old + e_floor:
                D_trans = project_constraint_vec(X_try, D)
                slope_try = 2.0 * float(np.real(np.vdot(G_try, D_trans)))
                res_try = float(np.linalg.norm(G_try))
                if (slope_try >= 0.9 * slope and slope_try <= -0.5 * slope) or (res_try < 0.98 * res):
                    accepted = True
                    break
            step *= 0.45

        if not accepted:
            S_h.clear(); Y_h.clear(); R_h.clear()
            D = -project_constraint_vec(X, apply_precond(G, np.maximum(0.35, np.abs(eps) + 0.35)))
            slope = 2.0 * float(np.real(np.vdot(G, D)))
            max_col = float(np.max(np.linalg.norm(D, axis=0)))
            step = min(0.5, 1.0 / max(max_col, 1e-12))
            for _ in range(20):
                X_try = project_constraint_X(X + step * D)
                en_try, FX_try, rho_try, s_try, del_try = eval_state(X_try)
                n_evals += 1
                G_try = project_constraint_grad(X_try, FX_try)
                res_try = float(np.linalg.norm(G_try))
                if en_try[4] <= E_old + e_floor and (en_try[4] <= E_old or res_try < res):
                    accepted = True
                    break
                step *= 0.4
            if not accepted:
                term_reason = "line_search_stalled"
                break

        s_vec = project_constraint_vec(X_try, X_try - X)
        y_vec = G_try - project_constraint_vec(X_try, G)
        sy = float(np.real(np.vdot(s_vec, y_vec)))

        # Only re-canonicalize occupied gauge every 8 iterations (saves ~40% matmul overhead
        # in L-BFGS history transport while keeping diagonal Rayleigh eps accurate!).
        if it % 8 == 0 or has_pos_eps:
            X_new, FX_new, eps_new, U = canonicalize(X_try, FX_try)
            G_new = G_try @ U
            if in_lbfgs:
                nS, nY, nR = [], [], []
                for s_h, y_h in zip(S_h, Y_h):
                    st = project_constraint_vec(X_new, s_h @ U)
                    yt = project_constraint_vec(X_new, y_h @ U)
                    syt = float(np.real(np.vdot(st, yt)))
                    if syt > 1e-14 * np.linalg.norm(st) * np.linalg.norm(yt):
                        nS.append(st); nY.append(yt); nR.append(1.0 / syt)
                if sy > 1e-13 * np.linalg.norm(s_vec) * np.linalg.norm(y_vec):
                    nS.append(s_vec @ U); nY.append(y_vec @ U); nR.append(1.0 / sy)
                S_h, Y_h, R_h = nS[-m_lbfgs:], nY[-m_lbfgs:], nR[-m_lbfgs:]
        else:
            X_new, FX_new, G_new = X_try, FX_try, G_try
            eps_new = np.real(np.sum(X_new.conj() * FX_new, axis=0))
            if in_lbfgs:
                # Transport only newest pair directly; project existing pairs cheaply without U rotate
                if sy > 1e-13 * np.linalg.norm(s_vec) * np.linalg.norm(y_vec):
                    S_h.append(s_vec); Y_h.append(y_vec); R_h.append(1.0 / sy)
                    S_h, Y_h, R_h = S_h[-m_lbfgs:], Y_h[-m_lbfgs:], R_h[-m_lbfgs:]

        X, FX, eps, G, en, rho_e, s_q, delta_q = X_new, FX_new, eps_new, G_new, en_try, rho_try, s_try, del_try
        res = float(np.linalg.norm(G))
        if in_lbfgs and res < 0.2:
            diis_X.append(X.copy()); diis_G.append(G.copy())
            diis_X = diis_X[-8:]; diis_G = diis_G[-8:]

    # Independent fresh final evaluation (zero stale state!)
    en, FX, rho_e, s_q, delta_q = eval_state(X)
    G_unconstrained = FX - X @ (X.conj().T @ FX)
    G_final = project_constraint_grad(X, FX)
    res_final = float(np.linalg.norm(G_final))
    res_unconstrained = float(np.linalg.norm(G_unconstrained))
    orth_err = float(np.linalg.norm(X.conj().T @ X - np.eye(N)))

    # Compute exact occ_l and j/kappa-resolved occupancies!
    X3 = X.reshape(n_ch, n_rad, N)
    occ_l = [0.0] * (l_max + 1)
    occ_by_kap: Dict[str, float] = {}
    for c_i, ch in enumerate(tbl["channels"]):
        val = float(np.sum(np.abs(X3[c_i]) ** 2))
        occ_l[ch[1]] += val
        k_lbl = f"kap_{ch[0]}"
        occ_by_kap[k_lbl] = occ_by_kap.get(k_lbl, 0.0) + val

    # Optional local intra-subspace probe + targeted unconstrained release probe (Gate C04/C05 P1-4!)
    saddle_min_dE = None
    saddle_stable = None
    unconstrained_release_min_dE = None
    unconstrained_locally_stationary = bool(res_unconstrained < 1e-5)
    if do_saddle_probe:
        rng_s = np.random.default_rng(seed * 7919 + Z * 257 + 31)
        E_base = float(en[4])
        min_dE = 0.0
        for _ in range(4):
            H_r = rng_s.standard_normal((M, N)) + 1j * rng_s.standard_normal((M, N))
            H_r = project_constraint_vec(X, H_r)
            H_r = project_constraint_vec(X, apply_precond(H_r, np.full(N, 1.0)))
            H_r /= max(float(np.linalg.norm(H_r)), 1e-12)
            for amp in (1e-3, -1e-3, 5e-3):
                en_s, _, _, _, _ = eval_state(project_constraint_X(X + amp * H_r))
                dE_s = float(en_s[4]) - E_base
                if dE_s < min_dE:
                    min_dE = dE_s
        saddle_min_dE = min_dE
        saddle_stable = bool(min_dE >= -1e-6)
        # If l-block constrained, explicitly release the constraint along -G_unconstrained
        # (targeted occupied-virtual transfer direction!) to diagnose whether the branch is an
        # unconstrained stationary basin or rolls downhill when constraints are lifted.
        if l_col_slices is not None and res_unconstrained > 1e-12:
            dir_u = -G_unconstrained / res_unconstrained
            min_du = 0.0
            for amp_u in (1e-4, 1e-3, 5e-3):
                en_u, _, _, _, _ = eval_state(polar_retract(X + amp_u * dir_u))
                du_val = float(en_u[4]) - E_base
                if du_val < min_du:
                    min_du = du_val
            unconstrained_release_min_dE = min_du

    lib.ghf_ws_free(ws)
    K_min = float(K_vac + np.min(delta_q)) if living_ks else K_vac
    K_max = float(K_vac + np.max(delta_q)) if living_ks else K_vac
    out: Dict[str, Any] = {
        "Z": Z, "symbol": lp95.SYM_BY_Z.get(Z, f"Z{Z}"), "N": N,
        "c_light": c_light, "nuclear_model": nuclear_model, "R_rms_bohr": mesh["R_rms"],
        "living_ks": living_ks, "living_mode": living_mode, "u_star": float(u_star),
        "seed": seed, "deg": deg, "E_tot": float(en[4]),
        "E1": float(en[0]), "EJ": float(en[1]), "EK": float(en[2]),
        "dU_ks_net": float(en[3]), "s_max": float(en[5]),
        "K_vac": K_vac, "K_min": K_min, "K_max": K_max,
        "n_below_Kvac": int(np.sum(delta_q < -1e-14)) if living_ks else 0,
        "res": res_final, "res_unconstrained": res_unconstrained,
        "strict_converged": bool(res_final < 1e-6),
        "strict_tol_reached": bool(res_final < tol),
        "legacy_g02_converged": bool(res_final < 1e-3),
        "termination_reason": term_reason,
        "iters": it_done, "evals": n_evals, "orth_err": orth_err,
        "occ_l": [float(v) for v in occ_l],
        "occ_by_kap": occ_by_kap,
        "x2c_max_rel_err": mesh["x2c_max_rel_err"],
        "intra_subspace_probe_min_dE": saddle_min_dE, "intra_subspace_probe_ok": saddle_stable,
        "unconstrained_release_min_dE": unconstrained_release_min_dE,
        "unconstrained_locally_stationary": unconstrained_locally_stationary,
        "elapsed_s": float(time.perf_counter() - t0),
    }
    if return_X:
        out["X_final"] = X
        out["mesh"] = mesh
    return out


def _worker_ks(kw: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    return settle_atom_ks_strict(**kw)


def _worker_au_chain(kw: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    """Run one directional constrained Au continuation chain (forward or backward) inside a worker."""
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    so_path = kw["so_path"]
    alpha_seq = kw["alpha_seq"]
    arm_tag = kw["arm_tag"]
    liv = kw["liv"]
    br_name = kw["br_name"]
    l_cnts = kw["l_cnts"]
    au_nuc_model = kw["au_nuc_model"]
    do_saddle = kw["do_saddle"]
    edges_override = kw.get("edges_override", None)
    out_by_id: Dict[str, Dict[str, Any]] = {}
    X_prev = None
    for entry in alpha_seq:
        c_val = entry["c_light"]
        sc = compute_unit_scales(c_val, arm_tag)
        r = settle_atom_ks_strict(
            so_path, 79, 79, c_val, au_nuc_model, living_ks=liv,
            u_star=sc["u_star_r23"], fm_to_bohr=sc["fm_to_bohr"], max_iter=600, tol=1e-7,
            X_init_override=X_prev,
            init_au_branch=(br_name if X_prev is None else None),
            constrained_l_counts=l_cnts, do_saddle_probe=do_saddle, return_X=True,
            edges_override=edges_override,
        )
        X_prev = r.pop("X_final")
        r.pop("mesh", None)
        out_by_id[entry["id"]] = r
    return out_by_id


# ---------------------------------------------------------------------------
# Gate C03: C99 Hankel Bessel vs mpmath + Exact Tangent FD Checks (Modes 0, 1, 2)
# ---------------------------------------------------------------------------
def run_c03_kernel_and_fd_selftests(so_path: str) -> Dict[str, Any]:
    lib = bind_ks_c99(so_path)
    K_vac = float(lib.c_clr_equil_K(R_LAT, 1.0))

    # 1. C99 18-term Hankel Bessel validation vs 50-digit mpmath across K = 100, 1e3, 1e6, 1e12
    mp.mp.dps = 50
    max_bessel_err = 0.0
    for K_val in (100.0, 1e3, 1e6, 1e12):
        for nu in (0, 1):
            x_v = K_val if nu == 0 else 2.0 * K_val
            if x_v <= 1e5:
                ref = float(mp.besseli(nu + 1, mp.mpf(x_v)) / mp.besseli(nu, mp.mpf(x_v)))
            else:
                x_mp = mp.mpf(x_v)
                nm, dn, an, ad = mp.mpf(1), mp.mpf(1), mp.mpf(1), mp.mpf(1)
                for m in range(1, 30):
                    an *= (4 * (nu + 1) ** 2 - (2 * m - 1) ** 2) / (8 * m)
                    ad *= (4 * nu ** 2 - (2 * m - 1) ** 2) / (8 * m)
                    sg = mp.mpf(-1) if (m % 2) else mp.mpf(1)
                    ix = x_mp ** (-m)
                    nm += sg * an * ix; dn += sg * ad * ix
                ref = float(nm / dn)
            got = float(lib.c_bessel_i_ratio(nu, x_v))
            max_bessel_err = max(max_bessel_err, abs(got - ref) / abs(ref))

    # 2. Exact C99 tangent FD checks for:
    #    (a) Frozen (mode 0),
    #    (b) Living KS finite nucleus at physical u_* AND high-field stress u_* = 1e5 (mode 1),
    #    (c) Living KS-regularized point charge without double-counting at stress u_* = 1e6 (mode 2)!
    tbl = lp95.get_spinor_tables(3)
    n_ch = tbl["n_ch"]
    sc2 = compute_unit_scales(FLAGSHIP_C, "arm2_fixed_me_cphys2")
    fd_results = {}
    c_dp, c_ip = ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int)

    for tag, nmod, liv, u_s in [
        ("frozen_packing", "packing_B2Z_zero_fit", False, sc2["u_star_r23"]),
        ("living_ks_physical", "packing_B2Z_zero_fit", True, sc2["u_star_r23"]),
        ("living_ks_stress_u1e5", "packing_B2Z_zero_fit", True, 1.0e5),
        ("living_ks_point_non_dc_u1e6", "ks_point_charge", True, 1.0e6),
    ]:
        Z_t, N_t = 6, 6
        mesh = build_fem_mesh_clean(
            lib=lib, Z=Z_t, c_light=FLAGSHIP_C, nuclear_model=nmod,
            fm_to_bohr=sc2["fm_to_bohr"], u_star=u_s, K_vac=K_vac, living_ks=liv,
        )
        n_rad, n_q = mesh["n_rad"], mesh["n_q"]
        M = n_ch * n_rad
        h1_all = np.ascontiguousarray(np.stack([mesh["h1_by_kap"][ch[0]] for ch in tbl["channels"]]))
        liv_mode = 0 if (not liv) else (2 if nmod == "ks_point_charge" else 1)
        ws = lib.ghf_ws_create(n_ch, n_rad, N_t, n_q, mesh["n_p"], mesh["n_gl"])
        dummy_ddk = np.zeros(n_q, dtype=np.float64)

        def eval_fd(Xm):
            Xc = np.ascontiguousarray(Xm.reshape(n_ch, n_rad, N_t), np.complex128)
            FX = np.zeros_like(Xc); en = np.zeros(6); rho = np.zeros(n_q); sq = np.zeros(n_q); dq = np.zeros(n_q)
            lib.ghf_fock_and_energy(
                ws, 0, 1, mesh["bw_p"], mesh["n_elem"],
                mesh["p_start"].ctypes.data_as(c_ip), mesh["p_cnt"].ctypes.data_as(c_ip),
                mesh["Phi_X"].ctypes.data_as(c_dp), mesh["Phi_Xw"].ctypes.data_as(c_dp),
                mesh["Phi_P_proj"].ctypes.data_as(c_dp), mesh["Phi_P_eval"].ctypes.data_as(c_dp),
                mesh["p_stride"], mesh["L_pois_all"].ctypes.data_as(c_dp), h1_all.ctypes.data_as(c_dp),
                len(tbl["pair_k"]), tbl["pair_k"].ctypes.data_as(c_ip), tbl["pair_m"].ctypes.data_as(c_ip),
                tbl["pair_off"].ctypes.data_as(c_ip), tbl["g_c1"].ctypes.data_as(c_ip),
                tbl["g_c2"].ctypes.data_as(c_ip), tbl["g_val"].ctypes.data_as(c_dp),
                tbl["ch_w_up"].ctypes.data_as(c_dp), tbl["ch_w_dn"].ctypes.data_as(c_dp),
                len(tbl["sp_c1"]), tbl["sp_c1"].ctypes.data_as(c_ip),
                tbl["sp_c2"].ctypes.data_as(c_ip), tbl["sp_w_up_off"].ctypes.data_as(c_dp),
                0.0, len(tbl["dip_val"]), tbl["dip_c1"].ctypes.data_as(c_ip),
                tbl["dip_c2"].ctypes.data_as(c_ip), tbl["dip_val"].ctypes.data_as(c_dp),
                int(liv_mode), R_LAT, float(u_s), K_vac,
                mesh["r_q"].ctypes.data_as(c_dp), mesh["w_q"].ctypes.data_as(c_dp),
                mesh["Q_nuc"].ctypes.data_as(c_dp), mesh["bare_delta_n"].ctypes.data_as(c_dp),
                mesh["bare_s_n"].ctypes.data_as(c_dp), mesh["C_cum"].ctypes.data_as(c_dp),
                dummy_ddk.ctypes.data_as(c_dp),
                Xc.ctypes.data_as(c_dp), FX.ctypes.data_as(c_dp), en.ctypes.data_as(c_dp),
                rho.ctypes.data_as(c_dp), sq.ctypes.data_as(c_dp), dq.ctypes.data_as(c_dp),
            )
            return en, FX.reshape(M, N_t), dq

        rng = np.random.default_rng(98031)
        X0 = polar_retract(rng.standard_normal((M, N_t)) + 1j * rng.standard_normal((M, N_t)))
        H_raw = rng.standard_normal((M, N_t)) + 1j * rng.standard_normal((M, N_t))
        D = H_raw - X0 @ (0.5 * (X0.conj().T @ H_raw + H_raw.conj().T @ X0))
        D /= float(np.linalg.norm(D))
        en0, FX0, dq0 = eval_fd(X0)
        eps_fd = 1e-5
        enp, _, _ = eval_fd(polar_retract(X0 + eps_fd * D))
        enm, _, _ = eval_fd(polar_retract(X0 - eps_fd * D))
        dE_fd = float((enp[4] - enm[4]) / (2.0 * eps_fd))
        dE_an = 2.0 * float(np.real(np.vdot(FX0, D)))
        rel_err = abs(dE_fd - dE_an) / max(1e-12, abs(dE_fd))
        lib.ghf_ws_free(ws)
        fd_results[tag] = {
            "dE_fd": dE_fd, "dE_an": dE_an, "rel_err": rel_err,
            "dU_ks_net": float(en0[3]), "K_min": float(K_vac + np.min(dq0)) if liv else K_vac,
            "K_max": float(K_vac + np.max(dq0)) if liv else K_vac,
        }

    # 3. P1-2 exact zero-density projected Fock linear-operator check at Z=118:
    # Verifies ZERO spurious O(rho_e) quadrature-mismatch linear potential in living_mode == 2!
    mesh118 = build_fem_mesh_clean(
        lib=lib, Z=118, c_light=FLAGSHIP_C, nuclear_model="ks_point_charge",
        fm_to_bohr=sc2["fm_to_bohr"], u_star=sc2["u_star_r23"], K_vac=K_vac, living_ks=True,
    )
    n_rad118, n_q118 = mesh118["n_rad"], mesh118["n_q"]
    h1_118 = np.ascontiguousarray(np.stack([mesh118["h1_by_kap"][ch[0]] for ch in tbl["channels"]]))
    ws118 = lib.ghf_ws_create(n_ch, n_rad118, 1, n_q118, mesh118["n_p"], mesh118["n_gl"])
    amp_z = 1e-7
    X_tiny = np.zeros((n_ch, n_rad118, 1), dtype=np.complex128)
    X_tiny[0, 0, 0] = amp_z
    FX_m2 = np.zeros_like(X_tiny); en_m2 = np.zeros(6)
    FX_m0 = np.zeros_like(X_tiny); en_m0 = np.zeros(6)
    rho_m2 = np.zeros(n_q118); sq_m2 = np.zeros(n_q118); dq_m2 = np.zeros(n_q118)
    ddk_118 = np.zeros(n_q118, dtype=np.float64)
    for lm_chk, FX_chk, en_chk in ((2, FX_m2, en_m2), (0, FX_m0, en_m0)):
        lib.ghf_fock_and_energy(
            ws118, 0, 1, mesh118["bw_p"], mesh118["n_elem"],
            mesh118["p_start"].ctypes.data_as(c_ip), mesh118["p_cnt"].ctypes.data_as(c_ip),
            mesh118["Phi_X"].ctypes.data_as(c_dp), mesh118["Phi_Xw"].ctypes.data_as(c_dp),
            mesh118["Phi_P_proj"].ctypes.data_as(c_dp), mesh118["Phi_P_eval"].ctypes.data_as(c_dp),
            mesh118["p_stride"], mesh118["L_pois_all"].ctypes.data_as(c_dp), h1_118.ctypes.data_as(c_dp),
            len(tbl["pair_k"]), tbl["pair_k"].ctypes.data_as(c_ip), tbl["pair_m"].ctypes.data_as(c_ip),
            tbl["pair_off"].ctypes.data_as(c_ip), tbl["g_c1"].ctypes.data_as(c_ip),
            tbl["g_c2"].ctypes.data_as(c_ip), tbl["g_val"].ctypes.data_as(c_dp),
            tbl["ch_w_up"].ctypes.data_as(c_dp), tbl["ch_w_dn"].ctypes.data_as(c_dp),
            len(tbl["sp_c1"]), tbl["sp_c1"].ctypes.data_as(c_ip),
            tbl["sp_c2"].ctypes.data_as(c_ip), tbl["sp_w_up_off"].ctypes.data_as(c_dp),
            0.0, len(tbl["dip_val"]), tbl["dip_c1"].ctypes.data_as(c_ip),
            tbl["dip_c2"].ctypes.data_as(c_ip), tbl["dip_val"].ctypes.data_as(c_dp),
            lm_chk, R_LAT, float(sc2["u_star_r23"]), K_vac,
            mesh118["r_q"].ctypes.data_as(c_dp), mesh118["w_q"].ctypes.data_as(c_dp),
            mesh118["Q_nuc"].ctypes.data_as(c_dp), mesh118["bare_delta_n"].ctypes.data_as(c_dp),
            mesh118["bare_s_n"].ctypes.data_as(c_dp), mesh118["C_cum"].ctypes.data_as(c_dp),
            ddk_118.ctypes.data_as(c_dp),
            X_tiny.ctypes.data_as(c_dp), FX_chk.ctypes.data_as(c_dp), en_chk.ctypes.data_as(c_dp),
            rho_m2.ctypes.data_as(c_dp), sq_m2.ctypes.data_as(c_dp), dq_m2.ctypes.data_as(c_dp),
        )
    z118_zero_density_linear_res = float(np.linalg.norm(FX_m2 - FX_m0) / amp_z)
    lib.ghf_ws_free(ws118)

    # 4. Actual Hydrogen (Z=1, N=1) mode-2 vs frozen bare-point comparison at physical u_* AND stress u_* = 1e6!
    r_h_m2_phys = settle_atom_ks_strict(so_path, Z=1, N=1, c_light=FLAGSHIP_C, nuclear_model="ks_point_charge",
                                        living_ks=True, u_star=sc2["u_star_r23"], fm_to_bohr=sc2["fm_to_bohr"], tol=1e-9)
    r_h_frz_phys = settle_atom_ks_strict(so_path, Z=1, N=1, c_light=FLAGSHIP_C, nuclear_model="ks_point_charge",
                                         living_ks=False, u_star=sc2["u_star_r23"], fm_to_bohr=sc2["fm_to_bohr"], tol=1e-9)
    r_h_m2_stress = settle_atom_ks_strict(so_path, Z=1, N=1, c_light=FLAGSHIP_C, nuclear_model="ks_point_charge",
                                          living_ks=True, u_star=1.0e6, fm_to_bohr=sc2["fm_to_bohr"], tol=1e-9)

    return {
        "K_vac": K_vac,
        "max_c99_hankel_bessel_rel_err": max_bessel_err,
        "fd_checks": fd_results,
        "z118_point_zero_density_linear_residual_Ha": z118_zero_density_linear_res,
        "H_ks_point_charge_E_tot": r_h_m2_phys["E_tot"],
        "H_frozen_point_charge_E_tot": r_h_frz_phys["E_tot"],
        "H_ks_point_minus_frozen_Ha": r_h_m2_phys["E_tot"] - r_h_frz_phys["E_tot"],
        "H_ks_point_dU_ks_residual_phys_Ha": r_h_m2_phys["dU_ks_net"],
        "H_ks_point_stress_u1e6_E_tot": r_h_m2_stress["E_tot"],
        "H_ks_point_stress_u1e6_dU_ks_residual_Ha": r_h_m2_stress["dU_ks_net"],
        "H_ks_point_charge_K_max": r_h_m2_phys["K_max"],
        "H_ks_point_charge_K_min": r_h_m2_phys["K_min"],
        "all_fd_lt_1e8": all(v["rel_err"] < 1e-8 for v in fd_results.values()),
    }


# ---------------------------------------------------------------------------
# Gate C01 Sub-Test: EXP-LP-094 B=1..4 Overlap & Module 98 Part 3 Nonlinear KS Bound
# ---------------------------------------------------------------------------
def run_lp094_light_nuclei_nonlinear_ks_bound(so_path: str) -> Dict[str, Any]:
    """
    Certify Module 98 Part 3's upgraded nonlinear KS nuclear-sensitivity theorem:
      delta_pol = max_i sum_j w_j |C_{ji}| |Delta Q_{n,j}| / r_j^2
      |Delta E_N|  <= N * (delta_X2C + delta_pol)
      |Delta IE_1| <= (2N - 1) * (delta_X2C + delta_pol)
    on a strictly SHARED radial quadrature mesh for BOTH Frozen and Living KS!
    """
    lib = bind_ks_c99(so_path)
    K_vac = float(lib.c_clr_equil_K(R_LAT, 1.0))
    sc2 = compute_unit_scales(FLAGSHIP_C, "arm2_fixed_me_cphys2")
    he4 = lp95.RUNG23_NUCLEI_EXPORTS[4]
    a_sky_fm = he4["R_rms_exp_fm"] / he4["R_rms_L"]
    fm_b = sc2["fm_to_bohr"]
    u_s = sc2["u_star_r23"]

    sectors = []
    all_bounds_ok = True
    for B in (1, 2, 3, 4):
        rec = lp95.RUNG23_NUCLEI_EXPORTS[B]
        Z = int(rec["Z"])
        R_pred_bohr = rec["R_rms_L"] * a_sky_fm * fm_b
        R_exp_bohr = rec["R_rms_exp_fm"] * fm_b
        # Strictly shared mesh edges covering both nuclear scales
        R_ref_max = max(R_pred_bohr, R_exp_bohr)
        shared_edges = np.concatenate(([0.0, max(2.0 * R_ref_max, 1e-4)], np.geomspace(max(10.0 * R_ref_max, 5e-4), 42.0, 11)))

        m_pred = build_fem_mesh_clean(lib, Z, FLAGSHIP_C, "packing_B2Z_zero_fit", fm_b, u_s, K_vac,
                                      living_ks=True, R_rms_bohr_override=R_pred_bohr, edges_override=shared_edges)
        m_exp = build_fem_mesh_clean(lib, Z, FLAGSHIP_C, "packing_B2Z_zero_fit", fm_b, u_s, K_vac,
                                     living_ks=True, R_rms_bohr_override=R_exp_bohr, edges_override=shared_edges)
        assert float(np.max(np.abs(m_pred["r_q"] - m_exp["r_q"]))) == 0.0

        # Exact operator-norm delta_X2C
        delta_x2c = 0.0
        for kap in m_exp["h1_by_kap"]:
            dh = m_pred["h1_by_kap"][kap] - m_exp["h1_by_kap"][kap]
            dh = 0.5 * (dh + dh.T)
            delta_x2c = max(delta_x2c, float(np.max(np.abs(np.linalg.eigvalsh(dh)))))

        # Exact Module 98 Part 3 nonlinear KS polarization bound delta_pol = max_i sum_j w_j |C_{ji}| |dQ_{n,j}| / r_j^2
        dQ_n = np.abs(m_pred["Q_nuc"] - m_exp["Q_nuc"])
        col_vec = m_exp["w_q"] * dQ_n / (m_exp["r_q"] ** 2)
        delta_pol = float(np.max(np.abs(m_exp["C_cum"]).T @ col_vec))

        # Solve Living KS Neutral & Cation on BOTH radii with strictly shared mesh
        lN_p = settle_atom_ks_strict(so_path, Z, Z, FLAGSHIP_C, "packing_B2Z_zero_fit", living_ks=True, u_star=u_s,
                                     fm_to_bohr=fm_b, tol=1e-9, R_rms_bohr_override=R_pred_bohr, edges_override=shared_edges)
        lN_e = settle_atom_ks_strict(so_path, Z, Z, FLAGSHIP_C, "packing_B2Z_zero_fit", living_ks=True, u_star=u_s,
                                     fm_to_bohr=fm_b, tol=1e-9, R_rms_bohr_override=R_exp_bohr, edges_override=shared_edges)
        dE_N = abs(lN_p["E_tot"] - lN_e["E_tot"])
        if Z > 1:
            lC_p = settle_atom_ks_strict(so_path, Z, Z - 1, FLAGSHIP_C, "packing_B2Z_zero_fit", living_ks=True, u_star=u_s,
                                         fm_to_bohr=fm_b, tol=1e-9, R_rms_bohr_override=R_pred_bohr, edges_override=shared_edges)
            lC_e = settle_atom_ks_strict(so_path, Z, Z - 1, FLAGSHIP_C, "packing_B2Z_zero_fit", living_ks=True, u_star=u_s,
                                         fm_to_bohr=fm_b, tol=1e-9, R_rms_bohr_override=R_exp_bohr, edges_override=shared_edges)
            ie_p = lC_p["E_tot"] - lN_p["E_tot"]
            ie_e = lC_e["E_tot"] - lN_e["E_tot"]
        else:
            ie_p, ie_e = -lN_p["E_tot"], -lN_e["E_tot"]
        dIE = abs(ie_p - ie_e)
        bound_E = Z * (delta_x2c + delta_pol)
        bound_IE = (2 * Z - 1) * (delta_x2c + delta_pol)
        ok_E = (dE_N <= bound_E + 1e-10)
        ok_IE = (dIE <= bound_IE + 1e-10)
        if not (ok_E and ok_IE):
            all_bounds_ok = False
        sectors.append({
            "B": B, "Z": Z, "name": rec["name"],
            "R_pred_fm": rec["R_rms_L"] * a_sky_fm, "R_exp_fm": rec["R_rms_exp_fm"],
            "delta_X2C_Ha": delta_x2c, "delta_pol_Ha": delta_pol,
            "mod98_bound_E_Ha": bound_E, "actual_abs_dE_living_ks_Ha": dE_N, "bound_E_ok": ok_E,
            "mod98_bound_IE_Ha": bound_IE, "actual_abs_dIE_living_ks_Ha": dIE, "bound_IE_ok": ok_IE,
        })
    return {"sectors": sectors, "all_mod98_nonlinear_ks_bounds_ok": all_bounds_ok}


# ---------------------------------------------------------------------------
# NIST Summary Helper
# ---------------------------------------------------------------------------
def summarize_nist(rows: List[Dict[str, Any]], key_ie_ev: str) -> Dict[str, Any]:
    valid = [r for r in rows if r.get("IE1_NIST_eV") is not None and r.get(key_ie_ev) is not None]
    if not valid:
        return {"count": 0}
    pred = np.array([r[key_ie_ev] for r in valid], dtype=np.float64)
    nist = np.array([r["IE1_NIST_eV"] for r in valid], dtype=np.float64)
    err = pred - nist
    return {
        "count": len(valid),
        "pearson_r": float(np.corrcoef(pred, nist)[0, 1]) if len(valid) > 1 else 1.0,
        "MAE_eV": float(np.mean(np.abs(err))),
        "median_AE_eV": float(np.median(np.abs(err))),
        "signed_bias_eV": float(np.mean(err)),
    }


def is_au_5d10_6s1(occ_l: List[float]) -> bool:
    return (abs(occ_l[0] - 11.0) < 0.15 and abs(occ_l[1] - 24.0) < 0.15
            and abs(occ_l[2] - 30.0) < 0.15 and abs(occ_l[3] - 14.0) < 0.15)


def is_au_5d9_6s2(occ_l: List[float]) -> bool:
    return (abs(occ_l[0] - 12.0) < 0.15 and abs(occ_l[1] - 24.0) < 0.15
            and abs(occ_l[2] - 29.0) < 0.15 and abs(occ_l[3] - 14.0) < 0.15)


def classify_au_branch(occ_l: List[float]) -> str:
    if is_au_5d10_6s1(occ_l):
        return "5d10_6s1"
    if is_au_5d9_6s2(occ_l):
        return "5d9_6s2"
    return f"other({occ_l[0]:.2f},{occ_l[1]:.2f},{occ_l[2]:.2f},{occ_l[3]:.2f})"


# ---------------------------------------------------------------------------
# Publication Figure (fig110)
# ---------------------------------------------------------------------------
def make_figure(res: Dict[str, Any], fig_path: Path) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(14.0, 9.6), dpi=160)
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

    # Panel 1: Dependency-Stripped 118-Element Periodic Table IE_1 vs NIST ASD
    ax = axes[0, 0]
    p_b2z = res["parts"]["periodic_table_arms"]["packing_B2Z_zero_fit"]["elements"]
    zs = [r["Z"] for r in p_b2z]
    ie_liv = [r["IE1_Living_KS_Arm2_eV"] for r in p_b2z]
    zs_n = [r["Z"] for r in p_b2z if r["IE1_NIST_eV"] is not None]
    ie_n = [r["IE1_NIST_eV"] for r in p_b2z if r["IE1_NIST_eV"] is not None]
    ax.plot(zs_n, ie_n, "-", color="#ffe66d", lw=1.3, alpha=0.75, label="NIST ASD (Z=1..108)")
    ax.plot(zs, ie_liv, "-", color="#4ecdc4", lw=1.6, label="EXP-LP-098C: KS Living + B=2Z (No Per-Z Nuclear Table; c=135.975)")
    for ng in (2, 10, 18, 36, 54, 86, 118):
        if ng in zs:
            ax.axvline(ng, color="#6d8299", ls=":", lw=0.7)
    ax.set_xlabel("Atomic Number Z")
    ax.set_ylabel("First Ionization Energy IE_1 (eV)")
    ax.set_title("A. Dependency-Stripped 118-Element Periodic Table (c = 135.975, KS Living)")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=7.6)

    # Panel 2: Nuclear Ablation Comparison — |E_ablation - E_empirical| across Z
    ax = axes[0, 1]
    emp_by_z = {r["Z"]: r for r in res["parts"]["periodic_table_arms"]["empirical_angeli_marinova_control"]["elements"]}
    for arm_name, col, mk, lbl in [
        ("packing_B2Z_zero_fit", "#4ecdc4", "o-", "B=2Z Zero-Fit Packing vs Emp."),
        ("valley_Bstar_conditional", "#74b9ff", "s--", "Conditional B_*(Z) Valley vs Emp."),
        ("ks_point_charge", "#ff6b6b", "^:", "Zero-Radius KS Point Charge vs Emp."),
    ]:
        arm_els = res["parts"]["periodic_table_arms"][arm_name]["elements"]
        zx = [r["Z"] for r in arm_els if r["Z"] in emp_by_z]
        die = [max(1e-8, abs(r["IE1_Living_KS_Arm2_eV"] - emp_by_z[r["Z"]]["IE1_Living_KS_Arm2_eV"])) for r in arm_els if r["Z"] in emp_by_z]
        if zx:
            ax.semilogy(zx, die, mk, ms=3.5, lw=1.6, color=col, label=lbl)
    ax.set_xlabel("Atomic Number Z")
    ax.set_ylabel("|IE_1(Ablation) − IE_1(Empirical Control)| (eV)")
    ax.set_title("B. Nuclear Radius Dependency Stripping: IE_1 Sensitivity vs. Empirical Control")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=7.8)

    # Panel 3: Strict 118/118 Residual Convergence (Zero Plateau Early-Exit)
    ax = axes[1, 0]
    res_f = [max(1e-12, r["res_max_all4"]) for r in p_b2z]
    ax.semilogy(zs, res_f, "o-", ms=3, lw=1.4, color="#4ecdc4", label="Max Stiefel Residual (Frozen+Living, N & C)")
    ax.axhline(1e-6, color="#ffe66d", ls="--", lw=1.4, label="Strict Gate C02 Threshold (1e-6)")
    ax.set_xlabel("Atomic Number Z")
    ax.set_ylabel("Independent Final Gradient Norm ||G||")
    ax.set_title("C. Strict 118/118 Convergence (Including All 12 Formerly Stubborn Z>=61)")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=8.0)

    # Panel 4: Au (Z=79) Competing-Basin Audit Delta E = E(5d^9 6s^2) - E(5d^10 6s^1) Across Paper 07D Band
    ax = axes[1, 1]
    au_aud = res["parts"]["au_crossing_audit"]
    au_cont = au_aud["constrained_continuation"]
    for key_lbl, col, mk in [
        ("arm1_fixed_au_living", "#4ecdc4", "o-"),
        ("arm2_fixed_me_cphys2_living", "#ff9f43", "s--"),
        ("arm2_fixed_me_cphys2_frozen", "#74b9ff", "^:"),
    ]:
        rows_c = au_cont.get(key_lbl, [])
        if rows_c:
            cs = [r["c_light"] for r in rows_c]
            dEs = [r["dE_5d9_minus_5d10_eV"] for r in rows_c]
            ax.plot(cs, dEs, mk, lw=2.0, color=col, label=key_lbl.replace("_", " "))
    ax.axhline(0.0, color="#ffffff", lw=1.0, alpha=0.7)
    ax.axvline(FLAGSHIP_C, color="#ffe66d", ls="-.", lw=1.2, label="Flagship S_3c (135.975)")
    ax.set_xlabel("Paper 07D Upstream Inverse Fine-Structure Constant 1/α_EM(0)")
    ax.set_ylabel("E(5d⁹ 6s²) − E(5d¹⁰ 6s¹)  (arm-native eV, >0 ⇒ 5d¹⁰ 6s¹)")
    if au_aud.get("crossing_resolved", False):
        c_x = au_aud.get("crossing_c_est_arm2_living")
        ax.set_title(f"D. Au Competing-Basin Crossing Resolved (c* ≈ {c_x:.2f})")
    else:
        ax.set_title("D. Au Competing-Basin Audit: Single Unconstrained Basin / No Crossing")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=7.6)

    fig.suptitle(
        "EXP-LP-098C (Rung 2.4C): Dependency-Stripped 118-Element Periodic Table, Strict Convergence & Au Crossing",
        color="#ffffff", fontsize=11.8, fontweight="bold", y=0.985,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fig_path, dpi=160)
    plt.close(fig)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-098C: Dependency-Stripped 118-Element Periodic Table & Au Crossing")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--quick-test", action="store_true", help="Fast smoke test on 12 landmark/stubborn atoms + 2-pt Au check")
    parser.add_argument("--full-point-118", action="store_true", help="Run full 118 elements for ks_point_charge too")
    parser.add_argument("--full-valley-118", action="store_true", help="Run full 118 elements for valley_Bstar_conditional too")
    parser.add_argument("--full-empirical-118", action="store_true", help="Run full 118 elements for empirical_angeli_marinova_control too")
    parser.add_argument("--checkpoint-dir", type=str, default=None, help="Optional external directory for atomic per-job resume checkpoints (keyed by script SHA-256)")
    parser.add_argument("--out-dir", type=str, default=None)
    parser.add_argument("--nist-path", type=str, default=None)
    parser.add_argument("--git-head-override", type=str, default=None)
    parser.add_argument("--mod98-sha-override", type=str, default=None)
    args = parser.parse_args()

    t0 = time.perf_counter()
    script_path = Path(__file__).resolve()
    repo_root = script_path.parents[2] if len(script_path.parents) >= 3 else script_path.parent
    res_dir = Path(args.out_dir).resolve() if args.out_dir else (repo_root / "experiments" / "lattice_physics" / "results")
    fig_dir = (Path(args.out_dir).resolve() / "figures") if args.out_dir else (repo_root / "experiments" / "lattice_physics" / "figures")
    res_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)

    nist_path = Path(args.nist_path).resolve() if args.nist_path else (repo_root / "experiments" / "lattice_physics" / "data" / "nist_asd_ie1_z1_108.json")
    nist_raw = json.loads(nist_path.read_text(encoding="utf-8"))
    nist_by_z = {int(e["Z"]): e for e in nist_raw["elements"]}

    if args.git_head_override:
        git_head, git_dirty = args.git_head_override, False
    else:
        try:
            git_head = subprocess.check_output(["git", "-C", str(repo_root), "rev-parse", "HEAD"], text=True).strip()
            git_dirty = bool(subprocess.check_output(["git", "-C", str(repo_root), "status", "--porcelain"], text=True).strip())
        except Exception:
            git_head, git_dirty = "unknown", True
    mod98_path = repo_root / "Foundation" / "Rung2_Matter_3D" / "LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean"
    mod98_sha = args.mod98_sha_override or (sha256_file(mod98_path) if mod98_path.exists() else "not_found")

    print(f"=== EXP-LP-098C START ({'QUICK-TEST' if args.quick_test else 'CONFIRMATORY'}) | workers={args.workers} ===", flush=True)
    lib, so_path, c99_sha, backend = compile_ks_c99()
    script_sha = sha256_file(script_path)
    ckpt_root: Optional[Path] = None
    if args.checkpoint_dir:
        ckpt_root = Path(args.checkpoint_dir).resolve() / f"sha_{script_sha[:16]}"
        ckpt_root.mkdir(parents=True, exist_ok=True)
        print(f"[CKPT] Atomic resume cache active at {ckpt_root.name}", flush=True)

    def _ckpt_path(tag: str, key: Any) -> Optional[Path]:
        if ckpt_root is None:
            return None
        kh = hashlib.sha256(json.dumps([tag, key], sort_keys=True, default=str).encode("utf-8")).hexdigest()[:24]
        return ckpt_root / f"{tag}_{kh}.json"

    def _ckpt_load(tag: str, key: Any) -> Optional[Any]:
        p = _ckpt_path(tag, key)
        if p is not None and p.exists():
            try:
                return json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                return None
        return None

    def _ckpt_save(tag: str, key: Any, val: Any) -> None:
        p = _ckpt_path(tag, key)
        if p is None:
            return
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps(val), encoding="utf-8")
        os.replace(tmp, p)

    print(f"[C99-KS] Compiled strictly (-Werror, {backend}) | sha256={c99_sha[:16]}", flush=True)

    # --- Part 1 (Gate C03): C99 Hankel Bessel vs mpmath + Exact Tangent FD Self-Tests ---
    print("\n--- [Part 1 / C03] C99 Hankel Bessel (K=100..1e12) & Tangent FD Checks (Modes 0, 1, 2) ---", flush=True)
    c03_self = run_c03_kernel_and_fd_selftests(so_path)
    print(f"  Hankel Bessel max err={c03_self['max_c99_hankel_bessel_rel_err']:.2e} | "
          f"Z118 zero-rho lin res={c03_self['z118_point_zero_density_linear_residual_Ha']:.2e} | FD errs="
          + ", ".join(f"{k}:{v['rel_err']:.2e}" for k, v in c03_self["fd_checks"].items()), flush=True)

    # --- Part 2 (Gate C01): EXP-LP-094 B=1..4 Light-Nuclei Overlap & Module 98 Nonlinear KS Bound ---
    print("\n--- [Part 2 / C01] EXP-LP-094 B=1..4 Light-Nuclei Overlap & Module 98 Nonlinear KS Bound ---", flush=True)
    lp094_overlap = run_lp094_light_nuclei_nonlinear_ks_bound(so_path)
    print(f"  All 4 B=1..4 Module 98 nonlinear KS bounds satisfied: {lp094_overlap['all_mod98_nonlinear_ks_bounds_ok']}", flush=True)

    # --- Part 3 (Gates C01, C02, C03, C06): Nuclear Ablation Matrix at Paper 07D Flagship c = 135.975 ---
    sc1_flag = compute_unit_scales(FLAGSHIP_C, "arm1_fixed_au")
    sc2_flag = compute_unit_scales(FLAGSHIP_C, "arm2_fixed_me_cphys2")
    matched_31 = sorted(set(LANDMARK_Z_LIST + STUBBORN_12_Z))
    if args.quick_test:
        z_full = [1, 2, 10, 19, 29, 54, 61, 70, 78, 79, 102, 111]
        z_valley = [1, 2, 10, 29, 79, 111]
        z_emp = [1, 2, 10, 29, 79, 111]
        z_point = [1, 2, 10, 29, 79, 111]
    else:
        z_full = list(range(1, 119))
        z_valley = list(range(1, 119)) if args.full_valley_118 else matched_31
        z_emp = list(range(1, 119)) if args.full_empirical_118 else matched_31
        z_point = list(range(1, 119)) if args.full_point_118 else LANDMARK_Z_LIST

    # Preregistered nuclear ablation schedule (100% Frozen + Living KS symmetric on EVERY arm!):
    #  - packing_B2Z_zero_fit:              full Z=1..118, Frozen + Living KS (headline zero-per-Z-table Periodic Table)
    #  - valley_Bstar_conditional:          31 matched landmark+stubborn Z=1..118 (or full 118), Frozen + Living KS
    #  - ks_point_charge:                   19 landmark Z=1..118 (or full 118), Frozen + Living KS
    #  - empirical_angeli_marinova_control: 31 matched landmark+stubborn Z=1..118 (or full 118), Frozen + Living KS
    arm_specs = [
        ("packing_B2Z_zero_fit", z_full, (False, True)),
        ("valley_Bstar_conditional", z_valley, (False, True)),
        ("ks_point_charge", z_point, (False, True)),
        ("empirical_angeli_marinova_control", z_emp, (False, True)),
    ]
    arm_dep_manifests = {
        "packing_B2Z_zero_fit": {
            "per_element_empirical_nuclear_table": False,
            "nuclear_radius_prescription": "B = 2Z, R_rms = r_0 * (2Z)^{1/3}, r_0 = R_rms(^4He)/4^{1/3}",
            "upstream_c_light": FLAGSHIP_C, "upstream_c_provenance": "Paper 07D S_3c flagship (PDG-matched downward RGE)",
            "material_scale_anchor": "Single ^4He Skyrmion calibration (R_rms, m) entering u_* and r_0",
            "energy_unit_conversion": "Arm 2: CODATA Ha->eV scaled by (c_CODATA/c)^2; conversion-only fixed-a.u. diagnostic also reported",
        },
        "valley_Bstar_conditional": {
            "per_element_empirical_nuclear_table": False,
            "nuclear_radius_prescription": "Module 98 Part 3 continuous fixed-Z symmetry-Coulomb valley B_*(Z) with textbook a_A=23.7 MeV",
            "upstream_c_light": FLAGSHIP_C, "upstream_c_provenance": "Paper 07D S_3c flagship (PDG-matched downward RGE)",
            "material_scale_anchor": "Single ^4He Skyrmion calibration entering u_* and r_0 + independent nuclear symmetry coefficient c_s=23.7 MeV",
            "energy_unit_conversion": "Arm 2: CODATA Ha->eV scaled by (c_CODATA/c)^2",
        },
        "ks_point_charge": {
            "per_element_empirical_nuclear_table": False,
            "nuclear_radius_prescription": "Zero nuclear radius input; finite KS-regularized point potential V_nuc^{KS}(r) in 1e-X2C + exact discrete bare-linearization residual subtraction",
            "upstream_c_light": FLAGSHIP_C, "upstream_c_provenance": "Paper 07D S_3c flagship (PDG-matched downward RGE)",
            "material_scale_anchor": "Single ^4He Skyrmion calibration entering material scale u_* only (zero element nuclear radii)",
            "energy_unit_conversion": "Arm 2: CODATA Ha->eV scaled by (c_CODATA/c)^2",
        },
        "empirical_angeli_marinova_control": {
            "per_element_empirical_nuclear_table": True,
            "nuclear_radius_prescription": "Empirical A(Z) + Angeli-Marinova R_rms control",
            "upstream_c_light": FLAGSHIP_C, "upstream_c_provenance": "Paper 07D S_3c flagship (PDG-matched downward RGE)",
            "material_scale_anchor": "Single ^4He calibration for u_* + empirical A(Z)/R_rms table",
            "energy_unit_conversion": "Arm 2: CODATA Ha->eV scaled by (c_CODATA/c)^2",
        },
    }
    jobs_p3 = []
    for arm_name, z_list, liv_flags in arm_specs:
        for Z in sorted(z_list, reverse=True):
            for liv in liv_flags:
                jobs_p3.append(((arm_name, "N", Z, liv), dict(
                    so_path=so_path, Z=Z, N=Z, c_light=FLAGSHIP_C, nuclear_model=arm_name,
                    living_ks=liv, u_star=sc2_flag["u_star_r23"], fm_to_bohr=sc2_flag["fm_to_bohr"],
                    seed=0, max_iter=800, tol=1e-6,
                )))
                if Z > 1:
                    jobs_p3.append(((arm_name, "C", Z, liv), dict(
                        so_path=so_path, Z=Z, N=Z - 1, c_light=FLAGSHIP_C, nuclear_model=arm_name,
                        living_ks=liv, u_star=sc2_flag["u_star_r23"], fm_to_bohr=sc2_flag["fm_to_bohr"],
                        seed=0, max_iter=800, tol=1e-6,
                    )))

    raw_p3: Dict[Any, Dict[str, Any]] = {}
    todo_p3 = []
    for key, kw in jobs_p3:
        cached = _ckpt_load("p3", key)
        if cached is not None:
            raw_p3[key] = cached
        else:
            todo_p3.append((key, kw))
    print(f"\n--- [Part 3 / C01-C03, C06] {len(jobs_p3)} Strict KS/Frozen Solves ({len(raw_p3)} cached, {len(todo_p3)} to run, workers={args.workers}) ---", flush=True)
    t_p3 = time.perf_counter()
    if todo_p3:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(_worker_ks, kw): key for key, kw in todo_p3}
            done = len(raw_p3)
            for fut in as_completed(futs):
                k = futs[fut]
                val = fut.result()
                raw_p3[k] = val
                _ckpt_save("p3", k, val)
                done += 1
                if done % 15 == 0 or done == len(jobs_p3):
                    el_p3 = time.perf_counter() - t_p3
                    print(f"  [Part 3] {done}/{len(jobs_p3)} done ({el_p3:.1f}s)", flush=True)

    # Assemble per-arm periodic tables & check strict convergence, K_min >= K_vac, and NIST scorecards!
    periodic_arms = {}
    signed_screening_violations = []
    any_K_below_vac = False
    for arm_name, z_list, liv_flags in arm_specs:
        els = []
        n_strict_ok = 0
        n_legacy_ok = 0
        has_frozen = (False in liv_flags)
        for Z in z_list:
            nL = raw_p3[(arm_name, "N", Z, True)]
            cL = raw_p3[(arm_name, "C", Z, True)] if Z > 1 else None
            ieL_ha = (-nL["E_tot"]) if Z == 1 else (cL["E_tot"] - nL["E_tot"])
            if nL["n_below_Kvac"] > 0 or (cL is not None and cL["n_below_Kvac"] > 0):
                any_K_below_vac = True
            if arm_name != "ks_point_charge" and nL["dU_ks_net"] < -1e-12:
                signed_screening_violations.append({"arm": arm_name, "Z": Z, "dU_ks_net": nL["dU_ks_net"]})

            if has_frozen:
                nF = raw_p3[(arm_name, "N", Z, False)]
                cF = raw_p3[(arm_name, "C", Z, False)] if Z > 1 else None
                ieF_ha = (-nF["E_tot"]) if Z == 1 else (cF["E_tot"] - nF["E_tot"])
                all4_strict = bool(nF["strict_converged"] and nL["strict_converged"]
                                   and (cF is None or cF["strict_converged"]) and (cL is None or cL["strict_converged"]))
                all4_legacy = bool(nF["legacy_g02_converged"] and nL["legacy_g02_converged"]
                                   and (cF is None or cF["legacy_g02_converged"]) and (cL is None or cL["legacy_g02_converged"]))
                res_max = max(nF["res"], nL["res"], cF["res"] if cF else 0.0, cL["res"] if cL else 0.0)
            else:
                nF, cF, ieF_ha = None, None, None
                all4_strict = bool(nL["strict_converged"] and (cL is None or cL["strict_converged"]))
                all4_legacy = bool(nL["legacy_g02_converged"] and (cL is None or cL["legacy_g02_converged"]))
                res_max = max(nL["res"], cL["res"] if cL else 0.0)
            if all4_strict:
                n_strict_ok += 1
            if all4_legacy:
                n_legacy_ok += 1
            nist_rec = nist_by_z.get(Z)
            ie_nist = float(nist_rec["ie_eV"]) if nist_rec is not None else None
            nist_dir = bool(nist_rec["is_experimental_direct"]) if nist_rec is not None else False
            els.append({
                "Z": Z, "symbol": lp95.SYM_BY_Z[Z], "R_rms_bohr": nL["R_rms_bohr"],
                "E_Living_KS_Ha": nL["E_tot"], "E_Frozen_Ha": nF["E_tot"] if nF else None,
                "dU_ks_net_Ha": nL["dU_ks_net"], "K_min": nL["K_min"], "K_max": nL["K_max"],
                "IE1_Living_KS_Ha": ieL_ha, "IE1_Living_KS_Arm2_eV": ieL_ha * sc2_flag["ha_to_ev"],
                "IE1_Living_KS_FixedAuConvOnly_eV": ieL_ha * sc1_flag["ha_to_ev"],
                "IE1_Frozen_Arm2_eV": (ieF_ha * sc2_flag["ha_to_ev"]) if ieF_ha is not None else None,
                "IE1_NIST_eV": ie_nist, "nist_direct": nist_dir,
                "occ_l_Living": [round(v, 5) for v in nL["occ_l"]],
                "occ_l_Frozen": [round(v, 5) for v in nF["occ_l"]] if nF else None,
                "res_max_all4": res_max, "strict_converged_all": all4_strict, "legacy_g02_all": all4_legacy,
                "iters_N_Living": nL["iters"], "term_N_Living": nL["termination_reason"],
            })
        rows_dir = [r for r in els if r["nist_direct"]]
        rows_all = [r for r in els if r["IE1_NIST_eV"] is not None]
        rows_m31_dir = [r for r in rows_dir if r["Z"] in matched_31]
        rows_m19_dir = [r for r in rows_dir if r["Z"] in LANDMARK_Z_LIST]
        periodic_arms[arm_name] = {
            "n_elements": len(z_list),
            "dependency_manifest": arm_dep_manifests[arm_name],
            "n_strict_converged": n_strict_ok,
            "n_legacy_g02_converged": n_legacy_ok,
            "max_residual": max(r["res_max_all4"] for r in els),
            "nist_direct_living_arm2": summarize_nist(rows_dir, "IE1_Living_KS_Arm2_eV"),
            "nist_direct_living_fixed_au_conv_only": summarize_nist(rows_dir, "IE1_Living_KS_FixedAuConvOnly_eV"),
            "nist_all_living_arm2": summarize_nist(rows_all, "IE1_Living_KS_Arm2_eV"),
            "nist_direct_frozen_arm2": summarize_nist(rows_dir, "IE1_Frozen_Arm2_eV") if has_frozen else None,
            "nist_all_frozen_arm2": summarize_nist(rows_all, "IE1_Frozen_Arm2_eV") if has_frozen else None,
            "matched_31_nist_direct_living_arm2": summarize_nist(rows_m31_dir, "IE1_Living_KS_Arm2_eV"),
            "matched_31_nist_direct_frozen_arm2": summarize_nist(rows_m31_dir, "IE1_Frozen_Arm2_eV") if has_frozen else None,
            "matched_19_nist_direct_living_arm2": summarize_nist(rows_m19_dir, "IE1_Living_KS_Arm2_eV"),
            "matched_19_nist_direct_frozen_arm2": summarize_nist(rows_m19_dir, "IE1_Frozen_Arm2_eV") if has_frozen else None,
            "elements": els,
        }
        print(f"  Arm {arm_name:34s}: strict={n_strict_ok}/{len(z_list)}, "
              f"NIST_dir r={periodic_arms[arm_name]['nist_direct_living_arm2'].get('pearson_r', 0):.4f}, "
              f"MAE(Arm2)={periodic_arms[arm_name]['nist_direct_living_arm2'].get('MAE_eV', 0):.3f} eV", flush=True)

    # Quantitative shell-topology scorecard on headline packing_B2Z_zero_fit (P1-5!)
    p_by_z = {r["Z"]: r for r in periodic_arms["packing_B2Z_zero_fit"]["elements"]}
    noble_cliffs = {}
    for z_ng, z_alk in [(2, 3), (10, 11), (18, 19), (36, 37), (54, 55), (86, 87)]:
        if z_ng in p_by_z and z_alk in p_by_z:
            noble_cliffs[f"{lp95.SYM_BY_Z[z_ng]}->{lp95.SYM_BY_Z[z_alk]}"] = {
                "IE_ng_living_eV": p_by_z[z_ng]["IE1_Living_KS_Arm2_eV"],
                "IE_alk_living_eV": p_by_z[z_alk]["IE1_Living_KS_Arm2_eV"],
                "drop_living_eV": p_by_z[z_ng]["IE1_Living_KS_Arm2_eV"] - p_by_z[z_alk]["IE1_Living_KS_Arm2_eV"],
                "drop_frozen_eV": p_by_z[z_ng]["IE1_Frozen_Arm2_eV"] - p_by_z[z_alk]["IE1_Frozen_Arm2_eV"],
                "peak_ok": bool(p_by_z[z_ng]["IE1_Living_KS_Arm2_eV"] > p_by_z[z_alk]["IE1_Living_KS_Arm2_eV"]),
            }
    shell_scorecard = {
        "noble_gas_to_alkali_cliffs": noble_cliffs,
        "all_noble_cliffs_positive": all(v["peak_ok"] for v in noble_cliffs.values()),
        "madelung_K_Z19_occ_l_living": p_by_z[19]["occ_l_Living"] if 19 in p_by_z else None,
        "madelung_Ca_Z20_occ_l_living": p_by_z[20]["occ_l_Living"] if 20 in p_by_z else None,
        "madelung_4s_before_3d_K_Ca": bool(
            (19 in p_by_z and abs(p_by_z[19]["occ_l_Living"][0] - 7.0) < 0.15 and abs(p_by_z[19]["occ_l_Living"][2] - 0.0) < 0.15)
            and (20 not in p_by_z or (abs(p_by_z[20]["occ_l_Living"][0] - 8.0) < 0.15 and abs(p_by_z[20]["occ_l_Living"][2] - 0.0) < 0.15))
        ),
        "coinage_metals_occ_l_living": {
            lp95.SYM_BY_Z[zc]: p_by_z[zc]["occ_l_Living"] for zc in (29, 47, 79) if zc in p_by_z
        },
        "og_Z118_closed_7p6_living": bool(
            118 not in p_by_z or (
                abs(p_by_z[118]["occ_l_Living"][0] - 14.0) < 0.15
                and abs(p_by_z[118]["occ_l_Living"][1] - 36.0) < 0.15
                and abs(p_by_z[118]["occ_l_Living"][2] - 40.0) < 0.15
                and abs(p_by_z[118]["occ_l_Living"][3] - 28.0) < 0.15
            )
        ),
    }

    # --- Part 4 (Gates C04 & C05): 140-Attempt Au Competing-Basin Audit + Shared-Mesh Continuation + Pt Recheck ---
    alpha_band = [UPSTREAM_ALPHA_5PT[0], UPSTREAM_ALPHA_5PT[3], UPSTREAM_ALPHA_5PT[4]] if args.quick_test else UPSTREAM_ALPHA_5PT
    haar_seeds = [0, 1] if args.quick_test else [0, 1, 2, 3, 4]
    au_nuc_model = "packing_B2Z_zero_fit"
    K_vac = float(lib.c_clr_equil_K(R_LAT, 1.0))

    # P1-4: Build ONE common shared radial FEM edge array across the entire 5-point Au band
    # so warm-starts X_prev in forward/backward continuation live on the EXACT SAME basis!
    r_au_max = max(
        compute_nuclear_radius_bohr(79, au_nuc_model, compute_unit_scales(e["c_light"], at)["fm_to_bohr"], e["c_light"])[0]
        for e in alpha_band for at in ("arm1_fixed_au", "arm2_fixed_me_cphys2")
    )
    au_shared_edges = np.concatenate(([0.0, max(2.0 * r_au_max, 1e-4)], np.geomspace(max(10.0 * r_au_max, 5e-4), 42.0, 11)))

    print(f"\n--- [Part 4 / C04-C05] Au Competing-Basin Matrix ({len(alpha_band)} alphas x 2 arms x 2 F/L x {2 + len(haar_seeds)} starts, shared FEM mesh) + Pt Recheck ---", flush=True)
    au_jobs = []
    for entry in alpha_band:
        aid = entry["id"]
        c_val = entry["c_light"]
        for arm_tag in ("arm1_fixed_au", "arm2_fixed_me_cphys2"):
            sc = compute_unit_scales(c_val, arm_tag)
            for liv in (False, True):
                au_jobs.append((("au", aid, arm_tag, liv, "tgt_5d10_6s1"), dict(
                    so_path=so_path, Z=79, N=79, c_light=c_val, nuclear_model=au_nuc_model,
                    living_ks=liv, u_star=sc["u_star_r23"], fm_to_bohr=sc["fm_to_bohr"],
                    seed=0, max_iter=700, tol=1e-7, init_au_branch="5d10_6s1", do_saddle_probe=True,
                    edges_override=au_shared_edges,
                )))
                au_jobs.append((("au", aid, arm_tag, liv, "tgt_5d9_6s2"), dict(
                    so_path=so_path, Z=79, N=79, c_light=c_val, nuclear_model=au_nuc_model,
                    living_ks=liv, u_star=sc["u_star_r23"], fm_to_bohr=sc["fm_to_bohr"],
                    seed=0, max_iter=700, tol=1e-7, init_au_branch="5d9_6s2", do_saddle_probe=True,
                    edges_override=au_shared_edges,
                )))
                for sd in haar_seeds:
                    au_jobs.append((("au", aid, arm_tag, liv, f"haar_{sd}"), dict(
                        so_path=so_path, Z=79, N=79, c_light=c_val, nuclear_model=au_nuc_model,
                        living_ks=liv, u_star=sc["u_star_r23"], fm_to_bohr=sc["fm_to_bohr"],
                        seed=sd, max_iter=700, tol=1e-7, edges_override=au_shared_edges,
                    )))

    # Pt (Z=78) upper-endpoint recheck (c = 143.69813753490894, both arms, Frozen & Living)
    c_pt_hi = UPSTREAM_ALPHA_5PT[-1]["c_light"]
    for arm_tag in ("arm1_fixed_au", "arm2_fixed_me_cphys2"):
        sc_pt = compute_unit_scales(c_pt_hi, arm_tag)
        for liv in (False, True):
            for nmod_pt in ("packing_B2Z_zero_fit", "empirical_angeli_marinova_control"):
                au_jobs.append((("pt_hi", arm_tag, liv, nmod_pt), dict(
                    so_path=so_path, Z=78, N=78, c_light=c_pt_hi, nuclear_model=nmod_pt,
                    living_ks=liv, u_star=sc_pt["u_star_r23"], fm_to_bohr=sc_pt["fm_to_bohr"],
                    seed=0, max_iter=800, tol=1e-6,
                )))

    # Basis-order uncertainty check (deg=7 vs deg=5) for Au competing branches at endpoints on shared mesh!
    for idx_ep in (0, -1):
        c_ep = alpha_band[idx_ep]["c_light"]
        sc_ep = compute_unit_scales(c_ep, "arm2_fixed_me_cphys2")
        for br_name, l_cnts in [("5d10_6s1", (11, 24, 30, 14)), ("5d9_6s2", (12, 24, 29, 14))]:
            au_jobs.append((("au_deg7", alpha_band[idx_ep]["id"], br_name), dict(
                so_path=so_path, Z=79, N=79, c_light=c_ep, nuclear_model=au_nuc_model,
                living_ks=True, u_star=sc_ep["u_star_r23"], fm_to_bohr=sc_ep["fm_to_bohr"],
                deg=7, max_iter=600, tol=1e-7, init_au_branch=br_name, constrained_l_counts=l_cnts,
                edges_override=au_shared_edges,
            )))

    raw_au: Dict[Any, Dict[str, Any]] = {}
    todo_au = []
    for key, kw in au_jobs:
        cached = _ckpt_load("p4", key)
        if cached is not None:
            raw_au[key] = cached
        else:
            todo_au.append((key, kw))
    t_p4 = time.perf_counter()
    if todo_au:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(_worker_ks, kw): key for key, kw in todo_au}
            done = len(raw_au)
            for fut in as_completed(futs):
                k = futs[fut]
                val = fut.result()
                raw_au[k] = val
                _ckpt_save("p4", k, val)
                done += 1
                if done % 15 == 0 or done == len(au_jobs):
                    print(f"  [Part 4] {done}/{len(au_jobs)} Au/Pt solves done ({time.perf_counter() - t_p4:.1f}s)", flush=True)

    # Constrained bidirectional continuation across the 5-point band on shared radial mesh (16 chains)!
    print("  [Part 4B] Running 16 parallel shared-mesh constrained bidirectional continuation chains...", flush=True)
    chain_jobs = []
    for arm_tag in ("arm1_fixed_au", "arm2_fixed_me_cphys2"):
        for liv in (False, True):
            for br_name, l_cnts in [("5d10_6s1", (11, 24, 30, 14)), ("5d9_6s2", (12, 24, 29, 14))]:
                chain_jobs.append(((arm_tag, liv, br_name, "fwd"), dict(
                    so_path=so_path, alpha_seq=list(alpha_band), arm_tag=arm_tag, liv=liv,
                    br_name=br_name, l_cnts=l_cnts, au_nuc_model=au_nuc_model, do_saddle=True,
                    edges_override=au_shared_edges,
                )))
                chain_jobs.append(((arm_tag, liv, br_name, "bwd"), dict(
                    so_path=so_path, alpha_seq=list(reversed(alpha_band)), arm_tag=arm_tag, liv=liv,
                    br_name=br_name, l_cnts=l_cnts, au_nuc_model=au_nuc_model, do_saddle=False,
                    edges_override=au_shared_edges,
                )))
    raw_chains: Dict[Any, Dict[str, Dict[str, Any]]] = {}
    todo_chains = []
    for key, kw in chain_jobs:
        cached = _ckpt_load("p4c", key)
        if cached is not None:
            raw_chains[key] = cached
        else:
            todo_chains.append((key, kw))
    t_4b = time.perf_counter()
    if todo_chains:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(_worker_au_chain, kw): key for key, kw in todo_chains}
            for fut in as_completed(futs):
                k = futs[fut]
                val = fut.result()
                raw_chains[k] = val
                _ckpt_save("p4c", k, val)
    print(f"  [Part 4B] All 16 continuation chains finished ({time.perf_counter() - t_4b:.1f}s)", flush=True)

    constrained_cont: Dict[str, List[Dict[str, Any]]] = {}
    max_hysteresis_Ha = 0.0
    all_chains_fwd_bwd_conv = True
    for arm_tag in ("arm1_fixed_au", "arm2_fixed_me_cphys2"):
        for liv in (False, True):
            key_c = f"{arm_tag}_{'living' if liv else 'frozen'}"
            rows_c = []
            for entry in alpha_band:
                aid = entry["id"]
                sc_c = compute_unit_scales(entry["c_light"], arm_tag)
                rf10 = raw_chains[(arm_tag, liv, "5d10_6s1", "fwd")][aid]
                rb10 = raw_chains[(arm_tag, liv, "5d10_6s1", "bwd")][aid]
                rf9 = raw_chains[(arm_tag, liv, "5d9_6s2", "fwd")][aid]
                rb9 = raw_chains[(arm_tag, liv, "5d9_6s2", "bwd")][aid]
                hyst10 = abs(rf10["E_tot"] - rb10["E_tot"])
                hyst9 = abs(rf9["E_tot"] - rb9["E_tot"])
                max_hysteresis_Ha = max(max_hysteresis_Ha, hyst10, hyst9)
                if max(rf10["res"], rb10["res"], rf9["res"], rb9["res"]) >= 1e-6:
                    all_chains_fwd_bwd_conv = False
                dE_ha = rf9["E_tot"] - rf10["E_tot"]
                rows_c.append({
                    "id": aid, "c_light": entry["c_light"],
                    "ha_to_ev_arm_native": sc_c["ha_to_ev"],
                    "E_5d10_6s1": rf10["E_tot"], "E_5d9_6s2": rf9["E_tot"],
                    "dE_5d9_minus_5d10_Ha": dE_ha,
                    "dE_5d9_minus_5d10_eV": dE_ha * sc_c["ha_to_ev"],
                    "hysteresis_5d10_Ha": hyst10, "hysteresis_5d9_Ha": hyst9,
                    "res_5d10_fwd": rf10["res"], "res_5d10_bwd": rb10["res"],
                    "res_5d9_fwd": rf9["res"], "res_5d9_bwd": rb9["res"],
                    "res_unconstrained_5d10": rf10["res_unconstrained"],
                    "res_unconstrained_5d9": rf9["res_unconstrained"],
                    "unconstrained_release_dE_5d10": rf10["unconstrained_release_min_dE"],
                    "unconstrained_release_dE_5d9": rf9["unconstrained_release_min_dE"],
                    "intra_subspace_probe_ok_5d10": rf10["intra_subspace_probe_ok"],
                    "intra_subspace_probe_ok_5d9": rf9["intra_subspace_probe_ok"],
                    "occ_by_kap_5d10": rf10["occ_by_kap"], "occ_by_kap_5d9": rf9["occ_by_kap"],
                })
            constrained_cont[key_c] = rows_c

    # Summarize unconstrained 140-attempt Au matrix & strictly adjudicate competing-basin crossing (P0-1!)
    au_unconstrained_summary = {}
    for entry in alpha_band:
        aid = entry["id"]
        au_unconstrained_summary[aid] = {"c_light": entry["c_light"], "arms": {}}
        for arm_tag in ("arm1_fixed_au", "arm2_fixed_me_cphys2"):
            for liv in (False, True):
                ak = f"{arm_tag}_{'living' if liv else 'frozen'}"
                starts_out = {}
                for st_lbl in ["tgt_5d10_6s1", "tgt_5d9_6s2"] + [f"haar_{sd}" for sd in haar_seeds]:
                    r = raw_au[("au", aid, arm_tag, liv, st_lbl)]
                    starts_out[st_lbl] = {
                        "E_tot": r["E_tot"], "res": r["res"], "strict_converged": r["strict_converged"],
                        "branch": classify_au_branch(r["occ_l"]), "occ_l": [round(v, 4) for v in r["occ_l"]],
                        "occ_by_kap": r["occ_by_kap"],
                        "intra_subspace_probe_ok": r["intra_subspace_probe_ok"],
                    }
                best_lbl = min(starts_out, key=lambda k: starts_out[k]["E_tot"])
                au_unconstrained_summary[aid]["arms"][ak] = {
                    "global_best_start": best_lbl,
                    "global_best_branch": starts_out[best_lbl]["branch"],
                    "global_best_E_Ha": starts_out[best_lbl]["E_tot"],
                    "tgt_5d10_survived": (starts_out["tgt_5d10_6s1"]["branch"] == "5d10_6s1"),
                    "tgt_5d9_survived": (starts_out["tgt_5d9_6s2"]["branch"] == "5d9_6s2"),
                    "both_unconstrained_basins_survived": (
                        starts_out["tgt_5d10_6s1"]["branch"] == "5d10_6s1"
                        and starts_out["tgt_5d9_6s2"]["branch"] == "5d9_6s2"
                    ),
                    "starts": starts_out,
                }

    # Check deg=7 vs deg=5 basis uncertainty AND convergence on dE at endpoints
    deg7_unc = {}
    deg7_all_conv = True
    for idx_ep in (0, -1):
        aid = alpha_band[idx_ep]["id"]
        r10_7 = raw_au[("au_deg7", aid, "5d10_6s1")]
        r9_7 = raw_au[("au_deg7", aid, "5d9_6s2")]
        if not (r10_7["strict_converged"] and r9_7["strict_converged"]):
            deg7_all_conv = False
        dE_7 = r9_7["E_tot"] - r10_7["E_tot"]
        dE_5 = [r for r in constrained_cont["arm2_fixed_me_cphys2_living"] if r["id"] == aid][0]["dE_5d9_minus_5d10_Ha"]
        deg7_unc[aid] = {
            "dE_deg5_Ha": dE_5, "dE_deg7_Ha": dE_7, "basis_diff_Ha": abs(dE_7 - dE_5),
            "res_5d10_deg7": r10_7["res"], "res_5d9_deg7": r9_7["res"],
            "both_deg7_converged": bool(r10_7["strict_converged"] and r9_7["strict_converged"]),
        }

    # P0-1 strict crossing adjudication:
    #   1. Locked uncertainty multiplier = 10x unc_max on BOTH bracketing endpoints.
    #   2. Separate constrained continuation quality from unconstrained competing-basin survival!
    #   3. crossing_resolved == True ONLY if constrained continuation is converged & hysteresis-free,
    #      dE reverses sign across endpoints by > 10x unc_max, AND BOTH unconstrained basins survive at
    #      both bracketing endpoints! Otherwise preserve honest single-basin / absent-crossing verdict!
    a2l_rows = constrained_cont["arm2_fixed_me_cphys2_living"]
    dE_lo = a2l_rows[0]["dE_5d9_minus_5d10_Ha"]
    dE_hi = a2l_rows[-1]["dE_5d9_minus_5d10_Ha"]
    unc_max = max(max_hysteresis_Ha, max(v["basis_diff_Ha"] for v in deg7_unc.values()), 1e-6)
    UNC_MULT = 10.0
    constrained_sign_reversal_10x = bool(
        (dE_lo < -UNC_MULT * unc_max and dE_hi > UNC_MULT * unc_max)
        or (dE_lo > UNC_MULT * unc_max and dE_hi < -UNC_MULT * unc_max)
    )
    id_lo, id_hi = alpha_band[0]["id"], alpha_band[-1]["id"]
    unc_lo_arm2_liv = au_unconstrained_summary[id_lo]["arms"]["arm2_fixed_me_cphys2_living"]
    unc_hi_arm2_liv = au_unconstrained_summary[id_hi]["arms"]["arm2_fixed_me_cphys2_living"]
    both_basins_survive_at_brackets = bool(
        unc_lo_arm2_liv["both_unconstrained_basins_survived"]
        and unc_hi_arm2_liv["both_unconstrained_basins_survived"]
    )
    continuation_quality_ok = bool(
        max_hysteresis_Ha < 1e-5 and all_chains_fwd_bwd_conv and deg7_all_conv
    )
    crossing_resolved = bool(
        continuation_quality_ok and constrained_sign_reversal_10x and both_basins_survive_at_brackets
    )
    c_cross_constrained_est = None
    if constrained_sign_reversal_10x:
        for i_r in range(len(a2l_rows) - 1):
            y0, y1 = a2l_rows[i_r]["dE_5d9_minus_5d10_Ha"], a2l_rows[i_r + 1]["dE_5d9_minus_5d10_Ha"]
            if y0 * y1 <= 0.0:
                c0, c1 = a2l_rows[i_r]["c_light"], a2l_rows[i_r + 1]["c_light"]
                c_cross_constrained_est = c0 + (-y0) * (c1 - c0) / (y1 - y0)
                break
    c_cross_est = c_cross_constrained_est if crossing_resolved else None

    pt_recheck = {
        f"{arm_tag}_{'living' if liv else 'frozen'}_{nmod_pt}": {
            "E_tot": raw_au[("pt_hi", arm_tag, liv, nmod_pt)]["E_tot"],
            "res": raw_au[("pt_hi", arm_tag, liv, nmod_pt)]["res"],
            "strict_converged": raw_au[("pt_hi", arm_tag, liv, nmod_pt)]["strict_converged"],
            "occ_l": [round(v, 4) for v in raw_au[("pt_hi", arm_tag, liv, nmod_pt)]["occ_l"]],
        }
        for arm_tag in ("arm1_fixed_au", "arm2_fixed_me_cphys2")
        for liv in (False, True)
        for nmod_pt in ("packing_B2Z_zero_fit", "empirical_angeli_marinova_control")
    }
    pt_all_converged = all(v["strict_converged"] for v in pt_recheck.values())

    # Evaluate Gates C01-C06
    c01_pass = bool(lp094_overlap["all_mod98_nonlinear_ks_bounds_ok"])
    c02_pass = all(
        periodic_arms[a]["n_strict_converged"] == periodic_arms[a]["n_elements"]
        for a in periodic_arms
    )
    c03_pass = bool(
        c03_self["max_c99_hankel_bessel_rel_err"] < 1e-13
        and c03_self["all_fd_lt_1e8"]
        and c03_self["z118_point_zero_density_linear_residual_Ha"] < 1e-10
        and (not any_K_below_vac)
    )
    n_au_attempts = len([k for k in raw_au if k[0] == "au"])
    c04_pass = bool(
        all(raw_au[k]["strict_converged"] for k in raw_au if k[0] == "au")
        and pt_all_converged
    )
    # C05 certifies rigorous continuation & adjudication quality (forward+backward+deg7 converged,
    # zero hysteresis, shared mesh); crossing_resolved is reported separately & strictly!
    c05_pass = bool(continuation_quality_ok)
    b2z_r = periodic_arms["packing_B2Z_zero_fit"]["nist_direct_living_arm2"].get("pearson_r", 0.0)
    emp_r = periodic_arms["empirical_angeli_marinova_control"]["nist_direct_living_arm2"].get("pearson_r", 0.0)
    c06_pass = bool(
        b2z_r > 0.98 and emp_r > 0.98
        and shell_scorecard["all_noble_cliffs_positive"]
        and shell_scorecard["madelung_4s_before_3d_K_Ca"]
        and shell_scorecard["og_Z118_closed_7p6_living"]
    )

    gates = {
        "C01_zero_hidden_empirical_and_mod98_nonlinear_ks_bound": c01_pass,
        "C02_strict_residual_convergence_zero_plateau": c02_pass,
        "C03_ks_K_ge_Kvac_hankel_bessel_zero_rho_and_fd_lt_1e8": c03_pass,
        "C04_au_competing_basin_matrix_and_pt_endpoint": c04_pass,
        "C05_au_shared_mesh_continuation_and_adjudication_quality": c05_pass,
        "C06_nist_and_shell_scorecard_across_arms_and_controls": c06_pass,
    }
    res: Dict[str, Any] = {
        "experiment": "EXP-LP-098C",
        "title": "Dependency-Stripped 118-Element Periodic Table, Strict Convergence & Au Competing-Basin Audit",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean",
        "lean_module_sha256": mod98_sha,
        "script_relpath": str(script_path.relative_to(repo_root)) if script_path.is_relative_to(repo_root) else script_path.name,
        "script_sha256": script_sha,
        "c99_ks_sha256": c99_sha,
        "blas_backend": backend,
        "git_head": git_head, "git_worktree_dirty": git_dirty,
        "mode": "quick_test" if args.quick_test else "confirmatory",
        "provenance_disclosure": (
            "Paper 07D upstream alpha_EM^{-1}(0) band (125.974..143.698, flagship 135.975) comes from "
            "locked EXP-LP-090/091 receipts whose downward RGE running uses PDG-conditioned matching and "
            "a fixed QED offset. All Living arms inherit the single ^4He Skyrmion calibration (R_rms, m) "
            "through the material scale u_* (and r_0 = R_rms(^4He)/4^{1/3} for packing/valley, explicitly "
            "disclosing algebraic R_{4,lat} cancellation). Arm 2 energy conversions use CODATA Ha->eV scaled "
            "by (c_CODATA/c)^2; Arm 1 uses fixed atomic units. Per-element empirical nuclear tables (Z=1..118) "
            "are completely eliminated in packing_B2Z_zero_fit, valley_Bstar_conditional, and ks_point_charge "
            "(which eliminates all nuclear radius parameters while retaining ^4He-calibrated u_*)."
        ),
        "parts": {
            "c03_kernel_selftests": c03_self,
            "lp094_light_nuclei_nonlinear_ks_bound": lp094_overlap,
            "periodic_table_arms": periodic_arms,
            "shell_scorecard": shell_scorecard,
            "signed_screening_violations": signed_screening_violations,
            "any_K_below_Kvac": any_K_below_vac,
            "au_crossing_audit": {
                "n_au_unconstrained_attempts": n_au_attempts,
                "au_shared_edges_bohr": [float(x) for x in au_shared_edges],
                "unconstrained_matrix": au_unconstrained_summary,
                "constrained_continuation": constrained_cont,
                "max_bidirectional_hysteresis_Ha": max_hysteresis_Ha,
                "all_chains_fwd_bwd_converged": all_chains_fwd_bwd_conv,
                "deg7_basis_uncertainty": deg7_unc,
                "deg7_all_converged": deg7_all_conv,
                "continuation_quality_ok": continuation_quality_ok,
                "uncertainty_multiplier_locked": UNC_MULT,
                "unc_max_Ha": unc_max,
                "dE_endpoint_lo_Ha": dE_lo,
                "dE_endpoint_hi_Ha": dE_hi,
                "constrained_sign_reversal_10x": constrained_sign_reversal_10x,
                "both_unconstrained_basins_survive_at_brackets": both_basins_survive_at_brackets,
                "crossing_resolved": crossing_resolved,
                "crossing_c_est_constrained_only": c_cross_constrained_est,
                "crossing_c_est_arm2_living": c_cross_est,
                "pt_upper_endpoint_recheck": pt_recheck,
                "pt_all_strict_converged": pt_all_converged,
            },
        },
        "gates": gates,
        "summary": {
            "gates_passed": sum(1 for v in gates.values() if v),
            "gates_total": len(gates),
            "all_passed": all(gates.values()),
            "elapsed_seconds": time.perf_counter() - t0,
        },
    }

    out_fig = fig_dir / "fig110_exp_lp098c_dependency_stripped_periodic_table_and_au_crossing.png"
    make_figure(res, out_fig)
    res["figure_relpath"] = str(out_fig.relative_to(repo_root)) if out_fig.is_relative_to(repo_root) else out_fig.name
    res["figure_sha256"] = sha256_file(out_fig)
    res["summary"]["elapsed_seconds"] = time.perf_counter() - t0

    out_json = res_dir / "exp_lp098c_results.json"
    out_json.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    (out_json.with_suffix(".json.sha256")).write_text(f"{sha256_file(out_json)}  {out_json.name}\n", encoding="utf-8")
    print(f"\n[EXP-LP-098C] DONE in {res['summary']['elapsed_seconds']:.1f}s — "
          f"Gates {res['summary']['gates_passed']}/{res['summary']['gates_total']} (all_passed={res['summary']['all_passed']})", flush=True)
    print(f"  Au crossing_resolved={crossing_resolved} (dE_lo={dE_lo:+.6f} Ha, dE_hi={dE_hi:+.6f} Ha, c_cross={c_cross_est}, hyst={max_hysteresis_Ha:.2e})", flush=True)


if __name__ == "__main__":
    main()
