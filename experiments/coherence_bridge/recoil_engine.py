"""CB-005 compiled C99 engine: unpinned 3D XY + Bessel CliffordCLR active sources, two-body recoil, wake drag, and closed 4th-order Yoshida Hamiltonian."""
from __future__ import annotations

import ctypes
from hashlib import sha256
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

# Dedicated Philox-4x32-10 run namespace strictly disjoint from all prior studies
PHILOX_NAMESPACE = 0xCB05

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
 * 1. Exact Philox-4x32-10 PRNG + Bessel R_U1(K) + Exact U_loc(K) Primitive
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

/* F(K) = K / (3 * R_U1(K)), with exact smooth limit F(0) = 2/3 */
double bessel_F_U1(double K) {
    if (K < 1e-7) {
        double k2 = K * K;
        return (2.0 / 3.0) * (1.0 + k2 / 8.0 - k2 * k2 / 192.0);
    }
    return K / (3.0 * bessel_R_U1(K));
}

/* Exact 8-point Gauss-Legendre integral U_loc(K) = int_{K_eq}^K (F(s) - c_inf) ds */
double bessel_U_loc(double K, double K_eq, double c_inf) {
    static const double xn[4] = {
        0.18343464249564980493947614236018,
        0.52553240991632898581773904918925,
        0.79666647741362673959155393647583,
        0.96028985649753623168356086856947
    };
    static const double wn[4] = {
        0.36268378337836198296515044927720,
        0.31370664587788728733796220198660,
        0.22238103445337447054435599442624,
        0.10122853629037625915253135430996
    };
    double mid = 0.5 * (K + K_eq);
    double half = 0.5 * (K - K_eq);
    if (fabs(half) < 1e-16) return 0.0;
    double acc = 0.0;
    for (int i = 0; i < 4; ++i) {
        double dx = half * xn[i];
        acc += wn[i] * ((bessel_F_U1(mid - dx) - c_inf) + (bessel_F_U1(mid + dx) - c_inf));
    }
    return half * acc;
}

/* ============================================================================
 * 2. Exact 3D XY Slice + Over-Relaxation Monte Carlo (Single & Coupled)
 * ============================================================================ */

static inline double wrap_pi(double a) {
    a = fmod(a + M_PI, 2.0 * M_PI);
    if (a < 0.0) a += 2.0 * M_PI;
    return a - M_PI;
}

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
                            double inv_h2 = 1.0 / h2;
                            double c2p = (hx * hx - hy * hy) * inv_h2;
                            double s2p = (2.0 * hx * hy) * inv_h2;
                            double nc = c2p * cs[s] + s2p * sn[s];
                            double ns = s2p * cs[s] - c2p * sn[s];
                            cs[s] = nc; sn[s] = ns;
                            if (r == n_or - 1) th[s] = atan2(ns, nc);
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

/* Sample homogeneous 3D XY bond-alignment snapshots for exact per-block operating point
 * and 3x3 Fourier susceptibility calibration (stage_id = 1). */
int sample_xy_bond_snapshots(
    int L, double t_val, int n_therm, int n_meas, int stride, int n_or,
    uint32_t k0, uint32_t k1,
    double *snaps_out,       /* [n_meas * 3 * L^3] optional (NULL to skip storing) */
    double *c_mean_out, double *cp_out, double *var_single_out
) {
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
        double *dst = snaps_out ? (snaps_out + (size_t)m * (size_t)Nb) : NULL;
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
                    if (dst) { dst[3 * s + 0] = ex; dst[3 * s + 1] = ey; dst[3 * s + 2] = ez; }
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

/* ============================================================================
 * 3. Shared Two-Sheet Matter Helpers on Periodic L^3 (ZERO external walls!)
 *    V = sum_e 2*(K_e/K_eq)*(1-cos((q_j-q_i)/sqrt(2)))
 *      + sum_i 0.5*R_i*(1-cos(sqrt(2)*q_i))
 *    where R_i = mu2_i * M_i(K) if native else mu2_i, M_i = (1/6) sum_{e ni i} K_e/K_eq.
 * ============================================================================ */

static void compute_site_M(int L, const double *K, double inv_Keq, double *M_out) {
    for (int x = 0; x < L; ++x) {
        int xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                int sxm = (xm * L + y) * L + z;
                int sym = (x * L + ym) * L + z;
                int szm = (x * L + y) * L + zm;
                double sm = K[3 * s + 0] + K[3 * sxm + 0]
                          + K[3 * s + 1] + K[3 * sym + 1]
                          + K[3 * s + 2] + K[3 * szm + 2];
                M_out[s] = (sm * inv_Keq) * (1.0 / 6.0);
            }
        }
    }
}

static void matter_force_only(int L, const double *q, const double *K, const double *M_site,
                              const double *mu2_site, int native, double inv_Keq, double *f_out) {
    int Ns = L * L * L;
    const double s2 = 1.41421356237309504880;
    const double is2 = 0.70710678118654752440;
    memset(f_out, 0, (size_t)Ns * sizeof(double));
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int s = (x * L + y) * L + z;
                int sx = (xp * L + y) * L + z;
                int sy = (x * L + yp) * L + z;
                int sz = (x * L + y) * L + zp;
                double qc = q[s];
                double fx = s2 * (K[3 * s + 0] * inv_Keq) * sin(is2 * (q[sx] - qc));
                double fy = s2 * (K[3 * s + 1] * inv_Keq) * sin(is2 * (q[sy] - qc));
                double fz = s2 * (K[3 * s + 2] * inv_Keq) * sin(is2 * (q[sz] - qc));
                f_out[s]  += fx + fy + fz;
                f_out[sx] -= fx;
                f_out[sy] -= fy;
                f_out[sz] -= fz;
                double mu2 = mu2_site[s];
                if (mu2 > 0.0) {
                    double Ri = native ? (mu2 * M_site[s]) : mu2;
                    f_out[s] -= is2 * Ri * sin(s2 * qc);
                }
            }
        }
    }
}

/* Accumulate exact g_e = dH_matter / dK_e scaled by `weight` into g_acc[3*Ns].
 * Also optionally reports V_bond, V_rung, sum(K_e * g_e), sum(K_eq * g_e). */
static void matter_accum_g_and_energy(
    int L, const double *q, const double *p, const double *K, const double *M_site,
    const double *mu2_site, int native, double K_eq, double weight,
    double *g_acc,
    double *H_out, double *Vb_out, double *Vr_out, double *sum_Kg_out, double *sum_Keqg_out
) {
    const double s2 = 1.41421356237309504880;
    const double is2 = 0.70710678118654752440;
    const double inv_Keq = 1.0 / K_eq;
    double Kin = 0.0, Vb = 0.0, Vr = 0.0, sKg = 0.0, sK0g = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int s = (x * L + y) * L + z;
                int sx = (xp * L + y) * L + z;
                int sy = (x * L + yp) * L + z;
                int sz = (x * L + y) * L + zp;
                double qc = q[s];
                if (p) Kin += 0.5 * p[s] * p[s];
                double rx_s = (native && mu2_site[s] > 0.0) ? (mu2_site[s] * one_minus_cos(s2 * qc) * (1.0 / 12.0)) : 0.0;
                if (mu2_site[s] > 0.0) {
                    double Ri = native ? (mu2_site[s] * M_site[s]) : mu2_site[s];
                    Vr += 0.5 * Ri * one_minus_cos(s2 * qc);
                }
                int nb[3] = {sx, sy, sz};
                for (int a = 0; a < 3; ++a) {
                    int j = nb[a];
                    int e = 3 * s + a;
                    double db = 2.0 * one_minus_cos(is2 * (q[j] - qc));
                    double rx_j = (native && mu2_site[j] > 0.0) ? (mu2_site[j] * one_minus_cos(s2 * q[j]) * (1.0 / 12.0)) : 0.0;
                    double ge = (db + rx_s + rx_j) * inv_Keq;
                    if (g_acc) g_acc[e] += weight * ge;
                    Vb += (K[e] * inv_Keq) * db;
                    sKg += K[e] * ge;
                    sK0g += K_eq * ge;
                }
            }
        }
    }
    if (H_out) *H_out = Kin + Vb + Vr;
    if (Vb_out) *Vb_out = Vb;
    if (Vr_out) *Vr_out = Vr;
    if (sum_Kg_out) *sum_Kg_out = sKg;
    if (sum_Keqg_out) *sum_Keqg_out = sK0g;
}

/* Canonical bare-metric unwrapped wavefield centroid along y (or x if axis==0) anchored at ref_center.
 * Uses flat bare metric (K_e == K_eq, M_i == 1) so centroid tracks the matter field (q, p) itself
 * without non-kinematic tail-weight bias from another body's stiffness bowl K(x). */
static double matter_unwrapped_centroid(
    int L, const double *q, const double *p, const double *K, const double *M_site,
    const double *mu2_site, int native, double inv_Keq, int axis, double ref_center
) {
    (void)K; (void)M_site; (void)native; (void)inv_Keq;
    const double s2 = 1.41421356237309504880;
    const double is2 = 0.70710678118654752440;
    double Htot = 0.0, num = 0.0;
    double halfL = 0.5 * (double)L;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            double coord = (axis == 0) ? (double)x : (double)y;
            double dc = coord - ref_center;
            while (dc >  halfL) dc -= (double)L;
            while (dc < -halfL) dc += (double)L;
            if (fabs(fabs(dc) - halfL) < 1e-12) dc = 0.0;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
                int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
                int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
                double qc = q[s], pc = p[s];
                double el = 0.5 * pc * pc
                    + one_minus_cos(is2 * (q[sxp] - qc)) + one_minus_cos(is2 * (q[sxm] - qc))
                    + one_minus_cos(is2 * (q[syp] - qc)) + one_minus_cos(is2 * (q[sym] - qc))
                    + one_minus_cos(is2 * (q[szp] - qc)) + one_minus_cos(is2 * (q[szm] - qc));
                if (mu2_site[s] > 0.0) {
                    el += 0.5 * mu2_site[s] * one_minus_cos(s2 * qc);
                }
                Htot += el;
                num += el * (ref_center + dc);
            }
        }
    }
    return (Htot > 0.0) ? (num / Htot) : ref_center;
}

/* ============================================================================
 * 4. Exact Nyquist-Zeroed Real Skew-Adjoint Spectral Derivative Kernel D_axis
 *    Matches np.fft.ifft(1j * q_nyq0 * np.fft.fft(v)) to ~1e-15!
 * ============================================================================ */

static void build_spectral_D_kernel(int L, double *dk) {
    /* dk[delta] = -(2/L) * sum_{m=1}^{L/2 - 1} q_m * sin(q_m * delta), q_m = 2*pi*m/L */
    int half = L / 2;
    double invL = 1.0 / (double)L;
    for (int d = 0; d < L; ++d) {
        double acc = 0.0;
        for (int m = 1; m < half; ++m) {
            double qm = 2.0 * M_PI * (double)m * invL;
            acc -= 2.0 * qm * sin(qm * (double)d);
        }
        dk[d] = acc * invL;
    }
    dk[0] = 0.0;
    if ((L & 1) == 0) dk[half] = 0.0;
}

/* Compute inner product <a, D_y b> for 3D scalar field a, b of shape (L, L, L). */
static double dot_Dy_scalar(int L, const double *dk, const double *a, const double *b) {
    double acc = 0.0;
    for (int x = 0; x < L; ++x) {
        int base_x = x * L * L;
        for (int y = 0; y < L; ++y) {
            const double *ay = a + base_x + y * L;
            for (int yp = 0; yp < L; ++yp) {
                int del = y - yp;
                if (del < 0) del += L;
                double w = dk[del];
                if (w == 0.0) continue;
                const double *byp = b + base_x + yp * L;
                double s = 0.0;
                for (int z = 0; z < L; ++z) s += ay[z] * byp[z];
                acc += w * s;
            }
        }
    }
    return acc;
}

/* Compute inner product <a, D_x b> for 3D scalar field a, b of shape (L, L, L). */
static double dot_Dx_scalar(int L, const double *dk, const double *a, const double *b) {
    double acc = 0.0;
    int slab = L * L;
    for (int x = 0; x < L; ++x) {
        const double *ax = a + x * slab;
        for (int xp = 0; xp < L; ++xp) {
            int del = x - xp;
            if (del < 0) del += L;
            double w = dk[del];
            if (w == 0.0) continue;
            const double *bxp = b + xp * slab;
            double s = 0.0;
            for (int i = 0; i < slab; ++i) s += ax[i] * bxp[i];
            acc += w * s;
        }
    }
    return acc;
}

