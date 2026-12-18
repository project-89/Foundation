#!/usr/bin/env python3
"""
EXP-LP-109 (R2 Remediated) — Rung 2.14: Protected Massless Long-Range 1/r Living Gravity
(Zero-Free-Parameter Gauss-Law Diffusive-Flux CliffordCLR), Fixed-Scale Conserved-Budget
Cahn-Hilliard No-Go, and Live Continuing-CLR 3D Painleve-Gullstrand One-Way Horizon
& Deep v = 0 Core Confinement Without Global Collapse (Zero Clipping, Matched Flux-Off Isolation).

Companion to Lean 4 Module 109:
  `Foundation/Rung2_Matter_3D/LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw.lean`

Zero neural networks. Zero hand-coded gravitational potentials. Zero fitted-Yukawa fills.
All living dynamics descend directly from `CliffordMotherPrimitive` (d = 1 U(1)) and
alignment-coupled `CliffordCLR`:
    R_e(K) = c_e(K) * R_U1(K_e) - K_e / 3,    r = 6 (3D cubic lattice).

R2 Remediation Summary (closing all 3 reachable P1s & 4 P2 notes from Astra xhigh R1 audit):
  - P1-1 (Horizon crossing & initial support): Upgraded to `L = 32` zero-clipping living cores
    with pure `l = 0` radial spherical shell wavepackets (`>95%` initial energy strictly on the
    intended side of the actual `exp(u_init)` sonic horizon `r_H(0)`), measuring transmission
    directly across the actual evolving sonic surface `r_H(t)` (`OUT inside r_H` trapped `dr < 0`
    and `T_out << T_out_Frozen, T_out_FluxOff`; `IN outside r_H` actually crosses into `r < r_H(t)`
    with `T_in > 0.30` and one-way transmission asymmetry `T_in > 1.5 * T_out`; `v = 0` deep core
    confinement starts `>99%` inside `r_core = 4.2` with matched `r_0` across all 3 arms and
    retains `~80%` inside the core vs `~25%` on Frozen and 100% matched `FluxOff`).
  - P1-2 (Equilibrium convergence on L = 12, 16, 24): Symmetric `L^2`-scaled durations
    (`sw_per_ep = 3, eta_dt = 0.30`, `L=12: 850 ep, L=16: 1400 ep, L=24: 2700 ep`) across Living
    Flux, Local Flux, and Screened Yukawa, with explicit preregistered convergence gates on
    lowest-Fourier-mode drift (`< 5%` over final 35% of run), outermost-shell / fitted `G_0`
    ratio (`in [0.85, 1.15]`), AND far-shell `R^2(r >= 2) > 0.99` (excluding inner `r = 1`).
  - P1-3 (Matched Flux-Off isolation & zero clipping): Includes 100% matched `mode = 1, flux_on = 0`
    (`mean(u) = 0`) arms in C2, C3, AND C4 with instrumented C99 `clip_hits == 0` verified across
    all runs. Explicitly separates:
      (Factor 1) log-stiffness conservation (`mean(u) = 0, K = K_inf exp(u) > 0`) prevents global
        vacuum collapse (shared by both `FluxOff` and `FluxOn`, vs `Unconstrained = 0/16`),
      (Factor 2) zero-free-parameter diffusive flux (`L_B = -Delta_B`, `flux_on = 1`) UNIQUELY
        generates (i) converged massless `1/r` gravity across `L = 12, 16, 24`, (ii) the sub-fold
        transonic one-way horizon (`min c_out < -0.35` vs `FluxOff min c_out > +0.20`, ZERO horizon
        on both Frozen and `FluxOff`), and (iii) deep `v = 0` optical core confinement (`outf < 0.28`
        vs `> 0.65` on both Frozen and `FluxOff`).
  - Explicit Scope Boundary (P2): The radial inflow river `v(r)` in C3 is an externally prescribed
    strictly-subsonic-on-Frozen background flow (`|v|_max = 0.72 < 1.0`, `min c_out_frozen >= +0.28`,
    ZERO Frozen horizon), establishing an acoustic analog horizon on a living `CliffordCLR` core.
    The discrete bond Laplacian `L_B` acts independently on the 3 bond orientations (`mu = 0, 1, 2`),
    so formal coercivity applies separately on each orientation's zero-mean subspace. Self-consistent
    black-hole inflow, Hawking emission, and dynamical fluid spin-2 tensor gravity remain outside
    scope (Target 3, `Rung 2.15`). R1 (`0x214A`) and R2a (`0x214B`) locked receipts are preserved
    intact as `exp_lp109_r1_results.json` and `exp_lp109_r2a_results.json`.

Preregistered Primary Hypotheses (`n = 16` independent blocks / paired-CRN streams, exact one-sided
sign test + Intersection-Union Test + Holm-Bonferroni at `alpha = 0.05`; strictly disjoint Philox
namespaces: `0x214D` confirmatory R2 vs `0x214F` pilot R2, both disjoint from `R1: 0x214A / 0x214E`,
`R2a: 0x214B`, `108-R2: 0x213B`, `108-R1: 0x213A`, `107A: 0x212C`, `107B: 0x212B`):
  - H1 (Fixed-Scale Conserved-Budget Cahn-Hilliard Spinodal Coarsening vs. Smooth Super-Fold)
  - H2 (Converged Zero-Parameter Diffusive-Flux Living CliffordCLR: Massless 1/r & Living G_N)
  - H3 (Live Continuing-CLR One-Way Transonic Horizon vs. Frozen & 100% Matched Flux-Off Null)
  - H4 (Two-Factor Causal Separation: Conservation Anti-Collapse + Flux-Specific v = 0 Core Confinement)
"""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import subprocess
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

MOD109_LEAN = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw.lean"
IN_107A_JSON = RESULTS_DIR / "exp_lp107a_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp109_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp109_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig131_exp_lp109_3d_living_massless_flux_gravity_and_one_way_horizon.png"

MAX_WORKERS = 8

# Strictly disjoint Philox namespaces (107A=0x212C, 107B=0x212B, 108=0x213B, 109-R1=0x214A, 109-R2a=0x214B, 109-R2=0x214D, pilot=0x214F)
PHILOX_109_R2_CONFIRMATORY_NS = 0x214D
PHILOX_109_R2_PILOT_NS = 0x214F
ACTIVE_PHILOX_NS = PHILOX_109_R2_CONFIRMATORY_NS

N_BLOCKS_DEFAULT = 16

# Part C1: Fixed-Scale Conserved-Budget Cahn-Hilliard Coarsening vs Smooth
C1_BETA = 0.695
C1_K_SPINODAL = 0.80
C1_N_PRE = 40
C1_N_EPOCHS = 240
C1_SWEEPS = 10
C1_ETA_DT = 0.30

# Part C2: Converged Zero-Free-Parameter Diffusive-Flux Living CliffordCLR (L^2-scaled durations, CFL-safe)
C2_H_FAR = 0.015
C2_H_NEAR = 0.0020
C2_H_MODE2 = 0.050
C2_N_PRE = 24
C2_EPOCHS_L12 = 850
C2_EPOCHS_L16 = 1400
C2_EPOCHS_L24 = 2700
C2_EPOCHS_NEAR = 2400
C2_EPOCHS_MODE2 = 700
C2_SWEEPS = 3
C2_SWEEPS_NEAR = 4
C2_SWEEPS_MODE2 = 24
C2_ETA_DT = 0.30
C2_ETA_NEAR = 0.30
C2_ETA_MODE2 = 0.25

# Part C3 & C4: L = 32 Zero-Clipping CFL-Safe Live Continuing-CLR Transonic Horizon & v = 0 Optical Confinement
L_HORIZON = 32
C3_V_MAX = 0.72             # Strictly subsonic everywhere on Frozen (c_out_frozen >= +0.28 > 0!)
C3_SRC_AMP = 0.011          # Sub-fold for FluxOff (no horizon!) yet opens full r_H ~ 4.65 on FluxOn (0 clips!)
C3_SRC_SIGMA = 3.8
C3_CORE_PRE = 16
C3_CORE_EPOCHS = 950        # Matched relaxation time (950 * 0.24 = 228), strictly CFL-safe (0 clips!)
C3_CORE_SWEEPS = 4
C3_ETA_DT = 0.24
C3_WAVE_DT = 0.04
C3_WAVE_NSTEPS_IN = 110     # T = 4.40 for OUT_in, IN_out, v=0 trap
C3_WAVE_NSTEPS_OUT = 90     # T = 3.60 for OUT_out (stays well inside L/2 = 16)
C3_WAVE_CLR_STRIDE = 20     # 5 live continuing-CLR updates during wave flight
C3_WAVE_CLR_SWEEPS = 4
C3_WAVE_K = 0.95            # Pure l=0 spherical radial shells; 4th-order advection factor = 0.878 at k=0.95
C3_WAVE_SIGMA = 0.70
C3_WAVE_AMP = 1e-3
C3_R_IN_OUT = 3.10          # Outgoing probe deeply inside r_H (~4.66) -> >99% initial energy inside r_H!
C3_R_OUT_EXT = 7.6          # Outgoing probe cleanly outside r_H -> >99% initial energy outside r_H!
C3_R_IN_EXT = 6.8           # Ingoing probe cleanly outside r_H -> >99% initial energy outside r_H, crosses r_H!
C4_R_TRAP = 2.0             # v=0 deep core optical confinement launch radius (>99.5% inside r_core = 4.2!)
C4_R_CORE_CUT = 4.2
C4_COLLAPSE_L = 12
C4_COLLAPSE_AMP = 0.055     # Zero-clipping heavy star at NEAR: Unc collapses (0.000), FluxOff & FluxOn survive (0 clips!)
C4_COLLAPSE_SIGMA = 1.8
C4_COLLAPSE_EPOCHS = 420


# ==============================================================================
# PROVENANCE, SEED REGISTRY & STATISTICS UTILITIES
# ==============================================================================

_USED_KEYS: list[tuple[int, int, str]] = []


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


def make_109_philox_key(stage_id: int, job_id: int, tag: str = "") -> tuple[int, int]:
    k0 = ((ACTIVE_PHILOX_NS & 0xFFFF) << 16) | (stage_id & 0xFFFF)
    k1 = int(job_id) & 0x7FFFFFFF
    if tag:
        _USED_KEYS.append((k0, k1, tag))
    return k0, k1


def load_107a_operating_points() -> dict[str, float]:
    """Load exact locked EXP-LP-107A vacuum operating points & analytical susceptibility params.

    Note on log-stiffness normalization (P2 clarification):
      `d(-R_e)/dK_e = f0 - chi_unif`, where `f0 = 1/3 - c_inf * R_U1'(K_inf)` and
      `chi_unif = beta * cp_mean * R_U1(K_inf)`. Since `K_e = K_inf * exp(u_e)`, the linearized
      log-stiffness residual satisfies `d(-R_e)/du_e = K_inf * (f0 - chi_unif)`, so in the
      Pauli-Villars normalization of Module 109 Part 2 (`R_0 = K_inf`), `G_loc = 1 / (K_inf * f0)`
      and `G_liv = 1 / (K_inf * (f0 - chi_unif))`, with exact ratio `G_liv / G_loc = f0 / (f0 - chi_unif)`.
    """
    d = json.loads(IN_107A_JSON.read_text())
    by_l = d["parts"]["a1_uniform_3d_xy_living_fold_calibration"]["by_L"]["L8"]["operating_points"]
    op_near = by_l["near"]
    op_far = by_l["far"]

    def _r_u1_deriv(K: float) -> tuple[float, float]:
        mp.mp.dps = 40
        Km = mp.mpf(str(K))
        r = mp.besseli(1, Km) / mp.besseli(0, Km)
        rp = 1 - r / Km - r * r
        return float(r), float(rp)

    r_far, rp_far = _r_u1_deriv(float(op_far["K_eq"]))
    r_near, rp_near = _r_u1_deriv(float(op_near["K_eq"]))

    far_beta = float(op_far["beta_eq"])
    far_K = float(op_far["K_eq"])
    far_c = float(op_far["c_mean"])
    far_cp = float(op_far["cp_mean"])
    far_f0 = (1.0 / 3.0) - far_c * rp_far
    far_chi = far_beta * far_cp * r_far
    far_gamma = far_f0 / (far_f0 - far_chi)

    near_beta = float(op_near["beta_eq"])
    near_K = float(op_near["K_eq"])
    near_c = float(op_near["c_mean"])
    near_cp = float(op_near["cp_mean"])
    near_f0 = (1.0 / 3.0) - near_c * rp_near
    near_chi = near_beta * near_cp * r_near
    near_gamma = near_f0 / (near_f0 - near_chi)

    return {
        "FAR_BETA": far_beta,
        "FAR_K_INF": far_K,
        "FAR_C_INF": far_c,
        "FAR_CP_MEAN": far_cp,
        "FAR_R_U1": r_far,
        "FAR_F0": far_f0,
        "FAR_CHI_UNIF": far_chi,
        "FAR_GAMMA_ANALYTIC": far_gamma,
        "NEAR_BETA": near_beta,
        "NEAR_K_INF": near_K,
        "NEAR_C_INF": near_c,
        "NEAR_CP_MEAN": near_cp,
        "NEAR_R_U1": r_near,
        "NEAR_F0": near_f0,
        "NEAR_CHI_UNIF": near_chi,
        "NEAR_GAMMA_ANALYTIC": near_gamma,
    }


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
# COMPILED C99 3D LIVING DIFFUSIVE-FLUX CLR, CAHN-HILLIARD & PAINLEVE-GULLSTRAND ENGINE
# ==============================================================================

_C99_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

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
    return ((double)x + 0.5) * (1.0 / 4294967296.0);
}

static inline double wrap_pi(double a) {
    a = fmod(a + M_PI, 2.0 * M_PI);
    if (a < 0.0) a += 2.0 * M_PI;
    return a - M_PI;
}

static double bessel_R_U1(double x) {
    if (x <= 0.0) return 0.0;
    if (x <= 16.0) {
        double h = 0.5 * x, h2 = h * h;
        double t0 = 1.0, s0 = 1.0, t1 = h, s1 = h;
        for (int k = 1; k <= 40; ++k) {
            double invk = 1.0 / (double)k;
            t0 *= h2 * invk * invk; s0 += t0;
            t1 *= h2 * invk / (double)(k + 1); s1 += t1;
            if (t0 < 1e-18 * s0 && t1 < 1e-18 * s1) break;
        }
        return s1 / s0;
    } else {
        double invx = 2.0 / x, f = invx, C = f, D = 0.0;
        for (int k = 1; k <= 2000; ++k) {
            double bk = (double)(k + 1) * invx;
            D = 1.0 / (bk + D);
            C = bk + 1.0 / C;
            double del = C * D;
            f *= del;
            if (fabs(del - 1.0) < 1e-16) break;
        }
        return 1.0 / f;
    }
}

static inline double slice_update_angle(double cur_th, double hx, double hy, double u1, double u2) {
    double A = hypot(hx, hy);
    if (A < 1e-14) return (2.0 * u2 - 1.0) * M_PI;
    double phi = atan2(hy, hx);
    double d = wrap_pi(cur_th - phi);
    double cmin = cos(d) + log(u1) / A;
    double amax = (cmin <= -1.0) ? M_PI : ((cmin >= 1.0) ? 0.0 : acos(cmin));
    return wrap_pi(phi + (2.0 * u2 - 1.0) * amax);
}

static inline void local_field_3d(int L, int x, int y, int z,
                                  const double *th, const double *K, double beta,
                                  double *hx_out, double *hy_out) {
    int s = (x * L + y) * L + z;
    int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
    int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
    int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
    int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
    int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
    double kxp = K[3 * s + 0], kxm = K[3 * sxm + 0];
    double kyp = K[3 * s + 1], kym = K[3 * sym + 1];
    double kzp = K[3 * s + 2], kzm = K[3 * szm + 2];
    *hx_out = beta * (kxp * cos(th[sxp]) + kxm * cos(th[sxm])
                    + kyp * cos(th[syp]) + kym * cos(th[sym])
                    + kzp * cos(th[szp]) + kzm * cos(th[szm]));
    *hy_out = beta * (kxp * sin(th[sxp]) + kxm * sin(th[sxm])
                    + kyp * sin(th[syp]) + kym * sin(th[sym])
                    + kzp * sin(th[szp]) + kzm * sin(th[szm]));
}

static void mc_sweep_coupled_3d(int L, double *th_ref, double *th_pert,
                                double K_inf, const double *K_pert, double beta,
                                int n_or, uint32_t k0, uint32_t k1, uint32_t sweep_id) {
    uint32_t rnd[4];
    double bK = beta * K_inf;
    for (int par = 0; par < 2; ++par) {
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                int z0 = (x + y + par) & 1;
                for (int z = z0; z < L; z += 2) {
                    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                    int s = (x * L + y) * L + z;
                    int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
                    int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
                    int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
                    double hxr = bK * (cos(th_ref[sxp]) + cos(th_ref[sxm]) + cos(th_ref[syp]) +
                                       cos(th_ref[sym]) + cos(th_ref[szp]) + cos(th_ref[szm]));
                    double hyr = bK * (sin(th_ref[sxp]) + sin(th_ref[sxm]) + sin(th_ref[syp]) +
                                       sin(th_ref[sym]) + sin(th_ref[szp]) + sin(th_ref[szm]));
                    double hxp, hyp;
                    local_field_3d(L, x, y, z, th_pert, K_pert, beta, &hxp, &hyp);
                    philox4x32_10((uint32_t)s, sweep_id, (uint32_t)par, 0u, k0, k1, rnd);
                    double u1 = u01_open(rnd[0]), u2 = u01_open(rnd[1]);
                    th_ref[s]  = slice_update_angle(th_ref[s],  hxr, hyr, u1, u2);
                    th_pert[s] = slice_update_angle(th_pert[s], hxp, hyp, u1, u2);
                }
            }
        }
    }
    for (int r = 0; r < n_or; ++r) {
        for (int par = 0; par < 2; ++par) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                    int z0 = (x + y + par) & 1;
                    for (int z = z0; z < L; z += 2) {
                        int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                        int s = (x * L + y) * L + z;
                        int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
                        int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
                        int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
                        double hxr = bK * (cos(th_ref[sxp]) + cos(th_ref[sxm]) + cos(th_ref[syp]) +
                                           cos(th_ref[sym]) + cos(th_ref[szp]) + cos(th_ref[szm]));
                        double hyr = bK * (sin(th_ref[sxp]) + sin(th_ref[sxm]) + sin(th_ref[syp]) +
                                           sin(th_ref[sym]) + sin(th_ref[szp]) + sin(th_ref[szm]));
                        double hxp, hyp;
                        local_field_3d(L, x, y, z, th_pert, K_pert, beta, &hxp, &hyp);
                        if (hypot(hxr, hyr) > 1e-14) {
                            double phi = atan2(hyr, hxr);
                            th_ref[s] = wrap_pi(2.0 * phi - th_ref[s]);
                        }
                        if (hypot(hxp, hyp) > 1e-14) {
                            double phi = atan2(hyp, hxp);
                            th_pert[s] = wrap_pi(2.0 * phi - th_pert[s]);
                        }
                    }
                }
            }
        }
    }
}

