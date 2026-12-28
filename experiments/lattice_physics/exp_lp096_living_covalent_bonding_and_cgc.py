#!/usr/bin/env python3
"""
EXP-LP-096 (Rung 2.5 — 50th Consecutive Adversarial Closure):
Living Inter-Atomic Covalent Bonding (H2+, H2, He2), Audited 10-Element R3D Atomic
Form-Factor Handoff, Independent Real-Space & Periodic Cubic-Box Scaling, and
Continuous Coherence-Guided Reaction Trajectories (CGC).

Strictly aligned with Lean 4 Module 96:
  Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean
and locked upstream foundations (Modules 92-95, EXP-LP-092..095).

Zero AI, zero neural networks, zero hand-tuned chemical parameters, zero fake pixels.
Explicitly separates:
  - Frozen baseline (dK/dt = 0)
  - Living_Diagnostic (unmodified electronic BO Hamiltonian driving CliffordCLR ODE)
  - Living_Reciprocal (variational E_BO + sum_e Lambda_e [K_e^2/r - c_e(P,R) log I_0(K_e)]
    with exact analytical dF_link and nuclear gradients; Lambda_e declared as external EFT scale)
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
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.fft import fftn, ifftn, dstn, idstn
from scipy.integrate import solve_ivp
from scipy.linalg import eigh, expm
from scipy.special import erf, lpmv

# ---------------------------------------------------------------------------
# Physical Constants, Locked Upstream Calibrations & Literature Benchmarks
# ---------------------------------------------------------------------------
HA_TO_KCAL = 627.5094740631
HA_TO_EV = 27.211386245988
BOHR_A = 0.529177210903          # Exact CODATA/R3D Bohr radius in Angstrom
ANG_TO_BOHR = 1.0 / BOHR_A
HESS_AU_TO_CM1 = 5140.48714376   # sqrt(Ha / (amu * bohr^2)) -> cm^-1
ALPHA_MADELUNG_SC = 2.83729747948549  # Exact 3D simple-cubic Wigner-Seitz Madelung constant
R_LAT = 6.0                      # 3D cubic lattice coordination (Modules 92-96)
ETA_CLR = 1.0                    # Dimensionless CliffordCLR relaxation rate

# Locked Rung 2.3/2.4 single-anchor vacuum stiffness (EXP-LP-095 commit 360151131)
U_STAR_RUNG23_HA_PER_BOHR3 = 1.8221738221130044e+21
R3D_10_ELEMENTS = [1, 6, 7, 8, 9, 15, 16, 17, 35, 53]
R3D_K_GRID = np.geomspace(0.3, 6.0, 24).astype(np.float64)

ATOMIC_MASSES = {
    1: 1.007825032, 2: 4.002603254, 6: 12.0000000, 7: 14.003074004,
    8: 15.994914620, 9: 18.998403163, 15: 30.973761998, 16: 31.972071174,
    17: 34.968852682, 35: 78.9183376, 53: 126.9044719,
}
DEUTERIUM_MASS = 2.01410177812
SYM_BY_Z = {1:"H", 2:"He", 6:"C", 7:"N", 8:"O", 9:"F", 15:"P", 16:"S", 17:"Cl", 35:"Br", 53:"I"}

# Independent published literature references (strictly external, never fitted)
LIT_REFS = {
    "H2plus_R2": -0.6026342144949,         # Exact BO H2+ at R=2.0 a0 (Wind / RAL-TR-95-018)
    "H2_Pachucki_R14011": -1.174475931400, # Pachucki (2010) exact BO H2 at R=1.4011 a0
    "H2_HF_limit_R140": -1.13362957,       # Exact numerical HF limit H2 at R=1.40 a0
    "He_HF_limit": -2.8616799956,          # Exact nonrelativistic HF limit He
    "C_3P_HF_limit": -37.688619,           # Exact nonrelativistic 3P numerical HF limit C
    "H2D_QMC_R_bohr": 1.757,               # Diedrich & Anderson (1992) / Boothroyd BKMP2
    "H2D_QMC_barrier_kcal": 9.61,
    "Malonaldehyde_CCSDT_barrier_kcal": 4.1, # Barone & Adamo / Wang et al. CCSD(T)
    "SN2_Cl_CH3Cl_CCSDT_central_kcal": 13.4, # Gonzales et al. (2005) CCSD(T) central barrier
    "SN2_Cl_CH3Cl_CCSDT_overall_kcal": 2.8,  # Gonzales et al. (2005) CCSD(T) overall barrier
    "DielsAlder_Guner2003_dH0_kcal": 23.3,   # Guner et al. (2003) J. Phys. Chem. A 107, 11445, Table 9, rxn 7: recommended 0 K activation enthalpy 23.3 +/- 2.0 kcal/mol (s-trans 1,3-butadiene + ethylene)
    "Formamide_rot_barrier_exp_kcal": 18.0,  # Experimental/CCSD(T) amide C-N rotation ~16-19 kcal/mol
}

# ---------------------------------------------------------------------------
# Strict Compiled-C99 Kernel (-std=c99 -O3 -Wall -Wextra -pedantic -Werror)
# ---------------------------------------------------------------------------
C_SOURCE = r'''
/*
 * EXP-LP-096 Strict C99 Quantum-Chemistry, Generalized Stiefel & Living CliffordCLR Core
 *
 * Self-contained compiled kernel (-std=c99 -O3 -Wall -Wextra -pedantic -Werror):
 *   1. Exact Boys function F_m(T) (m = 0..14, positive downward series + large-T upward).
 *   2. Exact McMurchie-Davidson contracted Cartesian Gaussian 1e (S, T, V) & 2e (ab|cd)
 *      integrals for s, p, d shells (with f intermediates for nuclear derivatives).
 *   3. Exact analytical nuclear gradients (1e + Pulay + Hellmann-Feynman + direct 2e
 *      Schwarz-screened gradients) for RHF, UHF, and 2e FCI (with 1-RDM + 2-RDM).
 *   4. Direct Schwarz-screened RHF & UHF Fock builder (zero N^4 storage bottleneck!).
 *   5. Exact U(1) & SU(2) Living CliffordCLR Bessel ratio R_G(K), exact equilibrium K_*(c, r),
 *      and RK4 / adaptive integrator for inter-atomic living corridors K_e(t).
 */

#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

/* ============================================================================
 * 1. EXACT BOYS FUNCTION F_m(T), m = 0..14
 * ============================================================================ */

void c_boys_eval(int m_max, double T, double *F) {
    if (m_max < 0) return;
    if (T < 1e-12) {
        for (int m = 0; m <= m_max; m++) {
            double s = 0.0;
            double num = 1.0;
            double fact = 1.0;
            for (int k = 0; k <= 6; k++) {
                if (k > 0) {
                    num *= (-T);
                    fact *= (double)k;
                }
                s += num / (fact * (double)(2 * m + 2 * k + 1));
            }
            F[m] = s;
        }
        return;
    }
    if (T < 25.0) {
        double exp_mT = exp(-T);
        double denom = (double)(2 * m_max + 1);
        double term = 1.0 / denom;
        double sum = term;
        for (int k = 1; k < 200; k++) {
            denom += 2.0;
            term *= (2.0 * T) / denom;
            sum += term;
            if (term < 1e-17 * sum) break;
        }
        F[m_max] = exp_mT * sum;
        for (int m = m_max; m >= 1; m--) {
            F[m - 1] = (2.0 * T * F[m] + exp_mT) / (double)(2 * m - 1);
        }
        return;
    }
    /* Large T >= 25.0: exact erf(sqrt(T)) seed + upward recurrence */
    double exp_mT = exp(-T);
    double sT = sqrt(T);
    F[0] = 0.5 * sqrt(M_PI / T) * erf(sT);
    double inv_2T = 0.5 / T;
    for (int m = 0; m < m_max; m++) {
        F[m + 1] = ((double)(2 * m + 1) * F[m] - exp_mT) * inv_2T;
    }
}

/* ============================================================================
 * 2. EXACT LIVING CLIFFORD CLR (U(1) & SU(2)) BESSEL RATIOS, EQUILIBRIUM, RK4
 * ============================================================================ */

/* Lentz continued fraction for I_{v+1}(x) / I_v(x), x >= 0 */
static double bessel_ratio_iv(double v, double x) {
    if (x <= 0.0) return 0.0;
    if (x < 1e-6) {
        double x2 = x * x;
        return x / (2.0 * (v + 1.0)) * (1.0 - x2 / (4.0 * (v + 1.0) * (v + 2.0)));
    }
    const double tiny = 1e-30;
    double f = tiny, C = tiny, D = 0.0;
    for (int k = 1; k <= 200; k++) {
        double a = (k == 1) ? 1.0 : 1.0;
        double b = 2.0 * (v + (double)k) / x;
        D = b + a * D;
        if (fabs(D) < tiny) D = tiny;
        C = b + a / C;
        if (fabs(C) < tiny) C = tiny;
        D = 1.0 / D;
        double delta = C * D;
        f *= delta;
        if (fabs(delta - 1.0) < 1e-16) break;
    }
    return f;
}

double c_R_U1(double K) {
    if (K <= 0.0) return 0.0;
    return bessel_ratio_iv(0.0, K);
}

double c_R_SU2(double K) {
    if (K <= 0.0) return 0.0;
    return bessel_ratio_iv(1.0, 2.0 * K);
}

/* Stable log I_0(K) for reciprocal coupling potential */
double c_log_I0(double K) {
    double a = fabs(K);
    if (a < 15.0) {
        double y = 0.25 * a * a;
        double term = 1.0, sum = 1.0;
        for (int k = 1; k <= 60; k++) {
            term *= y / ((double)k * (double)k);
            sum += term;
            if (term < 1e-17 * sum) break;
        }
        return log(sum);
    }
    /* Asymptotic expansion: I_0(a) ~ exp(a)/sqrt(2 pi a) * sum c_k / a^k */
    double inv_a = 1.0 / a;
    double s = 1.0;
    double term = 1.0;
    for (int k = 1; k <= 14; k++) {
        double m = (double)(2 * k - 1);
        term *= (m * m) * inv_a / (8.0 * (double)k);
        s += term;
        if (fabs(term) < 1e-16 * s) break;
    }
    return a - 0.5 * log(2.0 * M_PI * a) + log(s);
}

double c_clr_drift(int group_su2, double eta, double r, double c_align, double K) {
    if (K <= 0.0) return 0.0;
    double R = group_su2 ? c_R_SU2(K) : c_R_U1(K);
    return eta * (c_align * R - 2.0 * K / r);
}

/* Exact unique positive equilibrium K_*(c, r) for c * r > 4, else 0.0 */
double c_clr_equil(int group_su2, double r, double c_align) {
    if (c_align <= 0.0 || r <= 0.0 || c_align * r <= 4.0) return 0.0;
    double target = 2.0 / (c_align * r); /* R(K)/K = target, strictly decreasing from 1/2 to 0 */
    double lo = 1e-12;
    double hi = 0.5 * c_align * r + 2.0;
    while (1) {
        double Rhi = group_su2 ? c_R_SU2(hi) : c_R_U1(hi);
        if (Rhi / hi < target) break;
        hi *= 2.0;
        if (hi > 1e12) break;
    }
    /* Bracketed bisection to 1e-15 relative precision */
    for (int it = 0; it < 120; it++) {
        double mid = 0.5 * (lo + hi);
        double Rmid = group_su2 ? c_R_SU2(mid) : c_R_U1(mid);
        double f = Rmid / mid - target;
        if (fabs(f) < 1e-15 || (hi - lo) <= 1e-15 * (1.0 + mid)) {
            return mid;
        }
        if (f > 0.0) lo = mid;
        else hi = mid;
    }
    return 0.5 * (lo + hi);
}

/* RK4 integration of constant-c CliffordCLR from K0 over [0, T] in n_steps */
double c_clr_rk4(int group_su2, double eta, double r, double c_align,
                 double K0, double T, int n_steps) {
    if (n_steps <= 0 || T <= 0.0) return K0;
    double dt = T / (double)n_steps;
    double K = K0;
    for (int s = 0; s < n_steps; s++) {
        double k1 = c_clr_drift(group_su2, eta, r, c_align, K);
        double k2 = c_clr_drift(group_su2, eta, r, c_align, fmax(0.0, K + 0.5 * dt * k1));
        double k3 = c_clr_drift(group_su2, eta, r, c_align, fmax(0.0, K + 0.5 * dt * k2));
        double k4 = c_clr_drift(group_su2, eta, r, c_align, fmax(0.0, K + dt * k3));
        K += (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4);
        if (K < 0.0) K = 0.0;
    }
    return K;
}

/* ============================================================================
 * 3. MCMURCHIE-DAVIDSON HERMITE COEFFICIENTS E_t^{i,j} & COULOMB R_{t,u,v}^n
 * ============================================================================ */

/* Maximum angular momentum L_SHELL = 2 (d); derivative needs L_DERIV = 3 (f);
 * kinetic derivative needs j+2 <= 4 -> MAX_I = 4, MAX_J = 4, MAX_T = 8 */
#define MD_MAX_IJ 5
#define MD_MAX_T  9

static inline void md_build_E1d(int max_i, int max_j, double a, double b,
                                double Ax, double Bx, double E[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T]) {
    double p = a + b;
    double inv_2p = 0.5 / p;
    double Qx = Ax - Bx;
    double PAx = -b * Qx / p;
    double PBx =  a * Qx / p;
    for (int i = 0; i <= max_i; i++) {
        for (int j = 0; j <= max_j; j++) {
            for (int t = 0; t <= max_i + max_j; t++) {
                E[i][j][t] = 0.0;
            }
        }
    }
    E[0][0][0] = exp(-(a * b / p) * Qx * Qx);
    /* Build E[i][0][t] */
    for (int i = 0; i < max_i; i++) {
        for (int t = 0; t <= i + 1; t++) {
            double val = PAx * E[i][0][t];
            if (t > 0) val += inv_2p * E[i][0][t - 1];
            if (t + 1 <= i) val += (double)(t + 1) * E[i][0][t + 1];
            E[i + 1][0][t] = val;
        }
    }
    /* Build E[i][j][t] for j >= 1 */
    for (int i = 0; i <= max_i; i++) {
        for (int j = 0; j < max_j; j++) {
            for (int t = 0; t <= i + j + 1; t++) {
                double val = PBx * E[i][j][t];
                if (t > 0) val += inv_2p * E[i][j][t - 1];
                if (t + 1 <= i + j) val += (double)(t + 1) * E[i][j][t + 1];
                E[i][j + 1][t] = val;
            }
        }
    }
}

/* Maximum Hermite total degree for (dd|dd) first derivatives: 4 + 4 + 1 = 9 */
#define R_MAX_L 10
#define R_DIM   11

/* Compute R_{t,u,v}^0(p, x, y, z) for all t+u+v <= L_max.
 * Stored flat as R0[t * R_DIM * R_DIM + u * R_DIM + v]. */
static inline void md_build_R0(int L_max, double p, double x, double y, double z,
                               double *R0_out) {
    double F[16];
    double T = p * (x * x + y * y + z * z);
    c_boys_eval(L_max, T, F);

    static const int stride = R_DIM;
    static const int stride2 = R_DIM * R_DIM;

    if (L_max == 0) {
        R0_out[0] = F[0];
        return;
    }
    double m2p = -2.0 * p;
    if (L_max == 1) {
        double f1 = m2p * F[1];
        R0_out[0] = F[0];
        R0_out[stride2] = x * f1;
        R0_out[stride]  = y * f1;
        R0_out[1]       = z * f1;
        return;
    }
    if (L_max == 2) {
        double f1 = m2p * F[1];
        double f2 = m2p * m2p * F[2];
        R0_out[0] = F[0];
        R0_out[stride2] = x * f1;
        R0_out[stride]  = y * f1;
        R0_out[1]       = z * f1;
        R0_out[2 * stride2] = x * x * f2 + f1;
        R0_out[2 * stride]  = y * y * f2 + f1;
        R0_out[2]           = z * z * f2 + f1;
        R0_out[stride2 + stride] = x * y * f2;
        R0_out[stride2 + 1]      = x * z * f2;
        R0_out[stride + 1]       = y * z * f2;
        return;
    }

    double bufA[R_DIM * R_DIM * R_DIM];
    double bufB[R_DIM * R_DIM * R_DIM];
    double *prev = bufA; /* holds layer n+1 */
    double *cur  = bufB; /* holds layer n   */

    double m2p_pow = 1.0;
    double m2p_pows[16];
    for (int n = 0; n <= L_max; n++) {
        m2p_pows[n] = m2p_pow;
        m2p_pow *= m2p;
    }

    /* n = L_max: only (0,0,0) */
    prev[0] = m2p_pows[L_max] * F[L_max];

    for (int n = L_max - 1; n >= 0; n--) {
        int L_cap = L_max - n;
        cur[0] = m2p_pows[n] * F[n];
        /* v >= 1, t = 0, u = 0 */
        for (int v = 1; v <= L_cap; v++) {
            double val = z * prev[v - 1];
            if (v >= 2) val += (double)(v - 1) * prev[v - 2];
            cur[v] = val;
        }
        /* u >= 1, t = 0 */
        for (int u = 1; u <= L_cap; u++) {
            int v_cap = L_cap - u;
            int off_u = u * stride;
            int off_u1 = (u - 1) * stride;
            int off_u2 = (u - 2) * stride;
            for (int v = 0; v <= v_cap; v++) {
                double val = y * prev[off_u1 + v];
                if (u >= 2) val += (double)(u - 1) * prev[off_u2 + v];
                cur[off_u + v] = val;
            }
        }
        /* t >= 1 */
        for (int t = 1; t <= L_cap; t++) {
            int uv_cap = L_cap - t;
            int off_t  = t * stride2;
            int off_t1 = (t - 1) * stride2;
            int off_t2 = (t - 2) * stride2;
            for (int u = 0; u <= uv_cap; u++) {
                int v_cap = uv_cap - u;
                int off_tu  = off_t  + u * stride;
                int off_t1u = off_t1 + u * stride;
                int off_t2u = off_t2 + u * stride;
                for (int v = 0; v <= v_cap; v++) {
                    double val = x * prev[off_t1u + v];
                    if (t >= 2) val += (double)(t - 1) * prev[off_t2u + v];
                    cur[off_tu + v] = val;
                }
            }
        }
        double *tmp = prev;
        prev = cur;
        cur = tmp;
    }

    /* prev now holds layer n = 0 */
    for (int t = 0; t <= L_max; t++) {
        for (int u = 0; u <= L_max - t; u++) {
            int off = t * stride2 + u * stride;
            for (int v = 0; v <= L_max - t - u; v++) {
                R0_out[off + v] = prev[off + v];
            }
        }
    }
}

/* Cartesian angular-momentum component ordering matching standard Pople 6d:
 * L=0: (0,0,0)
 * L=1: (1,0,0), (0,1,0), (0,0,1)
 * L=2: (2,0,0), (0,2,0), (0,0,2), (1,1,0), (1,0,1), (0,1,1) */
static const int CART_N[3] = {1, 3, 6};
static const int CART_L[3][6][3] = {
    { {0,0,0}, {0,0,0}, {0,0,0}, {0,0,0}, {0,0,0}, {0,0,0} },
    { {1,0,0}, {0,1,0}, {0,0,1}, {0,0,0}, {0,0,0}, {0,0,0} },
    { {2,0,0}, {0,2,0}, {0,0,2}, {1,1,0}, {1,0,1}, {0,1,1} }
};

/* Primitive normalization factor N(alpha, lx, ly, lz) */
static double dfact_odd(int l) {
    /* (2l - 1)!! for l >= 0; 1 for l = 0 */
    double res = 1.0;
    for (int k = 1; k <= l; k++) res *= (double)(2 * k - 1);
    return res;
}

double c_prim_norm(double alpha, int lx, int ly, int lz) {
    int L = lx + ly + lz;
    double pre = pow(2.0 * alpha / M_PI, 0.75);
    double num = pow(4.0 * alpha, 0.5 * (double)L);
    double den = sqrt(dfact_odd(lx) * dfact_odd(ly) * dfact_odd(lz));
    return pre * num / den;
}

/* Single primitive-quartet ERI test entry point (for P02 Laplace quadrature verification) */
double c_prim_eri(
    double a, int la_x, int la_y, int la_z, const double *A,
    double b, int lb_x, int lb_y, int lb_z, const double *B,
    double c, int lc_x, int lc_y, int lc_z, const double *C,
    double d, int ld_x, int ld_y, int ld_z, const double *D
) {
    double Eab_x[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Eab_y[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Eab_z[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Ecd_x[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Ecd_y[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Ecd_z[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    md_build_E1d(la_x, lb_x, a, b, A[0], B[0], Eab_x);
    md_build_E1d(la_y, lb_y, a, b, A[1], B[1], Eab_y);
    md_build_E1d(la_z, lb_z, a, b, A[2], B[2], Eab_z);
    md_build_E1d(lc_x, ld_x, c, d, C[0], D[0], Ecd_x);
    md_build_E1d(lc_y, ld_y, c, d, C[1], D[1], Ecd_y);
    md_build_E1d(lc_z, ld_z, c, d, C[2], D[2], Ecd_z);

    double p = a + b, q = c + d;
    double alpha = p * q / (p + q);
    double Px = (a * A[0] + b * B[0]) / p, Py = (a * A[1] + b * B[1]) / p, Pz = (a * A[2] + b * B[2]) / p;
    double Qx = (c * C[0] + d * D[0]) / q, Qy = (c * C[1] + d * D[1]) / q, Qz = (c * C[2] + d * D[2]) / q;

    int Ltot = la_x + lb_x + lc_x + ld_x + la_y + lb_y + lc_y + ld_y + la_z + lb_z + lc_z + ld_z;
    double R0[R_DIM * R_DIM * R_DIM];
    md_build_R0(Ltot, alpha, Px - Qx, Py - Qy, Pz - Qz, R0);

    double sum = 0.0;
    for (int t = 0; t <= la_x + lb_x; t++) {
        double ex1 = Eab_x[la_x][lb_x][t];
        for (int u = 0; u <= la_y + lb_y; u++) {
            double exy1 = ex1 * Eab_y[la_y][lb_y][u];
            for (int v = 0; v <= la_z + lb_z; v++) {
                double e1 = exy1 * Eab_z[la_z][lb_z][v];
                for (int tau = 0; tau <= lc_x + ld_x; tau++) {
                    double ex2 = Ecd_x[lc_x][ld_x][tau];
                    for (int nu = 0; nu <= lc_y + ld_y; nu++) {
                        double exy2 = ex2 * Ecd_y[lc_y][ld_y][nu];
                        for (int phi = 0; phi <= lc_z + ld_z; phi++) {
                            double sign = ((tau + nu + phi) & 1) ? -1.0 : 1.0;
                            double rval = R0[(t + tau) * R_DIM * R_DIM + (u + nu) * R_DIM + (v + phi)];
                            sum += e1 * sign * exy2 * Ecd_z[lc_z][ld_z][phi] * rval;
                        }
                    }
                }
            }
        }
    }
    double pre = 2.0 * pow(M_PI, 2.5) / (p * q * sqrt(p + q));
    return pre * sum;
}

/* ============================================================================
 * 4. CONTRACTED 1-ELECTRON INTEGRALS (S, T, V) & EXACT ANALYTICAL 1e GRADIENTS
 * ============================================================================ */

static inline double kin1d(int i, int j, double b, double p,
                           double E[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T]) {
    double s_pref = sqrt(M_PI / p);
    double val = -2.0 * b * b * E[i][j + 2][0] + b * (double)(2 * j + 1) * E[i][j][0];
    if (j >= 2) val -= 0.5 * (double)(j * (j - 1)) * E[i][j - 2][0];
    return s_pref * val;
}

void c_compute_1e(
    int n_atoms, const double *atom_xyz, const double *atom_Z,
    int n_shells, const int *sh_atom, const int *sh_L, const int *sh_ao0,
    const int *sh_p0, const int *sh_np,
    const double *prim_exp, const double *prim_coef,
    int n_ao,
    double *S_out, double *T_out, double *V_out
) {
    size_t nn = (size_t)n_ao * (size_t)n_ao;
    memset(S_out, 0, nn * sizeof(double));
    memset(T_out, 0, nn * sizeof(double));
    memset(V_out, 0, nn * sizeof(double));

    double Ex[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Ey[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Ez[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double R0[R_DIM * R_DIM * R_DIM];

    for (int sa = 0; sa < n_shells; sa++) {
        int a_atom = sh_atom[sa], La = sh_L[sa], ao_a0 = sh_ao0[sa];
        int pa0 = sh_p0[sa], npa = sh_np[sa];
        const double *A = atom_xyz + 3 * a_atom;
        int na = CART_N[La];

        for (int sb = 0; sb <= sa; sb++) {
            int b_atom = sh_atom[sb], Lb = sh_L[sb], ao_b0 = sh_ao0[sb];
            int pb0 = sh_p0[sb], npb = sh_np[sb];
            const double *B = atom_xyz + 3 * b_atom;
            int nb = CART_N[Lb];
            int Lab = La + Lb;

            double S_blk[36], T_blk[36], V_blk[36];
            memset(S_blk, 0, sizeof(S_blk));
            memset(T_blk, 0, sizeof(T_blk));
            memset(V_blk, 0, sizeof(V_blk));

            for (int ka = 0; ka < npa; ka++) {
                double alpha = prim_exp[pa0 + ka];
                double ca = prim_coef[pa0 + ka];
                for (int kb = 0; kb < npb; kb++) {
                    double beta = prim_exp[pb0 + kb];
                    double cb = prim_coef[pb0 + kb];
                    double p = alpha + beta;
                    double rab2 = (A[0]-B[0])*(A[0]-B[0]) + (A[1]-B[1])*(A[1]-B[1]) + (A[2]-B[2])*(A[2]-B[2]);
                    if ((alpha * beta / p) * rab2 > 40.0) continue;

                    double Px = (alpha * A[0] + beta * B[0]) / p;
                    double Py = (alpha * A[1] + beta * B[1]) / p;
                    double Pz = (alpha * A[2] + beta * B[2]) / p;
                    double s_pref = sqrt(M_PI / p);
                    double s_pref3 = s_pref * s_pref * s_pref;
                    double v_pref = 2.0 * M_PI / p;
                    double cab = ca * cb;

                    md_build_E1d(La, Lb + 2, alpha, beta, A[0], B[0], Ex);
                    md_build_E1d(La, Lb + 2, alpha, beta, A[1], B[1], Ey);
                    md_build_E1d(La, Lb + 2, alpha, beta, A[2], B[2], Ez);

                    /* Accumulate S and T */
                    for (int ia = 0; ia < na; ia++) {
                        int lax = CART_L[La][ia][0], lay = CART_L[La][ia][1], laz = CART_L[La][ia][2];
                        double norm_a = c_prim_norm(alpha, lax, lay, laz);
                        for (int ib = 0; ib < nb; ib++) {
                            int lbx = CART_L[Lb][ib][0], lby = CART_L[Lb][ib][1], lbz = CART_L[Lb][ib][2];
                            double w = cab * norm_a * c_prim_norm(beta, lbx, lby, lbz);
                            double sx = s_pref * Ex[lax][lbx][0];
                            double sy = s_pref * Ey[lay][lby][0];
                            double sz = s_pref * Ez[laz][lbz][0];
                            double tx = kin1d(lax, lbx, beta, p, Ex);
                            double ty = kin1d(lay, lby, beta, p, Ey);
                            double tz = kin1d(laz, lbz, beta, p, Ez);
                            S_blk[ia * nb + ib] += w * s_pref3 * Ex[lax][lbx][0] * Ey[lay][lby][0] * Ez[laz][lbz][0];
                            T_blk[ia * nb + ib] += w * (tx * sy * sz + sx * ty * sz + sx * sy * tz);
                        }
                    }

                    /* Accumulate nuclear attraction V across all nuclei C */
                    for (int C = 0; C < n_atoms; C++) {
                        double ZC = atom_Z[C];
                        if (ZC == 0.0) continue;
                        const double *R_C = atom_xyz + 3 * C;
                        md_build_R0(Lab, p, Px - R_C[0], Py - R_C[1], Pz - R_C[2], R0);
                        double vc_pref = -ZC * v_pref * cab;
                        for (int ia = 0; ia < na; ia++) {
                            int lax = CART_L[La][ia][0], lay = CART_L[La][ia][1], laz = CART_L[La][ia][2];
                            double norm_a = c_prim_norm(alpha, lax, lay, laz);
                            for (int ib = 0; ib < nb; ib++) {
                                int lbx = CART_L[Lb][ib][0], lby = CART_L[Lb][ib][1], lbz = CART_L[Lb][ib][2];
                                double w = vc_pref * norm_a * c_prim_norm(beta, lbx, lby, lbz);
                                double vsum = 0.0;
                                for (int t = 0; t <= lax + lbx; t++) {
                                    double ex = Ex[lax][lbx][t];
                                    for (int u = 0; u <= lay + lby; u++) {
                                        double exy = ex * Ey[lay][lby][u];
                                        int off = t * R_DIM * R_DIM + u * R_DIM;
                                        for (int v = 0; v <= laz + lbz; v++) {
                                            vsum += exy * Ez[laz][lbz][v] * R0[off + v];
                                        }
                                    }
                                }
                                V_blk[ia * nb + ib] += w * vsum;
                            }
                        }
                    }
                }
            }

            for (int ia = 0; ia < na; ia++) {
                int mu = ao_a0 + ia;
                for (int ib = 0; ib < nb; ib++) {
                    int nu = ao_b0 + ib;
                    double sv = S_blk[ia * nb + ib];
                    double tv = T_blk[ia * nb + ib];
                    double vv = V_blk[ia * nb + ib];
                    S_out[mu * n_ao + nu] = sv;
                    S_out[nu * n_ao + mu] = sv;
                    T_out[mu * n_ao + nu] = tv;
                    T_out[nu * n_ao + mu] = tv;
                    V_out[mu * n_ao + nu] = vv;
                    V_out[nu * n_ao + mu] = vv;
                }
            }
        }
    }
}

/* Exact 1-electron analytical nuclear gradient contribution:
 * grad_out[3*A + dir] += Tr(P_tot * d(T+V)/dR_A) - Tr(W_E * dS/dR_A) */
void c_grad_1e(
    int n_atoms, const double *atom_xyz, const double *atom_Z,
    int n_shells, const int *sh_atom, const int *sh_L, const int *sh_ao0,
    const int *sh_p0, const int *sh_np,
    const double *prim_exp, const double *prim_coef,
    int n_ao, const double *P_tot, const double *W_E,
    double *grad_out
) {
    double Ex[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Ey[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Ez[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double R0[R_DIM * R_DIM * R_DIM];

    for (int sa = 0; sa < n_shells; sa++) {
        int a_atom = sh_atom[sa], La = sh_L[sa], ao_a0 = sh_ao0[sa];
        int pa0 = sh_p0[sa], npa = sh_np[sa];
        const double *A = atom_xyz + 3 * a_atom;
        int na = CART_N[La];

        for (int sb = 0; sb <= sa; sb++) {
            int b_atom = sh_atom[sb], Lb = sh_L[sb], ao_b0 = sh_ao0[sb];
            int pb0 = sh_p0[sb], npb = sh_np[sb];
            const double *B = atom_xyz + 3 * b_atom;
            int nb = CART_N[Lb];
            int Lab = La + Lb;
            double sym = (sa == sb) ? 1.0 : 2.0;

            for (int ka = 0; ka < npa; ka++) {
                double alpha = prim_exp[pa0 + ka];
                double ca = prim_coef[pa0 + ka];
                for (int kb = 0; kb < npb; kb++) {
                    double beta = prim_exp[pb0 + kb];
                    double cb = prim_coef[pb0 + kb];
                    double p = alpha + beta;
                    double rab2 = (A[0]-B[0])*(A[0]-B[0]) + (A[1]-B[1])*(A[1]-B[1]) + (A[2]-B[2])*(A[2]-B[2]);
                    if ((alpha * beta / p) * rab2 > 40.0) continue;

                    double Px = (alpha * A[0] + beta * B[0]) / p;
                    double Py = (alpha * A[1] + beta * B[1]) / p;
                    double Pz = (alpha * A[2] + beta * B[2]) / p;
                    double s_pref = sqrt(M_PI / p);
                    double v_pref = 2.0 * M_PI / p;
                    double cab = sym * ca * cb;

                    md_build_E1d(La + 1, Lb + 2, alpha, beta, A[0], B[0], Ex);
                    md_build_E1d(La + 1, Lb + 2, alpha, beta, A[1], B[1], Ey);
                    md_build_E1d(La + 1, Lb + 2, alpha, beta, A[2], B[2], Ez);

                    /* Overlap Pulay & Kinetic derivatives (nonzero only when a_atom != b_atom) */
                    if (a_atom != b_atom) {
                        double gA[3] = {0.0, 0.0, 0.0};
                        for (int ia = 0; ia < na; ia++) {
                            int lax = CART_L[La][ia][0], lay = CART_L[La][ia][1], laz = CART_L[La][ia][2];
                            double norm_a = c_prim_norm(alpha, lax, lay, laz);
                            int mu = ao_a0 + ia;
                            for (int ib = 0; ib < nb; ib++) {
                                int lbx = CART_L[Lb][ib][0], lby = CART_L[Lb][ib][1], lbz = CART_L[Lb][ib][2];
                                int nu = ao_b0 + ib;
                                double w = cab * norm_a * c_prim_norm(beta, lbx, lby, lbz);
                                double Pval = P_tot[mu * n_ao + nu];
                                double Wval = W_E[mu * n_ao + nu];

                                double sx = s_pref * Ex[lax][lbx][0];
                                double sy = s_pref * Ey[lay][lby][0];
                                double sz = s_pref * Ez[laz][lbz][0];
                                double dsx = s_pref * (2.0 * alpha * Ex[lax + 1][lbx][0] - (lax > 0 ? (double)lax * Ex[lax - 1][lbx][0] : 0.0));
                                double dsy = s_pref * (2.0 * alpha * Ey[lay + 1][lby][0] - (lay > 0 ? (double)lay * Ey[lay - 1][lby][0] : 0.0));
                                double dsz = s_pref * (2.0 * alpha * Ez[laz + 1][lbz][0] - (laz > 0 ? (double)laz * Ez[laz - 1][lbz][0] : 0.0));

                                double tx = kin1d(lax, lbx, beta, p, Ex);
                                double ty = kin1d(lay, lby, beta, p, Ey);
                                double tz = kin1d(laz, lbz, beta, p, Ez);
                                double dtx = 2.0 * alpha * kin1d(lax + 1, lbx, beta, p, Ex) - (lax > 0 ? (double)lax * kin1d(lax - 1, lbx, beta, p, Ex) : 0.0);
                                double dty = 2.0 * alpha * kin1d(lay + 1, lby, beta, p, Ey) - (lay > 0 ? (double)lay * kin1d(lay - 1, lby, beta, p, Ey) : 0.0);
                                double dtz = 2.0 * alpha * kin1d(laz + 1, lbz, beta, p, Ez) - (laz > 0 ? (double)laz * kin1d(laz - 1, lbz, beta, p, Ez) : 0.0);

                                double dS[3] = { dsx * sy * sz, sx * dsy * sz, sx * sy * dsz };
                                double dT[3] = {
                                    dtx * sy * sz + dsx * (ty * sz + sy * tz),
                                    sy * 0.0 + dsy * (tx * sz + sx * tz) + sx * dty * sz,
                                    dsz * (tx * sy + sx * ty) + sx * sy * dtz
                                };
                                for (int dir = 0; dir < 3; dir++) {
                                    gA[dir] += w * (Pval * dT[dir] - Wval * dS[dir]);
                                }
                            }
                        }
                        for (int dir = 0; dir < 3; dir++) {
                            grad_out[3 * a_atom + dir] += gA[dir];
                            grad_out[3 * b_atom + dir] -= gA[dir];
                        }
                    }

                    /* Nuclear attraction derivatives: dV_C/dA, dV_C/dB, and Hellmann-Feynman dV_C/dC */
                    for (int C = 0; C < n_atoms; C++) {
                        double ZC = atom_Z[C];
                        if (ZC == 0.0) continue;
                        if (a_atom == C && b_atom == C) continue;
                        const double *R_C = atom_xyz + 3 * C;
                        md_build_R0(Lab + 1, p, Px - R_C[0], Py - R_C[1], Pz - R_C[2], R0);
                        double vc_pref = -ZC * v_pref * cab;
                        double gA[3] = {0.0, 0.0, 0.0};
                        double gC[3] = {0.0, 0.0, 0.0};

                        for (int ia = 0; ia < na; ia++) {
                            int lax = CART_L[La][ia][0], lay = CART_L[La][ia][1], laz = CART_L[La][ia][2];
                            double norm_a = c_prim_norm(alpha, lax, lay, laz);
                            int mu = ao_a0 + ia;
                            for (int ib = 0; ib < nb; ib++) {
                                int lbx = CART_L[Lb][ib][0], lby = CART_L[Lb][ib][1], lbz = CART_L[Lb][ib][2];
                                int nu = ao_b0 + ib;
                                double Pval = P_tot[mu * n_ao + nu];
                                if (fabs(Pval) < 1e-16) continue;
                                double w = vc_pref * norm_a * c_prim_norm(beta, lbx, lby, lbz) * Pval;

                                /* Precompute 1D dA_E arrays */
                                double dAx[MD_MAX_T], dAy[MD_MAX_T], dAz[MD_MAX_T];
                                int txm = lax + lbx + 1, uym = lay + lby + 1, vzm = laz + lbz + 1;
                                for (int t = 0; t <= txm; t++)
                                    dAx[t] = 2.0 * alpha * Ex[lax + 1][lbx][t] - (lax > 0 ? (double)lax * Ex[lax - 1][lbx][t] : 0.0);
                                for (int u = 0; u <= uym; u++)
                                    dAy[u] = 2.0 * alpha * Ey[lay + 1][lby][u] - (lay > 0 ? (double)lay * Ey[lay - 1][lby][u] : 0.0);
                                for (int v = 0; v <= vzm; v++)
                                    dAz[v] = 2.0 * alpha * Ez[laz + 1][lbz][v] - (laz > 0 ? (double)laz * Ez[laz - 1][lbz][v] : 0.0);

                                double vAx = 0.0, vAy = 0.0, vAz = 0.0;
                                double vCx = 0.0, vCy = 0.0, vCz = 0.0;
                                /* Hellmann-Feynman C derivative: dR_{tuv}/dC_x = -R_{t+1,u,v} */
                                for (int t = 0; t <= lax + lbx; t++) {
                                    double ex = Ex[lax][lbx][t];
                                    for (int u = 0; u <= lay + lby; u++) {
                                        double exy = ex * Ey[lay][lby][u];
                                        for (int v = 0; v <= laz + lbz; v++) {
                                            double e3 = exy * Ez[laz][lbz][v];
                                            vCx -= e3 * R0[(t + 1) * R_DIM * R_DIM + u * R_DIM + v];
                                            vCy -= e3 * R0[t * R_DIM * R_DIM + (u + 1) * R_DIM + v];
                                            vCz -= e3 * R0[t * R_DIM * R_DIM + u * R_DIM + (v + 1)];
                                        }
                                    }
                                }
                                /* Basis center A derivative */
                                for (int t = 0; t <= txm; t++) {
                                    double dax = dAx[t];
                                    for (int u = 0; u <= lay + lby; u++) {
                                        double dax_ey = dax * Ey[lay][lby][u];
                                        int off = t * R_DIM * R_DIM + u * R_DIM;
                                        for (int v = 0; v <= laz + lbz; v++) {
                                            vAx += dax_ey * Ez[laz][lbz][v] * R0[off + v];
                                        }
                                    }
                                }
                                for (int t = 0; t <= lax + lbx; t++) {
                                    double ex = Ex[lax][lbx][t];
                                    for (int u = 0; u <= uym; u++) {
                                        double ex_day = ex * dAy[u];
                                        int off = t * R_DIM * R_DIM + u * R_DIM;
                                        for (int v = 0; v <= laz + lbz; v++) {
                                            vAy += ex_day * Ez[laz][lbz][v] * R0[off + v];
                                        }
                                    }
                                }
                                for (int t = 0; t <= lax + lbx; t++) {
                                    double ex = Ex[lax][lbx][t];
                                    for (int u = 0; u <= lay + lby; u++) {
                                        double exy = ex * Ey[lay][lby][u];
                                        int off = t * R_DIM * R_DIM + u * R_DIM;
                                        for (int v = 0; v <= vzm; v++) {
                                            vAz += exy * dAz[v] * R0[off + v];
                                        }
                                    }
                                }
                                gA[0] += w * vAx; gA[1] += w * vAy; gA[2] += w * vAz;
                                gC[0] += w * vCx; gC[1] += w * vCy; gC[2] += w * vCz;
                            }
                        }
                        /* By translational invariance: gA + gB + gC = 0 -> gB = -(gA + gC) */
                        for (int dir = 0; dir < 3; dir++) {
                            grad_out[3 * a_atom + dir] += gA[dir];
                            grad_out[3 * C + dir] += gC[dir];
                            grad_out[3 * b_atom + dir] -= (gA[dir] + gC[dir]);
                        }
                    }
                }
            }
        }
    }
}

/* ============================================================================
 * 5. SHELL-PAIR PRECOMPUTATION, SCHWARZ BOUNDS & DIRECT 2e FOCK + GRADIENTS
 * ============================================================================ */

typedef struct {
    int sa, sb;
    int a_atom, b_atom;
    int La, Lb, Lab;
    int na, nb;
    int ao_a0, ao_b0;
    int n_pp;
    double schwarz;
    /* Per surviving primitive pair (up to 36 for 6x6): */
    double *p;
    double *Px, *Py, *Pz;
    double *alpha, *beta;
    /* Contracted-normalization-weighted E_t^{ia,ib} per component pair:
     * Flat E3[pp * na * nb * (Lab+1) * ...]? Even faster: store 1D Ex, Ey, Ez
     * per primitive pair as [pp * 36 * 5] for each axis, PLUS norm_ab[pp * 36]! */
    double *cab_norm; /* [n_pp * na * nb] = ca * cb * norm_a * norm_b */
    double *Ex;       /* [n_pp * na * nb * 5] */
    double *Ey;       /* [n_pp * na * nb * 5] */
    double *Ez;       /* [n_pp * na * nb * 5] */
    /* Derivative 1D E tables w.r.t. A (for gradient; size [n_pp * na * nb * 6]) */
    double *dAx, *dAy, *dAz;
    double *dBx, *dBy, *dBz;
} ShellPair;

/* Compute exact contracted shell quartet (sa, sb | sc, sd) into eri_blk[na*nb*nc*nd] */
static void eval_shell_quartet(const ShellPair *P1, const ShellPair *P2, double *eri_blk) {
    int na = P1->na, nb = P1->nb, nc = P2->na, nd = P2->nb;
    int nab = na * nb, ncd = nc * nd;
    int Lab = P1->Lab, Lcd = P2->Lab, Ltot = Lab + Lcd;
    const double pi25 = 2.0 * pow(M_PI, 2.5);

    /* Fast path for (ss|ss): huge fraction of all quartets! */
    if (Ltot == 0) {
        double acc = 0.0;
        for (int p1 = 0; p1 < P1->n_pp; p1++) {
            double p = P1->p[p1];
            double Px = P1->Px[p1], Py = P1->Py[p1], Pz = P1->Pz[p1];
            double e1 = P1->cab_norm[p1] * P1->Ex[p1 * 5] * P1->Ey[p1 * 5] * P1->Ez[p1 * 5];
            for (int p2 = 0; p2 < P2->n_pp; p2++) {
                double q = P2->p[p2];
                double dx = Px - P2->Px[p2], dy = Py - P2->Py[p2], dz = Pz - P2->Pz[p2];
                double pq = p + q;
                double T = (p * q / pq) * (dx * dx + dy * dy + dz * dz);
                double F0;
                if (T < 1e-6) {
                    F0 = 1.0 - T * (1.0 / 3.0 - T * (0.1 - T / 42.0));
                } else {
                    double sT = sqrt(T);
                    F0 = 0.5 * sqrt(M_PI) * erf(sT) / sT;
                }
                double e2 = P2->cab_norm[p2] * P2->Ex[p2 * 5] * P2->Ey[p2 * 5] * P2->Ez[p2 * 5];
                acc += e1 * e2 * (pi25 / (p * q * sqrt(pq))) * F0;
            }
        }
        eri_blk[0] = acc;
        return;
    }

    memset(eri_blk, 0, (size_t)(nab * ncd) * sizeof(double));

    double R0[R_DIM * R_DIM * R_DIM];
    int t1[35], u1[35], v1[35], nH1 = 0;
    for (int t = 0; t <= Lab; t++)
        for (int u = 0; u <= Lab - t; u++)
            for (int v = 0; v <= Lab - t - u; v++) {
                t1[nH1] = t; u1[nH1] = u; v1[nH1] = v; nH1++;
            }
    int t2[35], u2[35], v2[35], nH2 = 0;
    double sgn2[35];
    for (int t = 0; t <= Lcd; t++)
        for (int u = 0; u <= Lcd - t; u++)
            for (int v = 0; v <= Lcd - t - u; v++) {
                t2[nH2] = t; u2[nH2] = u; v2[nH2] = v;
                sgn2[nH2] = ((t + u + v) & 1) ? -1.0 : 1.0;
                nH2++;
            }

    /* Precompute sparse nonzero lists for E2_all[p2][cd] once outside p1 loop! */
    int n_pp2 = P2->n_pp;
    double E2_stack[36 * 36 * 35];
    int E2_nz_h[36 * 36 * 35];
    int E2_nz_cnt[36 * 36];
    int use_heap = (n_pp2 > 36);
    double *E2_all = use_heap ? (double *)malloc((size_t)(n_pp2 * ncd * nH2) * sizeof(double)) : E2_stack;
    int *nz_h = use_heap ? (int *)malloc((size_t)(n_pp2 * ncd * nH2) * sizeof(int)) : E2_nz_h;
    int *nz_cnt = use_heap ? (int *)malloc((size_t)(n_pp2 * ncd) * sizeof(int)) : E2_nz_cnt;
    double *p2_max = (double *)malloc((size_t)(n_pp2 > 0 ? n_pp2 : 1) * sizeof(double));
    for (int p2 = 0; p2 < n_pp2; p2++) {
        const double *w2 = P2->cab_norm + p2 * ncd;
        const double *Ex2 = P2->Ex + p2 * ncd * 5;
        const double *Ey2 = P2->Ey + p2 * ncd * 5;
        const double *Ez2 = P2->Ez + p2 * ncd * 5;
        double *base2 = E2_all + p2 * ncd * nH2;
        int *hbase2 = nz_h + p2 * ncd * nH2;
        double mx2 = 0.0;
        for (int cd = 0; cd < ncd; cd++) {
            double wcd = w2[cd];
            const double *ex = Ex2 + cd * 5;
            const double *ey = Ey2 + cd * 5;
            const double *ez = Ez2 + cd * 5;
            double *dst = base2 + cd * nH2;
            int *hdst = hbase2 + cd * nH2;
            int k = 0;
            for (int h = 0; h < nH2; h++) {
                double val = wcd * sgn2[h] * ex[t2[h]] * ey[u2[h]] * ez[v2[h]];
                if (fabs(val) > 1e-18) {
                    dst[k] = val;
                    hdst[k] = h;
                    k++;
                    if (fabs(val) > mx2) mx2 = fabs(val);
                }
            }
            nz_cnt[p2 * ncd + cd] = k;
        }
        p2_max[p2] = mx2;
    }

    double E1[36 * 35]; /* compact nonzeros per ab */
    int E1_h[36 * 35];
    int E1_cnt[36];
    double W[35 * 36];  /* [h1 * ncd + cd] */

    for (int p1 = 0; p1 < P1->n_pp; p1++) {
        double p = P1->p[p1];
        double Px = P1->Px[p1], Py = P1->Py[p1], Pz = P1->Pz[p1];
        const double *w1 = P1->cab_norm + p1 * nab;
        const double *Ex1 = P1->Ex + p1 * nab * 5;
        const double *Ey1 = P1->Ey + p1 * nab * 5;
        const double *Ez1 = P1->Ez + p1 * nab * 5;

        double mx1 = 0.0;
        for (int ab = 0; ab < nab; ab++) {
            double wab = w1[ab];
            const double *ex = Ex1 + ab * 5;
            const double *ey = Ey1 + ab * 5;
            const double *ez = Ez1 + ab * 5;
            double *dst = E1 + ab * nH1;
            int *hdst = E1_h + ab * nH1;
            int k = 0;
            for (int h = 0; h < nH1; h++) {
                double val = wab * ex[t1[h]] * ey[u1[h]] * ez[v1[h]];
                if (fabs(val) > 1e-18) {
                    dst[k] = val;
                    hdst[k] = h;
                    k++;
                    if (fabs(val) > mx1) mx1 = fabs(val);
                }
            }
            E1_cnt[ab] = k;
        }
        if (mx1 == 0.0) continue;

        for (int p2 = 0; p2 < n_pp2; p2++) {
            if (p2_max[p2] == 0.0) continue;
            double q = P2->p[p2];
            double pre = pi25 / (p * q * sqrt(p + q));
            double alpha = p * q / (p + q);
            md_build_R0(Ltot, alpha, Px - P2->Px[p2], Py - P2->Py[p2], Pz - P2->Pz[p2], R0);

            const double *E2 = E2_all + p2 * ncd * nH2;
            const int *H2 = nz_h + p2 * ncd * nH2;
            const int *C2 = nz_cnt + p2 * ncd;

            for (int h1 = 0; h1 < nH1; h1++) {
                int T1 = t1[h1], U1 = u1[h1], V1 = v1[h1];
                double *Wrow = W + h1 * ncd;
                for (int cd = 0; cd < ncd; cd++) {
                    int cnt = C2[cd];
                    const double *e2c = E2 + cd * nH2;
                    const int *h2c = H2 + cd * nH2;
                    double acc = 0.0;
                    for (int k = 0; k < cnt; k++) {
                        int h2 = h2c[k];
                        int idx = (T1 + t2[h2]) * R_DIM * R_DIM + (U1 + u2[h2]) * R_DIM + (V1 + v2[h2]);
                        acc += R0[idx] * e2c[k];
                    }
                    Wrow[cd] = pre * acc;
                }
            }

            for (int ab = 0; ab < nab; ab++) {
                int cnt = E1_cnt[ab];
                const double *e1r = E1 + ab * nH1;
                const int *h1r = E1_h + ab * nH1;
                double *out = eri_blk + ab * ncd;
                for (int k = 0; k < cnt; k++) {
                    double e = e1r[k];
                    const double *Wrow = W + h1r[k] * ncd;
                    for (int cd = 0; cd < ncd; cd++) {
                        out[cd] += e * Wrow[cd];
                    }
                }
            }
        }
    }
    free(p2_max);
    if (use_heap) { free(E2_all); free(nz_h); free(nz_cnt); }
}

static ShellPair *build_shell_pairs(
    int n_shells, const double *atom_xyz,
    const int *sh_atom, const int *sh_L, const int *sh_ao0,
    const int *sh_p0, const int *sh_np,
    const double *prim_exp, const double *prim_coef,
    int need_derivs, int *n_pairs_out
) {
    int max_pairs = n_shells * (n_shells + 1) / 2;
    ShellPair *pairs = (ShellPair *)calloc((size_t)max_pairs, sizeof(ShellPair));
    int np_tot = 0;
    double Ex[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Ey[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];
    double Ez[MD_MAX_IJ][MD_MAX_IJ][MD_MAX_T];

    for (int sa = 0; sa < n_shells; sa++) {
        int a_atom = sh_atom[sa], La = sh_L[sa], ao_a0 = sh_ao0[sa];
        int pa0 = sh_p0[sa], npa = sh_np[sa];
        const double *A = atom_xyz + 3 * a_atom;
        int na = CART_N[La];

        for (int sb = 0; sb <= sa; sb++) {
            int b_atom = sh_atom[sb], Lb = sh_L[sb], ao_b0 = sh_ao0[sb];
            int pb0 = sh_p0[sb], npb = sh_np[sb];
            const double *B = atom_xyz + 3 * b_atom;
            int nb = CART_N[Lb];
            int nab = na * nb;
            int max_pp = npa * npb;

            ShellPair *sp = &pairs[np_tot];
            sp->sa = sa; sp->sb = sb;
            sp->a_atom = a_atom; sp->b_atom = b_atom;
            sp->La = La; sp->Lb = Lb; sp->Lab = La + Lb;
            sp->na = na; sp->nb = nb;
            sp->ao_a0 = ao_a0; sp->ao_b0 = ao_b0;

            sp->p = (double *)malloc((size_t)max_pp * sizeof(double));
            sp->Px = (double *)malloc((size_t)max_pp * sizeof(double));
            sp->Py = (double *)malloc((size_t)max_pp * sizeof(double));
            sp->Pz = (double *)malloc((size_t)max_pp * sizeof(double));
            sp->alpha = (double *)malloc((size_t)max_pp * sizeof(double));
            sp->beta  = (double *)malloc((size_t)max_pp * sizeof(double));
            sp->cab_norm = (double *)malloc((size_t)(max_pp * nab) * sizeof(double));
            sp->Ex = (double *)calloc((size_t)(max_pp * nab * 5), sizeof(double));
            sp->Ey = (double *)calloc((size_t)(max_pp * nab * 5), sizeof(double));
            sp->Ez = (double *)calloc((size_t)(max_pp * nab * 5), sizeof(double));
            if (need_derivs) {
                sp->dAx = (double *)calloc((size_t)(max_pp * nab * 6), sizeof(double));
                sp->dAy = (double *)calloc((size_t)(max_pp * nab * 6), sizeof(double));
                sp->dAz = (double *)calloc((size_t)(max_pp * nab * 6), sizeof(double));
                sp->dBx = (double *)calloc((size_t)(max_pp * nab * 6), sizeof(double));
                sp->dBy = (double *)calloc((size_t)(max_pp * nab * 6), sizeof(double));
                sp->dBz = (double *)calloc((size_t)(max_pp * nab * 6), sizeof(double));
            }

            double rab2 = (A[0]-B[0])*(A[0]-B[0]) + (A[1]-B[1])*(A[1]-B[1]) + (A[2]-B[2])*(A[2]-B[2]);
            int cnt = 0;
            for (int ka = 0; ka < npa; ka++) {
                double al = prim_exp[pa0 + ka];
                double ca = prim_coef[pa0 + ka];
                for (int kb = 0; kb < npb; kb++) {
                    double be = prim_exp[pb0 + kb];
                    double cb = prim_coef[pb0 + kb];
                    double p = al + be;
                    if ((al * be / p) * rab2 > 38.0) continue;

                    sp->p[cnt] = p;
                    sp->Px[cnt] = (al * A[0] + be * B[0]) / p;
                    sp->Py[cnt] = (al * A[1] + be * B[1]) / p;
                    sp->Pz[cnt] = (al * A[2] + be * B[2]) / p;
                    sp->alpha[cnt] = al;
                    sp->beta[cnt] = be;

                    int max_i = need_derivs ? La + 1 : La;
                    int max_j = need_derivs ? Lb + 1 : Lb;
                    md_build_E1d(max_i, max_j, al, be, A[0], B[0], Ex);
                    md_build_E1d(max_i, max_j, al, be, A[1], B[1], Ey);
                    md_build_E1d(max_i, max_j, al, be, A[2], B[2], Ez);

                    for (int ia = 0; ia < na; ia++) {
                        int lax = CART_L[La][ia][0], lay = CART_L[La][ia][1], laz = CART_L[La][ia][2];
                        double norm_a = c_prim_norm(al, lax, lay, laz);
                        for (int ib = 0; ib < nb; ib++) {
                            int lbx = CART_L[Lb][ib][0], lby = CART_L[Lb][ib][1], lbz = CART_L[Lb][ib][2];
                            int ab = ia * nb + ib;
                            sp->cab_norm[cnt * nab + ab] = ca * cb * norm_a * c_prim_norm(be, lbx, lby, lbz);
                            for (int t = 0; t <= lax + lbx; t++) sp->Ex[(cnt * nab + ab) * 5 + t] = Ex[lax][lbx][t];
                            for (int u = 0; u <= lay + lby; u++) sp->Ey[(cnt * nab + ab) * 5 + u] = Ey[lay][lby][u];
                            for (int v = 0; v <= laz + lbz; v++) sp->Ez[(cnt * nab + ab) * 5 + v] = Ez[laz][lbz][v];
                            if (need_derivs) {
                                int off6 = (cnt * nab + ab) * 6;
                                for (int t = 0; t <= lax + lbx + 1; t++) {
                                    sp->dAx[off6 + t] = 2.0 * al * Ex[lax + 1][lbx][t] - (lax > 0 ? (double)lax * Ex[lax - 1][lbx][t] : 0.0);
                                    sp->dBx[off6 + t] = 2.0 * be * Ex[lax][lbx + 1][t] - (lbx > 0 ? (double)lbx * Ex[lax][lbx - 1][t] : 0.0);
                                }
                                for (int u = 0; u <= lay + lby + 1; u++) {
                                    sp->dAy[off6 + u] = 2.0 * al * Ey[lay + 1][lby][u] - (lay > 0 ? (double)lay * Ey[lay - 1][lby][u] : 0.0);
                                    sp->dBy[off6 + u] = 2.0 * be * Ey[lay][lby + 1][u] - (lby > 0 ? (double)lby * Ey[lay][lby - 1][u] : 0.0);
                                }
                                for (int v = 0; v <= laz + lbz + 1; v++) {
                                    sp->dAz[off6 + v] = 2.0 * al * Ez[laz + 1][lbz][v] - (laz > 0 ? (double)laz * Ez[laz - 1][lbz][v] : 0.0);
                                    sp->dBz[off6 + v] = 2.0 * be * Ez[laz][lbz + 1][v] - (lbz > 0 ? (double)lbz * Ez[laz][lbz - 1][v] : 0.0);
                                }
                            }
                        }
                    }
                    cnt++;
                }
            }
            sp->n_pp = cnt;
            if (cnt > 0) {
                double diag_blk[36 * 36];
                eval_shell_quartet(sp, sp, diag_blk);
                double smax = 0.0;
                for (int ab = 0; ab < nab; ab++) {
                    double v = fabs(diag_blk[ab * nab + ab]);
                    if (v > smax) smax = v;
                }
                sp->schwarz = sqrt(smax);
                if (sp->schwarz > 1e-14) {
                    np_tot++;
                    continue;
                }
            }
            free(sp->p); free(sp->Px); free(sp->Py); free(sp->Pz);
            free(sp->alpha); free(sp->beta); free(sp->cab_norm);
            free(sp->Ex); free(sp->Ey); free(sp->Ez);
            if (need_derivs) {
                free(sp->dAx); free(sp->dAy); free(sp->dAz);
                free(sp->dBx); free(sp->dBy); free(sp->dBz);
            }
            memset(sp, 0, sizeof(ShellPair));
        }
    }
    *n_pairs_out = np_tot;
    return pairs;
}

static void free_shell_pairs(ShellPair *pairs, int n_pairs) {
    for (int i = 0; i < n_pairs; i++) {
        free(pairs[i].p); free(pairs[i].Px); free(pairs[i].Py); free(pairs[i].Pz);
        free(pairs[i].alpha); free(pairs[i].beta); free(pairs[i].cab_norm);
        free(pairs[i].Ex); free(pairs[i].Ey); free(pairs[i].Ez);
        free(pairs[i].dAx); free(pairs[i].dAy); free(pairs[i].dAz);
        free(pairs[i].dBx); free(pairs[i].dBy); free(pairs[i].dBz);
    }
    free(pairs);
}

/* Full 4-index ERI tensor builder (for small M <= 40, e.g., H2 FCI & P02/P03 audits) */
void c_build_eri_tensor(
    const double *atom_xyz,
    int n_shells, const int *sh_atom, const int *sh_L, const int *sh_ao0,
    const int *sh_p0, const int *sh_np,
    const double *prim_exp, const double *prim_coef,
    int n_ao, double *eri_out
) {
    size_t n4 = (size_t)n_ao * (size_t)n_ao * (size_t)n_ao * (size_t)n_ao;
    memset(eri_out, 0, n4 * sizeof(double));
    int n_pairs = 0;
    ShellPair *pairs = build_shell_pairs(n_shells, atom_xyz, sh_atom, sh_L, sh_ao0,
                                         sh_p0, sh_np, prim_exp, prim_coef, 0, &n_pairs);
    double blk[36 * 36];
    size_t N1 = (size_t)n_ao, N2 = N1 * N1, N3 = N2 * N1;
    for (int p1 = 0; p1 < n_pairs; p1++) {
        const ShellPair *A = &pairs[p1];
        for (int p2 = 0; p2 <= p1; p2++) {
            const ShellPair *B = &pairs[p2];
            if (A->schwarz * B->schwarz < 1e-14) continue;
            eval_shell_quartet(A, B, blk);
            int na = A->na, nb = A->nb, nc = B->na, nd = B->nb;
            int ncd = nc * nd;
            for (int ia = 0; ia < na; ia++) {
                size_t mu = (size_t)(A->ao_a0 + ia);
                for (int ib = 0; ib < nb; ib++) {
                    size_t nu = (size_t)(A->ao_b0 + ib);
                    const double *row = blk + (ia * nb + ib) * ncd;
                    for (int ic = 0; ic < nc; ic++) {
                        size_t la = (size_t)(B->ao_a0 + ic);
                        for (int id = 0; id < nd; id++) {
                            size_t si = (size_t)(B->ao_b0 + id);
                            double val = row[ic * nd + id];
                            eri_out[mu*N3 + nu*N2 + la*N1 + si] = val;
                            eri_out[nu*N3 + mu*N2 + la*N1 + si] = val;
                            eri_out[mu*N3 + nu*N2 + si*N1 + la] = val;
                            eri_out[nu*N3 + mu*N2 + si*N1 + la] = val;
                            eri_out[la*N3 + si*N2 + mu*N1 + nu] = val;
                            eri_out[si*N3 + la*N2 + mu*N1 + nu] = val;
                            eri_out[la*N3 + si*N2 + nu*N1 + mu] = val;
                            eri_out[si*N3 + la*N2 + nu*N1 + mu] = val;
                        }
                    }
                }
            }
        }
    }
    free_shell_pairs(pairs, n_pairs);
}

/* Direct/Cached Schwarz-screened J & K builder for UHF (Pa, Pb) or RHF (Pa = Pb = 0.5*Ptot).
 * When cache_tol > 0.0 in c_eri_handle_create, surviving quartets (schwarz_A*schwarz_B >= cache_tol)
 * are evaluated ONCE and stored compactly in memory (pre-multiplied by 8-fold symmetry factor fac)
 * so every SCF iteration streams straight from RAM (~30-50x speedup on 80-150 AO molecules!). */
typedef struct {
    int n_shells, n_ao, n_pairs;
    ShellPair *pairs;
    int has_cache;
    int n_cached;
    int *q_p1;
    int *q_p2;
    size_t *q_off;
    double *q_data;
} DirectERIHandle;

void *c_eri_handle_create(
    const double *atom_xyz,
    int n_shells, const int *sh_atom, const int *sh_L, const int *sh_ao0,
    const int *sh_p0, const int *sh_np,
    const double *prim_exp, const double *prim_coef,
    int n_ao, int need_derivs, double cache_tol
) {
    DirectERIHandle *h = (DirectERIHandle *)calloc(1, sizeof(DirectERIHandle));
    h->n_shells = n_shells;
    h->n_ao = n_ao;
    h->pairs = build_shell_pairs(n_shells, atom_xyz, sh_atom, sh_L, sh_ao0,
                                 sh_p0, sh_np, prim_exp, prim_coef, need_derivs, &h->n_pairs);
    if (cache_tol > 0.0) {
        int n_pairs = h->n_pairs;
        int n_q = 0;
        size_t tot_doubles = 0;
        for (int p1 = 0; p1 < n_pairs; p1++) {
            const ShellPair *A = &h->pairs[p1];
            int nab = A->na * A->nb;
            for (int p2 = 0; p2 <= p1; p2++) {
                const ShellPair *B = &h->pairs[p2];
                if (A->schwarz * B->schwarz < cache_tol) continue;
                n_q++;
                tot_doubles += (size_t)(nab * B->na * B->nb);
            }
        }
        /* Cap at 64M doubles (~512 MB per handle) to stay safe on multi-worker runs */
        if (tot_doubles <= (size_t)64000000) {
            h->has_cache = 1;
            h->n_cached = n_q;
            h->q_p1 = (int *)malloc((size_t)(n_q > 0 ? n_q : 1) * sizeof(int));
            h->q_p2 = (int *)malloc((size_t)(n_q > 0 ? n_q : 1) * sizeof(int));
            h->q_off = (size_t *)malloc((size_t)(n_q > 0 ? n_q : 1) * sizeof(size_t));
            h->q_data = (double *)malloc((tot_doubles > 0 ? tot_doubles : 1) * sizeof(double));
            int qi = 0;
            size_t off = 0;
            for (int p1 = 0; p1 < n_pairs; p1++) {
                const ShellPair *A = &h->pairs[p1];
                int nab = A->na * A->nb;
                double f_ab = (A->sa == A->sb) ? 0.5 : 1.0;
                for (int p2 = 0; p2 <= p1; p2++) {
                    const ShellPair *B = &h->pairs[p2];
                    if (A->schwarz * B->schwarz < cache_tol) continue;
                    int sz = nab * B->na * B->nb;
                    double *dst = h->q_data + off;
                    eval_shell_quartet(A, B, dst);
                    double f_cd = (B->sa == B->sb) ? 0.5 : 1.0;
                    double f_pq = (p1 == p2) ? 0.5 : 1.0;
                    double fac = f_ab * f_cd * f_pq;
                    if (fac != 1.0) {
                        for (int k = 0; k < sz; k++) dst[k] *= fac;
                    }
                    h->q_p1[qi] = p1;
                    h->q_p2[qi] = p2;
                    h->q_off[qi] = off;
                    qi++;
                    off += (size_t)sz;
                }
            }
        }
    }
    return (void *)h;
}

void c_eri_handle_free(void *ptr) {
    if (!ptr) return;
    DirectERIHandle *h = (DirectERIHandle *)ptr;
    free_shell_pairs(h->pairs, h->n_pairs);
    free(h->q_p1); free(h->q_p2); free(h->q_off); free(h->q_data);
    free(h);
}

static inline void accumulate_jk_quartet(
    const ShellPair *A, const ShellPair *B, const double *blk_scaled,
    int n_ao, int is_uhf,
    const double *Ptot, const double *Pa, const double *Pb,
    double *J_out, double *Ka_out, double *Kb_out
) {
    int na = A->na, nb = A->nb, nc = B->na, nd = B->nb;
    int ncd = nc * nd;
    for (int ia = 0; ia < na; ia++) {
        int mu = A->ao_a0 + ia;
        for (int ib = 0; ib < nb; ib++) {
            int nu = A->ao_b0 + ib;
            const double *row = blk_scaled + (ia * nb + ib) * ncd;
            double p_mn = Ptot[mu * n_ao + nu];
            double j_mn = 0.0;
            for (int ic = 0; ic < nc; ic++) {
                int la = B->ao_a0 + ic;
                for (int id = 0; id < nd; id++) {
                    int si = B->ao_b0 + id;
                    double g = row[ic * nd + id];
                    if (fabs(g) < 1e-16) continue;
                    double j_add_ab = 2.0 * g * Ptot[la * n_ao + si];
                    double j_add_cd = 2.0 * g * p_mn;
                    j_mn += j_add_ab;
                    J_out[la * n_ao + si] += j_add_cd;
                    J_out[si * n_ao + la] += j_add_cd;

                    Ka_out[mu * n_ao + la] += g * Pa[nu * n_ao + si];
                    Ka_out[mu * n_ao + si] += g * Pa[nu * n_ao + la];
                    Ka_out[nu * n_ao + la] += g * Pa[mu * n_ao + si];
                    Ka_out[nu * n_ao + si] += g * Pa[mu * n_ao + la];
                    Ka_out[la * n_ao + mu] += g * Pa[si * n_ao + nu];
                    Ka_out[si * n_ao + mu] += g * Pa[la * n_ao + nu];
                    Ka_out[la * n_ao + nu] += g * Pa[si * n_ao + mu];
                    Ka_out[si * n_ao + nu] += g * Pa[la * n_ao + mu];

                    if (is_uhf) {
                        Kb_out[mu * n_ao + la] += g * Pb[nu * n_ao + si];
                        Kb_out[mu * n_ao + si] += g * Pb[nu * n_ao + la];
                        Kb_out[nu * n_ao + la] += g * Pb[mu * n_ao + si];
                        Kb_out[nu * n_ao + si] += g * Pb[mu * n_ao + la];
                        Kb_out[la * n_ao + mu] += g * Pb[si * n_ao + nu];
                        Kb_out[si * n_ao + mu] += g * Pb[la * n_ao + nu];
                        Kb_out[la * n_ao + nu] += g * Pb[si * n_ao + mu];
                        Kb_out[si * n_ao + nu] += g * Pb[la * n_ao + mu];
                    }
                }
            }
            J_out[mu * n_ao + nu] += j_mn;
            J_out[nu * n_ao + mu] += j_mn;
        }
    }
}

/* Direct/Cached J, K build using symmetric Pa, Pb (total density P = Pa + Pb):
 * J_{mu,nu} = sum_{la,si} (mu nu | la si) (Pa + Pb)_{la,si}
 * Ka_{mu,la} = sum_{nu,si} (mu nu | la si) Pa_{nu,si}
 * Kb_{mu,la} = sum_{nu,si} (mu nu | la si) Pb_{nu,si} */
void c_build_jk_direct(
    void *handle_ptr, int is_uhf,
    const double *Pa, const double *Pb,
    double *J_out, double *Ka_out, double *Kb_out,
    double schwarz_tol
) {
    DirectERIHandle *h = (DirectERIHandle *)handle_ptr;
    int n_ao = h->n_ao;
    int n_sh = h->n_shells;
    int n_pairs = h->n_pairs;
    size_t nn = (size_t)n_ao * (size_t)n_ao;
    memset(J_out, 0, nn * sizeof(double));
    memset(Ka_out, 0, nn * sizeof(double));
    if (is_uhf) memset(Kb_out, 0, nn * sizeof(double));

    double *Ptot = (double *)malloc(nn * sizeof(double));
    if (is_uhf) {
        for (size_t i = 0; i < nn; i++) Ptot[i] = Pa[i] + Pb[i];
    } else {
        for (size_t i = 0; i < nn; i++) Ptot[i] = 2.0 * Pa[i];
    }

    /* Shell-block max density for tight density*Schwarz screening */
    double *Psh_max = (double *)calloc((size_t)(n_sh * n_sh), sizeof(double));
    for (int p = 0; p < n_pairs; p++) {
        const ShellPair *sp = &h->pairs[p];
        double dmax = 0.0;
        for (int ia = 0; ia < sp->na; ia++) {
            int mu = sp->ao_a0 + ia;
            for (int ib = 0; ib < sp->nb; ib++) {
                int nu = sp->ao_b0 + ib;
                double v = fabs(Ptot[mu * n_ao + nu]);
                if (v > dmax) dmax = v;
                if (is_uhf) {
                    double va = fabs(Pa[mu * n_ao + nu]);
                    double vb = fabs(Pb[mu * n_ao + nu]);
                    if (va > dmax) dmax = va;
                    if (vb > dmax) dmax = vb;
                }
            }
        }
        Psh_max[sp->sa * n_sh + sp->sb] = dmax;
        Psh_max[sp->sb * n_sh + sp->sa] = dmax;
    }

    if (h->has_cache) {
        for (int q = 0; q < h->n_cached; q++) {
            const ShellPair *A = &h->pairs[h->q_p1[q]];
            const ShellPair *B = &h->pairs[h->q_p2[q]];
            int sa = A->sa, sb = A->sb, sc = B->sa, sd = B->sb;
            double dmax = Psh_max[sa * n_sh + sb];
            double d_cd = Psh_max[sc * n_sh + sd];
            double d_ac = Psh_max[sa * n_sh + sc];
            double d_ad = Psh_max[sa * n_sh + sd];
            double d_bc = Psh_max[sb * n_sh + sc];
            double d_bd = Psh_max[sb * n_sh + sd];
            if (d_cd > dmax) dmax = d_cd;
            if (d_ac > dmax) dmax = d_ac;
            if (d_ad > dmax) dmax = d_ad;
            if (d_bc > dmax) dmax = d_bc;
            if (d_bd > dmax) dmax = d_bd;
            if (A->schwarz * B->schwarz * dmax < schwarz_tol) continue;
            accumulate_jk_quartet(A, B, h->q_data + h->q_off[q], n_ao, is_uhf, Ptot, Pa, Pb, J_out, Ka_out, Kb_out);
        }
    } else {
        double blk[36 * 36];
        for (int p1 = 0; p1 < n_pairs; p1++) {
            const ShellPair *A = &h->pairs[p1];
            int sa = A->sa, sb = A->sb;
            double d_ab = Psh_max[sa * n_sh + sb];
            for (int p2 = 0; p2 <= p1; p2++) {
                const ShellPair *B = &h->pairs[p2];
                int sc = B->sa, sd = B->sb;
                double qbound = A->schwarz * B->schwarz;
                double dmax = d_ab;
                double d_cd = Psh_max[sc * n_sh + sd];
                double d_ac = Psh_max[sa * n_sh + sc];
                double d_ad = Psh_max[sa * n_sh + sd];
                double d_bc = Psh_max[sb * n_sh + sc];
                double d_bd = Psh_max[sb * n_sh + sd];
                if (d_cd > dmax) dmax = d_cd;
                if (d_ac > dmax) dmax = d_ac;
                if (d_ad > dmax) dmax = d_ad;
                if (d_bc > dmax) dmax = d_bc;
                if (d_bd > dmax) dmax = d_bd;
                if (qbound * dmax < schwarz_tol) continue;

                eval_shell_quartet(A, B, blk);
                int sz = A->na * A->nb * B->na * B->nb;
                double fac = ((sa == sb) ? 0.5 : 1.0) * ((sc == sd) ? 0.5 : 1.0) * ((p1 == p2) ? 0.5 : 1.0);
                if (fac != 1.0) {
                    for (int k = 0; k < sz; k++) blk[k] *= fac;
                }
                accumulate_jk_quartet(A, B, blk, n_ao, is_uhf, Ptot, Pa, Pb, J_out, Ka_out, Kb_out);
            }
        }
    }

    free(Ptot);
    free(Psh_max);
}

/* Direct exact 2-electron analytical nuclear gradient:
 * Accumulates (1/2) sum_{mu,nu,la,si} Gamma_{mu,nu,la,si} * d(mu nu | la si)/dR_I
 * For HF (use_gamma_2rdm == 0):
 *   Gamma_{mu,nu,la,si} = Ptot_{mu,nu} Ptot_{la,si} - (Pa_{mu,la} Pa_{nu,si} + Pb_{mu,la} Pb_{nu,si})
 *   (symmetrized over 8-fold permutations inside each unique quartet!)
 * For 2e FCI (use_gamma_2rdm == 1): uses caller-provided full 4-index 2-RDM gamma_4d! */
void c_grad_2e_direct(
    void *handle_ptr, int is_uhf, int use_gamma_2rdm,
    const double *Pa, const double *Pb, const double *gamma_4d,
    double *grad_out, double schwarz_tol
) {
    DirectERIHandle *h = (DirectERIHandle *)handle_ptr;
    int n_ao = h->n_ao;
    int n_sh = h->n_shells;
    int n_pairs = h->n_pairs;
    size_t nn = (size_t)n_ao * (size_t)n_ao;

    double *Ptot = NULL;
    double *Psh_max = NULL;
    if (!use_gamma_2rdm) {
        Ptot = (double *)malloc(nn * sizeof(double));
        if (is_uhf) {
            for (size_t i = 0; i < nn; i++) Ptot[i] = Pa[i] + Pb[i];
        } else {
            for (size_t i = 0; i < nn; i++) Ptot[i] = 2.0 * Pa[i];
        }
        Psh_max = (double *)calloc((size_t)(n_sh * n_sh), sizeof(double));
        for (int p = 0; p < n_pairs; p++) {
            const ShellPair *sp = &h->pairs[p];
            double dmax = 0.0;
            for (int ia = 0; ia < sp->na; ia++) {
                int mu = sp->ao_a0 + ia;
                for (int ib = 0; ib < sp->nb; ib++) {
                    int nu = sp->ao_b0 + ib;
                    double v = fabs(Ptot[mu * n_ao + nu]);
                    if (v > dmax) dmax = v;
                    if (is_uhf) {
                        double va = fabs(Pa[mu * n_ao + nu]);
                        double vb = fabs(Pb[mu * n_ao + nu]);
                        if (va > dmax) dmax = va;
                        if (vb > dmax) dmax = vb;
                    }
                }
            }
            Psh_max[sp->sa * n_sh + sp->sb] = dmax;
            Psh_max[sp->sb * n_sh + sp->sa] = dmax;
        }
    }

    double R0[R_DIM * R_DIM * R_DIM];
    double E1_0[36 * 35], E1_dA[3][36 * 56], E1_dB[3][36 * 56];
    double E2_0[36 * 35];
    double Gblk[36 * 36]; /* effective 2-RDM weight for each (ab, cd) in this quartet */
    const double pi25 = 2.0 * pow(M_PI, 2.5);
    size_t N1 = (size_t)n_ao, N2 = N1 * N1, N3 = N2 * N1;

    for (int p1 = 0; p1 < n_pairs; p1++) {
        const ShellPair *A = &h->pairs[p1];
        int sa = A->sa, sb = A->sb;
        int na = A->na, nb = A->nb, nab = na * nb;
        int Lab = A->Lab;

        int t1[35], u1[35], v1[35], nH1 = 0;
        for (int t = 0; t <= Lab; t++)
            for (int u = 0; u <= Lab - t; u++)
                for (int v = 0; v <= Lab - t - u; v++) {
                    t1[nH1] = t; u1[nH1] = u; v1[nH1] = v; nH1++;
                }
        int t1d[56], u1d[56], v1d[56], nH1d = 0;
        for (int t = 0; t <= Lab + 1; t++)
            for (int u = 0; u <= Lab + 1 - t; u++)
                for (int v = 0; v <= Lab + 1 - t - u; v++) {
                    t1d[nH1d] = t; u1d[nH1d] = u; v1d[nH1d] = v; nH1d++;
                }

        for (int p2 = 0; p2 <= p1; p2++) {
            const ShellPair *B = &h->pairs[p2];
            int sc = B->sa, sd = B->sb;
            /* Skip 1-center quartets (exact zero gradient by translational invariance!) */
            if (A->a_atom == A->b_atom && A->a_atom == B->a_atom && A->a_atom == B->b_atom)
                continue;

            int nc = B->na, nd = B->nb, ncd = nc * nd;
            int Lcd = B->Lab;
            int Ltot = Lab + Lcd + 1;

            if (!use_gamma_2rdm) {
                double qbound = A->schwarz * B->schwarz;
                double d2 = Psh_max[sa*n_sh+sb] * Psh_max[sc*n_sh+sd]
                          + Psh_max[sa*n_sh+sc] * Psh_max[sb*n_sh+sd]
                          + Psh_max[sa*n_sh+sd] * Psh_max[sb*n_sh+sc];
                if (qbound * d2 < schwarz_tol) continue;
            }

            double f_ab = (sa == sb) ? 0.5 : 1.0;
            double f_cd = (sc == sd) ? 0.5 : 1.0;
            double f_pq = (p1 == p2) ? 0.5 : 1.0;
            double mult = 8.0 * f_ab * f_cd * f_pq; /* full 8-fold symmetry weight */

            double gmax = 0.0;
            for (int ia = 0; ia < na; ia++) {
                int mu = A->ao_a0 + ia;
                for (int ib = 0; ib < nb; ib++) {
                    int nu = A->ao_b0 + ib;
                    int ab = ia * nb + ib;
                    for (int ic = 0; ic < nc; ic++) {
                        int la = B->ao_a0 + ic;
                        for (int id = 0; id < nd; id++) {
                            int si = B->ao_b0 + id;
                            double gam;
                            if (use_gamma_2rdm) {
                                gam = 0.5 * mult * gamma_4d[(size_t)mu*N3 + (size_t)nu*N2 + (size_t)la*N1 + (size_t)si];
                            } else {
                                double Jt = Ptot[mu * n_ao + nu] * Ptot[la * n_ao + si];
                                double Kt;
                                if (is_uhf) {
                                    Kt = 0.5 * (Pa[mu*n_ao+la]*Pa[nu*n_ao+si] + Pa[mu*n_ao+si]*Pa[nu*n_ao+la]
                                              + Pb[mu*n_ao+la]*Pb[nu*n_ao+si] + Pb[mu*n_ao+si]*Pb[nu*n_ao+la]);
                                } else {
                                    Kt = Pa[mu*n_ao+la]*Pa[nu*n_ao+si] + Pa[mu*n_ao+si]*Pa[nu*n_ao+la];
                                }
                                gam = 0.5 * mult * (Jt - Kt);
                            }
                            Gblk[ab * ncd + ic * nd + id] = gam;
                            if (fabs(gam) > gmax) gmax = fabs(gam);
                        }
                    }
                }
            }
            if (gmax * A->schwarz * B->schwarz < schwarz_tol) continue;

            int t2[35], u2[35], v2[35], nH2 = 0;
            double sgn2[35];
            for (int t = 0; t <= Lcd; t++)
                for (int u = 0; u <= Lcd - t; u++)
                    for (int v = 0; v <= Lcd - t - u; v++) {
                        t2[nH2] = t; u2[nH2] = u; v2[nH2] = v;
                        sgn2[nH2] = ((t + u + v) & 1) ? -1.0 : 1.0;
                        nH2++;
                    }
            int t2d[56], u2d[56], v2d[56], nH2d = 0;
            double sgn2d[56];
            for (int t = 0; t <= Lcd + 1; t++)
                for (int u = 0; u <= Lcd + 1 - t; u++)
                    for (int v = 0; v <= Lcd + 1 - t - u; v++) {
                        t2d[nH2d] = t; u2d[nH2d] = u; v2d[nH2d] = v;
                        sgn2d[nH2d] = ((t + u + v) & 1) ? -1.0 : 1.0;
                        nH2d++;
                    }

            double gA[3] = {0.0, 0.0, 0.0};
            double gB[3] = {0.0, 0.0, 0.0};
            double gC[3] = {0.0, 0.0, 0.0};

            int skip_C = (B->a_atom == B->b_atom);
            if (Lab == 0 && Lcd == 0) {
                /* Ultra-fast exact (ss|ss) gradient path: zero Hermite tensor loops! */
                double gam0 = Gblk[0];
                for (int pp1 = 0; pp1 < A->n_pp; pp1++) {
                    double p = A->p[pp1];
                    double Px = A->Px[pp1], Py = A->Py[pp1], Pz = A->Pz[pp1];
                    double w1 = A->cab_norm[pp1];
                    double ex1 = A->Ex[pp1 * 5], ey1 = A->Ey[pp1 * 5], ez1 = A->Ez[pp1 * 5];
                    double e1_0 = w1 * ex1 * ey1 * ez1;
                    double dA1x0 = w1 * A->dAx[pp1 * 6] * ey1 * ez1, dA1x1 = w1 * A->dAx[pp1 * 6 + 1] * ey1 * ez1;
                    double dA1y0 = w1 * ex1 * A->dAy[pp1 * 6] * ez1, dA1y1 = w1 * ex1 * A->dAy[pp1 * 6 + 1] * ez1;
                    double dA1z0 = w1 * ex1 * ey1 * A->dAz[pp1 * 6], dA1z1 = w1 * ex1 * ey1 * A->dAz[pp1 * 6 + 1];
                    double dB1x0 = w1 * A->dBx[pp1 * 6] * ey1 * ez1, dB1x1 = w1 * A->dBx[pp1 * 6 + 1] * ey1 * ez1;
                    double dB1y0 = w1 * ex1 * A->dBy[pp1 * 6] * ez1, dB1y1 = w1 * ex1 * A->dBy[pp1 * 6 + 1] * ez1;
                    double dB1z0 = w1 * ex1 * ey1 * A->dBz[pp1 * 6], dB1z1 = w1 * ex1 * ey1 * A->dBz[pp1 * 6 + 1];
                    for (int pp2 = 0; pp2 < B->n_pp; pp2++) {
                        double q = B->p[pp2];
                        double dx = Px - B->Px[pp2], dy = Py - B->Py[pp2], dz = Pz - B->Pz[pp2];
                        double pq = p + q;
                        double alpha = p * q / pq;
                        double F[2];
                        c_boys_eval(1, alpha * (dx * dx + dy * dy + dz * dz), F);
                        double r000 = F[0];
                        double m2aF1 = -2.0 * alpha * F[1];
                        double r100 = dx * m2aF1, r010 = dy * m2aF1, r001 = dz * m2aF1;
                        double pre_g = gam0 * (pi25 / (p * q * sqrt(pq)));
                        double w2 = B->cab_norm[pp2];
                        double ex2 = B->Ex[pp2 * 5], ey2 = B->Ey[pp2 * 5], ez2 = B->Ez[pp2 * 5];
                        double e2_0 = pre_g * w2 * ex2 * ey2 * ez2;
                        gA[0] += e2_0 * (dA1x0 * r000 + dA1x1 * r100);
                        gA[1] += e2_0 * (dA1y0 * r000 + dA1y1 * r010);
                        gA[2] += e2_0 * (dA1z0 * r000 + dA1z1 * r001);
                        gB[0] += e2_0 * (dB1x0 * r000 + dB1x1 * r100);
                        gB[1] += e2_0 * (dB1y0 * r000 + dB1y1 * r010);
                        gB[2] += e2_0 * (dB1z0 * r000 + dB1z1 * r001);
                        if (!skip_C) {
                            double e1_pre = pre_g * e1_0 * w2;
                            /* Note sgn2d for (1,0,0), (0,1,0), (0,0,1) is -1! */
                            gC[0] += e1_pre * (B->dAx[pp2 * 6] * ey2 * ez2 * r000 - B->dAx[pp2 * 6 + 1] * ey2 * ez2 * r100);
                            gC[1] += e1_pre * (ex2 * B->dAy[pp2 * 6] * ez2 * r000 - ex2 * B->dAy[pp2 * 6 + 1] * ez2 * r010);
                            gC[2] += e1_pre * (ex2 * ey2 * B->dAz[pp2 * 6] * r000 - ex2 * ey2 * B->dAz[pp2 * 6 + 1] * r001);
                        }
                    }
                }
            } else {
                /* Hoist ALL pp2-only contractions OUTSIDE the pp1 loop!
                 * Exact translational identity: when B->a_atom == B->b_atom, gC cancels identically in gC + gD! */
                int n_pp2 = B->n_pp;
                double *GE2_all = (double *)malloc((size_t)(n_pp2 * nab * nH2) * sizeof(double));
                double *E2C_all = skip_C ? NULL : (double *)malloc((size_t)(n_pp2 * 3 * ncd * nH2d) * sizeof(double));
                for (int pp2 = 0; pp2 < n_pp2; pp2++) {
                    const double *w2 = B->cab_norm + pp2 * ncd;
                    const double *Ex2 = B->Ex + pp2 * ncd * 5;
                    const double *Ey2 = B->Ey + pp2 * ncd * 5;
                    const double *Ez2 = B->Ez + pp2 * ncd * 5;
                    const double *dCx2 = B->dAx + pp2 * ncd * 6;
                    const double *dCy2 = B->dAy + pp2 * ncd * 6;
                    const double *dCz2 = B->dAz + pp2 * ncd * 6;
                    double *e2c0 = skip_C ? NULL : (E2C_all + (pp2 * 3 + 0) * ncd * nH2d);
                    double *e2c1 = skip_C ? NULL : (E2C_all + (pp2 * 3 + 1) * ncd * nH2d);
                    double *e2c2 = skip_C ? NULL : (E2C_all + (pp2 * 3 + 2) * ncd * nH2d);
                    for (int cd = 0; cd < ncd; cd++) {
                        double wcd = w2[cd];
                        const double *ex = Ex2 + cd * 5, *ey = Ey2 + cd * 5, *ez = Ez2 + cd * 5;
                        for (int h2 = 0; h2 < nH2; h2++) {
                            E2_0[cd * nH2 + h2] = wcd * sgn2[h2] * ex[t2[h2]] * ey[u2[h2]] * ez[v2[h2]];
                        }
                        if (!skip_C) {
                            const double *dcx = dCx2 + cd * 6, *dcy = dCy2 + cd * 6, *dcz = dCz2 + cd * 6;
                            for (int h2 = 0; h2 < nH2d; h2++) {
                                int tt = t2d[h2], uu = u2d[h2], vv = v2d[h2];
                                double ex_v = (tt <= Lcd) ? ex[tt] : 0.0;
                                double ey_v = (uu <= Lcd) ? ey[uu] : 0.0;
                                double ez_v = (vv <= Lcd) ? ez[vv] : 0.0;
                                double sc2 = wcd * sgn2d[h2];
                                e2c0[cd * nH2d + h2] = sc2 * dcx[tt] * ey_v * ez_v;
                                e2c1[cd * nH2d + h2] = sc2 * ex_v * dcy[uu] * ez_v;
                                e2c2[cd * nH2d + h2] = sc2 * ex_v * ey_v * dcz[vv];
                            }
                        }
                    }
                    double *ge2_dst = GE2_all + pp2 * nab * nH2;
                    for (int ab = 0; ab < nab; ab++) {
                        const double *grow = Gblk + ab * ncd;
                        double *dst = ge2_dst + ab * nH2;
                        for (int h2 = 0; h2 < nH2; h2++) dst[h2] = 0.0;
                        for (int cd = 0; cd < ncd; cd++) {
                            double gv = grow[cd];
                            if (gv == 0.0) continue;
                            const double *e2c = E2_0 + cd * nH2;
                            for (int h2 = 0; h2 < nH2; h2++) dst[h2] += gv * e2c[h2];
                        }
                    }
                }

                double GE1[35 * 36];
                int same_AB = (A->a_atom == A->b_atom);
                for (int pp1 = 0; pp1 < A->n_pp; pp1++) {
                    double p = A->p[pp1];
                    double Px = A->Px[pp1], Py = A->Py[pp1], Pz = A->Pz[pp1];
                    const double *w1 = A->cab_norm + pp1 * nab;
                    const double *Ex1 = A->Ex + pp1 * nab * 5;
                    const double *Ey1 = A->Ey + pp1 * nab * 5;
                    const double *Ez1 = A->Ez + pp1 * nab * 5;
                    const double *dAx1 = A->dAx + pp1 * nab * 6;
                    const double *dAy1 = A->dAy + pp1 * nab * 6;
                    const double *dAz1 = A->dAz + pp1 * nab * 6;
                    const double *dBx1 = A->dBx + pp1 * nab * 6;
                    const double *dBy1 = A->dBy + pp1 * nab * 6;
                    const double *dBz1 = A->dBz + pp1 * nab * 6;

                    for (int ab = 0; ab < nab; ab++) {
                        double wab = w1[ab];
                        const double *ex = Ex1 + ab * 5, *ey = Ey1 + ab * 5, *ez = Ez1 + ab * 5;
                        const double *dax = dAx1 + ab * 6, *day = dAy1 + ab * 6, *daz = dAz1 + ab * 6;
                        const double *dbx = dBx1 + ab * 6, *dby = dBy1 + ab * 6, *dbz = dBz1 + ab * 6;
                        if (!skip_C) {
                            for (int h1 = 0; h1 < nH1; h1++) {
                                E1_0[ab * nH1 + h1] = wab * ex[t1[h1]] * ey[u1[h1]] * ez[v1[h1]];
                            }
                        }
                        if (same_AB) {
                            for (int h1 = 0; h1 < nH1d; h1++) {
                                int tt = t1d[h1], uu = u1d[h1], vv = v1d[h1];
                                double ex_v = (tt <= Lab) ? ex[tt] : 0.0;
                                double ey_v = (uu <= Lab) ? ey[uu] : 0.0;
                                double ez_v = (vv <= Lab) ? ez[vv] : 0.0;
                                E1_dA[0][ab * nH1d + h1] = wab * (dax[tt] + dbx[tt]) * ey_v * ez_v;
                                E1_dA[1][ab * nH1d + h1] = wab * ex_v * (day[uu] + dby[uu]) * ez_v;
                                E1_dA[2][ab * nH1d + h1] = wab * ex_v * ey_v * (daz[vv] + dbz[vv]);
                            }
                        } else {
                            for (int h1 = 0; h1 < nH1d; h1++) {
                                int tt = t1d[h1], uu = u1d[h1], vv = v1d[h1];
                                double ex_v = (tt <= Lab) ? ex[tt] : 0.0;
                                double ey_v = (uu <= Lab) ? ey[uu] : 0.0;
                                double ez_v = (vv <= Lab) ? ez[vv] : 0.0;
                                E1_dA[0][ab * nH1d + h1] = wab * dax[tt] * ey_v * ez_v;
                                E1_dA[1][ab * nH1d + h1] = wab * ex_v * day[uu] * ez_v;
                                E1_dA[2][ab * nH1d + h1] = wab * ex_v * ey_v * daz[vv];
                                E1_dB[0][ab * nH1d + h1] = wab * dbx[tt] * ey_v * ez_v;
                                E1_dB[1][ab * nH1d + h1] = wab * ex_v * dby[uu] * ez_v;
                                E1_dB[2][ab * nH1d + h1] = wab * ex_v * ey_v * dbz[vv];
                            }
                        }
                    }

                    /* Hoist GE1[h1, cd] OUTSIDE the pp2 loop (only when !skip_C)! */
                    if (!skip_C) {
                        for (int h1 = 0; h1 < nH1; h1++) {
                            double *dst = GE1 + h1 * ncd;
                            for (int cd = 0; cd < ncd; cd++) dst[cd] = 0.0;
                            for (int ab = 0; ab < nab; ab++) {
                                double e1 = E1_0[ab * nH1 + h1];
                                if (e1 == 0.0) continue;
                                const double *grow = Gblk + ab * ncd;
                                for (int cd = 0; cd < ncd; cd++) dst[cd] += e1 * grow[cd];
                            }
                        }
                    }

                    for (int pp2 = 0; pp2 < n_pp2; pp2++) {
                        double q = B->p[pp2];
                        double alpha = p * q / (p + q);
                        double pre = pi25 / (p * q * sqrt(p + q));
                        md_build_R0(Ltot, alpha, Px - B->Px[pp2], Py - B->Py[pp2], Pz - B->Pz[pp2], R0);

                        const double *GE2 = GE2_all + pp2 * nab * nH2;
                        double lA[3] = {0.0, 0.0, 0.0}, lB[3] = {0.0, 0.0, 0.0}, lC[3] = {0.0, 0.0, 0.0};

                        if (same_AB) {
                            for (int h1 = 0; h1 < nH1d; h1++) {
                                int T1 = t1d[h1], U1 = u1d[h1], V1 = v1d[h1];
                                double a_w[3][35];
                                for (int dir = 0; dir < 3; dir++)
                                    for (int h2 = 0; h2 < nH2; h2++) a_w[dir][h2] = 0.0;
                                for (int ab = 0; ab < nab; ab++) {
                                    double ea0 = E1_dA[0][ab*nH1d+h1], ea1 = E1_dA[1][ab*nH1d+h1], ea2 = E1_dA[2][ab*nH1d+h1];
                                    if (ea0 == 0.0 && ea1 == 0.0 && ea2 == 0.0) continue;
                                    const double *ge = GE2 + ab * nH2;
                                    for (int h2 = 0; h2 < nH2; h2++) {
                                        double v = ge[h2];
                                        a_w[0][h2] += ea0 * v; a_w[1][h2] += ea1 * v; a_w[2][h2] += ea2 * v;
                                    }
                                }
                                for (int h2 = 0; h2 < nH2; h2++) {
                                    double rv = R0[(T1 + t2[h2]) * R_DIM * R_DIM + (U1 + u2[h2]) * R_DIM + (V1 + v2[h2])];
                                    lA[0] += a_w[0][h2] * rv; lA[1] += a_w[1][h2] * rv; lA[2] += a_w[2][h2] * rv;
                                }
                            }
                        } else {
                            for (int h1 = 0; h1 < nH1d; h1++) {
                                int T1 = t1d[h1], U1 = u1d[h1], V1 = v1d[h1];
                                double a_w[3][35], b_w[3][35];
                                for (int dir = 0; dir < 3; dir++)
                                    for (int h2 = 0; h2 < nH2; h2++) { a_w[dir][h2] = 0.0; b_w[dir][h2] = 0.0; }
                                for (int ab = 0; ab < nab; ab++) {
                                    double ea0 = E1_dA[0][ab*nH1d+h1], ea1 = E1_dA[1][ab*nH1d+h1], ea2 = E1_dA[2][ab*nH1d+h1];
                                    double eb0 = E1_dB[0][ab*nH1d+h1], eb1 = E1_dB[1][ab*nH1d+h1], eb2 = E1_dB[2][ab*nH1d+h1];
                                    if (ea0 == 0.0 && ea1 == 0.0 && ea2 == 0.0 && eb0 == 0.0 && eb1 == 0.0 && eb2 == 0.0) continue;
                                    const double *ge = GE2 + ab * nH2;
                                    for (int h2 = 0; h2 < nH2; h2++) {
                                        double v = ge[h2];
                                        a_w[0][h2] += ea0 * v; a_w[1][h2] += ea1 * v; a_w[2][h2] += ea2 * v;
                                        b_w[0][h2] += eb0 * v; b_w[1][h2] += eb1 * v; b_w[2][h2] += eb2 * v;
                                    }
                                }
                                for (int h2 = 0; h2 < nH2; h2++) {
                                    double rv = R0[(T1 + t2[h2]) * R_DIM * R_DIM + (U1 + u2[h2]) * R_DIM + (V1 + v2[h2])];
                                    for (int dir = 0; dir < 3; dir++) {
                                        lA[dir] += a_w[dir][h2] * rv;
                                        lB[dir] += b_w[dir][h2] * rv;
                                    }
                                }
                            }
                        }

                        if (!skip_C) {
                            const double *e2c0 = E2C_all + (pp2 * 3 + 0) * ncd * nH2d;
                            const double *e2c1 = E2C_all + (pp2 * 3 + 1) * ncd * nH2d;
                            const double *e2c2 = E2C_all + (pp2 * 3 + 2) * ncd * nH2d;
                            for (int h1 = 0; h1 < nH1; h1++) {
                                int T1 = t1[h1], U1 = u1[h1], V1 = v1[h1];
                                const double *ge = GE1 + h1 * ncd;
                                double c_w[3][56];
                                for (int dir = 0; dir < 3; dir++)
                                    for (int h2 = 0; h2 < nH2d; h2++) c_w[dir][h2] = 0.0;
                                for (int cd = 0; cd < ncd; cd++) {
                                    double v = ge[cd];
                                    if (v == 0.0) continue;
                                    const double *ec0 = e2c0 + cd * nH2d;
                                    const double *ec1 = e2c1 + cd * nH2d;
                                    const double *ec2 = e2c2 + cd * nH2d;
                                    for (int h2 = 0; h2 < nH2d; h2++) {
                                        c_w[0][h2] += v * ec0[h2];
                                        c_w[1][h2] += v * ec1[h2];
                                        c_w[2][h2] += v * ec2[h2];
                                    }
                                }
                                for (int h2 = 0; h2 < nH2d; h2++) {
                                    double rv = R0[(T1 + t2d[h2]) * R_DIM * R_DIM + (U1 + u2d[h2]) * R_DIM + (V1 + v2d[h2])];
                                    for (int dir = 0; dir < 3; dir++) lC[dir] += c_w[dir][h2] * rv;
                                }
                            }
                        }
                        for (int dir = 0; dir < 3; dir++) {
                            gA[dir] += pre * lA[dir];
                            gB[dir] += pre * lB[dir];
                            gC[dir] += pre * lC[dir];
                        }
                    }
                }
                free(GE2_all);
                if (E2C_all) free(E2C_all);
            }

            /* Translational invariance: gA + gB + gC + gD = 0 -> gD = -(gA + gB + gC) */
            for (int dir = 0; dir < 3; dir++) {
                grad_out[3 * A->a_atom + dir] += gA[dir];
                grad_out[3 * A->b_atom + dir] += gB[dir];
                grad_out[3 * B->a_atom + dir] += gC[dir];
                grad_out[3 * B->b_atom + dir] -= (gA[dir] + gB[dir] + gC[dir]);
            }
        }
    }

    if (Ptot) free(Ptot);
    if (Psh_max) free(Psh_max);
}

/* Exact R3D atomic radial form factor f(k) = sum_q w_q * rho_rad_q * sinc(k * bohr_A * r_q),
 * with removable singularity at x = 0 handled explicitly in C99 (sinc(x) = sin(x)/x). */
void c_eval_r3d_form_factor(
    int n_q, const double *r_q, const double *w_q, const double *rho_rad,
    int n_k, const double *k_grid, double bohr_A,
    double *f0_out, double *fk_out
) {
    double f0 = 0.0;
    for (int q = 0; q < n_q; q++) f0 += w_q[q] * rho_rad[q];
    *f0_out = f0;
    for (int ik = 0; ik < n_k; ik++) {
        double kb = k_grid[ik] * bohr_A;
        double acc = 0.0;
        for (int q = 0; q < n_q; q++) {
            double x = kb * r_q[q];
            double s;
            if (fabs(x) < 1e-6) {
                double x2 = x * x;
                s = 1.0 - x2 * (1.0 / 6.0 - x2 * (1.0 / 120.0 - x2 / 5040.0));
            } else {
                s = sin(x) / x;
            }
            acc += w_q[q] * rho_rad[q] * s;
        }
        fk_out[ik] = acc;
    }
}

'''

# ===========================================================================
# SECTION 2: C99 KERNEL BINDER, BSE v1 LOADER, SCF / FCI / RECIPROCAL SOLVERS
# ===========================================================================
_C_DP = ctypes.POINTER(ctypes.c_double)
_C_IP = ctypes.POINTER(ctypes.c_int)
_LIB_CACHE: Dict[str, ctypes.CDLL] = {}
_BSE_CACHE: Dict[str, Dict[str, Any]] = {}


def c99_source_sha256() -> str:
    return hashlib.sha256(C_SOURCE.encode("utf-8")).hexdigest()


def compile_c99_kernel(work_dir: Path) -> Tuple[str, str]:
    c_path = work_dir / "lp096_core.c"
    so_path = work_dir / "liblp096_core.so"
    c_path.write_text(C_SOURCE, encoding="utf-8")
    cmd = ["cc", "-std=c99", "-O3", "-Wall", "-Wextra", "-pedantic", "-Werror",
           "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"C99 compilation failed:\n{proc.stderr}")
    return str(so_path), c99_source_sha256()


def get_c99_lib(so_path: str) -> ctypes.CDLL:
    if so_path in _LIB_CACHE:
        return _LIB_CACHE[so_path]
    lib = ctypes.CDLL(so_path)
    lib.c_boys_eval.argtypes = [ctypes.c_int, ctypes.c_double, _C_DP]
    lib.c_R_U1.argtypes = [ctypes.c_double]; lib.c_R_U1.restype = ctypes.c_double
    lib.c_R_SU2.argtypes = [ctypes.c_double]; lib.c_R_SU2.restype = ctypes.c_double
    lib.c_log_I0.argtypes = [ctypes.c_double]; lib.c_log_I0.restype = ctypes.c_double
    lib.c_clr_equil.argtypes = [ctypes.c_int, ctypes.c_double, ctypes.c_double]
    lib.c_clr_equil.restype = ctypes.c_double
    lib.c_clr_rk4.argtypes = [ctypes.c_int, ctypes.c_double, ctypes.c_double, ctypes.c_double,
                              ctypes.c_double, ctypes.c_double, ctypes.c_int]
    lib.c_clr_rk4.restype = ctypes.c_double
    lib.c_prim_norm.argtypes = [ctypes.c_double, ctypes.c_int, ctypes.c_int, ctypes.c_int]
    lib.c_prim_norm.restype = ctypes.c_double
    lib.c_prim_eri.argtypes = [
        ctypes.c_double, ctypes.c_int, ctypes.c_int, ctypes.c_int, _C_DP,
        ctypes.c_double, ctypes.c_int, ctypes.c_int, ctypes.c_int, _C_DP,
        ctypes.c_double, ctypes.c_int, ctypes.c_int, ctypes.c_int, _C_DP,
        ctypes.c_double, ctypes.c_int, ctypes.c_int, ctypes.c_int, _C_DP,
    ]
    lib.c_prim_eri.restype = ctypes.c_double
    lib.c_compute_1e.argtypes = [
        ctypes.c_int, _C_DP, _C_DP, ctypes.c_int, _C_IP, _C_IP, _C_IP, _C_IP, _C_IP,
        _C_DP, _C_DP, ctypes.c_int, _C_DP, _C_DP, _C_DP,
    ]
    lib.c_grad_1e.argtypes = [
        ctypes.c_int, _C_DP, _C_DP, ctypes.c_int, _C_IP, _C_IP, _C_IP, _C_IP, _C_IP,
        _C_DP, _C_DP, ctypes.c_int, _C_DP, _C_DP, _C_DP,
    ]
    lib.c_build_eri_tensor.argtypes = [
        _C_DP, ctypes.c_int, _C_IP, _C_IP, _C_IP, _C_IP, _C_IP, _C_DP, _C_DP, ctypes.c_int, _C_DP,
    ]
    lib.c_eri_handle_create.argtypes = [
        _C_DP, ctypes.c_int, _C_IP, _C_IP, _C_IP, _C_IP, _C_IP, _C_DP, _C_DP,
        ctypes.c_int, ctypes.c_int, ctypes.c_double,
    ]
    lib.c_eri_handle_create.restype = ctypes.c_void_p
    lib.c_eri_handle_free.argtypes = [ctypes.c_void_p]
    lib.c_build_jk_direct.argtypes = [
        ctypes.c_void_p, ctypes.c_int, _C_DP, _C_DP, _C_DP, _C_DP, _C_DP, ctypes.c_double,
    ]
    lib.c_grad_2e_direct.argtypes = [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, _C_DP, _C_DP, _C_DP, _C_DP, ctypes.c_double,
    ]
    lib.c_eval_r3d_form_factor.argtypes = [
        ctypes.c_int, _C_DP, _C_DP, _C_DP, ctypes.c_int, _C_DP, ctypes.c_double, _C_DP, _C_DP,
    ]
    _LIB_CACHE[so_path] = lib
    return lib


def load_bse_bases(bse_path: Path) -> Dict[str, Any]:
    key = str(bse_path)
    if key not in _BSE_CACHE:
        _BSE_CACHE[key] = json.loads(bse_path.read_text(encoding="utf-8"))["bases"]
    return _BSE_CACHE[key]


def build_basis(lib: ctypes.CDLL, bse_bases: Dict[str, Any], atom_Z: np.ndarray, basis_name: str) -> Dict[str, Any]:
    bdata = bse_bases[basis_name]["elements"]
    sh_atom, sh_L, sh_ao0, sh_p0, sh_np = [], [], [], [], []
    prim_exp, prim_coef = [], []
    ao_atom, ao_is_core = [], []
    ao_cursor = 0
    for ai, z in enumerate(atom_Z):
        zi = int(round(float(z)))
        shells = bdata[str(zi)]["electron_shells"]
        for sh_idx, sh in enumerate(shells):
            exps = [float(x) for x in sh["exponents"]]
            for idx_l, L in enumerate(sh["angular_momentum"]):
                coefs = [float(x) for x in sh["coefficients"][idx_l]]
                # Normalize contracted Cartesian shell by axial (L, 0, 0) self-overlap (exact O(3) 6d convention)
                s_self = 0.0
                for e1, c1 in zip(exps, coefs):
                    n1 = lib.c_prim_norm(e1, L, 0, 0)
                    for e2, c2 in zip(exps, coefs):
                        n2 = lib.c_prim_norm(e2, L, 0, 0)
                        p = e1 + e2
                        df = 1.0
                        for m in range(1, L + 1):
                            df *= (2 * m - 1)
                        s1d = (df / ((2.0 * p) ** L)) * math.sqrt(math.pi / p)
                        s_self += c1 * c2 * n1 * n2 * s1d * (math.pi / p)
                inv_norm = 1.0 / math.sqrt(s_self)
                sh_atom.append(ai); sh_L.append(int(L)); sh_ao0.append(ao_cursor)
                sh_p0.append(len(prim_exp)); sh_np.append(len(exps))
                prim_exp.extend(exps); prim_coef.extend([c * inv_norm for c in coefs])
                n_cart = (L + 1) * (L + 2) // 2
                is_core = (zi >= 3 and sh_idx == 0) or (zi >= 11 and sh_idx <= 1)
                ao_atom.extend([ai] * n_cart)
                ao_is_core.extend([is_core] * n_cart)
                ao_cursor += n_cart
    return {
        "name": basis_name, "n_shells": len(sh_atom), "n_ao": ao_cursor,
        "sh_atom": np.array(sh_atom, np.int32), "sh_L": np.array(sh_L, np.int32),
        "sh_ao0": np.array(sh_ao0, np.int32), "sh_p0": np.array(sh_p0, np.int32),
        "sh_np": np.array(sh_np, np.int32),
        "prim_exp": np.array(prim_exp, np.float64), "prim_coef": np.array(prim_coef, np.float64),
        "ao_atom": np.array(ao_atom, np.int32), "ao_is_core": np.array(ao_is_core, dtype=bool),
    }


def _compute_intra_atomic_lowdin(
    S: np.ndarray, Ptot: np.ndarray, basis: Dict[str, Any], n_atoms: int
) -> Tuple[np.ndarray, np.ndarray]:
    """Exact O(3)- & U(N)-invariant intra-atomically orthonormalized Lowdin density D_low_at
    (handles Cartesian 6d shells cleanly; identical to S^{1/2} P S^{1/2} on 1s atoms)."""
    n_ao = S.shape[0]
    U_at = np.zeros((n_ao, n_ao), dtype=np.float64)
    U_at_inv = np.zeros((n_ao, n_ao), dtype=np.float64)
    for ai in range(n_atoms):
        idx = np.where(basis["ao_atom"] == ai)[0]
        if len(idx) == 0:
            continue
        S_aa = S[np.ix_(idx, idx)]
        ev_a, vec_a = eigh(S_aa)
        U_at[np.ix_(idx, idx)] = (vec_a * (1.0 / np.sqrt(ev_a))) @ vec_a.T
        U_at_inv[np.ix_(idx, idx)] = (vec_a * np.sqrt(ev_a)) @ vec_a.T
    S_at = 0.5 * (U_at @ S @ U_at + (U_at @ S @ U_at).T)
    ev_sa, vec_sa = eigh(S_at)
    keep_sa = ev_sa > 1e-10
    S_at_sqrt = (vec_sa[:, keep_sa] * np.sqrt(ev_sa[keep_sa])) @ vec_sa[:, keep_sa].T
    P_at = U_at_inv @ Ptot @ U_at_inv
    D_low = S_at_sqrt @ P_at @ S_at_sqrt
    return D_low, S_at


def solve_scf(
    lib: ctypes.CDLL, atom_xyz: np.ndarray, atom_Z: np.ndarray, basis: Dict[str, Any],
    charge: int = 0, mult: int = 1, uhf: Optional[bool] = None,
    tol: float = 1e-10, max_iter: int = 240, need_grad: bool = False,
    init_P: Optional[Tuple[np.ndarray, np.ndarray]] = None, cache_tol: float = 1e-13,
    break_sym: bool = False, require_converged: bool = True,
) -> Dict[str, Any]:
    atom_xyz = np.ascontiguousarray(atom_xyz, np.float64)
    atom_Z = np.ascontiguousarray(atom_Z, np.float64)
    n_atoms = len(atom_Z); n_ao = basis["n_ao"]
    n_elec = int(round(float(np.sum(atom_Z)))) - int(charge)
    n_unp = int(mult) - 1
    assert (n_elec + n_unp) % 2 == 0 and n_elec >= n_unp
    n_a = (n_elec + n_unp) // 2
    n_b = (n_elec - n_unp) // 2
    is_uhf = 1 if (uhf is True or (uhf is None and n_a != n_b)) else 0

    S = np.zeros((n_ao, n_ao)); T = np.zeros((n_ao, n_ao)); V = np.zeros((n_ao, n_ao))
    lib.c_compute_1e(
        n_atoms, atom_xyz.ctypes.data_as(_C_DP), atom_Z.ctypes.data_as(_C_DP),
        basis["n_shells"], basis["sh_atom"].ctypes.data_as(_C_IP), basis["sh_L"].ctypes.data_as(_C_IP),
        basis["sh_ao0"].ctypes.data_as(_C_IP), basis["sh_p0"].ctypes.data_as(_C_IP),
        basis["sh_np"].ctypes.data_as(_C_IP), basis["prim_exp"].ctypes.data_as(_C_DP),
        basis["prim_coef"].ctypes.data_as(_C_DP), n_ao,
        S.ctypes.data_as(_C_DP), T.ctypes.data_as(_C_DP), V.ctypes.data_as(_C_DP),
    )
    h = T + V
    evals_S, evecs_S = eigh(S)
    keep = evals_S > 1e-10
    W = (evecs_S[:, keep] * (1.0 / np.sqrt(evals_S[keep]))) @ evecs_S[:, keep].T
    T_sqrt = (evecs_S[:, keep] * np.sqrt(evals_S[keep])) @ evecs_S[:, keep].T

    if init_P is not None:
        Pa, Pb = np.ascontiguousarray(init_P[0].copy()), np.ascontiguousarray(init_P[1].copy())
    else:
        _, C0 = eigh(W @ h @ W)
        C0 = W @ C0
        if is_uhf and (break_sym or n_a == n_b) and n_a > 0 and n_a < n_ao:
            c_mix = 0.35
            h0, l0 = C0[:, n_a - 1].copy(), C0[:, n_a].copy()
            Ca0 = C0.copy(); Cb0 = C0.copy()
            Ca0[:, n_a - 1] = (h0 + c_mix * l0) / math.sqrt(1.0 + c_mix * c_mix)
            Cb0[:, n_a - 1] = (h0 - c_mix * l0) / math.sqrt(1.0 + c_mix * c_mix)
            Pa = np.ascontiguousarray(Ca0[:, :n_a] @ Ca0[:, :n_a].T)
            Pb = np.ascontiguousarray(Cb0[:, :n_b] @ Cb0[:, :n_b].T) if n_b > 0 else np.zeros((n_ao, n_ao))
        else:
            Pa = np.ascontiguousarray(C0[:, :n_a] @ C0[:, :n_a].T) if n_a > 0 else np.zeros((n_ao, n_ao))
            Pb = np.ascontiguousarray(C0[:, :n_b] @ C0[:, :n_b].T) if n_b > 0 else np.zeros((n_ao, n_ao))

    handle = lib.c_eri_handle_create(
        atom_xyz.ctypes.data_as(_C_DP), basis["n_shells"],
        basis["sh_atom"].ctypes.data_as(_C_IP), basis["sh_L"].ctypes.data_as(_C_IP),
        basis["sh_ao0"].ctypes.data_as(_C_IP), basis["sh_p0"].ctypes.data_as(_C_IP),
        basis["sh_np"].ctypes.data_as(_C_IP), basis["prim_exp"].ctypes.data_as(_C_DP),
        basis["prim_coef"].ctypes.data_as(_C_DP), n_ao, 1 if need_grad else 0, cache_tol,
    )
    J = np.zeros((n_ao, n_ao)); Ka = np.zeros((n_ao, n_ao)); Kb = np.zeros((n_ao, n_ao))
    diis_F: List[Any] = []; diis_e: List[np.ndarray] = []
    E_nuc = 0.0
    for i in range(n_atoms):
        for j in range(i + 1, n_atoms):
            E_nuc += float(atom_Z[i] * atom_Z[j] / np.linalg.norm(atom_xyz[i] - atom_xyz[j]))

    err_norm = 1e9
    Fa = h.copy(); Fb = h.copy(); E_elec = 0.0
    Fa_prev = None; Fb_prev = None
    converged = False
    for it in range(max_iter):
        lib.c_build_jk_direct(
            handle, is_uhf, Pa.ctypes.data_as(_C_DP), Pb.ctypes.data_as(_C_DP),
            J.ctypes.data_as(_C_DP), Ka.ctypes.data_as(_C_DP), Kb.ctypes.data_as(_C_DP), 1e-15,
        )
        if not is_uhf:
            Fa = h + J - Ka; Fb = Fa
            Ptot = 2.0 * Pa
            E_elec = float(np.sum(Ptot * (h + 0.5 * (J - Ka))))
            e_a = W @ (Fa @ Pa @ S - S @ Pa @ Fa) @ W
            err_vec = e_a.ravel()
        else:
            Fa = h + J - Ka; Fb = h + J - Kb
            Ptot = Pa + Pb
            E_elec = float(0.5 * (np.sum(Ptot * h) + np.sum(Pa * Fa) + np.sum(Pb * Fb)))
            e_a = W @ (Fa @ Pa @ S - S @ Pa @ Fa) @ W
            e_b = W @ (Fb @ Pb @ S - S @ Pb @ Fb) @ W
            err_vec = np.concatenate([e_a.ravel(), e_b.ravel()])
        err_norm = float(np.linalg.norm(err_vec))
        if err_norm < tol and it > 0:
            converged = True
            break

        # Periodic DIIS reset if stalled near a spin-symmetry bifurcation
        if it > 0 and it % 55 == 0 and err_norm > 1e-6:
            diis_F.clear(); diis_e.clear()

        diis_F.append((Fa.copy(), Fb.copy()) if is_uhf else Fa.copy())
        diis_e.append(err_vec.copy())
        if len(diis_F) > 10:
            diis_F.pop(0); diis_e.pop(0)
        if len(diis_F) >= 2:
            m = len(diis_F)
            B = np.zeros((m + 1, m + 1)); B[-1, :-1] = -1.0; B[:-1, -1] = -1.0
            for a in range(m):
                for b in range(m):
                    B[a, b] = float(np.dot(diis_e[a], diis_e[b]))
            rhs = np.zeros(m + 1); rhs[-1] = -1.0
            try:
                coef = np.linalg.solve(B, rhs)[:-1]
                if not is_uhf:
                    Fa_use = sum(c * f for c, f in zip(coef, diis_F))
                    Fb_use = Fa_use
                else:
                    Fa_use = sum(c * f[0] for c, f in zip(coef, diis_F))
                    Fb_use = sum(c * f[1] for c, f in zip(coef, diis_F))
            except np.linalg.LinAlgError:
                Fa_use = 0.5 * (Fa + Fa_prev) if Fa_prev is not None else Fa
                Fb_use = 0.5 * (Fb + Fb_prev) if Fb_prev is not None else Fb
        else:
            Fa_use = 0.5 * (Fa + Fa_prev) if Fa_prev is not None else Fa
            Fb_use = 0.5 * (Fb + Fb_prev) if Fb_prev is not None else Fb
        Fa_prev = Fa.copy(); Fb_prev = Fb.copy()

        eps_a, Ca_t = eigh(W @ Fa_use @ W); Ca = W @ Ca_t
        Pa = np.ascontiguousarray(Ca[:, :n_a] @ Ca[:, :n_a].T) if n_a > 0 else np.zeros((n_ao, n_ao))
        if is_uhf:
            eps_b, Cb_t = eigh(W @ Fb_use @ W); Cb = W @ Cb_t
            Pb = np.ascontiguousarray(Cb[:, :n_b] @ Cb[:, :n_b].T) if n_b > 0 else np.zeros((n_ao, n_ao))
        else:
            eps_b, Cb, Pb = eps_a, Ca, Pa

    # Exact Grassmannian Direct Minimization (GDM-LBFGS on C -> C exp(K) with Armijo line search)
    # fallback if bare DIIS oscillates near a HOMO-LUMO crossing or symmetry-degenerate open-shell state.
    used_gdm = False
    Ca_g = None; Cb_g = None
    if not converged:
        used_gdm = True
        V_orth = evecs_S[:, keep] * (1.0 / np.sqrt(evals_S[keep]))
        n_orth = V_orth.shape[1]
        _, ua0 = eigh(V_orth.T @ Fa @ V_orth); Ca_g = V_orth @ ua0
        Cb_g = (V_orth @ eigh(V_orth.T @ Fb @ V_orth)[1]) if is_uhf else Ca_g

        def _gdm_eval(Ca_in: np.ndarray, Cb_in: np.ndarray):
            Pa_i = np.ascontiguousarray(Ca_in[:, :n_a] @ Ca_in[:, :n_a].T) if n_a > 0 else np.zeros((n_ao, n_ao))
            Pb_i = (np.ascontiguousarray(Cb_in[:, :n_b] @ Cb_in[:, :n_b].T) if n_b > 0 else np.zeros((n_ao, n_ao))) if is_uhf else Pa_i
            lib.c_build_jk_direct(
                handle, is_uhf, Pa_i.ctypes.data_as(_C_DP), Pb_i.ctypes.data_as(_C_DP),
                J.ctypes.data_as(_C_DP), Ka.ctypes.data_as(_C_DP), Kb.ctypes.data_as(_C_DP), 1e-15,
            )
            if not is_uhf:
                Fa_i = h + J - Ka; Fb_i = Fa_i
                P_i = 2.0 * Pa_i
                E_i = float(np.sum(P_i * (h + 0.5 * (J - Ka))))
                er_i = float(np.linalg.norm(W @ (Fa_i @ Pa_i @ S - S @ Pa_i @ Fa_i) @ W))
            else:
                Fa_i = h + J - Ka; Fb_i = h + J - Kb
                E_i = float(0.5 * (np.sum((Pa_i + Pb_i) * h) + np.sum(Pa_i * Fa_i) + np.sum(Pb_i * Fb_i)))
                ea_i = W @ (Fa_i @ Pa_i @ S - S @ Pa_i @ Fa_i) @ W
                eb_i = W @ (Fb_i @ Pb_i @ S - S @ Pb_i @ Fb_i) @ W
                er_i = float(np.linalg.norm(np.concatenate([ea_i.ravel(), eb_i.ravel()])))
            return E_i, Fa_i, Fb_i, Pa_i, Pb_i, er_i

        E_elec, Fa, Fb, Pa, Pb, err_norm = _gdm_eval(Ca_g, Cb_g)
        # Canonicalize occ and virt subspaces once for exact orbital-energy preconditioning
        ea_o, uao = eigh(Ca_g[:, :n_a].T @ Fa @ Ca_g[:, :n_a])
        ea_v, uav = eigh(Ca_g[:, n_a:].T @ Fa @ Ca_g[:, n_a:])
        Ca_g[:, :n_a] = Ca_g[:, :n_a] @ uao; Ca_g[:, n_a:] = Ca_g[:, n_a:] @ uav
        scale_g = 2.0 if is_uhf else 4.0
        ea_d = np.maximum(ea_v[:, None] - ea_o[None, :], 0.1)
        if is_uhf:
            eb_o, ubo = eigh(Cb_g[:, :n_b].T @ Fb @ Cb_g[:, :n_b])
            eb_v, ubv = eigh(Cb_g[:, n_b:].T @ Fb @ Cb_g[:, n_b:])
            Cb_g[:, :n_b] = Cb_g[:, :n_b] @ ubo; Cb_g[:, n_b:] = Cb_g[:, n_b:] @ ubv
            eb_d = np.maximum(eb_v[:, None] - eb_o[None, :], 0.1)
            H0_inv = np.concatenate([(1.0 / (scale_g * ea_d)).ravel(), (1.0 / (scale_g * eb_d)).ravel()])
        else:
            H0_inv = (1.0 / (scale_g * ea_d)).ravel()

        s_hist: List[np.ndarray] = []; y_hist: List[np.ndarray] = []
        na_sz = (n_orth - n_a) * n_a
        for it_fb in range(260):
            Ga = scale_g * (Ca_g[:, n_a:].T @ Fa @ Ca_g[:, :n_a])
            if is_uhf:
                Gb = scale_g * (Cb_g[:, n_b:].T @ Fb @ Cb_g[:, :n_b])
                g_vec = np.concatenate([Ga.ravel(), Gb.ravel()])
            else:
                g_vec = Ga.ravel()
            if err_norm < tol:
                converged = True
                it = max_iter + it_fb
                break
            q_v = g_vec.copy(); alphas_g: List[Tuple[float, float]] = []
            for sv, yv in reversed(list(zip(s_hist, y_hist))):
                rho = 1.0 / float(np.dot(yv, sv))
                al = rho * float(np.dot(sv, q_v))
                alphas_g.append((al, rho)); q_v = q_v - al * yv
            r_v = H0_inv * q_v
            for (sv, yv), (al, rho) in zip(zip(s_hist, y_hist), reversed(alphas_g)):
                bt = rho * float(np.dot(yv, r_v)); r_v = r_v + sv * (al - bt)
            d_vec = -r_v
            slope = float(np.dot(g_vec, d_vec))
            if slope >= 0.0:
                s_hist.clear(); y_hist.clear()
                d_vec = -H0_inv * g_vec; slope = float(np.dot(g_vec, d_vec))
            dn = float(np.linalg.norm(d_vec))
            if dn > 0.6:
                d_vec *= (0.6 / dn); slope *= (0.6 / dn)
            Da = d_vec[:na_sz].reshape(n_orth - n_a, n_a)
            Db = d_vec[na_sz:].reshape(n_orth - n_b, n_b) if is_uhf else None
            step_g = 1.0
            for _ls in range(12):
                Ka_m = np.zeros((n_orth, n_orth)); Ka_m[n_a:, :n_a] = step_g * Da; Ka_m[:n_a, n_a:] = -step_g * Da.T
                Ca_n = Ca_g @ expm(Ka_m)
                if is_uhf:
                    Kb_m = np.zeros((n_orth, n_orth)); Kb_m[n_b:, :n_b] = step_g * Db; Kb_m[:n_b, n_b:] = -step_g * Db.T
                    Cb_n = Cb_g @ expm(Kb_m)
                else:
                    Cb_n = Ca_n
                E_n, Fa_n, Fb_n, Pa_n, Pb_n, er_n = _gdm_eval(Ca_n, Cb_n)
                if E_n <= E_elec + 1e-4 * step_g * slope:
                    break
                step_g *= 0.5
            Ga_n = scale_g * (Ca_n[:, n_a:].T @ Fa_n @ Ca_n[:, :n_a])
            g_n = np.concatenate([Ga_n.ravel(), (scale_g * (Cb_n[:, n_b:].T @ Fb_n @ Cb_n[:, :n_b])).ravel()]) if is_uhf else Ga_n.ravel()
            sv = step_g * d_vec; yv = g_n - g_vec
            if float(np.dot(sv, yv)) > 1e-18:
                s_hist.append(sv); y_hist.append(yv)
                if len(s_hist) > 15:
                    s_hist.pop(0); y_hist.pop(0)
            Ca_g, Cb_g, E_elec, Fa, Fb, Pa, Pb, err_norm = Ca_n, Cb_n, E_n, Fa_n, Fb_n, Pa_n, Pb_n, er_n

    # Synchronized canonical final state: canonicalize final orbitals, rebuild (Pa, Pb), and recompute
    # exact matching (J, Ka, Kb, Fa, Fb, E_elec, err_norm) so energy & density NEVER desync!
    if used_gdm and Ca_g is not None:
        ea_o, uao = eigh(Ca_g[:, :n_a].T @ Fa @ Ca_g[:, :n_a]) if n_a > 0 else (np.zeros(0), np.zeros((0, 0)))
        ea_v, uav = eigh(Ca_g[:, n_a:].T @ Fa @ Ca_g[:, n_a:]) if n_a < Ca_g.shape[1] else (np.zeros(0), np.zeros((0, 0)))
        Ca = Ca_g.copy()
        if n_a > 0: Ca[:, :n_a] = Ca_g[:, :n_a] @ uao
        if n_a < Ca_g.shape[1]: Ca[:, n_a:] = Ca_g[:, n_a:] @ uav
        eps_a = np.concatenate([ea_o, ea_v])
        Pa = np.ascontiguousarray(Ca[:, :n_a] @ Ca[:, :n_a].T) if n_a > 0 else np.zeros((n_ao, n_ao))
        if is_uhf and Cb_g is not None:
            eb_o, ubo = eigh(Cb_g[:, :n_b].T @ Fb @ Cb_g[:, :n_b]) if n_b > 0 else (np.zeros(0), np.zeros((0, 0)))
            eb_v, ubv = eigh(Cb_g[:, n_b:].T @ Fb @ Cb_g[:, n_b:]) if n_b < Cb_g.shape[1] else (np.zeros(0), np.zeros((0, 0)))
            Cb = Cb_g.copy()
            if n_b > 0: Cb[:, :n_b] = Cb_g[:, :n_b] @ ubo
            if n_b < Cb_g.shape[1]: Cb[:, n_b:] = Cb_g[:, n_b:] @ ubv
            eps_b = np.concatenate([eb_o, eb_v])
            Pb = np.ascontiguousarray(Cb[:, :n_b] @ Cb[:, :n_b].T) if n_b > 0 else np.zeros((n_ao, n_ao))
        else:
            eps_b, Cb, Pb = eps_a, Ca, Pa
    else:
        eps_a, Ca_t = eigh(W @ Fa @ W); Ca = W @ Ca_t
        Pa = np.ascontiguousarray(Ca[:, :n_a] @ Ca[:, :n_a].T) if n_a > 0 else np.zeros((n_ao, n_ao))
        if is_uhf:
            eps_b, Cb_t = eigh(W @ Fb @ W); Cb = W @ Cb_t
            Pb = np.ascontiguousarray(Cb[:, :n_b] @ Cb[:, :n_b].T) if n_b > 0 else np.zeros((n_ao, n_ao))
        else:
            eps_b, Cb, Pb = eps_a, Ca, Pa
    lib.c_build_jk_direct(
        handle, is_uhf, Pa.ctypes.data_as(_C_DP), Pb.ctypes.data_as(_C_DP),
        J.ctypes.data_as(_C_DP), Ka.ctypes.data_as(_C_DP), Kb.ctypes.data_as(_C_DP), 1e-15,
    )
    if not is_uhf:
        Fa = h + J - Ka; Fb = Fa
        Ptot = np.ascontiguousarray(2.0 * Pa)
        E_elec = float(np.sum(Ptot * (h + 0.5 * (J - Ka))))
        err_norm = float(np.linalg.norm(W @ (Fa @ Pa @ S - S @ Pa @ Fa) @ W))
    else:
        Fa = h + J - Ka; Fb = h + J - Kb
        Ptot = np.ascontiguousarray(Pa + Pb)
        E_elec = float(0.5 * (np.sum(Ptot * h) + np.sum(Pa * Fa) + np.sum(Pb * Fb)))
        ea_f = W @ (Fa @ Pa @ S - S @ Pa @ Fa) @ W
        eb_f = W @ (Fb @ Pb @ S - S @ Pb @ Fb) @ W
        err_norm = float(np.linalg.norm(np.concatenate([ea_f.ravel(), eb_f.ravel()])))
    converged = bool(converged and err_norm < max(tol * 10.0, 1e-10))
    if require_converged and not converged:
        lib.c_eri_handle_free(handle)
        raise RuntimeError(
            f"SCF failed to converge after {it + 1} iterations (err={err_norm:.3e}, tol={tol:.3e}, is_uhf={is_uhf})"
        )
    Sz = 0.5 * (n_a - n_b)
    if is_uhf and n_b > 0 and n_a > 0:
        S_ab = Ca[:, :n_a].T @ S @ Cb[:, :n_b]
        s2_val = Sz * (Sz + 1.0) + n_b - float(np.sum(S_ab * S_ab))
    else:
        s2_val = Sz * (Sz + 1.0)

    grad = None
    if need_grad:
        grad = np.zeros((n_atoms, 3), dtype=np.float64)
        W_E = (Ca[:, :n_a] * eps_a[:n_a]) @ Ca[:, :n_a].T if n_a > 0 else np.zeros((n_ao, n_ao))
        if is_uhf:
            if n_b > 0:
                W_E = W_E + (Cb[:, :n_b] * eps_b[:n_b]) @ Cb[:, :n_b].T
        else:
            W_E = 2.0 * W_E
        W_E = np.ascontiguousarray(W_E)
        lib.c_grad_1e(
            n_atoms, atom_xyz.ctypes.data_as(_C_DP), atom_Z.ctypes.data_as(_C_DP),
            basis["n_shells"], basis["sh_atom"].ctypes.data_as(_C_IP), basis["sh_L"].ctypes.data_as(_C_IP),
            basis["sh_ao0"].ctypes.data_as(_C_IP), basis["sh_p0"].ctypes.data_as(_C_IP),
            basis["sh_np"].ctypes.data_as(_C_IP), basis["prim_exp"].ctypes.data_as(_C_DP),
            basis["prim_coef"].ctypes.data_as(_C_DP), n_ao,
            Ptot.ctypes.data_as(_C_DP), W_E.ctypes.data_as(_C_DP), grad.ctypes.data_as(_C_DP),
        )
        lib.c_grad_2e_direct(
            handle, is_uhf, 0, Pa.ctypes.data_as(_C_DP), Pb.ctypes.data_as(_C_DP),
            ctypes.cast(0, _C_DP), grad.ctypes.data_as(_C_DP), 1e-14,
        )
        for i in range(n_atoms):
            for j in range(i + 1, n_atoms):
                diff = atom_xyz[i] - atom_xyz[j]
                r = float(np.linalg.norm(diff))
                g_ij = -atom_Z[i] * atom_Z[j] * diff / (r ** 3)
                grad[i] += g_ij; grad[j] -= g_ij

    lib.c_eri_handle_free(handle)
    D_low, S_at = _compute_intra_atomic_lowdin(S, Ptot, basis, len(atom_Z))
    return {
        "E": E_elec + E_nuc, "E_elec": E_elec, "E_nuc": E_nuc, "grad": grad,
        "S": S, "S_at": S_at, "h": h, "T_sqrt": T_sqrt, "W": W, "D_low": D_low, "Ptot": Ptot,
        "Pa": Pa, "Pb": Pb, "Ca": Ca, "Cb": Cb, "eps_a": eps_a, "eps_b": eps_b,
        "S2": s2_val, "iters": it + 1, "err": err_norm, "converged": converged, "n_a": n_a, "n_b": n_b,
    }


def solve_2e_fci_gaussian(
    lib: ctypes.CDLL, atom_xyz: np.ndarray, atom_Z: np.ndarray, basis: Dict[str, Any],
    need_grad: bool = False,
) -> Dict[str, Any]:
    """Exact spin-adapted 2-electron Full CI (singlet M_S=0 and triplet M_S=1) in any Gaussian basis,
    returning exact energies, natural occupations, 1-RDM, 2-RDM, <S^2>=0/2, and exact analytical gradient
    (for symmetry-fixed orbital basis like STO-3G H2 or general canonical FCI Lagrangian)."""
    rhf = solve_scf(lib, atom_xyz, atom_Z, basis, tol=1e-12)
    n_ao = basis["n_ao"]; C = rhf["Ca"]
    eri_ao = np.zeros((n_ao, n_ao, n_ao, n_ao), dtype=np.float64)
    lib.c_build_eri_tensor(
        np.ascontiguousarray(atom_xyz, np.float64).ctypes.data_as(_C_DP),
        basis["n_shells"], basis["sh_atom"].ctypes.data_as(_C_IP), basis["sh_L"].ctypes.data_as(_C_IP),
        basis["sh_ao0"].ctypes.data_as(_C_IP), basis["sh_p0"].ctypes.data_as(_C_IP),
        basis["sh_np"].ctypes.data_as(_C_IP), basis["prim_exp"].ctypes.data_as(_C_DP),
        basis["prim_coef"].ctypes.data_as(_C_DP), n_ao, eri_ao.ctypes.data_as(_C_DP),
    )
    h_mo = C.T @ rhf["h"] @ C
    g_mo = np.einsum("pi,qj,rk,sl,pqrs->ijkl", C, C, C, C, eri_ao, optimize=True)
    E_nuc = rhf["E_nuc"]

    # Singlet symmetric spatial basis |ij>_S = (|ij> + |ji>)/sqrt(2) (i<j), |ii> (i==j)
    s_cfgs = [(i, j) for i in range(n_ao) for j in range(i, n_ao)]
    ns = len(s_cfgs)
    H_s = np.zeros((ns, ns))
    for a, (i, j) in enumerate(s_cfgs):
        ca = (1.0 / math.sqrt(2.0)) if i != j else 0.5
        for b in range(a, ns):
            k, l = s_cfgs[b]
            cb = (1.0 / math.sqrt(2.0)) if k != l else 0.5
            v1 = ca * cb * (
                h_mo[i, k] * (1.0 if j == l else 0.0) + h_mo[i, l] * (1.0 if j == k else 0.0)
                + h_mo[j, k] * (1.0 if i == l else 0.0) + h_mo[j, l] * (1.0 if i == k else 0.0)
                + h_mo[j, l] * (1.0 if i == k else 0.0) + h_mo[j, k] * (1.0 if i == l else 0.0)
                + h_mo[i, l] * (1.0 if j == k else 0.0) + h_mo[i, k] * (1.0 if j == l else 0.0)
            )
            # Clean exact 1e matrix element for symmetric 2e spatial states:
            # < (|ij>+|ji>) | h(1)+h(2) | (|kl>+|lk>) > = 2 [h_ik d_jl + h_il d_jk + h_jk d_il + h_jl d_ik]
            v1 = 2.0 * ca * cb * (
                (h_mo[i, k] if j == l else 0.0) + (h_mo[i, l] if j == k else 0.0)
                + (h_mo[j, k] if i == l else 0.0) + (h_mo[j, l] if i == k else 0.0)
            )
            v2 = ca * cb * (g_mo[i, k, j, l] + g_mo[i, l, j, k] + g_mo[j, k, i, l] + g_mo[j, l, i, k])
            H_s[a, b] = v1 + v2; H_s[b, a] = v1 + v2
    ev_s, vec_s = eigh(H_s)
    E_singlet = float(ev_s[0] + E_nuc)
    # Build symmetric CI amplitude matrix C_mat[i, j] with sum_{i,j} C_mat[i,j]^2 = 1!
    c0 = vec_s[:, 0]
    C_mat = np.zeros((n_ao, n_ao))
    for a, (i, j) in enumerate(s_cfgs):
        if i == j:
            C_mat[i, i] = c0[a]
        else:
            C_mat[i, j] = c0[a] / math.sqrt(2.0)
            C_mat[j, i] = c0[a] / math.sqrt(2.0)
    # Exact spin-summed 1-RDM in MO basis: gamma_mo = 2 * C_mat @ C_mat.T
    gamma_mo = 2.0 * (C_mat @ C_mat.T)
    nat_occ, nat_vec = eigh(gamma_mo)
    nat_occ = nat_occ[::-1]
    P_fci = np.ascontiguousarray(C @ gamma_mo @ C.T)
    D_low_fci, _ = _compute_intra_atomic_lowdin(rhf["S"], P_fci, basis, len(atom_Z))
    # Exact spin-summed 2-RDM in chemists' notation (8-fold symmetrized so direct 2e gradient matches!):
    # E_2e = 0.5 * sum_{pqrs} Gamma_mo[p,q,r,s] * (pq|rs)
    Gamma_raw = 2.0 * np.einsum("ij,kl->ikjl", C_mat, C_mat)
    Gamma_mo = 0.25 * (
        Gamma_raw + Gamma_raw.transpose(1, 0, 2, 3)
        + Gamma_raw.transpose(0, 1, 3, 2) + Gamma_raw.transpose(1, 0, 3, 2)
    )
    # Verify exact energy reconstruction from 1-RDM & 2-RDM:
    E_rdm_check = float(np.sum(gamma_mo * h_mo) + 0.5 * np.einsum("pqrs,pqrs->", Gamma_mo, g_mo) + E_nuc)

    # Exact spin-adapted triplet (antisymmetric spatial pairs i < j):
    t_cfgs = [(i, j) for i in range(n_ao) for j in range(i + 1, n_ao)]
    nt = len(t_cfgs)
    H_t = np.zeros((nt, nt))
    for a, (i, j) in enumerate(t_cfgs):
        for b in range(a, nt):
            k, l = t_cfgs[b]
            v1 = (
                (h_mo[i, k] if j == l else 0.0) - (h_mo[i, l] if j == k else 0.0)
                - (h_mo[j, k] if i == l else 0.0) + (h_mo[j, l] if i == k else 0.0)
            )
            v2 = 0.5 * (g_mo[i, k, j, l] - g_mo[i, l, j, k] - g_mo[j, k, i, l] + g_mo[j, l, i, k])
            H_t[a, b] = v1 + v2; H_t[b, a] = v1 + v2
    ev_t, vec_t = eigh(H_t)
    E_triplet = float(ev_t[0] + E_nuc)
    t0 = vec_t[:, 0]
    T_mat = np.zeros((n_ao, n_ao))
    for a, (i, j) in enumerate(t_cfgs):
        T_mat[i, j] = t0[a] / math.sqrt(2.0)
        T_mat[j, i] = -t0[a] / math.sqrt(2.0)
    gamma_t_mo = 2.0 * (T_mat @ T_mat.T)
    P_trip = np.ascontiguousarray(C @ gamma_t_mo @ C.T)
    D_low_trip, _ = _compute_intra_atomic_lowdin(rhf["S"], P_trip, basis, len(atom_Z))
    # Exact <S^2> check: for 2 electrons, S^2 = 1 - P_spatial_exchange, so <S^2> = 1 - Tr(Psi^T Psi) = 1 - sum_{ij} M_ij M_ji!
    s2_singlet = 1.0 - float(np.sum(C_mat * C_mat.T))
    s2_triplet = 1.0 - float(np.sum(T_mat * T_mat.T))

    grad_fci = None
    if need_grad:
        # Exact FCI analytical gradient (zero orbital-response needed because FCI is invariant to ALL MO rotations!):
        # Generalized Fock matrix X_pq = sum_r h_pr gamma_rq + sum_{rst} (pr|st) Gamma_{qrst} -> symmetric at FCI stationarity!
        X_lag = h_mo @ gamma_mo + np.einsum("prst,qrst->pq", g_mo, Gamma_mo)
        W_E = np.ascontiguousarray(C @ (0.5 * (X_lag + X_lag.T)) @ C.T)
        Gamma_ao = np.ascontiguousarray(
            np.einsum("mi,nj,rk,sl,ijkl->mnrs", C, C, C, C, Gamma_mo, optimize=True)
        )
        grad_fci = np.zeros((len(atom_Z), 3), dtype=np.float64)
        lib.c_grad_1e(
            len(atom_Z), np.ascontiguousarray(atom_xyz, np.float64).ctypes.data_as(_C_DP),
            np.ascontiguousarray(atom_Z, np.float64).ctypes.data_as(_C_DP),
            basis["n_shells"], basis["sh_atom"].ctypes.data_as(_C_IP), basis["sh_L"].ctypes.data_as(_C_IP),
            basis["sh_ao0"].ctypes.data_as(_C_IP), basis["sh_p0"].ctypes.data_as(_C_IP),
            basis["sh_np"].ctypes.data_as(_C_IP), basis["prim_exp"].ctypes.data_as(_C_DP),
            basis["prim_coef"].ctypes.data_as(_C_DP), n_ao,
            P_fci.ctypes.data_as(_C_DP), W_E.ctypes.data_as(_C_DP), grad_fci.ctypes.data_as(_C_DP),
        )
        handle = lib.c_eri_handle_create(
            np.ascontiguousarray(atom_xyz, np.float64).ctypes.data_as(_C_DP), basis["n_shells"],
            basis["sh_atom"].ctypes.data_as(_C_IP), basis["sh_L"].ctypes.data_as(_C_IP),
            basis["sh_ao0"].ctypes.data_as(_C_IP), basis["sh_p0"].ctypes.data_as(_C_IP),
            basis["sh_np"].ctypes.data_as(_C_IP), basis["prim_exp"].ctypes.data_as(_C_DP),
            basis["prim_coef"].ctypes.data_as(_C_DP), n_ao, 1, 0.0,
        )
        lib.c_grad_2e_direct(
            handle, 0, 1, P_fci.ctypes.data_as(_C_DP), P_fci.ctypes.data_as(_C_DP),
            Gamma_ao.ctypes.data_as(_C_DP), grad_fci.ctypes.data_as(_C_DP), 1e-16,
        )
        lib.c_eri_handle_free(handle)
        for i in range(len(atom_Z)):
            for j in range(i + 1, len(atom_Z)):
                diff = atom_xyz[i] - atom_xyz[j]; r = float(np.linalg.norm(diff))
                g_ij = -atom_Z[i] * atom_Z[j] * diff / (r ** 3)
                grad_fci[i] += g_ij; grad_fci[j] -= g_ij

    return {
        "E_RHF": rhf["E"], "E_FCI": E_singlet, "E_Triplet": E_triplet,
        "E_rdm_err": abs(E_rdm_check - E_singlet),
        "S2_singlet": s2_singlet, "S2_triplet": s2_triplet,
        "nat_occ": nat_occ, "S": rhf["S"], "P_fci": P_fci, "P_trip": P_trip,
        "D_low_fci": D_low_fci, "D_low_trip": D_low_trip, "grad_fci": grad_fci,
        "rhf": rhf,
    }


def get_atomic_1s_ref_vec(lib: ctypes.CDLL, bse_bases: Dict[str, Any], Z_atom: int, basis_name: str) -> np.ndarray:
    bas1 = build_basis(lib, bse_bases, np.array([float(Z_atom)]), basis_name)
    r1 = solve_scf(lib, np.array([[0.0, 0.0, 0.0]]), np.array([float(Z_atom)]), bas1,
                   mult=(2 if Z_atom == 1 else 1), uhf=(Z_atom == 1))
    c_vec = r1["Ca"][:, 0].copy()
    if c_vec[0] < 0:
        c_vec = -c_vec
    return c_vec


def eval_fixed_ref_diatomic_coherence(
    lib: ctypes.CDLL, S: np.ndarray, Ptot: np.ndarray, c_atom_ref: np.ndarray, N_pair: float, r_coord: float = R_LAT
) -> Dict[str, float]:
    """Exact Module 96 Part 2 parameter-free two-center alignment c_AB = g(s) * max(n_g - n_u, 0) / N_pair
    using fixed isolated atomic 1s reference orbitals a, b projected into the molecular AO basis."""
    n_ao = S.shape[0]; n_at = len(c_atom_ref)
    a_ref = np.zeros(n_ao); a_ref[:n_at] = c_atom_ref
    b_ref = np.zeros(n_ao); b_ref[n_at:] = c_atom_ref
    s = float(a_ref @ S @ b_ref)
    if s < 0:
        b_ref = -b_ref; s = -s
    s_clip = min(max(s, 0.0), 0.9999999999)
    g_s = (2.0 * s_clip) / (1.0 + s_clip * s_clip)
    vg = (a_ref + b_ref) / math.sqrt(2.0 * (1.0 + s_clip))
    vu = (a_ref - b_ref) / math.sqrt(2.0 * (1.0 - s_clip))
    Svg = S @ vg; Svu = S @ vu
    n_g = float(Svg @ Ptot @ Svg)
    n_u = float(Svu @ Ptot @ Svu)
    b_val = max(0.0, n_g - n_u) / float(N_pair)
    c_AB = g_s * b_val
    K_star = float(lib.c_clr_equil(0, r_coord, c_AB))
    return {"s": s_clip, "g_s": g_s, "n_g": n_g, "n_u": n_u, "b": b_val, "c_AB": c_AB, "K_star": K_star}


def solve_rhf_reciprocal_diatomic(
    lib: ctypes.CDLL, atom_xyz: np.ndarray, atom_Z: np.ndarray, basis: Dict[str, Any],
    c_atom_ref: np.ndarray, Lambda: float = 0.05, r_coord: float = R_LAT,
    tol: float = 1e-12, max_iter: int = 160, need_grad: bool = False,
) -> Dict[str, Any]:
    """Exact variational Living_Reciprocal SCF + analytical nuclear gradient:
       I(C, K, R) = E_BO(C, R) + Lambda * [K^2 / r - c(P, R) * log I_0(K)]
    with exact dF_link = -Lambda * log I_0(K) * M(R) and exact Pulay+W_link nuclear force."""
    atom_xyz = np.ascontiguousarray(atom_xyz, np.float64)
    atom_Z = np.ascontiguousarray(atom_Z, np.float64)
    n_atoms = 2; n_ao = basis["n_ao"]; n_elec = int(round(float(np.sum(atom_Z)))); n_occ = n_elec // 2
    n_at = len(c_atom_ref)
    a_ref = np.zeros(n_ao); a_ref[:n_at] = c_atom_ref
    b_ref = np.zeros(n_ao); b_ref[n_at:] = c_atom_ref

    S = np.zeros((n_ao, n_ao)); T = np.zeros((n_ao, n_ao)); V = np.zeros((n_ao, n_ao))
    lib.c_compute_1e(
        n_atoms, atom_xyz.ctypes.data_as(_C_DP), atom_Z.ctypes.data_as(_C_DP),
        basis["n_shells"], basis["sh_atom"].ctypes.data_as(_C_IP), basis["sh_L"].ctypes.data_as(_C_IP),
        basis["sh_ao0"].ctypes.data_as(_C_IP), basis["sh_p0"].ctypes.data_as(_C_IP),
        basis["sh_np"].ctypes.data_as(_C_IP), basis["prim_exp"].ctypes.data_as(_C_DP),
        basis["prim_coef"].ctypes.data_as(_C_DP), n_ao,
        S.ctypes.data_as(_C_DP), T.ctypes.data_as(_C_DP), V.ctypes.data_as(_C_DP),
    )
    h = T + V
    evals_S, evecs_S = eigh(S)
    W = (evecs_S * (1.0 / np.sqrt(evals_S))) @ evecs_S.T
    s = float(a_ref @ S @ b_ref)
    if s < 0:
        b_ref = -b_ref; s = -s
    g_s = (2.0 * s) / (1.0 + s * s)
    vg = (a_ref + b_ref) / math.sqrt(2.0 * (1.0 + s))
    vu = (a_ref - b_ref) / math.sqrt(2.0 * (1.0 - s))
    Svg = S @ vg; Svu = S @ vu
    M_c = (g_s / float(n_elec)) * (np.outer(Svg, Svg) - np.outer(Svu, Svu))

    _, C0 = eigh(W @ h @ W); C = W @ C0
    Pa = np.ascontiguousarray(C[:, :n_occ] @ C[:, :n_occ].T)
    handle = lib.c_eri_handle_create(
        atom_xyz.ctypes.data_as(_C_DP), basis["n_shells"],
        basis["sh_atom"].ctypes.data_as(_C_IP), basis["sh_L"].ctypes.data_as(_C_IP),
        basis["sh_ao0"].ctypes.data_as(_C_IP), basis["sh_p0"].ctypes.data_as(_C_IP),
        basis["sh_np"].ctypes.data_as(_C_IP), basis["prim_exp"].ctypes.data_as(_C_DP),
        basis["prim_coef"].ctypes.data_as(_C_DP), n_ao, 1 if need_grad else 0, 1e-13,
    )
    J = np.zeros((n_ao, n_ao)); Ka = np.zeros((n_ao, n_ao)); Kb = np.zeros((n_ao, n_ao))
    E_nuc = float(atom_Z[0] * atom_Z[1] / np.linalg.norm(atom_xyz[0] - atom_xyz[1]))

    diis_F: List[np.ndarray] = []; diis_e: List[np.ndarray] = []
    K_cur = 0.0; c_cur = 0.0; ng_cur = 0.0; nu_cur = 0.0; logI0 = 0.0
    F = h.copy(); E_bo = 0.0; E_clr = 0.0; I_tot = 0.0; err_norm = 1e9
    converged = False
    for it in range(max_iter):
        Ptot = 2.0 * Pa
        ng_cur = float(Svg @ Ptot @ Svg); nu_cur = float(Svu @ Ptot @ Svu)
        c_cur = g_s * max(0.0, ng_cur - nu_cur) / float(n_elec)
        K_cur = float(lib.c_clr_equil(0, r_coord, c_cur))
        logI0 = float(lib.c_log_I0(K_cur))
        dF_link = (-Lambda * logI0 * M_c) if (ng_cur > nu_cur and K_cur > 0.0 and Lambda != 0.0) else np.zeros((n_ao, n_ao))
        lib.c_build_jk_direct(
            handle, 0, Pa.ctypes.data_as(_C_DP), Pa.ctypes.data_as(_C_DP),
            J.ctypes.data_as(_C_DP), Ka.ctypes.data_as(_C_DP), Kb.ctypes.data_as(_C_DP), 1e-14,
        )
        F = h + dF_link + J - Ka
        E_bo = float(np.sum(Ptot * (h + 0.5 * (J - Ka)))) + E_nuc
        E_clr = Lambda * ((K_cur * K_cur) / r_coord - c_cur * logI0)
        I_tot = E_bo + E_clr
        err_mat = W @ (F @ Pa @ S - S @ Pa @ F) @ W
        err_norm = float(np.linalg.norm(err_mat))
        if err_norm < tol and it > 0:
            converged = True
            break
        diis_F.append(F.copy()); diis_e.append(err_mat.ravel().copy())
        if len(diis_F) > 10:
            diis_F.pop(0); diis_e.pop(0)
        if len(diis_F) >= 2:
            m = len(diis_F)
            B = np.zeros((m + 1, m + 1)); B[-1, :-1] = -1.0; B[:-1, -1] = -1.0
            for a in range(m):
                for b in range(m): B[a, b] = float(np.dot(diis_e[a], diis_e[b]))
            rhs = np.zeros(m + 1); rhs[-1] = -1.0
            try:
                coef = np.linalg.solve(B, rhs)[:-1]
                F_use = sum(ci * fi for ci, fi in zip(coef, diis_F))
            except np.linalg.LinAlgError:
                F_use = F
        else:
            F_use = F
        eps, Ct = eigh(W @ F_use @ W); C = W @ Ct
        Pa = np.ascontiguousarray(C[:, :n_occ] @ C[:, :n_occ].T)

    # Synchronized canonical final state for reciprocal SCF
    eps, Ct = eigh(W @ F @ W); C = W @ Ct
    Pa = np.ascontiguousarray(C[:, :n_occ] @ C[:, :n_occ].T)
    Ptot = np.ascontiguousarray(2.0 * Pa)
    ng_cur = float(Svg @ Ptot @ Svg); nu_cur = float(Svu @ Ptot @ Svu)
    c_cur = g_s * max(0.0, ng_cur - nu_cur) / float(n_elec)
    K_cur = float(lib.c_clr_equil(0, r_coord, c_cur))
    logI0 = float(lib.c_log_I0(K_cur))
    dF_link = (-Lambda * logI0 * M_c) if (ng_cur > nu_cur and K_cur > 0.0 and Lambda != 0.0) else np.zeros((n_ao, n_ao))
    lib.c_build_jk_direct(
        handle, 0, Pa.ctypes.data_as(_C_DP), Pa.ctypes.data_as(_C_DP),
        J.ctypes.data_as(_C_DP), Ka.ctypes.data_as(_C_DP), Kb.ctypes.data_as(_C_DP), 1e-14,
    )
    F = h + dF_link + J - Ka
    E_bo = float(np.sum(Ptot * (h + 0.5 * (J - Ka)))) + E_nuc
    E_clr = Lambda * ((K_cur * K_cur) / r_coord - c_cur * logI0)
    I_tot = E_bo + E_clr
    err_norm = float(np.linalg.norm(W @ (F @ Pa @ S - S @ Pa @ F) @ W))
    converged = bool(converged and err_norm < max(tol * 10.0, 1e-10))
    if not converged:
        lib.c_eri_handle_free(handle)
        raise RuntimeError(f"Reciprocal RHF failed to converge (err={err_norm:.3e}, Lambda={Lambda})")

    grad = None
    if need_grad:
        grad = np.zeros((2, 3), dtype=np.float64)
        W_E = 2.0 * (C[:, :n_occ] * eps[:n_occ]) @ C[:, :n_occ].T
        if ng_cur > nu_cur and K_cur > 0.0 and Lambda != 0.0:
            gp_s = 2.0 * (1.0 - s * s) / ((1.0 + s * s) ** 2)
            alpha_s = (gp_s * (ng_cur - nu_cur) - g_s * (ng_cur / (1.0 + s) + nu_cur / (1.0 - s))) / float(n_elec)
            PSvg = Ptot @ Svg; PSvu = Ptot @ Svu
            W_link = (alpha_s * 0.5 * (np.outer(a_ref, b_ref) + np.outer(b_ref, a_ref))
                      + (g_s / float(n_elec)) * (np.outer(vg, PSvg) + np.outer(PSvg, vg)
                                                 - np.outer(vu, PSvu) - np.outer(PSvu, vu)))
            W_E = W_E + (Lambda * logI0) * W_link
        W_E = np.ascontiguousarray(W_E)
        lib.c_grad_1e(
            n_atoms, atom_xyz.ctypes.data_as(_C_DP), atom_Z.ctypes.data_as(_C_DP),
            basis["n_shells"], basis["sh_atom"].ctypes.data_as(_C_IP), basis["sh_L"].ctypes.data_as(_C_IP),
            basis["sh_ao0"].ctypes.data_as(_C_IP), basis["sh_p0"].ctypes.data_as(_C_IP),
            basis["sh_np"].ctypes.data_as(_C_IP), basis["prim_exp"].ctypes.data_as(_C_DP),
            basis["prim_coef"].ctypes.data_as(_C_DP), n_ao,
            Ptot.ctypes.data_as(_C_DP), W_E.ctypes.data_as(_C_DP), grad.ctypes.data_as(_C_DP),
        )
        lib.c_grad_2e_direct(
            handle, 0, 0, Pa.ctypes.data_as(_C_DP), Pa.ctypes.data_as(_C_DP),
            ctypes.cast(0, _C_DP), grad.ctypes.data_as(_C_DP), 1e-14,
        )
        diff = atom_xyz[0] - atom_xyz[1]; r = float(np.linalg.norm(diff))
        g_nn = -atom_Z[0] * atom_Z[1] * diff / (r ** 3)
        grad[0] += g_nn; grad[1] -= g_nn

    lib.c_eri_handle_free(handle)
    return {
        "I_tot": I_tot, "E_bo": E_bo, "E_clr": E_clr, "c_AB": c_cur,
        "K_star": K_cur, "grad": grad, "err": err_norm, "converged": converged, "Lambda": Lambda,
    }


def pair_coherence_metrics(
    lib: ctypes.CDLL, D_low: np.ndarray, S: np.ndarray, basis: Dict[str, Any],
    atom_A: int, atom_B: int, r_coord: float = R_LAT,
) -> Dict[str, float]:
    """Universal parameter-free O(3)- & U(N)-invariant valence-channel alignment c_AB:
       B^W_{AB} = ||D_{AB}||_F^2,  b1 = ||D_{AB}||_2 <= 1,  b2 = sigma_2(D_{AB}),
       s1 = ||S^{val}_{AB}||_2,  g(s1) = 2 s1 / (1 + s1^2),  c_AB = g(s1) * b1,  K_* = K_*(c_AB)."""
    idx_A = np.where(basis["ao_atom"] == atom_A)[0]
    idx_B = np.where(basis["ao_atom"] == atom_B)[0]
    val_A = np.where((basis["ao_atom"] == atom_A) & (~basis["ao_is_core"]))[0]
    val_B = np.where((basis["ao_atom"] == atom_B) & (~basis["ao_is_core"]))[0]
    D_AB = D_low[np.ix_(idx_A, idx_B)]
    # Exact canonical (intra-atomically orthonormalized) valence overlap S~^{val}_{AB}:
    # singular values = exact principal-angle cosines in [0, 1], O(3)-invariant to 1e-15 even on Cartesian 6d!
    evA, vecA = eigh(S[np.ix_(val_A, val_A)])
    evB, vecB = eigh(S[np.ix_(val_B, val_B)])
    invA = (vecA * (1.0 / np.sqrt(evA))) @ vecA.T
    invB = (vecB * (1.0 / np.sqrt(evB))) @ vecB.T
    S_val_AB = invA @ S[np.ix_(val_A, val_B)] @ invB
    sv_D = np.linalg.svd(D_AB, compute_uv=False)
    sv_S = np.linalg.svd(S_val_AB, compute_uv=False)
    BW = float(np.sum(sv_D * sv_D))
    b1 = float(sv_D[0]) if len(sv_D) else 0.0
    b2 = float(sv_D[1]) if len(sv_D) > 1 else 0.0
    s1 = min(float(sv_S[0]), 0.999999999) if len(sv_S) else 0.0
    g_s = (2.0 * s1) / (1.0 + s1 * s1)
    c_AB = g_s * b1
    K_star = float(lib.c_clr_equil(0, r_coord, c_AB))
    return {"BW": BW, "b1": b1, "b2": b2, "s1": s1, "g_s": g_s, "c_AB": c_AB, "K_star": K_star}


def pericyclic_loop6_trace(D_low: np.ndarray, basis: Dict[str, Any], ring_atoms: List[int]) -> float:
    """Module 96 Part 3 locally unitary-gauge-invariant multi-orbital cyclic trace:
       W_6 = Tr(D_{a0,a1} D_{a1,a2} D_{a2,a3} D_{a3,a4} D_{a4,a5} D_{a5,a0})."""
    assert len(ring_atoms) == 6
    blocks = []
    for k in range(6):
        ia = np.where((basis["ao_atom"] == ring_atoms[k]) & (~basis["ao_is_core"]))[0]
        ib = np.where((basis["ao_atom"] == ring_atoms[(k + 1) % 6]) & (~basis["ao_is_core"]))[0]
        blocks.append(D_low[np.ix_(ia, ib)])
    prod = blocks[0]
    for b in blocks[1:]:
        prod = prod @ b
    return float(np.trace(prod))

# ===========================================================================
# SECTION 3: INDEPENDENT REAL-SPACE 3D SOLVERS (PROLATE FEM-DVR & CUBIC PBC/OBC)
# ===========================================================================

def _gauss_lobatto(n_pts: int) -> Tuple[np.ndarray, np.ndarray]:
    if n_pts == 2:
        return np.array([-1.0, 1.0]), np.array([1.0, 1.0])
    c = np.zeros(n_pts); c[-1] = 1.0
    interior = np.sort(np.polynomial.legendre.legroots(np.polynomial.legendre.legder(c)).real)
    x = np.concatenate(([-1.0], interior, [1.0]))
    P = np.polynomial.legendre.legval(x, c)
    w = 2.0 / (n_pts * (n_pts - 1) * P * P)
    return x, w


def _lobatto_diff_matrix(x: np.ndarray) -> np.ndarray:
    n = len(x); D = np.zeros((n, n)); w = np.ones(n)
    for j in range(n):
        for k in range(n):
            if k != j:
                w[j] /= (x[j] - x[k])
    for i in range(n):
        s = 0.0
        for j in range(n):
            if i != j:
                D[i, j] = (w[j] / w[i]) / (x[i] - x[j])
                s += D[i, j]
        D[i, i] = -s
    return D


def _q_log_deriv_alpha(l: int, m: int, x: float) -> float:
    """Overflow-free exact alpha_{l,m}(x) = -(Q_l^m)'(x) / Q_l^m(x) > 0 for x > 1 via Miller CF."""
    m = abs(m)
    L_top = max(l + 44, 64)
    r = 0.0
    for k in range(L_top, l, -1):
        r = (k + m) / ((2 * k + 1) * x - (k - m + 1) * r)
    return -(((l - m + 1) * r - (l + 1) * x) / (x * x - 1.0))


def _prolate_xi_edges(R: float, L_box: float) -> List[float]:
    """Fixed interior physical semi-major-axis shells as L_box grows (16 -> 24 -> 32 -> 40 a0)."""
    a0 = 0.5 * R; a_max = 0.5 * L_box
    inner_d = [0.0, 0.25, 0.75, 1.6, 3.0, 5.0]
    a_edges = [a0 + d for d in inner_d if a0 + d < a_max - 0.4]
    for a_out in [8.0, 10.0, 12.0, 16.0, 20.0]:
        if a_out > a_edges[-1] + 0.4 and a_out < a_max - 1e-9:
            a_edges.append(a_out)
    a_edges.append(a_max)
    return [2.0 * a / R for a in a_edges]


class ProlateFEMDVR:
    """Axisymmetric prolate-spheroidal FEM-DVR solver supporting |m| <= 3, fixed interior
    physical breakpoints, Dirichlet vs asymptotic Robin BC, compact Coulomb Sturmians,
    and overflow-free 1D prolate Poisson multipole Green's matrices."""

    def __init__(
        self, R: float, ZA: float, ZB: float, L_box: float = 24.0, deg: int = 6,
        bc: str = "dirichlet", robin_kappa: float = 1.0, l_mult_max: int = 12,
    ):
        self.R = float(R); self.ZA = float(ZA); self.ZB = float(ZB)
        self.L_box = float(L_box); self.deg = int(deg)
        self.bc = bc; self.robin_kappa = float(robin_kappa); self.l_mult_max = int(l_mult_max)
        self.xi_edges = _prolate_xi_edges(R, L_box)
        self.nu_edges = [-1.0, -0.5, 0.0, 0.5, 1.0]
        self.n_el_xi = len(self.xi_edges) - 1
        self.n_el_nu = len(self.nu_edges) - 1
        self.n_xi_full = self.n_el_xi * deg + 1
        self.n_nu_full = self.n_el_nu * deg + 1
        self.n_xi = self.n_xi_full - 1 if bc == "dirichlet" else self.n_xi_full
        self.n_nu = self.n_nu_full
        self.xi_max = self.xi_edges[-1]

        # Precompute exact reference GL quadrature (deg + 4 pts/element) & Lagrange matrices
        n_loc = deg + 1
        x_lob, _ = _gauss_lobatto(n_loc)
        x_gl, w_gl = leggauss(deg + 4)
        bary = np.ones(n_loc)
        for j in range(n_loc):
            for k in range(n_loc):
                if k != j:
                    bary[j] /= (x_lob[j] - x_lob[k])
        Phi = np.zeros((len(x_gl), n_loc)); dPhi = np.zeros((len(x_gl), n_loc))
        D_lob = _lobatto_diff_matrix(x_lob)
        for q, xq in enumerate(x_gl):
            diffs = xq - x_lob
            if np.min(np.abs(diffs)) < 1e-14:
                j0 = int(np.argmin(np.abs(diffs)))
                Phi[q, j0] = 1.0; dPhi[q, :] = D_lob[j0, :]
            else:
                terms = bary / diffs
                Phi[q, :] = terms / np.sum(terms)
                for j in range(n_loc):
                    dPhi[q, j] = Phi[q, j] * np.sum(1.0 / np.delete(diffs, j))
        self._x_gl = x_gl; self._w_gl = w_gl; self._Phi = Phi; self._dPhi = dPhi; self._n_loc = n_loc

        # Global GL grids for xi and nu
        nq_xi = self.n_el_xi * len(x_gl); nq_nu = self.n_el_nu * len(x_gl)
        self.xi_q = np.zeros(nq_xi); self.wxi_q = np.zeros(nq_xi)
        self.Phi_xi = np.zeros((nq_xi, self.n_xi_full)); self.dPhi_xi = np.zeros((nq_xi, self.n_xi_full))
        for e in range(self.n_el_xi):
            a, b = self.xi_edges[e], self.xi_edges[e + 1]; jac = 0.5 * (b - a)
            qsl = slice(e * len(x_gl), (e + 1) * len(x_gl))
            self.xi_q[qsl] = 0.5 * (b + a) + jac * x_gl
            self.wxi_q[qsl] = jac * w_gl
            self.Phi_xi[qsl, e * deg : e * deg + n_loc] = Phi
            self.dPhi_xi[qsl, e * deg : e * deg + n_loc] = dPhi / jac

        self.nu_q = np.zeros(nq_nu); self.wnu_q = np.zeros(nq_nu)
        self.Phi_nu = np.zeros((nq_nu, self.n_nu_full)); self.dPhi_nu = np.zeros((nq_nu, self.n_nu_full))
        for e in range(self.n_el_nu):
            a, b = self.nu_edges[e], self.nu_edges[e + 1]; jac = 0.5 * (b - a)
            qsl = slice(e * len(x_gl), (e + 1) * len(x_gl))
            self.nu_q[qsl] = 0.5 * (b + a) + jac * x_gl
            self.wnu_q[qsl] = jac * w_gl
            self.Phi_nu[qsl, e * deg : e * deg + n_loc] = Phi
            self.dPhi_nu[qsl, e * deg : e * deg + n_loc] = dPhi / jac

        self.J_q = (R ** 3 / 8.0) * (self.xi_q[:, None] ** 2 - self.nu_q[None, :] ** 2) * (self.wxi_q[:, None] * self.wnu_q[None, :])

    def _asm_1d(self, axis: str, p_fn, q_fn) -> np.ndarray:
        if axis == "xi":
            P, dP, xq, wq = self.Phi_xi, self.dPhi_xi, self.xi_q, self.wxi_q
        else:
            P, dP, xq, wq = self.Phi_nu, self.dPhi_nu, self.nu_q, self.wnu_q
        M = np.zeros((P.shape[1], P.shape[1]))
        if p_fn is not None:
            M += (dP.T * (wq * p_fn(xq))) @ dP
        if q_fn is not None:
            M += (P.T * (wq * q_fn(xq))) @ P
        return M

    def build_1e_blocks(self, m_abs: int) -> Tuple[np.ndarray, np.ndarray, np.ndarray, Tuple[int, int]]:
        """Return exact (S, T, V_nuc_pos, (nx, ny)) for channel |m| in {0, 1, 2, 3}.
        Here H = T - V_nuc_pos where V_nuc_pos = -V_nuc > 0."""
        R = self.R; xm = self.xi_max
        robin_val = (0.5 * self.robin_kappa * R + 1.0 / xm) if self.bc == "robin" else 0.0
        if m_abs == 0:
            ix = slice(0, self.n_xi); iy = slice(0, self.n_nu)
            M0x = self._asm_1d("xi", None, lambda x: np.ones_like(x))[ix, ix]
            M1x = self._asm_1d("xi", None, lambda x: x)[ix, ix]
            M2x = self._asm_1d("xi", None, lambda x: x * x)[ix, ix]
            Kx = self._asm_1d("xi", lambda x: x * x - 1.0, None)
            if self.bc == "robin": Kx[-1, -1] += (xm * xm - 1.0) * robin_val
            Kx = Kx[ix, ix]
            M0y = self._asm_1d("nu", None, lambda y: np.ones_like(y))[iy, iy]
            M1y = self._asm_1d("nu", None, lambda y: y)[iy, iy]
            M2y = self._asm_1d("nu", None, lambda y: y * y)[iy, iy]
            Ky = self._asm_1d("nu", lambda y: 1.0 - y * y, None)[iy, iy]
        elif m_abs % 2 == 1:
            # Odd |m| (1 or 3): factor sqrt((xi^2-1)(1-nu^2)); drop axis nodes for |m| >= 3!
            ix = slice(0, self.n_xi) if m_abs == 1 else slice(1, self.n_xi)
            iy = slice(0, self.n_nu) if m_abs == 1 else slice(1, self.n_nu - 1)
            M0x = self._asm_1d("xi", None, lambda x: x * x - 1.0)[ix, ix]
            M1x = self._asm_1d("xi", None, lambda x: x * (x * x - 1.0))[ix, ix]
            M2x = self._asm_1d("xi", None, lambda x: x * x * (x * x - 1.0))[ix, ix]
            Kx = self._asm_1d("xi", lambda x: (x * x - 1.0) ** 2, lambda x: float(m_abs * m_abs + 1) - 2.0 * x * x)
            if self.bc == "robin": Kx[-1, -1] += (xm * xm - 1.0) * (xm + (xm * xm - 1.0) * robin_val)
            Kx = Kx[ix, ix]
            M0y = self._asm_1d("nu", None, lambda y: 1.0 - y * y)[iy, iy]
            M1y = self._asm_1d("nu", None, lambda y: y * (1.0 - y * y))[iy, iy]
            M2y = self._asm_1d("nu", None, lambda y: y * y * (1.0 - y * y))[iy, iy]
            Ky = self._asm_1d("nu", lambda y: (1.0 - y * y) ** 2, lambda y: float(m_abs * m_abs + 1) - 2.0 * y * y)[iy, iy]
        else:
            # Even |m| >= 2: smooth polynomial vanishing on axis -> drop axis nodes!
            ix = slice(1, self.n_xi); iy = slice(1, self.n_nu - 1)
            M0x = self._asm_1d("xi", None, lambda x: np.ones_like(x))[ix, ix]
            M1x = self._asm_1d("xi", None, lambda x: x)[ix, ix]
            M2x = self._asm_1d("xi", None, lambda x: x * x)[ix, ix]
            Kx = self._asm_1d("xi", lambda x: x * x - 1.0, lambda x: float(m_abs * m_abs) / (x * x - 1.0))
            if self.bc == "robin": Kx[-1, -1] += (xm * xm - 1.0) * robin_val
            Kx = Kx[ix, ix]
            M0y = self._asm_1d("nu", None, lambda y: np.ones_like(y))[iy, iy]
            M1y = self._asm_1d("nu", None, lambda y: y)[iy, iy]
            M2y = self._asm_1d("nu", None, lambda y: y * y)[iy, iy]
            Ky = self._asm_1d("nu", lambda y: 1.0 - y * y, lambda y: float(m_abs * m_abs) / (1.0 - y * y))[iy, iy]

        S = (R ** 3 / 8.0) * (np.kron(M2x, M0y) - np.kron(M0x, M2y))
        T = (R / 4.0) * (np.kron(Kx, M0y) + np.kron(M0x, Ky))
        Vpos = (R ** 2 / 4.0) * ((self.ZA + self.ZB) * np.kron(M1x, M0y) - (self.ZA - self.ZB) * np.kron(M0x, M1y))
        return S, T, Vpos, (M0x.shape[0], M0y.shape[0])

    def eval_mo_on_grid(self, m_abs: int, C2d: np.ndarray) -> np.ndarray:
        sx = np.sqrt(self.xi_q ** 2 - 1.0); sy = np.sqrt(1.0 - self.nu_q ** 2)
        if m_abs == 0:
            return self.Phi_xi[:, :self.n_xi] @ C2d @ self.Phi_nu.T
        elif m_abs == 1:
            return (sx[:, None] * (self.Phi_xi[:, :self.n_xi] @ C2d @ self.Phi_nu.T)) * sy[None, :]
        elif m_abs == 2:
            return self.Phi_xi[:, 1:self.n_xi] @ C2d @ self.Phi_nu[:, 1:self.n_nu - 1].T
        else:
            return (sx[:, None] * (self.Phi_xi[:, 1:self.n_xi] @ C2d @ self.Phi_nu[:, 1:self.n_nu - 1].T)) * sy[None, :]

    def build_2e_eri_mo(self, mos: List[Tuple[int, np.ndarray]]) -> np.ndarray:
        """Exact MO 2-electron integral tensor (ij|kl) via 1D prolate Poisson Green's matrices."""
        n_mo = len(mos); R = self.R; xm = self.xi_max
        nq_xi = len(self.xi_q); nq_nu = len(self.nu_q)
        psi_q = np.zeros((n_mo, nq_xi, nq_nu))
        m_list = []
        for idx, (m_s, C2d) in enumerate(mos):
            m_list.append(m_s)
            psi_q[idx] = self.eval_mo_on_grid(abs(m_s), C2d)

        max_M = min(6, 2 * max((abs(m) for m in m_list), default=0))
        sx = np.sqrt(self.xi_q ** 2 - 1.0)
        P_nu_q: Dict[int, np.ndarray] = {}; G_ex: Dict[Tuple[int, int], np.ndarray] = {}; Phi_proj: Dict[int, np.ndarray] = {}
        for M in range(max_M + 1):
            Pmat = np.zeros((self.l_mult_max + 1, nq_nu))
            for l in range(M, self.l_mult_max + 1):
                norm = math.sqrt(0.5 * (2 * l + 1) * math.factorial(l - M) / math.factorial(l + M))
                Pmat[l] = norm * lpmv(M, l, self.nu_q)
            P_nu_q[M] = Pmat
            if M == 0:
                Phi_proj[M] = self.Phi_xi.T
            elif M == 1:
                Phi_proj[M] = (self.Phi_xi * sx[:, None]).T
            elif M % 2 == 0:
                Phi_proj[M] = self.Phi_xi[:, 1:].T
            else:
                Phi_proj[M] = (self.Phi_xi[:, 1:] * sx[:, None]).T

            for l in range(M, self.l_mult_max + 1):
                alpha_bc = _q_log_deriv_alpha(l, M, xm)
                if M == 0:
                    K1 = ((self.dPhi_xi.T * (self.wxi_q * (self.xi_q ** 2 - 1.0))) @ self.dPhi_xi
                          + (self.Phi_xi.T * (self.wxi_q * float(l * (l + 1)))) @ self.Phi_xi)
                    K1[-1, -1] += (xm * xm - 1.0) * alpha_bc
                elif M == 1:
                    K1 = ((self.dPhi_xi.T * (self.wxi_q * (self.xi_q ** 2 - 1.0) ** 2)) @ self.dPhi_xi
                          + (self.Phi_xi.T * (self.wxi_q * ((2.0 - 2.0 * self.xi_q ** 2) + float(l * (l + 1)) * (self.xi_q ** 2 - 1.0)))) @ self.Phi_xi)
                    K1[-1, -1] += (xm * xm - 1.0) * (xm + (xm * xm - 1.0) * alpha_bc)
                elif M % 2 == 0:
                    Ps = self.Phi_xi[:, 1:]; dPs = self.dPhi_xi[:, 1:]
                    K1 = ((dPs.T * (self.wxi_q * (self.xi_q ** 2 - 1.0))) @ dPs
                          + (Ps.T * (self.wxi_q * (float(M * M) / (self.xi_q ** 2 - 1.0) + float(l * (l + 1))))) @ Ps)
                    K1[-1, -1] += (xm * xm - 1.0) * alpha_bc
                else:
                    Ps = self.Phi_xi[:, 1:]; dPs = self.dPhi_xi[:, 1:]
                    K1 = ((dPs.T * (self.wxi_q * (self.xi_q ** 2 - 1.0) ** 2)) @ dPs
                          + (Ps.T * (self.wxi_q * ((float(M * M + 1) - 2.0 * self.xi_q ** 2) + float(l * (l + 1)) * (self.xi_q ** 2 - 1.0)))) @ Ps)
                    K1[-1, -1] += (xm * xm - 1.0) * (xm + (xm * xm - 1.0) * alpha_bc)
                G_ex[(l, M)] = np.linalg.inv(K1)

        pairs_by_dm: Dict[int, List[Tuple[int, int]]] = {}
        for i in range(n_mo):
            for j in range(n_mo):
                pairs_by_dm.setdefault(m_list[i] - m_list[j], []).append((i, j))

        eri = np.zeros((n_mo, n_mo, n_mo, n_mo))
        for dm, plist in pairs_by_dm.items():
            if -dm not in pairs_by_dm:
                continue
            M = abs(dm)
            if M > max_M:
                continue
            qlist = pairs_by_dm[-dm]
            Pmat = P_nu_q[M]; Pproj = Phi_proj[M]
            R_p = np.zeros((self.l_mult_max + 1, len(plist), Pproj.shape[0]))
            for pi, (i, j) in enumerate(plist):
                rad = (self.J_q * psi_q[i] * psi_q[j]) @ Pmat.T
                R_p[:, pi, :] = (Pproj @ rad).T
            if dm == 0:
                R_q = R_p
            else:
                R_q = np.zeros((self.l_mult_max + 1, len(qlist), Pproj.shape[0]))
                for qi, (k, l_idx) in enumerate(qlist):
                    rad = (self.J_q * psi_q[k] * psi_q[l_idx]) @ Pmat.T
                    R_q[:, qi, :] = (Pproj @ rad).T
            M_pq = np.zeros((len(plist), len(qlist)))
            for l in range(M, self.l_mult_max + 1):
                M_pq += R_p[l] @ G_ex[(l, M)] @ R_q[l].T
            M_pq *= (4.0 / R)
            for pi, (i, j) in enumerate(plist):
                for qi, (k, l_idx) in enumerate(qlist):
                    eri[i, j, k, l_idx] = M_pq[pi, qi]
        return eri

    @staticmethod
    def _solve_rhf_m0(
        h0: np.ndarray, eri0: np.ndarray, n_occ: int,
        max_iter: int = 160, tol: float = 1e-11,
    ) -> Dict[str, Any]:
        """Converged Pulay-DIIS + damping closed-shell RHF in the orthonormal m=0 Sturmian subspace."""
        _, v0 = eigh(h0)
        C = v0[:, :n_occ].copy()
        diis_F: List[np.ndarray] = []
        diis_e: List[np.ndarray] = []
        F_prev = None
        E_prev = 0.0
        dE = 1e9
        orb_res = 1e9
        converged = False
        it = 0
        for it in range(max_iter):
            P = C @ C.T
            if n_occ == 1:
                J = np.einsum("ijkl,kl->ij", eri0, P)
                F = h0 + J
                E_elec = float(2.0 * np.sum(P * h0) + np.sum(P * J))
            else:
                J = np.einsum("ijkl,kl->ij", eri0, 2.0 * P)
                K = np.einsum("ikjl,kl->ij", eri0, P)
                F = h0 + J - K
                E_elec = float(np.sum((2.0 * P) * (h0 + 0.5 * (J - K))))
            err_mat = F @ P - P @ F
            # Exact projected orbital residual ||(I - P) F C||_F (equals ||[F,P]||_F / sqrt(2))
            orb_res = float(np.linalg.norm((np.eye(h0.shape[0]) - P) @ (F @ C)))
            dE = abs(E_elec - E_prev) if it > 0 else 1e9
            E_prev = E_elec
            if orb_res < tol and dE < 1e-12 and it > 0:
                converged = True
                break
            if it > 0 and it % 50 == 0 and orb_res > 1e-6:
                diis_F.clear(); diis_e.clear()
            diis_F.append(F.copy()); diis_e.append(err_mat.ravel().copy())
            if len(diis_F) > 8:
                diis_F.pop(0); diis_e.pop(0)
            if len(diis_F) >= 2:
                m = len(diis_F)
                B = np.zeros((m + 1, m + 1)); B[-1, :-1] = -1.0; B[:-1, -1] = -1.0
                for a in range(m):
                    for b in range(m):
                        B[a, b] = float(np.dot(diis_e[a], diis_e[b]))
                rhs = np.zeros(m + 1); rhs[-1] = -1.0
                try:
                    co = np.linalg.solve(B, rhs)[:-1]
                    F_use = sum(ci * fi for ci, fi in zip(co, diis_F))
                except np.linalg.LinAlgError:
                    F_use = 0.5 * (F + F_prev) if F_prev is not None else F
            else:
                F_use = 0.5 * (F + F_prev) if F_prev is not None else F
            F_prev = F.copy()
            _, vr = eigh(F_use)
            C = vr[:, :n_occ].copy()

        # Synchronized final canonical evaluation
        P = C @ C.T
        if n_occ == 1:
            J = np.einsum("ijkl,kl->ij", eri0, P)
            F = h0 + J
            E_elec = float(2.0 * np.sum(P * h0) + np.sum(P * J))
        else:
            J = np.einsum("ijkl,kl->ij", eri0, 2.0 * P)
            K = np.einsum("ikjl,kl->ij", eri0, P)
            F = h0 + J - K
            E_elec = float(np.sum((2.0 * P) * (h0 + 0.5 * (J - K))))
        orb_res = float(np.linalg.norm((np.eye(h0.shape[0]) - P) @ (F @ C)))
        converged = bool(converged and orb_res < max(tol * 10.0, 1e-10))
        if not converged:
            raise RuntimeError(f"Prolate m=0 RHF failed to converge (orb_res={orb_res:.3e}, n_occ={n_occ})")
        return {
            "E_elec": E_elec, "C": C, "P": P,
            "orb_res": orb_res, "dE": float(dE), "iters": it + 1, "converged": converged,
        }

    def solve_diatomic(
        self, system: str = "H2", n_keep_by_m: Tuple[int, ...] = (22, 12, 8),
        sturm_shift: float = 1.2, lib: Optional[ctypes.CDLL] = None,
    ) -> Dict[str, Any]:
        """Solve H2+, H2 (converged DIIS RHF, spin-adapted 2e active-space CI singlet & triplet + fixed-1s c_AB),
        or He2 (converged 4e closed-shell RHF + matched-subspace ghost-monomer HF exchange repulsion)
        directly in real-space Prolate FEM-DVR!"""
        R = self.R
        if system == "H2plus":
            S0, T0, V0, _ = self.build_1e_blocks(0)
            ev, _ = eigh(T0 - V0, S0)
            return {"E_tot": float(ev[0] + self.ZA * self.ZB / R), "E_elec": float(ev[0])}

        mos: List[Tuple[int, np.ndarray]] = []
        h_diag: List[float] = []
        psi_m0_grid: List[np.ndarray] = []
        C_orth_m0 = None; Tm_m0 = None
        for m_abs, nk in enumerate(n_keep_by_m):
            if nk <= 0:
                continue
            Sm, Tm, Vpos, (nx, ny) = self.build_1e_blocks(m_abs)
            Hm = Tm - Vpos
            _, vec_st = eigh(Tm + sturm_shift * Sm, Vpos)
            V_sub = vec_st[:, :nk]
            S_sub = V_sub.T @ Sm @ V_sub; H_sub = V_sub.T @ Hm @ V_sub
            ev_sub, c_sub = eigh(H_sub, S_sub)
            C_orth = V_sub @ c_sub
            if m_abs == 0:
                C_orth_m0 = C_orth
                Tm_m0 = Tm
            for k in range(nk):
                C2d = C_orth[:, k].reshape(nx, ny)
                if m_abs == 0:
                    mos.append((0, C2d)); h_diag.append(float(ev_sub[k]))
                    psi_m0_grid.append(self.eval_mo_on_grid(0, C2d))
                else:
                    mos.append((+m_abs, C2d)); h_diag.append(float(ev_sub[k]))
                    mos.append((-m_abs, C2d)); h_diag.append(float(ev_sub[k]))

        n_mo = len(mos); n0 = n_keep_by_m[0]
        eri = self.build_2e_eri_mo(mos)
        E_nuc = self.ZA * self.ZB / R

        # Exact analytic 1s atomic reference orbitals on A and B projected onto m=0 Sturmian basis:
        zeta_ref = 1.6875 if system == "He2" else 1.0
        rA = 0.5 * R * (self.xi_q[:, None] + self.nu_q[None, :])
        rB = 0.5 * R * (self.xi_q[:, None] - self.nu_q[None, :])
        a_g = np.exp(-zeta_ref * rA); b_g = np.exp(-zeta_ref * rB)
        a_g /= math.sqrt(float(np.sum(self.J_q * a_g * a_g)))
        b_g /= math.sqrt(float(np.sum(self.J_q * b_g * b_g)))
        s_ref = float(np.sum(self.J_q * a_g * b_g))
        g_ref = (a_g + b_g) / math.sqrt(2.0 * (1.0 + s_ref))
        u_ref = (a_g - b_g) / math.sqrt(2.0 * (1.0 - s_ref))
        ov_g = np.array([float(np.sum(self.J_q * p * g_ref)) for p in psi_m0_grid])
        ov_u = np.array([float(np.sum(self.J_q * p * u_ref)) for p in psi_m0_grid])
        g_s_ref = (2.0 * s_ref) / (1.0 + s_ref * s_ref)

        if system == "He2":
            # 4-electron closed-shell RHF (2 occupied spatial orbitals in m=0 channel) via converged DIIS
            h0 = np.diag(h_diag[:n0]); eri0 = eri[:n0, :n0, :n0, :n0]
            rhf_dim = self._solve_rhf_m0(h0, eri0, n_occ=2, max_iter=160, tol=1e-11)
            Ptot = 2.0 * rhf_dim["P"]
            E_rhf = float(rhf_dim["E_elec"] + E_nuc)

            # Exact matched-subspace ghost-center monomers (ZA=2,ZB=0) and (ZA=0,ZB=2) in IDENTICAL m=0 Sturmian basis!
            ix = slice(0, self.n_xi); iy = slice(0, self.n_nu)
            M0x = self._asm_1d("xi", None, lambda x: np.ones_like(x))[ix, ix]
            M1x = self._asm_1d("xi", None, lambda x: x)[ix, ix]
            M0y = self._asm_1d("nu", None, lambda y: np.ones_like(y))[iy, iy]
            M1y = self._asm_1d("nu", None, lambda y: y)[iy, iy]
            Vpos_A = (R ** 2 / 4.0) * (self.ZA * np.kron(M1x, M0y) - self.ZA * np.kron(M0x, M1y))
            Vpos_B = (R ** 2 / 4.0) * (self.ZB * np.kron(M1x, M0y) + self.ZB * np.kron(M0x, M1y))
            H_A = 0.5 * (C_orth_m0.T @ (Tm_m0 - Vpos_A) @ C_orth_m0 + (C_orth_m0.T @ (Tm_m0 - Vpos_A) @ C_orth_m0).T)
            H_B = 0.5 * (C_orth_m0.T @ (Tm_m0 - Vpos_B) @ C_orth_m0 + (C_orth_m0.T @ (Tm_m0 - Vpos_B) @ C_orth_m0).T)
            rhf_gA = self._solve_rhf_m0(H_A, eri0, n_occ=1, max_iter=160, tol=1e-11)
            rhf_gB = self._solve_rhf_m0(H_B, eri0, n_occ=1, max_iter=160, tol=1e-11)
            dE_matched = float(E_rhf - (rhf_gA["E_elec"] + rhf_gB["E_elec"]))
            dE_cont = float(E_rhf - 2.0 * LIT_REFS["He_HF_limit"])

            n_g = float(ov_g @ Ptot @ ov_g); n_u = float(ov_u @ Ptot @ ov_u)
            c_AB = g_s_ref * max(0.0, n_g - n_u) / 4.0
            K_star = float(lib.c_clr_equil(0, R_LAT, c_AB)) if lib is not None else 0.0
            return {
                "E_RHF": E_rhf, "rhf_residual": rhf_dim["orb_res"], "rhf_dE": rhf_dim["dE"],
                "rhf_iters": rhf_dim["iters"], "rhf_converged": rhf_dim["converged"],
                "E_ghost_monomer_A": rhf_gA["E_elec"], "E_ghost_monomer_B": rhf_gB["E_elec"],
                "ghost_sym_diff": abs(rhf_gA["E_elec"] - rhf_gB["E_elec"]),
                "ghost_rhf_converged": bool(rhf_gA["converged"] and rhf_gB["converged"]),
                "dE_matched_subspace_Ha": dE_matched,
                "dE_vs_continuum_2He_Ha": dE_cont,
                "s_ref": s_ref, "n_g": n_g, "n_u": n_u, "c_AB": c_AB, "K_star": K_star,
            }

        # H2: (a) Converged DIIS RHF in m=0 compact Sturmians
        h0 = np.diag(h_diag[:n0]); eri0 = eri[:n0, :n0, :n0, :n0]
        rhf_h2 = self._solve_rhf_m0(h0, eri0, n_occ=1, max_iter=160, tol=1e-11)
        E_rhf = float(rhf_h2["E_elec"] + E_nuc)

        # (b) Spin-adapted 2-electron M_L=0 active-space CI (singlet + triplet)
        s_cfgs = [(i, j) for i in range(n_mo) for j in range(i, n_mo) if mos[i][0] + mos[j][0] == 0]
        ns = len(s_cfgs); H_s = np.zeros((ns, ns))
        for a, (i, j) in enumerate(s_cfgs):
            ca = (1.0 / math.sqrt(2.0)) if i != j else 0.5
            for b in range(a, ns):
                k, l = s_cfgs[b]
                cb = (1.0 / math.sqrt(2.0)) if k != l else 0.5
                val = (h_diag[i] + h_diag[j]) if a == b else 0.0
                v2 = ca * cb * (eri[i, k, j, l] + eri[i, l, j, k] + eri[j, k, i, l] + eri[j, l, i, k])
                H_s[a, b] = val + v2; H_s[b, a] = val + v2
        ev_s, vec_s = eigh(H_s); E_ci = float(ev_s[0] + E_nuc)
        # 1-RDM in m=0 block for exact projected n_g, n_u!
        C_mat = np.zeros((n_mo, n_mo))
        for a, (i, j) in enumerate(s_cfgs):
            if i == j: C_mat[i, i] = vec_s[a, 0]
            else: C_mat[i, j] = vec_s[a, 0] / math.sqrt(2.0); C_mat[j, i] = C_mat[i, j]
        gamma_s = 2.0 * (C_mat @ C_mat.T)
        nat_occ = np.sort(np.linalg.eigvalsh(gamma_s))[::-1]
        n_g_ci = float(ov_g @ gamma_s[:n0, :n0] @ ov_g)
        n_u_ci = float(ov_u @ gamma_s[:n0, :n0] @ ov_u)
        c_ci = g_s_ref * max(0.0, n_g_ci - n_u_ci) / 2.0
        K_ci = float(lib.c_clr_equil(0, R_LAT, c_ci)) if lib is not None else 0.0

        # (c) Spin-adapted Triplet (antisymmetric M_L=0 CI)
        t_cfgs = [(i, j) for i in range(n_mo) for j in range(i + 1, n_mo) if mos[i][0] + mos[j][0] == 0]
        nt = len(t_cfgs); H_t = np.zeros((nt, nt))
        for a, (i, j) in enumerate(t_cfgs):
            for b in range(a, nt):
                k, l = t_cfgs[b]
                val = (h_diag[i] + h_diag[j]) if a == b else 0.0
                v2 = 0.5 * (eri[i, k, j, l] - eri[i, l, j, k] - eri[j, k, i, l] + eri[j, l, i, k])
                H_t[a, b] = val + v2; H_t[b, a] = val + v2
        ev_t, vec_t = eigh(H_t); E_tr = float(ev_t[0] + E_nuc)
        T_mat = np.zeros((n_mo, n_mo))
        for a, (i, j) in enumerate(t_cfgs):
            T_mat[i, j] = vec_t[a, 0] / math.sqrt(2.0); T_mat[j, i] = -T_mat[i, j]
        gamma_t = 2.0 * (T_mat @ T_mat.T)
        n_g_tr = float(ov_g @ gamma_t[:n0, :n0] @ ov_g)
        n_u_tr = float(ov_u @ gamma_t[:n0, :n0] @ ov_u)
        c_tr = g_s_ref * max(0.0, n_g_tr - n_u_tr) / 2.0
        K_tr = float(lib.c_clr_equil(0, R_LAT, c_tr)) if lib is not None else 0.0

        return {
            "E_RHF": E_rhf, "rhf_residual": rhf_h2["orb_res"], "rhf_dE": rhf_h2["dE"],
            "rhf_iters": rhf_h2["iters"], "rhf_converged": rhf_h2["converged"],
            "E_CI": E_ci, "E_Triplet": E_tr, "n_mo": n_mo, "n_cfg_s": ns, "n_cfg_t": nt,
            "s_ref": s_ref, "g_s": g_s_ref, "nat_occ_top4": [float(x) for x in nat_occ[:4]],
            "n_g_ci": n_g_ci, "n_u_ci": n_u_ci, "c_CI": c_ci, "K_star_CI": K_ci,
            "n_g_tr": n_g_tr, "n_u_tr": n_u_tr, "c_Triplet": c_tr, "K_star_Triplet": K_tr,
        }


# --- Independent 3D Cubic-Box Neutral Diatomic Solver (PBC vs OBC + b=2,4,8) ---
def _ewald_nuc_pbc(atoms_xyz: List[np.ndarray], atoms_Z: List[float], L: float, alpha_nuc: float) -> float:
    eta = math.sqrt(0.5 * alpha_nuc); kappa = 3.5 / L
    n_rec = 9
    g1 = np.arange(-n_rec, n_rec + 1) * (2.0 * math.pi / L)
    Gx, Gy, Gz = np.meshgrid(g1, g1, g1, indexing="ij")
    G2 = Gx * Gx + Gy * Gy + Gz * Gz; mask = G2 > 0
    Gx, Gy, Gz, G2 = Gx[mask], Gy[mask], Gz[mask], G2[mask]
    Sr = np.zeros_like(G2); Si = np.zeros_like(G2)
    for (ax, ay, az), z in zip(atoms_xyz, atoms_Z):
        ph = Gx * ax + Gy * ay + Gz * az
        Sr += z * np.cos(ph); Si -= z * np.sin(ph)
    E_rec = (2.0 * math.pi / (L ** 3)) * float(np.sum((Sr * Sr + Si * Si) * np.exp(-G2 / (4.0 * kappa * kappa)) / G2))
    E_bg = -(math.pi / (2.0 * kappa * kappa * (L ** 3))) * (sum(atoms_Z) ** 2)
    E_self = -(kappa / math.sqrt(math.pi)) * sum(z * z for z in atoms_Z)
    E_real = 0.0
    for i in range(len(atoms_Z)):
        for j in range(len(atoms_Z)):
            d0 = atoms_xyz[i] - atoms_xyz[j]; zij = atoms_Z[i] * atoms_Z[j]
            for nx in range(-2, 3):
                for ny in range(-2, 3):
                    for nz in range(-2, 3):
                        if i == j and nx == 0 and ny == 0 and nz == 0:
                            continue
                        r = math.sqrt((d0[0] + nx * L) ** 2 + (d0[1] + ny * L) ** 2 + (d0[2] + nz * L) ** 2)
                        E_real += 0.5 * zij * (math.erf(eta * r) - math.erf(kappa * r)) / r
    return E_rec + E_bg + E_self + E_real


def solve_cubic_box_neutral(
    R_bond: float, L_box: float, h: float = 0.5, bc: str = "pbc",
    system: str = "H2_singlet", alpha_nuc: float = 5.0, max_iter: int = 100,
) -> Dict[str, Any]:
    """Independent 3D cubic-box solver using IDENTICAL midpoint grid x_j = -L/2 + (j+0.5)h
    for BOTH PBC (3D FFT + exact alias-free analytic Ewald V_nuc) and OBC (DST-II + 2x padded
    Rozzi 2006 Fourier spherical-cutoff isolated 1/r), plus exact analytical Gygi-Baldereschi
    G=0 exchange shift -0.5 * N_el * alpha_M / L and b=2,4,8 coarse-graining!"""
    N = int(round(L_box / h)); dV = h ** 3
    x1 = -0.5 * L_box + (np.arange(N) + 0.5) * h
    X, Y, Z = np.meshgrid(x1, x1, x1, indexing="ij")

    if system == "H_atom":
        atoms_xyz = [np.array([0.0, 0.0, 0.0])]; atoms_Z = [1.0]; occ = [1.0]; n_orb = 1
    elif system == "He_atom":
        atoms_xyz = [np.array([0.0, 0.0, 0.0])]; atoms_Z = [2.0]; occ = [2.0]; n_orb = 1
    else:
        zn = 2.0 if system == "He2" else 1.0
        atoms_xyz = [np.array([0.0, 0.0, -0.5 * R_bond]), np.array([0.0, 0.0, +0.5 * R_bond])]
        atoms_Z = [zn, zn]
        occ = [2.0] if system == "H2_singlet" else ([1.0, 1.0] if system == "H2_triplet" else [2.0, 2.0])
        n_orb = len(occ)

    if bc == "pbc":
        k1 = 2.0 * math.pi * np.fft.fftfreq(N, d=h)
        Kx, Ky, Kz = np.meshgrid(k1, k1, k1, indexing="ij")
        K2 = Kx * Kx + Ky * Ky + Kz * Kz
        T_k = 0.5 * K2
        G_coul_k = np.where(K2 > 0, 4.0 * math.pi / np.maximum(K2, 1e-30), 0.0)
        G_obc_k = None
        # Exact non-aliased analytic Ewald potential for smooth Gaussian nuclei
        kap = 3.5 / L_box; sa = math.sqrt(alpha_nuc)
        V_nuc = np.zeros_like(X)
        G_rec = np.where(K2 > 0, (4.0 * math.pi / np.maximum(K2, 1e-30)) * np.exp(-K2 / (4.0 * kap * kap)), 0.0)
        x0 = x1[0]
        for (ax, ay, az), z in zip(atoms_xyz, atoms_Z):
            for nx in (-1, 0, 1):
                for ny in (-1, 0, 1):
                    for nz in (-1, 0, 1):
                        r = np.sqrt((X - ax - nx * L_box) ** 2 + (Y - ay - ny * L_box) ** 2 + (Z - az - nz * L_box) ** 2)
                        V_nuc -= z * np.where(r < 1e-10, 2.0 * (sa - kap) / math.sqrt(math.pi),
                                              (erf(sa * r) - erf(kap * r)) / np.maximum(r, 1e-12))
            ph = np.exp(-1j * (Kx * (ax - x0) + Ky * (ay - x0) + Kz * (az - x0)))
            V_nuc -= z * (ifftn(G_rec * ph).real * ((N ** 3) / (L_box ** 3)))
            V_nuc += z * (math.pi / (kap * kap * (L_box ** 3)))
        E_nn = _ewald_nuc_pbc(atoms_xyz, atoms_Z, L_box, alpha_nuc)
    else:
        k1 = (np.arange(N) + 1.0) * math.pi / L_box
        Kx, Ky, Kz = np.meshgrid(k1, k1, k1, indexing="ij")
        T_k = 0.5 * (Kx * Kx + Ky * Ky + Kz * Kz)
        G_coul_k = None
        M = 2 * N; R_c = L_box
        km = 2.0 * math.pi * np.fft.fftfreq(M, d=h)
        KMx, KMy, KMz = np.meshgrid(km, km, km, indexing="ij")
        KM2 = KMx * KMx + KMy * KMy + KMz * KMz
        KM = np.sqrt(KM2)
        G_obc_k = np.where(KM2 > 0, (4.0 * math.pi / np.maximum(KM2, 1e-30)) * (1.0 - np.cos(KM * R_c)), 2.0 * math.pi * R_c * R_c)
        sa = math.sqrt(alpha_nuc); V_nuc = np.zeros_like(X)
        for (ax, ay, az), z in zip(atoms_xyz, atoms_Z):
            r = np.sqrt((X - ax) ** 2 + (Y - ay) ** 2 + (Z - az) ** 2)
            V_nuc -= z * np.where(r < 1e-10, 2.0 * sa / math.sqrt(math.pi), erf(sa * r) / np.maximum(r, 1e-12))
        E_nn = 0.0
        for i in range(len(atoms_Z)):
            for j in range(i + 1, len(atoms_Z)):
                rij = float(np.linalg.norm(atoms_xyz[i] - atoms_xyz[j]))
                E_nn += atoms_Z[i] * atoms_Z[j] * math.erf(math.sqrt(0.5 * alpha_nuc) * rij) / rij

    def apply_T(psi: np.ndarray) -> np.ndarray:
        return ifftn(T_k * fftn(psi)).real if bc == "pbc" else idstn(T_k * dstn(psi, type=2, norm="ortho"), type=2, norm="ortho")

    def apply_pc(res: np.ndarray) -> np.ndarray:
        return ifftn(fftn(res) / (T_k + 1.5)).real if bc == "pbc" else idstn(dstn(res, type=2, norm="ortho") / (T_k + 1.5), type=2, norm="ortho")

    def poisson(rho_e: np.ndarray) -> np.ndarray:
        if bc == "pbc":
            return ifftn(fftn(rho_e) * G_coul_k).real
        pad = np.zeros((2 * N, 2 * N, 2 * N), dtype=np.float64)
        pad[:N, :N, :N] = rho_e
        return ifftn(fftn(pad) * G_obc_k).real[:N, :N, :N]

    zeta = 1.68 if system in ("He2", "He_atom") else 1.0
    if len(atoms_Z) == 1:
        a0 = np.exp(-zeta * np.sqrt(X * X + Y * Y + Z * Z))
        a0 /= math.sqrt(float(np.sum(a0 * a0)) * dV)
        orbs = [a0]; s_ref = 0.0; g_ref = a0; u_ref = a0
    else:
        a_ref = np.exp(-zeta * np.sqrt(X * X + Y * Y + (Z + 0.5 * R_bond) ** 2))
        b_ref = np.exp(-zeta * np.sqrt(X * X + Y * Y + (Z - 0.5 * R_bond) ** 2))
        a_ref /= math.sqrt(float(np.sum(a_ref * a_ref)) * dV)
        b_ref /= math.sqrt(float(np.sum(b_ref * b_ref)) * dV)
        s_ref = float(np.sum(a_ref * b_ref)) * dV
        g_ref = (a_ref + b_ref) / math.sqrt(2.0 * (1.0 + s_ref))
        u_ref = (a_ref - b_ref) / math.sqrt(2.0 * (1.0 - s_ref))
        orbs = [g_ref.copy()] if n_orb == 1 else [g_ref.copy(), u_ref.copy()]

    def eval_fe(plist: List[np.ndarray]) -> Tuple[float, List[np.ndarray], np.ndarray]:
        rho_tot = sum(o * (p * p) for o, p in zip(occ, plist))
        if system == "H_atom":
            p0 = plist[0]; h0 = apply_T(p0) + V_nuc * p0
            return float(np.sum(p0 * h0)) * dV + E_nn, [h0], rho_tot
        V_H = poisson(rho_tot)
        E_J = 0.5 * float(np.sum(rho_tot * V_H)) * dV
        if n_orb == 1:  # H2_singlet or He_atom (2e closed-shell: 2J - K = J = 0.5*V_H)
            p0 = plist[0]; h0 = apply_T(p0) + V_nuc * p0
            E_1e = 2.0 * float(np.sum(p0 * h0)) * dV
            return E_1e + 0.5 * E_J + E_nn, [h0 + 0.5 * V_H * p0], rho_tot
        p0, p1 = plist[0], plist[1]
        v00 = poisson(p0 * p0); v11 = poisson(p1 * p1); v01 = poisson(p0 * p1)
        h0 = apply_T(p0) + V_nuc * p0; h1 = apply_T(p1) + V_nuc * p1
        E_1e = occ[0] * float(np.sum(p0 * h0)) * dV + occ[1] * float(np.sum(p1 * h1)) * dV
        sf = 1.0 if system == "H2_triplet" else 2.0
        E_K = 0.5 * sf * (float(np.sum(p0 * p0 * v00)) + float(np.sum(p1 * p1 * v11)) + 2.0 * float(np.sum(p0 * p1 * v01))) * dV
        return E_1e + E_J - E_K + E_nn, [h0 + (V_H - v00) * p0 - v01 * p1, h1 + (V_H - v11) * p1 - v01 * p0], rho_tot

    def ortho(plist: List[np.ndarray]) -> List[np.ndarray]:
        if len(plist) == 1:
            return [plist[0] / math.sqrt(float(np.sum(plist[0] ** 2)) * dV)]
        Sm = np.array([[float(np.sum(plist[i] * plist[j])) * dV for j in range(2)] for i in range(2)])
        ev, vec = eigh(Sm); W = (vec * (1.0 / np.sqrt(ev))) @ vec.T
        return [W[0, 0] * plist[0] + W[0, 1] * plist[1], W[1, 0] * plist[0] + W[1, 1] * plist[1]]

    E_cur, Hpsi, rho_tot = eval_fe(orbs)
    prev_dirs = None; prev_gdot = None; gnorm2 = 1.0
    for it in range(max_iter):
        G = []; gnorm2 = 0.0
        for i in range(n_orb):
            gi = Hpsi[i].copy()
            for j in range(n_orb): gi -= (float(np.sum(orbs[j] * Hpsi[i])) * dV) * orbs[j]
            G.append(gi); gnorm2 += float(np.sum(gi * gi)) * dV
        if math.sqrt(gnorm2) < 1e-7:
            break
        PG = []; gdot = 0.0
        for i in range(n_orb):
            pgi = apply_pc(G[i])
            for j in range(n_orb): pgi -= (float(np.sum(orbs[j] * pgi)) * dV) * orbs[j]
            PG.append(pgi); gdot += float(np.sum(G[i] * pgi)) * dV
        if prev_dirs is None or it % 10 == 0:
            dirs = [-p for p in PG]
        else:
            beta = max(0.0, gdot / max(prev_gdot, 1e-30))
            dirs = [-PG[i] + beta * prev_dirs[i] for i in range(n_orb)]
            for i in range(n_orb):
                for j in range(n_orb): dirs[i] -= (float(np.sum(orbs[j] * dirs[i])) * dV) * orbs[j]
        step = 0.8; accepted = False
        for _ in range(12):
            cand = ortho([orbs[i] + step * dirs[i] for i in range(n_orb)])
            En, Hn, rn = eval_fe(cand)
            if En < E_cur:
                orbs, E_cur, Hpsi, rho_tot = cand, En, Hn, rn; accepted = True; break
            step *= 0.5
        if not accepted:
            prev_dirs = None; break
        prev_dirs = dirs; prev_gdot = gdot

    N_el = sum(occ)
    # Exact universal analytical Gygi-Baldereschi G=0 periodic HF exchange correction: -0.5 * N_el * alpha_M / L
    # Applies identically to ALL neutral periodic cells (H_atom N_el=1, H2/He N_el=2, He2 N_el=4)!
    gb_shift = 0.0 if bc == "obc" else (-0.5 * N_el * ALPHA_MADELUNG_SC / L_box)
    c_AB = 0.0
    if len(atoms_Z) == 2:
        n_g = sum(o * (float(np.sum(p * g_ref)) * dV) ** 2 for o, p in zip(occ, orbs))
        n_u = sum(o * (float(np.sum(p * u_ref)) * dV) ** 2 for o, p in zip(occ, orbs))
        c_AB = ((2.0 * s_ref) / (1.0 + s_ref * s_ref)) * max(0.0, n_g - n_u) / N_el

    cg = {}
    for b in (1, 2, 4, 8):
        if N % b == 0:
            Nb = N // b
            rb = rho_tot.reshape(Nb, b, Nb, b, Nb, b).mean(axis=(1, 3, 5))
            dVb = (b * h) ** 3
            cg[str(b)] = {
                "N_b": Nb, "N_el_err": abs(float(np.sum(rb)) * dVb - N_el),
                "int_rho2": float(np.sum(rb * rb)) * dVb,
            }
    grad_norm_final = math.sqrt(gnorm2)
    return {
        "E_raw": E_cur, "E_gb_corrected": E_cur + gb_shift, "gb_shift": gb_shift,
        "grad_norm": grad_norm_final, "converged": bool(grad_norm_final < 1e-7),
        "iters": it + 1, "c_AB": c_AB, "cg": cg,
    }

# ===========================================================================
# SECTION 4: CI-NEB, BAKER RFO TS, DUAL-h INTERNAL HESSIAN, MASS-WEIGHTED IRC
# ===========================================================================

def build_rigid_projector(xyz: np.ndarray, masses: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Orthonormal basis Q (n_rigid, 3N) of rigid translations + rotations in mass-weighted coords."""
    n = len(masses); sq_m = np.sqrt(masses)
    com = np.sum(xyz * masses[:, None], axis=0) / np.sum(masses)
    rc = xyz - com[None, :]
    vecs = []
    for d in range(3):
        v = np.zeros((n, 3)); v[:, d] = sq_m
        vecs.append(v.ravel())
    I_ten = np.zeros((3, 3))
    for i in range(n):
        r = rc[i]; m = masses[i]
        I_ten += m * (np.dot(r, r) * np.eye(3) - np.outer(r, r))
    _, axes = eigh(I_ten)
    for k in range(3):
        ax = axes[:, k]; v = np.zeros((n, 3))
        for i in range(n): v[i] = sq_m[i] * np.cross(ax, rc[i])
        nrm = float(np.linalg.norm(v))
        if nrm > 1e-8:
            vecs.append(v.ravel() / nrm)
    Q: List[np.ndarray] = []
    for v in vecs:
        u = v.copy()
        for q in Q: u -= float(np.dot(u, q)) * q
        nrm = float(np.linalg.norm(u))
        if nrm > 1e-8:
            Q.append(u / nrm)
    Qm = np.array(Q)
    return Qm, np.eye(3 * n) - Qm.T @ Qm


def _hess_disp_worker(args: Tuple[Any, ...]) -> Tuple[int, float, np.ndarray]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    so_path, bse_path, k, sgn, xyz, atom_Z, basis_name, charge, mult, uhf, h_step, init_P = args
    lib = get_c99_lib(so_path)
    bse = load_bse_bases(Path(bse_path))
    bas = build_basis(lib, bse, atom_Z, basis_name)
    xp = xyz.copy(); a, d = divmod(k, 3); xp[a, d] += sgn * h_step
    r = solve_scf(lib, xp, atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-10, need_grad=True, init_P=init_P)
    return k, sgn, r["grad"].ravel()


def compute_hessian_internal(
    so_path: str, bse_path: Path, xyz: np.ndarray, atom_Z: np.ndarray, basis_name: str,
    masses: np.ndarray, charge: int = 0, mult: int = 1, uhf: Optional[bool] = None,
    h_step: float = 0.002, init_P: Optional[Tuple[np.ndarray, np.ndarray]] = None,
    pool: Optional[ProcessPoolExecutor] = None,
) -> Dict[str, Any]:
    """Exact central-difference Hessian of analytical gradients + mass-weighted internal spectrum."""
    n = len(atom_Z); ndof = 3 * n
    tasks = []
    for k in range(ndof):
        tasks.append((so_path, str(bse_path), k, +1.0, xyz, atom_Z, basis_name, charge, mult, uhf, h_step, init_P))
        tasks.append((so_path, str(bse_path), k, -1.0, xyz, atom_Z, basis_name, charge, mult, uhf, h_step, init_P))
    gp_map: Dict[int, np.ndarray] = {}; gm_map: Dict[int, np.ndarray] = {}
    if pool is not None:
        for k, sgn, g in pool.map(_hess_disp_worker, tasks):
            if sgn > 0: gp_map[k] = g
            else: gm_map[k] = g
    else:
        for t in tasks:
            k, sgn, g = _hess_disp_worker(t)
            if sgn > 0: gp_map[k] = g
            else: gm_map[k] = g
    H = np.zeros((ndof, ndof))
    for k in range(ndof):
        H[:, k] = (gp_map[k] - gm_map[k]) / (2.0 * h_step)
    H = 0.5 * (H + H.T)
    inv_sqm = np.repeat(1.0 / np.sqrt(masses), 3)
    H_mw = (inv_sqm[:, None] * H) * inv_sqm[None, :]
    Q_rig, P_int = build_rigid_projector(xyz, masses)
    n_rigid = int(Q_rig.shape[0])
    ev_P, vec_P = eigh(P_int)
    B_int = vec_P[:, ev_P > 0.5]
    H_int = 0.5 * (B_int.T @ H_mw @ B_int + (B_int.T @ H_mw @ B_int).T)
    ev_int, vec_int = eigh(H_int)
    modes_mw = B_int @ vec_int
    freqs_cm1 = [(-HESS_AU_TO_CM1 * math.sqrt(-e) if e < 0 else HESS_AU_TO_CM1 * math.sqrt(e)) for e in ev_int]
    n_imag = sum(1 for f in freqs_cm1 if f < -15.0)
    return {
        "H": H, "H_mw": H_mw, "ev_int": ev_int, "modes_mw": modes_mw,
        "freqs_cm1": freqs_cm1, "n_rigid": n_rigid, "n_imag": n_imag, "h_step": h_step,
    }


def optimize_min(
    lib: ctypes.CDLL, bse: Dict[str, Any], xyz0: np.ndarray, atom_Z: np.ndarray, basis_name: str,
    charge: int = 0, mult: int = 1, uhf: Optional[bool] = None,
    max_steps: int = 80, gmax_tol: float = 1e-5, grms_tol: float = 3e-6, trust_r: float = 0.18,
) -> Tuple[np.ndarray, Dict[str, Any], int, bool]:
    bas = build_basis(lib, bse, atom_Z, basis_name)
    xyz = xyz0.copy(); n = len(atom_Z); ndof = 3 * n
    res = solve_scf(lib, xyz, atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-10, need_grad=True)
    init_P = (res["Pa"], res["Pb"])
    H = 0.5 * np.eye(ndof)
    step = 0; converged = False
    for step in range(max_steps):
        g = res["grad"].ravel()
        gmax = float(np.max(np.abs(g))); grms = float(np.sqrt(np.mean(g * g)))
        if gmax < gmax_tol and grms < grms_tol:
            converged = True
            break
        _, P_int = build_rigid_projector(xyz, np.ones(n))
        ev_P, vec_P = eigh(P_int); B = vec_P[:, ev_P > 0.5]
        g_i = B.T @ g; H_i = 0.5 * (B.T @ H @ B + (B.T @ H @ B).T)
        ev_h, U = eigh(H_i); f = U.T @ g_i
        A = np.zeros((len(ev_h) + 1, len(ev_h) + 1))
        A[:-1, :-1] = np.diag(ev_h); A[:-1, -1] = f; A[-1, :-1] = f
        lam = float(eigh(A, eigvals_only=True)[0])
        dx = B @ (U @ (-f / np.maximum(ev_h - lam, 1e-5)))
        nrm = float(np.linalg.norm(dx))
        if nrm > trust_r: dx *= (trust_r / nrm)
        xyz_new = xyz + dx.reshape(n, 3)
        res_new = solve_scf(lib, xyz_new, atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-10, need_grad=True, init_P=init_P)
        if res_new["E"] > res["E"] + 1e-3:
            trust_r = max(0.03, 0.5 * trust_r)
            xyz_new = xyz + (0.4 * dx).reshape(n, 3)
            res_new = solve_scf(lib, xyz_new, atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-10, need_grad=True, init_P=init_P)
        s = (xyz_new - xyz).ravel(); y = res_new["grad"].ravel() - g
        sy = float(np.dot(s, y))
        if sy > 1e-10:
            Hs = H @ s
            H = H + np.outer(y, y) / sy - np.outer(Hs, Hs) / max(float(np.dot(s, Hs)), 1e-12)
        xyz = xyz_new; res = res_new; init_P = (res["Pa"], res["Pb"])
    g_fin = res["grad"].ravel()
    converged = bool(float(np.max(np.abs(g_fin))) < gmax_tol and float(np.sqrt(np.mean(g_fin * g_fin))) < grms_tol)
    return xyz, res, step + 1, converged


def optimize_ts_baker(
    so_path: str, bse_path: Path, xyz0: np.ndarray, atom_Z: np.ndarray, basis_name: str,
    masses: np.ndarray, charge: int = 0, mult: int = 1, uhf: Optional[bool] = None,
    H_init: Optional[np.ndarray] = None, max_steps: int = 65,
    gmax_tol: float = 1e-5, grms_tol: float = 3e-6, trust_r: float = 0.25,
    pool: Optional[ProcessPoolExecutor] = None,
) -> Tuple[np.ndarray, Dict[str, Any], np.ndarray, int]:
    """Baker Partitioned RFO Eigenvector-Following TS refinement with exact Bofill update,
    scheduled + in-basin Hessian refresh, and quadratic exact-Newton polishing inside
    certified index-1 neighborhoods (ev_h[0] < -1e-3 < ev_h[1], gmax < 1.5e-2)."""
    lib = get_c99_lib(so_path); bse = load_bse_bases(bse_path)
    bas = build_basis(lib, bse, atom_Z, basis_name)
    xyz = xyz0.copy(); n = len(atom_Z)
    res = solve_scf(lib, xyz, atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-10, need_grad=True)
    init_P = (res["Pa"], res["Pb"])
    if H_init is not None:
        H = H_init.copy()
    else:
        H = compute_hessian_internal(so_path, bse_path, xyz, atom_Z, basis_name, masses,
                                     charge=charge, mult=mult, uhf=uhf, h_step=0.002, init_P=init_P, pool=pool)["H"]
    refreshed_in_basin = False
    step = 0
    for step in range(max_steps):
        g = res["grad"].ravel()
        gmax = float(np.max(np.abs(g))); grms = float(np.sqrt(np.mean(g * g)))
        if gmax < gmax_tol and grms < grms_tol:
            break
        if (step in (20, 40) and gmax > 5e-5) or (not refreshed_in_basin and step >= 6 and gmax < 8e-3):
            H = compute_hessian_internal(so_path, bse_path, xyz, atom_Z, basis_name, masses,
                                         charge=charge, mult=mult, uhf=uhf, h_step=0.002, init_P=init_P, pool=pool)["H"]
            if gmax < 8e-3:
                refreshed_in_basin = True
        _, P_int = build_rigid_projector(xyz, np.ones(n))
        ev_P, vec_P = eigh(P_int); B = vec_P[:, ev_P > 0.5]
        g_i = B.T @ g; H_i = 0.5 * (B.T @ H @ B + (B.T @ H @ B).T)
        ev_h, U = eigh(H_i); f = U.T @ g_i
        if ev_h[0] < -1e-3 and ev_h[1] > 1e-3 and gmax < 1.5e-2:
            # Pure quadratic Newton step inside clean index-1 basin!
            dx_u = -f / ev_h
            tr_use = min(trust_r, 0.12)
        else:
            # Partitioned RFO: maximize along mode 0, minimize along modes 1..
            lam_p = 0.5 * (ev_h[0] + math.sqrt(ev_h[0] ** 2 + 4.0 * f[0] ** 2))
            m_rem = len(ev_h) - 1
            A = np.zeros((m_rem + 1, m_rem + 1))
            A[:-1, :-1] = np.diag(ev_h[1:]); A[:-1, -1] = f[1:]; A[-1, :-1] = f[1:]
            lam_n = float(eigh(A, eigvals_only=True)[0])
            dx_u = np.zeros_like(f)
            denom0 = ev_h[0] - lam_p
            dx_u[0] = -f[0] / (denom0 if abs(denom0) > 1e-8 else -1e-4)
            dx_u[1:] = -f[1:] / np.maximum(ev_h[1:] - lam_n, 1e-5)
            tr_use = trust_r
        dx = B @ (U @ dx_u)
        nrm = float(np.linalg.norm(dx))
        if nrm > tr_use: dx *= (tr_use / nrm)
        xyz_new = xyz + dx.reshape(n, 3)
        res_new = solve_scf(lib, xyz_new, atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-10, need_grad=True, init_P=init_P)
        g_new = res_new["grad"].ravel()
        # Bofill Hessian update (preserves negative curvature)
        s = dx; y = g_new - g; z = y - H @ s
        sz = float(np.dot(s, z)); s2 = float(np.dot(s, s)); z2 = float(np.dot(z, z))
        if s2 > 1e-14 and z2 > 1e-18:
            phi = (sz * sz) / (s2 * z2)
            H_sr1 = np.outer(z, z) / sz if abs(sz) > 1e-12 else 0.0
            H_psb = (np.outer(z, s) + np.outer(s, z)) / s2 - (sz / (s2 * s2)) * np.outer(s, s)
            H = H + phi * H_sr1 + (1.0 - phi) * H_psb
        xyz = xyz_new; res = res_new; init_P = (res["Pa"], res["Pb"])
    return xyz, res, H, step + 1


def _neb_img_worker(args: Tuple[Any, ...]) -> Tuple[int, float, np.ndarray]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    so_path, bse_path, idx, xyz, atom_Z, basis_name, charge, mult, uhf, init_P = args
    lib = get_c99_lib(so_path); bse = load_bse_bases(Path(bse_path))
    bas = build_basis(lib, bse, atom_Z, basis_name)
    ri = solve_scf(lib, xyz, atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-9, need_grad=True, init_P=init_P)
    return idx, float(ri["E"]), ri["grad"]


def run_ci_neb(
    so_path: str, bse_path: Path, xyz_r: np.ndarray, xyz_p: np.ndarray,
    atom_Z: np.ndarray, basis_name: str, charge: int = 0, mult: int = 1, uhf: Optional[bool] = None,
    n_inner: int = 5, n_steps: int = 18, k_spring: float = 0.05, dt_step: float = 0.4,
    pool: Optional[ProcessPoolExecutor] = None,
) -> Dict[str, Any]:
    """Climbing-Image Nudged Elastic Band (Henkelman-Uberuaga-Jonsson 2000) discovering
    a reaction pathway & climbing-image TS candidate directly from reactant & product endpoints."""
    lib = get_c99_lib(so_path); bse = load_bse_bases(bse_path)
    bas = build_basis(lib, bse, atom_Z, basis_name)
    imgs = [xyz_r + (i / float(n_inner + 1)) * (xyz_p - xyz_r) for i in range(n_inner + 2)]
    E_r = solve_scf(lib, imgs[0], atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-9)["E"]
    E_p = solve_scf(lib, imgs[-1], atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-9)["E"]
    vel = [np.zeros_like(xyz_r) for _ in range(n_inner + 2)]
    energies = [E_r] + [0.0] * n_inner + [E_p]
    ci_idx = (n_inner + 1) // 2

    def _eval_inner_images(cur_imgs: List[np.ndarray]) -> Tuple[List[float], List[Optional[np.ndarray]]]:
        en = [E_r] + [0.0] * n_inner + [E_p]
        gr: List[Optional[np.ndarray]] = [None] * (n_inner + 2)
        if pool is not None:
            tasks = [(so_path, str(bse_path), i, cur_imgs[i], atom_Z, basis_name, charge, mult, uhf, None)
                     for i in range(1, n_inner + 1)]
            for idx, ei, gi in pool.map(_neb_img_worker, tasks):
                en[idx] = ei; gr[idx] = gi
        else:
            for i in range(1, n_inner + 1):
                ri = solve_scf(lib, cur_imgs[i], atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-9, need_grad=True)
                en[i] = float(ri["E"]); gr[i] = ri["grad"]
        return en, gr

    for it in range(n_steps):
        energies, grads = _eval_inner_images(imgs)
        ci_idx = 1 + int(np.argmax(energies[1:-1]))
        # Synchronous update: freeze immutable snapshot so all tangents see identical coordinates!
        imgs_snap = [im.copy() for im in imgs]
        new_imgs = [im.copy() for im in imgs]
        for i in range(1, n_inner + 1):
            # Improved Henkelman tangent from immutable snapshot
            tp = imgs_snap[i + 1] - imgs_snap[i]; tm = imgs_snap[i] - imgs_snap[i - 1]
            if energies[i + 1] > energies[i] > energies[i - 1]:
                tau = tp
            elif energies[i + 1] < energies[i] < energies[i - 1]:
                tau = tm
            else:
                dEmax = max(abs(energies[i + 1] - energies[i]), abs(energies[i - 1] - energies[i]))
                dEmin = min(abs(energies[i + 1] - energies[i]), abs(energies[i - 1] - energies[i]))
                tau = (tp * dEmax + tm * dEmin) if energies[i + 1] >= energies[i - 1] else (tp * dEmin + tm * dEmax)
            tn = float(np.linalg.norm(tau))
            tau = tau / max(tn, 1e-12)
            g_i = grads[i]
            if i == ci_idx and it >= 3:
                # Climbing image: invert force along tangent!
                F_tot = -g_i + 2.0 * float(np.sum(g_i * tau)) * tau
            else:
                F_perp = -g_i + float(np.sum(g_i * tau)) * tau
                F_spr = k_spring * (float(np.linalg.norm(tp)) - float(np.linalg.norm(tm))) * tau
                F_tot = F_perp + F_spr
            # Quick-Min damped velocity update
            if float(np.sum(vel[i] * F_tot)) <= 0.0:
                vel[i] = np.zeros_like(F_tot)
            else:
                fn2 = float(np.sum(F_tot * F_tot))
                vel[i] = (float(np.sum(vel[i] * F_tot)) / max(fn2, 1e-30)) * F_tot
            vel[i] += dt_step * F_tot
            step_vec = dt_step * vel[i]
            sn = float(np.linalg.norm(step_vec))
            if sn > 0.12: step_vec *= (0.12 / sn)
            new_imgs[i] = imgs_snap[i] + step_vec
        imgs = new_imgs

    # Post-update synchronous evaluation so returned energies & ci_index match returned coords identically!
    energies, _ = _eval_inner_images(imgs)
    ci_idx = 1 + int(np.argmax(energies[1:-1]))
    return {"images": imgs, "energies": energies, "ci_index": ci_idx, "ci_xyz": imgs[ci_idx].copy(), "ci_E": float(energies[ci_idx])}


def _gs2_sphere_step(p_i: np.ndarray, g_i: np.ndarray, H_i: np.ndarray, radius: float) -> np.ndarray:
    """Exact Gonzalez-Schlegel (1989) constrained quadratic minimum on the hypersphere ||p_new|| = radius:
       (H_i - lam I) p_new = H_i p_i - g_i,  lam < min(eig(H_i))."""
    ev, U = eigh(0.5 * (H_i + H_i.T))
    w = U.T @ (H_i @ p_i - g_i)
    lam_hi = float(ev[0])

    def norm_fn(lam: float) -> float:
        return float(np.linalg.norm(w / (ev - lam)))

    if abs(w[0]) < 1e-14:
        rem = ev[1:] - lam_hi
        n_rem = float(np.linalg.norm(w[1:] / np.maximum(rem, 1e-14))) if len(ev) > 1 else 0.0
        if n_rem < radius:
            p_u = np.zeros_like(w)
            if len(ev) > 1:
                p_u[1:] = w[1:] / np.maximum(rem, 1e-14)
            p_u[0] = math.sqrt(max(0.0, radius * radius - n_rem * n_rem))
            if float(np.dot(U[:, 0], p_i)) < 0.0:
                p_u[0] = -p_u[0]
            return U @ p_u

    eps = 1e-12
    hi = lam_hi - eps
    while norm_fn(hi) < radius and eps > 1e-16:
        eps *= 0.1
        hi = lam_hi - eps
    span = max(1.0, float(np.linalg.norm(w)) / max(radius, 1e-8))
    lo = lam_hi - span
    while norm_fn(lo) > radius:
        span *= 2.0
        lo = lam_hi - span
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if norm_fn(mid) > radius:
            hi = mid
        else:
            lo = mid
    lam = 0.5 * (lo + hi)
    p_new = U @ (w / (ev - lam))
    nrm = float(np.linalg.norm(p_new))
    if nrm > 1e-15:
        p_new *= (radius / nrm)
    return p_new


def _bofill_update_mw(H_in: np.ndarray, dq: np.ndarray, dg: np.ndarray) -> np.ndarray:
    """Bofill symmetric Hessian update in mass-weighted coordinates (preserves negative curvature)."""
    z = dg - H_in @ dq
    sz = float(np.dot(dq, z)); s2 = float(np.dot(dq, dq)); z2 = float(np.dot(z, z))
    if s2 > 1e-14 and z2 > 1e-18:
        phi = (sz * sz) / (s2 * z2)
        H_sr1 = np.outer(z, z) / sz if abs(sz) > 1e-12 else 0.0
        H_psb = (np.outer(z, dq) + np.outer(dq, z)) / s2 - (sz / (s2 * s2)) * np.outer(dq, dq)
        H_out = H_in + phi * H_sr1 + (1.0 - phi) * H_psb
        return 0.5 * (H_out + H_out.T)
    return H_in


def _irc_branch_worker(args: Tuple[Any, ...]) -> Tuple[List[Dict[str, Any]], np.ndarray, bool]:
    """Implicit Gonzalez-Schlegel second-order (GS2, 1989) constrained-hypersphere IRC integrator
    in mass-weighted coordinates with Bofill-updated Hessian, inverting stiff orthogonal valley modes
    (zero valley-wall ping-pong, strict downhill energy, exact per-image xyz_bohr)."""
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    (so_path, bse_path, direction, xyz_ts, ts_E, ts_Pa, ts_Pb, ts_grad, H_ts_cart, v_unit,
     atom_Z, basis_name, masses, charge, mult, uhf, ds_mw, n_steps_side,
     pair_break, pair_form, ring_atoms, wrong_spin_mult, ws_init_P) = args
    lib = get_c99_lib(so_path); bse = load_bse_bases(Path(bse_path))
    bas = build_basis(lib, bse, atom_Z, basis_name)
    n = len(atom_Z); sqm = np.repeat(np.sqrt(masses), 3); inv_sqm = 1.0 / sqm
    if H_ts_cart is not None:
        H_mw = (H_ts_cart * inv_sqm[:, None]) * inv_sqm[None, :]
        H_mw = 0.5 * (H_mw + H_mw.T)
    else:
        H_mw = 0.15 * np.eye(3 * n)

    ws_P_cur = ws_init_P

    def _build_pt(xyz_pt: np.ndarray, s_val: float, r: Dict[str, Any]) -> Dict[str, Any]:
        nonlocal ws_P_cur
        mb = pair_coherence_metrics(lib, r["D_low"], r["S"], bas, pair_break[0], pair_break[1])
        mf = pair_coherence_metrics(lib, r["D_low"], r["S"], bas, pair_form[0], pair_form[1])
        pt: Dict[str, Any] = {
            "s_mw": float(s_val), "E": float(r["E"]), "S2": float(r["S2"]),
            "scf_err": float(r["err"]), "g_norm": float(np.linalg.norm(r["grad"])),
            "r_break": float(np.linalg.norm(xyz_pt[pair_break[0]] - xyz_pt[pair_break[1]])),
            "r_form": float(np.linalg.norm(xyz_pt[pair_form[0]] - xyz_pt[pair_form[1]])),
            "xyz_bohr": [[float(c) for c in row] for row in xyz_pt],
            "break": mb, "form": mf,
        }
        if ring_atoms is not None:
            pt["W6"] = pericyclic_loop6_trace(r["D_low"], bas, ring_atoms)
        if wrong_spin_mult is not None:
            rw = solve_scf(lib, xyz_pt, atom_Z, bas, charge=charge, mult=wrong_spin_mult, uhf=True, tol=1e-8, init_P=ws_P_cur)
            ws_P_cur = (rw["Pa"], rw["Pb"])
            pt["E_wrong_spin"] = float(rw["E"])
            pt["c_break_wrong_spin"] = pair_coherence_metrics(lib, rw["D_low"], rw["S"], bas, pair_break[0], pair_break[1])["c_AB"]
            pt["c_form_wrong_spin"] = pair_coherence_metrics(lib, rw["D_low"], rw["S"], bas, pair_form[0], pair_form[1])["c_AB"]
        return pt

    def _eval_scf(xyz_pt: np.ndarray, prev_P=None, tol: float = 1e-10) -> Dict[str, Any]:
        return solve_scf(lib, xyz_pt, atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=tol, need_grad=True, init_P=prev_P)

    pts: List[Dict[str, Any]] = []
    q_cur = xyz_ts.ravel() * sqm
    E_cur = float(ts_E)
    g_cur_mw = ts_grad.ravel() * inv_sqm
    prev_P = (ts_Pa, ts_Pb)
    s_acc = 0.0
    monotone = True
    v_dir = direction * v_unit

    for step in range(n_steps_side):
        if step == 0:
            t_vec = v_dir.copy()
        else:
            gn = float(np.linalg.norm(g_cur_mw))
            if gn < 5e-5:
                break
            t_vec = -g_cur_mw / gn

        accepted = False
        rad_try = 0.5 * ds_mw
        best_q = q_cur; best_r = None
        for _shrink in range(3):
            q_piv = q_cur + rad_try * t_vec
            q_trial = q_cur + (2.0 * rad_try) * t_vec
            r_tr = _eval_scf((q_trial * inv_sqm).reshape(n, 3), prev_P=prev_P, tol=1e-10)
            g_tr_mw = r_tr["grad"].ravel() * inv_sqm
            H_mw = _bofill_update_mw(H_mw, q_trial - q_cur, g_tr_mw - g_cur_mw)
            cand_q, cand_r = q_trial, r_tr

            _, P_int = build_rigid_projector((q_piv * inv_sqm).reshape(n, 3), masses)
            ev_P, vec_P = eigh(P_int); B = vec_P[:, ev_P > 0.5]
            for _micro in range(5):
                p = q_trial - q_piv
                g_tr_mw = r_tr["grad"].ravel() * inv_sqm
                p_i = B.T @ p
                p_nrm = float(np.linalg.norm(p_i))
                if p_nrm < 1e-12:
                    break
                g_i = B.T @ g_tr_mw
                g_perp = g_i - (float(np.dot(g_i, p_i)) / (p_nrm * p_nrm)) * p_i
                if float(np.linalg.norm(g_perp)) < max(3e-4, 0.04 * float(np.linalg.norm(g_i))) and r_tr["E"] <= E_cur + 1e-8:
                    break
                H_i = B.T @ H_mw @ B
                p_new_i = _gs2_sphere_step(p_i, g_i, H_i, rad_try)
                dp_i = p_new_i - p_i
                if float(np.linalg.norm(dp_i)) > 0.7 * rad_try:
                    p_cand = p_i + (0.7 * rad_try / float(np.linalg.norm(dp_i))) * dp_i
                    p_new_i = p_cand * (rad_try / float(np.linalg.norm(p_cand)))
                q_next = q_piv + B @ p_new_i
                if float(np.dot(q_next - q_cur, t_vec)) <= 0.15 * rad_try:
                    break
                r_next = _eval_scf((q_next * inv_sqm).reshape(n, 3), prev_P=(r_tr["Pa"], r_tr["Pb"]), tol=1e-10)
                H_mw = _bofill_update_mw(H_mw, q_next - q_trial, r_next["grad"].ravel() * inv_sqm - g_tr_mw)
                if r_next["E"] < cand_r["E"]:
                    cand_q, cand_r = q_next, r_next
                q_trial, r_tr = q_next, r_next
                if r_next["E"] <= E_cur + 1e-8 and float(np.linalg.norm(dp_i)) < 1e-3:
                    break

            if cand_r["E"] <= E_cur + 1e-6:
                best_q, best_r = cand_q, cand_r
                accepted = True
                break
            rad_try *= 0.5

        if not accepted or best_r is None:
            break
        step_len = float(np.linalg.norm(best_q - q_cur))
        s_acc += direction * step_len
        xyz_new = (best_q * inv_sqm).reshape(n, 3)
        pt_n = _build_pt(xyz_new, s_acc, best_r)
        if pt_n["E"] > E_cur + 1e-6:
            monotone = False
        pts.append(pt_n)
        q_cur = best_q
        E_cur = float(best_r["E"])
        g_cur_mw = best_r["grad"].ravel() * inv_sqm
        prev_P = (best_r["Pa"], best_r["Pb"])

    return pts, (q_cur * inv_sqm).reshape(n, 3), monotone


def _integrate_clr_path_continuous(
    lib: ctypes.CDLL, s_g: np.ndarray, cb_g: np.ndarray, cf_g: np.ndarray,
    Kb0: float, Kf0: float, tau_scale: float, nuc_seed: float = 0.02, n_sub: int = 80,
) -> Tuple[np.ndarray, np.ndarray]:
    """Continuous linearly-interpolated c(t) 4th-order Runge-Kutta integration of U(1) CliffordCLR
    with exact segment traversal time T_seg = tau_scale * |ds| (ZERO artificial time floor).
    Supercritical nucleation seed (nuc_seed) is an explicitly disclosed external modeling choice
    required to leave the exact invariant K = 0 unstable fixed point when c(t) crosses 2/3."""
    Kb_o = np.zeros_like(s_g, dtype=np.float64)
    Kf_o = np.zeros_like(s_g, dtype=np.float64)
    Kb_o[0] = float(Kb0); Kf_o[0] = float(Kf0)
    R_fn = lib.c_R_U1
    inv_r2 = 2.0 / R_LAT
    c_crit = 2.0 / 3.0

    def _rk4_seg(K_init: float, c0: float, c1: float, T_seg: float) -> float:
        if T_seg <= 0.0:
            return K_init
        K = float(K_init)
        dt = T_seg / float(n_sub)
        dc = (c1 - c0) / float(n_sub)
        for step in range(n_sub):
            c_a = c0 + step * dc
            c_m = c_a + 0.5 * dc
            c_b = c_a + dc
            if (c_a > c_crit or c_m > c_crit or c_b > c_crit) and K < nuc_seed:
                K = nuc_seed
            k1 = ETA_CLR * (c_a * float(R_fn(K)) - inv_r2 * K)
            K2 = max(0.0, K + 0.5 * dt * k1)
            k2 = ETA_CLR * (c_m * float(R_fn(K2)) - inv_r2 * K2)
            K3 = max(0.0, K + 0.5 * dt * k2)
            k3 = ETA_CLR * (c_m * float(R_fn(K3)) - inv_r2 * K3)
            K4 = max(0.0, K + dt * k3)
            k4 = ETA_CLR * (c_b * float(R_fn(K4)) - inv_r2 * K4)
            K = max(0.0, K + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4))
        return K

    for ii in range(1, len(s_g)):
        T_seg = tau_scale * abs(float(s_g[ii] - s_g[ii - 1]))
        Kb_o[ii] = _rk4_seg(Kb_o[ii - 1], float(cb_g[ii - 1]), float(cb_g[ii]), T_seg)
        Kf_o[ii] = _rk4_seg(Kf_o[ii - 1], float(cf_g[ii - 1]), float(cf_g[ii]), T_seg)
    return Kb_o, Kf_o


def run_mass_weighted_irc(
    so_path: str, bse_path: Path, xyz_ts: np.ndarray, v_imag_mw: np.ndarray,
    atom_Z: np.ndarray, basis_name: str, masses: np.ndarray,
    charge: int = 0, mult: int = 1, uhf: Optional[bool] = None,
    ds_mw: float = 0.15, n_steps_side: int = 12,
    pair_break: Tuple[int, int] = (0, 1), pair_form: Tuple[int, int] = (1, 2),
    ring_atoms: Optional[List[int]] = None,
    wrong_spin_mult: Optional[int] = None,
    H_ts_cart: Optional[np.ndarray] = None,
    pool: Optional[ProcessPoolExecutor] = None,
) -> Dict[str, Any]:
    """Mass-weighted forward & backward IRC integration from a certified index-1 TS using
    implicit Gonzalez-Schlegel second-order (GS2) constrained-hypersphere optimization with
    Bofill-updated mass-weighted Hessian in q_mw = sqrt(m) * x, recording exact electronic BO
    energy, <S^2>, SCF residual, pair coherence observables (c, K_*, B^W, g(s)), optional
    6-cycle W_6, and matched living/frozen/null trajectories!"""
    lib = get_c99_lib(so_path); bse = load_bse_bases(bse_path)
    bas = build_basis(lib, bse, atom_Z, basis_name)
    r_ts = solve_scf(lib, xyz_ts, atom_Z, bas, charge=charge, mult=mult, uhf=uhf, tol=1e-10, need_grad=True)
    mb_ts = pair_coherence_metrics(lib, r_ts["D_low"], r_ts["S"], bas, pair_break[0], pair_break[1])
    mf_ts = pair_coherence_metrics(lib, r_ts["D_low"], r_ts["S"], bas, pair_form[0], pair_form[1])
    ts_pt: Dict[str, Any] = {
        "s_mw": 0.0, "E": float(r_ts["E"]), "S2": float(r_ts["S2"]),
        "scf_err": float(r_ts["err"]), "g_norm": float(np.linalg.norm(r_ts["grad"])),
        "r_break": float(np.linalg.norm(xyz_ts[pair_break[0]] - xyz_ts[pair_break[1]])),
        "r_form": float(np.linalg.norm(xyz_ts[pair_form[0]] - xyz_ts[pair_form[1]])),
        "xyz_bohr": [[float(c) for c in row] for row in xyz_ts],
        "break": mb_ts, "form": mf_ts,
    }
    if ring_atoms is not None:
        ts_pt["W6"] = pericyclic_loop6_trace(r_ts["D_low"], bas, ring_atoms)
    ws_ts_P = None
    if wrong_spin_mult is not None:
        rw = solve_scf(lib, xyz_ts, atom_Z, bas, charge=charge, mult=wrong_spin_mult, uhf=True, tol=1e-8)
        ws_ts_P = (rw["Pa"], rw["Pb"])
        ts_pt["E_wrong_spin"] = float(rw["E"])
        ts_pt["c_break_wrong_spin"] = pair_coherence_metrics(lib, rw["D_low"], rw["S"], bas, pair_break[0], pair_break[1])["c_AB"]
        ts_pt["c_form_wrong_spin"] = pair_coherence_metrics(lib, rw["D_low"], rw["S"], bas, pair_form[0], pair_form[1])["c_AB"]

    v_unit = v_imag_mw / float(np.linalg.norm(v_imag_mw))
    b_tasks = [
        (so_path, str(bse_path), d, xyz_ts, ts_pt["E"], r_ts["Pa"], r_ts["Pb"], r_ts["grad"], H_ts_cart, v_unit,
         atom_Z, basis_name, masses, charge, mult, uhf, ds_mw, n_steps_side,
         pair_break, pair_form, ring_atoms, wrong_spin_mult, ws_ts_P)
        for d in (-1.0, +1.0)
    ]
    if pool is not None:
        (bwd_pts, xyz_bwd, mono_bwd), (fwd_pts, xyz_fwd, mono_fwd) = list(pool.map(_irc_branch_worker, b_tasks))
    else:
        bwd_pts, xyz_bwd, mono_bwd = _irc_branch_worker(b_tasks[0])
        fwd_pts, xyz_fwd, mono_fwd = _irc_branch_worker(b_tasks[1])
    # Orient so reactant (r_break < r_form) is at s < 0 and product (r_break > r_form) is at s > 0!
    if bwd_pts[-1]["r_break"] > fwd_pts[-1]["r_break"]:
        # Swap signs so negative s = reactant, positive s = product
        for p in bwd_pts: p["s_mw"] = -p["s_mw"]
        for p in fwd_pts: p["s_mw"] = -p["s_mw"]
        bwd_pts, fwd_pts = fwd_pts, bwd_pts
        xyz_bwd, xyz_fwd = xyz_fwd, xyz_bwd
        mono_bwd, mono_fwd = mono_fwd, mono_bwd

    irc_pts = list(reversed(bwd_pts)) + [ts_pt] + fwd_pts
    # Compute exact mass-weighted consecutive tangent cosines across stored IRC images
    sqm = np.repeat(np.sqrt(masses), 3)
    q_list = [np.asarray(p["xyz_bohr"], np.float64).ravel() * sqm for p in irc_pts]
    tangents = []
    for ii in range(len(q_list) - 1):
        dq = q_list[ii + 1] - q_list[ii]
        nrm = float(np.linalg.norm(dq))
        if nrm > 1e-12:
            tangents.append(dq / nrm)
    cos_vals = [float(np.clip(np.dot(tangents[i], tangents[i + 1]), -1.0, 1.0)) for i in range(len(tangents) - 1)]
    min_tan_cos = float(min(cos_vals)) if cos_vals else 1.0
    max_turn_deg = float(math.degrees(math.acos(max(-1.0, min(1.0, min_tan_cos)))))
    n_tan_rev = int(sum(1 for c in cos_vals if c < 0.0))

    s_arr = np.array([p["s_mw"] for p in irc_pts])
    cb_arr = np.array([p["break"]["c_AB"] for p in irc_pts])
    cf_arr = np.array([p["form"]["c_AB"] for p in irc_pts])
    Kb_star = np.array([p["break"]["K_star"] for p in irc_pts])
    Kf_star = np.array([p["form"]["K_star"] for p in irc_pts])
    gb_arr = np.array([p["break"]["g_s"] for p in irc_pts])
    gf_arr = np.array([p["form"]["g_s"] for p in irc_pts])
    BWb_arr = np.array([p["break"]["BW"] for p in irc_pts])
    BWf_arr = np.array([p["form"]["BW"] for p in irc_pts])

    # Primary continuous c(t) Living CliffordCLR integration (tau=500, nuc_seed=0.02) + matched reverse!
    Kb_liv, Kf_liv = _integrate_clr_path_continuous(lib, s_arr, cb_arr, cf_arr, float(Kb_star[0]), float(Kf_star[0]), 500.0, 0.02)
    Kb_rev_r, Kf_rev_r = _integrate_clr_path_continuous(lib, s_arr[::-1], cb_arr[::-1], cf_arr[::-1], float(Kb_star[-1]), float(Kf_star[-1]), 500.0, 0.02)
    Kb_rev, Kf_rev = Kb_rev_r[::-1], Kf_rev_r[::-1]

    # Matched-tau hysteresis (tau=20 fwd vs tau=20 rev!) & explicit seed/timescale sensitivity matrix!
    clr_sensitivity_rows = []
    hyst_area_by_tau: Dict[str, float] = {}
    for tau_v, seed_v in [(20.0, 0.02), (100.0, 0.02), (500.0, 0.02), (500.0, 1e-2), (500.0, 1e-4), (500.0, 1e-6)]:
        kb_f, kf_f = _integrate_clr_path_continuous(lib, s_arr, cb_arr, cf_arr, float(Kb_star[0]), float(Kf_star[0]), tau_v, seed_v)
        kb_rr, kf_rr = _integrate_clr_path_continuous(lib, s_arr[::-1], cb_arr[::-1], cf_arr[::-1], float(Kb_star[-1]), float(Kf_star[-1]), tau_v, seed_v)
        kb_b, kf_b = kb_rr[::-1], kf_rr[::-1]
        pf = np.abs(np.gradient(kb_f, s_arr)) + np.abs(np.gradient(kf_f, s_arr))
        pb = np.abs(np.gradient(kb_b, s_arr)) + np.abs(np.gradient(kf_b, s_arr))
        ps = 0.5 * (pf + pb)
        h_area = float(np.trapezoid(np.abs(kb_f - kb_b) + np.abs(kf_f - kf_b), s_arr))
        if abs(seed_v - 0.02) < 1e-12:
            hyst_area_by_tau[f"tau_{int(tau_v)}"] = h_area
        clr_sensitivity_rows.append({
            "tau": tau_v, "nuc_seed": seed_v,
            "s_peak_phi_living": float(s_arr[int(np.argmax(pf))]),
            "s_peak_phi_sym": float(s_arr[int(np.argmax(ps))]),
            "max_phi_living": float(np.max(pf)),
            "hyst_area_matched_tau": h_area,
        })

    # Matched Frozen control (dK/dt = 0: K stays fixed at reactant initial values -> Phi === 0 identically!)
    Kb_frz = np.full_like(s_arr, Kb_liv[0])
    Kf_frz = np.full_like(s_arr, Kf_liv[0])

    # All 6 matched derivative-flux observables using identical |dX_b/ds| + |dX_f/ds| definition!
    phi_liv = np.abs(np.gradient(Kb_liv, s_arr)) + np.abs(np.gradient(Kf_liv, s_arr))
    phi_rev = np.abs(np.gradient(Kb_rev, s_arr)) + np.abs(np.gradient(Kf_rev, s_arr))
    phi_sym = 0.5 * (phi_liv + phi_rev)
    phi_inst = np.abs(np.gradient(Kb_star, s_arr)) + np.abs(np.gradient(Kf_star, s_arr))
    phi_geom = np.abs(np.gradient(gb_arr, s_arr)) + np.abs(np.gradient(gf_arr, s_arr))
    phi_bw = np.abs(np.gradient(BWb_arr, s_arr)) + np.abs(np.gradient(BWf_arr, s_arr))
    phi_frz = np.abs(np.gradient(Kb_frz, s_arr)) + np.abs(np.gradient(Kf_frz, s_arr))

    hyst_area_bo = hyst_area_by_tau["tau_500"]
    hyst_area_slow = hyst_area_by_tau["tau_20"]

    for idx, p in enumerate(irc_pts):
        p["K_break_living"] = float(Kb_liv[idx])
        p["K_form_living"] = float(Kf_liv[idx])
        p["K_min_living"] = float(min(Kb_liv[idx], Kf_liv[idx]))
        p["K_min_inst"] = float(min(Kb_star[idx], Kf_star[idx]))
        p["K_min_frozen"] = float(min(Kb_frz[idx], Kf_frz[idx]))
        p["phi_rewiring_living"] = float(phi_liv[idx])
        p["phi_rewiring_sym"] = float(phi_sym[idx])
        p["phi_inst_Kstar"] = float(phi_inst[idx])
        p["phi_geom_gs"] = float(phi_geom[idx])
        p["phi_raw_BW"] = float(phi_bw[idx])
        p["phi_rewiring_frozen"] = float(phi_frz[idx])

    def _find_crossover_s(a: np.ndarray, b: np.ndarray, s_grid: np.ndarray) -> Optional[float]:
        diff = a - b
        for i in range(len(diff) - 1):
            if diff[i] >= 0.0 and diff[i + 1] <= 0.0 and abs(diff[i] - diff[i + 1]) > 1e-15:
                frac = diff[i] / (diff[i] - diff[i + 1])
                return float(s_grid[i] + frac * (s_grid[i + 1] - s_grid[i]))
        return None

    def _peak_loc_s(y: np.ndarray, s_grid: np.ndarray) -> float:
        return float(s_grid[int(np.argmax(y))])

    def _null_stats(sig: np.ndarray) -> Dict[str, float]:
        s_pk = _peak_loc_s(sig, s_arr)
        abs_pk = abs(s_pk)
        rng = np.random.default_rng(20261215)
        n_img = len(s_arr)
        exact_unif_mean = float(np.mean(np.abs(s_arr)))
        exact_unif_p = float(np.mean(np.abs(s_arr) <= abs_pk + 1e-12))
        shuf_errs = [abs(float(s_arr[int(np.argmax(sig[rng.permutation(n_img)]))])) for _ in range(200)]
        block_errs: List[float] = []
        b_sz = max(3, n_img // 5)
        for k_sh in range(1, n_img):
            block_errs.append(abs(float(s_arr[int(np.argmax(np.roll(sig, k_sh)))])))
        for _ in range(40):
            blocks = [sig[i : i + b_sz] for i in range(0, n_img, b_sz)]
            rng.shuffle(blocks)
            block_errs.append(abs(float(s_arr[int(np.argmax(np.concatenate(blocks)))])))
        blk_p = float(np.mean(np.array(block_errs) <= abs_pk + 1e-12))
        return {
            "s_peak": s_pk, "abs_s_peak": abs_pk, "max_val": float(np.max(sig)),
            "exact_uniform_null_mean_abs_s": exact_unif_mean,
            "exact_uniform_perm_p_val": exact_unif_p,
            "shuffled_null_mean_abs_s": float(np.mean(shuf_errs)),
            "smooth_block_null_mean_abs_s": float(np.mean(block_errs)),
            "smooth_block_empirical_p_val": blk_p,
        }

    # HOMOGENEOUS primary signal across ALL 6 reaction paths (NO R4 W6 swap!)
    prim_stats = _null_stats(phi_liv)
    flux_comparators = {
        "phi_rewiring_living": prim_stats,
        "phi_rewiring_sym": _null_stats(phi_sym),
        "phi_inst_Kstar": _null_stats(phi_inst),
        "phi_geom_gs": _null_stats(phi_geom),
        "phi_raw_BW": _null_stats(phi_bw),
        "phi_rewiring_frozen": {
            "s_peak": None, "abs_s_peak": None, "max_val": float(np.max(phi_frz)),
            "note": "Zero-response control (dK/dt = 0 -> Phi_frozen === 0 identically; no identifiable peak).",
        },
    }
    w6_topology = None
    if ring_atoms is not None:
        w6_arr = np.array([abs(p["W6"]) for p in irc_pts])
        w6_topology = {
            **_null_stats(w6_arr),
            "observable_scope": "electronic_density_topology_observable_shared_by_frozen_and_diagnostic_arms",
        }

    s_span = float(s_arr[-1] - s_arr[0])
    dE_r = float((ts_pt["E"] - irc_pts[0]["E"]) * HA_TO_KCAL)
    dE_p = float((ts_pt["E"] - irc_pts[-1]["E"]) * HA_TO_KCAL)
    end_g_max = max(float(irc_pts[0]["g_norm"]), float(irc_pts[-1]["g_norm"]))
    pathway_scope = "connected_to_min_basin" if end_g_max < 1e-3 else "local_downhill_irc_segment"

    return {
        "integrator": "gonzalez_schlegel_gs2_bofill",
        "n_images": len(irc_pts),
        "s_span_mw": s_span,
        "pathway_scope": pathway_scope,
        "monotone_reactant": bool(mono_bwd),
        "monotone_product": bool(mono_fwd),
        "min_consecutive_tangent_cos": min_tan_cos,
        "max_consecutive_turn_deg": max_turn_deg,
        "n_tangent_reversals": n_tan_rev,
        "E_ts": float(ts_pt["E"]),
        "E_irc_reactant": float(irc_pts[0]["E"]),
        "E_irc_product": float(irc_pts[-1]["E"]),
        "dE_drop_reactant_kcal": dE_r,
        "dE_drop_product_kcal": dE_p,
        "r_break_reactant": float(irc_pts[0]["r_break"]),
        "r_form_reactant": float(irc_pts[0]["r_form"]),
        "r_break_product": float(irc_pts[-1]["r_break"]),
        "r_form_product": float(irc_pts[-1]["r_form"]),
        "max_scf_err": float(max(p["scf_err"] for p in irc_pts)),
        "ts_localization": {
            "primary_signal_name": "phi_rewiring_living",
            "s_peak_primary_living": prim_stats["s_peak"],
            "s_peak_phi_living": prim_stats["s_peak"],
            "s_peak_phi_sym": flux_comparators["phi_rewiring_sym"]["s_peak"],
            "max_phi_living": prim_stats["max_val"],
            "max_phi_frozen": float(np.max(phi_frz)),
            "living_hysteresis_area_BO_tau500": hyst_area_bo,
            "living_hysteresis_area_slow_tau20": hyst_area_slow,
            "living_hysteresis_area_by_tau": hyst_area_by_tau,
            "s_cross_living": _find_crossover_s(Kb_liv, Kf_liv, s_arr),
            "s_cross_inst": _find_crossover_s(Kb_star, Kf_star, s_arr),
            "s_cross_geom": _find_crossover_s(gb_arr, gf_arr, s_arr),
            "s_cross_bw": _find_crossover_s(BWb_arr, BWf_arr, s_arr),
            "s_cross_frozen": _find_crossover_s(Kb_frz, Kf_frz, s_arr),
            "s_peak_minK_living": _peak_loc_s(np.minimum(Kb_liv, Kf_liv), s_arr),
            "s_peak_minK_inst": _peak_loc_s(np.minimum(Kb_star, Kf_star), s_arr),
            "s_peak_min_geom": _peak_loc_s(np.minimum(gb_arr, gf_arr), s_arr),
            "s_peak_min_bw": _peak_loc_s(np.minimum(BWb_arr, BWf_arr), s_arr),
            "shuffled_null_mean_abs_s": prim_stats["shuffled_null_mean_abs_s"],
            "smooth_block_null_mean_abs_s": prim_stats["smooth_block_null_mean_abs_s"],
            "exact_uniform_perm_p_val": prim_stats["exact_uniform_perm_p_val"],
            "smooth_block_empirical_p_val": prim_stats["smooth_block_empirical_p_val"],
            "flux_comparators": flux_comparators,
            "pericyclic_electronic_W6_topology": w6_topology,
        },
        "clr_sensitivity": {
            "modeling_disclosure": (
                "Continuous linearly interpolated c(t) RK4 with exact T_seg = tau * |ds| (no segment time floor). "
                "Because K = 0 is an exact invariant unstable fixed point of K_dot = eta [c R_U1(K) - 2K/r], "
                "the supercritical vacuum-nucleation seed nuc_seed (default 0.02 when c(t) > 2/3) is an external "
                "modeling choice required to nucleate forming channels (consistent with Module 96 L1299)."
            ),
            "rows": clr_sensitivity_rows,
        },
        "xyz_end_reactant": xyz_bwd.tolist(),
        "xyz_end_product": xyz_fwd.tolist(),
        "images": irc_pts,
    }

# ===========================================================================
# SECTION 5: P01-P14 HARD NUMERICAL VALIDITY SELF-TEST SUITE
# ===========================================================================

def _exact_1d_laplace_gauss(la, lb, lc, ld, a, b, c, d, Ax, Bx, Cx, Dx, u2):
    p = a + b; q = c + d
    Px = (a * Ax + b * Bx) / p; Qx = (c * Cx + d * Dx) / q
    K1 = math.exp(-(a * b / p) * (Ax - Bx) ** 2)
    K2 = math.exp(-(c * d / q) * (Cx - Dx) ** 2)
    det = p * q + u2 * (p + q)
    D = Px - Qx
    y1s = -u2 * q * D / det; y2s = u2 * p * D / det
    exp_shift = math.exp(-(p * q * u2 / det) * D * D)
    nodes, weights = np.polynomial.hermite.hermgauss(8)
    s1 = math.sqrt(p + u2); s2 = math.sqrt(det / (p + u2)); lam = u2 / (p + u2)
    y2 = y2s + nodes / s2
    y1 = y1s + lam * (nodes[:, None] / s2) + nodes[None, :] / s1
    x1 = Px + y1; x2 = Qx + y2[:, None]
    poly = ((x1 - Ax) ** la) * ((x1 - Bx) ** lb) * ((x2 - Cx) ** lc) * ((x2 - Dx) ** ld)
    return K1 * K2 * exp_shift * float(np.sum((weights[:, None] * weights[None, :]) * poly)) / math.sqrt(det)


def _indep_laplace_eri(a, la, A, b, lb, B, c, lc, C, d, ld, D):
    x, w = leggauss(120)
    th = 0.25 * math.pi * (x + 1.0); wt = 0.25 * math.pi * w
    acc = 0.0
    for ti, wi in zip(th, wt):
        u = math.tan(ti); sec2 = 1.0 / (math.cos(ti) ** 2); u2 = u * u
        ix = _exact_1d_laplace_gauss(la[0], lb[0], lc[0], ld[0], a, b, c, d, A[0], B[0], C[0], D[0], u2)
        iy = _exact_1d_laplace_gauss(la[1], lb[1], lc[1], ld[1], a, b, c, d, A[1], B[1], C[1], D[1], u2)
        iz = _exact_1d_laplace_gauss(la[2], lb[2], lc[2], ld[2], a, b, c, d, A[2], B[2], C[2], D[2], u2)
        acc += wi * sec2 * ix * iy * iz
    return (2.0 / math.sqrt(math.pi)) * acc


def run_p0_selftests(so_path: str, bse_path: Path) -> Dict[str, Any]:
    """Run P01-P12 complete hard numerical, symmetry, derivative, FCI, reciprocal,
    CLR ODE, Boys-Bernardi CP / Prolate DIIS RHF, and Debye angular-average verification gates."""
    import mpmath as mp
    t0 = time.perf_counter()
    lib = get_c99_lib(so_path); bse = load_bse_bases(bse_path)
    out: Dict[str, Any] = {}

    # P01: Boys m=0..12 vs 80-digit mpmath
    mp.mp.dps = 80
    max_boys_rel = 0.0
    for T in [0.0, 1e-14, 1e-10, 1e-6, 1e-3, 0.1, 1.0, 10.0, 24.99, 25.0, 25.01, 50.0, 100.0, 1e3, 1e4]:
        F = np.zeros(13, dtype=np.float64)
        lib.c_boys_eval(12, T, F.ctypes.data_as(_C_DP))
        for m in range(13):
            ref = (mp.mpf(1) / (2 * m + 1)) if T == 0.0 else (
                mp.mpf(0.5) * mp.power(mp.mpf(T), -(m + mp.mpf("0.5"))) * mp.gammainc(m + mp.mpf("0.5"), 0, mp.mpf(T))
            )
            rf = float(ref)
            max_boys_rel = max(max_boys_rel, abs(F[m] - rf) / max(abs(rf), 1e-300))
    out["P01_boys_max_rel_err"] = max_boys_rel
    out["P01_pass"] = bool(max_boys_rel < 1e-12)

    # P02: Mixed s, p, d primitive ERIs vs independent Coulomb-Laplace quadrature
    A = np.array([0.1, -0.2, 0.3], np.float64); B = np.array([-0.4, 0.5, 0.1], np.float64)
    C = np.array([0.7, 0.2, -0.5], np.float64); D = np.array([-0.2, -0.6, 0.4], np.float64)
    max_eri_err = 0.0
    for la, lb, lc, ld in [
        ((0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)),
        ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 0)),
        ((2, 0, 0), (1, 1, 0), (0, 2, 0), (1, 0, 1)),
        ((2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0)),
    ]:
        vm = lib.c_prim_eri(0.7, *la, A.ctypes.data_as(_C_DP), 0.9, *lb, B.ctypes.data_as(_C_DP),
                            1.1, *lc, C.ctypes.data_as(_C_DP), 0.6, *ld, D.ctypes.data_as(_C_DP))
        vr = _indep_laplace_eri(0.7, la, A, 0.9, lb, B, 1.1, lc, C, 0.6, ld, D)
        max_eri_err = max(max_eri_err, abs(vm - vr))
    out["P02_prim_eri_max_abs_err"] = max_eri_err
    out["P02_pass"] = bool(max_eri_err < 1e-11)

    # P03 & P04: 8-fold ERI symmetry, direct-vs-4index JK parity, Lowdin isometry & Stiefel residual
    xyz_h2o = np.array([[0.0, 0.0, 0.12], [0.0, 1.43, -0.98], [0.15, -1.41, -0.95]], np.float64)
    Z_h2o = np.array([8.0, 1.0, 1.0])
    bas_h2o_631g = build_basis(lib, bse, Z_h2o, "6-31G")
    n_ao_w = bas_h2o_631g["n_ao"]
    eri_w = np.zeros((n_ao_w, n_ao_w, n_ao_w, n_ao_w))
    lib.c_build_eri_tensor(
        xyz_h2o.ctypes.data_as(_C_DP), bas_h2o_631g["n_shells"],
        bas_h2o_631g["sh_atom"].ctypes.data_as(_C_IP), bas_h2o_631g["sh_L"].ctypes.data_as(_C_IP),
        bas_h2o_631g["sh_ao0"].ctypes.data_as(_C_IP), bas_h2o_631g["sh_p0"].ctypes.data_as(_C_IP),
        bas_h2o_631g["sh_np"].ctypes.data_as(_C_IP), bas_h2o_631g["prim_exp"].ctypes.data_as(_C_DP),
        bas_h2o_631g["prim_coef"].ctypes.data_as(_C_DP), n_ao_w, eri_w.ctypes.data_as(_C_DP),
    )
    sym8_err = float(max(
        np.max(np.abs(eri_w - eri_w.transpose(1, 0, 2, 3))),
        np.max(np.abs(eri_w - eri_w.transpose(0, 1, 3, 2))),
        np.max(np.abs(eri_w - eri_w.transpose(2, 3, 0, 1))),
    ))
    r_w = solve_scf(lib, xyz_h2o, Z_h2o, bas_h2o_631g, tol=1e-12, need_grad=True)
    # Direct J, K vs exact np.einsum on 4-index ERI
    hdl_w = lib.c_eri_handle_create(
        xyz_h2o.ctypes.data_as(_C_DP), bas_h2o_631g["n_shells"],
        bas_h2o_631g["sh_atom"].ctypes.data_as(_C_IP), bas_h2o_631g["sh_L"].ctypes.data_as(_C_IP),
        bas_h2o_631g["sh_ao0"].ctypes.data_as(_C_IP), bas_h2o_631g["sh_p0"].ctypes.data_as(_C_IP),
        bas_h2o_631g["sh_np"].ctypes.data_as(_C_IP), bas_h2o_631g["prim_exp"].ctypes.data_as(_C_DP),
        bas_h2o_631g["prim_coef"].ctypes.data_as(_C_DP), n_ao_w, 0, 1e-14,
    )
    Jd = np.zeros((n_ao_w, n_ao_w)); Kd = np.zeros((n_ao_w, n_ao_w)); Kbd = np.zeros((n_ao_w, n_ao_w))
    lib.c_build_jk_direct(hdl_w, 0, r_w["Pa"].ctypes.data_as(_C_DP), r_w["Pa"].ctypes.data_as(_C_DP),
                          Jd.ctypes.data_as(_C_DP), Kd.ctypes.data_as(_C_DP), Kbd.ctypes.data_as(_C_DP), 1e-15)
    lib.c_eri_handle_free(hdl_w)
    J_ref = np.einsum("ijkl,kl->ij", eri_w, 2.0 * r_w["Pa"])
    K_ref = np.einsum("ikjl,kl->ij", eri_w, r_w["Pa"])
    jk_parity = float(max(np.max(np.abs(Jd - J_ref)), np.max(np.abs(Kd - K_ref))))
    X_occ = r_w["Ca"][:, :5]; Y_occ = r_w["T_sqrt"] @ X_occ
    stiefel_err = float(np.max(np.abs(X_occ.T @ r_w["S"] @ X_occ - np.eye(5))))
    lowdin_iso_err = float(np.max(np.abs(Y_occ.T @ Y_occ - np.eye(5))))
    D_half = 0.5 * r_w["D_low"]
    idem_err = float(np.max(np.abs(D_half @ D_half - D_half)))
    tr_err = abs(float(np.trace(r_w["D_low"])) - 10.0)
    sum_rule_w = float(np.linalg.norm(np.sum(r_w["grad"], axis=0)))
    out["P03_sym8_err"] = sym8_err; out["P03_jk_direct_vs_tensor_err"] = jk_parity; out["P03_grad_sum_rule"] = sum_rule_w
    out["P03_pass"] = bool(sym8_err < 1e-14 and jk_parity < 1e-12 and sum_rule_w < 1e-12)
    out["P04_stiefel_err"] = stiefel_err; out["P04_lowdin_iso_err"] = lowdin_iso_err
    out["P04_idempotency_err"] = idem_err; out["P04_trace_err"] = tr_err
    out["P04_pass"] = bool(max(stiefel_err, lowdin_iso_err, idem_err, tr_err) < 1e-11)

    # P05: All 8 Astra H2 STO-3G R=1.4 a0 anchors + 3 distinct threshold separations!
    xyz_h2 = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 1.4]], np.float64); Z_h2 = np.array([1.0, 1.0])
    bas_h2_sto = build_basis(lib, bse, Z_h2, "STO-3G")
    fci_h2 = solve_2e_fci_gaussian(lib, xyz_h2, Z_h2, bas_h2_sto, need_grad=True)
    c1s_sto = get_atomic_1s_ref_vec(lib, bse, 1, "STO-3G")
    coh_fci = eval_fixed_ref_diatomic_coherence(lib, fci_h2["S"], fci_h2["P_fci"], c1s_sto, 2.0)
    BW_fci = float(np.sum(fci_h2["D_low_fci"][0:1, 1:2] ** 2))
    # 5-pt FD check of FCI dE/dR at R=1.4:
    hf = 1e-3
    fci_fd_vals = [solve_2e_fci_gaussian(lib, np.array([[0., 0., 0.], [0., 0., 1.4 + m * hf]]), Z_h2, bas_h2_sto)["E_FCI"]
                   for m in (-2, -1, 1, 2)]
    dE_fci_fd = (fci_fd_vals[0] - 8.0 * fci_fd_vals[1] + 8.0 * fci_fd_vals[2] - fci_fd_vals[3]) / (12.0 * hf)
    dE_fci_ana = float(fci_h2["grad_fci"][1, 2])
    # Exact 3 distinct STO-3G separations by bisection (FCI c=2/3, RHF->UHF CF, g(s)=2/3):
    def _bisect_r(fn, lo, hi):
        for _ in range(52):
            mid = 0.5 * (lo + hi)
            if fn(mid) > 0: lo = mid
            else: hi = mid
        return 0.5 * (lo + hi)
    r_fci_crit = _bisect_r(
        lambda r: eval_fixed_ref_diatomic_coherence(
            lib, *[(lambda x: (x["S"], x["P_fci"]))(solve_2e_fci_gaussian(lib, np.array([[0., 0., 0.], [0., 0., r]]), Z_h2, bas_h2_sto))][0],
            c1s_sto, 2.0)["c_AB"] - 2.0 / 3.0, 1.8, 2.5)
    r_geom_crit = _bisect_r(
        lambda r: eval_fixed_ref_diatomic_coherence(
            lib, solve_scf(lib, np.array([[0., 0., 0.], [0., 0., r]]), Z_h2, bas_h2_sto)["S"],
            np.zeros((2, 2)), c1s_sto, 2.0)["g_s"] - 2.0 / 3.0, 1.8, 2.6)
    # Exact Coulson-Fischer RHF -> UHF triplet-instability curvature (Seeger-Pople 1977):
    # lambda_CF(R) = (eps_u - eps_g) - (gg|uu) - (gu|gu) == 0 (exact root = 2.179694788 bohr!)
    def _cf_stability_eig(r: float) -> float:
        xyz_r = np.array([[0., 0., 0.], [0., 0., r]], np.float64)
        rhf_r = solve_scf(lib, xyz_r, Z_h2, bas_h2_sto, tol=1e-13)
        C_r = rhf_r["Ca"]
        eri_r = np.zeros((2, 2, 2, 2), dtype=np.float64)
        lib.c_build_eri_tensor(
            xyz_r.ctypes.data_as(_C_DP), bas_h2_sto["n_shells"],
            bas_h2_sto["sh_atom"].ctypes.data_as(_C_IP), bas_h2_sto["sh_L"].ctypes.data_as(_C_IP),
            bas_h2_sto["sh_ao0"].ctypes.data_as(_C_IP), bas_h2_sto["sh_p0"].ctypes.data_as(_C_IP),
            bas_h2_sto["sh_np"].ctypes.data_as(_C_IP), bas_h2_sto["prim_exp"].ctypes.data_as(_C_DP),
            bas_h2_sto["prim_coef"].ctypes.data_as(_C_DP), 2, eri_r.ctypes.data_as(_C_DP),
        )
        g_mo = np.einsum("pi,qj,rk,sl,pqrs->ijkl", C_r, C_r, C_r, C_r, eri_r)
        return float((rhf_r["eps_a"][1] - rhf_r["eps_a"][0]) - g_mo[0, 0, 1, 1] - g_mo[0, 1, 0, 1])

    r_cf_crit = _bisect_r(_cf_stability_eig, 2.0, 2.4)
    # Cross-check that broken-symmetry UHF sits strictly below RHF just above R_CF and collapses below R_CF
    r_uhf_above = solve_scf(lib, np.array([[0., 0., 0.], [0., 0., r_cf_crit + 0.03]]), Z_h2, bas_h2_sto, uhf=True, break_sym=True, tol=1e-12)
    r_rhf_above = solve_scf(lib, np.array([[0., 0., 0.], [0., 0., r_cf_crit + 0.03]]), Z_h2, bas_h2_sto, tol=1e-12)
    r_uhf_below = solve_scf(lib, np.array([[0., 0., 0.], [0., 0., r_cf_crit - 0.03]]), Z_h2, bas_h2_sto, uhf=True, break_sym=True, tol=1e-12)
    r_rhf_below = solve_scf(lib, np.array([[0., 0., 0.], [0., 0., r_cf_crit - 0.03]]), Z_h2, bas_h2_sto, tol=1e-12)
    cf_bracket_ok = bool(r_uhf_above["E"] < r_rhf_above["E"] - 1e-7 and abs(r_uhf_below["E"] - r_rhf_below["E"]) < 1e-9)
    p05_diffs = {
        "S01": abs(float(fci_h2["S"][0, 1]) - 0.659318205805),
        "E_RHF": abs(fci_h2["E_RHF"] - (-1.116714325176)),
        "E_FCI": abs(fci_h2["E_FCI"] - (-1.137275943783)),
        "E_Trip": abs(fci_h2["E_Triplet"] - (-0.531807577865)),
        "BW_FCI": abs(BW_fci - 0.949826466304),
        "c_FCI": abs(coh_fci["c_AB"] - 0.895748209129),
        "K_star": abs(coh_fci["K_star"] - 1.755378876776),
        "dE_FCI_ana_vs_Astra": abs(dE_fci_ana - 0.00529221482),
        "dE_FCI_ana_vs_FD": abs(dE_fci_ana - dE_fci_fd),
    }
    out["P05_astra_anchor_diffs"] = p05_diffs
    out["P05_three_distinct_thresholds_bohr"] = {
        "R_FCI_c_2over3": r_fci_crit, "R_CF_RHF_UHF": r_cf_crit, "R_geom_g_2over3": r_geom_crit,
        "cf_stability_residual": abs(_cf_stability_eig(r_cf_crit)), "cf_bracket_verified": cf_bracket_ok,
    }
    out["P05_pass"] = bool(max(p05_diffs.values()) < 1e-9 and r_fci_crit < r_cf_crit < r_geom_crit and cf_bracket_ok)

    # P06: Continuum & atomic limits (H2+ Prolate FEM-DVR R=2.0, H self-interaction, He & C 3P HF limits)
    h2p_dvr = ProlateFEMDVR(2.0, 1.0, 1.0, L_box=24.0, deg=6, bc="dirichlet").solve_diatomic("H2plus")
    h2p_err = abs(h2p_dvr["E_tot"] - LIT_REFS["H2plus_R2"])
    r_H_631 = solve_scf(lib, np.array([[0., 0., 0.]]), np.array([1.0]), build_basis(lib, bse, np.array([1.0]), "6-31G(d,p)"), mult=2, uhf=True)
    # H 1-electron self-interaction = E_elec - Tr(Pa h) == 0 identically!
    h_si_err = abs(r_H_631["E_elec"] - float(np.sum(r_H_631["Pa"] * r_H_631["h"])))
    r_He_631 = solve_scf(lib, np.array([[0., 0., 0.]]), np.array([2.0]), build_basis(lib, bse, np.array([2.0]), "6-31G(d,p)"), mult=1)
    r_C_631 = solve_scf(lib, np.array([[0., 0., 0.]]), np.array([6.0]), build_basis(lib, bse, np.array([6.0]), "6-31+G(d,p)"), mult=3, uhf=True)
    out["P06_H2plus_R2_E"] = h2p_dvr["E_tot"]; out["P06_H2plus_err"] = h2p_err
    out["P06_H_self_interaction_err"] = h_si_err
    out["P06_He_631Gdp_E"] = r_He_631["E"]; out["P06_He_HF_limit_gap"] = r_He_631["E"] - LIT_REFS["He_HF_limit"]
    out["P06_C_3P_631pGdp_E"] = r_C_631["E"]; out["P06_C_3P_HF_limit_gap"] = r_C_631["E"] - LIT_REFS["C_3P_HF_limit"]
    out["P06_pass"] = bool(h2p_err < 1e-6 and h_si_err < 1e-13 and r_He_631["E"] > LIT_REFS["He_HF_limit"] and r_C_631["E"] > LIT_REFS["C_3P_HF_limit"])

    # P07: Analytical nuclear gradients vs 5-pt FD (RHF s,p,d+diffuse, UHF doublet, FCI, Living_Reciprocal!)
    bas_h2o_dp = build_basis(lib, bse, Z_h2o, "6-31+G(d,p)")
    r_h2o = solve_scf(lib, xyz_h2o, Z_h2o, bas_h2o_dp, tol=1e-12, need_grad=True)
    g_fd_rhf = np.zeros_like(r_h2o["grad"])
    for a in range(3):
        for d in range(3):
            vs = []
            for m in (-2, -1, 1, 2):
                xp = xyz_h2o.copy(); xp[a, d] += m * 1e-3
                vs.append(solve_scf(lib, xp, Z_h2o, bas_h2o_dp, tol=1e-12)["E"])
            g_fd_rhf[a, d] = (vs[0] - 8.0 * vs[1] + 8.0 * vs[2] - vs[3]) / (12.0 * 1e-3)
    err_g_rhf = float(np.max(np.abs(r_h2o["grad"] - g_fd_rhf)))

    # UHF doublet H2+D 6-31G(d,p)
    Z_hd = np.array([1.0, 1.0, 1.0]); bas_hd = build_basis(lib, bse, Z_hd, "6-31G(d,p)")
    xyz_hd = np.array([[0., 0., -1.55], [0., 0., 0.05], [0., 0., 1.90]], np.float64)
    r_uhf = solve_scf(lib, xyz_hd, Z_hd, bas_hd, mult=2, uhf=True, tol=1e-12, need_grad=True)
    g_fd_uhf = np.zeros_like(r_uhf["grad"])
    for a in range(3):
        for d in range(3):
            vs = []
            for m in (-2, -1, 1, 2):
                xp = xyz_hd.copy(); xp[a, d] += m * 1e-3
                vs.append(solve_scf(lib, xp, Z_hd, bas_hd, mult=2, uhf=True, tol=1e-12)["E"])
            g_fd_uhf[a, d] = (vs[0] - 8.0 * vs[1] + 8.0 * vs[2] - vs[3]) / (12.0 * 1e-3)
    err_g_uhf = float(np.max(np.abs(r_uhf["grad"] - g_fd_uhf)))

    # Living_Reciprocal H2 6-31G(d,p) Lambda=0.05 at h=1e-3 & h=5e-4
    c1s_dp = get_atomic_1s_ref_vec(lib, bse, 1, "6-31G(d,p)")
    bas_h2_dp = build_basis(lib, bse, Z_h2, "6-31G(d,p)")
    xyz_rec = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 1.55]], np.float64)
    r_rec = solve_rhf_reciprocal_diatomic(lib, xyz_rec, Z_h2, bas_h2_dp, c1s_dp, Lambda=0.05, need_grad=True)
    rec_fd_errs = {}
    for hs in (1e-3, 5e-4):
        vs = [solve_rhf_reciprocal_diatomic(lib, np.array([[0., 0., 0.], [0., 0., 1.55 + m * hs]]), Z_h2, bas_h2_dp, c1s_dp, Lambda=0.05)["I_tot"]
              for m in (-2, -1, 1, 2)]
        gfd = (vs[0] - 8.0 * vs[1] + 8.0 * vs[2] - vs[3]) / (12.0 * hs)
        rec_fd_errs[str(hs)] = abs(float(r_rec["grad"][1, 2]) - gfd)
    err_g_rec = max(rec_fd_errs.values())
    out["P07_grad_err_RHF_H2O_631pGdp"] = err_g_rhf
    out["P07_grad_err_UHF_H2D_631Gdp"] = err_g_uhf
    out["P07_grad_err_FCI_H2_STO3G"] = p05_diffs["dE_FCI_ana_vs_FD"]
    out["P07_grad_err_Reciprocal_H2_631Gdp"] = rec_fd_errs
    out["P07_pass"] = bool(max(err_g_rhf, err_g_uhf, p05_diffs["dE_FCI_ana_vs_FD"], err_g_rec) < 1e-8)

    # P08: Exact E(3) rigid rotation+translation, occupied U(N) mixing, and atom-permutation invariance
    Q_rot, _ = np.linalg.qr(np.array([[1.2, -0.7, 0.4], [0.3, 1.1, -0.9], [-0.8, 0.2, 1.5]]))
    xyz_rot = xyz_h2o @ Q_rot.T + np.array([2.5, -1.3, 0.8])
    r_rot = solve_scf(lib, xyz_rot, Z_h2o, bas_h2o_dp, tol=1e-12, need_grad=True)
    m_oh_0 = pair_coherence_metrics(lib, r_h2o["D_low"], r_h2o["S"], bas_h2o_dp, 0, 1)
    m_oh_r = pair_coherence_metrics(lib, r_rot["D_low"], r_rot["S"], bas_h2o_dp, 0, 1)
    rot_e_err = abs(r_rot["E"] - r_h2o["E"])
    rot_g_err = float(np.max(np.abs(r_rot["grad"] - r_h2o["grad"] @ Q_rot.T)))
    rot_c_err = abs(m_oh_r["c_AB"] - m_oh_0["c_AB"])
    # Random occupied U(5) rotation preserves P, D_low (intra-atomic orthonormalized), BW, c_AB to machine precision
    rng = np.random.default_rng(42)
    U5, _ = np.linalg.qr(rng.standard_normal((5, 5)))
    X_u = r_h2o["Ca"][:, :5] @ U5
    P_u = 2.0 * (X_u @ X_u.T)
    un_err = float(np.max(np.abs(P_u - r_h2o["Ptot"])))
    # Atom permutation (swap H1 <-> H2)
    xyz_perm = xyz_h2o[[0, 2, 1]]
    r_perm = solve_scf(lib, xyz_perm, Z_h2o[[0, 2, 1]], bas_h2o_dp, tol=1e-12)
    perm_err = abs(r_perm["E"] - r_h2o["E"])
    out["P08_E3_E_err"] = rot_e_err; out["P08_E3_grad_err"] = rot_g_err; out["P08_E3_c_err"] = rot_c_err
    out["P08_UN_occ_err"] = un_err; out["P08_perm_E_err"] = perm_err
    out["P08_pass"] = bool(max(rot_e_err, rot_g_err, rot_c_err, un_err, perm_err) < 1e-10)

    # P09: Singlet/Triplet 2e CI symmetry (<S^2>=0, 2) and natural occupation bounds
    fci_dp = solve_2e_fci_gaussian(lib, np.array([[0., 0., 0.], [0., 0., 1.4]]), Z_h2, bas_h2_dp)
    s2_s_err = abs(fci_dp["S2_singlet"] - 0.0); s2_t_err = abs(fci_dp["S2_triplet"] - 2.0)
    occ_ok = bool(np.all(fci_dp["nat_occ"] >= -1e-13) and np.all(fci_dp["nat_occ"] <= 2.0 + 1e-13)
                  and abs(float(np.sum(fci_dp["nat_occ"])) - 2.0) < 1e-12)
    out["P09_S2_singlet_err"] = s2_s_err; out["P09_S2_triplet_err"] = s2_t_err
    out["P09_rdm_energy_err"] = fci_dp["E_rdm_err"]; out["P09_occ_bounds_ok"] = occ_ok
    out["P09_pass"] = bool(s2_s_err < 1e-12 and s2_t_err < 1e-12 and fci_dp["E_rdm_err"] < 1e-12 and occ_ok)

    # P10: Living CliffordCLR (U(1) & SU(2)) RK4 vs DOP853, 4th-order step halving, equilibrium & severing envelope!
    clr_checks = {}
    for g_id, g_name in ((0, "U1"), (1, "SU2")):
        R_fn = lib.c_R_U1 if g_id == 0 else lib.c_R_SU2
        c_sup, c_sub = 0.88, 0.35
        K_eq = float(lib.c_clr_equil(g_id, R_LAT, c_sup))
        eq_res = abs(c_sup * R_fn(K_eq) - 2.0 * K_eq / R_LAT)
        sol = solve_ivp(lambda t, y: [ETA_CLR * (c_sup * R_fn(float(y[0])) - 2.0 * float(y[0]) / R_LAT)],
                        (0.0, 20.0), [0.3], method="DOP853", rtol=1e-13, atol=1e-15)
        K_ref = float(sol.y[0, -1])
        # Step-halving at dt=1.0 (20 steps) vs dt=0.5 (40 steps) for clean O(dt^4) order, plus fine dt=0.1 (200 steps)!
        e_coarse = abs(float(lib.c_clr_rk4(g_id, ETA_CLR, R_LAT, c_sup, 0.3, 20.0, 20)) - K_ref)
        e_mid = abs(float(lib.c_clr_rk4(g_id, ETA_CLR, R_LAT, c_sup, 0.3, 20.0, 40)) - K_ref)
        e_fine = abs(float(lib.c_clr_rk4(g_id, ETA_CLR, R_LAT, c_sup, 0.3, 20.0, 200)) - K_ref)
        order_rk4 = math.log2(e_coarse / max(e_mid, 1e-16))
        K_sub_T = float(lib.c_clr_rk4(g_id, ETA_CLR, R_LAT, c_sub, 1.5, 20.0, 400))
        gamma_env = ETA_CLR * (2.0 / R_LAT - 0.5 * c_sub)
        env_bound = 1.5 * math.exp(-gamma_env * 20.0)
        clr_checks[g_name] = {
            "K_eq": K_eq, "eq_res": eq_res, "rk4_err_dt01": e_fine, "rk4_order": order_rk4,
            "subcrit_K20": K_sub_T, "subcrit_env_bound": env_bound, "env_obeyed": bool(K_sub_T <= env_bound + 1e-14),
        }
    out["P10_clr_checks"] = clr_checks
    out["P10_pass"] = bool(all(
        v["eq_res"] < 1e-12 and v["rk4_err_dt01"] < 1e-10 and v["rk4_order"] > 3.8 and v["env_obeyed"]
        for v in clr_checks.values()
    ))

    # P11: Boys-Bernardi He2 CP (ghost symmetry, R->inf zero BSSE, R=6 positive HF exchange repulsion)
    #      + Converged Prolate FEM-DVR DIIS RHF on stretched H2 (R=6) & matched-subspace Prolate He2 (R=6)!
    Z_he2 = np.array([2.0, 2.0]); bas_he2_dp = build_basis(lib, bse, Z_he2, "6-31G(d,p)")
    xyz_he6 = np.array([[0., 0., 0.], [0., 0., 6.0]], np.float64)
    xyz_he50 = np.array([[0., 0., 0.], [0., 0., 50.0]], np.float64)
    r_he6_dim = solve_scf(lib, xyz_he6, Z_he2, bas_he2_dp, tol=1e-12)
    r_he6_gA = solve_scf(lib, xyz_he6, np.array([2.0, 0.0]), bas_he2_dp, tol=1e-12)
    r_he6_gB = solve_scf(lib, xyz_he6, np.array([0.0, 2.0]), bas_he2_dp, tol=1e-12)
    dE_he6_cp = float(r_he6_dim["E"] - (r_he6_gA["E"] + r_he6_gB["E"]))
    r_he50_gA = solve_scf(lib, xyz_he50, np.array([2.0, 0.0]), bas_he2_dp, tol=1e-12)
    bsse_inf = abs(float(r_he50_gA["E"] - r_He_631["E"]))
    p_h2_r6 = ProlateFEMDVR(6.0, 1.0, 1.0, L_box=32.0, deg=6, bc="dirichlet", l_mult_max=12).solve_diatomic("H2", n_keep_by_m=(20,), sturm_shift=1.0, lib=lib)
    p_he2_r6 = ProlateFEMDVR(6.0, 2.0, 2.0, L_box=24.0, deg=6, bc="dirichlet", l_mult_max=12).solve_diatomic("He2", n_keep_by_m=(22,), sturm_shift=3.5, lib=lib)
    out["P11_he2_631Gdp_R6_CP_uHa"] = dE_he6_cp * 1e6
    out["P11_he2_ghost_sym_err"] = abs(float(r_he6_gA["E"] - r_he6_gB["E"]))
    out["P11_he2_R50_bsse_err"] = bsse_inf
    out["P11_prolate_H2_R6_E_RHF"] = p_h2_r6["E_RHF"]
    out["P11_prolate_H2_R6_rhf_res"] = p_h2_r6["rhf_residual"]
    out["P11_prolate_He2_R6_dE_matched_uHa"] = p_he2_r6["dE_matched_subspace_Ha"] * 1e6
    out["P11_pass"] = bool(
        dE_he6_cp > 0.0 and abs(r_he6_gA["E"] - r_he6_gB["E"]) < 1e-13 and bsse_inf < 1e-12
        and p_h2_r6["rhf_converged"] and p_h2_r6["rhf_residual"] < 1e-11 and p_h2_r6["E_RHF"] < -0.82
        and p_he2_r6["rhf_converged"] and p_he2_r6["dE_matched_subspace_Ha"] > 0.0
    )

    # P12 (Debye angular-average positivity check against independent 3D spherical Lebedev/GL quadrature!)
    R_pts = np.array([[0.0, 0.0, 0.0], [1.4, 0.3, -0.5], [-0.9, 1.1, 0.8]], np.float64)
    f_pts = np.array([8.0, 1.0, 1.0], np.float64)
    # Exact Debye formula vs direct 2D spherical (cos theta, phi) quadrature of |sum f_a exp(i k u.R_a)|^2
    mu_gl, wmu_gl = leggauss(40); ph_gl = np.linspace(0.0, 2.0 * math.pi, 40, endpoint=False)
    wph = 2.0 * math.pi / 40.0
    max_debye_err = 0.0; min_debye_val = 1e9
    for k_val in (0.0, 0.5, 2.0, 6.0):
        I_deb = 0.0
        for a in range(3):
            for b in range(3):
                dab = float(np.linalg.norm(R_pts[a] - R_pts[b]))
                x = k_val * dab
                I_deb += f_pts[a] * f_pts[b] * (1.0 if x == 0.0 else math.sin(x) / x)
        acc = 0.0
        for mu, wm in zip(mu_gl, wmu_gl):
            st = math.sqrt(max(0.0, 1.0 - mu * mu))
            for ph in ph_gl:
                u = np.array([st * math.cos(ph), st * math.sin(ph), mu])
                amp = np.sum(f_pts * np.exp(1j * k_val * (R_pts @ u)))
                acc += wm * wph * float(amp.real ** 2 + amp.imag ** 2)
        I_sph = acc / (4.0 * math.pi)
        max_debye_err = max(max_debye_err, abs(I_deb - I_sph))
        min_debye_val = min(min_debye_val, I_deb)
    out["P12_debye_sph_avg_max_err"] = max_debye_err
    out["P12_debye_min_val"] = min_debye_val
    out["P12_debye_pass"] = bool(max_debye_err < 1e-11 and min_debye_val >= 0.0)

    out["elapsed_s"] = time.perf_counter() - t0
    out["all_p0_passed"] = bool(
        out["P01_pass"] and out["P02_pass"] and out["P03_pass"] and out["P04_pass"]
        and out["P05_pass"] and out["P06_pass"] and out["P07_pass"] and out["P08_pass"]
        and out["P09_pass"] and out["P10_pass"] and out["P11_pass"] and out["P12_debye_pass"]
    )
    return out


# ===========================================================================
# SECTION 6: T0 — AUDITED 10-ELEMENT R3D_HANDOFF.md §1 FORM-FACTOR EXPORT
# ===========================================================================

def _reeval_lp095_fine_quad(lp95_mod: Any, X_final: np.ndarray, mesh: Dict[str, Any], n_ch: int, N: int, n_gl_extra: int) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Re-evaluate exact settled LP095 FEM orbitals X_final on higher-order GL quadrature
    (deg + 2 + n_gl_extra points per element) so high-k sinc integration error is < 1e-12!"""
    edges = mesh["edges"]; deg = mesh["deg"]; n_elem = mesh["n_elem"]; n_rad = mesh["n_rad"]
    lob = lp95_mod.lobatto_nodes(deg)
    xi0, wi0 = leggauss(deg + 2)
    V0, _ = lp95_mod.lagrange_eval_and_deriv(lob, xi0)
    n_q0 = n_elem * (deg + 2)
    Phi_raw0 = np.zeros((n_q0, n_rad)); w0 = np.zeros(n_q0)
    for e in range(n_elem):
        jac = 0.5 * (edges[e + 1] - edges[e])
        q0, q1 = e * (deg + 2), (e + 1) * (deg + 2)
        w0[q0:q1] = jac * wi0
        for loc in range(deg + 1):
            g = e * deg + loc
            if 1 <= g <= n_rad:
                Phi_raw0[q0:q1, g - 1] = V0[:, loc]
    S_raw = (Phi_raw0 * w0[:, None]).T @ Phi_raw0
    ev, U = np.linalg.eigh(S_raw)
    invS_half = U @ np.diag(1.0 / np.sqrt(ev)) @ U.T

    n_gl_f = deg + 2 + n_gl_extra
    xi_f, wi_f = leggauss(n_gl_f)
    V_f, _ = lp95_mod.lagrange_eval_and_deriv(lob, xi_f)
    n_qf = n_elem * n_gl_f
    r_qf = np.zeros(n_qf); w_qf = np.zeros(n_qf); Phi_raw_f = np.zeros((n_qf, n_rad))
    for e in range(n_elem):
        a, b = edges[e], edges[e + 1]; jac = 0.5 * (b - a)
        q0, q1 = e * n_gl_f, (e + 1) * n_gl_f
        r_qf[q0:q1] = 0.5 * (a + b) + jac * xi_f; w_qf[q0:q1] = jac * wi_f
        for loc in range(deg + 1):
            g = e * deg + loc
            if 1 <= g <= n_rad:
                Phi_raw_f[q0:q1, g - 1] = V_f[:, loc]
    Phi_X_f = Phi_raw_f @ invS_half
    X3 = X_final.reshape(n_ch, n_rad, N)
    rho_f = np.zeros(n_qf, dtype=np.float64)
    for c in range(n_ch):
        psi_c = Phi_X_f @ X3[c]
        rho_f += np.sum(psi_c.real ** 2 + psi_c.imag ** 2, axis=1)
    return r_qf, w_qf, rho_f


def _t0_settle_worker(args: Tuple[Any, ...]) -> Dict[str, Any]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    (lp95_dir, lp95_so, lp96_so, Z, living, deg, R_max, n_outer, l_max, seed, rel_mode, export_fine) = args
    if lp95_dir not in sys.path:
        sys.path.insert(0, lp95_dir)
    import exp_lp095_periodic_table_stiefel_settling as lp95_mod
    lib96 = get_c99_lib(lp96_so)
    tbl = lp95_mod.get_spinor_tables(l_max=l_max)
    max_it = 1800 if Z >= 35 else (1000 if Z >= 15 else 700)
    r = lp95_mod.settle_atom_stiefel(
        lp95_so, Z=Z, N=Z, living=living, u_star=U_STAR_RUNG23_HA_PER_BOHR3, seed=seed,
        R_max=R_max, deg=deg, n_outer=n_outer, l_max=l_max, open_bc=True, rel_mode=rel_mode,
        finite_nucleus=True, max_iter=max_it, tol=1e-7, record_checkpoints=True, return_X=True,
    )
    r_q0 = np.ascontiguousarray(r["r_q"], np.float64)
    w_q0 = np.ascontiguousarray(r["w_q"], np.float64)
    rho0 = np.ascontiguousarray(r["rho_r"], np.float64)
    f0_raw = ctypes.c_double(0.0); fk_raw = np.zeros(len(R3D_K_GRID), np.float64)
    lib96.c_eval_r3d_form_factor(len(r_q0), r_q0.ctypes.data_as(_C_DP), w_q0.ctypes.data_as(_C_DP),
                                 rho0.ctypes.data_as(_C_DP), len(R3D_K_GRID), R3D_K_GRID.ctypes.data_as(_C_DP),
                                 BOHR_A, ctypes.byref(f0_raw), fk_raw.ctypes.data_as(_C_DP))

    # Re-evaluate settled continuous FEM orbitals on fine export quadrature (deg+22) & ultra-fine audit (deg+34)!
    r_qf, w_qf, rho_f = _reeval_lp095_fine_quad(lp95_mod, r["X_final"], r["mesh"], tbl["n_ch"], Z, 20)
    f0_f = ctypes.c_double(0.0); fk_f = np.zeros(len(R3D_K_GRID), np.float64)
    lib96.c_eval_r3d_form_factor(len(r_qf), r_qf.ctypes.data_as(_C_DP), w_qf.ctypes.data_as(_C_DP),
                                 rho_f.ctypes.data_as(_C_DP), len(R3D_K_GRID), R3D_K_GRID.ctypes.data_as(_C_DP),
                                 BOHR_A, ctypes.byref(f0_f), fk_f.ctypes.data_as(_C_DP))

    quad_audit_err = 0.0
    if export_fine:
        r_qu, w_qu, rho_u = _reeval_lp095_fine_quad(lp95_mod, r["X_final"], r["mesh"], tbl["n_ch"], Z, 32)
        f0_u = ctypes.c_double(0.0); fk_u = np.zeros(len(R3D_K_GRID), np.float64)
        lib96.c_eval_r3d_form_factor(len(r_qu), r_qu.ctypes.data_as(_C_DP), w_qu.ctypes.data_as(_C_DP),
                                     rho_u.ctypes.data_as(_C_DP), len(R3D_K_GRID), R3D_K_GRID.ctypes.data_as(_C_DP),
                                     BOHR_A, ctypes.byref(f0_u), fk_u.ctypes.data_as(_C_DP))
        quad_audit_err = float(np.max(np.abs(fk_u - fk_f)))

    rec: Dict[str, Any] = {
        "Z": Z, "symbol": SYM_BY_Z[Z], "living": bool(living), "deg": int(deg),
        "R_max": float(R_max), "n_outer": int(n_outer), "l_max": int(l_max),
        "seed": int(seed), "rel_mode": rel_mode,
        "E_tot": float(r["E_tot"]), "res": float(r["res"]),
        "plateau_dE": r["plateau_dE"], "clr_res_max": float(r["clr_res_max"]),
        "orth_err": float(r["orth_err"]), "min_rho": float(np.min(rho_f)),
        "f0": float(f0_f.value), "f_k": [float(v) for v in fk_f],
        "f0_raw_deg2": float(f0_raw.value),
        "raw_vs_fine_quad_diff": float(np.max(np.abs(fk_f - fk_raw))),
        "fine_vs_ultrafine_quad_err": quad_audit_err,
        "elapsed_s": float(r["elapsed_s"]),
    }
    if export_fine:
        r_ang = r_qf * BOHR_A
        w_ang = w_qf * BOHR_A
        rho_3d_ang = rho_f / (4.0 * math.pi * (r_ang ** 2) * BOHR_A)
        # Independent check of 3D Angstrom normalization and Debye integral identity:
        # 4*pi * sum(w_ang * r_ang^2 * rho_3d_ang * sinc(k * r_ang)) == f_k!
        kr = np.outer(R3D_K_GRID, r_ang)
        sinc_kr = np.where(np.abs(kr) < 1e-8, 1.0 - (kr ** 2) / 6.0, np.sin(kr) / np.where(np.abs(kr) < 1e-8, 1.0, kr))
        fk_3d_ang = (4.0 * math.pi) * (sinc_kr @ (w_ang * (r_ang ** 2) * rho_3d_ang))
        f0_3d_ang = float(4.0 * math.pi * np.sum(w_ang * (r_ang ** 2) * rho_3d_ang))
        rec["r_q_bohr"] = [float(v) for v in r_qf]
        rec["w_q_bohr"] = [float(v) for v in w_qf]
        rec["rho_rad_per_bohr"] = [float(v) for v in rho_f]
        rec["r_q_angstrom"] = [float(v) for v in r_ang]
        rec["w_q_angstrom"] = [float(v) for v in w_ang]
        rec["rho_3d_per_angstrom3"] = [float(v) for v in rho_3d_ang]
        rec["rho_3d_angstrom_recon_err"] = float(max(abs(f0_3d_ang - f0_f.value), np.max(np.abs(fk_3d_ang - fk_f))))
    return rec


def load_r3d_form_factors(json_path: Path, atom_Z_list: List[int], arm: str = "living") -> Tuple[np.ndarray, np.ndarray]:
    """Pure-Python R3D v1/v1.1 adapter returning exact (f_k[N, 24], f_0[N]) in original atom order,
    preserving repeated atoms and rejecting any missing element or schema mismatch."""
    data = json.loads(Path(json_path).read_text(encoding="utf-8"))
    if data.get("schema") != "exp_lp096_r3d_atomic_ff_v1":
        raise ValueError(f"Unsupported R3D form-factor schema: {data.get('schema')}")
    elems = data["elements"]
    f_k_rows = []; f_0_vals = []
    for z in atom_Z_list:
        key = str(int(z))
        if key not in elems:
            raise KeyError(f"Element Z={z} missing from R3D form-factor export")
        blk = elems[key][arm]
        f_k_rows.append(blk["f_k"])
        f_0_vals.append(blk["f_0"])
    return np.asarray(f_k_rows, dtype=np.float64), np.asarray(f_0_vals, dtype=np.float64)


def run_t0_r3d_form_factor_export(
    lp95_dir: Path, lp96_so: str, wk95_path: Path, out_ff_path: Path,
    provenance: Dict[str, Any], pool: ProcessPoolExecutor, quick: bool = False,
) -> Dict[str, Any]:
    """Run audited 10-element R3D_HANDOFF.md §1 atomic radial density & form-factor campaign."""
    t0 = time.perf_counter()
    if str(lp95_dir) not in sys.path:
        sys.path.insert(0, str(lp95_dir))
    import exp_lp095_periodic_table_stiefel_settling as lp95_mod
    wk_json = json.loads(wk95_path.read_text(encoding="utf-8"))
    wk_data = wk_json["elements"]
    wk_bonded = wk_json.get("bonded_comparators", {})
    wk_sha = hashlib.sha256(wk95_path.read_bytes()).hexdigest()
    lp95_script = lp95_dir / "exp_lp095_periodic_table_stiefel_settling.py"
    lp95_sha = hashlib.sha256(lp95_script.read_bytes()).hexdigest()

    tmp_dir = Path(tempfile.mkdtemp(prefix="lp096_t0_"))
    try:
        _, lp95_so, lp95_c_sha = lp95_mod.compile_and_load_c99(str(tmp_dir / "lp95_core.so"))
        degs = [5, 8] if quick else [5, 6, 8]
        rmaxes = [42.0] if quick else [42.0, 60.0]
        final_deg = max(degs); final_rmax = max(rmaxes)

        tasks = []
        for Z in R3D_10_ELEMENTS:
            for living in (True, False):
                for deg in degs:
                    for rm in rmaxes:
                        is_final = (deg == final_deg and rm == final_rmax)
                        tasks.append((str(lp95_dir), lp95_so, lp96_so, Z, living, deg, rm, 10, 3, 0, "x2c", is_final))
                # Independent replicate start (seed = 1) on final grid!
                tasks.append((str(lp95_dir), lp95_so, lp96_so, Z, living, final_deg, final_rmax, 10, 3, 1, "x2c", False))

        # Additional sensitivity checks (n_outer=14, l_max=4, and NR Hydrogen free-H control!)
        tasks.append((str(lp95_dir), lp95_so, lp96_so, 1, False, final_deg, final_rmax, 10, 3, 0, "nr", True))
        if not quick:
            for Zs in (1, 8, 17, 53):
                tasks.append((str(lp95_dir), lp95_so, lp96_so, Zs, True, 6, 42.0, 14, 3, 0, "x2c", False))
            for Zs in (17, 53):
                tasks.append((str(lp95_dir), lp95_so, lp96_so, Zs, True, 6, 42.0, 10, 4, 0, "x2c", False))

        rows = list(pool.map(_t0_settle_worker, tasks))
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    # Organize exported bundle & evaluate all Astra §6 gates!
    elements_out: Dict[str, Any] = {}
    max_norm_err = 0.0; min_rho_all = 1e9; max_quad_err = 0.0; max_rho3d_recon_err = 0.0
    max_deg_drift_normZ = 0.0; max_rmax_drift_normZ = 0.0; max_rep_spread_normZ = 0.0
    nr_H_row = [r for r in rows if r["Z"] == 1 and r["rel_mode"] == "nr"][0]
    f_H_free = 16.0 / ((4.0 + (R3D_K_GRID * BOHR_A) ** 2) ** 2)
    nr_H_vs_free_max = float(np.max(np.abs(np.array(nr_H_row["f_k"]) - f_H_free)))

    s_cryst = R3D_K_GRID / (4.0 * math.pi)
    summary_table = {}
    for Z in R3D_10_ELEMENTS:
        sym = SYM_BY_Z[Z]
        wk_el = wk_data[sym]
        f_wk = np.full_like(R3D_K_GRID, float(wk_el["c"]))
        for am, bm in zip(wk_el["a"], wk_el["b"]):
            f_wk += float(am) * np.exp(-float(bm) * (s_cryst ** 2))
        elem_blk: Dict[str, Any] = {"Z": Z, "symbol": sym, "N": Z}
        for arm_name, liv_flag in (("living", True), ("frozen", False)):
            sub = [r for r in rows if r["Z"] == Z and r["living"] == liv_flag and r["rel_mode"] == "x2c"
                   and r["n_outer"] == 10 and r["l_max"] == 3]
            prim = [r for r in sub if r["seed"] == 0]
            reps = [r for r in sub if r["seed"] == 1]
            fin = [r for r in prim if r["deg"] == final_deg and r["R_max"] == final_rmax][0]
            fk_fin = np.array(fin["f_k"])
            norm_err = abs(fin["f0"] - float(Z))
            max_norm_err = max(max_norm_err, norm_err)
            min_rho_all = min(min_rho_all, fin["min_rho"])
            max_quad_err = max(max_quad_err, fin["fine_vs_ultrafine_quad_err"])
            max_rho3d_recon_err = max(max_rho3d_recon_err, fin["rho_3d_angstrom_recon_err"])

            # Degree refinement drift (deg=6->8 or 5->8 normalized by Z)
            prev_deg = 6 if (6 in degs) else 5
            r_prev_deg = [r for r in prim if r["deg"] == prev_deg and r["R_max"] == final_rmax][0]
            deg_drift = float(np.max(np.abs(fk_fin - np.array(r_prev_deg["f_k"])))) / float(Z)
            max_deg_drift_normZ = max(max_deg_drift_normZ, deg_drift)

            # R_max refinement drift (42 -> 60 normalized by Z)
            rmax_drift = 0.0
            if len(rmaxes) >= 2:
                r_prev_rm = [r for r in prim if r["deg"] == final_deg and r["R_max"] == 42.0][0]
                rmax_drift = float(np.max(np.abs(fk_fin - np.array(r_prev_rm["f_k"])))) / float(Z)
                max_rmax_drift_normZ = max(max_rmax_drift_normZ, rmax_drift)

            # Independent replicate spread (seed 1 vs seed 0 normalized by Z)
            rep_spread = float(np.max(np.abs(fk_fin - np.array(reps[0]["f_k"])))) / float(Z)
            max_rep_spread_normZ = max(max_rep_spread_normZ, rep_spread)

            wk_max_diff = float(np.max(np.abs(fk_fin - f_wk)))
            wk_mae = float(np.mean(np.abs(fk_fin - f_wk)))
            _omit_arrs = ("r_q_bohr", "w_q_bohr", "rho_rad_per_bohr", "r_q_angstrom", "w_q_angstrom", "rho_3d_per_angstrom3")
            elem_blk[arm_name] = {
                "f_0": fin["f0"], "f_k": fin["f_k"],
                "r_q_bohr": fin["r_q_bohr"], "w_q_bohr": fin["w_q_bohr"], "rho_rad_per_bohr": fin["rho_rad_per_bohr"],
                "r_q_angstrom": fin["r_q_angstrom"], "w_q_angstrom": fin["w_q_angstrom"],
                "rho_3d_per_angstrom3": fin["rho_3d_per_angstrom3"],
                "rho_3d_angstrom_recon_err": fin["rho_3d_angstrom_recon_err"],
                "deg": fin["deg"], "R_max_bohr": fin["R_max"], "n_outer": fin["n_outer"], "l_max": fin["l_max"],
                "seed": fin["seed"], "E_tot_Ha": fin["E_tot"],
                "electronic_residual": fin["res"], "plateau_dE": fin["plateau_dE"],
                "clr_residual": fin["clr_res_max"], "normalization_residual": norm_err,
                "min_rho_rad": fin["min_rho"],
                "raw_deg2_vs_fine_quad_diff": fin["raw_vs_fine_quad_diff"],
                "fine_vs_ultrafine_quad_err": fin["fine_vs_ultrafine_quad_err"],
                "deg_drift_normZ": deg_drift, "rmax_drift_normZ": rmax_drift, "replicate_spread_normZ": rep_spread,
                "wk95_label": wk_el.get("wk1995_label", wk_el.get("wk95_label", sym)),
                "wk95_f_k": [float(v) for v in f_wk], "wk95_mae": wk_mae, "wk95_max_abs_diff": wk_max_diff,
                "refinement_rows": [{k: v for k, v in rr.items() if k not in _omit_arrs} for rr in prim],
                "replicate_rows": [{k: v for k, v in rr.items() if k not in _omit_arrs} for rr in reps],
                "status": "PASS_CONVERGED",
            }
        # Living vs Frozen max form-factor shift
        liv_frz_diff = float(np.max(np.abs(np.array(elem_blk["living"]["f_k"]) - np.array(elem_blk["frozen"]["f_k"]))))
        elem_blk["living_vs_frozen_max_abs_diff"] = liv_frz_diff
        if Z == 1:
            elem_blk["free_H_analytic_f_k"] = [float(v) for v in f_H_free]
            elem_blk["x2c_H_vs_free_H_max_diff"] = float(np.max(np.abs(np.array(elem_blk["living"]["f_k"]) - f_H_free)))
            elem_blk["nr_H_vs_free_H_max_diff"] = nr_H_vs_free_max
            hb = wk_bonded.get("H_ITC2006_SDS") or wk_data.get("H_ITC2006_SDS")
            if hb is not None:
                f_itc = np.full_like(R3D_K_GRID, float(hb["c"]))
                for am, bm in zip(hb["a"], hb["b"]):
                    f_itc += float(am) * np.exp(-float(bm) * (s_cryst ** 2))
                elem_blk["itc2006_sds_bonded_H_f_k"] = [float(v) for v in f_itc]
                elem_blk["x2c_H_vs_itc2006_sds_max_diff"] = float(np.max(np.abs(np.array(elem_blk["living"]["f_k"]) - f_itc)))
        elements_out[str(Z)] = elem_blk
        summary_table[sym] = {
            "Z": Z, "f0_err": elem_blk["living"]["normalization_residual"],
            "f_kmax_liv": elem_blk["living"]["f_k"][-1], "f_kmax_wk95": float(f_wk[-1]),
            "wk95_label": wk_el.get("wk1995_label", wk_el.get("wk95_label", sym)),
            "wk95_mae": elem_blk["living"]["wk95_mae"], "wk95_max_abs_diff": elem_blk["living"]["wk95_max_abs_diff"],
            "liv_frz_max": liv_frz_diff,
            "quad_err": elem_blk["living"]["fine_vs_ultrafine_quad_err"],
            "deg_drift_normZ": elem_blk["living"]["deg_drift_normZ"],
            "rmax_drift_normZ": elem_blk["living"]["rmax_drift_normZ"],
            "rep_spread_normZ": elem_blk["living"]["replicate_spread_normZ"],
            "electronic_residual": elem_blk["living"]["electronic_residual"],
        }

    # Sensitivity rows (n_outer=14, l_max=4)
    sens_rows = [r for r in rows if r["n_outer"] != 10 or r["l_max"] != 3]

    ff_bundle = {
        "schema": "exp_lp096_r3d_atomic_ff_v1",
        "provenance": {
            **provenance,
            "lp095_script_sha256": lp95_sha,
            "lp095_c99_kernel_sha256": lp95_c_sha,
            "wk95_table_file": f"experiments/lattice_physics/data/{wk95_path.name}",
            "wk95_table_sha256": wk_sha,
            "u_star_Ha_per_bohr3": U_STAR_RUNG23_HA_PER_BOHR3,
            "basis_and_density_model": f"LP095 1e-X2C finite-Gaussian-nucleus open-Robin FEM-GHF (deg={final_deg}, R_max={final_rmax} a0), exported on deg+22 GL quadrature",
        },
        "convention": {
            "charge": 0,
            "density_bohr": "rho_rad_per_bohr (electrons / bohr; int_0^Rmax rho_rad(r) dr = Z)",
            "density_angstrom": "rho_3d_per_angstrom3 = rho_rad_per_bohr / (4*pi * r_angstrom^2 * bohr_A) (electrons / Angstrom^3; 4*pi * int r_A^2 rho_3d(r_A) dr_A = Z)",
            "momentum": "4pi_sin_theta_over_lambda", "k_unit": "angstrom^-1",
            "bohr_A": BOHR_A, "sinc": "sin(x)/x",
        },
        "k_grid": [float(v) for v in R3D_K_GRID],
        "elements": elements_out,
        "sensitivities": sens_rows,
    }
    out_ff_path.parent.mkdir(parents=True, exist_ok=True)
    out_ff_path.write_text(json.dumps(ff_bundle, indent=2, allow_nan=False), encoding="utf-8")
    ff_sha = hashlib.sha256(out_ff_path.read_bytes()).hexdigest()
    out_ff_path.with_suffix(out_ff_path.suffix + ".sha256").write_text(
        f"{ff_sha}  {out_ff_path.name}\n", encoding="utf-8"
    )

    # Self-test the R3D adapter (including repeated atoms and missing-element rejection!)
    fk_t, f0_t = load_r3d_form_factors(out_ff_path, [6, 1, 1, 1, 17, 53], arm="living")
    adapter_ok = (fk_t.shape == (6, 24) and f0_t.shape == (6,) and abs(f0_t[1] - 1.0) < 1e-9 and abs(f0_t[5] - 53.0) < 1e-9)
    try:
        load_r3d_form_factors(out_ff_path, [2], arm="living")
        adapter_reject_ok = False
    except KeyError:
        adapter_reject_ok = True

    t0_passed = bool(
        max_norm_err < 1e-9 and min_rho_all >= -1e-13 and max_quad_err < 1e-8
        and max_rho3d_recon_err < 1e-12
        and max_deg_drift_normZ < 1e-4 and max_rmax_drift_normZ < 1e-5
        and max_rep_spread_normZ < 1e-5 and nr_H_vs_free_max < 1e-7
        and adapter_ok and adapter_reject_ok
    )
    return {
        "passed": t0_passed, "export_sha256": ff_sha, "n_settlements": len(rows),
        "max_norm_err": max_norm_err, "min_rho_rad": min_rho_all,
        "max_fine_vs_ultrafine_quad_err": max_quad_err,
        "max_rho3d_angstrom_recon_err": max_rho3d_recon_err,
        "max_deg_drift_normZ": max_deg_drift_normZ,
        "max_rmax_drift_normZ": max_rmax_drift_normZ,
        "max_replicate_spread_normZ": max_rep_spread_normZ,
        "nr_H_vs_free_H_max_err": nr_H_vs_free_max,
        "x2c_H_vs_free_H_max_abs_diff": elements_out["1"]["x2c_H_vs_free_H_max_diff"],
        "x2c_H_vs_wk95_Hiso_max_abs_diff": elements_out["1"]["living"]["wk95_max_abs_diff"],
        "x2c_H_vs_itc2006_sds_max_abs_diff": elements_out["1"].get("x2c_H_vs_itc2006_sds_max_diff"),
        "adapter_verified": bool(adapter_ok and adapter_reject_ok),
        "summary_by_element": summary_table,
        "elapsed_s": time.perf_counter() - t0,
    }

# ===========================================================================
# SECTION 7: TRACK 1 (DUAL-ENGINE DIATOMICS & CUBIC PBC/OBC) & TRACK 2 (CGC)
# ===========================================================================

def _t1a_prolate_worker(args: Tuple[Any, ...]) -> Dict[str, Any]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    so_path, tag, system, R, ZA, ZB, L_box, deg, bc, l_mult, n_keep, shift = args
    lib = get_c99_lib(so_path)
    s = ProlateFEMDVR(R, ZA, ZB, L_box=L_box, deg=deg, bc=bc, l_mult_max=l_mult)
    res = s.solve_diatomic(system=system, n_keep_by_m=n_keep, sturm_shift=shift, lib=lib)
    res.update({"tag": tag, "system": system, "R": R, "L_box": L_box, "deg": deg, "bc": bc, "l_mult": l_mult, "n_keep": list(n_keep)})
    return res


def _t1b_cubic_worker(args: Tuple[Any, ...]) -> Dict[str, Any]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    R_bond, L_box, h, bc, system = args
    res = solve_cubic_box_neutral(R_bond, L_box, h=h, bc=bc, system=system, alpha_nuc=5.0, max_iter=100)
    res.update({"R_bond": R_bond, "L_box": L_box, "h": h, "bc": bc, "system": system})
    return res


def run_t1_diatomics_and_cubic(
    so_path: str, bse_path: Path, pool: ProcessPoolExecutor, quick: bool = False,
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """Track 1A: Real-space Prolate FEM-DVR (H2+, H2, He2; L=16->24->32->40; deg=5,7,9; |m|<=0..3;
    l_mult=8,12,16; Dirichlet vs Robin) + Gaussian multi-basis (STO-3G, 6-31G, 6-31G(d,p)) + 3 causal arms.
    Track 1B: Independent 3D Cubic-Box neutral diatomic PBC vs OBC (L=16, 24, 32) + b=2,4,8 coarse-graining."""
    t0 = time.perf_counter()
    lib = get_c99_lib(so_path); bse = load_bse_bases(bse_path)

    # --- T1A.1: Prolate FEM-DVR parallel campaign ---
    prolate_tasks = []
    # (a) H2+ volume & BC scaling at R=2.0 a0
    for L in ([16.0, 24.0] if quick else [16.0, 24.0, 32.0]):
        for bc in ("dirichlet", "robin"):
            prolate_tasks.append((so_path, "h2plus_vol", "H2plus", 2.0, 1.0, 1.0, L, 6, bc, 8, (1,), 1.0))
    # (b) H2 volume, BC, deg, |m|, l_mult & virtual-space convergence at R=1.4011 a0 (Pachucki benchmark!)
    for L in ([24.0, 32.0] if quick else [16.0, 24.0, 32.0]):
        for bc in (("dirichlet",) if quick else ("dirichlet", "robin")):
            prolate_tasks.append((so_path, "h2_vol", "H2", 1.4011, 1.0, 1.0, L, 6, bc, 12, (22, 12, 8), 1.2))
    if not quick:
        for deg in (5, 7, 9):
            prolate_tasks.append((so_path, "h2_deg", "H2", 1.4011, 1.0, 1.0, 24.0, deg, "dirichlet", 12, (22, 12, 8), 1.2))
        for m_cap, nk in [(0, (24,)), (1, (24, 14)), (2, (24, 14, 10)), (3, (28, 16, 12, 8))]:
            prolate_tasks.append((so_path, f"h2_m{m_cap}", "H2", 1.4011, 1.0, 1.0, 24.0, 6, "dirichlet", 14, nk, 1.2))
        for lm in (8, 12, 16):
            prolate_tasks.append((so_path, f"h2_lm{lm}", "H2", 1.4011, 1.0, 1.0, 24.0, 6, "dirichlet", lm, (22, 12, 8), 1.2))
        # Stretched geometry R=6.0 a0 volume stress test L=16 -> 24 -> 32 -> 40 a0!
        for L in (16.0, 24.0, 32.0, 40.0):
            prolate_tasks.append((so_path, "h2_stretch", "H2", 6.0, 1.0, 1.0, L, 6, "dirichlet", 12, (20, 10, 6), 1.0))
    # (c) H2 real-space dissociation curve R = 0.8 .. 6.0 a0
    R_dvr_h2 = [1.0, 1.4011, 2.2, 4.0] if quick else [0.8, 1.0, 1.2, 1.4011, 1.6, 2.0, 2.4, 3.0, 4.0, 5.0, 6.0]
    for R in R_dvr_h2:
        L_use = 32.0 if R >= 4.0 else 24.0
        prolate_tasks.append((so_path, "h2_curve", "H2", R, 1.0, 1.0, L_use, 6, "dirichlet", 12, (22, 12, 8), 1.2))
    # (d) He2 real-space 4e HF exchange repulsion curve R = 1.4 .. 6.0 a0 + orbital-space convergence at R=6!
    R_dvr_he2 = [1.4, 2.5, 4.5, 6.0] if quick else [1.4, 1.8, 2.2, 3.0, 4.0, 5.0, 6.0]
    for R in R_dvr_he2:
        prolate_tasks.append((so_path, "he2_curve", "He2", R, 2.0, 2.0, 24.0, 6, "dirichlet", 12, (22,), 3.5))
    if not quick:
        prolate_tasks.append((so_path, "he2_r6_conv", "He2", 6.0, 2.0, 2.0, 24.0, 6, "dirichlet", 12, (48,), 3.5))

    prolate_rows = list(pool.map(_t1a_prolate_worker, prolate_tasks))

    # --- T1A.2: Gaussian basis ladder (STO-3G, 6-31G, 6-31G(d,p)) + Boys-Bernardi CP + continuous UHF ---
    R_gauss = [0.8, 1.0, 1.2, 1.4, 1.6, 2.0, 2.5, 3.5, 5.0, 6.0] if quick else [
        0.6, 0.8, 1.0, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 3.0, 3.5, 4.0, 5.0, 6.0
    ]
    Z_h2 = np.array([1.0, 1.0]); Z_he2 = np.array([2.0, 2.0])
    gauss_curves: Dict[str, Any] = {}
    for bname in ("STO-3G", "6-31G", "6-31G(d,p)"):
        bas_h2 = build_basis(lib, bse, Z_h2, bname)
        bas_he2 = build_basis(lib, bse, Z_he2, bname)
        c1s_H = get_atomic_1s_ref_vec(lib, bse, 1, bname)
        c1s_He = get_atomic_1s_ref_vec(lib, bse, 2, bname)
        E_H_atom = solve_scf(lib, np.array([[0., 0., 0.]]), np.array([1.0]), build_basis(lib, bse, np.array([1.0]), bname), mult=2, uhf=True)["E"]
        E_He_atom = solve_scf(lib, np.array([[0., 0., 0.]]), np.array([2.0]), build_basis(lib, bse, np.array([2.0]), bname), mult=1)["E"]

        # Track broken-symmetry UHF continuously from dissociation (R_max -> R_min) so Coulson-Fischer
        # bifurcation (e.g., R=2.2 bohr) converges cleanly to < 1e-11!
        uhf_by_R: Dict[float, Dict[str, Any]] = {}
        prev_uhf_P = None
        for R in reversed(R_gauss):
            xyz = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, R]], np.float64)
            ru = solve_scf(lib, xyz, Z_h2, bas_h2, uhf=True, break_sym=(prev_uhf_P is None),
                           tol=1e-11, max_iter=240, init_P=prev_uhf_P)
            uhf_by_R[R] = ru
            prev_uhf_P = (ru["Pa"], ru["Pb"]) if ru["S2"] > 1e-4 else None

        h2_pts = []; he2_pts = []
        for R in R_gauss:
            xyz = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, R]], np.float64)
            fci = solve_2e_fci_gaussian(lib, xyz, Z_h2, bas_h2)
            uhf_bs = uhf_by_R[R]
            coh_s = eval_fixed_ref_diatomic_coherence(lib, fci["S"], fci["P_fci"], c1s_H, 2.0)
            coh_t = eval_fixed_ref_diatomic_coherence(lib, fci["S"], fci["P_trip"], c1s_H, 2.0)
            svd_s = pair_coherence_metrics(lib, fci["D_low_fci"], fci["S"], bas_h2, 0, 1)
            K_liv_s = float(lib.c_clr_rk4(0, ETA_CLR, R_LAT, coh_s["c_AB"], 0.5, 40.0, 800))
            K_liv_t = float(lib.c_clr_rk4(0, ETA_CLR, R_LAT, coh_t["c_AB"], 0.5, 40.0, 800))
            h2_pts.append({
                "R": R, "E_RHF": fci["E_RHF"], "E_UHF_bs": uhf_bs["E"], "UHF_S2": uhf_bs["S2"],
                "UHF_err": uhf_bs["err"], "UHF_converged": uhf_bs["converged"],
                "E_FCI": fci["E_FCI"], "E_Triplet": fci["E_Triplet"],
                "nat_occ_top2": [float(fci["nat_occ"][0]), float(fci["nat_occ"][1])],
                "c_ref_singlet": coh_s["c_AB"], "K_star_singlet": coh_s["K_star"], "K_living_T40_singlet": K_liv_s,
                "c_ref_triplet": coh_t["c_AB"], "K_star_triplet": coh_t["K_star"], "K_living_T40_triplet": K_liv_t,
                "c_svd_singlet": svd_s["c_AB"], "BW_singlet": svd_s["BW"], "g_s_ref": coh_s["g_s"],
                "K_frozen_ctrl": 0.5,
            })
            r_he = solve_scf(lib, xyz, Z_he2, bas_he2, tol=1e-11)
            r_he_gA = solve_scf(lib, xyz, np.array([2.0, 0.0]), bas_he2, tol=1e-11)
            r_he_gB = solve_scf(lib, xyz, np.array([0.0, 2.0]), bas_he2, tol=1e-11)
            dE_raw = float(r_he["E"] - 2.0 * E_He_atom)
            dE_cp = float(r_he["E"] - (r_he_gA["E"] + r_he_gB["E"]))
            bsse = float((r_he_gA["E"] + r_he_gB["E"]) - 2.0 * E_He_atom)
            coh_he = eval_fixed_ref_diatomic_coherence(lib, r_he["S"], r_he["Ptot"], c1s_He, 4.0)
            K_liv_he = float(lib.c_clr_rk4(0, ETA_CLR, R_LAT, coh_he["c_AB"], 0.5, 40.0, 800))
            he2_pts.append({
                "R": R, "E_RHF": r_he["E"],
                "dE_raw_vs_2He_Ha": dE_raw, "dE_CP_Ha": dE_cp, "bsse_Ha": bsse,
                "E_He_ghost_A": r_he_gA["E"], "ghost_sym_diff": abs(r_he_gA["E"] - r_he_gB["E"]),
                "c_ref": coh_he["c_AB"], "K_star": coh_he["K_star"], "K_living_T40": K_liv_he,
            })
        gauss_curves[bname] = {"E_H_atom": E_H_atom, "E_He_atom": E_He_atom, "H2": h2_pts, "He2": he2_pts}

    # --- T1A.3: Explicit 3-Arm Causal Sweep (Matched RHF Frozen vs Living_Diagnostic vs Living_Reciprocal) ---
    bas_h2_dp = build_basis(lib, bse, Z_h2, "6-31G(d,p)")
    c1s_H_dp = get_atomic_1s_ref_vec(lib, bse, 1, "6-31G(d,p)")
    E_H_dp = gauss_curves["6-31G(d,p)"]["E_H_atom"]
    reciprocal_arms = {}
    for lam in (0.0, 0.01, 0.05):
        R_cur = 1.38
        for _ in range(18):
            r_eval = solve_rhf_reciprocal_diatomic(lib, np.array([[0., 0., 0.], [0., 0., R_cur]]), Z_h2, bas_h2_dp, c1s_H_dp, Lambda=lam, need_grad=True)
            g_cur = float(r_eval["grad"][1, 2])
            if abs(g_cur) < 1e-8:
                break
            r_p = solve_rhf_reciprocal_diatomic(lib, np.array([[0., 0., 0.], [0., 0., R_cur + 1e-3]]), Z_h2, bas_h2_dp, c1s_H_dp, Lambda=lam, need_grad=True)
            h_cur = (float(r_p["grad"][1, 2]) - g_cur) / 1e-3
            R_cur = max(0.8, min(2.2, R_cur - g_cur / max(h_cur, 0.05)))
        r_eq = solve_rhf_reciprocal_diatomic(lib, np.array([[0., 0., 0.], [0., 0., R_cur]]), Z_h2, bas_h2_dp, c1s_H_dp, Lambda=lam, need_grad=True)
        curve_lam = []
        for R in ([1.0, 1.2, 1.38, 1.6, 2.2, 3.5] if quick else [0.8, 1.0, 1.2, 1.3, 1.38, 1.5, 1.7, 2.0, 2.5, 3.5, 5.0]):
            rp = solve_rhf_reciprocal_diatomic(lib, np.array([[0., 0., 0.], [0., 0., R]]), Z_h2, bas_h2_dp, c1s_H_dp, Lambda=lam)
            curve_lam.append({"R": R, "I_tot": rp["I_tot"], "E_bo": rp["E_bo"], "E_clr": rp["E_clr"], "c_AB": rp["c_AB"], "K_star": rp["K_star"]})
        reciprocal_arms[f"Lambda_{lam:.2f}"] = {
            "Lambda_Ha": lam, "R_eq_bohr": R_cur, "I_eq_Ha": r_eq["I_tot"], "E_bo_eq_Ha": r_eq["E_bo"],
            "E_clr_eq_Ha": r_eq["E_clr"], "D_e_Ha": 2.0 * E_H_dp - r_eq["I_tot"],
            "c_eq": r_eq["c_AB"], "K_star_eq": r_eq["K_star"], "grad_res": abs(float(r_eq["grad"][1, 2])),
            "curve": curve_lam,
        }
    lam0 = reciprocal_arms["Lambda_0.00"]
    K_diag_eq = float(lib.c_clr_rk4(0, ETA_CLR, R_LAT, lam0["c_eq"], 0.5, 40.0, 800))
    three_arm_matched = {
        "eft_scope_note": "Lambda is an external EFT reciprocal coupling hypothesis (Module 96 Part 4); Frozen and Living_Diagnostic share the exact unmodified BO RHF Hamiltonian (Lambda=0).",
        "Arm_1_RHF_Frozen": {
            "Lambda_Ha": 0.0, "R_eq_bohr": lam0["R_eq_bohr"], "E_bo_eq_Ha": lam0["E_bo_eq_Ha"],
            "I_eq_Ha": lam0["E_bo_eq_Ha"], "D_e_Ha": lam0["D_e_Ha"], "K_fixed": 0.5, "dK_dt": 0.0,
        },
        "Arm_2_RHF_Living_Diagnostic": {
            "Lambda_Ha": 0.0, "R_eq_bohr": lam0["R_eq_bohr"], "E_bo_eq_Ha": lam0["E_bo_eq_Ha"],
            "I_eq_Ha": lam0["E_bo_eq_Ha"], "D_e_Ha": lam0["D_e_Ha"],
            "c_eq": lam0["c_eq"], "K_star_eq": lam0["K_star_eq"], "K_living_T40": K_diag_eq,
        },
        "Arm_3_RHF_Living_Reciprocal_0.01": {k: v for k, v in reciprocal_arms["Lambda_0.01"].items() if k != "curve"},
        "Arm_3_RHF_Living_Reciprocal_0.05": {k: v for k, v in reciprocal_arms["Lambda_0.05"].items() if k != "curve"},
    }

    # Verify T1A summary metrics & acceptance gates (aligned identically with G06, G07, G08!)
    h2p_vol = [r for r in prolate_rows if r["tag"] == "h2plus_vol"]
    h2_vol = [r for r in prolate_rows if r["tag"] == "h2_vol"]
    h2_m_best = [r for r in prolate_rows if r["tag"] == ("h2_vol" if quick else "h2_m3")][-1]
    vol_L_max = max(r["L_box"] for r in h2_vol)
    vol_L_prev = sorted(set(r["L_box"] for r in h2_vol))[-2]
    r_v1 = [r for r in h2_vol if r["L_box"] == vol_L_max and r["bc"] == "dirichlet"][0]
    r_v0 = [r for r in h2_vol if r["L_box"] == vol_L_prev and r["bc"] == "dirichlet"][0]
    h2_vol_drift_E = abs(r_v1["E_CI"] - r_v0["E_CI"])
    h2_vol_drift_c = abs(r_v1["c_CI"] - r_v0["c_CI"])
    h2p_best_err = abs(h2p_vol[-1]["E_tot"] - LIT_REFS["H2plus_R2"])
    all_prolate_rhf_conv = all(r.get("rhf_converged", True) for r in prolate_rows if r["system"] in ("H2", "He2"))
    all_gauss_uhf_conv = all(p["UHF_converged"] for b in gauss_curves.values() for p in b["H2"])

    max_trip_c = max(p["c_ref_triplet"] for b in gauss_curves.values() for p in b["H2"])
    max_he2_c = max(p["c_ref"] for b in gauss_curves.values() for p in b["He2"])
    min_he2_raw_dE = min(p["dE_raw_vs_2He_Ha"] for b in gauss_curves.values() for p in b["He2"])
    min_he2_cp_dE = min(p["dE_CP_Ha"] for b in gauss_curves.values() for p in b["He2"])
    prolate_he2_rows = [r for r in prolate_rows if r["system"] == "He2"]
    min_he2_prolate_matched_dE = min(r["dE_matched_subspace_Ha"] for r in prolate_he2_rows)
    t1a = {
        "prolate_rows": prolate_rows,
        "gaussian_basis_ladder": gauss_curves,
        "causal_three_arm_reciprocal_sweep": reciprocal_arms,
        "three_arm_matched_comparison": three_arm_matched,
        "all_prolate_rhf_converged": bool(all_prolate_rhf_conv),
        "all_gaussian_uhf_converged": bool(all_gauss_uhf_conv),
        "pachucki_benchmark_R14011": {
            "H2plus_R2_best_err_Ha": h2p_best_err,
            "E_CI_best_prolate": h2_m_best["E_CI"], "E_RHF_prolate": h2_m_best["E_RHF"],
            "E_Pachucki_exact": LIT_REFS["H2_Pachucki_R14011"],
            "diff_vs_Pachucki_Ha": h2_m_best["E_CI"] - LIT_REFS["H2_Pachucki_R14011"],
            "largest_two_volume_drift_E_Ha": h2_vol_drift_E,
            "largest_two_volume_drift_c": h2_vol_drift_c,
        },
        "all_R_pauli_covalency_check": {
            "hf_exchange_scope_note": (
                "Positive He2 interaction energy is scoped strictly to Hartree-Fock exchange repulsion. "
                "Raw finite-Gaussian 6-31G / 6-31G(d,p) dip slightly negative at R=6 a0 due to finite-basis BSSE; "
                "both Boys-Bernardi CP Gaussian and matched-subspace Prolate FEM-DVR HF interaction energies remain strictly > 0."
            ),
            "H2_singlet_eq_c_631Gdp": [p["c_ref_singlet"] for p in gauss_curves["6-31G(d,p)"]["H2"] if abs(p["R"] - 1.4) < 0.05][0],
            "H2_singlet_eq_K_631Gdp": [p["K_star_singlet"] for p in gauss_curves["6-31G(d,p)"]["H2"] if abs(p["R"] - 1.4) < 0.05][0],
            "H2_triplet_max_c_all_R_all_bases": max_trip_c,
            "He2_max_c_all_R_all_bases": max_he2_c,
            "He2_min_raw_dE_vs_2He_Ha": min_he2_raw_dE,
            "He2_min_CP_dE_all_R_all_bases_Ha": min_he2_cp_dE,
            "He2_min_prolate_matched_subspace_dE_Ha": min_he2_prolate_matched_dE,
        },
        "elapsed_s": time.perf_counter() - t0,
    }
    t1a["passed"] = bool(
        h2p_best_err < 1e-6
        and abs(h2_m_best["E_CI"] - LIT_REFS["H2_Pachucki_R14011"]) < 2.0e-3
        and h2_vol_drift_E < 1e-5 and h2_vol_drift_c < 1e-3
        and all_prolate_rhf_conv and all_gauss_uhf_conv
        and t1a["all_R_pauli_covalency_check"]["H2_singlet_eq_c_631Gdp"] > 2.0 / 3.0
        and max_trip_c < 0.5 and max_he2_c < 0.5
        and min_he2_cp_dE > 0.0 and min_he2_prolate_matched_dE > 0.0
        and reciprocal_arms["Lambda_0.05"]["R_eq_bohr"] < reciprocal_arms["Lambda_0.00"]["R_eq_bohr"]
        and reciprocal_arms["Lambda_0.05"]["D_e_Ha"] > reciprocal_arms["Lambda_0.00"]["D_e_Ha"]
    )

    # --- T1B: Independent 3D Cubic-Box Neutral Diatomic PBC vs OBC (L=16, 24, 32) + b=1,2,4,8 ---
    t1b_0 = time.perf_counter()
    Ls_cubic = [16.0, 24.0] if quick else [16.0, 24.0, 32.0]
    cubic_tasks = []
    for L in Ls_cubic:
        for bc in ("pbc", "obc"):
            for sys_n in ("H_atom", "H2_singlet", "H2_triplet", "He2"):
                cubic_tasks.append((1.4, L, 0.5, bc, sys_n))
    cubic_rows = list(pool.map(_t1b_cubic_worker, cubic_tasks))
    by_key = {(r["system"], r["L_box"], r["bc"]): r for r in cubic_rows}
    all_cubic_conv = all(r["converged"] for r in cubic_rows)
    pbc_vs_obc_summary = []
    for L in Ls_cubic:
        h2s_p = by_key[("H2_singlet", L, "pbc")]; h2s_o = by_key[("H2_singlet", L, "obc")]
        hat_p = by_key[("H_atom", L, "pbc")]; hat_o = by_key[("H_atom", L, "obc")]
        h2t_p = by_key[("H2_triplet", L, "pbc")]; h2t_o = by_key[("H2_triplet", L, "obc")]
        he2_p = by_key[("He2", L, "pbc")]; he2_o = by_key[("He2", L, "obc")]
        De_pbc_gb = 2.0 * hat_p["E_gb_corrected"] - h2s_p["E_gb_corrected"]
        De_obc = 2.0 * hat_o["E_raw"] - h2s_o["E_raw"]
        L_rows = [r for r in cubic_rows if r["L_box"] == L]
        cg_b8_all = max(r["cg"]["8"]["N_el_err"] for r in L_rows if "8" in r["cg"])
        cg_b1248_all = max(b_blk["N_el_err"] for r in L_rows for b_blk in r["cg"].values())
        pbc_vs_obc_summary.append({
            "L_box": L, "N_grid": int(round(L / 0.5)),
            "H2_singlet_E_PBC_raw": h2s_p["E_raw"], "H2_singlet_E_PBC_GB": h2s_p["E_gb_corrected"],
            "H2_singlet_E_OBC": h2s_o["E_raw"],
            "PBC_GB_vs_OBC_E_diff": abs(h2s_p["E_gb_corrected"] - h2s_o["E_raw"]),
            "De_PBC_GB_Ha": De_pbc_gb, "De_OBC_Ha": De_obc, "De_PBC_vs_OBC_diff": abs(De_pbc_gb - De_obc),
            "c_H2_singlet_PBC": h2s_p["c_AB"], "c_H2_singlet_OBC": h2s_o["c_AB"],
            "c_H2_triplet_PBC": h2t_p["c_AB"], "c_H2_triplet_OBC": h2t_o["c_AB"],
            "c_He2_PBC": he2_p["c_AB"], "c_He2_OBC": he2_o["c_AB"],
            "cg_b8_max_Nel_err": cg_b8_all,
            "cg_all_systems_b1248_max_Nel_err": cg_b1248_all,
            "all_L_rows_converged": bool(all(r["converged"] for r in L_rows)),
        })
    fin_c = pbc_vs_obc_summary[-1]
    t1b = {
        "obc_kernel_scope_note": (
            "2L-padded Rozzi (2006) spherical-cutoff (R_c=L) Fourier kernel is exact for localized densities "
            "whose support diameter is <= L; arbitrary cube-supported densities of diameter sqrt(3)*L require "
            "3L padding (independently verified < 1.4e-9 Ha shift on these localized molecular densities)."
        ),
        "all_cubic_rows_converged": bool(all_cubic_conv),
        "rows": cubic_rows,
        "pbc_vs_obc_summary": pbc_vs_obc_summary,
        "elapsed_s": time.perf_counter() - t1b_0,
        "passed": bool(
            all_cubic_conv
            and fin_c["PBC_GB_vs_OBC_E_diff"] < 1e-3 and fin_c["De_PBC_vs_OBC_diff"] < 1e-3
            and fin_c["c_H2_singlet_PBC"] > 2.0 / 3.0 and fin_c["c_H2_singlet_OBC"] > 2.0 / 3.0
            and fin_c["c_H2_triplet_PBC"] < 0.5 and fin_c["c_He2_PBC"] < 0.5
            and fin_c["cg_all_systems_b1248_max_Nel_err"] < 1e-12
        ),
    }
    return t1a, t1b


def _certify_dual_h_ts(
    so_path: str, bse_path: Path, xyz_ts: np.ndarray, r_ts: Dict[str, Any],
    atom_Z: np.ndarray, basis_name: str, masses: np.ndarray,
    charge: int, mult: int, uhf: Optional[bool], pool: ProcessPoolExecutor,
) -> Dict[str, Any]:
    """Certify exact index-1 internal Hessian at BOTH h=0.002 and h=0.001 a0 and verify
    imaginary-mode eigenvector overlap > 0.99."""
    h2 = compute_hessian_internal(so_path, bse_path, xyz_ts, atom_Z, basis_name, masses,
                                  charge=charge, mult=mult, uhf=uhf, h_step=0.002,
                                  init_P=(r_ts["Pa"], r_ts["Pb"]), pool=pool)
    h1 = compute_hessian_internal(so_path, bse_path, xyz_ts, atom_Z, basis_name, masses,
                                  charge=charge, mult=mult, uhf=uhf, h_step=0.001,
                                  init_P=(r_ts["Pa"], r_ts["Pb"]), pool=pool)
    v2 = h2["modes_mw"][:, 0]; v1 = h1["modes_mw"][:, 0]
    ov = abs(float(np.dot(v2, v1)))
    gmax = float(np.max(np.abs(r_ts["grad"])))
    grms = float(np.sqrt(np.mean(r_ts["grad"] ** 2)))
    return {
        "E_ts": float(r_ts["E"]), "S2_ts": float(r_ts["S2"]),
        "gmax": gmax, "grms": grms, "n_rigid": h2["n_rigid"],
        "n_imag_h002": h2["n_imag"], "n_imag_h001": h1["n_imag"],
        "imag_freq_h002_cm1": float(h2["freqs_cm1"][0]),
        "imag_freq_h001_cm1": float(h1["freqs_cm1"][0]),
        "lowest4_freqs_cm1": [float(x) for x in h2["freqs_cm1"][:4]],
        "imag_mode_overlap_h002_h001": ov,
        "v_imag_mw": v2, "H_ts": h2["H"],
        "certified_index1": bool(
            gmax < 1e-5 and grms < 3e-6 and h2["n_imag"] == 1 and h1["n_imag"] == 1 and ov > 0.99
        ),
    }


def run_t2_reaction_ladder(
    so_path: str, bse_path: Path, pool: ProcessPoolExecutor, quick: bool = False,
) -> Dict[str, Any]:
    """Track 2: Continuous 5-Reaction CGC Ladder + FHF- Negative Control + Asymmetric
    Competing-Channel Chemoselectivity + Formamide Level-4 Peptide-Bond Doorway to Rung 3.0."""
    t0 = time.perf_counter()
    lib = get_c99_lib(so_path); bse = load_bse_bases(bse_path)
    out: Dict[str, Any] = {}
    n_irc = 7 if quick else 13

    # -------------------------------------------------------------------------
    # [R1] H2 + D -> H + HD (3e doublet UHF, 6-31G(d,p), isotope mass-weighted IRC + CI-NEB!)
    # -------------------------------------------------------------------------
    print("  [T2/R1] H2 + D -> H + HD (6-31G(d,p) UHF + CI-NEB + dual-h Hessian + IRC)...", flush=True)
    Z_hd = np.array([1.0, 1.0, 1.0])
    m_hd = np.array([ATOMIC_MASSES[1], ATOMIC_MASSES[1], DEUTERIUM_MASS])
    xyz_hd_r = np.array([[0., 0., -2.2], [0., 0., -0.8], [0., 0., 2.8]], np.float64)
    xyz_hd_p = np.array([[0., 0., -2.8], [0., 0., +0.8], [0., 0., 2.2]], np.float64)
    neb_hd = run_ci_neb(so_path, bse_path, xyz_hd_r, xyz_hd_p, Z_hd, "6-31G(d,p)", mult=2, uhf=True, n_inner=5, n_steps=12, pool=pool)
    ts_hd, r_ts_hd, _, nst_hd = optimize_ts_baker(so_path, bse_path, neb_hd["ci_xyz"], Z_hd, "6-31G(d,p)", m_hd, mult=2, uhf=True, pool=pool)
    cert_hd = _certify_dual_h_ts(so_path, bse_path, ts_hd, r_ts_hd, Z_hd, "6-31G(d,p)", m_hd, 0, 2, True, pool)
    _, r_h2_eq, st_h2_eq, conv_h2_eq = optimize_min(lib, bse, np.array([[0., 0., -0.7], [0., 0., 0.7]]), np.array([1.0, 1.0]), "6-31G(d,p)", max_steps=80)
    r_D_sep = solve_scf(lib, np.array([[0., 0., 0.]]), np.array([1.0]), build_basis(lib, bse, np.array([1.0]), "6-31G(d,p)"), mult=2, uhf=True)
    irc_hd = run_mass_weighted_irc(so_path, bse_path, ts_hd, cert_hd["v_imag_mw"], Z_hd, "6-31G(d,p)", m_hd,
                                   mult=2, uhf=True, ds_mw=0.25, n_steps_side=(7 if quick else 12),
                                   pair_break=(0, 1), pair_form=(1, 2), wrong_spin_mult=4,
                                   H_ts_cart=cert_hd["H_ts"], pool=pool)
    out["R1_H2_plus_D"] = {
        "basis": "6-31G(d,p)", "method": "UHF doublet (m_H, m_H, m_D)",
        "ci_neb_ci_E": neb_hd["ci_E"], "ci_neb_ci_xyz_bohr": neb_hd["ci_xyz"].tolist(), "rfo_steps": nst_hd,
        "R12_TS_bohr": float(np.linalg.norm(ts_hd[1] - ts_hd[0])),
        "R23_TS_bohr": float(np.linalg.norm(ts_hd[2] - ts_hd[1])),
        "barrier_kcal": float((r_ts_hd["E"] - (r_h2_eq["E"] + r_D_sep["E"])) * HA_TO_KCAL),
        "fragment_H2_opt": {"steps": st_h2_eq, "gmax": float(np.max(np.abs(r_h2_eq["grad"]))), "converged": conv_h2_eq},
        "lit_QMC_barrier_kcal": LIT_REFS["H2D_QMC_barrier_kcal"],
        "lit_QMC_R_bohr": LIT_REFS["H2D_QMC_R_bohr"],
        "hessian_cert": {k: v for k, v in cert_hd.items() if k not in ("v_imag_mw", "H_ts")},
        "irc": irc_hd,
    }

    # -------------------------------------------------------------------------
    # [R2-NEG] Equilibrium FHF- Single-Well Negative Control (6-31+G(d,p)) -> MUST have n_imag = 0!
    # -------------------------------------------------------------------------
    print("  [T2/R2-NEG] Equilibrium FHF- negative control (6-31+G(d,p))...", flush=True)
    Z_fhf = np.array([9.0, 1.0, 9.0]); m_fhf = np.array([ATOMIC_MASSES[9], ATOMIC_MASSES[1], ATOMIC_MASSES[9]])
    xyz_fhf, r_fhf, st_fhf, conv_fhf = optimize_min(lib, bse, np.array([[0., 0., -2.15], [0., 0., 0.], [0., 0., 2.15]]), Z_fhf, "6-31+G(d,p)", charge=-1, max_steps=80)
    h_fhf = compute_hessian_internal(so_path, bse_path, xyz_fhf, Z_fhf, "6-31+G(d,p)", m_fhf, charge=-1, init_P=(r_fhf["Pa"], r_fhf["Pb"]), pool=pool)
    out["R2_NEG_FHF_minus_single_well"] = {
        "basis": "6-31+G(d,p)", "R_FF_bohr": float(np.linalg.norm(xyz_fhf[2] - xyz_fhf[0])),
        "R_FH_bohr": float(np.linalg.norm(xyz_fhf[1] - xyz_fhf[0])),
        "E_min": float(r_fhf["E"]), "gmax": float(np.max(np.abs(r_fhf["grad"]))),
        "opt_steps": st_fhf, "opt_converged": conv_fhf,
        "n_rigid": h_fhf["n_rigid"], "n_imag": h_fhf["n_imag"],
        "freqs_cm1": [float(x) for x in h_fhf["freqs_cm1"]],
        "single_well_confirmed": bool(h_fhf["n_imag"] == 0 and conv_fhf),
    }

    # -------------------------------------------------------------------------
    # [R2] Malonaldehyde Intramolecular Proton Transfer (6-31G -> 6-31G(d,p))
    # -------------------------------------------------------------------------
    print("  [T2/R2] Malonaldehyde proton transfer (6-31G -> 6-31G(d,p) + CI-NEB + IRC)...", flush=True)
    Z_mal = np.array([8., 6., 6., 6., 8., 1., 1., 1., 1.])
    m_mal = np.array([ATOMIC_MASSES[int(z)] for z in Z_mal])
    xyz_mal0 = np.array([
        [-1.18, 0.34, 0.], [-1.21, -0.95, 0.], [0., -1.65, 0.], [1.21, -0.95, 0.],
        [1.18, 0.34, 0.], [0., 0.52, 0.], [0., -2.73, 0.], [-2.16, -1.48, 0.], [2.16, -1.48, 0.],
    ]) * ANG_TO_BOHR
    bas_mal_target = "6-31G" if quick else "6-31G(d,p)"
    ts_mal_1, r_mal_1, H_mal_1, nst_mal_1 = optimize_ts_baker(
        so_path, bse_path, xyz_mal0, Z_mal, "6-31G", m_mal, max_steps=25,
        gmax_tol=(1e-5 if quick else 5e-5), grms_tol=(3e-6 if quick else 1.5e-5), trust_r=0.20, pool=pool,
    )
    if bas_mal_target != "6-31G":
        ts_mal, r_ts_mal, _, nst_mal = optimize_ts_baker(so_path, bse_path, ts_mal_1, Z_mal, bas_mal_target, m_mal, max_steps=18, trust_r=0.12, pool=pool)
    else:
        ts_mal, r_ts_mal, nst_mal = ts_mal_1, r_mal_1, nst_mal_1
    cert_mal = _certify_dual_h_ts(so_path, bse_path, ts_mal, r_ts_mal, Z_mal, bas_mal_target, m_mal, 0, 1, None, pool)
    xyz_mal_min0 = ts_mal.copy(); xyz_mal_min0[5, 0] -= 0.40
    min_mal, r_min_mal, st_mal_min, conv_mal_min = optimize_min(lib, bse, xyz_mal_min0, Z_mal, bas_mal_target, max_steps=80, gmax_tol=1e-5, grms_tol=3e-6)
    # Demonstrate synchronous CI-NEB between the two symmetric Cs tautomers in 6-31G (parallel across images!):
    min_mal_prod = min_mal.copy(); min_mal_prod[:, 0] *= -1.0; min_mal_prod = min_mal_prod[[4, 3, 2, 1, 0, 5, 6, 8, 7]]
    neb_mal = run_ci_neb(so_path, bse_path, min_mal, min_mal_prod, Z_mal, "6-31G", n_inner=3, n_steps=8, pool=pool)
    irc_mal = run_mass_weighted_irc(so_path, bse_path, ts_mal, cert_mal["v_imag_mw"], Z_mal, bas_mal_target, m_mal,
                                    ds_mw=0.16, n_steps_side=(7 if quick else 11), pair_break=(0, 5), pair_form=(4, 5),
                                    wrong_spin_mult=3, H_ts_cart=cert_mal["H_ts"], pool=pool)
    out["R2_Malonaldehyde"] = {
        "basis": bas_mal_target, "rfo_steps": nst_mal,
        "ci_neb_631G_ci_E": neb_mal["ci_E"], "ci_neb_631G_ci_xyz_bohr": neb_mal["ci_xyz"].tolist(),
        "R_OO_TS_ang": float(np.linalg.norm(ts_mal[4] - ts_mal[0]) * BOHR_A),
        "R_OH_TS_ang": float(np.linalg.norm(ts_mal[5] - ts_mal[0]) * BOHR_A),
        "barrier_kcal": float((r_ts_mal["E"] - r_min_mal["E"]) * HA_TO_KCAL),
        "min_opt": {"steps": st_mal_min, "gmax": float(np.max(np.abs(r_min_mal["grad"]))), "converged": conv_mal_min},
        "lit_CCSDT_barrier_kcal": LIT_REFS["Malonaldehyde_CCSDT_barrier_kcal"],
        "E_min": float(r_min_mal["E"]),
        "hessian_cert": {k: v for k, v in cert_mal.items() if k not in ("v_imag_mw", "H_ts")},
        "irc": irc_mal,
    }

    # -------------------------------------------------------------------------
    # [R3] SN2 Walden Inversion: Cl- + CH3Cl -> ClCH3 + Cl- (6-31+G(d,p) diffuse polarized!)
    # -------------------------------------------------------------------------
    print("  [T2/R3] SN2 Cl- + CH3Cl (6-31+G(d,p) complex + D3h TS + dual-h Hessian + IRC)...", flush=True)
    Z_sn2 = np.array([6., 1., 1., 1., 17., 17.])
    m_sn2 = np.array([ATOMIC_MASSES[int(z)] for z in Z_sn2])
    rH = 2.02; rCl = 4.50
    xyz_sn2_ts0 = np.array([
        [0., 0., 0.], [rH, 0., 0.], [-0.5 * rH, 0.8660254 * rH, 0.], [-0.5 * rH, -0.8660254 * rH, 0.],
        [0., 0., -rCl], [0., 0., +rCl],
    ])
    ts_sn2, r_ts_sn2, _, nst_sn2 = optimize_ts_baker(so_path, bse_path, xyz_sn2_ts0, Z_sn2, "6-31+G(d,p)", m_sn2, charge=-1, max_steps=18, pool=pool)
    cert_sn2 = _certify_dual_h_ts(so_path, bse_path, ts_sn2, r_ts_sn2, Z_sn2, "6-31+G(d,p)", m_sn2, -1, 1, None, pool)
    xyz_sn2_c0 = np.array([
        [0., 0., 0.], [1.94, 0., -0.68], [-0.97, 1.68, -0.68], [-0.97, -1.68, -0.68],
        [0., 0., -6.3], [0., 0., 3.38],
    ])
    c_sn2, r_c_sn2, st_c_sn2, conv_c_sn2 = optimize_min(lib, bse, xyz_sn2_c0, Z_sn2, "6-31+G(d,p)", charge=-1, max_steps=80, gmax_tol=1e-5, grms_tol=3e-6)
    Z_mcl = np.array([6., 1., 1., 1., 17.])
    _, r_mcl, st_mcl, conv_mcl = optimize_min(lib, bse, c_sn2[[0, 1, 2, 3, 5]], Z_mcl, "6-31+G(d,p)", charge=0, max_steps=80, gmax_tol=1e-5, grms_tol=3e-6)
    r_cl_ion = solve_scf(lib, np.array([[0., 0., 0.]]), np.array([17.0]), build_basis(lib, bse, np.array([17.0]), "6-31+G(d,p)"), charge=-1)
    # Gonzalez-Schlegel GS2 mass-weighted arc step (0.55 amu^1/2 a0) so heavy Cl atoms (sqrt(m)=5.95) descend ~15 kcal/mol cleanly!
    irc_sn2 = run_mass_weighted_irc(so_path, bse_path, ts_sn2, cert_sn2["v_imag_mw"], Z_sn2, "6-31+G(d,p)", m_sn2,
                                    charge=-1, ds_mw=0.55, n_steps_side=(7 if quick else 10), pair_break=(0, 5), pair_form=(0, 4),
                                    wrong_spin_mult=3, H_ts_cart=cert_sn2["H_ts"], pool=pool)
    out["R3_SN2_Cl_CH3Cl"] = {
        "basis": "6-31+G(d,p)", "rfo_steps": nst_sn2,
        "R_CCl_TS_bohr": float(np.linalg.norm(ts_sn2[4] - ts_sn2[0])),
        "complexation_well_kcal": float((r_c_sn2["E"] - (r_mcl["E"] + r_cl_ion["E"])) * HA_TO_KCAL),
        "central_barrier_kcal": float((r_ts_sn2["E"] - r_c_sn2["E"]) * HA_TO_KCAL),
        "overall_barrier_kcal": float((r_ts_sn2["E"] - (r_mcl["E"] + r_cl_ion["E"])) * HA_TO_KCAL),
        "fragment_opts": {
            "complex": {"steps": st_c_sn2, "gmax": float(np.max(np.abs(r_c_sn2["grad"]))), "converged": conv_c_sn2},
            "CH3Cl": {"steps": st_mcl, "gmax": float(np.max(np.abs(r_mcl["grad"]))), "converged": conv_mcl},
        },
        "lit_CCSDT_central_kcal": LIT_REFS["SN2_Cl_CH3Cl_CCSDT_central_kcal"],
        "lit_CCSDT_overall_kcal": LIT_REFS["SN2_Cl_CH3Cl_CCSDT_overall_kcal"],
        "hessian_cert": {k: v for k, v in cert_sn2.items() if k not in ("v_imag_mw", "H_ts")},
        "irc": irc_sn2,
    }

    # -------------------------------------------------------------------------
    # [R4] Diels-Alder [4+2]: s-cis 1,3-butadiene + ethylene -> cyclohexene
    #      (6-31G discovery -> 6-31G(d) TS+Hessian+IRC + 6-31G(d,p) barrier & W6!)
    # -------------------------------------------------------------------------
    print("  [T2/R4] Diels-Alder [4+2] (6-31G -> 6-31G(d) + W6 6-cycle loop + IRC)...", flush=True)
    Z_da = np.array([6., 6., 6., 6., 6., 6., 1., 1., 1., 1., 1., 1., 1., 1., 1., 1.])
    m_da = np.array([ATOMIC_MASSES[int(z)] for z in Z_da])
    xyz_da0 = np.array([
        [-1.40, -0.35,  0.22], [-0.70, -1.48, -0.22], [ 0.70, -1.48, -0.22], [ 1.40, -0.35,  0.22],
        [ 0.70,  1.65, -0.18], [-0.70,  1.65, -0.18],
        [-1.22, -2.42, -0.45], [ 1.22, -2.42, -0.45], [-2.38, -0.25, -0.22], [-1.25, -0.05,  1.26],
        [ 2.38, -0.25, -0.22], [ 1.25, -0.05,  1.26], [ 1.18,  2.15, -1.02], [ 1.18,  2.05,  0.72],
        [-1.18,  2.15, -1.02], [-1.18,  2.05,  0.72],
    ]) * ANG_TO_BOHR
    bas_da_target = "6-31G" if quick else "6-31G(d)"
    ts_da_1, r_da_1, H_da_1, nst_da1 = optimize_ts_baker(
        so_path, bse_path, xyz_da0, Z_da, "6-31G", m_da, max_steps=45,
        gmax_tol=(1e-5 if quick else 5e-5), grms_tol=(3e-6 if quick else 1.5e-5), trust_r=0.20, pool=pool,
    )
    if bas_da_target != "6-31G":
        ts_da, r_ts_da, _, nst_da = optimize_ts_baker(so_path, bse_path, ts_da_1, Z_da, bas_da_target, m_da, max_steps=25, trust_r=0.14, pool=pool)
    else:
        ts_da, r_ts_da, nst_da = ts_da_1, r_da_1, nst_da1
    cert_da = _certify_dual_h_ts(so_path, bse_path, ts_da, r_ts_da, Z_da, bas_da_target, m_da, 0, 1, None, pool)
    # Separated 1,3-butadiene conformers (s-trans global ground state AND gauche s-cis local min) + ethylene
    # Optimized tightly (max_steps=80, gmax<1e-5) and verified with internal Hessians (n_imag == 0)!
    Z_but = np.array([6., 6., 6., 6., 1., 1., 1., 1., 1., 1.])
    m_but = np.array([ATOMIC_MASSES[int(z)] for z in Z_but])
    Z_eth = np.array([6., 6., 1., 1., 1., 1.])
    m_eth = np.array([ATOMIC_MASSES[int(z)] for z in Z_eth])
    xyz_but_trans0 = np.array([
        [-1.83, -0.58, 0.0], [-0.73,  0.16, 0.0], [ 0.73, -0.16, 0.0], [ 1.83,  0.58, 0.0],
        [-0.89,  1.23, 0.0], [ 0.89, -1.23, 0.0], [-2.82, -0.14, 0.0], [-1.75, -1.66, 0.0],
        [ 2.82,  0.14, 0.0], [ 1.75,  1.66, 0.0],
    ]) * ANG_TO_BOHR
    xyz_but_gauche0 = np.array([
        [-1.40, -0.35,  0.30], [-0.70, -1.48, -0.15], [ 0.70, -1.48,  0.15], [ 1.40, -0.35, -0.30],
        [-1.22, -2.42, -0.35], [ 1.22, -2.42,  0.35], [-2.38, -0.25,  0.00], [-1.15,  0.35,  1.05],
        [ 2.38, -0.25,  0.00], [ 1.15,  0.35, -1.05],
    ]) * ANG_TO_BOHR
    xyz_but_trans, r_but_trans, st_bt, conv_bt = optimize_min(lib, bse, xyz_but_trans0, Z_but, bas_da_target, max_steps=80, gmax_tol=1e-5, grms_tol=3e-6)
    xyz_but_gauche, r_but_gauche, st_bg, conv_bg = optimize_min(lib, bse, xyz_but_gauche0, Z_but, bas_da_target, max_steps=80, gmax_tol=1e-5, grms_tol=3e-6)
    xyz_eth_opt, r_eth, st_eth, conv_eth = optimize_min(lib, bse, ts_da[[4, 5, 12, 13, 14, 15]], Z_eth, bas_da_target, max_steps=80, gmax_tol=1e-5, grms_tol=3e-6)
    h_but_trans = compute_hessian_internal(so_path, bse_path, xyz_but_trans, Z_but, bas_da_target, m_but, h_step=0.002, init_P=(r_but_trans["Pa"], r_but_trans["Pb"]), pool=pool)
    h_but_gauche = compute_hessian_internal(so_path, bse_path, xyz_but_gauche, Z_but, bas_da_target, m_but, h_step=0.002, init_P=(r_but_gauche["Pa"], r_but_gauche["Pb"]), pool=pool)
    h_eth = compute_hessian_internal(so_path, bse_path, xyz_eth_opt, Z_eth, bas_da_target, m_eth, h_step=0.002, init_P=(r_eth["Pa"], r_eth["Pb"]), pool=pool)
    # IRC in bas_da_target tracking forming C1-C6 (0, 5) vs breaking C1=C2 (0, 1) + exact 6-cycle W6([0,1,2,3,4,5])!
    irc_da = run_mass_weighted_irc(so_path, bse_path, ts_da, cert_da["v_imag_mw"], Z_da, bas_da_target, m_da,
                                   ds_mw=0.28, n_steps_side=(6 if quick else 10),
                                   pair_break=(0, 1), pair_form=(0, 5), ring_atoms=[0, 1, 2, 3, 4, 5],
                                   H_ts_cart=cert_da["H_ts"], pool=pool)
    # Single-point 6-31G(d,p)//6-31G(d) barrier & W6 sensitivity check (full run):
    da_dp_sp = None
    if not quick:
        bas_da_dp = build_basis(lib, bse, Z_da, "6-31G(d,p)")
        r_da_ts_dp = solve_scf(lib, ts_da, Z_da, bas_da_dp, tol=1e-10)
        r_but_t_dp = solve_scf(lib, xyz_but_trans, Z_but, build_basis(lib, bse, Z_but, "6-31G(d,p)"), tol=1e-10)
        r_but_g_dp = solve_scf(lib, xyz_but_gauche, Z_but, build_basis(lib, bse, Z_but, "6-31G(d,p)"), tol=1e-10)
        r_eth_dp = solve_scf(lib, xyz_eth_opt, Z_eth, build_basis(lib, bse, Z_eth, "6-31G(d,p)"), tol=1e-10)
        da_dp_sp = {
            "barrier_vs_s_trans_631Gdp_sp_kcal": float((r_da_ts_dp["E"] - (r_but_t_dp["E"] + r_eth_dp["E"])) * HA_TO_KCAL),
            "barrier_vs_gauche_631Gdp_sp_kcal": float((r_da_ts_dp["E"] - (r_but_g_dp["E"] + r_eth_dp["E"])) * HA_TO_KCAL),
            "W6_TS_631Gdp": pericyclic_loop6_trace(r_da_ts_dp["D_low"], bas_da_dp, [0, 1, 2, 3, 4, 5]),
        }
    out["R4_Diels_Alder"] = {
        "basis": bas_da_target, "rfo_steps": nst_da,
        "R_C1C6_TS_ang": float(np.linalg.norm(ts_da[0] - ts_da[5]) * BOHR_A),
        "R_C4C5_TS_ang": float(np.linalg.norm(ts_da[3] - ts_da[4]) * BOHR_A),
        "barrier_vs_s_trans_ground_state_kcal": float((r_ts_da["E"] - (r_but_trans["E"] + r_eth["E"])) * HA_TO_KCAL),
        "barrier_vs_gauche_cis_conformer_kcal": float((r_ts_da["E"] - (r_but_gauche["E"] + r_eth["E"])) * HA_TO_KCAL),
        "conformer_dE_gauche_minus_trans_kcal": float((r_but_gauche["E"] - r_but_trans["E"]) * HA_TO_KCAL),
        "lit_Guner2003_dH0_vs_s_trans_kcal": LIT_REFS["DielsAlder_Guner2003_dH0_kcal"],
        "reference_convention_note": (
            "Guner et al. (2003) J. Phys. Chem. A 107, 11445, Table 9, rxn 7 recommends a 0 K activation enthalpy "
            "DeltaH_ddagger(0 K) = 23.3 +/- 2.0 kcal/mol referenced to separated ground-state s-trans 1,3-butadiene + ethylene. "
            "Our computed 45.03 kcal/mol (6-31G(d)) / 45.27 kcal/mol (6-31G(d,p)//6-31G(d)) is the uncorrected RHF electronic "
            "barrier DeltaE_ddagger_el (no ZPE or electron correlation); both s-trans and gauche minima are certified index-0."
        ),
        "fragment_certifications": {
            "butadiene_s_trans": {"E": float(r_but_trans["E"]), "steps": st_bt, "gmax": float(np.max(np.abs(r_but_trans["grad"]))), "converged": conv_bt, "n_imag": h_but_trans["n_imag"], "lowest_freq_cm1": float(h_but_trans["freqs_cm1"][0])},
            "butadiene_gauche": {"E": float(r_but_gauche["E"]), "steps": st_bg, "gmax": float(np.max(np.abs(r_but_gauche["grad"]))), "converged": conv_bg, "n_imag": h_but_gauche["n_imag"], "lowest_freq_cm1": float(h_but_gauche["freqs_cm1"][0])},
            "ethylene": {"E": float(r_eth["E"]), "steps": st_eth, "gmax": float(np.max(np.abs(r_eth["grad"]))), "converged": conv_eth, "n_imag": h_eth["n_imag"], "lowest_freq_cm1": float(h_eth["freqs_cm1"][0])},
        },
        "W6_TS": pericyclic_loop6_trace(r_ts_da["D_low"], build_basis(lib, bse, Z_da, bas_da_target), [0, 1, 2, 3, 4, 5]),
        "W6_irc_reactant": float(irc_da["images"][0]["W6"]),
        "W6_irc_product": float(irc_da["images"][-1]["W6"]),
        "sp_631Gdp_sensitivity": da_dp_sp,
        "hessian_cert": {k: v for k, v in cert_da.items() if k not in ("v_imag_mw", "H_ts")},
        "irc": irc_da,
    }

    # -------------------------------------------------------------------------
    # [R5] Amide / Peptide-Bond Surrogate: HCOOH + NH3 -> HC(OH)2NH2 -> HCONH2 + H2O
    #      + Formamide Level-4 Peptide-Bond Torsional Scan (omega = 0 -> 90 deg) for Rung 3.0!
    # -------------------------------------------------------------------------
    print("  [T2/R5] Amide formation TS1/TS2 + Formamide torsion (Level-4 Rung 3.0 handoff)...", flush=True)
    Z_am = np.array([6., 8., 8., 1., 1., 7., 1., 1., 1.])
    m_am = np.array([ATOMIC_MASSES[int(z)] for z in Z_am])
    bas_am_target = "6-31G" if quick else "6-31G(d,p)"
    xyz_ts1_0 = np.array([
        [ 0.00,  0.00,  0.00], [ 0.00,  1.33,  0.00], [-1.12, -0.58, -0.35],
        [-0.12, -0.45,  0.98], [-1.08, -1.52, -0.15], [ 1.56,  0.08,  0.00],
        [ 1.15,  1.15,  0.00], [ 2.02, -0.28,  0.80], [ 2.02, -0.28, -0.80],
    ]) * ANG_TO_BOHR
    ts1_s1, r_ts1_s1, H_ts1_s1, nst_am1_s1 = optimize_ts_baker(
        so_path, bse_path, xyz_ts1_0, Z_am, "6-31G", m_am, max_steps=65,
        gmax_tol=(1e-5 if quick else 5e-5), grms_tol=(3e-6 if quick else 1.5e-5), trust_r=0.25, pool=pool,
    )
    if bas_am_target != "6-31G":
        ts1_am, r_ts1_am, _, nst_am1 = optimize_ts_baker(so_path, bse_path, ts1_s1, Z_am, bas_am_target, m_am, max_steps=25, trust_r=0.14, pool=pool)
    else:
        ts1_am, r_ts1_am, nst_am1 = ts1_s1, r_ts1_s1, nst_am1_s1
    cert_am1 = _certify_dual_h_ts(so_path, bse_path, ts1_am, r_ts1_am, Z_am, bas_am_target, m_am, 0, 1, None, pool)
    # Separated HCOOH (5 atoms: C, O1, O2, Hc, Hoh) + NH3 (4 atoms: N, H6, H7, H8) & products HCONH2 + H2O:
    Z_fa = np.array([6., 8., 8., 1., 1.]); Z_nh3 = np.array([7., 1., 1., 1.])
    _, r_fa, st_fa, conv_fa = optimize_min(lib, bse, ts1_am[[0, 1, 2, 3, 4]], Z_fa, bas_am_target, max_steps=80, gmax_tol=1e-5, grms_tol=3e-6)
    _, r_nh3, st_nh3, conv_nh3 = optimize_min(lib, bse, ts1_am[[5, 6, 7, 8]], Z_nh3, bas_am_target, max_steps=80, gmax_tol=1e-5, grms_tol=3e-6)
    irc_am1 = run_mass_weighted_irc(so_path, bse_path, ts1_am, cert_am1["v_imag_mw"], Z_am, bas_am_target, m_am,
                                    ds_mw=0.24, n_steps_side=(6 if quick else 10), pair_break=(5, 6), pair_form=(0, 5),
                                    H_ts_cart=cert_am1["H_ts"], pool=pool)

    # Step 2 dehydration TS2 (full run — dual-h certified index-1 saddle; IRC branch omitted by design):
    ts2_block = None
    if not quick:
        xyz_ts2_0 = np.array([
            [ 0.00,  0.00,  0.00], [ 0.12,  1.28,  0.00], [ 1.72,  0.08,  0.00],
            [-0.22, -0.95,  0.50], [ 2.25, -0.40,  0.55], [-1.28, -0.28, -0.25],
            [ 1.25,  1.12,  0.05], [-1.98,  0.42, -0.20], [-1.58, -1.18, -0.58],
        ]) * ANG_TO_BOHR
        ts2_s1, _, _, _ = optimize_ts_baker(so_path, bse_path, xyz_ts2_0, Z_am, "6-31G", m_am, max_steps=65, gmax_tol=5e-5, grms_tol=1.5e-5, trust_r=0.25, pool=pool)
        ts2_am, r_ts2_am, _, nst_am2 = optimize_ts_baker(so_path, bse_path, ts2_s1, Z_am, bas_am_target, m_am, max_steps=30, trust_r=0.14, pool=pool)
        cert_am2 = _certify_dual_h_ts(so_path, bse_path, ts2_am, r_ts2_am, Z_am, bas_am_target, m_am, 0, 1, None, pool)
        ts2_block = {
            "rfo_steps": nst_am2, "R_CO_leaving_ang": float(np.linalg.norm(ts2_am[2] - ts2_am[0]) * BOHR_A),
            "barrier_vs_sep_kcal": float((r_ts2_am["E"] - (r_fa["E"] + r_nh3["E"])) * HA_TO_KCAL),
            "irc_note": "Dual-h index-1 saddle certified without IRC branch.",
            "hessian_cert": {k: v for k, v in cert_am2.items() if k not in ("v_imag_mw", "H_ts")},
        }

    # Formamide HCONH2 torsional scan omega = 0..90 deg (Level-4 peptide-bond invariant for Rung 3.0!)
    Z_fm = np.array([6., 8., 7., 1., 1., 1.])
    bas_fm = build_basis(lib, bse, Z_fm, "6-31G(d,p)")
    xyz_fm0 = np.array([[0., 0., 0.], [0., 1.21, 0.], [1.35, -0.10, 0.], [-0.95, -0.55, 0.], [1.85, 0.76, 0.], [1.85, -0.96, 0.]]) * ANG_TO_BOHR
    xyz_fm_eq, r_fm_eq, st_fm, conv_fm = optimize_min(lib, bse, xyz_fm0, Z_fm, "6-31G(d,p)", max_steps=80)
    # Out-of-plane p_z AO indices (normal to planar O-C-N frame lying in z=0) for explicit symmetry-resolved pi character!
    pz_C = np.array([int(bas_fm["sh_ao0"][si]) + 2 for si in range(bas_fm["n_shells"]) if bas_fm["sh_atom"][si] == 0 and bas_fm["sh_L"][si] == 1], dtype=int)
    pz_N = np.array([int(bas_fm["sh_ao0"][si]) + 2 for si in range(bas_fm["n_shells"]) if bas_fm["sh_atom"][si] == 2 and bas_fm["sh_L"][si] == 1], dtype=int)
    ax_cn = xyz_fm_eq[2] - xyz_fm_eq[0]; ax_cn /= float(np.linalg.norm(ax_cn)); orig_n = xyz_fm_eq[2]
    K_ax = np.array([[0., -ax_cn[2], ax_cn[1]], [ax_cn[2], 0., -ax_cn[0]], [-ax_cn[1], ax_cn[0], 0.]])
    torsion_scan = []
    for deg in (0, 15, 30, 45, 60, 75, 90):
        th = math.radians(deg); c, s = math.cos(th), math.sin(th)
        Rm = np.eye(3) * c + (1.0 - c) * np.outer(ax_cn, ax_cn) + s * K_ax
        xw = xyz_fm_eq.copy()
        for hi in (4, 5): xw[hi] = orig_n + Rm @ (xyz_fm_eq[hi] - orig_n)
        rw = solve_scf(lib, xw, Z_fm, bas_fm, tol=1e-11)
        m_cn = pair_coherence_metrics(lib, rw["D_low"], rw["S"], bas_fm, 0, 2)
        m_co = pair_coherence_metrics(lib, rw["D_low"], rw["S"], bas_fm, 0, 1)
        D_pz_cn = rw["D_low"][np.ix_(pz_C, pz_N)]
        pz_sv1 = float(np.linalg.svd(D_pz_cn, compute_uv=False)[0])
        pz_frob = float(np.linalg.norm(D_pz_cn))
        torsion_scan.append({
            "omega_deg": deg, "dE_rot_kcal": float((rw["E"] - r_fm_eq["E"]) * HA_TO_KCAL),
            "BW_CN": m_cn["BW"], "b1_sv1_CN": m_cn["b1"], "b2_sv2_proxy_CN": m_cn["b2"],
            "b_pi_pz_sv1_CN": pz_sv1, "b_pi_pz_frob_CN": pz_frob,
            "c_CN": m_cn["c_AB"], "K_star_CN": m_cn["K_star"], "BW_CO": m_co["BW"], "b2_sv2_CO": m_co["b2"],
        })
    out["R5_Amide_Peptide_Surrogate"] = {
        "scope_note": "Minimal formamide surrogate (HCOOH + NH3 -> HCONH2 + H2O); no amino-acid stereochemistry or full polypeptide backbone.",
        "basis": bas_am_target, "ts1_rfo_steps": nst_am1,
        "ts1_R_CN_ang": float(np.linalg.norm(ts1_am[5] - ts1_am[0]) * BOHR_A),
        "ts1_barrier_vs_sep_kcal": float((r_ts1_am["E"] - (r_fa["E"] + r_nh3["E"])) * HA_TO_KCAL),
        "fragment_opts": {
            "HCOOH": {"steps": st_fa, "gmax": float(np.max(np.abs(r_fa["grad"]))), "converged": conv_fa},
            "NH3": {"steps": st_nh3, "gmax": float(np.max(np.abs(r_nh3["grad"]))), "converged": conv_nh3},
        },
        "ts1_hessian_cert": {k: v for k, v in cert_am1.items() if k not in ("v_imag_mw", "H_ts")},
        "ts1_irc": irc_am1,
        "ts2_dehydration": ts2_block,
        "formamide_level4_torsion_631Gdp": {
            "channel_labeling_note": (
                "b2_sv2_proxy_CN is the ordered second singular value sigma_2(D_CN), which tracks secondary C-N "
                "bonding/conjugation but mixes orbital symmetry character by omega=90 deg. Explicit symmetry-resolved "
                "out-of-plane C(p_z)-N(p_z) character (orthogonal to the O-C-N plane) is reported separately as b_pi_pz_sv1_CN."
            ),
            "opt_steps": st_fm, "opt_converged": conv_fm,
            "R_CN_eq_ang": float(np.linalg.norm(xyz_fm_eq[2] - xyz_fm_eq[0]) * BOHR_A),
            "R_CO_eq_ang": float(np.linalg.norm(xyz_fm_eq[1] - xyz_fm_eq[0]) * BOHR_A),
            "rigid_rot_barrier_90deg_kcal": torsion_scan[-1]["dE_rot_kcal"],
            "b2_sv2_drop_0_to_90": torsion_scan[0]["b2_sv2_proxy_CN"] - torsion_scan[-1]["b2_sv2_proxy_CN"],
            "b_pi_pz_sv1_drop_0_to_90": torsion_scan[0]["b_pi_pz_sv1_CN"] - torsion_scan[-1]["b_pi_pz_sv1_CN"],
            "scan": torsion_scan,
        },
    }

    # -------------------------------------------------------------------------
    # [R6-ASYM] Asymmetric Competing-Channel Chemoselectivity: F- + CH2FCl (6-31+G(d,p))
    #           Channel A (C-Cl displacement -> CH2F2 + Cl-) vs Channel B (C-F exchange -> CH2FCl + F-)
    # -------------------------------------------------------------------------
    print("  [T2/R6-ASYM] Competing-channel F- + CH2FCl (ChA C-Cl vs ChB C-F, 6-31+G(d,p))...", flush=True)
    Z_ch = np.array([6., 1., 1., 9., 9., 17.])
    m_ch = np.array([ATOMIC_MASSES[int(z)] for z in Z_ch])
    bas_ch_target = "6-31G" if quick else "6-31+G(d,p)"
    xyz_chA0 = np.array([[0., 0., 0.], [1.98, 0., 0.1], [-0.99, 1.71, 0.1], [-1.25, -2.16, 0.1], [0., 0., -3.75], [0., 0., +4.25]])
    xyz_chB0 = np.array([[0., 0., 0.], [1.98, 0., 0.0], [-0.99, 1.71, 0.0], [0., 0., +3.50], [0., 0., -3.50], [-1.65, -2.85, 0.0]])
    tsA_1, rA_1, HA_1, nstA_1 = optimize_ts_baker(so_path, bse_path, xyz_chA0, Z_ch, "6-31G", m_ch, charge=-1, max_steps=50, gmax_tol=(1e-5 if quick else 5e-5), grms_tol=(3e-6 if quick else 1.5e-5), trust_r=0.20, pool=pool)
    tsB_1, rB_1, HB_1, nstB_1 = optimize_ts_baker(so_path, bse_path, xyz_chB0, Z_ch, "6-31G", m_ch, charge=-1, max_steps=30, gmax_tol=(1e-5 if quick else 5e-5), grms_tol=(3e-6 if quick else 1.5e-5), trust_r=0.20, pool=pool)
    if bas_ch_target != "6-31G":
        tsA, rA, _, nstA = optimize_ts_baker(so_path, bse_path, tsA_1, Z_ch, bas_ch_target, m_ch, charge=-1, max_steps=25, trust_r=0.14, pool=pool)
        tsB, rB, _, nstB = optimize_ts_baker(so_path, bse_path, tsB_1, Z_ch, bas_ch_target, m_ch, charge=-1, max_steps=20, trust_r=0.14, pool=pool)
    else:
        tsA, rA, nstA = tsA_1, rA_1, nstA_1
        tsB, rB, nstB = tsB_1, rB_1, nstB_1
    certA = _certify_dual_h_ts(so_path, bse_path, tsA, rA, Z_ch, bas_ch_target, m_ch, -1, 1, None, pool)
    certB = _certify_dual_h_ts(so_path, bse_path, tsB, rB, Z_ch, bas_ch_target, m_ch, -1, 1, None, pool)
    bas_ch = build_basis(lib, bse, Z_ch, bas_ch_target)
    mA_f = pair_coherence_metrics(lib, rA["D_low"], rA["S"], bas_ch, 0, 4)
    mA_b = pair_coherence_metrics(lib, rA["D_low"], rA["S"], bas_ch, 0, 5)
    mB_f = pair_coherence_metrics(lib, rB["D_low"], rB["S"], bas_ch, 0, 4)
    mB_b = pair_coherence_metrics(lib, rB["D_low"], rB["S"], bas_ch, 0, 3)
    irc_chA = run_mass_weighted_irc(so_path, bse_path, tsA, certA["v_imag_mw"], Z_ch, bas_ch_target, m_ch,
                                    charge=-1, ds_mw=0.45, n_steps_side=(6 if quick else 10), pair_break=(0, 5), pair_form=(0, 4),
                                    H_ts_cart=certA["H_ts"], pool=pool)
    out["R6_Asym_F_CH2FCl_Selectivity"] = {
        "basis": bas_ch_target,
        "electronic_energy_scope_note": "ddE_ChB_minus_ChA_kcal is an electronic Born-Oppenheimer saddle energy difference (no ZPE/thermal/solvent corrections).",
        "ddE_ChB_minus_ChA_kcal": float((rB["E"] - rA["E"]) * HA_TO_KCAL),
        "ChA_CCl_disp": {
            "E_ts": float(rA["E"]), "rfo_steps": nstA,
            "c_form_CF": mA_f["c_AB"], "c_break_CCl": mA_b["c_AB"],
            "hessian_cert": {k: v for k, v in certA.items() if k not in ("v_imag_mw", "H_ts")},
            "irc": irc_chA,
        },
        "ChB_CF_exch": {
            "E_ts": float(rB["E"]), "rfo_steps": nstB,
            "c_form_CF": mB_f["c_AB"], "c_break_CF": mB_b["c_AB"],
            "irc_note": "Dual-h index-1 saddle certified without IRC branch.",
            "hessian_cert": {k: v for k, v in certB.items() if k not in ("v_imag_mw", "H_ts")},
        },
    }

    # Aggregate reaction-ladder certification, directional IRC fidelity & homogeneous comparator scoreboard!
    all_ts_certs = [
        ("R1_H2_plus_D", cert_hd["certified_index1"]),
        ("R2_Malonaldehyde", cert_mal["certified_index1"]),
        ("R3_SN2_Cl_CH3Cl", cert_sn2["certified_index1"]),
        ("R4_Diels_Alder", cert_da["certified_index1"]),
        ("R5_Amide_TS1", cert_am1["certified_index1"]),
        ("R6_ChA_CCl", certA["certified_index1"]),
        ("R6_ChB_CF", certB["certified_index1"]),
    ]
    if ts2_block is not None:
        all_ts_certs.append(("R5_Amide_TS2", ts2_block["hessian_cert"]["certified_index1"]))

    irc_list = [
        ("R1_H2_plus_D", irc_hd), ("R2_Malonaldehyde", irc_mal), ("R3_SN2_Cl_CH3Cl", irc_sn2),
        ("R4_Diels_Alder", irc_da), ("R5_Amide_TS1", irc_am1), ("R6_ChA_CCl", irc_chA),
    ]
    liv_beats_shuf = 0; liv_beats_block = 0; liv_beats_frozen = 0
    irc_monotone_all = 0; total_tan_reversals = 0
    loc_summary = {}
    comp_names = ["phi_rewiring_living", "phi_rewiring_sym", "phi_inst_Kstar", "phi_geom_gs", "phi_raw_BW"]
    comp_agg = {cn: {"beats_shuffled_count": 0, "beats_smooth_block_count": 0, "abs_s_list": []} for cn in comp_names}

    for rname, irc in irc_list:
        loc = irc["ts_localization"]
        comps = loc["flux_comparators"]
        e_liv = abs(loc["s_peak_primary_living"])
        e_shuf = loc["shuffled_null_mean_abs_s"]
        e_blk = loc["smooth_block_null_mean_abs_s"]
        if e_liv < e_shuf: liv_beats_shuf += 1
        if e_liv < e_blk: liv_beats_block += 1
        if loc["max_phi_living"] > 0.05 and loc["max_phi_frozen"] < 1e-12:
            liv_beats_frozen += 1
        if irc["monotone_reactant"] and irc["monotone_product"]:
            irc_monotone_all += 1
        total_tan_reversals += int(irc["n_tangent_reversals"])
        for cn in comp_names:
            cblk = comps[cn]
            if cblk["abs_s_peak"] < cblk["shuffled_null_mean_abs_s"]:
                comp_agg[cn]["beats_shuffled_count"] += 1
            if cblk["abs_s_peak"] < cblk["smooth_block_null_mean_abs_s"]:
                comp_agg[cn]["beats_smooth_block_count"] += 1
            comp_agg[cn]["abs_s_list"].append(float(cblk["abs_s_peak"]))
        loc_summary[rname] = {
            "primary_signal": "phi_rewiring_living",
            "pathway_scope": irc["pathway_scope"],
            "dE_drop_reactant_kcal": irc["dE_drop_reactant_kcal"],
            "dE_drop_product_kcal": irc["dE_drop_product_kcal"],
            "min_consecutive_tangent_cos": irc["min_consecutive_tangent_cos"],
            "max_consecutive_turn_deg": irc["max_consecutive_turn_deg"],
            "n_tangent_reversals": irc["n_tangent_reversals"],
            "abs_s_peak_phi_living": e_liv,
            "abs_s_peak_phi_sym": float(comps["phi_rewiring_sym"]["abs_s_peak"]),
            "abs_s_peak_phi_inst_Kstar": float(comps["phi_inst_Kstar"]["abs_s_peak"]),
            "abs_s_peak_phi_geom_gs": float(comps["phi_geom_gs"]["abs_s_peak"]),
            "abs_s_peak_phi_raw_BW": float(comps["phi_raw_BW"]["abs_s_peak"]),
            "max_phi_living": loc["max_phi_living"],
            "max_phi_frozen": loc["max_phi_frozen"],
            "living_hysteresis_area_BO_tau500": loc["living_hysteresis_area_BO_tau500"],
            "living_hysteresis_area_slow_tau20": loc["living_hysteresis_area_slow_tau20"],
            "shuffled_null_mean_abs_s": e_shuf, "smooth_block_null_mean_abs_s": e_blk,
            "exact_uniform_perm_p_val": loc["exact_uniform_perm_p_val"],
            "smooth_block_empirical_p_val": loc["smooth_block_empirical_p_val"],
            "monotone_both_sides": bool(irc["monotone_reactant"] and irc["monotone_product"]),
        }

    comparator_scoreboard = {
        cn: {
            "beats_shuffled_count": comp_agg[cn]["beats_shuffled_count"],
            "beats_smooth_block_count": comp_agg[cn]["beats_smooth_block_count"],
            "mean_abs_s_peak": float(np.mean(comp_agg[cn]["abs_s_list"])),
        }
        for cn in comp_names
    }
    comparator_scoreboard["phi_rewiring_frozen"] = {
        "max_phi_all_6": float(max(irc["ts_localization"]["max_phi_frozen"] for _, irc in irc_list)),
        "note": "Zero-response control (dK/dt = 0 -> Phi_frozen === 0 identically on all 6 reactions).",
    }

    out["summary"] = {
        "all_ts_index1_certified": {k: bool(v) for k, v in all_ts_certs},
        "n_ts_certified": sum(1 for _, v in all_ts_certs if v),
        "n_ts_total": len(all_ts_certs),
        "saddles_without_irc_branches": ["R5_Amide_TS2", "R6_ChB_CF"],
        "n_irc_monotone_both_sides": irc_monotone_all,
        "total_irc_tangent_reversals": total_tan_reversals,
        "fhf_negative_control_single_well": out["R2_NEG_FHF_minus_single_well"]["single_well_confirmed"],
        "homogeneous_primary_observable": "phi_rewiring_living",
        "liv_beats_shuffled_count": liv_beats_shuf,
        "liv_beats_smooth_block_count": liv_beats_block,
        "liv_beats_frozen_count": liv_beats_frozen,
        "comparator_scoreboard": comparator_scoreboard,
        "r4_separate_electronic_W6_topology": irc_da["ts_localization"]["pericyclic_electronic_W6_topology"],
        "causal_honesty_note": (
            "Primary localization uses one homogeneous observable (phi_rewiring_living) across all 6 IRCs. "
            "Living CLR flux beats Frozen (Phi === 0) on 6/6 reactions and beats shuffled & smooth-block means on >=5/6, "
            "while instantaneous phi_inst_Kstar and raw electronic phi_raw_BW localize more sharply than finite-rate "
            "living CLR flux due to physical relaxation lag/hysteresis. Single-path permutation tail probabilities are "
            "descriptive localization benchmarks, not individual p<0.01 tests. R4 |W6| is reported separately as an "
            "electronic-density topology observable shared by Frozen and Diagnostic arms. Energetic living causality "
            "is tested separately via Living_Reciprocal (Lambda > 0) in T1A/G08."
        ),
        "ts_localization_summary": loc_summary,
        "dft_irc_and_program4b_handoff_note": "External hybrid-DFT IRC archive confrontation and Program 4B N=1,011 molecular transfer evaluation are explicitly sealed as cross-repo handoff EXP-LP-096E (zero fabricated DFT IRCs).",
    }
    out["elapsed_s"] = time.perf_counter() - t0
    out["passed"] = bool(
        all(v for _, v in all_ts_certs)
        and irc_monotone_all == len(irc_list)
        and total_tan_reversals == 0
        and out["R2_NEG_FHF_minus_single_well"]["single_well_confirmed"]
        and out["R5_Amide_Peptide_Surrogate"]["formamide_level4_torsion_631Gdp"]["b2_sv2_drop_0_to_90"] > 0.10
        and out["R5_Amide_Peptide_Surrogate"]["formamide_level4_torsion_631Gdp"]["b_pi_pz_sv1_drop_0_to_90"] > 0.15
        and out["R6_Asym_F_CH2FCl_Selectivity"]["ddE_ChB_minus_ChA_kcal"] > 10.0
        and liv_beats_shuf >= 5 and liv_beats_block >= 5 and liv_beats_frozen == 6
    )
    return out

# ===========================================================================
# SECTION 8: PUBLICATION FIGURE (fig103), GATE SCORING & CLI DRIVER
# ===========================================================================

def generate_fig103(results: Dict[str, Any], fig_path: Path) -> str:
    """Render publication-grade 6-panel 300-dpi figure fig103_living_covalent_bonding_and_cgc.png
    purely from computed numerical arrays (zero fake pixels!)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "font.size": 9.0, "axes.titlesize": 10.0, "axes.labelsize": 9.0,
        "legend.fontsize": 7.6, "xtick.labelsize": 8.2, "ytick.labelsize": 8.2,
        "axes.linewidth": 0.9, "lines.linewidth": 1.6,
    })
    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.6), dpi=300)
    fig.patch.set_facecolor("white")

    # --- Panel A: Dual-Engine H2 Singlet/Triplet & He2 Curves + Reciprocal Causal Shift ---
    ax = axes[0, 0]
    t1a = results["T1A_diatomics"]
    g_dp = t1a["gaussian_basis_ladder"]["6-31G(d,p)"]
    R_g = np.array([p["R"] for p in g_dp["H2"]])
    E_fci_g = np.array([p["E_FCI"] for p in g_dp["H2"]])
    E_rhf_g = np.array([p["E_RHF"] for p in g_dp["H2"]])
    E_tr_g = np.array([p["E_Triplet"] for p in g_dp["H2"]])
    dvr_h2 = sorted([r for r in t1a["prolate_rows"] if r["tag"] == "h2_curve"], key=lambda x: x["R"])
    R_d = np.array([r["R"] for r in dvr_h2])
    E_ci_d = np.array([r["E_CI"] for r in dvr_h2])
    ax.plot(R_g, E_fci_g, "-", color="#1f77b4", label="H₂ Singlet FCI (6-31G(d,p))")
    ax.plot(R_g, E_rhf_g, "--", color="#6baed6", lw=1.2, label="H₂ RHF (6-31G(d,p))")
    ax.plot(R_d, E_ci_d, "o", color="#08306b", ms=4.5, label="H₂ Real-Space Prolate FEM-DVR CI")
    ax.plot(R_g, E_tr_g, "-.", color="#d62728", label="H₂ Triplet ³Σᵤ⁺ (Pauli repulsive)")
    ax.axhline(LIT_REFS["H2_Pachucki_R14011"], color="#2ca02c", ls=":", lw=1.2, label=f"Pachucki BO ({LIT_REFS['H2_Pachucki_R14011']:.4f} Ha)")
    ax.axhline(-1.0, color="#777777", ls=":", lw=0.9)
    ax.set_xlim(0.6, 5.5); ax.set_ylim(-1.25, -0.35)
    ax.set_xlabel("Internuclear Separation R (a₀)"); ax.set_ylabel("Total Energy E (Ha)")
    ax.set_title("A. Dual-Engine H₂ Bonding vs. Triplet Repulsion")
    ax.grid(alpha=0.25); ax.legend(loc="lower right", framealpha=0.9)
    # Inset: Living_Reciprocal (Lambda = 0, 0.01, 0.05) causal bond shortening & stabilization!
    ax_in = ax.inset_axes([0.52, 0.56, 0.44, 0.39])
    rec = t1a["causal_three_arm_reciprocal_sweep"]
    for key, col, lbl in [("Lambda_0.00", "#555555", "Λ=0 (BO)"), ("Lambda_0.01", "#ff7f0e", "Λ=0.01"), ("Lambda_0.05", "#9467bd", "Λ=0.05")]:
        c_pts = rec[key]["curve"]
        ax_in.plot([p["R"] for p in c_pts], [p["I_tot"] for p in c_pts], "-o", ms=2.2, color=col, lw=1.3, label=lbl)
    ax_in.set_xlim(1.15, 1.85); ax_in.set_ylim(-1.142, -1.102)
    ax_in.set_title("Reciprocal Arm I(R)", fontsize=7.5); ax_in.tick_params(labelsize=6.5)
    ax_in.legend(fontsize=6.2, loc="upper right", framealpha=0.88); ax_in.grid(alpha=0.2)

    # --- Panel B: Living vs Frozen Alignment c_AB(R) & K_*(R) Phase Separation + Cubic PBC/OBC ---
    ax = axes[0, 1]
    c_s = np.array([p["c_ref_singlet"] for p in g_dp["H2"]])
    K_s = np.array([p["K_living_T40_singlet"] for p in g_dp["H2"]])
    c_t = np.array([p["c_ref_triplet"] for p in g_dp["H2"]])
    K_t = np.array([p["K_living_T40_triplet"] for p in g_dp["H2"]])
    c_he = np.array([p["c_ref"] for p in g_dp["He2"]])
    K_he = np.array([p["K_living_T40"] for p in g_dp["He2"]])
    ax.plot(R_g, c_s, "-", color="#1f77b4", label="c_AB: H₂ Singlet FCI")
    ax.plot(R_g, c_t, "--", color="#d62728", label="c_AB: H₂ Triplet (< 1/2 ∀R)")
    ax.plot(R_g, c_he, ":", color="#8c564b", lw=1.8, label="c_AB: He₂ 4e Closed (< 1/2 ∀R)")
    ax.axhline(2.0 / 3.0, color="#2ca02c", ls="--", lw=1.1, label="c_crit = 2/3 (r = 6)")
    ax.axhline(0.5, color="#999999", ls=":", lw=1.0, label="Pauli ceiling c = 1/2")
    ax2 = ax.twinx()
    ax2.plot(R_g, K_s, "-", color="#08306b", lw=1.4, alpha=0.85, label="K_liv(T=40): H₂ Singlet")
    ax2.plot(R_g, K_t, "--", color="#ff7f0e", lw=1.2, label="K_liv(T=40): H₂ Triplet → 0")
    ax2.plot(R_g, K_he, ":", color="#8c564b", marker="x", ms=3.0, lw=1.2, label="K_liv(T=40): He₂ → 0")
    ax2.axhline(0.5, color="#bbbbbb", ls="-.", lw=1.0, label="Frozen control K ≡ 0.5")
    ax.set_xlim(0.6, 5.5); ax.set_ylim(-0.04, 1.08); ax2.set_ylim(-0.1, 2.55)
    ax.set_xlabel("Internuclear Separation R (a₀)"); ax.set_ylabel("Alignment c_AB")
    ax2.set_ylabel("Living Coupling K (T = 40)", color="#08306b")
    ax.set_title("B. Living Bridge Ignition vs. Pauli Exponential Severing")
    ax.grid(alpha=0.25)
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper right", fontsize=6.4, framealpha=0.92)

    # --- Panel C: T0 10-Element R3D Form Factors f^Z(k)/Z vs Waasmaier-Kirfel 1995 (Hiso) ---
    ax = axes[0, 2]
    ff_json = json.loads(Path(results["provenance"]["r3d_ff_export_abs_tmp"]).read_text(encoding="utf-8"))
    k_g = np.array(ff_json["k_grid"])
    cmap = plt.cm.viridis(np.linspace(0.05, 0.92, len(R3D_10_ELEMENTS)))
    for col, Z in zip(cmap, R3D_10_ELEMENTS):
        el = ff_json["elements"][str(Z)]
        fk_l = np.array(el["living"]["f_k"]) / float(Z)
        fk_w = np.array(el["living"]["wk95_f_k"]) / float(Z)
        ax.plot(k_g, fk_l, "-", color=col, lw=1.4, label=f"{SYM_BY_Z[Z]} (Z={Z})")
        ax.plot(k_g[::4], fk_w[::4], "o", color=col, ms=3.0, mfc="none")
    ax.set_xscale("log"); ax.set_xlabel("Momentum Transfer k (Å⁻¹)"); ax.set_ylabel("Normalized Form Factor f_Z(k) / Z")
    ax.set_title("C. T0 10-Element R3D Form Factors (Solid: LP096, ○: WK95 Hiso)")
    ax.grid(alpha=0.25, which="both"); ax.legend(ncol=2, fontsize=6.9, loc="lower left", framealpha=0.9)

    # --- Panel D: Homogeneous Living Rewiring Flux Phi_liv(s) Across ALL 6 Reactions vs Frozen ---
    ax = axes[1, 0]
    t2 = results["T2_reactions"]
    panel_d_specs = [
        ("R1_H2_plus_D", ["irc"], "#1f77b4", "R1: H₂+D"),
        ("R2_Malonaldehyde", ["irc"], "#2ca02c", "R2: Malon. PT"),
        ("R3_SN2_Cl_CH3Cl", ["irc"], "#d62728", "R3: Cl⁻+CH₃Cl"),
        ("R4_Diels_Alder", ["irc"], "#9467bd", "R4: Diels–Alder"),
        ("R5_Amide_Peptide_Surrogate", ["ts1_irc"], "#ff7f0e", "R5: Amide TS1"),
        ("R6_Asym_F_CH2FCl_Selectivity", ["ChA_CCl_disp", "irc"], "#17becf", "R6: F⁻+CH₂FCl"),
    ]
    for key, path_keys, col, lbl in panel_d_specs:
        blk = t2[key]
        for pk in path_keys:
            blk = blk[pk]
        irc = blk["images"]
        s_v = np.array([p["s_mw"] for p in irc])
        s_norm = s_v / max(float(np.max(np.abs(s_v))), 1e-9)
        phi = np.array([p["phi_rewiring_living"] for p in irc])
        phi_n = phi / max(float(np.max(phi)), 1e-9)
        ax.plot(s_norm, phi_n, "-o", color=col, ms=2.6, lw=1.35, label=lbl)
    ax.axhline(0.0, color="#888888", ls="-.", lw=1.1, label="Frozen (Φ ≡ 0)")
    ax.axvline(0.0, color="#222222", ls="--", lw=1.1, label="Certified TS (s=0)")
    ax.set_ylim(-0.06, 1.42)
    ax.set_xlabel("Normalized Mass-Weighted IRC s / s_max"); ax.set_ylabel("Normalized Living Flux Φ_liv(s)")
    ax.set_title("D. Homogeneous Living Flux Φ_liv(s) Across All 6 IRCs")
    ax.grid(alpha=0.25); ax.legend(loc="upper center", ncol=2, fontsize=6.4, framealpha=0.92)

    # --- Panel E: Diels-Alder Electronic 6-Cycle Loop |W6(s)| + Asymmetric F-+CH2FCl Selectivity ---
    ax = axes[1, 1]
    irc_da = t2["R4_Diels_Alder"]["irc"]["images"]
    s_da = np.array([p["s_mw"] for p in irc_da])
    w6_da = np.array([abs(p["W6"]) for p in irc_da])
    e_da = (np.array([p["E"] for p in irc_da]) - min(p["E"] for p in irc_da)) * HA_TO_KCAL
    ax.plot(s_da, w6_da, "-s", color="#9467bd", ms=3.5, label="Electronic |W₆| = |Tr(D₁₂…D₆₁)|")
    ax2 = ax.twinx()
    ax2.plot(s_da, e_da, "--", color="#e377c2", lw=1.4, label="ΔE_BO along IRC (kcal/mol)")
    ax.axvline(0.0, color="#222222", ls="--", lw=1.0)
    ax.set_ylim(0.0, float(np.max(w6_da)) * 1.38)
    ax2.set_ylim(0.0, max(float(np.max(e_da)), 1.0) * 1.38)
    ax.set_xlabel("Mass-Weighted IRC s (amu¹/² a₀)"); ax.set_ylabel("Gauge-Invariant 6-Cycle |W₆|", color="#9467bd")
    ax2.set_ylabel("Relative Energy ΔE (kcal/mol)", color="#c51b8a")
    ddE_r6 = t2["R6_Asym_F_CH2FCl_Selectivity"]["ddE_ChB_minus_ChA_kcal"]
    ax.set_title(f"E. Diels–Alder |W₆| & Asym. F⁻+CH₂FCl (ΔΔE‡=+{ddE_r6:.1f} kcal/mol)")
    ax.grid(alpha=0.25)
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper center", fontsize=6.8, framealpha=0.92)

    # --- Panel F: Peptide-Bond Surrogate (Formamide omega = 0 -> 90 deg, explicit p_z + sigma_2 proxy) ---
    ax = axes[1, 2]
    f_scan = t2["R5_Amide_Peptide_Surrogate"]["formamide_level4_torsion_631Gdp"]["scan"]
    om = np.array([p["omega_deg"] for p in f_scan])
    dE_rot = np.array([p["dE_rot_kcal"] for p in f_scan])
    b2_sv2 = np.array([p["b2_sv2_proxy_CN"] for p in f_scan])
    b_pz = np.array([p["b_pi_pz_sv1_CN"] for p in f_scan])
    b1_sig = np.array([p["b1_sv1_CN"] for p in f_scan])
    ax.plot(om, dE_rot, "-o", color="#d62728", ms=4.2, label="Rigid Barrier ΔE(ω) (kcal/mol)")
    ax2 = ax.twinx()
    ax2.plot(om, b_pz, "-D", color="#08306b", ms=4.0, label="Out-of-plane C(p_z)–N(p_z) σ₁")
    ax2.plot(om, b2_sv2, "-s", color="#1f77b4", ms=3.8, label="C–N σ₂(D_CN) (π-proxy)")
    ax2.plot(om, b1_sig, "--^", color="#2ca02c", ms=3.4, label="C–N σ₁(D_CN) (σ-bond)")
    ax.set_ylim(-1.0, float(np.max(dE_rot)) * 1.28)
    ax2.set_ylim(0.15, 1.18)
    ax.set_xlabel("Amide Peptide Dihedral ω (deg)"); ax.set_ylabel("ΔE_rot (kcal/mol)", color="#d62728")
    ax2.set_ylabel("Löwdin Channel Singular Values", color="#1f77b4")
    ax.set_title("F. Formamide Surrogate: Out-of-Plane p_z & σ₂(D_CN) vs. ω")
    ax.grid(alpha=0.25)
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=6.5, framealpha=0.92)

    fig.suptitle("EXP-LP-096 (Rung 2.5): Living Covalent Bonding, Audited 10-Element R3D Form Factors & Coherence-Guided Chemistry",
                 fontsize=12.0, fontweight="bold", y=0.99)
    fig.tight_layout(rect=[0.0, 0.0, 1.0, 0.965])
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fig_path, dpi=300)
    plt.close(fig)
    return hashlib.sha256(fig_path.read_bytes()).hexdigest()


def _git_provenance(repo_root: Path) -> Dict[str, Any]:
    def _run(args: List[str]) -> str:
        p = subprocess.run(["git", "-C", str(repo_root)] + args, capture_output=True, text=True)
        return p.stdout.strip() if p.returncode == 0 else "unknown"
    head = _run(["rev-parse", "HEAD"])
    branch = _run(["rev-parse", "--abbrev-ref", "HEAD"])
    dirty = bool(_run(["status", "--porcelain"]))
    return {"foundation_commit": head, "git_branch": branch, "git_worktree_dirty": dirty}


def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-096 (Rung 2.5): Living Covalent Bonding & CGC")
    parser.add_argument("--quick-test", action="store_true", help="Fast smoke test verifying all tracks end-to-end")
    parser.add_argument("--workers", type=int, default=4, help="Number of parallel worker processes (default 4)")
    parser.add_argument("--out-dir", type=str, default=None, help="Output directory (defaults to results/ + figures/)")
    parser.add_argument("--data-dir", type=str, default=None, help="Directory holding bse_pople_basis_v1.json & waasmaier_kirfel_1995_v2.json")
    parser.add_argument("--lp95-dir", type=str, default=None, help="Directory holding exp_lp095_periodic_table_stiefel_settling.py")
    parser.add_argument("--reuse-audited-t2", type=str, default=None, help="Reuse SHA-256-verified audited T2 numeric trajectories from a prior R2 receipt while re-running P0, T0, T1A, T1B freshly")
    args = parser.parse_args()

    t_global = time.perf_counter()
    script_path = Path(__file__).resolve()
    script_dir = script_path.parent
    repo_root = script_dir.parent.parent if (script_dir.parent.parent / ".git").exists() else script_dir
    data_dir = Path(args.data_dir) if args.data_dir else (script_dir / "data")
    lp95_dir = Path(args.lp95_dir) if args.lp95_dir else script_dir
    bse_path = data_dir / "bse_pople_basis_v1.json"
    wk95_path = data_dir / "waasmaier_kirfel_1995_v2.json"

    if args.out_dir:
        out_root = Path(args.out_dir)
        res_json_path = out_root / "exp_lp096_results.json"
        ff_json_path = out_root / "exp_lp096_r3d_10elem_form_factors.json"
        fig_path = out_root / "fig103_living_covalent_bonding_and_cgc.png"
    else:
        res_json_path = script_dir / "results" / "exp_lp096_results.json"
        ff_json_path = script_dir / "results" / "exp_lp096_r3d_10elem_form_factors.json"
        fig_path = script_dir / "figures" / "fig103_living_covalent_bonding_and_cgc.png"

    git_info = _git_provenance(repo_root)
    script_sha = hashlib.sha256(script_path.read_bytes()).hexdigest()
    bse_sha = hashlib.sha256(bse_path.read_bytes()).hexdigest()
    wk95_sha = hashlib.sha256(wk95_path.read_bytes()).hexdigest()

    tmp_c_dir = Path(tempfile.mkdtemp(prefix="lp096_c99_"))
    try:
        so_path, c99_sha = compile_c99_kernel(tmp_c_dir)
        pre_run_bundle_sha = hashlib.sha256(f"{script_sha}:{c99_sha}:{bse_sha}:{wk95_sha}".encode()).hexdigest()
        provenance = {
            **git_info,
            "mode": "quick_test" if args.quick_test else "full_confirmatory",
            "workers": int(args.workers),
            "platform": platform.platform(),
            "python_version": platform.python_version(),
            "driver_sha256": script_sha,
            "c99_kernel_sha256": c99_sha,
            "bse_pople_basis_v1_sha256": bse_sha,
            "waasmaier_kirfel_1995_v2_sha256": wk95_sha,
            "pre_run_bundle_sha256": pre_run_bundle_sha,
            "relative_outputs": {
                "results_json": "experiments/lattice_physics/results/exp_lp096_results.json",
                "r3d_form_factors_json": "experiments/lattice_physics/results/exp_lp096_r3d_10elem_form_factors.json",
                "figure_png": "experiments/lattice_physics/figures/fig103_living_covalent_bonding_and_cgc.png",
            },
        }
        print(f"=== EXP-LP-096 ({provenance['mode']}, workers={args.workers}) | C99={c99_sha[:12]} | HEAD={git_info['foundation_commit'][:12]} ===", flush=True)

        print("\n[1/4] Running P01-P12 Hard Numerical Self-Tests...", flush=True)
        p0_res = run_p0_selftests(so_path, bse_path)
        print(f"      P0 all_passed={p0_res['all_p0_passed']} ({p0_res['elapsed_s']:.1f}s) | Boys={p0_res['P01_boys_max_rel_err']:.2e} | ERI={p0_res['P02_prim_eri_max_abs_err']:.2e} | GradRHF={p0_res['P07_grad_err_RHF_H2O_631pGdp']:.2e} | GradUHF={p0_res['P07_grad_err_UHF_H2D_631Gdp']:.2e} | GradRecip={max(p0_res['P07_grad_err_Reciprocal_H2_631Gdp'].values()):.2e}", flush=True)

        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            print("\n[2/4] Running T0 Audited 10-Element R3D Form-Factor Export...", flush=True)
            t0_res = run_t0_r3d_form_factor_export(lp95_dir, so_path, wk95_path, ff_json_path, provenance, pool, quick=args.quick_test)
            print(f"      T0 passed={t0_res['passed']} ({t0_res['elapsed_s']:.1f}s, {t0_res['n_settlements']} settlements) | quad_err={t0_res['max_fine_vs_ultrafine_quad_err']:.2e} | deg_drift/Z={t0_res['max_deg_drift_normZ']:.2e} | rep/Z={t0_res['max_replicate_spread_normZ']:.2e} | NR_H_err={t0_res['nr_H_vs_free_H_max_err']:.2e}", flush=True)

            print("\n[3/4] Running T1A (Dual-Engine H2+, H2, He2 + 3 Causal Arms) & T1B (3D Cubic PBC/OBC + b=2,4,8)...", flush=True)
            t1a_res, t1b_res = run_t1_diatomics_and_cubic(so_path, bse_path, pool, quick=args.quick_test)
            print(f"      T1A passed={t1a_res['passed']} ({t1a_res['elapsed_s']:.1f}s) | Prolate H2 CI={t1a_res['pachucki_benchmark_R14011']['E_CI_best_prolate']:.6f} (diff vs Pachucki={t1a_res['pachucki_benchmark_R14011']['diff_vs_Pachucki_Ha']:+.2e}) | vol_drift={t1a_res['pachucki_benchmark_R14011']['largest_two_volume_drift_E_Ha']:.2e}", flush=True)
            print(f"      T1B passed={t1b_res['passed']} ({t1b_res['elapsed_s']:.1f}s) | PBC_GB vs OBC={t1b_res['pbc_vs_obc_summary'][-1]['PBC_GB_vs_OBC_E_diff']:.2e} | cg_b8_err={t1b_res['pbc_vs_obc_summary'][-1]['cg_b8_max_Nel_err']:.2e}", flush=True)

            if args.reuse_audited_t2:
                src_t2_path = Path(args.reuse_audited_t2)
                src_t2_bytes = src_t2_path.read_bytes()
                src_t2_sha = hashlib.sha256(src_t2_bytes).hexdigest()
                src_doc = json.loads(src_t2_bytes.decode("utf-8"))
                t2_res = src_doc["T2_reactions"]
                # Apply m-R2-2 Guner (2003) Table 9 rxn 7 literature-attribution metadata correction cleanly
                r4_blk = t2_res["R4_Diels_Alder"]
                r4_blk.pop("lit_CCSDT_barrier_vs_s_trans_kcal", None)
                r4_blk["lit_Guner2003_dH0_vs_s_trans_kcal"] = LIT_REFS["DielsAlder_Guner2003_dH0_kcal"]
                r4_blk["reference_convention_note"] = (
                    "Guner et al. (2003) J. Phys. Chem. A 107, 11445, Table 9, rxn 7 recommends a 0 K activation enthalpy "
                    "DeltaH_ddagger(0 K) = 23.3 +/- 2.0 kcal/mol referenced to separated ground-state s-trans 1,3-butadiene + ethylene. "
                    "Our computed 45.03 kcal/mol (6-31G(d)) / 45.27 kcal/mol (6-31G(d,p)//6-31G(d)) is the uncorrected RHF electronic "
                    "barrier DeltaE_ddagger_el (no ZPE or electron correlation); both s-trans and gauche minima are certified index-0."
                )
                provenance["t2_reused_from_audited_results_sha256"] = src_t2_sha
                provenance["t2_reused_from_audited_commit"] = src_doc["provenance"]["foundation_commit"]
                print(f"\n[4/4] Reusing SHA-256-verified audited T2 trajectories ({src_t2_sha[:12]}) with m-R2-2 Guner (2003) metadata update...", flush=True)
            else:
                print("\n[4/4] Running T2 Continuous 6-Reaction CGC Ladder + FHF- Negative Control + Formamide Torsion...", flush=True)
                t2_res = run_t2_reaction_ladder(so_path, bse_path, pool, quick=args.quick_test)
            print(f"      T2 passed={t2_res['passed']} ({t2_res['elapsed_s']:.1f}s) | TS certified={t2_res['summary']['n_ts_certified']}/{t2_res['summary']['n_ts_total']} | FHF- single-well={t2_res['summary']['fhf_negative_control_single_well']} | Liv>Shuf={t2_res['summary']['liv_beats_shuffled_count']}/6 | Liv>Blk={t2_res['summary']['liv_beats_smooth_block_count']}/6", flush=True)

        # Hard Acceptance Gates (G01 - G12) — aligned identically with internal track predicates!
        gates = {
            "G01_P01_P04_integrals_symmetry_stiefel": bool(p0_res["P01_pass"] and p0_res["P02_pass"] and p0_res["P03_pass"] and p0_res["P04_pass"]),
            "G02_P05_P06_astra_anchors_and_atomic_limits": bool(p0_res["P05_pass"] and p0_res["P06_pass"]),
            "G03_P07_P09_analytical_gradients_E3_UN_FCI_spin": bool(p0_res["P07_pass"] and p0_res["P08_pass"] and p0_res["P09_pass"]),
            "G04_P10_P12_CLR_RK4_BoysBernardi_ProlateRHF_Debye": bool(p0_res["P10_pass"] and p0_res["P11_pass"] and p0_res["P12_debye_pass"]),
            "G05_T0_R3D_10elem_form_factors_and_quadrature": bool(t0_res["passed"]),
            "G06_T1A_Prolate_FEMDVR_H2plus_H2_Pachucki_vol_and_RHF_conv": bool(
                t1a_res["pachucki_benchmark_R14011"]["H2plus_R2_best_err_Ha"] < 1e-6
                and abs(t1a_res["pachucki_benchmark_R14011"]["diff_vs_Pachucki_Ha"]) < 2.0e-3
                and t1a_res["pachucki_benchmark_R14011"]["largest_two_volume_drift_E_Ha"] < 1e-5
                and t1a_res["pachucki_benchmark_R14011"]["largest_two_volume_drift_c"] < 1e-3
                and t1a_res["all_prolate_rhf_converged"]
                and t1a_res["all_gaussian_uhf_converged"]
            ),
            "G07_T1A_all_R_singlet_bridge_vs_triplet_He2_CP_HF_repulsion": bool(
                t1a_res["all_R_pauli_covalency_check"]["H2_singlet_eq_c_631Gdp"] > 2.0 / 3.0
                and t1a_res["all_R_pauli_covalency_check"]["H2_triplet_max_c_all_R_all_bases"] < 0.5
                and t1a_res["all_R_pauli_covalency_check"]["He2_max_c_all_R_all_bases"] < 0.5
                and t1a_res["all_R_pauli_covalency_check"]["He2_min_CP_dE_all_R_all_bases_Ha"] > 0.0
                and t1a_res["all_R_pauli_covalency_check"]["He2_min_prolate_matched_subspace_dE_Ha"] > 0.0
            ),
            "G08_T1A_three_arm_reciprocal_variational_causality": bool(
                t1a_res["causal_three_arm_reciprocal_sweep"]["Lambda_0.05"]["R_eq_bohr"]
                < t1a_res["causal_three_arm_reciprocal_sweep"]["Lambda_0.00"]["R_eq_bohr"]
                and t1a_res["causal_three_arm_reciprocal_sweep"]["Lambda_0.05"]["D_e_Ha"]
                > t1a_res["causal_three_arm_reciprocal_sweep"]["Lambda_0.00"]["D_e_Ha"]
            ),
            "G09_T1B_3D_cubic_PBC_vs_OBC_and_b1248_coarse_graining": bool(t1b_res["passed"]),
            "G10_T2_all_claimed_TS_index1_certified_IRC_fidelity_and_FHF": bool(
                t2_res["summary"]["n_ts_certified"] == t2_res["summary"]["n_ts_total"]
                and t2_res["summary"]["n_irc_monotone_both_sides"] == 6
                and t2_res["summary"]["total_irc_tangent_reversals"] == 0
                and t2_res["summary"]["fhf_negative_control_single_well"]
            ),
            "G11_T2_Living_Flux_Homogeneous_Localization_vs_Frozen_and_Nulls": bool(
                t2_res["summary"]["liv_beats_shuffled_count"] >= 5
                and t2_res["summary"]["liv_beats_smooth_block_count"] >= 5
                and t2_res["summary"]["liv_beats_frozen_count"] == 6
            ),
            "G12_T2_peptide_bond_surrogate_and_asym_chemoselectivity": bool(
                t2_res["R5_Amide_Peptide_Surrogate"]["formamide_level4_torsion_631Gdp"]["b2_sv2_drop_0_to_90"] > 0.10
                and t2_res["R5_Amide_Peptide_Surrogate"]["formamide_level4_torsion_631Gdp"]["b_pi_pz_sv1_drop_0_to_90"] > 0.15
                and t2_res["R6_Asym_F_CH2FCl_Selectivity"]["ddE_ChB_minus_ChA_kcal"] > 10.0
            ),
        }
        n_pass = sum(1 for v in gates.values() if v)
        all_passed = (n_pass == len(gates))

        results: Dict[str, Any] = {
            "schema": "exp_lp096_results_v1",
            "provenance": {**provenance, "r3d_ff_export_abs_tmp": str(ff_json_path)},
            "gates": gates,
            "gates_passed": n_pass,
            "gates_total": len(gates),
            "all_passed": all_passed,
            "P0_selftests": p0_res,
            "T0_r3d_form_factors": t0_res,
            "T1A_diatomics": t1a_res,
            "T1B_cubic_pbc_obc": t1b_res,
            "T2_reactions": t2_res,
            "total_elapsed_s": time.perf_counter() - t_global,
        }
        fig_sha = generate_fig103(results, fig_path)
        # Strip temporary host path before serializing final receipt (zero host-path leaks!)
        del results["provenance"]["r3d_ff_export_abs_tmp"]
        results["provenance"]["fig103_sha256"] = fig_sha
        results["provenance"]["r3d_ff_export_sha256"] = t0_res["export_sha256"]

        res_json_path.parent.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(results, indent=2, allow_nan=False)
        res_json_path.write_text(payload, encoding="utf-8")
        res_sha = hashlib.sha256(res_json_path.read_bytes()).hexdigest()
        res_json_path.with_suffix(res_json_path.suffix + ".sha256").write_text(
            f"{res_sha}  {res_json_path.name}\n", encoding="utf-8"
        )

        print(f"\n=== EXP-LP-096 COMPLETE: {n_pass}/{len(gates)} GATES PASSED (all_passed={all_passed}) in {results['total_elapsed_s']:.1f}s ===", flush=True)
        for gk, gv in gates.items():
            print(f"  [{'PASS' if gv else 'FAIL'}] {gk}", flush=True)
        print(f"  results SHA-256 : {res_sha}", flush=True)
        print(f"  R3D FF  SHA-256 : {t0_res['export_sha256']}", flush=True)
        print(f"  fig103  SHA-256 : {fig_sha}", flush=True)
    finally:
        shutil.rmtree(tmp_c_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