/* Compute inner product <a, D_y b> for 3D bond vector field a, b of shape (L, L, L, 3). */
static double dot_Dy_bonds(int L, const double *dk, const double *a, const double *b) {
    double acc = 0.0;
    int row = 3 * L;
    int slab = L * row;
    for (int x = 0; x < L; ++x) {
        int base_x = x * slab;
        for (int y = 0; y < L; ++y) {
            const double *ay = a + base_x + y * row;
            for (int yp = 0; yp < L; ++yp) {
                int del = y - yp;
                if (del < 0) del += L;
                double w = dk[del];
                if (w == 0.0) continue;
                const double *byp = b + base_x + yp * row;
                double s = 0.0;
                for (int k = 0; k < row; ++k) s += ay[k] * byp[k];
                acc += w * s;
            }
        }
    }
    return acc;
}

double compute_spectral_P_scalar(int L, int axis, const double *q, const double *p) {
    double *dk = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);
    double val = (axis == 0) ? -dot_Dx_scalar(L, dk, p, q) : -dot_Dy_scalar(L, dk, p, q);
    free(dk);
    return val;
}

double compute_spectral_P_bonds_y(int L, const double *K, const double *Pi) {
    double *dk = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);
    double val = -dot_Dy_bonds(L, dk, Pi, K);
    free(dk);
    return val;
}

/* ============================================================================
 * 5. Exact O_h-Symmetric Local 3x3 Calibrated Potential U_CLR(K) & Gradient
 *    U_CLR(K) = sum_e U_loc(K_e) - 0.5*g_b*sum_e dK_e^2
 *             - 1.5*g_s*sum_x s_x^2 + 1.5*k_s*sum_{<x,y>} (s_x - s_y)^2
 *    where dK_e = K_e - K_eq, s_x = (1/6) sum_{e ni x} dK_e.
 * ============================================================================ */

static void compute_U_clr_force_and_energy(
    int L, const double *K, double K_eq, double c_inf,
    double g_b, double g_s, double k_s,
    double *s_buf, double *lap_buf,
    double *fK_out,  /* sets fK_out[e] = -dU_CLR/dK_e */
    double *U_out,   /* optional */
    int eval_Uloc    /* 1 to compute Gauss-Legendre U_loc, 0 inside inner Yoshida kicks */
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    for (int x = 0; x < L; ++x) {
        int xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                int sxm = (xm * L + y) * L + z;
                int sym = (x * L + ym) * L + z;
                int szm = (x * L + y) * L + zm;
                double sm = (K[3 * s + 0] - K_eq) + (K[3 * sxm + 0] - K_eq)
                          + (K[3 * s + 1] - K_eq) + (K[3 * sym + 1] - K_eq)
                          + (K[3 * s + 2] - K_eq) + (K[3 * szm + 2] - K_eq);
                s_buf[s] = sm * (1.0 / 6.0);
            }
        }
    }
    /* Compute h_x = g_s * s_x - k_s * (-Delta_lat s)_x  (so -dE_s/dK_e = 0.5*(h_i + h_j)) */
    double E_s = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                double sc = s_buf[s];
                double neg_lap = 6.0 * sc
                    - s_buf[(xp * L + y) * L + z] - s_buf[(xm * L + y) * L + z]
                    - s_buf[(x * L + yp) * L + z] - s_buf[(x * L + ym) * L + z]
                    - s_buf[(x * L + y) * L + zp] - s_buf[(x * L + y) * L + zm];
                lap_buf[s] = g_s * sc - k_s * neg_lap;
                if (U_out) E_s += -1.5 * g_s * sc * sc + 1.5 * k_s * sc * neg_lap;
            }
        }
    }
    double U_loc_sum = 0.0, E_b = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int s = (x * L + y) * L + z;
                int nb[3] = {(xp * L + y) * L + z, (x * L + yp) * L + z, (x * L + y) * L + zp};
                double hs = lap_buf[s];
                for (int a = 0; a < 3; ++a) {
                    int e = 3 * s + a;
                    double ke = K[e];
                    double dk = ke - K_eq;
                    double c_eff_minus_cinf = g_b * dk + 0.5 * (hs + lap_buf[nb[a]]);
                    if (fK_out) fK_out[e] = (c_inf + c_eff_minus_cinf) - bessel_F_U1(ke);
                    if (U_out) {
                        E_b += -0.5 * g_b * dk * dk;
                        if (eval_Uloc) U_loc_sum += bessel_U_loc(ke, K_eq, c_inf);
                    }
                }
            }
        }
    }
    if (U_out) *U_out = U_loc_sum + E_b + E_s;
    (void)Nb;
}

void eval_U_clr_and_grad(
    int L, const double *K, double K_eq, double c_inf, double g_b, double g_s, double k_s,
    double *grad_out, double *U_out
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *sb = (double *)malloc((size_t)Ns * sizeof(double));
    double *lb = (double *)malloc((size_t)Ns * sizeof(double));
    compute_U_clr_force_and_energy(L, K, K_eq, c_inf, g_b, g_s, k_s, sb, lb, grad_out, U_out, 1);
    /* grad_out holds force = -dU/dK; negate to return +dU/dK */
    for (int e = 0; e < Nb; ++e) grad_out[e] = -grad_out[e];
    free(sb); free(lb);
}

/* ============================================================================
 * 6. Pillar 1: Unpinned Living Active Source in Real 3D XY MC + Bessel CLR
 *    (src_mask == 0 identically; records live K(t) history frames for H4!)
 * ============================================================================ */

int run_live_active_source(
    int L, double K_eq, double c_inf, double beta_eq, double eta_clr, double dt_ep,
    const double *q0, const double *p0, const double *mu2_site, int native,
    double dt_mat, int n_mat_per_ep,
    int n_therm, int n_eq_ep, int n_prod_ep, int n_sw_ep, int n_or,
    uint32_t k0, uint32_t k1,
    double *K_mean_out,      /* [3*L^3] production-averaged K */
    double *K_half1_out,     /* [3*L^3] first-half production K (stationarity check) */
    double *K_half2_out,     /* [3*L^3] second-half production K */
    double *K_frames_out,    /* [n_prod_ep * 3*L^3] optional live K(t) frames for H4 */
    double *stats_out        /* [12]: H0, Hend, W_signed, W_abs, jump_err_max,
                                     euler_rel_err_max, mean_sum_Kg, mean_sum_Keqg,
                                     mean_Vtot, mean_Vbond, min_K_live, max_abs_dK */
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double inv_Keq = 1.0 / K_eq;
    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_ref   = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_ref   = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_pert  = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_pert  = (double *)calloc((size_t)Ns, sizeof(double));
    double *K_cur   = (double *)malloc((size_t)Nb * sizeof(double));
    double *M_site  = (double *)malloc((size_t)Ns * sizeof(double));
    double *q       = (double *)malloc((size_t)Ns * sizeof(double));
    double *p       = (double *)malloc((size_t)Ns * sizeof(double));
    double *f       = (double *)malloc((size_t)Ns * sizeof(double));
    double *g_ep    = (double *)malloc((size_t)Nb * sizeof(double));
    double *g_inst  = (double *)malloc((size_t)Nb * sizeof(double));
    double *dE_acc  = (double *)malloc((size_t)Nb * sizeof(double));

    for (int s = 0; s < Ns; ++s) { c_ref[s] = 1.0; c_pert[s] = 1.0; }
    for (int e = 0; e < Nb; ++e) K_cur[e] = K_eq;
    memcpy(q, q0, (size_t)Ns * sizeof(double));
    memcpy(p, p0, (size_t)Ns * sizeof(double));
    memset(K_mean_out,  0, (size_t)Nb * sizeof(double));
    memset(K_half1_out, 0, (size_t)Nb * sizeof(double));
    memset(K_half2_out, 0, (size_t)Nb * sizeof(double));

    uint32_t sw = 0;
    for (int i = 0; i < n_therm; ++i) {
        mc_sweep_single(L, th_ref, c_ref, s_ref, K_cur, beta_eq, n_or, k0, k1, sw++);
    }
    memcpy(th_pert, th_ref, (size_t)Ns * sizeof(double));
    memcpy(c_pert,  c_ref,  (size_t)Ns * sizeof(double));
    memcpy(s_pert,  s_ref,  (size_t)Ns * sizeof(double));

    compute_site_M(L, K_cur, inv_Keq, M_site);
    double H0 = 0.0;
    matter_accum_g_and_energy(L, q, p, K_cur, M_site, mu2_site, native, K_eq, 0.0, NULL, &H0, NULL, NULL, NULL, NULL);
    matter_force_only(L, q, K_cur, M_site, mu2_site, native, inv_Keq, f);

    double W_signed = 0.0, W_abs = 0.0, jump_err_max = 0.0;
    double euler_rel_max = 0.0, sum_Kg_tot = 0.0, sum_Keqg_tot = 0.0, Vtot_tot = 0.0, Vb_tot = 0.0;
    double min_K_live = K_eq, max_abs_dK = 0.0;
    int total_ep = n_eq_ep + n_prod_ep;
    int half_prod = n_prod_ep / 2;
    double inv_nmat = 1.0 / (double)n_mat_per_ep;

    for (int ep = 0; ep < total_ep; ++ep) {
        memset(g_ep, 0, (size_t)Nb * sizeof(double));
        for (int st = 0; st < n_mat_per_ep; ++st) {
            for (int i = 0; i < Ns; ++i) { p[i] += 0.5 * dt_mat * f[i]; q[i] += dt_mat * p[i]; }
            matter_force_only(L, q, K_cur, M_site, mu2_site, native, inv_Keq, f);
            for (int i = 0; i < Ns; ++i) p[i] += 0.5 * dt_mat * f[i];
            double Vb = 0.0, Vr = 0.0, sKg = 0.0, sK0g = 0.0;
            matter_accum_g_and_energy(L, q, NULL, K_cur, M_site, mu2_site, native, K_eq, inv_nmat,
                                      g_ep, NULL, &Vb, &Vr, &sKg, &sK0g);
            double target_V = native ? (Vb + Vr) : Vb;
            double er = fabs(sKg - target_V) / fmax(fabs(target_V), 1e-30);
            if (er > euler_rel_max) euler_rel_max = er;
            if (ep >= n_eq_ep) {
                sum_Kg_tot += sKg * inv_nmat;
                sum_Keqg_tot += sK0g * inv_nmat;
                Vtot_tot += (Vb + Vr) * inv_nmat;
                Vb_tot += Vb * inv_nmat;
            }
        }

        /* Coupled 3D XY sweeps to measure exact dE_XY(K_cur) */
        memset(dE_acc, 0, (size_t)Nb * sizeof(double));
        for (int s_i = 0; s_i < n_sw_ep; ++s_i) {
            mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert,
                             K_eq, K_cur, beta_eq, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sx = (xp * L + y) * L + z, sy = (x * L + yp) * L + z, sz = (x * L + y) * L + zp;
                        double cr0 = c_ref[s], sr0 = s_ref[s], cp0 = c_pert[s], sp0 = s_pert[s];
                        dE_acc[3 * s + 0] += (c_pert[sx]*cp0 + s_pert[sx]*sp0) - (c_ref[sx]*cr0 + s_ref[sx]*sr0);
                        dE_acc[3 * s + 1] += (c_pert[sy]*cp0 + s_pert[sy]*sp0) - (c_ref[sy]*cr0 + s_ref[sy]*sr0);
                        dE_acc[3 * s + 2] += (c_pert[sz]*cp0 + s_pert[sz]*sp0) - (c_ref[sz]*cr0 + s_ref[sz]*sr0);
                    }
                }
            }
        }

        /* Compute exact H_bef and instantaneous g_inst(q) for exact jump-work identity */
        double H_bef = 0.0;
        memset(g_inst, 0, (size_t)Nb * sizeof(double));
        matter_accum_g_and_energy(L, q, p, K_cur, M_site, mu2_site, native, K_eq, 1.0,
                                  g_inst, &H_bef, NULL, NULL, NULL, NULL);

        double inv_sw = 1.0 / (double)n_sw_ep;
        double w_jump = 0.0;
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_inf + dE_acc[e] * inv_sw - g_ep[e];
            double ke = K_cur[e];
            double Rk = bessel_R_U1(ke);
            double dk = eta_clr * dt_ep * (c_used * Rk - ke * (1.0 / 3.0));
            double kn = ke + dk;
            if (kn < 0.05) { dk = 0.05 - ke; kn = 0.05; }
            K_cur[e] = kn;
            w_jump += dk * g_inst[e];
            if (kn < min_K_live) min_K_live = kn;
            double adk = fabs(kn - K_eq);
            if (adk > max_abs_dK) max_abs_dK = adk;
        }
        compute_site_M(L, K_cur, inv_Keq, M_site);
        double H_aft = 0.0;
        matter_accum_g_and_energy(L, q, p, K_cur, M_site, mu2_site, native, K_eq, 0.0,
                                  NULL, &H_aft, NULL, NULL, NULL, NULL);
        double jerr = fabs((H_aft - H_bef) - w_jump) / fmax(H0, 1e-30);
        if (jerr > jump_err_max) jump_err_max = jerr;
        W_signed += w_jump;
        W_abs += fabs(w_jump);
        matter_force_only(L, q, K_cur, M_site, mu2_site, native, inv_Keq, f);

        if (ep >= n_eq_ep) {
            int pe = ep - n_eq_ep;
            for (int e = 0; e < Nb; ++e) {
                double ke = K_cur[e];
                K_mean_out[e] += ke;
                if (pe < half_prod) K_half1_out[e] += ke;
                else K_half2_out[e] += ke;
            }
            if (K_frames_out) {
                memcpy(K_frames_out + (size_t)pe * (size_t)Nb, K_cur, (size_t)Nb * sizeof(double));
            }
        }
    }

    double Hend = 0.0;
    matter_accum_g_and_energy(L, q, p, K_cur, M_site, mu2_site, native, K_eq, 0.0,
                              NULL, &Hend, NULL, NULL, NULL, NULL);
    double inv_p = 1.0 / (double)n_prod_ep;
    double inv_h1 = 1.0 / (double)half_prod;
    double inv_h2 = 1.0 / (double)(n_prod_ep - half_prod);
    for (int e = 0; e < Nb; ++e) {
        K_mean_out[e] *= inv_p;
        K_half1_out[e] *= inv_h1;
        K_half2_out[e] *= inv_h2;
    }
    stats_out[0] = H0;
    stats_out[1] = Hend;
    stats_out[2] = W_signed;
    stats_out[3] = W_abs;
    stats_out[4] = jump_err_max;
    stats_out[5] = euler_rel_max;
    stats_out[6] = sum_Kg_tot * inv_p;
    stats_out[7] = sum_Keqg_tot * inv_p;
    stats_out[8] = Vtot_tot * inv_p;
    stats_out[9] = Vb_tot * inv_p;
    stats_out[10] = min_K_live;
    stats_out[11] = max_abs_dK;

    free(th_ref); free(c_ref); free(s_ref); free(th_pert); free(c_pert); free(s_pert);
    free(K_cur); free(M_site); free(q); free(p); free(f); free(g_ep); free(g_inst); free(dE_acc);
    return 0;
}

