"""CB-008 C99 Engine: Unified 3D SU(2) ≅ S³ Thermal Living Substrate, Gravitating 3D
Topological Skyrmion, Matched 3-Arm Live Continuing-CLR Passage, and Conservative
Spin(3) + SU(2) Living-Bond Rodrigues-Yoshida-4 Momentum Closure.

Strict IEEE-754 C99 compilation: `-O3 -std=c99 -Wall -Wextra -Werror` (NO `-ffast-math`).
Disjoint Philox-4x32-10 namespace: `0xCB08`.
"""
from __future__ import annotations

import ctypes
from hashlib import sha256
from pathlib import Path
import subprocess
from typing import Any

import numpy as np

PHILOX_NAMESPACE = 0xCB08
R_COORD = 6.0

C99_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

/* ============================================================================
 * 1. Exact Philox-4x32-10 & SU(2) Bessel R_SU2(K) = I2(2K)/I1(2K), U_loc_SU2
 * ============================================================================ */
typedef struct { uint32_t v[4]; } u4_t;

static inline u4_t philox4x32_10(uint32_t c0, uint32_t c1, uint32_t c2, uint32_t c3,
                                 uint32_t k0, uint32_t k1) {
    uint32_t x0 = c0, x1 = c1, x2 = c2, x3 = c3;
    uint32_t kk0 = k0, kk1 = k1;
    const uint32_t M0 = 0xD2511F53u, M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; ++r) {
        uint64_t p0 = (uint64_t)M0 * (uint64_t)x0;
        uint64_t p1 = (uint64_t)M1 * (uint64_t)x2;
        uint32_t lo0 = (uint32_t)p0, hi0 = (uint32_t)(p0 >> 32);
        uint32_t lo1 = (uint32_t)p1, hi1 = (uint32_t)(p1 >> 32);
        x0 = hi1 ^ x1 ^ kk0;
        x1 = lo1;
        x2 = hi0 ^ x3 ^ kk1;
        x3 = lo0;
        kk0 += W0;
        kk1 += W1;
    }
    u4_t o = {{x0, x1, x2, x3}};
    return o;
}

static inline double u01(uint32_t x) {
    return ((double)x + 0.5) * (1.0 / 4294967296.0);
}

static inline int idx3(int x, int y, int z, int Ny, int Nz) {
    return (x * Ny + y) * Nz + z;
}

/* Exact I2(x) / I1(x) for x >= 0 via convergent power series (x < 18) and Lentz CF (x >= 18) */
static double bessel_I2_over_I1(double x) {
    if (x <= 0.0) return 0.0;
    if (x < 1e-7) {
        double x2 = x * x;
        return 0.25 * x * (1.0 - x2 / 24.0 + (x2 * x2) / 384.0);
    }
    if (x < 18.0) {
        double hx = 0.5 * x, hx2 = hx * hx;
        double t1 = hx, s1 = t1;
        double t2 = 0.5 * hx * hx, s2 = t2;
        for (int k = 1; k < 70; ++k) {
            t1 *= hx2 / ((double)k * (double)(k + 1));
            s1 += t1;
            t2 *= hx2 / ((double)k * (double)(k + 2));
            s2 += t2;
            if (t1 <= 1e-16 * s1 && t2 <= 1e-16 * s2) break;
        }
        return s2 / s1;
    }
    /* Modified Lentz continued fraction for I1(x)/I2(x) = 4/x + 1/(6/x + 1/(8/x + ...)) */
    double f = 4.0 / x, C = f, D = 0.0;
    for (int k = 3; k < 90; ++k) {
        double b = 2.0 * (double)k / x;
        D = b + D; if (fabs(D) < 1e-30) D = 1e-30;
        C = b + 1.0 / C; if (fabs(C) < 1e-30) C = 1e-30;
        D = 1.0 / D;
        double del = C * D;
        f *= del;
        if (fabs(del - 1.0) < 1e-15) break;
    }
    return 1.0 / f;
}

static inline double bessel_R_su2(double K) {
    return bessel_I2_over_I1(2.0 * K);
}

static inline double bessel_F_su2(double K) {
    if (K < 1e-7) {
        double K2 = K * K;
        return (2.0 / 3.0) * (1.0 + K2 / 6.0);
    }
    return K / (3.0 * bessel_R_su2(K));
}

/* 16-point Gauss-Legendre integral of (F_SU2(k) - c_inf) from K_eq to K */
static double bessel_U_loc_su2(double K, double K_eq, double c_inf) {
    static const double xg[8] = {
        0.095012509837637440185, 0.281603550779258913230,
        0.458016777657227386342, 0.617876244402643748447,
        0.755404408355003033895, 0.865631202387831743880,
        0.944575023073232576078, 0.989400934991649932596
    };
    static const double wg[8] = {
        0.189450610455068496285, 0.182603415044923588867,
        0.169156519395002538189, 0.149595988816576732081,
        0.124628971255533872052, 0.095158511682492784810,
        0.062253523938647892863, 0.027152459411754094852
    };
    double mid = 0.5 * (K_eq + K);
    double half = 0.5 * (K - K_eq);
    double acc = 0.0;
    for (int i = 0; i < 8; ++i) {
        double k1 = mid + half * xg[i];
        double k2 = mid - half * xg[i];
        acc += wg[i] * ((bessel_F_su2(k1) - c_inf) + (bessel_F_su2(k2) - c_inf));
    }
    return half * acc;
}

void eval_su2_bessel_table(int n, const double *K_in, double *R_out, double *F_out) {
    for (int i = 0; i < n; ++i) {
        R_out[i] = bessel_R_su2(K_in[i]);
        F_out[i] = bessel_F_su2(K_in[i]);
    }
}

/* ============================================================================
 * 2. Exact Smooth-CRN S^3 Conditional Slice Sampler (Astra P0 #1 Hardened)
 *    p(w) \propto exp(a w) sqrt(1 - w^2), f(w) = a w + 0.5*(log1p(-w)+log1p(w))
 *    Mode w* = 2a / (1 + sqrt(1 + 4 a^2)) in (-1, 1), f''(w) = -(1+w^2)/(1-w^2)^2 < 0.
 *    Mathematical brackets [-1, w*] and [w*, +1] (where f(+-1) = -inf): ZERO bad brackets,
 *    safeguarded Newton + deterministic bisection up to 64 iters -> < 1e-13 root error!
 * ============================================================================ */
typedef struct {
    uint64_t n_calls;
    uint64_t n_iter_cap;
    uint64_t n_bad_bracket;
    double max_root_err;
} slice_diag_t;

static inline double logp_w_exact(double a, double w) {
    if (w <= -1.0 || w >= 1.0) return -INFINITY;
    return a * w + 0.5 * log((1.0 - w) * (1.0 + w));
}

/* Solve f(w) - y = 0 on strictly monotone, strictly concave interval:
 *   is_left = 1: increasing on (-1, w_star], f(-1) = -inf < y <= f(w_star)
 *   is_left = 0: decreasing on [w_star, +1), f(w_star) >= y > -inf = f(+1)
 * Safeguarded Newton-Raphson with automatic bisection fallback (zero bad brackets, < 1e-13 error). */
static inline double solve_slice_root_exact(
    double a, double y, double lo, double hi, int is_left, slice_diag_t *diag
) {
    if (diag) diag->n_calls++;
    double f_end = is_left ? (logp_w_exact(a, hi) - y) : (logp_w_exact(a, lo) - y);
    if (f_end < -1e-12) {
        if (diag) diag->n_bad_bracket++;
        return is_left ? hi : lo;
    }
    if (f_end <= 0.0) return is_left ? hi : lo;

    /* Fast concave-aware initial guess strictly inside (lo, hi) */
    double x = 0.5 * (lo + hi);
    if (is_left && a > 1.0) {
        double cand0 = hi - 1.0 / (a + 1.0);
        if (cand0 > lo && cand0 < hi) x = cand0;
    }
    double fx = logp_w_exact(a, x) - y;
    for (int it = 0; it < 80; ++it) {
        if ((hi - lo) <= 1e-13) {
            if (diag) {
                double werr = hi - lo;
                if (werr > diag->max_root_err) diag->max_root_err = werr;
            }
            return 0.5 * (lo + hi);
        }
        int moved_hi = 0;
        if (is_left) {
            if (fx < 0.0) { lo = x; } else { hi = x; moved_hi = 1; }
        } else {
            if (fx > 0.0) { lo = x; } else { hi = x; moved_hi = 1; }
        }
        if ((hi - lo) <= 1e-13) {
            if (diag) {
                double werr = hi - lo;
                if (werr > diag->max_root_err) diag->max_root_err = werr;
            }
            return 0.5 * (lo + hi);
        }
        double denom = (1.0 - x) * (1.0 + x);
        double xn = 0.5 * (lo + hi);
        if (it < 16 && denom > 1e-15 && isfinite(fx)) {
            double dfx = a - x / denom;
            if (fabs(dfx) > 1e-14) {
                double step = fx / dfx;
                double cand = x - step;
                if (fabs(step) <= 2e-14) {
                    /* Newton converged: probe 4e-14 on opposite side to certify (hi - lo) <= 1e-13 */
                    double probe = moved_hi ? (x - 4e-14) : (x + 4e-14);
                    if (probe > lo && probe < hi) cand = probe;
                }
                if (cand > lo && cand < hi) xn = cand;
            }
        }
        if (xn <= lo || xn >= hi) xn = 0.5 * (lo + hi);
        x = xn;
        fx = logp_w_exact(a, x) - y;
    }
    if (diag) {
        diag->n_iter_cap++;
        double err = hi - lo;
        if (err > diag->max_root_err) diag->max_root_err = err;
    }
    return 0.5 * (lo + hi);
}

static inline void draw_smooth_rng(
    uint32_t s, uint32_t sw, uint32_t par, uint32_t k0, uint32_t k1,
    double *u_y, double *u_w, double g4[4]
) {
    u4_t r1 = philox4x32_10(s, sw, par, 0u, k0, k1);
    u4_t r2 = philox4x32_10(s, sw, par, 1u, k0, k1);
    *u_y = u01(r1.v[0]);
    *u_w = u01(r1.v[1]);
    double a1 = sqrt(-2.0 * log(u01(r1.v[2]))), t1 = 2.0 * M_PI * u01(r1.v[3]);
    double a2 = sqrt(-2.0 * log(u01(r2.v[0]))), t2 = 2.0 * M_PI * u01(r2.v[1]);
    g4[0] = a1 * cos(t1);
    g4[1] = a1 * sin(t1);
    g4[2] = a2 * cos(t2);
    g4[3] = a2 * sin(t2);
}

static inline void su2_slice_smooth_exact(
    const double h[4], const double q_cur[4],
    double u_y, double u_w, const double g4[4],
    uint32_t site_idx, uint32_t sw, uint32_t par, uint32_t k0, uint32_t k1,
    double q_out[4], slice_diag_t *diag
) {
    double a = sqrt(h[0]*h[0] + h[1]*h[1] + h[2]*h[2] + h[3]*h[3]);
    if (a < 1e-12) {
        double gn = sqrt(g4[0]*g4[0] + g4[1]*g4[1] + g4[2]*g4[2] + g4[3]*g4[3]);
        if (gn > 1e-12) {
            double ig = 1.0 / gn;
            for (int c = 0; c < 4; ++c) q_out[c] = g4[c] * ig;
        } else {
            u4_t rf = philox4x32_10(site_idx, sw, par, 0xA5A5u, k0, k1);
            double a1 = sqrt(-2.0 * log(u01(rf.v[0]))), t1 = 2.0 * M_PI * u01(rf.v[1]);
            double a2 = sqrt(-2.0 * log(u01(rf.v[2]))), t2 = 2.0 * M_PI * u01(rf.v[3]);
            double f4[4] = {a1*cos(t1), a1*sin(t1), a2*cos(t2), a2*sin(t2)};
            double fn = 1.0 / sqrt(f4[0]*f4[0] + f4[1]*f4[1] + f4[2]*f4[2] + f4[3]*f4[3]);
            for (int c = 0; c < 4; ++c) q_out[c] = f4[c] * fn;
        }
        return;
    }
    double ia = 1.0 / a;
    double uh[4] = {h[0]*ia, h[1]*ia, h[2]*ia, h[3]*ia};
    double w_cur = uh[0]*q_cur[0] + uh[1]*q_cur[1] + uh[2]*q_cur[2] + uh[3]*q_cur[3];
    if (w_cur > 1.0 - 1e-15) w_cur = 1.0 - 1e-15;
    if (w_cur < -1.0 + 1e-15) w_cur = -1.0 + 1e-15;

    double w_star = (2.0 * a) / (1.0 + sqrt(1.0 + 4.0 * a * a));
    double f_cur = logp_w_exact(a, w_cur);
    double f_star = logp_w_exact(a, w_star);
    if (f_cur > f_star) f_cur = f_star; /* floating-point guard */
    double y = f_cur + log(u_y);

    double w_lo = solve_slice_root_exact(a, y, -1.0, w_star, 1, diag);
    double w_hi = solve_slice_root_exact(a, y, w_star, 1.0, 0, diag);
    double w_new = w_lo + u_w * (w_hi - w_lo);
    if (w_new > 1.0 - 1e-15) w_new = 1.0 - 1e-15;
    if (w_new < -1.0 + 1e-15) w_new = -1.0 + 1e-15;

    double dot = g4[0]*uh[0] + g4[1]*uh[1] + g4[2]*uh[2] + g4[3]*uh[3];
    double p[4];
    double pn2 = 0.0;
    for (int c = 0; c < 4; ++c) { p[c] = g4[c] - dot * uh[c]; pn2 += p[c] * p[c]; }
    if (pn2 <= 1e-24) {
        u4_t rf = philox4x32_10(site_idx, sw, par, 0x5A5Au, k0, k1);
        double a1 = sqrt(-2.0 * log(u01(rf.v[0]))), t1 = 2.0 * M_PI * u01(rf.v[1]);
        double a2 = sqrt(-2.0 * log(u01(rf.v[2]))), t2 = 2.0 * M_PI * u01(rf.v[3]);
        double f4[4] = {a1*cos(t1), a1*sin(t1), a2*cos(t2), a2*sin(t2)};
        double d2 = f4[0]*uh[0] + f4[1]*uh[1] + f4[2]*uh[2] + f4[3]*uh[3];
        pn2 = 0.0;
        for (int c = 0; c < 4; ++c) { p[c] = f4[c] - d2 * uh[c]; pn2 += p[c] * p[c]; }
        if (pn2 <= 1e-24) {
            /* Deterministic unit vector strictly orthogonal to uh */
            int kmin = 0;
            for (int c = 1; c < 4; ++c) if (fabs(uh[c]) < fabs(uh[kmin])) kmin = c;
            for (int c = 0; c < 4; ++c) p[c] = ((c == kmin) ? 1.0 : 0.0) - uh[kmin] * uh[c];
            pn2 = p[0]*p[0] + p[1]*p[1] + p[2]*p[2] + p[3]*p[3];
        }
    }
    double sp = sqrt(fmax(0.0, (1.0 - w_new) * (1.0 + w_new)));
    double ip = sp / sqrt(pn2);
    double n2 = 0.0;
    for (int c = 0; c < 4; ++c) { q_out[c] = w_new * uh[c] + ip * p[c]; n2 += q_out[c] * q_out[c]; }
    double iv = 1.0 / sqrt(n2);
    for (int c = 0; c < 4; ++c) q_out[c] *= iv;
}

/* G1 diagnostic: fixed-field S^3 slice sampler moments vs exact E[w] = I2(a)/I1(a), E[w^2] = 1 - 3 E[w]/a,
 * using autocorrelation-safe batch-means standard errors (200 batches of n_samp/200)! */
void verify_su2_slice_moments(
    double a, int n_burn, int n_samp, uint32_t k0, uint32_t k1, double *diag_out /* length 10 */
) {
    double h[4] = {a, 0.0, 0.0, 0.0};
    double q[4] = {1.0, 0.0, 0.0, 0.0};
    slice_diag_t sd = {0, 0, 0, 0.0};
    const int n_batch = 200;
    const int b_len = (n_samp >= n_batch) ? (n_samp / n_batch) : 1;
    const int tot_samp = n_batch * b_len;
    double b1_sum = 0.0, b1_sq = 0.0, b2_sum = 0.0, b2_sq = 0.0;
    double cur1 = 0.0, cur2 = 0.0;
    for (int i = 0; i < n_burn + tot_samp; ++i) {
        double uy, uw, g4[4];
        draw_smooth_rng(0u, (uint32_t)(i + 1), 0u, k0, k1, &uy, &uw, g4);
        su2_slice_smooth_exact(h, q, uy, uw, g4, 0u, (uint32_t)(i + 1), 0u, k0, k1, q, &sd);
        if (i >= n_burn) {
            int j = i - n_burn;
            double w = q[0];
            cur1 += w;
            cur2 += w * w;
            if ((j + 1) % b_len == 0) {
                double m1 = cur1 / (double)b_len;
                double m2 = cur2 / (double)b_len;
                b1_sum += m1; b1_sq += m1 * m1;
                b2_sum += m2; b2_sq += m2 * m2;
                cur1 = 0.0; cur2 = 0.0;
            }
        }
    }
    double mw = b1_sum / (double)n_batch;
    double mw2 = b2_sum / (double)n_batch;
    double var_b1 = fmax(0.0, (b1_sq - (double)n_batch * mw * mw) / (double)(n_batch - 1));
    double var_b2 = fmax(0.0, (b2_sq - (double)n_batch * mw2 * mw2) / (double)(n_batch - 1));
    double ex_w = (a > 1e-12) ? bessel_I2_over_I1(a) : 0.0;
    double ex_w2 = (a > 1e-12) ? (1.0 - 3.0 * ex_w / a) : 0.25;
    diag_out[0] = mw;
    diag_out[1] = ex_w;
    diag_out[2] = sqrt(var_b1 / (double)n_batch);
    diag_out[3] = mw2;
    diag_out[4] = ex_w2;
    diag_out[5] = sqrt(var_b2 / (double)n_batch);
    diag_out[6] = (double)sd.n_calls;
    diag_out[7] = (double)sd.n_bad_bracket;
    diag_out[8] = (double)sd.n_iter_cap;
    diag_out[9] = sd.max_root_err;
}

/* ============================================================================
 * 3. Uniform 3D SU(2) Calibration & Exact 3-Axis x 3-Generator Helicity Modulus
 * ============================================================================ */
