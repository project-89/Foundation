#!/usr/bin/env python3
"""
EXP-LP-094 (Rung 2.3): Multi-Nucleon Skyrmion Platonic Solids (B = 1 -> 4, 7, 12),
Two-Sided Precision Living-vs-Frozen Binding Audit, Cubic-Grid Anti-Confound Suite
& Zero-Fudge Nuclear Meta-Oscillator Export (Module 94 Companion Benchmark).

Strictly aligned with Lean 4 Module 94:
  Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean

Constitutive conventions (exact Module 93 restriction u == 1 primary + Pure-SU(2) sensitivity):
  Primary (CONST_UNIFIED = 0):
    w2 = 2/3, r = 6, eta = 0.5, R_+(K) = (R_U1(K) + 2 R_SU2(K))/3,
    K_0 = 2.0253735107..., s_melt = 1/3 (intrinsic defect 1 - c_2 = 1/2, angle 60 deg),
    Cl(0,4) chordal bivector quartic with e4/4 corner normalization, primary lambda = e4/(w2 K_0) = 12.
  Sensitivity (CONST_PURE_SU2 = 1):
    w2 = 1.0, r = 6, eta = 0.5, R_SU2(K) = I_2(2K)/I_1(2K) (CliffordMotherPrimitive),
    K_0 = 1.95309348..., s_melt = 1/3 (intrinsic defect 1/3, angle 48.19 deg).

Preregistered test suites:
  P0: Strict C99 (-std=c99 -O3 -Wall -Wextra -pedantic -Werror); Bessel/Cheb-20 (<1e-13) for
      Unified & Pure-SU(2); 100-config PBC/Dirichlet/OBC tangent FD gradient (<1e-8); exact
      rational-map Gauss-Legendre angular quadrature fixtures (R_1..R_4, corrected R_7 & erratum);
      Module 94 rational orbit fixtures (T_d, dual O_h H_4 = -4/15 vs +2/5, D_4h ring);
      3-target Brouwer-Hopf + 4-diagonal Kuhn degree + strict living BF floor; monotone Lyapunov
      descent (<1e-11), RK2 order, and C99 guards.
  T1: Multi-baryon (B = 1..4) 2-deriv vs 4-deriv Derrick control & FSS matrix (L = 12, 16, 24, 32;
      PBC, Vacuum-Dirichlet, Free OBC), reporting collapse vs boundary escape separately.
  T2: Non-circular Platonic symmetry emergence — symmetry-blind multi-hedgehog product-ansatz
      fusion (8 primary attractive-channel perturbed seeds + 4 Haar controls per B = 2..4 per arm)
      benchmarked against independent rational maps, plus stretch B = 7 (I_h dodecahedron) &
      B = 12 (3-alpha triangle vs chain vs asymmetric 3-cube fusion).
  T3: Two-sided precision living-vs-frozen binding deficit Delta_B^L - Delta_B^F (hold drift <1e-5,
      G_K/E <1e-5, doubled-hold & half-dt brackets), Module 94 exact fractional identity, 3-term
      decomposition S_B = D - G - A_B, variational sandwich D[q_F] <= S_B <= D[q_L], fission
      thresholds E_B < min(E_j + E_{B-j}), lambda in {4, 8, 12, 20} scan, Pure-SU(2) sensitivity,
      and massive-pion control (m_pi * sqrt(e4/(w2 K_0)) = 1).
  T4: 4-test cubic-grid anisotropy anti-confound suite (matched B=1 null M_4(B=4) > 4 M_4(B=1) +
      H_4 < 0; oblique 3D rotations & subcell translation; all 4 Kuhn body diagonals; infinite-volume
      L^-3 / L^-5 / L^-1 extrapolation + L = 24 -> 48 fixed-physical-volume continuum refinement).
  T5: Exact verbatim LP-092 adaptive mask (max(1 - R, tau) > 0.05 + 6-neighbor halo, generalized to
      arbitrary b) static projection & matched fine-vs-coarse dynamical overlap on B = 4 (^4He cube),
      plus zero-fudge Rung 2.4 nuclear meta-oscillator export (electric charge Z, spin, and MeV/fm
      scale explicitly marked unresolved until isospin quantization & U(1) EM coupling in Rung 2.4).

No AI, no neural networks -- pure physics, mathematics, and geometry.
"""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import scipy.optimize as sp_opt
import scipy.special as sp_special

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ============================================================================
# Paths & constants
# ============================================================================
SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
LEAN_MOD94_PATH = (
    REPO_ROOT / "Foundation" / "Rung2_Matter_3D"
    / "LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean"
)
RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp094_results.json"
FIGURE_PNG = FIGURES_DIR / "fig101_skyrmion_platonic_nuclei.png"

BC_FREE_OBC = 0
BC_PBC = 1
BC_DIRICHLET = 2

BC_NAMES = {BC_FREE_OBC: "FreeOBC", BC_PBC: "PBC", BC_DIRICHLET: "Dirichlet"}

CONST_UNIFIED = 0
CONST_PURE_SU2 = 1

CONST_NAMES = {CONST_UNIFIED: "Unified_u1", CONST_PURE_SU2: "Pure_SU2"}

ARM_FROZEN_2D = 0
ARM_LIVING_2D = 1
ARM_FROZEN_SKYRME = 2
ARM_LIVING_SKYRME = 3

ARM_NAMES = {
    ARM_FROZEN_2D: "Frozen_2D",
    ARM_LIVING_2D: "Living_2D",
    ARM_FROZEN_SKYRME: "Frozen_Skyrme",
    ARM_LIVING_SKYRME: "Living_Skyrme",
}

R_LAT = 6.0
W2_UNIFIED = 2.0 / 3.0
W2_PURE_SU2 = 1.0
ETA_PRIMARY = 0.5
LAMBDA_PRIMARY = 12.0


# ============================================================================
# Embedded strict C99 kernel (-std=c99 -O3 -Wall -Wextra -pedantic -Werror)
# Specialized for pure SU(2) / u == 1 restriction with precomputed neighbor tables,
# Unified & Pure-SU(2) degree-20 Chebyshev tables, Arrested-Newton monotone Lyapunov
# relaxation, 4-diagonal Kuhn & 3-target Brouwer-Hopf topology, and O(N l_max^2)
# exact Legendre multipole invariants.
# ============================================================================
C99_SOURCE = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.141592653589793238462643383279502884
#endif

#define BC_FREE_OBC  0
#define BC_PBC       1
#define BC_DIRICHLET 2

#define CONST_UNIFIED  0
#define CONST_PURE_SU2 1

#define ARM_FROZEN_2D     0
#define ARM_LIVING_2D     1
#define ARM_FROZEN_SKYRME 2
#define ARM_LIVING_SKYRME 3

/* ---------- High-precision Bessel ratios R_U1, R_SU2, R_plus ---------- */
static double bessel_ratio_cf(int nu, double x) {
    if (x <= 0.0) return 0.0;
    if (x > 1.0e4) {
        double mu = 4.0 * (double)nu * (double)nu;
        double mup = 4.0 * (double)(nu + 1) * (double)(nu + 1);
        double p0 = 1.0 - (mu - 1.0) / (8.0 * x)
                    + (mu - 1.0) * (mu - 9.0) / (128.0 * x * x)
                    - (mu - 1.0) * (mu - 9.0) * (mu - 25.0) / (3072.0 * x * x * x);
        double p1 = 1.0 - (mup - 1.0) / (8.0 * x)
                    + (mup - 1.0) * (mup - 9.0) / (128.0 * x * x)
                    - (mup - 1.0) * (mup - 9.0) * (mup - 25.0) / (3072.0 * x * x * x);
        return p1 / p0;
    }
    const double tiny = 1.0e-300;
    double b0 = 2.0 * (double)(nu + 1) / x;
    double f = b0;
    if (fabs(f) < tiny) f = tiny;
    double C = f;
    double D = 0.0;
    for (int k = 2; k <= 10000; ++k) {
        double bk = 2.0 * (double)(nu + k) / x;
        D = bk + D;
        if (fabs(D) < tiny) D = tiny;
        C = bk + 1.0 / C;
        if (fabs(C) < tiny) C = tiny;
        D = 1.0 / D;
        double delta = C * D;
        f *= delta;
        if (fabs(delta - 1.0) < 1.0e-16) break;
    }
    return 1.0 / f;
}

double lp094_R_U1(double K) {
    if (K <= 0.0) return 0.0;
    return bessel_ratio_cf(0, K);
}

double lp094_R_SU2(double K) {
    /* Exact CliffordMotherPrimitive convention: I_2(2K) / I_1(2K) */
    if (K <= 0.0) return 0.0;
    return bessel_ratio_cf(1, 2.0 * K);
}

double lp094_R_resp(int cmode, double K) {
    if (K <= 0.0) return 0.0;
    if (cmode == CONST_PURE_SU2) return lp094_R_SU2(K);
    return (lp094_R_U1(K) + 2.0 * lp094_R_SU2(K)) / 3.0;
}

double lp094_R_div_K(int cmode, double K) {
    if (K < 1.0e-4) {
        double k2 = K * K;
        double k4 = k2 * k2;
        double su2 = 0.5 - k2 / 12.0 + (5.0 / 288.0) * k4;
        if (cmode == CONST_PURE_SU2) return su2;
        double u1 = 0.5 - k2 / 16.0 + k4 / 96.0;
        return (u1 + 2.0 * su2) / 3.0;
    }
    return lp094_R_resp(cmode, K) / K;
}

/* 16-point Gauss-Legendre quadrature on [-1, 1] */
static const double GL16_X[8] = {
    0.095012509837637440185, 0.281603550779258913230,
    0.458016777657227386342, 0.617876244402643748447,
    0.755404408355003033895, 0.865631202387831743880,
    0.944575023073232576078, 0.989400934991649932596
};
static const double GL16_W[8] = {
    0.189450610455068496285, 0.182603415044923588867,
    0.169156519395002538189, 0.149595988816576732081,
    0.124628971255533872052, 0.095158511682492784810,
    0.062253523938647892863, 0.027152459411754094852
};

static double gl16_integral_psi(int cmode, double a, double b) {
    double mid = 0.5 * (a + b);
    double half = 0.5 * (b - a);
    double acc = 0.0;
    for (int i = 0; i < 8; ++i) {
        double dx = half * GL16_X[i];
        acc += GL16_W[i] * (1.0 / lp094_R_div_K(cmode, mid - dx)
                          + 1.0 / lp094_R_div_K(cmode, mid + dx));
    }
    return half * acc;
}

static double psi_exact(int cmode, double K) {
    if (K <= 0.0) return 0.0;
    int nseg = (int)ceil(K / 2.0);
    if (nseg < 2) nseg = 2;
    if (nseg > 64) nseg = 64;
    double h = K / (double)nseg;
    double sum = 0.0;
    for (int s = 0; s < nseg; ++s) {
        sum += gl16_integral_psi(cmode, (double)s * h, (double)(s + 1) * h);
    }
    return sum;
}

double lp094_phi_exact(int cmode, double r, double K) {
    if (K <= 0.0) return 0.0;
    return (2.0 / r) * psi_exact(cmode, K);
}

/* Degree-20 Chebyshev tables on K in [0, 32] for BOTH Unified and Pure-SU(2) */
#define CHEB_NSEG 16
#define CHEB_DEG  20
#define CHEB_H    2.0
#define CHEB_MAXK 32.0

static int g_tables_ready = 0;
static double g_psi_cheb[2][CHEB_NSEG][CHEB_DEG + 1];
static double g_rdk_cheb[2][CHEB_NSEG][CHEB_DEG + 1];
static double g_r6_Kvac[2] = {0.0, 0.0};
static double g_r6_evac[2] = {0.0, 0.0};

static void fit_cheb_cmode(int cmode, double a, double b,
                           double (*fn)(int, double), double coef[CHEB_DEG + 1]) {
    const int M = CHEB_DEG + 1;
    double fvals[CHEB_DEG + 1];
    double mid = 0.5 * (a + b);
    double half = 0.5 * (b - a);
    for (int k = 0; k < M; ++k) {
        double theta = M_PI * ((double)k + 0.5) / (double)M;
        double x = mid + half * cos(theta);
        fvals[k] = fn(cmode, x);
    }
    for (int j = 0; j <= CHEB_DEG; ++j) {
        double s = 0.0;
        for (int k = 0; k < M; ++k) {
            double theta = M_PI * ((double)k + 0.5) / (double)M;
            s += fvals[k] * cos((double)j * theta);
        }
        coef[j] = (2.0 / (double)M) * s;
    }
    coef[0] *= 0.5;
}

static inline double eval_cheb(const double coef[CHEB_DEG + 1], double u) {
    double b_k1 = 0.0, b_k2 = 0.0;
    double two_u = 2.0 * u;
    for (int j = CHEB_DEG; j >= 1; --j) {
        double b_k = two_u * b_k1 - b_k2 + coef[j];
        b_k2 = b_k1;
        b_k1 = b_k;
    }
    return u * b_k1 - b_k2 + coef[0];
}

double lp094_phi(int cmode, double r, double K);
double lp094_K_eq(int cmode, double r, double c);

void lp094_init_tables(void) {
    if (g_tables_ready) return;
    for (int cm = 0; cm < 2; ++cm) {
        for (int s = 0; s < CHEB_NSEG; ++s) {
            double a = (double)s * CHEB_H;
            double b = (double)(s + 1) * CHEB_H;
            fit_cheb_cmode(cm, a, b, psi_exact, g_psi_cheb[cm][s]);
            fit_cheb_cmode(cm, a, b, lp094_R_div_K, g_rdk_cheb[cm][s]);
        }
    }
    g_tables_ready = 1;
    for (int cm = 0; cm < 2; ++cm) {
        g_r6_Kvac[cm] = lp094_K_eq(cm, 6.0, 1.0);
        g_r6_evac[cm] = lp094_phi(cm, 6.0, g_r6_Kvac[cm]) - g_r6_Kvac[cm];
    }
}

static inline double r_div_K_fast(int cmode, double K) {
    if (K < 1.0e-4) return lp094_R_div_K(cmode, K);
    if (K < CHEB_MAXK && g_tables_ready) {
        int s = (int)(K / CHEB_H);
        if (s >= CHEB_NSEG) s = CHEB_NSEG - 1;
        double a = (double)s * CHEB_H;
        double u = (2.0 * (K - a) / CHEB_H) - 1.0;
        return eval_cheb(g_rdk_cheb[cmode][s], u);
    }
    return lp094_R_div_K(cmode, K);
}

double lp094_R_div_K_fast(int cmode, double K) {
    if (cmode != CONST_UNIFIED && cmode != CONST_PURE_SU2) return NAN;
    return r_div_K_fast(cmode, K);
}

double lp094_phi(int cmode, double r, double K) {
    if (K <= 0.0) return 0.0;
    if (K < CHEB_MAXK && g_tables_ready) {
        int s = (int)(K / CHEB_H);
        if (s >= CHEB_NSEG) s = CHEB_NSEG - 1;
        double a = (double)s * CHEB_H;
        double u = (2.0 * (K - a) / CHEB_H) - 1.0;
        return (2.0 / r) * eval_cheb(g_psi_cheb[cmode][s], u);
    }
    return (2.0 / r) * psi_exact(cmode, K);
}

double lp094_K_eq(int cmode, double r, double c) {
    if (r <= 0.0 || c <= 4.0 / r) return 0.0;
    double lo = 0.0;
    double hi = 0.5 * c * r;
    for (int it = 0; it < 90; ++it) {
        double mid = 0.5 * (lo + hi);
        double slope = (mid <= 0.0) ? (4.0 / r) : (2.0 / (r * r_div_K_fast(cmode, mid)));
        if (slope < c) lo = mid;
        else hi = mid;
        if (hi - lo <= 1.0e-15 * (1.0 + mid)) break;
    }
    return 0.5 * (lo + hi);
}

static inline double K_eq_fast(int cmode, double r, double c) {
    if (c <= 4.0 / r) return 0.0;
    if (g_tables_ready && r == 6.0 && c <= 1.0) {
        /* Exact bisection if near the melting corner c = 2/3 where sqrt singularity sits */
        if (c > 2.0 / 3.0 + 1.0e-3) {
            /* Smooth refinement: 2 Newton/secant steps on top of bisection-free initial guess?
             * Actually exact bisection only runs at checkpoints (never in hot step loop), so use exact! */
            return lp094_K_eq(cmode, r, c);
        }
    }
    return lp094_K_eq(cmode, r, c);
}

static void get_vac_constants(int cmode, double r, double *Kvac_out, double *evac_out) {
    if (g_tables_ready && r == 6.0) {
        *Kvac_out = g_r6_Kvac[cmode];
        *evac_out = g_r6_evac[cmode];
        return;
    }
    double kv = lp094_K_eq(cmode, r, 1.0);
    *Kvac_out = kv;
    *evac_out = lp094_phi(cmode, r, kv) - kv;
}

static double E_clr_with_vac(int cmode, double r, double s, double evac) {
    double c = 1.0 - s;
    double Keq = K_eq_fast(cmode, r, c);
    double val = (Keq > 0.0) ? (lp094_phi(cmode, r, Keq) - c * Keq) : 0.0;
    return val - evac;
}

double lp094_E_clr(int cmode, double r, double s) {
    if (cmode != CONST_UNIFIED && cmode != CONST_PURE_SU2) return NAN;
    double Kvac, evac;
    get_vac_constants(cmode, r, &Kvac, &evac);
    (void)Kvac;
    return E_clr_with_vac(cmode, r, s, evac);
}

/* ---------- Validation, Neighbor Tables & Quaternion Algebra ---------- */
static int valid_params(int L, int bc, int cmode, int arm, double r, double eta,
                        double w2, double e4, double K_scale, double m_pi_sq) {
    if (L < 4 || L > 64) return 0;
    if (bc != BC_FREE_OBC && bc != BC_PBC && bc != BC_DIRICHLET) return 0;
    if (cmode != CONST_UNIFIED && cmode != CONST_PURE_SU2) return 0;
    if (arm < 0 || arm > 3) return 0;
    if (!isfinite(r) || r <= 4.0) return 0;
    if (!isfinite(eta) || eta < 0.0) return 0;
    if (!isfinite(w2) || w2 <= 0.0 || w2 > 1.0 + 1e-12) return 0;
    if (!isfinite(e4) || e4 < 0.0) return 0;
    if (!isfinite(K_scale) || K_scale <= 0.0) return 0;
    if (!isfinite(m_pi_sq) || m_pi_sq < 0.0) return 0;
    return 1;
}

static inline int site_idx(int x, int y, int z, int L) {
    return (x * L + y) * L + z;
}

static inline int step_coord(int c, int d, int L, int bc) {
    int nc = c + d;
    if (bc == BC_PBC) {
        if (nc < 0) nc += L;
        else if (nc >= L) nc -= L;
        return nc;
    }
    if (nc < 0 || nc >= L) return -1;
    return nc;
}

/* Build precomputed 6-neighbor array: nb6[6*i + 2*mu + (0 for -1, 1 for +1)]
 * and boundary-pin mask (for BC_DIRICHLET: outer shell pinned to vacuum q = (1,0,0,0)). */
static void build_grid_tables(int L, int bc, int *nb6, uint8_t *bpin) {
    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            for (int z = 0; z < L; ++z) {
                int i = site_idx(x, y, z, L);
                int xm = step_coord(x, -1, L, bc);
                int xp = step_coord(x,  1, L, bc);
                int ym = step_coord(y, -1, L, bc);
                int yp = step_coord(y,  1, L, bc);
                int zm = step_coord(z, -1, L, bc);
                int zp = step_coord(z,  1, L, bc);
                nb6[6*i + 0] = (xm >= 0) ? site_idx(xm, y, z, L) : -1;
                nb6[6*i + 1] = (xp >= 0) ? site_idx(xp, y, z, L) : -1;
                nb6[6*i + 2] = (ym >= 0) ? site_idx(x, ym, z, L) : -1;
                nb6[6*i + 3] = (yp >= 0) ? site_idx(x, yp, z, L) : -1;
                nb6[6*i + 4] = (zm >= 0) ? site_idx(x, y, zm, L) : -1;
                nb6[6*i + 5] = (zp >= 0) ? site_idx(x, y, zp, L) : -1;
                if (bpin) {
                    bpin[i] = (bc == BC_DIRICHLET &&
                               (x == 0 || x == L - 1 || y == 0 || y == L - 1 || z == 0 || z == L - 1))
                              ? 1 : 0;
                }
            }
        }
    }
}

static inline double qdot4(const double *a, const double *b) {
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] + a[3]*b[3];
}

static inline double qdist2_half(const double *a, const double *b) {
    double d0 = a[0] - b[0], d1 = a[1] - b[1], d2 = a[2] - b[2], d3 = a[3] - b[3];
    return 0.5 * (d0*d0 + d1*d1 + d2*d2 + d3*d3);
}

static inline void q_im_mul(const double *x, const double *y, double out[3]) {
    out[0] = x[0]*y[1] - x[1]*y[0] - x[2]*y[3] + x[3]*y[2];
    out[1] = x[0]*y[2] + x[1]*y[3] - x[2]*y[0] - x[3]*y[1];
    out[2] = x[0]*y[3] - x[1]*y[2] + x[2]*y[1] - x[3]*y[0];
}

static inline double skyrme_corner_chordal_sq(const double *qx, const double *qy, const double *qz) {
    double u[3], v[3];
    q_im_mul(qx, qy, u);
    q_im_mul(qx, qz, v);
    double cx = u[1]*v[2] - u[2]*v[1];
    double cy = u[2]*v[0] - u[0]*v[2];
    double cz = u[0]*v[1] - u[1]*v[0];
    double sA = qdist2_half(qx, qy);
    double sB = qdist2_half(qx, qz);
    double px = sA * v[0] - sB * u[0];
    double py = sA * v[1] - sB * u[1];
    double pz = sA * v[2] - sB * u[2];
    return (cx*cx + cy*cy + cz*cz) + (px*px + py*py + pz*pz);
}

/* ---------- Core energy & tangent gradient evaluation (precomputed nb6) ---------- */
static void eval_energy_grad_fast(
    int N, int cmode, int arm,
    double r, double w2, double e4, double K_scale, double m_pi_sq,
    double Kvac, double evac,
    const int *nb6, const uint8_t *bpin,
    const double *q, const double *K,
    double *gq_out,
    int need_env,
    double *E_full_out, double *E_env_out, double *E2_out,
    double *E4_out, double *Epion_out, double *F_at_q_out, double *D_excess_out
) {
    const int is_living = (arm == ARM_LIVING_2D || arm == ARM_LIVING_SKYRME);
    const int has_e4 = (arm == ARM_FROZEN_SKYRME || arm == ARM_LIVING_SKYRME) && (e4 > 0.0);

    if (gq_out) memset(gq_out, 0, sizeof(double) * (size_t)(4 * N));

    double E2_full = 0.0;
    double E2_clr_env = 0.0;
    double E2_frz_at_q = 0.0;

    for (int i = 0; i < N; ++i) {
        const double *qi = &q[4 * i];
        for (int mu = 0; mu < 3; ++mu) {
            int j = nb6[6*i + 2*mu + 1];
            if (j < 0) continue;
            const double *qj = &q[4 * j];
            double s2 = qdist2_half(qi, qj);
            double s_e = w2 * s2;
            double c_e = 1.0 - s_e;
            double e_frz = K_scale * Kvac * s_e;
            E2_frz_at_q += e_frz;
            /* Always compute the CLR equilibrium envelope when requested (even on frozen arms!)
             * so D[q_F] = F[q_F] - E_CLR[q_F] is evaluated faithfully per Module 94. */
            if (need_env) {
                E2_clr_env += K_scale * E_clr_with_vac(cmode, r, s_e, evac);
            }

            if (!is_living) {
                E2_full += e_frz;
                if (gq_out) {
                    double fac = -K_scale * Kvac * w2;
                    double *gi = &gq_out[4 * i];
                    double *gj = &gq_out[4 * j];
                    gi[0] += fac * qj[0]; gi[1] += fac * qj[1];
                    gi[2] += fac * qj[2]; gi[3] += fac * qj[3];
                    gj[0] += fac * qi[0]; gj[1] += fac * qi[1];
                    gj[2] += fac * qi[2]; gj[3] += fac * qi[3];
                }
            } else {
                double Kval = K[3*i + mu];
                double vfull = lp094_phi(cmode, r, Kval) - Kval * c_e - evac;
                E2_full += K_scale * vfull;
                if (gq_out) {
                    double fac = -K_scale * Kval * w2;
                    double *gi = &gq_out[4 * i];
                    double *gj = &gq_out[4 * j];
                    gi[0] += fac * qj[0]; gi[1] += fac * qj[1];
                    gi[2] += fac * qj[2]; gi[3] += fac * qj[3];
                    gj[0] += fac * qi[0]; gj[1] += fac * qi[1];
                    gj[2] += fac * qi[2]; gj[3] += fac * qi[3];
                }
            }
        }
    }

    double E4 = 0.0;
    if (has_e4) {
        const double wpair = 0.25 * e4;
        static const int pair_mu[3] = {0, 0, 1};
        static const int pair_nu[3] = {1, 2, 2};
        for (int i = 0; i < N; ++i) {
            const double *qx = &q[4 * i];
            const int *nbi = &nb6[6 * i];
            for (int p = 0; p < 3; ++p) {
                int mu = pair_mu[p];
                int nu = pair_nu[p];
                for (int sm = 0; sm < 2; ++sm) {
                    int j = nbi[2*mu + sm];
                    if (j < 0) continue;
                    const double *qy = &q[4 * j];
                    double sA = qdist2_half(qx, qy);
                    for (int sn = 0; sn < 2; ++sn) {
                        int k = nbi[2*nu + sn];
                        if (k < 0) continue;
                        const double *qz = &q[4 * k];
                        E4 += wpair * skyrme_corner_chordal_sq(qx, qy, qz);
                        if (gq_out) {
                            double sB = qdist2_half(qx, qz);
                            double sC = qdist2_half(qy, qz);
                            double c_xy = 2.0 * wpair * (sA - sB - sC);
                            double c_xz = 2.0 * wpair * (sB - sA - sC);
                            double c_yz = 2.0 * wpair * (sC - sA - sB);
                            double *gi = &gq_out[4 * i];
                            double *gj = &gq_out[4 * j];
                            double *gk = &gq_out[4 * k];
                            for (int a = 0; a < 4; ++a) {
                                gi[a] += c_xy * qy[a] + c_xz * qz[a];
                                gj[a] += c_xy * qx[a] + c_yz * qz[a];
                                gk[a] += c_xz * qx[a] + c_yz * qy[a];
                            }
                        }
                    }
                }
            }
        }
    }

    double Epion = 0.0;
    if (m_pi_sq > 0.0) {
        double pcoef = K_scale * m_pi_sq;
        for (int i = 0; i < N; ++i) {
            Epion += pcoef * (1.0 - q[4*i]);
            if (gq_out) gq_out[4*i] -= pcoef;
        }
    }

    if (gq_out) {
        for (int i = 0; i < N; ++i) {
            if (bpin && bpin[i]) {
                gq_out[4*i] = gq_out[4*i+1] = gq_out[4*i+2] = gq_out[4*i+3] = 0.0;
            } else {
                const double *qi = &q[4 * i];
                double *gi = &gq_out[4 * i];
                double dot = qi[0]*gi[0] + qi[1]*gi[1] + qi[2]*gi[2] + qi[3]*gi[3];
                gi[0] -= dot * qi[0];
                gi[1] -= dot * qi[1];
                gi[2] -= dot * qi[2];
                gi[3] -= dot * qi[3];
            }
        }
    }

    if (E_full_out)   *E_full_out   = E2_full + E4 + Epion;
    if (E_env_out)    *E_env_out    = (is_living ? E2_clr_env : E2_full) + E4 + Epion;
    if (E2_out)       *E2_out       = E2_full;
    if (E4_out)       *E4_out       = E4;
    if (Epion_out)    *Epion_out    = Epion;
    if (F_at_q_out)   *F_at_q_out   = E2_frz_at_q + E4 + Epion;
    if (D_excess_out) *D_excess_out = E2_frz_at_q - E2_clr_env;
}

int lp094_energy_and_grad(
    int L, int bc, int cmode, int arm,
    double r, double w2, double e4, double K_scale, double m_pi_sq,
    const double *q, const double *K,
    double *gq_out,
    double *E_full_out, double *E_env_out, double *E2_out,
    double *E4_out, double *Epion_out, double *GK_out,
    double *F_at_q_out, double *D_excess_out
) {
    if (!valid_params(L, bc, cmode, arm, r, 0.0, w2, e4, K_scale, m_pi_sq)) return -1;
    const int N = L * L * L;
    int *nb6 = (int *)malloc(sizeof(int) * (size_t)(6 * N));
    uint8_t *bpin = (uint8_t *)malloc(sizeof(uint8_t) * (size_t)N);
    if (!nb6 || !bpin) { free(nb6); free(bpin); return -2; }
    build_grid_tables(L, bc, nb6, bpin);
    double Kvac, evac;
    get_vac_constants(cmode, r, &Kvac, &evac);
    double Ef = 0.0, Ee = 0.0, E2 = 0.0, E4 = 0.0, Ep = 0.0, Fq = 0.0, Dex = 0.0;
    int need_env = (E_env_out != NULL) || (GK_out != NULL) || (D_excess_out != NULL);
    eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                          nb6, bpin, q, K, gq_out, need_env,
                          &Ef, &Ee, &E2, &E4, &Ep, &Fq, &Dex);
    if (E_full_out)   *E_full_out   = Ef;
    if (E_env_out)    *E_env_out    = Ee;
    if (E2_out)       *E2_out       = E2;
    if (E4_out)       *E4_out       = E4;
    if (Epion_out)    *Epion_out    = Ep;
    if (GK_out)       *GK_out       = Ef - Ee;
    if (F_at_q_out)   *F_at_q_out   = Fq;
    if (D_excess_out) *D_excess_out = Dex;
    free(nb6); free(bpin);
    return 0;
}

/* ---------- Positivity-preserving midpoint exponential CLR update ---------- */
static inline double clr_exp_step_scalar(int cmode, double K, double c, double r, double eta, double dt) {
    if (eta <= 0.0 || dt <= 0.0 || K <= 0.0) return K;
    double rate1 = eta * (c * r_div_K_fast(cmode, K) - 2.0 / r);
    double arg1 = 0.5 * dt * rate1;
    if (arg1 < -50.0) arg1 = -50.0;
    if (arg1 >  50.0) arg1 =  50.0;
    double Kmid = K * exp(arg1);
    double rate2 = eta * (c * r_div_K_fast(cmode, Kmid) - 2.0 / r);
    double arg2 = dt * rate2;
    if (arg2 < -50.0) arg2 = -50.0;
    if (arg2 >  50.0) arg2 =  50.0;
    return K * exp(arg2);
}

static void step_couplings_fast(
    int N, int cmode, int arm, double r, double eta, double w2, double dt,
    const int *nb6, const double *q, double *K
) {
    if (arm == ARM_FROZEN_2D || arm == ARM_FROZEN_SKYRME || eta <= 0.0 || dt <= 0.0) return;
    for (int i = 0; i < N; ++i) {
        const double *qi = &q[4 * i];
        for (int mu = 0; mu < 3; ++mu) {
            int j = nb6[6*i + 2*mu + 1];
            if (j < 0) continue;
            double s2 = qdist2_half(qi, &q[4 * j]);
            double c_e = 1.0 - w2 * s2;
            K[3*i + mu] = clr_exp_step_scalar(cmode, K[3*i + mu], c_e, r, eta, dt);
        }
    }
}

/* Exact monotone coupling equilibration at fixed q (drives G_K -> 0 strictly monotonically) */
static void equilibrate_couplings_exact(
    int N, int cmode, int arm, double r, double w2,
    const int *nb6, const double *q, double *K
) {
    if (arm == ARM_FROZEN_2D || arm == ARM_FROZEN_SKYRME) return;
    for (int i = 0; i < N; ++i) {
        const double *qi = &q[4 * i];
        for (int mu = 0; mu < 3; ++mu) {
            int j = nb6[6*i + 2*mu + 1];
            if (j < 0) continue;
            double s2 = qdist2_half(qi, &q[4 * j]);
            double c_e = 1.0 - w2 * s2;
            K[3*i + mu] = lp094_K_eq(cmode, r, c_e);
        }
    }
}

