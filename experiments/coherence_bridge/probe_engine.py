"""CB-004 compiled C99 engine: 3D living U(1) XY + CliffordCLR bowls and two-sheet periodic probe/clock/live-CLR Verlet."""
from __future__ import annotations

import ctypes
from hashlib import sha256
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

# Dedicated Philox-4x32-10 run namespace strictly disjoint from all prior studies
PHILOX_NAMESPACE = 0xCB04

# Exact C99 source — IEEE-754 deterministic, compiled with -O3 (never -ffast-math)
C99_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

static inline double one_minus_cos(double d) {
    double s = sin(0.5 * d);
    return 2.0 * s * s;
}

/* ============================================================================
 * 1. Exact Philox-4x32-10 PRNG + High-precision Bessel R_U1(K) = I1(K)/I0(K)
 * ============================================================================ */

static inline void philox4x32_10(uint32_t c0, uint32_t c1, uint32_t c2, uint32_t c3,
                                 uint32_t k0, uint32_t k1, uint32_t out[4]) {
    const uint32_t M0 = 0xD2511F53u, M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; ++r) {
        uint64_t p0 = (uint64_t)M0 * (uint64_t)c0;
        uint64_t p1 = (uint64_t)M1 * (uint64_t)c2;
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

static inline double u01_open(uint32_t x) {
    return ((double)x + 0.5) * (1.0 / 4294967296.0);
}

double bessel_R_U1(double x) {
    if (x <= 0.0) return 0.0;
    if (x <= 16.0) {
        double h = 0.5 * x, h2 = h * h;
        double t0 = 1.0, s0 = 1.0, t1 = h, s1 = h;
        for (int k = 1; k <= 40; ++k) {
            double invk = 1.0 / (double)k;
            t0 *= h2 * invk * invk; s0 += t0;
            t1 *= h2 * invk / (double)(k + 1); s1 += t1;
            if (t0 < 1e-18 * s0 && t1 < 1e-18 * s1) break;
        }
        return s1 / s0;
    } else {
        double invx = 2.0 / x, f = invx, C = f, D = 0.0;
        for (int k = 1; k <= 2000; ++k) {
            double bk = (double)(k + 1) * invx;
            D = 1.0 / (bk + D);
            C = bk + 1.0 / C;
            double del = C * D;
            f *= del;
            if (fabs(del - 1.0) < 1e-16) break;
        }
        return 1.0 / f;
    }
}

static inline double wrap_pi(double a) {
    a = fmod(a + M_PI, 2.0 * M_PI);
    if (a < 0.0) a += 2.0 * M_PI;
    return a - M_PI;
}

/* Single exact conditional slice-sampling transition for von Mises exp(A cos(th - phi)) */
static inline double slice_update_angle(double cur_th, double hx, double hy, double u1, double u2) {
    double A = hypot(hx, hy);
    if (A < 1e-14) return (2.0 * u2 - 1.0) * M_PI;
    double phi = atan2(hy, hx);
    double d = wrap_pi(cur_th - phi);
    double cmin = cos(d) + log(u1) / A;
    double amax = (cmin <= -1.0) ? M_PI : ((cmin >= 1.0) ? 0.0 : acos(cmin));
    return wrap_pi(phi + (2.0 * u2 - 1.0) * amax);
}

static inline void local_field_cs(int L, int x, int y, int z,
                                  const double *cs, const double *sn, const double *K, double beta,
                                  double *hx_out, double *hy_out) {
    int s = (x * L + y) * L + z;
    int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
    int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
    int s_xp = (xp * L + y) * L + z, s_xm = (xm * L + y) * L + z;
    int s_yp = (x * L + yp) * L + z, s_ym = (x * L + ym) * L + z;
    int s_zp = (x * L + y) * L + zp, s_zm = (x * L + y) * L + zm;
    double k_xp = K[3 * s + 0], k_xm = K[3 * s_xm + 0];
    double k_yp = K[3 * s + 1], k_ym = K[3 * s_ym + 1];
    double k_zp = K[3 * s + 2], k_zm = K[3 * s_zm + 2];
    *hx_out = beta * (k_xp * cs[s_xp] + k_xm * cs[s_xm]
                    + k_yp * cs[s_yp] + k_ym * cs[s_ym]
                    + k_zp * cs[s_zp] + k_zm * cs[s_zm]);
    *hy_out = beta * (k_xp * sn[s_xp] + k_xm * sn[s_xm]
                    + k_yp * sn[s_yp] + k_ym * sn[s_ym]
                    + k_zp * sn[s_zp] + k_zm * sn[s_zm]);
}

static void mc_sweep_single(int L, double *th, double *cs, double *sn, const double *K, double beta,
                            int n_or, uint32_t k0, uint32_t k1, uint32_t sweep_id) {
    uint32_t rnd[4];
    for (int par = 0; par < 2; ++par) {
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = (x + y + par) & 1; z < L; z += 2) {
                    int s = (x * L + y) * L + z;
                    double hx, hy;
                    local_field_cs(L, x, y, z, cs, sn, K, beta, &hx, &hy);
                    philox4x32_10((uint32_t)s, sweep_id, (uint32_t)par, 0u, k0, k1, rnd);
                    double nt = slice_update_angle(th[s], hx, hy, u01_open(rnd[0]), u01_open(rnd[1]));
                    th[s] = nt; cs[s] = cos(nt); sn[s] = sin(nt);
                }
    }
    for (int r = 0; r < n_or; ++r) {
        for (int par = 0; par < 2; ++par) {
            for (int x = 0; x < L; ++x)
                for (int y = 0; y < L; ++y)
                    for (int z = (x + y + par) & 1; z < L; z += 2) {
                        int s = (x * L + y) * L + z;
                        double hx, hy;
                        local_field_cs(L, x, y, z, cs, sn, K, beta, &hx, &hy);
                        double h2 = hx * hx + hy * hy;
                        if (h2 > 1e-28) {
                            /* Exact algebraic reflection across h without trig:
                               cos(2 phi - th) = ((hx^2 - hy^2)*c + 2*hx*hy*s) / h2 */
                            double inv_h2 = 1.0 / h2;
                            double c2p = (hx * hx - hy * hy) * inv_h2;
                            double s2p = (2.0 * hx * hy) * inv_h2;
                            double nc = c2p * cs[s] + s2p * sn[s];
                            double ns = s2p * cs[s] - c2p * sn[s];
                            cs[s] = nc; sn[s] = ns;
                            th[s] = atan2(ns, nc);
                        }
                    }
        }
    }
}

static void mc_sweep_coupled(int L, double *th_ref, double *c_ref, double *s_ref,
                             double *th_pert, double *c_pert, double *s_pert,
                             double K_inf, const double *K_pert, double beta,
                             int n_or, uint32_t k0, uint32_t k1, uint32_t sweep_id) {
    uint32_t rnd[4];
    double bK = beta * K_inf;
    for (int par = 0; par < 2; ++par) {
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                for (int z = (x + y + par) & 1; z < L; z += 2) {
                    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                    int s = (x * L + y) * L + z;
                    int s_xp = (xp * L + y) * L + z, s_xm = (xm * L + y) * L + z;
                    int s_yp = (x * L + yp) * L + z, s_ym = (x * L + ym) * L + z;
                    int s_zp = (x * L + y) * L + zp, s_zm = (x * L + y) * L + zm;
                    double hx_r = bK * (c_ref[s_xp] + c_ref[s_xm] + c_ref[s_yp]
                                      + c_ref[s_ym] + c_ref[s_zp] + c_ref[s_zm]);
                    double hy_r = bK * (s_ref[s_xp] + s_ref[s_xm] + s_ref[s_yp]
                                      + s_ref[s_ym] + s_ref[s_zp] + s_ref[s_zm]);
                    double hx_p, hy_p;
                    local_field_cs(L, x, y, z, c_pert, s_pert, K_pert, beta, &hx_p, &hy_p);
                    philox4x32_10((uint32_t)s, sweep_id, (uint32_t)par, 0u, k0, k1, rnd);
                    double u1 = u01_open(rnd[0]), u2 = u01_open(rnd[1]);
                    double ntr = slice_update_angle(th_ref[s],  hx_r, hy_r, u1, u2);
                    double ntp = slice_update_angle(th_pert[s], hx_p, hy_p, u1, u2);
                    th_ref[s]  = ntr; c_ref[s]  = cos(ntr); s_ref[s]  = sin(ntr);
                    th_pert[s] = ntp; c_pert[s] = cos(ntp); s_pert[s] = sin(ntp);
                }
            }
        }
    }
    for (int r = 0; r < n_or; ++r) {
        for (int par = 0; par < 2; ++par) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                    for (int z = (x + y + par) & 1; z < L; z += 2) {
                        int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                        int s = (x * L + y) * L + z;
                        int s_xp = (xp * L + y) * L + z, s_xm = (xm * L + y) * L + z;
                        int s_yp = (x * L + yp) * L + z, s_ym = (x * L + ym) * L + z;
                        int s_zp = (x * L + y) * L + zp, s_zm = (x * L + y) * L + zm;
                        double hx_r = c_ref[s_xp] + c_ref[s_xm] + c_ref[s_yp]
                                    + c_ref[s_ym] + c_ref[s_zp] + c_ref[s_zm];
                        double hy_r = s_ref[s_xp] + s_ref[s_xm] + s_ref[s_yp]
                                    + s_ref[s_ym] + s_ref[s_zp] + s_ref[s_zm];
                        double h2_r = hx_r * hx_r + hy_r * hy_r;
                        if (h2_r > 1e-28) {
                            double inv_h2 = 1.0 / h2_r;
                            double c2p = (hx_r * hx_r - hy_r * hy_r) * inv_h2;
                            double s2p = (2.0 * hx_r * hy_r) * inv_h2;
                            double nc = c2p * c_ref[s] + s2p * s_ref[s];
                            double ns = s2p * c_ref[s] - c2p * s_ref[s];
                            c_ref[s] = nc; s_ref[s] = ns;
                            if (r == n_or - 1) th_ref[s] = atan2(ns, nc);
                        }
                        double hx_p, hy_p;
                        local_field_cs(L, x, y, z, c_pert, s_pert, K_pert, beta, &hx_p, &hy_p);
                        double h2_p = hx_p * hx_p + hy_p * hy_p;
                        if (h2_p > 1e-28) {
                            double inv_h2 = 1.0 / h2_p;
                            double c2p = (hx_p * hx_p - hy_p * hy_p) * inv_h2;
                            double s2p = (2.0 * hx_p * hy_p) * inv_h2;
                            double nc = c2p * c_pert[s] + s2p * s_pert[s];
                            double ns = s2p * c_pert[s] - c2p * s_pert[s];
                            c_pert[s] = nc; s_pert[s] = ns;
                            if (r == n_or - 1) th_pert[s] = atan2(ns, nc);
                        }
                    }
                }
            }
        }
    }
}

