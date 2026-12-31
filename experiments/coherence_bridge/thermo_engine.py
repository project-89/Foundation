"""CB-012B Compiled Strict IEEE-754 C99 Engine (-O3 -std=c99 -Wall -Wextra -Werror, NO -ffast-math):
  1. Exact precomputed cubic-Hermite U_CLR(K) table on [0, 20] (verified < 1e-12 vs direct 16-pt GL).
  2. Exact Wood (1994) S^3 von Mises-Fisher single-site Gibbs sampler + G0 verification kernel.
  3. Pillar 1 (`run_living_two_bath_ness_cb12b`): 3D periodic finite-T coupled (q, K) two-reservoir
     calorimeter with exact palindromic reversible cycles (q_R, q_B, K_R, K_B, K_B, K_R, q_B, q_R),
     exact Kahan-compensated per-cycle microscopic First Law, separate spin & living-bond heat
     channels (Q_C^q, Q_C^K, Q_H^q, Q_H^K), half-window stationarity, and 3 causal modes
     (0=strict frozen-K, 1=one-way finite-T feed-forward, 2=two-way living q <-> K).
  4. Stage 99 MALA-CLR equivalence verifier (`verify_mala_clr_equiv_cb12b`): Metropolis-Adjusted
     CliffordCLR Langevin with positive state-dependent mobility M(K) = eta * R_SU2(K).
  5. Pillar 2 (`run_cyclic_machine_2bath_cb12b`, `run_cyclic_machine_3bath_cb12b`): Exact 4-stroke
     2-bath (active-cloak refrigerator & purely thermal heat engine) and explicit 3-bath
     (T_c < T_m < T_h) living (q, K) cyclic machines with exact per-cycle Kahan First Law and
     paired frozen-K controls.
  6. Pillar 3 (`run_loaded_skyrmion_cb12b`): Single-field S^3 relativistic free/loaded Skyrmion
     Verlet integrator with C^infty periodic conservative opposing load potential V_load(q),
     exact mechanical load work W_load = V_load(T) - V_load(0), spectral momentum, and exact B=-1 check.

Disjoint Philox-4x32-10 namespace: `0xCB12B000` (zero overlap with CB-001..CB-013).
"""
from __future__ import annotations

import ctypes
import hashlib
import subprocess
import tempfile
from pathlib import Path

CB12B_NS = 0xCB12B000


