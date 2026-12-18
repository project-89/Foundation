#!/usr/bin/env python3
"""
EXP-LP-107B — Real 3D Dynamical Symplectic Hamiltonian Wavepacket Lensing & Shapiro Time Delay
on Native Living Curvature Bowls from EXP-LP-107A (L = 24 and L = 32, Channel A Pure Thermal).

Companion to Lean 4 Module 107:
  `Foundation/Rung2_Matter_3D/LivingLocalizedCurvatureYukawaGreenAndOpticalMetricLaw.lean`
and EXP-LP-107A:
  `experiments/lattice_physics/exp_lp107a_3d_living_localized_curvature_and_two_source_mc.py`

Zero neural networks. Zero hand-coded gravitational potentials. Zero fitted-Yukawa tail filling.
Real 3D coupled-oscillator Hamiltonian dynamics:
    H(theta, p) = (1/2) sum_i p_i^2 + sum_{e=(i,j)} K_e^{norm} (1 - cos(theta_j - theta_i))
with exact odd-odd transverse nodal-plane parity elimination of the 6-bond source-core confound
(theta(x, -y, z) = -theta(x, y, z), theta(x, y, -z) = -theta(x, y, z) => theta = 0 identically on
all 6 source bonds for all time even under the full nonlinear sine force!).

Preregistered Primary Hypotheses (16 independent L=24 background blocks from EXP-LP-107A,
exact one-sided sign test + Intersection-Union Test + Holm-Bonferroni at alpha = 0.05):
  - H1: Near (t=0.96) living bowl produces inward radial bending (-Delta_alpha > 0) relative to
        Frozen uniform, Local-CLR core-only, and Uniform mean-matched controls.
  - H2: Near (t=0.96) living bowl produces positive excess Shapiro delay (Delta_T > 0) relative
        to Frozen uniform, Local-CLR core-only, and Uniform mean-matched controls.
  - H3: Sign-flipped Anti-Well reverses BOTH bending (Delta_alpha_anti > 0) and delay (Delta_T_anti < 0).
  - H4: Near exceeds Far in BOTH bending magnitude and excess delay, with independent exact
        discrete Born benchmark agreeing in sign on every near block.

Preregistered Gates G1-G8:
  - G1: Locked 107A JSON + NPZ + Mod 107 digests verified, clean git tree, deterministic replay.
  - G2: Full-periodic odd-odd parity (< 1e-15), zero source-bond energy (= 0), Local-CLR core-only
        vs Frozen exact agreement (< 1e-15), full-vs-quarter exact match (< 1e-15), and exact
        homogeneous Verlet Fourier back-propagation focus (< 1e-12).
  - G3: Complete matched arms, identical packet init, positive stiffness, stable Verlet CFL.
  - G4: Relative energy drift < 1e-5 in stationary backgrounds, transmitted flux >= 99%,
        recorded backflow, pre-wrap outer boundary energy fraction < 1e-6.
  - G5: Step-halving (dt=0.05), amplitude (1e-5, 1e-3), and larger box (160x120x120) sensitivities < 5%.
  - G6: Native L=24/L=32 transfer-radius convergence < 5% (zero Yukawa fill!), independent exact
        discrete Born prediction within 15% for weak probes, continued-CLR work accounting < 1e-5
        and observable shift < 5%.
  - G7: Complete H1-H4 exact sign / IUT / Holm family across 16 independent L=24 background blocks.
  - G8: Independent serialized reload recomputation from saved per-block raw detector integrals (< 1e-12).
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
import numpy as np
from scipy import fft as sp_fft
from scipy import stats

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"

MOD107_LEAN = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingLocalizedCurvatureYukawaGreenAndOpticalMetricLaw.lean"
IN_107A_JSON = RESULTS_DIR / "exp_lp107a_results.json"
IN_107A_NPZ = RESULTS_DIR / "exp_lp107a_transfer_maps.npz"

OUT_JSON = RESULTS_DIR / "exp_lp107b_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp107b_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig129_exp_lp107b_3d_living_wavepacket_lensing_and_shapiro_delay.png"

MAX_WORKERS = 8

# Preregistered primary wavepacket & geometry parameters (Astra Rung 2.12 Co-Design §4.2)
NX_PRIM = 128
NY_Q_PRIM = 48   # quarter of Ny = 96
NZ_Q_PRIM = 48   # quarter of Nz = 96
KX_CARRIER = 1.45
SIGMA_X = 3.5
SIGMA_W = 2.0
IMPACT_B = 3.5   # radial lobe offset sqrt(2)*b = 4.9497
AMP_PRIM = 1e-4
DT_PRIM = 0.1
T_START = -36.0
T_END = 48.0
PLANES_X = (-9.5, 6.5, 12.5)
R_CUT_PRIM = 11.5  # strictly inside native L=24 (half-width 12), ZERO Yukawa fill!


# ==============================================================================
# PROVENANCE & STATS UTILITIES
# ==============================================================================

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_sidecar(path: Path) -> tuple[bool, str]:
    actual = sha256_file(path)
    sidecar = Path(str(path) + ".sha256")
    if not sidecar.exists():
        return False, actual
    expected = sidecar.read_text().strip().split()[0]
    return (actual == expected), actual


def git_info(repo_root: Path) -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo_root, text=True).strip()
    st = subprocess.check_output(["git", "status", "--porcelain"], cwd=repo_root, text=True).strip()
    return head, bool(st)


def exact_sign_summary(vals: np.ndarray) -> dict[str, Any]:
    arr = np.asarray(vals, dtype=np.float64)
    n = len(arr)
    n_pos = int(np.sum(arr > 0.0))
    p_sign = float(stats.binomtest(n_pos, n, 0.5, alternative="greater").pvalue)
    mean = float(np.mean(arr))
    se = float(np.std(arr, ddof=1) / math.sqrt(n)) if n > 1 else 0.0
    t_stat = (mean / se) if se > 0.0 else (float("inf") if mean > 0.0 else 0.0)
    p_t = float(stats.t.sf(t_stat, df=n - 1)) if (n > 1 and math.isfinite(t_stat)) else (0.0 if t_stat > 0 else 1.0)
    return {
        "n": n, "n_pos": n_pos, "mean": mean, "se": se,
        "snr": (mean / se) if se > 0.0 else None,
        "min": float(np.min(arr)), "max": float(np.max(arr)),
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
# COMPILED C99 SYMPLECTIC VELOCITY-VERLET 3D WAVE + EXACT BORN + WORK ENGINE
# ==============================================================================

_C99_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

/* Quarter-domain indexing:
   th, p, a: shape (Nx, Ny1, Nz1) where Ny1 = Ny_q + 1, Nz1 = Nz_q + 1.
   Dirichlet zero boundaries permanently at y=0, y=Ny_q, z=0, z=Nz_q.
   Active interior sites: x in [0, Nx), y in [1, Ny_q), z in [1, Nz_q).
   Kx, Ky, Kz: same shape (Nx, Ny1, Nz1) for simple flat indexing:
     Kx[x, y, z] = bond (x, y, z) -> ((x+1)%Nx, y, z)
     Ky[x, y, z] = bond (x, y, z) -> (x, y+1, z)
     Kz[x, y, z] = bond (x, y, z) -> (x, y, z+1)
*/

static inline size_t qidx(int x, int y, int z, int Ny1, int Nz1) {
    return ((size_t)x * (size_t)Ny1 + (size_t)y) * (size_t)Nz1 + (size_t)z;
}

static void compute_accel_quarter(int Nx, int Ny_q, int Nz_q,
                                  const double *th,
                                  const double *Kx, const double *Ky, const double *Kz,
                                  double *acc, int linear_mode) {
    int Ny1 = Ny_q + 1;
    int Nz1 = Nz_q + 1;
    size_t sy = (size_t)Nz1;
    size_t sx = (size_t)Ny1 * (size_t)Nz1;
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 == Nx) ? 0 : x + 1;
        int xm = (x == 0) ? Nx - 1 : x - 1;
        size_t bx  = (size_t)x * sx;
        size_t bxp = (size_t)xp * sx;
        size_t bxm = (size_t)xm * sx;
        for (int y = 1; y < Ny_q; ++y) {
            size_t by = (size_t)y * sy;
            for (int z = 1; z < Nz_q; ++z) {
                size_t idx = bx + by + (size_t)z;
                double t0 = th[idx];
                double dxp = th[bxp + by + (size_t)z] - t0;
                double dxm = th[bxm + by + (size_t)z] - t0;
                double dyp = th[idx + sy] - t0;
                double dym = th[idx - sy] - t0;
                double dzp = th[idx + 1]  - t0;
                double dzm = th[idx - 1]  - t0;
                double fx;
                if (linear_mode) {
                    fx = Kx[idx] * dxp + Kx[bxm + by + (size_t)z] * dxm
                       + Ky[idx] * dyp + Ky[idx - sy] * dym
                       + Kz[idx] * dzp + Kz[idx - 1]  * dzm;
                } else {
                    fx = Kx[idx] * sin(dxp) + Kx[bxm + by + (size_t)z] * sin(dxm)
                       + Ky[idx] * sin(dyp) + Ky[idx - sy] * sin(dym)
                       + Kz[idx] * sin(dzp) + Kz[idx - 1]  * sin(dzm);
                }
                acc[idx] = fx;
            }
        }
    }
}

static double compute_energy_quarter(int Nx, int Ny_q, int Nz_q,
                                     const double *th, const double *p,
                                     const double *Kx, const double *Ky, const double *Kz,
                                     int linear_mode, double *bnd_energy_out) {
    int Ny1 = Ny_q + 1;
    int Nz1 = Nz_q + 1;
    size_t sy = (size_t)Nz1;
    size_t sx = (size_t)Ny1 * (size_t)Nz1;
    double H = 0.0;
    double H_bnd = 0.0;
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 == Nx) ? 0 : x + 1;
        size_t bx  = (size_t)x * sx;
        size_t bxp = (size_t)xp * sx;
        int near_xb = (x < 6 || x >= Nx - 6);
        for (int y = 0; y < Ny_q; ++y) {
            size_t by = (size_t)y * sy;
            int near_yb = (y >= Ny_q - 6);
            for (int z = 0; z < Nz_q; ++z) {
                size_t idx = bx + by + (size_t)z;
                double t0 = th[idx];
                double e_loc = 0.0;
                if (y >= 1 && z >= 1) {
                    e_loc += 0.5 * p[idx] * p[idx];
                    double dx = th[bxp + by + (size_t)z] - t0;
                    e_loc += linear_mode ? (0.5 * Kx[idx] * dx * dx) : (Kx[idx] * (1.0 - cos(dx)));
                }
                if (z >= 1) {
                    double dy = th[idx + sy] - t0;
                    e_loc += linear_mode ? (0.5 * Ky[idx] * dy * dy) : (Ky[idx] * (1.0 - cos(dy)));
                }
                if (y >= 1) {
                    double dz = th[idx + 1] - t0;
                    e_loc += linear_mode ? (0.5 * Kz[idx] * dz * dz) : (Kz[idx] * (1.0 - cos(dz)));
                }
                H += e_loc;
                if (near_xb || near_yb || z >= Nz_q - 6) {
                    H_bnd += e_loc;
                }
            }
        }
    }
    if (bnd_energy_out) *bnd_energy_out = H_bnd;
    return H;
}

/* Main quarter-domain Velocity-Verlet wavepacket propagator.
   Accumulates exact directed edge current j_{i->j} = -0.5 * K_x * sin(th_j - th_i) * (p_i + p_j)
   at 3 detector planes plane_ix[0..2].
   Outputs (length 3 arrays): S_tot, S_pos, S_neg, ST, SY, plus scalars H0, max_rel_H_drift, max_bnd_frac.
   If th_end_out != NULL, copies final th to th_end_out (used in B0 focus check). */
int run_quarter_verlet(int Nx, int Ny_q, int Nz_q,
                       const double *th0, const double *p0,
                       const double *Kx, const double *Ky, const double *Kz,
                       double t0, double dt, int n_steps, int linear_mode,
                       const int plane_ix[3],
                       double S_tot[3], double S_pos[3], double S_neg[3],
                       double ST[3], double SY[3],
                       double *H0_out, double *max_rel_H_drift_out, double *max_bnd_frac_out,
                       double *th_end_out) {
    int Ny1 = Ny_q + 1;
    int Nz1 = Nz_q + 1;
    size_t N = (size_t)Nx * (size_t)Ny1 * (size_t)Nz1;
    size_t sy = (size_t)Nz1;
    size_t sx = (size_t)Ny1 * (size_t)Nz1;

    double *th  = (double *)malloc(N * sizeof(double));
    double *p   = (double *)malloc(N * sizeof(double));
    double *acc = (double *)calloc(N, sizeof(double));
    memcpy(th, th0, N * sizeof(double));
    memcpy(p,  p0,  N * sizeof(double));

    for (int k = 0; k < 3; ++k) {
        S_tot[k] = S_pos[k] = S_neg[k] = ST[k] = SY[k] = 0.0;
    }

    compute_accel_quarter(Nx, Ny_q, Nz_q, th, Kx, Ky, Kz, acc, linear_mode);
    double bnd0 = 0.0;
    double H0 = compute_energy_quarter(Nx, Ny_q, Nz_q, th, p, Kx, Ky, Kz, linear_mode, &bnd0);
    double max_rel_drift = 0.0;
    double max_bnd_frac = (H0 > 0.0) ? (bnd0 / H0) : 0.0;
    const double inv_sqrt2 = 0.70710678118654752440;

    for (int step = 0; step <= n_steps; ++step) {
        double t = t0 + (double)step * dt;
        /* Accumulate flux at the 3 detector planes */
        for (int pl = 0; pl < 3; ++pl) {
            int ix = plane_ix[pl];
            int ixp = (ix + 1 == Nx) ? 0 : ix + 1;
            size_t bx = (size_t)ix * sx;
            size_t bxp = (size_t)ixp * sx;
            double j_sum = 0.0, jp_sum = 0.0, jn_sum = 0.0, jy_sum = 0.0;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i0 = bx + by + (size_t)z;
                    size_t i1 = bxp + by + (size_t)z;
                    double dth = th[i1] - th[i0];
                    double s_val = linear_mode ? dth : sin(dth);
                    double j = -0.5 * Kx[i0] * s_val * (p[i0] + p[i1]);
                    j_sum += j;
                    if (j > 0.0) jp_sum += j; else jn_sum += j;
                    jy_sum += ((double)(y + z) * inv_sqrt2) * j;
                }
            }
            S_tot[pl] += j_sum;
            S_pos[pl] += jp_sum;
            S_neg[pl] += jn_sum;
            ST[pl]    += t * j_sum;
            SY[pl]    += jy_sum;
        }

        if (step % 20 == 0 || step == n_steps) {
            double bnd = 0.0;
            double Ht = compute_energy_quarter(Nx, Ny_q, Nz_q, th, p, Kx, Ky, Kz, linear_mode, &bnd);
            if (H0 > 0.0) {
                double rd = fabs(Ht - H0) / H0;
                if (rd > max_rel_drift) max_rel_drift = rd;
                double bf = bnd / H0;
                if (bf > max_bnd_frac) max_bnd_frac = bf;
            }
        }

        if (step == n_steps) break;

        /* Symplectic Velocity Verlet step */
        double hdt = 0.5 * dt;
        for (int x = 0; x < Nx; ++x) {
            size_t bx = (size_t)x * sx;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = bx + (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i = by + (size_t)z;
                    p[i] += hdt * acc[i];
                    th[i] += dt * p[i];
                }
            }
        }
        compute_accel_quarter(Nx, Ny_q, Nz_q, th, Kx, Ky, Kz, acc, linear_mode);
        for (int x = 0; x < Nx; ++x) {
            size_t bx = (size_t)x * sx;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = bx + (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i = by + (size_t)z;
                    p[i] += hdt * acc[i];
                }
            }
        }
    }

    if (th_end_out) memcpy(th_end_out, th, N * sizeof(double));
    *H0_out = H0;
    *max_rel_H_drift_out = max_rel_drift;
    *max_bnd_frac_out = max_bnd_frac;
    free(th); free(p); free(acc);
    return 0;
}

/* Independent exact discrete first-order Born propagator on quarter domain:
     u0'' = -D^T K_inf D u0   (K_inf = 1)
     u1'' = -D^T K_inf D u1 - D^T (dKx, dKy, dKz) D u0
   where dK = K_live - 1 (negative inside depressed bowl).
   Computes exact background integrals (S0, ST0, SY0) and first-order differentials (S1, ST1, SY1). */
int run_quarter_born_exact(int Nx, int Ny_q, int Nz_q,
                           const double *u0_init, const double *p0_init,
                           const double *dKx, const double *dKy, const double *dKz,
                           double t0, double dt, int n_steps,
                           const int plane_ix[3],
                           double S0[3], double ST0[3], double SY0[3],
                           double S1[3], double ST1[3], double SY1[3]) {
    int Ny1 = Ny_q + 1;
    int Nz1 = Nz_q + 1;
    size_t N = (size_t)Nx * (size_t)Ny1 * (size_t)Nz1;
    size_t sy = (size_t)Nz1;
    size_t sx = (size_t)Ny1 * (size_t)Nz1;

    double *u0 = (double *)malloc(N * sizeof(double));
    double *p0 = (double *)malloc(N * sizeof(double));
    double *a0 = (double *)calloc(N, sizeof(double));
    double *u1 = (double *)calloc(N, sizeof(double));
    double *p1 = (double *)calloc(N, sizeof(double));
    double *a1 = (double *)calloc(N, sizeof(double));
    memcpy(u0, u0_init, N * sizeof(double));
    memcpy(p0, p0_init, N * sizeof(double));

    for (int k = 0; k < 3; ++k) {
        S0[k] = ST0[k] = SY0[k] = S1[k] = ST1[k] = SY1[k] = 0.0;
    }

    const double inv_sqrt2 = 0.70710678118654752440;

    /* Helper macro-like inline loop for computing (a0, a1) */
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 == Nx) ? 0 : x + 1;
        int xm = (x == 0) ? Nx - 1 : x - 1;
        size_t bx = (size_t)x * sx, bxp = (size_t)xp * sx, bxm = (size_t)xm * sx;
        for (int y = 1; y < Ny_q; ++y) {
            size_t by = (size_t)y * sy;
            for (int z = 1; z < Nz_q; ++z) {
                size_t i = bx + by + (size_t)z;
                size_t imx = bxm + by + (size_t)z;
                double t_0 = u0[i];
                double dxp0 = u0[bxp + by + (size_t)z] - t_0;
                double dxm0 = u0[imx] - t_0;
                double dyp0 = u0[i + sy] - t_0;
                double dym0 = u0[i - sy] - t_0;
                double dzp0 = u0[i + 1] - t_0;
                double dzm0 = u0[i - 1] - t_0;
                a0[i] = dxp0 + dxm0 + dyp0 + dym0 + dzp0 + dzm0;
                a1[i] = dKx[i] * dxp0 + dKx[imx] * dxm0
                      + dKy[i] * dyp0 + dKy[i - sy] * dym0
                      + dKz[i] * dzp0 + dKz[i - 1] * dzm0;
            }
        }
    }

    double hdt = 0.5 * dt;
    for (int step = 0; step <= n_steps; ++step) {
        double t = t0 + (double)step * dt;
        for (int pl = 0; pl < 3; ++pl) {
            int ix = plane_ix[pl];
            int ixp = (ix + 1 == Nx) ? 0 : ix + 1;
            size_t bx = (size_t)ix * sx, bxp = (size_t)ixp * sx;
            double s0 = 0.0, sy0 = 0.0, s1 = 0.0, sy1 = 0.0;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i0 = bx + by + (size_t)z;
                    size_t i1 = bxp + by + (size_t)z;
                    double du0 = u0[i1] - u0[i0];
                    double du1 = u1[i1] - u1[i0];
                    double sp0 = p0[i0] + p0[i1];
                    double sp1 = p1[i0] + p1[i1];
                    double j0 = -0.5 * du0 * sp0;
                    double j1 = -0.5 * (dKx[i0] * du0 * sp0 + du1 * sp0 + du0 * sp1);
                    double rad = (double)(y + z) * inv_sqrt2;
                    s0 += j0; sy0 += rad * j0;
                    s1 += j1; sy1 += rad * j1;
                }
            }
            S0[pl] += s0; ST0[pl] += t * s0; SY0[pl] += sy0;
            S1[pl] += s1; ST1[pl] += t * s1; SY1[pl] += sy1;
        }
        if (step == n_steps) break;

        for (int x = 0; x < Nx; ++x) {
            size_t bx = (size_t)x * sx;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = bx + (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i = by + (size_t)z;
                    p0[i] += hdt * a0[i]; u0[i] += dt * p0[i];
                    p1[i] += hdt * a1[i]; u1[i] += dt * p1[i];
                }
            }
        }
        for (int x = 0; x < Nx; ++x) {
            int xp = (x + 1 == Nx) ? 0 : x + 1;
            int xm = (x == 0) ? Nx - 1 : x - 1;
            size_t bx = (size_t)x * sx, bxp = (size_t)xp * sx, bxm = (size_t)xm * sx;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i = bx + by + (size_t)z;
                    size_t imx = bxm + by + (size_t)z;
                    double t_0 = u0[i], t_1 = u1[i];
                    double dxp0 = u0[bxp + by + (size_t)z] - t_0, dxm0 = u0[imx] - t_0;
                    double dyp0 = u0[i + sy] - t_0, dym0 = u0[i - sy] - t_0;
                    double dzp0 = u0[i + 1] - t_0,  dzm0 = u0[i - 1] - t_0;
                    double dxp1 = u1[bxp + by + (size_t)z] - t_1, dxm1 = u1[imx] - t_1;
                    double dyp1 = u1[i + sy] - t_1, dym1 = u1[i - sy] - t_1;
                    double dzp1 = u1[i + 1] - t_1,  dzm1 = u1[i - 1] - t_1;
                    a0[i] = dxp0 + dxm0 + dyp0 + dym0 + dzp0 + dzm0;
                    a1[i] = dxp1 + dxm1 + dyp1 + dym1 + dzp1 + dzm1
                          + dKx[i] * dxp0 + dKx[imx] * dxm0
                          + dKy[i] * dyp0 + dKy[i - sy] * dym0
                          + dKz[i] * dzp0 + dKz[i - 1] * dzm0;
                }
            }
        }
        for (int x = 0; x < Nx; ++x) {
            size_t bx = (size_t)x * sx;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = bx + (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i = by + (size_t)z;
                    p0[i] += hdt * a0[i];
                    p1[i] += hdt * a1[i];
                }
            }
        }
    }

    free(u0); free(p0); free(a0); free(u1); free(p1); free(a1);
    return 0;
}

/* Time-dependent continued-CLR background Velocity Verlet with EXACT discrete work accounting:
   K(t) = (1 - s(t)) * K_A + s(t) * K_B where s(t) = step / n_steps (or smooth oscillation).
   Updates K at the midpoint right after drift (at fixed th^{n+1}, p^{n+1/2}) so the exact work
   increment sum_e (K^{n+1}_e - K^n_e) * (1 - cos(dth^{n+1}_e)) matches dH to symplectic precision! */
int run_quarter_verlet_timedep(int Nx, int Ny_q, int Nz_q,
                               const double *th0, const double *p0,
                               const double *KxA, const double *KyA, const double *KzA,
                               const double *KxB, const double *KyB, const double *KzB,
                               double t0, double dt, int n_steps,
                               const int plane_ix[3],
                               double S_tot[3], double ST[3], double SY[3],
                               double *H0_out, double *Hf_out, double *work_tot_out) {
    int Ny1 = Ny_q + 1;
    int Nz1 = Nz_q + 1;
    size_t N = (size_t)Nx * (size_t)Ny1 * (size_t)Nz1;
    size_t sy = (size_t)Nz1;
    size_t sx = (size_t)Ny1 * (size_t)Nz1;

    double *th  = (double *)malloc(N * sizeof(double));
    double *p   = (double *)malloc(N * sizeof(double));
    double *acc = (double *)calloc(N, sizeof(double));
    double *Kx  = (double *)malloc(N * sizeof(double));
    double *Ky  = (double *)malloc(N * sizeof(double));
    double *Kz  = (double *)malloc(N * sizeof(double));
    memcpy(th, th0, N * sizeof(double));
    memcpy(p,  p0,  N * sizeof(double));
    memcpy(Kx, KxA, N * sizeof(double));
    memcpy(Ky, KyA, N * sizeof(double));
    memcpy(Kz, KzA, N * sizeof(double));

    for (int k = 0; k < 3; ++k) S_tot[k] = ST[k] = SY[k] = 0.0;
    compute_accel_quarter(Nx, Ny_q, Nz_q, th, Kx, Ky, Kz, acc, 0);
    double H0 = compute_energy_quarter(Nx, Ny_q, Nz_q, th, p, Kx, Ky, Kz, 0, NULL);
    double work_tot = 0.0;
    const double inv_sqrt2 = 0.70710678118654752440;
    double hdt = 0.5 * dt;

    for (int step = 0; step <= n_steps; ++step) {
        double t = t0 + (double)step * dt;
        for (int pl = 0; pl < 3; ++pl) {
            int ix = plane_ix[pl];
            int ixp = (ix + 1 == Nx) ? 0 : ix + 1;
            size_t bx = (size_t)ix * sx, bxp = (size_t)ixp * sx;
            double j_sum = 0.0, jy_sum = 0.0;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i0 = bx + by + (size_t)z;
                    size_t i1 = bxp + by + (size_t)z;
                    double j = -0.5 * Kx[i0] * sin(th[i1] - th[i0]) * (p[i0] + p[i1]);
                    j_sum += j;
                    jy_sum += ((double)(y + z) * inv_sqrt2) * j;
                }
            }
            S_tot[pl] += j_sum;
            ST[pl]    += t * j_sum;
            SY[pl]    += jy_sum;
        }
        if (step == n_steps) break;

        for (int x = 0; x < Nx; ++x) {
            size_t bx = (size_t)x * sx;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = bx + (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i = by + (size_t)z;
                    p[i] += hdt * acc[i];
                    th[i] += dt * p[i];
                }
            }
        }
        /* Update K(t_{step+1}) smoothly from A -> B and record exact discrete work at th^{n+1} */
        double s_next = (double)(step + 1) / (double)n_steps;
        double om = 1.0 - s_next;
        for (int x = 0; x < Nx; ++x) {
            int xp = (x + 1 == Nx) ? 0 : x + 1;
            size_t bx = (size_t)x * sx, bxp = (size_t)xp * sx;
            for (int y = 0; y < Ny_q; ++y) {
                size_t by = (size_t)y * sy;
                for (int z = 0; z < Nz_q; ++z) {
                    size_t i = bx + by + (size_t)z;
                    double kx_n = om * KxA[i] + s_next * KxB[i];
                    double ky_n = om * KyA[i] + s_next * KyB[i];
                    double kz_n = om * KzA[i] + s_next * KzB[i];
                    if (y >= 1 && z >= 1) {
                        double dx = th[bxp + by + (size_t)z] - th[i];
                        work_tot += (kx_n - Kx[i]) * (1.0 - cos(dx));
                    }
                    if (z >= 1) {
                        double dy = th[i + sy] - th[i];
                        work_tot += (ky_n - Ky[i]) * (1.0 - cos(dy));
                    }
                    if (y >= 1) {
                        double dz = th[i + 1] - th[i];
                        work_tot += (kz_n - Kz[i]) * (1.0 - cos(dz));
                    }
                    Kx[i] = kx_n; Ky[i] = ky_n; Kz[i] = kz_n;
                }
            }
        }
        compute_accel_quarter(Nx, Ny_q, Nz_q, th, Kx, Ky, Kz, acc, 0);
        for (int x = 0; x < Nx; ++x) {
            size_t bx = (size_t)x * sx;
            for (int y = 1; y < Ny_q; ++y) {
                size_t by = bx + (size_t)y * sy;
                for (int z = 1; z < Nz_q; ++z) {
                    size_t i = by + (size_t)z;
                    p[i] += hdt * acc[i];
                }
            }
        }
    }

    double Hf = compute_energy_quarter(Nx, Ny_q, Nz_q, th, p, Kx, Ky, Kz, 0, NULL);
    *H0_out = H0;
    *Hf_out = Hf;
    *work_tot_out = work_tot;
    free(th); free(p); free(acc); free(Kx); free(Ky); free(Kz);
    return 0;
}

/* Full periodic 3D nonlinear Velocity-Verlet propagator for B0 parity/source-energy/Local-CLR fixtures
   and unprojected single-block residual sensitivity check.
   Coordinates: x in [0, Nx), y in [0, Ny), z in [0, Nz), origin at (x0, 0, 0).
   The 6 source bonds are incident to (x0, 0, 0). */
int run_full_periodic_verlet(int Nx, int Ny, int Nz, int x0,
                             const double *th0, const double *p0,
                             const double *Kx, const double *Ky, const double *Kz,
                             double t0, double dt, int n_steps,
                             const int plane_ix[3],
                             double S_tot[3], double ST[3], double SY[3],
                             double *max_parity_err_out, double *max_src_energy_out,
                             double *th_end_out) {
    size_t N = (size_t)Nx * (size_t)Ny * (size_t)Nz;
    size_t sy = (size_t)Nz;
    size_t sx = (size_t)Ny * (size_t)Nz;
    double *th  = (double *)malloc(N * sizeof(double));
    double *p   = (double *)malloc(N * sizeof(double));
    double *acc = (double *)calloc(N, sizeof(double));
    memcpy(th, th0, N * sizeof(double));
    memcpy(p,  p0,  N * sizeof(double));
    for (int k = 0; k < 3; ++k) S_tot[k] = ST[k] = SY[k] = 0.0;

    double max_par = 0.0, max_src_e = 0.0;
    const double inv_sqrt2 = 0.70710678118654752440;
    int Ny_q = Ny / 2, Nz_q = Nz / 2;

    /* Helper lambda-style force eval */
    for (int x = 0; x < Nx; ++x) {
        int xp = (x + 1 == Nx) ? 0 : x + 1, xm = (x == 0) ? Nx - 1 : x - 1;
        for (int y = 0; y < Ny; ++y) {
            int yp = (y + 1 == Ny) ? 0 : y + 1, ym = (y == 0) ? Ny - 1 : y - 1;
            for (int z = 0; z < Nz; ++z) {
                int zp = (z + 1 == Nz) ? 0 : z + 1, zm = (z == 0) ? Nz - 1 : z - 1;
                size_t i = (size_t)x * sx + (size_t)y * sy + (size_t)z;
                size_t ixp = (size_t)xp * sx + (size_t)y * sy + (size_t)z;
                size_t ixm = (size_t)xm * sx + (size_t)y * sy + (size_t)z;
                size_t iyp = (size_t)x * sx + (size_t)yp * sy + (size_t)z;
                size_t iym = (size_t)x * sx + (size_t)ym * sy + (size_t)z;
                size_t izp = (size_t)x * sx + (size_t)y * sy + (size_t)zp;
                size_t izm = (size_t)x * sx + (size_t)y * sy + (size_t)zm;
                double t_0 = th[i];
                acc[i] = Kx[i] * sin(th[ixp] - t_0) + Kx[ixm] * sin(th[ixm] - t_0)
                       + Ky[i] * sin(th[iyp] - t_0) + Ky[iym] * sin(th[iym] - t_0)
                       + Kz[i] * sin(th[izp] - t_0) + Kz[izm] * sin(th[izm] - t_0);
            }
        }
    }

    double hdt = 0.5 * dt;
    int x0m = (x0 == 0) ? Nx - 1 : x0 - 1;
    int x0p = (x0 + 1 == Nx) ? 0 : x0 + 1;
    for (int step = 0; step <= n_steps; ++step) {
        double t = t0 + (double)step * dt;
        /* Check source-bond energy on the 6 bonds incident to (x0, 0, 0) */
        size_t o = (size_t)x0 * sx;
        double to = th[o];
        double se = Kx[o] * (1.0 - cos(th[(size_t)x0p * sx] - to))
                  + Kx[(size_t)x0m * sx] * (1.0 - cos(to - th[(size_t)x0m * sx]))
                  + Ky[o] * (1.0 - cos(th[o + sy] - to))
                  + Ky[o + (size_t)(Ny - 1) * sy] * (1.0 - cos(to - th[o + (size_t)(Ny - 1) * sy]))
                  + Kz[o] * (1.0 - cos(th[o + 1] - to))
                  + Kz[o + (size_t)(Nz - 1)] * (1.0 - cos(to - th[o + (size_t)(Nz - 1)]));
        if (se > max_src_e) max_src_e = se;

        /* Check exact odd-odd parity on sample steps */
        if (step % 25 == 0 || step == n_steps) {
            for (int x = 0; x < Nx; ++x) {
                size_t bx = (size_t)x * sx;
                for (int y = 0; y < Ny; ++y) {
                    int ny = (Ny - y) % Ny;
                    for (int z = 0; z < Nz; ++z) {
                        int nz = (Nz - z) % Nz;
                        double v = th[bx + (size_t)y * sy + (size_t)z];
                        double ey = fabs(v + th[bx + (size_t)ny * sy + (size_t)z]);
                        double ez = fabs(v + th[bx + (size_t)y * sy + (size_t)nz]);
                        if (ey > max_par) max_par = ey;
                        if (ez > max_par) max_par = ez;
                    }
                }
            }
        }

        /* Accumulate 4-quadrant signed radial centroid (|y|+|z|)/sqrt(2) across all 4 quadrants */
        for (int pl = 0; pl < 3; ++pl) {
            int ix = plane_ix[pl];
            int ixp = (ix + 1 == Nx) ? 0 : ix + 1;
            size_t bx = (size_t)ix * sx, bxp = (size_t)ixp * sx;
            double j_sum = 0.0, jy_sum = 0.0;
            for (int y = 0; y < Ny; ++y) {
                int dy = (y <= Ny_q) ? y : (Ny - y);
                size_t by = (size_t)y * sy;
                for (int z = 0; z < Nz; ++z) {
                    int dz = (z <= Nz_q) ? z : (Nz - z);
                    size_t i0 = bx + by + (size_t)z;
                    size_t i1 = bxp + by + (size_t)z;
                    double j = -0.5 * Kx[i0] * sin(th[i1] - th[i0]) * (p[i0] + p[i1]);
                    j_sum += j;
                    jy_sum += ((double)(dy + dz) * inv_sqrt2) * j;
                }
            }
            S_tot[pl] += j_sum;
            ST[pl]    += t * j_sum;
            SY[pl]    += jy_sum;
        }
        if (step == n_steps) break;

        for (size_t i = 0; i < N; ++i) {
            p[i] += hdt * acc[i];
            th[i] += dt * p[i];
        }
        for (int x = 0; x < Nx; ++x) {
            int xp = (x + 1 == Nx) ? 0 : x + 1, xm = (x == 0) ? Nx - 1 : x - 1;
            for (int y = 0; y < Ny; ++y) {
                int yp = (y + 1 == Ny) ? 0 : y + 1, ym = (y == 0) ? Ny - 1 : y - 1;
                for (int z = 0; z < Nz; ++z) {
                    int zp = (z + 1 == Nz) ? 0 : z + 1, zm = (z == 0) ? Nz - 1 : z - 1;
                    size_t i = (size_t)x * sx + (size_t)y * sy + (size_t)z;
                    size_t ixp = (size_t)xp * sx + (size_t)y * sy + (size_t)z;
                    size_t ixm = (size_t)xm * sx + (size_t)y * sy + (size_t)z;
                    size_t iyp = (size_t)x * sx + (size_t)yp * sy + (size_t)z;
                    size_t iym = (size_t)x * sx + (size_t)ym * sy + (size_t)z;
                    size_t izp = (size_t)x * sx + (size_t)y * sy + (size_t)zp;
                    size_t izm = (size_t)x * sx + (size_t)y * sy + (size_t)zm;
                    double t_0 = th[i];
                    acc[i] = Kx[i] * sin(th[ixp] - t_0) + Kx[ixm] * sin(th[ixm] - t_0)
                           + Ky[i] * sin(th[iyp] - t_0) + Ky[iym] * sin(th[iym] - t_0)
                           + Kz[i] * sin(th[izp] - t_0) + Kz[izm] * sin(th[izm] - t_0);
                }
            }
        }
        for (size_t i = 0; i < N; ++i) {
            p[i] += hdt * acc[i];
        }
    }
    if (th_end_out) memcpy(th_end_out, th, N * sizeof(double));
    *max_parity_err_out = max_par;
    *max_src_energy_out = max_src_e;
    free(th); free(p); free(acc);
    return 0;
}
"""