void sample_su2_calib_and_helicity(
    int L, double t_o4, int n_therm, int n_meas, int stride, int n_or,
    uint32_t k0, uint32_t k1, double *snaps_out,
    double *c_mean_out, double *cp_out, double *var_single_out,
    double *ups_xyz_out, double *c_xyz_out, double *j2_xyz_out, double *slice_diag_out /* length 4 */
) {
    const int N = L * L * L, M3 = 3 * N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    for (int i = 0; i < N; ++i) { q[4*i] = 1.0; q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0; }
    slice_diag_t sd = {0, 0, 0, 0.0};
    uint32_t sw = 1u;
    int tot = n_therm + n_meas * stride;
    double c_sum = 0.0, c2_sum = 0.0, ce2_sum = 0.0;
    double cdir_sum[3] = {0.0, 0.0, 0.0};
    double J_sum[3][3] = {{0.0}}, J2_sum[3][3] = {{0.0}};
    int m_idx = 0;

    for (int s = 0; s < tot; ++s) {
        for (int p = 0; p < 2; ++p)
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                    for (int z = 0; z < L; ++z) {
                        if (((x + y + z) & 1) != p) continue;
                        int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                        int si = idx3(x, y, z, L, L);
                        int n6[6] = {idx3(xp,y,z,L,L), idx3(xm,y,z,L,L), idx3(x,yp,z,L,L),
                                     idx3(x,ym,z,L,L), idx3(x,y,zp,L,L), idx3(x,y,zm,L,L)};
                        double h[4] = {0.0, 0.0, 0.0, 0.0};
                        for (int d = 0; d < 6; ++d)
                            for (int c = 0; c < 4; ++c) h[c] += t_o4 * q[4 * n6[d] + c];
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h, &q[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q[4*si], &sd);
                    }
                }
            }
        for (int ro = 0; ro < n_or; ++ro)
            for (int p = 0; p < 2; ++p)
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                        for (int z = 0; z < L; ++z) {
                            if (((x + y + z) & 1) != p) continue;
                            int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                            int si = idx3(x, y, z, L, L);
                            int n6[6] = {idx3(xp,y,z,L,L), idx3(xm,y,z,L,L), idx3(x,yp,z,L,L),
                                         idx3(x,ym,z,L,L), idx3(x,y,zp,L,L), idx3(x,y,zm,L,L)};
                            double h[4] = {0.0, 0.0, 0.0, 0.0};
                            for (int d = 0; d < 6; ++d)
                                for (int c = 0; c < 4; ++c) h[c] += q[4 * n6[d] + c];
                            double n0 = h[0]*h[0] + h[1]*h[1] + h[2]*h[2] + h[3]*h[3];
                            if (n0 > 1e-24) {
                                double *qs = &q[4*si];
                                double sc = 2.0 * (qs[0]*h[0] + qs[1]*h[1] + qs[2]*h[2] + qs[3]*h[3]) / n0;
                                double qn = 0.0;
                                for (int c = 0; c < 4; ++c) { qs[c] = sc * h[c] - qs[c]; qn += qs[c]*qs[c]; }
                                double iv = 1.0 / sqrt(qn);
                                for (int c = 0; c < 4; ++c) qs[c] *= iv;
                            }
                        }
                    }
                }
        sw++;
        if (s >= n_therm && ((s - n_therm) % stride == 0)) {
            double ctot = 0.0, ce2 = 0.0, cd[3] = {0.0, 0.0, 0.0};
            double Jg[3][3] = {{0.0}};
            double *dst = snaps_out ? (snaps_out + (size_t)m_idx * (size_t)M3) : NULL;
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int i = idx3(x, y, z, L, L);
                        int n3[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                        const double *qi = &q[4*i];
                        for (int d = 0; d < 3; ++d) {
                            const double *qj = &q[4 * n3[d]];
                            double ce = qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3];
                            ctot += ce;
                            ce2 += ce * ce;
                            cd[d] += ce;
                            if (dst) dst[3 * i + d] = ce;
                            /* Left-SU(2) generator currents Im_a(q_j * conj(q_i)) */
                            Jg[d][0] += qj[1]*qi[0] - qj[0]*qi[1] - qj[2]*qi[3] + qj[3]*qi[2];
                            Jg[d][1] += qj[2]*qi[0] - qj[0]*qi[2] - qj[3]*qi[1] + qj[1]*qi[3];
                            Jg[d][2] += qj[3]*qi[0] - qj[0]*qi[3] - qj[1]*qi[2] + qj[2]*qi[1];
                        }
                    }
                }
            }
            double cm = ctot / (double)M3;
            c_sum += cm;
            c2_sum += cm * cm;
            ce2_sum += ce2 / (double)M3;
            for (int d = 0; d < 3; ++d) {
                cdir_sum[d] += cd[d] / (double)N;
                for (int a = 0; a < 3; ++a) {
                    J_sum[d][a] += Jg[d][a];
                    J2_sum[d][a] += Jg[d][a] * Jg[d][a];
                }
            }
            m_idx++;
        }
    }
    double inv_m = 1.0 / (double)n_meas;
    double c_bar = c_sum * inv_m;
    *c_mean_out = c_bar;
    *cp_out = (double)M3 * (c2_sum * inv_m - c_bar * c_bar);
    *var_single_out = ce2_sum * inv_m - c_bar * c_bar;
    for (int d = 0; d < 3; ++d) {
        double c_d = cdir_sum[d] * inv_m;
        double varJ_avg = 0.0;
        for (int a = 0; a < 3; ++a) {
            double mj = J_sum[d][a] * inv_m;
            varJ_avg += (J2_sum[d][a] * inv_m - mj * mj) / 3.0;
        }
        double j2_norm = varJ_avg / (double)N;
        c_xyz_out[d] = c_d;
        j2_xyz_out[d] = j2_norm;
        /* Exact Ups_phi / (K/2) == Ups_theta / (2K) = <C_d>/N - (t_o4/N) * avg_a Var(J_{d,a}) */
        ups_xyz_out[d] = c_d - t_o4 * j2_norm;
    }
    if (slice_diag_out) {
        slice_diag_out[0] = (double)sd.n_calls;
        slice_diag_out[1] = (double)sd.n_bad_bracket;
        slice_diag_out[2] = (double)sd.n_iter_cap;
        slice_diag_out[3] = sd.max_root_err;
    }
    free(q);
}

/* ============================================================================
 * 4. Living 3D SU(2) + R_SU2(K) CliffordCLR Bowl Evolution (Smooth-CRN)
 * ============================================================================ */
void run_su2_living_bowl(
    int L, double beta, double K_eq, double c_inf, const double *g3_dm,
    int n_therm0, int n_epochs, int n_discard, int sweeps_per_ep, int n_or, double eta_dt,
    uint32_t k0, uint32_t k1, double *K_mean_xyz_d_out, double *diag_out /* length 10 */
) {
    const int N = L * L * L, M3 = 3 * N;
    double *q0 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *q1 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K3 = (double *)malloc(sizeof(double) * (size_t)M3);
    double *dE = (double *)malloc(sizeof(double) * (size_t)M3);
    double *Kacc = (double *)calloc((size_t)M3, sizeof(double));
    for (int i = 0; i < N; ++i) { q0[4*i] = 1.0; q0[4*i+1] = 0.0; q0[4*i+2] = 0.0; q0[4*i+3] = 0.0; }
    for (int e = 0; e < M3; ++e) K3[e] = K_eq;

    slice_diag_t sd = {0, 0, 0, 0.0};
    uint32_t sw = 1u;
    double t0 = 2.0 * beta * K_eq;
    for (int s = 0; s < n_therm0; ++s) {
        for (int p = 0; p < 2; ++p)
            for (int x = 0; x < L; ++x) {
                int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                for (int y = 0; y < L; ++y) {
                    int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                    for (int z = 0; z < L; ++z) {
                        if (((x + y + z) & 1) != p) continue;
                        int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                        int si = idx3(x,y,z,L,L);
                        int n6[6] = {idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                                     idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                        double h[4] = {0,0,0,0};
                        for (int d=0;d<6;++d) for (int c=0;c<4;++c) h[c] += t0 * q0[4*n6[d]+c];
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h, &q0[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q0[4*si], &sd);
                    }
                }
            }
        sw++;
    }
    memcpy(q1, q0, sizeof(double) * 4 * (size_t)N);

    double min_K = K_eq, max_step_tail = 0.0;
    double inv_sw = 1.0 / (double)sweeps_per_ep;
    int n_prod = n_epochs - n_discard;
    int half_prod = n_prod / 2;
    double dK_h1 = 0.0, dK_h2 = 0.0;
    int cnt_h1 = 0, cnt_h2 = 0;

    for (int ep = 0; ep < n_epochs; ++ep) {
        memset(dE, 0, sizeof(double) * (size_t)M3);
        for (int ss = 0; ss < sweeps_per_ep; ++ss) {
            for (int p = 0; p < 2; ++p)
                for (int x = 0; x < L; ++x) {
                    int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                    for (int y = 0; y < L; ++y) {
                        int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                        for (int z = 0; z < L; ++z) {
                            if (((x + y + z) & 1) != p) continue;
                            int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                            int si = idx3(x,y,z,L,L);
                            int n6[6] = {idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                                         idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                            double h0[4]={0,0,0,0}, h1[4]={0,0,0,0};
                            double ks[6]={2*beta*K3[si],2*beta*K3[n6[1]],2*beta*K3[N+si],
                                          2*beta*K3[N+n6[3]],2*beta*K3[2*N+si],2*beta*K3[2*N+n6[5]]};
                            for (int d=0;d<6;++d) for (int c=0;c<4;++c) {
                                h0[c] += t0 * q0[4*n6[d]+c];
                                h1[c] += ks[d] * q1[4*n6[d]+c];
                            }
                            double uy, uw, g4[4];
                            draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                            su2_slice_smooth_exact(h0, &q0[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q0[4*si], &sd);
                            su2_slice_smooth_exact(h1, &q1[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q1[4*si], &sd);
                        }
                    }
                }
            for (int ro = 0; ro < n_or; ++ro)
                for (int p = 0; p < 2; ++p)
                    for (int x = 0; x < L; ++x) {
                        int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                        for (int y = 0; y < L; ++y) {
                            int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                            for (int z = 0; z < L; ++z) {
                                if (((x + y + z) & 1) != p) continue;
                                int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                                int si = idx3(x,y,z,L,L);
                                int n6[6] = {idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                                             idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                                double h0[4]={0,0,0,0}, h1[4]={0,0,0,0};
                                double ks[6]={K3[si],K3[n6[1]],K3[N+si],K3[N+n6[3]],K3[2*N+si],K3[2*N+n6[5]]};
                                for (int d=0;d<6;++d) for (int c=0;c<4;++c) {
                                    h0[c] += q0[4*n6[d]+c];
                                    h1[c] += ks[d] * q1[4*n6[d]+c];
                                }
                                double n0 = h0[0]*h0[0]+h0[1]*h0[1]+h0[2]*h0[2]+h0[3]*h0[3];
                                if (n0 > 1e-24) {
                                    double *qs=&q0[4*si], sc=2*(qs[0]*h0[0]+qs[1]*h0[1]+qs[2]*h0[2]+qs[3]*h0[3])/n0;
                                    double qn=0; for(int c=0;c<4;++c){qs[c]=sc*h0[c]-qs[c]; qn+=qs[c]*qs[c];}
                                    double iv=1/sqrt(qn); for(int c=0;c<4;++c) qs[c]*=iv;
                                }
                                double n1 = h1[0]*h1[0]+h1[1]*h1[1]+h1[2]*h1[2]+h1[3]*h1[3];
                                if (n1 > 1e-24) {
                                    double *qs=&q1[4*si], sc=2*(qs[0]*h1[0]+qs[1]*h1[1]+qs[2]*h1[2]+qs[3]*h1[3])/n1;
                                    double qn=0; for(int c=0;c<4;++c){qs[c]=sc*h1[c]-qs[c]; qn+=qs[c]*qs[c];}
                                    double iv=1/sqrt(qn); for(int c=0;c<4;++c) qs[c]*=iv;
                                }
                            }
                        }
                    }
            sw++;
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int i = idx3(x,y,z,L,L), n3[3]={idx3(xp,y,z,L,L),idx3(x,yp,z,L,L),idx3(x,y,zp,L,L)};
                        for (int d = 0; d < 3; ++d) {
                            const double *a0=&q0[4*i], *b0=&q0[4*n3[d]], *a1=&q1[4*i], *b1=&q1[4*n3[d]];
                            dE[d*N+i] += (a1[0]*b1[0]+a1[1]*b1[1]+a1[2]*b1[2]+a1[3]*b1[3])
                                       - (a0[0]*b0[0]+a0[1]*b0[1]+a0[2]*b0[2]+a0[3]*b0[3]);
                        }
                    }
                }
            }
        }
        double dK_ep = 0.0;
        for (int e = 0; e < M3; ++e) {
            double c_used = c_inf + dE[e] * inv_sw - (g3_dm ? g3_dm[e] : 0.0);
            double ke = K3[e];
            double dk = eta_dt * (c_used * bessel_R_su2(ke) - ke / 3.0);
            double kn = ke + dk;
            if (kn < 0.05) { dk = 0.05 - ke; kn = 0.05; }
            K3[e] = kn;
            if (kn < min_K) min_K = kn;
            if (ep >= n_discard) {
                double adk = fabs(dk);
                if (adk > max_step_tail) max_step_tail = adk;
                Kacc[e] += kn;
                dK_ep += (K_eq - kn);
            }
        }
        if (ep >= n_discard) {
            if (ep - n_discard < half_prod) { dK_h1 += dK_ep; cnt_h1++; }
            else { dK_h2 += dK_ep; cnt_h2++; }
        }
    }
    double dKt = 0.0;
    for (int i = 0; i < N; ++i)
        for (int d = 0; d < 3; ++d) {
            double km = Kacc[d * N + i] / (double)n_prod;
            dKt += (K_eq - km);
            if (K_mean_xyz_d_out) K_mean_xyz_d_out[3 * i + d] = km;
        }
    diag_out[0] = min_K;
    diag_out[1] = dKt;
    diag_out[2] = (cnt_h1 > 0) ? (dK_h1 / (double)cnt_h1) : dKt;
    diag_out[3] = (cnt_h2 > 0) ? (dK_h2 / (double)cnt_h2) : dKt;
    diag_out[4] = max_step_tail;
    diag_out[5] = (double)sd.n_calls;
    diag_out[6] = (double)sd.n_bad_bracket;
    diag_out[7] = (double)sd.n_iter_cap;
    diag_out[8] = sd.max_root_err;
    diag_out[9] = 0.0;
    free(q0); free(q1); free(K3); free(dE); free(Kacc);
}

/* ============================================================================
 * 5. 3D S^3 Topological Skyrmion (Uniform & Nonuniform Co-Relaxation, Equal-Energy
 *    H_K4 Control, 4-Diagonal Off-Axis Kuhn Topology, Bond-Midpoint Enclosure)
 * ============================================================================ */
static inline double qdist2_half(const double *a, const double *b) {
    double d0=a[0]-b[0], d1=a[1]-b[1], d2=a[2]-b[2], d3=a[3]-b[3];
    return 0.5 * (d0*d0 + d1*d1 + d2*d2 + d3*d3);
}

static inline void qcross4(const double *q, const double *q1, const double *q2, double wp,
                           double *E4, double *g0, double *g1, double *g2) {
    double u1[4], u2[4], n1=0.0, n2=0.0, d12=0.0;
    for (int c = 0; c < 4; ++c) {
        u1[c] = q1[c] - q[c]; u2[c] = q2[c] - q[c];
        n1 += u1[c]*u1[c]; n2 += u2[c]*u2[c]; d12 += u1[c]*u2[c];
    }
    if (E4) *E4 += wp * (n1 * n2 - d12 * d12);
    if (g0) {
        for (int c = 0; c < 4; ++c) {
            double du1 = 2.0 * wp * (n2 * u1[c] - d12 * u2[c]);
            double du2 = 2.0 * wp * (n1 * u2[c] - d12 * u1[c]);
            g1[c] += du1; g2[c] += du2; g0[c] -= (du1 + du2);
        }
    }
}

static double det4(const double a[4], const double b[4], const double c[4], const double d[4]) {
    double m00 = b[1]*(c[2]*d[3]-c[3]*d[2]) - b[2]*(c[1]*d[3]-c[3]*d[1]) + b[3]*(c[1]*d[2]-c[2]*d[1]);
    double m01 = b[0]*(c[2]*d[3]-c[3]*d[2]) - b[2]*(c[0]*d[3]-c[3]*d[0]) + b[3]*(c[0]*d[2]-c[2]*d[0]);
    double m02 = b[0]*(c[1]*d[3]-c[3]*d[1]) - b[1]*(c[0]*d[3]-c[3]*d[0]) + b[3]*(c[0]*d[1]-c[1]*d[0]);
    double m03 = b[0]*(c[1]*d[2]-c[2]*d[1]) - b[1]*(c[0]*d[2]-c[2]*d[0]) + b[2]*(c[0]*d[1]-c[1]*d[0]);
    return a[0]*m00 - a[1]*m01 + a[2]*m02 - a[3]*m03;
}

static int tet_covers_target(const double q0[4], const double q1[4], const double q2[4], const double q3[4],
                             const double tgt[4]) {
    double D = det4(q0, q1, q2, q3);
    if (fabs(D) < 1e-15) return 0;
    double c0 = det4(tgt, q1, q2, q3) / D;
    double c1 = det4(q0, tgt, q2, q3) / D;
    double c2 = det4(q0, q1, tgt, q3) / D;
    double c3 = det4(q0, q1, q2, tgt) / D;
    if (c0 > 0.0 && c1 > 0.0 && c2 > 0.0 && c3 > 0.0) return (D > 0.0) ? 1 : -1;
    return 0;
}

static void compute_s_site_dirmajor(int L, double K_eq, const double *K3_dm, double *s_out) {
    const int N = L * L * L;
    if (!K3_dm) {
        for (int i = 0; i < N; ++i) s_out[i] = 1.0;
        return;
    }
    double inv6K = 1.0 / (6.0 * K_eq);
    for (int x = 0; x < L; ++x) {
        int xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zm = (z == 0) ? L - 1 : z - 1;
                int i = idx3(x,y,z,L,L);
                s_out[i] = (K3_dm[i] + K3_dm[idx3(xm,y,z,L,L)]
                          + K3_dm[N + i] + K3_dm[N + idx3(x,ym,z,L,L)]
                          + K3_dm[2*N + i] + K3_dm[2*N + idx3(x,y,zm,L,L)]) * inv6K;
            }
        }
    }
}

