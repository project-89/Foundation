"""CB-016 C99 shared-library engine (v2.0.0; -O3 -std=c99 -ffp-contract=off -Wall -Wextra -Werror):
Resonant, Harmonic, & Laser-Like Coherent Amplification on a Living Lebedev-26 Lattice
+ Real-World Coupling & Energy-Budget Confrontation.

Pure physics, mathematics, and geometry (zero AI, zero neural networks).
Implements:
  1. Exact Wood (1994) S^3 von Mises-Fisher single-site Gibbs sampler + disjoint-key audit.
  2. Exact Lebedev-26 CliffordCLR bond potential U_CLR(K) = int_0^K [x / (13 R_SU2(x))] dx
     via composite Gauss-Legendre quadrature + cubic-Hermite lookup & 5-point derivative audit.
  3. Living 3D 26-neighbor Triple-Shell Lebedev-26 SU(2) + CliffordCLR (dK/dt != 0) bath
     paired under CRN with ONE consistent open-loop frozen-K comparator (freeze_K = 1).
  4. Real-time dynamic 3D Lebedev-26 scheduled-drive CLR kernel
     (`run_lebedev26_pulsed_clr_memory_cb16`) supporting BOTH real-time sinusoidal AC thermal
     modulation (measuring complex dynamic transfer amplitude & phase lag directly inside the
     living bath) AND long-horizon (400-epoch) pulsed-accumulation + 80-epoch free-decay runs.
  5. Exact 4th-order isotropic 26-neighbor Lebedev-26 self-adjoint wave operator L[s]
     (weights SC=7/15, FCC=1/10, BCC=1/30) and time-symmetric Strang-split symplectic-dissipative
     3D cavity PDE integrator (`run_living_cavity_pde_cb16`) with bounded step-by-step First-Law
     work & dissipation ledgers (W_in, W_param, W_diss_lin, W_diss_sat), common-metric resonant-
     shell spectral purity (bounded strictly in [0, 1]), half-window steady-state stationarity
     readouts (E_ss_h1, E_ss_h2), AND an explicit uniform common-factor modulation mode
     (`param_mode = 4`, modulating both s_edge and s_site identically) verifying time-
     reparameterization zero-pumping invariance as a negative control.

Fresh disjoint Philox-4x32-10 namespaces:
  - Confirmatory (N = 16): 0xCB160000
  - Legacy v1.0.0..v2.0.1 rehearsals (preserved untouched): 0xCB169000, 0xCB16A000, 0xCB16B000, 0xCB164000
  - Disjoint v2.0.2 rehearsal (N = 4): 0xCB165000 (Wood keys 0xCB162000|idx)
Compiled .so is cached strictly outside Git in /tmp/cb16_c99_cache.
"""
from __future__ import annotations

import ctypes
import hashlib
import math
import subprocess
from pathlib import Path
from typing import Any

import numpy as np

CB16_NS = 0xCB160000
CB16_REH_LEGACY_V1_NS = 0xCB169000
CB16_REH_LEGACY_V2_NS = 0xCB16A000
CB16_REH_LEGACY_V3_NS = 0xCB16B000
CB16_REH_LEGACY_V4_NS = 0xCB164000
CB16_REH_NS = 0xCB165000

# 4th-order isotropic 26-neighbor Lebedev-26 Laplacian weights (Patra-Karttunen / Mehrstellen)
ISO_W_SC = 7.0 / 15.0
ISO_W_FCC = 1.0 / 10.0
ISO_W_BCC = 1.0 / 30.0


