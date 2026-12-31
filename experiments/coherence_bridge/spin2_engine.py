"""CB-010 C99 Shared-Library Engine & Disjoint 0xCB10 Philox Key Generator.

Zero edits to prior CB-001..CB-009 files: composes `su2_engine.C99_SRC` and
`ctrl_engine.C99_CTRL_SRC` with new CB-010 kernels compiled under
`-O3 -std=c99 -Wall -Wextra -Werror`:
  - Pillar 1: Single-connected even-parity 3D FCC (`r = 12`, `(x+y+z) % 2 == 0`)
    living `SU(2)` CliffordCLR thermal bath (`sample_even_fcc_snaps`,
    `run_even_fcc_living_quad`) + live 3D FCC 4-arm Poynting-flux LIGO
    interferometer (`fcc_ligo_exact_arms`) + even-sublattice FFT Yukawa rods.
  - Pillar 2: `Lz = 144` first-passage dynamical FCC bond-wave solver
    (`run_fcc_gw_first_passage`) with compact raised-cosine burst, causal
    `kappa_R = 0` and linearized-CLR controls, post-burst free-flight symplectic
    energy conservation, global spatial-flux-free trace integral, and live
    time-varying 4-arm differential travel-time interferometer.
  - Pillar 3: Single-field `SU(2) ≅ S³` geodesic Verlet (`run_single_field_su2_fly`)
    + full canonical living-inertia `H(q, p, K, Pi)` 5-stage 3-way symplectic
    Strang integrator (`run_full_canonical_twoway`).

Disjoint Philox-4x32-10 namespace: `0xCB10`.
"""
from __future__ import annotations

import ctypes
import math
import subprocess
from pathlib import Path
from typing import Any

import numpy as np

from ctrl_engine import CTRL_EXTRA_C99
from su2_engine import C99_SRC

CB10_NAMESPACE = 0xCB10


