"""CB-011 C99 shared-library engine (-O3 -std=c99 -Wall -Wextra -Werror):
  1. Wood (1994) exact S^3 von Mises-Fisher single-site Gibbs sampler + G0 verification kernel.
  2. Unified L=24 two-reservoir non-equilibrium SU(2) ≅ S^3 living heat engine with exact
     site-level local detailed balance, symmetric 2-sweep (RB, BR) clock cycles, per-sweep
     Kahan-compensated First Law verification, half-window stationarity, Stage 3A W_K / dU_CLR /
     dH_joint accounting, and bond-alignment readout for feed-forward controls.
  3. Single-field S^3 relativistic free-Skyrmion Verlet integrator + midpoint-corrected
     traveling-wave integrator with exact external drive-work quadrature W_drive = int d_t H dt.
  4. Closed canonical 5-stage 3-way Strang H(q, p, K, Pi) free-Skyrmion recoil integrator with
     exact trajectory-wide spectral (ik_y, Nyquist-zeroed) and 2nd-order FD momentum tracking.

Disjoint Philox-4x32-10 namespace: 0xCB11F000 (zero overlap with CB-001..CB-010 or scratch probes).
"""
from __future__ import annotations

import ctypes
import hashlib
import subprocess
from pathlib import Path

CB11_NS = 0xCB11F000


def make_cb11_philox_key(stage: int, block_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Deterministic disjoint Philox-4x32-10 key pair in namespace 0xCB11F000."""
    k0 = (CB11_NS ^ ((int(stage) & 0xFF) << 12) ^ (int(block_id) & 0xFFF)) & 0xFFFFFFFF
    k1 = (0x9E3779B9 ^ ((int(stage) & 0xFFFF) << 16) ^ ((int(block_id) & 0xFF) << 8) ^ (int(sub_id) & 0xFF)) & 0xFFFFFFFF
    return k0, k1


C_SOURCE_CB11 = r"""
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

/* Exact U_CLR(K) = integral_{K_ref}^K (k / (3 * R_SU2(k))) dk via 8-pt Gauss-Legendre */
static double U_clr_exact(double K, double K_ref) {
    static const double gx[8] = {
        -0.9602898564975363, -0.7966664774136267, -0.5255324099163290, -0.1834346424956498,
         0.1834346424956498,  0.5255324099163290,  0.7966664774136267,  0.9602898564975363
    };
    static const double gw[8] = {
        0.1012285362903763, 0.2223810344533745, 0.3137066458778873, 0.3626837833783620,
        0.3626837833783620, 0.3137066458778873, 0.2223810344533745, 0.1012285362903763
    };
    double mid = 0.5 * (K_ref + K), half = 0.5 * (K - K_ref), acc = 0.0;
    for (int i = 0; i < 8; ++i) {
        double k = mid + half * gx[i];
        acc += gw[i] * (k / (3.0 * bessel_R_su2(k)));
    }
    return half * acc;
}

/* ---------------- Exact Wood (1994) S^3 von Mises-Fisher Gibbs Sampler ---------------- */
static void sample_s3_gibbs_wood(
    double kappa, const double h_hat[4],
    uint32_t k0, uint32_t k1, uint32_t c_hi, uint32_t c_lo, uint32_t *sub_ctr,
    double q_out[4]
) {
    /* For S^{d-1} with d=4: d-1 = 3, Beta((d-1)/2, (d-1)/2) = Beta(1.5, 1.5).
     * Numerically stable form b = (d-1) / (2*kappa + sqrt(4*kappa^2 + (d-1)^2)). */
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

/* G0 verification kernel for Wood (1994) S^3 sampler:
 * tests mean(t), mean(t^2), orthogonal isotropy cov, and max unit-norm error! */
void verify_wood_s3_sampler_cb11(
    double kappa, int n_samples, uint32_t k0, uint32_t k1,
    double *out7 /* [mean_t, mean_t2, max_orth_mean, max_orth_var_err, max_orth_cov, max_norm_err, se_t] */
) {
    /* Use non-axis-aligned unit h_hat = (0.5, 0.5, 0.5, 0.5) + orthonormal complement basis */
    const double h[4]  = { 0.5,  0.5,  0.5,  0.5};
    const double e1[4] = { 0.5, -0.5,  0.5, -0.5};
    const double e2[4] = { 0.5,  0.5, -0.5, -0.5};
    const double e3[4] = { 0.5, -0.5, -0.5,  0.5};
    double st = 0.0, st2 = 0.0, m[3] = {0,0,0}, vv[3] = {0,0,0}, cc[3] = {0,0,0};
    double max_ne = 0.0;
    for (int i = 0; i < n_samples; ++i) {
        double q[4];
        uint32_t sub = 0;
        sample_s3_gibbs_wood(kappa, h, k0, k1, 0u, (uint32_t)i, &sub, q);
        double ne = fabs(sqrt(q[0]*q[0]+q[1]*q[1]+q[2]*q[2]+q[3]*q[3]) - 1.0);
        if (ne > max_ne) max_ne = ne;
        double t = q[0]*h[0] + q[1]*h[1] + q[2]*h[2] + q[3]*h[3];
        double u1 = q[0]*e1[0]+q[1]*e1[1]+q[2]*e1[2]+q[3]*e1[3];
        double u2 = q[0]*e2[0]+q[1]*e2[1]+q[2]*e2[2]+q[3]*e2[3];
        double u3 = q[0]*e3[0]+q[1]*e3[1]+q[2]*e3[2]+q[3]*e3[3];
        st += t; st2 += t * t;
        m[0] += u1; m[1] += u2; m[2] += u3;
        vv[0] += u1*u1; vv[1] += u2*u2; vv[2] += u3*u3;
        cc[0] += u1*u2; cc[1] += u1*u3; cc[2] += u2*u3;
    }
    double inv = 1.0 / (double)n_samples;
    double mt = st * inv, mt2 = st2 * inv;
    double exp_orth_var = (1.0 - mt2) / 3.0;
    double max_om = 0.0, max_ove = 0.0, max_oc = 0.0;
    for (int j = 0; j < 3; ++j) {
        double om = fabs(m[j] * inv);
        double ove = fabs(vv[j] * inv - exp_orth_var);
        double oc = fabs(cc[j] * inv);
        if (om > max_om) max_om = om;
        if (ove > max_ove) max_ove = ove;
        if (oc > max_oc) max_oc = oc;
    }
    double var_t = fmax(0.0, mt2 - mt * mt);
    out7[0] = mt; out7[1] = mt2; out7[2] = max_om; out7[3] = max_ove;
    out7[4] = max_oc; out7[5] = max_ne; out7[6] = sqrt(var_t * inv);
}

/* ---------------- Kahan Compensated Total Spin Energy ---------------- */
static inline void kahan_add(double val, double *sum, double *comp) {
    double y = val - *comp;
    double t = *sum + y;
    *comp = (t - *sum) - y;
    *sum = t;
}

static double total_spin_energy_kahan(int L, const double *q, const double *K) {
    const int N = L * L * L;
    double sum = 0.0, comp = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int i = idx3(x, y, z, L);
                int n3[3] = {idx3(xp, y, z, L), idx3(x, yp, z, L), idx3(x, y, zp, L)};
                const double *qi = &q[4*i];
                for (int d = 0; d < 3; ++d) {
                    const double *qj = &q[4*n3[d]];
                    double dot = qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3];
                    kahan_add(-K[d*N + i] * dot, &sum, &comp);
                }
            }
        }
    }
    return sum;
}

