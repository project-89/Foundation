"""CB-013 C99 Shared-Library Engine & Disjoint 0xCB130000 Philox Key Generator.

Zero edits to prior CB-001..CB-012A files: composes `su2_engine.C99_SRC` verbatim with
brand-new CB-013 kernels compiled under `-O3 -std=c99 -Wall -Wextra -Werror` (NO `-ffast-math`):
  - Pillar 1A: `p1_cubic_langevin_susceptibility` — CRN-paired nonlinear S^3 geodesic
    BAOAB Langevin + pure local living CliffordCLR (dK/dt != 0, ZERO bare kappa_K, ZERO
    bare mu_K) measuring complex chi_K(omega, q) & chi_spin^R(omega, q) + frozen-K control.
  - Pillar 1B: `p1_cubic_langevin_ringdown` — CRN-paired finite-T free ring-down decay
    measuring Gamma_K^decay(q) across q in [0.1, pi/2] + uncoupled-spin & frozen-K controls.
  - Pillar 1C: `p1_cubic_fdt_susc` & `p1_fcc_fdt_susc` — Exact Wood-slice + over-relaxation
    equilibrium FDT static susceptibilities (cubic scalar & even-parity 3D FCC +/x quadrupoles).
  - Pillar 1D: `p1_cubic_live_twobody_mediation` — CRN-paired live nonlinear S^3 Langevin +
    pure local CliffordCLR (ZERO bare kappa_K, ZERO bare mu_K) driven by a strictly localized
    source profile h_B(x), measuring live spin-bath-mediated nonlocal bond curvature delta K(x_A)
    and mutual force on strictly disjoint Body A + exact uncoupled-spin & frozen-K controls.
  - Pillar 1E: `p1_twobody_micro_recoil` — Effective-theory canonical symplectic Strang check
    of two localized wavepackets (both Body A & B retained) coupled to dynamical bonds.
  - Pillar 2: `p2_compact_cavity_verlet`, `p2_nonlinear_s3_geodesic_clock`, and
    `p2_planar_wave_speed_verlet` — Tidal-free compact SU(2) tangent cavity clocks A & B,
    independent full nonlinear S^3 geodesic clock, and operational Verlet wave-speed probe.

Disjoint Philox-4x32-10 namespace: `0xCB130000`.
"""
from __future__ import annotations

import ctypes
from hashlib import sha256
from pathlib import Path
import subprocess
import tempfile
from typing import Any

import numpy as np

from su2_engine import C99_SRC

CB13_NAMESPACE = 0xCB130000