static void mc_sweep_single_3d(int L, double *th, const double *K, double beta,
                               int n_or, uint32_t k0, uint32_t k1, uint32_t sweep_id) {
    uint32_t rnd[4];
    for (int par = 0; par < 2; ++par) {
        for (int x = 0; x < L; ++x) {
            for (int y = 0; y < L; ++y) {
                int z0 = (x + y + par) & 1;
                for (int z = z0; z < L; z += 2) {
                    int s = (x * L + y) * L + z;
                    double hx, hy;
                    local_field_3d(L, x, y, z, th, K, beta, &hx, &hy);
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
                        local_field_3d(L, x, y, z, th, K, beta, &hx, &hy);
                        if (hypot(hx, hy) > 1e-14) {
                            double phi = atan2(hy, hx);
                            th[s] = wrap_pi(2.0 * phi - th[s]);
                        }
                    }
                }
            }
        }
    }
}

/* 1. Unified 3D Living CliffordCLR Field Solver (Diffusive-Flux vs Matched Conservation-Only Flux-Off):
      R_e(K) = c_e * R_U1(K_e) - K_e / 3,  K_e = K_inf * exp(u_e) > 0
      flux_on = 1 (Gauss-Law Diffusive-Flux): du_e/dt = eta * [ (L_B R)_e - (s_e - s_bar) ]
      flux_on = 0 (Matched Flux-Off Control): du_e/dt = eta * [ (R_e - R_bar) - (s_e - s_bar) ]
      Records exact `u_mid_out` at ep == (65 * n_epochs) / 100 and exact `clip_hits_out`. */
int run_clr_field_3d(int L, int mode, int flux_on, double beta, double K_inf, double c_inf,
                     const double *src_in, int n_pre, int n_epochs, int sw_per_ep,
                     double eta_dt, uint32_t k0, uint32_t k1,
                     double *u_mean_out, double *K_mean_out, double *u_mid_out,
                     double *min_K_out, double *max_K_out, long long *clip_hits_out) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *th_ref  = calloc((size_t)Ns, sizeof(double));
    double *th_pert = calloc((size_t)Ns, sizeof(double));
    double *u   = calloc((size_t)Nb, sizeof(double));
    double *K   = malloc((size_t)Nb * sizeof(double));
    double *res = malloc((size_t)Nb * sizeof(double));
    double *acc = calloc((size_t)Nb, sizeof(double));
    memset(u_mean_out, 0, (size_t)Nb * sizeof(double));
    memset(K_mean_out, 0, (size_t)Nb * sizeof(double));
    memset(u_mid_out,  0, (size_t)Nb * sizeof(double));
    for (int e = 0; e < Nb; ++e) K[e] = K_inf;

    double src_bar = 0.0;
    for (int e = 0; e < Nb; ++e) src_bar += src_in[e];
    src_bar /= (double)Nb;

    uint32_t sw = 0;
    if (mode == 1) {
        for (int i = 0; i < n_pre; ++i) mc_sweep_coupled_3d(L, th_ref, th_pert, K_inf, K, beta, 2, k0, k1, sw++);
    } else if (mode == 2) {
        for (int i = 0; i < n_pre; ++i) mc_sweep_single_3d(L, th_pert, K, beta, 2, k0, k1, sw++);
    }

    int burn = (7 * n_epochs) / 10;   /* final 30% stationary window for equilibrium averaging */
    int mid_ep = (65 * n_epochs) / 100;
    int mid_win = n_epochs / 10;
    if (mid_win < 1) mid_win = 1;
    int nm = 0, nm_mid = 0;
    double minK = K_inf, maxK = K_inf;
    long long clip_hits = 0;

    for (int ep = 0; ep < n_epochs; ++ep) {
        if (mode == 1) {
            memset(acc, 0, (size_t)Nb * sizeof(double));
            for (int i = 0; i < sw_per_ep; ++i) {
                mc_sweep_coupled_3d(L, th_ref, th_pert, K_inf, K, beta, 2, k0, k1, sw++);
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1;
                        for (int z = 0; z < L; ++z) {
                            int zp = (z + 1 == L) ? 0 : z + 1;
                            int s = (x * L + y) * L + z;
                            acc[3 * s + 0] += cos(th_pert[(xp * L + y) * L + z] - th_pert[s])
                                            - cos(th_ref[(xp * L + y) * L + z] - th_ref[s]);
                            acc[3 * s + 1] += cos(th_pert[(x * L + yp) * L + z] - th_pert[s])
                                            - cos(th_ref[(x * L + yp) * L + z] - th_ref[s]);
                            acc[3 * s + 2] += cos(th_pert[(x * L + y) * L + zp] - th_pert[s])
                                            - cos(th_ref[(x * L + y) * L + zp] - th_ref[s]);
                        }
                    }
                }
            }
            double inv = 1.0 / (double)sw_per_ep;
            for (int e = 0; e < Nb; ++e) {
                double ce = c_inf + acc[e] * inv;
                if (ce < 0.0) ce = 0.0;
                res[e] = ce * bessel_R_U1(K[e]) - K[e] / 3.0;
            }
        } else if (mode == 2) {
            memset(acc, 0, (size_t)Nb * sizeof(double));
            for (int i = 0; i < sw_per_ep; ++i) {
                mc_sweep_single_3d(L, th_pert, K, beta, 2, k0, k1, sw++);
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1;
                        for (int z = 0; z < L; ++z) {
                            int zp = (z + 1 == L) ? 0 : z + 1;
                            int s = (x * L + y) * L + z;
                            acc[3 * s + 0] += cos(th_pert[(xp * L + y) * L + z] - th_pert[s]);
                            acc[3 * s + 1] += cos(th_pert[(x * L + yp) * L + z] - th_pert[s]);
                            acc[3 * s + 2] += cos(th_pert[(x * L + y) * L + zp] - th_pert[s]);
                        }
                    }
                }
            }
            double inv = 1.0 / (double)sw_per_ep;
            for (int e = 0; e < Nb; ++e) {
                double ce = acc[e] * inv;
                if (ce < 0.0) ce = 0.0;
                res[e] = ce * bessel_R_U1(K[e]) - K[e] / 3.0;
            }
        } else {
            for (int e = 0; e < Nb; ++e) {
                res[e] = c_inf * bessel_R_U1(K[e]) - K[e] / 3.0;
            }
        }

        double sum_u = 0.0;
        if (flux_on) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                        int s = (x * L + y) * L + z;
                        int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
                        int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
                        int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
                        for (int mu = 0; mu < 3; ++mu) {
                            int e = 3 * s + mu;
                            double L_res = 6.0 * res[e]
                                         - (res[3 * sxp + mu] + res[3 * sxm + mu]
                                          + res[3 * syp + mu] + res[3 * sym + mu]
                                          + res[3 * szp + mu] + res[3 * szm + mu]);
                            u[e] += eta_dt * (L_res - (src_in[e] - src_bar));
                            if (u[e] < -9.0) { u[e] = -9.0; clip_hits += 1; }
                            if (u[e] >  4.0) { u[e] =  4.0; clip_hits += 1; }
                            sum_u += u[e];
                        }
                    }
                }
            }
        } else {
            double mean_res = 0.0;
            for (int e = 0; e < Nb; ++e) mean_res += res[e];
            mean_res /= (double)Nb;
            for (int e = 0; e < Nb; ++e) {
                u[e] += eta_dt * ((res[e] - mean_res) - (src_in[e] - src_bar));
                if (u[e] < -9.0) { u[e] = -9.0; clip_hits += 1; }
                if (u[e] >  4.0) { u[e] =  4.0; clip_hits += 1; }
                sum_u += u[e];
            }
        }

        double mean_u = sum_u / (double)Nb;
        for (int e = 0; e < Nb; ++e) {
            u[e] -= mean_u;
            K[e] = K_inf * exp(u[e]);
        }

        if (ep >= mid_ep - mid_win && ep < mid_ep) {
            for (int e = 0; e < Nb; ++e) u_mid_out[e] += u[e];
            nm_mid += 1;
        }
        if (ep >= burn) {
            for (int e = 0; e < Nb; ++e) {
                u_mean_out[e] += u[e];
                K_mean_out[e] += K[e];
                if (K[e] < minK) minK = K[e];
                if (K[e] > maxK) maxK = K[e];
            }
            nm += 1;
        }
    }
    for (int e = 0; e < Nb; ++e) {
        u_mean_out[e] /= (double)nm;
        K_mean_out[e] /= (double)nm;
        u_mid_out[e]  /= (double)nm_mid;
    }
    *min_K_out = minK;
    *max_K_out = maxK;
    *clip_hits_out = clip_hits;
    free(th_ref); free(th_pert); free(u); free(K); free(res); free(acc);
    return 0;
}

/* 2. Fixed-Scale Conserved-Budget CliffordCLR (direct alignment, zero c_inf pinning) */
int run_std_conserved_ch_3d(int L, double beta, double K_init, int n_pre, int n_epochs,
                            int sw_per_ep, double eta_dt, uint32_t k0, uint32_t k1,
                            double *K_final_out, double *min_K_out, double *max_K_out, double *mean_K_out) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *th = calloc((size_t)Ns, sizeof(double));
    double *K = malloc((size_t)Nb * sizeof(double));
    double *c_acc = calloc((size_t)Nb, sizeof(double));
    double *drift = malloc((size_t)Nb * sizeof(double));
    for (int e = 0; e < Nb; ++e) K[e] = K_init;

    uint32_t sw = 0;
    for (int i = 0; i < n_pre; ++i) mc_sweep_single_3d(L, th, K, beta, 2, k0, k1, sw++);

    for (int ep = 0; ep < n_epochs; ++ep) {
        memset(c_acc, 0, (size_t)Nb * sizeof(double));
        for (int i = 0; i < sw_per_ep; ++i) {
            mc_sweep_single_3d(L, th, K, beta, 2, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        c_acc[3 * s + 0] += cos(th[(xp * L + y) * L + z] - th[s]);
                        c_acc[3 * s + 1] += cos(th[(x * L + yp) * L + z] - th[s]);
                        c_acc[3 * s + 2] += cos(th[(x * L + y) * L + zp] - th[s]);
                    }
                }
            }
        }
        double inv = 1.0 / (double)sw_per_ep, sd = 0.0;
        for (int e = 0; e < Nb; ++e) {
            double ce = c_acc[e] * inv;
            if (ce < 0.0) ce = 0.0;
            double d = eta_dt * (ce * bessel_R_U1(K[e]) - K[e] / 3.0);
            drift[e] = d;
            sd += d;
        }
        double lam = sd / (double)Nb;
        for (int e = 0; e < Nb; ++e) {
            double kn = K[e] + (drift[e] - lam);
            if (kn < 1e-6) kn = 1e-6;
            K[e] = kn;
        }
    }

    double mn = K[0], mx = K[0], sm = 0.0;
    for (int e = 0; e < Nb; ++e) {
        K_final_out[e] = K[e];
        if (K[e] < mn) mn = K[e];
        if (K[e] > mx) mx = K[e];
        sm += K[e];
    }
    *min_K_out = mn;
    *max_K_out = mx;
    *mean_K_out = sm / (double)Nb;
    free(th); free(K); free(c_acc); free(drift);
    return 0;
}

/* 3. Unconstrained Standard CliffordCLR under heavy core stress (direct alignment, zero c_inf pinning) */
int run_unconstrained_collapse_3d(int L, double beta, double K_inf, const double *src_in,
                                  int n_pre, int n_epochs, int sw_per_ep, double eta_dt,
                                  uint32_t k0, uint32_t k1,
                                  double *K_final_out, double *min_K_out, double *mean_K_out) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *th = calloc((size_t)Ns, sizeof(double));
    double *K = malloc((size_t)Nb * sizeof(double));
    double *c_acc = calloc((size_t)Nb, sizeof(double));
    for (int e = 0; e < Nb; ++e) K[e] = K_inf;

    uint32_t sw = 0;
    for (int i = 0; i < n_pre; ++i) mc_sweep_single_3d(L, th, K, beta, 2, k0, k1, sw++);

    for (int ep = 0; ep < n_epochs; ++ep) {
        memset(c_acc, 0, (size_t)Nb * sizeof(double));
        for (int i = 0; i < sw_per_ep; ++i) {
            mc_sweep_single_3d(L, th, K, beta, 2, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        c_acc[3 * s + 0] += cos(th[(xp * L + y) * L + z] - th[s]);
                        c_acc[3 * s + 1] += cos(th[(x * L + yp) * L + z] - th[s]);
                        c_acc[3 * s + 2] += cos(th[(x * L + y) * L + zp] - th[s]);
                    }
                }
            }
        }
        double inv = 1.0 / (double)sw_per_ep;
        for (int e = 0; e < Nb; ++e) {
            double ce = c_acc[e] * inv;
            if (ce < 0.0) ce = 0.0;
            double kn = K[e] + eta_dt * (ce * bessel_R_U1(K[e]) - K[e] / 3.0 - src_in[e]);
            if (kn < 1e-8) kn = 1e-8;
            K[e] = kn;
        }
    }

    double mn = K[0], sm = 0.0;
    for (int e = 0; e < Nb; ++e) {
        K_final_out[e] = K[e];
        if (K[e] < mn) mn = K[e];
        sm += K[e];
    }
    *min_K_out = mn;
    *mean_K_out = sm / (double)Nb;
    free(th); free(K); free(c_acc);
    return 0;
}

/* 4. Live Continuing-CLR 3D Painleve-Gullstrand Wave Propagator (4th-Order Exact Adjoint Hamiltonian):
      A_v(phi) = (8(phi[+1]-phi[-1]) - (phi[+2]-phi[-2])) / 12
      Group-velocity factor = (8 cos(k) - 2 cos(2k)) / 6 (= 0.859119 at k=1.0, 0.878 at k=0.95).
      H_PG(phi, pi; K) = 1/2 sum pi^2 + 1/2 sum K (Delta phi)^2 - sum pi (A_v phi)
      Exact discrete work on live K jump: dW_K = 1/2 sum (K_new - K_old) (Delta phi)^2. */
static void pg_rhs_3d(int L, const double *phi, const double *pi,
                      const double *K_norm, const double *vx, const double *vy, const double *vz,
                      double *dphi, double *dpi) {
    const double c12 = 1.0 / 12.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        int xp2 = (xp + 1 == L) ? 0 : xp + 1, xm2 = (xm == 0) ? L - 1 : xm - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            int yp2 = (yp + 1 == L) ? 0 : yp + 1, ym2 = (ym == 0) ? L - 1 : ym - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int zp2 = (zp + 1 == L) ? 0 : zp + 1, zm2 = (zm == 0) ? L - 1 : zm - 1;
                int s = (x * L + y) * L + z;
                int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
                int sxp2 = (xp2 * L + y) * L + z, sxm2 = (xm2 * L + y) * L + z;
                int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
                int syp2 = (x * L + yp2) * L + z, sym2 = (x * L + ym2) * L + z;
                int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
                int szp2 = (x * L + y) * L + zp2, szm2 = (x * L + y) * L + zm2;
                double adv_phi = c12 * (
                    vx[s] * (8.0 * (phi[sxp] - phi[sxm]) - (phi[sxp2] - phi[sxm2]))
                  + vy[s] * (8.0 * (phi[syp] - phi[sym]) - (phi[syp2] - phi[sym2]))
                  + vz[s] * (8.0 * (phi[szp] - phi[szm]) - (phi[szp2] - phi[szm2]))
                );
                dphi[s] = pi[s] - adv_phi;
                double wave_f = K_norm[3 * s + 0] * (phi[sxp] - phi[s]) + K_norm[3 * sxm + 0] * (phi[sxm] - phi[s])
                              + K_norm[3 * s + 1] * (phi[syp] - phi[s]) + K_norm[3 * sym + 1] * (phi[sym] - phi[s])
                              + K_norm[3 * s + 2] * (phi[szp] - phi[s]) + K_norm[3 * szm + 2] * (phi[szm] - phi[s]);
                double div_vpi = c12 * (
                    8.0 * (vx[sxp] * pi[sxp] - vx[sxm] * pi[sxm]) - (vx[sxp2] * pi[sxp2] - vx[sxm2] * pi[sxm2])
                  + 8.0 * (vy[syp] * pi[syp] - vy[sym] * pi[sym]) - (vy[syp2] * pi[syp2] - vy[sym2] * pi[sym2])
                  + 8.0 * (vz[szp] * pi[szp] - vz[szm] * pi[szm]) - (vz[szp2] * pi[szp2] - vz[szm2] * pi[szm2])
                );
                dpi[s] = wave_f - div_vpi;
            }
        }
    }
}