double test_slice_single_spin(double A, int n_therm, int n_meas, uint32_t k0, uint32_t k1) {
    double th = 0.0;
    uint32_t rnd[4];
    for (int i = 0; i < n_therm; ++i) {
        philox4x32_10((uint32_t)i, 0u, 0u, 0u, k0, k1, rnd);
        th = slice_update_angle(th, A, 0.0, u01_open(rnd[0]), u01_open(rnd[1]));
    }
    double sum_c = 0.0;
    for (int i = 0; i < n_meas; ++i) {
        philox4x32_10((uint32_t)(n_therm + i), 1u, 0u, 0u, k0, k1, rnd);
        th = slice_update_angle(th, A, 0.0, u01_open(rnd[0]), u01_open(rnd[1]));
        sum_c += cos(th);
    }
    return sum_c / (double)n_meas;
}

int run_uniform_xy_calib(int L, double t_val, int n_therm, int n_meas, int stride, int n_or,
                         uint32_t k0, uint32_t k1,
                         double *c_mean_out, double *cp_out, double *var_single_out) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *th = (double *)calloc((size_t)Ns, sizeof(double));
    double *cs = (double *)malloc((size_t)Ns * sizeof(double));
    double *sn = (double *)calloc((size_t)Ns, sizeof(double));
    double *K  = (double *)malloc((size_t)Nb * sizeof(double));
    for (int s = 0; s < Ns; ++s) cs[s] = 1.0;
    for (int e = 0; e < Nb; ++e) K[e] = 1.0;
    uint32_t sw = 0;
    for (int i = 0; i < n_therm; ++i) mc_sweep_single(L, th, cs, sn, K, t_val, n_or, k0, k1, sw++);
    double sum_E = 0.0, sum_E2 = 0.0, sum_e2 = 0.0;
    for (int m = 0; m < n_meas; ++m) {
        for (int st = 0; st < stride; ++st) mc_sweep_single(L, th, cs, sn, K, t_val, n_or, k0, k1, sw++);
        double E_tot = 0.0;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1;
                for (int z = 0; z < L; ++z) {
                    int zp = (z + 1 == L) ? 0 : z + 1;
                    int s = (x * L + y) * L + z;
                    double c0 = cs[s], s0 = sn[s];
                    int sx = (xp * L + y) * L + z, sy = (x * L + yp) * L + z, sz = (x * L + y) * L + zp;
                    double ex = cs[sx] * c0 + sn[sx] * s0;
                    double ey = cs[sy] * c0 + sn[sy] * s0;
                    double ez = cs[sz] * c0 + sn[sz] * s0;
                    E_tot += ex + ey + ez;
                    sum_e2 += ex * ex + ey * ey + ez * ez;
                }
            }
        }
        sum_E += E_tot;
        sum_E2 += E_tot * E_tot;
    }
    double mean_E = sum_E / (double)n_meas;
    double c_mean = mean_E / (double)Nb;
    double var_E = (sum_E2 / (double)n_meas) - mean_E * mean_E;
    if (n_meas > 1) var_E *= (double)n_meas / (double)(n_meas - 1);
    *c_mean_out = c_mean;
    *cp_out = var_E / (double)Nb;
    *var_single_out = (sum_e2 / ((double)n_meas * (double)Nb)) - c_mean * c_mean;
    free(th); free(cs); free(sn); free(K);
    return 0;
}

/* Paired-CRN 3D living CliffordCLR simulation (Channel A, r = 6: dK/dt = eta*(c_used*R(K) - K/3)) */
int run_living_3d_sim(int L, double beta, double K_inf, double c_inf,
                      const double *src_mask, const double *init_K_in,
                      int n_therm0, int n_epochs, int n_discard,
                      int sweeps_per_ep, int n_or, double eta_dt,
                      uint32_t k0, uint32_t k1,
                      double *K_mean_out, double *K_early_out, double *K_late_out,
                      double *K_final_out, double *min_K_out, double *max_step_out,
                      double *tail_meanK_series_out) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_ref   = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_ref   = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_pert  = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_pert  = (double *)calloc((size_t)Ns, sizeof(double));
    double *K_pert  = (double *)malloc((size_t)Nb * sizeof(double));
    double *dE_acc  = (double *)malloc((size_t)Nb * sizeof(double));
    double *K_sum   = (double *)calloc((size_t)Nb, sizeof(double));
    double *K_e_sum = (double *)calloc((size_t)Nb, sizeof(double));
    double *K_l_sum = (double *)calloc((size_t)Nb, sizeof(double));
    for (int s = 0; s < Ns; ++s) { c_ref[s] = 1.0; c_pert[s] = 1.0; }
    for (int e = 0; e < Nb; ++e) K_pert[e] = init_K_in ? init_K_in[e] : K_inf;

    uint32_t sw = 0;
    for (int i = 0; i < n_therm0; ++i)
        mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert, K_inf, K_pert, beta, n_or, k0, k1, sw++);

    double min_K_tail = 1e30, max_step_tail = 0.0;
    int n_tail = n_epochs - n_discard;
    int half_tail = n_tail / 2;
    int n_acc = 0, n_e = 0, n_l = 0;
    const double inv_sw = 1.0 / (double)sweeps_per_ep;
    const double dt_sub = eta_dt / 8.0;

    for (int ep = 0; ep < n_epochs; ++ep) {
        memset(dE_acc, 0, (size_t)Nb * sizeof(double));
        for (int isw = 0; isw < sweeps_per_ep; ++isw) {
            mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert, K_inf, K_pert, beta, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sx = (xp * L + y) * L + z, sy = (x * L + yp) * L + z, sz = (x * L + y) * L + zp;
                        double cp = c_pert[s], sp = s_pert[s], cr = c_ref[s], sr = s_ref[s];
                        dE_acc[3 * s + 0] += (c_pert[sx]*cp + s_pert[sx]*sp) - (c_ref[sx]*cr + s_ref[sx]*sr);
                        dE_acc[3 * s + 1] += (c_pert[sy]*cp + s_pert[sy]*sp) - (c_ref[sy]*cr + s_ref[sy]*sr);
                        dE_acc[3 * s + 2] += (c_pert[sz]*cp + s_pert[sz]*sp) - (c_ref[sz]*cr + s_ref[sz]*sr);
                    }
                }
            }
        }
        double ep_max_step = 0.0, ep_sum_K = 0.0, ep_min_K = 1e30;
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_inf + dE_acc[e] * inv_sw - src_mask[e];
            double k_old = K_pert[e], k = k_old;
            for (int sub = 0; sub < 8; ++sub) {
                if (k <= 1e-12) { k = 0.0; break; }
                k += dt_sub * (c_used * bessel_R_U1(k) - k / 3.0);
                if (k < 0.0) k = 0.0;
            }
            K_pert[e] = k;
            double stp = fabs(k - k_old);
            if (stp > ep_max_step) ep_max_step = stp;
            if (k < ep_min_K) ep_min_K = k;
            ep_sum_K += k;
        }
        if (ep >= n_discard) {
            int it = ep - n_discard;
            if (ep_min_K < min_K_tail) min_K_tail = ep_min_K;
            if (ep_max_step > max_step_tail) max_step_tail = ep_max_step;
            if (tail_meanK_series_out) tail_meanK_series_out[it] = ep_sum_K / (double)Nb;
            for (int e = 0; e < Nb; ++e) {
                K_sum[e] += K_pert[e];
                if (it < half_tail) K_e_sum[e] += K_pert[e];
                else K_l_sum[e] += K_pert[e];
            }
            n_acc++;
            if (it < half_tail) n_e++; else n_l++;
        }
    }
    for (int e = 0; e < Nb; ++e) {
        K_mean_out[e] = K_sum[e] / (double)n_acc;
        if (K_early_out) K_early_out[e] = K_e_sum[e] / (double)n_e;
        if (K_late_out)  K_late_out[e]  = K_l_sum[e] / (double)n_l;
        if (K_final_out) K_final_out[e] = K_pert[e];
    }
    *min_K_out = min_K_tail;
    *max_step_out = max_step_tail;
    free(th_ref); free(c_ref); free(s_ref); free(th_pert); free(c_pert); free(s_pert);
    free(K_pert); free(dE_acc); free(K_sum); free(K_e_sum); free(K_l_sum);
    return 0;
}

/* Exact 48-element cubic O_h symmetry projection of a bond field on periodic L^3 */
void project_oh_3d(int L, const double *in_field, double *out_field) {
    int Nb = 3 * L * L * L;
    memset(out_field, 0, (size_t)Nb * sizeof(double));
    const int perms[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            for (int z = 0; z < L; ++z) {
                int s = (x * L + y) * L + z;
                for (int d = 0; d < 3; ++d) {
                    int p1[3] = {x, y, z};
                    int p2[3] = {x, y, z};
                    p2[d] = (p2[d] + 1 == L) ? 0 : p2[d] + 1;
                    double acc = 0.0;
                    for (int ip = 0; ip < 6; ++ip) {
                        for (int sx = -1; sx <= 1; sx += 2) {
                            for (int sy = -1; sy <= 1; sy += 2) {
                                for (int sz = -1; sz <= 1; sz += 2) {
                                    int sgn[3] = {sx, sy, sz};
                                    int q1[3], q2[3];
                                    for (int a = 0; a < 3; ++a) {
                                        int c1 = sgn[a] * p1[perms[ip][a]];
                                        int c2 = sgn[a] * p2[perms[ip][a]];
                                        q1[a] = ((c1 % L) + L) % L;
                                        q2[a] = ((c2 % L) + L) % L;
                                    }
                                    int nd = 0;
                                    for (int a = 0; a < 3; ++a) if (q1[a] != q2[a]) nd = a;
                                    int bq[3] = {q1[0], q1[1], q1[2]};
                                    int diff = (q2[nd] - q1[nd] + L) % L;
                                    if (diff == L - 1) bq[nd] = q2[nd];
                                    int bs = (bq[0] * L + bq[1]) * L + bq[2];
                                    acc += in_field[3 * bs + nd];
                                }
                            }
                        }
                    }
                    out_field[3 * s + d] = acc / 48.0;
                }
            }
        }
    }
}

/* ============================================================================
 * 2. Exact Linear Embedding B (24^3 -> probe box) & Exact Mathematical Adjoint B^T
 * ============================================================================ */

static inline double radial_taper(double r, double R_cut) {
    if (r <= R_cut - 1.0) return 1.0;
    if (r >= R_cut) return 0.0;
    return 0.5 * (1.0 + cos(M_PI * (r - (R_cut - 1.0))));
}

/* k_probe = 1 + B(K_L - K_inf) where B_{p,e} = taper(r_p) / K_inf on r_p < R_cut.
   For adjoint verification, apply_B_delta computes out_probe = B(delta_K_L) directly. */
