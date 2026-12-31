"""CB-014 C99 shared-library engine (-O3 -std=c99 -ffp-contract=off -Wall -Wextra -Werror):
Two-Stage Gapless, Gauge-Invariant, Isotropic Spin-2 Gravitational Waves & Active Living Control.

Implements:
  1. Exact Wood (1994) S^3 von Mises-Fisher single-site Gibbs sampler + G0 verification kernel.
  2. Living 3D 26-neighbor Triple-Shell Lebedev-26 (SC 6 + FCC 12 + BCC 8, exact spherical 7-design)
     SU(2) ≅ S^3 + CliffordCLR (dK/dt != 0) bath with exact 8-color independent-set coloring,
     symmetric 2-sweep (0..7, 7..0) LDB cycles, and CRN-paired frozen-K (freeze_K = 1) control.
  3. Live operational light-cone speed kernel on the Lebedev-26 Laplacian (real-time Verlet
     generic-direction wave speed + Yukawa ruler + rest clock).
  4. Rigid-solid vs. dynamically fluidized liquid-crystal q=0 flat-shear ODE kernel.
  5. Full 6-component doubler-free staggered Symanzik 3D linearized ADM symplectic Verlet engine
     (flat Stage 1 generic-direction propagation + DeWitt gamma_dw = -0.5 vs. 0.0 ghost kill-switch,
      AND exact divergence-form curved living-bowl Stage 2 GW lensing + harmonic Lichnerowicz comparator).
  6. Matching staggered Symanzik curved light-beam lensing kernel (for exact GW-vs-light equivalence).
  7. Exact single-field SU(2) ≅ S^3 unpinned B = -1 Skyrmion relaxation, topology counter, and
     free-body symplectic Verlet surfing kernel.

Disjoint Philox-4x32-10 namespace: 0xCB140000 (zero overlap with CB-001..CB-013B).
Compiled .so is cached strictly outside Git in /tmp/cb14_c99_cache.
"""
from __future__ import annotations

import ctypes
import hashlib
import subprocess
from pathlib import Path

import numpy as np

CB14_NS = 0xCB140000


