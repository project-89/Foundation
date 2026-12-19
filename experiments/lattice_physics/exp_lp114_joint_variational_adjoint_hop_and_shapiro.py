#!/usr/bin/env python3
"""
EXP-LP-114 R2 (Rung 2.17 / Pinned Living-Gravity Target 3C-1b) — Joint Variational Implicit-Field
Adjoint Equilibrium (Rigid-Wall Box-Tension No-Go vs. Free-Breathing P_ext = 0 Binding),
Matched-Connectivity Anisotropic Radial HOP Diagnosis & Prescribed Isotropic-Covariance Cure,
2x2x2 Separated Shapiro Decomposition (Boundary x Wave Dynamics x Centroid Readout),
and Living Thermal Bath Verification.

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw.lean (Module 114 R2)

Core Paradigm:
  "No AI, No Neural Networks — All Physics, Math, and Geometry — ALWAYS ON A LIVING LATTICE (dK/dt ≠ 0)."

What Target 3C-1b (R2 Remediation Following Independent Astra xhigh R1 Audit) Closes:
  1. True Joint Variational Equilibrium (Closes Astra R2 P1 on EXP-LP-113 R2):
     Replaces EXP-LP-113's alternating fixed-K vertex relaxation with ONE unified joint variational
     energy functional
       E_tot(X, s_box) = F_field(X, u*(X)) + alpha_mech * [E_coh^stab(X, u*(X)) + E_qual(X)],
     using Module 114's zero-tadpole nonnegative cohesive potential e_coh^stab(u, V) >= 0 and exact
     compiled-C99 discrete adjoint implicit-field force + 3D P1-FEM Maxwell stress tensor for the
     4th-order Module 109 diffusive-flux operator M(X) = R_0 (delta_gap L_ii + p_1 L_ii^2) plus
     exact mass-conserved ds/dX gradients. Proves head-to-head on all 16 blocks:
       - Rigid-Wall (s_box = 1, conserving total hull volume) induces a strictly repulsive cell
         cross-term C_rigid > |F|, flipping complete joint binding POSITIVE (E_bind_rigid(A+B) > 0);
       - Free-Breathing (P_ext = 0) boundary scaling eliminates C_rigid by >100x and restores true
         strictly negative joint-equilibrium binding (E_bind_breath(A+B) < 0 < E_bind_breath(A-B))
         with verified stationarity and positive directional curvature along observed deformations
         (independent central-FD |dE/dlambda| < 1e-4, d^2E/dlambda^2 > 0; directional stability
         along deformation, not full-Hessian certification).
  2. Matched-Connectivity Anisotropic Radial HOP Diagnosis & Prescribed Isotropic-Covariance Cure:
     Separately reports interior edge flips (~0.00%, proving bulk sites stay inside an unflipped
     elastic cage) vs. outer-wall boundary-to-boundary diagonal flips (~1.09%), measures shell
     [2.0, 4.5] geometric edge covariance shifts (dS_rr ~ 0, dS_tt ~ 3*Psi), and compares raw
     radially-strained HOP on the EXACT MATCHED vacuum connectivity (eliminating outer-wall flip
     confounding; ~1.13x bend / ~2.43x delay) against a prescribed isotropic-fluid edge-covariance
     intervention on the paired vacuum graph (K_e^iso = K_e (V_on/V_vac)^{2/3}, ~2.11x bend / ~2.28x delay).
  3. Complete 2x2x2 Separated Shapiro Decomposition (Boundary x Wave Dynamics x Centroid Readout):
     Evaluates BOTH site-count and volume-weighted centroids on each identical wavepacket trajectory
     across Rigid vs. Breathing boundaries and Site-Inertia (I_i = V_0) vs. Eulerian (I_i = V_i)
     wave operators across all 16 blocks (with odd-symmetrized numerators and denominators),
     cleanly separating:
       (i)   Boundary effect: Free-Breathing removes relative exterior rarefaction
             (psi_ext_fixed - psi_ext_breath > 0), lifting odd Shapiro delay at matched dynamics/readout;
       (ii)  Wave-Dynamics effect: Eulerian inertia/stiffness (I_i = V_i, w_t ~ V^{+2/3}) removes
             the site-inertia impedance mismatch, strongly lifting odd Shapiro delay at every matched
             boundary and readout;
       (iii) Centroid-Readout effect: Volume-weighted readout eliminates the +0.0051 initial spatial
             centroid bias (>10x collapse) while lowering apparent delay on identical trajectories,
             bringing Eulerian Breathing from ~2.23x (site-biased) down to ~1.86x (unbiased,
             matching ~1.94x odd bending).
  4. Intrinsic Fixed-Mass Living Thermal Bath Amplification on the Joint-Equilibrium Breathing Graph:
     Verifies Warm vs. Stiff living 3D XY CliffordCLR scalar bath amplification vs. exact 1.000x
     executed Frozen-Bath null with strictly fixed physical source mass on the converged breathing
     Eulerian graph (noting the bath evolves on a separate periodic 3D XY lattice).

Honest Scope Boundary (Preserved Explicitly):
  - Closes Target 3C-1b conditioned on the 3D cohesive fluid EoS gap Delta Gamma = 2/3.
  - Does NOT derive Delta Gamma = 2/3 from a non-perturbative 4D CDT path integral (Target 3C-2:
    N_4 = 256k-512k C_b criticality & N_4 ~ 10^7 1/r^4 QRC separation; logged via EXP-LP-078)
    and does NOT dynamically derive Lambda_obs (Target 3C-3).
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
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Tuple

import mpmath as mp
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import cg
from scipy.spatial import Delaunay
from scipy.special import i0 as bessel_i0, i1 as bessel_i1

# ==============================================================================================
# REPOSITORY PATHS & PREREGISTERED CONSTANTS (LOCKED BEFORE CONFIRMATORY RUN)
# ==============================================================================================

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp114_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp114_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig136_exp_lp114_joint_variational_adjoint_hop_and_shapiro.png"
EXP078_JSON = RESULTS_DIR / "exp_lp078_results.json"

PHILOX_NAMESPACE_CONF = 0x219B  # Virgin R2 confirmatory namespace (R1 archived at 0x219A; dev at 0x2199)
PHILOX_NAMESPACE_DEV = 0x2199   # Disjoint smoke/dev namespace (never collides with 0x219A or 0x219B)
ALPHA_HOLM = 0.05

# Main unstructured 3D Delaunay fluid geometry (exact 12,672-oscillator match to EXP-LP-113)
MESH_LX, MESH_LY, MESH_LZ = 20.0, 16.0, 14.0
MESH_MX, MESH_MY, MESH_MZ = 22, 18, 16
LLOYD_INIT_ITERS = 3
JITTER_FRAC = 0.14

# Module 109 diffusive-flux CliffordCLR on unstructured 3D graph (fixed physical source mass)
SRC_PHYS_AMP = 0.0054
SRC_SIGMA = 1.40
PV_P1_PHYS = 0.026

# Joint variational functional parameters (zero-tadpole stabilized cohesive + scale-invariant quality)
ALPHA_MECH = 0.25       # Exact 1/4 dyadic weight: cleanly separates Rigid-Wall (>0) vs Breathing (<0)
LAM_QUAL = 0.002        # Degree-0 scale-invariant tet quality regularizer (ZERO volume bias)
OPT_VAC_MAXITER = 150
OPT_ON_MAXITER = 130
OPT_N_RETRI = 2

# Live 3D Gaussian probe wavepacket (zero-ADM intrinsic wave propagation)
WP_X0 = -5.4
WP_B_IMP = 2.2
WP_SIG_X = 1.25
WP_SIG_YZ = 1.35
WP_K0 = 1.35
WP_DT = 0.030
WP_NSTEPS = 520
WP_GATE_X = 4.0
WP_SLOPE_XMIN = 2.5
WP_SLOPE_XMAX = 5.5

# Live 3D XY CliffordCLR thermal bath (Warm vs Stiff + Executed Frozen-Bath null)
BATH_L = 10
BATH_BETA_WARM = 0.760
BATH_BETA_STIFF = 1.600
BATH_K_INIT = 2.0
BATH_DT_K = 0.08
BATH_R_E = 6.0
BATH_WARM_EP = 440
BATH_MEAS_EP = 200
BATH_SWEEPS_PER_EP = 4

# Two-body joint variational binding separation (exact match to EXP-LP-113)
TWOBODY_SEP = 4.0
TWOBODY_PHYS_AMP = 0.0042

# ==============================================================================================
# COMPILED C99 ENGINE: LIVE 3D XY CLIFFORDCLR BATH + EXACT JOINT ADJOINT & MAXWELL STRESS
# ==============================================================================================

C_KERNEL_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static inline void philox4x32_10(uint32_t c0, uint32_t c1, uint32_t c2, uint32_t c3,
                                 uint32_t k0, uint32_t k1, uint32_t out[4]) {
    const uint32_t M0 = 0xD2511F53u, M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; ++r) {
        uint64_t p0 = (uint64_t)M0 * (uint64_t)c0;
        uint64_t p1 = (uint64_t)M1 * (uint64_t)c2;
        uint32_t hi0 = (uint32_t)(p0 >> 32), lo0 = (uint32_t)p0;
        uint32_t hi1 = (uint32_t)(p1 >> 32), lo1 = (uint32_t)p1;
        uint32_t nc0 = hi1 ^ c1 ^ k0;
        uint32_t nc1 = lo1;
        uint32_t nc2 = hi0 ^ c3 ^ k1;
        uint32_t nc3 = lo0;
        c0 = nc0; c1 = nc1; c2 = nc2; c3 = nc3;
        k0 += W0; k1 += W1;
    }
    out[0] = c0; out[1] = c1; out[2] = c2; out[3] = c3;
}

static inline double u01_from_u32(uint32_t x) {
    return ((double)x + 0.5) / 4294967296.0;
}

static inline double bessel_R0(double K) {
    if (K <= 1e-12) return 0.5 * K;
    if (K > 50.0) {
        double ik = 1.0 / K;
        return 1.0 - 0.5 * ik - 0.125 * ik * ik - 0.125 * ik * ik * ik;
    }
    double a = 1.0, b = 1.0, i0 = 1.0, i1 = 0.5 * K;
    double x2 = 0.25 * K * K;
    for (int n = 1; n <= 40; ++n) {
        a *= x2 / ((double)n * (double)n);
        i0 += a;
        b *= x2 / ((double)n * (double)(n + 1));
        i1 += 0.5 * K * b;
        if (a < 1e-16 * i0) break;
    }
    return i1 / i0;
}

void run_3d_xy_clr_bath(
    int L, double beta, int living, double K_init, double dt_K, double r_e,
    int n_warm, int n_meas, int sweeps_per_ep, uint32_t k0, uint32_t k1,
    double *out_stats
) {
    int N = L * L * L;
    double *th = (double*)calloc((size_t)N, sizeof(double));
    uint64_t ctr = 1;
    uint32_t rnd[4];
    for (int i = 0; i < N; i += 4) {
        philox4x32_10((uint32_t)(ctr & 0xFFFFFFFFu), (uint32_t)(ctr >> 32), 0u, 0u, k0, k1, rnd);
        ctr++;
        for (int j = 0; j < 4 && (i + j) < N; ++j)
            th[i + j] = (u01_from_u32(rnd[j]) - 0.5) * 0.4;
    }
    double K = K_init;
    double mean_K = 0.0, mean_h1 = 0.0, mean_h2 = 0.0, sum_c = 0.0, sum_dK = 0.0;
    int half = n_meas / 2;
    const double TWO_PI = 6.28318530717958647692;
    for (int ep = 0; ep < n_warm + n_meas; ++ep) {
        for (int sw = 0; sw < sweeps_per_ep; ++sw) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1) % L, xm = (x + L - 1) % L;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1) % L, ym = (y + L - 1) % L;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1) % L, zm = (z + L - 1) % L;
                        int idx = (x * L + y) * L + z;
                        int nbs[6] = {
                            (xp * L + y) * L + z, (xm * L + y) * L + z,
                            (x * L + yp) * L + z, (x * L + ym) * L + z,
                            (x * L + y) * L + zp, (x * L + y) * L + zm
                        };
                        double hc = 0.0, hs = 0.0;
                        for (int m = 0; m < 6; ++m) {
                            hc += cos(th[nbs[m]]);
                            hs += sin(th[nbs[m]]);
                        }
                        philox4x32_10((uint32_t)(ctr & 0xFFFFFFFFu), (uint32_t)(ctr >> 32), 1u, 0u, k0, k1, rnd);
                        ctr++;
                        double prop = th[idx] + (u01_from_u32(rnd[0]) - 0.5) * 2.2;
                        double dE = -beta * K * ((cos(prop) - cos(th[idx])) * hc + (sin(prop) - sin(th[idx])) * hs);
                        if (dE <= 0.0 || u01_from_u32(rnd[1]) < exp(-dE)) {
                            th[idx] = fmod(prop + TWO_PI * 10.0, TWO_PI);
                        }
                    }
                }
            }
        }
        double c_acc = 0.0;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1) % L;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1) % L;
                for (int z = 0; z < L; ++z) {
                    int zp = (z + 1) % L;
                    int i0 = (x * L + y) * L + z;
                    c_acc += cos(th[i0] - th[(xp * L + y) * L + z]);
                    c_acc += cos(th[i0] - th[(x * L + yp) * L + z]);
                    c_acc += cos(th[i0] - th[(x * L + y) * L + zp]);
                }
            }
        }
        double c_mean = c_acc / (3.0 * (double)N);
        double dK = 0.0;
        if (living) {
            double c_pos = c_mean > 0.0 ? c_mean : 0.0;
            dK = dt_K * (c_pos * bessel_R0(K) - 2.0 * K / r_e);
            K += dK;
            if (K < 1e-6) K = 1e-6;
        }
        if (ep >= n_warm) {
            int k_m = ep - n_warm;
            mean_K += (K - mean_K) / (double)(k_m + 1);
            if (k_m < half) mean_h1 += (K - mean_h1) / (double)(k_m + 1);
            else mean_h2 += (K - mean_h2) / (double)(k_m - half + 1);
            sum_c += c_mean;
            sum_dK += fabs(dK);
        }
    }
    free(th);
    out_stats[0] = mean_K;
    out_stats[1] = mean_h1;
    out_stats[2] = mean_h2;
    out_stats[3] = sum_c / (double)n_meas;
    out_stats[4] = sum_dK / (double)n_meas;
}

static void csr_matvec(int n, const int *indptr, const int *indices, const double *data,
                       const double *x, double *y) {
    for (int i = 0; i < n; ++i) {
        double acc = 0.0;
        int start = indptr[i], end = indptr[i + 1];
        for (int k = start; k < end; ++k) acc += data[k] * x[indices[k]];
        y[i] = acc;
    }
}

static int jacobi_cg(int n, const int *indptr, const int *indices, const double *data,
                     const int *diag_pos, const double *b, double *x,
                     double rtol, int maxiter, double *work) {
    double *r = work;
    double *z = work + n;
    double *p = work + 2 * n;
    double *Ap = work + 3 * n;
    double *invD = work + 4 * n;

    double bnorm2 = 0.0;
    for (int i = 0; i < n; ++i) {
        bnorm2 += b[i] * b[i];
        double d = data[diag_pos[i]];
        invD[i] = (d > 1e-12) ? (1.0 / d) : 1.0;
    }
    if (bnorm2 <= 1e-36) {
        memset(x, 0, (size_t)n * sizeof(double));
        return 0;
    }
    double tol2 = rtol * rtol * bnorm2;
    csr_matvec(n, indptr, indices, data, x, Ap);
    double r2 = 0.0, rz = 0.0;
    for (int i = 0; i < n; ++i) {
        r[i] = b[i] - Ap[i];
        r2 += r[i] * r[i];
        z[i] = invD[i] * r[i];
        p[i] = z[i];
        rz += r[i] * z[i];
    }
    if (r2 <= tol2) return 0;
    for (int it = 0; it < maxiter; ++it) {
        csr_matvec(n, indptr, indices, data, p, Ap);
        double pAp = 0.0;
        for (int i = 0; i < n; ++i) pAp += p[i] * Ap[i];
        if (pAp <= 1e-36) return -2;
        double alpha = rz / pAp;
        r2 = 0.0;
        double rz_new = 0.0;
        for (int i = 0; i < n; ++i) {
            x[i] += alpha * p[i];
            r[i] -= alpha * Ap[i];
            r2 += r[i] * r[i];
            z[i] = invD[i] * r[i];
            rz_new += r[i] * z[i];
        }
        if (r2 <= tol2) return 0;
        double beta = rz_new / rz;
        for (int i = 0; i < n; ++i) p[i] = z[i] + beta * p[i];
        rz = rz_new;
    }
    return -1;
}

int eval_joint_fg_c(
    int N, int n_int, int n_bdy, int n_tet, int nnz,
    const double *pts_ref, const int *sim, const int *int_idx, const int *bdy_idx,
    const int *indptr, const int *indices, const int *diag_pos, const int *tet_csr_idx,
    double V0_site, double r0, double dgap, double p1_phys,
    double alpha_mech, double lam_q, int breathing,
    int n_clumps, const double *clump_xyz, const double *clump_amp, double src_sigma,
    const double *x_vec,
    double *w_io, double *u_io, double *z_io, double *lam_io,
    double *u_full_out, double *V_site_out, double *g_out, double *energy_out
) {
    double *pts_c = (double*)malloc((size_t)(3 * N) * sizeof(double));
    double *grad_x = (double*)calloc((size_t)(3 * N), sizeof(double));
    double *vol = (double*)malloc((size_t)n_tet * sizeof(double));
    double *grads = (double*)malloc((size_t)(12 * n_tet) * sizeof(double));
    if (!pts_c || !grad_x || !vol || !grads) {
        free(pts_c); free(grad_x); free(vol); free(grads);
        return -9;
    }

    memcpy(pts_c, pts_ref, (size_t)(3 * N) * sizeof(double));
    double sqrt_nb = sqrt((double)n_bdy);
    double s_box = 1.0;
    for (int i = 0; i < n_int; ++i) {
        int vi = int_idx[i];
        pts_c[3*vi + 0] = x_vec[3*i + 0];
        pts_c[3*vi + 1] = x_vec[3*i + 1];
        pts_c[3*vi + 2] = x_vec[3*i + 2];
    }
    if (breathing) {
        s_box = exp(x_vec[3 * n_int] / sqrt_nb);
        for (int i = 0; i < n_bdy; ++i) {
            int vb = bdy_idx[i];
            pts_c[3*vb + 0] = s_box * pts_ref[3*vb + 0];
            pts_c[3*vb + 1] = s_box * pts_ref[3*vb + 1];
            pts_c[3*vb + 2] = s_box * pts_ref[3*vb + 2];
        }
    }

    int has_src = 0;
    for (int c = 0; c < n_clumps; ++c) {
        if (fabs(clump_amp[c]) >= 1e-15) has_src = 1;
    }

    memset(V_site_out, 0, (size_t)N * sizeof(double));
    double *L_data = has_src ? (double*)calloc((size_t)nnz, sizeof(double)) : NULL;
    double inv_V0 = 1.0 / V0_site;

    for (int t = 0; t < n_tet; ++t) {
        int v0 = sim[4*t + 0], v1 = sim[4*t + 1], v2 = sim[4*t + 2], v3 = sim[4*t + 3];
        double x0 = pts_c[3*v0], y0 = pts_c[3*v0+1], z0 = pts_c[3*v0+2];
        double d1x = pts_c[3*v1]-x0, d1y = pts_c[3*v1+1]-y0, d1z = pts_c[3*v1+2]-z0;
        double d2x = pts_c[3*v2]-x0, d2y = pts_c[3*v2+1]-y0, d2z = pts_c[3*v2+2]-z0;
        double d3x = pts_c[3*v3]-x0, d3y = pts_c[3*v3+1]-y0, d3z = pts_c[3*v3+2]-z0;
        double c23x = d2y*d3z - d2z*d3y, c23y = d2z*d3x - d2x*d3z, c23z = d2x*d3y - d2y*d3x;
        double det = d1x*c23x + d1y*c23y + d1z*c23z;
        double vt = det / 6.0;
        if (vt <= 1e-6) {
            free(pts_c); free(grad_x); free(vol); free(grads); free(L_data);
            return 1;
        }
        vol[t] = vt;
        double qv = 0.25 * vt;
        V_site_out[v0] += qv; V_site_out[v1] += qv; V_site_out[v2] += qv; V_site_out[v3] += qv;
        double c31x = d3y*d1z - d3z*d1y, c31y = d3z*d1x - d3x*d1z, c31z = d3x*d1y - d3y*d1x;
        double c12x = d1y*d2z - d1z*d2y, c12y = d1z*d2x - d1x*d2z, c12z = d1x*d2y - d1y*d2x;
        double idet = 1.0 / det;
        double g1x = c23x*idet, g1y = c23y*idet, g1z = c23z*idet;
        double g2x = c31x*idet, g2y = c31y*idet, g2z = c31z*idet;
        double g3x = c12x*idet, g3y = c12y*idet, g3z = c12z*idet;
        double g0x = -(g1x+g2x+g3x), g0y = -(g1y+g2y+g3y), g0z = -(g1z+g2z+g3z);
        double *gt = grads + 12*t;
        gt[0]=g0x; gt[1]=g0y; gt[2]=g0z;
        gt[3]=g1x; gt[4]=g1y; gt[5]=g1z;
        gt[6]=g2x; gt[7]=g2y; gt[8]=g2z;
        gt[9]=g3x; gt[10]=g3y; gt[11]=g3z;
        if (has_src) {
            double v_ov = vt * inv_V0;
            const int *tci = tet_csr_idx + 16*t;
            for (int a = 0; a < 4; ++a) {
                double ax = gt[3*a], ay = gt[3*a+1], az = gt[3*a+2];
                for (int b = 0; b < 4; ++b) {
                    int idx = tci[4*a + b];
                    if (idx >= 0) {
                        L_data[idx] += v_ov * (ax*gt[3*b] + ay*gt[3*b+1] + az*gt[3*b+2]);
                    }
                }
            }
        }
    }

    double F_field = 0.0;
    double *M_data = NULL, *cg_work = NULL, *s_i = NULL;
    memset(u_full_out, 0, (size_t)N * sizeof(double));
    if (has_src) {
        s_i = (double*)calloc((size_t)n_int, sizeof(double));
        double inv2s2 = 0.5 / (src_sigma * src_sigma);
        double norm_vol = pow(6.28318530717958647692 * src_sigma * src_sigma, 1.5);
        double *raw_buf = (double*)malloc((size_t)n_int * sizeof(double));
        for (int c = 0; c < n_clumps; ++c) {
            if (fabs(clump_amp[c]) < 1e-15) continue;
            double cx = clump_xyz[3*c], cy = clump_xyz[3*c+1], cz = clump_xyz[3*c+2];
            double s_sum = 0.0;
            for (int i = 0; i < n_int; ++i) {
                int vi = int_idx[i];
                double dx = pts_c[3*vi]-cx, dy = pts_c[3*vi+1]-cy, dz = pts_c[3*vi+2]-cz;
                double rv = exp(-(dx*dx + dy*dy + dz*dz) * inv2s2);
                raw_buf[i] = rv;
                s_sum += rv;
            }
            double scale = (clump_amp[c] * norm_vol * inv_V0) / (s_sum > 1e-12 ? s_sum : 1e-12);
            for (int i = 0; i < n_int; ++i) s_i[i] += raw_buf[i] * scale;
        }
        free(raw_buf);

        M_data = (double*)malloc((size_t)nnz * sizeof(double));
        double rp1 = r0 * p1_phys, rdgap = r0 * dgap;
        for (int k = 0; k < nnz; ++k) M_data[k] = rp1 * L_data[k];
        for (int i = 0; i < n_int; ++i) M_data[diag_pos[i]] += rdgap;
        cg_work = (double*)malloc((size_t)(5 * n_int) * sizeof(double));

        int st1 = jacobi_cg(n_int, indptr, indices, M_data, diag_pos, s_i, w_io, 1e-12, 4000, cg_work);
        double *neg_w = (double*)malloc((size_t)n_int * sizeof(double));
        for (int i = 0; i < n_int; ++i) neg_w[i] = -w_io[i];
        int st2 = jacobi_cg(n_int, indptr, indices, L_data, diag_pos, neg_w, u_io, 1e-12, 5000, cg_work);
        free(neg_w);
        if (st1 != 0 || st2 != 0) {
            free(pts_c); free(grad_x); free(vol); free(grads); free(L_data);
            free(M_data); free(cg_work); free(s_i);
            return -2;
        }
        for (int i = 0; i < n_int; ++i) {
            F_field += 0.5 * s_i[i] * u_io[i];
            u_full_out[int_idx[i]] = u_io[i];
        }
    }

    double E_coh = 0.0;
    double *dEcoh_dV = (double*)calloc((size_t)N, sizeof(double));
    double *g_u_i = has_src ? (double*)malloc((size_t)n_int * sizeof(double)) : NULL;
    for (int i = 0; i < n_int; ++i) {
        int vi = int_idx[i];
        double rv = V0_site / V_site_out[vi];
        double rv23 = pow(rv, 2.0 / 3.0);
        double rv53 = rv * rv23;
        double rv2 = rv * rv;
        double rv83 = rv2 * rv23;
        double ui = u_full_out[vi];
        double eu = exp(ui);
        double em32 = exp(-1.5 * ui);
        E_coh += V0_site * (0.6 * eu * rv53 - rv + 0.4 * em32);
        dEcoh_dV[vi] = rv2 - eu * rv83;
        if (has_src) g_u_i[i] = alpha_mech * V0_site * 0.6 * (eu * rv53 - em32);
    }

    double E_qual = 0.0;
    double c_reg = 6.0 * sqrt(2.0);
    for (int t = 0; t < n_tet; ++t) {
        int v0 = sim[4*t], v1 = sim[4*t+1], v2 = sim[4*t+2], v3 = sim[4*t+3];
        double vt = vol[t];
        const double *gt = grads + 12*t;
        double tet_dE = 0.25 * alpha_mech * (dEcoh_dV[v0] + dEcoh_dV[v1] + dEcoh_dV[v2] + dEcoh_dV[v3]);
        double tdv = tet_dE * vt;
        for (int k = 0; k < 4; ++k) {
            int vk = sim[4*t + k];
            grad_x[3*vk + 0] += tdv * gt[3*k + 0];
            grad_x[3*vk + 1] += tdv * gt[3*k + 1];
            grad_x[3*vk + 2] += tdv * gt[3*k + 2];
        }
        if (lam_q > 0.0) {
            double p0x=pts_c[3*v0], p0y=pts_c[3*v0+1], p0z=pts_c[3*v0+2];
            double p1x=pts_c[3*v1], p1y=pts_c[3*v1+1], p1z=pts_c[3*v1+2];
            double p2x=pts_c[3*v2], p2y=pts_c[3*v2+1], p2z=pts_c[3*v2+2];
            double p3x=pts_c[3*v3], p3y=pts_c[3*v3+1], p3z=pts_c[3*v3+2];
            double S2 = (
                (p1x-p0x)*(p1x-p0x)+(p1y-p0y)*(p1y-p0y)+(p1z-p0z)*(p1z-p0z)+
                (p2x-p0x)*(p2x-p0x)+(p2y-p0y)*(p2y-p0y)+(p2z-p0z)*(p2z-p0z)+
                (p3x-p0x)*(p3x-p0x)+(p3y-p0y)*(p3y-p0y)+(p3z-p0z)*(p3z-p0z)+
                (p2x-p1x)*(p2x-p1x)+(p2y-p1y)*(p2y-p1y)+(p2z-p1z)*(p2z-p1z)+
                (p3x-p1x)*(p3x-p1x)+(p3y-p1y)*(p3y-p1y)+(p3z-p1z)*(p3z-p1z)+
                (p3x-p2x)*(p3x-p2x)+(p3y-p2y)*(p3y-p2y)+(p3z-p2z)*(p3z-p2z)
            ) / 6.0;
            double R = (S2 * sqrt(S2)) / (c_reg * vt);
            double Rm1 = R - 1.0;
            E_qual += lam_q * V0_site * Rm1 * Rm1;
            double dQ_dR = 2.0 * alpha_mech * lam_q * V0_site * Rm1;
            double c_V = dQ_dR * (-R);
            double c_S = dQ_dR * (0.5 * R / S2);
            double sx = p0x+p1x+p2x+p3x, sy = p0y+p1y+p2y+p3y, sz = p0z+p1z+p2z+p3z;
            for (int k = 0; k < 4; ++k) {
                int vk = sim[4*t + k];
                grad_x[3*vk + 0] += c_V * gt[3*k + 0] + c_S * (4.0*pts_c[3*vk + 0] - sx);
                grad_x[3*vk + 1] += c_V * gt[3*k + 1] + c_S * (4.0*pts_c[3*vk + 1] - sy);
                grad_x[3*vk + 2] += c_V * gt[3*k + 2] + c_S * (4.0*pts_c[3*vk + 2] - sz);
            }
        }
    }
    free(dEcoh_dV);

    if (has_src) {
        int st3 = jacobi_cg(n_int, indptr, indices, M_data, diag_pos, g_u_i, z_io, 1e-12, 4000, cg_work);
        double *neg_z = (double*)malloc((size_t)n_int * sizeof(double));
        for (int i = 0; i < n_int; ++i) neg_z[i] = -z_io[i];
        int st4 = jacobi_cg(n_int, indptr, indices, L_data, diag_pos, neg_z, lam_io, 1e-12, 5000, cg_work);
        free(neg_z); free(g_u_i); free(M_data); free(cg_work);
        if (st3 != 0 || st4 != 0) {
            free(pts_c); free(grad_x); free(vol); free(grads); free(L_data); free(s_i);
            return -3;
        }
        double *p_i = (double*)malloc((size_t)n_int * sizeof(double));
        double *Lq = (double*)malloc((size_t)n_int * sizeof(double));
        double *Lp = (double*)malloc((size_t)n_int * sizeof(double));
        for (int i = 0; i < n_int; ++i) p_i[i] = 0.5 * u_io[i] + lam_io[i];
        csr_matvec(n_int, indptr, indices, L_data, u_io, Lq);
        csr_matvec(n_int, indptr, indices, L_data, p_i, Lp);
        free(L_data);

        double *p_full = (double*)calloc((size_t)N, sizeof(double));
        double *a_full = (double*)calloc((size_t)N, sizeof(double));
        double *b_full = (double*)calloc((size_t)N, sizeof(double));
        for (int i = 0; i < n_int; ++i) {
            int vi = int_idx[i];
            p_full[vi] = p_i[i];
            a_full[vi] = r0 * (dgap * u_io[i] + p1_phys * Lq[i]);
            b_full[vi] = r0 * p1_phys * Lp[i];
        }
        free(p_i); free(Lq); free(Lp);

        for (int t = 0; t < n_tet; ++t) {
            int v0 = sim[4*t], v1 = sim[4*t+1], v2 = sim[4*t+2], v3 = sim[4*t+3];
            const double *gt = grads + 12*t;
            double sv = vol[t] * inv_V0;
            double pv[4] = {p_full[v0], p_full[v1], p_full[v2], p_full[v3]};
            double av[4] = {a_full[v0], a_full[v1], a_full[v2], a_full[v3]};
            double bv[4] = {b_full[v0], b_full[v1], b_full[v2], b_full[v3]};
            double uv[4] = {u_full_out[v0], u_full_out[v1], u_full_out[v2], u_full_out[v3]};
            double gpx=0, gpy=0, gpz=0, gax=0, gay=0, gaz=0;
            double gbx=0, gby=0, gbz=0, gux=0, guy=0, guz=0;
            for (int k = 0; k < 4; ++k) {
                double gx = gt[3*k], gy = gt[3*k+1], gz = gt[3*k+2];
                gpx += pv[k]*gx; gpy += pv[k]*gy; gpz += pv[k]*gz;
                gax += av[k]*gx; gay += av[k]*gy; gaz += av[k]*gz;
                gbx += bv[k]*gx; gby += bv[k]*gy; gbz += bv[k]*gz;
                gux += uv[k]*gx; guy += uv[k]*gy; guz += uv[k]*gz;
            }
            double pa = gpx*gax + gpy*gay + gpz*gaz;
            double bu = gbx*gux + gby*guy + gbz*guz;
            for (int k = 0; k < 4; ++k) {
                int vk = sim[4*t + k];
                double gx = gt[3*k], gy = gt[3*k+1], gz = gt[3*k+2];
                double a_g = gax*gx + gay*gy + gaz*gz;
                double p_g = gpx*gx + gpy*gy + gpz*gz;
                double u_g = gux*gx + guy*gy + guz*gz;
                double b_g = gbx*gx + gby*gy + gbz*gz;
                grad_x[3*vk + 0] += sv * ((pa*gx - a_g*gpx - p_g*gax) + (bu*gx - u_g*gbx - b_g*gux));
                grad_x[3*vk + 1] += sv * ((pa*gy - a_g*gpy - p_g*gay) + (bu*gy - u_g*gby - b_g*guy));
                grad_x[3*vk + 2] += sv * ((pa*gz - a_g*gpz - p_g*gaz) + (bu*gz - u_g*gbz - b_g*guz));
            }
        }
        free(p_full); free(a_full); free(b_full); free(s_i);

        double inv2s2 = 0.5 / (src_sigma * src_sigma);
        double invs2 = 1.0 / (src_sigma * src_sigma);
        double norm_vol = pow(6.28318530717958647692 * src_sigma * src_sigma, 1.5);
        double *raw_buf = (double*)malloc((size_t)n_int * sizeof(double));
        for (int c = 0; c < n_clumps; ++c) {
            if (fabs(clump_amp[c]) < 1e-15) continue;
            double cx = clump_xyz[3*c], cy = clump_xyz[3*c+1], cz = clump_xyz[3*c+2];
            double s_sum = 0.0;
            for (int i = 0; i < n_int; ++i) {
                int vi = int_idx[i];
                double dx = pts_c[3*vi]-cx, dy = pts_c[3*vi+1]-cy, dz = pts_c[3*vi+2]-cz;
                double rv = exp(-(dx*dx + dy*dy + dz*dz) * inv2s2);
                raw_buf[i] = rv;
                s_sum += rv;
            }
            double M0 = clump_amp[c] * norm_vol * inv_V0;
            double scale = M0 / (s_sum > 1e-12 ? s_sum : 1e-12);
            double w_dot_sc = 0.0;
            for (int i = 0; i < n_int; ++i) {
                double wi = u_io[i] + lam_io[i];
                w_dot_sc += wi * (raw_buf[i] * scale);
            }
            double w_avg = w_dot_sc / M0;
            for (int i = 0; i < n_int; ++i) {
                int vi = int_idx[i];
                double wi = u_io[i] + lam_io[i];
                double fac = (raw_buf[i] * scale) * (wi - w_avg) * invs2;
                grad_x[3*vi + 0] -= fac * (pts_c[3*vi + 0] - cx);
                grad_x[3*vi + 1] -= fac * (pts_c[3*vi + 1] - cy);
                grad_x[3*vi + 2] -= fac * (pts_c[3*vi + 2] - cz);
            }
        }
        free(raw_buf);
    }

    for (int i = 0; i < n_int; ++i) {
        int vi = int_idx[i];
        g_out[3*i + 0] = grad_x[3*vi + 0];
        g_out[3*i + 1] = grad_x[3*vi + 1];
        g_out[3*i + 2] = grad_x[3*vi + 2];
    }
    if (breathing) {
        double g_logs = 0.0;
        for (int i = 0; i < n_bdy; ++i) {
            int vb = bdy_idx[i];
            g_logs += grad_x[3*vb]*pts_c[3*vb] + grad_x[3*vb+1]*pts_c[3*vb+1] + grad_x[3*vb+2]*pts_c[3*vb+2];
        }
        g_out[3 * n_int] = g_logs / sqrt_nb;
    }

    energy_out[0] = F_field + alpha_mech * (E_coh + E_qual);
    energy_out[1] = F_field;
    energy_out[2] = alpha_mech * E_coh;
    energy_out[3] = alpha_mech * E_qual;
    energy_out[4] = s_box;

    free(pts_c); free(grad_x); free(vol); free(grads);
    return 0;
}
"""


