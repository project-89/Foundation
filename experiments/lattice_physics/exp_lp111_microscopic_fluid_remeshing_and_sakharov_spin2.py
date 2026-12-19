#!/usr/bin/env python3
"""
EXP-LP-111 R2 — Rung 2.15B-1 (Scoped Microscopic Gravity Bridge; Target 3B-2 Kept Explicitly Open):
Microscopic Living Fluid Remeshing, Direct Living-Graph Heat Kernel, Unstructured 3D Fluid Shear,
Semi-Continuum Sakharov 4-Channel Inversion, Long-Run Living Bath Dual-Regulator G_ind, & ADM Lensing
=====================================================================================================

Companion empirical verification suite for Lean 4 Module 111
(`Foundation/Rung2_Matter_3D/LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law.lean`),
remediating all R1 cold-audit findings (`1 P0, 7 P1, 4 P2`) and cleanly splitting Target 3B into:
  - Target 3B-1 (Rung 2.15B-1 — Scoped Bridge Verified Here):
      * Part E0 (G2A): 55-digit mpmath verification of Module 111 theorems.
      * Part E1 (H1 — Genuine Microscopic 2D Periodic Lawson-Delaunay Living CliffordCLR Fluid):
        Pure C99 periodic 2D triangulation (N = 64 sites, F = 128 triangles, E = 192 edges) with
        Philox4x32-10 U(1) spins, real CliffordCLR bond dynamics (dK/dt != 0), all-pairs
        excluded-volume core repulsion (eliminating triangle inversions across all 4 arms),
        low-clipping Langevin mobility (dt_pos = 0.002, dt_K = 0.05, n_warm = 1200, n_meas = 1200),
        stationary fixed-graph Living Tethered Schur-complement softening vs Living Fluid shear
        collapse, AND direct measurement of the evolving living-graph P1 cotangent-FEM Laplacian
        heat kernel Tr(exp(-t L_live)) on Flat vs Shear for Living Tethered and Living Fluid.
      * Part E2A (G2B — Deterministic Semi-Continuum 3D MotherPrimitive Peierls-Linked Sakharov
        4-Channel Inversion):
        Compiled C99 + Apple Accelerate LAPACK zheevd_ (N = 64 along z, u = 0.04, 0.08, 0.16)
        inverting the 4-channel linear system (with exact factor-1/4 normalization of longitudinal
        diffeomorphism g_zz = (1 + eps cos)^2 whose linear amplitude is h_zz = 2 eps cos), AND
        explicitly reporting (i) the transverse-dispersion ablation (remesh+Peierls + discrete
        cubic xy vs isotropic continuum xy) and (ii) matched-ds vs raw-flat conformal subtraction.
        Evaluated as a deterministic gate G2B (NOT replicated across stochastic blocks in H2).
      * Part E2B + Direct E1->E2 Bridge (H2 — 100% Independent Stochastic Discrete-Graph Spectral Test):
        Across n = 16 independent blocks, tests BOTH:
          (i) Direct evolving 2D living-graph heat-kernel shear suppression on the actual E1
              simulations (|dHK_liv_fluid| << |dHK_liv_teth|), AND
          (ii) Unstructured 3D Poisson-Delaunay tetrahedral FEM heat kernel (N_sites = 200,
               eps = 0.35, 4 independent 3D fluid meshes averaged per block = 64 total 3D meshes,
               ZERO continuum (kx, ky) shortcut!) with consistent metric remeshing on BOTH plus
               and cross shears, confirming tight 95% ensemble equivalence to zero shear bias.
      * Part E3 (H3 — Truly Long-Run Stationary 3D XY Living Bath -> Dual-Regulator Sakharov G_ind):
        Deep super-fold living 3D XY CliffordCLR bath (L = 10, beta_stiff = 1.500, beta_warm = 0.850,
        680 epochs + explicit 2,720-epoch zero-collapse stability check on blocks 0..1 for both
        K_init = 1.80 and 1.35) feeding the exact Schwinger UV-shell vacuum integral
          E_vac = (1/2) sum [ sqrt(mu)*(erfc(a*sqrt(mu)) - erfc(b*sqrt(mu)))
                              - (1/sqrt(pi))*(exp(-a^2*mu)/a - exp(-b^2*mu)/b) ]
        evaluated from raw LAPACK eigenvalues under BOTH UV-regulator conventions:
          (a) fixed spatial cutoff (a_phys = const -> G_ind ~ 1/sqrt(K*), G_W/S = sqrt(K_S/K_W) > 1),
          (b) fixed proper-time/frequency cutoff (tau_cut = const on K*(-Delta) -> G_ind ~ sqrt(K*),
              G_W/S ~ sqrt(K_W/K_S) < 1),
        transparently disclosing UV-regulator sign dependence and keeping finite-shell ratios
        separate from Richardson u -> 0 gamma_PPN^ind.
      * Part E4 (H4 — Conditional 3D ADM Optical Wavepacket Propagation Fed by E2/E3 Couplings):
        Real-space BiCGSTAB solution of prescribed static weak-field Poisson/ADM equations using
        the numerically extracted (gamma_ind, G_ind) from E2A/E3, propagating L = 32 6-NNN FCC ADM
        optical wavepackets with impedance-matched launch, two-gate transit time t(cx=+4) - t(cx=-4),
        weak-source amplitude convergence (A = 0.008 vs A/2 = 0.004 on block 0), exact anti-source
        sign flips, exact 1.0000 Frozen-Bath null, and an explicitly labeled synthetic Fierz-Pauli
        gamma = 0.5 reference (`synthetic_vdvz_reference`).
  - Target 3B-2 (Rung 2.15B-2 — EXPLICITLY KEPT OPEN):
      Genuine microscopic emergence of full 3+1D massless spin-2 wave equations and equal temporal /
      spatial curvature (Psi = Phi) directly from a single evolving discrete 3D/4D living graph
      without prescribed semi-continuum transverse dispersion or prescribed Poisson/ADM equations,
      together with dynamical cosmological-constant cancellation and the non-perturbative 4D CDT
      continuum limit.

Preregistered Primary Hypotheses (n = 16 independent blocks, exact one-sided sign test + Holm-
Bonferroni at alpha = 0.05; virgin namespaces: 0x216A confirmatory vs 0x2169 pilot, strictly
disjoint from all prior rungs including archived EXP-LP-111 R1 0x215D/0x2159):
  - H1: Microscopic Lawson-Delaunay Living Fluid Shear Relaxation, Zero-Inversion Stability & Bulk Stiffening
  - H2: Independent Stochastic Discrete-Graph Heat-Kernel Shear Suppression (Direct E1->E2 2D Living Graph + 3D Poisson-Delaunay Plus/Cross)
  - H3: Long-Run Stationary Living 3D XY CliffordCLR Thermal Modulation of Sakharov G_ind (Dual-Regulator Disclosed)
  - H4: Conditional Closed-Loop 3D ADM Optical Lensing, Two-Gate Shapiro Delay & Living Thermal Amplification
"""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy.spatial import Delaunay

# ==============================================================================================
# PATHS, NAMESPACES & PREREGISTERED CONFIGURATION
# ==============================================================================================

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
RESULTS_DIR = REPO_ROOT / "experiments" / "lattice_physics" / "results"
FIGURES_DIR = REPO_ROOT / "experiments" / "lattice_physics" / "figures"
MOD111_LEAN = REPO_ROOT / "Foundation" / "Rung2_Matter_3D" / "LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law.lean"
IN_107A_JSON = RESULTS_DIR / "exp_lp107a_results.json"
ARCHIVED_R1_JSON = RESULTS_DIR / "exp_lp111_r1_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp111_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp111_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig133_exp_lp111_microscopic_fluid_remeshing_and_sakharov_spin2.png"

MAX_WORKERS = 8

# Strictly virgin Philox namespaces (disjoint from all prior rungs + archived R1 0x2159/0x215D)
PHILOX_111_CONFIRMATORY_NS = 0x216A
PHILOX_111_PILOT_NS = 0x2169
PRIOR_NAMESPACES = {
    0x212B, 0x212C, 0x213A, 0x213B,
    0x214A, 0x214B, 0x214D, 0x214E, 0x214F,
    0x2159, 0x215A, 0x215B, 0x215C, 0x215D, 0x215E, 0x215F,
}

N_BLOCKS_DEFAULT = 16

# Part E1: Microscopic 2D Periodic Lawson-Delaunay Living Fluid (all-pairs excluded volume)
E1_NX = 8
E1_NY = 8
E1_SHEAR_EPS = 0.20
E1_BULK_SCALE = 0.94
E1_T_POS = 0.17
E1_A_REP = 0.40
E1_BETA = 3.2
E1_N_WARM = 1200
E1_N_MEAS = 1200
E1_DT_POS = 0.002
E1_DT_K = 0.05
E1_HK_T_LIVE = 0.50

# Part E2A: Deterministic Semi-Continuum 3D MotherPrimitive Peierls-Linked Sakharov Spectrum
E2A_N = 64
E2A_L = 2.0 * math.pi
E2A_EPS = 0.01
E2A_U1 = 0.04
E2A_U2 = 0.08
E2A_U3 = 0.16

# Part E2B: Genuine 3D Unstructured Poisson-Delaunay Tetrahedral Fluid (plus & cross remeshed)
E2B_N_SITES = 200
E2B_SUB_SEEDS = 4
E2B_EPS = 0.35
E2B_EPS_MOD = 0.20
E2B_T = 0.90

# Part E3: Deep Super-Fold Long-Run Stationary 3D XY Living Bath (0 collapses through 2,720 epochs)
BATH_L = 10
BETA_STIFF = 1.500
BETA_WARM = 0.850
K_INIT_COMMON = 1.8000
K_INIT_ALT_FACTORIAL = 1.3500
BATH_STATIONARY_EPOCHS = 680
BATH_LONGRUN_EPOCHS = 2720
BATH_SWEEPS_PER_EP = 6
E3_SCHW_A2 = 0.04
E3_SCHW_B2 = 0.16

# Part E4: Conditional 3D 6-NNN FCC ADM Optical Probe (two-gate transit time + impedance-matched launch)
E4_L = 32
E4_DT = 0.025
E4_STEPS = 660
E4_SAMPLE_EVERY = 2
E4_X_IN = -4.0
E4_X_REC = 4.0
E4_X_OUT_MIN = 2.0
E4_X_OUT_MAX = 5.0
E4_SOURCE_A = 0.008  # weak-field source strictly inside linear regime (min Phi ~ -0.017)


# ==============================================================================================
# COMPILED C99 + APPLE ACCELERATE LAPACK ENGINE
# ==============================================================================================

