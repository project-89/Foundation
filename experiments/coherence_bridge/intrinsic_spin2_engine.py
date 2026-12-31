"""CB-014B C99 shared-library engine (v2.0.0; -O3 -std=c99 -ffp-contract=off -Wall -Wextra -Werror):
Intrinsic Microscopic Spin-2 & 1/r Emergence via Dynamical Shear Fluidization
on a Living 26-Neighbor Lebedev-26 SU(2) + CliffordCLR Lattice.

ZERO imposed Symanzik ADM curl-curl operator. ZERO external 1/(4*pi*r) FFT Poisson kernel.
Implements:
  1. Exact Wood (1994) S^3 von Mises-Fisher single-site Gibbs sampler + disjoint-key audit.
  2. Exact Lebedev-26 CliffordCLR bond potential U_CLR(K) = int_0^K [x / (13 R_SU2(x))] dx
     via composite Gauss-Legendre quadrature + cubic-Hermite lookup & 5-point derivative audit.
  3. Living 3D 26-neighbor Triple-Shell Lebedev-26 SU(2) + CliffordCLR (dK/dt != 0) bath
     paired under CRN with ONE consistent open-loop frozen-K comparator (freeze_K = 1),
     outputting BOTH per-bond shell-normalized living stiffness s_edge[13*N] AND site-averaged
     stiffness s_site[N], pure microscopic lattice energy u_lat[N] = e_2 + U_clr_tilde >= 0
     (ZERO hand-added thermostat terms), exact endpoint-spin First-Law residual, and
     first-half vs. second-half production equilibration drift.
  4. Full-energy (E0 + E2 + E4) 3D B = -1 Skyrmion relaxer outputting per-site energy density.
  5. Exact real-space 26-directed-bond-spring deviatoric + cell-volume curvature Hamiltonian
     H_micro[h, u; s_edge, beta_vol, ms2, eps0] and exact real-space 10-field (h, u, Phi)
     Euler-Lagrange residual evaluator (verifying 10-field microscopic equilibria to < 1e-12).
  6. Fast separable 3D-DFT preconditioned Conjugate Gradient (PCG) free-vertex Schur-complement
     solver (C[s] u = -B[s]^T h) and symplectic Velocity-Verlet real-time 3D wavepacket
     propagator directly on inhomogeneous per-bond living stiffness fields s_edge[13*N]
     (with true canonical impulse (Py(T) - Py(0)) / E0 and optional final-state dump for
     diagnostic-only Fourier TT / breathing / gauge decomposition), plus real-time 3D coupled
     (h, u, eps0) piecewise-linear Duhamel ETD-linear Maxwell viscoelastic shear-fluidization evolver.

Fresh disjoint Philox-4x32-10 namespaces:
  - Confirmatory (N = 16): 0xCB14B000
  - Legacy v1/v2 rehearsal (preserved untouched): 0xCB14B900
  - Disjoint v2.0.0 rehearsal (v3, preserved untouched): 0xCB14BA00
  - Disjoint v2.0.1 rehearsal (v4, N = 4): 0xCB14BB00
Compiled .so is cached strictly outside Git in /tmp/cb14b_c99_cache.
"""
from __future__ import annotations

import ctypes
import hashlib
import math
import subprocess
from pathlib import Path
from typing import Any

import numpy as np

CB14B_NS = 0xCB14B000
CB14B_REH_LEGACY_NS = 0xCB14B900
CB14B_REH_V3_NS = 0xCB14BA00
CB14B_REH_NS = 0xCB14BB00

BETA_VOL_EINSTEIN = 22.0 / 175.0
BETA_VOL_CAUCHY = 11.0 / 60.0
KAPPA_PHI_EXACT = 2.0 / 7.0
C_NORM_EXACT = 52.5  # 105 / 2 so vacuum emergent spin-2 speed c_gw = 1.0


C99_CB14B_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

static inline int idx3(int x, int y, int z, int L) {
    return (x * L + y) * L + z;
}

static inline int wrap(int a, int L) {
    int r = a % L;
    return (r < 0) ? (r + L) : r;
}

/* ---------------- Philox-4x32-10 PRNG ---------------- */
static inline void philox4x32_10(
    uint32_t c0, uint32_t c1, uint32_t c2, uint32_t c3,
    uint32_t k0, uint32_t k1, uint32_t out[4]
) {
    const uint32_t M0 = 0xD2511F53u, M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; ++r) {
        uint64_t p0 = (uint64_t)M0 * c0;
        uint64_t p1 = (uint64_t)M1 * c2;
        uint32_t hi0 = (uint32_t)(p0 >> 32), lo0 = (uint32_t)p0;
        uint32_t hi1 = (uint32_t)(p1 >> 32), lo1 = (uint32_t)p1;
        c0 = hi1 ^ c1 ^ k0;
        c1 = lo1;
        c2 = hi0 ^ c3 ^ k1;
        c3 = lo0;
        k0 += W0;
        k1 += W1;
    }
    out[0] = c0; out[1] = c1; out[2] = c2; out[3] = c3;
}

static inline double u01(uint32_t v) {
    return ((double)v + 0.5) / 4294967296.0;
}

/* ---------------- Exact SU(2) Bessel Ratio R_SU2(K) = I2(2K)/I1(2K) ---------------- */
static inline double bessel_R_su2(double K) {
    if (K < 1e-12) return 0.5 * K;
    double x = 2.0 * K;
    if (x < 12.0) {
        double t = 0.25 * x * x;
        double i1 = 0.5 * x, term1 = i1;
        double i2 = 0.125 * x * x, term2 = i2;
        for (int m = 1; m <= 35; ++m) {
            term1 *= t / ((double)m * (double)(m + 1));
            i1 += term1;
            term2 *= t / ((double)m * (double)(m + 2));
            i2 += term2;
            if (fabs(term1) < 1e-16 * i1 && fabs(term2) < 1e-16 * i2) break;
        }
        return i2 / i1;
    } else {
        double inv_x = 1.0 / x, cf = 0.0;
        for (int n = 45; n >= 2; --n) {
            cf = 1.0 / (2.0 * (double)n * inv_x + cf);
        }
        return cf;
    }
}

static inline double F26_val(double K) {
    if (K < 1e-10) return 2.0 / 13.0;
    return K / (13.0 * bessel_R_su2(K));
}

static double U_clr26_exact(double K) {
    if (K <= 0.0) return 0.0;
    static const double gx[4] = {
        0.18343464249564980494, 0.52553240991632898582,
        0.79666647741362673959, 0.96028985649753623168
    };
    static const double gw[4] = {
        0.36268378337836198297, 0.31370664587788728734,
        0.22238103445337447054, 0.10122853629037625915
    };
    int nsub = (K > 4.0) ? 16 : 8;
    double step = K / (double)nsub;
    double total = 0.0;
    for (int s = 0; s < nsub; ++s) {
        double a = (double)s * step;
        double mid = a + 0.5 * step;
        double half = 0.5 * step;
        double loc = 0.0;
        for (int g = 0; g < 4; ++g) {
            loc += gw[g] * (F26_val(mid - half * gx[g]) + F26_val(mid + half * gx[g]));
        }
        total += half * loc;
    }
    return total;
}

#define UCLR_NTAB 10001
#define UCLR_KMAX 20.0
static double g_uclr_val[UCLR_NTAB];
static double g_uclr_der[UCLR_NTAB];
static double g_hmin_bond = 0.0;
static int g_uclr_ready = 0;

static void init_uclr_table(void) {
    if (g_uclr_ready) return;
    double dk = UCLR_KMAX / (double)(UCLR_NTAB - 1);
    g_uclr_val[0] = 0.0;
    g_uclr_der[0] = F26_val(0.0);
    for (int i = 1; i < UCLR_NTAB; ++i) {
        double K = (double)i * dk;
        g_uclr_val[i] = U_clr26_exact(K);
        g_uclr_der[i] = F26_val(K);
    }
    double lo = 10.0, hi = 16.0;
    for (int it = 0; it < 80; ++it) {
        double mid = 0.5 * (lo + hi);
        if (F26_val(mid) < 1.0) lo = mid; else hi = mid;
    }
    double Kstar = 0.5 * (lo + hi);
    g_hmin_bond = -Kstar + U_clr26_exact(Kstar);
    g_uclr_ready = 1;
}

static inline double U_clr26_fast(double K) {
    if (K <= 0.0) return 0.0;
    if (K >= UCLR_KMAX) return U_clr26_exact(K);
    double dk = UCLR_KMAX / (double)(UCLR_NTAB - 1);
    double pos = K / dk;
    int i = (int)pos;
    if (i >= UCLR_NTAB - 1) return g_uclr_val[UCLR_NTAB - 1];
    double t = pos - (double)i;
    double t2 = t * t, t3 = t2 * t;
    double h00 = 2.0*t3 - 3.0*t2 + 1.0;
    double h10 = t3 - 2.0*t2 + t;
    double h01 = -2.0*t3 + 3.0*t2;
    double h11 = t3 - t2;
    return h00 * g_uclr_val[i] + h10 * dk * g_uclr_der[i]
         + h01 * g_uclr_val[i + 1] + h11 * dk * g_uclr_der[i + 1];
}

void verify_uclr_table_cb14b(int n_pts, const double *K_pts, double *out4) {
    init_uclr_table();
    double max_val_err = 0.0, max_der_err = 0.0, min_hbond = 1e30;
    const double h = 0.002;
    for (int i = 0; i < n_pts; ++i) {
        double K = K_pts[i];
        double u_ex = U_clr26_exact(K);
        double u_fa = U_clr26_fast(K);
        double ve = fabs(u_fa - u_ex);
        if (ve > max_val_err) max_val_err = ve;
        double d_num = (-U_clr26_fast(K + 2.0*h) + 8.0*U_clr26_fast(K + h)
                        - 8.0*U_clr26_fast(K - h) + U_clr26_fast(K - 2.0*h)) / (12.0 * h);
        double de = fabs(d_num - F26_val(K));
        if (de > max_der_err) max_der_err = de;
        double hb = -K + u_fa - g_hmin_bond;
        if (hb < min_hbond) min_hbond = hb;
    }
    out4[0] = max_val_err;
    out4[1] = max_der_err;
    out4[2] = min_hbond;
    out4[3] = g_hmin_bond;
}

/* ---------------- Exact Wood (1994) S^3 von Mises-Fisher Gibbs Sampler ---------------- */
static void sample_s3_gibbs_wood(
    double kappa, const double h_hat[4],
    uint32_t k0, uint32_t k1, uint32_t c_hi, uint32_t c_lo, uint32_t *sub_ctr,
    double q_out[4]
) {
    const double d1 = 3.0;
    double b = d1 / (2.0 * kappa + sqrt(4.0 * kappa * kappa + d1 * d1));
    double x0 = (1.0 - b) / (1.0 + b);
    double c_val = kappa * x0 + d1 * log(1.0 - x0 * x0);
    double t = 0.0;
    while (1) {
        uint32_t r1[4], r2[4];
        philox4x32_10(c_lo, c_hi, (*sub_ctr)++, 0x517cc1b7u, k0, k1, r1);
        philox4x32_10(c_lo, c_hi, (*sub_ctr)++, 0x85ebca6bu, k0, k1, r2);
        double e1 = -log(u01(r1[0]));
        double e2 = -log(u01(r1[1]));
        double g1 = sqrt(-2.0 * log(u01(r1[2]))) * cos(2.0 * M_PI * u01(r1[3]));
        double g2 = sqrt(-2.0 * log(u01(r2[0]))) * cos(2.0 * M_PI * u01(r2[1]));
        double gam1 = e1 + 0.5 * g1 * g1;
        double gam2 = e2 + 0.5 * g2 * g2;
        double z = gam1 / (gam1 + gam2);
        double w = (1.0 - (1.0 + b) * z) / (1.0 - (1.0 - b) * z);
        if (kappa * w + d1 * log(1.0 - x0 * w) - c_val >= log(u01(r2[2]))) {
            t = w;
            break;
        }
    }
    double v[4];
    while (1) {
        uint32_t r[4];
        philox4x32_10(c_lo, c_hi, (*sub_ctr)++, 0x27d4eb2du, k0, k1, r);
        double rad1 = sqrt(-2.0 * log(u01(r[0])));
        double ang1 = 2.0 * M_PI * u01(r[1]);
        double rad2 = sqrt(-2.0 * log(u01(r[2])));
        double ang2 = 2.0 * M_PI * u01(r[3]);
        double g0 = rad1 * cos(ang1), g1 = rad1 * sin(ang1);
        double g2 = rad2 * cos(ang2), g3 = rad2 * sin(ang2);
        double dot = g0*h_hat[0] + g1*h_hat[1] + g2*h_hat[2] + g3*h_hat[3];
        v[0] = g0 - dot*h_hat[0]; v[1] = g1 - dot*h_hat[1];
        v[2] = g2 - dot*h_hat[2]; v[3] = g3 - dot*h_hat[3];
        double vn = sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2] + v[3]*v[3]);
        if (vn > 1e-9) {
            double s = sqrt(fmax(0.0, 1.0 - t * t)) / vn;
            for (int c = 0; c < 4; ++c) q_out[c] = t * h_hat[c] + s * v[c];
            double qn = sqrt(q_out[0]*q_out[0]+q_out[1]*q_out[1]+q_out[2]*q_out[2]+q_out[3]*q_out[3]);
            for (int c = 0; c < 4; ++c) q_out[c] /= qn;
            return;
        }
    }
}