void relax_su2_skyrmion(
    int L, double e4, double m2, double R0, double eps_asym, int n_steps, double dt,
    double K_eq, const double *K3_dm_or_null, const double *q_init_or_null,
    double *q_out, double *diag_out /* length 24 */
) {
    const int N = L * L * L;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *v = (double *)calloc(4 * (size_t)N, sizeof(double));
    double *g = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *s_site = (double *)malloc(sizeof(double) * (size_t)N);
    compute_s_site_dirmajor(L, K_eq, K3_dm_or_null, s_site);

    if (q_init_or_null) {
        memcpy(q, q_init_or_null, sizeof(double) * 4 * (size_t)N);
    } else {
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = 0; z < L; ++z) {
                    int dx = (x <= L / 2) ? x : x - L;
                    int dy = (y <= L / 2) ? y : y - L;
                    int dz = (z <= L / 2) ? z : z - L;
                    double rx = (double)dx * (1.0 + eps_asym);
                    double ry = (double)dy * (1.0 - 0.5 * eps_asym);
                    double rz = (double)dz * (1.0 - 0.5 * eps_asym);
                    double r = sqrt(rx*rx + ry*ry + rz*rz);
                    double f = M_PI * exp(-r / R0);
                    int i = idx3(x, y, z, L, L);
                    q[4*i] = cos(f);
                    double s = (r > 1e-12) ? sin(f) / r : 0.0;
                    q[4*i+1] = s * rx; q[4*i+2] = s * ry; q[4*i+3] = s * rz;
                }
    }

    static const int pmu[3] = {0, 0, 1}, pnu[3] = {1, 2, 2};
    const double wp = 0.25 * e4, invK = 1.0 / K_eq;
    double E2 = 0.0, E4 = 0.0, E0 = 0.0, max_g = 0.0;

    for (int st = 0; st <= n_steps; ++st) {
        memset(g, 0, sizeof(double) * 4 * (size_t)N);
        E2 = 0.0; E4 = 0.0; E0 = 0.0;
        for (int x = 0; x < L; ++x) {
            int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
            for (int y = 0; y < L; ++y) {
                int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
                for (int z = 0; z < L; ++z) {
                    int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                    int i = idx3(x,y,z,L,L);
                    int n3[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                    int n6[6] = {idx3(xm,y,z,L,L), idx3(xp,y,z,L,L), idx3(x,ym,z,L,L),
                                 idx3(x,yp,z,L,L), idx3(x,y,zm,L,L), idx3(x,y,zp,L,L)};
                    const double *qi = &q[4*i];
                    double s2 = s_site[i] * s_site[i];
                    E0 += s2 * m2 * (1.0 - qi[0]);
                    g[4*i] -= s2 * m2;
                    for (int mu = 0; mu < 3; ++mu) {
                        int j = n3[mu];
                        const double *qj = &q[4*j];
                        double we = K3_dm_or_null ? (K3_dm_or_null[mu*N + i] * invK) : 1.0;
                        E2 += we * qdist2_half(qi, qj);
                        for (int c = 0; c < 4; ++c) {
                            double d = we * (qi[c] - qj[c]);
                            g[4*i+c] += d; g[4*j+c] -= d;
                        }
                    }
                    for (int pl = 0; pl < 3; ++pl)
                        for (int sm = 0; sm < 2; ++sm)
                            for (int sn = 0; sn < 2; ++sn)
                                qcross4(qi, &q[4*n6[2*pmu[pl]+sm]], &q[4*n6[2*pnu[pl]+sn]], wp,
                                        &E4, &g[4*i], &g[4*n6[2*pmu[pl]+sm]], &g[4*n6[2*pnu[pl]+sn]]);
                }
            }
        }
        max_g = 0.0;
        for (int i = 0; i < N; ++i) {
            double *qi = &q[4*i], *gi = &g[4*i];
            double dot = qi[0]*gi[0] + qi[1]*gi[1] + qi[2]*gi[2] + qi[3]*gi[3];
            double gn2 = 0.0;
            for (int c = 0; c < 4; ++c) { gi[c] -= dot * qi[c]; gn2 += gi[c]*gi[c]; }
            double gn = sqrt(gn2);
            if (gn > max_g) max_g = gn;
        }
        if (st == n_steps) break;
        /* Adaptive momentum damping (FIRE-like reset if v.g > 0) for fast, deep convergence */
        double vg = 0.0;
        for (int k = 0; k < 4 * N; ++k) vg += v[k] * g[k];
        double damp = (vg > 0.0) ? 0.0 : 0.90;
        for (int i = 0; i < N; ++i) {
            double *qi = &q[4*i], *vi = &v[4*i], *gi = &g[4*i];
            double n2 = 0.0;
            for (int c = 0; c < 4; ++c) {
                vi[c] = damp * vi[c] - dt * gi[c];
                qi[c] += vi[c];
                n2 += qi[c] * qi[c];
            }
            double iv = 1.0 / sqrt(n2);
            for (int c = 0; c < 4; ++c) qi[c] *= iv;
        }
    }

    /* 4-diagonal Kuhn topological degree at TWO generic off-axis interior S^3 targets + min_adm */
    static const int perms[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    static const int diag_flip[4][3] = {{0,0,0},{1,0,0},{0,1,0},{0,0,1}};
    static const double targets[2][4] = {{0.0, 0.6, 0.8, 0.0}, {-0.2, 0.4, -0.4, 0.8}};
    int B_t1[4] = {0, 0, 0, 0}, B_t2[4] = {0, 0, 0, 0};
    double min_adm = 1.0;

    for (int dg = 0; dg < 4; ++dg) {
        int b1 = 0, b2 = 0;
        int fx = diag_flip[dg][0], fy = diag_flip[dg][1], fz = diag_flip[dg][2];
        int pflip = ((fx + fy + fz) & 1) ? -1 : 1;
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = 0; z < L; ++z) {
                    int vc[4][3];
                    for (int p = 0; p < 6; ++p) {
                        int sgn_p = ((p == 0 || p == 3 || p == 4) ? 1 : -1) * pflip;
                        int cx = x + fx, cy = y + fy, cz = z + fz;
                        vc[0][0] = cx % L; vc[0][1] = cy % L; vc[0][2] = cz % L;
                        for (int step = 0; step < 3; ++step) {
                            int ax = perms[p][step];
                            if (ax == 0) cx += (fx ? -1 : 1);
                            else if (ax == 1) cy += (fy ? -1 : 1);
                            else cz += (fz ? -1 : 1);
                            vc[step+1][0] = (cx + L) % L;
                            vc[step+1][1] = (cy + L) % L;
                            vc[step+1][2] = (cz + L) % L;
                        }
                        const double *q0 = &q[4*idx3(vc[0][0],vc[0][1],vc[0][2],L,L)];
                        const double *q1 = &q[4*idx3(vc[1][0],vc[1][1],vc[1][2],L,L)];
                        const double *q2 = &q[4*idx3(vc[2][0],vc[2][1],vc[2][2],L,L)];
                        const double *q3 = &q[4*idx3(vc[3][0],vc[3][1],vc[3][2],L,L)];
                        const double *qs[4] = {q0, q1, q2, q3};
                        for (int a = 0; a < 4; ++a)
                            for (int b = a + 1; b < 4; ++b) {
                                double dp = qs[a][0]*qs[b][0]+qs[a][1]*qs[b][1]+qs[a][2]*qs[b][2]+qs[a][3]*qs[b][3];
                                if (dp < min_adm) min_adm = dp;
                            }
                        b1 += sgn_p * tet_covers_target(q0, q1, q2, q3, targets[0]);
                        b2 += sgn_p * tet_covers_target(q0, q1, q2, q3, targets[1]);
                    }
                }
        B_t1[dg] = b1;
        B_t2[dg] = b2;
    }

    /* Periodic circular energy centroid (com_x, com_y, com_z) relative to origin */
    double sx[3]={0,0,0}, cx[3]={0,0,0}, scale = 2.0 * M_PI / (double)L;
    for (int x = 0; x < L; ++x)
        for (int y = 0; y < L; ++y)
            for (int z = 0; z < L; ++z) {
                int i = idx3(x,y,z,L,L);
                double w = 1.0 - q[4*i];
                int c[3] = {x, y, z};
                for (int d = 0; d < 3; ++d) {
                    double ang = scale * (double)c[d];
                    sx[d] += w * sin(ang); cx[d] += w * cos(ang);
                }
            }
    double com[3];
    for (int d = 0; d < 3; ++d) com[d] = atan2(sx[d], cx[d]) / scale;

    double Etot = E2 + E4 + E0;
    double act0 = (E2 + 2.0 * E0) / Etot;
    double act1 = (E4 - E0) / Etot;
    double vir = (E2 - E4 + 3.0 * E0) / Etot;

    if (q_out) memcpy(q_out, q, sizeof(double) * 4 * (size_t)N);
    diag_out[0] = E2;
    diag_out[1] = E4;
    diag_out[2] = E0;
    diag_out[3] = Etot;
    diag_out[4] = act0;
    diag_out[5] = act1;
    diag_out[6] = vir;
    diag_out[7] = max_g;
    diag_out[8] = min_adm;
    diag_out[9] = (double)B_t1[0];
    diag_out[10] = (double)B_t1[1];
    diag_out[11] = (double)B_t1[2];
    diag_out[12] = (double)B_t1[3];
    diag_out[13] = (double)B_t2[0];
    diag_out[14] = (double)B_t2[1];
    diag_out[15] = (double)B_t2[2];
    diag_out[16] = (double)B_t2[3];
    diag_out[17] = com[0];
    diag_out[18] = com[1];
    diag_out[19] = com[2];
    diag_out[20] = sqrt(com[0]*com[0] + com[1]*com[1] + com[2]*com[2]);
    diag_out[21] = 1.0 + E0 / Etot; /* exact equal-energy act_K4 */
    diag_out[22] = 0.0;
    diag_out[23] = 0.0;

    free(q); free(v); free(g); free(s_site);
}

/* Exact nonuniform bond derivatives g_e = dH/dK_e for H_0 and equal-energy H_K4 = H_0 + eps*sum_i (s_i - 1) e4_i,
 * plus exact total energies, algebraic Euler sum_e K_e g_e, and bond-midpoint enclosed fractions! */
void eval_su2_skyrmion_sources(
    int L, double e4, double m2, double eps_coup, double K_eq,
    const double *q, const double *K3_dm_or_null,
    double *g3_phys_out, double *g3_k4_out, double *diag_out /* length 16 */
) {
    const int N = L * L * L, M3 = 3 * N;
    double *s_site = (double *)malloc(sizeof(double) * (size_t)N);
    double *e0_site = (double *)malloc(sizeof(double) * (size_t)N);
    double *e4_site = (double *)calloc((size_t)N, sizeof(double));
    compute_s_site_dirmajor(L, K_eq, K3_dm_or_null, s_site);

    static const int pmu[3] = {0, 0, 1}, pnu[3] = {1, 2, 2};
    const double wp = 0.25 * e4, invK = 1.0 / K_eq;
    double E2 = 0.0, E4 = 0.0, E0 = 0.0, dE_k4 = 0.0;

    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                int i = idx3(x,y,z,L,L);
                int n6[6] = {idx3(xm,y,z,L,L), idx3(xp,y,z,L,L), idx3(x,ym,z,L,L),
                             idx3(x,yp,z,L,L), idx3(x,y,zm,L,L), idx3(x,y,zp,L,L)};
                double e0 = m2 * (1.0 - q[4*i]);
                e0_site[i] = e0;
                E0 += s_site[i] * s_site[i] * e0;
                double eloc = 0.0;
                for (int pl = 0; pl < 3; ++pl)
                    for (int sm = 0; sm < 2; ++sm)
                        for (int sn = 0; sn < 2; ++sn)
                            qcross4(&q[4*i], &q[4*n6[2*pmu[pl]+sm]], &q[4*n6[2*pnu[pl]+sn]], wp, &eloc, NULL, NULL, NULL);
                e4_site[i] = eloc;
                E4 += eloc;
                dE_k4 += (s_site[i] - 1.0) * eloc;
            }
        }
    }

    if (g3_phys_out) memset(g3_phys_out, 0, sizeof(double) * (size_t)M3);
    if (g3_k4_out) memset(g3_k4_out, 0, sizeof(double) * (size_t)M3);

    double Kg_phys = 0.0, Kg_k4 = 0.0, gsum_phys = 0.0;
    double enc_r5 = 0.0, enc_r6 = 0.0, enc_r7 = 0.0, enc_r8 = 0.0;
    const double half = 0.5 * (double)L;

    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int i = idx3(x,y,z,L,L);
                int n3[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                double cx[3] = {(double)((x <= L/2) ? x : x - L),
                                (double)((y <= L/2) ? y : y - L),
                                (double)((z <= L/2) ? z : z - L)};
                for (int mu = 0; mu < 3; ++mu) {
                    int j = n3[mu];
                    double ke = K3_dm_or_null ? K3_dm_or_null[mu*N + i] : K_eq;
                    double e2 = qdist2_half(&q[4*i], &q[4*j]);
                    E2 += (ke * invK) * e2;
                    /* Exact nonuniform derivative: d/dK_e [eps*(K_e/K_eq)*e2 + eps*s_i^2*e0_i + eps*s_j^2*e0_j]
                     * = (eps/K_eq) * [ e2 + (s_i*e0_i + s_j*e0_j)/3 ] */
                    double gp = eps_coup * invK * (e2 + (s_site[i]*e0_site[i] + s_site[j]*e0_site[j]) / 3.0);
                    double gk4 = gp + eps_coup * invK * (e4_site[i] + e4_site[j]) / 6.0;
                    if (g3_phys_out) g3_phys_out[mu*N + i] = gp;
                    if (g3_k4_out) g3_k4_out[mu*N + i] = gk4;
                    Kg_phys += ke * gp;
                    Kg_k4 += ke * gk4;
                    gsum_phys += gp;

                    /* Exact periodic bond-midpoint radius (Astra P1 #3!) */
                    double mx = cx[0] + (mu == 0 ? 0.5 : 0.0);
                    double my = cx[1] + (mu == 1 ? 0.5 : 0.0);
                    double mz = cx[2] + (mu == 2 ? 0.5 : 0.0);
                    if (mx > half) mx -= (double)L; if (mx < -half) mx += (double)L;
                    if (my > half) my -= (double)L; if (my < -half) my += (double)L;
                    if (mz > half) mz -= (double)L; if (mz < -half) mz += (double)L;
                    double rmid = sqrt(mx*mx + my*my + mz*mz);
                    if (rmid <= 5.0) enc_r5 += gp;
                    if (rmid <= 6.0) enc_r6 += gp;
                    if (rmid <= 7.0) enc_r7 += gp;
                    if (rmid <= 8.0) enc_r8 += gp;
                }
            }
        }
    }
    double H0 = eps_coup * (E2 + E4 + E0);
    double HK4 = H0 + eps_coup * dE_k4;
    double euler_phys_exact = eps_coup * (E2 + 2.0 * E0);
    double euler_k4_exact = eps_coup * (E2 + 2.0 * E0 + E4 + dE_k4);
    double inv_g = (fabs(gsum_phys) > 1e-30) ? (1.0 / gsum_phys) : 0.0;

    diag_out[0] = H0;
    diag_out[1] = HK4;
    diag_out[2] = Kg_phys;
    diag_out[3] = Kg_k4;
    diag_out[4] = fabs(Kg_phys - euler_phys_exact) / fmax(fabs(H0), 1e-30);
    diag_out[5] = fabs(Kg_k4 - euler_k4_exact) / fmax(fabs(HK4), 1e-30);
    diag_out[6] = enc_r5 * inv_g;
    diag_out[7] = enc_r6 * inv_g;
    diag_out[8] = enc_r7 * inv_g;
    diag_out[9] = enc_r8 * inv_g;
    diag_out[10] = eps_coup * E2;
    diag_out[11] = eps_coup * E4;
    diag_out[12] = eps_coup * E0;
    diag_out[13] = gsum_phys;
    diag_out[14] = Kg_phys / fmax(H0, 1e-30);
    diag_out[15] = Kg_k4 / fmax(HK4, 1e-30);

    free(s_site); free(e0_site); free(e4_site);
}

/* ============================================================================
 * 6. Microscopic Spin(3) Bilayer Helpers + Live Active Spin(3) on SU(2) Lattice
 *    + Matched 3-Arm Live Continuing-CLR Passage (G5)
 * ============================================================================ */
static inline void rodrigues_inplace(double s[3], double bx, double by, double bz, double dt) {
    double b2 = bx*bx + by*by + bz*bz;
    if (b2 < 1e-30) return;
    double bn = sqrt(b2), th = bn * dt;
    double inv = 1.0 / bn;
    double kx = bx * inv, ky = by * inv, kz = bz * inv;
    double ct = cos(th), st = sin(th);
    double dot = kx*s[0] + ky*s[1] + kz*s[2];
    double cx = ky*s[2] - kz*s[1], cy = kz*s[0] - kx*s[2], cz = kx*s[1] - ky*s[0];
    double x = s[0]*ct - cx*st + kx*dot*(1.0 - ct);
    double y = s[1]*ct - cy*st + ky*dot*(1.0 - ct);
    double z = s[2]*ct - cz*st + kz*dot*(1.0 - ct);
    double rn = 1.0 / sqrt(x*x + y*y + z*z);
    s[0] = x * rn; s[1] = y * rn; s[2] = z * rn;
}

static inline void rot_axis_inplace(double s[3], double w, int ax, double dt) {
    double th = w * dt;
    if (fabs(th) < 1e-18) return;
    double ct = cos(th), st = sin(th);
    if (ax == 0) {
        double y = ct*s[1] + st*s[2], z = -st*s[1] + ct*s[2];
        s[1] = y; s[2] = z;
    } else if (ax == 1) {
        double x = ct*s[0] - st*s[2], z = st*s[0] + ct*s[2];
        s[0] = x; s[2] = z;
    } else {
        double x = ct*s[0] + st*s[1], y = -st*s[0] + ct*s[1];
        s[0] = x; s[1] = y;
    }
}

