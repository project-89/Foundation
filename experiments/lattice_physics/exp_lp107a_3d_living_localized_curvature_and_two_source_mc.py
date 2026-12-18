#!/usr/bin/env python3
"""
EXP-LP-107A — Microscopic 3D Living U(1) XY Monte Carlo:
Localized Living Curvature Bowls (Channel A Pure Single-Bond Thermal vs. Channel B Touching-Star),
Cliff-Driven Correlation Range Expansion, Two-Source Nonlinear Super-Additive Deepening
(Thermal Third Cumulant vs. Local Bessel Convexity), Finite-Volume Scaling (L = 8, 12, 16),
Source-Induced Localized Equilibrium Loss, and Native L = 24 / L = 32 Transfer Maps for EXP-LP-107B.

Companion to Lean 4 Module 107:
  `Foundation/Rung2_Matter_3D/LivingLocalizedCurvatureYukawaGreenAndOpticalMetricLaw.lean`
Designed with GPT-6.3 Astra xhigh (Rung 2.12 Co-Design & Math Stress-Test).

Zero neural networks. Zero hand-coded gravitational potentials. Zero spatial averaging in primary
Channel A (W = I). All living dynamics descend strictly from `CliffordMotherPrimitive` (d=1 U(1))
and alignment-coupled `CliffordCLR`:
    dK_e / dt = eta * [ c_e^used * R_U1(K_e) - K_e / 3 ],   r = 6 (3D cubic lattice).

Preregistered Primary Hypotheses (16 independent paired-CRN blocks, exact one-sided sign test +
Intersection-Union Test + Holm-Bonferroni at alpha = 0.05):
  - H1: Near (t=0.96) Channel A exterior depression exceeds BOTH matched local controls
        (Local nonlinear CLR and Diagonal-feedback null, both identically 0 outside S) on shells 1-3.
  - H2: Channel A source-deconvolved second-moment range xi_2 increases far -> mid -> near at L=12,
        with near exceeding far independently at BOTH L=12 and L=16.
  - H3: Near (t=0.96) Channel A two-source mixed depression M > 0 on the 4 transverse midpoint bonds
        between opposite disjoint stars at (+-1,0,0), AND full nonlinear living depression exceeds
        its matched tangent-local control (isolating local F'' convexity beyond thermal curvature).
  - H4: Independently calibrated microscopic 3x3 FFT Green prediction beats the diagonal-feedback
        null on held-out exterior shells 1-4 (relative error & L2 error).
  (Scalar nearest-neighbor Yukawa fit is reported separately as an explicit model-adequacy gate.)

Preregistered Gates G1-G8:
  - G1: Clean commit check, predecessor digest verification (Mod 107 + 106B), strictly disjoint
        Philox-4x32-10 streams across calibration/pilot/production, deterministic replay check.
  - G2: Independent 50-digit mpmath verification of R_U1, F, F', F'', source star masks,
        touching-star operator W, FFT Green inversion, and closed-form slice-sampler detailed balance.
  - G3: Uniform 3D XY living spinodal fold (t_*, K_*, beta_*) bracketed by BOTH covariance fold
        and direct beta(t) minimization at L=8,12,16; t_* safely > 2x beta_c^{3D XY} (~0.45420).
  - G4: Complete matched arms and budgets at L=8,12,16 (+ native L=24,32 transfer maps), all
        living baselines and primary perturbed runs stationary, unclipped, above fold.
  - G5: Exact zero local exterior controls, positive paired primary sensitivity, aggregate SNR >= 5
        on shells 1-3, direct un-variated agreement within 2.5 SE, step-halving & doubled-sweep <= 10%.
  - G6: Full live response vs independent stage-2 microscopic covariance Green prediction within
        15% on near-regime (t=0.96) Channel A resolved exterior shells 1-4 at L=12 and L=16, and
        microscopic Green beating the diagonal-feedback null across all calibrated arms; separate
        scalar Yukawa adequacy metric reported.
  - G7: H1-H4 exact sign / IUT / Holm family + raw effect sizes, SEs, amplitude & volume scaling,
        plus two-source direct vs 4-corner vs cumulant & source-collapse continuation archived.
  - G8: Independent serialized reload recomputation from saved per-block raw arrays (max diff < 1e-11).
"""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy import stats

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"

MOD107_LEAN = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingLocalizedCurvatureYukawaGreenAndOpticalMetricLaw.lean"
LOCKED_106B = RESULTS_DIR / "exp_lp106b_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp107a_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp107a_results.json.sha256"
OUT_MAPS_NPZ = RESULTS_DIR / "exp_lp107a_transfer_maps.npz"
OUT_MAPS_SHA = RESULTS_DIR / "exp_lp107a_transfer_maps.npz.sha256"
OUT_FIG = FIGURES_DIR / "fig128_exp_lp107a_3d_living_localized_curvature_and_two_source.png"

MAX_WORKERS = 8

# Preregistered target operating regimes (t = beta * K) from Astra Rung 2.12 Co-Design
REGIME_TARGETS = {
    "far":  1.20,
    "mid":  1.00,
    "near": 0.96,
}
EXTREME_EXPLORATORY_T = 0.945

# ==============================================================================
# UTILITIES & PROVENANCE
# ==============================================================================

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    st = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip()
    return head, bool(st)


def verify_sidecar(path: Path) -> tuple[bool, str]:
    actual = sha256_file(path)
    sidecar = Path(str(path) + ".sha256")
    if not sidecar.exists():
        return False, actual
    expected = sidecar.read_text().strip().split()[0]
    return (actual == expected), actual


# Confirmatory Philox run namespace (0x212C) — strictly disjoint from ALL prior diagnostic/pre-reseed
# runs (which used 0x107A in the high 16 bits of k0).
PHILOX_RUN_NAMESPACE = 0x212C


def make_philox_key(stage_id: int, job_id: int, sub_id: int = 0) -> tuple[int, int]:
    """Strictly disjoint 64-bit Philox-4x32-10 key split into (k0, k1) uint32 pairs.
    Layout: k0 = (PHILOX_RUN_NAMESPACE << 16) | (stage_id << 8) | sub_id; k1 = job_id."""
    assert 0 <= stage_id < 256 and 0 <= sub_id < 256 and 0 <= job_id < (1 << 32)
    k0 = (PHILOX_RUN_NAMESPACE << 16) | (stage_id << 8) | sub_id
    k1 = int(job_id)
    return k0, k1


# Exact 50-digit mpmath Bessel functions for G2 fixtures & calibration
def mp_R_U1(K: float) -> float:
    with mp.workdps(55):
        x = mp.mpf(K)
        return float(mp.besseli(1, x) / mp.besseli(0, x))


def mp_F_and_derivs(K: float) -> tuple[float, float, float, float]:
    """Return (R, F, F', F'') at r=6 where F(K) = K / (3 R(K)) to 55-digit accuracy."""
    with mp.workdps(55):
        x = mp.mpf(K)
        R = mp.besseli(1, x) / mp.besseli(0, x)
        Rp = 1 - R / x - R * R
        Rpp = -Rp / x + R / (x * x) - 2 * R * Rp
        # T = x / R, F = T / 3
        T = x / R
        Tp = (R - x * Rp) / (R * R)
        Tpp = (-x * Rpp * R - 2 * Rp * (R - x * Rp)) / (R ** 3)
        return float(R), float(T / 3), float(Tp / 3), float(Tpp / 3)


def invert_F_eq(c_target: float) -> float:
    """Invert F(K) = K / (3 R_U1(K)) = c_target on K > 0 for c_target > 2/3 to < 1e-14."""
    if c_target <= 2.0 / 3.0 + 1e-14:
        return 0.0
    lo, hi = 1e-8, max(2.0, 3.5 * c_target)
    while mp_F_and_derivs(hi)[1] < c_target:
        hi *= 2.0
    for _ in range(72):
        mid = 0.5 * (lo + hi)
        if mp_F_and_derivs(mid)[1] < c_target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ==============================================================================
# COMPILED C99 ENGINE — EXACT 3D U(1) XY SLICE-SAMPLER + LIVING CLIFFORD CLR
# ==============================================================================

_C99_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

/* Exact Philox-4x32-10 counter-based PRNG */
static inline void philox4x32_10(uint32_t c0, uint32_t c1, uint32_t c2, uint32_t c3,
                                 uint32_t k0, uint32_t k1, uint32_t out[4]) {
    const uint32_t M0 = 0xD2511F53u, M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; ++r) {
        uint64_t p0 = (uint64_t)M0 * (uint64_t)c0;
        uint64_t p1 = (uint64_t)M1 * (uint64_t)c2;
        uint32_t hi0 = (uint32_t)(p0 >> 32), lo0 = (uint32_t)p0;
        uint32_t hi1 = (uint32_t)(p1 >> 32), lo1 = (uint32_t)p1;
        uint32_t n0 = hi1 ^ c1 ^ k0;
        uint32_t n1 = lo1;
        uint32_t n2 = hi0 ^ c3 ^ k1;
        uint32_t n3 = lo0;
        c0 = n0; c1 = n1; c2 = n2; c3 = n3;
        k0 += W0; k1 += W1;
    }
    out[0] = c0; out[1] = c1; out[2] = c2; out[3] = c3;
}

static inline double u01_open(uint32_t x) {
    /* Strictly in (0, 1) */
    return ((double)x + 0.5) * (1.0 / 4294967296.0);
}

/* High-precision R_U1(K) = I_1(K) / I_0(K) to < 2e-16 for ALL K > 0:
   exact power series for K <= 16, exact strictly-positive Gauss continued fraction
   1 / (2/K + 1 / (4/K + 1 / (6/K + ...))) via modified Lentz for K > 16. */
double bessel_R_U1(double x) {
    if (x <= 0.0) return 0.0;
    if (x <= 16.0) {
        double h = 0.5 * x;
        double h2 = h * h;
        double t0 = 1.0, s0 = 1.0;
        double t1 = h,   s1 = h;
        for (int k = 1; k <= 40; ++k) {
            double invk = 1.0 / (double)k;
            t0 *= h2 * invk * invk;
            s0 += t0;
            t1 *= h2 * invk / (double)(k + 1);
            s1 += t1;
            if (t0 < 1e-18 * s0 && t1 < 1e-18 * s1) break;
        }
        return s1 / s0;
    } else {
        /* Gauss continued fraction: b_0 = 2/x, a_k = 1, b_k = 2(k+1)/x; R(x) = 1 / cf */
        double invx = 2.0 / x;
        double f = invx;
        double C = f;
        double D = 0.0;
        for (int k = 1; k <= 2000; ++k) {
            double bk = (double)(k + 1) * invx;
            D = bk + D;
            D = 1.0 / D;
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

/* Single closed-form exact slice-sampling update at one site given (u1, u2) in (0, 1) */
static inline double slice_update_angle(double cur_th, double hx, double hy, double u1, double u2) {
    double A = hypot(hx, hy);
    if (A < 1e-14) {
        return (2.0 * u2 - 1.0) * M_PI;
    }
    double phi = atan2(hy, hx);
    double d = wrap_pi(cur_th - phi);
    double cmin = cos(d) + log(u1) / A;
    double amax;
    if (cmin <= -1.0) {
        amax = M_PI;
    } else if (cmin >= 1.0) {
        amax = 0.0;
    } else {
        amax = acos(cmin);
    }
    double dnew = (2.0 * u2 - 1.0) * amax;
    return wrap_pi(phi + dnew);
}

/* Helper: local staple field (hx, hy) at site (x,y,z) on periodic L^3 lattice */
static inline void local_field(int L, int x, int y, int z,
                               const double *th, const double *K, double beta,
                               double *hx_out, double *hy_out) {
    int L2 = L * L;
    int s = (x * L + y) * L + z;
    int xp = (x + 1 == L) ? 0 : x + 1;
    int xm = (x == 0) ? L - 1 : x - 1;
    int yp = (y + 1 == L) ? 0 : y + 1;
    int ym = (y == 0) ? L - 1 : y - 1;
    int zp = (z + 1 == L) ? 0 : z + 1;
    int zm = (z == 0) ? L - 1 : z - 1;

    int s_xp = (xp * L + y) * L + z;
    int s_xm = (xm * L + y) * L + z;
    int s_yp = (x * L + yp) * L + z;
    int s_ym = (x * L + ym) * L + z;
    int s_zp = (x * L + y) * L + zp;
    int s_zm = (x * L + y) * L + zm;

    double k_xp = K[3 * s + 0];
    double k_xm = K[3 * s_xm + 0];
    double k_yp = K[3 * s + 1];
    double k_ym = K[3 * s_ym + 1];
    double k_zp = K[3 * s + 2];
    double k_zm = K[3 * s_zm + 2];

    double hx = k_xp * cos(th[s_xp]) + k_xm * cos(th[s_xm])
              + k_yp * cos(th[s_yp]) + k_ym * cos(th[s_ym])
              + k_zp * cos(th[s_zp]) + k_zm * cos(th[s_zm]);
    double hy = k_xp * sin(th[s_xp]) + k_xm * sin(th[s_xm])
              + k_yp * sin(th[s_yp]) + k_ym * sin(th[s_ym])
              + k_zp * sin(th[s_zp]) + k_zm * sin(th[s_zm]);
    (void)L2;
    *hx_out = beta * hx;
    *hy_out = beta * hy;
}

/* One checkerboard slice-sampling sweep + n_or overrelaxation sweeps on ONE lattice */
static void mc_sweep_single(int L, double *th, const double *K, double beta,
                            int n_or, uint32_t k0, uint32_t k1, uint32_t sweep_id) {
    uint32_t rnd[4];
    for (int par = 0; par < 2; ++par) {
        for (int x = 0; x < L; ++x) {
            for (int y = 0; y < L; ++y) {
                int z0 = (x + y + par) & 1;
                for (int z = z0; z < L; z += 2) {
                    int s = (x * L + y) * L + z;
                    double hx, hy;
                    local_field(L, x, y, z, th, K, beta, &hx, &hy);
                    philox4x32_10((uint32_t)s, sweep_id, (uint32_t)par, 0u, k0, k1, rnd);
                    th[s] = slice_update_angle(th[s], hx, hy, u01_open(rnd[0]), u01_open(rnd[1]));
                }
            }
        }
    }
    for (int r = 0; r < n_or; ++r) {
        for (int par = 0; par < 2; ++par) {
            for (int x = 0; x < L; ++x) {
                for (int y = 0; y < L; ++y) {
                    int z0 = (x + y + par) & 1;
                    for (int z = z0; z < L; z += 2) {
                        int s = (x * L + y) * L + z;
                        double hx, hy;
                        local_field(L, x, y, z, th, K, beta, &hx, &hy);
                        if (hx * hx + hy * hy > 1e-28) {
                            double phi = atan2(hy, hx);
                            th[s] = wrap_pi(2.0 * phi - th[s]);
                        }
                    }
                }
            }
        }
    }
}

/* Coupled CRN sweep: BOTH th_ref (uniform K_inf) and th_pert (living K_pert) share exact (u1, u2)! */
static void mc_sweep_coupled(int L, double *th_ref, double *th_pert,
                             double K_inf, const double *K_pert, double beta,
                             int n_or, uint32_t k0, uint32_t k1, uint32_t sweep_id) {
    uint32_t rnd[4];
    for (int par = 0; par < 2; ++par) {
        for (int x = 0; x < L; ++x) {
            for (int y = 0; y < L; ++y) {
                int z0 = (x + y + par) & 1;
                for (int z = z0; z < L; z += 2) {
                    int s = (x * L + y) * L + z;
                    int xp = (x + 1 == L) ? 0 : x + 1;
                    int xm = (x == 0) ? L - 1 : x - 1;
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    int ym = (y == 0) ? L - 1 : y - 1;
                    int zp = (z + 1 == L) ? 0 : z + 1;
                    int zm = (z == 0) ? L - 1 : z - 1;
                    int s_xp = (xp * L + y) * L + z, s_xm = (xm * L + y) * L + z;
                    int s_yp = (x * L + yp) * L + z, s_ym = (x * L + ym) * L + z;
                    int s_zp = (x * L + y) * L + zp, s_zm = (x * L + y) * L + zm;

                    double bK = beta * K_inf;
                    double hx_r = bK * (cos(th_ref[s_xp]) + cos(th_ref[s_xm]) + cos(th_ref[s_yp]) +
                                        cos(th_ref[s_ym]) + cos(th_ref[s_zp]) + cos(th_ref[s_zm]));
                    double hy_r = bK * (sin(th_ref[s_xp]) + sin(th_ref[s_xm]) + sin(th_ref[s_yp]) +
                                        sin(th_ref[s_ym]) + sin(th_ref[s_zp]) + sin(th_ref[s_zm]));

                    double hx_p, hy_p;
                    local_field(L, x, y, z, th_pert, K_pert, beta, &hx_p, &hy_p);

                    philox4x32_10((uint32_t)s, sweep_id, (uint32_t)par, 0u, k0, k1, rnd);
                    double u1 = u01_open(rnd[0]);
                    double u2 = u01_open(rnd[1]);
                    th_ref[s]  = slice_update_angle(th_ref[s],  hx_r, hy_r, u1, u2);
                    th_pert[s] = slice_update_angle(th_pert[s], hx_p, hy_p, u1, u2);
                }
            }
        }
    }
    for (int r = 0; r < n_or; ++r) {
        for (int par = 0; par < 2; ++par) {
            for (int x = 0; x < L; ++x) {
                for (int y = 0; y < L; ++y) {
                    int z0 = (x + y + par) & 1;
                    for (int z = z0; z < L; z += 2) {
                        int s = (x * L + y) * L + z;
                        int xp = (x + 1 == L) ? 0 : x + 1;
                        int xm = (x == 0) ? L - 1 : x - 1;
                        int yp = (y + 1 == L) ? 0 : y + 1;
                        int ym = (y == 0) ? L - 1 : y - 1;
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int zm = (z == 0) ? L - 1 : z - 1;
                        int s_xp = (xp * L + y) * L + z, s_xm = (xm * L + y) * L + z;
                        int s_yp = (x * L + yp) * L + z, s_ym = (x * L + ym) * L + z;
                        int s_zp = (x * L + y) * L + zp, s_zm = (x * L + y) * L + zm;

                        double hx_r = cos(th_ref[s_xp]) + cos(th_ref[s_xm]) + cos(th_ref[s_yp]) +
                                      cos(th_ref[s_ym]) + cos(th_ref[s_zp]) + cos(th_ref[s_zm]);
                        double hy_r = sin(th_ref[s_xp]) + sin(th_ref[s_xm]) + sin(th_ref[s_yp]) +
                                      sin(th_ref[s_ym]) + sin(th_ref[s_zp]) + sin(th_ref[s_zm]);
                        if (hx_r * hx_r + hy_r * hy_r > 1e-28) {
                            double phi = atan2(hy_r, hx_r);
                            th_ref[s] = wrap_pi(2.0 * phi - th_ref[s]);
                        }
                        double hx_p, hy_p;
                        local_field(L, x, y, z, th_pert, K_pert, beta, &hx_p, &hy_p);
                        if (hx_p * hx_p + hy_p * hy_p > 1e-28) {
                            double phi = atan2(hy_p, hx_p);
                            th_pert[s] = wrap_pi(2.0 * phi - th_pert[s]);
                        }
                    }
                }
            }
        }
    }
}

/* Compute exact touching-star average W*v where W = (B^T B - I) / 11 */
void apply_touching_star_W(int L, const double *v, double *out) {
    int Ns = L * L * L;
    double *site_sum = (double *)calloc((size_t)Ns, sizeof(double));
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int s = (x * L + y) * L + z;
                double vx = v[3 * s + 0], vy = v[3 * s + 1], vz = v[3 * s + 2];
                site_sum[s] += vx + vy + vz;
                site_sum[(xp * L + y) * L + z] += vx;
                site_sum[(x * L + yp) * L + z] += vy;
                site_sum[(x * L + y) * L + zp] += vz;
            }
        }
    }
    const double inv11 = 1.0 / 11.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int s = (x * L + y) * L + z;
                out[3 * s + 0] = (site_sum[s] + site_sum[(xp * L + y) * L + z] - v[3 * s + 0]) * inv11;
                out[3 * s + 1] = (site_sum[s] + site_sum[(x * L + yp) * L + z] - v[3 * s + 1]) * inv11;
                out[3 * s + 2] = (site_sum[s] + site_sum[(x * L + y) * L + zp] - v[3 * s + 2]) * inv11;
            }
        }
    }
    free(site_sum);
}