void verify_wood_s3_sampler_cb14b(
    double kappa, int n_samples, uint32_t k0, uint32_t k1, double *out7
) {
    const double h[4]  = { 0.5,  0.5,  0.5,  0.5};
    const double e1[4] = { 0.5, -0.5,  0.5, -0.5};
    const double e2[4] = { 0.5,  0.5, -0.5, -0.5};
    const double e3[4] = { 0.5, -0.5, -0.5,  0.5};
    double st = 0.0, st2 = 0.0, m[3] = {0,0,0}, vv[3] = {0,0,0}, cc[3] = {0,0,0};
    double max_ne = 0.0;
    for (int i = 0; i < n_samples; ++i) {
        uint32_t sc = 0;
        double q[4];
        sample_s3_gibbs_wood(kappa, h, k0, k1, 0u, (uint32_t)i, &sc, q);
        double qn = sqrt(q[0]*q[0]+q[1]*q[1]+q[2]*q[2]+q[3]*q[3]);
        double ne = fabs(qn - 1.0);
        if (ne > max_ne) max_ne = ne;
        double t  = q[0]*h[0]  + q[1]*h[1]  + q[2]*h[2]  + q[3]*h[3];
        double u1 = q[0]*e1[0] + q[1]*e1[1] + q[2]*e1[2] + q[3]*e1[3];
        double u2 = q[0]*e2[0] + q[1]*e2[1] + q[2]*e2[2] + q[3]*e2[3];
        double u3 = q[0]*e3[0] + q[1]*e3[1] + q[2]*e3[2] + q[3]*e3[3];
        st += t; st2 += t*t;
        m[0] += u1; m[1] += u2; m[2] += u3;
        vv[0] += u1*u1; vv[1] += u2*u2; vv[2] += u3*u3;
        cc[0] += u1*u2; cc[1] += u1*u3; cc[2] += u2*u3;
    }
    double inv = 1.0 / (double)n_samples;
    double mt = st * inv, mt2 = st2 * inv;
    double var_t = fmax(0.0, mt2 - mt*mt);
    double target_v = (1.0 - mt2) / 3.0;
    double max_om = 0.0, max_ov = 0.0, max_oc = 0.0;
    for (int a = 0; a < 3; ++a) {
        double am = fabs(m[a]*inv);
        double av = fabs(vv[a]*inv - target_v);
        double ac = fabs(cc[a]*inv);
        if (am > max_om) max_om = am;
        if (av > max_ov) max_ov = av;
        if (ac > max_oc) max_oc = ac;
    }
    out7[0] = mt; out7[1] = mt2; out7[2] = max_om; out7[3] = max_ov;
    out7[4] = max_oc; out7[5] = max_ne; out7[6] = sqrt(var_t * inv);
}

/* ============================================================================
 * 1. LIVING 26-NEIGHBOR LEBEDEV-26 BATH (PER-BOND s_edge + SITE s_site + u_lat)
 * ============================================================================ */
static const int LEB26_DX[13] = {1, 0, 0,  1,  1, 1,  1, 0,  0,  1,  1,  1,  1};
static const int LEB26_DY[13] = {0, 1, 0,  1, -1, 0,  0, 1,  1,  1,  1, -1, -1};
static const int LEB26_DZ[13] = {0, 0, 1,  0,  0, 1, -1, 1, -1,  1, -1,  1, -1};

static inline double leb26_lambda(int b) {
    if (b < 3) return 2.0 / 7.0;
    if (b < 9) return 4.0 / 35.0;
    return 9.0 / 140.0;
}

static inline double leb26_wdir(int b13) {
    if (b13 < 3) return 1.0 / 21.0;
    if (b13 < 9) return 4.0 / 105.0;
    return 9.0 / 280.0;
}

static inline int leb26_shell(int b) {
    if (b < 3) return 0;
    if (b < 9) return 1;
    return 2;
}

static void build_leb26_nbrs(int L, int *fwd_nbr, int *bwd_nbr) {
    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L);
                for (int b = 0; b < 13; ++b) {
                    int fx = wrap(x + LEB26_DX[b], L);
                    int fy = wrap(y + LEB26_DY[b], L);
                    int fz = wrap(z + LEB26_DZ[b], L);
                    int bx = wrap(x - LEB26_DX[b], L);
                    int by = wrap(y - LEB26_DY[b], L);
                    int bz = wrap(z - LEB26_DZ[b], L);
                    fwd_nbr[13 * i + b] = idx3(fx, fy, fz, L);
                    bwd_nbr[13 * i + b] = idx3(bx, by, bz, L);
                }
            }
        }
    }
}

/* Outputs:
 *   s_edge_out[13*N] : shell-normalized living bond stiffness K_mean[e] / K_init3[shell(b)]
 *   s_site_out[N]    : Lebedev-26 7-design weighted site stiffness sum_{26} w_dir * s_edge
 *   u_lat_out[N]     : pure microscopic lattice excitation energy e_2 + U_clr_tilde >= 0
 *   diag14           : [0..2: K_sh, 3..5: c_sh, 6: min_K, 7: max_K, 8: max_ne,
 *                       9: K_site_mean, 10: first_law_err, 11: K_mean_h1, 12: K_mean_h2,
 *                       13: u_tot_mean]
 */
void run_lebedev26_living_bath_cb14b(
    int L, const double *beta_site, const double *K_init3,
    double eta_dt, int n_therm, int n_prod, int freeze_K,
    uint32_t k0, uint32_t k1,
    double *s_edge_out, double *s_site_out, double *u_lat_out, double *diag14
) {
    init_uclr_table();
    const int N = L * L * L;
    const size_t M = (size_t)13 * (size_t)N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * M);
    double *K_acc = (double *)calloc(M, sizeof(double));
    double *c_acc = (double *)calloc(M, sizeof(double));
    double *c_ep  = (double *)malloc(sizeof(double) * M);
    double *c_end = (double *)malloc(sizeof(double) * M);
    double *u_acc = (double *)calloc((size_t)N, sizeof(double));
    int *fwd_nbr = (int *)malloc(sizeof(int) * M);
    int *bwd_nbr = (int *)malloc(sizeof(int) * M);
    build_leb26_nbrs(L, fwd_nbr, bwd_nbr);

    for (int i = 0; i < N; ++i) {
        q[4*i+0] = 1.0; q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0;
        for (int b = 0; b < 13; ++b) K[13*i + b] = K_init3[leb26_shell(b)];
    }

    double lam[13], wdir[13];
    for (int b = 0; b < 13; ++b) {
        lam[b] = leb26_lambda(b);
        wdir[b] = leb26_wdir(b);
    }

    const int n_tot = n_therm + n_prod;
    const int half_prod = n_prod / 2;
    double min_K = 1e30, max_K = -1e30, max_ne = 0.0;
    double E_start = 0.0, E_end = 0.0, sum_dE_all = 0.0;
    double K_mean_h1 = 0.0, K_mean_h2 = 0.0;

    for (int ep = 0; ep < n_tot; ++ep) {
        if (ep == n_therm) {
            double Et = 0.0;
            for (int i = 0; i < N; ++i) {
                const double *qi = &q[4 * i];
                const int *fn = &fwd_nbr[13 * i];
                for (int b = 0; b < 13; ++b) {
                    int e = 13 * i + b;
                    const double *qj = &q[4 * fn[b]];
                    double dot = qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3];
                    double Ke = freeze_K ? K_init3[leb26_shell(b)] : K[e];
                    Et += lam[b] * (-Ke * dot + U_clr26_fast(Ke));
                }
            }
            E_start = Et;
        }

        memset(c_ep, 0, sizeof(double) * M);

        for (int half = 0; half < 2; ++half) {
            for (int cstep = 0; cstep < 8; ++cstep) {
                int col = (half == 0) ? cstep : (7 - cstep);
                int px = (col >> 2) & 1, py = (col >> 1) & 1, pz = col & 1;
                for (int x = px; x < L; x += 2) {
                    for (int y = py; y < L; y += 2) {
                        for (int z = pz; z < L; z += 2) {
                            int i = idx3(x, y, z, L);
                            double bi = beta_site[i];
                            double h[4] = {0.0, 0.0, 0.0, 0.0};
                            double h_unb[4] = {0.0, 0.0, 0.0, 0.0};
                            const int *fn = &fwd_nbr[13 * i];
                            const int *bn = &bwd_nbr[13 * i];
                            for (int b = 0; b < 13; ++b) {
                                int j = fn[b];
                                double Kf = freeze_K ? K_init3[leb26_shell(b)] : K[13 * i + b];
                                double w_raw = lam[b] * Kf;
                                double w = bi * w_raw;
                                const double *qj = &q[4 * j];
                                h[0] += w * qj[0]; h[1] += w * qj[1];
                                h[2] += w * qj[2]; h[3] += w * qj[3];
                                h_unb[0] += w_raw * qj[0]; h_unb[1] += w_raw * qj[1];
                                h_unb[2] += w_raw * qj[2]; h_unb[3] += w_raw * qj[3];

                                int p = bn[b];
                                double Kb = freeze_K ? K_init3[leb26_shell(b)] : K[13 * p + b];
                                double wb_raw = lam[b] * Kb;
                                double wb = bi * wb_raw;
                                const double *qp = &q[4 * p];
                                h[0] += wb * qp[0]; h[1] += wb * qp[1];
                                h[2] += wb * qp[2]; h[3] += wb * qp[3];
                                h_unb[0] += wb_raw * qp[0]; h_unb[1] += wb_raw * qp[1];
                                h_unb[2] += wb_raw * qp[2]; h_unb[3] += wb_raw * qp[3];
                            }
                            double hn = sqrt(h[0]*h[0] + h[1]*h[1] + h[2]*h[2] + h[3]*h[3]);
                            double h_hat[4] = {1.0, 0.0, 0.0, 0.0};
                            if (hn > 1e-12) {
                                double inv_hn = 1.0 / hn;
                                for (int c = 0; c < 4; ++c) h_hat[c] = h[c] * inv_hn;
                            }
                            double q_old[4] = {q[4*i+0], q[4*i+1], q[4*i+2], q[4*i+3]};
                            uint32_t c_hi = (uint32_t)(ep * 2 + half);
                            uint32_t sc = 0;
                            double q_new[4];
                            sample_s3_gibbs_wood(hn, h_hat, k0, k1, c_hi, (uint32_t)i, &sc, q_new);
                            double qn = sqrt(q_new[0]*q_new[0]+q_new[1]*q_new[1]+q_new[2]*q_new[2]+q_new[3]*q_new[3]);
                            double ne = fabs(qn - 1.0);
                            if (ne > max_ne) max_ne = ne;

                            if (ep >= n_therm) {
                                double dq0 = q_new[0] - q_old[0], dq1 = q_new[1] - q_old[1];
                                double dq2 = q_new[2] - q_old[2], dq3 = q_new[3] - q_old[3];
                                sum_dE_all += -(dq0*h_unb[0] + dq1*h_unb[1] + dq2*h_unb[2] + dq3*h_unb[3]);
                            }
                            for (int c = 0; c < 4; ++c) q[4*i + c] = q_new[c];
                        }
                    }
                }
            }
            for (int i = 0; i < N; ++i) {
                const double *qi = &q[4 * i];
                const int *fn = &fwd_nbr[13 * i];
                for (int b = 0; b < 13; ++b) {
                    const double *qj = &q[4 * fn[b]];
                    double dot = qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3];
                    c_ep[13*i + b] += 0.5 * dot;
                    if (half == 1) c_end[13*i + b] = dot;
                }
            }
        }

        for (int i = 0; i < N; ++i) {
            for (int b = 0; b < 13; ++b) {
                int e = 13 * i + b;
                double ce_avg = c_ep[e];
                double ce_end = c_end[e];
                double Ke = K[e];
                double dK = eta_dt * (ce_avg * bessel_R_su2(Ke) - Ke / 13.0);
                double Kn = Ke + dK;
                if (Kn < 0.05) Kn = 0.05;
                if (Kn > 19.5) Kn = 19.5;
                if (ep >= n_therm && !freeze_K) {
                    sum_dE_all += lam[b] * (-(Kn - Ke) * ce_end + (U_clr26_fast(Kn) - U_clr26_fast(Ke)));
                }
                K[e] = Kn;
            }
        }

        if (ep >= n_therm) {
            double ksum_ep = 0.0;
            for (size_t e = 0; e < M; ++e) {
                double Ke = K[e];
                if (Ke < min_K) min_K = Ke;
                if (Ke > max_K) max_K = Ke;
                K_acc[e] += Ke;
                c_acc[e] += c_end[e];
                ksum_ep += Ke;
            }
            if (ep - n_therm < half_prod) K_mean_h1 += ksum_ep / (double)M;
            else K_mean_h2 += ksum_ep / (double)M;

            for (int i = 0; i < N; ++i) {
                const int *bn = &bwd_nbr[13 * i];
                double e2 = 0.0, u_clr_tilde = 0.0;
                for (int b = 0; b < 13; ++b) {
                    int ef = 13 * i + b;
                    int eb = 13 * bn[b] + b;
                    double Kf = K[ef], cf = c_end[ef];
                    double Kb = K[eb], cb = c_end[eb];
                    e2 += 0.5 * lam[b] * (Kf * (1.0 - cf) + Kb * (1.0 - cb));
                    u_clr_tilde += 0.5 * lam[b] * (
                        (U_clr26_fast(Kf) - Kf - g_hmin_bond) +
                        (U_clr26_fast(Kb) - Kb - g_hmin_bond)
                    );
                }
                u_acc[i] += (e2 + u_clr_tilde);
            }
        }

        if (ep == n_tot - 1) {
            double Et = 0.0;
            for (int i = 0; i < N; ++i) {
                const double *qi = &q[4 * i];
                const int *fn = &fwd_nbr[13 * i];
                for (int b = 0; b < 13; ++b) {
                    int e = 13 * i + b;
                    const double *qj = &q[4 * fn[b]];
                    double dot = qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3];
                    double Ke = freeze_K ? K_init3[leb26_shell(b)] : K[e];
                    Et += lam[b] * (-Ke * dot + U_clr26_fast(Ke));
                }
            }
            E_end = Et;
        }
    }

    double inv_p = 1.0 / (double)n_prod;
    double K_sh[3] = {0.0, 0.0, 0.0}, c_sh[3] = {0.0, 0.0, 0.0};
    long cnt_sh[3] = {0, 0, 0};
    for (int i = 0; i < N; ++i) {
        for (int b = 0; b < 13; ++b) {
            int e = 13 * i + b;
            int sh = leb26_shell(b);
            double Km = K_acc[e] * inv_p;
            double cm = c_acc[e] * inv_p;
            s_edge_out[e] = Km / K_init3[sh];
            K_sh[sh] += Km;
            c_sh[sh] += cm;
            cnt_sh[sh] += 1;
        }
    }
    double u_tot = 0.0, k_mean = 0.0;
    for (int i = 0; i < N; ++i) {
        const int *bn = &bwd_nbr[13 * i];
        double si = 0.0;
        for (int b = 0; b < 13; ++b) {
            int ef = 13 * i + b;
            int eb = 13 * bn[b] + b;
            si += wdir[b] * (s_edge_out[ef] + s_edge_out[eb]);
        }
        s_site_out[i] = si;
        u_lat_out[i] = u_acc[i] * inv_p;
        u_tot += u_lat_out[i];
    }
    for (int sh = 0; sh < 3; ++sh) {
        K_sh[sh] /= (double)cnt_sh[sh];
        c_sh[sh] /= (double)cnt_sh[sh];
    }
    k_mean = (2.0 / 7.0) * K_sh[0] + (16.0 / 35.0) * K_sh[1] + (9.0 / 35.0) * K_sh[2];

    diag14[0] = K_sh[0]; diag14[1] = K_sh[1]; diag14[2] = K_sh[2];
    diag14[3] = c_sh[0]; diag14[4] = c_sh[1]; diag14[5] = c_sh[2];
    diag14[6] = min_K; diag14[7] = max_K; diag14[8] = max_ne;
    diag14[9] = k_mean;
    diag14[10] = fabs((E_end - E_start) - sum_dE_all);
    diag14[11] = K_mean_h1 / (double)half_prod;
    diag14[12] = K_mean_h2 / (double)(n_prod - half_prod);
    diag14[13] = u_tot;

    free(q); free(K); free(K_acc); free(c_acc); free(c_ep); free(c_end);
    free(u_acc); free(fwd_nbr); free(bwd_nbr);
}