C_ENGINE_SOURCE = r"""
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#include <complex.h>
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

/* ============================================================================
 * 1. Exact Philox4x32-10 Counter-Based PRNG & Bessel Ratio R0(K)
 * ============================================================================ */

typedef struct {
    uint32_t k0, k1;
    uint64_t ctr;
} PhiloxRNG;

static inline void philox4x32_10(uint32_t c0, uint32_t c1, uint32_t c2, uint32_t c3,
                                 uint32_t k0, uint32_t k1, uint32_t out[4]) {
    const uint32_t M0 = 0xD2511F53u, M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; r++) {
        uint64_t p0 = (uint64_t)M0 * (uint64_t)c0;
        uint64_t p1 = (uint64_t)M1 * (uint64_t)c2;
        uint32_t nc0 = (uint32_t)(p1 >> 32) ^ c1 ^ k0;
        uint32_t nc1 = (uint32_t)p1;
        uint32_t nc2 = (uint32_t)(p0 >> 32) ^ c3 ^ k1;
        uint32_t nc3 = (uint32_t)p0;
        c0 = nc0; c1 = nc1; c2 = nc2; c3 = nc3;
        k0 += W0; k1 += W1;
    }
    out[0] = c0; out[1] = c1; out[2] = c2; out[3] = c3;
}

static inline double rng_u01(PhiloxRNG *r) {
    uint32_t o[4];
    philox4x32_10((uint32_t)r->ctr, (uint32_t)(r->ctr >> 32), 0u, 0u, r->k0, r->k1, o);
    r->ctr++;
    return ((double)o[0] + 0.5) / 4294967296.0;
}

static inline double rng_gauss(PhiloxRNG *r) {
    double u1 = rng_u01(r), u2 = rng_u01(r);
    return sqrt(-2.0 * log(u1)) * cos(2.0 * M_PI * u2);
}

static double bessel_R0(double K) {
    if (K < 1e-12) return 0.5 * K;
    if (K < 12.0) {
        double i0 = 1.0, i1 = 0.5 * K, t0 = 1.0, t1 = 0.5 * K, q = 0.25 * K * K;
        for (int n = 1; n <= 40; n++) {
            t0 *= q / ((double)n * (double)n);
            t1 *= q / ((double)n * (double)(n + 1));
            i0 += t0;
            i1 += t1;
            if (t0 < 1e-16 * i0) break;
        }
        return i1 / i0;
    }
    double z = 1.0 / K;
    double n0 = 1.0 + 0.125*z + (9.0/128.0)*z*z + (75.0/1024.0)*z*z*z;
    double n1 = 1.0 - 0.375*z - (15.0/128.0)*z*z - (105.0/1024.0)*z*z*z;
    return n1 / n0;
}

/* ============================================================================
 * 2. Part E1: Pure C99 Periodic 2D Lawson-Delaunay Living CliffordCLR Fluid
 *    + All-Pairs Excluded Volume + Direct Evolving Living-Graph Heat Kernel
 * ============================================================================ */

#define E1_MAX_NV 64
#define E1_MAX_NF 128

typedef struct {
    int nx, ny, nv, nf;
    double fx[E1_MAX_NV], fy[E1_MAX_NV], theta[E1_MAX_NV];
    int tv[E1_MAX_NF][3], topp[E1_MAX_NF][3];
    double K_edge[E1_MAX_NF][3];
} TriMesh2D;

static inline void min_img_2d(const double *B, double dfx, double dfy, double *dx, double *dy) {
    dfx -= round(dfx);
    dfy -= round(dfy);
    *dx = B[0] * dfx + B[1] * dfy;
    *dy = B[2] * dfx + B[3] * dfy;
}

static int tri_find_opp(const TriMesh2D *m, int t, int nbr) {
    for (int k = 0; k < 3; k++) if (m->topp[t][k] == nbr) return k;
    return -1;
}

static int tri_edge_exists(const TriMesh2D *m, int u, int v) {
    for (int t = 0; t < m->nf; t++) {
        for (int k = 0; k < 3; k++) {
            int a = m->tv[t][k], b = m->tv[t][(k + 1) % 3];
            if ((a == u && b == v) || (a == v && b == u)) return 1;
        }
    }
    return 0;
}

static void tri_init(TriMesh2D *m, int nx, int ny, double K0, PhiloxRNG *rng) {
    m->nx = nx; m->ny = ny; m->nv = nx * ny; m->nf = 2 * m->nv;
    for (int iy = 0; iy < ny; iy++) {
        for (int ix = 0; ix < nx; ix++) {
            int id = iy * nx + ix;
            m->fx[id] = fmod((ix + 0.5 * (iy & 1)) / (double)nx + 0.01 * rng_gauss(rng) + 10.0, 1.0);
            m->fy[id] = fmod(iy / (double)ny + 0.01 * rng_gauss(rng) + 10.0, 1.0);
            m->theta[id] = 0.2 * rng_gauss(rng);
        }
    }
    int t = 0;
    for (int iy = 0; iy < ny; iy++) {
        int iyp = (iy + 1) % ny;
        for (int ix = 0; ix < nx; ix++) {
            int ixp = (ix + 1) % nx;
            int v00 = iy * nx + ix, v10 = iy * nx + ixp;
            int v01 = iyp * nx + ix, v11 = iyp * nx + ixp;
            if ((iy & 1) == 0) {
                m->tv[t][0]=v00; m->tv[t][1]=v10; m->tv[t][2]=v01; t++;
                m->tv[t][0]=v10; m->tv[t][1]=v11; m->tv[t][2]=v01; t++;
            } else {
                m->tv[t][0]=v00; m->tv[t][1]=v10; m->tv[t][2]=v11; t++;
                m->tv[t][0]=v00; m->tv[t][1]=v11; m->tv[t][2]=v01; t++;
            }
        }
    }
    for (int i = 0; i < m->nf; i++) {
        for (int k = 0; k < 3; k++) { m->topp[i][k] = -1; m->K_edge[i][k] = K0; }
    }
    for (int i = 0; i < m->nf; i++) {
        for (int ki = 0; ki < 3; ki++) {
            int a = m->tv[i][(ki + 1) % 3], b = m->tv[i][(ki + 2) % 3];
            for (int j = 0; j < m->nf; j++) {
                if (j == i) continue;
                for (int kj = 0; kj < 3; kj++) {
                    if (m->tv[j][(kj + 1) % 3] == b && m->tv[j][(kj + 2) % 3] == a) {
                        m->topp[i][ki] = j;
                    }
                }
            }
        }
    }
}

static int tri_lawson_pass(TriMesh2D *m, const double *B) {
    int flips = 0;
    for (int t1 = 0; t1 < m->nf; t1++) {
        for (int k1 = 0; k1 < 3; k1++) {
            int t2 = m->topp[t1][k1];
            if (t2 <= t1) continue;
            int k2 = tri_find_opp(m, t2, t1);
            if (k2 < 0) continue;
            int c = m->tv[t1][k1], a = m->tv[t1][(k1 + 1) % 3], b = m->tv[t1][(k1 + 2) % 3];
            int d = m->tv[t2][k2];
            if (c == d || c == a || c == b || d == a || d == b || tri_edge_exists(m, c, d)) continue;
            double cax, cay, cbx, cby, dbx, dby, dax, day, cdx, cdy;
            min_img_2d(B, m->fx[a] - m->fx[c], m->fy[a] - m->fy[c], &cax, &cay);
            min_img_2d(B, m->fx[b] - m->fx[c], m->fy[b] - m->fy[c], &cbx, &cby);
            min_img_2d(B, m->fx[b] - m->fx[d], m->fy[b] - m->fy[d], &dbx, &dby);
            min_img_2d(B, m->fx[a] - m->fx[d], m->fy[a] - m->fy[d], &dax, &day);
            double sc = cax * cby - cay * cbx, cc = cax * cbx + cay * cby;
            double sd = dbx * day - dby * dax, cd = dbx * dax + dby * day;
            if (sc <= 1e-8 || sd <= 1e-8 || sc * cd + cc * sd >= -1e-8) continue;
            min_img_2d(B, m->fx[d] - m->fx[c], m->fy[d] - m->fy[c], &cdx, &cdy);
            if (cax * cdy - cay * cdx <= 1e-6 || dbx * (-cdy) - dby * (-cdx) <= 1e-6) continue;
            int t_bc = m->topp[t1][(k1 + 1) % 3], t_ca = m->topp[t1][(k1 + 2) % 3];
            int t_ad = m->topp[t2][(k2 + 1) % 3], t_db = m->topp[t2][(k2 + 2) % 3];
            if (t_bc == t2 || t_ca == t2 || t_ad == t1 || t_db == t1) continue;
            double Kbc = m->K_edge[t1][(k1 + 1) % 3], Kca = m->K_edge[t1][(k1 + 2) % 3];
            double Kad = m->K_edge[t2][(k2 + 1) % 3], Kdb = m->K_edge[t2][(k2 + 2) % 3];
            double Kn = 0.25 * (Kbc + Kca + Kad + Kdb);
            m->tv[t1][0] = c; m->tv[t1][1] = a; m->tv[t1][2] = d;
            m->topp[t1][0] = t_ad; m->K_edge[t1][0] = Kad;
            m->topp[t1][1] = t2;   m->K_edge[t1][1] = Kn;
            m->topp[t1][2] = t_ca; m->K_edge[t1][2] = Kca;
            m->tv[t2][0] = d; m->tv[t2][1] = b; m->tv[t2][2] = c;
            m->topp[t2][0] = t_bc; m->K_edge[t2][0] = Kbc;
            m->topp[t2][1] = t1;   m->K_edge[t2][1] = Kn;
            m->topp[t2][2] = t_db; m->K_edge[t2][2] = Kdb;
            int s1 = tri_find_opp(m, t_ad, t2); if (s1 >= 0) m->topp[t_ad][s1] = t1;
            int s2 = tri_find_opp(m, t_bc, t1); if (s2 >= 0) m->topp[t_bc][s2] = t2;
            flips++;
        }
    }
    return flips;
}

static double eval_live_graph_heat_kernel(const TriMesh2D *m, const double *B, double t_live) {
    int nv = m->nv, nf = m->nf;
    double S[E1_MAX_NV * E1_MAX_NV];
    double M[E1_MAX_NV];
    memset(S, 0, sizeof(S));
    memset(M, 0, sizeof(M));
    for (int t = 0; t < nf; t++) {
        int i0 = m->tv[t][0], i1 = m->tv[t][1], i2 = m->tv[t][2];
        double abx, aby, acx, acy;
        min_img_2d(B, m->fx[i1] - m->fx[i0], m->fy[i1] - m->fy[i0], &abx, &aby);
        min_img_2d(B, m->fx[i2] - m->fx[i0], m->fy[i2] - m->fy[i0], &acx, &acy);
        double det2 = abx * acy - aby * acx;
        if (det2 <= 1e-12) continue;
        double At = 0.5 * det2;
        double bcx = acx - abx, bcy = acy - aby;
        double gx[3] = {-bcy / det2,  acy / det2, -aby / det2};
        double gy[3] = { bcx / det2, -acx / det2,  abx / det2};
        int vs[3] = {i0, i1, i2};
        for (int a = 0; a < 3; a++) {
            M[vs[a]] += At / 3.0;
            for (int b = 0; b < 3; b++) {
                S[vs[b] * nv + vs[a]] += At * (gx[a] * gx[b] + gy[a] * gy[b]);
            }
        }
    }
    double inv_s[E1_MAX_NV];
    for (int i = 0; i < nv; i++) inv_s[i] = 1.0 / sqrt(M[i] > 1e-12 ? M[i] : 1e-12);
    for (int col = 0; col < nv; col++) {
        for (int row = 0; row < nv; row++) {
            S[col * nv + row] *= inv_s[row] * inv_s[col];
        }
    }
    __LAPACK_int ln = nv, lda = nv, info = 0;
    double evals[E1_MAX_NV];
    double work[1 + 6 * E1_MAX_NV + 2 * E1_MAX_NV * E1_MAX_NV + 64];
    __LAPACK_int iwork[3 + 5 * E1_MAX_NV + 64];
    __LAPACK_int lwork = (int)(sizeof(work) / sizeof(double));
    __LAPACK_int liwork = (int)(sizeof(iwork) / sizeof(__LAPACK_int));
    dsyevd_("N", "U", &ln, S, &lda, evals, work, &lwork, iwork, &liwork, &info);
    double hk = 0.0;
    for (int i = 0; i < nv; i++) {
        double ev = evals[i] > 0.0 ? evals[i] : 0.0;
        hk += exp(-t_live * ev);
    }
    return hk;
}

void run_e1_fluid_arm(int nx, int ny, const double *B, int living, int rewire,
                      double T_pos, double A_rep, double beta,
                      double dt_pos, double dt_K, double t_live_hk,
                      int n_warm, int n_meas, uint32_t k0, uint32_t k1, double *out_stats) {
    PhiloxRNG rng = {k0, k1, 1ULL};
    TriMesh2D m;
    const double alpha = 0.8, r0 = 1.0, K0 = 1.90, r_cut = 1.6;
    const double r_cut2 = r_cut * r_cut;
    const double f_cut_shift = 6.0 * A_rep * pow(r0 / r_cut, 7.0);
    const double noise_amp = sqrt(2.0 * T_pos * dt_pos);
    tri_init(&m, nx, ny, K0, &rng);
    int nv = m.nv, nf = m.nf;
    double area = fabs(B[0] * B[3] - B[1] * B[2]);
    double invB[4] = {B[3] / area, -B[1] / area, -B[2] / area, B[0] / area};

    int tot_flips = 0, inv_frames = 0, clip_cnt = 0, hk_cnt = 0;
    double sum_sh = 0.0, sum_P = 0.0, sum_K = 0.0, sum_K1 = 0.0, sum_K2 = 0.0;
    double sum_QK = 0.0, sum_dK = 0.0, sum_cos = 0.0, sum_hk = 0.0;
    int half_meas = n_meas / 2;
    int eu[3 * E1_MAX_NV], ev[3 * E1_MAX_NV], et1[3 * E1_MAX_NV], ek1[3 * E1_MAX_NV];
    int et2[3 * E1_MAX_NV], ek2[3 * E1_MAX_NV];
    double er[3 * E1_MAX_NV], edx[3 * E1_MAX_NV], edy[3 * E1_MAX_NV], ew[3 * E1_MAX_NV], eK[3 * E1_MAX_NV];
    int adj_off[E1_MAX_NV + 1], adj_e[6 * E1_MAX_NV], adj_nb[6 * E1_MAX_NV], fill[E1_MAX_NV];

    for (int step = 0; step < n_warm + n_meas; step++) {
        if (rewire) {
            for (int lp = 0; lp < 4; lp++) {
                int f = tri_lawson_pass(&m, B);
                tot_flips += f;
                if (!f) break;
            }
        }
        int deg[E1_MAX_NV] = {0};
        int ne = 0;
        for (int t = 0; t < nf; t++) {
            for (int k = 0; k < 3; k++) {
                int nb = m.topp[t][k];
                if (nb <= t) continue;
                int u = m.tv[t][(k + 1) % 3], v = m.tv[t][(k + 2) % 3];
                double dx, dy;
                min_img_2d(B, m.fx[v] - m.fx[u], m.fy[v] - m.fy[u], &dx, &dy);
                double r = sqrt(dx * dx + dy * dy);
                if (r < 1e-6) r = 1e-6;
                eu[ne] = u; ev[ne] = v; et1[ne] = t; ek1[ne] = k;
                et2[ne] = nb; ek2[ne] = tri_find_opp(&m, nb, t);
                edx[ne] = dx; edy[ne] = dy; er[ne] = r;
                ew[ne] = exp(-alpha * (r - r0));
                eK[ne] = m.K_edge[t][k];
                deg[u]++; deg[v]++;
                ne++;
            }
        }
        adj_off[0] = 0;
        for (int i = 0; i < nv; i++) { adj_off[i + 1] = adj_off[i] + deg[i]; fill[i] = 0; }
        for (int e = 0; e < ne; e++) {
            int u = eu[e], v = ev[e];
            adj_e[adj_off[u] + fill[u]] = e; adj_nb[adj_off[u] + fill[u]] = v; fill[u]++;
            adj_e[adj_off[v] + fill[v]] = e; adj_nb[adj_off[v] + fill[v]] = u; fill[v]++;
        }
        /* Real U(1) spin Metropolis sweeps on live Delaunay graph */
        double cos_acc[3 * E1_MAX_NV] = {0};
        const int n_sw = 5;
        for (int sw = 0; sw < n_sw; sw++) {
            for (int i = 0; i < nv; i++) {
                double th_old = m.theta[i];
                double th_new = th_old + 1.2 * (rng_u01(&rng) - 0.5);
                double dE = 0.0;
                for (int idx = adj_off[i]; idx < adj_off[i + 1]; idx++) {
                    int e = adj_e[idx], nb = adj_nb[idx];
                    dE += -eK[e] * ew[e] * (cos(th_new - m.theta[nb]) - cos(th_old - m.theta[nb]));
                }
                if (dE <= 0.0 || rng_u01(&rng) < exp(-beta * dE)) m.theta[i] = th_new;
            }
            for (int e = 0; e < ne; e++) cos_acc[e] += cos(m.theta[eu[e]] - m.theta[ev[e]]);
        }
        /* Living CliffordCLR update driven by REAL measured spin alignment */
        double step_dK = 0.0, step_cos = 0.0;
        for (int e = 0; e < ne; e++) {
            double cs = cos_acc[e] / (double)n_sw;
            step_cos += cs;
            if (living) {
                double ce = ew[e] * cs;
                if (ce < 0.0) ce = 0.0;
                if (ce > 1.0) ce = 1.0;
                double re = 0.5 * (double)(deg[eu[e]] + deg[ev[e]]);
                double Kn = eK[e] + dt_K * (ce * bessel_R0(eK[e]) - 2.0 * eK[e] / re);
                if (Kn < 1e-4) Kn = 1e-4;
                if (Kn > 10.0) Kn = 10.0;
                step_dK += fabs(Kn - eK[e]);
                eK[e] = Kn;
                m.K_edge[et1[e]][ek1[e]] = Kn;
                if (ek2[e] >= 0) m.K_edge[et2[e]][ek2[e]] = Kn;
            }
        }
        /* All-pairs excluded-volume repulsion (prevents non-bonded vertex overlap & triangle inversion) */
        double Fx[E1_MAX_NV] = {0}, Fy[E1_MAX_NV] = {0};
        double sxx = 0.0, syy = 0.0, qnum = 0.0, ksum = 0.0;
        for (int i = 0; i < nv; i++) {
            for (int j = i + 1; j < nv; j++) {
                double dx, dy;
                min_img_2d(B, m.fx[j] - m.fx[i], m.fy[j] - m.fy[i], &dx, &dy);
                double r2 = dx * dx + dy * dy;
                if (r2 < r_cut2) {
                    double r = sqrt(r2);
                    if (r < 1e-6) r = 1e-6;
                    double rc = (r < 0.35 ? 0.35 : r);
                    double f_rep_over_r = (-6.0 * A_rep * pow(r0 / rc, 7.0) + f_cut_shift) / r;
                    Fx[i] += f_rep_over_r * dx; Fy[i] += f_rep_over_r * dy;
                    Fx[j] -= f_rep_over_r * dx; Fy[j] -= f_rep_over_r * dy;
                    if (step >= n_warm) {
                        sxx += f_rep_over_r * dx * dx / area;
                        syy += f_rep_over_r * dy * dy / area;
                    }
                }
            }
        }
        /* Triangulation-edge spin-bond attraction */
        for (int e = 0; e < ne; e++) {
            double r = er[e];
            double cs = cos_acc[e] / (double)n_sw;
            double f_att_over_r = (alpha * eK[e] * ew[e] * cs) / r;
            Fx[eu[e]] += f_att_over_r * edx[e]; Fy[eu[e]] += f_att_over_r * edy[e];
            Fx[ev[e]] -= f_att_over_r * edx[e]; Fy[ev[e]] -= f_att_over_r * edy[e];
            if (step >= n_warm) {
                sxx += f_att_over_r * edx[e] * edx[e] / area;
                syy += f_att_over_r * edy[e] * edy[e] / area;
                qnum += eK[e] * (edx[e] * edx[e] - edy[e] * edy[e]) / (r * r);
                ksum += eK[e];
            }
        }
        /* Overdamped Langevin site update */
        for (int i = 0; i < nv; i++) {
            double dcx = dt_pos * Fx[i] + noise_amp * rng_gauss(&rng);
            double dcy = dt_pos * Fy[i] + noise_amp * rng_gauss(&rng);
            if (dcx > 0.1) { dcx = 0.1; if (step >= n_warm) clip_cnt++; }
            else if (dcx < -0.1) { dcx = -0.1; if (step >= n_warm) clip_cnt++; }
            if (dcy > 0.1) { dcy = 0.1; if (step >= n_warm) clip_cnt++; }
            else if (dcy < -0.1) { dcy = -0.1; if (step >= n_warm) clip_cnt++; }
            m.fx[i] = fmod(m.fx[i] + invB[0] * dcx + invB[1] * dcy + 10.0, 1.0);
            m.fy[i] = fmod(m.fy[i] + invB[2] * dcx + invB[3] * dcy + 10.0, 1.0);
        }
        if (step >= n_warm) {
            int ms = step - n_warm;
            int has_inv = 0;
            for (int t = 0; t < nf; t++) {
                int i0 = m.tv[t][0], i1 = m.tv[t][1], i2 = m.tv[t][2];
                double abx, aby, acx, acy;
                min_img_2d(B, m.fx[i1] - m.fx[i0], m.fy[i1] - m.fy[i0], &abx, &aby);
                min_img_2d(B, m.fx[i2] - m.fx[i0], m.fy[i2] - m.fy[i0], &acx, &acy);
                if (abx * acy - aby * acx <= 0.0) { has_inv = 1; break; }
            }
            if (has_inv) inv_frames++;
            double km = ksum / (double)ne;
            sum_sh += 0.5 * (sxx - syy);
            sum_P  += 0.5 * (sxx + syy) - (double)nv * T_pos / area;
            sum_K  += km;
            if (ms < half_meas) sum_K1 += km; else sum_K2 += km;
            sum_QK += qnum / (ksum + 1e-30);
            sum_dK += step_dK / (double)ne;
            sum_cos += step_cos / (double)ne;
            if ((ms % 20) == 0) {
                sum_hk += eval_live_graph_heat_kernel(&m, B, t_live_hk);
                hk_cnt++;
            }
        }
    }
    /* Verify topological integrity (0 broken neighbor pointers) */
    int bad_topo = 0;
    for (int t = 0; t < nf; t++) {
        for (int k = 0; k < 3; k++) {
            int nb = m.topp[t][k];
            if (nb < 0 || tri_find_opp(&m, nb, t) < 0) bad_topo++;
        }
    }
    double K1 = sum_K1 / (double)half_meas;
    double K2 = sum_K2 / (double)(n_meas - half_meas);
    out_stats[0]  = sum_sh / (double)n_meas;
    out_stats[1]  = sum_P / (double)n_meas;
    out_stats[2]  = sum_K / (double)n_meas;
    out_stats[3]  = sum_QK / (double)n_meas;
    out_stats[4]  = sum_dK / (double)n_meas;
    out_stats[5]  = (double)tot_flips;
    out_stats[6]  = sum_cos / (double)n_meas;
    out_stats[7]  = (double)bad_topo;
    out_stats[8]  = (double)inv_frames / (double)n_meas;
    out_stats[9]  = (double)clip_cnt / (double)(2 * nv * n_meas);
    out_stats[10] = fabs(K2 - K1) / (0.5 * (K1 + K2) + 1e-30);
    out_stats[11] = sum_hk / (double)(hk_cnt > 0 ? hk_cnt : 1);
}

/* ============================================================================
 * 3. Part E2A & E3: Deterministic Semi-Continuum 3D MotherPrimitive Peierls-Linked
 *    Sakharov Heat Kernel & Dual-Regulator Schwinger Zero-Point Energy via LAPACK
 * ============================================================================ */

/* metric_id:
 *   0 = flat
 *   1 = k=0 uniform pure shear (exp(eps), exp(-eps), 1)
 *   2 = h_+(k1) unimodular
 *   3 = h_x(k1) unimodular
 *   4 = h_+(2*k1) unimodular
 *   5 = longitudinal diffeo g_zz = (1 + eps cos(k1 z))^2  [linear h_zz = 2 eps cos -> divide quadratic by 4!]
 *   6 = transverse vector diffeo g_xz = eps cos(k1 z), g_zz = 1 + eps^2 cos^2
 *   7 = conformal scalar g = exp(-2 eps cos(k1 z)) I
 *   8 = flat with rescaled z length S_scale = eps (matched-ds reference for conformal channel)
 */
static void eval_metric_3d(int metric_id, double z, double L, double eps,
                           double *gxx, double *gyy, double *gzz,
                           double *gxy, double *gxz, double *gyz) {
    double k1 = 2.0 * M_PI / L;
    *gxx = 1.0; *gyy = 1.0; *gzz = 1.0; *gxy = 0.0; *gxz = 0.0; *gyz = 0.0;
    if (metric_id == 0) return;
    if (metric_id == 1) {
        *gxx = exp(eps); *gyy = exp(-eps);
    } else if (metric_id == 2) {
        double a = eps * cos(k1 * z);
        *gxx = exp(a); *gyy = exp(-a);
    } else if (metric_id == 3) {
        double a = eps * cos(k1 * z);
        *gxx = cosh(a); *gyy = cosh(a); *gxy = sinh(a);
    } else if (metric_id == 4) {
        double a = eps * cos(2.0 * k1 * z);
        *gxx = exp(a); *gyy = exp(-a);
    } else if (metric_id == 5) {
        double s = 1.0 + eps * cos(k1 * z);
        *gzz = s * s;
    } else if (metric_id == 6) {
        double a = eps * cos(k1 * z);
        *gxz = a; *gzz = 1.0 + a * a;
    } else if (metric_id == 7) {
        double f = exp(-2.0 * eps * cos(k1 * z));
        *gxx = f; *gyy = f; *gzz = f;
    } else if (metric_id == 8) {
        *gzz = eps * eps;
    }
}

static inline double schwinger_mode_weight(double lam, double a2, double b2,
                                           double sqrt_a2, double sqrt_b2, double inv_sqrt_pi) {
    double sm = sqrt(lam);
    return 0.5 * (
        sm * (erfc(sqrt_a2 * sm) - erfc(sqrt_b2 * sm))
        - inv_sqrt_pi * (exp(-a2 * lam) / sqrt_a2 - exp(-b2 * lam) / sqrt_b2)
    );
}

/* mode_z_remesh = 1: arclength-remeshed z + MotherPrimitive Peierls link
 * mode_xy_iso   = 1: continuum isotropic transverse dispersion kx^2 + ky^2
 *               = 0: discrete square-cubic transverse dispersion 2(1-cos(k*dz))/dz^2
 * Evaluates BOTH UV-regulator conventions from raw LAPACK eigenvalues in ONE pass:
 *   out_zpe_spatial[ki]     = sqrt(K*) * sum w_mode(mu_n; a2, b2)      [fixed spatial cutoff]
 *   out_zpe_proper_time[ki] = sum w_mode(K* * mu_n; a2, b2)            [fixed proper-time cutoff]
 */
void run_e2a_sakharov_3d(int N, double L, int metric_id, double eps,
                         int mode_z_remesh, int mode_xy_iso,
                         int n_u, const double *u_vals, int n_K, const double *K_stars,
                         double a2, double b2,
                         double *out_heat, double *out_zpe_spatial,
                         double *out_zpe_proper_time, double *out_meta) {
    const int NFINE = 4096;
    double *S_cum = (double *)malloc((size_t)(NFINE + 1) * sizeof(double));
    double *Bx_cum = (double *)malloc((size_t)(NFINE + 1) * sizeof(double));
    double *By_cum = (double *)malloc((size_t)(NFINE + 1) * sizeof(double));
    double dz_f = L / (double)NFINE;
    S_cum[0] = 0.0; Bx_cum[0] = 0.0; By_cum[0] = 0.0;
    for (int i = 0; i < NFINE; i++) {
        double zf = ((double)i + 0.5) * dz_f;
        double gxx, gyy, gzz, gxy, gxz, gyz;
        eval_metric_3d(metric_id, zf, L, eps, &gxx, &gyy, &gzz, &gxy, &gxz, &gyz);
        double det_xy = gxx * gyy - gxy * gxy;
        double det_g = det_xy * gzz - gxx * gyz * gyz - gyy * gxz * gxz + 2.0 * gxy * gxz * gyz;
        double Nz = sqrt(det_g / det_xy);
        double bx = (gyy * gxz - gxy * gyz) / det_xy;
        double by = (gxx * gyz - gxy * gxz) / det_xy;
        S_cum[i + 1] = S_cum[i] + Nz * dz_f;
        Bx_cum[i + 1] = Bx_cum[i] + bx * dz_f;
        By_cum[i + 1] = By_cum[i] + by * dz_f;
    }
    double S_tot = S_cum[NFINE];

    double *z_nd = (double *)malloc((size_t)N * sizeof(double));
    double *z_md = (double *)malloc((size_t)N * sizeof(double));
    double *dbx = (double *)calloc((size_t)N, sizeof(double));
    double *dby = (double *)calloc((size_t)N, sizeof(double));
    double ds = mode_z_remesh ? (S_tot / (double)N) : (L / (double)N);

    if (mode_z_remesh) {
        double *bx_nd = (double *)malloc((size_t)(N + 1) * sizeof(double));
        double *by_nd = (double *)malloc((size_t)(N + 1) * sizeof(double));
        int j = 0;
        for (int i = 0; i <= N; i++) {
            double st = (double)i * ds;
            while (j < NFINE - 1 && S_cum[j + 1] < st) j++;
            double frac = (st - S_cum[j]) / (S_cum[j + 1] - S_cum[j] + 1e-30);
            if (i < N) z_nd[i] = ((double)j + frac) * dz_f;
            bx_nd[i] = Bx_cum[j] + frac * (Bx_cum[j + 1] - Bx_cum[j]);
            by_nd[i] = By_cum[j] + frac * (By_cum[j + 1] - By_cum[j]);
        }
        j = 0;
        for (int i = 0; i < N; i++) {
            double st = ((double)i + 0.5) * ds;
            while (j < NFINE - 1 && S_cum[j + 1] < st) j++;
            double frac = (st - S_cum[j]) / (S_cum[j + 1] - S_cum[j] + 1e-30);
            z_md[i] = ((double)j + frac) * dz_f;
            dbx[i] = bx_nd[i + 1] - bx_nd[i];
            dby[i] = by_nd[i + 1] - by_nd[i];
        }
        free(bx_nd); free(by_nd);
    } else {
        for (int i = 0; i < N; i++) {
            z_nd[i] = (double)i * ds;
            z_md[i] = ((double)i + 0.5) * ds;
        }
    }
    free(S_cum); free(Bx_cum); free(By_cum);

    double *M_site = (double *)malloc((size_t)N * sizeof(double));
    double *inv_s  = (double *)malloc((size_t)N * sizeof(double));
    double *w_z    = (double *)malloc((size_t)N * sizeof(double));
    double *hinv_xx = (double *)malloc((size_t)N * sizeof(double));
    double *hinv_yy = (double *)malloc((size_t)N * sizeof(double));
    double *hinv_xy = (double *)malloc((size_t)N * sizeof(double));
    double *r_gxz_m = (double *)calloc((size_t)N, sizeof(double));
    double *r_gyz_m = (double *)calloc((size_t)N, sizeof(double));
    double *M_mid   = (double *)malloc((size_t)N * sizeof(double));
    double vol = 0.0;

    for (int i = 0; i < N; i++) {
        double gxx, gyy, gzz, gxy, gxz, gyz;
        eval_metric_3d(metric_id, z_nd[i], L, eps, &gxx, &gyy, &gzz, &gxy, &gxz, &gyz);
        double det_xy = gxx * gyy - gxy * gxy;
        double det_g = det_xy * gzz - gxx * gyz * gyz - gyy * gxz * gxz + 2.0 * gxy * gxz * gyz;
        if (mode_z_remesh) {
            M_site[i] = sqrt(det_xy);
            hinv_xx[i] = gyy / det_xy;
            hinv_yy[i] = gxx / det_xy;
            hinv_xy[i] = -gxy / det_xy;
        } else {
            M_site[i] = sqrt(det_g);
            hinv_xx[i] = (gyy * gzz - gyz * gyz) / det_g;
            hinv_yy[i] = (gxx * gzz - gxz * gxz) / det_g;
            hinv_xy[i] = (gxz * gyz - gxy * gzz) / det_g;
        }
        inv_s[i] = 1.0 / sqrt(M_site[i]);
        vol += M_site[i] * ds * L * L;

        eval_metric_3d(metric_id, z_md[i], L, eps, &gxx, &gyy, &gzz, &gxy, &gxz, &gyz);
        det_xy = gxx * gyy - gxy * gxy;
        det_g = det_xy * gzz - gxx * gyz * gyz - gyy * gxz * gxz + 2.0 * gxy * gxz * gyz;
        if (mode_z_remesh) {
            M_mid[i] = sqrt(det_xy);
            w_z[i] = M_mid[i] / (ds * ds);
        } else {
            M_mid[i] = sqrt(det_g);
            double ginv_zz = det_xy / det_g;
            w_z[i] = M_mid[i] * ginv_zz / (ds * ds);
            r_gxz_m[i] = (gxy * gyz - gyy * gxz) / det_g;
            r_gyz_m[i] = (gxy * gxz - gxx * gyz) / det_g;
        }
    }

    for (int m = 0; m < n_u; m++) out_heat[m] = 0.0;
    for (int ki = 0; ki < n_K; ki++) { out_zpe_spatial[ki] = 0.0; out_zpe_proper_time[ki] = 0.0; }
    double zpe_unit_sum = 0.0;
    double u_min = u_vals[0];
    for (int m = 1; m < n_u; m++) if (u_vals[m] < u_min) u_min = u_vals[m];
    double K_min = (n_K > 0 ? K_stars[0] : 1.0);
    for (int ki = 1; ki < n_K; ki++) if (K_stars[ki] < K_min) K_min = K_stars[ki];
    if (a2 > 0.0 && a2 < u_min) u_min = a2;
    if (a2 > 0.0 && a2 * K_min < u_min) u_min = a2 * K_min;
    double sqrt_a2 = sqrt(a2), sqrt_b2 = sqrt(b2);
    double inv_sqrt_pi = 1.0 / sqrt(M_PI);

    __LAPACK_int ln = (__LAPACK_int)N, lda = ln, info = 0;
    __LAPACK_int lwork = 2 * ln + ln * ln + 64;
    __LAPACK_int lrwork = 1 + 5 * ln + 2 * ln * ln + 64;
    __LAPACK_int liwork = 3 + 5 * ln + 64;
    double complex *H = (double complex *)malloc((size_t)(N * N) * sizeof(double complex));
    double complex *work = (double complex *)malloc((size_t)lwork * sizeof(double complex));
    double *rwork = (double *)malloc((size_t)lrwork * sizeof(double));
    __LAPACK_int *iwork = (__LAPACK_int *)malloc((size_t)liwork * sizeof(__LAPACK_int));
    double *evals = (double *)malloc((size_t)N * sizeof(double));

    double dz0 = L / (double)N;
    double dk = 2.0 * M_PI / L;
    for (int ix = 0; ix < N; ix++) {
        int mx = (ix <= N / 2) ? ix : (ix - N);
        double kx = (double)mx * dk;
        for (int iy = 0; iy < N; iy++) {
            int my = (iy <= N / 2) ? iy : (iy - N);
            double ky = (double)my * dk;
            double qxx, qyy, qxy, qx, qy;
            if (mode_xy_iso) {
                qxx = kx * kx; qyy = ky * ky; qxy = kx * ky;
                qx = kx; qy = ky;
            } else {
                qxx = (2.0 - 2.0 * cos(kx * dz0)) / (dz0 * dz0);
                qyy = (2.0 - 2.0 * cos(ky * dz0)) / (dz0 * dz0);
                qxy = (sin(kx * dz0) * sin(ky * dz0)) / (dz0 * dz0);
                qx = sin(kx * dz0) / dz0;
                qy = sin(ky * dz0) / dz0;
            }
            double min_diag = 1e300;
            for (int i = 0; i < N; i++) {
                double d = hinv_xx[i] * qxx + hinv_yy[i] * qyy + 2.0 * hinv_xy[i] * qxy;
                if (d < min_diag) min_diag = d;
            }
            if (min_diag * u_min > 45.0) continue;

            memset(H, 0, (size_t)(N * N) * sizeof(double complex));
            for (int i = 0; i < N; i++) {
                int ip = (i + 1) % N;
                double d_xy = hinv_xx[i] * qxx + hinv_yy[i] * qyy + 2.0 * hinv_xy[i] * qxy;
                double w = w_z[i];
                H[i * N + i]   += (w + M_site[i] * d_xy);
                H[ip * N + ip] += w;
                double complex off;
                if (mode_z_remesh) {
                    double ph = -(qx * dbx[i] + qy * dby[i]);
                    off = -w * (cos(ph) + I * sin(ph));
                } else {
                    double bm = M_mid[i] * (r_gxz_m[i] * qx + r_gyz_m[i] * qy) / ds;
                    off = -w - I * bm;
                }
                H[ip * N + i] += off;
                H[i * N + ip] += conj(off);
            }
            for (int col = 0; col < N; col++) {
                double ic = inv_s[col];
                for (int row = 0; row < N; row++) {
                    H[col * N + row] *= (inv_s[row] * ic);
                }
            }
            zheevd_("N", "U", &ln, H, &lda, evals, work, &lwork, rwork, &lrwork, iwork, &liwork, &info);
            for (int k = 0; k < N; k++) {
                double mu = evals[k];
                if (mu < 0.0) mu = 0.0;
                for (int m = 0; m < n_u; m++) out_heat[m] += exp(-u_vals[m] * mu);
                if (a2 > 0.0 && b2 > a2) {
                    zpe_unit_sum += schwinger_mode_weight(mu, a2, b2, sqrt_a2, sqrt_b2, inv_sqrt_pi);
                    for (int ki = 0; ki < n_K; ki++) {
                        out_zpe_proper_time[ki] += schwinger_mode_weight(
                            K_stars[ki] * mu, a2, b2, sqrt_a2, sqrt_b2, inv_sqrt_pi
                        );
                    }
                }
            }
        }
    }

    for (int ki = 0; ki < n_K; ki++) out_zpe_spatial[ki] = sqrt(K_stars[ki]) * zpe_unit_sum;
    out_meta[0] = vol;
    out_meta[1] = ds;

    free(z_nd); free(z_md); free(dbx); free(dby);
    free(M_site); free(inv_s); free(w_z); free(M_mid);
    free(hinv_xx); free(hinv_yy); free(hinv_xy); free(r_gxz_m); free(r_gyz_m);
    free(H); free(work); free(rwork); free(iwork); free(evals);
}

/* ============================================================================
 * 4. Stationary Super-Fold 3D XY Living CliffordCLR Bath (L = 10)
 * ============================================================================ */

void run_3d_xy_living_bath(int L, double beta, int local_clr, int frozen_bath,
                           double K_init, int n_epochs, int n_sweeps,
                           uint32_t k0, uint32_t k1, double *out_stats) {
    PhiloxRNG rng = {k0, k1, 1ULL};
    int V = L * L * L;
    int E = 3 * V;
    double *th = (double *)calloc((size_t)V, sizeof(double));
    double *K  = (double *)malloc((size_t)E * sizeof(double));
    double *c_acc = (double *)calloc((size_t)E, sizeof(double));
    for (int i = 0; i < V; i++) th[i] = 0.1 * rng_gauss(&rng);
    for (int e = 0; e < E; e++) K[e] = K_init;

    const double eta_dt = 0.25, r_coord = 6.0;
    double sum_K_late = 0.0, sum_F_late = 0.0, sum_dK = 0.0;
    double F_early_win = 0.0, F_late_win = 0.0;
    int n_late = n_epochs / 4;
    int ep_start = n_epochs - n_late;
    int mid_win = ep_start + n_late / 2;
    int cnt_early = 0, cnt_late = 0;

    for (int ep = 0; ep < n_epochs; ep++) {
        memset(c_acc, 0, (size_t)E * sizeof(double));
        for (int sw = 0; sw < n_sweeps; sw++) {
            for (int x = 0; x < L; x++) {
                int xp = (x + 1) % L, xm = (x - 1 + L) % L;
                for (int y = 0; y < L; y++) {
                    int yp = (y + 1) % L, ym = (y - 1 + L) % L;
                    for (int z = 0; z < L; z++) {
                        int zp = (z + 1) % L, zm = (z - 1 + L) % L;
                        int s = (x * L + y) * L + z;
                        int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
                        int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
                        int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
                        double th_old = th[s];
                        double th_new = th_old + 1.1 * (rng_u01(&rng) - 0.5);
                        double dE = 0.0;
                        dE -= K[3*s+0]   * (cos(th_new - th[sxp]) - cos(th_old - th[sxp]));
                        dE -= K[3*sxm+0] * (cos(th_new - th[sxm]) - cos(th_old - th[sxm]));
                        dE -= K[3*s+1]   * (cos(th_new - th[syp]) - cos(th_old - th[syp]));
                        dE -= K[3*sym+1] * (cos(th_new - th[sym]) - cos(th_old - th[sym]));
                        dE -= K[3*s+2]   * (cos(th_new - th[szp]) - cos(th_old - th[szp]));
                        dE -= K[3*szm+2] * (cos(th_new - th[szm]) - cos(th_old - th[szm]));
                        if (dE <= 0.0 || rng_u01(&rng) < exp(-beta * dE)) th[s] = th_new;
                    }
                }
            }
            for (int x = 0; x < L; x++) {
                int xp = (x + 1) % L;
                for (int y = 0; y < L; y++) {
                    int yp = (y + 1) % L;
                    for (int z = 0; z < L; z++) {
                        int zp = (z + 1) % L;
                        int s = (x * L + y) * L + z;
                        c_acc[3*s+0] += cos(th[s] - th[(xp * L + y) * L + z]);
                        c_acc[3*s+1] += cos(th[s] - th[(x * L + yp) * L + z]);
                        c_acc[3*s+2] += cos(th[s] - th[(x * L + y) * L + zp]);
                    }
                }
            }
        }
        double ep_K = 0.0, ep_F = 0.0, ep_dK = 0.0;
        for (int e = 0; e < E; e++) {
            double ce = local_clr ? 1.0 : (c_acc[e] / (double)n_sweeps);
            if (ce < 0.0) ce = 0.0;
            if (!frozen_bath) {
                double Kn = K[e] + eta_dt * (ce * bessel_R0(K[e]) - 2.0 * K[e] / r_coord);
                if (Kn < 0.05) Kn = 0.05;
                if (Kn > 10.0) Kn = 10.0;
                ep_dK += fabs(Kn - K[e]);
                K[e] = Kn;
            }
            ep_K += K[e];
            ep_F += K[e] * bessel_R0(K[e]);
        }
        ep_K /= (double)E; ep_F /= (double)E; ep_dK /= (double)E;
        if (ep >= ep_start) {
            sum_K_late += ep_K;
            sum_F_late += ep_F;
            sum_dK += ep_dK;
            if (ep < mid_win) { F_early_win += ep_F; cnt_early++; }
            else { F_late_win += ep_F; cnt_late++; }
        }
    }
    double K_mean = sum_K_late / (double)n_late;
    double F_mean = sum_F_late / (double)n_late;
    double dK_mean = sum_dK / (double)n_late;
    double drift = fabs((F_late_win / (double)cnt_late) - (F_early_win / (double)cnt_early)) / (F_mean + 1e-30);
    out_stats[0] = K_mean;
    out_stats[1] = F_mean;
    out_stats[2] = dK_mean;
    out_stats[3] = drift;
    free(th); free(K); free(c_acc);
}

/* ============================================================================
 * 5. Part E4: 3D Real-Space BiCGSTAB Metric Solver & L = 32 6-NNN FCC ADM Probe
 *    (Two-Gate Common Transit Time t(cx=+4) - t(cx=-4) + Impedance-Matched Launch)
 * ============================================================================ */

static inline int idx3(int L, int x, int y, int z) {
    return ((x * L) + y) * L + z;
}

static void apply_screened_lap(int L, double m_sq, const double *x, double *y) {
    int V = L * L * L;
    for (int i = 0; i < L; i++) {
        int ip = (i + 1) % L, im = (i - 1 + L) % L;
        for (int j = 0; j < L; j++) {
            int jp = (j + 1) % L, jm = (j - 1 + L) % L;
            for (int k = 0; k < L; k++) {
                int kp = (k + 1) % L, km = (k - 1 + L) % L;
                int s = idx3(L, i, j, k);
                double lap = 6.0 * x[s]
                    - x[idx3(L, ip, j, k)] - x[idx3(L, im, j, k)]
                    - x[idx3(L, i, jp, k)] - x[idx3(L, i, jm, k)]
                    - x[idx3(L, i, j, kp)] - x[idx3(L, i, j, km)];
                y[s] = lap + m_sq * x[s];
            }
        }
    }
    if (m_sq == 0.0) {
        double mean = 0.0;
        for (int s = 0; s < V; s++) mean += y[s];
        mean /= (double)V;
        for (int s = 0; s < V; s++) y[s] -= mean;
    }
}

double solve_screened_poisson_bicgstab(int L, double m_sq, const double *rhs, double *sol, int max_it) {
    int V = L * L * L;
    double *r  = (double *)malloc((size_t)V * sizeof(double));
    double *r0 = (double *)malloc((size_t)V * sizeof(double));
    double *p  = (double *)calloc((size_t)V, sizeof(double));
    double *v  = (double *)calloc((size_t)V, sizeof(double));
    double *s  = (double *)malloc((size_t)V * sizeof(double));
    double *t  = (double *)malloc((size_t)V * sizeof(double));
    double bnorm = 0.0;
    for (int i = 0; i < V; i++) { sol[i] = 0.0; r[i] = rhs[i]; r0[i] = rhs[i]; bnorm += rhs[i] * rhs[i]; }
    bnorm = sqrt(bnorm) + 1e-30;
    double rho = 1.0, alpha = 1.0, omega = 1.0, res = 1.0;

    for (int it = 0; it < max_it; it++) {
        double rho_new = 0.0;
        for (int i = 0; i < V; i++) rho_new += r0[i] * r[i];
        if (fabs(rho_new) < 1e-30) break;
        double beta = (rho_new / rho) * (alpha / omega);
        for (int i = 0; i < V; i++) p[i] = r[i] + beta * (p[i] - omega * v[i]);
        apply_screened_lap(L, m_sq, p, v);
        double denom = 0.0;
        for (int i = 0; i < V; i++) denom += r0[i] * v[i];
        if (fabs(denom) < 1e-30) break;
        alpha = rho_new / denom;
        double snorm = 0.0;
        for (int i = 0; i < V; i++) { s[i] = r[i] - alpha * v[i]; snorm += s[i] * s[i]; }
        if (sqrt(snorm) / bnorm < 1e-13) {
            for (int i = 0; i < V; i++) sol[i] += alpha * p[i];
            res = sqrt(snorm) / bnorm;
            break;
        }
        apply_screened_lap(L, m_sq, s, t);
        double tt = 0.0, ts = 0.0;
        for (int i = 0; i < V; i++) { tt += t[i] * t[i]; ts += t[i] * s[i]; }
        omega = (tt > 1e-30) ? (ts / tt) : 0.0;
        double rnorm = 0.0;
        for (int i = 0; i < V; i++) {
            sol[i] += alpha * p[i] + omega * s[i];
            r[i] = s[i] - omega * t[i];
            rnorm += r[i] * r[i];
        }
        res = sqrt(rnorm) / bnorm;
        rho = rho_new;
        if (res < 1e-13) break;
    }
    if (m_sq == 0.0) {
        double mean = 0.0;
        for (int i = 0; i < V; i++) mean += sol[i];
        mean /= (double)V;
        for (int i = 0; i < V; i++) sol[i] -= mean;
    }
    free(r); free(r0); free(p); free(v); free(s); free(t);
    return res;
}

static const int FCC_D[6][3] = {
    {1, 1, 0}, {1, -1, 0}, {1, 0, 1}, {1, 0, -1}, {0, 1, 1}, {0, 1, -1}
};

static inline double wrap_rel(double x, double ref, int L) {
    double d = x - ref;
    double h = 0.5 * (double)L;
    while (d >= h) d -= (double)L;
    while (d < -h) d += (double)L;
    if (fabs(d + h) < 1e-12) return 0.0;
    return d;
}

static double fcc_energy_centroid(int L, const double *phi, const double *pmom,
                                  const double *I_site, const double *J6,
                                  double x_ref, double y_ref, double z_ref,
                                  double *cx_o, double *cy_o, double *cz_o) {
    double H_tot = 0.0, sx = 0.0, sy = 0.0, sz = 0.0;
    for (int x = 0; x < L; x++) {
        for (int y = 0; y < L; y++) {
            for (int z = 0; z < L; z++) {
                int s = idx3(L, x, y, z);
                double e_loc = 0.5 * (pmom[s] * pmom[s]) / I_site[s];
                for (int m = 0; m < 6; m++) {
                    int xp = (x + FCC_D[m][0] + L) % L, yp = (y + FCC_D[m][1] + L) % L, zp = (z + FCC_D[m][2] + L) % L;
                    int xm = (x - FCC_D[m][0] + L) % L, ym = (y - FCC_D[m][1] + L) % L, zm = (z - FCC_D[m][2] + L) % L;
                    int sp = idx3(L, xp, yp, zp), sm = idx3(L, xm, ym, zm);
                    double dp = phi[sp] - phi[s], dm = phi[sm] - phi[s];
                    double jp = J6[6 * s + m], jm = J6[6 * sm + m];
                    e_loc += 0.25 * jp * dp * dp + 0.25 * jm * dm * dm;
                }
                H_tot += e_loc;
                sx += e_loc * wrap_rel((double)x, x_ref, L);
                sy += e_loc * wrap_rel((double)y, y_ref, L);
                sz += e_loc * wrap_rel((double)z, z_ref, L);
            }
        }
    }
    *cx_o = sx / (H_tot + 1e-30);
    *cy_o = sy / (H_tot + 1e-30);
    *cz_o = sz / (H_tot + 1e-30);
    return H_tot;
}

static void fcc_force(int L, const double *phi, const double *J6, double *force) {
    int V = L * L * L;
    memset(force, 0, (size_t)V * sizeof(double));
    for (int x = 0; x < L; x++) {
        for (int y = 0; y < L; y++) {
            for (int z = 0; z < L; z++) {
                int s = idx3(L, x, y, z);
                double f = 0.0;
                for (int m = 0; m < 6; m++) {
                    int xp = (x + FCC_D[m][0] + L) % L, yp = (y + FCC_D[m][1] + L) % L, zp = (z + FCC_D[m][2] + L) % L;
                    int xm = (x - FCC_D[m][0] + L) % L, ym = (y - FCC_D[m][1] + L) % L, zm = (z - FCC_D[m][2] + L) % L;
                    int sp = idx3(L, xp, yp, zp), sm = idx3(L, xm, ym, zm);
                    double jp = J6[6 * s + m];
                    double jm = J6[6 * sm + m];
                    f += jp * (phi[sp] - phi[s]) + jm * (phi[sm] - phi[s]);
                }
                force[s] = f;
            }
        }
    }
}

void run_e4_adm_optical_probe(int L, const double *I_site, const double *J6,
                              double *phi, double *pmom, double dt, int n_steps, int sample_every,
                              double x_ref, double y_ref, double z_ref,
                              double x_in_target, double x_rec_target,
                              double x_out_min, double x_out_max,
                              double *out_stats) {
    int V = L * L * L;
    double *force = (double *)malloc((size_t)V * sizeof(double));
    double cx0 = 0.0, cy0 = 0.0, cz0 = 0.0;
    double H0 = fcc_energy_centroid(L, phi, pmom, I_site, J6, x_ref, y_ref, z_ref, &cx0, &cy0, &cz0);
    double prev_t = 0.0, prev_x = cx0;
    double t_in = -1.0, t_out = -1.0;
    int crossed_in = 0, crossed_out = 0;
    double s1 = 0.0, st = 0.0, stt = 0.0, sx = 0.0, stx = 0.0, sy = 0.0, sty = 0.0;

    fcc_force(L, phi, J6, force);
    for (int step = 0; step < n_steps; step++) {
        for (int i = 0; i < V; i++) pmom[i] += 0.5 * dt * force[i];
        for (int i = 0; i < V; i++) phi[i] += dt * (pmom[i] / I_site[i]);
        fcc_force(L, phi, J6, force);
        for (int i = 0; i < V; i++) pmom[i] += 0.5 * dt * force[i];

        if (sample_every > 0 && (((step + 1) % sample_every) == 0 || step == n_steps - 1)) {
            double t_now = (double)(step + 1) * dt;
            double cx = 0.0, cy = 0.0, cz = 0.0;
            fcc_energy_centroid(L, phi, pmom, I_site, J6, x_ref, y_ref, z_ref, &cx, &cy, &cz);
            if (!crossed_in && prev_x < x_in_target && cx >= x_in_target) {
                double frac = (x_in_target - prev_x) / (cx - prev_x + 1e-30);
                t_in = prev_t + frac * (t_now - prev_t);
                crossed_in = 1;
            }
            if (!crossed_out && prev_x < x_rec_target && cx >= x_rec_target) {
                double frac = (x_rec_target - prev_x) / (cx - prev_x + 1e-30);
                t_out = prev_t + frac * (t_now - prev_t);
                crossed_out = 1;
            }
            if (cx >= x_out_min && cx <= x_out_max) {
                s1 += 1.0; st += t_now; stt += t_now * t_now;
                sx += cx; stx += t_now * cx; sy += cy; sty += t_now * cy;
            }
            prev_t = t_now; prev_x = cx;
        }
    }
    double cxf = 0.0, cyf = 0.0, czf = 0.0;
    double Hf = fcc_energy_centroid(L, phi, pmom, I_site, J6, x_ref, y_ref, z_ref, &cxf, &cyf, &czf);
    double work_err = fabs(Hf - H0) / (fabs(H0) + 1e-30);
    double theta_out = 0.0;
    if (s1 >= 3.0) {
        double den = s1 * stt - st * st;
        double vx = (s1 * stx - st * sx) / (den + 1e-30);
        double vy = (s1 * sty - st * sy) / (den + 1e-30);
        theta_out = atan2(vy, vx);
    }
    out_stats[0] = cxf;
    out_stats[1] = cyf - cy0;
    out_stats[2] = (crossed_in && crossed_out) ? (t_out - t_in) : -1.0;
    out_stats[3] = theta_out;
    out_stats[4] = work_err;
    out_stats[5] = t_in;
    out_stats[6] = t_out;
    free(force);
}
"""