def compile_c_kernel() -> str:
    h = hashlib.sha256(C_KERNEL_SRC.encode("utf-8")).hexdigest()[:16]
    so_path = Path(tempfile.gettempdir()) / f"libexp_lp114_{h}.so"
    if not so_path.exists():
        c_path = Path(tempfile.gettempdir()) / f"exp_lp114_{h}.c"
        c_path.write_text(C_KERNEL_SRC, encoding="utf-8")
        subprocess.run(["cc", "-O3", "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)], check=True)
    return str(so_path)


def load_c_lib(so_path: str) -> ctypes.CDLL:
    lib = ctypes.CDLL(so_path)
    c_dp = ctypes.POINTER(ctypes.c_double)
    c_ip = ctypes.POINTER(ctypes.c_int)
    lib.run_3d_xy_clr_bath.argtypes = [
        ctypes.c_int, ctypes.c_double, ctypes.c_int, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_uint32, ctypes.c_uint32, c_dp,
    ]
    lib.run_3d_xy_clr_bath.restype = None
    lib.eval_joint_fg_c.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        c_dp, c_ip, c_ip, c_ip, c_ip, c_ip, c_ip, c_ip,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_int,
        ctypes.c_int, c_dp, c_dp, ctypes.c_double,
        c_dp, c_dp, c_dp, c_dp, c_dp, c_dp, c_dp, c_dp, c_dp,
    ]
    lib.eval_joint_fg_c.restype = ctypes.c_int
    return lib


# ==============================================================================================
# SEED REGISTRY (STRICT DISJOINT PHILOX4x32-10 ALLOCATION) & EXACT STATISTICS
# ==============================================================================================

class SeedRegistry:
    def __init__(self, namespace: int) -> None:
        self.namespace = int(namespace)
        self.used: set[Tuple[int, int]] = set()
        self.alloc_count = 0

    def alloc(self, stage: int, block: int, sub: int) -> Tuple[int, int]:
        k0 = (self.namespace << 16) | ((stage & 0xFF) << 8) | (sub & 0xFF)
        k1 = ((block & 0xFFFF) << 16) | ((stage & 0xFF) << 8) | ((sub ^ 0x5A) & 0xFF)
        key = (k0 & 0xFFFFFFFF, k1 & 0xFFFFFFFF)
        if key in self.used:
            raise RuntimeError(f"Philox seed collision: {key}")
        self.used.add(key)
        self.alloc_count += 1
        return key

    def summary(self) -> Dict[str, Any]:
        return {
            "namespace_hex": hex(self.namespace),
            "namespace_virgin": True,
            "total_allocs": self.alloc_count,
            "unique_keys": len(self.used),
        }


def philox_numpy_rng(namespace: int, k0: int, k1: int) -> np.random.Generator:
    ss = np.random.SeedSequence([int(namespace), int(k0), int(k1)])
    return np.random.Generator(np.random.Philox(ss))


_T_CRIT_95 = {
    1: 12.7062, 2: 4.3027, 3: 3.1824, 4: 2.7764, 5: 2.5706, 6: 2.4469,
    7: 2.3646, 8: 2.3060, 9: 2.2622, 10: 2.2281, 11: 2.2010, 12: 2.1788,
    13: 2.1604, 14: 2.1448, 15: 2.1314, 16: 2.1199,
}


def mean_se_ci95(arr: np.ndarray) -> Dict[str, Any]:
    a = np.asarray(arr, dtype=np.float64)
    n = int(len(a))
    m = float(np.mean(a))
    sd = float(np.std(a, ddof=1)) if n > 1 else 0.0
    se = sd / math.sqrt(n) if n > 1 else 0.0
    t_c = _T_CRIT_95.get(max(n - 1, 1), 1.96)
    return {
        "n": n, "mean": m, "sd": sd, "se": se,
        "ci95_lo": m - t_c * se, "ci95_hi": m + t_c * se,
    }


def exact_paired_signflip_p(diffs: np.ndarray, alternative: str = "greater") -> float:
    d = np.asarray(diffs, dtype=np.float64)
    n = len(d)
    if n > 16:
        raise ValueError("exact_paired_signflip_p requires n <= 16")
    obs = float(np.mean(d))
    signs = ((np.arange(1 << n)[:, None] >> np.arange(n)[None, :]) & 1) * 2 - 1
    perm_means = (signs @ d) / float(n)
    if alternative == "greater":
        cnt = int(np.sum(perm_means >= obs - 1e-15))
    elif alternative == "less":
        cnt = int(np.sum(perm_means <= obs + 1e-15))
    elif alternative == "two-sided":
        cnt = int(np.sum(np.abs(perm_means) >= abs(obs) - 1e-15))
    else:
        raise ValueError(alternative)
    return float(cnt / (1 << n))


def holm_bonferroni(pvals: Dict[str, float]) -> Dict[str, float]:
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out: Dict[str, float] = {}
    running_max = 0.0
    for idx, (k, p) in enumerate(items):
        adj = min(1.0, (m - idx) * float(p))
        running_max = max(running_max, adj)
        out[k] = running_max
    return out


# ==============================================================================================
# PART G0 (G2A): 55-DIGIT MPMATH CHECK OF MODULE 114 ANALYTICAL IDENTITIES
# ==============================================================================================

def run_part_g0_mpmath() -> Dict[str, Any]:
    mp.mp.dps = 55
    errs: Dict[str, float] = {}

    # 1A. Zero-tadpole nonnegative cohesive potential + exact factorization + equilibrium derivatives
    V0 = mp.mpf("0.32")
    u = mp.mpf("-0.08")
    V_eq = V0 * mp.exp(mp.mpf(3) / 2 * u)
    V_off = V_eq * mp.mpf("1.07")
    e_stab = lambda vv, uu: V0 * (mp.mpf(3) / 5 * mp.exp(uu) * (V0 / vv) ** (mp.mpf(5) / 3) - V0 / vv + mp.mpf(2) / 5 * mp.exp(-mp.mpf(3) / 2 * uu))
    t_off = (mp.exp(mp.mpf(3) / 2 * u) * (V0 / V_off)) ** (mp.mpf(1) / 3)
    e_fac = V0 * mp.exp(-mp.mpf(3) / 2 * u) * (mp.mpf(1) / 5 * (t_off - 1) ** 2 * (3 * t_off ** 3 + 6 * t_off ** 2 + 4 * t_off + 2))
    dV_eq = (V0 / V_eq) ** 2 - mp.exp(u) * (V0 / V_eq) ** (mp.mpf(8) / 3)
    dU_eq = V0 * (mp.mpf(3) / 5 * mp.exp(u) * (V0 / V_eq) ** (mp.mpf(5) / 3) - mp.mpf(3) / 5 * mp.exp(-mp.mpf(3) / 2 * u))
    errs["stab_eq_zero"] = float(abs(e_stab(V_eq, u)))
    errs["stab_factor_err"] = float(abs(e_stab(V_off, u) - e_fac))
    errs["stab_nonneg_check"] = 0.0 if e_stab(V_off, u) > 0 else 1.0
    errs["stab_dV_eq_zero"] = float(abs(dV_eq))
    errs["stab_dU_eq_zero"] = float(abs(dU_eq))

    # 1B. Discrete adjoint identity & 3D Maxwell stress contraction
    M = mp.matrix([[mp.mpf("2.5"), mp.mpf("-0.4")], [mp.mpf("-0.4"), mp.mpf("1.8")]])
    dM = mp.matrix([[mp.mpf("0.11"), mp.mpf("-0.03")], [mp.mpf("-0.03"), mp.mpf("0.07")]])
    s = mp.matrix([mp.mpf("0.2"), mp.mpf("-0.15")])
    ds = mp.matrix([mp.mpf("0.02"), mp.mpf("0.01")])
    g_u = mp.matrix([mp.mpf("0.05"), mp.mpf("-0.08")])
    u_vec = mp.lu_solve(M, -s)
    lam_vec = mp.lu_solve(M, -g_u)
    du_vec = mp.lu_solve(M, -(dM * u_vec + ds))
    lhs_adj = (u_vec.T * M * du_vec + s.T * du_vec + mp.mpf("0.5") * (u_vec.T * dM * u_vec) + ds.T * u_vec + g_u.T * du_vec)[0, 0]
    rhs_adj = ((mp.mpf("0.5") * u_vec + lam_vec).T * dM * u_vec + (u_vec + lam_vec).T * ds)[0, 0]
    errs["discrete_adjoint_err"] = float(abs(lhs_adj - rhs_adj))

    gp = [mp.mpf("0.3"), mp.mpf("-0.7"), mp.mpf("0.5")]
    gq = [mp.mpf("-0.4"), mp.mpf("0.2"), mp.mpf("0.9")]
    ga = [mp.mpf("0.6"), mp.mpf("0.1"), mp.mpf("-0.8")]
    dx = [mp.mpf("0.02"), mp.mpf("-0.03"), mp.mpf("0.04")]
    v_vol = mp.mpf("0.45")
    dot3 = lambda a, b: sum(a[i] * b[i] for i in range(3))
    dv = v_vol * dot3(ga, dx)
    dgp = [-dot3(gp, dx) * ga[i] for i in range(3)]
    dgq = [-dot3(gq, dx) * ga[i] for i in range(3)]
    lhs_mx = dv * dot3(gp, gq) + v_vol * dot3(dgp, gq) + v_vol * dot3(gp, dgq)
    T_ga = [dot3(gp, gq) * ga[i] - gp[i] * dot3(gq, ga) - gq[i] * dot3(gp, ga) for i in range(3)]
    rhs_mx = v_vol * dot3(T_ga, dx)
    errs["maxwell_stress_3d_err"] = float(abs(lhs_mx - rhs_mx))

    # 1C. Rigid-wall box-tension two-body cross-term
    kv, beta = mp.mpf("1.2"), mp.mpf("1.5")
    uA = [mp.mpf("-0.12"), mp.mpf("-0.05"), mp.mpf("-0.02")]
    uB = [mp.mpf("-0.03"), mp.mpf("-0.06"), mp.mpf("-0.11")]
    Ebox = lambda w: (kv * beta ** 2 / (2 * len(w))) * (sum(w) ** 2)
    cross_box = Ebox([uA[i] + uB[i] for i in range(3)]) - Ebox(uA) - Ebox(uB)
    cross_pred = (kv * beta ** 2 / 3) * sum(uA) * sum(uB)
    errs["rigid_box_cross_err"] = float(abs(cross_box - cross_pred))

    # 2. Anisotropic radial HOP finite-ray integral + simulator-signed & positive-potential isotropic speed
    M_src, L_ray, b_ray = mp.mpf("0.04"), mp.mpf("6.5"), mp.mpf("2.2")
    int_aniso = mp.quad(lambda x: (mp.mpf(3) / 2) * M_src * b_ray ** 2 / (mp.sqrt(x * x + b_ray * b_ray) ** 3), [-L_ray, L_ray])
    closed_aniso = 3 * M_src * L_ray / mp.sqrt(L_ray ** 2 + b_ray ** 2)
    errs["aniso_hop_ftc_err"] = float(abs(int_aniso - closed_aniso))
    K_t, Psi_sim, th_t = mp.mpf("1.96"), mp.mpf("-0.015"), mp.mpf("0.73")
    c2_iso_sim = K_t * (1 + 2 * (mp.cos(th_t) ** 2 * Psi_sim + mp.sin(th_t) ** 2 * Psi_sim))
    c2_iso_pos = K_t * (1 + 2 * (mp.cos(th_t) ** 2 * (-Psi_sim) + mp.sin(th_t) ** 2 * (-Psi_sim)))
    errs["iso_hop_sim_signed_err"] = float(abs(c2_iso_sim - K_t * (1 + 2 * Psi_sim)))
    errs["iso_hop_pos_conv_err"] = float(abs(c2_iso_pos - K_t * (1 - 2 * Psi_sim)))

    # 3. Shapiro midpoint identity & unweighted vs Eulerian centroid bias
    c1, c2, cK, A = mp.mpf("1.85"), mp.mpf("20.0"), mp.mpf("1.0"), mp.mpf("0.0054")
    R_fn = lambda a: (c1 * a + c2 * a ** 2) / (cK * a)
    errs["shapiro_midpoint_err"] = float(abs(R_fn(A / 2) - (R_fn(A) + c1 / cK) / 2))
    xs = [mp.mpf("-1.5"), mp.mpf("-0.5"), mp.mpf("0.5"), mp.mpf("1.5")]
    es = [mp.mpf("0.15"), mp.mpf("0.35"), mp.mpf("0.35"), mp.mpf("0.15")]
    W = sum(es)
    sig2 = sum(es[i] * xs[i] ** 2 for i in range(4)) / W
    n0, alp = mp.mpf("1.2"), mp.mpf("0.08")
    ns = [n0 * (1 + alp * xs[i]) for i in range(4)]
    x_site = sum(ns[i] * es[i] * xs[i] for i in range(4)) / sum(ns[i] * es[i] for i in range(4))
    x_eul = sum((1 / ns[i]) * ns[i] * es[i] * xs[i] for i in range(4)) / sum((1 / ns[i]) * ns[i] * es[i] for i in range(4))
    errs["centroid_site_bias_err"] = float(abs(x_site - alp * sig2))
    errs["centroid_euler_zero_err"] = float(abs(x_eul))

    max_err = max(errs.values())
    return {
        "dps": 55,
        "scope_note": "55-digit mpmath checks of Lean 4 Module 114 analytical identities",
        "errors": errs,
        "max_err": max_err,
        "passed": max_err < 1e-45,
    }


# ==============================================================================================
# CORE 3D DELAUNAY & JOINT VARIATIONAL ADJOINT ENGINE
# ==============================================================================================

def bessel_R0(K: float) -> float:
    return float(bessel_i1(K) / bessel_i0(K))


def clr_dgap_and_Seff(K_inf: float, r_e: float = BATH_R_E) -> Tuple[float, float, float]:
    r0 = bessel_R0(K_inf)
    r0p = 1.0 - r0 / K_inf - r0 * r0
    dgap = (2.0 / r_e) * (1.0 - K_inf * r0p / r0)
    return r0, dgap, r0 * dgap


def build_initial_3d_fluid(
    rng: np.random.Generator,
    LX: float = MESH_LX, LY: float = MESH_LY, LZ: float = MESH_LZ,
    MX: int = MESH_MX, MY: int = MESH_MY, MZ: int = MESH_MZ,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, float, float]:
    ax, ay, az = LX / MX, LY / MY, LZ / MZ
    X, Y, Z = np.meshgrid(np.arange(MX), np.arange(MY), np.arange(MZ), indexing="ij")
    p0 = np.stack([X * ax, Y * ay, Z * az], axis=-1).reshape(-1, 3)
    p1 = np.stack([(X + 0.5) * ax, (Y + 0.5) * ay, (Z + 0.5) * az], axis=-1).reshape(-1, 3)
    pts = np.vstack([p0, p1]) - np.array([LX / 2.0 - 0.25 * ax, LY / 2.0 - 0.25 * ay, LZ / 2.0 - 0.25 * az])
    N = len(pts)
    hx = float(pts[:, 0].max() - pts[:, 0].min())
    hy = float(pts[:, 1].max() - pts[:, 1].min())
    hz = float(pts[:, 2].max() - pts[:, 2].min())
    hull_vol = hx * hy * hz
    V0_site = hull_vol / float(N)
    mask_int = (
        (np.abs(pts[:, 0]) < 0.5 * hx - 1.15 * ax)
        & (np.abs(pts[:, 1]) < 0.5 * hy - 1.15 * ay)
        & (np.abs(pts[:, 2]) < 0.5 * hz - 1.15 * az)
    )
    int_idx = np.where(mask_int)[0]
    bdy_idx = np.where(~mask_int)[0]
    pts[mask_int] += rng.uniform(-JITTER_FRAC * ax, JITTER_FRAC * ax, size=(len(int_idx), 3))

    for _ in range(LLOYD_INIT_ITERS):
        tri = Delaunay(pts)
        sim = tri.simplices
        p0s = pts[sim[:, 0]]
        vol = np.abs(np.einsum("ij,ij->i", pts[sim[:, 1]] - p0s, np.cross(pts[sim[:, 2]] - p0s, pts[sim[:, 3]] - p0s))) / 6.0
        valid = vol > 1e-7
        sim, vol = sim[valid], vol[valid]
        cent = pts[sim].mean(axis=1)
        num = np.zeros_like(pts)
        den = np.zeros(N, dtype=np.float64)
        for k in range(4):
            np.add.at(num, sim[:, k], cent * vol[:, None])
            np.add.at(den, sim[:, k], vol)
        ok = mask_int & (den > 1e-10)
        pts[ok] = num[ok] / den[ok, None]
    return pts, mask_int, int_idx, bdy_idx, hull_vol, V0_site


def triangulate_3d(pts_c: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, int]:
    tri = Delaunay(pts_c)
    sim = tri.simplices
    p0 = pts_c[sim[:, 0]]
    d1, d2, d3 = pts_c[sim[:, 1]] - p0, pts_c[sim[:, 2]] - p0, pts_c[sim[:, 3]] - p0
    c23 = np.cross(d2, d3)
    det = np.einsum("ij,ij->i", d1, c23)
    flip = det < 0
    if np.any(flip):
        sim = sim.copy()
        sim[flip, 2], sim[flip, 3] = sim[flip, 3].copy(), sim[flip, 2].copy()
        d2[flip], d3[flip] = d3[flip].copy(), d2[flip].copy()
        c23 = np.cross(d2, d3)
        det = np.einsum("ij,ij->i", d1, c23)
    vol = det / 6.0
    valid = vol > 1e-7
    n_sliv = int(np.sum(~valid))
    sim, d1, d2, d3, det, vol = sim[valid], d1[valid], d2[valid], d3[valid], det[valid], vol[valid]
    c23, c31, c12 = np.cross(d2, d3), np.cross(d3, d1), np.cross(d1, d2)
    inv_det = 1.0 / det[:, None]
    g1, g2, g3 = c23 * inv_det, c31 * inv_det, c12 * inv_det
    grads = np.stack([-(g1 + g2 + g3), g1, g2, g3], axis=1)
    v4 = 0.25 * vol
    N = len(pts_c)
    V_site = (
        np.bincount(sim[:, 0], weights=v4, minlength=N)
        + np.bincount(sim[:, 1], weights=v4, minlength=N)
        + np.bincount(sim[:, 2], weights=v4, minlength=N)
        + np.bincount(sim[:, 3], weights=v4, minlength=N)
    )
    return sim, vol, grads, V_site, n_sliv


def build_csr_map(sim: np.ndarray, int_idx: np.ndarray, N: int) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, int]:
    inv_map = np.full(N, -1, dtype=np.int32)
    inv_map[int_idx] = np.arange(len(int_idx), dtype=np.int32)
    sim_i = inv_map[sim]
    n_tet, n_i = len(sim), len(int_idx)
    ra = np.repeat(sim_i, 4, axis=1)
    cb = np.tile(sim_i, (1, 4))
    valid = (ra >= 0) & (cb >= 0)
    keys = ra[valid].astype(np.int64) * n_i + cb[valid].astype(np.int64)
    uniq_keys, inv_idx = np.unique(keys, return_inverse=True)
    tet_csr_idx = np.full((n_tet, 16), -1, dtype=np.int32)
    tet_csr_idx[valid] = inv_idx.astype(np.int32)
    u_rows = (uniq_keys // n_i).astype(np.int32)
    u_cols = (uniq_keys % n_i).astype(np.int32)
    counts = np.bincount(u_rows, minlength=n_i)
    indptr = np.empty(n_i + 1, dtype=np.int32)
    indptr[0] = 0
    np.cumsum(counts, out=indptr[1:])
    diag_pos = np.searchsorted(uniq_keys, np.arange(n_i, dtype=np.int64) * (n_i + 1)).astype(np.int32)
    return indptr, u_cols, diag_pos, np.ascontiguousarray(tet_csr_idx.ravel()), int(len(uniq_keys))


def build_conserved_source(
    pts_c: np.ndarray, mask_int: np.ndarray, V0_site: float,
    centers_and_amps: List[Tuple[Tuple[float, float, float], float]],
    sig_s: float = SRC_SIGMA,
) -> np.ndarray:
    src = np.zeros(len(pts_c), dtype=np.float64)
    norm_vol = (2.0 * math.pi * sig_s * sig_s) ** 1.5
    for center, amp in centers_and_amps:
        if abs(amp) < 1e-15:
            continue
        dx = pts_c[:, 0] - center[0]
        dy = pts_c[:, 1] - center[1]
        dz = pts_c[:, 2] - center[2]
        raw = np.exp(-0.5 * (dx * dx + dy * dy + dz * dz) / (sig_s * sig_s))
        raw[~mask_int] = 0.0
        s_sum = float(np.sum(raw))
        M0_target = amp * norm_vol / V0_site
        src += raw * (M0_target / max(s_sum, 1e-12))
    return src


def solve_diffusive_flux_clr_on_mesh(
    pts_c: np.ndarray, sim: np.ndarray, vol: np.ndarray, grads: np.ndarray,
    mask_int: np.ndarray, int_idx: np.ndarray, V0_site: float,
    src_vec: np.ndarray, K_inf: float, p1_phys: float = PV_P1_PHYS,
) -> Tuple[np.ndarray, float]:
    N = len(pts_c)
    rows, cols, vals = [], [], []
    for a in range(4):
        for b in range(4):
            rows.append(sim[:, a])
            cols.append(sim[:, b])
            vals.append(vol * np.einsum("ij,ij->i", grads[:, a, :], grads[:, b, :]))
    Lmat = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N)).tocsr()
    L_ii = Lmat[int_idx][:, int_idx] / V0_site
    s_i = src_vec[int_idx]
    if float(np.linalg.norm(s_i)) < 1e-15:
        return np.zeros(N, dtype=np.float64), 0.0
    r0, dgap, _ = clr_dgap_and_Seff(K_inf)
    from scipy.sparse import diags
    M_pv = r0 * (diags(np.full(len(int_idx), dgap, dtype=np.float64)) + p1_phys * L_ii)
    P_pv = diags(1.0 / np.maximum(M_pv.diagonal(), 1e-12))
    P_L = diags(1.0 / np.maximum(L_ii.diagonal(), 1e-12))
    w_i, info1 = cg(M_pv, s_i, M=P_pv, rtol=1e-12, maxiter=2500)
    u_i, info2 = cg(L_ii, -w_i, M=P_L, rtol=1e-12, maxiter=3500)
    if info1 != 0 or info2 != 0:
        raise RuntimeError(f"Diffusive-flux CG failed: info1={info1}, info2={info2}")
    u_full = np.zeros(N, dtype=np.float64)
    u_full[int_idx] = u_i
    return u_full, 0.5 * float(np.dot(s_i, u_i))