static void bilayer_accum_g_and_E_live(
    int L, const double *K3, double K_eq, const double *SA, const double *SB,
    double J_par, double J_perp, double D_z, double *g3_add, double *E_out,
    double *E_grad_out, double *E_perp_out, double *E_aniso_out
) {
    const int N = L * L * L;
    const double invK = 1.0 / K_eq;
    double Eg = 0.0, Ep = 0.0, Ea = 0.0;
    double *psite = g3_add ? (double *)calloc((size_t)N, sizeof(double)) : NULL;

    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                int i = idx3(x,y,z,L,L);
                const double *a = &SA[3*i], *b = &SB[3*i];
                double sx = a[0]+b[0], sy = a[1]+b[1], sz = a[2]+b[2];
                double s2 = sx*sx + sy*sy + sz*sz;
                double si = (K3[i]+K3[idx3(xm,y,z,L,L)]+K3[N+i]+K3[N+idx3(x,ym,z,L,L)]+K3[2*N+i]+K3[2*N+idx3(x,y,zm,L,L)]) * (invK / 6.0);
                Ep += 0.5 * J_perp * si * s2;
                Ea += 0.5 * D_z * ((a[0]*a[0]+a[1]*a[1]) + (b[0]*b[0]+b[1]*b[1]));
                if (psite) psite[i] = 0.5 * J_perp * s2 * (invK / 6.0);
                int n3[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                for (int d = 0; d < 3; ++d) {
                    int j = n3[d];
                    const double *aj = &SA[3*j], *bj = &SB[3*j];
                    double dA = (a[0]-aj[0])*(a[0]-aj[0])+(a[1]-aj[1])*(a[1]-aj[1])+(a[2]-aj[2])*(a[2]-aj[2]);
                    double dB = (b[0]-bj[0])*(b[0]-bj[0])+(b[1]-bj[1])*(b[1]-bj[1])+(b[2]-bj[2])*(b[2]-bj[2]);
                    double e2 = 0.5 * J_par * (dA + dB);
                    Eg += (K3[d*N + i] * invK) * e2;
                    if (g3_add) g3_add[d*N + i] += e2 * invK;
                }
            }
        }
    }
    if (psite) {
        for (int x = 0; x < L; ++x) {
            int xp=(x+1==L)?0:x+1;
            for (int y = 0; y < L; ++y) {
                int yp=(y+1==L)?0:y+1;
                for (int z = 0; z < L; ++z) {
                    int zp=(z+1==L)?0:z+1;
                    int i = idx3(x,y,z,L,L);
                    g3_add[i]       += psite[i] + psite[idx3(xp,y,z,L,L)];
                    g3_add[N + i]   += psite[i] + psite[idx3(x,yp,z,L,L)];
                    g3_add[2*N + i] += psite[i] + psite[idx3(x,y,zp,L,L)];
                }
            }
        }
        free(psite);
    }
    if (E_out) *E_out = Eg + Ep + Ea;
    if (E_grad_out) *E_grad_out = Eg;
    if (E_perp_out) *E_perp_out = Ep;
    if (E_aniso_out) *E_aniso_out = Ea;
}

void eval_su2_bilayer_g_and_E(
    int L, const double *K3, double K_eq, const double *SA, const double *SB,
    double J_par, double J_perp, double D_z, double *g3_out, double *E_out
) {
    const int M3 = 3 * L * L * L;
    if (g3_out) memset(g3_out, 0, sizeof(double) * (size_t)M3);
    bilayer_accum_g_and_E_live(L, K3, K_eq, SA, SB, J_par, J_perp, D_z, g3_out, E_out, NULL, NULL, NULL);
}

static void bilayer_step_S2_box(
    int Nx, int Ny, int Nz, double *SA, double *SB,
    const double *Kx, const double *Ky, const double *Kz, const double *Ss,
    double J_par, double J_perp, double D_z, double h
) {
    const int N = Nx * Ny * Nz;
    const double h2 = 0.5 * h;
    if (D_z != 0.0) {
        for (int i = 0; i < N; ++i) {
            rot_axis_inplace(&SA[3*i], D_z * SA[3*i+2], 2, h2);
            rot_axis_inplace(&SB[3*i], D_z * SB[3*i+2], 2, h2);
        }
    }
    for (int ax = 0; ax < 3; ++ax)
        for (int x = 0; x < Nx; ++x) {
            int xm=(x==0)?Nx-1:x-1, xp=(x+1==Nx)?0:x+1;
            for (int y = 0; y < Ny; ++y) {
                int ym=(y==0)?Ny-1:y-1, yp=(y+1==Ny)?0:y+1;
                for (int z = 0; z < Nz; ++z) {
                    int zm=(z==0)?Nz-1:z-1, zp=(z+1==Nz)?0:z+1;
                    int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                    int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                    double wA = J_par*(Kx[i]*SA[3*ipx+ax]+Kx[imx]*SA[3*imx+ax]+Ky[i]*SA[3*ipy+ax]+Ky[imy]*SA[3*imy+ax]+Kz[i]*SA[3*ipz+ax]+Kz[imz]*SA[3*imz+ax]);
                    double wB = J_par*(Kx[i]*SB[3*ipx+ax]+Kx[imx]*SB[3*imx+ax]+Ky[i]*SB[3*ipy+ax]+Ky[imy]*SB[3*imy+ax]+Kz[i]*SB[3*ipz+ax]+Kz[imz]*SB[3*imz+ax]);
                    rot_axis_inplace(&SA[3*i], wA, ax, h2);
                    rot_axis_inplace(&SB[3*i], wB, ax, h2);
                }
            }
        }
    for (int i = 0; i < N; ++i) {
        double Pl = J_perp * Ss[i];
        double sx = SA[3*i]+SB[3*i], sy = SA[3*i+1]+SB[3*i+1], sz = SA[3*i+2]+SB[3*i+2];
        rodrigues_inplace(&SA[3*i], -Pl*sx, -Pl*sy, -Pl*sz, h);
        rodrigues_inplace(&SB[3*i], -Pl*sx, -Pl*sy, -Pl*sz, h);
    }
    for (int ax = 2; ax >= 0; --ax)
        for (int x = 0; x < Nx; ++x) {
            int xm=(x==0)?Nx-1:x-1, xp=(x+1==Nx)?0:x+1;
            for (int y = 0; y < Ny; ++y) {
                int ym=(y==0)?Ny-1:y-1, yp=(y+1==Ny)?0:y+1;
                for (int z = 0; z < Nz; ++z) {
                    int zm=(z==0)?Nz-1:z-1, zp=(z+1==Nz)?0:z+1;
                    int i=idx3(x,y,z,Ny,Nz), imx=idx3(xm,y,z,Ny,Nz), ipx=idx3(xp,y,z,Ny,Nz);
                    int imy=idx3(x,ym,z,Ny,Nz), ipy=idx3(x,yp,z,Ny,Nz), imz=idx3(x,y,zm,Ny,Nz), ipz=idx3(x,y,zp,Ny,Nz);
                    double wA = J_par*(Kx[i]*SA[3*ipx+ax]+Kx[imx]*SA[3*imx+ax]+Ky[i]*SA[3*ipy+ax]+Ky[imy]*SA[3*imy+ax]+Kz[i]*SA[3*ipz+ax]+Kz[imz]*SA[3*imz+ax]);
                    double wB = J_par*(Kx[i]*SB[3*ipx+ax]+Kx[imx]*SB[3*imx+ax]+Ky[i]*SB[3*ipy+ax]+Ky[imy]*SB[3*imy+ax]+Kz[i]*SB[3*ipz+ax]+Kz[imz]*SB[3*imz+ax]);
                    rot_axis_inplace(&SA[3*i], wA, ax, h2);
                    rot_axis_inplace(&SB[3*i], wB, ax, h2);
                }
            }
        }
    if (D_z != 0.0) {
        for (int i = 0; i < N; ++i) {
            rot_axis_inplace(&SA[3*i], D_z * SA[3*i+2], 2, h2);
            rot_axis_inplace(&SB[3*i], D_z * SB[3*i+2], 2, h2);
        }
    }
}

void step_su2_bilayer_uniform(
    int L, double *SA, double *SB, double J_par, double J_perp, double D_z, double dt, int n_steps
) {
    const int N = L * L * L;
    double *ones = (double *)malloc(sizeof(double) * (size_t)N);
    for (int i = 0; i < N; ++i) ones[i] = 1.0;
    for (int st = 0; st < n_steps; ++st)
        bilayer_step_S2_box(L, L, L, SA, SB, ones, ones, ones, ones, J_par, J_perp, D_z, dt);
    free(ones);
}

