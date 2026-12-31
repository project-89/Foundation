"""CB-006 compiled C99 engine: 3D XY helicity modulus, collapse-free living CliffordCLR bowls,
unified dual (living site inertia) vs lapse probes and exact discrete tangents, independent
physical Yukawa-screening ruler solver, unpinned Tolman active sources, and closed 3-flow
explicit symplectic Strang-Yoshida-4 Hamiltonian with full (R_V + R_B) momentum accounting."""
from __future__ import annotations

import ctypes
from hashlib import sha256
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

# Dedicated Philox-4x32-10 run namespace strictly disjoint from CB-001..CB-005B
PHILOX_NAMESPACE = 0xCB06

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

static inline int idx3(int x, int y, int z, int Ny, int Nz) {
    return (x * Ny + y) * Nz + z;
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
 * 2. Exact 3D XY Checkerboard Slice + Over-Relaxation MC & Helicity Modulus
 * ============================================================================ */

static inline double slice_step(double th_old, double H, double phi, double u1, double u2) {
    if (H < 1e-15) return (2.0 * u2 - 1.0) * M_PI;
    double c = cos(th_old - phi) + log(u1) / H;
    double dmax = (c <= -1.0) ? M_PI : ((c >= 1.0) ? 0.0 : acos(c));
    double th = phi + (2.0 * u2 - 1.0) * dmax;
    if (th > M_PI) th -= 2.0 * M_PI;
    else if (th < -M_PI) th += 2.0 * M_PI;
    return th;
}

static inline double wrap_pi(double x) {
    while (x > M_PI) x -= 2.0 * M_PI;
    while (x < -M_PI) x += 2.0 * M_PI;
    return x;
}

static void mc_sweep_uniform(int L, double *th, double *ct, double *st,
                             double t_val, int n_or,
                             uint32_t k0, uint32_t k1, uint32_t sw) {
    for (int p = 0; p < 2; ++p) {
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                for (int z = 0; z < L; ++z) {
                    if (((x + y + z) & 1) != p) continue;
                    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                    int s = (x * L + y) * L + z;
                    double hx = t_val * (ct[(xp*L+y)*L+z] + ct[(xm*L+y)*L+z]
                                       + ct[(x*L+yp)*L+z] + ct[(x*L+ym)*L+z]
                                       + ct[(x*L+y)*L+zp] + ct[(x*L+y)*L+zm]);
                    double hy = t_val * (st[(xp*L+y)*L+z] + st[(xm*L+y)*L+z]
                                       + st[(x*L+yp)*L+z] + st[(x*L+ym)*L+z]
                                       + st[(x*L+y)*L+zp] + st[(x*L+y)*L+zm]);
                    double H = hypot(hx, hy), phi = atan2(hy, hx);
                    uint32_t rnd[4];
                    philox4x32_10((uint32_t)s, sw, (uint32_t)p, 0u, k0, k1, rnd);
                    double nt = slice_step(th[s], H, phi, u01_open(rnd[0]), u01_open(rnd[1]));
                    th[s] = nt; ct[s] = cos(nt); st[s] = sin(nt);
                }
            }
        }
    }
    for (int r = 0; r < n_or; ++r) {
        for (int p = 0; p < 2; ++p) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                    for (int z = 0; z < L; ++z) {
                        if (((x + y + z) & 1) != p) continue;
                        int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                        int s = (x * L + y) * L + z;
                        double hx = ct[(xp*L+y)*L+z] + ct[(xm*L+y)*L+z]
                                  + ct[(x*L+yp)*L+z] + ct[(x*L+ym)*L+z]
                                  + ct[(x*L+y)*L+zp] + ct[(x*L+y)*L+zm];
                        double hy = st[(xp*L+y)*L+z] + st[(xm*L+y)*L+z]
                                  + st[(x*L+yp)*L+z] + st[(x*L+ym)*L+z]
                                  + st[(x*L+y)*L+zp] + st[(x*L+y)*L+zm];
                        if (hx * hx + hy * hy > 1e-24) {
                            double nt = wrap_pi(2.0 * atan2(hy, hx) - th[s]);
                            th[s] = nt; ct[s] = cos(nt); st[s] = sin(nt);
                        }
                    }
                }
            }
        }
    }
}

static void mc_sweep_coupled(int L,
                             double *th0, double *c0, double *s0,
                             double *th1, double *c1, double *s1,
                             double K_eq, const double *K1, double beta_eq,
                             int n_or, uint32_t k0, uint32_t k1, uint32_t sw) {
    double t0 = beta_eq * K_eq;
    for (int p = 0; p < 2; ++p) {
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                for (int z = 0; z < L; ++z) {
                    if (((x + y + z) & 1) != p) continue;
                    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                    int s = (x * L + y) * L + z;
                    int sxp = (xp*L+y)*L+z, sxm = (xm*L+y)*L+z;
                    int syp = (x*L+yp)*L+z, sym = (x*L+ym)*L+z;
                    int szp = (x*L+y)*L+zp, szm = (x*L+y)*L+zm;
                    uint32_t rnd[4];
                    philox4x32_10((uint32_t)s, sw, (uint32_t)p, 1u, k0, k1, rnd);
                    double u1 = u01_open(rnd[0]), u2 = u01_open(rnd[1]);
                    /* Ref (uniform K_eq) */
                    double hx0 = t0 * (c0[sxp] + c0[sxm] + c0[syp] + c0[sym] + c0[szp] + c0[szm]);
                    double hy0 = t0 * (s0[sxp] + s0[sxm] + s0[syp] + s0[sym] + s0[szp] + s0[szm]);
                    double nt0 = slice_step(th0[s], hypot(hx0, hy0), atan2(hy0, hx0), u1, u2);
                    th0[s] = nt0; c0[s] = cos(nt0); s0[s] = sin(nt0);
                    /* Pert (living K1) */
                    double kxp = beta_eq * K1[3*s+0], kxm = beta_eq * K1[3*sxm+0];
                    double kyp = beta_eq * K1[3*s+1], kym = beta_eq * K1[3*sym+1];
                    double kzp = beta_eq * K1[3*s+2], kzm = beta_eq * K1[3*szm+2];
                    double hx1 = kxp*c1[sxp] + kxm*c1[sxm] + kyp*c1[syp] + kym*c1[sym] + kzp*c1[szp] + kzm*c1[szm];
                    double hy1 = kxp*s1[sxp] + kxm*s1[sxm] + kyp*s1[syp] + kym*s1[sym] + kzp*s1[szp] + kzm*s1[szm];
                    double nt1 = slice_step(th1[s], hypot(hx1, hy1), atan2(hy1, hx1), u1, u2);
                    th1[s] = nt1; c1[s] = cos(nt1); s1[s] = sin(nt1);
                }
            }
        }
    }
    for (int r = 0; r < n_or; ++r) {
        for (int p = 0; p < 2; ++p) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                    for (int z = 0; z < L; ++z) {
                        if (((x + y + z) & 1) != p) continue;
                        int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                        int s = (x * L + y) * L + z;
                        int sxp = (xp*L+y)*L+z, sxm = (xm*L+y)*L+z;
                        int syp = (x*L+yp)*L+z, sym = (x*L+ym)*L+z;
                        int szp = (x*L+y)*L+zp, szm = (x*L+y)*L+zm;
                        double hx0 = c0[sxp] + c0[sxm] + c0[syp] + c0[sym] + c0[szp] + c0[szm];
                        double hy0 = s0[sxp] + s0[sxm] + s0[syp] + s0[sym] + s0[szp] + s0[szm];
                        if (hx0*hx0 + hy0*hy0 > 1e-24) {
                            double nt0 = wrap_pi(2.0 * atan2(hy0, hx0) - th0[s]);
                            th0[s] = nt0; c0[s] = cos(nt0); s0[s] = sin(nt0);
                        }
                        double kxp = K1[3*s+0], kxm = K1[3*sxm+0];
                        double kyp = K1[3*s+1], kym = K1[3*sym+1];
                        double kzp = K1[3*s+2], kzm = K1[3*szm+2];
                        double hx1 = kxp*c1[sxp] + kxm*c1[sxm] + kyp*c1[syp] + kym*c1[sym] + kzp*c1[szp] + kzm*c1[szm];
                        double hy1 = kxp*s1[sxp] + kxm*s1[sxm] + kyp*s1[syp] + kym*s1[sym] + kzp*s1[szp] + kzm*s1[szm];
                        if (hx1*hx1 + hy1*hy1 > 1e-24) {
                            double nt1 = wrap_pi(2.0 * atan2(hy1, hx1) - th1[s]);
                            th1[s] = nt1; c1[s] = cos(nt1); s1[s] = sin(nt1);
                        }
                    }
                }
            }
        }
    }
}

void slice_detailed_balance_test(double H, int n_steps, uint32_t k0, uint32_t k1,
                                 double *mean_cos_out, double *exact_R_out) {
    double th = 0.0, acc = 0.0;
    for (int i = 0; i < n_steps; ++i) {
        uint32_t rnd[4];
        philox4x32_10((uint32_t)i, 0x511Cu, 0u, 0u, k0, k1, rnd);
        th = slice_step(th, H, 0.0, u01_open(rnd[0]), u01_open(rnd[1]));
        if (i >= n_steps / 10) acc += cos(th);
    }
    *mean_cos_out = acc / (double)(n_steps - n_steps / 10);
    *exact_R_out = bessel_R_U1(H);
}

/* Uniform 3D XY sampler returning bond mean c, susceptibility c', single-bond var,
   exact directional helicity moduli (Ups_a / K = <c_a> - (t/Ns)<J_a^2>),
   and optional full (n_meas, L, L, L, 3) bond-alignment snapshots for 3x3 FFT. */
void sample_xy_calib_and_helicity(
    int L, double t_val, int n_therm, int n_meas, int stride, int n_or,
    uint32_t k0, uint32_t k1,
    double *snaps_out, /* NULL if snapshots not needed */
    double *c_mean_out, double *cp_mean_out, double *var_single_out,
    double *ups_xyz_out, /* length 3: Ups_x/K, Ups_y/K, Ups_z/K */
    double *c_xyz_out,   /* length 3: <c_x>, <c_y>, <c_z> */
    double *J2_xyz_out   /* length 3: <J_a^2>/Ns */
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *th = (double *)malloc((size_t)Ns * sizeof(double));
    double *ct = (double *)malloc((size_t)Ns * sizeof(double));
    double *st = (double *)malloc((size_t)Ns * sizeof(double));
    for (int i = 0; i < Ns; ++i) {
        uint32_t rnd[4];
        philox4x32_10((uint32_t)i, 0u, 0u, 0x1A17u, k0, k1, rnd);
        double a = (2.0 * u01_open(rnd[0]) - 1.0) * 0.25;
        th[i] = a; ct[i] = cos(a); st[i] = sin(a);
    }
    uint32_t sw = 1u;
    for (int i = 0; i < n_therm; ++i) mc_sweep_uniform(L, th, ct, st, t_val, n_or, k0, k1, sw++);

    double sum_E = 0.0, sum_E2 = 0.0, sum_b2 = 0.0;
    double sum_ca[3] = {0.0, 0.0, 0.0};
    double sum_J2a[3] = {0.0, 0.0, 0.0};

    for (int m = 0; m < n_meas; ++m) {
        for (int s_i = 0; s_i < stride; ++s_i) mc_sweep_uniform(L, th, ct, st, t_val, n_or, k0, k1, sw++);
        double E_tot = 0.0, ca[3] = {0.0, 0.0, 0.0}, Ja[3] = {0.0, 0.0, 0.0};
        double *snap_m = snaps_out ? (snaps_out + (size_t)m * (size_t)Nb) : NULL;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1;
                for (int z = 0; z < L; ++z) {
                    int zp = (z + 1 == L) ? 0 : z + 1;
                    int s = (x * L + y) * L + z;
                    int sx = (xp * L + y) * L + z, sy = (x * L + yp) * L + z, sz = (x * L + y) * L + zp;
                    double c0 = ct[s], s0 = st[s];
                    double bx = ct[sx]*c0 + st[sx]*s0;
                    double by = ct[sy]*c0 + st[sy]*s0;
                    double bz = ct[sz]*c0 + st[sz]*s0;
                    double jx = st[sx]*c0 - ct[sx]*s0;
                    double jy = st[sy]*c0 - ct[sy]*s0;
                    double jz = st[sz]*c0 - ct[sz]*s0;
                    ca[0] += bx; ca[1] += by; ca[2] += bz;
                    Ja[0] += jx; Ja[1] += jy; Ja[2] += jz;
                    E_tot += bx + by + bz;
                    sum_b2 += bx*bx + by*by + bz*bz;
                    if (snap_m) {
                        snap_m[3*s+0] = bx;
                        snap_m[3*s+1] = by;
                        snap_m[3*s+2] = bz;
                    }
                }
            }
        }
        sum_E += E_tot;
        sum_E2 += E_tot * E_tot;
        for (int a = 0; a < 3; ++a) {
            sum_ca[a] += ca[a] / (double)Ns;
            sum_J2a[a] += (Ja[a] * Ja[a]) / (double)Ns;
        }
    }
    double inv_m = 1.0 / (double)n_meas;
    double mean_E = sum_E * inv_m;
    double c_mean = mean_E / (double)Nb;
    double var_E = fmax(0.0, sum_E2 * inv_m - mean_E * mean_E);
    *c_mean_out = c_mean;
    *cp_mean_out = var_E / (double)Nb;
    *var_single_out = fmax(0.0, (sum_b2 * inv_m) / (double)Nb - c_mean * c_mean);
    for (int a = 0; a < 3; ++a) {
        double ca_m = sum_ca[a] * inv_m;
        double j2_m = sum_J2a[a] * inv_m;
        c_xyz_out[a] = ca_m;
        J2_xyz_out[a] = j2_m;
        ups_xyz_out[a] = ca_m - t_val * j2_m;
    }
    free(th); free(ct); free(st);
}

/* ============================================================================
 * 3. Living 3D XY + Bessel CLR Bowl Generation, O_h Projection, & Embedding B
 * ============================================================================ */

