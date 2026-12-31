"""CB-009 C99 engine for active 3D SU(2) ≅ S³ thermal coherence control & live continuing-CLR pacing.

Extends `su2_engine.C99_SRC` (read-only import; CB-008 files are NEVER modified) with two
strict IEEE-754 C99 kernels compiled under `-O3 -std=c99 -Wall -Wextra -Werror` (no `-ffast-math`):
  1. `run_su2_living_thermal_control`: twin smooth-CRN 3D SU(2) thermal lattices with spatially
     modulated inverse temperature `β_e = β_eq * (1 + Δβ_e)` and optional matter source `g_e`,
     evolving bond stiffness `K_e` under live `CliffordCLR` (`r = 6`, `R_SU2 = I_2(2K)/I_1(2K)`).
     Uses pre-update `K_e` for the dimensionless Jeffreys/equilibrium `drive_response_proxy` and
     alignment-energy contrasts, Kahan-compensated total monopole summation, region-specific
     non-cancelling half-window stationarity observables (`dK_core`, `dK_shell`, `dK_dip_odd`),
     and full exact slice-solver diagnostics.
  2. `run_su2_live_paced_steering`: live 3D continuing-CLR (`dK/dt ≠ 0`) gravitational beam
     steering of an active `Spin(3)` null wavepacket across exact integer step partitions
     `steps_per_int[n_trans_int]` (summing to 700 with zero truncation), with Arm B exact
     recorded-history replay, Arm C duration-weighted frozen time-average, signed per-epoch
     pre-update `drive_response_proxy`, signed Hamiltonian jumps at stiffness updates,
     work-adjusted energy closure, both-layer spin norm checks, and full slice diagnostics.

Disjoint Philox-4x32-10 namespace: `0xCB09`.
"""
from __future__ import annotations

import ctypes
from hashlib import sha256
from pathlib import Path
import subprocess

from su2_engine import C99_SRC as BASE_SU2_C99_SRC

PHILOX_NAMESPACE = 0xCB09

