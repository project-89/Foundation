"""CB-013B Compiled Strict IEEE-754 C99 Engine
(-O3 -std=c99 -ffp-contract=off -Wall -Wextra -Werror, NO -ffast-math):
  1. `run_live_4diamond_5d`: Exact live 5D `4-Diamond x [0..L5-1]` open-wall slab
     (literal graph coordination r_wall = 6, r_perp_wb = 6.5, r_bulk = 7) with finite-T
     BAOAB Langevin U(1) spins + live `CliffordCLR` on ALL horizontal & vertical bonds,
     microscopic Hamiltonian gauge-flux drive A_e, freeze controls (0=all live, 1=frozen-bulk
     hand-typed Kv, 2=frozen all K), exact uniform phase-shift test, and optional full
     finite-T exact-LDB Metropolis-Adjusted `MALA-CLR` thermal bond fluctuations.
  2. `run_live_hc5d_flux`: Exact live 5D `4D-Hypercubic x [0..L5-1]` open-wall slab
     (Lx x Lp^3 x L5, literal graph coordination r_wall = 9, r_perp_wb = 9.5, r_bulk = 10)
     with finite-T BAOAB U(1) spins + live `CliffordCLR` on ALL horizontal & vertical bonds,
     microscopic Hamiltonian transverse & checkerboard-vertical flux drives, Kahan-compensated
     microscopic wall living energies, full (x, s)-resolved K, c, and J = <K*c> profiles,
     plus uniform-shift and pure-gauge invariance controls.
  3. Pillar 2 real-time symplectic Velocity Verlet kernels (`p2_planar_wave_1d_verlet`,
     `p2_compact_cavity_clock_verlet`, `p2_kk1_vertical_mode_verlet`) with exact
     Hamiltonian energy-drift tracking.

Disjoint Philox-4x32-10 namespace: `0xCB13B000` (zero overlap with CB-001..CB-013, CB-012B).
Compiled `.so` is cached in system temp outside the Git working tree.
"""
from __future__ import annotations

import ctypes
import hashlib
import subprocess
import tempfile
from pathlib import Path

CB13B_NS = 0xCB13B000


