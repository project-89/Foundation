"""CB-015 C99 shared-library engine (v2.0.0; -O3 -std=c99 -ffp-contract=off -Wall -Wextra -Werror):
Closed Living-Lattice Stress-Energy, Vilenkin-Tolman Tension-Sphere Benchmark,
and True 1/r Fluidized Metric Coupling.

Implements:
  1. Exact Wood (1994) S^3 von Mises-Fisher single-site Gibbs sampler + verification kernel.
  2. Exact Lebedev-26 CliffordCLR bond potential U_CLR(K) = int_0^K [x / (13 R_SU2(x))] dx
     via composite Gauss-Legendre quadrature (cubic-Hermite table + 5-point derivative audit
     to < 1e-11) and exact ground-state minimum h_min = min_{K>0} (-K + U_CLR(K)).
  3. Living 3D 26-neighbor Triple-Shell Lebedev-26 SU(2) + CliffordCLR (dK/dt != 0) bath
     paired with ONE consistent open-loop frozen-K comparator (freeze_K = 1: spins evolve
     against fixed K_init3 cutting the K -> spin return pathway, while K still evolves via
     CliffordCLR from c_ep - g into s, u, and T). Pure lattice energy u_lat = e_2 + U_clr_tilde
     and Hilbert stress T_lat_{ab} = 2 S_{ab} - (e_2 + U_clr_tilde) delta_{ab} (ZERO hand-added
     thermostat kinetic terms), exact endpoint-spin First-Law accounting (~1e-9 residual),
     exact antisymmetric microscopic boundary heat current J_cross across zone boundaries
     (zero q_clr routing assumption), and first-half vs. second-half equilibration drift check.
  4. Full-energy (E0 + E2 + E4) 3D B = -1 Skyrmion relaxation outputting exact per-site
     energy components (e0_site, e2_site, e4_site) and local continuum-dilation pressure trace
     TrP_sky = -e2 + e4 - 3*e0.
  5. Exact staggered-Symanzik harmonic-gauge curved 6-component spin-2 GW beam solver
     (gw+, staggered half-cell gw_x) and matched scalar light beam solver with final energy
     centroid tracking, plus true linearized-GR separated open-space metric solver
     (Phi from rho + Tr P; Psi = gamma_PPN(m_s^2) * G * rho).

Disjoint Philox-4x32-10 namespace: 0xCB150000 (rehearsal 0xCB159000).
Compiled .so is cached strictly outside Git in /tmp/cb15_c99_cache.
"""
from __future__ import annotations

import ctypes
import hashlib
import subprocess
from pathlib import Path

import numpy as np

CB15_NS = 0xCB150000
CB15_REH_NS = 0xCB159000