void run_living_3d_sim(
    int L, double beta_eq, double K_eq, double c_inf,
    const double *src_mask,
    int n_therm0, int n_epochs, int n_discard, int sweeps_per_ep, int n_or,
    double eta_dt, uint32_t k0, uint32_t k1,
    double *K_mean_out, double *K_early_out, double *K_late_out, double *K_final_out,
    double *min_K_all_out, double *min_K_tail_out, double *max_step_tail_out, double *tail_series_out
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *th0 = (double *)malloc((size_t)Ns * sizeof(double));
    double *c0 = (double *)malloc((size_t)Ns * sizeof(double));
    double *s0 = (double *)malloc((size_t)Ns * sizeof(double));
    double *th1 = (double *)malloc((size_t)Ns * sizeof(double));
    double *c1 = (double *)malloc((size_t)Ns * sizeof(double));
    double *s1 = (double *)malloc((size_t)Ns * sizeof(double));
    double *K = (double *)malloc((size_t)Nb * sizeof(double));
    double *dE = (double *)malloc((size_t)Nb * sizeof(double));

    for (int i = 0; i < Ns; ++i) {
        uint32_t rnd[4];
        philox4x32_10((uint32_t)i, 0u, 0u, 0xB071u, k0, k1, rnd);
        double a = (2.0 * u01_open(rnd[0]) - 1.0) * 0.25;
        th0[i] = th1[i] = a;
        c0[i] = c1[i] = cos(a);
        s0[i] = s1[i] = sin(a);
    }
    for (int e = 0; e < Nb; ++e) K[e] = K_eq;

    uint32_t sw = 1u;
    double t_val = beta_eq * K_eq;
    for (int i = 0; i < n_therm0; ++i) mc_sweep_uniform(L, th0, c0, s0, t_val, n_or, k0, k1, sw++);
    memcpy(th1, th0, (size_t)Ns * sizeof(double));
    memcpy(c1, c0, (size_t)Ns * sizeof(double));
    memcpy(s1, s0, (size_t)Ns * sizeof(double));

    memset(K_mean_out, 0, (size_t)Nb * sizeof(double));
    memset(K_early_out, 0, (size_t)Nb * sizeof(double));
    memset(K_late_out, 0, (size_t)Nb * sizeof(double));

    int tail_len = n_epochs - n_discard;
    int half_tail = tail_len / 2;
    double min_K_all = K_eq, min_K_tail = K_eq, max_step_tail = 0.0;
    double inv_sw = 1.0 / (double)sweeps_per_ep;

    for (int ep = 0; ep < n_epochs; ++ep) {
        memset(dE, 0, (size_t)Nb * sizeof(double));
        for (int si = 0; si < sweeps_per_ep; ++si) {
            mc_sweep_coupled(L, th0, c0, s0, th1, c1, s1, K_eq, K, beta_eq, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sx = (xp*L+y)*L+z, sy = (x*L+yp)*L+z, sz = (x*L+y)*L+zp;
                        dE[3*s+0] += (c1[sx]*c1[s]+s1[sx]*s1[s]) - (c0[sx]*c0[s]+s0[sx]*s0[s]);
                        dE[3*s+1] += (c1[sy]*c1[s]+s1[sy]*s1[s]) - (c0[sy]*c0[s]+s0[sy]*s0[s]);
                        dE[3*s+2] += (c1[sz]*c1[s]+s1[sz]*s1[s]) - (c0[sz]*c0[s]+s0[sz]*s0[s]);
                    }
                }
            }
        }
        double ep_max_step = 0.0, ep_sum_K = 0.0;
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_inf + dE[e] * inv_sw - src_mask[e];
            double R = bessel_R_U1(K[e]);
            double dK = eta_dt * (c_used * R - K[e] / 3.0);
            double Kn = K[e] + dK;
            if (Kn < 0.05) Kn = 0.05;
            K[e] = Kn;
            if (Kn < min_K_all) min_K_all = Kn;
            if (ep >= n_discard) {
                if (Kn < min_K_tail) min_K_tail = Kn;
                if (fabs(dK) > ep_max_step) ep_max_step = fabs(dK);
                ep_sum_K += Kn;
                K_mean_out[e] += Kn;
                if (ep - n_discard < half_tail) K_early_out[e] += Kn;
                else K_late_out[e] += Kn;
            }
        }
        if (ep >= n_discard) {
            if (ep_max_step > max_step_tail) max_step_tail = ep_max_step;
            if (tail_series_out) tail_series_out[ep - n_discard] = ep_sum_K / (double)Nb;
        }
    }
    double inv_t = 1.0 / (double)tail_len;
    double inv_e = 1.0 / (double)half_tail;
    double inv_l = 1.0 / (double)(tail_len - half_tail);
    for (int e = 0; e < Nb; ++e) {
        K_mean_out[e] *= inv_t;
        K_early_out[e] *= inv_e;
        K_late_out[e] *= inv_l;
        K_final_out[e] = K[e];
    }
    *min_K_all_out = min_K_all;
    *min_K_tail_out = min_K_tail;
    *max_step_tail_out = max_step_tail;
    free(th0); free(c0); free(s0); free(th1); free(c1); free(s1); free(K); free(dE);
}

void project_oh_3d(int L, const double *K_in, double *K_out) {
    static const int perms[6][3] = {
        {0,1,2}, {0,2,1}, {1,0,2}, {1,2,0}, {2,0,1}, {2,1,0}
    };
    int Nb = 3 * L * L * L;
    memset(K_out, 0, (size_t)Nb * sizeof(double));
    for (int ip = 0; ip < 6; ++ip) {
        int p0 = perms[ip][0], p1 = perms[ip][1], p2 = perms[ip][2];
        for (int sm = 0; sm < 8; ++sm) {
            int sg[3] = { (sm & 1) ? -1 : 1, (sm & 2) ? -1 : 1, (sm & 4) ? -1 : 1 };
            for (int x = 0; x < L; ++x) {
                for (int y = 0; y < L; ++y) {
                    for (int z = 0; z < L; ++z) {
                        int c[3] = {x, y, z};
                        for (int a = 0; a < 3; ++a) {
                            int c2[3] = {c[0], c[1], c[2]};
                            c2[a] = (c2[a] + 1) % L;
                            int u1[3] = {
                                (sg[0] * c[p0] + 4 * L) % L,
                                (sg[1] * c[p1] + 4 * L) % L,
                                (sg[2] * c[p2] + 4 * L) % L
                            };
                            int u2[3] = {
                                (sg[0] * c2[p0] + 4 * L) % L,
                                (sg[1] * c2[p1] + 4 * L) % L,
                                (sg[2] * c2[p2] + 4 * L) % L
                            };
                            int a_img = (p0 == a) ? 0 : ((p1 == a) ? 1 : 2);
                            int base[3] = {u1[0], u1[1], u1[2]};
                            if (sg[a_img] < 0) base[a_img] = u2[a_img];
                            int e_in = 3 * ((x*L + y)*L + z) + a;
                            int e_out = 3 * ((base[0]*L + base[1])*L + base[2]) + a_img;
                            K_out[e_out] += K_in[e_in];
                        }
                    }
                }
            }
        }
    }
    for (int e = 0; e < Nb; ++e) K_out[e] *= (1.0 / 48.0);
}

static inline double radial_taper(double r, double R_cut) {
    if (r >= R_cut) return 0.0;
    double r0 = R_cut - 2.0;
    if (r <= r0) return 1.0;
    double t = (r - r0) / 2.0;
    return 0.5 * (1.0 + cos(M_PI * t));
}

void apply_B_delta(int L, int Nx, int Ny, int Nz, double K_inf, double R_cut,
                   const double *dK_L, double *dKx, double *dKy, double *dKz) {
    int N = Nx * Ny * Nz;
    memset(dKx, 0, (size_t)N * sizeof(double));
    memset(dKy, 0, (size_t)N * sizeof(double));
    memset(dKz, 0, (size_t)N * sizeof(double));
    int x0 = Nx / 2, y0 = Ny / 2, z0 = Nz / 2;
    int half = L / 2;
    double invK = 1.0 / K_inf;
    for (int dx = -half; dx < half; ++dx) {
        int lx = (dx + L) % L, px = x0 + dx;
        for (int dy = -half; dy < half; ++dy) {
            int ly = (dy + L) % L, py = y0 + dy;
            for (int dz = -half; dz < half; ++dz) {
                int lz = (dz + L) % L, pz = z0 + dz;
                int eL = 3 * ((lx * L + ly) * L + lz);
                int idx = idx3(px, py, pz, Ny, Nz);
                double wx = radial_taper(sqrt((dx+0.5)*(dx+0.5) + dy*dy + dz*dz), R_cut);
                double wy = radial_taper(sqrt(dx*dx + (dy+0.5)*(dy+0.5) + dz*dz), R_cut);
                double wz = radial_taper(sqrt(dx*dx + dy*dy + (dz+0.5)*(dz+0.5)), R_cut);
                if (wx > 0.0) dKx[idx] = wx * dK_L[eL + 0] * invK;
                if (wy > 0.0) dKy[idx] = wy * dK_L[eL + 1] * invK;
                if (wz > 0.0) dKz[idx] = wz * dK_L[eL + 2] * invK;
            }
        }
    }
}

void apply_BT_delta(int L, int Nx, int Ny, int Nz, double K_inf, double R_cut,
                    const double *gx, const double *gy, const double *gz, double *g_L_out) {
    int Nb = 3 * L * L * L;
    memset(g_L_out, 0, (size_t)Nb * sizeof(double));
    int x0 = Nx / 2, y0 = Ny / 2, z0 = Nz / 2;
    int half = L / 2;
    double invK = 1.0 / K_inf;
    for (int dx = -half; dx < half; ++dx) {
        int lx = (dx + L) % L, px = x0 + dx;
        for (int dy = -half; dy < half; ++dy) {
            int ly = (dy + L) % L, py = y0 + dy;
            for (int dz = -half; dz < half; ++dz) {
                int lz = (dz + L) % L, pz = z0 + dz;
                int eL = 3 * ((lx * L + ly) * L + lz);
                int idx = idx3(px, py, pz, Ny, Nz);
                double wx = radial_taper(sqrt((dx+0.5)*(dx+0.5) + dy*dy + dz*dz), R_cut);
                double wy = radial_taper(sqrt(dx*dx + (dy+0.5)*(dy+0.5) + dz*dz), R_cut);
                double wz = radial_taper(sqrt(dx*dx + dy*dy + (dz+0.5)*(dz+0.5)), R_cut);
                if (wx > 0.0) g_L_out[eL + 0] += wx * gx[idx] * invK;
                if (wy > 0.0) g_L_out[eL + 1] += wy * gy[idx] * invK;
                if (wz > 0.0) g_L_out[eL + 2] += wz * gz[idx] * invK;
            }
        }
    }
}

/* ============================================================================
 * 4. Unified Dual vs Lapse Periodic Probe, Exact Discrete Tangent, & Clocks
 * ============================================================================ */

static void probe_compute_force(
    int Nx, int Ny, int Nz,
    const double *q, const double *Kx, const double *Ky, const double *Kz,
    const double *Rs, int has_rung, int linear_mode, double *f
) {
    int N = Nx * Ny * Nz;
    memset(f, 0, (size_t)N * sizeof(double));
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 < Nx) ? x + 1 : 0;
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 < Ny) ? y + 1 : 0;
            for (int z = 0; z < Nz; ++z) {
                int zp = (z + 1 < Nz) ? z + 1 : 0;
                int i = idx3(x, y, z, Ny, Nz);
                int ixp = idx3(xp, y, z, Ny, Nz);
                int iyp = idx3(x, yp, z, Ny, Nz);
                int izp = idx3(x, y, zp, Ny, Nz);
                double qi = q[i];
                double fx, fy, fz;
                if (linear_mode) {
                    fx = Kx[i] * (q[ixp] - qi);
                    fy = Ky[i] * (q[iyp] - qi);
                    fz = Kz[i] * (q[izp] - qi);
                    if (has_rung) f[i] -= Rs[i] * qi;
                } else {
                    fx = Kx[i] * sin(q[ixp] - qi);
                    fy = Ky[i] * sin(q[iyp] - qi);
                    fz = Kz[i] * sin(q[izp] - qi);
                    if (has_rung) f[i] -= Rs[i] * sin(qi);
                }
                f[i] += fx + fy + fz;
                f[ixp] -= fx;
                f[iyp] -= fy;
                f[izp] -= fz;
            }
        }
    }
}

static void probe_energy_and_mom(
    int Nx, int Ny, int Nz,
    const double *q, const double *p, const double *f,
    const double *Kx, const double *Ky, const double *Kz,
    const double *Ssite, const double *Rs,
    int is_dual, int has_rung, int linear_mode, double dt, int y0,
    double *H_out, double *Hmod_out, double *Px_out, double *Py_out, double *ycent_out
) {
    double H = 0.0, f2s = 0.0, Px = 0.0, Py = 0.0, ynum = 0.0;
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 < Nx) ? x + 1 : 0, xm = (x > 0) ? x - 1 : Nx - 1;
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 < Ny) ? y + 1 : 0, ym = (y > 0) ? y - 1 : Ny - 1;
            double dy_rel = (double)(y - y0);
            for (int z = 0; z < Nz; ++z) {
                int zp = (z + 1 < Nz) ? z + 1 : 0, zm = (z > 0) ? z - 1 : Nz - 1;
                int i = idx3(x, y, z, Ny, Nz);
                int ixp = idx3(xp,y,z,Ny,Nz), ixm = idx3(xm,y,z,Ny,Nz);
                int iyp = idx3(x,yp,z,Ny,Nz), iym = idx3(x,ym,z,Ny,Nz);
                int izp = idx3(x,y,zp,Ny,Nz), izm = idx3(x,y,zm,Ny,Nz);
                double si = is_dual ? Ssite[i] : 1.0;
                double e_loc = 0.5 * si * p[i] * p[i];
                double dxp = q[ixp] - q[i], dxm = q[i] - q[ixm];
                double dyp = q[iyp] - q[i], dym = q[i] - q[iym];
                double dzp = q[izp] - q[i], dzm = q[i] - q[izm];
                double eb, er = 0.0;
                if (linear_mode) {
                    eb = 0.25 * (Kx[i]*dxp*dxp + Kx[ixm]*dxm*dxm
                               + Ky[i]*dyp*dyp + Ky[iym]*dym*dym
                               + Kz[i]*dzp*dzp + Kz[izm]*dzm*dzm);
                    if (has_rung) er = 0.5 * Rs[i] * q[i] * q[i];
                } else {
                    eb = 0.5 * (Kx[i]*one_minus_cos(dxp) + Kx[ixm]*one_minus_cos(dxm)
                              + Ky[i]*one_minus_cos(dyp) + Ky[iym]*one_minus_cos(dym)
                              + Kz[i]*one_minus_cos(dzp) + Kz[izm]*one_minus_cos(dzm));
                    if (has_rung) er = Rs[i] * one_minus_cos(q[i]);
                }
                double ei = e_loc + eb + er;
                H += ei;
                ynum += dy_rel * ei;
                if (f) f2s += si * f[i] * f[i];
                Px -= p[i] * 0.5 * (q[ixp] - q[ixm]);
                Py -= p[i] * 0.5 * (q[iyp] - q[iym]);
            }
        }
    }
    *H_out = H;
    if (Hmod_out) *Hmod_out = H - 0.125 * dt * dt * f2s;
    if (Px_out) *Px_out = Px;
    if (Py_out) *Py_out = Py;
    if (ycent_out) *ycent_out = (H > 1e-30) ? (ynum / H) : 0.0;
}