/* ============================================================================
 * 2. FULL-ENERGY (E0+E2+E4) 3D B=-1 SKYRMION RELAXER
 * ============================================================================ */
static inline double qdist2_half(const double *a, const double *b) {
    double d0=a[0]-b[0], d1=a[1]-b[1], d2=a[2]-b[2], d3=a[3]-b[3];
    return 0.5*(d0*d0+d1*d1+d2*d2+d3*d3);
}

static inline void qcross4(
    const double *qi, const double *q1, const double *q2, double wp,
    double *E4, double *gi, double *g1, double *g2
) {
    double d1[4], d2[4];
    for (int c=0;c<4;++c){ d1[c]=q1[c]-qi[c]; d2[c]=q2[c]-qi[c]; }
    double n1 = d1[0]*d1[0]+d1[1]*d1[1]+d1[2]*d1[2]+d1[3]*d1[3];
    double n2 = d2[0]*d2[0]+d2[1]*d2[1]+d2[2]*d2[2]+d2[3]*d2[3];
    double d12 = d1[0]*d2[0]+d1[1]*d2[1]+d1[2]*d2[2]+d1[3]*d2[3];
    *E4 += wp * (n1 * n2 - d12 * d12);
    for (int c=0;c<4;++c) {
        double c1 = 2.0 * wp * (n2 * d1[c] - d12 * d2[c]);
        double c2 = 2.0 * wp * (n1 * d2[c] - d12 * d1[c]);
        g1[c] += c1; g2[c] += c2; gi[c] -= (c1 + c2);
    }
}

static void eval_grad_E_sky(
    int L, double e4, double m2, const double *q, double *g,
    double *E2_out, double *E4_out, double *E0_out
) {
    const int N = L*L*L;
    memset(g, 0, sizeof(double)*4*(size_t)N);
    double E2=0.0, E4=0.0, E0=0.0;
    const double wp = 0.25 * e4;
    static const int pmu[3] = {0, 0, 1}, pnu[3] = {1, 2, 2};
    for (int x=0;x<L;++x) {
        int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
        for (int y=0;y<L;++y) {
            int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
            for (int z=0;z<L;++z) {
                int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                int i = idx3(x,y,z,L);
                int n3[3] = {idx3(xp,y,z,L), idx3(x,yp,z,L), idx3(x,y,zp,L)};
                int n6[6] = {idx3(xm,y,z,L), idx3(xp,y,z,L), idx3(x,ym,z,L),
                             idx3(x,yp,z,L), idx3(x,y,zm,L), idx3(x,y,zp,L)};
                const double *qi = &q[4*i];
                double *gi = &g[4*i];
                E0 += m2 * (1.0 - qi[0]);
                gi[0] -= m2;
                for (int d=0;d<3;++d) {
                    int j = n3[d];
                    const double *qj = &q[4*j];
                    double *gj = &g[4*j];
                    E2 += qdist2_half(qi, qj);
                    for (int c=0;c<4;++c) {
                        double df = qi[c] - qj[c];
                        gi[c] += df; gj[c] -= df;
                    }
                }
                if (e4 > 0.0) {
                    for (int pl=0;pl<3;++pl)
                        for (int sm=0;sm<2;++sm)
                            for (int sn=0;sn<2;++sn)
                                qcross4(qi, &q[4*n6[2*pmu[pl]+sm]], &q[4*n6[2*pnu[pl]+sn]], wp,
                                        &E4, gi, &g[4*n6[2*pmu[pl]+sm]], &g[4*n6[2*pnu[pl]+sn]]);
                }
            }
        }
    }
    for (int i=0;i<N;++i) {
        const double *qi=&q[4*i]; double *gi=&g[4*i];
        double d = qi[0]*gi[0]+qi[1]*gi[1]+qi[2]*gi[2]+qi[3]*gi[3];
        for (int c=0;c<4;++c) gi[c] -= d * qi[c];
    }
    *E2_out=E2; *E4_out=E4; *E0_out=E0;
}

static double det4_sky(const double a[4], const double b[4], const double c[4], const double d[4]) {
    double m00=a[0],m01=a[1],m02=a[2],m03=a[3];
    double m10=b[0],m11=b[1],m12=b[2],m13=b[3];
    double m20=c[0],m21=c[1],m22=c[2],m23=c[3];
    double m30=d[0],m31=d[1],m32=d[2],m33=d[3];
    double s0=m00*m11-m01*m10, s1=m00*m12-m02*m10, s2=m00*m13-m03*m10;
    double s3=m01*m12-m02*m11, s4=m01*m13-m03*m11, s5=m02*m13-m03*m12;
    double c5=m22*m33-m23*m32, c4=m21*m33-m23*m31, c3=m21*m32-m22*m31;
    double c2=m20*m33-m23*m30, c1=m20*m32-m22*m30, c0=m20*m31-m21*m30;
    return s0*c5 - s1*c4 + s2*c3 + s3*c2 - s4*c1 + s5*c0;
}

static int tet_covers(const double *a, const double *b, const double *c, const double *d, const double *t) {
    double D = det4_sky(a, b, c, d);
    if (fabs(D) < 1e-15) return 0;
    double s = (D > 0.0) ? 1.0 : -1.0;
    if (s * det4_sky(t, b, c, d) <= 0.0) return 0;
    if (s * det4_sky(a, t, c, d) <= 0.0) return 0;
    if (s * det4_sky(a, b, t, d) <= 0.0) return 0;
    if (s * det4_sky(a, b, c, t) <= 0.0) return 0;
    return (D > 0.0) ? 1 : -1;
}

static int compute_skyrmion_baryon(int L, const double *q) {
    static const int perms[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    static const double tgt[4] = {0.0, 0.6, 0.8, 0.0};
    int B = 0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int c0[3] = {x, y, z};
                for (int p = 0; p < 6; ++p) {
                    int sgn = (p == 0 || p == 3 || p == 4) ? 1 : -1;
                    int vtx[4][3];
                    vtx[0][0]=c0[0]; vtx[0][1]=c0[1]; vtx[0][2]=c0[2];
                    for (int k=1;k<=3;++k) {
                        vtx[k][0]=vtx[k-1][0]; vtx[k][1]=vtx[k-1][1]; vtx[k][2]=vtx[k-1][2];
                        int ax = perms[p][k-1];
                        if (ax==0) vtx[k][0]=xp; else if (ax==1) vtx[k][1]=yp; else vtx[k][2]=zp;
                    }
                    int i0 = idx3(vtx[0][0],vtx[0][1],vtx[0][2],L);
                    int i1 = idx3(vtx[1][0],vtx[1][1],vtx[1][2],L);
                    int i2 = idx3(vtx[2][0],vtx[2][1],vtx[2][2],L);
                    int i3 = idx3(vtx[3][0],vtx[3][1],vtx[3][2],L);
                    B += sgn * tet_covers(&q[4*i0], &q[4*i1], &q[4*i2], &q[4*i3], tgt);
                }
            }
        }
    }
    return B;
}

void relax_skyrmion_cb14b(
    int L, double e4, double m2, double R0, int n_steps, double step_dt,
    double *etot_out, double *diag7
) {
    const int N = L*L*L;
    double *q = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *g = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *v = (double *)calloc(4*(size_t)N, sizeof(double));
    const double halfL = 0.5 * (double)L;

    for (int x=0;x<L;++x) {
        double dx = (double)x - halfL;
        if (dx > halfL) dx -= (double)L;
        if (dx < -halfL) dx += (double)L;
        for (int y=0;y<L;++y) {
            double dy = (double)y - halfL;
            if (dy > halfL) dy -= (double)L;
            if (dy < -halfL) dy += (double)L;
            for (int z=0;z<L;++z) {
                double dz = (double)z - halfL;
                if (dz > halfL) dz -= (double)L;
                if (dz < -halfL) dz += (double)L;
                int i = idx3(x,y,z,L);
                double r = sqrt(dx*dx + dy*dy + dz*dz);
                double f = M_PI * exp(-r / R0);
                double sf = sin(f);
                q[4*i+0] = cos(f);
                if (r > 1e-12) {
                    q[4*i+1] = sf * dx / r; q[4*i+2] = sf * dy / r; q[4*i+3] = sf * dz / r;
                } else {
                    q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0;
                }
            }
        }
    }

    double E2=0.0, E4=0.0, E0=0.0, max_g=1.0;
    for (int st=0; st<n_steps; ++st) {
        eval_grad_E_sky(L, e4, m2, q, g, &E2, &E4, &E0);
        double gv = 0.0; max_g = 0.0;
        for (int i=0;i<N;++i) {
            double gn = sqrt(g[4*i]*g[4*i]+g[4*i+1]*g[4*i+1]+g[4*i+2]*g[4*i+2]+g[4*i+3]*g[4*i+3]);
            if (gn > max_g) max_g = gn;
            for (int c=0;c<4;++c) gv += g[4*i+c] * v[4*i+c];
        }
        if (max_g < 1e-7) break;
        if (gv > 0.0) memset(v, 0, sizeof(double)*4*(size_t)N);
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) v[4*i+c] = 0.92 * v[4*i+c] - step_dt * g[4*i+c];
            double qn = 0.0;
            for (int c=0;c<4;++c) { q[4*i+c] += v[4*i+c]; qn += q[4*i+c]*q[4*i+c]; }
            double inv = 1.0 / sqrt(qn);
            for (int c=0;c<4;++c) q[4*i+c] *= inv;
        }
    }
    eval_grad_E_sky(L, e4, m2, q, g, &E2, &E4, &E0);
    max_g = 0.0;
    for (int i=0;i<N;++i) {
        double gn = sqrt(g[4*i]*g[4*i]+g[4*i+1]*g[4*i+1]+g[4*i+2]*g[4*i+2]+g[4*i+3]*g[4*i+3]);
        if (gn > max_g) max_g = gn;
    }

    const double wp = 0.25 * e4;
    static const int pmu[3] = {0, 0, 1}, pnu[3] = {1, 2, 2};
    double sum_raw = 0.0;
    for (int x=0;x<L;++x) {
        int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
        for (int y=0;y<L;++y) {
            int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
            for (int z=0;z<L;++z) {
                int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                int i = idx3(x,y,z,L);
                const double *qi = &q[4*i];
                double loc0 = m2 * (1.0 - qi[0]);
                double loc2 = 0.0, loc4 = 0.0;
                int n6[6] = {idx3(xm,y,z,L), idx3(xp,y,z,L), idx3(x,ym,z,L),
                             idx3(x,yp,z,L), idx3(x,y,zm,L), idx3(x,y,zp,L)};
                for (int d=0;d<6;++d) loc2 += 0.5 * qdist2_half(qi, &q[4*n6[d]]);
                if (e4 > 0.0) {
                    for (int pl=0;pl<3;++pl)
                        for (int sm=0;sm<2;++sm)
                            for (int sn=0;sn<2;++sn) {
                                const double *q1 = &q[4*n6[2*pmu[pl]+sm]];
                                const double *q2 = &q[4*n6[2*pnu[pl]+sn]];
                                double d1[4], d2[4];
                                for (int c=0;c<4;++c){ d1[c]=q1[c]-qi[c]; d2[c]=q2[c]-qi[c]; }
                                double n1=d1[0]*d1[0]+d1[1]*d1[1]+d1[2]*d1[2]+d1[3]*d1[3];
                                double n2=d2[0]*d2[0]+d2[1]*d2[1]+d2[2]*d2[2]+d2[3]*d2[3];
                                double d12=d1[0]*d2[0]+d1[1]*d2[1]+d1[2]*d2[2]+d1[3]*d2[3];
                                loc4 += wp * (n1*n2 - d12*d12);
                            }
                }
                etot_out[i] = loc0 + loc2 + loc4;
                sum_raw += etot_out[i];
            }
        }
    }
    int B = compute_skyrmion_baryon(L, q);
    diag7[0] = E2 + E4 + E0;
    diag7[1] = max_g;
    diag7[2] = (double)B;
    diag7[3] = E0; diag7[4] = E2; diag7[5] = E4; diag7[6] = sum_raw;
    free(q); free(g); free(v);
}

/* ============================================================================
 * 3. PURE MICROSCOPIC 26-DIRECTED-BOND-SPRING HAMILTONIAN & REAL-SPACE PCG SCHUR
 * ============================================================================ */
typedef struct {
    int dx[26], dy[26], dz[26];
    int e13[26], is_fwd[26];
    double r[26], inv_r[26], inv_r2[26], w[26];
    double dhat[26][3];
    double voigt[26][6];
} Bond26Table;