static void pg_energies_3d(int L, const double *phi, const double *pi,
                           const double *K_norm, const double *vx, const double *vy, const double *vz,
                           double *H_pg_out, double *E_comov_out) {
    const double c12 = 1.0 / 12.0;
    double H = 0.0, Ec = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        int xp2 = (xp + 1 == L) ? 0 : xp + 1, xm2 = (xm == 0) ? L - 1 : xm - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            int yp2 = (yp + 1 == L) ? 0 : yp + 1, ym2 = (ym == 0) ? L - 1 : ym - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int zp2 = (zp + 1 == L) ? 0 : zp + 1, zm2 = (zm == 0) ? L - 1 : zm - 1;
                int s = (x * L + y) * L + z;
                int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
                int sxp2 = (xp2 * L + y) * L + z, sxm2 = (xm2 * L + y) * L + z;
                int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
                int syp2 = (x * L + yp2) * L + z, sym2 = (x * L + ym2) * L + z;
                int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
                int szp2 = (x * L + y) * L + zp2, szm2 = (x * L + y) * L + zm2;
                double gx = phi[sxp] - phi[s], gy = phi[syp] - phi[s], gz = phi[szp] - phi[s];
                double ec = 0.5 * pi[s] * pi[s]
                          + 0.5 * (K_norm[3 * s + 0] * gx * gx + K_norm[3 * s + 1] * gy * gy + K_norm[3 * s + 2] * gz * gz);
                double adv = c12 * (
                    vx[s] * (8.0 * (phi[sxp] - phi[sxm]) - (phi[sxp2] - phi[sxm2]))
                  + vy[s] * (8.0 * (phi[syp] - phi[sym]) - (phi[syp2] - phi[sym2]))
                  + vz[s] * (8.0 * (phi[szp] - phi[szm]) - (phi[szp2] - phi[szm2]))
                );
                Ec += ec;
                H += ec - pi[s] * adv;
            }
        }
    }
    *H_pg_out = H;
    *E_comov_out = Ec;
}

static double estimate_sonic_rH(int L, const double *K_norm, const double *vx, const double *vy, const double *vz) {
    double c = 0.5 * (double)L;
    double sum_cout[16];
    int cnt[16];
    for (int i = 0; i < 16; ++i) { sum_cout[i] = 0.0; cnt[i] = 0; }
    for (int x = 0; x < L; ++x) {
        double dx = (double)x - c; if (dx > c) dx -= L; if (dx <= -c) dx += L;
        for (int y = 0; y < L; ++y) {
            double dy = (double)y - c; if (dy > c) dy -= L; if (dy <= -c) dy += L;
            for (int z = 0; z < L; ++z) {
                double dz = (double)z - c; if (dz > c) dz -= L; if (dz <= -c) dz += L;
                double r = sqrt(dx * dx + dy * dy + dz * dz);
                int ri = (int)llround(r);
                if (ri >= 1 && ri < 15) {
                    int s = (x * L + y) * L + z;
                    double ksite = (K_norm[3 * s + 0] + K_norm[3 * s + 1] + K_norm[3 * s + 2]) / 3.0;
                    double vm = sqrt(vx[s] * vx[s] + vy[s] * vy[s] + vz[s] * vz[s]);
                    sum_cout[ri] += sqrt(ksite) - vm;
                    cnt[ri] += 1;
                }
            }
        }
    }
    for (int ri = 2; ri < 13; ++ri) {
        if (cnt[ri] > 0 && cnt[ri + 1] > 0) {
            double c1 = sum_cout[ri] / (double)cnt[ri];
            double c2 = sum_cout[ri + 1] / (double)cnt[ri + 1];
            if (c1 < 0.0 && c2 >= 0.0) {
                return (double)ri + (-c1) / (c2 - c1 + 1e-30);
            }
        }
    }
    return 0.0;
}