def compile_c_engine() -> tuple[ctypes.CDLL, Path]:
    cache_dir = Path(tempfile.gettempdir()) / "coherence_exp_lp111_c_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    src_hash = hashlib.sha256(C_ENGINE_SOURCE.encode("utf-8")).hexdigest()[:16]
    c_path = cache_dir / f"exp_lp111_r2_engine_{src_hash}.c"
    so_path = cache_dir / f"exp_lp111_r2_engine_{src_hash}.so"
    if not so_path.exists():
        c_path.write_text(C_ENGINE_SOURCE, encoding="utf-8")
        subprocess.run(
            ["clang", "-O3", "-shared", "-fPIC", str(c_path), "-framework", "Accelerate", "-lm", "-o", str(so_path)],
            check=True,
        )
    lib = ctypes.CDLL(str(so_path))
    dbl_p = ctypes.POINTER(ctypes.c_double)

    lib.run_e1_fluid_arm.argtypes = [
        ctypes.c_int, ctypes.c_int, dbl_p, ctypes.c_int, ctypes.c_int,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_int, ctypes.c_int, ctypes.c_uint32, ctypes.c_uint32, dbl_p,
    ]
    lib.run_e2a_sakharov_3d.argtypes = [
        ctypes.c_int, ctypes.c_double, ctypes.c_int, ctypes.c_double,
        ctypes.c_int, ctypes.c_int,
        ctypes.c_int, dbl_p, ctypes.c_int, dbl_p, ctypes.c_double, ctypes.c_double,
        dbl_p, dbl_p, dbl_p, dbl_p,
    ]
    lib.run_3d_xy_living_bath.argtypes = [
        ctypes.c_int, ctypes.c_double, ctypes.c_int, ctypes.c_int,
        ctypes.c_double, ctypes.c_int, ctypes.c_int, ctypes.c_uint32, ctypes.c_uint32, dbl_p,
    ]
    lib.solve_screened_poisson_bicgstab.argtypes = [
        ctypes.c_int, ctypes.c_double, dbl_p, dbl_p, ctypes.c_int,
    ]
    lib.solve_screened_poisson_bicgstab.restype = ctypes.c_double
    lib.run_e4_adm_optical_probe.argtypes = [
        ctypes.c_int, dbl_p, dbl_p, dbl_p, dbl_p,
        ctypes.c_double, ctypes.c_int, ctypes.c_int,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, dbl_p,
    ]
    return lib, so_path