C99_CB15_SRC = r"""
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

/* Exact composite 8-point Gauss-Legendre integral U_CLR(K) = int_0^K F26(x) dx */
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

/* Fast cubic-Hermite lookup table for U_CLR(K) on [0, 20.0] (10001 knots, err < 1e-13) */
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

void verify_uclr_table_cb15(int n_pts, const double *K_pts, double *out4) {
    init_uclr_table();
    double max_val_err = 0.0, max_der_err = 0.0, min_hbond = 1e30;
    const double h = 0.002; /* 5-point stencil step achieving ~1e-12 accuracy on and off knots */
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

void verify_wood_s3_sampler_cb15(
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
 * 1. LIVING 26-NEIGHBOR LEBEDEV-26 BATH (PURE LATTICE ENERGY/STRESS & BOUNDARY CURRENT)
 * ============================================================================ */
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

/* Living (freeze_K=0) or consistent open-loop frozen-K (freeze_K=1) Lebedev-26 bath.
 * In freeze_K=1, spins ALWAYS see fixed K_init3 (cutting the K -> spin feedback pathway),
 * while K[e] evolves via the exact same CliffordCLR rule and feeds consistently into s, u, T.
 * Pure lattice observables: ZERO hand-added 1.5*T or +T terms.
 * Outputs:
 *   s_site_out[N]      : normalized stiffness K_i / K_ref
 *   u_int_out[N]       : pure lattice excitation energy density e_2 + U_clr_tilde >= 0
 *   T_diag_out[3*N]    : pure Hilbert spatial stress diagonal (2 S_aa - e_2 - U_clr_tilde)
 *   T_grad_diag_out[3*N]: pure bond-gradient stress diagonal (2 S_aa - e_2)
 *   T_off_out[3*N]     : pure Hilbert spatial stress off-diagonal (2 S_xy, 2 S_xz, 2 S_yz)
 *   diag20             : [0..2: K_sh, 3..5: c_sh, 6: min_K, 7: max_K, 8: max_ne,
 *                         9: K_site_mean, 10: c_site_mean,
 *                         11: dE_1to2, 12: dE_2to1, 13: J_cross (0.5*(dE_1to2 - dE_2to1)),
 *                         14: q_spin_1, 15: q_clr_1,
 *                         16: first_law_err, 17: K_mean_h1, 18: K_mean_h2, 19: E_end - E_start]
 */
void run_lebedev26_living_bath_cb15(
    int L, const double *beta_site, const double *g_site, const int *zone_mask,
    const double *K_init3,
    double eta_dt, int n_therm, int n_prod, int freeze_K,
    uint32_t k0, uint32_t k1,
    double *s_site_out, double *u_int_out,
    double *T_diag_out, double *T_grad_diag_out, double *T_off_out,
    double *diag20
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
    double *td_acc = (double *)calloc(3 * (size_t)N, sizeof(double));
    double *tgd_acc = (double *)calloc(3 * (size_t)N, sizeof(double));
    double *to_acc = (double *)calloc(3 * (size_t)N, sizeof(double));
    int *fwd_nbr = (int *)malloc(sizeof(int) * M);
    int *bwd_nbr = (int *)malloc(sizeof(int) * M);
    build_leb26_nbrs(L, fwd_nbr, bwd_nbr);

    for (int i = 0; i < N; ++i) {
        q[4*i+0] = 1.0; q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0;
        for (int b = 0; b < 13; ++b) K[13*i + b] = K_init3[leb26_shell(b)];
    }

    double lam[13], inv_d2[13];
    double lam_sum = 0.0, K_ref_weighted = 0.0;
    for (int b = 0; b < 13; ++b) {
        lam[b] = leb26_lambda(b);
        double d2 = (double)(LEB26_DX[b]*LEB26_DX[b] + LEB26_DY[b]*LEB26_DY[b] + LEB26_DZ[b]*LEB26_DZ[b]);
        inv_d2[b] = 1.0 / d2;
        lam_sum += 2.0 * lam[b];
        K_ref_weighted += 2.0 * lam[b] * K_init3[leb26_shell(b)];
    }

    const int n_tot = n_therm + n_prod;
    const int half_prod = n_prod / 2;
    double min_K = 1e30, max_K = -1e30, max_ne = 0.0;
    double dE_1to2_tot = 0.0, dE_2to1_tot = 0.0, q_spin_1_tot = 0.0, q_clr_1_tot = 0.0;
    double E_start = 0.0, E_end = 0.0, sum_dE_all = 0.0;
    double K_mean_h1 = 0.0, K_mean_h2 = 0.0;

    for (int ep = 0; ep < n_tot; ++ep) {
        if (ep == n_therm) {
            /* Exact dynamical Hamiltonian at start of production window */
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
                            int zmi = (zone_mask != NULL) ? zone_mask[i] : 0;
                            double h[4] = {0.0, 0.0, 0.0, 0.0};
                            double h_unb[4] = {0.0, 0.0, 0.0, 0.0};
                            double h_cross[4] = {0.0, 0.0, 0.0, 0.0};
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
                                if (zone_mask != NULL && zone_mask[j] != zmi) {
                                    h_cross[0] += w_raw * qj[0]; h_cross[1] += w_raw * qj[1];
                                    h_cross[2] += w_raw * qj[2]; h_cross[3] += w_raw * qj[3];
                                }

                                int p = bn[b];
                                double Kb = freeze_K ? K_init3[leb26_shell(b)] : K[13 * p + b];
                                double wb_raw = lam[b] * Kb;
                                double wb = bi * wb_raw;
                                const double *qp = &q[4 * p];
                                h[0] += wb * qp[0]; h[1] += wb * qp[1];
                                h[2] += wb * qp[2]; h[3] += wb * qp[3];
                                h_unb[0] += wb_raw * qp[0]; h_unb[1] += wb_raw * qp[1];
                                h_unb[2] += wb_raw * qp[2]; h_unb[3] += wb_raw * qp[3];
                                if (zone_mask != NULL && zone_mask[p] != zmi) {
                                    h_cross[0] += wb_raw * qp[0]; h_cross[1] += wb_raw * qp[1];
                                    h_cross[2] += wb_raw * qp[2]; h_cross[3] += wb_raw * qp[3];
                                }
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
                                double dE = -(dq0*h_unb[0] + dq1*h_unb[1] + dq2*h_unb[2] + dq3*h_unb[3]);
                                sum_dE_all += dE;
                                if (zone_mask != NULL) {
                                    double dEc = -(dq0*h_cross[0] + dq1*h_cross[1] + dq2*h_cross[2] + dq3*h_cross[3]);
                                    if (zmi == 1) {
                                        q_spin_1_tot += dE;
                                        dE_1to2_tot += dEc;
                                    } else if (zmi == 2) {
                                        dE_2to1_tot += dEc;
                                    }
                                }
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

        /* Living CliffordCLR bond update: ALWAYS updates K[e] (in freeze_K=1 spins never see K[e],
         * yielding one single consistent open-loop feed-forward control for s, u, and T). */
        for (int i = 0; i < N; ++i) {
            double gi = (g_site != NULL) ? g_site[i] : 0.0;
            int zmi = (zone_mask != NULL) ? zone_mask[i] : 0;
            const int *fn = &fwd_nbr[13 * i];
            for (int b = 0; b < 13; ++b) {
                int e = 13 * i + b;
                int j = fn[b];
                double ce_avg = c_ep[e];
                double ce_end = c_end[e]; /* EXACT endpoint spin dot at instant of K update */
                double Ke = K[e];
                double ge = (g_site != NULL) ? 0.5 * (gi + g_site[j]) : 0.0;
                double dK = eta_dt * ((ce_avg - ge) * bessel_R_su2(Ke) - Ke / 13.0);
                double Kn = Ke + dK;
                if (Kn < 0.05) Kn = 0.05;
                if (Kn > 19.5) Kn = 19.5;
                if (ep >= n_therm && !freeze_K) {
                    double dEK = lam[b] * (-(Kn - Ke) * ce_end + (U_clr26_fast(Kn) - U_clr26_fast(Ke)));
                    sum_dE_all += dEK;
                    if (zone_mask != NULL) {
                        int n_z1 = (zmi == 1 ? 1 : 0) + (zone_mask[j] == 1 ? 1 : 0);
                        if (n_z1 > 0) q_clr_1_tot += -0.5 * (double)n_z1 * dEK;
                    }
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

            /* Pure microscopic site energy u_lat = e_2 + U_clr_tilde and Hilbert stress T_lat (ZERO hand-added T!) */
            for (int i = 0; i < N; ++i) {
                const int *bn = &bwd_nbr[13 * i];
                double e2 = 0.0, u_clr_tilde = 0.0;
                double sxx = 0.0, syy = 0.0, szz = 0.0, sxy = 0.0, sxz = 0.0, syz = 0.0;
                for (int b = 0; b < 13; ++b) {
                    int ef = 13 * i + b;
                    int eb = 13 * bn[b] + b;
                    double Kf = K[ef], cf = c_end[ef];
                    double Kb = K[eb], cb = c_end[eb];
                    double w2 = 0.5 * lam[b] * (Kf * (1.0 - cf) + Kb * (1.0 - cb));
                    e2 += w2;
                    u_clr_tilde += 0.5 * lam[b] * (
                        (U_clr26_fast(Kf) - Kf - g_hmin_bond) +
                        (U_clr26_fast(Kb) - Kb - g_hmin_bond)
                    );
                    double dx = (double)LEB26_DX[b], dy = (double)LEB26_DY[b], dz = (double)LEB26_DZ[b];
                    double fac = w2 * inv_d2[b];
                    sxx += fac * dx * dx;
                    syy += fac * dy * dy;
                    szz += fac * dz * dz;
                    sxy += fac * dx * dy;
                    sxz += fac * dx * dz;
                    syz += fac * dy * dz;
                }
                u_acc[i] += (e2 + u_clr_tilde);
                td_acc[3*i + 0]  += (2.0 * sxx - e2 - u_clr_tilde);
                td_acc[3*i + 1]  += (2.0 * syy - e2 - u_clr_tilde);
                td_acc[3*i + 2]  += (2.0 * szz - e2 - u_clr_tilde);
                tgd_acc[3*i + 0] += (2.0 * sxx - e2);
                tgd_acc[3*i + 1] += (2.0 * syy - e2);
                tgd_acc[3*i + 2] += (2.0 * szz - e2);
                to_acc[3*i + 0]  += 2.0 * sxy;
                to_acc[3*i + 1]  += 2.0 * sxz;
                to_acc[3*i + 2]  += 2.0 * syz;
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
            K_sh[sh] += K_acc[e] * inv_p;
            c_sh[sh] += c_acc[e] * inv_p;
            cnt_sh[sh] += 1;
        }
    }
    for (int sh = 0; sh < 3; ++sh) {
        K_sh[sh] /= (double)cnt_sh[sh];
        c_sh[sh] /= (double)cnt_sh[sh];
    }

    double K_site_sum = 0.0, c_site_sum = 0.0;
    for (int i = 0; i < N; ++i) {
        double ksum = 0.0, csum = 0.0;
        const int *bn = &bwd_nbr[13 * i];
        for (int b = 0; b < 13; ++b) {
            int ef = 13 * i + b;
            int eb = 13 * bn[b] + b;
            double Kf = K_acc[ef] * inv_p;
            double Kb = K_acc[eb] * inv_p;
            double cf = c_acc[ef] * inv_p;
            double cb = c_acc[eb] * inv_p;
            ksum += lam[b] * (Kf + Kb);
            csum += lam[b] * (cf + cb);
        }
        s_site_out[i] = ksum / K_ref_weighted;
        u_int_out[i] = u_acc[i] * inv_p;
        for (int a = 0; a < 3; ++a) {
            T_diag_out[3*i + a] = td_acc[3*i + a] * inv_p;
            T_grad_diag_out[3*i + a] = tgd_acc[3*i + a] * inv_p;
            T_off_out[3*i + a] = to_acc[3*i + a] * inv_p;
        }
        K_site_sum += ksum / lam_sum;
        c_site_sum += csum / lam_sum;
    }

    diag20[0] = K_sh[0]; diag20[1] = K_sh[1]; diag20[2] = K_sh[2];
    diag20[3] = c_sh[0]; diag20[4] = c_sh[1]; diag20[5] = c_sh[2];
    diag20[6] = min_K;   diag20[7] = max_K;   diag20[8] = max_ne;
    diag20[9] = K_site_sum / (double)N;
    diag20[10] = c_site_sum / (double)N;
    diag20[11] = dE_1to2_tot * inv_p;
    diag20[12] = dE_2to1_tot * inv_p;
    diag20[13] = 0.5 * (dE_1to2_tot - dE_2to1_tot) * inv_p;
    diag20[14] = q_spin_1_tot * inv_p;
    diag20[15] = q_clr_1_tot * inv_p;
    diag20[16] = fabs((E_end - E_start) - sum_dE_all);
    diag20[17] = K_mean_h1 / (double)half_prod;
    diag20[18] = K_mean_h2 / (double)(n_prod - half_prod);
    diag20[19] = E_end - E_start;

    free(q); free(K); free(K_acc); free(c_acc); free(c_ep); free(c_end);
    free(u_acc); free(td_acc); free(tgd_acc); free(to_acc); free(fwd_nbr); free(bwd_nbr);
}

/* ============================================================================
 * 2. STAGGERED SYMANZIK CURVED SPIN-2 GW & LIGHT BEAM ENGINE (HARMONIC GAUGE)
 * ============================================================================ */
static inline double Dp_x(const double *f, int x, int y, int z, int L) {
    int xp1=(x+1>=L)?x+1-L:x+1, xp2=(x+2>=L)?x+2-L:x+2, xm1=(x-1<0)?x-1+L:x-1;
    return (9.0/8.0)*(f[idx3(xp1,y,z,L)] - f[idx3(x,y,z,L)])
         - (1.0/24.0)*(f[idx3(xp2,y,z,L)] - f[idx3(xm1,y,z,L)]);
}
static inline double Dm_x(const double *f, int x, int y, int z, int L) {
    int xm1=(x-1<0)?x-1+L:x-1, xm2=(x-2<0)?x-2+L:x-2, xp1=(x+1>=L)?x+1-L:x+1;
    return (9.0/8.0)*(f[idx3(x,y,z,L)] - f[idx3(xm1,y,z,L)])
         - (1.0/24.0)*(f[idx3(xp1,y,z,L)] - f[idx3(xm2,y,z,L)]);
}
static inline double Dp_y(const double *f, int x, int y, int z, int L) {
    int yp1=(y+1>=L)?y+1-L:y+1, yp2=(y+2>=L)?y+2-L:y+2, ym1=(y-1<0)?y-1+L:y-1;
    return (9.0/8.0)*(f[idx3(x,yp1,z,L)] - f[idx3(x,y,z,L)])
         - (1.0/24.0)*(f[idx3(x,yp2,z,L)] - f[idx3(x,ym1,z,L)]);
}
static inline double Dm_y(const double *f, int x, int y, int z, int L) {
    int ym1=(y-1<0)?y-1+L:y-1, ym2=(y-2<0)?y-2+L:y-2, yp1=(y+1>=L)?y+1-L:y+1;
    return (9.0/8.0)*(f[idx3(x,y,z,L)] - f[idx3(x,ym1,z,L)])
         - (1.0/24.0)*(f[idx3(x,yp1,z,L)] - f[idx3(x,ym2,z,L)]);
}
static inline double Dp_z(const double *f, int x, int y, int z, int L) {
    int zp1=(z+1>=L)?z+1-L:z+1, zp2=(z+2>=L)?z+2-L:z+2, zm1=(z-1<0)?z-1+L:z-1;
    return (9.0/8.0)*(f[idx3(x,y,zp1,L)] - f[idx3(x,y,z,L)])
         - (1.0/24.0)*(f[idx3(x,y,zp2,L)] - f[idx3(x,y,zm1,L)]);
}
static inline double Dm_z(const double *f, int x, int y, int z, int L) {
    int zm1=(z-1<0)?z-1+L:z-1, zm2=(z-2<0)?z-2+L:z-2, zp1=(z+1>=L)?z+1-L:z+1;
    return (9.0/8.0)*(f[idx3(x,y,z,L)] - f[idx3(x,y,zm1,L)])
         - (1.0/24.0)*(f[idx3(x,y,zp1,L)] - f[idx3(x,y,zm2,L)]);
}

static void sym_lap_curved(
    int L, const double *u, const double *s_arr, double *tmp, double *out,
    double *V_acc, double w_comp
) {
    const int N = L * L * L;
    memset(out, 0, sizeof(double) * (size_t)N);
    double vloc = 0.0;
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double d = Dp_x(u,x,y,z,L);
        double sp = 0.5*(s_arr[i] + s_arr[idx3((x+1==L)?0:x+1,y,z,L)]);
        tmp[i] = sp * d; vloc += sp * d * d;
    }
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        out[idx3(x,y,z,L)] += Dm_x(tmp,x,y,z,L);

    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double d = Dp_y(u,x,y,z,L);
        double sp = 0.5*(s_arr[i] + s_arr[idx3(x,(y+1==L)?0:y+1,z,L)]);
        tmp[i] = sp * d; vloc += sp * d * d;
    }
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        out[idx3(x,y,z,L)] += Dm_y(tmp,x,y,z,L);

    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z) {
        int i = idx3(x,y,z,L);
        double d = Dp_z(u,x,y,z,L);
        double sp = 0.5*(s_arr[i] + s_arr[idx3(x,y,(z+1==L)?0:z+1,L)]);
        tmp[i] = sp * d; vloc += sp * d * d;
    }
    for (int x=0;x<L;++x) for (int y=0;y<L;++y) for (int z=0;z<L;++z)
        out[idx3(x,y,z,L)] += Dm_z(tmp,x,y,z,L);

    *V_acc += 0.5 * w_comp * vloc;
}

static void build_s6(int L, const double *s_site, double *s6) {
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
            }
        }
    }
}

void run_gw_curved_beam_cb15(
    int L, const double *s_site, int living_inertia,
    const double *h_init, const double *pi_init, double dt, int n_steps,
    double *diag5, double *h_out, double *pi_out
) {
    const int N = L * L * L;
    double *h = (double *)malloc(sizeof(double) * 6 * (size_t)N);
    double *pi = (double *)malloc(sizeof(double) * 6 * (size_t)N);
    double *f = (double *)malloc(sizeof(double) * 6 * (size_t)N);
    double *s6 = (double *)malloc(sizeof(double) * 6 * (size_t)N);
    double *tmp = (double *)malloc(sizeof(double) * (size_t)N);
    memcpy(h, h_init, sizeof(double) * 6 * (size_t)N);
    memcpy(pi, pi_init, sizeof(double) * 6 * (size_t)N);
    build_s6(L, s_site, s6);

    const double wc[6] = {1.0, 1.0, 1.0, 2.0, 2.0, 2.0};
    double V0 = 0.0, T0 = 0.0;
    for (int c = 0; c < 6; ++c)
        sym_lap_curved(L, h + (size_t)c*N, s6 + (size_t)c*N, tmp, f + (size_t)c*N, &V0, wc[c]);
    for (int c = 0; c < 6; ++c) {
        const double *pc = pi + (size_t)c*N, *sc = s6 + (size_t)c*N;
        for (int i = 0; i < N; ++i) T0 += 0.5 * wc[c] * (living_inertia ? sc[i] : 1.0) * pc[i] * pc[i];
    }
    double E0 = T0 + V0;

    for (int st = 0; st < n_steps; ++st) {
        for (size_t k = 0; k < (size_t)6*N; ++k) pi[k] += 0.5 * dt * f[k];
        for (int c = 0; c < 6; ++c) {
            double *hc = h + (size_t)c*N, *pc = pi + (size_t)c*N;
            const double *sc = s6 + (size_t)c*N;
            for (int i = 0; i < N; ++i) hc[i] += dt * (living_inertia ? sc[i] : 1.0) * pc[i];
        }
        V0 = 0.0;
        for (int c = 0; c < 6; ++c)
            sym_lap_curved(L, h + (size_t)c*N, s6 + (size_t)c*N, tmp, f + (size_t)c*N, &V0, wc[c]);
        for (size_t k = 0; k < (size_t)6*N; ++k) pi[k] += 0.5 * dt * f[k];
    }

    double T1 = 0.0, Py = 0.0, cx_cos = 0.0, cx_sin = 0.0;
    const double twopi_L = 2.0 * M_PI / (double)L;
    for (int c = 0; c < 6; ++c) {
        const double *hc = h + (size_t)c*N, *pc = pi + (size_t)c*N, *sc = s6 + (size_t)c*N;
        for (int x=0;x<L;++x) {
            double ang = twopi_L * (double)x;
            double ca = cos(ang), sa = sin(ang);
            for (int y=0;y<L;++y) {
                int yp = (y+1==L)?0:y+1, ym = (y==0)?L-1:y-1;
                for (int z=0;z<L;++z) {
                    int i = idx3(x,y,z,L);
                    double ek = 0.5 * wc[c] * (living_inertia ? sc[i] : 1.0) * pc[i] * pc[i];
                    T1 += ek;
                    cx_cos += ek * ca;
                    cx_sin += ek * sa;
                    Py += wc[c] * pc[i] * 0.5 * (hc[idx3(x,yp,z,L)] - hc[idx3(x,ym,z,L)]);
                }
            }
        }
    }
    double E1 = T1 + V0;
    double x_cent = atan2(cx_sin, cx_cos) / twopi_L;
    if (x_cent < 0.0) x_cent += (double)L;
    diag5[0] = Py / fmax(fabs(E0), 1e-30);
    diag5[1] = fabs(E1 - E0) / fmax(fabs(E0), 1e-30);
    diag5[2] = E0; diag5[3] = E1; diag5[4] = x_cent;
    if (h_out) memcpy(h_out, h, sizeof(double) * 6 * (size_t)N);
    if (pi_out) memcpy(pi_out, pi, sizeof(double) * 6 * (size_t)N);
    free(h); free(pi); free(f); free(s6); free(tmp);
}

void run_light_curved_beam_cb15(
    int L, const double *s_site, int living_inertia,
    const double *u_init, const double *v_init, double dt, int n_steps, double *diag5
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
    double T1 = 0.0, Py = 0.0, cx_cos = 0.0, cx_sin = 0.0;
    const double twopi_L = 2.0 * M_PI / (double)L;
    for (int x=0;x<L;++x) {
        double ang = twopi_L * (double)x;
        double ca = cos(ang), sa = sin(ang);
        for (int y=0;y<L;++y) {
            int yp = (y+1==L)?0:y+1, ym = (y==0)?L-1:y-1;
            for (int z=0;z<L;++z) {
                int i = idx3(x,y,z,L);
                double ek = 0.5 * (living_inertia ? s_site[i] : 1.0) * v[i] * v[i];
                T1 += ek;
                cx_cos += ek * ca;
                cx_sin += ek * sa;
                Py += v[i] * 0.5 * (u[idx3(x,yp,z,L)] - u[idx3(x,ym,z,L)]);
            }
        }
    }
    double E1 = T1 + V0;
    double x_cent = atan2(cx_sin, cx_cos) / twopi_L;
    if (x_cent < 0.0) x_cent += (double)L;
    diag5[0] = Py / fmax(fabs(E0), 1e-30);
    diag5[1] = fabs(E1 - E0) / fmax(fabs(E0), 1e-30);
    diag5[2] = E0; diag5[3] = E1; diag5[4] = x_cent;
    free(u); free(v); free(f); free(tmp);
}

/* ============================================================================
 * 3. FULL-ENERGY (E0+E2+E4) 3D B=-1 SKYRMION WITH CONTINUUM-DILATION TRACE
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

void relax_skyrmion_cb15(
    int L, double e4, double m2, double R0, int n_steps, double step_dt,
    double *e0_out, double *e2_out, double *e4_out, double *diag7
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
                e0_out[i] = loc0;
                e2_out[i] = loc2;
                e4_out[i] = loc4;
                sum_raw += (loc0 + loc2 + loc4);
            }
        }
    }
    int B = compute_skyrmion_baryon(L, q);
    diag7[0] = E2 + E4 + E0;
    diag7[1] = max_g;
    diag7[2] = (double)B;
    diag7[3] = E0;
    diag7[4] = E2;
    diag7[5] = E4;
    diag7[6] = sum_raw;
    free(q); free(g); free(v);
}
"""