/* Evolve a passive test probe directly on recorded time-varying K_frames[n_frames, 3*L^3] (H4). */
int run_passive_probe_on_history(
    int L, double K_eq, const double *K_frames, int n_frames,
    const double *q0, const double *p0, double mu, int native,
    double dt_mat, int n_mat_per_frame, double y_ref,
    double *out_stats /* [5]: H0, Hend, y0, yend, dPy_spec */
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double inv_Keq = 1.0 / K_eq;
    double *q = (double *)malloc((size_t)Ns * sizeof(double));
    double *p = (double *)malloc((size_t)Ns * sizeof(double));
    double *f = (double *)malloc((size_t)Ns * sizeof(double));
    double *M = (double *)malloc((size_t)Ns * sizeof(double));
    double *mu2 = (double *)malloc((size_t)Ns * sizeof(double));
    double *dk = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);
    memcpy(q, q0, (size_t)Ns * sizeof(double));
    memcpy(p, p0, (size_t)Ns * sizeof(double));
    for (int i = 0; i < Ns; ++i) mu2[i] = mu * mu;

    const double *Kf0 = K_frames;
    compute_site_M(L, Kf0, inv_Keq, M);
    double H0 = 0.0;
    matter_accum_g_and_energy(L, q, p, Kf0, M, mu2, native, K_eq, 0.0, NULL, &H0, NULL, NULL, NULL, NULL);
    double y0 = matter_unwrapped_centroid(L, q, p, Kf0, M, mu2, native, inv_Keq, 1, y_ref);
    double Py0 = -dot_Dy_scalar(L, dk, p, q);

    for (int fr = 0; fr < n_frames; ++fr) {
        const double *Kf = K_frames + (size_t)fr * (size_t)Nb;
        compute_site_M(L, Kf, inv_Keq, M);
        matter_force_only(L, q, Kf, M, mu2, native, inv_Keq, f);
        for (int st = 0; st < n_mat_per_frame; ++st) {
            for (int i = 0; i < Ns; ++i) { p[i] += 0.5 * dt_mat * f[i]; q[i] += dt_mat * p[i]; }
            matter_force_only(L, q, Kf, M, mu2, native, inv_Keq, f);
            for (int i = 0; i < Ns; ++i) p[i] += 0.5 * dt_mat * f[i];
        }
    }
    const double *Klast = K_frames + (size_t)(n_frames - 1) * (size_t)Nb;
    double Hend = 0.0;
    matter_accum_g_and_energy(L, q, p, Klast, M, mu2, native, K_eq, 0.0, NULL, &Hend, NULL, NULL, NULL, NULL);
    double yend = matter_unwrapped_centroid(L, q, p, Klast, M, mu2, native, inv_Keq, 1, y_ref);
    double Pye = -dot_Dy_scalar(L, dk, p, q);

    out_stats[0] = H0;
    out_stats[1] = Hend;
    out_stats[2] = y0;
    out_stats[3] = yend;
    out_stats[4] = Pye - Py0;
    free(q); free(p); free(f); free(M); free(mu2); free(dk);
    return 0;
}

/* ============================================================================
 * 7. Pillar 2A: Two Unpinned Free Bodies in Live 3D XY MC + Bessel CLR
 *    (src_mask == 0; supports (fbA, fbB, natA, natB) switches on identical Philox stream!)
 * ============================================================================ */

int run_live_two_body_open(
    int L, double K_eq, double c_inf, double beta_eq, double eta_clr, double dt_ep,
    const double *qA0, const double *pA0, double muA, int natA, int fbA, double yA_ref,
    const double *qB0, const double *pB0, double muB, int natB, int fbB, double yB_ref,
    double dt_mat, int n_mat_per_ep,
    int n_therm, int n_ep, int n_sw_ep, int n_or,
    uint32_t k0, uint32_t k1,
    double *stats_out /* [16]: HA0, HAe, HB0, HBe, yA0, yAe, yB0, yBe,
                               PA0, PAe, PB0, PBe, jumpA_err, jumpB_err, min_K, rms_dK */
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double inv_Keq = 1.0 / K_eq;
    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_ref   = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_ref   = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_pert  = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_pert  = (double *)calloc((size_t)Ns, sizeof(double));
    double *K_cur   = (double *)malloc((size_t)Nb * sizeof(double));
    double *M_site  = (double *)malloc((size_t)Ns * sizeof(double));
    double *qA = (double *)malloc((size_t)Ns * sizeof(double));
    double *pA = (double *)malloc((size_t)Ns * sizeof(double));
    double *fA = (double *)malloc((size_t)Ns * sizeof(double));
    double *qB = (double *)malloc((size_t)Ns * sizeof(double));
    double *pB = (double *)malloc((size_t)Ns * sizeof(double));
    double *fB = (double *)malloc((size_t)Ns * sizeof(double));
    double *mu2A = (double *)malloc((size_t)Ns * sizeof(double));
    double *mu2B = (double *)malloc((size_t)Ns * sizeof(double));
    double *g_ep = (double *)malloc((size_t)Nb * sizeof(double));
    double *gA_i = (double *)malloc((size_t)Nb * sizeof(double));
    double *gB_i = (double *)malloc((size_t)Nb * sizeof(double));
    double *dE_acc = (double *)malloc((size_t)Nb * sizeof(double));
    double *dk = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);

    for (int s = 0; s < Ns; ++s) {
        c_ref[s] = 1.0; c_pert[s] = 1.0;
        mu2A[s] = muA * muA; mu2B[s] = muB * muB;
    }
    for (int e = 0; e < Nb; ++e) K_cur[e] = K_eq;
    memcpy(qA, qA0, (size_t)Ns * sizeof(double));
    memcpy(pA, pA0, (size_t)Ns * sizeof(double));
    memcpy(qB, qB0, (size_t)Ns * sizeof(double));
    memcpy(pB, pB0, (size_t)Ns * sizeof(double));

    uint32_t sw = 0;
    for (int i = 0; i < n_therm; ++i) {
        mc_sweep_single(L, th_ref, c_ref, s_ref, K_cur, beta_eq, n_or, k0, k1, sw++);
    }
    memcpy(th_pert, th_ref, (size_t)Ns * sizeof(double));
    memcpy(c_pert,  c_ref,  (size_t)Ns * sizeof(double));
    memcpy(s_pert,  s_ref,  (size_t)Ns * sizeof(double));

    compute_site_M(L, K_cur, inv_Keq, M_site);
    double HA0 = 0.0, HB0 = 0.0;
    matter_accum_g_and_energy(L, qA, pA, K_cur, M_site, mu2A, natA, K_eq, 0.0, NULL, &HA0, NULL, NULL, NULL, NULL);
    matter_accum_g_and_energy(L, qB, pB, K_cur, M_site, mu2B, natB, K_eq, 0.0, NULL, &HB0, NULL, NULL, NULL, NULL);
    double yA0 = matter_unwrapped_centroid(L, qA, pA, K_cur, M_site, mu2A, natA, inv_Keq, 1, yA_ref);
    double yB0 = matter_unwrapped_centroid(L, qB, pB, K_cur, M_site, mu2B, natB, inv_Keq, 1, yB_ref);
    double PA0 = -dot_Dy_scalar(L, dk, pA, qA);
    double PB0 = -dot_Dy_scalar(L, dk, pB, qB);
    double PA_prev = PA0, PB_prev = PB0;
    double int_PA = 0.0, int_PB = 0.0;

    matter_force_only(L, qA, K_cur, M_site, mu2A, natA, inv_Keq, fA);
    matter_force_only(L, qB, K_cur, M_site, mu2B, natB, inv_Keq, fB);

    double jumpA_max = 0.0, jumpB_max = 0.0, min_K = K_eq;
    double inv_nmat = 1.0 / (double)n_mat_per_ep;
    double inv_sw = 1.0 / (double)n_sw_ep;

    for (int ep = 0; ep < n_ep; ++ep) {
        memset(g_ep, 0, (size_t)Nb * sizeof(double));
        for (int st = 0; st < n_mat_per_ep; ++st) {
            for (int i = 0; i < Ns; ++i) {
                pA[i] += 0.5 * dt_mat * fA[i]; qA[i] += dt_mat * pA[i];
                pB[i] += 0.5 * dt_mat * fB[i]; qB[i] += dt_mat * pB[i];
            }
            matter_force_only(L, qA, K_cur, M_site, mu2A, natA, inv_Keq, fA);
            matter_force_only(L, qB, K_cur, M_site, mu2B, natB, inv_Keq, fB);
            for (int i = 0; i < Ns; ++i) {
                pA[i] += 0.5 * dt_mat * fA[i];
                pB[i] += 0.5 * dt_mat * fB[i];
            }
            if (fbA) matter_accum_g_and_energy(L, qA, NULL, K_cur, M_site, mu2A, natA, K_eq, inv_nmat, g_ep, NULL, NULL, NULL, NULL, NULL);
            if (fbB) matter_accum_g_and_energy(L, qB, NULL, K_cur, M_site, mu2B, natB, K_eq, inv_nmat, g_ep, NULL, NULL, NULL, NULL, NULL);
        }

        memset(dE_acc, 0, (size_t)Nb * sizeof(double));
        for (int s_i = 0; s_i < n_sw_ep; ++s_i) {
            mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert,
                             K_eq, K_cur, beta_eq, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sx = (xp * L + y) * L + z, sy = (x * L + yp) * L + z, sz = (x * L + y) * L + zp;
                        double cr0 = c_ref[s], sr0 = s_ref[s], cp0 = c_pert[s], sp0 = s_pert[s];
                        dE_acc[3 * s + 0] += (c_pert[sx]*cp0 + s_pert[sx]*sp0) - (c_ref[sx]*cr0 + s_ref[sx]*sr0);
                        dE_acc[3 * s + 1] += (c_pert[sy]*cp0 + s_pert[sy]*sp0) - (c_ref[sy]*cr0 + s_ref[sy]*sr0);
                        dE_acc[3 * s + 2] += (c_pert[sz]*cp0 + s_pert[sz]*sp0) - (c_ref[sz]*cr0 + s_ref[sz]*sr0);
                    }
                }
            }
        }

        double HA_b = 0.0, HB_b = 0.0;
        memset(gA_i, 0, (size_t)Nb * sizeof(double));
        memset(gB_i, 0, (size_t)Nb * sizeof(double));
        matter_accum_g_and_energy(L, qA, pA, K_cur, M_site, mu2A, natA, K_eq, 1.0, gA_i, &HA_b, NULL, NULL, NULL, NULL);
        matter_accum_g_and_energy(L, qB, pB, K_cur, M_site, mu2B, natB, K_eq, 1.0, gB_i, &HB_b, NULL, NULL, NULL, NULL);

        double wA = 0.0, wB = 0.0;
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_inf + dE_acc[e] * inv_sw - g_ep[e];
            double ke = K_cur[e];
            double Rk = bessel_R_U1(ke);
            double dke = eta_clr * dt_ep * (c_used * Rk - ke * (1.0 / 3.0));
            double kn = ke + dke;
            if (kn < 0.05) { dke = 0.05 - ke; kn = 0.05; }
            K_cur[e] = kn;
            wA += dke * gA_i[e];
            wB += dke * gB_i[e];
            if (kn < min_K) min_K = kn;
        }
        compute_site_M(L, K_cur, inv_Keq, M_site);
        double HA_a = 0.0, HB_a = 0.0;
        matter_accum_g_and_energy(L, qA, pA, K_cur, M_site, mu2A, natA, K_eq, 0.0, NULL, &HA_a, NULL, NULL, NULL, NULL);
        matter_accum_g_and_energy(L, qB, pB, K_cur, M_site, mu2B, natB, K_eq, 0.0, NULL, &HB_a, NULL, NULL, NULL, NULL);
        double ja = fabs((HA_a - HA_b) - wA) / fmax(HA0, 1e-30);
        double jb = fabs((HB_a - HB_b) - wB) / fmax(HB0, 1e-30);
        if (ja > jumpA_max) jumpA_max = ja;
        if (jb > jumpB_max) jumpB_max = jb;
        matter_force_only(L, qA, K_cur, M_site, mu2A, natA, inv_Keq, fA);
        matter_force_only(L, qB, K_cur, M_site, mu2B, natB, inv_Keq, fB);
        double PA_cur = -dot_Dy_scalar(L, dk, pA, qA);
        double PB_cur = -dot_Dy_scalar(L, dk, pB, qB);
        int_PA += 0.5 * (PA_prev + PA_cur) * dt_ep;
        int_PB += 0.5 * (PB_prev + PB_cur) * dt_ep;
        PA_prev = PA_cur;
        PB_prev = PB_cur;
    }

    double HAe = 0.0, HBe = 0.0;
    matter_accum_g_and_energy(L, qA, pA, K_cur, M_site, mu2A, natA, K_eq, 0.0, NULL, &HAe, NULL, NULL, NULL, NULL);
    matter_accum_g_and_energy(L, qB, pB, K_cur, M_site, mu2B, natB, K_eq, 0.0, NULL, &HBe, NULL, NULL, NULL, NULL);
    double yAe = matter_unwrapped_centroid(L, qA, pA, K_cur, M_site, mu2A, natA, inv_Keq, 1, yA_ref);
    double yBe = matter_unwrapped_centroid(L, qB, pB, K_cur, M_site, mu2B, natB, inv_Keq, 1, yB_ref);
    double PAe = PA_prev;
    double PBe = PB_prev;
    double dk2 = 0.0;
    for (int e = 0; e < Nb; ++e) { double d = K_cur[e] - K_eq; dk2 += d * d; }

    stats_out[0] = HA0; stats_out[1] = HAe; stats_out[2] = HB0; stats_out[3] = HBe;
    stats_out[4] = yA0; stats_out[5] = yAe; stats_out[6] = yB0; stats_out[7] = yBe;
    stats_out[8] = PA0; stats_out[9] = PAe; stats_out[10] = PB0; stats_out[11] = PBe;
    stats_out[12] = jumpA_max; stats_out[13] = jumpB_max;
    stats_out[14] = min_K; stats_out[15] = sqrt(dk2 / (double)Nb);
    stats_out[16] = int_PA; stats_out[17] = int_PB;

    free(th_ref); free(c_ref); free(s_ref); free(th_pert); free(c_pert); free(s_pert);
    free(K_cur); free(M_site); free(qA); free(pA); free(fA); free(qB); free(pB); free(fB);
    free(mu2A); free(mu2B); free(g_ep); free(gA_i); free(gB_i); free(dE_acc); free(dk);
    return 0;
}