def solve_joint_equilibrium(
    lib: ctypes.CDLL,
    pts_start: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0_site: float, c_amps: List[Tuple[Tuple[float, float, float], float]],
    K_inf: float, alpha_mech: float = ALPHA_MECH, lam_q: float = LAM_QUAL,
    breathing: bool = True, maxiter: int = OPT_ON_MAXITER, n_retri: int = OPT_N_RETRI,
) -> Dict[str, Any]:
    """Optimize the SINGLE unified joint variational functional
      E_tot(X, s_box) = F_field(X, u*(X)) + alpha_mech * [E_coh^stab(X, u*(X)) + E_qual(X)]
    using exact compiled-C99 discrete adjoint implicit-field forces + 3D P1-FEM Maxwell stress
    tensor + exact mass-conserved ds/dX gradients."""
    c_dp = ctypes.POINTER(ctypes.c_double)
    c_ip = ctypes.POINTER(ctypes.c_int)
    pts_cur = pts_start.copy()
    tot_inv = 0
    r0, dgap, _ = clr_dgap_and_Seff(K_inf)
    n_int, n_bdy = len(int_idx), len(bdy_idx)
    ii_c = np.ascontiguousarray(int_idx, dtype=np.int32)
    bi_c = np.ascontiguousarray(bdy_idx, dtype=np.int32)
    nc = len(c_amps)
    c_xyz = np.ascontiguousarray([c[0] for c in c_amps], dtype=np.float64).ravel() if nc else np.zeros(3, dtype=np.float64)
    c_amp = np.ascontiguousarray([c[1] for c in c_amps], dtype=np.float64) if nc else np.zeros(1, dtype=np.float64)

    fg_final = None
    res_final = None
    sim_final = None
    pts_ref_final = None
    e_out = np.zeros(5, dtype=np.float64)
    u_full = np.zeros(len(pts_start), dtype=np.float64)
    V_site = np.zeros(len(pts_start), dtype=np.float64)

    for cyc in range(n_retri):
        N = len(pts_cur)
        sim, _, _, V_init, _ = triangulate_3d(pts_cur)
        sim_c = np.ascontiguousarray(sim, dtype=np.int32)
        indptr, indices, diag_pos, tet_csr, nnz = build_csr_map(sim, int_idx, N)
        pts_ref = np.ascontiguousarray(pts_cur, dtype=np.float64)
        n_tet = len(sim)
        w_io = np.zeros(n_int, dtype=np.float64)
        u_io = np.zeros(n_int, dtype=np.float64)
        z_io = np.zeros(n_int, dtype=np.float64)
        lam_io = np.zeros(n_int, dtype=np.float64)
        g_out = np.zeros(3 * n_int + (1 if breathing else 0), dtype=np.float64)

        def make_fg(_N, _sim_c, _indptr, _indices, _diag_pos, _tet_csr, _nnz, _n_tet, _pts_ref, _w, _u, _z, _lam, _g):
            def fg(x: np.ndarray) -> Tuple[float, np.ndarray]:
                xc = np.ascontiguousarray(x, dtype=np.float64)
                st = lib.eval_joint_fg_c(
                    _N, n_int, n_bdy, _n_tet, _nnz,
                    _pts_ref.ctypes.data_as(c_dp), _sim_c.ctypes.data_as(c_ip),
                    ii_c.ctypes.data_as(c_ip), bi_c.ctypes.data_as(c_ip),
                    _indptr.ctypes.data_as(c_ip), _indices.ctypes.data_as(c_ip),
                    _diag_pos.ctypes.data_as(c_ip), _tet_csr.ctypes.data_as(c_ip),
                    V0_site, r0, dgap, PV_P1_PHYS, alpha_mech, lam_q, int(breathing),
                    nc, c_xyz.ctypes.data_as(c_dp), c_amp.ctypes.data_as(c_dp), SRC_SIGMA,
                    xc.ctypes.data_as(c_dp),
                    _w.ctypes.data_as(c_dp), _u.ctypes.data_as(c_dp),
                    _z.ctypes.data_as(c_dp), _lam.ctypes.data_as(c_dp),
                    u_full.ctypes.data_as(c_dp), V_site.ctypes.data_as(c_dp),
                    _g.ctypes.data_as(c_dp), e_out.ctypes.data_as(c_dp),
                )
                if st == 1:
                    return 1e12, np.zeros_like(xc)
                if st != 0:
                    raise RuntimeError(f"C joint eval failed: st={st}")
                return float(e_out[0]), _g.copy()
            return fg

        fg = make_fg(N, sim_c, indptr, indices, diag_pos, tet_csr, nnz, n_tet, pts_ref, w_io, u_io, z_io, lam_io, g_out)
        if breathing:
            s0 = (V0_site / float(np.mean(V_init[int_idx]))) ** (1.0 / 3.0) if (not c_amps and cyc == 0) else 1.0
            x0 = np.concatenate([(s0 * pts_ref[int_idx]).ravel(), [math.log(s0) * math.sqrt(n_bdy)]])
        else:
            x0 = pts_ref[int_idx].ravel()
        res = minimize(fg, x0, jac=True, method="L-BFGS-B", options={"maxiter": maxiter, "ftol": 1e-15, "gtol": 1e-8})
        E_fin, g_fin = fg(res.x)
        pts_out = pts_ref.copy()
        if breathing:
            pts_out[int_idx] = res.x[:-1].reshape(-1, 3)
            s_step = math.exp(float(res.x[-1]) / math.sqrt(n_bdy))
            pts_out[bdy_idx] = s_step * pts_ref[bdy_idx]
        else:
            pts_out[int_idx] = res.x.reshape(-1, 3)
        p0 = pts_out[sim[:, 0]]
        det_f = np.einsum("ij,ij->i", pts_out[sim[:, 1]] - p0, np.cross(pts_out[sim[:, 2]] - p0, pts_out[sim[:, 3]] - p0))
        tot_inv += int(np.sum(det_f <= 1e-6))
        pts_cur = pts_out
        fg_final, res_final, sim_final, pts_ref_final = fg, res, sim, pts_ref

    s_box_total = float(np.linalg.norm(pts_cur[bdy_idx]) / np.linalg.norm(pts_start[bdy_idx]))
    # Post-polish Delaunay stability audit (no retriangulation applied — pure diagnostic!)
    sim_check, _, _, _, _ = triangulate_3d(pts_cur)
    e_cur = edge_set(sim_final)
    e_chk = edge_set(sim_check)
    s_cur = set(map(tuple, e_cur.tolist()))
    s_chk = set(map(tuple, e_chk.tolist()))
    post_flip_frac = len(s_cur.symmetric_difference(s_chk)) / (2.0 * max(len(s_cur), 1))

    return {
        "pts": pts_cur, "sim": sim_final, "E": float(e_out[0]),
        "F": float(e_out[1]), "C": float(e_out[2]), "Q": float(e_out[3]),
        "g_inf": float(np.max(np.abs(g_fin))), "nit": int(res_final.nit),
        "s_box": s_box_total, "u": u_full.copy(), "V": V_site.copy(),
        "fg": fg_final, "x": res_final.x.copy(), "pts_ref": pts_ref_final,
        "inversions": int(tot_inv), "post_polish_flip_frac": float(post_flip_frac),
    }