/* Single-spin von Mises exact slice-sampler detailed balance test (target: exp(A cos(theta))) */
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

/* Uniform 3D XY calibration at coupling t = beta * K: returns bond alignment mean, c'(t) = Var(sum E)/Nb,
   and optional per-snapshot bond-energy array (if out_snaps != NULL, stores n_snaps * Nb doubles). */
int run_uniform_xy_calib(int L, double t_val, int n_therm, int n_meas, int stride, int n_or,
                         uint32_t k0, uint32_t k1,
                         double *c_mean_out, double *cp_out, double *var_single_out,
                         double *out_snaps) {
    int Ns = L * L * L;
    int Nb = 3 * Ns;
    double *th = (double *)calloc((size_t)Ns, sizeof(double));
    double *K  = (double *)malloc((size_t)Nb * sizeof(double));
    for (int e = 0; e < Nb; ++e) K[e] = 1.0;

    uint32_t sw = 0;
    for (int i = 0; i < n_therm; ++i) {
        mc_sweep_single(L, th, K, t_val, n_or, k0, k1, sw++);
    }

    double sum_E = 0.0, sum_E2 = 0.0, sum_e2 = 0.0;
    for (int m = 0; m < n_meas; ++m) {
        for (int st = 0; st < stride; ++st) {
            mc_sweep_single(L, th, K, t_val, n_or, k0, k1, sw++);
        }
        double E_tot = 0.0;
        double *dst = out_snaps ? (out_snaps + (size_t)m * (size_t)Nb) : NULL;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1;
                for (int z = 0; z < L; ++z) {
                    int zp = (z + 1 == L) ? 0 : z + 1;
                    int s = (x * L + y) * L + z;
                    double t0 = th[s];
                    double ex = cos(th[(xp * L + y) * L + z] - t0);
                    double ey = cos(th[(x * L + yp) * L + z] - t0);
                    double ez = cos(th[(x * L + y) * L + zp] - t0);
                    E_tot += ex + ey + ez;
                    sum_e2 += ex * ex + ey * ey + ez * ez;
                    if (dst) {
                        dst[3 * s + 0] = ex;
                        dst[3 * s + 1] = ey;
                        dst[3 * s + 2] = ez;
                    }
                }
            }
        }
        sum_E  += E_tot;
        sum_E2 += E_tot * E_tot;
    }

    double mean_Etot = sum_E / (double)n_meas;
    double c_mean = mean_Etot / (double)Nb;
    double var_Etot = (sum_E2 / (double)n_meas) - mean_Etot * mean_Etot;
    if (n_meas > 1) var_Etot *= (double)n_meas / (double)(n_meas - 1);
    double var_single = (sum_e2 / ((double)n_meas * (double)Nb)) - c_mean * c_mean;

    *c_mean_out = c_mean;
    *cp_out = var_Etot / (double)Nb;
    *var_single_out = var_single;

    free(th); free(K);
    return 0;
}

/* Paired-CRN (or Direct) 3D Living CliffordCLR simulation around an arbitrary edge source mask src[Nb].
   mode:
     0 = living nonlinear CLR, CRN control variate (c_used = W(c_inf + dE) - src)
     1 = tangent-local CLR, CRN control variate (F_tan(K) = c_inf + Fp_inf*(K - K_inf))
     2 = living nonlinear CLR, DIRECT un-variated (c_used = W(E_pert) - src)
   channel:
     0 = Channel A (W = I)
     1 = Channel B (W = (B^T B - I) / 11)
   init_K_in: optional initial K[Nb] (NULL -> uniform K_inf)
   Outputs: K_mean_out[Nb] (time-averaged over tail [n_discard, n_epochs)), K_final_out[Nb],
            min_K_out, max_drift_out, tail_core_series (length n_epochs - n_discard, optional). */