CTRL_EXTRA_C99 = r"""
/* ============================================================================
 * CB-009 Kernel 1: Living 3D SU(2) Thermal Control + Optional Unpinned Source
 * ============================================================================ */
static inline void kahan_add(double val, double *sum, double *comp) {
    double y = val - *comp;
    double t = *sum + y;
    *comp = (t - *sum) - y;
    *sum = t;
}

void run_su2_living_thermal_control(
    int L, double beta_eq, double K_eq, double c_inf,
    const double *dbeta3_dm,     /* optional [3*L^3] fractional inverse-temp modulation */
    const double *g3_dm,         /* optional [3*L^3] positive Skyrmion matter source */
    const double *dip_probe_dm,  /* optional [3*L^3] unit dipole mask for odd stationarity */
    int n_therm0, int n_epochs, int n_discard, int sweeps_per_ep, int n_or, double eta_dt,
    uint32_t k0, uint32_t k1,
    double *K_mean_xyz_d_out,    /* [L,L,L,3] production mean K_e */
    double *diag_out             /* length 24 */
) {
    const int N = L * L * L, M3 = 3 * N;
    double *q0   = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *q1   = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K3   = (double *)malloc(sizeof(double) * (size_t)M3);
    double *Kacc = (double *)calloc((size_t)M3, sizeof(double));
    double *dE   = (double *)malloc(sizeof(double) * (size_t)M3);
    double *b3   = (double *)malloc(sizeof(double) * (size_t)M3);
    unsigned char *reg = (unsigned char *)calloc((size_t)M3, 1);

    const double half = 0.5 * (double)L;
    for (int i = 0; i < N; ++i) {
        q0[4*i] = 1.0; q0[4*i+1] = 0.0; q0[4*i+2] = 0.0; q0[4*i+3] = 0.0;
    }
    for (int e = 0; e < M3; ++e) {
        K3[e] = K_eq;
        double db = dbeta3_dm ? dbeta3_dm[e] : 0.0;
        b3[e] = beta_eq * (1.0 + db);
    }
    /* Precompute region bitmask: bit0 = core (r <= 4.5), bit1 = shell (7.5 <= r <= 10.5) */
    for (int x = 0; x < L; ++x) {
        double dx = (x <= L / 2) ? (double)x : (double)(x - L);
        for (int y = 0; y < L; ++y) {
            double dy = (y <= L / 2) ? (double)y : (double)(y - L);
            for (int z = 0; z < L; ++z) {
                double dz = (z <= L / 2) ? (double)z : (double)(z - L);
                int si = idx3(x, y, z, L, L);
                for (int mu = 0; mu < 3; ++mu) {
                    double mx = dx + (mu == 0 ? 0.5 : 0.0);
                    double my = dy + (mu == 1 ? 0.5 : 0.0);
                    double mz = dz + (mu == 2 ? 0.5 : 0.0);
                    if (mx >  half) mx -= (double)L;
                    if (mx < -half) mx += (double)L;
                    if (my >  half) my -= (double)L;
                    if (my < -half) my += (double)L;
                    if (mz >  half) mz -= (double)L;
                    if (mz < -half) mz += (double)L;
                    double r = sqrt(mx*mx + my*my + mz*mz);
                    unsigned char m = 0;
                    if (r <= 4.5) m |= 1u;
                    if (r >= 7.5 && r <= 10.5) m |= 2u;
                    reg[mu * N + si] = m;
                }
            }
        }
    }

    slice_diag_t sd = {0, 0, 0, 0.0};
    uint32_t sw = 1u;
    double t0 = 2.0 * beta_eq * K_eq;

    /* Equilibrate flat reference lattice q0 */
    for (int s = 0; s < n_therm0; ++s) {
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
                        double h[4] = {0, 0, 0, 0};
                        for (int d = 0; d < 6; ++d)
                            for (int c = 0; c < 4; ++c) h[c] += t0 * q0[4*n6[d] + c];
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h, &q0[4*si], uy, uw, g4,
                            (uint32_t)si, sw, (uint32_t)p, k0, k1, &q0[4*si], &sd);
                    }
                }
            }
        sw++;
    }
    memcpy(q1, q0, sizeof(double) * 4 * (size_t)N);

    double min_K = K_eq, max_K = K_eq;
    double sum_dK = 0.0, sum_dK_c = 0.0;
    double dK_h1 = 0.0, dK_h2 = 0.0;
    double sum_core = 0.0, core_h1 = 0.0, core_h2 = 0.0;
    double sum_shell = 0.0, shell_h1 = 0.0, shell_h2 = 0.0;
    double sum_dip = 0.0, dip_h1 = 0.0, dip_h2 = 0.0;
    double sum_cool_ec = 0.0, sum_warm_ec = 0.0, sum_drp = 0.0;
    int n_prod = n_epochs - n_discard;
    int half_prod = n_prod / 2, cnt_h1 = 0, cnt_h2 = 0;
    double inv_sw = 1.0 / (double)sweeps_per_ep;

    for (int ep = 0; ep < n_epochs; ++ep) {
        memset(dE, 0, sizeof(double) * (size_t)M3);
        for (int ss = 0; ss < sweeps_per_ep; ++ss) {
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
                            double h0[4] = {0, 0, 0, 0}, h1[4] = {0, 0, 0, 0};
                            double ks[6] = {
                                2.0 * b3[si]          * K3[si],
                                2.0 * b3[n6[1]]       * K3[n6[1]],
                                2.0 * b3[N + si]      * K3[N + si],
                                2.0 * b3[N + n6[3]]   * K3[N + n6[3]],
                                2.0 * b3[2*N + si]    * K3[2*N + si],
                                2.0 * b3[2*N + n6[5]] * K3[2*N + n6[5]]
                            };
                            for (int d = 0; d < 6; ++d)
                                for (int c = 0; c < 4; ++c) {
                                    h0[c] += t0    * q0[4*n6[d] + c];
                                    h1[c] += ks[d] * q1[4*n6[d] + c];
                                }
                            double uy, uw, g4[4];
                            draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                            su2_slice_smooth_exact(h0, &q0[4*si], uy, uw, g4,
                                (uint32_t)si, sw, (uint32_t)p, k0, k1, &q0[4*si], &sd);
                            su2_slice_smooth_exact(h1, &q1[4*si], uy, uw, g4,
                                (uint32_t)si, sw, (uint32_t)p, k0, k1, &q1[4*si], &sd);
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
                                double h0[4] = {0, 0, 0, 0}, h1[4] = {0, 0, 0, 0};
                                double ks[6] = {
                                    b3[si]          * K3[si],
                                    b3[n6[1]]       * K3[n6[1]],
                                    b3[N + si]      * K3[N + si],
                                    b3[N + n6[3]]   * K3[N + n6[3]],
                                    b3[2*N + si]    * K3[2*N + si],
                                    b3[2*N + n6[5]] * K3[2*N + n6[5]]
                                };
                                for (int d = 0; d < 6; ++d)
                                    for (int c = 0; c < 4; ++c) {
                                        h0[c] += q0[4*n6[d] + c];
                                        h1[c] += ks[d] * q1[4*n6[d] + c];
                                    }
                                double n0 = h0[0]*h0[0]+h0[1]*h0[1]+h0[2]*h0[2]+h0[3]*h0[3];
                                if (n0 > 1e-24) {
                                    double *qs = &q0[4*si];
                                    double sc = 2.0*(qs[0]*h0[0]+qs[1]*h0[1]+qs[2]*h0[2]+qs[3]*h0[3])/n0;
                                    double qn = 0.0;
                                    for (int c = 0; c < 4; ++c) { qs[c] = sc*h0[c] - qs[c]; qn += qs[c]*qs[c]; }
                                    double iv = 1.0 / sqrt(qn);
                                    for (int c = 0; c < 4; ++c) qs[c] *= iv;
                                }
                                double n1 = h1[0]*h1[0]+h1[1]*h1[1]+h1[2]*h1[2]+h1[3]*h1[3];
                                if (n1 > 1e-24) {
                                    double *qs = &q1[4*si];
                                    double sc = 2.0*(qs[0]*h1[0]+qs[1]*h1[1]+qs[2]*h1[2]+qs[3]*h1[3])/n1;
                                    double qn = 0.0;
                                    for (int c = 0; c < 4; ++c) { qs[c] = sc*h1[c] - qs[c]; qn += qs[c]*qs[c]; }
                                    double iv = 1.0 / sqrt(qn);
                                    for (int c = 0; c < 4; ++c) qs[c] *= iv;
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
                        int i = idx3(x, y, z, L, L);
                        int n3[3] = {idx3(xp,y,z,L,L), idx3(x,yp,z,L,L), idx3(x,y,zp,L,L)};
                        for (int d = 0; d < 3; ++d) {
                            const double *a0 = &q0[4*i], *b0 = &q0[4*n3[d]];
                            const double *a1 = &q1[4*i], *b1 = &q1[4*n3[d]];
                            dE[d*N + i] += (a1[0]*b1[0]+a1[1]*b1[1]+a1[2]*b1[2]+a1[3]*b1[3])
                                         - (a0[0]*b0[0]+a0[1]*b0[1]+a0[2]*b0[2]+a0[3]*b0[3]);
                        }
                    }
                }
            }
        }

        /* Compute pre-update K_e alignment-energy contrasts & dimensionless drive_response_proxy */
        double cool_ec_ep = 0.0, warm_ec_ep = 0.0, drp_ep = 0.0;
        if (ep >= n_discard && dbeta3_dm) {
            for (int e = 0; e < M3; ++e) {
                double db = dbeta3_dm[e];
                if (db != 0.0) {
                    double dc = dE[e] * inv_sw;
                    double ke_pre = K3[e];
                    drp_ep += 2.0 * beta_eq * ke_pre * db * dc;
                    if (db > 0.0) cool_ec_ep +=  2.0 * ke_pre * dc;
                    else          warm_ec_ep += -2.0 * ke_pre * dc;
                }
            }
        }

        /* Live SU(2) CliffordCLR bond stiffness update */
        for (int e = 0; e < M3; ++e) {
            double c_used = c_inf + dE[e] * inv_sw - (g3_dm ? g3_dm[e] : 0.0);
            double ke = K3[e];
            double kn = ke + eta_dt * (c_used * bessel_R_su2(ke) - ke / 3.0);
            if (kn < 0.05) kn = 0.05;
            K3[e] = kn;
            if (kn < min_K) min_K = kn;
            if (kn > max_K) max_K = kn;
        }

        if (ep >= n_discard) {
            double dK_ep = 0.0, dK_c = 0.0;
            double core_ep = 0.0, shell_ep = 0.0, dip_ep = 0.0;
            for (int e = 0; e < M3; ++e) {
                double dk = K_eq - K3[e];
                kahan_add(dk, &dK_ep, &dK_c);
                Kacc[e] += K3[e];
                if (reg[e] & 1u) core_ep += dk;
                if (reg[e] & 2u) shell_ep += dk;
                if (dip_probe_dm) dip_ep += (K3[e] - K_eq) * dip_probe_dm[e];
            }
            kahan_add(dK_ep, &sum_dK, &sum_dK_c);
            sum_core += core_ep; sum_shell += shell_ep; sum_dip += dip_ep;
            sum_cool_ec += cool_ec_ep; sum_warm_ec += warm_ec_ep; sum_drp += drp_ep;
            if (ep - n_discard < half_prod) {
                dK_h1 += dK_ep; core_h1 += core_ep; shell_h1 += shell_ep; dip_h1 += dip_ep;
                cnt_h1++;
            } else {
                dK_h2 += dK_ep; core_h2 += core_ep; shell_h2 += shell_ep; dip_h2 += dip_ep;
                cnt_h2++;
            }
        }
    }

    if (K_mean_xyz_d_out) {
        double inv_p = 1.0 / (double)n_prod;
        for (int i = 0; i < N; ++i)
            for (int d = 0; d < 3; ++d)
                K_mean_xyz_d_out[3*i + d] = Kacc[d*N + i] * inv_p;
    }

    double inv_p = 1.0 / (double)n_prod;
    double inv_h1 = (cnt_h1 > 0) ? 1.0 / (double)cnt_h1 : 0.0;
    double inv_h2 = (cnt_h2 > 0) ? 1.0 / (double)cnt_h2 : 0.0;
    diag_out[0]  = min_K;
    diag_out[1]  = max_K;
    diag_out[2]  = sum_dK * inv_p;
    diag_out[3]  = dK_h1 * inv_h1;
    diag_out[4]  = dK_h2 * inv_h2;
    diag_out[5]  = sum_cool_ec * inv_p;
    diag_out[6]  = sum_warm_ec * inv_p;
    diag_out[7]  = sum_drp * inv_p;
    diag_out[8]  = sum_core * inv_p;
    diag_out[9]  = core_h1 * inv_h1;
    diag_out[10] = core_h2 * inv_h2;
    diag_out[11] = sum_shell * inv_p;
    diag_out[12] = shell_h1 * inv_h1;
    diag_out[13] = shell_h2 * inv_h2;
    diag_out[14] = sum_dip * inv_p;
    diag_out[15] = dip_h1 * inv_h1;
    diag_out[16] = dip_h2 * inv_h2;
    diag_out[17] = (double)sd.n_calls;
    diag_out[18] = (double)sd.n_bad_bracket;
    diag_out[19] = (double)sd.n_iter_cap;
    diag_out[20] = sd.max_root_err;
    diag_out[21] = (double)n_prod;
    diag_out[22] = (double)cnt_h1;
    diag_out[23] = (double)cnt_h2;

    free(q0); free(q1); free(K3); free(Kacc); free(dE); free(b3); free(reg);
}

/* ============================================================================
 * CB-009 Kernel 2: Live 3D Continuing-CLR (dK/dt != 0) Paced Beam Steering
 * ============================================================================ */
void run_su2_live_paced_steering(
    int L, int Nx, int Ny, int Nz,
    double beta_eq, double K_eq, double c_inf,
    const double *dip_dm,         /* unit zero-monopole dbeta dipole [3*L^3] */
    const double *u_sched,        /* length n_pre_ctrl + n_trans_int */
    int n_pre_ctrl,
    int n_trans_int,
    const int *steps_per_int,     /* exact step count per transit interval (sum = 700) */
    double R_cut,
    const double *SA0, const double *SB0,
    double J_par, double J_perp, double dt_spin,
    int sweeps_per_ep, int n_or, double eta_dt,
    uint32_t k0, uint32_t k1,
    double *drp_per_ep_out,       /* optional length n_pre_ctrl + n_trans_int */
    double *diag_out              /* length 24 */
) {
    const int NL = L * L * L, M3L = 3 * NL, N = Nx * Ny * Nz;
    const int M_tot = n_pre_ctrl + n_trans_int;
    double *q0 = (double *)malloc(sizeof(double) * 4 * (size_t)NL);
    double *q1 = (double *)malloc(sizeof(double) * 4 * (size_t)NL);
    double *K3 = (double *)malloc(sizeof(double) * (size_t)M3L);
    double *dE = (double *)malloc(sizeof(double) * (size_t)M3L);
    double *K3_hist = (double *)malloc(sizeof(double) * (size_t)(n_trans_int * M3L));
    double *K3_avg  = (double *)calloc((size_t)M3L, sizeof(double));
    for (int i = 0; i < NL; ++i) {
        q0[4*i] = 1.0; q0[4*i+1] = 0.0; q0[4*i+2] = 0.0; q0[4*i+3] = 0.0;
    }
    for (int e = 0; e < M3L; ++e) K3[e] = K_eq;

    int total_steps = 0;
    for (int m = 0; m < n_trans_int; ++m) total_steps += steps_per_int[m];

    slice_diag_t sd = {0, 0, 0, 0.0};
    uint32_t sw = 1u;
    double t0 = 2.0 * beta_eq * K_eq;

    /* Equilibrate flat reference lattice q0 */
    for (int s = 0; s < 60; ++s) {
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
                        double h[4] = {0, 0, 0, 0};
                        for (int d = 0; d < 6; ++d)
                            for (int c = 0; c < 4; ++c) h[c] += t0 * q0[4*n6[d] + c];
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)p, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h, &q0[4*si], uy, uw, g4,
                            (uint32_t)si, sw, (uint32_t)p, k0, k1, &q0[4*si], &sd);
                    }
                }
            }
        sw++;
    }
    memcpy(q1, q0, sizeof(double) * 4 * (size_t)NL);

    double min_K = K_eq, max_K = K_eq, max_abs_dK_live = 0.0, max_dip_K = 0.0;
    double sum_drp = 0.0, inv_sw = 1.0 / (double)sweeps_per_ep;

    #define DO_CTRL_EPOCH(EP_IDX, U_AMP) do { \
        double _u = (U_AMP); \
        memset(dE, 0, sizeof(double) * (size_t)M3L); \
        for (int _ss = 0; _ss < sweeps_per_ep; ++_ss) { \
            for (int _p = 0; _p < 2; ++_p) \
                for (int _x = 0; _x < L; ++_x) { \
                    int _xp = (_x + 1 == L) ? 0 : _x + 1, _xm = (_x == 0) ? L - 1 : _x - 1; \
                    for (int _y = 0; _y < L; ++_y) { \
                        int _yp = (_y + 1 == L) ? 0 : _y + 1, _ym = (_y == 0) ? L - 1 : _y - 1; \
                        for (int _z = 0; _z < L; ++_z) { \
                            if (((_x + _y + _z) & 1) != _p) continue; \
                            int _zp = (_z + 1 == L) ? 0 : _z + 1, _zm = (_z == 0) ? L - 1 : _z - 1; \
                            int _si = idx3(_x, _y, _z, L, L); \
                            int _n6[6] = {idx3(_xp,_y,_z,L,L), idx3(_xm,_y,_z,L,L), idx3(_x,_yp,_z,L,L), \
                                          idx3(_x,_ym,_z,L,L), idx3(_x,_y,_zp,L,L), idx3(_x,_y,_zm,L,L)}; \
                            int _e6[6] = {_si, _n6[1], NL + _si, NL + _n6[3], 2*NL + _si, 2*NL + _n6[5]}; \
                            double _h0[4] = {0,0,0,0}, _h1[4] = {0,0,0,0}; \
                            for (int _d = 0; _d < 6; ++_d) { \
                                double _be = beta_eq * (1.0 + _u * dip_dm[_e6[_d]]); \
                                double _kk = 2.0 * _be * K3[_e6[_d]]; \
                                for (int _c = 0; _c < 4; ++_c) { \
                                    _h0[_c] += t0  * q0[4*_n6[_d] + _c]; \
                                    _h1[_c] += _kk * q1[4*_n6[_d] + _c]; \
                                } \
                            } \
                            double _uy, _uw, _g4[4]; \
                            draw_smooth_rng((uint32_t)_si, sw, (uint32_t)_p, k0, k1, &_uy, &_uw, _g4); \
                            su2_slice_smooth_exact(_h0, &q0[4*_si], _uy, _uw, _g4, \
                                (uint32_t)_si, sw, (uint32_t)_p, k0, k1, &q0[4*_si], &sd); \
                            su2_slice_smooth_exact(_h1, &q1[4*_si], _uy, _uw, _g4, \
                                (uint32_t)_si, sw, (uint32_t)_p, k0, k1, &q1[4*_si], &sd); \
                        } \
                    } \
                } \
            for (int _ro = 0; _ro < n_or; ++_ro) \
                for (int _p = 0; _p < 2; ++_p) \
                    for (int _x = 0; _x < L; ++_x) { \
                        int _xp = (_x + 1 == L) ? 0 : _x + 1, _xm = (_x == 0) ? L - 1 : _x - 1; \
                        for (int _y = 0; _y < L; ++_y) { \
                            int _yp = (_y + 1 == L) ? 0 : _y + 1, _ym = (_y == 0) ? L - 1 : _y - 1; \
                            for (int _z = 0; _z < L; ++_z) { \
                                if (((_x + _y + _z) & 1) != _p) continue; \
                                int _zp = (_z + 1 == L) ? 0 : _z + 1, _zm = (_z == 0) ? L - 1 : _z - 1; \
                                int _si = idx3(_x, _y, _z, L, L); \
                                int _n6[6] = {idx3(_xp,_y,_z,L,L), idx3(_xm,_y,_z,L,L), idx3(_x,_yp,_z,L,L), \
                                              idx3(_x,_ym,_z,L,L), idx3(_x,_y,_zp,L,L), idx3(_x,_y,_zm,L,L)}; \
                                int _e6[6] = {_si, _n6[1], NL + _si, NL + _n6[3], 2*NL + _si, 2*NL + _n6[5]}; \
                                double _h0[4] = {0,0,0,0}, _h1[4] = {0,0,0,0}; \
                                for (int _d = 0; _d < 6; ++_d) { \
                                    double _kk = (1.0 + _u * dip_dm[_e6[_d]]) * K3[_e6[_d]]; \
                                    for (int _c = 0; _c < 4; ++_c) { \
                                        _h0[_c] += q0[4*_n6[_d] + _c]; \
                                        _h1[_c] += _kk * q1[4*_n6[_d] + _c]; \
                                    } \
                                } \
                                double _n0 = _h0[0]*_h0[0]+_h0[1]*_h0[1]+_h0[2]*_h0[2]+_h0[3]*_h0[3]; \
                                if (_n0 > 1e-24) { \
                                    double *_qs = &q0[4*_si]; \
                                    double _sc = 2.0*(_qs[0]*_h0[0]+_qs[1]*_h0[1]+_qs[2]*_h0[2]+_qs[3]*_h0[3])/_n0; \
                                    double _qn = 0.0; \
                                    for (int _c = 0; _c < 4; ++_c) { _qs[_c] = _sc*_h0[_c] - _qs[_c]; _qn += _qs[_c]*_qs[_c]; } \
                                    double _iv = 1.0 / sqrt(_qn); \
                                    for (int _c = 0; _c < 4; ++_c) _qs[_c] *= _iv; \
                                } \
                                double _n1 = _h1[0]*_h1[0]+_h1[1]*_h1[1]+_h1[2]*_h1[2]+_h1[3]*_h1[3]; \
                                if (_n1 > 1e-24) { \
                                    double *_qs = &q1[4*_si]; \
                                    double _sc = 2.0*(_qs[0]*_h1[0]+_qs[1]*_h1[1]+_qs[2]*_h1[2]+_qs[3]*_h1[3])/_n1; \
                                    double _qn = 0.0; \
                                    for (int _c = 0; _c < 4; ++_c) { _qs[_c] = _sc*_h1[_c] - _qs[_c]; _qn += _qs[_c]*_qs[_c]; } \
                                    double _iv = 1.0 / sqrt(_qn); \
                                    for (int _c = 0; _c < 4; ++_c) _qs[_c] *= _iv; \
                                } \
                            } \
                        } \
                    } \
            sw++; \
            for (int _x = 0; _x < L; ++_x) { \
                int _xp = (_x + 1 == L) ? 0 : _x + 1; \
                for (int _y = 0; _y < L; ++_y) { \
                    int _yp = (_y + 1 == L) ? 0 : _y + 1; \
                    for (int _z = 0; _z < L; ++_z) { \
                        int _zp = (_z + 1 == L) ? 0 : _z + 1; \
                        int _i = idx3(_x, _y, _z, L, L); \
                        int _n3[3] = {idx3(_xp,_y,_z,L,L), idx3(_x,_yp,_z,L,L), idx3(_x,_y,_zp,L,L)}; \
                        for (int _d = 0; _d < 3; ++_d) { \
                            const double *_a0 = &q0[4*_i], *_b0 = &q0[4*_n3[_d]]; \
                            const double *_a1 = &q1[4*_i], *_b1 = &q1[4*_n3[_d]]; \
                            dE[_d*NL + _i] += (_a1[0]*_b1[0]+_a1[1]*_b1[1]+_a1[2]*_b1[2]+_a1[3]*_b1[3]) \
                                            - (_a0[0]*_b0[0]+_a0[1]*_b0[1]+_a0[2]*_b0[2]+_a0[3]*_b0[3]); \
                        } \
                    } \
                } \
            } \
        } \
        /* Pre-update K_e dimensionless drive_response_proxy (signed) */ \
        double _drp_ep = 0.0; \
        if (_u != 0.0) { \
            for (int _e = 0; _e < M3L; ++_e) { \
                _drp_ep += 2.0 * beta_eq * K3[_e] * (_u * dip_dm[_e]) * (dE[_e] * inv_sw); \
            } \
        } \
        sum_drp += _drp_ep; \
        if (drp_per_ep_out && (EP_IDX) < M_tot) drp_per_ep_out[(EP_IDX)] = _drp_ep; \
        for (int _e = 0; _e < M3L; ++_e) { \
            double _ke = K3[_e]; \
            double _kn = _ke + eta_dt * ((c_inf + dE[_e] * inv_sw) * bessel_R_su2(_ke) - _ke / 3.0); \
            if (_kn < 0.05) _kn = 0.05; \
            K3[_e] = _kn; \
            if (_kn < min_K) min_K = _kn; \
            if (_kn > max_K) max_K = _kn; \
        } \
    } while (0)

    for (int m = 0; m < n_pre_ctrl; ++m) {
        DO_CTRL_EPOCH(m, u_sched[m]);
    }

    double *SA = (double *)malloc(sizeof(double) * 3 * (size_t)N);
    double *SB = (double *)malloc(sizeof(double) * 3 * (size_t)N);
    double *Kx = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ky = (double *)malloc(sizeof(double) * (size_t)N);
    double *Kz = (double *)malloc(sizeof(double) * (size_t)N);
    double *Ss = (double *)malloc(sizeof(double) * (size_t)N);
    memcpy(SA, SA0, sizeof(double) * 3 * (size_t)N);
    memcpy(SB, SB0, sizeof(double) * 3 * (size_t)N);
    double Px0 = 0.0, Py0 = 0.0;
    bilayer_box_momentum(Nx, Ny, Nz, SA, SB, &Px0, &Py0);

    double max_dH_int = 0.0, sum_dH_jump = 0.0;
    double H_init = 0.0, H_prev_end = 0.0, H_final = 0.0;
    double inv_tot_steps = 1.0 / (double)total_steps;

    for (int m = 0; m < n_trans_int; ++m) {
        DO_CTRL_EPOCH(n_pre_ctrl + m, u_sched[n_pre_ctrl + m]);
        memcpy(&K3_hist[m * M3L], K3, sizeof(double) * (size_t)M3L);
        double w_m = (double)steps_per_int[m] * inv_tot_steps;
        double dip_m = 0.0;
        for (int e = 0; e < M3L; ++e) {
            K3_avg[e] += w_m * K3[e];
            double adk = fabs(K3[e] - K_eq);
            if (adk > max_abs_dK_live) max_abs_dK_live = adk;
            dip_m += (K3[e] - K_eq) * dip_dm[e];
        }
        if (fabs(dip_m) > max_dip_K) max_dip_K = fabs(dip_m);
        embed_K3_dirmajor_su2(L, Nx, Ny, Nz, K_eq, R_cut, K3, Kx, Ky, Kz, Ss);
        double E0 = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, 0.0);
        if (m == 0) H_init = E0;
        else        sum_dH_jump += (E0 - H_prev_end);
        for (int st = 0; st < steps_per_int[m]; ++st)
            bilayer_step_S2_box(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, 0.0, dt_spin);
        double E1 = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, 0.0);
        double dr = fabs(E1 - E0) / fmax(fabs(E0), 1e-30);
        if (dr > max_dH_int) max_dH_int = dr;
        H_prev_end = E1;
        H_final = E1;
    }
    double work_closure_rel = fabs((H_final - H_init) - sum_dH_jump) / fmax(fabs(H_init), 1e-30);
    double Pxe = 0.0, Pye = 0.0, max_ne_A = 0.0, max_ne_B = 0.0;
    bilayer_box_momentum(Nx, Ny, Nz, SA, SB, &Pxe, &Pye);
    for (int i = 0; i < N; ++i) {
        double na = fabs(sqrt(SA[3*i]*SA[3*i]+SA[3*i+1]*SA[3*i+1]+SA[3*i+2]*SA[3*i+2]) - 1.0);
        double nb = fabs(sqrt(SB[3*i]*SB[3*i]+SB[3*i+1]*SB[3*i+1]+SB[3*i+2]*SB[3*i+2]) - 1.0);
        if (na > max_ne_A) max_ne_A = na;
        if (nb > max_ne_B) max_ne_B = nb;
    }
    double defl_live = -(Pye - Py0) / fmax(fabs(Px0), 1e-30);

    /* Arm B: exact recorded-history replay of K3_hist across exact steps_per_int */
    memcpy(SA, SA0, sizeof(double) * 3 * (size_t)N);
    memcpy(SB, SB0, sizeof(double) * 3 * (size_t)N);
    for (int m = 0; m < n_trans_int; ++m) {
        embed_K3_dirmajor_su2(L, Nx, Ny, Nz, K_eq, R_cut, &K3_hist[m * M3L], Kx, Ky, Kz, Ss);
        for (int st = 0; st < steps_per_int[m]; ++st)
            bilayer_step_S2_box(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, 0.0, dt_spin);
    }
    bilayer_box_momentum(Nx, Ny, Nz, SA, SB, &Pxe, &Pye);
    double defl_rep = -(Pye - Py0) / fmax(fabs(Px0), 1e-30);

    /* Arm C: duration-weighted frozen time-average K3_avg across all total_steps */
    memcpy(SA, SA0, sizeof(double) * 3 * (size_t)N);
    memcpy(SB, SB0, sizeof(double) * 3 * (size_t)N);
    embed_K3_dirmajor_su2(L, Nx, Ny, Nz, K_eq, R_cut, K3_avg, Kx, Ky, Kz, Ss);
    double E_avg0 = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, 0.0);
    for (int st = 0; st < total_steps; ++st)
        bilayer_step_S2_box(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, 0.0, dt_spin);
    double E_avg1 = bilayer_box_energy(Nx, Ny, Nz, SA, SB, Kx, Ky, Kz, Ss, J_par, J_perp, 0.0);
    double dH_avg = fabs(E_avg1 - E_avg0) / fmax(fabs(E_avg0), 1e-30);
    bilayer_box_momentum(Nx, Ny, Nz, SA, SB, &Pxe, &Pye);
    double defl_avg = -(Pye - Py0) / fmax(fabs(Px0), 1e-30);

    diag_out[0]  = defl_live;
    diag_out[1]  = defl_rep;
    diag_out[2]  = defl_avg;
    diag_out[3]  = max_dH_int;
    diag_out[4]  = work_closure_rel;
    diag_out[5]  = sum_dH_jump;
    diag_out[6]  = H_init;
    diag_out[7]  = H_final;
    diag_out[8]  = dH_avg;
    diag_out[9]  = max_ne_A;
    diag_out[10] = max_ne_B;
    diag_out[11] = min_K;
    diag_out[12] = max_K;
    diag_out[13] = max_abs_dK_live;
    diag_out[14] = max_dip_K;
    diag_out[15] = sum_drp;
    diag_out[16] = (double)sd.n_calls;
    diag_out[17] = (double)sd.n_bad_bracket;
    diag_out[18] = (double)sd.n_iter_cap;
    diag_out[19] = sd.max_root_err;
    diag_out[20] = (double)total_steps;
    diag_out[21] = Px0;
    diag_out[22] = 0.0;
    diag_out[23] = 0.0;

    #undef DO_CTRL_EPOCH
    free(q0); free(q1); free(K3); free(dE); free(K3_hist); free(K3_avg);
    free(SA); free(SB); free(Kx); free(Ky); free(Kz); free(Ss);
}
"""