/* ============================================================================
 * 8. Pillar 2B: Open Retarded Wake Drag (Live 3D XY MC + CLR AND Det Comparator)
 *    Locked physical epoch duration dt_ep; internal n_sub CLR steps for high eta!
 * ============================================================================ */

/* Helper: spatial trailing wake dipole along x relative to packet centroid x_c:
 * positive when bowl depth (K_eq - K) sits behind the packet (x < x_c for +kx). */
static double compute_wake_dipole_x(int L, const double *K, double K_eq, double x_c) {
    double halfL = 0.5 * (double)L;
    double num = 0.0, den = 0.0;
    for (int x = 0; x < L; ++x) {
        double dx = (double)x - x_c;
        while (dx >  halfL) dx -= (double)L;
        while (dx < -halfL) dx += (double)L;
        int xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                double kloc = (K[3*s+0] + K[3*((xm*L+y)*L+z)+0]
                             + K[3*s+1] + K[3*((x*L+ym)*L+z)+1]
                             + K[3*s+2] + K[3*((x*L+y)*L+zm)+2]) * (1.0 / 6.0);
                double depth = K_eq - kloc;
                /* Negative dx means behind a +x mover -> -dx * depth > 0 is trailing wake */
                num += (-dx) * depth;
                den += fabs(depth);
            }
        }
    }
    return (den > 1e-20) ? (num / den) : 0.0;
}

/* Live 3D XY MC + Bessel CLR wake drag run (paired fb_on=1 vs fb_on=0 on exact same Philox stream). */
int run_open_wake_mc(
    int L, double K_eq, double c_inf, double beta_eq, double eta_clr,
    double dt_ep, int n_ep, int n_sub_clr, int n_mat_per_sub,
    const double *q0, const double *p0, double mu, int fb_on, double x_ref,
    int n_therm, int n_sw_sub, int n_or, uint32_t k0, uint32_t k1,
    double *out_stats /* [7]: H0, Hend, Px0, Pxe, x0, xe, wake_dipole_end */
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double inv_Keq = 1.0 / K_eq;
    double dt_sub = dt_ep / (double)n_sub_clr;
    double dt_mat = dt_sub / (double)n_mat_per_sub;

    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_ref   = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_ref   = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_pert  = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_pert  = (double *)calloc((size_t)Ns, sizeof(double));
    double *K_cur   = (double *)malloc((size_t)Nb * sizeof(double));
    double *M_site  = (double *)malloc((size_t)Ns * sizeof(double));
    double *q       = (double *)malloc((size_t)Ns * sizeof(double));
    double *p       = (double *)malloc((size_t)Ns * sizeof(double));
    double *f       = (double *)malloc((size_t)Ns * sizeof(double));
    double *mu2     = (double *)malloc((size_t)Ns * sizeof(double));
    double *g_sub   = (double *)malloc((size_t)Nb * sizeof(double));
    double *dE_acc  = (double *)malloc((size_t)Nb * sizeof(double));
    double *dk      = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);

    for (int s = 0; s < Ns; ++s) { c_ref[s] = 1.0; c_pert[s] = 1.0; mu2[s] = mu * mu; }
    for (int e = 0; e < Nb; ++e) K_cur[e] = K_eq;
    memcpy(q, q0, (size_t)Ns * sizeof(double));
    memcpy(p, p0, (size_t)Ns * sizeof(double));

    uint32_t sw = 0;
    for (int i = 0; i < n_therm; ++i) {
        mc_sweep_single(L, th_ref, c_ref, s_ref, K_cur, beta_eq, n_or, k0, k1, sw++);
    }
    memcpy(th_pert, th_ref, (size_t)Ns * sizeof(double));
    memcpy(c_pert,  c_ref,  (size_t)Ns * sizeof(double));
    memcpy(s_pert,  s_ref,  (size_t)Ns * sizeof(double));

    compute_site_M(L, K_cur, inv_Keq, M_site);
    double H0 = 0.0;
    matter_accum_g_and_energy(L, q, p, K_cur, M_site, mu2, 1, K_eq, 0.0, NULL, &H0, NULL, NULL, NULL, NULL);
    double Px0 = -dot_Dx_scalar(L, dk, p, q);
    double x0 = matter_unwrapped_centroid(L, q, p, K_cur, M_site, mu2, 1, inv_Keq, 0, x_ref);
    matter_force_only(L, q, K_cur, M_site, mu2, 1, inv_Keq, f);

    double inv_nm = 1.0 / (double)n_mat_per_sub;
    double inv_sw = 1.0 / (double)n_sw_sub;
    int tot_sub = n_ep * n_sub_clr;
    double min_K = K_eq;

    for (int sb = 0; sb < tot_sub; ++sb) {
        memset(g_sub, 0, (size_t)Nb * sizeof(double));
        for (int st = 0; st < n_mat_per_sub; ++st) {
            for (int i = 0; i < Ns; ++i) { p[i] += 0.5 * dt_mat * f[i]; q[i] += dt_mat * p[i]; }
            matter_force_only(L, q, K_cur, M_site, mu2, 1, inv_Keq, f);
            for (int i = 0; i < Ns; ++i) p[i] += 0.5 * dt_mat * f[i];
            if (fb_on) matter_accum_g_and_energy(L, q, NULL, K_cur, M_site, mu2, 1, K_eq, inv_nm, g_sub, NULL, NULL, NULL, NULL, NULL);
        }
        memset(dE_acc, 0, (size_t)Nb * sizeof(double));
        for (int s_i = 0; s_i < n_sw_sub; ++s_i) {
            mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert,
                             K_eq, K_cur, beta_eq, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sx = (xp * L + y) * L + z, sy = (x * L + yp) * L + z, sz = (x * L + y) * L + zp;
                        double cr0 = c_ref[s], sr0 = s_ref[s], cp0 = c_pert[s], sp0 = s_pert[s];
                        dE_acc[3 * s + 0] += (c_pert[sx]*cp0 + s_pert[sx]*sp0) - (c_ref[sx]*cr0 + s_ref[sx]*sr0);
                        dE_acc[3 * s + 1] += (c_pert[sy]*cp0 + s_pert[sy]*sp0) - (c_ref[sy]*cr0 + s_ref[sy]*sr0);
                        dE_acc[3 * s + 2] += (c_pert[sz]*cp0 + s_pert[sz]*sp0) - (c_ref[sz]*cr0 + s_ref[sz]*sr0);
                    }
                }
            }
        }
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_inf + dE_acc[e] * inv_sw - g_sub[e];
            double ke = K_cur[e];
            double kn = ke + eta_clr * dt_sub * (c_used * bessel_R_U1(ke) - ke * (1.0 / 3.0));
            if (kn < 0.05) kn = 0.05;
            K_cur[e] = kn;
            if (kn < min_K) min_K = kn;
        }
        compute_site_M(L, K_cur, inv_Keq, M_site);
        matter_force_only(L, q, K_cur, M_site, mu2, 1, inv_Keq, f);
    }

    double Hend = 0.0;
    matter_accum_g_and_energy(L, q, p, K_cur, M_site, mu2, 1, K_eq, 0.0, NULL, &Hend, NULL, NULL, NULL, NULL);
    double Pxe = -dot_Dx_scalar(L, dk, p, q);
    double xe = matter_unwrapped_centroid(L, q, p, K_cur, M_site, mu2, 1, inv_Keq, 0, x_ref);
    double dip = compute_wake_dipole_x(L, K_cur, K_eq, xe);

    out_stats[0] = H0; out_stats[1] = Hend;
    out_stats[2] = Px0; out_stats[3] = Pxe;
    out_stats[4] = x0; out_stats[5] = xe;
    out_stats[6] = dip; out_stats[7] = min_K;

    free(th_ref); free(c_ref); free(s_ref); free(th_pert); free(c_pert); free(s_pert);
    free(K_cur); free(M_site); free(q); free(p); free(f); free(mu2); free(g_sub); free(dE_acc); free(dk);
    return 0;
}