void apply_B_delta(int L, int Nx, int Ny, int Nz, double K_inf, double R_cut,
                   const double *dK_L, double *dKx, double *dKy, double *dKz) {
    int sy = Nz, sx = Ny * Nz, Ntot = Nx * sx;
    memset(dKx, 0, (size_t)Ntot * sizeof(double));
    memset(dKy, 0, (size_t)Ntot * sizeof(double));
    memset(dKz, 0, (size_t)Ntot * sizeof(double));
    int x0 = Nx / 2, y0 = Ny / 2, z0 = Nz / 2;
    int rm = (int)ceil(R_cut) + 1;
    double inv_K = 1.0 / K_inf;
    for (int rx = -rm; rx <= rm; ++rx) {
        int ix = ((x0 + rx) % Nx + Nx) % Nx;
        int lx = ((rx % L) + L) % L;
        for (int ry = -rm; ry <= rm; ++ry) {
            int iy = ((y0 + ry) % Ny + Ny) % Ny;
            int ly = ((ry % L) + L) % L;
            for (int rz = -rm; rz <= rm; ++rz) {
                int iz = ((z0 + rz) % Nz + Nz) % Nz;
                int lz = ((rz % L) + L) % L;
                int ip = (ix * Ny + iy) * Nz + iz;
                int ls = (lx * L + ly) * L + lz;
                double r0 = sqrt((rx + 0.5)*(rx + 0.5) + (double)(ry*ry + rz*rz));
                if (r0 < R_cut) dKx[ip] = radial_taper(r0, R_cut) * inv_K * dK_L[3 * ls + 0];
                double r1 = sqrt((double)(rx*rx) + (ry + 0.5)*(ry + 0.5) + (double)(rz*rz));
                if (r1 < R_cut) dKy[ip] = radial_taper(r1, R_cut) * inv_K * dK_L[3 * ls + 1];
                double r2 = sqrt((double)(rx*rx + ry*ry) + (rz + 0.5)*(rz + 0.5));
                if (r2 < R_cut) dKz[ip] = radial_taper(r2, R_cut) * inv_K * dK_L[3 * ls + 2];
            }
        }
    }
}

/* Exact mathematical adjoint: out_L = B^T (gx, gy, gz) */
void apply_BT_grad(int L, int Nx, int Ny, int Nz, double K_inf, double R_cut,
                   const double *gx, const double *gy, const double *gz, double *out_L) {
    int Nb = 3 * L * L * L;
    memset(out_L, 0, (size_t)Nb * sizeof(double));
    int x0 = Nx / 2, y0 = Ny / 2, z0 = Nz / 2;
    int rm = (int)ceil(R_cut) + 1;
    double inv_K = 1.0 / K_inf;
    for (int rx = -rm; rx <= rm; ++rx) {
        int ix = ((x0 + rx) % Nx + Nx) % Nx;
        int lx = ((rx % L) + L) % L;
        for (int ry = -rm; ry <= rm; ++ry) {
            int iy = ((y0 + ry) % Ny + Ny) % Ny;
            int ly = ((ry % L) + L) % L;
            for (int rz = -rm; rz <= rm; ++rz) {
                int iz = ((z0 + rz) % Nz + Nz) % Nz;
                int lz = ((rz % L) + L) % L;
                int ip = (ix * Ny + iy) * Nz + iz;
                int ls = (lx * L + ly) * L + lz;
                double r0 = sqrt((rx + 0.5)*(rx + 0.5) + (double)(ry*ry + rz*rz));
                if (r0 < R_cut) out_L[3 * ls + 0] += radial_taper(r0, R_cut) * inv_K * gx[ip];
                double r1 = sqrt((double)(rx*rx) + (ry + 0.5)*(ry + 0.5) + (double)(rz*rz));
                if (r1 < R_cut) out_L[3 * ls + 1] += radial_taper(r1, R_cut) * inv_K * gy[ip];
                double r2 = sqrt((double)(rx*rx + ry*ry) + (rz + 0.5)*(rz + 0.5));
                if (r2 < R_cut) out_L[3 * ls + 2] += radial_taper(r2, R_cut) * inv_K * gz[ip];
            }
        }
    }
}

/* ============================================================================
 * 3. Exact Two-Sheet Reduced Nonlinear Periodic Verlet (Flying, Free-Fall, Clock)
 * ============================================================================ */

void run_periodic_probe(
    int Nx, int Ny, int Nz,
    const double *th0, const double *p0,
    const double *Kx, const double *Ky, const double *Kz, const double *R_site,
    int has_rung, double t0, double dt, int n_steps, int linear_mode,
    const int *planes, int y0_center,
    double *S_tot, double *ST, double *SY,
    double *H0_out, double *Hend_out, double *max_drift_out, double *max_hmod_drift_out,
    double *Px_0_out, double *Px_end_out,
    double *Py_0_out, double *Py_end_out,
    double *Fbond_y_out, double *Frung_y_out,
    double *y_centroid_0, double *y_centroid_end,
    const double *G_mask, double *proj_q_out, double *proj_p_out
) {
    int sy = Nz, sx = Ny * Nz, Ntot = Nx * sx;
    double *th = (double *)malloc((size_t)Ntot * sizeof(double));
    double *p  = (double *)malloc((size_t)Ntot * sizeof(double));
    double *f  = (double *)malloc((size_t)Ntot * sizeof(double));
    memcpy(th, th0, (size_t)Ntot * sizeof(double));
    memcpy(p,  p0,  (size_t)Ntot * sizeof(double));

    const double is2 = 0.70710678118654752440;
    const double s2  = 1.41421356237309504880;
    #define IDX(x,y,z) ((x)*sx + (y)*sy + (z))

    /* Exact two-sheet reduced force:
       V_bond(e) = 2 * K_e * (1 - cos((th_j - th_i) / sqrt(2)))
       V_rung(i) = 0.5 * R_i * (1 - cos(sqrt(2) * th_i)) */
    #define COMPUTE_FORCE() do { \
        memset(f, 0, (size_t)Ntot * sizeof(double)); \
        for (int x = 0; x < Nx; ++x) { \
            int xp = (x + 1 == Nx) ? 0 : x + 1; \
            for (int y = 0; y < Ny; ++y) { \
                int yp = (y + 1 == Ny) ? 0 : y + 1; \
                for (int z = 0; z < Nz; ++z) { \
                    int zp = (z + 1 == Nz) ? 0 : z + 1; \
                    int i = IDX(x,y,z), ix = IDX(xp,y,z), iy = IDX(x,yp,z), iz = IDX(x,y,zp); \
                    double tc = th[i]; \
                    double dx = th[ix] - tc, dy = th[iy] - tc, dz = th[iz] - tc; \
                    double fx = linear_mode ? (Kx[i]*dx) : (s2*Kx[i]*sin(is2*dx)); \
                    double fy = linear_mode ? (Ky[i]*dy) : (s2*Ky[i]*sin(is2*dy)); \
                    double fz = linear_mode ? (Kz[i]*dz) : (s2*Kz[i]*sin(is2*dz)); \
                    f[i]  += fx + fy + fz; \
                    f[ix] -= fx; f[iy] -= fy; f[iz] -= fz; \
                    if (has_rung) f[i] -= linear_mode ? (R_site[i]*tc) : (R_site[i]*is2*sin(s2*tc)); \
                } \
            } \
        } \
    } while(0)

    #define COMPUTE_OBS(Hv, Yv, Pxv, Pyv) do { \
        double hh = 0.0, ys = 0.0, px = 0.0, py = 0.0; \
        for (int x = 0; x < Nx; ++x) { \
            int xp = (x + 1 == Nx) ? 0 : x + 1, xm = (x == 0) ? Nx - 1 : x - 1; \
            for (int y = 0; y < Ny; ++y) { \
                int yp = (y + 1 == Ny) ? 0 : y + 1, ym = (y == 0) ? Ny - 1 : y - 1; \
                int dr = y - y0_center; \
                if (dr > Ny / 2) dr -= Ny; \
                if (dr < -Ny / 2) dr += Ny; \
                for (int z = 0; z < Nz; ++z) { \
                    int zp = (z + 1 == Nz) ? 0 : z + 1, zm = (z == 0) ? Nz - 1 : z - 1; \
                    int i = IDX(x,y,z); \
                    double tc = th[i], pc = p[i]; \
                    double dxp = th[IDX(xp,y,z)] - tc, dxm = th[IDX(xm,y,z)] - tc; \
                    double dyp = th[IDX(x,yp,z)] - tc, dym = th[IDX(x,ym,z)] - tc; \
                    double dzp = th[IDX(x,y,zp)] - tc, dzm = th[IDX(x,y,zm)] - tc; \
                    double el = 0.5 * pc * pc; \
                    if (linear_mode) { \
                        el += 0.25*(Kx[i]*dxp*dxp + Kx[IDX(xm,y,z)]*dxm*dxm \
                                  + Ky[i]*dyp*dyp + Ky[IDX(x,ym,z)]*dym*dym \
                                  + Kz[i]*dzp*dzp + Kz[IDX(x,y,zm)]*dzm*dzm); \
                        if (has_rung) el += 0.5 * R_site[i] * tc * tc; \
                    } else { \
                        el += (Kx[i]*one_minus_cos(is2*dxp) + Kx[IDX(xm,y,z)]*one_minus_cos(is2*dxm) \
                             + Ky[i]*one_minus_cos(is2*dyp) + Ky[IDX(x,ym,z)]*one_minus_cos(is2*dym) \
                             + Kz[i]*one_minus_cos(is2*dzp) + Kz[IDX(x,y,zm)]*one_minus_cos(is2*dzm)); \
                        if (has_rung) el += 0.5 * R_site[i] * one_minus_cos(s2*tc); \
                    } \
                    hh += el; ys += el * (double)dr; \
                    px -= pc * 0.5 * (th[IDX(xp,y,z)] - th[IDX(xm,y,z)]); \
                    py -= pc * 0.5 * (th[IDX(x,yp,z)] - th[IDX(x,ym,z)]); \
                } \
            } \
        } \
        (Hv) = hh; (Yv) = (hh > 0.0) ? (ys / hh) : 0.0; (Pxv) = px; (Pyv) = py; \
    } while(0)

    /* Precompute exact list of nonzero-gradient sites for Ehrenfest force accumulation (bit-identical & ~20x faster) */
    int *eh_idx = NULL;
    int n_eh = 0;
    if (Fbond_y_out != NULL) {
        eh_idx = (int *)malloc((size_t)Ntot * sizeof(int));
        for (int x = 0; x < Nx; ++x)
            for (int y = 0; y < Ny; ++y) {
                int yp = (y + 1 == Ny) ? 0 : y + 1;
                for (int z = 0; z < Nz; ++z) {
                    int i = IDX(x,y,z), iyp = IDX(x,yp,z);
                    if (Kx[iyp] != Kx[i] || Ky[iyp] != Ky[i] || Kz[iyp] != Kz[i] || (has_rung && R_site[iyp] != R_site[i])) {
                        eh_idx[n_eh++] = i;
                    }
                }
            }
    }

    #define EHRENFEST_ACCUM(w_f) do { \
        double fb_s = 0.0, fr_s = 0.0; \
        for (int k_eh = 0; k_eh < n_eh; ++k_eh) { \
            int i = eh_idx[k_eh]; \
            int x = i / sx; \
            int rem = i - x * sx; \
            int y = rem / sy; \
            int z = rem - y * sy; \
            int xp = (x + 1 == Nx) ? 0 : x + 1; \
            int yp = (y + 1 == Ny) ? 0 : y + 1; \
            int ypp = (yp + 1 == Ny) ? 0 : yp + 1; \
            int zp = (z + 1 == Nz) ? 0 : z + 1; \
            int iyp = IDX(x,yp,z); \
            double dx0 = th[IDX(xp,y,z)] - th[i], dx1 = th[IDX(xp,yp,z)] - th[iyp]; \
            fb_s -= 0.5 * (Kx[iyp] - Kx[i]) * dx0 * dx1; \
            double dz0 = th[IDX(x,y,zp)] - th[i], dz1 = th[IDX(x,yp,zp)] - th[iyp]; \
            fb_s -= 0.5 * (Kz[iyp] - Kz[i]) * dz0 * dz1; \
            double dy0 = th[iyp] - th[i], dy1 = th[IDX(x,ypp,z)] - th[iyp]; \
            fb_s -= 0.5 * (Ky[iyp] - Ky[i]) * dy0 * dy1; \
            if (has_rung) fr_s -= 0.5 * (R_site[iyp] - R_site[i]) * th[i] * th[iyp]; \
        } \
        fb_y += (w_f) * fb_s; fr_y += (w_f) * fr_s; \
    } while(0)

    if (planes) { for (int k = 0; k < 3; ++k) S_tot[k] = ST[k] = SY[k] = 0.0; }
    double H0 = 0.0, Y0 = 0.0, Px0 = 0.0, Py0 = 0.0, Hend = 0.0, max_drift = 0.0, max_hmod_drift = 0.0;
    COMPUTE_OBS(H0, Y0, Px0, Py0);
    COMPUTE_FORCE();
    double f2_0 = 0.0;
    for (int i = 0; i < Ntot; ++i) f2_0 += f[i] * f[i];
    double Hmod0 = H0 - 0.125 * dt * dt * f2_0;
    if (H0_out) *H0_out = H0;
    if (y_centroid_0) *y_centroid_0 = Y0;
    if (Px_0_out) *Px_0_out = Px0;
    if (Py_0_out) *Py_0_out = Py0;

    double fb_y = 0.0, fr_y = 0.0;
    int do_ehren = (Fbond_y_out != NULL);

    for (int st = 0; st <= n_steps; ++st) {
        double t_cur = t0 + st * dt;
        if (G_mask && proj_q_out && proj_p_out) {
            double qv = 0.0, pv = 0.0;
            for (int i = 0; i < Ntot; ++i) { qv += G_mask[i] * th[i]; pv += G_mask[i] * p[i]; }
            proj_q_out[st] = qv; proj_p_out[st] = pv;
        }
        if (planes) {
            double w_trap = (st == 0 || st == n_steps) ? 0.5 * dt : dt;
            for (int pl = 0; pl < 3; ++pl) {
                int x = planes[pl], xp = (x + 1 == Nx) ? 0 : x + 1;
                double s_p = 0.0, sy_p = 0.0;
                for (int y = 0; y < Ny; ++y) {
                    int dr = y - y0_center;
                    if (dr > Ny / 2) dr -= Ny;
                    if (dr < -Ny / 2) dr += Ny;
                    for (int z = 0; z < Nz; ++z) {
                        int i = IDX(x,y,z), ip = IDX(xp,y,z);
                        double d = th[ip] - th[i];
                        double fx = linear_mode ? (Kx[i]*d) : (s2*Kx[i]*sin(is2*d));
                        double jx = -0.5 * (p[i] + p[ip]) * fx;
                        s_p += jx; sy_p += jx * (double)dr;
                    }
                }
                S_tot[pl] += w_trap * s_p;
                ST[pl]    += w_trap * t_cur * s_p;
                SY[pl]    += w_trap * sy_p;
            }
        }
        if (do_ehren) {
            double wf = (st == 0 || st == n_steps) ? 0.5 * dt : dt;
            EHRENFEST_ACCUM(wf);
        }
        if (st == n_steps) break;

        for (int i = 0; i < Ntot; ++i) { p[i] += 0.5 * dt * f[i]; th[i] += dt * p[i]; }
        COMPUTE_FORCE();
        for (int i = 0; i < Ntot; ++i) p[i] += 0.5 * dt * f[i];

        if ((st + 1) % 60 == 0 || st + 1 == n_steps) {
            double Hc = 0.0, Yc = 0.0, Pxc = 0.0, Pyc = 0.0;
            COMPUTE_OBS(Hc, Yc, Pxc, Pyc);
            double f2_c = 0.0;
            for (int i = 0; i < Ntot; ++i) f2_c += f[i] * f[i];
            double Hmodc = Hc - 0.125 * dt * dt * f2_c;
            double dr = fabs(Hc - H0) / fmax(H0, 1e-30);
            double drm = fabs(Hmodc - Hmod0) / fmax(fabs(Hmod0), 1e-30);
            if (dr > max_drift) max_drift = dr;
            if (drm > max_hmod_drift) max_hmod_drift = drm;
            if (st + 1 == n_steps) {
                Hend = Hc;
                if (y_centroid_end) *y_centroid_end = Yc;
                if (Px_end_out) *Px_end_out = Pxc;
                if (Py_end_out) *Py_end_out = Pyc;
            }
        }
    }
    if (Hend_out) *Hend_out = Hend;
    if (max_drift_out) *max_drift_out = max_drift;
    if (max_hmod_drift_out) *max_hmod_drift_out = max_hmod_drift;
    if (do_ehren) { *Fbond_y_out = fb_y; *Frung_y_out = fr_y; }
    if (eh_idx) free(eh_idx);
    free(th); free(p); free(f);
    #undef IDX
    #undef COMPUTE_FORCE
    #undef COMPUTE_OBS
    #undef EHRENFEST_ACCUM
}

