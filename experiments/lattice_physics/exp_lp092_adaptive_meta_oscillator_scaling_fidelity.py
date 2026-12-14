#!/usr/bin/env python3
"""
EXP-LP-092: RUNG 2.1 — OSCILLATOR SCALING FIDELITY LAW (COMPILED-C99 3D LIVING VS. FROZEN
ADAPTIVE META-OSCILLATOR BLOCK-ROTOR RG, EXTENSIVE NO-GO, 3-TERM RESIDUAL DECOMPOSITION,
CLOSED-SHELL SELF-SEVERING, KIRCHHOFF SERIES-CONDUCTANCE SMOOTH-MODE RESCUE, AND
ADAPTIVE RESOLUTION ON 3D TOPOLOGICAL DEFECTS).

Companion empirical verification for Lean 4 Module 92
(`Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean`)
and `docs/RUNG_2_TO_3_META_OSCILLATOR_BRIDGE_2026-12-13.md`.

Core philosophy: "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (dK/dt != 0) vs. Matched Frozen Controls (dK/dt = 0) — 100% Honesty."

Architecture (C99 shared library compiled with `clang -std=c99 -O3 -shared -fPIC`, Python orchestrator):
  * Part 0 — Machine-Precision C99 & Lean Module 92 Self-Tests:
      - Gauss continued-fraction + Hankel asymptotic R_U1(K) = I_1(K)/I_0(K) and
        R_SU2(K) = I_2(2K)/I_1(2K) cross-checked against scipy.special.ive across
        K in [1e-8, 1e6] (< 1e-13).
      - Exact strict concavity & curvature bounds (-1 < R_U1'' < 0, -2 < R_SU2'' < 0).
      - Exact Clifford/Coherence Capital block partition conservation (< 1e-12) across genuinely
        signed frustrated 3D lattices (K_e in [-2.5, +3.0]) and b in {2, 4, 8}.
      - Exact Hilbert-space dispersion identities (1 - R_S^2 and 2(1 - R_S)) (< 1e-13).
      - Vectorized face-extractor parity vs. explicit triple-loop scalar reference (< 1e-15).
      - Edge-case & safety guards: checkerboard zero-resultant (R_A = 0, no NaN), disconnected
        internal endpoint conductance (K_int,A = 0, K_int,B = 1, K_bar = 1.5 -> exact 0 torque in
        BOTH coarse & adaptive), adaptive locked-block R_A invariance across check_interval in
        {100, 10, 1}, C99 precondition rejection (b = 50000 overflow guard, r_uniform = NaN),
        Python wrapper shape guards, n_steps = 0.
      - Exact 3-point Brouwer-Hopf simplicial S^3 degree (B = -1 on smooth hedgehog, B = 0 on
        single-hemisphere null-homotopic field) cross-checked by 11-point Keast quadrature.
      - RK2 midpoint-retraction timestep-halving convergence + adaptive(eps=0) parity (< 1e-13).
  * Test A — Extensive-Plug-In No-Go vs. Intensive K_bar_AB Form-Invariance:
      - Both U(1) & SU(2), m = b^2 in {4, 16, 64} (b = 2, 4, 8), K in {0.01, 0.1, 0.5, 1, 2, 4}.
      - Live trajectory check across L in {8, 16, 32} and b in {2, 4, 8}: microscopic vs. intensive
        vs. broken extensive negative control vs. frozen control.
  * Test B — Exact 3-Term Residual Decomposition Across 4 Disorder Regimes:
      - Regimes: (1) thermal/isotropic phase noise, (2) quenched bond heterogeneity,
        (3) deliberately correlated (c_e, K_e), (4) coherent boundary gradient tilt tau_A > 0.
      - Sweeps 1 - R_A spanning ~[1e-3, 0.63], U(1) & SU(2), b in {2, 4, 8}, L in {16, 32}, PBC & OBC
        reported separately (4 seeds per BC = 8 total per point): verifies exact algebraic identity
        |delta/eta - (C + J + A)| < 1e-12 AND zero violations of ALL THREE Module 92 bounds.
  * Test C — Closed-Shell Exponential Self-Severing vs. Open-Valence Survival + Criticality
      + Zero-Mean Heterogeneous Interface Falsifier:
      - Clamped alignments c in {0, 0.25, 4/r - 0.02, 4/r, 4/r + 0.02, 0.90, 1.00} at r = 6 & 7:
        exact c=0 relative match (< 1e-4), subcritical envelope K(t) <= K0 exp(-gamma_sub t),
        critical algebraic K ~ t^{-1/2} and exact Landau-Ginzburg 1/K^2 slope (eta/(2r) for U(1),
        2*eta/(3r) for SU(2) checked to < 2%), ALL supercritical rows converged (< 1%) to K_*,
        vs. Frozen K = K0.
      - Freely evolving rotors (competition between realignment & severing, full diagnostics).
      - Heterogeneous zero-mean control (half c = +1, half c = -1, mean c = 0): proves honestly
        that supercritical individual channels survive even when mean c = 0.
  * Test D — Zero-Fudge Coupled Phase + Bond Overlap-Patch Handoff (Living vs. Frozen) + Exact
      Module 92 1D Shadowing Verification:
      - D1a (Exact Module 92 1D Fixed-Alignment Basin-Shadowing Verification): verifies
        `living_clr_basin_shadowing_u1_su2` directly on the exact 1D living ODE with unfloored
        mu_lo > 0, strict basin margin Delta < F(K_lo), and EVERY-STEP basin & ceiling checks
        (zero percentage slack) across U(1) & SU(2) and r in {6, 7}.
      - D1b (Empirical 3D Rigid-Clump Coupled Handoff, K_int = 5 K_eq, K_ext = 0.85 K_eq =>
        K_int/K_ext = 5/0.85 ~= 5.882, L in {16, 32}, b in {2, 4}, PBC & OBC reported separately,
        4 seeds per BC = 8 total per (group, L, b)): compares Living-Kirchhoff (evolving K_int
        via living CLR) against Frozen-K_int ablation, Living-Rigid, and Frozen controls.
        Explicitly separates empirical unperturbed zero-fudge error, pure +0.40 perturbation
        recovery, and coupled +0.40 Living self-healing vs. Frozen without overclaiming 1D Lean
        certification on coupled 3D Kirchhoff trajectories.
      - D2 (Smooth Long-Wavelength Continuum Wave, K_int = K_ext = K*): reproduces the exact
        b * S_b(k) rigid-block overshoot and verifies zero-fudge Kirchhoff G_eff removes the b*x
        factor and matches the exact discrete dispersion factor S_b(k) = [sin(bk/2)/(b sin(k/2))]^2
        to < 1% relative error across b = 2, 4, 8 (honestly noting finite-resolution attenuation
        at b = 8 where lambda = 4b).
  * Test E — Finite-Volume Scaling (L = 8 -> 16 -> 32, 4 seeds, bulk vs. boundary stratified,
      PBC vs. OBC + Degree-Dependent OBC r_ij) & Adaptive Oscillator Resolution on 3D Topological
      Defects (U(1) Vortex-Antivortex Pair & SU(2) 3D Skyrmion with Exact Geodesic S^3 Degree):
      - Degree-dependent OBC verifies 4th residual term delta_r and bulk/face/edge/corner hierarchy.
      - Matched-RK2 adaptive Pareto sweep (3 randomized interleaved timing reps per config,
        uniform coarse explicitly timed and verified to destroy topology, per-operating-point
        gates with zero conflation between R-only and R+tau operating points!).
  * Part 4 — Publication-Grade 6-Panel 300-dpi Figure (`fig99`).

Strict RFC-8259 JSON (`allow_nan=False`), zero absolute home paths, auto-cleaned TemporaryDirectory.
"""

from __future__ import annotations

import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import ctypes
import hashlib
import json
import math
import platform
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import scipy
from scipy.special import ive

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ===========================================================================
# PATHS & CONSTANTS
# ===========================================================================
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
LEAN_MOD92 = REPO_ROOT / "Foundation" / "Rung2_Matter_3D" / "AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean"
RESULTS_DIR = SCRIPT_DIR / "results"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp092_results.json"
OUT_FIG = FIGURES_DIR / "fig99_adaptive_meta_oscillator_scaling_fidelity.png"

PI = math.pi
CHECK_LOG: list[dict] = []


def record_check(name: str, passed: bool, detail: str) -> None:
    CHECK_LOG.append({"name": name, "passed": bool(passed), "detail": str(detail)})
    tag = "PASS" if passed else "FAIL"
    print(f"  [CHECK {tag}] {name}: {detail}", flush=True)


def sha256_full(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def get_compiler_version() -> str:
    try:
        out = subprocess.run(["clang", "--version"], capture_output=True, text=True, check=False)
        first = (out.stdout or out.stderr or "").splitlines()
        return first[0].strip() if first else "unknown"
    except Exception:
        return "unknown"


def get_cpu_model() -> str:
    try:
        out = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True, check=False)
        s = (out.stdout or "").strip()
        if s:
            return s
    except Exception:
        pass
    return platform.processor() or platform.machine() or "unknown"