def make_cb13b_philox_key(stage_id: int, block_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Strictly disjoint Philox-4x32-10 key pair in namespace 0xCB13B000."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= block_id < (1 << 24)
    k0 = (CB13B_NS ^ ((int(stage_id) & 0xFF) << 12) ^ (int(block_id) & 0xFFF)) & 0xFFFFFFFF
    k1 = (
        0x9E3779B9
        ^ ((int(stage_id) & 0xFFFF) << 16)
        ^ ((int(block_id) & 0xFF) << 8)
        ^ (int(sub_id) & 0xFF)
    ) & 0xFFFFFFFF
    return int(k0), int(k1)


C99_CB13B_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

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

static inline void box_muller(uint32_t a, uint32_t b, double *z0, double *z1) {
    double r = sqrt(-2.0 * log(u01(a)));
    double phi = 2.0 * M_PI * u01(b);
    *z0 = r * cos(phi);
    *z1 = r * sin(phi);
}

/* Exact U(1) Bessel ratio R_{U(1)}(K) = I_1(K) / I_0(K) (< 1e-13 rel err on [0, 50]) */
static inline double R_u1_c(double K) {
    if (K <= 0.0) return 0.0;
    if (K < 12.0) {
        double x2 = 0.25 * K * K;
        double t0 = 1.0, s0 = 1.0;
        double t1 = 0.5 * K, s1 = 0.5 * K;
        for (int n = 1; n <= 44; ++n) {
            t0 *= x2 / ((double)n * (double)n);
            t1 *= x2 / ((double)n * (double)(n + 1));
            s0 += t0;
            s1 += t1;
            if (t0 < 1e-16 * s0 && t1 < 1e-16 * s1) break;
        }
        return s1 / s0;
    }
    double invK = 1.0 / K;
    double cf = 0.0;
    for (int n = 32; n >= 1; --n) {
        cf = 1.0 / (2.0 * (double)n * invK + cf);
    }
    return cf;
}

static inline double dR_u1_c(double K) {
    if (K < 1e-6) return 0.5 - (3.0 / 16.0) * K * K;
    double r = R_u1_c(K);
    return 1.0 - r * r - r / K;
}

/* Exact 12-point Gauss-Legendre integral of U'_CLR(u; r) = 2*u/(r*R_U1(u)) - 1 on [0, K] */
static double U_clr_u1_c(double K, double r) {
    static const double xi[6] = {
        0.12523340851146891547, 0.36783149899818019375, 0.58731795428661744730,
        0.76990267419430468704, 0.90411725637047485668, 0.98156063424671925069
    };
    static const double wi[6] = {
        0.24914704581340278500, 0.23349253653835480876, 0.20316742672306592175,
        0.16007832854334622633, 0.10693932599531843096, 0.04717533638651182719
    };
    if (K <= 0.0) return 0.0;
    double half = 0.5 * K;
    double acc = 0.0;
    for (int i = 0; i < 6; ++i) {
        double u1 = half * (1.0 - xi[i]);
        double u2 = half * (1.0 + xi[i]);
        double f1 = (u1 < 1e-6) ? (4.0 / r - 1.0) : (2.0 * u1 / (r * R_u1_c(u1)) - 1.0);
        double f2 = (u2 < 1e-6) ? (4.0 / r - 1.0) : (2.0 * u2 / (r * R_u1_c(u2)) - 1.0);
        acc += wi[i] * (f1 + f2);
    }
    return half * acc;
}

/* Single-bond exact Metropolis-Adjusted CliffordCLR Langevin (MALA-CLR) step
 * preserving exact joint Gibbs distribution exp(-beta * [K*(1-ce) + U_CLR(K; r)])
 * with positive state-dependent mobility M(K) = eta * R_U1(K) and exact Ito drift.
 */
static inline double mala_clr_u1_step(
    double K, double ce, double r, double eta, double T, double dt_k,
    uint32_t r_norm_a, uint32_t r_norm_b, uint32_t r_acc,
    int *accepted_out
) {
    const double K_MIN = 0.05;
    const double K_MAX = 20.0;
    double z0, z1;
    box_muller(r_norm_a, r_norm_b, &z0, &z1);
    (void)z1;

    double Rk = R_u1_c(K);
    double dRk = dR_u1_c(K);
    double Mk = eta * Rk;
    double drift_k = eta * (ce * Rk - 2.0 * K / r) + T * eta * dRk;
    double sig_k = sqrt(2.0 * T * Mk * dt_k);
    double Kp = K + dt_k * drift_k + sig_k * z0;
    if (Kp <= K_MIN || Kp >= K_MAX) {
        *accepted_out = 0;
        return K;
    }

    double Rp = R_u1_c(Kp);
    double dRp = dR_u1_c(Kp);
    double Mp = eta * Rp;
    double drift_p = eta * (ce * Rp - 2.0 * Kp / r) + T * eta * dRp;
    double sig_p = sqrt(2.0 * T * Mp * dt_k);

    double dH = (Kp - K) * (1.0 - ce) + (U_clr_u1_c(Kp, r) - U_clr_u1_c(K, r));
    double mean_fwd = K + dt_k * drift_k;
    double mean_rev = Kp + dt_k * drift_p;
    double df = Kp - mean_fwd;
    double dr = K - mean_rev;
    double log_q_rev = -log(sig_p) - 0.5 * (dr * dr) / (sig_p * sig_p);
    double log_q_fwd = -log(sig_k) - 0.5 * (df * df) / (sig_k * sig_k);
    double log_alpha = -(dH / T) + (log_q_rev - log_q_fwd);

    double u = u01(r_acc);
    if (log_alpha >= 0.0 || log(u) < log_alpha) {
        *accepted_out = 1;
        return Kp;
    }
    *accepted_out = 0;
    return K;
}

/* ============================================================================
 * 1. LIVE 4-DIAMOND x [0..L5-1] OPEN 5D SLAB
 *    Literal graph degrees: r_wall = 6, r_perp_wb = 6.5, r_bulk = 7
 * ============================================================================ */
void run_live_4diamond_5d(
    int Lx, int Lp, int L5,
    double T_bulk, double T_wall, double m0_sq, double gamma_s, double eta_clr,
    double dt, int n_therm, int n_meas,
    double A_par_wall,           /* Balanced zero-initial-torque U(1) twist (-,+,-,+) on d in {1,2,3,4} */
    double A_perp_wb,            /* Staggered vertical twist on wall-bulk bonds (odd Lp=3 has wraparound seam) */
    double alpha_shift,          /* Global phase shift control (theta -> theta + alpha_shift) */
    int freeze_mode,             /* 0=all live, 1=freeze bulk + hand Kv, 2=freeze all K */
    int mala_clr_bonds,          /* 0=deterministic CliffordCLR, 1=exact finite-T MALA-CLR bonds */
    const double *K_init_par,    /* (L5,) */
    const double *K_init_perp,   /* (L5-1,) */
    uint32_t k0, uint32_t k1, uint32_t stream_id,
    double *out_Kp_s,            /* (L5,) */
    double *out_Kv_s,            /* (L5-1,) */
    double *out_cp_s,            /* (L5,) */
    double *out_cv_s,            /* (L5-1,) */
    double *out_diag             /* (4,): [0]=min_K, [1]=max_K, [2]=mala_acc_rate, [3]=kin_T_bulk */
) {
    int n_cell = Lx * Lp * Lp * Lp;
    int n_layer = 2 * n_cell;
    int N_site = n_layer * L5;
    int N_hbond = 5 * n_cell * L5;
    int N_vbond = n_layer * (L5 - 1);

    int *b_nbr = (int *)malloc((size_t)(5 * n_cell) * sizeof(int));
    double *sgn_c = (double *)malloc((size_t)n_cell * sizeof(double));
    int s0 = Lp * Lp * Lp, s1 = Lp * Lp, s2 = Lp;
    for (int x = 0; x < Lx; ++x)
    for (int y = 0; y < Lp; ++y)
    for (int z = 0; z < Lp; ++z)
    for (int w = 0; w < Lp; ++w) {
        int c = x * s0 + y * s1 + z * s2 + w;
        sgn_c[c] = (((y + z + w) & 1) == 0) ? 1.0 : -1.0;
        int xm = (x - 1 + Lx) % Lx;
        int ym = (y - 1 + Lp) % Lp;
        int zm = (z - 1 + Lp) % Lp;
        int wm = (w - 1 + Lp) % Lp;
        b_nbr[5 * c + 0] = c;
        b_nbr[5 * c + 1] = xm * s0 + y * s1 + z * s2 + w;
        b_nbr[5 * c + 2] = x * s0 + ym * s1 + z * s2 + w;
        b_nbr[5 * c + 3] = x * s0 + y * s1 + zm * s2 + w;
        b_nbr[5 * c + 4] = x * s0 + y * s1 + z * s2 + wm;
    }

    double *th = (double *)malloc((size_t)N_site * sizeof(double));
    double *pi = (double *)calloc((size_t)N_site, sizeof(double));
    double *F  = (double *)calloc((size_t)N_site, sizeof(double));
    double *Kh = (double *)malloc((size_t)N_hbond * sizeof(double));
    double *Kv = (double *)malloc((size_t)N_vbond * sizeof(double));

    for (int i = 0; i < N_site; ++i) th[i] = alpha_shift;
    for (int s = 0; s < L5; ++s)
        for (int i = 0; i < 5 * n_cell; ++i) Kh[s * (5 * n_cell) + i] = K_init_par[s];
    for (int s = 0; s < L5 - 1; ++s)
        for (int i = 0; i < n_layer; ++i) Kv[s * n_layer + i] = K_init_perp[s];

    double c_ou = exp(-gamma_s * dt);
    double s_ou_b = sqrt(T_bulk * (1.0 - c_ou * c_ou));
    double s_ou_w = sqrt(T_wall * (1.0 - c_ou * c_ou));

    double *Kp_sum = (double *)calloc((size_t)L5, sizeof(double));
    double *Kp_cmp = (double *)calloc((size_t)L5, sizeof(double));
    double *cp_sum = (double *)calloc((size_t)L5, sizeof(double));
    double *cp_cmp = (double *)calloc((size_t)L5, sizeof(double));
    double *Kv_sum = (double *)calloc((size_t)(L5 - 1), sizeof(double));
    double *Kv_cmp = (double *)calloc((size_t)(L5 - 1), sizeof(double));
    double *cv_sum = (double *)calloc((size_t)(L5 - 1), sizeof(double));
    double *cv_cmp = (double *)calloc((size_t)(L5 - 1), sizeof(double));

    double min_K = 1e30, max_K = -1e30;
    double kin_b_sum = 0.0, kin_b_cmp = 0.0;
    long long mala_acc = 0, mala_tot = 0;

    int tot_steps = n_therm + n_meas;
    for (int step = 0; step < tot_steps; ++step) {
        if (step == 0) {
            for (int i = 0; i < N_site; ++i) F[i] = -m0_sq * sin(th[i] - alpha_shift);
            for (int s = 0; s < L5; ++s) {
                int is_w = (s == 0 || s == L5 - 1);
                int base_site = s * n_layer, base_hb = s * 5 * n_cell;
                for (int c = 0; c < n_cell; ++c) {
                    int ia = base_site + c;
                    double tha = th[ia];
                    for (int d = 0; d < 5; ++d) {
                        int ib = base_site + n_cell + b_nbr[5 * c + d];
                        /* Balanced zero-net-torque transverse flux on d in {1,2,3,4}: (-,+,-,+) */
                        double A = 0.0;
                        if (is_w && d >= 1) A = ((d & 1) == 0) ? A_par_wall : -A_par_wall;
                        double f = Kh[base_hb + 5 * c + d] * sin(tha - th[ib] - A);
                        F[ia] -= f; F[ib] += f;
                    }
                }
            }
            for (int s = 0; s < L5 - 1; ++s) {
                int is_wb = (s == 0 || s == L5 - 2);
                int b0 = s * n_layer, b1 = (s + 1) * n_layer;
                for (int i = 0; i < n_layer; ++i) {
                    int c = (i < n_cell) ? i : (i - n_cell);
                    double sub_s = (i < n_cell) ? 1.0 : -1.0;
                    double Av = is_wb ? (sub_s * sgn_c[c] * A_perp_wb) : 0.0;
                    double f = Kv[s * n_layer + i] * sin(th[b0 + i] - th[b1 + i] - Av);
                    F[b0 + i] -= f; F[b1 + i] += f;
                }
            }
        }

        /* B(dt/2) + A(dt/2) + O(dt) + A(dt/2) */
        for (int s = 0; s < L5; ++s) {
            double s_ou = (s == 0 || s == L5 - 1) ? s_ou_w : s_ou_b;
            int base = s * n_layer;
            for (int i = 0; i < n_layer; i += 2) {
                uint32_t r4[4];
                philox4x32_10((uint32_t)step, (uint32_t)(base + i), stream_id, 0x4D01u, k0, k1, r4);
                double z0, z1;
                box_muller(r4[0], r4[1], &z0, &z1);
                int i0 = base + i;
                pi[i0] += 0.5 * dt * F[i0];
                th[i0] += 0.5 * dt * pi[i0];
                pi[i0] = c_ou * pi[i0] + s_ou * z0;
                th[i0] += 0.5 * dt * pi[i0];
                if (i + 1 < n_layer) {
                    int i1 = base + i + 1;
                    pi[i1] += 0.5 * dt * F[i1];
                    th[i1] += 0.5 * dt * pi[i1];
                    pi[i1] = c_ou * pi[i1] + s_ou * z1;
                    th[i1] += 0.5 * dt * pi[i1];
                }
            }
        }

        for (int i = 0; i < N_site; ++i) F[i] = -m0_sq * sin(th[i] - alpha_shift);
        int do_meas = (step >= n_therm);

        for (int s = 0; s < L5; ++s) {
            int is_w = (s == 0 || s == L5 - 1);
            double r_e = is_w ? 6.0 : 7.0;
            double inv_r2 = 2.0 / r_e;
            double T_loc = is_w ? T_wall : T_bulk;
            int base_site = s * n_layer, base_hb = s * 5 * n_cell;
            double sK = 0.0, sc = 0.0;
            for (int c = 0; c < n_cell; ++c) {
                int ia = base_site + c;
                double tha = th[ia];
                for (int d = 0; d < 5; ++d) {
                    int bi = base_hb + 5 * c + d;
                    int ib = base_site + n_cell + b_nbr[5 * c + d];
                    double A = 0.0;
                    if (is_w && d >= 1) A = ((d & 1) == 0) ? A_par_wall : -A_par_wall;
                    double dth = tha - th[ib] - A;
                    double ce = cos(dth);
                    double k = Kh[bi];
                    if (freeze_mode == 0 || (freeze_mode == 1 && is_w)) {
                        if (mala_clr_bonds) {
                            uint32_t r4[4];
                            philox4x32_10((uint32_t)step, (uint32_t)bi, stream_id, 0x4D11u, k0, k1, r4);
                            int acc = 0;
                            k = mala_clr_u1_step(k, ce, r_e, eta_clr, T_loc, dt, r4[0], r4[1], r4[2], &acc);
                            mala_acc += acc; mala_tot += 1;
                        } else {
                            k += dt * eta_clr * (ce * R_u1_c(k) - inv_r2 * k);
                            if (k < 0.05) k = 0.05;
                        }
                        Kh[bi] = k;
                    }
                    double f = k * sin(dth);
                    F[ia] -= f; F[ib] += f;
                    if (do_meas) {
                        sK += k; sc += ce;
                        if (k < min_K) min_K = k;
                        if (k > max_K) max_K = k;
                    }
                }
            }
            if (do_meas) {
                kahan_add(sK / (double)(5 * n_cell), &Kp_sum[s], &Kp_cmp[s]);
                kahan_add(sc / (double)(5 * n_cell), &cp_sum[s], &cp_cmp[s]);
            }
        }

        for (int s = 0; s < L5 - 1; ++s) {
            int is_wb = (s == 0 || s == L5 - 2);
            double r_e = is_wb ? 6.5 : 7.0;
            double inv_r2 = 2.0 / r_e;
            double T_loc = is_wb ? 0.5 * (T_wall + T_bulk) : T_bulk;
            int b0 = s * n_layer, b1 = (s + 1) * n_layer;
            int bh0 = s * 5 * n_cell, bh1 = (s + 1) * 5 * n_cell;
            double sK = 0.0, sc = 0.0;
            for (int i = 0; i < n_layer; ++i) {
                int bi = s * n_layer + i;
                int c = (i < n_cell) ? i : (i - n_cell);
                double sub_s = (i < n_cell) ? 1.0 : -1.0;
                double Av = is_wb ? (sub_s * sgn_c[c] * A_perp_wb) : 0.0;
                double dth = th[b0 + i] - th[b1 + i] - Av;
                double ce = cos(dth);
                double k = Kv[bi];
                if (freeze_mode == 0) {
                    if (mala_clr_bonds) {
                        uint32_t r4[4];
                        philox4x32_10((uint32_t)step, (uint32_t)bi, stream_id, 0x4D22u, k0, k1, r4);
                        int acc = 0;
                        k = mala_clr_u1_step(k, ce, r_e, eta_clr, T_loc, dt, r4[0], r4[1], r4[2], &acc);
                        mala_acc += acc; mala_tot += 1;
                    } else {
                        k += dt * eta_clr * (ce * R_u1_c(k) - inv_r2 * k);
                        if (k < 0.05) k = 0.05;
                    }
                    Kv[bi] = k;
                } else if (freeze_mode == 1) {
                    double ks0 = 0.2 * (Kh[bh0 + 5*c] + Kh[bh0 + 5*c+1] + Kh[bh0 + 5*c+2] + Kh[bh0 + 5*c+3] + Kh[bh0 + 5*c+4]);
                    double ks1 = 0.2 * (Kh[bh1 + 5*c] + Kh[bh1 + 5*c+1] + Kh[bh1 + 5*c+2] + Kh[bh1 + 5*c+3] + Kh[bh1 + 5*c+4]);
                    k = 0.5 * (ks0 + ks1);
                    Kv[bi] = k;
                }
                double f = k * sin(dth);
                F[b0 + i] -= f; F[b1 + i] += f;
                if (do_meas) {
                    sK += k; sc += ce;
                    if (k < min_K) min_K = k;
                    if (k > max_K) max_K = k;
                }
            }
            if (do_meas) {
                kahan_add(sK / (double)n_layer, &Kv_sum[s], &Kv_cmp[s]);
                kahan_add(sc / (double)n_layer, &cv_sum[s], &cv_cmp[s]);
            }
        }

        for (int i = 0; i < N_site; ++i) pi[i] += 0.5 * dt * F[i];
        if (do_meas && L5 >= 3) {
            double kb = 0.0;
            int b_mid = (L5 / 2) * n_layer;
            for (int i = 0; i < n_layer; ++i) kb += pi[b_mid + i] * pi[b_mid + i];
            kahan_add(kb / (double)n_layer, &kin_b_sum, &kin_b_cmp);
        }
    }

    for (int s = 0; s < L5; ++s) {
        out_Kp_s[s] = Kp_sum[s] / (double)n_meas;
        out_cp_s[s] = cp_sum[s] / (double)n_meas;
    }
    for (int s = 0; s < L5 - 1; ++s) {
        out_Kv_s[s] = Kv_sum[s] / (double)n_meas;
        out_cv_s[s] = cv_sum[s] / (double)n_meas;
    }
    out_diag[0] = min_K;
    out_diag[1] = max_K;
    out_diag[2] = (mala_tot > 0) ? ((double)mala_acc / (double)mala_tot) : 1.0;
    out_diag[3] = kin_b_sum / (double)n_meas;

    free(b_nbr); free(sgn_c); free(th); free(pi); free(F); free(Kh); free(Kv);
    free(Kp_sum); free(Kp_cmp); free(cp_sum); free(cp_cmp);
    free(Kv_sum); free(Kv_cmp); free(cv_sum); free(cv_cmp);
}

/* ============================================================================
 * 2. LIVE 4D-HYPERCUBIC x [0..L5-1] OPEN 5D SLAB
 *    Literal graph degrees: r_wall = 9, r_perp_wb = 9.5, r_bulk = 10
 *    Full (x, s)-resolved K, c, and J = <K*c>, Kahan-compensated microscopic energies,
 *    exact global-shift & pure-gauge invariance support.
 * ============================================================================ */
void run_live_hc5d_flux(
    int Lx, int Lp, int L5,
    double T_bulk, const double *T_wall_x, double m0_sq, double gamma_s, double eta_clr,
    double dt, int n_therm, int n_meas,
    const double *A_par_wall_x,   /* (Lx,) physical U(1) twist on wall transverse bonds (y,z,w) */
    const double *A_perp_wb_x,    /* (Lx,) physical staggered vertical twist on wall-bulk bonds */
    const double *pure_gauge_chi, /* (Lx,) optional pure-gauge site field chi(x) (all zeros normally) */
    int freeze_mode,              /* 0=all live, 1=freeze bulk + hand Kv=0.5*(Ks+Ks+1), 2=freeze all K */
    const double *K_init_par,     /* (Lx * L5,) per-(x,s) initial K_par */
    const double *K_init_perp,    /* (Lx * (L5-1),) per-(x,s) initial K_perp */
    uint32_t k0, uint32_t k1, uint32_t stream_id,
    double *out_Kp_xs,            /* (Lx * L5,) */
    double *out_cp_xs,            /* (Lx * L5,) */
    double *out_Jp_xs,            /* (Lx * L5,) <K_par * c_par> */
    double *out_Kv_xs,            /* (Lx * (L5-1),) */
    double *out_cv_xs,            /* (Lx * (L5-1),) */
    double *out_Jv_xs,            /* (Lx * (L5-1),) <K_perp * c_perp> */
    double *out_diag              /* (6,): [0]=Ew_h, [1]=Ew_v, [2]=min_K, [3]=max_K, [4]=kin_T_wall, [5]=kin_T_bulk */
) {
    int n_perp = Lp * Lp * Lp;
    int n_layer = Lx * n_perp;
    int N_site = n_layer * L5;
    int *nbr = (int *)malloc((size_t)(4 * n_layer) * sizeof(int));
    double *sgn_p = (double *)malloc((size_t)n_perp * sizeof(double));
    int s0 = n_perp, s1 = Lp * Lp, s2 = Lp;
    for (int y = 0; y < Lp; ++y)
    for (int z = 0; z < Lp; ++z)
    for (int w = 0; w < Lp; ++w)
        sgn_p[y * s1 + z * s2 + w] = (((y + z + w) & 1) == 0) ? 1.0 : -1.0;

    for (int x = 0; x < Lx; ++x)
    for (int y = 0; y < Lp; ++y)
    for (int z = 0; z < Lp; ++z)
    for (int w = 0; w < Lp; ++w) {
        int i = x * s0 + y * s1 + z * s2 + w;
        nbr[4 * i + 0] = ((x + 1) % Lx) * s0 + y * s1 + z * s2 + w;
        nbr[4 * i + 1] = x * s0 + ((y + 1) % Lp) * s1 + z * s2 + w;
        nbr[4 * i + 2] = x * s0 + y * s1 + ((z + 1) % Lp) * s2 + w;
        nbr[4 * i + 3] = x * s0 + y * s1 + z * s2 + ((w + 1) % Lp);
    }

    double *th = (double *)malloc((size_t)N_site * sizeof(double));
    double *pi = (double *)calloc((size_t)N_site, sizeof(double));
    double *F  = (double *)calloc((size_t)N_site, sizeof(double));
    double *Kh = (double *)malloc((size_t)(4 * N_site) * sizeof(double));
    double *Kv = (double *)malloc((size_t)(n_layer * (L5 - 1)) * sizeof(double));

    for (int s = 0; s < L5; ++s) {
        for (int x = 0; x < Lx; ++x) {
            double chx = pure_gauge_chi[x];
            double kinit = K_init_par[x * L5 + s];
            for (int p = 0; p < n_perp; ++p) {
                int i = x * n_perp + p;
                th[s * n_layer + i] = chx;
                for (int d = 0; d < 4; ++d) Kh[s * 4 * n_layer + 4 * i + d] = kinit;
            }
        }
    }
    for (int s = 0; s < L5 - 1; ++s) {
        for (int x = 0; x < Lx; ++x) {
            double kinit = K_init_perp[x * (L5 - 1) + s];
            for (int p = 0; p < n_perp; ++p) {
                Kv[s * n_layer + x * n_perp + p] = kinit;
            }
        }
    }

    double c_ou = exp(-gamma_s * dt);
    double s_ou_b = sqrt(T_bulk * (1.0 - c_ou * c_ou));
    double *s_ou_wx = (double *)malloc((size_t)Lx * sizeof(double));
    for (int x = 0; x < Lx; ++x) s_ou_wx[x] = sqrt(T_wall_x[x] * (1.0 - c_ou * c_ou));

    double *Kp_s = (double *)calloc((size_t)(Lx * L5), sizeof(double));
    double *Kp_c = (double *)calloc((size_t)(Lx * L5), sizeof(double));
    double *cp_s = (double *)calloc((size_t)(Lx * L5), sizeof(double));
    double *cp_c = (double *)calloc((size_t)(Lx * L5), sizeof(double));
    double *Jp_s = (double *)calloc((size_t)(Lx * L5), sizeof(double));
    double *Jp_c = (double *)calloc((size_t)(Lx * L5), sizeof(double));

    double *Kv_s = (double *)calloc((size_t)(Lx * (L5 - 1)), sizeof(double));
    double *Kv_c = (double *)calloc((size_t)(Lx * (L5 - 1)), sizeof(double));
    double *cv_s = (double *)calloc((size_t)(Lx * (L5 - 1)), sizeof(double));
    double *cv_c = (double *)calloc((size_t)(Lx * (L5 - 1)), sizeof(double));
    double *Jv_s = (double *)calloc((size_t)(Lx * (L5 - 1)), sizeof(double));
    double *Jv_c = (double *)calloc((size_t)(Lx * (L5 - 1)), sizeof(double));

    double Ewh_sum = 0.0, Ewh_cmp = 0.0;
    double Ewv_sum = 0.0, Ewv_cmp = 0.0;
    double kin_w_sum = 0.0, kin_w_cmp = 0.0;
    double kin_b_sum = 0.0, kin_b_cmp = 0.0;
    double min_K = 1e30, max_K = -1e30;

    int tot = n_therm + n_meas;
    for (int step = 0; step < tot; ++step) {
        if (step == 0) {
            for (int s = 0; s < L5; ++s) {
                int base = s * n_layer;
                for (int x = 0; x < Lx; ++x) {
                    double chx = pure_gauge_chi[x];
                    for (int p = 0; p < n_perp; ++p) {
                        int u = base + x * n_perp + p;
                        F[u] = -m0_sq * sin(th[u] - chx);
                    }
                }
            }
            for (int s = 0; s < L5; ++s) {
                int is_w = (s == 0 || s == L5 - 1);
                int base = s * n_layer, bh = s * 4 * n_layer;
                for (int x = 0; x < Lx; ++x) {
                    int xp = (x + 1) % Lx;
                    double A_gx = pure_gauge_chi[x] - pure_gauge_chi[xp];
                    double Ax = is_w ? A_par_wall_x[x] : 0.0;
                    for (int p = 0; p < n_perp; ++p) {
                        int i = x * n_perp + p, u = base + i;
                        double thu = th[u];
                        for (int d = 0; d < 4; ++d) {
                            int v = base + nbr[4 * i + d];
                            double A = (d == 0) ? A_gx : Ax;
                            double f = Kh[bh + 4 * i + d] * sin(thu - th[v] - A);
                            F[u] -= f; F[v] += f;
                        }
                    }
                }
            }
            for (int s = 0; s < L5 - 1; ++s) {
                int is_wb = (s == 0 || s == L5 - 2);
                int b0 = s * n_layer, b1 = (s + 1) * n_layer;
                for (int x = 0; x < Lx; ++x) {
                    double Avx = is_wb ? A_perp_wb_x[x] : 0.0;
                    for (int p = 0; p < n_perp; ++p) {
                        int i = x * n_perp + p;
                        double f = Kv[s * n_layer + i] * sin(th[b0 + i] - th[b1 + i] - sgn_p[p] * Avx);
                        F[b0 + i] -= f; F[b1 + i] += f;
                    }
                }
            }
        }

        for (int s = 0; s < L5; ++s) {
            int is_w = (s == 0 || s == L5 - 1);
            int base = s * n_layer;
            for (int x = 0; x < Lx; ++x) {
                double s_ou = is_w ? s_ou_wx[x] : s_ou_b;
                int xbase = base + x * n_perp;
                for (int p = 0; p < n_perp; p += 2) {
                    uint32_t r4[4];
                    philox4x32_10((uint32_t)step, (uint32_t)(xbase + p), stream_id, 0x5D13u, k0, k1, r4);
                    double z0, z1; box_muller(r4[0], r4[1], &z0, &z1);
                    int i0 = xbase + p;
                    pi[i0] += 0.5 * dt * F[i0];
                    th[i0] += 0.5 * dt * pi[i0];
                    pi[i0] = c_ou * pi[i0] + s_ou * z0;
                    th[i0] += 0.5 * dt * pi[i0];
                    if (p + 1 < n_perp) {
                        int i1 = xbase + p + 1;
                        pi[i1] += 0.5 * dt * F[i1];
                        th[i1] += 0.5 * dt * pi[i1];
                        pi[i1] = c_ou * pi[i1] + s_ou * z1;
                        th[i1] += 0.5 * dt * pi[i1];
                    }
                }
            }
        }

        for (int s = 0; s < L5; ++s) {
            int base = s * n_layer;
            for (int x = 0; x < Lx; ++x) {
                double chx = pure_gauge_chi[x];
                for (int p = 0; p < n_perp; ++p) {
                    int u = base + x * n_perp + p;
                    F[u] = -m0_sq * sin(th[u] - chx);
                }
            }
        }
        int do_meas = (step >= n_therm);

        double step_ewh = 0.0, step_ewv = 0.0;
        for (int s = 0; s < L5; ++s) {
            int is_w = (s == 0 || s == L5 - 1);
            double inv_r2 = 2.0 / (is_w ? 9.0 : 10.0);
            int base = s * n_layer, bh = s * 4 * n_layer;
            for (int x = 0; x < Lx; ++x) {
                int xp = (x + 1) % Lx;
                double A_gx = pure_gauge_chi[x] - pure_gauge_chi[xp];
                double Ax = is_w ? A_par_wall_x[x] : 0.0;
                double sKx = 0.0, scx = 0.0, sJx = 0.0, sEx = 0.0;
                for (int p = 0; p < n_perp; ++p) {
                    int i = x * n_perp + p, u = base + i;
                    double thu = th[u];
                    for (int d = 0; d < 4; ++d) {
                        int bi = bh + 4 * i + d;
                        int v = base + nbr[4 * i + d];
                        double A = (d == 0) ? A_gx : Ax;
                        double dth = thu - th[v] - A;
                        double ce = cos(dth);
                        double k = Kh[bi];
                        if (freeze_mode == 0 || (freeze_mode == 1 && is_w)) {
                            k += dt * eta_clr * (ce * R_u1_c(k) - inv_r2 * k);
                            if (k < 0.05) k = 0.05;
                            Kh[bi] = k;
                        }
                        double f = k * sin(dth);
                        F[u] -= f; F[v] += f;
                        if (do_meas) {
                            sKx += k; scx += ce; sJx += k * ce;
                            if (is_w) sEx += k * (1.0 - ce);
                            if (k < min_K) min_K = k;
                            if (k > max_K) max_K = k;
                        }
                    }
                }
                if (do_meas) {
                    int oi = x * L5 + s;
                    double inv4p = 1.0 / (double)(4 * n_perp);
                    kahan_add(sKx * inv4p, &Kp_s[oi], &Kp_c[oi]);
                    kahan_add(scx * inv4p, &cp_s[oi], &cp_c[oi]);
                    kahan_add(sJx * inv4p, &Jp_s[oi], &Jp_c[oi]);
                    if (is_w) step_ewh += sEx / (double)n_perp;
                }
            }
        }

        for (int s = 0; s < L5 - 1; ++s) {
            int is_wb = (s == 0 || s == L5 - 2);
            double inv_r2 = 2.0 / (is_wb ? 9.5 : 10.0);
            int b0 = s * n_layer, b1 = (s + 1) * n_layer;
            int bh0 = s * 4 * n_layer, bh1 = (s + 1) * 4 * n_layer;
            for (int x = 0; x < Lx; ++x) {
                double Avx = is_wb ? A_perp_wb_x[x] : 0.0;
                double sKx = 0.0, scx = 0.0, sJx = 0.0, sEx = 0.0;
                for (int p = 0; p < n_perp; ++p) {
                    int i = x * n_perp + p, bi = s * n_layer + i;
                    double dth = th[b0 + i] - th[b1 + i] - sgn_p[p] * Avx;
                    double ce = cos(dth);
                    double k = Kv[bi];
                    if (freeze_mode == 0) {
                        k += dt * eta_clr * (ce * R_u1_c(k) - inv_r2 * k);
                        if (k < 0.05) k = 0.05;
                        Kv[bi] = k;
                    } else if (freeze_mode == 1) {
                        double ks0 = 0.25 * (Kh[bh0+4*i] + Kh[bh0+4*i+1] + Kh[bh0+4*i+2] + Kh[bh0+4*i+3]);
                        double ks1 = 0.25 * (Kh[bh1+4*i] + Kh[bh1+4*i+1] + Kh[bh1+4*i+2] + Kh[bh1+4*i+3]);
                        k = 0.5 * (ks0 + ks1);
                        Kv[bi] = k;
                    }
                    double f = k * sin(dth);
                    F[b0 + i] -= f; F[b1 + i] += f;
                    if (do_meas) {
                        sKx += k; scx += ce; sJx += k * ce;
                        if (is_wb) sEx += k * (1.0 - ce);
                        if (k < min_K) min_K = k;
                        if (k > max_K) max_K = k;
                    }
                }
                if (do_meas) {
                    int oi = x * (L5 - 1) + s;
                    double invp = 1.0 / (double)n_perp;
                    kahan_add(sKx * invp, &Kv_s[oi], &Kv_c[oi]);
                    kahan_add(scx * invp, &cv_s[oi], &cv_c[oi]);
                    kahan_add(sJx * invp, &Jv_s[oi], &Jv_c[oi]);
                    if (is_wb) step_ewv += sEx / (double)n_perp;
                }
            }
        }

        for (int i = 0; i < N_site; ++i) pi[i] += 0.5 * dt * F[i];
        if (do_meas) {
            kahan_add(step_ewh, &Ewh_sum, &Ewh_cmp);
            kahan_add(step_ewv, &Ewv_sum, &Ewv_cmp);
            double kw = 0.0, kb = 0.0;
            for (int i = 0; i < n_layer; ++i) kw += pi[i] * pi[i];
            kahan_add(kw / (double)n_layer, &kin_w_sum, &kin_w_cmp);
            if (L5 >= 3) {
                int b_mid = (L5 / 2) * n_layer;
                for (int i = 0; i < n_layer; ++i) kb += pi[b_mid + i] * pi[b_mid + i];
                kahan_add(kb / (double)n_layer, &kin_b_sum, &kin_b_cmp);
            }
        }
    }

    double inv_m = 1.0 / (double)n_meas;
    for (int i = 0; i < Lx * L5; ++i) {
        out_Kp_xs[i] = Kp_s[i] * inv_m;
        out_cp_xs[i] = cp_s[i] * inv_m;
        out_Jp_xs[i] = Jp_s[i] * inv_m;
    }
    for (int i = 0; i < Lx * (L5 - 1); ++i) {
        out_Kv_xs[i] = Kv_s[i] * inv_m;
        out_cv_xs[i] = cv_s[i] * inv_m;
        out_Jv_xs[i] = Jv_s[i] * inv_m;
    }
    out_diag[0] = Ewh_sum * inv_m;
    out_diag[1] = Ewv_sum * inv_m;
    out_diag[2] = min_K;
    out_diag[3] = max_K;
    out_diag[4] = kin_w_sum * inv_m;
    out_diag[5] = kin_b_sum * inv_m;

    free(nbr); free(sgn_p); free(th); free(pi); free(F); free(Kh); free(Kv); free(s_ou_wx);
    free(Kp_s); free(Kp_c); free(cp_s); free(cp_c); free(Jp_s); free(Jp_c);
    free(Kv_s); free(Kv_c); free(cv_s); free(cv_c); free(Jv_s); free(Jv_c);
}

/* ============================================================================
 * 3. PILLAR 2 REAL-TIME SYMPLECTIC VELOCITY VERLET KERNELS
 * ============================================================================ */

/* 3A. 1D periodic planar wave speed probe averaged over (cos, sin) quadratures */
void p2_planar_wave_1d_verlet(
    int L, double s_val, double Z_val, int mode_n,
    double dt, int n_steps,
    double *out_res /* (4,): [0]=c_prop_avg, [1]=omega_avg, [2]=max_H_drift, [3]=n_cross_min */
) {
    double *phi = (double *)malloc((size_t)L * sizeof(double));
    double *pi  = (double *)malloc((size_t)L * sizeof(double));
    double *acc = (double *)malloc((size_t)L * sizeof(double));
    double *ref = (double *)malloc((size_t)L * sizeof(double));
    double q = 2.0 * M_PI * (double)mode_n / (double)L;
    double q_hat = 2.0 * sin(0.5 * q);
    double om_sum = 0.0, max_hdrift = 0.0;
    int min_cross = 1000000;

    for (int quad = 0; quad < 2; ++quad) {
        for (int x = 0; x < L; ++x) {
            ref[x] = (quad == 0) ? cos(q * (double)x) : sin(q * (double)x);
            phi[x] = 1e-3 * ref[x];
            pi[x] = 0.0;
        }
        double H0 = 0.0;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1) % L;
            double df = phi[xp] - phi[x];
            H0 += 0.5 * Z_val * pi[x] * pi[x] + 0.5 * s_val * df * df;
        }
        double p_prev = 0.0;
        for (int x = 0; x < L; ++x) p_prev += phi[x] * ref[x];
        double t_first = -1.0, t_last = -1.0;
        int n_cross = 0;

        for (int st = 1; st <= n_steps; ++st) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1) % L, xm = (x - 1 + L) % L;
                acc[x] = -s_val * (2.0 * phi[x] - phi[xp] - phi[xm]);
            }
            for (int x = 0; x < L; ++x) pi[x] += 0.5 * dt * acc[x];
            for (int x = 0; x < L; ++x) phi[x] += dt * Z_val * pi[x];
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1) % L, xm = (x - 1 + L) % L;
                acc[x] = -s_val * (2.0 * phi[x] - phi[xp] - phi[xm]);
            }
            for (int x = 0; x < L; ++x) pi[x] += 0.5 * dt * acc[x];

            double proj = 0.0;
            for (int x = 0; x < L; ++x) proj += phi[x] * ref[x];
            if (p_prev <= 0.0 && proj > 0.0) {
                double frac = -p_prev / (proj - p_prev);
                double tc = ((double)(st - 1) + frac) * dt;
                if (n_cross == 0) t_first = tc;
                t_last = tc;
                n_cross += 1;
            }
            p_prev = proj;
        }
        double Hf = 0.0;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1) % L;
            double df = phi[xp] - phi[x];
            Hf += 0.5 * Z_val * pi[x] * pi[x] + 0.5 * s_val * df * df;
        }
        double hdr = fabs(Hf - H0) / (fabs(H0) + 1e-30);
        if (hdr > max_hdrift) max_hdrift = hdr;
        if (n_cross < min_cross) min_cross = n_cross;
        double om = (n_cross >= 2) ? (2.0 * M_PI * (double)(n_cross - 1) / (t_last - t_first)) : 0.0;
        om_sum += om;
    }

    double om_avg = 0.5 * om_sum;
    out_res[0] = om_avg / q_hat;
    out_res[1] = om_avg;
    out_res[2] = max_hdrift;
    out_res[3] = (double)min_cross;
    free(phi); free(pi); free(acc); free(ref);
}