/* Explicit full two-sheet (th+, th-) nonlinear Verlet to verify exact equivalence with reduced solver */
void run_periodic_two_sheet_explicit(
    int Nx, int Ny, int Nz,
    const double *thp0, const double *pp0, const double *thm0, const double *pm0,
    const double *Kx, const double *Ky, const double *Kz, const double *R_site,
    double dt, int n_steps,
    double *thp_out, double *thm_out, double *H0_out, double *Hend_out
) {
    int sy = Nz, sx = Ny * Nz, Ntot = Nx * sx;
    double *tp = (double *)malloc((size_t)Ntot * sizeof(double));
    double *pp = (double *)malloc((size_t)Ntot * sizeof(double));
    double *tm = (double *)malloc((size_t)Ntot * sizeof(double));
    double *pm = (double *)malloc((size_t)Ntot * sizeof(double));
    double *fp = (double *)malloc((size_t)Ntot * sizeof(double));
    double *fm = (double *)malloc((size_t)Ntot * sizeof(double));
    memcpy(tp, thp0, (size_t)Ntot * sizeof(double)); memcpy(pp, pp0, (size_t)Ntot * sizeof(double));
    memcpy(tm, thm0, (size_t)Ntot * sizeof(double)); memcpy(pm, pm0, (size_t)Ntot * sizeof(double));
    #define IDX(x,y,z) ((x)*sx + (y)*sy + (z))
    #define FORCE2() do { \
        memset(fp, 0, (size_t)Ntot * sizeof(double)); \
        memset(fm, 0, (size_t)Ntot * sizeof(double)); \
        for (int x = 0; x < Nx; ++x) { \
            int xp = (x + 1 == Nx) ? 0 : x + 1; \
            for (int y = 0; y < Ny; ++y) { \
                int yp = (y + 1 == Ny) ? 0 : y + 1; \
                for (int z = 0; z < Nz; ++z) { \
                    int zp = (z + 1 == Nz) ? 0 : z + 1; \
                    int i = IDX(x,y,z), ix = IDX(xp,y,z), iy = IDX(x,yp,z), iz = IDX(x,y,zp); \
                    double fpx = Kx[i]*sin(tp[ix]-tp[i]), fpy = Ky[i]*sin(tp[iy]-tp[i]), fpz = Kz[i]*sin(tp[iz]-tp[i]); \
                    double fmx = Kx[i]*sin(tm[ix]-tm[i]), fmy = Ky[i]*sin(tm[iy]-tm[i]), fmz = Kz[i]*sin(tm[iz]-tm[i]); \
                    fp[i] += fpx+fpy+fpz; fp[ix] -= fpx; fp[iy] -= fpy; fp[iz] -= fpz; \
                    fm[i] += fmx+fmy+fmz; fm[ix] -= fmx; fm[iy] -= fmy; fm[iz] -= fmz; \
                    double fr = 0.5 * R_site[i] * sin(tp[i] - tm[i]); \
                    fp[i] -= fr; fm[i] += fr; \
                } \
            } \
        } \
    } while(0)
    #define ENER2(Hv) do { \
        double hh = 0.0; \
        for (int x = 0; x < Nx; ++x) { \
            int xp = (x + 1 == Nx) ? 0 : x + 1; \
            for (int y = 0; y < Ny; ++y) { \
                int yp = (y + 1 == Ny) ? 0 : y + 1; \
                for (int z = 0; z < Nz; ++z) { \
                    int zp = (z + 1 == Nz) ? 0 : z + 1; \
                    int i = IDX(x,y,z), ix = IDX(xp,y,z), iy = IDX(x,yp,z), iz = IDX(x,y,zp); \
                    hh += 0.5*(pp[i]*pp[i] + pm[i]*pm[i]) \
                        + Kx[i]*(one_minus_cos(tp[ix]-tp[i]) + one_minus_cos(tm[ix]-tm[i])) \
                        + Ky[i]*(one_minus_cos(tp[iy]-tp[i]) + one_minus_cos(tm[iy]-tm[i])) \
                        + Kz[i]*(one_minus_cos(tp[iz]-tp[i]) + one_minus_cos(tm[iz]-tm[i])) \
                        + 0.5*R_site[i]*one_minus_cos(tp[i]-tm[i]); \
                } \
            } \
        } \
        (Hv) = hh; \
    } while(0)
    double H0 = 0.0, Hend = 0.0;
    ENER2(H0); *H0_out = H0;
    FORCE2();
    for (int st = 0; st < n_steps; ++st) {
        for (int i = 0; i < Ntot; ++i) {
            pp[i] += 0.5*dt*fp[i]; tp[i] += dt*pp[i];
            pm[i] += 0.5*dt*fm[i]; tm[i] += dt*pm[i];
        }
        FORCE2();
        for (int i = 0; i < Ntot; ++i) { pp[i] += 0.5*dt*fp[i]; pm[i] += 0.5*dt*fm[i]; }
    }
    ENER2(Hend); *Hend_out = Hend;
    memcpy(thp_out, tp, (size_t)Ntot * sizeof(double));
    memcpy(thm_out, tm, (size_t)Ntot * sizeof(double));
    free(tp); free(pp); free(tm); free(pm); free(fp); free(fm);
    #undef IDX
    #undef FORCE2
    #undef ENER2
}