def make_cb12b_philox_key(stage_id: int, block_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Strictly disjoint Philox-4x32-10 key pair in namespace 0xCB12B000."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= block_id < (1 << 24)
    k0 = (CB12B_NS ^ ((int(stage_id) & 0xFF) << 12) ^ (int(block_id) & 0xFFF)) & 0xFFFFFFFF
    k1 = (
        0x9E3779B9
        ^ ((int(stage_id) & 0xFFFF) << 16)
        ^ ((int(block_id) & 0xFF) << 8)
        ^ (int(sub_id) & 0xFF)
    ) & 0xFFFFFFFF
    return int(k0), int(k1)


C99_CB12B_SRC = r"""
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

static inline void kahan_add(double val, double *sum, double *comp) {
    double y = val - *comp;
    double t = *sum + y;
    *comp = (t - *sum) - y;
    *sum = t;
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

/* Exact derivative dR_SU2/dK = 2 * (1 - R^2 - 3*R/(2*K)) */
static inline double bessel_Rp_su2(double K) {
    if (K < 1e-8) return 0.5;
    double R = bessel_R_su2(K);
    return 2.0 * (1.0 - R * R - 1.5 * R / K);
}

static inline double F6_exact(double K) {
    if (K < 1e-12) return 2.0 / 3.0;
    return K / (3.0 * bessel_R_su2(K));
}

/* Direct 16-pt composite Gauss-Legendre integral of F6(k) on [0, K] for G0 verification */
double U_clr_direct_gl_cb12b(double K) {
    static const double gx16[16] = {
        -0.9894009349916499, -0.9445750230732326, -0.8656312023878318, -0.7554044083550030,
        -0.6178762444026438, -0.4580167776572274, -0.2816035507792589, -0.0950125098376374,
         0.0950125098376374,  0.2816035507792589,  0.4580167776572274,  0.6178762444026438,
         0.7554044083550030,  0.8656312023878318,  0.9445750230732326,  0.9894009349916499
    };
    static const double gw16[16] = {
        0.0271524594117541, 0.0622535239386479, 0.0951585116824928, 0.1246289712555339,
        0.1495959888165767, 0.1691565193950025, 0.1826034150449236, 0.1894506104550685,
        0.1894506104550685, 0.1826034150449236, 0.1691565193950025, 0.1495959888165767,
        0.1246289712555339, 0.0951585116824928, 0.0622535239386479, 0.0271524594117541
    };
    if (K <= 0.0) return 0.0;
    int n_sub = (int)ceil(K / 0.25);
    if (n_sub < 2) n_sub = 2;
    double ds = K / (double)n_sub;
    double total = 0.0;
    for (int s = 0; s < n_sub; ++s) {
        double a = s * ds, b = (s + 1) * ds;
        double m = 0.5 * (a + b), h = 0.5 * (b - a), acc = 0.0;
        for (int q = 0; q < 16; ++q) acc += gw16[q] * F6_exact(m + h * gx16[q]);
        total += h * acc;
    }
    return total;
}

/* Precomputed exact cubic-Hermite table for U_CLR(K) on [0, 20.0], h = 0.002 (off-grid err < 1e-14) */
#define UTAB_N 10001
#define UTAB_H 0.002
static double g_U[UTAB_N], g_F[UTAB_N];
static int g_utab_ready = 0;

static void init_utab(void) {
    if (g_utab_ready) return;
    static const double gx[8] = {
        -0.9602898564975363, -0.7966664774136267, -0.5255324099163290, -0.1834346424956498,
         0.1834346424956498,  0.5255324099163290,  0.7966664774136267,  0.9602898564975363
    };
    static const double gw[8] = {
        0.1012285362903763, 0.2223810344533745, 0.3137066458778873, 0.3626837833783620,
        0.3626837833783620, 0.3137066458778873, 0.2223810344533745, 0.1012285362903763
    };
    g_U[0] = 0.0;
    g_F[0] = 2.0 / 3.0;
    for (int j = 0; j < UTAB_N - 1; ++j) {
        double a = (double)j * UTAB_H, b = (double)(j + 1) * UTAB_H;
        double m = 0.5 * (a + b), h = 0.5 * (b - a), acc = 0.0;
        for (int q = 0; q < 8; ++q) acc += gw[q] * F6_exact(m + h * gx[q]);
        g_U[j + 1] = g_U[j] + h * acc;
        g_F[j + 1] = F6_exact(b);
    }
    g_utab_ready = 1;
}

double U_clr_fast_cb12b(double K) {
    init_utab();
    if (K <= 0.0) return 0.0;
    double x = K / UTAB_H;
    int j = (int)x;
    if (j >= UTAB_N - 1) return g_U[UTAB_N - 1] + (K - (double)(UTAB_N - 1) * UTAB_H) * g_F[UTAB_N - 1];
    double t = x - (double)j;
    double t2 = t * t, t3 = t2 * t;
    return (2.0 * t3 - 3.0 * t2 + 1.0) * g_U[j]
         + (t3 - 2.0 * t2 + t) * UTAB_H * g_F[j]
         + (-2.0 * t3 + 3.0 * t2) * g_U[j + 1]
         + (t3 - t2) * UTAB_H * g_F[j + 1];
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
    while (1) {
        uint32_t r[4];
        philox4x32_10(c_lo, c_hi, (*sub_ctr)++, 0x27d4eb2du, k0, k1, r);
        double rad1 = sqrt(-2.0 * log(u01(r[0]))), ang1 = 2.0 * M_PI * u01(r[1]);
        double rad2 = sqrt(-2.0 * log(u01(r[2]))), ang2 = 2.0 * M_PI * u01(r[3]);
        double g[4] = { rad1 * cos(ang1), rad1 * sin(ang1), rad2 * cos(ang2), rad2 * sin(ang2) };
        double dot = g[0]*h_hat[0] + g[1]*h_hat[1] + g[2]*h_hat[2] + g[3]*h_hat[3];
        double v[4], vn2 = 0.0;
        for (int c = 0; c < 4; ++c) { v[c] = g[c] - dot * h_hat[c]; vn2 += v[c] * v[c]; }
        if (vn2 > 1e-18) {
            double s = sqrt(fmax(0.0, 1.0 - t * t) / vn2);
            double qn2 = 0.0;
            for (int c = 0; c < 4; ++c) { q_out[c] = t * h_hat[c] + s * v[c]; qn2 += q_out[c] * q_out[c]; }
            double inv = 1.0 / sqrt(qn2);
            for (int c = 0; c < 4; ++c) q_out[c] *= inv;
            return;
        }
    }
}

void verify_wood_s3_sampler_cb12b(
    double kappa, int n_samples, uint32_t k0, uint32_t k1, double *out7
) {
    const double h[4]  = { 0.5,  0.5,  0.5,  0.5};
    const double e1[4] = { 0.5, -0.5,  0.5, -0.5};
    const double e2[4] = { 0.5,  0.5, -0.5, -0.5};
    const double e3[4] = { 0.5, -0.5, -0.5,  0.5};
    double st = 0.0, st2 = 0.0, m[3] = {0,0,0}, vv[3] = {0,0,0}, cc[3] = {0,0,0}, max_ne = 0.0;
    for (int i = 0; i < n_samples; ++i) {
        double q[4];
        uint32_t sub = 0;
        sample_s3_gibbs_wood(kappa, h, k0, k1, 0u, (uint32_t)i, &sub, q);
        double ne = fabs(sqrt(q[0]*q[0]+q[1]*q[1]+q[2]*q[2]+q[3]*q[3]) - 1.0);
        if (ne > max_ne) max_ne = ne;
        double t = q[0]*h[0]+q[1]*h[1]+q[2]*h[2]+q[3]*h[3];
        double u1 = q[0]*e1[0]+q[1]*e1[1]+q[2]*e1[2]+q[3]*e1[3];
        double u2 = q[0]*e2[0]+q[1]*e2[1]+q[2]*e2[2]+q[3]*e2[3];
        double u3 = q[0]*e3[0]+q[1]*e3[1]+q[2]*e3[2]+q[3]*e3[3];
        st += t; st2 += t*t;
        m[0] += u1; m[1] += u2; m[2] += u3;
        vv[0] += u1*u1; vv[1] += u2*u2; vv[2] += u3*u3;
        cc[0] += u1*u2; cc[1] += u1*u3; cc[2] += u2*u3;
    }
    double inv = 1.0 / (double)n_samples;
    double mt = st * inv, mt2 = st2 * inv, exp_ov = (1.0 - mt2) / 3.0;
    double max_om = 0.0, max_ove = 0.0, max_oc = 0.0;
    for (int j = 0; j < 3; ++j) {
        double om = fabs(m[j]*inv), ove = fabs(vv[j]*inv - exp_ov), oc = fabs(cc[j]*inv);
        if (om > max_om) max_om = om;
        if (ove > max_ove) max_ove = ove;
        if (oc > max_oc) max_oc = oc;
    }
    out7[0] = mt; out7[1] = mt2; out7[2] = max_om; out7[3] = max_ove;
    out7[4] = max_oc; out7[5] = max_ne; out7[6] = sqrt(fmax(0.0, mt2 - mt*mt) * inv);
}

/* ---------------- Joint Hamiltonian H_joint(q, K; lam, g) ---------------- */
static double total_joint_H_kahan(
    int L, double kappa_K, double lam, const double *g_src,
    const double *q, const double *K
) {
    const int N = L * L * L;
    double sum = 0.0, comp = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int i = idx3(x, y, z, L);
                int nbr[3] = { idx3(xp, y, z, L), idx3(x, yp, z, L), idx3(x, y, zp, L) };
                const double *qi = &q[4 * i];
                for (int d = 0; d < 3; ++d) {
                    int e = d * N + i;
                    const double *qj = &q[4 * nbr[d]];
                    double ce = qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3];
                    double ke = K[e];
                    double ge = g_src ? g_src[e] : 0.0;
                    kahan_add(-(ke + lam) * ce + U_clr_fast_cb12b(ke) + ge * ke, &sum, &comp);
                    if (kappa_K > 0.0) {
                        double dk0 = K[d * N + idx3(xp, y, z, L)] - ke;
                        double dk1 = K[d * N + idx3(x, yp, z, L)] - ke;
                        double dk2 = K[d * N + idx3(x, y, zp, L)] - ke;
                        kahan_add(0.5 * kappa_K * (dk0*dk0 + dk1*dk1 + dk2*dk2), &sum, &comp);
                    }
                }
            }
        }
    }
    return sum;
}

static double total_spin_align_kahan(int L, const double *q) {
    double sum = 0.0, comp = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int i = idx3(x, y, z, L);
                int nbr[3] = { idx3(xp, y, z, L), idx3(x, yp, z, L), idx3(x, y, zp, L) };
                const double *qi = &q[4 * i];
                for (int d = 0; d < 3; ++d) {
                    const double *qj = &q[4 * nbr[d]];
                    kahan_add(qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3], &sum, &comp);
                }
            }
        }
    }
    return sum;
}

/* ---------------- Pillar 1: Exact-LDB Finite-T Two-Reservoir Living (q, K) NESS ----------------
 * mode = 0: Strict frozen-K (dK/dt == 0, K == K_clamp; Q_K == 0 exact).
 * mode = 1: One-way finite-T feed-forward (spins see K_clamp; bonds update at same beta_e, kappa_K
 *           driven by spin alignment c_e with ZERO back-reaction onto spins).
 * mode = 2: Full two-way living (q <-> K) coupled dynamics on exact H_joint(q, K).
 * Fundamental clock cycle (palindromic reversible at delta=0):
 *   half=0: q_R -> q_B -> K_R -> K_B
 *   half=1: K_B -> K_R -> q_B -> q_R
 */
void run_living_two_bath_ness_cb12b(
    int L, double beta_h, double delta, double kappa_K, int mode, double K_clamp,
    int n_eq_cyc, int n_prod_cyc,
    const int *site_cold, const double *g_src,
    uint32_t k0, uint32_t k1,
    double *K_mean_out,   /* 3N */
    double *K_h1_out,     /* 3N optional */
    double *K_h2_out,     /* 3N optional */
    double *c_mean_out,   /* 3N */
    double *diag24
) {
    init_utab();
    const int N = L * L * L, M3 = 3 * N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * (size_t)M3);
    int *bond_cold = (int *)calloc((size_t)M3, sizeof(int));
    memset(K_mean_out, 0, sizeof(double) * (size_t)M3);
    if (K_h1_out) memset(K_h1_out, 0, sizeof(double) * (size_t)M3);
    if (K_h2_out) memset(K_h2_out, 0, sizeof(double) * (size_t)M3);
    memset(c_mean_out, 0, sizeof(double) * (size_t)M3);

    for (int i = 0; i < N; ++i) {
        q[4*i] = 1.0; q[4*i+1] = q[4*i+2] = q[4*i+3] = 0.0;
    }
    for (int d = 0; d < 3; ++d) {
        for (int x = 0; x < L; ++x) {
            int xn = (x + (d == 0)) % L;
            for (int y = 0; y < L; ++y) {
                int yn = (y + (d == 1)) % L;
                for (int z = 0; z < L; ++z) {
                    int zn = (z + (d == 2)) % L;
                    int i = idx3(x, y, z, L), j = idx3(xn, yn, zn, L), e = d * N + i;
                    if (site_cold[i] && site_cold[j]) bond_cold[e] = 1;
                    K[e] = K_clamp;
                }
            }
        }
    }

    const double bC = beta_h * (1.0 + delta), bH = beta_h;
    const double sig_k = 0.45 / sqrt(1.0 + 4.0 * kappa_K);
    const double K_MIN = 0.02, K_MAX = 19.5;
    const int half_prod = n_prod_cyc / 2;

    double QCq_s = 0.0, QCq_c = 0.0, QCk_s = 0.0, QCk_c = 0.0;
    double QHq_s = 0.0, QHq_c = 0.0, QHk_s = 0.0, QHk_c = 0.0;
    double Sig_s = 0.0, Sig_c = 0.0;
    double JQ_h1 = 0.0, JQ_h2 = 0.0;
    int n_h1 = 0, n_h2 = 0;
    double max_fl = 0.0, max_clausius_cyc = 0.0, max_ne = 0.0, min_K_inst = 1e9, max_K_inst = -1e9;
    double H_prod_start = 0.0, H_prod_end = 0.0;
    double acc_k = 0.0, tot_k = 0.0;
    uint32_t sw_ctr = 0;

    for (int cyc = 0; cyc < n_eq_cyc + n_prod_cyc; ++cyc) {
        int in_p = (cyc >= n_eq_cyc);
        int pidx = cyc - n_eq_cyc;
        double H_cyc0 = 0.0;
        if (in_p && (mode == 0 || mode == 2)) {
            H_cyc0 = total_joint_H_kahan(L, kappa_K, 0.0, g_src, q, K);
            if (pidx == 0) H_prod_start = H_cyc0;
        }
        double cQCq = 0.0, cQCq_c = 0.0, cQCk = 0.0, cQCk_c = 0.0;
        double cQHq = 0.0, cQHq_c = 0.0, cQHk = 0.0, cQHk_c = 0.0;
        double cSig = 0.0, cSig_c = 0.0;

        for (int half = 0; half < 2; ++half) {
            for (int ord = 0; ord < 2; ++ord) {
                int do_q = (half == 0) ? (ord == 0) : (ord == 1);
                if (do_q) {
                    for (int pi = 0; pi < 2; ++pi) {
                        int par = (half == 0) ? pi : (1 - pi);
                        for (int x = 0; x < L; ++x) {
                            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                            for (int y = 0; y < L; ++y) {
                                int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                                for (int z = 0; z < L; ++z) {
                                    if (((x + y + z) & 1) != par) continue;
                                    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                                    int i = idx3(x, y, z, L);
                                    int ixp = idx3(xp,y,z,L), ixm = idx3(xm,y,z,L);
                                    int iyp = idx3(x,yp,z,L), iym = idx3(x,ym,z,L);
                                    int izp = idx3(x,y,zp,L), izm = idx3(x,y,zm,L);
                                    double kxp = (mode == 2) ? K[0*N + i]   : K_clamp;
                                    double kxm = (mode == 2) ? K[0*N + ixm] : K_clamp;
                                    double kyp = (mode == 2) ? K[1*N + i]   : K_clamp;
                                    double kym = (mode == 2) ? K[1*N + iym] : K_clamp;
                                    double kzp = (mode == 2) ? K[2*N + i]   : K_clamp;
                                    double kzm = (mode == 2) ? K[2*N + izm] : K_clamp;
                                    double h[4];
                                    for (int c = 0; c < 4; ++c) {
                                        h[c] = kxp*q[4*ixp+c] + kxm*q[4*ixm+c]
                                             + kyp*q[4*iyp+c] + kym*q[4*iym+c]
                                             + kzp*q[4*izp+c] + kzm*q[4*izm+c];
                                    }
                                    double hn = sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]+h[3]*h[3]);
                                    double bi = site_cold[i] ? bC : bH;
                                    double od = q[4*i]*h[0]+q[4*i+1]*h[1]+q[4*i+2]*h[2]+q[4*i+3]*h[3];
                                    double qn[4], hh[4] = {1.0, 0.0, 0.0, 0.0};
                                    if (hn > 1e-14) { for (int c = 0; c < 4; ++c) hh[c] = h[c] / hn; }
                                    uint32_t sctr = 0;
                                    sample_s3_gibbs_wood(bi * hn, hh, k0, k1, sw_ctr, (uint32_t)i, &sctr, qn);
                                    double nd = qn[0]*h[0]+qn[1]*h[1]+qn[2]*h[2]+qn[3]*h[3];
                                    double dQ = -(nd - od);
                                    if (site_cold[i]) kahan_add(dQ, &cQCq, &cQCq_c);
                                    else kahan_add(dQ, &cQHq, &cQHq_c);
                                    kahan_add(-bi * dQ, &cSig, &cSig_c);
                                    for (int c = 0; c < 4; ++c) q[4*i+c] = qn[c];
                                }
                            }
                        }
                    }
                    sw_ctr++;
                } else {
                    if (mode >= 1) {
                        for (int pi = 0; pi < 2; ++pi) {
                            int par = (half == 0) ? pi : (1 - pi);
                            for (int d = 0; d < 3; ++d) {
                                for (int x = 0; x < L; ++x) {
                                    int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                                    for (int y = 0; y < L; ++y) {
                                        int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                                        for (int z = 0; z < L; ++z) {
                                            if (((x + y + z) & 1) != par) continue;
                                            int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                                            int i = idx3(x, y, z, L), e = d * N + i;
                                            int j = (d == 0) ? idx3(xp,y,z,L) : ((d == 1) ? idx3(x,yp,z,L) : idx3(x,y,zp,L));
                                            double ce = q[4*i]*q[4*j]+q[4*i+1]*q[4*j+1]+q[4*i+2]*q[4*j+2]+q[4*i+3]*q[4*j+3];
                                            double ge = g_src ? g_src[e] : 0.0;
                                            double ns = 0.0;
                                            if (kappa_K > 0.0) {
                                                ns = K[d*N+idx3(xp,y,z,L)] + K[d*N+idx3(xm,y,z,L)]
                                                   + K[d*N+idx3(x,yp,z,L)] + K[d*N+idx3(x,ym,z,L)]
                                                   + K[d*N+idx3(x,y,zp,L)] + K[d*N+idx3(x,y,zm,L)];
                                            }
                                            double be = bond_cold[e] ? bC : bH;
                                            double kold = K[e];
                                            for (int t = 0; t < 2; ++t) {
                                                uint32_t r[4];
                                                philox4x32_10((uint32_t)e, sw_ctr, (uint32_t)t, 0x99u, k0, k1, r);
                                                double g = sqrt(-2.0 * log(u01(r[0]))) * cos(2.0 * M_PI * u01(r[1]));
                                                double knew = kold + sig_k * g;
                                                tot_k += 1.0;
                                                if (knew > K_MIN && knew < K_MAX) {
                                                    double dk = knew - kold;
                                                    double dE = (U_clr_fast_cb12b(knew) - U_clr_fast_cb12b(kold)) - dk * (ce - ge);
                                                    if (kappa_K > 0.0) {
                                                        dE += 0.5 * kappa_K * (6.0 * (knew*knew - kold*kold) - 2.0 * dk * ns);
                                                    }
                                                    if (dE <= 0.0 || log(u01(r[2])) < -be * dE) {
                                                        kold = knew;
                                                        acc_k += 1.0;
                                                        if (bond_cold[e]) kahan_add(dE, &cQCk, &cQCk_c);
                                                        else kahan_add(dE, &cQHk, &cQHk_c);
                                                        kahan_add(-be * dE, &cSig, &cSig_c);
                                                    }
                                                }
                                            }
                                            K[e] = kold;
                                        }
                                    }
                                }
                            }
                        }
                    }
                    /* Always reserve bond-sweep counter slot so mode=0 and mode=2 share aligned spin CRN streams */
                    sw_ctr++;
                }
            }
        }

        if (in_p) {
            if (mode == 0 || mode == 2) {
                double H_cyc1 = total_joint_H_kahan(L, kappa_K, 0.0, g_src, q, K);
                double dH_this = H_cyc1 - H_cyc0;
                double fl = fabs(dH_this - (cQCq + cQCk + cQHq + cQHk));
                if (fl > max_fl) max_fl = fl;
                double cl_this = fabs((cSig + bH * dH_this) - (bC - bH) * (-(cQCq + cQCk)));
                if (cl_this > max_clausius_cyc) max_clausius_cyc = cl_this;
                if (pidx == n_prod_cyc - 1) H_prod_end = H_cyc1;
            }
            for (int i = 0; i < N; ++i) {
                double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
                if (ne > max_ne) max_ne = ne;
            }
            kahan_add(cQCq, &QCq_s, &QCq_c);
            kahan_add(cQCk, &QCk_s, &QCk_c);
            kahan_add(cQHq, &QHq_s, &QHq_c);
            kahan_add(cQHk, &QHk_s, &QHk_c);
            kahan_add(cSig, &Sig_s, &Sig_c);
            double cyc_JQ = -(cQCq + cQCk);
            if (pidx < half_prod) { JQ_h1 += cyc_JQ; n_h1++; }
            else { JQ_h2 += cyc_JQ; n_h2++; }

            for (int d = 0; d < 3; ++d) {
                for (int x = 0; x < L; ++x) {
                    int xn = (x + (d == 0)) % L;
                    for (int y = 0; y < L; ++y) {
                        int yn = (y + (d == 1)) % L;
                        for (int z = 0; z < L; ++z) {
                            int zn = (z + (d == 2)) % L;
                            int i = idx3(x, y, z, L), j = idx3(xn, yn, zn, L), e = d * N + i;
                            double kv = K[e];
                            if (kv < min_K_inst) min_K_inst = kv;
                            if (kv > max_K_inst) max_K_inst = kv;
                            K_mean_out[e] += kv;
                            if (K_h1_out && pidx < half_prod) K_h1_out[e] += kv;
                            if (K_h2_out && pidx >= half_prod) K_h2_out[e] += kv;
                            double ce = q[4*i]*q[4*j]+q[4*i+1]*q[4*j+1]+q[4*i+2]*q[4*j+2]+q[4*i+3]*q[4*j+3];
                            c_mean_out[e] += ce;
                        }
                    }
                }
            }
        }
    }

    for (int i = 0; i < N; ++i) {
        double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
        if (ne > max_ne) max_ne = ne;
    }
    double inv_p = 1.0 / (double)n_prod_cyc;
    double inv_h1 = (n_h1 > 0) ? (1.0 / (double)n_h1) : 0.0;
    double inv_h2 = (n_h2 > 0) ? (1.0 / (double)n_h2) : 0.0;
    double min_K_mean = 1e9, max_K_mean = -1e9;
    for (int e = 0; e < M3; ++e) {
        K_mean_out[e] *= inv_p;
        c_mean_out[e] *= inv_p;
        if (K_h1_out) K_h1_out[e] *= inv_h1;
        if (K_h2_out) K_h2_out[e] *= inv_h2;
        if (K_mean_out[e] < min_K_mean) min_K_mean = K_mean_out[e];
        if (K_mean_out[e] > max_K_mean) max_K_mean = K_mean_out[e];
    }

    double QCq_cyc = QCq_s * inv_p, QCk_cyc = QCk_s * inv_p;
    double QHq_cyc = QHq_s * inv_p, QHk_cyc = QHk_s * inv_p;
    double QC_tot = QCq_cyc + QCk_cyc, QH_tot = QHq_cyc + QHk_cyc;
    double JQ_q = -QCq_cyc, JQ_k = -QCk_cyc, JQ_tot = -QC_tot;
    double Sig_med = Sig_s * inv_p;
    double dH_cyc = (H_prod_end - H_prod_start) * inv_p;
    double Sig_flow = (bC - bH) * JQ_tot;
    double clausius_agg = (mode == 0 || mode == 2) ? fabs((Sig_med + bH * dH_cyc) - Sig_flow) : 0.0;
    double clausius_err = (clausius_agg > max_clausius_cyc) ? clausius_agg : max_clausius_cyc;

    diag24[0]  = QCq_cyc;
    diag24[1]  = QCk_cyc;
    diag24[2]  = QHq_cyc;
    diag24[3]  = QHk_cyc;
    diag24[4]  = JQ_q;
    diag24[5]  = JQ_k;
    diag24[6]  = JQ_tot;
    diag24[7]  = Sig_med;
    diag24[8]  = Sig_flow;
    diag24[9]  = clausius_err;
    diag24[10] = max_fl;
    diag24[11] = dH_cyc;
    diag24[12] = (n_h1 > 0) ? (JQ_h1 / (double)n_h1) : 0.0;
    diag24[13] = (n_h2 > 0) ? (JQ_h2 / (double)n_h2) : 0.0;
    diag24[14] = min_K_mean;
    diag24[15] = max_K_mean;
    diag24[16] = min_K_inst;
    diag24[17] = max_K_inst;
    diag24[18] = max_ne;
    diag24[19] = (tot_k > 0.0) ? (acc_k / tot_k) : 0.0;
    diag24[20] = bC;
    diag24[21] = bH;
    diag24[22] = (1.0 / bH) * Sig_flow; /* P_rev_cyc */
    diag24[23] = QH_tot;

    free(q); free(K); free(bond_cold);
}

/* ---------------- Stage 99 MALA-CLR vs Symmetric MH Equilibrium Verifier ----------------
 * Implements exact Metropolis-Adjusted CliffordCLR Langevin (MALA-CLR) with state-dependent
 * positive mobility M(K) = eta * R_SU2(K) and exact Hastings correction, comparing equilibrium
 * <K>, <c>, and Kahan First Law directly against symmetric MH on uniform L=8 lattice! */
void verify_mala_clr_equiv_cb12b(
    int L, double beta, double kappa_K, double eta_clr, double tau_mala,
    int use_mala, int n_eq, int n_prod, uint32_t k0, uint32_t k1, double *out8
) {
    init_utab();
    const int N = L * L * L, M3 = 3 * N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * (size_t)M3);
    for (int i = 0; i < N; ++i) { q[4*i] = 1.0; q[4*i+1] = q[4*i+2] = q[4*i+3] = 0.0; }
    for (int e = 0; e < M3; ++e) K[e] = 1.35;
    const double K_MIN = 0.02, K_MAX = 19.5;
    const double sig_rw = 0.40 / sqrt(1.0 + 4.0 * kappa_K);
    double sum_K = 0.0, sum_c = 0.0, max_fl = 0.0, acc = 0.0, tot = 0.0;
    uint32_t sw = 0;

    for (int cyc = 0; cyc < n_eq + n_prod; ++cyc) {
        int in_p = (cyc >= n_eq);
        double H0 = in_p ? total_joint_H_kahan(L, kappa_K, 0.0, NULL, q, K) : 0.0;
        double dQ = 0.0, dQ_c = 0.0;
        for (int par = 0; par < 2; ++par) {
            for (int x = 0; x < L; ++x) {
                int xp = (x+1==L)?0:x+1, xm = (x==0)?L-1:x-1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y+1==L)?0:y+1, ym = (y==0)?L-1:y-1;
                    for (int z = 0; z < L; ++z) {
                        if (((x+y+z)&1) != par) continue;
                        int zp = (z+1==L)?0:z+1, zm = (z==0)?L-1:z-1;
                        int i = idx3(x,y,z,L), ixp=idx3(xp,y,z,L), ixm=idx3(xm,y,z,L);
                        int iyp=idx3(x,yp,z,L), iym=idx3(x,ym,z,L), izp=idx3(x,y,zp,L), izm=idx3(x,y,zm,L);
                        double h[4];
                        for (int c = 0; c < 4; ++c)
                            h[c] = K[i]*q[4*ixp+c]+K[ixm]*q[4*ixm+c]+K[N+i]*q[4*iyp+c]+K[N+iym]*q[4*iym+c]+K[2*N+i]*q[4*izp+c]+K[2*N+izm]*q[4*izm+c];
                        double hn = sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]+h[3]*h[3]);
                        double od = q[4*i]*h[0]+q[4*i+1]*h[1]+q[4*i+2]*h[2]+q[4*i+3]*h[3];
                        double qn[4], hh[4] = {1,0,0,0};
                        if (hn > 1e-14) for (int c = 0; c < 4; ++c) hh[c] = h[c]/hn;
                        uint32_t sctr = 0;
                        sample_s3_gibbs_wood(beta*hn, hh, k0, k1, sw, (uint32_t)i, &sctr, qn);
                        double nd = qn[0]*h[0]+qn[1]*h[1]+qn[2]*h[2]+qn[3]*h[3];
                        kahan_add(-(nd - od), &dQ, &dQ_c);
                        for (int c = 0; c < 4; ++c) q[4*i+c] = qn[c];
                    }
                }
            }
        }
        sw++;
        for (int par = 0; par < 2; ++par) {
            for (int d = 0; d < 3; ++d) {
                for (int x = 0; x < L; ++x) {
                    int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                    for (int y = 0; y < L; ++y) {
                        int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                        for (int z = 0; z < L; ++z) {
                            if (((x+y+z)&1) != par) continue;
                            int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                            int i=idx3(x,y,z,L), e=d*N+i;
                            int j=(d==0)?idx3(xp,y,z,L):((d==1)?idx3(x,yp,z,L):idx3(x,y,zp,L));
                            double ce = q[4*i]*q[4*j]+q[4*i+1]*q[4*j+1]+q[4*i+2]*q[4*j+2]+q[4*i+3]*q[4*j+3];
                            double ns = (kappa_K > 0.0) ? (K[d*N+idx3(xp,y,z,L)]+K[d*N+idx3(xm,y,z,L)]+K[d*N+idx3(x,yp,z,L)]+K[d*N+idx3(x,ym,z,L)]+K[d*N+idx3(x,y,zp,L)]+K[d*N+idx3(x,y,zm,L)]) : 0.0;
                            double kold = K[e];
                            for (int t = 0; t < 4; ++t) {
                                uint32_t r[4];
                                philox4x32_10((uint32_t)e, sw, (uint32_t)t, 0x77u, k0, k1, r);
                                double g = sqrt(-2.0 * log(u01(r[0]))) * cos(2.0 * M_PI * u01(r[1]));
                                tot += 1.0;
                                if (!use_mala) {
                                    double knew = kold + sig_rw * g;
                                    if (knew > K_MIN && knew < K_MAX) {
                                        double dk = knew - kold;
                                        double dE = (U_clr_fast_cb12b(knew) - U_clr_fast_cb12b(kold)) - dk * ce;
                                        if (kappa_K > 0.0) dE += 0.5*kappa_K*(6.0*(knew*knew-kold*kold)-2.0*dk*ns);
                                        if (dE <= 0.0 || log(u01(r[2])) < -beta * dE) {
                                            kold = knew; acc += 1.0; kahan_add(dE, &dQ, &dQ_c);
                                        }
                                    }
                                } else {
                                    /* MALA-CLR with mobility M(K) = eta_clr * R_SU2(K) */
                                    double R0 = bessel_R_su2(kold), M0 = eta_clr * R0;
                                    double Mp0 = eta_clr * bessel_Rp_su2(kold);
                                    double grad0 = F6_exact(kold) - ce + kappa_K * (6.0 * kold - ns);
                                    double mu0 = kold - tau_mala * M0 * grad0 + (tau_mala / beta) * Mp0;
                                    double v0 = 2.0 * tau_mala * M0 / beta;
                                    double knew = mu0 + sqrt(v0) * g;
                                    if (knew > K_MIN && knew < K_MAX) {
                                        double R1 = bessel_R_su2(knew), M1 = eta_clr * R1;
                                        double Mp1 = eta_clr * bessel_Rp_su2(knew);
                                        double grad1 = F6_exact(knew) - ce + kappa_K * (6.0 * knew - ns);
                                        double mu1 = knew - tau_mala * M1 * grad1 + (tau_mala / beta) * Mp1;
                                        double v1 = 2.0 * tau_mala * M1 / beta;
                                        double dk = knew - kold;
                                        double dE = (U_clr_fast_cb12b(knew) - U_clr_fast_cb12b(kold)) - dk * ce;
                                        if (kappa_K > 0.0) dE += 0.5*kappa_K*(6.0*(knew*knew-kold*kold)-2.0*dk*ns);
                                        double log_q_rev = -0.5 * log(v1) - 0.5 * (kold - mu1)*(kold - mu1) / v1;
                                        double log_q_fwd = -0.5 * log(v0) - 0.5 * (knew - mu0)*(knew - mu0) / v0;
                                        double log_alpha = -beta * dE + log_q_rev - log_q_fwd;
                                        if (log_alpha >= 0.0 || log(u01(r[2])) < log_alpha) {
                                            kold = knew; acc += 1.0; kahan_add(dE, &dQ, &dQ_c);
                                        }
                                    }
                                }
                            }
                            K[e] = kold;
                        }
                    }
                }
            }
        }
        sw++;
        if (in_p) {
            double H1 = total_joint_H_kahan(L, kappa_K, 0.0, NULL, q, K);
            double fl = fabs((H1 - H0) - dQ);
            if (fl > max_fl) max_fl = fl;
            double ks = 0.0;
            for (int e = 0; e < M3; ++e) ks += K[e];
            sum_K += ks / (double)M3;
            sum_c += total_spin_align_kahan(L, q) / (double)M3;
        }
    }
    out8[0] = sum_K / (double)n_prod;
    out8[1] = sum_c / (double)n_prod;
    out8[2] = max_fl;
    out8[3] = acc / fmax(tot, 1.0);
    free(q); free(K);
}

/* ---------------- Helper: One Thermal Sweep at Uniform (beta, lam) ---------------- */
static double uniform_thermal_sweep(
    int L, double beta, double lam, double kappa_K, int living_K,
    uint32_t k0, uint32_t k1, uint32_t sw_ctr, double *q, double *K, double *min_K_io
) {
    const int N = L * L * L;
    const double sig_k = 0.45 / sqrt(1.0 + 4.0 * kappa_K);
    const double K_MIN = 0.02, K_MAX = 19.5;
    double dq = 0.0, dq_c = 0.0;

    for (int par = 0; par < 2; ++par) {
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                for (int z = 0; z < L; ++z) {
                    if (((x + y + z) & 1) != par) continue;
                    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                    int i = idx3(x, y, z, L);
                    int ixp=idx3(xp,y,z,L), ixm=idx3(xm,y,z,L);
                    int iyp=idx3(x,yp,z,L), iym=idx3(x,ym,z,L);
                    int izp=idx3(x,y,zp,L), izm=idx3(x,y,zm,L);
                    double kxp = K[i] + lam, kxm = K[ixm] + lam;
                    double kyp = K[N+i] + lam, kym = K[N+iym] + lam;
                    double kzp = K[2*N+i] + lam, kzm = K[2*N+izm] + lam;
                    double h[4];
                    for (int c = 0; c < 4; ++c) {
                        h[c] = kxp*q[4*ixp+c] + kxm*q[4*ixm+c]
                             + kyp*q[4*iyp+c] + kym*q[4*iym+c]
                             + kzp*q[4*izp+c] + kzm*q[4*izm+c];
                    }
                    double hn = sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]+h[3]*h[3]);
                    double od = q[4*i]*h[0]+q[4*i+1]*h[1]+q[4*i+2]*h[2]+q[4*i+3]*h[3];
                    double qn[4], hh[4] = {1.0, 0.0, 0.0, 0.0};
                    if (hn > 1e-14) { for (int c = 0; c < 4; ++c) hh[c] = h[c] / hn; }
                    uint32_t sctr = 0;
                    sample_s3_gibbs_wood(beta * hn, hh, k0, k1, sw_ctr, (uint32_t)i, &sctr, qn);
                    double nd = qn[0]*h[0]+qn[1]*h[1]+qn[2]*h[2]+qn[3]*h[3];
                    kahan_add(-(nd - od), &dq, &dq_c);
                    for (int c = 0; c < 4; ++c) q[4*i+c] = qn[c];
                }
            }
        }
    }
    if (living_K) {
        for (int par = 0; par < 2; ++par) {
            for (int d = 0; d < 3; ++d) {
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                        for (int z = 0; z < L; ++z) {
                            if (((x + y + z) & 1) != par) continue;
                            int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                            int i = idx3(x, y, z, L), e = d * N + i;
                            int j = (d == 0) ? idx3(xp,y,z,L) : ((d == 1) ? idx3(x,yp,z,L) : idx3(x,y,zp,L));
                            double ce = q[4*i]*q[4*j]+q[4*i+1]*q[4*j+1]+q[4*i+2]*q[4*j+2]+q[4*i+3]*q[4*j+3];
                            double ns = 0.0;
                            if (kappa_K > 0.0) {
                                ns = K[d*N+idx3(xp,y,z,L)] + K[d*N+idx3(xm,y,z,L)]
                                   + K[d*N+idx3(x,yp,z,L)] + K[d*N+idx3(x,ym,z,L)]
                                   + K[d*N+idx3(x,y,zp,L)] + K[d*N+idx3(x,y,zm,L)];
                            }
                            double kold = K[e];
                            for (int t = 0; t < 4; ++t) {
                                uint32_t r[4];
                                philox4x32_10((uint32_t)e, sw_ctr, (uint32_t)t, 0x99u, k0, k1, r);
                                double g = sqrt(-2.0 * log(u01(r[0]))) * cos(2.0 * M_PI * u01(r[1]));
                                double knew = kold + sig_k * g;
                                if (knew > K_MIN && knew < K_MAX) {
                                    double dk = knew - kold;
                                    double dE = (U_clr_fast_cb12b(knew) - U_clr_fast_cb12b(kold)) - dk * ce;
                                    if (kappa_K > 0.0) {
                                        dE += 0.5 * kappa_K * (6.0*(knew*knew - kold*kold) - 2.0*dk*ns);
                                    }
                                    if (dE <= 0.0 || log(u01(r[2])) < -beta * dE) {
                                        kold = knew;
                                        kahan_add(dE, &dq, &dq_c);
                                    }
                                }
                            }
                            K[e] = kold;
                            if (kold < *min_K_io) *min_K_io = kold;
                        }
                    }
                }
            }
        }
    }
    return dq;
}

/* ---------------- Pillar 2A/2B/2C: Exact 4-Stroke 2-Bath Cyclic Living Machine ----------------
 * mode = 0 (FRIDGE): Cold ramp lam_hi -> lam_lo (Q_c > 0), warm isochore, Hot ramp lam_lo -> lam_hi, cool isochore.
 * mode = 1 (ENGINE): Hot ramp lam_hi -> lam_lo (Q_h > 0), cool isochore, Cold ramp lam_lo -> lam_hi, warm isochore.
 */
void run_cyclic_machine_2bath_cb12b(
    int L, double beta_h, double delta, double lam_lo, double lam_hi, double kappa_K,
    int living_K, int mode, int n_ramp, int sw_step, int n_warm, int n_cyc, double K_init,
    uint32_t k0, uint32_t k1, double *out16
) {
    init_utab();
    const int N = L * L * L, M3 = 3 * N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * (size_t)M3);
    for (int i = 0; i < N; ++i) { q[4*i] = 1.0; q[4*i+1] = q[4*i+2] = q[4*i+3] = 0.0; }
    for (int e = 0; e < M3; ++e) K[e] = K_init;

    const double bC = beta_h * (1.0 + delta), bH = beta_h;
    const double b1 = (mode == 0) ? bC : bH;
    const double b2 = (mode == 0) ? bH : bC;
    uint32_t sw = 0;
    double lam = lam_hi, min_K = K_init;
    for (int s = 0; s < 120; ++s) {
        (void)uniform_thermal_sweep(L, b1, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K);
    }

    double Qc_s = 0.0, Qh_s = 0.0, Won_s = 0.0, dH_s = 0.0;
    double Klo_s = 0.0, Khi_s = 0.0, max_fl = 0.0, max_ne = 0.0;
    double lowK_cnt = 0.0, lowK_tot = 0.0;
    double Won_h1 = 0.0, Won_h2 = 0.0;
    int half_cyc = n_cyc / 2, nh1 = 0, nh2 = 0;

    for (int cyc = 0; cyc < n_warm + n_cyc; ++cyc) {
        double H0 = total_joint_H_kahan(L, kappa_K, lam, NULL, q, K);
        double Qc = 0.0, Qc_c = 0.0, Qh = 0.0, Qh_c = 0.0, Won = 0.0, Won_c = 0.0;
        /* Stroke 1: ramp lam_hi -> lam_lo at b1 */
        for (int k = 0; k < n_ramp; ++k) {
            double lnew = lam_hi + (lam_lo - lam_hi) * (double)(k + 1) / (double)n_ramp;
            double dw = -(lnew - lam) * total_spin_align_kahan(L, q);
            kahan_add(dw, &Won, &Won_c);
            lam = lnew;
            for (int s = 0; s < sw_step; ++s) {
                double dq = uniform_thermal_sweep(L, b1, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K);
                if (mode == 0) kahan_add(dq, &Qc, &Qc_c); else kahan_add(dq, &Qh, &Qh_c);
            }
        }
        double klo = 0.0;
        for (int e = 0; e < M3; ++e) {
            klo += K[e];
            if (cyc >= n_warm) { if (K[e] < 0.20) lowK_cnt += 1.0; lowK_tot += 1.0; }
        }
        klo /= (double)M3;
        /* Stroke 2: isochoric thermalize at b2 */
        for (int s = 0; s < sw_step * 3; ++s) {
            double dq = uniform_thermal_sweep(L, b2, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K);
            if (mode == 0) kahan_add(dq, &Qh, &Qh_c); else kahan_add(dq, &Qc, &Qc_c);
        }
        /* Stroke 3: ramp lam_lo -> lam_hi at b2 */
        for (int k = 0; k < n_ramp; ++k) {
            double lnew = lam_lo + (lam_hi - lam_lo) * (double)(k + 1) / (double)n_ramp;
            double dw = -(lnew - lam) * total_spin_align_kahan(L, q);
            kahan_add(dw, &Won, &Won_c);
            lam = lnew;
            for (int s = 0; s < sw_step; ++s) {
                double dq = uniform_thermal_sweep(L, b2, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K);
                if (mode == 0) kahan_add(dq, &Qh, &Qh_c); else kahan_add(dq, &Qc, &Qc_c);
            }
        }
        double khi = 0.0;
        for (int e = 0; e < M3; ++e) {
            khi += K[e];
            if (cyc >= n_warm) { if (K[e] < 0.20) lowK_cnt += 1.0; lowK_tot += 1.0; }
        }
        khi /= (double)M3;
        /* Stroke 4: isochoric return at b1 */
        for (int s = 0; s < sw_step * 3; ++s) {
            double dq = uniform_thermal_sweep(L, b1, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K);
            if (mode == 0) kahan_add(dq, &Qc, &Qc_c); else kahan_add(dq, &Qh, &Qh_c);
        }
        double H1 = total_joint_H_kahan(L, kappa_K, lam, NULL, q, K);
        double dH = H1 - H0;
        double fl = fabs(dH - (Qc + Qh + Won));
        if (fl > max_fl) max_fl = fl;
        if (cyc >= n_warm) {
            int pc = cyc - n_warm;
            Qc_s += Qc; Qh_s += Qh; Won_s += Won; dH_s += dH;
            Klo_s += klo; Khi_s += khi;
            if (pc < half_cyc) { Won_h1 += Won; nh1++; } else { Won_h2 += Won; nh2++; }
            for (int i = 0; i < N; ++i) {
                double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
                if (ne > max_ne) max_ne = ne;
            }
        }
    }
    double inv = 1.0 / (double)n_cyc;
    double Qc_m = Qc_s * inv, Qh_m = Qh_s * inv, Won_m = Won_s * inv, dH_m = dH_s * inv;
    double Sig_med = -bC * Qc_m - bH * Qh_m;
    /* Exact endpoint-drift-corrected entropy production:
     * Fridge (mode=0): Sig_flow = Sig_med + bH * dH = bH * (Won_m - Qc_m*(T_h/T_c - 1))
     * Engine (mode=1): Sig_flow = Sig_med + bC * dH = bC * (Qh_m*(1 - T_c/T_h) - (-Won_m)) */
    double Sig_flow = (mode == 0) ? (Sig_med + bH * dH_m) : (Sig_med + bC * dH_m);

    out16[0]  = Qc_m;
    out16[1]  = Qh_m;
    out16[2]  = Won_m;      /* Signed work done ON the system */
    out16[3]  = -Won_m;     /* Signed work extracted BY the system */
    out16[4]  = dH_m;
    out16[5]  = Sig_med;
    out16[6]  = Sig_flow;
    out16[7]  = max_fl;
    out16[8]  = Klo_s * inv;
    out16[9]  = Khi_s * inv;
    out16[10] = (Khi_s - Klo_s) * inv;
    out16[11] = (lowK_tot > 0.0) ? (lowK_cnt / lowK_tot) : 0.0; /* frac_K_lt_02 diagnostic */
    out16[12] = max_ne;
    out16[13] = bC;
    out16[14] = bH;
    out16[15] = (nh1 > 0 && nh2 > 0) ? fabs((Won_h2 / (double)nh2) - (Won_h1 / (double)nh1)) / fmax(0.5 * (fabs(Won_h1 / (double)nh1) + fabs(Won_h2 / (double)nh2)), 1e-12) : 0.0;

    free(q); free(K);
}

/* ---------------- Pillar 2D: Explicit 3-Bath Living (q, K) Heat Engine (T_c < T_m < T_h) ----------------
 * Visits:
 *   1. Hot bath (beta_h): ramp lam_hi -> lam_mid (absorbs Q_h > 0)
 *   2. Intermediate bath (beta_m): isochore + ramp lam_mid -> lam_lo (exchanges Q_m)
 *   3. Cold bath (beta_c): isochore + ramp lam_lo -> lam_hi (rejects Q_c < 0)
 *   4. Return isochore at beta_h (absorbs Q_h)
 * Exact 3-bath First Law: dH = Q_c + Q_m + Q_h - W_load
 * Exact 3-bath Second Law: Sig_flow = Sig_med + beta_c * dH = beta_c * [Q_h*(1-T_c/T_h) + Q_m*(1-T_c/T_m) - W_load] >= 0!
 */
void run_cyclic_machine_3bath_cb12b(
    int L, double beta_h, double beta_m, double beta_c,
    double lam_lo, double lam_mid, double lam_hi, double kappa_K,
    int living_K, int n_ramp_half, int sw_step, int n_warm, int n_cyc, double K_init,
    uint32_t k0, uint32_t k1, double *out16
) {
    init_utab();
    const int N = L * L * L, M3 = 3 * N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * (size_t)M3);
    for (int i = 0; i < N; ++i) { q[4*i] = 1.0; q[4*i+1] = q[4*i+2] = q[4*i+3] = 0.0; }
    for (int e = 0; e < M3; ++e) K[e] = K_init;

    uint32_t sw = 0;
    double lam = lam_hi, min_K = K_init;
    for (int s = 0; s < 120; ++s) {
        (void)uniform_thermal_sweep(L, beta_h, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K);
    }

    double Qc_s = 0.0, Qm_s = 0.0, Qh_s = 0.0, Won_s = 0.0, dH_s = 0.0, max_fl = 0.0, max_ne = 0.0;
    double Kmean_min = 1e9;
    for (int cyc = 0; cyc < n_warm + n_cyc; ++cyc) {
        double H0 = total_joint_H_kahan(L, kappa_K, lam, NULL, q, K);
        double Qc = 0.0, Qc_c = 0.0, Qm = 0.0, Qm_c = 0.0, Qh = 0.0, Qh_c = 0.0, Won = 0.0, Won_c = 0.0;
        /* 1. Hot bath: ramp lam_hi -> lam_mid */
        for (int k = 0; k < n_ramp_half; ++k) {
            double lnew = lam_hi + (lam_mid - lam_hi) * (double)(k + 1) / (double)n_ramp_half;
            kahan_add(-(lnew - lam) * total_spin_align_kahan(L, q), &Won, &Won_c);
            lam = lnew;
            for (int s = 0; s < sw_step; ++s)
                kahan_add(uniform_thermal_sweep(L, beta_h, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qh, &Qh_c);
        }
        /* 2. Intermediate bath: isochore + ramp lam_mid -> lam_lo */
        for (int s = 0; s < sw_step * 2; ++s)
            kahan_add(uniform_thermal_sweep(L, beta_m, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qm, &Qm_c);
        for (int k = 0; k < n_ramp_half; ++k) {
            double lnew = lam_mid + (lam_lo - lam_mid) * (double)(k + 1) / (double)n_ramp_half;
            kahan_add(-(lnew - lam) * total_spin_align_kahan(L, q), &Won, &Won_c);
            lam = lnew;
            for (int s = 0; s < sw_step; ++s)
                kahan_add(uniform_thermal_sweep(L, beta_m, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qm, &Qm_c);
        }
        double km_lo = 0.0; for (int e = 0; e < M3; ++e) km_lo += K[e]; km_lo /= (double)M3;
        /* 3. Cold bath: isochore + ramp lam_lo -> lam_hi */
        for (int s = 0; s < sw_step * 2; ++s)
            kahan_add(uniform_thermal_sweep(L, beta_c, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qc, &Qc_c);
        for (int k = 0; k < 2 * n_ramp_half; ++k) {
            double lnew = lam_lo + (lam_hi - lam_lo) * (double)(k + 1) / (double)(2 * n_ramp_half);
            kahan_add(-(lnew - lam) * total_spin_align_kahan(L, q), &Won, &Won_c);
            lam = lnew;
            for (int s = 0; s < sw_step; ++s)
                kahan_add(uniform_thermal_sweep(L, beta_c, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qc, &Qc_c);
        }
        /* 4. Hot bath return isochore */
        for (int s = 0; s < sw_step * 3; ++s)
            kahan_add(uniform_thermal_sweep(L, beta_h, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qh, &Qh_c);

        double H1 = total_joint_H_kahan(L, kappa_K, lam, NULL, q, K);
        double dH = H1 - H0;
        double fl = fabs(dH - (Qc + Qm + Qh + Won));
        if (fl > max_fl) max_fl = fl;
        if (cyc >= n_warm) {
            Qc_s += Qc; Qm_s += Qm; Qh_s += Qh; Won_s += Won; dH_s += dH;
            if (km_lo < Kmean_min) Kmean_min = km_lo;
            for (int i = 0; i < N; ++i) {
                double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
                if (ne > max_ne) max_ne = ne;
            }
        }
    }
    double inv = 1.0 / (double)n_cyc;
    double Qc_m = Qc_s * inv, Qm_m = Qm_s * inv, Qh_m = Qh_s * inv, W_load = -Won_s * inv, dH_m = dH_s * inv;
    double Sig_med = -beta_c * Qc_m - beta_m * Qm_m - beta_h * Qh_m;
    double Sig_flow = Sig_med + beta_c * dH_m;
    double rhs_bound = Qh_m * (1.0 - beta_h / beta_c) + Qm_m * (1.0 - beta_m / beta_c);
    double mb_id_err = fabs((rhs_bound - W_load) - (1.0 / beta_c) * Sig_flow);

    out16[0] = Qc_m; out16[1] = Qm_m; out16[2] = Qh_m; out16[3] = W_load;
    out16[4] = dH_m; out16[5] = Sig_med; out16[6] = Sig_flow; out16[7] = rhs_bound;
    out16[8] = mb_id_err; out16[9] = max_fl; out16[10] = Kmean_min; out16[11] = max_ne;
    out16[12] = beta_c; out16[13] = beta_m; out16[14] = beta_h; out16[15] = rhs_bound - W_load;

    free(q); free(K);
}

/* ---------------- Pillar 2D-Mixed: Single-Trajectory Compound (Fridge + Engine) Cycle ----------------
 * Runs a refrigerator sub-loop (absorbing W_maint > 0) immediately followed by a thermal-engine
 * sub-loop (extracting W_load > 0) on the SAME continuous (q, K) state trajectory at common (T_c, T_h),
 * tracking W_maint and W_load separately with exact per-compound-cycle Kahan First Law and exact
 * two-bath net work bound W_load - W_maint <= Q_h * (1 - T_c / T_h)! */
void run_cyclic_mixed_2bath_cb12b(
    int L, double beta_h, double delta_common,
    double lam_lo, double lam_hi, double kappa_K, int living_K,
    int n_ramp, int sw_step, int n_warm, int n_cyc, double K_init,
    uint32_t k0, uint32_t k1, double *out16
) {
    init_utab();
    const int N = L * L * L, M3 = 3 * N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * (size_t)M3);
    for (int i = 0; i < N; ++i) { q[4*i] = 1.0; q[4*i+1] = q[4*i+2] = q[4*i+3] = 0.0; }
    for (int e = 0; e < M3; ++e) K[e] = K_init;

    const double bC = beta_h * (1.0 + delta_common), bH = beta_h;
    uint32_t sw = 0;
    double lam = lam_hi, min_K = K_init;
    for (int s = 0; s < 120; ++s) {
        (void)uniform_thermal_sweep(L, bC, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K);
    }

    double Qc_s = 0.0, Qh_s = 0.0, Wm_s = 0.0, Wl_s = 0.0, dH_s = 0.0, max_fl = 0.0, max_ne = 0.0;
    double Kmean_min = 1e9;
    for (int cyc = 0; cyc < n_warm + n_cyc; ++cyc) {
        double H0 = total_joint_H_kahan(L, kappa_K, lam, NULL, q, K);
        double Qc = 0.0, Qc_c = 0.0, Qh = 0.0, Qh_c = 0.0;
        double Wm = 0.0, Wm_c = 0.0, Weng_on = 0.0, Weng_c = 0.0;
        /* Sub-loop A (Refrigeration stroke: cold expansion lam_hi->lam_lo, hot compression lam_lo->lam_hi) */
        for (int k = 0; k < n_ramp; ++k) {
            double lnew = lam_hi + (lam_lo - lam_hi) * (double)(k + 1) / (double)n_ramp;
            kahan_add(-(lnew - lam) * total_spin_align_kahan(L, q), &Wm, &Wm_c);
            lam = lnew;
            for (int s = 0; s < sw_step; ++s)
                kahan_add(uniform_thermal_sweep(L, bC, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qc, &Qc_c);
        }
        double km_a = 0.0; for (int e = 0; e < M3; ++e) km_a += K[e]; km_a /= (double)M3;
        for (int s = 0; s < sw_step * 3; ++s)
            kahan_add(uniform_thermal_sweep(L, bH, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qh, &Qh_c);
        for (int k = 0; k < n_ramp; ++k) {
            double lnew = lam_lo + (lam_hi - lam_lo) * (double)(k + 1) / (double)n_ramp;
            kahan_add(-(lnew - lam) * total_spin_align_kahan(L, q), &Wm, &Wm_c);
            lam = lnew;
            for (int s = 0; s < sw_step; ++s)
                kahan_add(uniform_thermal_sweep(L, bH, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qh, &Qh_c);
        }
        /* Sub-loop B (Engine stroke on SAME continuous trajectory at bH -> bC -> bH -> bC) */
        for (int k = 0; k < n_ramp; ++k) {
            double lnew = lam_hi + (lam_lo - lam_hi) * (double)(k + 1) / (double)n_ramp;
            kahan_add(-(lnew - lam) * total_spin_align_kahan(L, q), &Weng_on, &Weng_c);
            lam = lnew;
            for (int s = 0; s < sw_step; ++s)
                kahan_add(uniform_thermal_sweep(L, bH, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qh, &Qh_c);
        }
        double km_b = 0.0; for (int e = 0; e < M3; ++e) km_b += K[e]; km_b /= (double)M3;
        for (int s = 0; s < sw_step * 3; ++s)
            kahan_add(uniform_thermal_sweep(L, bC, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qc, &Qc_c);
        for (int k = 0; k < n_ramp; ++k) {
            double lnew = lam_lo + (lam_hi - lam_lo) * (double)(k + 1) / (double)n_ramp;
            kahan_add(-(lnew - lam) * total_spin_align_kahan(L, q), &Weng_on, &Weng_c);
            lam = lnew;
            for (int s = 0; s < sw_step; ++s)
                kahan_add(uniform_thermal_sweep(L, bC, lam, kappa_K, living_K, k0, k1, sw++, q, K, &min_K), &Qc, &Qc_c);
        }
        double H1 = total_joint_H_kahan(L, kappa_K, lam, NULL, q, K);
        double dH = H1 - H0;
        double Wload = -Weng_on;
        double fl = fabs(dH - (Qc + Qh + Wm - Wload));
        if (fl > max_fl) max_fl = fl;
        if (cyc >= n_warm) {
            Qc_s += Qc; Qh_s += Qh; Wm_s += Wm; Wl_s += Wload; dH_s += dH;
            double km_c = (km_a < km_b) ? km_a : km_b;
            if (km_c < Kmean_min) Kmean_min = km_c;
            for (int i = 0; i < N; ++i) {
                double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
                if (ne > max_ne) max_ne = ne;
            }
        }
    }
    double inv = 1.0 / (double)n_cyc;
    double Qc_m = Qc_s * inv, Qh_m = Qh_s * inv, Wm_m = Wm_s * inv, Wl_m = Wl_s * inv, dH_m = dH_s * inv;
    double Sig_med = -bC * Qc_m - bH * Qh_m;
    double Sig_flow = Sig_med + bC * dH_m;
    double rhs = Qh_m * (1.0 - bH / bC);
    double id_err = fabs((rhs - (Wl_m - Wm_m)) - (1.0 / bC) * Sig_flow);

    out16[0] = Qc_m; out16[1] = Qh_m; out16[2] = Wm_m; out16[3] = Wl_m;
    out16[4] = dH_m; out16[5] = Sig_med; out16[6] = Sig_flow; out16[7] = rhs;
    out16[8] = id_err; out16[9] = max_fl; out16[10] = Kmean_min; out16[11] = max_ne;
    out16[12] = bC; out16[13] = bH; out16[14] = Wl_m - Wm_m; out16[15] = rhs - (Wl_m - Wm_m);

    free(q); free(K);
}

/* ---------------- Pillar 3: Loaded Free 3D B=-1 Skyrmion Verlet Integrator ---------------- */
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

static void compute_s_site_dm(int L, const double *s3_dm, double *s_site) {
    const int N = L*L*L;
    for (int x=0;x<L;++x) {
        int xm = (x==0)?L-1:x-1;
        for (int y=0;y<L;++y) {
            int ym = (y==0)?L-1:y-1;
            for (int z=0;z<L;++z) {
                int zm = (z==0)?L-1:z-1;
                int i = idx3(x,y,z,L);
                double sum = s3_dm[0*N+i] + s3_dm[0*N+idx3(xm,y,z,L)]
                           + s3_dm[1*N+i] + s3_dm[1*N+idx3(x,ym,z,L)]
                           + s3_dm[2*N+i] + s3_dm[2*N+idx3(x,y,zm,L)];
                s_site[i] = sum / 6.0;
            }
        }
    }
}

static void eval_grad_loaded_cb12b(
    int L, double e4, double m2, double F_load, double W0_norm,
    const double *s3_dm, const double *s_site, const double *sin_y,
    const double *q, double *g, double *E2_out, double *E4_out, double *E0_out, double *Vload_out
) {
    const int N = L*L*L;
    memset(g, 0, sizeof(double)*4*(size_t)N);
    double E2=0.0, E4=0.0, E0=0.0, Vload=0.0;
    const double wp = 0.25 * e4;
    const double load_coeff = (F_load != 0.0) ? (F_load * ((double)L / (2.0 * M_PI)) / W0_norm) : 0.0;
    static const int pmu[3] = {0, 0, 1}, pnu[3] = {1, 2, 2};

    for (int x=0;x<L;++x) {
        int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
        for (int y=0;y<L;++y) {
            int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
            double sy_pot = load_coeff * sin_y[y];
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
                if (F_load != 0.0) {
                    Vload += sy_pot * (1.0 - qi[0]);
                    gi[0] -= sy_pot;
                }
                for (int d=0;d<3;++d) {
                    int j = n3[d];
                    const double *qj = &q[4*j];
                    double *gj = &g[4*j];
                    double se = s3_dm[d*N + i];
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
    *E2_out=E2; *E4_out=E4; *E0_out=E0; *Vload_out=Vload;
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

static double det4_cb12b(const double a[4], const double b[4], const double c[4], const double d[4]) {
    double s0=a[0]*b[1]-a[1]*b[0], s1=a[0]*b[2]-a[2]*b[0], s2=a[0]*b[3]-a[3]*b[0];
    double s3=a[1]*b[2]-a[2]*b[1], s4=a[1]*b[3]-a[3]*b[1], s5=a[2]*b[3]-a[3]*b[2];
    double c5=c[2]*d[3]-c[3]*d[2], c4=c[1]*d[3]-c[3]*d[1], c3=c[1]*d[2]-c[2]*d[1];
    double c2=c[0]*d[3]-c[3]*d[0], c1=c[0]*d[2]-c[2]*d[0], c0=c[0]*d[1]-c[1]*d[0];
    return s0*c5 - s1*c4 + s2*c3 + s3*c2 - s4*c1 + s5*c0;
}

static int tet_covers_target(const double *a, const double *b, const double *c, const double *d, const double *t) {
    double D = det4_cb12b(a, b, c, d);
    if (fabs(D) < 1e-15) return 0;
    double s = (D > 0.0) ? 1.0 : -1.0;
    if (s * det4_cb12b(t, b, c, d) <= 0.0) return 0;
    if (s * det4_cb12b(a, t, c, d) <= 0.0) return 0;
    if (s * det4_cb12b(a, b, t, d) <= 0.0) return 0;
    if (s * det4_cb12b(a, b, c, t) <= 0.0) return 0;
    return (D > 0.0) ? 1 : -1;
}

int compute_skyrmion_baryon_cb12b(int L, const double *q) {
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
                    vtx[0][0] = c0[0]; vtx[0][1] = c0[1]; vtx[0][2] = c0[2];
                    for (int k = 1; k <= 3; ++k) {
                        vtx[k][0] = vtx[k-1][0]; vtx[k][1] = vtx[k-1][1]; vtx[k][2] = vtx[k-1][2];
                        int ax = perms[p][k-1];
                        if (ax == 0) vtx[k][0] = xp;
                        else if (ax == 1) vtx[k][1] = yp;
                        else vtx[k][2] = zp;
                    }
                    int i0 = idx3(vtx[0][0], vtx[0][1], vtx[0][2], L);
                    int i1 = idx3(vtx[1][0], vtx[1][1], vtx[1][2], L);
                    int i2 = idx3(vtx[2][0], vtx[2][1], vtx[2][2], L);
                    int i3 = idx3(vtx[3][0], vtx[3][1], vtx[3][2], L);
                    B += sgn * tet_covers_target(&q[4*i0], &q[4*i1], &q[4*i2], &q[4*i3], tgt);
                }
            }
        }
    }
    return B;
}

static double skyrmion_y_centroid(int L, const double *q) {
    const double twopi_L = 2.0 * M_PI / (double)L;
    double sy = 0.0, cy = 0.0, wtot = 0.0;
    for (int x = 0; x < L; ++x)
        for (int y = 0; y < L; ++y) {
            double ang = twopi_L * (double)y, s = sin(ang), c = cos(ang);
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L);
                double w = 1.0 - q[4*i];
                if (w > 0.0) { sy += w * s; cy += w * c; wtot += w; }
            }
        }
    return (wtot > 1e-30) ? (atan2(sy, cy) / twopi_L) : 0.0;
}

void run_loaded_skyrmion_cb12b(
    int L, double e4, double m2, double F_load, const double *s3_dm, int living_inertia,
    const double *q_init, double dt, int n_steps,
    double *diag12 /* [0:y0, 1:ye, 2:dy, 3:Vload0, 4:Vloade, 5:W_load_sky,
                      6:dH_rel, 7:max_ne, 8:B0, 9:Be, 10:T_kin, 11:W0_norm] */
) {
    const int N = L*L*L;
    double *q = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *p = (double *)calloc(4*(size_t)N, sizeof(double));
    double *g = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *s_site = (double *)malloc(sizeof(double)*(size_t)N);
    double *sin_y = (double *)malloc(sizeof(double)*(size_t)L);
    memcpy(q, q_init, sizeof(double)*4*(size_t)N);
    compute_s_site_dm(L, s3_dm, s_site);
    double W0_norm = 0.0;
    for (int i = 0; i < N; ++i) W0_norm += (1.0 - q[4*i]);
    if (W0_norm < 1e-12) W0_norm = 1.0;
    for (int y = 0; y < L; ++y) sin_y[y] = sin(2.0 * M_PI * (double)y / (double)L);

    int B0 = compute_skyrmion_baryon_cb12b(L, q);
    double E2, E4, E0, Vload0;
    eval_grad_loaded_cb12b(L, e4, m2, F_load, W0_norm, s3_dm, s_site, sin_y, q, g, &E2, &E4, &E0, &Vload0);
    double H0 = E2 + E4 + E0 + Vload0;
    double y0 = skyrmion_y_centroid(L, q);

    for (int st = 0; st < n_steps; ++st) {
        for (int i = 0; i < N; ++i) {
            for (int c = 0; c < 4; ++c) p[4*i+c] -= 0.5 * dt * g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c = 0; c < 4; ++c) p[4*i+c] -= d * q[4*i+c];
            double invM = living_inertia ? s_site[i] : 1.0;
            s3_geodesic_can(&q[4*i], &p[4*i], invM, dt);
        }
        double Vcur;
        eval_grad_loaded_cb12b(L, e4, m2, F_load, W0_norm, s3_dm, s_site, sin_y, q, g, &E2, &E4, &E0, &Vcur);
        for (int i = 0; i < N; ++i) {
            for (int c = 0; c < 4; ++c) p[4*i+c] -= 0.5 * dt * g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c = 0; c < 4; ++c) p[4*i+c] -= d * q[4*i+c];
        }
    }
    double Vloade;
    eval_grad_loaded_cb12b(L, e4, m2, F_load, W0_norm, s3_dm, s_site, sin_y, q, g, &E2, &E4, &E0, &Vloade);
    double Tq = 0.0, max_ne = 0.0;
    for (int i = 0; i < N; ++i) {
        double invM = living_inertia ? s_site[i] : 1.0;
        Tq += 0.5 * invM * (p[4*i]*p[4*i]+p[4*i+1]*p[4*i+1]+p[4*i+2]*p[4*i+2]+p[4*i+3]*p[4*i+3]);
        double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
        if (ne > max_ne) max_ne = ne;
    }
    double He = Tq + E2 + E4 + E0 + Vloade;
    int Be = compute_skyrmion_baryon_cb12b(L, q);
    double ye = skyrmion_y_centroid(L, q);
    double dy = ye - y0;
    if (dy > 0.5 * L) dy -= L;
    if (dy < -0.5 * L) dy += L;

    diag12[0] = y0; diag12[1] = ye; diag12[2] = dy;
    diag12[3] = Vload0; diag12[4] = Vloade; diag12[5] = Vloade - Vload0;
    diag12[6] = fabs(He - H0) / fmax(fabs(H0), 1e-30);
    diag12[7] = max_ne; diag12[8] = (double)B0; diag12[9] = (double)Be;
    diag12[10] = Tq; diag12[11] = W0_norm;

    free(q); free(p); free(g); free(s_site); free(sin_y);
}
"""

C99_SHA256 = hashlib.sha256(C99_CB12B_SRC.encode("utf-8")).hexdigest()


def compile_thermo_engine(build_dir: Path | None = None) -> ctypes.CDLL:
    """Compile and load the CB-012B C99 shared library in system temp (never inside Git)."""
    if build_dir is None:
        build_dir = Path(tempfile.gettempdir()) / "cb012b_c99_cache"
    build_dir.mkdir(parents=True, exist_ok=True)
    tag = C99_SHA256[:16]
    c_path = build_dir / f"thermo_cb12b_{tag}.c"
    so_path = build_dir / f"thermo_cb12b_{tag}.so"
    if not so_path.exists():
        tmp_so = build_dir / f"thermo_cb12b_{tag}.{id(tag)}.tmp.so"
        c_path.write_text(C99_CB12B_SRC, encoding="utf-8")
        subprocess.run(
            [
                "cc", "-O3", "-std=c99", "-ffp-contract=off", "-Wall", "-Wextra", "-Werror",
                "-shared", "-fPIC", str(c_path), "-o", str(tmp_so), "-lm",
            ],
            check=True,
        )
        tmp_so.replace(so_path)
    lib = ctypes.CDLL(str(so_path))
    pd = ctypes.POINTER(ctypes.c_double)
    pi = ctypes.POINTER(ctypes.c_int)
    u32 = ctypes.c_uint32
    ci = ctypes.c_int
    cd = ctypes.c_double

    lib.U_clr_direct_gl_cb12b.argtypes = [cd]
    lib.U_clr_direct_gl_cb12b.restype = cd
    lib.U_clr_fast_cb12b.argtypes = [cd]
    lib.U_clr_fast_cb12b.restype = cd
    lib.verify_wood_s3_sampler_cb12b.argtypes = [cd, ci, u32, u32, pd]
    lib.run_living_two_bath_ness_cb12b.argtypes = [
        ci, cd, cd, cd, ci, cd, ci, ci, pi, pd, u32, u32, pd, pd, pd, pd, pd
    ]
    lib.verify_mala_clr_equiv_cb12b.argtypes = [
        ci, cd, cd, cd, cd, ci, ci, ci, u32, u32, pd
    ]
    lib.run_cyclic_machine_2bath_cb12b.argtypes = [
        ci, cd, cd, cd, cd, cd, ci, ci, ci, ci, ci, ci, cd, u32, u32, pd
    ]
    lib.run_cyclic_machine_3bath_cb12b.argtypes = [
        ci, cd, cd, cd, cd, cd, cd, cd, ci, ci, ci, ci, ci, cd, u32, u32, pd
    ]
    lib.run_cyclic_mixed_2bath_cb12b.argtypes = [
        ci, cd, cd, cd, cd, cd, ci, ci, ci, ci, ci, cd, u32, u32, pd
    ]
    lib.compute_skyrmion_baryon_cb12b.argtypes = [ci, pd]
    lib.compute_skyrmion_baryon_cb12b.restype = ci
    lib.run_loaded_skyrmion_cb12b.argtypes = [ci, cd, cd, cd, pd, ci, pd, cd, ci, pd]
    return lib