/* ---------------- Two-Reservoir Non-Equilibrium SU(2) Living Heat Engine ----------------
 * Fundamental clock unit: 1 symmetric cycle = 2 full checkerboard sweeps (RB followed by BR).
 * For Stage 3A (living_K=1): each epoch runs `cycles_per_ep` symmetric cycles (default 2 => 4 sweeps),
 * then updates K_e via CliffordCLR and explicitly accounts W_K, dU_CLR, and dH_joint_CLR.
 * For Stage 3B (living_K=0): holds prepared K_init fixed (`W_K == 0` exact!), checks per-sweep
 * Kahan-compensated microscopic First Law on EVERY SINGLE SWEEP, and tracks half-window stationarity
 * of K_core and J_Q, plus mean bond alignment c_mean_out[3N] for feed-forward controls. */
void run_two_reservoir_su2_cb11(
    int L, double K_eq, double eta, int cycles_per_ep, int n_ep_eq, int n_ep_prod,
    int living_K,
    const double *site_beta, const int *site_cold,
    const double *g_src_3N, const double *K_init_3N,
    uint32_t key0, uint32_t key1,
    double *K_mean_out,   /* 3N */
    double *K_h1_out,     /* 3N optional (NULL allowed): first-half production mean of K */
    double *c_mean_out,   /* 3N: mean bond dot product q_i.q_j over production */
    double *diag20        /* [0:Q_C_cyc, 1:Q_H_cyc, 2:J_Q_cyc, 3:Sigma_med_cyc, 4:Sigma_flow_cyc,
                              5:clausius_err, 6:max_fl_sweep_err, 7:dE_prod_cyc,
                              8:J_Q_h1, 9:J_Q_h2, 10:K_core_h1, 11:K_core_h2,
                              12:min_K, 13:max_K, 14:W_K_ep, 15:dU_clr_ep, 16:dH_joint_clr_ep,
                              17:beta_C_mean, 18:beta_H_mean, 19:max_q_norm_err] */
) {
    const int N = L * L * L, M3 = 3 * N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * (size_t)M3);
    double *c_ep = (double *)calloc((size_t)M3, sizeof(double));
    memset(K_mean_out, 0, sizeof(double) * (size_t)M3);
    if (K_h1_out) memset(K_h1_out, 0, sizeof(double) * (size_t)M3);
    memset(c_mean_out, 0, sizeof(double) * (size_t)M3);
    for (int i = 0; i < N; ++i) { q[4*i] = 1.0; q[4*i+1] = q[4*i+2] = q[4*i+3] = 0.0; }
    if (K_init_3N) memcpy(K, K_init_3N, sizeof(double) * (size_t)M3);
    else for (int e = 0; e < M3; ++e) K[e] = K_eq;

    /* Identify representative beta_C and beta_H */
    double bC_sum = 0.0, bH_sum = 0.0; int nC = 0, nH = 0;
    for (int i = 0; i < N; ++i) {
        if (site_cold[i]) { bC_sum += site_beta[i]; nC++; }
        else { bH_sum += site_beta[i]; nH++; }
    }
    double beta_C_m = (nC > 0) ? (bC_sum / nC) : 0.0;
    double beta_H_m = (nH > 0) ? (bH_sum / nH) : 0.0;

    int tot_ep = n_ep_eq + n_ep_prod;
    int half_prod = n_ep_prod / 2;
    double QC_sum = 0.0, QC_comp = 0.0, QH_sum = 0.0, QH_comp = 0.0;
    double Sig_sum = 0.0, Sig_comp = 0.0;
    double JQ_h1 = 0.0, JQ_h2 = 0.0;
    double KC_h1 = 0.0, KC_h2 = 0.0;
    int n_h1_cyc = 0, n_h2_cyc = 0, n_h1_ep = 0, n_h2_ep = 0;
    double WK_tot = 0.0, dU_tot = 0.0, dHj_tot = 0.0;
    double max_fl_sw = 0.0, min_K = 1e9, max_K = -1e9, max_ne = 0.0;
    double E_prod_start = 0.0, E_prod_end = 0.0;
    int sw_global = 0;

    for (int ep = 0; ep < tot_ep; ++ep) {
        memset(c_ep, 0, sizeof(double) * (size_t)M3);
        int in_prod = (ep >= n_ep_eq);
        int prod_idx = ep - n_ep_eq;
        if (ep == n_ep_eq) E_prod_start = total_spin_energy_kahan(L, q, K);

        for (int cyc = 0; cyc < cycles_per_ep; ++cyc) {
            double cyc_QC = 0.0, cyc_QC_c = 0.0;
            double cyc_QH = 0.0, cyc_QH_c = 0.0;
            double cyc_Sig = 0.0, cyc_Sig_c = 0.0;
            /* 1 symmetric cycle = 2 full checkerboard sweeps: RB (sub=0) then BR (sub=1) */
            for (int sub = 0; sub < 2; ++sub) {
                double E_sw0 = total_spin_energy_kahan(L, q, K);
                double sw_QC = 0.0, sw_QC_c = 0.0;
                double sw_QH = 0.0, sw_QH_c = 0.0;
                double sw_Sig = 0.0, sw_Sig_c = 0.0;
                int p_ord[2] = {sub, 1 - sub};
                for (int pi = 0; pi < 2; ++pi) {
                    int par = p_ord[pi];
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
                                double kxp=K[0*N+i], kxm=K[0*N+ixm];
                                double kyp=K[1*N+i], kym=K[1*N+iym];
                                double kzp=K[2*N+i], kzm=K[2*N+izm];
                                double h[4];
                                for (int c = 0; c < 4; ++c) {
                                    h[c] = kxp*q[4*ixp+c] + kxm*q[4*ixm+c]
                                         + kyp*q[4*iyp+c] + kym*q[4*iym+c]
                                         + kzp*q[4*izp+c] + kzm*q[4*izm+c];
                                }
                                double hn = sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]+h[3]*h[3]);
                                double bi = site_beta[i];
                                double old_dot = q[4*i]*h[0]+q[4*i+1]*h[1]+q[4*i+2]*h[2]+q[4*i+3]*h[3];
                                double q_new[4];
                                uint32_t sub_ctr = 0;
                                if (hn > 1e-14) {
                                    double hh[4] = {h[0]/hn, h[1]/hn, h[2]/hn, h[3]/hn};
                                    sample_s3_gibbs_wood(bi * hn, hh, key0, key1, (uint32_t)sw_global, (uint32_t)i, &sub_ctr, q_new);
                                } else {
                                    double hh[4] = {1.0, 0.0, 0.0, 0.0};
                                    sample_s3_gibbs_wood(0.0, hh, key0, key1, (uint32_t)sw_global, (uint32_t)i, &sub_ctr, q_new);
                                }
                                double new_dot = q_new[0]*h[0]+q_new[1]*h[1]+q_new[2]*h[2]+q_new[3]*h[3];
                                double dQi = -(new_dot - old_dot);
                                if (site_cold[i]) kahan_add(dQi, &sw_QC, &sw_QC_c);
                                else kahan_add(dQi, &sw_QH, &sw_QH_c);
                                kahan_add(-bi * dQi, &sw_Sig, &sw_Sig_c);
                                for (int c = 0; c < 4; ++c) q[4*i+c] = q_new[c];
                            }
                        }
                    }
                }
                double E_sw1 = total_spin_energy_kahan(L, q, K);
                double fl_sw = fabs((E_sw1 - E_sw0) - (sw_QC + sw_QH));
                if (fl_sw > max_fl_sw) max_fl_sw = fl_sw;

                kahan_add(sw_QC, &cyc_QC, &cyc_QC_c);
                kahan_add(sw_QH, &cyc_QH, &cyc_QH_c);
                kahan_add(sw_Sig, &cyc_Sig, &cyc_Sig_c);

                /* Accumulate bond alignment for CLR / feed-forward readout */
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1;
                        for (int z = 0; z < L; ++z) {
                            int zp = (z + 1 == L) ? 0 : z + 1;
                            int i = idx3(x, y, z, L);
                            int n3[3] = {idx3(xp,y,z,L), idx3(x,yp,z,L), idx3(x,y,zp,L)};
                            const double *qi = &q[4*i];
                            for (int d = 0; d < 3; ++d) {
                                const double *qj = &q[4*n3[d]];
                                double dot = qi[0]*qj[0]+qi[1]*qj[1]+qi[2]*qj[2]+qi[3]*qj[3];
                                c_ep[d*N+i] += dot;
                                if (in_prod) c_mean_out[d*N+i] += dot;
                            }
                        }
                    }
                }
                sw_global++;
            }
            if (in_prod) {
                kahan_add(cyc_QC, &QC_sum, &QC_comp);
                kahan_add(cyc_QH, &QH_sum, &QH_comp);
                kahan_add(cyc_Sig, &Sig_sum, &Sig_comp);
                if (prod_idx < half_prod) { JQ_h1 += -cyc_QC; n_h1_cyc++; }
                else { JQ_h2 += -cyc_QC; n_h2_cyc++; }
            }
        }
        /* Stage 3A living CliffordCLR bond update with full W_K / dU_CLR / dH_joint accounting */
        if (living_K) {
            double inv_sw = 1.0 / (double)(2 * cycles_per_ep);
            double ep_WK = 0.0, ep_dU = 0.0;
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int i = idx3(x, y, z, L);
                        int n3[3] = {idx3(xp,y,z,L), idx3(x,yp,z,L), idx3(x,y,zp,L)};
                        const double *qi = &q[4*i];
                        for (int d = 0; d < 3; ++d) {
                            int e = d * N + i;
                            double ce = c_ep[e] * inv_sw;
                            double ge = g_src_3N ? g_src_3N[e] : 0.0;
                            double ke = K[e];
                            double dk = eta * ((ce - ge) * bessel_R_su2(ke) - ke / 3.0);
                            double knew = ke + dk;
                            if (knew < 0.05) { dk = 0.05 - ke; knew = 0.05; }
                            const double *qj = &q[4*n3[d]];
                            double c_inst = qi[0]*qj[0]+qi[1]*qj[1]+qi[2]*qj[2]+qi[3]*qj[3];
                            ep_WK += -dk * c_inst;
                            ep_dU += (U_clr_exact(knew, K_eq) - U_clr_exact(ke, K_eq)) + dk * ge;
                            K[e] = knew;
                        }
                    }
                }
            }
            if (in_prod) {
                WK_tot += ep_WK;
                dU_tot += ep_dU;
                dHj_tot += (ep_WK + ep_dU);
            }
        }
        if (in_prod) {
            double kc_ep = 0.0; int nkc = 0;
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int i = idx3(x, y, z, L);
                        int n3[3] = {idx3(xp,y,z,L), idx3(x,yp,z,L), idx3(x,y,zp,L)};
                        for (int d = 0; d < 3; ++d) {
                            int e = d * N + i;
                            double kv = K[e];
                            K_mean_out[e] += kv;
                            if (K_h1_out && prod_idx < half_prod) K_h1_out[e] += kv;
                            if (kv < min_K) min_K = kv;
                            if (kv > max_K) max_K = kv;
                            if (site_cold[i] && site_cold[n3[d]]) { kc_ep += kv; nkc++; }
                        }
                    }
                }
            }
            if (nkc > 0) {
                if (prod_idx < half_prod) { KC_h1 += kc_ep / nkc; n_h1_ep++; }
                else { KC_h2 += kc_ep / nkc; n_h2_ep++; }
            }
            if (ep == tot_ep - 1) E_prod_end = total_spin_energy_kahan(L, q, K);
        }
    }
    for (int i = 0; i < N; ++i) {
        double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
        if (ne > max_ne) max_ne = ne;
    }
    double inv_ep = 1.0 / (double)n_ep_prod;
    double inv_h1 = (half_prod > 0) ? (1.0 / (double)half_prod) : 0.0;
    double inv_cyc = 1.0 / (double)(n_ep_prod * cycles_per_ep);
    double inv_sw_prod = 1.0 / (double)(n_ep_prod * cycles_per_ep * 2);
    for (int e = 0; e < M3; ++e) {
        K_mean_out[e] *= inv_ep;
        if (K_h1_out) K_h1_out[e] *= inv_h1;
        c_mean_out[e] *= inv_sw_prod;
    }
    double QC_cyc = QC_sum * inv_cyc;
    double QH_cyc = QH_sum * inv_cyc;
    double JQ_cyc = -QC_cyc;
    double Sig_med_cyc = Sig_sum * inv_cyc;
    double dE_cyc = (E_prod_end - E_prod_start) * inv_cyc;
    double WK_cyc = WK_tot * inv_cyc;
    double Sig_flow_cyc = (beta_C_m - beta_H_m) * JQ_cyc;
    /* Exact microscopic First Law: dE_spin = Q_C + Q_H + W_K (with W_K == 0 identically in Stage 3B). */
    double clausius_err = fabs((Sig_med_cyc + beta_H_m * (dE_cyc - WK_cyc)) - Sig_flow_cyc);

    diag20[0]  = QC_cyc;
    diag20[1]  = QH_cyc;
    diag20[2]  = JQ_cyc;
    diag20[3]  = Sig_med_cyc;
    diag20[4]  = Sig_flow_cyc;
    diag20[5]  = clausius_err;
    diag20[6]  = max_fl_sw;
    diag20[7]  = dE_cyc;
    diag20[8]  = (n_h1_cyc > 0) ? (JQ_h1 / n_h1_cyc) : 0.0;
    diag20[9]  = (n_h2_cyc > 0) ? (JQ_h2 / n_h2_cyc) : 0.0;
    diag20[10] = (n_h1_ep > 0) ? (KC_h1 / n_h1_ep) : K_eq;
    diag20[11] = (n_h2_ep > 0) ? (KC_h2 / n_h2_ep) : K_eq;
    diag20[12] = min_K;
    diag20[13] = max_K;
    diag20[14] = WK_tot * inv_ep;
    diag20[15] = dU_tot * inv_ep;
    diag20[16] = dHj_tot * inv_ep;
    diag20[17] = beta_C_m;
    diag20[18] = beta_H_m;
    diag20[19] = max_ne;

    free(q); free(K); free(c_ep);
}