void run_probe_unified(
    int Nx, int Ny, int Nz,
    const double *q0, const double *p0,
    const double *Kx, const double *Ky, const double *Kz,
    const double *Ssite, const double *Rs,
    int is_dual, int has_rung, int linear_mode,
    double t0, double dt, int n_steps,
    const int *planes_x, int y0,
    double *S_out, double *ST_out, double *SY_out,
    double *H0_out, double *He_out, double *max_rel_H_out, double *max_rel_Hmod_out,
    double *Px0_out, double *dPy_out, double *yc0_out, double *yce_out,
    const double *proj_vec, /* optional length N clock projection eigenvector */
    double *proj_series_out /* optional length n_steps+1 */
) {
    int N = Nx * Ny * Nz;
    double *q = (double *)malloc((size_t)N * sizeof(double));
    double *p = (double *)malloc((size_t)N * sizeof(double));
    double *f = (double *)malloc((size_t)N * sizeof(double));
    memcpy(q, q0, (size_t)N * sizeof(double));
    memcpy(p, p0, (size_t)N * sizeof(double));

    probe_compute_force(Nx, Ny, Nz, q, Kx, Ky, Kz, Rs, has_rung, linear_mode, f);
    double H0, Hm0, Px0, Py0, yc0;
    probe_energy_and_mom(Nx, Ny, Nz, q, p, f, Kx, Ky, Kz, Ssite, Rs, is_dual, has_rung, linear_mode,
                         dt, y0, &H0, &Hm0, &Px0, &Py0, &yc0);
    if (proj_vec && proj_series_out) {
        double pr = 0.0;
        for (int i = 0; i < N; ++i) pr += proj_vec[i] * q[i];
        proj_series_out[0] = pr;
    }

    double S[3]={0,0,0}, ST[3]={0,0,0}, SY[3]={0,0,0};
    double max_dr = 0.0, max_drm = 0.0;
    int check_stride = (n_steps >= 40) ? (n_steps / 40) : 1;

    for (int st = 0; st < n_steps; ++st) {
        for (int i = 0; i < N; ++i) p[i] += 0.5 * dt * f[i];
        if (is_dual) {
            for (int i = 0; i < N; ++i) q[i] += dt * Ssite[i] * p[i];
        } else {
            for (int i = 0; i < N; ++i) q[i] += dt * p[i];
        }
        probe_compute_force(Nx, Ny, Nz, q, Kx, Ky, Kz, Rs, has_rung, linear_mode, f);
        for (int i = 0; i < N; ++i) p[i] += 0.5 * dt * f[i];

        if (planes_x) {
            double t_now = t0 + (st + 1) * dt;
            for (int ip = 0; ip < 3; ++ip) {
                int px = planes_x[ip];
                int pxp = (px + 1 < Nx) ? px + 1 : 0;
                double fl = 0.0, fly = 0.0;
                for (int y = 0; y < Ny; ++y) {
                    double dy_rel = (double)(y - y0);
                    for (int z = 0; z < Nz; ++z) {
                        int i0 = idx3(px, y, z, Ny, Nz), i1 = idx3(pxp, y, z, Ny, Nz);
                        double v0 = (is_dual ? Ssite[i0] : 1.0) * p[i0];
                        double v1 = (is_dual ? Ssite[i1] : 1.0) * p[i1];
                        double dq = linear_mode ? (q[i1] - q[i0]) : sin(q[i1] - q[i0]);
                        double jx = -0.5 * Kx[i0] * dq * (v0 + v1);
                        fl += jx;
                        fly += dy_rel * jx;
                    }
                }
                S[ip] += dt * fl;
                ST[ip] += dt * t_now * fl;
                SY[ip] += dt * fly;
            }
        }
        if (proj_vec && proj_series_out) {
            double pr = 0.0;
            for (int i = 0; i < N; ++i) pr += proj_vec[i] * q[i];
            proj_series_out[st + 1] = pr;
        }
        if ((st + 1) % check_stride == 0 || st == n_steps - 1) {
            double Hc, Hmc;
            probe_energy_and_mom(Nx, Ny, Nz, q, p, f, Kx, Ky, Kz, Ssite, Rs, is_dual, has_rung, linear_mode,
                                 dt, y0, &Hc, &Hmc, NULL, NULL, NULL);
            double dr = fabs(Hc - H0) / fmax(fabs(H0), 1e-30);
            double drm = fabs(Hmc - Hm0) / fmax(fabs(Hm0), 1e-30);
            if (dr > max_dr) max_dr = dr;
            if (drm > max_drm) max_drm = drm;
        }
    }

    double He, Hme, Pxe, Pye, yce;
    probe_energy_and_mom(Nx, Ny, Nz, q, p, f, Kx, Ky, Kz, Ssite, Rs, is_dual, has_rung, linear_mode,
                         dt, y0, &He, &Hme, &Pxe, &Pye, &yce);
    if (S_out && ST_out && SY_out) {
        for (int ip = 0; ip < 3; ++ip) {
            S_out[ip] = S[ip]; ST_out[ip] = ST[ip]; SY_out[ip] = SY[ip];
        }
    }
    *H0_out = H0; *He_out = He;
    *max_rel_H_out = max_dr; *max_rel_Hmod_out = max_drm;
    if (Px0_out) *Px0_out = Px0;
    if (dPy_out) *dPy_out = Pye - Py0;
    if (yc0_out) *yc0_out = yc0;
    if (yce_out) *yce_out = yce;
    free(q); free(p); free(f);
}

void run_tangent_unified(
    int Nx, int Ny, int Nz,
    const double *q0_in, const double *p0_in,
    const double *dKx, const double *dKy, const double *dKz, const double *dS,
    double mu2, double kin_scale, double bond_scale, double rung_scale,
    double t0, double dt, int n_steps,
    const int *planes_x, int y0,
    double *S0_out, double *ST0_out, double *SY0_out,
    double *dS_out, double *dST_out, double *dSY_out,
    double *Px0_out, double *dPy_out
) {
    int N = Nx * Ny * Nz;
    double *q0 = (double *)malloc((size_t)N * sizeof(double));
    double *p0 = (double *)malloc((size_t)N * sizeof(double));
    double *f0 = (double *)malloc((size_t)N * sizeof(double));
    double *q1 = (double *)calloc((size_t)N, sizeof(double));
    double *p1 = (double *)calloc((size_t)N, sizeof(double));
    double *f1 = (double *)malloc((size_t)N * sizeof(double));
    memcpy(q0, q0_in, (size_t)N * sizeof(double));
    memcpy(p0, p0_in, (size_t)N * sizeof(double));

    double Px0 = 0.0;
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 < Nx) ? x + 1 : 0, xm = (x > 0) ? x - 1 : Nx - 1;
        for (int y = 0; y < Ny; ++y)
            for (int z = 0; z < Nz; ++z) {
                int i = idx3(x, y, z, Ny, Nz);
                Px0 -= p0[i] * 0.5 * (q0[idx3(xp, y, z, Ny, Nz)] - q0[idx3(xm, y, z, Ny, Nz)]);
            }
    }

    double S0[3]={0}, ST0[3]={0}, SY0[3]={0}, dSa[3]={0}, dSTa[3]={0}, dSYa[3]={0};
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 < Nx) ? x + 1 : 0, xm = (x > 0) ? x - 1 : Nx - 1;
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 < Ny) ? y + 1 : 0, ym = (y > 0) ? y - 1 : Ny - 1;
            for (int z = 0; z < Nz; ++z) {
                int zp = (z + 1 < Nz) ? z + 1 : 0, zm = (z > 0) ? z - 1 : Nz - 1;
                int i = idx3(x, y, z, Ny, Nz);
                double qi = q0[i];
                double dxp = q0[idx3(xp,y,z,Ny,Nz)] - qi, dxm = q0[idx3(xm,y,z,Ny,Nz)] - qi;
                double dyp = q0[idx3(x,yp,z,Ny,Nz)] - qi, dym = q0[idx3(x,ym,z,Ny,Nz)] - qi;
                double dzp = q0[idx3(x,y,zp,Ny,Nz)] - qi, dzm = q0[idx3(x,y,zm,Ny,Nz)] - qi;
                f0[i] = dxp + dxm + dyp + dym + dzp + dzm - mu2 * qi;
                f1[i] = bond_scale * (dKx[i]*dxp + dKx[idx3(xm,y,z,Ny,Nz)]*dxm
                                    + dKy[i]*dyp + dKy[idx3(x,ym,z,Ny,Nz)]*dym
                                    + dKz[i]*dzp + dKz[idx3(x,y,zm,Ny,Nz)]*dzm)
                      - rung_scale * mu2 * dS[i] * qi;
            }
        }
    }

    for (int st = 0; st < n_steps; ++st) {
        for (int i = 0; i < N; ++i) {
            p0[i] += 0.5 * dt * f0[i];
            p1[i] += 0.5 * dt * f1[i];
            q0[i] += dt * p0[i];
            q1[i] += dt * (p1[i] + kin_scale * dS[i] * p0[i]);
        }
        for (int x = 0; x < Nx; ++x) {
            int xp = (x + 1 < Nx) ? x + 1 : 0, xm = (x > 0) ? x - 1 : Nx - 1;
            for (int y = 0; y < Ny; ++y) {
                int yp = (y + 1 < Ny) ? y + 1 : 0, ym = (y > 0) ? y - 1 : Ny - 1;
                for (int z = 0; z < Nz; ++z) {
                    int zp = (z + 1 < Nz) ? z + 1 : 0, zm = (z > 0) ? z - 1 : Nz - 1;
                    int i = idx3(x, y, z, Ny, Nz);
                    double qi = q0[i], q1i = q1[i];
                    double dxp = q0[idx3(xp,y,z,Ny,Nz)] - qi, dxm = q0[idx3(xm,y,z,Ny,Nz)] - qi;
                    double dyp = q0[idx3(x,yp,z,Ny,Nz)] - qi, dym = q0[idx3(x,ym,z,Ny,Nz)] - qi;
                    double dzp = q0[idx3(x,y,zp,Ny,Nz)] - qi, dzm = q0[idx3(x,y,zm,Ny,Nz)] - qi;
                    f0[i] = dxp + dxm + dyp + dym + dzp + dzm - mu2 * qi;
                    double l1 = (q1[idx3(xp,y,z,Ny,Nz)] - q1i) + (q1[idx3(xm,y,z,Ny,Nz)] - q1i)
                              + (q1[idx3(x,yp,z,Ny,Nz)] - q1i) + (q1[idx3(x,ym,z,Ny,Nz)] - q1i)
                              + (q1[idx3(x,y,zp,Ny,Nz)] - q1i) + (q1[idx3(x,y,zm,Ny,Nz)] - q1i)
                              - mu2 * q1i;
                    f1[i] = l1
                          + bond_scale * (dKx[i]*dxp + dKx[idx3(xm,y,z,Ny,Nz)]*dxm
                                        + dKy[i]*dyp + dKy[idx3(x,ym,z,Ny,Nz)]*dym
                                        + dKz[i]*dzp + dKz[idx3(x,y,zm,Ny,Nz)]*dzm)
                          - rung_scale * mu2 * dS[i] * qi;
                }
            }
        }
        for (int i = 0; i < N; ++i) {
            p0[i] += 0.5 * dt * f0[i];
            p1[i] += 0.5 * dt * f1[i];
        }
        double t_now = t0 + (st + 1) * dt;
        for (int ip = 0; ip < 3; ++ip) {
            int px = planes_x[ip];
            int pxp = (px + 1 < Nx) ? px + 1 : 0;
            double f0l = 0.0, f0y = 0.0, f1l = 0.0, f1y = 0.0;
            for (int y = 0; y < Ny; ++y) {
                double dy_rel = (double)(y - y0);
                for (int z = 0; z < Nz; ++z) {
                    int i0 = idx3(px, y, z, Ny, Nz), i1 = idx3(pxp, y, z, Ny, Nz);
                    double dq0 = q0[i1] - q0[i0], dq1 = q1[i1] - q1[i0];
                    double vs0 = p0[i0] + p0[i1];
                    double vs1 = (p1[i0] + kin_scale * dS[i0] * p0[i0])
                               + (p1[i1] + kin_scale * dS[i1] * p0[i1]);
                    double j0 = -0.5 * dq0 * vs0;
                    double j1 = -0.5 * (bond_scale * dKx[i0] * dq0 * vs0 + dq1 * vs0 + dq0 * vs1);
                    f0l += j0; f0y += dy_rel * j0;
                    f1l += j1; f1y += dy_rel * j1;
                }
            }
            S0[ip] += dt * f0l; ST0[ip] += dt * t_now * f0l; SY0[ip] += dt * f0y;
            dSa[ip] += dt * f1l; dSTa[ip] += dt * t_now * f1l; dSYa[ip] += dt * f1y;
        }
    }

    double dPye = 0.0;
    for (int x = 0; x < Nx; ++x)
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 < Ny) ? y + 1 : 0, ym = (y > 0) ? y - 1 : Ny - 1;
            for (int z = 0; z < Nz; ++z) {
                int i = idx3(x, y, z, Ny, Nz);
                double g0 = 0.5 * (q0[idx3(x,yp,z,Ny,Nz)] - q0[idx3(x,ym,z,Ny,Nz)]);
                double g1 = 0.5 * (q1[idx3(x,yp,z,Ny,Nz)] - q1[idx3(x,ym,z,Ny,Nz)]);
                dPye -= (p1[i] * g0 + p0[i] * g1);
            }
        }
    for (int ip = 0; ip < 3; ++ip) {
        S0_out[ip]=S0[ip]; ST0_out[ip]=ST0[ip]; SY0_out[ip]=SY0[ip];
        dS_out[ip]=dSa[ip]; dST_out[ip]=dSTa[ip]; dSY_out[ip]=dSYa[ip];
    }
    *Px0_out = Px0; *dPy_out = dPye;
    free(q0); free(p0); free(f0); free(q1); free(p1); free(f1);
}