# ===========================================================================
# COMPILED C99 3D LIVING / FROZEN CLIFFORD-CLR & ADAPTIVE META-OSCILLATOR ENGINE
# ===========================================================================
C99_SOURCE = r"""
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/* -------------------------------------------------------------------------
 * Exact Bessel ratios R_U1(K) = I1(K)/I0(K) and R_SU2(K) = I2(2K)/I1(2K):
 *  - Small x < 1e-4: exact Maclaurin series (O(x^7) error < 1e-28)
 *  - Intermediate 1e-4 <= x <= 200: Gauss continued fraction (n_start = 2x+60)
 *  - Large x > 200: 8-term Hankel asymptotic polynomial ratio (asymptotic truncation < 1e-16;
 *    binary64 floating-point evaluation error < 1e-15 across [200, 1e6])
 * ------------------------------------------------------------------------- */
static inline double hankel_poly(int nu, double inv_x) {
    double m = 4.0 * (double)(nu * nu);
    double sum = 1.0;
    double term = 1.0;
    for (int k = 1; k <= 8; ++k) {
        double odd = (double)(2 * k - 1);
        term *= -(m - odd * odd) / (8.0 * (double)k) * inv_x;
        sum += term;
    }
    return sum;
}

static inline double bessel_ratio_cf(int nu, double x) {
    if (x <= 0.0 || !isfinite(x)) return 0.0;
    if (x < 1e-4) {
        double x2 = x * x;
        if (nu == 1) {
            return 0.5 * x * (1.0 - x2 / 8.0 + (x2 * x2) / 48.0);
        } else if (nu == 2) {
            return 0.25 * x * (1.0 - x2 / 24.0 + (x2 * x2) / 384.0);
        }
    }
    if (x > 200.0) {
        double inv_x = 1.0 / x;
        double num = hankel_poly(nu, inv_x);
        double den = hankel_poly(nu - 1, inv_x);
        return (den != 0.0) ? (num / den) : 1.0;
    }
    int n_start = (int)(2.0 * x) + 60;
    if (n_start < nu + 30) n_start = nu + 30;
    double r = 0.0;
    for (int n = n_start; n >= nu; --n) {
        r = 1.0 / ((2.0 * (double)n) / x + r);
    }
    return r;
}

double c_R_U1(double K) {
    return bessel_ratio_cf(1, K);
}

double c_R_SU2(double K) {
    if (K <= 0.0 || !isfinite(K)) return 0.0;
    return bessel_ratio_cf(2, 2.0 * K);
}

static inline double R_G(int group_id, double K) {
    return (group_id == 0) ? c_R_U1(K) : c_R_SU2(K);
}

static inline int idx3(int x, int y, int z, int L) {
    return (x * L + y) * L + z;
}

static inline int wrap(int a, int L) {
    int r = a % L;
    return (r < 0) ? (r + L) : r;
}

/* Safe unit-sphere retraction (guards zero-norm vectors against NaN) */
static inline void normalize_vec_safe(double *v, int dim) {
    double n2 = 0.0;
    for (int c = 0; c < dim; ++c) n2 += v[c] * v[c];
    if (n2 > 1e-30 && isfinite(n2)) {
        double invn = 1.0 / sqrt(n2);
        for (int c = 0; c < dim; ++c) v[c] *= invn;
    } else {
        v[0] = 1.0;
        for (int c = 1; c < dim; ++c) v[c] = 0.0;
    }
}

/* Safe cubic size, group/dimension pairing, and floating-point checks preventing overflow and NaN */
static inline int valid_grid_params(int L, int dim, int group_id, int n_steps) {
    if (L <= 0 || L > 256) return 0;
    if (!((group_id == 0 && dim == 2) || (group_id == 1 && dim == 4))) return 0;
    if (n_steps < 0) return 0;
    return 1;
}

static inline int valid_real_params(double eta, double r_uniform, double dt) {
    if (!isfinite(eta) || eta < 0.0) return 0;
    if (!isfinite(r_uniform) || !(r_uniform > 0.0)) return 0;
    if (!isfinite(dt) || dt < 0.0) return 0;
    return 1;
}

static void compute_site_degrees(int L, int pbc, int *deg) {
    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            for (int z = 0; z < L; ++z) {
                int d = 0;
                if (pbc) {
                    d = 6;
                } else {
                    if (x > 0) d++; if (x + 1 < L) d++;
                    if (y > 0) d++; if (y + 1 < L) d++;
                    if (z > 0) d++; if (z + 1 < L) d++;
                }
                deg[idx3(x, y, z, L)] = d;
            }
        }
    }
}

/* -------------------------------------------------------------------------
 * Fine 3D Lattice RHS & RK2 Solver
 * ------------------------------------------------------------------------- */
static void compute_rhs_3d(
    int L, int pbc, int dim, int group_id, int living,
    double eta, double r_uniform, int r_mode,
    const int *deg, const double *u, const double *K,
    double *du, double *dK
) {
    size_t N = (size_t)L * (size_t)L * (size_t)L;
    memset(du, 0, N * (size_t)dim * sizeof(double));
    memset(dK, 0, 3 * N * sizeof(double));

    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            for (int z = 0; z < L; ++z) {
                int i = idx3(x, y, z, L);
                const double *ui = u + (size_t)i * (size_t)dim;
                double *dui = du + (size_t)i * (size_t)dim;

                for (int dir = 0; dir < 3; ++dir) {
                    int nx = x + (dir == 0);
                    int ny = y + (dir == 1);
                    int nz = z + (dir == 2);
                    if (!pbc && (nx >= L || ny >= L || nz >= L)) continue;
                    if (pbc) {
                        if (nx >= L) nx -= L;
                        if (ny >= L) ny -= L;
                        if (nz >= L) nz -= L;
                    }
                    int j = idx3(nx, ny, nz, L);
                    size_t bidx = 3 * (size_t)i + (size_t)dir;
                    double ke = K[bidx];
                    const double *uj = u + (size_t)j * (size_t)dim;
                    double *duj = du + (size_t)j * (size_t)dim;

                    double ce = 0.0;
                    for (int c = 0; c < dim; ++c) {
                        ce += ui[c] * uj[c];
                        dui[c] += ke * uj[c];
                        duj[c] += ke * ui[c];
                    }
                    if (living) {
                        double inv_re = (r_mode == 0)
                            ? (1.0 / r_uniform)
                            : (0.5 * (1.0 / (double)deg[i] + 1.0 / (double)deg[j]));
                        double k_pos = (ke > 0.0) ? ke : 0.0;
                        dK[bidx] = eta * (ce * R_G(group_id, k_pos) - 2.0 * k_pos * inv_re);
                    }
                }
            }
        }
    }

    for (size_t i = 0; i < N; ++i) {
        const double *ui = u + i * (size_t)dim;
        double *dui = du + i * (size_t)dim;
        double dot = 0.0;
        for (int c = 0; c < dim; ++c) dot += dui[c] * ui[c];
        for (int c = 0; c < dim; ++c) dui[c] -= dot * ui[c];
    }
}

int c_evolve_fine_3d(
    int L, int pbc, int dim, int group_id, int living,
    double eta, double r_uniform, int r_mode,
    double dt, int n_steps, int freeze_rotors,
    double *u, double *K
) {
    if (!valid_grid_params(L, dim, group_id, n_steps) || !valid_real_params(eta, r_uniform, dt) ||
        (r_mode != 0 && r_mode != 1) || !u || !K) {
        return -1;
    }
    if (n_steps == 0) return 0;

    size_t N = (size_t)L * (size_t)L * (size_t)L;
    size_t u_sz = N * (size_t)dim;
    size_t k_sz = 3 * N;
    int *deg = (int *)malloc(N * sizeof(int));
    double *u_mid = (double *)malloc(u_sz * sizeof(double));
    double *K_mid = (double *)malloc(k_sz * sizeof(double));
    double *du1 = (double *)malloc(u_sz * sizeof(double));
    double *dK1 = (double *)malloc(k_sz * sizeof(double));
    double *du2 = (double *)malloc(u_sz * sizeof(double));
    double *dK2 = (double *)malloc(k_sz * sizeof(double));
    if (!deg || !u_mid || !K_mid || !du1 || !dK1 || !du2 || !dK2) {
        free(deg); free(u_mid); free(K_mid);
        free(du1); free(dK1); free(du2); free(dK2);
        return -2;
    }

    compute_site_degrees(L, pbc, deg);

    for (int step = 0; step < n_steps; ++step) {
        compute_rhs_3d(L, pbc, dim, group_id, living, eta, r_uniform, r_mode, deg, u, K, du1, dK1);
        if (freeze_rotors) {
            memcpy(u_mid, u, u_sz * sizeof(double));
        } else {
            for (size_t i = 0; i < N; ++i) {
                for (int c = 0; c < dim; ++c) {
                    u_mid[i * (size_t)dim + (size_t)c] =
                        u[i * (size_t)dim + (size_t)c] + 0.5 * dt * du1[i * (size_t)dim + (size_t)c];
                }
                normalize_vec_safe(u_mid + i * (size_t)dim, dim);
            }
        }
        if (living) {
            for (size_t e = 0; e < k_sz; ++e) {
                double v = K[e] + 0.5 * dt * dK1[e];
                K_mid[e] = (v > 0.0) ? v : 0.0;
            }
        } else {
            memcpy(K_mid, K, k_sz * sizeof(double));
        }

        compute_rhs_3d(L, pbc, dim, group_id, living, eta, r_uniform, r_mode, deg, u_mid, K_mid, du2, dK2);

        if (!freeze_rotors) {
            for (size_t i = 0; i < N; ++i) {
                for (int c = 0; c < dim; ++c) {
                    u[i * (size_t)dim + (size_t)c] += dt * du2[i * (size_t)dim + (size_t)c];
                }
                normalize_vec_safe(u + i * (size_t)dim, dim);
            }
        }
        if (living) {
            for (size_t e = 0; e < k_sz; ++e) {
                double v = K[e] + dt * dK2[e];
                K[e] = (v > 0.0) ? v : 0.0;
            }
        }
    }

    free(deg); free(u_mid); free(K_mid);
    free(du1); free(dK1); free(du2); free(dK2);
    return 0;
}

/* -------------------------------------------------------------------------
 * Coarse Meta-Oscillator 3D Lattice RHS & RK2 Solver
 * closure_mode:
 *   0 => Rigid-block 1/b intensive closure
 *   1 => Zero-fudge Kirchhoff series-conductance closure:
 *        G_eff = 1 / ((b - 1)/K_int + 1/Kbar) (and 0 if b > 1 & K_int <= 0!)
 *        f_bdry = G_eff / Kbar
 *        when living != 0 && evolve_k_int != 0:
 *          dK_int[A]/dt = eta * (R_A^2 * R_G(K_int[A]) - 2 * K_int[A] / r_uniform)
 *   2 => Broken extensive plug-in negative control
 * ------------------------------------------------------------------------- */
static void compute_rhs_coarse_3d(
    int Lb, int b, int pbc, int dim, int group_id, int living, int closure_mode, int evolve_k_int,
    double eta, double r_uniform,
    const double *R_amp, const double *K_int,
    const double *U, const double *Kbar,
    double *dU, double *dKbar, double *dK_int
) {
    size_t Nb = (size_t)Lb * (size_t)Lb * (size_t)Lb;
    memset(dU, 0, Nb * (size_t)dim * sizeof(double));
    memset(dKbar, 0, 3 * Nb * sizeof(double));
    memset(dK_int, 0, Nb * sizeof(double));
    double inv_b = 1.0 / (double)b;
    double b2 = (double)b * (double)b;

    for (int bx = 0; bx < Lb; ++bx) {
        for (int by = 0; by < Lb; ++by) {
            for (int bz = 0; bz < Lb; ++bz) {
                int A = idx3(bx, by, bz, Lb);
                const double *uA = U + (size_t)A * (size_t)dim;
                double *duA = dU + (size_t)A * (size_t)dim;
                double rA = R_amp[A];
                double kiA = K_int[A];

                if (living && evolve_k_int) {
                    double ki_pos = (kiA > 0.0) ? kiA : 0.0;
                    dK_int[A] = eta * ((rA * rA) * R_G(group_id, ki_pos) - 2.0 * ki_pos / r_uniform);
                }

                for (int dir = 0; dir < 3; ++dir) {
                    int nx = bx + (dir == 0);
                    int ny = by + (dir == 1);
                    int nz = bz + (dir == 2);
                    if (!pbc && (nx >= Lb || ny >= Lb || nz >= Lb)) continue;
                    if (pbc) {
                        if (nx >= Lb) nx -= Lb;
                        if (ny >= Lb) ny -= Lb;
                        if (nz >= Lb) nz -= Lb;
                    }
                    int B = idx3(nx, ny, nz, Lb);
                    size_t eidx = 3 * (size_t)A + (size_t)dir;
                    double kb = Kbar[eidx];
                    const double *uB = U + (size_t)B * (size_t)dim;
                    double *duB = dU + (size_t)B * (size_t)dim;
                    double rB = R_amp[B];
                    double kiB = K_int[B];

                    double dotAB = 0.0;
                    for (int c = 0; c < dim; ++c) dotAB += uA[c] * uB[c];
                    if (dotAB > 1.0) dotAB = 1.0;
                    if (dotAB < -1.0) dotAB = -1.0;

                    double g_eff = kb;
                    double f_bdry = 1.0;
                    if (closure_mode == 1) {
                        if (b == 1) {
                            g_eff = (kb > 0.0) ? kb : 0.0;
                            f_bdry = (kb > 0.0) ? 1.0 : 0.0;
                        } else if (kb > 1e-14 && kiA > 1e-14 && kiB > 1e-14) {
                            double half_bm1 = 0.5 * (double)(b - 1);
                            g_eff = 1.0 / (half_bm1 / kiA + half_bm1 / kiB + 1.0 / kb);
                            f_bdry = g_eff / kb;
                        } else {
                            /* Series path with disconnected endpoint or interface -> exact zero conductance */
                            g_eff = 0.0;
                            f_bdry = 0.0;
                        }
                    }

                    double torque_coeff = inv_b * g_eff;
                    for (int c = 0; c < dim; ++c) {
                        duA[c] += torque_coeff * uB[c];
                        duB[c] += torque_coeff * uA[c];
                    }

                    if (living) {
                        double k_pos = (kb > 0.0) ? kb : 0.0;
                        double c_eff;
                        if (closure_mode == 1) {
                            double theta = acos(dotAB);
                            c_eff = rA * rB * cos(f_bdry * theta);
                        } else {
                            c_eff = rA * rB * dotAB;
                        }
                        if (closure_mode == 2) {
                            dKbar[eidx] = eta * (c_eff * R_G(group_id, b2 * k_pos) / b2
                                                 - 2.0 * k_pos / r_uniform);
                        } else {
                            dKbar[eidx] = eta * (c_eff * R_G(group_id, k_pos)
                                                 - 2.0 * k_pos / r_uniform);
                        }
                    }
                }
            }
        }
    }

    for (size_t A = 0; A < Nb; ++A) {
        const double *uA = U + A * (size_t)dim;
        double *duA = dU + A * (size_t)dim;
        double dot = 0.0;
        for (int c = 0; c < dim; ++c) dot += duA[c] * uA[c];
        for (int c = 0; c < dim; ++c) duA[c] -= dot * uA[c];
    }
}

int c_evolve_coarse_3d(
    int Lb, int b, int pbc, int dim, int group_id, int living, int closure_mode, int evolve_k_int,
    double eta, double r_uniform, double dt, int n_steps,
    const double *R_amp, double *K_int,
    double *U, double *Kbar
) {
    if (!valid_grid_params(Lb, dim, group_id, n_steps) || !valid_real_params(eta, r_uniform, dt) ||
        b <= 0 || b > 256 || closure_mode < 0 || closure_mode > 2 ||
        !R_amp || !K_int || !U || !Kbar) {
        return -1;
    }
    if (n_steps == 0) return 0;

    size_t Nb = (size_t)Lb * (size_t)Lb * (size_t)Lb;
    size_t u_sz = Nb * (size_t)dim;
    size_t k_sz = 3 * Nb;
    double *U_mid = (double *)malloc(u_sz * sizeof(double));
    double *K_mid = (double *)malloc(k_sz * sizeof(double));
    double *Ki_mid = (double *)malloc(Nb * sizeof(double));
    double *dU1 = (double *)malloc(u_sz * sizeof(double));
    double *dK1 = (double *)malloc(k_sz * sizeof(double));
    double *dKi1 = (double *)malloc(Nb * sizeof(double));
    double *dU2 = (double *)malloc(u_sz * sizeof(double));
    double *dK2 = (double *)malloc(k_sz * sizeof(double));
    double *dKi2 = (double *)malloc(Nb * sizeof(double));
    if (!U_mid || !K_mid || !Ki_mid || !dU1 || !dK1 || !dKi1 || !dU2 || !dK2 || !dKi2) {
        free(U_mid); free(K_mid); free(Ki_mid);
        free(dU1); free(dK1); free(dKi1); free(dU2); free(dK2); free(dKi2);
        return -2;
    }

    for (int step = 0; step < n_steps; ++step) {
        compute_rhs_coarse_3d(Lb, b, pbc, dim, group_id, living, closure_mode, evolve_k_int,
                              eta, r_uniform, R_amp, K_int, U, Kbar, dU1, dK1, dKi1);
        for (size_t A = 0; A < Nb; ++A) {
            for (int c = 0; c < dim; ++c) {
                U_mid[A * (size_t)dim + (size_t)c] =
                    U[A * (size_t)dim + (size_t)c] + 0.5 * dt * dU1[A * (size_t)dim + (size_t)c];
            }
            normalize_vec_safe(U_mid + A * (size_t)dim, dim);
        }
        if (living) {
            for (size_t e = 0; e < k_sz; ++e) {
                double v = Kbar[e] + 0.5 * dt * dK1[e];
                K_mid[e] = (v > 0.0) ? v : 0.0;
            }
            if (evolve_k_int) {
                for (size_t A = 0; A < Nb; ++A) {
                    double v = K_int[A] + 0.5 * dt * dKi1[A];
                    Ki_mid[A] = (v > 0.0) ? v : 0.0;
                }
            } else {
                memcpy(Ki_mid, K_int, Nb * sizeof(double));
            }
        } else {
            memcpy(K_mid, Kbar, k_sz * sizeof(double));
            memcpy(Ki_mid, K_int, Nb * sizeof(double));
        }

        compute_rhs_coarse_3d(Lb, b, pbc, dim, group_id, living, closure_mode, evolve_k_int,
                              eta, r_uniform, R_amp, Ki_mid, U_mid, K_mid, dU2, dK2, dKi2);
        for (size_t A = 0; A < Nb; ++A) {
            for (int c = 0; c < dim; ++c) {
                U[A * (size_t)dim + (size_t)c] += dt * dU2[A * (size_t)dim + (size_t)c];
            }
            normalize_vec_safe(U + A * (size_t)dim, dim);
        }
        if (living) {
            for (size_t e = 0; e < k_sz; ++e) {
                double v = Kbar[e] + dt * dK2[e];
                Kbar[e] = (v > 0.0) ? v : 0.0;
            }
            if (evolve_k_int) {
                for (size_t A = 0; A < Nb; ++A) {
                    double v = K_int[A] + dt * dKi2[A];
                    K_int[A] = (v > 0.0) ? v : 0.0;
                }
            }
        }
    }

    free(U_mid); free(K_mid); free(Ki_mid);
    free(dU1); free(dK1); free(dKi1); free(dU2); free(dK2); free(dKi2);
    return 0;
}

/* -------------------------------------------------------------------------
 * Adaptive Oscillator Resolution Hybrid Solver (Test E2) — Matched 2-Stage RK2:
 *  - Active blocks evolve every microscopic site & internal bond explicitly.
 *  - Locked coarse blocks evolve collective U_A (Kirchhoff series conductance across
 *    coarse-coarse faces, exact reciprocal coupling across fine-coarse faces) AND evolve
 *    their internal conductance K_int_blk[A] under living CLR, writing K_int_blk[A] back
 *    onto internal bonds on sync/re-refinement so reactivated blocks are never stale.
 *  - Refinement checks BOTH fine-block (1 - R_A, tau_A) AND coarse-grid neighbor phase
 *    jumps 1 - <U_A, U_B> so locked blocks independently detect approaching gradients.
 * ------------------------------------------------------------------------- */
static void compute_rhs_adaptive_3d(
    int L, int b, int Lb, int pbc, int dim, int group_id, int living,
    double eta, double r_uniform,
    const int *fine_mask, const double *R_blk, const double *K_int_blk,
    const double *u, const double *K, const double *U_blk,
    double *du, double *dK, double *du_blk, double *dKi_blk
) {
    size_t Nb = (size_t)Lb * (size_t)Lb * (size_t)Lb;
    int b3 = b * b * b;

    memset(du_blk, 0, Nb * (size_t)dim * sizeof(double));
    memset(dKi_blk, 0, Nb * sizeof(double));
    for (int bx = 0; bx < Lb; ++bx) {
        for (int by = 0; by < Lb; ++by) {
            for (int bz = 0; bz < Lb; ++bz) {
                int A = idx3(bx, by, bz, Lb);
                if (fine_mask[A]) {
                    for (int lx = 0; lx < b; ++lx)
                        for (int ly = 0; ly < b; ++ly)
                            for (int lz = 0; lz < b; ++lz) {
                                int i = idx3(bx * b + lx, by * b + ly, bz * b + lz, L);
                                for (int c = 0; c < dim; ++c) du[(size_t)i * (size_t)dim + (size_t)c] = 0.0;
                                dK[3 * (size_t)i + 0] = 0.0;
                                dK[3 * (size_t)i + 1] = 0.0;
                                dK[3 * (size_t)i + 2] = 0.0;
                            }
                } else if (living) {
                    double ki_pos = (K_int_blk[A] > 0.0) ? K_int_blk[A] : 0.0;
                    double rA = R_blk[A];
                    dKi_blk[A] = eta * ((rA * rA) * R_G(group_id, ki_pos) - 2.0 * ki_pos / r_uniform);
                }
            }
        }
    }

    for (int bx = 0; bx < Lb; ++bx) {
        for (int by = 0; by < Lb; ++by) {
            for (int bz = 0; bz < Lb; ++bz) {
                int A = idx3(bx, by, bz, Lb);
                int fineA = fine_mask[A];

                if (fineA) {
                    for (int lx = 0; lx < b; ++lx) {
                        for (int ly = 0; ly < b; ++ly) {
                            for (int lz = 0; lz < b; ++lz) {
                                int x = bx * b + lx, y = by * b + ly, z = bz * b + lz;
                                int i = idx3(x, y, z, L);
                                const double *ui = u + (size_t)i * (size_t)dim;
                                double *dui = du + (size_t)i * (size_t)dim;
                                for (int dir = 0; dir < 3; ++dir) {
                                    if ((dir == 0 && lx + 1 >= b) ||
                                        (dir == 1 && ly + 1 >= b) ||
                                        (dir == 2 && lz + 1 >= b)) continue;
                                    int j = idx3(x + (dir == 0), y + (dir == 1), z + (dir == 2), L);
                                    size_t bidx = 3 * (size_t)i + (size_t)dir;
                                    double ke = K[bidx];
                                    const double *uj = u + (size_t)j * (size_t)dim;
                                    double *duj = du + (size_t)j * (size_t)dim;
                                    double ce = 0.0;
                                    for (int c = 0; c < dim; ++c) {
                                        ce += ui[c] * uj[c];
                                        dui[c] += ke * uj[c];
                                        duj[c] += ke * ui[c];
                                    }
                                    if (living) {
                                        double kp = (ke > 0.0) ? ke : 0.0;
                                        dK[bidx] = eta * (ce * R_G(group_id, kp) - 2.0 * kp / r_uniform);
                                    }
                                }
                            }
                        }
                    }
                }

                for (int dir = 0; dir < 3; ++dir) {
                    int nbx = bx + (dir == 0), nby = by + (dir == 1), nbz = bz + (dir == 2);
                    if (!pbc && (nbx >= Lb || nby >= Lb || nbz >= Lb)) continue;
                    if (pbc) { nbx = wrap(nbx, Lb); nby = wrap(nby, Lb); nbz = wrap(nbz, Lb); }
                    int B = idx3(nbx, nby, nbz, Lb);
                    int fineB = fine_mask[B];

                    if (!fineA && !fineB) {
                        int rep_x = bx * b + ((dir == 0) ? (b - 1) : 0);
                        int rep_y = by * b + ((dir == 1) ? (b - 1) : 0);
                        int rep_z = bz * b + ((dir == 2) ? (b - 1) : 0);
                        size_t rep_bidx = 3 * (size_t)idx3(rep_x, rep_y, rep_z, L) + (size_t)dir;
                        double kb = K[rep_bidx];
                        const double *uA = U_blk + (size_t)A * (size_t)dim;
                        const double *uB = U_blk + (size_t)B * (size_t)dim;
                        double dotAB = 0.0;
                        for (int c = 0; c < dim; ++c) dotAB += uA[c] * uB[c];
                        if (dotAB > 1.0) dotAB = 1.0;
                        if (dotAB < -1.0) dotAB = -1.0;
                        double kiA_loc = K_int_blk[A];
                        double kiB_loc = K_int_blk[B];
                        double g_eff = 0.0;
                        double f_bdry = 0.0;
                        if (b == 1) {
                            g_eff = (kb > 0.0) ? kb : 0.0;
                            f_bdry = (kb > 0.0) ? 1.0 : 0.0;
                        } else if (kb > 1e-14 && kiA_loc > 1e-14 && kiB_loc > 1e-14) {
                            double half_bm1 = 0.5 * (double)(b - 1);
                            g_eff = 1.0 / (half_bm1 / kiA_loc + half_bm1 / kiB_loc + 1.0 / kb);
                            f_bdry = g_eff / kb;
                        }
                        double tc = g_eff / (double)b;
                        for (int c = 0; c < dim; ++c) {
                            du_blk[(size_t)A * (size_t)dim + (size_t)c] += tc * uB[c];
                            du_blk[(size_t)B * (size_t)dim + (size_t)c] += tc * uA[c];
                        }
                        if (living) {
                            double kp = (kb > 0.0) ? kb : 0.0;
                            double c_eff = R_blk[A] * R_blk[B] * cos(f_bdry * acos(dotAB));
                            dK[rep_bidx] = eta * (c_eff * R_G(group_id, kp) - 2.0 * kp / r_uniform);
                        }
                    } else {
                        for (int p = 0; p < b; ++p) {
                            for (int q = 0; q < b; ++q) {
                                int lx = (dir == 0) ? (b - 1) : p;
                                int ly = (dir == 1) ? (b - 1) : ((dir == 0) ? p : q);
                                int lz = (dir == 2) ? (b - 1) : q;
                                int x = bx * b + lx, y = by * b + ly, z = bz * b + lz;
                                int nx = x + (dir == 0), ny = y + (dir == 1), nz = z + (dir == 2);
                                if (pbc) { nx = wrap(nx, L); ny = wrap(ny, L); nz = wrap(nz, L); }
                                int i = idx3(x, y, z, L);
                                int j = idx3(nx, ny, nz, L);
                                size_t bidx = 3 * (size_t)i + (size_t)dir;
                                double ke = K[bidx];
                                const double *ui = fineA ? (u + (size_t)i * (size_t)dim) : (U_blk + (size_t)A * (size_t)dim);
                                const double *uj = fineB ? (u + (size_t)j * (size_t)dim) : (U_blk + (size_t)B * (size_t)dim);
                                double ce = 0.0;
                                for (int c = 0; c < dim; ++c) ce += ui[c] * uj[c];
                                if (fineA) {
                                    for (int c = 0; c < dim; ++c) du[(size_t)i * (size_t)dim + (size_t)c] += ke * uj[c];
                                } else {
                                    for (int c = 0; c < dim; ++c) du_blk[(size_t)A * (size_t)dim + (size_t)c] += (ke / (double)b3) * uj[c];
                                }
                                if (fineB) {
                                    for (int c = 0; c < dim; ++c) du[(size_t)j * (size_t)dim + (size_t)c] += ke * ui[c];
                                } else {
                                    for (int c = 0; c < dim; ++c) du_blk[(size_t)B * (size_t)dim + (size_t)c] += (ke / (double)b3) * ui[c];
                                }
                                if (living) {
                                    double kp = (ke > 0.0) ? ke : 0.0;
                                    dK[bidx] = eta * (ce * R_G(group_id, kp) - 2.0 * kp / r_uniform);
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    for (int bx = 0; bx < Lb; ++bx) {
        for (int by = 0; by < Lb; ++by) {
            for (int bz = 0; bz < Lb; ++bz) {
                int A = idx3(bx, by, bz, Lb);
                if (fine_mask[A]) {
                    for (int lx = 0; lx < b; ++lx)
                        for (int ly = 0; ly < b; ++ly)
                            for (int lz = 0; lz < b; ++lz) {
                                int i = idx3(bx * b + lx, by * b + ly, bz * b + lz, L);
                                const double *ui = u + (size_t)i * (size_t)dim;
                                double *dui = du + (size_t)i * (size_t)dim;
                                double dot = 0.0;
                                for (int c = 0; c < dim; ++c) dot += dui[c] * ui[c];
                                for (int c = 0; c < dim; ++c) dui[c] -= dot * ui[c];
                            }
                } else {
                    const double *uA = U_blk + (size_t)A * (size_t)dim;
                    double *duA = du_blk + (size_t)A * (size_t)dim;
                    double dot = 0.0;
                    for (int c = 0; c < dim; ++c) dot += duA[c] * uA[c];
                    for (int c = 0; c < dim; ++c) duA[c] -= dot * uA[c];
                }
            }
        }
    }
}

static void advance_adaptive_state_3d(
    int L, int b, int Lb, int pbc, int dim, int living, double step_dt,
    const int *fine_mask,
    const double *u_base, const double *K_base, const double *U_blk_base, const double *Ki_blk_base,
    const double *du, const double *dK, const double *du_blk, const double *dKi_blk,
    double *u_dst, double *K_dst, double *U_blk_dst, double *Ki_blk_dst
) {
    for (int bx = 0; bx < Lb; ++bx) {
        for (int by = 0; by < Lb; ++by) {
            for (int bz = 0; bz < Lb; ++bz) {
                int A = idx3(bx, by, bz, Lb);
                int fineA = fine_mask[A];
                if (fineA) {
                    Ki_blk_dst[A] = Ki_blk_base[A];
                    for (int lx = 0; lx < b; ++lx) {
                        for (int ly = 0; ly < b; ++ly) {
                            for (int lz = 0; lz < b; ++lz) {
                                int x = bx * b + lx, y = by * b + ly, z = bz * b + lz;
                                int i = idx3(x, y, z, L);
                                for (int c = 0; c < dim; ++c) {
                                    u_dst[(size_t)i * (size_t)dim + (size_t)c] =
                                        u_base[(size_t)i * (size_t)dim + (size_t)c] +
                                        step_dt * du[(size_t)i * (size_t)dim + (size_t)c];
                                }
                                normalize_vec_safe(u_dst + (size_t)i * (size_t)dim, dim);
                                for (int dir = 0; dir < 3; ++dir) {
                                    if ((dir == 0 && lx + 1 >= b) ||
                                        (dir == 1 && ly + 1 >= b) ||
                                        (dir == 2 && lz + 1 >= b)) continue;
                                    size_t bidx = 3 * (size_t)i + (size_t)dir;
                                    if (living) {
                                        double kn = K_base[bidx] + step_dt * dK[bidx];
                                        K_dst[bidx] = (kn > 0.0) ? kn : 0.0;
                                    } else {
                                        K_dst[bidx] = K_base[bidx];
                                    }
                                }
                            }
                        }
                    }
                } else {
                    for (int c = 0; c < dim; ++c) {
                        U_blk_dst[(size_t)A * (size_t)dim + (size_t)c] =
                            U_blk_base[(size_t)A * (size_t)dim + (size_t)c] +
                            step_dt * du_blk[(size_t)A * (size_t)dim + (size_t)c];
                    }
                    normalize_vec_safe(U_blk_dst + (size_t)A * (size_t)dim, dim);
                    if (living) {
                        double kn = Ki_blk_base[A] + step_dt * dKi_blk[A];
                        Ki_blk_dst[A] = (kn > 0.0) ? kn : 0.0;
                    } else {
                        Ki_blk_dst[A] = Ki_blk_base[A];
                    }
                }

                for (int dir = 0; dir < 3; ++dir) {
                    int nbx = bx + (dir == 0), nby = by + (dir == 1), nbz = bz + (dir == 2);
                    if (!pbc && (nbx >= Lb || nby >= Lb || nbz >= Lb)) continue;
                    if (pbc) { nbx = wrap(nbx, Lb); nby = wrap(nby, Lb); nbz = wrap(nbz, Lb); }
                    int B = idx3(nbx, nby, nbz, Lb);
                    int fineB = fine_mask[B];
                    if (!fineA && !fineB) {
                        int rep_x = bx * b + ((dir == 0) ? (b - 1) : 0);
                        int rep_y = by * b + ((dir == 1) ? (b - 1) : 0);
                        int rep_z = bz * b + ((dir == 2) ? (b - 1) : 0);
                        size_t rep_bidx = 3 * (size_t)idx3(rep_x, rep_y, rep_z, L) + (size_t)dir;
                        if (living) {
                            double kn = K_base[rep_bidx] + step_dt * dK[rep_bidx];
                            K_dst[rep_bidx] = (kn > 0.0) ? kn : 0.0;
                        } else {
                            K_dst[rep_bidx] = K_base[rep_bidx];
                        }
                    } else {
                        for (int p = 0; p < b; ++p) {
                            for (int q = 0; q < b; ++q) {
                                int lx = (dir == 0) ? (b - 1) : p;
                                int ly = (dir == 1) ? (b - 1) : ((dir == 0) ? p : q);
                                int lz = (dir == 2) ? (b - 1) : q;
                                int i = idx3(bx * b + lx, by * b + ly, bz * b + lz, L);
                                size_t bidx = 3 * (size_t)i + (size_t)dir;
                                if (living) {
                                    double kn = K_base[bidx] + step_dt * dK[bidx];
                                    K_dst[bidx] = (kn > 0.0) ? kn : 0.0;
                                } else {
                                    K_dst[bidx] = K_base[bidx];
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

static void sync_coarse_to_fine_3d(
    int L, int b, int Lb, int pbc, int dim,
    const int *fine_mask, const double *U_blk, const double *K_int_blk,
    double *u, double *K
) {
    for (int bx = 0; bx < Lb; ++bx) {
        for (int by = 0; by < Lb; ++by) {
            for (int bz = 0; bz < Lb; ++bz) {
                int A = idx3(bx, by, bz, Lb);
                if (!fine_mask[A]) {
                    double kiA = K_int_blk[A];
                    for (int lx = 0; lx < b; ++lx) {
                        for (int ly = 0; ly < b; ++ly) {
                            for (int lz = 0; lz < b; ++lz) {
                                int i = idx3(bx * b + lx, by * b + ly, bz * b + lz, L);
                                for (int c = 0; c < dim; ++c)
                                    u[(size_t)i * (size_t)dim + (size_t)c] = U_blk[(size_t)A * (size_t)dim + (size_t)c];
                                if (lx + 1 < b) K[3 * (size_t)i + 0] = kiA;
                                if (ly + 1 < b) K[3 * (size_t)i + 1] = kiA;
                                if (lz + 1 < b) K[3 * (size_t)i + 2] = kiA;
                            }
                        }
                    }
                    for (int dir = 0; dir < 3; ++dir) {
                        int nbx = bx + (dir == 0), nby = by + (dir == 1), nbz = bz + (dir == 2);
                        if (!pbc && (nbx >= Lb || nby >= Lb || nbz >= Lb)) continue;
                        if (pbc) { nbx = wrap(nbx, Lb); nby = wrap(nby, Lb); nbz = wrap(nbz, Lb); }
                        int B = idx3(nbx, nby, nbz, Lb);
                        if (!fine_mask[B]) {
                            int rep_x = bx * b + ((dir == 0) ? (b - 1) : 0);
                            int rep_y = by * b + ((dir == 1) ? (b - 1) : 0);
                            int rep_z = bz * b + ((dir == 2) ? (b - 1) : 0);
                            double kb = K[3 * (size_t)idx3(rep_x, rep_y, rep_z, L) + (size_t)dir];
                            for (int p = 0; p < b; ++p)
                                for (int q = 0; q < b; ++q) {
                                    int lx = (dir == 0) ? (b - 1) : p;
                                    int ly = (dir == 1) ? (b - 1) : ((dir == 0) ? p : q);
                                    int lz = (dir == 2) ? (b - 1) : q;
                                    int i = idx3(bx * b + lx, by * b + ly, bz * b + lz, L);
                                    K[3 * (size_t)i + (size_t)dir] = kb;
                                }
                        }
                    }
                }
            }
        }
    }
}

int c_evolve_adaptive_3d(
    int L, int b, int pbc, int dim, int group_id, int living,
    double eta, double r_uniform, double dt, int n_steps,
    double eps_adapt, int check_interval, int use_tilt_trigger,
    double *u, double *K, int *fine_mask_out, double *avg_fine_frac_out
) {
    if (!valid_grid_params(L, dim, group_id, n_steps) || !valid_real_params(eta, r_uniform, dt) ||
        b <= 0 || b > L || (L % b) != 0 ||
        !isfinite(eps_adapt) || eps_adapt < 0.0 || check_interval < 0 ||
        !u || !K || !fine_mask_out || !avg_fine_frac_out) {
        return -1;
    }
    int Lb = L / b;
    size_t Nb = (size_t)Lb * (size_t)Lb * (size_t)Lb;
    if (n_steps == 0) {
        for (size_t A = 0; A < Nb; ++A) fine_mask_out[A] = 1;
        *avg_fine_frac_out = 1.0;
        return 0;
    }

    size_t N = (size_t)L * (size_t)L * (size_t)L;
    int b3 = b * b * b;
    int b2 = b * b;

    int *fine_mask = (int *)calloc(Nb, sizeof(int));
    int *next_mask = (int *)calloc(Nb, sizeof(int));
    double *M_blk = (double *)malloc(Nb * (size_t)dim * sizeof(double));
    double *U_blk = (double *)malloc(Nb * (size_t)dim * sizeof(double));
    double *U_blk_mid = (double *)malloc(Nb * (size_t)dim * sizeof(double));
    double *R_blk = (double *)malloc(Nb * sizeof(double));
    double *K_int_blk = (double *)malloc(Nb * sizeof(double));
    double *K_int_mid = (double *)malloc(Nb * sizeof(double));
    double *dKi_blk1 = (double *)malloc(Nb * sizeof(double));
    double *dKi_blk2 = (double *)malloc(Nb * sizeof(double));
    double *err_local = (double *)malloc(Nb * sizeof(double));

    double *u_mid = (double *)malloc(N * (size_t)dim * sizeof(double));
    double *K_mid = (double *)malloc(3 * N * sizeof(double));
    double *du1 = (double *)malloc(N * (size_t)dim * sizeof(double));
    double *dK1 = (double *)malloc(3 * N * sizeof(double));
    double *du2 = (double *)malloc(N * (size_t)dim * sizeof(double));
    double *dK2 = (double *)malloc(3 * N * sizeof(double));
    double *du_blk1 = (double *)malloc(Nb * (size_t)dim * sizeof(double));
    double *du_blk2 = (double *)malloc(Nb * (size_t)dim * sizeof(double));

    if (!fine_mask || !next_mask || !M_blk || !U_blk || !U_blk_mid || !R_blk ||
        !K_int_blk || !K_int_mid || !dKi_blk1 || !dKi_blk2 || !err_local ||
        !u_mid || !K_mid || !du1 || !dK1 || !du2 || !dK2 || !du_blk1 || !du_blk2) {
        free(fine_mask); free(next_mask); free(M_blk); free(U_blk); free(U_blk_mid);
        free(R_blk); free(K_int_blk); free(K_int_mid); free(dKi_blk1); free(dKi_blk2);
        free(err_local); free(u_mid); free(K_mid); free(du1); free(dK1);
        free(du2); free(dK2); free(du_blk1); free(du_blk2);
        return -2;
    }

    double fine_frac_acc = 0.0;
    double cur_fine_frac = 0.0;

    for (int step = 0; step < n_steps; ++step) {
        if (step == 0 || (check_interval > 0 && (step % check_interval) == 0)) {
            /* Pass 1: compute block moments from fine sites ONLY at step == 0 or for FINE blocks;
             * locked coarse blocks preserve their exact (R_blk, U_blk, K_int_blk) without resetting R_A -> 1! */
            for (int bx = 0; bx < Lb; ++bx) {
                for (int by = 0; by < Lb; ++by) {
                    for (int bz = 0; bz < Lb; ++bz) {
                        int A = idx3(bx, by, bz, Lb);
                        if (step > 0 && !fine_mask[A]) {
                            double rA = R_blk[A];
                            for (int c = 0; c < dim; ++c) {
                                M_blk[(size_t)A * (size_t)dim + (size_t)c] =
                                    rA * U_blk[(size_t)A * (size_t)dim + (size_t)c];
                            }
                            err_local[A] = 1.0 - rA;
                            continue;
                        }
                        double mvec[4] = {0, 0, 0, 0};
                        double ksum = 0.0;
                        int kcnt = 0;
                        for (int lx = 0; lx < b; ++lx) {
                            for (int ly = 0; ly < b; ++ly) {
                                for (int lz = 0; lz < b; ++lz) {
                                    int x = bx * b + lx, y = by * b + ly, z = bz * b + lz;
                                    int i = idx3(x, y, z, L);
                                    for (int c = 0; c < dim; ++c) mvec[c] += u[(size_t)i * (size_t)dim + (size_t)c];
                                    if (lx + 1 < b) { ksum += K[3 * (size_t)i + 0]; kcnt++; }
                                    if (ly + 1 < b) { ksum += K[3 * (size_t)i + 1]; kcnt++; }
                                    if (lz + 1 < b) { ksum += K[3 * (size_t)i + 2]; kcnt++; }
                                }
                            }
                        }
                        double n2 = 0.0;
                        for (int c = 0; c < dim; ++c) {
                            mvec[c] /= (double)b3;
                            M_blk[(size_t)A * (size_t)dim + (size_t)c] = mvec[c];
                            n2 += mvec[c] * mvec[c];
                        }
                        double rA = sqrt(n2);
                        R_blk[A] = rA;
                        K_int_blk[A] = (kcnt > 0) ? (ksum / (double)kcnt) : 0.0;
                        if (rA > 1e-12) {
                            for (int c = 0; c < dim; ++c) U_blk[(size_t)A * (size_t)dim + (size_t)c] = mvec[c] / rA;
                        } else {
                            U_blk[(size_t)A * (size_t)dim + 0] = 1.0;
                            for (int c = 1; c < dim; ++c) U_blk[(size_t)A * (size_t)dim + (size_t)c] = 0.0;
                        }

                        double max_tau = 0.0;
                        if (use_tilt_trigger) {
                            for (int face = 0; face < 6; ++face) {
                                double fmean[4] = {0, 0, 0, 0};
                                int dir = face / 2;
                                int side = (face % 2 == 0) ? 0 : (b - 1);
                                for (int p = 0; p < b; ++p) {
                                    for (int q = 0; q < b; ++q) {
                                        int lx = (dir == 0) ? side : p;
                                        int ly = (dir == 1) ? side : ((dir == 0) ? p : q);
                                        int lz = (dir == 2) ? side : q;
                                        int i = idx3(bx * b + lx, by * b + ly, bz * b + lz, L);
                                        for (int c = 0; c < dim; ++c) fmean[c] += u[(size_t)i * (size_t)dim + (size_t)c];
                                    }
                                }
                                double t2 = 0.0;
                                for (int c = 0; c < dim; ++c) {
                                    double diff = fmean[c] / (double)b2 - mvec[c];
                                    t2 += diff * diff;
                                }
                                double tau = sqrt(t2);
                                if (tau > max_tau) max_tau = tau;
                            }
                        }
                        double ind = 1.0 - rA;
                        if (use_tilt_trigger && max_tau > ind) ind = max_tau;
                        err_local[A] = ind;
                    }
                }
            }

            /* Pass 2: combine fine indicator with coarse-grid neighbor gradient indicator
             * (allows locked coarse blocks to independently trigger refinement on approaching waves!) */
            memset(next_mask, 0, Nb * sizeof(int));
            const int dxyz[6][3] = {{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}};
            for (int bx = 0; bx < Lb; ++bx) {
                for (int by = 0; by < Lb; ++by) {
                    for (int bz = 0; bz < Lb; ++bz) {
                        int A = idx3(bx, by, bz, Lb);
                        double err_ind = err_local[A];
                        /* Coarse neighbor jump: max_{B~A} (1 - <U_A, U_B>) for locked blocks */
                        if (!fine_mask[A] && step > 0) {
                            const double *uA = U_blk + (size_t)A * (size_t)dim;
                            double max_jump = 0.0;
                            for (int h = 0; h < 6; ++h) {
                                int hx = bx + dxyz[h][0], hy = by + dxyz[h][1], hz = bz + dxyz[h][2];
                                if (pbc) { hx = wrap(hx, Lb); hy = wrap(hy, Lb); hz = wrap(hz, Lb); }
                                else if (hx < 0 || hx >= Lb || hy < 0 || hy >= Lb || hz < 0 || hz >= Lb) continue;
                                int B = idx3(hx, hy, hz, Lb);
                                const double *uB = U_blk + (size_t)B * (size_t)dim;
                                double dot = 0.0;
                                for (int c = 0; c < dim; ++c) dot += uA[c] * uB[c];
                                if (dot > 1.0) dot = 1.0;
                                if (dot < -1.0) dot = -1.0;
                                double jmp = use_tilt_trigger ? sqrt(2.0 * (1.0 - dot)) : (1.0 - dot);
                                if (jmp > max_jump) max_jump = jmp;
                            }
                            /* Scale coarse jump to match inner dispersion scale (0.25 for 1-cos, 0.5 for tilt) */
                            double c_ind = (use_tilt_trigger ? 0.5 : 0.25) * max_jump;
                            if (c_ind > err_ind) err_ind = c_ind;
                        }
                        int was_fine = fine_mask[A];
                        double thresh = was_fine ? (0.5 * eps_adapt) : eps_adapt;
                        if (eps_adapt <= 0.0 || err_ind > thresh) {
                            next_mask[A] = 1;
                            for (int h = 0; h < 6; ++h) {
                                int hx = bx + dxyz[h][0], hy = by + dxyz[h][1], hz = bz + dxyz[h][2];
                                if (pbc) {
                                    hx = wrap(hx, Lb); hy = wrap(hy, Lb); hz = wrap(hz, Lb);
                                    next_mask[idx3(hx, hy, hz, Lb)] = 1;
                                } else if (hx >= 0 && hx < Lb && hy >= 0 && hy < Lb && hz >= 0 && hz < Lb) {
                                    next_mask[idx3(hx, hy, hz, Lb)] = 1;
                                }
                            }
                        }
                    }
                }
            }

            /* State-transition sync ONLY on blocks/faces that change between LOCKED and FINE */
            int n_fine = 0;
            for (int bx = 0; bx < Lb; ++bx) {
                for (int by = 0; by < Lb; ++by) {
                    for (int bz = 0; bz < Lb; ++bz) {
                        int A = idx3(bx, by, bz, Lb);
                        int was_fineA = (step == 0) ? 1 : fine_mask[A];
                        int now_fineA = next_mask[A];
                        if (now_fineA) {
                            n_fine++;
                            if (!was_fineA) {
                                /* Unpack newly refined block A from (U_blk[A], K_int_blk[A]) */
                                double kiA = K_int_blk[A];
                                for (int lx = 0; lx < b; ++lx) {
                                    for (int ly = 0; ly < b; ++ly) {
                                        for (int lz = 0; lz < b; ++lz) {
                                            int i = idx3(bx * b + lx, by * b + ly, bz * b + lz, L);
                                            for (int c = 0; c < dim; ++c)
                                                u[(size_t)i * (size_t)dim + (size_t)c] = U_blk[(size_t)A * (size_t)dim + (size_t)c];
                                            if (lx + 1 < b) K[3 * (size_t)i + 0] = kiA;
                                            if (ly + 1 < b) K[3 * (size_t)i + 1] = kiA;
                                            if (lz + 1 < b) K[3 * (size_t)i + 2] = kiA;
                                        }
                                    }
                                }
                            }
                        }
                        for (int dir = 0; dir < 3; ++dir) {
                            int nbx = bx + (dir == 0), nby = by + (dir == 1), nbz = bz + (dir == 2);
                            if (!pbc && (nbx >= Lb || nby >= Lb || nbz >= Lb)) continue;
                            if (pbc) { nbx = wrap(nbx, Lb); nby = wrap(nby, Lb); nbz = wrap(nbz, Lb); }
                            int B = idx3(nbx, nby, nbz, Lb);
                            int was_fineB = (step == 0) ? 1 : fine_mask[B];
                            int now_fineB = next_mask[B];
                            int was_ll = (!was_fineA && !was_fineB);
                            int now_ll = (!now_fineA && !now_fineB);
                            int rep_x = bx * b + ((dir == 0) ? (b - 1) : 0);
                            int rep_y = by * b + ((dir == 1) ? (b - 1) : 0);
                            int rep_z = bz * b + ((dir == 2) ? (b - 1) : 0);
                            size_t rep_bidx = 3 * (size_t)idx3(rep_x, rep_y, rep_z, L) + (size_t)dir;
                            if (!was_ll && now_ll) {
                                /* Average fine face links into representative coarse interface bond */
                                double ksum = 0.0;
                                for (int p = 0; p < b; ++p)
                                    for (int q = 0; q < b; ++q) {
                                        int lx = (dir == 0) ? (b - 1) : p;
                                        int ly = (dir == 1) ? (b - 1) : ((dir == 0) ? p : q);
                                        int lz = (dir == 2) ? (b - 1) : q;
                                        ksum += K[3 * (size_t)idx3(bx * b + lx, by * b + ly, bz * b + lz, L) + (size_t)dir];
                                    }
                                K[rep_bidx] = ksum / (double)b2;
                            } else if (was_ll && !now_ll) {
                                /* Unpack representative coarse interface bond onto all b^2 fine face links */
                                double kb = K[rep_bidx];
                                for (int p = 0; p < b; ++p)
                                    for (int q = 0; q < b; ++q) {
                                        int lx = (dir == 0) ? (b - 1) : p;
                                        int ly = (dir == 1) ? (b - 1) : ((dir == 0) ? p : q);
                                        int lz = (dir == 2) ? (b - 1) : q;
                                        K[3 * (size_t)idx3(bx * b + lx, by * b + ly, bz * b + lz, L) + (size_t)dir] = kb;
                                    }
                            }
                        }
                    }
                }
            }
            memcpy(fine_mask, next_mask, Nb * sizeof(int));
            cur_fine_frac = (double)n_fine / (double)Nb;
        }
        /* Step-weighted accumulation so partial final intervals are weighted by exact active step count */
        fine_frac_acc += cur_fine_frac;

        compute_rhs_adaptive_3d(L, b, Lb, pbc, dim, group_id, living, eta, r_uniform,
                                fine_mask, R_blk, K_int_blk, u, K, U_blk, du1, dK1, du_blk1, dKi_blk1);
        advance_adaptive_state_3d(L, b, Lb, pbc, dim, living, 0.5 * dt, fine_mask,
                                  u, K, U_blk, K_int_blk, du1, dK1, du_blk1, dKi_blk1,
                                  u_mid, K_mid, U_blk_mid, K_int_mid);
        compute_rhs_adaptive_3d(L, b, Lb, pbc, dim, group_id, living, eta, r_uniform,
                                fine_mask, R_blk, K_int_mid, u_mid, K_mid, U_blk_mid, du2, dK2, du_blk2, dKi_blk2);
        advance_adaptive_state_3d(L, b, Lb, pbc, dim, living, dt, fine_mask,
                                  u, K, U_blk, K_int_blk, du2, dK2, du_blk2, dKi_blk2,
                                  u, K, U_blk, K_int_blk);
    }

    sync_coarse_to_fine_3d(L, b, Lb, pbc, dim, fine_mask, U_blk, K_int_blk, u, K);
    for (size_t A = 0; A < Nb; ++A) fine_mask_out[A] = fine_mask[A];
    *avg_fine_frac_out = fine_frac_acc / (double)n_steps;

    free(fine_mask); free(next_mask); free(M_blk); free(U_blk); free(U_blk_mid);
    free(R_blk); free(K_int_blk); free(K_int_mid); free(dKi_blk1); free(dKi_blk2);
    free(err_local); free(u_mid); free(K_mid); free(du1); free(dK1);
    free(du2); free(dK2); free(du_blk1); free(du_blk2);
    return 0;
}
"""