/* ---------------- Single-Field S^3 Skyrmion Mechanics & Closed Recoil ---------------- */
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

static void eval_grad_E_cb11(
    int L, double e4, double m2, const double *s3_dm, const double *s_site,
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

/* Exact baryon number on S^3 (spherical tetrahedron solid-angle covering test) */
static double det4_cb11(const double a[4], const double b[4], const double c[4], const double d[4]) {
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

static int tet_covers_target(const double *a, const double *b, const double *c, const double *d, const double *t) {
    double D = det4_cb11(a, b, c, d);
    if (fabs(D) < 1e-15) return 0;
    double s = (D > 0.0) ? 1.0 : -1.0;
    if (s * det4_cb11(t, b, c, d) <= 0.0) return 0;
    if (s * det4_cb11(a, t, c, d) <= 0.0) return 0;
    if (s * det4_cb11(a, b, t, d) <= 0.0) return 0;
    if (s * det4_cb11(a, b, c, t) <= 0.0) return 0;
    return (D > 0.0) ? 1 : -1;
}

int compute_skyrmion_baryon_cb11(int L, const double *q) {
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

/* Precompute exact 1D-periodic spectral derivative matrix D_spec[y, y'] of size LxL
 * with the even-grid Nyquist mode (m = L/2) explicitly zeroed!
 * D_spec[y, y'] = (1/L) * sum_{m=1}^{L/2 - 1} (-2 * (2*pi*m/L) * sin(2*pi*m*(y - y')/L)). */
static void build_spectral_deriv_matrix(int L, double *Dmat) {
    int m_max = (L - 1) / 2; /* strictly excludes Nyquist L/2 for even L! */
    const double twopi_L = 2.0 * M_PI / (double)L;
    for (int y = 0; y < L; ++y) {
        for (int yp = 0; yp < L; ++yp) {
            int dy = y - yp;
            double acc = 0.0;
            for (int m = 1; m <= m_max; ++m) {
                double k = twopi_L * (double)m;
                /* d/dy [cos(k*(y - yp))] = -k * sin(k*(y - yp)), factor 2/L for ±m */
                acc += -2.0 * k * sin(k * (double)dy);
            }
            Dmat[y * L + yp] = acc / (double)L;
        }
    }
}

/* Compute Skyrmion y-centroid, FD & Spectral (Nyquist-zeroed) P_sky and P_K */
static void measure_mom_both(
    int L, const double *Dmat,
    const double *q, const double *p, const double *K, const double *Pi,
    double *y_sky_out, double *Ps_fd_out, double *PK_fd_out,
    double *Ps_sp_out, double *PK_sp_out
) {
    const int N = L*L*L;
    const double twopi_L = 2.0 * M_PI / (double)L;
    double sy=0.0, cy=0.0, wtot=0.0;
    double Ps_fd=0.0, PK_fd=0.0, Ps_sp=0.0, PK_sp=0.0;
    for (int x=0;x<L;++x) {
        for (int z=0;z<L;++z) {
            for (int y=0;y<L;++y) {
                int i = idx3(x,y,z,L);
                int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                int iyp=idx3(x,yp,z,L), iym=idx3(x,ym,z,L);
                double w = 1.0 - q[4*i];
                if (w > 0.0) {
                    double ang = twopi_L * (double)y;
                    sy += w * sin(ang); cy += w * cos(ang); wtot += w;
                }
                for (int c=0;c<4;++c) {
                    Ps_fd -= p[4*i+c] * 0.5 * (q[4*iyp+c] - q[4*iym+c]);
                }
                if (K && Pi) {
                    for (int d=0;d<3;++d) {
                        PK_fd -= Pi[d*N+i] * 0.5 * (K[d*N+iyp] - K[d*N+iym]);
                    }
                }
                /* Spectral derivative along y using exact Nyquist-zeroed Dmat */
                const double *Drow = &Dmat[y * L];
                double dqs[4] = {0,0,0,0};
                double dKs[3] = {0,0,0};
                for (int y2=0;y2<L;++y2) {
                    double coeff = Drow[y2];
                    if (coeff == 0.0) continue;
                    int j = idx3(x,y2,z,L);
                    dqs[0] += coeff * q[4*j+0];
                    dqs[1] += coeff * q[4*j+1];
                    dqs[2] += coeff * q[4*j+2];
                    dqs[3] += coeff * q[4*j+3];
                    if (K && Pi) {
                        dKs[0] += coeff * K[0*N+j];
                        dKs[1] += coeff * K[1*N+j];
                        dKs[2] += coeff * K[2*N+j];
                    }
                }
                Ps_sp -= (p[4*i]*dqs[0]+p[4*i+1]*dqs[1]+p[4*i+2]*dqs[2]+p[4*i+3]*dqs[3]);
                if (K && Pi) {
                    PK_sp -= (Pi[0*N+i]*dKs[0]+Pi[1*N+i]*dKs[1]+Pi[2*N+i]*dKs[2]);
                }
            }
        }
    }
    *y_sky_out = (wtot > 1e-30) ? (atan2(sy, cy) / twopi_L) : 0.0;
    *Ps_fd_out = Ps_fd; *PK_fd_out = PK_fd;
    *Ps_sp_out = Ps_sp; *PK_sp_out = PK_sp;
}

/* Pillar 1: Free unpinned Skyrmion evolution on prescribed metric s3_dm */
void run_free_skyrmion_cb11(
    int L, double e4, double m2, const double *s3_dm, int living_inertia,
    const double *q_init, double dt, int n_steps,
    double *diag10 /* [y0, ye, dy, Ps_fd, Ps_sp, dH_rel, max_ne, B0, Be, T_kin] */
) {
    const int N = L*L*L;
    double *q = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *p = (double *)calloc(4*(size_t)N, sizeof(double));
    double *g = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *s_site = (double *)malloc(sizeof(double)*(size_t)N);
    double *Dmat = (double *)malloc(sizeof(double)*(size_t)(L*L));
    build_spectral_deriv_matrix(L, Dmat);
    memcpy(q, q_init, sizeof(double)*4*(size_t)N);
    compute_s_site_dm(L, s3_dm, s_site);

    int B0 = compute_skyrmion_baryon_cb11(L, q);
    double E2, E4, E0;
    eval_grad_E_cb11(L, e4, m2, s3_dm, s_site, q, g, &E2, &E4, &E0);
    double H0 = E2 + E4 + E0;
    double y0, pfd0, pkfd0, psp0, pksp0;
    measure_mom_both(L, Dmat, q, p, NULL, NULL, &y0, &pfd0, &pkfd0, &psp0, &pksp0);

    for (int st=0; st<n_steps; ++st) {
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) p[4*i+c] -= 0.5*dt*g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c=0;c<4;++c) p[4*i+c] -= d*q[4*i+c];
            double invM = living_inertia ? s_site[i] : 1.0;
            s3_geodesic_can(&q[4*i], &p[4*i], invM, dt);
        }
        eval_grad_E_cb11(L, e4, m2, s3_dm, s_site, q, g, &E2, &E4, &E0);
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) p[4*i+c] -= 0.5*dt*g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c=0;c<4;++c) p[4*i+c] -= d*q[4*i+c];
        }
    }
    double Tq = 0.0, max_ne = 0.0;
    for (int i=0;i<N;++i) {
        double invM = living_inertia ? s_site[i] : 1.0;
        Tq += 0.5 * invM * (p[4*i]*p[4*i]+p[4*i+1]*p[4*i+1]+p[4*i+2]*p[4*i+2]+p[4*i+3]*p[4*i+3]);
        double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
        if (ne > max_ne) max_ne = ne;
    }
    double He = Tq + E2 + E4 + E0;
    int Be = compute_skyrmion_baryon_cb11(L, q);
    double ye, pfde, pkfde, pspe, pkspe;
    measure_mom_both(L, Dmat, q, p, NULL, NULL, &ye, &pfde, &pkfde, &pspe, &pkspe);
    double dy = ye - y0;
    if (dy > 0.5*L) dy -= L;
    if (dy < -0.5*L) dy += L;
    diag10[0]=y0; diag10[1]=ye; diag10[2]=dy;
    diag10[3]=pfde; diag10[4]=pspe;
    diag10[5]=fabs(He-H0)/fmax(fabs(H0),1e-30);
    diag10[6]=max_ne; diag10[7]=(double)B0; diag10[8]=(double)Be; diag10[9]=Tq;
    free(q); free(p); free(g); free(s_site); free(Dmat);
}