/* 3B. Localized internal rest-clock harmonic oscillator evolved by symplectic Verlet */
void p2_rest_clock_verlet(
    double Z_val, double mu_sq, double dt, int n_steps,
    double *out_res /* (3,): [0]=omega_meas, [1]=H_drift, [2]=n_cross */
) {
    double q = 1e-3, p = 0.0;
    double H0 = 0.5 * Z_val * p * p + 0.5 * mu_sq * q * q;
    double q_prev = q;
    double t_first = -1.0, t_last = -1.0;
    int n_cross = 0;
    for (int st = 1; st <= n_steps; ++st) {
        p -= 0.5 * dt * mu_sq * q;
        q += dt * Z_val * p;
        p -= 0.5 * dt * mu_sq * q;
        if (q_prev <= 0.0 && q > 0.0) {
            double frac = -q_prev / (q - q_prev);
            double tc = ((double)(st - 1) + frac) * dt;
            if (n_cross == 0) t_first = tc;
            t_last = tc;
            n_cross += 1;
        }
        q_prev = q;
    }
    double Hf = 0.5 * Z_val * p * p + 0.5 * mu_sq * q * q;
    out_res[0] = (n_cross >= 2) ? (2.0 * M_PI * (double)(n_cross - 1) / (t_last - t_first)) : 0.0;
    out_res[1] = fabs(Hf - H0) / (fabs(H0) + 1e-30);
    out_res[2] = (double)n_cross;
}