_LIB = None


def get_c_lib():
    global _LIB
    if _LIB is not None:
        return _LIB
    tmp = tempfile.mkdtemp(prefix="exp107b_c99_")
    c_path = Path(tmp) / "wave_3d_verlet.c"
    so_path = Path(tmp) / "wave_3d_verlet.so"
    c_path.write_text(_C99_SRC)
    subprocess.check_call(["cc", "-O3", "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)])
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    ci = ctypes.c_int
    cd = ctypes.c_double

    lib.run_quarter_verlet.argtypes = [
        ci, ci, ci, dp, dp, dp, dp, dp, cd, cd, ci, ci, ip,
        dp, dp, dp, dp, dp, dp, dp, dp, dp,
    ]
    lib.run_quarter_verlet.restype = ci

    lib.run_quarter_born_exact.argtypes = [
        ci, ci, ci, dp, dp, dp, dp, dp, cd, cd, ci, ip,
        dp, dp, dp, dp, dp, dp,
    ]
    lib.run_quarter_born_exact.restype = ci

    lib.run_quarter_verlet_timedep.argtypes = [
        ci, ci, ci, dp, dp, dp, dp, dp, dp, dp, dp, cd, cd, ci, ip,
        dp, dp, dp, dp, dp, dp,
    ]
    lib.run_quarter_verlet_timedep.restype = ci

    lib.run_full_periodic_verlet.argtypes = [
        ci, ci, ci, ci, dp, dp, dp, dp, dp, cd, cd, ci, ip,
        dp, dp, dp, dp, dp, dp,
    ]
    lib.run_full_periodic_verlet.restype = ci
    _LIB = lib
    return lib


# ==============================================================================
# EXACT FOURIER BACK-PROPAGATED ODD-ODD WAVEPACKET & MAP TRANSFER
# ==============================================================================

def build_focused_packet_quarter(
    Nx: int, Ny_q: int, Nz_q: int,
    kx: float = KX_CARRIER, sigma_x: float = SIGMA_X,
    sigma_w: float = SIGMA_W, b: float = IMPACT_B,
    amp: float = AMP_PRIM, dt: float = DT_PRIM, t0: float = T_START,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Construct exact odd-odd 4-lobe wavepacket focused at t=0 (forward-moving modes q_x > 0 only)
    and back-propagate analytically to t0 using the exact discrete Velocity-Verlet dispersion:
        omega_V(k) = (2/dt) * arcsin(dt * omega(k) / 2),
    with centered Velocity-Verlet velocity factor -i * sin(omega_V * dt) / dt.
    Returns padded (Nx, Ny_q+1, Nz_q+1) arrays (th_t0, p_t0, th_focus_fwd)."""
    x0 = Nx // 2
    xs = (np.arange(Nx) - x0).astype(np.float64)
    ys = np.arange(1, Ny_q, dtype=np.float64)
    zs = np.arange(1, Nz_q, dtype=np.float64)

    gx = np.exp(-0.5 * (xs / sigma_x) ** 2) * np.exp(1j * kx * xs)
    gy = np.exp(-0.5 * ((ys - b) / sigma_w) ** 2) - np.exp(-0.5 * ((ys + b) / sigma_w) ** 2)
    gz = np.exp(-0.5 * ((zs - b) / sigma_w) ** 2) - np.exp(-0.5 * ((zs + b) / sigma_w) ** 2)
    psi0 = amp * gx[:, None, None] * gy[None, :, None] * gz[None, None, :]

    # Transform to exact discrete eigenbasis: FFT along x, ortho DST-I along y and z
    psi_k = np.fft.fft(psi0, axis=0)
    psi_k = sp_fft.dstn(psi_k, type=1, axes=(1, 2), norm="ortho")

    qx = 2.0 * math.pi * np.fft.fftfreq(Nx)
    ky = math.pi * np.arange(1, Ny_q, dtype=np.float64) / float(Ny_q)
    kz = math.pi * np.arange(1, Nz_q, dtype=np.float64) / float(Nz_q)

    # Project strictly onto forward-moving modes 0 < qx < pi (zero backward twin wave!)
    fwd_mask = (qx > 1e-12) & (qx < math.pi - 1e-12)
    psi_k[~fwd_mask, :, :] = 0.0

    # Exact homogeneous lattice dispersion & discrete Velocity-Verlet dispersion (K_inf = 1)
    w2 = 4.0 * (
        np.sin(0.5 * qx)[:, None, None] ** 2
        + np.sin(0.5 * ky)[None, :, None] ** 2
        + np.sin(0.5 * kz)[None, None, :] ** 2
    )
    w = np.sqrt(w2)
    arg = 0.5 * dt * w
    assert float(np.max(arg)) < 0.999, "Verlet dispersion unstable for given dt"
    w_v = (2.0 / dt) * np.arcsin(arg)

    phase_t0 = np.exp(-1j * w_v * t0)
    vel_fac = (-1j * np.sin(w_v * dt) / dt)

    def _inv(arr_k: np.ndarray) -> np.ndarray:
        tmp = sp_fft.idstn(arr_k, type=1, axes=(1, 2), norm="ortho")
        return np.real(np.fft.ifft(tmp, axis=0))

    th_t0_int = _inv(psi_k * phase_t0)
    p_t0_int  = _inv(psi_k * phase_t0 * vel_fac)
    th_f_int  = _inv(psi_k)

    th_t0 = np.zeros((Nx, Ny_q + 1, Nz_q + 1), dtype=np.float64)
    p_t0  = np.zeros((Nx, Ny_q + 1, Nz_q + 1), dtype=np.float64)
    th_f  = np.zeros((Nx, Ny_q + 1, Nz_q + 1), dtype=np.float64)
    th_t0[:, 1:Ny_q, 1:Nz_q] = th_t0_int
    p_t0[:,  1:Ny_q, 1:Nz_q] = p_t0_int
    th_f[:,  1:Ny_q, 1:Nz_q] = th_f_int
    return th_t0, p_t0, th_f


def expand_quarter_to_full_periodic(arr_q: np.ndarray) -> np.ndarray:
    """Expand odd-odd quarter field (Nx, Ny_q+1, Nz_q+1) to full periodic (Nx, 2*Ny_q, 2*Nz_q)."""
    Nx, Ny1, Nz1 = arr_q.shape
    Ny_q, Nz_q = Ny1 - 1, Nz1 - 1
    Ny, Nz = 2 * Ny_q, 2 * Nz_q
    full = np.zeros((Nx, Ny, Nz), dtype=np.float64)
    for y in range(1, Ny_q):
        for z in range(1, Nz_q):
            v = arr_q[:, y, z]
            full[:, y, z] = v
            full[:, Ny - y, z] = -v
            full[:, y, Nz - z] = -v
            full[:, Ny - y, Nz - z] = v
    return full


def transfer_dK_to_quarter_grid(
    dK_box: np.ndarray, K_inf: float,
    Nx: int, Ny_q: int, Nz_q: int, R_cut: float, sign: float = -1.0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, dict[str, float]]:
    """Embed native periodic L^3x3 depression map dK_box (positive depression K_inf - K)
    into normalized quarter stiffness arrays (Kx, Ky, Kz) = 1 + sign * w(r_mid) * dK / K_inf
    using a smooth 1-site raised-cosine taper on [R_cut - 1, R_cut].
    sign = -1.0 -> living depressed well (K < 1); sign = +1.0 -> sign-flipped anti-well (K > 1).
    STRICTLY NO fitted-Yukawa tail filling beyond native L/2!"""
    L = dK_box.shape[0]
    assert dK_box.shape == (L, L, L, 3)
    assert R_cut <= L / 2.0 - 0.25, f"R_cut={R_cut} exceeds safe native L={L} interior!"

    x0 = Nx // 2
    Ny1, Nz1 = Ny_q + 1, Nz_q + 1
    Kx = np.ones((Nx, Ny1, Nz1), dtype=np.float64)
    Ky = np.ones((Nx, Ny1, Nz1), dtype=np.float64)
    Kz = np.ones((Nx, Ny1, Nz1), dtype=np.float64)

    rmax_int = int(math.ceil(R_cut)) + 1
    inv_K = sign / float(K_inf)

    def _taper(r: float) -> float:
        if r <= R_cut - 1.0:
            return 1.0
        if r >= R_cut:
            return 0.0
        return 0.5 * (1.0 + math.cos(math.pi * (r - (R_cut - 1.0))))

    # Accumulate exact full-box mean K over all 3 * Nx * (2*Ny_q) * (2*Nz_q) bonds
    # (weighted by multiplicity in the 4 quadrants)
    sum_dK_norm_full = 0.0
    n_bonds_full = 3 * Nx * (2 * Ny_q) * (2 * Nz_q)

    for rx in range(-rmax_int, rmax_int + 1):
        ix = (x0 + rx) % Nx
        lx = rx % L
        for ry in range(0, min(rmax_int + 1, Ny_q + 1)):
            ly = ry % L
            for rz in range(0, min(rmax_int + 1, Nz_q + 1)):
                lz = rz % L
                # d=0: x-bond from (rx, ry, rz) -> (rx+1, ry, rz), mid = (rx+0.5, ry, rz)
                r0 = math.sqrt((rx + 0.5) ** 2 + ry * ry + rz * rz)
                if r0 < R_cut:
                    w = _taper(r0)
                    dv = w * inv_K * float(dK_box[lx, ly, lz, 0])
                    Kx[ix, ry, rz] = 1.0 + dv
                    mult = (1 if (ry == 0 or ry == Ny_q) else 2) * (1 if (rz == 0 or rz == Nz_q) else 2)
                    sum_dK_norm_full += mult * dv
                # d=1: y-bond from (rx, ry, rz) -> (rx, ry+1, rz), mid = (rx, ry+0.5, rz)
                if ry < Ny_q:
                    r1 = math.sqrt(rx * rx + (ry + 0.5) ** 2 + rz * rz)
                    if r1 < R_cut:
                        w = _taper(r1)
                        dv = w * inv_K * float(dK_box[lx, ly, lz, 1])
                        Ky[ix, ry, rz] = 1.0 + dv
                        mult = 2 * (1 if (rz == 0 or rz == Nz_q) else 2)
                        sum_dK_norm_full += mult * dv
                # d=2: z-bond from (rx, ry, rz) -> (rx, ry, rz+1), mid = (rx, ry, rz+0.5)
                if rz < Nz_q:
                    r2 = math.sqrt(rx * rx + ry * ry + (rz + 0.5) ** 2)
                    if r2 < R_cut:
                        w = _taper(r2)
                        dv = w * inv_K * float(dK_box[lx, ly, lz, 2])
                        Kz[ix, ry, rz] = 1.0 + dv
                        mult = 2 * (1 if (ry == 0 or ry == Ny_q) else 2)
                        sum_dK_norm_full += mult * dv

    K_min = float(min(np.min(Kx), np.min(Ky), np.min(Kz)))
    K_max = float(max(np.max(Kx), np.max(Ky), np.max(Kz)))
    K_mean_box = 1.0 + sum_dK_norm_full / float(n_bonds_full)
    return Kx, Ky, Kz, {"K_min": K_min, "K_max": K_max, "K_mean_full_box": K_mean_box}


def transfer_dK_to_full_periodic(
    dK_box: np.ndarray, K_inf: float,
    Nx: int, Ny: int, Nz: int, R_cut: float,
    zero_core: bool = False,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Transfer raw (possibly UNPROJECTED!) L^3x3 depression map into full periodic (Nx, Ny, Nz)
    arrays centered at (x0, 0, 0) for B0 exact parity/core-only checks and unprojected residual check."""
    L = dK_box.shape[0]
    x0 = Nx // 2
    Kx = np.ones((Nx, Ny, Nz), dtype=np.float64)
    Ky = np.ones((Nx, Ny, Nz), dtype=np.float64)
    Kz = np.ones((Nx, Ny, Nz), dtype=np.float64)
    rmax_int = int(math.ceil(R_cut)) + 1
    inv_K = -1.0 / float(K_inf)

    def _taper(r: float) -> float:
        if r <= R_cut - 1.0:
            return 1.0
        if r >= R_cut:
            return 0.0
        return 0.5 * (1.0 + math.cos(math.pi * (r - (R_cut - 1.0))))

    core_set = {
        (0, 0, 0, 0), (-1, 0, 0, 0),
        (0, 0, 0, 1), (0, -1, 0, 1),
        (0, 0, 0, 2), (0, 0, -1, 2),
    }

    for rx in range(-rmax_int, rmax_int + 1):
        ix = (x0 + rx) % Nx
        lx = rx % L
        for ry in range(-rmax_int, rmax_int + 1):
            iy = ry % Ny
            ly = ry % L
            for rz in range(-rmax_int, rmax_int + 1):
                iz = rz % Nz
                lz = rz % L
                for d, (mx, my, mz) in ((0, (rx + 0.5, ry, rz)), (1, (rx, ry + 0.5, rz)), (2, (rx, ry, rz + 0.5))):
                    if zero_core and (rx, ry, rz, d) in core_set:
                        continue
                    r = math.sqrt(mx * mx + my * my + mz * mz)
                    if r < R_cut:
                        val = 1.0 + _taper(r) * inv_K * float(dK_box[lx, ly, lz, d])
                        if d == 0:
                            Kx[ix, iy, iz] = val
                        elif d == 1:
                            Ky[ix, iy, iz] = val
                        else:
                            Kz[ix, iy, iz] = val
    return Kx, Ky, Kz


def observables_from_integrals(S: list[float], ST: list[float], SY: list[float]) -> dict[str, float]:
    T = [ST[i] / S[i] for i in range(3)]
    Y = [SY[i] / S[i] for i in range(3)]
    return {
        "S_in": S[0], "S_6p5": S[1], "S_12p5": S[2],
        "T_in": T[0], "T_6p5": T[1], "T_12p5": T[2],
        "Y_in": Y[0], "Y_6p5": Y[1], "Y_12p5": Y[2],
        "transit_T": T[2] - T[0],
        "outgoing_slope": (Y[2] - Y[1]) / 6.0,
        "transmitted_flux_ratio": S[2] / S[0],
    }


def eval_quarter_arm(
    th0: np.ndarray, p0: np.ndarray,
    Kx: np.ndarray, Ky: np.ndarray, Kz: np.ndarray,
    dt: float = DT_PRIM, t0: float = T_START, t_end: float = T_END,
    linear_mode: int = 0,
) -> dict[str, Any]:
    lib = get_c_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    Nx, Ny1, Nz1 = th0.shape
    Ny_q, Nz_q = Ny1 - 1, Nz1 - 1
    x0 = Nx // 2
    n_steps = int(round((t_end - t0) / dt))
    planes = (ctypes.c_int * 3)(x0 - 10, x0 + 6, x0 + 12)

    S_tot = (ctypes.c_double * 3)()
    S_pos = (ctypes.c_double * 3)()
    S_neg = (ctypes.c_double * 3)()
    ST = (ctypes.c_double * 3)()
    SY = (ctypes.c_double * 3)()
    H0, drift, bnd = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()

    lib.run_quarter_verlet(
        Nx, Ny_q, Nz_q,
        np.ascontiguousarray(th0).ctypes.data_as(dp),
        np.ascontiguousarray(p0).ctypes.data_as(dp),
        np.ascontiguousarray(Kx).ctypes.data_as(dp),
        np.ascontiguousarray(Ky).ctypes.data_as(dp),
        np.ascontiguousarray(Kz).ctypes.data_as(dp),
        t0, dt, n_steps, linear_mode, planes,
        S_tot, S_pos, S_neg, ST, SY,
        ctypes.byref(H0), ctypes.byref(drift), ctypes.byref(bnd), None,
    )
    S_l = [float(S_tot[i]) for i in range(3)]
    ST_l = [float(ST[i]) for i in range(3)]
    SY_l = [float(SY[i]) for i in range(3)]
    Sp_l = [float(S_pos[i]) for i in range(3)]
    Sn_l = [float(S_neg[i]) for i in range(3)]
    obs = observables_from_integrals(S_l, ST_l, SY_l)
    obs.update({
        "raw_S": S_l, "raw_ST": ST_l, "raw_SY": SY_l,
        "backflow_ratio_planes": [abs(Sn_l[i]) / max(Sp_l[i], 1e-30) for i in range(3)],
        "H0": float(H0.value),
        "max_rel_H_drift": float(drift.value),
        "max_outer_boundary_energy_frac": float(bnd.value),
    })
    return obs


def eval_quarter_born(
    th0: np.ndarray, p0: np.ndarray,
    Kx: np.ndarray, Ky: np.ndarray, Kz: np.ndarray,
    dt: float = DT_PRIM, t0: float = T_START, t_end: float = T_END,
) -> dict[str, Any]:
    lib = get_c_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    Nx, Ny1, Nz1 = th0.shape
    Ny_q, Nz_q = Ny1 - 1, Nz1 - 1
    x0 = Nx // 2
    n_steps = int(round((t_end - t0) / dt))
    planes = (ctypes.c_int * 3)(x0 - 10, x0 + 6, x0 + 12)

    S0 = (ctypes.c_double * 3)(); ST0 = (ctypes.c_double * 3)(); SY0 = (ctypes.c_double * 3)()
    S1 = (ctypes.c_double * 3)(); ST1 = (ctypes.c_double * 3)(); SY1 = (ctypes.c_double * 3)()
    dKx = np.ascontiguousarray(Kx - 1.0)
    dKy = np.ascontiguousarray(Ky - 1.0)
    dKz = np.ascontiguousarray(Kz - 1.0)

    lib.run_quarter_born_exact(
        Nx, Ny_q, Nz_q,
        np.ascontiguousarray(th0).ctypes.data_as(dp),
        np.ascontiguousarray(p0).ctypes.data_as(dp),
        dKx.ctypes.data_as(dp), dKy.ctypes.data_as(dp), dKz.ctypes.data_as(dp),
        t0, dt, n_steps, planes, S0, ST0, SY0, S1, ST1, SY1,
    )
    dT_pl = []
    dY_pl = []
    for i in range(3):
        s0, st0, sy0 = float(S0[i]), float(ST0[i]), float(SY0[i])
        s1, st1, sy1 = float(S1[i]), float(ST1[i]), float(SY1[i])
        T0 = st0 / s0
        Y0 = sy0 / s0
        dT_pl.append((st1 - T0 * s1) / s0)
        dY_pl.append((sy1 - Y0 * s1) / s0)
    return {
        "dT_born": dT_pl[2] - dT_pl[0],
        "dalpha_born": (dY_pl[2] - dY_pl[1]) / 6.0,
        "dT_planes": dT_pl,
        "dY_planes": dY_pl,
    }


def compute_eikonal_ray_comparison(dK_box: np.ndarray, K_inf: float, R_cut: float) -> dict[str, float]:
    """Secondary continuum low-frequency eikonal / optical-metric comparison along the lobe ray
    (y = b, z = b), corrected for axial discrete group velocity v_g = cos(k_x / 2) at K_inf = 1."""
    L = dK_box.shape[0]
    vg = math.cos(0.5 * KX_CARRIER)
    # Build site-averaged scalar depression field phi(x,y,z) = (1/6) sum_{e ni site} dK_e / K_inf
    phi = (
        dK_box[:, :, :, 0] + np.roll(dK_box[:, :, :, 0], 1, axis=0)
        + dK_box[:, :, :, 1] + np.roll(dK_box[:, :, :, 1], 1, axis=1)
        + dK_box[:, :, :, 2] + np.roll(dK_box[:, :, :, 2], 1, axis=2)
    ) / (6.0 * K_inf)

    def _sample_phi(x: float, y: float, z: float) -> float:
        r = math.sqrt(x * x + y * y + z * z)
        if r >= R_cut:
            return 0.0
        w = 1.0 if r <= R_cut - 1.0 else 0.5 * (1.0 + math.cos(math.pi * (r - (R_cut - 1.0))))
        # Trilinear interpolation on periodic L^3
        ix, iy, iz = int(math.floor(x)), int(math.floor(y)), int(math.floor(z))
        fx, fy, fz = x - ix, y - iy, z - iz
        val = 0.0
        for dx in (0, 1):
            wx = fx if dx else (1.0 - fx)
            for dy in (0, 1):
                wy = fy if dy else (1.0 - fy)
                for dz in (0, 1):
                    wz = fz if dz else (1.0 - fz)
                    val += wx * wy * wz * float(phi[(ix + dx) % L, (iy + dy) % L, (iz + dz) % L])
        return w * val

    xs = np.linspace(-9.5, 12.5, 441)
    dx = xs[1] - xs[0]
    eps = 0.25
    dT_ray = 0.0
    dalpha_ray = 0.0
    inv_sqrt2 = 1.0 / math.sqrt(2.0)
    for x in xs:
        p_c = _sample_phi(float(x), IMPACT_B, IMPACT_B)
        K_c = max(1.0 - p_c, 0.1)
        dT_ray += ((1.0 / math.sqrt(K_c) - 1.0) / vg) * dx
        # Radial derivative d/dr_perp (0.5 * ln K) along (y+z)/sqrt(2)
        p_p = _sample_phi(float(x), IMPACT_B + eps * inv_sqrt2, IMPACT_B + eps * inv_sqrt2)
        p_m = _sample_phi(float(x), IMPACT_B - eps * inv_sqrt2, IMPACT_B - eps * inv_sqrt2)
        d_lnK_dr = (math.log(max(1.0 - p_p, 0.1)) - math.log(max(1.0 - p_m, 0.1))) / (2.0 * eps)
        # Inward bending: d(alpha)/dx = - d(ln n)/dr = +0.5 * d(ln K)/dr (Wait: n = 1/sqrt(K) -> -dn/dr / n = +0.5 d(ln K)/dr;
        # Wait: since K increases outward (dK/dr > 0), rays bend INWARD toward smaller r (dalpha < 0) => d(alpha)/dx = -0.5 * d(ln K)/dr!)
        dalpha_ray += (-0.5 * d_lnK_dr) * dx
    return {
        "vg_axial": vg,
        "dT_ray_eikonal": dT_ray,
        "dalpha_ray_eikonal": dalpha_ray,
    }


# ==============================================================================
# PART B0 — EXACT PARITY, ZERO SOURCE ENERGY, FULL-VS-QUARTER & VERLET FIXTURES
# ==============================================================================

def run_part_b0_fixtures(in_107a_json: Path, in_107a_npz: Path, clean_tree: bool, repo_root: Path) -> dict[str, Any]:
    t0 = time.perf_counter()
    lib = get_c_lib()
    dp = ctypes.POINTER(ctypes.c_double)

    mod107_sha = sha256_file(MOD107_LEAN) if MOD107_LEAN.exists() else ""
    ok_107a_json, sha_107a_json = verify_sidecar(in_107a_json) if in_107a_json.exists() else (False, "")
    ok_107a_npz, sha_107a_npz = verify_sidecar(in_107a_npz) if in_107a_npz.exists() else (False, "")

    # 1. Exact homogeneous Verlet Fourier back-propagation focus check on 32 x 16 x 16 (quarter)
    Nx_t, Nyq_t, Nzq_t = 32, 16, 16
    dt_t = 0.1
    t_launch = -6.0
    n_to_zero = int(round((0.0 - t_launch) / dt_t))
    th0_t, p0_t, th_foc_exact = build_focused_packet_quarter(
        Nx_t, Nyq_t, Nzq_t, KX_CARRIER, 2.5, 1.5, 2.5, 1e-4, dt_t, t_launch
    )
    ones_t = np.ones_like(th0_t)
    th_at_zero = np.zeros_like(th0_t)
    planes_t = (ctypes.c_int * 3)(Nx_t // 2 - 4, Nx_t // 2 + 2, Nx_t // 2 + 4)
    S1, Sp1, Sn1, ST1, SY1 = [(ctypes.c_double * 3)() for _ in range(5)]
    H0t, drt, bnt = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
    lib.run_quarter_verlet(
        Nx_t, Nyq_t, Nzq_t,
        th0_t.ctypes.data_as(dp), p0_t.ctypes.data_as(dp),
        ones_t.ctypes.data_as(dp), ones_t.ctypes.data_as(dp), ones_t.ctypes.data_as(dp),
        t_launch, dt_t, n_to_zero, 1, planes_t,
        S1, Sp1, Sn1, ST1, SY1,
        ctypes.byref(H0t), ctypes.byref(drt), ctypes.byref(bnt), th_at_zero.ctypes.data_as(dp),
    )
    verlet_focus_rel_err = float(np.max(np.abs(th_at_zero - th_foc_exact)) / np.max(np.abs(th_foc_exact)))

    # 2. Full periodic (32 x 32 x 32) vs Quarter (32 x 16 x 16) nonlinear sine test with:
    #    (a) Uniform Frozen K = 1
    #    (b) Huge Local-CLR core depression (Delta K = 0.5 on ALL 6 origin bonds!)
    #    (c) Cubic-symmetric smooth exterior bowl (Gaussian depression of 0.05)
    th0_full = expand_quarter_to_full_periodic(th0_t)
    p0_full  = expand_quarter_to_full_periodic(p0_t)
    x0_t = Nx_t // 2
    n_steps_t = 120
    ones_f = np.ones((Nx_t, 2 * Nyq_t, 2 * Nzq_t), dtype=np.float64)

    def _run_full(Kx_f, Ky_f, Kz_f):
        Sf, STf, SYf = (ctypes.c_double * 3)(), (ctypes.c_double * 3)(), (ctypes.c_double * 3)()
        mpar, msrc = ctypes.c_double(), ctypes.c_double()
        th_e = np.zeros_like(th0_full)
        lib.run_full_periodic_verlet(
            Nx_t, 2 * Nyq_t, 2 * Nzq_t, x0_t,
            np.ascontiguousarray(th0_full).ctypes.data_as(dp),
            np.ascontiguousarray(p0_full).ctypes.data_as(dp),
            np.ascontiguousarray(Kx_f).ctypes.data_as(dp),
            np.ascontiguousarray(Ky_f).ctypes.data_as(dp),
            np.ascontiguousarray(Kz_f).ctypes.data_as(dp),
            t_launch, dt_t, n_steps_t, planes_t, Sf, STf, SYf,
            ctypes.byref(mpar), ctypes.byref(msrc), th_e.ctypes.data_as(dp),
        )
        return th_e, float(mpar.value), float(msrc.value), [float(Sf[i]) for i in range(3)]

    th_f_froz, par_froz, src_froz, _ = _run_full(ones_f, ones_f, ones_f)

    # Local-CLR core-only: depress ALL 6 origin bonds by 0.5 (huge core defect!)
    Kx_loc, Ky_loc, Kz_loc = ones_f.copy(), ones_f.copy(), ones_f.copy()
    Kx_loc[x0_t, 0, 0] = 0.5; Kx_loc[x0_t - 1, 0, 0] = 0.5
    Ky_loc[x0_t, 0, 0] = 0.5; Ky_loc[x0_t, 2 * Nyq_t - 1, 0] = 0.5
    Kz_loc[x0_t, 0, 0] = 0.5; Kz_loc[x0_t, 0, 2 * Nzq_t - 1] = 0.5
    th_f_loc, par_loc, src_loc, _ = _run_full(Kx_loc, Ky_loc, Kz_loc)
    local_vs_frozen_full_err = float(np.max(np.abs(th_f_loc - th_f_froz)))

    # Smooth cubic-symmetric exterior bowl (L=12 synthetic Gaussian dK)
    L_syn = 12
    syn_dK = np.zeros((L_syn, L_syn, L_syn, 3), dtype=np.float64)
    for ix in range(L_syn):
        dx = ix if ix <= L_syn // 2 else ix - L_syn
        for iy in range(L_syn):
            dy = iy if iy <= L_syn // 2 else iy - L_syn
            for iz in range(L_syn):
                dz = iz if iz <= L_syn // 2 else iz - L_syn
                for d, (mx, my, mz) in ((0, (dx + 0.5, dy, dz)), (1, (dx, dy + 0.5, dz)), (2, (dx, dy, dz + 0.5))):
                    syn_dK[ix, iy, iz, d] = 0.05 * math.exp(-0.25 * (mx * mx + my * my + mz * mz))
    Kx_bq, Ky_bq, Kz_bq, _ = transfer_dK_to_quarter_grid(syn_dK, 1.0, Nx_t, Nyq_t, Nzq_t, 5.5, sign=-1.0)
    Kx_bf, Ky_bf, Kz_bf = transfer_dK_to_full_periodic(syn_dK, 1.0, Nx_t, 2 * Nyq_t, 2 * Nzq_t, 5.5, zero_core=False)
    th_f_bowl, par_bowl, src_bowl, _ = _run_full(Kx_bf, Ky_bf, Kz_bf)
    th_q_bowl = np.zeros_like(th0_t)
    lib.run_quarter_verlet(
        Nx_t, Nyq_t, Nzq_t,
        th0_t.ctypes.data_as(dp), p0_t.ctypes.data_as(dp),
        Kx_bq.ctypes.data_as(dp), Ky_bq.ctypes.data_as(dp), Kz_bq.ctypes.data_as(dp),
        t_launch, dt_t, n_steps_t, 0, planes_t,
        S1, Sp1, Sn1, ST1, SY1, ctypes.byref(H0t), ctypes.byref(drt), ctypes.byref(bnt), th_q_bowl.ctypes.data_as(dp),
    )
    full_vs_quarter_err = float(np.max(np.abs(th_f_bowl[:, :Nyq_t + 1, :Nzq_t + 1] - th_q_bowl)))

    # 3. Deterministic bit-exact replay check
    th_q_bowl2 = np.zeros_like(th0_t)
    lib.run_quarter_verlet(
        Nx_t, Nyq_t, Nzq_t,
        th0_t.ctypes.data_as(dp), p0_t.ctypes.data_as(dp),
        Kx_bq.ctypes.data_as(dp), Ky_bq.ctypes.data_as(dp), Kz_bq.ctypes.data_as(dp),
        t_launch, dt_t, n_steps_t, 0, planes_t,
        S1, Sp1, Sn1, ST1, SY1, ctypes.byref(H0t), ctypes.byref(drt), ctypes.byref(bnt), th_q_bowl2.ctypes.data_as(dp),
    )
    replay_exact = bool(np.array_equal(th_q_bowl, th_q_bowl2))

    # 4. Synthetic Born vs Nonlinear sine check (weak amplitude 1e-4, 0.002 bowl -> < 1% agreement!)
    Kx_w, Ky_w, Kz_w, _ = transfer_dK_to_quarter_grid(0.02 * syn_dK, 1.0, Nx_t, Nyq_t, Nzq_t, 5.5, sign=-1.0)
    obs_fr_t = eval_quarter_arm(th0_t, p0_t, ones_t, ones_t, ones_t, dt_t, t_launch, 6.0, 0)
    obs_wl_t = eval_quarter_arm(th0_t, p0_t, Kx_w, Ky_w, Kz_w, dt_t, t_launch, 6.0, 0)
    born_t = eval_quarter_born(th0_t, p0_t, Kx_w, Ky_w, Kz_w, dt_t, t_launch, 6.0)
    dT_nl_t = obs_wl_t["transit_T"] - obs_fr_t["transit_T"]
    da_nl_t = obs_wl_t["outgoing_slope"] - obs_fr_t["outgoing_slope"]
    born_syn_dT_err = abs(born_t["dT_born"] - dT_nl_t) / max(abs(dT_nl_t), 1e-12)
    born_syn_da_err = abs(born_t["dalpha_born"] - da_nl_t) / max(abs(da_nl_t), 1e-12)

    g1_fix_ok = bool(ok_107a_json and ok_107a_npz and replay_exact and len(mod107_sha) == 64)
    g1_ok = bool(g1_fix_ok and clean_tree)
    g2_ok = bool(
        verlet_focus_rel_err < 1e-12
        and max(par_froz, par_loc, par_bowl) < 1e-15
        and max(src_froz, src_loc, src_bowl) < 1e-30
        and local_vs_frozen_full_err < 1e-15
        and full_vs_quarter_err < 1e-15
        and born_syn_dT_err < 0.02 and born_syn_da_err < 0.02
    )
    print(f"[B0] done in {time.perf_counter()-t0:.2f}s | G1={g1_ok} (clean={clean_tree}, fix={g1_fix_ok}) G2={g2_ok} | "
          f"focus={verlet_focus_rel_err:.2e} par={max(par_froz,par_loc,par_bowl):.2e} srcE={max(src_froz,src_loc,src_bowl):.2e} "
          f"loc_vs_froz={local_vs_frozen_full_err:.2e} fq={full_vs_quarter_err:.2e} born_syn=({born_syn_dT_err*100:.3f}%,{born_syn_da_err*100:.3f}%)",
          flush=True)
    return {
        "elapsed_s": time.perf_counter() - t0,
        "G1_pass": g1_ok,
        "G1_fixtures_only_pass": g1_fix_ok,
        "clean_git_tree": clean_tree,
        "G2_pass": g2_ok,
        "mod107_lean_sha256": mod107_sha,
        "in_107a_json_sidecar_ok": ok_107a_json,
        "in_107a_json_sha256": sha_107a_json,
        "in_107a_npz_sidecar_ok": ok_107a_npz,
        "in_107a_npz_sha256": sha_107a_npz,
        "verlet_backprop_focus_rel_err": verlet_focus_rel_err,
        "max_full_periodic_parity_err": max(par_froz, par_loc, par_bowl),
        "max_source_bond_energy": max(src_froz, src_loc, src_bowl),
        "local_clr_core_vs_frozen_full_err": local_vs_frozen_full_err,
        "full_vs_quarter_bowl_err": full_vs_quarter_err,
        "deterministic_replay_bit_exact": replay_exact,
        "synthetic_born_vs_nonlinear_dT_rel_err": born_syn_dT_err,
        "synthetic_born_vs_nonlinear_dalpha_rel_err": born_syn_da_err,
    }


# ==============================================================================
# PART B1 — TRANSFER-RADIUS CONVERGENCE, BORN BENCHMARK, SENSITIVITIES & WORK
# ==============================================================================

def run_part_b1_convergence_and_sensitivities(npz: Any, th0_p: np.ndarray, p0_p: np.ndarray, froz_prim: dict) -> dict[str, Any]:
    t0 = time.perf_counter()
    dK24_near = npz["L24_near_chA_h0p001_dK_mean_sym"]
    K24_near = float(npz["L24_near_chA_h0p001_K_inf"][0])
    dK32_near = npz["L32_near_chA_h0p001_dK_mean_sym"]
    K32_near = float(npz["L32_near_chA_h0p001_K_inf"][0])
    blk24_near = npz["L24_near_chA_h0p001_dK_blocks_sym"]

    # 1. Native L=24 & L=32 transfer-radius convergence (ZERO Yukawa fill!)
    rcut_jobs = [
        ("L24", 5.5,  dK24_near, K24_near),
        ("L24", 7.5,  dK24_near, K24_near),
        ("L24", 9.5,  dK24_near, K24_near),
        ("L24", 11.5, dK24_near, K24_near),
        ("L32", 9.5,  dK32_near, K32_near),
        ("L32", 11.5, dK32_near, K32_near),
        ("L32", 13.5, dK32_near, K32_near),
        ("L32", 15.5, dK32_near, K32_near),
    ]

    def _rcut_worker(job):
        lbl, rc, dK, Ki = job
        Kx, Ky, Kz, meta = transfer_dK_to_quarter_grid(dK, Ki, NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, rc, sign=-1.0)
        obs = eval_quarter_arm(th0_p, p0_p, Kx, Ky, Kz, DT_PRIM, T_START, T_END, 0)
        dT = obs["transit_T"] - froz_prim["transit_T"]
        da = obs["outgoing_slope"] - froz_prim["outgoing_slope"]
        return f"{lbl}_R{rc:.1f}", {"L_src": lbl, "R_cut": rc, "dT": dT, "dalpha": da, "meta": meta, "obs": obs}

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        rcut_res = dict(ex.map(_rcut_worker, rcut_jobs))

    for k, v in rcut_res.items():
        print(f"[B1 rcut {k:10s}] dT={v['dT']:+.6e} dalpha={v['dalpha']:+.6e} drift={v['obs']['max_rel_H_drift']:.2e}", flush=True)

    # Check convergence: L24 R=9.5 vs R=11.5 AND L32 R=11.5 vs R=15.5 AND L24 vs L32 at R=11.5
    def _rel(a: float, b: float) -> float:
        return abs(a - b) / max(abs(b), 1e-15)

    conv_metrics = {
        "L24_R9p5_vs_R11p5_dT_rel": _rel(rcut_res["L24_R9.5"]["dT"], rcut_res["L24_R11.5"]["dT"]),
        "L24_R9p5_vs_R11p5_da_rel": _rel(rcut_res["L24_R9.5"]["dalpha"], rcut_res["L24_R11.5"]["dalpha"]),
        "L32_R11p5_vs_R15p5_dT_rel": _rel(rcut_res["L32_R11.5"]["dT"], rcut_res["L32_R15.5"]["dT"]),
        "L32_R11p5_vs_R15p5_da_rel": _rel(rcut_res["L32_R11.5"]["dalpha"], rcut_res["L32_R15.5"]["dalpha"]),
        "L32_R13p5_vs_R15p5_dT_rel": _rel(rcut_res["L32_R13.5"]["dT"], rcut_res["L32_R15.5"]["dT"]),
        "L32_R13p5_vs_R15p5_da_rel": _rel(rcut_res["L32_R13.5"]["dalpha"], rcut_res["L32_R15.5"]["dalpha"]),
        "L24_vs_L32_at_R11p5_dT_rel": _rel(rcut_res["L24_R11.5"]["dT"], rcut_res["L32_R11.5"]["dT"]),
        "L24_vs_L32_at_R11p5_da_rel": _rel(rcut_res["L24_R11.5"]["dalpha"], rcut_res["L32_R11.5"]["dalpha"]),
    }

    # 2. Independent exact discrete Born benchmark + secondary ray-eikonal integral on L=24 R=11.5 & L=32 R=15.5
    Kx24, Ky24, Kz24, _ = transfer_dK_to_quarter_grid(dK24_near, K24_near, NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, R_CUT_PRIM, sign=-1.0)
    Kx32, Ky32, Kz32, _ = transfer_dK_to_quarter_grid(dK32_near, K32_near, NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, 15.5, sign=-1.0)
    born24 = eval_quarter_born(th0_p, p0_p, Kx24, Ky24, Kz24, DT_PRIM, T_START, T_END)
    born32 = eval_quarter_born(th0_p, p0_p, Kx32, Ky32, Kz32, DT_PRIM, T_START, T_END)
    ray24  = compute_eikonal_ray_comparison(dK24_near, K24_near, R_CUT_PRIM)
    born_cmp = {
        "L24_R11p5": {
            "dT_nonlinear": rcut_res["L24_R11.5"]["dT"], "dT_born": born24["dT_born"],
            "dT_rel_err": _rel(born24["dT_born"], rcut_res["L24_R11.5"]["dT"]),
            "dalpha_nonlinear": rcut_res["L24_R11.5"]["dalpha"], "dalpha_born": born24["dalpha_born"],
            "dalpha_rel_err": _rel(born24["dalpha_born"], rcut_res["L24_R11.5"]["dalpha"]),
            "ray_eikonal_secondary": ray24,
        },
        "L32_R15p5": {
            "dT_nonlinear": rcut_res["L32_R15.5"]["dT"], "dT_born": born32["dT_born"],
            "dT_rel_err": _rel(born32["dT_born"], rcut_res["L32_R15.5"]["dT"]),
            "dalpha_nonlinear": rcut_res["L32_R15.5"]["dalpha"], "dalpha_born": born32["dalpha_born"],
            "dalpha_rel_err": _rel(born32["dalpha_born"], rcut_res["L32_R15.5"]["dalpha"]),
        },
    }
    print(f"[B1 Born L24] dT_err={born_cmp['L24_R11p5']['dT_rel_err']*100:.3f}% da_err={born_cmp['L24_R11p5']['dalpha_rel_err']*100:.3f}% | "
          f"ray(dT={ray24['dT_ray_eikonal']:+.4e}, da={ray24['dalpha_ray_eikonal']:+.4e})", flush=True)

    # 3. Sensitivities (G5): Step-halving dt=0.05, Amplitudes A=1e-5 & 1e-3, Larger box 160x120x120
    ones_p = np.ones_like(th0_p)
    base_dT = rcut_res["L24_R11.5"]["dT"]
    base_da = rcut_res["L24_R11.5"]["dalpha"]

    # Step halving dt = 0.05
    th0_dt, p0_dt, _ = build_focused_packet_quarter(NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, dt=0.05)
    froz_dt = eval_quarter_arm(th0_dt, p0_dt, ones_p, ones_p, ones_p, 0.05, T_START, T_END, 0)
    live_dt = eval_quarter_arm(th0_dt, p0_dt, Kx24, Ky24, Kz24, 0.05, T_START, T_END, 0)
    dT_dt, da_dt = live_dt["transit_T"] - froz_dt["transit_T"], live_dt["outgoing_slope"] - froz_dt["outgoing_slope"]

    # Amplitudes 1e-5 and 1e-3
    amp_res = {}
    for albl, aval in (("A1e-5", 1e-5), ("A1e-3", 1e-3)):
        scale = aval / AMP_PRIM
        fr_a = eval_quarter_arm(th0_p * scale, p0_p * scale, ones_p, ones_p, ones_p, DT_PRIM, T_START, T_END, 0)
        lv_a = eval_quarter_arm(th0_p * scale, p0_p * scale, Kx24, Ky24, Kz24, DT_PRIM, T_START, T_END, 0)
        dTa = lv_a["transit_T"] - fr_a["transit_T"]
        daa = lv_a["outgoing_slope"] - fr_a["outgoing_slope"]
        amp_res[albl] = {
            "amp": aval, "dT": dTa, "dalpha": daa,
            "dT_rel_diff": _rel(dTa, base_dT), "dalpha_rel_diff": _rel(daa, base_da),
        }

    # Larger box 160 x 120 x 120 (quarter 160 x 60 x 60)
    Nx_b, Nyq_b, Nzq_b = 160, 60, 60
    th0_b, p0_b, _ = build_focused_packet_quarter(Nx_b, Nyq_b, Nzq_b, dt=DT_PRIM)
    ones_b = np.ones_like(th0_b)
    Kx_b, Ky_b, Kz_b, _ = transfer_dK_to_quarter_grid(dK24_near, K24_near, Nx_b, Nyq_b, Nzq_b, R_CUT_PRIM, sign=-1.0)
    fr_b = eval_quarter_arm(th0_b, p0_b, ones_b, ones_b, ones_b, DT_PRIM, T_START, T_END, 0)
    lv_b = eval_quarter_arm(th0_b, p0_b, Kx_b, Ky_b, Kz_b, DT_PRIM, T_START, T_END, 0)
    dT_b, da_b = lv_b["transit_T"] - fr_b["transit_T"], lv_b["outgoing_slope"] - fr_b["outgoing_slope"]

    sens = {
        "step_halving_dt0p05": {
            "dT": dT_dt, "dalpha": da_dt,
            "dT_rel_diff": _rel(dT_dt, base_dT), "dalpha_rel_diff": _rel(da_dt, base_da),
        },
        "amplitudes": amp_res,
        "larger_box_160x120x120": {
            "dT": dT_b, "dalpha": da_b,
            "dT_rel_diff": _rel(dT_b, base_dT), "dalpha_rel_diff": _rel(da_b, base_da),
        },
    }
    print(f"[B1 sens] dt0.05=({sens['step_halving_dt0p05']['dT_rel_diff']*100:.2f}%,{sens['step_halving_dt0p05']['dalpha_rel_diff']*100:.2f}%) | "
          f"A1e-3=({amp_res['A1e-3']['dT_rel_diff']*100:.2f}%,{amp_res['A1e-3']['dalpha_rel_diff']*100:.2f}%) | "
          f"box160=({sens['larger_box_160x120x120']['dT_rel_diff']*100:.2f}%,{sens['larger_box_160x120x120']['dalpha_rel_diff']*100:.2f}%)", flush=True)

    # 4. Continued-CLR Time-Dependent Background & Exact Discrete Work Accounting (G6)
    #    Smoothly transition between two independent 107A near living blocks (b=0 -> b=1) during wave passage
    #    and compare to their exact time-midpoint stationary average 0.5*(b0 + b1)!
    KxA, KyA, KzA, _ = transfer_dK_to_quarter_grid(blk24_near[0], K24_near, NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, R_CUT_PRIM, sign=-1.0)
    KxB, KyB, KzB, _ = transfer_dK_to_quarter_grid(blk24_near[1], K24_near, NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, R_CUT_PRIM, sign=-1.0)
    KxM = 0.5 * (KxA + KxB); KyM = 0.5 * (KyA + KyB); KzM = 0.5 * (KzA + KzB)
    obs_mid = eval_quarter_arm(th0_p, p0_p, KxM, KyM, KzM, DT_PRIM, T_START, T_END, 0)
    dT_mid = obs_mid["transit_T"] - froz_prim["transit_T"]
    da_mid = obs_mid["outgoing_slope"] - froz_prim["outgoing_slope"]

    lib = get_c_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    x0 = NX_PRIM // 2
    n_steps = int(round((T_END - T_START) / DT_PRIM))
    planes = (ctypes.c_int * 3)(x0 - 10, x0 + 6, x0 + 12)
    St, STt, SYt = (ctypes.c_double * 3)(), (ctypes.c_double * 3)(), (ctypes.c_double * 3)()
    H0w, Hfw, Wtot = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
    lib.run_quarter_verlet_timedep(
        NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM,
        np.ascontiguousarray(th0_p).ctypes.data_as(dp), np.ascontiguousarray(p0_p).ctypes.data_as(dp),
        np.ascontiguousarray(KxA).ctypes.data_as(dp), np.ascontiguousarray(KyA).ctypes.data_as(dp), np.ascontiguousarray(KzA).ctypes.data_as(dp),
        np.ascontiguousarray(KxB).ctypes.data_as(dp), np.ascontiguousarray(KyB).ctypes.data_as(dp), np.ascontiguousarray(KzB).ctypes.data_as(dp),
        T_START, DT_PRIM, n_steps, planes, St, STt, SYt,
        ctypes.byref(H0w), ctypes.byref(Hfw), ctypes.byref(Wtot),
    )
    obs_td = observables_from_integrals([float(St[i]) for i in range(3)], [float(STt[i]) for i in range(3)], [float(SYt[i]) for i in range(3)])
    dT_td = obs_td["transit_T"] - froz_prim["transit_T"]
    da_td = obs_td["outgoing_slope"] - froz_prim["outgoing_slope"]
    dH_obs = float(Hfw.value) - float(H0w.value)
    work_balance_rel_err = abs(dH_obs - float(Wtot.value)) / float(H0w.value)
    timedep_check = {
        "H0": float(H0w.value), "Hf": float(Hfw.value),
        "dH_observed": dH_obs, "dH_discrete_work": float(Wtot.value),
        "work_balance_rel_err": work_balance_rel_err,
        "dT_timedep": dT_td, "dT_midpoint_static": dT_mid,
        "dT_rel_diff_vs_midpoint": _rel(dT_td, dT_mid),
        "dalpha_timedep": da_td, "dalpha_midpoint_static": da_mid,
        "dalpha_rel_diff_vs_midpoint": _rel(da_td, da_mid),
    }
    print(f"[B1 timedep] work_err={work_balance_rel_err:.2e} | dT_diff={timedep_check['dT_rel_diff_vs_midpoint']*100:.2f}% "
          f"da_diff={timedep_check['dalpha_rel_diff_vs_midpoint']*100:.2f}%", flush=True)

    # 5. Unprojected noisy raw ensemble-mean map full-periodic residual sensitivity (Astra §4.1)
    #    Run on 96 x 64 x 64 full periodic with raw unprojected dK_mean_raw (with vs without core zeroed)
    Nx_u, Ny_u, Nz_u = 96, 64, 64
    th0_uq, p0_uq, _ = build_focused_packet_quarter(Nx_u, Ny_u // 2, Nz_u // 2, dt=DT_PRIM, t0=-24.0)
    th0_uf = expand_quarter_to_full_periodic(th0_uq)
    p0_uf  = expand_quarter_to_full_periodic(p0_uq)
    dK24_raw = npz["L24_near_chA_h0p001_dK_mean_raw"]
    ones_uf = np.ones((Nx_u, Ny_u, Nz_u), dtype=np.float64)
    pl_u = (ctypes.c_int * 3)(Nx_u // 2 - 10, Nx_u // 2 + 6, Nx_u // 2 + 12)
    n_st_u = int(round((34.0 - (-24.0)) / DT_PRIM))

    def _run_u(Kx_u, Ky_u, Kz_u):
        Su, STu, SYu = (ctypes.c_double * 3)(), (ctypes.c_double * 3)(), (ctypes.c_double * 3)()
        mp_u, ms_u = ctypes.c_double(), ctypes.c_double()
        lib.run_full_periodic_verlet(
            Nx_u, Ny_u, Nz_u, Nx_u // 2,
            np.ascontiguousarray(th0_uf).ctypes.data_as(dp), np.ascontiguousarray(p0_uf).ctypes.data_as(dp),
            np.ascontiguousarray(Kx_u).ctypes.data_as(dp), np.ascontiguousarray(Ky_u).ctypes.data_as(dp), np.ascontiguousarray(Kz_u).ctypes.data_as(dp),
            -24.0, DT_PRIM, n_st_u, pl_u, Su, STu, SYu, ctypes.byref(mp_u), ctypes.byref(ms_u), None,
        )
        o = observables_from_integrals([float(Su[i]) for i in range(3)], [float(STu[i]) for i in range(3)], [float(SYu[i]) for i in range(3)])
        o["max_parity_err"] = float(mp_u.value)
        o["max_src_energy"] = float(ms_u.value)
        return o

    u_froz = _run_u(ones_uf, ones_uf, ones_uf)
    Kx_ur1, Ky_ur1, Kz_ur1 = transfer_dK_to_full_periodic(dK24_raw, K24_near, Nx_u, Ny_u, Nz_u, 11.5, zero_core=False)
    Kx_ur0, Ky_ur0, Kz_ur0 = transfer_dK_to_full_periodic(dK24_raw, K24_near, Nx_u, Ny_u, Nz_u, 11.5, zero_core=True)
    u_raw_with_core = _run_u(Kx_ur1, Ky_ur1, Kz_ur1)
    u_raw_no_core   = _run_u(Kx_ur0, Ky_ur0, Kz_ur0)
    dT_uc1 = u_raw_with_core["transit_T"] - u_froz["transit_T"]
    dT_uc0 = u_raw_no_core["transit_T"] - u_froz["transit_T"]
    da_uc1 = u_raw_with_core["outgoing_slope"] - u_froz["outgoing_slope"]
    da_uc0 = u_raw_no_core["outgoing_slope"] - u_froz["outgoing_slope"]
    unprojected_check = {
        "dT_raw_with_core": dT_uc1, "dT_raw_core_removed": dT_uc0,
        "dT_core_residual_rel": _rel(dT_uc1, dT_uc0),
        "dalpha_raw_with_core": da_uc1, "dalpha_raw_core_removed": da_uc0,
        "dalpha_core_residual_rel": _rel(da_uc1, da_uc0),
        "max_parity_leak_unprojected": u_raw_with_core["max_parity_err"],
        "max_src_energy_unprojected": u_raw_with_core["max_src_energy"],
    }
    print(f"[B1 unprojected] core_res=({unprojected_check['dT_core_residual_rel']*100:.4f}%,{unprojected_check['dalpha_core_residual_rel']*100:.4f}%) "
          f"srcE={unprojected_check['max_src_energy_unprojected']:.2e}", flush=True)

    return {
        "elapsed_s": time.perf_counter() - t0,
        "transfer_radius_scan": rcut_res,
        "convergence_metrics": conv_metrics,
        "born_benchmark_ensemble": born_cmp,
        "sensitivities": sens,
        "continued_clr_timedep_work": timedep_check,
        "unprojected_core_residual_check": unprojected_check,
    }


# ==============================================================================
# PART B2 — 16-BLOCK MATCHED-CONTROL PRODUCTION (NEAR, FAR, MEAN-MATCHED, ANTI, BORN)
# ==============================================================================

def run_part_b2_16block_production(npz: Any, th0_p: np.ndarray, p0_p: np.ndarray, froz_prim: dict) -> dict[str, Any]:
    t0 = time.perf_counter()
    blk_near = npz["L24_near_chA_h0p001_dK_blocks_sym"]
    K_near   = float(npz["L24_near_chA_h0p001_K_inf"][0])
    blk_far  = npz["L24_far_chA_h0p001_dK_blocks_sym"]
    K_far    = float(npz["L24_far_chA_h0p001_K_inf"][0])
    n_blocks = int(blk_near.shape[0])
    assert n_blocks == 16 and blk_far.shape[0] == 16

    def _run_block(b: int) -> dict[str, Any]:
        # 1. Near living bowl
        Kx_n, Ky_n, Kz_n, meta_n = transfer_dK_to_quarter_grid(blk_near[b], K_near, NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, R_CUT_PRIM, sign=-1.0)
        obs_near = eval_quarter_arm(th0_p, p0_p, Kx_n, Ky_n, Kz_n, DT_PRIM, T_START, T_END, 0)
        born_near = eval_quarter_born(th0_p, p0_p, Kx_n, Ky_n, Kz_n, DT_PRIM, T_START, T_END)

        # 2. Uniform mean-matched control (exact full-box mean K_mean_full_box)
        Km_val = meta_n["K_mean_full_box"]
        Km_arr = np.full_like(th0_p, Km_val)
        obs_mean = eval_quarter_arm(th0_p, p0_p, Km_arr, Km_arr, Km_arr, DT_PRIM, T_START, T_END, 0)

        # 3. Sign-flipped anti-well control
        Kx_a, Ky_a, Kz_a, meta_a = transfer_dK_to_quarter_grid(blk_near[b], K_near, NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, R_CUT_PRIM, sign=+1.0)
        obs_anti = eval_quarter_arm(th0_p, p0_p, Kx_a, Ky_a, Kz_a, DT_PRIM, T_START, T_END, 0)

        # 4. Far living bowl
        Kx_f, Ky_f, Kz_f, meta_f = transfer_dK_to_quarter_grid(blk_far[b], K_far, NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, R_CUT_PRIM, sign=-1.0)
        obs_far = eval_quarter_arm(th0_p, p0_p, Kx_f, Ky_f, Kz_f, DT_PRIM, T_START, T_END, 0)

        # 5. Local-CLR core-only control: identical to Frozen in odd-odd quarter domain (verified to 0.0 in B0!)
        #    Record exact Frozen raw integrals explicitly for Local-CLR arm.
        def _slim(o):
            return {k: o[k] for k in ("raw_S", "raw_ST", "raw_SY", "transit_T", "outgoing_slope",
                                      "transmitted_flux_ratio", "backflow_ratio_planes",
                                      "max_rel_H_drift", "max_outer_boundary_energy_frac")}

        return {
            "block": b,
            "near_meta": meta_n,
            "anti_meta": meta_a,
            "far_meta": meta_f,
            "near": _slim(obs_near),
            "mean_matched": _slim(obs_mean),
            "anti_well": _slim(obs_anti),
            "far": _slim(obs_far),
            "local_clr": _slim(froz_prim),
            "born_near": born_near,
        }

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        blocks = list(ex.map(_run_block, range(n_blocks)))

    print(f"[B2] completed {n_blocks} matched-control L=24 blocks in {time.perf_counter()-t0:.1f}s", flush=True)
    return {
        "elapsed_s": time.perf_counter() - t0,
        "n_blocks": n_blocks,
        "frozen_primary": {k: froz_prim[k] for k in ("raw_S", "raw_ST", "raw_SY", "transit_T", "outgoing_slope",
                                                     "transmitted_flux_ratio", "backflow_ratio_planes",
                                                     "H0", "max_rel_H_drift", "max_outer_boundary_energy_frac")},
        "blocks": blocks,
    }


# ==============================================================================
# PRIMARY H1-H4 HYPOTHESIS EVALUATION & G8 SERIALIZED RELOAD RECOMPUTATION
# ==============================================================================

def evaluate_107b_hypotheses_from_raw(b2: dict) -> dict[str, Any]:
    """Recompute ALL transit times, outgoing slopes, block contrasts, exact sign tests,
    IUT p-values, and Holm-Bonferroni adjusted p-values STRICTLY from raw detector integrals."""
    def _obs_raw(arm_dict: dict) -> tuple[float, float]:
        S, ST, SY = arm_dict["raw_S"], arm_dict["raw_ST"], arm_dict["raw_SY"]
        T = [ST[i] / S[i] for i in range(3)]
        Y = [SY[i] / S[i] for i in range(3)]
        return T[2] - T[0], (Y[2] - Y[1]) / 6.0

    T_froz, a_froz = _obs_raw(b2["frozen_primary"])

    dT_near_vs_froz, dT_near_vs_loc, dT_near_vs_mean = [], [], []
    inw_near_vs_froz, inw_near_vs_loc, inw_near_vs_mean = [], [], []
    anti_outw, anti_adv = [], []
    near_gt_far_dT, near_gt_far_inw = [], []
    born_inw_sign, born_dT_sign = [], []
    born_dT_rel_errs, born_da_rel_errs = [], []

    for blk in b2["blocks"]:
        Tn, an = _obs_raw(blk["near"])
        Tl, al = _obs_raw(blk["local_clr"])
        Tm, am = _obs_raw(blk["mean_matched"])
        Ta, aa = _obs_raw(blk["anti_well"])
        Tf, af = _obs_raw(blk["far"])

        dTn_f = Tn - T_froz
        dan_f = an - a_froz
        dTf_f = Tf - T_froz
        daf_f = af - a_froz

        dT_near_vs_froz.append(dTn_f)
        dT_near_vs_loc.append(Tn - Tl)
        dT_near_vs_mean.append(Tn - Tm)

        # Inward bending = -(Delta_alpha) > 0
        inw_near_vs_froz.append(-(an - a_froz))
        inw_near_vs_loc.append(-(an - al))
        inw_near_vs_mean.append(-(an - am))

        # Anti-well reversal: outward bending (aa - a_froz > 0) and advance (-(Ta - T_froz) > 0)
        anti_outw.append(aa - a_froz)
        anti_adv.append(-(Ta - T_froz))

        # Near exceeds far in magnitude of inward bending and positive delay
        near_gt_far_inw.append((-dan_f) - (-daf_f))
        near_gt_far_dT.append(dTn_f - dTf_f)

        # Born agreement
        bn = blk["born_near"]
        born_inw_sign.append(-bn["dalpha_born"])
        born_dT_sign.append(bn["dT_born"])
        born_dT_rel_errs.append(abs(bn["dT_born"] - dTn_f) / max(abs(dTn_f), 1e-15))
        born_da_rel_errs.append(abs(bn["dalpha_born"] - dan_f) / max(abs(dan_f), 1e-15))

    h1_c = {
        "near_inward_vs_frozen":       exact_sign_summary(np.array(inw_near_vs_froz)),
        "near_inward_vs_local_clr":    exact_sign_summary(np.array(inw_near_vs_loc)),
        "near_inward_vs_mean_matched": exact_sign_summary(np.array(inw_near_vs_mean)),
    }
    h2_c = {
        "near_delay_vs_frozen":       exact_sign_summary(np.array(dT_near_vs_froz)),
        "near_delay_vs_local_clr":    exact_sign_summary(np.array(dT_near_vs_loc)),
        "near_delay_vs_mean_matched": exact_sign_summary(np.array(dT_near_vs_mean)),
    }
    h3_c = {
        "anti_well_outward_bending":  exact_sign_summary(np.array(anti_outw)),
        "anti_well_time_advance":     exact_sign_summary(np.array(anti_adv)),
    }
    h4_c = {
        "near_gt_far_inward_bending": exact_sign_summary(np.array(near_gt_far_inw)),
        "near_gt_far_excess_delay":   exact_sign_summary(np.array(near_gt_far_dT)),
        "born_inward_sign_positive":  exact_sign_summary(np.array(born_inw_sign)),
        "born_delay_sign_positive":   exact_sign_summary(np.array(born_dT_sign)),
    }

    p_raw_sign = {
        "H1": max(v["p_sign_exact_one_sided"] for v in h1_c.values()),
        "H2": max(v["p_sign_exact_one_sided"] for v in h2_c.values()),
        "H3": max(v["p_sign_exact_one_sided"] for v in h3_c.values()),
        "H4": max(v["p_sign_exact_one_sided"] for v in h4_c.values()),
    }
    p_raw_t = {
        "H1": max(v["p_t_companion_one_sided"] for v in h1_c.values()),
        "H2": max(v["p_t_companion_one_sided"] for v in h2_c.values()),
        "H3": max(v["p_t_companion_one_sided"] for v in h3_c.values()),
        "H4": max(v["p_t_companion_one_sided"] for v in h4_c.values()),
    }
    p_holm_sign = holm_adjust(p_raw_sign)
    p_holm_t = holm_adjust(p_raw_t)

    return {
        "n_blocks": len(b2["blocks"]),
        "alpha": 0.05,
        "p_holm_sign": p_holm_sign,
        "p_holm_t_companion": p_holm_t,
        "born_blockwise_max_rel_err_dT": float(max(born_dT_rel_errs)),
        "born_blockwise_max_rel_err_dalpha": float(max(born_da_rel_errs)),
        "hypotheses": {
            "H1_near_inward_bending_vs_all_3_controls": {
                "p_iu_sign": p_raw_sign["H1"], "p_holm_sign": p_holm_sign["H1"],
                "pass_holm_0p05": bool(p_holm_sign["H1"] < 0.05),
                "p_iu_t_companion": p_raw_t["H1"], "p_holm_t_companion": p_holm_t["H1"],
                "components": h1_c,
            },
            "H2_near_shapiro_delay_vs_all_3_controls": {
                "p_iu_sign": p_raw_sign["H2"], "p_holm_sign": p_holm_sign["H2"],
                "pass_holm_0p05": bool(p_holm_sign["H2"] < 0.05),
                "p_iu_t_companion": p_raw_t["H2"], "p_holm_t_companion": p_holm_t["H2"],
                "components": h2_c,
            },
            "H3_anti_well_reverses_bending_and_delay": {
                "p_iu_sign": p_raw_sign["H3"], "p_holm_sign": p_holm_sign["H3"],
                "pass_holm_0p05": bool(p_holm_sign["H3"] < 0.05),
                "p_iu_t_companion": p_raw_t["H3"], "p_holm_t_companion": p_holm_t["H3"],
                "components": h3_c,
            },
            "H4_near_exceeds_far_and_born_sign_match": {
                "p_iu_sign": p_raw_sign["H4"], "p_holm_sign": p_holm_sign["H4"],
                "pass_holm_0p05": bool(p_holm_sign["H4"] < 0.05),
                "p_iu_t_companion": p_raw_t["H4"], "p_holm_t_companion": p_holm_t["H4"],
                "components": h4_c,
            },
        },
    }


def verify_g8_serialized(json_path: Path) -> dict[str, Any]:
    data = json.loads(json_path.read_text())
    b2 = data["parts"]["b2_16block_matched_controls"]
    stored_h = data["parts"]["b3_primary_hypotheses_holm"]
    re_h = evaluate_107b_hypotheses_from_raw(b2)

    max_err = 0.0
    verdicts_match = True
    for hk in ("H1", "H2", "H3", "H4"):
        max_err = max(max_err,
                      abs(re_h["p_holm_sign"][hk] - stored_h["p_holm_sign"][hk]),
                      abs(re_h["p_holm_t_companion"][hk] - stored_h["p_holm_t_companion"][hk]))
    for hname, hb in re_h["hypotheses"].items():
        sb = stored_h["hypotheses"][hname]
        if hb["pass_holm_0p05"] != sb["pass_holm_0p05"]:
            verdicts_match = False
        for cname, cv in hb["components"].items():
            sc = sb["components"][cname]
            if cv["n_pos"] != sc["n_pos"] or cv["n"] != sc["n"]:
                verdicts_match = False
            max_err = max(max_err, abs(cv["mean"] - sc["mean"]), abs(cv["se"] - sc["se"]),
                          abs(cv["p_sign_exact_one_sided"] - sc["p_sign_exact_one_sided"]))

    return {
        "G8_pass": bool(verdicts_match and max_err < 1e-12),
        "max_recomputation_abs_diff": max_err,
        "all_holm_verdicts_and_counts_match": verdicts_match,
    }


# ==============================================================================
# FIGURE 129 — 4-PANEL PUBLICATION FIGURE
# ==============================================================================

def make_figure_129(b1: dict, b2: dict, b3: dict, out_fig: Path) -> None:
    out_fig.parent.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(13.4, 9.6), dpi=160)
    fig.suptitle(
        "EXP-LP-107B: Real 3D Symplectic Wavepacket Lensing & Shapiro Delay on Native Living Curvature Bowls",
        fontsize=11.4, fontweight="bold", y=0.985,
    )

    h1 = b3["hypotheses"]["H1_near_inward_bending_vs_all_3_controls"]["components"]
    h2 = b3["hypotheses"]["H2_near_shapiro_delay_vs_all_3_controls"]["components"]
    h3 = b3["hypotheses"]["H3_anti_well_reverses_bending_and_delay"]["components"]

    # Extract per-block arrays for bar plots
    T_froz = b2["frozen_primary"]["transit_T"]
    a_froz = b2["frozen_primary"]["outgoing_slope"]
    dT_near = np.array([blk["near"]["transit_T"] - T_froz for blk in b2["blocks"]]) * 1e4
    dT_far  = np.array([blk["far"]["transit_T"] - T_froz for blk in b2["blocks"]]) * 1e4
    dT_mean = np.array([blk["mean_matched"]["transit_T"] - T_froz for blk in b2["blocks"]]) * 1e4
    dT_anti = np.array([blk["anti_well"]["transit_T"] - T_froz for blk in b2["blocks"]]) * 1e4
    dT_born = np.array([blk["born_near"]["dT_born"] for blk in b2["blocks"]]) * 1e4

    da_near = np.array([blk["near"]["outgoing_slope"] - a_froz for blk in b2["blocks"]]) * 1e5
    da_far  = np.array([blk["far"]["outgoing_slope"] - a_froz for blk in b2["blocks"]]) * 1e5
    da_mean = np.array([blk["mean_matched"]["outgoing_slope"] - a_froz for blk in b2["blocks"]]) * 1e5
    da_anti = np.array([blk["anti_well"]["outgoing_slope"] - a_froz for blk in b2["blocks"]]) * 1e5
    da_born = np.array([blk["born_near"]["dalpha_born"] for blk in b2["blocks"]]) * 1e5

    def _ms(a):
        return float(np.mean(a)), float(np.std(a, ddof=1) / math.sqrt(len(a)))

    # Panel A: Excess Shapiro Delay across all arms (16 independent L=24 blocks)
    ax = axes[0, 0]
    labs = ["Near Living\n(t=0.96)", "Born Pred.\n(Near)", "Far Living\n(t=1.20)", "Uniform\nMean-Match", "Local-CLR /\nFrozen", "Anti-Well\n(Sign-Flip)"]
    arrs_T = [dT_near, dT_born, dT_far, dT_mean, np.zeros_like(dT_near), dT_anti]
    means_T = [_ms(a)[0] for a in arrs_T]
    ses_T   = [_ms(a)[1] for a in arrs_T]
    cols = ["#1f77b4", "#9467bd", "#ff7f0e", "#2ca02c", "#7f7f7f", "#d62728"]
    xc = np.arange(len(labs))
    ax.bar(xc, means_T, yerr=ses_T, capsize=3, color=cols, alpha=0.88, edgecolor="#222222", lw=0.7)
    ax.axhline(0.0, color="#222222", lw=1.0)
    ax.set_xticks(xc); ax.set_xticklabels(labs, fontsize=7.6)
    ax.set_ylabel("Excess Shapiro Delay $\\Delta T\\ [\\times 10^{-4}]$")
    ax.set_title("(A) Excess Wavepacket Delay $\\Delta T$ (16 Native $L=24$ Blocks)", fontsize=9.8)
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Radial Lensing Slope Change Delta_alpha (negative = inward attraction!)
    ax = axes[0, 1]
    arrs_a = [da_near, da_born, da_far, da_mean, np.zeros_like(da_near), da_anti]
    means_a = [_ms(a)[0] for a in arrs_a]
    ses_a   = [_ms(a)[1] for a in arrs_a]
    ax.bar(xc, means_a, yerr=ses_a, capsize=3, color=cols, alpha=0.88, edgecolor="#222222", lw=0.7)
    ax.axhline(0.0, color="#222222", lw=1.0)
    ax.set_xticks(xc); ax.set_xticklabels(labs, fontsize=7.6)
    ax.set_ylabel("Radial Slope Change $\\Delta\\alpha\\ [\\times 10^{-5}]$ ($<0$ Inward)")
    ax.set_title("(B) Gravitational/Optical Bending $\\Delta\\alpha$ (16 Native $L=24$ Blocks)", fontsize=9.8)
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Native L=24 & L=32 Transfer-Radius Convergence (ZERO Yukawa Tail Fill!)
    ax = axes[1, 0]
    rc = b1["transfer_radius_scan"]
    r24 = [5.5, 7.5, 9.5, 11.5]
    r32 = [9.5, 11.5, 13.5, 15.5]
    ax.plot(r24, [rc[f"L24_R{r:.1f}"]["dT"] * 1e4 for r in r24], "o-", lw=2.0, color="#1f77b4", label="$\\Delta T$ ($L=24$ native)")
    ax.plot(r32, [rc[f"L32_R{r:.1f}"]["dT"] * 1e4 for r in r32], "s--", lw=2.0, color="#2ca02c", label="$\\Delta T$ ($L=32$ native)")
    ax2 = ax.twinx()
    ax2.plot(r24, [-rc[f"L24_R{r:.1f}"]["dalpha"] * 1e5 for r in r24], "^-", lw=1.8, color="#d62728", label="$-\\Delta\\alpha$ ($L=24$ native)")
    ax2.plot(r32, [-rc[f"L32_R{r:.1f}"]["dalpha"] * 1e5 for r in r32], "D--", lw=1.8, color="#ff7f0e", label="$-\\Delta\\alpha$ ($L=32$ native)")
    ax.set_xlabel("Native Transfer Cutoff Radius $R_{\\mathrm{cut}}$ (lattice sites, zero Yukawa fill)")
    ax.set_ylabel("Delay $\\Delta T\\ [\\times 10^{-4}]$", color="#1f77b4")
    ax2.set_ylabel("Inward Bending $-\\Delta\\alpha\\ [\\times 10^{-5}]$", color="#d62728")
    ax.set_title("(C) Native $L=24$ & $L=32$ Transfer-Radius Convergence", fontsize=9.8)
    ax.grid(alpha=0.25)
    l1, lb1 = ax.get_legend_handles_labels(); l2, lb2 = ax2.get_legend_handles_labels()
    ax.legend(l1 + l2, lb1 + lb2, fontsize=7.5, loc="lower right")

    # Panel D: Exact Per-Block Scatter (Nonlinear Sine Verlet vs Independent Exact Discrete Born)
    ax = axes[1, 1]
    ax.scatter(dT_born, dT_near, s=48, color="#1f77b4", edgecolors="#222", lw=0.6, label="16 Near Blocks: $\\Delta T$ [$\\times 10^{-4}$]")
    lo_x = min(float(np.min(dT_born)), float(np.min(dT_near))) * 0.92
    hi_x = max(float(np.max(dT_born)), float(np.max(dT_near))) * 1.06
    ax.plot([lo_x, hi_x], [lo_x, hi_x], "k--", lw=1.3, label="Exact 1:1 Identity (Born = Nonlinear)")
    ax.set_xlabel("Independent Exact Discrete Born $\\Delta T_{\\mathrm{Born}}\\ [\\times 10^{-4}]$")
    ax.set_ylabel("Full Nonlinear Sine Verlet $\\Delta T_{\\mathrm{NL}}\\ [\\times 10^{-4}]$")
    ax.set_title("(D) Blockwise Nonlinear Sine Verlet vs. Independent Exact Born", fontsize=9.8)
    ax.grid(alpha=0.25); ax.legend(fontsize=7.8, loc="upper left")

    fig.tight_layout(rect=(0.0, 0.01, 1.0, 0.955))
    fig.savefig(out_fig, dpi=160)
    plt.close(fig)


# ==============================================================================
# MAIN
# ==============================================================================

def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-107B 3D Symplectic Wavepacket Lensing & Shapiro Delay")
    parser.add_argument("--b0-only", action="store_true", help="Run B0 fixtures only (smoke test)")
    parser.add_argument("--npz-override", type=str, default=None, help="Optional scratch NPZ path for dry-run")
    args = parser.parse_args()

    t_start = time.perf_counter()
    in_npz = Path(args.npz_override) if args.npz_override else IN_107A_NPZ
    in_json = IN_107A_JSON
    head, dirty = git_info(REPO_ROOT) if (REPO_ROOT / ".git").exists() else ("unknown", True)
    print(f"EXP-LP-107B | HEAD={head[:12]} dirty={dirty} | workers={MAX_WORKERS}", flush=True)

    b0 = run_part_b0_fixtures(in_json, in_npz, clean_tree=(not dirty), repo_root=REPO_ROOT)
    if args.b0_only:
        print(json.dumps({"b0_only": True, "G1_fixtures": b0["G1_fixtures_only_pass"], "clean_tree": b0["clean_git_tree"], "G2": b0["G2_pass"]}, indent=2))
        if not b0["G2_pass"]:
            sys.exit(1)
        return

    npz = np.load(in_npz)
    th0_p, p0_p, _ = build_focused_packet_quarter(NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM, dt=DT_PRIM, t0=T_START)
    ones_p = np.ones_like(th0_p)
    froz_prim = eval_quarter_arm(th0_p, p0_p, ones_p, ones_p, ones_p, DT_PRIM, T_START, T_END, 0)
    print(f"[Frozen 128x96x96] transit_T={froz_prim['transit_T']:.6f} out_slope={froz_prim['outgoing_slope']:.6f} "
          f"trans_ratio={froz_prim['transmitted_flux_ratio']:.6f} drift={froz_prim['max_rel_H_drift']:.2e} bnd={froz_prim['max_outer_boundary_energy_frac']:.2e}", flush=True)

    b1 = run_part_b1_convergence_and_sensitivities(npz, th0_p, p0_p, froz_prim)
    b2 = run_part_b2_16block_production(npz, th0_p, p0_p, froz_prim)
    b3 = evaluate_107b_hypotheses_from_raw(b2)
    make_figure_129(b1, b2, b3, OUT_FIG)

    # Evaluate Gates G1-G7
    g1_ok = bool(b0["G1_pass"])
    g2_ok = bool(b0["G2_pass"])

    # G3: positive stiffness, CFL dt*sqrt(12*K_max) < 2, all 16 blocks complete
    k_mins = [min(blk["near_meta"]["K_min"], blk["anti_meta"]["K_min"], blk["far_meta"]["K_min"]) for blk in b2["blocks"]]
    k_maxs = [max(blk["near_meta"]["K_max"], blk["anti_meta"]["K_max"], blk["far_meta"]["K_max"]) for blk in b2["blocks"]]
    cfl_max = DT_PRIM * math.sqrt(12.0 * max(k_maxs))
    g3_ok = bool(len(b2["blocks"]) == 16 and min(k_mins) > 0.5 and cfl_max < 2.0)

    # G4: relative energy drift < 1e-5, transmitted flux >= 0.99, outer boundary energy fraction < 1e-6
    all_arms_g4 = [froz_prim] + [blk[k] for blk in b2["blocks"] for k in ("near", "mean_matched", "anti_well", "far")]
    max_drift = max(a["max_rel_H_drift"] for a in all_arms_g4)
    min_trans = min(a["transmitted_flux_ratio"] for a in all_arms_g4)
    max_bnd   = max(a["max_outer_boundary_energy_frac"] for a in all_arms_g4)
    g4_ok = bool(max_drift < 1e-5 and min_trans >= 0.99 and max_bnd < 1e-6)

    # G5: step-halving, amplitude (1e-5, 1e-3), larger box (160x120x120) all < 5%
    s = b1["sensitivities"]
    max_sens_rel = max(
        s["step_halving_dt0p05"]["dT_rel_diff"], s["step_halving_dt0p05"]["dalpha_rel_diff"],
        s["amplitudes"]["A1e-5"]["dT_rel_diff"], s["amplitudes"]["A1e-5"]["dalpha_rel_diff"],
        s["amplitudes"]["A1e-3"]["dT_rel_diff"], s["amplitudes"]["A1e-3"]["dalpha_rel_diff"],
        s["larger_box_160x120x120"]["dT_rel_diff"], s["larger_box_160x120x120"]["dalpha_rel_diff"],
    )
    g5_ok = bool(max_sens_rel < 0.05)

    # G6: transfer-radius convergence < 5% (same-map increasing R_cut on native L=24 & L=32; L24 vs L32 reported separately with MC SE),
    #     Born within 15%, continued-CLR work < 1e-5 & shift < 5%
    cm = b1["convergence_metrics"]
    max_rcut_conv = max(
        cm["L24_R9p5_vs_R11p5_dT_rel"], cm["L24_R9p5_vs_R11p5_da_rel"],
        cm["L32_R11p5_vs_R15p5_dT_rel"], cm["L32_R11p5_vs_R15p5_da_rel"],
        cm["L32_R13p5_vs_R15p5_dT_rel"], cm["L32_R13p5_vs_R15p5_da_rel"],
    )
    bc = b1["born_benchmark_ensemble"]
    max_born_err = max(
        bc["L24_R11p5"]["dT_rel_err"], bc["L24_R11p5"]["dalpha_rel_err"],
        bc["L32_R15p5"]["dT_rel_err"], bc["L32_R15p5"]["dalpha_rel_err"],
        b3["born_blockwise_max_rel_err_dT"], b3["born_blockwise_max_rel_err_dalpha"],
    )
    td = b1["continued_clr_timedep_work"]
    g6_ok = bool(
        max_rcut_conv < 0.05
        and max_born_err < 0.15
        and td["work_balance_rel_err"] < 1e-5
        and max(td["dT_rel_diff_vs_midpoint"], td["dalpha_rel_diff_vs_midpoint"]) < 0.05
    )

    g7_ok = bool(len(b3["hypotheses"]) == 4 and all(k in b3["p_holm_sign"] for k in ("H1", "H2", "H3", "H4")))

    payload = {
        "experiment": "EXP-LP-107B",
        "title": "Real 3D Dynamical Symplectic Wavepacket Lensing & Shapiro Time Delay on Native L=24/L=32 Living Curvature Bowls",
        "git": {"head": head, "dirty": dirty},
        "script_sha256": sha256_file(SCRIPT_PATH),
        "elapsed_total_s": time.perf_counter() - t_start,
        "parameters": {
            "box_full": [NX_PRIM, 2 * NY_Q_PRIM, 2 * NZ_Q_PRIM],
            "quarter_domain": [NX_PRIM, NY_Q_PRIM, NZ_Q_PRIM],
            "kx": KX_CARRIER, "sigma_x": SIGMA_X, "sigma_w": SIGMA_W, "b": IMPACT_B,
            "radial_lobe_offset": math.sqrt(2.0) * IMPACT_B,
            "amp": AMP_PRIM, "dt": DT_PRIM, "t_window": [T_START, T_END],
            "planes_x": list(PLANES_X), "R_cut_primary": R_CUT_PRIM,
        },
        "parts": {
            "b0_provenance_parity_and_verlet_fixtures": b0,
            "b1_convergence_born_sensitivities_and_timedep_work": b1,
            "b2_16block_matched_controls": b2,
            "b3_primary_hypotheses_holm": b3,
        },
        "gate_diagnostics": {
            "K_min_all_blocks": min(k_mins), "K_max_all_blocks": max(k_maxs), "cfl_max": cfl_max,
            "max_rel_H_drift_stationary": max_drift, "min_transmitted_flux_ratio": min_trans,
            "max_outer_boundary_energy_frac": max_bnd,
            "max_sensitivity_rel_diff": max_sens_rel,
            "max_transfer_radius_conv_rel_diff": max_rcut_conv,
            "max_born_rel_err": max_born_err,
        },
        "gates": {
            "G1_locked_107a_digests_clean_tree_and_replay": g1_ok,
            "G2_exact_parity_zero_src_local_eq_frozen_and_focus": g2_ok,
            "G3_matched_arms_positivity_and_verlet_cfl": g3_ok,
            "G4_energy_drift_transmitted_flux_and_prewrap": g4_ok,
            "G5_step_amplitude_and_box_sensitivities_lt_5pct": g5_ok,
            "G6_rcut_conv_born_benchmark_and_timedep_work": g6_ok,
            "G7_H1_H4_16block_sign_iut_holm_complete": g7_ok,
            "G8_serialized_reload_recomputation": False,
        },
        "figure_129_relpath": str(OUT_FIG.relative_to(REPO_ROOT)) if OUT_FIG.is_relative_to(REPO_ROOT) else str(OUT_FIG),
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    g8_res = verify_g8_serialized(OUT_JSON)
    payload["parts"]["b4_g8_serialized_reload"] = g8_res
    payload["gates"]["G8_serialized_reload_recomputation"] = bool(g8_res["G8_pass"])
    all_pass = bool(all(payload["gates"].values()))
    payload["audit_verdict"] = "AUDIT_PASS" if all_pass else "AUDIT_FAIL"
    payload["elapsed_total_s"] = time.perf_counter() - t_start

    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    digest = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")
    print(f"EXP-LP-107B COMPLETE | verdict={payload['audit_verdict']} ({sum(payload['gates'].values())}/8 gates) | "
          f"H1-H4 Holm={b3['p_holm_sign']} | sha256={digest}", flush=True)


if __name__ == "__main__":
    main()