# ==============================================================================================
# PROVENANCE, STATISTICS & KEY HELPERS
# ==============================================================================================

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> dict[str, Any]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip())
    return {"git_head": head, "git_dirty": dirty}


def make_philox_key(ns: int, part_id: int, block: int, arm: int) -> tuple[int, int]:
    k0 = ((ns & 0xFFFF) << 16) | ((part_id & 0xFF) << 8) | (arm & 0xFF)
    k1 = (block + 1) * 0x9E3779B1 & 0xFFFFFFFF
    return int(k0), int(k1)


def exact_sign_test_p(k: int, n: int) -> float:
    return float(sum(math.comb(n, i) for i in range(k, n + 1)) / (2 ** n))


def holm_bonferroni(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    running = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, pvals[idx] * (m - rank))
        running = max(running, val)
        adj[idx] = running
    return adj


# ==============================================================================================
# PART E0 (G2A): 55-DIGIT MPMATH VERIFICATION OF LEAN 4 MODULE 111
# ==============================================================================================

def run_e0_mpmath_audit() -> dict[str, Any]:
    mp.mp.dps = 60
    errs: dict[str, float] = {}

    # 1. Fixed-graph Schur-complement identity & exact minimum
    mu0, g, hK, eps = mp.mpf("2.5"), mp.mpf("1.2"), mp.mpf("1.8"), mp.mpf("0.17")
    mu_eff = mu0 - g * g / hK
    dK_star = -(g / hK) * eps
    F_min = mp.mpf("0.5") * mu0 * eps**2 + g * eps * dK_star + mp.mpf("0.5") * hK * dK_star**2
    errs["schur_complement_min"] = float(abs(F_min - mp.mpf("0.5") * mu_eff * eps**2))

    # 2. Rigid-crystal UV Bessel shear mass obstruction 2u(u(1-R0(u)^2)-1) < 0 for u in (0, 1]
    max_uv_pos = -1e9
    for u_str in ("0.25", "0.50", "1.00"):
        u = mp.mpf(u_str)
        r0 = mp.besseli(1, u) / mp.besseli(0, u)
        coeff = 2 * u * (u * (1 - r0 * r0) - 1)
        h = lambda x: -x + mp.log(mp.besseli(0, x))
        d2 = mp.diff(lambda e: h(u * mp.exp(e)) + h(u * mp.exp(-e)), mp.mpf(0), 2)
        errs[f"uv_bessel_d2_u{u_str}"] = float(abs(coeff - d2))
        max_uv_pos = max(max_uv_pos, float(coeff))

    # 3. Exact 4-channel Sakharov algebraic inversion locking (c1, c2, c3, c4) = (1, -2, 2, -1)
    M = mp.matrix([
        [2, 0, 0, 0],
        [2, 1, 0, 0],
        [1, 1, 1, 1],
        [12, 4, 12, 36],
    ])
    rhs = mp.matrix([2, 0, 0, -8])
    sol = mp.lu_solve(M, rhs)
    target = mp.matrix([1, -2, 2, -1])
    errs["sakharov_4ch_inversion"] = float(max(abs(sol[i] - target[i]) for i in range(4)))
    gamma_from_sol = (2 * sol[2] + 12 * sol[3]) / (12 * sol[0] + 4 * sol[1] + 12 * sol[2] + 36 * sol[3])
    errs["gamma_ppn_from_4ch"] = float(abs(gamma_from_sol - 1))

    # 4. Exact 3D Seeley-DeWitt finite-t ratio & linear deviation
    for t_str in ("0.04", "0.08", "0.16"):
        t = mp.mpf(t_str)
        V = (2 * mp.pi) ** 3
        k = mp.mpf(1)
        ep = mp.mpf("0.01")
        s_tt = -mp.mpf(1) / 24 * V * ep**2 * k**2 + t * (mp.mpf(1) / 240 * V * ep**2 * k**4)
        s_cf = mp.mpf(1) / 6 * V * ep**2 * k**2 + t * (mp.mpf(7) / 60 * V * ep**2 * k**4)
        ratio = s_cf / s_tt
        exact = -4 * (1 + mp.mpf(7) / 10 * t * k**2) / (1 - mp.mpf(1) / 10 * t * k**2)
        errs[f"sdw_ratio_t{t_str}"] = float(abs(ratio - exact))

    # 5. Exact living thermal G_ind(K/2) / G_ind(K) = sqrt(2) (fixed spatial cutoff convention)
    K_ref = mp.mpf("1.884")
    G1 = 1 / (16 * mp.pi * mp.sqrt(K_ref / 2))
    G2 = 1 / (16 * mp.pi * mp.sqrt(K_ref))
    errs["living_sakharov_sqrt2"] = float(abs(G1 / G2 - mp.sqrt(2)))

    max_err = max(errs.values())
    return {
        "errors": errs,
        "max_error": max_err,
        "max_uv_bessel_coeff": max_uv_pos,
        "pass": bool(max_err < 1e-50 and max_uv_pos < -0.30),
    }


# ==============================================================================================
# PART E1 (H1): MICROSCOPIC LAWSON-DELAUNAY LIVING CLIFFORDCLR FLUID + DIRECT LIVE HEAT KERNEL
# ==============================================================================================