C99_FLAGS = ["-std=c99", "-O3", "-march=native", "-Wall", "-Wextra", "-shared", "-fPIC"]


def compile_c99_engine(tmpdir: Path) -> ctypes.CDLL:
    c_path = tmpdir / "rung21_engine.c"
    so_path = tmpdir / "librung21_engine.so"
    c_path.write_text(C99_SOURCE)
    cmd = ["clang", *C99_FLAGS, "-lm", str(c_path), "-o", str(so_path)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"C99 compile failed:\n{res.stderr}")
    lib = ctypes.CDLL(str(so_path))

    dbl = ctypes.c_double
    p_dbl = ctypes.POINTER(ctypes.c_double)
    p_int = ctypes.POINTER(ctypes.c_int)
    cint = ctypes.c_int

    lib.c_R_U1.argtypes = [dbl]
    lib.c_R_U1.restype = dbl
    lib.c_R_SU2.argtypes = [dbl]
    lib.c_R_SU2.restype = dbl

    lib.c_evolve_fine_3d.argtypes = [
        cint, cint, cint, cint, cint,
        dbl, dbl, cint, dbl, cint, cint,
        p_dbl, p_dbl,
    ]
    lib.c_evolve_fine_3d.restype = cint

    lib.c_evolve_coarse_3d.argtypes = [
        cint, cint, cint, cint, cint, cint, cint, cint,
        dbl, dbl, dbl, cint,
        p_dbl, p_dbl, p_dbl, p_dbl,
    ]
    lib.c_evolve_coarse_3d.restype = cint

    lib.c_evolve_adaptive_3d.argtypes = [
        cint, cint, cint, cint, cint, cint,
        dbl, dbl, dbl, cint,
        dbl, cint, cint,
        p_dbl, p_dbl, p_int, p_dbl,
    ]
    lib.c_evolve_adaptive_3d.restype = cint

    return lib


# ===========================================================================
# PURE PYTHON / NUMPY EXACT ANALYTIC & COARSE-GRAINING DIAGNOSTICS
# ===========================================================================
def R_G_vec(group_id: int, K: np.ndarray) -> np.ndarray:
    K = np.asarray(K, dtype=np.float64)
    out = np.zeros_like(K)
    pos = K > 0.0
    kp = K[pos]
    if group_id == 0:
        small = kp < 1e-4
        val = np.empty_like(kp)
        if np.any(small):
            xs = kp[small]
            val[small] = 0.5 * xs * (1.0 - xs**2 / 8.0 + xs**4 / 48.0)
        if np.any(~small):
            xl = kp[~small]
            val[~small] = ive(1, xl) / ive(0, xl)
        out[pos] = val
    else:
        small = kp < 1e-4
        val = np.empty_like(kp)
        if np.any(small):
            xs = kp[small]
            val[small] = 0.5 * xs * (1.0 - xs**2 / 6.0 + xs**4 / 24.0)
        if np.any(~small):
            xl = kp[~small]
            val[~small] = ive(2, 2.0 * xl) / ive(1, 2.0 * xl)
        out[pos] = val
    return out


def solve_clr_equilibrium(group_id: int, r: float, c: float) -> float:
    if c * r <= 4.0:
        return 0.0
    lo, hi = 1e-12, 0.5 * c * r
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        val = c * float(R_G_vec(group_id, np.array([mid]))[0]) - 2.0 * mid / r
        if val > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def clr_deriv_at(group_id: int, eta: float, r: float, c: float, K: float) -> float:
    rg = float(R_G_vec(group_id, np.array([K]))[0])
    if group_id == 0:
        rg_p = 1.0 - rg**2 - rg / K
    else:
        rg_p = 2.0 * (1.0 - rg**2) - 3.0 * rg / K
    return eta * (c * rg_p - 2.0 / r)