/* ============================================================================
 * 4. Exact Discrete First-Order Born Forward Solver (gamma = 0 AND discrete gamma = 1)
 *    Solves ddot q0 + L0 q0 = 0 and ddot q1 + L0 q1 = -dL q0 simultaneously!
 *    Setting bond_scale = 1 + gamma, rung_scale = 1 yields exact finite-packet
 *    forward predictions for both scalar-lapse (gamma=0) and discrete GR (gamma=1).
 * ============================================================================ */

void run_periodic_born(
    int Nx, int Ny, int Nz,
    const double *th0, const double *p0,
    const double *dKx, const double *dKy, const double *dKz, const double *dM_site,
    double mu2, double bond_scale, double rung_scale,
    double t0, double dt, int n_steps,
    const int *planes, int y0_center,
    double *S0_out, double *ST0_out, double *SY0_out,
    double *dS_out, double *dST_out, double *dSY_out,
    double *H0_out, double *Px0_out, double *dPy_born_out
) {
    int sy = Nz, sx = Ny * Nz, Ntot = Nx * sx;
    double *q0 = (double *)malloc((size_t)Ntot * sizeof(double));
    double *p0v= (double *)malloc((size_t)Ntot * sizeof(double));
    double *f0 = (double *)malloc((size_t)Ntot * sizeof(double));
    double *q1 = (double *)calloc((size_t)Ntot, sizeof(double));
    double *p1v= (double *)calloc((size_t)Ntot, sizeof(double));
    double *f1 = (double *)malloc((size_t)Ntot * sizeof(double));
    memcpy(q0, th0, (size_t)Ntot * sizeof(double));
    memcpy(p0v, p0, (size_t)Ntot * sizeof(double));
    #define IDX(x,y,z) ((x)*sx + (y)*sy + (z))

    #define FORCE_BORN() do { \
        for (int x = 0; x < Nx; ++x) { \
            int xp = (x + 1 == Nx) ? 0 : x + 1, xm = (x == 0) ? Nx - 1 : x - 1; \
            for (int y = 0; y < Ny; ++y) { \
                int yp = (y + 1 == Ny) ? 0 : y + 1, ym = (y == 0) ? Ny - 1 : y - 1; \
                for (int z = 0; z < Nz; ++z) { \
                    int zp = (z + 1 == Nz) ? 0 : z + 1, zm = (z == 0) ? Nz - 1 : z - 1; \
                    int i = IDX(x,y,z); \
                    int ixp = IDX(xp,y,z), ixm = IDX(xm,y,z); \
                    int iyp = IDX(x,yp,z), iym = IDX(x,ym,z); \
                    int izp = IDX(x,y,zp), izm = IDX(x,y,zm); \
                    double c0 = q0[i], c1 = q1[i]; \
                    double dxp0 = q0[ixp] - c0, dxm0 = q0[ixm] - c0; \
                    double dyp0 = q0[iyp] - c0, dym0 = q0[iym] - c0; \
                    double dzp0 = q0[izp] - c0, dzm0 = q0[izm] - c0; \
                    f0[i] = (dxp0 + dxm0 + dyp0 + dym0 + dzp0 + dzm0) - mu2 * c0; \
                    double lap1 = (q1[ixp] + q1[ixm] + q1[iyp] + q1[iym] + q1[izp] + q1[izm] - 6.0 * c1) - mu2 * c1; \
                    double src = bond_scale * (dKx[i]*dxp0 + dKx[ixm]*dxm0 + dKy[i]*dyp0 + dKy[iym]*dym0 + dKz[i]*dzp0 + dKz[izm]*dzm0) \
                               - rung_scale * mu2 * dM_site[i] * c0; \
                    f1[i] = lap1 + src; \
                } \
            } \
        } \
    } while(0)

    for (int k = 0; k < 3; ++k) S0_out[k] = ST0_out[k] = SY0_out[k] = dS_out[k] = dST_out[k] = dSY_out[k] = 0.0;
    double H0 = 0.0, Px0 = 0.0;
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 == Nx) ? 0 : x + 1, xm = (x == 0) ? Nx - 1 : x - 1;
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 == Ny) ? 0 : y + 1, ym = (y == 0) ? Ny - 1 : y - 1;
            for (int z = 0; z < Nz; ++z) {
                int zp = (z + 1 == Nz) ? 0 : z + 1, zm = (z == 0) ? Nz - 1 : z - 1;
                int i = IDX(x,y,z);
                double c0 = q0[i], pv = p0v[i];
                double dx = q0[IDX(xp,y,z)]-c0, dy = q0[IDX(x,yp,z)]-c0, dz = q0[IDX(x,y,zp)]-c0;
                H0 += 0.5*pv*pv + 0.5*(dx*dx + dy*dy + dz*dz) + 0.5*mu2*c0*c0;
                Px0 -= pv * 0.5 * (q0[IDX(xp,y,z)] - q0[IDX(xm,y,z)]);
                (void)ym; (void)zm;
            }
        }
    }
    *H0_out = H0; *Px0_out = Px0;
    FORCE_BORN();

    for (int st = 0; st <= n_steps; ++st) {
        double t_cur = t0 + st * dt;
        double w_trap = (st == 0 || st == n_steps) ? 0.5 * dt : dt;
        for (int pl = 0; pl < 3; ++pl) {
            int x = planes[pl], xp = (x + 1 == Nx) ? 0 : x + 1;
            double s0 = 0.0, sy0 = 0.0, ds = 0.0, dsy = 0.0;
            for (int y = 0; y < Ny; ++y) {
                int dr = y - y0_center;
                if (dr > Ny / 2) dr -= Ny;
                if (dr < -Ny / 2) dr += Ny;
                for (int z = 0; z < Nz; ++z) {
                    int i = IDX(x,y,z), ip = IDX(xp,y,z);
                    double dq0 = q0[ip] - q0[i], dq1 = q1[ip] - q1[i];
                    double pm0 = 0.5 * (p0v[i] + p0v[ip]), pm1 = 0.5 * (p1v[i] + p1v[ip]);
                    double j0 = -pm0 * dq0;
                    double j1 = -pm1 * dq0 - pm0 * (dq1 + bond_scale * dKx[i] * dq0);
                    s0 += j0; sy0 += j0 * (double)dr;
                    ds += j1; dsy += j1 * (double)dr;
                }
            }
            S0_out[pl]  += w_trap * s0; ST0_out[pl] += w_trap * t_cur * s0; SY0_out[pl] += w_trap * sy0;
            dS_out[pl]  += w_trap * ds; dST_out[pl] += w_trap * t_cur * ds; dSY_out[pl] += w_trap * dsy;
        }
        if (st == n_steps) break;
        for (int i = 0; i < Ntot; ++i) {
            p0v[i] += 0.5*dt*f0[i]; q0[i] += dt*p0v[i];
            p1v[i] += 0.5*dt*f1[i]; q1[i] += dt*p1v[i];
        }
        FORCE_BORN();
        for (int i = 0; i < Ntot; ++i) {
            p0v[i] += 0.5*dt*f0[i];
            p1v[i] += 0.5*dt*f1[i];
        }
    }
    /* First-order Born transverse momentum impulse dPy = -sum (p1 * Dy q0 + p0 * Dy q1) */
    double dPy = 0.0;
    for (int x = 0; x < Nx; ++x)
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 == Ny) ? 0 : y + 1, ym = (y == 0) ? Ny - 1 : y - 1;
            for (int z = 0; z < Nz; ++z) {
                int i = IDX(x,y,z), iyp = IDX(x,yp,z), iym = IDX(x,ym,z);
                dPy -= p1v[i] * 0.5 * (q0[iyp] - q0[iym]) + p0v[i] * 0.5 * (q1[iyp] - q1[iym]);
            }
        }
    *dPy_born_out = dPy;
    free(q0); free(p0v); free(f0); free(q1); free(p1v); free(f1);
    #undef IDX
    #undef FORCE_BORN
}

/* ============================================================================
 * 5. Live Continuing dK/dt != 0 3D XY + CliffordCLR + Exact Adjoint B^T Backreaction
 * ============================================================================ */