void run_su2_active_spin_chain(
    int L, double beta, double K_eq, double c_inf,
    double J_par, double J_perp, double D_z,
    const double *SA0, const double *SB0,
    int n_therm0, int n_epochs, int n_discard, int sweeps_per_ep, int n_or, double eta_dt,
    double dt_spin, int n_spin_sub, int fb_on,
    uint32_t k0, uint32_t k1, double *K_mean_xyz_d_out, double *diag_out /* length 14 */
) {
    const int N = L * L * L, M3 = 3 * N;
    const double invK = 1.0 / K_eq;
    double *q0 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *q1 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K3 = (double *)malloc(sizeof(double) * (size_t)M3);
    double *Kx = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ky = (double *)malloc(sizeof(double) * (size_t)N);
    double *Kz = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ss = (double *)malloc(sizeof(double) * (size_t)N);
    double *g3 = (double *)malloc(sizeof(double) * (size_t)M3);
    double *g_inst = (double *)malloc(sizeof(double) * (size_t)M3);
    double *dE = (double *)malloc(sizeof(double) * (size_t)M3);
    double *SA = (double *)malloc(sizeof(double) * 3 * (size_t)N);
    double *SB = (double *)malloc(sizeof(double) * 3 * (size_t)N);
    double *Kacc = (double *)calloc((size_t)M3, sizeof(double));
    memcpy(SA, SA0, sizeof(double) * 3 * (size_t)N);
    memcpy(SB, SB0, sizeof(double) * 3 * (size_t)N);
    for (int i = 0; i < N; ++i) { q0[4*i]=1.0; q0[4*i+1]=0.0; q0[4*i+2]=0.0; q0[4*i+3]=0.0; }
    for (int e = 0; e < M3; ++e) K3[e] = K_eq;

    slice_diag_t sd = {0, 0, 0, 0.0};
    uint32_t sw = 1u;
    double t0 = 2.0 * beta * K_eq;
    for (int s = 0; s < n_therm0; ++s) {
        for (int p = 0; p < 2; ++p)
            for (int x = 0; x < L; ++x) {
                int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                for (int y = 0; y < L; ++y) {
                    int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                    for (int z = 0; z < L; ++z) {
                        if (((x+y+z)&1)!=p) continue;
                        int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                        int si=idx3(x,y,z,L,L);
                        int n6[6]={idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                                   idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                        double h[4]={0,0,0,0};
                        for (int d=0;d<6;++d) for (int c=0;c<4;++c) h[c] += t0 * q0[4*n6[d]+c];
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h, &q0[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q0[4*si], &sd);
                    }
                }
            }
        sw++;
    }
    memcpy(q1, q0, sizeof(double) * 4 * (size_t)N);

    double min_K = K_eq, max_eul = 0.0, max_jmp = 0.0, max_nerr = 0.0, max_step_tail = 0.0;
    double sum_dK = 0.0, sum_Kg = 0.0, sum_E = 0.0;
    double dK_h1 = 0.0, dK_h2 = 0.0;
    int n_prod = n_epochs - n_discard, half_prod = n_prod / 2, cnt_h1 = 0, cnt_h2 = 0;
    double inv_sw = 1.0 / (double)sweeps_per_ep;

    for (int ep = 0; ep < n_epochs; ++ep) {
        for (int i = 0; i < N; ++i) { Kx[i] = K3[i]*invK; Ky[i] = K3[N+i]*invK; Kz[i] = K3[2*N+i]*invK; }
        for (int x = 0; x < L; ++x) {
            int xm=(x==0)?L-1:x-1;
            for (int y = 0; y < L; ++y) {
                int ym=(y==0)?L-1:y-1;
                for (int z = 0; z < L; ++z) {
                    int zm=(z==0)?L-1:z-1;
                    int i=idx3(x,y,z,L,L);
                    Ss[i] = (Kx[i]+Kx[idx3(xm,y,z,L,L)]+Ky[i]+Ky[idx3(x,ym,z,L,L)]+Kz[i]+Kz[idx3(x,y,zm,L,L)]) / 6.0;
                }
            }
        }
        memset(g3, 0, sizeof(double) * (size_t)M3);
        double E_ep = 0.0;
        for (int ss = 0; ss < n_spin_sub; ++ss) {
            bilayer_step_S2_box(L, L, L, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, dt_spin);
            double Esub = 0.0, Eg = 0.0, Ep = 0.0, Ea = 0.0;
            memset(g_inst, 0, sizeof(double) * (size_t)M3);
            bilayer_accum_g_and_E_live(L, K3, K_eq, SA, SB, J_par, J_perp, D_z, g_inst, &Esub, &Eg, &Ep, &Ea);
            for (int e = 0; e < M3; ++e) g3[e] += g_inst[e];
            E_ep += Esub;
            /* Exact algebraic Euler check: sum_e K_e g_e == Eg + Ep (since Eg and Ep are degree-1 homogeneous in K!) */
            if (ss == n_spin_sub - 1) {
                double Kg_alg = 0.0;
                for (int e = 0; e < M3; ++e) Kg_alg += K3[e] * g_inst[e];
                double eerr = fabs(Kg_alg - (Eg + Ep)) / fmax(fabs(Esub), 1e-30);
                if (eerr > max_eul) max_eul = eerr;
            }
        }
        double inv_sub = 1.0 / (double)n_spin_sub;
        for (int e = 0; e < M3; ++e) g3[e] *= inv_sub;
        E_ep *= inv_sub;

        double E_before = 0.0;
        memset(g_inst, 0, sizeof(double) * (size_t)M3);
        bilayer_accum_g_and_E_live(L, K3, K_eq, SA, SB, J_par, J_perp, D_z, g_inst, &E_before, NULL, NULL, NULL);

        memset(dE, 0, sizeof(double) * (size_t)M3);
        for (int ss = 0; ss < sweeps_per_ep; ++ss) {
            for (int p = 0; p < 2; ++p)
                for (int x = 0; x < L; ++x) {
                    int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                    for (int y = 0; y < L; ++y) {
                        int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                        for (int z = 0; z < L; ++z) {
                            if (((x+y+z)&1)!=p) continue;
                            int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                            int si=idx3(x,y,z,L,L);
                            int n6[6]={idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                                       idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                            double h0[4]={0,0,0,0}, h1[4]={0,0,0,0};
                            double ks[6]={2*beta*K3[si],2*beta*K3[n6[1]],2*beta*K3[N+si],
                                          2*beta*K3[N+n6[3]],2*beta*K3[2*N+si],2*beta*K3[2*N+n6[5]]};
                            for (int d=0;d<6;++d) for (int c=0;c<4;++c) {
                                h0[c] += t0 * q0[4*n6[d]+c];
                                h1[c] += ks[d] * q1[4*n6[d]+c];
                            }
                            double uy, uw, g4[4];
                            draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                            su2_slice_smooth_exact(h0, &q0[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q0[4*si], &sd);
                            su2_slice_smooth_exact(h1, &q1[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q1[4*si], &sd);
                        }
                    }
                }
            for (int ro = 0; ro < n_or; ++ro)
                for (int p = 0; p < 2; ++p)
                    for (int x = 0; x < L; ++x) {
                        int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                        for (int y = 0; y < L; ++y) {
                            int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                            for (int z = 0; z < L; ++z) {
                                if (((x+y+z)&1)!=p) continue;
                                int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                                int si=idx3(x,y,z,L,L);
                                int n6[6]={idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                                           idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                                double h0[4]={0,0,0,0}, h1[4]={0,0,0,0};
                                double ks[6]={K3[si],K3[n6[1]],K3[N+si],K3[N+n6[3]],K3[2*N+si],K3[2*N+n6[5]]};
                                for (int d=0;d<6;++d) for (int c=0;c<4;++c) {
                                    h0[c] += q0[4*n6[d]+c]; h1[c] += ks[d] * q1[4*n6[d]+c];
                                }
                                double n0=h0[0]*h0[0]+h0[1]*h0[1]+h0[2]*h0[2]+h0[3]*h0[3];
                                if (n0>1e-24){double *qs=&q0[4*si],sc=2*(qs[0]*h0[0]+qs[1]*h0[1]+qs[2]*h0[2]+qs[3]*h0[3])/n0;
                                    double qn=0; for(int c=0;c<4;++c){qs[c]=sc*h0[c]-qs[c]; qn+=qs[c]*qs[c];}
                                    double iv=1/sqrt(qn); for(int c=0;c<4;++c) qs[c]*=iv;}
                                double n1=h1[0]*h1[0]+h1[1]*h1[1]+h1[2]*h1[2]+h1[3]*h1[3];
                                if (n1>1e-24){double *qs=&q1[4*si],sc=2*(qs[0]*h1[0]+qs[1]*h1[1]+qs[2]*h1[2]+qs[3]*h1[3])/n1;
                                    double qn=0; for(int c=0;c<4;++c){qs[c]=sc*h1[c]-qs[c]; qn+=qs[c]*qs[c];}
                                    double iv=1/sqrt(qn); for(int c=0;c<4;++c) qs[c]*=iv;}
                            }
                        }
                    }
            sw++;
            for (int x = 0; x < L; ++x) {
                int xp=(x+1==L)?0:x+1;
                for (int y = 0; y < L; ++y) {
                    int yp=(y+1==L)?0:y+1;
                    for (int z = 0; z < L; ++z) {
                        int zp=(z+1==L)?0:z+1;
                        int i=idx3(x,y,z,L,L), n3[3]={idx3(xp,y,z,L,L),idx3(x,yp,z,L,L),idx3(x,y,zp,L,L)};
                        for (int d=0;d<3;++d) {
                            const double *a0=&q0[4*i], *b0=&q0[4*n3[d]], *a1=&q1[4*i], *b1=&q1[4*n3[d]];
                            dE[d*N+i] += (a1[0]*b1[0]+a1[1]*b1[1]+a1[2]*b1[2]+a1[3]*b1[3])
                                       - (a0[0]*b0[0]+a0[1]*b0[1]+a0[2]*b0[2]+a0[3]*b0[3]);
                        }
                    }
                }
            }
        }

        double lin_work = 0.0;
        for (int e = 0; e < M3; ++e) {
            double c_used = c_inf + dE[e] * inv_sw - (fb_on ? g3[e] : 0.0);
            double ke = K3[e];
            double dk = eta_dt * (c_used * bessel_R_su2(ke) - ke / 3.0);
            double kn = ke + dk;
            if (kn < 0.05) { dk = 0.05 - ke; kn = 0.05; }
            lin_work += g_inst[e] * dk;
            K3[e] = kn;
            if (kn < min_K) min_K = kn;
            if (ep >= n_discard && fabs(dk) > max_step_tail) max_step_tail = fabs(dk);
        }
        double E_after = 0.0;
        bilayer_accum_g_and_E_live(L, K3, K_eq, SA, SB, J_par, J_perp, D_z, NULL, &E_after, NULL, NULL, NULL);
        double jerr = fabs((E_after - E_before) - lin_work) / fmax(fabs(E_before), 1e-30);
        if (jerr > max_jmp) max_jmp = jerr;

        if (ep >= n_discard) {
            double dK_ep = 0.0, Kg_ep = 0.0;
            for (int e = 0; e < M3; ++e) {
                dK_ep += (K_eq - K3[e]);
                Kg_ep += K3[e] * g3[e];
                Kacc[e] += K3[e];
            }
            sum_dK += dK_ep; sum_Kg += Kg_ep; sum_E += E_ep;
            if (ep - n_discard < half_prod) { dK_h1 += dK_ep; cnt_h1++; }
            else { dK_h2 += dK_ep; cnt_h2++; }
        }
    }
    for (int i = 0; i < N; ++i) {
        double na = fabs(sqrt(SA[3*i]*SA[3*i]+SA[3*i+1]*SA[3*i+1]+SA[3*i+2]*SA[3*i+2]) - 1.0);
        double nb = fabs(sqrt(SB[3*i]*SB[3*i]+SB[3*i+1]*SB[3*i+1]+SB[3*i+2]*SB[3*i+2]) - 1.0);
        if (na > max_nerr) max_nerr = na;
        if (nb > max_nerr) max_nerr = nb;
    }
    if (K_mean_xyz_d_out) {
        for (int i = 0; i < N; ++i)
            for (int d = 0; d < 3; ++d) K_mean_xyz_d_out[3*i + d] = Kacc[d*N + i] / (double)n_prod;
    }
    diag_out[0] = sum_dK / (double)n_prod;
    diag_out[1] = sum_Kg / (double)n_prod;
    diag_out[2] = sum_E / (double)n_prod;
    diag_out[3] = max_eul;
    diag_out[4] = max_jmp;
    diag_out[5] = min_K;
    diag_out[6] = max_nerr;
    diag_out[7] = (cnt_h1 > 0) ? (dK_h1 / (double)cnt_h1) : diag_out[0];
    diag_out[8] = (cnt_h2 > 0) ? (dK_h2 / (double)cnt_h2) : diag_out[0];
    diag_out[9] = (double)sd.n_calls;
    diag_out[10] = (double)sd.n_bad_bracket;
    diag_out[11] = (double)sd.n_iter_cap;
    diag_out[12] = sd.max_root_err;
    diag_out[13] = max_step_tail;

    free(q0); free(q1); free(K3); free(Kx); free(Ky); free(Kz); free(Ss);
    free(g3); free(g_inst); free(dE); free(SA); free(SB); free(Kacc);
}

/* ============================================================================
 * 7. G5: Matched 3-Arm Live Continuing-CLR SU(2) Passage (Astra #5)
 *    Uses identical launch state, identical embed_K3_dirmajor, identical DT_BI,
 *    and identical observation window across:
 *      Arm A: live continuing-CLR SU(2) evolution (fb_probe=0),
 *      Arm B: exact replay of recorded K3_hist(t_m) sequence,
 *      Arm C: duration-weighted frozen average K3_avg of THAT SAME live history,
 *      Arm D: live continuing-CLR with probe feedback ON (fb_probe=1).
 * ============================================================================ */
static inline double radial_taper_su2(double r, double R_cut) {
    if (r >= R_cut) return 0.0;
    double r0 = R_cut - 2.0;
    if (r <= r0) return 1.0;
    return 0.5 * (1.0 + cos(M_PI * (r - r0) / 2.0));
}

static void embed_K3_dirmajor_su2(
    int L, int Nx, int Ny, int Nz, double K_eq, double R_cut,
    const double *K3_L, double *Kx, double *Ky, double *Kz, double *Ss
) {
    const int N = Nx * Ny * Nz, NL = L * L * L;
    for (int i = 0; i < N; ++i) { Kx[i] = 1.0; Ky[i] = 1.0; Kz[i] = 1.0; }
    int x0 = Nx / 2, y0 = Ny / 2, z0 = Nz / 2, half = L / 2;
    double invK = 1.0 / K_eq;
    for (int dx = -half; dx < half; ++dx) {
        int lx = (dx + L) % L, px = x0 + dx;
        for (int dy = -half; dy < half; ++dy) {
            int ly = (dy + L) % L, py = y0 + dy;
            for (int dz = -half; dz < half; ++dz) {
                int lz = (dz + L) % L, pz = z0 + dz;
                int iL = idx3(lx, ly, lz, L, L);
                int idx = idx3(px, py, pz, Ny, Nz);
                double wx = radial_taper_su2(sqrt((dx+0.5)*(dx+0.5) + dy*dy + dz*dz), R_cut);
                double wy = radial_taper_su2(sqrt(dx*dx + (dy+0.5)*(dy+0.5) + dz*dz), R_cut);
                double wz = radial_taper_su2(sqrt(dx*dx + dy*dy + (dz+0.5)*(dz+0.5)), R_cut);
                if (wx > 0.0) Kx[idx] += wx * (K3_L[iL] - K_eq) * invK;
                if (wy > 0.0) Ky[idx] += wy * (K3_L[NL + iL] - K_eq) * invK;
                if (wz > 0.0) Kz[idx] += wz * (K3_L[2*NL + iL] - K_eq) * invK;
            }
        }
    }
    for (int x = 0; x < Nx; ++x) {
        int xm = (x == 0) ? Nx - 1 : x - 1;
        for (int y = 0; y < Ny; ++y) {
            int ym = (y == 0) ? Ny - 1 : y - 1;
            for (int z = 0; z < Nz; ++z) {
                int zm = (z == 0) ? Nz - 1 : z - 1;
                int i = idx3(x,y,z,Ny,Nz);
                Ss[i] = (Kx[i]+Kx[idx3(xm,y,z,Ny,Nz)]+Ky[i]+Ky[idx3(x,ym,z,Ny,Nz)]+Kz[i]+Kz[idx3(x,y,zm,Ny,Nz)]) / 6.0;
            }
        }
    }
}

static double bilayer_box_energy(
    int Nx, int Ny, int Nz, const double *SA, const double *SB,
    const double *Kx, const double *Ky, const double *Kz, const double *Ss,
    double J_par, double J_perp, double D_z
) {
    double E = 0.0;
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 == Nx) ? 0 : x + 1;
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 == Ny) ? 0 : y + 1;
            for (int z = 0; z < Nz; ++z) {
                int zp = (z + 1 == Nz) ? 0 : z + 1;
                int i = idx3(x,y,z,Ny,Nz);
                const double *a = &SA[3*i], *b = &SB[3*i];
                double sx=a[0]+b[0], sy=a[1]+b[1], sz=a[2]+b[2];
                E += 0.5 * J_perp * Ss[i] * (sx*sx + sy*sy + sz*sz);
                E += 0.5 * D_z * ((a[0]*a[0]+a[1]*a[1]) + (b[0]*b[0]+b[1]*b[1]));
                int n3[3] = {idx3(xp,y,z,Ny,Nz), idx3(x,yp,z,Ny,Nz), idx3(x,y,zp,Ny,Nz)};
                const double ks[3] = {Kx[i], Ky[i], Kz[i]};
                for (int d = 0; d < 3; ++d) {
                    const double *aj = &SA[3*n3[d]], *bj = &SB[3*n3[d]];
                    double dA=(a[0]-aj[0])*(a[0]-aj[0])+(a[1]-aj[1])*(a[1]-aj[1])+(a[2]-aj[2])*(a[2]-aj[2]);
                    double dB=(b[0]-bj[0])*(b[0]-bj[0])+(b[1]-bj[1])*(b[1]-bj[1])+(b[2]-bj[2])*(b[2]-bj[2]);
                    E += 0.5 * J_par * ks[d] * (dA + dB);
                }
            }
        }
    }
    return E;
}

/* Measure Lambert momentum (Px, Py) on bilayer box via exact central difference / Fourier-free Darboux */
static void bilayer_box_momentum(
    int Nx, int Ny, int Nz, const double *SA, const double *SB, double *Px_out, double *Py_out
) {
    const int N = Nx * Ny * Nz;
    double *uA = (double *)malloc(sizeof(double) * (size_t)N);
    double *vA = (double *)malloc(sizeof(double) * (size_t)N);
    double *uB = (double *)malloc(sizeof(double) * (size_t)N);
    double *vB = (double *)malloc(sizeof(double) * (size_t)N);
    for (int i = 0; i < N; ++i) {
        const double *a = &SA[3*i], *b = &SB[3*i];
        double fA = sqrt(2.0 / (1.0 + a[2])), fB = sqrt(2.0 / (1.0 - b[2]));
        uA[i] = fA * a[0]; vA[i] = fA * a[1];
        uB[i] = fB * b[1]; vB[i] = fB * b[0];
    }
    /* Exact 4th-order periodic finite difference matches spectral momentum on smooth wavepackets */
    double Px = 0.0, Py = 0.0;
    for (int x = 0; x < Nx; ++x) {
        int xm2=(x+Nx-2)%Nx, xm1=(x+Nx-1)%Nx, xp1=(x+1)%Nx, xp2=(x+2)%Nx;
        for (int y = 0; y < Ny; ++y) {
            int ym2=(y+Ny-2)%Ny, ym1=(y+Ny-1)%Ny, yp1=(y+1)%Ny, yp2=(y+2)%Ny;
            for (int z = 0; z < Nz; ++z) {
                int i = idx3(x,y,z,Ny,Nz);
                double dvAx = (vA[idx3(xm2,y,z,Ny,Nz)] - 8.0*vA[idx3(xm1,y,z,Ny,Nz)] + 8.0*vA[idx3(xp1,y,z,Ny,Nz)] - vA[idx3(xp2,y,z,Ny,Nz)]) / 12.0;
                double dvBx = (vB[idx3(xm2,y,z,Ny,Nz)] - 8.0*vB[idx3(xm1,y,z,Ny,Nz)] + 8.0*vB[idx3(xp1,y,z,Ny,Nz)] - vB[idx3(xp2,y,z,Ny,Nz)]) / 12.0;
                double dvAy = (vA[idx3(x,ym2,z,Ny,Nz)] - 8.0*vA[idx3(x,ym1,z,Ny,Nz)] + 8.0*vA[idx3(x,yp1,z,Ny,Nz)] - vA[idx3(x,yp2,z,Ny,Nz)]) / 12.0;
                double dvBy = (vB[idx3(x,ym2,z,Ny,Nz)] - 8.0*vB[idx3(x,ym1,z,Ny,Nz)] + 8.0*vB[idx3(x,yp1,z,Ny,Nz)] - vB[idx3(x,yp2,z,Ny,Nz)]) / 12.0;
                Px += uA[i]*dvAx + uB[i]*dvBx;
                Py += uA[i]*dvAy + uB[i]*dvBy;
            }
        }
    }
    *Px_out = Px; *Py_out = Py;
    free(uA); free(vA); free(uB); free(vB);
}

static void su2_clr_one_epoch(
    int L, double beta, double K_eq, double c_inf, const double *g3_dm,
    int sweeps_per_ep, int n_or, double eta_dt, uint32_t *sw_io,
    uint32_t k0, uint32_t k1, double *q0, double *q1, double *K3, double *dE,
    slice_diag_t *sd, double *min_K_io, double *max_step_io
) {
    const int N = L * L * L, M3 = 3 * N;
    double t0 = 2.0 * beta * K_eq;
    double inv_sw = 1.0 / (double)sweeps_per_ep;
    memset(dE, 0, sizeof(double) * (size_t)M3);
    for (int ss = 0; ss < sweeps_per_ep; ++ss) {
        uint32_t sw = *sw_io;
        for (int p = 0; p < 2; ++p)
            for (int x = 0; x < L; ++x) {
                int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                for (int y = 0; y < L; ++y) {
                    int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                    for (int z = 0; z < L; ++z) {
                        if (((x+y+z)&1)!=p) continue;
                        int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                        int si=idx3(x,y,z,L,L);
                        int n6[6]={idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                                   idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                        double h0[4]={0,0,0,0}, h1[4]={0,0,0,0};
                        double ks[6]={2*beta*K3[si],2*beta*K3[n6[1]],2*beta*K3[N+si],
                                      2*beta*K3[N+n6[3]],2*beta*K3[2*N+si],2*beta*K3[2*N+n6[5]]};
                        for (int d=0;d<6;++d) for (int c=0;c<4;++c) {
                            h0[c] += t0 * q0[4*n6[d]+c]; h1[c] += ks[d] * q1[4*n6[d]+c];
                        }
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h0, &q0[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q0[4*si], sd);
                        su2_slice_smooth_exact(h1, &q1[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q1[4*si], sd);
                    }
                }
            }
        for (int ro = 0; ro < n_or; ++ro)
            for (int p = 0; p < 2; ++p)
                for (int x = 0; x < L; ++x) {
                    int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                    for (int y = 0; y < L; ++y) {
                        int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                        for (int z = 0; z < L; ++z) {
                            if (((x+y+z)&1)!=p) continue;
                            int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                            int si=idx3(x,y,z,L,L);
                            int n6[6]={idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                                       idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                            double h0[4]={0,0,0,0}, h1[4]={0,0,0,0};
                            double ks[6]={K3[si],K3[n6[1]],K3[N+si],K3[N+n6[3]],K3[2*N+si],K3[2*N+n6[5]]};
                            for (int d=0;d<6;++d) for (int c=0;c<4;++c) {
                                h0[c] += q0[4*n6[d]+c]; h1[c] += ks[d] * q1[4*n6[d]+c];
                            }
                            double n0=h0[0]*h0[0]+h0[1]*h0[1]+h0[2]*h0[2]+h0[3]*h0[3];
                            if (n0>1e-24){double *qs=&q0[4*si],sc=2*(qs[0]*h0[0]+qs[1]*h0[1]+qs[2]*h0[2]+qs[3]*h0[3])/n0;
                                double qn=0; for(int c=0;c<4;++c){qs[c]=sc*h0[c]-qs[c]; qn+=qs[c]*qs[c];}
                                double iv=1/sqrt(qn); for(int c=0;c<4;++c) qs[c]*=iv;}
                            double n1=h1[0]*h1[0]+h1[1]*h1[1]+h1[2]*h1[2]+h1[3]*h1[3];
                            if (n1>1e-24){double *qs=&q1[4*si],sc=2*(qs[0]*h1[0]+qs[1]*h1[1]+qs[2]*h1[2]+qs[3]*h1[3])/n1;
                                double qn=0; for(int c=0;c<4;++c){qs[c]=sc*h1[c]-qs[c]; qn+=qs[c]*qs[c];}
                                double iv=1/sqrt(qn); for(int c=0;c<4;++c) qs[c]*=iv;}
                        }
                    }
                }
        (*sw_io)++;
        for (int x = 0; x < L; ++x) {
            int xp=(x+1==L)?0:x+1;
            for (int y = 0; y < L; ++y) {
                int yp=(y+1==L)?0:y+1;
                for (int z = 0; z < L; ++z) {
                    int zp=(z+1==L)?0:z+1;
                    int i=idx3(x,y,z,L,L), n3[3]={idx3(xp,y,z,L,L),idx3(x,yp,z,L,L),idx3(x,y,zp,L,L)};
                    for (int d=0;d<3;++d) {
                        const double *a0=&q0[4*i], *b0=&q0[4*n3[d]], *a1=&q1[4*i], *b1=&q1[4*n3[d]];
                        dE[d*N+i] += (a1[0]*b1[0]+a1[1]*b1[1]+a1[2]*b1[2]+a1[3]*b1[3])
                                   - (a0[0]*b0[0]+a0[1]*b0[1]+a0[2]*b0[2]+a0[3]*b0[3]);
                    }
                }
            }
        }
    }
    for (int e = 0; e < M3; ++e) {
        double c_used = c_inf + dE[e] * inv_sw - (g3_dm ? g3_dm[e] : 0.0);
        double ke = K3[e];
        double dk = eta_dt * (c_used * bessel_R_su2(ke) - ke / 3.0);
        double kn = ke + dk;
        if (kn < 0.05) { dk = 0.05 - ke; kn = 0.05; }
        K3[e] = kn;
        if (kn < *min_K_io) *min_K_io = kn;
        if (fabs(dk) > *max_step_io) *max_step_io = fabs(dk);
    }
}

/* Accumulate probe feedback g_probe onto the central L^3 sub-box (for Arm D diagnostic) */
static void accum_probe_feedback_to_L(
    int L, int Nx, int Ny, int Nz, double K_eq, double R_cut,
    const double *SA, const double *SB, double J_par, double J_perp,
    double *g_out_L
) {
    const int NL = L * L * L;
    int x0 = Nx / 2, y0 = Ny / 2, z0 = Nz / 2, half = L / 2;
    double invK = 1.0 / K_eq;
    memset(g_out_L, 0, sizeof(double) * (size_t)(3 * NL));
    double *psite = (double *)calloc((size_t)(Nx * Ny * Nz), sizeof(double));
    for (int dx = -half - 1; dx <= half; ++dx)
        for (int dy = -half - 1; dy <= half; ++dy)
            for (int dz = -half - 1; dz <= half; ++dz) {
                int px = (x0 + dx + Nx) % Nx, py = (y0 + dy + Ny) % Ny, pz = (z0 + dz + Nz) % Nz;
                int idx = idx3(px, py, pz, Ny, Nz);
                const double *a = &SA[3*idx], *b = &SB[3*idx];
                double sx=a[0]+b[0], sy=a[1]+b[1], sz=a[2]+b[2];
                psite[idx] = 0.5 * J_perp * (sx*sx + sy*sy + sz*sz) * (invK / 6.0);
            }
    for (int dx = -half; dx < half; ++dx) {
        int lx = (dx + L) % L, px = x0 + dx;
        for (int dy = -half; dy < half; ++dy) {
            int ly = (dy + L) % L, py = y0 + dy;
            for (int dz = -half; dz < half; ++dz) {
                int lz = (dz + L) % L, pz = z0 + dz;
                int iL = idx3(lx, ly, lz, L, L);
                int idx = idx3(px, py, pz, Ny, Nz);
                const double *a = &SA[3*idx], *b = &SB[3*idx];
                int n3[3] = {idx3(px+1,py,pz,Ny,Nz), idx3(px,py+1,pz,Ny,Nz), idx3(px,py,pz+1,Ny,Nz)};
                double w3[3] = {
                    radial_taper_su2(sqrt((dx+0.5)*(dx+0.5)+dy*dy+dz*dz), R_cut),
                    radial_taper_su2(sqrt(dx*dx+(dy+0.5)*(dy+0.5)+dz*dz), R_cut),
                    radial_taper_su2(sqrt(dx*dx+dy*dy+(dz+0.5)*(dz+0.5)), R_cut)
                };
                for (int d = 0; d < 3; ++d) {
                    if (w3[d] <= 0.0) continue;
                    const double *aj = &SA[3*n3[d]], *bj = &SB[3*n3[d]];
                    double dA=(a[0]-aj[0])*(a[0]-aj[0])+(a[1]-aj[1])*(a[1]-aj[1])+(a[2]-aj[2])*(a[2]-aj[2]);
                    double dB=(b[0]-bj[0])*(b[0]-bj[0])+(b[1]-bj[1])*(b[1]-bj[1])+(b[2]-bj[2])*(b[2]-bj[2]);
                    g_out_L[d*NL + iL] = w3[d] * (0.5 * J_par * (dA + dB) * invK + psite[idx] + psite[n3[d]]);
                }
            }
        }
    }
    free(psite);
}

void run_su2_live_passage_3arm(
    int L, int Nx, int Ny, int Nz,
    double beta, double K_eq, double c_inf, const double *g_star_L, double R_cut,
    const double *SA0, const double *SB0,
    double J_par, double J_perp, double D_z,
    double dt, int n_steps, int clr_stride, int n_pre_eq, int sweeps_per_ep, int n_or, double eta_dt,
    uint32_t k0, uint32_t k1, double *diag_out /* length 24 */
) {
    const int N = Nx * Ny * Nz, NL = L * L * L, M3L = 3 * NL;
    const int n_int = (n_steps + clr_stride - 1) / clr_stride;

    double *q0 = (double *)malloc(sizeof(double) * 4 * (size_t)NL);
    double *q1 = (double *)malloc(sizeof(double) * 4 * (size_t)NL);
    double *K3 = (double *)malloc(sizeof(double) * (size_t)M3L);
    double *dE = (double *)malloc(sizeof(double) * (size_t)M3L);
    for (int i = 0; i < NL; ++i) { q0[4*i]=1; q0[4*i+1]=0; q0[4*i+2]=0; q0[4*i+3]=0; }
    for (int e = 0; e < M3L; ++e) K3[e] = K_eq;

    slice_diag_t sd = {0, 0, 0, 0.0};
    uint32_t sw = 1u;
    double min_K = K_eq, max_step = 0.0;
    /* Thermalize q0 and equilibrate live SU(2) point-star bowl */
    double t0 = 2.0 * beta * K_eq;
    for (int s = 0; s < 80; ++s) {
        for (int p = 0; p < 2; ++p)
            for (int x = 0; x < L; ++x) {
                int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                for (int y = 0; y < L; ++y) {
                    int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                    for (int z = 0; z < L; ++z) {
                        if (((x+y+z)&1)!=p) continue;
                        int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                        int si=idx3(x,y,z,L,L);
                        int n6[6]={idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                                   idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                        double h[4]={0,0,0,0};
                        for (int d=0;d<6;++d) for (int c=0;c<4;++c) h[c] += t0 * q0[4*n6[d]+c];
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h, &q0[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)p, k0, k1, &q0[4*si], &sd);
                    }
                }
            }
        sw++;
    }
    memcpy(q1, q0, sizeof(double) * 4 * (size_t)NL);
    for (int ep = 0; ep < n_pre_eq; ++ep) {
        su2_clr_one_epoch(L, beta, K_eq, c_inf, g_star_L, sweeps_per_ep, n_or, eta_dt,
                          &sw, k0, k1, q0, q1, K3, dE, &sd, &min_K, &max_step);
    }
    /* Save equilibrated snapshot so Arm D (fb_probe=1) starts from IDENTICAL state! */
    double *q0_init = (double *)malloc(sizeof(double) * 4 * (size_t)NL);
    double *q1_init = (double *)malloc(sizeof(double) * 4 * (size_t)NL);
    double *K3_init = (double *)malloc(sizeof(double) * (size_t)M3L);
    memcpy(q0_init, q0, sizeof(double) * 4 * (size_t)NL);
    memcpy(q1_init, q1, sizeof(double) * 4 * (size_t)NL);
    memcpy(K3_init, K3, sizeof(double) * (size_t)M3L);
    uint32_t sw_init = sw;

    /* Record history K3_hist[n_int * M3L] and duration-weighted average K3_avg[M3L] during Arm A */
    double *K3_hist = (double *)malloc(sizeof(double) * (size_t)n_int * (size_t)M3L);
    double *K3_avg = (double *)calloc((size_t)M3L, sizeof(double));
    double *SA = (double *)malloc(sizeof(double) * 3 * (size_t)N);
    double *SB = (double *)malloc(sizeof(double) * 3 * (size_t)N);
    double *Kx = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ky = (double *)malloc(sizeof(double) * (size_t)N);
    double *Kz = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ss = (double *)malloc(sizeof(double) * (size_t)N);

    double Px0 = 0.0, Py0 = 0.0;
    bilayer_box_momentum(Nx, Ny, Nz, SA0, SB0, &Px0, &Py0);

    /* ---- ARM A: Live continuing-CLR (fb_probe = 0) ---- */
    memcpy(SA, SA0, sizeof(double) * 3 * (size_t)N);
    memcpy(SB, SB0, sizeof(double) * 3 * (size_t)N);
    min_K = K_eq; max_step = 0.0;
    double W_signed_A = 0.0, W_abs_A = 0.0, max_dH_step_A = 0.0;
    embed_K3_dirmajor_su2(L, Nx, Ny, Nz, K_eq, R_cut, K3, Kx, Ky, Kz, Ss);
    double H0_A = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z);
    for (int iv = 0; iv < n_int; ++iv) {
        int st0 = iv * clr_stride;
        int st1 = (st0 + clr_stride < n_steps) ? (st0 + clr_stride) : n_steps;
        int len = st1 - st0;
        memcpy(&K3_hist[(size_t)iv * (size_t)M3L], K3, sizeof(double) * (size_t)M3L);
        double w_iv = (double)len / (double)n_steps;
        for (int e = 0; e < M3L; ++e) K3_avg[e] += w_iv * K3[e];
        double E_start = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z);
        for (int st = st0; st < st1; ++st)
            bilayer_step_S2_box(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, dt);
        double E_before = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z);
        double dHs = fabs(E_before - E_start) / fmax(fabs(H0_A), 1e-30);
        if (dHs > max_dH_step_A) max_dH_step_A = dHs;
        if (iv + 1 < n_int) {
            su2_clr_one_epoch(L, beta, K_eq, c_inf, g_star_L, sweeps_per_ep, n_or, eta_dt,
                              &sw, k0, k1, q0, q1, K3, dE, &sd, &min_K, &max_step);
            embed_K3_dirmajor_su2(L, Nx, Ny, Nz, K_eq, R_cut, K3, Kx, Ky, Kz, Ss);
            double E_after = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z);
            W_signed_A += (E_after - E_before);
            W_abs_A += fabs(E_after - E_before);
        }
    }
    double PxA = 0.0, PyA = 0.0, max_nerr_A = 0.0;
    bilayer_box_momentum(Nx, Ny, Nz, SA, SB, &PxA, &PyA);
    for (int i = 0; i < N; ++i) {
        double na = fabs(sqrt(SA[3*i]*SA[3*i]+SA[3*i+1]*SA[3*i+1]+SA[3*i+2]*SA[3*i+2]) - 1.0);
        double nb = fabs(sqrt(SB[3*i]*SB[3*i]+SB[3*i+1]*SB[3*i+1]+SB[3*i+2]*SB[3*i+2]) - 1.0);
        if (na > max_nerr_A) max_nerr_A = na;
        if (nb > max_nerr_A) max_nerr_A = nb;
    }
    double defl_A = -(PyA - Py0) / Px0;

    /* ---- ARM B: Exact replay of recorded K3_hist(t_m) ---- */
    memcpy(SA, SA0, sizeof(double) * 3 * (size_t)N);
    memcpy(SB, SB0, sizeof(double) * 3 * (size_t)N);
    for (int iv = 0; iv < n_int; ++iv) {
        int st0 = iv * clr_stride;
        int st1 = (st0 + clr_stride < n_steps) ? (st0 + clr_stride) : n_steps;
        embed_K3_dirmajor_su2(L, Nx, Ny, Nz, K_eq, R_cut, &K3_hist[(size_t)iv * (size_t)M3L], Kx, Ky, Kz, Ss);
        for (int st = st0; st < st1; ++st)
            bilayer_step_S2_box(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, dt);
    }
    double PxB = 0.0, PyB = 0.0;
    bilayer_box_momentum(Nx, Ny, Nz, SA, SB, &PxB, &PyB);
    double defl_B = -(PyB - Py0) / Px0;

    /* ---- ARM C: Frozen duration-weighted time-average K3_avg of THAT SAME live history ---- */
    memcpy(SA, SA0, sizeof(double) * 3 * (size_t)N);
    memcpy(SB, SB0, sizeof(double) * 3 * (size_t)N);
    embed_K3_dirmajor_su2(L, Nx, Ny, Nz, K_eq, R_cut, K3_avg, Kx, Ky, Kz, Ss);
    double H0_C = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z);
    for (int st = 0; st < n_steps; ++st)
        bilayer_step_S2_box(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, dt);
    double He_C = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z);
    double PxC = 0.0, PyC = 0.0;
    bilayer_box_momentum(Nx, Ny, Nz, SA, SB, &PxC, &PyC);
    double defl_C = -(PyC - Py0) / Px0;

    /* ---- ARM D: Probe-feedback-ON diagnostic twin (fb_probe = 1) ---- */
    memcpy(q0, q0_init, sizeof(double) * 4 * (size_t)NL);
    memcpy(q1, q1_init, sizeof(double) * 4 * (size_t)NL);
    memcpy(K3, K3_init, sizeof(double) * (size_t)M3L);
    sw = sw_init;
    memcpy(SA, SA0, sizeof(double) * 3 * (size_t)N);
    memcpy(SB, SB0, sizeof(double) * 3 * (size_t)N);
    double *g_tot_L = (double *)malloc(sizeof(double) * (size_t)M3L);
    double *g_prb_L = (double *)malloc(sizeof(double) * (size_t)M3L);
    double *K3_old = (double *)malloc(sizeof(double) * (size_t)M3L);
    double min_K_D = K_eq, max_step_D = 0.0, max_jerr_D = 0.0;
    embed_K3_dirmajor_su2(L, Nx, Ny, Nz, K_eq, R_cut, K3, Kx, Ky, Kz, Ss);
    for (int iv = 0; iv < n_int; ++iv) {
        int st0 = iv * clr_stride;
        int st1 = (st0 + clr_stride < n_steps) ? (st0 + clr_stride) : n_steps;
        for (int st = st0; st < st1; ++st)
            bilayer_step_S2_box(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z, dt);
        if (iv + 1 < n_int) {
            accum_probe_feedback_to_L(L, Nx, Ny, Nz, K_eq, R_cut, SA, SB, J_par, J_perp, g_prb_L);
            for (int e = 0; e < M3L; ++e) g_tot_L[e] = g_star_L[e] + g_prb_L[e];
            double E_before = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z);
            memcpy(K3_old, K3, sizeof(double) * (size_t)M3L);
            su2_clr_one_epoch(L, beta, K_eq, c_inf, g_tot_L, sweeps_per_ep, n_or, eta_dt,
                              &sw, k0, k1, q0, q1, K3, dE, &sd, &min_K_D, &max_step_D);
            double lin_w = 0.0;
            for (int e = 0; e < M3L; ++e) lin_w += g_prb_L[e] * (K3[e] - K3_old[e]);
            embed_K3_dirmajor_su2(L, Nx, Ny, Nz, K_eq, R_cut, K3, Kx, Ky, Kz, Ss);
            double E_after = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, D_z);
            double jerr = fabs((E_after - E_before) - lin_w) / fmax(fabs(E_before), 1e-30);
            if (jerr > max_jerr_D) max_jerr_D = jerr;
        }
    }
    double PxD = 0.0, PyD = 0.0;
    bilayer_box_momentum(Nx, Ny, Nz, SA, SB, &PxD, &PyD);
    double defl_D = -(PyD - Py0) / Px0;

    diag_out[0] = defl_A;
    diag_out[1] = defl_B;
    diag_out[2] = defl_C;
    diag_out[3] = defl_D;
    diag_out[4] = fabs(defl_B - defl_A) / fmax(fabs(defl_A), 1e-30);
    diag_out[5] = fabs(defl_A - defl_C) / fmax(fabs(defl_C), 1e-30);
    diag_out[6] = fabs(defl_D - defl_A) / fmax(fabs(defl_A), 1e-30);
    diag_out[7] = W_signed_A / fmax(fabs(H0_A), 1e-30);
    diag_out[8] = W_abs_A / fmax(fabs(H0_A), 1e-30);
    diag_out[9] = max_dH_step_A;
    diag_out[10] = fabs(He_C - H0_C) / fmax(fabs(H0_C), 1e-30);
    diag_out[11] = min_K;
    diag_out[12] = max_step;
    diag_out[13] = max_nerr_A;
    diag_out[14] = max_jerr_D;
    diag_out[15] = min_K_D;
    diag_out[16] = (double)sd.n_bad_bracket;
    diag_out[17] = sd.max_root_err;
    diag_out[18] = Px0;
    diag_out[19] = H0_A;
    diag_out[20] = (double)sd.n_iter_cap;
    diag_out[21] = (double)sd.n_calls;
    diag_out[22] = 0.0; diag_out[23] = 0.0;

    free(q0); free(q1); free(K3); free(dE); free(q0_init); free(q1_init); free(K3_init);
    free(K3_hist); free(K3_avg); free(SA); free(SB); free(Kx); free(Ky); free(Kz); free(Ss);
    free(g_tot_L); free(g_prb_L); free(K3_old);
}