/* Live continuing dK/dt != 0 CLR passage with exact dual kinetic+bond adjoint backreaction */
void run_live_passage_unified(
    int L, int Nx, int Ny, int Nz,
    const double *K_init_L, double beta_eq, double K_eq, double c_inf,
    const double *src_mask_L, double R_cut,
    const double *q0, const double *p0, double mu, int is_dual,
    int fb_on, double t0, double dt, int n_steps,
    int clr_stride, int pre_epochs, int sweeps_per_ep, int n_or, double eta_dt,
    uint32_t k0, uint32_t k1,
    const int *planes_x, int y0,
    double *S_out, double *ST_out, double *SY_out,
    double *H0_out, double *He_out, double *Px0_out, double *dPy_out,
    double *W_signed_out, double *W_abs_out, double *jump_err_max_out,
    double *min_K_live_out, double *max_abs_dK_step_out
) {
    int NsL = L * L * L, NbL = 3 * NsL;
    int N = Nx * Ny * Nz;
    double *th0 = (double *)malloc((size_t)NsL * sizeof(double));
    double *c0 = (double *)malloc((size_t)NsL * sizeof(double));
    double *s0 = (double *)malloc((size_t)NsL * sizeof(double));
    double *th1 = (double *)malloc((size_t)NsL * sizeof(double));
    double *c1 = (double *)malloc((size_t)NsL * sizeof(double));
    double *s1 = (double *)malloc((size_t)NsL * sizeof(double));
    double *K_L = (double *)malloc((size_t)NbL * sizeof(double));
    double *dE_L = (double *)malloc((size_t)NbL * sizeof(double));
    double *g_L = (double *)malloc((size_t)NbL * sizeof(double));
    double *dK_L_buf = (double *)malloc((size_t)NbL * sizeof(double));

    double *q = (double *)malloc((size_t)N * sizeof(double));
    double *p = (double *)malloc((size_t)N * sizeof(double));
    double *f = (double *)malloc((size_t)N * sizeof(double));
    double *Kx = (double *)malloc((size_t)N * sizeof(double));
    double *Ky = (double *)malloc((size_t)N * sizeof(double));
    double *Kz = (double *)malloc((size_t)N * sizeof(double));
    double *Ssite = (double *)malloc((size_t)N * sizeof(double));
    double *Rs = (double *)malloc((size_t)N * sizeof(double));
    double *gx = (double *)malloc((size_t)N * sizeof(double));
    double *gy = (double *)malloc((size_t)N * sizeof(double));
    double *gz = (double *)malloc((size_t)N * sizeof(double));

    memcpy(K_L, K_init_L, (size_t)NbL * sizeof(double));
    memcpy(q, q0, (size_t)N * sizeof(double));
    memcpy(p, p0, (size_t)N * sizeof(double));

    for (int i = 0; i < NsL; ++i) {
        uint32_t rnd[4];
        philox4x32_10((uint32_t)i, 0u, 0u, 0x11FEu, k0, k1, rnd);
        double a = (2.0 * u01_open(rnd[0]) - 1.0) * 0.25;
        th0[i] = th1[i] = a; c0[i] = c1[i] = cos(a); s0[i] = s1[i] = sin(a);
    }
    uint32_t sw = 1u;
    double t_val = beta_eq * K_eq;
    for (int i = 0; i < 60; ++i) mc_sweep_uniform(L, th0, c0, s0, t_val, n_or, k0, k1, sw++);
    memcpy(th1, th0, (size_t)NsL * sizeof(double));
    memcpy(c1, c0, (size_t)NsL * sizeof(double));
    memcpy(s1, s0, (size_t)NsL * sizeof(double));

    double inv_sw = 1.0 / (double)sweeps_per_ep;
    int has_rung = (mu > 0.0) ? 1 : 0;
    double mu2 = mu * mu;

    /* Pre-thermalize coupled live CLR epochs */
    for (int pe = 0; pe < pre_epochs; ++pe) {
        memset(dE_L, 0, (size_t)NbL * sizeof(double));
        for (int si = 0; si < sweeps_per_ep; ++si) {
            mc_sweep_coupled(L, th0, c0, s0, th1, c1, s1, K_eq, K_L, beta_eq, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x*L+y)*L+z;
                        int sx = (xp*L+y)*L+z, sy = (x*L+yp)*L+z, sz = (x*L+y)*L+zp;
                        dE_L[3*s+0] += (c1[sx]*c1[s]+s1[sx]*s1[s]) - (c0[sx]*c0[s]+s0[sx]*s0[s]);
                        dE_L[3*s+1] += (c1[sy]*c1[s]+s1[sy]*s1[s]) - (c0[sy]*c0[s]+s0[sy]*s0[s]);
                        dE_L[3*s+2] += (c1[sz]*c1[s]+s1[sz]*s1[s]) - (c0[sz]*c0[s]+s0[sz]*s0[s]);
                    }
                }
            }
        }
        for (int e = 0; e < NbL; ++e) {
            double c_used = c_inf + dE_L[e] * inv_sw - (src_mask_L ? src_mask_L[e] : 0.0);
            double Kn = K_L[e] + eta_dt * (c_used * bessel_R_U1(K_L[e]) - K_L[e] / 3.0);
            if (Kn < 0.05) Kn = 0.05;
            K_L[e] = Kn;
        }
    }

    /* Helper macro to embed K_L into Kx,Ky,Kz,Ssite,Rs */
    #define REFRESH_EMBED() do { \
        for (int e_ = 0; e_ < NbL; ++e_) dK_L_buf[e_] = K_L[e_] - K_eq; \
        apply_B_delta(L, Nx, Ny, Nz, K_eq, R_cut, dK_L_buf, Kx, Ky, Kz); \
        for (int i_ = 0; i_ < N; ++i_) { Kx[i_] += 1.0; Ky[i_] += 1.0; Kz[i_] += 1.0; } \
        for (int x_ = 0; x_ < Nx; ++x_) { \
            int xm_ = (x_ > 0) ? x_ - 1 : Nx - 1; \
            for (int y_ = 0; y_ < Ny; ++y_) { \
                int ym_ = (y_ > 0) ? y_ - 1 : Ny - 1; \
                for (int z_ = 0; z_ < Nz; ++z_) { \
                    int zm_ = (z_ > 0) ? z_ - 1 : Nz - 1; \
                    int i_ = idx3(x_, y_, z_, Ny, Nz); \
                    double sm_ = (Kx[i_] + Kx[idx3(xm_,y_,z_,Ny,Nz)] \
                                + Ky[i_] + Ky[idx3(x_,ym_,z_,Ny,Nz)] \
                                + Kz[i_] + Kz[idx3(x_,y_,zm_,Ny,Nz)]) / 6.0; \
                    Ssite[i_] = sm_; \
                    Rs[i_] = has_rung ? (mu2 * (is_dual ? 1.0 : sm_)) : 0.0; \
                } \
            } \
        } \
    } while(0)

    REFRESH_EMBED();
    probe_compute_force(Nx, Ny, Nz, q, Kx, Ky, Kz, Rs, has_rung, 0, f);
    double H0, Px0, Py0;
    probe_energy_and_mom(Nx, Ny, Nz, q, p, f, Kx, Ky, Kz, Ssite, Rs, is_dual, has_rung, 0,
                         dt, y0, &H0, NULL, &Px0, &Py0, NULL);

    double S[3]={0,0,0}, ST[3]={0,0,0}, SY[3]={0,0,0};
    double W_signed = 0.0, W_abs = 0.0, jump_err_max = 0.0;
    double min_K_live = K_eq, max_step = 0.0;

    for (int st = 0; st < n_steps; ++st) {
        for (int i = 0; i < N; ++i) p[i] += 0.5 * dt * f[i];
        if (is_dual) {
            for (int i = 0; i < N; ++i) q[i] += dt * Ssite[i] * p[i];
        } else {
            for (int i = 0; i < N; ++i) q[i] += dt * p[i];
        }
        probe_compute_force(Nx, Ny, Nz, q, Kx, Ky, Kz, Rs, has_rung, 0, f);
        for (int i = 0; i < N; ++i) p[i] += 0.5 * dt * f[i];

        double t_now = t0 + (st + 1) * dt;
        for (int ip = 0; ip < 3; ++ip) {
            int px = planes_x[ip];
            int pxp = (px + 1 < Nx) ? px + 1 : 0;
            double fl = 0.0, fly = 0.0;
            for (int y = 0; y < Ny; ++y) {
                double dy_rel = (double)(y - y0);
                for (int z = 0; z < Nz; ++z) {
                    int i0 = idx3(px, y, z, Ny, Nz), i1 = idx3(pxp, y, z, Ny, Nz);
                    double v0 = (is_dual ? Ssite[i0] : 1.0) * p[i0];
                    double v1 = (is_dual ? Ssite[i1] : 1.0) * p[i1];
                    double jx = -0.5 * Kx[i0] * sin(q[i1] - q[i0]) * (v0 + v1);
                    fl += jx; fly += dy_rel * jx;
                }
            }
            S[ip] += dt * fl; ST[ip] += dt * t_now * fl; SY[ip] += dt * fly;
        }

        if ((st + 1) % clr_stride == 0) {
            /* Compute exact instantaneous energy derivative g_L = B^T (dH/dK_embed) */
            for (int x = 0; x < Nx; ++x) {
                int xp = (x + 1 < Nx) ? x + 1 : 0;
                for (int y = 0; y < Ny; ++y) {
                    int yp = (y + 1 < Ny) ? y + 1 : 0;
                    for (int z = 0; z < Nz; ++z) {
                        int zp = (z + 1 < Nz) ? z + 1 : 0;
                        int i = idx3(x, y, z, Ny, Nz);
                        int ix = idx3(xp,y,z,Ny,Nz), iy = idx3(x,yp,z,Ny,Nz), iz = idx3(x,y,zp,Ny,Nz);
                        double bx = one_minus_cos(q[ix] - q[i]);
                        double by = one_minus_cos(q[iy] - q[i]);
                        double bz = one_minus_cos(q[iz] - q[i]);
                        if (is_dual) {
                            double t0_ = p[i] * p[i];
                            gx[i] = bx + (t0_ + p[ix]*p[ix]) / 12.0;
                            gy[i] = by + (t0_ + p[iy]*p[iy]) / 12.0;
                            gz[i] = bz + (t0_ + p[iz]*p[iz]) / 12.0;
                        } else {
                            double r0 = has_rung ? mu2 * one_minus_cos(q[i]) : 0.0;
                            double rx = has_rung ? mu2 * one_minus_cos(q[ix]) : 0.0;
                            double ry = has_rung ? mu2 * one_minus_cos(q[iy]) : 0.0;
                            double rz = has_rung ? mu2 * one_minus_cos(q[iz]) : 0.0;
                            gx[i] = bx + (r0 + rx) / 6.0;
                            gy[i] = by + (r0 + ry) / 6.0;
                            gz[i] = bz + (r0 + rz) / 6.0;
                        }
                    }
                }
            }
            apply_BT_delta(L, Nx, Ny, Nz, K_eq, R_cut, gx, gy, gz, g_L);

            double H_bef;
            probe_energy_and_mom(Nx, Ny, Nz, q, p, NULL, Kx, Ky, Kz, Ssite, Rs, is_dual, has_rung, 0,
                                 dt, y0, &H_bef, NULL, NULL, NULL, NULL);

            /* Coupled 3D XY sweeps & CLR bond jump */
            memset(dE_L, 0, (size_t)NbL * sizeof(double));
            for (int si = 0; si < sweeps_per_ep; ++si) {
                mc_sweep_coupled(L, th0, c0, s0, th1, c1, s1, K_eq, K_L, beta_eq, n_or, k0, k1, sw++);
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1;
                        for (int z = 0; z < L; ++z) {
                            int zp = (z + 1 == L) ? 0 : z + 1;
                            int s = (x*L+y)*L+z;
                            int sx = (xp*L+y)*L+z, sy = (x*L+yp)*L+z, sz = (x*L+y)*L+zp;
                            dE_L[3*s+0] += (c1[sx]*c1[s]+s1[sx]*s1[s]) - (c0[sx]*c0[s]+s0[sx]*s0[s]);
                            dE_L[3*s+1] += (c1[sy]*c1[s]+s1[sy]*s1[s]) - (c0[sy]*c0[s]+s0[sy]*s0[s]);
                            dE_L[3*s+2] += (c1[sz]*c1[s]+s1[sz]*s1[s]) - (c0[sz]*c0[s]+s0[sz]*s0[s]);
                        }
                    }
                }
            }
            double w_pred = 0.0;
            for (int e = 0; e < NbL; ++e) {
                double c_used = c_inf + dE_L[e] * inv_sw - (src_mask_L ? src_mask_L[e] : 0.0) - (fb_on ? g_L[e] : 0.0);
                double dK = eta_dt * (c_used * bessel_R_U1(K_L[e]) - K_L[e] / 3.0);
                double Kn = K_L[e] + dK;
                if (Kn < 0.05) { dK = 0.05 - K_L[e]; Kn = 0.05; }
                K_L[e] = Kn;
                w_pred += g_L[e] * dK;
                if (Kn < min_K_live) min_K_live = Kn;
                if (fabs(dK) > max_step) max_step = fabs(dK);
            }
            REFRESH_EMBED();
            double H_aft;
            probe_energy_and_mom(Nx, Ny, Nz, q, p, NULL, Kx, Ky, Kz, Ssite, Rs, is_dual, has_rung, 0,
                                 dt, y0, &H_aft, NULL, NULL, NULL, NULL);
            double dH_act = H_aft - H_bef;
            double jerr = fabs(dH_act - w_pred) / fmax(fabs(H_bef), 1e-30);
            if (jerr > jump_err_max) jump_err_max = jerr;
            W_signed += dH_act;
            W_abs += fabs(dH_act);
            probe_compute_force(Nx, Ny, Nz, q, Kx, Ky, Kz, Rs, has_rung, 0, f);
        }
    }
    #undef REFRESH_EMBED

    double He, Pxe, Pye;
    probe_energy_and_mom(Nx, Ny, Nz, q, p, f, Kx, Ky, Kz, Ssite, Rs, is_dual, has_rung, 0,
                         dt, y0, &He, NULL, &Pxe, &Pye, NULL);
    for (int ip = 0; ip < 3; ++ip) { S_out[ip]=S[ip]; ST_out[ip]=ST[ip]; SY_out[ip]=SY[ip]; }
    *H0_out = H0; *He_out = He; *Px0_out = Px0; *dPy_out = Pye - Py0;
    *W_signed_out = W_signed; *W_abs_out = W_abs; *jump_err_max_out = jump_err_max;
    *min_K_live_out = min_K_live; *max_abs_dK_step_out = max_step;

    free(th0); free(c0); free(s0); free(th1); free(c1); free(s1);
    free(K_L); free(dE_L); free(g_L); free(dK_L_buf);
    free(q); free(p); free(f); free(Kx); free(Ky); free(Kz); free(Ssite); free(Rs);
    free(gx); free(gy); free(gz);
}

/* ============================================================================
 * 5. Exact 3D Static Yukawa Physical Ruler Solver (CG to < 1e-13)
 *    Solves (-div(K grad G) + M_eff * mu_r^2 * G) = rhs on periodic L^3
 * ============================================================================ */

static void apply_yukawa_op(int L, const double *Kx, const double *Ky, const double *Kz,
                            const double *Meff, double mu2, const double *v, double *out) {
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int i = (x * L + y) * L + z;
                double vi = v[i];
                double acc = Meff[i] * mu2 * vi;
                acc += Kx[i] * (vi - v[(xp*L+y)*L+z]) + Kx[(xm*L+y)*L+z] * (vi - v[(xm*L+y)*L+z]);
                acc += Ky[i] * (vi - v[(x*L+yp)*L+z]) + Ky[(x*L+ym)*L+z] * (vi - v[(x*L+ym)*L+z]);
                acc += Kz[i] * (vi - v[(x*L+y)*L+zp]) + Kz[(x*L+y)*L+zm] * (vi - v[(x*L+y)*L+zm]);
                out[i] = acc;
            }
        }
    }
}

void solve_yukawa_3d_cg(
    int L, const double *Kx, const double *Ky, const double *Kz,
    const double *Meff, double mu2, const double *rhs,
    int max_iter, double tol, double *sol_out, double *rel_res_out, int *iters_out
) {
    int N = L * L * L;
    double *x = (double *)calloc((size_t)N, sizeof(double));
    double *r = (double *)malloc((size_t)N * sizeof(double));
    double *p = (double *)malloc((size_t)N * sizeof(double));
    double *Ap = (double *)malloc((size_t)N * sizeof(double));
    memcpy(r, rhs, (size_t)N * sizeof(double));
    memcpy(p, rhs, (size_t)N * sizeof(double));
    double rr = 0.0;
    for (int i = 0; i < N; ++i) rr += r[i] * r[i];
    double r0 = sqrt(rr);
    int it = 0;
    for (it = 0; it < max_iter; ++it) {
        if (sqrt(rr) <= tol * fmax(r0, 1e-30)) break;
        apply_yukawa_op(L, Kx, Ky, Kz, Meff, mu2, p, Ap);
        double pAp = 0.0;
        for (int i = 0; i < N; ++i) pAp += p[i] * Ap[i];
        double alpha = rr / fmax(pAp, 1e-30);
        double rr_new = 0.0;
        for (int i = 0; i < N; ++i) {
            x[i] += alpha * p[i];
            r[i] -= alpha * Ap[i];
            rr_new += r[i] * r[i];
        }
        double beta = rr_new / fmax(rr, 1e-30);
        for (int i = 0; i < N; ++i) p[i] = r[i] + beta * p[i];
        rr = rr_new;
    }
    memcpy(sol_out, x, (size_t)N * sizeof(double));
    *rel_res_out = sqrt(rr) / fmax(r0, 1e-30);
    *iters_out = it;
    free(x); free(r); free(p); free(Ap);
}