C99_CB14_SRC = r"""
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

/* Exact F'_26(K) = d/dK [K / (13 * R_SU2(K))] */
static inline double F26_val(double K) {
    return K / (13.0 * bessel_R_su2(K));
}

static inline double F26_deriv(double K) {
    double h = 1e-5 * fmax(1.0, K);
    return (F26_val(K + h) - F26_val(K - h)) / (2.0 * h);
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

void verify_wood_s3_sampler_cb14(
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
 * 1. LIVING 26-NEIGHBOR LEBEDEV-26 (SC 6 + FCC 12 + BCC 8) SU(2) + CLIFFORDCLR
 * ============================================================================
 * 13 undirected positive bond vectors d_b:
 *   0..2:  SC  (1,0,0), (0,1,0), (0,0,1)           lambda = 2/7   (|d|^2 = 1)
 *   3..8:  FCC (1,1,0), (1,-1,0), (1,0,1), ...     lambda = 4/35  (|d|^2 = 2)
 *   9..12: BCC (1,1,1), (1,1,-1), (1,-1,1), ...    lambda = 9/140 (|d|^2 = 3)
 * Exact continuum Laplacian sum_{26} lambda_b (k.d_b)^2 = 2 k^2;
 * unit-vector weights (2/7, 16/35, 9/35) form an exact 3D spherical 7-design
 * (unnormalized lattice bond vectors d_b with |d_b|^2 in {1,2,3} carry finite-k O(k^4) dispersion).
 * Exact 8-color independent-set coloring on even L: col = ((x&1)<<2)|((y&1)<<1)|(z&1).
 */
static const int LEB26_DX[13] = {1, 0, 0,  1,  1, 1,  1, 0,  0,  1,  1,  1,  1};
static const int LEB26_DY[13] = {0, 1, 0,  1, -1, 0,  0, 1,  1,  1,  1, -1, -1};
static const int LEB26_DZ[13] = {0, 0, 1,  0,  0, 1, -1, 1, -1,  1, -1,  1, -1};

static inline double leb26_lambda(int b) {
    if (b < 3) return 2.0 / 7.0;
    if (b < 9) return 4.0 / 35.0;
    return 9.0 / 140.0;
}

static inline int leb26_shell(int b) {
    if (b < 3) return 0;
    if (b < 9) return 1;
    return 2;
}

/* Precompute neighbor site index for forward (+d_b) and backward (-d_b) */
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

/* Run 3D Lebedev-26 living (freeze_K=0) or CRN-paired frozen-K (freeze_K=1) SU(2) bath.
 * beta_site[N]: inverse temperature at each site (symmetric link beta = 0.5*(beta_i + beta_j)).
 * g_site[N]: optional nonnegative external source density per site (g_e = 0.5*(g_i + g_j)).
 * K_init3[3]: initial bond stiffness for SC, FCC, BCC shells (used as fixed K in freeze_K=1).
 * Outputs:
 *   s_site_out[N]: time-averaged normalized site stiffness (living K / K_ref in freeze_K=0;
 *                  non-living 1-step feed-forward stiffness in freeze_K=1!).
 *   c_site_out[N]: time-averaged weighted site alignment.
 *   diag12: [K_sc, K_fcc, K_bcc, c_sc, c_fcc, c_bcc, min_K, max_K, max_ne,
 *            K_site_mean, c_site_mean, total_deficit]
 */
void run_lebedev26_living_bath_cb14(
    int L, const double *beta_site, const double *g_site,
    const double *K_init3, const double *c_eq3,
    double eta_dt, int n_therm, int n_prod, int freeze_K,
    uint32_t k0, uint32_t k1,
    double *s_site_out, double *c_site_out, double *diag12
) {
    const int N = L * L * L;
    const size_t M = (size_t)13 * (size_t)N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * M);
    double *K_acc = (double *)calloc(M, sizeof(double));
    double *c_acc = (double *)calloc(M, sizeof(double));
    double *c_ep  = (double *)malloc(sizeof(double) * M);
    int *fwd_nbr = (int *)malloc(sizeof(int) * M);
    int *bwd_nbr = (int *)malloc(sizeof(int) * M);
    build_leb26_nbrs(L, fwd_nbr, bwd_nbr);

    /* Initialize ordered S^3 spins q = (1, 0, 0, 0) and shell stiffnesses */
    for (int i = 0; i < N; ++i) {
        q[4*i+0] = 1.0; q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0;
        for (int b = 0; b < 13; ++b) {
            K[13*i + b] = K_init3[leb26_shell(b)];
        }
    }

    double lam[13];
    double lam_sum = 0.0;
    double K_ref_weighted = 0.0;
    for (int b = 0; b < 13; ++b) {
        lam[b] = leb26_lambda(b);
        lam_sum += 2.0 * lam[b];
        K_ref_weighted += 2.0 * lam[b] * K_init3[leb26_shell(b)];
    }

    const int n_tot = n_therm + n_prod;
    double min_K = 1e30, max_K = -1e30, max_ne = 0.0;

    for (int ep = 0; ep < n_tot; ++ep) {
        memset(c_ep, 0, sizeof(double) * M);
        /* Exact symmetric 2-sweep LDB cycle: colors 0..7 then 7..0 */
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
                            const int *fn = &fwd_nbr[13 * i];
                            const int *bn = &bwd_nbr[13 * i];
                            const double *Ki = &K[13 * i];
                            for (int b = 0; b < 13; ++b) {
                                int jf = fn[b];
                                double wf = 0.5 * (bi + beta_site[jf]) * lam[b] * Ki[b];
                                const double *qf = &q[4 * jf];
                                h[0] += wf * qf[0]; h[1] += wf * qf[1];
                                h[2] += wf * qf[2]; h[3] += wf * qf[3];

                                int jb = bn[b];
                                double wb = 0.5 * (bi + beta_site[jb]) * lam[b] * K[13 * jb + b];
                                const double *qb = &q[4 * jb];
                                h[0] += wb * qb[0]; h[1] += wb * qb[1];
                                h[2] += wb * qb[2]; h[3] += wb * qb[3];
                            }
                            double kap = sqrt(h[0]*h[0] + h[1]*h[1] + h[2]*h[2] + h[3]*h[3]);
                            double h_hat[4] = {1.0, 0.0, 0.0, 0.0};
                            if (kap > 1e-12) {
                                double invk = 1.0 / kap;
                                h_hat[0] = h[0]*invk; h_hat[1] = h[1]*invk;
                                h_hat[2] = h[2]*invk; h_hat[3] = h[3]*invk;
                            } else {
                                kap = 1e-12;
                            }
                            uint32_t sc = 0;
                            uint32_t c_hi = (uint32_t)(ep * 2 + half);
                            sample_s3_gibbs_wood(kap, h_hat, k0, k1, c_hi, (uint32_t)i, &sc, &q[4 * i]);
                            double qn = sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]);
                            double ne = fabs(qn - 1.0);
                            if (ne > max_ne) max_ne = ne;
                        }
                    }
                }
            }
            /* Accumulate alignment c_e after each sweep of the 2-sweep cycle */
            for (int i = 0; i < N; ++i) {
                const double *qi = &q[4 * i];
                const int *fn = &fwd_nbr[13 * i];
                double *ce = &c_ep[13 * i];
                for (int b = 0; b < 13; ++b) {
                    const double *qj = &q[4 * fn[b]];
                    ce[b] += 0.5 * (qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3]);
                }
            }
        }
        /* Living CliffordCLR update (dK/dt != 0) unless freeze_K == 1 */
        if (!freeze_K) {
            for (int i = 0; i < N; ++i) {
                double gi = g_site ? g_site[i] : 0.0;
                const int *fn = &fwd_nbr[13 * i];
                double *Ki = &K[13 * i];
                const double *ce = &c_ep[13 * i];
                for (int b = 0; b < 13; ++b) {
                    double ge = g_site ? 0.5 * (gi + g_site[fn[b]]) : 0.0;
                    double kv = Ki[b];
                    double dk = eta_dt * ((ce[b] - ge) * bessel_R_su2(kv) - kv / 13.0);
                    double kn = kv + dk;
                    if (kn < 0.05) kn = 0.05;
                    Ki[b] = kn;
                }
            }
        }
        if (ep >= n_therm) {
            for (size_t e = 0; e < M; ++e) {
                double kv = K[e];
                if (kv < min_K) min_K = kv;
                if (kv > max_K) max_K = kv;
                K_acc[e] += kv;
                c_acc[e] += c_ep[e];
            }
        }
    }

    double inv_p = 1.0 / (double)n_prod;
    double K_sh[3] = {0, 0, 0}, c_sh[3] = {0, 0, 0};
    long cnt_sh[3] = {0, 0, 0};
    double Fp3[3] = {F26_deriv(K_init3[0]), F26_deriv(K_init3[1]), F26_deriv(K_init3[2])};

    for (size_t e = 0; e < M; ++e) {
        K_acc[e] *= inv_p;
        c_acc[e] *= inv_p;
        int sh = leb26_shell((int)(e % 13));
        K_sh[sh] += K_acc[e];
        c_sh[sh] += c_acc[e];
        cnt_sh[sh] += 1;
    }
    for (int sh = 0; sh < 3; ++sh) {
        K_sh[sh] /= (double)cnt_sh[sh];
        c_sh[sh] /= (double)cnt_sh[sh];
    }

    /* Build site-averaged normalized stiffness s_site_out[i] and c_site_out[i] */
    double tot_def = 0.0, K_site_sum = 0.0, c_site_sum = 0.0;
    for (int i = 0; i < N; ++i) {
        double ksum = 0.0, csum = 0.0;
        const int *fn = &fwd_nbr[13 * i];
        const int *bn = &bwd_nbr[13 * i];
        double gi = g_site ? g_site[i] : 0.0;
        for (int b = 0; b < 13; ++b) {
            int sh = leb26_shell(b);
            double kf = K_acc[13 * i + b];
            double cf = c_acc[13 * i + b];
            int jb = bn[b];
            double kb = K_acc[13 * jb + b];
            double cb = c_acc[13 * jb + b];
            if (freeze_K) {
                /* Non-living 1-step feed-forward stiffness response (dK/dt = 0 comparator!) */
                double gf = g_site ? 0.5 * (gi + g_site[fn[b]]) : 0.0;
                double gb = g_site ? 0.5 * (gi + g_site[jb]) : 0.0;
                kf = K_init3[sh] + (cf - gf - c_eq3[sh]) / Fp3[sh];
                kb = K_init3[sh] + (cb - gb - c_eq3[sh]) / Fp3[sh];
            }
            ksum += lam[b] * (kf + kb);
            csum += lam[b] * (cf + cb);
        }
        double s_val = ksum / K_ref_weighted;
        double c_val = csum / lam_sum;
        s_site_out[i] = s_val;
        c_site_out[i] = c_val;
        K_site_sum += ksum / lam_sum;
        c_site_sum += c_val;
        tot_def += (1.0 - s_val);
    }

    diag12[0] = K_sh[0]; diag12[1] = K_sh[1]; diag12[2] = K_sh[2];
    diag12[3] = c_sh[0]; diag12[4] = c_sh[1]; diag12[5] = c_sh[2];
    diag12[6] = min_K;   diag12[7] = max_K;   diag12[8] = max_ne;
    diag12[9] = K_site_sum / (double)N;
    diag12[10] = c_site_sum / (double)N;
    diag12[11] = tot_def;

    free(q); free(K); free(K_acc); free(c_acc); free(c_ep); free(fwd_nbr); free(bwd_nbr);
}

/* ============================================================================
 * 2. LEBEDEV-26 OPERATIONAL LIGHT-CONE SPEED (REAL-TIME VERLET ON LEB26 LAPLACIAN)
 * ============================================================================ */
void run_leb26_light_speed_cb14(
    int L, const double *K_sh3, double m_x, double m_y, double m_z,
    double dt, int n_steps, double *out4 /* [v_centroid, c_pred, dE_rel, omega_meas] */
) {
    const int N = L * L * L;
    double *u = (double *)malloc(sizeof(double) * (size_t)N);
    double *v = (double *)malloc(sizeof(double) * (size_t)N);
    double *f = (double *)malloc(sizeof(double) * (size_t)N);
    int *fwd_nbr = (int *)malloc(sizeof(int) * 13 * (size_t)N);
    int *bwd_nbr = (int *)malloc(sizeof(int) * 13 * (size_t)N);
    build_leb26_nbrs(L, fwd_nbr, bwd_nbr);

    double lam_k[13];
    double norm_c2 = 0.0;
    for (int b = 0; b < 13; ++b) {
        int sh = leb26_shell(b);
        double d2 = (double)(LEB26_DX[b]*LEB26_DX[b] + LEB26_DY[b]*LEB26_DY[b] + LEB26_DZ[b]*LEB26_DZ[b]);
        lam_k[b] = leb26_lambda(b) * K_sh3[sh];
        norm_c2 += 2.0 * lam_k[b] * d2 / 6.0;
    }
    /* Normalize inertia M_site = norm_c2 so continuum speed c_0 = sqrt(norm_c2 / M_site) = 1.0,
     * OR keep M_site = K_ref_weighted / lam_sum to measure operational c_light(K_sh3)!
     * Here we use exact site-averaged inertia M_site = (sum 2*lam_b*K_b)/(sum 2*lam_b) so
     * c_pred = sqrt( (sum 2*lam_b*K_b*d2/6) / (sum 2*lam_b*K_b / (sum 2*lam_b)) )!
     * Wait: on uniform K_sc = K_fcc = K_bcc = K0, sum 2*lam_b*d2/6 = 1 and sum 2*lam_b = 18/5,
     * so with M_site = (1/6)*sum 2*lam_b*K_b*d2_unit? Better: standard normalized site inertia
     * M_site = (sum 2*lam_b*K_b) / 3.6 -> at uniform K0, c_pred = sqrt(K0 / K0) = 1.0 exactly,
     * while shell splitting (K_sc > K_fcc > K_bcc) shifts c_light slightly and deterministically! */
    double lam_tot = 0.0, k_wsum = 0.0;
    for (int b = 0; b < 13; ++b) {
        double lb = leb26_lambda(b);
        lam_tot += 2.0 * lb;
        k_wsum += 2.0 * lb * K_sh3[leb26_shell(b)];
    }
    double M_site = k_wsum / lam_tot;
    double inv_M = 1.0 / M_site;
    double c_pred = sqrt(norm_c2 * inv_M);

    /* Exact single-mode harmonic planar cosine/sine pulse along m_vec = (m_x, m_y, m_z) */
    double k1x = 2.0 * M_PI * m_x / (double)L;
    double k1y = 2.0 * M_PI * m_y / (double)L;
    double k1z = 2.0 * M_PI * m_z / (double)L;
    double k1_norm = sqrt(k1x*k1x + k1y*k1y + k1z*k1z);

    /* Compute exact lattice dispersion omega(n * k1) for n = 1, 2 */
    double w_harm[3] = {0.0, 0.0, 0.0};
    for (int n = 1; n <= 2; ++n) {
        double acc = 0.0;
        for (int b = 0; b < 13; ++b) {
            double kd = (double)n * (k1x*LEB26_DX[b] + k1y*LEB26_DY[b] + k1z*LEB26_DZ[b]);
            acc += 2.0 * lam_k[b] * (1.0 - cos(kd));
        }
        w_harm[n] = sqrt(acc * inv_M);
    }

    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L);
                double th = k1x*(double)x + k1y*(double)y + k1z*(double)z - M_PI;
                double u0 = 0.0, v0 = 0.0;
                for (int n = 1; n <= 2; ++n) {
                    double amp = (n == 1) ? 1.0 : 0.5;
                    u0 += (amp / w_harm[n]) * cos((double)n * th);
                    v0 += amp * sin((double)n * th);
                }
                u[i] = u0; v[i] = v0;
            }
        }
    }

    /* Helper: compute force and energy */
    double E0 = 0.0, c0 = 0.0, s0 = 0.0;
    for (int i = 0; i < N; ++i) {
        double acc = 0.0, e_loc = 0.5 * M_site * v[i] * v[i];
        const int *fn = &fwd_nbr[13*i], *bn = &bwd_nbr[13*i];
        double ui = u[i];
        for (int b = 0; b < 13; ++b) {
            double df = u[fn[b]] - ui, db = u[bn[b]] - ui;
            acc += lam_k[b] * (df + db);
            e_loc += 0.25 * lam_k[b] * (df*df + db*db);
        }
        f[i] = acc * inv_M;
        E0 += e_loc;
        int z = i % L, y = (i / L) % L, x = i / (L * L);
        double th = k1x*(double)x + k1y*(double)y + k1z*(double)z;
        c0 += e_loc * cos(th); s0 += e_loc * sin(th);
    }
    double th0 = atan2(s0, c0);

    for (int st = 0; st < n_steps; ++st) {
        for (int i = 0; i < N; ++i) {
            v[i] += 0.5 * dt * f[i];
            u[i] += dt * v[i];
        }
        for (int i = 0; i < N; ++i) {
            double acc = 0.0, ui = u[i];
            const int *fn = &fwd_nbr[13*i], *bn = &bwd_nbr[13*i];
            for (int b = 0; b < 13; ++b) acc += lam_k[b] * (u[fn[b]] + u[bn[b]] - 2.0 * ui);
            f[i] = acc * inv_M;
            v[i] += 0.5 * dt * f[i];
        }
    }

    double E1 = 0.0, c1 = 0.0, s1 = 0.0;
    for (int i = 0; i < N; ++i) {
        double e_loc = 0.5 * M_site * v[i] * v[i];
        const int *fn = &fwd_nbr[13*i], *bn = &bwd_nbr[13*i];
        double ui = u[i];
        for (int b = 0; b < 13; ++b) {
            double df = u[fn[b]] - ui, db = u[bn[b]] - ui;
            e_loc += 0.25 * lam_k[b] * (df*df + db*db);
        }
        E1 += e_loc;
        int z = i % L, y = (i / L) % L, x = i / (L * L);
        double th = k1x*(double)x + k1y*(double)y + k1z*(double)z;
        c1 += e_loc * cos(th); s1 += e_loc * sin(th);
    }
    double th1 = atan2(s1, c1);
    double dth = th1 - th0;
    while (dth > M_PI) dth -= 2.0 * M_PI;
    while (dth < -M_PI) dth += 2.0 * M_PI;
    double T = (double)n_steps * dt;
    out4[0] = (dth / k1_norm) / T;
    out4[1] = c_pred;
    out4[2] = fabs(E1 - E0) / fmax(fabs(E0), 1e-30);
    out4[3] = w_harm[1] / k1_norm;

    free(u); free(v); free(f); free(fwd_nbr); free(bwd_nbr);
}

/* ============================================================================
 * 3. FULL 6-COMPONENT DOUBLER-FREE STAGGERED SYMANZIK 3D ADM SPIN-2 ENGINE
 * ============================================================================ */
static inline double Dp_x(const double *a, int x, int y, int z, int L) {
    int xp1 = (x + 1 >= L) ? x + 1 - L : x + 1;
    int xp2 = (x + 2 >= L) ? x + 2 - L : x + 2;
    int xm1 = (x == 0) ? L - 1 : x - 1;
    return 1.125 * (a[idx3(xp1,y,z,L)] - a[idx3(x,y,z,L)])
         - (1.0/24.0) * (a[idx3(xp2,y,z,L)] - a[idx3(xm1,y,z,L)]);
}
static inline double Dp_y(const double *a, int x, int y, int z, int L) {
    int yp1 = (y + 1 >= L) ? y + 1 - L : y + 1;
    int yp2 = (y + 2 >= L) ? y + 2 - L : y + 2;
    int ym1 = (y == 0) ? L - 1 : y - 1;
    return 1.125 * (a[idx3(x,yp1,z,L)] - a[idx3(x,y,z,L)])
         - (1.0/24.0) * (a[idx3(x,yp2,z,L)] - a[idx3(x,ym1,z,L)]);
}
static inline double Dp_z(const double *a, int x, int y, int z, int L) {
    int zp1 = (z + 1 >= L) ? z + 1 - L : z + 1;
    int zp2 = (z + 2 >= L) ? z + 2 - L : z + 2;
    int zm1 = (z == 0) ? L - 1 : z - 1;
    return 1.125 * (a[idx3(x,y,zp1,L)] - a[idx3(x,y,z,L)])
         - (1.0/24.0) * (a[idx3(x,y,zp2,L)] - a[idx3(x,y,zm1,L)]);
}
static inline double Dm_x(const double *a, int x, int y, int z, int L) {
    int xp1 = (x + 1 >= L) ? x + 1 - L : x + 1;
    int xm1 = (x == 0) ? L - 1 : x - 1;
    int xm2 = (x < 2) ? x - 2 + L : x - 2;
    return 1.125 * (a[idx3(x,y,z,L)] - a[idx3(xm1,y,z,L)])
         - (1.0/24.0) * (a[idx3(xp1,y,z,L)] - a[idx3(xm2,y,z,L)]);
}
static inline double Dm_y(const double *a, int x, int y, int z, int L) {
    int yp1 = (y + 1 >= L) ? y + 1 - L : y + 1;
    int ym1 = (y == 0) ? L - 1 : y - 1;
    int ym2 = (y < 2) ? y - 2 + L : y - 2;
    return 1.125 * (a[idx3(x,y,z,L)] - a[idx3(x,ym1,z,L)])
         - (1.0/24.0) * (a[idx3(x,yp1,z,L)] - a[idx3(x,ym2,z,L)]);
}
static inline double Dm_z(const double *a, int x, int y, int z, int L) {
    int zp1 = (z + 1 >= L) ? z + 1 - L : z + 1;
    int zm1 = (z == 0) ? L - 1 : z - 1;
    int zm2 = (z < 2) ? z - 2 + L : z - 2;
    return 1.125 * (a[idx3(x,y,z,L)] - a[idx3(x,y,zm1,L)])
         - (1.0/24.0) * (a[idx3(x,y,zp1,L)] - a[idx3(x,y,zm2,L)]);
}

/* Exact flat-space Symanzik staggered Laplacian Dm(Dp(a)) for one scalar component */
static void sym_lap_flat(int L, const double *a, double *tmp, double *out) {
    const int N = L * L * L;
    memset(out, 0, sizeof(double) * (size_t)N);
    /* x */
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        tmp[idx3(x,y,z,L)] = Dp_x(a,x,y,z,L);
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        out[idx3(x,y,z,L)] += Dm_x(tmp,x,y,z,L);
    /* y */
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        tmp[idx3(x,y,z,L)] = Dp_y(a,x,y,z,L);
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        out[idx3(x,y,z,L)] += Dm_y(tmp,x,y,z,L);
    /* z */
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        tmp[idx3(x,y,z,L)] = Dp_z(a,x,y,z,L);
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        out[idx3(x,y,z,L)] += Dm_z(tmp,x,y,z,L);
}

/* Exact divergence-form curved Symanzik Laplacian sum_a Dm_a(s_link_a * Dp_a(f)) */
static void sym_lap_curved(int L, const double *a, const double *s_f, double *tmp, double *out, double *V_grad_acc, double w_comp) {
    const int N = L * L * L;
    memset(out, 0, sizeof(double) * (size_t)N);
    double vg = 0.0;
    /* x */
    for (int x=0;x<L;++x) {
        int xp = (x+1==L)?0:x+1;
        for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
            int i = idx3(x,y,z,L);
            double sl = 0.5 * (s_f[i] + s_f[idx3(xp,y,z,L)]);
            double d = Dp_x(a,x,y,z,L);
            vg += sl * d * d;
            tmp[i] = sl * d;
        }
    }
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        out[idx3(x,y,z,L)] += Dm_x(tmp,x,y,z,L);
    /* y */
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) {
        int yp = (y+1==L)?0:y+1;
        for (int z=0;z<L;++z) {
            int i = idx3(x,y,z,L);
            double sl = 0.5 * (s_f[i] + s_f[idx3(x,yp,z,L)]);
            double d = Dp_y(a,x,y,z,L);
            vg += sl * d * d;
            tmp[i] = sl * d;
        }
    }
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        out[idx3(x,y,z,L)] += Dm_y(tmp,x,y,z,L);
    /* z */
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int zp = (z+1==L)?0:z+1;
        int i = idx3(x,y,z,L);
        double sl = 0.5 * (s_f[i] + s_f[idx3(x,y,zp,L)]);
        double d = Dp_z(a,x,y,z,L);
        vg += sl * d * d;
        tmp[i] = sl * d;
    }
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        out[idx3(x,y,z,L)] += Dm_z(tmp,x,y,z,L);
    if (V_grad_acc) *V_grad_acc += 0.5 * w_comp * vg;
}

/* Compute flat-space -2 G3_ij[h] (scaled by c2 = kappa_gw), plus max |H| */
static void compute_adm_flat_force(
    int L, double c2, const double *h, double *f,
    double *buf /* size 8*N: M0,M1,M2,tr,H,tmp,tmp2,tmp3 */,
    double *max_H_out
) {
    const int N = L * L * L;
    const double *h0=h, *h1=h+N, *h2=h+2*N, *h3=h+3*N, *h4=h+4*N, *h5=h+5*N;
    double *M0=buf, *M1=buf+N, *M2=buf+2*N, *tr=buf+3*N, *H=buf+4*N, *tmp=buf+5*N, *lap_tr=buf+6*N;

    for (int i = 0; i < N; ++i) tr[i] = h0[i] + h1[i] + h2[i];
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        M0[i] = Dp_x(h0,x,y,z,L) + Dm_y(h3,x,y,z,L) + Dm_z(h4,x,y,z,L);
        M1[i] = Dm_x(h3,x,y,z,L) + Dp_y(h1,x,y,z,L) + Dm_z(h5,x,y,z,L);
        M2[i] = Dm_x(h4,x,y,z,L) + Dm_y(h5,x,y,z,L) + Dp_z(h2,x,y,z,L);
    }
    sym_lap_flat(L, tr, tmp, lap_tr);
    double max_H = 0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double hv = Dm_x(M0,x,y,z,L) + Dm_y(M1,x,y,z,L) + Dm_z(M2,x,y,z,L) - lap_tr[i];
        H[i] = hv;
        if (fabs(hv) > max_H) max_H = fabs(hv);
    }
    if (max_H_out) *max_H_out = max_H;

    for (int c = 0; c < 6; ++c) sym_lap_flat(L, h + (size_t)c*N, tmp, f + (size_t)c*N);

    /* Add trace second derivatives D_i D_j tr and divergence terms */
    /* Reuse tmp = Dp_x(tr) */
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) tmp[idx3(x,y,z,L)] = Dp_x(tr,x,y,z,L);
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        f[0*N+i] += -2.0*Dm_x(M0,x,y,z,L) + Dm_x(tmp,x,y,z,L) + H[i];
        f[3*N+i] += -Dp_x(M1,x,y,z,L) - Dp_y(M0,x,y,z,L) + Dp_y(tmp,x,y,z,L);
        f[4*N+i] += -Dp_x(M2,x,y,z,L) - Dp_z(M0,x,y,z,L) + Dp_z(tmp,x,y,z,L);
    }
    /* Reuse tmp = Dp_y(tr) */
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) tmp[idx3(x,y,z,L)] = Dp_y(tr,x,y,z,L);
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        f[1*N+i] += -2.0*Dm_y(M1,x,y,z,L) + Dm_y(tmp,x,y,z,L) + H[i];
        f[5*N+i] += -Dp_y(M2,x,y,z,L) - Dp_z(M1,x,y,z,L) + Dp_z(tmp,x,y,z,L);
    }
    /* Reuse tmp = Dp_z(tr) */
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) tmp[idx3(x,y,z,L)] = Dp_z(tr,x,y,z,L);
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        f[2*N+i] += -2.0*Dm_z(M2,x,y,z,L) + Dm_z(tmp,x,y,z,L) + H[i];
    }
    if (c2 != 1.0) {
        for (size_t k = 0; k < (size_t)6*N; ++k) f[k] *= c2;
    }
}

static double max_div_abs(int L, const double *a) {
    const int N = L * L * L;
    const double *a0=a, *a1=a+N, *a2=a+2*N, *a3=a+3*N, *a4=a+4*N, *a5=a+5*N;
    double mx = 0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        double m0 = fabs(Dp_x(a0,x,y,z,L) + Dm_y(a3,x,y,z,L) + Dm_z(a4,x,y,z,L));
        double m1 = fabs(Dm_x(a3,x,y,z,L) + Dp_y(a1,x,y,z,L) + Dm_z(a5,x,y,z,L));
        double m2 = fabs(Dm_x(a4,x,y,z,L) + Dm_y(a5,x,y,z,L) + Dp_z(a2,x,y,z,L));
        if (m0 > mx) mx = m0;
        if (m1 > mx) mx = m1;
        if (m2 > mx) mx = m2;
    }
    return mx;
}

static double adm_flat_energy(int L, double c2, double gamma_dw, const double *h, const double *pi, const double *f) {
    const int N = L * L * L;
    double T = 0.0, V = 0.0;
    for (int i = 0; i < N; ++i) {
        double p0=pi[i], p1=pi[N+i], p2=pi[2*N+i], p3=pi[3*N+i], p4=pi[4*N+i], p5=pi[5*N+i];
        double trp = p0 + p1 + p2;
        T += 0.5 * (p0*p0 + p1*p1 + p2*p2 + gamma_dw*trp*trp + 2.0*(p3*p3 + p4*p4 + p5*p5));
        V += -0.5 * (h[i]*f[i] + h[N+i]*f[N+i] + h[2*N+i]*f[2*N+i]
                     + 2.0*(h[3*N+i]*f[3*N+i] + h[4*N+i]*f[4*N+i] + h[5*N+i]*f[5*N+i]));
    }
    (void)c2;
    return T + V;
}

/* Compute site-averaged positive Isaacson energy density rho(x) = 0.5*(|pi|^2 + c2*|Dp h|^2) */
static void compute_isaacson_site_rho(int L, double c2, const double *h, const double *pi, double *rho_out) {
    const int N = L * L * L;
    double *raw = (double *)calloc((size_t)6 * N, sizeof(double));
    for (int c = 0; c < 6; ++c) {
        const double *hc = h + (size_t)c*N;
        const double *pc = pi + (size_t)c*N;
        double *rc = raw + (size_t)c*N;
        for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
            int i = idx3(x,y,z,L);
            double dx = Dp_x(hc,x,y,z,L), dy = Dp_y(hc,x,y,z,L), dz = Dp_z(hc,x,y,z,L);
            rc[i] = 0.5 * (pc[i]*pc[i] + c2 * (dx*dx + dy*dy + dz*dz));
        }
    }
    for (int x=0;x<L;++x) {
        int xm = (x==0)?L-1:x-1;
        for (int y=0;y<L;++y) {
            int ym = (y==0)?L-1:y-1;
            for (int z=0;z<L;++z) {
                int zm = (z==0)?L-1:z-1;
                int i = idx3(x,y,z,L);
                double rxy = 0.25*(raw[3*N+i] + raw[3*N+idx3(xm,y,z,L)] + raw[3*N+idx3(x,ym,z,L)] + raw[3*N+idx3(xm,ym,z,L)]);
                double rxz = 0.25*(raw[4*N+i] + raw[4*N+idx3(xm,y,z,L)] + raw[4*N+idx3(x,y,zm,L)] + raw[4*N+idx3(xm,y,zm,L)]);
                double ryz = 0.25*(raw[5*N+i] + raw[5*N+idx3(x,ym,z,L)] + raw[5*N+idx3(x,y,zm,L)] + raw[5*N+idx3(x,ym,zm,L)]);
                rho_out[i] = raw[0*N+i] + raw[1*N+i] + raw[2*N+i] + 2.0*(rxy + rxz + ryz);
            }
        }
    }
    free(raw);
}

/* Exported single-evaluation flat ADM force (-2 c2 G3[h]) for exact Python/BZ cross-checks */
void eval_adm_flat_force_cb14(int L, double c2, const double *h, double *f_out, double *max_H_out) {
    const int N = L * L * L;
    double *buf = (double *)malloc(sizeof(double) * 8 * (size_t)N);
    compute_adm_flat_force(L, c2, h, f_out, buf, max_H_out);
    free(buf);
}

/* Matched staggered-Symanzik flat scalar light-speed kernel (same O(k^4) spatial stencil as ADM)
 * out4: [v_centroid, c_light_input, dE_rel, v_ph1] */
void run_sym_light_speed_cb14(
    int L, double c_light, double m_x, double m_y, double m_z,
    double dt, int n_steps, double *out4
) {
    const int N = L * L * L;
    const double c2 = c_light * c_light;
    double *u = (double *)malloc(sizeof(double) * (size_t)N);
    double *v = (double *)malloc(sizeof(double) * (size_t)N);
    double *f = (double *)malloc(sizeof(double) * (size_t)N);
    double *tmp = (double *)malloc(sizeof(double) * (size_t)N);

    double k1x = 2.0 * M_PI * m_x / (double)L;
    double k1y = 2.0 * M_PI * m_y / (double)L;
    double k1z = 2.0 * M_PI * m_z / (double)L;
    double k1_norm = sqrt(k1x*k1x + k1y*k1y + k1z*k1z);

    double w_harm[3] = {0.0, 0.0, 0.0};
    for (int n = 1; n <= 2; ++n) {
        double sx = sin(0.5*(double)n*k1x), sy = sin(0.5*(double)n*k1y), sz = sin(0.5*(double)n*k1z);
        double khx = sx*(2.0 + (1.0/3.0)*sx*sx);
        double khy = sy*(2.0 + (1.0/3.0)*sy*sy);
        double khz = sz*(2.0 + (1.0/3.0)*sz*sz);
        w_harm[n] = c_light * sqrt(khx*khx + khy*khy + khz*khz);
    }

    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double th = k1x*(double)x + k1y*(double)y + k1z*(double)z - M_PI;
        double u0 = 0.0, v0 = 0.0;
        for (int n = 1; n <= 2; ++n) {
            double amp = (n == 1) ? 1.0 : 0.5;
            u0 += -(amp / w_harm[n]) * sin((double)n * th);
            v0 += amp * cos((double)n * th);
        }
        u[i] = u0; v[i] = v0;
    }

    sym_lap_flat(L, u, tmp, f);
    for (int i=0;i<N;++i) f[i] *= c2;
    double E0=0.0, c0=0.0, s0=0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double dx = Dp_x(u,x,y,z,L), dy = Dp_y(u,x,y,z,L), dz = Dp_z(u,x,y,z,L);
        double e_loc = 0.5 * (v[i]*v[i] + c2*(dx*dx + dy*dy + dz*dz));
        E0 += e_loc;
        double th = k1x*(double)x + k1y*(double)y + k1z*(double)z;
        c0 += e_loc*cos(th); s0 += e_loc*sin(th);
    }
    double th0 = atan2(s0, c0);

    for (int st=0; st<n_steps; ++st) {
        for (int i=0;i<N;++i) { v[i] += 0.5*dt*f[i]; u[i] += dt*v[i]; }
        sym_lap_flat(L, u, tmp, f);
        for (int i=0;i<N;++i) { f[i] *= c2; v[i] += 0.5*dt*f[i]; }
    }

    double E1=0.0, c1=0.0, s1=0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double dx = Dp_x(u,x,y,z,L), dy = Dp_y(u,x,y,z,L), dz = Dp_z(u,x,y,z,L);
        double e_loc = 0.5 * (v[i]*v[i] + c2*(dx*dx + dy*dy + dz*dz));
        E1 += e_loc;
        double th = k1x*(double)x + k1y*(double)y + k1z*(double)z;
        c1 += e_loc*cos(th); s1 += e_loc*sin(th);
    }
    double dth = atan2(s1, c1) - th0;
    while (dth > M_PI) dth -= 2.0*M_PI;
    while (dth < -M_PI) dth += 2.0*M_PI;
    double T = (double)n_steps * dt;
    out4[0] = (k1_norm > 1e-12) ? ((dth / k1_norm) / T) : 0.0;
    out4[1] = c_light;
    out4[2] = fabs(E1 - E0) / fmax(fabs(E0), 1e-30);
    out4[3] = (k1_norm > 1e-12) ? (w_harm[1] / k1_norm) : 0.0;

    free(u); free(v); free(f); free(tmp);
}

/* Stage 1 flat 3D staggered Symanzik ADM Verlet propagation!
 * Evolves h[6*N], pi[6*N] in-place for n_steps, measures v_centroid & 4-harmonic v_peak along k1 = 2pi*m/L!
 * Tracks running max |H| and max |M| across steps!
 * diag10: [v_centroid, v_peak, H0, max_H_run, M0, max_M_run, max_dE_rel, E0, E1, max_h_abs] */
void run_adm_spin2_flat_verlet_cb14(
    int L, double c_gw, double gamma_dw, double m_x, double m_y, double m_z,
    double *h, double *pi, double dt, int n_steps, double *diag10
) {
    const int N = L * L * L;
    const double c2 = c_gw * c_gw;
    double *f = (double *)malloc(sizeof(double) * 6 * (size_t)N);
    double *buf = (double *)malloc(sizeof(double) * 8 * (size_t)N);
    double *rho = (double *)malloc(sizeof(double) * (size_t)N);

    double k1x = 2.0 * M_PI * m_x / (double)L;
    double k1y = 2.0 * M_PI * m_y / (double)L;
    double k1z = 2.0 * M_PI * m_z / (double)L;
    double k1_norm = sqrt(k1x*k1x + k1y*k1y + k1z*k1z);

    double H0 = 0.0, Ht = 0.0;
    compute_adm_flat_force(L, c2, h, f, buf, &H0);
    double M0 = max_div_abs(L, pi);
    double max_H_run = H0, max_M_run = M0;
    double E0 = adm_flat_energy(L, c2, gamma_dw, h, pi, f);

    /* Initial centroid & aliasing-free 4-harmonic Fourier-series peak along phase theta = k1 . r */
    compute_isaacson_site_rho(L, c2, h, pi, rho);
    double cs0_1=0.0, sn0_1=0.0, cs0_2=0.0, sn0_2=0.0, cs0_3=0.0, sn0_3=0.0, cs0_4=0.0, sn0_4=0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double th = k1x*(double)x + k1y*(double)y + k1z*(double)z;
        double r = rho[i];
        cs0_1 += r*cos(th);      sn0_1 += r*sin(th);
        cs0_2 += r*cos(2.0*th);  sn0_2 += r*sin(2.0*th);
        cs0_3 += r*cos(3.0*th);  sn0_3 += r*sin(3.0*th);
        cs0_4 += r*cos(4.0*th);  sn0_4 += r*sin(4.0*th);
    }
    double th_cm0 = atan2(sn0_1, cs0_1);
    double pk_val0[512];
    int bpk0 = 0;
    for (int b=0;b<512;++b) {
        double th = (double)b * (2.0*M_PI / 512.0);
        double val = (cs0_1*cos(th) + sn0_1*sin(th))
                   + (cs0_2*cos(2.0*th) + sn0_2*sin(2.0*th))
                   + (cs0_3*cos(3.0*th) + sn0_3*sin(3.0*th))
                   + (cs0_4*cos(4.0*th) + sn0_4*sin(4.0*th));
        pk_val0[b] = val;
        if (b > 0 && val > pk_val0[bpk0]) bpk0 = b;
    }
    double yL0 = pk_val0[(bpk0+511)&511], yC0 = pk_val0[bpk0], yR0 = pk_val0[(bpk0+1)&511];
    double dlt0 = (fabs(yL0 - 2.0*yC0 + yR0) > 1e-30) ? 0.5*(yL0 - yR0)/(yL0 - 2.0*yC0 + yR0) : 0.0;
    double th_pk0 = ((double)bpk0 + dlt0) * (2.0*M_PI / 512.0);

    double max_dE = 0.0;
    for (int st = 0; st < n_steps; ++st) {
        for (size_t k = 0; k < (size_t)6*N; ++k) pi[k] += 0.5 * dt * f[k];
        for (int i = 0; i < N; ++i) {
            double trp = pi[i] + pi[N+i] + pi[2*N+i];
            h[0*N+i] += dt * (pi[0*N+i] + gamma_dw * trp);
            h[1*N+i] += dt * (pi[1*N+i] + gamma_dw * trp);
            h[2*N+i] += dt * (pi[2*N+i] + gamma_dw * trp);
            h[3*N+i] += dt * pi[3*N+i];
            h[4*N+i] += dt * pi[4*N+i];
            h[5*N+i] += dt * pi[5*N+i];
        }
        compute_adm_flat_force(L, c2, h, f, buf, &Ht);
        if (Ht > max_H_run) max_H_run = Ht;
        for (size_t k = 0; k < (size_t)6*N; ++k) pi[k] += 0.5 * dt * f[k];
        if ((st + 1) % 10 == 0 || st + 1 == n_steps) {
            double Et = adm_flat_energy(L, c2, gamma_dw, h, pi, f);
            double r = fabs(Et - E0) / fmax(fabs(E0), 1e-30);
            if (r > max_dE) max_dE = r;
            double Mt = max_div_abs(L, pi);
            if (Mt > max_M_run) max_M_run = Mt;
        }
    }
    double E1 = adm_flat_energy(L, c2, gamma_dw, h, pi, f);
    double max_h = 0.0;
    for (size_t k = 0; k < (size_t)6*N; ++k) if (fabs(h[k]) > max_h) max_h = fabs(h[k]);

    compute_isaacson_site_rho(L, c2, h, pi, rho);
    double cs1_1=0.0, sn1_1=0.0, cs1_2=0.0, sn1_2=0.0, cs1_3=0.0, sn1_3=0.0, cs1_4=0.0, sn1_4=0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double th = k1x*(double)x + k1y*(double)y + k1z*(double)z;
        double r = rho[i];
        cs1_1 += r*cos(th);      sn1_1 += r*sin(th);
        cs1_2 += r*cos(2.0*th);  sn1_2 += r*sin(2.0*th);
        cs1_3 += r*cos(3.0*th);  sn1_3 += r*sin(3.0*th);
        cs1_4 += r*cos(4.0*th);  sn1_4 += r*sin(4.0*th);
    }
    double th_cm1 = atan2(sn1_1, cs1_1);
    double pk_val1[512];
    int bpk1 = 0;
    for (int b=0;b<512;++b) {
        double th = (double)b * (2.0*M_PI / 512.0);
        double val = (cs1_1*cos(th) + sn1_1*sin(th))
                   + (cs1_2*cos(2.0*th) + sn1_2*sin(2.0*th))
                   + (cs1_3*cos(3.0*th) + sn1_3*sin(3.0*th))
                   + (cs1_4*cos(4.0*th) + sn1_4*sin(4.0*th));
        pk_val1[b] = val;
        if (b > 0 && val > pk_val1[bpk1]) bpk1 = b;
    }
    double yL1 = pk_val1[(bpk1+511)&511], yC1 = pk_val1[bpk1], yR1 = pk_val1[(bpk1+1)&511];
    double dlt1 = (fabs(yL1 - 2.0*yC1 + yR1) > 1e-30) ? 0.5*(yL1 - yR1)/(yL1 - 2.0*yC1 + yR1) : 0.0;
    double th_pk1 = ((double)bpk1 + dlt1) * (2.0*M_PI / 512.0);

    double dth_cm = th_cm1 - th_cm0;
    while (dth_cm > M_PI) dth_cm -= 2.0*M_PI;
    while (dth_cm < -M_PI) dth_cm += 2.0*M_PI;
    double dth_pk = th_pk1 - th_pk0;
    while (dth_pk > M_PI) dth_pk -= 2.0*M_PI;
    while (dth_pk < -M_PI) dth_pk += 2.0*M_PI;
    double T = (double)n_steps * dt;

    diag10[0] = (k1_norm > 1e-12) ? ((dth_cm / k1_norm) / T) : 0.0;
    diag10[1] = (k1_norm > 1e-12) ? ((dth_pk / k1_norm) / T) : 0.0;
    diag10[2] = H0; diag10[3] = max_H_run; diag10[4] = M0; diag10[5] = max_M_run;
    diag10[6] = max_dE; diag10[7] = E0; diag10[8] = E1; diag10[9] = max_h;

    free(f); free(buf); free(rho);
}

/* ============================================================================
 * 4. STAGE 2 CURVED LIVING-BOWL 6-COMPONENT ADM GW BEAM LENSING & LIGHT BEAM
 * ============================================================================ */
static void build_s6_and_links(int L, const double *s_site, double *s6, double *sL) {
    const int N = L * L * L;
    for (int x=0;x<L;++x) {
        int xp = (x+1==L)?0:x+1;
        for (int y=0;y<L;++y) {
            int yp = (y+1==L)?0:y+1;
            for (int z=0;z<L;++z) {
                int zp = (z+1==L)?0:z+1;
                int i = idx3(x,y,z,L);
                double s000 = s_site[i];
                double s100 = s_site[idx3(xp,y,z,L)];
                double s010 = s_site[idx3(x,yp,z,L)];
                double s001 = s_site[idx3(x,y,zp,L)];
                double s110 = s_site[idx3(xp,yp,z,L)];
                double s101 = s_site[idx3(xp,y,zp,L)];
                double s011 = s_site[idx3(x,yp,zp,L)];
                s6[0*N+i] = s000; s6[1*N+i] = s000; s6[2*N+i] = s000;
                s6[3*N+i] = 0.25*(s000 + s100 + s010 + s110);
                s6[4*N+i] = 0.25*(s000 + s100 + s001 + s101);
                s6[5*N+i] = 0.25*(s000 + s010 + s001 + s011);
                sL[0*N+i] = 0.5*(s000 + s100);
                sL[1*N+i] = 0.5*(s000 + s010);
                sL[2*N+i] = 0.5*(s000 + s001);
            }
        }
    }
}

static double compute_adm_curved_force(
    int L, int use_lichn, const double *s6, const double *sL,
    const double *h, double *f, double *buf /* size 10*N */
) {
    const int N = L * L * L;
    double *tmp = buf;
    double V_tot = 0.0;
    const double wc[6] = {1.0, 1.0, 1.0, 2.0, 2.0, 2.0};
    for (int c = 0; c < 6; ++c) {
        sym_lap_curved(L, h + (size_t)c*N, s6 + (size_t)c*N, tmp, f + (size_t)c*N, &V_tot, wc[c]);
    }
    if (use_lichn) return V_tot;

    /* Exact divergence-form curved 3D Einstein-Hilbert correction terms */
    const double *h0=h, *h1=h+N, *h2=h+2*N, *h3=h+3*N, *h4=h+4*N, *h5=h+5*N;
    double *sM0=buf+N, *sM1=buf+2*N, *sM2=buf+3*N;
    double *sd0=buf+4*N, *sd1=buf+5*N, *sd2=buf+6*N;
    double *tr=buf+7*N, *Hs=buf+8*N;

    for (int i = 0; i < N; ++i) tr[i] = h0[i] + h1[i] + h2[i];
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double m0 = Dp_x(h0,x,y,z,L) + Dm_y(h3,x,y,z,L) + Dm_z(h4,x,y,z,L);
        double m1 = Dm_x(h3,x,y,z,L) + Dp_y(h1,x,y,z,L) + Dm_z(h5,x,y,z,L);
        double m2 = Dm_x(h4,x,y,z,L) + Dm_y(h5,x,y,z,L) + Dp_z(h2,x,y,z,L);
        double d0 = Dp_x(tr,x,y,z,L), d1 = Dp_y(tr,x,y,z,L), d2 = Dp_z(tr,x,y,z,L);
        double l0 = sL[0*N+i], l1 = sL[1*N+i], l2 = sL[2*N+i];
        V_tot += -l0*m0*m0 - l1*m1*m1 - l2*m2*m2
                 + l0*m0*d0 + l1*m1*d1 + l2*m2*d2
                 - 0.5*(l0*d0*d0 + l1*d1*d1 + l2*d2*d2);
        sM0[i] = l0*m0; sM1[i] = l1*m1; sM2[i] = l2*m2;
        sd0[i] = l0*d0; sd1[i] = l1*d1; sd2[i] = l2*d2;
    }
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        Hs[i] = (Dm_x(sM0,x,y,z,L) + Dm_y(sM1,x,y,z,L) + Dm_z(sM2,x,y,z,L))
              - (Dm_x(sd0,x,y,z,L) + Dm_y(sd1,x,y,z,L) + Dm_z(sd2,x,y,z,L));
    }
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        f[0*N+i] += -2.0*Dm_x(sM0,x,y,z,L) + Dm_x(sd0,x,y,z,L) + Hs[i];
        f[1*N+i] += -2.0*Dm_y(sM1,x,y,z,L) + Dm_y(sd1,x,y,z,L) + Hs[i];
        f[2*N+i] += -2.0*Dm_z(sM2,x,y,z,L) + Dm_z(sd2,x,y,z,L) + Hs[i];
        f[3*N+i] += -Dp_y(sM0,x,y,z,L) - Dp_x(sM1,x,y,z,L) + 0.5*(Dp_y(sd0,x,y,z,L) + Dp_x(sd1,x,y,z,L));
        f[4*N+i] += -Dp_z(sM0,x,y,z,L) - Dp_x(sM2,x,y,z,L) + 0.5*(Dp_z(sd0,x,y,z,L) + Dp_x(sd2,x,y,z,L));
        f[5*N+i] += -Dp_z(sM1,x,y,z,L) - Dp_y(sM2,x,y,z,L) + 0.5*(Dp_z(sd1,x,y,z,L) + Dp_y(sd2,x,y,z,L));
    }
    return V_tot;
}

/* Fly an already TT-projected 6-component GW beam (h_init, pi_init) through curved s_site[N].
 * Optional h_out, pi_out (NULL-safe) return the final evolved fields for exact TT-fraction checks.
 * diag6: [D_y_inward, dy_inward, dE_rel, E0, E1, max_h] */
void run_adm_spin2_curved_beam_cb14(
    int L, const double *s_site, int living_inertia, int use_lichn,
    const double *h_init, const double *pi_init, double dt, int n_steps,
    double *diag6, double *h_out, double *pi_out
) {
    const int N = L * L * L;
    double *h = (double *)malloc(sizeof(double) * 6 * (size_t)N);
    double *pi = (double *)malloc(sizeof(double) * 6 * (size_t)N);
    double *f = (double *)malloc(sizeof(double) * 6 * (size_t)N);
    double *s6 = (double *)malloc(sizeof(double) * 6 * (size_t)N);
    double *sL = (double *)malloc(sizeof(double) * 3 * (size_t)N);
    double *buf = (double *)malloc(sizeof(double) * 10 * (size_t)N);
    double *rho = (double *)malloc(sizeof(double) * (size_t)N);
    memcpy(h, h_init, sizeof(double) * 6 * (size_t)N);
    memcpy(pi, pi_init, sizeof(double) * 6 * (size_t)N);
    build_s6_and_links(L, s_site, s6, sL);

    double V0 = compute_adm_curved_force(L, use_lichn, s6, sL, h, f, buf);
    double T0 = 0.0;
    for (int i = 0; i < N; ++i) {
        double p0=pi[i], p1=pi[N+i], p2=pi[2*N+i], p3=pi[3*N+i], p4=pi[4*N+i], p5=pi[5*N+i];
        double z0 = living_inertia ? s6[i] : 1.0;
        double z3 = living_inertia ? s6[3*N+i] : 1.0;
        double z4 = living_inertia ? s6[4*N+i] : 1.0;
        double z5 = living_inertia ? s6[5*N+i] : 1.0;
        double trp = p0 + p1 + p2;
        double tr_term = use_lichn ? 0.0 : (-0.5 * trp * trp);
        T0 += 0.5 * (z0*(p0*p0 + p1*p1 + p2*p2 + tr_term) + 2.0*(z3*p3*p3 + z4*p4*p4 + z5*p5*p5));
    }
    double E0 = T0 + V0;

    /* Initial energy-weighted y centroid */
    compute_isaacson_site_rho(L, 1.0, h, pi, rho);
    double cy0=0.0, sy0=0.0;
    const double twopi_L = 2.0 * M_PI / (double)L;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        double r = rho[idx3(x,y,z,L)];
        cy0 += r * cos(twopi_L*(double)y); sy0 += r * sin(twopi_L*(double)y);
    }
    double y0 = atan2(sy0, cy0) / twopi_L;

    for (int st = 0; st < n_steps; ++st) {
        for (size_t k = 0; k < (size_t)6*N; ++k) pi[k] += 0.5 * dt * f[k];
        for (int i = 0; i < N; ++i) {
            double z0 = living_inertia ? s6[i] : 1.0;
            double z3 = living_inertia ? s6[3*N+i] : 1.0;
            double z4 = living_inertia ? s6[4*N+i] : 1.0;
            double z5 = living_inertia ? s6[5*N+i] : 1.0;
            double trp = use_lichn ? 0.0 : (pi[i] + pi[N+i] + pi[2*N+i]);
            h[0*N+i] += dt * z0 * (pi[0*N+i] - 0.5 * trp);
            h[1*N+i] += dt * z0 * (pi[1*N+i] - 0.5 * trp);
            h[2*N+i] += dt * z0 * (pi[2*N+i] - 0.5 * trp);
            h[3*N+i] += dt * z3 * pi[3*N+i];
            h[4*N+i] += dt * z4 * pi[4*N+i];
            h[5*N+i] += dt * z5 * pi[5*N+i];
        }
        V0 = compute_adm_curved_force(L, use_lichn, s6, sL, h, f, buf);
        for (size_t k = 0; k < (size_t)6*N; ++k) pi[k] += 0.5 * dt * f[k];
    }

    double T1 = 0.0, max_h = 0.0;
    for (int i = 0; i < N; ++i) {
        double p0=pi[i], p1=pi[N+i], p2=pi[2*N+i], p3=pi[3*N+i], p4=pi[4*N+i], p5=pi[5*N+i];
        double z0 = living_inertia ? s6[i] : 1.0;
        double z3 = living_inertia ? s6[3*N+i] : 1.0;
        double z4 = living_inertia ? s6[4*N+i] : 1.0;
        double z5 = living_inertia ? s6[5*N+i] : 1.0;
        double trp = p0 + p1 + p2;
        double tr_term = use_lichn ? 0.0 : (-0.5 * trp * trp);
        T1 += 0.5 * (z0*(p0*p0 + p1*p1 + p2*p2 + tr_term) + 2.0*(z3*p3*p3 + z4*p4*p4 + z5*p5*p5));
        for (int c = 0; c < 6; ++c) {
            double ah = fabs(h[c*N+i]);
            if (ah > max_h) max_h = ah;
        }
    }
    double E1 = T1 + V0;

    /* Canonical inward transverse deflection D_y = +sum w_c * pi_c * D_y^cent(h_c) / E0 */
    double Py = 0.0;
    const double wc[6] = {1.0, 1.0, 1.0, 2.0, 2.0, 2.0};
    for (int c = 0; c < 6; ++c) {
        const double *hc = h + (size_t)c*N, *pc = pi + (size_t)c*N;
        for (int x=0;x<L;++x) for (int y=0;y<L;++y) {
            int yp = (y+1==L)?0:y+1, ym = (y==0)?L-1:y-1;
            for (int z=0;z<L;++z) {
                int i = idx3(x,y,z,L);
                double dhy = 0.5 * (hc[idx3(x,yp,z,L)] - hc[idx3(x,ym,z,L)]);
                Py += wc[c] * pc[i] * dhy;
            }
        }
    }
    compute_isaacson_site_rho(L, 1.0, h, pi, rho);
    double cy1=0.0, sy1=0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        double r = rho[idx3(x,y,z,L)];
        cy1 += r * cos(twopi_L*(double)y); sy1 += r * sin(twopi_L*(double)y);
    }
    double y1 = atan2(sy1, cy1) / twopi_L;
    double dy = y1 - y0;
    if (dy > 0.5*L) dy -= L;
    if (dy < -0.5*L) dy += L;

    diag6[0] = Py / fmax(fabs(E0), 1e-30);
    diag6[1] = -dy; /* positive = inward toward bowl at y = L/2 */
    diag6[2] = fabs(E1 - E0) / fmax(fabs(E0), 1e-30);
    diag6[3] = E0; diag6[4] = E1; diag6[5] = max_h;
    if (h_out) memcpy(h_out, h, sizeof(double) * 6 * (size_t)N);
    if (pi_out) memcpy(pi_out, pi, sizeof(double) * 6 * (size_t)N);

    free(h); free(pi); free(f); free(s6); free(sL); free(buf); free(rho);
}

/* Matching scalar/light wave beam using the exact same staggered Symanzik curved Laplacian! */
void run_light_curved_beam_cb14(
    int L, const double *s_site, int living_inertia,
    const double *u_init, const double *v_init, double dt, int n_steps, double *diag4
) {
    const int N = L * L * L;
    double *u = (double *)malloc(sizeof(double) * (size_t)N);
    double *v = (double *)malloc(sizeof(double) * (size_t)N);
    double *f = (double *)malloc(sizeof(double) * (size_t)N);
    double *tmp = (double *)malloc(sizeof(double) * (size_t)N);
    memcpy(u, u_init, sizeof(double) * (size_t)N);
    memcpy(v, v_init, sizeof(double) * (size_t)N);

    double V0 = 0.0, T0 = 0.0;
    sym_lap_curved(L, u, s_site, tmp, f, &V0, 1.0);
    for (int i = 0; i < N; ++i) T0 += 0.5 * (living_inertia ? s_site[i] : 1.0) * v[i] * v[i];
    double E0 = T0 + V0;

    for (int st = 0; st < n_steps; ++st) {
        for (int i = 0; i < N; ++i) {
            v[i] += 0.5 * dt * f[i];
            u[i] += dt * (living_inertia ? s_site[i] : 1.0) * v[i];
        }
        V0 = 0.0;
        sym_lap_curved(L, u, s_site, tmp, f, &V0, 1.0);
        for (int i = 0; i < N; ++i) v[i] += 0.5 * dt * f[i];
    }
    double T1 = 0.0, Py = 0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) {
        int yp = (y+1==L)?0:y+1, ym = (y==0)?L-1:y-1;
        for (int z=0;z<L;++z) {
            int i = idx3(x,y,z,L);
            T1 += 0.5 * (living_inertia ? s_site[i] : 1.0) * v[i] * v[i];
            Py += v[i] * 0.5 * (u[idx3(x,yp,z,L)] - u[idx3(x,ym,z,L)]);
        }
    }
    double E1 = T1 + V0;
    diag4[0] = Py / fmax(fabs(E0), 1e-30);
    diag4[1] = fabs(E1 - E0) / fmax(fabs(E0), 1e-30);
    diag4[2] = E0; diag4[3] = E1;
    free(u); free(v); free(f); free(tmp);
}

/* ============================================================================
 * 5. SINGLE-FIELD S^3 UNPINNED B = -1 SKYRMION RELAXATION & FREE SURFING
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
    int L, double e4, double m2, const double *s_site,
    const double *q, double *g, double *E2_out, double *E4_out, double *E0_out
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
                double ss = s_site[i], s2 = ss*ss;
                E0 += s2 * m2 * (1.0 - qi[0]);
                gi[0] -= s2 * m2;
                for (int d=0;d<3;++d) {
                    int j = n3[d];
                    const double *qj = &q[4*j];
                    double *gj = &g[4*j];
                    double se = 0.5 * (ss + s_site[j]);
                    E2 += se * qdist2_half(qi, qj);
                    for (int c=0;c<4;++c) {
                        double df = se * (qi[c] - qj[c]);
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

static inline void s3_geodesic_can(double *q, double *p, double invM, double dt) {
    double pn = sqrt(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]+p[3]*p[3]);
    double th = invM * pn * dt;
    if (th < 1e-12) {
        double qn=0.0;
        for (int c=0;c<4;++c){ q[c] += invM*dt*p[c]; qn += q[c]*q[c]; }
        double inv = 1.0/sqrt(qn);
        for (int c=0;c<4;++c) q[c] *= inv;
        double d = q[0]*p[0]+q[1]*p[1]+q[2]*p[2]+q[3]*p[3];
        for (int c=0;c<4;++c) p[c] -= d*q[c];
        return;
    }
    double cs=cos(th), sn=sin(th), inv_p=1.0/pn;
    double qn_v[4], pn_v[4];
    for (int c=0;c<4;++c) {
        double ph = p[c]*inv_p;
        qn_v[c] = cs*q[c] + sn*ph;
        pn_v[c] = (-sn*q[c] + cs*ph)*pn;
    }
    double qnorm = sqrt(qn_v[0]*qn_v[0]+qn_v[1]*qn_v[1]+qn_v[2]*qn_v[2]+qn_v[3]*qn_v[3]);
    for (int c=0;c<4;++c) q[c] = qn_v[c]/qnorm;
    double d = q[0]*pn_v[0]+q[1]*pn_v[1]+q[2]*pn_v[2]+q[3]*pn_v[3];
    for (int c=0;c<4;++c) p[c] = pn_v[c] - d*q[c];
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

int compute_skyrmion_baryon_cb14(int L, const double *q) {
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

/* Relax flat B = -1 Skyrmion via arrested Nesterov/gradient flow, computing FULL E2+E4+E0 energy density */
void relax_skyrmion_cb14(
    int L, double e4, double m2, double R0, int n_steps, double step_dt,
    double *q_out, double *e_dens_out, double *diag6 /* [E_tot, max_grad, B, E2, E4, sum_e_raw] */
) {
    const int N = L*L*L;
    double *s1 = (double *)malloc(sizeof(double)*(size_t)N);
    double *g = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *v = (double *)calloc(4*(size_t)N, sizeof(double));
    for (int i=0;i<N;++i) s1[i] = 1.0;

    /* Hedgehog ansatz centered at (L/2, L/2, L/2) (wrapped periodic) */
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
                q_out[4*i+0] = cos(f);
                if (r > 1e-12) {
                    q_out[4*i+1] = sf * dx / r;
                    q_out[4*i+2] = sf * dy / r;
                    q_out[4*i+3] = sf * dz / r;
                } else {
                    q_out[4*i+1] = 0.0; q_out[4*i+2] = 0.0; q_out[4*i+3] = 0.0;
                }
            }
        }
    }

    double E2=0.0, E4=0.0, E0=0.0, max_g=1.0;
    for (int st=0; st<n_steps; ++st) {
        eval_grad_E_sky(L, e4, m2, s1, q_out, g, &E2, &E4, &E0);
        double gv = 0.0;
        max_g = 0.0;
        for (int i=0;i<N;++i) {
            double gn = sqrt(g[4*i]*g[4*i]+g[4*i+1]*g[4*i+1]+g[4*i+2]*g[4*i+2]+g[4*i+3]*g[4*i+3]);
            if (gn > max_g) max_g = gn;
            for (int c=0;c<4;++c) gv += g[4*i+c] * v[4*i+c];
        }
        if (max_g < 1e-7) break;
        if (gv > 0.0) memset(v, 0, sizeof(double)*4*(size_t)N); /* arrest upward momentum */
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) v[4*i+c] = 0.92 * v[4*i+c] - step_dt * g[4*i+c];
            double qn = 0.0;
            for (int c=0;c<4;++c) { q_out[4*i+c] += v[4*i+c]; qn += q_out[4*i+c]*q_out[4*i+c]; }
            double inv = 1.0 / sqrt(qn);
            for (int c=0;c<4;++c) q_out[4*i+c] *= inv;
        }
    }
    eval_grad_E_sky(L, e4, m2, s1, q_out, g, &E2, &E4, &E0);
    max_g = 0.0;
    for (int i=0;i<N;++i) {
        double gn = sqrt(g[4*i]*g[4*i]+g[4*i+1]*g[4*i+1]+g[4*i+2]*g[4*i+2]+g[4*i+3]*g[4*i+3]);
        if (gn > max_g) max_g = gn;
    }
    /* Compute FULL site-localized Skyrmion energy density E0 + E2 + E4 (normalized to sum = 1.0) */
    double etot = 0.0;
    const double wp = 0.25 * e4;
    static const int pmu[3] = {0, 0, 1}, pnu[3] = {1, 2, 2};
    for (int x=0;x<L;++x) {
        int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
        for (int y=0;y<L;++y) {
            int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
            for (int z=0;z<L;++z) {
                int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                int i = idx3(x,y,z,L);
                const double *qi = &q_out[4*i];
                double el = m2 * (1.0 - qi[0]);
                int n6[6] = {idx3(xm,y,z,L), idx3(xp,y,z,L), idx3(x,ym,z,L),
                             idx3(x,yp,z,L), idx3(x,y,zm,L), idx3(x,y,zp,L)};
                for (int d=0;d<6;++d) el += 0.5 * qdist2_half(qi, &q_out[4*n6[d]]);
                if (e4 > 0.0) {
                    for (int pl=0;pl<3;++pl)
                        for (int sm=0;sm<2;++sm)
                            for (int sn=0;sn<2;++sn) {
                                const double *q1 = &q_out[4*n6[2*pmu[pl]+sm]];
                                const double *q2 = &q_out[4*n6[2*pnu[pl]+sn]];
                                double d1[4], d2[4];
                                for (int c=0;c<4;++c) { d1[c]=q1[c]-qi[c]; d2[c]=q2[c]-qi[c]; }
                                double n1 = d1[0]*d1[0]+d1[1]*d1[1]+d1[2]*d1[2]+d1[3]*d1[3];
                                double n2 = d2[0]*d2[0]+d2[1]*d2[1]+d2[2]*d2[2]+d2[3]*d2[3];
                                double d12 = d1[0]*d2[0]+d1[1]*d2[1]+d1[2]*d2[2]+d1[3]*d2[3];
                                el += wp * (n1 * n2 - d12 * d12);
                            }
                }
                e_dens_out[i] = el;
                etot += el;
            }
        }
    }
    if (etot > 1e-30) for (int i=0;i<N;++i) e_dens_out[i] /= etot;
    int B = compute_skyrmion_baryon_cb14(L, q_out);
    diag6[0] = E2 + E4 + E0; diag6[1] = max_g; diag6[2] = (double)B;
    diag6[3] = E2; diag6[4] = E4; diag6[5] = etot;
    free(s1); free(g); free(v);
}

/* Free unpinned B = -1 Skyrmion surfing on s_site[N]!
 * diag8: [y0, ye, dy, Ps_fd, dH_rel, max_ne, B0, Be] */
void run_free_skyrmion_cb14(
    int L, double e4, double m2, const double *s_site, int living_inertia,
    const double *q_init, double dt, int n_steps, double *diag8
) {
    const int N = L*L*L;
    double *q = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *p = (double *)calloc(4*(size_t)N, sizeof(double));
    double *g = (double *)malloc(sizeof(double)*4*(size_t)N);
    memcpy(q, q_init, sizeof(double)*4*(size_t)N);

    int B0 = compute_skyrmion_baryon_cb14(L, q);
    double E2, E4, E0;
    eval_grad_E_sky(L, e4, m2, s_site, q, g, &E2, &E4, &E0);
    double H0 = E2 + E4 + E0;

    const double twopi_L = 2.0 * M_PI / (double)L;
    double cy0=0.0, sy0=0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double w = 1.0 - q[4*i];
        if (w > 0.0) { cy0 += w*cos(twopi_L*(double)y); sy0 += w*sin(twopi_L*(double)y); }
    }
    double y0 = atan2(sy0, cy0) / twopi_L;

    for (int st=0; st<n_steps; ++st) {
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) p[4*i+c] -= 0.5*dt*g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c=0;c<4;++c) p[4*i+c] -= d*q[4*i+c];
            double invM = living_inertia ? s_site[i] : 1.0;
            s3_geodesic_can(&q[4*i], &p[4*i], invM, dt);
        }
        eval_grad_E_sky(L, e4, m2, s_site, q, g, &E2, &E4, &E0);
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) p[4*i+c] -= 0.5*dt*g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c=0;c<4;++c) p[4*i+c] -= d*q[4*i+c];
        }
    }

    double Tq=0.0, max_ne=0.0, cy1=0.0, sy1=0.0, Ps_fd=0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) {
        int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
        for (int z=0;z<L;++z) {
            int i = idx3(x,y,z,L);
            double invM = living_inertia ? s_site[i] : 1.0;
            Tq += 0.5*invM*(p[4*i]*p[4*i]+p[4*i+1]*p[4*i+1]+p[4*i+2]*p[4*i+2]+p[4*i+3]*p[4*i+3]);
            double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
            if (ne > max_ne) max_ne = ne;
            double w = 1.0 - q[4*i];
            if (w > 0.0) { cy1 += w*cos(twopi_L*(double)y); sy1 += w*sin(twopi_L*(double)y); }
            int iyp=idx3(x,yp,z,L), iym=idx3(x,ym,z,L);
            for (int c=0;c<4;++c) Ps_fd -= p[4*i+c]*0.5*(q[4*iyp+c] - q[4*iym+c]);
        }
    }
    double He = Tq + E2 + E4 + E0;
    int Be = compute_skyrmion_baryon_cb14(L, q);
    double ye = atan2(sy1, cy1) / twopi_L;
    double dy = ye - y0;
    if (dy > 0.5*L) dy -= L;
    if (dy < -0.5*L) dy += L;

    diag8[0]=y0; diag8[1]=ye; diag8[2]=dy; diag8[3]=Ps_fd;
    diag8[4]=fabs(He-H0)/fmax(fabs(H0),1e-30);
    diag8[5]=max_ne; diag8[6]=(double)B0; diag8[7]=(double)Be;

    free(q); free(p); free(g);
}
"""