static void init_bond26_table(Bond26Table *tb) {
    const double s2 = sqrt(2.0);
    for (int e = 0; e < 13; ++e) {
        double dx = (double)LEB26_DX[e];
        double dy = (double)LEB26_DY[e];
        double dz = (double)LEB26_DZ[e];
        double r2 = dx*dx + dy*dy + dz*dz;
        double r = sqrt(r2);
        double w = leb26_wdir(e);
        for (int sgn = 0; sgn < 2; ++sgn) {
            int b = 2 * e + sgn;
            double sig = (sgn == 0) ? 1.0 : -1.0;
            tb->dx[b] = (sgn == 0) ? LEB26_DX[e] : -LEB26_DX[e];
            tb->dy[b] = (sgn == 0) ? LEB26_DY[e] : -LEB26_DY[e];
            tb->dz[b] = (sgn == 0) ? LEB26_DZ[e] : -LEB26_DZ[e];
            tb->e13[b] = e;
            tb->is_fwd[b] = (sgn == 0) ? 1 : 0;
            tb->r[b] = r;
            tb->inv_r[b] = 1.0 / r;
            tb->inv_r2[b] = 1.0 / r2;
            tb->w[b] = w;
            double ux = sig * dx / r, uy = sig * dy / r, uz = sig * dz / r;
            tb->dhat[b][0] = ux; tb->dhat[b][1] = uy; tb->dhat[b][2] = uz;
            tb->voigt[b][0] = ux * ux;
            tb->voigt[b][1] = uy * uy;
            tb->voigt[b][2] = uz * uz;
            tb->voigt[b][3] = s2 * ux * uy;
            tb->voigt[b][4] = s2 * ux * uz;
            tb->voigt[b][5] = s2 * uy * uz;
        }
    }
}

typedef struct {
    int L, N;
    Bond26Table tb;
    int *nbr26;     /* [26 * N]: j = i + d_b */
    int *s_idx26;   /* [26 * N]: index into s_edge[13 * N] for undirected edge (i, j) */
    double *eps;    /* [26 * N] */
    double *eb;     /* [N] */
    double *geps;   /* [26 * N] */
    double *geb;    /* [N] */
    /* Separable 3D DFT & PCG scratch buffers */
    double *cos_tbl; /* [L * L] */
    double *sin_tbl; /* [L * L] */
    double *fr;      /* [3 * N] */
    double *fi;      /* [3 * N] */
    double *zr;      /* [3 * N] */
    double *zi;      /* [3 * N] */
    double *tr1;     /* [N] */
    double *ti1;     /* [N] */
    double *tr2;     /* [N] */
    double *ti2;     /* [N] */
    double *pcg_r;   /* [3 * N] */
    double *pcg_z;   /* [3 * N] */
    double *pcg_p;   /* [3 * N] */
    double *pcg_Ap;  /* [3 * N] */
} MicroWork;

static void micro_work_init(MicroWork *wk, int L) {
    wk->L = L;
    wk->N = L * L * L;
    const size_t N = (size_t)wk->N;
    init_bond26_table(&wk->tb);
    wk->nbr26 = (int *)malloc(sizeof(int) * 26 * N);
    wk->s_idx26 = (int *)malloc(sizeof(int) * 26 * N);
    wk->eps  = (double *)malloc(sizeof(double) * 26 * N);
    wk->eb   = (double *)malloc(sizeof(double) * N);
    wk->geps = (double *)malloc(sizeof(double) * 26 * N);
    wk->geb  = (double *)malloc(sizeof(double) * N);
    wk->cos_tbl = (double *)malloc(sizeof(double) * (size_t)(L * L));
    wk->sin_tbl = (double *)malloc(sizeof(double) * (size_t)(L * L));
    wk->fr  = (double *)malloc(sizeof(double) * 3 * N);
    wk->fi  = (double *)malloc(sizeof(double) * 3 * N);
    wk->zr  = (double *)malloc(sizeof(double) * 3 * N);
    wk->zi  = (double *)malloc(sizeof(double) * 3 * N);
    wk->tr1 = (double *)malloc(sizeof(double) * N);
    wk->ti1 = (double *)malloc(sizeof(double) * N);
    wk->tr2 = (double *)malloc(sizeof(double) * N);
    wk->ti2 = (double *)malloc(sizeof(double) * N);
    wk->pcg_r  = (double *)malloc(sizeof(double) * 3 * N);
    wk->pcg_z  = (double *)malloc(sizeof(double) * 3 * N);
    wk->pcg_p  = (double *)malloc(sizeof(double) * 3 * N);
    wk->pcg_Ap = (double *)malloc(sizeof(double) * 3 * N);

    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L);
                for (int b = 0; b < 26; ++b) {
                    int nx = wrap(x + wk->tb.dx[b], L);
                    int ny = wrap(y + wk->tb.dy[b], L);
                    int nz = wrap(z + wk->tb.dz[b], L);
                    int j = idx3(nx, ny, nz, L);
                    wk->nbr26[(size_t)b * N + (size_t)i] = j;
                    int e13 = wk->tb.e13[b];
                    /* Undirected edge stiffness lives at forward endpoint */
                    wk->s_idx26[(size_t)b * N + (size_t)i] = wk->tb.is_fwd[b] ? (13 * i + e13) : (13 * j + e13);
                }
            }
        }
    }
    const double twopi_L = 2.0 * M_PI / (double)L;
    for (int k = 0; k < L; ++k) {
        for (int n = 0; n < L; ++n) {
            double ang = twopi_L * (double)(k * n);
            wk->cos_tbl[k * L + n] = cos(ang);
            wk->sin_tbl[k * L + n] = sin(ang);
        }
    }
}

static void micro_work_free(MicroWork *wk) {
    free(wk->nbr26); free(wk->s_idx26);
    free(wk->eps); free(wk->eb); free(wk->geps); free(wk->geb);
    free(wk->cos_tbl); free(wk->sin_tbl);
    free(wk->fr); free(wk->fi); free(wk->zr); free(wk->zi);
    free(wk->tr1); free(wk->ti1); free(wk->tr2); free(wk->ti2);
    free(wk->pcg_r); free(wk->pcg_z); free(wk->pcg_p); free(wk->pcg_Ap);
}

/* Core exact real-space gradient of H_micro[h, u; s_edge, beta_vol, ms2, eps0, c_norm]
 * h: [6 * N] (or NULL if h === 0), u: [3 * N], s_edge: [13 * N] (or NULL for uniform 1.0)
 * eps0: [26 * N] plastic rest strain (or NULL for 0)
 * Computes V, gh[6*N] (if non-NULL), gu[3*N] (if non-NULL), and optionally leaves eps[26*N] in wk->eps.
 */
static double grad_hu_micro_internal(
    MicroWork *wk, const double *h, const double *u, const double *s_edge,
    const double *eps0, double beta_vol, double ms2, double c_norm,
    double *gh, double *gu
) {
    const int N = wk->N;
    const size_t Nz = (size_t)N;
    const Bond26Table *tb = &wk->tb;
    double *eps = wk->eps;
    double *eb  = wk->eb;
    double *geps = wk->geps;
    double *geb  = wk->geb;

    memset(eb, 0, sizeof(double) * Nz);
    for (int b = 0; b < 26; ++b) {
        const int *nbr = wk->nbr26 + (size_t)b * Nz;
        double *epb = eps + (size_t)b * Nz;
        const double *vb = tb->voigt[b];
        const double ux = tb->dhat[b][0] * tb->inv_r[b];
        const double uy = tb->dhat[b][1] * tb->inv_r[b];
        const double uz = tb->dhat[b][2] * tb->inv_r[b];
        const double wb = tb->w[b];
        if (h != NULL) {
            const double *h0 = h + 0*Nz, *h1 = h + 1*Nz, *h2 = h + 2*Nz;
            const double *h3 = h + 3*Nz, *h4 = h + 4*Nz, *h5 = h + 5*Nz;
            const double *u0 = u + 0*Nz, *u1 = u + 1*Nz, *u2 = u + 2*Nz;
            for (int i = 0; i < N; ++i) {
                int j = nbr[i];
                double eh = vb[0]*h0[i] + vb[1]*h1[i] + vb[2]*h2[i]
                          + vb[3]*h3[i] + vb[4]*h4[i] + vb[5]*h5[i];
                double eu = ux*(u0[j] - u0[i]) + uy*(u1[j] - u1[i]) + uz*(u2[j] - u2[i]);
                double val = eh - eu;
                epb[i] = val;
                eb[i] += wb * val;
            }
        } else {
            const double *u0 = u + 0*Nz, *u1 = u + 1*Nz, *u2 = u + 2*Nz;
            for (int i = 0; i < N; ++i) {
                int j = nbr[i];
                double val = -(ux*(u0[j] - u0[i]) + uy*(u1[j] - u1[i]) + uz*(u2[j] - u2[i]));
                epb[i] = val;
                eb[i] += wb * val;
            }
        }
    }

    memset(geps, 0, sizeof(double) * 26 * Nz);
    memset(geb,  0, sizeof(double) * Nz);
    double V = 0.0;
    for (int b = 0; b < 26; ++b) {
        const int *nbr = wk->nbr26 + (size_t)b * Nz;
        const int *sidx = wk->s_idx26 + (size_t)b * Nz;
        const double *epb = eps + (size_t)b * Nz;
        double *gepb = geps + (size_t)b * Nz;
        const double c_curv = c_norm * tb->w[b] * tb->inv_r2[b];
        const double c_ms   = c_norm * tb->w[b] * ms2;
        const double *ep0b  = (eps0 != NULL) ? (eps0 + (size_t)b * Nz) : NULL;
        for (int i = 0; i < N; ++i) {
            int j = nbr[i];
            double se = (s_edge != NULL) ? s_edge[sidx[i]] : 1.0;
            double fac = c_curv * se;
            double ded = (epb[j] - eb[j]) - (epb[i] - eb[i]);
            double deb = eb[j] - eb[i];
            V += 0.5 * fac * (ded * ded + beta_vol * deb * deb);
            double fd = fac * ded;
            double fb = fac * beta_vol * deb;
            gepb[i] -= fd;
            gepb[j] += fd;
            geb[i]  -= (fb - fd);
            geb[j]  += (fb - fd);
            if (ms2 > 0.0) {
                double diff = epb[i] - ((ep0b != NULL) ? ep0b[i] : 0.0);
                double fms = c_ms * se;
                V += 0.5 * fms * diff * diff;
                gepb[i] += fms * diff;
            }
        }
    }

    if (gh != NULL) memset(gh, 0, sizeof(double) * 6 * Nz);
    if (gu != NULL) memset(gu, 0, sizeof(double) * 3 * Nz);
    for (int b = 0; b < 26; ++b) {
        const int *nbr = wk->nbr26 + (size_t)b * Nz;
        const double *gepb = geps + (size_t)b * Nz;
        const double *vb = tb->voigt[b];
        const double ux = tb->dhat[b][0] * tb->inv_r[b];
        const double uy = tb->dhat[b][1] * tb->inv_r[b];
        const double uz = tb->dhat[b][2] * tb->inv_r[b];
        const double wb = tb->w[b];
        if (gh != NULL && gu != NULL) {
            double *gh0 = gh+0*Nz, *gh1 = gh+1*Nz, *gh2 = gh+2*Nz;
            double *gh3 = gh+3*Nz, *gh4 = gh+4*Nz, *gh5 = gh+5*Nz;
            double *gu0 = gu+0*Nz, *gu1 = gu+1*Nz, *gu2 = gu+2*Nz;
            for (int i = 0; i < N; ++i) {
                int j = nbr[i];
                double ge = gepb[i] + wb * geb[i];
                gh0[i] += vb[0]*ge; gh1[i] += vb[1]*ge; gh2[i] += vb[2]*ge;
                gh3[i] += vb[3]*ge; gh4[i] += vb[4]*ge; gh5[i] += vb[5]*ge;
                gu0[i] += ux * ge; gu0[j] -= ux * ge;
                gu1[i] += uy * ge; gu1[j] -= uy * ge;
                gu2[i] += uz * ge; gu2[j] -= uz * ge;
            }
        } else if (gu != NULL) {
            double *gu0 = gu+0*Nz, *gu1 = gu+1*Nz, *gu2 = gu+2*Nz;
            for (int i = 0; i < N; ++i) {
                int j = nbr[i];
                double ge = gepb[i] + wb * geb[i];
                gu0[i] += ux * ge; gu0[j] -= ux * ge;
                gu1[i] += uy * ge; gu1[j] -= uy * ge;
                gu2[i] += uz * ge; gu2[j] -= uz * ge;
            }
        } else if (gh != NULL) {
            double *gh0 = gh+0*Nz, *gh1 = gh+1*Nz, *gh2 = gh+2*Nz;
            double *gh3 = gh+3*Nz, *gh4 = gh+4*Nz, *gh5 = gh+5*Nz;
            for (int i = 0; i < N; ++i) {
                double ge = gepb[i] + wb * geb[i];
                gh0[i] += vb[0]*ge; gh1[i] += vb[1]*ge; gh2[i] += vb[2]*ge;
                gh3[i] += vb[3]*ge; gh4[i] += vb[4]*ge; gh5[i] += vb[5]*ge;
            }
        }
    }
    return V;
}

void eval_grad_hu_micro_cb14b(
    int L, const double *h, const double *u, const double *s_edge,
    double beta_vol, double ms2, double c_norm,
    double *gh_out, double *gu_out, double *V_out
) {
    MicroWork wk;
    micro_work_init(&wk, L);
    *V_out = grad_hu_micro_internal(&wk, h, u, s_edge, NULL, beta_vol, ms2, c_norm, gh_out, gu_out);
    micro_work_free(&wk);
}