/* ============================================================================
 * 8. Pillar IV (H7, H8): Conservative Spin(3) + Calibrated SU(2) Nonlinear Bessel
 *    U_CLR^{SU(2)}(K) Rodrigues-Yoshida-4 Momentum Closure (ZERO U(1) potential!)
 * ============================================================================ */
static void uclr_su2_grad_and_E(
    int L, double K_eq, double c_inf, double g_b, double g_s, double k_s,
    const double *K3, double *s_buf, double *lap_buf, double *gU_out, double *U_out, int eval_Uloc
) {
    const int N = L * L * L;
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1;
                int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), imy=idx3(x,ym,z,L,L), imz=idx3(x,y,zm,L,L);
                double sm = (K3[i]-K_eq) + (K3[imx]-K_eq)
                          + (K3[N+i]-K_eq) + (K3[N+imy]-K_eq)
                          + (K3[2*N+i]-K_eq) + (K3[2*N+imz]-K_eq);
                s_buf[i] = sm * (1.0 / 6.0);
            }
        }
    }
    double U_grad = 0.0, U_s2 = 0.0;
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                int i=idx3(x,y,z,L,L);
                double si = s_buf[i];
                double sxp = s_buf[idx3(xp,y,z,L,L)], sxm = s_buf[idx3(xm,y,z,L,L)];
                double syp = s_buf[idx3(x,yp,z,L,L)], sym = s_buf[idx3(x,ym,z,L,L)];
                double szp = s_buf[idx3(x,y,zp,L,L)], szm = s_buf[idx3(x,y,zm,L,L)];
                lap_buf[i] = 6.0*si - (sxp + sxm + syp + sym + szp + szm);
                if (U_out) {
                    U_s2 += si * si;
                    double dx = sxp - si, dy = syp - si, dz = szp - si;
                    U_grad += dx*dx + dy*dy + dz*dz;
                }
            }
        }
    }
    double U_loc_tot = 0.0, U_b2 = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zp=(z+1==L)?0:z+1;
                int i=idx3(x,y,z,L,L);
                int nbs[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                double c_i = -0.5 * g_s * s_buf[i] + 0.5 * k_s * lap_buf[i];
                for (int d = 0; d < 3; ++d) {
                    int e = d * N + i;
                    double ke = K3[e], dk = ke - K_eq;
                    int j = nbs[d];
                    double c_j = -0.5 * g_s * s_buf[j] + 0.5 * k_s * lap_buf[j];
                    if (gU_out) gU_out[e] = (bessel_F_su2(ke) - c_inf) - g_b * dk + c_i + c_j;
                    if (U_out) {
                        U_b2 += dk * dk;
                        if (eval_Uloc) U_loc_tot += bessel_U_loc_su2(ke, K_eq, c_inf);
                    }
                }
            }
        }
    }
    if (U_out) *U_out = U_loc_tot - 0.5 * g_b * U_b2 - 1.5 * g_s * U_s2 + 1.5 * k_s * U_grad;
}

void eval_su2_uclr_grad(
    int L, double K_eq, double c_inf, double g_b, double g_s, double k_s,
    const double *K3, double *U_out, double *gU_out
) {
    const int N = L * L * L;
    double *s_buf = (double *)malloc(sizeof(double) * (size_t)N);
    double *lap_buf = (double *)malloc(sizeof(double) * (size_t)N);
    uclr_su2_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, gU_out, U_out, 1);
    free(s_buf); free(lap_buf);
}

static void build_spec_D_mat_su2(int L, double *D) {
    const int half = L / 2;
    const double scale = 2.0 * M_PI / (double)L;
    for (int i = 0; i < L; ++i)
        for (int j = 0; j < L; ++j) {
            int d = (i - j + L) % L;
            double s = 0.0;
            for (int m = 1; m < half; ++m) {
                double km = scale * (double)m;
                s += km * sin(km * (double)d);
            }
            D[i * L + j] = -(2.0 / (double)L) * s;
        }
}

static void apply_D_axis1_su2(int L, const double *D, const double *in, double *out) {
    for (int x = 0; x < L; ++x)
        for (int z = 0; z < L; ++z)
            for (int y = 0; y < L; ++y) {
                double acc = 0.0;
                const double *row = &D[y * L];
                for (int yp = 0; yp < L; ++yp) acc += row[yp] * in[(x * L + yp) * L + z];
                out[(x * L + y) * L + z] = acc;
            }
}

static void bilayer_lambert_uv_su2(int N, const double *SA, const double *SB,
                                   double *uA, double *vA, double *uB, double *vB,
                                   double *min_pA_out, double *min_pB_out) {
    double mpA = 2.0, mpB = 2.0;
    for (int i = 0; i < N; ++i) {
        const double *a = &SA[3*i], *b = &SB[3*i];
        double pA = 1.0 + a[2], pB = 1.0 - b[2];
        if (pA < mpA) mpA = pA;
        if (pB < mpB) mpB = pB;
        double fA = sqrt(2.0 / pA), fB = sqrt(2.0 / pB);
        uA[i] = fA * a[0]; vA[i] = fA * a[1];
        uB[i] = fB * b[1]; vB[i] = fB * b[0];
    }
    *min_pA_out = mpA; *min_pB_out = mpB;
}