/* ============================================================================
 * 6. Unpinned (src_mask == 0) Active Living 3D XY + Bessel CLR Source Engine
 *    Supports BOTH dual (is_dual=1, kinetic+bond adjoint) and lapse (is_dual=0)
 * ============================================================================ */

static void matter_site_means(int L, const double *K, double inv_Keq, double *Ssite) {
    for (int x = 0; x < L; ++x) {
        int xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                double sm = K[3*s+0] + K[3*((xm*L+y)*L+z)+0]
                          + K[3*s+1] + K[3*((x*L+ym)*L+z)+1]
                          + K[3*s+2] + K[3*((x*L+y)*L+zm)+2];
                Ssite[s] = sm * (inv_Keq / 6.0);
            }
        }
    }
}

static void matter_force_L(int L, const double *q, const double *K, const double *Ssite,
                           const double *mu2_site, int is_dual, double inv_Keq, double *f) {
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                int sxp = (xp*L+y)*L+z, sxm = (xm*L+y)*L+z;
                int syp = (x*L+yp)*L+z, sym = (x*L+ym)*L+z;
                int szp = (x*L+y)*L+zp, szm = (x*L+y)*L+zm;
                double qs = q[s];
                double acc = K[3*s+0]*sin(q[sxp]-qs) + K[3*sxm+0]*sin(q[sxm]-qs)
                           + K[3*s+1]*sin(q[syp]-qs) + K[3*sym+1]*sin(q[sym]-qs)
                           + K[3*s+2]*sin(q[szp]-qs) + K[3*szm+2]*sin(q[szm]-qs);
                acc *= inv_Keq;
                double mr = mu2_site[s];
                if (mr > 0.0) {
                    acc -= (is_dual ? mr : (mr * Ssite[s])) * sin(qs);
                }
                f[s] = acc;
            }
        }
    }
}

static void matter_accum_g_and_energy_L(
    int L, const double *q, const double *p, const double *K, const double *Ssite,
    const double *mu2_site, int is_dual, double K_eq, double weight,
    double *g_accum, double *H_out, double *T_out, double *Vb_out, double *Vr_out,
    double *sum_Kg_out
) {
    double inv_Keq = 1.0 / K_eq;
    double T = 0.0, Vb = 0.0, Vr = 0.0, sKg = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int s = (x * L + y) * L + z;
                int sx = (xp*L+y)*L+z, sy = (x*L+yp)*L+z, sz = (x*L+y)*L+zp;
                double qs = q[s], ps = p[s];
                double si = is_dual ? Ssite[s] : 1.0;
                T += 0.5 * si * ps * ps;
                double bx = one_minus_cos(q[sx] - qs);
                double by = one_minus_cos(q[sy] - qs);
                double bz = one_minus_cos(q[sz] - qs);
                double kx = K[3*s+0], ky = K[3*s+1], kz = K[3*s+2];
                Vb += (kx*bx + ky*by + kz*bz) * inv_Keq;
                double m0 = mu2_site[s] * one_minus_cos(qs);
                Vr += is_dual ? m0 : (Ssite[s] * m0);

                double gx, gy, gz;
                if (is_dual) {
                    double p2 = ps * ps;
                    gx = (bx + (p2 + p[sx]*p[sx]) / 12.0) * inv_Keq;
                    gy = (by + (p2 + p[sy]*p[sy]) / 12.0) * inv_Keq;
                    gz = (bz + (p2 + p[sz]*p[sz]) / 12.0) * inv_Keq;
                } else {
                    double mx = mu2_site[sx] * one_minus_cos(q[sx]);
                    double my = mu2_site[sy] * one_minus_cos(q[sy]);
                    double mz = mu2_site[sz] * one_minus_cos(q[sz]);
                    gx = (bx + (m0 + mx) / 6.0) * inv_Keq;
                    gy = (by + (m0 + my) / 6.0) * inv_Keq;
                    gz = (bz + (m0 + mz) / 6.0) * inv_Keq;
                }
                if (g_accum) {
                    g_accum[3*s+0] += weight * gx;
                    g_accum[3*s+1] += weight * gy;
                    g_accum[3*s+2] += weight * gz;
                }
                sKg += kx*gx + ky*gy + kz*gz;
            }
        }
    }
    if (H_out) *H_out = T + Vb + Vr;
    if (T_out) *T_out = T;
    if (Vb_out) *Vb_out = Vb;
    if (Vr_out) *Vr_out = Vr;
    if (sum_Kg_out) *sum_Kg_out = sKg;
}

void run_active_source_living(
    int L, double beta_eq, double K_eq, double c_inf,
    const double *q0, const double *p0, const double *mu2_site,
    int is_dual, int fb_on,
    int n_therm0, int n_eq_ep, int n_prod_ep,
    int n_mat_per_ep, double dt_mat, int n_sw_ep, int n_or, double eta_dt,
    uint32_t k0, uint32_t k1,
    double *K_mean_out, double *K_early_out, double *K_late_out,
    double *dK_sum_series_out, /* optional length n_eq_ep + n_prod_ep: sum_e (K_e - K_eq) */
    double *Kg_series_out,     /* optional length n_eq_ep + n_prod_ep: epoch-mean sum(K*g) */
    double *stats_out          /* length 12 */
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *th0 = (double *)malloc((size_t)Ns * sizeof(double));
    double *c0 = (double *)malloc((size_t)Ns * sizeof(double));
    double *s0 = (double *)malloc((size_t)Ns * sizeof(double));
    double *th1 = (double *)malloc((size_t)Ns * sizeof(double));
    double *c1 = (double *)malloc((size_t)Ns * sizeof(double));
    double *s1 = (double *)malloc((size_t)Ns * sizeof(double));
    double *K = (double *)malloc((size_t)Nb * sizeof(double));
    double *dE = (double *)malloc((size_t)Nb * sizeof(double));
    double *g_ep = (double *)malloc((size_t)Nb * sizeof(double));
    double *g_inst = (double *)malloc((size_t)Nb * sizeof(double));
    double *Ssite = (double *)malloc((size_t)Ns * sizeof(double));
    double *q = (double *)malloc((size_t)Ns * sizeof(double));
    double *p = (double *)malloc((size_t)Ns * sizeof(double));
    double *f = (double *)malloc((size_t)Ns * sizeof(double));

    memcpy(q, q0, (size_t)Ns * sizeof(double));
    memcpy(p, p0, (size_t)Ns * sizeof(double));
    for (int e = 0; e < Nb; ++e) K[e] = K_eq;
    double inv_Keq = 1.0 / K_eq;
    matter_site_means(L, K, inv_Keq, Ssite);

    for (int i = 0; i < Ns; ++i) {
        uint32_t rnd[4];
        philox4x32_10((uint32_t)i, 0u, 0u, 0xAC71u, k0, k1, rnd);
        double a = (2.0 * u01_open(rnd[0]) - 1.0) * 0.25;
        th0[i] = th1[i] = a; c0[i] = c1[i] = cos(a); s0[i] = s1[i] = sin(a);
    }
    uint32_t sw = 1u;
    double t_val = beta_eq * K_eq;
    for (int i = 0; i < n_therm0; ++i) mc_sweep_uniform(L, th0, c0, s0, t_val, n_or, k0, k1, sw++);
    memcpy(th1, th0, (size_t)Ns * sizeof(double));
    memcpy(c1, c0, (size_t)Ns * sizeof(double));
    memcpy(s1, s0, (size_t)Ns * sizeof(double));

    if (K_mean_out) memset(K_mean_out, 0, (size_t)Nb * sizeof(double));
    if (K_early_out) memset(K_early_out, 0, (size_t)Nb * sizeof(double));
    if (K_late_out) memset(K_late_out, 0, (size_t)Nb * sizeof(double));

    matter_force_L(L, q, K, Ssite, mu2_site, is_dual, inv_Keq, f);
    int total_ep = n_eq_ep + n_prod_ep;
    int half_prod = n_prod_ep / 2;
    double inv_nmat = 1.0 / (double)n_mat_per_ep;
    double inv_sw = 1.0 / (double)n_sw_ep;

    double euler_err_max = 0.0, jump_err_max = 0.0;
    double W_signed = 0.0, W_abs = 0.0;
    double min_K_live = K_eq, max_g_ep = 0.0;
    double sum_Kg_prod = 0.0, sum_H_prod = 0.0, sum_T_prod = 0.0, sum_Vb_prod = 0.0, sum_Vr_prod = 0.0;

    for (int ep = 0; ep < total_ep; ++ep) {
        memset(g_ep, 0, (size_t)Nb * sizeof(double));
        double ep_Kg = 0.0;
        for (int st = 0; st < n_mat_per_ep; ++st) {
            for (int i = 0; i < Ns; ++i) p[i] += 0.5 * dt_mat * f[i];
            if (is_dual) {
                for (int i = 0; i < Ns; ++i) q[i] += dt_mat * Ssite[i] * p[i];
            } else {
                for (int i = 0; i < Ns; ++i) q[i] += dt_mat * p[i];
            }
            matter_force_L(L, q, K, Ssite, mu2_site, is_dual, inv_Keq, f);
            for (int i = 0; i < Ns; ++i) p[i] += 0.5 * dt_mat * f[i];

            double Hc, Tc, Vbc, Vrc, sKg;
            matter_accum_g_and_energy_L(L, q, p, K, Ssite, mu2_site, is_dual, K_eq, inv_nmat,
                                        g_ep, &Hc, &Tc, &Vbc, &Vrc, &sKg);
            double target = is_dual ? (Tc + Vbc) : (Vbc + Vrc);
            double er = fabs(sKg - target) / fmax(fabs(target), 1e-30);
            if (er > euler_err_max) euler_err_max = er;
            ep_Kg += sKg * inv_nmat;
            if (ep >= n_eq_ep) {
                sum_Kg_prod += sKg * inv_nmat;
                sum_H_prod += Hc * inv_nmat;
                sum_T_prod += Tc * inv_nmat;
                sum_Vb_prod += Vbc * inv_nmat;
                sum_Vr_prod += Vrc * inv_nmat;
            }
        }
        if (Kg_series_out) Kg_series_out[ep] = ep_Kg;
        for (int e = 0; e < Nb; ++e) if (g_ep[e] > max_g_ep) max_g_ep = g_ep[e];

        /* Coupled 3D XY sweeps */
        memset(dE, 0, (size_t)Nb * sizeof(double));
        for (int si = 0; si < n_sw_ep; ++si) {
            mc_sweep_coupled(L, th0, c0, s0, th1, c1, s1, K_eq, K, beta_eq, n_or, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x*L+y)*L+z;
                        int sx = (xp*L+y)*L+z, sy = (x*L+yp)*L+z, sz = (x*L+y)*L+zp;
                        dE[3*s+0] += (c1[sx]*c1[s]+s1[sx]*s1[s]) - (c0[sx]*c0[s]+s0[sx]*s0[s]);
                        dE[3*s+1] += (c1[sy]*c1[s]+s1[sy]*s1[s]) - (c0[sy]*c0[s]+s0[sy]*s0[s]);
                        dE[3*s+2] += (c1[sz]*c1[s]+s1[sz]*s1[s]) - (c0[sz]*c0[s]+s0[sz]*s0[s]);
                    }
                }
            }
        }

        /* Instantaneous H_bef and g_inst for exact jump-work audit */
        double H_bef;
        memset(g_inst, 0, (size_t)Nb * sizeof(double));
        matter_accum_g_and_energy_L(L, q, p, K, Ssite, mu2_site, is_dual, K_eq, 1.0,
                                    g_inst, &H_bef, NULL, NULL, NULL, NULL);

        double w_pred = 0.0, dK_sum = 0.0;
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_inf + dE[e] * inv_sw - (fb_on ? g_ep[e] : 0.0);
            double dK = eta_dt * (c_used * bessel_R_U1(K[e]) - K[e] / 3.0);
            double Kn = K[e] + dK;
            if (Kn < 0.05) { dK = 0.05 - K[e]; Kn = 0.05; }
            K[e] = Kn;
            w_pred += g_inst[e] * dK;
            dK_sum += (Kn - K_eq);
            if (Kn < min_K_live) min_K_live = Kn;
            if (ep >= n_eq_ep && K_mean_out) {
                K_mean_out[e] += Kn;
                if (K_early_out && ep - n_eq_ep < half_prod) K_early_out[e] += Kn;
                else if (K_late_out && ep - n_eq_ep >= half_prod) K_late_out[e] += Kn;
            }
        }
        if (dK_sum_series_out) dK_sum_series_out[ep] = dK_sum;

        matter_site_means(L, K, inv_Keq, Ssite);
        double H_aft;
        matter_accum_g_and_energy_L(L, q, p, K, Ssite, mu2_site, is_dual, K_eq, 0.0,
                                    NULL, &H_aft, NULL, NULL, NULL, NULL);
        double dH_act = H_aft - H_bef;
        double jerr = fabs(dH_act - w_pred) / fmax(fabs(H_bef), 1e-30);
        if (jerr > jump_err_max) jump_err_max = jerr;
        W_signed += dH_act;
        W_abs += fabs(dH_act);
        matter_force_L(L, q, K, Ssite, mu2_site, is_dual, inv_Keq, f);
    }

    if (n_prod_ep > 0) {
        double inv_p = 1.0 / (double)n_prod_ep;
        double inv_e = 1.0 / (double)half_prod;
        double inv_l = 1.0 / (double)(n_prod_ep - half_prod);
        for (int e = 0; e < Nb; ++e) {
            if (K_mean_out) K_mean_out[e] *= inv_p;
            if (K_early_out) K_early_out[e] *= inv_e;
            if (K_late_out) K_late_out[e] *= inv_l;
        }
        stats_out[0] = sum_Kg_prod * inv_p;
        stats_out[1] = sum_H_prod * inv_p;
        stats_out[2] = sum_T_prod * inv_p;
        stats_out[3] = sum_Vb_prod * inv_p;
        stats_out[4] = sum_Vr_prod * inv_p;
    } else {
        for (int i = 0; i < 5; ++i) stats_out[i] = 0.0;
    }
    stats_out[5] = euler_err_max;
    stats_out[6] = jump_err_max;
    stats_out[7] = W_signed;
    stats_out[8] = W_abs;
    stats_out[9] = min_K_live;
    stats_out[10] = max_g_ep;
    stats_out[11] = (double)total_ep;

    free(th0); free(c0); free(s0); free(th1); free(c1); free(s1);
    free(K); free(dE); free(g_ep); free(g_inst); free(Ssite); free(q); free(p); free(f);
}