/* Exact real-space 26-bond-spring Euler-Lagrange residual check for 10-field (h, u, Phi) */
void eval_10field_residual_cb14b(
    int L, const double *h, const double *u, const double *Phi, const double *rho,
    double beta_vol, double ms2, double kappa_phi, double *out3
) {
    MicroWork wk;
    micro_work_init(&wk, L);
    const int N = wk.N;
    const size_t Nz = (size_t)N;
    const Bond26Table *tb = &wk.tb;
    double *gh = (double *)calloc(6 * Nz, sizeof(double));
    double *gu = (double *)calloc(3 * Nz, sizeof(double));
    double *gPhi = (double *)calloc(Nz, sizeof(double));

    /* First compute pure spatial (h, u) gradient (c_norm = 1.0) */
    grad_hu_micro_internal(&wk, h, u, NULL, NULL, beta_vol, ms2, 1.0, gh, gu);

    /* Add lapse cross-coupling: +kappa_phi * sum_{i,b} (w_b/r_b^2) (D_b Phi) D_b((4/5)*eb - ed) */
    double *geps = wk.geps;
    double *geb  = wk.geb;
    memset(geps, 0, sizeof(double) * 26 * Nz);
    memset(geb,  0, sizeof(double) * Nz);
    for (int b = 0; b < 26; ++b) {
        const int *nbr = wk.nbr26 + (size_t)b * Nz;
        const double *epb = wk.eps + (size_t)b * Nz;
        double *gepb = geps + (size_t)b * Nz;
        double fac = kappa_phi * tb->w[b] * tb->inv_r2[b];
        for (int i = 0; i < N; ++i) {
            int j = nbr[i];
            double dPhi = Phi[j] - Phi[i];
            double ded  = (epb[j] - wk.eb[j]) - (epb[i] - wk.eb[i]);
            double deb  = wk.eb[j] - wk.eb[i];
            /* Variation w.r.t. Phi: fac * D_b^T D_b((4/5)*eb - ed) */
            double fphi = fac * (0.8 * deb - ded);
            gPhi[i] -= fphi;
            gPhi[j] += fphi;
            /* Variation w.r.t. ed: -fac * D_b^T D_b Phi */
            double fed = -fac * dPhi;
            /* Variation w.r.t. eb: +0.8 * fac * D_b^T D_b Phi */
            double feb =  0.8 * fac * dPhi;
            gepb[i] -= fed;
            gepb[j] += fed;
            geb[i]  -= (feb - fed);
            geb[j]  += (feb - fed);
        }
    }
    for (int b = 0; b < 26; ++b) {
        const int *nbr = wk.nbr26 + (size_t)b * Nz;
        const double *gepb = geps + (size_t)b * Nz;
        const double *vb = tb->voigt[b];
        const double ux = tb->dhat[b][0] * tb->inv_r[b];
        const double uy = tb->dhat[b][1] * tb->inv_r[b];
        const double uz = tb->dhat[b][2] * tb->inv_r[b];
        const double wb = tb->w[b];
        for (int i = 0; i < N; ++i) {
            int j = nbr[i];
            double ge = gepb[i] + wb * geb[i];
            for (int c = 0; c < 6; ++c) gh[(size_t)c * Nz + (size_t)i] += vb[c] * ge;
            gu[0*Nz + (size_t)i] += ux * ge; gu[0*Nz + (size_t)j] -= ux * ge;
            gu[1*Nz + (size_t)i] += uy * ge; gu[1*Nz + (size_t)j] -= uy * ge;
            gu[2*Nz + (size_t)i] += uz * ge; gu[2*Nz + (size_t)j] -= uz * ge;
        }
    }
    double mh = 0.0, mu = 0.0, mp = 0.0;
    for (size_t k = 0; k < 6 * Nz; ++k) { double a = fabs(gh[k]); if (a > mh) mh = a; }
    for (size_t k = 0; k < 3 * Nz; ++k) { double a = fabs(gu[k]); if (a > mu) mu = a; }
    for (size_t k = 0; k < Nz; ++k) { double a = fabs(gPhi[k] + rho[k]); if (a > mp) mp = a; }
    out3[0] = mh; out3[1] = mu; out3[2] = mp;
    free(gh); free(gu); free(gPhi);
    micro_work_free(&wk);
}

/* Fast exact 8-point radix-2 FFT (sgn = -1 forward, +1 inverse) */
static inline void fft8_c99(
    const double xr[8], const double xi[8], double yr[8], double yi[8], double sgn
) {
    /* Bit-reversed pairs: (0,4), (2,6), (1,5), (3,7) */
    double a0r = xr[0]+xr[4], a0i = xi[0]+xi[4], a1r = xr[0]-xr[4], a1i = xi[0]-xi[4];
    double a2r = xr[2]+xr[6], a2i = xi[2]+xi[6], a3r = xr[2]-xr[6], a3i = xi[2]-xi[6];
    double a4r = xr[1]+xr[5], a4i = xi[1]+xi[5], a5r = xr[1]-xr[5], a5i = xi[1]-xi[5];
    double a6r = xr[3]+xr[7], a6i = xi[3]+xi[7], a7r = xr[3]-xr[7], a7i = xi[3]-xi[7];
    /* Stage 2: multiply odd second half by (sgn * i): (r, i) -> (-sgn*i, sgn*r) */
    double b0r = a0r+a2r, b0i = a0i+a2i, b2r = a0r-a2r, b2i = a0i-a2i;
    double t3r = -sgn*a3i, t3i = sgn*a3r;
    double b1r = a1r+t3r, b1i = a1i+t3i, b3r = a1r-t3r, b3i = a1i-t3i;
    double b4r = a4r+a6r, b4i = a4i+a6i, b6r = a4r-a6r, b6i = a4i-a6i;
    double t7r = -sgn*a7i, t7i = sgn*a7r;
    double b5r = a5r+t7r, b5i = a5i+t7i, b7r = a5r-t7r, b7i = a5i-t7i;
    /* Stage 3: twiddles W8^k = exp(i*sgn*pi*k/4) for k=0,1,2,3 */
    const double h = 0.70710678118654752440;
    double u5r = h*(b5r - sgn*b5i), u5i = h*(b5i + sgn*b5r);
    double u6r = -sgn*b6i,          u6i = sgn*b6r;
    double u7r = h*(-b7r - sgn*b7i), u7i = h*(-b7i + sgn*b7r);
    yr[0] = b0r+b4r; yi[0] = b0i+b4i; yr[4] = b0r-b4r; yi[4] = b0i-b4i;
    yr[1] = b1r+u5r; yi[1] = b1i+u5i; yr[5] = b1r-u5r; yi[5] = b1i-u5i;
    yr[2] = b2r+u6r; yi[2] = b2i+u6i; yr[6] = b2r-u6r; yi[6] = b2i-u6i;
    yr[3] = b3r+u7r; yi[3] = b3i+u7i; yr[7] = b3r-u7r; yi[7] = b3i-u7i;
}

/* Fast exact 24-point radix-3 x radix-8 FFT using precomputed wk->cos_tbl/sin_tbl */
static inline void fft24_c99(
    const MicroWork *wk, const double xr[24], const double xi[24],
    double yr[24], double yi[24], double sgn
) {
    double ar[8], ai[8], f0r[8], f0i[8], f1r[8], f1i[8], f2r[8], f2i[8];
    for (int m = 0; m < 8; ++m) { ar[m] = xr[3*m + 0]; ai[m] = xi[3*m + 0]; }
    fft8_c99(ar, ai, f0r, f0i, sgn);
    for (int m = 0; m < 8; ++m) { ar[m] = xr[3*m + 1]; ai[m] = xi[3*m + 1]; }
    fft8_c99(ar, ai, f1r, f1i, sgn);
    for (int m = 0; m < 8; ++m) { ar[m] = xr[3*m + 2]; ai[m] = xi[3*m + 2]; }
    fft8_c99(ar, ai, f2r, f2i, sgn);
    const double *ct = wk->cos_tbl;
    const double *st = wk->sin_tbl;
    const double s3 = sgn * 0.86602540378443864676;
    for (int p = 0; p < 8; ++p) {
        double c1 = ct[p * 24 + 1], s1 = sgn * st[p * 24 + 1];
        double c2 = ct[p * 24 + 2], s2 = sgn * st[p * 24 + 2];
        double g0r = f0r[p], g0i = f0i[p];
        double g1r = f1r[p]*c1 - f1i[p]*s1, g1i = f1r[p]*s1 + f1i[p]*c1;
        double g2r = f2r[p]*c2 - f2i[p]*s2, g2i = f2r[p]*s2 + f2i[p]*c2;
        double sr = g1r + g2r, si = g1i + g2i;
        double dr = g1r - g2r, di = g1i - g2i;
        yr[p]      = g0r + sr;
        yi[p]      = g0i + si;
        yr[p + 8]  = g0r - 0.5*sr - s3*di;
        yi[p + 8]  = g0i - 0.5*si + s3*dr;
        yr[p + 16] = g0r - 0.5*sr + s3*di;
        yi[p + 16] = g0i - 0.5*si - s3*dr;
    }
}

/* Separable 3D DFT (sign = -1 forward, +1 inverse with 1/N scaling; fast radix-3x8 for L=24) */
static void dft3d_scalar(
    const MicroWork *wk, const double *in_r, const double *in_i,
    double *out_r, double *out_i, int sign
) {
    const int L = wk->L;
    const double *ct = wk->cos_tbl, *st = wk->sin_tbl;
    double *t1r = wk->tr1, *t1i = wk->ti1;
    double *t2r = wk->tr2, *t2i = wk->ti2;
    const double sgn = (sign < 0) ? -1.0 : 1.0;
    const double scale = (sign > 0) ? (1.0 / (double)wk->N) : 1.0;

    if (L == 24) {
        double xr[24], xi[24], yr[24], yi[24];
        for (int x = 0; x < 24; ++x) {
            for (int y = 0; y < 24; ++y) {
                int base = (x * 24 + y) * 24;
                if (in_i == NULL) {
                    for (int z = 0; z < 24; ++z) { xr[z] = in_r[base + z]; xi[z] = 0.0; }
                } else {
                    for (int z = 0; z < 24; ++z) { xr[z] = in_r[base + z]; xi[z] = in_i[base + z]; }
                }
                fft24_c99(wk, xr, xi, t1r + base, t1i + base, sgn);
            }
        }
        for (int x = 0; x < 24; ++x) {
            for (int kz = 0; kz < 24; ++kz) {
                for (int y = 0; y < 24; ++y) {
                    int id = (x * 24 + y) * 24 + kz;
                    xr[y] = t1r[id]; xi[y] = t1i[id];
                }
                fft24_c99(wk, xr, xi, yr, yi, sgn);
                for (int ky = 0; ky < 24; ++ky) {
                    int oid = (x * 24 + ky) * 24 + kz;
                    t2r[oid] = yr[ky]; t2i[oid] = yi[ky];
                }
            }
        }
        for (int ky = 0; ky < 24; ++ky) {
            for (int kz = 0; kz < 24; ++kz) {
                for (int x = 0; x < 24; ++x) {
                    int id = (x * 24 + ky) * 24 + kz;
                    xr[x] = t2r[id]; xi[x] = t2i[id];
                }
                fft24_c99(wk, xr, xi, yr, yi, sgn);
                for (int kx = 0; kx < 24; ++kx) {
                    int oid = (kx * 24 + ky) * 24 + kz;
                    out_r[oid] = yr[kx] * scale;
                    if (out_i != NULL) out_i[oid] = yi[kx] * scale;
                }
            }
        }
        return;
    }

    /* General-L separable DFT fallback */
    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            int base = (x * L + y) * L;
            for (int kz = 0; kz < L; ++kz) {
                const double *ck = ct + kz * L;
                const double *sk = st + kz * L;
                double sr = 0.0, si = 0.0;
                if (in_i == NULL) {
                    for (int z = 0; z < L; ++z) {
                        double vr = in_r[base + z];
                        sr += vr * ck[z];
                        si += sgn * vr * sk[z];
                    }
                } else {
                    for (int z = 0; z < L; ++z) {
                        double vr = in_r[base + z], vi = in_i[base + z];
                        double c = ck[z], s = sgn * sk[z];
                        sr += vr * c - vi * s;
                        si += vr * s + vi * c;
                    }
                }
                t1r[base + kz] = sr;
                t1i[base + kz] = si;
            }
        }
    }
    for (int x = 0; x < L; ++x) {
        for (int kz = 0; kz < L; ++kz) {
            for (int ky = 0; ky < L; ++ky) {
                const double *ck = ct + ky * L;
                const double *sk = st + ky * L;
                double sr = 0.0, si = 0.0;
                for (int y = 0; y < L; ++y) {
                    int id = (x * L + y) * L + kz;
                    double vr = t1r[id], vi = t1i[id];
                    double c = ck[y], s = sgn * sk[y];
                    sr += vr * c - vi * s;
                    si += vr * s + vi * c;
                }
                int oid = (x * L + ky) * L + kz;
                t2r[oid] = sr; t2i[oid] = si;
            }
        }
    }
    for (int ky = 0; ky < L; ++ky) {
        for (int kz = 0; kz < L; ++kz) {
            for (int kx = 0; kx < L; ++kx) {
                const double *ck = ct + kx * L;
                const double *sk = st + kx * L;
                double sr = 0.0, si = 0.0;
                for (int x = 0; x < L; ++x) {
                    int id = (x * L + ky) * L + kz;
                    double vr = t2r[id], vi = t2i[id];
                    double c = ck[x], s = sgn * sk[x];
                    sr += vr * c - vi * s;
                    si += vr * s + vi * c;
                }
                int oid = (kx * L + ky) * L + kz;
                out_r[oid] = sr * scale;
                if (out_i != NULL) out_i[oid] = si * scale;
            }
        }
    }
}

/* Preconditioner z = C0^{-1} r using precomputed C0_inv[N * 9 * 2] (interleaved re, im) */
static void apply_C0inv_c99(
    MicroWork *wk, const double *C0_inv, const double *r, double *z
) {
    const int N = wk->N;
    const size_t Nz = (size_t)N;
    for (int a = 0; a < 3; ++a) {
        dft3d_scalar(wk, r + (size_t)a * Nz, NULL, wk->fr + (size_t)a * Nz, wk->fi + (size_t)a * Nz, -1);
    }
    double *zr = wk->zr;
    double *zi = wk->zi;
    zr[0] = zr[N] = zr[2*N] = 0.0;
    zi[0] = zi[N] = zi[2*N] = 0.0;
    for (int i = 1; i < N; ++i) {
        const double *M = C0_inv + (size_t)i * 18;
        double r0r = wk->fr[0*N + i], r0i = wk->fi[0*N + i];
        double r1r = wk->fr[1*N + i], r1i = wk->fi[1*N + i];
        double r2r = wk->fr[2*N + i], r2i = wk->fi[2*N + i];
        for (int a = 0; a < 3; ++a) {
            const double *row = M + 6 * a;
            double sr = (row[0]*r0r - row[1]*r0i) + (row[2]*r1r - row[3]*r1i) + (row[4]*r2r - row[5]*r2i);
            double si = (row[0]*r0i + row[1]*r0r) + (row[2]*r1i + row[3]*r1r) + (row[4]*r2i + row[5]*r2r);
            zr[(size_t)a * Nz + (size_t)i] = sr;
            zi[(size_t)a * Nz + (size_t)i] = si;
        }
    }
    for (int a = 0; a < 3; ++a) {
        dft3d_scalar(wk, zr + (size_t)a * Nz, zi + (size_t)a * Nz, z + (size_t)a * Nz, NULL, +1);
    }
}

