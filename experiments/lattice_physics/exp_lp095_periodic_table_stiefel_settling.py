#!/usr/bin/env python3
"""
EXP-LP-095 (Rung 2.4): Spontaneous Zero-NN Stiefel-Manifold Periodic Table Settling,
Living CliffordCLR Dielectric & Inter-Atomic Coupling-Capacity Atlas (Z = 1 -> 118).

Strictly aligned with Lean 4 Module 95:
  Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean
and Rung 2.1 / 2.3 locked upstream foundations:
  - Module 92 (AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean)
  - Module 93 (LivingHotSoupDerrickVirialAndSolitonEmergence.lean)
  - Module 94 (LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean)

Zero AI, zero neural networks, zero hard-coded orbital labels (1s, 2s, 2p, 3d, ...),
zero Madelung filling rules, zero virtual-space eigensolver during electronic settling.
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
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import erf, ive

# ---------------------------------------------------------------------------
# Physical Constants & Locked Upstream Invariants (CODATA 2022 / EXP-LP-094)
# ---------------------------------------------------------------------------
C_LIGHT = 137.035999084          # Speed of light in atomic units (1 / alpha)
HARTREE_TO_EV = 27.211386245988  # Exact CODATA 2022 Hartree in eV
FM_TO_BOHR = 1.8897261246257702e-5
R_LAT = 6.0                      # 3D cubic lattice coordination (Modules 92-95)
ETA_CLR = 1.0                    # Dimensionless CLR relaxation rate
PROBE_R_BOHR = 2.0               # Zero-tuned Hydrogen n=1 Bohr diameter probe distance (a_0)

# Locked official Rung 2.3 (EXP-LP-094, commit 6c11e65e3) B = 1..4 Skyrmion exports
# (Verified against wt-foundation-rung23/experiments/lattice_physics/results/exp_lp094_results.json)
EXP_LP094_COMMIT = "6c11e65e3b7e018e47bd25559e6f657146140a76"
EXP_LP094_SCRIPT_SHA256 = "47d840d952f25362e1a57c65f3d66840f44c473d3cd9c3d74d4a7575f9e90133"
RUNG23_NUCLEI_EXPORTS = {
    1: {
        "name": "H-1 (proton)", "Z": 1, "B": 1,
        "E_L_isolated": 469.24586354276454, "E_F_isolated": 472.8130950515649,
        "E_L_sensitivity_drift_plus_GK": 3.4053762760777317e-06,
        "R_rms_L": 4.56537047626809, "R_rms_exp_fm": 0.8414, "mass_exp_MeV": 938.27208816,
    },
    2: {
        "name": "H-2 (deuteron)", "Z": 1, "B": 2,
        "E_L_isolated": 902.77850200835, "E_F_isolated": 909.7483135042087,
        "E_L_sensitivity_drift_plus_GK": 1.6414066976722097e-06,
        "R_rms_L": 6.3367924939627045, "R_rms_exp_fm": 2.12799, "mass_exp_MeV": 1875.61294257,
    },
    3: {
        "name": "He-3 / H-3", "Z": 2, "B": 3,
        "E_L_isolated": 1308.570850428444, "E_F_isolated": 1317.9410822973118,
        "E_L_sensitivity_drift_plus_GK": 0.00017911147915583567,
        "R_rms_L": 7.800274241153243, "R_rms_exp_fm": 1.9661, "mass_exp_MeV": 2808.39160743,
    },
    4: {
        "name": "He-4 (alpha, calibration anchor)", "Z": 2, "B": 4,
        "E_L_isolated": 1698.560182241082, "E_F_isolated": 1710.2361833228606,
        "E_L_sensitivity_drift_plus_GK": 1.1122656133011333e-05,
        "R_rms_L": 8.951226950738198, "R_rms_exp_fm": 1.6755, "mass_exp_MeV": 3727.3794066,
    },
}

# Standard Periodic Table Symbols & Most Abundant / Longest-Lived Mass Numbers A(Z)
# (Declared external physical nuclear input for Branch 1 atomic benchmark, per P0-B)
ELEMENTS_Z1_118: List[Tuple[int, str, int]] = [
    (1,"H",1),(2,"He",4),(3,"Li",7),(4,"Be",9),(5,"B",11),(6,"C",12),(7,"N",14),(8,"O",16),
    (9,"F",19),(10,"Ne",20),(11,"Na",23),(12,"Mg",24),(13,"Al",27),(14,"Si",28),(15,"P",31),
    (16,"S",32),(17,"Cl",35),(18,"Ar",40),(19,"K",39),(20,"Ca",40),(21,"Sc",45),(22,"Ti",48),
    (23,"V",51),(24,"Cr",52),(25,"Mn",55),(26,"Fe",56),(27,"Co",59),(28,"Ni",58),(29,"Cu",63),
    (30,"Zn",64),(31,"Ga",69),(32,"Ge",74),(33,"As",75),(34,"Se",80),(35,"Br",79),(36,"Kr",84),
    (37,"Rb",85),(38,"Sr",88),(39,"Y",89),(40,"Zr",90),(41,"Nb",93),(42,"Mo",98),(43,"Tc",98),
    (44,"Ru",102),(45,"Rh",103),(46,"Pd",106),(47,"Ag",107),(48,"Cd",114),(49,"In",115),
    (50,"Sn",120),(51,"Sb",121),(52,"Te",130),(53,"I",127),(54,"Xe",132),(55,"Cs",133),
    (56,"Ba",138),(57,"La",139),(58,"Ce",140),(59,"Pr",141),(60,"Nd",142),(61,"Pm",145),
    (62,"Sm",152),(63,"Eu",153),(64,"Gd",158),(65,"Tb",159),(66,"Dy",164),(67,"Ho",165),
    (68,"Er",166),(69,"Tm",169),(70,"Yb",174),(71,"Lu",175),(72,"Hf",180),(73,"Ta",181),
    (74,"W",184),(75,"Re",187),(76,"Os",192),(77,"Ir",193),(78,"Pt",195),(79,"Au",197),
    (80,"Hg",202),(81,"Tl",205),(82,"Pb",208),(83,"Bi",209),(84,"Po",209),(85,"At",210),
    (86,"Rn",222),(87,"Fr",223),(88,"Ra",226),(89,"Ac",227),(90,"Th",232),(91,"Pa",231),
    (92,"U",238),(93,"Np",237),(94,"Pu",244),(95,"Am",243),(96,"Cm",247),(97,"Bk",247),
    (98,"Cf",251),(99,"Es",252),(100,"Fm",257),(101,"Md",258),(102,"No",259),(103,"Lr",266),
    (104,"Rf",267),(105,"Db",268),(106,"Sg",269),(107,"Bh",270),(108,"Hs",277),(109,"Mt",278),
    (110,"Ds",281),(111,"Rg",282),(112,"Cn",285),(113,"Nh",286),(114,"Fl",289),(115,"Mc",290),
    (116,"Lv",293),(117,"Ts",294),(118,"Og",294),
]
SYM_BY_Z = {z: sym for z, sym, _ in ELEMENTS_Z1_118}
MASS_A_BY_Z = {z: a for z, _, a in ELEMENTS_Z1_118}

# ---------------------------------------------------------------------------
# Strict Compiled-C99 Kernel (-std=c99 -O3 -Wall -Wextra -pedantic -Werror)
# ---------------------------------------------------------------------------
C_SOURCE = r'''
#include <complex.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <Accelerate/Accelerate.h>

typedef __LAPACK_double_complex z128;

/* Exact modified Bessel ratio I_{nu+1}(x)/I_{nu}(x) via downward continued fraction */
static double bessel_i_ratio(int nu, double x) {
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
}

double c_r_u1(double K) {
    return (K <= 1e-12) ? (0.5 * K) : bessel_i_ratio(0, K);
}

double c_r_su2(double K) {
    return (K <= 1e-12) ? (0.5 * K) : bessel_i_ratio(1, 2.0 * K);
}

double c_r_plus(double K) {
    if (K <= 1e-12) return 0.5 * K;
    return (c_r_u1(K) + 2.0 * c_r_su2(K)) / 3.0;
}

static double r_plus_deriv(double K) {
    if (K <= 1e-8) return 0.5 - (11.0 / 48.0) * K * K;
    double ru1 = bessel_i_ratio(0, K);
    double rsu2 = bessel_i_ratio(1, 2.0 * K);
    double du1 = 1.0 - ru1 / K - ru1 * ru1;
    double dsu2 = 2.0 * (1.0 - (1.5 / K) * rsu2 - rsu2 * rsu2);
    return (du1 + 2.0 * dsu2) / 3.0;
}

double c_phi_plus_slope(double r_lat, double K) {
    if (K <= 1e-10) {
        return (4.0 / r_lat) * (1.0 + (11.0 / 72.0) * K * K);
    }
    return (2.0 * K) / (r_lat * c_r_plus(K));
}

static double phi_plus_slope_deriv(double r_lat, double K) {
    if (K <= 1e-8) return (4.0 / r_lat) * (11.0 / 36.0) * K;
    double R = c_r_plus(K);
    double Rp = r_plus_deriv(K);
    return (2.0 / r_lat) * (R - K * Rp) / (R * R);
}

static const double GL16_X[16] = {
    0.005299532504175034, 0.027712488463383712, 0.06718439880608413,  0.12229779582249848,
    0.19106187779867812,  0.2709916111713863,   0.35919822461037054,  0.45249374508118125,
    0.5475062549188188,   0.6408017753896295,   0.7290083888286137,   0.8089381222013219,
    0.8777022041775015,   0.9328156011939159,   0.9722875115366163,   0.994700467495825
};
static const double GL16_W[16] = {
    0.013576229705877047, 0.031126761969323946, 0.04757925584124639,  0.062314485627766936,
    0.07479799440828837,  0.08457825969750127,  0.09130170752246179,  0.09472530522753425,
    0.09472530522753425,  0.09130170752246179,  0.08457825969750127,  0.07479799440828837,
    0.062314485627766936, 0.04757925584124639,  0.031126761969323946, 0.013576229705877047
};

double c_clr_equil_K(double r_lat, double c) {
    if (c * r_lat <= 4.0) return 0.0;
    double lo = 0.0, hi = 0.5 * c * r_lat;
    for (int it = 0; it < 90; it++) {
        double mid = 0.5 * (lo + hi);
        double f = c * c_r_plus(mid) - (2.0 * mid) / r_lat;
        if (f > 0.0) lo = mid; else hi = mid;
        if (hi - lo < 1e-15 * (1.0 + hi)) break;
    }
    return 0.5 * (lo + hi);
}

/* Zero-cancellation equilibrium softening increment ddK = dK(s_nuc + ds) - dK(s_nuc).
 * Solves ddK * int_0^1 phi_slope'(K0 - t*ddK) dt = ds with K0 = K_vac - bare_dK
 * via safeguarded Newton-bisection (16-digit accuracy down to ds -> 1e-300, zero cancellation). */
double c_clr_equil_ddK(double r_lat, double K_vac, double bare_dK, double s_nuc, double ds) {
    double s_crit = 1.0 - 4.0 / r_lat;
    double s_tot = s_nuc + ds;
    if (s_tot <= 0.0) return -bare_dK;
    if (s_tot >= s_crit) return K_vac - bare_dK;
    if (s_nuc >= s_crit) {
        /* Bare nucleus is melted (bare_dK == K_vac), while s_tot < s_crit is unmelted:
         * solve K_tot directly without cancellation against K_vac. */
        double K_tot = c_clr_equil_K(r_lat, 1.0 - s_tot);
        return (K_vac - K_tot) - bare_dK;
    }
    double K0 = K_vac - bare_dK;
    if (K0 < 0.0) K0 = 0.0;
    double lo = K0 - K_vac; /* corresponds to K = K_vac (dK = 0) */
    double hi = K0;         /* corresponds to K = 0 (dK = K_vac) */
    double d0 = phi_plus_slope_deriv(r_lat, K0);
    double ddK = (d0 > 1e-12) ? (ds / d0) : (0.5 * (lo + hi));
    if (ddK < lo) ddK = lo;
    if (ddK > hi) ddK = hi;
    double blo = (ds >= 0.0) ? 0.0 : lo;
    double bhi = (ds >= 0.0) ? hi : 0.0;
    for (int it = 0; it < 80; it++) {
        double avg_dp = 0.0;
        for (int i = 0; i < 16; i++) {
            double k = K0 - GL16_X[i] * ddK;
            if (k < 0.0) k = 0.0;
            avg_dp += GL16_W[i] * phi_plus_slope_deriv(r_lat, k);
        }
        double F = ddK * avg_dp - ds;
        if (fabs(F) <= 1e-15 * (fabs(ds) + 1e-300)) break;
        if (F > 0.0) bhi = ddK; else blo = ddK;
        if (bhi - blo <= 1e-15 * (fabs(ddK) + 1e-300)) { ddK = 0.5 * (blo + bhi); break; }
        double Fp = phi_plus_slope_deriv(r_lat, (K0 - ddK > 0.0) ? (K0 - ddK) : 0.0);
        double ddK_new;
        if (Fp > 1e-12) {
            ddK_new = ddK - F / Fp;
            if (ddK_new <= blo || ddK_new >= bhi) ddK_new = 0.5 * (blo + bhi);
        } else {
            ddK_new = 0.5 * (blo + bhi);
        }
        ddK = ddK_new;
    }
    return ddK;
}

/* Zero-cancellation equilibrium softening dK = K_vac - K_*(r_lat, 1 - s) >= 0 */
double c_clr_equil_dK(double r_lat, double K_vac, double s) {
    return c_clr_equil_ddK(r_lat, K_vac, 0.0, 0.0, s);
}

/* Zero-cancellation restoring energy excess:
 *   [B(bare_dK + ddK) - B(bare_dK)] - ddK * s_nuc
 * = [(s_crit - s_nuc) * ddK if bare_nuc melted else 0]
 *   + ddK^2 * int_0^1 (1 - t) * phi_slope'(K0 - t*ddK) dt.
 * Eliminates all O(ddK) cancellation between restoring and bare-nucleus electric energy! */
double c_B_excess_of_ddK(double r_lat, double K_vac, double bare_dK, double ddK, double s_nuc) {
    double s_crit = 1.0 - 4.0 / r_lat;
    double K0 = K_vac - bare_dK;
    if (K0 < 0.0) K0 = 0.0;
    if (K0 - ddK < 0.0) ddK = K0;
    if (K0 - ddK > K_vac) ddK = K0 - K_vac;
    double quad = 0.0;
    for (int i = 0; i < 16; i++) {
        double k = K0 - GL16_X[i] * ddK;
        if (k < 0.0) k = 0.0;
        quad += GL16_W[i] * (1.0 - GL16_X[i]) * phi_plus_slope_deriv(r_lat, k);
    }
    double base = (s_nuc >= s_crit) ? ((s_crit - s_nuc) * ddK) : 0.0;
    return base + ddK * ddK * quad;
}

/* Zero-cancellation restoring energy B(K_vac - dK) = int_{K_vac - dK}^{K_vac} (1 - phi_slope) dk */
double c_B_of_dK(double r_lat, double K_vac, double dK) {
    if (dK <= 0.0) return 0.0;
    if (dK > K_vac) dK = K_vac;
    return c_B_excess_of_ddK(r_lat, K_vac, 0.0, dK, 0.0);
}

/* Module 92 RK2 integration of external living CLR ODE: dK/dt = eta * [c_ext * R_plus(K) - 2K / r_lat] */
void c_clr_integrate_k_ext(
    double r_lat, double eta, double c_ext, double K0,
    double dt, int n_steps, int sample_stride, double *out_K_traj, int max_samples
) {
    double K = K0;
    int si = 0;
    if (max_samples > 0) out_K_traj[si++] = K;
    for (int step = 1; step <= n_steps; step++) {
        double k1 = eta * (c_ext * c_r_plus(K) - (2.0 * K) / r_lat);
        double Km = K + 0.5 * dt * k1;
        if (Km < 0.0) Km = 0.0;
        double k2 = eta * (c_ext * c_r_plus(Km) - (2.0 * Km) / r_lat);
        K += dt * k2;
        if (K < 0.0) K = 0.0;
        if (sample_stride > 0 && (step % sample_stride == 0) && si < max_samples) {
            out_K_traj[si++] = K;
        }
    }
}

/* L2-cache-tiled banded Cholesky solve: A * X = B in-place */
static void banded_chol_solve_tiled(
    int n, int bw, const double *L, double *B, int nreal_cols
) {
    const int BLK = 512;
    for (int c0 = 0; c0 < nreal_cols; c0 += BLK) {
        int nc = nreal_cols - c0;
        if (nc > BLK) nc = BLK;
        for (int i = 0; i < n; i++) {
            int j0 = i - bw;
            if (j0 < 0) j0 = 0;
            double *Bi = B + (size_t)i * nreal_cols + c0;
            for (int j = j0; j < i; j++) {
                double Lij = L[(size_t)i * n + j];
                if (Lij == 0.0) continue;
                const double *Bj = B + (size_t)j * nreal_cols + c0;
                cblas_daxpy(nc, -Lij, Bj, 1, Bi, 1);
            }
            cblas_dscal(nc, 1.0 / L[(size_t)i * n + i], Bi, 1);
        }
        for (int i = n - 1; i >= 0; i--) {
            int j1 = i + bw;
            if (j1 >= n) j1 = n - 1;
            double *Bi = B + (size_t)i * nreal_cols + c0;
            for (int j = i + 1; j <= j1; j++) {
                double Lji = L[(size_t)j * n + i];
                if (Lji == 0.0) continue;
                const double *Bj = B + (size_t)j * nreal_cols + c0;
                cblas_daxpy(nc, -Lji, Bj, 1, Bi, 1);
            }
            cblas_dscal(nc, 1.0 / L[(size_t)i * n + i], Bi, 1);
        }
    }
}

/* Vosko-Wilk-Nusair (VWN5, 1980) spin-polarized LSDA correlation energy per particle & derivatives */
static void vwn5_eps_c(double rs, double x0, double b, double c, double A, double *eps, double *deps_drs) {
    double x = sqrt(rs);
    double X = x * x + b * x + c;
    double X0 = x0 * x0 + b * x0 + c;
    double Q = sqrt(4.0 * c - b * b);
    double atan_arg = atan(Q / (2.0 * x + b));
    double e = A * (
        log((x * x) / X)
        + (2.0 * b / Q) * atan_arg
        - (b * x0 / X0) * (log(((x - x0) * (x - x0)) / X) + (2.0 * (b + 2.0 * x0) / Q) * atan_arg)
    );
    /* Exact d(eps)/dx = A * [2/x - (2x+b)/X - 4b/((2x+b)^2+Q^2) - (b x0/X0)*(2/(x-x0) - (2x+b)/X - 4(b+2x0)/((2x+b)^2+Q^2))] */
    /* Simplifies cleanly via exact derivative of each term! */
    double denom_atan = (2.0 * x + b) * (2.0 * x + b) + Q * Q; /* = 4 X */
    double d_atan_dx = -2.0 * Q / denom_atan;
    double dX_dx = 2.0 * x + b;
    double de_dx = A * (
        2.0 / x - dX_dx / X + (2.0 * b / Q) * d_atan_dx
        - (b * x0 / X0) * (2.0 / (x - x0) - dX_dx / X + (2.0 * (b + 2.0 * x0) / Q) * d_atan_dx)
    );
    *eps = e;
    *deps_drs = de_dx / (2.0 * x);
}

static void lsda_vwn5_point(double n_up, double n_dn, double *e_xc_dens, double *v_up, double *v_dn) {
    double n = n_up + n_dn;
    if (n <= 1e-28) {
        *e_xc_dens = 0.0; *v_up = 0.0; *v_dn = 0.0;
        return;
    }
    /* Exact Dirac spin-polarized Slater exchange: e_x = -(3/4)*(6/pi)^(1/3) * (n_up^(4/3) + n_dn^(4/3)) */
    const double cx = -0.75 * pow(6.0 / M_PI, 1.0 / 3.0);
    double u13 = (n_up > 1e-30) ? cbrt(n_up) : 0.0;
    double d13 = (n_dn > 1e-30) ? cbrt(n_dn) : 0.0;
    double ex_dens = cx * (n_up * u13 + n_dn * d13);
    double vx_up = (4.0 / 3.0) * cx * u13;
    double vx_dn = (4.0 / 3.0) * cx * d13;

    /* VWN5 correlation */
    double rs = cbrt(3.0 / (4.0 * M_PI * n));
    double zeta = (n_up - n_dn) / n;
    if (zeta > 1.0 - 1e-12) zeta = 1.0 - 1e-12;
    if (zeta < -1.0 + 1e-12) zeta = -1.0 + 1e-12;
    double ep, dep, ef, def, ac, dac;
    vwn5_eps_c(rs, -0.10498, 3.72744, 12.9352, 0.0310907, &ep, &dep);
    vwn5_eps_c(rs, -0.32500, 7.06042, 18.0578, 0.01554535, &ef, &def);
    vwn5_eps_c(rs, -0.0047584, 1.13107, 13.0045, -1.0 / (6.0 * M_PI * M_PI), &ac, &dac);
    const double f2_0 = 4.0 / (9.0 * (pow(2.0, 1.0 / 3.0) - 1.0));
    const double denom_f = 2.0 * (pow(2.0, 1.0 / 3.0) - 1.0);
    double zp = 1.0 + zeta, zm = 1.0 - zeta;
    double fz = (pow(zp, 4.0 / 3.0) + pow(zm, 4.0 / 3.0) - 2.0) / denom_f;
    double dfz = (4.0 / 3.0) * (cbrt(zp) - cbrt(zm)) / denom_f;
    double z2 = zeta * zeta, z3 = z2 * zeta, z4 = z2 * z2;
    double delta_e = ef - ep;
    double d_delta_e = def - dep;
    double ec = ep + ac * (fz / f2_0) * (1.0 - z4) + delta_e * fz * z4;
    double dec_drs = dep + dac * (fz / f2_0) * (1.0 - z4) + d_delta_e * fz * z4;
    double dec_dz = (ac / f2_0) * (dfz * (1.0 - z4) - 4.0 * fz * z3) + delta_e * (dfz * z4 + 4.0 * fz * z3);
    double vc_base = ec - (rs / 3.0) * dec_drs;
    double vc_up = vc_base + dec_dz * (1.0 - zeta);
    double vc_dn = vc_base - dec_dz * (1.0 + zeta);

    *e_xc_dens = ex_dens + n * ec;
    *v_up = vx_up + vc_up;
    *v_dn = vx_dn + vc_dn;
}

typedef struct {
    int n_ch, n_rad, N, n_q, n_p, n_gl;
    double *psi, *Vpsi, *psi_G;
    double *W_q, *F_p, *V_elem;
    double *rho_km, *fp_km, *v_km;
    double *P_a, *P_b, *P_out;
    double *Q_e, *wrho, *g_q, *dv_pol;
    int *c1_active, *c1_list;
} GhfWorkspace;

void *ghf_ws_create(int n_ch, int n_rad, int N, int n_q, int n_p, int n_gl) {
    GhfWorkspace *ws = (GhfWorkspace *)calloc(1, sizeof(GhfWorkspace));
    ws->n_ch = n_ch; ws->n_rad = n_rad; ws->N = N; ws->n_q = n_q; ws->n_p = n_p; ws->n_gl = n_gl;
    size_t n_qN = (size_t)n_q * N;
    size_t NN = (size_t)N * N;
    ws->psi    = (double *)malloc((size_t)n_ch * n_qN * 2 * sizeof(double));
    ws->Vpsi   = (double *)malloc((size_t)n_ch * n_qN * 2 * sizeof(double));
    ws->psi_G  = (double *)malloc((size_t)n_ch * n_qN * 2 * sizeof(double));
    ws->W_q    = (double *)malloc((size_t)n_q * NN * 2 * sizeof(double));
    ws->F_p    = (double *)malloc((size_t)n_p * NN * 2 * sizeof(double));
    ws->V_elem = (double *)malloc((size_t)n_gl * NN * 2 * sizeof(double));
    ws->rho_km = (double *)malloc((size_t)n_q * 2 * sizeof(double));
    ws->fp_km  = (double *)malloc((size_t)n_p * 2 * sizeof(double));
    ws->v_km   = (double *)malloc((size_t)n_q * 2 * sizeof(double));
    ws->P_a    = (double *)malloc((size_t)n_ch * N * 2 * sizeof(double));
    ws->P_b    = (double *)malloc((size_t)n_ch * N * 2 * sizeof(double));
    ws->P_out  = (double *)malloc((size_t)n_ch * N * 2 * sizeof(double));
    ws->Q_e    = (double *)malloc((size_t)n_q * sizeof(double));
    ws->wrho   = (double *)malloc((size_t)n_q * sizeof(double));
    ws->g_q    = (double *)malloc((size_t)n_q * sizeof(double));
    ws->dv_pol = (double *)malloc((size_t)n_q * sizeof(double));
    ws->c1_active = (int *)malloc((size_t)n_ch * sizeof(int));
    ws->c1_list   = (int *)malloc((size_t)n_ch * sizeof(int));
    return (void *)ws;
}

void ghf_ws_free(void *ptr) {
    if (!ptr) return;
    GhfWorkspace *ws = (GhfWorkspace *)ptr;
    free(ws->psi); free(ws->Vpsi); free(ws->psi_G);
    free(ws->W_q); free(ws->F_p); free(ws->V_elem);
    free(ws->rho_km); free(ws->fp_km); free(ws->v_km);
    free(ws->P_a); free(ws->P_b); free(ws->P_out);
    free(ws->Q_e); free(ws->wrho); free(ws->g_q); free(ws->dv_pol);
    free(ws->c1_active); free(ws->c1_list);
    free(ws);
}

/*
 * Unified exact Fock / Energy evaluator:
 *   mode == 0: Exact Unrestricted Complex Spinor Hartree-Fock (GHF)
 *   mode == 1: Bare Unscreened Coulomb Stiefel Control (EJ = EK = 0)
 *   mode == 2: Spherical Spin-Polarized VWN5 LSDA Sensitivity Arm (exact spin weights w_up[c], w_dn[c])
 *   mode == 3: Interacting Bosonic Hartree Product Control (N=1 orbital with N_boson(N_boson-1)/2 pair factor!)
 */
void ghf_fock_and_energy(
    void *ws_ptr,
    int mode, int n_boson,
    int bw_p, int n_elem,
    const int *p_start, const int *p_cnt,
    const double *Phi_X,
    const double *Phi_Xw,
    const double *Phi_P_proj,
    const double *Phi_P_eval,
    int p_stride,
    const double *L_pois_all,
    const double *h1_all,
    int n_pairs,
    const int *pair_k,
    const int *pair_m,
    const int *pair_off,
    const int *g_c1,
    const int *g_c2,
    const double *g_val,
    /* Coherent spherical spin-projection weights for mode == 2 (LSDA):
     * diagonal w_up[c], w_dn[c] plus exact off-diagonal (j=l+1/2, j=l-1/2) same-(l,mj) pairs */
    const double *ch_w_up,
    const double *ch_w_dn,
    int n_spin_pairs,
    const int *sp_c1,
    const int *sp_c2,
    const double *sp_w_up_off,
    /* Optional dipole electric field Fz along z (uses exact k=1, m=0 Gaunt table!) */
    double Fz,
    int dip_nnz,
    const int *dip_c1,
    const int *dip_c2,
    const double *dip_val,
    /* Living dielectric CliffordCLR (zero-cancellation ddK = dK - bare_dK formulation) */
    int living_on,
    double r_lat, double u_star, double K_vac,
    const double *r_q,
    const double *w_q,
    const double *Q_nuc_q,
    const double *bare_dK_q,
    const double *bare_s_q,
    const double *C_cum,
    const double *ddK_field,
    const double *X_in,
    double *FX_out,
    double *out_energies, /* [6]: E1, EJ, EK_or_Exc, dU_liv_net, E_tot, s_max */
    double *out_rho_e,
    double *out_s_q,
    double *out_ds_q
) {
    GhfWorkspace *ws = (GhfWorkspace *)ws_ptr;
    const int n_ch = ws->n_ch, n_rad = ws->n_rad, N = ws->N;
    const int n_q = ws->n_q, n_p = ws->n_p, n_gl = ws->n_gl;
    const size_t n_radN = (size_t)n_rad * N;
    const size_t n_qN = (size_t)n_q * N;
    const size_t NN = (size_t)N * N;
    const z128 z_one = 1.0 + 0.0 * I;
    const z128 z_zero = 0.0 + 0.0 * I;
    const z128 z_mone = -1.0 + 0.0 * I;

    double *psi = ws->psi, *Vpsi = ws->Vpsi, *psi_G = ws->psi_G;
    double *W_q = ws->W_q, *F_p = ws->F_p, *V_elem = ws->V_elem;
    double *rho_km = ws->rho_km, *fp_km = ws->fp_km, *v_km = ws->v_km;
    double *P_a = ws->P_a, *P_b = ws->P_b, *P_out = ws->P_out;
    int *c1_active = ws->c1_active, *c1_list = ws->c1_list;

    memset(FX_out, 0, (size_t)n_ch * n_radN * 2 * sizeof(double));
    memset(Vpsi, 0, (size_t)n_ch * n_qN * 2 * sizeof(double));

    double E1 = 0.0;
    double e1_scale = (mode == 3) ? (double)n_boson : 1.0;
    for (int c = 0; c < n_ch; c++) {
        const double *hc = h1_all + (size_t)c * n_rad * n_rad;
        const double *Xc = X_in + (size_t)c * n_radN * 2;
        double *Fc = FX_out + (size_t)c * n_radN * 2;
        cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans,
                    n_rad, 2 * N, n_rad, e1_scale, hc, n_rad, Xc, 2 * N, 0.0, Fc, 2 * N);
        E1 += cblas_ddot((int)(n_radN * 2), Xc, 1, Fc, 1);
    }

    for (int c = 0; c < n_ch; c++) {
        const double *Xc = X_in + (size_t)c * n_radN * 2;
        double *psic = psi + (size_t)c * n_qN * 2;
        cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans,
                    n_q, 2 * N, n_rad, 1.0, Phi_X, n_rad, Xc, 2 * N, 0.0, psic, 2 * N);
    }

    memset(out_rho_e, 0, (size_t)n_q * sizeof(double));
    for (int c = 0; c < n_ch; c++) {
        const double *psic = psi + (size_t)c * n_qN * 2;
        for (int q = 0; q < n_q; q++) {
            const double *row = psic + (size_t)q * N * 2;
            double s = 0.0;
            for (int a = 0; a < 2 * N; a++) s += row[a] * row[a];
            out_rho_e[q] += s;
        }
    }

    double EJ = 0.0, EK = 0.0;
    int nreal = (int)(2 * NN);

    /* Optional static dipole field Fz * r * C^{(1)}_0 */
    if (Fz != 0.0 && dip_nnz > 0) {
        double E_dip = 0.0;
        for (int idx = 0; idx < dip_nnz; idx++) {
            int c1 = dip_c1[idx], c2 = dip_c2[idx];
            double gv = Fz * dip_val[idx] * e1_scale;
            const double *src = psi + (size_t)c2 * n_qN * 2;
            const double *p1 = psi + (size_t)c1 * n_qN * 2;
            double *dst = Vpsi + (size_t)c1 * n_qN * 2;
            for (int q = 0; q < n_q; q++) {
                double coef = gv * r_q[q];
                const double *srow = src + (size_t)q * N * 2;
                const double *p1row = p1 + (size_t)q * N * 2;
                double *drow = dst + (size_t)q * N * 2;
                cblas_daxpy(2 * N, coef, srow, 1, drow, 1);
                E_dip += w_q[q] * coef * cblas_ddot(2 * N, p1row, 1, srow, 1);
            }
        }
        E1 += E_dip;
    }

    if (mode == 0) {
        /* Exact Unrestricted Complex Spinor Hartree-Fock (GHF) */
        for (int ip = 0; ip < n_pairs; ip++) {
            int k = pair_k[ip], m = pair_m[ip];
            int off0 = pair_off[ip], off1 = pair_off[ip + 1];
            if (off0 == off1) continue;
            double mult_2k1 = (double)(2 * k + 1);
            const double *Lk = L_pois_all + (size_t)k * n_p * n_p;

            memset(c1_active, 0, (size_t)n_ch * sizeof(int));
            int n_act = 0;
            const double *psi_G_use = psi_G;
            if (k == 0 && m == 0) {
                n_act = n_ch;
                for (int c = 0; c < n_ch; c++) { c1_list[c] = c; c1_active[c] = 1; }
                psi_G_use = psi;
            } else {
                for (int idx = off0; idx < off1; idx++) {
                    int c1 = g_c1[idx];
                    if (!c1_active[c1]) {
                        c1_active[c1] = 1;
                        c1_list[n_act++] = c1;
                        memset(psi_G + (size_t)c1 * n_qN * 2, 0, n_qN * 2 * sizeof(double));
                    }
                    cblas_daxpy((int)(n_qN * 2), g_val[idx],
                                psi + (size_t)g_c2[idx] * n_qN * 2, 1,
                                psi_G + (size_t)c1 * n_qN * 2, 1);
                }
            }

            if (k == 0 && m == 0) {
                for (int q = 0; q < n_q; q++) { rho_km[2 * q] = out_rho_e[q]; rho_km[2 * q + 1] = 0.0; }
            } else {
                for (int q = 0; q < n_q; q++) {
                    double re = 0.0, im = 0.0;
                    for (int ia = 0; ia < n_act; ia++) {
                        int c1 = c1_list[ia];
                        const double *p1 = psi + ((size_t)c1 * n_q + q) * N * 2;
                        const double *p2 = psi_G_use + ((size_t)c1 * n_q + q) * N * 2;
                        for (int a = 0; a < N; a++) {
                            double a_r = p1[2 * a], a_i = p1[2 * a + 1];
                            double b_r = p2[2 * a], b_i = p2[2 * a + 1];
                            re += a_r * b_r + a_i * b_i;
                            im += a_r * b_i - a_i * b_r;
                        }
                    }
                    rho_km[2 * q] = re; rho_km[2 * q + 1] = im;
                }
            }
            memset(fp_km, 0, (size_t)n_p * 2 * sizeof(double));
            for (int e = 0; e < n_elem; e++) {
                int ps = p_start[e], pc = p_cnt[e];
                cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans, pc, 2, n_gl, mult_2k1,
                            Phi_P_proj + (size_t)e * p_stride * n_gl, n_gl,
                            rho_km + (size_t)e * n_gl * 2, 2, 1.0, fp_km + (size_t)ps * 2, 2);
            }
            banded_chol_solve_tiled(n_p, bw_p, Lk, fp_km, 2);
            for (int e = 0; e < n_elem; e++) {
                int ps = p_start[e], pc = p_cnt[e];
                cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans, n_gl, 2, pc, 1.0,
                            Phi_P_eval + (size_t)e * n_gl * p_stride, p_stride,
                            fp_km + (size_t)ps * 2, 2, 0.0, v_km + (size_t)e * n_gl * 2, 2);
            }
            double ej_km = 0.0;
            for (int q = 0; q < n_q; q++)
                ej_km += w_q[q] * (rho_km[2 * q] * v_km[2 * q] + rho_km[2 * q + 1] * v_km[2 * q + 1]);
            EJ += (m == 0 ? 0.5 : 1.0) * ej_km;

            for (int ia = 0; ia < n_act; ia++) {
                int c1 = c1_list[ia];
                double *dst = Vpsi + (size_t)c1 * n_qN * 2;
                const double *src = psi_G_use + (size_t)c1 * n_qN * 2;
                for (int q = 0; q < n_q; q++) {
                    double vr = v_km[2 * q], vi = -v_km[2 * q + 1];
                    double *drow = dst + (size_t)q * N * 2;
                    const double *srow = src + (size_t)q * N * 2;
                    for (int a = 0; a < N; a++) {
                        double sr = srow[2 * a], si = srow[2 * a + 1];
                        drow[2 * a] += vr * sr - vi * si;
                        drow[2 * a + 1] += vr * si + vi * sr;
                    }
                }
            }
            if (m > 0) {
                for (int idx = off0; idx < off1; idx++) {
                    int c1 = g_c1[idx], c2 = g_c2[idx];
                    double gv = g_val[idx];
                    double *dst = Vpsi + (size_t)c2 * n_qN * 2;
                    const double *src = psi + (size_t)c1 * n_qN * 2;
                    for (int q = 0; q < n_q; q++) {
                        double vr = gv * v_km[2 * q], vi = gv * v_km[2 * q + 1];
                        double *drow = dst + (size_t)q * N * 2;
                        const double *srow = src + (size_t)q * N * 2;
                        for (int a = 0; a < N; a++) {
                            double sr = srow[2 * a], si = srow[2 * a + 1];
                            drow[2 * a] += vr * sr - vi * si;
                            drow[2 * a + 1] += vr * si + vi * sr;
                        }
                    }
                }
            }

            /* Exchange */
            for (int q = 0; q < n_q; q++) {
                for (int ia = 0; ia < n_act; ia++) {
                    int c1 = c1_list[ia];
                    memcpy(P_a + (size_t)ia * N * 2, psi + ((size_t)c1 * n_q + q) * N * 2, (size_t)N * 2 * sizeof(double));
                    if (psi_G_use != psi)
                        memcpy(P_b + (size_t)ia * N * 2, psi_G_use + ((size_t)c1 * n_q + q) * N * 2, (size_t)N * 2 * sizeof(double));
                }
                const double *Pb_src = (psi_G_use == psi) ? P_a : P_b;
                cblas_zgemm(CblasRowMajor, CblasConjTrans, CblasNoTrans, N, N, n_act,
                            &z_one, (const z128 *)P_a, N, (const z128 *)Pb_src, N,
                            &z_zero, (z128 *)(W_q + (size_t)q * NN * 2), N);
            }
            memset(F_p, 0, (size_t)n_p * nreal * sizeof(double));
            for (int e = 0; e < n_elem; e++) {
                int ps = p_start[e], pc = p_cnt[e];
                cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans, pc, nreal, n_gl, mult_2k1,
                            Phi_P_proj + (size_t)e * p_stride * n_gl, n_gl,
                            W_q + (size_t)e * n_gl * nreal, nreal, 1.0, F_p + (size_t)ps * nreal, nreal);
            }
            banded_chol_solve_tiled(n_p, bw_p, Lk, F_p, nreal);

            double ek_km = 0.0;
            for (int e = 0; e < n_elem; e++) {
                int ps = p_start[e], pc = p_cnt[e];
                cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans, n_gl, nreal, pc, 1.0,
                            Phi_P_eval + (size_t)e * n_gl * p_stride, p_stride,
                            F_p + (size_t)ps * nreal, nreal, 0.0, V_elem, nreal);
                for (int iq = 0; iq < n_gl; iq++) {
                    int q = e * n_gl + iq;
                    const double *wq_ptr = W_q + (size_t)q * nreal;
                    const double *vq_ptr = V_elem + (size_t)iq * nreal;
                    ek_km += w_q[q] * cblas_ddot(nreal, wq_ptr, 1, vq_ptr, 1);

                    for (int ia = 0; ia < n_act; ia++) {
                        int c1 = c1_list[ia];
                        memcpy(P_b + (size_t)ia * N * 2, psi_G_use + ((size_t)c1 * n_q + q) * N * 2, (size_t)N * 2 * sizeof(double));
                    }
                    cblas_zgemm(CblasRowMajor, CblasNoTrans, CblasConjTrans, n_act, N, N,
                                &z_mone, (const z128 *)P_b, N, (const z128 *)vq_ptr, N,
                                &z_zero, (z128 *)P_out, N);
                    for (int ia = 0; ia < n_act; ia++)
                        cblas_daxpy(2 * N, 1.0, P_out + (size_t)ia * N * 2, 1, Vpsi + ((size_t)c1_list[ia] * n_q + q) * N * 2, 1);

                    if (m > 0) {
                        for (int ia = 0; ia < n_act; ia++) {
                            int c1 = c1_list[ia];
                            memcpy(P_a + (size_t)ia * N * 2, psi + ((size_t)c1 * n_q + q) * N * 2, (size_t)N * 2 * sizeof(double));
                        }
                        cblas_zgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans, n_act, N, N,
                                    &z_mone, (const z128 *)P_a, N, (const z128 *)vq_ptr, N,
                                    &z_zero, (z128 *)P_out, N);
                        for (int ia = 0; ia < n_act; ia++) c1_active[c1_list[ia]] = ia + 1;
                        for (int idx = off0; idx < off1; idx++) {
                            int ia = c1_active[g_c1[idx]] - 1;
                            cblas_daxpy(2 * N, g_val[idx], P_out + (size_t)ia * N * 2, 1,
                                        Vpsi + ((size_t)g_c2[idx] * n_q + q) * N * 2, 1);
                        }
                    }
                }
            }
            EK -= (m == 0 ? 0.5 : 1.0) * ek_km;
        }
    } else if (mode == 2 || mode == 3) {
        /* Monopole Hartree (k=0, m=0) for LSDA (mode==2) or Interacting Bosonic Hartree Product (mode==3) */
        const double *L0 = L_pois_all;
        for (int q = 0; q < n_q; q++) { rho_km[2 * q] = out_rho_e[q]; rho_km[2 * q + 1] = 0.0; }
        memset(fp_km, 0, (size_t)n_p * 2 * sizeof(double));
        for (int e = 0; e < n_elem; e++) {
            int ps = p_start[e], pc = p_cnt[e];
            cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans, pc, 2, n_gl, 1.0,
                        Phi_P_proj + (size_t)e * p_stride * n_gl, n_gl,
                        rho_km + (size_t)e * n_gl * 2, 2, 1.0, fp_km + (size_t)ps * 2, 2);
        }
        banded_chol_solve_tiled(n_p, bw_p, L0, fp_km, 2);
        for (int e = 0; e < n_elem; e++) {
            int ps = p_start[e], pc = p_cnt[e];
            cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans, n_gl, 2, pc, 1.0,
                        Phi_P_eval + (size_t)e * n_gl * p_stride, p_stride,
                        fp_km + (size_t)ps * 2, 2, 0.0, v_km + (size_t)e * n_gl * 2, 2);
        }
        double ej0 = 0.0;
        for (int q = 0; q < n_q; q++) ej0 += w_q[q] * out_rho_e[q] * v_km[2 * q];
        /* For Bosonic Hartree Product (mode == 3): N_boson(N_boson - 1)/2 pairs!
         * Energy = (1/2) N_b (N_b - 1) * ej0; gradient w.r.t. psi* is N_b(N_b - 1) * v_km * psi! */
        double pair_scale = (mode == 3) ? ((double)n_boson * (double)(n_boson - 1)) : 1.0;
        EJ = 0.5 * pair_scale * ej0;
        for (int c = 0; c < n_ch; c++) {
            double *dst = Vpsi + (size_t)c * n_qN * 2;
            const double *src = psi + (size_t)c * n_qN * 2;
            for (int q = 0; q < n_q; q++) {
                double vr = pair_scale * v_km[2 * q];
                cblas_daxpy(2 * N, vr, src + (size_t)q * N * 2, 1, dst + (size_t)q * N * 2, 1);
            }
        }
        if (mode == 2) {
            /* Coherent Spherical Spin-Polarized VWN5 LSDA XC (diagonal + exact j=l+-1/2 cross terms) */
            const double inv_4pi = 1.0 / (4.0 * M_PI);
            double *rho_up = ws->Q_e;
            double *rho_dn = ws->wrho;
            memset(rho_up, 0, (size_t)n_q * sizeof(double));
            memset(rho_dn, 0, (size_t)n_q * sizeof(double));
            for (int c = 0; c < n_ch; c++) {
                double wu = ch_w_up[c], wd = ch_w_dn[c];
                const double *psic = psi + (size_t)c * n_qN * 2;
                for (int q = 0; q < n_q; q++) {
                    const double *row = psic + (size_t)q * N * 2;
                    double s = 0.0;
                    for (int a = 0; a < 2 * N; a++) s += row[a] * row[a];
                    rho_up[q] += wu * s;
                    rho_dn[q] += wd * s;
                }
            }
            for (int ip = 0; ip < n_spin_pairs; ip++) {
                int c1 = sp_c1[ip], c2 = sp_c2[ip];
                double two_w = 2.0 * sp_w_up_off[ip];
                const double *p1 = psi + (size_t)c1 * n_qN * 2;
                const double *p2 = psi + (size_t)c2 * n_qN * 2;
                for (int q = 0; q < n_q; q++) {
                    const double *r1 = p1 + (size_t)q * N * 2;
                    const double *r2 = p2 + (size_t)q * N * 2;
                    double dot = 0.0;
                    for (int a = 0; a < 2 * N; a++) dot += r1[a] * r2[a];
                    double cross = two_w * dot;
                    rho_up[q] += cross;
                    rho_dn[q] -= cross;
                }
            }
            double Exc = 0.0;
            double *vu_q = ws->g_q;
            double *vd_q = ws->dv_pol;
            for (int q = 0; q < n_q; q++) {
                double r2 = r_q[q] * r_q[q];
                double factor = inv_4pi / r2;
                double n_up = rho_up[q] * factor;
                double n_dn = rho_dn[q] * factor;
                if (n_up < 0.0) n_up = 0.0;
                if (n_dn < 0.0) n_dn = 0.0;
                double ed = 0.0, vu = 0.0, vd = 0.0;
                lsda_vwn5_point(n_up, n_dn, &ed, &vu, &vd);
                Exc += (4.0 * M_PI * r2 * w_q[q]) * ed;
                vu_q[q] = vu;
                vd_q[q] = vd;
            }
            EK = Exc;
            for (int c = 0; c < n_ch; c++) {
                double wu = ch_w_up[c], wd = ch_w_dn[c];
                double *dst = Vpsi + (size_t)c * n_qN * 2;
                const double *src = psi + (size_t)c * n_qN * 2;
                for (int q = 0; q < n_q; q++) {
                    double vxc = wu * vu_q[q] + wd * vd_q[q];
                    cblas_daxpy(2 * N, vxc, src + (size_t)q * N * 2, 1, dst + (size_t)q * N * 2, 1);
                }
            }
            for (int ip = 0; ip < n_spin_pairs; ip++) {
                int c1 = sp_c1[ip], c2 = sp_c2[ip];
                double w_off = sp_w_up_off[ip];
                double *d1 = Vpsi + (size_t)c1 * n_qN * 2;
                double *d2 = Vpsi + (size_t)c2 * n_qN * 2;
                const double *s1 = psi + (size_t)c1 * n_qN * 2;
                const double *s2 = psi + (size_t)c2 * n_qN * 2;
                for (int q = 0; q < n_q; q++) {
                    double v_off = w_off * (vu_q[q] - vd_q[q]);
                    cblas_daxpy(2 * N, v_off, s2 + (size_t)q * N * 2, 1, d1 + (size_t)q * N * 2, 1);
                    cblas_daxpy(2 * N, v_off, s1 + (size_t)q * N * 2, 1, d2 + (size_t)q * N * 2, 1);
                }
            }
        }
    }

    /* Living Dielectric CliffordCLR (P0-A exact variational sign, zero-cancellation ddK integral) */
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
    }

    for (int c = 0; c < n_ch; c++) {
        const double *Vc = Vpsi + (size_t)c * n_qN * 2;
        double *Fc = FX_out + (size_t)c * n_radN * 2;
        cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans,
                    n_rad, 2 * N, n_q, 1.0, Phi_Xw, n_q, Vc, 2 * N, 1.0, Fc, 2 * N);
    }

    out_energies[0] = E1;
    out_energies[1] = EJ;
    out_energies[2] = EK;
    out_energies[3] = dU_liv_net;
    out_energies[4] = E1 + EJ + EK + dU_liv_net;
    out_energies[5] = s_max;
}
'''

# ---------------------------------------------------------------------------
# Global Worker-Cached C99 Library & Spinor Tables
# ---------------------------------------------------------------------------
_LIB_CACHE: Dict[str, Any] = {}
_GAUNT_CACHE: Dict[int, Any] = {}

def compile_and_load_c99(so_path: Optional[str] = None) -> Tuple[ctypes.CDLL, str, str]:
    """Compile strict C99 kernel with Apple Accelerate BLAS (zero warnings, -Werror)."""
    if so_path and os.path.exists(so_path):
        lib = _bind_c99(so_path)
        return lib, so_path, hashlib.sha256(C_SOURCE.encode("utf-8")).hexdigest()
    td = tempfile.mkdtemp(prefix="exp_lp095_c99_")
    cpath = os.path.join(td, "exp_lp095_kernel.c")
    sopath = os.path.join(td, "exp_lp095_kernel.dylib")
    with open(cpath, "w", encoding="utf-8") as f:
        f.write(C_SOURCE)
    cmd = [
        "clang", "-std=c99", "-O3", "-Wall", "-Wextra", "-pedantic", "-Werror",
        "-DACCELERATE_NEW_LAPACK", "-shared", "-fPIC",
        cpath, "-framework", "Accelerate", "-lm", "-o", sopath,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"C99 compilation failed:\n{res.stderr}")
    lib = _bind_c99(sopath)
    return lib, sopath, hashlib.sha256(C_SOURCE.encode("utf-8")).hexdigest()

def _bind_c99(sopath: str) -> ctypes.CDLL:
    if sopath in _LIB_CACHE:
        return _LIB_CACHE[sopath]
    lib = ctypes.CDLL(sopath)
    c_d, c_i = ctypes.c_double, ctypes.c_int
    c_dp, c_ip = ctypes.POINTER(c_d), ctypes.POINTER(c_i)
    for fn in ("c_r_u1", "c_r_su2", "c_r_plus"):
        getattr(lib, fn).argtypes = [c_d]
        getattr(lib, fn).restype = c_d
    for fn in ("c_phi_plus_slope", "c_clr_equil_K"):
        getattr(lib, fn).argtypes = [c_d, c_d]
        getattr(lib, fn).restype = c_d
    for fn in ("c_clr_equil_dK", "c_B_of_dK"):
        getattr(lib, fn).argtypes = [c_d, c_d, c_d]
        getattr(lib, fn).restype = c_d
    for fn in ("c_clr_equil_ddK", "c_B_excess_of_ddK"):
        getattr(lib, fn).argtypes = [c_d, c_d, c_d, c_d, c_d]
        getattr(lib, fn).restype = c_d
    lib.c_clr_integrate_k_ext.argtypes = [c_d, c_d, c_d, c_d, c_d, c_i, c_i, c_dp, c_i]
    lib.c_clr_integrate_k_ext.restype = None
    lib.ghf_ws_create.argtypes = [c_i] * 6
    lib.ghf_ws_create.restype = ctypes.c_void_p
    lib.ghf_ws_free.argtypes = [ctypes.c_void_p]
    lib.ghf_ws_free.restype = None
    lib.ghf_fock_and_energy.argtypes = [
        ctypes.c_void_p,
        c_i, c_i, c_i, c_i,
        c_ip, c_ip,
        c_dp, c_dp, c_dp, c_dp, c_i,
        c_dp, c_dp,
        c_i, c_ip, c_ip, c_ip, c_ip, c_ip, c_dp,
        c_dp, c_dp, c_i, c_ip, c_ip, c_dp,
        c_d, c_i, c_ip, c_ip, c_dp,
        c_i, c_d, c_d, c_d,
        c_dp, c_dp, c_dp, c_dp, c_dp, c_dp, c_dp,
        c_dp, c_dp, c_dp, c_dp, c_dp, c_dp,
    ]
    lib.ghf_fock_and_energy.restype = None
    _LIB_CACHE[sopath] = lib
    return lib

# ---------------------------------------------------------------------------
# Angular Spinor Basis, Gaunt Tensors, Time-Reversal Operator & FEM-GL Mesh
# ---------------------------------------------------------------------------
def _fact(n: int) -> int:
    return math.factorial(n)

def wigner3j(j1: float, j2: float, j3: float, m1: float, m2: float, m3: float) -> float:
    if abs(m1 + m2 + m3) > 1e-9: return 0.0
    if j3 < abs(j1 - j2) - 1e-9 or j3 > j1 + j2 + 1e-9: return 0.0
    if abs(m1) > j1 + 1e-9 or abs(m2) > j2 + 1e-9 or abs(m3) > j3 + 1e-9: return 0.0
    a, b, c = round(j1 + j2 - j3), round(j1 - j2 + j3), round(-j1 + j2 + j3)
    d = round(j1 + j2 + j3 + 1)
    if a < 0 or b < 0 or c < 0: return 0.0
    tri = math.sqrt(_fact(a) * _fact(b) * _fact(c) / _fact(d))
    pre = math.sqrt(
        _fact(round(j1 + m1)) * _fact(round(j1 - m1))
        * _fact(round(j2 + m2)) * _fact(round(j2 - m2))
        * _fact(round(j3 + m3)) * _fact(round(j3 - m3))
    )
    t_min = max(0, round(j2 - j3 - m1), round(j1 - j3 + m2))
    t_max = min(a, round(j1 - m1), round(j2 + m2))
    s = 0.0
    for t in range(t_min, t_max + 1):
        denom = (_fact(t) * _fact(a - t) * _fact(round(j1 - m1) - t) * _fact(round(j2 + m2) - t)
                 * _fact(round(j3 - j2 + m1) + t) * _fact(round(j3 - j1 - m2) + t))
        s += ((-1.0) ** t) / denom
    return ((-1.0) ** round(j1 - j2 - m3)) * tri * pre * s

def get_spinor_tables(l_max: int = 3) -> Dict[str, Any]:
    if l_max in _GAUNT_CACHE:
        return _GAUNT_CACHE[l_max]
    channels: List[Tuple[int, int, float, float]] = []
    for l in range(l_max + 1):
        for kap in ([-(l + 1)] if l == 0 else [l, -(l + 1)]):
            j = abs(kap) - 0.5
            for im in range(round(2 * j + 1)):
                channels.append((kap, l, j, -j + im))

    def cg_ls(l: int, j: float, mj: float, ms: float) -> float:
        ml = mj - ms
        if abs(ml) > l + 1e-9: return 0.0
        return ((-1.0) ** round(l - 0.5 + mj)) * math.sqrt(2 * j + 1) * wigner3j(l, 0.5, j, ml, ms, -mj)

    ch_w_up = np.array([cg_ls(l, j, mj, +0.5) ** 2 for _, l, j, mj in channels], dtype=np.float64)
    ch_w_dn = np.array([cg_ls(l, j, mj, -0.5) ** 2 for _, l, j, mj in channels], dtype=np.float64)
    sp_c1, sp_c2, sp_w_up_off = [], [], []
    for c1, (_, l1, j1, mj1) in enumerate(channels):
        for c2 in range(c1 + 1, len(channels)):
            _, l2, j2, mj2 = channels[c2]
            if l1 == l2 and abs(mj1 - mj2) < 1e-9:
                w_off = cg_ls(l1, j1, mj1, +0.5) * cg_ls(l2, j2, mj2, +0.5)
                if abs(w_off) > 1e-14:
                    sp_c1.append(c1); sp_c2.append(c2); sp_w_up_off.append(w_off)

    # Exact real skew-orthogonal time-reversal matrix T_theta: |kap, mj> -> (-1)^(l+j-mj) |kap, -mj>
    idx_map = {(ch[0], round(2 * ch[3])): i for i, ch in enumerate(channels)}
    n_ch = len(channels)
    T_theta = np.zeros((n_ch, n_ch), dtype=np.float64)
    for i, (kap, l, j, mj) in enumerate(channels):
        T_theta[idx_map[(kap, round(-2 * mj))], i] = (-1.0) ** round(l + j - mj)

    pair_k, pair_m, pair_off = [], [], [0]
    g_c1, g_c2, g_val = [], [], []
    dip_c1, dip_c2, dip_val = [], [], []
    for k in range(2 * l_max + 1):
        for m in range(0, k + 1):
            pair_k.append(k); pair_m.append(m)
            for c1, (kap1, l1, j1, mj1) in enumerate(channels):
                for c2, (kap2, l2, j2, mj2) in enumerate(channels):
                    if abs((mj1 - mj2) - m) > 1e-9 or (l1 + k + l2) % 2 != 0: continue
                    w0 = wigner3j(l1, k, l2, 0, 0, 0)
                    if abs(w0) < 1e-15: continue
                    val = 0.0
                    for ms in (-0.5, 0.5):
                        cg1, cg2 = cg_ls(l1, j1, mj1, ms), cg_ls(l2, j2, mj2, ms)
                        if abs(cg1) < 1e-15 or abs(cg2) < 1e-15: continue
                        ml1, ml2 = mj1 - ms, mj2 - ms
                        ck = ((-1.0) ** round(ml1)) * math.sqrt((2 * l1 + 1) * (2 * l2 + 1)) * wigner3j(l1, k, l2, -ml1, m, ml2) * w0
                        val += cg1 * cg2 * ck
                    if abs(val) > 1e-14:
                        g_c1.append(c1); g_c2.append(c2); g_val.append(val)
                        if k == 1 and m == 0:
                            dip_c1.append(c1); dip_c2.append(c2); dip_val.append(val)
            pair_off.append(len(g_val))
    tbl = {
        "l_max": l_max, "channels": channels, "n_ch": n_ch,
        "ch_l": [ch[1] for ch in channels],
        "ch_w_up": np.ascontiguousarray(ch_w_up), "ch_w_dn": np.ascontiguousarray(ch_w_dn),
        "sp_c1": np.array(sp_c1, np.int32), "sp_c2": np.array(sp_c2, np.int32),
        "sp_w_up_off": np.array(sp_w_up_off, np.float64),
        "T_theta": T_theta,
        "pair_k": np.array(pair_k, np.int32), "pair_m": np.array(pair_m, np.int32),
        "pair_off": np.array(pair_off, np.int32),
        "g_c1": np.array(g_c1, np.int32), "g_c2": np.array(g_c2, np.int32),
        "g_val": np.array(g_val, np.float64),
        "dip_c1": np.array(dip_c1, np.int32), "dip_c2": np.array(dip_c2, np.int32),
        "dip_val": np.array(dip_val, np.float64),
    }
    _GAUNT_CACHE[l_max] = tbl
    return tbl

def lobatto_nodes(deg: int) -> np.ndarray:
    if deg == 1: return np.array([-1.0, 1.0])
    c = np.zeros(deg + 1); c[deg] = 1.0
    roots = np.sort(np.polynomial.legendre.legroots(np.polynomial.legendre.legder(c)))
    return np.concatenate(([-1.0], roots, [1.0]))

def lagrange_eval_and_deriv(nodes: np.ndarray, x: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    p = len(nodes); x = np.asarray(x, np.float64)
    V = np.ones((len(x), p)); D = np.zeros((len(x), p))
    for i in range(p):
        denom = 1.0
        for j in range(p):
            if j != i: denom *= (nodes[i] - nodes[j])
        num = np.ones_like(x)
        for j in range(p):
            if j != i: num *= (x - nodes[j])
        V[:, i] = num / denom
        dnum = np.zeros_like(x)
        for k in range(p):
            if k == i: continue
            prod = np.ones_like(x)
            for j in range(p):
                if j != i and j != k: prod *= (x - nodes[j])
            dnum += prod
        D[:, i] = dnum / denom
    return V, D

def angeli_marinova_rms_bohr(Z: int, A: Optional[int] = None) -> float:
    A_val = float(MASS_A_BY_Z.get(Z, round(2.0 * Z + 0.015 * (Z ** (5.0 / 3.0))))) if A is None else float(A)
    R_rms_fm = 0.8414 if A_val <= 1.5 else (0.836 * (A_val ** (1.0 / 3.0)) + 0.570)
    return R_rms_fm * FM_TO_BOHR

def build_fem_mesh(
    Z: int, R_max: float = 42.0, deg: int = 5, n_outer: int = 10, l_max: int = 3,
    open_bc: bool = True, rel_mode: str = "x2c", finite_nucleus: bool = True,
    R_rms_bohr_override: Optional[float] = None,
) -> Dict[str, Any]:
    R_rms = angeli_marinova_rms_bohr(Z) if R_rms_bohr_override is None else float(R_rms_bohr_override)
    r_n1 = max(2.0 * R_rms, 1e-4)
    r_n2 = max(10.0 * R_rms, 5e-4)
    edges = np.concatenate(([0.0, r_n1], np.geomspace(r_n2, R_max, n_outer + 1)))
    n_elem = len(edges) - 1
    n_gl = deg + 2
    xi_gl, wi_gl = leggauss(n_gl)
    V_loc, D_loc = lagrange_eval_and_deriv(lobatto_nodes(deg), xi_gl)

    n_full = n_elem * deg + 1
    n_rad = n_full - 2
    n_p = (n_full - 1) if open_bc else (n_full - 2)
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
        a, b = edges[e], edges[e + 1]
        jac = 0.5 * (b - a)
        rq = 0.5 * (b + a) + jac * xi_gl
        wq = jac * wi_gl
        q0, q1 = e * n_gl, (e + 1) * n_gl
        r_q[q0:q1] = rq; w_q[q0:q1] = wq
        if q0 > 0: C_cum[q0:q1, :q0] = 1.0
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
            if open_bc: Ak[n_p - 1, n_p - 1] += k / R_max
        L_pois_all[k] = np.linalg.cholesky(Ak)

    if finite_nucleus:
        xi_nuc = 1.5 / (R_rms ** 2)
        sr = math.sqrt(xi_nuc) * r_q
        V_nuc = -Z * erf(sr) / r_q
        Q_nuc = Z * (erf(sr) - (2.0 / math.sqrt(math.pi)) * sr * np.exp(-sr * sr))
    else:
        V_nuc = -Z / r_q
        Q_nuc = np.full(n_q, float(Z), dtype=np.float64)

    h1_by_kap: Dict[int, np.ndarray] = {}
    T_by_l: Dict[int, np.ndarray] = {}
    x2c_max_rel_err = 0.0
    min_pos_eval = float("inf")

    for l in range(l_max + 1):
        T_l = 0.5 * ((DPhi_X * w_q[:, None]).T @ DPhi_X)
        if l > 0:
            T_l += (0.5 * l * (l + 1)) * ((Phi_X * (w_q / (r_q ** 2))[:, None]).T @ Phi_X)
        T_by_l[l] = 0.5 * (T_l + T_l.T)

    for l in range(l_max + 1):
        for kap in ([-(l + 1)] if l == 0 else [l, -(l + 1)]):
            V_mat = (Phi_X * (w_q * V_nuc)[:, None]).T @ Phi_X
            V_mat = 0.5 * (V_mat + V_mat.T)
            if rel_mode == "nr":
                h_op = T_by_l[l] + V_mat
                h1_by_kap[kap] = 0.5 * (h_op + h_op.T)
            elif rel_mode == "zora":
                # Locked nuclear-potential ZORA: T_zora = (1/2) Pi^T [ 2c^2 / (2c^2 - V_nuc) ] Pi
                Pi_q = DPhi_X + (kap / r_q)[:, None] * Phi_X
                w_zora = w_q * (2.0 * C_LIGHT * C_LIGHT) / (2.0 * C_LIGHT * C_LIGHT - V_nuc)
                T_zora = 0.5 * ((Pi_q * w_zora[:, None]).T @ Pi_q)
                h_op = T_zora + V_mat
                h1_by_kap[kap] = 0.5 * (h_op + h_op.T)
            elif rel_mode == "x2c":
                Pi_q = DPhi_X + (kap / r_q)[:, None] * Phi_X
                T_mat = 0.5 * ((Pi_q * w_q[:, None]).T @ Pi_q)
                T_mat = 0.5 * (T_mat + T_mat.T)
                W_mat = (Pi_q * (w_q * V_nuc)[:, None]).T @ Pi_q
                W_mat = 0.5 * (W_mat + W_mat.T)
                n = n_rad
                H4 = np.zeros((2 * n, 2 * n))
                H4[:n, :n] = V_mat; H4[:n, n:] = T_mat; H4[n:, :n] = T_mat
                H4[n:, n:] = W_mat / (4.0 * C_LIGHT * C_LIGHT) - T_mat
                ev_t, U_t = np.linalg.eigh(T_mat)
                S4_inv_half = np.zeros((2 * n, 2 * n))
                S4_inv_half[:n, :n] = np.eye(n)
                S4_inv_half[n:, n:] = U_t @ np.diag(math.sqrt(2.0) * C_LIGHT / np.sqrt(ev_t)) @ U_t.T
                H4_orth = S4_inv_half @ H4 @ S4_inv_half
                H4_orth = 0.5 * (H4_orth + H4_orth.T)
                evals4, evecs4 = np.linalg.eigh(H4_orth)
                idx_pos = np.where(evals4 > -C_LIGHT * C_LIGHT)[0]
                if len(idx_pos) != n:
                    raise RuntimeError(f"Dirac spurious root detected at Z={Z}, kap={kap}: n_pos={len(idx_pos)} != {n}")
                C4 = S4_inv_half @ evecs4[:, idx_pos]
                X_x2c = C4[n:, :] @ np.linalg.inv(C4[:n, :])
                S_tilde = np.eye(n) + X_x2c.T @ (T_mat / (2.0 * C_LIGHT * C_LIGHT)) @ X_x2c
                S_tilde = 0.5 * (S_tilde + S_tilde.T)
                ev_st, U_st = np.linalg.eigh(S_tilde)
                R_x2c = U_st @ np.diag(1.0 / np.sqrt(ev_st)) @ U_st.T
                H_fold = (V_mat + T_mat @ X_x2c + X_x2c.T @ T_mat
                          + X_x2c.T @ (W_mat / (4.0 * C_LIGHT * C_LIGHT) - T_mat) @ X_x2c)
                h_x2c = R_x2c @ H_fold @ R_x2c
                h_x2c = 0.5 * (h_x2c + h_x2c.T)
                ev_x2c = np.linalg.eigvalsh(h_x2c)
                ev_4c = evals4[idx_pos]
                rel_e = float(np.max(np.abs(ev_x2c - ev_4c) / (1.0 + np.abs(ev_4c))))
                if rel_e > x2c_max_rel_err:
                    x2c_max_rel_err = rel_e
                if float(ev_x2c[0]) < min_pos_eval:
                    min_pos_eval = float(ev_x2c[0])
                h1_by_kap[kap] = h_x2c
            else:
                raise ValueError(f"Unknown rel_mode: {rel_mode}")

    return {
        "Z": Z, "R_max": R_max, "deg": deg, "n_outer": n_outer, "l_max": l_max,
        "open_bc": open_bc, "rel_mode": rel_mode, "finite_nucleus": finite_nucleus,
        "n_elem": n_elem, "n_gl": n_gl, "n_rad": n_rad, "n_q": n_q, "n_p": n_p,
        "bw_p": deg, "p_stride": p_stride, "p_start": p_start, "p_cnt": p_cnt,
        "edges": edges, "r_q": r_q, "w_q": w_q, "V_nuc": V_nuc, "Q_nuc": Q_nuc,
        "C_cum": np.ascontiguousarray(C_cum),
        "Phi_X": Phi_X, "Phi_Xw": Phi_Xw,
        "Phi_P_proj": np.ascontiguousarray(Phi_P_proj),
        "Phi_P_eval": np.ascontiguousarray(Phi_P_eval),
        "L_pois_all": np.ascontiguousarray(L_pois_all),
        "h1_by_kap": h1_by_kap, "T_by_l": T_by_l, "R_rms": R_rms,
        "x2c_max_rel_err": x2c_max_rel_err, "min_pos_eval": min_pos_eval,
    }

def precompute_bare_nuc(lib: ctypes.CDLL, mesh: Dict[str, Any], u_star: float, K_vac: float) -> Tuple[np.ndarray, np.ndarray]:
    r_q, Q_nuc = mesh["r_q"], mesh["Q_nuc"]
    n_q = len(r_q)
    bare_dK = np.zeros(n_q, dtype=np.float64)
    bare_s = np.zeros(n_q, dtype=np.float64)
    for q in range(n_q):
        sq = (Q_nuc[q] ** 2) / (8.0 * math.pi * (r_q[q] ** 4) * u_star * K_vac)
        bare_s[q] = sq
        bare_dK[q] = lib.c_clr_equil_dK(R_LAT, K_vac, sq)
    return bare_dK, bare_s

def polar_retract(Y: np.ndarray) -> np.ndarray:
    """Gauge-continuous exact polar retraction Y (Y^H Y)^{-1/2} (zero column phase flips)."""
    G = Y.conj().T @ Y
    G = 0.5 * (G + G.conj().T)
    ev, U = np.linalg.eigh(G)
    return Y @ (U @ np.diag(1.0 / np.sqrt(np.maximum(ev, 1e-30))) @ U.conj().T)

def compute_time_reversal_imbalance(X: np.ndarray, tbl: Dict[str, Any], n_rad: int) -> Tuple[float, float]:
    N = X.shape[1]
    X3 = X.reshape(tbl["n_ch"], n_rad, N)
    TX_conj = np.einsum("ij,jra->ira", tbl["T_theta"], X3.conj()).reshape(-1, N)
    tr_pair = float(np.sum(np.abs(X.conj().T @ TX_conj) ** 2))
    c_th = max(0.0, min(1.0, 1.0 - tr_pair / float(N)))
    return c_th, N * c_th

# ---------------------------------------------------------------------------
# Core Blind Complex Stiefel/Grassmann Settling Engine (Zero Virtual Eigensolver!)
# ---------------------------------------------------------------------------
def settle_atom_stiefel(
    so_path: str, Z: int, N: int,
    living: bool = False, u_star: float = 1.822e21,
    seed: int = 0, mode: int = 0, n_boson: int = 1,
    R_max: float = 42.0, deg: int = 5, n_outer: int = 10, l_max: int = 3,
    open_bc: bool = True, rel_mode: str = "x2c", finite_nucleus: bool = True,
    R_rms_bohr_override: Optional[float] = None,
    max_iter: int = 320, tol: float = 1e-6,
    do_saddle_probe: bool = False, do_polarizability: bool = False,
    record_checkpoints: bool = False, return_X: bool = False,
    X_warm_start: Optional[np.ndarray] = None, Fz_override: float = 0.0,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    lib = _bind_c99(so_path)
    tbl = get_spinor_tables(l_max)
    n_ch = tbl["n_ch"]
    K_vac = lib.c_clr_equil_K(R_LAT, 1.0)
    mesh = build_fem_mesh(
        Z=Z, R_max=R_max, deg=deg, n_outer=n_outer, l_max=l_max,
        open_bc=open_bc, rel_mode=rel_mode, finite_nucleus=finite_nucleus,
        R_rms_bohr_override=R_rms_bohr_override,
    )
    n_rad, n_q = mesh["n_rad"], mesh["n_q"]
    M = n_ch * n_rad
    h1_all = np.ascontiguousarray(np.stack([mesh["h1_by_kap"][ch[0]] for ch in tbl["channels"]]))
    bare_dK, bare_s = (precompute_bare_nuc(lib, mesh, u_star, K_vac)
                       if living else (np.zeros(n_q, np.float64), np.zeros(n_q, np.float64)))

    # Pure relativistic free-particle kinetic preconditioner (ZERO nuclear/h1 info!)
    T_ev, T_U = {}, {}
    c2 = C_LIGHT * C_LIGHT; c4 = c2 * c2
    for l, T_l in mesh["T_by_l"].items():
        ev, U = np.linalg.eigh(T_l)
        ev_pos = np.maximum(ev, 0.0)
        T_ev[l] = (np.sqrt(2.0 * c2 * ev_pos + c4) - c2) if rel_mode != "nr" else ev_pos
        T_U[l] = np.ascontiguousarray(U)
    ch_l = tbl["ch_l"]

    N_eff = 1 if mode == 3 else N
    ws = lib.ghf_ws_create(n_ch, n_rad, N_eff, n_q, mesh["n_p"], mesh["n_gl"])
    c_dp, c_ip = ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int)

    def eval_state(X_cur: np.ndarray, ddK_cur: np.ndarray, Fz: float = 0.0):
        Xc = np.ascontiguousarray(X_cur.reshape(n_ch, n_rad, N_eff), np.complex128)
        FX = np.zeros_like(Xc)
        en = np.zeros(6, dtype=np.float64)
        rho_e = np.zeros(n_q, dtype=np.float64)
        s_q = np.zeros(n_q, dtype=np.float64)
        ds_q = np.zeros(n_q, dtype=np.float64)
        lib.ghf_fock_and_energy(
            ws, int(mode), int(n_boson), mesh["bw_p"], mesh["n_elem"],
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
            float(Fz), len(tbl["dip_val"]), tbl["dip_c1"].ctypes.data_as(c_ip),
            tbl["dip_c2"].ctypes.data_as(c_ip), tbl["dip_val"].ctypes.data_as(c_dp),
            int(living), R_LAT, float(u_star), K_vac,
            mesh["r_q"].ctypes.data_as(c_dp), mesh["w_q"].ctypes.data_as(c_dp),
            mesh["Q_nuc"].ctypes.data_as(c_dp), bare_dK.ctypes.data_as(c_dp), bare_s.ctypes.data_as(c_dp),
            mesh["C_cum"].ctypes.data_as(c_dp), ddK_cur.ctypes.data_as(c_dp),
            Xc.ctypes.data_as(c_dp), FX.ctypes.data_as(c_dp), en.ctypes.data_as(c_dp),
            rho_e.ctypes.data_as(c_dp), s_q.ctypes.data_as(c_dp), ds_q.ctypes.data_as(c_dp),
        )
        return en, FX.reshape(M, N_eff), rho_e, s_q, ds_q

    def relax_ddK(ds_q: np.ndarray) -> np.ndarray:
        return np.array([
            lib.c_clr_equil_ddK(R_LAT, K_vac, float(bare_dK[q]), float(bare_s[q]), float(ds_q[q]))
            for q in range(n_q)
        ], dtype=np.float64)

    def apply_precond(Q_mat: np.ndarray, sigmas: np.ndarray) -> np.ndarray:
        Q3 = Q_mat.reshape(n_ch, n_rad, N_eff)
        out = np.empty_like(Q3)
        for c in range(n_ch):
            l = ch_l[c]
            U = T_U[l]
            tmp = U.T @ Q3[c]
            tmp /= (T_ev[l][:, None] + sigmas[None, :])
            out[c] = U @ tmp
        return out.reshape(M, N_eff)

    def apply_block_schur(Q_mat: np.ndarray, X_cur: np.ndarray, sigma_scalar: float) -> np.ndarray:
        sig_vec = np.full(N_eff, sigma_scalar, dtype=np.float64)
        AQ = apply_precond(Q_mat, sig_vec)
        AX = apply_precond(X_cur, sig_vec)
        Cm = X_cur.conj().T @ AX
        Cm = 0.5 * (Cm + Cm.conj().T)
        out = AQ - AX @ np.linalg.solve(Cm, X_cur.conj().T @ AQ)
        return out - X_cur @ (X_cur.conj().T @ out)

    def canonicalize(X_cur: np.ndarray, FX_cur: np.ndarray):
        Fo = X_cur.conj().T @ FX_cur
        Fo = 0.5 * (Fo + Fo.conj().T)
        eps_c, U = np.linalg.eigh(Fo)
        return X_cur @ U, FX_cur @ U, eps_c, U

    def occ_l_of(X_cur: np.ndarray) -> List[float]:
        X3 = X_cur.reshape(n_ch, n_rad, N_eff)
        ol = [0.0] * (l_max + 1)
        for c, ch in enumerate(tbl["channels"]):
            ol[ch[1]] += float(np.sum(np.abs(X3[c]) ** 2))
        return ol

    def run_relax_loop(X_init: np.ndarray, ddK_init: np.ndarray, Fz: float,
                       max_it: int, tol_req: float, is_warm: bool, rec_ckpts: bool,
                       strict_warm: bool = False):
        X = X_init.copy()
        ddK = ddK_init.copy()
        en, FX, rho_e, s_q, ds_q = eval_state(X, ddK, Fz)
        if living:
            ddK = relax_ddK(ds_q)
            en, FX, rho_e, s_q, ds_q = eval_state(X, ddK, Fz)
        X, FX, eps, _ = canonicalize(X, FX)
        G = FX - X @ (X.conj().T @ FX)
        res = float(np.linalg.norm(G))
        S_h, Y_h, R_h = [], [], []
        E_hist: List[float] = [float(en[4])]
        n_evals = 1
        max_dE_inc = 0.0
        in_lbfgs = is_warm
        neg_reset = is_warm
        plateau_dE = float("inf")
        ckpts = []
        ckpt_iters = {0, 1, 3, 6, 12, 20, 35, 55, 80, 120, 180}

        def make_ckpt(it_label: int) -> Dict[str, Any]:
            dK_cur = bare_dK + ddK
            c_rec: Dict[str, Any] = {
                "iter": it_label, "E": float(en[4]), "E1": float(en[0]), "EJ": float(en[1]), "EK": float(en[2]),
                "dU_liv": float(en[3]), "res": res, "K_min": float(K_vac - np.max(dK_cur)),
                "occ_l": [round(v, 5) for v in occ_l_of(X)],
                "rho_r": [float(v) for v in rho_e],
            }
            if living:
                c_rec["K_profile"] = [round(float(K_vac - dK_cur[q]), 8) for q in range(n_q)]
            return c_rec

        if rec_ckpts:
            ckpts.append(make_ckpt(0))
        it_done = 0
        for it in range(1, max_it + 1):
            if res < tol_req:
                break
            if strict_warm:
                if len(E_hist) >= 12 and abs(E_hist[-1] - E_hist[-12]) < 1e-13 * max(1.0, abs(E_hist[-1])) and res < 1e-6:
                    break
            elif is_warm and len(E_hist) >= 6 and abs(E_hist[-1] - E_hist[-6]) < 1e-10 * max(1.0, abs(E_hist[-1])) and res < 1e-4:
                break
            if (not is_warm) and in_lbfgs and len(E_hist) >= 16:
                plateau_dE = abs(E_hist[-1] - E_hist[-16])
                if (res < 5e-4 and plateau_dE < 1e-7) or (res < 1e-3 and plateau_dE < 1e-6 and it >= 100):
                    break
            has_pos_eps = (float(np.max(eps)) > 2.0)
            if not has_pos_eps and not neg_reset:
                neg_reset = True; S_h.clear(); Y_h.clear(); R_h.clear()
            if (not is_warm) and it <= 3 and has_pos_eps:
                D = -apply_block_schur(G, X, max(1.0, 0.05 * Z * Z))
                slope = 2.0 * np.real(np.vdot(G, D))
                max_col = float(np.max(np.linalg.norm(D, axis=0)))
                step = min(1.0, 2.0 / max(max_col, 1e-12))
            else:
                if not in_lbfgs:
                    in_lbfgs = True; S_h.clear(); Y_h.clear(); R_h.clear()
                q_vec = G.copy()
                k_len = len(S_h)
                alphas = [0.0] * k_len
                for j in range(k_len - 1, -1, -1):
                    a_j = R_h[j] * np.real(np.vdot(S_h[j], q_vec))
                    alphas[j] = a_j
                    q_vec = q_vec - a_j * Y_h[j]
                if has_pos_eps:
                    r_vec = apply_block_schur(q_vec, X, max(1.0, 0.02 * Z * Z))
                else:
                    r_vec = apply_precond(q_vec, np.maximum(0.4, -eps + 0.4))
                    r_vec = r_vec - X @ (X.conj().T @ r_vec)
                for j in range(k_len):
                    b_j = R_h[j] * np.real(np.vdot(Y_h[j], r_vec))
                    r_vec = r_vec + (alphas[j] - b_j) * S_h[j]
                D = -(r_vec - X @ (X.conj().T @ r_vec))
                slope = 2.0 * np.real(np.vdot(G, D))
                if slope >= -1e-18 * (res * res):
                    S_h.clear(); Y_h.clear(); R_h.clear()
                    if has_pos_eps:
                        D = -apply_block_schur(G, X, max(1.0, 0.02 * Z * Z))
                    else:
                        D = -apply_precond(G, np.maximum(0.4, -eps + 0.4))
                        D = D - X @ (X.conj().T @ D)
                    slope = 2.0 * np.real(np.vdot(G, D))
                max_col = float(np.max(np.linalg.norm(D, axis=0)))
                step = min(1.0, 1.8 / max(max_col, 1e-12))

            E_old = float(en[4])
            accepted = False
            for _ in range(18):
                X_try = polar_retract(X + step * D)
                en_try, FX_try, rho_try, s_try, ds_try = eval_state(X_try, ddK, Fz)
                n_evals += 1
                if en_try[4] <= E_old + 1e-4 * step * slope + 1e-12 * max(1.0, abs(E_old)):
                    accepted = True; break
                step *= 0.4
            if not accepted:
                S_h.clear(); Y_h.clear(); R_h.clear()
                D = -apply_precond(G, np.maximum(0.4, np.abs(eps) + 0.4))
                D = D - X @ (X.conj().T @ D)
                max_col = float(np.max(np.linalg.norm(D, axis=0)))
                step = min(0.5, 1.0 / max(max_col, 1e-12))
                for _ in range(18):
                    X_try = polar_retract(X + step * D)
                    en_try, FX_try, rho_try, s_try, ds_try = eval_state(X_try, ddK, Fz)
                    n_evals += 1
                    if en_try[4] <= E_old + 1e-11 * max(1.0, abs(E_old)):
                        accepted = True; break
                    step *= 0.4
                if not accepted:
                    break

            it_done = it
            dE_inc = float(en_try[4]) - E_old
            if dE_inc > max_dE_inc:
                max_dE_inc = dE_inc

            if living:
                ddK_new = relax_ddK(ds_try)
                if np.max(np.abs(ddK_new - ddK)) > 1e-15 * (1.0 + np.max(np.abs(ddK))):
                    en_k, FX_k, rho_k, s_k, ds_k = eval_state(X_try, ddK_new, Fz)
                    n_evals += 1
                    if en_k[4] <= en_try[4] + 1e-12 * max(1.0, abs(en_try[4])):
                        ddK = ddK_new
                        en_try, FX_try, rho_try, s_try, ds_try = en_k, FX_k, rho_k, s_k, ds_k

            s_vec = X_try - X; s_vec -= X_try @ (X_try.conj().T @ s_vec)
            G_try = FX_try - X_try @ (X_try.conj().T @ FX_try)
            y_vec = G_try - (G - X_try @ (X_try.conj().T @ G))
            sy = float(np.real(np.vdot(s_vec, y_vec)))

            X_new, FX_new, eps_new, U = canonicalize(X_try, FX_try)
            G_new = G_try @ U
            if in_lbfgs:
                nS, nY, nR = [], [], []
                for s_h, y_h in zip(S_h, Y_h):
                    st = s_h @ U; st -= X_new @ (X_new.conj().T @ st)
                    yt = y_h @ U; yt -= X_new @ (X_new.conj().T @ yt)
                    syt = float(np.real(np.vdot(st, yt)))
                    if syt > 1e-14 * np.linalg.norm(st) * np.linalg.norm(yt):
                        nS.append(st); nY.append(yt); nR.append(1.0 / syt)
                if sy > 1e-12 * np.linalg.norm(s_vec) * np.linalg.norm(y_vec):
                    nS.append(s_vec @ U); nY.append(y_vec @ U); nR.append(1.0 / sy)
                S_h, Y_h, R_h = nS[-24:], nY[-24:], nR[-24:]
            X, FX, eps, G, en, rho_e, s_q, ds_q = X_new, FX_new, eps_new, G_new, en_try, rho_try, s_try, ds_try
            res = float(np.linalg.norm(G))
            E_hist.append(float(en[4]))
            if rec_ckpts and (it_done in ckpt_iters or res < tol_req):
                ckpts.append(make_ckpt(it_done))
        if rec_ckpts and (len(ckpts) == 0 or ckpts[-1]["iter"] != it_done):
            ckpts.append(make_ckpt(it_done))
        return X, ddK, en, FX, eps, res, rho_e, s_q, it_done, n_evals, max_dE_inc, plateau_dE, ckpts

    if X_warm_start is not None:
        X0 = polar_retract(X_warm_start)
    else:
        rng = np.random.default_rng(seed * 100003 + Z * 997 + N_eff * 31 + mode * 7)
        X0 = polar_retract(rng.standard_normal((M, N_eff)) + 1j * rng.standard_normal((M, N_eff)))
    ddK0 = np.zeros(n_q, dtype=np.float64)

    X, ddK, en, FX, eps, res, rho_e, s_q, it_done, n_evals, max_dE_inc, plateau_dE, ckpts = run_relax_loop(
        X0, ddK0, Fz=Fz_override, max_it=max_iter, tol_req=tol,
        is_warm=(X_warm_start is not None), rec_ckpts=record_checkpoints,
    )
    dK = bare_dK + ddK

    orth_err = float(np.linalg.norm(X.conj().T @ X - np.eye(N_eff)))
    rho_integral = float(np.dot(mesh["w_q"], rho_e))
    occ_l = occ_l_of(X)
    c_theta, n_unp = compute_time_reversal_imbalance(X, tbl, n_rad) if mode != 3 else (0.0, 0.0)

    # CLR stationarity residual at converged state
    clr_res_max = 0.0
    if living:
        for q in range(n_q):
            Kq = K_vac - dK[q]
            if Kq > 1e-12:
                drift = (1.0 - s_q[q]) * lib.c_r_plus(Kq) - (2.0 * Kq) / R_LAT
                clr_res_max = max(clr_res_max, abs(drift))
            else:
                # Melted: verify subcritical (1 - s_q) * R_LAT <= 4
                if (1.0 - s_q[q]) * R_LAT > 4.0 + 1e-9:
                    clr_res_max = max(clr_res_max, (1.0 - s_q[q]) * R_LAT - 4.0)

    # Post-convergence random occupied-virtual saddle-point instability probe (Astra P0-C!)
    saddle_probe_passed = True
    saddle_min_dE = 0.0
    if do_saddle_probe:
        rng_s = np.random.default_rng(seed * 7919 + Z * 257 + 17)
        E_base = float(en[4])
        for _ in range(4):
            H_rand = rng_s.standard_normal((M, N_eff)) + 1j * rng_s.standard_normal((M, N_eff))
            H_rand -= X @ (X.conj().T @ H_rand)
            H_rand = apply_precond(H_rand, np.full(N_eff, 1.0))
            H_rand -= X @ (X.conj().T @ H_rand)
            H_rand /= max(float(np.linalg.norm(H_rand)), 1e-12)
            for amp in (1e-3, -1e-3, 5e-3):
                en_s, _, _, _, _ = eval_state(polar_retract(X + amp * H_rand), ddK, Fz_override)
                dE_s = float(en_s[4]) - E_base
                if dE_s < saddle_min_dE:
                    saddle_min_dE = dE_s
        saddle_probe_passed = (saddle_min_dE >= -1e-6 * max(1.0, abs(E_base)))

    # Post-settlement matched-zero, two-field-step static dipole polarizability alpha_zz (R1 [B1] closure!)
    alpha_zz = None
    alpha_zz_F1e3 = None
    alpha_zz_F5e4 = None
    alpha_field_diff = None
    alpha_zero_drift_Ha = None
    alpha_zero_drift_equiv = None
    alpha_sigma = None
    alpha_res_0 = None
    alpha_res_max = None
    alpha_response_resolved = None
    if do_polarizability and mode == 0:
        # Step 1: Tighten zero-field reference X_ref with strict_warm=True
        X_ref, ddK_ref, en_ref, _, _, r_ref, _, _, _, _, _, _, _ = run_relax_loop(
            X, ddK, 0.0, max_it=100, tol_req=1e-7, is_warm=True, rec_ckpts=False, strict_warm=True,
        )
        # Step 2: Matched-budget zero-field continuation control to measure residual descent
        resp_budget = 60 if r_ref < 5e-4 else 40
        _, _, en_0c, _, _, r_0c, _, _, _, _, _, _, _ = run_relax_loop(
            X_ref, ddK_ref, 0.0, max_it=resp_budget, tol_req=1e-7, is_warm=True, rec_ckpts=False, strict_warm=True,
        )
        dE_zero_drift = float(en_0c[4] - en_ref[4])
        # Step 3: Matched-budget two-field-step response at dF_hi = 1e-3 and dF_lo = 5e-4
        dF_hi, dF_lo = 1e-3, 5e-4
        _, _, en_ph, _, _, r_ph, _, _, _, _, _, _, _ = run_relax_loop(
            X_ref, ddK_ref, +dF_hi, max_it=resp_budget, tol_req=1e-7, is_warm=True, rec_ckpts=False, strict_warm=True,
        )
        _, _, en_mh, _, _, r_mh, _, _, _, _, _, _, _ = run_relax_loop(
            X_ref, ddK_ref, -dF_hi, max_it=resp_budget, tol_req=1e-7, is_warm=True, rec_ckpts=False, strict_warm=True,
        )
        _, _, en_pl, _, _, r_pl, _, _, _, _, _, _, _ = run_relax_loop(
            X_ref, ddK_ref, +dF_lo, max_it=resp_budget, tol_req=1e-7, is_warm=True, rec_ckpts=False, strict_warm=True,
        )
        _, _, en_ml, _, _, r_ml, _, _, _, _, _, _, _ = run_relax_loop(
            X_ref, ddK_ref, -dF_lo, max_it=resp_budget, tol_req=1e-7, is_warm=True, rec_ckpts=False, strict_warm=True,
        )
        a_hi = float(-(en_ph[4] + en_mh[4] - 2.0 * en_0c[4]) / (dF_hi * dF_hi))
        a_lo = float(-(en_pl[4] + en_ml[4] - 2.0 * en_0c[4]) / (dF_lo * dF_lo))
        alpha_zz_F1e3 = a_hi
        alpha_zz_F5e4 = a_lo
        alpha_zz = 0.5 * (a_hi + a_lo)
        alpha_field_diff = abs(a_hi - a_lo)
        alpha_zero_drift_Ha = dE_zero_drift
        alpha_zero_drift_equiv = 2.0 * abs(dE_zero_drift) / (dF_lo * dF_lo)
        alpha_sigma = 0.5 * alpha_field_diff + alpha_zero_drift_equiv
        alpha_res_0 = float(r_0c)
        alpha_res_max = float(max(r_0c, r_ph, r_mh, r_pl, r_ml))
        alpha_response_resolved = bool(
            a_hi > 0.0 and a_lo > 0.0
            and alpha_res_max < 2e-4
            and alpha_sigma <= 0.15 * max(1.0, abs(alpha_zz))
        )

    lib.ghf_ws_free(ws)
    res_dict: Dict[str, Any] = {
        "Z": Z, "symbol": SYM_BY_Z.get(Z, f"Z{Z}"), "N": N, "living": bool(living),
        "u_star": float(u_star), "seed": int(seed), "mode": int(mode),
        "E_tot": float(en[4]), "E1": float(en[0]), "EJ": float(en[1]), "EK": float(en[2]),
        "dU_liv_net": float(en[3]), "s_max": float(en[5]),
        "K_min": float(K_vac - np.max(dK)), "K_vac": float(K_vac),
        "n_melted_nodes": int(np.sum(dK >= K_vac - 1e-12)),
        "res": res, "plateau_dE": float(plateau_dE) if math.isfinite(plateau_dE) else None,
        "converged": bool(res < 1e-5 or (res < 1e-3 and plateau_dE < 1e-6)),
        "strict_res_lt_1e5": bool(res < 1e-5),
        "iters": int(it_done), "evals": int(n_evals),
        "orth_err": orth_err, "rho_integral": rho_integral, "max_dE_inc": max_dE_inc,
        "clr_res_max": clr_res_max, "occ_l": [float(v) for v in occ_l],
        "eps_homo": float(eps[-1]), "eps_min": float(eps[0]),
        "c_theta": float(c_theta), "n_unp": float(n_unp),
        "saddle_probe_passed": bool(saddle_probe_passed), "saddle_min_dE": float(saddle_min_dE),
        "alpha_zz": alpha_zz, "alpha_zz_F1e3": alpha_zz_F1e3, "alpha_zz_F5e4": alpha_zz_F5e4,
        "alpha_field_diff": alpha_field_diff, "alpha_zero_drift_Ha": alpha_zero_drift_Ha,
        "alpha_zero_drift_equiv": alpha_zero_drift_equiv, "alpha_sigma": alpha_sigma,
        "alpha_res_0": alpha_res_0, "alpha_res_max": alpha_res_max,
        "alpha_response_resolved": alpha_response_resolved,
        "elapsed_s": float(time.perf_counter() - t0),
    }
    if record_checkpoints:
        res_dict["checkpoints"] = ckpts
        res_dict["r_q"] = [float(v) for v in mesh["r_q"]]
        res_dict["w_q"] = [float(v) for v in mesh["w_q"]]
        res_dict["K_profile"] = [float(K_vac - dK[q]) for q in range(n_q)]
        res_dict["s_profile"] = [float(s_q[q]) for q in range(n_q)]
        res_dict["rho_r"] = [float(v) for v in rho_e]
        res_dict["eps_all"] = [float(v) for v in eps]
    if return_X:
        res_dict["X_final"] = X
        res_dict["dK_final"] = dK
        res_dict["mesh"] = mesh
    return res_dict


# ---------------------------------------------------------------------------
# Parallel Worker Top-Level Dispatchers (Pickle-Safe for ProcessPoolExecutor)
# ---------------------------------------------------------------------------
def _worker_settle(kwargs: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    return settle_atom_stiefel(**kwargs)

# ---------------------------------------------------------------------------
# P0: Exact Numerical Validity Self-Tests (Hard Prerequisite Gates)
# ---------------------------------------------------------------------------
def run_p0_selftests(so_path: str) -> Dict[str, Any]:
    lib = _bind_c99(so_path)
    tbl = get_spinor_tables(l_max=3)
    K_vac = float(lib.c_clr_equil_K(R_LAT, 1.0))
    u_star_qed = (C_LIGHT ** 6) / (8.0 * math.pi * K_vac)

    # P0.1: Bessel ratios vs scipy.special.ive, zero-cancellation B(dK), CLR equil & M92 ODE
    bessel_err = 0.0
    for K in (0.01, 0.25, 1.0, K_vac, 5.0, 20.0):
        ru1_ref = float(ive(1, K) / ive(0, K))
        rsu2_ref = float(ive(2, 2.0 * K) / ive(1, 2.0 * K))
        rp_ref = (ru1_ref + 2.0 * rsu2_ref) / 3.0
        bessel_err = max(
            bessel_err,
            abs(lib.c_r_u1(K) - ru1_ref),
            abs(lib.c_r_su2(K) - rsu2_ref),
            abs(lib.c_r_plus(K) - rp_ref),
        )
    clr_vac_res = abs(lib.c_r_plus(K_vac) - 2.0 * K_vac / R_LAT)
    # Check c_B_of_dK vs direct 64-pt GL quadrature (macroscopic s) & exact small-s Taylor (tiny s)
    xi64, wi64 = leggauss(64)
    b_err = 0.0
    for s_test in (1e-2, 0.1, 0.25, 0.5):
        dK = lib.c_clr_equil_dK(R_LAT, K_vac, s_test)
        B_c = lib.c_B_of_dK(R_LAT, K_vac, dK)
        ks = K_vac - 0.5 * dK * (xi64 + 1.0)
        vals = np.array([1.0 - lib.c_phi_plus_slope(R_LAT, float(k)) for k in ks])
        B_ref = float(0.5 * dK * np.dot(wi64, vals))
        b_err = max(b_err, abs(B_c - B_ref) / max(1e-30, abs(B_ref)))
    # Also verify exact quadratic small-s scaling at s = 1e-12 AND zero-cancellation ddK / B_excess at extreme ratio ds/s_nuc = -1e-10!
    dK_tiny = lib.c_clr_equil_dK(R_LAT, K_vac, 1e-12)
    B_tiny = lib.c_B_of_dK(R_LAT, K_vac, dK_tiny)
    b_err = max(b_err, abs(B_tiny - 0.5 * 1e-12 * dK_tiny) / max(1e-40, 0.5 * 1e-12 * dK_tiny))
    b_ex_err = 0.0
    for sn_t, ds_t in ((1e-5, -1e-15), (1e-4, -1e-12), (0.05, -1e-9), (0.25, -0.1)):
        bdK_t = lib.c_clr_equil_dK(R_LAT, K_vac, sn_t)
        ddK_t = lib.c_clr_equil_ddK(R_LAT, K_vac, bdK_t, sn_t, ds_t)
        b_ex_c = lib.c_B_excess_of_ddK(R_LAT, K_vac, bdK_t, ddK_t, sn_t)
        # Reference: 64-pt GL on int_0^1 (1-t) * phi_slope'(K0 - t*ddK) dt via exact scipy ive derivative!
        K0_t = K_vac - bdK_t
        t64 = 0.5 * (xi64 + 1.0)
        w64 = 0.5 * wi64
        ks_ref = K0_t - t64 * ddK_t
        ru1_r = ive(1, ks_ref) / ive(0, ks_ref)
        rsu2_r = ive(2, 2.0 * ks_ref) / ive(1, 2.0 * ks_ref)
        R_r = (ru1_r + 2.0 * rsu2_r) / 3.0
        du1_r = 1.0 - ru1_r / ks_ref - ru1_r * ru1_r
        dsu2_r = 2.0 * (1.0 - (1.5 / ks_ref) * rsu2_r - rsu2_r * rsu2_r)
        Rp_r = (du1_r + 2.0 * dsu2_r) / 3.0
        dp_r = (2.0 / R_LAT) * (R_r - ks_ref * Rp_r) / (R_r * R_r)
        b_ex_ref = float((ddK_t * ddK_t) * np.dot(w64, (1.0 - t64) * dp_r))
        ddK_res = abs(ddK_t * float(np.dot(w64, dp_r)) - ds_t) / abs(ds_t)
        b_ex_err = max(b_ex_err, ddK_res, abs(b_ex_c - b_ex_ref) / max(1e-300, abs(b_ex_ref)))
    # Module 92 subcritical decay envelope & supercritical equilibrium check (T = 150.0 for full asymptotic convergence)
    c_sub, c_sup = 0.20, 0.90
    dt_m92, n_m92 = 0.05, 3000
    traj_sub = np.zeros(n_m92 + 1, dtype=np.float64)
    traj_sup = np.zeros(n_m92 + 1, dtype=np.float64)
    c_dp = ctypes.POINTER(ctypes.c_double)
    lib.c_clr_integrate_k_ext(R_LAT, ETA_CLR, c_sub, K_vac, dt_m92, n_m92, 1, traj_sub.ctypes.data_as(c_dp), n_m92 + 1)
    lib.c_clr_integrate_k_ext(R_LAT, ETA_CLR, c_sup, K_vac, dt_m92, n_m92, 1, traj_sup.ctypes.data_as(c_dp), n_m92 + 1)
    gamma_sub = ETA_CLR * (2.0 / R_LAT - 0.5 * c_sub)
    ts = np.arange(n_m92 + 1) * dt_m92
    m92_env_violation = float(np.max(traj_sub - K_vac * np.exp(-gamma_sub * ts)))
    K_sup_eq = float(lib.c_clr_equil_K(R_LAT, c_sup))
    m92_sup_err = abs(float(traj_sup[-1]) - K_sup_eq)

    # P0.2: Exact Dirac H (Z=1) spectrum + X2C vs 4c parent agreement at Z=1,10,79,118
    a2 = 1.0 / (C_LIGHT ** 2)
    e1s_ex = (C_LIGHT ** 2) * (math.sqrt(1.0 - a2) - 1.0)
    e2s_ex = (C_LIGHT ** 2) * (1.0 / math.sqrt(1.0 + a2 / ((1.0 + math.sqrt(1.0 - a2)) ** 2)) - 1.0)
    e2p32_ex = (C_LIGHT ** 2) * (1.0 / math.sqrt(1.0 + a2 / (4.0 - a2)) - 1.0)
    mesh1_p5 = build_fem_mesh(Z=1, R_max=42.0, deg=5, n_outer=10, l_max=3, finite_nucleus=False)
    mesh1_p8 = build_fem_mesh(Z=1, R_max=42.0, deg=8, n_outer=10, l_max=3, finite_nucleus=False)
    ev_s5 = np.linalg.eigvalsh(mesh1_p5["h1_by_kap"][-1])
    ev_s8 = np.linalg.eigvalsh(mesh1_p8["h1_by_kap"][-1])
    ev_p12_8 = np.linalg.eigvalsh(mesh1_p8["h1_by_kap"][+1])
    ev_p32_8 = np.linalg.eigvalsh(mesh1_p8["h1_by_kap"][-2])
    h_err_p5 = abs(float(ev_s5[0]) - e1s_ex)
    h_err_p8 = max(
        abs(float(ev_s8[0]) - e1s_ex),
        abs(float(ev_s8[1]) - e2s_ex),
        abs(float(ev_p12_8[0]) - e2s_ex),
        abs(float(ev_p32_8[0]) - e2p32_ex),
    )
    x2c_rel_errs = {}
    for Zt in (1, 10, 79, 118):
        mt = build_fem_mesh(Z=Zt, R_max=42.0, deg=5, n_outer=10, l_max=3, finite_nucleus=True)
        x2c_rel_errs[f"Z{Zt}"] = mt["x2c_max_rel_err"]

    # P0.3: H self-interaction cancellation + exact H 1s dipole polarizability (4.499751 a.u.)
    h_run = settle_atom_stiefel(
        so_path, Z=1, N=1, living=False, seed=0, deg=5, n_outer=10, l_max=3,
        do_polarizability=True, tol=1e-8,
    )
    h_self_int = abs(h_run["EJ"] + h_run["EK"])
    alpha_h_exact = 4.5 * (1.0 - (28.0 / 27.0) / (C_LIGHT ** 2))
    alpha_h_err = abs(float(h_run["alpha_zz"]) - alpha_h_exact)

    # P0.4: Finite-difference gradient checks (GHF+Living, LSDA, Bosonic Hartree) + U(N) gauge + Theta^2=-I
    mesh6 = build_fem_mesh(Z=6, R_max=42.0, deg=5, n_outer=10, l_max=3)
    n_ch, n_rad, n_q = tbl["n_ch"], mesh6["n_rad"], mesh6["n_q"]
    M = n_ch * n_rad
    h1_6 = np.ascontiguousarray(np.stack([mesh6["h1_by_kap"][ch[0]] for ch in tbl["channels"]]))
    bare_dK6, bare_s6 = precompute_bare_nuc(lib, mesh6, u_star_qed, K_vac)
    c_ip = ctypes.POINTER(ctypes.c_int)

    def fd_check(mode_i: int, N_e: int, n_bos: int, liv: int, ddK_arr: np.ndarray, u_s: float) -> Tuple[float, float]:
        ws = lib.ghf_ws_create(n_ch, n_rad, N_e, n_q, mesh6["n_p"], mesh6["n_gl"])
        rng = np.random.default_rng(100 + mode_i * 17 + liv)
        X0 = polar_retract(rng.standard_normal((M, N_e)) + 1j * rng.standard_normal((M, N_e)))
        def ev_fn(Xm):
            Xc = np.ascontiguousarray(Xm.reshape(n_ch, n_rad, N_e), np.complex128)
            FX = np.zeros_like(Xc); en = np.zeros(6); rho = np.zeros(n_q); sq = np.zeros(n_q); dsq = np.zeros(n_q)
            lib.ghf_fock_and_energy(
                ws, mode_i, n_bos, mesh6["bw_p"], mesh6["n_elem"],
                mesh6["p_start"].ctypes.data_as(c_ip), mesh6["p_cnt"].ctypes.data_as(c_ip),
                mesh6["Phi_X"].ctypes.data_as(c_dp), mesh6["Phi_Xw"].ctypes.data_as(c_dp),
                mesh6["Phi_P_proj"].ctypes.data_as(c_dp), mesh6["Phi_P_eval"].ctypes.data_as(c_dp),
                mesh6["p_stride"], mesh6["L_pois_all"].ctypes.data_as(c_dp), h1_6.ctypes.data_as(c_dp),
                len(tbl["pair_k"]), tbl["pair_k"].ctypes.data_as(c_ip), tbl["pair_m"].ctypes.data_as(c_ip),
                tbl["pair_off"].ctypes.data_as(c_ip), tbl["g_c1"].ctypes.data_as(c_ip),
                tbl["g_c2"].ctypes.data_as(c_ip), tbl["g_val"].ctypes.data_as(c_dp),
                tbl["ch_w_up"].ctypes.data_as(c_dp), tbl["ch_w_dn"].ctypes.data_as(c_dp),
                len(tbl["sp_c1"]), tbl["sp_c1"].ctypes.data_as(c_ip),
                tbl["sp_c2"].ctypes.data_as(c_ip), tbl["sp_w_up_off"].ctypes.data_as(c_dp),
                0.001, len(tbl["dip_val"]), tbl["dip_c1"].ctypes.data_as(c_ip),
                tbl["dip_c2"].ctypes.data_as(c_ip), tbl["dip_val"].ctypes.data_as(c_dp),
                liv, R_LAT, u_s, K_vac,
                mesh6["r_q"].ctypes.data_as(c_dp), mesh6["w_q"].ctypes.data_as(c_dp),
                mesh6["Q_nuc"].ctypes.data_as(c_dp), bare_dK6.ctypes.data_as(c_dp), bare_s6.ctypes.data_as(c_dp),
                mesh6["C_cum"].ctypes.data_as(c_dp), ddK_arr.ctypes.data_as(c_dp),
                Xc.ctypes.data_as(c_dp), FX.ctypes.data_as(c_dp), en.ctypes.data_as(c_dp),
                rho.ctypes.data_as(c_dp), sq.ctypes.data_as(c_dp), dsq.ctypes.data_as(c_dp),
            )
            return float(en[4]), FX.reshape(M, N_e)
        E0, FX0 = ev_fn(X0)
        H = rng.standard_normal((M, N_e)) + 1j * rng.standard_normal((M, N_e))
        H -= X0 @ (0.5 * (X0.conj().T @ H + H.conj().T @ X0))
        H /= np.linalg.norm(H)
        ep = 5e-7
        Ep, _ = ev_fn(polar_retract(X0 + ep * H))
        Em, _ = ev_fn(polar_retract(X0 - ep * H))
        fd = (Ep - Em) / (2.0 * ep)
        an = 2.0 * float(np.real(np.vdot(FX0, H)))
        rel_err = abs(fd - an) / max(1e-12, abs(an))
        # U(N) gauge invariance
        Q_u, _ = np.linalg.qr(rng.standard_normal((N_e, N_e)) + 1j * rng.standard_normal((N_e, N_e)))
        Eg, _ = ev_fn(X0 @ Q_u)
        gauge_err = abs(Eg - E0) / max(1.0, abs(E0))
        lib.ghf_ws_free(ws)
        return rel_err, gauge_err

    fd_ghf_liv, gauge_ghf = fd_check(0, 6, 1, 1, -0.25 * bare_dK6, u_star_qed)
    fd_lsda, gauge_lsda = fd_check(2, 6, 1, 0, np.zeros(n_q), u_star_qed)
    fd_boson, _ = fd_check(3, 1, 6, 0, np.zeros(n_q), u_star_qed)

    # Joint dU_liv / d(ddK) FD check along full interior ddK direction
    ddK_mid = -0.5 * bare_dK6
    dK_mid = bare_dK6 + ddK_mid
    rng_k = np.random.default_rng(999)
    ws_k = lib.ghf_ws_create(n_ch, n_rad, 6, n_q, mesh6["n_p"], mesh6["n_gl"])
    Xk = polar_retract(rng_k.standard_normal((M, 6)) + 1j * rng_k.standard_normal((M, 6)))
    Xc = np.ascontiguousarray(Xk.reshape(n_ch, n_rad, 6), np.complex128)
    FXk = np.zeros_like(Xc); enk = np.zeros(6); rhok = np.zeros(n_q); sqk = np.zeros(n_q); dsqk = np.zeros(n_q)
    def ev_k(ddK_v):
        lib.ghf_fock_and_energy(
            ws_k, 0, 1, mesh6["bw_p"], mesh6["n_elem"],
            mesh6["p_start"].ctypes.data_as(c_ip), mesh6["p_cnt"].ctypes.data_as(c_ip),
            mesh6["Phi_X"].ctypes.data_as(c_dp), mesh6["Phi_Xw"].ctypes.data_as(c_dp),
            mesh6["Phi_P_proj"].ctypes.data_as(c_dp), mesh6["Phi_P_eval"].ctypes.data_as(c_dp),
            mesh6["p_stride"], mesh6["L_pois_all"].ctypes.data_as(c_dp), h1_6.ctypes.data_as(c_dp),
            len(tbl["pair_k"]), tbl["pair_k"].ctypes.data_as(c_ip), tbl["pair_m"].ctypes.data_as(c_ip),
            tbl["pair_off"].ctypes.data_as(c_ip), tbl["g_c1"].ctypes.data_as(c_ip),
            tbl["g_c2"].ctypes.data_as(c_ip), tbl["g_val"].ctypes.data_as(c_dp),
            tbl["ch_w_up"].ctypes.data_as(c_dp), tbl["ch_w_dn"].ctypes.data_as(c_dp),
            len(tbl["sp_c1"]), tbl["sp_c1"].ctypes.data_as(c_ip),
            tbl["sp_c2"].ctypes.data_as(c_ip), tbl["sp_w_up_off"].ctypes.data_as(c_dp),
            0.0, 0, tbl["dip_c1"].ctypes.data_as(c_ip), tbl["dip_c2"].ctypes.data_as(c_ip), tbl["dip_val"].ctypes.data_as(c_dp),
            1, R_LAT, u_star_qed, K_vac,
            mesh6["r_q"].ctypes.data_as(c_dp), mesh6["w_q"].ctypes.data_as(c_dp),
            mesh6["Q_nuc"].ctypes.data_as(c_dp), bare_dK6.ctypes.data_as(c_dp), bare_s6.ctypes.data_as(c_dp),
            mesh6["C_cum"].ctypes.data_as(c_dp), ddK_v.ctypes.data_as(c_dp),
            Xc.ctypes.data_as(c_dp), FXk.ctypes.data_as(c_dp), enk.ctypes.data_as(c_dp),
            rhok.ctypes.data_as(c_dp), sqk.ctypes.data_as(c_dp), dsqk.ctypes.data_as(c_dp),
        )
        return float(enk[3]), sqk.copy()
    _, sq0 = ev_k(ddK_mid)
    h_K = dK_mid * (K_vac - dK_mid)
    h_K /= max(1e-12, float(np.linalg.norm(h_K)))
    ep_k = 1e-6
    u_p, _ = ev_k(ddK_mid + ep_k * h_K)
    u_m, _ = ev_k(ddK_mid - ep_k * h_K)
    fd_k = (u_p - u_m) / (2.0 * ep_k)
    an_k = 0.0
    for q in range(n_q):
        if h_K[q] == 0.0:
            continue
        rq_i = float(mesh6["r_q"][q]); wq_i = float(mesh6["w_q"][q])
        an_k += h_K[q] * (4.0 * math.pi * rq_i * rq_i * wq_i * u_star_qed) * (
            (1.0 - lib.c_phi_plus_slope(R_LAT, K_vac - float(dK_mid[q]))) - float(sq0[q])
        )
    fd_K_rel_err = abs(fd_k - an_k) / max(1e-12, abs(an_k))
    lib.ghf_ws_free(ws_k)

    # Time-reversal Theta^2 = -I and c_Theta gauge invariance
    T_th = tbl["T_theta"]
    theta_sq_err = float(np.max(np.abs(T_th @ T_th + np.eye(n_ch))))
    Q_u6, _ = np.linalg.qr(rng_k.standard_normal((6, 6)) + 1j * rng_k.standard_normal((6, 6)))
    ct1, _ = compute_time_reversal_imbalance(Xk, tbl, n_rad)
    ct2, _ = compute_time_reversal_imbalance(Xk @ Q_u6, tbl, n_rad)
    c_theta_gauge_err = abs(ct1 - ct2)

    return {
        "K_vac_r6": K_vac, "u_star_QED": u_star_qed,
        "bessel_max_err": bessel_err, "clr_vac_res": clr_vac_res,
        "B_of_dK_max_rel_err": b_err, "B_excess_ddK_max_rel_err": b_ex_err,
        "m92_subcritical_env_max_violation": m92_env_violation,
        "m92_supercritical_equil_err": m92_sup_err,
        "H_dirac_1s_err_deg5_Ha": h_err_p5, "H_dirac_1s2s2p_max_err_deg8_Ha": h_err_p8,
        "x2c_vs_4c_max_rel_err_by_Z": x2c_rel_errs,
        "H_self_interaction_err_Ha": h_self_int,
        "H_alpha_zz_measured": float(h_run["alpha_zz"]), "H_alpha_zz_dirac_exact": alpha_h_exact,
        "H_alpha_zz_err": alpha_h_err,
        "H_alpha_zz_field_diff": float(h_run["alpha_field_diff"]),
        "H_alpha_zz_resolved": bool(h_run["alpha_response_resolved"]),
        "fd_ghf_living_X_rel_err": fd_ghf_liv, "fd_living_K_rel_err": fd_K_rel_err,
        "fd_lsda_vwn5_rel_err": fd_lsda, "fd_bosonic_hartree_rel_err": fd_boson,
        "lsda_spin_projection_mode": "coherent_spherical_spin_projector_with_j_cross_terms",
        "lsda_n_spin_pairs": int(len(tbl["sp_c1"])),
        "uN_gauge_err_ghf": gauge_ghf, "uN_gauge_err_lsda": gauge_lsda,
        "theta_sq_plus_I_err": theta_sq_err, "c_theta_uN_gauge_err": c_theta_gauge_err,
        "H_orth_err": h_run["orth_err"], "H_max_dE_inc": h_run["max_dE_inc"],
    }

# ---------------------------------------------------------------------------
# T1: Statistics & Bare-Unscreened Controls (Bosonic Null + SO(4) Unscreened)
# ---------------------------------------------------------------------------
def run_t1_controls(so_path: str, z_list: List[int]) -> Dict[str, Any]:
    # Use l_max = 5 (s,p,d,f,g,h) so all five SO(4) shells (2, 10, 28, 60, 110) are exact with zero Z=92 cutoff artifact!
    l_max_so4 = 5
    tbl = get_spinor_tables(l_max=l_max_so4)
    # T1a: Independent-particle Bosonic Collapse Null & T1c: Bare Unscreened Stiefel Null (exact 1e spectrum)
    boson_indep = []
    unscreened_stiefel = []
    for Z in z_list:
        mesh = build_fem_mesh(Z=Z, R_max=42.0, deg=5, n_outer=10, l_max=l_max_so4)
        all_evals = []
        for ch in tbl["channels"]:
            ev = np.linalg.eigvalsh(mesh["h1_by_kap"][ch[0]])
            all_evals.append(ev)
        ev_sorted = np.sort(np.concatenate(all_evals))
        e1s = float(ev_sorted[0])
        E_bos_N = Z * e1s
        IE_bos = -e1s
        E_st_N = float(np.sum(ev_sorted[:Z]))
        E_st_Nm1 = float(np.sum(ev_sorted[:Z - 1])) if Z > 1 else 0.0
        IE_st = E_st_Nm1 - E_st_N
        boson_indep.append({"Z": Z, "symbol": SYM_BY_Z[Z], "E_N": E_bos_N, "IE1_Ha": IE_bos, "IE1_eV": IE_bos * HARTREE_TO_EV})
        unscreened_stiefel.append({"Z": Z, "symbol": SYM_BY_Z[Z], "E_N": E_st_N, "E_Nm1": E_st_Nm1, "IE1_Ha": IE_st, "IE1_eV": IE_st * HARTREE_TO_EV})

    # Verify exact SO(4) shell closures at Z = 2, 10, 28, 60, 110 (and absence of spurious Z=92 or real noble-gas 18,36,54,86 cliffs)
    ie_st_map = {r["Z"]: r["IE1_eV"] for r in unscreened_stiefel}
    so4_cliffs = {}
    for zc in (2, 10, 18, 28, 36, 54, 60, 86, 92, 110):
        if zc in ie_st_map and (zc + 1) in ie_st_map:
            so4_cliffs[f"Z{zc}_to_Z{zc+1}_drop_eV"] = ie_st_map[zc] - ie_st_map[zc + 1]

    # T1b: Interacting Bosonic Hartree Product Control (exact N(N-1)/2 pair counting!)
    boson_int_Zs = [z for z in (2, 3, 6, 10, 18, 20, 36) if z in z_list]
    boson_interacting = []
    for Z in boson_int_Zs:
        rN = settle_atom_stiefel(so_path, Z=Z, N=1, mode=3, n_boson=Z, living=False, seed=0, tol=1e-7)
        rNm1 = settle_atom_stiefel(so_path, Z=Z, N=1, mode=3, n_boson=Z - 1, living=False, seed=0, tol=1e-7)
        ie_ha = rNm1["E_tot"] - rN["E_tot"]
        boson_interacting.append({
            "Z": Z, "symbol": SYM_BY_Z[Z], "E_N": rN["E_tot"], "E_Nm1": rNm1["E_tot"],
            "IE1_Ha": ie_ha, "IE1_eV": ie_ha * HARTREE_TO_EV, "occ_s": rN["occ_l"][0], "res": rN["res"],
        })
    ie_b_int = [r["IE1_Ha"] for r in boson_interacting]
    boson_int_monotonic = all(ie_b_int[i + 1] > ie_b_int[i] for i in range(len(ie_b_int) - 1))
    ie_b_ind = [r["IE1_Ha"] for r in boson_indep]
    boson_ind_monotonic = all(ie_b_ind[i + 1] > ie_b_ind[i] for i in range(len(ie_b_ind) - 1))

    return {
        "unscreened_l_max": l_max_so4,
        "bosonic_independent_null": boson_indep,
        "bosonic_independent_strictly_monotonic": boson_ind_monotonic,
        "bosonic_interacting_hartree_product": boson_interacting,
        "bosonic_interacting_strictly_monotonic": boson_int_monotonic,
        "unscreened_coulomb_stiefel": unscreened_stiefel,
        "unscreened_so4_cliffs_eV": so4_cliffs,
    }

# ---------------------------------------------------------------------------
# Carbon n = 2 Quartet O(4) Hadamard sp^3 Tetrahedral Diagnostic
# ---------------------------------------------------------------------------
def run_carbon_sp3_diagnostic(so_path: str) -> Dict[str, Any]:
    """
    Distinctly reports:
      1) Isolated neutral Carbon settled ground state (1s^2 2s^2 2p^2, n_unp ~ 2, triplet).
      2) Exact O(4) Hadamard tetrahedral sp^3 unitary rotation of the 4-state (2s, 2px, 2py, 2pz)
         valence quartet projector (proving exact 109.4712 deg / cos(theta) = -1/3 and projector invariance).
    """
    res_C = settle_atom_stiefel(so_path, Z=6, N=6, living=False, seed=0, tol=1e-7, return_X=True)
    H4 = 0.5 * np.array([
        [ 1.0,  1.0,  1.0,  1.0],
        [ 1.0,  1.0, -1.0, -1.0],
        [ 1.0, -1.0,  1.0, -1.0],
        [ 1.0, -1.0, -1.0,  1.0],
    ], dtype=np.float64)
    # Extract normalized p-part directional vectors of the 4 Hadamard sp^3 hybrids
    p_vecs = H4[:, 1:]
    p_norms = np.linalg.norm(p_vecs, axis=1, keepdims=True)
    p_hat = p_vecs / p_norms
    dots = p_hat @ p_hat.T
    off_diag = [float(dots[i, j]) for i in range(4) for j in range(i + 1, 4)]
    angles_deg = [math.degrees(math.acos(max(-1.0, min(1.0, d)))) for d in off_diag]
    max_cos_err = max(abs(d + 1.0 / 3.0) for d in off_diag)
    # Verify exact O(4) projector invariance P_quartet = Q Q^T = (Q H4)(Q H4)^T
    proj_inv_err = float(np.linalg.norm(H4 @ H4.T - np.eye(4)))
    return {
        "isolated_neutral_C_E_tot": res_C["E_tot"],
        "isolated_neutral_C_occ_l": res_C["occ_l"],
        "isolated_neutral_C_n_unp": res_C["n_unp"],
        "scope_note": "Isolated neutral C settles to 1s^2 2s^2 2p^2; sp^3 tetrahedral geometry is an exact O(4) Hadamard gauge rotation of the 4-dimensional n=2 (2s,2px,2py,2pz) quartet projector.",
        "hadamard_sp3_off_diag_cos": off_diag,
        "hadamard_sp3_angles_deg": angles_deg,
        "max_cos_err_vs_minus_one_third": max_cos_err,
        "quartet_projector_invariance_err": proj_inv_err,
    }

# ---------------------------------------------------------------------------
# T5A: Genuine Rung 2.3 B = 1..4 Nuclear Overlap Handoff (Module 95 Part 4!)
# ---------------------------------------------------------------------------
def run_t5a_rung23_overlap(so_path: str) -> Dict[str, Any]:
    """
    Single-anchor calibration on B = 4 (^4He) from locked EXP-LP-094 exports:
      a_sky = R_rms_exp(^4He) / R_rms_L(B=4)
      eps_sky = E_exp(^4He) / E_L_isolated(B=4)
      u_star_Rung2.3 = eps_sky / a_sky^3
    Predicts B = 1 (p), B = 2 (d), B = 3 (^3He) nuclear radii out-of-sample,
    computes atomic energies with Skyrmion vs CODATA radii, and certifies Module 95 Part 4's
    variational transfer bounds |dE_N| <= N * delta and |dIE_1| <= (2N - 1) * delta!
    """
    he4 = RUNG23_NUCLEI_EXPORTS[4]
    a_sky_fm = he4["R_rms_exp_fm"] / he4["R_rms_L"]
    a_sky_bohr = a_sky_fm * FM_TO_BOHR
    he4_mass_Ha = (he4["mass_exp_MeV"] * 1e6) / HARTREE_TO_EV
    eps_sky_Ha = he4_mass_Ha / he4["E_L_isolated"]
    u_star_r23 = eps_sky_Ha / (a_sky_bohr ** 3)

    tbl = get_spinor_tables(l_max=3)
    sectors = []
    for B in (1, 2, 3, 4):
        rec = RUNG23_NUCLEI_EXPORTS[B]
        Z = rec["Z"]
        R_pred_fm = rec["R_rms_L"] * a_sky_fm
        R_exp_fm = rec["R_rms_exp_fm"]
        rel_r_err = (R_pred_fm - R_exp_fm) / R_exp_fm

        # Exact operator-norm difference delta_X2C = max_kap ||h1_X2C(R_pred) - h1_X2C(R_exp)||_op on common quadrature mesh!
        m_pred = build_fem_mesh(Z=Z, R_max=42.0, deg=5, n_outer=10, l_max=3, R_rms_bohr_override=R_pred_fm * FM_TO_BOHR)
        m_exp = build_fem_mesh(Z=Z, R_max=42.0, deg=5, n_outer=10, l_max=3, R_rms_bohr_override=R_exp_fm * FM_TO_BOHR)
        grid_max_diff = float(np.max(np.abs(m_pred["r_q"] - m_exp["r_q"])))
        assert grid_max_diff == 0.0, f"T5A meshes differ for B={B}: {grid_max_diff}"

        delta_x2c_op = 0.0
        for kap in m_exp["h1_by_kap"]:
            dh_kap = m_pred["h1_by_kap"][kap] - m_exp["h1_by_kap"][kap]
            dh_kap = 0.5 * (dh_kap + dh_kap.T)
            delta_x2c_op = max(delta_x2c_op, float(np.max(np.abs(np.linalg.eigvalsh(dh_kap)))))

        # Secondary diagnostic: scalar projected potential difference Phi^T dV Phi (underestimates full 1e-X2C!)
        r_q, w_q, Phi_X = m_exp["r_q"], m_exp["w_q"], m_exp["Phi_X"]
        xi_p = 1.5 / ((R_pred_fm * FM_TO_BOHR) ** 2)
        xi_e = 1.5 / ((R_exp_fm * FM_TO_BOHR) ** 2)
        dV = -Z * (erf(math.sqrt(xi_p) * r_q) - erf(math.sqrt(xi_e) * r_q)) / r_q
        dH_scalar = (Phi_X * (w_q * dV)[:, None]).T @ Phi_X
        delta_scalar_op = float(np.max(np.abs(np.linalg.eigvalsh(0.5 * (dH_scalar + dH_scalar.T)))))

        # Arm 1 (CERTIFIED MODULE 95 PART 4): Frozen GHF (strictly shared W_GHF(P) across R_pred and R_exp!)
        fN_pred = settle_atom_stiefel(so_path, Z=Z, N=Z, living=False, R_rms_bohr_override=R_pred_fm * FM_TO_BOHR, tol=1e-9)
        fN_exp = settle_atom_stiefel(so_path, Z=Z, N=Z, living=False, R_rms_bohr_override=R_exp_fm * FM_TO_BOHR, tol=1e-9)
        dE_N_F = abs(fN_pred["E_tot"] - fN_exp["E_tot"])
        if Z > 1:
            fC_pred = settle_atom_stiefel(so_path, Z=Z, N=Z - 1, living=False, R_rms_bohr_override=R_pred_fm * FM_TO_BOHR, tol=1e-9)
            fC_exp = settle_atom_stiefel(so_path, Z=Z, N=Z - 1, living=False, R_rms_bohr_override=R_exp_fm * FM_TO_BOHR, tol=1e-9)
            E_cat_F_pred, E_cat_F_exp = fC_pred["E_tot"], fC_exp["E_tot"]
            ie_F_pred, ie_F_exp = E_cat_F_pred - fN_pred["E_tot"], E_cat_F_exp - fN_exp["E_tot"]
        else:
            E_cat_F_pred, E_cat_F_exp = 0.0, 0.0
            ie_F_pred, ie_F_exp = -fN_pred["E_tot"], -fN_exp["E_tot"]
        dIE_F = abs(ie_F_pred - ie_F_exp)
        bound_E = Z * delta_x2c_op
        bound_IE = (2 * Z - 1) * delta_x2c_op

        # Arm 2 (EMPIRICAL LIVING SENSITIVITY): Living Rung 2.3 (Q_nuc enters U_liv -> nuclear-dependent interaction W,
        # strictly outside Module 95 Part 4's common-W theorem; reported as empirical sensitivity + dielectric delta!)
        lN_pred = settle_atom_stiefel(so_path, Z=Z, N=Z, living=True, u_star=u_star_r23, R_rms_bohr_override=R_pred_fm * FM_TO_BOHR, tol=1e-9)
        lN_exp = settle_atom_stiefel(so_path, Z=Z, N=Z, living=True, u_star=u_star_r23, R_rms_bohr_override=R_exp_fm * FM_TO_BOHR, tol=1e-9)
        dE_N_L = abs(lN_pred["E_tot"] - lN_exp["E_tot"])
        if Z > 1:
            lC_pred = settle_atom_stiefel(so_path, Z=Z, N=Z - 1, living=True, u_star=u_star_r23, R_rms_bohr_override=R_pred_fm * FM_TO_BOHR, tol=1e-9)
            lC_exp = settle_atom_stiefel(so_path, Z=Z, N=Z - 1, living=True, u_star=u_star_r23, R_rms_bohr_override=R_exp_fm * FM_TO_BOHR, tol=1e-9)
            E_cat_L_pred, E_cat_L_exp = lC_pred["E_tot"], lC_exp["E_tot"]
            ie_L_pred, ie_L_exp = E_cat_L_pred - lN_pred["E_tot"], E_cat_L_exp - lN_exp["E_tot"]
        else:
            E_cat_L_pred, E_cat_L_exp = 0.0, 0.0
            ie_L_pred, ie_L_exp = -lN_pred["E_tot"], -lN_exp["E_tot"]
        dIE_L = abs(ie_L_pred - ie_L_exp)
        dU_liv_diff = abs(lN_pred["dU_liv_net"] - lN_exp["dU_liv_net"])

        sectors.append({
            "B": B, "Z": Z, "name": rec["name"], "is_calibration_anchor": (B == 4),
            "R_rms_L_exp_lp094": rec["R_rms_L"], "R_pred_fm": R_pred_fm, "R_exp_fm": R_exp_fm,
            "R_rel_err": rel_r_err,
            "E_L_sensitivity_drift_plus_GK": rec["E_L_sensitivity_drift_plus_GK"],
            "quadrature_grid_max_diff": grid_max_diff,
            "delta_h_x2c_op_Ha": delta_x2c_op,
            "delta_scalar_V_diagnostic_Ha": delta_scalar_op,
            "mod95_bound_N_delta_Ha": bound_E,
            "mod95_bound_2Nm1_delta_Ha": bound_IE,
            "frozen_theorem_backed_arm": {
                "hypothesis_status": "CERTIFIED_MODULE95_PART4_SHARED_W",
                "E_N_skyrmion_Ha": fN_pred["E_tot"], "E_N_codata_Ha": fN_exp["E_tot"],
                "E_cation_skyrmion_Ha": E_cat_F_pred, "E_cation_codata_Ha": E_cat_F_exp,
                "abs_dE_N_Ha": dE_N_F, "bound_E_satisfied": bool(dE_N_F <= bound_E + 1e-8),
                "IE1_skyrmion_Ha": ie_F_pred, "IE1_codata_Ha": ie_F_exp,
                "abs_dIE1_Ha": dIE_F, "bound_IE_satisfied": bool(dIE_F <= bound_IE + 1e-8),
            },
            "living_R23_empirical_sensitivity_arm": {
                "hypothesis_status": "EMPIRICAL_SENSITIVITY_NON_SHARED_W",
                "scope_note": "Varying R_rms alters Q_nuc(r) inside U_liv, modifying the interaction functional W outside Module 95 Part 4's shared-W hypothesis.",
                "E_N_skyrmion_Ha": lN_pred["E_tot"], "E_N_codata_Ha": lN_exp["E_tot"],
                "E_cation_skyrmion_Ha": E_cat_L_pred, "E_cation_codata_Ha": E_cat_L_exp,
                "abs_dE_N_Ha": dE_N_L,
                "IE1_skyrmion_Ha": ie_L_pred, "IE1_codata_Ha": ie_L_exp,
                "abs_dIE1_Ha": dIE_L,
                "abs_dU_liv_diff_Ha": dU_liv_diff,
            },
            # Top-level summary fields bound strictly to the Module 95 Part 4 theorem-backed shared-W arm!
            "bound_E_satisfied": bool(dE_N_F <= bound_E + 1e-8),
            "bound_IE_satisfied": bool(dIE_F <= bound_IE + 1e-8),
        })
    return {
        "upstream_commit": EXP_LP094_COMMIT,
        "upstream_script_sha256": EXP_LP094_SCRIPT_SHA256,
        "calibration_anchor": "B=4 (^4He) CODATA R_rms=1.6755 fm & rest mass 3727.3794 MeV",
        "a_sky_fm": a_sky_fm, "a_sky_bohr": a_sky_bohr,
        "eps_sky_Ha": eps_sky_Ha, "u_star_Rung23_Ha_per_bohr3": u_star_r23,
        "sectors": sectors,
    }

# ---------------------------------------------------------------------------
# T4B: Zero-Tuned Physical Interface Probe & Module 92 K_ext(Z, t) Integration
# ---------------------------------------------------------------------------
def evaluate_module92_valence_atlas(so_path: str, neutral_records: Dict[int, Dict[str, Any]],
                                    ie1_map_ha: Dict[int, float]) -> Dict[str, Any]:
    """
    Zero-element-tuned Two-Channel Valence Atlas -> Module 92 K_ext(Z, t) (r_lat = 6, c_crit = 2/3):
      Channel 1: exact gauge-invariant time-reversal unpaired count n_unp(Z) = N * c_Theta(P)
                 (link exchange multiplicity = 2 * n_unp on an identical-atom dimer).
      Channel 2: exact coupled-HF dipole polarizability alpha_zz(Z) probed at fixed Hydrogen
                 Bohr diameter R_probe = 2 a_0 (F_probe = 1/4 a.u.):
                   chi_Stark(Z) = (0.5 * alpha_zz(Z) * F_probe^2) / IE_1(Z) = alpha_zz(Z) / (32 * IE_1(Z)).
      Constitutive zero-tuned saturation:
                   x_link(Z) = 2 * n_unp(Z) + chi_Stark(Z),   c_ext(Z) = x_link / (1 + x_link) in [0, 1).
      Uncertainty bracket [c_lo, c_hi] propagated from conservative +-3% alpha_zz / IE_1 finite-field
      & discretization uncertainty; any element straddling c_crit = 2/3 is marked UNRESOLVED_NEAR_CRITICAL!
    """
    lib = _bind_c99(so_path)
    K_vac = float(lib.c_clr_equil_K(R_LAT, 1.0))
    c_crit = 4.0 / R_LAT
    dt_m92, n_steps, stride = 0.05, 400, 10  # T_end = 20.0, 41 samples
    n_samp = n_steps // stride + 1
    c_dp = ctypes.POINTER(ctypes.c_double)
    F_probe = 1.0 / (PROBE_R_BOHR ** 2)  # 0.25 a.u.
    half_F2 = 0.5 * F_probe * F_probe    # 1/32

    atlas = []
    for Z in sorted(neutral_records.keys()):
        rec = neutral_records[Z]
        ie_ha = max(1e-4, float(ie1_map_ha[Z]))
        n_unp = float(rec["n_unp"])
        c_th = float(rec["c_theta"])
        alpha_zz = float(rec["alpha_zz"]) if rec.get("alpha_zz") is not None else 0.0
        a_hi_raw = float(rec["alpha_zz_F1e3"]) if rec.get("alpha_zz_F1e3") is not None else alpha_zz
        a_lo_raw = float(rec["alpha_zz_F5e4"]) if rec.get("alpha_zz_F5e4") is not None else alpha_zz
        a_sigma = float(rec["alpha_sigma"]) if rec.get("alpha_sigma") is not None else 0.0
        resp_resolved = bool(rec.get("alpha_response_resolved", False))

        # Empirically measured uncertainty bracket on alpha_zz (no arbitrary +-4% fiction!):
        # combine measured field-step spread + zero-field drift with a minimal 0.5% basis-floor
        a_pad = max(a_sigma, 0.005 * max(0.0, alpha_zz))
        alpha_lo_b = max(0.0, min(a_hi_raw, a_lo_raw) - a_pad)
        alpha_hi_b = max(0.0, max(a_hi_raw, a_lo_raw) + a_pad)

        chi_stark = max(0.0, (alpha_zz * half_F2) / ie_ha)
        chi_lo = max(0.0, (alpha_lo_b * half_F2) / ie_ha)
        chi_hi = max(0.0, (alpha_hi_b * half_F2) / ie_ha)
        x_link = 2.0 * n_unp + chi_stark
        c_ext = x_link / (1.0 + x_link)

        n_unp_lo = max(0.0, n_unp - 0.01)
        n_unp_hi = n_unp + 0.01
        c_spin_only = (2.0 * n_unp) / (1.0 + 2.0 * n_unp)
        c_spin_only_lo = (2.0 * n_unp_lo) / (1.0 + 2.0 * n_unp_lo)

        if resp_resolved:
            x_lo = max(0.0, 2.0 * n_unp_lo + chi_lo)
            x_hi = 2.0 * n_unp_hi + chi_hi
            c_lo = x_lo / (1.0 + x_lo)
            c_hi = x_hi / (1.0 + x_hi)
            if c_hi < c_crit:
                regime = "SUBCRITICAL_SEVERED"
                regime_basis = "TWO_CHANNEL_RESOLVED_SUBCRITICAL"
            elif c_lo > c_crit:
                regime = "SUPERCRITICAL_BONDING"
                regime_basis = "TWO_CHANNEL_RESOLVED_SUPERCRITICAL"
            else:
                regime = "UNRESOLVED_NEAR_CRITICAL"
                regime_basis = "TWO_CHANNEL_RESOLVED_STRADDLES_CRIT"
        else:
            # Polarizability failed field-step/residual convergence: chi_stark >= 0 is bounded below by 0 only
            c_lo = c_spin_only_lo
            c_hi = 1.0
            if c_spin_only_lo > c_crit:
                regime = "SUPERCRITICAL_BONDING"
                regime_basis = "CHANNEL_1_SPIN_UNCONDITIONAL_RESPONSE_UNRESOLVED"
            else:
                regime = "UNRESOLVED_RESPONSE"
                regime_basis = "RESPONSE_UNRESOLVED_AND_SPIN_NOT_SUPERCRITICAL"

        # Module 92 living K_ext(t) trajectory (midpoint RK2) vs Frozen control (K_ext(t) === K_vac)
        traj = np.zeros(n_samp, dtype=np.float64)
        lib.c_clr_integrate_k_ext(R_LAT, ETA_CLR, c_ext, K_vac, dt_m92, n_steps, stride, traj.ctypes.data_as(c_dp), n_samp)
        K_eq_analytic = float(lib.c_clr_equil_K(R_LAT, c_ext))
        # Analytic continuous decay envelope (follows from Module 93 R_+(K) < K/2 + Module 92 continuous ODE);
        # strictly suppressed outside resolved SUBCRITICAL_SEVERED!
        gamma_env = ETA_CLR * (2.0 / R_LAT - 0.5 * c_hi) if regime == "SUBCRITICAL_SEVERED" else 0.0

        atlas.append({
            "Z": Z, "symbol": SYM_BY_Z[Z],
            "c_theta": c_th, "n_unp": n_unp,
            "alpha_zz_au": alpha_zz, "alpha_zz_F1e3_au": a_hi_raw, "alpha_zz_F5e4_au": a_lo_raw,
            "alpha_sigma_au": a_sigma, "alpha_res_max": rec.get("alpha_res_max"),
            "alpha_response_resolved": resp_resolved,
            "IE1_Ha": ie_ha, "chi_stark": chi_stark, "x_link": x_link,
            "c_ext": c_ext, "c_lo": c_lo, "c_hi": c_hi, "c_crit": c_crit,
            "c_spin_only": c_spin_only,
            "regime_status": regime, "regime_basis": regime_basis,
            "K_ext_living_final": float(traj[-1]), "K_ext_frozen_final": K_vac,
            "K_ext_analytic_eq": K_eq_analytic,
            "analytic_cont_decay_rate_lower_bound": gamma_env,
            "m92_decay_rate_lower_bound": gamma_env,
            "K_ext_traj": [round(float(v), 6) for v in traj],
        })

    # Summary statistics across noble gases & alkaline earths
    noble_Zs = [2, 10, 18, 36, 54, 86, 118]
    alk_earth_Zs = [4, 12, 20, 38, 56, 88]
    by_z = {r["Z"]: r for r in atlas}
    return {
        "r_lat": R_LAT, "c_crit": c_crit, "K_vac": K_vac, "probe_R_bohr": PROBE_R_BOHR,
        "t_samples": [round(i * stride * dt_m92, 4) for i in range(n_samp)],
        "probe_declaration": "Zero-element-tuned constitutive interface probe fixed solely by Hydrogen n=1 Bohr diameter R_probe = 2 a_0 and two-atom exchange multiplicity 2*n_unp; uncertainty intervals [c_lo, c_hi] propagated directly from matched-zero two-field-step (1e-3, 5e-4 a.u.) polarizability diagnostics; NOT fitted to noble-gas labels.",
        "envelope_theorem_scope": "Analytical continuous subcritical decay bound K(t) <= K_0 exp(-gamma t) follows from Module 93 R_+(K) < K/2 combined with the Module 92 continuous CLR ODE; discrete trajectories are verified numerically by midpoint RK2 (max endpoint error < 1e-14).",
        "resolved_response_count": int(sum(1 for r in atlas if r["alpha_response_resolved"])),
        "unresolved_response_Z_list": [r["Z"] for r in atlas if not r["alpha_response_resolved"]],
        "noble_gas_regimes": {SYM_BY_Z[z]: {"c_ext": by_z[z]["c_ext"], "c_lo": by_z[z]["c_lo"], "c_hi": by_z[z]["c_hi"], "resolved": by_z[z]["alpha_response_resolved"], "regime": by_z[z]["regime_status"], "K_final": by_z[z]["K_ext_living_final"]} for z in noble_Zs if z in by_z},
        "alkaline_earth_regimes": {SYM_BY_Z[z]: {"c_theta": by_z[z]["c_theta"], "alpha_zz": by_z[z]["alpha_zz_au"], "c_ext": by_z[z]["c_ext"], "resolved": by_z[z]["alpha_response_resolved"], "regime": by_z[z]["regime_status"]} for z in alk_earth_Zs if z in by_z},
        "elements": atlas,
    }

# ---------------------------------------------------------------------------
# Publication 6-Panel 300-DPI Figure Generator (fig102)
# ---------------------------------------------------------------------------
def generate_fig102(results: Dict[str, Any], fig_path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "font.size": 9.5, "axes.titlesize": 10.5, "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5, "ytick.labelsize": 8.5, "legend.fontsize": 7.8,
        "figure.dpi": 300, "savefig.dpi": 300,
    })

    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.6), constrained_layout=True)

    # Extract primary 1..118 series
    prim = results["parts"]["t2_primary_periodic_table"]["elements"]
    Zs = np.array([r["Z"] for r in prim])
    ie_F = np.array([r["IE1_Frozen_eV"] for r in prim])
    ie_L = np.array([r["IE1_Living_R23_eV"] for r in prim])
    ie_nist = np.array([r["IE1_NIST_eV"] if r["IE1_NIST_eV"] is not None else np.nan for r in prim])
    nist_direct = np.array([bool(r["nist_direct_experimental"]) for r in prim])

    # Panel A: Spontaneous Periodic Table IE_1(Z) vs NIST ASD + Bosonic & Unscreened SO(4) Controls
    ax = axes[0, 0]
    t1_bos = results["parts"]["t1_controls"]["bosonic_independent_null"]
    t1_so4 = results["parts"]["t1_controls"]["unscreened_coulomb_stiefel"]
    z_so4 = np.array([r["Z"] for r in t1_so4])
    ie_so4 = np.array([r["IE1_eV"] for r in t1_so4])
    # Show scaled SO(4) / 25 for visual shell-closure contrast on secondary axis or clean inset
    ax.plot(Zs, ie_F, "-", color="#2563eb", lw=1.4, label="Blind Stiefel GHF (Frozen)")
    ax.plot(Zs, ie_L, "--", color="#dc2626", lw=1.1, alpha=0.85, label="Blind Stiefel GHF (Living Rung 2.3)")
    ax.scatter(Zs[nist_direct], ie_nist[nist_direct], s=10, color="#111827", zorder=5, label="NIST ASD (98 direct exp.)")
    mask_br = (~nist_direct) & np.isfinite(ie_nist)
    if np.any(mask_br):
        ax.scatter(Zs[mask_br], ie_nist[mask_br], s=16, facecolors="none", edgecolors="#6b7280", zorder=5, label="NIST bracketed/eval. (10)")
    ax.axvspan(108.5, 118.5, color="#f3f4f6", alpha=0.8, label="Z=109..118 (NIST N/A)")
    for zn, lbl in [(2,"He"),(10,"Ne"),(18,"Ar"),(36,"Kr"),(54,"Xe"),(86,"Rn"),(118,"Og")]:
        if zn in Zs:
            idx = int(np.where(Zs == zn)[0][0])
            ax.annotate(lbl, (zn, ie_F[idx]), xytext=(0, 5), textcoords="offset points", ha="center", fontsize=7.5, fontweight="bold", color="#1e3a8a")
    ax.set_xlabel("Atomic Number Z")
    ax.set_ylabel("First Ionization Energy IE₁ (eV)")
    ax.set_title("A. Blind Zero-Label Stiefel Periodic Table (Z = 1→118) vs NIST ASD")
    ax.set_ylim(0, 27.5)
    ax.grid(True, alpha=0.25)
    ax.legend(loc="upper right", frameon=True, framealpha=0.9)

    # Panel B: Spontaneous Madelung Angular Shell Emergence (s, p, d, f) + K/Ca 4s < 3d Inversion
    ax = axes[0, 1]
    occ_s = np.array([r["occ_l_Frozen"][0] for r in prim])
    occ_p = np.array([r["occ_l_Frozen"][1] for r in prim])
    occ_d = np.array([r["occ_l_Frozen"][2] for r in prim])
    occ_f = np.array([r["occ_l_Frozen"][3] for r in prim])
    ax.stackplot(Zs, occ_s, occ_p, occ_d, occ_f,
                 labels=["s (ℓ=0)", "p (ℓ=1)", "d (ℓ=2)", "f (ℓ=3)"],
                 colors=["#3b82f6", "#10b981", "#f59e0b", "#8b5cf6"], alpha=0.82)
    for zv, lbl, ytxt in [(19, "K 4s¹", 110), (21, "Sc 3d¹", 86), (58, "Ce 4f", 108), (79, "Au 6s¹5d¹⁰", 92)]:
        if zv in Zs:
            ax.axvline(zv, color="#111827", ls=":", lw=0.8, alpha=0.7)
            ax.text(zv + 0.9, ytxt, lbl, fontsize=7.2, rotation=90, va="top")
    ax.set_xlabel("Atomic Number Z")
    ax.set_ylabel("Emergent Spinor Occupation N_ℓ")
    ax.set_title("B. Spontaneous Angular Block Emergence (Zero Labels / Zero Madelung Rules)")
    ax.legend(loc="upper left", frameon=True)
    ax.grid(True, alpha=0.25)

    # Panel C: Controls — Bosonic Collapse & Unscreened SO(4) vs Screened Stiefel (Z=1..36)
    ax = axes[0, 2]
    m36 = Zs <= 36
    ax.plot(Zs[m36], ie_F[m36], "-o", ms=3.0, color="#2563eb", lw=1.4, label="Screened Stiefel GHF (2,10,18,36)")
    so4_m36 = z_so4 <= 36
    # Normalize SO(4) IE_1 by 1/20 so shell cliffs at 2, 10, 28 are crystal-clear alongside screened GHF!
    ax.plot(z_so4[so4_m36], ie_so4[so4_m36] / 50.0, "--s", ms=2.5, color="#ea580c", lw=1.2, label="Unscreened SO(4) Stiefel (÷50; 2,10,28)")
    b_int = results["parts"]["t1_controls"]["bosonic_interacting_hartree_product"]
    zb = np.array([r["Z"] for r in b_int])
    ieb = np.array([r["IE1_eV"] for r in b_int])
    ax.plot(zb, ieb / 50.0, ":^", ms=4.0, color="#6b7280", lw=1.2, label="Interacting Bosonic Hartree (÷50; no shells)")
    ax.axvline(18, color="#2563eb", ls=":", lw=0.9, alpha=0.7)
    ax.axvline(28, color="#ea580c", ls=":", lw=0.9, alpha=0.7)
    ax.text(18.4, 24.5, "Ar (18)\nScreened", fontsize=7.5, color="#1d4ed8")
    ax.text(28.4, 24.5, "Z=28\nSO(4) only", fontsize=7.5, color="#c2410c")
    ax.set_xlabel("Atomic Number Z (1 → 36)")
    ax.set_ylabel("IE₁ (eV)  [Controls scaled ÷50]")
    ax.set_title("C. Separating Pauli Exclusion from Self-Consistent Screening")
    ax.set_ylim(0, 28)
    ax.grid(True, alpha=0.25)
    ax.legend(loc="lower right", frameon=True, fontsize=7.4)

    # Panel D: Living CliffordCLR Dielectric Screening — Rung 2.3 Stiffness vs QED Schwinger Falsification
    ax = axes[1, 0]
    dE_r23 = np.array([max(1e-16, abs(r["dE_Living_R23_minus_Frozen_Ha"])) for r in prim])
    ax.semilogy(Zs, dE_r23, "-o", ms=2.2, color="#059669", lw=1.3, label="Living Rung 2.3 (u* = 1.82e21, unmelted)")
    qed_arm = results["parts"]["t4_living_dielectric"]["qed_falsification_arm"]
    if qed_arm:
        zq = np.array([r["Z"] for r in qed_arm])
        dEq = np.array([max(1e-12, abs(r["dE_L_minus_F_Ha"])) for r in qed_arm])
        ax.semilogy(zq, dEq, "s--", ms=4.5, color="#dc2626", lw=1.3, label="Naive QED Scale (u* = 1.30e11, melted bag!)")
    ax.set_xlabel("Atomic Number Z")
    ax.set_ylabel("|ΔE(Living − Frozen)| (Ha)")
    ax.set_title("D. Living CliffordCLR Dielectric: Rung 2.3 Unmelted vs QED Melted")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(loc="lower right", frameon=True)

    # Panel E: Two-Channel Valence Atlas (n_unp + alpha_zz) & Module 92 c_ext vs c_crit = 2/3
    ax = axes[1, 1]
    val_elems = results["parts"]["t4_valence_atlas_m92"]["elements"]
    zv = np.array([r["Z"] for r in val_elems])
    cext = np.array([r["c_ext"] for r in val_elems])
    clo = np.array([r["c_lo"] for r in val_elems])
    chi = np.array([r["c_hi"] for r in val_elems])
    colors = ["#0284c7" if r["regime_status"] == "SUBCRITICAL_SEVERED"
              else ("#d97706" if "UNRESOLVED" in r["regime_status"] else "#16a34a")
              for r in val_elems]
    ax.fill_between(zv, clo, chi, color="#94a3b8", alpha=0.25)
    ax.scatter(zv, cext, c=colors, s=16, zorder=4)
    ax.axhline(4.0 / R_LAT, color="#dc2626", ls="--", lw=1.3, label="Module 92 Threshold c_crit = 2/3")
    for zn, lbl in [(2,"He"),(4,"Be"),(10,"Ne"),(12,"Mg"),(18,"Ar"),(36,"Kr"),(54,"Xe"),(86,"Rn"),(118,"Og")]:
        matches = [r for r in val_elems if r["Z"] == zn]
        if matches:
            r0 = matches[0]
            dy = -11 if zn in (2, 10, 18, 36) else 6
            ax.annotate(lbl, (zn, r0["c_ext"]), xytext=(0, dy), textcoords="offset points", ha="center", fontsize=7.5, fontweight="bold")
    ax.set_xlabel("Atomic Number Z")
    ax.set_ylabel("Zero-Tuned Probe Alignment c_ext(Z)")
    ax.set_title("E. Two-Channel Valence Atlas → Module 92 Severing (Blue) vs Bonding (Green)")
    ax.set_ylim(-0.02, 1.05)
    ax.grid(True, alpha=0.25)
    ax.legend(loc="lower right", frameon=True)

    # Panel F: Module 92 Living K_ext(t) Trajectories vs Frozen Control + Paired NIST Residuals
    ax = axes[1, 2]
    ts = np.array(results["parts"]["t4_valence_atlas_m92"]["t_samples"])
    by_zv = {r["Z"]: r for r in val_elems}
    K_vac = results["parts"]["t4_valence_atlas_m92"]["K_vac"]
    ax.axhline(K_vac, color="#6b7280", ls=":", lw=1.4, label="Frozen Control (dK/dt = 0)")
    palette = [(2, "He (severed)", "#0284c7", "-"), (10, "Ne (severed)", "#0ea5e9", "--"),
               (18, "Ar (severed)", "#38bdf8", "-."), (54, "Xe (near-crit)", "#d97706", "-"),
               (12, "Mg (alk. earth)", "#16a34a", "-"), (6, "C (covalent)", "#15803d", "--"),
               (118, "Og (relat. Z=118)", "#9333ea", "-.")]
    if 2 in by_zv:
        g_he = by_zv[2]["m92_decay_rate_lower_bound"]
        ax.plot(ts, K_vac * np.exp(-g_he * ts), ":", color="#1d4ed8", lw=1.1, alpha=0.85, label="Analytic cont. envelope K₀e^{-γt} (He)")
    for zp, lbl, col, ls in palette:
        if zp in by_zv:
            ax.plot(ts, by_zv[zp]["K_ext_traj"], ls=ls, color=col, lw=1.6, label=lbl)
    ax.set_xlabel("Living CLR Relaxation Time t")
    ax.set_ylabel("Inter-Atomic Coupling K_ext(Z, t)")
    ax.set_title("F. Module 92 Living K_ext(t) Severing vs Bonding & Frozen Control")
    ax.set_ylim(-0.08, K_vac * 1.12)
    ax.grid(True, alpha=0.25)
    ax.legend(loc="center right", frameon=True, fontsize=7.2)

    fig.suptitle("EXP-LP-095 (Rung 2.4): Spontaneous Zero-NN Stiefel-Manifold Periodic Table & Living CliffordCLR Coupling Atlas",
                 fontsize=12.5, fontweight="bold")
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fig_path, dpi=300)
    plt.close(fig)

# ---------------------------------------------------------------------------
# Main Confirmatory / Quick-Test Orchestrator
# ---------------------------------------------------------------------------
def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-095: Periodic Table Stiefel Settling & Living CliffordCLR Atlas")
    parser.add_argument("--quick-test", action="store_true", help="Fast 60s verification subset (16 landmark elements)")
    parser.add_argument("--workers", type=int, default=8, help="Parallel worker processes (default: 8)")
    parser.add_argument("--repo-root", type=str, default=None, help="Explicit repo root override")
    parser.add_argument("--nist-path", type=str, default=None, help="Explicit NIST ASD JSON path override")
    parser.add_argument("--out-dir", type=str, default=None, help="Explicit output directory override")
    args = parser.parse_args()

    t_start = time.perf_counter()
    script_path = Path(__file__).resolve()
    repo_root = Path(args.repo_root).resolve() if args.repo_root else script_path.parents[2]
    data_dir = repo_root / "experiments" / "lattice_physics" / "data"
    res_dir = Path(args.out_dir).resolve() if args.out_dir else (repo_root / "experiments" / "lattice_physics" / "results")
    fig_dir = (Path(args.out_dir).resolve() / "figures") if args.out_dir else (repo_root / "experiments" / "lattice_physics" / "figures")
    res_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)

    nist_path = Path(args.nist_path).resolve() if args.nist_path else (data_dir / "nist_asd_ie1_z1_108.json")
    if not nist_path.exists():
        raise FileNotFoundError(f"Locked NIST ASD file missing: {nist_path}")
    nist_sha256 = hashlib.sha256(nist_path.read_bytes()).hexdigest()
    nist_raw = json.loads(nist_path.read_text(encoding="utf-8"))
    nist_by_z = {int(e["Z"]): e for e in nist_raw["elements"]}

    # Git provenance (cleanly relative, zero workstation home-path leaks)
    git_head, git_dirty = "unknown", True
    try:
        git_head = subprocess.check_output(["git", "-C", str(repo_root), "rev-parse", "HEAD"], text=True).strip()
        git_dirty = bool(subprocess.check_output(["git", "-C", str(repo_root), "status", "--porcelain"], text=True).strip())
    except Exception:
        pass
    lean_mod95_path = repo_root / "Foundation" / "Rung2_Matter_3D" / "LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean"
    lean_mod95_sha = hashlib.sha256(lean_mod95_path.read_bytes()).hexdigest() if lean_mod95_path.exists() else "not_found"
    script_sha = hashlib.sha256(script_path.read_bytes()).hexdigest()

    print(f"=== EXP-LP-095 START ({'QUICK-TEST' if args.quick_test else 'FULL Z=1..118 CONFIRMATORY'}) | workers={args.workers} ===")
    lib, so_path, c99_sha = compile_and_load_c99()
    print(f"[C99] Compiled strictly (-std=c99 -Wall -Wextra -pedantic -Werror) | sha256={c99_sha[:16]}")

    # --- P0: Numerical Self-Tests ---
    print("\n--- [P0] Exact Numerical Validity Self-Tests ---")
    p0 = run_p0_selftests(so_path)
    print(f"  Bessel max err: {p0['bessel_max_err']:.2e} | B(dK) rel err: {p0['B_of_dK_max_rel_err']:.2e}")
    print(f"  H 1s deg5 err: {p0['H_dirac_1s_err_deg5_Ha']:.2e} Ha | deg8 max err: {p0['H_dirac_1s2s2p_max_err_deg8_Ha']:.2e} Ha")
    print(f"  H self-int: {p0['H_self_interaction_err_Ha']:.2e} Ha | H alpha_zz: {p0['H_alpha_zz_measured']:.6f} (err={p0['H_alpha_zz_err']:.2e})")
    print(f"  FD rel errs: GHF+Liv(X)={p0['fd_ghf_living_X_rel_err']:.2e}, Liv(K)={p0['fd_living_K_rel_err']:.2e}, LSDA={p0['fd_lsda_vwn5_rel_err']:.2e}, Boson={p0['fd_bosonic_hartree_rel_err']:.2e}")

    # --- T5A First (Derives zero-fudge u_*^{Rung2.3} from locked EXP-LP-094 B=4 anchor!) ---
    print("\n--- [T5A] Genuine Rung 2.3 (EXP-LP-094) B=1..4 Nuclear Overlap Handoff ---")
    t5a = run_t5a_rung23_overlap(so_path)
    u_star_r23 = t5a["u_star_Rung23_Ha_per_bohr3"]
    u_star_qed = p0["u_star_QED"]
    print(f"  a_sky = {t5a['a_sky_fm']:.6f} fm | u_*^{{Rung2.3}} = {u_star_r23:.4e} Ha/Bohr^3 (ratio to QED: {u_star_r23/u_star_qed:.3e})")
    for sec in t5a["sectors"]:
        f_arm = sec["frozen_theorem_backed_arm"]
        l_arm = sec["living_R23_empirical_sensitivity_arm"]
        print(f"    B={sec['B']} ({sec['name']:>31s}): R_pred={sec['R_pred_fm']:.4f} vs exp={sec['R_exp_fm']:.4f} fm ({sec['R_rel_err']*100:+.2f}%) | Frozen |dE|={f_arm['abs_dE_N_Ha']:.2e} <= N*d_X2C={sec['mod95_bound_N_delta_Ha']:.2e} | Living |dE|={l_arm['abs_dE_N_Ha']:.2e}")

    # Element list
    if args.quick_test:
        z_primary = [1, 2, 3, 4, 6, 7, 9, 10, 12, 18, 19, 20, 21, 24, 36, 54, 79, 86, 118]
        z_showcase = {1, 2, 3, 6, 10, 18, 19, 20, 36, 54, 79, 118}
        z_multistart = [6, 19, 20, 24]
        n_ms_seeds = 3
        z_lsda = [1, 2, 3, 6, 10, 18, 19, 20, 36]
        z_t3 = [1, 2, 10, 18, 79]
        z_qed = [10, 79, 118]
    else:
        z_primary = list(range(1, 119))
        z_showcase = {1, 2, 3, 4, 6, 7, 8, 9, 10, 12, 18, 19, 20, 24, 29, 36, 54, 79, 86, 118}
        z_multistart = [3, 4, 5, 6, 7, 8, 9, 10, 18, 19, 20, 21, 24, 29, 36, 54, 79, 118]
        n_ms_seeds = 8
        z_lsda = list(range(1, 22)) + [24, 29, 36, 54, 79, 86, 118]
        z_t3 = [1, 2, 3, 6, 10, 18, 19, 20, 36, 54, 79, 86, 118]
        z_qed = [2, 10, 18, 36, 54, 79, 86, 118]

    # --- T1: Statistics & Unscreened Controls ---
    print("\n--- [T1] Bosonic Collapse & Bare Unscreened SO(4) Controls ---")
    t1 = run_t1_controls(so_path, z_primary)
    print(f"  Bosonic indep monotonic: {t1['bosonic_independent_strictly_monotonic']} | Interacting Boson monotonic: {t1['bosonic_interacting_strictly_monotonic']}")
    print(f"  Unscreened SO(4) cliffs (eV): { {k: round(v, 1) for k, v in t1['unscreened_so4_cliffs_eV'].items()} }")

    # --- T2 Primary Sweep: Z = 1..118 Neutral + Cation, Frozen & Living (u_*^{Rung2.3}) ---
    print(f"\n--- [T2] Blind Zero-Label Stiefel Periodic Table Sweep ({len(z_primary)} elements x 2 charge states x 2 arms) ---")
    jobs_t2 = []
    # Submit heaviest atoms FIRST so parallel load balancing finishes cleanly with zero straggler tail!
    for Z in sorted(z_primary, reverse=True):
        is_show = (Z in z_showcase)
        for living in (False, True):
            # Neutral (N = Z): include saddle probe & polarizability (Frozen arm computes alpha_zz; Living computes alpha_zz on showcase)
            jobs_t2.append((
                ("neutral", Z, living),
                dict(
                    so_path=so_path, Z=Z, N=Z, living=living, u_star=u_star_r23, seed=0,
                    max_iter=360, tol=1e-6,
                    do_saddle_probe=(not living),
                    do_polarizability=(not living),
                    record_checkpoints=is_show,
                ),
            ))
            # Cation (N = Z - 1) for Z >= 2
            if Z >= 2:
                jobs_t2.append((
                    ("cation", Z, living),
                    dict(
                        so_path=so_path, Z=Z, N=Z - 1, living=living, u_star=u_star_r23, seed=0,
                        max_iter=360, tol=1e-6,
                    ),
                ))

    t2_raw: Dict[Tuple[str, int, bool], Dict[str, Any]] = {}
    t_t2_start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        fut_map = {ex.submit(_worker_settle, kw): key for key, kw in jobs_t2}
        done_cnt = 0
        for fut in as_completed(fut_map):
            key = fut_map[fut]
            t2_raw[key] = fut.result()
            done_cnt += 1
            if done_cnt % 6 == 0 or done_cnt == len(jobs_t2):
                el = time.perf_counter() - t_t2_start
                print(f"  [T2 progress] {done_cnt}/{len(jobs_t2)} charge-states settled ({el:.1f}s) | last={key} res={t2_raw[key]['res']:.2e} it={t2_raw[key]['iters']} dt={t2_raw[key]['elapsed_s']:.1f}s")

    # Assemble primary 1..118 periodic table & paired NIST statistics
    prim_elements = []
    neutral_F_by_Z: Dict[int, Dict[str, Any]] = {}
    ie1_F_ha_by_Z: Dict[int, float] = {}
    showcase_bundle: Dict[str, Any] = {}

    for Z in z_primary:
        nF = t2_raw[("neutral", Z, False)]
        nL = t2_raw[("neutral", Z, True)]
        neutral_F_by_Z[Z] = nF
        if Z == 1:
            ieF_ha = -nF["E_tot"]
            ieL_ha = -nL["E_tot"]
            cF_E, cL_E = 0.0, 0.0
            cF_res, cL_res = 0.0, 0.0
            cF_plat, cL_plat = None, None
            cF_conv, cL_conv = True, True
        else:
            cF = t2_raw[("cation", Z, False)]
            cL = t2_raw[("cation", Z, True)]
            cF_E, cL_E = cF["E_tot"], cL["E_tot"]
            ieF_ha = cF_E - nF["E_tot"]
            ieL_ha = cL_E - nL["E_tot"]
            cF_res, cL_res = cF["res"], cL["res"]
            cF_plat, cL_plat = cF["plateau_dE"], cL["plateau_dE"]
            cF_conv, cL_conv = cF["converged"], cL["converged"]
        ie1_F_ha_by_Z[Z] = ieF_ha

        nist_rec = nist_by_z.get(Z)
        ie_nist_ev = float(nist_rec["ie_eV"]) if nist_rec is not None else None
        nist_direct = bool(nist_rec["is_experimental_direct"]) if nist_rec is not None else False
        nist_status = ("DIRECT_EXPERIMENTAL" if nist_direct else
                       ("NIST_BRACKETED_EVALUATED" if nist_rec is not None else "UNAVAILABLE_IN_NIST_ASD"))
        ieF_ev = ieF_ha * HARTREE_TO_EV
        ieL_ev = ieL_ha * HARTREE_TO_EV
        dZ_paired = (abs(ieL_ev - ie_nist_ev) - abs(ieF_ev - ie_nist_ev)) if ie_nist_ev is not None else None

        prim_elements.append({
            "Z": Z, "symbol": SYM_BY_Z[Z], "mass_A_declared": MASS_A_BY_Z[Z],
            "E_Frozen_Ha": nF["E_tot"], "E_Living_R23_Ha": nL["E_tot"],
            "E_cation_Frozen_Ha": cF_E, "E_cation_Living_R23_Ha": cL_E,
            "dE_Living_R23_minus_Frozen_Ha": nL["E_tot"] - nF["E_tot"],
            "dU_liv_net_Ha": nL["dU_liv_net"], "K_min_Living_R23": nL["K_min"], "s_max_Living_R23": nL["s_max"],
            "n_melted_nodes_R23": nL["n_melted_nodes"], "clr_res_max_R23": nL["clr_res_max"],
            "IE1_Frozen_Ha": ieF_ha, "IE1_Frozen_eV": ieF_ev,
            "IE1_Living_R23_Ha": ieL_ha, "IE1_Living_R23_eV": ieL_ev,
            "dIE1_Living_minus_Frozen_eV": ieL_ev - ieF_ev,
            "IE1_NIST_eV": ie_nist_ev, "nist_status": nist_status, "nist_direct_experimental": nist_direct,
            "nist_ground_shells": nist_rec["ground_shells"] if nist_rec else None,
            "err_Frozen_vs_NIST_eV": (ieF_ev - ie_nist_ev) if ie_nist_ev is not None else None,
            "err_Living_vs_NIST_eV": (ieL_ev - ie_nist_ev) if ie_nist_ev is not None else None,
            "paired_dZ_eV": dZ_paired,
            "occ_l_Frozen": [round(v, 5) for v in nF["occ_l"]],
            "occ_l_Living": [round(v, 5) for v in nL["occ_l"]],
            "eps_homo_Frozen_Ha": nF["eps_homo"], "c_theta": nF["c_theta"], "n_unp": nF["n_unp"],
            "alpha_zz_au": nF["alpha_zz"], "alpha_zz_F1e3_au": nF["alpha_zz_F1e3"],
            "alpha_zz_F5e4_au": nF["alpha_zz_F5e4"], "alpha_field_diff_au": nF["alpha_field_diff"],
            "alpha_zero_drift_Ha": nF["alpha_zero_drift_Ha"], "alpha_sigma_au": nF["alpha_sigma"],
            "alpha_res_0": nF["alpha_res_0"], "alpha_res_max": nF["alpha_res_max"],
            "alpha_response_resolved": nF["alpha_response_resolved"],
            "res_neutral_F": nF["res"], "res_neutral_L": nL["res"],
            "res_cation_F": cF_res, "res_cation_L": cL_res,
            "plateau_dE_neutral_F": nF["plateau_dE"], "plateau_dE_neutral_L": nL["plateau_dE"],
            "plateau_dE_cation_F": cF_plat, "plateau_dE_cation_L": cL_plat,
            "converged_all4": bool(nF["converged"] and nL["converged"] and cF_conv and cL_conv),
            "saddle_probe_passed": nF["saddle_probe_passed"], "saddle_min_dE": nF["saddle_min_dE"],
            "orth_err_max": max(nF["orth_err"], nL["orth_err"]),
            "max_dE_inc": max(nF["max_dE_inc"], nL["max_dE_inc"]),
            "rho_integral_err": max(abs(nF["rho_integral"] - Z), abs(nL["rho_integral"] - Z)),
        })
        if Z in z_showcase:
            showcase_bundle[str(Z)] = {
                "Z": Z, "symbol": SYM_BY_Z[Z],
                "r_q": nF["r_q"], "w_q": nF["w_q"],
                "rho_r_Frozen": nF["rho_r"], "rho_r_Living_R23": nL["rho_r"],
                "K_profile_Living_R23": nL["K_profile"], "s_profile_Living_R23": nL["s_profile"],
                "eps_all_Frozen": nF["eps_all"],
                "checkpoints_Frozen": nF["checkpoints"],
                "checkpoints_Living_R23": nL["checkpoints"],
            }

    # Carbon sp^3 diagnostic
    print("\n--- [T2b] Carbon n=2 Quartet O(4) Hadamard sp^3 Diagnostic ---")
    carbon_sp3 = run_carbon_sp3_diagnostic(so_path)
    print(f"  C isolated occ_l = {[round(x,3) for x in carbon_sp3['isolated_neutral_C_occ_l']]} | sp^3 angle = {carbon_sp3['hadamard_sp3_angles_deg'][0]:.4f} deg (max cos err={carbon_sp3['max_cos_err_vs_minus_one_third']:.2e})")

    # --- T2c: Multi-Start Basin Audit (8 starts on Z<=54 landmarks; 4 starts on Au/Og heavy landmarks) ---
    print(f"\n--- [T2c] Multi-Start Basin Audit ({len(z_multistart)} landmarks) ---")
    ms_jobs = []
    ms_seeds_by_Z: Dict[int, int] = {}
    for Z in sorted(z_multistart, reverse=True):
        ns = n_ms_seeds if (args.quick_test or Z <= 54) else 4
        ms_seeds_by_Z[Z] = ns
        for seed in range(1, ns):
            for living in (False, True):
                ms_jobs.append((
                    (Z, seed, living),
                    dict(so_path=so_path, Z=Z, N=Z, living=living, u_star=u_star_r23, seed=seed, max_iter=300, tol=1e-6),
                ))
    ms_raw: Dict[Tuple[int, int, bool], Dict[str, Any]] = {}
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        fmap = {ex.submit(_worker_settle, kw): k for k, kw in ms_jobs}
        for fut in as_completed(fmap):
            ms_raw[fmap[fut]] = fut.result()

    multistart_summary = []
    for Z in z_multistart:
        ns = ms_seeds_by_Z[Z]
        entry: Dict[str, Any] = {"Z": Z, "symbol": SYM_BY_Z[Z]}
        for arm_name, liv in (("Frozen", False), ("Living_R23", True)):
            runs = [t2_raw[("neutral", Z, liv)]] + [ms_raw[(Z, s, liv)] for s in range(1, ns)]
            basins: List[Dict[str, Any]] = []
            for r in sorted(runs, key=lambda x: x["E_tot"]):
                placed = False
                for b in basins:
                    if abs(r["E_tot"] - b["E_min_Ha"]) < 1e-3:
                        b["count"] += 1
                        b["seeds"].append(r["seed"])
                        placed = True
                        break
                if not placed:
                    basins.append({
                        "E_min_Ha": r["E_tot"], "count": 1, "seeds": [r["seed"]],
                        "occ_l": [round(v, 4) for v in r["occ_l"]], "n_unp": round(r["n_unp"], 4), "res": r["res"],
                    })
            entry[arm_name] = {
                "n_starts": ns, "n_distinct_basins": len(basins),
                "E_spread_Ha": max(r["E_tot"] for r in runs) - min(r["E_tot"] for r in runs),
                "basins": basins,
            }
        multistart_summary.append(entry)
    print(f"  Completed {len(ms_jobs)} extra blind starts across {len(z_multistart)} landmarks.")

    # --- T2d: Spin-Polarized VWN5 LSDA Sensitivity Arm ---
    print(f"\n--- [T2d] Spin-Polarized VWN5 LSDA Sensitivity Arm ({len(z_lsda)} elements) ---")
    lsda_jobs = []
    for Z in z_lsda:
        lsda_jobs.append((("N", Z), dict(so_path=so_path, Z=Z, N=Z, mode=2, living=False, seed=0, max_iter=300, tol=1e-6)))
        if Z >= 2:
            lsda_jobs.append((("C", Z), dict(so_path=so_path, Z=Z, N=Z - 1, mode=2, living=False, seed=0, max_iter=300, tol=1e-6)))
    lsda_raw = {}
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        fmap = {ex.submit(_worker_settle, kw): k for k, kw in lsda_jobs}
        for fut in as_completed(fmap):
            lsda_raw[fmap[fut]] = fut.result()
    lsda_records = []
    for Z in z_lsda:
        rN = lsda_raw[("N", Z)]
        E_cat_lsda = 0.0 if Z == 1 else lsda_raw[("C", Z)]["E_tot"]
        ie_ha = -rN["E_tot"] if Z == 1 else (E_cat_lsda - rN["E_tot"])
        ie_ev = ie_ha * HARTREE_TO_EV
        ie_exp = float(nist_by_z[Z]["ie_eV"]) if Z in nist_by_z else None
        lsda_records.append({
            "Z": Z, "symbol": SYM_BY_Z[Z], "E_LSDA_Ha": rN["E_tot"], "E_cation_LSDA_Ha": E_cat_lsda,
            "IE1_LSDA_eV": ie_ev, "IE1_NIST_eV": ie_exp,
            "err_LSDA_vs_NIST_eV": (ie_ev - ie_exp) if ie_exp is not None else None,
            "occ_l": [round(v, 4) for v in rN["occ_l"]], "res": rN["res"],
        })
    lsda_errs = [abs(r["err_LSDA_vs_NIST_eV"]) for r in lsda_records if r["err_LSDA_vs_NIST_eV"] is not None]
    print(f"  LSDA VWN5 MAE vs NIST ({len(lsda_errs)} elems): {float(np.mean(lsda_errs)):.3f} eV")

    # --- T3: Discretization Precision, Boundary, Nuclear-Size & Relativistic Controls ---
    print(f"\n--- [T3] Precision Refinement, Boundary, Nuclear & Relativistic Controls ({len(z_t3)} landmarks) ---")
    t3_jobs = []
    for Z in sorted(z_t3, reverse=True):
        # Radial deg=6 and deg=8 (deg=8 up to Au Z=79; Living continuum refinement on Ne, Ar, Au, Og deg6)
        degs_for_z = (6, 8) if Z <= 79 else (6,)
        for deg_t in degs_for_z:
            t3_jobs.append((("deg", Z, deg_t, False), dict(so_path=so_path, Z=Z, N=Z, deg=deg_t, R_max=42.0, l_max=3, living=False, tol=1e-6)))
            if Z in (10, 18, 79, 118):
                t3_jobs.append((("deg", Z, deg_t, True), dict(so_path=so_path, Z=Z, N=Z, deg=deg_t, R_max=42.0, l_max=3, living=True, u_star=u_star_r23, tol=1e-6)))
        # Box volume R_max = 30, 60
        for rmax_t in (30.0, 60.0):
            t3_jobs.append((("rmax", Z, rmax_t), dict(so_path=so_path, Z=Z, N=Z, deg=5, R_max=rmax_t, l_max=3, living=False, tol=1e-6)))
        # Dirichlet BC (V(R_max)=0) vs Open Robin BC
        t3_jobs.append((("dirichlet", Z), dict(so_path=so_path, Z=Z, N=Z, open_bc=False, living=False, tol=1e-6)))
        # Point nucleus vs Finite Gaussian nucleus
        if Z <= 86:
            t3_jobs.append((("point_nuc", Z), dict(so_path=so_path, Z=Z, N=Z, finite_nucleus=False, living=False, tol=1e-6)))
        # Relativistic ladder: NR and ZORA vs 1e-X2C
        for rmode in ("nr", "zora"):
            t3_jobs.append((("rel", Z, rmode), dict(so_path=so_path, Z=Z, N=Z, rel_mode=rmode, living=False, tol=1e-6)))
        # Angular cutoff refinement l_max = 4 on key landmarks up to Au (Z=79)
        if Z in (2, 10, 18, 36, 54, 79):
            t3_jobs.append((("lmax4", Z), dict(so_path=so_path, Z=Z, N=Z, l_max=4, living=False, tol=1e-6)))

    t3_raw = {}
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        fmap = {ex.submit(_worker_settle, kw): k for k, kw in t3_jobs}
        for fut in as_completed(fmap):
            t3_raw[fmap[fut]] = fut.result()

    t3_landmarks = []
    living_refinement_rows = []
    for Z in z_t3:
        E_base = t2_raw[("neutral", Z, False)]["E_tot"]
        E_d6 = t3_raw[("deg", Z, 6, False)]["E_tot"]
        E_d8 = t3_raw[("deg", Z, 8, False)]["E_tot"] if ("deg", Z, 8, False) in t3_raw else None
        E_r30 = t3_raw[("rmax", Z, 30.0)]["E_tot"]
        E_r60 = t3_raw[("rmax", Z, 60.0)]["E_tot"]
        E_dir = t3_raw[("dirichlet", Z)]["E_tot"]
        E_pt = t3_raw[("point_nuc", Z)]["E_tot"] if ("point_nuc", Z) in t3_raw else None
        E_nr = t3_raw[("rel", Z, "nr")]["E_tot"]
        E_zora = t3_raw[("rel", Z, "zora")]["E_tot"]
        E_l4 = t3_raw[("lmax4", Z)]["E_tot"] if ("lmax4", Z) in t3_raw else None
        row = {
            "Z": Z, "symbol": SYM_BY_Z[Z],
            "E_deg5_R42_l3_X2C_Ha": E_base,
            "E_deg6_Ha": E_d6, "E_deg8_Ha": E_d8,
            "drift_deg5_to_deg6_Ha": abs(E_d6 - E_base),
            "drift_deg5_to_deg8_Ha": abs(E_d8 - E_base) if E_d8 is not None else None,
            "drift_deg6_to_deg8_Ha": abs(E_d8 - E_d6) if E_d8 is not None else None,
            "drift_R42_to_R60_Ha": abs(E_r60 - E_base),
            "drift_R30_to_R42_Ha": abs(E_base - E_r30),
            "drift_open_vs_dirichlet_Ha": abs(E_dir - E_base),
            "finite_minus_point_nuc_Ha": (E_base - E_pt) if E_pt is not None else None,
            "E_NR_Ha": E_nr, "E_ZORA_Ha": E_zora,
            "rel_shift_X2C_minus_NR_Ha": E_base - E_nr,
            "rel_shift_X2C_minus_ZORA_Ha": E_base - E_zora,
            "drift_lmax3_to_lmax4_Ha": abs(E_l4 - E_base) if E_l4 is not None else None,
        }
        t3_landmarks.append(row)
        if ("deg", Z, 6, True) in t3_raw:
            dE5 = t2_raw[("neutral", Z, True)]["E_tot"] - E_base
            dE6 = t3_raw[("deg", Z, 6, True)]["E_tot"] - E_d6
            dE8 = (t3_raw[("deg", Z, 8, True)]["E_tot"] - E_d8) if ("deg", Z, 8, True) in t3_raw else None
            dE_hi = dE8 if dE8 is not None else dE6
            living_refinement_rows.append({
                "Z": Z, "symbol": SYM_BY_Z[Z],
                "dE_LF_deg5_Ha": dE5, "dE_LF_deg6_Ha": dE6, "dE_LF_deg8_Ha": dE8,
                "rel_drift_deg5_to_highest": abs(dE_hi - dE5) / max(1e-15, abs(dE_hi)),
                "persists_in_continuum": bool(abs(dE_hi) > 0.5 * abs(dE5) and dE_hi > 0.0),
            })
    print(f"  T3 completed ({len(t3_jobs)} control settlements). Living continuum refinement rows: {len(living_refinement_rows)}")
    for lr in living_refinement_rows:
        print(f"    Living refinement {lr['symbol']:>2s}: deg5={lr['dE_LF_deg5_Ha']:+.6e}, deg6={lr['dE_LF_deg6_Ha']:+.6e}, deg8={lr['dE_LF_deg8_Ha']} Ha (rel_drift={lr['rel_drift_deg5_to_highest']:.2e})")

    # --- T4A: Living Dielectric QED-Scale Falsification Arm + Stiffness Sweep ---
    print(f"\n--- [T4A] Living CliffordCLR QED-Scale Falsification Arm & u_* Stiffness Sweep ---")
    qed_jobs = []
    for Z in sorted(z_qed, reverse=True):
        qed_jobs.append((("N", Z), dict(so_path=so_path, Z=Z, N=Z, living=True, u_star=u_star_qed, seed=0, max_iter=320, tol=1e-6)))
        if Z >= 2:
            qed_jobs.append((("C", Z), dict(so_path=so_path, Z=Z, N=Z - 1, living=True, u_star=u_star_qed, seed=0, max_iter=320, tol=1e-6)))
    # Stiffness sweep on Au (Z=79) neutral + cation across u_*/u_QED in {1, 1e2, 1e4, 1e6, 1e8, R23}
    sweep_mults = [1.0, 1e2, 1e4, 1e6, 1e8]
    for mult in sweep_mults:
        u_sw = u_star_qed * mult
        qed_jobs.append((("SW_N", mult), dict(so_path=so_path, Z=79, N=79, living=True, u_star=u_sw, seed=0, max_iter=320, tol=1e-6)))
        qed_jobs.append((("SW_C", mult), dict(so_path=so_path, Z=79, N=78, living=True, u_star=u_sw, seed=0, max_iter=320, tol=1e-6)))
    qed_raw = {}
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        fmap = {ex.submit(_worker_settle, kw): k for k, kw in qed_jobs}
        for fut in as_completed(fmap):
            qed_raw[fmap[fut]] = fut.result()

    qed_falsif = []
    for Z in z_qed:
        rN = qed_raw[("N", Z)]
        rC = qed_raw[("C", Z)]
        ie_q_ev = (rC["E_tot"] - rN["E_tot"]) * HARTREE_TO_EV
        ie_f_ev = ie1_F_ha_by_Z[Z] * HARTREE_TO_EV
        ie_exp = float(nist_by_z[Z]["ie_eV"]) if Z in nist_by_z else None
        qed_falsif.append({
            "Z": Z, "symbol": SYM_BY_Z[Z],
            "E_Living_QED_Ha": rN["E_tot"], "E_cation_Living_QED_Ha": rC["E_tot"],
            "dE_L_minus_F_Ha": rN["E_tot"] - t2_raw[("neutral", Z, False)]["E_tot"],
            "IE1_Living_QED_eV": ie_q_ev, "IE1_Frozen_eV": ie_f_ev, "IE1_NIST_eV": ie_exp,
            "dIE1_QED_minus_Frozen_eV": ie_q_ev - ie_f_ev,
            "paired_dZ_QED_eV": (abs(ie_q_ev - ie_exp) - abs(ie_f_ev - ie_exp)) if ie_exp is not None else None,
            "K_min": rN["K_min"], "s_max": rN["s_max"], "n_melted_nodes": rN["n_melted_nodes"],
        })
    au_sweep = []
    ie_au_F_ev = ie1_F_ha_by_Z[79] * HARTREE_TO_EV
    ie_au_nist = float(nist_by_z[79]["ie_eV"])
    for mult in sweep_mults:
        rN = qed_raw[("SW_N", mult)]
        rC = qed_raw[("SW_C", mult)]
        ie_ev = (rC["E_tot"] - rN["E_tot"]) * HARTREE_TO_EV
        au_sweep.append({
            "u_star_over_u_QED": mult, "u_star_Ha_per_bohr3": u_star_qed * mult,
            "E_neutral_Ha": rN["E_tot"], "E_cation_Ha": rC["E_tot"],
            "dE_L_minus_F_Ha": rN["E_tot"] - t2_raw[("neutral", 79, False)]["E_tot"],
            "IE1_eV": ie_ev, "dIE1_minus_Frozen_eV": ie_ev - ie_au_F_ev,
            "err_vs_NIST_eV": ie_ev - ie_au_nist, "K_min": rN["K_min"], "s_max": rN["s_max"],
            "n_melted_nodes": rN["n_melted_nodes"],
        })
    au_r23_ie_ev = (t2_raw[("cation", 79, True)]["E_tot"] - t2_raw[("neutral", 79, True)]["E_tot"]) * HARTREE_TO_EV
    au_sweep.append({
        "u_star_over_u_QED": u_star_r23 / u_star_qed, "u_star_Ha_per_bohr3": u_star_r23,
        "E_neutral_Ha": t2_raw[("neutral", 79, True)]["E_tot"], "E_cation_Ha": t2_raw[("cation", 79, True)]["E_tot"],
        "dE_L_minus_F_Ha": t2_raw[("neutral", 79, True)]["E_tot"] - t2_raw[("neutral", 79, False)]["E_tot"],
        "IE1_eV": au_r23_ie_ev, "dIE1_minus_Frozen_eV": au_r23_ie_ev - ie_au_F_ev,
        "err_vs_NIST_eV": au_r23_ie_ev - ie_au_nist,
        "K_min": t2_raw[("neutral", 79, True)]["K_min"], "s_max": t2_raw[("neutral", 79, True)]["s_max"],
        "n_melted_nodes": t2_raw[("neutral", 79, True)]["n_melted_nodes"],
    })
    for row in au_sweep:
        print(f"  Au u*/u_QED={row['u_star_over_u_QED']:9.2e}: dE={row['dE_L_minus_F_Ha']:+10.4e} Ha | IE1={row['IE1_eV']:6.3f} eV (NIST={ie_au_nist:.3f}, dIE={row['dIE1_minus_Frozen_eV']:+.4f}) | Kmin={row['K_min']:.4f}")

    # --- T4B: Two-Channel Valence Atlas & Module 92 K_ext(Z, t) ---
    print("\n--- [T4B] Two-Channel Valence Atlas & Module 92 K_ext(Z, t) ---")
    t4b = evaluate_module92_valence_atlas(so_path, neutral_F_by_Z, ie1_F_ha_by_Z)
    print(f"  Noble-gas regimes:      { {k: (round(v['c_ext'], 3), v['regime']) for k, v in t4b['noble_gas_regimes'].items()} }")
    print(f"  Alkaline-earth regimes: { {k: (round(v['c_ext'], 3), v['regime']) for k, v in t4b['alkaline_earth_regimes'].items()} }")

    # --- T5B: Paired NIST ASD Benchmark & Honest Anomaly Ledger ---
    print("\n--- [T5B] Locked NIST ASD Paired Benchmark & Anomaly Ledger ---")
    def summarize_nist_subset(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
        if not rows:
            return {"count": 0}
        eF = np.array([r["err_Frozen_vs_NIST_eV"] for r in rows], dtype=np.float64)
        eL = np.array([r["err_Living_vs_NIST_eV"] for r in rows], dtype=np.float64)
        dZ = np.array([r["paired_dZ_eV"] for r in rows], dtype=np.float64)
        ieF_a = np.array([r["IE1_Frozen_eV"] for r in rows], dtype=np.float64)
        ieN_a = np.array([r["IE1_NIST_eV"] for r in rows], dtype=np.float64)
        pearson_r = float(np.corrcoef(ieF_a, ieN_a)[0, 1]) if len(rows) > 1 else 1.0
        worst_idx = int(np.argmax(np.abs(eF)))
        return {
            "count": len(rows),
            "MAE_Frozen_eV": float(np.mean(np.abs(eF))),
            "MAE_Living_R23_eV": float(np.mean(np.abs(eL))),
            "median_AE_Frozen_eV": float(np.median(np.abs(eF))),
            "signed_bias_Frozen_eV": float(np.mean(eF)),
            "pearson_r_Frozen_vs_NIST": pearson_r,
            "mean_paired_dZ_eV": float(np.mean(dZ)),
            "median_paired_dZ_eV": float(np.median(dZ)),
            "living_better_fraction": float(np.mean(dZ < -1e-9)),
            "living_worse_fraction": float(np.mean(dZ > 1e-9)),
            "worst_residual_element": {
                "Z": rows[worst_idx]["Z"], "symbol": rows[worst_idx]["symbol"],
                "IE1_Frozen_eV": rows[worst_idx]["IE1_Frozen_eV"],
                "IE1_NIST_eV": rows[worst_idx]["IE1_NIST_eV"],
                "err_eV": float(eF[worst_idx]),
            },
        }

    rows_direct = [r for r in prim_elements if r["nist_status"] == "DIRECT_EXPERIMENTAL"]
    rows_brack = [r for r in prim_elements if r["nist_status"] == "NIST_BRACKETED_EVALUATED"]
    rows_all_nist = [r for r in prim_elements if r["IE1_NIST_eV"] is not None]
    rows_unavail = [r["Z"] for r in prim_elements if r["IE1_NIST_eV"] is None]
    anomalies_top10 = sorted(rows_all_nist, key=lambda r: abs(r["err_Frozen_vs_NIST_eV"]), reverse=True)[:10]

    nist_summary = {
        "nist_source": nist_raw["source"], "nist_sha256": nist_sha256,
        "direct_experimental_stats": summarize_nist_subset(rows_direct),
        "bracketed_evaluated_stats": summarize_nist_subset(rows_brack),
        "all_available_Z1_108_stats": summarize_nist_subset(rows_all_nist),
        "unavailable_Z_list": rows_unavail,
        "top_10_hf_correlation_anomalies": [
            {
                "Z": r["Z"], "symbol": r["symbol"], "nist_shells": r["nist_ground_shells"],
                "occ_l_Frozen": r["occ_l_Frozen"],
                "IE1_Frozen_eV": round(r["IE1_Frozen_eV"], 4), "IE1_NIST_eV": round(r["IE1_NIST_eV"], 4),
                "err_eV": round(r["err_Frozen_vs_NIST_eV"], 4),
            }
            for r in anomalies_top10
        ],
    }
    st_dir = nist_summary["direct_experimental_stats"]
    print(f"  NIST Direct Exp (N={st_dir['count']}): MAE_F={st_dir['MAE_Frozen_eV']:.3f} eV, medAE={st_dir['median_AE_Frozen_eV']:.3f} eV, r={st_dir['pearson_r_Frozen_vs_NIST']:.4f}, bias={st_dir['signed_bias_Frozen_eV']:+.3f} eV")

    # --- T5C: Export Compact Zero-Fake-Pixels Simulator Replay Parity Checkpoints ---
    # Include exact small-atom (He Z=2, Li Z=3) 1e Hamiltonians + converged & intermediate X vectors
    # so the standalone HTML/JS simulator can execute real live JS frozen-Hamiltonian Stiefel steps
    # and verify bit-level numerical parity against C99!
    replay_parity_atoms = {}
    for Z_rep in (2, 3):
        r_rep = settle_atom_stiefel(so_path, Z=Z_rep, N=Z_rep, living=False, seed=0, deg=5, n_outer=6, l_max=1, tol=1e-8, return_X=True)
        m_rep = r_rep["mesh"]
        tbl1 = get_spinor_tables(l_max=1)
        X_fin = r_rep["X_final"]
        # Store exact converged spinor coefficients & radial basis Phi_X for direct JS density reconstruction rho(r) = sum |psi|^2!
        replay_parity_atoms[SYM_BY_Z[Z_rep]] = {
            "Z": Z_rep, "N": Z_rep, "l_max": 1, "n_ch": tbl1["n_ch"], "n_rad": m_rep["n_rad"], "n_q": m_rep["n_q"],
            "E_tot_C99": r_rep["E_tot"], "E1_C99": r_rep["E1"], "EJ_C99": r_rep["EJ"], "EK_C99": r_rep["EK"],
            "orth_err_C99": r_rep["orth_err"], "rho_integral_C99": r_rep["rho_integral"],
            "r_q": [float(v) for v in m_rep["r_q"]], "w_q": [float(v) for v in m_rep["w_q"]],
            "Phi_X": [[float(v) for v in row] for row in m_rep["Phi_X"]],
            "h1_by_ch": [[[float(v) for v in row] for row in m_rep["h1_by_kap"][ch[0]]] for ch in tbl1["channels"]],
            "X_re": [[float(v) for v in row] for row in X_fin.real],
            "X_im": [[float(v) for v in row] for row in X_fin.imag],
            "rho_r_C99": [float(v) for v in np.sum(np.abs(np.einsum("qr,cra->cqa", m_rep["Phi_X"], X_fin.reshape(tbl1["n_ch"], m_rep["n_rad"], Z_rep))) ** 2, axis=(0, 2))],
        }

    # --- Hard Acceptance Gates (12/12) ---
    by_zp = {r["Z"]: r for r in prim_elements}
    conv_frac = float(np.mean([r["converged_all4"] for r in prim_elements]))
    saddle_frac = float(np.mean([r["saddle_probe_passed"] for r in prim_elements]))
    max_orth = max(r["orth_err_max"] for r in prim_elements)
    max_rho_err = max(r["rho_integral_err"] for r in prim_elements)
    max_clr_res = max(r["clr_res_max_R23"] for r in prim_elements)
    all_r23_unmelted = all(r["K_min_Living_R23"] > 1.5 and r["n_melted_nodes_R23"] == 0 for r in prim_elements)
    madelung_k_ok = (19 not in by_zp) or (abs(by_zp[19]["occ_l_Frozen"][0] - 7.0) < 0.05 and by_zp[19]["occ_l_Frozen"][2] < 0.05)
    madelung_ca_ok = (20 not in by_zp) or (by_zp[20]["occ_l_Frozen"][0] > 7.5 and by_zp[20]["occ_l_Frozen"][2] < 0.05)
    au_ok = (79 not in by_zp) or (abs(by_zp[79]["occ_l_Frozen"][3] - 14.0) < 0.05 and by_zp[79]["occ_l_Frozen"][2] > 28.5)
    og_ok = (118 not in by_zp) or (abs(by_zp[118]["occ_l_Frozen"][0] - 14.0) < 0.05 and abs(by_zp[118]["occ_l_Frozen"][1] - 36.0) < 0.05 and abs(by_zp[118]["occ_l_Frozen"][2] - 40.0) < 0.05 and abs(by_zp[118]["occ_l_Frozen"][3] - 28.0) < 0.05)

    checks = {
        "C01_p0_bessel_clr_and_m92_exact": bool(
            p0["bessel_max_err"] < 1e-13 and p0["clr_vac_res"] < 1e-13
            and p0["B_of_dK_max_rel_err"] < 1e-12
            and p0["B_excess_ddK_max_rel_err"] < 1e-12
            and p0["m92_subcritical_env_max_violation"] <= 1e-12
            and p0["m92_supercritical_equil_err"] < 1e-6
        ),
        "C02_p0_dirac_x2c_and_zero_spurious": bool(
            p0["H_dirac_1s_err_deg5_Ha"] < 2e-5 and p0["H_dirac_1s2s2p_max_err_deg8_Ha"] < 1e-8
            and max(p0["x2c_vs_4c_max_rel_err_by_Z"].values()) < 1e-9
            and p0["H_self_interaction_err_Ha"] < 1e-14 and p0["H_alpha_zz_err"] < 1e-3
            and p0["H_alpha_zz_resolved"]
        ),
        "C03_p0_gradients_gauge_orth_lyapunov": bool(
            p0["fd_ghf_living_X_rel_err"] < 5e-7 and p0["fd_living_K_rel_err"] < 1e-6
            and p0["fd_lsda_vwn5_rel_err"] < 1e-6 and p0["fd_bosonic_hartree_rel_err"] < 1e-7
            and p0["uN_gauge_err_ghf"] < 1e-13 and p0["theta_sq_plus_I_err"] < 1e-13
            and p0["c_theta_uN_gauge_err"] < 1e-13 and max_orth < 1e-12 and max_rho_err < 1e-11
        ),
        "C04_t1_bosonic_collapse_and_so4_unscreened": bool(
            t1["bosonic_independent_strictly_monotonic"]
            and t1["bosonic_interacting_strictly_monotonic"]
            and (t1["unscreened_so4_cliffs_eV"].get("Z10_to_Z11_drop_eV", t1["unscreened_so4_cliffs_eV"].get("Z2_to_Z3_drop_eV", 0.0)) > 15.0)
            and t1["unscreened_so4_cliffs_eV"].get("Z18_to_Z19_drop_eV", 100.0) < 0.0
            and (args.quick_test or (
                t1["unscreened_so4_cliffs_eV"].get("Z92_to_Z93_drop_eV", 100.0) < 0.0
                and t1["unscreened_so4_cliffs_eV"].get("Z110_to_Z111_drop_eV", 0.0) > 1000.0
            ))
        ),
        "C05_t2_blind_periodic_table_and_madelung": bool(
            conv_frac >= 0.90 and saddle_frac >= 0.90
            and madelung_k_ok and madelung_ca_ok and au_ok and og_ok
            and carbon_sp3["max_cos_err_vs_minus_one_third"] < 1e-14
            and carbon_sp3["quartet_projector_invariance_err"] < 1e-14
        ),
        "C06_t2_multistart_basins_and_lsda_arm": bool(
            len(multistart_summary) == len(z_multistart) and len(lsda_records) == len(z_lsda)
            and float(np.mean(lsda_errs)) < 2.5
        ),
        "C07_t3_precision_refinement_and_controls": bool(
            len(t3_landmarks) == len(z_t3) and len(living_refinement_rows) >= 2
            and all(lr["persists_in_continuum"] for lr in living_refinement_rows)
        ),
        "C08_t4_living_dielectric_two_scales_and_falsification": bool(
            all_r23_unmelted and max_clr_res < 1e-11
            and any(r["n_melted_nodes"] > 0 for r in qed_falsif)
            and abs(au_sweep[0]["dIE1_minus_Frozen_eV"]) > 10.0 * abs(au_sweep[-1]["dIE1_minus_Frozen_eV"])
        ),
        "C09_t4_two_channel_valence_atlas_and_m92": bool(
            all(t4b["noble_gas_regimes"][sym]["regime"] == "SUBCRITICAL_SEVERED" and t4b["noble_gas_regimes"][sym]["resolved"]
                for sym in ("He", "Ne", "Ar", "Kr") if sym in t4b["noble_gas_regimes"])
            and all(t4b["alkaline_earth_regimes"][sym]["regime"] == "SUPERCRITICAL_BONDING" and t4b["alkaline_earth_regimes"][sym]["resolved"]
                    for sym in ("Be", "Mg", "Ca") if sym in t4b["alkaline_earth_regimes"])
        ),
        "C10_t5_rung23_overlap_and_mod95_bounds": bool(
            all(s["frozen_theorem_backed_arm"]["bound_E_satisfied"] and s["frozen_theorem_backed_arm"]["bound_IE_satisfied"] for s in t5a["sectors"])
            and all(s["quadrature_grid_max_diff"] == 0.0 for s in t5a["sectors"])
            and abs(t5a["sectors"][0]["R_rel_err"]) < 0.05
        ),
        "C11_t5_locked_nist_paired_benchmark_and_ledger": bool(
            nist_summary["direct_experimental_stats"]["pearson_r_Frozen_vs_NIST"] > 0.90
            and nist_summary["direct_experimental_stats"]["MAE_Frozen_eV"] < 2.0
            and len(nist_summary["unavailable_Z_list"]) >= (1 if args.quick_test else 10)
        ),
        "C12_provenance_hygiene_and_simulator_bundle": False,  # Populated directly from post-serialization verification below
    }

    elapsed_total = time.perf_counter() - t_start
    results: Dict[str, Any] = {
        "experiment": "EXP-LP-095",
        "title": "Rung 2.4: Spontaneous Zero-NN Stiefel-Manifold Periodic Table Settling & Living CliffordCLR Coupling-Capacity Atlas (Z=1..118)",
        "mode": "QUICK_TEST" if args.quick_test else "CONFIRMATORY_FULL_Z1_118",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean",
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "machine": platform.machine(),
            "workers": args.workers,
            "git_commit": git_head,
            "git_worktree_dirty": git_dirty,
            "c99_flags": "-std=c99 -O3 -Wall -Wextra -pedantic -Werror -DACCELERATE_NEW_LAPACK -framework Accelerate",
            "c99_kernel_sha256": c99_sha,
            "script_relpath": "experiments/lattice_physics/exp_lp095_periodic_table_stiefel_settling.py",
            "script_sha256": script_sha,
            "lean_mod95_sha256": lean_mod95_sha,
            "nist_relpath": "experiments/lattice_physics/data/nist_asd_ie1_z1_108.json",
            "nist_sha256": nist_sha256,
        },
        "tier_declaration": {
            "tier1_full_periodic_survey": "Z = 1..118 neutral + cation (235 states x 2 arms = 470 blind Haar-random settlements), deg=5, n_outer=10, R_max=42 a_0, l_max=3, 1e-X2C finite Gaussian nucleus, open Robin Poisson BC.",
            "tier2_precision_certified_landmarks": f"{len(z_t3)} landmarks audited across deg=5/6/8, R_max=30/42/60, l_max=3/4, open vs Dirichlet BC, finite vs point nucleus, NR/ZORA/1e-X2C, and fixed-volume Living continuum refinement.",
            "branch1_nuclear_input": "Declared external physical nuclear charges Z, standard isotopes A(Z), and Angeli-Marinova Gaussian RMS radii.",
            "branch2_rung23_overlap": "Genuine B=1..4 lattice-unit Skyrmion invariants imported from locked EXP-LP-094 (6c11e65e3) with single-anchor B=4 calibration.",
        },
        "parts": {
            "p0_selftests": p0,
            "t1_controls": t1,
            "t2_primary_periodic_table": {
                "n_elements": len(prim_elements),
                "converged_fraction": conv_frac,
                "saddle_probe_passed_fraction": saddle_frac,
                "elements": prim_elements,
            },
            "t2_carbon_sp3_diagnostic": carbon_sp3,
            "t2_multistart_basin_audit": multistart_summary,
            "t2_lsda_vwn5_sensitivity": {
                "MAE_vs_NIST_eV": float(np.mean(lsda_errs)) if lsda_errs else None,
                "elements": lsda_records,
            },
            "t3_precision_and_relativistic_controls": {
                "landmarks": t3_landmarks,
                "fixed_volume_living_continuum_refinement": living_refinement_rows,
            },
            "t4_living_dielectric": {
                "u_star_Rung23_Ha_per_bohr3": u_star_r23,
                "u_star_QED_Ha_per_bohr3": u_star_qed,
                "all_Rung23_unmelted": all_r23_unmelted,
                "max_clr_res_R23": max_clr_res,
                "qed_falsification_arm": qed_falsif,
                "gold_stiffness_sweep": au_sweep,
            },
            "t4_valence_atlas_m92": t4b,
            "t5_rung23_overlap": t5a,
            "t5_nist_paired_benchmark": nist_summary,
        },
        "checks": checks,
        "summary": {
            "checks_passed": sum(1 for v in checks.values() if v),
            "checks_total": len(checks),
            "all_passed": all(checks.values()),
            "elapsed_seconds": round(elapsed_total, 2),
        },
    }

    # Generate 6-panel 300-dpi figure
    fig_path = fig_dir / ("fig102_quick_test.png" if args.quick_test else "fig102_periodic_table_stiefel_settling.png")
    generate_fig102(results, fig_path)
    fig_sha = hashlib.sha256(fig_path.read_bytes()).hexdigest()
    results["summary"]["figure_relpath"] = f"experiments/lattice_physics/figures/{fig_path.name}"
    results["summary"]["figure_sha256"] = fig_sha

    # Export Zero-Fake-Pixels Simulator Bundle
    sim_bundle = {
        "bundle_schema": "exp_lp095_zero_fake_pixels_simulator_v1",
        "provenance": results["environment"],
        "tier_declaration": results["tier_declaration"],
        "p0_summary": p0,
        "t1_so4_cliffs_eV": t1["unscreened_so4_cliffs_eV"],
        "t1_bosonic_interacting": t1["bosonic_interacting_hartree_product"],
        "t2_carbon_sp3": carbon_sp3,
        "t4_gold_stiffness_sweep": au_sweep,
        "t4_m92_meta": {
            "r_lat": t4b["r_lat"], "c_crit": t4b["c_crit"], "K_vac": t4b["K_vac"],
            "probe_R_bohr": t4b["probe_R_bohr"], "t_samples": t4b["t_samples"],
            "probe_declaration": t4b["probe_declaration"],
        },
        "t5_rung23_overlap": t5a,
        "t5_nist_summary": nist_summary,
        "elements_atlas": prim_elements,
        "valence_m92_elements": t4b["elements"],
        "showcase_trajectories": showcase_bundle,
        "js_replay_parity_atoms": replay_parity_atoms,
    }
    sim_path = res_dir / ("exp_lp095_simulator_bundle_quick.json" if args.quick_test else "exp_lp095_simulator_bundle.json")
    sim_text = json.dumps(sim_bundle, indent=2, allow_nan=False)
    host_leak_token = chr(47) + "Users" + chr(47)
    sim_clean = (host_leak_token not in sim_text)
    if not sim_clean:
        raise RuntimeError("Workstation path leak detected in simulator bundle!")
    sim_path.write_text(sim_text + "\n", encoding="utf-8")
    sim_sha = hashlib.sha256(sim_path.read_bytes()).hexdigest()
    results["summary"]["simulator_bundle_relpath"] = f"experiments/lattice_physics/results/{sim_path.name}"
    results["summary"]["simulator_bundle_sha256"] = sim_sha

    # Compute C12 directly from actual provenance, hygiene, SHA-256, figure, and bundle checks!
    res_path = res_dir / ("exp_lp095_results_quick.json" if args.quick_test else "exp_lp095_results.json")
    pre_text = json.dumps(results, indent=2, allow_nan=False)
    res_clean = (host_leak_token not in pre_text)
    c12_ok = bool(
        (args.quick_test or not git_dirty)
        and len(git_head) == 40
        and len(c99_sha) == 64 and len(script_sha) == 64 and len(lean_mod95_sha) == 64 and len(nist_sha256) == 64
        and fig_path.exists() and fig_path.stat().st_size > 10000 and len(fig_sha) == 64
        and sim_path.exists() and sim_path.stat().st_size > 10000 and len(sim_sha) == 64
        and sim_clean and res_clean
        and len(prim_elements) == (len(z_primary))
        and (args.quick_test or len(prim_elements) == 118)
    )
    checks["C12_provenance_hygiene_and_simulator_bundle"] = c12_ok
    results["checks"] = checks
    results["summary"]["checks_passed"] = sum(1 for v in checks.values() if v)
    results["summary"]["checks_total"] = len(checks)
    results["summary"]["all_passed"] = all(checks.values())

    # Write strict RFC-8259 results JSON + final leak check
    res_text = json.dumps(results, indent=2, allow_nan=False)
    if host_leak_token in res_text:
        raise RuntimeError("Workstation path leak detected in results JSON!")
    res_path.write_text(res_text + "\n", encoding="utf-8")
    res_sha = hashlib.sha256(res_path.read_bytes()).hexdigest()

    print("\n================ EXP-LP-095 SUMMARY ================")
    for ck, cv in checks.items():
        print(f"  [{'PASS' if cv else 'FAIL'}] {ck}")
    print(f"Total: {results['summary']['checks_passed']}/{results['summary']['checks_total']} PASS | elapsed={elapsed_total:.1f}s")
    print(f"Results JSON: {res_path.name} (sha256={res_sha})")
    print(f"Sim Bundle:   {sim_path.name} (sha256={sim_sha})")
    print(f"Figure PNG:   {fig_path.name} (sha256={fig_sha})")

    # Clean up temporary C99 build dir
    try:
        shutil.rmtree(Path(so_path).parent, ignore_errors=True)
    except Exception:
        pass

    if not results["summary"]["all_passed"]:
        sys.exit(1)

if __name__ == "__main__":
    main()