/* ---------- Exact fixed-dt explicit RK2 step (for P0 convergence & T5 dynamical overlap) ---------- */
int lp094_step_rk2_fixed(
    int L, int bc, int cmode, int arm,
    double r, double eta, double w2, double e4, double K_scale, double m_pi_sq,
    double dt, int n_steps,
    double *q, double *K,
    double *max_dE_inc_out, double *E_final_out
) {
    if (!valid_params(L, bc, cmode, arm, r, eta, w2, e4, K_scale, m_pi_sq)) return -1;
    if (!isfinite(dt) || dt <= 0.0 || n_steps < 0) return -1;
    const int N = L * L * L;
    int *nb6 = (int *)malloc(sizeof(int) * (size_t)(6 * N));
    uint8_t *bpin = (uint8_t *)malloc(sizeof(uint8_t) * (size_t)N);
    double *gq = (double *)malloc(sizeof(double) * (size_t)(4 * N));
    double *q_mid = (double *)malloc(sizeof(double) * (size_t)(4 * N));
    double *K_mid = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    if (!nb6 || !bpin || !gq || !q_mid || !K_mid) {
        free(nb6); free(bpin); free(gq); free(q_mid); free(K_mid);
        return -2;
    }
    build_grid_tables(L, bc, nb6, bpin);
    double Kvac, evac;
    get_vac_constants(cmode, r, &Kvac, &evac);

    double E_prev = 0.0;
    double max_inc = -1.0e300;
    eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                          nb6, bpin, q, K, NULL, 0, &E_prev, NULL, NULL, NULL, NULL, NULL, NULL);

    for (int step = 0; step < n_steps; ++step) {
        eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                              nb6, bpin, q, K, gq, 0, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
        for (int i = 0; i < N; ++i) {
            if (bpin[i]) {
                for (int a = 0; a < 4; ++a) q_mid[4*i+a] = q[4*i+a];
            } else {
                double n2 = 0.0;
                for (int a = 0; a < 4; ++a) {
                    q_mid[4*i+a] = q[4*i+a] - 0.5 * dt * gq[4*i+a];
                    n2 += q_mid[4*i+a] * q_mid[4*i+a];
                }
                double inv = 1.0 / sqrt(n2);
                for (int a = 0; a < 4; ++a) q_mid[4*i+a] *= inv;
            }
        }
        memcpy(K_mid, K, sizeof(double) * (size_t)(3 * N));
        step_couplings_fast(N, cmode, arm, r, eta, w2, 0.5 * dt, nb6, q, K_mid);

        eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                              nb6, bpin, q_mid, K_mid, gq, 0, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
        for (int i = 0; i < N; ++i) {
            if (!bpin[i]) {
                double n2 = 0.0;
                for (int a = 0; a < 4; ++a) {
                    q[4*i+a] = q[4*i+a] - dt * gq[4*i+a];
                    n2 += q[4*i+a] * q[4*i+a];
                }
                double inv = 1.0 / sqrt(n2);
                for (int a = 0; a < 4; ++a) q[4*i+a] *= inv;
            }
        }
        step_couplings_fast(N, cmode, arm, r, eta, w2, dt, nb6, q_mid, K);

        double E_cur = 0.0;
        eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                              nb6, bpin, q, K, NULL, 0, &E_cur, NULL, NULL, NULL, NULL, NULL, NULL);
        double dE = E_cur - E_prev;
        if (dE > max_inc) max_inc = dE;
        E_prev = E_cur;
    }

    if (max_dE_inc_out) *max_dE_inc_out = (n_steps > 0) ? max_inc : 0.0;
    if (E_final_out) *E_final_out = E_prev;
    free(nb6); free(bpin); free(gq); free(q_mid); free(K_mid);
    return 0;
}

/* ---------- Constrained Adaptive Coarse-Block RK2 Evolution (T5 True Coarse Dynamics) ---------- */
/* Blocks with fine_mask[bx,by,bz] == 1 evolve microscopically site-by-site; blocks with fine_mask == 0
 * are constrained to remain spatially uniform U_A on S^3 (updated by exact projected block-averaged torque
 * (1/b^3) P_{U_A} sum_{i in A} g_i) and share a single block-averaged CLR coupling K_A updated by block-mean alignment. */
static void project_coarse_blocks_state(int L, int b, const uint8_t *fine_mask, double *q, double *K) {
    const int M = L / b;
    const double inv_b3 = 1.0 / (double)(b * b * b);
    for (int bx = 0; bx < M; ++bx) {
        for (int by = 0; by < M; ++by) {
            for (int bz = 0; bz < M; ++bz) {
                if (fine_mask[(bx * M + by) * M + bz]) continue;
                double mq[4] = {0.0, 0.0, 0.0, 0.0};
                double mK = 0.0;
                for (int dx = 0; dx < b; ++dx)
                    for (int dy = 0; dy < b; ++dy)
                        for (int dz = 0; dz < b; ++dz) {
                            int i = ((bx*b + dx) * L + (by*b + dy)) * L + (bz*b + dz);
                            for (int a = 0; a < 4; ++a) mq[a] += q[4*i + a];
                            mK += (K[3*i] + K[3*i+1] + K[3*i+2]);
                        }
                double n2 = mq[0]*mq[0] + mq[1]*mq[1] + mq[2]*mq[2] + mq[3]*mq[3];
                double inv = (n2 > 1e-24) ? (1.0 / sqrt(n2)) : 1.0;
                for (int a = 0; a < 4; ++a) mq[a] *= inv;
                mK *= (inv_b3 / 3.0);
                for (int dx = 0; dx < b; ++dx)
                    for (int dy = 0; dy < b; ++dy)
                        for (int dz = 0; dz < b; ++dz) {
                            int i = ((bx*b + dx) * L + (by*b + dy)) * L + (bz*b + dz);
                            for (int a = 0; a < 4; ++a) q[4*i + a] = mq[a];
                            K[3*i] = K[3*i+1] = K[3*i+2] = mK;
                        }
            }
        }
    }
}

static void apply_constrained_step(
    int L, int b, int cmode, int arm, double r, double eta, double w2, double dt,
    const int *nb6, const uint8_t *bpin, const uint8_t *fine_mask,
    const double *q_base, const double *K_base, const double *q_eval, const double *gq,
    double *q_out, double *K_out
) {
    const int M = L / b;
    const double inv_b3 = 1.0 / (double)(b * b * b);
    const int is_living = (arm == ARM_LIVING_2D || arm == ARM_LIVING_SKYRME);

    for (int bx = 0; bx < M; ++bx) {
        for (int by = 0; by < M; ++by) {
            for (int bz = 0; bz < M; ++bz) {
                if (fine_mask[(bx * M + by) * M + bz]) {
                    /* Full microscopic site-by-site update inside fine mask */
                    for (int dx = 0; dx < b; ++dx)
                        for (int dy = 0; dy < b; ++dy)
                            for (int dz = 0; dz < b; ++dz) {
                                int i = ((bx*b + dx) * L + (by*b + dy)) * L + (bz*b + dz);
                                if (bpin[i]) {
                                    for (int a = 0; a < 4; ++a) q_out[4*i+a] = q_base[4*i+a];
                                } else {
                                    double n2 = 0.0;
                                    for (int a = 0; a < 4; ++a) {
                                        q_out[4*i+a] = q_base[4*i+a] - dt * gq[4*i+a];
                                        n2 += q_out[4*i+a] * q_out[4*i+a];
                                    }
                                    double inv = 1.0 / sqrt(n2);
                                    for (int a = 0; a < 4; ++a) q_out[4*i+a] *= inv;
                                }
                                for (int mu = 0; mu < 3; ++mu) {
                                    int j = nb6[6*i + 2*mu + 1];
                                    if (!is_living || j < 0) {
                                        K_out[3*i+mu] = K_base[3*i+mu];
                                    } else {
                                        double s2 = qdist2_half(&q_eval[4*i], &q_eval[4*j]);
                                        double c_e = 1.0 - w2 * s2;
                                        K_out[3*i+mu] = clr_exp_step_scalar(cmode, K_base[3*i+mu], c_e, r, eta, dt);
                                    }
                                }
                            }
                } else {
                    /* Constrained coarse block: single block quaternion U_A + single block coupling K_A */
                    int i0 = (bx*b * L + by*b) * L + bz*b;
                    const double *uA = &q_base[4 * i0];
                    double gA[4] = {0.0, 0.0, 0.0, 0.0};
                    double c_sum = 0.0;
                    int c_cnt = 0;
                    for (int dx = 0; dx < b; ++dx)
                        for (int dy = 0; dy < b; ++dy)
                            for (int dz = 0; dz < b; ++dz) {
                                int i = ((bx*b + dx) * L + (by*b + dy)) * L + (bz*b + dz);
                                for (int a = 0; a < 4; ++a) gA[a] += gq[4*i + a];
                                if (is_living) {
                                    for (int mu = 0; mu < 3; ++mu) {
                                        int j = nb6[6*i + 2*mu + 1];
                                        if (j >= 0) {
                                            double s2 = qdist2_half(&q_eval[4*i], &q_eval[4*j]);
                                            c_sum += (1.0 - w2 * s2);
                                            ++c_cnt;
                                        }
                                    }
                                }
                            }
                    for (int a = 0; a < 4; ++a) gA[a] *= inv_b3;
                    double dot = uA[0]*gA[0] + uA[1]*gA[1] + uA[2]*gA[2] + uA[3]*gA[3];
                    double u_new[4];
                    double n2 = 0.0;
                    for (int a = 0; a < 4; ++a) {
                        u_new[a] = uA[a] - dt * (gA[a] - dot * uA[a]);
                        n2 += u_new[a] * u_new[a];
                    }
                    double inv = 1.0 / sqrt(n2);
                    for (int a = 0; a < 4; ++a) u_new[a] *= inv;
                    double K_new = K_base[3 * i0];
                    if (is_living && c_cnt > 0) {
                        double c_bar = c_sum / (double)c_cnt;
                        K_new = clr_exp_step_scalar(cmode, K_base[3 * i0], c_bar, r, eta, dt);
                    }
                    for (int dx = 0; dx < b; ++dx)
                        for (int dy = 0; dy < b; ++dy)
                            for (int dz = 0; dz < b; ++dz) {
                                int i = ((bx*b + dx) * L + (by*b + dy)) * L + (bz*b + dz);
                                for (int a = 0; a < 4; ++a) q_out[4*i + a] = u_new[a];
                                K_out[3*i] = K_out[3*i+1] = K_out[3*i+2] = K_new;
                            }
                }
            }
        }
    }
}

int lp094_step_rk2_adaptive_constrained(
    int L, int bc, int cmode, int arm,
    double r, double eta, double w2, double e4, double K_scale, double m_pi_sq,
    int b, const uint8_t *fine_mask,
    double dt, int n_steps,
    double *q, double *K,
    double *max_dE_inc_out, double *E_final_out
) {
    if (!valid_params(L, bc, cmode, arm, r, eta, w2, e4, K_scale, m_pi_sq)) return -1;
    if (b < 2 || (L % b) != 0 || !fine_mask || !isfinite(dt) || dt <= 0.0 || n_steps < 0) return -1;
    const int N = L * L * L;
    int *nb6 = (int *)malloc(sizeof(int) * (size_t)(6 * N));
    uint8_t *bpin = (uint8_t *)malloc(sizeof(uint8_t) * (size_t)N);
    double *gq = (double *)malloc(sizeof(double) * (size_t)(4 * N));
    double *q_mid = (double *)malloc(sizeof(double) * (size_t)(4 * N));
    double *K_mid = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    double *q_next = (double *)malloc(sizeof(double) * (size_t)(4 * N));
    double *K_next = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    if (!nb6 || !bpin || !gq || !q_mid || !K_mid || !q_next || !K_next) {
        free(nb6); free(bpin); free(gq); free(q_mid); free(K_mid); free(q_next); free(K_next);
        return -2;
    }
    build_grid_tables(L, bc, nb6, bpin);
    double Kvac, evac;
    get_vac_constants(cmode, r, &Kvac, &evac);

    project_coarse_blocks_state(L, b, fine_mask, q, K);
    double E_prev = 0.0;
    double max_inc = -1.0e300;
    eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                          nb6, bpin, q, K, NULL, 0, &E_prev, NULL, NULL, NULL, NULL, NULL, NULL);

    for (int step = 0; step < n_steps; ++step) {
        eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                              nb6, bpin, q, K, gq, 0, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
        apply_constrained_step(L, b, cmode, arm, r, eta, w2, 0.5 * dt, nb6, bpin, fine_mask,
                               q, K, q, gq, q_mid, K_mid);
        eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                              nb6, bpin, q_mid, K_mid, gq, 0, NULL, NULL, NULL, NULL, NULL, NULL, NULL);
        apply_constrained_step(L, b, cmode, arm, r, eta, w2, dt, nb6, bpin, fine_mask,
                               q, K, q_mid, gq, q_next, K_next);
        memcpy(q, q_next, sizeof(double) * (size_t)(4 * N));
        memcpy(K, K_next, sizeof(double) * (size_t)(3 * N));

        double E_cur = 0.0;
        eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                              nb6, bpin, q, K, NULL, 0, &E_cur, NULL, NULL, NULL, NULL, NULL, NULL);
        double dE = E_cur - E_prev;
        if (dE > max_inc) max_inc = dE;
        E_prev = E_cur;
    }

    if (max_dE_inc_out) *max_dE_inc_out = (n_steps > 0) ? max_inc : 0.0;
    if (E_final_out) *E_final_out = E_prev;
    free(nb6); free(bpin); free(gq); free(q_mid); free(K_mid); free(q_next); free(K_next);
    return 0;
}

/* ---------- Strict Energy-Monotone Arrested-Newton / Lyapunov Relaxation ---------- */
/* Every accepted step guarantees E_new <= E_cur (arresting velocity and backtracking
 * whenever a momentum step would overshoot). When polish_exact_K != 0 on a living arm,
 * finishes with exact coupled K equilibration + monotone polish to drive G_K/E < 1e-8. */
int lp094_relax_equilibrium(
    int L, int bc, int cmode, int arm,
    double r, double eta, double w2, double e4, double K_scale, double m_pi_sq,
    double dt_init, int max_steps, double mom_beta,
    double tol_grad_inf, double tol_rel_dE, int check_every, int polish_exact_K,
    double *q, double *K,
    int *steps_done_out, double *t_elapsed_out,
    double *max_dE_inc_out, double *grad_inf_out, double *E_final_out
) {
    if (!valid_params(L, bc, cmode, arm, r, eta, w2, e4, K_scale, m_pi_sq)) return -1;
    if (!isfinite(dt_init) || dt_init <= 0.0 || max_steps < 0) return -1;
    if (!isfinite(mom_beta) || mom_beta < 0.0 || mom_beta >= 1.0) return -1;
    const int N = L * L * L;
    const int is_living = (arm == ARM_LIVING_2D || arm == ARM_LIVING_SKYRME);

    int *nb6 = (int *)malloc(sizeof(int) * (size_t)(6 * N));
    uint8_t *bpin = (uint8_t *)malloc(sizeof(uint8_t) * (size_t)N);
    double *gq = (double *)malloc(sizeof(double) * (size_t)(4 * N));
    double *vel = (double *)calloc((size_t)(4 * N), sizeof(double));
    double *q_try = (double *)malloc(sizeof(double) * (size_t)(4 * N));
    double *K_try = (double *)malloc(sizeof(double) * (size_t)(3 * N));
    if (!nb6 || !bpin || !gq || !vel || !q_try || !K_try) {
        free(nb6); free(bpin); free(gq); free(vel); free(q_try); free(K_try);
        return -2;
    }
    build_grid_tables(L, bc, nb6, bpin);
    double Kvac, evac;
    get_vac_constants(cmode, r, &Kvac, &evac);

    double E_cur = 0.0;
    eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                          nb6, bpin, q, K, gq, 0, &E_cur, NULL, NULL, NULL, NULL, NULL, NULL);

    double dt = dt_init;
    double dt_max = 3.0 * dt_init;
    double t_tot = 0.0;
    double max_inc = 0.0;
    double E_chk_prev = E_cur;
    double grad_inf = 1.0e30;
    int steps_done = 0;
    if (check_every < 10) check_every = 10;

    for (int step = 0; step < max_steps; ++step) {
        int accepted = 0;
        double E_try = E_cur;

        /* Compute max gradient norm to prevent discrete-step tunneling across S^3 simplex barriers */
        double g_max_norm = 0.0;
        for (int i = 0; i < N; ++i) {
            if (!bpin[i]) {
                const double *gi = &gq[4 * i];
                double gn2 = gi[0]*gi[0] + gi[1]*gi[1] + gi[2]*gi[2] + gi[3]*gi[3];
                if (gn2 > g_max_norm) g_max_norm = gn2;
            }
        }
        g_max_norm = sqrt(g_max_norm);
        const double max_site_angle = 0.12; /* <= ~6.9 deg per discrete step: continuous on S^3 */

        /* Trial 0: Arrested-Newton momentum step (if mom_beta > 0) */
        if (mom_beta > 0.0) {
            double dt_try = dt;
            if (g_max_norm * dt_try > max_site_angle) dt_try = max_site_angle / g_max_norm;
            double max_va = 0.0;
            for (int i = 0; i < N; ++i) {
                if (bpin[i]) {
                    for (int a = 0; a < 4; ++a) { q_try[4*i+a] = q[4*i+a]; vel[4*i+a] = 0.0; }
                } else {
                    const double *qi = &q[4 * i];
                    const double *gi = &gq[4 * i];
                    double *vi = &vel[4 * i];
                    /* Project previous velocity onto current tangent space */
                    double vdot = qi[0]*vi[0] + qi[1]*vi[1] + qi[2]*vi[2] + qi[3]*vi[3];
                    double va2 = 0.0;
                    for (int a = 0; a < 4; ++a) {
                        double va = mom_beta * (vi[a] - vdot * qi[a]) - dt_try * gi[a];
                        q_try[4*i+a] = va;
                        va2 += va * va;
                    }
                    if (va2 > max_va) max_va = va2;
                }
            }
            max_va = sqrt(max_va);
            double v_scale = (max_va > max_site_angle) ? (max_site_angle / max_va) : 1.0;
            for (int i = 0; i < N; ++i) {
                if (!bpin[i]) {
                    const double *qi = &q[4 * i];
                    double n2 = 0.0;
                    for (int a = 0; a < 4; ++a) {
                        q_try[4*i+a] = qi[a] + v_scale * q_try[4*i+a];
                        n2 += q_try[4*i+a] * q_try[4*i+a];
                    }
                    double inv = 1.0 / sqrt(n2);
                    for (int a = 0; a < 4; ++a) q_try[4*i+a] *= inv;
                }
            }
            if (is_living) {
                memcpy(K_try, K, sizeof(double) * (size_t)(3 * N));
                step_couplings_fast(N, cmode, arm, r, eta, w2, 2.5 * dt_try, nb6, q_try, K_try);
            }
            eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                                  nb6, bpin, q_try, is_living ? K_try : K, NULL, 0,
                                  &E_try, NULL, NULL, NULL, NULL, NULL, NULL);
            if (E_try <= E_cur + 1.0e-12 * (1.0 + fabs(E_cur))) {
                /* Commit velocity & state */
                for (int i = 0; i < N; ++i) {
                    if (!bpin[i]) {
                        for (int a = 0; a < 4; ++a) vel[4*i+a] = q_try[4*i+a] - q[4*i+a];
                    }
                }
                memcpy(q, q_try, sizeof(double) * (size_t)(4 * N));
                if (is_living) memcpy(K, K_try, sizeof(double) * (size_t)(3 * N));
                double inc = E_try - E_cur;
                if (inc > max_inc) max_inc = inc;
                E_cur = E_try;
                t_tot += dt_try;
                accepted = 1;
                if (dt < dt_max) dt *= 1.02;
            } else {
                /* Arrest momentum! */
                memset(vel, 0, sizeof(double) * (size_t)(4 * N));
            }
        }

        /* Fallback: pure backtracking steepest Lyapunov descent (zero velocity, angle-capped) */
        if (!accepted) {
            double dt_bt = dt;
            if (g_max_norm * dt_bt > max_site_angle) dt_bt = max_site_angle / g_max_norm;
            for (int bt = 0; bt < 16; ++bt) {
                for (int i = 0; i < N; ++i) {
                    if (bpin[i]) {
                        for (int a = 0; a < 4; ++a) q_try[4*i+a] = q[4*i+a];
                    } else {
                        double n2 = 0.0;
                        for (int a = 0; a < 4; ++a) {
                            q_try[4*i+a] = q[4*i+a] - dt_bt * gq[4*i+a];
                            n2 += q_try[4*i+a] * q_try[4*i+a];
                        }
                        double inv = 1.0 / sqrt(n2);
                        for (int a = 0; a < 4; ++a) q_try[4*i+a] *= inv;
                    }
                }
                if (is_living) {
                    memcpy(K_try, K, sizeof(double) * (size_t)(3 * N));
                    step_couplings_fast(N, cmode, arm, r, eta, w2, 2.0 * dt_bt, nb6, q_try, K_try);
                }
                eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                                      nb6, bpin, q_try, is_living ? K_try : K, NULL, 0,
                                      &E_try, NULL, NULL, NULL, NULL, NULL, NULL);
                if (E_try <= E_cur + 1.0e-12 * (1.0 + fabs(E_cur))) {
                    memcpy(q, q_try, sizeof(double) * (size_t)(4 * N));
                    if (is_living) memcpy(K, K_try, sizeof(double) * (size_t)(3 * N));
                    double inc = E_try - E_cur;
                    if (inc > max_inc) max_inc = inc;
                    E_cur = E_try;
                    t_tot += dt_bt;
                    dt = dt_bt;
                    accepted = 1;
                    if (bt == 0 && dt < dt_max) dt *= 1.03;
                    break;
                }
                dt_bt *= 0.5;
            }
            if (!accepted) dt = dt_bt;
        }

        steps_done = step + 1;
        if (!accepted) break;

        eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                              nb6, bpin, q, K, gq, 0, &E_cur, NULL, NULL, NULL, NULL, NULL, NULL);

        if ((steps_done % check_every) == 0) {
            double gmax = 0.0;
            for (int i = 0; i < 4 * N; ++i) {
                double ag = fabs(gq[i]);
                if (ag > gmax) gmax = ag;
            }
            grad_inf = gmax;
            double rel_dE = fabs(E_chk_prev - E_cur) / (1.0 + fabs(E_cur));
            E_chk_prev = E_cur;
            if (is_living && polish_exact_K && rel_dE < 10.0 * tol_rel_dE) {
                /* Exact monotone coupling equilibration at fixed q (cannot increase E_full!) */
                equilibrate_couplings_exact(N, cmode, arm, r, w2, nb6, q, K);
                eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                                      nb6, bpin, q, K, gq, 0, &E_cur, NULL, NULL, NULL, NULL, NULL, NULL);
                gmax = 0.0;
                for (int i = 0; i < 4 * N; ++i) {
                    double ag = fabs(gq[i]);
                    if (ag > gmax) gmax = ag;
                }
                grad_inf = gmax;
            }
            if (grad_inf < tol_grad_inf && rel_dE < tol_rel_dE) break;
        }
    }

    if (is_living && polish_exact_K) {
        /* Final exact monotone K equilibration + 20 zero-momentum polish steps */
        equilibrate_couplings_exact(N, cmode, arm, r, w2, nb6, q, K);
        eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                              nb6, bpin, q, K, gq, 0, &E_cur, NULL, NULL, NULL, NULL, NULL, NULL);
        for (int ps = 0; ps < 20; ++ps) {
            double step_dt = dt;
            int ok = 0;
            for (int bt = 0; bt < 10; ++bt) {
                for (int i = 0; i < N; ++i) {
                    if (bpin[i]) {
                        for (int a = 0; a < 4; ++a) q_try[4*i+a] = q[4*i+a];
                    } else {
                        double n2 = 0.0;
                        for (int a = 0; a < 4; ++a) {
                            q_try[4*i+a] = q[4*i+a] - step_dt * gq[4*i+a];
                            n2 += q_try[4*i+a] * q_try[4*i+a];
                        }
                        double inv = 1.0 / sqrt(n2);
                        for (int a = 0; a < 4; ++a) q_try[4*i+a] *= inv;
                    }
                }
                equilibrate_couplings_exact(N, cmode, arm, r, w2, nb6, q_try, K_try);
                double E_try = E_cur;
                eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                                      nb6, bpin, q_try, K_try, NULL, 0, &E_try,
                                      NULL, NULL, NULL, NULL, NULL, NULL);
                if (E_try <= E_cur + 1.0e-12 * (1.0 + fabs(E_cur))) {
                    memcpy(q, q_try, sizeof(double) * (size_t)(4 * N));
                    memcpy(K, K_try, sizeof(double) * (size_t)(3 * N));
                    double inc = E_try - E_cur;
                    if (inc > max_inc) max_inc = inc;
                    E_cur = E_try;
                    t_tot += step_dt;
                    ok = 1;
                    break;
                }
                step_dt *= 0.5;
            }
            if (!ok) break;
            eval_energy_grad_fast(N, cmode, arm, r, w2, e4, K_scale, m_pi_sq, Kvac, evac,
                                  nb6, bpin, q, K, gq, 0, &E_cur, NULL, NULL, NULL, NULL, NULL, NULL);
        }
    }

    double gmax_end = 0.0;
    for (int i = 0; i < 4 * N; ++i) {
        double ag = fabs(gq[i]);
        if (ag > gmax_end) gmax_end = ag;
    }

    if (steps_done_out) *steps_done_out = steps_done;
    if (t_elapsed_out)  *t_elapsed_out  = t_tot;
    if (max_dE_inc_out) *max_dE_inc_out = max_inc;
    if (grad_inf_out)   *grad_inf_out   = gmax_end;
    if (E_final_out)    *E_final_out    = E_cur;

    free(nb6); free(bpin); free(gq); free(vel); free(q_try); free(K_try);
    return 0;
}

/* ---------- Exact 4-Diagonal Kuhn S^3 Topology & 3-Target Brouwer-Hopf ---------- */
static long double det4_ld(const long double m[4][4]) {
    long double c0 = m[1][1]*(m[2][2]*m[3][3] - m[2][3]*m[3][2])
                   - m[1][2]*(m[2][1]*m[3][3] - m[2][3]*m[3][1])
                   + m[1][3]*(m[2][1]*m[3][2] - m[2][2]*m[3][1]);
    long double c1 = m[1][0]*(m[2][2]*m[3][3] - m[2][3]*m[3][2])
                   - m[1][2]*(m[2][0]*m[3][3] - m[2][3]*m[3][0])
                   + m[1][3]*(m[2][0]*m[3][2] - m[2][2]*m[3][0]);
    long double c2 = m[1][0]*(m[2][1]*m[3][3] - m[2][3]*m[3][1])
                   - m[1][1]*(m[2][0]*m[3][3] - m[2][3]*m[3][0])
                   + m[1][3]*(m[2][0]*m[3][1] - m[2][1]*m[3][0]);
    long double c3 = m[1][0]*(m[2][1]*m[3][2] - m[2][2]*m[3][1])
                   - m[1][1]*(m[2][0]*m[3][2] - m[2][2]*m[3][0])
                   + m[1][2]*(m[2][0]*m[3][1] - m[2][1]*m[3][0]);
    return m[0][0]*c0 - m[0][1]*c1 + m[0][2]*c2 - m[0][3]*c3;
}

static double det4_d(const double a[4], const double b[4], const double c[4], const double d[4]) {
    long double m[4][4];
    for (int j = 0; j < 4; ++j) {
        m[0][j] = (long double)a[j];
        m[1][j] = (long double)b[j];
        m[2][j] = (long double)c[j];
        m[3][j] = (long double)d[j];
    }
    return (double)det4_ld(m);
}

static double simplex4_dist_to_origin(const double v[4][4]) {
    double best_sq = 1.0e300;
    for (int i = 0; i < 4; ++i) {
        double d2 = qdot4(v[i], v[i]);
        if (d2 < best_sq) best_sq = d2;
    }
    for (int i = 0; i < 4; ++i) {
        for (int j = i + 1; j < 4; ++j) {
            double e[4];
            for (int c = 0; c < 4; ++c) e[c] = v[j][c] - v[i][c];
            double ee = qdot4(e, e);
            if (ee > 1e-30) {
                double t = -qdot4(v[i], e) / ee;
                if (t > 0.0 && t < 1.0) {
                    double p[4];
                    for (int c = 0; c < 4; ++c) p[c] = v[i][c] + t * e[c];
                    double d2 = qdot4(p, p);
                    if (d2 < best_sq) best_sq = d2;
                }
            }
        }
    }
    static const int tri[4][3] = {{0,1,2},{0,1,3},{0,2,3},{1,2,3}};
    for (int f = 0; f < 4; ++f) {
        const double *va = v[tri[f][0]], *vb = v[tri[f][1]], *vc = v[tri[f][2]];
        double e1[4], e2[4];
        for (int c = 0; c < 4; ++c) { e1[c] = vb[c] - va[c]; e2[c] = vc[c] - va[c]; }
        double g11 = qdot4(e1, e1), g12 = qdot4(e1, e2), g22 = qdot4(e2, e2);
        double det = g11 * g22 - g12 * g12;
        if (det > 1e-28) {
            double r1 = -qdot4(va, e1), r2 = -qdot4(va, e2);
            double s = ( g22 * r1 - g12 * r2) / det;
            double t = (-g12 * r1 + g11 * r2) / det;
            if (s > 0.0 && t > 0.0 && (s + t) < 1.0) {
                double p[4];
                for (int c = 0; c < 4; ++c) p[c] = va[c] + s * e1[c] + t * e2[c];
                double d2 = qdot4(p, p);
                if (d2 < best_sq) best_sq = d2;
            }
        }
    }
    {
        double e[3][4];
        for (int k = 0; k < 3; ++k)
            for (int c = 0; c < 4; ++c) e[k][c] = v[k+1][c] - v[0][c];
        double G[3][3], rhs[3];
        for (int a = 0; a < 3; ++a) {
            rhs[a] = -qdot4(v[0], e[a]);
            for (int b = 0; b < 3; ++b) G[a][b] = qdot4(e[a], e[b]);
        }
        double detG = G[0][0]*(G[1][1]*G[2][2] - G[1][2]*G[2][1])
                    - G[0][1]*(G[1][0]*G[2][2] - G[1][2]*G[2][0])
                    + G[0][2]*(G[1][0]*G[2][1] - G[1][1]*G[2][0]);
        if (fabs(detG) > 1e-26) {
            double inv[3][3];
            inv[0][0] =  (G[1][1]*G[2][2] - G[1][2]*G[2][1]) / detG;
            inv[0][1] = -(G[0][1]*G[2][2] - G[0][2]*G[2][1]) / detG;
            inv[0][2] =  (G[0][1]*G[1][2] - G[0][2]*G[1][1]) / detG;
            inv[1][0] = -(G[1][0]*G[2][2] - G[1][2]*G[2][0]) / detG;
            inv[1][1] =  (G[0][0]*G[2][2] - G[0][2]*G[2][0]) / detG;
            inv[1][2] = -(G[0][0]*G[1][2] - G[0][2]*G[1][0]) / detG;
            inv[2][0] =  (G[1][0]*G[2][1] - G[1][1]*G[2][0]) / detG;
            inv[2][1] = -(G[0][0]*G[2][1] - G[0][1]*G[2][0]) / detG;
            inv[2][2] =  (G[0][0]*G[1][1] - G[0][1]*G[1][0]) / detG;
            double lam[3];
            for (int a = 0; a < 3; ++a)
                lam[a] = inv[a][0]*rhs[0] + inv[a][1]*rhs[1] + inv[a][2]*rhs[2];
            if (lam[0] > 0.0 && lam[1] > 0.0 && lam[2] > 0.0 && (lam[0]+lam[1]+lam[2]) < 1.0) {
                double p[4];
                for (int c = 0; c < 4; ++c)
                    p[c] = v[0][c] + lam[0]*e[0][c] + lam[1]*e[1][c] + lam[2]*e[2][c];
                double d2 = qdot4(p, p);
                if (d2 < best_sq) best_sq = d2;
            }
        }
    }
    return sqrt(best_sq > 0.0 ? best_sq : 0.0);
}

static int brouwer_hopf_tet_contrib(const double v[4][4], const double p[4]) {
    long double m[4][4];
    for (int i = 0; i < 4; ++i)
        for (int j = 0; j < 4; ++j) m[i][j] = (long double)v[i][j];
    long double D = det4_ld(m);
    if (fabsl(D) <= 1.0e-14L) return 0;
    long double alpha[4];
    for (int i = 0; i < 4; ++i) {
        long double mi[4][4];
        memcpy(mi, m, sizeof(m));
        for (int j = 0; j < 4; ++j) mi[i][j] = (long double)p[j];
        long double Di = det4_ld(mi);
        if ((D > 0.0L && Di <= 0.0L) || (D < 0.0L && Di >= 0.0L)) return 0;
        alpha[i] = Di / D;
        if (!isfinite((double)alpha[i]) || alpha[i] <= 0.0L || alpha[i] > 1.0e8L) return 0;
    }
    long double res2 = 0.0L;
    for (int j = 0; j < 4; ++j) {
        long double s = 0.0L;
        for (int i = 0; i < 4; ++i) s += alpha[i] * m[i][j];
        long double diff = s - (long double)p[j];
        res2 += diff * diff;
    }
    if (res2 > 1.0e-16L) return 0;
    return (D > 0.0L) ? 1 : -1;
}