static void zero_mean_vec3(int N, double *v) {
    for (int a = 0; a < 3; ++a) {
        double *va = v + (size_t)a * (size_t)N;
        double s = 0.0;
        for (int i = 0; i < N; ++i) s += va[i];
        s /= (double)N;
        for (int i = 0; i < N; ++i) va[i] -= s;
    }
}

/* Solve C[s] u = -B[s]^T h via C0^{-1}-preconditioned Conjugate Gradient.
 * When s_edge == NULL (uniform background), exact 1-shot C0^{-1} (-B^T h) solves in 1 step! */
static int solve_u_pcg_c99(
    MicroWork *wk, const double *h, const double *s_edge, const double *eps0,
    const double *C0_inv, double beta_vol, double ms2, double c_norm,
    double *u, double tol, int maxit, double *rel_res_out
) {
    const int N = wk->N;
    const size_t N3 = (size_t)3 * (size_t)N;
    double *r  = wk->pcg_r;
    double *z  = wk->pcg_z;
    double *p  = wk->pcg_p;
    double *Ap = wk->pcg_Ap;

    /* Initial gradient gu = B^T h + C u -> residual r = -gu */
    grad_hu_micro_internal(wk, h, u, s_edge, eps0, beta_vol, ms2, c_norm, NULL, r);
    for (size_t k = 0; k < N3; ++k) r[k] = -r[k];
    zero_mean_vec3(N, r);

    double rnorm2 = 0.0;
    for (size_t k = 0; k < N3; ++k) rnorm2 += r[k] * r[k];
    double rnorm = sqrt(rnorm2);
    double hnorm2 = 0.0;
    for (size_t k = 0; k < (size_t)6 * (size_t)N; ++k) hnorm2 += h[k] * h[k];
    double ref_scale = fmax(rnorm, c_norm * sqrt(hnorm2) * 1e-2);
    if (ref_scale < 1e-15) {
        *rel_res_out = 0.0;
        return 0;
    }
    if (rnorm <= tol * ref_scale) {
        *rel_res_out = rnorm / ref_scale;
        return 0;
    }

    apply_C0inv_c99(wk, C0_inv, r, z);
    if (s_edge == NULL) {
        /* Exact 1-step Schur solve on uniform background (C === C0)! */
        for (size_t k = 0; k < N3; ++k) u[k] += z[k];
        zero_mean_vec3(N, u);
        grad_hu_micro_internal(wk, h, u, NULL, eps0, beta_vol, ms2, c_norm, NULL, r);
        zero_mean_vec3(N, r);
        double rr = 0.0;
        for (size_t k = 0; k < N3; ++k) rr += r[k] * r[k];
        *rel_res_out = sqrt(rr) / ref_scale;
        return 1;
    }

    memcpy(p, z, sizeof(double) * N3);
    double rz = 0.0;
    for (size_t k = 0; k < N3; ++k) rz += r[k] * z[k];

    int it = 0;
    for (it = 1; it <= maxit; ++it) {
        grad_hu_micro_internal(wk, NULL, p, s_edge, NULL, beta_vol, ms2, c_norm, NULL, Ap);
        zero_mean_vec3(N, Ap);
        double pAp = 0.0;
        for (size_t k = 0; k < N3; ++k) pAp += p[k] * Ap[k];
        if (pAp <= 1e-30) break;
        double alpha = rz / pAp;
        rnorm2 = 0.0;
        for (size_t k = 0; k < N3; ++k) {
            u[k] += alpha * p[k];
            r[k] -= alpha * Ap[k];
            rnorm2 += r[k] * r[k];
        }
        zero_mean_vec3(N, r);
        rnorm = sqrt(rnorm2);
        if (rnorm <= tol * ref_scale) break;
        apply_C0inv_c99(wk, C0_inv, r, z);
        double rz_new = 0.0;
        for (size_t k = 0; k < N3; ++k) rz_new += r[k] * z[k];
        double beta = rz_new / rz;
        for (size_t k = 0; k < N3; ++k) p[k] = z[k] + beta * p[k];
        rz = rz_new;
    }
    zero_mean_vec3(N, u);
    *rel_res_out = rnorm / ref_scale;
    return it;
}

static void measure_circular_centroids(
    int L, const double *pi, const double *Z_inv, double *xc_out, double *yc_out, double *T_out
) {
    const int N = L * L * L;
    const size_t Nz = (size_t)N;
    const double twopi_L = 2.0 * M_PI / (double)L;
    double cx = 0.0, sx = 0.0, cy = 0.0, sy = 0.0, T = 0.0;
    for (int x = 0; x < L; ++x) {
        double ax = twopi_L * (double)x;
        double cax = cos(ax), sax = sin(ax);
        for (int y = 0; y < L; ++y) {
            double ay = twopi_L * (double)y;
            double cay = cos(ay), say = sin(ay);
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L);
                double p2 = 0.0;
                for (int c = 0; c < 6; ++c) {
                    double pc = pi[(size_t)c * Nz + (size_t)i];
                    p2 += pc * pc;
                }
                double ek = 0.5 * Z_inv[i] * p2;
                T += ek;
                cx += ek * cax; sx += ek * sax;
                cy += ek * cay; sy += ek * say;
            }
        }
    }
    double xc = atan2(sx, cx) / twopi_L; if (xc < 0.0) xc += (double)L;
    double yc = atan2(sy, cy) / twopi_L; if (yc < 0.0) yc += (double)L;
    *xc_out = xc; *yc_out = yc; *T_out = T;
}

static inline double wrap_delta(double d, int L) {
    double h = 0.5 * (double)L;
    while (d >  h) d -= (double)L;
    while (d < -h) d += (double)L;
    return d;
}

static double compute_Py_canonical(int L, const double *h, const double *pi) {
    const int N = L * L * L;
    const size_t Nz = (size_t)N;
    double Py = 0.0;
    for (int c = 0; c < 6; ++c) {
        const double *hc = h + (size_t)c * Nz;
        const double *pc = pi + (size_t)c * Nz;
        for (int x = 0; x < L; ++x) {
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1;
                int ym = (y == 0) ? L - 1 : y - 1;
                for (int z = 0; z < L; ++z) {
                    int i = idx3(x, y, z, L);
                    Py += pc[i] * 0.5 * (hc[idx3(x, yp, z, L)] - hc[idx3(x, ym, z, L)]);
                }
            }
        }
    }
    return Py;
}

/* Real-time 3D pure microscopic 26-bond-spring + free-vertex PCG Schur wavepacket propagator.
 * ZERO imposed ADM curl-curl operator, ZERO P_TT projection.
 * Optional h_out[6*N], pi_out[6*N] (may be NULL) export the final state for diagnostic-only
 * Fourier TT / breathing / gauge decomposition without modifying the microscopic evolution.
 * diag11: [0: dx_travel, 1: D_y (-(yf-yi), >0 attractive, <0 repulsive),
 *          2: D_Py (true canonical impulse (Py(T)-Py(0))/E0, >0 attractive, <0 repulsive),
 *          3: dE_rel, 4: E0, 5: E1, 6: max_pcg_rel_res, 7: avg_pcg_iters,
 *          8: x_final, 9: y_final, 10: Py_init_over_E0]
 */
void run_intrinsic_bond_spring_wave_cb14b(
    int L, const double *s_edge, const double *s_site, int living_inertia,
    const double *C0_inv, double beta_vol, double c_norm,
    const double *h_init, const double *v_init,
    double dt, int n_steps, double pcg_tol, int pcg_maxit,
    double *diag11, double *h_out, double *pi_out
) {
    MicroWork wk;
    micro_work_init(&wk, L);
    const int N = wk.N;
    const size_t Nz = (size_t)N;
    double *h  = (double *)malloc(sizeof(double) * 6 * Nz);
    double *pi = (double *)malloc(sizeof(double) * 6 * Nz);
    double *gh = (double *)malloc(sizeof(double) * 6 * Nz);
    double *u  = (double *)calloc(3 * Nz, sizeof(double));
    double *Z_inv = (double *)malloc(sizeof(double) * Nz);

    memcpy(h, h_init, sizeof(double) * 6 * Nz);
    for (int i = 0; i < N; ++i) Z_inv[i] = living_inertia ? s_site[i] : 1.0;
    for (int c = 0; c < 6; ++c) {
        for (int i = 0; i < N; ++i) {
            pi[(size_t)c * Nz + (size_t)i] = v_init[(size_t)c * Nz + (size_t)i] / Z_inv[i];
        }
    }

    double max_res = 0.0, res = 0.0;
    int tot_it = 0;
    tot_it += solve_u_pcg_c99(&wk, h, s_edge, NULL, C0_inv, beta_vol, 0.0, c_norm, u, pcg_tol, pcg_maxit, &res);
    if (res > max_res) max_res = res;
    double V = grad_hu_micro_internal(&wk, h, u, s_edge, NULL, beta_vol, 0.0, c_norm, gh, NULL);

    double xi = 0.0, yi = 0.0, T0 = 0.0;
    measure_circular_centroids(L, pi, Z_inv, &xi, &yi, &T0);
    double E0 = T0 + V;
    double Py_init = compute_Py_canonical(L, h, pi);

    for (int st = 0; st < n_steps; ++st) {
        for (size_t k = 0; k < 6 * Nz; ++k) pi[k] -= 0.5 * dt * gh[k];
        for (int c = 0; c < 6; ++c) {
            double *hc = h + (size_t)c * Nz;
            const double *pc = pi + (size_t)c * Nz;
            for (int i = 0; i < N; ++i) hc[i] += dt * Z_inv[i] * pc[i];
        }
        tot_it += solve_u_pcg_c99(&wk, h, s_edge, NULL, C0_inv, beta_vol, 0.0, c_norm, u, pcg_tol, pcg_maxit, &res);
        if (res > max_res) max_res = res;
        V = grad_hu_micro_internal(&wk, h, u, s_edge, NULL, beta_vol, 0.0, c_norm, gh, NULL);
        for (size_t k = 0; k < 6 * Nz; ++k) pi[k] -= 0.5 * dt * gh[k];
    }

    double xf = 0.0, yf = 0.0, T1 = 0.0;
    measure_circular_centroids(L, pi, Z_inv, &xf, &yf, &T1);
    double Py_end = compute_Py_canonical(L, h, pi);
    double E1 = T1 + V;
    double dx_tr = wrap_delta(xf - xi, L);
    double dy_tr = wrap_delta(yf - yi, L);

    diag11[0] = dx_tr;
    diag11[1] = -dy_tr;
    diag11[2] = (Py_end - Py_init) / fmax(fabs(E0), 1e-30);
    diag11[3] = fabs(E1 - E0) / fmax(fabs(E0), 1e-30);
    diag11[4] = E0;
    diag11[5] = E1;
    diag11[6] = max_res;
    diag11[7] = (double)tot_it / (double)(n_steps + 1);
    diag11[8] = xf;
    diag11[9] = yf;
    diag11[10] = Py_init / fmax(fabs(E0), 1e-30);

    if (h_out != NULL) memcpy(h_out, h, sizeof(double) * 6 * Nz);
    if (pi_out != NULL) memcpy(pi_out, pi, sizeof(double) * 6 * Nz);

    free(h); free(pi); free(gh); free(u); free(Z_inv);
    micro_work_free(&wk);
}

static inline double phi1_etd(double z) {
    if (z < 1e-5) {
        return 1.0 - 0.5 * z + (z * z) / 6.0 - (z * z * z) / 24.0;
    }
    return (1.0 - exp(-z)) / z;
}

/* Real-time 3D coupled (h, u, eps0) Maxwell viscoelastic shear-fluidization evolver
 * on uniform living background s === 1, with bare solid shear ms2 >= 0 and remeshing rate gamma_f >= 0.
 * Uses the exact piecewise-linear Duhamel exponential integrator (ETD-linear):
 *   eps0_{n+1} = exp(-z) eps0_n + (phi1(z) - exp(-z)) eps_n + (1 - phi1(z)) eps_{n+1}, z = gamma_f * dt,
 * coupled exactly to free vertex relaxation u_{n+1} via 1-shot C0_inv_etd (for ms2_eff = ms2 * phi1(z)).
 * Exact to O(dt^2) with zero stiffness artifact even when gamma_f * dt >> 1!
 * Records:
 *   h_trace[n_steps] : projection <h_init_mode, h(t)> for exact standing-wave frequency extraction
 *   E_trace[n_steps] : total mechanical energy E(t) for Lyapunov dissipation audit
 *   diag6            : [0: dx_travel, 1: E_init, 2: E_end, 3: max_step_dE, 4: max_pcg_res, 5: dE_rel]
 */