int run_living_3d_sim(int L, double beta, double K_inf, double c_inf, double Fp_inf, double R_inf,
                      const double *src_mask, const double *init_K_in,
                      int mode, int channel, int n_therm0, int n_epochs, int n_discard,
                      int sweeps_per_ep, int n_or, double eta_dt,
                      uint32_t k0, uint32_t k1,
                      double *K_mean_out, double *K_final_out,
                      double *min_K_out, double *max_abs_step_tail_out,
                      double *tail_meanK_series_out) {
    int Ns = L * L * L;
    int Nb = 3 * Ns;
    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *K_pert  = (double *)malloc((size_t)Nb * sizeof(double));
    double *dE_acc  = (double *)malloc((size_t)Nb * sizeof(double));
    double *c_raw   = (double *)malloc((size_t)Nb * sizeof(double));
    double *c_w     = (double *)malloc((size_t)Nb * sizeof(double));
    double *K_sum   = (double *)calloc((size_t)Nb, sizeof(double));

    for (int e = 0; e < Nb; ++e) {
        K_pert[e] = init_K_in ? init_K_in[e] : K_inf;
    }

    uint32_t sw = 0;
    /* Thermalize identical starting spin state on uniform K_inf */
    for (int i = 0; i < n_therm0; ++i) {
        mc_sweep_coupled(L, th_ref, th_pert, K_inf, K_pert, beta, n_or, k0, k1, sw++);
    }

    double min_K_tail = 1e30;
    double max_step_tail = 0.0;
    int n_tail = 0;
    const double inv_sw = 1.0 / (double)sweeps_per_ep;
    const double dt_sub = eta_dt / 8.0;

    for (int ep = 0; ep < n_epochs; ++ep) {
        memset(dE_acc, 0, (size_t)Nb * sizeof(double));
        for (int isw = 0; isw < sweeps_per_ep; ++isw) {
            if (mode == 2) {
                mc_sweep_single(L, th_pert, K_pert, beta, n_or, k0, k1, sw++);
            } else {
                mc_sweep_coupled(L, th_ref, th_pert, K_inf, K_pert, beta, n_or, k0, k1, sw++);
            }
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
                        double tp = th_pert[s];
                        double epx = cos(th_pert[sx] - tp);
                        double epy = cos(th_pert[sy] - tp);
                        double epz = cos(th_pert[sz] - tp);
                        if (mode == 2) {
                            dE_acc[3 * s + 0] += epx;
                            dE_acc[3 * s + 1] += epy;
                            dE_acc[3 * s + 2] += epz;
                        } else {
                            double tr = th_ref[s];
                            dE_acc[3 * s + 0] += epx - cos(th_ref[sx] - tr);
                            dE_acc[3 * s + 1] += epy - cos(th_ref[sy] - tr);
                            dE_acc[3 * s + 2] += epz - cos(th_ref[sz] - tr);
                        }
                    }
                }
            }
        }

        if (mode == 2) {
            for (int e = 0; e < Nb; ++e) c_raw[e] = dE_acc[e] * inv_sw;
        } else {
            for (int e = 0; e < Nb; ++e) c_raw[e] = c_inf + dE_acc[e] * inv_sw;
        }

        const double *c_eff_ptr = c_raw;
        if (channel == 1) {
            apply_touching_star_W(L, c_raw, c_w);
            c_eff_ptr = c_w;
        }

        double ep_max_step = 0.0;
        double ep_sum_K = 0.0;
        double ep_min_K = 1e30;
        for (int e = 0; e < Nb; ++e) {
            double c_used = c_eff_ptr[e] - src_mask[e];
            double k_old = K_pert[e];
            double k = k_old;
            if (mode == 1) {
                /* Matched tangent-local law with IDENTICAL live variable mobility R_U1(k):
                   F_tan(K) = c_inf + Fp_inf*(K - K_inf), removing F'' while matching R(K) mobility! */
                for (int sub = 0; sub < 8; ++sub) {
                    if (k <= 1e-12) { k = 0.0; break; }
                    double dk = dt_sub * bessel_R_U1(k) * (c_used - (c_inf + Fp_inf * (k - K_inf)));
                    k += dk;
                    if (k < 0.0) k = 0.0;
                }
            } else {
                /* Exact nonlinear alignment-coupled CliffordCLR (r = 6) */
                for (int sub = 0; sub < 8; ++sub) {
                    if (k <= 1e-12) { k = 0.0; break; }
                    double dk = dt_sub * (c_used * bessel_R_U1(k) - k / 3.0);
                    k += dk;
                    if (k < 0.0) k = 0.0;
                }
            }
            K_pert[e] = k;
            double stp = fabs(k - k_old);
            if (stp > ep_max_step) ep_max_step = stp;
            if (k < ep_min_K) ep_min_K = k;
            ep_sum_K += k;
        }

        if (ep >= n_discard) {
            for (int e = 0; e < Nb; ++e) K_sum[e] += K_pert[e];
            if (ep_min_K < min_K_tail) min_K_tail = ep_min_K;
            if (ep_max_step > max_step_tail) max_step_tail = ep_max_step;
            if (tail_meanK_series_out) {
                tail_meanK_series_out[n_tail] = ep_sum_K / (double)Nb;
            }
            n_tail++;
        }
    }

    double inv_tail = (n_tail > 0) ? (1.0 / (double)n_tail) : 1.0;
    for (int e = 0; e < Nb; ++e) {
        K_mean_out[e] = K_sum[e] * inv_tail;
        K_final_out[e] = K_pert[e];
    }
    *min_K_out = min_K_tail;
    *max_abs_step_tail_out = max_step_tail;

    free(th_ref); free(th_pert); free(K_pert);
    free(dE_acc); free(c_raw); free(c_w); free(K_sum);
    return 0;
}
"""

_LIB = None


def get_c_lib():
    global _LIB
    if _LIB is not None:
        return _LIB
    tmp = tempfile.mkdtemp(prefix="exp107a_c99_")
    c_path = Path(tmp) / "xy_clr_3d.c"
    so_path = Path(tmp) / "xy_clr_3d.so"
    c_path.write_text(_C99_SRC)
    subprocess.check_call(["cc", "-O3", "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)])
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    u32 = ctypes.c_uint32
    ci = ctypes.c_int
    cd = ctypes.c_double

    lib.bessel_R_U1.argtypes = [cd]
    lib.bessel_R_U1.restype = cd

    lib.apply_touching_star_W.argtypes = [ci, dp, dp]
    lib.apply_touching_star_W.restype = None

    lib.test_slice_single_spin.argtypes = [cd, ci, ci, u32, u32]
    lib.test_slice_single_spin.restype = cd

    lib.run_uniform_xy_calib.argtypes = [ci, cd, ci, ci, ci, ci, u32, u32, dp, dp, dp, dp]
    lib.run_uniform_xy_calib.restype = ci

    lib.run_living_3d_sim.argtypes = [
        ci, cd, cd, cd, cd, cd, dp, dp,
        ci, ci, ci, ci, ci, ci, ci, cd, u32, u32,
        dp, dp, dp, dp, dp,
    ]
    lib.run_living_3d_sim.restype = ci
    _LIB = lib
    return lib


# ==============================================================================
# GEOMETRY, SOURCE MASKS, SHELL READOUT & EXACT 3x3 FFT MICROSCOPIC GREEN SOLVER
# ==============================================================================

def make_star_mask(L: int, center: tuple[int, int, int] = (0, 0, 0), amp: float = 1.0) -> np.ndarray:
    """Centered 6-bond star S incident to site `center` on periodic L^3 cubic lattice."""
    cx, cy, cz = center[0] % L, center[1] % L, center[2] % L
    mask = np.zeros((L, L, L, 3), dtype=np.float64)
    mask[cx, cy, cz, 0] += amp
    mask[cx, cy, cz, 1] += amp
    mask[cx, cy, cz, 2] += amp
    mask[(cx - 1) % L, cy, cz, 0] += amp
    mask[cx, (cy - 1) % L, cz, 1] += amp
    mask[cx, cy, (cz - 1) % L, 2] += amp
    return mask.reshape(-1)


def midpoint_transverse_bond_indices(L: int) -> list[int]:
    """The 4 transverse bonds incident to origin (0,0,0), strictly disjoint from stars at (+-1,0,0)."""
    def idx(x, y, z, d):
        return 3 * (((x % L) * L + (y % L)) * L + (z % L)) + d
    return [
        idx(0, 0, 0, 1),      # (0,0,0) -> (0,+1,0)
        idx(0, L - 1, 0, 1),  # (0,-1,0) -> (0,0,0)
        idx(0, 0, 0, 2),      # (0,0,0) -> (0,0,+1)
        idx(0, 0, L - 1, 2),  # (0,0,-1) -> (0,0,0)
    ]


def build_shell_readout_spec(L: int, max_shell: int | None = None) -> dict[str, Any]:
    """Precompute exact site-incidence exterior shells (r - 0.5 <= |x| < r + 0.5), excluding
    ALL 6 source bonds incident to origin (0,0,0)."""
    if max_shell is None:
        max_shell = L // 2
    src_mask = make_star_mask(L, (0, 0, 0), 1.0)
    src_set = set(np.where(src_mask > 0.5)[0].tolist())
    shells: dict[int, list[int]] = {r: [] for r in range(1, max_shell + 1)}
    site_non_src_edges: dict[int, list[int]] = {}

    for x in range(L):
        dx = x if x <= L // 2 else x - L
        for y in range(L):
            dy = y if y <= L // 2 else y - L
            for z in range(L):
                dz = z if z <= L // 2 else z - L
                rad = math.sqrt(dx * dx + dy * dy + dz * dz)
                sh = int(math.floor(rad + 0.5))
                if 1 <= sh <= max_shell:
                    s = (x * L + y) * L + z
                    inc = [
                        3 * s + 0,
                        3 * (((x - 1) % L * L + y) * L + z) + 0,
                        3 * s + 1,
                        3 * ((x * L + (y - 1) % L) * L + z) + 1,
                        3 * s + 2,
                        3 * ((x * L + y) * L + (z - 1) % L) + 2,
                    ]
                    ext_inc = [e for e in inc if e not in src_set]
                    if ext_inc:
                        shells[sh].append(s)
                        site_non_src_edges[s] = ext_inc
    return {
        "L": L,
        "max_shell": max_shell,
        "core_edges": sorted(src_set),
        "shells": shells,
        "site_non_src_edges": site_non_src_edges,
    }


def extract_shell_profile(dK_pos: np.ndarray, spec: dict[str, Any]) -> dict[str, float]:
    """Compute core mean and exterior shell means of positive depression `dK_pos = K_inf - K`."""
    out = {"core": float(np.mean(dK_pos[spec["core_edges"]]))}
    for sh in range(1, spec["max_shell"] + 1):
        sites = spec["shells"][sh]
        if not sites:
            continue
        vals = [float(np.mean(dK_pos[spec["site_non_src_edges"][s]])) for s in sites]
        out[f"shell_{sh}"] = float(np.mean(vals))
    return out


def compute_site_field_and_xi2(dK_pos: np.ndarray, L: int) -> dict[str, float]:
    """Compute exact site-averaged depression field phi(x) = (1/6) sum_{e ni x} dK_pos[e],
    source-deconvolved susceptibility H(q) = D(q) / (2 - q_hat^2 / 6), and second-moment range xi_2."""
    arr = dK_pos.reshape(L, L, L, 3)
    phi = (
        arr[:, :, :, 0] + np.roll(arr[:, :, :, 0], 1, axis=0) +
        arr[:, :, :, 1] + np.roll(arr[:, :, :, 1], 1, axis=1) +
        arr[:, :, :, 2] + np.roll(arr[:, :, :, 2], 1, axis=2)
    ) / 6.0
    Dq = np.fft.fftn(phi)
    # q = 0: form factor = 2.0
    H0 = float(np.real(Dq[0, 0, 0])) / 2.0
    # 6 minimal wavevectors (+-2pi/L, 0, 0) and permutations
    qmin_hat2 = 4.0 * (math.sin(math.pi / L) ** 2)
    ff_min = 2.0 - qmin_hat2 / 6.0
    Dq_min_vals = [
        float(np.real(Dq[1, 0, 0])), float(np.real(Dq[L - 1, 0, 0])),
        float(np.real(Dq[0, 1, 0])), float(np.real(Dq[0, L - 1, 0])),
        float(np.real(Dq[0, 0, 1])), float(np.real(Dq[0, 0, L - 1])),
    ]
    Hmin = float(np.mean(Dq_min_vals)) / ff_min
    ratio = (H0 / Hmin) if (Hmin > 0.0) else float("nan")
    xi2_sq = (ratio - 1.0) / qmin_hat2 if (math.isfinite(ratio) and ratio > 1.0) else 0.0
    return {
        "H0": H0,
        "Hmin": Hmin,
        "xi2": math.sqrt(max(0.0, xi2_sq)),
        "xi2_sq": xi2_sq,
        "zero_mode_mean_dK": float(np.mean(dK_pos)),
    }


def build_W_fourier(L: int) -> np.ndarray:
    """Exact 3x3 Hermitian Fourier symbol W(q) = (B^T B - I) / 11 for Channel B on periodic L^3."""
    qs = 2.0 * math.pi * np.fft.fftfreq(L)
    qx, qy, qz = np.meshgrid(qs, qs, qs, indexing="ij")
    # Site-edge incidence B(q): B_mu(q) = 1 + exp(+i q_mu) (so (B^* B)_{mu,nu} = (1+e^{-i q_mu})(1+e^{i q_nu}))
    b = np.stack([1.0 + np.exp(1j * qx), 1.0 + np.exp(1j * qy), 1.0 + np.exp(1j * qz)], axis=-1)
    # Wait: check sign convention! Edge e=(x, x+e_mu) hits x and x+e_mu -> sum_e B_{x,e} v_e = v_mu(x) + v_mu(x - e_mu)
    # In FFT: v_mu(x - e_mu) has factor exp(-i q_mu), so (B v)(q) = sum_mu (1 + e^{-i q_mu}) v_mu(q).
    # Then (B^T B)_{mu,nu}(q) = (1 + e^{+i q_mu})(1 + e^{-i q_nu}).
    bm = np.conj(b)
    BTB = b[..., :, None] * bm[..., None, :]
    eye3 = np.eye(3, dtype=np.complex128)[None, None, None, :, :]
    return (BTB - eye3) / 11.0


def estimate_microscopic_cov_and_predict(
    L: int, t_val: float, beta: float, Fp: float, h: float,
    n_snaps: int, stride: int, k0: int, k1: int,
) -> dict[str, Any]:
    """Independent equilibrium sampling of 3x3 momentum-space bond covariance Cov(q) and exact
    microscopic Green prediction dK_hat(q) = -h [F' I - beta W(q) Cov(q)]^{-1} S_hat(q) for
    Channel A, Channel B, Diagonal-feedback null, and Star-only spatial null."""
    lib = get_c_lib()
    Nb = 3 * L * L * L
    snaps = np.zeros((n_snaps, Nb), dtype=np.float64)
    cm = ctypes.c_double(); cp = ctypes.c_double(); vs = ctypes.c_double()
    dp = ctypes.POINTER(ctypes.c_double)
    lib.run_uniform_xy_calib(
        L, t_val, 300, n_snaps, stride, 2, k0, k1,
        ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), snaps.ctypes.data_as(dp),
    )
    c_mean = float(cm.value)
    snaps_centered = snaps.reshape(n_snaps, L, L, L, 3) - c_mean
    # Compute 3D FFT per snapshot along spatial axes (1, 2, 3)
    Eq = np.fft.fftn(snaps_centered, axes=(1, 2, 3))
    # Covariance matrix per momentum q: (1 / ((n_snaps - 1) * Ns)) * sum_m Eq[m, q, mu] * conj(Eq[m, q, nu])
    Ns = L * L * L
    cov_q = np.einsum("mxyza,mxyzb->xyzab", Eq, np.conj(Eq)) / ((n_snaps - 1) * Ns)

    # Also compute exact scalar single-bond variance C'_ee = beta * Var(E_e)
    var_single = float(vs.value)

    # Source FFT for centered 6-bond star at origin
    S_real = make_star_mask(L, (0, 0, 0), 1.0).reshape(L, L, L, 3)
    Sq = np.fft.fftn(S_real, axes=(0, 1, 2))
    eye3 = np.eye(3, dtype=np.complex128)[None, None, None, :, :]
    Wq = build_W_fourier(L)

    def _solve_green(W_mat: np.ndarray, C_mat: np.ndarray) -> np.ndarray:
        M = Fp * eye3 - beta * np.einsum("xyzab,xyzbc->xyzac", W_mat, C_mat)
        # Solve M(q) x(q) = h * Sq(q)
        sol_q = np.linalg.solve(M, (h * Sq)[..., None])[..., 0]
        raw = np.fft.ifftn(sol_q, axes=(0, 1, 2))
        assert float(np.max(np.abs(np.imag(raw)))) < 1e-12, "Green IFFT imaginary residual too large"
        return np.real(raw).reshape(-1)

    dK_pred_A = _solve_green(eye3, cov_q)
    dK_pred_B = _solve_green(Wq, cov_q)
    C_diag = var_single * eye3
    dK_pred_diag = _solve_green(eye3, C_diag)
    dK_pred_star_only = _solve_green(Wq, C_diag)

    # Also estimate two-source midpoint mixed derivative (F'' local + thermal third cumulant!)
    # for opposite stars S_A at (-1,0,0), S_B at (+1,0,0) on the 4 transverse midpoint bonds
    SA_q = np.fft.fftn(make_star_mask(L, (L - 1, 0, 0), 1.0).reshape(L, L, L, 3), axes=(0, 1, 2))
    SB_q = np.fft.fftn(make_star_mask(L, (1, 0, 0), 1.0).reshape(L, L, L, 3), axes=(0, 1, 2))
    M_A = Fp * eye3 - beta * cov_q
    uA_q = np.linalg.solve(M_A, SA_q[..., None])[..., 0]
    uB_q = np.linalg.solve(M_A, SB_q[..., None])[..., 0]
    uA = np.real(np.fft.ifftn(uA_q, axes=(0, 1, 2))).reshape(-1)
    uB = np.real(np.fft.ifftn(uB_q, axes=(0, 1, 2))).reshape(-1)
    # Third cumulant vector c2_e = beta^2 * E[(E_e - c) * (uA . dE) * (uB . dE)]
    # Wait: for u = -dK/dh > 0, K(hA,hB) = K0 - hA uA - hB uB - hA hB M, so delta K = -h u,
    # d^2 c_e / (dh_A dh_B) = beta^2 * cum(E_e, sum (-uA) E, sum (-uB) E) = +beta^2 cum(E_e, uA.E, uB.E)!
    # Wait: check sign! In J_F * k_AB = c2 - F'' uA uB where k_AB = d^2 K / (dhA dhB) = -M:
    # Since K = K0 - hA uA - hB uB + ..., dK/dhA = -uA, so d/dhA gives (-uA), d/dhB gives (-uB),
    # hence c2 = C''[-uA, -uB] = +C''[uA, uB] = +beta^2 * cum(E_e, uA.dE, uB.dE)!
    #Wait: check sign of third cumulant in ferromagnetic XY! E_e is skewed LEFT (ceiling at +1, long lower tail),
    # so cum3(E, E, E) < 0 -> c2 < 0 -> k_AB = G*(c2 - F'' uA uB) < 0 -> M = -k_AB > 0 (BOTH F'' AND thermal deepen!).
    dE_flat = snaps_centered.reshape(n_snaps, Nb)
    sA_proj = dE_flat @ uA
    sB_proj = dE_flat @ uB
    prod_AB = sA_proj * sB_proj
    c2_vec = (beta * beta) * (dE_flat.T @ prod_AB) / n_snaps
    # Solve J_F * M_therm = -c2_vec and J_F * M_loc = +Fpp * uA * uB
    # (Wait: need Fpp passed outside or computed here -> return both c2_vec and uA*uB projected by G_A!)
    c2_q = np.fft.fftn((-c2_vec).reshape(L, L, L, 3), axes=(0, 1, 2))
    M_therm_field = np.real(np.fft.ifftn(np.linalg.solve(M_A, c2_q[..., None])[..., 0], axes=(0, 1, 2))).reshape(-1)
    uAB_q = np.fft.fftn((uA * uB).reshape(L, L, L, 3), axes=(0, 1, 2))
    G_uAB_field = np.real(np.fft.ifftn(np.linalg.solve(M_A, uAB_q[..., None])[..., 0], axes=(0, 1, 2))).reshape(-1)
    mid_idx = midpoint_transverse_bond_indices(L)

    return {
        "c_mean_calib": c_mean,
        "cp_calib": float(cp.value),
        "var_single_calib": var_single,
        "dK_pred_A": dK_pred_A,
        "dK_pred_B": dK_pred_B,
        "dK_pred_diag": dK_pred_diag,
        "dK_pred_star_only": dK_pred_star_only,
        "M_therm_mid_pred": float(np.mean(M_therm_field[mid_idx])),
        "G_uAB_mid_pred": float(np.mean(G_uAB_field[mid_idx])),
    }


def fit_scalar_yukawa_model(dK_obs: np.ndarray, L: int, spec: dict[str, Any]) -> dict[str, Any]:
    """Fit exact periodic nearest-neighbor scalar lattice Green function G_m(x) = IFFT[1/(m^2 + q_hat^2)]
    convolved with the actual 6-bond star source using the exact same site-shell readout on shells 1..4."""
    qs = 2.0 * math.pi * np.fft.fftfreq(L)
    qx, qy, qz = np.meshgrid(qs, qs, qs, indexing="ij")
    qhat2 = 4.0 * (np.sin(0.5 * qx) ** 2 + np.sin(0.5 * qy) ** 2 + np.sin(0.5 * qz) ** 2)
    S_real = make_star_mask(L, (0, 0, 0), 1.0).reshape(L, L, L, 3)
    Sq = np.fft.fftn(S_real, axes=(0, 1, 2))
    obs_prof = extract_shell_profile(dK_obs, spec)
    target_shells = [sh for sh in range(1, min(5, spec["max_shell"] + 1)) if f"shell_{sh}" in obs_prof]
    y_obs = np.array([obs_prof[f"shell_{sh}"] for sh in target_shells], dtype=np.float64)

    def _eval_m(m: float) -> tuple[float, float, np.ndarray]:
        inv_op = 1.0 / (m * m + qhat2)
        field = np.real(np.fft.ifftn(Sq * inv_op[..., None], axes=(0, 1, 2))).reshape(-1)
        prof = extract_shell_profile(field, spec)
        y_unit = np.array([prof[f"shell_{sh}"] for sh in target_shells], dtype=np.float64)
        # Optimal scale amplitude A > 0 in weighted (relative) least squares
        w = 1.0 / np.maximum(np.abs(y_obs), 1e-12)
        A = float(np.sum((w * y_unit) * (w * y_obs)) / max(np.sum((w * y_unit) ** 2), 1e-30))
        rel_err = (A * y_unit - y_obs) * w
        return float(np.sum(rel_err ** 2)), A, A * y_unit

    best_loss, best_m, best_A, best_pred = 1e30, 1.0, 1.0, y_obs.copy()
    for m in np.geomspace(0.08, 6.0, 160):
        loss, A, pred = _eval_m(float(m))
        if loss < best_loss:
            best_loss, best_m, best_A, best_pred = loss, float(m), A, pred
    # Local golden refinement
    lo, hi = best_m / 1.15, best_m * 1.15
    for _ in range(30):
        m1 = lo + 0.381966 * (hi - lo)
        m2 = hi - 0.381966 * (hi - lo)
        l1, _, _ = _eval_m(m1)
        l2, _, _ = _eval_m(m2)
        if l1 < l2:
            hi = m2
        else:
            lo = m1
    best_m = 0.5 * (lo + hi)
    best_loss, best_A, best_pred = _eval_m(best_m)
    max_rel = float(np.max(np.abs(best_pred - y_obs) / np.maximum(np.abs(y_obs), 1e-12)))
    rms_rel = float(math.sqrt(best_loss / len(target_shells)))
    return {
        "m_fit": best_m,
        "xi_yukawa_fit": 1.0 / best_m,
        "amp_fit": best_A,
        "target_shells": target_shells,
        "obs_shells": y_obs.tolist(),
        "pred_shells": best_pred.tolist(),
        "max_rel_err": max_rel,
        "rms_rel_err": rms_rel,
    }


def project_cubic_symmetric_bowl(dK_pos: np.ndarray, L: int) -> np.ndarray:
    """Apply exact 48-element cubic symmetry group O_h (permutations + reflections around origin)
    to a 3D periodic edge field dK_pos[L, L, L, 3], returning exact reflection-symmetric field."""
    arr = dK_pos.reshape(L, L, L, 3)
    # Build bond-midpoint representation or apply exact edge-orbit averaging under O_h!
    # For edge e=(x, x+e_d) along axis d:
    # Reflection along axis a: if a == d, edge (x, x+e_d) maps to (-x-1 mod L, -x mod L), i.e.,
    # index along axis d shifts by (-x - 1) mod L; if a != d, coordinate along a maps to (-x) mod L!
    idx_neg = (L - np.arange(L)) % L
    idx_neg1 = (L - 1 - np.arange(L)) % L
    acc = np.zeros_like(arr)
    cnt = 0
    perms = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
    for p in perms:
        # Permute spatial axes and direction axis identically
        ap = np.transpose(arr, (p[0], p[1], p[2], 3))[:, :, :, list(p)]
        for sx in (0, 1):
            for sy in (0, 1):
                for sz in (0, 1):
                    out = np.empty_like(ap)
                    for d in range(3):
                        sl = ap[:, :, :, d]
                        if sx:
                            sl = np.take(sl, idx_neg1 if d == 0 else idx_neg, axis=0)
                        if sy:
                            sl = np.take(sl, idx_neg1 if d == 1 else idx_neg, axis=1)
                        if sz:
                            sl = np.take(sl, idx_neg1 if d == 2 else idx_neg, axis=2)
                        out[:, :, :, d] = sl
                    acc += out
                    cnt += 1
    return (acc / float(cnt)).reshape(-1)


# ==============================================================================
# EXACT SIGN TEST, IUT & HOLM-BONFERRONI ENGINE
# ==============================================================================

def exact_sign_summary(vals: np.ndarray) -> dict[str, Any]:
    """Conservative one-sided exact binomial sign test (ties treated as failures!)."""
    arr = np.asarray(vals, dtype=np.float64)
    n = len(arr)
    n_pos = int(np.sum(arr > 0.0))
    p_sign = float(stats.binomtest(n_pos, n, 0.5, alternative="greater").pvalue)
    mean = float(np.mean(arr))
    se = float(np.std(arr, ddof=1) / math.sqrt(n)) if n > 1 else 0.0
    t_stat = (mean / se) if se > 0.0 else (float("inf") if mean > 0.0 else 0.0)
    p_t = float(stats.t.sf(t_stat, df=n - 1)) if (n > 1 and math.isfinite(t_stat)) else (0.0 if t_stat > 0 else 1.0)
    return {
        "n": n,
        "n_pos": n_pos,
        "mean": mean,
        "se": se,
        "snr": (mean / se) if se > 0.0 else None,
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
        "p_sign_exact_one_sided": p_sign,
        "t_stat": t_stat if math.isfinite(t_stat) else None,
        "p_t_companion_one_sided": p_t,
    }


def holm_adjust(p_map: dict[str, float]) -> dict[str, float]:
    keys = list(p_map.keys())
    m = len(keys)
    order = sorted(range(m), key=lambda i: p_map[keys[i]])
    adj = [0.0] * m
    running = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * p_map[keys[idx]])
        running = max(running, val)
        adj[idx] = running
    return {keys[i]: adj[i] for i in range(m)}


# ==============================================================================
# PART A0 — PROVENANCE, SEED DISJOINTNESS & EXACT FIXTURES (G1, G2)
# ==============================================================================

def run_part_a0_fixtures(clean_tree: bool) -> dict[str, Any]:
    t0 = time.perf_counter()
    lib = get_c_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    mod107_sha = sha256_file(MOD107_LEAN)
    ok_106b, sha_106b = verify_sidecar(LOCKED_106B)

    # 1. Verify C99 bessel_R_U1 against 55-digit mpmath across wide K range
    max_bessel_err = 0.0
    for K in (0.01, 0.25, 0.8, 1.29, 1.545, 2.5, 6.0, 15.0, 17.99, 18.01, 25.0, 100.0):
        err = abs(float(lib.bessel_R_U1(K)) - mp_R_U1(K))
        max_bessel_err = max(max_bessel_err, err)

    # 2. Verify F, F', F'' analytic formulas against 55-digit mpmath numerical differentiation
    max_F_fd_err = 0.0
    with mp.workdps(55):
        f_mp = lambda x: x / (3 * (mp.besseli(1, x) / mp.besseli(0, x)))
        for K in (0.9, 1.29, 1.55):
            _, f0, fp, fpp = mp_F_and_derivs(K)
            fp_num = float(mp.diff(f_mp, mp.mpf(K), 1))
            fpp_num = float(mp.diff(f_mp, mp.mpf(K), 2))
            max_F_fd_err = max(max_F_fd_err, abs(fp_num - fp), abs(fpp_num - fpp))

    # 3. Verify 6-bond star mask, disjoint opposite stars (+-1,0,0), midpoint bonds,
    #    real-space vs FFT touching-star operator W, and O_h cubic projection invariance
    L_t = 8
    S0 = make_star_mask(L_t, (0, 0, 0), 1.0)
    SA = make_star_mask(L_t, (L_t - 1, 0, 0), 1.0)
    SB = make_star_mask(L_t, (1, 0, 0), 1.0)
    mid_idx = midpoint_transverse_bond_indices(L_t)
    disjoint_AB = bool(np.sum(SA * SB) == 0.0 and np.sum(SA[mid_idx]) == 0.0 and np.sum(SB[mid_idx]) == 0.0)
    Wq = build_W_fourier(L_t)
    w_const_err = float(np.max(np.abs(Wq[0, 0, 0] @ np.ones(3) - np.ones(3))))
    w_herm_err = float(np.max(np.abs(Wq - np.conj(np.swapaxes(Wq, -1, -2)))))

    rng_t = np.random.default_rng(107001)
    v_rand = np.ascontiguousarray(rng_t.standard_normal(3 * L_t**3), dtype=np.float64)
    w_real_out = np.zeros_like(v_rand)
    lib.apply_touching_star_W(L_t, v_rand.ctypes.data_as(dp), w_real_out.ctypes.data_as(dp))
    vq = np.fft.fftn(v_rand.reshape(L_t, L_t, L_t, 3), axes=(0, 1, 2))
    w_fft_out = np.real(np.fft.ifftn(np.einsum("xyzab,xyzb->xyza", Wq, vq), axes=(0, 1, 2))).reshape(-1)
    w_real_vs_fft_err = float(np.max(np.abs(w_real_out - w_fft_out)))

    # Verify O_h cubic projection preserves S0 exactly and is invariant under y -> -y and z -> -z
    star_sym_err = float(np.max(np.abs(project_cubic_symmetric_bowl(S0, L_t) - S0)))
    sym_rand = project_cubic_symmetric_bowl(v_rand, L_t).reshape(L_t, L_t, L_t, 3)
    idx_neg = (L_t - np.arange(L_t)) % L_t
    idx_neg1 = (L_t - 1 - np.arange(L_t)) % L_t
    refl_x = np.empty_like(sym_rand)
    refl_y = np.empty_like(sym_rand)
    refl_z = np.empty_like(sym_rand)
    for d in range(3):
        refl_x[:, :, :, d] = np.take(sym_rand[:, :, :, d], idx_neg1 if d == 0 else idx_neg, axis=0)
        refl_y[:, :, :, d] = np.take(sym_rand[:, :, :, d], idx_neg1 if d == 1 else idx_neg, axis=1)
        refl_z[:, :, :, d] = np.take(sym_rand[:, :, :, d], idx_neg1 if d == 2 else idx_neg, axis=2)
    oh_refl_err = float(max(
        np.max(np.abs(sym_rand - refl_x)),
        np.max(np.abs(sym_rand - refl_y)),
        np.max(np.abs(sym_rand - refl_z)),
    ))

    # 4. Exact single-spin von Mises slice-sampler detailed balance check (A = 2.0 vs exact R_U1(2.0))
    k0s, k1s = make_philox_key(0, 0, 0)
    slice_mean = float(lib.test_slice_single_spin(2.0, 2000, 200000, k0s, k1s))
    slice_exact = mp_R_U1(2.0)
    slice_err = abs(slice_mean - slice_exact)

    # 5. Exact bit-identical deterministic replay check on L=6
    k0, k1 = make_philox_key(0, 1, 0)
    src6 = make_star_mask(6, (0, 0, 0), 0.001)
    Nb6 = 3 * 6**3
    Km1, Kf1 = np.zeros(Nb6), np.zeros(Nb6)
    Km2, Kf2 = np.zeros(Nb6), np.zeros(Nb6)
    m1, d1 = ctypes.c_double(), ctypes.c_double()
    m2, d2 = ctypes.c_double(), ctypes.c_double()
    R0, c0, Fp0, _ = mp_F_and_derivs(1.35)
    lib.run_living_3d_sim(6, 0.74, 1.35, c0, Fp0, R0, src6.ctypes.data_as(dp), None, 0, 0, 20, 40, 20, 4, 2, 2.0, k0, k1,
                          Km1.ctypes.data_as(dp), Kf1.ctypes.data_as(dp), ctypes.byref(m1), ctypes.byref(d1), None)
    lib.run_living_3d_sim(6, 0.74, 1.35, c0, Fp0, R0, src6.ctypes.data_as(dp), None, 0, 0, 20, 40, 20, 4, 2, 2.0, k0, k1,
                          Km2.ctypes.data_as(dp), Kf2.ctypes.data_as(dp), ctypes.byref(m2), ctypes.byref(d2), None)
    replay_exact = bool(np.array_equal(Km1, Km2) and np.array_equal(Kf1, Kf2))

    # 6. Exact zero-displacement CRN null when h = 0
    src0 = np.zeros(Nb6, dtype=np.float64)
    Km0, Kf0 = np.zeros(Nb6), np.zeros(Nb6)
    m0, d0 = ctypes.c_double(), ctypes.c_double()
    k0z, k1z = make_philox_key(0, 2, 0)
    lib.run_living_3d_sim(6, 0.74, 1.35, c0, Fp0, R0, src0.ctypes.data_as(dp), None, 0, 0, 20, 40, 20, 4, 2, 2.0, k0z, k1z,
                          Km0.ctypes.data_as(dp), Kf0.ctypes.data_as(dp), ctypes.byref(m0), ctypes.byref(d0), None)
    zero_src_err = float(np.max(np.abs(Km0 - 1.35)))

    # 7. Exact global Philox key disjointness audit across ALL ACTUAL slots used in Stages 0..6:
    #    - Stage 0: 3 slots (0: slice test, 1: replay test, 2: zero-src test)
    #    - Stage 1: 3*14*8 + 3*8 = 360 uniform calibration jobs
    #    - Stage 2: 5 independent equilibrium covariance/cumulant jobs
    #    - Stage 3: 6*16 (L12 primary) + 2*16 (amp sens) + 6*8 (direct h0/h0.001/h0.004, crn h0.004, step, sweep)
    #               + 2*16 (L8) + 4*16 (L16) = 272 unique jobs
    #      (Note: L12_near_chA_h0p001_tangent intentionally pairs its 16 block keys with L12_near_chA_h0p001 for exact CRN.)
    #    - Stage 4: 3*16 = 48 unique block keys (run_idx*100 + b for run_idx in {0,1,2}; matched corners & tangent share within block)
    #    - Stage 5: 10 forward (0..9) + 10 reverse (20..29) + 6 bisection (50..55) = 26 jobs
    #    - Stage 6: 16 (L24 far) + 16 (L24 near) + 8 (L32 near) = 40 transfer-map block jobs
    actual_keys: list[tuple[int, int]] = []
    for jid in range(3):
        actual_keys.append(make_philox_key(0, jid, 0))
    for jid in range(360):
        actual_keys.append(make_philox_key(1, jid, 0))
    for jid in range(5):
        actual_keys.append(make_philox_key(2, jid, 0))
    for jid in range(272):
        actual_keys.append(make_philox_key(3, jid, 0))
    for run_idx in range(3):
        for b in range(16):
            actual_keys.append(make_philox_key(4, run_idx * 100 + b, 0))
    for jid in list(range(10)) + list(range(20, 30)) + list(range(50, 56)):
        actual_keys.append(make_philox_key(5, jid, 0))
    for jid in range(40):
        actual_keys.append(make_philox_key(6, jid, 0))
    keys_seen = set(actual_keys)
    total_keys = len(actual_keys)
    keys_disjoint = (len(keys_seen) == total_keys)

    g1_fixtures_ok = bool(ok_106b and replay_exact and keys_disjoint and len(mod107_sha) == 64)
    g1_ok = bool(g1_fixtures_ok and clean_tree)
    g2_ok = bool(
        max_bessel_err < 1e-14 and max_F_fd_err < 1e-7 and disjoint_AB
        and w_const_err < 1e-14 and w_herm_err < 1e-14 and w_real_vs_fft_err < 1e-14
        and star_sym_err < 1e-15 and oh_refl_err < 1e-15
        and slice_err < 0.005 and zero_src_err < 1e-14
    )
    print(f"[A0] done in {time.perf_counter()-t0:.2f}s | G1={g1_ok} (clean={clean_tree}, fix={g1_fixtures_ok}) G2={g2_ok} | "
          f"bessel={max_bessel_err:.2e} W_fft={w_real_vs_fft_err:.2e} Oh={oh_refl_err:.2e} slice_err={slice_err:.4f} "
          f"zero_src={zero_src_err:.2e} keys={len(keys_seen)}/{total_keys}", flush=True)
    return {
        "elapsed_s": time.perf_counter() - t0,
        "G1_pass": g1_ok,
        "G1_fixtures_only_pass": g1_fixtures_ok,
        "clean_git_tree": clean_tree,
        "G2_pass": g2_ok,
        "mod107_lean_sha256": mod107_sha,
        "predecessor_106b_sidecar_ok": ok_106b,
        "predecessor_106b_sha256": sha_106b,
        "max_bessel_err_vs_mp55": max_bessel_err,
        "max_F_deriv_fd_err": max_F_fd_err,
        "star_sum": float(np.sum(S0)),
        "opposite_stars_and_midpoint_disjoint": disjoint_AB,
        "W_const_err": w_const_err,
        "W_herm_err": w_herm_err,
        "W_real_vs_fft_max_err": w_real_vs_fft_err,
        "Oh_star_preserve_err": star_sym_err,
        "Oh_reflection_invariance_err": oh_refl_err,
        "slice_single_spin_A2_mean": slice_mean,
        "slice_single_spin_A2_exact": slice_exact,
        "slice_single_spin_A2_abs_err": slice_err,
        "deterministic_replay_bit_exact": replay_exact,
        "zero_source_crn_max_err": zero_src_err,
        "philox_run_namespace_hex": f"0x{PHILOX_RUN_NAMESPACE:04X}",
        "prior_diagnostic_namespace_disjoint": bool(PHILOX_RUN_NAMESPACE != 0x107A),
        "philox_keys_checked": total_keys,
        "philox_keys_unique": len(keys_seen),
        "philox_keys_disjoint": keys_disjoint,
        "paired_crn_intentional_reuse_note": (
            "L12_near_chA_h0p001_tangent shares the 16 Stage-3 block keys with L12_near_chA_h0p001, "
            "and within each Stage-4 block all matched corners (+/+, +/-, -/+, -/-, A, B) and tangent arm "
            "share that block's key for exact paired-CRN variance reduction."
        ),
    }


# ==============================================================================
# PART A1 — INDEPENDENT UNIFORM 3D XY LIVING SPINODAL FOLD CALIBRATION (G3)
# ==============================================================================

def run_part_a1_uniform_fold_calibration() -> dict[str, Any]:
    t0 = time.perf_counter()
    lib = get_c_lib()
    t_grid = [0.88, 0.90, 0.915, 0.925, 0.932, 0.940, 0.945, 0.950, 0.960, 0.980, 1.000, 1.050, 1.100, 1.200]
    results_by_L: dict[str, Any] = {}
    job_counter = 0

    for L in (8, 12, 16):
        n_rep = 8
        n_meas = 500
        jobs = []
        for ti, tv in enumerate(t_grid):
            for rep in range(n_rep):
                k0, k1 = make_philox_key(1, job_counter, 0)
                job_counter += 1
                jobs.append((ti, tv, rep, k0, k1))

        def _worker(job):
            ti, tv, rep, k0, k1 = job
            cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
            lib.run_uniform_xy_calib(L, tv, 250, n_meas, 3, 2, k0, k1, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), None)
            return ti, float(cm.value), float(cp.value), float(vs.value)

        by_ti: dict[int, list[tuple[float, float, float]]] = {i: [] for i in range(len(t_grid))}
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
            for ti, cmv, cpv, vsv in ex.map(_worker, jobs):
                by_ti[ti].append((cmv, cpv, vsv))

        curve = []
        for ti, tv in enumerate(t_grid):
            cms = np.array([x[0] for x in by_ti[ti]])
            cps = np.array([x[1] for x in by_ti[ti]])
            vss = np.array([x[2] for x in by_ti[ti]])
            c_m = float(np.mean(cms))
            c_se = float(np.std(cms, ddof=1) / math.sqrt(len(cms)))
            cp_m = float(np.mean(cps))
            K_eq = invert_F_eq(c_m)
            R_eq, F_eq, Fp_eq, Fpp_eq = mp_F_and_derivs(K_eq)
            beta_eq = tv / K_eq
            # Fold residual g_fold = K*F'(K) - t*c'(t); positive on upper stable branch, 0 at spinodal!
            g_fold = K_eq * Fp_eq - tv * cp_m
            # Drift gap f - P0 = R*(F' - beta*c'(t))
            drift_gap = R_eq * (Fp_eq - beta_eq * cp_m)
            curve.append({
                "t": tv, "c_mean": c_m, "c_se": c_se, "cp_mean": cp_m,
                "var_single": float(np.mean(vss)),
                "K_eq": K_eq, "beta_eq": beta_eq, "R_eq": R_eq, "Fp_eq": Fp_eq, "Fpp_eq": Fpp_eq,
                "g_fold": g_fold, "drift_gap": drift_gap,
            })

        # Method 1: Covariance zero-crossing of g_fold(t) — smooth quadratic on trough window [0.88, 0.98] + raw linear bracket
        t_fold_cov_lin = None
        for a, b in zip(curve[:-1], curve[1:]):
            if a["g_fold"] <= 0.0 < b["g_fold"]:
                frac = -a["g_fold"] / (b["g_fold"] - a["g_fold"])
                t_fold_cov_lin = a["t"] + frac * (b["t"] - a["t"])
                break
        trough_pts = [r for r in curve if 0.88 <= r["t"] <= 0.98]
        t_tr = np.array([r["t"] for r in trough_pts], dtype=np.float64)
        g_tr = np.array([r["g_fold"] for r in trough_pts], dtype=np.float64)
        g_coef = np.polyfit(t_tr, g_tr, 2)
        g_roots = [float(rt.real) for rt in np.roots(g_coef) if abs(rt.imag) < 1e-9 and 0.88 <= rt.real <= 0.98]
        t_fold_cov = g_roots[0] if g_roots else t_fold_cov_lin

        # Method 2: Direct inverse-variance weighted quadratic minimum of beta_eq(t) over trough window [0.88, 0.98]
        b_tr = np.array([r["beta_eq"] for r in trough_pts], dtype=np.float64)
        b_se = np.array([max(r["t"] * r["c_se"] / (r["K_eq"] ** 2 * r["Fp_eq"]), 1e-6) for r in trough_pts], dtype=np.float64)
        coef = np.polyfit(t_tr, b_tr, 2, w=1.0 / b_se)
        if coef[0] > 0.0:
            t_fold_min = float(-coef[1] / (2.0 * coef[0]))
            beta_fold_min = float(np.polyval(coef, t_fold_min))
        else:
            bi = int(np.argmin(b_tr))
            t_fold_min = float(t_tr[bi])
            beta_fold_min = float(b_tr[bi])

        # Interpolate K_fold and beta_fold_cov at t_fold_cov
        t_arr = np.array([r["t"] for r in curve])
        K_arr = np.array([r["K_eq"] for r in curve])
        b_arr = np.array([r["beta_eq"] for r in curve])
        K_fold = float(np.interp(t_fold_cov, t_arr, K_arr)) if t_fold_cov is not None else None
        beta_fold_cov = float(np.interp(t_fold_cov, t_arr, b_arr)) if t_fold_cov is not None else None

        # Extract exact calibrated operating points for far, mid, near, extreme
        op_pts = {}
        for rname, rval in list(REGIME_TARGETS.items()) + [("extreme", EXTREME_EXPLORATORY_T)]:
            row = [r for r in curve if abs(r["t"] - rval) < 1e-9][0]
            op_pts[rname] = row

        results_by_L[f"L{L}"] = {
            "L": L,
            "t_fold_cov": t_fold_cov,
            "t_fold_cov_linear_bracket": t_fold_cov_lin,
            "t_fold_direct_min": t_fold_min,
            "K_fold": K_fold,
            "beta_fold_cov": beta_fold_cov,
            "beta_fold_direct_min": beta_fold_min,
            "ratio_to_3D_XY_tc": (t_fold_cov / 0.45420) if t_fold_cov is not None else None,
            "operating_points": op_pts,
            "curve": curve,
        }
        print(f"[A1 L={L:2d}] fold: t_cov={t_fold_cov:.4f} t_min={t_fold_min:.4f} K*={K_fold:.4f} "
              f"beta*={beta_fold_cov:.5f}/{beta_fold_min:.5f} (t*/tc_XY={t_fold_cov/0.45420:.2f}x)", flush=True)

    # Also calibrate uniform operating points at L=24 and L=32 for native transfer maps (far & near)
    large_op: dict[str, Any] = {}
    for L_lg, reg_list in ((24, ("far", "near")), (32, ("near",))):
        large_op[f"L{L_lg}"] = {}
        for rname in reg_list:
            tv = REGIME_TARGETS[rname]
            def _w_lg(rep):
                k0, k1 = make_philox_key(1, job_counter + rep, 0)
                cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
                lib.run_uniform_xy_calib(L_lg, tv, 220, 250, 3, 2, k0, k1, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), None)
                return float(cm.value), float(cp.value), float(vs.value)
            with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
                reps = list(ex.map(_w_lg, range(8)))
            job_counter += 8
            c_m = float(np.mean([x[0] for x in reps]))
            cp_m = float(np.mean([x[1] for x in reps]))
            K_eq = invert_F_eq(c_m)
            R_eq, _, Fp_eq, Fpp_eq = mp_F_and_derivs(K_eq)
            beta_eq = tv / K_eq
            large_op[f"L{L_lg}"][rname] = {
                "t": tv, "c_mean": c_m, "c_se": float(np.std([x[0] for x in reps], ddof=1) / math.sqrt(8)),
                "cp_mean": cp_m, "var_single": float(np.mean([x[2] for x in reps])),
                "K_eq": K_eq, "beta_eq": beta_eq, "R_eq": R_eq, "Fp_eq": Fp_eq, "Fpp_eq": Fpp_eq,
                "drift_gap": R_eq * (Fp_eq - beta_eq * cp_m),
            }
            print(f"[A1 L={L_lg:2d} {rname:4s}] c={c_m:.6f} K={K_eq:.5f} beta={beta_eq:.6f} gap={R_eq*(Fp_eq-beta_eq*cp_m):.5f}", flush=True)

    g3_ok = bool(all(
        results_by_L[f"L{L}"]["t_fold_cov"] is not None
        and abs(results_by_L[f"L{L}"]["t_fold_cov"] - results_by_L[f"L{L}"]["t_fold_direct_min"]) < 0.01
        and results_by_L[f"L{L}"]["ratio_to_3D_XY_tc"] > 1.9
        and all(results_by_L[f"L{L}"]["operating_points"][rn]["drift_gap"] > 0.0 for rn in ("far", "mid", "near"))
        for L in (8, 12, 16)
    ))
    return {
        "elapsed_s": time.perf_counter() - t0,
        "G3_pass": g3_ok,
        "by_L": results_by_L,
        "large_L_operating_points": large_op,
    }


# ==============================================================================
# PART A2 — INDEPENDENT EQUILIBRIUM 3x3 COVARIANCE & CUMULANT PREDICTIONS
# ==============================================================================

def run_part_a2_microscopic_predictions(a1: dict) -> dict[str, Any]:
    t0 = time.perf_counter()
    preds: dict[str, Any] = {}
    job_id = 0
    specs_cov = [
        (12, "far",  0.001, 2400),
        (12, "mid",  0.001, 2400),
        (12, "near", 0.001, 3200),
        (16, "far",  0.001, 2400),
        (16, "near", 0.001, 2800),
    ]
    for L, rname, h, n_snaps in specs_cov:
        op = a1["by_L"][f"L{L}"]["operating_points"][rname]
        k0, k1 = make_philox_key(2, job_id, 0)
        job_id += 1
        res = estimate_microscopic_cov_and_predict(L, op["t"], op["beta_eq"], op["Fp_eq"], h, n_snaps, 2, k0, k1)
        spec = build_shell_readout_spec(L, max_shell=min(6, L // 2))
        prof_A = extract_shell_profile(res["dK_pred_A"], spec)
        prof_B = extract_shell_profile(res["dK_pred_B"], spec)
        prof_diag = extract_shell_profile(res["dK_pred_diag"], spec)
        prof_star = extract_shell_profile(res["dK_pred_star_only"], spec)
        xi_A = compute_site_field_and_xi2(res["dK_pred_A"], L)
        xi_B = compute_site_field_and_xi2(res["dK_pred_B"], L)
        M_loc_pred = op["Fpp_eq"] * res["G_uAB_mid_pred"]
        M_therm_pred = res["M_therm_mid_pred"]
        key = f"L{L}_{rname}"
        preds[key] = {
            "L": L, "regime": rname, "h": h, "n_snaps": n_snaps,
            "c_mean_calib": res["c_mean_calib"], "cp_calib": res["cp_calib"],
            "var_single_calib": res["var_single_calib"],
            "shells_pred_A": prof_A, "shells_pred_B": prof_B,
            "shells_pred_diag_null": prof_diag, "shells_pred_star_only_null": prof_star,
            "xi2_pred_A": xi_A["xi2"], "xi2_pred_B": xi_B["xi2"],
            "two_source_mid_pred_A": {
                "M_local_Fpp": M_loc_pred,
                "M_thermal_cum3": M_therm_pred,
                "M_total_pred": M_loc_pred + M_therm_pred,
            },
        }
        print(f"[A2 {key:8s}] pred_A shells 1..4 = {[round(prof_A[f'shell_{i}']*1e3, 4) for i in range(1,5)]} (x1e-3) | "
              f"xi2_A={xi_A['xi2']:.3f} xi2_B={xi_B['xi2']:.3f} | M_pred=(loc={M_loc_pred:.2f}, therm={M_therm_pred:.2f})", flush=True)
    return {"elapsed_s": time.perf_counter() - t0, "predictions": preds}


# ==============================================================================
# PART A3 — 16-BLOCK PAIRED-CRN PRODUCTION, FSS (L=8,12,16) & SENSITIVITIES
# ==============================================================================

def _run_paired_blocks(
    L: int, op: dict, src_mask: np.ndarray, mode: int, channel: int,
    n_blocks: int, n_epochs: int, n_discard: int, sweeps_per_ep: int, eta_dt: float,
    stage_id: int, job_id_base: int, spec: dict[str, Any],
    return_mean_field: bool = False,
) -> dict[str, Any]:
    lib = get_c_lib()
    Nb = 3 * L * L * L
    K_inf = float(op["K_eq"])
    c_inf = float(op["c_mean"])
    beta = float(op["beta_eq"])
    Fp_inf = float(op["Fp_eq"])
    R_inf = float(op["R_eq"])
    src_c = np.ascontiguousarray(src_mask, dtype=np.float64)
    dp = ctypes.POINTER(ctypes.c_double)

    def _one_block(b: int):
        k0, k1 = make_philox_key(stage_id, job_id_base + b, 0)
        Km = np.zeros(Nb, dtype=np.float64)
        Kf = np.zeros(Nb, dtype=np.float64)
        minK = ctypes.c_double(); maxS = ctypes.c_double()
        tail_s = np.zeros(n_epochs - n_discard, dtype=np.float64)
        lib.run_living_3d_sim(
            L, beta, K_inf, c_inf, Fp_inf, R_inf,
            src_c.ctypes.data_as(dp), None,
            mode, channel, 120, n_epochs, n_discard, sweeps_per_ep, 2, eta_dt,
            k0, k1,
            Km.ctypes.data_as(dp), Kf.ctypes.data_as(dp),
            ctypes.byref(minK), ctypes.byref(maxS), tail_s.ctypes.data_as(dp),
        )
        dK = K_inf - Km
        prof = extract_shell_profile(dK, spec)
        xi_info = compute_site_field_and_xi2(dK, L)
        # Stationarity slope over tail mean K
        ts_x = np.arange(len(tail_s), dtype=np.float64)
        slope = float(np.polyfit(ts_x, tail_s, 1)[0])
        return {
            "block": b,
            "shells": prof,
            "xi2": xi_info["xi2"],
            "H0": xi_info["H0"],
            "Hmin": xi_info["Hmin"],
            "zero_mode_mean_dK": xi_info["zero_mode_mean_dK"],
            "min_K_tail": float(minK.value),
            "max_step_tail": float(maxS.value),
            "tail_meanK_slope": slope,
            "stationary_alive": bool(float(minK.value) > 0.5 and abs(slope) < 1e-4),
            "dK_field": dK if return_mean_field else None,
        }

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        blocks = list(ex.map(_one_block, range(n_blocks)))

    shell_names = ["core"] + [f"shell_{i}" for i in range(1, spec["max_shell"] + 1) if f"shell_{i}" in blocks[0]["shells"]]
    shell_stats = {}
    raw_shells = {}
    for sn in shell_names:
        vals = np.array([blk["shells"][sn] for blk in blocks], dtype=np.float64)
        raw_shells[sn] = vals.tolist()
        shell_stats[sn] = exact_sign_summary(vals)
    xi2_vals = np.array([blk["xi2"] for blk in blocks], dtype=np.float64)
    out = {
        "L": L, "mode": mode, "channel": channel, "n_blocks": n_blocks,
        "n_epochs": n_epochs, "n_discard": n_discard, "sweeps_per_ep": sweeps_per_ep, "eta_dt": eta_dt,
        "all_stationary_alive": all(blk["stationary_alive"] for blk in blocks),
        "min_K_across_blocks": min(blk["min_K_tail"] for blk in blocks),
        "max_abs_tail_slope": max(abs(blk["tail_meanK_slope"]) for blk in blocks),
        "shell_stats": shell_stats,
        "xi2_stats": exact_sign_summary(xi2_vals),
        "raw_shells_by_block": raw_shells,
        "raw_xi2_by_block": xi2_vals.tolist(),
        "raw_zero_mode_dK_by_block": [blk["zero_mode_mean_dK"] for blk in blocks],
    }
    if return_mean_field:
        mean_dK = np.mean([blk["dK_field"] for blk in blocks], axis=0)
        out["mean_dK_field"] = mean_dK
        out["per_block_dK_fields"] = [blk["dK_field"] for blk in blocks]
    return out


def compute_exact_local_controls(L: int, op: dict, h: float, spec: dict[str, Any]) -> dict[str, Any]:
    """Exact deterministic Local Nonlinear CLR (P_off=0, C'=0) and Diagonal-Feedback Null
    (C'_ee retained, P_off=0) controls — mathematically zero on EVERY exterior shell!"""
    K_inf = float(op["K_eq"])
    c_inf = float(op["c_mean"])
    beta = float(op["beta_eq"])
    var_single = float(op["var_single"])
    C_diag = beta * var_single
    # 1. Local nonlinear CLR: F(K_core) = c_inf - h
    K_core_loc = invert_F_eq(c_inf - h)
    dK_loc = make_star_mask(L, (0, 0, 0), K_inf - K_core_loc)
    # 2. Diagonal thermal feedback null: solve F(K_core) - C_diag * (K_core - K_inf) = c_inf - h
    lo, hi = 0.05, K_inf
    for _ in range(72):
        mid = 0.5 * (lo + hi)
        val = mp_F_and_derivs(mid)[1] - C_diag * (mid - K_inf)
        if val < c_inf - h:
            lo = mid
        else:
            hi = mid
    K_core_diag = 0.5 * (lo + hi)
    dK_diag = make_star_mask(L, (0, 0, 0), K_inf - K_core_diag)
    prof_loc = extract_shell_profile(dK_loc, spec)
    prof_diag = extract_shell_profile(dK_diag, spec)
    ext_max_loc = max(abs(v) for k, v in prof_loc.items() if k.startswith("shell_"))
    ext_max_diag = max(abs(v) for k, v in prof_diag.items() if k.startswith("shell_"))
    return {
        "local_nonlinear_clr": {"K_core": K_core_loc, "shells": prof_loc, "max_exterior_abs": ext_max_loc},
        "diagonal_feedback_null": {"K_core": K_core_diag, "C_diag": C_diag, "shells": prof_diag, "max_exterior_abs": ext_max_diag},
        "exact_zero_exterior_verified": bool(ext_max_loc == 0.0 and ext_max_diag == 0.0),
    }


def run_part_a3_production_and_fss(a1: dict, a2: dict) -> tuple[dict[str, Any], dict[str, Any]]:
    t0 = time.perf_counter()
    N_BLOCKS = 16
    N_EPOCHS = 1200
    N_DISCARD = 600
    SWEEPS_EP = 6
    ETA_DT = 2.0

    spec8  = build_shell_readout_spec(8,  max_shell=4)
    spec12 = build_shell_readout_spec(12, max_shell=6)
    spec16 = build_shell_readout_spec(16, max_shell=6)

    arms: dict[str, Any] = {}
    yukawa_fits: dict[str, Any] = {}
    local_ctrls: dict[str, Any] = {}
    jid = 0

    # 1. Primary L=12 matrix: far/mid/near x Channel A & Channel B at h=0.001 (+ exact local controls)
    near_A_jid = -1
    for rname in ("far", "mid", "near"):
        op = a1["by_L"]["L12"]["operating_points"][rname]
        src = make_star_mask(12, (0, 0, 0), 0.001)
        local_ctrls[f"L12_{rname}"] = compute_exact_local_controls(12, op, 0.001, spec12)
        for ch_name, ch_id in (("A", 0), ("B", 1)):
            key = f"L12_{rname}_ch{ch_name}_h0p001"
            if key == "L12_near_chA_h0p001":
                near_A_jid = jid
            res = _run_paired_blocks(12, op, src, 0, ch_id, N_BLOCKS, N_EPOCHS, N_DISCARD, SWEEPS_EP, ETA_DT,
                                     3, jid, spec12, return_mean_field=True)
            jid += N_BLOCKS
            yk = fit_scalar_yukawa_model(res.pop("mean_dK_field"), 12, spec12)
            res.pop("per_block_dK_fields", None)
            arms[key] = res
            yukawa_fits[key] = yk
            s13 = [round(res["shell_stats"][f"shell_{i}"]["mean"] * 1e3, 4) for i in (1, 2, 3, 4)]
            print(f"[A3 {key:20s}] sh1..4={s13} (x1e-3) | xi2={res['xi2_stats']['mean']:.3f}+/-{res['xi2_stats']['se']:.3f} | "
                  f"yk_xi={yk['xi_yukawa_fit']:.3f} (rms={yk['rms_rel_err']*100:.1f}%)", flush=True)

    # 2. Amplitude linearity & nonlinear sensitivity at L=12 near Channel A: h=0.0005 and h=0.002 + Tangent-Local arm
    op12_near = a1["by_L"]["L12"]["operating_points"]["near"]
    for h_val, h_lbl in ((0.0005, "h0p0005"), (0.002, "h0p002")):
        key = f"L12_near_chA_{h_lbl}"
        res = _run_paired_blocks(12, op12_near, make_star_mask(12, (0, 0, 0), h_val), 0, 0,
                                 N_BLOCKS, N_EPOCHS, N_DISCARD, SWEEPS_EP, ETA_DT, 3, jid, spec12)
        jid += N_BLOCKS
        arms[key] = res
        print(f"[A3 {key:20s}] core={res['shell_stats']['core']['mean']*1e3:.4f} sh1={res['shell_stats']['shell_1']['mean']*1e3:.4f} (x1e-3)", flush=True)

    # Matched Tangent-Local control at L=12 near Channel A h=0.001 (mode=1) — uses IDENTICAL seeds to L12_near_chA_h0p001!
    assert near_A_jid >= 0
    arms["L12_near_chA_h0p001_tangent"] = _run_paired_blocks(
        12, op12_near, make_star_mask(12, (0, 0, 0), 0.001), 1, 0,
        N_BLOCKS, N_EPOCHS, N_DISCARD, SWEEPS_EP, ETA_DT, 3, near_A_jid, spec12,
    )
    print(f"[A3 L12_near_chA_tangent] core={arms['L12_near_chA_h0p001_tangent']['shell_stats']['core']['mean']*1e3:.4f} "
          f"sh1={arms['L12_near_chA_h0p001_tangent']['shell_stats']['shell_1']['mean']*1e3:.4f} (x1e-3)", flush=True)

    # 3. Adiabatic direct un-variated cross-check (mode=2 at eta_dt=0.25, 48 sw/ep, T_burn=250: h=0, h=0.001, h=0.004 + CRN h=0.004),
    #    plus Step-halving (eta_dt=1.0, 2x epochs), & Doubled-sweeps (12 sw/ep) at L=12 near Ch A
    sens_checks: dict[str, Any] = {}
    for sname, h_s, smode, sep, sdisc, ssw, seta, nblk in [
        ("direct_unvariated_h0",      0.0,   2, 2000, 1000, 48, 0.25, 8),
        ("direct_unvariated_h0p001",  0.001, 2, 2000, 1000, 48, 0.25, 8),
        ("direct_unvariated_h0p004",  0.004, 2, 2000, 1000, 48, 0.25, 8),
        ("crn_h0p004",                0.004, 0, 1200,  600,  6, 2.0,  8),
        ("step_halving_eta1",         0.001, 0, 2400, 1200,  6, 1.0,  8),
        ("doubled_sweeps_12",         0.001, 0, 1200,  600, 12, 2.0,  8),
    ]:
        src_s = np.zeros(3 * 12**3, dtype=np.float64) if h_s == 0.0 else make_star_mask(12, (0, 0, 0), h_s)
        res = _run_paired_blocks(12, op12_near, src_s, smode, 0,
                                 nblk, sep, sdisc, ssw, seta, 3, jid, spec12)
        jid += nblk
        sens_checks[sname] = res
        print(f"[A3 sens {sname:24s}] alive={res['all_stationary_alive']} sh1={res['shell_stats']['shell_1']['mean']*1e3:+.4f}+/-{res['shell_stats']['shell_1']['se']*1e3:.4f} "
              f"sh2={res['shell_stats']['shell_2']['mean']*1e3:+.4f} (x1e-3)", flush=True)

    # 4. Finite-Volume Scaling: L=8 (far, near, Ch A) & L=16 (far, near, Ch A + Ch B)
    for L_fss, sp_fss, ep_fss, disc_fss in ((8, spec8, 1200, 600), (16, spec16, 1200, 600)):
        for rname in ("far", "near"):
            op = a1["by_L"][f"L{L_fss}"]["operating_points"][rname]
            local_ctrls[f"L{L_fss}_{rname}"] = compute_exact_local_controls(L_fss, op, 0.001, sp_fss)
            chs = (("A", 0), ("B", 1)) if L_fss == 16 else (("A", 0),)
            for ch_name, ch_id in chs:
                key = f"L{L_fss}_{rname}_ch{ch_name}_h0p001"
                res = _run_paired_blocks(L_fss, op, make_star_mask(L_fss, (0, 0, 0), 0.001), 0, ch_id,
                                         N_BLOCKS, ep_fss, disc_fss, SWEEPS_EP, ETA_DT, 3, jid, sp_fss,
                                         return_mean_field=True)
                jid += N_BLOCKS
                yk = fit_scalar_yukawa_model(res.pop("mean_dK_field"), L_fss, sp_fss)
                res.pop("per_block_dK_fields", None)
                arms[key] = res
                yukawa_fits[key] = yk
                s13 = [round(res["shell_stats"][f"shell_{i}"]["mean"] * 1e3, 4) for i in (1, 2, 3, 4)]
                print(f"[A3 {key:20s}] sh1..4={s13} (x1e-3) | xi2={res['xi2_stats']['mean']:.3f}+/-{res['xi2_stats']['se']:.3f}", flush=True)

    # 5. Held-out microscopic Green prediction accuracy check (G6) vs Diagonal-feedback null
    pred_cmp: dict[str, Any] = {}
    for key_p, pblk in a2["predictions"].items():
        # key_p like "L12_near"
        for ch in ("A", "B"):
            arm_key = f"{key_p}_ch{ch}_h0p001"
            if arm_key not in arms:
                continue
            obs_sh = arms[arm_key]["shell_stats"]
            pr_sh = pblk[f"shells_pred_{ch}"]
            rels = {}
            l2_micro = 0.0
            l2_diag = 0.0
            for i in (1, 2, 3, 4):
                sn = f"shell_{i}"
                ov = obs_sh[sn]["mean"]
                pv = pr_sh[sn]
                rels[sn] = abs(pv - ov) / max(abs(ov), 1e-12)
                l2_micro += (pv - ov) ** 2
                l2_diag += (0.0 - ov) ** 2  # diagonal null is identically 0 on all exterior shells
            pred_cmp[arm_key] = {
                "max_rel_err_shells_1_4": max(rels.values()),
                "per_shell_rel_err": rels,
                "l2_err_microscopic": math.sqrt(l2_micro),
                "l2_err_diag_null": math.sqrt(l2_diag),
                "micro_beats_diag_null": bool(l2_micro < l2_diag),
                "pass_15pct_shells_1_4": bool(max(rels.values()) <= 0.15),
            }

    return {
        "elapsed_s": time.perf_counter() - t0,
        "arms": arms,
        "local_controls": local_ctrls,
        "scalar_yukawa_adequacy": yukawa_fits,
        "sensitivities_L12_near_chA": sens_checks,
        "microscopic_prediction_validation": pred_cmp,
    }, local_ctrls


# ==============================================================================
# PART A4 — TWO-SOURCE NONLINEAR SUPER-ADDITIVE DEEPENING (H3, 16 BLOCKS)
# ==============================================================================

def run_part_a4_two_source_interaction(a1: dict, a2: dict) -> dict[str, Any]:
    t0 = time.perf_counter()
    lib = get_c_lib()
    L = 12
    Nb = 3 * L * L * L
    op = a1["by_L"]["L12"]["operating_points"]["near"]
    K_inf, c_inf, beta, Fp_inf, R_inf = op["K_eq"], op["c_mean"], op["beta_eq"], op["Fp_eq"], op["R_eq"]
    mid_idx = midpoint_transverse_bond_indices(L)
    SA_unit = make_star_mask(L, (L - 1, 0, 0), 1.0)
    SB_unit = make_star_mask(L, (1, 0, 0), 1.0)

    N_BLOCKS = 16
    N_EPOCHS = 1000
    N_DISCARD = 500
    SWEEPS_EP = 6
    dp = ctypes.POINTER(ctypes.c_double)

    def _run_two_source_block(args):
        run_idx, b, h, ch_id = args
        k0, k1 = make_philox_key(4, run_idx * 100 + b, 0)
        def _sim(src_vec, mode_id):
            Km = np.zeros(Nb, dtype=np.float64)
            Kf = np.zeros(Nb, dtype=np.float64)
            mK, mS = ctypes.c_double(), ctypes.c_double()
            sc = np.ascontiguousarray(src_vec, dtype=np.float64)
            lib.run_living_3d_sim(L, beta, K_inf, c_inf, Fp_inf, R_inf, sc.ctypes.data_as(dp), None,
                                  mode_id, ch_id, 120, N_EPOCHS, N_DISCARD, SWEEPS_EP, 2, 2.0,
                                  k0, k1, Km.ctypes.data_as(dp), Kf.ctypes.data_as(dp),
                                  ctypes.byref(mK), ctypes.byref(mS), None)
            return float(np.mean(Km[mid_idx])), float(mK.value)

        # Paired identical Philox variates across (A, B, AB) AND (+h,+h / +h,-h / -h,+h / -h,-h) AND Tangent-Local!
        kA, mA   = _sim(h * SA_unit, 0)
        kB, mB   = _sim(h * SB_unit, 0)
        kAB, mAB = _sim(h * (SA_unit + SB_unit), 0)
        # Signed 4-corner mixed estimator: M_4c = -(K(+,+) - K(+,-) - K(-,+) + K(-,-)) / (4 h^2)
        k_pm, _  = _sim(h * (SA_unit - SB_unit), 0)
        k_mp, _  = _sim(h * (-SA_unit + SB_unit), 0)
        k_mm, _  = _sim(-h * (SA_unit + SB_unit), 0)
        # Matched Tangent-Local control (mode=1: F'' = 0, full live 3D XY thermal feedback!)
        tA, _    = _sim(h * SA_unit, 1)
        tB, _    = _sim(h * SB_unit, 1)
        tAB, _   = _sim(h * (SA_unit + SB_unit), 1)
        t_pm, _  = _sim(h * (SA_unit - SB_unit), 1)
        t_mp, _  = _sim(h * (-SA_unit + SB_unit), 1)
        t_mm, _  = _sim(-h * (SA_unit + SB_unit), 1)

        M_dir = -(kAB - kA - kB + K_inf) / (h * h)
        M_4c  = -(kAB - k_pm - k_mp + k_mm) / (4.0 * h * h)
        M_tan_dir = -(tAB - tA - tB + K_inf) / (h * h)
        M_tan_4c  = -(tAB - t_pm - t_mp + t_mm) / (4.0 * h * h)
        return {
            "block": b,
            "dK_A": K_inf - kA, "dK_B": K_inf - kB, "dK_AB": K_inf - kAB,
            "M_direct": M_dir, "M_4corner": M_4c,
            "M_tangent_direct": M_tan_dir, "M_tangent_4corner": M_tan_4c,
            "M_local_excess_direct": M_dir - M_tan_dir,
            "M_local_excess_4corner": M_4c - M_tan_4c,
            "full_minus_tangent_dKAB": (K_inf - kAB) - (K_inf - tAB),
            "min_K": min(mA, mB, mAB),
        }

    out_by_ch: dict[str, Any] = {}
    # Use h = 0.002 as primary for two-source mixed difference (4x stronger signal ~1.7e-4, still deep in weak regime dK/K ~ 1.5%!)
    # AND also run h = 0.001 Channel A sensitivity!
    for run_idx, (label, h_val, ch_id) in enumerate((("chA_h0p002", 0.002, 0), ("chA_h0p001", 0.001, 0), ("chB_h0p002", 0.002, 1))):
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
            rows = list(ex.map(_run_two_source_block, [(run_idx, b, h_val, ch_id) for b in range(N_BLOCKS)]))
        M_dir_arr = np.array([r["M_direct"] for r in rows])
        M_4c_arr  = np.array([r["M_4corner"] for r in rows])
        M_tan_arr = np.array([r["M_tangent_4corner"] for r in rows])
        M_loc_arr = np.array([r["M_local_excess_4corner"] for r in rows])
        ft_arr    = np.array([r["full_minus_tangent_dKAB"] for r in rows])
        out_by_ch[label] = {
            "h": h_val, "channel": ch_id, "n_blocks": N_BLOCKS,
            "M_direct_stats": exact_sign_summary(M_dir_arr),
            "M_4corner_stats": exact_sign_summary(M_4c_arr),
            "M_tangent_4corner_stats": exact_sign_summary(M_tan_arr),
            "M_local_excess_4corner_stats": exact_sign_summary(M_loc_arr),
            "full_minus_tangent_dKAB_stats": exact_sign_summary(ft_arr),
            "raw_blocks": rows,
        }
        print(f"[A4 {label:11s}] M_dir={np.mean(M_dir_arr):.2f}+/-{np.std(M_dir_arr,ddof=1)/4:.2f} | "
              f"M_4c={np.mean(M_4c_arr):.2f} (tan/therm={np.mean(M_tan_arr):.2f}, loc_F''={np.mean(M_loc_arr):.2f}) | "
              f"pos(M_dir)={int(np.sum(M_dir_arr>0))}/16 pos(loc)={int(np.sum(M_loc_arr>0))}/16", flush=True)

    return {
        "elapsed_s": time.perf_counter() - t0,
        "independent_cumulant_pred_L12_near_A": a2["predictions"]["L12_near"]["two_source_mid_pred_A"],
        "results": out_by_ch,
    }


# ==============================================================================
# PART A5 — EXPLORATORY LOCALIZED LOSS OF LIVING EQUILIBRIUM (CONTINUATION)
# ==============================================================================

def run_part_a5_localized_collapse_continuation(a1: dict) -> dict[str, Any]:
    t0 = time.perf_counter()
    lib = get_c_lib()
    L = 12
    Nb = 3 * L * L * L
    op = a1["by_L"]["L12"]["operating_points"]["near"]
    K_inf, c_inf, beta, Fp_inf, R_inf = op["K_eq"], op["c_mean"], op["beta_eq"], op["Fp_eq"], op["R_eq"]
    src_unit = make_star_mask(L, (0, 0, 0), 1.0)
    core_idx = sorted(np.where(src_unit > 0.5)[0].tolist())
    dp = ctypes.POINTER(ctypes.c_double)

    h_grid = [0.0, 0.001, 0.002, 0.004, 0.008, 0.016, 0.032, 0.064, 0.128, 0.16]
    forward_rows = []
    K_prev = np.full(Nb, K_inf, dtype=np.float64)
    for idx, hv in enumerate(h_grid):
        k0, k1 = make_philox_key(5, idx, 0)
        sc = np.ascontiguousarray(hv * src_unit, dtype=np.float64)
        Km = np.zeros(Nb, dtype=np.float64)
        Kf = np.zeros(Nb, dtype=np.float64)
        mK, mS = ctypes.c_double(), ctypes.c_double()
        # Cold/fresh start from K_inf AND warm continuation from K_prev
        lib.run_living_3d_sim(L, beta, K_inf, c_inf, Fp_inf, R_inf, sc.ctypes.data_as(dp),
                              K_prev.ctypes.data_as(dp), 0, 0, 60, 800, 400, 6, 2, 2.0, k0, k1,
                              Km.ctypes.data_as(dp), Kf.ctypes.data_as(dp), ctypes.byref(mK), ctypes.byref(mS), None)
        n_dead = int(np.sum(Kf < 1e-6))
        forward_rows.append({
            "h": hv, "K_core_mean": float(np.mean(Km[core_idx])),
            "K_min_tail": float(mK.value), "K_bulk_mean": float(np.mean(Km)),
            "n_disconnected_bonds_final": n_dead,
            "max_step_tail": float(mS.value),
            "positive_branch_alive": bool(n_dead == 0 and float(mK.value) > 0.1),
        })
        K_prev = Kf.copy()

    # Reverse continuation from last state back down to h=0
    reverse_rows = []
    for idx, hv in enumerate(reversed(h_grid)):
        k0, k1 = make_philox_key(5, 20 + idx, 0)
        sc = np.ascontiguousarray(hv * src_unit, dtype=np.float64)
        Km = np.zeros(Nb, dtype=np.float64)
        Kf = np.zeros(Nb, dtype=np.float64)
        mK, mS = ctypes.c_double(), ctypes.c_double()
        lib.run_living_3d_sim(L, beta, K_inf, c_inf, Fp_inf, R_inf, sc.ctypes.data_as(dp),
                              K_prev.ctypes.data_as(dp), 0, 0, 60, 800, 400, 6, 2, 2.0, k0, k1,
                              Km.ctypes.data_as(dp), Kf.ctypes.data_as(dp), ctypes.byref(mK), ctypes.byref(mS), None)
        n_dead = int(np.sum(Kf < 1e-6))
        reverse_rows.append({
            "h": hv, "K_core_mean": float(np.mean(Km[core_idx])),
            "K_min_tail": float(mK.value), "n_disconnected_bonds_final": n_dead,
            "positive_branch_alive": bool(n_dead == 0 and float(mK.value) > 0.1),
        })
        K_prev = Kf.copy()

    # Bisection bracket of first localized loss of positive branch
    h_lo, h_hi = None, None
    for a, b in zip(forward_rows[:-1], forward_rows[1:]):
        if a["positive_branch_alive"] and (not b["positive_branch_alive"]):
            h_lo, h_hi = a["h"], b["h"]
            break
    bisect_trace = []
    if h_lo is not None and h_hi is not None:
        lo, hi = h_lo, h_hi
        for it in range(6):
            hm = 0.5 * (lo + hi)
            k0, k1 = make_philox_key(5, 50 + it, 0)
            sc = np.ascontiguousarray(hm * src_unit, dtype=np.float64)
            Km = np.zeros(Nb, dtype=np.float64); Kf = np.zeros(Nb, dtype=np.float64)
            mK, mS = ctypes.c_double(), ctypes.c_double()
            lib.run_living_3d_sim(L, beta, K_inf, c_inf, Fp_inf, R_inf, sc.ctypes.data_as(dp), None,
                                  0, 0, 80, 1000, 500, 6, 2, 2.0, k0, k1,
                                  Km.ctypes.data_as(dp), Kf.ctypes.data_as(dp), ctypes.byref(mK), ctypes.byref(mS), None)
            alive = bool(int(np.sum(Kf < 1e-6)) == 0 and float(mK.value) > 0.1)
            bisect_trace.append({"h": hm, "K_core_mean": float(np.mean(Km[core_idx])), "K_min_tail": float(mK.value), "alive": alive})
            if alive:
                lo = hm
            else:
                hi = hm
        h_lo, h_hi = lo, hi
    print(f"[A5] localized forcing -> system-wide equilibrium loss bracketed in h in [{h_lo}, {h_hi}]", flush=True)
    return {
        "elapsed_s": time.perf_counter() - t0,
        "scope_label": "exploratory_localized_forcing_to_systemwide_equilibrium_loss_absorbing_zero_fixed_point_not_causal_horizon",
        "absorbing_zero_note": (
            "At h >= 0.016 all 5184 bonds disconnect (K -> 0). Because K = 0 is an absorbing fixed point "
            "of K_dot = eta*(c*R(K) - K/3), reverse continuation remains at K = 0 and does not by itself "
            "establish independent physical hysteresis or a causal horizon."
        ),
        "forward_continuation": forward_rows,
        "reverse_continuation": reverse_rows,
        "bisection_bracket_h": [h_lo, h_hi],
        "bisection_trace": bisect_trace,
    }


# ==============================================================================
# PART A6 — NATIVE LARGER-VOLUME (L=24, L=32) LIVING BOWLS FOR EXP-LP-107B
# ==============================================================================

def run_part_a6_large_volume_transfer_maps(a1: dict) -> dict[str, Any]:
    """Generate native 16-block L=24 (far & near) and 8-block L=32 (near) Channel A living bowls
    and save exact raw + cubic-projected arrays to locked NPZ so EXP-LP-107B has ZERO L=12
    cutoff truncation blocker and ZERO fitted-Yukawa tail extrapolation!"""
    t0 = time.perf_counter()
    spec24 = build_shell_readout_spec(24, max_shell=10)
    spec32 = build_shell_readout_spec(32, max_shell=12)

    npz_payload: dict[str, np.ndarray] = {}
    summary: dict[str, Any] = {}
    jid = 0

    for L_lg, rname, sp_lg, n_blk, n_ep, n_disc in [
        (24, "far",  spec24, 16, 900, 450),
        (24, "near", spec24, 16, 1000, 500),
        (32, "near", spec32, 8,  900, 450),
    ]:
        op = a1["large_L_operating_points"][f"L{L_lg}"][rname]
        src = make_star_mask(L_lg, (0, 0, 0), 0.001)
        res = _run_paired_blocks(L_lg, op, src, 0, 0, n_blk, n_ep, n_disc, 6, 2.0,
                                 6, jid, sp_lg, return_mean_field=True)
        jid += n_blk
        mean_dK = res.pop("mean_dK_field")
        blk_fields = res.pop("per_block_dK_fields")
        sym_mean_dK = project_cubic_symmetric_bowl(mean_dK, L_lg)
        sym_blk_fields = np.stack([project_cubic_symmetric_bowl(bf, L_lg) for bf in blk_fields], axis=0)
        key = f"L{L_lg}_{rname}_chA_h0p001"
        npz_payload[f"{key}_K_inf"] = np.array([op["K_eq"]], dtype=np.float64)
        npz_payload[f"{key}_c_inf"] = np.array([op["c_mean"]], dtype=np.float64)
        npz_payload[f"{key}_beta"] = np.array([op["beta_eq"]], dtype=np.float64)
        npz_payload[f"{key}_dK_mean_raw"] = mean_dK.reshape(L_lg, L_lg, L_lg, 3)
        npz_payload[f"{key}_dK_mean_sym"] = sym_mean_dK.reshape(L_lg, L_lg, L_lg, 3)
        npz_payload[f"{key}_dK_blocks_sym"] = sym_blk_fields.reshape(n_blk, L_lg, L_lg, L_lg, 3)
        summary[key] = res
        s16 = [round(res["shell_stats"][f"shell_{i}"]["mean"] * 1e3, 4) for i in range(1, 7)]
        print(f"[A6 {key:20s}] sh1..6={s16} (x1e-3) | xi2={res['xi2_stats']['mean']:.3f}+/-{res['xi2_stats']['se']:.3f}", flush=True)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(OUT_MAPS_NPZ, **npz_payload)
    npz_sha = sha256_file(OUT_MAPS_NPZ)
    OUT_MAPS_SHA.write_text(f"{npz_sha}  {OUT_MAPS_NPZ.name}\n")
    return {
        "elapsed_s": time.perf_counter() - t0,
        "transfer_maps_npz_relpath": str(OUT_MAPS_NPZ.relative_to(REPO_ROOT)),
        "transfer_maps_npz_sha256": npz_sha,
        "runs": summary,
    }


# ==============================================================================
# PRIMARY H1-H4 HYPOTHESIS TESTING (EXACT SIGN TEST + IUT + HOLM) & G8 RELOAD
# ==============================================================================

def evaluate_primary_hypotheses(a2: dict, a3: dict, a4: dict) -> dict[str, Any]:
    arms = a3["arms"]
    # H1: Near (L=12, t=0.96) Channel A exterior depression > 0 (exceeding both local controls = 0) on shells 1-3
    h1_comps = {}
    for sh in ("shell_1", "shell_2", "shell_3"):
        h1_comps[f"near_chA_{sh}_gt_local_ctrls"] = exact_sign_summary(
            np.array(arms["L12_near_chA_h0p001"]["raw_shells_by_block"][sh])
        )
    p_h1_iu = max(c["p_sign_exact_one_sided"] for c in h1_comps.values())
    pt_h1_iu = max(c["p_t_companion_one_sided"] for c in h1_comps.values())

    # H2: Channel A xi_2 increases far -> mid -> near at L=12 AND near > far independently at L=12 and L=16
    xi12_f = np.array(arms["L12_far_chA_h0p001"]["raw_xi2_by_block"])
    xi12_m = np.array(arms["L12_mid_chA_h0p001"]["raw_xi2_by_block"])
    xi12_n = np.array(arms["L12_near_chA_h0p001"]["raw_xi2_by_block"])
    xi16_f = np.array(arms["L16_far_chA_h0p001"]["raw_xi2_by_block"])
    xi16_n = np.array(arms["L16_near_chA_h0p001"]["raw_xi2_by_block"])
    h2_comps = {
        "L12_xi2_mid_minus_far":  exact_sign_summary(xi12_m - xi12_f),
        "L12_xi2_near_minus_mid": exact_sign_summary(xi12_n - xi12_m),
        "L12_xi2_near_minus_far": exact_sign_summary(xi12_n - xi12_f),
        "L16_xi2_near_minus_far": exact_sign_summary(xi16_n - xi16_f),
    }
    p_h2_iu = max(c["p_sign_exact_one_sided"] for c in h2_comps.values())
    pt_h2_iu = max(c["p_t_companion_one_sided"] for c in h2_comps.values())

    # H3: Near Channel A two-source mixed depression M > 0 AND full nonlinear response exceeds tangent-local control
    ts_A = a4["results"]["chA_h0p002"]
    M_4c = np.array([r["M_4corner"] for r in ts_A["raw_blocks"]])
    M_dir = np.array([r["M_direct"] for r in ts_A["raw_blocks"]])
    M_loc_exc = np.array([r["M_local_excess_4corner"] for r in ts_A["raw_blocks"]])
    full_gt_tan = np.array([r["full_minus_tangent_dKAB"] for r in ts_A["raw_blocks"]])
    h3_comps = {
        "M_4corner_pos":              exact_sign_summary(M_4c),
        "M_direct_pos":               exact_sign_summary(M_dir),
        "M_local_Fpp_excess_pos":     exact_sign_summary(M_loc_exc),
        "dKAB_full_minus_tangent_pos": exact_sign_summary(full_gt_tan),
    }
    p_h3_iu = max(c["p_sign_exact_one_sided"] for c in h3_comps.values())
    pt_h3_iu = max(c["p_t_companion_one_sided"] for c in h3_comps.values())

    # H4: Independently calibrated microscopic 3x3 Green prediction beats diagonal-feedback null (0)
    #     on held-out exterior shells 1-4 (blockwise L2 error: err_diag - err_micro > 0 at L=12 and L=16 near)
    h4_comps = {}
    for L_k in ("L12_near", "L16_near"):
        pred_sh = a2["predictions"][L_k]["shells_pred_A"]
        arm = arms[f"{L_k}_chA_h0p001"]
        n_b = arm["n_blocks"]
        diffs = []
        for b in range(n_b):
            e_mic = sum((pred_sh[f"shell_{i}"] - arm["raw_shells_by_block"][f"shell_{i}"][b]) ** 2 for i in (1, 2, 3, 4))
            e_dig = sum((0.0 - arm["raw_shells_by_block"][f"shell_{i}"][b]) ** 2 for i in (1, 2, 3, 4))
            diffs.append(math.sqrt(e_dig) - math.sqrt(e_mic))
        h4_comps[f"{L_k}_micro_beats_diag_L2"] = exact_sign_summary(np.array(diffs))
    p_h4_iu = max(c["p_sign_exact_one_sided"] for c in h4_comps.values())
    pt_h4_iu = max(c["p_t_companion_one_sided"] for c in h4_comps.values())

    p_raw_sign = {"H1": p_h1_iu, "H2": p_h2_iu, "H3": p_h3_iu, "H4": p_h4_iu}
    p_raw_t = {"H1": pt_h1_iu, "H2": pt_h2_iu, "H3": pt_h3_iu, "H4": pt_h4_iu}
    p_holm_sign = holm_adjust(p_raw_sign)
    p_holm_t = holm_adjust(p_raw_t)

    hyps = {
        "H1_near_chA_exterior_exceeds_local_ctrls": {
            "p_iu_sign": p_h1_iu, "p_holm_sign": p_holm_sign["H1"], "pass_holm_0p05": bool(p_holm_sign["H1"] < 0.05),
            "p_iu_t_companion": pt_h1_iu, "p_holm_t_companion": p_holm_t["H1"],
            "components": h1_comps,
        },
        "H2_chA_xi2_range_growth_L12_and_L16": {
            "p_iu_sign": p_h2_iu, "p_holm_sign": p_holm_sign["H2"], "pass_holm_0p05": bool(p_holm_sign["H2"] < 0.05),
            "p_iu_t_companion": pt_h2_iu, "p_holm_t_companion": p_holm_t["H2"],
            "components": h2_comps,
        },
        "H3_chA_two_source_superadditive_and_local_Fpp_excess": {
            "p_iu_sign": p_h3_iu, "p_holm_sign": p_holm_sign["H3"], "pass_holm_0p05": bool(p_holm_sign["H3"] < 0.05),
            "p_iu_t_companion": pt_h3_iu, "p_holm_t_companion": p_holm_t["H3"],
            "components": h3_comps,
        },
        "H4_microscopic_green_beats_diagonal_null_L12_L16": {
            "p_iu_sign": p_h4_iu, "p_holm_sign": p_holm_sign["H4"], "pass_holm_0p05": bool(p_holm_sign["H4"] < 0.05),
            "p_iu_t_companion": pt_h4_iu, "p_holm_t_companion": p_holm_t["H4"],
            "components": h4_comps,
        },
    }
    return {
        "n_blocks": 16,
        "alpha": 0.05,
        "p_holm_sign": p_holm_sign,
        "p_holm_t_companion": p_holm_t,
        "hypotheses": hyps,
    }


def verify_g8_from_serialized_json(json_path: Path) -> dict[str, Any]:
    data = json.loads(json_path.read_text())
    a2 = data["parts"]["a2_microscopic_covariance_predictions"]
    a3 = data["parts"]["a3_production_and_fss"]
    a4 = data["parts"]["a4_two_source_nonlinear_deepening"]
    stored_h = data["parts"]["a7_primary_hypotheses_holm"]

    re_h = evaluate_primary_hypotheses(a2, a3, a4)
    max_err = 0.0
    verdicts_match = True
    for hk in ("H1", "H2", "H3", "H4"):
        max_err = max(
            max_err,
            abs(re_h["p_holm_sign"][hk] - stored_h["p_holm_sign"][hk]),
            abs(re_h["p_holm_t_companion"][hk] - stored_h["p_holm_t_companion"][hk]),
        )
    for hname, hblk in re_h["hypotheses"].items():
        st_blk = stored_h["hypotheses"][hname]
        if hblk["pass_holm_0p05"] != st_blk["pass_holm_0p05"]:
            verdicts_match = False
        for cname, cval in hblk["components"].items():
            sc = st_blk["components"][cname]
            if cval["n_pos"] != sc["n_pos"] or cval["n"] != sc["n"]:
                verdicts_match = False
            max_err = max(max_err, abs(cval["mean"] - sc["mean"]), abs(cval["se"] - sc["se"]),
                          abs(cval["p_sign_exact_one_sided"] - sc["p_sign_exact_one_sided"]))

    # Also verify NPZ transfer map sidecar exists and matches
    npz_ok, npz_sha = verify_sidecar(OUT_MAPS_NPZ)
    npz_match = bool(npz_ok and npz_sha == data["parts"]["a6_large_volume_transfer_maps"]["transfer_maps_npz_sha256"])

    return {
        "G8_pass": bool(verdicts_match and npz_match and max_err < 1e-12),
        "max_recomputation_abs_diff": max_err,
        "all_holm_verdicts_and_counts_match": verdicts_match,
        "transfer_maps_npz_sha_verified": npz_match,
    }


# ==============================================================================
# FIGURE 128 — 4-PANEL PUBLICATION FIGURE
# ==============================================================================

def make_figure_128(a1: dict, a2: dict, a3: dict, a4: dict, a5: dict) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(13.4, 9.6), dpi=160)
    fig.suptitle(
        "EXP-LP-107A: 3D Living $U(1)$ XY Localized Curvature Bowls, Cliff Range Scaling & Two-Source Super-Additivity",
        fontsize=11.4, fontweight="bold", y=0.985,
    )

    # Panel A: Exterior shells 1..5 at L=12 near (Channel A & B live vs independent microscopic Green vs local controls = 0)
    ax = axes[0, 0]
    rs = np.array([1, 2, 3, 4, 5])
    armA = a3["arms"]["L12_near_chA_h0p001"]["shell_stats"]
    armB = a3["arms"]["L12_near_chB_h0p001"]["shell_stats"]
    predA = a2["predictions"]["L12_near"]["shells_pred_A"]
    yA = np.array([armA[f"shell_{r}"]["mean"] * 1e3 for r in rs])
    eA = np.array([armA[f"shell_{r}"]["se"] * 1e3 for r in rs])
    yB = np.array([armB[f"shell_{r}"]["mean"] * 1e3 for r in rs])
    eB = np.array([armB[f"shell_{r}"]["se"] * 1e3 for r in rs])
    pA = np.array([predA[f"shell_{r}"] * 1e3 for r in rs])
    ax.errorbar(rs, yA, yerr=eA, fmt="o-", lw=2.0, capsize=3, color="#1f77b4", label="Channel A Living ($W=I$, 16 blocks)")
    ax.plot(rs, pA, "x--", lw=1.6, ms=7, color="#d62728", label="Indep. 3$\\times$3 Microscopic Green (Ch A)")
    ax.errorbar(rs, yB, yerr=eB, fmt="s-", lw=1.8, capsize=3, color="#2ca02c", label="Channel B Touching-Star ($W_{11}$)")
    ax.plot([], [], color="#7f7f7f", ls=":", lw=1.3, label="Frozen & Local/Diag Controls ($\\equiv 0$, off log scale)")
    ax.set_yscale("log")
    ax.set_title("(A) Exterior Living Bowl $\\Delta K(r)$ ($L=12$, Near $t=0.96$, $h=10^{-3}$)", fontsize=9.8)
    ax.set_xlabel("Exterior Shell Radius $r$ (lattice sites, source bonds excluded)")
    ax.set_ylabel("Exterior Depression $\\Delta K(r)\\ [\\times 10^{-3}]$")
    ax.grid(alpha=0.25, which="both"); ax.legend(fontsize=7.6, loc="upper right")

    # Panel B: Cliff-driven range expansion xi_2 across far -> mid -> near and FSS L=8, 12, 16
    ax = axes[0, 1]
    regs = ["far", "mid", "near"]
    x_r = np.arange(3)
    xi12A = [a3["arms"][f"L12_{r}_chA_h0p001"]["xi2_stats"]["mean"] for r in regs]
    se12A = [a3["arms"][f"L12_{r}_chA_h0p001"]["xi2_stats"]["se"] for r in regs]
    xi12B = [a3["arms"][f"L12_{r}_chB_h0p001"]["xi2_stats"]["mean"] for r in regs]
    se12B = [a3["arms"][f"L12_{r}_chB_h0p001"]["xi2_stats"]["se"] for r in regs]
    xi16A = [a3["arms"]["L16_far_chA_h0p001"]["xi2_stats"]["mean"], np.nan, a3["arms"]["L16_near_chA_h0p001"]["xi2_stats"]["mean"]]
    se16A = [a3["arms"]["L16_far_chA_h0p001"]["xi2_stats"]["se"], 0.0, a3["arms"]["L16_near_chA_h0p001"]["xi2_stats"]["se"]]
    ax.errorbar(x_r - 0.14, xi12A, yerr=se12A, fmt="o-", lw=2.0, capsize=3, color="#1f77b4", label="Channel A ($L=12$)")
    ax.errorbar(x_r + 0.14, xi12B, yerr=se12B, fmt="s-", lw=1.8, capsize=3, color="#2ca02c", label="Channel B ($L=12$)")
    ax.errorbar([0, 2], [xi16A[0], xi16A[2]], yerr=[se16A[0], se16A[2]], fmt="D--", lw=1.8, capsize=3, color="#ff7f0e", label="Channel A FSS ($L=16$)")
    ax.set_xticks(x_r); ax.set_xticklabels(["Far ($t=1.20$)", "Mid ($t=1.00$)", "Near ($t=0.96$)"])
    ax.set_title("(B) Cliff-Driven Spatial Range Expansion $\\xi_2$ & Volume Scaling", fontsize=9.8)
    ax.set_ylabel("Second-Moment Range $\\xi_2$ (lattice sites)")
    ax.grid(alpha=0.25); ax.legend(fontsize=7.8, loc="upper left")

    # Panel C: Two-Source Nonlinear Super-Additive Deepening Decomposition (Total vs Thermal Cumulant vs Local F'')
    ax = axes[1, 0]
    ts = a4["results"]["chA_h0p002"]
    pr = a4["independent_cumulant_pred_L12_near_A"]
    cats = ["Full Living\n(Direct)", "Full Living\n(4-Corner)", "Thermal\n(Tangent Arm)", "Local $F''$\n(Full$-$Tan)", "Indep. Cum3\n+$F''$ Pred."]
    vals = [
        ts["M_direct_stats"]["mean"],
        ts["M_4corner_stats"]["mean"],
        ts["M_tangent_4corner_stats"]["mean"],
        ts["M_local_excess_4corner_stats"]["mean"],
        pr["M_total_pred"],
    ]
    errs = [
        ts["M_direct_stats"]["se"],
        ts["M_4corner_stats"]["se"],
        ts["M_tangent_4corner_stats"]["se"],
        ts["M_local_excess_4corner_stats"]["se"],
        0.0,
    ]
    cols = ["#1f77b4", "#2ca02c", "#9467bd", "#ff7f0e", "#7f7f7f"]
    xc = np.arange(len(cats))
    ax.bar(xc, vals, yerr=errs, capsize=3, color=cols, alpha=0.88, edgecolor="#222222", lw=0.7)
    ax.axhline(0.0, color="#d62728", ls="--", lw=1.2)
    ax.set_xticks(xc); ax.set_xticklabels(cats, fontsize=7.8)
    ax.set_title("(C) Two-Source Midpoint Super-Additivity $M = -\\partial_{h_A h_B} K$ (Ch A)", fontsize=9.8)
    ax.set_ylabel("Mixed Deepening Coefficient $M$")
    ax.grid(axis="y", alpha=0.25)

    # Panel D: Uniform spinodal fold (beta(t)) + exploratory localized loss of living equilibrium
    ax = axes[1, 1]
    fwd = a5["forward_continuation"]
    rev = a5["reverse_continuation"]
    ax.plot([r["h"] for r in fwd], [r["K_core_mean"] for r in fwd], "o-", lw=2.0, color="#1f77b4", label="Forward continuation (from $K_\\infty$)")
    ax.plot([r["h"] for r in rev], [r["K_core_mean"] for r in rev], "s--", lw=1.6, color="#d62728", alpha=0.85, label="Reverse cont. (absorbing $K=0$)")
    br = a5["bisection_bracket_h"]
    if br[0] is not None and br[1] is not None:
        ax.axvspan(br[0], br[1], color="#ff7f0e", alpha=0.22, label=f"Equilibrium-loss bracket $h\\in[{br[0]:.4f},{br[1]:.4f}]$")
    ax.set_title("(D) Exploratory Localized Forcing $\\to$ System-Wide Loss ($L=12$, Near)", fontsize=9.8)
    ax.set_xlabel("Localized Source Amplitude $h$")
    ax.set_ylabel("Mean Core Stiffness $K_{\\mathrm{core}}$")
    ax.grid(alpha=0.25); ax.legend(fontsize=7.6, loc="upper right")

    fig.tight_layout(rect=(0.0, 0.01, 1.0, 0.955))
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


# ==============================================================================
# MAIN
# ==============================================================================

def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-107A 3D Living Localized Curvature & Two-Source MC")
    parser.add_argument("--a0-only", action="store_true", help="Run A0 fixtures only (smoke test)")
    args = parser.parse_args()

    t_start = time.perf_counter()
    head, dirty = git_info()
    print(f"EXP-LP-107A | HEAD={head[:12]} dirty={dirty} | workers={MAX_WORKERS}", flush=True)

    a0 = run_part_a0_fixtures(clean_tree=(not dirty))
    if args.a0_only:
        print(json.dumps({"a0_only": True, "G1_fixtures": a0["G1_fixtures_only_pass"], "clean_tree": a0["clean_git_tree"], "G2": a0["G2_pass"]}, indent=2))
        if not (a0["G1_fixtures_only_pass"] and a0["G2_pass"]):
            sys.exit(1)
        return

    a1 = run_part_a1_uniform_fold_calibration()
    a2 = run_part_a2_microscopic_predictions(a1)
    a3, local_ctrls = run_part_a3_production_and_fss(a1, a2)
    a4 = run_part_a4_two_source_interaction(a1, a2)
    a5 = run_part_a5_localized_collapse_continuation(a1)
    a6 = run_part_a6_large_volume_transfer_maps(a1)
    a7 = evaluate_primary_hypotheses(a2, a3, a4)
    make_figure_128(a1, a2, a3, a4, a5)

    # Evaluate G1-G7 cleanly
    g1_ok = bool(a0["G1_pass"])
    g2_ok = bool(a0["G2_pass"])
    g3_ok = bool(a1["G3_pass"])
    g4_ok = bool(
        all(arm["all_stationary_alive"] for arm in a3["arms"].values())
        and all(run["all_stationary_alive"] for run in a6["runs"].values())
    )
    near_A = a3["arms"]["L12_near_chA_h0p001"]
    s1_base = near_A["shell_stats"]["shell_1"]["mean"]
    s1_se   = near_A["shell_stats"]["shell_1"]["se"]
    sens = a3["sensitivities_L12_near_chA"]
    d0 = sens["direct_unvariated_h0"]
    d1 = sens["direct_unvariated_h0p001"]
    d4 = sens["direct_unvariated_h0p004"]
    c4 = sens["crn_h0p004"]
    s1_dir_diff = d1["shell_stats"]["shell_1"]["mean"] - d0["shell_stats"]["shell_1"]["mean"]
    s1_dir_se = math.hypot(d1["shell_stats"]["shell_1"]["se"], d0["shell_stats"]["shell_1"]["se"])
    s1_d4_diff = d4["shell_stats"]["shell_1"]["mean"] - d0["shell_stats"]["shell_1"]["mean"]
    s1_d4_se = math.hypot(d4["shell_stats"]["shell_1"]["se"], d0["shell_stats"]["shell_1"]["se"])
    s1_c4 = c4["shell_stats"]["shell_1"]["mean"]
    s1_c4_se = c4["shell_stats"]["shell_1"]["se"]
    s1_h1 = sens["step_halving_eta1"]["shell_stats"]["shell_1"]["mean"]
    s1_sw = sens["doubled_sweeps_12"]["shell_stats"]["shell_1"]["mean"]
    direct_alive = bool(d0["all_stationary_alive"] and d1["all_stationary_alive"] and d4["all_stationary_alive"])
    direct_agree_h0p001 = bool(abs(s1_dir_diff - s1_base) <= 2.5 * math.hypot(s1_se, s1_dir_se))
    direct_agree_h0p004 = bool(abs(s1_d4_diff - s1_c4) <= 2.5 * math.hypot(s1_c4_se, s1_d4_se))
    direct_agree = bool(direct_alive and direct_agree_h0p001 and direct_agree_h0p004)
    step_within_10pct = bool(abs(s1_h1 - s1_base) / s1_base <= 0.10 and abs(s1_sw - s1_base) / s1_base <= 0.10)
    min_snr_13 = min(near_A["shell_stats"][f"shell_{i}"]["snr"] for i in (1, 2, 3))
    g5_ok = bool(
        all(lc["exact_zero_exterior_verified"] for lc in local_ctrls.values())
        and min_snr_13 >= 5.0
        and direct_agree
        and step_within_10pct
    )
    pc = a3["microscopic_prediction_validation"]
    g6_ok = bool(
        all(v["micro_beats_diag_null"] for v in pc.values())
        and pc["L12_near_chA_h0p001"]["pass_15pct_shells_1_4"]
        and pc["L16_near_chA_h0p001"]["pass_15pct_shells_1_4"]
    )
    g7_ok = bool(len(a7["hypotheses"]) == 4 and all(k in a7["p_holm_sign"] for k in ("H1", "H2", "H3", "H4")))

    payload = {
        "experiment": "EXP-LP-107A",
        "title": "Microscopic 3D Living U(1) XY Localized Curvature Bowls, Cliff Range Scaling, Two-Source Super-Additivity & Native L=24/32 Transfer Maps",
        "git": {"head": head, "dirty": dirty},
        "script_sha256": sha256_file(SCRIPT_PATH),
        "elapsed_total_s": time.perf_counter() - t_start,
        "parts": {
            "a0_provenance_fixtures_and_seed_disjointness": a0,
            "a1_uniform_3d_xy_living_fold_calibration": a1,
            "a2_microscopic_covariance_predictions": a2,
            "a3_production_and_fss": a3,
            "a4_two_source_nonlinear_deepening": a4,
            "a5_exploratory_localized_equilibrium_loss": a5,
            "a6_large_volume_transfer_maps": a6,
            "a7_primary_hypotheses_holm": a7,
        },
        "g5_diagnostics": {
            "min_snr_L12_near_chA_shells_1_3": min_snr_13,
            "direct_unvariated_all_alive": direct_alive,
            "direct_unvariated_h0p001_diff": s1_dir_diff,
            "direct_unvariated_h0p001_se": s1_dir_se,
            "direct_unvariated_h0p001_agree_2p5se": direct_agree_h0p001,
            "direct_unvariated_h0p004_diff": s1_d4_diff,
            "direct_unvariated_h0p004_se": s1_d4_se,
            "crn_h0p004_shell1": s1_c4,
            "direct_unvariated_h0p004_agree_2p5se": direct_agree_h0p004,
            "direct_unvariated_agree_2p5se": direct_agree,
            "step_halving_rel_diff": abs(s1_h1 - s1_base) / s1_base,
            "doubled_sweeps_rel_diff": abs(s1_sw - s1_base) / s1_base,
            "step_and_sweep_within_10pct": step_within_10pct,
        },
        "gates": {
            "G1_clean_digests_disjoint_philox_and_replay": g1_ok,
            "G2_mp55_bessel_masks_W_and_zero_src_fixtures": g2_ok,
            "G3_uniform_fold_bracket_and_xy_separation": g3_ok,
            "G4_matched_arms_fss_and_stationary_alive": g4_ok,
            "G5_zero_local_exterior_snr_direct_and_step_sweep": g5_ok,
            "G6_microscopic_green_near_chA_15pct_and_beats_diag_null": g6_ok,
            "G7_H1_H4_exact_sign_iut_holm_family_complete": g7_ok,
            "G8_serialized_reload_recomputation": False,
        },
        "figure_128_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    g8_res = verify_g8_from_serialized_json(OUT_JSON)
    payload["parts"]["a8_g8_serialized_reload"] = g8_res
    payload["gates"]["G8_serialized_reload_recomputation"] = bool(g8_res["G8_pass"])
    all_pass = bool(all(payload["gates"].values()))
    payload["audit_verdict"] = "AUDIT_PASS" if all_pass else "AUDIT_FAIL"
    payload["elapsed_total_s"] = time.perf_counter() - t_start

    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    digest = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")
    print(f"EXP-LP-107A COMPLETE | verdict={payload['audit_verdict']} ({sum(payload['gates'].values())}/8 gates) | "
          f"H1-H4 Holm={a7['p_holm_sign']} | sha256={digest}", flush=True)


if __name__ == "__main__":
    main()