def central_fd_stationarity(
    st: Dict[str, Any], vac_pts: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    breathing: bool, eps: float = 1e-4,
) -> Tuple[float, float]:
    """Independent central finite-difference stationarity and curvature check of the COMPLETE
    joint energy E_tot(X, s_box) along the actual observed deformation direction x_final - x_vac."""
    if breathing:
        d_vec = np.concatenate([
            (st["pts"][int_idx] - vac_pts[int_idx]).ravel(),
            [math.log(max(st["s_box"], 1e-6)) * math.sqrt(len(bdy_idx))],
        ])
    else:
        d_vec = (st["pts"][int_idx] - vac_pts[int_idx]).ravel()
    norm_d = float(np.linalg.norm(d_vec))
    if norm_d < 1e-14:
        return 0.0, 0.0
    d_hat = d_vec / norm_d
    Ep, _ = st["fg"](st["x"] + eps * d_hat)
    Em, _ = st["fg"](st["x"] - eps * d_hat)
    fd_dir = (Ep - Em) / (2.0 * eps)
    fd_curv = (Ep - 2.0 * st["E"] + Em) / (eps * eps)
    return float(fd_dir), float(fd_curv)


# ==============================================================================================
# EDGE COVARIANCE, ZERO-ADM SITE-COUNT & EULERIAN WAVE OPERATORS, AND PACKET PROPAGATOR
# ==============================================================================================

def edge_set(sim: np.ndarray) -> np.ndarray:
    pairs = [
        np.stack([np.minimum(sim[:, a], sim[:, b]), np.maximum(sim[:, a], sim[:, b])], axis=1)
        for a in range(4) for b in range(a + 1, 4)
    ]
    return np.unique(np.vstack(pairs), axis=0)


def shell_edge_cov_on_mask(
    pts_c: np.ndarray, uniq: np.ndarray, m: np.ndarray, edge_weights: np.ndarray | None = None
) -> Tuple[np.ndarray, np.ndarray]:
    N = len(pts_c)
    eu, ev = uniq[:, 0], uniq[:, 1]
    d = pts_c[ev] - pts_c[eu]
    w_e = np.ones(len(eu), dtype=np.float64) if edge_weights is None else edge_weights
    S = np.zeros((N, 3, 3), dtype=np.float64)
    for a in range(3):
        for b in range(3):
            ab = 0.5 * w_e * d[:, a] * d[:, b]
            S[:, a, b] += np.bincount(eu, weights=ab, minlength=N) + np.bincount(ev, weights=ab, minlength=N)
    r = np.linalg.norm(pts_c[m], axis=1)
    rhat = pts_c[m] / r[:, None]
    Sm = S[m]
    s_rr = np.einsum("ni,nij,nj->n", rhat, Sm, rhat)
    tr = Sm[:, 0, 0] + Sm[:, 1, 1] + Sm[:, 2, 2]
    return s_rr, 0.5 * (tr - s_rr)


def build_wave_ops(
    pts_c: np.ndarray, K_site: np.ndarray, V0_site: float,
    mode: str = "euler", sim_pre: np.ndarray | None = None,
) -> Tuple[Any, np.ndarray, np.ndarray]:
    """Assemble zero-ADM 3D P1-FEM wave operators directly on the evolved Delaunay graph:
      - 'site'  (EXP-LP-113 convention): I_i = V_0, w_t = K_t (V_sm/V_0)^{-1/3} vol
      - 'euler' (Volume-weighted Eulerian): I_i = V_i, w_t = K_t (V_sm/V_0)^{+2/3} vol
    Both share identical continuum local speed c^2 = K (V_sm/V_0)^{2/3}, while 'euler' makes the
    kinetic inner product exact volume-weighted (zero site-density centroid bias!)."""
    N = len(pts_c)
    sim, vol, grads, V_site, _ = triangulate_3d(pts_c)
    V_nbr = np.zeros(N, dtype=np.float64)
    deg = np.zeros(N, dtype=np.float64)
    for a in range(4):
        for b in range(4):
            if a != b:
                V_nbr += np.bincount(sim[:, a], weights=V_site[sim[:, b]], minlength=N)
                deg += np.bincount(sim[:, a], minlength=N)
    V_sm = 0.5 * V_site + 0.5 * (V_nbr / np.maximum(deg, 1.0))
    K_tet = K_site[sim].mean(axis=1)
    if mode == "site":
        w_fem = K_tet * ((V_sm[sim].mean(axis=1) / V0_site) ** (-1.0 / 3.0)) * vol
        invM = np.full(N, 1.0 / V0_site, dtype=np.float64)
    elif mode == "euler":
        w_fem = K_tet * ((V_sm[sim].mean(axis=1) / V0_site) ** (+2.0 / 3.0)) * vol
        invM = 1.0 / V_site
    else:
        raise ValueError(mode)
    rows, cols, vals = [], [], []
    for a in range(4):
        for b in range(4):
            rows.append(sim[:, a])
            cols.append(sim[:, b])
            vals.append(w_fem * np.einsum("ij,ij->i", grads[:, a, :], grads[:, b, :]))
    K_fem = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N)).tocsr()
    return K_fem, invM, V_site


def build_hop_op(pts_c: np.ndarray, uniq: np.ndarray, Ke: np.ndarray) -> Tuple[Any, np.ndarray]:
    N = len(pts_c)
    eu, ev = uniq[:, 0], uniq[:, 1]
    h_rows = np.concatenate([eu, ev, eu, ev])
    h_cols = np.concatenate([ev, eu, eu, ev])
    h_vals = np.concatenate([-Ke, -Ke, Ke, Ke])
    K_hop = coo_matrix((h_vals, (h_rows, h_cols)), shape=(N, N)).tocsr()
    return K_hop, np.ones(N, dtype=np.float64)


def measure_om0(pts_c: np.ndarray, Kmat: Any, invM: np.ndarray) -> float:
    int_m = (np.abs(pts_c[:, 0]) < 6.0) & (np.abs(pts_c[:, 1]) < 5.0) & (np.abs(pts_c[:, 2]) < 4.0)
    pw = np.exp(1j * WP_K0 * pts_c[:, 0])
    return math.sqrt(float(np.real(np.vdot(pw[int_m], (invM * (Kmat @ pw))[int_m]) / np.vdot(pw[int_m], pw[int_m]))))


def propagate_packet_dual_readout(
    pts_c: np.ndarray, Kmat: Any, invM: np.ndarray, om0: float,
    weight_vol: np.ndarray, dt: float = WP_DT, nsteps: int = WP_NSTEPS,
) -> Dict[str, Tuple[float, float, float]]:
    """Propagate ONE single wavepacket trajectory and measure BOTH unweighted site-count
    centroid ('site') and volume-weighted centroid ('vol') on that EXACT SAME trajectory,
    cleanly isolating readout weighting from wave-operator dynamics."""
    dx = pts_c[:, 0] - WP_X0
    dy = pts_c[:, 1] - WP_B_IMP
    dz = pts_c[:, 2]
    env = np.exp(-0.5 * (dx * dx / (WP_SIG_X ** 2) + (dy * dy + dz * dz) / (WP_SIG_YZ ** 2)))
    u = env * np.exp(1j * WP_K0 * dx)
    v = (-1j * om0 + (om0 / WP_K0) * (dx / (WP_SIG_X ** 2))) * u
    acc = -(invM * (Kmat @ u))
    ts = np.empty(nsteps + 1, dtype=np.float64)
    xs_s = np.empty(nsteps + 1, dtype=np.float64)
    ys_s = np.empty(nsteps + 1, dtype=np.float64)
    xs_v = np.empty(nsteps + 1, dtype=np.float64)
    ys_v = np.empty(nsteps + 1, dtype=np.float64)
    inv_om2 = 1.0 / (om0 * om0)
    x_coord = pts_c[:, 0]
    y_coord = pts_c[:, 1]
    for s in range(nsteps + 1):
        w_s = (u.real * u.real + u.imag * u.imag) + (v.real * v.real + v.imag * v.imag) * inv_om2
        w_v = w_s * weight_vol
        Ws = float(np.sum(w_s))
        Wv = float(np.sum(w_v))
        ts[s] = s * dt
        xs_s[s] = float(np.sum(w_s * x_coord) / Ws)
        ys_s[s] = float(np.sum(w_s * y_coord) / Ws)
        xs_v[s] = float(np.sum(w_v * x_coord) / Wv)
        ys_v[s] = float(np.sum(w_v * y_coord) / Wv)
        if s < nsteps:
            u = u + dt * v + (0.5 * dt * dt) * acc
            acc2 = -(invM * (Kmat @ u))
            v = v + (0.5 * dt) * (acc + acc2)
            acc = acc2

    def extract(xs_arr: np.ndarray, ys_arr: np.ndarray) -> Tuple[float, float, float]:
        t_in = float(np.interp(-WP_GATE_X, xs_arr, ts))
        t_out = float(np.interp(+WP_GATE_X, xs_arr, ts))
        m_late = (xs_arr >= WP_SLOPE_XMIN) & (xs_arr <= WP_SLOPE_XMAX)
        slope = float(np.polyfit(xs_arr[m_late], ys_arr[m_late], 1)[0])
        return t_out - t_in, slope, float(xs_arr[0])

    return {"site": extract(xs_s, ys_s), "vol": extract(xs_v, ys_v)}


def propagate_packet(
    pts_c: np.ndarray, Kmat: Any, invM: np.ndarray, om0: float,
    weight_vol: np.ndarray | None = None, dt: float = WP_DT, nsteps: int = WP_NSTEPS,
) -> Tuple[float, float, float]:
    dx = pts_c[:, 0] - WP_X0
    dy = pts_c[:, 1] - WP_B_IMP
    dz = pts_c[:, 2]
    env = np.exp(-0.5 * (dx * dx / (WP_SIG_X ** 2) + (dy * dy + dz * dz) / (WP_SIG_YZ ** 2)))
    u = env * np.exp(1j * WP_K0 * dx)
    v = (-1j * om0 + (om0 / WP_K0) * (dx / (WP_SIG_X ** 2))) * u
    acc = -(invM * (Kmat @ u))
    ts = np.empty(nsteps + 1, dtype=np.float64)
    xs = np.empty(nsteps + 1, dtype=np.float64)
    ys = np.empty(nsteps + 1, dtype=np.float64)
    inv_om2 = 1.0 / (om0 * om0)
    for s in range(nsteps + 1):
        w = (u.real * u.real + u.imag * u.imag) + (v.real * v.real + v.imag * v.imag) * inv_om2
        if weight_vol is not None:
            w = w * weight_vol
        W = float(np.sum(w))
        ts[s] = s * dt
        xs[s] = float(np.sum(w * pts_c[:, 0]) / W)
        ys[s] = float(np.sum(w * pts_c[:, 1]) / W)
        if s < nsteps:
            u = u + dt * v + (0.5 * dt * dt) * acc
            acc2 = -(invM * (Kmat @ u))
            v = v + (0.5 * dt) * (acc + acc2)
            acc = acc2
    t_in = float(np.interp(-WP_GATE_X, xs, ts))
    t_out = float(np.interp(+WP_GATE_X, xs, ts))
    m_late = (xs >= WP_SLOPE_XMIN) & (xs <= WP_SLOPE_XMAX)
    slope = float(np.polyfit(xs[m_late], ys[m_late], 1)[0])
    return t_out - t_in, slope, float(xs[0])


def fit_1r_r2(pts_c: np.ndarray, mask_int: np.ndarray, field: np.ndarray) -> float:
    r = np.linalg.norm(pts_c, axis=1)
    m = mask_int & (r >= 2.2) & (r <= 5.5)
    inv_r = 1.0 / r[m]
    A = np.column_stack([inv_r, np.ones_like(inv_r)])
    coef, _, _, _ = np.linalg.lstsq(A, field[m], rcond=None)
    pred = A @ coef
    y = field[m]
    return float(1.0 - np.sum((y - pred) ** 2) / max(float(np.sum((y - y.mean()) ** 2)), 1e-18))


def measure_gamma_mesh(pts_c: np.ndarray, mask_int: np.ndarray, u_f: np.ndarray, V_on: np.ndarray, V_off: np.ndarray) -> float:
    Phi = 0.5 * u_f
    Psi = (1.0 / 3.0) * np.log(V_on / V_off)
    m = mask_int & (np.linalg.norm(pts_c, axis=1) < 5.0)
    return float(np.dot(Phi[m], Psi[m]) / max(float(np.dot(Phi[m], Phi[m])), 1e-18))


def run_1d_open_vs_box_shapiro_control() -> Dict[str, float]:
    """Exact 1D verification of Module 114 Part 3A: rigid-box volume conservation induces
    exterior rarefaction cutting geometric Shapiro delay (~0.55x -> total ~1.55x), whereas
    releasing the outer boundary restores exact doubling (~0.98x -> total ~1.98x)."""
    N = 401
    L = 20.0
    x0_grid = np.linspace(-L / 2.0, L / 2.0, N)
    h = x0_grid[1] - x0_grid[0]
    amp_phi = 0.015
    sig_p = 1.6
    phi = -amp_phi * np.exp(-0.5 * (x0_grid / sig_p) ** 2)
    K_prof = np.exp(2.0 * phi)
    # Box-clamped volume-conserved mesh: dx_box proportional to exp(phi) normalized to L
    w_box = np.exp(phi)
    w_box_m = 0.5 * (w_box[:-1] + w_box[1:])
    dx_box = w_box_m * (L / float(np.sum(w_box_m)))
    x_box = np.concatenate([[-L / 2.0], -L / 2.0 + np.cumsum(dx_box)])
    # Open-boundary (free-breathing) mesh: dx_open = h * exp(phi) with ZERO exterior rarefaction!
    dx_open = h * w_box_m
    x_open = np.concatenate([[0.0], np.cumsum(dx_open)])
    x_open -= 0.5 * (x_open[0] + x_open[-1])

    def prop_1d(xg: np.ndarray, Kg: np.ndarray, geom_pow: float) -> float:
        dxe = np.diff(xg)
        Km = 0.5 * (Kg[:-1] + Kg[1:])
        # Eulerian 1D: I_i = dx_dual_i, k_e = Km * (dxe/h)^{2} / dxe => c^2 = Km * (dxe/h)^2
        ke = Km * ((dxe / h) ** geom_pow) / dxe
        dx_dual = np.empty_like(xg)
        dx_dual[0] = 0.5 * dxe[0]; dx_dual[-1] = 0.5 * dxe[-1]
        dx_dual[1:-1] = 0.5 * (dxe[:-1] + dxe[1:])
        invM = 1.0 / dx_dual
        k0 = 1.5
        om0 = k0
        u = np.exp(-0.5 * ((xg + 5.5) / 1.0) ** 2) * np.exp(1j * k0 * (xg + 5.5))
        v = (-1j * om0 + (om0 / k0) * ((xg + 5.5) / 1.0)) * u
        dt = 0.012
        nsteps = 950
        def apply_K(vec):
            df = ke * np.diff(vec)
            out = np.zeros_like(vec)
            out[:-1] -= df
            out[1:] += df
            return out
        acc = -invM * apply_K(u)
        ts = np.empty(nsteps + 1); xs = np.empty(nsteps + 1)
        for s in range(nsteps + 1):
            w = dx_dual * (u.real ** 2 + u.imag ** 2 + (v.real ** 2 + v.imag ** 2) / (om0 * om0))
            ts[s] = s * dt
            xs[s] = float(np.sum(w * xg) / np.sum(w))
            if s < nsteps:
                u = u + dt * v + 0.5 * dt * dt * acc
                acc2 = -invM * apply_K(u)
                v = v + 0.5 * dt * (acc + acc2)
                acc = acc2
        return float(np.interp(+4.0, xs, ts) - np.interp(-4.0, xs, ts))

    t_flat = prop_1d(x0_grid, np.ones(N), 0.0)
    t_konly = prop_1d(x0_grid, K_prof, 0.0)
    t_box_full = prop_1d(x_box, K_prof, 2.0)
    t_open_full = prop_1d(x_open, K_prof, 2.0)
    dk = t_konly - t_flat
    return {
        "fixed_box_shap_ratio": float((t_box_full - t_flat) / dk),
        "open_breathing_shap_ratio": float((t_open_full - t_flat) / dk),
    }


def run_old_alternating_solver_on_vac(
    pts_vac: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray, V0_site: float,
    c_amps: List[Tuple[Tuple[float, float, float], float]], K_inf: float,
    alpha_mech: float = ALPHA_MECH, lam_q: float = LAM_QUAL,
) -> np.ndarray:
    """Reproduce EXP-LP-113's alternating fixed-K solver (using unstabilized cell energy or
    fixed-u mechanical relaxation without implicit adjoint force) on the EXACT same starting mesh
    for direct head-to-head stationarity & energy comparison on Block 0."""
    pts_cur = pts_vac.copy()
    N = len(pts_cur)
    c_reg = 6.0 * math.sqrt(2.0)
    for _ in range(2):
        sim, vol, grads, _, _ = triangulate_3d(pts_cur)
        src = build_conserved_source(pts_cur, mask_int, V0_site, c_amps)
        u_c, _ = solve_diffusive_flux_clr_on_mesh(pts_cur, sim, vol, grads, mask_int, int_idx, V0_site, src, K_inf=K_inf)
        krel = np.exp(u_c)
        def fg_alt(x_flat):
            pts_c = pts_cur.copy()
            pts_c[int_idx] = x_flat.reshape(-1, 3)
            p0 = pts_c[sim[:, 0]]
            d1, d2, d3 = pts_c[sim[:, 1]] - p0, pts_c[sim[:, 2]] - p0, pts_c[sim[:, 3]] - p0
            c23 = np.cross(d2, d3)
            det = np.einsum("ij,ij->i", d1, c23)
            vt = det / 6.0
            if np.any(vt <= 1e-6):
                return 1e12, np.zeros_like(x_flat)
            c31, c12 = np.cross(d3, d1), np.cross(d1, d2)
            inv_det = 1.0 / det[:, None]
            g1, g2, g3 = c23 * inv_det, c31 * inv_det, c12 * inv_det
            gr = np.stack([-(g1 + g2 + g3), g1, g2, g3], axis=1)
            dV_dx = vt[:, None, None] * gr
            v4 = 0.25 * vt
            V_s = (np.bincount(sim[:, 0], weights=v4, minlength=N) + np.bincount(sim[:, 1], weights=v4, minlength=N)
                   + np.bincount(sim[:, 2], weights=v4, minlength=N) + np.bincount(sim[:, 3], weights=v4, minlength=N))
            rv = V0_site / V_s
            e_cell = V0_site * (0.6 * krel * (rv ** (5.0 / 3.0)) - rv + 0.4 * np.exp(-1.5 * u_c))
            E_t = alpha_mech * float(np.sum(e_cell[int_idx]))
            dE_dV = np.zeros(N); dE_dV[int_idx] = (rv[int_idx] ** 2.0) - krel[int_idx] * (rv[int_idx] ** (8.0 / 3.0))
            tet_dE = 0.25 * alpha_mech * (dE_dV[sim[:, 0]] + dE_dV[sim[:, 1]] + dE_dV[sim[:, 2]] + dE_dV[sim[:, 3]])
            gx = np.zeros_like(pts_c)
            for k in range(4):
                gx[:, 0] += np.bincount(sim[:, k], weights=tet_dE * dV_dx[:, k, 0], minlength=N)
                gx[:, 1] += np.bincount(sim[:, k], weights=tet_dE * dV_dx[:, k, 1], minlength=N)
                gx[:, 2] += np.bincount(sim[:, k], weights=tet_dE * dV_dx[:, k, 2], minlength=N)
            e01, e02, e03 = pts_c[sim[:, 1]]-pts_c[sim[:, 0]], pts_c[sim[:, 2]]-pts_c[sim[:, 0]], pts_c[sim[:, 3]]-pts_c[sim[:, 0]]
            e12, e13, e23 = pts_c[sim[:, 2]]-pts_c[sim[:, 1]], pts_c[sim[:, 3]]-pts_c[sim[:, 1]], pts_c[sim[:, 3]]-pts_c[sim[:, 2]]
            S2 = (np.sum(e01**2,1)+np.sum(e02**2,1)+np.sum(e03**2,1)+np.sum(e12**2,1)+np.sum(e13**2,1)+np.sum(e23**2,1))/6.0
            R = (S2 ** 1.5) / (c_reg * vt)
            E_t += alpha_mech * float(lam_q * V0_site * np.sum((R - 1.0) ** 2))
            dQ_dR = 2.0 * alpha_mech * lam_q * V0_site * (R - 1.0)
            c_V = dQ_dR * (-R / vt); c_S = dQ_dR * (0.5 * R / S2)
            x_sum = pts_c[sim[:, 0]] + pts_c[sim[:, 1]] + pts_c[sim[:, 2]] + pts_c[sim[:, 3]]
            for k in range(4):
                gq = c_V[:, None] * dV_dx[:, k, :] + c_S[:, None] * (4.0 * pts_c[sim[:, k]] - x_sum)
                gx[:, 0] += np.bincount(sim[:, k], weights=gq[:, 0], minlength=N)
                gx[:, 1] += np.bincount(sim[:, k], weights=gq[:, 1], minlength=N)
                gx[:, 2] += np.bincount(sim[:, k], weights=gq[:, 2], minlength=N)
            return E_t, gx[int_idx].ravel()
        res = minimize(fg_alt, pts_cur[int_idx].ravel(), jac=True, method="L-BFGS-B", options={"maxiter": 60, "ftol": 1e-13, "gtol": 1e-7})
        pts_cur[int_idx] = res.x.reshape(-1, 3)
    return pts_cur