/* Shared fb_on=0 thermal wake baseline: advances both +kx and -kx passive packets simultaneously
 * on the exact same live 3D XY MC + CLR thermal lattice (bit-identical to two fb_on=0 runs, 25% faster). */
int run_open_wake_mc_off_pair(
    int L, double K_eq, double c_inf, double beta_eq, double eta_clr,
    double dt_ep, int n_ep, int n_sub_clr, int n_mat_per_sub,
    const double *qp0, const double *pp0,
    const double *qm0, const double *pm0, double mu, double x_ref,
    int n_therm, int n_sw_sub, int n_or, uint32_t k0, uint32_t k1,
    double *out_pos, double *out_neg /* each [8] */
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double inv_Keq = 1.0 / K_eq;
    double dt_sub = dt_ep / (double)n_sub_clr;
    double dt_mat = dt_sub / (double)n_mat_per_sub;

    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_ref   = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_ref   = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_pert  = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_pert  = (double *)calloc((size_t)Ns, sizeof(double));
    double *K_cur   = (double *)malloc((size_t)Nb * sizeof(double));
    double *M_site  = (double *)malloc((size_t)Ns * sizeof(double));
    double *qp = (double *)malloc((size_t)Ns * sizeof(double));
    double *pp = (double *)malloc((size_t)Ns * sizeof(double));
    double *fp = (double *)malloc((size_t)Ns * sizeof(double));
    double *qm = (double *)malloc((size_t)Ns * sizeof(double));
    double *pm = (double *)malloc((size_t)Ns * sizeof(double));
    double *fm = (double *)malloc((size_t)Ns * sizeof(double));
    double *mu2 = (double *)malloc((size_t)Ns * sizeof(double));
    double *dE_acc = (double *)malloc((size_t)Nb * sizeof(double));
    double *dk = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);

    for (int s = 0; s < Ns; ++s) { c_ref[s] = 1.0; c_pert[s] = 1.0; mu2[s] = mu * mu; }
    for (int e = 0; e < Nb; ++e) K_cur[e] = K_eq;
    memcpy(qp, qp0, (size_t)Ns * sizeof(double)); memcpy(pp, pp0, (size_t)Ns * sizeof(double));
    memcpy(qm, qm0, (size_t)Ns * sizeof(double)); memcpy(pm, pm0, (size_t)Ns * sizeof(double));

    uint32_t sw = 0;
    for (int i = 0; i < n_therm; ++i) {
        mc_sweep_single(L, th_ref, c_ref, s_ref, K_cur, beta_eq, n_or, k0, k1, sw++);
    }
    memcpy(th_pert, th_ref, (size_t)Ns * sizeof(double));
    memcpy(c_pert,  c_ref,  (size_t)Ns * sizeof(double));
    memcpy(s_pert,  s_ref,  (size_t)Ns * sizeof(double));

    compute_site_M(L, K_cur, inv_Keq, M_site);
    double Hp0 = 0.0, Hm0 = 0.0;
    matter_accum_g_and_energy(L, qp, pp, K_cur, M_site, mu2, 1, K_eq, 0.0, NULL, &Hp0, NULL, NULL, NULL, NULL);
    matter_accum_g_and_energy(L, qm, pm, K_cur, M_site, mu2, 1, K_eq, 0.0, NULL, &Hm0, NULL, NULL, NULL, NULL);
    double Pxp0 = -dot_Dx_scalar(L, dk, pp, qp), Pxm0 = -dot_Dx_scalar(L, dk, pm, qm);
    double xp0 = matter_unwrapped_centroid(L, qp, pp, K_cur, M_site, mu2, 1, inv_Keq, 0, x_ref);
    double xm0 = matter_unwrapped_centroid(L, qm, pm, K_cur, M_site, mu2, 1, inv_Keq, 0, x_ref);
    matter_force_only(L, qp, K_cur, M_site, mu2, 1, inv_Keq, fp);
    matter_force_only(L, qm, K_cur, M_site, mu2, 1, inv_Keq, fm);

    double inv_sw = 1.0 / (double)n_sw_sub;
    int tot_sub = n_ep * n_sub_clr;
    double min_K = K_eq;

    for (int sb = 0; sb < tot_sub; ++sb) {
        for (int st = 0; st < n_mat_per_sub; ++st) {
            for (int i = 0; i < Ns; ++i) {
                pp[i] += 0.5 * dt_mat * fp[i]; qp[i] += dt_mat * pp[i];
                pm[i] += 0.5 * dt_mat * fm[i]; qm[i] += dt_mat * pm[i];
            }
            matter_force_only(L, qp, K_cur, M_site, mu2, 1, inv_Keq, fp);
            matter_force_only(L, qm, K_cur, M_site, mu2, 1, inv_Keq, fm);
            for (int i = 0; i < Ns; ++i) { pp[i] += 0.5 * dt_mat * fp[i]; pm[i] += 0.5 * dt_mat * fm[i]; }
        }
        memset(dE_acc, 0, (size_t)Nb * sizeof(double));
        for (int s_i = 0; s_i < n_sw_sub; ++s_i) {
            mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert,
                             K_eq, K_cur, beta_eq, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp_i = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp_i = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp_i = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sx = (xp_i * L + y) * L + z, sy = (x * L + yp_i) * L + z, sz = (x * L + y) * L + zp_i;
                        double cr0 = c_ref[s], sr0 = s_ref[s], cp0 = c_pert[s], sp0 = s_pert[s];
                        dE_acc[3 * s + 0] += (c_pert[sx]*cp0 + s_pert[sx]*sp0) - (c_ref[sx]*cr0 + s_ref[sx]*sr0);
                        dE_acc[3 * s + 1] += (c_pert[sy]*cp0 + s_pert[sy]*sp0) - (c_ref[sy]*cr0 + s_ref[sy]*sr0);
                        dE_acc[3 * s + 2] += (c_pert[sz]*cp0 + s_pert[sz]*sp0) - (c_ref[sz]*cr0 + s_ref[sz]*sr0);
                    }
                }
            }
        }
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_inf + dE_acc[e] * inv_sw;
            double ke = K_cur[e];
            double kn = ke + eta_clr * dt_sub * (c_used * bessel_R_U1(ke) - ke * (1.0 / 3.0));
            if (kn < 0.05) kn = 0.05;
            K_cur[e] = kn;
            if (kn < min_K) min_K = kn;
        }
        compute_site_M(L, K_cur, inv_Keq, M_site);
        matter_force_only(L, qp, K_cur, M_site, mu2, 1, inv_Keq, fp);
        matter_force_only(L, qm, K_cur, M_site, mu2, 1, inv_Keq, fm);
    }

    double Hpe = 0.0, Hme = 0.0;
    matter_accum_g_and_energy(L, qp, pp, K_cur, M_site, mu2, 1, K_eq, 0.0, NULL, &Hpe, NULL, NULL, NULL, NULL);
    matter_accum_g_and_energy(L, qm, pm, K_cur, M_site, mu2, 1, K_eq, 0.0, NULL, &Hme, NULL, NULL, NULL, NULL);
    double Pxpe = -dot_Dx_scalar(L, dk, pp, qp), Pxme = -dot_Dx_scalar(L, dk, pm, qm);
    double xpe = matter_unwrapped_centroid(L, qp, pp, K_cur, M_site, mu2, 1, inv_Keq, 0, x_ref);
    double xme = matter_unwrapped_centroid(L, qm, pm, K_cur, M_site, mu2, 1, inv_Keq, 0, x_ref);
    out_pos[0] = Hp0; out_pos[1] = Hpe; out_pos[2] = Pxp0; out_pos[3] = Pxpe;
    out_pos[4] = xp0; out_pos[5] = xpe; out_pos[6] = 0.0; out_pos[7] = min_K;
    out_neg[0] = Hm0; out_neg[1] = Hme; out_neg[2] = Pxm0; out_neg[3] = Pxme;
    out_neg[4] = xm0; out_neg[5] = xme; out_neg[6] = 0.0; out_neg[7] = min_K;

    free(th_ref); free(c_ref); free(s_ref); free(th_pert); free(c_pert); free(s_pert);
    free(K_cur); free(M_site); free(qp); free(pp); free(fp); free(qm); free(pm); free(fm);
    free(mu2); free(dE_acc); free(dk);
    return 0;
}

/* Deterministic calibrated overdamped CLR comparator for G7 (same U_CLR potential as Pillar 3!). */
int run_open_wake_det(
    int L, double K_eq, double c_inf, double g_b, double g_s, double k_s,
    double eta_clr, double dt_ep, int n_ep, int n_sub_clr, int n_mat_per_sub,
    const double *q0, const double *p0, double mu, int fb_on, double x_ref,
    double *out_stats /* [7]: H0, Hend, Px0, Pxe, x0, xe, wake_dipole_end */
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double inv_Keq = 1.0 / K_eq;
    double dt_sub = dt_ep / (double)n_sub_clr;
    double dt_mat = dt_sub / (double)n_mat_per_sub;

    double *K_cur  = (double *)malloc((size_t)Nb * sizeof(double));
    double *fK     = (double *)malloc((size_t)Nb * sizeof(double));
    double *M_site = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_buf  = (double *)malloc((size_t)Ns * sizeof(double));
    double *l_buf  = (double *)malloc((size_t)Ns * sizeof(double));
    double *q      = (double *)malloc((size_t)Ns * sizeof(double));
    double *p      = (double *)malloc((size_t)Ns * sizeof(double));
    double *f      = (double *)malloc((size_t)Ns * sizeof(double));
    double *mu2    = (double *)malloc((size_t)Ns * sizeof(double));
    double *g_sub  = (double *)malloc((size_t)Nb * sizeof(double));
    double *dk     = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);

    for (int s = 0; s < Ns; ++s) mu2[s] = mu * mu;
    for (int e = 0; e < Nb; ++e) K_cur[e] = K_eq;
    memcpy(q, q0, (size_t)Ns * sizeof(double));
    memcpy(p, p0, (size_t)Ns * sizeof(double));

    compute_site_M(L, K_cur, inv_Keq, M_site);
    double H0 = 0.0;
    matter_accum_g_and_energy(L, q, p, K_cur, M_site, mu2, 1, K_eq, 0.0, NULL, &H0, NULL, NULL, NULL, NULL);
    double Px0 = -dot_Dx_scalar(L, dk, p, q);
    double x0 = matter_unwrapped_centroid(L, q, p, K_cur, M_site, mu2, 1, inv_Keq, 0, x_ref);
    matter_force_only(L, q, K_cur, M_site, mu2, 1, inv_Keq, f);

    double inv_nm = 1.0 / (double)n_mat_per_sub;
    int tot_sub = n_ep * n_sub_clr;

    for (int sb = 0; sb < tot_sub; ++sb) {
        memset(g_sub, 0, (size_t)Nb * sizeof(double));
        for (int st = 0; st < n_mat_per_sub; ++st) {
            for (int i = 0; i < Ns; ++i) { p[i] += 0.5 * dt_mat * f[i]; q[i] += dt_mat * p[i]; }
            matter_force_only(L, q, K_cur, M_site, mu2, 1, inv_Keq, f);
            for (int i = 0; i < Ns; ++i) p[i] += 0.5 * dt_mat * f[i];
            if (fb_on) matter_accum_g_and_energy(L, q, NULL, K_cur, M_site, mu2, 1, K_eq, inv_nm, g_sub, NULL, NULL, NULL, NULL, NULL);
        }
        /* fK[e] = -dU_CLR/dK_e = c_eff(K) - F(K); weighted CLR flow: dK/dt = eta*R(K)*(fK - g) */
        compute_U_clr_force_and_energy(L, K_cur, K_eq, c_inf, g_b, g_s, k_s, s_buf, l_buf, fK, NULL, 0);
        for (int e = 0; e < Nb; ++e) {
            double ke = K_cur[e];
            double kn = ke + eta_clr * dt_sub * bessel_R_U1(ke) * (fK[e] - g_sub[e]);
            if (kn < 0.05) kn = 0.05;
            K_cur[e] = kn;
        }
        compute_site_M(L, K_cur, inv_Keq, M_site);
        matter_force_only(L, q, K_cur, M_site, mu2, 1, inv_Keq, f);
    }

    double Hend = 0.0;
    matter_accum_g_and_energy(L, q, p, K_cur, M_site, mu2, 1, K_eq, 0.0, NULL, &Hend, NULL, NULL, NULL, NULL);
    double Pxe = -dot_Dx_scalar(L, dk, p, q);
    double xe = matter_unwrapped_centroid(L, q, p, K_cur, M_site, mu2, 1, inv_Keq, 0, x_ref);
    double dip = compute_wake_dipole_x(L, K_cur, K_eq, xe);

    out_stats[0] = H0; out_stats[1] = Hend;
    out_stats[2] = Px0; out_stats[3] = Pxe;
    out_stats[4] = x0; out_stats[5] = xe;
    out_stats[6] = dip;

    free(K_cur); free(fK); free(M_site); free(s_buf); free(l_buf);
    free(q); free(p); free(f); free(mu2); free(g_sub); free(dk);
    return 0;
}