/* Helper to build traveling Gaussian dipole s3(x, t) and its exact time derivative ds3_dt(x, t) */
static void eval_traveling_dipole_field(
    int L, double amp, double y_off, double sigma, double v_wave, double t,
    double *s3, double *ds3_dt
) {
    const int N = L*L*L;
    const double inv2s2 = 1.0 / (2.0 * sigma * sigma);
    const double invs2 = 1.0 / (sigma * sigma);
    const double yc = v_wave * t;
    for (int d=0; d<3; ++d) {
        for (int x=0; x<L; ++x) {
            double xf = (double)x + (d==0 ? 0.5 : 0.0);
            double dx = fmod(xf + 0.5*L, (double)L) - 0.5*L;
            for (int y=0; y<L; ++y) {
                double yf = (double)y + (d==1 ? 0.5 : 0.0);
                double dy1 = fmod(yf - (yc - y_off) + 100.5*L, (double)L) - 0.5*L;
                double dy2 = fmod(yf - (yc + y_off) + 100.5*L, (double)L) - 0.5*L;
                for (int z=0; z<L; ++z) {
                    double zf = (double)z + (d==2 ? 0.5 : 0.0);
                    double dz = fmod(zf + 0.5*L, (double)L) - 0.5*L;
                    double g1 = exp(-(dx*dx + dy1*dy1 + dz*dz) * inv2s2);
                    double g2 = exp(-(dx*dx + dy2*dy2 + dz*dz) * inv2s2);
                    int e = d*N + idx3(x,y,z,L);
                    s3[e] = 1.0 + amp * (g1 - g2);
                    if (ds3_dt) {
                        /* d/dt exp(-dy^2/(2s^2)) = exp(...) * (dy / s^2) * v_wave */
                        ds3_dt[e] = amp * v_wave * invs2 * (dy1 * g1 - dy2 * g2);
                    }
                }
            }
        }
    }
}