C99_SRC = BASE_SU2_C99_SRC + CTRL_EXTRA_C99
C99_SHA256 = sha256(C99_SRC.encode("utf-8")).hexdigest()


def make_cb09_philox_key(stage_id: int, job_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Deterministic disjoint Philox-4x32-10 key in namespace 0xCB09."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= job_id < (1 << 32)
    k0 = (PHILOX_NAMESPACE << 16) | (stage_id << 8) | sub_id
    return int(k0), int(job_id)


def compile_ctrl_engine(build_dir: str | Path) -> ctypes.CDLL:
    """Compile CB-009 C99 engine with strict IEEE-754 flags (`-O3 -std=c99 -Wall -Wextra -Werror`, NO `-ffast-math`)."""
    bd = Path(build_dir)
    bd.mkdir(parents=True, exist_ok=True)
    src = bd / "ctrl_engine.c"
    so = bd / "ctrl_engine.so"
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

    # Base SU(2) kernels
    lib.eval_su2_bessel_table.argtypes = [c_i, dp, dp, dp]
    lib.verify_su2_slice_moments.argtypes = [c_d, c_i, c_i, c_u, c_u, dp]
    lib.sample_su2_calib_and_helicity.argtypes = [
        c_i, c_d, c_i, c_i, c_i, c_i, c_u, c_u, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.relax_su2_skyrmion.argtypes = [
        c_i, c_d, c_d, c_d, c_d, c_i, c_d, c_d, dp, dp, dp, dp,
    ]
    lib.eval_su2_skyrmion_sources.argtypes = [
        c_i, c_d, c_d, c_d, c_d, dp, dp, dp, dp, dp,
    ]
    # CB-009 active control & live pacing kernels
    lib.run_su2_living_thermal_control.argtypes = [
        c_i, c_d, c_d, c_d, dp, dp, dp,
        c_i, c_i, c_i, c_i, c_i, c_d, c_u, c_u,
        dp, dp,
    ]
    lib.run_su2_live_paced_steering.argtypes = [
        c_i, c_i, c_i, c_i, c_d, c_d, c_d,
        dp, dp, c_i, c_i, ip, c_d, dp, dp,
        c_d, c_d, c_d, c_i, c_i, c_d, c_u, c_u,
        dp, dp,
    ]
    return lib