_LIB_CACHE = None


def c99_source_sha256() -> str:
    return hashlib.sha256(C99_CB15_SRC.encode("utf-8")).hexdigest()


def get_cb15_lib() -> ctypes.CDLL:
    global _LIB_CACHE
    if _LIB_CACHE is not None:
        return _LIB_CACHE
    cache_dir = Path("/tmp/cb15_c99_cache")
    cache_dir.mkdir(parents=True, exist_ok=True)
    h = c99_source_sha256()[:16]
    c_path = cache_dir / f"cb15_engine_{h}.c"
    so_path = cache_dir / f"cb15_engine_{h}.so"
    if not so_path.exists():
        tmp_c = cache_dir / f"cb15_engine_{h}.c.tmp"
        tmp_so = cache_dir / f"cb15_engine_{h}.so.tmp"
        tmp_c.write_text(C99_CB15_SRC, encoding="utf-8")
        tmp_c.replace(c_path)
        cmd = [
            "cc", "-O3", "-std=c99", "-ffp-contract=off",
            "-Wall", "-Wextra", "-Werror",
            "-shared", "-fPIC", str(c_path), "-lm", "-o", str(tmp_so),
        ]
        subprocess.run(cmd, check=True)
        tmp_so.replace(so_path)

    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    ci = ctypes.c_int
    cd = ctypes.c_double
    u32 = ctypes.c_uint32

    lib.verify_uclr_table_cb15.argtypes = [ci, dp, dp]
    lib.verify_uclr_table_cb15.restype = None

    lib.verify_wood_s3_sampler_cb15.argtypes = [cd, ci, u32, u32, dp]
    lib.verify_wood_s3_sampler_cb15.restype = None

    lib.run_lebedev26_living_bath_cb15.argtypes = [
        ci, dp, dp, ip, dp, cd, ci, ci, ci, u32, u32,
        dp, dp, dp, dp, dp, dp,
    ]
    lib.run_lebedev26_living_bath_cb15.restype = None

    lib.run_gw_curved_beam_cb15.argtypes = [
        ci, dp, ci, dp, dp, cd, ci, dp, dp, dp,
    ]
    lib.run_gw_curved_beam_cb15.restype = None

    lib.run_light_curved_beam_cb15.argtypes = [
        ci, dp, ci, dp, dp, cd, ci, dp,
    ]
    lib.run_light_curved_beam_cb15.restype = None

    lib.relax_skyrmion_cb15.argtypes = [
        ci, cd, cd, cd, ci, cd, dp, dp, dp, dp,
    ]
    lib.relax_skyrmion_cb15.restype = None

    _LIB_CACHE = lib
    return lib