C99_CB16_SRC = r"""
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

void verify_uclr_table_cb16(int n_pts, const double *K_pts, double *out4) {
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

void verify_wood_s3_sampler_cb16(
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
 * 1. LEBEDEV-26 GEOMETRY & LIVING SU(2) + CLIFFORD-CLR BATH KERNELS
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

static inline double leb26_iso_w(int b13) {
    if (b13 < 3) return 7.0 / 15.0;
    if (b13 < 9) return 1.0 / 10.0;
    return 1.0 / 30.0;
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

/* Equilibrium / steady-state 3D Lebedev-26 SU(2) + CliffordCLR living bath */
void run_lebedev26_living_bath_cb16(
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
    int cnt_sh[3] = {0, 0, 0};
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
    double K_site_sum = 0.0, u_tot_sum = 0.0;
    for (int i = 0; i < N; ++i) {
        const int *bn = &bwd_nbr[13 * i];
        double s_loc = 0.0, k_loc = 0.0;
        for (int b = 0; b < 13; ++b) {
            int ef = 13 * i + b;
            int eb = 13 * bn[b] + b;
            int sh = leb26_shell(b);
            s_loc += wdir[b] * (s_edge_out[ef] + s_edge_out[eb]);
            k_loc += wdir[b] * (s_edge_out[ef] * K_init3[sh] + s_edge_out[eb] * K_init3[sh]);
        }
        s_site_out[i] = s_loc;
        u_lat_out[i] = u_acc[i] * inv_p;
        K_site_sum += k_loc;
        u_tot_sum += u_lat_out[i];
    }

    for (int sh = 0; sh < 3; ++sh) {
        diag14[sh] = K_sh[sh] / (double)cnt_sh[sh];
        diag14[3 + sh] = c_sh[sh] / (double)cnt_sh[sh];
    }
    diag14[6] = min_K;
    diag14[7] = max_K;
    diag14[8] = max_ne;
    diag14[9] = K_site_sum / (double)N;
    diag14[10] = fabs((E_end - E_start) - sum_dE_all) / (1.0 + fabs(E_start) + fabs(E_end));
    diag14[11] = K_mean_h1 / (double)half_prod;
    diag14[12] = K_mean_h2 / (double)(n_prod - half_prod);
    diag14[13] = u_tot_sum / (double)N;

    free(q); free(K); free(K_acc); free(c_acc); free(c_ep); free(c_end);
    free(u_acc); free(fwd_nbr); free(bwd_nbr);
}

/* Real-time pulsed-schedule living CLR memory bath (zero / single / repeated / DC) */
void run_lebedev26_pulsed_clr_memory_cb16(
    int L, double beta_amb, const double *dbeta_spatial, const int *core_mask,
    const double *pulse_sched, int n_meas, const double *K_init3,
    double eta_dt, int n_therm, int freeze_K,
    uint32_t k0, uint32_t k1,
    double *s_core_ts, double *diag6
) {
    init_uclr_table();
    const int N = L * L * L;
    const size_t M = (size_t)13 * (size_t)N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * M);
    double *c_ep = (double *)malloc(sizeof(double) * M);
    int *fwd_nbr = (int *)malloc(sizeof(int) * M);
    int *bwd_nbr = (int *)malloc(sizeof(int) * M);
    build_leb26_nbrs(L, fwd_nbr, bwd_nbr);

    for (int i = 0; i < N; ++i) {
        q[4*i+0] = 1.0; q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0;
        for (int b = 0; b < 13; ++b) K[13*i + b] = K_init3[leb26_shell(b)];
    }

    double lam[13], wdir[13], invK0[3];
    for (int b = 0; b < 13; ++b) {
        lam[b] = leb26_lambda(b);
        wdir[b] = leb26_wdir(b);
    }
    for (int sh = 0; sh < 3; ++sh) invK0[sh] = 1.0 / K_init3[sh];

    int n_core = 0;
    for (int i = 0; i < N; ++i) if (core_mask[i]) n_core += 1;
    const double inv_core = (n_core > 0) ? (1.0 / (double)n_core) : 0.0;

    const int n_tot = n_therm + n_meas;
    double min_K = 1e30, max_K = -1e30, max_ne = 0.0;
    double s_core_sum = 0.0, s_glob_end = 0.0;

    for (int ep = 0; ep < n_tot; ++ep) {
        double sched = (ep >= n_therm) ? pulse_sched[ep - n_therm] : 0.0;
        memset(c_ep, 0, sizeof(double) * M);

        for (int half = 0; half < 2; ++half) {
            for (int cstep = 0; cstep < 8; ++cstep) {
                int col = (half == 0) ? cstep : (7 - cstep);
                int px = (col >> 2) & 1, py = (col >> 1) & 1, pz = col & 1;
                for (int x = px; x < L; x += 2) {
                    for (int y = py; y < L; y += 2) {
                        for (int z = pz; z < L; z += 2) {
                            int i = idx3(x, y, z, L);
                            double bi = beta_amb + sched * dbeta_spatial[i];
                            double h[4] = {0.0, 0.0, 0.0, 0.0};
                            const int *fn = &fwd_nbr[13 * i];
                            const int *bn = &bwd_nbr[13 * i];
                            for (int b = 0; b < 13; ++b) {
                                int j = fn[b];
                                double Kf = freeze_K ? K_init3[leb26_shell(b)] : K[13 * i + b];
                                double w = bi * lam[b] * Kf;
                                const double *qj = &q[4 * j];
                                h[0] += w * qj[0]; h[1] += w * qj[1];
                                h[2] += w * qj[2]; h[3] += w * qj[3];

                                int p = bn[b];
                                double Kb = freeze_K ? K_init3[leb26_shell(b)] : K[13 * p + b];
                                double wb = bi * lam[b] * Kb;
                                const double *qp = &q[4 * p];
                                h[0] += wb * qp[0]; h[1] += wb * qp[1];
                                h[2] += wb * qp[2]; h[3] += wb * qp[3];
                            }
                            double hn = sqrt(h[0]*h[0] + h[1]*h[1] + h[2]*h[2] + h[3]*h[3]);
                            double h_hat[4] = {1.0, 0.0, 0.0, 0.0};
                            if (hn > 1e-12) {
                                double inv_hn = 1.0 / hn;
                                for (int c = 0; c < 4; ++c) h_hat[c] = h[c] * inv_hn;
                            }
                            uint32_t c_hi = (uint32_t)(ep * 2 + half);
                            uint32_t sc = 0;
                            double q_new[4];
                            sample_s3_gibbs_wood(hn, h_hat, k0, k1, c_hi, (uint32_t)i, &sc, q_new);
                            double qn = sqrt(q_new[0]*q_new[0]+q_new[1]*q_new[1]+q_new[2]*q_new[2]+q_new[3]*q_new[3]);
                            double ne = fabs(qn - 1.0);
                            if (ne > max_ne) max_ne = ne;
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
                }
            }
        }

        for (size_t e = 0; e < M; ++e) {
            double Ke = K[e];
            double Kn = Ke + eta_dt * (c_ep[e] * bessel_R_su2(Ke) - Ke / 13.0);
            if (Kn < 0.05) Kn = 0.05;
            if (Kn > 19.5) Kn = 19.5;
            K[e] = Kn;
            if (ep >= n_therm) {
                if (Kn < min_K) min_K = Kn;
                if (Kn > max_K) max_K = Kn;
            }
        }

        if (ep >= n_therm) {
            int m = ep - n_therm;
            double sc_acc = 0.0, sg_acc = 0.0;
            for (int i = 0; i < N; ++i) {
                if (!core_mask[i] && ep < n_tot - 1) continue;
                const int *bn = &bwd_nbr[13 * i];
                double s_loc = 0.0;
                for (int b = 0; b < 13; ++b) {
                    int sh = leb26_shell(b);
                    int ef = 13 * i + b;
                    int eb = 13 * bn[b] + b;
                    s_loc += wdir[b] * (K[ef] + K[eb]) * invK0[sh];
                }
                if (core_mask[i]) sc_acc += s_loc;
                if (ep == n_tot - 1) sg_acc += s_loc;
            }
            double sc_mean = sc_acc * inv_core;
            s_core_ts[m] = sc_mean;
            s_core_sum += sc_mean;
            if (ep == n_tot - 1) s_glob_end = sg_acc / (double)N;
        }
    }

    diag6[0] = min_K;
    diag6[1] = max_K;
    diag6[2] = max_ne;
    diag6[3] = (n_meas > 0) ? (s_core_sum / (double)n_meas) : 0.0;
    diag6[4] = s_glob_end;
    diag6[5] = (double)n_core;

    free(q); free(K); free(c_ep); free(fwd_nbr); free(bwd_nbr);
}

/* ============================================================================
 * 2. 4TH-ORDER ISOTROPIC LEBEDEV-26 WAVE OPERATOR & 3D CAVITY PDE ENGINE
 * ============================================================================ */
static void apply_leb26_laplacian_core(
    int L, const int *fwd_nbr, const double *s_edge, const double *h, double *Lh
) {
    const int N = L * L * L;
    double iso_w[13];
    for (int b = 0; b < 13; ++b) iso_w[b] = leb26_iso_w(b);
    memset(Lh, 0, sizeof(double) * (size_t)N);
    for (int i = 0; i < N; ++i) {
        double hi = h[i];
        const int *fn = &fwd_nbr[13 * i];
        for (int b = 0; b < 13; ++b) {
            int j = fn[b];
            double w = iso_w[b] * s_edge[13 * i + b];
            double flux = w * (h[j] - hi);
            Lh[i] += flux;
            Lh[j] -= flux;
        }
    }
}

void eval_leb26_laplacian_cb16(int L, const double *s_edge, const double *h, double *Lh_out) {
    const int N = L * L * L;
    const size_t M = (size_t)13 * (size_t)N;
    int *fwd_nbr = (int *)malloc(sizeof(int) * M);
    int *bwd_nbr = (int *)malloc(sizeof(int) * M);
    build_leb26_nbrs(L, fwd_nbr, bwd_nbr);
    apply_leb26_laplacian_core(L, fwd_nbr, s_edge, h, Lh_out);
    free(fwd_nbr); free(bwd_nbr);
}

double eval_mode_rayleigh_omega_cb16(
    int L, const double *s_edge, const double *s_site, int m_x
) {
    const int N = L * L * L;
    const size_t M = (size_t)13 * (size_t)N;
    int *fwd_nbr = (int *)malloc(sizeof(int) * M);
    int *bwd_nbr = (int *)malloc(sizeof(int) * M);
    build_leb26_nbrs(L, fwd_nbr, bwd_nbr);
    double iso_w[13];
    for (int b = 0; b < 13; ++b) iso_w[b] = leb26_iso_w(b);

    double *phi = (double *)malloc(sizeof(double) * (size_t)N);
    double kx = 2.0 * M_PI * (double)m_x / (double)L;
    for (int x = 0; x < L; ++x) {
        double cx = cos(kx * (double)x);
        for (int y = 0; y < L; ++y) {
            for (int z = 0; z < L; ++z) {
                phi[idx3(x, y, z, L)] = cx;
            }
        }
    }
    double num = 0.0, den = 0.0;
    for (int i = 0; i < N; ++i) {
        den += (phi[i] * phi[i]) / s_site[i];
        const int *fn = &fwd_nbr[13 * i];
        for (int b = 0; b < 13; ++b) {
            double d = phi[fn[b]] - phi[i];
            num += iso_w[b] * s_edge[13 * i + b] * d * d;
        }
    }
    free(phi); free(fwd_nbr); free(bwd_nbr);
    return sqrt(fmax(0.0, num / den));
}

static inline double compute_potential_energy(
    int N, const int *fwd_nbr, const double *iso_w, const double *s_edge, const double *h
) {
    double epot = 0.0;
    for (int i = 0; i < N; ++i) {
        double hi = h[i];
        const int *fn = &fwd_nbr[13 * i];
        for (int b = 0; b < 13; ++b) {
            double d = h[fn[b]] - hi;
            epot += 0.5 * iso_w[b] * s_edge[13 * i + b] * d * d;
        }
    }
    return epot;
}

static inline double compute_kinetic_energy(int N, const double *s_site, const double *pi) {
    double ekin = 0.0;
    for (int i = 0; i < N; ++i) {
        ekin += 0.5 * s_site[i] * pi[i] * pi[i];
    }
    return ekin;
}

/* Fill current bond stiffness s_cur[e] = s_edge0[e] * (1 + h_p * spatial * time_mod) */
static void fill_modulated_s_edge(
    size_t M, const double *s_edge0, const double *mod_bond_spatial,
    int param_mode, double h_p, double time_mod, double *s_cur
) {
    if (param_mode == 0 || h_p == 0.0) {
        memcpy(s_cur, s_edge0, sizeof(double) * M);
        return;
    }
    double amp = h_p * time_mod;
    if (param_mode == 1 || param_mode == 2 || param_mode == 4) {
        double fac = 1.0 + amp;
        for (size_t e = 0; e < M; ++e) s_cur[e] = s_edge0[e] * fac;
    } else {
        for (size_t e = 0; e < M; ++e) s_cur[e] = s_edge0[e] * (1.0 + amp * mod_bond_spatial[e]);
    }
}

/* Fill current site reciprocal inertia s_site_cur (only modulated in param_mode == 4 common-factor control) */
static void fill_modulated_s_site(
    int N, const double *s_site0, int param_mode, double h_p, double time_mod, double *s_site_cur
) {
    if (param_mode == 4 && h_p != 0.0) {
        double fac = 1.0 + h_p * time_mod;
        for (int i = 0; i < N; ++i) s_site_cur[i] = s_site0[i] * fac;
    } else {
        memcpy(s_site_cur, s_site0, sizeof(double) * (size_t)N);
    }
}

/* Time-symmetric Strang-split symplectic-dissipative 3D living-lattice cavity PDE */
void run_living_cavity_pde_cb16(
    int L, const double *s_edge0, const double *s_site0,
    double *h, double *pi,
    double gamma, double beta_sat, double dt, int n_steps, int n_ss_window,
    int drive_mode, const double *f_spatial, double omega_d,
    int n_emit, const int *emit_idx, const double *emit_amp, const double *emit_phase,
    int incoh_emit,
    int param_mode, const double *mod_bond_spatial, double h_p, double omega_p,
    int scramble_period, uint32_t k0, uint32_t k1,
    int m_target, double omega_ray_target,
    double *diag20
) {
    const int N = L * L * L;
    const size_t M = (size_t)13 * (size_t)N;
    int *fwd_nbr = (int *)malloc(sizeof(int) * M);
    int *bwd_nbr = (int *)malloc(sizeof(int) * M);
    build_leb26_nbrs(L, fwd_nbr, bwd_nbr);

    double iso_w[13];
    for (int b = 0; b < 13; ++b) iso_w[b] = leb26_iso_w(b);

    double *s_cur = (double *)malloc(sizeof(double) * M);
    double *s_next = (double *)malloc(sizeof(double) * M);
    double *ss_cur = (double *)malloc(sizeof(double) * (size_t)N);
    double *ss_next = (double *)malloc(sizeof(double) * (size_t)N);
    double *Lh = (double *)malloc(sizeof(double) * (size_t)N);
    double *f_cur = (double *)calloc((size_t)N, sizeof(double));
    double *f_nxt = (double *)calloc((size_t)N, sizeof(double));
    double *uxc = (double *)malloc(sizeof(double) * (size_t)N);
    double *uxs = (double *)malloc(sizeof(double) * (size_t)N);
    double *uyc = (double *)malloc(sizeof(double) * (size_t)N);
    double *uys = (double *)malloc(sizeof(double) * (size_t)N);
    double *uzc = (double *)malloc(sizeof(double) * (size_t)N);
    double *uzs = (double *)malloc(sizeof(double) * (size_t)N);
    double *emit_phi_cur = (n_emit > 0) ? (double *)malloc(sizeof(double) * (size_t)n_emit) : NULL;

    double s_mean = 0.0;
    for (int i = 0; i < N; ++i) s_mean += s_site0[i];
    s_mean /= (double)N;

    double norm_m = sqrt(2.0 / (double)N);
    double k_t = 2.0 * M_PI * (double)m_target / (double)L;
    for (int x = 0; x < L; ++x) {
        double cx = norm_m * cos(k_t * (double)x);
        double sx = norm_m * sin(k_t * (double)x);
        for (int y = 0; y < L; ++y) {
            double cy = norm_m * cos(k_t * (double)y);
            double sy = norm_m * sin(k_t * (double)y);
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L);
                uxc[i] = cx; uxs[i] = sx;
                uyc[i] = cy; uys[i] = sy;
                uzc[i] = norm_m * cos(k_t * (double)z);
                uzs[i] = norm_m * sin(k_t * (double)z);
            }
        }
    }
    if (n_emit > 0) {
        for (int j = 0; j < n_emit; ++j) emit_phi_cur[j] = emit_phase[j];
    }

    int sp = (scramble_period > 0) ? scramble_period : 1;
    double phi_drv_rand = 0.0;
    double phi_par_rand = 0.0;

    /* Initial parametric factor at t = 0 */
    double tmod_0 = 0.0;
    if (param_mode == 1 || param_mode == 3 || param_mode == 4) {
        tmod_0 = 1.0; /* cos(0) */
    } else if (param_mode == 2) {
        uint32_t r[4];
        philox4x32_10(0u, 1u, 0x31415926u, 0u, k0, k1, r);
        phi_par_rand = 2.0 * M_PI * u01(r[0]);
        tmod_0 = cos(phi_par_rand);
    }
    fill_modulated_s_edge(M, s_edge0, mod_bond_spatial, param_mode, h_p, tmod_0, s_cur);
    fill_modulated_s_site(N, s_site0, param_mode, h_p, tmod_0, ss_cur);

    const double E_init = compute_kinetic_energy(N, ss_cur, pi)
                        + compute_potential_energy(N, fwd_nbr, iso_w, s_cur, h);
    double E_max = E_init;

    double W_in_tot = 0.0, W_param_tot = 0.0, W_diss_lin_tot = 0.0, W_diss_sat_tot = 0.0;
    double E_ss_sum = 0.0, E_ss_h1_sum = 0.0, E_ss_h2_sum = 0.0;
    double E_ref_ss_sum = 0.0, Emode_ss_sum = 0.0, Eshell_ss_sum = 0.0, h2_ss_sum = 0.0;
    double Pin_ss_sum = 0.0, Ppar_ss_sum = 0.0, Plin_ss_sum = 0.0, Psat_ss_sum = 0.0;
    const int ss_start = (n_ss_window > 0 && n_ss_window < n_steps) ? (n_steps - n_ss_window) : 0;
    const int ss_half = (n_steps - ss_start) / 2;
    int ss_count = 0, ss_h1_cnt = 0, ss_h2_cnt = 0;

    for (int step = 0; step < n_steps; ++step) {
        double t0 = (double)step * dt;
        double tm = ((double)step + 0.5) * dt;
        double t1 = ((double)step + 1.0) * dt;

        /* Refresh scrambled phases at block boundaries */
        if (step % sp == 0) {
            uint32_t blk = (uint32_t)(step / sp);
            if (drive_mode == 2) {
                uint32_t r[4];
                philox4x32_10(blk, 2u, 0x27182818u, 0u, k0, k1, r);
                phi_drv_rand = 2.0 * M_PI * u01(r[0]);
            }
            if (drive_mode == 3 && incoh_emit && n_emit > 0) {
                for (int j = 0; j < n_emit; ++j) {
                    uint32_t r[4];
                    philox4x32_10(blk, 3u, (uint32_t)j, 0x16180339u, k0, k1, r);
                    emit_phi_cur[j] = 2.0 * M_PI * u01(r[0]);
                }
            }
            if (param_mode == 2 && step > 0) {
                uint32_t r[4];
                philox4x32_10(blk, 1u, 0x31415926u, 0u, k0, k1, r);
                phi_par_rand = 2.0 * M_PI * u01(r[0]);
            }
        }

        /* 1. Parametric Hamiltonian shift t0 -> tm at fixed (h, pi) */
        double dW_par = 0.0;
        if (param_mode != 0 && h_p != 0.0) {
            double tmod_m = (param_mode == 2) ? cos(omega_p * tm + phi_par_rand) : cos(omega_p * tm);
            fill_modulated_s_edge(M, s_edge0, mod_bond_spatial, param_mode, h_p, tmod_m, s_next);
            for (int i = 0; i < N; ++i) {
                double hi = h[i];
                const int *fn = &fwd_nbr[13 * i];
                for (int b = 0; b < 13; ++b) {
                    int e = 13 * i + b;
                    double ds = s_next[e] - s_cur[e];
                    if (ds != 0.0) {
                        double d = h[fn[b]] - hi;
                        dW_par += 0.5 * iso_w[b] * ds * d * d;
                    }
                }
            }
            memcpy(s_cur, s_next, sizeof(double) * M);
            if (param_mode == 4) {
                fill_modulated_s_site(N, s_site0, param_mode, h_p, tmod_m, ss_next);
                for (int i = 0; i < N; ++i) {
                    dW_par += 0.5 * (ss_next[i] - ss_cur[i]) * pi[i] * pi[i];
                }
                memcpy(ss_cur, ss_next, sizeof(double) * (size_t)N);
            }
        }

        /* 2. First half-step exact implicit-midpoint damping (linear + nonlinear saturation) */
        double dW_lin = 0.0, dW_sat = 0.0;
        if (gamma > 0.0 || beta_sat > 0.0) {
            for (int i = 0; i < N; ++i) {
                double g_lin = gamma;
                double g_sat = beta_sat * h[i] * h[i];
                double g_eff = g_lin + g_sat;
                if (g_eff > 0.0) {
                    double a = 0.25 * dt * g_eff;
                    double p_old = pi[i];
                    double p_new = p_old * (1.0 - a) / (1.0 + a);
                    double dE = 0.5 * ss_cur[i] * (p_old * p_old - p_new * p_new);
                    dW_lin += dE * (g_lin / g_eff);
                    dW_sat += dE * (g_sat / g_eff);
                    pi[i] = p_new;
                }
            }
        }

        /* 3. Build external drive f_cur (t0) and f_nxt (t1) */
        double dW_in = 0.0;
        if (drive_mode == 1) {
            double c0 = cos(omega_d * t0), c1 = cos(omega_d * t1);
            for (int i = 0; i < N; ++i) {
                f_cur[i] = f_spatial[i] * c0;
                f_nxt[i] = f_spatial[i] * c1;
            }
        } else if (drive_mode == 2) {
            double c0 = cos(omega_d * t0 + phi_drv_rand);
            double c1 = cos(omega_d * t1 + phi_drv_rand);
            for (int i = 0; i < N; ++i) {
                f_cur[i] = f_spatial[i] * c0;
                f_nxt[i] = f_spatial[i] * c1;
            }
        } else if (drive_mode == 3 && n_emit > 0) {
            memset(f_cur, 0, sizeof(double) * (size_t)N);
            memset(f_nxt, 0, sizeof(double) * (size_t)N);
            for (int j = 0; j < n_emit; ++j) {
                int idx = emit_idx[j];
                double amp = emit_amp[j];
                double ph = emit_phi_cur[j];
                f_cur[idx] += amp * cos(omega_d * t0 + ph);
                f_nxt[idx] += amp * cos(omega_d * t1 + ph);
            }
        }

        /* 4. Velocity-Verlet symplectic step at fixed (s_cur, ss_cur) */
        apply_leb26_laplacian_core(L, fwd_nbr, s_cur, h, Lh);
        if (drive_mode != 0) {
            for (int i = 0; i < N; ++i) {
                pi[i] += 0.5 * dt * (Lh[i] + f_cur[i]);
                double vel = ss_cur[i] * pi[i];
                h[i] += dt * vel;
                dW_in += 0.5 * dt * (f_cur[i] + f_nxt[i]) * vel;
            }
        } else {
            for (int i = 0; i < N; ++i) {
                pi[i] += 0.5 * dt * Lh[i];
                h[i] += dt * ss_cur[i] * pi[i];
            }
        }
        apply_leb26_laplacian_core(L, fwd_nbr, s_cur, h, Lh);
        if (drive_mode != 0) {
            for (int i = 0; i < N; ++i) pi[i] += 0.5 * dt * (Lh[i] + f_nxt[i]);
        } else {
            for (int i = 0; i < N; ++i) pi[i] += 0.5 * dt * Lh[i];
        }

        /* 5. Second half-step exact implicit-midpoint damping */
        if (gamma > 0.0 || beta_sat > 0.0) {
            for (int i = 0; i < N; ++i) {
                double g_lin = gamma;
                double g_sat = beta_sat * h[i] * h[i];
                double g_eff = g_lin + g_sat;
                if (g_eff > 0.0) {
                    double a = 0.25 * dt * g_eff;
                    double p_old = pi[i];
                    double p_new = p_old * (1.0 - a) / (1.0 + a);
                    double dE = 0.5 * ss_cur[i] * (p_old * p_old - p_new * p_new);
                    dW_lin += dE * (g_lin / g_eff);
                    dW_sat += dE * (g_sat / g_eff);
                    pi[i] = p_new;
                }
            }
        }

        /* 6. Parametric Hamiltonian shift tm -> t1 at fixed (h_{n+1}, pi_{n+1}) */
        if (param_mode != 0 && h_p != 0.0) {
            double tmod_1 = (param_mode == 2) ? cos(omega_p * t1 + phi_par_rand) : cos(omega_p * t1);
            fill_modulated_s_edge(M, s_edge0, mod_bond_spatial, param_mode, h_p, tmod_1, s_next);
            for (int i = 0; i < N; ++i) {
                double hi = h[i];
                const int *fn = &fwd_nbr[13 * i];
                for (int b = 0; b < 13; ++b) {
                    int e = 13 * i + b;
                    double ds = s_next[e] - s_cur[e];
                    if (ds != 0.0) {
                        double d = h[fn[b]] - hi;
                        dW_par += 0.5 * iso_w[b] * ds * d * d;
                    }
                }
            }
            memcpy(s_cur, s_next, sizeof(double) * M);
            if (param_mode == 4) {
                fill_modulated_s_site(N, s_site0, param_mode, h_p, tmod_1, ss_next);
                for (int i = 0; i < N; ++i) {
                    dW_par += 0.5 * (ss_next[i] - ss_cur[i]) * pi[i] * pi[i];
                }
                memcpy(ss_cur, ss_next, sizeof(double) * (size_t)N);
            }
        }

        W_in_tot += dW_in;
        W_param_tot += dW_par;
        W_diss_lin_tot += dW_lin;
        W_diss_sat_tot += dW_sat;

        /* Accumulate steady-state diagnostics */
        if (step >= ss_start || step == n_steps - 1) {
            double e_tot = compute_kinetic_energy(N, ss_cur, pi)
                         + compute_potential_energy(N, fwd_nbr, iso_w, s_cur, h);
            if (e_tot > E_max) E_max = e_tot;

            if (step >= ss_start) {
                /* Parseval-exact common L2 spectral metric (provably in [0, 1] by Bessel's inequality) */
                double hxc = 0.0, hxs = 0.0, pxc = 0.0, pxs = 0.0;
                double hyc = 0.0, hys = 0.0, pyc = 0.0, pys = 0.0;
                double hzc = 0.0, hzs = 0.0, pzc = 0.0, pzs = 0.0;
                double h2 = 0.0, p2 = 0.0;
                for (int i = 0; i < N; ++i) {
                    double hi = h[i];
                    double pi_i = pi[i];
                    hxc += uxc[i] * hi; hxs += uxs[i] * hi;
                    pxc += uxc[i] * pi_i; pxs += uxs[i] * pi_i;
                    hyc += uyc[i] * hi; hys += uys[i] * hi;
                    pyc += uyc[i] * pi_i; pys += uys[i] * pi_i;
                    hzc += uzc[i] * hi; hzs += uzs[i] * hi;
                    pzc += uzc[i] * pi_i; pzs += uzs[i] * pi_i;
                    h2 += hi * hi;
                    p2 += pi_i * pi_i;
                }
                double w2_s = omega_ray_target * omega_ray_target / s_mean;
                double e_ref = 0.5 * s_mean * p2 + 0.5 * w2_s * h2;
                double e_mx = 0.5 * s_mean * (pxc*pxc + pxs*pxs) + 0.5 * w2_s * (hxc*hxc + hxs*hxs);
                double e_my = 0.5 * s_mean * (pyc*pyc + pys*pys) + 0.5 * w2_s * (hyc*hyc + hys*hys);
                double e_mz = 0.5 * s_mean * (pzc*pzc + pzs*pzs) + 0.5 * w2_s * (hzc*hzc + hzs*hzs);
                E_ss_sum += e_tot;
                E_ref_ss_sum += e_ref;
                Emode_ss_sum += e_mx;
                Eshell_ss_sum += (e_mx + e_my + e_mz);
                h2_ss_sum += h2 / (double)N;
                Pin_ss_sum += dW_in / dt;
                Ppar_ss_sum += dW_par / dt;
                Plin_ss_sum += dW_lin / dt;
                Psat_ss_sum += dW_sat / dt;
                if (step - ss_start < ss_half) {
                    E_ss_h1_sum += e_tot;
                    ss_h1_cnt += 1;
                } else {
                    E_ss_h2_sum += e_tot;
                    ss_h2_cnt += 1;
                }
                ss_count += 1;
            }
        }
    }

    const double E_final = compute_kinetic_energy(N, ss_cur, pi)
                         + compute_potential_energy(N, fwd_nbr, iso_w, s_cur, h);
    if (E_final > E_max) E_max = E_final;

    double inv_ss = (ss_count > 0) ? (1.0 / (double)ss_count) : 0.0;
    double E_ss = E_ss_sum * inv_ss;
    double E_ref_ss = E_ref_ss_sum * inv_ss;
    double Emode_ss = Emode_ss_sum * inv_ss;
    double Eshell_ss = Eshell_ss_sum * inv_ss;
    double scale = fmax(W_diss_lin_tot + W_diss_sat_tot, fmax(E_max, 1e-12));
    double fl_err = fabs((E_final - E_init) - (W_in_tot + W_param_tot - W_diss_lin_tot - W_diss_sat_tot)) / scale;

    diag20[0] = E_init;
    diag20[1] = E_final;
    diag20[2] = E_ss;
    diag20[3] = Emode_ss;
    diag20[4] = (E_ref_ss > 1e-30) ? (Emode_ss / E_ref_ss) : 0.0;
    diag20[5] = Pin_ss_sum * inv_ss;
    diag20[6] = Ppar_ss_sum * inv_ss;
    diag20[7] = Plin_ss_sum * inv_ss;
    diag20[8] = Psat_ss_sum * inv_ss;
    diag20[9] = W_in_tot;
    diag20[10] = W_param_tot;
    diag20[11] = W_diss_lin_tot;
    diag20[12] = W_diss_sat_tot;
    diag20[13] = fl_err;
    diag20[14] = E_max;
    diag20[15] = sqrt(fmax(0.0, h2_ss_sum * inv_ss));
    diag20[16] = Eshell_ss;
    diag20[17] = (E_ref_ss > 1e-30) ? (Eshell_ss / E_ref_ss) : 0.0;
    diag20[18] = (ss_h1_cnt > 0) ? (E_ss_h1_sum / (double)ss_h1_cnt) : E_ss;
    diag20[19] = (ss_h2_cnt > 0) ? (E_ss_h2_sum / (double)ss_h2_cnt) : E_ss;

    free(fwd_nbr); free(bwd_nbr); free(s_cur); free(s_next); free(ss_cur); free(ss_next);
    free(Lh); free(f_cur); free(f_nxt);
    free(uxc); free(uxs); free(uyc); free(uys); free(uzc); free(uzs);
    if (emit_phi_cur) free(emit_phi_cur);
}
"""