def make_cb13_philox_key(stage_id: int, block_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Strictly disjoint Philox-4x32-10 key stream under namespace `0xCB130000`."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= block_id < (1 << 24)
    k0 = CB13_NAMESPACE | ((stage_id & 0xFF) << 8) | (sub_id & 0xFF)
    k1 = ((stage_id & 0xFF) << 24) | (block_id & 0xFFFFFF)
    return int(k0), int(k1)


C99_CB13_SRC = r"""
/* ============================================================================
 * CB-013 Kernels: Microscopic SU(2) Langevin + Living CliffordCLR Susceptibility,
 * Finite-T Ring-Down, Even-FCC Quadrupole Susceptibility, Micro-Derived Two-Body
 * Recoil, and Microscopic Internal SU(2) Physical Clocks.
 * ============================================================================ */

static const int CB13_FCC_DX[6] = { 1,  1,  1,  1,  0,  0};
static const int CB13_FCC_DY[6] = { 1, -1,  0,  0,  1,  1};
static const int CB13_FCC_DZ[6] = { 0,  0,  1, -1,  1, -1};

static inline void cb13_draw_gauss4(
    uint32_t site, uint32_t step, uint32_t tag, uint32_t k0, uint32_t k1, double g[4]
) {
    u4_t r = philox4x32_10(site, step, tag, 0x13u, k0, k1);
    double a1 = sqrt(-2.0 * log(u01(r.v[0])));
    double t1 = 2.0 * M_PI * u01(r.v[1]);
    double a2 = sqrt(-2.0 * log(u01(r.v[2])));
    double t2 = 2.0 * M_PI * u01(r.v[3]);
    g[0] = a1 * cos(t1);
    g[1] = a1 * sin(t1);
    g[2] = a2 * cos(t2);
    g[3] = a2 * sin(t2);
}

static inline void cb13_s3_geodesic_drift(double q[4], double p[4], double h) {
    double pn2 = p[0]*p[0] + p[1]*p[1] + p[2]*p[2] + p[3]*p[3];
    double pn = sqrt(pn2);
    double ang = h * pn;
    double c = cos(ang);
    double s_over_pn = (pn > 1e-12) ? (sin(ang) / pn) : (h * (1.0 - ang*ang / 6.0));
    double sn = sin(ang);
    double qn[4], pn_new[4];
    for (int a = 0; a < 4; ++a) {
        qn[a] = c * q[a] + s_over_pn * p[a];
        pn_new[a] = -pn * sn * q[a] + c * p[a];
    }
    double norm = sqrt(qn[0]*qn[0] + qn[1]*qn[1] + qn[2]*qn[2] + qn[3]*qn[3]);
    double inv = 1.0 / norm;
    for (int a = 0; a < 4; ++a) q[a] = qn[a] * inv;
    double dot = pn_new[0]*q[0] + pn_new[1]*q[1] + pn_new[2]*q[2] + pn_new[3]*q[3];
    for (int a = 0; a < 4; ++a) p[a] = pn_new[a] - dot * q[a];
}

static void cb13_cubic_s3_kick(
    int Lx, int Ly, int Lz, double m0_sq, double h,
    const double *q, const double *K3, double *p
) {
    for (int x = 0; x < Lx; ++x) {
        int xp = (x + 1 == Lx) ? 0 : x + 1;
        int xm = (x == 0) ? Lx - 1 : x - 1;
        for (int y = 0; y < Ly; ++y) {
            int yp = (y + 1 == Ly) ? 0 : y + 1;
            int ym = (y == 0) ? Ly - 1 : y - 1;
            for (int z = 0; z < Lz; ++z) {
                int zp = (z + 1 == Lz) ? 0 : z + 1;
                int zm = (z == 0) ? Lz - 1 : z - 1;
                int i = idx3(x, y, z, Ly, Lz);
                int i_xp = idx3(xp, y, z, Ly, Lz), i_xm = idx3(xm, y, z, Ly, Lz);
                int i_yp = idx3(x, yp, z, Ly, Lz), i_ym = idx3(x, ym, z, Ly, Lz);
                int i_zp = idx3(x, y, zp, Ly, Lz), i_zm = idx3(x, y, zm, Ly, Lz);
                double kxp = K3[3*i + 0], kxm = K3[3*i_xm + 0];
                double kyp = K3[3*i + 1], kym = K3[3*i_ym + 1];
                double kzp = K3[3*i + 2], kzm = K3[3*i_zm + 2];
                const double *qi = &q[4*i];
                double f[4];
                for (int a = 0; a < 4; ++a) {
                    f[a] = kxp * q[4*i_xp + a] + kxm * q[4*i_xm + a]
                         + kyp * q[4*i_yp + a] + kym * q[4*i_ym + a]
                         + kzp * q[4*i_zp + a] + kzm * q[4*i_zm + a];
                }
                f[0] += m0_sq;
                double dot = f[0]*qi[0] + f[1]*qi[1] + f[2]*qi[2] + f[3]*qi[3];
                double *pi = &p[4*i];
                for (int a = 0; a < 4; ++a) pi[a] += h * (f[a] - dot * qi[a]);
                double pd = pi[0]*qi[0] + pi[1]*qi[1] + pi[2]*qi[2] + pi[3]*qi[3];
                for (int a = 0; a < 4; ++a) pi[a] -= pd * qi[a];
            }
        }
    }
}

static void cb13_cubic_baoab_step(
    int Lx, int Ly, int Lz, double m0_sq, double dt, double c_ou, double sig_ou,
    uint32_t step, uint32_t tag, uint32_t k0, uint32_t k1,
    const double *K3, double *q, double *p
) {
    const int N = Lx * Ly * Lz;
    cb13_cubic_s3_kick(Lx, Ly, Lz, m0_sq, 0.5 * dt, q, K3, p);
    for (int i = 0; i < N; ++i) cb13_s3_geodesic_drift(&q[4*i], &p[4*i], 0.5 * dt);
    for (int i = 0; i < N; ++i) {
        double g[4];
        cb13_draw_gauss4((uint32_t)i, step, tag, k0, k1, g);
        const double *qi = &q[4*i];
        double *pi = &p[4*i];
        double gd = g[0]*qi[0] + g[1]*qi[1] + g[2]*qi[2] + g[3]*qi[3];
        for (int a = 0; a < 4; ++a) pi[a] = c_ou * pi[a] + sig_ou * (g[a] - gd * qi[a]);
        double pd = pi[0]*qi[0] + pi[1]*qi[1] + pi[2]*qi[2] + pi[3]*qi[3];
        for (int a = 0; a < 4; ++a) pi[a] -= pd * qi[a];
    }
    for (int i = 0; i < N; ++i) cb13_s3_geodesic_drift(&q[4*i], &p[4*i], 0.5 * dt);
    cb13_cubic_s3_kick(Lx, Ly, Lz, m0_sq, 0.5 * dt, q, K3, p);
}

/* Pure local living CliffordCLR Euler-midpoint update (ZERO bare kappa_K, ZERO bare mu_K!)
 *   dK_e/dt = eta * ( (c_e + h_ext) * R_SU2(K_e) - K_e / 3.0 )
 * where h_ext = eps * cos(qx * x_mid - omega * t) when driven. */
static void cb13_cubic_clr_step(
    int Lx, int Ly, int Lz, double dt, double eta_clr,
    double eps_h, double qx, double cw, double sw,
    const double *q, double *K3, double *min_K_out
) {
    double mk = *min_K_out;
    for (int x = 0; x < Lx; ++x) {
        int xp = (x + 1 == Lx) ? 0 : x + 1;
        double ph_x = qx * ((double)x + 0.5);
        double ph_yz = qx * (double)x;
        double hx = (eps_h != 0.0) ? eps_h * (cos(ph_x) * cw + sin(ph_x) * sw) : 0.0;
        double hyz = (eps_h != 0.0) ? eps_h * (cos(ph_yz) * cw + sin(ph_yz) * sw) : 0.0;
        for (int y = 0; y < Ly; ++y) {
            int yp = (y + 1 == Ly) ? 0 : y + 1;
            for (int z = 0; z < Lz; ++z) {
                int zp = (z + 1 == Lz) ? 0 : z + 1;
                int i = idx3(x, y, z, Ly, Lz);
                int nbr[3] = { idx3(xp, y, z, Ly, Lz), idx3(x, yp, z, Ly, Lz), idx3(x, y, zp, Ly, Lz) };
                double h_arr[3] = { hx, hyz, hyz };
                const double *qi = &q[4*i];
                for (int d = 0; d < 3; ++d) {
                    const double *qj = &q[4 * nbr[d]];
                    double ce = qi[0]*qj[0] + qi[1]*qj[1] + qi[2]*qj[2] + qi[3]*qj[3];
                    double k0 = K3[3*i + d];
                    double r0 = bessel_R_su2(k0);
                    double rhs0 = eta_clr * ((ce + h_arr[d]) * r0 - k0 / 3.0);
                    double km = k0 + 0.5 * dt * rhs0;
                    if (km < 0.05) km = 0.05;
                    double rm = bessel_R_su2(km);
                    double k1 = k0 + dt * eta_clr * ((ce + h_arr[d]) * rm - km / 3.0);
                    if (k1 < 0.05) k1 = 0.05;
                    K3[3*i + d] = k1;
                    if (k1 < mk) mk = k1;
                }
            }
        }
    }
    *min_K_out = mk;
}

/* ----------------------------------------------------------------------------
 * Pillar 1A: CRN-Paired Live Nonlinear S^3 Langevin + Living CliffordCLR
 *            Complex Susceptibility chi_K(omega, q) & chi_spin^R(omega, q)
 *   mode = 0: coupled living K (h_ext drives K via CliffordCLR; measures BOTH chi_K & chi_spin^R)
 *   mode = 1: direct K drive (fixed K0 + eps*cos(qx*x_mid - w*t) drives spins; measures pure chi_spin^R)
 *   mode = 2: frozen-K control (h_ext applied but living_K = 0; verifies dK === 0)
 * ---------------------------------------------------------------------------- */
void p1_cubic_langevin_susceptibility(
    int Lx, int Ly, int Lz, double K_eq_init, double m0_sq, double T, double gamma_s,
    double eta_clr, int nq, double omega, double eps_drive, double init_dK_amp,
    int n_therm, int n_trans, int n_win, double dt, int mode,
    uint32_t k0, uint32_t k1, uint32_t tag,
    double *out /* [10]: dK_re, dK_im, dc_re, dc_im, min_K, max_qerr, K_mean, c_mean, max_dK_abs, T_kin */
) {
    const int N = Lx * Ly * Lz;
    const int M3 = 3 * N;
    const double qx = 2.0 * M_PI * (double)nq / (double)Lx;
    const double c_ou = exp(-gamma_s * dt);
    const double sig_ou = sqrt(T * (1.0 - c_ou * c_ou));

    double *q0 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *p0 = (double *)calloc(4 * (size_t)N, sizeof(double));
    double *K0 = (double *)malloc(sizeof(double) * (size_t)M3);
    for (int i = 0; i < N; ++i) { q0[4*i] = 1.0; q0[4*i+1] = 0.0; q0[4*i+2] = 0.0; q0[4*i+3] = 0.0; }
    for (int e = 0; e < M3; ++e) K0[e] = K_eq_init;

    double min_K = K_eq_init;
    uint32_t step = 1u;
    /* Thermalize (and equilibrate living K0 if mode == 0) */
    for (int s = 0; s < n_therm; ++s) {
        cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K0, q0, p0);
        if (mode == 0) {
            cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, 0.0, 0.0, 1.0, 0.0, q0, K0, &min_K);
        }
        step++;
    }

    /* Clone to CRN-paired driven branch 1 */
    double *q1 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *p1 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K1 = (double *)malloc(sizeof(double) * (size_t)M3);
    memcpy(q1, q0, sizeof(double) * 4 * (size_t)N);
    memcpy(p1, p0, sizeof(double) * 4 * (size_t)N);
    memcpy(K1, K0, sizeof(double) * (size_t)M3);

    double *cos_px = (double *)malloc(sizeof(double) * (size_t)Lx);
    double *sin_px = (double *)malloc(sizeof(double) * (size_t)Lx);
    double *cos_py = (double *)malloc(sizeof(double) * (size_t)Lx);
    double *sin_py = (double *)malloc(sizeof(double) * (size_t)Lx);
    for (int x = 0; x < Lx; ++x) {
        double px = qx * ((double)x + 0.5);
        double py = qx * (double)x;
        cos_px[x] = cos(px); sin_px[x] = sin(px);
        cos_py[x] = cos(py); sin_py[x] = sin(py);
    }
    if (mode == 0 && init_dK_amp != 0.0) {
        for (int x = 0; x < Lx; ++x)
            for (int y = 0; y < Ly; ++y)
                for (int z = 0; z < Lz; ++z) {
                    int i = idx3(x, y, z, Ly, Lz);
                    K1[3*i + 0] += init_dK_amp * cos_px[x];
                    K1[3*i + 1] += init_dK_amp * cos_py[x];
                    K1[3*i + 2] += init_dK_amp * cos_py[x];
                }
    }

    double dK_re = 0.0, dK_im = 0.0, dc_re = 0.0, dc_im = 0.0;
    double K_acc = 0.0, c_acc = 0.0, T_acc = 0.0, max_dK_abs = 0.0;
    int total = n_trans + n_win;
    for (int s = 0; s < total; ++s) {
        double t = (double)s * dt;
        double cw = cos(omega * t), sw = sin(omega * t);
        if (mode == 1) {
            /* Direct K modulation for exact pure chi_spin^R(omega, q) */
            for (int x = 0; x < Lx; ++x) {
                double dxk = eps_drive * (cos_px[x] * cw + sin_px[x] * sw);
                double dyk = eps_drive * (cos_py[x] * cw + sin_py[x] * sw);
                for (int y = 0; y < Ly; ++y) {
                    for (int z = 0; z < Lz; ++z) {
                        int i = idx3(x, y, z, Ly, Lz);
                        K1[3*i + 0] = K0[3*i + 0] + dxk;
                        K1[3*i + 1] = K0[3*i + 1] + dyk;
                        K1[3*i + 2] = K0[3*i + 2] + dyk;
                    }
                }
            }
        }
        /* Share EXACT same Philox noise (step, tag, k0, k1) across branch 0 and branch 1! */
        cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K0, q0, p0);
        cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K1, q1, p1);
        if (mode == 0) {
            double t_mid = ((double)s + 0.5) * dt;
            double cwm = cos(omega * t_mid), swm = sin(omega * t_mid);
            cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, 0.0, qx, cwm, swm, q0, K0, &min_K);
            cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, eps_drive, qx, cwm, swm, q1, K1, &min_K);
        }
        step++;

        if (s >= n_trans) {
            double tm = (mode == 0) ? ((double)s + 1.0) * dt : t;
            double cwm = cos(omega * tm), swm = sin(omega * tm);
            double pk_re = 0.0, pk_im = 0.0, pc_re = 0.0, pc_im = 0.0;
            double ks = 0.0, cs = 0.0;
            for (int x = 0; x < Lx; ++x) {
                /* e^{-i(qx*x_mid - omega*tm)} = (cos_p*cw + sin_p*sw) - i*(sin_p*cw - cos_p*sw) */
                double ex_re = cos_px[x] * cwm + sin_px[x] * swm;
                double ex_im = -(sin_px[x] * cwm - cos_px[x] * swm);
                double ey_re = cos_py[x] * cwm + sin_py[x] * swm;
                double ey_im = -(sin_py[x] * cwm - cos_py[x] * swm);
                int xp = (x + 1 == Lx) ? 0 : x + 1;
                for (int y = 0; y < Ly; ++y) {
                    int yp = (y + 1 == Ly) ? 0 : y + 1;
                    for (int z = 0; z < Lz; ++z) {
                        int zp = (z + 1 == Lz) ? 0 : z + 1;
                        int i = idx3(x, y, z, Ly, Lz);
                        int nbr[3] = { idx3(xp, y, z, Ly, Lz), idx3(x, yp, z, Ly, Lz), idx3(x, y, zp, Ly, Lz) };
                        const double *q0i = &q0[4*i], *q1i = &q1[4*i];
                        for (int d = 0; d < 3; ++d) {
                            const double *q0j = &q0[4 * nbr[d]];
                            const double *q1j = &q1[4 * nbr[d]];
                            double c0 = q0i[0]*q0j[0] + q0i[1]*q0j[1] + q0i[2]*q0j[2] + q0i[3]*q0j[3];
                            double c1 = q1i[0]*q1j[0] + q1i[1]*q1j[1] + q1i[2]*q1j[2] + q1i[3]*q1j[3];
                            double dc = c1 - c0;
                            double dk = K1[3*i + d] - K0[3*i + d];
                            if (fabs(dk) > max_dK_abs) max_dK_abs = fabs(dk);
                            double er = (d == 0) ? ex_re : ey_re;
                            double ei = (d == 0) ? ex_im : ey_im;
                            pk_re += dk * er; pk_im += dk * ei;
                            pc_re += dc * er; pc_im += dc * ei;
                            ks += K0[3*i + d];
                            cs += c0;
                        }
                    }
                }
            }
            double fac = (omega == 0.0) ? (2.0 / (double)M3) : (2.0 / (double)M3);
            /* Note: for omega==0, cos(qx*x_mid) still has avg(cos^2) = 0.5 -> factor 2.0/M3 is exact for BOTH! */
            dK_re += fac * pk_re / eps_drive;
            dK_im += fac * pk_im / eps_drive;
            dc_re += fac * pc_re / eps_drive;
            dc_im += fac * pc_im / eps_drive;
            K_acc += ks / (double)M3;
            c_acc += cs / (double)M3;
            if ((s - n_trans) % 20 == 0) {
                double p2 = 0.0;
                for (int i = 0; i < 4 * N; ++i) p2 += p0[i] * p0[i];
                T_acc += p2 / (3.0 * (double)N);
            }
        }
    }

    double max_qerr = 0.0;
    for (int i = 0; i < N; ++i) {
        double n0 = fabs(q0[4*i]*q0[4*i] + q0[4*i+1]*q0[4*i+1] + q0[4*i+2]*q0[4*i+2] + q0[4*i+3]*q0[4*i+3] - 1.0);
        double n1 = fabs(q1[4*i]*q1[4*i] + q1[4*i+1]*q1[4*i+1] + q1[4*i+2]*q1[4*i+2] + q1[4*i+3]*q1[4*i+3] - 1.0);
        if (n0 > max_qerr) max_qerr = n0;
        if (n1 > max_qerr) max_qerr = n1;
    }

    int n_t_samp = (n_win + 19) / 20;
    out[0] = dK_re / (double)n_win;
    out[1] = dK_im / (double)n_win;
    out[2] = dc_re / (double)n_win;
    out[3] = dc_im / (double)n_win;
    out[4] = min_K;
    out[5] = max_qerr;
    out[6] = K_acc / (double)n_win;
    out[7] = c_acc / (double)n_win;
    out[8] = max_dK_abs;
    out[9] = T_acc / (double)n_t_samp;

    free(q0); free(p0); free(K0); free(q1); free(p1); free(K1);
    free(cos_px); free(sin_px); free(cos_py); free(sin_py);
}

/* ----------------------------------------------------------------------------
 * Pillar 1B: CRN-Paired Finite-T Free Ring-Down Relaxation Gamma_K^decay(q)
 *   ctrl_mode = 0: coupled living CliffordCLR + nonlinear S^3 Langevin (ZERO bare kappa_K!)
 *   ctrl_mode = 1: uncoupled-spin control (c_e clamped to branch 0's c0_e -> chi_spin === 0!)
 *   ctrl_mode = 2: frozen-K control (dK/dt === 0 -> amp(t) === eps0!)
 * ---------------------------------------------------------------------------- */
void p1_cubic_langevin_ringdown(
    int Lx, int Ly, int Lz, double K_eq_init, double m0_sq, double T, double gamma_s,
    double eta_clr, int nq, double eps_init,
    int n_therm, int n_prep, int n_steps, double dt, int ctrl_mode,
    uint32_t k0, uint32_t k1, uint32_t tag,
    double *amp_out, /* [n_steps + 1] */
    double *diag_out /* [3]: min_K, max_qerr, K_mean */
) {
    const int N = Lx * Ly * Lz;
    const int M3 = 3 * N;
    const double qx = 2.0 * M_PI * (double)nq / (double)Lx;
    const double c_ou = exp(-gamma_s * dt);
    const double sig_ou = sqrt(T * (1.0 - c_ou * c_ou));

    double *q0 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *p0 = (double *)calloc(4 * (size_t)N, sizeof(double));
    double *K0 = (double *)malloc(sizeof(double) * (size_t)M3);
    for (int i = 0; i < N; ++i) { q0[4*i] = 1.0; q0[4*i+1] = 0.0; q0[4*i+2] = 0.0; q0[4*i+3] = 0.0; }
    for (int e = 0; e < M3; ++e) K0[e] = K_eq_init;

    double min_K = K_eq_init;
    uint32_t step = 1u;
    for (int s = 0; s < n_therm; ++s) {
        cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K0, q0, p0);
        cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, 0.0, 0.0, 1.0, 0.0, q0, K0, &min_K);
        step++;
    }

    double *q1 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *p1 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K1 = (double *)malloc(sizeof(double) * (size_t)M3);
    memcpy(q1, q0, sizeof(double) * 4 * (size_t)N);
    memcpy(p1, p0, sizeof(double) * 4 * (size_t)N);
    memcpy(K1, K0, sizeof(double) * (size_t)M3);

    double *cos_px = (double *)malloc(sizeof(double) * (size_t)Lx);
    double *cos_py = (double *)malloc(sizeof(double) * (size_t)Lx);
    for (int x = 0; x < Lx; ++x) {
        cos_px[x] = cos(qx * ((double)x + 0.5));
        cos_py[x] = cos(qx * (double)x);
    }

    /* Adiabatically prepare steady sinusoidal bond perturbation + thermal spin polarization
     * by applying a weak static drive h_ext = eps_init * cos(qx * x_mid) for n_prep steps! */
    if (ctrl_mode == 2) {
        /* Frozen-K control: directly imprint eps_init*cos(qx*x_mid), then freeze dK/dt = 0 */
        for (int x = 0; x < Lx; ++x)
            for (int y = 0; y < Ly; ++y)
                for (int z = 0; z < Lz; ++z) {
                    int i = idx3(x, y, z, Ly, Lz);
                    K1[3*i + 0] += eps_init * cos_px[x];
                    K1[3*i + 1] += eps_init * cos_py[x];
                    K1[3*i + 2] += eps_init * cos_py[x];
                }
    } else {
        for (int s = 0; s < n_prep; ++s) {
            cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K0, q0, p0);
            cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K1, q1, p1);
            cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, 0.0, qx, 1.0, 0.0, q0, K0, &min_K);
            if (ctrl_mode == 0) {
                cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, eps_init, qx, 1.0, 0.0, q1, K1, &min_K);
            } else {
                /* Uncoupled-spin control: drive K1 with q0's spins (so spin bath has zero backreaction!) */
                cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, eps_init, qx, 1.0, 0.0, q0, K1, &min_K);
            }
            step++;
        }
    }

    /* Release drive (h_ext = 0) and record ring-down projection amp_out[0..n_steps] */
    for (int s = 0; s <= n_steps; ++s) {
        double proj = 0.0;
        for (int x = 0; x < Lx; ++x) {
            double cx = cos_px[x], cy = cos_py[x];
            for (int y = 0; y < Ly; ++y)
                for (int z = 0; z < Lz; ++z) {
                    int i = idx3(x, y, z, Ly, Lz);
                    proj += (K1[3*i + 0] - K0[3*i + 0]) * cx
                          + ((K1[3*i + 1] - K0[3*i + 1]) + (K1[3*i + 2] - K0[3*i + 2])) * cy;
                }
        }
        amp_out[s] = (2.0 / (double)M3) * proj;
        if (s == n_steps) break;

        cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K0, q0, p0);
        cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K1, q1, p1);
        if (ctrl_mode == 0) {
            cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, 0.0, 0.0, 1.0, 0.0, q0, K0, &min_K);
            cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, 0.0, 0.0, 1.0, 0.0, q1, K1, &min_K);
        } else if (ctrl_mode == 1) {
            cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, 0.0, 0.0, 1.0, 0.0, q0, K0, &min_K);
            cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, 0.0, 0.0, 1.0, 0.0, q0, K1, &min_K);
        }
        step++;
    }

    double max_qerr = 0.0, k_mean = 0.0;
    for (int i = 0; i < N; ++i) {
        double n0 = fabs(q0[4*i]*q0[4*i] + q0[4*i+1]*q0[4*i+1] + q0[4*i+2]*q0[4*i+2] + q0[4*i+3]*q0[4*i+3] - 1.0);
        double n1 = fabs(q1[4*i]*q1[4*i] + q1[4*i+1]*q1[4*i+1] + q1[4*i+2]*q1[4*i+2] + q1[4*i+3]*q1[4*i+3] - 1.0);
        if (n0 > max_qerr) max_qerr = n0;
        if (n1 > max_qerr) max_qerr = n1;
    }
    for (int e = 0; e < M3; ++e) k_mean += K0[e];
    diag_out[0] = min_K;
    diag_out[1] = max_qerr;
    diag_out[2] = k_mean / (double)M3;

    free(q0); free(p0); free(K0); free(q1); free(p1); free(K1);
    free(cos_px); free(cos_py);
}

/* ----------------------------------------------------------------------------
 * Pillar 1D: Live Microscopic Nonlocal Two-Body Bond Mediation (ZERO Bare kappa_K!)
 *   Drives branch 1 with an arbitrary localized x-plane source profile h3_prof[3*x + d]
 *   under pure local living CliffordCLR + live nonlinear S^3 Langevin (ctrl_mode = 0),
 *   returning time-averaged per-plane delta K(x, d) = <K1 - K0>_{y,z,t}.
 *   ctrl_mode = 0: coupled living S^3 + CliffordCLR (nonlocal delta K outside supp(h_B)!)
 *   ctrl_mode = 1: uncoupled-spin control (c_e clamped to c0_e -> delta K === 0 outside supp(h_B)!)
 *   ctrl_mode = 2: frozen-K control (dK/dt === 0 -> delta K === 0 everywhere!)
 * ---------------------------------------------------------------------------- */
void p1_cubic_live_twobody_mediation(
    int Lx, int Ly, int Lz, double K_eq_init, double m0_sq, double T, double gamma_s,
    double eta_clr, const double *h3_prof, /* [3 * Lx] */
    int n_therm, int n_trans, int n_win, double dt, int ctrl_mode,
    uint32_t k0, uint32_t k1, uint32_t tag,
    double *dK3_out, /* [3 * Lx] */
    double *diag_out /* [4]: min_K, max_qerr, K_mean, c_mean */
) {
    const int N = Lx * Ly * Lz;
    const int M3 = 3 * N;
    const double c_ou = exp(-gamma_s * dt);
    const double sig_ou = sqrt(T * (1.0 - c_ou * c_ou));

    double *q0 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *p0 = (double *)calloc(4 * (size_t)N, sizeof(double));
    double *K0 = (double *)malloc(sizeof(double) * (size_t)M3);
    for (int i = 0; i < N; ++i) { q0[4*i] = 1.0; q0[4*i+1] = 0.0; q0[4*i+2] = 0.0; q0[4*i+3] = 0.0; }
    for (int e = 0; e < M3; ++e) K0[e] = K_eq_init;

    double min_K = K_eq_init;
    uint32_t step = 1u;
    for (int s = 0; s < n_therm; ++s) {
        cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K0, q0, p0);
        if (ctrl_mode != 2) {
            cb13_cubic_clr_step(Lx, Ly, Lz, dt, eta_clr, 0.0, 0.0, 1.0, 0.0, q0, K0, &min_K);
        }
        step++;
    }

    double *q1 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *p1 = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    double *K1 = (double *)malloc(sizeof(double) * (size_t)M3);
    memcpy(q1, q0, sizeof(double) * 4 * (size_t)N);
    memcpy(p1, p0, sizeof(double) * 4 * (size_t)N);
    memcpy(K1, K0, sizeof(double) * (size_t)M3);

    for (int i = 0; i < 3 * Lx; ++i) dK3_out[i] = 0.0;
    double K_acc = 0.0, c_acc = 0.0;
    const double inv_yz = 1.0 / (double)(Ly * Lz);

    for (int s = 0; s < n_trans + n_win; ++s) {
        cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K0, q0, p0);
        if (ctrl_mode == 0) {
            cb13_cubic_baoab_step(Lx, Ly, Lz, m0_sq, dt, c_ou, sig_ou, step, tag, k0, k1, K1, q1, p1);
        }
        if (ctrl_mode != 2) {
            for (int x = 0; x < Lx; ++x) {
                int xp = (x + 1 == Lx) ? 0 : x + 1;
                for (int y = 0; y < Ly; ++y) {
                    int yp = (y + 1 == Ly) ? 0 : y + 1;
                    for (int z = 0; z < Lz; ++z) {
                        int zp = (z + 1 == Lz) ? 0 : z + 1;
                        int i = idx3(x, y, z, Ly, Lz);
                        int nbr[3] = { idx3(xp, y, z, Ly, Lz), idx3(x, yp, z, Ly, Lz), idx3(x, y, zp, Ly, Lz) };
                        const double *q0i = &q0[4*i];
                        const double *q1i = (ctrl_mode == 0) ? &q1[4*i] : q0i;
                        for (int d = 0; d < 3; ++d) {
                            const double *q0j = &q0[4 * nbr[d]];
                            const double *q1j = (ctrl_mode == 0) ? &q1[4 * nbr[d]] : q0j;
                            double c0 = q0i[0]*q0j[0] + q0i[1]*q0j[1] + q0i[2]*q0j[2] + q0i[3]*q0j[3];
                            double c1 = (ctrl_mode == 0)
                                      ? (q1i[0]*q1j[0] + q1i[1]*q1j[1] + q1i[2]*q1j[2] + q1i[3]*q1j[3])
                                      : c0;
                            double he = h3_prof[3*x + d];
                            /* Branch 0 */
                            double k0v = K0[3*i + d];
                            double km0 = k0v + 0.5 * dt * eta_clr * (c0 * bessel_R_su2(k0v) - k0v / 3.0);
                            if (km0 < 0.05) km0 = 0.05;
                            double kn0 = k0v + dt * eta_clr * (c0 * bessel_R_su2(km0) - km0 / 3.0);
                            if (kn0 < 0.05) kn0 = 0.05;
                            K0[3*i + d] = kn0;
                            if (kn0 < min_K) min_K = kn0;
                            /* Branch 1 */
                            double k1v = K1[3*i + d];
                            double km1 = k1v + 0.5 * dt * eta_clr * ((c1 + he) * bessel_R_su2(k1v) - k1v / 3.0);
                            if (km1 < 0.05) km1 = 0.05;
                            double kn1 = k1v + dt * eta_clr * ((c1 + he) * bessel_R_su2(km1) - km1 / 3.0);
                            if (kn1 < 0.05) kn1 = 0.05;
                            K1[3*i + d] = kn1;
                            if (kn1 < min_K) min_K = kn1;
                        }
                    }
                }
            }
        }
        step++;

        if (s >= n_trans) {
            double ks = 0.0, cs = 0.0;
            for (int x = 0; x < Lx; ++x) {
                int xp = (x + 1 == Lx) ? 0 : x + 1;
                double acc[3] = {0.0, 0.0, 0.0};
                for (int y = 0; y < Ly; ++y) {
                    int yp = (y + 1 == Ly) ? 0 : y + 1;
                    for (int z = 0; z < Lz; ++z) {
                        int zp = (z + 1 == Lz) ? 0 : z + 1;
                        int i = idx3(x, y, z, Ly, Lz);
                        int nbr[3] = { idx3(xp, y, z, Ly, Lz), idx3(x, yp, z, Ly, Lz), idx3(x, y, zp, Ly, Lz) };
                        const double *q0i = &q0[4*i];
                        for (int d = 0; d < 3; ++d) {
                            const double *q0j = &q0[4 * nbr[d]];
                            acc[d] += (K1[3*i + d] - K0[3*i + d]);
                            ks += K0[3*i + d];
                            cs += q0i[0]*q0j[0] + q0i[1]*q0j[1] + q0i[2]*q0j[2] + q0i[3]*q0j[3];
                        }
                    }
                }
                for (int d = 0; d < 3; ++d) dK3_out[3*x + d] += acc[d] * inv_yz;
            }
            K_acc += ks / (double)M3;
            c_acc += cs / (double)M3;
        }
    }

    double max_qerr = 0.0;
    for (int i = 0; i < N; ++i) {
        double n0 = fabs(q0[4*i]*q0[4*i] + q0[4*i+1]*q0[4*i+1] + q0[4*i+2]*q0[4*i+2] + q0[4*i+3]*q0[4*i+3] - 1.0);
        if (n0 > max_qerr) max_qerr = n0;
        if (ctrl_mode == 0) {
            double n1 = fabs(q1[4*i]*q1[4*i] + q1[4*i+1]*q1[4*i+1] + q1[4*i+2]*q1[4*i+2] + q1[4*i+3]*q1[4*i+3] - 1.0);
            if (n1 > max_qerr) max_qerr = n1;
        }
    }
    for (int i = 0; i < 3 * Lx; ++i) dK3_out[i] /= (double)n_win;
    diag_out[0] = min_K;
    diag_out[1] = max_qerr;
    diag_out[2] = K_acc / (double)n_win;
    diag_out[3] = c_acc / (double)n_win;

    free(q0); free(p0); free(K0); free(q1); free(p1); free(K1);
}

/* ----------------------------------------------------------------------------
 * Pillar 1E: Exact Equilibrium FDT Wood-Slice + OR Static Susceptibilities
 *   Exact Gibbs measure P(q) \propto exp((1/T) * [sum_e K_eq q_i.q_j + m0_sq sum_i q_{i,0}]).
 *   Zero Lyapunov noise, zero dt discretization error, 100% Wood-slice acceptance!
 * ---------------------------------------------------------------------------- */
void p1_cubic_fdt_susc(
    int Lx, int Ly, int Lz, double K_eq, double m0_sq, double T,
    int n_therm, int n_meas, int stride, int n_or,
    int n_q, const int *nq_list,
    uint32_t k0, uint32_t k1,
    double *chi_q_out, /* [n_q] */
    double *sd_out     /* [4]: n_calls, bad, cap, max_err */
) {
    const int N = Lx * Ly * Lz;
    const double bK = K_eq / T;
    const double bM = m0_sq / T;
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    for (int i = 0; i < N; ++i) { q[4*i] = 1.0; q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0; }
    slice_diag_t sd = {0, 0, 0, 0.0};

    double *c_px = (double *)malloc(sizeof(double) * (size_t)(n_q * Lx));
    double *s_px = (double *)malloc(sizeof(double) * (size_t)(n_q * Lx));
    double *c_py = (double *)malloc(sizeof(double) * (size_t)(n_q * Lx));
    double *s_py = (double *)malloc(sizeof(double) * (size_t)(n_q * Lx));
    for (int qi = 0; qi < n_q; ++qi) {
        double qx = 2.0 * M_PI * (double)nq_list[qi] / (double)Lx;
        for (int x = 0; x < Lx; ++x) {
            double px = qx * ((double)x + 0.5);
            double py = qx * (double)x;
            c_px[qi * Lx + x] = cos(px); s_px[qi * Lx + x] = sin(px);
            c_py[qi * Lx + x] = cos(py); s_py[qi * Lx + x] = sin(py);
        }
        chi_q_out[qi] = 0.0;
    }

    uint32_t sw = 1u;
    int tot = n_therm + n_meas * stride;
    for (int s = 0; s < tot; ++s) {
        for (int par = 0; par < 2; ++par) {
            for (int x = 0; x < Lx; ++x) {
                int xp = (x + 1 == Lx) ? 0 : x + 1, xm = (x == 0) ? Lx - 1 : x - 1;
                for (int y = 0; y < Ly; ++y) {
                    int yp = (y + 1 == Ly) ? 0 : y + 1, ym = (y == 0) ? Ly - 1 : y - 1;
                    for (int z = 0; z < Lz; ++z) {
                        if (((x + y + z) & 1) != par) continue;
                        int zp = (z + 1 == Lz) ? 0 : z + 1, zm = (z == 0) ? Lz - 1 : z - 1;
                        int si = idx3(x, y, z, Ly, Lz);
                        int n6[6] = {idx3(xp,y,z,Ly,Lz), idx3(xm,y,z,Ly,Lz), idx3(x,yp,z,Ly,Lz),
                                     idx3(x,ym,z,Ly,Lz), idx3(x,y,zp,Ly,Lz), idx3(x,y,zm,Ly,Lz)};
                        double h[4] = {bM, 0.0, 0.0, 0.0};
                        for (int d = 0; d < 6; ++d)
                            for (int c = 0; c < 4; ++c) h[c] += bK * q[4 * n6[d] + c];
                        double uy, uw, g4[4];
                        draw_smooth_rng((uint32_t)si, sw, (uint32_t)par, k0, k1, &uy, &uw, g4);
                        su2_slice_smooth_exact(h, &q[4*si], uy, uw, g4, (uint32_t)si, sw, (uint32_t)par, k0, k1, &q[4*si], &sd);
                    }
                }
            }
        }
        for (int ro = 0; ro < n_or; ++ro) {
            for (int par = 0; par < 2; ++par) {
                for (int x = 0; x < Lx; ++x) {
                    int xp = (x + 1 == Lx) ? 0 : x + 1, xm = (x == 0) ? Lx - 1 : x - 1;
                    for (int y = 0; y < Ly; ++y) {
                        int yp = (y + 1 == Ly) ? 0 : y + 1, ym = (y == 0) ? Ly - 1 : y - 1;
                        for (int z = 0; z < Lz; ++z) {
                            if (((x + y + z) & 1) != par) continue;
                            int zp = (z + 1 == Lz) ? 0 : z + 1, zm = (z == 0) ? Lz - 1 : z - 1;
                            int si = idx3(x, y, z, Ly, Lz);
                            int n6[6] = {idx3(xp,y,z,Ly,Lz), idx3(xm,y,z,Ly,Lz), idx3(x,yp,z,Ly,Lz),
                                         idx3(x,ym,z,Ly,Lz), idx3(x,y,zp,Ly,Lz), idx3(x,y,zm,Ly,Lz)};
                            double h[4] = {bM, 0.0, 0.0, 0.0};
                            for (int d = 0; d < 6; ++d)
                                for (int c = 0; c < 4; ++c) h[c] += bK * q[4 * n6[d] + c];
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
        if (s >= n_therm && ((s - n_therm) % stride == 0)) {
            double Sx[128], Syz[128];
            for (int x = 0; x < Lx; ++x) {
                int xp = (x + 1 == Lx) ? 0 : x + 1;
                double ax = 0.0, ayz = 0.0;
                for (int y = 0; y < Ly; ++y) {
                    int yp = (y + 1 == Ly) ? 0 : y + 1;
                    for (int z = 0; z < Lz; ++z) {
                        int zp = (z + 1 == Lz) ? 0 : z + 1;
                        int i = idx3(x, y, z, Ly, Lz);
                        const double *qi_p = &q[4*i];
                        const double *qx_p = &q[4*idx3(xp, y, z, Ly, Lz)];
                        const double *qy_p = &q[4*idx3(x, yp, z, Ly, Lz)];
                        const double *qz_p = &q[4*idx3(x, y, zp, Ly, Lz)];
                        ax += qi_p[0]*qx_p[0] + qi_p[1]*qx_p[1] + qi_p[2]*qx_p[2] + qi_p[3]*qx_p[3];
                        ayz += (qi_p[0]*qy_p[0] + qi_p[1]*qy_p[1] + qi_p[2]*qy_p[2] + qi_p[3]*qy_p[3])
                             + (qi_p[0]*qz_p[0] + qi_p[1]*qz_p[1] + qi_p[2]*qz_p[2] + qi_p[3]*qz_p[3]);
                    }
                }
                Sx[x] = ax; Syz[x] = ayz;
            }
            for (int qi = 0; qi < n_q; ++qi) {
                double re = 0.0, im = 0.0;
                for (int x = 0; x < Lx; ++x) {
                    re += Sx[x] * c_px[qi*Lx + x] + Syz[x] * c_py[qi*Lx + x];
                    im += Sx[x] * s_px[qi*Lx + x] + Syz[x] * s_py[qi*Lx + x];
                }
                chi_q_out[qi] += (re*re + im*im) / (3.0 * (double)N * T);
            }
        }
    }
    for (int qi = 0; qi < n_q; ++qi) chi_q_out[qi] /= (double)n_meas;
    sd_out[0] = (double)sd.n_calls;
    sd_out[1] = (double)sd.n_bad_bracket;
    sd_out[2] = (double)sd.n_iter_cap;
    sd_out[3] = sd.max_root_err;
    free(q); free(c_px); free(s_px); free(c_py); free(s_py);
}

void p1_fcc_fdt_susc(
    int L, double K_eq, double m0_sq, double T,
    int n_therm, int n_meas, int stride, int n_or,
    int nq1, int nq2,
    uint32_t k0, uint32_t k1,
    double *out /* [4]: chi_plus_q1, chi_plus_q2, chi_cross_q1, chi_cross_q2 */,
    double *sd_out /* [4]: n_calls, bad, cap, max_err */
) {
    const int N = L * L * L;
    const int N_act = N / 2;
    const double bK = K_eq / T;
    const double bM = m0_sq / T;
    const double inv_s2 = 1.0 / sqrt(2.0);
    double *q = (double *)malloc(sizeof(double) * 4 * (size_t)N);
    for (int i = 0; i < N; ++i) { q[4*i] = 1.0; q[4*i+1] = 0.0; q[4*i+2] = 0.0; q[4*i+3] = 0.0; }
    slice_diag_t sd = {0, 0, 0, 0.0};

    int nqs[2] = { nq1, nq2 };
    double c0_t[2][64], s0_t[2][64], cp_t[2][64], sp_t[2][64], cm_t[2][64], sm_t[2][64];
    for (int qi = 0; qi < 2; ++qi) {
        double qv = 2.0 * M_PI * (double)nqs[qi] / (double)L;
        for (int u = 0; u < L; ++u) {
            c0_t[qi][u] = cos(qv * (double)u);         s0_t[qi][u] = sin(qv * (double)u);
            cp_t[qi][u] = cos(qv * ((double)u + 0.5)); sp_t[qi][u] = sin(qv * ((double)u + 0.5));
            cm_t[qi][u] = cos(qv * ((double)u - 0.5)); sm_t[qi][u] = sin(qv * ((double)u - 0.5));
        }
    }
    double acc_p[2] = {0.0, 0.0}, acc_c[2] = {0.0, 0.0};

    uint32_t sw = 1u;
    int tot = n_therm + n_meas * stride;
    for (int s = 0; s < tot; ++s) {
        for (int col = 0; col < 4; ++col) {
            for (int x = (col >> 1); x < L; x += 2) {
                for (int y = (col & 1); y < L; y += 2) {
                    for (int z = (x + y) & 1; z < L; z += 2) {
                        int si = idx3(x, y, z, L, L);
                        double h[4] = {bM, 0.0, 0.0, 0.0};
                        for (int d = 0; d < 6; ++d) {
                            int ip = idx3((x + CB13_FCC_DX[d] + L) % L, (y + CB13_FCC_DY[d] + L) % L, (z + CB13_FCC_DZ[d] + L) % L, L, L);
                            int im = idx3((x - CB13_FCC_DX[d] + L) % L, (y - CB13_FCC_DY[d] + L) % L, (z - CB13_FCC_DZ[d] + L) % L, L, L);
                            for (int c = 0; c < 4; ++c) h[c] += bK * (q[4*ip + c] + q[4*im + c]);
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
                        for (int z = (x + y) & 1; z < L; z += 2) {
                            int si = idx3(x, y, z, L, L);
                            double h[4] = {bM, 0.0, 0.0, 0.0};
                            for (int d = 0; d < 6; ++d) {
                                int ip = idx3((x + CB13_FCC_DX[d] + L) % L, (y + CB13_FCC_DY[d] + L) % L, (z + CB13_FCC_DZ[d] + L) % L, L, L);
                                int im = idx3((x - CB13_FCC_DX[d] + L) % L, (y - CB13_FCC_DY[d] + L) % L, (z - CB13_FCC_DZ[d] + L) % L, L, L);
                                for (int c = 0; c < 4; ++c) h[c] += bK * (q[4*ip + c] + q[4*im + c]);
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
        if (s >= n_therm && ((s - n_therm) % stride == 0)) {
            double sum_b[3][6][64];
            memset(sum_b, 0, sizeof(sum_b));
            for (int x = 0; x < L; ++x)
                for (int y = 0; y < L; ++y)
                    for (int z = (x + y) & 1; z < L; z += 2) {
                        int i = idx3(x, y, z, L, L);
                        const double *qi_p = &q[4*i];
                        for (int d = 0; d < 6; ++d) {
                            int ip = idx3((x + CB13_FCC_DX[d] + L) % L, (y + CB13_FCC_DY[d] + L) % L, (z + CB13_FCC_DZ[d] + L) % L, L, L);
                            const double *qj_p = &q[4*ip];
                            double ce = qi_p[0]*qj_p[0] + qi_p[1]*qj_p[1] + qi_p[2]*qj_p[2] + qi_p[3]*qj_p[3];
                            sum_b[0][d][x] += ce;
                            sum_b[1][d][y] += ce;
                            sum_b[2][d][z] += ce;
                        }
                    }
            for (int qi = 0; qi < 2; ++qi) {
                double p_tot = 0.0, c_tot = 0.0;
                {
                    double rp = 0.0, ip_v = 0.0, rc = 0.0, ic_v = 0.0;
                    for (int u = 0; u < L; ++u) {
                        double vp_p = 0.5 * (sum_b[2][2][u] - sum_b[2][4][u]);
                        double vp_m = 0.5 * (sum_b[2][3][u] - sum_b[2][5][u]);
                        double vc_0 = inv_s2 * (sum_b[2][0][u] - sum_b[2][1][u]);
                        rp   += vp_p * cp_t[qi][u] + vp_m * cm_t[qi][u];
                        ip_v += vp_p * sp_t[qi][u] + vp_m * sm_t[qi][u];
                        rc   += vc_0 * c0_t[qi][u];
                        ic_v += vc_0 * s0_t[qi][u];
                    }
                    p_tot += rp*rp + ip_v*ip_v;
                    c_tot += rc*rc + ic_v*ic_v;
                }
                {
                    double rp = 0.0, ip_v = 0.0, rc = 0.0, ic_v = 0.0;
                    for (int u = 0; u < L; ++u) {
                        double vp_p = 0.5 * (sum_b[0][0][u] + sum_b[0][1][u] - sum_b[0][2][u] - sum_b[0][3][u]);
                        double vc_0 = inv_s2 * (sum_b[0][4][u] - sum_b[0][5][u]);
                        rp   += vp_p * cp_t[qi][u];
                        ip_v += vp_p * sp_t[qi][u];
                        rc   += vc_0 * c0_t[qi][u];
                        ic_v += vc_0 * s0_t[qi][u];
                    }
                    p_tot += rp*rp + ip_v*ip_v;
                    c_tot += rc*rc + ic_v*ic_v;
                }
                {
                    double rp = 0.0, ip_v = 0.0, rc = 0.0, ic_v = 0.0;
                    for (int u = 0; u < L; ++u) {
                        double vp_p = 0.5 * (sum_b[1][0][u] - sum_b[1][4][u] - sum_b[1][5][u]);
                        double vp_m = 0.5 * (sum_b[1][1][u]);
                        double vc_0 = inv_s2 * (sum_b[1][2][u] - sum_b[1][3][u]);
                        rp   += vp_p * cp_t[qi][u] + vp_m * cm_t[qi][u];
                        ip_v += vp_p * sp_t[qi][u] + vp_m * sm_t[qi][u];
                        rc   += vc_0 * c0_t[qi][u];
                        ic_v += vc_0 * s0_t[qi][u];
                    }
                    p_tot += rp*rp + ip_v*ip_v;
                    c_tot += rc*rc + ic_v*ic_v;
                }
                acc_p[qi] += p_tot / (3.0 * (double)N_act * T);
                acc_c[qi] += c_tot / (3.0 * (double)N_act * T);
            }
        }
    }
    out[0] = acc_p[0] / (double)n_meas;
    out[1] = acc_p[1] / (double)n_meas;
    out[2] = acc_c[0] / (double)n_meas;
    out[3] = acc_c[1] / (double)n_meas;
    sd_out[0] = (double)sd.n_calls;
    sd_out[1] = (double)sd.n_bad_bracket;
    sd_out[2] = (double)sd.n_iter_cap;
    sd_out[3] = sd.max_root_err;
    free(q);
}

/* ----------------------------------------------------------------------------
 * Pillar 1E: Effective-Theory Two-Body Symplectic Check (Both Body A & Body B)
 *            (mu_K^micro, kappa_K^micro, m_eff^2) — Zero Hand-Inserted Values!
 *   1D periodic ring of length L with two independent SU(2)-tangent scalar wavepacket
 *   flavors (phi_A, pi_A) and (phi_B, pi_B) coupled to dynamical bond stiffness K[y]:
 *     H = sum_y [ 0.5*(pi_A^2 + pi_B^2) + 0.5*K[y]*((d phi_A)^2 + (d phi_B)^2)
 *                 + 0.5*m_p^2*(phi_A^2 + phi_B^2) ]
 *       + sum_y [ Pi_K[y]^2 / (2*mu_K) + 0.5*kappa_K*(K[y+1]-K[y])^2 + 0.5*m_eff_sq*(K[y]-K_eq)^2 ]
 *   Exact symplectic Velocity-Verlet / Strang evolution! Exact spectral quasimomentum:
 *     P_A = -sum_y pi_A * D_spec(phi_A), P_B = -sum_y pi_B * D_spec(phi_B), P_K = -sum_y Pi_K * D_spec(K).
 *   When living_K == 0, K[y] === K_eq clamped (Pi_K === 0 -> momentum closure breaks!).
 * ---------------------------------------------------------------------------- */
void p1_twobody_micro_recoil(
    int L, double K_eq, double mu_K, double kappa_K, double m_eff_sq, double m_p_sq,
    int living_K, int n_steps, double dt,
    double *phiA, double *piA, double *phiB, double *piB, double *K_arr, double *Pi_arr,
    double *diag_out /* [4]: H0, H1, max_dH_rel, min_K */
) {
    double *fA = (double *)malloc(sizeof(double) * (size_t)L);
    double *fB = (double *)malloc(sizeof(double) * (size_t)L);
    double *fK = (double *)malloc(sizeof(double) * (size_t)L);

    double H0 = 0.0, max_dH_rel = 0.0, min_K = K_eq;
    for (int step = 0; step <= n_steps; ++step) {
        /* Compute exact Hamiltonian & forces */
        double H = 0.0;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            int ym = (y == 0) ? L - 1 : y - 1;
            double dAp = phiA[yp] - phiA[y], dAm = phiA[y] - phiA[ym];
            double dBp = phiB[yp] - phiB[y], dBm = phiB[y] - phiB[ym];
            double dKp = K_arr[yp] - K_arr[y], dKm = K_arr[y] - K_arr[ym];
            double dk0 = K_arr[y] - K_eq;
            if (K_arr[y] < min_K) min_K = K_arr[y];
            H += 0.5 * (piA[y]*piA[y] + piB[y]*piB[y])
               + 0.5 * K_arr[y] * (dAp*dAp + dBp*dBp)
               + 0.5 * m_p_sq * (phiA[y]*phiA[y] + phiB[y]*phiB[y]);
            if (living_K) {
                H += 0.5 * Pi_arr[y]*Pi_arr[y] / mu_K
                   + 0.5 * kappa_K * dKp*dKp
                   + 0.5 * m_eff_sq * dk0*dk0;
            }
            /* Exact forces: -dH/dphiA[y], -dH/dphiB[y], -dH/dK[y] */
            fA[y] = K_arr[y] * dAp - K_arr[ym] * dAm - m_p_sq * phiA[y];
            fB[y] = K_arr[y] * dBp - K_arr[ym] * dBm - m_p_sq * phiB[y];
            fK[y] = -0.5 * (dAp*dAp + dBp*dBp) + kappa_K * (dKp - dKm) - m_eff_sq * dk0;
        }
        if (step == 0) {
            H0 = H;
        } else {
            double rel = fabs(H - H0) / (fabs(H0) + 1e-30);
            if (rel > max_dH_rel) max_dH_rel = rel;
        }
        if (step == n_steps) {
            diag_out[0] = H0;
            diag_out[1] = H;
            diag_out[2] = max_dH_rel;
            diag_out[3] = min_K;
            break;
        }
        /* Velocity Verlet step */
        for (int y = 0; y < L; ++y) {
            piA[y] += 0.5 * dt * fA[y];
            piB[y] += 0.5 * dt * fB[y];
            if (living_K) Pi_arr[y] += 0.5 * dt * fK[y];
            phiA[y] += dt * piA[y];
            phiB[y] += dt * piB[y];
            if (living_K) K_arr[y] += dt * (Pi_arr[y] / mu_K);
        }
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            int ym = (y == 0) ? L - 1 : y - 1;
            double dAp = phiA[yp] - phiA[y], dAm = phiA[y] - phiA[ym];
            double dBp = phiB[yp] - phiB[y], dBm = phiB[y] - phiB[ym];
            double dKp = K_arr[yp] - K_arr[y], dKm = K_arr[y] - K_arr[ym];
            double dk0 = K_arr[y] - K_eq;
            fA[y] = K_arr[y] * dAp - K_arr[ym] * dAm - m_p_sq * phiA[y];
            fB[y] = K_arr[y] * dBp - K_arr[ym] * dBm - m_p_sq * phiB[y];
            fK[y] = -0.5 * (dAp*dAp + dBp*dBp) + kappa_K * (dKp - dKm) - m_eff_sq * dk0;
        }
        for (int y = 0; y < L; ++y) {
            piA[y] += 0.5 * dt * fA[y];
            piB[y] += 0.5 * dt * fB[y];
            if (living_K) Pi_arr[y] += 0.5 * dt * fK[y];
        }
    }
    free(fA); free(fB); free(fK);
}

/* ----------------------------------------------------------------------------
 * Pillar 2A: Compact Tidal-Free SU(2) Tangent Cavity Clock (Verlet + Internal Zero-Crossings)
 *   H = 0.5 * sum_i Z_i * p_i^2 + 0.5 * sum_<ij> s_e * (phi_i - phi_j)^2 + 0.5 * sum_i mu2_i * phi_i^2
 *   where Z_i = s_site_i (living reciprocal inertia: dual metric!) or Z_i === 1 (frozen-inertia lapse!).
 *   Returns exact internal frequency omega_int measured strictly from positive-going zero crossings
 *   of the center-site cavity amplitude phi[center_idx], plus modified Verlet energy drift.
 * ---------------------------------------------------------------------------- */
void p2_compact_cavity_verlet(
    int L, const double *s3, const double *Z_site, const double *mu2_site,
    const double *phi0, int center_idx, double dt, int n_steps,
    double *out /* [4]: omega_int, n_cross, Hmod_drift, max_amp */
) {
    const int N = L * L * L;
    double *phi = (double *)malloc(sizeof(double) * (size_t)N);
    double *p = (double *)calloc((size_t)N, sizeof(double));
    double *f = (double *)malloc(sizeof(double) * (size_t)N);
    memcpy(phi, phi0, sizeof(double) * (size_t)N);

    double H0 = 0.0, max_Hdrift = 0.0, max_amp = 0.0;
    double prev_val = phi[center_idx];
    double t_first = -1.0, t_last = -1.0;
    int n_cross = 0;

    for (int step = 0; step <= n_steps; ++step) {
        double H = 0.0;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                for (int z = 0; z < L; ++z) {
                    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                    int i = idx3(x, y, z, L, L);
                    int ixp = idx3(xp, y, z, L, L), ixm = idx3(xm, y, z, L, L);
                    int iyp = idx3(x, yp, z, L, L), iym = idx3(x, ym, z, L, L);
                    int izp = idx3(x, y, zp, L, L), izm = idx3(x, y, zm, L, L);
                    double ph = phi[i];
                    double dxp = phi[ixp] - ph, dxm = ph - phi[ixm];
                    double dyp = phi[iyp] - ph, dym = ph - phi[iym];
                    double dzp = phi[izp] - ph, dzm = ph - phi[izm];
                    double sxp = s3[3*i + 0], sxm = s3[3*ixm + 0];
                    double syp = s3[3*i + 1], sym = s3[3*iym + 1];
                    double szp = s3[3*i + 2], szm = s3[3*izm + 2];
                    f[i] = (sxp*dxp - sxm*dxm) + (syp*dyp - sym*dym) + (szp*dzp - szm*dzm) - mu2_site[i]*ph;
                    H += 0.5 * Z_site[i] * p[i]*p[i]
                       + 0.5 * (sxp*dxp*dxp + syp*dyp*dyp + szp*dzp*dzp)
                       + 0.5 * mu2_site[i] * ph * ph;
                }
            }
        }
        if (step == 0) {
            H0 = H;
        }
        double cur = phi[center_idx];
        if (fabs(cur) > max_amp) max_amp = fabs(cur);
        if (step > 0 && prev_val <= 0.0 && cur > 0.0) {
            double frac = -prev_val / (cur - prev_val);
            double tc = ((double)(step - 1) + frac) * dt;
            if (n_cross == 0) t_first = tc;
            t_last = tc;
            n_cross++;
        }
        prev_val = cur;
        if (step == n_steps) break;

        for (int i = 0; i < N; ++i) p[i] += 0.5 * dt * f[i];
        for (int i = 0; i < N; ++i) phi[i] += dt * Z_site[i] * p[i];
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                for (int z = 0; z < L; ++z) {
                    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                    int i = idx3(x, y, z, L, L);
                    int ixp = idx3(xp, y, z, L, L), ixm = idx3(xm, y, z, L, L);
                    int iyp = idx3(x, yp, z, L, L), iym = idx3(x, ym, z, L, L);
                    int izp = idx3(x, y, zp, L, L), izm = idx3(x, y, zm, L, L);
                    double ph = phi[i];
                    f[i] = (s3[3*i+0]*(phi[ixp]-ph) - s3[3*ixm+0]*(ph-phi[ixm]))
                         + (s3[3*i+1]*(phi[iyp]-ph) - s3[3*iym+1]*(ph-phi[iym]))
                         + (s3[3*i+2]*(phi[izp]-ph) - s3[3*izm+2]*(ph-phi[izm]))
                         - mu2_site[i]*ph;
                }
            }
        }
        for (int i = 0; i < N; ++i) p[i] += 0.5 * dt * f[i];
    }

    /* Recompute exact harmonic shadow Hamiltonian drift cleanly at step 0 vs step n_steps */
    double fMf0 = 0.0, fMf1 = 0.0, H1 = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int i = idx3(x, y, z, L, L);
                int ixp = idx3(xp, y, z, L, L), ixm = idx3(xm, y, z, L, L);
                int iyp = idx3(x, yp, z, L, L), iym = idx3(x, ym, z, L, L);
                int izp = idx3(x, y, zp, L, L), izm = idx3(x, y, zm, L, L);
                double ph0 = phi0[i];
                double f0 = (s3[3*i+0]*(phi0[ixp]-ph0) - s3[3*ixm+0]*(ph0-phi0[ixm]))
                          + (s3[3*i+1]*(phi0[iyp]-ph0) - s3[3*iym+1]*(ph0-phi0[iym]))
                          + (s3[3*i+2]*(phi0[izp]-ph0) - s3[3*izm+2]*(ph0-phi0[izm]))
                          - mu2_site[i]*ph0;
                fMf0 += Z_site[i] * f0 * f0;

                double ph = phi[i];
                double dxp = phi[ixp]-ph, dyp = phi[iyp]-ph, dzp = phi[izp]-ph;
                H1 += 0.5 * Z_site[i] * p[i]*p[i]
                    + 0.5 * (s3[3*i+0]*dxp*dxp + s3[3*i+1]*dyp*dyp + s3[3*i+2]*dzp*dzp)
                    + 0.5 * mu2_site[i] * ph * ph;
                fMf1 += Z_site[i] * f[i] * f[i];
            }
        }
    }
    double Hmod0 = H0 - 0.125 * dt * dt * fMf0;
    double Hmod1 = H1 - 0.125 * dt * dt * fMf1;
    max_Hdrift = fabs(Hmod1 - Hmod0) / (fabs(Hmod0) + 1e-30);

    double omega_int = (n_cross >= 2 && t_last > t_first)
                     ? (2.0 * M_PI * (double)(n_cross - 1) / (t_last - t_first))
                     : 0.0;
    out[0] = omega_int;
    out[1] = (double)n_cross;
    out[2] = max_Hdrift;
    out[3] = max_amp;
    free(phi); free(p); free(f);
}

/* ----------------------------------------------------------------------------
 * Pillar 2B: Independent Full Nonlinear S^3 Geodesic Clock (|q| === 1, ZERO Linearization!)
 *   H(q, p) = 0.5 * Z_site * |p|^2 + 0.5 * mu_C^2 * (1 - q_0^2),  q in S^3, p . q = 0.
 *   Starts at q = (cos(theta0), sin(theta0), 0, 0), p = (0, 0, p_phi0, 0) -> pure nonlinear
 *   S^3 circular-orbit / Larmor geodesic precession at exact internal angular rate omega_int!
 *   Reads proper time strictly from accumulated internal azimuthal phase winding
 *   Delta Phi = sum atan2(q1*q2' - q2*q1', q1*q1' + q2*q2') / (2 pi)!
 * ---------------------------------------------------------------------------- */
void p2_nonlinear_s3_geodesic_clock(
    double Z_site, double mu_C_sq, double theta0, double dt, int n_steps,
    double *out /* [4]: omega_int, n_windings, dH_rel, max_norm_err */
) {
    /* Exact circular S^3 orbit condition on latitude theta0:
     *   For q(t) = (cos th, sin th cos(w t), sin th sin(w t), 0):
     *   Geodesic acceleration along theta balanced by potential mu_C^2 cos(th) sin(th):
     *   d/dt(Z^-1 dth/dt) = (w^2 / Z) cos(th) sin(th) - mu_C^2 cos(th) sin(th) = 0
     *   ==> EXACT nonlinear circular precession frequency w_exact = sqrt(Z * mu_C^2)!!
     *   (INDEPENDENT of amplitude theta0 for this S^3 potential! Verify numerically with full
     *    nonlinear S^3 geodesic Strang integration, reading phase strictly from (q1, q2)!) */
    double w_init = sqrt(Z_site * mu_C_sq);
    double q[4] = { cos(theta0), sin(theta0), 0.0, 0.0 };
    double p[4] = { 0.0, 0.0, (w_init / Z_site) * sin(theta0), 0.0 };

    double H0 = 0.5 * Z_site * (p[0]*p[0]+p[1]*p[1]+p[2]*p[2]+p[3]*p[3])
              + 0.5 * mu_C_sq * (1.0 - q[0]*q[0]);
    double max_dH = 0.0, max_nerr = 0.0;
    double phi_acc = 0.0;

    for (int step = 0; step < n_steps; ++step) {
        double q1_prev = q[1], q2_prev = q[2];
        /* Kick half: F = (mu_C^2 * q[0], 0, 0, 0), projected tangent to q */
        double f0 = mu_C_sq * q[0];
        double dot = f0 * q[0];
        p[0] += 0.5 * dt * (f0 - dot * q[0]);
        p[1] += 0.5 * dt * (-dot * q[1]);
        p[2] += 0.5 * dt * (-dot * q[2]);
        p[3] += 0.5 * dt * (-dot * q[3]);
        double pd = p[0]*q[0] + p[1]*q[1] + p[2]*q[2] + p[3]*q[3];
        for (int a = 0; a < 4; ++a) p[a] -= pd * q[a];

        /* Exact S^3 geodesic drift with velocity v = Z_site * p */
        double pn = sqrt(p[0]*p[0] + p[1]*p[1] + p[2]*p[2] + p[3]*p[3]);
        double ang = dt * Z_site * pn;
        double c = cos(ang), sn = sin(ang);
        double s_over = (pn > 1e-12) ? (sn / pn) : (dt * Z_site);
        double qn[4], pn_new[4];
        for (int a = 0; a < 4; ++a) {
            qn[a] = c * q[a] + s_over * p[a];
            pn_new[a] = -pn * sn * q[a] + c * p[a];
        }
        double norm = sqrt(qn[0]*qn[0] + qn[1]*qn[1] + qn[2]*qn[2] + qn[3]*qn[3]);
        double inv = 1.0 / norm;
        for (int a = 0; a < 4; ++a) q[a] = qn[a] * inv;
        pd = pn_new[0]*q[0] + pn_new[1]*q[1] + pn_new[2]*q[2] + pn_new[3]*q[3];
        for (int a = 0; a < 4; ++a) p[a] = pn_new[a] - pd * q[a];

        /* Kick half */
        f0 = mu_C_sq * q[0];
        dot = f0 * q[0];
        p[0] += 0.5 * dt * (f0 - dot * q[0]);
        p[1] += 0.5 * dt * (-dot * q[1]);
        p[2] += 0.5 * dt * (-dot * q[2]);
        p[3] += 0.5 * dt * (-dot * q[3]);
        pd = p[0]*q[0] + p[1]*q[1] + p[2]*q[2] + p[3]*q[3];
        for (int a = 0; a < 4; ++a) p[a] -= pd * q[a];

        /* Accumulate internal azimuthal winding angle on S^3 (q1, q2) plane */
        double cr = q1_prev * q[2] - q2_prev * q[1];
        double dt_dot = q1_prev * q[1] + q2_prev * q[2];
        phi_acc += atan2(cr, dt_dot);

        double nerr = fabs(q[0]*q[0] + q[1]*q[1] + q[2]*q[2] + q[3]*q[3] - 1.0);
        if (nerr > max_nerr) max_nerr = nerr;
        if ((step + 1) % 25 == 0 || step + 1 == n_steps) {
            double H = 0.5 * Z_site * (p[0]*p[0]+p[1]*p[1]+p[2]*p[2]+p[3]*p[3])
                     + 0.5 * mu_C_sq * (1.0 - q[0]*q[0]);
            double rel = fabs(H - H0) / (fabs(H0) + 1e-30);
            if (rel > max_dH) max_dH = rel;
        }
    }

    double T_tot = (double)n_steps * dt;
    out[0] = phi_acc / T_tot;
    out[1] = phi_acc / (2.0 * M_PI);
    out[2] = max_dH;
    out[3] = max_nerr;
}

/* ----------------------------------------------------------------------------
 * Pillar 2C: Operational Planar Wave Propagation Speed Probe (Real-Time Verlet)
 *   Extracts the actual heterogeneous 2D periodic (x, z) sheet at y = y_probe of the
 *   3D living bowl with bond stiffnesses sx, sz and site inertia Z_site (Z = s living
 *   vs Z === 1 frozen inertia). Evolves a massless plane wave phi(x,z,0) = cos(2*pi*x/L)
 *   symplectically and extracts operational wave speed c_prop = omega_wave / (2*sin(pi/L))
 *   strictly from positive-going zero-crossings (ZERO algebraic sqrt(s*Z) substitution!).
 * ---------------------------------------------------------------------------- */
void p2_planar_wave_speed_verlet(
    int L, const double *s3, const double *Z_site, int y_probe,
    double dt, int n_steps,
    double *out /* [4]: c_prop, omega_wave, n_cross, Hmod_drift */
) {
    const int N2 = L * L;
    const double k0 = 2.0 * M_PI / (double)L;
    const double khat = 2.0 * sin(0.5 * k0);

    double *sx = (double *)malloc(sizeof(double) * (size_t)N2);
    double *sz = (double *)malloc(sizeof(double) * (size_t)N2);
    double *Zv = (double *)malloc(sizeof(double) * (size_t)N2);
    double *phi = (double *)malloc(sizeof(double) * (size_t)N2);
    double *phi0 = (double *)malloc(sizeof(double) * (size_t)N2);
    double *p = (double *)calloc((size_t)N2, sizeof(double));
    double *f = (double *)malloc(sizeof(double) * (size_t)N2);
    double *ck = (double *)malloc(sizeof(double) * (size_t)L);

    int yp = ((y_probe % L) + L) % L;
    for (int x = 0; x < L; ++x) {
        ck[x] = cos(k0 * (double)x);
        for (int z = 0; z < L; ++z) {
            int i3 = idx3(x, yp, z, L, L);
            int i2 = x * L + z;
            sx[i2] = s3[3*i3 + 0];
            sz[i2] = s3[3*i3 + 2];
            Zv[i2] = Z_site[i3];
            phi[i2] = ck[x];
            phi0[i2] = ck[x];
        }
    }

    double H0 = 0.0, fMf0 = 0.0;
    double prev_proj = 0.0;
    for (int x = 0; x < L; ++x)
        for (int z = 0; z < L; ++z) prev_proj += phi[x*L + z] * ck[x];

    double t_first = -1.0, t_last = -1.0;
    int n_cross = 0;
    for (int step = 0; step <= n_steps; ++step) {
        double H = 0.0, fMf = 0.0;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int i = x * L + z;
                int ixp = xp * L + z, ixm = xm * L + z;
                int izp = x * L + zp, izm = x * L + zm;
                double ph = phi[i];
                double dxp = phi[ixp] - ph, dxm = ph - phi[ixm];
                double dzp = phi[izp] - ph, dzm = ph - phi[izm];
                f[i] = (sx[i]*dxp - sx[ixm]*dxm) + (sz[i]*dzp - sz[izm]*dzm);
                if (step == 0 || step == n_steps) {
                    H += 0.5 * Zv[i] * p[i]*p[i] + 0.5 * (sx[i]*dxp*dxp + sz[i]*dzp*dzp);
                    fMf += Zv[i] * f[i]*f[i];
                }
            }
        }
        if (step == 0) {
            H0 = H;
            fMf0 = fMf;
        }
        double proj = 0.0;
        for (int x = 0; x < L; ++x)
            for (int z = 0; z < L; ++z) proj += phi[x*L + z] * ck[x];
        if (step > 0 && prev_proj <= 0.0 && proj > 0.0) {
            double frac = -prev_proj / (proj - prev_proj);
            double tc = ((double)(step - 1) + frac) * dt;
            if (n_cross == 0) t_first = tc;
            t_last = tc;
            n_cross++;
        }
        prev_proj = proj;
        if (step == n_steps) {
            double Hmod0 = H0 - 0.125 * dt * dt * fMf0;
            double Hmod1 = H - 0.125 * dt * dt * fMf;
            double omega_w = (n_cross >= 2 && t_last > t_first)
                           ? (2.0 * M_PI * (double)(n_cross - 1) / (t_last - t_first))
                           : 0.0;
            out[0] = omega_w / khat;
            out[1] = omega_w;
            out[2] = (double)n_cross;
            out[3] = fabs(Hmod1 - Hmod0) / (fabs(Hmod0) + 1e-30);
            break;
        }
        for (int i = 0; i < N2; ++i) p[i] += 0.5 * dt * f[i];
        for (int i = 0; i < N2; ++i) phi[i] += dt * Zv[i] * p[i];
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int i = x * L + z;
                double ph = phi[i];
                f[i] = (sx[i]*(phi[xp*L+z]-ph) - sx[xm*L+z]*(ph-phi[xm*L+z]))
                     + (sz[i]*(phi[x*L+zp]-ph) - sz[x*L+zm]*(ph-phi[x*L+zm]));
            }
        }
        for (int i = 0; i < N2; ++i) p[i] += 0.5 * dt * f[i];
    }

    free(sx); free(sz); free(Zv); free(phi); free(phi0); free(p); free(f); free(ck);
}
"""


def build_cb13_lib(cache_dir: Path | None = None) -> tuple[ctypes.CDLL, str]:
    """Compile combined `su2_engine.C99_SRC + C99_CB13_SRC` with strict IEEE-754 C99."""
    full_src = C99_SRC + "\n" + C99_CB13_SRC
    src_sha = sha256(full_src.encode("utf-8")).hexdigest()
    out_dir = cache_dir if cache_dir is not None else (Path(tempfile.gettempdir()) / "cb13_c99_cache")
    out_dir.mkdir(parents=True, exist_ok=True)
    so_path = out_dir / f"libcb13_{src_sha[:16]}.so"
    if not so_path.exists():
        c_path = out_dir / f"libcb13_{src_sha[:16]}.c"
        c_path.write_text(full_src, encoding="utf-8")
        cmd = [
            "clang", "-O3", "-std=c99", "-Wall", "-Wextra", "-Werror",
            "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path),
        ]
        subprocess.run(cmd, check=True)
    lib = ctypes.CDLL(str(so_path))
    _bind_signatures(lib)
    return lib, src_sha


def _bind_signatures(lib: ctypes.CDLL) -> None:
    dptr = ctypes.POINTER(ctypes.c_double)
    u32 = ctypes.c_uint32
    i32 = ctypes.c_int
    f64 = ctypes.c_double

    # Inherited from su2_engine
    lib.sample_su2_calib_and_helicity.argtypes = [
        i32, f64, i32, i32, i32, i32, u32, u32,
        dptr, dptr, dptr, dptr, dptr, dptr, dptr, dptr,
    ]
    lib.sample_su2_calib_and_helicity.restype = None

    lib.run_su2_living_bowl.argtypes = [
        i32, f64, f64, f64, dptr,
        i32, i32, i32, i32, i32, f64,
        u32, u32, dptr, dptr,
    ]
    lib.run_su2_living_bowl.restype = None

    # New CB-013 kernels
    iptr = ctypes.POINTER(ctypes.c_int)
    lib.p1_cubic_langevin_susceptibility.argtypes = [
        i32, i32, i32, f64, f64, f64, f64,
        f64, i32, f64, f64, f64,
        i32, i32, i32, f64, i32,
        u32, u32, u32, dptr,
    ]
    lib.p1_cubic_langevin_susceptibility.restype = None

    lib.p1_cubic_fdt_susc.argtypes = [
        i32, i32, i32, f64, f64, f64,
        i32, i32, i32, i32,
        i32, iptr,
        u32, u32, dptr, dptr,
    ]
    lib.p1_cubic_fdt_susc.restype = None

    lib.p1_fcc_fdt_susc.argtypes = [
        i32, f64, f64, f64,
        i32, i32, i32, i32,
        i32, i32,
        u32, u32, dptr, dptr,
    ]
    lib.p1_fcc_fdt_susc.restype = None

    lib.p1_cubic_langevin_ringdown.argtypes = [
        i32, i32, i32, f64, f64, f64, f64,
        f64, i32, f64,
        i32, i32, i32, f64, i32,
        u32, u32, u32, dptr, dptr,
    ]
    lib.p1_cubic_langevin_ringdown.restype = None

    lib.p1_cubic_live_twobody_mediation.argtypes = [
        i32, i32, i32, f64, f64, f64, f64,
        f64, dptr,
        i32, i32, i32, f64, i32,
        u32, u32, u32, dptr, dptr,
    ]
    lib.p1_cubic_live_twobody_mediation.restype = None

    lib.p1_twobody_micro_recoil.argtypes = [
        i32, f64, f64, f64, f64, f64,
        i32, i32, f64,
        dptr, dptr, dptr, dptr, dptr, dptr, dptr,
    ]
    lib.p1_twobody_micro_recoil.restype = None

    lib.p2_compact_cavity_verlet.argtypes = [
        i32, dptr, dptr, dptr, dptr, i32, f64, i32, dptr,
    ]
    lib.p2_compact_cavity_verlet.restype = None

    lib.p2_nonlinear_s3_geodesic_clock.argtypes = [
        f64, f64, f64, f64, i32, dptr,
    ]
    lib.p2_nonlinear_s3_geodesic_clock.restype = None

    lib.p2_planar_wave_speed_verlet.argtypes = [
        i32, dptr, dptr, i32, f64, i32, dptr,
    ]
    lib.p2_planar_wave_speed_verlet.restype = None