/* Pillar 1 G1: Midpoint-corrected traveling-wave kinematic surfing with exact independent W_drive!
 * Recomputes BOTH half-kicks from current midpoint s(t_mid), accumulates exact midpoint work
 * W_drive = sum dt * d_t H(q_mid, p_mid; t_mid) (kinetic + bond + mass), and logs P_sky at T_check! */
void run_traveling_wave_cb11(
    int L, double e4, double m2, double amp, double y_off, double sigma, double v_wave,
    const double *q_init, double dt, int n_steps, int step_check,
    double *diag12 /* [dy_unwrapped, P_sp_end, P_sp_chk, T_kin_end, dH_minus_W, W_drive,
                       H0, He, max_ne, B0, Be, rel_wave_pos] */
) {
    const int N=L*L*L, M3=3*N;
    double *q = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *p = (double *)calloc(4*(size_t)N, sizeof(double));
    double *g = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *s3 = (double *)malloc(sizeof(double)*(size_t)M3);
    double *ds3 = (double *)malloc(sizeof(double)*(size_t)M3);
    double *s_site = (double *)malloc(sizeof(double)*(size_t)N);
    double *ds_site = (double *)malloc(sizeof(double)*(size_t)N);
    double *Dmat = (double *)malloc(sizeof(double)*(size_t)(L*L));
    build_spectral_deriv_matrix(L, Dmat);
    memcpy(q, q_init, sizeof(double)*4*(size_t)N);

    int B0 = compute_skyrmion_baryon_cb11(L, q);
    eval_traveling_dipole_field(L, amp, y_off, sigma, v_wave, 0.0, s3, NULL);
    compute_s_site_dm(L, s3, s_site);
    double E2, E4, E0;
    eval_grad_E_cb11(L, e4, m2, s3, s_site, q, g, &E2, &E4, &E0);
    double H0 = E2 + E4 + E0;

    double y_prev, pfd0, pkfd0, psp0, pksp0;
    measure_mom_both(L, Dmat, q, p, NULL, NULL, &y_prev, &pfd0, &pkfd0, &psp0, &pksp0);
    double y_unwrapped = 0.0, W_drive = 0.0, P_sp_chk = 0.0;

    for (int st=0; st<n_steps; ++st) {
        double t_mid = ((double)st + 0.5) * dt;
        eval_traveling_dipole_field(L, amp, y_off, sigma, v_wave, t_mid, s3, ds3);
        compute_s_site_dm(L, s3, s_site);
        compute_s_site_dm(L, ds3, ds_site);

        /* 1. Fresh midpoint gradient -> first half-kick */
        eval_grad_E_cb11(L, e4, m2, s3, s_site, q, g, &E2, &E4, &E0);
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) p[4*i+c] -= 0.5*dt*g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c=0;c<4;++c) p[4*i+c] -= d*q[4*i+c];
            /* Half geodesic drift to exact midpoint (q_mid, p_mid) */
            s3_geodesic_can(&q[4*i], &p[4*i], s_site[i], 0.5*dt);
        }
        /* 2. Exact independent midpoint work quadrature: dt * d_t H(q_mid, p_mid; t_mid) */
        double dH_dt = 0.0;
        for (int x=0;x<L;++x) {
            int xp=(x+1==L)?0:x+1;
            for (int y=0;y<L;++y) {
                int yp=(y+1==L)?0:y+1;
                for (int z=0;z<L;++z) {
                    int zp=(z+1==L)?0:z+1;
                    int i = idx3(x,y,z,L);
                    double p2 = p[4*i]*p[4*i]+p[4*i+1]*p[4*i+1]+p[4*i+2]*p[4*i+2]+p[4*i+3]*p[4*i+3];
                    /* Kinetic + mass explicit time derivatives */
                    dH_dt += 0.5 * ds_site[i] * p2 + 2.0 * s_site[i] * ds_site[i] * m2 * (1.0 - q[4*i]);
                    int n3[3] = {idx3(xp,y,z,L), idx3(x,yp,z,L), idx3(x,y,zp,L)};
                    for (int d=0;d<3;++d) {
                        dH_dt += ds3[d*N+i] * qdist2_half(&q[4*i], &q[4*n3[d]]);
                    }
                }
            }
        }
        W_drive += dt * dH_dt;

        /* 3. Second half geodesic drift + second half-kick at SAME midpoint s(t_mid) */
        for (int i=0;i<N;++i) s3_geodesic_can(&q[4*i], &p[4*i], s_site[i], 0.5*dt);
        eval_grad_E_cb11(L, e4, m2, s3, s_site, q, g, &E2, &E4, &E0);
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) p[4*i+c] -= 0.5*dt*g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c=0;c<4;++c) p[4*i+c] -= d*q[4*i+c];
        }
        if ((st + 1) % 20 == 0 || st + 1 == step_check || st + 1 == n_steps) {
            double yt, pf, pkf, ps, pks;
            measure_mom_both(L, Dmat, q, p, NULL, NULL, &yt, &pf, &pkf, &ps, &pks);
            double step_dy = yt - y_prev;
            if (step_dy > 0.5*L) step_dy -= L;
            if (step_dy < -0.5*L) step_dy += L;
            y_unwrapped += step_dy;
            y_prev = yt;
            if (st + 1 == step_check) P_sp_chk = ps;
        }
    }
    /* Evaluate final H at exact t_end = n_steps * dt */
    double t_end = (double)n_steps * dt;
    eval_traveling_dipole_field(L, amp, y_off, sigma, v_wave, t_end, s3, NULL);
    compute_s_site_dm(L, s3, s_site);
    eval_grad_E_cb11(L, e4, m2, s3, s_site, q, g, &E2, &E4, &E0);
    double Tq = 0.0, max_ne = 0.0;
    for (int i=0;i<N;++i) {
        Tq += 0.5 * s_site[i] * (p[4*i]*p[4*i]+p[4*i+1]*p[4*i+1]+p[4*i+2]*p[4*i+2]+p[4*i+3]*p[4*i+3]);
        double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
        if (ne > max_ne) max_ne = ne;
    }
    double He = Tq + E2 + E4 + E0;
    int Be = compute_skyrmion_baryon_cb11(L, q);
    double ye, pfde, pkfde, pspe, pkspe;
    measure_mom_both(L, Dmat, q, p, NULL, NULL, &ye, &pfde, &pkfde, &pspe, &pkspe);

    diag12[0] = y_unwrapped;
    diag12[1] = pspe;
    diag12[2] = P_sp_chk;
    diag12[3] = Tq;
    diag12[4] = (He - H0) - W_drive;
    diag12[5] = W_drive;
    diag12[6] = H0;
    diag12[7] = He;
    diag12[8] = max_ne;
    diag12[9] = (double)B0;
    diag12[10] = (double)Be;
    diag12[11] = y_unwrapped - v_wave * t_end;

    free(q); free(p); free(g); free(s3); free(ds3); free(s_site); free(ds_site); free(Dmat);
}