/* ============================================================================
 * 7. Exact Spectral Derivative, Calibrated U_CLR(K), & Closed 3-Flow Yoshida-4
 * ============================================================================ */

static void build_spectral_D_kernel(int L, double *dk) {
    dk[0] = 0.0;
    double invL = 1.0 / (double)L;
    for (int d = 1; d < L; ++d) {
        double acc = 0.0;
        for (int m = 1; m < L / 2; ++m) {
            double k = 2.0 * M_PI * (double)m * invL;
            acc -= 2.0 * k * sin(k * (double)d);
        }
        dk[d] = acc * invL;
    }
}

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

static double dot_Dy_bonds(int L, const double *dk, const double *a, const double *b) {
    double acc = 0.0;
    int row = 3 * L;
    for (int x = 0; x < L; ++x) {
        int base_x = x * L * row;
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

/* Exact spectral occupancy along y: returns Nyquist and high-band (|m| >= L/4) energy fractions */
static void field_occ_y(int L, const double *arr, int comp, double shift,
                        double *nyq_out, double *hi_out) {
    int n_half = L / 2;
    double *cos_tbl = (double *)malloc((size_t)((n_half + 1) * L) * sizeof(double));
    double *sin_tbl = (double *)malloc((size_t)((n_half + 1) * L) * sizeof(double));
    for (int m = 0; m <= n_half; ++m) {
        double k = 2.0 * M_PI * (double)m / (double)L;
        for (int y = 0; y < L; ++y) {
            cos_tbl[m * L + y] = cos(k * (double)y);
            sin_tbl[m * L + y] = sin(k * (double)y);
        }
    }
    double tot = 0.0, nyq = 0.0, hi = 0.0;
    int m_hi = L / 4;
    for (int x = 0; x < L; ++x) {
        for (int z = 0; z < L; ++z) {
            for (int c = 0; c < comp; ++c) {
                for (int m = 0; m <= n_half; ++m) {
                    double re = 0.0, im = 0.0;
                    const double *ct = cos_tbl + m * L, *st = sin_tbl + m * L;
                    for (int y = 0; y < L; ++y) {
                        double v = arr[((x * L + y) * L + z) * comp + c] - shift;
                        re += v * ct[y];
                        im -= v * st[y];
                    }
                    double p2 = (re * re + im * im) * ((m == 0 || m == n_half) ? 1.0 : 2.0);
                    tot += p2;
                    if (m == n_half) nyq += p2;
                    if (m >= m_hi) hi += p2;
                }
            }
        }
    }
    *nyq_out = (tot > 1e-30) ? (nyq / tot) : 0.0;
    *hi_out = (tot > 1e-30) ? (hi / tot) : 0.0;
    free(cos_tbl); free(sin_tbl);
}

static void compute_U_clr_force_and_energy(
    int L, const double *K, double K_eq, double c_inf,
    double g_b, double g_s, double k_s,
    double *s_buf, double *lap_buf, double *fK_out, double *U_out, int eval_Uloc
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    for (int x = 0; x < L; ++x) {
        int xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                double sm = (K[3*s+0] - K_eq) + (K[3*((xm*L+y)*L+z)+0] - K_eq)
                          + (K[3*s+1] - K_eq) + (K[3*((x*L+ym)*L+z)+1] - K_eq)
                          + (K[3*s+2] - K_eq) + (K[3*((x*L+y)*L+zm)+2] - K_eq);
                s_buf[s] = sm * (1.0 / 6.0);
            }
        }
    }
    double U_grad = 0.0, U_s2 = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                double sc = s_buf[s];
                double sxp = s_buf[(xp*L+y)*L+z], sxm = s_buf[(xm*L+y)*L+z];
                double syp = s_buf[(x*L+yp)*L+z], sym = s_buf[(x*L+ym)*L+z];
                double szp = s_buf[(x*L+y)*L+zp], szm = s_buf[(x*L+y)*L+zm];
                lap_buf[s] = 6.0 * sc - (sxp + sxm + syp + sym + szp + szm);
                if (U_out) {
                    U_s2 += sc * sc;
                    double dx = sxp - sc, dy = syp - sc, dz = szp - sc;
                    U_grad += dx*dx + dy*dy + dz*dz;
                }
            }
        }
    }
    double U_loc_tot = 0.0, U_b2 = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int s = (x * L + y) * L + z;
                int nb[3] = {(xp*L+y)*L+z, (x*L+yp)*L+z, (x*L+y)*L+zp};
                double c_i = -0.5 * g_s * s_buf[s] + 0.5 * k_s * lap_buf[s];
                for (int a = 0; a < 3; ++a) {
                    int e = 3 * s + a;
                    double ke = K[e], dk = ke - K_eq;
                    int j = nb[a];
                    double c_j = -0.5 * g_s * s_buf[j] + 0.5 * k_s * lap_buf[j];
                    double dU = (bessel_F_U1(ke) - c_inf) - g_b * dk + c_i + c_j;
                    if (fK_out) fK_out[e] = -dU;
                    if (U_out) {
                        U_b2 += dk * dk;
                        if (eval_Uloc) U_loc_tot += bessel_U_loc(ke, K_eq, c_inf);
                    }
                }
            }
        }
    }
    if (U_out) *U_out = U_loc_tot - 0.5 * g_b * U_b2 - 1.5 * g_s * U_s2 + 1.5 * k_s * U_grad;
}

void eval_uclr_energy_and_grad(
    int L, const double *K, double K_eq, double c_inf,
    double g_b, double g_s, double k_s,
    double *U_out, double *grad_out
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *s_buf = (double *)malloc((size_t)Ns * sizeof(double));
    double *lap_buf = (double *)malloc((size_t)Ns * sizeof(double));
    compute_U_clr_force_and_energy(L, K, K_eq, c_inf, g_b, g_s, k_s, s_buf, lap_buf, grad_out, U_out, 1);
    for (int e = 0; e < Nb; ++e) grad_out[e] = -grad_out[e];
    free(s_buf); free(lap_buf);
}

void eval_spectral_Dy_test(int L, const double *a, const double *b, double *dot_out) {
    double *dk = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);
    *dot_out = dot_Dy_scalar(L, dk, a, b);
    free(dk);
}

/* Autonomous Closed 3-Flow Explicit Symplectic Strang-Yoshida-4 for Dual Hamiltonian:
   S2(h) = V(h/2) o TK(h/2) o Tm(h) o TK(h/2) o V(h/2)
   S4(h) = S2(w1*h) o S2(w0*h) o S2(w1*h)
   Tracks exact signed-stage R_total = R_V + R_B along y-axis and separate (q, p, dK, Pi) occupancies. */