static void bilayer_site_Sdot_su2(
    int x, int y, int z, int L, const double *SA, const double *SB,
    const double *Kx, const double *Ky, const double *Kz, const double *Ss,
    double J_par, double J_perp, double D_z, double dA[3], double dB[3]
) {
    int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
    int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
    int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
    int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), ipx=idx3(xp,y,z,L,L);
    int imy=idx3(x,ym,z,L,L), ipy=idx3(x,yp,z,L,L), imz=idx3(x,y,zm,L,L), ipz=idx3(x,y,zp,L,L);
    const double *a = &SA[3*i], *b = &SB[3*i];
    double Pl = J_perp * Ss[i];
    double BA[3], BB[3];
    for (int c = 0; c < 3; ++c) {
        double hA = J_par*(Kx[i]*SA[3*ipx+c]+Kx[imx]*SA[3*imx+c]+Ky[i]*SA[3*ipy+c]+Ky[imy]*SA[3*imy+c]+Kz[i]*SA[3*ipz+c]+Kz[imz]*SA[3*imz+c]);
        double hB = J_par*(Kx[i]*SB[3*ipx+c]+Kx[imx]*SB[3*imx+c]+Ky[i]*SB[3*ipy+c]+Ky[imy]*SB[3*imy+c]+Kz[i]*SB[3*ipz+c]+Kz[imz]*SB[3*imz+c]);
        BA[c] = hA - Pl * b[c] + ((c == 2) ? D_z * a[2] : 0.0);
        BB[c] = hB - Pl * a[c] + ((c == 2) ? D_z * b[2] : 0.0);
    }
    dA[0] = a[1]*BA[2] - a[2]*BA[1]; dA[1] = a[2]*BA[0] - a[0]*BA[2]; dA[2] = a[0]*BA[1] - a[1]*BA[0];
    dB[0] = b[1]*BB[2] - b[2]*BB[1]; dB[1] = b[2]*BB[0] - b[0]*BB[2]; dB[2] = b[0]*BB[1] - b[1]*BB[0];
}

void eval_su2_closed_Pdot_residual(
    int L, int n_flav, double K_eq, double c_inf, double g_b, double g_s, double k_s, double m_K,
    double J_par, double J_perp, const double *D_z_flav,
    const double *SA, const double *SB, const double *K3, const double *Pi3,
    double *P_tot_out, double *Pdot_spin_out, double *Pdot_bond_out, double *Pdot_tot_out
) {
    const int N = L * L * L, M3 = 3 * N;
    const double invK = 1.0 / K_eq;
    double *Dy = (double *)malloc(sizeof(double) * (size_t)(L * L));
    build_spec_D_mat_su2(L, Dy);
    double *Kx=(double*)malloc(sizeof(double)*(size_t)N), *Ky=(double*)malloc(sizeof(double)*(size_t)N);
    double *Kz=(double*)malloc(sizeof(double)*(size_t)N), *Ss=(double*)malloc(sizeof(double)*(size_t)N);
    double *s_buf=(double*)malloc(sizeof(double)*(size_t)N), *lap_buf=(double*)malloc(sizeof(double)*(size_t)N);
    double *gK=(double*)malloc(sizeof(double)*(size_t)M3);
    double *uA=(double*)malloc(sizeof(double)*(size_t)N), *vA=(double*)malloc(sizeof(double)*(size_t)N);
    double *uB=(double*)malloc(sizeof(double)*(size_t)N), *vB=(double*)malloc(sizeof(double)*(size_t)N);
    double *duA=(double*)malloc(sizeof(double)*(size_t)N), *dvA=(double*)malloc(sizeof(double)*(size_t)N);
    double *duB=(double*)malloc(sizeof(double)*(size_t)N), *dvB=(double*)malloc(sizeof(double)*(size_t)N);
    double *tmp=(double*)malloc(sizeof(double)*(size_t)N), *dK_t=(double*)malloc(sizeof(double)*(size_t)N);

    for (int i = 0; i < N; ++i) { Kx[i]=K3[i]*invK; Ky[i]=K3[N+i]*invK; Kz[i]=K3[2*N+i]*invK; }
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1;
                int i=idx3(x,y,z,L,L);
                Ss[i]=(Kx[i]+Kx[idx3(xm,y,z,L,L)]+Ky[i]+Ky[idx3(x,ym,z,L,L)]+Kz[i]+Kz[idx3(x,y,zm,L,L)])/6.0;
            }
        }
    }
    uclr_su2_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, gK, NULL, 0);
    double P_spin = 0.0, Pdot_spin = 0.0;
    for (int fl = 0; fl < n_flav; ++fl) {
        const double *sa = &SA[fl*3*N], *sb = &SB[fl*3*N];
        bilayer_accum_g_and_E_live(L, K3, K_eq, sa, sb, J_par, J_perp, D_z_flav[fl], gK, NULL, NULL, NULL, NULL);
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = 0; z < L; ++z) {
                    int i = idx3(x,y,z,L,L);
                    double dA[3], dB[3];
                    bilayer_site_Sdot_su2(x, y, z, L, sa, sb, Kx, Ky, Kz, Ss, J_par, J_perp, D_z_flav[fl], dA, dB);
                    const double *a=&sa[3*i], *b=&sb[3*i];
                    double pA = 1.0 + a[2], fA = sqrt(2.0 / pA), dfA = -0.5 * fA * dA[2] / pA;
                    uA[i] = fA * a[0]; vA[i] = fA * a[1];
                    duA[i] = fA * dA[0] + dfA * a[0]; dvA[i] = fA * dA[1] + dfA * a[1];
                    double pB = 1.0 - b[2], fB = sqrt(2.0 / pB), dfB = +0.5 * fB * dB[2] / pB;
                    uB[i] = fB * b[1]; vB[i] = fB * b[0];
                    duB[i] = fB * dB[1] + dfB * b[1]; dvB[i] = fB * dB[0] + dfB * b[0];
                }
        apply_D_axis1_su2(L, Dy, vA, tmp);
        for (int i = 0; i < N; ++i) { P_spin += uA[i]*tmp[i]; Pdot_spin += duA[i]*tmp[i]; }
        apply_D_axis1_su2(L, Dy, dvA, tmp);
        for (int i = 0; i < N; ++i) Pdot_spin += uA[i]*tmp[i];
        apply_D_axis1_su2(L, Dy, vB, tmp);
        for (int i = 0; i < N; ++i) { P_spin += uB[i]*tmp[i]; Pdot_spin += duB[i]*tmp[i]; }
        apply_D_axis1_su2(L, Dy, dvB, tmp);
        for (int i = 0; i < N; ++i) Pdot_spin += uB[i]*tmp[i];
    }
    double P_bond = 0.0, Pdot_bond = 0.0;
    for (int d = 0; d < 3; ++d) {
        for (int i = 0; i < N; ++i) dK_t[i] = K3[d*N + i] - K_eq;
        apply_D_axis1_su2(L, Dy, dK_t, tmp);
        for (int i = 0; i < N; ++i) {
            P_bond    -= Pi3[d*N + i] * tmp[i];
            Pdot_bond += gK[d*N + i]  * tmp[i];
        }
    }
    (void)m_K;
    *P_tot_out = P_spin + P_bond;
    *Pdot_spin_out = Pdot_spin;
    *Pdot_bond_out = Pdot_bond;
    *Pdot_tot_out = Pdot_spin + Pdot_bond;
    free(Dy); free(Kx); free(Ky); free(Kz); free(Ss); free(s_buf); free(lap_buf); free(gK);
    free(uA); free(vA); free(uB); free(vB); free(duA); free(dvA); free(duB); free(dvB); free(tmp); free(dK_t);
}

static void spec_occ_y_3d_su2(int L, const double *f, const double *c_tab, const double *s_tab,
                              double *nyq_out, double *hi_out) {
    const int half = L / 2, hi_cut = L / 4;
    double tot = 0.0, nyq = 0.0, hi = 0.0;
    for (int x = 0; x < L; ++x)
        for (int z = 0; z < L; ++z)
            for (int m = 0; m <= half; ++m) {
                double r = 0.0, ii = 0.0;
                const double *ct = &c_tab[m * L], *st = &s_tab[m * L];
                for (int y = 0; y < L; ++y) {
                    double v = f[(x * L + y) * L + z];
                    r += v * ct[y]; ii -= v * st[y];
                }
                double p = r*r + ii*ii;
                double w = (m == 0 || m == half) ? 1.0 : 2.0;
                if (m > 0) tot += w * p;
                if (m == half) nyq += p;
                if (m >= hi_cut) hi += w * p;
            }
    *nyq_out = (tot > 1e-30) ? (nyq / tot) : 0.0;
    *hi_out  = (tot > 1e-30) ? (hi / tot)  : 0.0;
}

static void lambert_part_mom_y_su2(
    int L, const double *uA, const double *vA, const double *uB, const double *vB,
    const double *ct, const double *st, const int *mode_mask,
    double *P_pulse_out, double *P_comp_out, double *nyq_out, double *hi_out
) {
    const int half = L / 2, hi_cut = L / 4;
    const double scale = 2.0 * M_PI / (double)L, invL = 1.0 / (double)L;
    double Pp = 0.0, Pc = 0.0, tot = 0.0, nyq = 0.0, hi = 0.0;
    for (int x = 0; x < L; ++x)
        for (int z = 0; z < L; ++z)
            for (int m = 0; m <= half; ++m) {
                double uAr=0, uAi=0, vAr=0, vAi=0, uBr=0, uBi=0, vBr=0, vBi=0;
                const double *c = &ct[m * L], *s = &st[m * L];
                for (int y = 0; y < L; ++y) {
                    int idx = (x * L + y) * L + z;
                    double cc = c[y], ss = s[y];
                    uAr += uA[idx]*cc; uAi -= uA[idx]*ss;
                    vAr += vA[idx]*cc; vAi -= vA[idx]*ss;
                    uBr += uB[idx]*cc; uBi -= uB[idx]*ss;
                    vBr += vB[idx]*cc; vBi -= vB[idx]*ss;
                }
                double powm = uAr*uAr+uAi*uAi+vAr*vAr+vAi*vAi+uBr*uBr+uBi*uBi+vBr*vBr+vBi*vBi;
                double w = (m == 0 || m == half) ? 1.0 : 2.0;
                if (m > 0) tot += w * powm;
                if (m == half) nyq += powm;
                if (m >= hi_cut) hi += w * powm;
                if (m >= 1 && m < half) {
                    double km = scale * (double)m;
                    double pm = 2.0 * invL * km * ((uAi*vAr - uAr*vAi) + (uBi*vBr - uBr*vBi));
                    if (mode_mask && mode_mask[m]) Pp += pm; else Pc += pm;
                }
            }
    *P_pulse_out = Pp; *P_comp_out = Pc;
    *nyq_out = (tot > 1e-30) ? (nyq / tot) : 0.0;
    *hi_out  = (tot > 1e-30) ? (hi / tot)  : 0.0;
}

static void flavor_y_centroid_and_E_su2(
    int L, const double *SA, const double *SB, double J_par, double J_perp, double D_z,
    double y_ref, double *E_out, double *dy_out
) {
    double Etot = 0.0, num_s = 0.0, num_c = 0.0;
    const double scale = 2.0 * M_PI / (double)L;
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
            double ang = scale * ((double)y - y_ref);
            double sy_w = sin(ang), cy_w = cos(ang);
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                int i = idx3(x,y,z,L,L);
                int nbs[6]={idx3(xp,y,z,L,L),idx3(xm,y,z,L,L),idx3(x,yp,z,L,L),
                            idx3(x,ym,z,L,L),idx3(x,y,zp,L,L),idx3(x,y,zm,L,L)};
                const double *a = &SA[3*i], *b = &SB[3*i];
                double sx=a[0]+b[0], sy=a[1]+b[1], sz=a[2]+b[2];
                double ei = 0.5 * J_perp * (sx*sx + sy*sy + sz*sz)
                          + 0.5 * D_z * ((a[0]*a[0]+a[1]*a[1]) + (b[0]*b[0]+b[1]*b[1]));
                for (int d = 0; d < 6; ++d) {
                    const double *aj=&SA[3*nbs[d]], *bj=&SB[3*nbs[d]];
                    double dA=(a[0]-aj[0])*(a[0]-aj[0])+(a[1]-aj[1])*(a[1]-aj[1])+(a[2]-aj[2])*(a[2]-aj[2]);
                    double dB=(b[0]-bj[0])*(b[0]-bj[0])+(b[1]-bj[1])*(b[1]-bj[1])+(b[2]-bj[2])*(b[2]-bj[2]);
                    ei += 0.25 * J_par * (dA + dB);
                }
                Etot += ei; num_s += ei * sy_w; num_c += ei * cy_w;
            }
        }
    }
    *E_out = Etot;
    *dy_out = (Etot > 1e-30 && (num_s*num_s + num_c*num_c) > 1e-60) ? (atan2(num_s, num_c) / scale) : 0.0;
}

/* Instantaneous-Hamiltonian (live K3-weighted) circular energy centroid along y (half bond energy per endpoint) */
void eval_su2_live_energy_centroid(
    int L, const double *K3, double K_eq, const double *SA, const double *SB,
    double J_par, double J_perp, double D_z, double y_ref, double *E_out, double *dy_out
) {
    const int N = L * L * L;
    const double invK = 1.0 / K_eq, scale = 2.0 * M_PI / (double)L;
    double Etot = 0.0, num_s = 0.0, num_c = 0.0;
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
            double ang = scale * ((double)y - y_ref);
            double sy_w = sin(ang), cy_w = cos(ang);
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                int i = idx3(x,y,z,L,L);
                int imx=idx3(xm,y,z,L,L), ipx=idx3(xp,y,z,L,L);
                int imy=idx3(x,ym,z,L,L), ipy=idx3(x,yp,z,L,L);
                int imz=idx3(x,y,zm,L,L), ipz=idx3(x,y,zp,L,L);
                double k6[6] = {K3[i]*invK, K3[imx]*invK, K3[N+i]*invK, K3[N+imy]*invK, K3[2*N+i]*invK, K3[2*N+imz]*invK};
                double si = (k6[0]+k6[1]+k6[2]+k6[3]+k6[4]+k6[5]) / 6.0;
                int nbs[6] = {ipx, imx, ipy, imy, ipz, imz};
                const double *a = &SA[3*i], *b = &SB[3*i];
                double sx=a[0]+b[0], sy=a[1]+b[1], sz=a[2]+b[2];
                double ei = 0.5 * J_perp * si * (sx*sx + sy*sy + sz*sz)
                          + 0.5 * D_z * ((a[0]*a[0]+a[1]*a[1]) + (b[0]*b[0]+b[1]*b[1]));
                for (int d = 0; d < 6; ++d) {
                    const double *aj=&SA[3*nbs[d]], *bj=&SB[3*nbs[d]];
                    double dA=(a[0]-aj[0])*(a[0]-aj[0])+(a[1]-aj[1])*(a[1]-aj[1])+(a[2]-aj[2])*(a[2]-aj[2]);
                    double dB=(b[0]-bj[0])*(b[0]-bj[0])+(b[1]-bj[1])*(b[1]-bj[1])+(b[2]-bj[2])*(b[2]-bj[2]);
                    ei += 0.25 * J_par * k6[d] * (dA + dB);
                }
                Etot += ei; num_s += ei * sy_w; num_c += ei * cy_w;
            }
        }
    }
    *E_out = Etot;
    *dy_out = (Etot > 1e-30 && (num_s*num_s + num_c*num_c) > 1e-60) ? (atan2(num_s, num_c) / scale) : 0.0;
}