/* 3C. Real-time symplectic 5D vertical chain evolution extracting 1st KK mode frequency */
void p2_kk1_vertical_mode_verlet(
    int L5, const double *s_perp, const double *Z_s, const double *phi0,
    double dt, int n_steps,
    double *out_res /* (3,): [0]=omega_kk1, [1]=H_drift, [2]=n_cross */
) {
    double *phi = (double *)malloc((size_t)L5 * sizeof(double));
    double *pi  = (double *)calloc((size_t)L5, sizeof(double));
    double *acc = (double *)malloc((size_t)L5 * sizeof(double));
    for (int s = 0; s < L5; ++s) phi[s] = phi0[s];

    double H0 = 0.0;
    for (int s = 0; s < L5 - 1; ++s) {
        double d = phi[s + 1] - phi[s];
        H0 += 0.5 * s_perp[s] * d * d;
    }
    double p_prev = 0.0;
    for (int s = 0; s < L5; ++s) p_prev += phi[s] * phi0[s];
    double t_first = -1.0, t_last = -1.0;
    int n_cross = 0;

    for (int st = 1; st <= n_steps; ++st) {
        for (int s = 0; s < L5; ++s) {
            double lap = 0.0;
            if (s > 0) lap += s_perp[s - 1] * (phi[s] - phi[s - 1]);
            if (s < L5 - 1) lap += s_perp[s] * (phi[s] - phi[s + 1]);
            acc[s] = -lap;
        }
        for (int s = 0; s < L5; ++s) pi[s] += 0.5 * dt * acc[s];
        for (int s = 0; s < L5; ++s) phi[s] += dt * Z_s[s] * pi[s];
        for (int s = 0; s < L5; ++s) {
            double lap = 0.0;
            if (s > 0) lap += s_perp[s - 1] * (phi[s] - phi[s - 1]);
            if (s < L5 - 1) lap += s_perp[s] * (phi[s] - phi[s + 1]);
            acc[s] = -lap;
        }
        for (int s = 0; s < L5; ++s) pi[s] += 0.5 * dt * acc[s];

        double proj = 0.0;
        for (int s = 0; s < L5; ++s) proj += phi[s] * phi0[s];
        if (p_prev <= 0.0 && proj > 0.0) {
            double frac = -p_prev / (proj - p_prev);
            double tc = ((double)(st - 1) + frac) * dt;
            if (n_cross == 0) t_first = tc;
            t_last = tc;
            n_cross += 1;
        }
        p_prev = proj;
    }
    double Hf = 0.0;
    for (int s = 0; s < L5; ++s) Hf += 0.5 * Z_s[s] * pi[s] * pi[s];
    for (int s = 0; s < L5 - 1; ++s) {
        double d = phi[s + 1] - phi[s];
        Hf += 0.5 * s_perp[s] * d * d;
    }
    out_res[0] = (n_cross >= 2) ? (2.0 * M_PI * (double)(n_cross - 1) / (t_last - t_first)) : 0.0;
    out_res[1] = fabs(Hf - H0) / (fabs(H0) + 1e-30);
    out_res[2] = (double)n_cross;
    free(phi); free(pi); free(acc);
}
"""


_LIB_CACHE: tuple[ctypes.CDLL, str] | None = None


def load_cb13b_engine() -> tuple[ctypes.CDLL, str]:
    """Compile (strict IEEE-754 C99, cached in system temp outside Git) and load CB-013B C99 engine."""
    global _LIB_CACHE
    if _LIB_CACHE is not None:
        return _LIB_CACHE

    src_bytes = C99_CB13B_SRC.encode("utf-8")
    src_sha = hashlib.sha256(src_bytes).hexdigest()
    cache_dir = Path(tempfile.gettempdir()) / "cb13b_c99_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    so_path = cache_dir / f"cb13b_engine_{src_sha[:16]}.so"
    c_path = cache_dir / f"cb13b_engine_{src_sha[:16]}.c"

    if not so_path.exists():
        c_path.write_bytes(src_bytes)
        tmp_so = cache_dir / f"cb13b_engine_{src_sha[:16]}.tmp.so"
        subprocess.check_call([
            "cc", "-O3", "-std=c99", "-ffp-contract=off",
            "-Wall", "-Wextra", "-Werror",
            "-shared", "-fPIC", str(c_path), "-lm", "-o", str(tmp_so),
        ])
        tmp_so.replace(so_path)

    lib = ctypes.CDLL(str(so_path))
    dptr = ctypes.POINTER(ctypes.c_double)

    lib.run_live_4diamond_5d.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int, ctypes.c_int,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_int, ctypes.c_int,
        dptr, dptr,
        ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint32,
        dptr, dptr, dptr, dptr, dptr,
    ]
    lib.run_live_4diamond_5d.restype = None

    lib.run_live_hc5d_flux.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_double, dptr, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int, ctypes.c_int,
        dptr, dptr, dptr,
        ctypes.c_int, dptr, dptr,
        ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint32,
        dptr, dptr, dptr, dptr, dptr, dptr, dptr,
    ]
    lib.run_live_hc5d_flux.restype = None

    lib.p2_planar_wave_1d_verlet.argtypes = [
        ctypes.c_int, ctypes.c_double, ctypes.c_double, ctypes.c_int,
        ctypes.c_double, ctypes.c_int, dptr,
    ]
    lib.p2_planar_wave_1d_verlet.restype = None

    lib.p2_rest_clock_verlet.argtypes = [
        ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_int, dptr,
    ]
    lib.p2_rest_clock_verlet.restype = None

    lib.p2_kk1_vertical_mode_verlet.argtypes = [
        ctypes.c_int, dptr, dptr, dptr, ctypes.c_double, ctypes.c_int, dptr,
    ]
    lib.p2_kk1_vertical_mode_verlet.restype = None

    _LIB_CACHE = (lib, src_sha)
    return _LIB_CACHE