/* Pillar 2: Closed canonical 5-stage 3-way Strang H(q, p, K, Pi) recoil with every-step
 * spectral (Nyquist-zeroed) and 2nd-order FD momentum & energy tracking, plus consistent
 * continuum nondimensionalization parameter `v_clr_scale` (= a^2 for L=24->32 refinement)! */
static double eval_closed_bond_energy_cb11(
    int L, double K_eq, double c_inf, double mu_K, double kappa_K, double v_clr_scale,
    const double *q, const double *p, const double *K, const double *Pi,
    const double *s_site
) {
    const int N=L*L*L, M3=3*N;
    double Tq=0.0, TK=0.0, Vclr=0.0, Vgrad=0.0;
    for (int i=0;i<N;++i)
        Tq += 0.5 * s_site[i] * (p[4*i]*p[4*i]+p[4*i+1]*p[4*i+1]+p[4*i+2]*p[4*i+2]+p[4*i+3]*p[4*i+3]);
    (void)q;
    for (int e=0;e<M3;++e) {
        TK += 0.5 * Pi[e]*Pi[e] / mu_K;
        Vclr += v_clr_scale * (U_clr_exact(K[e], K_eq) - c_inf * (K[e] - K_eq));
    }
    if (kappa_K > 0.0) {
        for (int d=0;d<3;++d) {
            for (int x=0;x<L;++x) {
                int xp=(x+1==L)?0:x+1;
                for (int y=0;y<L;++y) {
                    int yp=(y+1==L)?0:y+1;
                    for (int z=0;z<L;++z) {
                        int zp=(z+1==L)?0:z+1;
                        int i=idx3(x,y,z,L);
                        double ke = K[d*N+i];
                        double dx = K[d*N+idx3(xp,y,z,L)] - ke;
                        double dy = K[d*N+idx3(x,yp,z,L)] - ke;
                        double dz = K[d*N+idx3(x,y,zp,L)] - ke;
                        Vgrad += 0.5 * kappa_K * (dx*dx + dy*dy + dz*dz);
                    }
                }
            }
        }
    }
    return Tq + TK + Vclr + Vgrad;
}