/* ============================================================================
 * 9. Pillar 3: Autonomous Closed Hamiltonian H_closed (4th-Order Yoshida)
 *    H_closed = H_A(qA,pA,K) + H_B(qB,pB,K) + sum_e Pi_e^2/(2*m_K) + U_CLR(K)
 *    Tracks exact kick-drift spectral momentum residual R_kick at EVERY substep!
 * ============================================================================ */

/* Exact y-axis Nyquist (m=L/2) & high-frequency (|q_y| >= 2*pi/3) power fractions in C99.
 * Matches numpy high_freq_and_nyquist_occupancy(arr, axis=1) to ~1e-15. */
static void field_occ_y(int L, const double *arr, int n_comp, double offset,
                        double *nyq_out, double *hi_out) {
    int half = L / 2;
    int m_lo = (L + 2) / 3; /* smallest integer m >= L/3 (exact match to q_m >= 2*pi/3 - 1e-12) */
    while (m_lo > 0 && (double)(m_lo - 1) >= (double)L / 3.0 - 1e-12) m_lo--;
    double tot_sq = 0.0, nyq_p = 0.0, hi_p = 0.0;
    /* Precompute cos/sin for m in [m_lo, half - 1] */
    int n_m = (half > m_lo) ? (half - m_lo) : 0;
    double cs_tbl[64][64], sn_tbl[64][64];
    for (int im = 0; im < n_m; ++im) {
        double qm = 2.0 * M_PI * (double)(m_lo + im) / (double)L;
        for (int y = 0; y < L; ++y) { cs_tbl[im][y] = cos(qm * (double)y); sn_tbl[im][y] = sin(qm * (double)y); }
    }
    int row_stride = L * n_comp;
    int slab_stride = L * row_stride;
    for (int x = 0; x < L; ++x) {
        for (int z = 0; z < L; ++z) {
            for (int c = 0; c < n_comp; ++c) {
                double nyq_s = 0.0;
                double line[64];
                for (int y = 0; y < L; ++y) {
                    double v = arr[x * slab_stride + y * row_stride + z * n_comp + c] - offset;
                    line[y] = v;
                    tot_sq += v * v;
                    nyq_s += (y & 1) ? -v : v;
                }
                double np2 = nyq_s * nyq_s;
                if ((L & 1) == 0) { nyq_p += np2; hi_p += np2; }
                for (int im = 0; im < n_m; ++im) {
                    double re = 0.0, imv = 0.0;
                    for (int y = 0; y < L; ++y) {
                        re += cs_tbl[im][y] * line[y];
                        imv += sn_tbl[im][y] * line[y];
                    }
                    hi_p += 2.0 * (re * re + imv * imv);
                }
            }
        }
    }
    double tot_pwr = (double)L * tot_sq;
    if (tot_pwr <= 1e-30) { *nyq_out = 0.0; *hi_out = 0.0; }
    else { *nyq_out = nyq_p / tot_pwr; *hi_out = hi_p / tot_pwr; }
}

int run_closed_two_body_y4(
    int L, double K_eq, double c_inf, double g_b, double g_s, double k_s, double m_K,
    const double *qA0, const double *pA0, double muA, int natA, int fbA, double yA_ref,
    const double *qB0, const double *pB0, double muB, int natB, int fbB, double yB_ref,
    const double *K0_opt, const double *Pi0_opt,
    double dt, int n_steps, int track_rkick,
    const int *meas_steps, int n_meas,
    double *series_out,  /* [n_meas * 17]: step_t, H_tot, H_A, H_B, H_K,
                            yA, yB, PA, PB, PK, R_kick, max_abs_dK, min_K_run,
                            coord_nyq_max, coord_hi_max, mom_nyq_max, mom_hi_max */
    double *qA_end_out, double *pA_end_out,
    double *qB_end_out, double *pB_end_out,
    double *K_end_out,  double *Pi_end_out
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double inv_Keq = 1.0 / K_eq;
    double inv_mK = 1.0 / m_K;

    double *qA = (double *)malloc((size_t)Ns * sizeof(double));
    double *pA = (double *)malloc((size_t)Ns * sizeof(double));
    double *fA = (double *)malloc((size_t)Ns * sizeof(double));
    double *qB = (double *)malloc((size_t)Ns * sizeof(double));
    double *pB = (double *)malloc((size_t)Ns * sizeof(double));
    double *fB = (double *)malloc((size_t)Ns * sizeof(double));
    double *K  = (double *)malloc((size_t)Nb * sizeof(double));
    double *Pi = (double *)calloc((size_t)Nb, sizeof(double));
    double *fK = (double *)malloc((size_t)Nb * sizeof(double));
    double *g_tot = (double *)malloc((size_t)Nb * sizeof(double));
    double *M_site = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_buf  = (double *)malloc((size_t)Ns * sizeof(double));
    double *l_buf  = (double *)malloc((size_t)Ns * sizeof(double));
    double *mu2A   = (double *)malloc((size_t)Ns * sizeof(double));
    double *mu2B   = (double *)malloc((size_t)Ns * sizeof(double));
    double *dk     = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);

    memcpy(qA, qA0, (size_t)Ns * sizeof(double));
    memcpy(pA, pA0, (size_t)Ns * sizeof(double));
    memcpy(qB, qB0, (size_t)Ns * sizeof(double));
    memcpy(pB, pB0, (size_t)Ns * sizeof(double));
    if (K0_opt) memcpy(K, K0_opt, (size_t)Nb * sizeof(double));
    else for (int e = 0; e < Nb; ++e) K[e] = K_eq;
    if (Pi0_opt) memcpy(Pi, Pi0_opt, (size_t)Nb * sizeof(double));
    for (int i = 0; i < Ns; ++i) { mu2A[i] = muA * muA; mu2B[i] = muB * muB; }

    /* Exact 4th-order Yoshida KDK weights */
    const double cbrt2 = 1.25992104989487316476721060727822835;
    const double w1 = 1.0 / (2.0 - cbrt2);
    const double w0 = -cbrt2 / (2.0 - cbrt2);
    const double ck[4] = { 0.5 * w1, 0.5 * (w1 + w0), 0.5 * (w1 + w0), 0.5 * w1 };
    const double dk_w[3] = { w1, w0, w1 };

    #define COMPUTE_ALL_FORCES() do { \
        compute_site_M(L, K, inv_Keq, M_site); \
        matter_force_only(L, qA, K, M_site, mu2A, natA, inv_Keq, fA); \
        matter_force_only(L, qB, K, M_site, mu2B, natB, inv_Keq, fB); \
        compute_U_clr_force_and_energy(L, K, K_eq, c_inf, g_b, g_s, k_s, s_buf, l_buf, fK, NULL, 0); \
        memset(g_tot, 0, (size_t)Nb * sizeof(double)); \
        if (fbA) matter_accum_g_and_energy(L, qA, NULL, K, M_site, mu2A, natA, K_eq, 1.0, g_tot, NULL, NULL, NULL, NULL, NULL); \
        if (fbB) matter_accum_g_and_energy(L, qB, NULL, K, M_site, mu2B, natB, K_eq, 1.0, g_tot, NULL, NULL, NULL, NULL, NULL); \
        for (int e_ = 0; e_ < Nb; ++e_) fK[e_] -= g_tot[e_]; \
    } while(0)

    #define RECORD_MEAS(idx_m, step_num) do { \
        compute_site_M(L, K, inv_Keq, M_site); \
        double HA_ = 0.0, HB_ = 0.0, UK_ = 0.0, TK_ = 0.0; \
        matter_accum_g_and_energy(L, qA, pA, K, M_site, mu2A, natA, K_eq, 0.0, NULL, &HA_, NULL, NULL, NULL, NULL); \
        matter_accum_g_and_energy(L, qB, pB, K, M_site, mu2B, natB, K_eq, 0.0, NULL, &HB_, NULL, NULL, NULL, NULL); \
        compute_U_clr_force_and_energy(L, K, K_eq, c_inf, g_b, g_s, k_s, s_buf, l_buf, NULL, &UK_, 1); \
        double max_dk_ = 0.0; \
        for (int e_ = 0; e_ < Nb; ++e_) { \
            TK_ += 0.5 * inv_mK * Pi[e_] * Pi[e_]; \
            double ad = fabs(K[e_] - K_eq); \
            if (ad > max_dk_) max_dk_ = ad; \
            if (K[e_] < min_K_run) min_K_run = K[e_]; \
        } \
        double HK_ = TK_ + UK_; \
        double yA_ = matter_unwrapped_centroid(L, qA, pA, K, M_site, mu2A, natA, inv_Keq, 1, yA_ref); \
        double yB_ = matter_unwrapped_centroid(L, qB, pB, K, M_site, mu2B, natB, inv_Keq, 1, yB_ref); \
        double PA_ = -dot_Dy_scalar(L, dk, pA, qA); \
        double PB_ = -dot_Dy_scalar(L, dk, pB, qB); \
        double PK_ = -dot_Dy_bonds(L, dk, Pi, K); \
        double cn_ = 0.0, ch_ = 0.0, mn_ = 0.0, mh_ = 0.0; \
        if (track_rkick) { \
            double n1, h1, n2, h2, n3, h3; \
            field_occ_y(L, qA, 1, 0.0, &n1, &h1); \
            field_occ_y(L, qB, 1, 0.0, &n2, &h2); \
            field_occ_y(L, K,  3, K_eq, &n3, &h3); \
            cn_ = fmax(fmax(n1, n2), n3); ch_ = fmax(fmax(h1, h2), h3); \
            field_occ_y(L, pA, 1, 0.0, &n1, &h1); \
            field_occ_y(L, pB, 1, 0.0, &n2, &h2); \
            field_occ_y(L, Pi, 3, 0.0, &n3, &h3); \
            mn_ = fmax(fmax(n1, n2), n3); mh_ = fmax(fmax(h1, h2), h3); \
        } \
        double *row = series_out + (size_t)(idx_m) * 17; \
        row[0] = (double)(step_num) * dt; \
        row[1] = HA_ + HB_ + HK_; \
        row[2] = HA_; row[3] = HB_; row[4] = HK_; \
        row[5] = yA_; row[6] = yB_; \
        row[7] = PA_; row[8] = PB_; row[9] = PK_; \
        row[10] = R_kick; row[11] = max_dk_; \
        row[12] = min_K_run; \
        row[13] = cn_; row[14] = ch_; row[15] = mn_; row[16] = mh_; \
    } while(0)

    double R_kick = 0.0;
    double min_K_run = K_eq;
    for (int e_ = 0; e_ < Nb; ++e_) if (K[e_] < min_K_run) min_K_run = K[e_];
    int m_ptr = 0;
    if (m_ptr < n_meas && meas_steps[m_ptr] == 0) {
        RECORD_MEAS(m_ptr, 0);
        m_ptr++;
    }

    COMPUTE_ALL_FORCES();
    for (int st = 1; st <= n_steps; ++st) {
        /* 3-stage symmetric KDK Yoshida-4 with exact kick residual R_kick tracking */
        for (int stage = 0; stage < 3; ++stage) {
            double h_k = ck[stage] * dt;
            if (track_rkick) {
                double rk = dot_Dy_scalar(L, dk, fA, qA) + dot_Dy_scalar(L, dk, fB, qB) + dot_Dy_bonds(L, dk, fK, K);
                R_kick -= h_k * rk;
            }
            for (int i = 0; i < Ns; ++i) { pA[i] += h_k * fA[i]; pB[i] += h_k * fB[i]; }
            for (int e = 0; e < Nb; ++e) Pi[e] += h_k * fK[e];

            double h_d = dk_w[stage] * dt;
            for (int i = 0; i < Ns; ++i) { qA[i] += h_d * pA[i]; qB[i] += h_d * pB[i]; }
            double h_dK = h_d * inv_mK;
            for (int e = 0; e < Nb; ++e) {
                double kn = K[e] + h_dK * Pi[e];
                K[e] = kn;
                if (kn < min_K_run) min_K_run = kn;
            }

            COMPUTE_ALL_FORCES();
        }
        /* Final kick c4 (force already valid for start of next step too!) */
        {
            double h_k = ck[3] * dt;
            if (track_rkick) {
                double rk = dot_Dy_scalar(L, dk, fA, qA) + dot_Dy_scalar(L, dk, fB, qB) + dot_Dy_bonds(L, dk, fK, K);
                R_kick -= h_k * rk;
            }
            for (int i = 0; i < Ns; ++i) { pA[i] += h_k * fA[i]; pB[i] += h_k * fB[i]; }
            for (int e = 0; e < Nb; ++e) Pi[e] += h_k * fK[e];
        }
        if (m_ptr < n_meas && meas_steps[m_ptr] == st) {
            RECORD_MEAS(m_ptr, st);
            m_ptr++;
        }
    }

    if (qA_end_out) memcpy(qA_end_out, qA, (size_t)Ns * sizeof(double));
    if (pA_end_out) memcpy(pA_end_out, pA, (size_t)Ns * sizeof(double));
    if (qB_end_out) memcpy(qB_end_out, qB, (size_t)Ns * sizeof(double));
    if (pB_end_out) memcpy(pB_end_out, pB, (size_t)Ns * sizeof(double));
    if (K_end_out)  memcpy(K_end_out,  K,  (size_t)Nb * sizeof(double));
    if (Pi_end_out) memcpy(Pi_end_out, Pi, (size_t)Nb * sizeof(double));

    #undef COMPUTE_ALL_FORCES
    #undef RECORD_MEAS
    free(qA); free(pA); free(fA); free(qB); free(pB); free(fB);
    free(K); free(Pi); free(fK); free(g_tot); free(M_site); free(s_buf); free(l_buf);
    free(mu2A); free(mu2B); free(dk);
    return 0;
}