void run_closed_dual_y4(
    int L, double K_eq, double c_inf, double g_b, double g_s, double k_s, double m_K,
    const double *qA0, const double *pA0, const double *mu2A,
    const double *qB0, const double *pB0, const double *mu2B,
    const double *K0, const double *Pi0,
    double dt, int n_steps, const int *meas_steps, int n_meas, int track_res,
    double *series_out, /* n_meas * 22 */
    double *qA_end_out, double *pA_end_out, double *qB_end_out, double *pB_end_out,
    double *K_end_out, double *Pi_end_out
) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double inv_Keq = 1.0 / K_eq, inv_mK = 1.0 / m_K;
    double *qA = (double *)malloc((size_t)Ns * sizeof(double));
    double *pA = (double *)malloc((size_t)Ns * sizeof(double));
    double *fA = (double *)malloc((size_t)Ns * sizeof(double));
    double *qB = (double *)malloc((size_t)Ns * sizeof(double));
    double *pB = (double *)malloc((size_t)Ns * sizeof(double));
    double *fB = (double *)malloc((size_t)Ns * sizeof(double));
    double *K = (double *)malloc((size_t)Nb * sizeof(double));
    double *Pi = (double *)malloc((size_t)Nb * sizeof(double));
    double *fK = (double *)malloc((size_t)Nb * sizeof(double));
    double *gT = (double *)malloc((size_t)Nb * sizeof(double));
    double *Ssite = (double *)malloc((size_t)Ns * sizeof(double));
    double *sp_buf = (double *)malloc((size_t)Ns * sizeof(double));
    double *s_buf = (double *)malloc((size_t)Ns * sizeof(double));
    double *lap_buf = (double *)malloc((size_t)Ns * sizeof(double));
    double *dk = (double *)malloc((size_t)L * sizeof(double));
    build_spectral_D_kernel(L, dk);

    memcpy(qA, qA0, (size_t)Ns * sizeof(double));
    memcpy(pA, pA0, (size_t)Ns * sizeof(double));
    memcpy(qB, qB0, (size_t)Ns * sizeof(double));
    memcpy(pB, pB0, (size_t)Ns * sizeof(double));
    memcpy(K, K0, (size_t)Nb * sizeof(double));
    memcpy(Pi, Pi0, (size_t)Nb * sizeof(double));

    double cbrt2 = cbrt(2.0);
    double w1 = 1.0 / (2.0 - cbrt2);
    double w0 = 1.0 - 2.0 * w1;
    double yw[3] = {w1, w0, w1};

    double R_V = 0.0, R_B = 0.0;
    double min_K_run = K_eq;
    for (int e = 0; e < Nb; ++e) if (K[e] < min_K_run) min_K_run = K[e];

    /* Helper: compute V-forces (fA, fB, fK) WITHOUT kinetic adjoint gT */
    #define COMPUTE_V_FORCES() do { \
        compute_U_clr_force_and_energy(L, K, K_eq, c_inf, g_b, g_s, k_s, s_buf, lap_buf, fK, NULL, 0); \
        for (int x_ = 0; x_ < L; ++x_) { \
            int xp_ = (x_+1==L)?0:x_+1, xm_ = (x_==0)?L-1:x_-1; \
            for (int y_ = 0; y_ < L; ++y_) { \
                int yp_ = (y_+1==L)?0:y_+1, ym_ = (y_==0)?L-1:y_-1; \
                for (int z_ = 0; z_ < L; ++z_) { \
                    int zp_ = (z_+1==L)?0:z_+1, zm_ = (z_==0)?L-1:z_-1; \
                    int s_ = (x_*L+y_)*L+z_; \
                    int sxp_=(xp_*L+y_)*L+z_, sxm_=(xm_*L+y_)*L+z_; \
                    int syp_=(x_*L+yp_)*L+z_, sym_=(x_*L+ym_)*L+z_; \
                    int szp_=(x_*L+y_)*L+zp_, szm_=(x_*L+y_)*L+zm_; \
                    double qa=qA[s_], qb=qB[s_]; \
                    double fa = K[3*s_+0]*sin(qA[sxp_]-qa) + K[3*sxm_+0]*sin(qA[sxm_]-qa) \
                              + K[3*s_+1]*sin(qA[syp_]-qa) + K[3*sym_+1]*sin(qA[sym_]-qa) \
                              + K[3*s_+2]*sin(qA[szp_]-qa) + K[3*szm_+2]*sin(qA[szm_]-qa); \
                    double fb = K[3*s_+0]*sin(qB[sxp_]-qb) + K[3*sxm_+0]*sin(qB[sxm_]-qb) \
                              + K[3*s_+1]*sin(qB[syp_]-qb) + K[3*sym_+1]*sin(qB[sym_]-qb) \
                              + K[3*s_+2]*sin(qB[szp_]-qb) + K[3*szm_+2]*sin(qB[szm_]-qb); \
                    fA[s_] = fa * inv_Keq - mu2A[s_] * sin(qa); \
                    fB[s_] = fb * inv_Keq - mu2B[s_] * sin(qb); \
                    fK[3*s_+0] -= (one_minus_cos(qA[sxp_]-qa) + one_minus_cos(qB[sxp_]-qb)) * inv_Keq; \
                    fK[3*s_+1] -= (one_minus_cos(qA[syp_]-qa) + one_minus_cos(qB[syp_]-qb)) * inv_Keq; \
                    fK[3*s_+2] -= (one_minus_cos(qA[szp_]-qa) + one_minus_cos(qB[szp_]-qb)) * inv_Keq; \
                } \
            } \
        } \
    } while(0)

    #define DO_FLOW_V(tau_) do { \
        COMPUTE_V_FORCES(); \
        if (track_res) { \
            double rv_ = dot_Dy_scalar(L, dk, fA, qA) + dot_Dy_scalar(L, dk, fB, qB) + dot_Dy_bonds(L, dk, fK, K); \
            R_V -= (tau_) * rv_; \
        } \
        for (int i_ = 0; i_ < Ns; ++i_) { pA[i_] += (tau_) * fA[i_]; pB[i_] += (tau_) * fB[i_]; } \
        for (int e_ = 0; e_ < Nb; ++e_) Pi[e_] += (tau_) * fK[e_]; \
    } while(0)

    #define DO_FLOW_TK(tau_) do { \
        double hk_ = (tau_) * inv_mK; \
        for (int e_ = 0; e_ < Nb; ++e_) { \
            double kn_ = K[e_] + hk_ * Pi[e_]; \
            K[e_] = kn_; \
            if (kn_ < min_K_run) min_K_run = kn_; \
        } \
    } while(0)

    #define DO_FLOW_TM(tau_) do { \
        matter_site_means(L, K, inv_Keq, Ssite); \
        for (int x_ = 0; x_ < L; ++x_) { \
            int xp_ = (x_+1==L)?0:x_+1; \
            for (int y_ = 0; y_ < L; ++y_) { \
                int yp_ = (y_+1==L)?0:y_+1; \
                for (int z_ = 0; z_ < L; ++z_) { \
                    int zp_ = (z_+1==L)?0:z_+1; \
                    int s_ = (x_*L+y_)*L+z_; \
                    int sx_=(xp_*L+y_)*L+z_, sy_=(x_*L+yp_)*L+z_, sz_=(x_*L+y_)*L+zp_; \
                    double p2s = pA[s_]*pA[s_] + pB[s_]*pB[s_]; \
                    gT[3*s_+0] = (p2s + pA[sx_]*pA[sx_] + pB[sx_]*pB[sx_]) * (inv_Keq / 12.0); \
                    gT[3*s_+1] = (p2s + pA[sy_]*pA[sy_] + pB[sy_]*pB[sy_]) * (inv_Keq / 12.0); \
                    gT[3*s_+2] = (p2s + pA[sz_]*pA[sz_] + pB[sz_]*pB[sz_]) * (inv_Keq / 12.0); \
                } \
            } \
        } \
        if (track_res) { \
            for (int i_ = 0; i_ < Ns; ++i_) sp_buf[i_] = Ssite[i_] * pA[i_]; \
            double rbA_ = -dot_Dy_scalar(L, dk, pA, sp_buf); \
            for (int i_ = 0; i_ < Ns; ++i_) sp_buf[i_] = Ssite[i_] * pB[i_]; \
            double rbB_ = -dot_Dy_scalar(L, dk, pB, sp_buf); \
            double rbK_ = dot_Dy_bonds(L, dk, gT, K); \
            R_B += (tau_) * (rbA_ + rbB_ + rbK_); \
        } \
        for (int i_ = 0; i_ < Ns; ++i_) { \
            qA[i_] += (tau_) * Ssite[i_] * pA[i_]; \
            qB[i_] += (tau_) * Ssite[i_] * pB[i_]; \
        } \
        for (int e_ = 0; e_ < Nb; ++e_) Pi[e_] -= (tau_) * gT[e_]; \
    } while(0)

    /* Measurement recorder: 21 columns per sample */
    #define RECORD_MEAS(idx_m_, step_num_) do { \
        matter_site_means(L, K, inv_Keq, Ssite); \
        double HA_ = 0.0, HB_ = 0.0, UK_ = 0.0, TK_ = 0.0; \
        double sA_c = 0.0, sA_s = 0.0, sB_c = 0.0, sB_s = 0.0; \
        compute_U_clr_force_and_energy(L, K, K_eq, c_inf, g_b, g_s, k_s, s_buf, lap_buf, NULL, &UK_, 1); \
        for (int e_ = 0; e_ < Nb; ++e_) TK_ += 0.5 * inv_mK * Pi[e_] * Pi[e_]; \
        double HK_ = UK_ + TK_; \
        for (int x_ = 0; x_ < L; ++x_) { \
            int xp_ = (x_+1==L)?0:x_+1, xm_ = (x_==0)?L-1:x_-1; \
            for (int y_ = 0; y_ < L; ++y_) { \
                int yp_ = (y_+1==L)?0:y_+1, ym_ = (y_==0)?L-1:y_-1; \
                double ang_ = 2.0 * M_PI * (double)y_ / (double)L; \
                double ca_ = cos(ang_), sa_ = sin(ang_); \
                for (int z_ = 0; z_ < L; ++z_) { \
                    int zp_ = (z_+1==L)?0:z_+1, zm_ = (z_==0)?L-1:z_-1; \
                    int s_ = (x_*L+y_)*L+z_; \
                    int sxp_=(xp_*L+y_)*L+z_, sxm_=(xm_*L+y_)*L+z_; \
                    int syp_=(x_*L+yp_)*L+z_, sym_=(x_*L+ym_)*L+z_; \
                    int szp_=(x_*L+y_)*L+zp_, szm_=(x_*L+y_)*L+zm_; \
                    double si_ = Ssite[s_]; \
                    double eA = 0.5*si_*pA[s_]*pA[s_] + mu2A[s_]*one_minus_cos(qA[s_]) \
                              + 0.5 * (K[3*s_+0]*one_minus_cos(qA[sxp_]-qA[s_]) + K[3*sxm_+0]*one_minus_cos(qA[s_]-qA[sxm_]) \
                                     + K[3*s_+1]*one_minus_cos(qA[syp_]-qA[s_]) + K[3*sym_+1]*one_minus_cos(qA[s_]-qA[sym_]) \
                                     + K[3*s_+2]*one_minus_cos(qA[szp_]-qA[s_]) + K[3*szm_+2]*one_minus_cos(qA[s_]-qA[szm_])) * inv_Keq; \
                    double eB = 0.5*si_*pB[s_]*pB[s_] + mu2B[s_]*one_minus_cos(qB[s_]) \
                              + 0.5 * (K[3*s_+0]*one_minus_cos(qB[sxp_]-qB[s_]) + K[3*sxm_+0]*one_minus_cos(qB[s_]-qB[sxm_]) \
                                     + K[3*s_+1]*one_minus_cos(qB[syp_]-qB[s_]) + K[3*sym_+1]*one_minus_cos(qB[s_]-qB[sym_]) \
                                     + K[3*s_+2]*one_minus_cos(qB[szp_]-qB[s_]) + K[3*szm_+2]*one_minus_cos(qB[s_]-qB[szm_])) * inv_Keq; \
                    double wA = 0.5*pA[s_]*pA[s_] + mu2A[s_]*one_minus_cos(qA[s_]) \
                              + 0.5 * (one_minus_cos(qA[sxp_]-qA[s_]) + one_minus_cos(qA[s_]-qA[sxm_]) \
                                     + one_minus_cos(qA[syp_]-qA[s_]) + one_minus_cos(qA[s_]-qA[sym_]) \
                                     + one_minus_cos(qA[szp_]-qA[s_]) + one_minus_cos(qA[s_]-qA[szm_])); \
                    double wB = 0.5*pB[s_]*pB[s_] + mu2B[s_]*one_minus_cos(qB[s_]) \
                              + 0.5 * (one_minus_cos(qB[sxp_]-qB[s_]) + one_minus_cos(qB[s_]-qB[sxm_]) \
                                     + one_minus_cos(qB[syp_]-qB[s_]) + one_minus_cos(qB[s_]-qB[sym_]) \
                                     + one_minus_cos(qB[szp_]-qB[s_]) + one_minus_cos(qB[s_]-qB[szm_])); \
                    HA_ += eA; HB_ += eB; \
                    sA_c += wA * ca_; sA_s += wA * sa_; \
                    sB_c += wB * ca_; sB_s += wB * sa_; \
                } \
            } \
        } \
        double yA_ = atan2(sA_s, sA_c) * ((double)L / (2.0 * M_PI)); \
        if (yA_ < 0.0) yA_ += (double)L; \
        double yB_ = atan2(sB_s, sB_c) * ((double)L / (2.0 * M_PI)); \
        if (yB_ < 0.0) yB_ += (double)L; \
        double PA_ = -dot_Dy_scalar(L, dk, pA, qA); \
        double PB_ = -dot_Dy_scalar(L, dk, pB, qB); \
        double PK_ = -dot_Dy_bonds(L, dk, Pi, K); \
        double max_dk_ = 0.0; \
        for (int e_ = 0; e_ < Nb; ++e_) { double d_ = fabs(K[e_] - K_eq); if (d_ > max_dk_) max_dk_ = d_; } \
        double qn_=0, qh_=0, pn_=0, ph_=0, kn_=0, kh_=0, pin_=0, pih_=0; \
        { \
            double n1, h1, n2, h2; \
            field_occ_y(L, qA, 1, 0.0, &n1, &h1); field_occ_y(L, qB, 1, 0.0, &n2, &h2); \
            qn_ = fmax(n1, n2); qh_ = fmax(h1, h2); \
            field_occ_y(L, pA, 1, 0.0, &n1, &h1); field_occ_y(L, pB, 1, 0.0, &n2, &h2); \
            pn_ = fmax(n1, n2); ph_ = fmax(h1, h2); \
            field_occ_y(L, K, 3, K_eq, &kn_, &kh_); \
            field_occ_y(L, Pi, 3, 0.0, &pin_, &pih_); \
        } \
        double *row = series_out + (size_t)(idx_m_) * 22; \
        row[0] = (double)(step_num_) * dt; \
        row[1] = HA_ + HB_ + HK_; \
        row[2] = HA_; row[3] = HB_; row[4] = HK_; \
        row[5] = yA_; row[6] = yB_; \
        row[7] = PA_; row[8] = PB_; row[9] = PK_; \
        row[10] = R_V; row[11] = R_B; \
        row[12] = max_dk_; row[13] = min_K_run; \
        row[14] = qn_; row[15] = qh_; row[16] = pn_; row[17] = ph_; \
        row[18] = kn_; row[19] = kh_; row[20] = pin_; row[21] = pih_; \
    } while(0)

    int m_ptr = 0;
    if (m_ptr < n_meas && meas_steps[m_ptr] == 0) {
        RECORD_MEAS(m_ptr, 0);
        m_ptr++;
    }
    for (int st = 1; st <= n_steps; ++st) {
        for (int ys = 0; ys < 3; ++ys) {
            double h = yw[ys] * dt;
            DO_FLOW_V(0.5 * h);
            DO_FLOW_TK(0.5 * h);
            DO_FLOW_TM(h);
            DO_FLOW_TK(0.5 * h);
            DO_FLOW_V(0.5 * h);
        }
        if (m_ptr < n_meas && meas_steps[m_ptr] == st) {
            RECORD_MEAS(m_ptr, st);
            m_ptr++;
        }
    }
    #undef COMPUTE_V_FORCES
    #undef DO_FLOW_V
    #undef DO_FLOW_TK
    #undef DO_FLOW_TM
    #undef RECORD_MEAS

    if (qA_end_out) memcpy(qA_end_out, qA, (size_t)Ns * sizeof(double));
    if (pA_end_out) memcpy(pA_end_out, pA, (size_t)Ns * sizeof(double));
    if (qB_end_out) memcpy(qB_end_out, qB, (size_t)Ns * sizeof(double));
    if (pB_end_out) memcpy(pB_end_out, pB, (size_t)Ns * sizeof(double));
    if (K_end_out) memcpy(K_end_out, K, (size_t)Nb * sizeof(double));
    if (Pi_end_out) memcpy(Pi_end_out, Pi, (size_t)Nb * sizeof(double));

    free(qA); free(pA); free(fA); free(qB); free(pB); free(fB);
    free(K); free(Pi); free(fK); free(gT); free(Ssite); free(sp_buf);
    free(s_buf); free(lap_buf); free(dk);
}
"""

C99_SHA256 = sha256(C99_SRC.encode("utf-8")).hexdigest()


def make_philox_key(stage_id: int, job_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Disjoint deterministic Philox-4x32-10 key under namespace 0xCB06."""
    assert 0 <= stage_id <= 0xFF and 0 <= sub_id <= 0xFF
    k0 = (PHILOX_NAMESPACE << 16) | (stage_id << 8) | sub_id
    k1 = int(job_id) & 0xFFFFFFFF
    return k0, k1