int run_periodic_live_clr(
    int Nx, int Ny, int Nz,
    const double *th0, const double *p0,
    double mu2, int has_rung, int native_rung,
    int L, double beta, double K_inf, double c_inf,
    const double *K_init_L, const double *src_mask_L,
    double R_cut, double t0, double dt, int n_steps,
    int clr_stride, int pre_clr_epochs, int sweeps_per_ep, int n_or, double eta_dt,
    int feedback_on, uint32_t k0, uint32_t k1,
    const int *planes, int y0_center,
    double *S_tot, double *ST, double *SY,
    double *H0_out, double *Hend_out, double *W_signed_out, double *W_abs_out, double *jump_err_sum_out,
    double *Px0_out, double *Py0_out, double *Pye_out,
    double *min_K_out, double *max_dK_evol_out, double *rms_dK_evol_out,
    double *peak_fb_l2_out, double *K_final_L_out
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    int sy = Nz, sx = Ny * Nz, Ntot = Nx * sx;
    const double is2 = 0.70710678118654752440;
    const double s2  = 1.41421356237309504880;
    #define IDX(x,y,z) ((x)*sx + (y)*sy + (z))

    /* Allocate 3D XY + CLR arrays with cached (cos, sin) */
    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_ref   = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_ref   = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_pert  = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_pert  = (double *)calloc((size_t)Ns, sizeof(double));
    double *K_cur   = (double *)malloc((size_t)Nb * sizeof(double));
    double *K_start = (double *)malloc((size_t)Nb * sizeof(double));
    double *dE_acc  = (double *)malloc((size_t)Nb * sizeof(double));
    double *fb_L    = (double *)calloc((size_t)Nb, sizeof(double));
    for (int s = 0; s < Ns; ++s) { c_ref[s] = 1.0; c_pert[s] = 1.0; }
    memcpy(K_cur, K_init_L, (size_t)Nb * sizeof(double));

    uint32_t sw = 0;
    for (int i = 0; i < 60; ++i)
        mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert, K_inf, K_cur, beta, n_or, k0, k1, sw++);

    const double inv_sw = 1.0 / (double)sweeps_per_ep;
    const double dt_sub = eta_dt / 8.0;

    /* Pre-transit live CLR relaxation so spins & living K_e are in active motion at t = t0 */
    for (int ep = 0; ep < pre_clr_epochs; ++ep) {
        memset(dE_acc, 0, (size_t)Nb * sizeof(double));
        for (int isw = 0; isw < sweeps_per_ep; ++isw) {
            mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert, K_inf, K_cur, beta, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sx_i = (xp * L + y) * L + z, sy_i = (x * L + yp) * L + z, sz_i = (x * L + y) * L + zp;
                        double cp = c_pert[s], sp = s_pert[s], cr = c_ref[s], sr = s_ref[s];
                        dE_acc[3*s+0] += (c_pert[sx_i]*cp + s_pert[sx_i]*sp) - (c_ref[sx_i]*cr + s_ref[sx_i]*sr);
                        dE_acc[3*s+1] += (c_pert[sy_i]*cp + s_pert[sy_i]*sp) - (c_ref[sy_i]*cr + s_ref[sy_i]*sr);
                        dE_acc[3*s+2] += (c_pert[sz_i]*cp + s_pert[sz_i]*sp) - (c_ref[sz_i]*cr + s_ref[sz_i]*sr);
                    }
                }
            }
        }
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_inf + dE_acc[e] * inv_sw - src_mask_L[e];
            double k = K_cur[e];
            for (int sub = 0; sub < 8; ++sub) {
                if (k <= 1e-12) { k = 0.0; break; }
                k += dt_sub * (c_used * bessel_R_U1(k) - k / 3.0);
                if (k < 0.0) k = 0.0;
            }
            K_cur[e] = k;
        }
    }
    memcpy(K_start, K_cur, (size_t)Nb * sizeof(double));

    /* Allocate probe fields & embedded stiffness maps */
    double *th = (double *)malloc((size_t)Ntot * sizeof(double));
    double *p  = (double *)malloc((size_t)Ntot * sizeof(double));
    double *f  = (double *)malloc((size_t)Ntot * sizeof(double));
    double *Kx = (double *)malloc((size_t)Ntot * sizeof(double));
    double *Ky = (double *)malloc((size_t)Ntot * sizeof(double));
    double *Kz = (double *)malloc((size_t)Ntot * sizeof(double));
    double *Rs = (double *)malloc((size_t)Ntot * sizeof(double));
    memcpy(th, th0, (size_t)Ntot * sizeof(double));
    memcpy(p,  p0,  (size_t)Ntot * sizeof(double));
    for (int i = 0; i < Ntot; ++i) { Kx[i] = Ky[i] = Kz[i] = 1.0; Rs[i] = mu2; }

    int x0 = Nx / 2, y0 = Ny / 2, z0 = Nz / 2;
    int rm = (int)ceil(R_cut) + 1;
    double inv_K = 1.0 / K_inf;

    /* Helper macro to refresh (Kx, Ky, Kz, Rs) from K_cur via exact embedding B and return exact discrete work jump */
    #define EMBED_AND_WORK(w_jump_out) do { \
        double dH_step = 0.0; \
        for (int rx = -rm; rx <= rm; ++rx) { \
            int ix = ((x0 + rx) % Nx + Nx) % Nx, lx = ((rx % L) + L) % L; \
            for (int ry = -rm; ry <= rm; ++ry) { \
                int iy = ((y0 + ry) % Ny + Ny) % Ny, ly = ((ry % L) + L) % L; \
                for (int rz = -rm; rz <= rm; ++rz) { \
                    int iz = ((z0 + rz) % Nz + Nz) % Nz, lz = ((rz % L) + L) % L; \
                    int ip = IDX(ix, iy, iz), ls = (lx * L + ly) * L + lz; \
                    int ixp = IDX((ix+1==Nx)?0:ix+1, iy, iz); \
                    int iyp = IDX(ix, (iy+1==Ny)?0:iy+1, iz); \
                    int izp = IDX(ix, iy, (iz+1==Nz)?0:iz+1); \
                    double r0 = sqrt((rx+0.5)*(rx+0.5) + (double)(ry*ry + rz*rz)); \
                    if (r0 < R_cut) { \
                        double kn = 1.0 + radial_taper(r0, R_cut) * inv_K * (K_cur[3*ls+0] - K_inf); \
                        double dk = kn - Kx[ip]; \
                        if (dk != 0.0) { \
                            dH_step += dk * 2.0 * one_minus_cos(is2 * (th[ixp] - th[ip])); \
                            Kx[ip] = kn; \
                        } \
                    } \
                    double r1 = sqrt((double)(rx*rx) + (ry+0.5)*(ry+0.5) + (double)(rz*rz)); \
                    if (r1 < R_cut) { \
                        double kn = 1.0 + radial_taper(r1, R_cut) * inv_K * (K_cur[3*ls+1] - K_inf); \
                        double dk = kn - Ky[ip]; \
                        if (dk != 0.0) { \
                            dH_step += dk * 2.0 * one_minus_cos(is2 * (th[iyp] - th[ip])); \
                            Ky[ip] = kn; \
                        } \
                    } \
                    double r2 = sqrt((double)(rx*rx + ry*ry) + (rz+0.5)*(rz+0.5)); \
                    if (r2 < R_cut) { \
                        double kn = 1.0 + radial_taper(r2, R_cut) * inv_K * (K_cur[3*ls+2] - K_inf); \
                        double dk = kn - Kz[ip]; \
                        if (dk != 0.0) { \
                            dH_step += dk * 2.0 * one_minus_cos(is2 * (th[izp] - th[ip])); \
                            Kz[ip] = kn; \
                        } \
                    } \
                } \
            } \
        } \
        if (has_rung && native_rung) { \
            int rm2 = rm + 1; \
            for (int rx = -rm2; rx <= rm2; ++rx) { \
                int ix = ((x0 + rx) % Nx + Nx) % Nx, ixm = (ix == 0) ? Nx - 1 : ix - 1; \
                for (int ry = -rm2; ry <= rm2; ++ry) { \
                    int iy = ((y0 + ry) % Ny + Ny) % Ny, iym = (iy == 0) ? Ny - 1 : iy - 1; \
                    for (int rz = -rm2; rz <= rm2; ++rz) { \
                        int iz = ((z0 + rz) % Nz + Nz) % Nz, izm = (iz == 0) ? Nz - 1 : iz - 1; \
                        int ip = IDX(ix, iy, iz); \
                        double m_new = (Kx[ip] + Kx[IDX(ixm,iy,iz)] + Ky[ip] + Ky[IDX(ix,iym,iz)] + Kz[ip] + Kz[IDX(ix,iy,izm)]) / 6.0; \
                        double rn = mu2 * m_new; \
                        double dr = rn - Rs[ip]; \
                        if (dr != 0.0) { \
                            dH_step += 0.5 * dr * one_minus_cos(s2 * th[ip]); \
                            Rs[ip] = rn; \
                        } \
                    } \
                } \
            } \
        } \
        (w_jump_out) = dH_step; \
    } while(0)

    #define FORCE_LIVE() do { \
        memset(f, 0, (size_t)Ntot * sizeof(double)); \
        for (int x = 0; x < Nx; ++x) { \
            int xp = (x + 1 == Nx) ? 0 : x + 1; \
            for (int y = 0; y < Ny; ++y) { \
                int yp = (y + 1 == Ny) ? 0 : y + 1; \
                for (int z = 0; z < Nz; ++z) { \
                    int zp = (z + 1 == Nz) ? 0 : z + 1; \
                    int i = IDX(x,y,z), ix = IDX(xp,y,z), iy = IDX(x,yp,z), iz = IDX(x,y,zp); \
                    double tc = th[i]; \
                    double fx = s2*Kx[i]*sin(is2*(th[ix]-tc)), fy = s2*Ky[i]*sin(is2*(th[iy]-tc)), fz = s2*Kz[i]*sin(is2*(th[iz]-tc)); \
                    f[i] += fx + fy + fz; f[ix] -= fx; f[iy] -= fy; f[iz] -= fz; \
                    if (has_rung) f[i] -= Rs[i] * is2 * sin(s2 * tc); \
                } \
            } \
        } \
    } while(0)

    #define OBS_LIVE(Hv, Pxv, Pyv) do { \
        double hh = 0.0, px = 0.0, py = 0.0; \
        for (int x = 0; x < Nx; ++x) { \
            int xp = (x + 1 == Nx) ? 0 : x + 1, xm = (x == 0) ? Nx - 1 : x - 1; \
            for (int y = 0; y < Ny; ++y) { \
                int yp = (y + 1 == Ny) ? 0 : y + 1, ym = (y == 0) ? Ny - 1 : y - 1; \
                for (int z = 0; z < Nz; ++z) { \
                    int zp = (z + 1 == Nz) ? 0 : z + 1, zm = (z == 0) ? Nz - 1 : z - 1; \
                    int i = IDX(x,y,z); double tc = th[i], pc = p[i]; \
                    hh += 0.5*pc*pc + (Kx[i]*one_minus_cos(is2*(th[IDX(xp,y,z)]-tc)) + Kx[IDX(xm,y,z)]*one_minus_cos(is2*(th[IDX(xm,y,z)]-tc)) \
                                     + Ky[i]*one_minus_cos(is2*(th[IDX(x,yp,z)]-tc)) + Ky[IDX(x,ym,z)]*one_minus_cos(is2*(th[IDX(x,ym,z)]-tc)) \
                                     + Kz[i]*one_minus_cos(is2*(th[IDX(x,y,zp)]-tc)) + Kz[IDX(x,y,zm)]*one_minus_cos(is2*(th[IDX(x,y,zm)]-tc))); \
                    if (has_rung) hh += 0.5 * Rs[i] * one_minus_cos(s2 * tc); \
                    px -= pc * 0.5 * (th[IDX(xp,y,z)] - th[IDX(xm,y,z)]); \
                    py -= pc * 0.5 * (th[IDX(x,yp,z)] - th[IDX(x,ym,z)]); \
                } \
            } \
        } \
        (Hv) = hh; (Pxv) = px; (Pyv) = py; \
    } while(0)

    /* Initial embedding at t = t0 */
    double dummy_w = 0.0;
    EMBED_AND_WORK(dummy_w);
    for (int k = 0; k < 3; ++k) S_tot[k] = ST[k] = SY[k] = 0.0;
    double H0 = 0.0, Px0 = 0.0, Py0 = 0.0, Hend = 0.0, Pxe = 0.0, Pye = 0.0;
    OBS_LIVE(H0, Px0, Py0);
    *H0_out = H0; *Px0_out = Px0; *Py0_out = Py0;
    FORCE_LIVE();

    double W_signed = 0.0, W_abs = 0.0, jump_err_sum = 0.0;
    double min_K_live = 1e30, peak_fb_l2 = 0.0;

    for (int st = 0; st <= n_steps; ++st) {
        double t_cur = t0 + st * dt;
        double w_trap = (st == 0 || st == n_steps) ? 0.5 * dt : dt;
        for (int pl = 0; pl < 3; ++pl) {
            int x = planes[pl], xp = (x + 1 == Nx) ? 0 : x + 1;
            double s_p = 0.0, sy_p = 0.0;
            for (int y = 0; y < Ny; ++y) {
                int dr = y - y0_center;
                if (dr > Ny / 2) dr -= Ny;
                if (dr < -Ny / 2) dr += Ny;
                for (int z = 0; z < Nz; ++z) {
                    int i = IDX(x,y,z), ip = IDX(xp,y,z);
                    double jx = -0.5 * (p[i] + p[ip]) * s2 * Kx[i] * sin(is2 * (th[ip] - th[i]));
                    s_p += jx; sy_p += jx * (double)dr;
                }
            }
            S_tot[pl] += w_trap * s_p; ST[pl] += w_trap * t_cur * s_p; SY[pl] += w_trap * sy_p;
        }
        if (st == n_steps) break;

        /* Symplectic Velocity Verlet step on current live K */
        for (int i = 0; i < Ntot; ++i) { p[i] += 0.5 * dt * f[i]; th[i] += dt * p[i]; }
        FORCE_LIVE();
        for (int i = 0; i < Ntot; ++i) p[i] += 0.5 * dt * f[i];

        /* Live continuing 3D XY + nonlinear Bessel CliffordCLR + exact B^T probe backreaction */
        if ((st + 1) % clr_stride == 0) {
            memset(fb_L, 0, (size_t)Nb * sizeof(double));
            if (feedback_on) {
                /* Exact B^T (dH_probe / dk_probe): bond excitation + native rung excitation */
                for (int rx = -rm; rx <= rm; ++rx) {
                    int ix = ((x0 + rx) % Nx + Nx) % Nx, lx = ((rx % L) + L) % L;
                    int ixp = (ix + 1 == Nx) ? 0 : ix + 1;
                    for (int ry = -rm; ry <= rm; ++ry) {
                        int iy = ((y0 + ry) % Ny + Ny) % Ny, ly = ((ry % L) + L) % L;
                        int iyp = (iy + 1 == Ny) ? 0 : iy + 1;
                        for (int rz = -rm; rz <= rm; ++rz) {
                            int iz = ((z0 + rz) % Nz + Nz) % Nz, lz = ((rz % L) + L) % L;
                            int izp = (iz + 1 == Nz) ? 0 : iz + 1;
                            int ip = IDX(ix, iy, iz), ls = (lx * L + ly) * L + lz;
                            double tc = th[ip];
                            double rho_i = (has_rung && native_rung) ? (mu2 * one_minus_cos(s2 * tc) / 12.0) : 0.0;
                            double r0 = sqrt((rx+0.5)*(rx+0.5) + (double)(ry*ry + rz*rz));
                            if (r0 < R_cut) {
                                int j = IDX(ixp, iy, iz);
                                double g0 = 2.0 * one_minus_cos(is2 * (th[j] - tc))
                                          + rho_i + ((has_rung && native_rung) ? (mu2 * one_minus_cos(s2 * th[j]) / 12.0) : 0.0);
                                fb_L[3*ls+0] += radial_taper(r0, R_cut) * inv_K * g0;
                            }
                            double r1 = sqrt((double)(rx*rx) + (ry+0.5)*(ry+0.5) + (double)(rz*rz));
                            if (r1 < R_cut) {
                                int j = IDX(ix, iyp, iz);
                                double g1 = 2.0 * one_minus_cos(is2 * (th[j] - tc))
                                          + rho_i + ((has_rung && native_rung) ? (mu2 * one_minus_cos(s2 * th[j]) / 12.0) : 0.0);
                                fb_L[3*ls+1] += radial_taper(r1, R_cut) * inv_K * g1;
                            }
                            double r2 = sqrt((double)(rx*rx + ry*ry) + (rz+0.5)*(rz+0.5));
                            if (r2 < R_cut) {
                                int j = IDX(ix, iy, izp);
                                double g2 = 2.0 * one_minus_cos(is2 * (th[j] - tc))
                                          + rho_i + ((has_rung && native_rung) ? (mu2 * one_minus_cos(s2 * th[j]) / 12.0) : 0.0);
                                fb_L[3*ls+2] += radial_taper(r2, R_cut) * inv_K * g2;
                            }
                        }
                    }
                }
                {
                    double s2_fb = 0.0;
                    for (int e = 0; e < Nb; ++e) s2_fb += fb_L[e] * fb_L[e];
                    double cur_fb_l2 = sqrt(s2_fb);
                    if (cur_fb_l2 > peak_fb_l2) peak_fb_l2 = cur_fb_l2;
                }
            }
            memset(dE_acc, 0, (size_t)Nb * sizeof(double));
            for (int isw = 0; isw < sweeps_per_ep; ++isw) {
                mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert, K_inf, K_cur, beta, n_or, k0, k1, sw++);
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1;
                        for (int z = 0; z < L; ++z) {
                            int zp = (z + 1 == L) ? 0 : z + 1;
                            int s = (x * L + y) * L + z;
                            int sx_i = (xp * L + y) * L + z, sy_i = (x * L + yp) * L + z, sz_i = (x * L + y) * L + zp;
                            double cp = c_pert[s], sp = s_pert[s], cr = c_ref[s], sr = s_ref[s];
                            dE_acc[3*s+0] += (c_pert[sx_i]*cp + s_pert[sx_i]*sp) - (c_ref[sx_i]*cr + s_ref[sx_i]*sr);
                            dE_acc[3*s+1] += (c_pert[sy_i]*cp + s_pert[sy_i]*sp) - (c_ref[sy_i]*cr + s_ref[sy_i]*sr);
                            dE_acc[3*s+2] += (c_pert[sz_i]*cp + s_pert[sz_i]*sp) - (c_ref[sz_i]*cr + s_ref[sz_i]*sr);
                        }
                    }
                }
            }
            for (int e = 0; e < Nb; ++e) {
                double c_used = c_inf + dE_acc[e] * inv_sw - src_mask_L[e] - fb_L[e];
                double k = K_cur[e];
                for (int sub = 0; sub < 8; ++sub) {
                    if (k <= 1e-12) { k = 0.0; break; }
                    k += dt_sub * (c_used * bessel_R_U1(k) - k / 3.0);
                    if (k < 0.0) k = 0.0;
                }
                K_cur[e] = k;
                if (k < min_K_live) min_K_live = k;
            }
            /* Compute exact local potential energy over modified sphere [-rm-1, +rm+1]^3 before & after CLR update
               (23x faster and avoids floating-point cancellation from summing 440k unmodified exterior sites). */
            #define LOCAL_POT(H_loc_out) do { \
                double hp = 0.0; \
                int rm2 = rm + 1; \
                for (int rx = -rm2; rx <= rm2; ++rx) { \
                    int ix = ((x0 + rx) % Nx + Nx) % Nx; \
                    int ixp = (ix + 1 == Nx) ? 0 : ix + 1; \
                    for (int ry = -rm2; ry <= rm2; ++ry) { \
                        int iy = ((y0 + ry) % Ny + Ny) % Ny; \
                        int iyp = (iy + 1 == Ny) ? 0 : iy + 1; \
                        for (int rz = -rm2; rz <= rm2; ++rz) { \
                            int iz = ((z0 + rz) % Nz + Nz) % Nz; \
                            int izp = (iz + 1 == Nz) ? 0 : iz + 1; \
                            int ip = IDX(ix, iy, iz); \
                            double tc = th[ip]; \
                            hp += 2.0 * Kx[ip] * one_minus_cos(is2 * (th[IDX(ixp,iy,iz)] - tc)) \
                                + 2.0 * Ky[ip] * one_minus_cos(is2 * (th[IDX(ix,iyp,iz)] - tc)) \
                                + 2.0 * Kz[ip] * one_minus_cos(is2 * (th[IDX(ix,iy,izp)] - tc)); \
                            if (has_rung) hp += 0.5 * Rs[ip] * one_minus_cos(s2 * tc); \
                        } \
                    } \
                } \
                (H_loc_out) = hp; \
            } while(0)
            double H_bef = 0.0, H_aft = 0.0;
            LOCAL_POT(H_bef);
            double w_jump = 0.0;
            EMBED_AND_WORK(w_jump);
            LOCAL_POT(H_aft);
            #undef LOCAL_POT
            jump_err_sum += fabs((H_aft - H_bef) - w_jump);
            W_signed += w_jump;
            W_abs    += fabs(w_jump);
            /* Refresh acceleration on the newly updated K for the next Verlet half-kick */
            FORCE_LIVE();
        }
    }

    OBS_LIVE(Hend, Pxe, Pye);
    *Hend_out = Hend; *W_signed_out = W_signed; *W_abs_out = W_abs; *jump_err_sum_out = jump_err_sum;
    *Pye_out = Pye; *min_K_out = min_K_live; *peak_fb_l2_out = peak_fb_l2;
    double max_dk = 0.0, sum_dk2 = 0.0;
    for (int e = 0; e < Nb; ++e) {
        double dk = fabs(K_cur[e] - K_start[e]);
        if (dk > max_dk) max_dk = dk;
        sum_dk2 += dk * dk;
    }
    *max_dK_evol_out = max_dk;
    *rms_dK_evol_out = sqrt(sum_dk2 / (double)Nb);
    if (K_final_L_out) memcpy(K_final_L_out, K_cur, (size_t)Nb * sizeof(double));

    free(th_ref); free(c_ref); free(s_ref); free(th_pert); free(c_pert); free(s_pert);
    free(K_cur); free(K_start); free(dE_acc); free(fb_L);
    free(th); free(p); free(f); free(Kx); free(Ky); free(Kz); free(Rs);
    #undef IDX
    #undef EMBED_AND_WORK
    #undef FORCE_LIVE
    #undef OBS_LIVE
    return 0;
}
"""

C99_SHA256 = sha256(C99_SRC.encode()).hexdigest()


def make_philox_key(stage_id: int, job_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Strictly disjoint 64-bit Philox-4x32-10 key in CB-004 namespace 0xCB04."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= job_id < (1 << 32)
    return (PHILOX_NAMESPACE << 16) | (stage_id << 8) | sub_id, int(job_id)


def compile_engine(tmp_dir: str | Path) -> ctypes.CDLL:
    """Compile the deterministic C99 engine into tmp_dir and bind exact ctypes signatures."""
    tmp = Path(tmp_dir)
    c_path = tmp / "cb004_probe_engine.c"
    so_path = tmp / "cb004_probe_engine.so"
    c_path.write_text(C99_SRC)
    subprocess.check_call(["clang", "-O3", "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)])
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    ci, cd, u32 = ctypes.c_int, ctypes.c_double, ctypes.c_uint32

    lib.bessel_R_U1.argtypes = [cd]
    lib.bessel_R_U1.restype = cd

    lib.test_slice_single_spin.argtypes = [cd, ci, ci, u32, u32]
    lib.test_slice_single_spin.restype = cd

    lib.run_uniform_xy_calib.argtypes = [ci, cd, ci, ci, ci, ci, u32, u32, dp, dp, dp]
    lib.run_uniform_xy_calib.restype = ci

    lib.run_living_3d_sim.argtypes = [
        ci, cd, cd, cd, dp, dp, ci, ci, ci, ci, ci, cd, u32, u32,
        dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_living_3d_sim.restype = ci

    lib.project_oh_3d.argtypes = [ci, dp, dp]
    lib.project_oh_3d.restype = None

    lib.apply_B_delta.argtypes = [ci, ci, ci, ci, cd, cd, dp, dp, dp, dp]
    lib.apply_B_delta.restype = None

    lib.apply_BT_grad.argtypes = [ci, ci, ci, ci, cd, cd, dp, dp, dp, dp]
    lib.apply_BT_grad.restype = None

    lib.run_periodic_probe.argtypes = [
        ci, ci, ci, dp, dp, dp, dp, dp, dp,
        ci, cd, cd, ci, ci, ip, ci,
        dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_periodic_probe.restype = None

    lib.run_periodic_two_sheet_explicit.argtypes = [
        ci, ci, ci, dp, dp, dp, dp, dp, dp, dp, dp, cd, ci, dp, dp, dp, dp,
    ]
    lib.run_periodic_two_sheet_explicit.restype = None

    lib.run_periodic_born.argtypes = [
        ci, ci, ci, dp, dp, dp, dp, dp, dp, cd, cd, cd, cd, cd, ci, ip, ci,
        dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_periodic_born.restype = None

    lib.run_periodic_live_clr.argtypes = [
        ci, ci, ci, dp, dp, cd, ci, ci,
        ci, cd, cd, cd, dp, dp,
        cd, cd, cd, ci, ci, ci, ci, ci, cd, ci, u32, u32, ip, ci,
        dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_periodic_live_clr.restype = ci
    return lib


def site_mean_3d(K: np.ndarray) -> np.ndarray:
    """Exact 6-bond site average (A K)_i on periodic (L, L, L, 3)."""
    return (
        K[:, :, :, 0] + np.roll(K[:, :, :, 0], 1, axis=0)
        + K[:, :, :, 1] + np.roll(K[:, :, :, 1], 1, axis=1)
        + K[:, :, :, 2] + np.roll(K[:, :, :, 2], 1, axis=2)
    ) / 6.0


def project_scalar_canonical(K: np.ndarray) -> np.ndarray:
    """Exact canonical endpoint-additive projection K_scalar = A^T (A A^T)^+ A K on periodic L^3.
    Preserves every site mean (A K_scalar = A K) to machine precision (modulo checkerboard null mode)."""
    L = K.shape[0]
    s = site_mean_3d(K)
    sh = np.fft.fftn(s)
    q = 2.0 * math.pi * np.fft.fftfreq(L)
    qx, qy, qz = q[:, None, None], q[None, :, None], q[None, None, :]
    denom = np.cos(0.5 * qx) ** 2 + np.cos(0.5 * qy) ** 2 + np.cos(0.5 * qz) ** 2
    inv_d = np.where(denom > 1e-12, 1.5 / denom, 0.0)
    out = np.empty_like(K)
    for a, qa in enumerate((qx, qy, qz)):
        out[:, :, :, a] = np.real(np.fft.ifftn(inv_d * (1.0 + np.exp(1j * qa)) * sh))
    return out


def smooth_endpoint_average(K: np.ndarray) -> np.ndarray:
    """Naive endpoint-averaging smoothing control K'_{ij} = (s_i + s_j)/2 (changes A K by Delta_lat s / 12)."""
    s = site_mean_3d(K)
    out = np.empty_like(K)
    for a in range(3):
        out[:, :, :, a] = 0.5 * (s + np.roll(s, -1, axis=a))
    return out