def make_cb10_philox_key(stage_id: int, job_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Strictly disjoint Philox-4x32-10 key stream under namespace `0xCB10`."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= job_id < (1 << 32)
    k0 = ((CB10_NAMESPACE & 0xFFFF) << 16) | ((stage_id & 0xFF) << 8) | (sub_id & 0xFF)
    k1 = job_id & 0xFFFFFFFF
    return int(k0), int(k1)


C99_CB10_SRC = r"""
/* =========================================================================
 * CB-010 Kernels: Even-Parity FCC (r=12) Living SU(2), First-Passage GW +
 * Live 4-Arm LIGO, and Single-Field S^3 + Full Canonical H(q,p,K,Pi) Strang
 * ========================================================================= */

static const int FCC_DX[6] = { 1,  1,  1,  1,  0,  0};
static const int FCC_DY[6] = { 1, -1,  0,  0,  1,  1};
static const int FCC_DZ[6] = { 0,  0,  1, -1,  1, -1};

/* -------------------------------------------------------------------------
 * Pillar 1: Single-Connected Even-Parity FCC (r = 12) Living SU(2) Lattice
 * Only sites with ((x + y + z) & 1) == 0 are active (N_act = L^3 / 2).
 * Exact 4-color independent-set coloring: col = ((x & 1) << 1) | (y & 1).
 * ------------------------------------------------------------------------- */

void sample_even_fcc_snaps(
    int L, double t_o4, int n_therm, int n_meas, int stride, int n_or,
    uint32_t k0, uint32_t k1,
    double *snaps_out_or_null, /* [n_meas * 6 * L^3] if non-NULL, 0 on odd sites */
    double *c_mean_out, double *sd_out /* [4]: n_calls, bad, cap, max_err */
) {
    const int N = L * L * L;
    const int N_act = N / 2;
    const int M6_act = 6 * N_act;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    for (int i = 0; i < N; ++i) { q[4*i] = 1.0; q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0; }
    slice_diag_t sd = {0, 0, 0, 0.0};
    uint32_t sw = 1u;
    int tot = n_therm + n_meas * stride;
    double c_sum = 0.0;
    int mi = 0;
    for (int s = 0; s < tot; ++s) {
        for (int col = 0; col < 4; ++col) {
            for (int x = (col >> 1); x < L; x += 2) {
                for (int y = (col & 1); y < L; y += 2) {
                    int z0 = (x + y) & 1;
                    for (int z = z0; z < L; z += 2) {
                        int si = idx3(x, y, z, L, L);
                        double h[4] = {0.0, 0.0, 0.0, 0.0};
                        for (int d = 0; d < 6; ++d) {
                            int ip = idx3((x + FCC_DX[d] + L) % L, (y + FCC_DY[d] + L) % L, (z + FCC_DZ[d] + L) % L, L, L);
                            int im = idx3((x - FCC_DX[d] + L) % L, (y - FCC_DY[d] + L) % L, (z - FCC_DZ[d] + L) % L, L, L);
                            for (int c = 0; c < 4; ++c) h[c] += t_o4 * (q[4*ip + c] + q[4*im + c]);
                        }
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)col, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h, &q[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)col, k0, k1, &q[4*si], &sd);
                    }
                }
            }
        }
        for (int ro = 0; ro < n_or; ++ro) {
            for (int col = 0; col < 4; ++col) {
                for (int x = (col >> 1); x < L; x += 2) {
                    for (int y = (col & 1); y < L; y += 2) {
                        int z0 = (x + y) & 1;
                        for (int z = z0; z < L; z += 2) {
                            int si = idx3(x, y, z, L, L);
                            double h[4] = {0.0, 0.0, 0.0, 0.0};
                            for (int d = 0; d < 6; ++d) {
                                int ip = idx3((x + FCC_DX[d] + L) % L, (y + FCC_DY[d] + L) % L, (z + FCC_DZ[d] + L) % L, L, L);
                                int im = idx3((x - FCC_DX[d] + L) % L, (y - FCC_DY[d] + L) % L, (z - FCC_DZ[d] + L) % L, L, L);
                                for (int c = 0; c < 4; ++c) h[c] += q[4*ip + c] + q[4*im + c];
                            }
                            double nh = h[0]*h[0] + h[1]*h[1] + h[2]*h[2] + h[3]*h[3];
                            if (nh > 1e-24) {
                                double *qs = &q[4*si];
                                double sc = 2.0 * (qs[0]*h[0] + qs[1]*h[1] + qs[2]*h[2] + qs[3]*h[3]) / nh;
                                double qn = 0.0;
                                for (int c = 0; c < 4; ++c) { qs[c] = sc * h[c] - qs[c]; qn += qs[c]*qs[c]; }
                                double iv = 1.0 / sqrt(qn);
                                for (int c = 0; c < 4; ++c) qs[c] *= iv;
                            }
                        }
                    }
                }
            }
        }
        sw++;
        if (s >= n_therm && ((s - n_therm) % stride == 0) && mi < n_meas) {
            double ct = 0.0;
            double *dst = snaps_out_or_null ? &snaps_out_or_null[(size_t)mi * (size_t)(6 * N)] : NULL;
            if (dst) memset(dst, 0, sizeof(double) * (size_t)(6 * N));
            for (int x = 0; x < L; ++x) {
                for (int y = 0; y < L; ++y) {
                    for (int z = (x + y) & 1; z < L; z += 2) {
                        int i = idx3(x, y, z, L, L);
                        const double *qi = &q[4*i];
                        for (int d = 0; d < 6; ++d) {
                            int j = idx3((x + FCC_DX[d] + L) % L, (y + FCC_DY[d] + L) % L, (z + FCC_DZ[d] + L) % L, L, L);
                            const double *qj = &q[4*j];
                            double v = qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3];
                            if (dst) dst[d * N + i] = v;
                            ct += v;
                        }
                    }
                }
            }
            c_sum += ct / (double)M6_act;
            mi++;
        }
    }
    *c_mean_out = c_sum / (double)n_meas;
    sd_out[0] = (double)sd.n_calls;
    sd_out[1] = (double)sd.n_bad_bracket;
    sd_out[2] = (double)sd.n_iter_cap;
    sd_out[3] = sd.max_root_err;
    free(q);
}

void run_even_fcc_living_quad(
    int L, double beta_eq, double K_eq, double c_inf,
    const double *dbeta6_uniform, /* [6] uniform directional modulation delta_beta_d / beta_eq */
    int n_therm0, int n_epochs, int n_discard, int sweeps_per_ep, int n_or, double eta_dt,
    uint32_t k0, uint32_t k1,
    double *K6_dir_mean_out, /* [6] mean K_d over active even sites & production epochs */
    double *diag_out         /* [8]: minK, maxK, n_calls, bad, cap, max_err, h1_q, h2_q */
) {
    const int N = L * L * L;
    const int N_act = N / 2;
    const int M6 = 6 * N;
    double *q0 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *q1 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K6 = (double *)malloc(sizeof(double) * (size_t)M6);
    double *dE = (double *)malloc(sizeof(double) * (size_t)M6);
    double b6_dir[6];
    for (int d = 0; d < 6; ++d) b6_dir[d] = beta_eq * (1.0 + dbeta6_uniform[d]);
    for (int i = 0; i < N; ++i) { q0[4*i] = 1.0; q0[4*i+1] = 0.0; q0[4*i+2] = 0.0; q0[4*i+3] = 0.0; }
    for (int e = 0; e < M6; ++e) K6[e] = K_eq;

    slice_diag_t sd = {0, 0, 0, 0.0};
    uint32_t sw = 1u;
    double t0 = 2.0 * beta_eq * K_eq;
    for (int s = 0; s < n_therm0; ++s) {
        for (int col = 0; col < 4; ++col)
            for (int x = (col >> 1); x < L; x += 2)
                for (int y = (col & 1); y < L; y += 2)
                    for (int z = (x + y) & 1; z < L; z += 2) {
                        int si = idx3(x, y, z, L, L);
                        double h[4] = {0.0, 0.0, 0.0, 0.0};
                        for (int d = 0; d < 6; ++d) {
                            int ip = idx3((x + FCC_DX[d] + L) % L, (y + FCC_DY[d] + L) % L, (z + FCC_DZ[d] + L) % L, L, L);
                            int im = idx3((x - FCC_DX[d] + L) % L, (y - FCC_DY[d] + L) % L, (z - FCC_DZ[d] + L) % L, L, L);
                            for (int c = 0; c < 4; ++c) h[c] += t0 * (q0[4*ip + c] + q0[4*im + c]);
                        }
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)col, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h, &q0[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)col, k0, k1, &q0[4*si], &sd);
                    }
        sw++;
    }
    memcpy(q1, q0, sizeof(double) * 4 * (size_t)N);

    double inv_sw = 1.0 / (double)sweeps_per_ep;
    int n_prod = n_epochs - n_discard;
    int half_prod = n_prod / 2;
    double Kdir_acc[6] = {0, 0, 0, 0, 0, 0};
    double h1_sum = 0.0, h2_sum = 0.0;
    int h1_cnt = 0, h2_cnt = 0;
    double minK = K_eq, maxK = K_eq;

    for (int ep = 0; ep < n_epochs; ++ep) {
        memset(dE, 0, sizeof(double) * (size_t)M6);
        for (int ss = 0; ss < sweeps_per_ep; ++ss) {
            for (int col = 0; col < 4; ++col)
                for (int x = (col >> 1); x < L; x += 2)
                    for (int y = (col & 1); y < L; y += 2)
                        for (int z = (x + y) & 1; z < L; z += 2) {
                            int si = idx3(x, y, z, L, L);
                            double h0[4] = {0, 0, 0, 0}, h1[4] = {0, 0, 0, 0};
                            for (int d = 0; d < 6; ++d) {
                                int ip = idx3((x + FCC_DX[d] + L) % L, (y + FCC_DY[d] + L) % L, (z + FCC_DZ[d] + L) % L, L, L);
                                int im = idx3((x - FCC_DX[d] + L) % L, (y - FCC_DY[d] + L) % L, (z - FCC_DZ[d] + L) % L, L, L);
                                double kp = 2.0 * b6_dir[d] * K6[d * N + si];
                                double km = 2.0 * b6_dir[d] * K6[d * N + im];
                                for (int c = 0; c < 4; ++c) {
                                    h0[c] += t0 * (q0[4*ip + c] + q0[4*im + c]);
                                    h1[c] += kp * q1[4*ip + c] + km * q1[4*im + c];
                                }
                            }
                            double uy, uw, g4[4];
                            draw_smooth_rng((uint32_t)si, sw, (uint32_t)col, k0, k1, &uy, &uw, g4);
                            su2_slice_smooth_exact(h0, &q0[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)col, k0, k1, &q0[4*si], &sd);
                            su2_slice_smooth_exact(h1, &q1[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)col, k0, k1, &q1[4*si], &sd);
                        }
            for (int ro = 0; ro < n_or; ++ro)
                for (int col = 0; col < 4; ++col)
                    for (int x = (col >> 1); x < L; x += 2)
                        for (int y = (col & 1); y < L; y += 2)
                            for (int z = (x + y) & 1; z < L; z += 2) {
                                int si = idx3(x, y, z, L, L);
                                double h0[4] = {0, 0, 0, 0}, h1[4] = {0, 0, 0, 0};
                                for (int d = 0; d < 6; ++d) {
                                    int ip = idx3((x + FCC_DX[d] + L) % L, (y + FCC_DY[d] + L) % L, (z + FCC_DZ[d] + L) % L, L, L);
                                    int im = idx3((x - FCC_DX[d] + L) % L, (y - FCC_DY[d] + L) % L, (z - FCC_DZ[d] + L) % L, L, L);
                                    double kp = b6_dir[d] * K6[d * N + si];
                                    double km = b6_dir[d] * K6[d * N + im];
                                    for (int c = 0; c < 4; ++c) {
                                        h0[c] += q0[4*ip + c] + q0[4*im + c];
                                        h1[c] += kp * q1[4*ip + c] + km * q1[4*im + c];
                                    }
                                }
                                double n0 = h0[0]*h0[0]+h0[1]*h0[1]+h0[2]*h0[2]+h0[3]*h0[3];
                                if (n0 > 1e-24) {
                                    double *qs = &q0[4*si];
                                    double sc = 2.0 * (qs[0]*h0[0]+qs[1]*h0[1]+qs[2]*h0[2]+qs[3]*h0[3]) / n0;
                                    double qn = 0.0;
                                    for (int c = 0; c < 4; ++c) { qs[c] = sc*h0[c] - qs[c]; qn += qs[c]*qs[c]; }
                                    double iv = 1.0 / sqrt(qn);
                                    for (int c = 0; c < 4; ++c) qs[c] *= iv;
                                }
                                double n1 = h1[0]*h1[0]+h1[1]*h1[1]+h1[2]*h1[2]+h1[3]*h1[3];
                                if (n1 > 1e-24) {
                                    double *qs = &q1[4*si];
                                    double sc = 2.0 * (qs[0]*h1[0]+qs[1]*h1[1]+qs[2]*h1[2]+qs[3]*h1[3]) / n1;
                                    double qn = 0.0;
                                    for (int c = 0; c < 4; ++c) { qs[c] = sc*h1[c] - qs[c]; qn += qs[c]*qs[c]; }
                                    double iv = 1.0 / sqrt(qn);
                                    for (int c = 0; c < 4; ++c) qs[c] *= iv;
                                }
                            }
            sw++;
            for (int x = 0; x < L; ++x)
                for (int y = 0; y < L; ++y)
                    for (int z = (x + y) & 1; z < L; z += 2) {
                        int i = idx3(x, y, z, L, L);
                        const double *a0 = &q0[4*i], *a1 = &q1[4*i];
                        for (int d = 0; d < 6; ++d) {
                            int j = idx3((x + FCC_DX[d] + L) % L, (y + FCC_DY[d] + L) % L, (z + FCC_DZ[d] + L) % L, L, L);
                            const double *b0 = &q0[4*j], *b1 = &q1[4*j];
                            dE[d * N + i] += (a1[0]*b1[0] + a1[1]*b1[1] + a1[2]*b1[2] + a1[3]*b1[3])
                                           - (a0[0]*b0[0] + a0[1]*b0[1] + a0[2]*b0[2] + a0[3]*b0[3]);
                        }
                    }
        }
        double ep_dir[6] = {0, 0, 0, 0, 0, 0};
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = (x + y) & 1; z < L; z += 2) {
                    int i = idx3(x, y, z, L, L);
                    for (int d = 0; d < 6; ++d) {
                        int e = d * N + i;
                        double ke = K6[e];
                        double kn = ke + eta_dt * ((c_inf + dE[e] * inv_sw) * bessel_R_su2(ke) - ke / 6.0);
                        if (kn < 0.05) kn = 0.05;
                        K6[e] = kn;
                        if (kn < minK) minK = kn;
                        if (kn > maxK) maxK = kn;
                        ep_dir[d] += kn;
                    }
                }
        if (ep >= n_discard) {
            double mean_ep[6];
            for (int d = 0; d < 6; ++d) {
                mean_ep[d] = ep_dir[d] / (double)N_act;
                Kdir_acc[d] += mean_ep[d];
            }
            /* Track half-window stationarity along whichever mode is driven */
            double metric_proj = ((mean_ep[2] + mean_ep[3] - mean_ep[4] - mean_ep[5]) / 8.0
                                + (mean_ep[0] - mean_ep[1]) / 4.0) / K_eq;
            if ((ep - n_discard) < half_prod) { h1_sum += metric_proj; h1_cnt++; }
            else { h2_sum += metric_proj; h2_cnt++; }
        }
    }
    for (int d = 0; d < 6; ++d) K6_dir_mean_out[d] = Kdir_acc[d] / (double)n_prod;
    diag_out[0] = minK;
    diag_out[1] = maxK;
    diag_out[2] = (double)sd.n_calls;
    diag_out[3] = (double)sd.n_bad_bracket;
    diag_out[4] = (double)sd.n_iter_cap;
    diag_out[5] = sd.max_root_err;
    diag_out[6] = h1_cnt > 0 ? h1_sum / (double)h1_cnt : 0.0;
    diag_out[7] = h2_cnt > 0 ? h2_sum / (double)h2_cnt : 0.0;
    free(q0); free(q1); free(K6); free(dE);
}

/* Live 3D FCC 4-Arm Poynting-Flux Wave Speed + Rest Clock (strictly on active even sites!) */
void fcc_ligo_exact_arms(
    int L, double m0_sq, const double *s6 /* [6] */,
    int arm_id /* 0:x, 1:y, 2:z, 3:+45(xy), 4:-45(xy) */,
    double dt, int n_steps, double *out5 /* [vg_live, vg_exact, clk_om, dH_rel, om] */
) {
    const int N = L * L * L;
    double s_site = (s6[0] + s6[1] + s6[2] + s6[3] + s6[4] + s6[5]) / 6.0;
    double M_site = 1.0 / s_site;
    double s2 = s_site * s_site;
    double clk_om = sqrt(s2 * m0_sq / M_site);

    double dir[3] = {0.0, 0.0, 0.0}, kv[3] = {0.0, 0.0, 0.0};
    double k_ax = 2.0 * M_PI * 2.0 / (double)L;
    double k_dg = 2.0 * M_PI * 1.0 / (double)L;
    if (arm_id == 0) { dir[0] = 1.0; kv[0] = k_ax; }
    else if (arm_id == 1) { dir[1] = 1.0; kv[1] = k_ax; }
    else if (arm_id == 2) { dir[2] = 1.0; kv[2] = k_ax; }
    else if (arm_id == 3) { dir[0] = 1.0 / sqrt(2.0); dir[1] = 1.0 / sqrt(2.0); kv[0] = k_dg; kv[1] = k_dg; }
    else { dir[0] = 1.0 / sqrt(2.0); dir[1] = -1.0 / sqrt(2.0); kv[0] = k_dg; kv[1] = -k_dg; }

    double om2 = s2 * m0_sq;
    double dom2_dk[3] = {0.0, 0.0, 0.0};
    for (int d = 0; d < 6; ++d) {
        double kd = kv[0]*FCC_DX[d] + kv[1]*FCC_DY[d] + kv[2]*FCC_DZ[d];
        om2 += 0.25 * s6[d] * 2.0 * (1.0 - cos(kd));
        double sn = 0.5 * s6[d] * sin(kd);
        dom2_dk[0] += sn * FCC_DX[d];
        dom2_dk[1] += sn * FCC_DY[d];
        dom2_dk[2] += sn * FCC_DZ[d];
    }
    double om = sqrt(om2 / M_site);
    double vg_exact = (dom2_dk[0]*dir[0] + dom2_dk[1]*dir[1] + dom2_dk[2]*dir[2]) / (2.0 * M_site * om);

    double *u = (double *)calloc((size_t)N, sizeof(double));
    double *v = (double *)calloc((size_t)N, sizeof(double));
    double *f = (double *)calloc((size_t)N, sizeof(double));
    for (int x = 0; x < L; ++x)
        for (int y = 0; y < L; ++y)
            for (int z = (x + y) & 1; z < L; z += 2) {
                double ph = kv[0]*x + kv[1]*y + kv[2]*z;
                int i = idx3(x, y, z, L, L);
                u[i] = cos(ph);
                v[i] = om * sin(ph);
            }

    double H0 = 0.0, He = 0.0, vg_live = 0.0;
    for (int pass = 0; pass < 2; ++pass) {
        double H = 0.0, J_dir = 0.0;
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = (x + y) & 1; z < L; z += 2) {
                    int i = idx3(x, y, z, L, L);
                    double ui = u[i], vi = v[i], lap = 0.0;
                    for (int d = 0; d < 6; ++d) {
                        int ip = idx3((x + FCC_DX[d] + L) % L, (y + FCC_DY[d] + L) % L, (z + FCC_DZ[d] + L) % L, L, L);
                        int im = idx3((x - FCC_DX[d] + L) % L, (y - FCC_DY[d] + L) % L, (z - FCC_DZ[d] + L) % L, L, L);
                        lap += 0.25 * s6[d] * (2.0 * ui - u[ip] - u[im]);
                        H += 0.125 * s6[d] * (ui - u[ip]) * (ui - u[ip]);
                        double flux_d = -0.125 * s6[d] * (vi + v[ip]) * (u[ip] - ui);
                        double proj = FCC_DX[d]*dir[0] + FCC_DY[d]*dir[1] + FCC_DZ[d]*dir[2];
                        J_dir += flux_d * proj;
                    }
                    f[i] = -(lap + s2 * m0_sq * ui);
                    H += 0.5 * M_site * vi * vi + 0.5 * s2 * m0_sq * ui * ui;
                }
        if (pass == 0) {
            H0 = H;
            for (int st = 0; st < n_steps; ++st) {
                for (int x = 0; x < L; ++x)
                    for (int y = 0; y < L; ++y)
                        for (int z = (x + y) & 1; z < L; z += 2) {
                            int i = idx3(x, y, z, L, L);
                            v[i] += 0.5 * dt * (f[i] / M_site);
                            u[i] += dt * v[i];
                        }
                for (int x = 0; x < L; ++x)
                    for (int y = 0; y < L; ++y)
                        for (int z = (x + y) & 1; z < L; z += 2) {
                            int i = idx3(x, y, z, L, L);
                            double ui = u[i], lap = 0.0;
                            for (int d = 0; d < 6; ++d) {
                                int ip = idx3((x + FCC_DX[d] + L) % L, (y + FCC_DY[d] + L) % L, (z + FCC_DZ[d] + L) % L, L, L);
                                int im = idx3((x - FCC_DX[d] + L) % L, (y - FCC_DY[d] + L) % L, (z - FCC_DZ[d] + L) % L, L, L);
                                lap += 0.25 * s6[d] * (2.0 * ui - u[ip] - u[im]);
                            }
                            f[i] = -(lap + s2 * m0_sq * ui);
                        }
                for (int x = 0; x < L; ++x)
                    for (int y = 0; y < L; ++y)
                        for (int z = (x + y) & 1; z < L; z += 2) {
                            int i = idx3(x, y, z, L, L);
                            v[i] += 0.5 * dt * (f[i] / M_site);
                        }
            }
        } else {
            He = H;
            vg_live = J_dir / fmax(H, 1e-30);
        }
    }
    out5[0] = vg_live;
    out5[1] = vg_exact;
    out5[2] = clk_om;
    out5[3] = fabs(He - H0) / fmax(fabs(H0), 1e-30);
    out5[4] = om;
    free(u); free(v); free(f);
}

/* -------------------------------------------------------------------------
 * Pillar 2: Lz=144 First-Passage Dynamical Bond-Wave + Live 4-Arm LIGO
 * ------------------------------------------------------------------------- */

static double eval_gw_chain_H(
    int Lz, double K_eq, double c_inf, double Fp12, double mu_K, double kappa_R,
    int linearized, const double *K, const double *P
) {
    static const double gx[4] = {-0.8611363115940526, -0.3399810435848563, 0.3399810435848563, 0.8611363115940526};
    static const double gw[4] = { 0.3478548451374538,  0.6521451548625461, 0.6521451548625461, 0.3478548451374538};
    double H = 0.0;
    for (int d = 0; d < 6; ++d) {
        for (int z = 0; z < Lz; ++z) {
            int zp = (z + 1 == Lz) ? 0 : z + 1;
            double ke = K[d * Lz + z];
            double dk = ke - K_eq;
            double p = P[d * Lz + z];
            double dg = K[d * Lz + zp] - ke;
            double v_clr = 0.0;
            if (linearized) {
                v_clr = 0.5 * Fp12 * dk * dk;
            } else {
                double mid = 0.5 * (K_eq + ke), half = 0.5 * dk, iv = 0.0;
                for (int q4 = 0; q4 < 4; ++q4) {
                    double kv = mid + half * gx[q4];
                    iv += gw[q4] * (kv / (6.0 * bessel_R_su2(kv)) - c_inf);
                }
                v_clr = half * iv;
            }
            H += 0.5 * p * p / mu_K + v_clr + 0.5 * kappa_R * dg * dg;
        }
    }
    return H;
}

void run_fcc_gw_first_passage(
    int Lz, int z1, int z2, double K_eq, double c_inf, double Fp12,
    double mu_K, double kappa_R, int pol_mode /* 0:+, 1:x */, int linearized,
    double amp_src, double om_src, double T_burst,
    double dt, int n_steps,
    double *out20,           /* summary metrics (including peak arrival times & v_peak) */
    double *series_z2_or_null /* optional [n_steps * 4]: t, h_plus, h_cross, tr_z2 */
) {
    double *K = (double *)malloc(sizeof(double) * 6 * (size_t)Lz);
    double *P = (double *)calloc(6 * (size_t)Lz, sizeof(double));
    double *F = (double *)malloc(sizeof(double) * 6 * (size_t)Lz);
    for (int i = 0; i < 6 * Lz; ++i) K[i] = K_eq;

    double w[6] = {0, 0, 0, 0, 0, 0};
    if (pol_mode == 0) { w[2] = 1.0; w[3] = 1.0; w[4] = -1.0; w[5] = -1.0; } /* + (Eg) */
    else               { w[0] = 1.0; w[1] = -1.0; }                          /* x (T2g) */

    double h_src_max = 0.0, h_z1_max = 0.0, h_z2_max = 0.0;
    double t_peak_z1 = 0.0, t_peak_z2 = 0.0;
    double h2_z1_sum = 0.0, t_h2_z1 = 0.0;
    double h2_z2_sum = 0.0, t_h2_z2 = 0.0;
    double tr_z2_sum = 0.0, tr_z2_abs_max = 0.0;
    double tr_glob_free_sum = 0.0, h2_glob_free_sum = 0.0;
    int free_cnt = 0;
    double H_free0 = 0.0, max_dH_free_rel = 0.0;
    int free_started = 0;
    double K_min_all = K_eq, K_max_all = K_eq;
    double max_dtau_plus = 0.0, max_dtau_cross = 0.0, max_dclk = 0.0;

    for (int st = 0; st < n_steps; ++st) {
        double t = st * dt;
        double env = 0.0;
        if (t < T_burst) {
            double s_win = sin(M_PI * t / T_burst);
            env = sin(om_src * t) * s_win * s_win;
        }
        for (int z = 0; z < Lz; ++z) {
            int zp = (z + 1 == Lz) ? 0 : z + 1;
            int zm = (z == 0) ? Lz - 1 : z - 1;
            double src = (z == 0) ? (amp_src * env) : 0.0;
            for (int d = 0; d < 6; ++d) {
                double ke = K[d * Lz + z];
                double f_clr = linearized ? (-Fp12 * (ke - K_eq)) : (c_inf - ke / (6.0 * bessel_R_su2(ke)));
                double f_reg = kappa_R * (K[d * Lz + zp] + K[d * Lz + zm] - 2.0 * ke);
                F[d * Lz + z] = f_clr + f_reg + src * w[d];
            }
        }
        for (int i = 0; i < 6 * Lz; ++i) {
            P[i] += 0.5 * dt * F[i];
            K[i] += dt * (P[i] / mu_K);
            if (K[i] < K_min_all) K_min_all = K[i];
            if (K[i] > K_max_all) K_max_all = K[i];
        }
        double tn = (st + 1) * dt;
        double env_n = 0.0;
        if (tn < T_burst) {
            double s_win = sin(M_PI * tn / T_burst);
            env_n = sin(om_src * tn) * s_win * s_win;
        }
        for (int z = 0; z < Lz; ++z) {
            int zp = (z + 1 == Lz) ? 0 : z + 1;
            int zm = (z == 0) ? Lz - 1 : z - 1;
            double src = (z == 0) ? (amp_src * env_n) : 0.0;
            for (int d = 0; d < 6; ++d) {
                double ke = K[d * Lz + z];
                double f_clr = linearized ? (-Fp12 * (ke - K_eq)) : (c_inf - ke / (6.0 * bessel_R_su2(ke)));
                double f_reg = kappa_R * (K[d * Lz + zp] + K[d * Lz + zm] - 2.0 * ke);
                F[d * Lz + z] = f_clr + f_reg + src * w[d];
            }
        }
        for (int i = 0; i < 6 * Lz; ++i) P[i] += 0.5 * dt * F[i];

        /* Canonical metric strain projections (exact match to Lean fccMetric!):
         *   h_+ = (g_xx - g_yy) / 2 = ((s2 + s3) - (s4 + s5)) / 8
         *   h_x = g_xy              = (s0 - s1) / 4
         *   tr  = mean(s_d - 1)     = (1/6) sum_d (K_d - K_eq) / K_eq */
        double s_src[6], s_z1[6], s_z2[6];
        for (int d = 0; d < 6; ++d) {
            s_src[d] = K[d * Lz + 0] / K_eq;
            s_z1[d]  = K[d * Lz + z1] / K_eq;
            s_z2[d]  = K[d * Lz + z2] / K_eq;
        }
        double hp_src = ((s_src[2] + s_src[3]) - (s_src[4] + s_src[5])) / 8.0;
        double hx_src = (s_src[0] - s_src[1]) / 4.0;
        double h_src  = (pol_mode == 0) ? hp_src : hx_src;

        double hp_z1 = ((s_z1[2] + s_z1[3]) - (s_z1[4] + s_z1[5])) / 8.0;
        double hx_z1 = (s_z1[0] - s_z1[1]) / 4.0;
        double h_z1  = (pol_mode == 0) ? hp_z1 : hx_z1;

        double hp_z2 = ((s_z2[2] + s_z2[3]) - (s_z2[4] + s_z2[5])) / 8.0;
        double hx_z2 = (s_z2[0] - s_z2[1]) / 4.0;
        double h_z2  = (pol_mode == 0) ? hp_z2 : hx_z2;
        double tr_z2 = (s_z2[0] + s_z2[1] + s_z2[2] + s_z2[3] + s_z2[4] + s_z2[5]) / 6.0 - 1.0;

        if (fabs(h_src) > h_src_max) h_src_max = fabs(h_src);
        if (fabs(h_z1) > h_z1_max) { h_z1_max = fabs(h_z1); t_peak_z1 = tn; }
        if (fabs(h_z2) > h_z2_max) { h_z2_max = fabs(h_z2); t_peak_z2 = tn; }
        h2_z1_sum += h_z1 * h_z1; t_h2_z1 += tn * h_z1 * h_z1;
        h2_z2_sum += h_z2 * h_z2; t_h2_z2 += tn * h_z2 * h_z2;
        tr_z2_sum += tr_z2;
        if (fabs(tr_z2) > tr_z2_abs_max) tr_z2_abs_max = fabs(tr_z2);

        /* Live time-varying 4-arm differential travel-time interferometer on s_z2(t) */
        double s_site = (s_z2[0] + s_z2[1] + s_z2[2] + s_z2[3] + s_z2[4] + s_z2[5]) / 6.0;
        double M_s = 1.0 / s_site;
        double gxx = (s_z2[0] + s_z2[1] + s_z2[2] + s_z2[3]) / 4.0;
        double gyy = (s_z2[0] + s_z2[1] + s_z2[4] + s_z2[5]) / 4.0;
        double gxy = (s_z2[0] - s_z2[1]) / 4.0;
        double cx = sqrt(fmax(gxx / M_s, 1e-30));
        double cy = sqrt(fmax(gyy / M_s, 1e-30));
        double cp45 = sqrt(fmax((gxx + gyy + 2.0 * gxy) / (2.0 * M_s), 1e-30));
        double cm45 = sqrt(fmax((gxx + gyy - 2.0 * gxy) / (2.0 * M_s), 1e-30));
        double dtau_p = fabs(1.0 / cy - 1.0 / cx);
        double dtau_x = fabs(1.0 / cm45 - 1.0 / cp45);
        double dclk = fabs(s_site * sqrt(s_site) * 0.5 - 0.5);
        if (dtau_p > max_dtau_plus) max_dtau_plus = dtau_p;
        if (dtau_x > max_dtau_cross) max_dtau_cross = dtau_x;
        if (dclk > max_dclk) max_dclk = dclk;

        if (series_z2_or_null) {
            series_z2_or_null[4*st + 0] = tn;
            series_z2_or_null[4*st + 1] = hp_z2;
            series_z2_or_null[4*st + 2] = hx_z2;
            series_z2_or_null[4*st + 3] = tr_z2;
        }

        /* Post-burst free-flight window (t >= T_burst + 1.0): zero external source! */
        if (tn >= T_burst + 1.0) {
            double Ht = eval_gw_chain_H(Lz, K_eq, c_inf, Fp12, mu_K, kappa_R, linearized, K, P);
            if (!free_started) {
                H_free0 = Ht;
                free_started = 1;
            } else {
                double dh = fabs(Ht - H_free0) / fmax(fabs(H_free0), 1e-30);
                if (dh > max_dH_free_rel) max_dH_free_rel = dh;
            }
            /* Spatially summed global trace (exact zero spatial-flux boundary term!) */
            double tr_g = 0.0, h2_g = 0.0;
            for (int z = 0; z < Lz; ++z) {
                double sz[6];
                for (int d = 0; d < 6; ++d) {
                    sz[d] = K[d * Lz + z] / K_eq;
                    tr_g += (sz[d] - 1.0);
                }
                double hloc = (pol_mode == 0)
                    ? (((sz[2] + sz[3]) - (sz[4] + sz[5])) / 8.0)
                    : ((sz[0] - sz[1]) / 4.0);
                h2_g += hloc * hloc;
            }
            tr_glob_free_sum += tr_g / (6.0 * (double)Lz);
            h2_glob_free_sum += h2_g / (double)Lz;
            free_cnt++;
        }
    }

    double t_cm_z1 = (h2_z1_sum > 1e-30) ? (t_h2_z1 / h2_z1_sum) : 0.0;
    double t_cm_z2 = (h2_z2_sum > 1e-30) ? (t_h2_z2 / h2_z2_sum) : 0.0;
    double v_gw = (t_cm_z2 > t_cm_z1 + 1e-9) ? ((double)(z2 - z1) / (t_cm_z2 - t_cm_z1)) : 0.0;
    double v_peak = (t_peak_z2 > t_peak_z1 + 1e-9) ? ((double)(z2 - z1) / (t_peak_z2 - t_peak_z1)) : 0.0;
    double tr_z2_mean = tr_z2_sum / (double)n_steps;
    double h2_z2_mean = h2_z2_sum / (double)n_steps;
    double tr_glob_mean = (free_cnt > 0) ? (tr_glob_free_sum / (double)free_cnt) : 0.0;
    double h2_glob_mean = (free_cnt > 0) ? (h2_glob_free_sum / (double)free_cnt) : 0.0;

    out20[0]  = h_src_max;
    out20[1]  = h_z1_max;
    out20[2]  = h_z2_max;
    out20[3]  = t_cm_z1;
    out20[4]  = t_cm_z2;
    out20[5]  = v_gw;
    out20[6]  = tr_z2_mean;
    out20[7]  = h2_z2_mean;
    out20[8]  = tr_z2_abs_max;
    out20[9]  = tr_glob_mean;
    out20[10] = h2_glob_mean;
    out20[11] = max_dH_free_rel;
    out20[12] = H_free0;
    out20[13] = K_min_all;
    out20[14] = K_max_all;
    out20[15] = max_dtau_plus;
    out20[16] = max_dtau_cross;
    out20[17] = max_dclk;
    out20[18] = t_peak_z2 - t_peak_z1;
    out20[19] = v_peak;
    free(K); free(P); free(F);
}

/* -------------------------------------------------------------------------
 * Pillar 3: True Single-Field SU(2) ≅ S^3 Unification (Arms 3A, 3B, 3C)
 * ------------------------------------------------------------------------- */

static void eval_single_field_grad_E(
    int L, double e4, double m2,
    const double *s3_dm, const double *s_site, const double *q,
    double *grad_out, double *E2_out, double *E4_out, double *E0_out
) {
    const int N = L * L * L;
    memset(grad_out, 0, sizeof(double) * 4 * (size_t)N);
    double E2 = 0.0, E4 = 0.0, E0 = 0.0;
    static const int pmu[3] = {0, 0, 1}, pnu[3] = {1, 2, 2};
    const double wp = 0.25 * e4;
    for (int x = 0; x < L; ++x) {
        int xm = (x == 0) ? L - 1 : x - 1, xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int ym = (y == 0) ? L - 1 : y - 1, yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zm = (z == 0) ? L - 1 : z - 1, zp = (z + 1 == L) ? 0 : z + 1;
                int i = idx3(x, y, z, L, L);
                int n3[3] = {idx3(xp, y, z, L, L), idx3(x, yp, z, L, L), idx3(x, y, zp, L, L)};
                int n6[6] = {idx3(xm, y, z, L, L), idx3(xp, y, z, L, L), idx3(x, ym, z, L, L),
                             idx3(x, yp, z, L, L), idx3(x, y, zm, L, L), idx3(x, y, zp, L, L)};
                const double *qi = &q[4*i];
                double *gi = &grad_out[4*i];
                double s2 = s_site[i] * s_site[i];
                E0 += s2 * m2 * (1.0 - qi[0]);
                gi[0] -= s2 * m2;
                for (int d = 0; d < 3; ++d) {
                    int j = n3[d];
                    const double *qj = &q[4*j];
                    double *gj = &grad_out[4*j];
                    double se = s3_dm ? s3_dm[d * N + i] : 1.0;
                    E2 += se * qdist2_half(qi, qj);
                    for (int c = 0; c < 4; ++c) {
                        double df = se * (qi[c] - qj[c]);
                        gi[c] += df;
                        gj[c] -= df;
                    }
                }
                if (e4 > 0.0) {
                    for (int pl = 0; pl < 3; ++pl)
                        for (int sm = 0; sm < 2; ++sm)
                            for (int sn = 0; sn < 2; ++sn)
                                qcross4(qi, &q[4*n6[2*pmu[pl]+sm]], &q[4*n6[2*pnu[pl]+sn]], wp,
                                        &E4, gi, &grad_out[4*n6[2*pmu[pl]+sm]], &grad_out[4*n6[2*pnu[pl]+sn]]);
                }
            }
        }
    }
    for (int i = 0; i < N; ++i) {
        const double *qi = &q[4*i];
        double *gi = &grad_out[4*i];
        double d = qi[0]*gi[0] + qi[1]*gi[1] + qi[2]*gi[2] + qi[3]*gi[3];
        for (int c = 0; c < 4; ++c) gi[c] -= d * qi[c];
    }
    *E2_out = E2; *E4_out = E4; *E0_out = E0;
}

static inline void s3_geodesic_canonical(double *q, double *p, double s_site_i, double dt) {
    double p2 = p[0]*p[0] + p[1]*p[1] + p[2]*p[2] + p[3]*p[3];
    double pn = sqrt(p2);
    double th = s_site_i * pn * dt;
    if (th < 1e-12) {
        double qn = 0.0;
        for (int c = 0; c < 4; ++c) { q[c] += (s_site_i * dt) * p[c]; qn += q[c]*q[c]; }
        double inv = 1.0 / sqrt(qn);
        for (int c = 0; c < 4; ++c) q[c] *= inv;
        double d = q[0]*p[0] + q[1]*p[1] + q[2]*p[2] + q[3]*p[3];
        for (int c = 0; c < 4; ++c) p[c] -= d * q[c];
        return;
    }
    double cs = cos(th), sn = sin(th), inv_p = 1.0 / pn;
    double qn_v[4], pn_v[4];
    for (int c = 0; c < 4; ++c) {
        double ph = p[c] * inv_p;
        qn_v[c] = cs * q[c] + sn * ph;
        pn_v[c] = (-sn * q[c] + cs * ph) * pn;
    }
    double qnorm = sqrt(qn_v[0]*qn_v[0]+qn_v[1]*qn_v[1]+qn_v[2]*qn_v[2]+qn_v[3]*qn_v[3]);
    for (int c = 0; c < 4; ++c) q[c] = qn_v[c] / qnorm;
    double d = q[0]*pn_v[0] + q[1]*pn_v[1] + q[2]*pn_v[2] + q[3]*pn_v[3];
    for (int c = 0; c < 4; ++c) p[c] = pn_v[c] - d * q[c];
}

static int compute_skyrmion_baryon_cb10(int L, const double *q) {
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
                    int i0 = idx3(vtx[0][0], vtx[0][1], vtx[0][2], L, L);
                    int i1 = idx3(vtx[1][0], vtx[1][1], vtx[1][2], L, L);
                    int i2 = idx3(vtx[2][0], vtx[2][1], vtx[2][2], L, L);
                    int i3 = idx3(vtx[3][0], vtx[3][1], vtx[3][2], L, L);
                    B += sgn * tet_covers_target(&q[4*i0], &q[4*i1], &q[4*i2], &q[4*i3], tgt);
                }
            }
        }
    }
    return B;
}

static void compute_sf_mom_and_centroid(
    int L, const double *M_site, const double *q, const double *v, const double *q_ref,
    double *Px_out, double *Py_out, double *Tk_out, double *y_circ_out
) {
    double Px = 0.0, Py = 0.0, Tk = 0.0, sy = 0.0, cy = 0.0;
    const double two_pi_over_L = 2.0 * M_PI / (double)L;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            double ang = two_pi_over_L * (double)y;
            double sa = sin(ang), ca = cos(ang);
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L, L);
                double mi = M_site[i];
                const double *vi = &v[4*i];
                double ek = 0.5 * mi * (vi[0]*vi[0] + vi[1]*vi[1] + vi[2]*vi[2] + vi[3]*vi[3]);
                Tk += ek;
                sy += ek * sa;
                cy += ek * ca;
                int ixp = idx3(xp, y, z, L, L), ixm = idx3(xm, y, z, L, L);
                int iyp = idx3(x, yp, z, L, L), iym = idx3(x, ym, z, L, L);
                for (int c = 0; c < 4; ++c) {
                    double dqx = 0.5 * ((q[4*ixp+c] - (q_ref ? q_ref[4*ixp+c] : 0.0))
                                      - (q[4*ixm+c] - (q_ref ? q_ref[4*ixm+c] : 0.0)));
                    double dqy = 0.5 * ((q[4*iyp+c] - (q_ref ? q_ref[4*iyp+c] : 0.0))
                                      - (q[4*iym+c] - (q_ref ? q_ref[4*iym+c] : 0.0)));
                    Px -= mi * vi[c] * dqx;
                    Py -= mi * vi[c] * dqy;
                }
            }
        }
    }
    *Px_out = Px; *Py_out = Py; *Tk_out = Tk;
    *y_circ_out = (Tk > 1e-30) ? (atan2(sy, cy) / two_pi_over_L) : 0.0;
}

/* Single-field S^3 relativistic flyby (Arms 3A & 3B): returns final q, v optionally for
 * exact separately-evolved wave-free subtraction! */
void run_single_field_su2_fly_cb10(
    int L, double e4, double m2,
    const double *s3_dm, int living_inertia,
    const double *q_init, const double *v_init, const double *q_ref_init,
    double dt, int n_steps,
    double *q_end_out_or_null, double *v_end_out_or_null,
    double *diag12 /* [defl, Px0, Py0, Pxe, Pye, dH_rel, max_ne, B0, Be, y0, ye, H0] */
) {
    const int N = L * L * L;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *v = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *g = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *M = (double *)malloc(sizeof(double) * (size_t)N);
    double *s_site = (double *)malloc(sizeof(double) * (size_t)N);
    memcpy(q, q_init, sizeof(double) * 4 * (size_t)N);
    memcpy(v, v_init, sizeof(double) * 4 * (size_t)N);
    compute_s_site_dirmajor(L, 1.0, s3_dm, s_site);
    for (int i = 0; i < N; ++i) M[i] = living_inertia ? (1.0 / s_site[i]) : 1.0;

    int B0 = compute_skyrmion_baryon_cb10(L, q);
    double E2, E4, E0, Px0, Py0, Tk0, y0;
    eval_single_field_grad_E(L, e4, m2, s3_dm, s_site, q, g, &E2, &E4, &E0);
    compute_sf_mom_and_centroid(L, M, q, v, q_ref_init, &Px0, &Py0, &Tk0, &y0);
    double H0 = Tk0 + E2 + E4 + E0;

    for (int st = 0; st < n_steps; ++st) {
        for (int i = 0; i < N; ++i) {
            double invM = 1.0 / M[i];
            for (int c = 0; c < 4; ++c) v[4*i+c] -= 0.5 * dt * invM * g[4*i+c];
            double d = q[4*i]*v[4*i] + q[4*i+1]*v[4*i+1] + q[4*i+2]*v[4*i+2] + q[4*i+3]*v[4*i+3];
            for (int c = 0; c < 4; ++c) v[4*i+c] -= d * q[4*i+c];
            s3_geodesic_canonical(&q[4*i], &v[4*i], 1.0, dt);
        }
        eval_single_field_grad_E(L, e4, m2, s3_dm, s_site, q, g, &E2, &E4, &E0);
        for (int i = 0; i < N; ++i) {
            double invM = 1.0 / M[i];
            for (int c = 0; c < 4; ++c) v[4*i+c] -= 0.5 * dt * invM * g[4*i+c];
            double d = q[4*i]*v[4*i] + q[4*i+1]*v[4*i+1] + q[4*i+2]*v[4*i+2] + q[4*i+3]*v[4*i+3];
            for (int c = 0; c < 4; ++c) v[4*i+c] -= d * q[4*i+c];
        }
    }

    double Pxe, Pye, Tke, ye;
    compute_sf_mom_and_centroid(L, M, q, v, q_ref_init, &Pxe, &Pye, &Tke, &ye);
    double He = Tke + E2 + E4 + E0;
    int Be = compute_skyrmion_baryon_cb10(L, q);
    double max_ne = 0.0;
    for (int i = 0; i < N; ++i) {
        double n = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
        if (n > max_ne) max_ne = n;
    }
    if (q_end_out_or_null) memcpy(q_end_out_or_null, q, sizeof(double) * 4 * (size_t)N);
    if (v_end_out_or_null) memcpy(v_end_out_or_null, v, sizeof(double) * 4 * (size_t)N);

    diag12[0] = -(Pye - Py0) / fmax(fabs(Px0), 1e-30);
    diag12[1] = Px0; diag12[2] = Py0; diag12[3] = Pxe; diag12[4] = Pye;
    diag12[5] = fabs(He - H0) / fmax(fabs(H0), 1e-30);
    diag12[6] = max_ne; diag12[7] = (double)B0; diag12[8] = (double)Be;
    diag12[9] = y0; diag12[10] = ye; diag12[11] = H0;
    free(q); free(v); free(g); free(M); free(s_site);
}

/* Arm 3C: FULL Canonical Living-Inertia H(q, p, K, Pi) 5-Stage 3-Way Symplectic Strang Closure */
static double eval_full_canonical_H_cb10(
    int L, double e4, double m2, double K_eq, double c_inf, double mu_K,
    const double *q, const double *p, const double *K, const double *Pi,
    double *s3, double *s_site, double *g_out
) {
    const int N = L * L * L, M3 = 3 * N;
    for (int e = 0; e < M3; ++e) s3[e] = K[e] / K_eq;
    compute_s_site_dirmajor(L, 1.0, s3, s_site);
    double E2, E4, E0;
    eval_single_field_grad_E(L, e4, m2, s3, s_site, q, g_out, &E2, &E4, &E0);
    double Tq = 0.0, TK = 0.0, Vclr = 0.0;
    for (int i = 0; i < N; ++i)
        Tq += 0.5 * s_site[i] * (p[4*i]*p[4*i]+p[4*i+1]*p[4*i+1]+p[4*i+2]*p[4*i+2]+p[4*i+3]*p[4*i+3]);
    static const double gx[4] = {-0.8611363115940526, -0.3399810435848563, 0.3399810435848563, 0.8611363115940526};
    static const double gw[4] = { 0.3478548451374538,  0.6521451548625461, 0.6521451548625461, 0.3478548451374538};
    for (int e = 0; e < M3; ++e) {
        TK += 0.5 * Pi[e] * Pi[e] / mu_K;
        double mid = 0.5 * (K_eq + K[e]), half = 0.5 * (K[e] - K_eq), iv = 0.0;
        for (int q4 = 0; q4 < 4; ++q4) {
            double kv = mid + half * gx[q4];
            iv += gw[q4] * (kv / (3.0 * bessel_R_su2(kv)) - c_inf);
        }
        Vclr += half * iv;
    }
    return Tq + E2 + E4 + E0 + TK + Vclr;
}

void run_full_canonical_twoway_cb10(
    int L, double e4, double m2, double K_eq, double c_inf, double mu_K,
    const double *q_init, const double *v_init, double dt, int n_steps,
    double *out7 /* [max_dH_abs, H0, max_ne, B0, Be, max_dK_rel, mean_dK_rel] */
) {
    const int N = L * L * L, M3 = 3 * N;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *p = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *g = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K = (double *)malloc(sizeof(double) * (size_t)M3);
    double *Pi = (double *)calloc((size_t)M3, sizeof(double));
    double *s3 = (double *)malloc(sizeof(double) * (size_t)M3);
    double *s_site = (double *)malloc(sizeof(double) * (size_t)N);
    memcpy(q, q_init, sizeof(double) * 4 * (size_t)N);
    memcpy(p, v_init, sizeof(double) * 4 * (size_t)N);
    for (int e = 0; e < M3; ++e) K[e] = K_eq;

    int B0 = compute_skyrmion_baryon_cb10(L, q);
    double H0 = eval_full_canonical_H_cb10(L, e4, m2, K_eq, c_inf, mu_K, q, p, K, Pi, s3, s_site, g);
    double max_dH = 0.0, max_dK = 0.0;
    const double inv_Keq = 1.0 / K_eq;
    const double inv_6Keq = 1.0 / (6.0 * K_eq);

    for (int st = 0; st < n_steps; ++st) {
        /* 1. H1(dt/2): kick p and Pi from V(q, K) */
        for (int i = 0; i < N; ++i) {
            for (int c = 0; c < 4; ++c) p[4*i+c] -= 0.5 * dt * g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c = 0; c < 4; ++c) p[4*i+c] -= d * q[4*i+c];
        }
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = 0; z < L; ++z) {
                    int i = idx3(x, y, z, L, L);
                    int n3[3] = {idx3((x+1)%L, y, z, L, L), idx3(x, (y+1)%L, z, L, L), idx3(x, y, (z+1)%L, L, L)};
                    double mi_term = 2.0 * s_site[i] * m2 * (1.0 - q[4*i]);
                    for (int d = 0; d < 3; ++d) {
                        int j = n3[d], e = d * N + i;
                        double mj_term = 2.0 * s_site[j] * m2 * (1.0 - q[4*j]);
                        double fk = -qdist2_half(&q[4*i], &q[4*j]) * inv_Keq
                                    - (mi_term + mj_term) * inv_6Keq
                                    + (c_inf - K[e] / (3.0 * bessel_R_su2(K[e])));
                        Pi[e] += 0.5 * dt * fk;
                    }
                }
        /* 2. H3(dt/2): drift K */
        for (int e = 0; e < M3; ++e) { K[e] += 0.5 * dt * (Pi[e] / mu_K); s3[e] = K[e] * inv_Keq; }
        compute_s_site_dirmajor(L, 1.0, s3, s_site);

        /* 3. H2(dt): exact geodesic drift (q, p) + exact kinetic backreaction kick on Pi */
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = 0; z < L; ++z) {
                    int i = idx3(x, y, z, L, L);
                    int n3[3] = {idx3((x+1)%L, y, z, L, L), idx3(x, (y+1)%L, z, L, L), idx3(x, y, (z+1)%L, L, L)};
                    double p2i = p[4*i]*p[4*i]+p[4*i+1]*p[4*i+1]+p[4*i+2]*p[4*i+2]+p[4*i+3]*p[4*i+3];
                    for (int d = 0; d < 3; ++d) {
                        int j = n3[d], e = d * N + i;
                        double p2j = p[4*j]*p[4*j]+p[4*j+1]*p[4*j+1]+p[4*j+2]*p[4*j+2]+p[4*j+3]*p[4*j+3];
                        Pi[e] -= dt * 0.5 * (p2i + p2j) * inv_6Keq;
                    }
                }
        for (int i = 0; i < N; ++i) s3_geodesic_canonical(&q[4*i], &p[4*i], s_site[i], dt);

        /* 4. H3(dt/2): drift K */
        for (int e = 0; e < M3; ++e) {
            K[e] += 0.5 * dt * (Pi[e] / mu_K);
            s3[e] = K[e] * inv_Keq;
            double rd = fabs(K[e] - K_eq) * inv_Keq;
            if (rd > max_dK) max_dK = rd;
        }
        compute_s_site_dirmajor(L, 1.0, s3, s_site);

        /* 5. H1(dt/2): recompute grad V(q, K) and kick p and Pi */
        double E2, E4, E0;
        eval_single_field_grad_E(L, e4, m2, s3, s_site, q, g, &E2, &E4, &E0);
        for (int i = 0; i < N; ++i) {
            for (int c = 0; c < 4; ++c) p[4*i+c] -= 0.5 * dt * g[4*i+c];
            double d = q[4*i]*p[4*i]+q[4*i+1]*p[4*i+1]+q[4*i+2]*p[4*i+2]+q[4*i+3]*p[4*i+3];
            for (int c = 0; c < 4; ++c) p[4*i+c] -= d * q[4*i+c];
        }
        for (int x = 0; x < L; ++x)
            for (int y = 0; y < L; ++y)
                for (int z = 0; z < L; ++z) {
                    int i = idx3(x, y, z, L, L);
                    int n3[3] = {idx3((x+1)%L, y, z, L, L), idx3(x, (y+1)%L, z, L, L), idx3(x, y, (z+1)%L, L, L)};
                    double mi_term = 2.0 * s_site[i] * m2 * (1.0 - q[4*i]);
                    for (int d = 0; d < 3; ++d) {
                        int j = n3[d], e = d * N + i;
                        double mj_term = 2.0 * s_site[j] * m2 * (1.0 - q[4*j]);
                        double fk = -qdist2_half(&q[4*i], &q[4*j]) * inv_Keq
                                    - (mi_term + mj_term) * inv_6Keq
                                    + (c_inf - K[e] / (3.0 * bessel_R_su2(K[e])));
                        Pi[e] += 0.5 * dt * fk;
                    }
                }
        if ((st + 1) % 10 == 0 || st == n_steps - 1) {
            double Ht = eval_full_canonical_H_cb10(L, e4, m2, K_eq, c_inf, mu_K, q, p, K, Pi, s3, s_site, g);
            double dh = fabs(Ht - H0);
            if (dh > max_dH) max_dH = dh;
        }
    }
    int Be = compute_skyrmion_baryon_cb10(L, q);
    double max_ne = 0.0, Km = 0.0;
    for (int i = 0; i < N; ++i) {
        double n = fabs(sqrt(q[4*i]*q[4*i]+q[4*i+1]*q[4*i+1]+q[4*i+2]*q[4*i+2]+q[4*i+3]*q[4*i+3]) - 1.0);
        if (n > max_ne) max_ne = n;
    }
    for (int e = 0; e < M3; ++e) Km += K[e];
    out7[0] = max_dH; out7[1] = H0; out7[2] = max_ne;
    out7[3] = (double)B0; out7[4] = (double)Be;
    out7[5] = max_dK; out7[6] = (Km / (double)M3 - K_eq) / K_eq;
    free(q); free(p); free(g); free(K); free(Pi); free(s3); free(s_site);
}
"""


def compile_spin2_engine(build_dir: str | Path) -> ctypes.CDLL:
    """Compile the unified CB-010 C99 shared library with `-Wall -Wextra -Werror`."""
    bdir = Path(build_dir)
    bdir.mkdir(parents=True, exist_ok=True)
    src = bdir / "cb010_engine.c"
    so = bdir / "cb010_engine.so"
    src.write_text(C99_SRC + "\n" + CTRL_EXTRA_C99 + "\n" + C99_CB10_SRC, encoding="utf-8")
    subprocess.run(
        ["cc", "-O3", "-std=c99", "-Wall", "-Wextra", "-Werror", "-shared", "-fPIC", str(src), "-o", str(so), "-lm"],
        check=True,
    )
    lib = ctypes.CDLL(str(so))
    dp = ctypes.POINTER(ctypes.c_double)
    c_i, c_d, c_u = ctypes.c_int, ctypes.c_double, ctypes.c_uint32

    # Prior reusable SU(2) + Ctrl entry points (for fresh 0xCB10 cubic Skyrmion bowls)
    lib.sample_su2_calib_and_helicity.argtypes = [
        c_i, c_d, c_i, c_i, c_i, c_i, c_u, c_u, dp, dp, dp, dp, dp, dp, dp, dp
    ]
    lib.relax_su2_skyrmion.argtypes = [c_i, c_d, c_d, c_d, c_d, c_i, c_d, c_d, dp, dp, dp, dp]
    lib.eval_su2_skyrmion_sources.argtypes = [c_i, c_d, c_d, c_d, c_d, dp, dp, dp, dp, dp]
    lib.run_su2_living_thermal_control.argtypes = [
        c_i, c_d, c_d, c_d, dp, dp, dp,
        c_i, c_i, c_i, c_i, c_i, c_d, c_u, c_u,
        dp, dp,
    ]

    # New CB-010 entry points
    lib.sample_even_fcc_snaps.argtypes = [c_i, c_d, c_i, c_i, c_i, c_i, c_u, c_u, dp, dp, dp]
    lib.run_even_fcc_living_quad.argtypes = [
        c_i, c_d, c_d, c_d, dp, c_i, c_i, c_i, c_i, c_i, c_d, c_u, c_u, dp, dp
    ]
    lib.fcc_ligo_exact_arms.argtypes = [c_i, c_d, dp, c_i, c_d, c_i, dp]
    lib.run_fcc_gw_first_passage.argtypes = [
        c_i, c_i, c_i, c_d, c_d, c_d, c_d, c_d, c_i, c_i, c_d, c_d, c_d, c_d, c_i, dp, dp
    ]
    lib.run_single_field_su2_fly_cb10.argtypes = [
        c_i, c_d, c_d, dp, c_i, dp, dp, dp, c_d, c_i, dp, dp, dp
    ]
    lib.run_full_canonical_twoway_cb10.argtypes = [
        c_i, c_d, c_d, c_d, c_d, c_d, dp, dp, c_d, c_i, dp
    ]
    return lib


def compute_even_fcc_yukawa_rods(L: int, s6: np.ndarray, m0: float = 0.25) -> dict[str, float]:
    """Exact even-sublattice FCC Yukawa measuring rods along 0°, 90°, z, +45°, -45°."""
    k1d = 2.0 * math.pi * np.fft.fftfreq(L)
    kx, ky, kz = np.meshgrid(k1d, k1d, k1d, indexing="ij")
    dx = [1, 1, 1, 1, 0, 0]
    dy = [1, -1, 0, 0, 1, 1]
    dz = [0, 0, 1, -1, 1, -1]
    s_site = float(np.mean(s6))
    L_k = np.full((L, L, L), (s_site ** 2) * (m0 ** 2), dtype=np.float64)
    for d in range(6):
        L_k += 0.25 * float(s6[d]) * 2.0 * (1.0 - np.cos(dx[d] * kx + dy[d] * ky + dz[d] * kz))
    G = np.real(np.fft.ifftn(1.0 / L_k))

    def _fit_ell(vals: list[float], rs: list[float]) -> float:
        y = np.log(np.array(rs, dtype=np.float64) * np.array(vals, dtype=np.float64))
        sl = float(np.polyfit(np.array(rs, dtype=np.float64), y, 1)[0])
        return float(-1.0 / sl)

    # Strictly reachable asymptotic even-parity sites ((x+y+z) % 2 == 0):
    # axial r = 4, 6, 8; diagonal (r, +-r, 0) for r = 3, 4, 5 (r + r = 2r is always even!).
    ax_rs = (4, 6, 8) if L >= 32 else (2, 4, 6)
    dg_rs = (3, 4, 5) if L >= 32 else (2, 3, 4)
    lx = _fit_ell([float(G[r, 0, 0]) for r in ax_rs], [float(r) for r in ax_rs])
    ly = _fit_ell([float(G[0, r, 0]) for r in ax_rs], [float(r) for r in ax_rs])
    lz = _fit_ell([float(G[0, 0, r]) for r in ax_rs], [float(r) for r in ax_rs])
    lp = _fit_ell([float(G[r, r, 0]) for r in dg_rs], [r * math.sqrt(2.0) for r in dg_rs])
    lm = _fit_ell([float(G[r, L - r, 0]) for r in dg_rs], [r * math.sqrt(2.0) for r in dg_rs])
    return {
        "lx": lx, "ly": ly, "lz": lz, "lp45": lp, "lm45": lm,
        "rod_split_plus": float((lx - ly) / lz),
        "rod_split_cross": float((lp - lm) / lz),
        "transverse_area_ratio": float(math.sqrt(lx * ly) / lz),
    }


def eval_fcc_ligo_suite(
    lib: ctypes.CDLL,
    s6: np.ndarray,
    L_ligo: int = 24,
    L_rod: int = 48,
    m0_clk: float = 0.50,
    m0_rod: float = 0.25,
    dt: float = 0.02,
    n_steps: int = 200,
) -> dict[str, Any]:
    """Evaluate all 5 live 3D FCC Poynting-flux arms + rest clock + even-FCC Yukawa rods."""
    dp = ctypes.POINTER(ctypes.c_double)
    s6_c = np.ascontiguousarray(s6, dtype=np.float64)
    c_arms = []
    vg_exact = []
    dH_max = 0.0
    for arm in range(5):
        o5 = np.zeros(5, dtype=np.float64)
        lib.fcc_ligo_exact_arms(L_ligo, 0.0, s6_c.ctypes.data_as(dp), arm, dt, n_steps, o5.ctypes.data_as(dp))
        c_arms.append(float(o5[0]))
        vg_exact.append(float(o5[1]))
        dH_max = max(dH_max, float(o5[3]))
    o_clk = np.zeros(5, dtype=np.float64)
    lib.fcc_ligo_exact_arms(L_ligo, m0_clk * m0_clk, s6_c.ctypes.data_as(dp), 0, dt, 2, o_clk.ctypes.data_as(dp))
    clk_om = float(o_clk[2])
    rods = compute_even_fcc_yukawa_rods(L_rod, s6_c, m0=m0_rod)

    # Continuum ray velocity along each arm for general-direction ray-ruler ratio v_ray / (ell * omega_rod)
    s_site = float(np.mean(s6_c))
    M_s = 1.0 / s_site
    gxx = float((s6_c[0] + s6_c[1] + s6_c[2] + s6_c[3]) / 4.0)
    gyy = float((s6_c[0] + s6_c[1] + s6_c[4] + s6_c[5]) / 4.0)
    gzz = float((s6_c[2] + s6_c[3] + s6_c[4] + s6_c[5]) / 4.0)
    gxy = float((s6_c[0] - s6_c[1]) / 4.0)
    gxz = float((s6_c[2] - s6_c[3]) / 4.0)
    gyz = float((s6_c[4] - s6_c[5]) / 4.0)
    G_mat = np.array([[gxx, gxy, gxz], [gxy, gyy, gyz], [gxz, gyz, gzz]], dtype=np.float64)
    G_inv = np.linalg.inv(G_mat)
    om_rod = (s_site ** 1.5) * m0_rod
    arm_dirs = [
        np.array([1.0, 0.0, 0.0]),
        np.array([0.0, 1.0, 0.0]),
        np.array([0.0, 0.0, 1.0]),
        np.array([1.0 / math.sqrt(2.0), 1.0 / math.sqrt(2.0), 0.0]),
        np.array([1.0 / math.sqrt(2.0), -1.0 / math.sqrt(2.0), 0.0]),
    ]
    ell_arms = [rods["lx"], rods["ly"], rods["lz"], rods["lp45"], rods["lm45"]]
    c_local_ray_ratios = []
    for n_vec, ell_a in zip(arm_dirs, ell_arms):
        q_inv = float(n_vec @ G_inv @ n_vec)
        v_ray = 1.0 / math.sqrt(M_s * q_inv)
        c_local_ray_ratios.append(float(v_ray / (ell_a * om_rod)))

    return {
        "s6": [float(x) for x in s6_c],
        "s_site": s_site,
        "c_arms_live": c_arms,
        "c_arms_exact": vg_exact,
        "c_split_plus": float((c_arms[0] - c_arms[1]) / c_arms[2]),
        "c_split_cross": float((c_arms[3] - c_arms[4]) / c_arms[2]),
        "clk_om": clk_om,
        "clk_rel_shift": float((clk_om - m0_clk) / m0_clk),
        "dH_rel_max": float(dH_max),
        "rods": rods,
        "c_local_ray_ratios": c_local_ray_ratios,
        "c_local_ray_max_err": float(max(abs(r - 1.0) for r in c_local_ray_ratios)),
    }