/* Direct weak static-source equilibrium test on real 3D XY MC + Bessel CLR (for G3 calibration check). */
int run_static_source_mc_check(
    int L, double K_eq, double c_inf, double beta_eq, double eta_clr, double dt_ep,
    const double *g_static,
    int n_therm, int n_eq_ep, int n_prod_ep, int n_sw_ep, int n_or,
    uint32_t k0, uint32_t k1,
    double *K_mean_out
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_ref   = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_ref   = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *c_pert  = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_pert  = (double *)calloc((size_t)Ns, sizeof(double));
    double *K_cur   = (double *)malloc((size_t)Nb * sizeof(double));
    double *dE_acc  = (double *)malloc((size_t)Nb * sizeof(double));

    for (int s = 0; s < Ns; ++s) { c_ref[s] = 1.0; c_pert[s] = 1.0; }
    for (int e = 0; e < Nb; ++e) K_cur[e] = K_eq;
    memset(K_mean_out, 0, (size_t)Nb * sizeof(double));

    uint32_t sw = 0;
    for (int i = 0; i < n_therm; ++i) {
        mc_sweep_single(L, th_ref, c_ref, s_ref, K_cur, beta_eq, n_or, k0, k1, sw++);
    }
    memcpy(th_pert, th_ref, (size_t)Ns * sizeof(double));
    memcpy(c_pert,  c_ref,  (size_t)Ns * sizeof(double));
    memcpy(s_pert,  s_ref,  (size_t)Ns * sizeof(double));

    double inv_sw = 1.0 / (double)n_sw_ep;
    int total_ep = n_eq_ep + n_prod_ep;
    for (int ep = 0; ep < total_ep; ++ep) {
        memset(dE_acc, 0, (size_t)Nb * sizeof(double));
        for (int s_i = 0; s_i < n_sw_ep; ++s_i) {
            mc_sweep_coupled(L, th_ref, c_ref, s_ref, th_pert, c_pert, s_pert,
                             K_eq, K_cur, beta_eq, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sx = (xp * L + y) * L + z, sy = (x * L + yp) * L + z, sz = (x * L + y) * L + zp;
                        double cr0 = c_ref[s], sr0 = s_ref[s], cp0 = c_pert[s], sp0 = s_pert[s];
                        dE_acc[3 * s + 0] += (c_pert[sx]*cp0 + s_pert[sx]*sp0) - (c_ref[sx]*cr0 + s_ref[sx]*sr0);
                        dE_acc[3 * s + 1] += (c_pert[sy]*cp0 + s_pert[sy]*sp0) - (c_ref[sy]*cr0 + s_ref[sy]*sr0);
                        dE_acc[3 * s + 2] += (c_pert[sz]*cp0 + s_pert[sz]*sp0) - (c_ref[sz]*cr0 + s_ref[sz]*sr0);
                    }
                }
            }
        }
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_inf + dE_acc[e] * inv_sw - g_static[e];
            double ke = K_cur[e];
            double kn = ke + eta_clr * dt_ep * (c_used * bessel_R_U1(ke) - ke * (1.0 / 3.0));
            if (kn < 0.05) kn = 0.05;
            K_cur[e] = kn;
        }
        if (ep >= n_eq_ep) {
            for (int e = 0; e < Nb; ++e) K_mean_out[e] += K_cur[e];
        }
    }
    double inv_p = 1.0 / (double)n_prod_ep;
    for (int e = 0; e < Nb; ++e) K_mean_out[e] *= inv_p;
    free(th_ref); free(c_ref); free(s_ref); free(th_pert); free(c_pert); free(s_pert);
    free(K_cur); free(dE_acc);
    return 0;
}