def embed_bowl(lib: ctypes.CDLL, K_L: np.ndarray, K_inf: float,
               Nx: int, Ny: int, Nz: int, R_cut: float = 11.5,
               core_only: bool = False) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Embed physical L^3 stiffness field K_L into (Nx, Ny, Nz) via exact linear operator B."""
    L = K_L.shape[0]
    dK = np.ascontiguousarray((K_L - K_inf).reshape(-1), dtype=np.float64)
    if core_only:
        dK_c = np.zeros_like(K_L)
        dK_c[0, 0, 0, 0] = K_L[0, 0, 0, 0] - K_inf
        dK_c[L - 1, 0, 0, 0] = K_L[L - 1, 0, 0, 0] - K_inf
        dK_c[0, 0, 0, 1] = K_L[0, 0, 0, 1] - K_inf
        dK_c[0, L - 1, 0, 1] = K_L[0, L - 1, 0, 1] - K_inf
        dK_c[0, 0, 0, 2] = K_L[0, 0, 0, 2] - K_inf
        dK_c[0, 0, L - 1, 2] = K_L[0, 0, L - 1, 2] - K_inf
        dK = np.ascontiguousarray(dK_c.reshape(-1), dtype=np.float64)
    dKx = np.zeros((Nx, Ny, Nz), dtype=np.float64)
    dKy = np.zeros((Nx, Ny, Nz), dtype=np.float64)
    dKz = np.zeros((Nx, Ny, Nz), dtype=np.float64)
    dp = ctypes.POINTER(ctypes.c_double)
    lib.apply_B_delta(
        L, Nx, Ny, Nz, K_inf, R_cut,
        dK.ctypes.data_as(dp),
        dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp),
    )
    Kx = 1.0 + dKx
    Ky = 1.0 + dKy
    Kz = 1.0 + dKz
    M_loc = (
        Kx + np.roll(Kx, 1, axis=0)
        + Ky + np.roll(Ky, 1, axis=1)
        + Kz + np.roll(Kz, 1, axis=2)
    ) / 6.0
    return Kx, Ky, Kz, M_loc


def verify_embedding_adjoint(lib: ctypes.CDLL, L: int = 24,
                             Nx: int = 112, Ny: int = 64, Nz: int = 64,
                             K_inf: float = 1.327, R_cut: float = 11.5) -> float:
    """Verify exact inner-product adjoint identity <B u, v> = <u, B^T v> to machine precision."""
    rng = np.random.default_rng(20260404)
    u = np.ascontiguousarray(rng.standard_normal(3 * L * L * L), dtype=np.float64)
    vx = np.ascontiguousarray(rng.standard_normal((Nx, Ny, Nz)), dtype=np.float64)
    vy = np.ascontiguousarray(rng.standard_normal((Nx, Ny, Nz)), dtype=np.float64)
    vz = np.ascontiguousarray(rng.standard_normal((Nx, Ny, Nz)), dtype=np.float64)
    bux = np.zeros_like(vx); buy = np.zeros_like(vy); buz = np.zeros_like(vz)
    btv = np.zeros_like(u)
    dp = ctypes.POINTER(ctypes.c_double)
    lib.apply_B_delta(L, Nx, Ny, Nz, K_inf, R_cut, u.ctypes.data_as(dp),
                      bux.ctypes.data_as(dp), buy.ctypes.data_as(dp), buz.ctypes.data_as(dp))
    lib.apply_BT_grad(L, Nx, Ny, Nz, K_inf, R_cut,
                      vx.ctypes.data_as(dp), vy.ctypes.data_as(dp), vz.ctypes.data_as(dp),
                      btv.ctypes.data_as(dp))
    lhs = float(np.sum(bux * vx) + np.sum(buy * vy) + np.sum(buz * vz))
    rhs = float(np.dot(u, btv))
    return abs(lhs - rhs) / max(abs(lhs), abs(rhs), 1e-30)


def check_engine_primitives(lib: ctypes.CDLL) -> dict[str, float]:
    """Deterministic unit checks on Bessel R_U1, exact 2-sheet equivalence at A=0.1, and B/B^T adjoint."""
    import mpmath as mp
    max_bessel_err = 0.0
    with mp.workdps(55):
        for x in (1e-4, 0.1, 0.5, 1.327, 2.5, 8.0, 15.9, 16.1, 25.0, 100.0):
            exact = float(mp.besseli(1, mp.mpf(x)) / mp.besseli(0, mp.mpf(x)))
            got = float(lib.bessel_R_U1(x))
            max_bessel_err = max(max_bessel_err, abs(got - exact))
    # Single-spin slice sampler detailed balance vs exact I1(2)/I0(2)
    k0, k1 = make_philox_key(0, 1)
    mc_c = float(lib.test_slice_single_spin(2.0, 5000, 400000, k0, k1))
    with mp.workdps(55):
        exact_c = float(mp.besseli(1, 2) / mp.besseli(0, 2))
    slice_err = abs(mc_c - exact_c)
    # Exact 2-sheet reduced vs explicit (th+, th-) at large amplitude A = 0.1 on 12^3 box
    N = 12
    rng = np.random.default_rng(404)
    psi0 = 0.1 * rng.standard_normal((N, N, N))
    p_psi0 = 0.1 * rng.standard_normal((N, N, N))
    Kx = 1.0 + 0.08 * rng.standard_normal((N, N, N))
    Ky = 1.0 + 0.08 * rng.standard_normal((N, N, N))
    Kz = 1.0 + 0.08 * rng.standard_normal((N, N, N))
    Rs = 1.5 * (Kx + np.roll(Kx, 1, 0) + Ky + np.roll(Ky, 1, 1) + Kz + np.roll(Kz, 1, 2)) / 6.0
    dp = ctypes.POINTER(ctypes.c_double)
    s2 = math.sqrt(2.0)
    thp0 = np.ascontiguousarray(psi0 / s2); thm0 = np.ascontiguousarray(-psi0 / s2)
    pp0 = np.ascontiguousarray(p_psi0 / s2); pm0 = np.ascontiguousarray(-p_psi0 / s2)
    thp_e = np.zeros_like(thp0); thm_e = np.zeros_like(thm0)
    H0_e, He_e = ctypes.c_double(), ctypes.c_double()
    lib.run_periodic_two_sheet_explicit(
        N, N, N, thp0.ctypes.data_as(dp), pp0.ctypes.data_as(dp),
        thm0.ctypes.data_as(dp), pm0.ctypes.data_as(dp),
        np.ascontiguousarray(Kx).ctypes.data_as(dp), np.ascontiguousarray(Ky).ctypes.data_as(dp),
        np.ascontiguousarray(Kz).ctypes.data_as(dp), np.ascontiguousarray(Rs).ctypes.data_as(dp),
        0.05, 40, thp_e.ctypes.data_as(dp), thm_e.ctypes.data_as(dp),
        ctypes.byref(H0_e), ctypes.byref(He_e),
    )
    H0_r, He_r, dr_r, drm_r = ctypes.c_double(), ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
    lib.run_periodic_probe(
        N, N, N, np.ascontiguousarray(psi0).ctypes.data_as(dp), np.ascontiguousarray(p_psi0).ctypes.data_as(dp),
        np.ascontiguousarray(Kx).ctypes.data_as(dp), np.ascontiguousarray(Ky).ctypes.data_as(dp),
        np.ascontiguousarray(Kz).ctypes.data_as(dp), np.ascontiguousarray(Rs).ctypes.data_as(dp),
        1, 0.0, 0.05, 40, 0, None, N // 2,
        None, None, None, ctypes.byref(H0_r), ctypes.byref(He_r), ctypes.byref(dr_r), ctypes.byref(drm_r),
        None, None, None, None, None, None, None, None, None, None, None,
    )
    two_sheet_H_err = max(abs(H0_e.value - H0_r.value), abs(He_e.value - He_r.value)) / max(H0_e.value, 1e-30)
    two_sheet_sym_err = float(np.max(np.abs(thp_e + thm_e)))
    adjoint_err = verify_embedding_adjoint(lib)
    return {
        "max_bessel_err": float(max_bessel_err),
        "slice_detailed_balance_err": float(slice_err),
        "two_sheet_energy_rel_err": float(two_sheet_H_err),
        "two_sheet_antisymmetry_err": float(two_sheet_sym_err),
        "embedding_adjoint_rel_err": float(adjoint_err),
    }


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        lib = compile_engine(tmp)
        print("C99_SHA256:", C99_SHA256)
        print("Checks:", check_engine_primitives(lib))