def compile_engine(build_dir: str | Path) -> ctypes.CDLL:
    """Compile C99_SRC with strict IEEE-754 -O3 (never -ffast-math) and configure ctypes signatures."""
    bd = Path(build_dir)
    c_path = bd / "cb006_engine.c"
    so_path = bd / "cb006_engine.so"
    c_path.write_text(C99_SRC, encoding="utf-8")
    subprocess.run(
        ["cc", "-O3", "-std=c99", "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)],
        check=True,
    )
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    c_i, c_d, c_u = ctypes.c_int, ctypes.c_double, ctypes.c_uint32

    lib.bessel_R_U1.argtypes = [c_d]
    lib.bessel_R_U1.restype = c_d
    lib.bessel_F_U1.argtypes = [c_d]
    lib.bessel_F_U1.restype = c_d
    lib.bessel_U_loc.argtypes = [c_d, c_d, c_d]
    lib.bessel_U_loc.restype = c_d
    lib.slice_detailed_balance_test.argtypes = [c_d, c_i, c_u, c_u, dp, dp]
    lib.sample_xy_calib_and_helicity.argtypes = [
        c_i, c_d, c_i, c_i, c_i, c_i, c_u, c_u, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_living_3d_sim.argtypes = [
        c_i, c_d, c_d, c_d, dp, c_i, c_i, c_i, c_i, c_i, c_d, c_u, c_u,
        dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.project_oh_3d.argtypes = [c_i, dp, dp]
    lib.apply_B_delta.argtypes = [c_i, c_i, c_i, c_i, c_d, c_d, dp, dp, dp, dp]
    lib.apply_BT_delta.argtypes = [c_i, c_i, c_i, c_i, c_d, c_d, dp, dp, dp, dp]
    lib.run_probe_unified.argtypes = [
        c_i, c_i, c_i, dp, dp, dp, dp, dp, dp, dp,
        c_i, c_i, c_i, c_d, c_d, c_i, ip, c_i,
        dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_tangent_unified.argtypes = [
        c_i, c_i, c_i, dp, dp, dp, dp, dp, dp,
        c_d, c_d, c_d, c_d, c_d, c_d, c_i, ip, c_i,
        dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_live_passage_unified.argtypes = [
        c_i, c_i, c_i, c_i, dp, c_d, c_d, c_d, dp, c_d,
        dp, dp, c_d, c_i, c_i, c_d, c_d, c_i,
        c_i, c_i, c_i, c_i, c_d, c_u, c_u, ip, c_i,
        dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.solve_yukawa_3d_cg.argtypes = [c_i, dp, dp, dp, dp, c_d, dp, c_i, c_d, dp, dp, ip]
    lib.run_active_source_living.argtypes = [
        c_i, c_d, c_d, c_d, dp, dp, dp, c_i, c_i,
        c_i, c_i, c_i, c_i, c_d, c_i, c_i, c_d, c_u, c_u,
        dp, dp, dp, dp, dp, dp,
    ]
    lib.eval_uclr_energy_and_grad.argtypes = [c_i, dp, c_d, c_d, c_d, c_d, c_d, dp, dp]
    lib.eval_spectral_Dy_test.argtypes = [c_i, dp, dp, dp]
    lib.run_closed_dual_y4.argtypes = [
        c_i, c_d, c_d, c_d, c_d, c_d, c_d,
        dp, dp, dp, dp, dp, dp, dp, dp,
        c_d, c_i, ip, c_i, c_i,
        dp, dp, dp, dp, dp, dp, dp,
    ]
    return lib


def site_mean_3d(K_L: np.ndarray) -> np.ndarray:
    """Exact 6-incident-bond site mean s_x = (1/6) sum_{e ni x} K_e on periodic L^3."""
    return (
        K_L[..., 0] + np.roll(K_L[..., 0], 1, axis=0)
        + K_L[..., 1] + np.roll(K_L[..., 1], 1, axis=1)
        + K_L[..., 2] + np.roll(K_L[..., 2], 1, axis=2)
    ) / 6.0


def project_scalar_canonical(K_L: np.ndarray) -> np.ndarray:
    """Exact minimum-norm site-mean-preserving scalar bond projection A^T (A A^T)^+ A K."""
    L = K_L.shape[0]
    s = site_mean_3d(K_L)
    sh = np.fft.fftn(s)
    q = 2.0 * math.pi * np.fft.fftfreq(L)
    qx, qy, qz = np.meshgrid(q, q, q, indexing="ij")
    denom = (np.cos(0.5 * qx) ** 2 + np.cos(0.5 * qy) ** 2 + np.cos(0.5 * qz) ** 2) / 3.0
    ph = np.zeros_like(sh)
    mask = denom > 1e-14
    ph[mask] = sh[mask] / denom[mask]
    phi = np.real(np.fft.ifftn(ph))
    out = np.empty_like(K_L)
    out[..., 0] = 0.5 * (phi + np.roll(phi, -1, axis=0))
    out[..., 1] = 0.5 * (phi + np.roll(phi, -1, axis=1))
    out[..., 2] = 0.5 * (phi + np.roll(phi, -1, axis=2))
    return out


def embed_bowl(lib: ctypes.CDLL, K_L: np.ndarray, K_inf: float,
               Nx: int, Ny: int, Nz: int, R_cut: float = 11.5) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Embed physical L^3 stiffness field K_L into (Nx, Ny, Nz) via exact linear operator B."""
    L = K_L.shape[0]
    dK = np.ascontiguousarray((K_L - K_inf).reshape(-1), dtype=np.float64)
    dKx = np.zeros((Nx, Ny, Nz), dtype=np.float64)
    dKy = np.zeros((Nx, Ny, Nz), dtype=np.float64)
    dKz = np.zeros((Nx, Ny, Nz), dtype=np.float64)
    dp = ctypes.POINTER(ctypes.c_double)
    lib.apply_B_delta(L, Nx, Ny, Nz, K_inf, R_cut, dK.ctypes.data_as(dp),
                      dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp))
    Kx, Ky, Kz = 1.0 + dKx, 1.0 + dKy, 1.0 + dKz
    Ssite = (
        Kx + np.roll(Kx, 1, axis=0)
        + Ky + np.roll(Ky, 1, axis=1)
        + Kz + np.roll(Kz, 1, axis=2)
    ) / 6.0
    return Kx, Ky, Kz, Ssite


def check_engine_primitives(lib: ctypes.CDLL) -> dict[str, float]:
    """G1 deterministic engine primitive verification: Bessel, U_loc, slice detailed balance,
    embedding adjoint, U_CLR gradient, dual kinetic+bond adjoint gradient, spectral D FFT parity,
    and exact discrete dual & lapse tangent vs centered finite differences."""
    import mpmath as mp

    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)

    # 1. Bessel R_U1 and U_loc vs 55-digit mpmath
    max_bessel_err = 0.0
    max_uloc_err = 0.0
    with mp.workdps(55):
        for x in [0.01, 0.5, 1.4178, 3.0, 12.0, 20.0]:
            r_ref = float(mp.besseli(1, x) / mp.besseli(0, x))
            max_bessel_err = max(max_bessel_err, abs(lib.bessel_R_U1(x) - r_ref))
        K_eq, c_inf = 1.4178, 0.8217
        for K in [1.15, 1.35, 1.48, 1.65]:
            def _f(s):
                return s / (3 * (mp.besseli(1, s) / mp.besseli(0, s))) - c_inf
            u_ref = float(mp.quad(_f, [K_eq, K]))
            max_uloc_err = max(max_uloc_err, abs(lib.bessel_U_loc(K, K_eq, c_inf) - u_ref))

    # 2. Single-spin slice detailed balance
    k0, k1 = make_philox_key(0, 1)
    mc_out, ex_out = ctypes.c_double(), ctypes.c_double()
    lib.slice_detailed_balance_test(2.2, 400000, k0, k1, ctypes.byref(mc_out), ctypes.byref(ex_out))
    slice_err = abs(mc_out.value - ex_out.value)

    # 3. Exact embedding adjoint <B u, v> = <u, B^T v>
    rng = np.random.default_rng(20260601)
    L_t, Nx, Ny, Nz = 12, 24, 24, 24
    u = np.ascontiguousarray(rng.standard_normal(3 * L_t ** 3), dtype=np.float64)
    vx = np.ascontiguousarray(rng.standard_normal((Nx, Ny, Nz)), dtype=np.float64)
    vy = np.ascontiguousarray(rng.standard_normal((Nx, Ny, Nz)), dtype=np.float64)
    vz = np.ascontiguousarray(rng.standard_normal((Nx, Ny, Nz)), dtype=np.float64)
    Bx, By, Bz = np.zeros_like(vx), np.zeros_like(vy), np.zeros_like(vz)
    BTv = np.zeros_like(u)
    lib.apply_B_delta(L_t, Nx, Ny, Nz, 1.4178, 5.5, u.ctypes.data_as(dp),
                      Bx.ctypes.data_as(dp), By.ctypes.data_as(dp), Bz.ctypes.data_as(dp))
    lib.apply_BT_delta(L_t, Nx, Ny, Nz, 1.4178, 5.5,
                       vx.ctypes.data_as(dp), vy.ctypes.data_as(dp), vz.ctypes.data_as(dp),
                       BTv.ctypes.data_as(dp))
    lhs = float(np.sum(Bx * vx + By * vy + Bz * vz))
    rhs = float(np.sum(u * BTv))
    adj_err = abs(lhs - rhs) / max(abs(lhs), 1e-30)

    # 4. U_CLR gradient finite-difference check
    L_g = 8
    K_g = np.ascontiguousarray(1.42 + 0.04 * rng.standard_normal((L_g, L_g, L_g, 3)), dtype=np.float64)
    U0 = ctypes.c_double()
    grad = np.zeros_like(K_g)
    lib.eval_uclr_energy_and_grad(L_g, K_g.ctypes.data_as(dp), 1.42, 0.822, 0.12, 0.35, 0.25,
                                  ctypes.byref(U0), grad.ctypes.data_as(dp))
    eps = 1e-4
    max_gerr = 0.0
    def _eval_U(Kv):
        Uo = ctypes.c_double()
        tmp = np.zeros_like(Kv)
        lib.eval_uclr_energy_and_grad(L_g, Kv.ctypes.data_as(dp), 1.42, 0.822, 0.12, 0.35, 0.25, ctypes.byref(Uo), tmp.ctypes.data_as(dp))
        return Uo.value
    for idx in [(0, 1, 2, 0), (3, 4, 5, 1), (7, 0, 3, 2)]:
        vals = []
        for sgn in (+1, -1, +2, -2):
            Kt = K_g.copy(); Kt[idx] += sgn * eps
            vals.append(_eval_U(Kt))
        fd = (8.0 * (vals[0] - vals[1]) - (vals[2] - vals[3])) / (12.0 * eps)
        max_gerr = max(max_gerr, abs(grad[idx] - fd) / max(abs(fd), 1e-12))

    # 5. Spectral D_y FFT parity check
    a_t = np.ascontiguousarray(rng.standard_normal((L_g, L_g, L_g)), dtype=np.float64)
    b_t = np.ascontiguousarray(rng.standard_normal((L_g, L_g, L_g)), dtype=np.float64)
    dot_c = ctypes.c_double()
    lib.eval_spectral_Dy_test(L_g, a_t.ctypes.data_as(dp), b_t.ctypes.data_as(dp), ctypes.byref(dot_c))
    ky = 2.0 * math.pi * np.fft.fftfreq(L_g)
    ky[L_g // 2] = 0.0
    Db_fft = np.real(np.fft.ifft(1j * ky[None, :, None] * np.fft.fft(b_t, axis=1), axis=1))
    dot_ref = float(np.sum(a_t * Db_fft))
    spec_err = abs(dot_c.value - dot_ref) / max(abs(dot_ref), 1e-30)

    # 6. Dual kinetic+bond adjoint finite-difference check on L=8
    q_d = 0.05 * rng.standard_normal((L_g, L_g, L_g))
    p_d = 0.05 * rng.standard_normal((L_g, L_g, L_g))
    def _H_dual(Kv):
        s = site_mean_3d(Kv) / 1.42
        T = 0.5 * np.sum(s * p_d * p_d)
        dx = np.roll(q_d, -1, 0) - q_d
        dy = np.roll(q_d, -1, 1) - q_d
        dz = np.roll(q_d, -1, 2) - q_d
        Vb = np.sum((Kv[...,0]*(1-np.cos(dx)) + Kv[...,1]*(1-np.cos(dy)) + Kv[...,2]*(1-np.cos(dz))) / 1.42)
        return float(T + Vb)
    p2 = p_d * p_d
    dx = np.roll(q_d, -1, 0) - q_d
    g_an_x = ((1 - np.cos(dx)) + (p2 + np.roll(p2, -1, 0)) / 12.0) / 1.42
    vals_k = []
    for sgn in (+1, -1, +2, -2):
        Kt = K_g.copy(); Kt[2, 3, 4, 0] += sgn * eps
        vals_k.append(_H_dual(Kt))
    fd_kin = (8.0 * (vals_k[0] - vals_k[1]) - (vals_k[2] - vals_k[3])) / (12.0 * eps)
    kin_grad_err = abs(g_an_x[2, 3, 4] - fd_kin) / max(abs(fd_kin), 1e-12)

    # 7. Exact discrete dual & lapse tangent vs centered FD of run_probe_unified (BOTH linear_mode=1 and nonlinear linear_mode=0)
    M = 12
    q0 = np.ascontiguousarray(1e-4 * rng.standard_normal((M, M, M)), dtype=np.float64)
    p0 = np.ascontiguousarray(1e-4 * rng.standard_normal((M, M, M)), dtype=np.float64)
    dKx = np.ascontiguousarray(0.05 * rng.standard_normal((M, M, M)), dtype=np.float64)
    dKy = np.ascontiguousarray(0.05 * rng.standard_normal((M, M, M)), dtype=np.float64)
    dKz = np.ascontiguousarray(0.05 * rng.standard_normal((M, M, M)), dtype=np.float64)
    dS = (dKx + np.roll(dKx, 1, 0) + dKy + np.roll(dKy, 1, 1) + dKz + np.roll(dKz, 1, 2)) / 6.0
    pl = (ctypes.c_int * 3)(2, 6, 9)
    tan_errs_lin, tan_errs_nl = {}, {}
    for name, is_dual, ks, bs, rs in [("dual", 1, 1.0, 1.0, 0.0), ("lapse", 0, 0.0, 1.0, 1.0)]:
        mu = 1.4
        S0, ST0, SY0, dSo, dSTo, dSYo = [(ctypes.c_double * 3)() for _ in range(6)]
        Px0, dPy_t = ctypes.c_double(), ctypes.c_double()
        lib.run_tangent_unified(
            M, M, M, q0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
            dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp), dS.ctypes.data_as(dp),
            mu * mu, ks, bs, rs, 0.0, 0.05, 40, pl, M // 2,
            S0, ST0, SY0, dSo, dSTo, dSYo, ctypes.byref(Px0), ctypes.byref(dPy_t),
        )
        ep_t = 1e-4
        for lmode, bucket in [(1, tan_errs_lin), (0, tan_errs_nl)]:
            vals_pm = []
            for sgn in (+1.0, -1.0):
                Kxp = np.ascontiguousarray(1.0 + sgn * ep_t * dKx)
                Kyp = np.ascontiguousarray(1.0 + sgn * ep_t * dKy)
                Kzp = np.ascontiguousarray(1.0 + sgn * ep_t * dKz)
                Sp = np.ascontiguousarray(1.0 + sgn * ep_t * dS)
                Rsp = np.ascontiguousarray((mu * mu) * (np.ones_like(Sp) if is_dual else Sp))
                So, STo, SYo = [(ctypes.c_double * 3)() for _ in range(3)]
                H0, He, dr, drm, Px_p, dPy_p = [ctypes.c_double() for _ in range(6)]
                lib.run_probe_unified(
                    M, M, M, q0.ctypes.data_as(dp), p0.ctypes.data_as(dp),
                    Kxp.ctypes.data_as(dp), Kyp.ctypes.data_as(dp), Kzp.ctypes.data_as(dp),
                    Sp.ctypes.data_as(dp), Rsp.ctypes.data_as(dp),
                    is_dual, 1, lmode, 0.0, 0.05, 40, pl, M // 2,
                    So, STo, SYo, ctypes.byref(H0), ctypes.byref(He), ctypes.byref(dr), ctypes.byref(drm),
                    ctypes.byref(Px_p), ctypes.byref(dPy_p), None, None, None, None,
                )
                vals_pm.append((dPy_p.value, So[2], STo[2]))
            fd_dPy = (vals_pm[0][0] - vals_pm[1][0]) / (2.0 * ep_t)
            fd_dS2 = (vals_pm[0][1] - vals_pm[1][1]) / (2.0 * ep_t)
            fd_dST2 = (vals_pm[0][2] - vals_pm[1][2]) / (2.0 * ep_t)
            bucket[name] = max(
                abs(dPy_t.value - fd_dPy) / max(abs(fd_dPy), 1e-30),
                abs(dSo[2] - fd_dS2) / max(abs(fd_dS2), 1e-30),
                abs(dSTo[2] - fd_dST2) / max(abs(fd_dST2), 1e-30),
            )

    # 8. Nonlinear discrete dual Poynting energy-continuity check: de_i/dt + div(J_i) == 0 on arbitrary 3D state
    q_p = 0.25 * rng.standard_normal((L_g, L_g, L_g))
    p_p = 0.25 * rng.standard_normal((L_g, L_g, L_g))
    Kn_p = K_g / 1.42
    Sn_p = site_mean_3d(Kn_p)
    mu2_p = 1.75
    v_p = Sn_p * p_p
    # Exact nonlinear site force dp_i/dt
    sx_p, sy_p, sz_p = Kn_p[..., 0], Kn_p[..., 1], Kn_p[..., 2]
    dx_p = np.roll(q_p, -1, 0) - q_p
    dy_p = np.roll(q_p, -1, 1) - q_p
    dz_p = np.roll(q_p, -1, 2) - q_p
    fx_p, fy_p, fz_p = sx_p * np.sin(dx_p), sy_p * np.sin(dy_p), sz_p * np.sin(dz_p)
    pdot_p = (fx_p - np.roll(fx_p, 1, 0)) + (fy_p - np.roll(fy_p, 1, 1)) + (fz_p - np.roll(fz_p, 1, 2)) - mu2_p * np.sin(q_p)
    # Exact de_i/dt for symmetric site energy e_i = 0.5*s_i*p_i^2 + mu2*(1-cos q_i) + 0.5*sum_{j~i} s_{ij}*(1-cos(q_j-q_i))
    dvx_p = np.roll(v_p, -1, 0) - v_p
    dvy_p = np.roll(v_p, -1, 1) - v_p
    dvz_p = np.roll(v_p, -1, 2) - v_p
    edot_p = v_p * pdot_p + mu2_p * np.sin(q_p) * v_p + 0.5 * (
        fx_p * dvx_p + np.roll(fx_p * dvx_p, 1, 0)
        + fy_p * dvy_p + np.roll(fy_p * dvy_p, 1, 1)
        + fz_p * dvz_p + np.roll(fz_p * dvz_p, 1, 2)
    )
    # Exact discrete Poynting flux J_{i -> i+a} = -0.5 * s_{i,i+a} * sin(q_{i+a}-q_i) * (v_i + v_{i+a})
    Jx_p = -0.5 * fx_p * (v_p + np.roll(v_p, -1, 0))
    Jy_p = -0.5 * fy_p * (v_p + np.roll(v_p, -1, 1))
    Jz_p = -0.5 * fz_p * (v_p + np.roll(v_p, -1, 2))
    divJ_p = (Jx_p - np.roll(Jx_p, 1, 0)) + (Jy_p - np.roll(Jy_p, 1, 1)) + (Jz_p - np.roll(Jz_p, 1, 2))
    poynting_err = float(np.max(np.abs(edot_p + divJ_p)) / max(float(np.max(np.abs(edot_p))), 1e-30))

    return {
        "max_bessel_err": float(max_bessel_err),
        "max_uloc_err": float(max_uloc_err),
        "slice_detailed_balance_err": float(slice_err),
        "embedding_adjoint_rel_err": float(adj_err),
        "uclr_grad_rel_err": float(max_gerr),
        "spectral_D_fft_parity_err": float(spec_err),
        "dual_kinetic_grad_rel_err": float(kin_grad_err),
        "tangent_dual_lin_fd_rel_err": float(tan_errs_lin["dual"]),
        "tangent_lapse_lin_fd_rel_err": float(tan_errs_lin["lapse"]),
        "tangent_dual_nl_fd_rel_err": float(tan_errs_nl["dual"]),
        "tangent_lapse_nl_fd_rel_err": float(tan_errs_nl["lapse"]),
        "dual_poynting_continuity_rel_err": poynting_err,
    }


if __name__ == "__main__":
    with TemporaryDirectory() as td:
        lib = compile_engine(td)
        res = check_engine_primitives(lib)
        for k, v in res.items():
            print(f"  {k:30s}: {v:.3e}")