void run_maxwell_fluidization_3d_cb14b(
    int L, const double *C0_inv_fluid, const double *C0_inv_bare, const double *C0_inv_etd,
    double beta_vol, double ms2, double gamma_f, double c_norm,
    const double *h_init, const double *v_init, int init_eps0_relaxed,
    double dt, int n_steps, double pcg_tol, int pcg_maxit,
    double *h_trace, double *E_trace, double *diag6
) {
    MicroWork wk;
    micro_work_init(&wk, L);
    const int N = wk.N;
    const size_t Nz = (size_t)N;
    const size_t N26 = (size_t)26 * Nz;
    double *h       = (double *)malloc(sizeof(double) * 6 * Nz);
    double *pi      = (double *)malloc(sizeof(double) * 6 * Nz);
    double *gh      = (double *)malloc(sizeof(double) * 6 * Nz);
    double *u       = (double *)calloc(3 * Nz, sizeof(double));
    double *eps0    = (double *)calloc(N26, sizeof(double));
    double *eps_old = (double *)malloc(sizeof(double) * N26);
    double *eps_ref = (double *)malloc(sizeof(double) * N26);
    double *ones    = (double *)malloc(sizeof(double) * Nz);

    memcpy(h, h_init, sizeof(double) * 6 * Nz);
    memcpy(pi, v_init, sizeof(double) * 6 * Nz);
    for (int i = 0; i < N; ++i) ones[i] = 1.0;

    double max_res = 0.0, res = 0.0;
    double V = 0.0;
    if (init_eps0_relaxed && ms2 > 0.0) {
        /* Exact relaxed-fluid initial state: u_0 minimizes pure curvature energy, eps0 = eps(h_0, u_0) */
        solve_u_pcg_c99(&wk, h, NULL, NULL, C0_inv_fluid, beta_vol, 0.0, c_norm, u, pcg_tol, pcg_maxit, &res);
        if (res > max_res) max_res = res;
        grad_hu_micro_internal(&wk, h, u, NULL, NULL, beta_vol, 0.0, c_norm, NULL, NULL);
        memcpy(eps0, wk.eps, sizeof(double) * N26);
        V = grad_hu_micro_internal(&wk, h, u, NULL, eps0, beta_vol, ms2, c_norm, gh, NULL);
    } else {
        solve_u_pcg_c99(&wk, h, NULL, eps0, C0_inv_bare, beta_vol, ms2, c_norm, u, pcg_tol, pcg_maxit, &res);
        if (res > max_res) max_res = res;
        V = grad_hu_micro_internal(&wk, h, u, NULL, eps0, beta_vol, ms2, c_norm, gh, NULL);
    }

    double xi = 0.0, yi = 0.0, T0 = 0.0;
    measure_circular_centroids(L, pi, ones, &xi, &yi, &T0);
    double E0 = T0 + V;
    double E_prev = E0, max_step_dE = -1e30;

    const double z = (gamma_f > 0.0) ? (gamma_f * dt) : 0.0;
    const double e0 = (gamma_f > 0.0) ? exp(-z) : 1.0;
    const double p1 = (gamma_f > 0.0) ? phi1_etd(z) : 1.0;
    const double inv_p1 = 1.0 / p1;
    const double ms2_eff = ms2 * p1;

    double h_init_norm2 = 0.0;
    for (size_t k = 0; k < 6 * Nz; ++k) h_init_norm2 += h_init[k] * h_init[k];
    double inv_hn2 = (h_init_norm2 > 1e-30) ? (1.0 / h_init_norm2) : 1.0;

    for (int st = 0; st < n_steps; ++st) {
        memcpy(eps_old, wk.eps, sizeof(double) * N26);
        for (size_t k = 0; k < 6 * Nz; ++k) pi[k] -= 0.5 * dt * gh[k];
        for (size_t k = 0; k < 6 * Nz; ++k) h[k]  += dt * pi[k];
        if (ms2 > 0.0 && gamma_f > 0.0) {
            for (size_t k = 0; k < N26; ++k) {
                eps_ref[k] = (e0 * eps0[k] + (p1 - e0) * eps_old[k]) * inv_p1;
            }
            /* Exact 1-shot coupled Schur solve for u_{n+1} under ETD-linear effective stiffness ms2*phi1(z) */
            solve_u_pcg_c99(&wk, h, NULL, eps_ref, C0_inv_etd, beta_vol, ms2_eff, c_norm, u, pcg_tol, pcg_maxit, &res);
            if (res > max_res) max_res = res;
            grad_hu_micro_internal(&wk, h, u, NULL, eps_ref, beta_vol, ms2_eff, c_norm, NULL, NULL);
            for (size_t k = 0; k < N26; ++k) {
                eps0[k] = e0 * eps0[k] + (p1 - e0) * eps_old[k] + (1.0 - p1) * wk.eps[k];
            }
            /* Exact physical potential & h-force with bare ms2 (gu === 0 identically to machine precision!) */
            V = grad_hu_micro_internal(&wk, h, u, NULL, eps0, beta_vol, ms2, c_norm, gh, NULL);
        } else {
            solve_u_pcg_c99(&wk, h, NULL, eps0, C0_inv_bare, beta_vol, ms2, c_norm, u, pcg_tol, pcg_maxit, &res);
            if (res > max_res) max_res = res;
            V = grad_hu_micro_internal(&wk, h, u, NULL, eps0, beta_vol, ms2, c_norm, gh, NULL);
        }
        for (size_t k = 0; k < 6 * Nz; ++k) pi[k] -= 0.5 * dt * gh[k];

        double Tcur = 0.0;
        for (size_t k = 0; k < 6 * Nz; ++k) Tcur += 0.5 * pi[k] * pi[k];
        double Ecur = Tcur + V;
        double dE = Ecur - E_prev;
        if (dE > max_step_dE) max_step_dE = dE;
        E_prev = Ecur;
        if (E_trace != NULL) E_trace[st] = Ecur;
        if (h_trace != NULL) {
            double dot = 0.0;
            for (size_t k = 0; k < 6 * Nz; ++k) dot += h_init[k] * h[k];
            h_trace[st] = dot * inv_hn2;
        }
    }

    double xf = 0.0, yf = 0.0, T1 = 0.0;
    measure_circular_centroids(L, pi, ones, &xf, &yf, &T1);
    double E1 = T1 + V;
    diag6[0] = wrap_delta(xf - xi, L);
    diag6[1] = E0;
    diag6[2] = E1;
    diag6[3] = max_step_dE;
    diag6[4] = max_res;
    diag6[5] = fabs(E1 - E0) / fmax(fabs(E0), 1e-30);

    free(h); free(pi); free(gh); free(u); free(eps0);
    free(eps_old); free(eps_ref); free(ones);
    micro_work_free(&wk);
}
"""

_LIB_CACHE = None


def c99_source_sha256() -> str:
    return hashlib.sha256(C99_CB14B_SRC.encode("utf-8")).hexdigest()


def get_cb14b_lib() -> ctypes.CDLL:
    global _LIB_CACHE
    if _LIB_CACHE is not None:
        return _LIB_CACHE
    cache_dir = Path("/tmp/cb14b_c99_cache")
    cache_dir.mkdir(parents=True, exist_ok=True)
    h = c99_source_sha256()[:16]
    c_path = cache_dir / f"cb14b_engine_{h}.c"
    so_path = cache_dir / f"cb14b_engine_{h}.so"
    if not so_path.exists():
        tmp_c = cache_dir / f"cb14b_engine_{h}.c.tmp"
        tmp_so = cache_dir / f"cb14b_engine_{h}.so.tmp"
        tmp_c.write_text(C99_CB14B_SRC, encoding="utf-8")
        tmp_c.replace(c_path)
        cmd = [
            "cc", "-O3", "-std=c99", "-ffp-contract=off",
            "-Wall", "-Wextra", "-Werror",
            "-shared", "-fPIC", str(c_path), "-o", str(tmp_so), "-lm",
        ]
        subprocess.run(cmd, check=True)
        tmp_so.replace(so_path)
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    u32 = ctypes.c_uint32
    ci = ctypes.c_int
    cd = ctypes.c_double

    lib.verify_uclr_table_cb14b.argtypes = [ci, dp, dp]
    lib.verify_wood_s3_sampler_cb14b.argtypes = [cd, ci, u32, u32, dp]
    lib.run_lebedev26_living_bath_cb14b.argtypes = [
        ci, dp, dp, cd, ci, ci, ci, u32, u32, dp, dp, dp, dp
    ]
    lib.relax_skyrmion_cb14b.argtypes = [ci, cd, cd, cd, ci, cd, dp, dp]
    lib.eval_grad_hu_micro_cb14b.argtypes = [ci, dp, dp, dp, cd, cd, cd, dp, dp, dp]
    lib.eval_10field_residual_cb14b.argtypes = [ci, dp, dp, dp, dp, cd, cd, cd, dp]
    lib.run_intrinsic_bond_spring_wave_cb14b.argtypes = [
        ci, dp, dp, ci, dp, cd, cd, dp, dp, cd, ci, cd, ci, dp, dp, dp
    ]
    lib.run_maxwell_fluidization_3d_cb14b.argtypes = [
        ci, dp, dp, dp, cd, cd, cd, cd, dp, dp, ci, cd, ci, cd, ci, dp, dp, dp
    ]
    _LIB_CACHE = lib
    return lib


def philox_key_cb14b(ns: int, stage: int, block_id: int) -> tuple[int, int]:
    k0 = (ns ^ ((stage & 0xFFFF) << 16) ^ (block_id & 0xFFFF)) & 0xFFFFFFFF
    k1 = ((0x9E3779B9 * (block_id + 1)) ^ (stage * 0x85EBCA6B) ^ ns) & 0xFFFFFFFF
    return k0, k1


def lebedev26_directed_bonds() -> list[tuple[np.ndarray, float, np.ndarray, np.ndarray, float]]:
    """Return exact 26 directed Lebedev-26 bonds: (d_int, r, dhat, voigt6, w_dir)."""
    dirs_raw = [
        (1, 0, 0), (0, 1, 0), (0, 0, 1),
        (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1),
        (1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1),
    ]
    w_pair = [2.0 / 21.0] * 3 + [8.0 / 105.0] * 6 + [9.0 / 140.0] * 4
    s2 = float(np.sqrt(2.0))
    bonds = []
    for d_tup, wp in zip(dirs_raw, w_pair):
        d = np.array(d_tup, dtype=int)
        r = float(np.linalg.norm(d))
        dhat = d / r
        x, y, z = dhat
        voigt = np.array([x*x, y*y, z*z, s2*x*y, s2*x*z, s2*y*z], dtype=np.float64)
        bonds.append((d, r, dhat, voigt, 0.5 * wp))
        bonds.append((-d, r, -dhat, voigt, 0.5 * wp))
    return bonds


def build_bloch_matrices(
    k: np.ndarray,
    beta_vol: float = BETA_VOL_EINSTEIN,
    ms2: float = 0.0,
    c_norm: float = 1.0,
    kappa_phi: float = KAPPA_PHI_EXACT,
    shell_mult: tuple[float, float, float] = (1.0, 1.0, 1.0),
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Exact microscopic 26-directed-bond-spring Bloch blocks (A, B, C, g9, H10) at wavevector k."""
    bonds = lebedev26_directed_bonds()
    A = np.zeros((6, 6), dtype=np.complex128)
    B = np.zeros((6, 3), dtype=np.complex128)
    C = np.zeros((3, 3), dtype=np.complex128)
    g9 = np.zeros(9, dtype=np.complex128)
    v_list = []
    v_bar = np.zeros(9, dtype=np.complex128)
    for b_idx, (d, r, dhat, voigt, w) in enumerate(bonds):
        e13 = b_idx // 2
        sh = 0 if e13 < 3 else (1 if e13 < 9 else 2)
        sm = shell_mult[sh]
        kd = float(np.dot(k, d))
        vu = (-(np.exp(1j * kd) - 1.0) / r) * dhat
        vt = np.concatenate([voigt.astype(np.complex128), vu])
        v_list.append((vt, w, sm, r, kd))
        v_bar += w * vt
    for vt, w, sm, r, kd in v_list:
        gf = c_norm * sm * 4.0 * (np.sin(0.5 * kd) ** 2) / (r * r)
        ms_eff = c_norm * sm * ms2
        vd = vt - v_bar
        M_add = (w * (gf + ms_eff)) * np.outer(vd.conj(), vd) + (w * (beta_vol * gf + ms_eff)) * np.outer(v_bar.conj(), v_bar)
        A += M_add[:6, :6]
        B += M_add[:6, 6:]
        C += M_add[6:, 6:]
        g9 += (w * gf) * (0.8 * v_bar.conj() - vd.conj())
    H10 = np.zeros((10, 10), dtype=np.complex128)
    H10[:6, :6] = A
    H10[:6, 6:9] = B
    H10[6:9, :6] = B.conj().T
    H10[6:9, 6:9] = C
    H10[:9, 9] = kappa_phi * g9
    H10[9, :9] = kappa_phi * g9.conj()
    return A, B, C, g9, H10


def precompute_C0_inv_flat(
    L: int, beta_vol: float = BETA_VOL_EINSTEIN, ms2: float = 0.0, c_norm: float = C_NORM_EXACT
) -> np.ndarray:
    """Precompute C0(k)^{-1} for all L^3 wavevectors as contiguous float64 [L^3, 9, 2] for C99 PCG."""
    ks = 2.0 * np.pi * np.fft.fftfreq(L)
    bonds = lebedev26_directed_bonds()
    N = L * L * L
    out = np.zeros((N, 3, 3, 2), dtype=np.float64)
    for ix in range(L):
        for iy in range(L):
            for iz in range(L):
                if ix == 0 and iy == 0 and iz == 0:
                    continue
                k = np.array([ks[ix], ks[iy], ks[iz]], dtype=np.float64)
                C = np.zeros((3, 3), dtype=np.complex128)
                vu_list = []
                vu_bar = np.zeros(3, dtype=np.complex128)
                for d, r, dhat, _, w in bonds:
                    kd = float(np.dot(k, d))
                    vu = (-(np.exp(1j * kd) - 1.0) / r) * dhat
                    vu_list.append((vu, w, r, kd))
                    vu_bar += w * vu
                for vu, w, r, kd in vu_list:
                    gf = c_norm * 4.0 * (np.sin(0.5 * kd) ** 2) / (r * r)
                    ms_eff = c_norm * ms2
                    vud = vu - vu_bar
                    C += (w * (gf + ms_eff)) * np.outer(vud.conj(), vud) + (w * (beta_vol * gf + ms_eff)) * np.outer(vu_bar.conj(), vu_bar)
                Ci = np.linalg.inv(C)
                idx = (ix * L + iy) * L + iz
                out[idx, :, :, 0] = np.real(Ci)
                out[idx, :, :, 1] = np.imag(Ci)
    return np.ascontiguousarray(out.reshape(-1), dtype=np.float64)