_LIB_CACHE: ctypes.CDLL | None = None
_C99_SHA256 = hashlib.sha256(C99_CB16_SRC.encode("utf-8")).hexdigest()


def get_c99_sha256() -> str:
    return _C99_SHA256


def get_cb16_lib() -> ctypes.CDLL:
    global _LIB_CACHE
    if _LIB_CACHE is not None:
        return _LIB_CACHE
    cache_dir = Path("/tmp/cb16_c99_cache")
    cache_dir.mkdir(parents=True, exist_ok=True)
    tag = _C99_SHA256[:16]
    c_path = cache_dir / f"cb16_engine_{tag}.c"
    so_path = cache_dir / f"cb16_engine_{tag}.so"
    if not so_path.exists():
        c_path.write_text(C99_CB16_SRC, encoding="utf-8")
        cmd = [
            "cc", "-O3", "-std=c99", "-ffp-contract=off",
            "-Wall", "-Wextra", "-Werror",
            "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path),
        ]
        subprocess.run(cmd, check=True)
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    u32 = ctypes.c_uint32
    ci = ctypes.c_int
    cd = ctypes.c_double

    lib.verify_uclr_table_cb16.argtypes = [ci, dp, dp]
    lib.verify_uclr_table_cb16.restype = None

    lib.verify_wood_s3_sampler_cb16.argtypes = [cd, ci, u32, u32, dp]
    lib.verify_wood_s3_sampler_cb16.restype = None

    lib.run_lebedev26_living_bath_cb16.argtypes = [
        ci, dp, dp, cd, ci, ci, ci, u32, u32, dp, dp, dp, dp
    ]
    lib.run_lebedev26_living_bath_cb16.restype = None

    lib.run_lebedev26_pulsed_clr_memory_cb16.argtypes = [
        ci, cd, dp, ip, dp, ci, dp, cd, ci, ci, u32, u32, dp, dp
    ]
    lib.run_lebedev26_pulsed_clr_memory_cb16.restype = None

    lib.eval_leb26_laplacian_cb16.argtypes = [ci, dp, dp, dp]
    lib.eval_leb26_laplacian_cb16.restype = None

    lib.eval_mode_rayleigh_omega_cb16.argtypes = [ci, dp, dp, ci]
    lib.eval_mode_rayleigh_omega_cb16.restype = cd

    lib.run_living_cavity_pde_cb16.argtypes = [
        ci, dp, dp, dp, dp,
        cd, cd, cd, ci, ci,
        ci, dp, cd,
        ci, ip, dp, dp, ci,
        ci, dp, cd, cd,
        ci, u32, u32,
        ci, cd,
        dp,
    ]
    lib.run_living_cavity_pde_cb16.restype = None

    _LIB_CACHE = lib
    return lib