def c99_source_sha256() -> str:
    return hashlib.sha256(C99_CB14_SRC.encode("utf-8")).hexdigest()


_LIB_CACHE: dict[str, ctypes.CDLL] = {}


def load_cb14_lib() -> ctypes.CDLL:
    src_hash = c99_source_sha256()
    if src_hash in _LIB_CACHE:
        return _LIB_CACHE[src_hash]
    cache_dir = Path("/tmp/cb14_c99_cache")
    cache_dir.mkdir(parents=True, exist_ok=True)
    c_path = cache_dir / f"cb14_{src_hash[:16]}.c"
    so_path = cache_dir / f"cb14_{src_hash[:16]}.so"
    if not so_path.exists():
        c_path.write_text(C99_CB14_SRC, encoding="utf-8")
        cmd = [
            "cc", "-O3", "-std=c99", "-ffp-contract=off",
            "-Wall", "-Wextra", "-Werror",
            "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path),
        ]
        subprocess.run(cmd, check=True)
    lib = ctypes.CDLL(str(so_path))

    c_d = ctypes.c_double
    c_i = ctypes.c_int
    c_u32 = ctypes.c_uint32
    dp = ctypes.POINTER(c_d)

    lib.verify_wood_s3_sampler_cb14.argtypes = [c_d, c_i, c_u32, c_u32, dp]
    lib.verify_wood_s3_sampler_cb14.restype = None

    lib.run_lebedev26_living_bath_cb14.argtypes = [
        c_i, dp, dp, dp, dp, c_d, c_i, c_i, c_i, c_u32, c_u32, dp, dp, dp,
    ]
    lib.run_lebedev26_living_bath_cb14.restype = None

    lib.run_leb26_light_speed_cb14.argtypes = [c_i, dp, c_d, c_d, c_d, c_d, c_i, dp]
    lib.run_leb26_light_speed_cb14.restype = None

    lib.eval_adm_flat_force_cb14.argtypes = [c_i, c_d, dp, dp, dp]
    lib.eval_adm_flat_force_cb14.restype = None

    lib.run_sym_light_speed_cb14.argtypes = [c_i, c_d, c_d, c_d, c_d, c_d, c_i, dp]
    lib.run_sym_light_speed_cb14.restype = None

    lib.run_adm_spin2_flat_verlet_cb14.argtypes = [
        c_i, c_d, c_d, c_d, c_d, c_d, dp, dp, c_d, c_i, dp,
    ]
    lib.run_adm_spin2_flat_verlet_cb14.restype = None

    lib.run_adm_spin2_curved_beam_cb14.argtypes = [
        c_i, dp, c_i, c_i, dp, dp, c_d, c_i, dp, dp, dp,
    ]
    lib.run_adm_spin2_curved_beam_cb14.restype = None

    lib.run_light_curved_beam_cb14.argtypes = [c_i, dp, c_i, dp, dp, c_d, c_i, dp]
    lib.run_light_curved_beam_cb14.restype = None

    lib.relax_skyrmion_cb14.argtypes = [c_i, c_d, c_d, c_d, c_i, c_d, dp, dp, dp]
    lib.relax_skyrmion_cb14.restype = None

    lib.run_free_skyrmion_cb14.argtypes = [c_i, c_d, c_d, dp, c_i, dp, c_d, c_i, dp]
    lib.run_free_skyrmion_cb14.restype = None

    lib.compute_skyrmion_baryon_cb14.argtypes = [c_i, dp]
    lib.compute_skyrmion_baryon_cb14.restype = c_i

    _LIB_CACHE[src_hash] = lib
    return lib


def as_f64(arr: np.ndarray) -> np.ndarray:
    return np.ascontiguousarray(arr, dtype=np.float64)


def ptr_f64(arr: np.ndarray | None):
    if arr is None:
        return ctypes.POINTER(ctypes.c_double)()
    return arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