def precompute_10field_greens(
    L: int, beta_vol: float = BETA_VOL_EINSTEIN, ms2: float = 0.0, kappa_phi: float = KAPPA_PHI_EXACT
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Precompute exact microscopic 10-field (h, u, Phi) Bloch response vectors for unit rho_k = +1.
    Returns (gh_k [6, L, L, L], gu_k [3, L, L, L], gPhi_k [L, L, L], gPsi_k [L, L, L])
    by directly solving the 10x10 microscopic 26-bond-spring equilibrium H10(k) X = -[0..0, 1]
    (ZERO external 1/(4*pi*r) kernel!). Isolated zone-edge null modes (pi, pi, 0) are
    orthogonally projected out (strictly orthogonal to rho, |v_null^H rhs| < 1e-15).
    """
    ks = 2.0 * np.pi * np.fft.fftfreq(L)
    gh_k = np.zeros((6, L, L, L), dtype=np.complex128)
    gu_k = np.zeros((3, L, L, L), dtype=np.complex128)
    gPhi_k = np.zeros((L, L, L), dtype=np.complex128)
    gPsi_k = np.zeros((L, L, L), dtype=np.complex128)
    rhs = np.zeros(10, dtype=np.complex128)
    rhs[9] = -1.0
    s2 = float(np.sqrt(2.0))
    for ix in range(L):
        for iy in range(L):
            for iz in range(L):
                if ix == 0 and iy == 0 and iz == 0:
                    continue
                k = np.array([ks[ix], ks[iy], ks[iz]], dtype=np.float64)
                _, _, _, _, H10 = build_bloch_matrices(k, beta_vol=beta_vol, ms2=ms2, c_norm=1.0, kappa_phi=kappa_phi)
                ev, vec = np.linalg.eigh(H10)
                keep = np.abs(ev) > 1e-12
                sol = (vec[:, keep] / ev[keep]) @ (vec[:, keep].conj().T @ rhs)
                gh_k[:, ix, iy, iz] = sol[:6]
                gu_k[:, ix, iy, iz] = sol[6:9]
                gPhi_k[ix, iy, iz] = sol[9]
                kh = k / np.linalg.norm(k)
                hk = sol[:6]
                trh = hk[0] + hk[1] + hk[2]
                kh_h_kh = (
                    kh[0]**2 * hk[0] + kh[1]**2 * hk[1] + kh[2]**2 * hk[2]
                    + s2 * (kh[0]*kh[1]*hk[3] + kh[0]*kh[2]*hk[4] + kh[1]*kh[2]*hk[5])
                )
                gPsi_k[ix, iy, iz] = -0.25 * (trh - kh_h_kh)
    return gh_k, gu_k, gPhi_k, gPsi_k


def solve_10field_from_greens(
    rho_site: np.ndarray,
    greens: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Apply precomputed microscopic 10-field Bloch Green's functions to a real-space source rho(x)."""
    gh_k, gu_k, gPhi_k, gPsi_k = greens
    rho_zm = rho_site - float(np.mean(rho_site))
    rk = np.fft.fftn(rho_zm)
    h_r = np.real(np.fft.ifftn(gh_k * rk[None, :, :, :], axes=(1, 2, 3)))
    u_r = np.real(np.fft.ifftn(gu_k * rk[None, :, :, :], axes=(1, 2, 3)))
    Phi_r = np.real(np.fft.ifftn(gPhi_k * rk))
    Psi_r = np.real(np.fft.ifftn(gPsi_k * rk))
    return (
        np.ascontiguousarray(h_r, dtype=np.float64),
        np.ascontiguousarray(u_r, dtype=np.float64),
        np.ascontiguousarray(Phi_r, dtype=np.float64),
        np.ascontiguousarray(Psi_r, dtype=np.float64),
    )


def verify_uclr_table(K_pts: np.ndarray) -> dict[str, float]:
    lib = get_cb14b_lib()
    ka = np.ascontiguousarray(K_pts, dtype=np.float64)
    out = np.zeros(4, dtype=np.float64)
    lib.verify_uclr_table_cb14b(
        len(ka),
        ka.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    return {
        "max_val_err": float(out[0]),
        "max_der_err": float(out[1]),
        "min_hbond": float(out[2]),
        "hmin_bond": float(out[3]),
    }


def verify_wood_s3_sampler(kappa: float, n_samples: int, k0: int, k1: int) -> dict[str, float]:
    lib = get_cb14b_lib()
    out = np.zeros(7, dtype=np.float64)
    lib.verify_wood_s3_sampler_cb14b(
        float(kappa), int(n_samples), int(k0), int(k1),
        out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    return {
        "mean_t": float(out[0]), "mean_t2": float(out[1]),
        "max_orth_mean": float(out[2]), "max_orth_var_err": float(out[3]),
        "max_orth_cov": float(out[4]), "max_norm_err": float(out[5]),
        "se_t": float(out[6]),
    }


def run_lebedev26_living_bath(
    L: int,
    beta_site: np.ndarray,
    K_init3: list[float],
    eta_dt: float,
    n_therm: int,
    n_prod: int,
    freeze_K: int,
    k0: int,
    k1: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, dict[str, Any]]:
    lib = get_cb14b_lib()
    N = L * L * L
    bs = np.ascontiguousarray(beta_site.reshape(-1), dtype=np.float64)
    ki = np.ascontiguousarray(K_init3, dtype=np.float64)
    s_edge = np.zeros(13 * N, dtype=np.float64)
    s_site = np.zeros(N, dtype=np.float64)
    u_lat = np.zeros(N, dtype=np.float64)
    d14 = np.zeros(14, dtype=np.float64)
    lib.run_lebedev26_living_bath_cb14b(
        int(L),
        bs.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        ki.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        float(eta_dt), int(n_therm), int(n_prod), int(freeze_K), int(k0), int(k1),
        s_edge.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        s_site.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        u_lat.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        d14.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    diag = {
        "K_sh": [float(d14[0]), float(d14[1]), float(d14[2])],
        "c_sh": [float(d14[3]), float(d14[4]), float(d14[5])],
        "min_K": float(d14[6]),
        "max_K": float(d14[7]),
        "max_ne": float(d14[8]),
        "K_site_mean": float(d14[9]),
        "first_law_err": float(d14[10]),
        "K_mean_h1": float(d14[11]),
        "K_mean_h2": float(d14[12]),
        "eq_drift_rel": abs(float(d14[12]) - float(d14[11])) / max(abs(float(d14[11])), 1e-12),
        "u_tot_mean": float(d14[13]),
    }
    return s_edge, s_site.reshape(L, L, L), u_lat.reshape(L, L, L), diag


def relax_skyrmion(
    L: int, e4: float, m2: float, R0: float, n_steps: int, step_dt: float
) -> tuple[np.ndarray, dict[str, float]]:
    lib = get_cb14b_lib()
    N = L * L * L
    etot = np.zeros(N, dtype=np.float64)
    d7 = np.zeros(7, dtype=np.float64)
    lib.relax_skyrmion_cb14b(
        int(L), float(e4), float(m2), float(R0), int(n_steps), float(step_dt),
        etot.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        d7.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    return etot.reshape(L, L, L), {
        "E_tot": float(d7[0]), "max_proj_grad": float(d7[1]),
        "B": int(round(float(d7[2]))),
        "E0": float(d7[3]), "E2": float(d7[4]), "E4": float(d7[5]),
        "sum_raw": float(d7[6]),
        "sum_rel_err": abs(float(d7[6]) - float(d7[0])) / max(abs(float(d7[0])), 1e-12),
    }


def eval_grad_hu_micro(
    L: int,
    h: np.ndarray,
    u: np.ndarray,
    s_edge: np.ndarray | None,
    beta_vol: float = BETA_VOL_EINSTEIN,
    ms2: float = 0.0,
    c_norm: float = C_NORM_EXACT,
) -> tuple[np.ndarray, np.ndarray, float]:
    lib = get_cb14b_lib()
    N = L * L * L
    ha = np.ascontiguousarray(h.reshape(6 * N), dtype=np.float64)
    ua = np.ascontiguousarray(u.reshape(3 * N), dtype=np.float64)
    sa = np.ascontiguousarray(s_edge.reshape(13 * N), dtype=np.float64) if s_edge is not None else None
    gh = np.zeros(6 * N, dtype=np.float64)
    gu = np.zeros(3 * N, dtype=np.float64)
    V = np.zeros(1, dtype=np.float64)
    lib.eval_grad_hu_micro_cb14b(
        int(L),
        ha.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        ua.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        sa.ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if sa is not None else ctypes.POINTER(ctypes.c_double)(),
        float(beta_vol), float(ms2), float(c_norm),
        gh.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        gu.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        V.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    return gh.reshape(6, L, L, L), gu.reshape(3, L, L, L), float(V[0])


def eval_10field_residual(
    L: int,
    h: np.ndarray,
    u: np.ndarray,
    Phi: np.ndarray,
    rho_zm: np.ndarray,
    beta_vol: float = BETA_VOL_EINSTEIN,
    ms2: float = 0.0,
    kappa_phi: float = KAPPA_PHI_EXACT,
) -> dict[str, float]:
    lib = get_cb14b_lib()
    ha = np.ascontiguousarray(h, dtype=np.float64)
    ua = np.ascontiguousarray(u, dtype=np.float64)
    pa = np.ascontiguousarray(Phi, dtype=np.float64)
    ra = np.ascontiguousarray(rho_zm, dtype=np.float64)
    out3 = np.zeros(3, dtype=np.float64)
    lib.eval_10field_residual_cb14b(
        int(L),
        ha.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        ua.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        pa.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        ra.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        float(beta_vol), float(ms2), float(kappa_phi),
        out3.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    return {
        "max_dH_dh": float(out3[0]),
        "max_dH_du": float(out3[1]),
        "max_dH_dPhi": float(out3[2]),
        "max_res": float(max(out3[0], out3[1], out3[2])),
    }


def phi1_etd_py(z: float) -> float:
    if z < 1e-5:
        return 1.0 - 0.5 * z + (z * z) / 6.0 - (z * z * z) / 24.0
    return (1.0 - math.exp(-z)) / z


def run_intrinsic_bond_spring_wave(
    L: int,
    s_edge: np.ndarray | None,
    s_site: np.ndarray,
    living_inertia: int,
    C0_inv_flat: np.ndarray,
    h_init: np.ndarray,
    v_init: np.ndarray,
    dt: float,
    n_steps: int,
    beta_vol: float = BETA_VOL_EINSTEIN,
    c_norm: float = C_NORM_EXACT,
    pcg_tol: float = 1e-8,
    pcg_maxit: int = 25,
    return_final_state: bool = False,
) -> dict[str, Any]:
    lib = get_cb14b_lib()
    se = np.ascontiguousarray(s_edge, dtype=np.float64) if s_edge is not None else None
    ss = np.ascontiguousarray(s_site, dtype=np.float64)
    ci = np.ascontiguousarray(C0_inv_flat, dtype=np.float64)
    hi = np.ascontiguousarray(h_init, dtype=np.float64)
    vi = np.ascontiguousarray(v_init, dtype=np.float64)
    d11 = np.zeros(11, dtype=np.float64)
    h_out = np.zeros((6, L, L, L), dtype=np.float64) if return_final_state else None
    pi_out = np.zeros((6, L, L, L), dtype=np.float64) if return_final_state else None
    null_ptr = ctypes.POINTER(ctypes.c_double)()
    lib.run_intrinsic_bond_spring_wave_cb14b(
        int(L),
        se.ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if se is not None else null_ptr,
        ss.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        int(living_inertia),
        ci.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        float(beta_vol), float(c_norm),
        hi.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        vi.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        float(dt), int(n_steps), float(pcg_tol), int(pcg_maxit),
        d11.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        h_out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if h_out is not None else null_ptr,
        pi_out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if pi_out is not None else null_ptr,
    )
    res: dict[str, Any] = {
        "dx_travel": float(d11[0]),
        "D_y": float(d11[1]),
        "D_def": float(d11[2]),
        "dE_rel": float(d11[3]),
        "E0": float(d11[4]),
        "E1": float(d11[5]),
        "max_pcg_rel_res": float(d11[6]),
        "avg_pcg_iters": float(d11[7]),
        "x_final": float(d11[8]),
        "y_final": float(d11[9]),
        "Py_init_over_E0": float(d11[10]),
    }
    if return_final_state:
        res["h_final"] = h_out
        res["pi_final"] = pi_out
    return res


def run_maxwell_fluidization_3d(
    L: int,
    C0_inv_fluid: np.ndarray,
    C0_inv_bare: np.ndarray,
    C0_inv_etd: np.ndarray,
    ms2: float,
    gamma_f: float,
    h_init: np.ndarray,
    v_init: np.ndarray,
    dt: float,
    n_steps: int,
    init_eps0_relaxed: int = 0,
    beta_vol: float = BETA_VOL_EINSTEIN,
    c_norm: float = C_NORM_EXACT,
    pcg_tol: float = 1e-8,
    pcg_maxit: int = 25,
) -> tuple[np.ndarray, np.ndarray, dict[str, float]]:
    lib = get_cb14b_lib()
    cf = np.ascontiguousarray(C0_inv_fluid, dtype=np.float64)
    cb = np.ascontiguousarray(C0_inv_bare, dtype=np.float64)
    ce = np.ascontiguousarray(C0_inv_etd, dtype=np.float64)
    hi = np.ascontiguousarray(h_init, dtype=np.float64)
    vi = np.ascontiguousarray(v_init, dtype=np.float64)
    ht = np.zeros(n_steps, dtype=np.float64)
    et = np.zeros(n_steps, dtype=np.float64)
    d6 = np.zeros(6, dtype=np.float64)
    lib.run_maxwell_fluidization_3d_cb14b(
        int(L),
        cf.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        cb.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        ce.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        float(beta_vol), float(ms2), float(gamma_f), float(c_norm),
        hi.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        vi.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        int(init_eps0_relaxed), float(dt), int(n_steps), float(pcg_tol), int(pcg_maxit),
        ht.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        et.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        d6.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    return ht, et, {
        "dx_travel": float(d6[0]),
        "E_init": float(d6[1]),
        "E_end": float(d6[2]),
        "max_step_dE": float(d6[3]),
        "max_pcg_rel_res": float(d6[4]),
        "dE_rel": float(d6[5]),
    }


def site_to_edge_stiffness(L: int, s_site: np.ndarray) -> np.ndarray:
    """Convert a scalar site refractive field s_site[L, L, L] into edge-midpoint s_edge[13*N]."""
    dirs13 = [
        (1, 0, 0), (0, 1, 0), (0, 0, 1),
        (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1),
        (1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1),
    ]
    N = L * L * L
    s_edge = np.zeros((N, 13), dtype=np.float64)
    for b, (dx, dy, dz) in enumerate(dirs13):
        s_nbr = np.roll(s_site, shift=(-dx, -dy, -dz), axis=(0, 1, 2))
        s_edge[:, b] = 0.5 * (s_site.reshape(-1) + s_nbr.reshape(-1))
    return np.ascontiguousarray(s_edge.reshape(-1), dtype=np.float64)