def make_cb16_key(namespace: int, stage_id: int, block_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Strictly disjoint Philox-4x32-10 key pair inside the given CB-016 namespace."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= block_id < 4096
    k0 = (namespace ^ ((int(stage_id) & 0xFF) << 12) ^ (int(block_id) & 0xFFF)) & 0xFFFFFFFF
    k1 = (
        0x9E3779B9
        ^ ((int(stage_id) & 0xFF) << 16)
        ^ ((int(block_id) & 0xFF) << 8)
        ^ (int(sub_id) & 0xFF)
    ) & 0xFFFFFFFF
    return int(k0), int(k1)


def run_bath(
    L: int, beta_site: np.ndarray, K_init3: list[float],
    eta_dt: float, n_therm: int, n_prod: int, freeze_K: int,
    k0: int, k1: int,
) -> dict[str, Any]:
    lib = get_cb16_lib()
    N = L * L * L
    dp = ctypes.POINTER(ctypes.c_double)
    b_arr = np.ascontiguousarray(beta_site.ravel(), dtype=np.float64)
    k3 = np.ascontiguousarray(K_init3, dtype=np.float64)
    s_edge = np.zeros(13 * N, dtype=np.float64)
    s_site = np.zeros(N, dtype=np.float64)
    u_lat = np.zeros(N, dtype=np.float64)
    diag14 = np.zeros(14, dtype=np.float64)
    lib.run_lebedev26_living_bath_cb16(
        L, b_arr.ctypes.data_as(dp), k3.ctypes.data_as(dp),
        eta_dt, n_therm, n_prod, freeze_K,
        ctypes.c_uint32(k0 & 0xFFFFFFFF), ctypes.c_uint32(k1 & 0xFFFFFFFF),
        s_edge.ctypes.data_as(dp), s_site.ctypes.data_as(dp),
        u_lat.ctypes.data_as(dp), diag14.ctypes.data_as(dp),
    )
    return {
        "s_edge": s_edge,
        "s_site": s_site,
        "u_lat": u_lat,
        "K_sh": diag14[0:3].tolist(),
        "c_sh": diag14[3:6].tolist(),
        "min_K": float(diag14[6]),
        "max_K": float(diag14[7]),
        "max_ne": float(diag14[8]),
        "K_site_mean": float(diag14[9]),
        "first_law_err": float(diag14[10]),
        "K_mean_h1": float(diag14[11]),
        "K_mean_h2": float(diag14[12]),
        "u_tot_mean": float(diag14[13]),
    }


def run_pulsed_clr_memory(
    L: int, beta_amb: float, dbeta_spatial: np.ndarray, core_mask: np.ndarray,
    pulse_sched: np.ndarray, K_init3: list[float],
    eta_dt: float, n_therm: int, freeze_K: int, k0: int, k1: int,
) -> dict[str, Any]:
    lib = get_cb16_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    db_arr = np.ascontiguousarray(dbeta_spatial.ravel(), dtype=np.float64)
    cm_arr = np.ascontiguousarray(core_mask.ravel(), dtype=np.int32)
    ps_arr = np.ascontiguousarray(pulse_sched.ravel(), dtype=np.float64)
    k3 = np.ascontiguousarray(K_init3, dtype=np.float64)
    n_meas = int(ps_arr.size)
    s_ts = np.zeros(n_meas, dtype=np.float64)
    diag6 = np.zeros(6, dtype=np.float64)
    lib.run_lebedev26_pulsed_clr_memory_cb16(
        L, beta_amb, db_arr.ctypes.data_as(dp), cm_arr.ctypes.data_as(ip),
        ps_arr.ctypes.data_as(dp), n_meas, k3.ctypes.data_as(dp),
        eta_dt, n_therm, freeze_K,
        ctypes.c_uint32(k0 & 0xFFFFFFFF), ctypes.c_uint32(k1 & 0xFFFFFFFF),
        s_ts.ctypes.data_as(dp), diag6.ctypes.data_as(dp),
    )
    return {
        "s_core_ts": s_ts,
        "min_K": float(diag6[0]),
        "max_K": float(diag6[1]),
        "max_ne": float(diag6[2]),
        "s_core_mean": float(diag6[3]),
        "s_glob_end": float(diag6[4]),
        "n_core": int(round(diag6[5])),
    }


def eval_rayleigh_omega(L: int, s_edge: np.ndarray, s_site: np.ndarray, m_x: int) -> float:
    lib = get_cb16_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    se = np.ascontiguousarray(s_edge.ravel(), dtype=np.float64)
    ss = np.ascontiguousarray(s_site.ravel(), dtype=np.float64)
    return float(lib.eval_mode_rayleigh_omega_cb16(L, se.ctypes.data_as(dp), ss.ctypes.data_as(dp), int(m_x)))


def eval_laplacian(L: int, s_edge: np.ndarray, h: np.ndarray) -> np.ndarray:
    lib = get_cb16_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    se = np.ascontiguousarray(s_edge.ravel(), dtype=np.float64)
    ha = np.ascontiguousarray(h.ravel(), dtype=np.float64)
    out = np.zeros(L * L * L, dtype=np.float64)
    lib.eval_leb26_laplacian_cb16(L, se.ctypes.data_as(dp), ha.ctypes.data_as(dp), out.ctypes.data_as(dp))
    return out


def run_cavity_pde(
    L: int, s_edge0: np.ndarray, s_site0: np.ndarray,
    h_init: np.ndarray, pi_init: np.ndarray,
    gamma: float, beta_sat: float, dt: float, n_steps: int, n_ss_window: int,
    m_target: int, omega_ray_target: float,
    drive_mode: int = 0, f_spatial: np.ndarray | None = None, omega_d: float = 0.0,
    emit_idx: np.ndarray | None = None, emit_amp: np.ndarray | None = None,
    emit_phase: np.ndarray | None = None, incoh_emit: int = 0,
    param_mode: int = 0, mod_bond_spatial: np.ndarray | None = None,
    h_p: float = 0.0, omega_p: float = 0.0,
    scramble_period: int = 1, k0: int = 0, k1: int = 0,
) -> dict[str, float]:
    lib = get_cb16_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    se = np.ascontiguousarray(s_edge0.ravel(), dtype=np.float64)
    ss = np.ascontiguousarray(s_site0.ravel(), dtype=np.float64)
    h = np.array(h_init.ravel(), dtype=np.float64, copy=True)
    pi = np.array(pi_init.ravel(), dtype=np.float64, copy=True)

    f_arr = np.ascontiguousarray(f_spatial.ravel(), dtype=np.float64) if f_spatial is not None else None
    m_arr = np.ascontiguousarray(mod_bond_spatial.ravel(), dtype=np.float64) if mod_bond_spatial is not None else None
    n_emit = int(emit_idx.size) if emit_idx is not None else 0
    ei_arr = np.ascontiguousarray(emit_idx.ravel(), dtype=np.int32) if emit_idx is not None else None
    ea_arr = np.ascontiguousarray(emit_amp.ravel(), dtype=np.float64) if emit_amp is not None else None
    ep_arr = np.ascontiguousarray(emit_phase.ravel(), dtype=np.float64) if emit_phase is not None else None

    diag20 = np.zeros(20, dtype=np.float64)
    lib.run_living_cavity_pde_cb16(
        L, se.ctypes.data_as(dp), ss.ctypes.data_as(dp),
        h.ctypes.data_as(dp), pi.ctypes.data_as(dp),
        gamma, beta_sat, dt, int(n_steps), int(n_ss_window),
        int(drive_mode),
        f_arr.ctypes.data_as(dp) if f_arr is not None else ctypes.cast(0, dp),
        omega_d,
        n_emit,
        ei_arr.ctypes.data_as(ip) if ei_arr is not None else ctypes.cast(0, ip),
        ea_arr.ctypes.data_as(dp) if ea_arr is not None else ctypes.cast(0, dp),
        ep_arr.ctypes.data_as(dp) if ep_arr is not None else ctypes.cast(0, dp),
        int(incoh_emit),
        int(param_mode),
        m_arr.ctypes.data_as(dp) if m_arr is not None else ctypes.cast(0, dp),
        h_p, omega_p,
        int(scramble_period),
        ctypes.c_uint32(k0 & 0xFFFFFFFF), ctypes.c_uint32(k1 & 0xFFFFFFFF),
        int(m_target), omega_ray_target,
        diag20.ctypes.data_as(dp),
    )
    return {
        "E_init": float(diag20[0]),
        "E_final": float(diag20[1]),
        "E_ss": float(diag20[2]),
        "E_mode_ss": float(diag20[3]),
        "mode_purity_ss": float(diag20[4]),
        "P_in_ss": float(diag20[5]),
        "P_param_ss": float(diag20[6]),
        "P_diss_lin_ss": float(diag20[7]),
        "P_diss_sat_ss": float(diag20[8]),
        "W_in_tot": float(diag20[9]),
        "W_param_tot": float(diag20[10]),
        "W_diss_lin_tot": float(diag20[11]),
        "W_diss_sat_tot": float(diag20[12]),
        "first_law_rel_err": float(diag20[13]),
        "E_max": float(diag20[14]),
        "h_rms_ss": float(diag20[15]),
        "E_shell_ss": float(diag20[16]),
        "shell_purity_ss": float(diag20[17]),
        "E_ss_h1": float(diag20[18]),
        "E_ss_h2": float(diag20[19]),
    }


def build_two_tone_bond_modulation(L: int, m_mod: int) -> np.ndarray:
    """Symmetric midpoint spatial modulation cos(2*pi*m_mod*(x + 0.5*dx)/L) on all 13*N bonds."""
    dx13 = np.array([1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1], dtype=np.float64)
    k = 2.0 * math.pi * float(m_mod) / float(L)
    out = np.zeros((L, L, L, 13), dtype=np.float64)
    x = np.arange(L, dtype=np.float64)[:, None, None, None]
    out[:] = np.cos(k * (x + 0.5 * dx13[None, None, None, :]))
    return out.ravel()