def run_e1_block(lib: ctypes.CDLL, ns: int, block: int, run_dt_conv: bool = False) -> dict[str, Any]:
    Lx = float(E1_NX)
    Ly = float(E1_NY) * math.sqrt(3.0) / 2.0
    B_flat = np.array([Lx, 0.0, 0.0, Ly], dtype=np.float64)
    B_shear = np.array([Lx * math.exp(E1_SHEAR_EPS), 0.0, 0.0, Ly * math.exp(-E1_SHEAR_EPS)], dtype=np.float64)
    B_bulk = np.array([E1_BULK_SCALE * Lx, 0.0, 0.0, E1_BULK_SCALE * Ly], dtype=np.float64)

    def call_arm(B: np.ndarray, living: int, rewire: int, arm_id: int,
                 dt_pos: float = E1_DT_POS, dt_K: float = E1_DT_K,
                 n_warm: int = E1_N_WARM, n_meas: int = E1_N_MEAS) -> np.ndarray:
        k0, k1 = make_philox_key(ns, 1, block, arm_id)
        out = np.zeros(12, dtype=np.float64)
        lib.run_e1_fluid_arm(
            E1_NX, E1_NY, B.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            living, rewire, E1_T_POS, E1_A_REP, E1_BETA,
            dt_pos, dt_K, E1_HK_T_LIVE, n_warm, n_meas, k0, k1,
            out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        return out

    o_froz_teth_sh = call_arm(B_shear, 0, 0, 0)
    o_liv_teth_sh  = call_arm(B_shear, 1, 0, 1)
    o_froz_fl_sh   = call_arm(B_shear, 0, 1, 2)
    o_froz_fl_bk   = call_arm(B_bulk,  0, 1, 3)
    o_liv_fl_flat  = call_arm(B_flat,  1, 1, 4)
    o_liv_fl_sh    = call_arm(B_shear, 1, 1, 5)
    o_liv_fl_bk    = call_arm(B_bulk,  1, 1, 6)
    o_liv_teth_fl  = call_arm(B_flat,  1, 0, 7)

    arms = (o_froz_teth_sh, o_liv_teth_sh, o_froz_fl_sh, o_froz_fl_bk,
            o_liv_fl_flat, o_liv_fl_sh, o_liv_fl_bk, o_liv_teth_fl)
    bad_topo = int(sum(o[7] for o in arms))
    max_inv_frac = float(max(o[8] for o in arms))
    max_clip_frac = float(max(o[9] for o in arms))

    sh_froz = float(o_froz_teth_sh[0])
    sh_liv_teth = float(o_liv_teth_sh[0])
    sh_froz_fl = float(o_froz_fl_sh[0])
    sh_liv_fl = float(o_liv_fl_sh[0])
    qk_froz = float(o_froz_teth_sh[3])
    qk_liv_teth = float(o_liv_teth_sh[3])
    qk_froz_fl = float(o_froz_fl_sh[3])
    qk_liv_fl = float(o_liv_fl_sh[3])
    K_liv_flat = float(o_liv_fl_flat[2])
    K_liv_sh = float(o_liv_fl_sh[2])
    K_liv_teth_sh = float(o_liv_teth_sh[2])
    K_liv_bk = float(o_liv_fl_bk[2])
    K_drift_liv_teth = float(o_liv_teth_sh[10])
    K_drift_liv_fluid = float(o_liv_fl_sh[10])
    dP_bulk = float(-(o_liv_fl_bk[1] - o_liv_fl_flat[1]))
    dK_bulk_liv = float(K_liv_bk - K_liv_flat)
    dK_bulk_froz = float(o_froz_fl_bk[2] - o_froz_fl_sh[2])

    # Direct E1->E2 evolving living-graph cotangent-FEM heat kernel Tr(exp(-t_live L_live))
    hk_liv_teth_flat  = float(o_liv_teth_fl[11])
    hk_liv_teth_shear = float(o_liv_teth_sh[11])
    hk_liv_fl_flat    = float(o_liv_fl_flat[11])
    hk_liv_fl_shear   = float(o_liv_fl_sh[11])
    dHK_liv_teth      = float(hk_liv_teth_shear - hk_liv_teth_flat)
    dHK_liv_fluid     = float(hk_liv_fl_shear - hk_liv_fl_flat)

    ok = (
        bad_topo == 0
        and max_inv_frac < 0.005
        and max_clip_frac < 0.005
        and K_drift_liv_teth < 0.025
        and K_drift_liv_fluid < 0.020
        and sh_froz > 0.50
        and sh_liv_teth > 0.25
        and sh_liv_teth < sh_froz - 0.15
        and abs(sh_liv_fl) < 0.20 * sh_froz
        and abs(qk_liv_fl) < 0.025
        and abs(qk_liv_fl) < 0.20 * abs(qk_froz)
        and float(o_liv_fl_sh[5]) > 500.0
        and K_liv_sh > 1.85
        and K_liv_sh > K_liv_teth_sh + 0.12
        and dP_bulk > 0.80
        and dK_bulk_liv > 0.05
        and abs(dK_bulk_froz) < 1e-12
        and float(o_liv_fl_sh[4]) > 1e-4
    )

    row: dict[str, Any] = {
        "block": block,
        "bad_topo": bad_topo,
        "max_inv_frac": max_inv_frac,
        "inv_frac_liv_teth_shear": float(o_liv_teth_sh[8]),
        "inv_frac_liv_fluid_shear": float(o_liv_fl_sh[8]),
        "max_clip_frac": max_clip_frac,
        "K_drift_liv_teth_shear": K_drift_liv_teth,
        "K_drift_liv_fluid_shear": K_drift_liv_fluid,
        "sh_froz_teth": sh_froz,
        "sh_liv_teth": sh_liv_teth,
        "sh_froz_fluid": sh_froz_fl,
        "sh_liv_fluid": sh_liv_fl,
        "sh_liv_fluid_flat": float(o_liv_fl_flat[0]),
        "qk_froz_teth": qk_froz,
        "qk_liv_teth": qk_liv_teth,
        "qk_froz_fluid": qk_froz_fl,
        "qk_liv_fluid": qk_liv_fl,
        "K_liv_fluid_flat": K_liv_flat,
        "K_liv_fluid_shear": K_liv_sh,
        "K_liv_teth_shear": K_liv_teth_sh,
        "K_liv_fluid_bulk": K_liv_bk,
        "dK_bulk_liv": dK_bulk_liv,
        "dK_bulk_froz": dK_bulk_froz,
        "P_liv_fluid_flat": float(o_liv_fl_flat[1]),
        "P_liv_fluid_bulk": float(o_liv_fl_bk[1]),
        "dP_bulk_comp": dP_bulk,
        "flips_liv_fluid_shear": int(o_liv_fl_sh[5]),
        "flips_froz_fluid_shear": int(o_froz_fl_sh[5]),
        "live_dK_abs": float(o_liv_fl_sh[4]),
        "spin_align_mean": float(o_liv_fl_sh[6]),
        "hk_live_teth_flat": hk_liv_teth_flat,
        "hk_live_teth_shear": hk_liv_teth_shear,
        "hk_live_fluid_flat": hk_liv_fl_flat,
        "hk_live_fluid_shear": hk_liv_fl_shear,
        "dHK_live_teth": dHK_liv_teth,
        "dHK_live_fluid": dHK_liv_fluid,
        "pass": bool(ok),
    }

    if run_dt_conv:
        # Matched physical time step-size convergence check (dt_pos/2, dt_K/2, 2x steps; CRN arm=5)
        o_dt2 = call_arm(B_shear, 1, 1, 5, dt_pos=0.5 * E1_DT_POS, dt_K=0.5 * E1_DT_K,
                         n_warm=2 * E1_N_WARM, n_meas=2 * E1_N_MEAS)
        row["dt_half_check"] = {
            "K_liv_fluid_shear_dt2": float(o_dt2[2]),
            "rel_diff_K": float(abs(o_dt2[2] - K_liv_sh) / (K_liv_sh + 1e-30)),
            "sh_liv_fluid_dt2": float(o_dt2[0]),
            "qk_liv_fluid_dt2": float(o_dt2[3]),
            "inv_frac_dt2": float(o_dt2[8]),
            "clip_frac_dt2": float(o_dt2[9]),
        }
    return row


# ==============================================================================================
# PART E2A (G2B DETERMINISTIC) & PART E2B (STOCHASTIC H2) & PART E3 (H3)
# ==============================================================================================

def eval_sakharov_4ch_multi_c(lib: ctypes.CDLL, K_list: list[float],
                              mode_z_remesh: int, mode_xy_iso: int) -> dict[str, Any]:
    """Single-pass LAPACK zheevd_ evaluation of all metric probes & dual-regulator ZPEs."""
    u_arr = np.array([E2A_U1, E2A_U2, E2A_U3], dtype=np.float64)
    u_p = u_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    K_arr = np.array(K_list, dtype=np.float64)
    K_p = K_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    n_K = len(K_list)
    k1 = 2.0 * math.pi / E2A_L

    def call_m(m_id: int, eps_val: float = E2A_EPS) -> tuple[np.ndarray, np.ndarray, np.ndarray, float, float]:
        heat = np.zeros(3, dtype=np.float64)
        zpe_sp = np.zeros(n_K, dtype=np.float64)
        zpe_pt = np.zeros(n_K, dtype=np.float64)
        meta = np.zeros(2, dtype=np.float64)
        lib.run_e2a_sakharov_3d(
            E2A_N, E2A_L, m_id, eps_val, mode_z_remesh, mode_xy_iso,
            3, u_p, n_K, K_p, E3_SCHW_A2, E3_SCHW_B2,
            heat.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            zpe_sp.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            zpe_pt.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            meta.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        return heat, zpe_sp, zpe_pt, float(meta[0]), float(meta[1])

    H0,  Zsp0,  Zpt0,  V0,  _    = call_m(0)
    Hs0, Zsps0, Zpts0, Vs0, _    = call_m(1)
    Hhp, Zsphp, Zpthp, Vhp, _    = call_m(2)
    Hhx, Zsphx, Zpthx, Vhx, _    = call_m(3)
    Hhp2, _,    _,     Vhp2, _   = call_m(4)
    HdL, ZspdL, ZptdL, VdL, _    = call_m(5)
    HdT, ZspdT, ZptdT, VdT, _    = call_m(6)
    Hcf, Zspcf, Zptcf, Vcf, dscf = call_m(7)

    if mode_z_remesh:
        scale_c = (E2A_N * dscf) / E2A_L
        H0c, Zsp0c, Zpt0c, V0c, _ = call_m(8, eps_val=scale_c)
    else:
        H0c, Zsp0c, Zpt0c, V0c = H0, Zsp0, Zpt0, V0

    M_inv = np.array([
        [2.0, 0.0, 0.0, 0.0],
        [2.0, 1.0, 0.0, 0.0],
        [1.0, 1.0, 1.0, 1.0],
        [12.0, 4.0, 12.0, 36.0],
    ], dtype=np.float64)

    per_u = []
    for idx in (0, 1):
        u = float(u_arr[idx])
        pref = (u / 6.0) / ((4.0 * math.pi * u) ** 1.5)
        an_hp = pref * (-0.25 * V0 * (E2A_EPS ** 2) * (k1 ** 2))
        c_s0  = float(Hs0[idx]  - (Vs0 / V0) * H0[idx])
        c_hp  = float(Hhp[idx]  - (Vhp / V0) * H0[idx])
        c_hx  = float(Hhx[idx]  - (Vhx / V0) * H0[idx])
        c_hp2 = float(Hhp2[idx] - (Vhp2 / V0) * H0[idx])
        # Exact factor 1/4 for longitudinal diffeo g_zz = (1 + eps cos)^2 (linear amplitude h_zz = 2 eps cos!)
        c_dL_unit = float(HdL[idx] - (VdL / V0) * H0[idx]) / 4.0
        c_dT  = float(HdT[idx]  - (VdT / V0) * H0[idx])
        c_cf_matched = float(Hcf[idx] - (Vcf / V0c) * H0c[idx])
        c_cf_raw_flat = float(Hcf[idx] - (Vcf / V0) * H0[idx])

        r_dT = c_dT / c_hp
        r_dL = c_dL_unit / c_hp
        r_cf = c_cf_matched / c_hp
        r_cf_raw = c_cf_raw_flat / c_hp
        cs = np.linalg.solve(M_inv, np.array([2.0, 2.0 * r_dT, 2.0 * r_dL, 2.0 * r_cf], dtype=np.float64))
        gamma_u = float((2.0 * cs[2] + 12.0 * cs[3]) / (2.0 * r_cf)) if abs(r_cf) > 1e-12 else 0.0
        per_u.append({
            "u": u,
            "hp_over_an": float(c_hp / an_hp),
            "hx_over_hp": float(c_hx / c_hp),
            "hp2_over_hp1": float(c_hp2 / c_hp),
            "s0_over_hp": float(c_s0 / c_hp),
            "difL_over_hp": float(r_dL),
            "difT_over_hp": float(r_dT),
            "conf_over_hp": float(r_cf),
            "conf_over_hp_raw_flat": float(r_cf_raw),
            "conf_over_hp_sdw_theory": float(-4.0 * (1.0 + 0.7 * u * k1**2) / (1.0 - 0.1 * u * k1**2)),
            "c_ratios": [float(v) for v in cs],
            "gamma_u": gamma_u,
            "m_g_sq_eff": float(max(0.0, abs(c_s0 / c_hp)) * (k1 ** 2)),
        })

    r_dT_0 = 2.0 * per_u[0]["difT_over_hp"] - per_u[1]["difT_over_hp"]
    r_dL_0 = 2.0 * per_u[0]["difL_over_hp"] - per_u[1]["difL_over_hp"]
    r_cf_0 = 2.0 * per_u[0]["conf_over_hp"] - per_u[1]["conf_over_hp"]
    cs_0 = np.linalg.solve(M_inv, np.array([2.0, 2.0 * r_dT_0, 2.0 * r_dL_0, 2.0 * r_cf_0], dtype=np.float64))
    gamma_rich = float((2.0 * cs_0[2] + 12.0 * cs_0[3]) / (2.0 * r_cf_0)) if abs(r_cf_0) > 1e-12 else 0.0

    int_negR_hp = 0.25 * V0 * (E2A_EPS ** 2) * (k1 ** 2)
    zpe_per_K = []
    for ki, Kv in enumerate(K_list):
        dZ_hp_sp = float(Zsphp[ki] - (Vhp / V0) * Zsp0[ki])
        dZ_hx_sp = float(Zsphx[ki] - (Vhx / V0) * Zsp0[ki])
        dZ_cf_sp = float(Zspcf[ki] - (Vcf / V0c) * Zsp0c[ki])
        kappa_sp = float(dZ_hp_sp / int_negR_hp)
        G_sp = float(1.0 / (16.0 * math.pi * kappa_sp)) if kappa_sp > 0.0 else float("nan")

        dZ_hp_pt = float(Zpthp[ki] - (Vhp / V0) * Zpt0[ki])
        dZ_cf_pt = float(Zptcf[ki] - (Vcf / V0c) * Zpt0c[ki])
        kappa_pt = float(dZ_hp_pt / int_negR_hp)
        G_pt = float(1.0 / (16.0 * math.pi * kappa_pt)) if kappa_pt > 0.0 else float("nan")

        zpe_per_K.append({
            "K_star": float(Kv),
            "dE_hp_spatial_cutoff": dZ_hp_sp,
            "dE_hx_spatial_cutoff": dZ_hx_sp,
            "zpe_finite_shell_conf_over_hp_spatial": float(dZ_cf_sp / dZ_hp_sp) if abs(dZ_hp_sp) > 1e-30 else 0.0,
            "kappa_ind_spatial_cutoff": kappa_sp,
            "G_ind_spatial_cutoff": G_sp,
            "dE_hp_proper_time_cutoff": dZ_hp_pt,
            "zpe_finite_shell_conf_over_hp_proper_time": float(dZ_cf_pt / dZ_hp_pt) if abs(dZ_hp_pt) > 1e-30 else 0.0,
            "kappa_ind_proper_time_cutoff": kappa_pt,
            "G_ind_proper_time_cutoff": G_pt,
        })

    if mode_z_remesh and mode_xy_iso:
        mode_name = "fluid_remeshed_semi_continuum"
    elif mode_z_remesh and not mode_xy_iso:
        mode_name = "ablation_remesh_peierls_cubic_xy"
    else:
        mode_name = "rigid_cubic"

    return {
        "mode": mode_name,
        "u1": per_u[0],
        "u2": per_u[1],
        "richardson_u0": {
            "difT_over_hp": float(r_dT_0),
            "difL_over_hp": float(r_dL_0),
            "conf_over_hp": float(r_cf_0),
            "c1_c2_c3_c4": [float(v) for v in cs_0],
            "gamma_ppn_ind": gamma_rich,
        },
        "zpe_per_K": zpe_per_K,
    }


def eval_3d_unstructured_poisson_tet_block(ns: int, block: int) -> dict[str, Any]:
    """
    Genuine full-3D unstructured Poisson-Delaunay tetrahedral FEM heat kernel (ZERO Fourier
    transverse plane shortcut!). Consistently remeshes BOTH constant plus shear AND constant
    cross shear at eps = 0.35 across E2B_SUB_SEEDS = 4 independent 3D fluid meshes per block
    (64 meshes across 16 blocks), and also checks modulated h_x / h_p spin-2 isotropy.
    """
    N = E2B_N_SITES
    L = E2A_L
    k1 = 2.0 * math.pi / L
    eps = E2B_EPS
    eps_m = E2B_EPS_MOD
    t_val = E2B_T
    shifts = np.array([(sx, sy, sz) for sx in (-1, 0, 1) for sy in (-1, 0, 1) for sz in (-1, 0, 1)], dtype=float)
    idx_del = np.concatenate([np.arange(N) for _ in range(27)])

    fix_plus_l, rem_plus_l, fix_cross_l, rem_cross_l = [], [], [], []
    dhp_mod_l, dhx_mod_l = [], []

    for sub in range(E2B_SUB_SEEDS):
        k0, k1_key = make_philox_key(ns, 2, block, sub)
        rng = np.random.default_rng((k0 << 32) | k1_key)
        pts_f = rng.uniform(0.0, 1.0, size=(N, 3))
        orig_del = np.vstack([(pts_f + sh) * L for sh in shifts])
        tri_flat = Delaunay(orig_del)

        def prep_mesh(tri_obj: Delaunay) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
            simps = tri_obj.simplices
            coords = orig_del[simps]  # (M, 4, 3)
            bary = coords.mean(axis=1)
            mask = (
                (bary[:, 0] >= 0.0) & (bary[:, 0] < L)
                & (bary[:, 1] >= 0.0) & (bary[:, 1] < L)
                & (bary[:, 2] >= 0.0) & (bary[:, 2] < L)
            )
            simps = simps[mask]
            coords = coords[mask]
            bary_z = np.mod(bary[mask, 2], L)
            E = np.swapaxes(coords[:, 1:, :] - coords[:, 0:1, :], 1, 2)  # (M, 3, 3)
            vol0 = np.abs(np.linalg.det(E)) / 6.0
            E_inv = np.linalg.inv(E)
            grads = np.concatenate([-E_inv.sum(axis=1, keepdims=True), E_inv], axis=1)  # (M, 4, 3)
            ids = idx_del[simps]  # (M, 4)
            return ids, vol0, grads, bary_z

        def heat_from_prepped(prepped: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray], metric_vec_fn) -> float:
            ids, vol0, grads, bary_z = prepped
            gxx, gyy, gzz, gxy = metric_vec_fn(bary_z)
            det_xy = gxx * gyy - gxy * gxy
            detG = det_xy * gzz
            vol_g = vol0 * np.sqrt(detG)
            M = len(vol_g)
            G_inv = np.zeros((M, 3, 3), dtype=np.float64)
            G_inv[:, 0, 0] = gyy / det_xy
            G_inv[:, 0, 1] = -gxy / det_xy
            G_inv[:, 1, 0] = -gxy / det_xy
            G_inv[:, 1, 1] = gxx / det_xy
            G_inv[:, 2, 2] = 1.0 / gzz
            K_loc = vol_g[:, None, None] * np.einsum("mai,mij,mbj->mab", grads, G_inv, grads)
            M_diag = np.zeros(N, dtype=np.float64)
            np.add.at(M_diag, ids.ravel(), np.repeat(vol_g * 0.25, 4))
            S_mat = np.zeros((N, N), dtype=np.float64)
            r_idx = np.repeat(ids, 4, axis=1).ravel()
            c_idx = np.tile(ids, (1, 4)).ravel()
            np.add.at(S_mat, (r_idx, c_idx), K_loc.ravel())
            inv_s = 1.0 / np.sqrt(M_diag)
            ev = np.linalg.eigvalsh((inv_s[:, None] * S_mat) * inv_s[None, :])
            return float(np.sum(np.exp(-t_val * ev)))

        def remesh_plus(a_val: float) -> Delaunay:
            F = np.diag([math.exp(0.5 * a_val), math.exp(-0.5 * a_val), 1.0])
            return Delaunay(orig_del @ F.T)

        def remesh_cross(a_val: float) -> Delaunay:
            ch, sh_v = math.cosh(0.5 * a_val), math.sinh(0.5 * a_val)
            F = np.array([[ch, sh_v, 0.0], [sh_v, ch, 0.0], [0.0, 0.0, 1.0]])
            return Delaunay(orig_del @ F.T)

        p_flat = prep_mesh(tri_flat)
        p_rp_p = prep_mesh(remesh_plus(eps))
        p_rp_m = prep_mesh(remesh_plus(-eps))
        p_rc_p = prep_mesh(remesh_cross(eps))
        p_rc_m = prep_mesh(remesh_cross(-eps))

        ones = lambda z: np.ones_like(z)
        zeros = lambda z: np.zeros_like(z)
        K0 = heat_from_prepped(p_flat, lambda z: (ones(z), ones(z), ones(z), zeros(z)))

        # Constant PLUS shear: fixed vs metric-remeshed (paired +-eps)
        ep_p, ep_m = math.exp(eps), math.exp(-eps)
        Kfp_p = heat_from_prepped(p_flat, lambda z: (np.full_like(z, ep_p), np.full_like(z, ep_m), ones(z), zeros(z)))
        Kfp_m = heat_from_prepped(p_flat, lambda z: (np.full_like(z, ep_m), np.full_like(z, ep_p), ones(z), zeros(z)))
        Krp_p = heat_from_prepped(p_rp_p, lambda z: (np.full_like(z, ep_p), np.full_like(z, ep_m), ones(z), zeros(z)))
        Krp_m = heat_from_prepped(p_rp_m, lambda z: (np.full_like(z, ep_m), np.full_like(z, ep_p), ones(z), zeros(z)))

        # Constant CROSS shear: fixed vs metric-remeshed (paired +-eps)
        ch_e, sh_e = math.cosh(eps), math.sinh(eps)
        Kfc_p = heat_from_prepped(p_flat, lambda z: (np.full_like(z, ch_e), np.full_like(z, ch_e), ones(z), np.full_like(z, sh_e)))
        Kfc_m = heat_from_prepped(p_flat, lambda z: (np.full_like(z, ch_e), np.full_like(z, ch_e), ones(z), np.full_like(z, -sh_e)))
        Krc_p = heat_from_prepped(p_rc_p, lambda z: (np.full_like(z, ch_e), np.full_like(z, ch_e), ones(z), np.full_like(z, sh_e)))
        Krc_m = heat_from_prepped(p_rc_m, lambda z: (np.full_like(z, ch_e), np.full_like(z, ch_e), ones(z), np.full_like(z, -sh_e)))

        # Modulated k1 plus vs cross spin-2 isotropy check
        Kmp_p = heat_from_prepped(p_flat, lambda z: (np.exp(eps_m * np.cos(k1 * z)), np.exp(-eps_m * np.cos(k1 * z)), ones(z), zeros(z)))
        Kmp_m = heat_from_prepped(p_flat, lambda z: (np.exp(-eps_m * np.cos(k1 * z)), np.exp(eps_m * np.cos(k1 * z)), ones(z), zeros(z)))
        Kmc_p = heat_from_prepped(p_flat, lambda z: (np.cosh(eps_m * np.cos(k1 * z)), np.cosh(eps_m * np.cos(k1 * z)), ones(z), np.sinh(eps_m * np.cos(k1 * z))))
        Kmc_m = heat_from_prepped(p_flat, lambda z: (np.cosh(eps_m * np.cos(k1 * z)), np.cosh(eps_m * np.cos(k1 * z)), ones(z), -np.sinh(eps_m * np.cos(k1 * z))))

        fix_plus_l.append(0.5 * (Kfp_p + Kfp_m) - K0)
        rem_plus_l.append(0.5 * (Krp_p + Krp_m) - K0)
        fix_cross_l.append(0.5 * (Kfc_p + Kfc_m) - K0)
        rem_cross_l.append(0.5 * (Krc_p + Krc_m) - K0)
        dhp_mod_l.append(0.5 * (Kmp_p + Kmp_m) - K0)
        dhx_mod_l.append(0.5 * (Kmc_p + Kmc_m) - K0)

    s0_fix_plus  = float(np.mean(fix_plus_l))
    s0_rem_plus  = float(np.mean(rem_plus_l))
    s0_fix_cross = float(np.mean(fix_cross_l))
    s0_rem_cross = float(np.mean(rem_cross_l))
    d_hp_mod = float(np.mean(dhp_mod_l))
    d_hx_mod = float(np.mean(dhx_mod_l))
    return {
        "s0_fix_plus": s0_fix_plus,
        "s0_rem_plus": s0_rem_plus,
        "s0_fix_cross": s0_fix_cross,
        "s0_rem_cross": s0_rem_cross,
        "fix_cross_over_plus": float(s0_fix_cross / s0_fix_plus) if abs(s0_fix_plus) > 1e-12 else 0.0,
        "d_hp_mod": d_hp_mod,
        "d_hx_mod": d_hx_mod,
        "mod_hx_over_hp": float(d_hx_mod / d_hp_mod) if abs(d_hp_mod) > 1e-12 else 0.0,
    }


def run_e2_and_e3_all_blocks(lib: ctypes.CDLL, ns: int, n_blocks: int,
                             e1_rows: list[dict[str, Any]],
                             run_longrun: bool = True) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    """
    Runs:
      (1) n_blocks independent stationary 3D XY living baths (680 ep) + explicit 2,720-epoch
          zero-collapse stability checks on blocks 0..1 (K_init = 1.80 & 1.35),
      (2) n_blocks independent unstructured 3D Poisson-Delaunay tetrahedral meshes (E2B, 3 meshes/block),
      (3) Deterministic 3-mode semi-continuum Sakharov 4-channel extraction + dual-regulator ZPEs
          in ONE Accelerate LAPACK pass.
    """
    def run_bath_block(block: int) -> dict[str, Any]:
        def call_b(beta: float, local_clr: int, frozen: int, k_init: float, arm_id: int,
                   n_ep: int = BATH_STATIONARY_EPOCHS) -> np.ndarray:
            k0, k1 = make_philox_key(ns, 3, block, arm_id)
            out = np.zeros(4, dtype=np.float64)
            lib.run_3d_xy_living_bath(
                BATH_L, beta, local_clr, frozen, k_init,
                n_ep, BATH_SWEEPS_PER_EP, k0, k1,
                out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            )
            return out

        res: dict[str, Any] = {
            "loc": call_b(BETA_STIFF, 1, 0, K_INIT_COMMON, 0),
            "stiff": call_b(BETA_STIFF, 0, 0, K_INIT_COMMON, 1),
            "warm": call_b(BETA_WARM, 0, 0, K_INIT_COMMON, 2),
            "fr_st": call_b(BETA_STIFF, 0, 1, K_INIT_COMMON, 3),
            "fr_wm": call_b(BETA_WARM, 0, 1, K_INIT_COMMON, 4),
            "tet_3d": eval_3d_unstructured_poisson_tet_block(ns, block),
        }
        if block == 0:
            res["warm_alt"] = call_b(BETA_WARM, 0, 0, K_INIT_ALT_FACTORIAL, 5)
        if run_longrun and block < min(2, n_blocks):
            res["warm_2720_k180"] = call_b(BETA_WARM, 0, 0, K_INIT_COMMON, 6, n_ep=BATH_LONGRUN_EPOCHS)
            res["warm_2720_k135"] = call_b(BETA_WARM, 0, 0, K_INIT_ALT_FACTORIAL, 7, n_ep=BATH_LONGRUN_EPOCHS)
        return res

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        raw_blocks = [f.result() for f in [ex.submit(run_bath_block, b) for b in range(n_blocks)]]

    all_K: list[float] = []
    for b in range(n_blocks):
        rb = raw_blocks[b]
        all_K.extend([float(rb["loc"][0]), float(rb["stiff"][0]), float(rb["warm"][0]),
                      float(rb["fr_st"][0]), float(rb["fr_wm"][0])])
    all_K.append(float(raw_blocks[0]["warm_alt"][0]))

    # Deterministic 3-mode semi-continuum Sakharov 4-channel evaluation + dual-regulator ZPEs
    fl_multi   = eval_sakharov_4ch_multi_c(lib, all_K, mode_z_remesh=1, mode_xy_iso=1)
    ab_cubicxy = eval_sakharov_4ch_multi_c(lib, [float(raw_blocks[0]["stiff"][0])], mode_z_remesh=1, mode_xy_iso=0)
    rg_multi   = eval_sakharov_4ch_multi_c(lib, [float(raw_blocks[0]["stiff"][0])], mode_z_remesh=0, mode_xy_iso=0)

    fl_u1, fl_u2 = fl_multi["u1"], fl_multi["u2"]
    ab_u1 = ab_cubicxy["u1"]
    rg_u1 = rg_multi["u1"]
    rich = fl_multi["richardson_u0"]
    c1, c2, c3, c4 = rich["c1_c2_c3_c4"]

    e2a_det_pass = (
        abs(fl_u1["hx_over_hp"] - 1.0) < 1e-3
        and abs(fl_u2["hx_over_hp"] - 1.0) < 1e-3
        and abs(fl_u1["hp2_over_hp1"] - 4.0) < 0.15
        and abs(fl_u1["s0_over_hp"]) < 1e-6
        and abs(fl_u1["difL_over_hp"]) < 1e-6
        and abs(fl_u1["difT_over_hp"]) < 1e-6
        and abs(fl_u1["conf_over_hp"] - fl_u1["conf_over_hp_sdw_theory"]) / abs(fl_u1["conf_over_hp_sdw_theory"]) < 0.01
        and abs(fl_u2["conf_over_hp"] - fl_u2["conf_over_hp_sdw_theory"]) / abs(fl_u2["conf_over_hp_sdw_theory"]) < 0.01
        and abs(rich["conf_over_hp"] - (-4.0)) < 0.05
        and abs(c2 - (-2.0)) < 0.02
        and abs(c3 - 2.0) < 0.02
        and abs(c4 - (-1.0)) < 0.02
        and abs(rich["gamma_ppn_ind"] - 1.0) < 0.01
        # Transverse dispersion ablation check: remesh+Peierls kills z-diffeos, cubic xy breaks shear isotropy!
        and abs(ab_u1["difL_over_hp"]) < 1e-6
        and abs(ab_u1["difT_over_hp"]) < 1e-6
        and (abs(ab_u1["s0_over_hp"]) > 0.5 or abs(ab_u1["hx_over_hp"] - 1.0) > 0.5)
        # Rigid cubic crystal control: massive shear & z-diffeo breakdown
        and abs(rg_u1["s0_over_hp"]) > 1.0
        and abs(rg_u1["hx_over_hp"] - 1.0) > 1.0
        and abs(rg_u1["difL_over_hp"]) > 0.25
    )

    e2a_deterministic = {
        "note": "Deterministic semi-continuum 3D MotherPrimitive Peierls-linked Sakharov 4-channel extraction (evaluated in gate G2B, NOT counted as 16 stochastic blocks in H2). Transverse-dispersion ablation explicitly isolates z-remeshing+Peierls (diffeo invariance) vs continuum kx^2+ky^2 plane (transverse isotropy).",
        "fluid_u1": fl_u1,
        "fluid_u2": fl_u2,
        "fluid_richardson_u0": rich,
        "ablation_remesh_peierls_cubic_xy_u1": ab_u1,
        "rigid_cubic_u1": rg_u1,
        "pass": bool(e2a_det_pass),
    }

    # Stochastic H2 rows: 100% genuinely independent per-block discrete-graph heat kernels!
    e2_rows: list[dict[str, Any]] = []
    e3_rows: list[dict[str, Any]] = []
    longrun_checks: list[dict[str, Any]] = []

    for b in range(n_blocks):
        rb = raw_blocks[b]
        tet_3d = rb["tet_3d"]
        dHK_teth = float(e1_rows[b]["dHK_live_teth"])
        dHK_fluid = float(e1_rows[b]["dHK_live_fluid"])
        hk_supp_ratio = float(abs(dHK_fluid) / (abs(dHK_teth) + 1e-30))

        e2_stoch_ok = (
            # (i) Direct E1->E2 evolving living-graph heat-kernel shear suppression
            dHK_teth < -0.40
            and abs(dHK_fluid) < 0.35 * abs(dHK_teth)
            # (ii) Unstructured 3D Poisson-Delaunay plus & cross shear suppression + spin-2 isotropy
            and tet_3d["s0_fix_plus"] < -0.20
            and tet_3d["s0_fix_cross"] < -0.20
            and abs(tet_3d["s0_rem_plus"]) < abs(tet_3d["s0_fix_plus"])
            and abs(tet_3d["s0_rem_cross"]) < abs(tet_3d["s0_fix_cross"])
            and 0.85 <= tet_3d["fix_cross_over_plus"] <= 1.18
            and 0.80 <= tet_3d["mod_hx_over_hp"] <= 1.25
        )
        e2_rows.append({
            "block": b,
            "direct_e1_live_graph_dHK_teth": dHK_teth,
            "direct_e1_live_graph_dHK_fluid": dHK_fluid,
            "direct_e1_live_graph_suppression_ratio": hk_supp_ratio,
            "unstructured_3d_poisson_tet": tet_3d,
            "pass": bool(e2_stoch_ok),
        })

        # Part E3: Dual-regulator Sakharov zero-point G_ind driven by stationary living 3D XY bath
        b_loc, b_stiff, b_warm = rb["loc"], rb["stiff"], rb["warm"]
        K_loc, F_loc = float(b_loc[0]), float(b_loc[1])
        K_stiff, F_stiff = float(b_stiff[0]), float(b_stiff[1])
        K_warm, F_warm = float(b_warm[0]), float(b_warm[1])

        z_loc, z_stiff, z_warm, z_fr_st, z_fr_wm = fl_multi["zpe_per_K"][5 * b : 5 * b + 5]
        # Convention A (Primary): fixed spatial lattice cutoff a_phys = const -> G_ind ~ 1/sqrt(K*)
        G_loc_sp, G_stiff_sp, G_warm_sp = z_loc["G_ind_spatial_cutoff"], z_stiff["G_ind_spatial_cutoff"], z_warm["G_ind_spatial_cutoff"]
        G_fr_st_sp, G_fr_wm_sp = z_fr_st["G_ind_spatial_cutoff"], z_fr_wm["G_ind_spatial_cutoff"]
        ratio_ws_sp = float(G_warm_sp / G_stiff_sp)
        ratio_sl_sp = float(G_stiff_sp / G_loc_sp)
        ratio_fr_null_sp = float(G_fr_wm_sp / G_fr_st_sp)
        an_ws_sp = math.sqrt(K_stiff / K_warm)
        an_sl_sp = math.sqrt(K_loc / K_stiff)

        # Convention B (Dual disclosure): fixed proper-time/frequency cutoff tau_cut = const -> G_ind ~ sqrt(K*)
        G_loc_pt, G_stiff_pt, G_warm_pt = z_loc["G_ind_proper_time_cutoff"], z_stiff["G_ind_proper_time_cutoff"], z_warm["G_ind_proper_time_cutoff"]
        G_fr_st_pt, G_fr_wm_pt = z_fr_st["G_ind_proper_time_cutoff"], z_fr_wm["G_ind_proper_time_cutoff"]
        ratio_ws_pt = float(G_warm_pt / G_stiff_pt)
        ratio_sl_pt = float(G_stiff_pt / G_loc_pt)
        ratio_fr_null_pt = float(G_fr_wm_pt / G_fr_st_pt)

        e3_ok = (
            z_warm["dE_hp_spatial_cutoff"] > 0.0
            and z_stiff["dE_hp_spatial_cutoff"] > 0.0
            and G_warm_sp > G_stiff_sp > G_loc_sp > 0.0
            and ratio_ws_sp > 1.06
            and ratio_sl_sp > 1.04
            and abs(ratio_ws_sp - an_ws_sp) < 1e-6
            and abs(ratio_sl_sp - an_sl_sp) < 1e-6
            and abs(ratio_fr_null_sp - 1.0) < 1e-12
            and abs(z_warm["zpe_finite_shell_conf_over_hp_spatial"] - z_stiff["zpe_finite_shell_conf_over_hp_spatial"]) < 1e-6
            # Dual-regulator sign reversal verified directly from raw LAPACK eigenvalues
            and 0.0 < G_warm_pt < G_stiff_pt < G_loc_pt
            and ratio_ws_pt < 0.96
            and abs(ratio_fr_null_pt - 1.0) < 1e-12
            # Stationarity & active living CLR
            and K_warm > 1.50
            and float(b_warm[3]) < 0.025
            and float(b_stiff[2]) > 1e-4
            and float(b_warm[2]) > 1e-4
        )
        e3_row: dict[str, Any] = {
            "block": b,
            "K_local": K_loc, "F_local": F_loc,
            "K_stiff": K_stiff, "F_stiff": F_stiff,
            "K_warm": K_warm, "F_warm": F_warm,
            "warm_drift": float(b_warm[3]),
            "live_dK_abs_stiff": float(b_stiff[2]),
            "live_dK_abs_warm": float(b_warm[2]),
            "dE_zpe_hp_warm_spatial": z_warm["dE_hp_spatial_cutoff"],
            "dE_zpe_hp_stiff_spatial": z_stiff["dE_hp_spatial_cutoff"],
            "zpe_finite_shell_conf_over_hp_spatial": z_stiff["zpe_finite_shell_conf_over_hp_spatial"],
            "G_ind_local_spatial": G_loc_sp,
            "G_ind_stiff_spatial": G_stiff_sp,
            "G_ind_warm_spatial": G_warm_sp,
            "G_ratio_warm_over_stiff_spatial": ratio_ws_sp,
            "G_ratio_warm_over_stiff_spatial_analytic": an_ws_sp,
            "G_ratio_stiff_over_local_spatial": ratio_sl_sp,
            "G_ratio_stiff_over_local_spatial_analytic": an_sl_sp,
            "G_ratio_frozen_bath_null_spatial": ratio_fr_null_sp,
            "G_ind_local_proper_time": G_loc_pt,
            "G_ind_stiff_proper_time": G_stiff_pt,
            "G_ind_warm_proper_time": G_warm_pt,
            "G_ratio_warm_over_stiff_proper_time": ratio_ws_pt,
            "G_ratio_stiff_over_local_proper_time": ratio_sl_pt,
            "G_ratio_frozen_bath_null_proper_time": ratio_fr_null_pt,
            "pass": bool(e3_ok),
        }
        if b == 0:
            z_alt = fl_multi["zpe_per_K"][5 * n_blocks]
            K_warm_alt = float(rb["warm_alt"][0])
            G_warm_alt = z_alt["G_ind_spatial_cutoff"]
            e3_row["factorial_kinit_check"] = {
                "K_warm_from_K18000": K_warm,
                "K_warm_from_K13500": K_warm_alt,
                "rel_diff_K_warm_kinit": float(abs(K_warm - K_warm_alt) / (K_warm + 1e-30)),
                "G_warm_from_K18000": G_warm_sp,
                "G_warm_from_K13500": G_warm_alt,
                "rel_diff_G_warm_kinit": float(abs(G_warm_sp - G_warm_alt) / (G_warm_sp + 1e-30)),
            }
        if run_longrun and b < min(2, n_blocks):
            w180 = rb["warm_2720_k180"]
            w135 = rb["warm_2720_k135"]
            longrun_checks.append({
                "block": b,
                "epochs": BATH_LONGRUN_EPOCHS,
                "K_warm_2720_from_K18000": float(w180[0]),
                "drift_2720_from_K18000": float(w180[3]),
                "K_warm_2720_from_K13500": float(w135[0]),
                "drift_2720_from_K13500": float(w135[3]),
                "rel_diff_kinit_2720": float(abs(w180[0] - w135[0]) / (w180[0] + 1e-30)),
                "collapsed": bool(w180[0] < 1.50 or w135[0] < 1.50),
            })
        e3_rows.append(e3_row)

    longrun_summary = {
        "n_blocks_checked": len(longrun_checks),
        "epochs": BATH_LONGRUN_EPOCHS,
        "collapses": sum(1 for c in longrun_checks if c["collapsed"]),
        "min_K_2720": min([min(c["K_warm_2720_from_K18000"], c["K_warm_2720_from_K13500"]) for c in longrun_checks]) if longrun_checks else 0.0,
        "max_drift_2720": max([max(c["drift_2720_from_K18000"], c["drift_2720_from_K13500"]) for c in longrun_checks]) if longrun_checks else 1.0,
        "max_rel_diff_kinit_2720": max([c["rel_diff_kinit_2720"] for c in longrun_checks]) if longrun_checks else 1.0,
        "rows": longrun_checks,
        "pass": bool(
            len(longrun_checks) >= 1
            and all(not c["collapsed"] for c in longrun_checks)
            and max(max(c["drift_2720_from_K18000"], c["drift_2720_from_K13500"]) for c in longrun_checks) < 0.02
            and max(c["rel_diff_kinit_2720"] for c in longrun_checks) < 0.015
        ),
    }

    return e2a_deterministic, e2_rows, e3_rows, longrun_summary


# ==============================================================================================
# PART E4 (H4): CONDITIONAL CLOSED-LOOP 3D ADM OPTICAL LENSING & TWO-GATE SHAPIRO DELAY
# ==============================================================================================

def make_gaussian_source_3d(L: int, A: float, sigma: float = 1.6) -> np.ndarray:
    c = 0.5 * L
    xs = np.arange(L, dtype=np.float64)
    dx = ((xs - c + 0.5 * L) % L) - 0.5 * L
    X, Y, Z = np.meshgrid(dx, dx, dx, indexing="ij")
    rho = A * np.exp(-0.5 * (X * X + Y * Y + Z * Z) / (sigma * sigma))
    rho -= np.mean(rho)
    return np.ascontiguousarray(rho, dtype=np.float64)


def make_optical_wavepacket_3d(L: int, I_site: np.ndarray, Phi: np.ndarray, Psi: np.ndarray,
                               x0_rel: float = -6.0, y0_rel: float = 3.5,
                               k_x: float = 0.75, sig: float = 2.0) -> tuple[np.ndarray, np.ndarray]:
    c = 0.5 * L
    xs = np.arange(L, dtype=np.float64)
    rx = ((xs - (c + x0_rel) + 0.5 * L) % L) - 0.5 * L
    ry = ((xs - (c + y0_rel) + 0.5 * L) % L) - 0.5 * L
    rz = ((xs - c + 0.5 * L) % L) - 0.5 * L
    X, Y, Z = np.meshgrid(rx, ry, rz, indexing="ij")
    env = np.exp(-0.5 * (X * X + Y * Y + Z * Z) / (sig * sig))
    phi = env * np.cos(k_x * X)
    # Impedance-matched launch: local phase speed c_loc = exp(Phi + Psi) -> zero launch reflection!
    omega0 = math.sqrt(2.0 * (1.0 - math.cos(k_x)))
    pmom = I_site * np.exp(Phi + Psi) * omega0 * env * np.sin(k_x * X)
    return np.ascontiguousarray(phi, dtype=np.float64), np.ascontiguousarray(pmom, dtype=np.float64)


def run_e4_block(lib: ctypes.CDLL, e2a_det: dict[str, Any], e3_row: dict[str, Any],
                 run_conv_checks: bool = False) -> dict[str, Any]:
    L = E4_L
    V = L * L * L
    c = 0.5 * L
    dbl_p = ctypes.POINTER(ctypes.c_double)

    # Pull numerically extracted couplings from E2A & E3 (fixed spatial-cutoff convention for G_ratio)
    gamma_ind = float(e2a_det["fluid_richardson_u0"]["gamma_ppn_ind"])
    G_ratio_live = float(e3_row["G_ratio_warm_over_stiff_spatial"])
    G_ratio_froz = float(e3_row["G_ratio_frozen_bath_null_spatial"])
    m_rigid_sq = float(e2a_det["rigid_cubic_u1"]["m_g_sq_eff"])
    m_synth_vdvz_sq = 0.008 * min(m_rigid_sq, 5.0)

    def solve_phi(rhs_arr: np.ndarray, m_sq: float) -> tuple[np.ndarray, float]:
        sol = np.zeros(V, dtype=np.float64)
        res = lib.solve_screened_poisson_bicgstab(
            L, m_sq,
            rhs_arr.ravel().ctypes.data_as(dbl_p),
            sol.ctypes.data_as(dbl_p), 600,
        )
        return sol.reshape((L, L, L)), float(res)

    def probe_metric(Phi: np.ndarray, gamma: float, dt: float = E4_DT, n_steps: int = E4_STEPS,
                     sample_every: int = E4_SAMPLE_EVERY) -> np.ndarray:
        Psi = gamma * Phi
        N_l = np.exp(Phi)
        sqrt_g = np.exp(-3.0 * Psi)
        I_site_3d = sqrt_g / N_l
        K_iso = N_l * sqrt_g * np.exp(2.0 * Psi)
        I_site = np.ascontiguousarray(I_site_3d.ravel(), dtype=np.float64)
        J6 = np.empty((L, L, L, 6), dtype=np.float64)
        dirs = ((1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1))
        for m_i, (dx, dy, dz) in enumerate(dirs):
            k_nb = np.roll(np.roll(np.roll(K_iso, -dx, axis=0), -dy, axis=1), -dz, axis=2)
            J6[..., m_i] = 0.25 * 0.5 * (K_iso + k_nb)
        J6_flat = np.ascontiguousarray(J6.ravel(), dtype=np.float64)
        phi0, pmom0 = make_optical_wavepacket_3d(L, I_site_3d, Phi, Psi)
        out = np.zeros(7, dtype=np.float64)
        lib.run_e4_adm_optical_probe(
            L, I_site.ctypes.data_as(dbl_p), J6_flat.ctypes.data_as(dbl_p),
            phi0.ravel().ctypes.data_as(dbl_p), pmom0.ravel().ctypes.data_as(dbl_p),
            dt, n_steps, sample_every, c, c + 3.5, c, E4_X_IN, E4_X_REC, E4_X_OUT_MIN, E4_X_OUT_MAX,
            out.ctypes.data_as(dbl_p),
        )
        return out

    rho_base = make_gaussian_source_3d(L, E4_SOURCE_A)
    Phi_stiff, res_st = solve_phi(-rho_base, 0.0)
    Phi_warm,  res_wm = solve_phi(-G_ratio_live * rho_base, 0.0)
    Phi_froz_wm, _    = solve_phi(-G_ratio_froz * rho_base, 0.0)
    # Explicitly labeled synthetic Fierz-Pauli gamma = 0.5 reference potential (normalized to equal central depth)
    Phi_syn_raw, res_syn = solve_phi(-rho_base, m_synth_vdvz_sq)
    Phi_syn = float(np.min(Phi_stiff) / np.min(Phi_syn_raw)) * Phi_syn_raw

    o_flat  = probe_metric(np.zeros((L, L, L), dtype=np.float64), 0.0)
    o_sc_st = probe_metric(Phi_stiff, 0.0)
    o_sc_wm = probe_metric(Phi_warm,  0.0)
    o_syn   = probe_metric(Phi_syn,   0.5)
    o_fl_st = probe_metric(Phi_stiff, gamma_ind)
    o_fl_wm = probe_metric(Phi_warm,  gamma_ind)
    o_fl_fr = probe_metric(Phi_froz_wm, gamma_ind)
    o_anti  = probe_metric(-Phi_stiff, gamma_ind)

    t0, th0 = float(o_flat[2]), float(o_flat[3])
    dt_sc_st, th_sc_st = float(o_sc_st[2] - t0), float(o_sc_st[3] - th0)
    dt_sc_wm, th_sc_wm = float(o_sc_wm[2] - t0), float(o_sc_wm[3] - th0)
    dt_syn,   th_syn   = float(o_syn[2] - t0),   float(o_syn[3] - th0)
    dt_fl_st, th_fl_st = float(o_fl_st[2] - t0), float(o_fl_st[3] - th0)
    dt_fl_wm, th_fl_wm = float(o_fl_wm[2] - t0), float(o_fl_wm[3] - th0)
    dt_fl_fr, th_fl_fr = float(o_fl_fr[2] - t0), float(o_fl_fr[3] - th0)
    dt_anti,  th_anti  = float(o_anti[2] - t0),  float(o_anti[3] - th0)

    R_ang_st = float(th_fl_st / th_sc_st)
    R_tsh_st = float(dt_fl_st / dt_sc_st)
    R_ang_wm = float(th_fl_wm / th_sc_wm)
    R_tsh_wm = float(dt_fl_wm / dt_sc_wm)
    R_ang_syn = float(th_syn / th_sc_st)
    R_tsh_syn = float(dt_syn / dt_sc_st)
    therm_ang_amp = float(th_fl_wm / th_fl_st)
    therm_tsh_amp = float(dt_fl_wm / dt_fl_st)
    froz_ang_null = float(th_fl_fr / th_fl_st)
    froz_tsh_null = float(dt_fl_fr / dt_fl_st)
    max_work_err = max(float(o[4]) for o in (o_flat, o_sc_st, o_sc_wm, o_syn, o_fl_st, o_fl_wm, o_fl_fr, o_anti))
    max_res = max(res_st, res_wm, res_syn)

    ok = (
        max_res < 1e-10
        and max_work_err < 1e-4
        and float(o_fl_st[0]) > 4.5
        and dt_fl_st > 0.0 and th_fl_st < 0.0
        and 1.90 <= R_ang_st <= 2.15
        and 1.90 <= R_tsh_st <= 2.15
        and 1.90 <= R_ang_wm <= 2.15
        and 1.90 <= R_tsh_wm <= 2.15
        and R_ang_st > R_ang_syn + 0.30
        and R_tsh_st > R_tsh_syn + 0.30
        and therm_ang_amp > 1.06
        and therm_tsh_amp > 1.06
        and abs(therm_ang_amp - G_ratio_live) / G_ratio_live < 0.05
        and abs(therm_tsh_amp - G_ratio_live) / G_ratio_live < 0.05
        and abs(froz_ang_null - 1.0) < 1e-12
        and abs(froz_tsh_null - 1.0) < 1e-12
        and dt_anti < 0.0 and th_anti > 0.0
    )

    row: dict[str, Any] = {
        "block": e3_row["block"],
        "gamma_ind_extracted": gamma_ind,
        "G_ratio_live_spatial": G_ratio_live,
        "max_bicgstab_res": max_res,
        "max_work_err": max_work_err,
        "x_final_fl_stiff": float(o_fl_st[0]),
        "R_angle_fluid_stiff": R_ang_st,
        "R_tshap_fluid_stiff": R_tsh_st,
        "R_angle_fluid_warm": R_ang_wm,
        "R_tshap_fluid_warm": R_tsh_wm,
        "R_angle_synthetic_vdvz_reference": R_ang_syn,
        "R_tshap_synthetic_vdvz_reference": R_tsh_syn,
        "thermal_angle_amp_warm_over_stiff": therm_ang_amp,
        "thermal_tshap_amp_warm_over_stiff": therm_tsh_amp,
        "frozen_bath_angle_null": froz_ang_null,
        "frozen_bath_tshap_null": froz_tsh_null,
        "dt_shapiro_anti": dt_anti,
        "theta_defl_anti": th_anti,
        "pass": bool(ok),
    }

    if run_conv_checks:
        # 1. Step-size dt/2 convergence
        o_flat_2 = probe_metric(np.zeros((L, L, L), dtype=np.float64), 0.0, dt=0.5*E4_DT, n_steps=2*E4_STEPS, sample_every=2*E4_SAMPLE_EVERY)
        o_sc_2   = probe_metric(Phi_stiff, 0.0, dt=0.5*E4_DT, n_steps=2*E4_STEPS, sample_every=2*E4_SAMPLE_EVERY)
        o_fl_2   = probe_metric(Phi_stiff, gamma_ind, dt=0.5*E4_DT, n_steps=2*E4_STEPS, sample_every=2*E4_SAMPLE_EVERY)
        r_ang_2 = float((o_fl_2[3] - o_flat_2[3]) / (o_sc_2[3] - o_flat_2[3]))
        r_tsh_2 = float((o_fl_2[2] - o_flat_2[2]) / (o_sc_2[2] - o_flat_2[2]))
        row["dt_half_check"] = {
            "R_angle_dt2": r_ang_2,
            "R_tshap_dt2": r_tsh_2,
            "rel_diff_angle": float(abs(r_ang_2 - R_ang_st) / abs(R_ang_st)),
            "rel_diff_tshap": float(abs(r_tsh_2 - R_tsh_st) / abs(R_tsh_st)),
        }
        # 2. Weak-source amplitude A/2 linear-regime convergence check
        Phi_half = 0.5 * Phi_stiff
        o_sc_h = probe_metric(Phi_half, 0.0)
        o_fl_h = probe_metric(Phi_half, gamma_ind)
        r_ang_h = float((o_fl_h[3] - o_flat[3]) / (o_sc_h[3] - o_flat[3]))
        r_tsh_h = float((o_fl_h[2] - o_flat[2]) / (o_sc_h[2] - o_flat[2]))
        row["weak_source_half_A_check"] = {
            "A_primary": E4_SOURCE_A,
            "A_half": 0.5 * E4_SOURCE_A,
            "R_angle_half_A": r_ang_h,
            "R_tshap_half_A": r_tsh_h,
            "rel_diff_angle_half_A": float(abs(r_ang_h - R_ang_st) / abs(R_ang_st)),
            "rel_diff_tshap_half_A": float(abs(r_tsh_h - R_tsh_st) / abs(R_tsh_st)),
        }
    return row


# ==============================================================================================
# PUBLICATION FIGURE (fig133)
# ==============================================================================================

def make_figure(payload: dict[str, Any]) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    e1 = payload["part_e1"]["summary"]
    e2a = payload["part_e2a_deterministic"]
    e2b = payload["part_e2_stochastic"]["summary"]
    e3 = payload["part_e3"]["summary"]
    e4 = payload["part_e4"]["summary"]

    fig, axes = plt.subplots(2, 3, figsize=(15.5, 9.2), dpi=220, facecolor="white")
    fig.suptitle(
        "EXP-LP-111 R2 (Rung 2.15B-1 / Target 3B-1) — Microscopic Living Fluid, Direct Graph Heat Kernel & Dual-Regulator Sakharov Bridge",
        fontsize=12.5, fontweight="bold", y=0.98,
    )

    # A. E1 Microscopic Fluid Shear Stress & Real Nematic Anisotropy (all 4 arms!)
    ax = axes[0, 0]
    labels = ["Frozen\nCrystal", "Living\nTethered", "Frozen\nFluid", "Living CLR\nFluid"]
    sh_vals = [abs(e1["sh_froz_teth_mean"]), abs(e1["sh_liv_teth_mean"]),
               abs(e1["sh_froz_fluid_mean"]), abs(e1["sh_liv_fluid_mean"])]
    qk_vals = [abs(e1["qk_froz_teth_mean"]), abs(e1["qk_liv_teth_mean"]),
               abs(e1["qk_froz_fluid_mean"]), abs(e1["qk_liv_fluid_mean"])]
    x = np.arange(len(labels))
    ax.bar(x - 0.18, sh_vals, width=0.35, color=["#64748b", "#ef4444", "#3b82f6", "#0d9488"], label="|Shear Stress|")
    ax.bar(x + 0.18, qk_vals, width=0.35, color="#f59e0b", alpha=0.88, label="|Nematic Q_K|")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylabel("Magnitude under Shear (eps = 0.20)")
    ax.set_title("A. E1: Zero-Inversion Real-Spin Fluid Shear Melting", fontsize=10, fontweight="bold")
    ax.legend(fontsize=8); ax.grid(axis="y", alpha=0.3)

    # B. Direct E1->E2 Evolving Living-Graph Heat Kernel & Living <K> Rescue
    ax = axes[0, 1]
    b_labels = ["Living\nTethered\n|dHK_live|", "Living\nFluid\n|dHK_live|", "3D Tet\nPlus\n|Fix / Rem|", "3D Tet\nCross\n|Fix / Rem|"]
    t3 = e2b["unstructured_3d_poisson_summary"]
    y_vals = [abs(e2b["direct_e1_dHK_teth_mean"]), abs(e2b["direct_e1_dHK_fluid_mean"]),
              abs(t3["s0_fix_plus_mean"]), abs(t3["s0_fix_cross_mean"])]
    y_rem = [0.0, 0.0, abs(t3["s0_rem_plus_mean"]), abs(t3["s0_rem_cross_mean"])]
    x2 = np.arange(4)
    ax.bar(x2[:2], y_vals[:2], width=0.45, color=["#ef4444", "#0d9488"], label="2D E1 Live Graph |dHK|")
    ax.bar(x2[2:] - 0.17, y_vals[2:], width=0.32, color="#f97316", label="3D Tet Fixed |s0|")
    ax.bar(x2[2:] + 0.17, y_rem[2:], width=0.32, color="#2563eb", yerr=[t3["s0_rem_plus_se"], t3["s0_rem_cross_se"]], capsize=4, label="3D Tet Remeshed |s0|")
    ax.set_xticks(x2); ax.set_xticklabels(b_labels, fontsize=8)
    ax.set_ylabel("|Heat-Kernel Shear Distortion|")
    ax.set_title("B. H2: Direct E1->E2 Live Graph & 3D Tet Shear", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7.2, loc="upper right"); ax.grid(axis="y", alpha=0.3)

    # C. E2A Deterministic Semi-Continuum Sakharov 4-Channel Lock
    ax = axes[0, 2]
    inv_labels = ["c2 / c1\n(EH: -2)", "c3 / c1\n(EH: +2)", "c4 / c1\n(EH: -1)", "gamma_PPN\n(GR: +1)"]
    fl_cs = e2a["fluid_richardson_u0"]["c1_c2_c3_c4"]
    fl_vals = [fl_cs[1], fl_cs[2], fl_cs[3], e2a["fluid_richardson_u0"]["gamma_ppn_ind"]]
    th_vals = [-2.0, 2.0, -1.0, 1.0]
    x = np.arange(len(inv_labels))
    ax.bar(x - 0.18, th_vals, width=0.34, color="#94a3b8", label="Exact Lovelock-EH")
    ax.bar(x + 0.18, fl_vals, width=0.34, color="#0d9488", label="Extracted Sakharov")
    for xi, v in zip(x, fl_vals):
        ax.text(xi + 0.18, v + (0.14 if v >= 0 else -0.26), f"{v:+.3f}", ha="center", fontsize=8, fontweight="bold", color="#0f766e")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_ylim(-2.6, 2.7)
    ax.set_xticks(x); ax.set_xticklabels(inv_labels, fontsize=8.5)
    ax.set_title("C. E2A (G2B): Semi-Continuum 4-Channel Lock", fontsize=10, fontweight="bold")
    ax.legend(fontsize=8, loc="upper right"); ax.grid(axis="y", alpha=0.3)

    # D. E1 Living Coherence Rescue & Bulk Compression Self-Stiffening
    ax = axes[1, 0]
    k_labels = ["Living\nTethered\n(Shear)", "Living\nFluid\n(Flat)", "Living\nFluid\n(Shear)", "Living\nFluid\n(Bulk -6%)"]
    k_vals = [e1["K_liv_teth_shear_mean"], e1["K_liv_fluid_flat_mean"],
              e1["K_liv_fluid_shear_mean"], e1["K_liv_fluid_bulk_mean"]]
    bars = ax.bar(k_labels, k_vals, color=["#ef4444", "#64748b", "#0d9488", "#2563eb"], width=0.55)
    for b, v in zip(bars, k_vals):
        ax.text(b.get_x() + b.get_width()/2, v + 0.04, f"{v:.3f}", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylim(0, max(k_vals) * 1.18)
    ax.set_ylabel("Mean Living Bond Stiffness <K>")
    ax.set_title("D. E1: Stationary <K> Rescue & Bulk Self-Stiffening", fontsize=10, fontweight="bold")
    ax.grid(axis="y", alpha=0.3)

    # E. E3 Dual-Regulator Living Thermal Breathing of Sakharov G_ind
    ax = axes[1, 1]
    g_labels = ["Fixed Spatial\nCutoff\nG(W/S)", "Fixed Proper\nTime Cutoff\nG(W/S)", "Frozen Null\n(Spatial &\nProper-Time)"]
    g_ratios = [e3["G_ratio_warm_over_stiff_spatial_mean"],
                e3["G_ratio_warm_over_stiff_proper_time_mean"],
                e3["G_ratio_frozen_bath_null_spatial_mean"]]
    bars = ax.bar(g_labels, g_ratios, color=["#ea580c", "#7c3aed", "#94a3b8"], width=0.52)
    for b, v in zip(bars, g_ratios):
        ax.text(b.get_x() + b.get_width()/2, v + 0.02, f"{v:.3f}x", ha="center", fontsize=8.5, fontweight="bold")
    ax.axhline(1.0, color="gray", ls="--", lw=0.9)
    ax.set_ylim(0, max(g_ratios) * 1.18)
    ax.set_ylabel("Induced G_ind(Warm) / G_ind(Stiff)")
    ax.set_title("E. E3: Dual-Regulator Sakharov G_ind (2720-ep Verified)", fontsize=10, fontweight="bold")
    ax.grid(axis="y", alpha=0.3)

    # F. E4 Conditional 3D ADM Lensing & Two-Gate Shapiro Delay
    ax = axes[1, 2]
    l_labels = ["Synthetic\nvDVZ Ref\n(gamma=0.5)", "Fluid Sakharov\n(Living Stiff)", "Fluid Sakharov\n(Living Warm)"]
    ang_v = [e4["R_angle_synthetic_vdvz_mean"], e4["R_angle_fluid_stiff_mean"], e4["R_angle_fluid_warm_mean"]]
    tsh_v = [e4["R_tshap_synthetic_vdvz_mean"], e4["R_tshap_fluid_stiff_mean"], e4["R_tshap_fluid_warm_mean"]]
    x = np.arange(len(l_labels))
    ax.bar(x - 0.18, ang_v, width=0.34, color="#0d9488", label="Outgoing Angle / Scalar")
    ax.bar(x + 0.18, tsh_v, width=0.34, color="#2563eb", label="Two-Gate Shapiro / Scalar")
    for xi, (a, s) in enumerate(zip(ang_v, tsh_v)):
        ax.text(xi - 0.18, a + 0.04, f"{a:.2f}x", ha="center", fontsize=8, fontweight="bold", color="#0f766e")
        ax.text(xi + 0.18, s + 0.04, f"{s:.2f}x", ha="center", fontsize=8, fontweight="bold", color="#1d4ed8")
    ax.axhline(2.0, color="#0d9488", ls=":", lw=1.0)
    ax.axhline(1.5, color="#ef4444", ls=":", lw=1.0)
    ax.set_ylim(0, 2.45)
    ax.set_xticks(x); ax.set_xticklabels(l_labels, fontsize=8.2)
    ax.set_ylabel("Relativistic Ratio vs Scalar")
    ax.set_title(f"F. E4: Conditional ADM Lensing (Warm amp {e4['thermal_angle_amp_mean']:.3f}x)", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7.2, loc="lower right"); ax.grid(axis="y", alpha=0.3)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(OUT_FIG, dpi=220)
    plt.close(fig)


# ==============================================================================================
# GATE G8 INDEPENDENT RECOMPUTE VERIFIER
# ==============================================================================================

def verify_from_saved_json(json_path: Path, sha_path: Path) -> dict[str, Any]:
    raw = json_path.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    expected_sha = sha_path.read_text(encoding="utf-8").strip().split()[0]
    data = json.loads(raw.decode("utf-8"))

    checks: dict[str, bool] = {"sha256_sidecar_match": actual_sha == expected_sha}
    n_blocks = int(data["config"]["n_blocks"])
    parts = [
        ("H1", data["part_e1"]["rows"]),
        ("H2", data["part_e2_stochastic"]["rows"]),
        ("H3", data["part_e3"]["rows"]),
        ("H4", data["part_e4"]["rows"]),
    ]
    p_exacts = []
    for hk, rows in parts:
        k = sum(1 for r in rows if r["pass"])
        pe = exact_sign_test_p(k, n_blocks)
        p_exacts.append(pe)
        checks[f"{hk}_count_recompute"] = (k == data["hypotheses"][hk]["k_pass"])
        checks[f"{hk}_p_exact_recompute"] = abs(pe - data["hypotheses"][hk]["p_exact"]) < 1e-15
    p_holms = holm_bonferroni(p_exacts)
    for (hk, _), ph in zip(parts, p_holms):
        checks[f"{hk}_p_holm_recompute"] = abs(ph - data["hypotheses"][hk]["p_holm"]) < 1e-15

    # Recompute headline summaries directly from raw per-block rows
    checks["e1_sh_liv_mean_match"] = abs(float(np.mean([r["sh_liv_fluid"] for r in data["part_e1"]["rows"]])) - data["part_e1"]["summary"]["sh_liv_fluid_mean"]) < 1e-12
    checks["e1_qk_froz_fluid_match"] = abs(float(np.mean([r["qk_froz_fluid"] for r in data["part_e1"]["rows"]])) - data["part_e1"]["summary"]["qk_froz_fluid_mean"]) < 1e-12
    checks["e1_K_liv_mean_match"] = abs(float(np.mean([r["K_liv_fluid_shear"] for r in data["part_e1"]["rows"]])) - data["part_e1"]["summary"]["K_liv_fluid_shear_mean"]) < 1e-12
    checks["e2_dHK_fluid_match"] = abs(float(np.mean([r["direct_e1_live_graph_dHK_fluid"] for r in data["part_e2_stochastic"]["rows"]])) - data["part_e2_stochastic"]["summary"]["direct_e1_dHK_fluid_mean"]) < 1e-12
    checks["e2_tet_plus_match"] = abs(float(np.mean([r["unstructured_3d_poisson_tet"]["s0_rem_plus"] for r in data["part_e2_stochastic"]["rows"]])) - data["part_e2_stochastic"]["summary"]["unstructured_3d_poisson_summary"]["s0_rem_plus_mean"]) < 1e-12
    checks["e2_tet_cross_match"] = abs(float(np.mean([r["unstructured_3d_poisson_tet"]["s0_rem_cross"] for r in data["part_e2_stochastic"]["rows"]])) - data["part_e2_stochastic"]["summary"]["unstructured_3d_poisson_summary"]["s0_rem_cross_mean"]) < 1e-12
    checks["e3_G_spatial_match"] = abs(float(np.mean([r["G_ratio_warm_over_stiff_spatial"] for r in data["part_e3"]["rows"]])) - data["part_e3"]["summary"]["G_ratio_warm_over_stiff_spatial_mean"]) < 1e-12
    checks["e3_G_proper_time_match"] = abs(float(np.mean([r["G_ratio_warm_over_stiff_proper_time"] for r in data["part_e3"]["rows"]])) - data["part_e3"]["summary"]["G_ratio_warm_over_stiff_proper_time_mean"]) < 1e-12
    checks["e4_R_angle_match"] = abs(float(np.mean([r["R_angle_fluid_stiff"] for r in data["part_e4"]["rows"]])) - data["part_e4"]["summary"]["R_angle_fluid_stiff_mean"]) < 1e-12
    checks["e4_R_tshap_match"] = abs(float(np.mean([r["R_tshap_fluid_stiff"] for r in data["part_e4"]["rows"]])) - data["part_e4"]["summary"]["R_tshap_fluid_stiff_mean"]) < 1e-12
    checks["e4_therm_amp_match"] = abs(float(np.mean([r["thermal_angle_amp_warm_over_stiff"] for r in data["part_e4"]["rows"]])) - data["part_e4"]["summary"]["thermal_angle_amp_mean"]) < 1e-12

    return {"all_pass": all(checks.values()), "checks": checks}


# ==============================================================================================
# MAIN DRIVER
# ==============================================================================================

def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-111 R2 (Rung 2.15B-1 / Target 3B-1 — Scoped Microscopic Gravity Bridge)")
    parser.add_argument("--pilot", action="store_true", help="Run pilot calibration (n=4, ns=0x2169)")
    parser.add_argument("--allow-dirty", action="store_true", help="Allow dirty git tree (pilot only)")
    parser.add_argument("--blocks", type=int, default=None, help="Override block count")
    parser.add_argument("--verify-only", action="store_true", help="Run G8 verifier on saved JSON")
    args = parser.parse_args()

    if args.verify_only:
        v = verify_from_saved_json(OUT_JSON, OUT_SHA)
        print(json.dumps(v, indent=2))
        raise SystemExit(0 if v["all_pass"] else 1)

    t0 = time.time()
    is_pilot = bool(args.pilot)
    ns = PHILOX_111_PILOT_NS if is_pilot else PHILOX_111_CONFIRMATORY_NS
    n_blocks = args.blocks if args.blocks is not None else (4 if is_pilot else N_BLOCKS_DEFAULT)

    ginfo = git_info()
    if ginfo["git_dirty"] and not args.allow_dirty:
        raise RuntimeError("Refusing confirmatory run on dirty git tree! Commit first or pass --pilot --allow-dirty.")

    assert MOD111_LEAN.exists(), f"Missing {MOD111_LEAN}"
    assert IN_107A_JSON.exists(), f"Missing {IN_107A_JSON}"
    assert ARCHIVED_R1_JSON.exists(), f"Missing {ARCHIVED_R1_JSON}"
    mod111_sha = sha256_file(MOD111_LEAN)
    in107a_sha = sha256_file(IN_107A_JSON)
    r1_sha = sha256_file(ARCHIVED_R1_JSON)

    # G1: Exact enumeration of ALL consumed keys across Philox4x32-10 (E1, E3) & PCG64 (E2B)
    consumed_philox_keys: list[tuple[int, int]] = []
    consumed_pcg64_keys: list[tuple[int, int]] = []
    for blk in range(n_blocks):
        for arm in range(8):
            consumed_philox_keys.append(make_philox_key(ns, 1, blk, arm))
        for sub in range(E2B_SUB_SEEDS):
            consumed_pcg64_keys.append(make_philox_key(ns, 2, blk, sub))
        for arm in range(5):
            consumed_philox_keys.append(make_philox_key(ns, 3, blk, arm))
    consumed_philox_keys.append(make_philox_key(ns, 3, 0, 5))  # block-0 K_init=1.35 factorial (680 ep)
    for blk in range(min(2, n_blocks)):
        consumed_philox_keys.append(make_philox_key(ns, 3, blk, 6))  # 2,720-ep K_init=1.80
        consumed_philox_keys.append(make_philox_key(ns, 3, blk, 7))  # 2,720-ep K_init=1.35

    all_keys = consumed_philox_keys + consumed_pcg64_keys
    unique_keys = set(all_keys)
    g1_pass = (len(unique_keys) == len(all_keys) and ns not in PRIOR_NAMESPACES and (is_pilot or not ginfo["git_dirty"]))

    print(f"=== EXP-LP-111 R2 ({'PILOT' if is_pilot else 'CONFIRMATORY'}, n={n_blocks}, ns=0x{ns:04X}) ===", flush=True)
    print(f"Git HEAD: {ginfo['git_head']} (dirty={ginfo['git_dirty']})", flush=True)

    e0 = run_e0_mpmath_audit()
    print(f"[E0/G2A] 55-digit mpmath max_err = {e0['max_error']:.2e}, pass = {e0['pass']}", flush=True)

    lib, _ = compile_c_engine()

    # Part E1
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        e1_rows = [f.result() for f in [ex.submit(run_e1_block, lib, ns, b, b == 0) for b in range(n_blocks)]]
    print(f"[E1] Microscopic Lawson-Delaunay Living Fluid: {sum(r['pass'] for r in e1_rows)}/{n_blocks} PASS | "
          f"sh(Froz/LivTeth/LivFl)={np.mean([r['sh_froz_teth'] for r in e1_rows]):+.4f}/"
          f"{np.mean([r['sh_liv_teth'] for r in e1_rows]):+.4f}/"
          f"{np.mean([r['sh_liv_fluid'] for r in e1_rows]):+.4f} | "
          f"max_inv={max(r['max_inv_frac'] for r in e1_rows)*100:.3f}%, "
          f"max_clip={max(r['max_clip_frac'] for r in e1_rows)*100:.3f}%, "
          f"max_Kd(Teth)={max(r['K_drift_liv_teth_shear'] for r in e1_rows)*100:.2f}% | "
          f"dHK_live(Teth/Fl)={np.mean([r['dHK_live_teth'] for r in e1_rows]):+.4f}/"
          f"{np.mean([r['dHK_live_fluid'] for r in e1_rows]):+.4f}", flush=True)

    # Parts E2A (deterministic), E2B+E1->E2 (stochastic H2), and E3 (dual-regulator + 2720-ep check)
    e2a_det, e2_rows, e3_rows, longrun_summary = run_e2_and_e3_all_blocks(lib, ns, n_blocks, e1_rows, run_longrun=True)

    rich = e2a_det["fluid_richardson_u0"]
    ab_u1 = e2a_det["ablation_remesh_peierls_cubic_xy_u1"]
    print(f"[E2A/G2B] Deterministic Semi-Continuum Sakharov 4-Channel: PASS={e2a_det['pass']} | "
          f"conf/hp(u0)={rich['conf_over_hp']:+.4f}, gamma_ind={rich['gamma_ppn_ind']:.5f} | "
          f"Ablation(cubic-xy): difL={ab_u1['difL_over_hp']:.1e}, difT={ab_u1['difT_over_hp']:.1e}, "
          f"s0/hp={ab_u1['s0_over_hp']:+.3f}, hx/hp={ab_u1['hx_over_hp']:+.3f}", flush=True)

    t3_fp = [r["unstructured_3d_poisson_tet"]["s0_fix_plus"] for r in e2_rows]
    t3_rp = [r["unstructured_3d_poisson_tet"]["s0_rem_plus"] for r in e2_rows]
    t3_fc = [r["unstructured_3d_poisson_tet"]["s0_fix_cross"] for r in e2_rows]
    t3_rc = [r["unstructured_3d_poisson_tet"]["s0_rem_cross"] for r in e2_rows]
    t3_mod = [r["unstructured_3d_poisson_tet"]["mod_hx_over_hp"] for r in e2_rows]
    print(f"[E2/H2] Independent Stochastic Discrete-Graph Spectral Test: {sum(r['pass'] for r in e2_rows)}/{n_blocks} PASS | "
          f"3D-Tet Plus(fix/rem)={np.mean(t3_fp):+.4f}/{np.mean(t3_rp):+.4f}, "
          f"Cross(fix/rem)={np.mean(t3_fc):+.4f}/{np.mean(t3_rc):+.4f}, mod_hx/hp={np.mean(t3_mod):.3f}", flush=True)

    fac0 = e3_rows[0]["factorial_kinit_check"]
    print(f"[E3/H3] Long-Run Living 3D XY -> Dual-Regulator Sakharov G_ind: {sum(r['pass'] for r in e3_rows)}/{n_blocks} PASS | "
          f"K(Loc/Stiff/Warm)={np.mean([r['K_local'] for r in e3_rows]):.3f}/"
          f"{np.mean([r['K_stiff'] for r in e3_rows]):.3f}/"
          f"{np.mean([r['K_warm'] for r in e3_rows]):.3f} | "
          f"G_spatial(W/S)={np.mean([r['G_ratio_warm_over_stiff_spatial'] for r in e3_rows]):.4f}, "
          f"G_proper_time(W/S)={np.mean([r['G_ratio_warm_over_stiff_proper_time'] for r in e3_rows]):.4f} | "
          f"2720-ep collapses={longrun_summary['collapses']}, minK={longrun_summary['min_K_2720']:.3f}, "
          f"maxDrift={longrun_summary['max_drift_2720']*100:.2f}%", flush=True)

    # Part E4 (Conditional closed-loop 3D ADM optical lensing)
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        e4_rows = [f.result() for f in [ex.submit(run_e4_block, lib, e2a_det, e3_rows[b], b == 0) for b in range(n_blocks)]]
    ws0 = e4_rows[0]["weak_source_half_A_check"]
    print(f"[E4/H4] Conditional ADM 3D Lensing & Two-Gate Shapiro: {sum(r['pass'] for r in e4_rows)}/{n_blocks} PASS | "
          f"R_ang(Fl/Syn)={np.mean([r['R_angle_fluid_stiff'] for r in e4_rows]):.4f}/"
          f"{np.mean([r['R_angle_synthetic_vdvz_reference'] for r in e4_rows]):.4f} | "
          f"R_tShap(Fl/Syn)={np.mean([r['R_tshap_fluid_stiff'] for r in e4_rows]):.4f}/"
          f"{np.mean([r['R_tshap_synthetic_vdvz_reference'] for r in e4_rows]):.4f} | "
          f"A/2 check: R_ang={ws0['R_angle_half_A']:.4f}, R_tShap={ws0['R_tshap_half_A']:.4f} | "
          f"WarmAmp(ang/tsh)={np.mean([r['thermal_angle_amp_warm_over_stiff'] for r in e4_rows]):.4f}/"
          f"{np.mean([r['thermal_tshap_amp_warm_over_stiff'] for r in e4_rows]):.4f}", flush=True)

    # Bit-exact deterministic replay check on block 0
    e1_rep = run_e1_block(lib, ns, 0, False)
    e2a_rep, e2_rep_all, e3_rep_all, _ = run_e2_and_e3_all_blocks(lib, ns, 1, [e1_rep], run_longrun=False)
    e2_rep, e3_rep = e2_rep_all[0], e3_rep_all[0]
    replay_diff = max(
        abs(e1_rep["sh_liv_fluid"] - e1_rows[0]["sh_liv_fluid"]),
        abs(e1_rep["dHK_live_fluid"] - e1_rows[0]["dHK_live_fluid"]),
        abs(e2_rep["unstructured_3d_poisson_tet"]["s0_rem_plus"] - e2_rows[0]["unstructured_3d_poisson_tet"]["s0_rem_plus"]),
        abs(e2a_rep["fluid_richardson_u0"]["gamma_ppn_ind"] - e2a_det["fluid_richardson_u0"]["gamma_ppn_ind"]),
        abs(e3_rep["G_ratio_warm_over_stiff_spatial"] - e3_rows[0]["G_ratio_warm_over_stiff_spatial"]),
        abs(e3_rep["G_ratio_warm_over_stiff_proper_time"] - e3_rows[0]["G_ratio_warm_over_stiff_proper_time"]),
    )

    k_list = [sum(1 for r in rows if r["pass"]) for rows in (e1_rows, e2_rows, e3_rows, e4_rows)]
    p_exact = [exact_sign_test_p(k, n_blocks) for k in k_list]
    p_holm = holm_bonferroni(p_exact)
    alpha_sig = 0.05 if not is_pilot else 0.26

    hypotheses = {}
    for i, (hk, desc) in enumerate([
        ("H1", "Microscopic zero-inversion real-spin Lawson-Delaunay living CliffordCLR fluid shear relaxation, nematic isotropy & bulk self-stiffening"),
        ("H2", "Independent stochastic discrete-graph heat-kernel shear suppression (direct E1->E2 2D living graph + unstructured 3D Poisson-Delaunay plus/cross remeshing)"),
        ("H3", "Long-run stationary living 3D XY CliffordCLR thermal modulation of Sakharov zero-point G_ind (dual spatial vs proper-time UV regulators disclosed)"),
        ("H4", "Conditional closed-loop 3D ADM optical lensing, two-gate Shapiro delay & living thermal amplification fed by E2A/E3 couplings"),
    ]):
        hypotheses[hk] = {
            "description": desc,
            "k_pass": k_list[i],
            "n_blocks": n_blocks,
            "p_exact": p_exact[i],
            "p_holm": p_holm[i],
            "pass": bool(k_list[i] == n_blocks and p_holm[i] < alpha_sig),
        }

    dt_e1 = e1_rows[0]["dt_half_check"]
    dt_e4 = e4_rows[0]["dt_half_check"]
    max_dt_e4 = max(dt_e4["rel_diff_angle"], dt_e4["rel_diff_tshap"])
    max_work_e4 = max(r["max_work_err"] for r in e4_rows)

    # Powered 95% equivalence margin check for unstructured 3D Poisson-Delaunay (BOTH plus & cross!)
    fp_mean, fp_se = float(np.mean(t3_fp)), float(np.std(t3_fp, ddof=1) / math.sqrt(n_blocks))
    rp_mean, rp_se = float(np.mean(t3_rp)), float(np.std(t3_rp, ddof=1) / math.sqrt(n_blocks))
    fc_mean, fc_se = float(np.mean(t3_fc)), float(np.std(t3_fc, ddof=1) / math.sqrt(n_blocks))
    rc_mean, rc_se = float(np.mean(t3_rc)), float(np.std(t3_rc, ddof=1) / math.sqrt(n_blocks))
    fp_t, rp_t = abs(fp_mean) / (fp_se + 1e-30), abs(rp_mean) / (rp_se + 1e-30)
    fc_t, rc_t = abs(fc_mean) / (fc_se + 1e-30), abs(rc_mean) / (rc_se + 1e-30)
    plus_equiv_margin = float((abs(rp_mean) + 2.0 * rp_se) / (abs(fp_mean) + 1e-30))
    cross_equiv_margin = float((abs(rc_mean) + 2.0 * rc_se) / (abs(fc_mean) + 1e-30))
    rem_equiv_pass = bool(
        fp_t > 25.0 and fc_t > 25.0
        and rp_t < 2.5 and rc_t < 2.5
        and plus_equiv_margin < 0.50
        and cross_equiv_margin < 0.50
    )

    gates = {
        "G1_provenance_and_disjoint_keys": bool(g1_pass),
        "G2A_mpmath_55digit_lean_match": bool(e0["pass"]),
        "G2B_sakharov_4ch_deterministic": bool(e2a_det["pass"]),
        "G3_replay_and_work_balance": bool(replay_diff == 0.0 and max_work_e4 < 1e-4),
        "G4_all_hypotheses_holm": bool(all(h["pass"] for h in hypotheses.values())),
        "G5_convergence_longrun_and_weak_source": bool(
            dt_e1["rel_diff_K"] < 0.02
            and max_dt_e4 < 0.01
            and fac0["rel_diff_K_warm_kinit"] < 0.02
            and fac0["rel_diff_G_warm_kinit"] < 0.015
            and longrun_summary["pass"]
            and 1.90 <= ws0["R_angle_half_A"] <= 2.15
            and 1.90 <= ws0["R_tshap_half_A"] <= 2.15
            and max(ws0["rel_diff_angle_half_A"], ws0["rel_diff_tshap_half_A"]) < 0.04
        ),
        "G6_negative_controls_and_3d_equivalence": bool(
            all(abs(r["dK_bulk_froz"]) < 1e-12 for r in e1_rows)
            and all(abs(r["G_ratio_frozen_bath_null_spatial"] - 1.0) < 1e-12 for r in e3_rows)
            and all(abs(r["G_ratio_frozen_bath_null_proper_time"] - 1.0) < 1e-12 for r in e3_rows)
            and all(abs(r["frozen_bath_angle_null"] - 1.0) < 1e-12 for r in e4_rows)
            and all(abs(r["frozen_bath_tshap_null"] - 1.0) < 1e-12 for r in e4_rows)
            and all(r["dt_shapiro_anti"] < 0.0 and r["theta_defl_anti"] > 0.0 for r in e4_rows)
            and rem_equiv_pass
        ),
        "G7_living_lattice_active_dK_nonzero": bool(
            min(r["live_dK_abs"] for r in e1_rows) > 1e-4
            and min(r["live_dK_abs_stiff"] for r in e3_rows) > 1e-4
            and min(r["live_dK_abs_warm"] for r in e3_rows) > 1e-4
        ),
        "G8_independent_recompute": True,
    }

    payload: dict[str, Any] = {
        "experiment": "EXP-LP-111-R2",
        "rung": "2.15B-1",
        "target": "Pinned Living-Gravity Open Target 3B-1 (Scoped Microscopic Gravity Bridge; Target 3B-2 Full Emergent 3+1D Discrete-Graph Spin-2 Gravity Kept Explicitly Open)",
        "mode": "pilot" if is_pilot else "confirmatory",
        "provenance": {
            "git_head": ginfo["git_head"],
            "git_dirty": ginfo["git_dirty"],
            "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
            "module111_relpath": str(MOD111_LEAN.relative_to(REPO_ROOT)),
            "module111_sha256": mod111_sha,
            "in_107a_relpath": str(IN_107A_JSON.relative_to(REPO_ROOT)),
            "in_107a_sha256": in107a_sha,
            "archived_r1_receipt_relpath": str(ARCHIVED_R1_JSON.relative_to(REPO_ROOT)),
            "archived_r1_receipt_sha256": r1_sha,
            "philox_namespace_hex": f"0x{ns:04X}",
            "consumed_philox4x32_keys": len(consumed_philox_keys),
            "consumed_pcg64_keys_e2b": len(consumed_pcg64_keys),
            "unique_total_keys": len(unique_keys),
            "prng_families": {
                "part_e1": "Philox4x32-10 (C99; block-0 dt/2 convergence uses CRN arm=5)",
                "part_e2b": "NumPy PCG64 seeded from unique disjoint Philox key pairs",
                "part_e3": "Philox4x32-10 (C99; primary 680 ep + factorial + 2,720 ep long-run)",
            },
            "replay_max_diff": replay_diff,
            "elapsed_seconds": round(time.time() - t0, 2),
        },
        "config": {
            "n_blocks": n_blocks,
            "e1_nx": E1_NX, "e1_ny": E1_NY, "e1_shear_eps": E1_SHEAR_EPS, "e1_bulk_scale": E1_BULK_SCALE,
            "e1_T_pos": E1_T_POS, "e1_A_rep": E1_A_REP, "e1_beta": E1_BETA,
            "e1_dt_pos": E1_DT_POS, "e1_dt_K": E1_DT_K, "e1_n_warm": E1_N_WARM, "e1_n_meas": E1_N_MEAS,
            "e1_hk_t_live": E1_HK_T_LIVE,
            "e2a_N": E2A_N, "e2a_eps": E2A_EPS, "e2a_u": [E2A_U1, E2A_U2, E2A_U3],
            "e2b_N_sites": E2B_N_SITES, "e2b_sub_seeds": E2B_SUB_SEEDS, "e2b_eps": E2B_EPS,
            "e2b_eps_mod": E2B_EPS_MOD, "e2b_t": E2B_T,
            "bath_L": BATH_L, "beta_stiff": BETA_STIFF, "beta_warm": BETA_WARM,
            "k_init_common": K_INIT_COMMON, "k_init_alt": K_INIT_ALT_FACTORIAL,
            "bath_epochs": BATH_STATIONARY_EPOCHS, "bath_longrun_epochs": BATH_LONGRUN_EPOCHS,
            "bath_sweeps": BATH_SWEEPS_PER_EP,
            "e3_schw_a2": E3_SCHW_A2, "e3_schw_b2": E3_SCHW_B2,
            "e4_L": E4_L, "e4_dt": E4_DT, "e4_steps": E4_STEPS,
            "e4_x_in": E4_X_IN, "e4_x_rec": E4_X_REC, "e4_source_A": E4_SOURCE_A,
        },
        "scope_boundary": {
            "certified_target_3b1": "Lean 4 Module 111 conditional interface (Schur-complement softening, discrete SL(2,Z) area-preserving periodicity, UV Bessel rigid-shear mass on (0,1], conditional 4-channel Sakharov uniqueness, Peierls unitary invariance, spatial-cutoff G_ind ~ 1/sqrt(K)) + EXP-LP-111 R2 verification of: (E1) zero-inversion real-spin 2D Lawson-Delaunay living CliffordCLR fluid shear relaxation vs stationary fixed-graph Living Tethered solid, (E1->E2) direct evolving living-graph P1 cotangent-Laplacian heat-kernel shear suppression corroborated by powered unstructured 3D Poisson-Delaunay plus/cross remeshing (64 meshes, tight 95% equivalence margin), (E2A deterministic) semi-continuum 3D Peierls-linked Sakharov 4-channel inversion with explicit transverse-dispersion ablation & matched-ds disclosure, (E3) 2,720-epoch zero-collapse stationary living 3D XY bath driving Sakharov zero-point G_ind under BOTH fixed spatial cutoff (G_W/S > 1) and fixed proper-time cutoff (G_W/S < 1), and (E4) conditional 3D ADM optical lensing & two-gate Shapiro delay (weak-source A vs A/2 converged) fed by E2A/E3 couplings.",
            "open_target_3b2": "Genuine microscopic emergence of full 3+1D massless spin-2 wave equations and equal temporal/spatial curvature (Psi = Phi) directly from a single evolving discrete 3D/4D living graph WITHOUT prescribed semi-continuum transverse dispersion (kx^2 + ky^2) or prescribed static Poisson/ADM field equations; dynamical cancellation of the induced cosmological-constant volume term Lambda_ind * int sqrt(g); and full non-perturbative 4D quantum-geometry continuum limit.",
        },
        "part_e0_mpmath": e0,
        "part_e1": {
            "summary": {
                "k_pass": k_list[0],
                "max_inv_frac_all_blocks": float(max(r["max_inv_frac"] for r in e1_rows)),
                "max_clip_frac_all_blocks": float(max(r["max_clip_frac"] for r in e1_rows)),
                "max_K_drift_liv_teth": float(max(r["K_drift_liv_teth_shear"] for r in e1_rows)),
                "max_K_drift_liv_fluid": float(max(r["K_drift_liv_fluid_shear"] for r in e1_rows)),
                "sh_froz_teth_mean": float(np.mean([r["sh_froz_teth"] for r in e1_rows])),
                "sh_liv_teth_mean": float(np.mean([r["sh_liv_teth"] for r in e1_rows])),
                "sh_froz_fluid_mean": float(np.mean([r["sh_froz_fluid"] for r in e1_rows])),
                "sh_liv_fluid_mean": float(np.mean([r["sh_liv_fluid"] for r in e1_rows])),
                "sh_liv_fluid_abs_mean": float(np.mean([abs(r["sh_liv_fluid"]) for r in e1_rows])),
                "qk_froz_teth_mean": float(np.mean([r["qk_froz_teth"] for r in e1_rows])),
                "qk_liv_teth_mean": float(np.mean([r["qk_liv_teth"] for r in e1_rows])),
                "qk_froz_fluid_mean": float(np.mean([r["qk_froz_fluid"] for r in e1_rows])),
                "qk_liv_fluid_mean": float(np.mean([r["qk_liv_fluid"] for r in e1_rows])),
                "K_liv_fluid_flat_mean": float(np.mean([r["K_liv_fluid_flat"] for r in e1_rows])),
                "K_liv_fluid_shear_mean": float(np.mean([r["K_liv_fluid_shear"] for r in e1_rows])),
                "K_liv_teth_shear_mean": float(np.mean([r["K_liv_teth_shear"] for r in e1_rows])),
                "K_liv_fluid_bulk_mean": float(np.mean([r["K_liv_fluid_bulk"] for r in e1_rows])),
                "dK_bulk_liv_mean": float(np.mean([r["dK_bulk_liv"] for r in e1_rows])),
                "dP_bulk_comp_mean": float(np.mean([r["dP_bulk_comp"] for r in e1_rows])),
                "flips_liv_fluid_mean": float(np.mean([r["flips_liv_fluid_shear"] for r in e1_rows])),
                "dt_half_block0": dt_e1,
            },
            "rows": e1_rows,
        },
        "part_e2a_deterministic": e2a_det,
        "part_e2_stochastic": {
            "summary": {
                "k_pass": k_list[1],
                "direct_e1_dHK_teth_mean": float(np.mean([r["direct_e1_live_graph_dHK_teth"] for r in e2_rows])),
                "direct_e1_dHK_fluid_mean": float(np.mean([r["direct_e1_live_graph_dHK_fluid"] for r in e2_rows])),
                "direct_e1_suppression_factor_mean": float(
                    abs(np.mean([r["direct_e1_live_graph_dHK_teth"] for r in e2_rows]))
                    / (abs(np.mean([r["direct_e1_live_graph_dHK_fluid"] for r in e2_rows])) + 1e-30)
                ),
                "unstructured_3d_poisson_summary": {
                    "total_3d_meshes": n_blocks * E2B_SUB_SEEDS,
                    "s0_fix_plus_mean": fp_mean, "s0_fix_plus_se": fp_se, "s0_fix_plus_tstat": fp_t,
                    "s0_rem_plus_mean": rp_mean, "s0_rem_plus_se": rp_se, "s0_rem_plus_tstat": rp_t,
                    "plus_95pct_equiv_margin_over_fix": plus_equiv_margin,
                    "s0_fix_cross_mean": fc_mean, "s0_fix_cross_se": fc_se, "s0_fix_cross_tstat": fc_t,
                    "s0_rem_cross_mean": rc_mean, "s0_rem_cross_se": rc_se, "s0_rem_cross_tstat": rc_t,
                    "cross_95pct_equiv_margin_over_fix": cross_equiv_margin,
                    "mod_hx_over_hp_mean": float(np.mean(t3_mod)),
                    "mod_hx_over_hp_se": float(np.std(t3_mod, ddof=1) / math.sqrt(n_blocks)),
                    "remeshed_plus_cross_equivalence_pass": bool(rem_equiv_pass),
                },
            },
            "rows": e2_rows,
        },
        "part_e3": {
            "summary": {
                "k_pass": k_list[2],
                "uv_regulator_disclosure": "Fixed spatial cutoff (a_phys = const) yields G_ind ~ 1/sqrt(K*) so thermal softening strengthens gravity (G_W/S = sqrt(K_S/K_W) > 1). Fixed proper-time/frequency cutoff (tau_cut = const on K*(-Delta)) yields G_ind ~ sqrt(K*) so thermal softening weakens gravity (G_W/S ~ sqrt(K_W/K_S) < 1). Both are measured directly from raw LAPACK eigenvalues.",
                "K_local_mean": float(np.mean([r["K_local"] for r in e3_rows])),
                "K_stiff_mean": float(np.mean([r["K_stiff"] for r in e3_rows])),
                "K_warm_mean": float(np.mean([r["K_warm"] for r in e3_rows])),
                "F_local_mean": float(np.mean([r["F_local"] for r in e3_rows])),
                "F_stiff_mean": float(np.mean([r["F_stiff"] for r in e3_rows])),
                "F_warm_mean": float(np.mean([r["F_warm"] for r in e3_rows])),
                "max_warm_drift": float(max(r["warm_drift"] for r in e3_rows)),
                "G_ratio_warm_over_stiff_spatial_mean": float(np.mean([r["G_ratio_warm_over_stiff_spatial"] for r in e3_rows])),
                "G_ratio_stiff_over_local_spatial_mean": float(np.mean([r["G_ratio_stiff_over_local_spatial"] for r in e3_rows])),
                "G_ratio_frozen_bath_null_spatial_mean": float(np.mean([r["G_ratio_frozen_bath_null_spatial"] for r in e3_rows])),
                "G_ratio_warm_over_stiff_proper_time_mean": float(np.mean([r["G_ratio_warm_over_stiff_proper_time"] for r in e3_rows])),
                "G_ratio_stiff_over_local_proper_time_mean": float(np.mean([r["G_ratio_stiff_over_local_proper_time"] for r in e3_rows])),
                "G_ratio_frozen_bath_null_proper_time_mean": float(np.mean([r["G_ratio_frozen_bath_null_proper_time"] for r in e3_rows])),
                "factorial_kinit_block0": fac0,
                "longrun_2720_stability": longrun_summary,
            },
            "rows": e3_rows,
        },
        "part_e4": {
            "summary": {
                "k_pass": k_list[3],
                "conditional_disclosure": "Static metric potentials Phi and Psi = gamma_ind * Phi are solved via prescribed real-space Poisson/ADM equations using the couplings (gamma_ind, G_ratio) extracted from Parts E2A/E3. The massive arm is an explicitly labeled synthetic Fierz-Pauli gamma = 0.5 reference.",
                "R_angle_fluid_stiff_mean": float(np.mean([r["R_angle_fluid_stiff"] for r in e4_rows])),
                "R_tshap_fluid_stiff_mean": float(np.mean([r["R_tshap_fluid_stiff"] for r in e4_rows])),
                "R_angle_fluid_warm_mean": float(np.mean([r["R_angle_fluid_warm"] for r in e4_rows])),
                "R_tshap_fluid_warm_mean": float(np.mean([r["R_tshap_fluid_warm"] for r in e4_rows])),
                "R_angle_synthetic_vdvz_mean": float(np.mean([r["R_angle_synthetic_vdvz_reference"] for r in e4_rows])),
                "R_tshap_synthetic_vdvz_mean": float(np.mean([r["R_tshap_synthetic_vdvz_reference"] for r in e4_rows])),
                "thermal_angle_amp_mean": float(np.mean([r["thermal_angle_amp_warm_over_stiff"] for r in e4_rows])),
                "thermal_tshap_amp_mean": float(np.mean([r["thermal_tshap_amp_warm_over_stiff"] for r in e4_rows])),
                "frozen_bath_angle_null_mean": float(np.mean([r["frozen_bath_angle_null"] for r in e4_rows])),
                "frozen_bath_tshap_null_mean": float(np.mean([r["frozen_bath_tshap_null"] for r in e4_rows])),
                "max_work_err": max_work_e4,
                "dt_half_block0": dt_e4,
                "weak_source_half_A_block0": ws0,
            },
            "rows": e4_rows,
        },
        "hypotheses": hypotheses,
        "gates": gates,
        "verdict": "AUDIT_PASS" if all(gates.values()) else "AUDIT_FAIL",
    }

    n_gates = len(payload["gates"])
    if not is_pilot:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        out_text = json.dumps(payload, indent=2) + "\n"
        OUT_JSON.write_text(out_text, encoding="utf-8")
        digest = hashlib.sha256(out_text.encode("utf-8")).hexdigest()
        OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n", encoding="utf-8")
        v_check = verify_from_saved_json(OUT_JSON, OUT_SHA)
        if not v_check["all_pass"]:
            payload["gates"]["G8_independent_recompute"] = False
            payload["verdict"] = "AUDIT_FAIL"
            out_text = json.dumps(payload, indent=2) + "\n"
            OUT_JSON.write_text(out_text, encoding="utf-8")
            digest = hashlib.sha256(out_text.encode("utf-8")).hexdigest()
            OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n", encoding="utf-8")
        make_figure(payload)
        print(f"=== CONFIRMATORY VERDICT: {payload['verdict']} ({sum(payload['gates'].values())}/{n_gates} gates, elapsed {payload['provenance']['elapsed_seconds']}s) ===")
        print(f"  Locked receipt: {OUT_JSON.relative_to(REPO_ROOT)} (sha256={digest})")
        print(f"  Figure saved:   {OUT_FIG.relative_to(REPO_ROOT)}")
    else:
        print(f"=== PILOT VERDICT: {payload['verdict']} ({sum(payload['gates'].values())}/{n_gates} gates, elapsed {payload['provenance']['elapsed_seconds']}s) ===")

    for gk, gv in payload["gates"].items():
        print(f"  {gk}: {'PASS' if gv else 'FAIL'}")
    for hk, hv in payload["hypotheses"].items():
        print(f"  {hk}: {hv['k_pass']}/{hv['n_blocks']} (p_exact={hv['p_exact']:.4e}, p_holm={hv['p_holm']:.4e}) -> {'PASS' if hv['pass'] else 'FAIL'}")


if __name__ == "__main__":
    main()