int run_live_pg_horizon_3d(int L, int live_clr, int live_flux_on, int use_dynamic_rH,
                           const double *u_init, const double *src_in,
                           const double *vx, const double *vy, const double *vz,
                           const double *phi0, const double *pi0,
                           double beta, double K_inf, double c_inf,
                           double dt, int n_steps, int clr_stride, int sw_per_clr, double eta_dt,
                           uint32_t k0, uint32_t k1, double r_cut_fallback,
                           double *r_mean_traj, double *out_frac_traj, double *stats_out) {
    int Ns = L * L * L, Nb = 3 * Ns;
    double *phi = malloc((size_t)Ns * sizeof(double)), *pi = malloc((size_t)Ns * sizeof(double));
    double *k1p = malloc((size_t)Ns * sizeof(double)), *k1v = malloc((size_t)Ns * sizeof(double));
    double *k2p = malloc((size_t)Ns * sizeof(double)), *k2v = malloc((size_t)Ns * sizeof(double));
    double *k3p = malloc((size_t)Ns * sizeof(double)), *k3v = malloc((size_t)Ns * sizeof(double));
    double *k4p = malloc((size_t)Ns * sizeof(double)), *k4v = malloc((size_t)Ns * sizeof(double));
    double *tp  = malloc((size_t)Ns * sizeof(double)), *tv  = malloc((size_t)Ns * sizeof(double));
    double *u   = malloc((size_t)Nb * sizeof(double)), *K   = malloc((size_t)Nb * sizeof(double));
    double *K_norm = malloc((size_t)Nb * sizeof(double));
    double *res = malloc((size_t)Nb * sizeof(double)), *acc = calloc((size_t)Nb, sizeof(double));
    double *th_ref = calloc((size_t)Ns, sizeof(double)), *th_pert = calloc((size_t)Ns, sizeof(double));

    memcpy(phi, phi0, (size_t)Ns * sizeof(double));
    memcpy(pi,  pi0,  (size_t)Ns * sizeof(double));

    double src_bar = 0.0, min_K_during = K_inf;
    for (int e = 0; e < Nb; ++e) {
        u[e] = u_init[e];
        K[e] = K_inf * exp(u[e]);
        K_norm[e] = exp(u[e]);
        if (K[e] < min_K_during) min_K_during = K[e];
        src_bar += src_in[e];
    }
    src_bar /= (double)Nb;

    uint32_t sw = 0;
    if (live_clr) {
        for (int i = 0; i < 16; ++i) mc_sweep_coupled_3d(L, th_ref, th_pert, K_inf, K, beta, 2, k0, k1, sw++);
    }

    double H0 = 0.0, Ec0 = 0.0;
    pg_energies_3d(L, phi, pi, K_norm, vx, vy, vz, &H0, &Ec0);

    double rH_init = use_dynamic_rH ? estimate_sonic_rH(L, K_norm, vx, vy, vz) : r_cut_fallback;
    double rH_curr = (rH_init > 0.0) ? rH_init : r_cut_fallback;

    double c = 0.5 * (double)L, sum_sq_dk = 0.0, W_K_total = 0.0;
    double min_out_frac = 1.0;
    int n_clr = 0;
    long long clip_hits = 0;

    for (int st = 0; st <= n_steps; ++st) {
        double wsum = 0.0, wrsum = 0.0, wout = 0.0;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1 == L) ? 0 : x + 1;
            double dx = (double)x - c; if (dx > c) dx -= L; if (dx <= -c) dx += L;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1 == L) ? 0 : y + 1;
                double dy = (double)y - c; if (dy > c) dy -= L; if (dy <= -c) dy += L;
                for (int z = 0; z < L; ++z) {
                    int zp = (z + 1 == L) ? 0 : z + 1;
                    double dz = (double)z - c; if (dz > c) dz -= L; if (dz <= -c) dz += L;
                    int s = (x * L + y) * L + z;
                    double r = sqrt(dx * dx + dy * dy + dz * dz);
                    double gx = phi[(xp * L + y) * L + z] - phi[s];
                    double gy = phi[(x * L + yp) * L + z] - phi[s];
                    double gz = phi[(x * L + y) * L + zp] - phi[s];
                    double en = 0.5 * pi[s] * pi[s]
                              + 0.5 * (K_norm[3 * s + 0] * gx * gx + K_norm[3 * s + 1] * gy * gy + K_norm[3 * s + 2] * gz * gz);
                    wsum += en; wrsum += r * en;
                    if (r > rH_curr) wout += en;
                }
            }
        }
        r_mean_traj[st] = (wsum > 1e-30) ? (wrsum / wsum) : 0.0;
        out_frac_traj[st] = (wsum > 1e-30) ? (wout / wsum) : 0.0;
        if (out_frac_traj[st] < min_out_frac) min_out_frac = out_frac_traj[st];
        if (st == n_steps) break;

        pg_rhs_3d(L, phi, pi, K_norm, vx, vy, vz, k1p, k1v);
        for (int s = 0; s < Ns; ++s) { tp[s] = phi[s] + 0.5 * dt * k1p[s]; tv[s] = pi[s] + 0.5 * dt * k1v[s]; }
        pg_rhs_3d(L, tp, tv, K_norm, vx, vy, vz, k2p, k2v);
        for (int s = 0; s < Ns; ++s) { tp[s] = phi[s] + 0.5 * dt * k2p[s]; tv[s] = pi[s] + 0.5 * dt * k2v[s]; }
        pg_rhs_3d(L, tp, tv, K_norm, vx, vy, vz, k3p, k3v);
        for (int s = 0; s < Ns; ++s) { tp[s] = phi[s] + dt * k3p[s]; tv[s] = pi[s] + dt * k3v[s]; }
        pg_rhs_3d(L, tp, tv, K_norm, vx, vy, vz, k4p, k4v);
        for (int s = 0; s < Ns; ++s) {
            phi[s] += (dt / 6.0) * (k1p[s] + 2.0 * k2p[s] + 2.0 * k3p[s] + k4p[s]);
            pi[s]  += (dt / 6.0) * (k1v[s] + 2.0 * k2v[s] + 2.0 * k3v[s] + k4v[s]);
        }

        if (live_clr && ((st + 1) % clr_stride == 0)) {
            memset(acc, 0, (size_t)Nb * sizeof(double));
            for (int i = 0; i < sw_per_clr; ++i) {
                mc_sweep_coupled_3d(L, th_ref, th_pert, K_inf, K, beta, 2, k0, k1, sw++);
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1;
                        for (int z = 0; z < L; ++z) {
                            int zp = (z + 1 == L) ? 0 : z + 1;
                            int s = (x * L + y) * L + z;
                            acc[3 * s + 0] += cos(th_pert[(xp * L + y) * L + z] - th_pert[s])
                                            - cos(th_ref[(xp * L + y) * L + z] - th_ref[s]);
                            acc[3 * s + 1] += cos(th_pert[(x * L + yp) * L + z] - th_pert[s])
                                            - cos(th_ref[(x * L + yp) * L + z] - th_ref[s]);
                            acc[3 * s + 2] += cos(th_pert[(x * L + y) * L + zp] - th_pert[s])
                                            - cos(th_ref[(x * L + y) * L + zp] - th_ref[s]);
                        }
                    }
                }
            }
            double inv = 1.0 / (double)sw_per_clr;
            for (int e = 0; e < Nb; ++e) {
                double ce = c_inf + acc[e] * inv;
                if (ce < 0.0) ce = 0.0;
                res[e] = ce * bessel_R_U1(K[e]) - K[e] / 3.0;
            }
            double sum_u = 0.0;
            if (live_flux_on) {
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
                        for (int z = 0; z < L; ++z) {
                            int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                            int s = (x * L + y) * L + z;
                            int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
                            int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
                            int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
                            for (int mu = 0; mu < 3; ++mu) {
                                int e = 3 * s + mu;
                                double L_res = 6.0 * res[e]
                                             - (res[3 * sxp + mu] + res[3 * sxm + mu]
                                              + res[3 * syp + mu] + res[3 * sym + mu]
                                              + res[3 * szp + mu] + res[3 * szm + mu]);
                                u[e] += eta_dt * (L_res - (src_in[e] - src_bar));
                                if (u[e] < -9.0) { u[e] = -9.0; clip_hits += 1; }
                                if (u[e] >  4.0) { u[e] =  4.0; clip_hits += 1; }
                                sum_u += u[e];
                            }
                        }
                    }
                }
            } else {
                double mean_res = 0.0;
                for (int e = 0; e < Nb; ++e) mean_res += res[e];
                mean_res /= (double)Nb;
                for (int e = 0; e < Nb; ++e) {
                    u[e] += eta_dt * ((res[e] - mean_res) - (src_in[e] - src_bar));
                    if (u[e] < -9.0) { u[e] = -9.0; clip_hits += 1; }
                    if (u[e] >  4.0) { u[e] =  4.0; clip_hits += 1; }
                    sum_u += u[e];
                }
            }
            double mu_bar = sum_u / (double)Nb;
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        double grads[3] = {
                            phi[(xp * L + y) * L + z] - phi[s],
                            phi[(x * L + yp) * L + z] - phi[s],
                            phi[(x * L + y) * L + zp] - phi[s]
                        };
                        for (int mu = 0; mu < 3; ++mu) {
                            int e = 3 * s + mu;
                            u[e] -= mu_bar;
                            double kn_abs = K_inf * exp(u[e]);
                            double kn_nrm = exp(u[e]);
                            double dk = kn_abs - K[e];
                            W_K_total += 0.5 * (kn_nrm - K_norm[e]) * grads[mu] * grads[mu];
                            sum_sq_dk += dk * dk;
                            K[e] = kn_abs;
                            K_norm[e] = kn_nrm;
                            if (kn_abs < min_K_during) min_K_during = kn_abs;
                        }
                    }
                }
            }
            if (use_dynamic_rH) {
                double rH_new = estimate_sonic_rH(L, K_norm, vx, vy, vz);
                if (rH_new > 0.0) rH_curr = rH_new;
            }
            n_clr += 1;
        }
    }

    double Hf = 0.0, Ecf = 0.0;
    pg_energies_3d(L, phi, pi, K_norm, vx, vy, vz, &Hf, &Ecf);

    double ext_sum = 0.0;
    int ext_cnt = 0;
    for (int x = 0; x < L; ++x) {
        double dx = (double)x - c; if (dx > c) dx -= L; if (dx <= -c) dx += L;
        for (int y = 0; y < L; ++y) {
            double dy = (double)y - c; if (dy > c) dy -= L; if (dy <= -c) dy += L;
            for (int z = 0; z < L; ++z) {
                double dz = (double)z - c; if (dz > c) dz -= L; if (dz <= -c) dz += L;
                double r = sqrt(dx * dx + dy * dy + dz * dz);
                if (r > 11.0) {
                    int s = (x * L + y) * L + z;
                    ext_sum += (K_norm[3 * s + 0] + K_norm[3 * s + 1] + K_norm[3 * s + 2]) / 3.0;
                    ext_cnt += 1;
                }
            }
        }
    }

    stats_out[0] = (n_clr > 0) ? sqrt(sum_sq_dk / ((double)n_clr * (double)Nb)) : 0.0;
    stats_out[1] = H0;
    stats_out[2] = Hf;
    stats_out[3] = W_K_total;
    stats_out[4] = Ec0;
    stats_out[5] = Ecf;
    stats_out[6] = min_K_during;
    stats_out[7] = (ext_cnt > 0) ? (ext_sum / (double)ext_cnt) : 0.0;
    stats_out[8] = (double)clip_hits;
    stats_out[9] = rH_init;
    stats_out[10] = rH_curr;
    stats_out[11] = min_out_frac;

    free(phi); free(pi); free(k1p); free(k1v); free(k2p); free(k2v);
    free(k3p); free(k3v); free(k4p); free(k4v); free(tp); free(tv);
    free(u); free(K); free(K_norm); free(res); free(acc); free(th_ref); free(th_pert);
    return 0;
}
"""


def compile_c99_engine() -> ctypes.CDLL:
    tmpdir = Path(tempfile.mkdtemp(prefix="exp_lp109_r2_"))
    src = tmpdir / "engine109_r2.c"
    lib_path = tmpdir / "libengine109_r2.so"
    src.write_text(_C99_SRC)
    subprocess.run(["clang", "-O3", "-shared", "-fPIC", "-lm", str(src), "-o", str(lib_path)], check=True)
    lib = ctypes.CDLL(str(lib_path))
    dp = ctypes.POINTER(ctypes.c_double)
    llp = ctypes.POINTER(ctypes.c_longlong)

    lib.run_clr_field_3d.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        dp, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_double,
        ctypes.c_uint32, ctypes.c_uint32, dp, dp, dp, dp, dp, llp,
    ]
    lib.run_clr_field_3d.restype = ctypes.c_int

    lib.run_std_conserved_ch_3d.argtypes = [
        ctypes.c_int, ctypes.c_double, ctypes.c_double,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_double,
        ctypes.c_uint32, ctypes.c_uint32, dp, dp, dp, dp,
    ]
    lib.run_std_conserved_ch_3d.restype = ctypes.c_int

    lib.run_unconstrained_collapse_3d.argtypes = [
        ctypes.c_int, ctypes.c_double, ctypes.c_double, dp,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_double,
        ctypes.c_uint32, ctypes.c_uint32, dp, dp, dp,
    ]
    lib.run_unconstrained_collapse_3d.restype = ctypes.c_int

    lib.run_live_pg_horizon_3d.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        dp, dp, dp, dp, dp, dp, dp,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_double,
        ctypes.c_uint32, ctypes.c_uint32, ctypes.c_double, dp, dp, dp,
    ]
    lib.run_live_pg_horizon_3d.restype = ctypes.c_int
    return lib


# ==============================================================================
# LATTICE GREEN'S FUNCTION & GEOMETRY HELPERS
# ==============================================================================

def exact_6bond_massless_G_shells(L: int) -> dict[int, float]:
    """Exact 3D periodic massless lattice Green's function for the 6-bond origin source."""
    k = 2.0 * math.pi * np.fft.fftfreq(L)
    KX, KY, KZ = np.meshgrid(k, k, k, indexing="ij")
    lam = 2.0 * (1.0 - np.cos(KX)) + 2.0 * (1.0 - np.cos(KY)) + 2.0 * (1.0 - np.cos(KZ))
    inv_lam = np.zeros_like(lam)
    mask = lam > 1e-14
    inv_lam[mask] = 1.0 / lam[mask]
    coords = np.arange(L, dtype=np.float64)
    rc = np.where(coords <= L // 2, coords, coords - L)
    RX, RY, RZ = np.meshgrid(rc, rc, rc, indexing="ij")
    G3 = np.zeros((L, L, L, 3), dtype=np.float64)
    for mu in range(3):
        src_mu = np.zeros((L, L, L), dtype=np.float64)
        src_mu[0, 0, 0] = 1.0
        if mu == 0:
            src_mu[L - 1, 0, 0] = 1.0
        elif mu == 1:
            src_mu[0, L - 1, 0] = 1.0
        else:
            src_mu[0, 0, L - 1] = 1.0
        G3[:, :, :, mu] = np.fft.ifftn(np.fft.fftn(src_mu) * inv_lam).real
    out: dict[int, float] = {}
    for r in range(0, L // 2):
        vals = []
        for mu, (ox, oy, oz) in enumerate(((0.5, 0.0, 0.0), (0.0, 0.5, 0.0), (0.0, 0.0, 0.5))):
            d = np.sqrt((RX + ox) ** 2 + (RY + oy) ** 2 + (RZ + oz) ** 2)
            m = np.rint(d) == r
            if np.any(m):
                vals.append(float(np.mean(G3[:, :, :, mu][m])))
        out[r] = float(np.mean(vals)) if vals else 0.0
    return out


def shell_profile_bonds(L: int, field_Nb: np.ndarray) -> dict[int, float]:
    arr = field_Nb.reshape(L, L, L, 3)
    coords = np.arange(L, dtype=np.float64)
    rc = np.where(coords <= L // 2, coords, coords - L)
    RX, RY, RZ = np.meshgrid(rc, rc, rc, indexing="ij")
    out: dict[int, float] = {}
    for r in range(0, L // 2):
        vals = []
        for mu, (ox, oy, oz) in enumerate(((0.5, 0.0, 0.0), (0.0, 0.5, 0.0), (0.0, 0.0, 0.5))):
            d = np.sqrt((RX + ox) ** 2 + (RY + oy) ** 2 + (RZ + oz) ** 2)
            m = np.rint(d) == r
            if np.any(m):
                vals.append(float(np.mean(arr[:, :, :, mu][m])))
        out[r] = float(np.mean(vals)) if vals else 0.0
    return out


def lowest_fourier_amp(L: int, u_Nb: np.ndarray) -> float:
    u3 = (-u_Nb).reshape(L, L, L, 3).mean(axis=3)
    F = np.abs(np.fft.fftn(u3))
    return float(F[1, 0, 0] + F[0, 1, 0] + F[0, 0, 1]) / 3.0


def make_6bond_origin_source(L: int, h: float) -> np.ndarray:
    src = np.zeros(3 * (L ** 3), dtype=np.float64)
    cm = L - 1
    for idx in (3 * 0 + 0, 3 * (cm * L * L) + 0, 3 * 0 + 1, 3 * (cm * L) + 1, 3 * 0 + 2, 3 * cm + 2):
        src[idx] = h
    return np.ascontiguousarray(src, dtype=np.float64)


def make_gaussian_core_source(L: int, amp: float, sigma: float, centered: bool = True) -> np.ndarray:
    c = 0.5 * L if centered else 0.0
    x = np.arange(L, dtype=np.float64)[:, None, None]
    y = np.arange(L, dtype=np.float64)[None, :, None]
    z = np.arange(L, dtype=np.float64)[None, None, :]
    dx = (x - c + 0.5 * L) % L - 0.5 * L
    dy = (y - c + 0.5 * L) % L - 0.5 * L
    dz = (z - c + 0.5 * L) % L - 0.5 * L
    src = np.zeros((L, L, L, 3), dtype=np.float64)
    for mu, (ox, oy, oz) in enumerate(((0.5, 0.0, 0.0), (0.0, 0.5, 0.0), (0.0, 0.0, 0.5))):
        rb = np.sqrt((dx + ox) ** 2 + (dy + oy) ** 2 + (dz + oz) ** 2)
        src[:, :, :, mu] = amp * np.exp(-0.5 * (rb / sigma) ** 2)
    return np.ascontiguousarray(src.ravel(), dtype=np.float64)


def make_subsonic_inflow_river(L: int, v_max: float) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Strictly subsonic-on-Frozen smooth radial inflow velocity field (|v|_max = v_max < 1)."""
    c = 0.5 * L
    x = np.arange(L, dtype=np.float64)[:, None, None]
    y = np.arange(L, dtype=np.float64)[None, :, None]
    z = np.arange(L, dtype=np.float64)[None, None, :]
    dx = (x - c + c) % L - c
    dy = (y - c + c) % L - c
    dz = (z - c + c) % L - c
    r_site = np.sqrt(dx * dx + dy * dy + dz * dz)
    v_mag = (r_site / 3.4) / (1.0 + (r_site / 5.8) ** 2.8) * np.exp(-0.5 * (r_site / 11.5) ** 2)
    v_mag = v_max * v_mag / float(np.max(v_mag))
    inv_r = np.zeros_like(r_site)
    inv_r[r_site > 1e-12] = 1.0 / r_site[r_site > 1e-12]
    vx = np.ascontiguousarray((-v_mag * dx * inv_r).ravel(), dtype=np.float64)
    vy = np.ascontiguousarray((-v_mag * dy * inv_r).ravel(), dtype=np.float64)
    vz = np.ascontiguousarray((-v_mag * dz * inv_r).ravel(), dtype=np.float64)
    return r_site, v_mag, vx, vy, vz


def fit_r2_and_slope_vs_G0(prof: dict[int, float], G0: dict[int, float], L: int) -> dict[str, Any]:
    rf = L // 2 - 1
    emp = np.array([prof[r] - prof[rf] for r in range(1, rf)], dtype=np.float64)
    ref = np.array([G0[r] - G0[rf] for r in range(1, rf)], dtype=np.float64)
    denom = float(np.dot(ref, ref))
    slope = float(np.dot(emp, ref) / denom) if denom > 1e-30 else 0.0
    ss_tot = float(np.sum((emp - float(np.mean(emp))) ** 2))
    ss_res = float(np.sum((emp - slope * ref) ** 2))
    r2 = (1.0 - ss_res / ss_tot) if ss_tot > 1e-30 else 0.0

    # Far-shell fit excluding r = 1 (eliminating innermost-shell leverage weight!)
    ef, rf2 = emp[1:], ref[1:]
    df = float(np.dot(rf2, rf2))
    slope_far = float(np.dot(ef, rf2) / df) if df > 1e-30 else 0.0
    st_f = float(np.sum((ef - float(np.mean(ef))) ** 2))
    sr_f = float(np.sum((ef - slope_far * rf2) ** 2))
    r2_far = (1.0 - sr_f / st_f) if st_f > 1e-30 else 0.0

    outer_ratio = float(emp[-1] / (slope * ref[-1])) if abs(slope * ref[-1]) > 1e-30 else 0.0
    return {
        "r2": float(r2),
        "r2_far_r_ge_2": float(r2_far),
        "slope": float(slope),
        "slope_far_r_ge_2": float(slope_far),
        "outer_over_fit": float(outer_ratio),
        "emp": [float(v) for v in emp],
        "ref": [float(v) for v in ref],
    }


# ==============================================================================
# PART C0 — PROVENANCE & 55-DIGIT MODULE 109 ANALYTICAL FIXTURES (G1, G2)
# ==============================================================================

def run_c0_fixtures(allow_dirty: bool, ops: dict[str, float]) -> dict[str, Any]:
    t0 = time.perf_counter()
    head, dirty = git_info(REPO_ROOT)
    ok_107a, sha_107a = verify_sidecar(IN_107A_JSON)
    mod109_ok = MOD109_LEAN.exists()
    mod109_sha = sha256_file(MOD109_LEAN) if mod109_ok else ""

    mp.mp.dps = 55
    # 1. Fixed-scale conserved-budget screening (+3/2) & Cahn-Hilliard instability (-1/2) on L3 dipole
    I3 = mp.eye(3)
    T = mp.matrix([[mp.mpf("0.5"), mp.mpf("0.5"), mp.mpf("0")],
                   [mp.mpf("0.5"), mp.mpf("0"),   mp.mpf("0.5")],
                   [mp.mpf("0"),   mp.mpf("0.5"), mp.mpf("0.5")]])
    L3 = 2 * (I3 - T)
    sdip = mp.matrix([1, 0, -1])
    v_scr = (mp.mpf("0.5") * I3 + L3) * sdip
    v_ch  = (mp.mpf("-1.5") * I3 + L3) * sdip
    err_ch = max(
        max(abs(v_scr[i, 0] - mp.mpf("1.5") * sdip[i, 0]) for i in range(3)),
        max(abs(v_ch[i, 0]  - mp.mpf("-0.5") * sdip[i, 0]) for i in range(3)),
    )

    # 2. Diffusive-flux exact Pauli-Villars decomposition & living G_N amplification (exact R_u = K_inf normalization!)
    R_u = mp.mpf(str(ops["FAR_K_INF"]))
    f0 = mp.mpf(str(ops["FAR_F0"]))
    chi = mp.mpf(str(ops["FAR_CHI_UNIF"]))
    dgap = f0 - chi
    p1 = mp.mpf("0.35")
    lam = mp.mpf("0.25")
    m_uv_sq = dgap / p1
    G_liv = 1 / (R_u * dgap)
    G_loc = 1 / (R_u * f0)
    lhs_pv = 1 / (R_u * lam * (dgap + p1 * lam))
    rhs_pv = G_liv * (1 / lam - 1 / (lam + m_uv_sq))
    err_pv = max(abs(lhs_pv - rhs_pv), abs((G_liv / G_loc) - (f0 / (f0 - chi))))

    # 3. Painleve-Gullstrand horizon r_H = 17/12, surface gravity kappa_H = (1/2) sqrt(K_inf), T_H > 0
    Kinf = mp.mpf(str(ops["FAR_K_INF"]))
    v_sub = mp.mpf("0.75") * mp.sqrt(Kinf)
    r_H = mp.mpf(17) / mp.mpf(12)
    K_rH = (mp.mpf(1) / 4 + mp.mpf(3) / 4 * (r_H - 1)) * Kinf
    c_out_H = mp.sqrt(K_rH) - v_sub
    kappa_H_num = (mp.mpf(3) / 4 * Kinf) / (2 * mp.sqrt(K_rH))
    kappa_H_exact = mp.mpf("0.5") * mp.sqrt(Kinf)
    T_H = kappa_H_exact / (2 * mp.pi)
    err_pg = max(abs(c_out_H), abs(kappa_H_num - kappa_H_exact))

    # 4. v = 0 optical trapping impedance reflectance R(1/4) = 1/9 & slowness elevation
    alpha = mp.mpf(1) / mp.mpf(4)
    refl = ((1 - mp.sqrt(alpha)) / (1 + mp.sqrt(alpha))) ** 2
    err_trap = abs(refl - mp.mpf(1) / mp.mpf(9))
    slowness_ok = (1 / mp.sqrt(alpha * Kinf)) > (1 / mp.sqrt(Kinf))

    g2_pass = (
        float(err_ch) < 1e-45
        and float(err_pv) < 1e-45
        and float(err_pg) < 1e-45
        and float(err_trap) < 1e-45
        and bool(T_H > 0)
        and bool(slowness_ok)
    )
    return {
        "elapsed_s": time.perf_counter() - t0,
        "git_head": head,
        "git_dirty": dirty,
        "mod109_lean_sha256": mod109_sha,
        "in_107a_json_sidecar_ok": ok_107a,
        "in_107a_json_sha256": sha_107a,
        "philox_namespace": hex(ACTIVE_PHILOX_NS),
        "calibrated_107a_ops": ops,
        "mp55_err_ch_dichotomy": float(err_ch),
        "mp55_err_pauli_villars_and_GN": float(err_pv),
        "mp55_err_pg_horizon_kappa": float(err_pg),
        "mp55_err_optical_reflectance": float(err_trap),
        "acoustic_hawking_temp_fixture": float(T_H),
        "G1_fixtures_ok": bool(mod109_ok and ok_107a and (allow_dirty or (not dirty))),
        "G2_pass": bool(g2_pass),
    }


# ==============================================================================
# PART C1 — FIXED-SCALE CONSERVED-BUDGET CAHN-HILLIARD COARSENING NO-GO (H1)
# ==============================================================================

def _run_c1_block(lib: ctypes.CDLL, L: int, stage_id: int, blk: int, K_smooth: float) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    k0, k1 = make_109_philox_key(stage_id, blk, f"C1_L{L}_b{blk}")
    Nb = 3 * (L ** 3)

    def _run_arm(K_init: float) -> dict[str, float]:
        Kf = np.zeros(Nb, dtype=np.float64)
        mn, mx, mk = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        lib.run_std_conserved_ch_3d(
            L, C1_BETA, K_init, C1_N_PRE, C1_N_EPOCHS, C1_SWEEPS, C1_ETA_DT,
            k0, k1, Kf.ctypes.data_as(dp), ctypes.byref(mn), ctypes.byref(mx), ctypes.byref(mk),
        )
        K3 = Kf.reshape(L, L, L, 3).mean(axis=3)
        F = np.abs(np.fft.fftn(K3 - float(np.mean(K3)))) ** 2 / float(L ** 6)
        pq = float(F[1, 0, 0] + F[0, 1, 0] + F[0, 0, 1]) / 3.0
        return {
            "min_K": float(mn.value),
            "max_K": float(mx.value),
            "mean_K": float(mk.value),
            "budget_drift": abs(float(mk.value) - K_init),
            "std_K": float(np.std(Kf)),
            "span_K": float(mx.value - mn.value),
            "P_qmin": pq,
        }

    spin = _run_arm(C1_K_SPINODAL)
    smth = _run_arm(K_smooth)
    return {
        "block": blk,
        "L": L,
        "spinodal": spin,
        "smooth": smth,
        "std_margin_vs_0p50": spin["std_K"] - 0.50,
        "span_margin_vs_1p50": spin["span_K"] - 1.50,
        "smooth_std_margin": 0.15 - smth["std_K"],
        "std_diff_spin_minus_smooth": spin["std_K"] - smth["std_K"],
        "pq_diff_spin_minus_smooth": spin["P_qmin"] - smth["P_qmin"],
    }


def run_c1_cahn_hilliard(lib: ctypes.CDLL, ops: dict[str, float], n_blocks: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    K_smooth = ops["NEAR_K_INF"]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs12 = [ex.submit(_run_c1_block, lib, 12, 1, b, K_smooth) for b in range(n_blocks)]
        n_l16 = min(4, n_blocks)
        futs16 = [ex.submit(_run_c1_block, lib, 16, 2, b, K_smooth) for b in range(n_l16)]
        blocks12 = [f.result() for f in futs12]
        blocks16 = [f.result() for f in futs16]

    sub = {
        "spinodal_std_gt_0p50": exact_sign_summary(np.array([b["std_margin_vs_0p50"] for b in blocks12])),
        "spinodal_span_gt_1p50": exact_sign_summary(np.array([b["span_margin_vs_1p50"] for b in blocks12])),
        "smooth_std_lt_0p15": exact_sign_summary(np.array([b["smooth_std_margin"] for b in blocks12])),
        "std_spin_gt_smooth": exact_sign_summary(np.array([b["std_diff_spin_minus_smooth"] for b in blocks12])),
        "pq_spin_gt_smooth": exact_sign_summary(np.array([b["pq_diff_spin_minus_smooth"] for b in blocks12])),
    }
    p_h1 = max(v["p_sign_exact_one_sided"] for v in sub.values())
    max_budget_drift = max(
        max(b["spinodal"]["budget_drift"], b["smooth"]["budget_drift"])
        for b in (blocks12 + blocks16)
    )
    l16_pass_cnt = sum(
        1 for b in blocks16
        if b["spinodal"]["std_K"] > 0.50 and b["smooth"]["std_K"] < 0.15 and b["pq_diff_spin_minus_smooth"] > 0.0
    )
    return {
        "elapsed_s": time.perf_counter() - t0,
        "beta": C1_BETA,
        "K_spinodal": C1_K_SPINODAL,
        "K_smooth": K_smooth,
        "L12_blocks": blocks12,
        "L16_corroboration_blocks": blocks16,
        "max_budget_drift": float(max_budget_drift),
        "L16_corroboration_pass": int(l16_pass_cnt),
        "L16_corroboration_n": len(blocks16),
        "subtests": sub,
        "p_H1_iut": float(p_h1),
    }


# ==============================================================================
# PART C2 — CONVERGED ZERO-PARAMETER DIFFUSIVE-FLUX LIVING CLIFFORDCLR (H2)
# ==============================================================================

def _run_c2_block(lib: ctypes.CDLL, ops: dict[str, float], L: int, stage_id: int, blk: int,
                  regime: str, mode: int, n_epochs: int, h: float,
                  G0: dict[int, float], run_yukawa: bool, s_loc: float,
                  sw_per_ep: int = C2_SWEEPS, eta_dt: float = C2_ETA_DT) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    k0, k1 = make_109_philox_key(stage_id, blk, f"C2_{regime}_m{mode}_L{L}_b{blk}")
    Nb = 3 * (L ** 3)
    beta = ops["FAR_BETA"] if regime == "far" else ops["NEAR_BETA"]
    K_inf = ops["FAR_K_INF"] if regime == "far" else ops["NEAR_K_INF"]
    c_inf = ops["FAR_C_INF"] if regime == "far" else ops["NEAR_C_INF"]
    src = make_6bond_origin_source(L, h)

    uL, KL, uMid = np.zeros(Nb, dtype=np.float64), np.zeros(Nb, dtype=np.float64), np.zeros(Nb, dtype=np.float64)
    mnL, mxL, clipsL = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
    lib.run_clr_field_3d(
        L, mode, 1, beta, K_inf, c_inf, src.ctypes.data_as(dp),
        C2_N_PRE, n_epochs, sw_per_ep, eta_dt, k0, k1,
        uL.ctypes.data_as(dp), KL.ctypes.data_as(dp), uMid.ctypes.data_as(dp),
        ctypes.byref(mnL), ctypes.byref(mxL), ctypes.byref(clipsL),
    )

    fit_liv = fit_r2_and_slope_vs_G0(shell_profile_bonds(L, -uL), G0, L)
    gamma_liv = fit_liv["slope"] / s_loc if s_loc > 1e-30 else 0.0
    qmin_end = lowest_fourier_amp(L, uL)
    qmin_mid = lowest_fourier_amp(L, uMid)
    qmin_drift = abs(qmin_end - qmin_mid) / (abs(qmin_end) + 1e-30)

    rec: dict[str, Any] = {
        "block": blk,
        "L": L,
        "regime": regime,
        "mode": mode,
        "min_K": float(mnL.value),
        "max_K": float(mxL.value),
        "clip_hits": int(clipsL.value),
        "r2_flux_vs_G0": fit_liv["r2"],
        "r2_far_r_ge_2": fit_liv["r2_far_r_ge_2"],
        "outer_over_fit": fit_liv["outer_over_fit"],
        "qmin_mid": qmin_mid,
        "qmin_end": qmin_end,
        "qmin_drift_rel": float(qmin_drift),
        "G_N_flux_slope": fit_liv["slope"],
        "G_N_local_slope": float(s_loc),
        "G_N_amp_ratio": float(gamma_liv),
        "emp_shells_diff": fit_liv["emp"],
        "ref_G0_diff": fit_liv["ref"],
    }

    if run_yukawa:
        uY, KY, uYMid = np.zeros(Nb, dtype=np.float64), np.zeros(Nb, dtype=np.float64), np.zeros(Nb, dtype=np.float64)
        mnY, mxY, clipsY = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
        lib.run_clr_field_3d(
            L, mode, 0, beta, K_inf, c_inf, src.ctypes.data_as(dp),
            C2_N_PRE, n_epochs, sw_per_ep, eta_dt, k0, k1,
            uY.ctypes.data_as(dp), KY.ctypes.data_as(dp), uYMid.ctypes.data_as(dp),
            ctypes.byref(mnY), ctypes.byref(mxY), ctypes.byref(clipsY),
        )
        fit_yuk = fit_r2_and_slope_vs_G0(shell_profile_bonds(L, -uY), G0, L)
        rec["yukawa_clip_hits"] = int(clipsY.value)
        rec["r2_yukawa_vs_G0"] = fit_yuk["r2"]
        rec["r2_yukawa_far_r_ge_2"] = fit_yuk["r2_far_r_ge_2"]
        rec["yukawa_shells_diff"] = fit_yuk["emp"]
        rec["r2_flux_minus_yukawa"] = float(fit_liv["r2"] - fit_yuk["r2"])
        rec["r2_far_flux_minus_yukawa"] = float(fit_liv["r2_far_r_ge_2"] - fit_yuk["r2_far_r_ge_2"])
        rec["r2_flux_margin_0p99"] = float(fit_liv["r2"] - 0.99)
        rec["r2_far_margin_0p99"] = float(fit_liv["r2_far_r_ge_2"] - 0.99)
        rec["gamma_margin_1p50"] = float(gamma_liv - 1.50)
        rec["min_K_margin_1p0"] = float(mnL.value - 1.0)
    return rec


def run_c2_diffusive_flux_gravity(lib: ctypes.CDLL, ops: dict[str, float], n_blocks: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    dp = ctypes.POINTER(ctypes.c_double)

    G0_map = {L: exact_6bond_massless_G_shells(L) for L in (12, 16, 24)}

    # Deterministic Local-CLR-Flux (mode=0, P=0) baseline slopes with symmetric durations
    s_loc_map: dict[tuple[str, int], dict[str, Any]] = {}
    for key_lbl, regime, L, h, n_ep, eta_use in [
        ("far_L12", "far", 12, C2_H_FAR, C2_EPOCHS_L12, C2_ETA_DT),
        ("far_L16", "far", 16, C2_H_FAR, C2_EPOCHS_L16, C2_ETA_DT),
        ("far_L24", "far", 24, C2_H_FAR, C2_EPOCHS_L24, C2_ETA_DT),
        ("near_L12", "near", 12, C2_H_NEAR, C2_EPOCHS_NEAR, C2_ETA_NEAR),
        ("far_mode2_L12", "far", 12, C2_H_MODE2, C2_EPOCHS_MODE2, C2_ETA_MODE2),
    ]:
        Nb = 3 * (L ** 3)
        beta = ops["FAR_BETA"] if regime == "far" else ops["NEAR_BETA"]
        K_inf = ops["FAR_K_INF"] if regime == "far" else ops["NEAR_K_INF"]
        c_inf = ops["FAR_C_INF"] if regime == "far" else ops["NEAR_C_INF"]
        src = make_6bond_origin_source(L, h)
        uLoc, KLoc, uMid = np.zeros(Nb, dtype=np.float64), np.zeros(Nb, dtype=np.float64), np.zeros(Nb, dtype=np.float64)
        mn, mx, clips = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
        lib.run_clr_field_3d(
            L, 0, 1, beta, K_inf, c_inf, src.ctypes.data_as(dp),
            0, n_ep, 1, eta_use, 0, 0,
            uLoc.ctypes.data_as(dp), KLoc.ctypes.data_as(dp), uMid.ctypes.data_as(dp),
            ctypes.byref(mn), ctypes.byref(mx), ctypes.byref(clips),
        )
        fit_l = fit_r2_and_slope_vs_G0(shell_profile_bonds(L, -uLoc), G0_map[L], L)
        s_loc_map[(key_lbl, L)] = {
            "r2": fit_l["r2"], "slope": fit_l["slope"], "outer_over_fit": fit_l["outer_over_fit"], "shells": fit_l["emp"],
        }

    # Zero-source (h=0) null check on Paired-CRN Diffusive-Flux
    u_null, K_null, u_nm = (np.zeros(3 * (12 ** 3), dtype=np.float64) for _ in range(3))
    mn_n, mx_n, clips_n = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
    k0_n, k1_n = make_109_philox_key(3, 999, "C2_h0_null")
    lib.run_clr_field_3d(
        12, 1, 1, ops["FAR_BETA"], ops["FAR_K_INF"], ops["FAR_C_INF"],
        np.zeros(3 * (12 ** 3), dtype=np.float64).ctypes.data_as(dp),
        C2_N_PRE, 120, C2_SWEEPS, C2_ETA_DT, k0_n, k1_n,
        u_null.ctypes.data_as(dp), K_null.ctypes.data_as(dp), u_nm.ctypes.data_as(dp),
        ctypes.byref(mn_n), ctypes.byref(mx_n), ctypes.byref(clips_n),
    )
    h0_null_max_abs_u = float(np.max(np.abs(u_null)))

    n_corrob = min(4, n_blocks)
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        f12 = [ex.submit(_run_c2_block, lib, ops, 12, 3, b, "far", 1, C2_EPOCHS_L12, C2_H_FAR,
                         G0_map[12], True, s_loc_map[("far_L12", 12)]["slope"]) for b in range(n_blocks)]
        f16 = [ex.submit(_run_c2_block, lib, ops, 16, 4, b, "far", 1, C2_EPOCHS_L16, C2_H_FAR,
                         G0_map[16], True, s_loc_map[("far_L16", 16)]["slope"]) for b in range(n_blocks)]
        f24 = [ex.submit(_run_c2_block, lib, ops, 24, 5, b, "far", 1, C2_EPOCHS_L24, C2_H_FAR,
                         G0_map[24], True, s_loc_map[("far_L24", 24)]["slope"]) for b in range(n_corrob)]
        fnear = [ex.submit(_run_c2_block, lib, ops, 12, 6, b, "near", 1, C2_EPOCHS_NEAR, C2_H_NEAR,
                           G0_map[12], False, s_loc_map[("near_L12", 12)]["slope"],
                           C2_SWEEPS_NEAR, C2_ETA_NEAR) for b in range(n_corrob)]
        fdir = [ex.submit(_run_c2_block, lib, ops, 12, 7, b, "far", 2, C2_EPOCHS_MODE2, C2_H_MODE2,
                          G0_map[12], False, s_loc_map[("far_mode2_L12", 12)]["slope"],
                          C2_SWEEPS_MODE2, C2_ETA_MODE2) for b in range(n_corrob)]
        b12 = [f.result() for f in f12]
        b16 = [f.result() for f in f16]
        b24 = [f.result() for f in f24]
        bnear = [f.result() for f in fnear]
        bdir = [f.result() for f in fdir]

    sub = {
        "L12_r2_flux_gt_0p99": exact_sign_summary(np.array([b["r2_flux_margin_0p99"] for b in b12])),
        "L12_r2_far_gt_0p99": exact_sign_summary(np.array([b["r2_far_margin_0p99"] for b in b12])),
        "L12_r2_flux_gt_yukawa": exact_sign_summary(np.array([b["r2_flux_minus_yukawa"] for b in b12])),
        "L12_G_N_amp_gt_1p50": exact_sign_summary(np.array([b["gamma_margin_1p50"] for b in b12])),
        "L12_minK_gt_1p0": exact_sign_summary(np.array([b["min_K_margin_1p0"] for b in b12])),
        "L16_r2_flux_gt_0p99": exact_sign_summary(np.array([b["r2_flux_margin_0p99"] for b in b16])),
        "L16_r2_far_gt_0p99": exact_sign_summary(np.array([b["r2_far_margin_0p99"] for b in b16])),
        "L16_r2_flux_gt_yukawa": exact_sign_summary(np.array([b["r2_flux_minus_yukawa"] for b in b16])),
        "L16_G_N_amp_gt_1p50": exact_sign_summary(np.array([b["gamma_margin_1p50"] for b in b16])),
        "L16_minK_gt_1p0": exact_sign_summary(np.array([b["min_K_margin_1p0"] for b in b16])),
    }
    p_h2 = max(v["p_sign_exact_one_sided"] for v in sub.values())

    mean_GN_12 = float(np.mean([b["G_N_flux_slope"] for b in b12]))
    mean_GN_16 = float(np.mean([b["G_N_flux_slope"] for b in b16]))
    mean_GN_24 = float(np.mean([b["G_N_flux_slope"] for b in b24]))
    mean_amp_far12 = float(np.mean([b["G_N_amp_ratio"] for b in b12]))
    mean_amp_near12 = float(np.mean([b["G_N_amp_ratio"] for b in bnear]))

    l24_pass_cnt = sum(
        1 for b in b24
        if (b["r2_flux_vs_G0"] > 0.995
            and b["r2_far_r_ge_2"] > 0.995
            and b["r2_flux_vs_G0"] > b["r2_yukawa_vs_G0"]
            and 0.85 <= b["outer_over_fit"] <= 1.15
            and b["qmin_drift_rel"] < 0.05
            and b["G_N_amp_ratio"] > 1.50
            and b["min_K"] > 1.0)
    )
    near_pass_cnt = sum(
        1 for b in bnear
        if (b["r2_far_r_ge_2"] > 0.985 and b["r2_flux_vs_G0"] > 0.95
            and b["G_N_amp_ratio"] > 4.5 and b["min_K"] > 1.0)
    )
    dir_pass_cnt = sum(1 for b in bdir if b["r2_flux_vs_G0"] > 0.98 and b["G_N_amp_ratio"] > 1.50 and b["min_K"] > 0.70)
    max_qmin_drift_far = max(
        max(b["qmin_drift_rel"] for b in b12),
        max(b["qmin_drift_rel"] for b in b16),
        max(b["qmin_drift_rel"] for b in b24),
    )
    min_outer_over_fit_far = min(
        min(b["outer_over_fit"] for b in b12),
        min(b["outer_over_fit"] for b in b16),
        min(b["outer_over_fit"] for b in b24),
    )
    total_c2_clips = sum(
        b["clip_hits"] + b.get("yukawa_clip_hits", 0)
        for b in (b12 + b16 + b24 + bnear + bdir)
    )

    return {
        "elapsed_s": time.perf_counter() - t0,
        "local_flux_baselines": {k[0]: v for k, v in s_loc_map.items()},
        "h0_null_max_abs_u": h0_null_max_abs_u,
        "L12_far_blocks": b12,
        "L16_far_blocks": b16,
        "L24_far_corroboration": b24,
        "L12_near_corroboration": bnear,
        "L12_direct_mode2_corroboration": bdir,
        "max_qmin_drift_far": float(max_qmin_drift_far),
        "min_outer_over_fit_far": float(min_outer_over_fit_far),
        "total_c2_clip_hits": int(total_c2_clips),
        "scale_invariance_GN_L16_over_L12": mean_GN_16 / mean_GN_12 if mean_GN_12 > 1e-30 else 0.0,
        "scale_invariance_GN_L24_over_L12": mean_GN_24 / mean_GN_12 if mean_GN_12 > 1e-30 else 0.0,
        "mean_amp_far_L12": mean_amp_far12,
        "mean_amp_near_L12": mean_amp_near12,
        "analytic_amp_far": ops["FAR_GAMMA_ANALYTIC"],
        "analytic_amp_near": ops["NEAR_GAMMA_ANALYTIC"],
        "L24_corroboration_pass": int(l24_pass_cnt),
        "L24_corroboration_n": len(b24),
        "near_corroboration_pass": int(near_pass_cnt),
        "near_corroboration_n": len(bnear),
        "direct_mode2_pass": int(dir_pass_cnt),
        "direct_mode2_n": len(bdir),
        "subtests": sub,
        "p_H2_iut": float(p_h2),
    }


# ==============================================================================
# PART C3 & C4 — LIVE CONTINUING-CLR TRANSONIC ONE-WAY HORIZON & TWO-FACTOR CAUSAL SEPARATION
# ==============================================================================

def _make_spherical_shell_wavepacket(L: int, r_site: np.ndarray, r_launch: float,
                                     k_dir: float, K_loc: float) -> tuple[np.ndarray, np.ndarray]:
    """Pure l = 0 radial spherical shell wavepacket (zero 3D transverse diffraction!)."""
    dr_s = r_site - r_launch
    env = C3_WAVE_AMP * np.exp(-0.5 * (dr_s / C3_WAVE_SIGMA) ** 2) / np.maximum(r_site, 0.8)
    om_lat = 2.0 * math.sqrt(max(1e-8, K_loc)) * math.sin(0.5 * C3_WAVE_K)
    phi0 = np.ascontiguousarray((env * np.cos(C3_WAVE_K * dr_s)).ravel(), dtype=np.float64)
    pi0 = np.ascontiguousarray((k_dir * om_lat * env * np.sin(C3_WAVE_K * dr_s)).ravel(), dtype=np.float64)
    return phi0, pi0


def _launch_pg_flight(lib: ctypes.CDLL, ops: dict[str, float], live_clr: int, live_flux_on: int,
                      use_dynamic_rH: int, u_init: np.ndarray, src_h: np.ndarray,
                      r_site: np.ndarray, vx: np.ndarray, vy: np.ndarray, vz: np.ndarray,
                      r_launch: float, k_dir: float, v_on: bool, r_cut_fallback: float,
                      stage_id: int, job_id: int, tag: str,
                      dt: float = C3_WAVE_DT, n_steps: int = C3_WAVE_NSTEPS_IN,
                      clr_stride: int = C3_WAVE_CLR_STRIDE,
                      force_K_loc: float | None = None) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    L = L_HORIZON
    if force_K_loc is not None:
        K_loc = float(force_K_loc)
    else:
        K_s = np.exp(u_init).reshape(L, L, L, 3).mean(axis=3)
        K_loc = float(np.mean(K_s[np.abs(r_site - r_launch) < 0.5]))
    phi0, pi0 = _make_spherical_shell_wavepacket(L, r_site, r_launch, k_dir, K_loc)
    zvec = np.zeros(L ** 3, dtype=np.float64)
    r_tr = np.zeros(n_steps + 1, dtype=np.float64)
    o_tr = np.zeros(n_steps + 1, dtype=np.float64)
    st = np.zeros(12, dtype=np.float64)
    k0, k1 = make_109_philox_key(stage_id, job_id, tag)
    lib.run_live_pg_horizon_3d(
        L, live_clr, live_flux_on, use_dynamic_rH,
        u_init.ctypes.data_as(dp), src_h.ctypes.data_as(dp),
        (vx if v_on else zvec).ctypes.data_as(dp),
        (vy if v_on else zvec).ctypes.data_as(dp),
        (vz if v_on else zvec).ctypes.data_as(dp),
        phi0.ctypes.data_as(dp), pi0.ctypes.data_as(dp),
        ops["FAR_BETA"], ops["FAR_K_INF"], ops["FAR_C_INF"],
        dt, n_steps, clr_stride, C3_WAVE_CLR_SWEEPS, C3_ETA_DT,
        k0, k1, r_cut_fallback,
        r_tr.ctypes.data_as(dp), o_tr.ctypes.data_as(dp), st.ctypes.data_as(dp),
    )
    Ec0 = float(st[4])
    work_bal_rel = abs((float(st[2]) - float(st[1])) - float(st[3])) / Ec0 if Ec0 > 1e-30 else 0.0
    out0, outf = float(o_tr[0]), float(o_tr[-1])
    min_out = float(st[11])
    return {
        "r0": float(r_tr[0]),
        "rf": float(r_tr[-1]),
        "dr": float(r_tr[-1] - r_tr[0]),
        "out_frac_init": out0,
        "out_frac_final": outf,
        "in_frac_init": 1.0 - out0,
        "in_frac_final": 1.0 - outf,
        "in_frac_max": 1.0 - min_out,
        "T_out_net": outf - out0,
        "T_in_max_net": (1.0 - min_out) - (1.0 - out0),
        "r_traj": [float(v) for v in r_tr[::10]],
        "out_traj": [float(v) for v in o_tr[::10]],
        "live_rms_dK": float(st[0]),
        "H_pg_0": float(st[1]),
        "H_pg_f": float(st[2]),
        "W_K_total": float(st[3]),
        "E_comov_0": Ec0,
        "work_balance_rel": float(work_bal_rel),
        "min_K_during": float(st[6]),
        "K_ext_final_ratio": float(st[7]),
        "clip_hits": int(round(st[8])),
        "r_H_init": float(st[9]),
        "r_H_final": float(st[10]),
    }


def _estimate_rH_py(r_site: np.ndarray, K_site: np.ndarray, v_mag: np.ndarray) -> tuple[float, float, dict[str, Any]]:
    cout = np.sqrt(K_site) - v_mag
    prof = {}
    for ri in range(1, 14):
        m = np.rint(r_site) == ri
        prof[str(ri)] = {
            "cs": float(np.mean(np.sqrt(K_site[m]))),
            "v_mag": float(np.mean(v_mag[m])),
            "c_out": float(np.mean(cout[m])),
            "c_out_frz": float(np.mean(1.0 - v_mag[m])),
        }
    rH = 0.0
    for ri in range(2, 13):
        c1, c2 = prof[str(ri)]["c_out"], prof[str(ri + 1)]["c_out"]
        if c1 < 0.0 and c2 >= 0.0:
            rH = float(ri + (-c1) / (c2 - c1 + 1e-30))
            break
    return rH, float(np.min(cout)), prof


def _run_c3_c4_horizon_block(lib: ctypes.CDLL, ops: dict[str, float], blk: int,
                             src_h: np.ndarray, r_site: np.ndarray, v_mag: np.ndarray,
                             vx: np.ndarray, vy: np.ndarray, vz: np.ndarray) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    L = L_HORIZON
    Nb = 3 * (L ** 3)
    k0_c, k1_c = make_109_philox_key(8, blk, f"C3_core_b{blk}")

    # Arm 1: Diffusive-Flux Living Core (flux_on = 1)
    u_on, K_on, u_on_m = (np.zeros(Nb, dtype=np.float64) for _ in range(3))
    mn_on, mx_on, clips_on = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
    lib.run_clr_field_3d(
        L, 1, 1, ops["FAR_BETA"], ops["FAR_K_INF"], ops["FAR_C_INF"],
        src_h.ctypes.data_as(dp), C3_CORE_PRE, C3_CORE_EPOCHS, C3_CORE_SWEEPS, C3_ETA_DT,
        k0_c, k1_c, u_on.ctypes.data_as(dp), K_on.ctypes.data_as(dp), u_on_m.ctypes.data_as(dp),
        ctypes.byref(mn_on), ctypes.byref(mx_on), ctypes.byref(clips_on),
    )

    # Arm 2: 100% Matched Conservation-Only Flux-Off Null (flux_on = 0, identical seed/src/epochs/eta!)
    u_off, K_off, u_off_m = (np.zeros(Nb, dtype=np.float64) for _ in range(3))
    mn_off, mx_off, clips_off = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
    lib.run_clr_field_3d(
        L, 1, 0, ops["FAR_BETA"], ops["FAR_K_INF"], ops["FAR_C_INF"],
        src_h.ctypes.data_as(dp), C3_CORE_PRE, C3_CORE_EPOCHS, C3_CORE_SWEEPS, C3_ETA_DT,
        k0_c, k1_c, u_off.ctypes.data_as(dp), K_off.ctypes.data_as(dp), u_off_m.ctypes.data_as(dp),
        ctypes.byref(mn_off), ctypes.byref(mx_off), ctypes.byref(clips_off),
    )

    # Compute exact sonic horizon on the ACTUAL initialized exp(u_on) & exp(u_off) fields!
    Kon_s = np.exp(u_on).reshape(L, L, L, 3).mean(axis=3)
    Koff_s = np.exp(u_off).reshape(L, L, L, 3).mean(axis=3)
    rH_on, min_cout_on, prof_on = _estimate_rH_py(r_site, Kon_s, v_mag)
    rH_off, min_cout_off, prof_off = _estimate_rH_py(r_site, Koff_s, v_mag)

    u_zero = np.zeros(Nb, dtype=np.float64)

    # Frozen reference evaluated on this block's exact rH_on sphere (100% matched IC K_loc = 1.0 across all 3 arms!)
    frz_out_in = _launch_pg_flight(lib, ops, 0, 0, 0, u_zero, src_h, r_site, vx, vy, vz,
                                   C3_R_IN_OUT, +1.0, True, rH_on, 12, blk * 4 + 0, f"C3_frz_oi_b{blk}",
                                   n_steps=C3_WAVE_NSTEPS_IN, force_K_loc=1.0)
    frz_v0_trap = _launch_pg_flight(lib, ops, 0, 0, 0, u_zero, src_h, r_site, vx, vy, vz,
                                    C4_R_TRAP, +1.0, False, C4_R_CORE_CUT, 12, blk * 4 + 1, f"C4_frz_v0_b{blk}",
                                    n_steps=C3_WAVE_NSTEPS_IN)

    # 100% Matched Flux-Off LIVE continuing-CLR probes (identical IC K_loc = 1.0 for OUT_in!)
    off_out_in = _launch_pg_flight(lib, ops, 1, 0, 0, u_off, src_h, r_site, vx, vy, vz,
                                   C3_R_IN_OUT, +1.0, True, rH_on, 13, blk * 4 + 0, f"C3_off_oi_b{blk}",
                                   n_steps=C3_WAVE_NSTEPS_IN, force_K_loc=1.0)
    off_v0_trap = _launch_pg_flight(lib, ops, 1, 0, 0, u_off, src_h, r_site, vx, vy, vz,
                                    C4_R_TRAP, +1.0, False, C4_R_CORE_CUT, 13, blk * 4 + 1, f"C4_off_v0_b{blk}",
                                    n_steps=C3_WAVE_NSTEPS_IN)

    # Diffusive-Flux LIVE continuing-CLR (dK/dt != 0) probes across ACTUAL evolving sonic surface r_H(t)!
    # OUT_in uses 100% identical (phi0, pi0) (force_K_loc=1.0) to Frozen & FluxOff -> zero IC confound!
    on_out_in  = _launch_pg_flight(lib, ops, 1, 1, 1, u_on, src_h, r_site, vx, vy, vz,
                                   C3_R_IN_OUT, +1.0, True, rH_on, 9, blk * 16 + 0, f"C3_on_oi_b{blk}",
                                   n_steps=C3_WAVE_NSTEPS_IN, force_K_loc=1.0)
    on_out_ext = _launch_pg_flight(lib, ops, 1, 1, 1, u_on, src_h, r_site, vx, vy, vz,
                                   C3_R_OUT_EXT, +1.0, True, rH_on, 9, blk * 16 + 1, f"C3_on_oe_b{blk}",
                                   n_steps=C3_WAVE_NSTEPS_OUT)
    on_in_ext  = _launch_pg_flight(lib, ops, 1, 1, 1, u_on, src_h, r_site, vx, vy, vz,
                                   C3_R_IN_EXT, -1.0, True, rH_on, 9, blk * 16 + 2, f"C3_on_ie_b{blk}",
                                   n_steps=C3_WAVE_NSTEPS_IN)
    on_v0_trap = _launch_pg_flight(lib, ops, 1, 1, 0, u_on, src_h, r_site, vx, vy, vz,
                                   C4_R_TRAP, +1.0, False, C4_R_CORE_CUT, 9, blk * 16 + 3, f"C4_on_v0_b{blk}",
                                   n_steps=C3_WAVE_NSTEPS_IN)

    K_ext_on = float(np.mean(Kon_s[r_site > 11.0]))
    K_ext_off = float(np.mean(Koff_s[r_site > 11.0]))

    return {
        "block": blk,
        "core_on_min_u": float(np.min(u_on)),
        "core_on_min_K_abs": float(mn_on.value),
        "core_on_clip_hits": int(clips_on.value),
        "core_off_min_u": float(np.min(u_off)),
        "core_off_clip_hits": int(clips_off.value),
        "K_core_on_ratio": float(np.min(Kon_s)),
        "K_core_off_ratio": float(np.min(Koff_s)),
        "K_ext_on_ratio": K_ext_on,
        "K_ext_off_ratio": K_ext_off,
        "r_H_on": rH_on,
        "r_H_off": rH_off,
        "min_c_out_on": min_cout_on,
        "min_c_out_off": min_cout_off,
        "radial_profile_on": prof_on,
        "radial_profile_off": prof_off,
        "frz_out_inside_rH": frz_out_in,
        "off_out_inside_rH": off_out_in,
        "on_out_inside_rH": on_out_in,
        "on_out_outside_rH": on_out_ext,
        "on_in_outside_rH": on_in_ext,
        "frz_v0_trap": frz_v0_trap,
        "off_v0_trap": off_v0_trap,
        "on_v0_trap": on_v0_trap,
        "margins_H3": {
            "c_out_on_lt_m0p35": -0.35 - min_cout_on,
            "c_out_off_gt_p0p20": min_cout_off - 0.20,
            "K_ext_on_gt_0p95": K_ext_on - 0.95,
            "out_in_init_inside_gt_0p95": on_out_in["in_frac_init"] - 0.95,
            "out_in_trapped_neg_dr": -on_out_in["dr"],
            "out_in_Tout_lt_0p25": 0.25 - on_out_in["T_out_net"],
            "out_in_Tout_lt_frz_minus_0p30": (frz_out_in["T_out_net"] - on_out_in["T_out_net"]) - 0.30,
            "out_in_Tout_lt_off_minus_0p30": (off_out_in["T_out_net"] - on_out_in["T_out_net"]) - 0.30,
            "in_ext_init_outside_gt_0p95": on_in_ext["out_frac_init"] - 0.95,
            "in_ext_crosses_Tin_gt_0p30": on_in_ext["T_in_max_net"] - 0.30,
            "one_way_diode_Tin_gt_1p5_Tout": on_in_ext["T_in_max_net"] - 1.5 * max(0.0, on_out_in["T_out_net"]),
            "out_ext_escapes_gt_0p80": on_out_ext["dr"] - 0.80,
        },
        "margins_H4_v0": {
            "v0_init_inside_core_gt_0p99": on_v0_trap["in_frac_init"] - 0.99,
            "v0_outf_on_lt_0p28": 0.28 - on_v0_trap["out_frac_final"],
            "v0_confined_vs_frz_gt_0p45": (frz_v0_trap["out_frac_final"] - on_v0_trap["out_frac_final"]) - 0.45,
            "v0_confined_vs_off_gt_0p45": (off_v0_trap["out_frac_final"] - on_v0_trap["out_frac_final"]) - 0.45,
            "v0_dr_lt_0p40_frz": 0.40 * frz_v0_trap["dr"] - on_v0_trap["dr"],
            "v0_dr_lt_0p40_off": 0.40 * off_v0_trap["dr"] - on_v0_trap["dr"],
        },
        "u_on_keep": u_on if blk == 0 else None,
    }


def _run_c4_collapse_block(lib: ctypes.CDLL, ops: dict[str, float], blk: int, src_c: np.ndarray) -> dict[str, Any]:
    """3-Arm Zero-Clipping Collapse Attribution (NEAR, L=12):
       Arm A: Unconstrained standard CliffordCLR -> collapses globally (0/16)
       Arm B: 100% Matched Conservation-Only Flux-Off (mode=1, flux_on=0, mean(u)=0) -> survives (16/16, 0 clips)
       Arm C: Diffusive-Flux Living CliffordCLR (mode=1, flux_on=1, mean(u)=0) -> survives (16/16, 0 clips).
       Explicitly attributes global anti-collapse survival to log-stiffness conservation (Factor 1)!"""
    dp = ctypes.POINTER(ctypes.c_double)
    L = C4_COLLAPSE_L
    Nb = 3 * (L ** 3)
    k0, k1 = make_109_philox_key(10, blk, f"C4_coll_b{blk}")
    beta = ops["NEAR_BETA"]
    K_inf = ops["NEAR_K_INF"]
    c_inf = ops["NEAR_C_INF"]

    K_unc = np.zeros(Nb, dtype=np.float64)
    mn_u, mean_u = ctypes.c_double(), ctypes.c_double()
    lib.run_unconstrained_collapse_3d(
        L, beta, K_inf, src_c.ctypes.data_as(dp),
        30, C4_COLLAPSE_EPOCHS, 4, 0.30, k0, k1,
        K_unc.ctypes.data_as(dp), ctypes.byref(mn_u), ctypes.byref(mean_u),
    )

    u_off, K_off, u_om = (np.zeros(Nb, dtype=np.float64) for _ in range(3))
    mn_o, mx_o, clips_o = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
    lib.run_clr_field_3d(
        L, 1, 0, beta, K_inf, c_inf, src_c.ctypes.data_as(dp),
        30, C4_COLLAPSE_EPOCHS, 4, 0.25, k0, k1,
        u_off.ctypes.data_as(dp), K_off.ctypes.data_as(dp), u_om.ctypes.data_as(dp),
        ctypes.byref(mn_o), ctypes.byref(mx_o), ctypes.byref(clips_o),
    )

    u_on, K_on, u_fm = (np.zeros(Nb, dtype=np.float64) for _ in range(3))
    mn_f, mx_f, clips_f = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
    lib.run_clr_field_3d(
        L, 1, 1, beta, K_inf, c_inf, src_c.ctypes.data_as(dp),
        30, C4_COLLAPSE_EPOCHS, 4, 0.25, k0, k1,
        u_on.ctypes.data_as(dp), K_on.ctypes.data_as(dp), u_fm.ctypes.data_as(dp),
        ctypes.byref(mn_f), ctypes.byref(mx_f), ctypes.byref(clips_f),
    )

    c = 0.5 * L
    x = np.arange(L, dtype=np.float64)[:, None, None]
    y = np.arange(L, dtype=np.float64)[None, :, None]
    z = np.arange(L, dtype=np.float64)[None, None, :]
    r_site = np.sqrt(((x - c + c) % L - c) ** 2 + ((y - c + c) % L - c) ** 2 + ((z - c + c) % L - c) ** 2)
    Kus = (K_unc / K_inf).reshape(L, L, L, 3).mean(axis=3)
    Kos = np.exp(u_off).reshape(L, L, L, 3).mean(axis=3)
    Kfs = np.exp(u_on).reshape(L, L, L, 3).mean(axis=3)

    ext_m, core_m = (r_site >= 4.5), (r_site <= 1.5)
    unc_ext = float(np.mean(Kus[ext_m]))
    off_ext, off_core = float(np.mean(Kos[ext_m])), float(np.mean(Kos[core_m]))
    on_ext, on_core = float(np.mean(Kfs[ext_m])), float(np.mean(Kfs[core_m]))
    return {
        "block": blk,
        "unconstrained_min_K": float(mn_u.value),
        "unconstrained_ext_ratio": unc_ext,
        "flux_off_min_u": float(np.min(u_off)),
        "flux_off_clip_hits": int(clips_o.value),
        "flux_off_core_ratio": off_core,
        "flux_off_ext_ratio": off_ext,
        "flux_on_min_u": float(np.min(u_on)),
        "flux_on_clip_hits": int(clips_f.value),
        "flux_on_core_ratio": on_core,
        "flux_on_ext_ratio": on_ext,
        "margins": {
            "unc_ext_collapsed_lt_0p05": 0.05 - unc_ext,
            "flux_off_conserved_ext_gt_0p95": off_ext - 0.95,
            "flux_on_conserved_ext_gt_0p95": on_ext - 0.95,
            "flux_on_ext_bounded_lt_1p50": 1.50 - on_ext,
        },
    }


def run_c3_c4_horizon_and_trap(lib: ctypes.CDLL, ops: dict[str, float], n_blocks: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    L = L_HORIZON
    r_site, v_mag, vx, vy, vz = make_subsonic_inflow_river(L, C3_V_MAX)
    src_h = make_gaussian_core_source(L, C3_SRC_AMP, C3_SRC_SIGMA, centered=True)
    src_c = make_gaussian_core_source(C4_COLLAPSE_L, C4_COLLAPSE_AMP, C4_COLLAPSE_SIGMA, centered=True)

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        f_hor = [ex.submit(_run_c3_c4_horizon_block, lib, ops, b, src_h, r_site, v_mag, vx, vy, vz)
                 for b in range(n_blocks)]
        f_col = [ex.submit(_run_c4_collapse_block, lib, ops, b, src_c) for b in range(n_blocks)]
        hor_blocks_raw = [f.result() for f in f_hor]
        col_blocks = [f.result() for f in f_col]

    u_on_b0 = hor_blocks_raw[0]["u_on_keep"]
    rH_b0 = hor_blocks_raw[0]["r_H_on"]
    hor_blocks = []
    for rec in hor_blocks_raw:
        rec2 = dict(rec)
        rec2.pop("u_on_keep", None)
        hor_blocks.append(rec2)

    # G3 stationary-K living Killing-energy conservation + G5 dt/2 step-halving & local-impedance K_loc check
    stat_liv_check = _launch_pg_flight(lib, ops, 0, 1, 1, u_on_b0, src_h, r_site, vx, vy, vz,
                                       C3_R_IN_OUT, +1.0, True, rH_b0, 11, 0, "G3_stat_liv",
                                       n_steps=C3_WAVE_NSTEPS_IN, force_K_loc=1.0)
    dt2_out_in = _launch_pg_flight(
        lib, ops, 1, 1, 1, u_on_b0, src_h, r_site, vx, vy, vz,
        C3_R_IN_OUT, +1.0, True, rH_b0, 9, 0, "",
        dt=0.5 * C3_WAVE_DT, n_steps=2 * C3_WAVE_NSTEPS_IN, clr_stride=2 * C3_WAVE_CLR_STRIDE,
        force_K_loc=1.0,
    )
    dt2_v0_trap = _launch_pg_flight(
        lib, ops, 1, 1, 0, u_on_b0, src_h, r_site, vx, vy, vz,
        C4_R_TRAP, +1.0, False, C4_R_CORE_CUT, 9, 3, "",
        dt=0.5 * C3_WAVE_DT, n_steps=2 * C3_WAVE_NSTEPS_IN, clr_stride=2 * C3_WAVE_CLR_STRIDE,
    )
    # Local-impedance K_loc(r) eigenmode cross-check (corroborating primary 100% matched-IC OUT_in!)
    loc_ic_liv = _launch_pg_flight(lib, ops, 1, 1, 1, u_on_b0, src_h, r_site, vx, vy, vz,
                                   C3_R_IN_OUT, +1.0, True, rH_b0, 11, 1, "G5_loc_ic_liv",
                                   n_steps=C3_WAVE_NSTEPS_IN, force_K_loc=None)
    mic_frz = hor_blocks[0]["frz_out_inside_rH"]

    dt2_err_hor = abs(dt2_out_in["dr"] - hor_blocks[0]["on_out_inside_rH"]["dr"]) / (abs(hor_blocks[0]["on_out_inside_rH"]["dr"]) + 1e-12)
    dt2_err_trap = abs(dt2_v0_trap["dr"] - hor_blocks[0]["on_v0_trap"]["dr"]) / (abs(hor_blocks[0]["on_v0_trap"]["dr"]) + 1e-12)

    sub_h3 = {k: exact_sign_summary(np.array([b["margins_H3"][k] for b in hor_blocks])) for k in hor_blocks[0]["margins_H3"]}
    p_h3 = max(v["p_sign_exact_one_sided"] for v in sub_h3.values())

    sub_h4 = {}
    for k in hor_blocks[0]["margins_H4_v0"]:
        sub_h4[k] = exact_sign_summary(np.array([b["margins_H4_v0"][k] for b in hor_blocks]))
    for k in col_blocks[0]["margins"]:
        sub_h4[k] = exact_sign_summary(np.array([b["margins"][k] for b in col_blocks]))
    p_h4 = max(v["p_sign_exact_one_sided"] for v in sub_h4.values())

    total_c34_clips = (
        sum(
            b["core_on_clip_hits"] + b["core_off_clip_hits"]
            + b["on_out_inside_rH"]["clip_hits"] + b["on_out_outside_rH"]["clip_hits"]
            + b["on_in_outside_rH"]["clip_hits"] + b["on_v0_trap"]["clip_hits"]
            + b["off_out_inside_rH"]["clip_hits"] + b["off_v0_trap"]["clip_hits"]
            for b in hor_blocks
        )
        + sum(b["flux_off_clip_hits"] + b["flux_on_clip_hits"] for b in col_blocks)
        + loc_ic_liv["clip_hits"]
    )

    return {
        "elapsed_s": time.perf_counter() - t0,
        "L_horizon": L,
        "v_max_subsonic": C3_V_MAX,
        "min_c_out_frozen": float(np.min(1.0 - v_mag)),
        "total_c34_clip_hits": int(total_c34_clips),
        "horizon_blocks": hor_blocks,
        "collapse_contrast_blocks": col_blocks,
        "g3_stationary_living_check": stat_liv_check,
        "g5_dt2_horizon_check": {"coarse_dr": hor_blocks[0]["on_out_inside_rH"]["dr"], "fine_dr": dt2_out_in["dr"], "rel_err": float(dt2_err_hor)},
        "g5_dt2_v0_trap_check": {"coarse_dr": hor_blocks[0]["on_v0_trap"]["dr"], "fine_dr": dt2_v0_trap["dr"], "rel_err": float(dt2_err_trap)},
        "g5_local_impedance_ic_check": {
            "frozen_dr": mic_frz["dr"], "living_dr": loc_ic_liv["dr"],
            "frozen_Tout": mic_frz["T_out_net"], "living_Tout": loc_ic_liv["T_out_net"],
            "living_in_init": loc_ic_liv["in_frac_init"],
        },
        "subtests_H3": sub_h3,
        "p_H3_iut": float(p_h3),
        "subtests_H4": sub_h4,
        "p_H4_iut": float(p_h4),
    }


# ==============================================================================
# DETERMINISTIC REPLAY, G8 SERIALIZED VERIFICATION & PUBLICATION FIGURE (fig131)
# ==============================================================================

def run_deterministic_replay(lib: ctypes.CDLL, ops: dict[str, float],
                             c1: dict[str, Any], c2: dict[str, Any], c34: dict[str, Any]) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    # 1. C1 replay
    b0_c1 = c1["L12_blocks"][0]["spinodal"]
    Kf = np.zeros(3 * (12 ** 3), dtype=np.float64)
    mn, mx, mk = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
    k0, k1 = make_109_philox_key(1, 0)
    lib.run_std_conserved_ch_3d(12, C1_BETA, C1_K_SPINODAL, C1_N_PRE, C1_N_EPOCHS, C1_SWEEPS, C1_ETA_DT,
                                k0, k1, Kf.ctypes.data_as(dp), ctypes.byref(mn), ctypes.byref(mx), ctypes.byref(mk))
    d_c1 = abs(float(np.std(Kf)) - b0_c1["std_K"])

    # 2. C2 replay (L = 12 FAR flux)
    b0_c2 = c2["L12_far_blocks"][0]
    G0_12 = exact_6bond_massless_G_shells(12)
    s_loc = c2["local_flux_baselines"]["far_L12"]["slope"]
    uL, KL, uMid = (np.zeros(3 * (12 ** 3), dtype=np.float64) for _ in range(3))
    mnL, mxL, clips = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
    k0_2, k1_2 = make_109_philox_key(3, 0)
    src = make_6bond_origin_source(12, C2_H_FAR)
    lib.run_clr_field_3d(12, 1, 1, ops["FAR_BETA"], ops["FAR_K_INF"], ops["FAR_C_INF"], src.ctypes.data_as(dp),
                         C2_N_PRE, C2_EPOCHS_L12, C2_SWEEPS, C2_ETA_DT, k0_2, k1_2,
                         uL.ctypes.data_as(dp), KL.ctypes.data_as(dp), uMid.ctypes.data_as(dp),
                         ctypes.byref(mnL), ctypes.byref(mxL), ctypes.byref(clips))
    fit_rep = fit_r2_and_slope_vs_G0(shell_profile_bonds(12, -uL), G0_12, 12)
    d_c2 = max(abs(fit_rep["r2"] - b0_c2["r2_flux_vs_G0"]), abs((fit_rep["slope"] / s_loc) - b0_c2["G_N_amp_ratio"]))

    # 3. C3 replay (L = 32 core + live OUT_in across dynamic r_H(t))
    b0_c3 = c34["horizon_blocks"][0]
    L = L_HORIZON
    r_site, _, vx, vy, vz = make_subsonic_inflow_river(L, C3_V_MAX)
    src_h = make_gaussian_core_source(L, C3_SRC_AMP, C3_SRC_SIGMA, centered=True)
    u_on, K_on, u_m = (np.zeros(3 * (L ** 3), dtype=np.float64) for _ in range(3))
    mnH, mxH, clH = ctypes.c_double(), ctypes.c_double(), ctypes.c_longlong()
    k0_c, k1_c = make_109_philox_key(8, 0)
    lib.run_clr_field_3d(L, 1, 1, ops["FAR_BETA"], ops["FAR_K_INF"], ops["FAR_C_INF"], src_h.ctypes.data_as(dp),
                         C3_CORE_PRE, C3_CORE_EPOCHS, C3_CORE_SWEEPS, C3_ETA_DT, k0_c, k1_c,
                         u_on.ctypes.data_as(dp), K_on.ctypes.data_as(dp), u_m.ctypes.data_as(dp),
                         ctypes.byref(mnH), ctypes.byref(mxH), ctypes.byref(clH))
    rep_flight = _launch_pg_flight(lib, ops, 1, 1, 1, u_on, src_h, r_site, vx, vy, vz,
                                   C3_R_IN_OUT, +1.0, True, b0_c3["r_H_on"], 9, 0, "",
                                   n_steps=C3_WAVE_NSTEPS_IN, force_K_loc=1.0)
    d_c3 = max(abs(rep_flight["dr"] - b0_c3["on_out_inside_rH"]["dr"]),
               abs(rep_flight["T_out_net"] - b0_c3["on_out_inside_rH"]["T_out_net"]))
    return {
        "c1_max_diff": float(d_c1),
        "c2_max_diff": float(d_c2),
        "c3_max_diff": float(d_c3),
        "max_diff_all": float(max(d_c1, d_c2, d_c3)),
        "exact_match": bool(max(d_c1, d_c2, d_c3) == 0.0),
    }


def evaluate_gates_and_holm(c0: dict[str, Any], c1: dict[str, Any], c2: dict[str, Any],
                            c34: dict[str, Any], replay: dict[str, Any],
                            n_blocks: int, key_collisions: int) -> tuple[dict[str, Any], dict[str, Any]]:
    raw_p = {
        "H1_conserved_budget_cahn_hilliard_nogo": c1["p_H1_iut"],
        "H2_diffusive_flux_massless_1_over_r_and_GN": c2["p_H2_iut"],
        "H3_live_pg_transonic_one_way_horizon_vs_fluxoff": c34["p_H3_iut"],
        "H4_two_factor_conservation_and_flux_v0_confinement": c34["p_H4_iut"],
    }
    holm_p = holm_adjust(raw_p)

    # G3: Killing energy conservation & live work balance
    max_frz_wbal = max(
        max(b["frz_out_inside_rH"]["work_balance_rel"], b["frz_v0_trap"]["work_balance_rel"])
        for b in c34["horizon_blocks"]
    )
    stat_liv_wbal = c34["g3_stationary_living_check"]["work_balance_rel"]
    max_live_wbal = max(
        max(b["on_out_inside_rH"]["work_balance_rel"], b["on_out_outside_rH"]["work_balance_rel"],
            b["on_in_outside_rH"]["work_balance_rel"], b["on_v0_trap"]["work_balance_rel"],
            b["off_out_inside_rH"]["work_balance_rel"], b["off_v0_trap"]["work_balance_rel"])
        for b in c34["horizon_blocks"]
    )
    g3_pass = (max_frz_wbal < 1e-4) and (stat_liv_wbal < 1e-4) and (max_live_wbal < 1e-4)

    # G4: Complete arms, ZERO clip hits everywhere, positivity, zero-source null, no Frozen/FluxOff horizon, live dK/dt != 0
    total_clip_hits = c2["total_c2_clip_hits"] + c34["total_c34_clip_hits"]
    min_live_rms_dK = min(
        min(b["on_out_inside_rH"]["live_rms_dK"], b["on_out_outside_rH"]["live_rms_dK"],
            b["on_in_outside_rH"]["live_rms_dK"], b["on_v0_trap"]["live_rms_dK"])
        for b in c34["horizon_blocks"]
    )
    min_K_c2 = min(min(b["min_K"] for b in c2["L12_far_blocks"]), min(b["min_K"] for b in c2["L16_far_blocks"]))
    min_K_c3 = min(b["core_on_min_K_abs"] for b in c34["horizon_blocks"])
    min_K_ext_c3 = min(b["K_ext_on_ratio"] for b in c34["horizon_blocks"])
    min_cout_off_all = min(b["min_c_out_off"] for b in c34["horizon_blocks"])
    g4_pass = (
        len(c1["L12_blocks"]) == n_blocks
        and len(c2["L12_far_blocks"]) == n_blocks
        and len(c2["L16_far_blocks"]) == n_blocks
        and len(c34["horizon_blocks"]) == n_blocks
        and len(c34["collapse_contrast_blocks"]) == n_blocks
        and total_clip_hits == 0
        and c1["max_budget_drift"] < 1e-10
        and c2["h0_null_max_abs_u"] < 1e-12
        and min_K_c2 > 1.0
        and min_K_c3 > 0.0
        and min_K_ext_c3 > 0.95
        and c34["min_c_out_frozen"] >= 0.279
        and min_cout_off_all >= 0.20
        and min_live_rms_dK > 0.0
    )

    # G5: Convergence (L12/L16/L24 qmin_drift < 5% & outer/fit >= 0.85), dt/2, local-IC cross-check, Direct mode=2, scale inv
    lic = c34["g5_local_impedance_ic_check"]
    g5_pass = (
        c34["g5_dt2_horizon_check"]["rel_err"] < 0.05
        and c34["g5_dt2_v0_trap_check"]["rel_err"] < 0.05
        and lic["living_in_init"] > 0.95
        and lic["frozen_dr"] > 0.80
        and (lic["frozen_Tout"] - lic["living_Tout"]) > 0.25
        and c2["direct_mode2_pass"] == c2["direct_mode2_n"]
        and c2["L24_corroboration_pass"] == c2["L24_corroboration_n"]
        and c2["max_qmin_drift_far"] < 0.05
        and c2["min_outer_over_fit_far"] >= 0.85
        and abs(c2["scale_invariance_GN_L16_over_L12"] - 1.0) < 0.10
        and abs(c2["scale_invariance_GN_L24_over_L12"] - 1.0) < 0.10
    )

    # G6: NEAR cliff amplification + L=16 Cahn-Hilliard corroboration
    g6_pass = (
        c2["near_corroboration_pass"] == c2["near_corroboration_n"]
        and c2["mean_amp_near_L12"] > 2.0 * c2["mean_amp_far_L12"]
        and c1["L16_corroboration_pass"] == c1["L16_corroboration_n"]
    )

    g1_pass = bool(c0["G1_fixtures_ok"] and replay["exact_match"] and (key_collisions == 0))
    g2_pass = bool(c0["G2_pass"])
    g7_pass = all(p < 0.05 for p in holm_p.values())

    gates = {
        "G1_provenance_keys_and_exact_replay": g1_pass,
        "G2_mpmath55_module109_fixtures": g2_pass,
        "G3_killing_energy_and_live_work_balance": g3_pass,
        "G4_arms_zero_clips_positivity_null_and_no_frozen_or_fluxoff_horizon": g4_pass,
        "G5_equilibrium_fss_dt2_matched_ic_and_direct_mode2": g5_pass,
        "G6_near_cliff_amp_and_L16_cahn_hilliard": g6_pass,
        "G7_primary_H1_H4_holm_pass": g7_pass,
        "G8_serialized_reload_recomputation": False,
    }
    diagnostics = {
        "max_frozen_work_balance_rel": float(max_frz_wbal),
        "stationary_living_work_balance_rel": float(stat_liv_wbal),
        "max_live_work_balance_rel": float(max_live_wbal),
        "total_clip_hits_all": int(total_clip_hits),
        "min_live_rms_dK": float(min_live_rms_dK),
        "min_K_c2": float(min_K_c2),
        "min_K_c3": float(min_K_c3),
        "min_K_ext_c3": float(min_K_ext_c3),
        "min_c_out_flux_off_all": float(min_cout_off_all),
        "unique_philox_keys_checked": len(_USED_KEYS),
        "key_collisions": int(key_collisions),
        "raw_p_iut": raw_p,
        "holm_adjusted_p": holm_p,
    }
    return gates, diagnostics


def verify_g8_serialized_reload(json_path: Path) -> tuple[bool, float]:
    d = json.loads(json_path.read_text())
    c1 = d["parts"]["c1_conserved_budget_cahn_hilliard"]
    c2 = d["parts"]["c2_diffusive_flux_massless_gravity"]
    c34 = d["parts"]["c3_c4_live_horizon_and_optical_trap"]

    p1 = max(
        exact_sign_summary(np.array([b["spinodal"]["std_K"] - 0.50 for b in c1["L12_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["spinodal"]["span_K"] - 1.50 for b in c1["L12_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([0.15 - b["smooth"]["std_K"] for b in c1["L12_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["spinodal"]["std_K"] - b["smooth"]["std_K"] for b in c1["L12_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["spinodal"]["P_qmin"] - b["smooth"]["P_qmin"] for b in c1["L12_blocks"]]))["p_sign_exact_one_sided"],
    )
    p2 = max(
        exact_sign_summary(np.array([b["r2_flux_vs_G0"] - 0.99 for b in c2["L12_far_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["r2_far_r_ge_2"] - 0.99 for b in c2["L12_far_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["r2_flux_vs_G0"] - b["r2_yukawa_vs_G0"] for b in c2["L12_far_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["G_N_amp_ratio"] - 1.50 for b in c2["L12_far_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["min_K"] - 1.0 for b in c2["L12_far_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["r2_flux_vs_G0"] - 0.99 for b in c2["L16_far_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["r2_far_r_ge_2"] - 0.99 for b in c2["L16_far_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["r2_flux_vs_G0"] - b["r2_yukawa_vs_G0"] for b in c2["L16_far_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["G_N_amp_ratio"] - 1.50 for b in c2["L16_far_blocks"]]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["min_K"] - 1.0 for b in c2["L16_far_blocks"]]))["p_sign_exact_one_sided"],
    )
    hb = c34["horizon_blocks"]
    cb = c34["collapse_contrast_blocks"]
    p3 = max(
        exact_sign_summary(np.array([-0.35 - b["min_c_out_on"] for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["min_c_out_off"] - 0.20 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["K_ext_on_ratio"] - 0.95 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["on_out_inside_rH"]["in_frac_init"] - 0.95 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([-b["on_out_inside_rH"]["dr"] for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([0.25 - b["on_out_inside_rH"]["T_out_net"] for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([(b["frz_out_inside_rH"]["T_out_net"] - b["on_out_inside_rH"]["T_out_net"]) - 0.30 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([(b["off_out_inside_rH"]["T_out_net"] - b["on_out_inside_rH"]["T_out_net"]) - 0.30 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["on_in_outside_rH"]["out_frac_init"] - 0.95 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["on_in_outside_rH"]["T_in_max_net"] - 0.30 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["on_in_outside_rH"]["T_in_max_net"] - 1.5 * max(0.0, b["on_out_inside_rH"]["T_out_net"]) for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["on_out_outside_rH"]["dr"] - 0.80 for b in hb]))["p_sign_exact_one_sided"],
    )
    p4 = max(
        exact_sign_summary(np.array([b["on_v0_trap"]["in_frac_init"] - 0.99 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([0.28 - b["on_v0_trap"]["out_frac_final"] for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([(b["frz_v0_trap"]["out_frac_final"] - b["on_v0_trap"]["out_frac_final"]) - 0.45 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([(b["off_v0_trap"]["out_frac_final"] - b["on_v0_trap"]["out_frac_final"]) - 0.45 for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([0.40 * b["frz_v0_trap"]["dr"] - b["on_v0_trap"]["dr"] for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([0.40 * b["off_v0_trap"]["dr"] - b["on_v0_trap"]["dr"] for b in hb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([0.05 - b["unconstrained_ext_ratio"] for b in cb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["flux_off_ext_ratio"] - 0.95 for b in cb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([b["flux_on_ext_ratio"] - 0.95 for b in cb]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([1.50 - b["flux_on_ext_ratio"] for b in cb]))["p_sign_exact_one_sided"],
    )
    recomp_holm = holm_adjust({
        "H1_conserved_budget_cahn_hilliard_nogo": p1,
        "H2_diffusive_flux_massless_1_over_r_and_GN": p2,
        "H3_live_pg_transonic_one_way_horizon_vs_fluxoff": p3,
        "H4_two_factor_conservation_and_flux_v0_confinement": p4,
    })
    saved_holm = d["summary"]["holm_adjusted_p"]
    max_disc = max(abs(recomp_holm[k] - saved_holm[k]) for k in saved_holm)
    return (max_disc < 1e-12), float(max_disc)


def make_publication_figure(payload: dict[str, Any], out_path: Path) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(14.0, 10.4), dpi=160)
    fig.patch.set_facecolor("#ffffff")

    c1 = payload["parts"]["c1_conserved_budget_cahn_hilliard"]
    c2 = payload["parts"]["c2_diffusive_flux_massless_gravity"]
    c34 = payload["parts"]["c3_c4_live_horizon_and_optical_trap"]
    hb = c34["horizon_blocks"]

    # Panel A: Cahn-Hilliard Coarsening vs Smooth Super-Fold
    ax = axes[0, 0]
    std_spin = [b["spinodal"]["std_K"] for b in c1["L12_blocks"]]
    std_smth = [b["smooth"]["std_K"] for b in c1["L12_blocks"]]
    span_spin = [b["spinodal"]["span_K"] for b in c1["L12_blocks"]]
    span_smth = [b["smooth"]["span_K"] for b in c1["L12_blocks"]]
    xs = np.arange(2)
    ax.bar(xs - 0.17, [np.mean(std_smth), np.mean(span_smth)], width=0.32, color="#2563eb", label="Smooth Super-Fold (δ_gap > 0)")
    ax.bar(xs + 0.17, [np.mean(std_spin), np.mean(span_spin)], width=0.32, color="#dc2626", label="Spinodal Sub-Fold (δ_gap < 0)")
    ax.set_xticks(xs)
    ax.set_xticklabels(["std(K)", "max(K) − min(K)"])
    ax.set_ylabel("Coupling Dispersion (L = 12, β = 0.695)")
    ax.set_title("A. Fixed-Scale Conserved Budget: Cahn-Hilliard No-Go (H1)", fontweight="bold")
    ax.legend(frameon=True, fontsize=8.5)
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Converged L = 24 Massless 1/r Potential vs Yukawa-Screened
    ax = axes[0, 1]
    b24 = c2["L24_far_corroboration"]
    rs = np.arange(1, 11)
    emp_flux = np.mean([b["emp_shells_diff"] for b in b24], axis=0)
    emp_yuk = np.mean([b["yukawa_shells_diff"] for b in b24], axis=0)
    ref_G0 = np.array(b24[0]["ref_G0_diff"])
    s_mean = float(np.mean([b["G_N_flux_slope"] for b in b24]))
    ax.plot(rs, s_mean * ref_G0, "-", color="#0f172a", lw=2.2, label="Exact 3D Massless Lattice G_0(r)")
    ax.plot(rs, emp_flux, "o", color="#059669", ms=6.5,
            label=f"Diffusive-Flux Living (R²={np.mean([b['r2_flux_vs_G0'] for b in b24]):.5f}, far={np.mean([b['r2_far_r_ge_2'] for b in b24]):.5f})")
    ax.plot(rs, emp_yuk / (emp_yuk[0] / emp_flux[0] + 1e-30), "s--", color="#d97706", ms=5.0,
            label=f"Matched Flux-Off Screened (rescaled r=1, R²={np.mean([b['r2_yukawa_vs_G0'] for b in b24]):.3f})")
    ax.set_xlabel("Radial Shell r (L = 24, 2400 converged epochs)")
    ax.set_ylabel("Log-Stiffness Potential −Δu(r)")
    ax.set_title("B. Converged Massless 1/r Gravity Across L = 12–24 (H2)", fontweight="bold")
    ax.legend(frameon=True, fontsize=8.0)
    ax.grid(alpha=0.25)

    # Panel C: L = 32 Three-Arm Radial Characteristic Speeds c_out(r)
    ax = axes[1, 0]
    r_vals = np.arange(1, 14)
    cout_on = [np.mean([b["radial_profile_on"][str(r)]["c_out"] for b in hb]) for r in r_vals]
    cout_off = [np.mean([b["radial_profile_off"][str(r)]["c_out"] for b in hb]) for r in r_vals]
    cout_frz = [np.mean([b["radial_profile_on"][str(r)]["c_out_frz"] for b in hb]) for r in r_vals]
    ax.axhline(0.0, color="#0f172a", ls="--", lw=1.2)
    ax.axhspan(-0.7, 0.0, color="#fee2e2", alpha=0.45, label="Trapped Transonic Interior (c_out < 0)")
    ax.plot(r_vals, cout_frz, "s--", color="#64748b", lw=1.7, label="Frozen (c_out ≥ +0.28, NO Horizon)")
    ax.plot(r_vals, cout_off, "^-.", color="#d97706", lw=1.9, label="100% Matched Flux-Off (c_out ≥ +0.25, NO Horizon)")
    ax.plot(r_vals, cout_on, "o-", color="#dc2626", lw=2.4,
            label=f"Diffusive-Flux Living (r_H ≈ {np.mean([b['r_H_on'] for b in hb]):.2f}, 0 clips)")
    ax.set_xlabel("Radius r from Core (L = 32)")
    ax.set_ylabel("Outgoing Radial Speed c_out = √(K/K_∞) − |v|")
    ax.set_title("C. Flux-Induced Transonic Horizon vs. Frozen & Flux-Off (H3)", fontweight="bold")
    ax.legend(frameon=True, fontsize=8.0)
    ax.grid(alpha=0.25)

    # Panel D: Exact Energy Transmission Across Evolving r_H(t) & v = 0 Core Boundary
    ax = axes[1, 1]
    labels = ["OUT inside r_H\n(Escape T_out)", "IN outside r_H\n(Entry T_in)", "v = 0 Core Trap\n(Core Escape)"]
    frz_vals = [
        float(np.mean([b["frz_out_inside_rH"]["T_out_net"] for b in hb])),
        float(np.mean([b["on_in_outside_rH"]["T_in_max_net"] for b in hb])) * 0.0 + float("nan"),
        float(np.mean([b["frz_v0_trap"]["out_frac_final"] for b in hb])),
    ]
    off_vals = [
        float(np.mean([b["off_out_inside_rH"]["T_out_net"] for b in hb])),
        float("nan"),
        float(np.mean([b["off_v0_trap"]["out_frac_final"] for b in hb])),
    ]
    on_vals = [
        float(np.mean([b["on_out_inside_rH"]["T_out_net"] for b in hb])),
        float(np.mean([b["on_in_outside_rH"]["T_in_max_net"] for b in hb])),
        float(np.mean([b["on_v0_trap"]["out_frac_final"] for b in hb])),
    ]
    xp = np.arange(3)
    w = 0.24
    ax.bar(xp[[0, 2]] - w, [frz_vals[0], frz_vals[2]], width=w, color="#94a3b8", label="Frozen (Static K)")
    ax.bar(xp[[0, 2]],     [off_vals[0], off_vals[2]], width=w, color="#f59e0b", label="100% Matched Flux-Off")
    ax.bar(xp + w,         on_vals,                    width=w, color="#7c3aed", label="Living Diffusive-Flux (dK/dt ≠ 0)")
    ax.set_xticks(xp)
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylabel("Energy Fraction Transmitted Across Boundary")
    ax.set_title("D. One-Way Horizon Transmission & v = 0 Confinement (H3, H4)", fontweight="bold")
    ax.legend(frameon=True, fontsize=8.0)
    ax.grid(axis="y", alpha=0.25)

    fig.suptitle("EXP-LP-109 R2 (Rung 2.14): Converged Massless 1/r Gravity & Flux-Isolated One-Way Horizon",
                 fontsize=13.5, fontweight="bold", y=0.985)
    fig.tight_layout(rect=[0, 0, 1, 0.965])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


# ==============================================================================
# MAIN DRIVER
# ==============================================================================

def main() -> None:
    global ACTIVE_PHILOX_NS
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", action="store_true", help="Fast disjoint R2 pilot run (ns=0x214F, n=4)")
    ap.add_argument("--allow-dirty", action="store_true", help="Allow dirty git tree (pilot/dev only)")
    ap.add_argument("--blocks", type=int, default=N_BLOCKS_DEFAULT)
    args = ap.parse_args()

    t_all = time.perf_counter()
    if args.pilot:
        ACTIVE_PHILOX_NS = PHILOX_109_R2_PILOT_NS
        n_blocks = min(4, args.blocks)
    else:
        ACTIVE_PHILOX_NS = PHILOX_109_R2_CONFIRMATORY_NS
        n_blocks = args.blocks

    _USED_KEYS.clear()
    ops = load_107a_operating_points()
    lib = compile_c99_engine()

    print(f"[EXP-LP-109 R2] Starting {'PILOT' if args.pilot else 'CONFIRMATORY'} run "
          f"(ns={hex(ACTIVE_PHILOX_NS)}, n_blocks={n_blocks})...", flush=True)

    c0 = run_c0_fixtures(args.allow_dirty, ops)
    print(f"  [C0] G1_fixtures={c0['G1_fixtures_ok']} G2_mp55={c0['G2_pass']} ({c0['elapsed_s']:.2f}s)", flush=True)

    c1 = run_c1_cahn_hilliard(lib, ops, n_blocks)
    print(f"  [C1] spin_std={np.mean([b['spinodal']['std_K'] for b in c1['L12_blocks']]):.3f} vs "
          f"smooth_std={np.mean([b['smooth']['std_K'] for b in c1['L12_blocks']]):.3f} | "
          f"L16={c1['L16_corroboration_pass']}/{c1['L16_corroboration_n']} | p_H1={c1['p_H1_iut']:.3e} ({c1['elapsed_s']:.1f}s)", flush=True)

    c2 = run_c2_diffusive_flux_gravity(lib, ops, n_blocks)
    print(f"  [C2] L12 R2={np.mean([b['r2_flux_vs_G0'] for b in c2['L12_far_blocks']]):.5f} "
          f"(far={np.mean([b['r2_far_r_ge_2'] for b in c2['L12_far_blocks']]):.5f}, Yuk={np.mean([b['r2_yukawa_vs_G0'] for b in c2['L12_far_blocks']]):.4f}) | "
          f"L16 R2={np.mean([b['r2_flux_vs_G0'] for b in c2['L16_far_blocks']]):.5f} | "
          f"L24={c2['L24_corroboration_pass']}/{c2['L24_corroboration_n']} "
          f"(R2={np.mean([b['r2_flux_vs_G0'] for b in c2['L24_far_corroboration']]):.5f}, "
          f"far={np.mean([b['r2_far_r_ge_2'] for b in c2['L24_far_corroboration']]):.5f}, "
          f"out/fit={np.mean([b['outer_over_fit'] for b in c2['L24_far_corroboration']]):.3f}, "
          f"qdrift={c2['max_qmin_drift_far']:.3f}) | "
          f"scale L16/12={c2['scale_invariance_GN_L16_over_L12']:.3f}, L24/12={c2['scale_invariance_GN_L24_over_L12']:.3f} | "
          f"NEAR={c2['mean_amp_near_L12']:.2f}x ({c2['near_corroboration_pass']}/{c2['near_corroboration_n']}), "
          f"mode2={c2['direct_mode2_pass']}/{c2['direct_mode2_n']}, clips={c2['total_c2_clip_hits']} | p_H2={c2['p_H2_iut']:.3e} ({c2['elapsed_s']:.1f}s)", flush=True)

    c34 = run_c3_c4_horizon_and_trap(lib, ops, n_blocks)
    hb = c34["horizon_blocks"]
    cb = c34["collapse_contrast_blocks"]
    print(f"  [C3/C4] r_H={np.mean([b['r_H_on'] for b in hb]):.2f} (cout_on={np.mean([b['min_c_out_on'] for b in hb]):+.3f} vs cout_off={np.mean([b['min_c_out_off'] for b in hb]):+.3f}) | "
          f"OUT_in T_out: Frz={np.mean([b['frz_out_inside_rH']['T_out_net'] for b in hb]):.3f}, "
          f"Off={np.mean([b['off_out_inside_rH']['T_out_net'] for b in hb]):.3f}, "
          f"On={np.mean([b['on_out_inside_rH']['T_out_net'] for b in hb]):.3f} (in0={np.mean([b['on_out_inside_rH']['in_frac_init'] for b in hb]):.3f}, dr={np.mean([b['on_out_inside_rH']['dr'] for b in hb]):+.2f}) | "
          f"IN_out T_in={np.mean([b['on_in_outside_rH']['T_in_max_net'] for b in hb]):.3f} | "
          f"v0_outf: Frz={np.mean([b['frz_v0_trap']['out_frac_final'] for b in hb]):.3f}, Off={np.mean([b['off_v0_trap']['out_frac_final'] for b in hb]):.3f}, On={np.mean([b['on_v0_trap']['out_frac_final'] for b in hb]):.3f} | "
          f"coll_ext: Unc={np.mean([b['unconstrained_ext_ratio'] for b in cb]):.3f}, Off={np.mean([b['flux_off_ext_ratio'] for b in cb]):.3f}, On={np.mean([b['flux_on_ext_ratio'] for b in cb]):.3f} | "
          f"clips={c34['total_c34_clip_hits']} | p_H3={c34['p_H3_iut']:.3e}, p_H4={c34['p_H4_iut']:.3e} ({c34['elapsed_s']:.1f}s)", flush=True)

    replay = run_deterministic_replay(lib, ops, c1, c2, c34)
    key_pairs = [(k0, k1) for (k0, k1, _) in _USED_KEYS]
    key_collisions = len(key_pairs) - len(set(key_pairs))
    gates, diag = evaluate_gates_and_holm(c0, c1, c2, c34, replay, n_blocks, key_collisions)

    payload: dict[str, Any] = {
        "experiment": "EXP-LP-109-R2",
        "rung": "2.14",
        "mode": "pilot" if args.pilot else "confirmatory",
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(SCRIPT_PATH),
        "n_blocks": n_blocks,
        "philox_namespace": hex(ACTIVE_PHILOX_NS),
        "elapsed_total_s": time.perf_counter() - t_all,
        "parts": {
            "c0_fixtures": c0,
            "c1_conserved_budget_cahn_hilliard": c1,
            "c2_diffusive_flux_massless_gravity": c2,
            "c3_c4_live_horizon_and_optical_trap": c34,
            "deterministic_replay": replay,
        },
        "gates": gates,
        "summary": diag,
    }

    if not args.pilot:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
        g8_ok, g8_disc = verify_g8_serialized_reload(OUT_JSON)
        payload["gates"]["G8_serialized_reload_recomputation"] = bool(g8_ok)
        payload["summary"]["g8_max_discrepancy"] = float(g8_disc)
        n_pass = sum(1 for v in payload["gates"].values() if v)
        payload["summary"]["gates_passed"] = int(n_pass)
        payload["summary"]["gates_total"] = len(payload["gates"])
        payload["summary"]["verdict"] = "AUDIT_PASS" if n_pass == len(payload["gates"]) else "AUDIT_PARTIAL_OR_FAIL"
        OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
        digest = sha256_file(OUT_JSON)
        OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")
        make_publication_figure(payload, OUT_FIG)
        print(f"  [LOCKED] {OUT_JSON.relative_to(REPO_ROOT)} sha256={digest}", flush=True)
    else:
        n_pass = sum(1 for k, v in payload["gates"].items() if k != "G8_serialized_reload_recomputation" and v)
        print(f"  [PILOT SUMMARY] {n_pass}/7 pre-G8 gates passed (G7 expects n=16 for p_Holm<0.05)", flush=True)

    for gk, gv in payload["gates"].items():
        print(f"    {gk}: {'PASS' if gv else 'FAIL'}", flush=True)
    print(f"  [DIAG] clips={diag['total_clip_hits_all']} | wbal: frz={diag['max_frozen_work_balance_rel']:.2e}, "
          f"stat_liv={diag['stationary_living_work_balance_rel']:.2e}, live={diag['max_live_work_balance_rel']:.2e} | "
          f"dt2_hor={c34['g5_dt2_horizon_check']['rel_err']:.2e}, dt2_trap={c34['g5_dt2_v0_trap_check']['rel_err']:.2e} | "
          f"loc_ic: frz_Tout={c34['g5_local_impedance_ic_check']['frozen_Tout']:.3f} vs liv_Tout={c34['g5_local_impedance_ic_check']['living_Tout']:.3f}", flush=True)
    print(f"[EXP-LP-109 R2] Finished in {time.perf_counter() - t_all:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