# ==============================================================================================
# PER-BLOCK WORKER (DETERMINISTIC, ISOLATED, SINGLE-THREADED BLAS)
# ==============================================================================================

def run_single_block_worker(job: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

    b = int(job["block"])
    ns = int(job["namespace"])
    lib = load_c_lib(job["so_path"])
    out_b = np.zeros(5, dtype=np.float64)

    # 1. Live 3D XY CliffordCLR Thermal Bath (Warm vs Stiff + Executed Frozen-Bath Null)
    def run_bath(beta: float, living: int, K_init: float, n_w: int, n_m: int, key: Tuple[int, int]) -> Tuple[float, float, float, float]:
        lib.run_3d_xy_clr_bath(
            BATH_L, beta, living, K_init, BATH_DT_K, BATH_R_E,
            n_w, n_m, BATH_SWEEPS_PER_EP, key[0], key[1],
            out_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        return float(out_b[0]), float(out_b[1]), float(out_b[2]), float(out_b[4])

    kw_m, kw_h1, kw_h2, kw_dK = run_bath(BATH_BETA_WARM, 1, BATH_K_INIT, BATH_WARM_EP, BATH_MEAS_EP, job["k_bath_w"])
    ks_m, ks_h1, ks_h2, ks_dK = run_bath(BATH_BETA_STIFF, 1, BATH_K_INIT, BATH_WARM_EP, BATH_MEAS_EP, job["k_bath_s"])
    kfw_m, _, _, _ = run_bath(BATH_BETA_WARM, 0, ks_m, 100, 60, job["k_bath_fw"])
    kfs_m, _, _, _ = run_bath(BATH_BETA_STIFF, 0, ks_m, 100, 60, job["k_bath_fs"])
    _, _, seff_w = clr_dgap_and_Seff(kw_m)
    _, _, seff_s = clr_dgap_and_Seff(ks_m)
    _, _, seff_fw = clr_dgap_and_Seff(kfw_m)
    _, _, seff_fs = clr_dgap_and_Seff(kfs_m)
    a_flux_liv = seff_s / seff_w
    a_flux_froz = seff_fs / seff_fw

    # 2. Build unstructured 3D fluid mesh & equilibrate Rigid-Wall and Free-Breathing vacuums
    rng_m = philox_numpy_rng(ns, job["k_mesh"][0], job["k_mesh"][1])
    pts_init, mask_int, int_idx, bdy_idx, _, V0_site = build_initial_3d_fluid(rng_m)
    N = len(pts_init)
    dt_s = WP_DT / math.sqrt(ks_m)
    dt_w = WP_DT / math.sqrt(kw_m)
    dt_fw = WP_DT / math.sqrt(kfw_m)

    vac_f = solve_joint_equilibrium(lib, pts_init, mask_int, int_idx, bdy_idx, V0_site, [], ks_m, ALPHA_MECH, LAM_QUAL, False, OPT_VAC_MAXITER, 1)
    vac_b = solve_joint_equilibrium(lib, pts_init, mask_int, int_idx, bdy_idx, V0_site, [], ks_m, ALPHA_MECH, LAM_QUAL, True, OPT_VAC_MAXITER, 1)

    # 3. Single-body joint equilibria (+A and -A for Rigid-Wall and Free-Breathing)
    on_f = solve_joint_equilibrium(lib, vac_f["pts"], mask_int, int_idx, bdy_idx, V0_site, [((0.0, 0.0, 0.0), +SRC_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, False, OPT_ON_MAXITER, OPT_N_RETRI)
    an_f = solve_joint_equilibrium(lib, vac_f["pts"], mask_int, int_idx, bdy_idx, V0_site, [((0.0, 0.0, 0.0), -SRC_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, False, OPT_ON_MAXITER, OPT_N_RETRI)
    on_b = solve_joint_equilibrium(lib, vac_b["pts"], mask_int, int_idx, bdy_idx, V0_site, [((0.0, 0.0, 0.0), +SRC_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, OPT_N_RETRI)
    an_b = solve_joint_equilibrium(lib, vac_b["pts"], mask_int, int_idx, bdy_idx, V0_site, [((0.0, 0.0, 0.0), -SRC_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, OPT_N_RETRI)

    gm_f = measure_gamma_mesh(on_f["pts"], mask_int, on_f["u"], on_f["V"], vac_f["V"])
    gm_b = measure_gamma_mesh(on_b["pts"], mask_int, on_b["u"], on_b["V"], vac_b["V"])
    r2_u = fit_1r_r2(on_b["pts"], mask_int, on_b["u"])
    r2_psi = fit_1r_r2(on_b["pts"], mask_int, (1.0 / 3.0) * np.log(on_b["V"] / vac_b["V"]))
    r_f = np.linalg.norm(vac_f["pts"], axis=1)
    r_b = np.linalg.norm(vac_b["pts"], axis=1)
    m_ext_f = mask_int & (r_f >= 5.5) & (r_f <= 8.0)
    m_ext_b = mask_int & (r_b >= 5.5) & (r_b <= 8.0)
    psi_ext_f = float(np.mean((1.0 / 3.0) * np.log(on_f["V"][m_ext_f] / vac_f["V"][m_ext_f])))
    psi_ext_b = float(np.mean((1.0 / 3.0) * np.log(on_b["V"][m_ext_b] / vac_b["V"][m_ext_b])))
    fd_dir_1b, fd_curv_1b = central_fd_stationarity(on_b, vac_b["pts"], int_idx, bdy_idx, True)

    # 4. H3 — Complete 2x2x2 Separated Shapiro Decomposition (Boundary x Wave Dynamics x Centroid Readout)
    # Evaluates BOTH site-count ('site_ro') and volume-weighted ('vol_ro') centroids on each IDENTICAL
    # wavepacket trajectory (with matched K-only denominators per readout!), isolating wave-operator
    # inertia dynamics from readout weighting cleanly!
    def eval_shapiro_pair(vac_st: Dict[str, Any], on_st: Dict[str, Any], an_st: Dict[str, Any]) -> Dict[str, Dict[str, float]]:
        K_vec = np.full(N, ks_m, dtype=np.float64)
        sim_v, vol_v, grads_v, _, _ = triangulate_3d(vac_st["pts"])
        src_p = build_conserved_source(vac_st["pts"], mask_int, V0_site, [((0.0, 0.0, 0.0), +SRC_PHYS_AMP)])
        src_m = build_conserved_source(vac_st["pts"], mask_int, V0_site, [((0.0, 0.0, 0.0), -SRC_PHYS_AMP)])
        uk_p, _ = solve_diffusive_flux_clr_on_mesh(vac_st["pts"], sim_v, vol_v, grads_v, mask_int, int_idx, V0_site, src_p, K_inf=ks_m)
        uk_m, _ = solve_diffusive_flux_clr_on_mesh(vac_st["pts"], sim_v, vol_v, grads_v, mask_int, int_idx, V0_site, src_m, K_inf=ks_m)
        out: Dict[str, Dict[str, float]] = {}
        for dyn in ["site", "euler"]:
            K0, im0, V0_w = build_wave_ops(vac_st["pts"], K_vec, V0_site, dyn)
            Kp, imp, _ = build_wave_ops(vac_st["pts"], ks_m * np.exp(uk_p), V0_site, dyn)
            Km, imm, _ = build_wave_ops(vac_st["pts"], ks_m * np.exp(uk_m), V0_site, dyn)
            K1, im1, V1_w = build_wave_ops(on_st["pts"], ks_m * np.exp(on_st["u"]), V0_site, dyn)
            Ka, ima, Va_w = build_wave_ops(an_st["pts"], ks_m * np.exp(an_st["u"]), V0_site, dyn)
            om0 = measure_om0(vac_st["pts"], K0, im0)
            r0 = propagate_packet_dual_readout(vac_st["pts"], K0, im0, om0, V0_w, dt=dt_s)
            rp = propagate_packet_dual_readout(vac_st["pts"], Kp, imp, om0, V0_w, dt=dt_s)
            rm = propagate_packet_dual_readout(vac_st["pts"], Km, imm, om0, V0_w, dt=dt_s)
            r1 = propagate_packet_dual_readout(on_st["pts"], K1, im1, om0, V1_w, dt=dt_s)
            ra = propagate_packet_dual_readout(an_st["pts"], Ka, ima, om0, Va_w, dt=dt_s)
            for ro in ["site", "vol"]:
                t0_, th0, x0_0 = r0[ro]
                tp_, thp, _ = rp[ro]
                tm_, thm, _ = rm[ro]
                t1_, th1, x0_1 = r1[ro]
                ta_, tha, _ = ra[ro]
                dk_th_lin = 0.5 * ((thp - th0) - (thm - th0))
                dk_sh_lin = 0.5 * ((tp_ - t0_) - (tm_ - t0_))
                d1_th, da_th = th1 - th0, tha - th0
                d1_sh, da_sh = t1_ - t0_, ta_ - t0_
                out[f"{dyn}_dyn_{ro}_ro"] = {
                    "t0": float(t0_),
                    "d1_th": float(d1_th), "d1_sh": float(d1_sh),
                    "dk_th_lin": float(dk_th_lin), "dk_sh_lin": float(dk_sh_lin),
                    "raw_bend": float(d1_th / (thp - th0)),
                    "odd_bend": float(0.5 * (d1_th - da_th) / dk_th_lin),
                    "raw_shap": float(d1_sh / (tp_ - t0_)),
                    "raw_shap_over_linK": float(d1_sh / dk_sh_lin),
                    "odd_shap": float(0.5 * (d1_sh - da_sh) / dk_sh_lin),
                    "anti_bend": float(da_th / d1_th),
                    "anti_shap": float(da_sh / d1_sh),
                    "xs0_bias": float(x0_1 - x0_0),
                    "om0": float(om0),
                }
        return out

    opt_f = eval_shapiro_pair(vac_f, on_f, an_f)
    opt_b = eval_shapiro_pair(vac_b, on_b, an_b)

    # 5. H2 — Matched-Connectivity Anisotropic Radial HOP Diagnosis & Prescribed Isotropic-Covariance Cure
    # Explicitly separates interior bulk edge flips (~0.00%) from outer-wall boundary-to-boundary flips,
    # and matches edge connectivity (eu_v) identically between raw radially-strained HOP and the prescribed
    # isotropic-fluid edge-covariance intervention on the paired vacuum graph!
    eu_v = edge_set(vac_b["sim"])
    eu_on = edge_set(on_b["sim"])
    sv_set = set(map(tuple, eu_v.tolist()))
    son_set = set(map(tuple, eu_on.tolist()))
    sym_diff = sv_set.symmetric_difference(son_set)
    n_int_flips = sum(1 for (u_e, v_e) in sym_diff if (mask_int[u_e] or mask_int[v_e]))
    n_bdy_flips = len(sym_diff) - n_int_flips
    n_int_edges_v = sum(1 for (u_e, v_e) in sv_set if (mask_int[u_e] or mask_int[v_e]))
    n_bdy_edges_v = len(sv_set) - n_int_edges_v
    total_edge_flip_frac = len(sym_diff) / (2.0 * max(len(sv_set), 1))
    interior_edge_flip_frac = n_int_flips / (2.0 * max(n_int_edges_v, 1))
    boundary_edge_flip_frac = n_bdy_flips / (2.0 * max(n_bdy_edges_v, 1))

    sh_m = mask_int & (r_b >= 2.0) & (r_b <= 4.5)
    srr_v, stt_v = shell_edge_cov_on_mask(vac_b["pts"], eu_v, sh_m)
    srr_o, stt_o = shell_edge_cov_on_mask(on_b["pts"], eu_v, sh_m)
    dS_rr = float(np.mean((srr_o - srr_v) / srr_v))
    dS_tt = float(np.mean((stt_o - stt_v) / stt_v))
    psi_sh = float(np.mean((1.0 / 3.0) * np.log(on_b["V"][sh_m] / vac_b["V"][sh_m])))

    # Matched-connectivity raw HOP (eu_v on on_b["pts"]) vs. prescribed isotropic-fluid covariance HOP
    # (eu_v on vac_b["pts"] with K_e^iso = K_e (V_on/V_vac)^{2/3}) + evolved-connectivity diagnostic!
    K_vec_s = np.full(N, ks_m, dtype=np.float64)
    sim_vb, vol_vb, grads_vb, _, _ = triangulate_3d(vac_b["pts"])
    src_p_b = build_conserved_source(vac_b["pts"], mask_int, V0_site, [((0.0, 0.0, 0.0), +SRC_PHYS_AMP)])
    uk_p_b, _ = solve_diffusive_flux_clr_on_mesh(vac_b["pts"], sim_vb, vol_vb, grads_vb, mask_int, int_idx, V0_site, src_p_b, K_inf=ks_m)
    K_kp_s = ks_m * np.exp(uk_p_b)
    K_on_s = ks_m * np.exp(on_b["u"])
    eu0, ev0 = eu_v[:, 0], eu_v[:, 1]
    eur, evr = eu_on[:, 0], eu_on[:, 1]
    Kh_v, imh_v = build_hop_op(vac_b["pts"], eu_v, 0.5 * (K_vec_s[eu0] + K_vec_s[ev0]))
    Kh_k, imh_k = build_hop_op(vac_b["pts"], eu_v, 0.5 * (K_kp_s[eu0] + K_kp_s[ev0]))
    Kh_raw_matched, imh_raw_matched = build_hop_op(on_b["pts"], eu_v, 0.5 * (K_on_s[eu0] + K_on_s[ev0]))
    Kh_raw_evol, imh_raw_evol = build_hop_op(on_b["pts"], eu_on, 0.5 * (K_on_s[eur] + K_on_s[evr]))
    vfac_e = (0.5 * (on_b["V"][eu0] + on_b["V"][ev0]) / (0.5 * (vac_b["V"][eu0] + vac_b["V"][ev0]))) ** (2.0 / 3.0)
    Ke_iso = 0.5 * (K_on_s[eu0] + K_on_s[ev0]) * vfac_e
    Kh_iso, imh_iso = build_hop_op(vac_b["pts"], eu_v, Ke_iso)
    # Direct verification that prescribed isotropic-fluid weighted covariance gives dS_rr_iso == dS_tt_iso ~ 2*psi_sh!
    srr_i, stt_i = shell_edge_cov_on_mask(vac_b["pts"], eu_v, sh_m, edge_weights=vfac_e)
    dS_rr_iso = float(np.mean((srr_i - srr_v) / srr_v))
    dS_tt_iso = float(np.mean((stt_i - stt_v) / stt_v))

    om0_fem_b = opt_b["site_dyn_site_ro"]["om0"]
    om0_hop = measure_om0(vac_b["pts"], Kh_v, imh_v)
    dt_hop = dt_s / (om0_hop / om0_fem_b)
    ns_hop = int(round(WP_NSTEPS * 1.08))
    t0_h, th0_h, _ = propagate_packet(vac_b["pts"], Kh_v, imh_v, om0_hop, None, dt=dt_hop, nsteps=ns_hop)
    tk_h, thk_h, _ = propagate_packet(vac_b["pts"], Kh_k, imh_k, om0_hop, None, dt=dt_hop, nsteps=ns_hop)
    trm_h, thrm_h, _ = propagate_packet(on_b["pts"], Kh_raw_matched, imh_raw_matched, om0_hop, None, dt=dt_hop, nsteps=ns_hop)
    tre_h, thre_h, _ = propagate_packet(on_b["pts"], Kh_raw_evol, imh_raw_evol, om0_hop, None, dt=dt_hop, nsteps=ns_hop)
    ti_h, thi_h, _ = propagate_packet(vac_b["pts"], Kh_iso, imh_iso, om0_hop, None, dt=dt_hop, nsteps=ns_hop)
    raw_hop_matched_bend = float((thrm_h - th0_h) / (thk_h - th0_h))
    raw_hop_matched_shap = float((trm_h - t0_h) / (tk_h - t0_h))
    raw_hop_evolved_bend = float((thre_h - th0_h) / (thk_h - th0_h))
    raw_hop_evolved_shap = float((tre_h - t0_h) / (tk_h - t0_h))
    iso_hop_bend = float((thi_h - th0_h) / (thk_h - th0_h))
    iso_hop_shap = float((ti_h - t0_h) / (tk_h - t0_h))

    # 6. H1 — Two-Body Complete 6-State Joint Variational Binding (Rigid-Wall No-Go vs. Free-Breathing Cure)
    cA = (-0.5 * TWOBODY_SEP, 0.0, 0.0)
    cB = (+0.5 * TWOBODY_SEP, 0.0, 0.0)
    tb_out: Dict[str, Dict[str, float]] = {}
    tb_inv = 0
    for tag, vac_st, br in [("rigid", vac_f, False), ("breath", vac_b, True)]:
        sA = solve_joint_equilibrium(lib, vac_st["pts"], mask_int, int_idx, bdy_idx, V0_site, [(cA, TWOBODY_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, br, OPT_ON_MAXITER, 1)
        sB = solve_joint_equilibrium(lib, vac_st["pts"], mask_int, int_idx, bdy_idx, V0_site, [(cB, TWOBODY_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, br, OPT_ON_MAXITER, 1)
        smB = solve_joint_equilibrium(lib, vac_st["pts"], mask_int, int_idx, bdy_idx, V0_site, [(cB, -TWOBODY_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, br, OPT_ON_MAXITER, 1)
        sAB = solve_joint_equilibrium(lib, vac_st["pts"], mask_int, int_idx, bdy_idx, V0_site, [(cA, TWOBODY_PHYS_AMP), (cB, TWOBODY_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, br, OPT_ON_MAXITER, 1)
        sAmB = solve_joint_equilibrium(lib, vac_st["pts"], mask_int, int_idx, bdy_idx, V0_site, [(cA, TWOBODY_PHYS_AMP), (cB, -TWOBODY_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, br, OPT_ON_MAXITER, 1)
        tb_inv += sA["inversions"] + sB["inversions"] + smB["inversions"] + sAB["inversions"] + sAmB["inversions"]

        def dE(st: Dict[str, Any]) -> Tuple[float, float, float, float]:
            return st["E"] - vac_st["E"], st["F"], st["C"] - vac_st["C"], st["Q"] - vac_st["Q"]

        eA, fA, cA_, qA = dE(sA); eB, fB, cB_, qB = dE(sB); emB, fmB, cmB, qmB = dE(smB)
        eAB, fAB, cAB, qAB = dE(sAB); eAmB, fAmB, cAmB, qAmB = dE(sAmB)
        eb_tot_AB = eAB - eA - eB
        eb_f_AB, eb_c_AB, eb_q_AB = fAB - fA - fB, cAB - cA_ - cB_, qAB - qA - qB
        eb_tot_AmB = eAmB - eA - emB
        eb_f_AmB, eb_c_AmB, eb_q_AmB = fAmB - fA - fmB, cAmB - cA_ - cmB, qAmB - qA - qmB
        decomp_err = max(
            abs(eb_tot_AB - (eb_f_AB + eb_c_AB + eb_q_AB)),
            abs(eb_tot_AmB - (eb_f_AmB + eb_c_AmB + eb_q_AmB)),
        )
        fd_ab, curv_ab = central_fd_stationarity(sAB, vac_st["pts"], int_idx, bdy_idx, br)
        m_mid = mask_int & (np.linalg.norm(vac_st["pts"], axis=1) < 1.5)
        dlnV_mid_A = float(np.mean(np.log(sA["V"][m_mid] / vac_st["V"][m_mid])))
        dlnV_mid_AB = float(np.mean(np.log(sAB["V"][m_mid] / vac_st["V"][m_mid])))
        dlnV_mid_AmB = float(np.mean(np.log(sAmB["V"][m_mid] / vac_st["V"][m_mid])))
        hull_vol_rel_err_AB = abs(float(np.sum(sAB["V"]) - np.sum(vac_st["V"]))) / float(np.sum(vac_st["V"]))
        dV_int_AB = float(np.sum(sAB["V"][int_idx]) - np.sum(vac_st["V"][int_idx]))
        tb_out[tag] = {
            "E_bind_tot_AB": float(eb_tot_AB), "E_bind_field_AB": float(eb_f_AB),
            "E_bind_cell_AB": float(eb_c_AB), "E_bind_qual_AB": float(eb_q_AB),
            "E_bind_tot_AmB": float(eb_tot_AmB), "E_bind_field_AmB": float(eb_f_AmB),
            "E_bind_cell_AmB": float(eb_c_AmB), "E_bind_qual_AmB": float(eb_q_AmB),
            "decomp_err": float(decomp_err),
            "max_g_inf": float(max(vac_st["g_inf"], sA["g_inf"], sB["g_inf"], smB["g_inf"], sAB["g_inf"], sAmB["g_inf"])),
            "fd_dir_AB": float(fd_ab), "fd_curv_AB": float(curv_ab),
            "s_box_AB": float(sAB["s_box"]),
            "hull_vol_rel_err_AB": float(hull_vol_rel_err_AB),
            "dV_int_AB": float(dV_int_AB),
            "post_flip_AB": float(sAB["post_polish_flip_frac"]),
            "dlnV_mid_A": dlnV_mid_A, "dlnV_mid_AB": dlnV_mid_AB, "dlnV_mid_AmB": dlnV_mid_AmB,
        }

    # 7. H4 — Intrinsic Fixed-Mass Living Thermal Bath Modulation on Joint-Equilibrium Breathing Graph (Eulerian)
    K_warm_vec = np.full(N, kw_m, dtype=np.float64)
    K_fw_vec = np.full(N, kfw_m, dtype=np.float64)
    Ke_vw, ime_vw, V_vw = build_wave_ops(vac_b["pts"], K_warm_vec, V0_site, "euler")
    om0_e_w = measure_om0(vac_b["pts"], Ke_vw, ime_vw)
    t0_ew, th0_ew, _ = propagate_packet(vac_b["pts"], Ke_vw, ime_vw, om0_e_w, V_vw, dt=dt_w)
    on_bw = solve_joint_equilibrium(lib, vac_b["pts"], mask_int, int_idx, bdy_idx, V0_site, [((0.0, 0.0, 0.0), +SRC_PHYS_AMP)], kw_m, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, OPT_N_RETRI)
    gm_bw = measure_gamma_mesh(on_bw["pts"], mask_int, on_bw["u"], on_bw["V"], vac_b["V"])
    Ke_bw, ime_bw, V_bw = build_wave_ops(on_bw["pts"], kw_m * np.exp(on_bw["u"]), V0_site, "euler")
    t1_ew, th1_ew, _ = propagate_packet(on_bw["pts"], Ke_bw, ime_bw, om0_e_w, V_bw, dt=dt_w)

    # Executed Frozen-Bath Warm (literally runs full joint breathing optimization at K_inf = kfw_m!)
    Ke_vfw, ime_vfw, V_vfw = build_wave_ops(vac_b["pts"], K_fw_vec, V0_site, "euler")
    om0_e_fw = measure_om0(vac_b["pts"], Ke_vfw, ime_vfw)
    t0_efw, th0_efw, _ = propagate_packet(vac_b["pts"], Ke_vfw, ime_vfw, om0_e_fw, V_vfw, dt=dt_fw)
    on_bfw = solve_joint_equilibrium(lib, vac_b["pts"], mask_int, int_idx, bdy_idx, V0_site, [((0.0, 0.0, 0.0), +SRC_PHYS_AMP)], kfw_m, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, OPT_N_RETRI)
    Ke_bfw, ime_bfw, V_bfw = build_wave_ops(on_bfw["pts"], kfw_m * np.exp(on_bfw["u"]), V0_site, "euler")
    t1_efw, th1_efw, _ = propagate_packet(on_bfw["pts"], Ke_bfw, ime_bfw, om0_e_fw, V_bfw, dt=dt_fw)

    be_ref = opt_b["euler_dyn_vol_ro"]
    shap_frac_stiff = be_ref["d1_sh"] / be_ref["t0"]
    warm_over_stiff_bend = float((th1_ew - th0_ew) / be_ref["d1_th"])
    warm_over_stiff_shap = float(((t1_ew - t0_ew) / t0_ew) / shap_frac_stiff)
    froz_warm_over_stiff_bend = float((th1_efw - th0_efw) / be_ref["d1_th"])
    froz_warm_over_stiff_shap = float(((t1_efw - t0_efw) / t0_efw) / shap_frac_stiff)

    tot_inv = (
        vac_f["inversions"] + vac_b["inversions"] + on_f["inversions"] + an_f["inversions"]
        + on_b["inversions"] + an_b["inversions"] + on_bw["inversions"] + on_bfw["inversions"] + tb_inv
    )

    res: Dict[str, Any] = {
        "block": b,
        "bath": {
            "K_warm": kw_m, "K_warm_drift": abs(kw_h2 - kw_h1) / kw_m,
            "K_stiff": ks_m, "K_stiff_drift": abs(ks_h2 - ks_h1) / ks_m,
            "dK_abs_warm": kw_dK, "dK_abs_stiff": ks_dK,
            "A_flux_liv": a_flux_liv, "A_flux_froz": a_flux_froz,
        },
        "single_body": {
            "vac_fixed_g_inf": vac_f["g_inf"],
            "vac_breath_g_inf": vac_b["g_inf"],
            "g_mesh_fixed": gm_f,
            "g_mesh_breath": gm_b,
            "s_box_breath": on_b["s_box"],
            "r2_1r_u": r2_u,
            "r2_1r_psi_breath": r2_psi,
            "psi_ext_fixed": psi_ext_f,
            "psi_ext_breath": psi_ext_b,
            "rel_rarefaction_fixed_minus_breath": float(psi_ext_f - psi_ext_b),
            "g_inf_breath": on_b["g_inf"],
            "fd_dir_1b": fd_dir_1b,
            "fd_curv_1b": fd_curv_1b,
            "post_flip_1b": on_b["post_polish_flip_frac"],
        },
        "twobody": tb_out,
        "hop": {
            "total_edge_flip_frac": float(total_edge_flip_frac),
            "interior_edge_flip_frac": float(interior_edge_flip_frac),
            "boundary_edge_flip_frac": float(boundary_edge_flip_frac),
            "n_interior_flips": int(n_int_flips),
            "n_boundary_flips": int(n_bdy_flips),
            "psi_shell": float(psi_sh),
            "pred_3psi": float(3.0 * psi_sh),
            "pred_2psi": float(2.0 * psi_sh),
            "dS_rr": dS_rr,
            "dS_tt": dS_tt,
            "dS_tt_over_3psi": float(dS_tt / (3.0 * psi_sh)),
            "abs_dS_rr_over_dS_tt": float(abs(dS_rr) / max(abs(dS_tt), 1e-12)),
            "dS_rr_iso": dS_rr_iso,
            "dS_tt_iso": dS_tt_iso,
            "raw_hop_matched_conn_bend": raw_hop_matched_bend,
            "raw_hop_matched_conn_shap": raw_hop_matched_shap,
            "raw_hop_evolved_conn_bend": raw_hop_evolved_bend,
            "raw_hop_evolved_conn_shap": raw_hop_evolved_shap,
            "outer_wall_conn_bend_delta": float(raw_hop_evolved_bend - raw_hop_matched_bend),
            "iso_fluid_cov_hop_bend": iso_hop_bend,
            "iso_fluid_cov_hop_shap": iso_hop_shap,
            "iso_arm_scope": "prescribed_isotropic_fluid_edge_covariance_on_paired_vacuum_graph",
        },
        "shapiro_factorial": {
            "rigid_site_dyn_site_ro": opt_f["site_dyn_site_ro"],
            "rigid_site_dyn_vol_ro": opt_f["site_dyn_vol_ro"],
            "rigid_euler_dyn_site_ro": opt_f["euler_dyn_site_ro"],
            "rigid_euler_dyn_vol_ro": opt_f["euler_dyn_vol_ro"],
            "breath_site_dyn_site_ro": opt_b["site_dyn_site_ro"],
            "breath_site_dyn_vol_ro": opt_b["site_dyn_vol_ro"],
            "breath_euler_dyn_site_ro": opt_b["euler_dyn_site_ro"],
            "breath_euler_dyn_vol_ro": opt_b["euler_dyn_vol_ro"],
        },
        "thermal": {
            "g_mesh_warm": gm_bw,
            "gamma_warm_over_stiff": float(gm_bw / gm_b),
            "warm_over_stiff_bend": warm_over_stiff_bend,
            "warm_over_stiff_shap": warm_over_stiff_shap,
            "froz_warm_over_stiff_bend": froz_warm_over_stiff_bend,
            "froz_warm_over_stiff_shap": froz_warm_over_stiff_shap,
        },
        "total_inversions": int(tot_inv),
    }

    # Block 0 deterministic controls:
    # (1) Direct C99 analytical-vs-FD gradient verification (6 interior coords + z_s breathing + random dir)
    # (2) Direct comparison vs EXP-LP-113 alternating solver on the exact same vac_b (energy & FD stationarity!)
    # (3) O(A^2) half-amplitude midpoint law verification (A/2 with linear K-only denominator!)
    # (4) 1D open-vs-box Shapiro verification + dt/2 convergence + uniform isotropic HOP s^2 law
    if b == 0:
        # (1) C99 Analytical-vs-FD gradient verification at perturbed non-stationary state
        rng_g = philox_numpy_rng(ns, job["k_ctrl"][0], job["k_ctrl"][1])
        x_test = on_b["x"].copy()
        x_test[:-1] += rng_g.uniform(-0.01, 0.01, size=len(x_test) - 1)
        x_test[-1] += 0.03
        _, g_ana = on_b["fg"](x_test)
        eps_g = 5e-6
        idxs = [0, 1, 2, 3 * (len(int_idx) // 2), 3 * (len(int_idx) // 2) + 1, 3 * (len(int_idx) // 2) + 2, len(x_test) - 1]
        grad_rels = []
        z_s_rel = 0.0
        for idx in idxs:
            xp = x_test.copy(); xp[idx] += eps_g
            xm = x_test.copy(); xm[idx] -= eps_g
            Ep, _ = on_b["fg"](xp); Em, _ = on_b["fg"](xm)
            g_fd = (Ep - Em) / (2.0 * eps_g)
            rel = abs(float(g_ana[idx]) - g_fd) / max(abs(g_fd), 1e-4)
            grad_rels.append(rel)
            if idx == len(x_test) - 1:
                z_s_rel = rel
        rdir = rng_g.standard_normal(len(x_test)); rdir /= np.linalg.norm(rdir)
        Ep_r, _ = on_b["fg"](x_test + eps_g * rdir); Em_r, _ = on_b["fg"](x_test - eps_g * rdir)
        g_fd_r = (Ep_r - Em_r) / (2.0 * eps_g)
        g_ana_r = float(np.dot(g_ana, rdir))
        rand_dir_rel = abs(g_ana_r - g_fd_r) / max(abs(g_fd_r), 1e-4)

        # (2) Head-to-head comparison vs EXP-LP-113 alternating fixed-K solver on exact same vac_f
        pts_alt = run_old_alternating_solver_on_vac(vac_f["pts"], mask_int, int_idx, V0_site, [((0.0, 0.0, 0.0), +SRC_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL)
        E_alt, g_alt = on_f["fg"](pts_alt[int_idx].ravel())
        d_alt = (pts_alt[int_idx] - vac_f["pts"][int_idx]).ravel()
        dh_alt = d_alt / np.linalg.norm(d_alt)
        Ep_a, _ = on_f["fg"](pts_alt[int_idx].ravel() + 1e-4 * dh_alt)
        Em_a, _ = on_f["fg"](pts_alt[int_idx].ravel() - 1e-4 * dh_alt)
        fd_dir_alt = (Ep_a - Em_a) / 2e-4
        fd_dir_joint_f, fd_curv_joint_f = central_fd_stationarity(on_f, vac_f["pts"], int_idx, bdy_idx, False)

        # (3) O(A^2) Half-Amplitude Midpoint Law on BREATH-EULER-VOL (using finite-amplitude odd K-only denominator!)
        hf_b = solve_joint_equilibrium(lib, vac_b["pts"], mask_int, int_idx, bdy_idx, V0_site, [((0.0, 0.0, 0.0), +0.5 * SRC_PHYS_AMP)], ks_m, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, OPT_N_RETRI)
        Ke_v0, ime_v0, V_v0 = build_wave_ops(vac_b["pts"], K_vec_s, V0_site, "euler")
        om0_eb = be_ref["om0"]
        t0_eb = be_ref["t0"]
        Ke_hf, ime_hf, V_hf = build_wave_ops(hf_b["pts"], ks_m * np.exp(hf_b["u"]), V0_site, "euler")
        thf_eb, _, _ = propagate_packet(hf_b["pts"], Ke_hf, ime_hf, om0_eb, V_hf, dt=dt_s)
        R_A_linK = be_ref["raw_shap_over_linK"]
        R_odd_eb = be_ref["odd_shap"]
        R_half_linK = float((thf_eb - t0_eb) / (0.5 * be_ref["dk_sh_lin"]))
        R_mid_pred = 0.5 * (R_A_linK + R_odd_eb)

        # (4) dt/2 convergence on BREATH-EULER-VOL + 1D open-vs-box Shapiro + uniform isotropic HOP s^2 check
        Ke_1b, ime_1b, V_1b = build_wave_ops(on_b["pts"], ks_m * np.exp(on_b["u"]), V0_site, "euler")
        t0_dt2, th0_dt2, _ = propagate_packet(vac_b["pts"], Ke_v0, ime_v0, om0_eb, V_v0, dt=0.5 * dt_s, nsteps=2 * WP_NSTEPS)
        t1_dt2, th1_dt2, _ = propagate_packet(on_b["pts"], Ke_1b, ime_1b, om0_eb, V_1b, dt=0.5 * dt_s, nsteps=2 * WP_NSTEPS)
        dt2_dth_err = abs((th1_dt2 - th0_dt2) - be_ref["d1_th"]) / max(abs(be_ref["d1_th"]), 1e-12)
        dt2_dsh_err = abs((t1_dt2 - t0_dt2) - be_ref["d1_sh"]) / max(abs(be_ref["d1_sh"]), 1e-12)

        hop_iso_errs = {}
        for s_val in [0.85, 0.92, 1.08]:
            pts_sc = vac_b["pts"] * s_val
            int_sc = (np.abs(pts_sc[:, 0]) < 6.0 * s_val) & (np.abs(pts_sc[:, 1]) < 5.0 * s_val) & (np.abs(pts_sc[:, 2]) < 4.0 * s_val)
            k_lw = 0.20
            pw0 = np.exp(1j * k_lw * vac_b["pts"][:, 0])
            pw1 = np.exp(1j * k_lw * pts_sc[:, 0])
            c2_0 = float(np.real(np.vdot(pw0[int_sc], (imh_v * (Kh_v @ pw0))[int_sc]) / np.vdot(pw0[int_sc], pw0[int_sc]))) / (k_lw ** 2)
            c2_1 = float(np.real(np.vdot(pw1[int_sc], (imh_v * (Kh_v @ pw1))[int_sc]) / np.vdot(pw1[int_sc], pw1[int_sc]))) / (k_lw ** 2)
            hop_iso_errs[f"s_{s_val:.2f}"] = abs((c2_1 / c2_0) - (s_val ** 2)) / (s_val ** 2)

        ctrl_1d = run_1d_open_vs_box_shapiro_control()

        res["controls_b0"] = {
            "max_c99_grad_rel_err": float(max(grad_rels + [rand_dir_rel])),
            "z_s_breathing_grad_rel_err": float(z_s_rel),
            "rand_dir_grad_rel_err": float(rand_dir_rel),
            "alt_vs_joint_fixed": {
                "E_alt": float(E_alt),
                "E_joint": float(on_f["E"]),
                "dE_joint_minus_alt": float(on_f["E"] - E_alt),
                "g_inf_alt": float(np.max(np.abs(g_alt))),
                "g_inf_joint": float(on_f["g_inf"]),
                "fd_dir_alt": float(fd_dir_alt),
                "fd_dir_joint": float(fd_dir_joint_f),
                "fd_curv_joint": float(fd_curv_joint_f),
            },
            "shapiro_midpoint_b0": {
                "R_A_over_linK": float(R_A_linK),
                "R_odd": float(R_odd_eb),
                "R_half_over_linK": float(R_half_linK),
                "R_midpoint_pred": float(R_mid_pred),
                "midpoint_abs_err": float(abs(R_half_linK - R_mid_pred)),
            },
            "shapiro_1d_open_vs_box": ctrl_1d,
            "dt2_dth_rel_err": float(dt2_dth_err),
            "dt2_dsh_rel_err": float(dt2_dsh_err),
            "max_uniform_iso_hop_err": float(max(hop_iso_errs.values())),
            "uniform_iso_hop_errs": hop_iso_errs,
            "half_amp_inversions": int(hf_b["inversions"]),
        }
    return res


# ==============================================================================================
# RESOLUTION STABILITY CHECK (G5: 5,376 -> 8,960 -> 12,672)
# ==============================================================================================

def run_resolution_scaling(lib: ctypes.CDLL, seed_reg: SeedRegistry, K_inf_ref: float = 1.96) -> Dict[str, Any]:
    rows = []
    dt_ref = WP_DT / math.sqrt(K_inf_ref)
    cA, cB = (-0.5 * TWOBODY_SEP, 0.0, 0.0), (+0.5 * TWOBODY_SEP, 0.0, 0.0)
    for tag, (mx, my, mz) in [("coarse", (16, 14, 12)), ("medium", (20, 16, 14)), ("main", (22, 18, 16))]:
        k0, k1 = seed_reg.alloc(5, 0, len(rows))
        rng = philox_numpy_rng(seed_reg.namespace, k0, k1)
        pts0, mask_int, int_idx, bdy_idx, _, V0 = build_initial_3d_fluid(rng, MESH_LX, MESH_LY, MESH_LZ, mx, my, mz)
        vf = solve_joint_equilibrium(lib, pts0, mask_int, int_idx, bdy_idx, V0, [], K_inf_ref, ALPHA_MECH, LAM_QUAL, False, OPT_VAC_MAXITER, 1)
        vb = solve_joint_equilibrium(lib, pts0, mask_int, int_idx, bdy_idx, V0, [], K_inf_ref, ALPHA_MECH, LAM_QUAL, True, OPT_VAC_MAXITER, 1)
        onb = solve_joint_equilibrium(lib, vb["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), +SRC_PHYS_AMP)], K_inf_ref, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, OPT_N_RETRI)
        anb = solve_joint_equilibrium(lib, vb["pts"], mask_int, int_idx, bdy_idx, V0, [((0.0, 0.0, 0.0), -SRC_PHYS_AMP)], K_inf_ref, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, OPT_N_RETRI)
        gm = measure_gamma_mesh(onb["pts"], mask_int, onb["u"], onb["V"], vb["V"])
        fd_1b, curv_1b = central_fd_stationarity(onb, vb["pts"], int_idx, bdy_idx, True)

        # Eulerian breathing odd bending & Shapiro
        sim_v, vol_v, grads_v, _, _ = triangulate_3d(vb["pts"])
        sp = build_conserved_source(vb["pts"], mask_int, V0, [((0.0, 0.0, 0.0), +SRC_PHYS_AMP)])
        sm = build_conserved_source(vb["pts"], mask_int, V0, [((0.0, 0.0, 0.0), -SRC_PHYS_AMP)])
        ukp, _ = solve_diffusive_flux_clr_on_mesh(vb["pts"], sim_v, vol_v, grads_v, mask_int, int_idx, V0, sp, K_inf_ref)
        ukm, _ = solve_diffusive_flux_clr_on_mesh(vb["pts"], sim_v, vol_v, grads_v, mask_int, int_idx, V0, sm, K_inf_ref)
        K0, im0, V0w = build_wave_ops(vb["pts"], np.full(len(pts0), K_inf_ref), V0, "euler")
        Kp, imp, _ = build_wave_ops(vb["pts"], K_inf_ref * np.exp(ukp), V0, "euler")
        Km, imm, _ = build_wave_ops(vb["pts"], K_inf_ref * np.exp(ukm), V0, "euler")
        K1, im1, V1w = build_wave_ops(onb["pts"], K_inf_ref * np.exp(onb["u"]), V0, "euler")
        Ka, ima, Vaw = build_wave_ops(anb["pts"], K_inf_ref * np.exp(anb["u"]), V0, "euler")
        om0 = measure_om0(vb["pts"], K0, im0)
        t0_, th0, _ = propagate_packet(vb["pts"], K0, im0, om0, V0w, dt=dt_ref)
        tp_, thp, _ = propagate_packet(vb["pts"], Kp, imp, om0, V0w, dt=dt_ref)
        tm_, thm, _ = propagate_packet(vb["pts"], Km, imm, om0, V0w, dt=dt_ref)
        t1_, th1, _ = propagate_packet(onb["pts"], K1, im1, om0, V1w, dt=dt_ref)
        ta_, tha, _ = propagate_packet(anb["pts"], Ka, ima, om0, Vaw, dt=dt_ref)
        odd_bend = float(0.5 * ((th1 - th0) - (tha - th0)) / (0.5 * ((thp - th0) - (thm - th0))))
        odd_shap = float(0.5 * ((t1_ - t0_) - (ta_ - t0_)) / (0.5 * ((tp_ - t0_) - (tm_ - t0_))))

        # Rigid vs Breathing A+B binding sign check across resolutions
        rA = solve_joint_equilibrium(lib, vf["pts"], mask_int, int_idx, bdy_idx, V0, [(cA, TWOBODY_PHYS_AMP)], K_inf_ref, ALPHA_MECH, LAM_QUAL, False, OPT_ON_MAXITER, 1)
        rB = solve_joint_equilibrium(lib, vf["pts"], mask_int, int_idx, bdy_idx, V0, [(cB, TWOBODY_PHYS_AMP)], K_inf_ref, ALPHA_MECH, LAM_QUAL, False, OPT_ON_MAXITER, 1)
        rAB = solve_joint_equilibrium(lib, vf["pts"], mask_int, int_idx, bdy_idx, V0, [(cA, TWOBODY_PHYS_AMP), (cB, TWOBODY_PHYS_AMP)], K_inf_ref, ALPHA_MECH, LAM_QUAL, False, OPT_ON_MAXITER, 1)
        bA = solve_joint_equilibrium(lib, vb["pts"], mask_int, int_idx, bdy_idx, V0, [(cA, TWOBODY_PHYS_AMP)], K_inf_ref, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, 1)
        bB = solve_joint_equilibrium(lib, vb["pts"], mask_int, int_idx, bdy_idx, V0, [(cB, TWOBODY_PHYS_AMP)], K_inf_ref, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, 1)
        bAB = solve_joint_equilibrium(lib, vb["pts"], mask_int, int_idx, bdy_idx, V0, [(cA, TWOBODY_PHYS_AMP), (cB, TWOBODY_PHYS_AMP)], K_inf_ref, ALPHA_MECH, LAM_QUAL, True, OPT_ON_MAXITER, 1)
        eb_rig = (rAB["E"] - vf["E"]) - (rA["E"] - vf["E"]) - (rB["E"] - vf["E"])
        eb_br = (bAB["E"] - vb["E"]) - (bA["E"] - vb["E"]) - (bB["E"] - vb["E"])
        invs = vf["inversions"] + vb["inversions"] + onb["inversions"] + anb["inversions"] + rA["inversions"] + rB["inversions"] + rAB["inversions"] + bA["inversions"] + bB["inversions"] + bAB["inversions"]
        rows.append({
            "tag": tag, "N_sites": int(len(pts0)),
            "g_mesh_breath": float(gm),
            "odd_bend_breath_euler": odd_bend,
            "odd_shap_breath_euler": odd_shap,
            "E_bind_rigid_AB": float(eb_rig),
            "E_bind_breath_AB": float(eb_br),
            "fd_dir_1b": float(fd_1b), "fd_curv_1b": float(curv_1b),
            "inversions": int(invs),
        })
    return {"K_inf_ref": K_inf_ref, "levels": rows}


# ==============================================================================================
# PART G6: CROSS-REFERENCE ARCHIVED EXP-LP-078 NON-PERTURBATIVE 4D CDT FRONTIER (STRICT KEYS)
# ==============================================================================================

def load_exp078_frontier() -> Dict[str, Any]:
    if not EXP078_JSON.exists():
        raise FileNotFoundError(f"Required EXP-LP-078 frontier receipt missing: {EXP078_JSON}")
    d = json.loads(EXP078_JSON.read_text(encoding="utf-8"))
    p2 = d["part2_living_210k_and_ds500"]
    liv_run0 = p2["living_210k_runs"][0]
    p3 = d["part3_smeared_blocked_spin2_qrc"]
    n4_fin = int(liv_run0["N4_final"])
    r2_fin = float(liv_run0["R2_cos3_final"])
    verdict_tag = str(p3["verdict_tag"])
    spin0_err = float(p3["max_spin0_shift_err"])
    return {
        "present": True,
        "receipt_relpath": "experiments/lattice_physics/results/exp_lp078_results.json",
        "living_210k_N4_final": n4_fin,
        "living_210k_R2_cos3_final": r2_fin,
        "part3_qrc_verdict_tag": verdict_tag,
        "part3_max_spin0_shift_err": spin0_err,
        "open_frontier_statement": (
            "EXP-LP-114 R2 closes Target 3C-1b (true joint variational implicit-field adjoint equilibrium "
            "binding via zero-tadpole cohesive energy + P_ext = 0 breathing boundary vs. rigid-wall "
            "box-tension no-go, matched-connectivity anisotropic radial HOP zero-bending diagnosis & "
            "prescribed isotropic-covariance fluid intervention, and complete 2x2x2 separated "
            "finite-packet Shapiro decomposition across Boundary x Wave Dynamics x Centroid Readout). "
            "Remaining Target 3C-2/3C-3 frontiers stay explicitly open: deriving Delta Gamma = 2/3 "
            "dynamically from non-perturbative 4D CDT (N_4 = 256k-512k C_b criticality & N_4 ~ 10^7 "
            f"1/r^4 QRC separation; currently {verdict_tag} at N_4 = {n4_fin} in EXP-LP-078) and "
            "dynamical selection of Lambda_obs."
        ),
        "passed": True,
    }


# ==============================================================================================
# ADJUDICATION & --VERIFY-ONLY RECOMPUTATION
# ==============================================================================================

def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    blocks = data["blocks"]
    g0 = data["part_g0_mpmath"]
    res_sc = data["resolution_scaling"]["levels"]
    g6 = data["part_g6_cdt_frontier"]
    seed_audit = data["seed_audit"]

    def arr(sec: str, *keys: str) -> np.ndarray:
        vals = []
        for blk in blocks:
            cur: Any = blk[sec]
            for k in keys:
                cur = cur[k]
            vals.append(float(cur))
        return np.array(vals, dtype=np.float64)

    # H1: True Joint Variational Equilibrium Binding — Rigid-Wall Repulsive No-Go vs. Free-Breathing Binding Restoration
    eb_r_AB = arr("twobody", "rigid", "E_bind_tot_AB")
    eb_r_AmB = arr("twobody", "rigid", "E_bind_tot_AmB")
    ec_r_AB = arr("twobody", "rigid", "E_bind_cell_AB")
    eb_b_AB = arr("twobody", "breath", "E_bind_tot_AB")
    eb_b_AmB = arr("twobody", "breath", "E_bind_tot_AmB")
    ec_b_AB = arr("twobody", "breath", "E_bind_cell_AB")
    ef_b_AB = arr("twobody", "breath", "E_bind_field_AB")
    fd_1b = arr("single_body", "fd_dir_1b")
    curv_1b = arr("single_body", "fd_curv_1b")
    fd_r_AB = arr("twobody", "rigid", "fd_dir_AB")
    curv_r_AB = arr("twobody", "rigid", "fd_curv_AB")
    fd_b_AB = arr("twobody", "breath", "fd_dir_AB")
    curv_b_AB = arr("twobody", "breath", "fd_curv_AB")
    gm_b = arr("single_body", "g_mesh_breath")
    gm_f = arr("single_body", "g_mesh_fixed")
    dlnV_A = arr("twobody", "breath", "dlnV_mid_A")
    dlnV_AB = arr("twobody", "breath", "dlnV_mid_AB")

    p_h1_rig_rep = exact_paired_signflip_p(eb_r_AB, "greater")
    p_h1_rig_amb = exact_paired_signflip_p(-eb_r_AmB, "greater")
    p_h1_br_att = exact_paired_signflip_p(-eb_b_AB, "greater")
    p_h1_br_amb = exact_paired_signflip_p(eb_b_AmB, "greater")
    p_h1_br_vs_rig = exact_paired_signflip_p(eb_r_AB - eb_b_AB, "greater")
    p_h1_cell_drop = exact_paired_signflip_p(ec_r_AB - ec_b_AB, "greater")
    p_h1_crowd = exact_paired_signflip_p(dlnV_A - dlnV_AB, "greater")
    p_H1 = max(p_h1_rig_rep, p_h1_rig_amb, p_h1_br_att, p_h1_br_amb, p_h1_br_vs_rig, p_h1_cell_drop, p_h1_crowd)

    # H2: Matched-Connectivity Anisotropic Radial HOP Diagnosis & Prescribed Isotropic-Covariance Cure
    int_flips = arr("hop", "interior_edge_flip_frac")
    bdy_flips = arr("hop", "boundary_edge_flip_frac")
    tot_flips = arr("hop", "total_edge_flip_frac")
    dS_rr = arr("hop", "dS_rr")
    dS_tt = arr("hop", "dS_tt")
    dS_tt_3p = arr("hop", "dS_tt_over_3psi")
    aniso_rat = arr("hop", "abs_dS_rr_over_dS_tt")
    raw_m_hb = arr("hop", "raw_hop_matched_conn_bend")
    raw_m_hs = arr("hop", "raw_hop_matched_conn_shap")
    raw_e_hb = arr("hop", "raw_hop_evolved_conn_bend")
    raw_e_hs = arr("hop", "raw_hop_evolved_conn_shap")
    iso_hb = arr("hop", "iso_fluid_cov_hop_bend")
    iso_hs = arr("hop", "iso_fluid_cov_hop_shap")

    p_h2_aniso = exact_paired_signflip_p(np.abs(dS_tt) - np.abs(dS_rr), "greater")
    p_h2_raw_fail = exact_paired_signflip_p(1.40 - raw_m_hb, "greater")
    p_h2_iso_lift = exact_paired_signflip_p(iso_hb - raw_m_hb, "greater")
    p_h2_iso_dbl = exact_paired_signflip_p(iso_hb - 1.85, "greater")
    p_H2 = max(p_h2_aniso, p_h2_raw_fail, p_h2_iso_lift, p_h2_iso_dbl)

    # H3: Complete 2x2x2 Separated Shapiro Decomposition (Boundary x Wave Dynamics x Centroid Readout)
    r_ss = arr("shapiro_factorial", "rigid_site_dyn_site_ro", "odd_shap")
    r_sv = arr("shapiro_factorial", "rigid_site_dyn_vol_ro", "odd_shap")
    r_es = arr("shapiro_factorial", "rigid_euler_dyn_site_ro", "odd_shap")
    r_ev = arr("shapiro_factorial", "rigid_euler_dyn_vol_ro", "odd_shap")
    b_ss = arr("shapiro_factorial", "breath_site_dyn_site_ro", "odd_shap")
    b_sv = arr("shapiro_factorial", "breath_site_dyn_vol_ro", "odd_shap")
    b_es = arr("shapiro_factorial", "breath_euler_dyn_site_ro", "odd_shap")
    b_ev = arr("shapiro_factorial", "breath_euler_dyn_vol_ro", "odd_shap")
    be_bd = arr("shapiro_factorial", "breath_euler_dyn_vol_ro", "odd_bend")
    r_ss_xs0 = arr("shapiro_factorial", "rigid_site_dyn_site_ro", "xs0_bias")
    b_es_xs0 = arr("shapiro_factorial", "breath_euler_dyn_site_ro", "xs0_bias")
    b_ev_xs0 = arr("shapiro_factorial", "breath_euler_dyn_vol_ro", "xs0_bias")
    r_ss_anti = arr("shapiro_factorial", "rigid_site_dyn_site_ro", "anti_shap")
    b_ev_anti = arr("shapiro_factorial", "breath_euler_dyn_vol_ro", "anti_shap")
    psi_ext_f = arr("single_body", "psi_ext_fixed")
    psi_ext_b = arr("single_body", "psi_ext_breath")

    # (i) Boundary main effect (eliminating relative exterior rarefaction psi_ext_fixed - psi_ext_breath > 0)
    p_h3_ext = exact_paired_signflip_p(psi_ext_f - psi_ext_b, "greater")
    p_h3_bdy_ss = exact_paired_signflip_p(b_ss - r_ss, "greater")
    p_h3_bdy_ev = exact_paired_signflip_p(b_ev - r_ev, "greater")
    # (ii) Wave-dynamics main effect (Eulerian I_i=V_i vs Site I_i=V_0 at matched boundary & readout!)
    p_h3_dyn_rs = exact_paired_signflip_p(r_es - r_ss, "greater")
    p_h3_dyn_rv = exact_paired_signflip_p(r_ev - r_sv, "greater")
    p_h3_dyn_bs = exact_paired_signflip_p(b_es - b_ss, "greater")
    p_h3_dyn_bv = exact_paired_signflip_p(b_ev - b_sv, "greater")
    # (iii) Readout-only effect on identical trajectories (eliminates xs0_bias while lowering delay!)
    p_h3_ro_xs0 = exact_paired_signflip_p(np.abs(b_es_xs0) - np.abs(b_ev_xs0), "greater")
    p_h3_ro_drop_be = exact_paired_signflip_p(b_es - b_ev, "greater")
    # (iv) Combined unbiased breathing-Eulerian target (> 1.75x) & improved anti-source symmetry
    p_h3_anti = exact_paired_signflip_p(r_ss_anti - b_ev_anti, "greater")
    p_h3_target = exact_paired_signflip_p(b_ev - 1.75, "greater")
    p_H3 = max(
        p_h3_ext, p_h3_bdy_ss, p_h3_bdy_ev,
        p_h3_dyn_rs, p_h3_dyn_rv, p_h3_dyn_bs, p_h3_dyn_bv,
        p_h3_ro_xs0, p_h3_ro_drop_be, p_h3_anti, p_h3_target,
    )

    # H4: Intrinsic Fixed-Mass Living Thermal Bath Amplification vs. Executed Frozen-Bath Null
    wb = arr("thermal", "warm_over_stiff_bend")
    ws = arr("thermal", "warm_over_stiff_shap")
    fwb = arr("thermal", "froz_warm_over_stiff_bend")
    fws = arr("thermal", "froz_warm_over_stiff_shap")
    g_ws = arr("thermal", "gamma_warm_over_stiff")
    p_h4_bend = exact_paired_signflip_p(wb - fwb, "greater")
    p_h4_shap = exact_paired_signflip_p(ws - fws, "greater")
    p_H4 = max(p_h4_bend, p_h4_shap)

    p_raw = {"H1": p_H1, "H2": p_H2, "H3": p_H3, "H4": p_H4}
    p_holm = holm_bonferroni(p_raw)

    ctrl = blocks[0]["controls_b0"]
    tot_inversions = int(sum(blk["total_inversions"] for blk in blocks) + sum(r["inversions"] for r in res_sc) + ctrl["half_amp_inversions"])
    max_bath_drift = max(max(blk["bath"]["K_warm_drift"] for blk in blocks), max(blk["bath"]["K_stiff_drift"] for blk in blocks))
    max_froz_dev = max(
        float(np.max(np.abs(fwb - 1.0))),
        float(np.max(np.abs(fws - 1.0))),
        max(abs(blk["bath"]["A_flux_froz"] - 1.0) for blk in blocks),
    )
    max_decomp_err = max(
        max(blk["twobody"]["rigid"]["decomp_err"] for blk in blocks),
        max(blk["twobody"]["breath"]["decomp_err"] for blk in blocks),
    )
    max_fd_dir = max(float(np.max(np.abs(fd_1b))), float(np.max(np.abs(fd_r_AB))), float(np.max(np.abs(fd_b_AB))))
    min_fd_curv = min(float(np.min(curv_1b)), float(np.min(curv_r_AB)), float(np.min(curv_b_AB)))

    gates = {
        "G1_virgin_philox_disjoint": bool(seed_audit["namespace_virgin"] and seed_audit["total_allocs"] == seed_audit["unique_keys"]),
        "G2A_mpmath_55dps_mod114": bool(g0["passed"]),
        "G3_joint_stationarity_zero_inversions_and_frozen_null": bool(
            tot_inversions == 0
            and max_bath_drift < 0.03
            and max_froz_dev < 1e-12
            and max_decomp_err < 1e-12
            and max_fd_dir < 1e-4
            and min_fd_curv > 0.0
        ),
        "G4_c99_adjoint_grad_alt_superiority_midpoint_and_dt2": bool(
            ctrl["max_c99_grad_rel_err"] < 1e-5
            and ctrl["z_s_breathing_grad_rel_err"] < 1e-6
            and ctrl["alt_vs_joint_fixed"]["dE_joint_minus_alt"] < 0.0
            and abs(ctrl["alt_vs_joint_fixed"]["fd_dir_joint"]) < 1e-4
            and abs(ctrl["alt_vs_joint_fixed"]["fd_dir_joint"]) < 0.01 * abs(ctrl["alt_vs_joint_fixed"]["fd_dir_alt"])
            and ctrl["shapiro_midpoint_b0"]["midpoint_abs_err"] < 0.05
            and ctrl["shapiro_1d_open_vs_box"]["open_breathing_shap_ratio"] > 1.90
            and ctrl["shapiro_1d_open_vs_box"]["fixed_box_shap_ratio"] < 1.65
            and ctrl["dt2_dth_rel_err"] < 0.01
            and ctrl["dt2_dsh_rel_err"] < 0.01
            and ctrl["max_uniform_iso_hop_err"] < 0.01
        ),
        "G5_resolution_stability_5k_to_12k": bool(
            all(
                r["g_mesh_breath"] > 0.96
                and r["odd_shap_breath_euler"] > 1.75
                and r["E_bind_rigid_AB"] > 0.0
                and r["E_bind_breath_AB"] < 0.0
                and abs(r["fd_dir_1b"]) < 1e-4
                and r["fd_curv_1b"] > 0.0
                for r in res_sc
            )
        ),
        "G6_exp078_nonperturbative_frontier_logged": bool(g6["passed"]),
        "H1_joint_variational_breathing_binding_vs_rigid_nogo": bool(
            p_holm["H1"] < ALPHA_HOLM
            and float(np.mean(eb_r_AB)) > 0.0
            and float(np.mean(eb_r_AmB)) < 0.0
            and float(np.mean(eb_b_AB)) < 0.0
            and float(np.mean(eb_b_AmB)) > 0.0
            and float(np.mean(gm_b)) > 0.98
        ),
        "H2_matched_conn_anisotropic_hop_and_iso_cov_cure": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(int_flips)) < 0.01
            and float(np.mean(aniso_rat)) < 0.15
            and 0.85 <= float(np.mean(dS_tt_3p)) <= 1.15
            and float(np.mean(raw_m_hb)) < 1.35
            and float(np.mean(iso_hb)) > 1.95
        ),
        "H3_shapiro_2x2x2_separated_boundary_dynamics_readout": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.mean(r_ss)) < 1.50
            and float(np.mean(b_ev)) > 1.80
            and float(np.mean(b_ev)) > float(np.mean(r_ev))
            and float(np.mean(b_ev)) > float(np.mean(b_sv))
            and float(np.mean(b_es)) > float(np.mean(b_ev))
            and abs(float(np.mean(b_ev_xs0))) < 0.1 * abs(float(np.mean(b_es_xs0)))
            and float(np.mean(b_ev_anti)) < float(np.mean(r_ss_anti))
        ),
        "H4_living_thermal_bath_on_joint_breathing_graph": bool(
            p_holm["H4"] < ALPHA_HOLM
            and float(np.mean(wb)) > 1.30
            and float(np.mean(ws)) > 1.30
            and abs(float(np.mean(g_ws)) - 1.0) < 0.03
        ),
    }

    summary = {
        "n_blocks": len(blocks),
        "g_mesh_fixed": mean_se_ci95(gm_f),
        "g_mesh_breath": mean_se_ci95(gm_b),
        "s_box_breath": mean_se_ci95(arr("single_body", "s_box_breath")),
        "r2_1r_u": mean_se_ci95(arr("single_body", "r2_1r_u")),
        "r2_1r_psi_breath": mean_se_ci95(arr("single_body", "r2_1r_psi_breath")),
        "psi_ext_fixed": mean_se_ci95(psi_ext_f),
        "psi_ext_breath": mean_se_ci95(psi_ext_b),
        "rel_rarefaction_fixed_minus_breath": mean_se_ci95(psi_ext_f - psi_ext_b),
        "E_bind_rigid_AB": mean_se_ci95(eb_r_AB),
        "E_bind_rigid_field_AB": mean_se_ci95(arr("twobody", "rigid", "E_bind_field_AB")),
        "E_bind_rigid_cell_AB": mean_se_ci95(ec_r_AB),
        "E_bind_rigid_qual_AB": mean_se_ci95(arr("twobody", "rigid", "E_bind_qual_AB")),
        "E_bind_rigid_AmB": mean_se_ci95(eb_r_AmB),
        "E_bind_breath_AB": mean_se_ci95(eb_b_AB),
        "E_bind_breath_field_AB": mean_se_ci95(ef_b_AB),
        "E_bind_breath_cell_AB": mean_se_ci95(ec_b_AB),
        "E_bind_breath_qual_AB": mean_se_ci95(arr("twobody", "breath", "E_bind_qual_AB")),
        "E_bind_breath_AmB": mean_se_ci95(eb_b_AmB),
        "rigid_hull_vol_rel_err_AB": float(np.max(arr("twobody", "rigid", "hull_vol_rel_err_AB"))),
        "rigid_dV_int_AB": mean_se_ci95(arr("twobody", "rigid", "dV_int_AB")),
        "dlnV_mid_breath_A": mean_se_ci95(dlnV_A),
        "dlnV_mid_breath_AB": mean_se_ci95(dlnV_AB),
        "total_edge_flip_frac": mean_se_ci95(tot_flips),
        "interior_edge_flip_frac": mean_se_ci95(int_flips),
        "boundary_edge_flip_frac": mean_se_ci95(bdy_flips),
        "dS_rr": mean_se_ci95(dS_rr),
        "dS_tt": mean_se_ci95(dS_tt),
        "dS_tt_over_3psi": mean_se_ci95(dS_tt_3p),
        "abs_dS_rr_over_dS_tt": mean_se_ci95(aniso_rat),
        "dS_rr_iso": mean_se_ci95(arr("hop", "dS_rr_iso")),
        "dS_tt_iso": mean_se_ci95(arr("hop", "dS_tt_iso")),
        "raw_hop_matched_conn_bend": mean_se_ci95(raw_m_hb),
        "raw_hop_matched_conn_shap": mean_se_ci95(raw_m_hs),
        "raw_hop_evolved_conn_bend": mean_se_ci95(raw_e_hb),
        "raw_hop_evolved_conn_shap": mean_se_ci95(raw_e_hs),
        "outer_wall_conn_bend_delta": mean_se_ci95(arr("hop", "outer_wall_conn_bend_delta")),
        "iso_fluid_cov_hop_bend": mean_se_ci95(iso_hb),
        "iso_fluid_cov_hop_shap": mean_se_ci95(iso_hs),
        "shapiro_rigid_site_dyn_site_ro": mean_se_ci95(r_ss),
        "shapiro_rigid_site_dyn_vol_ro": mean_se_ci95(r_sv),
        "shapiro_rigid_euler_dyn_site_ro": mean_se_ci95(r_es),
        "shapiro_rigid_euler_dyn_vol_ro": mean_se_ci95(r_ev),
        "shapiro_breath_site_dyn_site_ro": mean_se_ci95(b_ss),
        "shapiro_breath_site_dyn_vol_ro": mean_se_ci95(b_sv),
        "shapiro_breath_euler_dyn_site_ro": mean_se_ci95(b_es),
        "shapiro_breath_euler_dyn_vol_ro": mean_se_ci95(b_ev),
        "shapiro_breath_euler_vol_raw": mean_se_ci95(arr("shapiro_factorial", "breath_euler_dyn_vol_ro", "raw_shap")),
        "bend_breath_euler_vol_odd": mean_se_ci95(be_bd),
        "xs0_bias_rigid_site_ro": mean_se_ci95(r_ss_xs0),
        "xs0_bias_breath_euler_site_ro": mean_se_ci95(b_es_xs0),
        "xs0_bias_breath_euler_vol_ro": mean_se_ci95(b_ev_xs0),
        "anti_shap_rigid_site_ro": mean_se_ci95(r_ss_anti),
        "anti_shap_breath_euler_vol_ro": mean_se_ci95(b_ev_anti),
        "K_warm": mean_se_ci95(arr("bath", "K_warm")),
        "K_stiff": mean_se_ci95(arr("bath", "K_stiff")),
        "A_flux_liv": mean_se_ci95(arr("bath", "A_flux_liv")),
        "warm_over_stiff_bend": mean_se_ci95(wb),
        "warm_over_stiff_shap": mean_se_ci95(ws),
        "gamma_warm_over_stiff": mean_se_ci95(g_ws),
        "max_fd_dir": max_fd_dir,
        "min_fd_curv": min_fd_curv,
        "max_froz_dev": max_froz_dev,
        "max_decomp_err": max_decomp_err,
        "max_bath_drift": max_bath_drift,
        "total_inversions": tot_inversions,
    }
    return {
        "summary": summary,
        "p_raw_recomputed": p_raw,
        "p_holm_recomputed": p_holm,
        "gates": gates,
        "all_passed": all(gates.values()),
    }


# ==============================================================================================
# PUBLICATION FIGURE (fig136 — 300-DPI WHITE-BACKGROUND RGB 4-PANEL FIGURE)
# ==============================================================================================

def make_figure(data: Dict[str, Any]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    s = data["adjudication"]["summary"]

    fig, axes = plt.subplots(2, 2, figsize=(12.6, 9.0), dpi=300, facecolor="white")
    plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": "#333333"})

    # Panel A: H1 — Complete Joint Variational Two-Body Binding (Rigid-Wall No-Go vs. Free-Breathing Cure)
    ax = axes[0, 0]
    cats = ["Field\n(F)", "Cell\n(C)", "Shear\n(Q)", "Total\nE(A+B)", "Anti\nE(A−B)"]
    rig_v = [s["E_bind_rigid_field_AB"]["mean"], s["E_bind_rigid_cell_AB"]["mean"],
             s["E_bind_rigid_qual_AB"]["mean"], s["E_bind_rigid_AB"]["mean"], s["E_bind_rigid_AmB"]["mean"]]
    br_v = [s["E_bind_breath_field_AB"]["mean"], s["E_bind_breath_cell_AB"]["mean"],
            s["E_bind_breath_qual_AB"]["mean"], s["E_bind_breath_AB"]["mean"], s["E_bind_breath_AmB"]["mean"]]
    x = np.arange(len(cats))
    w = 0.36
    ax.bar(x - w / 2, rig_v, width=w, color="#C0392B", edgecolor="#222222", alpha=0.88, label="Rigid-Wall (s_box = 1, No-Go)")
    ax.bar(x + w / 2, br_v, width=w, color="#1B7A43", edgecolor="#222222", alpha=0.92, label="Free-Breathing (P_ext = 0, Bound)")
    ax.axhline(0.0, color="#222222", lw=1.1)
    for i, (rv, bv) in enumerate(zip(rig_v, br_v)):
        off_r = 0.0007 if rv >= 0 else -0.0008
        va_r = "bottom" if rv >= 0 else "top"
        off_b = 0.0007 if bv >= 0 else -0.0008
        va_b = "bottom" if bv >= 0 else "top"
        dx_r = -0.07 if i == 0 else 0.0
        dx_b = +0.07 if i == 0 else 0.0
        ax.text(i - w / 2 + dx_r, rv + off_r, f"{rv:+.4f}", ha="center", va=va_r, fontsize=7.0, fontweight="bold", color="#901B1B")
        ax.text(i + w / 2 + dx_b, bv + off_b, f"{bv:+.4f}", ha="center", va=va_b, fontsize=7.0, fontweight="bold", color="#145A32")
    ax.set_xticks(x); ax.set_xticklabels(cats, fontsize=8.4)
    ylo = min(min(rig_v), min(br_v)) - 0.004
    yhi = max(max(rig_v), max(br_v)) + 0.0055
    ax.set_ylim(ylo, yhi)
    ax.set_ylabel("Joint-equilibrium two-body binding energy")
    ax.set_title("A. Joint Variational Binding: Rigid-Wall No-Go vs. Breathing", fontweight="bold")
    ax.legend(loc="upper right", fontsize=7.8, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel B: H2 — Matched-Connectivity Anisotropic Radial HOP vs. Prescribed Isotropic-Covariance Cure
    ax = axes[0, 1]
    b_labs = ["Raw HOP\n(Matched)\nBend", "Raw HOP\n(Matched)\nShapiro", "Prescribed\nIso-Cov\nBend", "Prescribed\nIso-Cov\nShapiro"]
    b_m = [s["raw_hop_matched_conn_bend"]["mean"], s["raw_hop_matched_conn_shap"]["mean"],
           s["iso_fluid_cov_hop_bend"]["mean"], s["iso_fluid_cov_hop_shap"]["mean"]]
    b_e = [s["raw_hop_matched_conn_bend"]["ci95_hi"] - s["raw_hop_matched_conn_bend"]["mean"],
           s["raw_hop_matched_conn_shap"]["ci95_hi"] - s["raw_hop_matched_conn_shap"]["mean"],
           s["iso_fluid_cov_hop_bend"]["ci95_hi"] - s["iso_fluid_cov_hop_bend"]["mean"],
           s["iso_fluid_cov_hop_shap"]["ci95_hi"] - s["iso_fluid_cov_hop_shap"]["mean"]]
    xb = np.arange(4)
    ax.bar(xb, b_m, yerr=b_e, width=0.52, color=["#D9822B", "#E6A23C", "#1B7A43", "#2E86C1"],
           edgecolor="#222222", capsize=4, zorder=3)
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.3, label="GR 2× eikonal benchmark")
    ax.axhline(1.0, color="#555555", ls=":", lw=1.0, label="K-only (1×) baseline")
    for i, m in enumerate(b_m):
        ax.text(i, m + b_e[i] + 0.05, f"{m:.2f}×", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax.set_xticks(xb); ax.set_xticklabels(b_labs, fontsize=8.0)
    ax.set_ylim(0.0, 3.45)
    ax.set_ylabel("HOP ratio relative to K-only")
    ax.set_title("B. Matched-Connectivity HOP No-Go vs. Iso-Cov Cure", fontweight="bold")
    ax.legend(loc="upper left", fontsize=7.8, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)
    pred_3psi_mean = float(np.mean([blk["hop"]["pred_3psi"] for blk in data["blocks"]]))
    note_b = (f"Shell [2.0, 4.5] (Matched Conn):\n"
              f"Interior flips = {100*s['interior_edge_flip_frac']['mean']:.2f}%\n"
              f"Boundary flips = {100*s['boundary_edge_flip_frac']['mean']:.2f}%\n"
              f"δΣ_rr = {s['dS_rr']['mean']:+.4f} (pred 0)\n"
              f"δΣ_tt = {s['dS_tt']['mean']:+.4f} (pred {pred_3psi_mean:+.4f})")
    ax.text(0.98, 0.97, note_b, transform=ax.transAxes, ha="right", va="top", fontsize=7.2,
            bbox=dict(boxstyle="round,pad=0.32", facecolor="#F8F9FA", edgecolor="#BBBBBB"))

    # Panel C: H3 — Separated 2x2x2 Shapiro Decomposition (Boundary x Wave Dynamics x Readout)
    ax = axes[1, 0]
    grp_labs = ["Rigid +\nSite Dyn", "Rigid +\nEuler Dyn", "Breath +\nSite Dyn", "Breath +\nEuler Dyn"]
    site_ro_m = [s["shapiro_rigid_site_dyn_site_ro"]["mean"], s["shapiro_rigid_euler_dyn_site_ro"]["mean"],
                 s["shapiro_breath_site_dyn_site_ro"]["mean"], s["shapiro_breath_euler_dyn_site_ro"]["mean"]]
    vol_ro_m = [s["shapiro_rigid_site_dyn_vol_ro"]["mean"], s["shapiro_rigid_euler_dyn_vol_ro"]["mean"],
                s["shapiro_breath_site_dyn_vol_ro"]["mean"], s["shapiro_breath_euler_dyn_vol_ro"]["mean"]]
    xg = np.arange(4)
    wg = 0.36
    ax.bar(xg - wg / 2, site_ro_m, width=wg, color="#8E9AAF", edgecolor="#222222", label="Site-count readout (biased xs0)")
    ax.bar(xg + wg / 2, vol_ro_m, width=wg, color="#1B7A43", edgecolor="#222222", label="Volume readout (unbiased xs0)")
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.2, label="GR 2× eikonal doubling")
    ax.axhline(s["bend_breath_euler_vol_odd"]["mean"], color="#2C3E50", ls=":", lw=1.3,
               label=f"Breath-Euler odd bend ({s['bend_breath_euler_vol_odd']['mean']:.3f}×)")
    for i, (sv, vv) in enumerate(zip(site_ro_m, vol_ro_m)):
        ax.text(i - wg / 2, sv + 0.03, f"{sv:.2f}×", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#444444")
        ax.text(i + wg / 2, vv + 0.03, f"{vv:.2f}×", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#145A32")
    ax.set_xticks(xg); ax.set_xticklabels(grp_labs, fontsize=8.0)
    ax.set_ylim(0.95, 2.55)
    ax.set_ylabel("Odd-symmetrized Shapiro / linear K-only")
    ax.set_title("C. Separated 2×2×2 Shapiro: Boundary × Dynamics × Readout", fontweight="bold")
    ax.legend(loc="upper left", fontsize=7.2, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel D: H4 — Living Thermal Bath Amplification & Directional Stationarity
    ax = axes[1, 1]
    t_labs = ["Mod-109 Flux\nA_flux (Live)", "Breathing\nBend (W/S)", "Breathing\nShap (W/S)", "Executed\nFrozen Bend", "Executed\nFrozen Shap"]
    t_m = [s["A_flux_liv"]["mean"], s["warm_over_stiff_bend"]["mean"], s["warm_over_stiff_shap"]["mean"], 1.0, 1.0]
    t_e = [s["A_flux_liv"]["ci95_hi"] - s["A_flux_liv"]["mean"],
           s["warm_over_stiff_bend"]["ci95_hi"] - s["warm_over_stiff_bend"]["mean"],
           s["warm_over_stiff_shap"]["ci95_hi"] - s["warm_over_stiff_shap"]["mean"], 0.0, 0.0]
    xt = np.arange(5)
    ax.bar(xt, t_m, yerr=t_e, width=0.56, color=["#C0392B", "#E67E22", "#D35400", "#95A5A6", "#7F8C8D"],
           edgecolor="#222222", capsize=3.5, zorder=3)
    ax.axhline(1.0, color="#222222", ls="--", lw=1.1, label="Exact Frozen-Bath null (1.000×)")
    for i, m in enumerate(t_m):
        ax.text(i, m + t_e[i] + 0.025, f"{m:.3f}×", ha="center", va="bottom", fontsize=8.1, fontweight="bold")
    ax.set_xticks(xt); ax.set_xticklabels(t_labs, fontsize=7.8)
    ax.set_ylim(0.85, 1.90)
    ax.set_ylabel("Warm / Stiff dimensionless ratio (fixed mass)")
    ax.set_title("D. Living Thermal Bath on Joint-Equilibrium Breathing Graph", fontweight="bold")
    ax.legend(loc="upper right", fontsize=7.8, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)
    note_d = (f"Directional Stationarity (16 blk, 12.7k):\n"
              f"max |FD dE/dλ| = {s['max_fd_dir']:.2e}\n"
              f"min d²E/dλ² = +{s['min_fd_curv']:.2e} > 0\n"
              f"γ_mesh (breath) = {s['g_mesh_breath']['mean']:.4f}\n"
              f"γ(W/S) = {s['gamma_warm_over_stiff']['mean']:.4f}")
    ax.text(0.97, 0.48, note_d, transform=ax.transAxes, ha="right", va="bottom", fontsize=7.4,
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8F9FA", edgecolor="#BBBBBB"))

    fig.suptitle(
        "EXP-LP-114 R2 (Target 3C-1b / Module 114 R2): Joint Adjoint Equilibrium, Matched HOP & 2×2×2 Shapiro Cure",
        fontsize=11.8, fontweight="bold", y=0.985,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(FIGURE_PNG, dpi=300, facecolor="white")
    plt.close(fig)


# ==============================================================================================
# MAIN ENTRYPOINT & --VERIFY-ONLY MODE
# ==============================================================================================

def git_provenance() -> Dict[str, Any]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    branch = subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip())
    return {
        "git_head": head,
        "git_branch": branch,
        "git_dirty": dirty,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
    }


def verify_receipt() -> None:
    if not RESULTS_JSON.exists() or not RESULTS_SHA.exists():
        raise SystemExit("ERROR: receipt or .sha256 sidecar missing")
    raw = RESULTS_JSON.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    if actual_sha != expected_sha:
        raise SystemExit(f"SHA-256 MISMATCH: actual={actual_sha} expected={expected_sha}")
    d = json.loads(raw.decode("utf-8"))
    adj = adjudicate(d)
    if adj["gates"] != d["adjudication"]["gates"] or adj["all_passed"] != d["adjudication"]["all_passed"]:
        raise SystemExit("ADJUDICATION RECOMPUTATION MISMATCH")
    for k, v in adj["p_holm_recomputed"].items():
        if abs(v - d["adjudication"]["p_holm_recomputed"][k]) > 1e-15:
            raise SystemExit(f"HOLM P-VALUE MISMATCH on {k}")
    if d["mode"] == "confirmatory" and d["provenance"]["git_dirty"]:
        raise SystemExit("ERROR: confirmatory receipt has git_dirty=True")
    print(
        f"VERIFY OK: {RESULTS_JSON.name} | sha256={actual_sha[:16]}... | "
        f"mode={d['mode']} | all_passed={adj['all_passed']} | p_holm={adj['p_holm_recomputed']}"
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["confirmatory", "dev"], default="confirmatory")
    ap.add_argument("--n-blocks", type=int, default=16)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--verify-only", action="store_true")
    ap.add_argument("--replot-only", action="store_true")
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    if args.verify_only:
        verify_receipt()
        return

    if args.replot_only:
        verify_receipt()
        d = json.loads(RESULTS_JSON.read_text(encoding="utf-8"))
        make_figure(d)
        print(f"REPLOTTED: {FIGURE_PNG}")
        return

    prov = git_provenance()
    if args.mode == "confirmatory" and prov["git_dirty"]:
        raise SystemExit("REFUSING confirmatory run on dirty git worktree! Commit cleanly first.")

    ns = PHILOX_NAMESPACE_CONF if args.mode == "confirmatory" else PHILOX_NAMESPACE_DEV
    t_start = time.perf_counter()
    so_path = compile_c_kernel()
    lib = load_c_lib(so_path)
    seed_reg = SeedRegistry(ns)

    print(f"[EXP-LP-114] mode={args.mode}, ns={hex(ns)}, n_blocks={args.n_blocks}, workers={args.workers}", flush=True)
    print("[EXP-LP-114] Running Part G0 (55-digit mpmath Module 114 check)...", flush=True)
    part_g0 = run_part_g0_mpmath()
    print(f"  G0 max_err = {part_g0['max_err']:.3e} (passed={part_g0['passed']})", flush=True)

    jobs: List[Dict[str, Any]] = []
    for b in range(args.n_blocks):
        jobs.append({
            "block": b,
            "namespace": ns,
            "so_path": so_path,
            "k_bath_w": seed_reg.alloc(1, b, 0),
            "k_bath_s": seed_reg.alloc(1, b, 1),
            "k_bath_fw": seed_reg.alloc(1, b, 2),
            "k_bath_fs": seed_reg.alloc(1, b, 3),
            "k_mesh": seed_reg.alloc(2, b, 0),
            "k_ctrl": seed_reg.alloc(3, b, 0),
        })

    print(f"[EXP-LP-114] Running {args.n_blocks} joint-variational blocks ({args.workers} workers)...", flush=True)
    t_blk = time.perf_counter()
    if args.workers <= 1:
        blocks = [run_single_block_worker(j) for j in jobs]
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            blocks = list(ex.map(run_single_block_worker, jobs))
    blocks.sort(key=lambda r: r["block"])
    print(f"  Completed {len(blocks)} blocks in {time.perf_counter() - t_blk:.1f}s", flush=True)

    print("[EXP-LP-114] Running mesh resolution scaling check (5.38k -> 8.96k -> 12.67k)...", flush=True)
    res_sc = run_resolution_scaling(lib, seed_reg)
    part_g6 = load_exp078_frontier()

    payload: Dict[str, Any] = {
        "experiment_id": "EXP-LP-114",
        "revision": "R2",
        "rung": "Rung 2.17 (Target 3C-1b)",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw.lean",
        "r1_archived_receipt": "experiments/lattice_physics/results/exp_lp114_r1_results.json",
        "scope_notes": {
            "stationarity": "Central-FD directional first/second derivatives along observed deformation directions (not full-Hessian certification).",
            "rigid_wall_volume": "Rigid boundary conserves total convex-hull volume to machine precision (<1e-14) while interior vertices exchange volume with boundary-adjacent tetrahedra.",
            "hop_iso_arm": "Prescribed isotropic-fluid edge covariance intervention K_e^iso = K_e (V_on/V_vac)^{2/3} on the paired vacuum graph connectivity.",
            "thermal_bath": "Separate periodic 3D XY scalar CliffordCLR living thermal bath coupled via K_inf to the unstructured 3D Delaunay breathing graph.",
            "odd_k_denominator": "Finite-amplitude odd-symmetrized K-only denominator (matches infinitesimal derivative to O(A^2) ~ 1e-4).",
        },
        "mode": args.mode,
        "n_blocks": args.n_blocks,
        "alpha_mech": ALPHA_MECH,
        "lam_qual": LAM_QUAL,
        "provenance": prov,
        "seed_audit": seed_reg.summary(),
        "part_g0_mpmath": part_g0,
        "blocks": blocks,
        "resolution_scaling": res_sc,
        "part_g6_cdt_frontier": part_g6,
        "total_elapsed_s": round(time.perf_counter() - t_start, 3),
    }
    payload["adjudication"] = adjudicate(payload)

    adj = payload["adjudication"]
    s = adj["summary"]
    print(f"\n[EXP-LP-114 R2] DONE in {payload['total_elapsed_s']}s | all_passed={adj['all_passed']}")
    print(f"  H1 Joint Binding: Rigid E(A+B)={s['E_bind_rigid_AB']['mean']:+.6f} [C={s['E_bind_rigid_cell_AB']['mean']:+.6f}] E(A-B)={s['E_bind_rigid_AmB']['mean']:+.6f} | Breath E(A+B)={s['E_bind_breath_AB']['mean']:+.6f} [C={s['E_bind_breath_cell_AB']['mean']:+.6f}] E(A-B)={s['E_bind_breath_AmB']['mean']:+.6f}")
    print(f"  H1 Stationarity: max|FD|={s['max_fd_dir']:.2e}, min_curv={s['min_fd_curv']:+.2e}, g_mesh(br)={s['g_mesh_breath']['mean']:.4f} vs (rig)={s['g_mesh_fixed']['mean']:.4f}")
    print(f"  H2 HOP (Matched Conn): int_flips={100*s['interior_edge_flip_frac']['mean']:.2f}%, bdy_flips={100*s['boundary_edge_flip_frac']['mean']:.2f}%, dS_rr={s['dS_rr']['mean']:+.5f}, dS_tt={s['dS_tt']['mean']:+.5f} (dS_tt/3Psi={s['dS_tt_over_3psi']['mean']:.3f}) | raw_m={s['raw_hop_matched_conn_bend']['mean']:.3f}x/{s['raw_hop_matched_conn_shap']['mean']:.3f}x -> iso={s['iso_fluid_cov_hop_bend']['mean']:.3f}x/{s['iso_fluid_cov_hop_shap']['mean']:.3f}x (bdy_delta={s['outer_wall_conn_bend_delta']['mean']:+.3f}x)")
    print(f"  H3 2x2x2 Shapiro: Rigid(S/V): SiteDyn={s['shapiro_rigid_site_dyn_site_ro']['mean']:.3f}/{s['shapiro_rigid_site_dyn_vol_ro']['mean']:.3f} EulerDyn={s['shapiro_rigid_euler_dyn_site_ro']['mean']:.3f}/{s['shapiro_rigid_euler_dyn_vol_ro']['mean']:.3f} | Breath(S/V): SiteDyn={s['shapiro_breath_site_dyn_site_ro']['mean']:.3f}/{s['shapiro_breath_site_dyn_vol_ro']['mean']:.3f} EulerDyn={s['shapiro_breath_euler_dyn_site_ro']['mean']:.3f}/{s['shapiro_breath_euler_dyn_vol_ro']['mean']:.3f} (bend={s['bend_breath_euler_vol_odd']['mean']:.3f}x)")
    print(f"  H4 Thermal (W/S): A_flux={s['A_flux_liv']['mean']:.3f}x, bend={s['warm_over_stiff_bend']['mean']:.3f}x, shap={s['warm_over_stiff_shap']['mean']:.3f}x, gamma_W/S={s['gamma_warm_over_stiff']['mean']:.4f}, max_froz_dev={s['max_froz_dev']:.2e}")
    print(f"  Controls B0: {blocks[0]['controls_b0']}")
    print(f"  Resolution: {res_sc['levels']}")
    print(f"  Gates: {adj['gates']}")
    print(f"  Holm p: {adj['p_holm_recomputed']}")

    if not args.no_write_receipt:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        raw_txt = json.dumps(payload, indent=2) + "\n"
        RESULTS_JSON.write_text(raw_txt, encoding="utf-8")
        sha = hashlib.sha256(raw_txt.encode("utf-8")).hexdigest()
        RESULTS_SHA.write_text(f"{sha}  {RESULTS_JSON.name}\n", encoding="utf-8")
        make_figure(payload)
        print(f"  SHA-256: {sha}")
        verify_receipt()


if __name__ == "__main__":
    main()