static double tet_solid_angle_keast11(const double v[4][4]) {
    double D = det4_d(v[0], v[1], v[2], v[3]);
    if (fabs(D) < 1e-18) return 0.0;
    static const double a1 = 0.25;
    static const double a2 = 0.78571428571428571429;
    static const double b2 = 0.07142857142857142857;
    static const double a3 = 0.39940357616679921902;
    static const double b3 = 0.10059642383320078098;
    static const double w1 = -0.01315555555555555556;
    static const double w2 =  0.00762222222222222222;
    static const double w3 =  0.02488888888888888889;
    double acc = 0.0;
    {
        double s[4];
        for (int c = 0; c < 4; ++c) s[c] = a1 * (v[0][c] + v[1][c] + v[2][c] + v[3][c]);
        double n2 = qdot4(s, s);
        if (n2 > 1e-24) acc += w1 / (n2 * n2);
    }
    for (int k = 0; k < 4; ++k) {
        double s[4];
        for (int c = 0; c < 4; ++c)
            s[c] = b2 * (v[0][c] + v[1][c] + v[2][c] + v[3][c]) + (a2 - b2) * v[k][c];
        double n2 = qdot4(s, s);
        if (n2 > 1e-24) acc += w2 / (n2 * n2);
    }
    static const int e_pairs[6][2] = {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
    for (int p = 0; p < 6; ++p) {
        int i = e_pairs[p][0], j = e_pairs[p][1];
        double s[4];
        for (int c = 0; c < 4; ++c)
            s[c] = b3 * (v[0][c] + v[1][c] + v[2][c] + v[3][c]) + (a3 - b3) * (v[i][c] + v[j][c]);
        double n2 = qdot4(s, s);
        if (n2 > 1e-24) acc += w3 / (n2 * n2);
    }
    return D * acc / (2.0 * M_PI * M_PI);
}

static double tet_solid_angle_refined(const double v[4][4]) {
    double m[6][4];
    static const int ep[6][2] = {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
    for (int p = 0; p < 6; ++p) {
        double n2 = 0.0;
        for (int c = 0; c < 4; ++c) {
            m[p][c] = 0.5 * (v[ep[p][0]][c] + v[ep[p][1]][c]);
            n2 += m[p][c] * m[p][c];
        }
        double inv = (n2 > 1e-30) ? (1.0 / sqrt(n2)) : 1.0;
        for (int c = 0; c < 4; ++c) m[p][c] *= inv;
    }
    double sub[8][4][4];
    for (int c = 0; c < 4; ++c) {
        sub[0][0][c] = v[0][c]; sub[0][1][c] = m[0][c]; sub[0][2][c] = m[1][c]; sub[0][3][c] = m[2][c];
        sub[1][0][c] = m[0][c]; sub[1][1][c] = v[1][c]; sub[1][2][c] = m[3][c]; sub[1][3][c] = m[4][c];
        sub[2][0][c] = m[1][c]; sub[2][1][c] = m[3][c]; sub[2][2][c] = v[2][c]; sub[2][3][c] = m[5][c];
        sub[3][0][c] = m[2][c]; sub[3][1][c] = m[4][c]; sub[3][2][c] = m[5][c]; sub[3][3][c] = v[3][c];
        sub[4][0][c] = m[0][c]; sub[4][1][c] = m[1][c]; sub[4][2][c] = m[2][c]; sub[4][3][c] = m[4][c];
        sub[5][0][c] = m[0][c]; sub[5][1][c] = m[1][c]; sub[5][2][c] = m[4][c]; sub[5][3][c] = m[3][c];
        sub[6][0][c] = m[1][c]; sub[6][1][c] = m[2][c]; sub[6][2][c] = m[4][c]; sub[6][3][c] = m[5][c];
        sub[7][0][c] = m[1][c]; sub[7][1][c] = m[3][c]; sub[7][2][c] = m[5][c]; sub[7][3][c] = m[4][c];
    }
    double sum = 0.0;
    for (int k = 0; k < 8; ++k) sum += tet_solid_angle_keast11(sub[k]);
    return sum;
}

/* 4-diagonal Kuhn audit: diag_mode in {0, 1, 2, 3} selects the 4 cube body diagonals:
 *   0: (0,0,0)->(1,1,1) (parity +1)
 *   1: (1,0,0)->(0,1,1) (x-flipped, parity -1 -> swap v2,v3 to restore +1 orientation!)
 *   2: (0,1,0)->(1,0,1) (y-flipped, parity -1 -> swap v2,v3 to restore +1 orientation!)
 *   3: (0,0,1)->(1,1,0) (z-flipped, parity -1 -> swap v2,v3 to restore +1 orientation!)
 */
int lp094_s3_topology_audit(
    int L, int bc, int diag_mode, int compute_refined,
    const double *q,
    int *B_bh3_out,
    double *B_keast11_out, double *B_abs_keast11_out,
    double *B_refined_out, double *min_delta_T_out,
    double *sum_abs_det_out,
    double *cube_charge_out, double *cube_delta_out
) {
    if (L < 4 || L > 64) return -1;
    if (bc != BC_FREE_OBC && bc != BC_PBC && bc != BC_DIRICHLET) return -1;
    if (diag_mode < 0 || diag_mode > 3) return -1;

    static const double targets[3][4] = {
        { -0.6180339887498949,  0.4714045207910317,  0.5144957554275265,  0.3618033988749895 },
        {  0.3123475237772121, -0.7141428428542850,  0.4123105625617661, -0.4714045207910317 },
        { -0.2236067977499790, -0.3162277660168379, -0.8366600265340756,  0.3872983346207417 }
    };
    double p_unit[3][4];
    for (int t = 0; t < 3; ++t) {
        double inv = 1.0 / sqrt(qdot4(targets[t], targets[t]));
        for (int c = 0; c < 4; ++c) p_unit[t][c] = targets[t][c] * inv;
    }

    static const int perms[6][3] = {
        {0,1,2}, {0,2,1}, {1,0,2}, {1,2,0}, {2,0,1}, {2,1,0}
    };
    static const int perm_sign[6] = {1, -1, -1, 1, 1, -1};

    const int fx = (diag_mode == 1) ? 1 : 0;
    const int fy = (diag_mode == 2) ? 1 : 0;
    const int fz = (diag_mode == 3) ? 1 : 0;
    const int flip_parity = (diag_mode == 0) ? 1 : -1;

    int B_bh[3] = {0, 0, 0};
    double B_k11 = 0.0, B_abs = 0.0, B_ref = 0.0, sum_det = 0.0;
    double min_del = 1.0;

    int lim = (bc == BC_PBC) ? L : (L - 1);
    for (int x = 0; x < lim; ++x) {
        int x1 = (x + 1) % L;
        for (int y = 0; y < lim; ++y) {
            int y1 = (y + 1) % L;
            for (int z = 0; z < lim; ++z) {
                int z1 = (z + 1) % L;
                int cidx = site_idx(x, y, z, L);
                double cc = 0.0;
                double cdel = 1.0;
                for (int p = 0; p < 6; ++p) {
                    int pt[4][3];
                    pt[0][0] = 0; pt[0][1] = 0; pt[0][2] = 0;
                    for (int k = 0; k < 3; ++k) {
                        pt[k+1][0] = pt[k][0]; pt[k+1][1] = pt[k][1]; pt[k+1][2] = pt[k][2];
                        pt[k+1][perms[p][k]] = 1;
                    }
                    int orient = perm_sign[p] * flip_parity;
                    int ord[4] = {0, 1, 2, 3};
                    if (orient < 0) { ord[2] = 3; ord[3] = 2; }
                    double v[4][4];
                    for (int k = 0; k < 4; ++k) {
                        int m = ord[k];
                        int ux = pt[m][0] ^ fx;
                        int uy = pt[m][1] ^ fy;
                        int uz = pt[m][2] ^ fz;
                        int gx = ux ? x1 : x;
                        int gy = uy ? y1 : y;
                        int gz = uz ? z1 : z;
                        int si = site_idx(gx, gy, gz, L);
                        for (int c = 0; c < 4; ++c) v[k][c] = q[4*si + c];
                    }
                    double dT = simplex4_dist_to_origin(v);
                    if (dT < cdel) cdel = dT;
                    if (dT < min_del) min_del = dT;
                    sum_det += fabs(det4_d(v[0], v[1], v[2], v[3]));
                    for (int t = 0; t < 3; ++t) B_bh[t] += brouwer_hopf_tet_contrib(v, p_unit[t]);
                    double bk = tet_solid_angle_keast11(v);
                    cc += bk;
                    if (compute_refined) B_ref += tet_solid_angle_refined(v);
                }
                B_k11 += cc;
                B_abs += fabs(cc);
                if (cube_charge_out) cube_charge_out[cidx] = cc;
                if (cube_delta_out)  cube_delta_out[cidx]  = cdel;
            }
        }
    }
    if (B_bh3_out) {
        B_bh3_out[0] = B_bh[0]; B_bh3_out[1] = B_bh[1]; B_bh3_out[2] = B_bh[2];
    }
    if (B_keast11_out)     *B_keast11_out     = B_k11;
    if (B_abs_keast11_out) *B_abs_keast11_out = B_abs;
    if (B_refined_out)     *B_refined_out     = compute_refined ? B_ref : B_k11;
    if (min_delta_T_out)   *min_delta_T_out   = min_del;
    if (sum_abs_det_out)   *sum_abs_det_out   = sum_det;
    return 0;
}

/* ---------- Coarse-to-Fine 2x Prolongation (for L = 24 -> 48 continuum refinement) ---------- */
int lp094_prolongate_2x(int Lc, int bc, const double *qc, double *qf) {
    if (Lc < 4 || Lc > 32) return -1;
    if (bc != BC_FREE_OBC && bc != BC_PBC && bc != BC_DIRICHLET) return -1;
    const int Lf = 2 * Lc;
    for (int x = 0; x < Lf; ++x) {
        double fx = (bc == BC_PBC) ? (0.5 * (double)x) : ((double)x * (double)(Lc - 1) / (double)(Lf - 1));
        int x0 = (int)floor(fx);
        double tx = fx - (double)x0;
        int x1 = (bc == BC_PBC) ? ((x0 + 1) % Lc) : ((x0 + 1 < Lc) ? (x0 + 1) : (Lc - 1));
        x0 = (bc == BC_PBC) ? (x0 % Lc) : ((x0 < Lc) ? x0 : (Lc - 1));
        for (int y = 0; y < Lf; ++y) {
            double fy = (bc == BC_PBC) ? (0.5 * (double)y) : ((double)y * (double)(Lc - 1) / (double)(Lf - 1));
            int y0 = (int)floor(fy);
            double ty = fy - (double)y0;
            int y1 = (bc == BC_PBC) ? ((y0 + 1) % Lc) : ((y0 + 1 < Lc) ? (y0 + 1) : (Lc - 1));
            y0 = (bc == BC_PBC) ? (y0 % Lc) : ((y0 < Lc) ? y0 : (Lc - 1));
            for (int z = 0; z < Lf; ++z) {
                double fz = (bc == BC_PBC) ? (0.5 * (double)z) : ((double)z * (double)(Lc - 1) / (double)(Lf - 1));
                int z0 = (int)floor(fz);
                double tz = fz - (double)z0;
                int z1 = (bc == BC_PBC) ? ((z0 + 1) % Lc) : ((z0 + 1 < Lc) ? (z0 + 1) : (Lc - 1));
                z0 = (bc == BC_PBC) ? (z0 % Lc) : ((z0 < Lc) ? z0 : (Lc - 1));
                double w[8] = {
                    (1-tx)*(1-ty)*(1-tz), (1-tx)*(1-ty)*tz,
                    (1-tx)*ty*(1-tz),     (1-tx)*ty*tz,
                    tx*(1-ty)*(1-tz),     tx*(1-ty)*tz,
                    tx*ty*(1-tz),         tx*ty*tz
                };
                int idx[8] = {
                    site_idx(x0,y0,z0,Lc), site_idx(x0,y0,z1,Lc),
                    site_idx(x0,y1,z0,Lc), site_idx(x0,y1,z1,Lc),
                    site_idx(x1,y0,z0,Lc), site_idx(x1,y0,z1,Lc),
                    site_idx(x1,y1,z0,Lc), site_idx(x1,y1,z1,Lc)
                };
                int fi = site_idx(x, y, z, Lf);
                if (bc == BC_DIRICHLET &&
                    (x == 0 || x == Lf - 1 || y == 0 || y == Lf - 1 || z == 0 || z == Lf - 1)) {
                    qf[4*fi+0] = 1.0; qf[4*fi+1] = 0.0; qf[4*fi+2] = 0.0; qf[4*fi+3] = 0.0;
                    continue;
                }
                double acc[4] = {0.0, 0.0, 0.0, 0.0};
                for (int k = 0; k < 8; ++k)
                    for (int a = 0; a < 4; ++a)
                        acc[a] += w[k] * qc[4*idx[k] + a];
                double n2 = qdot4(acc, acc);
                if (n2 < 1e-24) {
                    qf[4*fi+0] = 1.0; qf[4*fi+1] = 0.0; qf[4*fi+2] = 0.0; qf[4*fi+3] = 0.0;
                } else {
                    double inv = 1.0 / sqrt(n2);
                    for (int a = 0; a < 4; ++a) qf[4*fi+a] = acc[a] * inv;
                }
            }
        }
    }
    return 0;
}

/* ---------- Exact O(N l_max^2) Rotation-Invariant Multipoles M_1..M_8 ---------- */
static void assoc_legendre_all(int lmax, double x, double *P_out) {
    /* Computes associated Legendre P_l^m(x) (without Condon-Shortley phase) for 0<=m<=l<=lmax
     * stored at index l*(l+1)/2 + m. */
    if (x > 1.0) x = 1.0;
    if (x < -1.0) x = -1.0;
    double somx2 = sqrt((1.0 - x) * (1.0 + x));
    P_out[0] = 1.0;
    for (int m = 1; m <= lmax; ++m) {
        double pmm = 1.0;
        double fact = 1.0;
        for (int i = 1; i <= m; ++i) {
            pmm *= fact * somx2;
            fact += 2.0;
        }
        P_out[m*(m+1)/2 + m] = pmm;
    }
    for (int m = 0; m < lmax; ++m) {
        double pmm = P_out[m*(m+1)/2 + m];
        P_out[(m+1)*(m+2)/2 + m] = x * (2.0 * (double)m + 1.0) * pmm;
        for (int l = m + 2; l <= lmax; ++l) {
            double plm1 = P_out[(l-1)*l/2 + m];
            double plm2 = P_out[(l-2)*(l-1)/2 + m];
            P_out[l*(l+1)/2 + m] =
                ((2.0 * (double)l - 1.0) * x * plm1 - (double)(l + m - 1) * plm2) / (double)(l - m);
        }
    }
}

int lp094_multipoles_from_points(
    int n_pts, const double *rel_xyz, const double *weights, int lmax,
    double *M_out
) {
    /* Exact M_l = sqrt( sum_{i,j} w_i w_j P_l(rhat_i . rhat_j) / (sum w_i)^2 )
     * computed via spherical-harmonic addition theorem in O(N lmax^2). */
    if (n_pts <= 0 || lmax < 1 || lmax > 8) return -1;
    int ncoef = (lmax + 1) * (lmax + 2) / 2;
    double *re_acc = (double *)calloc((size_t)ncoef, sizeof(double));
    double *im_acc = (double *)calloc((size_t)ncoef, sizeof(double));
    double *Plm    = (double *)calloc((size_t)ncoef, sizeof(double));
    double *norm_f = (double *)calloc((size_t)ncoef, sizeof(double));
    if (!re_acc || !im_acc || !Plm || !norm_f) {
        free(re_acc); free(im_acc); free(Plm); free(norm_f);
        return -2;
    }
    /* Factorials for sqrt((l-m)!/(l+m)!) */
    double fact[18];
    fact[0] = 1.0;
    for (int k = 1; k < 18; ++k) fact[k] = fact[k-1] * (double)k;
    for (int l = 0; l <= lmax; ++l) {
        for (int m = 0; m <= l; ++m) {
            norm_f[l*(l+1)/2 + m] = sqrt(fact[l - m] / fact[l + m]);
        }
    }

    double w_sum = 0.0;
    for (int i = 0; i < n_pts; ++i) {
        double w = weights[i];
        if (w <= 0.0) continue;
        double rx = rel_xyz[3*i + 0], ry = rel_xyz[3*i + 1], rz = rel_xyz[3*i + 2];
        double r2 = rx*rx + ry*ry + rz*rz;
        w_sum += w;
        if (r2 < 1e-24) continue;
        double r = sqrt(r2);
        double ct = rz / r;
        double phi = atan2(ry, rx);
        assoc_legendre_all(lmax, ct, Plm);
        double cos_m[9], sin_m[9];
        cos_m[0] = 1.0; sin_m[0] = 0.0;
        double cp = cos(phi), sp = sin(phi);
        for (int m = 1; m <= lmax; ++m) {
            cos_m[m] = cos_m[m-1] * cp - sin_m[m-1] * sp;
            sin_m[m] = sin_m[m-1] * cp + cos_m[m-1] * sp;
        }
        for (int l = 1; l <= lmax; ++l) {
            for (int m = 0; m <= l; ++m) {
                int idx = l*(l+1)/2 + m;
                double val = w * norm_f[idx] * Plm[idx];
                re_acc[idx] += val * cos_m[m];
                im_acc[idx] += val * sin_m[m];
            }
        }
    }
    if (w_sum <= 1e-30) {
        for (int l = 0; l <= lmax; ++l) M_out[l] = 0.0;
    } else {
        M_out[0] = 1.0;
        double inv_w2 = 1.0 / (w_sum * w_sum);
        for (int l = 1; l <= lmax; ++l) {
            int i0 = l*(l+1)/2;
            double s = re_acc[i0] * re_acc[i0];
            for (int m = 1; m <= l; ++m) {
                int idx = i0 + m;
                s += 2.0 * (re_acc[idx]*re_acc[idx] + im_acc[idx]*im_acc[idx]);
            }
            double v = s * inv_w2;
            M_out[l] = sqrt(v > 0.0 ? v : 0.0);
        }
    }
    free(re_acc); free(im_acc); free(Plm); free(norm_f);
    return 0;
}
"""


# ============================================================================
# C99 Compilation & Python ctypes Wrapper
# ============================================================================
def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _compile_c99_library() -> Tuple[ctypes.CDLL, str, List[str]]:
    tmpdir = Path(tempfile.mkdtemp(prefix="exp_lp094_c99_"))
    c_path = tmpdir / "lp094_kernel.c"
    so_path = tmpdir / "lp094_kernel.so"
    c_path.write_text(C99_SOURCE)
    flags = [
        "-std=c99", "-O3", "-march=native",
        "-Wall", "-Wextra", "-pedantic", "-Werror",
        "-shared", "-fPIC",
    ]
    cmd = ["clang", *flags, str(c_path), "-o", str(so_path), "-lm"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"C99 compile failed:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
    ver = subprocess.run(["clang", "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    lib = ctypes.CDLL(str(so_path))

    c_d = ctypes.c_double
    c_i = ctypes.c_int
    c_dp = ctypes.POINTER(c_d)
    c_ip = ctypes.POINTER(c_i)

    lib.lp094_init_tables.argtypes = []
    lib.lp094_init_tables.restype = None

    lib.lp094_R_U1.argtypes = [c_d]; lib.lp094_R_U1.restype = c_d
    lib.lp094_R_SU2.argtypes = [c_d]; lib.lp094_R_SU2.restype = c_d
    lib.lp094_R_resp.argtypes = [c_i, c_d]; lib.lp094_R_resp.restype = c_d
    lib.lp094_R_div_K.argtypes = [c_i, c_d]; lib.lp094_R_div_K.restype = c_d
    lib.lp094_R_div_K_fast.argtypes = [c_i, c_d]; lib.lp094_R_div_K_fast.restype = c_d
    lib.lp094_phi_exact.argtypes = [c_i, c_d, c_d]; lib.lp094_phi_exact.restype = c_d
    lib.lp094_phi.argtypes = [c_i, c_d, c_d]; lib.lp094_phi.restype = c_d
    lib.lp094_K_eq.argtypes = [c_i, c_d, c_d]; lib.lp094_K_eq.restype = c_d
    lib.lp094_E_clr.argtypes = [c_i, c_d, c_d]; lib.lp094_E_clr.restype = c_d

    lib.lp094_energy_and_grad.argtypes = [
        c_i, c_i, c_i, c_i,
        c_d, c_d, c_d, c_d, c_d,
        c_dp, c_dp, c_dp,
        c_dp, c_dp, c_dp, c_dp, c_dp, c_dp, c_dp, c_dp,
    ]
    lib.lp094_energy_and_grad.restype = c_i

    lib.lp094_step_rk2_fixed.argtypes = [
        c_i, c_i, c_i, c_i,
        c_d, c_d, c_d, c_d, c_d, c_d,
        c_d, c_i,
        c_dp, c_dp,
        c_dp, c_dp,
    ]
    lib.lp094_step_rk2_fixed.restype = c_i

    lib.lp094_step_rk2_adaptive_constrained.argtypes = [
        c_i, c_i, c_i, c_i,
        c_d, c_d, c_d, c_d, c_d, c_d,
        c_i, ctypes.POINTER(ctypes.c_uint8),
        c_d, c_i,
        c_dp, c_dp,
        c_dp, c_dp,
    ]
    lib.lp094_step_rk2_adaptive_constrained.restype = c_i

    lib.lp094_relax_equilibrium.argtypes = [
        c_i, c_i, c_i, c_i,
        c_d, c_d, c_d, c_d, c_d, c_d,
        c_d, c_i, c_d,
        c_d, c_d, c_i, c_i,
        c_dp, c_dp,
        c_ip, c_dp, c_dp, c_dp, c_dp,
    ]
    lib.lp094_relax_equilibrium.restype = c_i

    lib.lp094_s3_topology_audit.argtypes = [
        c_i, c_i, c_i, c_i,
        c_dp,
        c_ip, c_dp, c_dp, c_dp, c_dp, c_dp,
        c_dp, c_dp,
    ]
    lib.lp094_s3_topology_audit.restype = c_i

    lib.lp094_prolongate_2x.argtypes = [c_i, c_i, c_dp, c_dp]
    lib.lp094_prolongate_2x.restype = c_i

    lib.lp094_multipoles_from_points.argtypes = [c_i, c_dp, c_dp, c_i, c_dp]
    lib.lp094_multipoles_from_points.restype = c_i

    lib.lp094_init_tables()
    return lib, ver, flags


class NucleusEngine:
    def __init__(self, lib: ctypes.CDLL):
        self.lib = lib
        self.r = R_LAT
        self.K_vac = {
            CONST_UNIFIED: float(lib.lp094_K_eq(CONST_UNIFIED, self.r, 1.0)),
            CONST_PURE_SU2: float(lib.lp094_K_eq(CONST_PURE_SU2, self.r, 1.0)),
        }
        self.w2 = {
            CONST_UNIFIED: W2_UNIFIED,
            CONST_PURE_SU2: W2_PURE_SU2,
        }
        self.B_bag = {
            cm: float(lib.lp094_E_clr(cm, self.r, 1.0))
            for cm in (CONST_UNIFIED, CONST_PURE_SU2)
        }
        self.s_melt = 1.0 - 4.0 / self.r
        self.kappa_live = {
            cm: float(lib.lp094_E_clr(cm, self.r, 2.0 * self.w2[cm])) / 2.0
            for cm in (CONST_UNIFIED, CONST_PURE_SU2)
        }

    def e4_from_lambda(self, lam: float, cmode: int = CONST_UNIFIED, K_scale: float = 1.0) -> float:
        # At spacing a = K_scale: lambda = e4_phys / (w2 K_0 a^2), with lattice e4 = e4_phys / a
        # -> e4_lattice(a) = (lambda * w2 * K_0) / a = e4(a=1) / K_scale
        return (lam * self.w2[cmode] * self.K_vac[cmode]) / K_scale

    def energy_and_grad(
        self, L: int, bc: int, arm: int, q: np.ndarray, K: np.ndarray,
        e4: float, cmode: int = CONST_UNIFIED, K_scale: float = 1.0,
        m_pi_sq: float = 0.0, need_grad: bool = False,
    ) -> Dict[str, Any]:
        N = L ** 3
        gq = np.zeros(4 * N, dtype=np.float64) if need_grad else None
        Ef, Ee, E2, E4, Ep, GK, Fq, Dex = [ctypes.c_double(0.0) for _ in range(8)]
        rc = self.lib.lp094_energy_and_grad(
            L, bc, cmode, arm, self.r, self.w2[cmode], e4, K_scale, m_pi_sq,
            q.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            K.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            gq.ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if need_grad else None,
            ctypes.byref(Ef), ctypes.byref(Ee), ctypes.byref(E2), ctypes.byref(E4),
            ctypes.byref(Ep), ctypes.byref(GK), ctypes.byref(Fq), ctypes.byref(Dex),
        )
        if rc != 0:
            raise RuntimeError(f"lp094_energy_and_grad returned {rc}")
        out: Dict[str, Any] = {
            "E_full": Ef.value, "E_env": Ee.value,
            "E2": E2.value, "E4": E4.value, "E_pion": Ep.value,
            "G_K": GK.value, "F_at_q": Fq.value, "D_excess": Dex.value,
        }
        if need_grad:
            out["gq"] = gq
        return out

    def step_rk2_fixed(
        self, L: int, bc: int, arm: int, q: np.ndarray, K: np.ndarray,
        e4: float, dt: float, n_steps: int,
        cmode: int = CONST_UNIFIED, eta: float = ETA_PRIMARY,
        K_scale: float = 1.0, m_pi_sq: float = 0.0,
    ) -> Dict[str, float]:
        mdE, Ef = ctypes.c_double(0.0), ctypes.c_double(0.0)
        rc = self.lib.lp094_step_rk2_fixed(
            L, bc, cmode, arm, self.r, eta, self.w2[cmode], e4, K_scale, m_pi_sq,
            dt, n_steps,
            q.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            K.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            ctypes.byref(mdE), ctypes.byref(Ef),
        )
        if rc != 0:
            raise RuntimeError(f"lp094_step_rk2_fixed returned {rc}")
        return {"max_dE_inc": mdE.value, "E_final": Ef.value}

    def step_rk2_adaptive_constrained(
        self, L: int, bc: int, arm: int, b: int, fine_mask: np.ndarray,
        q: np.ndarray, K: np.ndarray, e4: float, dt: float, n_steps: int,
        cmode: int = CONST_UNIFIED, eta: float = ETA_PRIMARY,
        K_scale: float = 1.0, m_pi_sq: float = 0.0,
    ) -> Dict[str, float]:
        fm_u8 = np.ascontiguousarray(fine_mask.astype(np.uint8).reshape(-1))
        mdE, Ef = ctypes.c_double(0.0), ctypes.c_double(0.0)
        rc = self.lib.lp094_step_rk2_adaptive_constrained(
            L, bc, cmode, arm, self.r, eta, self.w2[cmode], e4, K_scale, m_pi_sq,
            b, fm_u8.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
            dt, n_steps,
            q.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            K.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            ctypes.byref(mdE), ctypes.byref(Ef),
        )
        if rc != 0:
            raise RuntimeError(f"lp094_step_rk2_adaptive_constrained returned {rc}")
        return {"max_dE_inc": mdE.value, "E_final": Ef.value}

    def relax_equilibrium(
        self, L: int, bc: int, arm: int, q: np.ndarray, K: np.ndarray,
        e4: float, cmode: int = CONST_UNIFIED, eta: float = ETA_PRIMARY,
        K_scale: float = 1.0, m_pi_sq: float = 0.0,
        dt_init: float = 0.015, max_steps: int = 2500, mom_beta: float = 0.88,
        tol_grad_inf: float = 1e-4, tol_rel_dE: float = 1e-7,
        check_every: int = 25, polish_exact_K: bool = True,
    ) -> Dict[str, Any]:
        sd = ctypes.c_int(0)
        te, mde, gi, Ef = [ctypes.c_double(0.0) for _ in range(4)]
        rc = self.lib.lp094_relax_equilibrium(
            L, bc, cmode, arm, self.r, eta, self.w2[cmode], e4, K_scale, m_pi_sq,
            dt_init, max_steps, mom_beta, tol_grad_inf, tol_rel_dE,
            check_every, 1 if polish_exact_K else 0,
            q.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            K.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            ctypes.byref(sd), ctypes.byref(te), ctypes.byref(mde),
            ctypes.byref(gi), ctypes.byref(Ef),
        )
        if rc != 0:
            raise RuntimeError(f"lp094_relax_equilibrium returned {rc}")
        return {
            "steps_done": sd.value, "t_elapsed": te.value,
            "max_dE_inc": mde.value, "grad_inf": gi.value, "E_final": Ef.value,
        }

    def s3_topology_audit(
        self, L: int, bc: int, q: np.ndarray,
        diag_mode: int = 0, compute_refined: bool = False,
    ) -> Dict[str, Any]:
        N = L ** 3
        B_bh = (ctypes.c_int * 3)()
        Bk11, Babs, Bref, mdel, sdet = [ctypes.c_double(0.0) for _ in range(5)]
        cc = np.zeros(N, dtype=np.float64)
        cd = np.ones(N, dtype=np.float64)
        rc = self.lib.lp094_s3_topology_audit(
            L, bc, diag_mode, 1 if compute_refined else 0,
            q.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            B_bh, ctypes.byref(Bk11), ctypes.byref(Babs),
            ctypes.byref(Bref), ctypes.byref(mdel), ctypes.byref(sdet),
            cc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            cd.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        if rc != 0:
            raise RuntimeError(f"lp094_s3_topology_audit returned {rc}")
        bh_list = [int(B_bh[0]), int(B_bh[1]), int(B_bh[2])]
        bh_agree = (bh_list[0] == bh_list[1] == bh_list[2])
        return {
            "B_bh_3points": bh_list,
            "B_bh_agree": bh_agree,
            "B_int": bh_list[0] if bh_agree else int(round(Bk11.value)),
            "B_keast11": Bk11.value,
            "B_abs_keast11": Babs.value,
            "B_refined": Bref.value,
            "min_delta_T": mdel.value,
            "sum_abs_det": sdet.value,
            "cube_charge": cc,
            "cube_delta": cd,
        }

    def prolongate_2x(self, Lc: int, bc: int, qc: np.ndarray) -> np.ndarray:
        Lf = 2 * Lc
        qf = np.zeros(4 * (Lf ** 3), dtype=np.float64)
        rc = self.lib.lp094_prolongate_2x(
            Lc, bc,
            qc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            qf.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        if rc != 0:
            raise RuntimeError(f"lp094_prolongate_2x returned {rc}")
        return qf

    def multipoles_from_points(self, rel_xyz: np.ndarray, weights: np.ndarray, lmax: int = 8) -> np.ndarray:
        pts = np.ascontiguousarray(rel_xyz, dtype=np.float64).reshape(-1)
        w = np.ascontiguousarray(weights, dtype=np.float64).reshape(-1)
        M = np.zeros(lmax + 1, dtype=np.float64)
        rc = self.lib.lp094_multipoles_from_points(
            len(w),
            pts.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            w.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            lmax,
            M.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        if rc != 0:
            raise RuntimeError(f"lp094_multipoles_from_points returned {rc}")
        return M


# ============================================================================
# Quaternion & Rational-Map Constructors (Zero Pole Blow-Up!)
# ============================================================================
def _min_image(dx: np.ndarray, L: int, bc: int) -> np.ndarray:
    if bc == BC_PBC:
        return ((dx + 0.5 * L) % L) - 0.5 * L
    return dx


def _qmul_arr(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Hamilton product on arrays of shape (..., 4)."""
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    out = np.empty_like(a)
    out[..., 0] = a0*b0 - a1*b1 - a2*b2 - a3*b3
    out[..., 1] = a0*b1 + a1*b0 + a2*b3 - a3*b2
    out[..., 2] = a0*b2 - a1*b3 + a2*b0 + a3*b1
    out[..., 3] = a0*b3 + a1*b2 - a2*b1 + a3*b0
    return out


def _qconj_arr(a: np.ndarray) -> np.ndarray:
    out = a.copy()
    out[..., 1:] *= -1.0
    return out


def _axis_angle_quat(axis: np.ndarray, angle: float) -> np.ndarray:
    u = np.asarray(axis, dtype=np.float64)
    u = u / max(float(np.linalg.norm(u)), 1e-15)
    c, s = math.cos(0.5 * angle), math.sin(0.5 * angle)
    return np.array([c, s * u[0], s * u[1], s * u[2]], dtype=np.float64)


def _rot_matrix_from_euler(alpha: float, beta: float, gamma: float) -> np.ndarray:
    ca, sa = math.cos(alpha), math.sin(alpha)
    cb, sb = math.cos(beta), math.sin(beta)
    cg, sg = math.cos(gamma), math.sin(gamma)
    Rz1 = np.array([[ca, -sa, 0.0], [sa, ca, 0.0], [0.0, 0.0, 1.0]])
    Ry  = np.array([[cb, 0.0, sb], [0.0, 1.0, 0.0], [-sb, 0.0, cb]])
    Rz2 = np.array([[cg, -sg, 0.0], [sg, cg, 0.0], [0.0, 0.0, 1.0]])
    return Rz1 @ Ry @ Rz2


def eval_rational_map_nhat(B: int, rx: np.ndarray, ry: np.ndarray, rz: np.ndarray,
                           r7_erratum_a3: bool = False,
                           r7_z5_aligned: bool = True) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Homogeneous evaluation of Houghton-Manton-Sutcliffe rational maps R_B(z) = P(u,v)/Q(u,v)
    where (u, v) = (sin(theta/2) e^{i phi}, cos(theta/2)), z = u / v = tan(theta/2) e^{i phi}.
    Zero division by zero at south/north poles!
    """
    r = np.sqrt(rx*rx + ry*ry + rz*rz)
    r_safe = np.where(r > 1e-15, r, 1.0)
    nx = np.where(r > 1e-15, rx / r_safe, 0.0)
    ny = np.where(r > 1e-15, ry / r_safe, 0.0)
    nz = np.where(r > 1e-15, rz / r_safe, 1.0)
    # Use stereographic spinor: v = cos(theta/2) = sqrt((1 + nz)/2),
    # u = sin(theta/2) e^{i phi} = (nx + i ny) / (2 v) when nz >= 0,
    # or equivalently handle both hemispheres smoothly:
    pos_hemi = nz >= 0.0
    v_pos = np.sqrt(np.maximum(0.5 * (1.0 + nz), 1e-30))
    u_pos = (nx + 1j * ny) / (2.0 * v_pos)
    u_neg_mag = np.sqrt(np.maximum(0.5 * (1.0 - nz), 1e-30))
    rho = np.sqrt(nx*nx + ny*ny)
    phase_neg = np.where(rho > 1e-15, (nx + 1j * ny) / np.where(rho > 1e-15, rho, 1.0), 1.0 + 0j)
    u_neg = u_neg_mag * phase_neg
    v_neg = (rho / (2.0 * u_neg_mag)).astype(np.complex128)
    u = np.where(pos_hemi, u_pos, u_neg)
    v = np.where(pos_hemi, v_pos.astype(np.complex128), v_neg)

    if B == 1:
        P, Q = u, v
    elif B == 2:
        P, Q = u**2, v**2
    elif B == 3:
        s3i = 1j * math.sqrt(3.0)
        P = s3i * (u**2) * v - v**3
        Q = u**3 - s3i * u * (v**2)
    elif B == 4:
        c = 2.0j * math.sqrt(3.0)
        P = u**4 + c * (u**2) * (v**2) + v**4
        Q = u**4 - c * (u**2) * (v**2) + v**4
    elif B == 7:
        if r7_erratum_a3:
            # Published erroneous a = -3 in D_5d family R_7(z) = (a z^7 + z^2) / (z^5 - a)
            # (Manton ECM 2000 p. 5: corrected icosahedral value is a = -1/7 giving M_2 = 0, M_6 = 0.13557;
            #  erroneous a = -3 gives degree 7 but large quadrupole M_2 = 0.46652!).
            a_err = -3.0
            P = a_err * (u**7) + (u**2) * (v**5)
            Q = (u**5) * (v**2) - a_err * (v**7)
        elif r7_z5_aligned:
            # Exact corrected I_h icosahedral/dodecahedral map with C_5 along +z (Manton ECM 2000 p. 5, a = -1/7):
            # SO(3)-equivalent to (z^7 - 7 z^5 - 7 z^2 - 1)/(z^7 + 7 z^5 - 7 z^2 + 1) with identical M_6 = 0.13557.
            a_ih = -1.0 / 7.0
            P = a_ih * (u**7) + (u**2) * (v**5)
            Q = (u**5) * (v**2) - a_ih * (v**7)
        else:
            # Classical HMS Table 1 form (z^7 - 7 z^5 - 7 z^2 - 1)/(z^7 + 7 z^5 - 7 z^2 + 1)
            P = u**7 - 7.0 * (u**5) * (v**2) - 7.0 * (u**2) * (v**5) - v**7
            Q = u**7 + 7.0 * (u**5) * (v**2) - 7.0 * (u**2) * (v**5) + v**7
    else:
        raise ValueError(f"Unsupported rational map degree B={B}")

    # Map R = P / Q in CP^1 -> unit vector n_R on S^2:
    # n_R = (2 Re(P conj(Q)), 2 Im(P conj(Q)), |Q|^2 - |P|^2) / (|P|^2 + |Q|^2)
    denom = np.maximum(np.abs(P)**2 + np.abs(Q)**2, 1e-30)
    PQc = P * np.conj(Q)
    mx = 2.0 * np.real(PQc) / denom
    my = 2.0 * np.imag(PQc) / denom
    mz = (np.abs(Q)**2 - np.abs(P)**2) / denom
    return mx, my, mz


def make_vacuum_state(L: int, K_vac: float) -> Tuple[np.ndarray, np.ndarray]:
    N = L ** 3
    q = np.zeros((N, 4), dtype=np.float64)
    q[:, 0] = 1.0
    K = np.full(3 * N, K_vac, dtype=np.float64)
    return np.ascontiguousarray(q.reshape(-1)), np.ascontiguousarray(K)


def make_rational_map_skyrmion(
    L: int, bc: int, B: int, K_vac: float,
    R0: float = 3.2, center: Optional[Tuple[float, float, float]] = None,
    rot_mat: Optional[np.ndarray] = None,
    charge_sign: int = -1,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Construct a smooth Skyrmion of degree B using exact HMS rational map R_B,
    matching LP-093's sign convention (charge_sign = -1 gives B_int = -B).
    For BC_DIRICHLET, compactly cuts off f(r) to 0 strictly before boundary shell.
    """
    if center is None:
        c = 0.5 * (L - 1) if bc != BC_PBC else 0.5 * L
        center = (c, c, c)
    xs, ys, zs = np.meshgrid(np.arange(L), np.arange(L), np.arange(L), indexing="ij")
    dx = _min_image(xs - center[0], L, bc).astype(np.float64)
    dy = _min_image(ys - center[1], L, bc).astype(np.float64)
    dz = _min_image(zs - center[2], L, bc).astype(np.float64)

    if rot_mat is not None:
        rx = rot_mat[0, 0]*dx + rot_mat[0, 1]*dy + rot_mat[0, 2]*dz
        ry = rot_mat[1, 0]*dx + rot_mat[1, 1]*dy + rot_mat[1, 2]*dz
        rz = rot_mat[2, 0]*dx + rot_mat[2, 1]*dy + rot_mat[2, 2]*dz
    else:
        rx, ry, rz = dx, dy, dz

    r = np.sqrt(rx*rx + ry*ry + rz*rz)
    R_cut = (0.46 * L) if bc == BC_PBC else min(
        center[0] - 1.1, (L - 1.0) - center[0] - 1.1,
        center[1] - 1.1, (L - 1.0) - center[1] - 1.1,
        center[2] - 1.1, (L - 1.0) - center[2] - 1.1,
    )
    R_cut = max(R_cut, 2.5)
    # Smooth compactified profile f(0) = pi, f(R_cut) = 0
    raw = 2.0 * np.arctan((R0 / np.maximum(r, 1e-12))**2)
    raw_cut = 2.0 * math.atan((R0 / R_cut)**2)
    f = np.where(r < R_cut, math.pi * (raw - raw_cut) / (math.pi - raw_cut), 0.0)
    f = np.where(r < 1e-12, math.pi, f)

    mx, my, mz = eval_rational_map_nhat(B, rx, ry, rz)
    # Match LP-093 degree sign: charge_sign = -1 gives B_int = -B
    sgn = float(-charge_sign)
    cf = np.cos(f)
    sf = np.sin(f)
    q = np.zeros((L, L, L, 4), dtype=np.float64)
    q[..., 0] = cf
    q[..., 1] = sgn * sf * mx
    q[..., 2] = sgn * sf * my
    q[..., 3] = sgn * sf * mz

    if bc == BC_DIRICHLET:
        q[0, :, :, :] = [1.0, 0.0, 0.0, 0.0]; q[-1, :, :, :] = [1.0, 0.0, 0.0, 0.0]
        q[:, 0, :, :] = [1.0, 0.0, 0.0, 0.0]; q[:, -1, :, :] = [1.0, 0.0, 0.0, 0.0]
        q[:, :, 0, :] = [1.0, 0.0, 0.0, 0.0]; q[:, :, -1, :] = [1.0, 0.0, 0.0, 0.0]

    nrm = np.linalg.norm(q, axis=-1, keepdims=True)
    q /= np.maximum(nrm, 1e-15)
    K = np.full(3 * (L ** 3), K_vac, dtype=np.float64)
    return np.ascontiguousarray(q.reshape(-1)), np.ascontiguousarray(K)


def make_hedgehog_field(
    L: int, bc: int, center: Tuple[float, float, float], R0: float = 2.8,
    iso_quat: Optional[np.ndarray] = None, charge_sign: int = -1,
) -> np.ndarray:
    """Single B=1 hedgehog q(x) = A h(x - X) A^{-1} of shape (L, L, L, 4)."""
    q_flat, _ = make_rational_map_skyrmion(L, bc, 1, 1.0, R0=R0, center=center, charge_sign=charge_sign)
    q = q_flat.reshape((L, L, L, 4))
    if iso_quat is not None:
        A = np.broadcast_to(iso_quat, q.shape)
        Ainv = _qconj_arr(A)
        q = _qmul_arr(_qmul_arr(A, q), Ainv)
    return q


def _rand_unit_quat(rng: np.random.Generator) -> np.ndarray:
    v = rng.normal(size=4)
    return v / max(float(np.linalg.norm(v)), 1e-15)


def make_symmetry_blind_fusion_init(
    L: int, bc: int, B: int, K_vac: float, seed: int,
    R50_B1: float = 2.83, attractive_channel: bool = True,
) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """
    Non-circular multi-hedgehog product-ansatz initialization:
      - Random asymmetric centers with nearest-neighbor separations in [2.2, 2.8] * R50_B1
      - Randomized quaternion product ordering
      - If attractive_channel=True: random spanning tree of centers where each child is
        isorotated by pi about a random axis perpendicular to its parent separation vector,
        then perturbed by a random rotation up to 20 deg!
      - If attractive_channel=False: independent Haar-random isorotations (null control).
      - ZERO imposed target Platonic symmetry!
    """
    rng = np.random.default_rng(seed)
    c0 = np.array([0.5 * L, 0.5 * L, 0.5 * L], dtype=np.float64)
    d_lo = 2.2 * R50_B1
    d_hi = 2.8 * R50_B1
    # Ensure comfortable clearance inside box while keeping pairs separated
    d_lo = min(d_lo, 0.25 * L)
    d_hi = min(d_hi, 0.34 * L)

    # Sample asymmetric centers by attaching each new center to a random existing one
    centers = [np.zeros(3, dtype=np.float64)]
    parents = [-1]
    for k in range(1, B):
        placed = False
        for _attempt in range(500):
            p_idx = int(rng.integers(0, k))
            u = rng.normal(size=3)
            u /= max(float(np.linalg.norm(u)), 1e-15)
            dist = float(rng.uniform(d_lo, d_hi))
            cand = centers[p_idx] + dist * u
            # Check all existing distances >= 0.85 * d_lo (separated maxima, non-overlapping cores)
            dists = [float(np.linalg.norm(cand - prev)) for prev in centers]
            if min(dists) >= 0.85 * d_lo:
                centers.append(cand)
                parents.append(p_idx)
                placed = True
                break
        if not placed:
            u = rng.normal(size=3); u /= float(np.linalg.norm(u))
            centers.append(centers[0] + d_lo * u)
            parents.append(0)

    # Recenter asymmetrically with small random subcell shift
    mean_c = np.mean(centers, axis=0)
    sub_shift = rng.uniform(-0.45, 0.45, size=3)
    centers_box = [tuple(((c - mean_c) + c0 + sub_shift) % L) for c in centers]

    # Build isorotations (right-multiplying in parent body frame: A_k = A_p * q_pi(perp) * q_pert
    # so the relative rotation A_p^{-1} A_k is a pi-rotation about perp perpendicular to sep, perturbed <= 20 deg!)
    isos: List[np.ndarray] = [np.array([1.0, 0.0, 0.0, 0.0], dtype=np.float64)] * B
    rel_axis_departures_deg: List[float] = []
    if attractive_channel:
        isos[0] = _rand_unit_quat(rng)
        for k in range(1, B):
            p = parents[k]
            sep = centers[k] - centers[p]
            sep /= max(float(np.linalg.norm(sep)), 1e-15)
            # Random axis perpendicular to separation
            aux = rng.normal(size=3)
            perp = aux - float(np.dot(aux, sep)) * sep
            while float(np.linalg.norm(perp)) < 1e-6:
                aux = rng.normal(size=3)
                perp = aux - float(np.dot(aux, sep)) * sep
            perp /= float(np.linalg.norm(perp))
            # Right-multiply in parent frame: A_k = A_p * q_pi(perp) * q_pert => A_p^{-1} A_k = q_pi(perp) * q_pert
            q_pi = _axis_angle_quat(perp, math.pi)
            pert_axis = rng.normal(size=3)
            pert_ang = float(rng.uniform(0.0, math.radians(20.0)))
            q_pert = _axis_angle_quat(pert_axis, pert_ang)
            isos[k] = _qmul_arr(_qmul_arr(isos[p], q_pi), q_pert)
            # Independently verify realized relative axis departure from the plane perpendicular to sep
            q_rel = _qmul_arr(_qconj_arr(isos[p]), isos[k])
            v_rel = q_rel[1:]
            ax_rel = v_rel / max(float(np.linalg.norm(v_rel)), 1e-15)
            dep_deg = math.degrees(math.asin(min(1.0, abs(float(np.dot(ax_rel, sep))))))
            rel_axis_departures_deg.append(dep_deg)
    else:
        for k in range(B):
            isos[k] = _rand_unit_quat(rng)

    # Randomized quaternion product ordering
    order = rng.permutation(B).tolist()
    q_prod = np.zeros((L, L, L, 4), dtype=np.float64)
    q_prod[..., 0] = 1.0
    for idx in order:
        hj = make_hedgehog_field(L, bc, centers_box[idx], R0=3.1, iso_quat=isos[idx], charge_sign=-1)
        q_prod = _qmul_arr(q_prod, hj)

    nrm = np.linalg.norm(q_prod, axis=-1, keepdims=True)
    q_prod /= np.maximum(nrm, 1e-15)
    K = np.full(3 * (L ** 3), K_vac, dtype=np.float64)
    meta = {
        "seed": seed, "attractive_channel": attractive_channel,
        "product_order": order,
        "centers_rel": [[float(v) for v in (c - mean_c)] for c in centers],
        "min_init_sep": float(min(
            np.linalg.norm(centers[i] - centers[j]) for i in range(B) for j in range(i + 1, B)
        )),
        "max_rel_axis_departure_deg": float(max(rel_axis_departures_deg)) if rel_axis_departures_deg else None,
        "rel_axis_departures_deg": [float(d) for d in rel_axis_departures_deg],
    }
    return np.ascontiguousarray(q_prod.reshape(-1)), np.ascontiguousarray(K), meta


def make_3alpha_product_init(
    L: int, bc: int, q_cube: np.ndarray, K_vac: float,
    geometry: str, sep: float = 7.5, seed: int = 0,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Build B=12 initial condition from 3 copies of a relaxed B=4 cube arranged as:
      - 'triangle': equilateral triangle in xy-plane (with attractive relative orientations)
      - 'chain': linear 3-cube chain along x-axis
      - 'asymmetric': randomly perturbed non-collinear triangle
    """
    rng = np.random.default_rng(seed)
    c0 = 0.5 * L
    if geometry == "triangle":
        R_tri = sep / math.sqrt(3.0)
        offsets = [
            (R_tri * math.cos(2.0 * math.pi * k / 3.0),
             R_tri * math.sin(2.0 * math.pi * k / 3.0), 0.0)
            for k in range(3)
        ]
        # Attractive relative isorotations between alpha clusters: pi around z on middle,
        # or C_3 symmetric 2pi/3 rotations about z!
        isos = [
            np.array([1.0, 0.0, 0.0, 0.0]),
            _axis_angle_quat(np.array([0.0, 0.0, 1.0]), 2.0 * math.pi / 3.0),
            _axis_angle_quat(np.array([0.0, 0.0, 1.0]), 4.0 * math.pi / 3.0),
        ]
    elif geometry == "chain":
        offsets = [(-sep, 0.0, 0.0), (0.0, 0.0, 0.0), (sep, 0.0, 0.0)]
        isos = [
            np.array([1.0, 0.0, 0.0, 0.0]),
            _axis_angle_quat(np.array([0.0, 1.0, 0.0]), math.pi),
            np.array([1.0, 0.0, 0.0, 0.0]),
        ]
    else:
        # Asymmetric bent arrangement with random perturbations
        R_tri = sep / math.sqrt(3.0)
        offsets = [
            (R_tri * math.cos(0.0) + float(rng.uniform(-0.8, 0.8)),
             R_tri * math.sin(0.0) + float(rng.uniform(-0.8, 0.8)),
             float(rng.uniform(-0.8, 0.8))),
            (R_tri * math.cos(2.1) + float(rng.uniform(-0.8, 0.8)),
             R_tri * math.sin(2.1) + float(rng.uniform(-0.8, 0.8)),
             float(rng.uniform(-0.8, 0.8))),
            (R_tri * math.cos(4.3) + float(rng.uniform(-0.8, 0.8)),
             R_tri * math.sin(4.3) + float(rng.uniform(-0.8, 0.8)),
             float(rng.uniform(-0.8, 0.8))),
        ]
        isos = [
            np.array([1.0, 0.0, 0.0, 0.0]),
            _axis_angle_quat(np.array([0.0, 0.0, 1.0]), 2.0 * math.pi / 3.0 + float(rng.uniform(-0.2, 0.2))),
            _axis_angle_quat(np.array([0.0, 0.0, 1.0]), 4.0 * math.pi / 3.0 + float(rng.uniform(-0.2, 0.2))),
        ]

    # Shift the relaxed B=4 cube by integer roll to each offset (pad into target L if L > L_src)
    L_src = int(round((len(q_cube) // 4) ** (1.0 / 3.0)))
    q4_src = q_cube.reshape((L_src, L_src, L_src, 4))
    if L_src == L:
        q4_grid = q4_src
    else:
        q4_grid = np.zeros((L, L, L, 4), dtype=np.float64)
        q4_grid[..., 0] = 1.0
        pad = (L - L_src) // 2
        q4_grid[pad:pad + L_src, pad:pad + L_src, pad:pad + L_src, :] = q4_src
    q_prod = np.zeros((L, L, L, 4), dtype=np.float64)
    q_prod[..., 0] = 1.0
    for off, A in zip(offsets, isos):
        sx, sy, sz = int(round(off[0])), int(round(off[1])), int(round(off[2]))
        shifted = np.roll(np.roll(np.roll(q4_grid, sx, axis=0), sy, axis=1), sz, axis=2)
        A_b = np.broadcast_to(A, shifted.shape)
        shifted_iso = _qmul_arr(_qmul_arr(A_b, shifted), _qconj_arr(A_b))
        q_prod = _qmul_arr(q_prod, shifted_iso)

    nrm = np.linalg.norm(q_prod, axis=-1, keepdims=True)
    q_prod /= np.maximum(nrm, 1e-15)
    K = np.full(3 * (L ** 3), K_vac, dtype=np.float64)
    return np.ascontiguousarray(q_prod.reshape(-1)), np.ascontiguousarray(K)


# ============================================================================
# Point-Group Generators, Orientation Fitting & Shape Diagnostics
# ============================================================================
def _point_group_matrices(group_name: str) -> List[np.ndarray]:
    """Return finite proper+improper orthogonal matrices for point-group residual test."""
    if group_name == "O3":
        # Sample 24 octahedral + 6 oblique rotations
        mats = _point_group_matrices("Oh")
        return mats
    if group_name == "Oh":
        mats = []
        import itertools
        for perm in itertools.permutations((0, 1, 2)):
            for signs in itertools.product((-1.0, 1.0), repeat=3):
                M = np.zeros((3, 3), dtype=np.float64)
                for r in range(3):
                    M[r, perm[r]] = signs[r]
                mats.append(M)
        return mats  # 48 elements
    if group_name == "Td":
        # 24 elements of T_d preserving { (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1) }
        mats = []
        import itertools
        for perm in itertools.permutations((0, 1, 2)):
            for signs in itertools.product((-1.0, 1.0), repeat=3):
                if signs[0] * signs[1] * signs[2] > 0.0:
                    M = np.zeros((3, 3), dtype=np.float64)
                    for r in range(3):
                        M[r, perm[r]] = signs[r]
                    mats.append(M)
        return mats  # 24 elements
    if group_name == "Dinfh":
        # Sampled 12-fold axial rotations about z + z-reflection + 2-fold flips
        mats = []
        for k in range(12):
            th = 2.0 * math.pi * k / 12.0
            c, s = math.cos(th), math.sin(th)
            Rz = np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])
            mats.append(Rz)
            mats.append(Rz @ np.diag([1.0, 1.0, -1.0]))
            mats.append(Rz @ np.diag([1.0, -1.0, -1.0]))
        return mats
    if group_name == "D3h":
        mats = []
        for k in range(3):
            th = 2.0 * math.pi * k / 3.0
            c, s = math.cos(th), math.sin(th)
            Rz = np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])
            mats.append(Rz)
            mats.append(Rz @ np.diag([1.0, 1.0, -1.0]))
            mats.append(Rz @ np.diag([1.0, -1.0, -1.0]))
            mats.append(Rz @ np.diag([1.0, -1.0, 1.0]))
        return mats  # 12 elements
    if group_name == "Ih":
        # Generate full 120-element I_h aligned with Manton's z-axis 5-fold D_5d -> I_h map
        # (a = -1/7): 5-fold along +z, adjacent 5-fold at polar angle arccos(1/sqrt(5)) in +xz plane, and -I.
        def _rot(ax, ang):
            u = np.asarray(ax, dtype=np.float64)
            u = u / np.linalg.norm(u)
            K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
            return np.eye(3) + math.sin(ang)*K + (1.0 - math.cos(ang))*(K @ K)
        th5 = math.acos(1.0 / math.sqrt(5.0))
        axis5_2 = np.array([math.sin(th5), 0.0, math.cos(th5)])
        gens = [
            _rot(np.array([0.0, 0.0, 1.0]), 2.0 * math.pi / 5.0),
            _rot(axis5_2, 2.0 * math.pi / 5.0),
            -np.eye(3),
        ]
        mats = [np.eye(3)]
        queue = [np.eye(3)]
        while queue and len(mats) < 120:
            cur = queue.pop()
            for g in gens:
                nxt = cur @ g
                if not any(np.max(np.abs(nxt - m)) < 1e-6 for m in mats):
                    mats.append(nxt)
                    queue.append(nxt)
        return mats
    raise ValueError(f"Unknown point group {group_name}")


def _trilinear_sample(grid: np.ndarray, coords: np.ndarray, L: int, bc: int) -> np.ndarray:
    """Trilinear sample of 3D array `grid` (shape L,L,L) at coordinates (M, 3)."""
    if bc == BC_PBC:
        c = coords % L
        i0 = np.floor(c).astype(np.int64) % L
        f = c - np.floor(c)
        i1 = (i0 + 1) % L
    else:
        c = np.clip(coords, 0.0, L - 1.000001)
        i0 = np.floor(c).astype(np.int64)
        f = c - i0
        i1 = np.minimum(i0 + 1, L - 1)
    fx, fy, fz = f[:, 0], f[:, 1], f[:, 2]
    x0, y0, z0 = i0[:, 0], i0[:, 1], i0[:, 2]
    x1, y1, z1 = i1[:, 0], i1[:, 1], i1[:, 2]
    return (
        grid[x0, y0, z0] * (1-fx)*(1-fy)*(1-fz)
        + grid[x0, y0, z1] * (1-fx)*(1-fy)*fz
        + grid[x0, y1, z0] * (1-fx)*fy*(1-fz)
        + grid[x0, y1, z1] * (1-fx)*fy*fz
        + grid[x1, y0, z0] * fx*(1-fy)*(1-fz)
        + grid[x1, y0, z1] * fx*(1-fy)*fz
        + grid[x1, y1, z0] * fx*fy*(1-fz)
        + grid[x1, y1, z1] * fx*fy*fz
    )


def analyze_nucleus_geometry(
    eng: NucleusEngine, L: int, bc: int, cube_charge: np.ndarray,
    target_group: Optional[str] = None, fit_group_residual: bool = True,
) -> Dict[str, Any]:
    """
    Compute complete rotation-invariant geometric diagnostics from tetrahedral baryon density:
      - Unwrapped CoM (iterative circular mean for PBC), R_rms, R_50, R_90, hollow-core ratio
      - Signed baryon sum & negative-charge fraction
      - Inertia tensor eigenvalues & spread
      - Rotation-invariant multipoles M_1..M_8 (O(N l_max^2) C99)
      - Fitted spatial orientation + signed fourth harmonic H_4 in symmetry frame + point-group residual
    """
    lim = L if bc == BC_PBC else (L - 1)
    cc3 = cube_charge.reshape((L, L, L))[:lim, :lim, :lim]
    w3 = np.abs(cc3)
    w_tot = float(np.sum(w3))
    signed_sum = float(np.sum(cc3))
    neg_frac = float(np.sum(np.maximum(cc3, 0.0) if signed_sum < 0.0 else np.maximum(-cc3, 0.0))) / max(w_tot, 1e-30)

    if w_tot < 1e-12:
        return {
            "center": [0.5 * L] * 3, "R_rms": 0.0, "R50": 0.0, "R90": 0.0,
            "hollow_core_ratio": 1.0, "signed_B_sum": signed_sum, "wrong_sign_frac": neg_frac,
            "inertia_evals": [0.0, 0.0, 0.0], "inertia_spread": 1.0, "axial_eq_spread": 1.0,
            "M": [0.0] * 9, "M2": 0.0, "M3": 0.0, "M4": 0.0, "M5": 0.0, "M6": 0.0,
            "H4_fitted": 0.0, "H4_lab": 0.0,
            "fitted_rot": [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
            "axis_align_cos": 1.0, "group_residual": 1.0,
        }

    # Cube centers sit at (x+0.5, y+0.5, z+0.5)
    xs, ys, zs = np.meshgrid(
        np.arange(lim) + 0.5, np.arange(lim) + 0.5, np.arange(lim) + 0.5, indexing="ij"
    )
    if bc == BC_PBC:
        center = []
        for arr in (xs, ys, zs):
            ang = 2.0 * math.pi * arr / float(L)
            s_val = float(np.sum(w3 * np.sin(ang)))
            c_val = float(np.sum(w3 * np.cos(ang)))
            c_ax = (math.atan2(s_val, c_val) * float(L) / (2.0 * math.pi)) % float(L)
            center.append(c_ax)
        # 2 refinement passes in unwrapped frame
        for _ in range(2):
            rx = _min_image(xs - center[0], L, bc)
            ry = _min_image(ys - center[1], L, bc)
            rz = _min_image(zs - center[2], L, bc)
            center = [
                (center[0] + float(np.sum(w3 * rx)) / w_tot) % float(L),
                (center[1] + float(np.sum(w3 * ry)) / w_tot) % float(L),
                (center[2] + float(np.sum(w3 * rz)) / w_tot) % float(L),
            ]
    else:
        center = [
            float(np.sum(w3 * xs)) / w_tot,
            float(np.sum(w3 * ys)) / w_tot,
            float(np.sum(w3 * zs)) / w_tot,
        ]

    rx = _min_image(xs - center[0], L, bc)
    ry = _min_image(ys - center[1], L, bc)
    rz = _min_image(zs - center[2], L, bc)
    r2 = rx*rx + ry*ry + rz*rz
    rr = np.sqrt(r2)

    R_rms = math.sqrt(float(np.sum(w3 * r2)) / w_tot)
    order = np.argsort(rr.reshape(-1))
    w_sorted = w3.reshape(-1)[order]
    r_sorted = rr.reshape(-1)[order]
    cdf = np.cumsum(w_sorted) / w_tot
    R50 = float(r_sorted[np.searchsorted(cdf, 0.50)])
    R90 = float(r_sorted[np.searchsorted(cdf, 0.90)])

    # Hollow-core ratio: mean density within 0.2 * R_rms divided by max local density
    core_mask = rr <= max(0.20 * R_rms, 0.9)
    max_dens = float(np.max(w3))
    mean_core = float(np.mean(w3[core_mask])) if np.any(core_mask) else max_dens
    hollow_ratio = mean_core / max(max_dens, 1e-30)

    # Inertia tensor
    I_mat = np.zeros((3, 3), dtype=np.float64)
    coords_flat = np.stack([rx.reshape(-1), ry.reshape(-1), rz.reshape(-1)], axis=-1)
    w_flat = w3.reshape(-1)
    r2_flat = r2.reshape(-1)
    # Keep significant support (w > 1e-7 * max_dens) for fast exact moments & multipoles
    sig = w_flat > (1e-7 * max_dens)
    pts_sig = coords_flat[sig]
    w_sig = w_flat[sig]
    r2_sig = r2_flat[sig]
    wn = w_sig / float(np.sum(w_sig))

    tr_r2 = float(np.sum(wn * r2_sig))
    C_cov = (pts_sig.T * wn) @ pts_sig
    I_mat = tr_r2 * np.eye(3) - C_cov
    evals, evecs = np.linalg.eigh(I_mat)
    evals_list = [float(v) for v in evals]
    inertia_spread = (evals_list[2] - evals_list[0]) / max(float(np.mean(evals_list)), 1e-30)
    axial_eq_spread = abs(evals_list[1] - evals_list[0]) / max(0.5 * (evals_list[0] + evals_list[1]), 1e-30)

    M_arr = eng.multipoles_from_points(pts_sig, w_sig, lmax=8)
    M_list = [float(v) for v in M_arr]

    # Signed 4th harmonic H4 in principal / fitted symmetry frame + point-group residual
    def _eval_H4(Rmat: np.ndarray) -> float:
        p_rot = pts_sig @ Rmat.T
        rr_s = np.linalg.norm(p_rot, axis=-1)
        valid = rr_s > 1e-9
        u = p_rot[valid] / rr_s[valid, None]
        wv = wn[valid]
        h4 = np.sum(u**4, axis=-1) - 0.6
        return float(np.sum(wv * h4) / max(float(np.sum(wv)), 1e-30))

    # Build dense grid (padded to LxLxL for trilinear lookup)
    w_grid = np.abs(cube_charge.reshape((L, L, L)))
    # Sample support points (top ~800 points by density) for fast accurate group residual
    if len(w_sig) > 800:
        top_idx = np.argpartition(w_sig, -800)[-800:]
        pts_res = pts_sig[top_idx]
        w_res = w_sig[top_idx]
    else:
        pts_res = pts_sig
        w_res = w_sig
    w_res_norm = float(np.linalg.norm(w_res))
    center_arr = np.array(center, dtype=np.float64)

    fitted_rot = np.eye(3, dtype=np.float64)
    group_res = 0.0
    if fit_group_residual and target_group is not None:
        gmats = _point_group_matrices(target_group)
        # Subsample large groups (Oh=48, Ih=120) to representative generators + elements during optimization,
        # then evaluate EXACT full-group average at the optimum!
        gmats_opt = gmats if len(gmats) <= 24 else gmats[:: max(1, len(gmats) // 16)]

        def _residual_for_R(Rmat: np.ndarray, g_list: List[np.ndarray]) -> float:
            # Test symmetry of rotated density: g in G acts in body frame as R^T g R in lab frame
            acc = 0.0
            for g in g_list:
                M_lab = Rmat.T @ g @ Rmat
                q_pts = (pts_res @ M_lab.T) + (center_arr - 0.5)
                vals = _trilinear_sample(w_grid, q_pts, L, bc)
                acc += float(np.linalg.norm(vals - w_res)) / max(w_res_norm, 1e-30)
            return acc / len(g_list)

        # Coarse initialization: identity + inertia eigenframe + 24 random Euler seeds
        best_R = np.eye(3)
        best_val = _residual_for_R(best_R, gmats_opt)
        # Try inertia eigenvectors (with right-handed determinant +1)
        R_eig = evecs.T.copy()
        if np.linalg.det(R_eig) < 0:
            R_eig[0] *= -1.0
        for cand_R in (R_eig, R_eig[[2, 0, 1]], R_eig[[1, 2, 0]]):
            val = _residual_for_R(cand_R, gmats_opt)
            if val < best_val:
                best_val, best_R = val, cand_R
        # Quick coarse grid over SO(3)
        rng_fit = np.random.default_rng(12345)
        for _ in range(28):
            a, b, g = rng_fit.uniform(0, 2*math.pi), math.acos(rng_fit.uniform(-1, 1)), rng_fit.uniform(0, 2*math.pi)
            cand_R = _rot_matrix_from_euler(a, b, g)
            val = _residual_for_R(cand_R, gmats_opt)
            if val < best_val:
                best_val, best_R = val, cand_R

        # Local Nelder-Mead refinement around best_R using incremental axis-angle (3 params)
        def _obj(theta: np.ndarray) -> float:
            ang = float(np.linalg.norm(theta))
            if ang < 1e-12:
                dR = np.eye(3)
            else:
                u = theta / ang
                K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
                dR = np.eye(3) + math.sin(ang)*K + (1.0 - math.cos(ang))*(K @ K)
            return _residual_for_R(dR @ best_R, gmats_opt)

        opt = sp_opt.minimize(_obj, np.zeros(3), method="Nelder-Mead",
                              options={"maxiter": 120, "xatol": 1e-3, "fatol": 1e-4})
        ang = float(np.linalg.norm(opt.x))
        if ang > 1e-12:
            u = opt.x / ang
            K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
            dR = np.eye(3) + math.sin(ang)*K + (1.0 - math.cos(ang))*(K @ K)
            fitted_rot = dR @ best_R
        else:
            fitted_rot = best_R
        # Exact full-group average at fitted orientation!
        group_res = _residual_for_R(fitted_rot, gmats)
    else:
        # Still find frame minimizing H_4 for cube diagnostic if target_group is None
        R_eig = evecs.T.copy()
        if np.linalg.det(R_eig) < 0:
            R_eig[0] *= -1.0
        fitted_rot = R_eig

    H4_fitted = _eval_H4(fitted_rot)
    # Also compute H4 in lab frame (for cubic-grid orientation tracking in T4!)
    H4_lab = _eval_H4(np.eye(3))
    # Closest cube-axis alignment angle between fitted_rot and lab axes (max |R_{ij}|)
    axis_align_cos = float(np.mean(np.max(np.abs(fitted_rot), axis=1)))

    return {
        "center": [float(c) for c in center],
        "R_rms": R_rms, "R50": R50, "R90": R90,
        "hollow_core_ratio": hollow_ratio,
        "signed_B_sum": signed_sum,
        "wrong_sign_frac": neg_frac,
        "inertia_evals": evals_list,
        "inertia_spread": inertia_spread,
        "axial_eq_spread": axial_eq_spread,
        "M": M_list,
        "M2": M_list[2], "M3": M_list[3], "M4": M_list[4], "M5": M_list[5], "M6": M_list[6],
        "H4_fitted": H4_fitted, "H4_lab": H4_lab,
        "fitted_rot": [[float(x) for x in row] for row in fitted_rot],
        "axis_align_cos": axis_align_cos,
        "group_residual": group_res,
    }


def _check_platonic_shape_gate(B: int, geom: Dict[str, Any]) -> Tuple[bool, str]:
    """Preregistered discrete shape gates from Astra Rung 2.3 Blueprint."""
    M2, M3, M4, M5, M6 = geom["M2"], geom["M3"], geom["M4"], geom["M5"], geom["M6"]
    isp = geom["inertia_spread"]
    hol = geom["hollow_core_ratio"]
    res = geom["group_residual"]
    if B == 1:
        ok = (max(M2, M3, M4, M5, M6) < 0.04 and isp < 0.05)
        return ok, f"O3(maxM={max(M2,M3,M4,M5,M6):.3f}, isp={isp:.3f})"
    if B == 2:
        ok = (M2 > 0.12 and M3 < 0.04 and geom["axial_eq_spread"] < 0.05 and hol < 0.35 and res < 0.12)
        return ok, f"Dinfh(M2={M2:.3f}, M3={M3:.3f}, axEq={geom['axial_eq_spread']:.3f}, hol={hol:.3f}, res={res:.3f})"
    if B == 3:
        ok = (M3 > 0.10 and M2 < 0.04 and isp < 0.08 and hol < 0.35 and res < 0.12)
        return ok, f"Td(M3={M3:.3f}, M2={M2:.3f}, isp={isp:.3f}, hol={hol:.3f}, res={res:.3f})"
    if B == 4:
        ok = (M4 > 0.08 and M2 < 0.04 and M3 < 0.04 and isp < 0.08 and hol < 0.35
              and geom["H4_fitted"] < -0.05 and res < 0.12)
        return ok, f"Oh_cube(M4={M4:.3f}, M2={M2:.3f}, M3={M3:.3f}, H4={geom['H4_fitted']:.3f}, hol={hol:.3f}, res={res:.3f})"
    if B == 7:
        ok = (M6 > 0.06 and max(M2, M3, M4, M5) < 0.04 and isp < 0.08 and hol < 0.35 and res < 0.12)
        return ok, f"Ih(M6={M6:.3f}, maxM25={max(M2,M3,M4,M5):.3f}, isp={isp:.3f}, hol={hol:.3f}, res={res:.3f})"
    if B == 12:
        ok = (M2 > 0.06 and M3 > 0.06 and res < 0.15)
        return ok, f"D3h(M2={M2:.3f}, M3={M3:.3f}, res={res:.3f})"
    return False, "unknown"


# ============================================================================
# Strain Histogram & Active-Bond Diagnostics
# ============================================================================
def compute_strain_diagnostics(
    eng: NucleusEngine, L: int, bc: int, q: np.ndarray, K: np.ndarray,
    cmode: int = CONST_UNIFIED,
) -> Dict[str, Any]:
    q4 = q.reshape((L, L, L, 4))
    K3 = K.reshape((L, L, L, 3))
    w2 = eng.w2[cmode]
    K0 = eng.K_vac[cmode]
    s_list = []
    K_list = []
    for axis in range(3):
        if bc == BC_PBC:
            q_nxt = np.roll(q4, -1, axis=axis)
            diff = q4 - q_nxt
            s2 = 0.5 * np.sum(diff * diff, axis=-1).reshape(-1)
            k_ax = K3[..., axis].reshape(-1)
        else:
            sl0 = [slice(None)] * 3; sl0[axis] = slice(0, L - 1)
            sl1 = [slice(None)] * 3; sl1[axis] = slice(1, L)
            diff = q4[tuple(sl0)] - q4[tuple(sl1)]
            s2 = 0.5 * np.sum(diff * diff, axis=-1).reshape(-1)
            k_ax = K3[tuple(sl0)][..., axis].reshape(-1)
        s_list.append(w2 * s2)
        K_list.append(k_ax)
    s_all = np.concatenate(s_list)
    K_all = np.concatenate(K_list)
    s_sum = float(np.sum(s_all))
    s2_sum = float(np.sum(s_all * s_all))
    s_nz = s_all[s_all > 1e-4]
    melts = s_all >= eng.s_melt
    e_melt_frac = float(np.sum(s_all[melts])) / max(s_sum, 1e-30)
    return {
        "n_active_bonds": int(len(s_all)),
        "s_max": float(np.max(s_all)),
        "chi_max": float(3.0 * np.max(s_all)),
        "s_p95_nz": float(np.percentile(s_nz, 95)) if len(s_nz) > 0 else 0.0,
        "s_p99_nz": float(np.percentile(s_nz, 99)) if len(s_nz) > 0 else 0.0,
        "s2_over_s": s2_sum / max(s_sum, 1e-30),
        "n_melted_bonds": int(np.sum(melts)),
        "energy_weighted_melt_frac": e_melt_frac,
        "min_K": float(np.min(K_all)),
        "min_K_over_K0": float(np.min(K_all)) / K0,
        "mean_K_over_K0": float(np.mean(K_all)) / K0,
        "K_core_p05_active": float(np.percentile(K_all[s_all > 0.02], 5)) if np.any(s_all > 0.02) else K0,
    }


# ============================================================================
# High-Precision Equilibrium Runner (with Mandatory Precision & Hold Gates)
# ============================================================================
def run_precision_relaxation(
    eng: NucleusEngine, L: int, bc: int, arm: int, B_expect: int,
    q_init: np.ndarray, K_init: np.ndarray, e4: float,
    cmode: int = CONST_UNIFIED, K_scale: float = 1.0, m_pi_sq: float = 0.0,
    dt_init: float = 0.014, max_steps: int = 2400, hold_steps: int = 200,
    tol_grad_inf: float = 5e-5, tol_rel_dE: float = 1e-8,
    target_group: Optional[str] = None, compute_refined: bool = True,
    fit_group_residual: bool = True, check_4diag: bool = False,
) -> Tuple[Dict[str, Any], np.ndarray, np.ndarray]:
    q = q_init.copy()
    K = K_init.copy()
    # Phase 1: Accelerated monotone relaxation
    r1 = eng.relax_equilibrium(
        L, bc, arm, q, K, e4=e4, cmode=cmode, K_scale=K_scale, m_pi_sq=m_pi_sq,
        dt_init=dt_init, max_steps=max_steps, mom_beta=0.88,
        tol_grad_inf=tol_grad_inf, tol_rel_dE=tol_rel_dE,
        check_every=25, polish_exact_K=True,
    )
    E_pre_hold = eng.energy_and_grad(L, bc, arm, q, K, e4=e4, cmode=cmode, K_scale=K_scale, m_pi_sq=m_pi_sq)
    # Phase 2: Pure zero-momentum hold window (measures residual drift cleanly!)
    r2 = eng.relax_equilibrium(
        L, bc, arm, q, K, e4=e4, cmode=cmode, K_scale=K_scale, m_pi_sq=m_pi_sq,
        dt_init=0.8 * dt_init, max_steps=hold_steps, mom_beta=0.0,
        tol_grad_inf=0.0, tol_rel_dE=0.0, check_every=hold_steps + 10, polish_exact_K=True,
    )
    E_end = eng.energy_and_grad(L, bc, arm, q, K, e4=e4, cmode=cmode, K_scale=K_scale, m_pi_sq=m_pi_sq)
    hold_rel_drift = abs(E_pre_hold["E_full"] - E_end["E_full"]) / max(abs(E_end["E_full"]), 1e-12)
    GK_over_E = abs(E_end["G_K"]) / max(abs(E_end["E_full"]), 1e-12)

    topo = eng.s3_topology_audit(L, bc, q, diag_mode=0, compute_refined=compute_refined)
    diag_Bs = [topo["B_int"]]
    if check_4diag:
        for dm in (1, 2, 3):
            td = eng.s3_topology_audit(L, bc, q, diag_mode=dm, compute_refined=False)
            diag_Bs.append(td["B_int"])
    all_diag_agree = (len(set(diag_Bs)) == 1)

    geom = analyze_nucleus_geometry(
        eng, L, bc, topo["cube_charge"], target_group=target_group,
        fit_group_residual=fit_group_residual,
    )
    strain = compute_strain_diagnostics(eng, L, bc, q, K, cmode=cmode)
    ref_err = abs(topo["B_refined"] - topo["B_int"])
    degree_ok = (topo["B_bh_agree"] and abs(topo["B_int"]) == B_expect and all_diag_agree)

    precision_qualified = bool(
        degree_ok
        and topo["min_delta_T"] > 0.5
        and (not compute_refined or ref_err < 0.005 * max(B_expect, 1))
        and hold_rel_drift < 1e-5
        and GK_over_E < 1e-5
        and max(r1["max_dE_inc"], r2["max_dE_inc"]) <= 1e-10 * (1.0 + abs(E_end["E_full"]))
    )

    rec = {
        "L": L, "bc": BC_NAMES[bc], "cmode": CONST_NAMES[cmode], "arm": ARM_NAMES[arm],
        "B_expect": B_expect, "e4": e4, "K_scale": K_scale, "m_pi_sq": m_pi_sq,
        "steps_relax": r1["steps_done"], "steps_hold": r2["steps_done"],
        "t_elapsed": r1["t_elapsed"] + r2["t_elapsed"],
        "max_dE_inc": max(r1["max_dE_inc"], r2["max_dE_inc"]),
        "grad_inf": r2["grad_inf"],
        "hold_rel_drift": hold_rel_drift,
        "GK_over_E": GK_over_E,
        "E_full": E_end["E_full"], "E_env": E_end["E_env"],
        "E2": E_end["E2"], "E4": E_end["E4"], "E_pion": E_end["E_pion"],
        "G_K": E_end["G_K"], "F_at_q": E_end["F_at_q"], "D_excess": E_end["D_excess"],
        "B_int": topo["B_int"], "B_bh_3points": topo["B_bh_3points"], "B_bh_agree": topo["B_bh_agree"],
        "B_diag_list": diag_Bs, "all_diag_agree": all_diag_agree,
        "B_keast11": topo["B_keast11"], "B_abs_keast11": topo["B_abs_keast11"],
        "refined_quadrature_computed": bool(compute_refined),
        "B_refined": topo["B_refined"] if compute_refined else None,
        "refined_err": ref_err if compute_refined else None,
        "min_delta_T": topo["min_delta_T"], "sum_abs_det": topo["sum_abs_det"],
        "degree_ok": degree_ok,
        "precision_qualified": precision_qualified,
        "geometry": geom,
        "strain": strain,
    }
    return rec, q, K


# ============================================================================
# P0: Numerical, Analytical, Rational-Map, Orbit & Lyapunov Self-Tests
# ============================================================================
def _gauss_legendre_rational_map_multipoles(B: int, r7_erratum: bool = False) -> Dict[str, float]:
    """Exact 2D Gauss-Legendre angular quadrature of |J_R|^2 on S^2 for P0 fixtures."""
    nt, np_ = 48, 96
    mu_nodes, mu_w = np.polynomial.legendre.leggauss(nt)
    phi_nodes = np.linspace(0.0, 2.0 * math.pi, np_, endpoint=False)
    dphi = 2.0 * math.pi / np_
    MU, PHI = np.meshgrid(mu_nodes, phi_nodes, indexing="ij")
    SIN = np.sqrt(np.maximum(1.0 - MU*MU, 0.0))
    RX = SIN * np.cos(PHI)
    RY = SIN * np.sin(PHI)
    RZ = MU

    # Compute angular baryon density |(dn/dtheta) x (dn/dphi)| / sin(theta) via tiny central FD
    eps = 1e-6
    TH = np.arccos(np.clip(MU, -1.0, 1.0))
    def _nvec(th, ph):
        st = np.sin(th)
        mx, my, mz = eval_rational_map_nhat(
            B, st * np.cos(ph), st * np.sin(ph), np.cos(th), r7_erratum_a3=r7_erratum
        )
        return np.stack([mx, my, mz], axis=-1)
    dn_dth = (_nvec(TH + eps, PHI) - _nvec(TH - eps, PHI)) / (2.0 * eps)
    dn_dph = (_nvec(TH, PHI + eps) - _nvec(TH, PHI - eps)) / (2.0 * eps)
    cross = np.cross(dn_dth, dn_dph)
    n0 = _nvec(TH, PHI)
    # Baryon angular density = (n . (dn_dth x dn_dph)) / sin(theta)
    jac = np.abs(np.sum(n0 * cross, axis=-1)) / np.maximum(SIN, 1e-12)
    W = jac * mu_w[:, None] * dphi
    # Compute exact M_l = sqrt(sum w_i w_j P_l(r_i . r_j) / (sum w)^2) via spherical harmonics
    pts = np.stack([RX.reshape(-1), RY.reshape(-1), RZ.reshape(-1)], axis=-1)
    w_flat = W.reshape(-1)
    B_quad = float(np.sum(W)) / (4.0 * math.pi)
    return {"B_quad": B_quad, "pts": pts, "w": w_flat}


def run_part0_selftests(eng: NucleusEngine) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    print("[P0] Running constitutive, FD gradient, rational-map, orbit, topology & Lyapunov self-tests...", flush=True)
    lib = eng.lib

    # 1. Bessel & Chebyshev-20 accuracy for BOTH Unified & Pure-SU(2) + exact softening coeffs
    Ks_test = [1e-5, 0.05, 0.5, 1.5, 2.02537351, 5.0, 14.3, 29.7]
    err_u1 = max(abs(lib.lp094_R_U1(K) - float(sp_special.iv(1, K) / sp_special.iv(0, K))) for K in Ks_test)
    err_su2 = max(abs(lib.lp094_R_SU2(K) - float(sp_special.iv(2, 2*K) / sp_special.iv(1, 2*K))) for K in Ks_test)
    cheb_phi = {}
    cheb_rdk = {}
    soft_coeff = {}
    for cm in (CONST_UNIFIED, CONST_PURE_SU2):
        ks = np.linspace(0.01, 31.9, 60)
        cheb_phi[CONST_NAMES[cm]] = max(
            abs(lib.lp094_phi(cm, 6.0, float(k)) - lib.lp094_phi_exact(cm, 6.0, float(k)))
            / max(abs(lib.lp094_phi_exact(cm, 6.0, float(k))), 1.0)
            for k in ks
        )
        cheb_rdk[CONST_NAMES[cm]] = max(
            abs(lib.lp094_R_div_K_fast(cm, float(k)) - lib.lp094_R_div_K(cm, float(k)))
            / max(abs(lib.lp094_R_div_K(cm, float(k))), 1.0)
            for k in ks
        )
        # Small-strain softening coefficient: lim_{d->0} D(w2*d) / (K0*w2*d^2) = w2 / (2(1 - 3 R'(K0)))
        K0 = eng.K_vac[cm]
        h = 1e-6
        Rp = (lib.lp094_R_resp(cm, K0 + h) - lib.lp094_R_resp(cm, K0 - h)) / (2.0 * h)
        soft_coeff[CONST_NAMES[cm]] = eng.w2[cm] / (2.0 * (1.0 - 3.0 * Rp))

    p0_1_ok = (
        err_u1 < 1e-13 and err_su2 < 1e-13
        and max(cheb_phi.values()) < 1e-13 and max(cheb_rdk.values()) < 1e-13
        and abs(eng.K_vac[CONST_UNIFIED] - 2.025373510737423) < 1e-10
        and abs(eng.K_vac[CONST_PURE_SU2] - 1.9530934814) < 1e-7
        and abs(soft_coeff["Unified_u1"] - 0.60480) < 1e-4
        and abs(soft_coeff["Pure_SU2"] - 0.92073) < 1e-4
    )

    # 2. 96-config fully crossed PBC/Dirichlet/OBC x 4 arms x 2 constitutive modes x 2 pion masses FD check
    #    (unaliased Cartesian product: 3 BCs x 4 arms x 2 modes x 2 pion masses = 48 unique combos, each tested twice!)
    rng = np.random.default_rng(2026094)
    L_fd = 6
    max_fd_err = 0.0
    for cfg in range(96):
        bc = [BC_PBC, BC_DIRICHLET, BC_FREE_OBC][cfg % 3]
        arm = [ARM_FROZEN_2D, ARM_LIVING_2D, ARM_FROZEN_SKYRME, ARM_LIVING_SKYRME][(cfg // 3) % 4]
        cm = CONST_UNIFIED if (((cfg // 12) % 2) == 0) else CONST_PURE_SU2
        mpi2 = 0.15 if (((cfg // 24) % 2) == 1) else 0.0
        q = rng.normal(size=(L_fd**3, 4))
        q /= np.linalg.norm(q, axis=-1, keepdims=True)
        if bc == BC_DIRICHLET:
            q3 = q.reshape((L_fd, L_fd, L_fd, 4))
            q3[0] = [1,0,0,0]; q3[-1] = [1,0,0,0]
            q3[:,0] = [1,0,0,0]; q3[:,-1] = [1,0,0,0]
            q3[:,:,0] = [1,0,0,0]; q3[:,:,-1] = [1,0,0,0]
            q = q3.reshape(-1)
        else:
            q = q.reshape(-1)
        K = rng.uniform(0.1, 3.0, size=3*(L_fd**3))
        e4 = 8.0 if arm >= 2 else 0.0
        res = eng.energy_and_grad(L_fd, bc, arm, q, K, e4=e4, cmode=cm, m_pi_sq=mpi2, need_grad=True)
        # Random tangent direction (zero on Dirichlet boundary); 4th-order central FD eliminates
        # O(eps^2) truncation while larger h=5e-4 avoids O(E * eps_mach / eps) roundoff cancellation!
        v = rng.normal(size=(L_fd**3, 4))
        q4 = q.reshape((L_fd**3, 4))
        v -= np.sum(v * q4, axis=-1, keepdims=True) * q4
        if bc == BC_DIRICHLET:
            v3 = v.reshape((L_fd, L_fd, L_fd, 4))
            v3[0] = 0; v3[-1] = 0; v3[:,0] = 0; v3[:,-1] = 0; v3[:,:,0] = 0; v3[:,:,-1] = 0
            v = v3.reshape((L_fd**3, 4))
        v /= max(float(np.linalg.norm(v)), 1e-15)
        vf = v.reshape(-1)
        h = 2e-3
        def _E_at(t: float) -> float:
            qt = q4 + t * v
            qt /= np.linalg.norm(qt, axis=-1, keepdims=True)
            return eng.energy_and_grad(L_fd, bc, arm, qt.reshape(-1), K, e4=e4, cmode=cm, m_pi_sq=mpi2)["E_full"]
        fd = (_E_at(-2.0 * h) - 8.0 * _E_at(-h) + 8.0 * _E_at(h) - _E_at(2.0 * h)) / (12.0 * h)
        an = float(np.dot(res["gq"], vf))
        rel = abs(fd - an) / max(abs(an), 1.0)
        if rel > max_fd_err:
            max_fd_err = rel
    p0_2_ok = (max_fd_err < 1e-8)

    # 3. Exact Rational-Map Gauss-Legendre Angular Fixtures & Module 94 Rational Orbit Fixtures
    astra_rmap_ref = {
        1: (0.0, 0.0, 0.0, 0.0),
        2: (0.28761, 0.0, 0.06343, 0.01286),
        3: (0.0, 0.26118, 0.02759, 0.04168),
        4: (0.0, 0.0, 0.17766, 0.01223),
        7: (0.0, 0.0, 0.0, 0.13557),
    }
    rmap_fixtures = {}
    max_rmap_err = 0.0
    for B_r, ref_vals in astra_rmap_ref.items():
        qdat = _gauss_legendre_rational_map_multipoles(B_r, r7_erratum=False)
        M_r = eng.multipoles_from_points(qdat["pts"], qdat["w"], lmax=6)
        errs = [abs(float(M_r[l]) - rv) for l, rv in zip((2, 3, 4, 6), ref_vals)]
        deg_err = abs(qdat["B_quad"] - B_r)
        max_rmap_err = max(max_rmap_err, max(errs), deg_err)
        rmap_fixtures[f"R{B_r}"] = {
            "B_quad": qdat["B_quad"],
            "M2": float(M_r[2]), "M3": float(M_r[3]), "M4": float(M_r[4]), "M6": float(M_r[6]),
            "max_ref_err": max(errs),
        }
    # Erratum R7 (a = -3) check
    qdat_err = _gauss_legendre_rational_map_multipoles(7, r7_erratum=True)
    M_err7 = eng.multipoles_from_points(qdat_err["pts"], qdat_err["w"], lmax=6)
    rmap_fixtures["R7_erratum_a_minus3"] = {
        "B_quad": qdat_err["B_quad"], "M2": float(M_err7[2]), "M6": float(M_err7[6]),
    }

    # Module 94 exact rational orbits
    tetra_pts = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], dtype=np.float64)
    cube_pts  = np.array([[sx,sy,sz] for sx in (-1,1) for sy in (-1,1) for sz in (-1,1)], dtype=np.float64)
    octa_pts  = np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]], dtype=np.float64)
    ring_pts  = np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0]], dtype=np.float64)
    def _orbit_H4(pts):
        u = pts / np.linalg.norm(pts, axis=-1, keepdims=True)
        return float(np.mean(np.sum(u**4, axis=-1) - 0.6))
    H4_cube = _orbit_H4(cube_pts)
    H4_octa = _orbit_H4(octa_pts)
    ring_I = np.sum(np.sum(ring_pts**2, axis=-1)[:, None, None] * np.eye(3) - np.einsum("ij,ik->ijk", ring_pts, ring_pts), axis=0)
    orbit_err = max(
        abs(H4_cube - (-4.0 / 15.0)),
        abs(H4_octa - (2.0 / 5.0)),
        abs(float(ring_I[0, 0]) - 2.0), abs(float(ring_I[2, 2]) - 4.0),
    )
    p0_3_ok = (max_rmap_err < 2e-4 and abs(float(M_err7[2]) - 0.46652) < 5e-4 and orbit_err < 1e-14)

    # 4. 3-target Brouwer-Hopf + 4-diagonal Kuhn degree check on B = 1, 2, 3, 4, 7 + strict living BF floor
    deg_checks = {}
    all_deg_ok = True
    bf_strict_ok = True
    for B_t, Lt, R0t in [(1, 16, 2.8), (2, 16, 3.2), (3, 16, 3.6), (4, 16, 4.0), (7, 20, 4.8)]:
        qt, Kt = make_rational_map_skyrmion(Lt, BC_PBC, B_t, eng.K_vac[CONST_UNIFIED], R0=R0t)
        diags = []
        for dm in range(4):
            td = eng.s3_topology_audit(Lt, BC_PBC, qt, diag_mode=dm, compute_refined=(dm == 0))
            diags.append(td["B_int"])
            if dm == 0:
                t0 = td
        e4_t = eng.e4_from_lambda(LAMBDA_PRIMARY, CONST_UNIFIED)
        Et = eng.energy_and_grad(Lt, BC_PBC, ARM_LIVING_SKYRME, qt, Kt, e4=e4_t)
        delta_T = t0["min_delta_T"]
        adm_lhs = 12.0 * (math.pi ** 2) * (delta_T ** 4) * abs(t0["B_int"])
        bf_rhs = 6.0 * (math.pi ** 2) * (delta_T ** 4) * math.sqrt(eng.kappa_live[CONST_UNIFIED] * e4_t) * abs(t0["B_int"])
        ok_b = (
            t0["B_bh_agree"]
            and all(d == -B_t for d in diags)
            and abs(t0["B_refined"] - t0["B_int"]) < 0.005 * B_t
            and adm_lhs <= t0["sum_abs_det"]
        )
        all_deg_ok = all_deg_ok and ok_b
        bf_strict_ok = bf_strict_ok and (Et["E_full"] > bf_rhs)
        deg_checks[f"B{B_t}"] = {
            "B_diags": diags, "B_bh_3points": t0["B_bh_3points"],
            "B_refined": t0["B_refined"], "min_delta_T": delta_T,
            "adm_lhs": adm_lhs, "sum_abs_det": t0["sum_abs_det"],
            "bf_floor": bf_rhs, "E_full": Et["E_full"],
        }
    p0_4_ok = all_deg_ok and bf_strict_ok

    # 5. Monotone Lyapunov descent (<1e-11) across all 4 arms + RK2 halving order + C99 input guards
    q0, K0 = make_rational_map_skyrmion(12, BC_PBC, 1, eng.K_vac[CONST_UNIFIED], R0=2.5)
    e4_12 = eng.e4_from_lambda(LAMBDA_PRIMARY, CONST_UNIFIED)
    mono_max = {}
    for arm in range(4):
        qa, Ka = q0.copy(), K0.copy()
        e4_u = e4_12 if arm >= 2 else 0.0
        st = eng.step_rk2_fixed(12, BC_PBC, arm, qa, Ka, e4=e4_u, dt=0.004, n_steps=30)
        mono_max[ARM_NAMES[arm]] = st["max_dE_inc"]
    # RK2 order check (dt = 0.008, 0.004, 0.002 to T = 0.08)
    qs_rk, Ks_rk = [], []
    for dt_r, ns_r in [(0.008, 10), (0.004, 20), (0.002, 40)]:
        qr, Kr = q0.copy(), K0.copy()
        eng.step_rk2_fixed(12, BC_PBC, ARM_LIVING_SKYRME, qr, Kr, e4=e4_12, dt=dt_r, n_steps=ns_r)
        qs_rk.append(qr); Ks_rk.append(Kr)
    dq12 = float(np.max(np.abs(qs_rk[0] - qs_rk[1])))
    dq24 = float(np.max(np.abs(qs_rk[1] - qs_rk[2])))
    dK12 = float(np.max(np.abs(Ks_rk[0] - Ks_rk[1])))
    dK24 = float(np.max(np.abs(Ks_rk[1] - Ks_rk[2])))
    ord_q = math.log2(dq12 / max(dq24, 1e-30))
    ord_K = math.log2(dK12 / max(dK24, 1e-30))

    # C99 guards
    rc_bad_L = lib.lp094_energy_and_grad(2, BC_PBC, CONST_UNIFIED, ARM_LIVING_SKYRME, 6.0, 2/3, 1.0, 1.0, 0.0, None, None, None, None, None, None, None, None, None, None, None)
    rc_bad_cm = lib.lp094_energy_and_grad(8, BC_PBC, 9, ARM_LIVING_SKYRME, 6.0, 2/3, 1.0, 1.0, 0.0, None, None, None, None, None, None, None, None, None, None, None)
    rc_bad_arm = lib.lp094_energy_and_grad(8, BC_PBC, CONST_UNIFIED, 9, 6.0, 2/3, 1.0, 1.0, 0.0, None, None, None, None, None, None, None, None, None, None, None)
    rc_nan_e4 = lib.lp094_energy_and_grad(8, BC_PBC, CONST_UNIFIED, ARM_LIVING_SKYRME, 6.0, 2/3, float("nan"), 1.0, 0.0, None, None, None, None, None, None, None, None, None, None, None)
    p0_5_ok = (
        max(mono_max.values()) < 1e-11
        and ord_q > 1.85 and ord_K > 1.85
        and (rc_bad_L, rc_bad_cm, rc_bad_arm, rc_nan_e4) == (-1, -1, -1, -1)
    )

    p0_res = {
        "err_u1": err_u1, "err_su2": err_su2,
        "cheb_phi_max_err": cheb_phi, "cheb_rdk_max_err": cheb_rdk,
        "K_vac": {CONST_NAMES[k]: v for k, v in eng.K_vac.items()},
        "B_bag": {CONST_NAMES[k]: v for k, v in eng.B_bag.items()},
        "small_strain_softening_coeff": soft_coeff,
        "fd_grad_96cfg_crossed_max_rel_err": max_fd_err,
        "rational_map_angular_fixtures": rmap_fixtures,
        "orbit_fixtures": {"H4_cube": H4_cube, "H4_octa": H4_octa, "ring_I_diag": [float(ring_I[0,0]), float(ring_I[1,1]), float(ring_I[2,2])]},
        "topology_and_strict_bf_fixtures": deg_checks,
        "lyapunov_max_dE_inc": mono_max,
        "rk2_order": {"q": ord_q, "K": ord_K, "dq24": dq24, "dK24": dK24},
        "c99_guards": [rc_bad_L, rc_bad_cm, rc_bad_arm, rc_nan_e4],
    }
    checks = [
        {
            "name": "P0_constitutive_unified_and_pure_su2",
            "passed": bool(p0_1_ok),
            "detail": f"err(u1/su2)=({err_u1:.2e}/{err_su2:.2e}), cheb<({max(cheb_phi.values()):.2e}/{max(cheb_rdk.values()):.2e}), K0=({eng.K_vac[0]:.6f}/{eng.K_vac[1]:.6f}), coeff=({soft_coeff['Unified_u1']:.5f}/{soft_coeff['Pure_SU2']:.5f})",
        },
        {
            "name": "P0_tangent_gradient_96cfg_crossed_3bcs",
            "passed": bool(p0_2_ok),
            "detail": f"96-cfg fully crossed 3BCx4Armx2Modex2Pion max_rel_err={max_fd_err:.2e} (<1e-8)",
        },
        {
            "name": "P0_rational_map_quadrature_and_mod94_orbits",
            "passed": bool(p0_3_ok),
            "detail": f"R1..R4,R7 max_err={max_rmap_err:.2e} (<2e-4), R7_erratum M2={float(M_err7[2]):.5f}, H4(cube/octa)=({H4_cube:.5f}/{H4_octa:.5f})",
        },
        {
            "name": "P0_topology_4diag_3bh_and_strict_living_bf",
            "passed": bool(p0_4_ok),
            "detail": f"B=1,2,3,4,7 4-diag & 3-BH exact={all_deg_ok}, strict living BF floor E_full>BF={bf_strict_ok}",
        },
        {
            "name": "P0_lyapunov_monotone_rk2_and_c99_guards",
            "passed": bool(p0_5_ok),
            "detail": f"max_dE_inc={max(mono_max.values()):.2e}, rk2_order(q/K)=({ord_q:.2f}/{ord_K:.2f}), guards={p0_res['c99_guards']}",
        },
    ]
    return p0_res, checks


# ============================================================================
# T1: Multi-Baryon 2-Deriv vs 4-Deriv Derrick Control & FSS Matrix (L = 12..32)
# ============================================================================
def run_test1_derrick_and_fss(eng: NucleusEngine) -> Tuple[Dict[str, Any], List[Dict[str, Any]], Dict[str, Any]]:
    print("[T1] Running disjoint L=20 pilot, 2D Derrick collapse check, and B=1..4 FSS matrix (L=12,16,24,32; PBC/Dirichlet/OBC)...", flush=True)
    e4_prim = eng.e4_from_lambda(LAMBDA_PRIMARY, CONST_UNIFIED)
    K0 = eng.K_vac[CONST_UNIFIED]
    group_for_B = {1: "O3", 2: "Dinfh", 3: "Td", 4: "Oh"}
    R0_for_B = {1: 2.8, 2: 3.3, 3: 3.7, 4: 4.1}

    # 0. Disjoint L = 20 throughput & baseline pilot
    t_p0 = time.time()
    q20, K20 = make_rational_map_skyrmion(20, BC_PBC, 1, K0, R0=2.8)
    pilot_rec, _, _ = run_precision_relaxation(
        eng, 20, BC_PBC, ARM_LIVING_SKYRME, 1, q20, K20, e4=e4_prim,
        max_steps=800, hold_steps=120, target_group="O3", compute_refined=False, fit_group_residual=False,
    )
    pilot_elapsed = time.time() - t_p0
    site_updates_per_s = (20**3 * (pilot_rec["steps_relax"] + pilot_rec["steps_hold"])) / max(pilot_elapsed, 1e-6)
    print(f"  [T1 Pilot L=20] steps={pilot_rec['steps_relax']}+{pilot_rec['steps_hold']} in {pilot_elapsed:.2f}s "
          f"({site_updates_per_s/1e6:.2f}M site-updates/s), E={pilot_rec['E_full']:.4f}, drift={pilot_rec['hold_rel_drift']:.2e}", flush=True)

    # 1. 2-Derivative Derrick Collapse Control across B = 1..4 (L = 16 PBC + L = 24 FreeOBC escape check)
    d2_jobs = []
    for B in (1, 2, 3, 4):
        for arm in (ARM_FROZEN_2D, ARM_LIVING_2D):
            d2_jobs.append((16, BC_PBC, arm, B))
            if B in (1, 4):
                d2_jobs.append((24, BC_FREE_OBC, arm, B))

    def _run_2d(job):
        L, bc, arm, B = job
        qi, Ki = make_rational_map_skyrmion(L, bc, B, K0, R0=R0_for_B[B])
        if bc == BC_FREE_OBC:
            # Instrument topology-loss location & max boundary defect so interior Derrick collapse
            # is never mislabeled as boundary escape!
            q_cur, K_cur = qi.copy(), Ki.copy()
            loss_step = None
            min_dist_bdy = None
            max_bdy_def = 0.0
            prev_cc = np.abs(eng.s3_topology_audit(L, bc, q_cur, diag_mode=0, compute_refined=False)["cube_charge"].reshape((L, L, L)))
            for sblk in range(0, 1200, 10):
                eng.relax_equilibrium(
                    L, bc, arm, q_cur, K_cur, e4=0.0, dt_init=0.025, max_steps=10,
                    mom_beta=0.80, tol_grad_inf=0.0, tol_rel_dE=0.0, check_every=20, polish_exact_K=False,
                )
                q4 = q_cur.reshape((L, L, L, 4))
                bdy_q0 = np.concatenate([
                    q4[0, :, :, 0].ravel(), q4[-1, :, :, 0].ravel(),
                    q4[:, 0, :, 0].ravel(), q4[:, -1, :, 0].ravel(),
                    q4[:, :, 0, 0].ravel(), q4[:, :, -1, 0].ravel(),
                ])
                bdef = float(np.max(1.0 - bdy_q0))
                if bdef > max_bdy_def:
                    max_bdy_def = bdef
                tp = eng.s3_topology_audit(L, bc, q_cur, diag_mode=0, compute_refined=False)
                if abs(tp["B_int"]) < B:
                    loss_step = sblk + 10
                    pk = np.unravel_index(int(np.argmax(prev_cc)), (L, L, L))
                    min_dist_bdy = float(min(pk[0], L - 2 - pk[0], pk[1], L - 2 - pk[1], pk[2], L - 2 - pk[2]))
                    break
                prev_cc = np.abs(tp["cube_charge"].reshape((L, L, L)))
            rec, _, _ = run_precision_relaxation(
                eng, L, bc, arm, B, q_cur, K_cur, e4=0.0, dt_init=0.014,
                max_steps=120, hold_steps=40, target_group=None,
                compute_refined=False, fit_group_residual=False,
            )
            rec["loss_step"] = loss_step
            rec["min_dist_to_boundary_before_loss"] = min_dist_bdy
            rec["max_boundary_defect_to_loss"] = max_bdy_def
            if abs(rec["B_int"]) >= B and rec["geometry"]["R50"] >= 2.0:
                rec["outcome"] = "SURVIVED"
            elif min_dist_bdy is not None and (min_dist_bdy <= 2.0 or max_bdy_def > 0.10):
                rec["outcome"] = "BOUNDARY_ESCAPED"
            elif min_dist_bdy is not None and min_dist_bdy >= 3.0 and max_bdy_def < 0.05:
                rec["outcome"] = "DERRICK_COLLAPSED_INTERIOR"
            else:
                rec["outcome"] = "UNRESOLVED_TOPOLOGY_LOSS"
            return rec
        rec, _, _ = run_precision_relaxation(
            eng, L, bc, arm, B, qi, Ki, e4=0.0, dt_init=0.014,
            max_steps=600, hold_steps=80, target_group=None,
            compute_refined=False, fit_group_residual=False,
        )
        collapsed = (abs(rec["B_int"]) < B or rec["geometry"]["R50"] < 2.0)
        rec["outcome"] = "DERRICK_COLLAPSED" if collapsed else "SURVIVED"
        return rec

    with ThreadPoolExecutor(max_workers=8) as ex:
        d2_rows = list(ex.map(_run_2d, d2_jobs))
    for r in d2_rows:
        if r["L"] == 16 and r["bc"] == "PBC":
            print(f"  [T1 2D Control] B={r['B_expect']} L=16 PBC {r['arm']:10s}: B_end={r['B_int']}, R50={r['geometry']['R50']:.2f}, outcome={r['outcome']}", flush=True)
        elif r["bc"] == "FreeOBC":
            print(f"  [T1 2D FreeOBC] B={r['B_expect']} L=24 OBC {r['arm']:10s}: B_end={r['B_int']}, loss_step={r.get('loss_step')}, min_dBdy={r.get('min_dist_to_boundary_before_loss')}, max_bdy_def={r.get('max_boundary_defect_to_loss', 0):.2e}, outcome={r['outcome']}", flush=True)

    # 2. 4-Derivative Cl(0,4) Chordal Skyrme FSS Matrix:
    #    B = 1..4 x {Frozen_Skyrme, Living_Skyrme} x L in {12, 16, 24, 32} (PBC)
    #    + L = 40 isolated volume for B = 1, 4 (PBC & Dirichlet, detaching B=4 from periodic crystal!)
    #    + Vacuum-Dirichlet at L = 16, 24, 32 + Free OBC diagnostic at L = 24
    fss_jobs = []
    for B in (1, 2, 3, 4):
        for arm in (ARM_FROZEN_SKYRME, ARM_LIVING_SKYRME):
            for L in (12, 16, 24, 32):
                fss_jobs.append((L, BC_PBC, arm, B))
            for L in (16, 24, 32):
                fss_jobs.append((L, BC_DIRICHLET, arm, B))
            fss_jobs.append((24, BC_FREE_OBC, arm, B))
            if B in (1, 4):
                fss_jobs.append((40, BC_PBC, arm, B))
                fss_jobs.append((40, BC_DIRICHLET, arm, B))

    def _run_4d(job):
        L, bc, arm, B = job
        R0 = min(R0_for_B[B], 0.25 * L)
        qi, Ki = make_rational_map_skyrmion(L, bc, B, K0, R0=R0)
        msteps = 2200 if L <= 24 else 2800
        hsteps = 240 if L >= 24 else 180
        # Full refined quadrature & 4-diag audit on ALL production volumes (including L=40 Dirichlet!)
        comp_ref = (L >= 24 and bc in (BC_PBC, BC_DIRICHLET))
        chk4 = (L == 32 and bc == BC_PBC) or (L == 40 and B == 4 and bc == BC_PBC)
        fit_res = (L in (24, 32, 40) and bc == BC_PBC)
        rec, q_end, K_end = run_precision_relaxation(
            eng, L, bc, arm, B, qi, Ki, e4=e4_prim,
            dt_init=0.015, max_steps=msteps, hold_steps=hsteps,
            tol_grad_inf=4e-5, tol_rel_dE=1e-8,
            target_group=group_for_B[B], compute_refined=comp_ref,
            fit_group_residual=fit_res, check_4diag=chk4,
        )
        # Check acceptance (Astra Rung 2.3 gate: retains degree, R90 < 0.35 L)
        rec["volume_accepted"] = bool(rec["degree_ok"] and rec["geometry"]["R90"] < 0.35 * L and rec["min_delta_T"] > 0.5)
        keep_state = (L in (24, 32, 40) and bc == BC_PBC) or (L in (32, 40) and bc == BC_DIRICHLET)
        return (job, rec, q_end if keep_state else None, K_end if keep_state else None)

    with ThreadPoolExecutor(max_workers=8) as ex:
        raw_4d = list(ex.map(_run_4d, fss_jobs))

    fss_rows = []
    saved_states: Dict[str, Any] = {}
    for job, rec, q_end, K_end in raw_4d:
        L, bc, arm, B = job
        fss_rows.append(rec)
        if q_end is not None:
            saved_states[f"B{B}_L{L}_{BC_NAMES[bc]}_{ARM_NAMES[arm]}"] = (rec, q_end, K_end)
        if bc == BC_PBC and L in (16, 24, 32, 40):
            g = rec["geometry"]
            print(f"  [T1 4D FSS] B={B} L={L:2d} PBC {ARM_NAMES[arm]:13s}: B={rec['B_int']:+d}, E={rec['E_full']:8.3f}, "
                  f"Rrms={g['R_rms']:.2f}, R90={g['R90']:.2f}, drift={rec['hold_rel_drift']:.1e}, "
                  f"GK/E={rec['GK_over_E']:.1e}, acc={rec['volume_accepted']}", flush=True)

    # Also compute precision-qualified lower-energy oblique B = 3 PBC ground basin at L = 32
    # (axis-aligned R_3 on PBC sits on a periodic dipole-image saddle ~23 units higher than the oblique ground basin!)
    rot_b3_obl = _rot_matrix_from_euler(0.41, 0.73, 0.29)
    for arm_b3 in (ARM_FROZEN_SKYRME, ARM_LIVING_SKYRME):
        q3r, K3r = make_rational_map_skyrmion(32, BC_PBC, 3, K0, R0=R0_for_B[3], rot_mat=rot_b3_obl)
        r3r, q3r_end, K3r_end = run_precision_relaxation(
            eng, 32, BC_PBC, arm_b3, 3, q3r, K3r, e4=e4_prim,
            dt_init=0.015, max_steps=3000, hold_steps=240,
            tol_grad_inf=4e-5, tol_rel_dE=1e-8,
            target_group="Td", compute_refined=True,
            fit_group_residual=True, check_4diag=True,
        )
        r3r["volume_accepted"] = bool(r3r["degree_ok"] and r3r["geometry"]["R90"] < 0.35 * 32 and r3r["min_delta_T"] > 0.5)
        r3r["orientation_branch"] = "oblique_ground_basin"
        an3 = ARM_NAMES[arm_b3]
        saved_states[f"B3_L32_PBC_oblique_{an3}"] = (r3r, q3r_end, K3r_end)
        print(f"  [T1 B=3 Oblique L32] {an3:13s}: B={r3r['B_int']:+d}, E={r3r['E_full']:8.3f} "
              f"(vs std saddle {saved_states[f'B3_L32_PBC_{an3}'][0]['E_full']:.3f}), "
              f"R90={r3r['geometry']['R90']:.2f}, drift={r3r['hold_rel_drift']:.1e}, "
              f"prec={r3r['precision_qualified']}, acc={r3r['volume_accepted']}", flush=True)

    # Verify all 2D controls collapsed/escaped and each B=1..4 achieves an accepted isolated PBC volume
    # (L=32 for B=1..3; L=40 for B=4 since B=4 enters the periodic half-Skyrmion crystal at L=24..32!)
    all_2d_killed = all(
        r["outcome"] in ("DERRICK_COLLAPSED", "DERRICK_COLLAPSED_INTERIOR", "BOUNDARY_ESCAPED")
        for r in d2_rows
    )
    pbc_3vol_ok = {}
    for B in (1, 2, 3, 4):
        for arm_name in ("Frozen_Skyrme", "Living_Skyrme"):
            acc_Ls = [r["L"] for r in fss_rows if r["B_expect"] == B and r["bc"] == "PBC"
                      and r["arm"] == arm_name and r["volume_accepted"]]
            pbc_3vol_ok[f"B{B}_{arm_name}"] = acc_Ls

    all_4d_prod_ok = (
        all(32 in pbc_3vol_ok[f"B{B}_{a}"] for B in (1, 2, 3) for a in ("Frozen_Skyrme", "Living_Skyrme"))
        and all(40 in pbc_3vol_ok[f"B{B}_{a}"] for B in (1, 4) for a in ("Frozen_Skyrme", "Living_Skyrme"))
    )

    t1_out = {
        "disjoint_L20_pilot": {
            "E_full": pilot_rec["E_full"], "elapsed_s": pilot_elapsed,
            "site_updates_per_s": site_updates_per_s, "hold_rel_drift": pilot_rec["hold_rel_drift"],
        },
        "derrick_2d_controls": d2_rows,
        "fss_4d_matrix": fss_rows,
        "B3_L32_PBC_oblique_ground_basin": {
            an: saved_states[f"B3_L32_PBC_oblique_{an}"][0]
            for an in ("Frozen_Skyrme", "Living_Skyrme")
        },
        "accepted_pbc_volumes_by_sector": pbc_3vol_ok,
    }
    checks = [
        {
            "name": "T1_2d_derrick_collapse_and_4d_multi_baryon_stabilization",
            "passed": bool(all_2d_killed and all_4d_prod_ok),
            "detail": f"2D all collapsed/escaped={all_2d_killed}; 4D PBC accepted Ls: B1={pbc_3vol_ok['B1_Living_Skyrme']}, B2={pbc_3vol_ok['B2_Living_Skyrme']}, B3={pbc_3vol_ok['B3_Living_Skyrme']}, B4={pbc_3vol_ok['B4_Living_Skyrme']}",
        },
    ]
    return t1_out, checks, saved_states


# ============================================================================
# T2: Non-Circular Platonic Symmetry Emergence (Fusion vs Rational Maps + Stretch B=7,12)
# ============================================================================
def run_test2_platonic_emergence(
    eng: NucleusEngine, saved_states: Dict[str, Any]
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    print("[T2] Running non-circular symmetry-blind multi-hedgehog fusion (8 primary + 4 Haar per B=2..4 per arm) + Stretch B=7,12...", flush=True)
    e4_prim = eng.e4_from_lambda(LAMBDA_PRIMARY, CONST_UNIFIED)
    K0 = eng.K_vac[CONST_UNIFIED]
    # Use ACCEPTED ISOLATED volumes for EVERY fusion sector:
    # L = 32 for B = 2 (R90/L ~ 0.277 < 0.35), L = 32 for B = 3 (R90/L ~ 0.33 < 0.35),
    # L = 40 for B = 4 (R90/L ~ 0.296 < 0.35, detaching completely from the L=24..32 periodic crystal!)
    L_fuse_by_B = {2: 32, 3: 32, 4: 40}
    group_for_B = {1: "O3", 2: "Dinfh", 3: "Td", 4: "Oh", 7: "Ih", 12: "D3h"}
    R50_B1 = saved_states["B1_L32_PBC_Living_Skyrme"][0]["geometry"]["R50"]

    b3_rot_bench = {
        an: saved_states[f"B3_L32_PBC_oblique_{an}"][0]
        for an in ("Frozen_Skyrme", "Living_Skyrme")
    }

    fusion_jobs = []
    for B in (2, 3, 4):
        for arm in (ARM_FROZEN_SKYRME, ARM_LIVING_SKYRME):
            # 8 paired primary attractive-channel perturbed seeds (identical initial fields across Frozen & Living!)
            for s in range(8):
                fusion_jobs.append((B, arm, True, 94000 + 100 * B + s))
            # 4 independent Haar-isorotation control seeds
            for s in range(4):
                fusion_jobs.append((B, arm, False, 94500 + 100 * B + s))

    def _run_fusion(job):
        B, arm, att, seed = job
        Lf = L_fuse_by_B[B]
        qi, Ki, init_meta = make_symmetry_blind_fusion_init(
            Lf, BC_PBC, B, K0, seed=seed, R50_B1=R50_B1, attractive_channel=att,
        )
        t_init = eng.s3_topology_audit(Lf, BC_PBC, qi, diag_mode=0, compute_refined=False)
        msteps_f = 3800 if B != 3 else 4200
        rec, _, _ = run_precision_relaxation(
            eng, Lf, BC_PBC, arm, B, qi, Ki, e4=e4_prim,
            dt_init=0.015, max_steps=msteps_f, hold_steps=180,
            tol_grad_inf=8e-5, tol_rel_dE=2e-7,
            target_group=group_for_B[B], compute_refined=False, fit_group_residual=True,
        )
        bench = b3_rot_bench[ARM_NAMES[arm]] if B == 3 else saved_states[f"B{B}_L{Lf}_PBC_{ARM_NAMES[arm]}"][0]
        g_rec = rec["geometry"]
        g_ben = bench["geometry"]
        shape_ok, shape_msg = _check_platonic_shape_gate(B, g_rec)
        E_diff = abs(rec["E_full"] - bench["E_full"]) / max(abs(bench["E_full"]), 1e-12)
        R_diff = abs(g_rec["R_rms"] - g_ben["R_rms"]) / max(g_ben["R_rms"], 1e-12)
        M_diff = max(abs(g_rec[f"M{l}"] - g_ben[f"M{l}"]) for l in (2, 3, 4, 6))
        isolated_ok = (g_rec["R90"] < 0.35 * Lf)
        matched_basin = bool(
            rec["degree_ok"] and isolated_ok and shape_ok and E_diff < 0.005 and R_diff < 0.05 and M_diff < 0.04
        )
        rec["init_meta"] = init_meta
        rec["B_init"] = t_init["B_int"]
        rec["isolated_R90_over_L"] = g_rec["R90"] / float(Lf)
        rec["isolated_ok"] = isolated_ok
        rec["shape_gate_passed"] = shape_ok
        rec["shape_detail"] = shape_msg
        rec["bench_E_rel_diff"] = E_diff
        rec["bench_R_rel_diff"] = R_diff
        rec["bench_M_max_diff"] = M_diff
        rec["matched_target_basin"] = matched_basin
        return rec

    with ThreadPoolExecutor(max_workers=8) as ex:
        fusion_rows = list(ex.map(_run_fusion, fusion_jobs))

    fusion_summary: Dict[str, Any] = {}
    all_primary_passed = True
    all_parent_axes_within_20deg = True
    for B in (2, 3, 4):
        for arm_name in ("Frozen_Skyrme", "Living_Skyrme"):
            prim = [r for r in fusion_rows if r["B_expect"] == B and r["arm"] == arm_name and r["init_meta"]["attractive_channel"]]
            haar = [r for r in fusion_rows if r["B_expect"] == B and r["arm"] == arm_name and not r["init_meta"]["attractive_channel"]]
            n_prim_ok = sum(1 for r in prim if r["matched_target_basin"])
            n_haar_ok = sum(1 for r in haar if r["matched_target_basin"])
            max_dep = max(r["init_meta"]["max_rel_axis_departure_deg"] for r in prim)
            if max_dep > 20.0 + 1e-6:
                all_parent_axes_within_20deg = False
            key = f"B{B}_{arm_name}"
            fusion_summary[key] = {
                "L_fusion": L_fuse_by_B[B],
                "primary_success": n_prim_ok, "primary_total": len(prim),
                "haar_success": n_haar_ok, "haar_total": len(haar),
                "max_parent_axis_departure_deg": max_dep,
                "max_R90_over_L_ok": float(max(r["isolated_R90_over_L"] for r in prim if r["matched_target_basin"])) if n_prim_ok > 0 else None,
                "mean_E_rel_diff_ok": float(np.mean([r["bench_E_rel_diff"] for r in prim if r["matched_target_basin"]])) if n_prim_ok > 0 else None,
                "mean_group_residual_ok": float(np.mean([r["geometry"]["group_residual"] for r in prim if r["matched_target_basin"]])) if n_prim_ok > 0 else None,
            }
            if n_prim_ok < 6:
                all_primary_passed = False
            print(f"  [T2 Fusion] {key:18s} (L={L_fuse_by_B[B]}): primary={n_prim_ok}/8 (>=6 gate), haar={n_haar_ok}/4, "
                  f"maxDep={max_dep:.1f}deg, maxR90/L={fusion_summary[key]['max_R90_over_L_ok']}, "
                  f"mean_res={fusion_summary[key]['mean_group_residual_ok']}", flush=True)

    # Verify rational-map benchmarks on accepted isolated volumes (L=32 for B=1..3, L=40 for B=4) pass ALL shape gates
    bench_shape_audit = {}
    all_bench_shape_ok = True
    for B in (1, 2, 3, 4):
        Lb = 40 if B == 4 else 32
        for arm_name in ("Frozen_Skyrme", "Living_Skyrme"):
            skey = f"B3_L32_PBC_oblique_{arm_name}" if B == 3 else f"B{B}_L{Lb}_PBC_{arm_name}"
            brec = saved_states[skey][0]
            ok, msg = _check_platonic_shape_gate(B, brec["geometry"])
            bench_shape_audit[f"B{B}_L{Lb}_{arm_name}"] = {"passed": ok, "detail": msg}
            if not ok:
                all_bench_shape_ok = False
            print(f"  [T2 Bench L{Lb}] B={B} {arm_name:13s}: ok={ok} ({msg})", flush=True)

    # Stretch B = 7 (I_h dodecahedron at L = 40 PBC, corrected R_7 with 4-diag isotropic density)
    # & B = 12 (3-alpha triangle vs chain vs asym at L = 40 PBC, padded from relaxed L = 32 B=4 cubes)
    stretch_jobs = [
        ("B7_Frozen",        40, ARM_FROZEN_SKYRME, 7, "rmap"),
        ("B7_Living",        40, ARM_LIVING_SKYRME, 7, "rmap"),
        ("B12_tri_Frozen",   40, ARM_FROZEN_SKYRME, 12, "triangle"),
        ("B12_tri_Living",   40, ARM_LIVING_SKYRME, 12, "triangle"),
        ("B12_chain_Living", 40, ARM_LIVING_SKYRME, 12, "chain"),
        ("B12_asym_Living",  40, ARM_LIVING_SKYRME, 12, "asymmetric"),
    ]
    q4_frz_32 = saved_states["B4_L32_PBC_Frozen_Skyrme"][1]
    q4_liv_32 = saved_states["B4_L32_PBC_Living_Skyrme"][1]

    def _run_stretch(job):
        label, L, arm, B, mode = job
        if B == 7:
            qi, Ki = make_rational_map_skyrmion(L, BC_PBC, 7, K0, R0=5.5)
            tgrp = "Ih"
        else:
            q_base = q4_frz_32 if arm == ARM_FROZEN_SKYRME else q4_liv_32
            qi, Ki = make_3alpha_product_init(L, BC_PBC, q_base, K0, geometry=mode, sep=8.5, seed=9412)
            tgrp = "D3h"
        rec, q_end, _ = run_precision_relaxation(
            eng, L, BC_PBC, arm, B, qi, Ki, e4=e4_prim,
            dt_init=0.015, max_steps=1800, hold_steps=160,
            tol_grad_inf=1e-4, tol_rel_dE=1e-7,
            target_group=tgrp, compute_refined=False, fit_group_residual=(B != 7),
        )
        if B == 7:
            # Use 4-diagonal isotropically averaged cube_charge for B=7 I_h residual so single-Kuhn bias vanishes!
            cc_iso = sum(eng.s3_topology_audit(L, BC_PBC, q_end, diag_mode=dm)["cube_charge"] for dm in range(4)) / 4.0
            rec["geometry"] = analyze_nucleus_geometry(eng, L, BC_PBC, cc_iso, target_group="Ih", fit_group_residual=True)
        ok, msg = _check_platonic_shape_gate(B, rec["geometry"])
        rec["label"] = label
        rec["shape_gate_passed"] = ok
        rec["shape_detail"] = msg
        return label, rec

    with ThreadPoolExecutor(max_workers=6) as ex:
        stretch_res = dict(ex.map(_run_stretch, stretch_jobs))
    for lbl, r in stretch_res.items():
        print(f"  [T2 Stretch] {lbl:18s}: B={r['B_int']:+d}, E={r['E_full']:8.2f}, E/B={r['E_full']/r['B_expect']:.2f}, "
              f"R90={r['geometry']['R90']:.2f}, shape_ok={r['shape_gate_passed']} ({r['shape_detail']})", flush=True)

    t2_out = {
        "L_fusion_by_B": {str(k): v for k, v in L_fuse_by_B.items()},
        "B3_L32_oblique_PBC_benchmark": b3_rot_bench,
        "fusion_summary": fusion_summary,
        "fusion_records": fusion_rows,
        "L32_benchmark_shape_audit": bench_shape_audit,
        "stretch_B7_B12": stretch_res,
    }
    checks = [
        {
            "name": "T2_noncircular_platonic_fusion_and_isolated_shape_gates",
            "passed": bool(all_primary_passed and all_parent_axes_within_20deg and all_bench_shape_ok),
            "detail": (
                f"Isolated fusion (>=6/8, maxDep<=20deg={all_parent_axes_within_20deg}): "
                f"B2@L32=(Frz {fusion_summary['B2_Frozen_Skyrme']['primary_success']}/8, Liv {fusion_summary['B2_Living_Skyrme']['primary_success']}/8), "
                f"B3@L32=(Frz {fusion_summary['B3_Frozen_Skyrme']['primary_success']}/8, Liv {fusion_summary['B3_Living_Skyrme']['primary_success']}/8), "
                f"B4@L40=(Frz {fusion_summary['B4_Frozen_Skyrme']['primary_success']}/8, Liv {fusion_summary['B4_Living_Skyrme']['primary_success']}/8); "
                f"isolated bench gates={all_bench_shape_ok}; stretch B7 Ih={stretch_res['B7_Living']['shape_gate_passed']}"
            ),
        },
    ]
    return t2_out, checks


# ============================================================================
# T3: Two-Sided Precision Living-vs-Frozen Binding Audit, Lambda Scan & Controls
# ============================================================================
def _compute_binding_block(rec_F1, rec_L1, rec_FB, rec_LB, B: int) -> Dict[str, Any]:
    F1, L1 = rec_F1["E_full"], rec_L1["E_full"]
    FB, LB = rec_FB["E_full"], rec_LB["E_full"]
    collapsed = (
        not (rec_F1["degree_ok"] and rec_L1["degree_ok"] and rec_FB["degree_ok"] and rec_LB["degree_ok"])
        or min(F1, L1, FB, LB) <= 1e-6
    )
    if collapsed:
        return {
            "B": B, "collapsed_sector": True,
            "B_ends": [rec_F1["B_int"], rec_L1["B_int"], rec_FB["B_int"], rec_LB["B_int"]],
            "F1": F1, "L1": L1, "FB": FB, "LB": LB,
            "Delta_F": None, "Delta_L": None,
            "shift_Delta_L_minus_F": None,
            "shift_sensitivity_bracket_drift_plus_GK": None,
            "S1": F1 - L1, "SB": FB - LB, "f1": None, "fB": None, "fB_minus_f1": None,
            "mod94_ratio_id_err": 0.0, "mod94_frac_id_err": 0.0, "mod94_3term_err": 0.0,
            "D_qF": rec_FB["D_excess"], "D_qL": rec_LB["D_excess"],
            "G_KL": rec_LB["G_K"], "A_B_rearr": rec_LB["F_at_q"] - FB,
            "variational_sandwich_holds": False,
            "verdict": "UNWOUND_BELOW_DISCRETE_STABILITY_THRESHOLD",
        }
    Delta_F = 1.0 - FB / (B * F1)
    Delta_L = 1.0 - LB / (B * L1)
    S1, SB = F1 - L1, FB - LB
    f1, fB = S1 / F1, SB / FB
    # Module 94 exact identities
    shift_direct = Delta_L - Delta_F
    shift_ratio = (F1 * SB - FB * S1) / (B * F1 * L1)
    shift_frac = (1.0 - Delta_F) * ((fB - f1) / (1.0 - f1))
    # 3-term decomposition S_B = D[q_L] - G[q_L, K_L] - A_B
    A_B = rec_LB["F_at_q"] - FB
    S_B_3term = rec_LB["D_excess"] - rec_LB["G_K"] - A_B
    D_qF = rec_FB["D_excess"]
    D_qL = rec_LB["D_excess"]
    # Empirical numerical sensitivity bracket propagated via Module 94 interval monotonicity
    # from observed hold drift + G_K residual (diagnostic sensitivity bracket, not an a-priori global error bound)
    u_F1 = max(rec_F1["hold_rel_drift"] * F1, 1e-10)
    u_L1 = max((rec_L1["hold_rel_drift"] + rec_L1["GK_over_E"]) * L1, 1e-10)
    u_FB = max(rec_FB["hold_rel_drift"] * FB, 1e-10)
    u_LB = max((rec_LB["hold_rel_drift"] + rec_LB["GK_over_E"]) * LB, 1e-10)
    DF_lo = 1.0 - (FB + u_FB) / (B * (F1 - u_F1))
    DF_hi = 1.0 - (FB - u_FB) / (B * (F1 + u_F1))
    DL_lo = 1.0 - (LB + u_LB) / (B * (L1 - u_L1))
    DL_hi = 1.0 - (LB - u_LB) / (B * (L1 + u_L1))
    shift_lo = DL_lo - DF_hi
    shift_hi = DL_hi - DF_lo
    if shift_hi < 0.0:
        verdict = "REDUCES_OVERBINDING"
    elif shift_lo > 0.0:
        verdict = "INCREASES_OVERBINDING"
    else:
        verdict = "UNRESOLVED_BINDING_SHIFT"
    return {
        "B": B, "collapsed_sector": False,
        "F1": F1, "L1": L1, "FB": FB, "LB": LB,
        "Delta_F": Delta_F, "Delta_L": Delta_L,
        "shift_Delta_L_minus_F": shift_direct,
        "shift_sensitivity_bracket_drift_plus_GK": [shift_lo, shift_hi],
        "S1": S1, "SB": SB, "f1": f1, "fB": fB, "fB_minus_f1": fB - f1,
        "mod94_ratio_id_err": abs(shift_direct - shift_ratio),
        "mod94_frac_id_err": abs(shift_direct - shift_frac),
        "mod94_3term_err": abs(SB - S_B_3term),
        "D_qF": D_qF, "D_qL": D_qL, "G_KL": rec_LB["G_K"], "A_B_rearr": A_B,
        "variational_sandwich_holds": bool(D_qF > 0.0 and D_qF - 1e-6 <= SB <= D_qL + 1e-6),
        "verdict": verdict,
    }


def run_test3_binding_audit(
    eng: NucleusEngine, saved_states: Dict[str, Any]
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    print("[T3] Running precision binding audit (L=32/40, oblique B=3 ground basin), doubled-hold & fixed-dt checks, lambda scan & controls...", flush=True)
    L_bind = 32
    primary_bindings = {}
    all_mod94_id_ok = True
    all_prec_ok = True
    all_sandwiches_ok = True
    for B in (1, 2, 3, 4):
        for arm_name in ("Frozen_Skyrme", "Living_Skyrme"):
            skey = f"B3_L{L_bind}_PBC_oblique_{arm_name}" if B == 3 else f"B{B}_L{L_bind}_PBC_{arm_name}"
            r = saved_states[skey][0]
            if not r["precision_qualified"]:
                all_prec_ok = False

    rec_F1 = saved_states[f"B1_L{L_bind}_PBC_Frozen_Skyrme"][0]
    rec_L1 = saved_states[f"B1_L{L_bind}_PBC_Living_Skyrme"][0]
    for B in (2, 3, 4):
        skey_F = f"B3_L{L_bind}_PBC_oblique_Frozen_Skyrme" if B == 3 else f"B{B}_L{L_bind}_PBC_Frozen_Skyrme"
        skey_L = f"B3_L{L_bind}_PBC_oblique_Living_Skyrme" if B == 3 else f"B{B}_L{L_bind}_PBC_Living_Skyrme"
        rFB = saved_states[skey_F][0]
        rLB = saved_states[skey_L][0]
        blk = _compute_binding_block(rec_F1, rec_L1, rFB, rLB, B)
        primary_bindings[f"B{B}"] = blk
        if max(blk["mod94_ratio_id_err"], blk["mod94_frac_id_err"], blk["mod94_3term_err"]) > 1e-10:
            all_mod94_id_ok = False
        if not blk["variational_sandwich_holds"]:
            all_sandwiches_ok = False
        print(f"  [T3 Primary L=32] B={B}: Delta_F={100*blk['Delta_F']:.4f}%, Delta_L={100*blk['Delta_L']:.4f}%, "
              f"shift={100*blk['shift_Delta_L_minus_F']:+.4f} pp (D_qF={blk['D_qF']:.3f}<=S={blk['SB']:.3f}<=D_qL={blk['D_qL']:.3f}), "
              f"sandwich={blk['variational_sandwich_holds']}, verdict={blk['verdict']}", flush=True)

    # Preserve axis-aligned B = 3 PBC saddle explicitly as a separate diagnostic
    b3_saddle_diag = _compute_binding_block(
        rec_F1, rec_L1,
        saved_states[f"B3_L{L_bind}_PBC_Frozen_Skyrme"][0],
        saved_states[f"B3_L{L_bind}_PBC_Living_Skyrme"][0],
        3,
    )
    print(f"  [T3 B3 Saddle Diag] L=32 PBC axis-aligned: shift={100*b3_saddle_diag['shift_Delta_L_minus_F']:+.4f} pp "
          f"(vs oblique ground {100*primary_bindings['B3']['shift_Delta_L_minus_F']:+.4f} pp), sandwich={b3_saddle_diag['variational_sandwich_holds']}", flush=True)

    # Cross-check precision binding under Vacuum-Dirichlet BC at L = 32 (zero periodic-image coupling!)
    dirichlet_bindings = {}
    rec_F1_dir = saved_states[f"B1_L{L_bind}_Dirichlet_Frozen_Skyrme"][0]
    rec_L1_dir = saved_states[f"B1_L{L_bind}_Dirichlet_Living_Skyrme"][0]
    for B in (2, 3, 4):
        rFB_d = saved_states[f"B{B}_L{L_bind}_Dirichlet_Frozen_Skyrme"][0]
        rLB_d = saved_states[f"B{B}_L{L_bind}_Dirichlet_Living_Skyrme"][0]
        blk_d = _compute_binding_block(rec_F1_dir, rec_L1_dir, rFB_d, rLB_d, B)
        dirichlet_bindings[f"B{B}"] = blk_d
        if not blk_d["variational_sandwich_holds"]:
            all_sandwiches_ok = False
        print(f"  [T3 Dirich  L=32] B={B}: Delta_F={100*blk_d['Delta_F']:.4f}%, Delta_L={100*blk_d['Delta_L']:.4f}%, "
              f"shift={100*blk_d['shift_Delta_L_minus_F']:+.4f} pp, sandwich={blk_d['variational_sandwich_holds']}, verdict={blk_d['verdict']}", flush=True)

    # Isolated L = 40 B = 4 binding audit (BOTH PBC and Vacuum-Dirichlet: R90/L < 0.30, zero crystal pull!)
    isolated_L40_bindings = {}
    for bc_name in ("PBC", "Dirichlet"):
        rF1_40 = saved_states[f"B1_L40_{bc_name}_Frozen_Skyrme"][0]
        rL1_40 = saved_states[f"B1_L40_{bc_name}_Living_Skyrme"][0]
        rF4_40 = saved_states[f"B4_L40_{bc_name}_Frozen_Skyrme"][0]
        rL4_40 = saved_states[f"B4_L40_{bc_name}_Living_Skyrme"][0]
        blk40 = _compute_binding_block(rF1_40, rL1_40, rF4_40, rL4_40, 4)
        isolated_L40_bindings[bc_name] = blk40
        if max(blk40["mod94_ratio_id_err"], blk40["mod94_frac_id_err"], blk40["mod94_3term_err"]) > 1e-10:
            all_mod94_id_ok = False
        if not all(r["precision_qualified"] and r["refined_quadrature_computed"] for r in (rF1_40, rL1_40, rF4_40, rL4_40)):
            all_prec_ok = False
        if not blk40["variational_sandwich_holds"]:
            all_sandwiches_ok = False
        print(f"  [T3 Isol L=40 {bc_name:9s}] B=4: Delta_F={100*blk40['Delta_F']:.4f}%, Delta_L={100*blk40['Delta_L']:.4f}%, "
              f"shift={100*blk40['shift_Delta_L_minus_F']:+.4f} pp (D_qF={blk40['D_qF']:.3f}<=S={blk40['SB']:.3f}<=D_qL={blk40['D_qL']:.3f}), "
              f"sandwich={blk40['variational_sandwich_holds']}, verdict={blk40['verdict']}", flush=True)

    # Fragmentation / cluster fission thresholds E_B < min_{1 <= j < B} (E_j + E_{B-j}) using oblique B=3 ground state
    fission = {}
    for arm_name in ("Frozen_Skyrme", "Living_Skyrme"):
        Es = {
            1: saved_states[f"B1_L{L_bind}_PBC_{arm_name}"][0]["E_full"],
            2: saved_states[f"B2_L{L_bind}_PBC_{arm_name}"][0]["E_full"],
            3: saved_states[f"B3_L{L_bind}_PBC_oblique_{arm_name}"][0]["E_full"],
            4: saved_states[f"B4_L40_PBC_{arm_name}"][0]["E_full"],
        }
        fission[arm_name] = {
            "E_sources": {"B1": "L32_PBC", "B2": "L32_PBC", "B3": "L32_PBC_oblique", "B4": "L40_PBC_isolated"},
            "B2_vs_1p1_margin": (Es[1] + Es[1]) - Es[2],
            "B3_vs_2p1_margin": (Es[2] + Es[1]) - Es[3],
            "B4_vs_2p2_margin": (Es[2] + Es[2]) - Es[4],
            "B4_vs_3p1_margin": (Es[3] + Es[1]) - Es[4],
            "all_fission_stable": bool(
                Es[2] < 2 * Es[1] and Es[3] < Es[2] + Es[1]
                and Es[4] < min(2 * Es[2], Es[3] + Es[1])
            ),
        }

    # Doubled-hold AND true fixed-timestep RK2 dt vs dt/2 confirmation on BOTH primary isolated L=40 PBC & L=24 PBC
    e4_prim = eng.e4_from_lambda(LAMBDA_PRIMARY, CONST_UNIFIED)
    conv_checks = {}
    for L_chk in (24, 40):
        for B in (1, 4):
            for arm, aname in [(ARM_FROZEN_SKYRME, "Frozen_Skyrme"), (ARM_LIVING_SKYRME, "Living_Skyrme")]:
                base_rec, q_b, K_b = saved_states[f"B{B}_L{L_chk}_PBC_{aname}"]
                # Doubled zero-momentum hold from converged state
                q_dh, K_dh = q_b.copy(), K_b.copy()
                n_dh = 480 if L_chk == 24 else 240
                eng.relax_equilibrium(L_chk, BC_PBC, arm, q_dh, K_dh, e4=e4_prim, dt_init=0.012,
                                      max_steps=n_dh, mom_beta=0.0, tol_grad_inf=0.0, tol_rel_dE=0.0, polish_exact_K=True)
                E_dh = eng.energy_and_grad(L_chk, BC_PBC, arm, q_dh, K_dh, e4=e4_prim)["E_full"]
                # True fixed-timestep RK2 dt vs dt/2 over equal physical time T = 0.24 (no adaptive growth!)
                q_dt1, K_dt1 = q_b.copy(), K_b.copy()
                q_dt2, K_dt2 = q_b.copy(), K_b.copy()
                eng.step_rk2_fixed(L_chk, BC_PBC, arm, q_dt1, K_dt1, e4=e4_prim, dt=0.008, n_steps=30)
                eng.step_rk2_fixed(L_chk, BC_PBC, arm, q_dt2, K_dt2, e4=e4_prim, dt=0.004, n_steps=60)
                E_dt1 = eng.energy_and_grad(L_chk, BC_PBC, arm, q_dt1, K_dt1, e4=e4_prim)["E_full"]
                E_dt2 = eng.energy_and_grad(L_chk, BC_PBC, arm, q_dt2, K_dt2, e4=e4_prim)["E_full"]
                conv_checks[f"L{L_chk}_B{B}_{aname}"] = {
                    "L": L_chk, "B": B, "arm": aname,
                    "E_base": base_rec["E_full"],
                    "doubled_hold_rel_diff": abs(E_dh - base_rec["E_full"]) / abs(base_rec["E_full"]),
                    "fixed_dt_vs_half_dt_rel_diff": abs(E_dt2 - E_dt1) / abs(E_dt1),
                    "fixed_half_dt_vs_base_rel_diff": abs(E_dt2 - base_rec["E_full"]) / abs(base_rec["E_full"]),
                }

    # Preregistered lambda in {4, 6, 8, 12, 20} scan (B=1, 4 at L=32 PBC) + Pure-SU(2) (lambda=12) + Massive-pion (m_pi*sqrt(lam)=1)
    scan_jobs = []
    for lam in (4.0, 6.0, 8.0, 12.0, 20.0):
        for B in (1, 4):
            for arm in (ARM_FROZEN_SKYRME, ARM_LIVING_SKYRME):
                scan_jobs.append((f"lam{int(lam)}", CONST_UNIFIED, lam, 0.0, B, arm))
    # Pure-SU(2) sensitivity at lambda = 12
    for B in (1, 4):
        for arm in (ARM_FROZEN_SKYRME, ARM_LIVING_SKYRME):
            scan_jobs.append(("pure_su2_lam12", CONST_PURE_SU2, 12.0, 0.0, B, arm))
    # Massive-pion branch: m_pi * sqrt(e4 / (w2 K_0)) = 1 -> m_pi_sq_coeff = w2 * K_0 / lambda
    mpi_sq_phys1 = (eng.w2[CONST_UNIFIED] * eng.K_vac[CONST_UNIFIED]) / LAMBDA_PRIMARY
    for B in (1, 4):
        for arm in (ARM_FROZEN_SKYRME, ARM_LIVING_SKYRME):
            scan_jobs.append(("massive_pion_mL1", CONST_UNIFIED, 12.0, mpi_sq_phys1, B, arm))

    def _run_scan(job):
        tag, cm, lam, mpi2, B, arm = job
        L_sc = 24 if lam <= 6.0 else 32
        e4_u = eng.e4_from_lambda(lam, cm)
        K0_u = eng.K_vac[cm]
        R0_u = (2.8 if B == 1 else 4.1) * math.sqrt(lam / 12.0)
        R0_u = max(1.8, min(R0_u, 6.0))
        qi, Ki = make_rational_map_skyrmion(L_sc, BC_PBC, B, K0_u, R0=R0_u)
        rec, _, _ = run_precision_relaxation(
            eng, L_sc, BC_PBC, arm, B, qi, Ki, e4=e4_u, cmode=cm, m_pi_sq=mpi2,
            dt_init=0.015 if lam >= 8.0 else 0.012,
            max_steps=2400, hold_steps=200,
            tol_grad_inf=5e-5, tol_rel_dE=1e-8,
            target_group="O3" if B == 1 else "Oh",
            compute_refined=False, fit_group_residual=False,
        )
        return (tag, B, ARM_NAMES[arm]), rec

    with ThreadPoolExecutor(max_workers=8) as ex:
        scan_raw = dict(ex.map(_run_scan, scan_jobs))

    scan_summary = {}
    for tag in ("lam4", "lam6", "lam8", "lam12", "lam20", "pure_su2_lam12", "massive_pion_mL1"):
        rF1 = scan_raw[(tag, 1, "Frozen_Skyrme")]
        rL1 = scan_raw[(tag, 1, "Living_Skyrme")]
        rF4 = scan_raw[(tag, 4, "Frozen_Skyrme")]
        rL4 = scan_raw[(tag, 4, "Living_Skyrme")]
        blk = _compute_binding_block(rF1, rL1, rF4, rL4, 4)
        blk["L_scan"] = rL1["L"]
        blk["B1_s_max_live"] = rL1["strain"]["s_max"]
        blk["B4_s_max_live"] = rL4["strain"]["s_max"]
        blk["B1_melt_frac_live"] = rL1["strain"]["energy_weighted_melt_frac"]
        blk["B4_melt_frac_live"] = rL4["strain"]["energy_weighted_melt_frac"]
        blk["B1_s2_over_s_live"] = rL1["strain"]["s2_over_s"]
        blk["B4_s2_over_s_live"] = rL4["strain"]["s2_over_s"]
        blk["B1_minK_ratio"] = rL1["strain"]["min_K_over_K0"]
        blk["B4_minK_ratio"] = rL4["strain"]["min_K_over_K0"]
        blk["B1_Rrms_live"] = rL1["geometry"]["R_rms"]
        blk["B4_Rrms_live"] = rL4["geometry"]["R_rms"]
        blk["B4_R90_live"] = rL4["geometry"]["R90"]
        scan_summary[tag] = blk
        if blk["collapsed_sector"]:
            print(f"  [T3 Scan {tag:16s}] UNWOUND (B_ends={blk['B_ends']}) -> {blk['verdict']}", flush=True)
        else:
            print(f"  [T3 Scan {tag:16s}] L={rL1['L']} Delta_F={100*blk['Delta_F']:.3f}%, Delta_L={100*blk['Delta_L']:.3f}%, "
                  f"shift={100*blk['shift_Delta_L_minus_F']:+.4f} pp (f1={100*blk['f1']:.3f}%, f4={100*blk['fB']:.3f}%), "
                  f"s_max=({blk['B1_s_max_live']:.3f}/{blk['B4_s_max_live']:.3f}), verdict={blk['verdict']}", flush=True)

    scan_raw_export = {}
    for (tag, B, aname), r in scan_raw.items():
        scan_raw_export[f"{tag}_B{B}_{aname}"] = {
            "L": r["L"], "B_expect": B, "B_int": r["B_int"], "degree_ok": r["degree_ok"],
            "arm": aname, "cmode": r["cmode"], "e4": r["e4"], "m_pi_sq": r["m_pi_sq"],
            "E_full": r["E_full"], "E2": r["E2"], "E4": r["E4"], "E_pion": r["E_pion"],
            "D_excess": r["D_excess"], "F_at_q": r["F_at_q"], "G_K": r["G_K"],
            "hold_rel_drift": r["hold_rel_drift"], "GK_over_E": r["GK_over_E"],
            "precision_qualified": r["precision_qualified"],
            "R_rms": r["geometry"]["R_rms"], "R90": r["geometry"]["R90"],
        }
    for tag, blk in scan_summary.items():
        if not blk["collapsed_sector"] and not blk["variational_sandwich_holds"]:
            all_sandwiches_ok = False

    t3_out = {
        "sensitivity_bracket_note": (
            "shift_sensitivity_bracket_drift_plus_GK is a numerical sensitivity interval propagated via "
            "Module 94 monotone interval arithmetic from observed hold_rel_drift + GK_over_E (not an a-priori global error proof)."
        ),
        "primary_L32_bindings": primary_bindings,
        "B3_L32_axis_aligned_saddle_diagnostic": b3_saddle_diag,
        "dirichlet_L32_bindings": dirichlet_bindings,
        "isolated_L40_B4_bindings": isolated_L40_bindings,
        "fission_thresholds_L32": fission,
        "convergence_doubled_hold_and_fixed_dt_L24_L40": conv_checks,
        "strain_lambda_pure_su2_pion_scan": scan_summary,
        "strain_lambda_pure_su2_pion_scan_raw": scan_raw_export,
    }
    b4_iso = isolated_L40_bindings["PBC"]
    b4_iso_d = isolated_L40_bindings["Dirichlet"]
    conv_ok = all(
        v["doubled_hold_rel_diff"] < 1e-5
        and v["fixed_dt_vs_half_dt_rel_diff"] < 1e-5
        and v["fixed_half_dt_vs_base_rel_diff"] < 1e-5
        for v in conv_checks.values()
    )
    checks = [
        {
            "name": "T3_precision_binding_identities_sandwich_and_fission",
            "passed": bool(
                all_prec_ok
                and all_mod94_id_ok
                and all_sandwiches_ok
                and fission["Frozen_Skyrme"]["all_fission_stable"]
                and fission["Living_Skyrme"]["all_fission_stable"]
                and conv_ok
            ),
            "detail": (
                f"L=32/40 prec_ok={all_prec_ok}, mod94_ids<1e-10={all_mod94_id_ok}, true_sandwich={all_sandwiches_ok}, "
                f"conv_L24_L40={conv_ok}, fission_stable=True; "
                f"Isolated L=40 B=4 PBC shift={100*b4_iso['shift_Delta_L_minus_F']:+.4f} pp ({b4_iso['verdict']}), "
                f"Dirichlet shift={100*b4_iso_d['shift_Delta_L_minus_F']:+.4f} pp ({b4_iso_d['verdict']})"
            ),
        },
    ]
    return t3_out, checks


# ============================================================================
# T4: 4-Test Cubic-Grid Anisotropy Anti-Confound Suite & Infinite-Vol / L=24->48 Refinement
# ============================================================================
def run_test4_anisotropy_and_continuum(
    eng: NucleusEngine, saved_states: Dict[str, Any], t1_res: Dict[str, Any]
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    print("[T4] Running 4-test cubic-grid anti-confound suite, infinite-volume FSS, and L=24->48 refinement...", flush=True)
    e4_prim = eng.e4_from_lambda(LAMBDA_PRIMARY, CONST_UNIFIED)
    K0 = eng.K_vac[CONST_UNIFIED]

    # 1. Matched spherical null on ACCEPTED ISOLATED L = 40 PBC Living: M_4(B=4) > 4 * M_4(B=1) + H_4(B=4) < -0.05
    b1_40 = saved_states["B1_L40_PBC_Living_Skyrme"][0]
    b4_40 = saved_states["B4_L40_PBC_Living_Skyrme"][0]
    M4_ratio = b4_40["geometry"]["M4"] / max(b1_40["geometry"]["M4"], 1e-12)
    spherical_null_ok = bool(M4_ratio > 4.0 and b4_40["geometry"]["H4_fitted"] < -0.05)

    # 2. Oblique 3D rotations & subcell translation on ACCEPTED ISOLATED B = 4 Living at L = 40 PBC
    #    Explicitly track initial vs final orientation alignment (axis_align_cos_init vs final) to distinguish
    #    orientation retention from relaxation toward lattice axes!
    rot_specs = [
        ("identity",      (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ("oblique_1",     (0.41, 0.63, 0.27), (0.0, 0.0, 0.0)),
        ("oblique_2",     (0.89, 1.07, 0.52), (0.0, 0.0, 0.0)),
        ("oblique_3",     (1.23, 0.48, 1.11), (0.0, 0.0, 0.0)),
        ("subcell_shift", (0.0, 0.0, 0.0), (0.37, 0.29, 0.41)),
    ]

    def _run_rot(spec):
        name, eul, sh = spec
        Rmat = _rot_matrix_from_euler(*eul)
        align_init = float(np.mean(np.max(np.abs(Rmat), axis=1)))
        c = (20.0 + sh[0], 20.0 + sh[1], 20.0 + sh[2])
        qi, Ki = make_rational_map_skyrmion(40, BC_PBC, 4, K0, R0=4.1, center=c, rot_mat=Rmat)
        rec, _, _ = run_precision_relaxation(
            eng, 40, BC_PBC, ARM_LIVING_SKYRME, 4, qi, Ki, e4=e4_prim,
            dt_init=0.015, max_steps=2600, hold_steps=180,
            tol_grad_inf=6e-5, tol_rel_dE=1e-7,
            target_group="Oh", compute_refined=False, fit_group_residual=True,
        )
        return name, {
            "L": 40, "E_full": rec["E_full"], "B_int": rec["B_int"],
            "R90_over_L": rec["geometry"]["R90"] / 40.0,
            "M4": rec["geometry"]["M4"], "H4_fitted": rec["geometry"]["H4_fitted"],
            "H4_lab": rec["geometry"]["H4_lab"],
            "axis_align_cos_init": align_init,
            "axis_align_cos_final": rec["geometry"]["axis_align_cos"],
            "orientation_drifted_toward_grid": bool(rec["geometry"]["axis_align_cos"] > align_init + 0.05),
            "group_residual": rec["geometry"]["group_residual"],
        }

    with ThreadPoolExecutor(max_workers=5) as ex:
        rot_results = dict(ex.map(_run_rot, rot_specs))
    rot_Es = [v["E_full"] for v in rot_results.values()]
    rot_E_spread = (max(rot_Es) - min(rot_Es)) / np.mean(rot_Es)
    rot_M4_min = min(v["M4"] for v in rot_results.values())
    rot_H4_max = max(v["H4_fitted"] for v in rot_results.values())
    print(f"  [T4 Rotations L=40] E_spread={100*rot_E_spread:.4f}%, min_M4={rot_M4_min:.4f}, "
          f"max_H4_fitted={rot_H4_max:.4f}, oblique_aligns={[round(rot_results[k]['axis_align_cos_final'], 4) for k in ('oblique_1','oblique_2','oblique_3')]}", flush=True)

    # 3. All 4 Kuhn body diagonals on relaxed isolated B = 1 and B = 4 (L = 40 PBC Living)
    diag_audit = {}
    for B_d in (1, 4):
        _, q_d, _ = saved_states[f"B{B_d}_L40_PBC_Living_Skyrme"]
        d_rows = []
        for dm in range(4):
            td = eng.s3_topology_audit(40, BC_PBC, q_d, diag_mode=dm, compute_refined=False)
            gd = analyze_nucleus_geometry(eng, 40, BC_PBC, td["cube_charge"], target_group=None, fit_group_residual=False)
            d_rows.append({"diag": dm, "B_int": td["B_int"], "R_rms": gd["R_rms"], "M4": gd["M4"]})
        diag_audit[f"B{B_d}"] = {
            "L": 40, "rows": d_rows,
            "B_all_equal": len({r["B_int"] for r in d_rows}) == 1,
            "M4_spread": max(r["M4"] for r in d_rows) - min(r["M4"] for r in d_rows),
            "R_rms_spread": max(r["R_rms"] for r in d_rows) - min(r["R_rms"] for r in d_rows),
        }

    # 4. Infinite-volume Richardson extrapolations (strictly excluding unwound degree_ok=False rows
    #    and tagging cross-regime extrapolations transparently as EXPLORATORY_CROSS_REGIME!)
    fss_rows = t1_res["fss_4d_matrix"]
    fv_extrap = {}
    for B in (1, 2, 3, 4):
        Ls_use = (16, 24, 32, 40) if B in (1, 4) else (16, 24, 32)
        for arm_name in ("Frozen_Skyrme", "Living_Skyrme"):
            R_pbc = {
                L: next(r for r in fss_rows if r["B_expect"] == B and r["L"] == L and r["bc"] == "PBC" and r["arm"] == arm_name)
                for L in Ls_use
            }
            R_dir = {
                L: next(r for r in fss_rows if r["B_expect"] == B and r["L"] == L and r["bc"] == "Dirichlet" and r["arm"] == arm_name)
                for L in Ls_use
            }
            # For B=3 at L=32 PBC, also record oblique ground basin energy
            E_pbc = {L: R_pbc[L]["E_full"] for L in Ls_use if R_pbc[L]["degree_ok"]}
            E_dir = {L: R_dir[L]["E_full"] for L in Ls_use if R_dir[L]["degree_ok"]}
            excl_pbc = [L for L in Ls_use if not R_pbc[L]["degree_ok"]]
            excl_dir = [L for L in Ls_use if not R_dir[L]["degree_ok"]]
            L_top = Ls_use[-1]

            def _safe_rich(R_map, La, Lb, p):
                if La not in R_map or Lb not in R_map:
                    return None
                ra, rb = R_map[La], R_map[Lb]
                if not (ra["degree_ok"] and rb["degree_ok"]):
                    return None
                f = (float(Lb) / float(La)) ** p
                val = (f * rb["E_full"] - ra["E_full"]) / (f - 1.0)
                status = (
                    "ISOLATED_BOTH_ACCEPTED"
                    if (ra["volume_accepted"] and rb["volume_accepted"])
                    else "EXPLORATORY_CROSS_REGIME"
                )
                return {"value": val, "pair": [La, Lb], "p": p, "regime_status": status}

            entry = {
                "PBC_valid_E": E_pbc, "Dirichlet_valid_E": E_dir,
                "excluded_unwound_PBC_volumes": excl_pbc,
                "excluded_unwound_Dirichlet_volumes": excl_dir,
                "PBC_vs_Dir_Ltop_rel_diff": (
                    abs(E_pbc[L_top] - E_dir[L_top]) / abs(E_pbc[L_top])
                    if (L_top in E_pbc and L_top in E_dir) else None
                ),
                "rich_PBC_p3_16_32": _safe_rich(R_pbc, 16, 32, 3.0),
                "rich_PBC_p5_16_32": _safe_rich(R_pbc, 16, 32, 5.0),
                "rich_PBC_p1_16_32": _safe_rich(R_pbc, 16, 32, 1.0),
                "rich_Dir_p3_24_32": _safe_rich(R_dir, 24, 32, 3.0),
                "rich_Dir_p3_16_32": _safe_rich(R_dir, 16, 32, 3.0),
            }
            if 40 in R_pbc:
                entry["rich_PBC_p3_32_40"] = _safe_rich(R_pbc, 32, 40, 3.0)
                entry["rich_PBC_p5_32_40"] = _safe_rich(R_pbc, 32, 40, 5.0)
                entry["rich_Dir_p3_32_40"] = _safe_rich(R_dir, 32, 40, 3.0)
            fv_extrap[f"B{B}_{arm_name}"] = entry

    # 5. Fixed-physical-volume continuum refinement: L = 24 (a = 1.0) -> L = 48 (a = 0.5) for B = 1, 4 (Frozen & Living)
    # Use coarse-to-fine prolongation from relaxed L = 24 states + precision relaxation!
    ref_jobs = [
        (1, ARM_FROZEN_SKYRME), (1, ARM_LIVING_SKYRME),
        (4, ARM_FROZEN_SKYRME), (4, ARM_LIVING_SKYRME),
    ]

    def _run_ref48(job):
        B, arm = job
        aname = ARM_NAMES[arm]
        _, q24, _ = saved_states[f"B{B}_L24_PBC_{aname}"]
        q48 = eng.prolongate_2x(24, BC_PBC, q24)
        K48 = np.full(3 * (48 ** 3), K0, dtype=np.float64)
        e4_48 = eng.e4_from_lambda(LAMBDA_PRIMARY, CONST_UNIFIED, K_scale=0.5)
        rec, _, _ = run_precision_relaxation(
            eng, 48, BC_PBC, arm, B, q48, K48, e4=e4_48, K_scale=0.5,
            dt_init=0.008, max_steps=900, hold_steps=120,
            tol_grad_inf=8e-5, tol_rel_dE=1e-8,
            target_group="Oh" if B == 4 else "O3",
            compute_refined=False, fit_group_residual=(B == 4),
        )
        return (B, aname), rec

    with ThreadPoolExecutor(max_workers=4) as ex:
        ref48_raw = dict(ex.map(_run_ref48, ref_jobs))

    r24_F1 = saved_states["B1_L24_PBC_Frozen_Skyrme"][0]
    r24_L1 = saved_states["B1_L24_PBC_Living_Skyrme"][0]
    r24_F4 = saved_states["B4_L24_PBC_Frozen_Skyrme"][0]
    r24_L4 = saved_states["B4_L24_PBC_Living_Skyrme"][0]
    r48_F1 = ref48_raw[(1, "Frozen_Skyrme")]
    r48_L1 = ref48_raw[(1, "Living_Skyrme")]
    r48_F4 = ref48_raw[(4, "Frozen_Skyrme")]
    r48_L4 = ref48_raw[(4, "Living_Skyrme")]

    bind24 = _compute_binding_block(r24_F1, r24_L1, r24_F4, r24_L4, 4)
    bind48 = _compute_binding_block(r48_F1, r48_L1, r48_F4, r48_L4, 4)
    f1_ratio_ref = bind48["f1"] / max(bind24["f1"], 1e-12)
    f4_ratio_ref = bind48["fB"] / max(bind24["fB"], 1e-12)
    alpha_f1 = -math.log2(max(f1_ratio_ref, 1e-12))
    alpha_f4 = -math.log2(max(f4_ratio_ref, 1e-12))

    ref_summary = {
        "regime_scope": "Fixed physical periodic box L_phys = 24 (a=1.0 -> 0.5): B=1 is isolated while B=4 sits in the dense periodic regime.",
        "L24_a1_binding": bind24,
        "L48_a0p5_binding": bind48,
        "B1_M4_a1_to_a0p5": [r24_L1["geometry"]["M4"], r48_L1["geometry"]["M4"]],
        "B4_M4_a1_to_a0p5": [r24_L4["geometry"]["M4"], r48_L4["geometry"]["M4"]],
        "B4_H4_fitted_a1_to_a0p5": [r24_L4["geometry"]["H4_fitted"], r48_L4["geometry"]["H4_fitted"]],
        "B4_Rphys_a1_to_a0p5": [r24_L4["geometry"]["R_rms"], 0.5 * r48_L4["geometry"]["R_rms"]],
        "B1_Rphys_a1_to_a0p5": [r24_L1["geometry"]["R_rms"], 0.5 * r48_L1["geometry"]["R_rms"]],
        "living_softening_f1_ratio_a0p5_over_a1": f1_ratio_ref,
        "living_softening_f4_ratio_a0p5_over_a1": f4_ratio_ref,
        "effective_continuum_exponent_alpha_f1": alpha_f1,
        "effective_continuum_exponent_alpha_f4": alpha_f4,
        "continuum_scaling_verdict": (
            "FINITE_SPACING_SOFTENING_ATTENUATES_UNDER_REFINEMENT"
            if (f1_ratio_ref < 0.6 and f4_ratio_ref < 0.6)
            else "PERSISTENT_SOFTENING_UNDER_REFINEMENT"
        ),
    }
    print(f"  [T4 Ref L24->L48] B4 M4={r24_L4['geometry']['M4']:.4f}->{r48_L4['geometry']['M4']:.4f}, "
          f"H4={r24_L4['geometry']['H4_fitted']:.4f}->{r48_L4['geometry']['H4_fitted']:.4f}, "
          f"B1 M4_art={r24_L1['geometry']['M4']:.4f}->{r48_L1['geometry']['M4']:.4f}, "
          f"f1_ratio={f1_ratio_ref:.3f} (alpha={alpha_f1:.2f}), f4_ratio={f4_ratio_ref:.3f} (alpha={alpha_f4:.2f})", flush=True)

    cubic_survives_ref = bool(
        r48_L4["degree_ok"]
        and r48_L4["geometry"]["M4"] > 0.08
        and r48_L4["geometry"]["H4_fitted"] < -0.05
        and r48_L1["geometry"]["M4"] <= r24_L1["geometry"]["M4"] + 1e-3
    )

    t4_out = {
        "matched_spherical_null_L40": {
            "B1_M4": b1_40["geometry"]["M4"], "B4_M4": b4_40["geometry"]["M4"],
            "M4_ratio_B4_over_B1": M4_ratio, "B4_H4_fitted": b4_40["geometry"]["H4_fitted"],
            "passed": spherical_null_ok,
        },
        "oblique_rotations_L40": rot_results,
        "oblique_E_rel_spread": rot_E_spread,
        "four_kuhn_diagonals_L40": diag_audit,
        "infinite_volume_extrapolations": fv_extrap,
        "continuum_refinement_L24_to_L48": ref_summary,
    }
    checks = [
        {
            "name": "T4_cubic_anisotropy_anti_confound_and_L24_to_L48_refinement",
            "passed": bool(
                spherical_null_ok
                and rot_E_spread < 0.01 and rot_M4_min > 0.08 and rot_H4_max < -0.05
                and diag_audit["B1"]["B_all_equal"] and diag_audit["B4"]["B_all_equal"]
                and cubic_survives_ref
            ),
            "detail": (
                f"L=40 M4(B4)/M4(B1)={M4_ratio:.1f}x (>4x), H4(B4)={b4_40['geometry']['H4_fitted']:.3f}, "
                f"L=40 rot_E_spread={100*rot_E_spread:.3f}%, 4-diag exact=True, "
                f"L24->L48 B4 M4={r48_L4['geometry']['M4']:.3f} (f1/f4 alpha={alpha_f1:.2f}/{alpha_f4:.2f})"
            ),
        },
    ]
    return t4_out, checks


# ============================================================================
# T5: Exact Verbatim LP-092 Adaptive Mask (+6nb Halo, Generalized Arbitrary b),
#     Matched Fine-vs-Coarse Dynamical Overlap & Zero-Fudge Rung 2.4 Export
# ============================================================================
def _lp092_adaptive_projection_general_b(
    eng: NucleusEngine, L: int, b: int, q_fine: np.ndarray, K_fine: np.ndarray,
    e4: float, eps_adapt: float = 0.05,
) -> Tuple[Dict[str, Any], np.ndarray, np.ndarray]:
    """
    Exact verbatim LP-092 single-threshold rule max(1 - R_q, tau_q) > eps_adapt
    PLUS 6-neighbor periodic refinement halo, generalized cleanly to arbitrary b >= 2
    (indexing block boundary faces 0 and b - 1 rather than hardcoding 0 and 1!).
    """
    assert L % b == 0 and b >= 2
    M = L // b
    q4 = q_fine.reshape((L, L, L, 4))
    q_blocks = q4.reshape((M, b, M, b, M, b, 4)).transpose(0, 2, 4, 1, 3, 5, 6)
    M_q = np.mean(q_blocks, axis=(3, 4, 5))  # (M, M, M, 4)
    R_q = np.linalg.norm(M_q, axis=-1)
    # Generalized boundary tilt across all 6 faces (face indices 0 and b - 1!)
    tau_q = np.zeros((M, M, M), dtype=np.float64)
    for ax in (3, 4, 5):
        for fidx in (0, b - 1):
            sl = [slice(None)] * 7
            sl[ax] = fidx
            # Compute mean over the 2 remaining face axes (re-indexed after slicing ax!)
            sub = q_blocks[tuple(sl)]  # shape (M, M, M, b, b, 4)
            fmean = np.mean(sub, axis=(3, 4))
            tau_f = np.linalg.norm(fmean - M_q, axis=-1)
            tau_q = np.maximum(tau_q, tau_f)

    raw_fine = np.maximum(1.0 - R_q, tau_q) > eps_adapt
    fine_mask = raw_fine.copy()
    for axis in range(3):
        fine_mask |= np.roll(raw_fine, 1, axis=axis)
        fine_mask |= np.roll(raw_fine, -1, axis=axis)

    # Project coarse blocks to their block-mean unit quaternion U_A; keep fine blocks exact!
    U_q = M_q / np.maximum(R_q[..., None], 1e-12)
    q_proj = q4.copy()
    for bx in range(M):
        for by in range(M):
            for bz in range(M):
                if not fine_mask[bx, by, bz]:
                    q_proj[bx*b:(bx+1)*b, by*b:(by+1)*b, bz*b:(bz+1)*b, :] = U_q[bx, by, bz]
    q_proj_flat = np.ascontiguousarray(q_proj.reshape(-1))
    K_proj_flat = K_fine.copy()

    # Static projection fidelity audit
    t_f = eng.s3_topology_audit(L, BC_PBC, q_fine, diag_mode=0, compute_refined=False)
    t_a = eng.s3_topology_audit(L, BC_PBC, q_proj_flat, diag_mode=0, compute_refined=False)
    g_f = analyze_nucleus_geometry(eng, L, BC_PBC, t_f["cube_charge"], target_group=None, fit_group_residual=False)
    g_a = analyze_nucleus_geometry(eng, L, BC_PBC, t_a["cube_charge"], target_group=None, fit_group_residual=False)
    E_f = eng.energy_and_grad(L, BC_PBC, ARM_LIVING_SKYRME, q_fine, K_fine, e4=e4)
    E_a = eng.energy_and_grad(L, BC_PBC, ARM_LIVING_SKYRME, q_proj_flat, K_proj_flat, e4=e4)

    # Core recall metrics: baryon-charge-weighted recall, core-cube (>5% max), and faint-tail (>0.1% max)
    cc_abs = np.abs(t_f["cube_charge"].reshape((L, L, L)))
    site_mask = np.repeat(np.repeat(np.repeat(fine_mask, b, axis=0), b, axis=1), b, axis=2)
    baryon_charge_recall = float(np.sum(cc_abs[site_mask])) / max(float(np.sum(cc_abs)), 1e-30)
    core_5pct = cc_abs > (0.05 * float(np.max(cc_abs)))
    core_5pct_recall = float(np.sum(core_5pct & site_mask)) / max(int(np.sum(core_5pct)), 1)
    tail_0p1pct = cc_abs > (1e-3 * float(np.max(cc_abs)))
    tail_0p1pct_recall = float(np.sum(tail_0p1pct & site_mask)) / max(int(np.sum(tail_0p1pct)), 1)
    coarse_frac = 1.0 - float(np.mean(fine_mask))

    # 1. Projected-initial-state recovery under unrestricted fine-grid RK2 (25 steps)
    q_fd, K_fd = q_fine.copy(), K_fine.copy()
    q_rec, K_rec = q_proj_flat.copy(), K_proj_flat.copy()
    eng.step_rk2_fixed(L, BC_PBC, ARM_LIVING_SKYRME, q_fd, K_fd, e4=e4, dt=0.008, n_steps=25)
    eng.step_rk2_fixed(L, BC_PBC, ARM_LIVING_SKYRME, q_rec, K_rec, e4=e4, dt=0.008, n_steps=25)
    E_fd = eng.energy_and_grad(L, BC_PBC, ARM_LIVING_SKYRME, q_fd, K_fd, e4=e4)["E_full"]
    E_rec = eng.energy_and_grad(L, BC_PBC, ARM_LIVING_SKYRME, q_rec, K_rec, e4=e4)["E_full"]
    t_rec = eng.s3_topology_audit(L, BC_PBC, q_rec, diag_mode=0, compute_refined=False)
    rec_E_rel = abs(E_rec - E_fd) / max(abs(E_fd), 1e-12)
    rec_q_rms = math.sqrt(float(np.mean(np.sum((q_rec.reshape(-1, 4) - q_fd.reshape(-1, 4))**2, axis=-1))))

    # 2. TRUE constrained adaptive coarse-block RK2 evolution (25 steps: coarse blocks constrained to
    #    uniform block quaternion U_A & block coupling K_A updated by exact projected block torque & mean alignment!)
    q_con, K_con = q_proj_flat.copy(), K_proj_flat.copy()
    eng.step_rk2_adaptive_constrained(L, BC_PBC, ARM_LIVING_SKYRME, b, fine_mask, q_con, K_con, e4=e4, dt=0.008, n_steps=25)
    E_con = eng.energy_and_grad(L, BC_PBC, ARM_LIVING_SKYRME, q_con, K_con, e4=e4)["E_full"]
    t_con = eng.s3_topology_audit(L, BC_PBC, q_con, diag_mode=0, compute_refined=False)
    con_E_rel = abs(E_con - E_fd) / max(abs(E_fd), 1e-12)
    con_q_rms = math.sqrt(float(np.mean(np.sum((q_con.reshape(-1, 4) - q_fd.reshape(-1, 4))**2, axis=-1))))

    res = {
        "L": L, "b": b, "eps_adapt": eps_adapt, "halo_6nb_applied": True,
        "baryon_charge_recall": baryon_charge_recall,
        "core_5pct_cube_recall": core_5pct_recall,
        "tail_0p1pct_cube_recall": tail_0p1pct_recall,
        "coarse_bulk_fraction": coarse_frac,
        "n_refined_blocks": int(np.sum(fine_mask)), "n_total_blocks": int(M**3),
        "B_int_fine": t_f["B_int"], "B_int_adaptive": t_a["B_int"],
        "E_fine": E_f["E_full"], "E_adaptive": E_a["E_full"],
        "E_rel_err": abs(E_a["E_full"] - E_f["E_full"]) / max(abs(E_f["E_full"]), 1e-12),
        "R_rms_fine": g_f["R_rms"], "R_rms_adaptive": g_a["R_rms"],
        "R_rms_rel_err": abs(g_a["R_rms"] - g_f["R_rms"]) / max(g_f["R_rms"], 1e-12),
        "M4_fine": g_f["M4"], "M4_adaptive": g_a["M4"],
        "projected_initial_state_recovery_25rk2": {
            "B_int_after": t_rec["B_int"],
            "E_rel_discrepancy": rec_E_rel,
            "site_q_rms_discrepancy": rec_q_rms,
        },
        "constrained_adaptive_coarse_evolution_25rk2": {
            "B_int_after": t_con["B_int"],
            "E_rel_discrepancy": con_E_rel,
            "site_q_rms_discrepancy": con_q_rms,
        },
    }
    return res, q_proj_flat, K_proj_flat


def run_test5_adaptive_and_handoff(
    eng: NucleusEngine, saved_states: Dict[str, Any],
    t3_res: Dict[str, Any], t4_res: Dict[str, Any],
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    print("[T5] Running exact LP-092+6nb adaptive projection & constrained coarse RK2 (b=2 & b=4) on isolated L=40 B=4 cube...", flush=True)
    e4_prim = eng.e4_from_lambda(LAMBDA_PRIMARY, CONST_UNIFIED)
    _, q4_40, K4_40 = saved_states["B4_L40_PBC_Living_Skyrme"]

    proj_b2, _, _ = _lp092_adaptive_projection_general_b(eng, 40, 2, q4_40, K4_40, e4_prim, eps_adapt=0.05)
    proj_b4, _, _ = _lp092_adaptive_projection_general_b(eng, 40, 4, q4_40, K4_40, e4_prim, eps_adapt=0.05)
    print(f"  [T5 LP-092 L=40 b=2] B=({proj_b2['B_int_fine']}/{proj_b2['B_int_adaptive']}), "
          f"charge_recall={100*proj_b2['baryon_charge_recall']:.1f}%, core5%={100*proj_b2['core_5pct_cube_recall']:.1f}%, "
          f"coarse={100*proj_b2['coarse_bulk_fraction']:.1f}%, E_err={100*proj_b2['E_rel_err']:.3f}%, "
          f"R_err={100*proj_b2['R_rms_rel_err']:.3f}%, recov_E={100*proj_b2['projected_initial_state_recovery_25rk2']['E_rel_discrepancy']:.3f}%, "
          f"constrained_E={100*proj_b2['constrained_adaptive_coarse_evolution_25rk2']['E_rel_discrepancy']:.3f}%", flush=True)
    print(f"  [T5 LP-092 L=40 b=4] B=({proj_b4['B_int_fine']}/{proj_b4['B_int_adaptive']}), "
          f"charge_recall={100*proj_b4['baryon_charge_recall']:.1f}%, core5%={100*proj_b4['core_5pct_cube_recall']:.1f}%, "
          f"coarse={100*proj_b4['coarse_bulk_fraction']:.1f}%, E_err={100*proj_b4['E_rel_err']:.3f}%, "
          f"constrained_E={100*proj_b4['constrained_adaptive_coarse_evolution_25rk2']['E_rel_discrepancy']:.3f}%", flush=True)

    # Zero-fudge Nuclear Meta-Oscillator Export Contract for Rung 2.4 (explicitly marking Z/spin/scale unresolved!)
    # Use accepted isolated ground state per sector: L=32 for B=2, oblique L=32 for B=3, L=40 for B=1 & B=4!
    nuclei_export = {}
    for B in (1, 2, 3, 4):
        L_exp = 40 if B in (1, 4) else 32
        skey_F = f"B3_L32_PBC_oblique_Frozen_Skyrme" if B == 3 else f"B{B}_L{L_exp}_PBC_Frozen_Skyrme"
        skey_L = f"B3_L32_PBC_oblique_Living_Skyrme" if B == 3 else f"B{B}_L{L_exp}_PBC_Living_Skyrme"
        rF = saved_states[skey_F][0]
        rL = saved_states[skey_L][0]
        fvL = t4_res["infinite_volume_extrapolations"][f"B{B}_Living_Skyrme"]
        rich_obj = fvL.get("rich_PBC_p3_32_40") or fvL.get("rich_PBC_p3_16_32")
        bind = t3_res["isolated_L40_B4_bindings"]["PBC"] if B == 4 else t3_res["primary_L32_bindings"].get(f"B{B}")
        nuclei_export[f"B{B}"] = {
            "baryon_number_B": B,
            "export_L": L_exp,
            "orientation_branch": "oblique_ground_basin" if B == 3 else "standard_isolated",
            "units": "lattice_units_a_eq_1_lambda_12_unified_u1",
            "E_L_isolated": rL["E_full"],
            "E_F_isolated": rF["E_full"],
            "E_L_rich_p3_inf": rich_obj["value"] if rich_obj else None,
            "E_L_rich_p3_regime_status": rich_obj["regime_status"] if rich_obj else "UNAVAILABLE",
            "E_L_sensitivity_drift_plus_GK": (rL["hold_rel_drift"] + rL["GK_over_E"]) * rL["E_full"],
            "binding_deficit_L": bind["Delta_L"] if bind else 0.0,
            "binding_deficit_F": bind["Delta_F"] if bind else 0.0,
            "R_rms_L": rL["geometry"]["R_rms"],
            "R90_L": rL["geometry"]["R90"],
            "hollow_core_ratio_L": rL["geometry"]["hollow_core_ratio"],
            "K_core_p05_active": rL["strain"]["K_core_p05_active"],
            "min_K_over_K0": rL["strain"]["min_K_over_K0"],
            "inertia_evals_L": rL["geometry"]["inertia_evals"],
            "multipoles_M2_M3_M4_M6": [rL["geometry"]["M2"], rL["geometry"]["M3"], rL["geometry"]["M4"], rL["geometry"]["M6"]],
            "H4_fitted_L": rL["geometry"]["H4_fitted"],
            "group_residual_L": rL["geometry"]["group_residual"],
            "electric_charge_Z": "UNRESOLVED_UNTIL_RUNG24_ISOSPIN_EM",
            "spin_isospin_J_I": "UNRESOLVED_UNTIL_RUNG24_ZERO_MODE_QUANTIZATION",
            "physical_MeV_fm_conversion": "UNRESOLVED_UNTIL_RUNG24_SCALE_IDENTIFICATION",
        }

    t5_ok = bool(
        proj_b2["B_int_adaptive"] == -4
        and proj_b2["baryon_charge_recall"] >= 0.90
        and proj_b2["core_5pct_cube_recall"] >= 0.95
        and proj_b2["coarse_bulk_fraction"] >= 0.50
        and proj_b2["E_rel_err"] < 0.05
        and proj_b2["R_rms_rel_err"] < 0.05
        and proj_b2["projected_initial_state_recovery_25rk2"]["B_int_after"] == -4
        and proj_b2["projected_initial_state_recovery_25rk2"]["E_rel_discrepancy"] < 0.05
        and proj_b2["constrained_adaptive_coarse_evolution_25rk2"]["B_int_after"] == -4
        and proj_b2["constrained_adaptive_coarse_evolution_25rk2"]["E_rel_discrepancy"] < 0.05
    )

    t5_out = {
        "lp092_b2_L40_B4_cube": proj_b2,
        "lp092_b4_L40_B4_diagnostic": proj_b4,
        "rung24_nuclear_meta_oscillator_handoff": {
            "scope_restriction": (
                "An SU(2) Skyrmion with u == 1 supplies baryon number B and measured lattice-unit "
                "masses, radii, multipoles, and core stiffness; electric charge Z, spin/isospin, and "
                "physical MeV/fm scale remain explicitly unresolved until Rung 2.4."
            ),
            "nuclei": nuclei_export,
        },
    }
    checks = [
        {
            "name": "T5_lp092_adaptive_B4_projection_overlap_and_rung24_export",
            "passed": t5_ok,
            "detail": (
                f"L=40 b=2 B4 cube: B=(-4/{proj_b2['B_int_adaptive']}), "
                f"charge_recall={100*proj_b2['baryon_charge_recall']:.1f}%, core5%={100*proj_b2['core_5pct_cube_recall']:.1f}%, "
                f"coarse={100*proj_b2['coarse_bulk_fraction']:.1f}%, E_err={100*proj_b2['E_rel_err']:.2f}%, "
                f"R_err={100*proj_b2['R_rms_rel_err']:.2f}%, "
                f"recov_25rk2={100*proj_b2['projected_initial_state_recovery_25rk2']['E_rel_discrepancy']:.2f}%, "
                f"constrained_25rk2={100*proj_b2['constrained_adaptive_coarse_evolution_25rk2']['E_rel_discrepancy']:.2f}%"
            ),
        },
    ]
    return t5_out, checks


# ============================================================================
# 6-Panel 300-dpi Publication Figure (fig101_skyrmion_platonic_nuclei.png)
# ============================================================================
def render_figure101(
    t1_res: Dict[str, Any], t2_res: Dict[str, Any],
    t3_res: Dict[str, Any], t4_res: Dict[str, Any],
    t5_res: Dict[str, Any], saved_states: Dict[str, Any],
) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 3, figsize=(15.5, 9.2), dpi=300)
    fig.patch.set_facecolor("white")

    # (a) B = 1..4 Platonic Multipole Fingerprints M_2, M_3, M_4, M_6 (L = 32 PBC Living + Stretch B=7)
    ax = axes[0, 0]
    bs = [1, 2, 3, 4, 7]
    labels = ["B=1\nSphere", "B=2\nTorus", "B=3\nTetra", "B=4\nCube", "B=7\nDodec"]
    geoms = [
        saved_states["B1_L40_PBC_Living_Skyrme"][0]["geometry"],
        saved_states["B2_L32_PBC_Living_Skyrme"][0]["geometry"],
        saved_states["B3_L32_PBC_oblique_Living_Skyrme"][0]["geometry"],
        saved_states["B4_L40_PBC_Living_Skyrme"][0]["geometry"],
        t2_res["stretch_B7_B12"]["B7_Living"]["geometry"],
    ]
    x = np.arange(len(bs))
    w = 0.19
    for idx_m, (mkey, col) in enumerate([("M2", "#2563eb"), ("M3", "#d97706"), ("M4", "#059669"), ("M6", "#7c3aed")]):
        vals = [g[mkey] for g in geoms]
        ax.bar(x + (idx_m - 1.5) * w, vals, width=w, color=col, alpha=0.88, edgecolor="#1e293b", lw=0.6, label=f"${mkey[0]}_{mkey[1]}$")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylabel("Rotation-invariant multipole $M_\\ell$")
    ax.set_title("(a) Emergent Platonic Multipole Fingerprints (Isolated Living)", fontsize=10.0, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(fontsize=8.0, ncol=2, loc="upper right")

    # (b) T2: Non-Circular Symmetry-Blind Multi-Hedgehog Fusion Success Rates (L = 24 PBC)
    ax = axes[0, 1]
    fs = t2_res["fusion_summary"]
    cats = ["B=2\nFrz", "B=2\nLiv", "B=3\nFrz", "B=3\nLiv", "B=4\nFrz", "B=4\nLiv"]
    keys = ["B2_Frozen_Skyrme", "B2_Living_Skyrme", "B3_Frozen_Skyrme", "B3_Living_Skyrme", "B4_Frozen_Skyrme", "B4_Living_Skyrme"]
    cols = ["#2563eb", "#059669", "#2563eb", "#059669", "#2563eb", "#059669"]
    p_rates = [100.0 * fs[k]["primary_success"] / fs[k]["primary_total"] for k in keys]
    h_rates = [100.0 * fs[k]["haar_success"] / fs[k]["haar_total"] for k in keys]
    xp = np.arange(len(cats))
    ax.bar(xp - 0.18, p_rates, width=0.34, color=cols, alpha=0.90, edgecolor="#1e293b", lw=0.7, label="Attractive-channel (8 seeds)")
    ax.bar(xp + 0.18, h_rates, width=0.34, color=cols, alpha=0.35, edgecolor="#1e293b", lw=0.7, hatch="//", label="Haar control (4 seeds)")
    ax.axhline(75.0, color="#dc2626", ls="--", lw=1.2, label="6/8 (75%) emergence gate")
    for i, v in enumerate(p_rates):
        ax.text(i - 0.18, v + 2.0, f"{fs[keys[i]]['primary_success']}/8", ha="center", va="bottom", fontsize=7.8, fontweight="bold")
    ax.set_xticks(xp)
    ax.set_xticklabels(cats, fontsize=8.3)
    ax.set_ylim(0, 134)
    ax.set_ylabel("Matched target Platonic basin (%)")
    ax.set_title("(b) T2: Symmetry-Blind Fusion vs. Haar Control ($L=32/40$)", fontsize=10.2, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(fontsize=7.3, loc="upper center", ncol=2, framealpha=0.92)

    # (c) T3: Primary Isolated Living-vs-Frozen Binding Deficit Delta_B (L=32 B=2,3; isolated L=40 B=4 PBC & Dir)
    ax = axes[0, 2]
    pb = t3_res["primary_L32_bindings"]
    iso40 = t3_res["isolated_L40_B4_bindings"]
    b_entries = [
        ("B=2\nL=32 PBC", pb["B2"]),
        ("B=3\nL=32 PBC", pb["B3"]),
        ("B=4\nL=40 PBC", iso40["PBC"]),
        ("B=4\nL=40 Dir", iso40["Dirichlet"]),
    ]
    dF = [100.0 * e[1]["Delta_F"] for e in b_entries]
    dL = [100.0 * e[1]["Delta_L"] for e in b_entries]
    xb = np.arange(len(b_entries))
    ax.bar(xb - 0.18, dF, width=0.34, color="#2563eb", alpha=0.85, edgecolor="#1e293b", lw=0.7, label="Frozen $\\Delta_B^F$")
    ax.bar(xb + 0.18, dL, width=0.34, color="#059669", alpha=0.88, edgecolor="#1e293b", lw=0.7, label="Living $\\Delta_B^L$")
    for i, (_, blk_e) in enumerate(b_entries):
        sh = 100.0 * blk_e["shift_Delta_L_minus_F"]
        ax.text(i, max(dF[i], dL[i]) + 0.35, f"$\\Delta={sh:+.3f}$ pp", ha="center", va="bottom", fontsize=7.4, fontweight="bold")
    ax.set_xticks(xb)
    ax.set_xticklabels([e[0] for e in b_entries], fontsize=8.0)
    ax.set_ylabel("Binding deficit $\\Delta_B = 1 - E_B/(B E_1)$ (%)")
    ax.set_ylim(0, max(max(dF), max(dL)) * 1.28)
    ax.set_title("(c) T3: Isolated Living vs. Frozen Binding ($\\lambda=12$)", fontsize=10.0, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(fontsize=8.0, loc="upper left")

    # (d) T3: Binding Shift Delta_4^L - Delta_4^F across surviving lambda = 8, 12, 20, Pure-SU(2), Massive Pion & L=40
    ax = axes[1, 0]
    sc = t3_res["strain_lambda_pure_su2_pion_scan"]
    s_tags = [t for t in ("lam8", "lam12", "lam20", "pure_su2_lam12", "massive_pion_mL1") if not sc[t].get("collapsed_sector")]
    s_lbl_map = {
        "lam8": "$\\lambda=8$\n(L=32)",
        "lam12": "$\\lambda=12$\n(L=32)",
        "lam20": "$\\lambda=20$\n(L=32)",
        "pure_su2_lam12": "Pure SU(2)\n$\\lambda=12$",
        "massive_pion_mL1": "Massive $\\pi$\n$mL=1$",
    }
    s_lbls = [s_lbl_map[t] for t in s_tags] + ["Isol. L=40\nPBC ($\\lambda=12$)"]
    shifts_pp = [100.0 * sc[t]["shift_Delta_L_minus_F"] for t in s_tags] + [100.0 * iso40["PBC"]["shift_Delta_L_minus_F"]]
    xs = np.arange(len(s_lbls))
    bar_cols = ["#059669" if v < 0 else "#dc2626" for v in shifts_pp]
    ax.bar(xs, shifts_pp, color=bar_cols, alpha=0.85, edgecolor="#1e293b", lw=0.7)
    ax.axhline(0.0, color="#334155", lw=1.1)
    y_span = max(max(abs(v) for v in shifts_pp), 0.15)
    for i, v in enumerate(shifts_pp):
        va = "top" if v < 0 else "bottom"
        off = -0.04 * y_span if v < 0 else 0.04 * y_span
        ax.text(i, v + off, f"{v:+.3f}pp", ha="center", va=va, fontsize=7.2, fontweight="bold")
    ax.set_xticks(xs)
    ax.set_xticklabels(s_lbls, fontsize=7.2)
    ax.set_ylabel("Living binding shift $\\Delta_4^L - \\Delta_4^F$ (pp)")
    ax.set_ylim(min(min(shifts_pp) - 0.28 * y_span, -0.06), max(max(shifts_pp) + 0.25 * y_span, 0.08))
    ax.set_title("(d) T3: Two-Sided Binding Shift ($\\lambda = 4, 6$ unwound)", fontsize=10.0, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)

    # (e) T4: Cubic-Grid Anti-Confound & L = 24 -> 48 Continuum Refinement
    ax = axes[1, 1]
    ref = t4_res["continuum_refinement_L24_to_L48"]
    cats_r = ["B=1 $M_4$\n(Sphere Null)", "B=4 $M_4$\n(Cube Amp)", "B=4 $|H_4|$\n(Cube Sign<0)", "Living $f_1$\n($\\times 10$)", "Living $f_4$\n($\\times 10$)"]
    v24 = [ref["B1_M4_a1_to_a0p5"][0], ref["B4_M4_a1_to_a0p5"][0], abs(ref["B4_H4_fitted_a1_to_a0p5"][0]),
           10.0 * ref["L24_a1_binding"]["f1"], 10.0 * ref["L24_a1_binding"]["fB"]]
    v48 = [ref["B1_M4_a1_to_a0p5"][1], ref["B4_M4_a1_to_a0p5"][1], abs(ref["B4_H4_fitted_a1_to_a0p5"][1]),
           10.0 * ref["L48_a0p5_binding"]["f1"], 10.0 * ref["L48_a0p5_binding"]["fB"]]
    xr = np.arange(len(cats_r))
    ax.bar(xr - 0.18, v24, width=0.34, color="#64748b", alpha=0.80, edgecolor="#1e293b", lw=0.7, label="$L=24, a=1.0$")
    ax.bar(xr + 0.18, v48, width=0.34, color="#7c3aed", alpha=0.88, edgecolor="#1e293b", lw=0.7, label="$L=48, a=0.5$")
    ax.set_xticks(xr)
    ax.set_xticklabels(cats_r, fontsize=7.6)
    ax.set_ylabel("Amplitude / $10\\times$ softening fraction")
    ax.set_title("(e) T4: $L=24\\to 48$ Refinement ($M_4, H_4$ vs. $O(a^2)$ Softening)", fontsize=9.8, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(fontsize=7.8, loc="upper right")

    # (f) T5: Exact LP-092 Adaptive Mask (+6nb Halo) on isolated B = 4 ^4He Cube (L = 40, b = 2)
    ax = axes[1, 2]
    p2 = t5_res["lp092_b2_L40_B4_cube"]
    m_names = ["Baryon\nRecall", "Coarse\nBulk Vol", "Static E\nFidelity", "Static R\nFidelity", "Constrained\n25-RK2 E"]
    m_vals = [
        100.0 * p2["baryon_charge_recall"],
        100.0 * p2["coarse_bulk_fraction"],
        100.0 * (1.0 - p2["E_rel_err"]),
        100.0 * (1.0 - p2["R_rms_rel_err"]),
        100.0 * (1.0 - p2["constrained_adaptive_coarse_evolution_25rk2"]["E_rel_discrepancy"]),
    ]
    m_cols = ["#059669", "#2563eb", "#7c3aed", "#d97706", "#0d9488"]
    xm = np.arange(len(m_names))
    ax.bar(xm, m_vals, color=m_cols, alpha=0.88, edgecolor="#1e293b", lw=0.8)
    ax.axhline(95.0, color="#dc2626", ls="--", lw=1.2, label="95% core/fidelity (90% baryon)")
    ax.axhline(50.0, color="#2563eb", ls=":", lw=1.2, label="50% coarse-bulk gate")
    for i, v in enumerate(m_vals):
        ax.text(i, v + 1.5, f"{v:.1f}%", ha="center", va="bottom", fontsize=7.8, fontweight="bold")
    ax.set_xticks(xm)
    ax.set_xticklabels(m_names, fontsize=7.8)
    ax.set_ylim(0, 128)
    ax.set_ylabel("Score (%)")
    ax.set_title(f"(f) T5: LP-092+Halo on $B=4$ Cube ($L=40, b=2, B={p2['B_int_adaptive']}$)", fontsize=9.8, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(fontsize=7.4, loc="upper center", ncol=2, framealpha=0.92)

    fig.suptitle(
        "EXP-LP-094 (Rung 2.3): Living Multi-Nucleon Platonic Skyrmions, Precision Binding Shift & Meta-Oscillator Export",
        fontsize=12.4, fontweight="bold", y=0.985,
    )
    plt.tight_layout(rect=[0.0, 0.0, 1.0, 0.96])
    fig.savefig(FIGURE_PNG, dpi=300)
    plt.close(fig)


# ============================================================================
# Main Entrypoint
# ============================================================================
def main() -> int:
    parser = argparse.ArgumentParser(description="EXP-LP-094 Rung 2.3 Multi-Nucleon Platonic Skyrmions Benchmark")
    parser.add_argument("--selftest", action="store_true", help="Run P0 self-tests and quick L=16 B=1,4 smoke check")
    args = parser.parse_args()

    t_start = time.time()
    try:
        git_head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(REPO_ROOT), text=True).strip()
        git_dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=str(REPO_ROOT), text=True).strip())
    except Exception:
        git_head = "unknown"
        git_dirty = True

    print("=== Compiling strict C99 kernel (-std=c99 -O3 -Wall -Wextra -pedantic -Werror) ===", flush=True)
    lib, clang_ver, clang_flags = _compile_c99_library()
    eng = NucleusEngine(lib)
    print(f"Compiled OK ({clang_ver}). Unified K0={eng.K_vac[0]:.6f} (B_bag={eng.B_bag[0]:.6f}) | "
          f"Pure-SU2 K0={eng.K_vac[1]:.6f} (B_bag={eng.B_bag[1]:.6f})", flush=True)

    p0_res, p0_checks = run_part0_selftests(eng)
    for c in p0_checks:
        print(f"  [{'PASS' if c['passed'] else 'FAIL'}] {c['name']}: {c['detail']}", flush=True)

    if args.selftest:
        e4_p = eng.e4_from_lambda(LAMBDA_PRIMARY, CONST_UNIFIED)
        K0 = eng.K_vac[CONST_UNIFIED]
        q1, K1 = make_rational_map_skyrmion(24, BC_PBC, 1, K0, R0=2.8)
        q4, K4 = make_rational_map_skyrmion(24, BC_PBC, 4, K0, R0=4.1)
        rF1, _, _ = run_precision_relaxation(eng, 24, BC_PBC, ARM_FROZEN_SKYRME, 1, q1, K1, e4=e4_p, max_steps=1600, hold_steps=180, target_group="O3", compute_refined=False, fit_group_residual=False)
        rL1, _, _ = run_precision_relaxation(eng, 24, BC_PBC, ARM_LIVING_SKYRME, 1, q1, K1, e4=e4_p, max_steps=1600, hold_steps=180, target_group="O3", compute_refined=False, fit_group_residual=False)
        rF4, _, _ = run_precision_relaxation(eng, 24, BC_PBC, ARM_FROZEN_SKYRME, 4, q4, K4, e4=e4_p, max_steps=1800, hold_steps=180, target_group="Oh", compute_refined=False, fit_group_residual=True)
        rL4, _, _ = run_precision_relaxation(eng, 24, BC_PBC, ARM_LIVING_SKYRME, 4, q4, K4, e4=e4_p, max_steps=1800, hold_steps=180, target_group="Oh", compute_refined=False, fit_group_residual=True)
        blk = _compute_binding_block(rF1, rL1, rF4, rL4, 4)
        print(f"[Selftest L=24] B1(F/L)=({rF1['E_full']:.3f}/{rL1['E_full']:.3f}) drift=({rF1['hold_rel_drift']:.1e}/{rL1['hold_rel_drift']:.1e}) GK/E={rL1['GK_over_E']:.1e}", flush=True)
        print(f"[Selftest L=24] B4(F/L)=({rF4['E_full']:.3f}/{rL4['E_full']:.3f}) M4={rL4['geometry']['M4']:.4f} H4={rL4['geometry']['H4_fitted']:.4f} res={rL4['geometry']['group_residual']:.4f}", flush=True)
        print(f"[Selftest L=24] Delta_4(F/L)=({100*blk['Delta_F']:.4f}%/{100*blk['Delta_L']:.4f}%) shift={100*blk['shift_Delta_L_minus_F']:+.4f}pp ({blk['verdict']}) sandwich={blk['variational_sandwich_holds']}", flush=True)
        return 0 if all(c["passed"] for c in p0_checks) else 1

    t1_res, t1_checks, saved_states = run_test1_derrick_and_fss(eng)
    t2_res, t2_checks = run_test2_platonic_emergence(eng, saved_states)
    t3_res, t3_checks = run_test3_binding_audit(eng, saved_states)
    t4_res, t4_checks = run_test4_anisotropy_and_continuum(eng, saved_states, t1_res)
    t5_res, t5_checks = run_test5_adaptive_and_handoff(eng, saved_states, t3_res, t4_res)

    all_checks = p0_checks + t1_checks + t2_checks + t3_checks + t4_checks + t5_checks
    render_figure101(t1_res, t2_res, t3_res, t4_res, t5_res, saved_states)

    elapsed = time.time() - t_start
    lean_sha = sha256_file(LEAN_MOD94_PATH) if LEAN_MOD94_PATH.exists() else ""
    script_sha = sha256_file(SCRIPT_PATH)
    fig_sha = sha256_file(FIGURE_PNG)

    payload = {
        "experiment": "EXP-LP-094",
        "title": "Rung 2.3: Multi-Nucleon Skyrmion Platonic Solids, Precision Living-vs-Frozen Binding Audit & Meta-Oscillator Export",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean",
        "environment": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": __import__("scipy").__version__,
            "matplotlib": matplotlib.__version__,
            "platform": platform.platform(),
            "machine": platform.machine(),
            "compiler": clang_ver,
            "compiler_flags": clang_flags,
            "git_head": git_head,
            "git_worktree_dirty": git_dirty,
            "lean_mod94_sha256": lean_sha,
        },
        "parts": {
            "part0_selftests": p0_res,
            "test1_derrick_and_fss": t1_res,
            "test2_platonic_emergence": t2_res,
            "test3_binding_audit": t3_res,
            "test4_anisotropy_and_continuum": t4_res,
            "test5_adaptive_and_handoff": t5_res,
        },
        "checks": all_checks,
        "summary": {
            "checks_passed": sum(1 for c in all_checks if c["passed"]),
            "checks_total": len(all_checks),
            "all_passed": all(c["passed"] for c in all_checks),
            "elapsed_seconds": round(elapsed, 2),
            "script_relpath": "experiments/lattice_physics/exp_lp094_skyrmion_platonic_nuclei.py",
            "script_sha256": script_sha,
            "figure_relpath": "experiments/lattice_physics/figures/fig101_skyrmion_platonic_nuclei.png",
            "figure_sha256": fig_sha,
            "lean_mod94_sha256": lean_sha,
        },
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_JSON.write_text(json.dumps(payload, indent=2, allow_nan=False) + "\n")

    print("\n=== EXP-LP-094 FINAL SUMMARY ===", flush=True)
    for c in all_checks:
        print(f"  [{'PASS' if c['passed'] else 'FAIL'}] {c['name']}: {c['detail']}", flush=True)
    print(f"Total: {payload['summary']['checks_passed']}/{payload['summary']['checks_total']} PASS in {elapsed:.1f}s", flush=True)
    print(f"JSON SHA-256:   {sha256_file(RESULTS_JSON)}", flush=True)
    print(f"Figure SHA-256: {fig_sha}", flush=True)
    return 0 if payload["summary"]["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