def normalize_rotors(u: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(u, axis=-1, keepdims=True)
    safe = n > 1e-15
    out = np.zeros_like(u, dtype=np.float64)
    np.divide(u, np.where(safe, n, 1.0), out=out)
    zero_mask = (~safe[..., 0])
    if np.any(zero_mask):
        out[zero_mask] = 0.0
        out[zero_mask, 0] = 1.0
    return out


def extract_block_state(u: np.ndarray, K: np.ndarray, L: int, b: int, pbc: bool):
    """
    Extract exact block meta-oscillator invariants from fine 3D lattice (u: [L,L,L,dim], K: [L,L,L,3]).
    Guards zero-resultant blocks (R_A <= 1e-15) with a valid unit fallback rotor so R_A*R_B*<U_A,U_B>=0
    and coarse integration never produces NaN!
    """
    Lb = L // b
    dim = u.shape[-1]
    ub = u.reshape(Lb, b, Lb, b, Lb, b, dim)
    M_blk = ub.mean(axis=(1, 3, 5))
    R_blk = np.linalg.norm(M_blk, axis=-1)
    U_blk = normalize_rotors(M_blk)

    K_int_blk = np.zeros((Lb, Lb, Lb), dtype=np.float64)
    if b > 1:
        Kb = K.reshape(Lb, b, Lb, b, Lb, b, 3)
        kx = Kb[:, :b - 1, :, :, :, :, 0].mean(axis=(1, 3, 5))
        ky = Kb[:, :, :, :b - 1, :, :, 1].mean(axis=(1, 3, 5))
        kz = Kb[:, :, :, :, :, :b - 1, 2].mean(axis=(1, 3, 5))
        K_int_blk = (kx + ky + kz) / 3.0
    else:
        K_int_blk[:] = K.mean()

    Kbar = np.zeros((Lb, Lb, Lb, 3), dtype=np.float64)
    Kb = K.reshape(Lb, b, Lb, b, Lb, b, 3)
    Kbar[:, :, :, 0] = Kb[:, b - 1, :, :, :, :, 0].mean(axis=(2, 4))
    Kbar[:, :, :, 1] = Kb[:, :, :, b - 1, :, :, 1].mean(axis=(1, 4))
    Kbar[:, :, :, 2] = Kb[:, :, :, :, :, b - 1, 2].mean(axis=(1, 3))
    if not pbc:
        Kbar[Lb - 1, :, :, 0] = 0.0
        Kbar[:, Lb - 1, :, 1] = 0.0
        Kbar[:, :, Lb - 1, 2] = 0.0

    return M_blk, R_blk, U_blk, K_int_blk, Kbar


def _extract_axis_faces(u: np.ndarray, K: np.ndarray, deg: np.ndarray,
                        M_blk: np.ndarray, R_blk: np.ndarray,
                        L: int, b: int, pbc: bool, dir_ax: int):
    """
    Extract exact interface arrays for axis dir_ax in {0, 1, 2} without NumPy separated-fancy-index
    transposition bugs! Always slices component first (K[..., dir_ax]) before fancy indexing.
    Also returns boolean mask `is_boundary_face` (True if either adjacent block touches an OBC outer wall).
    """
    Lb = L // b
    dim = u.shape[-1]
    b2 = b * b
    n_ax = Lb if pbc else (Lb - 1)
    idx_a = np.arange(n_ax) * b + (b - 1)
    idx_b = (idx_a + 1) % L

    K_dir = K[..., dir_ax]  # shape [L, L, L] — NO separated fancy index possible!
    if dir_ax == 0:
        ua = u[idx_a, :, :, :].reshape(n_ax, Lb, b, Lb, b, dim).transpose(0, 1, 3, 2, 4, 5).reshape(-1, b2, dim)
        ub = u[idx_b, :, :, :].reshape(n_ax, Lb, b, Lb, b, dim).transpose(0, 1, 3, 2, 4, 5).reshape(-1, b2, dim)
        ke = K_dir[idx_a, :, :].reshape(n_ax, Lb, b, Lb, b).transpose(0, 1, 3, 2, 4).reshape(-1, b2)
        da = deg[idx_a, :, :].reshape(n_ax, Lb, b, Lb, b).transpose(0, 1, 3, 2, 4).reshape(-1, b2)
        db = deg[idx_b, :, :].reshape(n_ax, Lb, b, Lb, b).transpose(0, 1, 3, 2, 4).reshape(-1, b2)
        MA = M_blk[:n_ax, :, :, :].reshape(-1, dim)
        MB = np.roll(M_blk, -1, axis=0)[:n_ax, :, :, :].reshape(-1, dim)
        RA = R_blk[:n_ax, :, :].reshape(-1)
        RB = np.roll(R_blk, -1, axis=0)[:n_ax, :, :].reshape(-1)
        bx, by, bz = np.meshgrid(np.arange(n_ax), np.arange(Lb), np.arange(Lb), indexing="ij")
        nbx, nby, nbz = (bx + 1) % Lb, by, bz
    elif dir_ax == 1:
        ua = u[:, idx_a, :, :].reshape(Lb, b, n_ax, Lb, b, dim).transpose(0, 2, 3, 1, 4, 5).reshape(-1, b2, dim)
        ub = u[:, idx_b, :, :].reshape(Lb, b, n_ax, Lb, b, dim).transpose(0, 2, 3, 1, 4, 5).reshape(-1, b2, dim)
        ke = K_dir[:, idx_a, :].reshape(Lb, b, n_ax, Lb, b).transpose(0, 2, 3, 1, 4).reshape(-1, b2)
        da = deg[:, idx_a, :].reshape(Lb, b, n_ax, Lb, b).transpose(0, 2, 3, 1, 4).reshape(-1, b2)
        db = deg[:, idx_b, :].reshape(Lb, b, n_ax, Lb, b).transpose(0, 2, 3, 1, 4).reshape(-1, b2)
        MA = M_blk[:, :n_ax, :, :].reshape(-1, dim)
        MB = np.roll(M_blk, -1, axis=1)[:, :n_ax, :, :].reshape(-1, dim)
        RA = R_blk[:, :n_ax, :].reshape(-1)
        RB = np.roll(R_blk, -1, axis=1)[:, :n_ax, :].reshape(-1)
        bx, by, bz = np.meshgrid(np.arange(Lb), np.arange(n_ax), np.arange(Lb), indexing="ij")
        nbx, nby, nbz = bx, (by + 1) % Lb, bz
    else:
        ua = u[:, :, idx_a, :].reshape(Lb, b, Lb, b, n_ax, dim).transpose(0, 2, 4, 1, 3, 5).reshape(-1, b2, dim)
        ub = u[:, :, idx_b, :].reshape(Lb, b, Lb, b, n_ax, dim).transpose(0, 2, 4, 1, 3, 5).reshape(-1, b2, dim)
        ke = K_dir[:, :, idx_a].reshape(Lb, b, Lb, b, n_ax).transpose(0, 2, 4, 1, 3).reshape(-1, b2)
        da = deg[:, :, idx_a].reshape(Lb, b, Lb, b, n_ax).transpose(0, 2, 4, 1, 3).reshape(-1, b2)
        db = deg[:, :, idx_b].reshape(Lb, b, Lb, b, n_ax).transpose(0, 2, 4, 1, 3).reshape(-1, b2)
        MA = M_blk[:, :, :n_ax, :].reshape(-1, dim)
        MB = np.roll(M_blk, -1, axis=2)[:, :, :n_ax, :].reshape(-1, dim)
        RA = R_blk[:, :, :n_ax].reshape(-1)
        RB = np.roll(R_blk, -1, axis=2)[:, :, :n_ax].reshape(-1)
        bx, by, bz = np.meshgrid(np.arange(Lb), np.arange(Lb), np.arange(n_ax), indexing="ij")
        nbx, nby, nbz = bx, by, (bz + 1) % Lb

    if pbc:
        is_bdry = np.zeros(ke.shape[0], dtype=bool)
    else:
        a_wall = (bx == 0) | (bx == Lb - 1) | (by == 0) | (by == Lb - 1) | (bz == 0) | (bz == Lb - 1)
        b_wall = (nbx == 0) | (nbx == Lb - 1) | (nby == 0) | (nby == Lb - 1) | (nbz == 0) | (nbz == Lb - 1)
        is_bdry = (a_wall | b_wall).reshape(-1)

    return ua, ub, ke, da, db, MA, MB, RA, RB, is_bdry


def audit_all_interfaces_module92(
    u: np.ndarray, K: np.ndarray, L: int, b: int, pbc: bool,
    group_id: int, eta: float, r_uniform: float, r_mode: int = 0
) -> dict:
    """
    Exact Module 92 3-term (+ 4th degree-dependent r_e term when r_mode=1) residual audit
    across EVERY active inter-block face, with bulk vs. boundary stratification!
    """
    Lb = L // b
    if Lb < 2:
        return {"applicable": False, "reason": "Lb < 2 (single block, no distinct inter-block interfaces)"}

    M_blk, R_blk, _, _, _ = extract_block_state(u, K, L, b, pbc)
    M2 = 1.0 if group_id == 0 else 2.0

    deg = np.full((L, L, L), 6.0, dtype=np.float64)
    if not pbc:
        deg[0, :, :] -= 1.0; deg[L - 1, :, :] -= 1.0
        deg[:, 0, :] -= 1.0; deg[:, L - 1, :] -= 1.0
        deg[:, :, 0] -= 1.0; deg[:, :, L - 1] -= 1.0

    n_faces = 0
    n_bulk = 0
    n_bdry = 0
    max_id_err = 0.0
    max_ratio_C = 0.0
    max_ratio_J = 0.0
    max_ratio_A = 0.0
    max_ratio_tot = 0.0
    max_abs_delta = 0.0
    violations_C = 0
    violations_J = 0
    violations_J_sign = 0
    violations_A = 0
    violations_tot = 0
    sum_abs_tot = 0.0
    sum_abs_bulk = 0.0
    sum_abs_bdry = 0.0
    sum_bound_tot = 0.0
    sum_abs_C = 0.0
    sum_abs_J = 0.0
    sum_abs_A = 0.0
    sum_abs_dr = 0.0
    sum_tau = 0.0
    mean_1mR = float(np.mean(1.0 - R_blk))
    tol = 1e-12

    for dir_ax in range(3):
        ua, ub, ke, da, db, MA, MB, RA, RB, is_bdry = _extract_axis_faces(
            u, K, deg, M_blk, R_blk, L, b, pbc, dir_ax
        )
        nf = ke.shape[0]
        ce = np.sum(ua * ub, axis=-1)
        rge = R_G_vec(group_id, ke)
        cbar = np.mean(ce, axis=-1)
        kbar = np.mean(ke, axis=-1)
        rg_kbar = R_G_vec(group_id, kbar)
        rg_bar = np.mean(rge, axis=-1)
        cM = np.sum(MA * MB, axis=-1)

        if r_mode == 0:
            inv_re = np.full_like(ke, 1.0 / r_uniform)
            inv_reff = np.full(nf, 1.0 / r_uniform, dtype=np.float64)
        else:
            inv_re = 0.5 * (1.0 / da + 1.0 / db)
            inv_reff = np.mean(inv_re, axis=-1)

        micro_drift = np.mean(eta * (ce * rge - 2.0 * ke * inv_re), axis=-1)
        macro_drift = eta * (cM * rg_kbar - 2.0 * kbar * inv_reff)
        delta = micro_drift - macro_drift

        C_term = np.mean((ce - cbar[:, None]) * (rge - rg_bar[:, None]), axis=-1)
        J_term = cbar * (rg_bar - rg_kbar)
        A_term = (cbar - cM) * rg_kbar
        dr_term = -2.0 * (np.mean(ke * inv_re, axis=-1) - kbar * inv_reff)

        id_err = np.abs(delta / eta - (C_term + J_term + A_term + dr_term))
        max_id_err = max(max_id_err, float(np.max(id_err)))
        max_abs_delta = max(max_abs_delta, float(np.max(np.abs(delta))))

        vc = np.mean((ce - cbar[:, None]) ** 2, axis=-1)
        vk = np.mean((ke - kbar[:, None]) ** 2, axis=-1)
        uA_face = np.mean(ua, axis=1)
        uB_face = np.mean(ub, axis=1)
        tauA = np.linalg.norm(uA_face - MA, axis=-1)
        tauB = np.linalg.norm(uB_face - MB, axis=-1)
        sigA = np.sqrt(np.mean(np.sum((ua - MA[:, None, :]) ** 2, axis=-1), axis=-1))
        sigB = np.sqrt(np.mean(np.sum((ub - MB[:, None, :]) ** 2, axis=-1), axis=-1))

        bnd_C = 0.5 * np.sqrt(np.maximum(vc * vk, 0.0))
        bnd_J = 0.5 * M2 * np.abs(cbar) * vk
        bnd_A = rg_kbar * (tauA * RB + RA * tauB + sigA * sigB)
        bnd_tot = eta * (bnd_C + bnd_J + bnd_A + np.abs(dr_term))

        violations_C += int(np.sum(np.abs(C_term) > bnd_C + tol))
        violations_J += int(np.sum(np.abs(J_term) > bnd_J + tol))
        violations_J_sign += int(np.sum((cbar >= 0.0) & ((rg_kbar - rg_bar) < -tol)))
        violations_A += int(np.sum(np.abs(A_term) > bnd_A + tol))
        violations_tot += int(np.sum(np.abs(delta) > bnd_tot + tol))

        mC = bnd_C > 1e-13
        if np.any(mC):
            max_ratio_C = max(max_ratio_C, float(np.max(np.abs(C_term[mC]) / bnd_C[mC])))
        mJ = bnd_J > 1e-13
        if np.any(mJ):
            max_ratio_J = max(max_ratio_J, float(np.max(np.abs(J_term[mJ]) / bnd_J[mJ])))
        mA = bnd_A > 1e-13
        if np.any(mA):
            max_ratio_A = max(max_ratio_A, float(np.max(np.abs(A_term[mA]) / bnd_A[mA])))
        mT = bnd_tot > 1e-13
        if np.any(mT):
            max_ratio_tot = max(max_ratio_tot, float(np.max(np.abs(delta[mT]) / bnd_tot[mT])))

        abs_d = np.abs(delta)
        sum_abs_tot += float(np.sum(abs_d))
        if np.any(~is_bdry):
            n_bulk += int(np.sum(~is_bdry))
            sum_abs_bulk += float(np.sum(abs_d[~is_bdry]))
        if np.any(is_bdry):
            n_bdry += int(np.sum(is_bdry))
            sum_abs_bdry += float(np.sum(abs_d[is_bdry]))
        sum_bound_tot += float(np.sum(bnd_tot))
        sum_abs_C += float(np.sum(np.abs(eta * C_term)))
        sum_abs_J += float(np.sum(np.abs(eta * J_term)))
        sum_abs_A += float(np.sum(np.abs(eta * A_term)))
        sum_abs_dr += float(np.sum(np.abs(eta * dr_term)))
        sum_tau += float(np.sum(0.5 * (tauA + tauB)))
        n_faces += nf

    inv_n = 1.0 / max(n_faces, 1)
    return {
        "applicable": True,
        "n_faces": n_faces,
        "n_bulk_faces": n_bulk,
        "n_boundary_faces": n_bdry,
        "mean_1mR": mean_1mR,
        "mean_tau": sum_tau * inv_n,
        "max_identity_err": max_id_err,
        "max_abs_delta": max_abs_delta,
        "violations_C": violations_C,
        "violations_J": violations_J,
        "violations_J_sign": violations_J_sign,
        "violations_A": violations_A,
        "violations_tot": violations_tot,
        "max_ratio_C": max_ratio_C,
        "max_ratio_J": max_ratio_J,
        "max_ratio_A": max_ratio_A,
        "max_ratio_tot": max_ratio_tot,
        "mean_abs_delta": sum_abs_tot * inv_n,
        "mean_abs_delta_bulk": (sum_abs_bulk / n_bulk) if n_bulk > 0 else None,
        "mean_abs_delta_boundary": (sum_abs_bdry / n_bdry) if n_bdry > 0 else None,
        "mean_bound_tot": sum_bound_tot * inv_n,
        "mean_abs_C": sum_abs_C * inv_n,
        "mean_abs_J": sum_abs_J * inv_n,
        "mean_abs_A": sum_abs_A * inv_n,
        "mean_abs_dr": sum_abs_dr * inv_n,
    }


def total_clifford_energy(u: np.ndarray, K: np.ndarray, pbc: bool) -> float:
    E = 0.0
    for d in range(3):
        if pbc:
            u_nb = np.roll(u, -1, axis=d)
            E -= float(np.sum(K[..., d] * np.sum(u * u_nb, axis=-1)))
        else:
            if d == 0:
                E -= float(np.sum(K[:-1, :, :, 0] * np.sum(u[:-1] * u[1:], axis=-1)))
            elif d == 1:
                E -= float(np.sum(K[:, :-1, :, 1] * np.sum(u[:, :-1] * u[:, 1:], axis=-1)))
            else:
                E -= float(np.sum(K[:, :, :-1, 2] * np.sum(u[:, :, :-1] * u[:, :, 1:], axis=-1)))
    return E


def energy_block_partition(u: np.ndarray, K: np.ndarray, L: int, b: int, pbc: bool) -> dict:
    H_tot = total_clifford_energy(u, K, pbc)
    H_int = 0.0
    H_ext = 0.0
    for d in range(3):
        if pbc:
            u_nb = np.roll(u, -1, axis=d)
            e_bond = -K[..., d] * np.sum(u * u_nb, axis=-1)
            coords = np.arange(L)
            is_ext = ((coords % b) == (b - 1))
            if d == 0:
                H_ext += float(np.sum(e_bond[is_ext, :, :]))
                H_int += float(np.sum(e_bond[~is_ext, :, :]))
            elif d == 1:
                H_ext += float(np.sum(e_bond[:, is_ext, :]))
                H_int += float(np.sum(e_bond[:, ~is_ext, :]))
            else:
                H_ext += float(np.sum(e_bond[:, :, is_ext]))
                H_int += float(np.sum(e_bond[:, :, ~is_ext]))
        else:
            coords = np.arange(L - 1)
            is_ext = ((coords % b) == (b - 1))
            if d == 0:
                e_bond = -K[:-1, :, :, 0] * np.sum(u[:-1] * u[1:], axis=-1)
                H_ext += float(np.sum(e_bond[is_ext, :, :]))
                H_int += float(np.sum(e_bond[~is_ext, :, :]))
            elif d == 1:
                e_bond = -K[:, :-1, :, 1] * np.sum(u[:, :-1] * u[:, 1:], axis=-1)
                H_ext += float(np.sum(e_bond[:, is_ext, :]))
                H_int += float(np.sum(e_bond[:, ~is_ext, :]))
            else:
                e_bond = -K[:, :, :-1, 2] * np.sum(u[:, :, :-1] * u[:, :, 1:], axis=-1)
                H_ext += float(np.sum(e_bond[:, :, is_ext]))
                H_int += float(np.sum(e_bond[:, :, ~is_ext]))
    return {
        "H_tot": H_tot,
        "H_int": H_int,
        "H_ext": H_ext,
        "abs_err": abs(H_tot - (H_int + H_ext)),
    }


def make_rotors_from_noise(rng: np.random.Generator, L: int, dim: int, sigma: float,
                           base_vec: np.ndarray | None = None) -> np.ndarray:
    if base_vec is None:
        base_vec = np.zeros(dim, dtype=np.float64)
        base_vec[0] = 1.0
    if dim == 2:
        theta = rng.normal(0.0, sigma, size=(L, L, L))
        ang0 = math.atan2(base_vec[1], base_vec[0])
        u = np.stack([np.cos(ang0 + theta), np.sin(ang0 + theta)], axis=-1)
        return np.ascontiguousarray(u, dtype=np.float64)
    else:
        noise = rng.normal(0.0, sigma, size=(L, L, L, 4))
        dot = np.sum(noise * base_vec[None, None, None, :], axis=-1, keepdims=True)
        tang = noise - dot * base_vec[None, None, None, :]
        tnorm = np.linalg.norm(tang, axis=-1, keepdims=True)
        u = np.cos(tnorm) * base_vec[None, None, None, :] + np.sin(tnorm) * (tang / np.maximum(tnorm, 1e-15))
        return np.ascontiguousarray(normalize_rotors(u), dtype=np.float64)


_INT32_MAX = 2147483647


def _validate_cint(val: int, name: str, lo: int = 0, hi: int = _INT32_MAX) -> int:
    if isinstance(val, bool) or not isinstance(val, (int, np.integer)):
        raise ValueError(f"{name} must be an integer, got {type(val).__name__}")
    ival = int(val)
    if not (lo <= ival <= hi):
        raise ValueError(f"{name}={ival} outside valid int32 range [{lo}, {hi}]")
    return ival


def _validate_group_dim(group_id: int, dim: int) -> int:
    gid = _validate_cint(group_id, "group_id", 0, 1)
    if not ((gid == 0 and dim == 2) or (gid == 1 and dim == 4)):
        raise ValueError(f"group_id={gid} incompatible with rotor dimension dim={dim} (expected (0,2) or (1,4))")
    return gid


def _validate_cubic_grid(arr: np.ndarray, name: str, last_dim: int | tuple[int, ...]) -> tuple[int, int]:
    if arr.ndim != 4:
        raise ValueError(f"{name} must be 4D (L, L, L, C), got shape {arr.shape}")
    L0, L1, L2, C = arr.shape
    if not (L0 == L1 == L2 and 1 <= L0 <= 256):
        raise ValueError(f"{name} must have cubic shape L in [1, 256], got {arr.shape}")
    allowed = (last_dim,) if isinstance(last_dim, int) else last_dim
    if C not in allowed:
        raise ValueError(f"{name} last dimension must be in {allowed}, got {C}")
    if not np.all(np.isfinite(arr)):
        raise ValueError(f"{name} contains non-finite values")
    return L0, C


def evolve_fine_py(lib, u: np.ndarray, K: np.ndarray, pbc: bool, group_id: int,
                   living: bool, eta: float, r_uniform: float, dt: float, n_steps: int,
                   r_mode: int = 0, freeze_rotors: bool = False) -> tuple[np.ndarray, np.ndarray]:
    u_c = np.ascontiguousarray(u, dtype=np.float64).copy()
    K_c = np.ascontiguousarray(K, dtype=np.float64).copy()
    L, dim = _validate_cubic_grid(u_c, "u", (2, 4))
    LK, _ = _validate_cubic_grid(K_c, "K", 3)
    if LK != L:
        raise ValueError(f"u and K grid sizes disagree: {L} vs {LK}")
    gid = _validate_group_dim(group_id, dim)
    rm = _validate_cint(r_mode, "r_mode", 0, 1)
    nst = _validate_cint(n_steps, "n_steps", 0, _INT32_MAX)
    rc = lib.c_evolve_fine_3d(
        L, 1 if pbc else 0, dim, gid, 1 if living else 0,
        float(eta), float(r_uniform), rm, float(dt), nst,
        1 if freeze_rotors else 0,
        u_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        K_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    if rc != 0:
        raise RuntimeError(f"c_evolve_fine_3d returned error {rc}")
    return u_c, K_c


def evolve_coarse_py(lib, U: np.ndarray, Kbar: np.ndarray, R_amp: np.ndarray, K_int: np.ndarray,
                     b: int, pbc: bool, group_id: int, living: bool, closure_mode: int,
                     eta: float, r_uniform: float, dt: float, n_steps: int,
                     evolve_k_int: bool = True) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    U_c = np.ascontiguousarray(U, dtype=np.float64).copy()
    K_c = np.ascontiguousarray(Kbar, dtype=np.float64).copy()
    R_c = np.ascontiguousarray(R_amp, dtype=np.float64).copy()
    Ki_c = np.ascontiguousarray(K_int, dtype=np.float64).copy()
    Lb, dim = _validate_cubic_grid(U_c, "U", (2, 4))
    LK, _ = _validate_cubic_grid(K_c, "Kbar", 3)
    if LK != Lb:
        raise ValueError(f"U and Kbar grid sizes disagree: {Lb} vs {LK}")
    if R_c.shape != (Lb, Lb, Lb) or Ki_c.shape != (Lb, Lb, Lb):
        raise ValueError(f"R_amp/K_int must have shape ({Lb},{Lb},{Lb}), got {R_c.shape}, {Ki_c.shape}")
    if not (np.all(np.isfinite(R_c)) and np.all(np.isfinite(Ki_c))):
        raise ValueError("R_amp or K_int contains non-finite values")
    b_val = _validate_cint(b, "b", 1, 256)
    gid = _validate_group_dim(group_id, dim)
    cm = _validate_cint(closure_mode, "closure_mode", 0, 2)
    nst = _validate_cint(n_steps, "n_steps", 0, _INT32_MAX)
    rc = lib.c_evolve_coarse_3d(
        Lb, b_val, 1 if pbc else 0, dim, gid, 1 if living else 0,
        cm, 1 if evolve_k_int else 0,
        float(eta), float(r_uniform), float(dt), nst,
        R_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        Ki_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        U_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        K_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    if rc != 0:
        raise RuntimeError(f"c_evolve_coarse_3d returned error {rc}")
    return U_c, K_c, Ki_c


def evolve_adaptive_py(lib, u: np.ndarray, K: np.ndarray, b: int, pbc: bool, group_id: int,
                       living: bool, eta: float, r_uniform: float, dt: float, n_steps: int,
                       eps_adapt: float, check_interval: int = 10,
                       use_tilt_trigger: bool = True) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    u_c = np.ascontiguousarray(u, dtype=np.float64).copy()
    K_c = np.ascontiguousarray(K, dtype=np.float64).copy()
    L, dim = _validate_cubic_grid(u_c, "u", (2, 4))
    LK, _ = _validate_cubic_grid(K_c, "K", 3)
    if LK != L:
        raise ValueError(f"u and K grid sizes disagree: {L} vs {LK}")
    b_val = _validate_cint(b, "b", 1, L)
    if (L % b_val) != 0:
        raise ValueError(f"block size b={b_val} must positively divide L={L}")
    gid = _validate_group_dim(group_id, dim)
    nst = _validate_cint(n_steps, "n_steps", 0, _INT32_MAX)
    ci = _validate_cint(check_interval, "check_interval", 0, _INT32_MAX)
    Lb = L // b_val
    mask_out = np.zeros((Lb, Lb, Lb), dtype=np.int32)
    avg_ff = ctypes.c_double(0.0)
    rc = lib.c_evolve_adaptive_3d(
        L, b_val, 1 if pbc else 0, dim, gid, 1 if living else 0,
        float(eta), float(r_uniform), float(dt), nst,
        float(eps_adapt), ci, 1 if use_tilt_trigger else 0,
        u_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        K_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        mask_out.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        ctypes.byref(avg_ff),
    )
    if rc != 0:
        raise RuntimeError(f"c_evolve_adaptive_3d returned error {rc}")
    return u_c, K_c, mask_out, float(avg_ff.value)


def block_geodesic_errors(U1: np.ndarray, U2: np.ndarray) -> tuple[float, float]:
    dots = np.clip(np.sum(U1 * U2, axis=-1), -1.0, 1.0)
    ang = np.arccos(dots)
    return float(np.sqrt(np.mean(ang**2))), float(np.max(ang))


def u1_vortex_antivortex_winding(u: np.ndarray) -> tuple[int, int]:
    L = u.shape[0]
    th = np.arctan2(u[:, :, L // 2, 1], u[:, :, L // 2, 0])
    def wrap_pi(a):
        return (a + PI) % (2.0 * PI) - PI
    d1 = wrap_pi(np.roll(th, -1, axis=0) - th)
    d2 = wrap_pi(np.roll(np.roll(th, -1, axis=0), -1, axis=1) - np.roll(th, -1, axis=0))
    d3 = wrap_pi(np.roll(th, -1, axis=1) - np.roll(np.roll(th, -1, axis=0), -1, axis=1))
    d4 = wrap_pi(th - np.roll(th, -1, axis=1))
    w = np.rint((d1 + d2 + d3 + d4) / (2.0 * PI)).astype(int)
    return int(np.sum(w > 0)), int(np.sum(w < 0))


# Exact 11-point symmetric degree-4 Keast quadrature on unit 3-simplex Delta_3 (vol = 1/6)
# Verified: sum(weights) = 1/6 and exact on all degree <= 4 polynomials!
_KEAST11_BARY = np.array([
    [0.25, 0.25, 0.25, 0.25],
    [0.7857142857142857, 0.07142857142857142, 0.07142857142857142, 0.07142857142857142],
    [0.07142857142857142, 0.7857142857142857, 0.07142857142857142, 0.07142857142857142],
    [0.07142857142857142, 0.07142857142857142, 0.7857142857142857, 0.07142857142857142],
    [0.07142857142857142, 0.07142857142857142, 0.07142857142857142, 0.7857142857142857],
    [0.3994035761667992, 0.3994035761667992, 0.1005964238332008, 0.1005964238332008],
    [0.3994035761667992, 0.1005964238332008, 0.3994035761667992, 0.1005964238332008],
    [0.3994035761667992, 0.1005964238332008, 0.1005964238332008, 0.3994035761667992],
    [0.1005964238332008, 0.3994035761667992, 0.3994035761667992, 0.1005964238332008],
    [0.1005964238332008, 0.3994035761667992, 0.1005964238332008, 0.3994035761667992],
    [0.1005964238332008, 0.1005964238332008, 0.3994035761667992, 0.3994035761667992],
], dtype=np.float64)
_KEAST11_W = np.array([
    -0.013155555555555556,
    0.007622222222222222, 0.007622222222222222, 0.007622222222222222, 0.007622222222222222,
    0.024888888888888888, 0.024888888888888888, 0.024888888888888888,
    0.024888888888888888, 0.024888888888888888, 0.024888888888888888,
], dtype=np.float64)  # exact sum = 1/6!

# 6 positively-oriented Kuhn tetrahedra partitioning [0,1]^3 (all det = +1)
_KUHN_TETS = [
    ((0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)),  # x -> y -> z (+1)
    ((0, 0, 0), (1, 0, 0), (1, 1, 1), (1, 0, 1)),  # x -> z -> y (swapped last two -> +1)
    ((0, 0, 0), (0, 1, 0), (1, 1, 1), (1, 1, 0)),  # y -> x -> z (swapped -> +1)
    ((0, 0, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)),  # y -> z -> x (+1)
    ((0, 0, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1)),  # z -> x -> y (+1)
    ((0, 0, 0), (0, 0, 1), (1, 1, 1), (0, 1, 1)),  # z -> y -> x (swapped -> +1)
]


def _spherical_tet_solid_angle_s3(q0: np.ndarray, q1: np.ndarray,
                                  q2: np.ndarray, q3: np.ndarray) -> np.ndarray:
    """
    Approximate signed geodesic solid angle on S^3 for an array of tetrahedra (q0, q1, q2, q3) [..., 4]:
      Omega = det[q0, q1, q2, q3] * int_{Delta_3} ||sum_k w_k q_k||^{-4} dw_1 dw_2 dw_3
    Evaluated numerically with the 11-point degree-4 Keast quadrature rule on Delta_3 as a continuous
    cross-check on the non-polynomial integrand (exact integer topological degree is supplied by
    `_brouwer_hopf_degree_at_point` via cone-containment counting).
    """
    M = np.stack([q0, q1, q2, q3], axis=-1)  # [..., 4, 4]
    det = np.linalg.det(M)
    # Only integrate non-degenerate simplices
    nz = np.abs(det) > 1e-15
    omega = np.zeros_like(det)
    if not np.any(nz):
        return omega
    V = M[nz]  # [K, 4, 4] (columns are vertices q0..q3)
    # p[k, q, comp] = sum_v V[k, comp, v] * bary[q, v]
    p = np.einsum("kcv,qv->kqc", V, _KEAST11_BARY)
    n2 = np.sum(p * p, axis=-1)  # [K, 11]
    inv_n4 = 1.0 / np.maximum(n2 * n2, 1e-30)
    integral = inv_n4 @ _KEAST11_W  # [K]
    omega[nz] = det[nz] * integral
    return omega


def _brouwer_hopf_degree_at_point(u_pad: np.ndarray, nx: int, p_star: np.ndarray) -> int:
    """
    Exact Brouwer-Hopf simplicial topological degree B in Z of the piecewise-geodesic
    Kuhn triangulation u: T^3 -> S^3 at a generic regular value p_star in S^3:
      B = sum_{tets with M^{-1} p_star > 0} sign(det M),  M = [q0, q1, q2, q3].
    Exact integer with zero quadrature error (independent of p_star whenever no simplex
    contains the origin in its Euclidean convex hull)!
    """
    deg_sum = 0
    for v0, v1, v2, v3 in _KUHN_TETS:
        q0 = u_pad[v0[0]:v0[0]+nx, v0[1]:v0[1]+nx, v0[2]:v0[2]+nx]
        q1 = u_pad[v1[0]:v1[0]+nx, v1[1]:v1[1]+nx, v1[2]:v1[2]+nx]
        q2 = u_pad[v2[0]:v2[0]+nx, v2[1]:v2[1]+nx, v2[2]:v2[2]+nx]
        q3 = u_pad[v3[0]:v3[0]+nx, v3[1]:v3[1]+nx, v3[2]:v3[2]+nx]
        # Necessary filter: p_star can lie in positive cone only if for every component,
        # not all 4 vertices have opposite sign from p_star (fast bounding check)
        M = np.stack([q0, q1, q2, q3], axis=-1).reshape(-1, 4, 4)
        # Fast pre-filter: at least one vertex has positive inner product with p_star
        dots = np.einsum("kcv,c->kv", M, p_star)
        cand = np.any(dots > 0.0, axis=-1)
        if not np.any(cand):
            continue
        Mc = M[cand]
        det = np.linalg.det(Mc)
        nz = np.abs(det) > 1e-14
        if not np.any(nz):
            continue
        Mc = Mc[nz]
        det = det[nz]
        rhs = np.broadcast_to(p_star[None, :], (Mc.shape[0], 4))
        lam = np.linalg.solve(Mc, rhs[..., None])[..., 0]
        inside = np.all(lam > 0.0, axis=-1)
        if np.any(inside):
            deg_sum += int(np.sum(np.where(det[inside] > 0.0, 1, -1)))
    return deg_sum


# Three independent generic irrational regular values across S^3 (south pole + two antipodal-free equator points)
_S3_REGULAR_POINTS = [
    np.array([-1.0, 1.13e-5, -2.71e-5, 3.14e-5], dtype=np.float64),
    np.array([-0.57, 0.43, -0.51, 0.47], dtype=np.float64),
    np.array([-0.21, -0.63, 0.59, -0.46], dtype=np.float64),
]
_S3_REGULAR_POINTS = [p / np.linalg.norm(p) for p in _S3_REGULAR_POINTS]


def su2_geodesic_s3_degree(u: np.ndarray, pbc: bool = True) -> dict:
    """
    Exact integer Brouwer-Hopf simplicial topological degree B in Z of u: T^3 -> S^3
    evaluated at 3 independent regular values across S^3, cross-checked against the
    continuous 11-point Keast spherical-tetrahedron geodesic solid-angle integral!
    """
    L = u.shape[0]
    if pbc:
        u_pad = np.pad(u, ((0, 1), (0, 1), (0, 1), (0, 0)), mode="wrap")
        nx = L
    else:
        u_pad = u
        nx = L - 1

    bh_vals = [_brouwer_hopf_degree_at_point(u_pad, nx, p) for p in _S3_REGULAR_POINTS]
    all_agree = bool(bh_vals[0] == bh_vals[1] == bh_vals[2])

    total_omega = 0.0
    for v0, v1, v2, v3 in _KUHN_TETS:
        q0 = u_pad[v0[0]:v0[0]+nx, v0[1]:v0[1]+nx, v0[2]:v0[2]+nx]
        q1 = u_pad[v1[0]:v1[0]+nx, v1[1]:v1[1]+nx, v1[2]:v1[2]+nx]
        q2 = u_pad[v2[0]:v2[0]+nx, v2[1]:v2[1]+nx, v2[2]:v2[2]+nx]
        q3 = u_pad[v3[0]:v3[0]+nx, v3[1]:v3[1]+nx, v3[2]:v3[2]+nx]
        total_omega += float(np.sum(_spherical_tet_solid_angle_s3(q0, q1, q2, q3)))

    B_keast = total_omega / (2.0 * PI * PI)
    return {
        "B_int": int(bh_vals[0]),
        "B_bh_3points": bh_vals,
        "all_basepoints_agree": all_agree,
        "B_keast11": B_keast,
        "B_geodesic": B_keast,
        "min_q0": float(np.min(u[..., 0])),
        "max_q0": float(np.max(u[..., 0])),
    }


def make_periodic_skyrmion_hedgehog(L: int, r_core: float) -> np.ndarray:
    """
    Smooth periodic B = -1 hedgehog map T^3 -> S^3 centered at integer site (L//2, L//2, L//2)
    so min(q0) = -1.000 exactly at the core, with compact radial cutoff r_cut = L/2 - 1 so
    u = (+1, 0, 0, 0) identically on the outer box boundary (exact T^3 periodicity!).
    """
    cx = float(L // 2)
    gx, gy, gz = np.meshgrid(np.arange(L) - cx, np.arange(L) - cx, np.arange(L) - cx, indexing="ij")
    rad = np.sqrt(gx**2 + gy**2 + gz**2)
    r_cut = 0.5 * L - 1.0
    s = np.clip(rad / r_cut, 0.0, 1.0)
    f_prof = PI * np.exp(-rad / r_core) * (1.0 - s**2)**2
    rn = np.maximum(rad, 1e-12)
    u = np.stack([
        np.cos(f_prof),
        np.sin(f_prof) * gx / rn,
        np.sin(f_prof) * gy / rn,
        np.sin(f_prof) * gz / rn,
    ], axis=-1)
    return np.ascontiguousarray(normalize_rotors(u), dtype=np.float64)


# ===========================================================================
# MAIN BENCHMARK SUITE
# ===========================================================================
def main() -> None:
    t0_all = time.perf_counter()
    print("=" * 78)
    print("EXP-LP-092: RUNG 2.1 — OSCILLATOR SCALING FIDELITY LAW (3D C99 BENCHMARK)")
    print("=" * 78, flush=True)

    results: dict = {
        "experiment": "EXP-LP-092",
        "title": "Oscillator Scaling Fidelity Law: Adaptive Meta-Oscillator Block-Rotor RG (3D Living vs Frozen)",
        "lean_module": "Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean",
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "matplotlib": matplotlib.__version__,
            "platform": platform.platform(),
            "machine": platform.machine(),
            "cpu_model": get_cpu_model(),
            "compiler": get_compiler_version(),
            "compiler_flags": C99_FLAGS,
            "lean_mod92_sha256": sha256_full(LEAN_MOD92) if LEAN_MOD92.exists() else None,
        },
        "parts": {},
    }

    with tempfile.TemporaryDirectory(prefix="exp_lp092_c99_") as td:
        lib = compile_c99_engine(Path(td))
        print("  Compiled C99 engine cleanly with clang -std=c99 -O3 -Wall -Wextra.", flush=True)

        # -------------------------------------------------------------------
        # PART 0: MACHINE-PRECISION SELF-TESTS (BESSEL, CONCAVITY, PARTITION,
        #         FACE-INDEX PARITY, EDGE GUARDS, S^3 DEGREE, RK2 PARITY)
        # -------------------------------------------------------------------
        print("\n=== PART 0: C99 & Lean Module 92 Self-Tests ===", flush=True)
        K_grid = np.concatenate([np.geomspace(1e-8, 500.0, 200), np.array([1e3, 1e4, 1e5, 1e6])])
        err_u1 = max(abs(lib.c_R_U1(float(k)) - float(R_G_vec(0, np.array([k]))[0])) for k in K_grid)
        err_su2 = max(abs(lib.c_R_SU2(float(k)) - float(R_G_vec(1, np.array([k]))[0])) for k in K_grid)
        err_u1_1e6 = abs(lib.c_R_U1(1e6) - float(ive(1, 1e6) / ive(0, 1e6)))
        err_su2_1e6 = abs(lib.c_R_SU2(1e6) - float(ive(2, 2e6) / ive(1, 2e6)))
        record_check("P0_bessel_cf_and_hankel_accuracy", max(err_u1, err_su2) < 1e-13,
                     f"K in [1e-8, 1e6]: max |C99 - scipy.ive| U(1)={err_u1:.2e}, SU(2)={err_su2:.2e} "
                     f"(at 1e6: U1={err_u1_1e6:.2e}, SU2={err_su2_1e6:.2e})")

        K_curv = np.geomspace(1e-3, 50.0, 400)
        r0 = R_G_vec(0, K_curv)
        r0p = 1.0 - r0**2 - r0 / K_curv
        r0pp = -(2.0 * r0 + 1.0 / K_curv) * r0p + r0 / K_curv**2
        rs = R_G_vec(1, K_curv)
        rsp = 2.0 * (1.0 - rs**2) - 3.0 * rs / K_curv
        rspp = -(4.0 * rs + 3.0 / K_curv) * rsp + 3.0 * rs / K_curv**2
        conc_ok = (float(np.min(r0pp)) > -1.0 and float(np.max(r0pp)) < 0.0 and
                   float(np.min(rspp)) > -2.0 and float(np.max(rspp)) < 0.0)
        record_check("P0_concavity_bounds", conc_ok,
                     f"R_U1'' in [{np.min(r0pp):.4f}, {np.max(r0pp):.2e}] (>-1,<0); "
                     f"R_SU2'' in [{np.min(rspp):.4f}, {np.max(rspp):.2e}] (>-2,<0)")

        # Genuinely signed frustrated couplings K_e in [-2.5, +3.0] for Module 92 Part 1 partition test!
        rng0 = np.random.default_rng(9200)
        u_frust = normalize_rotors(rng0.normal(size=(16, 16, 16, 4)))
        K_frust = rng0.uniform(-2.5, 3.0, size=(16, 16, 16, 3))
        part_errs = []
        for bb in (2, 4, 8):
            for pbc_flag in (True, False):
                pe = energy_block_partition(u_frust, K_frust, 16, bb, pbc_flag)
                part_errs.append(pe["abs_err"])
        max_part_err = max(part_errs)
        Mb, Rb, Ub, _, _ = extract_block_state(u_frust, np.abs(K_frust), 16, 4, True)
        ub_reshaped = u_frust.reshape(4, 4, 4, 4, 4, 4, 4)
        var_M = np.mean(np.sum((ub_reshaped - Mb[:, None, :, None, :, None, :])**2, axis=-1), axis=(1, 3, 5))
        var_U = np.mean(np.sum((ub_reshaped - Ub[:, None, :, None, :, None, :])**2, axis=-1), axis=(1, 3, 5))
        disp_err_M = float(np.max(np.abs(var_M - (1.0 - Rb**2))))
        disp_err_U = float(np.max(np.abs(var_U - 2.0 * (1.0 - Rb))))
        record_check("P0_signed_partition_and_dispersion",
                     max_part_err < 1e-12 and max(disp_err_M, disp_err_U) < 1e-13,
                     f"signed K in [-2.5, 3.0]: max|H_tot-(H_int+H_ext)|={max_part_err:.2e} (<1e-12), "
                     f"disp_M={disp_err_M:.2e}, disp_U={disp_err_U:.2e}")

        # Explicit scalar triple-loop parity check on face extractor (kills B3 axis-transpose bugs forever!)
        u_idx_chk = normalize_rotors(rng0.normal(size=(8, 8, 8, 2)))
        K_idx_chk = rng0.uniform(0.3, 2.7, size=(8, 8, 8, 3))
        deg_chk = np.full((8, 8, 8), 6.0, dtype=np.float64)
        M_chk, R_chk, _, _, _ = extract_block_state(u_idx_chk, K_idx_chk, 8, 2, True)
        max_face_idx_err = 0.0
        for dir_ax in range(3):
            ua_v, ub_v, ke_v, _, _, _, _, _, _, _ = _extract_axis_faces(
                u_idx_chk, K_idx_chk, deg_chk, M_chk, R_chk, 8, 2, True, dir_ax
            )
            row_i = 0
            for bx in range(4):
                for by in range(4):
                    for bz in range(4):
                        ks_ref = []
                        ce_ref = []
                        for p in range(2):
                            for q in range(2):
                                lx = 1 if dir_ax == 0 else p
                                ly = 1 if dir_ax == 1 else (p if dir_ax == 0 else q)
                                lz = 1 if dir_ax == 2 else q
                                x, y, z = bx * 2 + lx, by * 2 + ly, bz * 2 + lz
                                nx = (x + (dir_ax == 0)) % 8
                                ny = (y + (dir_ax == 1)) % 8
                                nz = (z + (dir_ax == 2)) % 8
                                ks_ref.append(K_idx_chk[x, y, z, dir_ax])
                                ce_ref.append(float(np.dot(u_idx_chk[x, y, z], u_idx_chk[nx, ny, nz])))
                        ce_vec = np.sum(ua_v[row_i] * ub_v[row_i], axis=-1)
                        max_face_idx_err = max(max_face_idx_err,
                                               float(np.max(np.abs(ke_v[row_i] - np.array(ks_ref)))),
                                               float(np.max(np.abs(ce_vec - np.array(ce_ref)))))
                        row_i += 1

        # Edge guards: checkerboard R_A = 0 (no NaN), disconnected K_int = 0 (0 torque), n_steps = 0, S^3 degree
        u_chk_cb = np.zeros((4, 4, 4, 2), dtype=np.float64)
        for ix in range(4):
            for iy in range(4):
                for iz in range(4):
                    u_chk_cb[ix, iy, iz, 0] = 1.0 if ((ix + iy + iz) % 2 == 0) else -1.0
        K_chk_cb = np.ones((4, 4, 4, 3), dtype=np.float64)
        _, R_cb, U_cb, Ki_cb, Kb_cb = extract_block_state(u_chk_cb, K_chk_cb, 4, 2, True)
        U_cb_out, Kb_cb_out, _ = evolve_coarse_py(lib, U_cb, Kb_cb, R_cb, Ki_cb, 2, True, 0, True, 1, 1.0, 6.0, 0.01, 5)
        cb_finite = bool(np.all(np.isfinite(U_cb_out)) and np.all(np.isfinite(Kb_cb_out)))

        # Disconnected single-endpoint K_int,A = 0, K_int,B = 1, K_bar = 1.5, orthogonal blocks -> exact 0 torque in BOTH coarse & adaptive!
        U_disc = np.zeros((2, 2, 2, 2), dtype=np.float64)
        U_disc[0, :, :, 0] = 1.0
        U_disc[1, :, :, 1] = 1.0
        R_disc = np.ones((2, 2, 2), dtype=np.float64)
        Ki_disc = np.ones((2, 2, 2), dtype=np.float64)
        Ki_disc[0, :, :] = 0.0  # ONLY left blocks disconnected; right blocks have K_int = 1.0!
        Kb_disc = np.full((2, 2, 2, 3), 1.5, dtype=np.float64)
        Kb_disc[1, :, :, 0] = 0.0; Kb_disc[:, 1, :, 1] = 0.0; Kb_disc[:, :, 1, 2] = 0.0
        U_disc_out, _, _ = evolve_coarse_py(lib, U_disc, Kb_disc, R_disc, Ki_disc, 2, False, 0, False, 1, 1.0, 6.0, 0.01, 5)
        disc_drift_coarse = float(np.max(np.abs(U_disc_out - U_disc)))

        # Identical single-endpoint disconnected test on ADAPTIVE solver (eps_adapt = 0.5 => all locked!)
        u_disc_fine = np.repeat(np.repeat(np.repeat(U_disc, 2, axis=0), 2, axis=1), 2, axis=2)
        K_disc_fine = np.full((4, 4, 4, 3), 1.5, dtype=np.float64)
        K_disc_fine[3, :, :, 0] = 0.0; K_disc_fine[:, 3, :, 1] = 0.0; K_disc_fine[:, :, 3, 2] = 0.0
        # Zero internal links inside left x-blocks (bx = 0 => lx in {0, 1}), set internal links = 1.0 in right x-blocks (bx = 1)
        for bx in range(2):
            val_ki = 0.0 if bx == 0 else 1.0
            for by in range(2):
                for bz in range(2):
                    for lx in range(2):
                        for ly in range(2):
                            for lz in range(2):
                                x, y, z = bx * 2 + lx, by * 2 + ly, bz * 2 + lz
                                if lx + 1 < 2: K_disc_fine[x, y, z, 0] = val_ki
                                if ly + 1 < 2: K_disc_fine[x, y, z, 1] = val_ki
                                if lz + 1 < 2: K_disc_fine[x, y, z, 2] = val_ki
        u_disc_ad, _, mask_disc_ad, _ = evolve_adaptive_py(
            lib, u_disc_fine, K_disc_fine, 2, False, 0, False, 1.0, 6.0, 0.01, 5,
            eps_adapt=0.5, check_interval=10, use_tilt_trigger=False
        )
        disc_drift_adapt = float(np.max(np.abs(u_disc_ad - u_disc_fine)))
        disc_mask_zero = int(np.sum(mask_disc_ad)) == 0

        # Adaptive locked-block R_A invariance across check_interval in {100, 10, 1} vs standalone coarse (kills M1!)
        # Construct uniform blocks with exact R = 0.8 (4 sites at +acos(0.8), 4 sites at -acos(0.8)), K = 1.0, zero refinement
        th_r08 = math.acos(0.8)
        u_r08 = np.zeros((4, 4, 4, 2), dtype=np.float64)
        for ix in range(4):
            for iy in range(4):
                for iz in range(4):
                    sgn = 1.0 if ((ix + iy + iz) % 2 == 0) else -1.0
                    u_r08[ix, iy, iz, 0] = math.cos(sgn * th_r08)
                    u_r08[ix, iy, iz, 1] = math.sin(sgn * th_r08)
        K_r08 = np.ones((4, 4, 4, 3), dtype=np.float64)
        _, R_r08, U_r08, Ki_r08, Kb_r08 = extract_block_state(u_r08, K_r08, 4, 2, True)
        _, _, Ki_r08_ref = evolve_coarse_py(lib, U_r08, Kb_r08, R_r08, Ki_r08, 2, True, 0, True, 1, 1.0, 6.0, 0.01, 100, evolve_k_int=True)
        ki_ref_val = float(np.mean(Ki_r08_ref))
        ki_ci_vals = {}
        for ci_test in (100, 10, 1):
            _, K_ad_ci, mask_ci, ff_ci = evolve_adaptive_py(
                lib, u_r08, K_r08, 2, True, 0, True, 1.0, 6.0, 0.01, 100,
                eps_adapt=0.5, check_interval=ci_test, use_tilt_trigger=False
            )
            _, _, _, Ki_ci_out, _ = extract_block_state(u_r08, K_ad_ci, 4, 2, True)
            ki_ci_vals[str(ci_test)] = float(np.mean(Ki_ci_out))
            assert ff_ci == 0.0 and int(np.sum(mask_ci)) == 0
        adapt_ci_max_err = max(abs(v - ki_ref_val) for v in ki_ci_vals.values())

        # C99 & Python precondition rejection guards (kills M3 & M5: b=50000 overflow, NaN r, (group_id=1,dim=2), int32 n_steps overflow!)
        rc_b_overflow = lib.c_evolve_coarse_3d(
            2, 50000, 1, 2, 0, 1, 1, 1, 1.0, 6.0, 0.01, 1,
            R_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            Ki_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            U_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            Kb_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        rc_r_nan = lib.c_evolve_coarse_3d(
            2, 2, 1, 2, 0, 1, 1, 1, 1.0, float("nan"), 0.01, 1,
            R_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            Ki_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            U_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            Kb_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        rc_grp_mismatch_coarse = lib.c_evolve_coarse_3d(
            2, 2, 1, 2, 1, 1, 1, 1, 1.0, 6.0, 0.01, 1,
            R_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            Ki_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            U_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            Kb_disc.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        rc_grp_mismatch_fine = lib.c_evolve_fine_3d(
            4, 1, 2, 1, 1, 1.0, 6.0, 0, 0.01, 1, 0,
            u_r08.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            K_r08.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        mask_tmp = np.zeros((2, 2, 2), dtype=np.int32)
        ff_tmp = ctypes.c_double(0.0)
        rc_grp_mismatch_adapt = lib.c_evolve_adaptive_3d(
            4, 2, 1, 2, 1, 1, 1.0, 6.0, 0.01, 1, 0.05, 10, 0,
            u_r08.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            K_r08.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            mask_tmp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            ctypes.byref(ff_tmp),
        )
        py_shape_rejected = False
        try:
            evolve_fine_py(lib, np.zeros((4, 5, 4, 2)), np.ones((4, 5, 4, 3)), True, 0, True, 1.0, 6.0, 0.01, 1)
        except ValueError:
            py_shape_rejected = True
        py_nsteps_overflow_rejected = False
        try:
            evolve_fine_py(lib, u_r08, K_r08, True, 0, True, 1.0, 6.0, 0.01, 4294967296)
        except ValueError:
            py_nsteps_overflow_rejected = True
        py_group_mismatch_rejected = False
        try:
            evolve_adaptive_py(lib, u_r08, K_r08, 2, True, 1, True, 1.0, 6.0, 0.01, 1, 0.05)
        except ValueError:
            py_group_mismatch_rejected = True

        # Step-weighted avg_fine_frac regression test (kills m7: 11 steps, check_interval=10 => 10 locked + 1 fine => exact 1/11!)
        u_sw = np.zeros((4, 4, 4, 2), dtype=np.float64)
        u_sw[:2, :, :, 0] = 1.0
        u_sw[2:, :, :, 0] = math.cos(0.9)
        u_sw[2:, :, :, 1] = math.sin(0.9)
        K_sw = np.full((4, 4, 4, 3), 0.1, dtype=np.float64)
        _, _, _, ff_sw11 = evolve_adaptive_py(
            lib, u_sw, K_sw, 2, True, 0, False, 1.0, 6.0, 0.001, 11,
            eps_adapt=0.05, check_interval=10, use_tilt_trigger=False
        )
        step_weight_err = abs(ff_sw11 - (1.0 / 11.0))

        # n_steps = 0 parity
        u_z0, K_z0, _, ff_z0 = evolve_adaptive_py(lib, u_idx_chk, K_idx_chk, 2, True, 0, True, 1.0, 6.0, 0.01, 0, 0.05)
        zero_step_err = float(np.max(np.abs(u_z0 - u_idx_chk)) + np.max(np.abs(K_z0 - K_idx_chk)))

        # Geodesic S^3 topological degree unit test (B = -1 on smooth periodic hedgehog, B = 0 on hemisphere)
        u_sk_unit = make_periodic_skyrmion_hedgehog(16, 3.0)
        deg_sk_unit = su2_geodesic_s3_degree(u_sk_unit, pbc=True)
        u_hemi_unit = make_rotors_from_noise(rng0, 12, 4, 0.25)
        deg_hemi_unit = su2_geodesic_s3_degree(u_hemi_unit, pbc=True)

        edge_ok = (max_face_idx_err < 1e-15 and cb_finite and
                   disc_drift_coarse == 0.0 and disc_drift_adapt == 0.0 and disc_mask_zero and
                   adapt_ci_max_err < 1e-13 and step_weight_err < 1e-14 and
                   rc_b_overflow == -1 and rc_r_nan == -1 and
                   rc_grp_mismatch_coarse == -1 and rc_grp_mismatch_fine == -1 and rc_grp_mismatch_adapt == -1 and
                   py_shape_rejected and py_nsteps_overflow_rejected and py_group_mismatch_rejected and
                   zero_step_err == 0.0 and abs(deg_sk_unit["B_int"]) == 1 and
                   deg_sk_unit["all_basepoints_agree"] and deg_sk_unit["min_q0"] < -0.99 and
                   abs(abs(deg_sk_unit["B_keast11"]) - 1.0) < 0.01 and
                   deg_hemi_unit["B_int"] == 0 and deg_hemi_unit["all_basepoints_agree"] and
                   abs(deg_hemi_unit["B_keast11"]) < 1e-4)
        record_check("P0_indexing_edge_guards_and_s3_degree", edge_ok,
                     f"face_idx_err={max_face_idx_err:.2e} (<1e-15), checkerboard_finite={cb_finite}, "
                     f"1-endpt K_int=0 drift(coarse/adapt)={disc_drift_coarse:.1e}/{disc_drift_adapt:.1e}, "
                     f"adapt_ci_R0p8_err={adapt_ci_max_err:.2e}, ff_11step_err={step_weight_err:.2e}, "
                     f"guards(b50k/NaN/grp3/py3)=({rc_b_overflow},{rc_r_nan},({rc_grp_mismatch_fine},{rc_grp_mismatch_coarse},{rc_grp_mismatch_adapt}),({py_shape_rejected},{py_nsteps_overflow_rejected},{py_group_mismatch_rejected})), "
                     f"S3_BH(hedgehog)={deg_sk_unit['B_bh_3points']} (keast={deg_sk_unit['B_keast11']:.5f}, min_q0={deg_sk_unit['min_q0']:.3f}), "
                     f"S3_BH(hemi)={deg_hemi_unit['B_bh_3points']}")

        # RK2 timestep-halving convergence + Adaptive(eps=0) parity check
        u_dt0 = make_rotors_from_noise(rng0, 8, 4, 0.25)
        K_dt0 = np.full((8, 8, 8, 3), 1.5, dtype=np.float64)
        u_dt1, K_dt1 = evolve_fine_py(lib, u_dt0, K_dt0, True, 1, True, 0.5, 6.0, 0.01, 50)
        u_dt2, K_dt2 = evolve_fine_py(lib, u_dt0, K_dt0, True, 1, True, 0.5, 6.0, 0.005, 100)
        u_ad_par, K_ad_par, _, ff_par = evolve_adaptive_py(lib, u_dt0, K_dt0, 4, True, 1, True, 0.5, 6.0, 0.01, 50,
                                                           eps_adapt=0.0, check_interval=10, use_tilt_trigger=True)
        rk2_u_err = float(np.max(np.linalg.norm(u_dt1 - u_dt2, axis=-1)))
        rk2_k_err = float(np.max(np.abs(K_dt1 - K_dt2)))
        ad_par_u = float(np.max(np.linalg.norm(u_dt1 - u_ad_par, axis=-1)))
        ad_par_k = float(np.max(np.abs(K_dt1 - K_ad_par)))
        record_check("P0_rk2_timestep_halving_and_adaptive_parity",
                     rk2_u_err < 1e-4 and rk2_k_err < 1e-4 and ff_par == 1.0 and ad_par_u < 1e-13 and ad_par_k < 1e-13,
                     f"dt=0.01 vs 0.005: du={rk2_u_err:.2e}, dK={rk2_k_err:.2e}; "
                     f"adaptive(eps=0) vs fine RK2 parity: ff={ff_par:.2f}, du={ad_par_u:.2e}, dK={ad_par_k:.2e}")

        results["parts"]["part0_selftests"] = {
            "bessel_err_u1_max_1e6": err_u1,
            "bessel_err_su2_max_1e6": err_su2,
            "bessel_err_u1_at_1e6": err_u1_1e6,
            "bessel_err_su2_at_1e6": err_su2_1e6,
            "r0pp_min": float(np.min(r0pp)),
            "r0pp_max": float(np.max(r0pp)),
            "rspp_min": float(np.min(rspp)),
            "rspp_max": float(np.max(rspp)),
            "max_signed_partition_err": max_part_err,
            "disp_err_M": disp_err_M,
            "disp_err_U": disp_err_U,
            "max_face_indexing_parity_err": max_face_idx_err,
            "checkerboard_zero_resultant_finite": cb_finite,
            "disconnected_single_endpoint_kint_drift_coarse": disc_drift_coarse,
            "disconnected_single_endpoint_kint_drift_adaptive": disc_drift_adapt,
            "adaptive_locked_R0p8_check_interval_Kint_ref": ki_ref_val,
            "adaptive_locked_R0p8_check_interval_Kint_by_ci": ki_ci_vals,
            "adaptive_locked_R0p8_check_interval_max_err": adapt_ci_max_err,
            "c99_guard_b50000_rc": int(rc_b_overflow),
            "c99_guard_nan_r_rc": int(rc_r_nan),
            "c99_guard_group_dim_mismatch_rc": [int(rc_grp_mismatch_fine), int(rc_grp_mismatch_coarse), int(rc_grp_mismatch_adapt)],
            "python_wrapper_noncubic_rejected": py_shape_rejected,
            "python_wrapper_nsteps_int32_overflow_rejected": py_nsteps_overflow_rejected,
            "python_wrapper_group_dim_mismatch_rejected": py_group_mismatch_rejected,
            "adaptive_step_weighted_11step_ff": ff_sw11,
            "adaptive_step_weighted_11step_err": step_weight_err,
            "n_steps_zero_err": zero_step_err,
            "s3_degree_unit_hedgehog": deg_sk_unit,
            "s3_degree_unit_hemisphere": deg_hemi_unit,
            "rk2_u_err": rk2_u_err,
            "rk2_k_err": rk2_k_err,
            "adaptive_rk2_parity_u_err": ad_par_u,
            "adaptive_rk2_parity_k_err": ad_par_k,
        }

        # -------------------------------------------------------------------
        # TEST A: EXTENSIVE-PLUG-IN NO-GO VS. INTENSIVE FORM-INVARIANCE
        # -------------------------------------------------------------------
        print("\n=== TEST A: Extensive-Plug-In No-Go vs. Intensive K_bar Form-Invariance ===", flush=True)
        testA: dict = {"nogo_curves": {}, "homogeneous_trajectories": []}
        K_sweep = [0.01, 0.1, 0.5, 1.0, 2.0, 4.0]
        nogo_monotone_ok = True
        for gname, gid in (("U1", 0), ("SU2", 1)):
            rows = []
            for Kval in K_sweep:
                rg1 = float(R_G_vec(gid, np.array([Kval]))[0])
                row = {"K": Kval, "R_G": rg1, "D_m": {}, "lean_lb": {}}
                prev_D = -1.0
                for bval in (2, 4, 8):
                    m = bval * bval
                    rgm = float(R_G_vec(gid, np.array([m * Kval]))[0])
                    Dm = 1.0 - rgm / (m * rg1)
                    lb = 1.0 - 1.0 / (m * rg1)
                    row["D_m"][str(m)] = Dm
                    row["lean_lb"][str(m)] = lb
                    if not (Dm > 0.0 and Dm > lb and Dm > prev_D):
                        nogo_monotone_ok = False
                    prev_D = Dm
                rows.append(row)
            testA["nogo_curves"][gname] = rows

        # Include L = 8 (b=2,4), L = 16 (b=2,4), L = 32 (b=8)
        max_int_err_A = 0.0
        min_ext_err_A = 1e9
        max_frz_drift_A = 0.0
        for gname, gid, dim in (("U1", 0, 2), ("SU2", 1, 4)):
            K_eq = solve_clr_equilibrium(gid, 6.0, 1.0)
            for L, b in ((8, 2), (8, 4), (16, 2), (16, 4), (32, 8)):
                u0 = np.zeros((L, L, L, dim), dtype=np.float64)
                u0[..., 0] = 1.0
                K0 = np.full((L, L, L, 3), 0.6 * K_eq, dtype=np.float64)
                _, K_fine_live = evolve_fine_py(lib, u0, K0, True, gid, True, 1.0, 6.0, 0.02, 600, freeze_rotors=True)
                _, K_fine_frz = evolve_fine_py(lib, u0, K0, True, gid, False, 1.0, 6.0, 0.02, 600, freeze_rotors=True)
                _, R0, U0, Ki0, Kb0 = extract_block_state(u0, K0, L, b, True)
                _, Kb_int, _ = evolve_coarse_py(lib, U0, Kb0, R0, Ki0, b, True, gid, True, 0, 1.0, 6.0, 0.02, 600)
                _, Kb_ext, _ = evolve_coarse_py(lib, U0, Kb0, R0, Ki0, b, True, gid, True, 2, 1.0, 6.0, 0.02, 600)
                kf_mean = float(np.mean(K_fine_live))
                ki_mean = float(np.mean(Kb_int))
                ke_mean = float(np.mean(Kb_ext))
                err_int = abs(kf_mean - ki_mean)
                err_ext = abs(kf_mean - ke_mean)
                frz_drift = float(np.max(np.abs(K_fine_frz - K0)))
                max_int_err_A = max(max_int_err_A, err_int)
                min_ext_err_A = min(min_ext_err_A, err_ext)
                max_frz_drift_A = max(max_frz_drift_A, frz_drift)
                testA["homogeneous_trajectories"].append({
                    "group": gname, "L": L, "b": b, "m": b * b, "K_eq": K_eq,
                    "K_fine_live": kf_mean, "K_coarse_intensive": ki_mean,
                    "K_coarse_extensive_broken": ke_mean, "err_intensive": err_int,
                    "err_extensive_broken": err_ext, "frozen_drift": frz_drift,
                })

        record_check("TestA_nogo_and_intensive_invariance",
                     nogo_monotone_ok and max_int_err_A < 1e-12 and min_ext_err_A > 1.0 and max_frz_drift_A == 0.0,
                     f"D_m monotone & > Lean LB across L in {{8,16,32}}, b in {{2,4,8}}; "
                     f"max|fine-intensive|={max_int_err_A:.2e}, min|fine-extensive_broken|={min_ext_err_A:.3f}, "
                     f"frozen_drift={max_frz_drift_A:.1e}")
        results["parts"]["testA_extensive_nogo"] = testA

        # -------------------------------------------------------------------
        # TEST B: EXACT 3-TERM RESIDUAL DECOMPOSITION (4 REGIMES, PBC & OBC SEPARATED)
        # -------------------------------------------------------------------
        print("\n=== TEST B: Exact 3-Term Residual Decomposition Across 4 Disorder Regimes ===", flush=True)
        testB_rows = []
        tot_faces_B = 0
        tot_viol_B = 0
        max_id_B = 0.0
        max_ratio_B = 0.0
        sigmas_u1 = [0.045, 0.142, 0.32, 0.46, 0.76, 1.20]
        sigmas_su2 = [0.026, 0.082, 0.185, 0.27, 0.44, 0.72]

        for gname, gid, dim, sig_list in (("U1", 0, 2, sigmas_u1), ("SU2", 1, 4, sigmas_su2)):
            K_eq = solve_clr_equilibrium(gid, 6.0, 1.0)
            for regime in ("thermal_phase", "quenched_bond", "correlated_cK", "boundary_tilt"):
                for bval in (2, 4, 8):
                    L = 16 if bval <= 4 else 32
                    sub_sigs = sig_list if (bval == 4 and regime in ("thermal_phase", "boundary_tilt")) else [sig_list[1], sig_list[3], sig_list[5]]
                    for sig in sub_sigs:
                        for bc_name, pbc_flag in (("PBC", True), ("OBC", False)):
                            agg = []
                            for seed in range(4):
                                rng = np.random.default_rng(10000 + gid * 1000 + bval * 100 + (0 if pbc_flag else 50) + seed + int(sig * 1000))
                                u = make_rotors_from_noise(rng, L, dim, sig)
                                K = np.full((L, L, L, 3), K_eq, dtype=np.float64)
                                if regime == "quenched_bond":
                                    K = np.clip(K_eq * (1.0 + rng.uniform(-0.45, 0.45, size=(L, L, L, 3))), 0.15, 5.0)
                                elif regime == "correlated_cK":
                                    for d_ax in range(3):
                                        unb = np.roll(u, -1, axis=d_ax)
                                        c_loc = np.sum(u * unb, axis=-1)
                                        K[..., d_ax] = np.clip(K_eq * (0.5 + 0.8 * np.maximum(c_loc, 0.0)), 0.15, 5.0)
                                elif regime == "boundary_tilt":
                                    xs = np.arange(L, dtype=np.float64)[:, None, None]
                                    amp = min(0.5 * sig + 0.25, 1.2)
                                    ph = amp * np.sin(2.0 * PI * xs / L)
                                    if dim == 2:
                                        ang = np.arctan2(u[..., 1], u[..., 0]) + ph
                                        u = np.stack([np.cos(ang), np.sin(ang)], axis=-1)
                                    else:
                                        c_p, s_p = np.cos(ph), np.sin(ph)
                                        u0_new = c_p * u[..., 0] - s_p * u[..., 1]
                                        u1_new = s_p * u[..., 0] + c_p * u[..., 1]
                                        u = u.copy()
                                        u[..., 0] = u0_new
                                        u[..., 1] = u1_new
                                    K = np.clip(K_eq * (1.0 + rng.normal(0.0, 0.15, size=(L, L, L, 3))), 0.2, 5.0)

                                rep = audit_all_interfaces_module92(u, K, L, bval, pbc_flag, gid, 1.0, 6.0, r_mode=0)
                                agg.append(rep)
                                tot_faces_B += rep["n_faces"]
                                tot_viol_B += (rep["violations_C"] + rep["violations_J"] +
                                               rep["violations_J_sign"] + rep["violations_A"] + rep["violations_tot"])
                                max_id_B = max(max_id_B, rep["max_identity_err"])
                                max_ratio_B = max(max_ratio_B, rep["max_ratio_C"], rep["max_ratio_J"],
                                                  rep["max_ratio_A"], rep["max_ratio_tot"])

                            testB_rows.append({
                                "group": gname, "regime": regime, "L": L, "b": bval, "bc": bc_name,
                                "n_seeds": 4, "sigma": sig,
                                "mean_1mR": float(np.mean([a["mean_1mR"] for a in agg])),
                                "mean_tau": float(np.mean([a["mean_tau"] for a in agg])),
                                "mean_abs_delta": float(np.mean([a["mean_abs_delta"] for a in agg])),
                                "std_abs_delta": float(np.std([a["mean_abs_delta"] for a in agg])),
                                "mean_bound_tot": float(np.mean([a["mean_bound_tot"] for a in agg])),
                                "mean_abs_C": float(np.mean([a["mean_abs_C"] for a in agg])),
                                "mean_abs_J": float(np.mean([a["mean_abs_J"] for a in agg])),
                                "mean_abs_A": float(np.mean([a["mean_abs_A"] for a in agg])),
                                "max_ratio_tot": float(max(a["max_ratio_tot"] for a in agg)),
                                "violations": int(sum(a["violations_tot"] + a["violations_C"] + a["violations_J"] +
                                                      a["violations_J_sign"] + a["violations_A"] for a in agg)),
                                "per_seed": [
                                    {
                                        "seed": s_i,
                                        "mean_1mR": a["mean_1mR"],
                                        "mean_tau": a["mean_tau"],
                                        "mean_abs_delta": a["mean_abs_delta"],
                                        "mean_bound_tot": a["mean_bound_tot"],
                                        "max_ratio_tot": a["max_ratio_tot"],
                                        "violations": int(a["violations_tot"] + a["violations_C"] + a["violations_J"] +
                                                          a["violations_J_sign"] + a["violations_A"]),
                                    }
                                    for s_i, a in enumerate(agg)
                                ],
                            })

        record_check("TestB_3term_exact_and_zero_violations",
                     tot_viol_B == 0 and max_id_B < 1e-12 and max_ratio_B <= 1.0 + 1e-9,
                     f"{tot_faces_B} live 3D faces audited (U1+SU2, 4 regimes, b=2,4,8, PBC & OBC separated): "
                     f"{tot_viol_B}/{tot_faces_B} bound violations, max_id_err={max_id_B:.2e}, max_ratio={max_ratio_B:.4f}")
        results["parts"]["testB_three_term_residuals"] = {
            "total_faces_audited": tot_faces_B,
            "total_violations": tot_viol_B,
            "max_identity_err": max_id_B,
            "max_bound_ratio": max_ratio_B,
            "rows": testB_rows,
        }

        # -------------------------------------------------------------------
        # TEST C: CLOSED-SHELL SELF-SEVERING VS OPEN-VALENCE + CRITICAL t^{-1/2}
        #         + EXACT LANDAU-GINZBURG COEFFICIENTS + HETEROGENEOUS TRAP
        # -------------------------------------------------------------------
        print("\n=== TEST C: Closed-Shell Severing vs Open-Valence, Criticality & Zero-Mean Trap ===", flush=True)
        testC: dict = {"clamped_sweep": [], "critical_algebraic": {}, "heterogeneous_zero_mean": {}, "free_rotor_competition": []}
        c_ok = True
        for r_val in (6.0, 7.0):
            c_crit = 4.0 / r_val
            c_list = [0.0, 0.25, c_crit - 0.02, c_crit, c_crit + 0.02, 0.90, 1.00]
            for gname, gid, dim in (("U1", 0, 2), ("SU2", 1, 4)):
                for c_val in c_list:
                    theta = math.acos(max(-1.0, min(1.0, c_val)))
                    u_cl = np.zeros((8, 8, 8, dim), dtype=np.float64)
                    u_cl[:4, :, :, 0] = 1.0
                    u_cl[4:, :, :, 0] = math.cos(theta)
                    u_cl[4:, :, :, 1] = math.sin(theta)
                    K0 = np.full((8, 8, 8, 3), 1.5, dtype=np.float64)
                    eta_c = 1.0
                    dt_c = 0.02
                    # Extended horizon for near-critical supercritical c = c_crit + 0.02 (T = 400 -> < 0.2% of K_*)!
                    if c_val == 0.0:
                        steps_c = 1500  # T = 30 -> K_exact ~ 6.8e-5, tight relative check!
                    elif abs(c_val - c_crit) < 0.05 and c_val > c_crit:
                        steps_c = 20000  # T = 400
                    elif abs(c_val - c_crit) < 0.05:
                        steps_c = 4000   # T = 80
                    else:
                        steps_c = 3000   # T = 60
                    T_tot = dt_c * steps_c
                    _, K_live = evolve_fine_py(lib, u_cl, K0, False, gid, True, eta_c, r_val, dt_c, steps_c, freeze_rotors=True)
                    _, K_frz = evolve_fine_py(lib, u_cl, K0, False, gid, False, eta_c, r_val, dt_c, steps_c, freeze_rotors=True)
                    K_int_live = float(np.mean(K_live[3, :, :, 0]))
                    K_int_frz = float(np.mean(K_frz[3, :, :, 0]))
                    K_target = solve_clr_equilibrium(gid, r_val, c_val)
                    gamma_sub = eta_c * (2.0 / r_val - 0.5 * c_val)
                    lean_ub = 1.5 * math.exp(-gamma_sub * T_tot) if c_val < c_crit else None

                    rel_err = None
                    if c_val == 0.0:
                        rel_err = abs(K_int_live - lean_ub) / max(lean_ub, 1e-30)
                        if rel_err > 1e-4:
                            c_ok = False
                    elif c_val < c_crit:
                        if K_int_live > lean_ub * (1.0 + 1e-6) + 1e-12:
                            c_ok = False
                    elif c_val > c_crit:
                        rel_err = abs(K_int_live - K_target) / max(K_target, 1e-12)
                        if rel_err > 0.01:
                            c_ok = False
                    else:
                        # Critical c = 4/r (T = 80): strictly decays algebraically well below K0 = 1.5
                        if not (0.0 < K_int_live < 0.6):
                            c_ok = False
                    if abs(K_int_frz - 1.5) > 1e-12:
                        c_ok = False

                    testC["clamped_sweep"].append({
                        "group": gname, "r": r_val, "c": c_val, "regime": (
                            "subcritical" if c_val < c_crit - 1e-9 else ("critical" if abs(c_val - c_crit) < 1e-9 else "supercritical")
                        ),
                        "T": T_tot, "K_live": K_int_live, "K_frozen": K_int_frz,
                        "K_eq_exact": K_target, "lean_exp_ub": lean_ub, "rel_err": rel_err,
                    })

        # Critical c = 4/r algebraic K ~ t^{-1/2} & exact Landau-Ginzburg 1/K^2 slope (BOTH r = 6 and r = 7!):
        #   R_U1(K) = K/2 - K^3/16 + O(K^5) -> dK/dt = -(eta/(4r)) K^3 -> d(1/K^2)/dt = eta / (2r)
        #   R_SU2(K) = K/2 - K^3/12 + O(K^5) -> dK/dt = -(eta/(3r)) K^3 -> d(1/K^2)/dt = 2*eta / (3r)
        for r_val in (6.0, 7.0):
            for gname, gid, dim in (("U1", 0, 2), ("SU2", 1, 4)):
                eta_cr = 1.0
                c_crit = 4.0 / r_val
                theta = math.acos(c_crit)
                u_cr = np.zeros((8, 8, 8, dim), dtype=np.float64)
                u_cr[:4, :, :, 0] = 1.0
                u_cr[4:, :, :, 0] = math.cos(theta)
                u_cr[4:, :, :, 1] = math.sin(theta)
                K_cr = np.full((8, 8, 8, 3), 1.5, dtype=np.float64)
                ts, ks = [], []
                dt_cr = 0.05
                t_now = 0.0
                for _ in range(60):
                    _, K_cr = evolve_fine_py(lib, u_cr, K_cr, False, gid, True, eta_cr, r_val, dt_cr, 400, freeze_rotors=True)
                    t_now += 400 * dt_cr
                    if t_now >= 400.0:
                        ts.append(t_now)
                        ks.append(float(np.mean(K_cr[3, :, :, 0])))
                ts_arr = np.asarray(ts, dtype=np.float64)
                ks_arr = np.asarray(ks, dtype=np.float64)
                slope = float(np.polyfit(np.log(ts_arr), np.log(ks_arr), 1)[0])
                inv_k2 = 1.0 / (ks_arr ** 2)
                lg_slope, lg_int = np.polyfit(ts_arr, inv_k2, 1)
                pred_inv_k2 = lg_slope * ts_arr + lg_int
                lg_r2 = float(1.0 - np.sum((inv_k2 - pred_inv_k2) ** 2) / np.sum((inv_k2 - np.mean(inv_k2)) ** 2))
                lg_exact = (eta_cr / (2.0 * r_val)) if gid == 0 else (2.0 * eta_cr / (3.0 * r_val))
                lg_rel_err = abs(float(lg_slope) - lg_exact) / lg_exact
                testC["critical_algebraic"][f"{gname}_r{int(r_val)}"] = {
                    "group": gname, "r": r_val,
                    "slope_logK_logt": slope,
                    "lg_invK2_slope": float(lg_slope),
                    "lg_invK2_exact": lg_exact,
                    "lg_invK2_rel_err": lg_rel_err,
                    "lg_r2": lg_r2,
                    "K_final": float(ks_arr[-1]),
                    "T_final": float(ts_arr[-1]),
                }
                if not (-0.52 < slope < -0.46 and lg_r2 > 0.9995 and lg_rel_err < 0.02):
                    c_ok = False

        # Heterogeneous Zero-Mean Interface Falsifier (half c=+1, half c=-1 -> mean c = 0!)
        for gname, gid, dim in (("U1", 0, 2), ("SU2", 1, 4)):
            u_het = np.zeros((8, 8, 8, dim), dtype=np.float64)
            u_het[:4, :, :, 0] = 1.0
            u_het[4:, :4, :, 0] = 1.0
            u_het[4:, 4:, :, 0] = -1.0
            K_het0 = np.full((8, 8, 8, 3), 1.5, dtype=np.float64)
            _, K_het = evolve_fine_py(lib, u_het, K_het0, False, gid, True, 1.0, 6.0, 0.02, 1500, freeze_rotors=True)
            k_pos_ch = float(np.mean(K_het[3, :4, :, 0]))
            k_neg_ch = float(np.mean(K_het[3, 4:, :, 0]))
            k_face_mean = float(np.mean(K_het[3, :, :, 0]))
            k_eq_1 = solve_clr_equilibrium(gid, 6.0, 1.0)
            testC["heterogeneous_zero_mean"][gname] = {
                "mean_c_interface": 0.0,
                "var_c_interface": 1.0,
                "K_pos_channels": k_pos_ch,
                "K_neg_channels": k_neg_ch,
                "K_face_mean_surviving": k_face_mean,
                "K_eq_c1": k_eq_1,
                "mean_only_classification_falsified": bool(k_pos_ch > 0.95 * k_eq_1 and k_neg_ch < 1e-4),
            }

        # Freely evolving rotors: realignment vs. severing competition across eta in {0.1, 1.0, 5.0}
        for gname, gid, dim in (("U1", 0, 2), ("SU2", 1, 4)):
            for eta_f in (0.1, 1.0, 5.0):
                th0 = math.radians(115.0)
                u_fr = np.zeros((8, 8, 8, dim), dtype=np.float64)
                u_fr[:4, :, :, 0] = 1.0
                u_fr[4:, :, :, 0] = math.cos(th0)
                u_fr[4:, :, :, 1] = math.sin(th0)
                K_fr = np.full((8, 8, 8, 3), 1.2, dtype=np.float64)
                K_fr[3, :, :, 0] = 0.6
                # Track trajectory at EVERY step (1200 steps of dt = 0.01 => T = 12.0) for exact K_min & c_min!
                c_min = math.cos(th0)
                k_min = 0.6
                crossed_crit = False
                u_cur, K_cur = u_fr, K_fr
                for _ in range(1200):
                    u_cur, K_cur = evolve_fine_py(lib, u_cur, K_cur, False, gid, True, eta_f, 6.0, 0.01, 1, freeze_rotors=False)
                    c_now = float(np.mean(np.sum(u_cur[3, :, :, :] * u_cur[4, :, :, :], axis=-1)))
                    k_now = float(np.mean(K_cur[3, :, :, 0]))
                    c_min = min(c_min, c_now)
                    k_min = min(k_min, k_now)
                    if c_now > 4.0 / 6.0:
                        crossed_crit = True
                c_end = float(np.mean(np.sum(u_cur[3, :, :, :] * u_cur[4, :, :, :], axis=-1)))
                k_end = float(np.mean(K_cur[3, :, :, 0]))
                testC["free_rotor_competition"].append({
                    "group": gname, "eta": eta_f, "c_init": math.cos(th0),
                    "c_min": c_min, "c_final": c_end, "crossed_c_crit": crossed_crit,
                    "K_init": 0.6, "K_min": k_min, "K_iface_final": k_end,
                    "outcome": "SEVERED" if (not crossed_crit and k_end < 1e-2) else "REALIGNED_AND_BOUND",
                })

        het_ok = all(v["mean_only_classification_falsified"] for v in testC["heterogeneous_zero_mean"].values())
        lg_u1_r6 = testC["critical_algebraic"]["U1_r6"]
        lg_su2_r6 = testC["critical_algebraic"]["SU2_r6"]
        lg_u1_r7 = testC["critical_algebraic"]["U1_r7"]
        lg_su2_r7 = testC["critical_algebraic"]["SU2_r7"]
        record_check("TestC_closed_shell_criticality_and_het_trap", c_ok and het_ok,
                     f"Supercritical c>4/r converged (<1% rel to exact K_*, incl. c_crit+0.02); "
                     f"subcritical c<4/r obeys exact exp(-gamma_sub T) envelope (<1e-4 rel at c=0); "
                     f"critical LG 1/K^2 slopes gated on BOTH r=6 & r=7: "
                     f"r6 U1={lg_u1_r6['lg_invK2_slope']:.5f}/{lg_u1_r6['lg_invK2_exact']:.5f} ({lg_u1_r6['lg_invK2_rel_err']*100:.2f}%), "
                     f"SU2={lg_su2_r6['lg_invK2_slope']:.5f}/{lg_su2_r6['lg_invK2_exact']:.5f} ({lg_su2_r6['lg_invK2_rel_err']*100:.2f}%), "
                     f"r7 U1={lg_u1_r7['lg_invK2_slope']:.5f}/{lg_u1_r7['lg_invK2_exact']:.5f} ({lg_u1_r7['lg_invK2_rel_err']*100:.2f}%), "
                     f"SU2={lg_su2_r7['lg_invK2_slope']:.5f}/{lg_su2_r7['lg_invK2_exact']:.5f} ({lg_su2_r7['lg_invK2_rel_err']*100:.2f}%); "
                     f"het zero-mean trap confirmed")
        results["parts"]["testC_closed_shell"] = testC

        # -------------------------------------------------------------------
        # TEST D1a: EXACT MODULE 92 1D FIXED-ALIGNMENT BASIN-SHADOWING CHECK
        #           (UNFLOORED mu_lo > 0, STRICT Delta < F(K_lo), EVERY-STEP!)
        # TEST D1b: EMPIRICAL 3D RIGID-CLUMP COUPLED HANDOFF (PBC & OBC SEPARATED,
        #           EVOLVING K_int VS FROZEN K_int ABLATION; NO FALSE 1D CLAIMS!)
        # -------------------------------------------------------------------
        print("\n=== TEST D1: Exact Module 92 1D Shadowing + Empirical 3D Rigid-Clump Coupled Handoff ===", flush=True)
        d1a_rows = []
        d1a_all_ok = True
        for gname, gid in (("U1", 0), ("SU2", 1)):
            rg_fn = lib.c_R_U1 if gid == 0 else lib.c_R_SU2
            for r_val in (6.0, 7.0):
                c_open = 0.80
                eta_1d = 1.0
                K_star = solve_clr_equilibrium(gid, r_val, c_open)
                # Choose K_lo strictly inside the contractive lower basin [K_lo, inf) with F'(K_lo) < 0 and F(K_lo) > 0
                K_lo = 0.72 * K_star
                mu_lo = -clr_deriv_at(gid, eta_1d, r_val, c_open, K_lo)  # exact, UNFLOORED!
                F_Klo = eta_1d * (c_open * rg_fn(K_lo) - 2.0 * K_lo / r_val)
                Delta = 0.80 * F_Klo  # strictly enforces Delta < F(K_lo)
                assert mu_lo > 0.0 and F_Klo > 0.0 and Delta < F_Klo
                dt_1d = 0.002
                n_st_1d = 6000  # T = 12.0, checked at EVERY SINGLE STEP!
                for delta_mode in ("oscillatory", "constant_negative"):
                    kf = K_star
                    kc = K_star + 0.40
                    min_kf, min_kc = kf, kc
                    max_excess = -1e9
                    basin_exits = 0
                    def _F_1d(kval: float) -> float:
                        return eta_1d * (c_open * rg_fn(max(kval, 0.0)) - 2.0 * max(kval, 0.0) / r_val)
                    def _del_1d(tval: float) -> float:
                        return (Delta * math.cos(1.7 * tval)) if delta_mode == "oscillatory" else (-Delta)
                    for st in range(n_st_1d):
                        t0_s = st * dt_1d
                        tm_s = (st + 0.5) * dt_1d
                        t1_s = (st + 1) * dt_1d
                        kf_m = kf + 0.5 * dt_1d * (_F_1d(kf) + _del_1d(t0_s))
                        kc_m = kc + 0.5 * dt_1d * _F_1d(kc)
                        kf = kf + dt_1d * (_F_1d(kf_m) + _del_1d(tm_s))
                        kc = kc + dt_1d * _F_1d(kc_m)
                        min_kf = min(min_kf, kf)
                        min_kc = min(min_kc, kc)
                        if kf < K_lo or kc < K_lo:
                            basin_exits += 1
                        ceil_t = math.exp(-mu_lo * t1_s) * 0.40 + (Delta / mu_lo) * (1.0 - math.exp(-mu_lo * t1_s))
                        max_excess = max(max_excess, abs(kf - kc) - ceil_t)
                    row_1d = {
                        "group": gname, "r": r_val, "c_open": c_open, "delta_mode": delta_mode,
                        "K_star": K_star, "K_lo": K_lo, "mu_lo_exact": mu_lo,
                        "F_Klo": F_Klo, "Delta": Delta, "strict_basin_margin": bool(Delta < F_Klo and mu_lo > 0.0),
                        "min_Kf_all_steps": min_kf, "min_Kc_all_steps": min_kc,
                        "basin_exits": basin_exits,
                        "final_abs_err": abs(kf - kc),
                        "final_lean_ceiling": math.exp(-mu_lo * (n_st_1d * dt_1d)) * 0.40 + (Delta / mu_lo) * (1.0 - math.exp(-mu_lo * (n_st_1d * dt_1d))),
                        "max_step_excess_over_lean_ceiling": max_excess,
                        "passed_every_step_zero_slack": bool(basin_exits == 0 and max_excess <= 0.0),
                    }
                    if not row_1d["passed_every_step_zero_slack"]:
                        d1a_all_ok = False
                    d1a_rows.append(row_1d)

        testD1_rows = []
        d1b_empirical_ok = True
        for gname, gid, dim in (("U1", 0, 2), ("SU2", 1, 4)):
            K_eq = solve_clr_equilibrium(gid, 6.0, 1.0)
            for L, b in ((16, 2), (16, 4), (32, 4)):
                Lb = L // b
                for bc_name, pbc_flag in (("PBC", True), ("OBC", False)):
                    n_seeds_d1 = 4  # 4 PBC + 4 OBC = 8 seeds per (group, L, b), reported separately!
                    def _run_d1_seed(seed: int) -> dict:
                        rng = np.random.default_rng(20000 + gid * 500 + L * 10 + b + (0 if pbc_flag else 100) + seed)
                        u0 = np.zeros((L, L, L, dim), dtype=np.float64)
                        K0 = np.full((L, L, L, 3), 5.0 * K_eq, dtype=np.float64)
                        for bx in range(Lb):
                            for by in range(Lb):
                                for bz in range(Lb):
                                    ang_dom = rng.normal(0.0, 0.35, size=(dim,))
                                    base = np.zeros(dim); base[0] = 1.0
                                    base = normalize_rotors(base + ang_dom)
                                    blk_u = make_rotors_from_noise(rng, b, dim, 0.06 if dim == 2 else 0.035, base_vec=base)
                                    u0[bx*b:(bx+1)*b, by*b:(by+1)*b, bz*b:(bz+1)*b, :] = blk_u
                        for d_ax in range(3):
                            idx_face = np.arange(b - 1, L, b)
                            if d_ax == 0:
                                K0[idx_face, :, :, 0] = 0.85 * K_eq
                            elif d_ax == 1:
                                K0[:, idx_face, :, 1] = 0.85 * K_eq
                            else:
                                K0[:, :, idx_face, 2] = 0.85 * K_eq
                        if not pbc_flag:
                            K0[L - 1, :, :, 0] = 0.0; K0[:, L - 1, :, 1] = 0.0; K0[:, :, L - 1, 2] = 0.0

                        _, R0, U0, Ki0, Kb0 = extract_block_state(u0, K0, L, b, pbc_flag)
                        eta_d = 1.0
                        dt_d = 0.008
                        n_st = 1500 if L == 16 else 1250  # total T = 12.0 (L=16), 10.0 (L=32)
                        active_faces = (Kb0 > 0.0)

                        # Fine Living & Fine Frozen
                        uf_L, Kf_L = evolve_fine_py(lib, u0, K0, pbc_flag, gid, True, eta_d, 6.0, dt_d, n_st)
                        _, Rf_L, Uf_L, Kif_L, Kbf_L = extract_block_state(uf_L, Kf_L, L, b, pbc_flag)
                        uf_F, Kf_F = evolve_fine_py(lib, u0, K0, pbc_flag, gid, False, eta_d, 6.0, dt_d, n_st)
                        _, _, Uf_F, _, Kbf_F = extract_block_state(uf_F, Kf_F, L, b, pbc_flag)

                        # Coarse trajectories:
                        # (1) Living Rigid, (2) Living Kirchhoff (EVOLVING K_int — primary!),
                        # (3) Living Kirchhoff (FROZEN K_int — ablation!), (4) Frozen Kirchhoff
                        Uc_L_rig, Kc_L_rig, _ = evolve_coarse_py(lib, U0, Kb0, R0, Ki0, b, pbc_flag, gid, True, 0, eta_d, 6.0, dt_d, n_st, evolve_k_int=False)
                        Uc_L_kir_ev, Kc_L_kir_ev, Kic_L_ev = evolve_coarse_py(lib, U0, Kb0, R0, Ki0, b, pbc_flag, gid, True, 1, eta_d, 6.0, dt_d, n_st, evolve_k_int=True)
                        Uc_L_kir_frzK, Kc_L_kir_frzK, _ = evolve_coarse_py(lib, U0, Kb0, R0, Ki0, b, pbc_flag, gid, True, 1, eta_d, 6.0, dt_d, n_st, evolve_k_int=False)
                        Uc_F_kir, Kc_F_kir, _ = evolve_coarse_py(lib, U0, Kb0, R0, Ki0, b, pbc_flag, gid, False, 1, eta_d, 6.0, dt_d, n_st, evolve_k_int=False)

                        # Perturbed coarse (+0.40 bond mismatch) using PRIMARY evolving K_int (empirical recovery test!)
                        Kb0_pert = Kb0 + 0.40 * active_faces
                        _, Kc_L_pert, _ = evolve_coarse_py(lib, U0, Kb0_pert, R0, Ki0, b, pbc_flag, gid, True, 1, eta_d, 6.0, dt_d, n_st, evolve_k_int=True)
                        _, Kc_F_pert, _ = evolve_coarse_py(lib, U0, Kb0_pert, R0, Ki0, b, pbc_flag, gid, False, 1, eta_d, 6.0, dt_d, n_st, evolve_k_int=False)

                        rms_L_rig, _ = block_geodesic_errors(Uf_L, Uc_L_rig)
                        rms_L_kir_ev, _ = block_geodesic_errors(Uf_L, Uc_L_kir_ev)
                        rms_L_kir_frzK, _ = block_geodesic_errors(Uf_L, Uc_L_kir_frzK)
                        rms_F_kir, _ = block_geodesic_errors(Uf_F, Uc_F_kir)

                        # Three cleanly separated empirical bond errors:
                        k_err_unpert = float(np.sqrt(np.mean((Kbf_L[active_faces] - Kc_L_kir_ev[active_faces])**2)))
                        k_err_pure_pert = float(np.sqrt(np.mean((Kc_L_pert[active_faces] - Kc_L_kir_ev[active_faces])**2)))
                        k_err_pure_pert_max = float(np.max(np.abs(Kc_L_pert[active_faces] - Kc_L_kir_ev[active_faces])))
                        k_err_coupled_pert = float(np.sqrt(np.mean((Kbf_L[active_faces] - Kc_L_pert[active_faces])**2)))
                        k_err_coupled_pert_max = float(np.max(np.abs(Kbf_L[active_faces] - Kc_L_pert[active_faces])))
                        k_err_F_pert = float(np.sqrt(np.mean((Kbf_F[active_faces] - Kc_F_pert[active_faces])**2)))

                        return {
                            "seed": seed,
                            "rms_L_rig": rms_L_rig,
                            "rms_L_kir_evolving_Kint": rms_L_kir_ev,
                            "rms_L_kir_frozen_Kint_ablation": rms_L_kir_frzK,
                            "rms_F_kir": rms_F_kir,
                            "k_int_fine_final": float(np.mean(Kif_L)),
                            "k_int_coarse_evolved_final": float(np.mean(Kic_L_ev)),
                            "k_err_unpert_rms": k_err_unpert,
                            "k_err_pure_pert_rms": k_err_pure_pert,
                            "k_err_pure_pert_max": k_err_pure_pert_max,
                            "k_err_coupled_pert_rms": k_err_coupled_pert,
                            "k_err_coupled_pert_max": k_err_coupled_pert_max,
                            "k_err_F_pert_rms": k_err_F_pert,
                            "r_drift_L": float(np.mean(np.abs(Rf_L - R0))),
                        }

                    with ThreadPoolExecutor(max_workers=4) as pool:
                        seed_metrics = list(pool.map(_run_d1_seed, range(n_seeds_d1)))

                    T_d_val = 0.008 * (1500 if L == 16 else 1250)
                    pure_ratio = float(np.mean([m["k_err_F_pert_rms"] for m in seed_metrics]) /
                                       max(np.mean([m["k_err_pure_pert_rms"] for m in seed_metrics]), 1e-12))
                    coupled_ratio = float(np.mean([m["k_err_F_pert_rms"] for m in seed_metrics]) /
                                          max(np.mean([m["k_err_coupled_pert_rms"] for m in seed_metrics]), 1e-12))
                    worst_seed_rms = float(max(m["rms_L_kir_evolving_Kint"] for m in seed_metrics))
                    if not (worst_seed_rms < 0.05 and pure_ratio > 5.0 and coupled_ratio > 5.0):
                        d1b_empirical_ok = False

                    row_d1 = {
                        "group": gname, "L": L, "b": b, "bc": bc_name, "n_seeds": n_seeds_d1, "T": T_d_val,
                        "K_int_over_K_ext_init": 5.0 / 0.85,
                        "rotor_rms_live_kirchhoff_evolving_Kint": float(np.mean([m["rms_L_kir_evolving_Kint"] for m in seed_metrics])),
                        "rotor_rms_live_kirchhoff_evolving_Kint_std": float(np.std([m["rms_L_kir_evolving_Kint"] for m in seed_metrics])),
                        "rotor_rms_live_kirchhoff_evolving_Kint_max_seed": worst_seed_rms,
                        "rotor_rms_live_kirchhoff_frozen_Kint_ablation": float(np.mean([m["rms_L_kir_frozen_Kint_ablation"] for m in seed_metrics])),
                        "rotor_rms_live_rigid": float(np.mean([m["rms_L_rig"] for m in seed_metrics])),
                        "rotor_rms_frozen_kirchhoff": float(np.mean([m["rms_F_kir"] for m in seed_metrics])),
                        "K_int_fine_final_mean": float(np.mean([m["k_int_fine_final"] for m in seed_metrics])),
                        "K_int_coarse_evolved_final_mean": float(np.mean([m["k_int_coarse_evolved_final"] for m in seed_metrics])),
                        "K_rms_live_zero_fudge": float(np.mean([m["k_err_unpert_rms"] for m in seed_metrics])),
                        "K_rms_pure_pert_recovery": float(np.mean([m["k_err_pure_pert_rms"] for m in seed_metrics])),
                        "K_max_pure_pert_recovery": float(max(m["k_err_pure_pert_max"] for m in seed_metrics)),
                        "K_rms_live_after_0p40_pert": float(np.mean([m["k_err_coupled_pert_rms"] for m in seed_metrics])),
                        "K_max_live_after_0p40_pert": float(max(m["k_err_coupled_pert_max"] for m in seed_metrics)),
                        "K_rms_frozen_after_0p40_pert": float(np.mean([m["k_err_F_pert_rms"] for m in seed_metrics])),
                        "pure_pert_contraction_vs_frozen": pure_ratio,
                        "coupled_pert_contraction_vs_frozen": coupled_ratio,
                        "mean_R_drift_live": float(np.mean([m["r_drift_L"] for m in seed_metrics])),
                        "per_seed": seed_metrics,
                    }
                    testD1_rows.append(row_d1)
                    print(f"  D1b {gname} L={L:2d} b={b} {bc_name}: rotor_RMS(Ev-Kir)={row_d1['rotor_rms_live_kirchhoff_evolving_Kint']:.4f} "
                          f"(max_seed={worst_seed_rms:.4f}, FrzKi={row_d1['rotor_rms_live_kirchhoff_frozen_Kint_ablation']:.4f}) | "
                          f"K_int(fine/coarse)={row_d1['K_int_fine_final_mean']:.2f}/{row_d1['K_int_coarse_evolved_final_mean']:.2f} | "
                          f"+0.40 pure={row_d1['K_rms_pure_pert_recovery']:.4f} ({pure_ratio:.1f}x), "
                          f"coupled={row_d1['K_rms_live_after_0p40_pert']:.4f} ({coupled_ratio:.1f}x vs Frz)", flush=True)

        min_heal = min(r["coupled_pert_contraction_vs_frozen"] for r in testD1_rows)
        max_heal = max(r["coupled_pert_contraction_vs_frozen"] for r in testD1_rows)
        max_rot_ev_mean = max(r["rotor_rms_live_kirchhoff_evolving_Kint"] for r in testD1_rows)
        max_rot_ev_seed = max(r["rotor_rms_live_kirchhoff_evolving_Kint_max_seed"] for r in testD1_rows)
        max_1d_excess = max(r["max_step_excess_over_lean_ceiling"] for r in d1a_rows)
        record_check("TestD1_lean_1d_shadowing_and_empirical_3d_handoff",
                     d1a_all_ok and d1b_empirical_ok,
                     f"D1a exact Lean 1D shadowing (8/8 U1+SU2 r=6,7, every step, zero slack): "
                     f"0 basin exits, max_excess={max_1d_excess:.2e}; "
                     f"D1b empirical 3D coupled handoff (PBC & OBC separated): max mean rotor RMS={max_rot_ev_mean:.4f} rad "
                     f"(worst seed={max_rot_ev_seed:.4f} rad), Living self-healing vs Frozen = {min_heal:.2f}x..{max_heal:.2f}x")

        # -------------------------------------------------------------------
        # TEST D2 / F1: SMOOTH LONG-WAVELENGTH MODE FALSIFIER + KIRCHHOFF RESCUE
        # -------------------------------------------------------------------
        print("\n=== TEST D2/F1: Smooth Continuum Wave Falsifier & Exact Discrete Kirchhoff Dispersion ===", flush=True)
        testD2_rows = []
        rigid_fails_as_predicted = True
        kirchhoff_matches_discrete_law = True
        max_kir_rel_err = 0.0
        for gname, gid, dim in (("U1", 0, 2), ("SU2", 1, 4)):
            K_eq = solve_clr_equilibrium(gid, 6.0, 1.0)
            L = 32
            k_wave = 2.0 * PI / L
            lam_analytic = 4.0 * K_eq * (math.sin(0.5 * k_wave) ** 2)
            xs = np.arange(L, dtype=np.float64)[:, None, None]
            amp0 = 0.12
            ph0 = amp0 * np.cos(k_wave * (xs + 0.5))
            u0 = np.zeros((L, L, L, dim), dtype=np.float64)
            u0[..., 0] = np.cos(ph0)
            u0[..., 1] = np.sin(ph0)
            K0 = np.full((L, L, L, 3), K_eq, dtype=np.float64)
            T_wave = 1.0 / (2.0 * lam_analytic)
            dt_w = 0.02
            n_w = int(round(T_wave / dt_w))
            T_eff = dt_w * n_w

            uf_w, _ = evolve_fine_py(lib, u0, K0, True, gid, True, 0.5, 6.0, dt_w, n_w)
            ang_f0 = np.arctan2(u0[:, 0, 0, 1], u0[:, 0, 0, 0])
            ang_fT = np.arctan2(uf_w[:, 0, 0, 1], uf_w[:, 0, 0, 0])
            c_cos = np.cos(k_wave * (np.arange(L) + 0.5))
            a_f0 = float(np.dot(ang_f0, c_cos) / np.dot(c_cos, c_cos))
            a_fT = float(np.dot(ang_fT, c_cos) / np.dot(c_cos, c_cos))
            lam_fine_meas = -math.log(a_fT / a_f0) / T_eff

            for bval in (2, 4, 8):
                Lb = L // bval
                _, R0, U0, Ki0, Kb0 = extract_block_state(u0, K0, L, bval, True)
                Uc_rig, _, _ = evolve_coarse_py(lib, U0, Kb0, R0, Ki0, bval, True, gid, True, 0, 0.5, 6.0, dt_w, n_w, evolve_k_int=False)
                Uc_kir, _, _ = evolve_coarse_py(lib, U0, Kb0, R0, Ki0, bval, True, gid, True, 1, 0.5, 6.0, dt_w, n_w, evolve_k_int=True)

                c_cos_b = np.cos(k_wave * ((np.arange(Lb) + 0.5) * bval))
                a_c0 = float(np.dot(np.arctan2(U0[:, 0, 0, 1], U0[:, 0, 0, 0]), c_cos_b) / np.dot(c_cos_b, c_cos_b))
                a_rig = float(np.dot(np.arctan2(Uc_rig[:, 0, 0, 1], Uc_rig[:, 0, 0, 0]), c_cos_b) / np.dot(c_cos_b, c_cos_b))
                a_kir = float(np.dot(np.arctan2(Uc_kir[:, 0, 0, 1], Uc_kir[:, 0, 0, 0]), c_cos_b) / np.dot(c_cos_b, c_cos_b))

                lam_rig = -math.log(max(a_rig / a_c0, 1e-12)) / T_eff
                lam_kir = -math.log(max(a_kir / a_c0, 1e-12)) / T_eff
                ratio_rig = lam_rig / lam_fine_meas
                ratio_kir = lam_kir / lam_fine_meas
                # Exact discrete block dispersion factor S_b(k) = [sin(bk/2) / (b sin(k/2))]^2
                S_b = (math.sin(0.5 * bval * k_wave) / (bval * math.sin(0.5 * k_wave))) ** 2
                rel_err_rig = abs(ratio_rig - bval * S_b) / (bval * S_b)
                rel_err_kir = abs(ratio_kir - S_b) / S_b
                max_kir_rel_err = max(max_kir_rel_err, rel_err_kir)

                if rel_err_rig > 0.02:
                    rigid_fails_as_predicted = False
                if rel_err_kir > 0.01:
                    kirchhoff_matches_discrete_law = False

                row_d2 = {
                    "group": gname, "L": L, "b": bval, "mean_R0": float(np.mean(R0)),
                    "lam_fine_analytic": lam_analytic, "lam_fine_meas": lam_fine_meas,
                    "lam_rigid": lam_rig, "lam_kirchhoff": lam_kir,
                    "ratio_rigid_over_fine": ratio_rig,
                    "ratio_kirchhoff_over_fine": ratio_kir,
                    "exact_discrete_Sb_factor": S_b,
                    "expected_rigid_b_Sb": bval * S_b,
                    "rel_err_rigid_vs_bSb": rel_err_rig,
                    "rel_err_kirchhoff_vs_Sb": rel_err_kir,
                    "finite_res_attenuation_pct": (1.0 - ratio_kir) * 100.0,
                }
                testD2_rows.append(row_d2)
                print(f"  D2 {gname} L=32 b={bval} (R_0={np.mean(R0):.4f}): "
                      f"Rigid/fine={ratio_rig:.4f} vs b*S_b={bval*S_b:.4f} (overshoot!) | "
                      f"Kirchhoff/fine={ratio_kir:.4f} vs S_b={S_b:.4f} (rel err={rel_err_kir*100:.2f}%, "
                      f"discrete atten={row_d2['finite_res_attenuation_pct']:.1f}%)", flush=True)

        atten_b8 = max(r["finite_res_attenuation_pct"] for r in testD2_rows if r["b"] == 8)
        record_check("TestD2_smooth_mode_falsifier_and_kirchhoff_discrete_law",
                     rigid_fails_as_predicted and kirchhoff_matches_discrete_law,
                     f"Rigid 1/b matches b*S_b(k) overshoot (1.98x, 3.81x, 6.49x at R>0.99); "
                     f"evolving-K_int Kirchhoff removes b*x overshoot and matches exact discrete S_b(k) "
                     f"to max rel err {max_kir_rel_err*100:.2f}% (<1% gate; honest {atten_b8:.1f}% finite-res dispersion attenuation at b=8)")
        results["parts"]["testD_overlap_handoff"] = {
            "D1a_lean_mod92_1d_basin_shadowing": d1a_rows,
            "D1b_empirical_3d_rigid_clumps": testD1_rows,
            "D1_scope_note": (
                "D1a verifies Lean Module 92's 1D fixed-alignment basin-retaining shadowing theorem "
                "at every timestep with unfloored mu_lo > 0 and strict Delta < F(K_lo). D1b reports "
                "empirical coupled 3D rigid-clump handoff and Living self-healing recovery without "
                "claiming 1D Lean certification on coupled 3D Kirchhoff dynamics."
            ),
            "D2_smooth_wave_kirchhoff": testD2_rows,
        }

        # -------------------------------------------------------------------
        # TEST E1: FINITE-VOLUME SCALING (4 SEEDS, BULK VS BOUNDARY STRATIFIED)
        #          & DEGREE-DEPENDENT OBC COORDINATION r_ij AUDIT
        # -------------------------------------------------------------------
        print("\n=== TEST E1: Finite-Volume Scaling (4 Seeds, Bulk vs Boundary) & Degree-Dependent OBC ===", flush=True)
        testE1_fss = []
        for gname, gid, dim in (("U1", 0, 2), ("SU2", 1, 4)):
            K_eq = solve_clr_equilibrium(gid, 6.0, 1.0)
            for L in (8, 16, 32):
                for bval in (2, 4, 8):
                    for bc_name, pbc_flag in (("PBC", True), ("OBC", False)):
                        if L // bval < 2:
                            testE1_fss.append({
                                "group": gname, "L": L, "b": bval, "bc": bc_name,
                                "applicable": False, "reason": "L == b (single block)",
                            })
                            continue
                        reps = []
                        for seed in range(4):
                            rng = np.random.default_rng(30000 + gid * 1000 + L * 10 + bval + (0 if pbc_flag else 50) + seed)
                            u_fss = make_rotors_from_noise(rng, L, dim, 0.20 if dim == 2 else 0.11)
                            K_fss = np.clip(K_eq * (1.0 + rng.normal(0.0, 0.12, size=(L, L, L, 3))), 0.2, 5.0)
                            if not pbc_flag:
                                K_fss[L-1,:,:,0] = 0.0; K_fss[:,L-1,:,1] = 0.0; K_fss[:,:,L-1,2] = 0.0
                            u_fss, K_fss = evolve_fine_py(lib, u_fss, K_fss, pbc_flag, gid, True, 0.8, 6.0, 0.01, 40)
                            reps.append(audit_all_interfaces_module92(u_fss, K_fss, L, bval, pbc_flag, gid, 0.8, 6.0, r_mode=0))
                        bulk_vals = [r["mean_abs_delta_bulk"] for r in reps if r["mean_abs_delta_bulk"] is not None]
                        bdry_vals = [r["mean_abs_delta_boundary"] for r in reps if r["mean_abs_delta_boundary"] is not None]
                        testE1_fss.append({
                            "group": gname, "L": L, "b": bval, "bc": bc_name, "n_seeds": 4,
                            "applicable": True,
                            "n_faces_per_seed": reps[0]["n_faces"],
                            "n_bulk_faces": reps[0]["n_bulk_faces"],
                            "n_boundary_faces": reps[0]["n_boundary_faces"],
                            "mean_1mR": float(np.mean([r["mean_1mR"] for r in reps])),
                            "mean_abs_delta": float(np.mean([r["mean_abs_delta"] for r in reps])),
                            "std_abs_delta": float(np.std([r["mean_abs_delta"] for r in reps])),
                            "mean_abs_delta_bulk": float(np.mean(bulk_vals)) if bulk_vals else None,
                            "mean_abs_delta_boundary": float(np.mean(bdry_vals)) if bdry_vals else None,
                            "mean_bound_tot": float(np.mean([r["mean_bound_tot"] for r in reps])),
                            "violations": int(sum(r["violations_tot"] + r["violations_C"] + r["violations_J"] +
                                                  r["violations_A"] for r in reps)),
                            "per_seed": [
                                {
                                    "seed": s_i,
                                    "mean_1mR": r["mean_1mR"],
                                    "mean_abs_delta": r["mean_abs_delta"],
                                    "mean_abs_delta_bulk": r["mean_abs_delta_bulk"],
                                    "mean_abs_delta_boundary": r["mean_abs_delta_boundary"],
                                    "mean_bound_tot": r["mean_bound_tot"],
                                    "violations": int(r["violations_tot"] + r["violations_C"] + r["violations_J"] + r["violations_A"]),
                                }
                                for s_i, r in enumerate(reps)
                            ],
                        })

        deg_obc_res = {}
        deg_obc_ok = True
        for gname, gid, dim in (("U1", 0, 2), ("SU2", 1, 4)):
            L_d = 16
            u_d = np.zeros((L_d, L_d, L_d, dim), dtype=np.float64)
            u_d[..., 0] = 1.0
            K_d0 = np.full((L_d, L_d, L_d, 3), 1.5, dtype=np.float64)
            K_d0[L_d-1,:,:,0] = 0.0; K_d0[:,L_d-1,:,1] = 0.0; K_d0[:,:,L_d-1,2] = 0.0
            _, K_d_live = evolve_fine_py(lib, u_d, K_d0, False, gid, True, 1.0, 6.0, 0.02, 2500, r_mode=1, freeze_rotors=True)
            rep_dr = audit_all_interfaces_module92(u_d, K_d_live, L_d, 4, False, gid, 1.0, 6.0, r_mode=1)
            k_bulk = float(K_d_live[L_d//2, L_d//2, L_d//2, 0])
            k_face = float(K_d_live[L_d//2, 0, L_d//2, 0])
            k_edge = float(K_d_live[L_d//2, 0, 0, 0])
            k_corner = float(K_d_live[0, 0, 0, 0])
            lean_corner_ub = 1.5 * math.exp(-50.0 / 12.0)
            keq6 = solve_clr_equilibrium(gid, 6.0, 1.0)
            keq5 = solve_clr_equilibrium(gid, 5.0, 1.0)
            if not (abs(k_bulk - keq6) < 2e-3 and abs(k_face - keq5) < 5e-3 and
                    k_corner < lean_corner_ub and k_corner < 0.02 and
                    0.20 < k_edge < 0.45 and (k_edge / max(k_corner, 1e-12)) > 15.0 and
                    rep_dr["max_identity_err"] < 1e-12):
                deg_obc_ok = False
            deg_obc_res[gname] = {
                "T": 50.0,
                "K_bulk_z6": k_bulk, "K_eq_6": keq6,
                "K_face_z5": k_face, "K_eq_5": keq5,
                "K_edge_z4_critical": k_edge,
                "K_corner_z3_z4_severed": k_corner,
                "lean_corner_exp_ub": lean_corner_ub,
                "delta_r_mean_abs": rep_dr["mean_abs_dr"],
                "max_4term_identity_err": rep_dr["max_identity_err"],
            }
        fss_viol = sum(r.get("violations", 0) for r in testE1_fss if r["applicable"])
        record_check("TestE1_fss_and_degree_dependent_obc",
                     fss_viol == 0 and deg_obc_ok,
                     f"L=8->16->32 FSS (4 seeds, bulk/bdry stratified): {fss_viol} violations; "
                     f"deg-OBC U1: bulk={deg_obc_res['U1']['K_bulk_z6']:.3f}, face={deg_obc_res['U1']['K_face_z5']:.3f}, "
                     f"edge={deg_obc_res['U1']['K_edge_z4_critical']:.3f}, corner={deg_obc_res['U1']['K_corner_z3_z4_severed']:.4f}, "
                     f"4-term id_err={deg_obc_res['U1']['max_4term_identity_err']:.2e}")

        # -------------------------------------------------------------------
        # TEST E2 / F2: TOPOLOGICAL DEFECT BREAKDOWN & ADAPTIVE RESOLUTION SWEEP
        #               (U(1) VORTEX PAIR & SU(2) PERIODIC SKYRMION WITH EXACT
        #                INTEGER GEODESIC S^3 DEGREE; 3 RANDOMIZED TIMING REPS;
        #                PER-OPERATING-POINT GATES WITH ZERO CONFLATION!)
        # -------------------------------------------------------------------
        print("\n=== TEST E2/F2: 3D Topological Defects & Adaptive Resolution (Matched RK2, 3 Interleaved Timing Reps) ===", flush=True)
        rng_time = np.random.default_rng(9299)
        testE2 = {"U1_vortex_pair": [], "SU2_skyrmion_s3": []}

        # 1) U(1) Vortex-Antivortex dipole line pair on L = 32, b = 4 (PBC)
        L_def, b_def = 32, 4
        K_eq_u1 = solve_clr_equilibrium(0, 6.0, 1.0)
        xs = np.arange(L_def, dtype=np.float64)[:, None, None]
        ys = np.arange(L_def, dtype=np.float64)[None, :, None]
        th_va = (np.arctan2(ys - 15.5, xs - 13.5) - np.arctan2(ys - 15.5, xs - 18.5))
        th_va = np.broadcast_to(th_va, (L_def, L_def, L_def))
        u_va0 = np.ascontiguousarray(np.stack([np.cos(th_va), np.sin(th_va)], axis=-1), dtype=np.float64)
        K_va0 = np.full((L_def, L_def, L_def, 3), K_eq_u1, dtype=np.float64)
        u_va0, K_va0 = evolve_fine_py(lib, u_va0, K_va0, True, 0, True, 1.0, 6.0, 0.01, 20)
        w_init_p, w_init_m = u1_vortex_antivortex_winding(u_va0)

        # Configs for U(1): fine ref, uniform coarse, R-only, R+tau (including partial-refinement thresholds!)
        u1_configs = [("fine_ref", None, False), ("uniform_coarse_b4", None, False)]
        for eps_a in (0.01, 0.025, 0.05, 0.10):
            u1_configs.append(("adaptive_R_only", eps_a, False))
        for eps_a in (0.05, 0.10, 0.20, 0.35):
            u1_configs.append(("adaptive_R_plus_tau", eps_a, True))

        _, Rva0, Uva0, Kiva0, Kbva0 = extract_block_state(u_va0, K_va0, L_def, b_def, True)
        u_va_coarse_t0 = np.repeat(np.repeat(np.repeat(Uva0, b_def, axis=0), b_def, axis=1), b_def, axis=2)
        w_coarse_t0_p, w_coarse_t0_m = u1_vortex_antivortex_winding(u_va_coarse_t0)
        u1_times: dict[tuple, list[float]] = {cfg: [] for cfg in u1_configs}
        u1_outputs: dict[tuple, tuple] = {}
        for rep_idx in range(3):
            order = list(rng_time.permutation(len(u1_configs)))
            for idx_c in order:
                cfg = u1_configs[idx_c]
                mode_name, eps_a, tilt_flag = cfg
                t0 = time.perf_counter()
                if mode_name == "fine_ref":
                    u_out, _ = evolve_fine_py(lib, u_va0, K_va0, True, 0, True, 1.0, 6.0, 0.008, 120)
                    ff_out = 1.0
                elif mode_name == "uniform_coarse_b4":
                    U_c, _, _ = evolve_coarse_py(lib, Uva0, Kbva0, Rva0, Kiva0, b_def, True, 0, True, 1, 1.0, 6.0, 0.008, 120, evolve_k_int=True)
                    u_out = np.repeat(np.repeat(np.repeat(U_c, b_def, axis=0), b_def, axis=1), b_def, axis=2)
                    ff_out = 0.0
                else:
                    u_out, _, _, ff_out = evolve_adaptive_py(
                        lib, u_va0, K_va0, b_def, True, 0, True, 1.0, 6.0, 0.008, 120,
                        eps_adapt=eps_a, check_interval=15, use_tilt_trigger=tilt_flag
                    )
                u1_times[cfg].append(time.perf_counter() - t0)
                if rep_idx == 0:
                    u1_outputs[cfg] = (u_out, ff_out)

        u_va_fine, _ = u1_outputs[("fine_ref", None, False)]
        w_fine_p, w_fine_m = u1_vortex_antivortex_winding(u_va_fine)
        t_fine_u1 = float(np.median(u1_times[("fine_ref", None, False)]))

        for cfg in u1_configs:
            mode_name, eps_a, _ = cfg
            if mode_name == "fine_ref":
                continue
            u_out, ff_out = u1_outputs[cfg]
            t_med = float(np.median(u1_times[cfg]))
            rms_ad, max_ad = block_geodesic_errors(u_va_fine, u_out)
            wp, wm = u1_vortex_antivortex_winding(u_out)
            row = {
                "mode": mode_name, "eps_adapt": eps_a,
                "fine_frac": ff_out, "rotor_rms_site": rms_ad, "rotor_max_site": max_ad,
                "winding_plus": wp, "winding_minus": wm,
                "ref_winding_plus": w_fine_p, "ref_winding_minus": w_fine_m,
                "winding_preserved": bool(wp == w_fine_p and wm == w_fine_m and w_fine_p > 0 and w_fine_m > 0),
                "wall_s_median": t_med, "wall_s_reps": u1_times[cfg],
                "speedup_vs_fine": t_fine_u1 / max(t_med, 1e-6),
            }
            testE2["U1_vortex_pair"].append(row)
            print(f"  E2 U(1) ({mode_name:19s}) eps={str(eps_a):>5s}: ff={ff_out:.3f}, RMS={rms_ad:.4f}, "
                  f"W=(+{wp},-{wm}) [ref=(+{w_fine_p},-{w_fine_m})], speedup={row['speedup_vs_fine']:.2f}x", flush=True)

        # 2) SU(2) 3D Periodic Skyrmion (exact integer geodesic S^3 degree B = +1 / -1) on L = 24, b = 4, PBC!
        L_sk, b_sk = 24, 4
        K_eq_su2 = solve_clr_equilibrium(1, 6.0, 1.0)
        u_sk0 = make_periodic_skyrmion_hedgehog(L_sk, 4.2)
        K_sk0 = np.full((L_sk, L_sk, L_sk, 3), K_eq_su2, dtype=np.float64)
        deg_sk_init = su2_geodesic_s3_degree(u_sk0, pbc=True)

        # Evolve over T = 0.24 (30 RK2 steps at dt = 0.008) — inside the pre-Derrick-collapse window
        # where fine reference retains EXACT integer S^3 degree |B_fine| = 1.000 & min(q0) < -0.90!
        n_sk_steps = 30
        sk_configs = [("fine_ref", None, False), ("uniform_coarse_b4", None, False)]
        for eps_a in (0.01, 0.025, 0.05, 0.10):
            sk_configs.append(("adaptive_R_only", eps_a, False))
        for eps_a in (0.05, 0.10, 0.20, 0.35):
            sk_configs.append(("adaptive_R_plus_tau", eps_a, True))

        _, Rsk0, Usk0, Kisk0, Kbsk0 = extract_block_state(u_sk0, K_sk0, L_sk, b_sk, True)
        u_sk_coarse_t0 = np.repeat(np.repeat(np.repeat(Usk0, b_sk, axis=0), b_sk, axis=1), b_sk, axis=2)
        deg_sk_coarse_t0 = su2_geodesic_s3_degree(u_sk_coarse_t0, pbc=True)
        sk_times: dict[tuple, list[float]] = {cfg: [] for cfg in sk_configs}
        sk_outputs: dict[tuple, tuple] = {}
        for rep_idx in range(3):
            order = list(rng_time.permutation(len(sk_configs)))
            for idx_c in order:
                cfg = sk_configs[idx_c]
                mode_name, eps_a, tilt_flag = cfg
                t0 = time.perf_counter()
                if mode_name == "fine_ref":
                    u_out, _ = evolve_fine_py(lib, u_sk0, K_sk0, True, 1, True, 1.0, 6.0, 0.008, n_sk_steps)
                    ff_out = 1.0
                elif mode_name == "uniform_coarse_b4":
                    U_c, _, _ = evolve_coarse_py(lib, Usk0, Kbsk0, Rsk0, Kisk0, b_sk, True, 1, True, 1, 1.0, 6.0, 0.008, n_sk_steps, evolve_k_int=True)
                    u_out = np.repeat(np.repeat(np.repeat(U_c, b_sk, axis=0), b_sk, axis=1), b_sk, axis=2)
                    ff_out = 0.0
                else:
                    u_out, _, _, ff_out = evolve_adaptive_py(
                        lib, u_sk0, K_sk0, b_sk, True, 1, True, 1.0, 6.0, 0.008, n_sk_steps,
                        eps_adapt=eps_a, check_interval=10, use_tilt_trigger=tilt_flag
                    )
                sk_times[cfg].append(time.perf_counter() - t0)
                if rep_idx == 0:
                    sk_outputs[cfg] = (u_out, ff_out)

        u_sk_fine, _ = sk_outputs[("fine_ref", None, False)]
        deg_sk_fine = su2_geodesic_s3_degree(u_sk_fine, pbc=True)
        t_fine_sk = float(np.median(sk_times[("fine_ref", None, False)]))

        for cfg in sk_configs:
            mode_name, eps_a, _ = cfg
            if mode_name == "fine_ref":
                continue
            u_out, ff_out = sk_outputs[cfg]
            t_med = float(np.median(sk_times[cfg]))
            rms_ad, max_ad = block_geodesic_errors(u_sk_fine, u_out)
            deg_ad = su2_geodesic_s3_degree(u_out, pbc=True)
            row = {
                "mode": mode_name, "eps_adapt": eps_a,
                "fine_frac": ff_out, "rotor_rms_site": rms_ad, "rotor_max_site": max_ad,
                "B_geodesic": deg_ad["B_keast11"], "B_int": deg_ad["B_int"],
                "B_bh_3points": deg_ad["B_bh_3points"],
                "all_basepoints_agree": deg_ad["all_basepoints_agree"],
                "min_q0": deg_ad["min_q0"],
                "ref_B_geodesic": deg_sk_fine["B_keast11"], "ref_B_int": deg_sk_fine["B_int"],
                "ref_min_q0": deg_sk_fine["min_q0"],
                "degree_preserved": bool(deg_ad["B_int"] == deg_sk_fine["B_int"] and
                                         deg_ad["all_basepoints_agree"] and
                                         abs(deg_ad["B_keast11"] - deg_sk_fine["B_keast11"]) < 0.02 and
                                         deg_ad["min_q0"] < -0.5),
                "wall_s_median": t_med, "wall_s_reps": sk_times[cfg],
                "speedup_vs_fine": t_fine_sk / max(t_med, 1e-6),
            }
            testE2["SU2_skyrmion_s3"].append(row)
            print(f"  E2 SU(2) ({mode_name:19s}) eps={str(eps_a):>5s}: ff={ff_out:.3f}, RMS={rms_ad:.4f}, "
                  f"B_S3={deg_ad['B_geodesic']:.4f} (int={deg_ad['B_int']}, min_q0={deg_ad['min_q0']:.3f}) "
                  f"[ref={deg_sk_fine['B_geodesic']:.4f}], speedup={row['speedup_vs_fine']:.2f}x", flush=True)

        # Strict per-operating-point acceptance gates (NO cross-operating-point conflation!):
        u1_uc = [r for r in testE2["U1_vortex_pair"] if r["mode"] == "uniform_coarse_b4"][0]
        sk_uc = [r for r in testE2["SU2_skyrmion_s3"] if r["mode"] == "uniform_coarse_b4"][0]
        u1_fast_pts = [r for r in testE2["U1_vortex_pair"]
                       if r["mode"] != "uniform_coarse_b4" and r["winding_preserved"]
                       and r["fine_frac"] < 0.30 and r["speedup_vs_fine"] >= 2.5
                       and r["rotor_rms_site"] < 0.5 * u1_uc["rotor_rms_site"]]
        u1_acc_pts = [r for r in testE2["U1_vortex_pair"]
                      if r["mode"] == "adaptive_R_plus_tau" and r["winding_preserved"]
                      and r["fine_frac"] < 0.80 and r["speedup_vs_fine"] >= 1.2
                      and r["rotor_rms_site"] < 0.25 * u1_uc["rotor_rms_site"]]
        sk_fast_pts = [r for r in testE2["SU2_skyrmion_s3"]
                       if r["mode"] != "uniform_coarse_b4" and r["degree_preserved"]
                       and r["fine_frac"] < 0.35 and r["speedup_vs_fine"] >= 2.5
                       and r["rotor_rms_site"] < 0.5 * sk_uc["rotor_rms_site"]]
        sk_acc_pts = [r for r in testE2["SU2_skyrmion_s3"]
                      if r["mode"] == "adaptive_R_plus_tau" and r["degree_preserved"]
                      and r["fine_frac"] < 0.80 and r["speedup_vs_fine"] >= 1.2
                      and r["rotor_rms_site"] < 0.25 * sk_uc["rotor_rms_site"]]

        ref_topo_ok = (w_fine_p == 1 and w_fine_m == 1 and
                       abs(deg_sk_fine["B_int"]) == 1 and deg_sk_fine["all_basepoints_agree"] and
                       abs(abs(deg_sk_fine["B_keast11"]) - 1.0) < 0.02 and
                       deg_sk_fine["min_q0"] < -0.5)
        # Explicit zero-topology check on uniform coarse (NOT merely `not preserved` — closes M4!)
        uc_failed_ok = (u1_uc["winding_plus"] == 0 and u1_uc["winding_minus"] == 0 and
                        sk_uc["B_int"] == 0 and sk_uc["all_basepoints_agree"] and
                        sk_uc["B_bh_3points"] == [0, 0, 0])
        adapt_ok = (ref_topo_ok and uc_failed_ok and
                    len(u1_fast_pts) > 0 and len(u1_acc_pts) > 0 and
                    len(sk_fast_pts) > 0 and len(sk_acc_pts) > 0)

        u1_f0 = u1_fast_pts[0] if u1_fast_pts else testE2["U1_vortex_pair"][1]
        u1_a0 = u1_acc_pts[0] if u1_acc_pts else testE2["U1_vortex_pair"][-1]
        sk_f0 = sk_fast_pts[0] if sk_fast_pts else testE2["SU2_skyrmion_s3"][1]
        sk_a0 = sk_acc_pts[0] if sk_acc_pts else testE2["SU2_skyrmion_s3"][-1]
        record_check("TestE2_defect_breakdown_and_per_point_adaptive_recovery", adapt_ok,
                     f"Uniform coarse destroys topology (already at T=0 projection: U1 W=(+{w_coarse_t0_p},-{w_coarse_t0_m}), "
                     f"SU2 BH={deg_sk_coarse_t0['B_bh_3points']}; final: U1 W=(+{u1_uc['winding_plus']},-{u1_uc['winding_minus']}), "
                     f"SU2 BH={sk_uc['B_bh_3points']}); "
                     f"U1 fast ({u1_f0['mode']} eps={u1_f0['eps_adapt']}): ff={u1_f0['fine_frac']:.2f}, RMS={u1_f0['rotor_rms_site']:.4f}, {u1_f0['speedup_vs_fine']:.2f}x; "
                     f"U1 R+tau (eps={u1_a0['eps_adapt']}): ff={u1_a0['fine_frac']:.2f}, RMS={u1_a0['rotor_rms_site']:.4f}, {u1_a0['speedup_vs_fine']:.2f}x; "
                     f"SU2 fast ({sk_f0['mode']} eps={sk_f0['eps_adapt']}): ff={sk_f0['fine_frac']:.2f}, B_int={sk_f0['B_int']}, RMS={sk_f0['rotor_rms_site']:.4f}, {sk_f0['speedup_vs_fine']:.2f}x; "
                     f"SU2 R+tau (eps={sk_a0['eps_adapt']}): ff={sk_a0['fine_frac']:.2f}, B_int={sk_a0['B_int']}, RMS={sk_a0['rotor_rms_site']:.4f}, {sk_a0['speedup_vs_fine']:.2f}x")

        results["parts"]["testE_fss_obc_adaptive"] = {
            "E1_fss_rows": testE1_fss,
            "E1_degree_dependent_obc": deg_obc_res,
            "E2_adaptive_defects": testE2,
            "E2_references": {
                "U1_init_winding": [w_init_p, w_init_m],
                "U1_coarse_t0_projected_winding": [w_coarse_t0_p, w_coarse_t0_m],
                "U1_fine_winding": [w_fine_p, w_fine_m],
                "U1_fine_wall_s_median": t_fine_u1,
                "U1_fine_wall_s_reps": u1_times[("fine_ref", None, False)],
                "SU2_init_s3_degree": deg_sk_init,
                "SU2_coarse_t0_projected_s3_degree": deg_sk_coarse_t0,
                "SU2_fine_s3_degree": deg_sk_fine,
                "SU2_fine_wall_s_median": t_fine_sk,
                "SU2_fine_wall_s_reps": sk_times[("fine_ref", None, False)],
            },
        }

    # -------------------------------------------------------------------
    # PART 4: PUBLICATION-GRADE 6-PANEL 300-DPI FIGURE (`fig99`)
    # -------------------------------------------------------------------
    print("\n=== PART 4: Rendering 6-Panel 300-dpi Figure fig99 ===", flush=True)
    plt.rcParams.update({
        "font.size": 8.5, "axes.titlesize": 9.3, "axes.labelsize": 8.5,
        "legend.fontsize": 7.2, "figure.facecolor": "white", "axes.facecolor": "white",
    })
    fig, axes = plt.subplots(2, 3, figsize=(14.8, 8.8))

    # Panel (a): Extensive-Plug-In No-Go D_m across m = 4, 16, 64
    ax = axes[0, 0]
    for gname, ls, col in (("U1", "-", "#1f77b4"), ("SU2", "--", "#d62728")):
        rows = results["parts"]["testA_extensive_nogo"]["nogo_curves"][gname]
        ks = [r["K"] for r in rows]
        for m, mk in ((4, "o"), (16, "s"), (64, "^")):
            ds = [r["D_m"][str(m)] for r in rows]
            ax.semilogx(ks, ds, linestyle=ls, marker=mk, markersize=4, color=col,
                        alpha=0.45 + 0.25 * (m == 16) + 0.55 * (m == 64),
                        label=f"{gname} m={m} (b={int(math.sqrt(m))})")
    ax.set_xlabel(r"Per-bond coupling $\bar{K}$")
    ax.set_ylabel(r"Driving-force collapse $D_m = 1 - R_G(m\bar{K})/(m R_G(\bar{K}))$")
    ax.set_title("(a) Extensive-Plug-In No-Go Across b = 2, 4, 8")
    ax.set_ylim(-0.02, 1.05)
    ax.grid(True, alpha=0.25)
    ax.legend(ncol=2, frameon=True, loc="lower right", fontsize=6.6)

    # Panel (b): 3-Term Residual vs Lean Module 92 Envelope (Test B, b=4, PBC)
    ax = axes[0, 1]
    for gname, reg, rlbl, col, mk in (
        ("U1", "thermal_phase", "therm", "#1f77b4", "o"),
        ("SU2", "thermal_phase", "therm", "#2ca02c", "s"),
        ("U1", "boundary_tilt", "tilt", "#ff7f0e", "^"),
        ("SU2", "boundary_tilt", "tilt", "#d62728", "D"),
    ):
        sub = [r for r in testB_rows if r["group"] == gname and r["regime"] == reg and r["b"] == 4 and r["bc"] == "PBC"]
        x = [r["mean_1mR"] for r in sub]
        y_meas = [r["mean_abs_delta"] for r in sub]
        y_bnd = [r["mean_bound_tot"] for r in sub]
        ax.loglog(x, y_meas, marker=mk, color=col, linestyle="-", markersize=4.5, label=f"{gname} {rlbl} meas")
        ax.loglog(x, y_bnd, color=col, linestyle=":", alpha=0.7)
    ax.set_xlabel(r"Internal disorder $1 - R_A$")
    ax.set_ylabel(r"Interface drift error $|\delta|$ (solid) & Lean bound (dotted)")
    ax.set_title(f"(b) 3-Term Fidelity Bound ({tot_viol_B}/{tot_faces_B} Violations)")
    ax.grid(True, alpha=0.25, which="both")
    ax.legend(frameon=True, loc="upper left", fontsize=6.8)

    # Panel (c): Closed-Shell Self-Severing vs Open-Valence (Living vs Frozen, r=6)
    ax = axes[0, 2]
    for gname, col, mk in (("U1", "#1f77b4", "o"), ("SU2", "#d62728", "s")):
        sub = [r for r in testC["clamped_sweep"] if r["group"] == gname and r["r"] == 6.0]
        cs = [r["c"] for r in sub]
        kl = [r["K_live"] for r in sub]
        ke = [r["K_eq_exact"] for r in sub]
        ax.plot(cs, kl, marker=mk, color=col, label=f"{gname} Living (final)")
        ax.plot(cs, ke, linestyle=":", color=col, alpha=0.7, label=f"{gname} Exact root")
    ax.axhline(1.5, color="#7f7f7f", linestyle="--", label="Frozen control (dK/dt=0)")
    ax.axvline(4.0 / 6.0, color="black", linestyle="-.", alpha=0.5, label=r"Threshold $c_c = 4/6$")
    ax.set_xlabel(r"Interface alignment $c_{\mathrm{ext}}$")
    ax.set_ylabel(r"Final interface coupling $\bar{K}_{AB}$")
    ax.set_title("(c) Closed-Shell Severing vs Open-Valence Survival")
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=True, fontsize=6.6)

    # Panel (d): Rigid-Clump Perturbation Self-Healing (PBC rows, Evolving K_int)
    ax = axes[1, 0]
    d1_pbc = [r for r in testD1_rows if r["bc"] == "PBC"]
    labels_d1 = [f"{r['group']}\nL={r['L']},b={r['b']}" for r in d1_pbc]
    x_pos = np.arange(len(labels_d1))
    w_bar = 0.25
    ax.bar(x_pos - w_bar, [r["K_rms_frozen_after_0p40_pert"] for r in d1_pbc], width=w_bar,
           color="#7f7f7f", label="Frozen (+0.40 pert)")
    ax.bar(x_pos, [r["K_rms_live_after_0p40_pert"] for r in d1_pbc], width=w_bar,
           color="#e69f00", label="Living (+0.40 pert, coupled)")
    ax.bar(x_pos + w_bar, [r["K_rms_live_zero_fudge"] for r in d1_pbc], width=w_bar,
           color="#009e73", label="Living (0-fudge, ev. K_int)")
    ax.set_xticks(x_pos)
    ax.set_xticklabels(labels_d1, fontsize=7.0)
    ax.set_ylim(0.0, 0.50)
    ax.set_ylabel(r"Interface $\bar{K}_{AB}$ RMS Error (PBC, $T=10$--$12$)")
    ax.set_title("(d) Living Self-Healing vs Frozen Drift (Evolving K_int)")
    ax.grid(True, axis="y", alpha=0.25)
    ax.legend(frameon=True, loc="upper center", ncol=2, fontsize=6.4)

    # Panel (e): Smooth-Mode Falsifier & Exact Discrete Kirchhoff Dispersion Law (Test D2/F1)
    ax = axes[1, 1]
    bs_d2 = [2, 4, 8]
    u1_d2 = [r for r in testD2_rows if r["group"] == "U1"]
    su2_d2 = [r for r in testD2_rows if r["group"] == "SU2"]
    ax.plot(bs_d2, [r["ratio_rigid_over_fine"] for r in u1_d2], marker="o", markersize=8,
            markerfacecolor="none", markeredgewidth=1.6, linestyle="--", color="#1f77b4",
            label=r"U1 Rigid $1/b$ ($\approx b S_b$)")
    ax.plot(bs_d2, [r["ratio_rigid_over_fine"] for r in su2_d2], marker="s", markersize=4.5,
            linestyle=":", color="#d62728", label=r"SU2 Rigid $1/b$ ($\approx b S_b$)")
    ax.plot(bs_d2, [r["ratio_kirchhoff_over_fine"] for r in u1_d2], marker="o", markersize=8,
            markerfacecolor="none", markeredgewidth=1.6, linestyle="-", color="#1f77b4",
            label=r"U1 Kirchhoff $G_{\mathrm{eff}}$")
    ax.plot(bs_d2, [r["ratio_kirchhoff_over_fine"] for r in su2_d2], marker="s", markersize=4.5,
            linestyle="-", color="#d62728", label=r"SU2 Kirchhoff $G_{\mathrm{eff}}$")
    ax.plot(bs_d2, [r["exact_discrete_Sb_factor"] for r in u1_d2], linestyle=":",
            color="black", alpha=0.80, label=r"Exact $S_b(k) = [\sin(bk/2)/(b\sin(k/2))]^2$")
    ax.set_xticks(bs_d2)
    ax.set_xlabel(r"Block size $b$ ($L = 32$, $k = 2\pi/32$)")
    ax.set_ylabel(r"Decay-rate ratio $\lambda_{\mathrm{coarse}} / \lambda_{\mathrm{fine}}$")
    ax.set_title("(e) Smooth-Mode Falsifier & Kirchhoff Discrete Law")
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=True, fontsize=6.4, loc="upper left")

    # Panel (f): Adaptive Pareto Frontier — Measured RK2 Speedup vs Site RMS Error (NO artificial clipping!)
    ax = axes[1, 2]
    for key, lbl, col, mk in (
        ("U1_vortex_pair", "U(1) Vortex (L=32)", "#1f77b4", "o"),
        ("SU2_skyrmion_s3", "SU(2) Skyrmion (L=24)", "#d62728", "s"),
    ):
        for mode_name, ls, tag in (("adaptive_R_plus_tau", "-", "R+tau"), ("adaptive_R_only", "--", "R-only")):
            sub = sorted([r for r in testE2[key] if r["mode"] == mode_name and r["rotor_rms_site"] > 0],
                         key=lambda r: r["speedup_vs_fine"])
            xs_sp = [r["speedup_vs_fine"] for r in sub]
            ys_rms = [r["rotor_rms_site"] for r in sub]
            ax.semilogy(xs_sp, ys_rms, marker=mk, linestyle=ls, color=col,
                        alpha=0.95 if ls == "-" else 0.65, markersize=4.5,
                        label=f"{lbl} ({tag})")
    ax.axvline(1.0, color="gray", linestyle=":", alpha=0.6)
    ax.set_xlabel("Measured Matched-RK2 Speedup vs. Uniform Fine (×)")
    ax.set_ylabel("Site Rotor Geodesic RMS Error (rad)")
    ax.set_title("(f) Topology-Preserving Adaptive Speedup vs. Accuracy")
    ax.grid(True, alpha=0.25, which="both")
    ax.legend(frameon=True, fontsize=6.2, loc="lower right")

    fig.suptitle("EXP-LP-092 (Rung 2.1): Oscillator Scaling Fidelity Law — 3D Living vs. Frozen Block-Rotor RG",
                 fontsize=11.5, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(OUT_FIG, dpi=300)
    plt.close(fig)

    # -------------------------------------------------------------------
    # SUMMARY & STRICT RFC-8259 JSON RECEIPT (FULL 64-CHAR SHA-256!)
    # -------------------------------------------------------------------
    n_pass = sum(1 for c in CHECK_LOG if c["passed"])
    n_tot = len(CHECK_LOG)
    elapsed = time.perf_counter() - t0_all
    results["checks"] = CHECK_LOG
    results["summary"] = {
        "checks_passed": n_pass,
        "checks_total": n_tot,
        "all_passed": bool(n_pass == n_tot),
        "elapsed_seconds": round(elapsed, 2),
        "script_relpath": "experiments/lattice_physics/exp_lp092_adaptive_meta_oscillator_scaling_fidelity.py",
        "script_sha256": sha256_full(Path(__file__)),
        "figure_relpath": "experiments/lattice_physics/figures/fig99_adaptive_meta_oscillator_scaling_fidelity.png",
        "figure_sha256": sha256_full(OUT_FIG),
        "lean_mod92_sha256": sha256_full(LEAN_MOD92) if LEAN_MOD92.exists() else None,
    }

    OUT_JSON.write_text(json.dumps(results, indent=2, allow_nan=False) + "\n")
    print(f"\n=== EXP-LP-092 COMPLETE: {n_pass}/{n_tot} CHECKS PASS in {elapsed:.1f}s ===", flush=True)
    print(f"JSON: {OUT_JSON.name} (SHA-256: {sha256_full(OUT_JSON)})", flush=True)
    print(f"FIG:  {OUT_FIG.name} (SHA-256: {sha256_full(OUT_FIG)})", flush=True)
    if n_pass != n_tot:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