/* Explicit full two-sheet (th+, th-) nonlinear Verlet on periodic L^3 to verify reduced solver equivalence. */
void run_two_sheet_explicit_check(
    int L, double K_eq, const double *thp0, const double *pp0,
    const double *thm0, const double *pm0, const double *K, const double *mu2_site,
    int native, double dt, int n_steps,
    double *thp_out, double *thm_out, double *H0_out, double *Hend_out
) {
    int Ns = L * L * L;
    double inv_Keq = 1.0 / K_eq;
    double *tp = (double *)malloc((size_t)Ns * sizeof(double));
    double *pp = (double *)malloc((size_t)Ns * sizeof(double));
    double *tm = (double *)malloc((size_t)Ns * sizeof(double));
    double *pm = (double *)malloc((size_t)Ns * sizeof(double));
    double *fp = (double *)malloc((size_t)Ns * sizeof(double));
    double *fm = (double *)malloc((size_t)Ns * sizeof(double));
    double *M  = (double *)malloc((size_t)Ns * sizeof(double));
    memcpy(tp, thp0, (size_t)Ns * sizeof(double)); memcpy(pp, pp0, (size_t)Ns * sizeof(double));
    memcpy(tm, thm0, (size_t)Ns * sizeof(double)); memcpy(pm, pm0, (size_t)Ns * sizeof(double));
    compute_site_M(L, K, inv_Keq, M);

    #define FORCE2() do { \
        memset(fp, 0, (size_t)Ns * sizeof(double)); \
        memset(fm, 0, (size_t)Ns * sizeof(double)); \
        for (int x = 0; x < L; ++x) { \
            int xp = (x + 1 == L) ? 0 : x + 1; \
            for (int y = 0; y < L; ++y) { \
                int yp = (y + 1 == L) ? 0 : y + 1; \
                for (int z = 0; z < L; ++z) { \
                    int zp = (z + 1 == L) ? 0 : z + 1; \
                    int s = (x * L + y) * L + z; \
                    int nb[3] = {(xp*L+y)*L+z, (x*L+yp)*L+z, (x*L+y)*L+zp}; \
                    for (int a = 0; a < 3; ++a) { \
                        int j = nb[a]; \
                        double ke = K[3 * s + a] * inv_Keq; \
                        double fpx = ke * sin(tp[j] - tp[s]); \
                        double fmx = ke * sin(tm[j] - tm[s]); \
                        fp[s] += fpx; fp[j] -= fpx; \
                        fm[s] += fmx; fm[j] -= fmx; \
                    } \
                    double Ri = native ? (mu2_site[s] * M[s]) : mu2_site[s]; \
                    double fr = 0.5 * Ri * sin(tp[s] - tm[s]); \
                    fp[s] -= fr; fm[s] += fr; \
                } \
            } \
        } \
    } while(0)

    #define ENER2(Hv) do { \
        double hh = 0.0; \
        for (int x = 0; x < L; ++x) { \
            int xp = (x + 1 == L) ? 0 : x + 1; \
            for (int y = 0; y < L; ++y) { \
                int yp = (y + 1 == L) ? 0 : y + 1; \
                for (int z = 0; z < L; ++z) { \
                    int zp = (z + 1 == L) ? 0 : z + 1; \
                    int s = (x * L + y) * L + z; \
                    int nb[3] = {(xp*L+y)*L+z, (x*L+yp)*L+z, (x*L+y)*L+zp}; \
                    hh += 0.5 * (pp[s] * pp[s] + pm[s] * pm[s]); \
                    for (int a = 0; a < 3; ++a) { \
                        int j = nb[a]; \
                        double ke = K[3 * s + a] * inv_Keq; \
                        hh += ke * (one_minus_cos(tp[j] - tp[s]) + one_minus_cos(tm[j] - tm[s])); \
                    } \
                    double Ri = native ? (mu2_site[s] * M[s]) : mu2_site[s]; \
                    hh += 0.5 * Ri * one_minus_cos(tp[s] - tm[s]); \
                } \
            } \
        } \
        (Hv) = hh; \
    } while(0)

    double H0 = 0.0, Hend = 0.0;
    ENER2(H0); *H0_out = H0;
    FORCE2();
    for (int st = 0; st < n_steps; ++st) {
        for (int i = 0; i < Ns; ++i) {
            pp[i] += 0.5 * dt * fp[i]; tp[i] += dt * pp[i];
            pm[i] += 0.5 * dt * fm[i]; tm[i] += dt * pm[i];
        }
        FORCE2();
        for (int i = 0; i < Ns; ++i) { pp[i] += 0.5 * dt * fp[i]; pm[i] += 0.5 * dt * fm[i]; }
    }
    ENER2(Hend); *Hend_out = Hend;
    memcpy(thp_out, tp, (size_t)Ns * sizeof(double));
    memcpy(thm_out, tm, (size_t)Ns * sizeof(double));
    free(tp); free(pp); free(tm); free(pm); free(fp); free(fm); free(M);
    #undef FORCE2
    #undef ENER2
}
"""

C99_SHA256 = sha256(C99_SRC.encode()).hexdigest()


def make_philox_key(stage_id: int, job_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Strictly disjoint 64-bit Philox-4x32-10 key in CB-005 namespace 0xCB05."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= job_id < (1 << 32)
    return (PHILOX_NAMESPACE << 16) | (stage_id << 8) | sub_id, int(job_id)


def compile_engine(tmp_dir: str | Path) -> ctypes.CDLL:
    """Compile the deterministic C99 CB-005 engine into tmp_dir and bind ctypes signatures."""
    tmp = Path(tmp_dir)
    c_path = tmp / "cb005_recoil_engine.c"
    so_path = tmp / "cb005_recoil_engine.so"
    c_path.write_text(C99_SRC)
    subprocess.check_call(["clang", "-O3", "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)])
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    ci, cd, u32 = ctypes.c_int, ctypes.c_double, ctypes.c_uint32

    lib.bessel_R_U1.argtypes = [cd]
    lib.bessel_R_U1.restype = cd

    lib.bessel_F_U1.argtypes = [cd]
    lib.bessel_F_U1.restype = cd

    lib.bessel_U_loc.argtypes = [cd, cd, cd]
    lib.bessel_U_loc.restype = cd

    lib.test_slice_single_spin.argtypes = [cd, ci, ci, u32, u32]
    lib.test_slice_single_spin.restype = cd

    lib.sample_xy_bond_snapshots.argtypes = [ci, cd, ci, ci, ci, ci, u32, u32, dp, dp, dp, dp]
    lib.sample_xy_bond_snapshots.restype = ci

    lib.compute_spectral_P_scalar.argtypes = [ci, ci, dp, dp]
    lib.compute_spectral_P_scalar.restype = cd

    lib.compute_spectral_P_bonds_y.argtypes = [ci, dp, dp]
    lib.compute_spectral_P_bonds_y.restype = cd

    lib.eval_U_clr_and_grad.argtypes = [ci, dp, cd, cd, cd, cd, cd, dp, dp]
    lib.eval_U_clr_and_grad.restype = None

    lib.run_live_active_source.argtypes = [
        ci, cd, cd, cd, cd, cd,
        dp, dp, dp, ci,
        cd, ci,
        ci, ci, ci, ci, ci, u32, u32,
        dp, dp, dp, dp, dp,
    ]
    lib.run_live_active_source.restype = ci

    lib.run_passive_probe_on_history.argtypes = [
        ci, cd, dp, ci,
        dp, dp, cd, ci,
        cd, ci, cd, dp,
    ]
    lib.run_passive_probe_on_history.restype = ci

    lib.run_live_two_body_open.argtypes = [
        ci, cd, cd, cd, cd, cd,
        dp, dp, cd, ci, ci, cd,
        dp, dp, cd, ci, ci, cd,
        cd, ci,
        ci, ci, ci, ci, u32, u32,
        dp,
    ]
    lib.run_live_two_body_open.restype = ci

    lib.run_open_wake_mc.argtypes = [
        ci, cd, cd, cd, cd,
        cd, ci, ci, ci,
        dp, dp, cd, ci, cd,
        ci, ci, ci, u32, u32,
        dp,
    ]
    lib.run_open_wake_mc.restype = ci

    lib.run_open_wake_mc_off_pair.argtypes = [
        ci, cd, cd, cd, cd,
        cd, ci, ci, ci,
        dp, dp, dp, dp, cd, cd,
        ci, ci, ci, u32, u32,
        dp, dp,
    ]
    lib.run_open_wake_mc_off_pair.restype = ci

    lib.run_open_wake_det.argtypes = [
        ci, cd, cd, cd, cd, cd,
        cd, cd, ci, ci, ci,
        dp, dp, cd, ci, cd,
        dp,
    ]
    lib.run_open_wake_det.restype = ci

    lib.run_closed_two_body_y4.argtypes = [
        ci, cd, cd, cd, cd, cd, cd,
        dp, dp, cd, ci, ci, cd,
        dp, dp, cd, ci, ci, cd,
        dp, dp,
        cd, ci, ci,
        ip, ci,
        dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_closed_two_body_y4.restype = ci

    lib.run_static_source_mc_check.argtypes = [
        ci, cd, cd, cd, cd, cd,
        dp, ci, ci, ci, ci, ci, u32, u32, dp,
    ]
    lib.run_static_source_mc_check.restype = ci

    lib.run_two_sheet_explicit_check.argtypes = [
        ci, cd, dp, dp, dp, dp, dp, dp, ci, cd, ci, dp, dp, dp, dp,
    ]
    lib.run_two_sheet_explicit_check.restype = None

    return lib


def spectral_P_fft(q: np.ndarray, p: np.ndarray, axis: int) -> float:
    """Reference FFT Nyquist-zeroed skew-adjoint spectral momentum P_axis = -<p, D_axis q>."""
    L = q.shape[axis]
    qf = 2.0 * math.pi * np.fft.fftfreq(L)
    if L % 2 == 0:
        qf[L // 2] = 0.0
    shape = [1] * q.ndim
    shape[axis] = L
    dq = np.real(np.fft.ifft(1j * qf.reshape(shape) * np.fft.fft(q, axis=axis), axis=axis))
    return float(-np.sum(p * dq))


def high_freq_and_nyquist_occupancy(arr: np.ndarray, axis: int = 1) -> dict[str, float]:
    """Compute exact Nyquist mode fraction and high-frequency (|q| >= 2*pi/3) power fraction along axis."""
    L = arr.shape[axis]
    ft = np.fft.fft(arr, axis=axis)
    pwr = np.abs(ft) ** 2
    tot = float(np.sum(pwr))
    if tot <= 1e-30:
        return {"nyquist_frac": 0.0, "high_freq_frac": 0.0}
    qf = np.abs(2.0 * math.pi * np.fft.fftfreq(L))
    shape = [1] * arr.ndim
    shape[axis] = L
    nyq_mask = np.zeros(L, dtype=bool)
    if L % 2 == 0:
        nyq_mask[L // 2] = True
    hi_mask = qf >= (2.0 * math.pi / 3.0 - 1e-12)
    nyq_p = float(np.sum(pwr * nyq_mask.reshape(shape)))
    hi_p = float(np.sum(pwr * hi_mask.reshape(shape)))
    return {"nyquist_frac": nyq_p / tot, "high_freq_frac": hi_p / tot}


def check_engine_primitives(lib: ctypes.CDLL, stage_id: int = 0) -> dict[str, float]:
    """Deterministic unit checks: Bessel R_U1, exact U_loc quadrature, U_CLR analytical gradient,
    slice detailed balance, explicit vs reduced two-sheet equivalence, and skew-adjoint D_y parity.
    Uses isolated thread-safe mpmath context and caller-supplied disjoint Philox stage_id."""
    import mpmath as mp

    ctx = mp.mp.clone()
    ctx.dps = 55
    max_bessel_err = 0.0
    max_uloc_err = 0.0
    K_eq_ref = 1.327
    c_inf_ref = 0.787
    for x in (1e-4, 0.1, 0.5, 1.327, 2.5, 8.0, 15.9, 16.1, 25.0, 100.0):
        exact = float(ctx.besseli(1, ctx.mpf(x)) / ctx.besseli(0, ctx.mpf(x)))
        got = float(lib.bessel_R_U1(x))
        max_bessel_err = max(max_bessel_err, abs(got - exact))

    def f_mp(s):
        return s / (3 * ctx.besseli(1, s) / ctx.besseli(0, s)) - ctx.mpf(c_inf_ref)

    for K_test in (0.6, 0.9, 1.15, 1.327, 1.55, 2.1):
        exact_u = float(ctx.quad(f_mp, [ctx.mpf(K_eq_ref), ctx.mpf(K_test)]))
        got_u = float(lib.bessel_U_loc(K_test, K_eq_ref, c_inf_ref))
        max_uloc_err = max(max_uloc_err, abs(got_u - exact_u))

    # Single-spin slice sampler detailed balance vs exact I1(2)/I0(2)
    k0, k1 = make_philox_key(stage_id, 1)
    mc_c = float(lib.test_slice_single_spin(2.0, 5000, 400000, k0, k1))
    exact_c = float(ctx.besseli(1, 2) / ctx.besseli(0, 2))
    slice_err = abs(mc_c - exact_c)

    # Analytical gradient of U_CLR vs central finite difference on 8^3 lattice
    L_t = 8
    rng = np.random.default_rng(505)
    K_t = np.ascontiguousarray(K_eq_ref + 0.12 * rng.standard_normal((L_t, L_t, L_t, 3)), dtype=np.float64)
    g_b_t, g_s_t, k_s_t = 0.033, 0.140, 0.010
    grad_c = np.zeros_like(K_t)
    U0 = ctypes.c_double()
    dp = ctypes.POINTER(ctypes.c_double)
    lib.eval_U_clr_and_grad(L_t, K_t.ctypes.data_as(dp), K_eq_ref, c_inf_ref, g_b_t, g_s_t, k_s_t,
                            grad_c.ctypes.data_as(dp), ctypes.byref(U0))
    eps = 1e-2
    v_dir = rng.standard_normal(K_t.shape)
    v_dir /= float(np.linalg.norm(v_dir))
    Up, Um, U2p, U2m = [ctypes.c_double() for _ in range(4)]
    zbuf = np.zeros_like(K_t)
    for fac, out_u in ((1.0, Up), (-1.0, Um), (2.0, U2p), (-2.0, U2m)):
        Kt_s = np.ascontiguousarray(K_t + fac * eps * v_dir)
        lib.eval_U_clr_and_grad(L_t, Kt_s.ctypes.data_as(dp), K_eq_ref, c_inf_ref, g_b_t, g_s_t, k_s_t,
                                zbuf.ctypes.data_as(dp), ctypes.byref(out_u))
    fd_dir = (8.0 * (Up.value - Um.value) - (U2p.value - U2m.value)) / (12.0 * eps)
    an_dir = float(np.sum(grad_c * v_dir))
    uclr_grad_err = abs(fd_dir - an_dir) / max(abs(an_dir), 1e-30)

    # Spectral derivative C99 vs FFT parity (scalar x, scalar y, and 3-component bond y)
    q_t = np.ascontiguousarray(rng.standard_normal((L_t, L_t, L_t)), dtype=np.float64)
    p_t = np.ascontiguousarray(rng.standard_normal((L_t, L_t, L_t)), dtype=np.float64)
    Pi_t = np.ascontiguousarray(rng.standard_normal((L_t, L_t, L_t, 3)), dtype=np.float64)
    px_c = float(lib.compute_spectral_P_scalar(L_t, 0, q_t.ctypes.data_as(dp), p_t.ctypes.data_as(dp)))
    py_c = float(lib.compute_spectral_P_scalar(L_t, 1, q_t.ctypes.data_as(dp), p_t.ctypes.data_as(dp)))
    pk_c = float(lib.compute_spectral_P_bonds_y(L_t, K_t.ctypes.data_as(dp), Pi_t.ctypes.data_as(dp)))
    px_f = spectral_P_fft(q_t, p_t, axis=0)
    py_f = spectral_P_fft(q_t, p_t, axis=1)
    pk_f = spectral_P_fft(K_t, Pi_t, axis=1)
    spec_parity_err = max(
        abs(px_c - px_f) / max(abs(px_f), 1e-30),
        abs(py_c - py_f) / max(abs(py_f), 1e-30),
        abs(pk_c - pk_f) / max(abs(pk_f), 1e-30),
    )

    # Exact explicit two-sheet (th+, th-) vs reduced solver at amplitude A = 0.1
    psi0 = np.ascontiguousarray(0.1 * rng.standard_normal((L_t, L_t, L_t)), dtype=np.float64)
    ppsi0 = np.ascontiguousarray(0.1 * rng.standard_normal((L_t, L_t, L_t)), dtype=np.float64)
    mu2_t = np.ascontiguousarray(np.full((L_t, L_t, L_t), 2.56, dtype=np.float64))
    s2 = math.sqrt(2.0)
    thp0 = np.ascontiguousarray(psi0 / s2)
    thm0 = np.ascontiguousarray(-psi0 / s2)
    pp0 = np.ascontiguousarray(ppsi0 / s2)
    pm0 = np.ascontiguousarray(-ppsi0 / s2)
    thp_e = np.zeros_like(thp0)
    thm_e = np.zeros_like(thm0)
    H0_e, He_e = ctypes.c_double(), ctypes.c_double()
    lib.run_two_sheet_explicit_check(
        L_t, K_eq_ref,
        thp0.ctypes.data_as(dp), pp0.ctypes.data_as(dp),
        thm0.ctypes.data_as(dp), pm0.ctypes.data_as(dp),
        K_t.ctypes.data_as(dp), mu2_t.ctypes.data_as(dp),
        1, 0.02, 40,
        thp_e.ctypes.data_as(dp), thm_e.ctypes.data_as(dp),
        ctypes.byref(H0_e), ctypes.byref(He_e),
    )
    # Run reduced single-frame passive probe with identical K_t, dt=0.02, 40 steps
    pstats = (ctypes.c_double * 5)()
    lib.run_passive_probe_on_history(
        L_t, K_eq_ref, K_t.ctypes.data_as(dp), 1,
        psi0.ctypes.data_as(dp), ppsi0.ctypes.data_as(dp), math.sqrt(2.56), 1,
        0.02, 40, 0.0, pstats,
    )
    two_sheet_H_err = max(abs(H0_e.value - pstats[0]), abs(He_e.value - pstats[1])) / max(H0_e.value, 1e-30)
    two_sheet_sym_err = float(np.max(np.abs(thp_e + thm_e)))

    return {
        "max_bessel_err": float(max_bessel_err),
        "max_uloc_err": float(max_uloc_err),
        "slice_detailed_balance_err": float(slice_err),
        "uclr_grad_rel_err": float(uclr_grad_err),
        "spectral_D_fft_parity_err": float(spec_parity_err),
        "two_sheet_energy_rel_err": float(two_sheet_H_err),
        "two_sheet_antisymmetry_err": float(two_sheet_sym_err),
    }


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        lib = compile_engine(tmp)
        print("C99_SHA256:", C99_SHA256)
        print("Checks:", check_engine_primitives(lib))