static void closed_su2_S2_step(
    int L, int n_flav, double K_eq, double c_inf, double g_b, double g_s, double k_s, double m_K,
    double J_par, double J_perp, const double *D_z_flav,
    double *SA, double *SB, double *K3, double *Pi3,
    double *s_buf, double *lap_buf, double *gU, double *ep_site, double h
) {
    const int N = L * L * L, M3 = 3 * N;
    const double h2 = 0.5 * h, invK = 1.0 / K_eq;

    uclr_su2_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, gU, NULL, 0);
    for (int e = 0; e < M3; ++e) Pi3[e] -= h2 * gU[e];
    for (int e = 0; e < M3; ++e) K3[e] += h2 * Pi3[e] / m_K;

    for (int fl = 0; fl < n_flav; ++fl) {
        double Dz = D_z_flav[fl];
        if (Dz == 0.0) continue;
        double *sa = &SA[fl*3*N], *sb = &SB[fl*3*N];
        for (int i = 0; i < N; ++i) {
            rot_axis_inplace(&sa[3*i], Dz * sa[3*i+2], 2, h2);
            rot_axis_inplace(&sb[3*i], Dz * sb[3*i+2], 2, h2);
        }
    }
    for (int ax = 0; ax < 3; ++ax)
        for (int x = 0; x < L; ++x) {
            int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
            for (int y = 0; y < L; ++y) {
                int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
                for (int z = 0; z < L; ++z) {
                    int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                    int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), ipx=idx3(xp,y,z,L,L);
                    int imy=idx3(x,ym,z,L,L), ipy=idx3(x,yp,z,L,L), imz=idx3(x,y,zm,L,L), ipz=idx3(x,y,zp,L,L);
                    double sxp=K3[i]*invK, sxm=K3[imx]*invK, syp=K3[N+i]*invK, sym=K3[N+imy]*invK, szp=K3[2*N+i]*invK, szm=K3[2*N+imz]*invK;
                    double gx=0.0, gy=0.0, gz=0.0;
                    for (int fl = 0; fl < n_flav; ++fl) {
                        double *sa = &SA[fl*3*N], *sb = &SB[fl*3*N];
                        double a0 = sa[3*i+ax], b0 = sb[3*i+ax];
                        double wA = J_par*(sxp*sa[3*ipx+ax]+sxm*sa[3*imx+ax]+syp*sa[3*ipy+ax]+sym*sa[3*imy+ax]+szp*sa[3*ipz+ax]+szm*sa[3*imz+ax]);
                        double wB = J_par*(sxp*sb[3*ipx+ax]+sxm*sb[3*imx+ax]+syp*sb[3*ipy+ax]+sym*sb[3*imy+ax]+szp*sb[3*ipz+ax]+szm*sb[3*imz+ax]);
                        rot_axis_inplace(&sa[3*i], wA, ax, h2);
                        rot_axis_inplace(&sb[3*i], wB, ax, h2);
                        gx += J_par * invK * (2.0/3.0 - a0*sa[3*ipx+ax] - b0*sb[3*ipx+ax]);
                        gy += J_par * invK * (2.0/3.0 - a0*sa[3*ipy+ax] - b0*sb[3*ipy+ax]);
                        gz += J_par * invK * (2.0/3.0 - a0*sa[3*ipz+ax] - b0*sb[3*ipz+ax]);
                    }
                    Pi3[i] -= h2 * gx; Pi3[N+i] -= h2 * gy; Pi3[2*N+i] -= h2 * gz;
                }
            }
        }
    for (int x = 0; x < L; ++x) {
        int xm=(x==0)?L-1:x-1;
        for (int y = 0; y < L; ++y) {
            int ym=(y==0)?L-1:y-1;
            for (int z = 0; z < L; ++z) {
                int zm=(z==0)?L-1:z-1;
                int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), imy=idx3(x,ym,z,L,L), imz=idx3(x,y,zm,L,L);
                double si = (K3[i]+K3[imx]+K3[N+i]+K3[N+imy]+K3[2*N+i]+K3[2*N+imz]) * (invK / 6.0);
                double Pl = J_perp * si, ep = 0.0;
                for (int fl = 0; fl < n_flav; ++fl) {
                    double *sa = &SA[fl*3*N], *sb = &SB[fl*3*N];
                    double sx=sa[3*i]+sb[3*i], sy=sa[3*i+1]+sb[3*i+1], sz=sa[3*i+2]+sb[3*i+2];
                    ep += 0.5 * J_perp * (sx*sx + sy*sy + sz*sz);
                    rodrigues_inplace(&sa[3*i], -Pl*sx, -Pl*sy, -Pl*sz, h);
                    rodrigues_inplace(&sb[3*i], -Pl*sx, -Pl*sy, -Pl*sz, h);
                }
                ep_site[i] = ep * (invK / 6.0);
            }
        }
    }
    for (int x = 0; x < L; ++x) {
        int xp=(x+1==L)?0:x+1;
        for (int y = 0; y < L; ++y) {
            int yp=(y+1==L)?0:y+1;
            for (int z = 0; z < L; ++z) {
                int zp=(z+1==L)?0:z+1;
                int i=idx3(x,y,z,L,L);
                Pi3[i] -= h*(ep_site[i]+ep_site[idx3(xp,y,z,L,L)]);
                Pi3[N+i] -= h*(ep_site[i]+ep_site[idx3(x,yp,z,L,L)]);
                Pi3[2*N+i] -= h*(ep_site[i]+ep_site[idx3(x,y,zp,L,L)]);
            }
        }
    }
    for (int ax = 2; ax >= 0; --ax)
        for (int x = 0; x < L; ++x) {
            int xm=(x==0)?L-1:x-1, xp=(x+1==L)?0:x+1;
            for (int y = 0; y < L; ++y) {
                int ym=(y==0)?L-1:y-1, yp=(y+1==L)?0:y+1;
                for (int z = 0; z < L; ++z) {
                    int zm=(z==0)?L-1:z-1, zp=(z+1==L)?0:z+1;
                    int i=idx3(x,y,z,L,L), imx=idx3(xm,y,z,L,L), ipx=idx3(xp,y,z,L,L);
                    int imy=idx3(x,ym,z,L,L), ipy=idx3(x,yp,z,L,L), imz=idx3(x,y,zm,L,L), ipz=idx3(x,y,zp,L,L);
                    double sxp=K3[i]*invK, sxm=K3[imx]*invK, syp=K3[N+i]*invK, sym=K3[N+imy]*invK, szp=K3[2*N+i]*invK, szm=K3[2*N+imz]*invK;
                    double gx=0.0, gy=0.0, gz=0.0;
                    for (int fl = 0; fl < n_flav; ++fl) {
                        double *sa = &SA[fl*3*N], *sb = &SB[fl*3*N];
                        double a0 = sa[3*i+ax], b0 = sb[3*i+ax];
                        double wA = J_par*(sxp*sa[3*ipx+ax]+sxm*sa[3*imx+ax]+syp*sa[3*ipy+ax]+sym*sa[3*imy+ax]+szp*sa[3*ipz+ax]+szm*sa[3*imz+ax]);
                        double wB = J_par*(sxp*sb[3*ipx+ax]+sxm*sb[3*imx+ax]+syp*sb[3*ipy+ax]+sym*sb[3*imy+ax]+szp*sb[3*ipz+ax]+szm*sb[3*imz+ax]);
                        rot_axis_inplace(&sa[3*i], wA, ax, h2);
                        rot_axis_inplace(&sb[3*i], wB, ax, h2);
                        gx += J_par * invK * (2.0/3.0 - a0*sa[3*ipx+ax] - b0*sb[3*ipx+ax]);
                        gy += J_par * invK * (2.0/3.0 - a0*sa[3*ipy+ax] - b0*sb[3*ipy+ax]);
                        gz += J_par * invK * (2.0/3.0 - a0*sa[3*ipz+ax] - b0*sb[3*ipz+ax]);
                    }
                    Pi3[i] -= h2 * gx; Pi3[N+i] -= h2 * gy; Pi3[2*N+i] -= h2 * gz;
                }
            }
        }
    for (int fl = 0; fl < n_flav; ++fl) {
        double Dz = D_z_flav[fl];
        if (Dz == 0.0) continue;
        double *sa = &SA[fl*3*N], *sb = &SB[fl*3*N];
        for (int i = 0; i < N; ++i) {
            rot_axis_inplace(&sa[3*i], Dz * sa[3*i+2], 2, h2);
            rot_axis_inplace(&sb[3*i], Dz * sb[3*i+2], 2, h2);
        }
    }
    for (int e = 0; e < M3; ++e) K3[e] += h2 * Pi3[e] / m_K;
    uclr_su2_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, gU, NULL, 0);
    for (int e = 0; e < M3; ++e) Pi3[e] -= h2 * gU[e];
}

void run_su2_closed_y4_3d(
    int L, int n_flav, double K_eq, double c_inf, double g_b, double g_s, double k_s, double m_K,
    double J_par, double J_perp, const double *D_z_flav,
    const double *SA0, const double *SB0, const double *K0, const double *Pi0,
    const int *mode_mask, double yA_ref, double yB_ref,
    double dt, int n_steps, int order4,
    double *series_out, /* (n_steps + 1) x 18 */
    double *SA_end_out, double *SB_end_out, double *K_end_out, double *Pi_end_out
) {
    const int N = L * L * L, M3 = 3 * N, half = L / 2;
    const size_t spin_sz = sizeof(double) * (size_t)(n_flav * 3 * N);
    double *SA = (double *)malloc(spin_sz), *SB = (double *)malloc(spin_sz);
    double *K3 = (double *)malloc(sizeof(double) * (size_t)M3);
    double *Pi3 = (double *)malloc(sizeof(double) * (size_t)M3);
    memcpy(SA, SA0, spin_sz); memcpy(SB, SB0, spin_sz);
    memcpy(K3, K0, sizeof(double) * (size_t)M3); memcpy(Pi3, Pi0, sizeof(double) * (size_t)M3);

    double *Dy = (double *)malloc(sizeof(double) * (size_t)(L * L));
    build_spec_D_mat_su2(L, Dy);
    double *c_tab = (double *)malloc(sizeof(double) * (size_t)((half + 1) * L));
    double *s_tab = (double *)malloc(sizeof(double) * (size_t)((half + 1) * L));
    for (int m = 0; m <= half; ++m)
        for (int y = 0; y < L; ++y) {
            double ang = 2.0 * M_PI * (double)(m * y) / (double)L;
            c_tab[m*L + y] = cos(ang); s_tab[m*L + y] = sin(ang);
        }
    double *uA=(double*)malloc(sizeof(double)*(size_t)N), *vA=(double*)malloc(sizeof(double)*(size_t)N);
    double *uB=(double*)malloc(sizeof(double)*(size_t)N), *vB=(double*)malloc(sizeof(double)*(size_t)N);
    double *tmp=(double*)malloc(sizeof(double)*(size_t)N), *dK_tmp=(double*)malloc(sizeof(double)*(size_t)N);
    double *s_buf=(double*)malloc(sizeof(double)*(size_t)N), *lap_buf=(double*)malloc(sizeof(double)*(size_t)N);
    double *gU=(double*)malloc(sizeof(double)*(size_t)M3), *ep_site=(double*)malloc(sizeof(double)*(size_t)N);

    const double w1 = 1.3512071919596577718181151794854;
    const double w0 = -1.7024143839193155436362303589708;

    #define RECORD_SU2_STEP(ST_IDX) do { \
        double *_row = &series_out[(ST_IDX) * 18]; \
        double _U = 0.0, _TK = 0.0, _Es = 0.0, _minK = K3[0], _max_ne = 0.0; \
        uclr_su2_grad_and_E(L, K_eq, c_inf, g_b, g_s, k_s, K3, s_buf, lap_buf, NULL, &_U, 1); \
        for (int _e = 0; _e < M3; ++_e) { _TK += 0.5*Pi3[_e]*Pi3[_e]/m_K; if (K3[_e] < _minK) _minK = K3[_e]; } \
        double _P_f0=0, _P_f1=0, _P_pulse=0, _P_comp=0, _s_nyq=0, _s_hi=0, _mpA=2.0, _mpB=2.0; \
        for (int _fl = 0; _fl < n_flav; ++_fl) { \
            double _ef = 0.0, _mpA_f = 2.0, _mpB_f = 2.0; \
            const double *_sa = &SA[_fl*3*N], *_sb = &SB[_fl*3*N]; \
            bilayer_accum_g_and_E_live(L, K3, K_eq, _sa, _sb, J_par, J_perp, D_z_flav[_fl], NULL, &_ef, NULL, NULL, NULL); \
            _Es += _ef; \
            bilayer_lambert_uv_su2(N, _sa, _sb, uA, vA, uB, vB, &_mpA_f, &_mpB_f); \
            if (_mpA_f < _mpA) _mpA = _mpA_f; if (_mpB_f < _mpB) _mpB = _mpB_f; \
            double _pp=0, _pc=0, _ny=0, _hi=0; \
            lambert_part_mom_y_su2(L, uA, vA, uB, vB, c_tab, s_tab, mode_mask, &_pp, &_pc, &_ny, &_hi); \
            if (_ny > _s_nyq) _s_nyq = _ny; if (_hi > _s_hi) _s_hi = _hi; \
            if (_fl == 0) { _P_f0 = _pp + _pc; _P_pulse = _pp; _P_comp = _pc; } else { _P_f1 = _pp + _pc; } \
            for (int _i = 0; _i < N; ++_i) { \
                double _na = fabs(sqrt(_sa[3*_i]*_sa[3*_i]+_sa[3*_i+1]*_sa[3*_i+1]+_sa[3*_i+2]*_sa[3*_i+2]) - 1.0); \
                double _nb = fabs(sqrt(_sb[3*_i]*_sb[3*_i]+_sb[3*_i+1]*_sb[3*_i+1]+_sb[3*_i+2]*_sb[3*_i+2]) - 1.0); \
                if (_na > _max_ne) _max_ne = _na; if (_nb > _max_ne) _max_ne = _nb; \
            } \
        } \
        double _P_bond=0, _dk_nyq=0, _dk_hi=0, _pi_nyq=0, _pi_hi=0; \
        for (int _d = 0; _d < 3; ++_d) { \
            for (int _i = 0; _i < N; ++_i) dK_tmp[_i] = K3[_d*N + _i] - K_eq; \
            apply_D_axis1_su2(L, Dy, dK_tmp, tmp); \
            for (int _i = 0; _i < N; ++_i) _P_bond -= Pi3[_d*N + _i] * tmp[_i]; \
            double _ny1=0, _hi1=0, _ny2=0, _hi2=0; \
            spec_occ_y_3d_su2(L, dK_tmp, c_tab, s_tab, &_ny1, &_hi1); \
            spec_occ_y_3d_su2(L, &Pi3[_d*N], c_tab, s_tab, &_ny2, &_hi2); \
            if (_ny1 > _dk_nyq) _dk_nyq = _ny1; if (_hi1 > _dk_hi) _dk_hi = _hi1; \
            if (_ny2 > _pi_nyq) _pi_nyq = _ny2; if (_hi2 > _pi_hi) _pi_hi = _hi2; \
        } \
        double _E0c=0, _dyA=0, _E1c=0, _dyB=0; \
        if (n_flav >= 2) { \
            flavor_y_centroid_and_E_su2(L, &SA[0], &SB[0], J_par, J_perp, D_z_flav[0], yA_ref, &_E0c, &_dyA); \
            flavor_y_centroid_and_E_su2(L, &SA[3*N], &SB[3*N], J_par, J_perp, D_z_flav[1], yB_ref, &_E1c, &_dyB); \
        } \
        _row[0]=(double)(ST_IDX)*dt; _row[1]=_Es+_U+_TK; _row[2]=_P_f0; _row[3]=_P_f1; \
        _row[4]=_P_bond; _row[5]=_P_pulse; _row[6]=_P_comp; _row[7]=_dyA; _row[8]=_dyB; \
        _row[9]=_E0c; _row[10]=_E1c; _row[11]=_minK; _row[12]=_max_ne; \
        _row[13]=(_mpA<_mpB)?_mpA:_mpB; \
        _row[14]=(_s_nyq>_dk_nyq?(_s_nyq>_pi_nyq?_s_nyq:_pi_nyq):(_dk_nyq>_pi_nyq?_dk_nyq:_pi_nyq)); \
        _row[15]=_s_hi; _row[16]=_dk_hi; _row[17]=_pi_hi; \
    } while (0)

    RECORD_SU2_STEP(0);
    for (int st = 0; st < n_steps; ++st) {
        if (order4) {
            closed_su2_S2_step(L, n_flav, K_eq, c_inf, g_b, g_s, k_s, m_K, J_par, J_perp, D_z_flav, SA, SB, K3, Pi3, s_buf, lap_buf, gU, ep_site, w1 * dt);
            closed_su2_S2_step(L, n_flav, K_eq, c_inf, g_b, g_s, k_s, m_K, J_par, J_perp, D_z_flav, SA, SB, K3, Pi3, s_buf, lap_buf, gU, ep_site, w0 * dt);
            closed_su2_S2_step(L, n_flav, K_eq, c_inf, g_b, g_s, k_s, m_K, J_par, J_perp, D_z_flav, SA, SB, K3, Pi3, s_buf, lap_buf, gU, ep_site, w1 * dt);
        } else {
            closed_su2_S2_step(L, n_flav, K_eq, c_inf, g_b, g_s, k_s, m_K, J_par, J_perp, D_z_flav, SA, SB, K3, Pi3, s_buf, lap_buf, gU, ep_site, dt);
        }
        RECORD_SU2_STEP(st + 1);
    }
    if (SA_end_out) memcpy(SA_end_out, SA, spin_sz);
    if (SB_end_out) memcpy(SB_end_out, SB, spin_sz);
    if (K_end_out)  memcpy(K_end_out,  K3, sizeof(double) * (size_t)M3);
    if (Pi_end_out) memcpy(Pi_end_out, Pi3, sizeof(double) * (size_t)M3);

    #undef RECORD_SU2_STEP
    free(SA); free(SB); free(K3); free(Pi3); free(Dy); free(c_tab); free(s_tab);
    free(uA); free(vA); free(uB); free(vB); free(tmp); free(dK_tmp);
    free(s_buf); free(lap_buf); free(gU); free(ep_site);
}
"""

C99_SHA256 = sha256(C99_SRC.encode("utf-8")).hexdigest()


def make_cb08_philox_key(stage_id: int, job_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Deterministic disjoint Philox-4x32-10 key in namespace 0xCB08."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= job_id < (1 << 32)
    k0 = (PHILOX_NAMESPACE << 16) | (stage_id << 8) | sub_id
    return int(k0), int(job_id)


def compile_su2_engine(build_dir: str | Path) -> ctypes.CDLL:
    """Compile C99_SRC with strict IEEE-754 flags (`-O3 -std=c99 -Wall -Wextra -Werror -shared -fPIC`, NO `-ffast-math`)."""
    bd = Path(build_dir)
    bd.mkdir(parents=True, exist_ok=True)
    src = bd / "su2_engine.c"
    so = bd / "su2_engine.so"
    if (not so.exists()) or (not src.exists()) or (src.read_text(encoding="utf-8") != C99_SRC):
        src.write_text(C99_SRC, encoding="utf-8")
        subprocess.run(
            ["cc", "-O3", "-std=c99", "-Wall", "-Wextra", "-Werror", "-shared", "-fPIC", str(src), "-o", str(so), "-lm"],
            check=True,
        )
    lib = ctypes.CDLL(str(so))
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    c_i, c_d, c_u = ctypes.c_int, ctypes.c_double, ctypes.c_uint32

    lib.eval_su2_bessel_table.argtypes = [c_i, dp, dp, dp]
    lib.verify_su2_slice_moments.argtypes = [c_d, c_i, c_i, c_u, c_u, dp]
    lib.sample_su2_calib_and_helicity.argtypes = [
        c_i, c_d, c_i, c_i, c_i, c_i, c_u, c_u, dp, dp, dp, dp, dp, dp, dp, dp
    ]
    lib.run_su2_living_bowl.argtypes = [
        c_i, c_d, c_d, c_d, dp, c_i, c_i, c_i, c_i, c_i, c_d, c_u, c_u, dp, dp
    ]
    lib.relax_su2_skyrmion.argtypes = [
        c_i, c_d, c_d, c_d, c_d, c_i, c_d, c_d, dp, dp, dp, dp
    ]
    lib.eval_su2_skyrmion_sources.argtypes = [
        c_i, c_d, c_d, c_d, c_d, dp, dp, dp, dp, dp
    ]
    lib.eval_su2_bilayer_g_and_E.argtypes = [
        c_i, dp, c_d, dp, dp, c_d, c_d, c_d, dp, dp
    ]
    lib.step_su2_bilayer_uniform.argtypes = [
        c_i, dp, dp, c_d, c_d, c_d, c_d, c_i
    ]
    lib.run_su2_active_spin_chain.argtypes = [
        c_i, c_d, c_d, c_d, c_d, c_d, c_d, dp, dp,
        c_i, c_i, c_i, c_i, c_i, c_d, c_d, c_i, c_i, c_u, c_u, dp, dp
    ]
    lib.run_su2_live_passage_3arm.argtypes = [
        c_i, c_i, c_i, c_i, c_d, c_d, c_d, dp, c_d, dp, dp,
        c_d, c_d, c_d, c_d, c_i, c_i, c_i, c_i, c_i, c_d, c_u, c_u, dp
    ]
    lib.eval_su2_uclr_grad.argtypes = [c_i, c_d, c_d, c_d, c_d, c_d, dp, dp, dp]
    lib.eval_su2_closed_Pdot_residual.argtypes = [
        c_i, c_i, c_d, c_d, c_d, c_d, c_d, c_d, c_d, c_d, dp, dp, dp, dp, dp, dp, dp, dp, dp
    ]
    lib.eval_su2_live_energy_centroid.argtypes = [
        c_i, dp, c_d, dp, dp, c_d, c_d, c_d, c_d, dp, dp
    ]
    lib.run_su2_closed_y4_3d.argtypes = [
        c_i, c_i, c_d, c_d, c_d, c_d, c_d, c_d, c_d, c_d, dp,
        dp, dp, dp, dp, ip, c_d, c_d, c_d, c_i, c_i, dp, dp, dp, dp, dp
    ]
    return lib