def khat_sym_1d(L: int) -> np.ndarray:
    k = 2.0 * np.pi * np.fft.fftfreq(L)
    return (9.0 / 4.0) * np.sin(0.5 * k) - (1.0 / 12.0) * np.sin(1.5 * k)


def build_tt_projected_beam_cb15(
    L: int, x0: float, y0: float, z0: float, sig_x: float, sig_t: float,
    k0: float, pol: str = "plus", amp: float = 0.01, add_pure_gauge: float = 0.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Build staggered-Symanzik Fourier TT-projected 6-component GW beam traveling in +x.
    For pol == 'cross', h_yz (component 5) lives on the staggered (y+1/2, z+1/2) plaquette,
    so its initialization envelope is evaluated at exact staggered coordinates (x, y+0.5, z+0.5)."""
    g = np.arange(L, dtype=np.float64)
    dx = ((g - x0 + 0.5 * L) % L) - 0.5 * L
    y_off = 0.5 if pol == "cross" else 0.0
    z_off = 0.5 if pol == "cross" else 0.0
    dy = ((g + y_off - y0 + 0.5 * L) % L) - 0.5 * L
    dz = ((g + z_off - z0 + 0.5 * L) % L) - 0.5 * L
    X, Y, Z = np.meshgrid(dx, dy, dz, indexing="ij")
    env = np.exp(-0.5 * (X * X / (sig_x * sig_x) + (Y * Y + Z * Z) / (sig_t * sig_t)))
    phase = k0 * X
    raw_h = np.zeros((6, L, L, L), dtype=np.float64)
    raw_pi = np.zeros((6, L, L, L), dtype=np.float64)
    if pol == "plus":
        raw_h[1] = amp * env * np.cos(phase)
        raw_h[2] = -amp * env * np.cos(phase)
        raw_pi[1] = amp * k0 * env * np.sin(phase)
        raw_pi[2] = -amp * k0 * env * np.sin(phase)
    else:
        raw_h[5] = amp * env * np.cos(phase)
        raw_pi[5] = amp * k0 * env * np.sin(phase)

    if add_pure_gauge != 0.0:
        xi0 = add_pure_gauge * env * np.cos(phase)
        xi1 = add_pure_gauge * env * np.sin(phase)
        xi2 = add_pure_gauge * env * np.cos(phase + 0.7)
        k1 = 2.0 * np.pi * np.fft.fftfreq(L)
        kh1 = khat_sym_1d(L)
        K1X, K1Y, K1Z = np.meshgrid(k1, k1, k1, indexing="ij")
        KX, KY, KZ = np.meshgrid(kh1, kh1, kh1, indexing="ij")
        phx = np.exp(0.5j * K1X)
        phy = np.exp(0.5j * K1Y)
        phz = np.exp(0.5j * K1Z)
        f0 = np.fft.fftn(xi0)
        f1 = np.fft.fftn(xi1)
        f2 = np.fft.fftn(xi2)
        raw_h[0] += np.fft.ifftn(2.0 * 1j * KX * np.conj(phx) * f0).real
        raw_h[1] += np.fft.ifftn(2.0 * 1j * KY * np.conj(phy) * f1).real
        raw_h[2] += np.fft.ifftn(2.0 * 1j * KZ * np.conj(phz) * f2).real
        raw_h[3] += np.fft.ifftn(1j * KY * phy * f0 + 1j * KX * phx * f1).real
        raw_h[4] += np.fft.ifftn(1j * KZ * phz * f0 + 1j * KX * phx * f2).real
        raw_h[5] += np.fft.ifftn(1j * KZ * phz * f1 + 1j * KY * phy * f2).real

    return project_tt_staggered_cb15(L, raw_h), project_tt_staggered_cb15(L, raw_pi)


def project_tt_staggered_cb15(L: int, field6: np.ndarray) -> np.ndarray:
    """Exact staggered-Symanzik Fourier TT projector matching CB-014."""
    k1 = 2.0 * np.pi * np.fft.fftfreq(L)
    kh1 = khat_sym_1d(L)
    K1X, K1Y, K1Z = np.meshgrid(k1, k1, k1, indexing="ij")
    KX, KY, KZ = np.meshgrid(kh1, kh1, kh1, indexing="ij")
    K2 = KX * KX + KY * KY + KZ * KZ
    nz = K2 > 1e-24
    invK2 = np.where(nz, 1.0 / np.where(nz, K2, 1.0), 0.0)
    hx = np.exp(-0.5j * K1X)
    hy = np.exp(-0.5j * K1Y)
    hz = np.exp(-0.5j * K1Z)

    F = np.zeros((6, L, L, L), dtype=np.complex128)
    for c in range(6):
        F[c] = np.fft.fftn(field6[c])
    F[3] *= hx * hy
    F[4] *= hx * hz
    F[5] *= hy * hz

    H = np.zeros((3, 3, L, L, L), dtype=np.complex128)
    H[0, 0] = F[0]; H[1, 1] = F[1]; H[2, 2] = F[2]
    H[0, 1] = H[1, 0] = F[3]
    H[0, 2] = H[2, 0] = F[4]
    H[1, 2] = H[2, 1] = F[5]

    kvec = [KX, KY, KZ]
    P = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            P[i][j] = (1.0 if i == j else 0.0) - kvec[i] * kvec[j] * invK2

    tmp = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            tmp[i][j] = P[i][0] * H[0, j] + P[i][1] * H[1, j] + P[i][2] * H[2, j]
    PHP = [[None] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            PHP[i][j] = tmp[i][0] * P[0][j] + tmp[i][1] * P[1][j] + tmp[i][2] * P[2][j]
    trPHP = PHP[0][0] + PHP[1][1] + PHP[2][2]

    F_tt = np.zeros_like(F)
    F_tt[0] = np.where(nz, PHP[0][0] - 0.5 * P[0][0] * trPHP, 0.0)
    F_tt[1] = np.where(nz, PHP[1][1] - 0.5 * P[1][1] * trPHP, 0.0)
    F_tt[2] = np.where(nz, PHP[2][2] - 0.5 * P[2][2] * trPHP, 0.0)
    F_tt[3] = np.where(nz, PHP[0][1] - 0.5 * P[0][1] * trPHP, 0.0) * np.conj(hx * hy)
    F_tt[4] = np.where(nz, PHP[0][2] - 0.5 * P[0][2] * trPHP, 0.0) * np.conj(hx * hz)
    F_tt[5] = np.where(nz, PHP[1][2] - 0.5 * P[1][2] * trPHP, 0.0) * np.conj(hy * hz)

    out = np.zeros((6, L, L, L), dtype=np.float64)
    for c in range(6):
        out[c] = np.fft.ifftn(F_tt[c]).real
    return np.ascontiguousarray(out)


def non_tt_l2_fraction_cb15(L: int, field6: np.ndarray) -> float:
    wc = np.array([1.0, 1.0, 1.0, 2.0, 2.0, 2.0])[:, None, None, None]
    f_tt = project_tt_staggered_cb15(L, field6)
    diff = field6 - f_tt
    num = float(np.sum(wc * diff * diff))
    den = float(np.sum(wc * field6 * field6))
    return float(np.sqrt(max(0.0, num) / max(den, 1e-30)))


def build_light_beam_cb15(
    L: int, x0: float, y0: float, z0: float, sig_x: float, sig_t: float,
    k0: float, amp: float = 0.01,
) -> tuple[np.ndarray, np.ndarray]:
    g = np.arange(L, dtype=np.float64)
    dx = ((g - x0 + 0.5 * L) % L) - 0.5 * L
    dy = ((g - y0 + 0.5 * L) % L) - 0.5 * L
    dz = ((g - z0 + 0.5 * L) % L) - 0.5 * L
    X, Y, Z = np.meshgrid(dx, dy, dz, indexing="ij")
    env = np.exp(-0.5 * (X * X / (sig_x * sig_x) + (Y * Y + Z * Z) / (sig_t * sig_t)))
    phase = k0 * X
    u = np.ascontiguousarray(amp * env * np.cos(phase))
    v = np.ascontiguousarray(amp * k0 * env * np.sin(phase))
    return u, v


def solve_fluidized_metric_fft(
    rho_src: np.ndarray, G_eff: float, ms2: float = 0.0,
) -> tuple[np.ndarray, np.ndarray, float]:
    """Solve periodic 3D Symanzik-FFT pressureless metric equations for Stage 99 check:
       k^2_sym Phi = G_eff * (rho_src - mean),  Psi = ((2 - ms2) / (2 + ms2)) * Phi
    (holding Phi fixed at ms2 > 0 is explicitly a fixed-lapse diagnostic per Lean Theorem 6)."""
    L = rho_src.shape[0]
    kh = khat_sym_1d(L)
    KX, KY, KZ = np.meshgrid(kh, kh, kh, indexing="ij")
    K2 = KX * KX + KY * KY + KZ * KZ
    src = rho_src - float(np.mean(rho_src))
    rhs_k = G_eff * np.fft.fftn(src)
    phi_k = np.where(K2 > 1e-24, rhs_k / np.where(K2 > 1e-24, K2, 1.0), 0.0)
    Phi = np.fft.ifftn(phi_k).real
    gamma_ppn = (2.0 - ms2) / (2.0 + ms2)
    Psi = gamma_ppn * Phi
    lhs = np.fft.ifftn(K2 * phi_k).real
    rhs = G_eff * src
    res = float(np.max(np.abs(lhs - rhs)) / max(float(np.max(np.abs(rhs))), 1e-30))
    return np.ascontiguousarray(Phi), np.ascontiguousarray(Psi), res


_HE_KERNEL_CACHE: dict[int, np.ndarray] = {}


def convolve_open_1overr(src: np.ndarray) -> np.ndarray:
    """Exact 2L zero-padded Hockney-Eastwood convolution with the hybrid open-space kernel
    G_open(r) = 1/(4*pi*r) for r > 0 and Watson 3D cubic self-potential G_open(0) = 0.252731009859
    (zero periodic jellium background; disclosed as hybrid continuum-tail + Watson-contact kernel)."""
    L = src.shape[0]
    M = 2 * L
    Gk = _HE_KERNEL_CACHE.get(M)
    if Gk is None:
        g = np.fft.fftfreq(M) * M
        GX, GY, GZ = np.meshgrid(g, g, g, indexing="ij")
        GR = np.sqrt(GX * GX + GY * GY + GZ * GZ)
        G_he = np.where(GR > 0.5, 1.0 / (4.0 * np.pi * np.where(GR > 0.5, GR, 1.0)), 0.252731009859)
        Gk = np.fft.fftn(G_he)
        _HE_KERNEL_CACHE[M] = Gk
    pad = np.zeros((M, M, M), dtype=np.float64)
    pad[:L, :L, :L] = src
    return np.ascontiguousarray(np.fft.ifftn(np.fft.fftn(pad) * Gk).real[:L, :L, :L])


def solve_linearized_gr_open(
    rho: np.ndarray, trP: np.ndarray | None, G_eff: float, ms2: float = 0.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Exact static weak-field linearized-GR separated potentials on open 3D space:
       Phi = G_eff * G_open * (rho + trP),
       Psi = gamma_PPN(ms2) * G_eff * G_open * rho,
    with gamma_PPN(ms2) = (2 - ms2) / (2 + ms2) (= 1 for fluidized GR ms2 = 0).
    (For pressureless sources trP is None -> Psi = gamma_PPN(ms2) * Phi;
     for stressed bodies, Psi is sourced strictly by rho alone per linearized Einstein!)"""
    gamma_ppn = (2.0 - ms2) / (2.0 + ms2)
    if trP is None:
        Phi = G_eff * convolve_open_1overr(rho)
        Psi = gamma_ppn * Phi
    else:
        Phi = G_eff * convolve_open_1overr(rho + trP)
        Psi = gamma_ppn * G_eff * convolve_open_1overr(rho)
    return np.ascontiguousarray(Phi), np.ascontiguousarray(Psi)