static double eval_closed_H_cb11(
    int L, double e4, double m2, double K_eq, double c_inf, double mu_K, double kappa_K, double v_clr_scale,
    const double *q, const double *p, const double *K, const double *Pi,
    double *s3, double *s_site, double *g_out
) {
    const int N=L*L*L, M3=3*N;
    for (int e=0;e<M3;++e) s3[e] = K[e] / K_eq;
    compute_s_site_dm(L, s3, s_site);
    double E2, E4, E0;
    eval_grad_E_cb11(L, e4, m2, s3, s_site, q, g_out, &E2, &E4, &E0);
    return E2 + E4 + E0 + eval_closed_bond_energy_cb11(L, K_eq, c_inf, mu_K, kappa_K, v_clr_scale, q, p, K, Pi, s_site);
}

void run_closed_recoil_cb11(
    int L, double e4, double m2, double K_eq, double c_inf, double mu_K, double kappa_K,
    double v_clr_scale, int freeze_K,
    const double *q_init, const double *K_init, double dt, int n_steps,
    double *diag16 /* [0:dy, 1:Ps_sp_e, 2:PK_sp_e, 3:Ptot_sp_e, 4:peak_Ps_sp, 5:max_Ptot_sp,
                       6:Ps_fd_e, 7:PK_fd_e, 8:max_Ptot_fd, 9:Ps_sp_0, 10:PK_sp_0,
                       11:max_dH_rel, 12:max_ne, 13:B0, 14:Be, 15:H0] */
) {
    const int N=L*L*L, M3=3*N;
    double *q = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *p = (double *)calloc(4*(size_t)N, sizeof(double));
    double *g = (double *)malloc(sizeof(double)*4*(size_t)N);
    double *K = (double *)malloc(sizeof(double)*(size_t)M3);
    double *Pi = (double *)calloc((size_t)M3, sizeof(double));
    double *s3 = (double *)malloc(sizeof(double)*(size_t)M3);
    double *s_site = (double *)malloc(sizeof(double)*(size_t)N);
    double *Dmat = (double *)malloc(sizeof(double)*(size_t)(L*L));
    build_spectral_deriv_matrix(L, Dmat);
    memcpy(q, q_init, sizeof(double)*4*(size_t)N);
    memcpy(K, K_init, sizeof(double)*(size_t)M3);

    int B0 = compute_skyrmion_baryon_cb11(L, q);
    double H0 = eval_closed_H_cb11(L, e4, m2, K_eq, c_inf, mu_K, kappa_K, v_clr_scale, q, p, K, Pi, s3, s_site, g);
    double y0, pfd0, pkfd0, psp0, pksp0;
    measure_mom_both(L, Dmat, q, p, K, Pi, &y0, &pfd0, &pkfd0, &psp0, &pksp0);

    double max_dH = 0.0, peak_Ps_sp = fabs(psp0);
    double max_Ptot_sp = fabs(psp0 + pksp0), max_Ptot_fd = fabs(pfd0 + pkfd0);
    double max_ne = 0.0;
    const double inv_Keq = 1.0 / K_eq, inv_6Keq = 1.0 / (6.0 * K_eq);

    for (int st=0; st<n_steps; ++st) {
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) p[4*i+c] -= 0.5*dt*g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c=0;c<4;++c) p[4*i+c] -= d*q[4*i+c];
        }
        if (!freeze_K) {
            for (int x=0;x<L;++x) {
                int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                for (int y=0;y<L;++y) {
                    int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                    for (int z=0;z<L;++z) {
                        int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                        int i=idx3(x,y,z,L);
                        int n3[3]={idx3(xp,y,z,L), idx3(x,yp,z,L), idx3(x,y,zp,L)};
                        double mi_term = 2.0 * s_site[i] * m2 * (1.0 - q[4*i]);
                        for (int d=0;d<3;++d) {
                            int j=n3[d], e=d*N+i;
                            double mj_term = 2.0 * s_site[j] * m2 * (1.0 - q[4*j]);
                            double fk = -qdist2_half(&q[4*i], &q[4*j]) * inv_Keq
                                        - (mi_term + mj_term) * inv_6Keq
                                        + v_clr_scale * (c_inf - K[e] / (3.0 * bessel_R_su2(K[e])));
                            if (kappa_K > 0.0) {
                                double lap = K[d*N+idx3(xp,y,z,L)]+K[d*N+idx3(xm,y,z,L)]
                                           + K[d*N+idx3(x,yp,z,L)]+K[d*N+idx3(x,ym,z,L)]
                                           + K[d*N+idx3(x,y,zp,L)]+K[d*N+idx3(x,y,zm,L)] - 6.0*K[e];
                                fk += kappa_K * lap;
                            }
                            Pi[e] += 0.5 * dt * fk;
                        }
                    }
                }
            }
            for (int e=0;e<M3;++e) { K[e] += 0.5*dt*(Pi[e]/mu_K); s3[e] = K[e]*inv_Keq; }
            compute_s_site_dm(L, s3, s_site);
            for (int x=0;x<L;++x) {
                int xp=(x+1==L)?0:x+1;
                for (int y=0;y<L;++y) {
                    int yp=(y+1==L)?0:y+1;
                    for (int z=0;z<L;++z) {
                        int zp=(z+1==L)?0:z+1;
                        int i=idx3(x,y,z,L);
                        int n3[3]={idx3(xp,y,z,L), idx3(x,yp,z,L), idx3(x,y,zp,L)};
                        double p2i = p[4*i]*p[4*i]+p[4*i+1]*p[4*i+1]+p[4*i+2]*p[4*i+2]+p[4*i+3]*p[4*i+3];
                        for (int d=0;d<3;++d) {
                            int j=n3[d], e=d*N+i;
                            double p2j = p[4*j]*p[4*j]+p[4*j+1]*p[4*j+1]+p[4*j+2]*p[4*j+2]+p[4*j+3]*p[4*j+3];
                            Pi[e] -= dt * 0.5 * (p2i + p2j) * inv_6Keq;
                        }
                    }
                }
            }
        }
        for (int i=0;i<N;++i) s3_geodesic_can(&q[4*i], &p[4*i], s_site[i], dt);
        if (!freeze_K) {
            for (int e=0;e<M3;++e) { K[e] += 0.5*dt*(Pi[e]/mu_K); s3[e] = K[e]*inv_Keq; }
            compute_s_site_dm(L, s3, s_site);
        }
        double E2, E4, E0;
        eval_grad_E_cb11(L, e4, m2, s3, s_site, q, g, &E2, &E4, &E0);
        for (int i=0;i<N;++i) {
            for (int c=0;c<4;++c) p[4*i+c] -= 0.5*dt*g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c=0;c<4;++c) p[4*i+c] -= d*q[4*i+c];
        }
        if (!freeze_K) {
            for (int x=0;x<L;++x) {
                int xp=(x+1==L)?0:x+1, xm=(x==0)?L-1:x-1;
                for (int y=0;y<L;++y) {
                    int yp=(y+1==L)?0:y+1, ym=(y==0)?L-1:y-1;
                    for (int z=0;z<L;++z) {
                        int zp=(z+1==L)?0:z+1, zm=(z==0)?L-1:z-1;
                        int i=idx3(x,y,z,L);
                        int n3[3]={idx3(xp,y,z,L), idx3(x,yp,z,L), idx3(x,y,zp,L)};
                        double mi_term = 2.0 * s_site[i] * m2 * (1.0 - q[4*i]);
                        for (int d=0;d<3;++d) {
                            int j=n3[d], e=d*N+i;
                            double mj_term = 2.0 * s_site[j] * m2 * (1.0 - q[4*j]);
                            double fk = -qdist2_half(&q[4*i], &q[4*j]) * inv_Keq
                                        - (mi_term + mj_term) * inv_6Keq
                                        + v_clr_scale * (c_inf - K[e] / (3.0 * bessel_R_su2(K[e])));
                            if (kappa_K > 0.0) {
                                double lap = K[d*N+idx3(xp,y,z,L)]+K[d*N+idx3(xm,y,z,L)]
                                           + K[d*N+idx3(x,yp,z,L)]+K[d*N+idx3(x,ym,z,L)]
                                           + K[d*N+idx3(x,y,zp,L)]+K[d*N+idx3(x,y,zm,L)] - 6.0*K[e];
                                fk += kappa_K * lap;
                            }
                            Pi[e] += 0.5 * dt * fk;
                        }
                    }
                }
            }
        }
        /* Exact EVERY-STEP trajectory maxima (no checkpoint aliasing!): q & K are unchanged since eval_grad_E_cb11 above */
        double Ht = E2 + E4 + E0 + eval_closed_bond_energy_cb11(L, K_eq, c_inf, mu_K, kappa_K, v_clr_scale, q, p, K, Pi, s_site);
        double dh = fabs(Ht - H0) / fmax(fabs(H0), 1e-30);
        if (dh > max_dH) max_dH = dh;
        double yt, pf, pkf, ps, pks;
        measure_mom_both(L, Dmat, q, p, K, Pi, &yt, &pf, &pkf, &ps, &pks);
        if (fabs(ps) > peak_Ps_sp) peak_Ps_sp = fabs(ps);
        if (fabs(ps + pks) > max_Ptot_sp) max_Ptot_sp = fabs(ps + pks);
        if (fabs(pf + pkf) > max_Ptot_fd) max_Ptot_fd = fabs(pf + pkf);
        for (int i=0;i<N;++i) {
            double ne = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
            if (ne > max_ne) max_ne = ne;
        }
    }
    int Be = compute_skyrmion_baryon_cb11(L, q);
    double ye, pfde, pkfde, pspe, pkspe;
    measure_mom_both(L, Dmat, q, p, K, Pi, &ye, &pfde, &pkfde, &pspe, &pkspe);
    double dy = ye - y0;
    if (dy > 0.5*L) dy -= L;
    if (dy < -0.5*L) dy += L;

    diag16[0]  = dy;
    diag16[1]  = pspe;
    diag16[2]  = pkspe;
    diag16[3]  = pspe + pkspe;
    diag16[4]  = peak_Ps_sp;
    diag16[5]  = max_Ptot_sp;
    diag16[6]  = pfde;
    diag16[7]  = pkfde;
    diag16[8]  = max_Ptot_fd;
    diag16[9]  = psp0;
    diag16[10] = pksp0;
    diag16[11] = max_dH;
    diag16[12] = max_ne;
    diag16[13] = (double)B0;
    diag16[14] = (double)Be;
    diag16[15] = H0;

    free(q); free(p); free(g); free(K); free(Pi); free(s3); free(s_site); free(Dmat);
}
"""

C99_SHA256 = hashlib.sha256(C_SOURCE_CB11.encode("utf-8")).hexdigest()


def compile_surf_engine(build_dir: Path) -> ctypes.CDLL:
    """Compile and load the CB-011 C99 shared library with strict flags."""
    build_dir.mkdir(parents=True, exist_ok=True)
    tag = C99_SHA256[:16]
    c_path = build_dir / f"surf_cb11_{tag}.c"
    so_path = build_dir / f"surf_cb11_{tag}.so"
    if not so_path.exists():
        c_path.write_text(C_SOURCE_CB11, encoding="utf-8")
        subprocess.run(
            ["cc", "-O3", "-std=c99", "-Wall", "-Wextra", "-Werror", "-shared", "-fPIC",
             str(c_path), "-o", str(so_path), "-lm"],
            check=True,
        )
    lib = ctypes.CDLL(str(so_path))
    pd = ctypes.POINTER(ctypes.c_double)
    pi = ctypes.POINTER(ctypes.c_int)
    u32 = ctypes.c_uint32
    ci = ctypes.c_int
    cd = ctypes.c_double

    lib.verify_wood_s3_sampler_cb11.argtypes = [cd, ci, u32, u32, pd]
    lib.run_two_reservoir_su2_cb11.argtypes = [
        ci, cd, cd, ci, ci, ci, ci, pd, pi, pd, pd, u32, u32, pd, pd, pd, pd
    ]
    lib.compute_skyrmion_baryon_cb11.argtypes = [ci, pd]
    lib.compute_skyrmion_baryon_cb11.restype = ci
    lib.run_free_skyrmion_cb11.argtypes = [ci, cd, cd, pd, ci, pd, cd, ci, pd]
    lib.run_traveling_wave_cb11.argtypes = [ci, cd, cd, cd, cd, cd, cd, pd, cd, ci, ci, pd]
    lib.run_closed_recoil_cb11.argtypes = [ci, cd, cd, cd, cd, cd, cd, cd, ci, pd, pd, cd, ci, pd]
    return lib
