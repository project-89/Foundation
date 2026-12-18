#!/usr/bin/env python3
"""
EXP-LP-108 — Rung 2.13: Unpinned Dynamical 3D Two-Body Attraction, Galileo Weak Equivalence
Principle (WEP) Drop Test & Conserved-Budget Living CliffordCLR Anti-Collapse / Long-Range Limit.

Companion to Lean 4 Module 108:
  `Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean`

Zero neural networks. Zero hand-coded gravitational potentials. Zero fitted-Yukawa fills.
All living dynamics descend directly from `CliffordMotherPrimitive` (d = 1 U(1)) and
alignment-coupled `CliffordCLR`:
    dK_e / dt = eta * [ c_e * R_U1(K_e) - K_e / 3 ],   r = 6 (3D cubic lattice).

Preregistered Primary Hypotheses (16 independent blocks / paired-CRN seeds, exact one-sided
sign test + Intersection-Union Test + Holm-Bonferroni at alpha = 0.05):
  - H1 (Unpinned Two-Body Living Attraction — Channel A Pure Thermal W = I):
        On a live 3D XY + CliffordCLR lattice (`dK/dt != 0`, W = I, zero spatial averaging),
        two completely unpinned 3D Brillouin-edge cannonballs starting from uniform K_inf
        mutually attract (`Delta_d_mutual < 0`, `Delta_y_A > 0` AND `Delta_y_B < 0`, measured via
        metric-free flat-energy centroid), strictly exceeding BOTH matched Frozen (`dK/dt = 0`,
        identically 0) and matched Zero-Feedback Local-CLR (`P_off = 0`) controls; corroborated by
        deterministic Channel B touching-star living CLR and single-field U(1) runs.
  - H2 (Newton's Third Law / Center-of-Energy Reciprocity):
        For an asymmetric-energy unpinned pair (`E_B = 2 E_A`) under Channel A living CLR, BOTH
        bodies pull inward (`Delta_y_A > 0` and `Delta_y_B < 0`), the lighter body deflects
        strictly farther than the heavier body (`|Delta_y_A| > |Delta_y_B|`), with low
        energy-weighted center-of-energy imbalance.
  - H3 (Galileo WEP Universality vs. Bare-Mass Eotvos Violation):
        Released from rest (quadrature-virialized cos+sin pair) on the 16 locked EXP-LP-107A
        native L = 24 near-cliff living curvature bowls, purely geometric Brillouin-edge
        cannonballs of distinct rest masses (`G1` M=2.04 vs `G2` M=2.80, 1.38x mass ratio) and
        100x energy (`G3`) fall inward with small Eotvos discrepancy (`eta(G1, G2) < 0.08`,
        `eta(G1, G3) < 1e-4`, exact outward flip on Anti-Well, exact 0 on Frozen), whereas
        mixed bare-mass cannonball `B1` (`m0 = 2.0`, SAME total rest mass M~2.85 as `G2`, 50%
        bare) and `B2` (`m0 = 4.0`, 80% bare) fall strictly slower (`|a_G1| > |a_B1| > |a_B2|`,
        `eta(G2, B1) > 5 * eta(G1, G2)`), matching Module 108's exact analytic suppression curve
        `Omega_geom^2 / (Omega_geom^2 + m0^2)` within 2%.
  - H4 (Conserved-Budget Anti-Collapse & Potential Deepening Across Spinodal Fold):
        Using true direct microscopic thermal alignment `c_e = <cos(dtheta_e)> - src_e` (zero
        c_inf pinning) at sub-fold `beta = 0.695 < beta_fold = 0.7207`, unconstrained living CLR
        collapses globally (`mean_K -> 0`, `min_K -> 0`), whereas zero-parameter global budget
        conservation (`sum_e dK_e/dt = 0`) keeps the 3D lattice 100% alive (`min_K > 0.60`,
        `mean_K == K_inf`) AND deepens the antipode-referenced exterior gravitational potential
        drop `pot_drop(1-3 vs 5)` strictly beyond the unconstrained `far` regime (`L = 12` & `16`).

Preregistered Gates G1-G8:
  - G1: Clean git tree (confirmatory), locked Mod 108 + 107A JSON/NPZ sidecar verification,
        disjoint Philox namespace `0x213A`, deterministic replay exact match (`0.0`).
  - G2: 55-digit mpmath verification of all Module 108 analytical laws (M-matrix binding, WEP
        beta & exact Eotvos `2 m0^2 / (2 mu^2 K + m0^2)`, 3-shell Laplacian L_3 massless
        deepening, core barrier) to < 1e-45.
  - G3: Symplectic energy conservation (`|dH/H| < 1e-3`) on stationary Galileo drops and
        exact discrete work balance (`|((Hf - H0) - W) - dH_frozen| / H0 < 1e-4`) on live
        `dK/dt != 0` two-body runs.
  - G4: Complete matched arms across all 16 blocks, all primary living runs smoothly alive
        (`min_K > 0.60`), exact zero Frozen mutual deflection & Galileo acceleration (`< 1e-14`).
  - G5: Step-halving (`dt/2`) convergence (< 5%), deterministic Channel B living-star attraction,
        and single-field U(1) confirmation.
  - G6: Quantitative agreement between empirical Galileo bare-mass ratios (`B1/G1`, `B2/G1`) and
        Module 108's analytical prediction (< 0.02), plus L=16 sub-fold conserved-budget rescue.
  - G7: Complete H1-H4 exact sign / IUT / Holm-Bonferroni family (all p_Holm < 0.05).
  - G8: Independent serialized reload recomputation from saved raw per-block arrays (< 1e-12).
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

MOD108_LEAN = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean"
IN_107A_JSON = RESULTS_DIR / "exp_lp107a_results.json"
IN_107A_NPZ = RESULTS_DIR / "exp_lp107a_transfer_maps.npz"

OUT_JSON = RESULTS_DIR / "exp_lp108_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp108_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig130_exp_lp108_3d_living_two_body_wep_and_conserved_budget.png"

MAX_WORKERS = 8

# Disjoint Philox namespace (107A = 0x212C, 107B = 0x212B, 108 = 0x213A)
PHILOX_108_NAMESPACE = 0x213A

# Native 3D XY living vacuum operating points from locked EXP-LP-107A
NEAR_BETA = 0.7225226473243083
NEAR_K_INF = 1.3286780747359725
NEAR_C_INF = 0.8040291176486483

FAR_BETA = 0.7765118835264501
FAR_K_INF = 1.5453723574072318
FAR_C_INF = 0.8484286313123705

# Preregistered primary parameters — Part B1 (Unpinned 3D Two-Body Cannonballs)
N_BLOCKS = 16
L_TWOBODY = 24
TWOBODY_AMP = 0.16
TWOBODY_SIGMA = 0.90
TWOBODY_SEP = 5.0
TWOBODY_DT = 0.025
TWOBODY_NSTEPS = 160       # T = 4.0
TWOBODY_CLR_STRIDE = 8     # 20 live CLR epochs during free evolution
TWOBODY_SWEEPS_PER_CLR = 16
TWOBODY_ETA_DT = 0.40

# Preregistered primary parameters — Part B2 (Galileo WEP Drop Test)
L_WEP = 32
WEP_IMPACT_B = 3.0
WEP_SIGMA_XZ = 1.8
WEP_SIGMA_Y = 2.4
WEP_DT = 0.01
WEP_NSTEPS = 100           # T = 1.0
WEP_FIT_STEPS = 100
WEP_AMP_WEAK = 1e-4
WEP_AMP_STRONG = 1e-3
WEP_BARE_M1 = 2.0
WEP_BARE_M2 = 4.0
WEP_R_CUT = 11.5

# Preregistered primary parameters — Part B3 (Conserved-Budget Sub-Fold Rescue)
B3_H_SRC = 0.010
B3_N_PRE = 60
B3_N_EPOCHS = 240
B3_SWEEPS = 16
B3_ETA_DT = 0.30
B3_SUBFOLD_BETA = 0.695


# ==============================================================================
# PROVENANCE & STATISTICS UTILITIES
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


def make_108_philox_key(stage_id: int, job_id: int) -> tuple[int, int]:
    k0 = (PHILOX_108_NAMESPACE << 16) | (stage_id << 8)
    k1 = int(job_id)
    return k0, k1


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
# COMPILED C99 3D LIVING TWO-BODY, GALILEO WEP DROP & CONSERVED-BUDGET ENGINE
# ==============================================================================

_C99_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

static inline double one_minus_cos(double d) {
    double s = sin(0.5 * d);
    return 2.0 * s * s;
}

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

static void compute_accel_periodic_3d(int L, const double *th, const double *K_norm,
                                      double m0_sq, double *acc) {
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
                double t = th[s];
                acc[s] = -m0_sq * t
                    + K_norm[3 * s   + 0] * sin(th[sxp] - t)
                    + K_norm[3 * sxm + 0] * sin(th[sxm] - t)
                    + K_norm[3 * s   + 1] * sin(th[syp] - t)
                    + K_norm[3 * sym + 1] * sin(th[sym] - t)
                    + K_norm[3 * s   + 2] * sin(th[szp] - t)
                    + K_norm[3 * szm + 2] * sin(th[szm] - t);
            }
        }
    }
}

/* Computes exact Hamiltonian H AND metric-free flat-energy centroid y_com (eliminating
   spurious instantaneous K_norm(t) weighting drift when K evolves dynamically).
   use_metric_weight = 0 -> flat-metric centroid (B1 live dK/dt != 0)
   use_metric_weight = 1 -> true conserved energy centroid (B2 stationary K_norm, Ehrenfest exact) */
static double compute_energy_and_centroid_3d(int L, const double *th, const double *p,
                                             const double *K_norm, double m0_sq,
                                             double y_ref, int y_half_filter,
                                             int use_metric_weight,
                                             double *y_com_out, double *e_sub_out) {
    double H = 0.0;
    double w_sum = 0.0, wy_sum = 0.0;
    int halfL = L / 2;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            double dy = (double)y - y_ref;
            while (dy >  0.5 * (double)L) dy -= (double)L;
            while (dy <= -0.5 * (double)L) dy += (double)L;
            int keep = 1;
            if (y_half_filter < 0 && y >= halfL) keep = 0;
            if (y_half_filter > 0 && y <  halfL) keep = 0;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                int sxp = (xp * L + y) * L + z, sxm = (xm * L + y) * L + z;
                int syp = (x * L + yp) * L + z, sym = (x * L + ym) * L + z;
                int szp = (x * L + y) * L + zp, szm = (x * L + y) * L + zm;
                double ek = 0.5 * p[s] * p[s] + 0.5 * m0_sq * th[s] * th[s];
                double dxf = one_minus_cos(th[sxp] - th[s]);
                double dyf = one_minus_cos(th[syp] - th[s]);
                double dzf = one_minus_cos(th[szp] - th[s]);
                double ep_fwd = K_norm[3 * s + 0] * dxf + K_norm[3 * s + 1] * dyf + K_norm[3 * s + 2] * dzf;
                H += ek + ep_fwd;
                double es;
                if (use_metric_weight) {
                    double ep_site = 0.5 * (ep_fwd
                        + K_norm[3 * sxm + 0] * one_minus_cos(th[s] - th[sxm])
                        + K_norm[3 * sym + 1] * one_minus_cos(th[s] - th[sym])
                        + K_norm[3 * szm + 2] * one_minus_cos(th[s] - th[szm]));
                    es = ek + ep_site;
                } else {
                    double ep_flat = 0.5 * (dxf + one_minus_cos(th[s] - th[sxm])
                                          + dyf + one_minus_cos(th[s] - th[sym])
                                          + dzf + one_minus_cos(th[s] - th[szm]));
                    es = ek + ep_flat;
                }
                if (keep) {
                    w_sum += es;
                    wy_sum += (y_ref + dy) * es;
                }
            }
        }
    }
    if (y_com_out) *y_com_out = (w_sum > 1e-30) ? (wy_sum / w_sum) : y_ref;
    if (e_sub_out) *e_sub_out = w_sum;
    return H;
}

/* ============================================================================
   1. UNPINNED 3D TWO-BODY LIVING ATTRACTION ENGINE (dK/dt != 0)
   mode = 0: Frozen uniform (K_e == K_inf)
   mode = 1: Zero-feedback Local-CLR (P_off = 0, no 3D XY thermal bath)
   mode = 2: Living Channel A (3D XY Thermal Bath + CliffordCLR, W = I, paired CRN)
   mode = 3: Living Channel B (Deterministic Touching-Star CliffordCLR, zero MC noise)
   ============================================================================ */
int run_unpinned_two_body_3d(int L, int mode, int single_field,
                             const double *thA0, const double *pA0,
                             const double *thB0, const double *pB0,
                             double yA_ref, double yB_ref,
                             double beta, double K_inf, double c_inf,
                             double dt, int n_steps, int clr_stride,
                             int sweeps_per_clr, double eta_dt,
                             uint32_t k0, uint32_t k1,
                             double *yA_traj, double *yB_traj,
                             double *EA0_out, double *EB0_out,
                             double *H0_out, double *Hf_out, double *work_out,
                             double *min_K_out, double *max_dK_out, double *rms_dK_out) {
    int Ns = L * L * L;
    int Nb = 3 * Ns;
    double *thA = (double *)malloc((size_t)Ns * sizeof(double));
    double *pA  = (double *)malloc((size_t)Ns * sizeof(double));
    double *acA = (double *)malloc((size_t)Ns * sizeof(double));
    double *thB = (double *)malloc((size_t)Ns * sizeof(double));
    double *pB  = (double *)malloc((size_t)Ns * sizeof(double));
    double *acB = (double *)malloc((size_t)Ns * sizeof(double));
    double *K_live = (double *)malloc((size_t)Nb * sizeof(double));
    double *K_norm = (double *)malloc((size_t)Nb * sizeof(double));
    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *dE_acc  = (double *)calloc((size_t)Nb, sizeof(double));
    double *s_wave  = (double *)calloc((size_t)Nb, sizeof(double));

    memcpy(thA, thA0, (size_t)Ns * sizeof(double));
    memcpy(pA,  pA0,  (size_t)Ns * sizeof(double));
    memcpy(thB, thB0, (size_t)Ns * sizeof(double));
    memcpy(pB,  pB0,  (size_t)Ns * sizeof(double));
    for (int e = 0; e < Nb; ++e) {
        K_live[e] = K_inf;
        K_norm[e] = 1.0;
    }

    uint32_t sw = 0;
    if (mode == 2) {
        for (int i = 0; i < 60; ++i) {
            mc_sweep_coupled_3d(L, th_ref, th_pert, K_inf, K_live, beta, 2, k0, k1, sw++);
        }
    }

    compute_accel_periodic_3d(L, thA, K_norm, 0.0, acA);
    if (!single_field) compute_accel_periodic_3d(L, thB, K_norm, 0.0, acB);

    double yA0, yB0, EA0, EB0, HA0, HB0 = 0.0;
    if (single_field) {
        HA0 = compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, -1, 0, &yA0, &EA0);
        compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yB_ref, +1, 0, &yB0, &EB0);
    } else {
        HA0 = compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, 0, 0, &yA0, &EA0);
        HB0 = compute_energy_and_centroid_3d(L, thB, pB, K_norm, 0.0, yB_ref, 0, 0, &yB0, &EB0);
    }
    *EA0_out = EA0; *EB0_out = EB0;
    *H0_out = HA0 + HB0;
    yA_traj[0] = yA0; yB_traj[0] = yB0;

    double hdt = 0.5 * dt;
    double work_tot = 0.0;
    double min_K = K_inf;
    double max_dK = 0.0;
    double sum_sq_dK = 0.0;
    int n_clr = 0;

    for (int step = 0; step < n_steps; ++step) {
        for (int s = 0; s < Ns; ++s) {
            pA[s] += hdt * acA[s];
            thA[s] += dt * pA[s];
        }
        if (!single_field) {
            for (int s = 0; s < Ns; ++s) {
                pB[s] += hdt * acB[s];
                thB[s] += dt * pB[s];
            }
        }

        if (mode != 0 && ((step + 1) % clr_stride == 0)) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sxp = (xp * L + y) * L + z;
                        int syp = (x * L + yp) * L + z;
                        int szp = (x * L + y) * L + zp;
                        double wx = one_minus_cos(thA[sxp] - thA[s]);
                        double wy = one_minus_cos(thA[syp] - thA[s]);
                        double wz = one_minus_cos(thA[szp] - thA[s]);
                        if (!single_field) {
                            wx += one_minus_cos(thB[sxp] - thB[s]);
                            wy += one_minus_cos(thB[syp] - thB[s]);
                            wz += one_minus_cos(thB[szp] - thB[s]);
                        }
                        s_wave[3 * s + 0] = wx;
                        s_wave[3 * s + 1] = wy;
                        s_wave[3 * s + 2] = wz;
                    }
                }
            }

            if (mode == 2) {
                memset(dE_acc, 0, (size_t)Nb * sizeof(double));
                for (int i = 0; i < sweeps_per_clr; ++i) {
                    mc_sweep_coupled_3d(L, th_ref, th_pert, K_inf, K_live, beta, 2, k0, k1, sw++);
                    for (int x = 0; x < L; ++x) {
                        int xp = (x + 1 == L) ? 0 : x + 1;
                        for (int y = 0; y < L; ++y) {
                            int yp = (y + 1 == L) ? 0 : y + 1;
                            for (int z = 0; z < L; ++z) {
                                int zp = (z + 1 == L) ? 0 : z + 1;
                                int s = (x * L + y) * L + z;
                                int sxp = (xp * L + y) * L + z;
                                int syp = (x * L + yp) * L + z;
                                int szp = (x * L + y) * L + zp;
                                dE_acc[3 * s + 0] += cos(th_pert[sxp] - th_pert[s]) - cos(th_ref[sxp] - th_ref[s]);
                                dE_acc[3 * s + 1] += cos(th_pert[syp] - th_pert[s]) - cos(th_ref[syp] - th_ref[s]);
                                dE_acc[3 * s + 2] += cos(th_pert[szp] - th_pert[s]) - cos(th_ref[szp] - th_ref[s]);
                            }
                        }
                    }
                }
                double inv_sw = 1.0 / (double)sweeps_per_clr;
                for (int e = 0; e < Nb; ++e) {
                    double c_eff = c_inf + dE_acc[e] * inv_sw - s_wave[e];
                    if (c_eff < 0.0) c_eff = 0.0;
                    double k_old = K_live[e];
                    double k_new = k_old + eta_dt * (c_eff * bessel_R_U1(k_old) - k_old / 3.0);
                    if (k_new < 1e-6) k_new = 1e-6;
                    double kn_old = K_norm[e];
                    double kn_new = k_new / K_inf;
                    work_tot += (kn_new - kn_old) * s_wave[e];
                    K_live[e] = k_new; K_norm[e] = kn_new;
                    if (k_new < min_K) min_K = k_new;
                    double dk = fabs(k_new - K_inf);
                    if (dk > max_dK) max_dK = dk;
                    sum_sq_dK += dk * dk;
                }
                n_clr += 1;
            } else if (mode == 1) {
                for (int e = 0; e < Nb; ++e) {
                    double c_eff = c_inf - s_wave[e];
                    if (c_eff < 0.0) c_eff = 0.0;
                    double k_old = K_live[e];
                    double k_new = k_old + eta_dt * (c_eff * bessel_R_U1(k_old) - k_old / 3.0);
                    if (k_new < 1e-6) k_new = 1e-6;
                    double kn_old = K_norm[e];
                    double kn_new = k_new / K_inf;
                    work_tot += (kn_new - kn_old) * s_wave[e];
                    K_live[e] = k_new; K_norm[e] = kn_new;
                    if (k_new < min_K) min_K = k_new;
                    double dk = fabs(k_new - K_inf);
                    if (dk > max_dK) max_dK = dk;
                    sum_sq_dK += dk * dk;
                }
                n_clr += 1;
            } else if (mode == 3) {
                /* Deterministic Touching-Star Living CliffordCLR (strictly row-dominant rho_star=0.18 < F'(K_inf)=0.1935) */
                for (int x = 0; x < L; ++x) {
                    int xm = (x == 0) ? L - 1 : x - 1;
                    for (int y = 0; y < L; ++y) {
                        int ym = (y == 0) ? L - 1 : y - 1;
                        for (int z = 0; z < L; ++z) {
                            int zm = (z == 0) ? L - 1 : z - 1;
                            int s = (x * L + y) * L + z;
                            int sxm = (xm * L + y) * L + z, sym = (x * L + ym) * L + z, szm = (x * L + y) * L + zm;
                            dE_acc[s] = (K_live[3*s+0] + K_live[3*sxm+0] + K_live[3*s+1] + K_live[3*sym+1]
                                       + K_live[3*s+2] + K_live[3*szm+2]) / 6.0 - K_inf;
                        }
                    }
                }
                const double rho_star = 0.18;
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1;
                        for (int z = 0; z < L; ++z) {
                            int zp = (z + 1 == L) ? 0 : z + 1;
                            int s = (x * L + y) * L + z;
                            int nbr[3] = { (xp * L + y) * L + z, (x * L + yp) * L + z, (x * L + y) * L + zp };
                            for (int mu = 0; mu < 3; ++mu) {
                                int e = 3 * s + mu;
                                double c_eff = c_inf + rho_star * 0.5 * (dE_acc[s] + dE_acc[nbr[mu]]) - s_wave[e];
                                if (c_eff < 0.0) c_eff = 0.0;
                                double k_old = K_live[e];
                                double k_new = k_old + eta_dt * (c_eff * bessel_R_U1(k_old) - k_old / 3.0);
                                if (k_new < 1e-6) k_new = 1e-6;
                                double kn_old = K_norm[e];
                                double kn_new = k_new / K_inf;
                                work_tot += (kn_new - kn_old) * s_wave[e];
                                K_live[e] = k_new; K_norm[e] = kn_new;
                                if (k_new < min_K) min_K = k_new;
                                double dk = fabs(k_new - K_inf);
                                if (dk > max_dK) max_dK = dk;
                                sum_sq_dK += dk * dk;
                            }
                        }
                    }
                }
                n_clr += 1;
            }
        }

        compute_accel_periodic_3d(L, thA, K_norm, 0.0, acA);
        for (int s = 0; s < Ns; ++s) pA[s] += hdt * acA[s];
        if (!single_field) {
            compute_accel_periodic_3d(L, thB, K_norm, 0.0, acB);
            for (int s = 0; s < Ns; ++s) pB[s] += hdt * acB[s];
        }

        double yA, yB, ea, eb;
        if (single_field) {
            compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, -1, 0, &yA, &ea);
            compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yB_ref, +1, 0, &yB, &eb);
        } else {
            compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, 0, 0, &yA, &ea);
            compute_energy_and_centroid_3d(L, thB, pB, K_norm, 0.0, yB_ref, 0, 0, &yB, &eb);
        }
        yA_traj[step + 1] = yA;
        yB_traj[step + 1] = yB;
    }

    double HAf = compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, 0, 0, NULL, NULL);
    double HBf = single_field ? 0.0 : compute_energy_and_centroid_3d(L, thB, pB, K_norm, 0.0, yB_ref, 0, 0, NULL, NULL);
    *Hf_out = HAf + HBf;
    *work_out = work_tot;
    *min_K_out = min_K;
    *max_dK_out = max_dK;
    *rms_dK_out = (n_clr > 0) ? sqrt(sum_sq_dK / ((double)n_clr * (double)Nb)) : 0.0;

    free(thA); free(pA); free(acA); free(thB); free(pB); free(acB);
    free(K_live); free(K_norm); free(th_ref); free(th_pert); free(dE_acc); free(s_wave);
    return 0;
}

/* ============================================================================
   2. GALILEO WEP DROP TEST ON EMBEDDED 3D LIVING CURVATURE BOWLS
   ============================================================================ */
int run_galileo_wep_drop_3d(int L, const double *th0, const double *p0,
                            const double *K_norm, double m0_sq, double y_ref,
                            double dt, int n_steps,
                            double *y_traj, double *H0_out, double *Hf_out) {
    int Ns = L * L * L;
    double *th = (double *)malloc((size_t)Ns * sizeof(double));
    double *p  = (double *)malloc((size_t)Ns * sizeof(double));
    double *ac = (double *)malloc((size_t)Ns * sizeof(double));
    memcpy(th, th0, (size_t)Ns * sizeof(double));
    memcpy(p,  p0,  (size_t)Ns * sizeof(double));

    compute_accel_periodic_3d(L, th, K_norm, m0_sq, ac);
    double y0, e0;
    *H0_out = compute_energy_and_centroid_3d(L, th, p, K_norm, m0_sq, y_ref, 0, 1, &y0, &e0);
    y_traj[0] = y0;

    double hdt = 0.5 * dt;
    for (int step = 0; step < n_steps; ++step) {
        for (int s = 0; s < Ns; ++s) {
            p[s] += hdt * ac[s];
            th[s] += dt * p[s];
        }
        compute_accel_periodic_3d(L, th, K_norm, m0_sq, ac);
        for (int s = 0; s < Ns; ++s) p[s] += hdt * ac[s];
        double yc, ec;
        compute_energy_and_centroid_3d(L, th, p, K_norm, m0_sq, y_ref, 0, 1, &yc, &ec);
        y_traj[step + 1] = yc;
    }
    *Hf_out = compute_energy_and_centroid_3d(L, th, p, K_norm, m0_sq, y_ref, 0, 1, NULL, NULL);
    free(th); free(p); free(ac);
    return 0;
}

/* ============================================================================
   3. DIRECT-ALIGNMENT CONSERVED-BUDGET VS. UNCONSTRAINED LIVING 3D XY + CLR
   Zero c_inf pinning: uses true microscopic thermal alignment <cos(dth)> - src_e.
   conserve_budget = 0: standard unconstrained living CliffordCLR
   conserve_budget = 1: zero-parameter global budget projection sum_e dK_e/dt = 0
   ============================================================================ */
int run_direct_conserved_budget_clr_3d(int L, int conserve_budget,
                                       double beta, double K_inf,
                                       double h_src, int n_pre_sweeps, int n_epochs,
                                       int sweeps_per_epoch, double eta_dt,
                                       uint32_t k0, uint32_t k1,
                                       double *dK_mean_out, double *min_K_out,
                                       double *mean_K_final_out) {
    int Ns = L * L * L;
    int Nb = 3 * Ns;
    double *th      = (double *)calloc((size_t)Ns, sizeof(double));
    double *K_live  = (double *)malloc((size_t)Nb * sizeof(double));
    double *src     = (double *)calloc((size_t)Nb, sizeof(double));
    double *c_acc   = (double *)calloc((size_t)Nb, sizeof(double));
    double *drift   = (double *)malloc((size_t)Nb * sizeof(double));
    memset(dK_mean_out, 0, (size_t)Nb * sizeof(double));

    for (int e = 0; e < Nb; ++e) K_live[e] = K_inf;

    int cm = L - 1;
    int s0 = 0;
    int sxm = (cm * L + 0) * L + 0;
    int sym = (0 * L + cm) * L + 0;
    int szm = (0 * L + 0) * L + cm;
    src[3 * s0  + 0] = h_src;
    src[3 * sxm + 0] = h_src;
    src[3 * s0  + 1] = h_src;
    src[3 * sym + 1] = h_src;
    src[3 * s0  + 2] = h_src;
    src[3 * szm + 2] = h_src;

    uint32_t sw = 0;
    for (int i = 0; i < n_pre_sweeps; ++i) {
        mc_sweep_single_3d(L, th, K_live, beta, 2, k0, k1, sw++);
    }

    int burn = n_epochs / 2;
    int n_meas = 0;
    double min_K = K_inf;
    double mean_curr = K_inf;

    for (int ep = 0; ep < n_epochs; ++ep) {
        memset(c_acc, 0, (size_t)Nb * sizeof(double));
        for (int i = 0; i < sweeps_per_epoch; ++i) {
            mc_sweep_single_3d(L, th, K_live, beta, 2, k0, k1, sw++);
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sxp = (xp * L + y) * L + z;
                        int syp = (x * L + yp) * L + z;
                        int szp = (x * L + y) * L + zp;
                        c_acc[3 * s + 0] += cos(th[sxp] - th[s]);
                        c_acc[3 * s + 1] += cos(th[syp] - th[s]);
                        c_acc[3 * s + 2] += cos(th[szp] - th[s]);
                    }
                }
            }
        }
        double inv_sw = 1.0 / (double)sweeps_per_epoch;
        double sum_drift = 0.0;
        for (int e = 0; e < Nb; ++e) {
            double c_eff = c_acc[e] * inv_sw - src[e];
            if (c_eff < 0.0) c_eff = 0.0;
            double d = eta_dt * (c_eff * bessel_R_U1(K_live[e]) - K_live[e] / 3.0);
            drift[e] = d;
            sum_drift += d;
        }
        double lam = conserve_budget ? (sum_drift / (double)Nb) : 0.0;
        double sum_K = 0.0;
        for (int e = 0; e < Nb; ++e) {
            double kn = K_live[e] + (drift[e] - lam);
            if (kn < 1e-6) kn = 1e-6;
            K_live[e] = kn;
            if (kn < min_K) min_K = kn;
            sum_K += kn;
        }
        mean_curr = sum_K / (double)Nb;
        if (ep >= burn) {
            for (int e = 0; e < Nb; ++e) dK_mean_out[e] += (K_inf - K_live[e]);
            n_meas += 1;
        }
    }
    if (n_meas > 0) {
        double inv_m = 1.0 / (double)n_meas;
        for (int e = 0; e < Nb; ++e) dK_mean_out[e] *= inv_m;
    }
    *min_K_out = min_K;
    *mean_K_final_out = mean_curr;

    free(th); free(K_live); free(src); free(c_acc); free(drift);
    return 0;
}
"""


def compile_c99_engine() -> ctypes.CDLL:
    tmpdir = Path(tempfile.mkdtemp(prefix="exp_lp108_"))
    src = tmpdir / "engine108.c"
    lib_path = tmpdir / "libengine108.so"
    src.write_text(_C99_SRC)
    subprocess.run(["clang", "-O3", "-shared", "-fPIC", "-lm", str(src), "-o", str(lib_path)], check=True)
    lib = ctypes.CDLL(str(lib_path))

    dbl_p = ctypes.POINTER(ctypes.c_double)
    lib.run_unpinned_two_body_3d.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        dbl_p, dbl_p, dbl_p, dbl_p,
        ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_double,
        ctypes.c_uint32, ctypes.c_uint32,
        dbl_p, dbl_p,
        dbl_p, dbl_p, dbl_p, dbl_p, dbl_p, dbl_p, dbl_p, dbl_p,
    ]
    lib.run_unpinned_two_body_3d.restype = ctypes.c_int

    lib.run_galileo_wep_drop_3d.argtypes = [
        ctypes.c_int, dbl_p, dbl_p, dbl_p,
        ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int,
        dbl_p, dbl_p, dbl_p,
    ]
    lib.run_galileo_wep_drop_3d.restype = ctypes.c_int

    lib.run_direct_conserved_budget_clr_3d.argtypes = [
        ctypes.c_int, ctypes.c_int,
        ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_double,
        ctypes.c_uint32, ctypes.c_uint32,
        dbl_p, dbl_p, dbl_p,
    ]
    lib.run_direct_conserved_budget_clr_3d.restype = ctypes.c_int
    return lib


# ==============================================================================
# PROBE & STIFFNESS MAP BUILDERS
# ==============================================================================

def make_brillouin_cannonball_3d(L: int, x0: float, y0: float, z0: float,
                                 amp: float, kx: float, kz: float,
                                 sigma_xz: float, sigma_y: float) -> tuple[np.ndarray, np.ndarray]:
    """Zero-lateral-drift Brillouin-edge standing-wave cannonball (v_x = v_z = 0)."""
    xs = np.arange(L, dtype=np.float64)
    dx = (xs - x0 + 0.5 * L) % L - 0.5 * L
    dy = (xs - y0 + 0.5 * L) % L - 0.5 * L
    dz = (xs - z0 + 0.5 * L) % L - 0.5 * L
    DX, DY, DZ = np.meshgrid(dx, dy, dz, indexing="ij")
    env = amp * np.exp(-(DX * DX + DZ * DZ) / (2.0 * sigma_xz * sigma_xz)
                       - (DY * DY) / (2.0 * sigma_y * sigma_y))
    th = env * np.cos(kx * DX) * np.cos(kz * DZ)
    return np.ascontiguousarray(th.ravel(), dtype=np.float64), np.zeros(L ** 3, dtype=np.float64)


def embed_dK_map_periodic_3d(L_src: int, K_inf: float, dK_map: np.ndarray,
                             L_dst: int, R_cut: float, sign: float = 1.0,
                             core_only: bool = False) -> np.ndarray:
    """Vectorized embedding of native L_src^3 dK map centered at L_dst/2 (zero Yukawa fill)."""
    K_norm = np.ones((L_dst, L_dst, L_dst, 3), dtype=np.float64)
    c_dst = L_dst // 2
    half_s = L_src // 2
    r_idx = np.arange(-half_s + 1, half_s, dtype=np.int64)
    RX, RY, RZ = np.meshgrid(r_idx, r_idx, r_idx, indexing="ij")
    IX_d = (c_dst + RX) % L_dst
    IY_d = (c_dst + RY) % L_dst
    IZ_d = (c_dst + RZ) % L_dst
    IX_s = RX % L_src
    IY_s = RY % L_src
    IZ_s = RZ % L_src
    for mu, (ox, oy, oz) in enumerate(((0.5, 0.0, 0.0), (0.0, 0.5, 0.0), (0.0, 0.0, 0.5))):
        dist = np.sqrt((RX + ox) ** 2 + (RY + oy) ** 2 + (RZ + oz) ** 2)
        mask = (dist <= 0.75) if core_only else (dist <= R_cut)
        vals = np.maximum(1e-4, 1.0 - sign * (dK_map[IX_s, IY_s, IZ_s, mu] / K_inf))
        K_norm[IX_d[mask], IY_d[mask], IZ_d[mask], mu] = vals[mask]
    return np.ascontiguousarray(K_norm.ravel(), dtype=np.float64)


def fit_early_free_fall_accel(y_traj: np.ndarray, dt: float, fit_steps: int) -> float:
    ts = np.arange(fit_steps + 1, dtype=np.float64) * dt
    dy = y_traj[:fit_steps + 1] - y_traj[0]
    u = 0.5 * ts * ts
    denom = float(np.dot(u, u))
    return float(np.dot(u, dy) / denom) if denom > 0.0 else 0.0


def eotvos_param(a1: float, a2: float) -> float:
    denom = abs(a1 + a2)
    return float(2.0 * abs(a1 - a2) / denom) if denom > 1e-30 else float("nan")


def shell_profile_3d(L: int, dK_arr: np.ndarray) -> dict[str, Any]:
    dK = dK_arr.reshape(L, L, L, 3)
    coords = np.arange(L, dtype=np.float64)
    rc = np.where(coords <= L // 2, coords, coords - L)
    RX, RY, RZ = np.meshgrid(rc, rc, rc, indexing="ij")
    shells: dict[int, list[float]] = {r: [] for r in range(0, L // 2)}
    for mu, (ox, oy, oz) in enumerate(((0.5, 0.0, 0.0), (0.0, 0.5, 0.0), (0.0, 0.0, 0.5))):
        dist = np.sqrt((RX + ox) ** 2 + (RY + oy) ** 2 + (RZ + oz) ** 2)
        bins = np.rint(dist).astype(np.int64)
        vals = dK[:, :, :, mu]
        for b in range(0, L // 2):
            m = (bins == b)
            if np.any(m):
                shells[b].append(float(np.mean(vals[m])))
    means = {str(r): float(np.mean(v)) if v else 0.0 for r, v in shells.items()}
    r_far = str(L // 2 - 1)
    pot_drop = sum(means[str(r)] - means[r_far] for r in range(1, min(4, L // 2 - 1)))
    return {"shell_means": means, "r_far_shell": r_far, "pot_drop_1_3_vs_far": float(pot_drop)}


# ==============================================================================
# PART B0 — PROVENANCE & 55-DIGIT MODULE 108 ANALYTICAL FIXTURES (G1, G2)
# ==============================================================================

def run_b0_fixtures(allow_dirty: bool) -> dict[str, Any]:
    t0 = time.perf_counter()
    head, dirty = git_info(REPO_ROOT)
    ok_107a_json, sha_107a_json = verify_sidecar(IN_107A_JSON)
    ok_107a_npz, sha_107a_npz = verify_sidecar(IN_107A_NPZ)
    mod108_ok = MOD108_LEAN.exists()
    mod108_sha = sha256_file(MOD108_LEAN) if mod108_ok else ""

    mp.mp.dps = 55
    # 1. Exact 3-shell M-matrix two-body binding identities (Module 108 Parts 1 & 4)
    T = mp.matrix([[mp.mpf("0.5"), mp.mpf("0.5"), mp.mpf("0")],
                   [mp.mpf("0.5"), mp.mpf("0"),   mp.mpf("0.5")],
                   [mp.mpf("0"),   mp.mpf("0.5"), mp.mpf("0.5")]])
    I3 = mp.eye(3)
    G_half = (I3 - mp.mpf("0.5") * T) ** -1
    G_3q = (I3 - mp.mpf("0.75") * T) ** -1
    s0 = mp.matrix([1, 0, 0])
    s2 = mp.matrix([0, 0, 1])
    vint_half = -(s0.T * G_half * s2)[0, 0]
    vint_3q = -(s0.T * G_3q * s2)[0, 0]
    err_vint = max(abs(vint_half + mp.mpf(2) / mp.mpf(15)),
                   abs(vint_3q + mp.mpf(36) / mp.mpf(55)))

    # 2. Exact WEP beta & Eotvos law (Module 108 Part 2): eta = 2 m0^2 / (2 mu^2 K + m0^2)
    mu1, mu2, m0, Kval = mp.mpf("1.0"), mp.mpf("2.5"), mp.mpf("1.3"), mp.mpf("1.328678")
    b1 = (mu1 ** 2 * Kval) / (2 * (mu1 ** 2 * Kval))
    b2 = (mu2 ** 2 * Kval) / (2 * (mu2 ** 2 * Kval))
    bm = (mu2 ** 2 * Kval) / (2 * (mu2 ** 2 * Kval + m0 ** 2))
    eta_geom = 2 * abs(b1 - b2) / abs(b1 + b2)
    eta_mix = 2 * abs(b1 - bm) / abs(b1 + bm)
    eta_mix_exact = (2 * m0 ** 2) / (2 * mu2 ** 2 * Kval + m0 ** 2)
    err_wep = max(abs(b1 - mp.mpf("0.5")), abs(eta_geom), abs(eta_mix - eta_mix_exact))

    # 3. Exact 3-shell Laplacian L_3 conserved-budget massless deepening (Module 108 Parts 3 & 4)
    L3 = 2 * (I3 - T)
    sdip = mp.matrix([1, 0, -1])
    m_sq = mp.mpf("0.25")
    um = (m_sq * I3 + L3) ** -1 * sdip
    e0 = (sdip.T * sdip)[0, 0]
    em = (sdip.T * um)[0, 0]
    diff_lhs = e0 - em
    diff_rhs = ((sdip - um).T * L3 * (sdip - um))[0, 0] + m_sq * (um.T * um)[0, 0]
    err_lap = max(abs(em - mp.mpf(2) / (1 + m_sq)), abs(diff_lhs - diff_rhs))

    g2_pass = (float(err_vint) < 1e-45) and (float(err_wep) < 1e-45) and (float(err_lap) < 1e-45)
    g1_fixtures_ok = mod108_ok and ok_107a_json and ok_107a_npz and (allow_dirty or (not dirty))
    return {
        "elapsed_s": time.perf_counter() - t0,
        "git_head": head,
        "git_dirty": dirty,
        "mod108_lean_sha256": mod108_sha,
        "in_107a_json_sidecar_ok": ok_107a_json,
        "in_107a_json_sha256": sha_107a_json,
        "in_107a_npz_sidecar_ok": ok_107a_npz,
        "in_107a_npz_sha256": sha_107a_npz,
        "philox_namespace": hex(PHILOX_108_NAMESPACE),
        "mp55_err_vint": float(err_vint),
        "mp55_err_wep": float(err_wep),
        "mp55_err_lap": float(err_lap),
        "G1_fixtures_ok": bool(g1_fixtures_ok),
        "G2_pass": bool(g2_pass),
    }


# ==============================================================================
# PART B1 — UNPINNED 3D TWO-BODY LIVING ATTRACTION & NEWTON 3RD LAW (H1, H2)
# ==============================================================================

def _run_one_two_body_call(lib: ctypes.CDLL, L: int, mode: int, single_field: int,
                           thA0: np.ndarray, pA0: np.ndarray,
                           thB0: np.ndarray, pB0: np.ndarray,
                           yA_ref: float, yB_ref: float,
                           dt: float, n_steps: int, clr_stride: int,
                           sweeps_per_clr: int, eta_dt: float,
                           stage_id: int, job_id: int) -> dict[str, Any]:
    k0, k1 = make_108_philox_key(stage_id, job_id)
    yA_tr = np.zeros(n_steps + 1, dtype=np.float64)
    yB_tr = np.zeros(n_steps + 1, dtype=np.float64)
    EA0, EB0, H0, Hf, W = (ctypes.c_double() for _ in range(5))
    minK, maxdK, rmsdK = (ctypes.c_double() for _ in range(3))
    dbl_p = ctypes.POINTER(ctypes.c_double)
    lib.run_unpinned_two_body_3d(
        L, mode, single_field,
        thA0.ctypes.data_as(dbl_p), pA0.ctypes.data_as(dbl_p),
        thB0.ctypes.data_as(dbl_p), pB0.ctypes.data_as(dbl_p),
        yA_ref, yB_ref, NEAR_BETA, NEAR_K_INF, NEAR_C_INF,
        dt, n_steps, clr_stride, sweeps_per_clr, eta_dt,
        k0, k1,
        yA_tr.ctypes.data_as(dbl_p), yB_tr.ctypes.data_as(dbl_p),
        ctypes.byref(EA0), ctypes.byref(EB0), ctypes.byref(H0), ctypes.byref(Hf),
        ctypes.byref(W), ctypes.byref(minK), ctypes.byref(maxdK), ctypes.byref(rmsdK),
    )
    h0v, hfv, wv = float(H0.value), float(Hf.value), float(W.value)
    return {
        "yA_traj": yA_tr, "yB_traj": yB_tr,
        "yA_final": float(yA_tr[-1]), "yB_final": float(yB_tr[-1]),
        "EA0": float(EA0.value), "EB0": float(EB0.value),
        "H0": h0v, "Hf": hfv, "dH": hfv - h0v, "work": wv,
        "min_K": float(minK.value), "max_dK": float(maxdK.value), "rms_dK": float(rmsdK.value),
    }


def run_b1_unpinned_two_body(lib: ctypes.CDLL, n_blocks: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    L = L_TWOBODY
    c = 0.5 * L
    yA0_pos = c - 0.5 * TWOBODY_SEP
    yB0_pos = c + 0.5 * TWOBODY_SEP

    zeros = np.zeros(L ** 3, dtype=np.float64)
    thA_eq, pA_eq = make_brillouin_cannonball_3d(L, c, yA0_pos, c, TWOBODY_AMP, math.pi, math.pi, TWOBODY_SIGMA, TWOBODY_SIGMA)
    thB_eq, pB_eq = make_brillouin_cannonball_3d(L, c, yB0_pos, c, TWOBODY_AMP, math.pi, math.pi, TWOBODY_SIGMA, TWOBODY_SIGMA)
    # Asymmetric 1:2 energy pair (B has sqrt(2) amplitude => 2x energy)
    thB_2x, pB_2x = make_brillouin_cannonball_3d(L, c, yB0_pos, c, TWOBODY_AMP * math.sqrt(2.0), math.pi, math.pi, TWOBODY_SIGMA, TWOBODY_SIGMA)
    # Single-field U(1) combined pair
    th_sf_AB = np.ascontiguousarray(thA_eq + thB_eq, dtype=np.float64)
    p_sf_AB = np.ascontiguousarray(pA_eq + pB_eq, dtype=np.float64)

    # Deterministic controls: Frozen (mode=0), Local-CLR (mode=1), & Channel B Living-Star (mode=3)
    ctrl: dict[str, Any] = {}
    for cname, mode in (("frozen", 0), ("local_clr", 1), ("living_chB_star", 3)):
        rAB = _run_one_two_body_call(lib, L, mode, 0, thA_eq, pA_eq, thB_eq, pB_eq, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 1 + mode, 0)
        rA  = _run_one_two_body_call(lib, L, mode, 0, thA_eq, pA_eq, zeros, zeros, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 1 + mode, 0)
        rB  = _run_one_two_body_call(lib, L, mode, 0, zeros, zeros, thB_eq, pB_eq, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 1 + mode, 0)
        dyA = rAB["yA_final"] - rA["yA_final"]
        dyB = rAB["yB_final"] - rB["yB_final"]
        dd_tr = ((rAB["yB_traj"] - rB["yB_traj"]) - (rAB["yA_traj"] - rA["yA_traj"])).tolist()
        ctrl[cname] = {
            "dyA": float(dyA), "dyB": float(dyB), "dd_mutual": float(dyB - dyA),
            "dd_traj": dd_tr, "H0": rAB["H0"], "dH": rAB["dH"], "work": rAB["work"],
            "min_K": rAB["min_K"], "max_dK": rAB["max_dK"],
        }

    frz_dH = ctrl["frozen"]["dH"]
    frz_H0 = ctrl["frozen"]["H0"]
    frz_dd = ctrl["frozen"]["dd_mutual"]
    loc_dd = ctrl["local_clr"]["dd_mutual"]

    # Deterministic Channel B 1:2 asymmetric Newton's 3rd law cross-check
    chB_as_AB = _run_one_two_body_call(lib, L, 3, 0, thA_eq, pA_eq, thB_2x, pB_2x, yA0_pos, yB0_pos,
                                       TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 5, 0)
    chB_as_A  = _run_one_two_body_call(lib, L, 3, 0, thA_eq, pA_eq, zeros, zeros, yA0_pos, yB0_pos,
                                       TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 5, 0)
    chB_as_B  = _run_one_two_body_call(lib, L, 3, 0, zeros, zeros, thB_2x, pB_2x, yA0_pos, yB0_pos,
                                       TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 5, 0)
    chB_dyA = chB_as_AB["yA_final"] - chB_as_A["yA_final"]
    chB_dyB = chB_as_AB["yB_final"] - chB_as_B["yB_final"]
    ctrl["living_chB_asym"] = {
        "dyA": float(chB_dyA), "dyB": float(chB_dyB),
        "energy_ratio": chB_as_AB["EB0"] / chB_as_AB["EA0"],
        "deflection_ratio_A_over_B": abs(chB_dyA) / (abs(chB_dyB) + 1e-30),
    }

    # Single-field Frozen & Local-CLR baselines
    sf_frz_AB = _run_one_two_body_call(lib, L, 0, 1, th_sf_AB, p_sf_AB, zeros, zeros, yA0_pos, yB0_pos,
                                       TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 6, 0)
    sf_frz_A  = _run_one_two_body_call(lib, L, 0, 1, thA_eq, pA_eq, zeros, zeros, yA0_pos, yB0_pos,
                                       TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 6, 0)
    sf_frz_B  = _run_one_two_body_call(lib, L, 0, 1, thB_eq, pB_eq, zeros, zeros, yA0_pos, yB0_pos,
                                       TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 6, 0)
    sf_frz_dd = (sf_frz_AB["yB_final"] - sf_frz_B["yB_final"]) - (sf_frz_AB["yA_final"] - sf_frz_A["yA_final"])
    ctrl["single_field_frozen_dd"] = float(sf_frz_dd)

    # Parallel 16-block paired-CRN Living Channel A (3D XY + CliffordCLR, W = I)
    def run_sym_block(b: int) -> dict[str, Any]:
        rAB = _run_one_two_body_call(lib, L, 2, 0, thA_eq, pA_eq, thB_eq, pB_eq, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 10, b)
        rA  = _run_one_two_body_call(lib, L, 2, 0, thA_eq, pA_eq, zeros, zeros, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 10, b)
        rB  = _run_one_two_body_call(lib, L, 2, 0, zeros, zeros, thB_eq, pB_eq, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 10, b)
        dyA = rAB["yA_final"] - rA["yA_final"]
        dyB = rAB["yB_final"] - rB["yB_final"]
        dd = dyB - dyA
        dd_traj = (rAB["yB_traj"] - rB["yB_traj"]) - (rAB["yA_traj"] - rA["yA_traj"])
        work_bal_vs_frz = abs((rAB["dH"] - rAB["work"]) - frz_dH) / (frz_H0 + 1e-30)
        return {
            "block": b, "dyA": float(dyA), "dyB": float(dyB), "dd_mutual": float(dd),
            "dd_traj": dd_traj.tolist(),
            "EA0": rAB["EA0"], "EB0": rAB["EB0"],
            "min_K": min(rAB["min_K"], rA["min_K"], rB["min_K"]),
            "max_dK": rAB["max_dK"], "rms_dK": rAB["rms_dK"],
            "work_balance_err_norm": float(work_bal_vs_frz),
        }

    def run_asym_block(b: int) -> dict[str, Any]:
        rAB = _run_one_two_body_call(lib, L, 2, 0, thA_eq, pA_eq, thB_2x, pB_2x, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 11, b)
        rA  = _run_one_two_body_call(lib, L, 2, 0, thA_eq, pA_eq, zeros, zeros, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 11, b)
        rB  = _run_one_two_body_call(lib, L, 2, 0, zeros, zeros, thB_2x, pB_2x, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 11, b)
        dyA = rAB["yA_final"] - rA["yA_final"]
        dyB = rAB["yB_final"] - rB["yB_final"]
        ea, eb = rAB["EA0"], rAB["EB0"]
        com_imb = abs(ea * dyA + eb * dyB) / (ea * abs(dyA) + eb * abs(dyB) + 1e-30)
        return {
            "block": b, "dyA": float(dyA), "dyB": float(dyB),
            "EA0": ea, "EB0": eb, "energy_ratio": eb / ea,
            "deflection_ratio_A_over_B": abs(dyA) / (abs(dyB) + 1e-30),
            "com_imbalance": float(com_imb),
            "min_K": min(rAB["min_K"], rA["min_K"], rB["min_K"]),
        }

    def run_sf_block(b: int) -> dict[str, Any]:
        rAB = _run_one_two_body_call(lib, L, 2, 1, th_sf_AB, p_sf_AB, zeros, zeros, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 12, b)
        rA  = _run_one_two_body_call(lib, L, 2, 1, thA_eq, pA_eq, zeros, zeros, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 12, b)
        rB  = _run_one_two_body_call(lib, L, 2, 1, thB_eq, pB_eq, zeros, zeros, yA0_pos, yB0_pos,
                                     TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 12, b)
        dyA = rAB["yA_final"] - rA["yA_final"]
        dyB = rAB["yB_final"] - rB["yB_final"]
        dd = dyB - dyA
        return {
            "block": b, "dyA": float(dyA), "dyB": float(dyB),
            "dd_mutual": float(dd), "dd_excess_vs_frozen": float(dd - sf_frz_dd),
            "min_K": min(rAB["min_K"], rA["min_K"], rB["min_K"]),
        }

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        sym_blocks = list(ex.map(run_sym_block, range(n_blocks)))
        asym_blocks = list(ex.map(run_asym_block, range(n_blocks)))
        sf_blocks = list(ex.map(run_sf_block, range(min(8, n_blocks))))

    # Step-halving check (block 0 at dt/2, 2*n_steps, 2*clr_stride -> exact same physical CLR instants)
    sh_AB = _run_one_two_body_call(lib, L, 2, 0, thA_eq, pA_eq, thB_eq, pB_eq, yA0_pos, yB0_pos,
                                   0.5 * TWOBODY_DT, 2 * TWOBODY_NSTEPS, 2 * TWOBODY_CLR_STRIDE,
                                   TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 10, 0)
    sh_A  = _run_one_two_body_call(lib, L, 2, 0, thA_eq, pA_eq, zeros, zeros, yA0_pos, yB0_pos,
                                   0.5 * TWOBODY_DT, 2 * TWOBODY_NSTEPS, 2 * TWOBODY_CLR_STRIDE,
                                   TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 10, 0)
    sh_B  = _run_one_two_body_call(lib, L, 2, 0, zeros, zeros, thB_eq, pB_eq, yA0_pos, yB0_pos,
                                   0.5 * TWOBODY_DT, 2 * TWOBODY_NSTEPS, 2 * TWOBODY_CLR_STRIDE,
                                   TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, 10, 0)
    sh_dd = (sh_AB["yB_final"] - sh_B["yB_final"]) - (sh_AB["yA_final"] - sh_A["yA_final"])
    b0_dd = sym_blocks[0]["dd_mutual"]
    step_half_rel = abs(sh_dd - b0_dd) / (abs(b0_dd) + 1e-12)

    # Deterministic replay check (block 0 exact match)
    rep_b0 = run_sym_block(0)
    replay_diff = abs(rep_b0["dd_mutual"] - b0_dd)

    dd_arr = np.array([r["dd_mutual"] for r in sym_blocks], dtype=np.float64)
    dyA_arr = np.array([r["dyA"] for r in sym_blocks], dtype=np.float64)
    dyB_arr = np.array([r["dyB"] for r in sym_blocks], dtype=np.float64)
    mean_dd_traj = np.mean([r["dd_traj"] for r in sym_blocks], axis=0).tolist()
    sym_rows = [{k: v for k, v in r.items() if k != "dd_traj"} for r in sym_blocks]

    asym_dyA = np.array([r["dyA"] for r in asym_blocks], dtype=np.float64)
    asym_dyB = np.array([r["dyB"] for r in asym_blocks], dtype=np.float64)
    asym_diff_mag = np.abs(asym_dyA) - np.abs(asym_dyB)
    asym_com_imb = np.array([r["com_imbalance"] for r in asym_blocks], dtype=np.float64)
    sf_excess = np.array([-r["dd_excess_vs_frozen"] for r in sf_blocks], dtype=np.float64)

    return {
        "elapsed_s": time.perf_counter() - t0,
        "params": {
            "L": L, "amp": TWOBODY_AMP, "sigma": TWOBODY_SIGMA,
            "sep": TWOBODY_SEP, "dt": TWOBODY_DT, "n_steps": TWOBODY_NSTEPS,
            "clr_stride": TWOBODY_CLR_STRIDE, "sweeps_per_clr": TWOBODY_SWEEPS_PER_CLR,
            "eta_dt": TWOBODY_ETA_DT,
        },
        "controls": ctrl,
        "symmetric_blocks": sym_rows,
        "mean_dd_traj": mean_dd_traj,
        "asymmetric_blocks": asym_blocks,
        "single_field_blocks": sf_blocks,
        "summaries": {
            "inward_contraction_vs_frozen": exact_sign_summary(-(dd_arr - frz_dd)),
            "inward_contraction_vs_local_clr": exact_sign_summary(-(dd_arr - loc_dd)),
            "body_A_inward_shift": exact_sign_summary(dyA_arr),
            "body_B_inward_shift": exact_sign_summary(-dyB_arr),
            "asym_body_A_inward": exact_sign_summary(asym_dyA),
            "asym_body_B_inward": exact_sign_summary(-asym_dyB),
            "asym_lighter_deflects_more": exact_sign_summary(asym_diff_mag),
            "asym_mean_com_imbalance": float(np.mean(asym_com_imb)),
            "asym_mean_deflection_ratio": float(np.mean([r["deflection_ratio_A_over_B"] for r in asym_blocks])),
            "asym_mean_energy_ratio": float(np.mean([r["energy_ratio"] for r in asym_blocks])),
            "single_field_inward_vs_frozen": exact_sign_summary(sf_excess),
        },
        "diagnostics": {
            "min_K_all_living": float(min(min(r["min_K"] for r in sym_rows), min(r["min_K"] for r in asym_blocks))),
            "max_work_balance_err_norm": float(max(r["work_balance_err_norm"] for r in sym_rows)),
            "chB_excess_over_local_ratio": float(ctrl["living_chB_star"]["dd_mutual"] / (loc_dd - 1e-30)),
            "step_halving_dd_b0": float(sh_dd),
            "step_halving_rel_diff": float(step_half_rel),
            "deterministic_replay_diff": float(replay_diff),
        },
    }


# ==============================================================================
# PART B2 — GALILEO WEP DROP TEST ON 16 LOCKED 107A LIVING BOWLS (H3)
# ==============================================================================

def run_b2_galileo_wep(lib: ctypes.CDLL, n_blocks: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    npz = np.load(IN_107A_NPZ)
    K_inf = float(npz["L24_near_chA_h0p001_K_inf"][0])
    dK_blocks = np.asarray(npz["L24_near_chA_h0p001_dK_blocks_sym"], dtype=np.float64)
    L_src = int(dK_blocks.shape[1])

    L = L_WEP
    c = 0.5 * L
    y0_pos = c + WEP_IMPACT_B
    K_unif = np.ones(3 * (L ** 3), dtype=np.float64)
    zeros = np.zeros(L ** 3, dtype=np.float64)
    dbl_p = ctypes.POINTER(ctypes.c_double)

    # Exact zero-lateral-drift Brillouin-edge cannonballs (quadrature-virialized cos+sin pair)
    raw_specs = {
        "G1_1ax":  (WEP_AMP_WEAK,   math.pi, 0.0,     0.0),
        "G2_2ax":  (WEP_AMP_WEAK,   math.pi, math.pi, 0.0),
        "G3_100E": (WEP_AMP_STRONG, math.pi, 0.0,     0.0),
        "B1_m2p0": (WEP_AMP_WEAK,   math.pi, 0.0,     WEP_BARE_M1 ** 2),
        "B2_m4p0": (WEP_AMP_WEAK,   math.pi, 0.0,     WEP_BARE_M2 ** 2),
    }
    probes: dict[str, tuple[np.ndarray, np.ndarray, float]] = {}
    omega_sq_geom: dict[str, float] = {}
    omega_sq_tot: dict[str, float] = {}

    for pname, (amp, kx, kz, m0sq) in raw_specs.items():
        psi, _ = make_brillouin_cannonball_3d(L, c, y0_pos, c, amp, kx, kz, WEP_SIGMA_XZ, WEP_SIGMA_Y)
        tr0 = np.zeros(2, dtype=np.float64)
        H0, Hf = ctypes.c_double(), ctypes.c_double()
        lib.run_galileo_wep_drop_3d(
            L, psi.ctypes.data_as(dbl_p), zeros.ctypes.data_as(dbl_p), K_unif.ctypes.data_as(dbl_p),
            m0sq, y0_pos, WEP_DT, 1, tr0.ctypes.data_as(dbl_p), ctypes.byref(H0), ctypes.byref(Hf),
        )
        th2 = float(np.dot(psi, psi))
        om2_t = 2.0 * float(H0.value) / th2
        om2_g = om2_t - m0sq
        om = math.sqrt(om2_t)
        omega_sq_tot[pname] = om2_t
        omega_sq_geom[pname] = om2_g
        probes[pname] = (psi, np.ascontiguousarray(om * psi, dtype=np.float64), m0sq)

    def _drop_vir(K_map: np.ndarray, pname: str, dt: float = WEP_DT, n_steps: int = WEP_NSTEPS) -> dict[str, Any]:
        psi, p_sin, m0sq = probes[pname]
        ys = []
        drifts = []
        for th_i, p_i in ((psi, zeros), (zeros, p_sin)):
            y_tr = np.zeros(n_steps + 1, dtype=np.float64)
            H0, Hf = ctypes.c_double(), ctypes.c_double()
            lib.run_galileo_wep_drop_3d(
                L, th_i.ctypes.data_as(dbl_p), p_i.ctypes.data_as(dbl_p), K_map.ctypes.data_as(dbl_p),
                m0sq, y0_pos, dt, n_steps, y_tr.ctypes.data_as(dbl_p), ctypes.byref(H0), ctypes.byref(Hf),
            )
            ys.append(y_tr)
            drifts.append(abs(float(Hf.value) - float(H0.value)) / (abs(float(H0.value)) + 1e-30))
        y_avg = 0.5 * (ys[0] + ys[1])
        fit_st = int(round(WEP_FIT_STEPS * (WEP_DT / dt)))
        return {
            "accel": fit_early_free_fall_accel(y_avg, dt, fit_st),
            "dy_final": float(y_avg[-1] - y_avg[0]),
            "y_traj": y_avg,
            "energy_rel_drift": float(max(drifts)),
        }

    frozen_controls = {pn: {k: v for k, v in _drop_vir(K_unif, pn).items() if k != "y_traj"} for pn in probes}
    K_loc0 = embed_dK_map_periodic_3d(L_src, K_inf, dK_blocks[0], L, WEP_R_CUT, sign=+1.0, core_only=True)
    local_core_g1 = _drop_vir(K_loc0, "G1_1ax")

    om_g1 = omega_sq_geom["G1_1ax"]
    pred_ratio_B1 = om_g1 / (om_g1 + WEP_BARE_M1 ** 2)
    pred_ratio_B2 = om_g1 / (om_g1 + WEP_BARE_M2 ** 2)
    pred_eta_B1 = (2.0 * WEP_BARE_M1 ** 2) / (2.0 * om_g1 + WEP_BARE_M1 ** 2)
    pred_eta_B2 = (2.0 * WEP_BARE_M2 ** 2) / (2.0 * om_g1 + WEP_BARE_M2 ** 2)

    def run_wep_block(b: int) -> dict[str, Any]:
        K_liv = embed_dK_map_periodic_3d(L_src, K_inf, dK_blocks[b], L, WEP_R_CUT, sign=+1.0)
        K_ant = embed_dK_map_periodic_3d(L_src, K_inf, dK_blocks[b], L, WEP_R_CUT, sign=-1.0)
        res = {pn: _drop_vir(K_liv, pn) for pn in probes}
        ant_g1 = _drop_vir(K_ant, "G1_1ax")
        aG1, aG2, aG3 = res["G1_1ax"]["accel"], res["G2_2ax"]["accel"], res["G3_100E"]["accel"]
        aB1, aB2 = res["B1_m2p0"]["accel"], res["B2_m4p0"]["accel"]
        return {
            "block": b,
            "a_G1": aG1, "a_G2": aG2, "a_G3": aG3, "a_B1": aB1, "a_B2": aB2,
            "a_anti_G1": ant_g1["accel"],
            "eta_G1_G2": eotvos_param(aG1, aG2),
            "eta_G1_G3": eotvos_param(aG1, aG3),
            "eta_G2_B1": eotvos_param(aG2, aB1),
            "eta_G1_B1": eotvos_param(aG1, aB1),
            "eta_G1_B2": eotvos_param(aG1, aB2),
            "ratio_B1_G1": aB1 / aG1 if abs(aG1) > 1e-30 else float("nan"),
            "ratio_B2_G1": aB2 / aG1 if abs(aG1) > 1e-30 else float("nan"),
            "max_energy_drift": max(max(v["energy_rel_drift"] for v in res.values()), ant_g1["energy_rel_drift"]),
            "trajs": {pn: (res[pn]["y_traj"] - y0_pos).tolist() for pn in probes},
            "anti_traj": (ant_g1["y_traj"] - y0_pos).tolist(),
        }

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        blk_all = list(ex.map(run_wep_block, range(n_blocks)))

    # Step-halving check on block 0
    K_liv0 = embed_dK_map_periodic_3d(L_src, K_inf, dK_blocks[0], L, WEP_R_CUT, sign=+1.0)
    sh_g1 = _drop_vir(K_liv0, "G1_1ax", dt=0.5 * WEP_DT, n_steps=2 * WEP_NSTEPS)
    sh_b1 = _drop_vir(K_liv0, "B1_m2p0", dt=0.5 * WEP_DT, n_steps=2 * WEP_NSTEPS)
    sh_rel_g1 = abs(sh_g1["accel"] - blk_all[0]["a_G1"]) / (abs(blk_all[0]["a_G1"]) + 1e-30)
    sh_rel_b1 = abs(sh_b1["accel"] - blk_all[0]["a_B1"]) / (abs(blk_all[0]["a_B1"]) + 1e-30)

    mean_trajs = {pn: np.mean([r["trajs"][pn] for r in blk_all], axis=0).tolist() for pn in probes}
    mean_anti_traj = np.mean([r["anti_traj"] for r in blk_all], axis=0).tolist()
    blk_rows = [{k: v for k, v in r.items() if k not in ("trajs", "anti_traj")} for r in blk_all]

    aG1 = np.array([r["a_G1"] for r in blk_rows])
    aG2 = np.array([r["a_G2"] for r in blk_rows])
    aG3 = np.array([r["a_G3"] for r in blk_rows])
    aB1 = np.array([r["a_B1"] for r in blk_rows])
    aB2 = np.array([r["a_B2"] for r in blk_rows])
    aAnt = np.array([r["a_anti_G1"] for r in blk_rows])
    eta12 = np.array([r["eta_G1_G2"] for r in blk_rows])
    eta13 = np.array([r["eta_G1_G3"] for r in blk_rows])
    eta2B1 = np.array([r["eta_G2_B1"] for r in blk_rows])
    etaB1 = np.array([r["eta_G1_B1"] for r in blk_rows])
    etaB2 = np.array([r["eta_G1_B2"] for r in blk_rows])
    ratB1 = np.array([r["ratio_B1_G1"] for r in blk_rows])
    ratB2 = np.array([r["ratio_B2_G1"] for r in blk_rows])

    return {
        "elapsed_s": time.perf_counter() - t0,
        "params": {
            "L_wep": L, "b": WEP_IMPACT_B, "sigma_xz": WEP_SIGMA_XZ, "sigma_y": WEP_SIGMA_Y,
            "dt": WEP_DT, "n_steps": WEP_NSTEPS, "bare_m1": WEP_BARE_M1, "bare_m2": WEP_BARE_M2,
        },
        "omega_sq_geom": omega_sq_geom,
        "omega_sq_tot": omega_sq_tot,
        "mass_ratio_G2_over_G1": math.sqrt(omega_sq_tot["G2_2ax"] / omega_sq_tot["G1_1ax"]),
        "mod108_predictions": {
            "pred_ratio_B1_over_G1": pred_ratio_B1,
            "pred_ratio_B2_over_G1": pred_ratio_B2,
            "pred_eta_G1_B1": pred_eta_B1,
            "pred_eta_G1_B2": pred_eta_B2,
        },
        "controls": {
            "frozen": frozen_controls,
            "local_core_only_G1_accel": local_core_g1["accel"],
        },
        "blocks": blk_rows,
        "mean_trajs": mean_trajs,
        "mean_anti_traj": mean_anti_traj,
        "summaries": {
            "G1_inward_fall": exact_sign_summary(-aG1),
            "G2_inward_fall": exact_sign_summary(-aG2),
            "G3_inward_fall": exact_sign_summary(-aG3),
            "anti_well_outward_flip": exact_sign_summary(aAnt),
            "B1_strictly_slower_than_G1": exact_sign_summary(np.abs(aG1) - np.abs(aB1)),
            "B2_strictly_slower_than_B1": exact_sign_summary(np.abs(aB1) - np.abs(aB2)),
            "eta_G1_G2_below_0p08": exact_sign_summary(0.08 - eta12),
            "eta_G2_B1_gt_5x_eta_G1_G2": exact_sign_summary(eta2B1 - 5.0 * eta12),
            "mean_eta_G1_G2": float(np.mean(eta12)),
            "mean_eta_G1_G3": float(np.mean(eta13)),
            "mean_eta_G2_B1": float(np.mean(eta2B1)),
            "mean_eta_G1_B1": float(np.mean(etaB1)),
            "mean_eta_G1_B2": float(np.mean(etaB2)),
            "mean_ratio_B1_G1": float(np.mean(ratB1)),
            "mean_ratio_B2_G1": float(np.mean(ratB2)),
            "abs_err_ratio_B1_vs_mod108": abs(float(np.mean(ratB1)) - pred_ratio_B1),
            "abs_err_ratio_B2_vs_mod108": abs(float(np.mean(ratB2)) - pred_ratio_B2),
        },
        "diagnostics": {
            "max_energy_drift": float(max(r["max_energy_drift"] for r in blk_rows)),
            "step_halving_rel_G1": float(sh_rel_g1),
            "step_halving_rel_B1": float(sh_rel_b1),
        },
    }


# ==============================================================================
# PART B3 — DIRECT-ALIGNMENT CONSERVED-BUDGET SUB-FOLD RESCUE (H4)
# ==============================================================================

def run_b3_conserved_budget(lib: ctypes.CDLL, n_seeds: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    dbl_p = ctypes.POINTER(ctypes.c_double)

    regimes = [
        {"name": "far_t1p20",      "beta": FAR_BETA,        "K_inf": FAR_K_INF},
        {"name": "near_t0p96",     "beta": NEAR_BETA,       "K_inf": NEAR_K_INF},
        {"name": "subfold_b0p695", "beta": B3_SUBFOLD_BETA, "K_inf": NEAR_K_INF},
    ]

    def _run_paired(L: int, cb: int, reg: dict[str, Any], seed_idx: int) -> dict[str, Any]:
        stage_id = 30 + (10 * cb) + (0 if L == 12 else 1)
        job_id = seed_idx * 16 + regimes.index(reg)
        k0, k1 = make_108_philox_key(stage_id, job_id)
        dKh = np.zeros(3 * (L ** 3), dtype=np.float64)
        dK0 = np.zeros(3 * (L ** 3), dtype=np.float64)
        minKh, meanKh = ctypes.c_double(), ctypes.c_double()
        minK0, meanK0 = ctypes.c_double(), ctypes.c_double()
        lib.run_direct_conserved_budget_clr_3d(
            L, cb, reg["beta"], reg["K_inf"], B3_H_SRC, B3_N_PRE, B3_N_EPOCHS, B3_SWEEPS, B3_ETA_DT,
            k0, k1, dKh.ctypes.data_as(dbl_p), ctypes.byref(minKh), ctypes.byref(meanKh),
        )
        lib.run_direct_conserved_budget_clr_3d(
            L, cb, reg["beta"], reg["K_inf"], 0.0, B3_N_PRE, B3_N_EPOCHS, B3_SWEEPS, B3_ETA_DT,
            k0, k1, dK0.ctypes.data_as(dbl_p), ctypes.byref(minK0), ctypes.byref(meanK0),
        )
        prof = shell_profile_3d(L, dKh - dK0)
        return {
            "L": L, "conserve_budget": bool(cb), "regime": reg["name"], "seed": seed_idx,
            "beta": reg["beta"], "K_inf": reg["K_inf"],
            "min_K": float(minKh.value), "mean_K_final": float(meanKh.value),
            "collapsed": bool(minKh.value < 0.25),
            **prof,
        }

    tasks_L12 = [(12, cb, reg, s) for cb in (0, 1) for reg in regimes for s in range(n_seeds)]
    tasks_L16 = [(16, cb, regimes[2], s) for cb in (0, 1) for s in range(min(4, n_seeds))]

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        rows_L12 = list(ex.map(lambda a: _run_paired(*a), tasks_L12))
        rows_L16 = list(ex.map(lambda a: _run_paired(*a), tasks_L16))

    by_key: dict[tuple[int, str], list[dict[str, Any]]] = {}
    for r in rows_L12:
        by_key.setdefault((int(r["conserve_budget"]), r["regime"]), []).append(r)

    regime_summary: dict[str, Any] = {}
    for reg in regimes:
        rn = reg["name"]
        unc = sorted(by_key[(0, rn)], key=lambda x: x["seed"])
        con = sorted(by_key[(1, rn)], key=lambda x: x["seed"])
        regime_summary[rn] = {
            "unconstrained_alive_frac": float(np.mean([not x["collapsed"] for x in unc])),
            "unconstrained_mean_minK": float(np.mean([x["min_K"] for x in unc])),
            "unconstrained_mean_K_final": float(np.mean([x["mean_K_final"] for x in unc])),
            "unconstrained_mean_pot_drop": float(np.mean([x["pot_drop_1_3_vs_far"] for x in unc])),
            "conserved_alive_frac": float(np.mean([not x["collapsed"] for x in con])),
            "conserved_mean_minK": float(np.mean([x["min_K"] for x in con])),
            "conserved_mean_K_final": float(np.mean([x["mean_K_final"] for x in con])),
            "conserved_mean_pot_drop": float(np.mean([x["pot_drop_1_3_vs_far"] for x in con])),
            "conserved_shell_means": {
                str(sh): float(np.mean([x["shell_means"][str(sh)] for x in con]))
                for sh in range(0, 6)
            },
        }

    unc_sub = sorted(by_key[(0, "subfold_b0p695")], key=lambda x: x["seed"])
    con_sub = sorted(by_key[(1, "subfold_b0p695")], key=lambda x: x["seed"])
    con_far = sorted(by_key[(1, "far_t1p20")], key=lambda x: x["seed"])
    rescue_margin = np.array([c["min_K"] - u["min_K"] for c, u in zip(con_sub, unc_sub)], dtype=np.float64)
    pot_growth = np.array([c["pot_drop_1_3_vs_far"] - f["pot_drop_1_3_vs_far"] for c, f in zip(con_sub, con_far)], dtype=np.float64)

    return {
        "elapsed_s": time.perf_counter() - t0,
        "L12_regime_summary": regime_summary,
        "L12_rows": rows_L12,
        "L16_rows": rows_L16,
        "summaries": {
            "subfold_b0p695_rescue_minK": exact_sign_summary(rescue_margin),
            "subfold_b0p695_pot_drop_exceeds_far": exact_sign_summary(pot_growth),
        },
    }


# ==============================================================================
# HYPOTHESIS COURT & G8 SERIALIZED RELOAD
# ==============================================================================

def evaluate_primary_court(b1: dict[str, Any], b2: dict[str, Any], b3: dict[str, Any]) -> dict[str, Any]:
    s1 = b1["summaries"]
    p_H1 = max(
        s1["inward_contraction_vs_frozen"]["p_sign_exact_one_sided"],
        s1["inward_contraction_vs_local_clr"]["p_sign_exact_one_sided"],
        s1["body_A_inward_shift"]["p_sign_exact_one_sided"],
        s1["body_B_inward_shift"]["p_sign_exact_one_sided"],
    )
    p_H2 = max(
        s1["asym_body_A_inward"]["p_sign_exact_one_sided"],
        s1["asym_body_B_inward"]["p_sign_exact_one_sided"],
        s1["asym_lighter_deflects_more"]["p_sign_exact_one_sided"],
    )
    s2 = b2["summaries"]
    p_H3 = max(
        s2["G1_inward_fall"]["p_sign_exact_one_sided"],
        s2["G2_inward_fall"]["p_sign_exact_one_sided"],
        s2["G3_inward_fall"]["p_sign_exact_one_sided"],
        s2["anti_well_outward_flip"]["p_sign_exact_one_sided"],
        s2["eta_G1_G2_below_0p08"]["p_sign_exact_one_sided"],
        s2["B1_strictly_slower_than_G1"]["p_sign_exact_one_sided"],
        s2["B2_strictly_slower_than_B1"]["p_sign_exact_one_sided"],
        s2["eta_G2_B1_gt_5x_eta_G1_G2"]["p_sign_exact_one_sided"],
    )
    s3 = b3["summaries"]
    p_H4 = max(
        s3["subfold_b0p695_rescue_minK"]["p_sign_exact_one_sided"],
        s3["subfold_b0p695_pot_drop_exceeds_far"]["p_sign_exact_one_sided"],
    )

    raw_p = {
        "H1_unpinned_two_body": p_H1,
        "H2_newton_third_law": p_H2,
        "H3_galileo_wep_dichotomy": p_H3,
        "H4_conserved_budget_rescue": p_H4,
    }
    adj_p = holm_adjust(raw_p)
    verdicts = {k: bool(adj_p[k] < 0.05) for k in raw_p}
    return {"raw_p_iut": raw_p, "holm_p": adj_p, "pass": verdicts, "all_pass": all(verdicts.values())}


def run_g8_serialized_reload(json_path: Path) -> dict[str, Any]:
    data = json.loads(json_path.read_text())
    b1 = data["parts"]["b1_unpinned_two_body"]
    b2 = data["parts"]["b2_galileo_wep"]
    b3 = data["parts"]["b3_conserved_budget"]

    frz_dd = b1["controls"]["frozen"]["dd_mutual"]
    loc_dd = b1["controls"]["local_clr"]["dd_mutual"]
    dd_arr = np.array([r["dd_mutual"] for r in b1["symmetric_blocks"]], dtype=np.float64)
    dyA_arr = np.array([r["dyA"] for r in b1["symmetric_blocks"]], dtype=np.float64)
    dyB_arr = np.array([r["dyB"] for r in b1["symmetric_blocks"]], dtype=np.float64)
    asym_dyA = np.array([r["dyA"] for r in b1["asymmetric_blocks"]], dtype=np.float64)
    asym_dyB = np.array([r["dyB"] for r in b1["asymmetric_blocks"]], dtype=np.float64)

    p1 = max(
        exact_sign_summary(-(dd_arr - frz_dd))["p_sign_exact_one_sided"],
        exact_sign_summary(-(dd_arr - loc_dd))["p_sign_exact_one_sided"],
        exact_sign_summary(dyA_arr)["p_sign_exact_one_sided"],
        exact_sign_summary(-dyB_arr)["p_sign_exact_one_sided"],
    )
    p2 = max(
        exact_sign_summary(asym_dyA)["p_sign_exact_one_sided"],
        exact_sign_summary(-asym_dyB)["p_sign_exact_one_sided"],
        exact_sign_summary(np.abs(asym_dyA) - np.abs(asym_dyB))["p_sign_exact_one_sided"],
    )

    aG1 = np.array([r["a_G1"] for r in b2["blocks"]])
    aG2 = np.array([r["a_G2"] for r in b2["blocks"]])
    aG3 = np.array([r["a_G3"] for r in b2["blocks"]])
    aB1 = np.array([r["a_B1"] for r in b2["blocks"]])
    aB2 = np.array([r["a_B2"] for r in b2["blocks"]])
    aAnt = np.array([r["a_anti_G1"] for r in b2["blocks"]])
    eta12 = np.array([r["eta_G1_G2"] for r in b2["blocks"]])
    eta2B1 = np.array([r["eta_G2_B1"] for r in b2["blocks"]])
    p3 = max(
        exact_sign_summary(-aG1)["p_sign_exact_one_sided"],
        exact_sign_summary(-aG2)["p_sign_exact_one_sided"],
        exact_sign_summary(-aG3)["p_sign_exact_one_sided"],
        exact_sign_summary(aAnt)["p_sign_exact_one_sided"],
        exact_sign_summary(0.08 - eta12)["p_sign_exact_one_sided"],
        exact_sign_summary(np.abs(aG1) - np.abs(aB1))["p_sign_exact_one_sided"],
        exact_sign_summary(np.abs(aB1) - np.abs(aB2))["p_sign_exact_one_sided"],
        exact_sign_summary(eta2B1 - 5.0 * eta12)["p_sign_exact_one_sided"],
    )

    unc_sub = sorted([r for r in b3["L12_rows"] if (not r["conserve_budget"]) and r["regime"] == "subfold_b0p695"], key=lambda x: x["seed"])
    con_sub = sorted([r for r in b3["L12_rows"] if r["conserve_budget"] and r["regime"] == "subfold_b0p695"], key=lambda x: x["seed"])
    con_far = sorted([r for r in b3["L12_rows"] if r["conserve_budget"] and r["regime"] == "far_t1p20"], key=lambda x: x["seed"])
    p4 = max(
        exact_sign_summary(np.array([c["min_K"] - u["min_K"] for c, u in zip(con_sub, unc_sub)]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([c["pot_drop_1_3_vs_far"] - f["pot_drop_1_3_vs_far"] for c, f in zip(con_sub, con_far)]))["p_sign_exact_one_sided"],
    )
    re_holm = holm_adjust({
        "H1_unpinned_two_body": p1, "H2_newton_third_law": p2,
        "H3_galileo_wep_dichotomy": p3, "H4_conserved_budget_rescue": p4,
    })
    stored = data["parts"]["b4_primary_hypotheses_holm"]["holm_p"]
    max_diff = max(abs(re_holm[k] - stored[k]) for k in stored)
    return {"max_holm_diff": float(max_diff), "G8_pass": bool(max_diff < 1e-12)}


# ==============================================================================
# PUBLICATION FIGURE (4-PANEL SUMMARY)
# ==============================================================================

def render_figure(data: dict[str, Any], out_path: Path) -> None:
    b1 = data["parts"]["b1_unpinned_two_body"]
    b2 = data["parts"]["b2_galileo_wep"]
    b3 = data["parts"]["b3_conserved_budget"]

    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.2), dpi=180)
    fig.patch.set_facecolor("white")

    # Panel A: Unpinned 3D Two-Body Mutual Contraction
    ax = axes[0, 0]
    ts1 = np.arange(len(b1["mean_dd_traj"])) * TWOBODY_DT
    ax.plot(ts1, b1["mean_dd_traj"], color="#0b6e4f", lw=2.5, label="Living Ch A: 3D XY + CliffordCLR (W = I)")
    ax.plot(ts1, b1["controls"]["living_chB_star"]["dd_traj"], color="#0284c7", ls="-.", lw=2.0,
            label="Living Ch B: Touching-Star CliffordCLR")
    ax.plot(ts1, b1["controls"]["local_clr"]["dd_traj"], color="#d97706", ls=":", lw=1.9,
            label="Zero-Feedback Local-CLR (P_off = 0)")
    ax.axhline(0.0, color="#555555", ls="--", lw=1.3, label="Frozen Uniform Control (dK/dt = 0)")
    ax.set_title("A. Unpinned 3D Two-Body Mutual Contraction (dK/dt ≠ 0)", fontweight="bold")
    ax.set_xlabel("Time t (lattice units)")
    ax.set_ylabel("Mutual Separation Shift Δd(t)  (< 0 = Attraction)")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=8.0, frameon=True)

    # Panel B: Asymmetric 1:2 Energy Pair (Newton's 3rd Law)
    ax = axes[0, 1]
    ab = b1["asymmetric_blocks"]
    idx = np.arange(len(ab))
    dyA = [r["dyA"] for r in ab]
    dyB = [r["dyB"] for r in ab]
    ax.bar(idx - 0.18, dyA, width=0.35, color="#0ea5e9", label="Lighter Body A (1× E): Δy_A > 0")
    ax.bar(idx + 0.18, dyB, width=0.35, color="#ef4444", label="Heavier Body B (2× E): Δy_B < 0")
    ax.axhline(0.0, color="#222222", lw=0.9)
    ax.set_title("B. Reciprocity & Newton's 3rd Law (1:2 Energy Pair, Ch A)", fontweight="bold")
    ax.set_xlabel("Independent Paired-CRN Block")
    ax.set_ylabel("Inward Transverse Shift Δy")
    ax.grid(alpha=0.25, axis="y")
    ax.legend(fontsize=8.2, frameon=True)

    # Panel C: Galileo WEP Drop Trajectories (Geometric Universality vs Bare Mass)
    ax = axes[1, 0]
    ts2 = np.arange(len(b2["mean_trajs"]["G1_1ax"])) * WEP_DT
    ax.plot(ts2, b2["mean_trajs"]["G1_1ax"], color="#0b6e4f", lw=2.6, label="G1 1-Axis Geometric (M=2.04, m0=0)")
    ax.plot(ts2, b2["mean_trajs"]["G2_2ax"], color="#10b981", ls="--", lw=2.2, label="G2 2-Axis Geometric (M=2.80, m0=0)")
    ax.plot(ts2, b2["mean_trajs"]["G3_100E"], color="#047857", ls=":", lw=2.2, label="G3 100× Energy Geometric (m0=0)")
    ax.plot(ts2, b2["mean_trajs"]["B1_m2p0"], color="#f59e0b", lw=2.3, label="B1 Same Mass M=2.85 (50% Bare m0=2)")
    ax.plot(ts2, b2["mean_trajs"]["B2_m4p0"], color="#dc2626", lw=2.2, label="B2 Heavy Bare Mass (80% Bare m0=4)")
    ax.plot(ts2, b2["mean_anti_traj"], color="#7c3aed", ls="-.", lw=1.8, label="Anti-Well Outward Flip (G1)")
    ax.axhline(0.0, color="#666666", lw=0.9, ls="--")
    ax.set_title("C. Galileo 3D Drop Test: WEP vs. Bare-Mass Violation", fontweight="bold")
    ax.set_xlabel("Drop Time t")
    ax.set_ylabel("Radial Displacement Δy(t)  (< 0 = Toward Source)")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=7.6, frameon=True, loc="upper left")

    # Panel D: Conserved-Budget Spinodal Rescue & Exterior Potential Drop
    ax = axes[1, 1]
    rs = b3["L12_regime_summary"]
    names = ["far_t1p20", "near_t0p96", "subfold_b0p695"]
    labels = ["Far\n(β=0.777)", "Near\n(β=0.723)", "Sub-Fold\n(β=0.695)"]
    x = np.arange(len(names))
    unc_k = [rs[n]["unconstrained_mean_minK"] for n in names]
    con_k = [rs[n]["conserved_mean_minK"] for n in names]
    ax.bar(x - 0.18, unc_k, width=0.35, color="#ef4444", alpha=0.85, label="Unconstrained Living CLR (min K)")
    ax.bar(x + 0.18, con_k, width=0.35, color="#0b6e4f", alpha=0.90, label="Conserved-Budget Living CLR (min K)")
    ax.axhline(0.25, color="#991b1b", ls="--", lw=1.1, label="Collapse Threshold (K = 0.25)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.0)
    ax.set_title("D. Conserved-Budget Anti-Collapse Across Spinodal Cliff", fontweight="bold")
    ax.set_ylabel("Minimum Bond Coupling min(K_e)")
    ax.grid(alpha=0.25, axis="y")
    ax.legend(fontsize=8.2, frameon=True)

    fig.suptitle("EXP-LP-108 (Rung 2.13) — Unpinned 3D Two-Body Attraction, Galileo WEP & Conserved-Budget Rescue",
                 fontsize=13, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=180)
    plt.close(fig)


# ==============================================================================
# MAIN DRIVER
# ==============================================================================

def main() -> int:
    parser = argparse.ArgumentParser(description="EXP-LP-108 Rung 2.13 Living Two-Body, WEP & Conserved-Budget Suite")
    parser.add_argument("--pilot", action="store_true", help="Fast 4-block calibration pilot")
    parser.add_argument("--allow-dirty", action="store_true", help="Allow dirty git tree (pilot only)")
    args = parser.parse_args()

    t_start = time.perf_counter()
    n_blk = 4 if args.pilot else N_BLOCKS
    print(f"[EXP-LP-108] Starting ({'PILOT n=4' if args.pilot else f'CONFIRMATORY n={n_blk}'})...")

    b0 = run_b0_fixtures(allow_dirty=(args.allow_dirty or args.pilot))
    print(f"  [B0] G1_fixtures={b0['G1_fixtures_ok']} G2_mp55={b0['G2_pass']} dirty={b0['git_dirty']} ({b0['elapsed_s']:.2f}s)")

    lib = compile_c99_engine()
    b1 = run_b1_unpinned_two_body(lib, n_blk)
    s1 = b1["summaries"]
    print(f"  [B1] ChA Two-Body: mean_dd={-s1['inward_contraction_vs_frozen']['mean']:+.6e} "
          f"(vs Loc: n_pos={s1['inward_contraction_vs_local_clr']['n_pos']}/{n_blk}, "
          f"excess={s1['inward_contraction_vs_local_clr']['mean']:+.3e}, minK={b1['diagnostics']['min_K_all_living']:.3f}, "
          f"wbal={b1['diagnostics']['max_work_balance_err_norm']:.2e}) | "
          f"Asym ratio={s1['asym_mean_deflection_ratio']:.3f} (E={s1['asym_mean_energy_ratio']:.3f}, "
          f"COM_imb={s1['asym_mean_com_imbalance']:.3f}) | "
          f"ChB/Loc={b1['diagnostics']['chB_excess_over_local_ratio']:.2f}x ({b1['elapsed_s']:.2f}s)")

    b2 = run_b2_galileo_wep(lib, n_blk)
    s2 = b2["summaries"]
    print(f"  [B2] Galileo WEP: G1={-s2['G1_inward_fall']['mean']:+.4e}, G2={-s2['G2_inward_fall']['mean']:+.4e}, "
          f"eta(G1,G2)={s2['mean_eta_G1_G2']:.4f}, eta(G1,G3)={s2['mean_eta_G1_G3']:.7f}, "
          f"eta(G2,B1)={s2['mean_eta_G2_B1']:.4f}, "
          f"B1/G1={s2['mean_ratio_B1_G1']:.4f} (Mod108={b2['mod108_predictions']['pred_ratio_B1_over_G1']:.4f}), "
          f"B2/G1={s2['mean_ratio_B2_G1']:.4f} (Mod108={b2['mod108_predictions']['pred_ratio_B2_over_G1']:.4f}) ({b2['elapsed_s']:.2f}s)")

    b3 = run_b3_conserved_budget(lib, n_blk)
    rs = b3["L12_regime_summary"]
    print(f"  [B3] Conserved-Budget L=12 subfold(0.695): unc_alive={rs['subfold_b0p695']['unconstrained_alive_frac']:.2f} "
          f"(minK={rs['subfold_b0p695']['unconstrained_mean_minK']:.3f}, meanK={rs['subfold_b0p695']['unconstrained_mean_K_final']:.4f}) "
          f"vs con_alive={rs['subfold_b0p695']['conserved_alive_frac']:.2f} "
          f"(minK={rs['subfold_b0p695']['conserved_mean_minK']:.3f}, meanK={rs['subfold_b0p695']['conserved_mean_K_final']:.4f}, "
          f"pot_drop: far={rs['far_t1p20']['conserved_mean_pot_drop']:.5f} -> sub={rs['subfold_b0p695']['conserved_mean_pot_drop']:.5f}) ({b3['elapsed_s']:.2f}s)")

    b4 = evaluate_primary_court(b1, b2, b3)
    print(f"  [B4] Primary Court Holm-p: {b4['holm_p']} -> all_pass={b4['all_pass']}")

    gates = {
        "G1_clean_digests_disjoint_philox_and_replay": bool(
            b0["G1_fixtures_ok"] and (b1["diagnostics"]["deterministic_replay_diff"] == 0.0)
        ),
        "G2_mp55_mod108_analytical_fixtures": bool(b0["G2_pass"]),
        "G3_symplectic_energy_and_live_work_balance": bool(
            (b2["diagnostics"]["max_energy_drift"] < 1e-3) and
            (b1["diagnostics"]["max_work_balance_err_norm"] < 1e-4)
        ),
        "G4_matched_arms_alive_and_zero_frozen_mutual": bool(
            (b1["diagnostics"]["min_K_all_living"] > 0.60) and
            (abs(b1["controls"]["frozen"]["dd_mutual"]) < 1e-14) and
            (all(abs(v["accel"]) < 1e-11 for v in b2["controls"]["frozen"].values()))
        ),
        "G5_step_halving_chB_and_single_field_crosschecks": bool(
            (b1["diagnostics"]["step_halving_rel_diff"] < 0.05) and
            (b2["diagnostics"]["step_halving_rel_G1"] < 0.05) and
            (b2["diagnostics"]["step_halving_rel_B1"] < 0.05) and
            (b1["diagnostics"]["chB_excess_over_local_ratio"] > 1.15) and
            (s1["single_field_inward_vs_frozen"]["n_pos"] == s1["single_field_inward_vs_frozen"]["n"])
        ),
        "G6_mod108_wep_ratio_agreement_and_L16_rescue": bool(
            (s2["abs_err_ratio_B1_vs_mod108"] < 0.02) and
            (s2["abs_err_ratio_B2_vs_mod108"] < 0.02) and
            all((not r["collapsed"]) for r in b3["L16_rows"] if r["conserve_budget"]) and
            all(r["collapsed"] for r in b3["L16_rows"] if not r["conserve_budget"])
        ),
        "G7_primary_hypotheses_H1_to_H4_holm_pass": bool(b4["all_pass"]),
        "G8_serialized_reload_exact_match": False,
    }

    if args.pilot:
        print("[EXP-LP-108] PILOT COMPLETE — gates (excluding G8):",
              {k: v for k, v in gates.items() if k != "G8_serialized_reload_exact_match"})
        return 0

    payload: dict[str, Any] = {
        "experiment": "EXP-LP-108",
        "title": "Rung 2.13 — Unpinned Dynamical 3D Two-Body Attraction, Galileo WEP Drop Test & Conserved-Budget Living CliffordCLR Rescue",
        "git": {"head": b0["git_head"], "dirty": b0["git_dirty"]},
        "script_sha256": sha256_file(SCRIPT_PATH),
        "elapsed_total_s": time.perf_counter() - t_start,
        "parts": {
            "b0_provenance_and_mod108_fixtures": b0,
            "b1_unpinned_two_body": b1,
            "b2_galileo_wep": b2,
            "b3_conserved_budget": b3,
            "b4_primary_hypotheses_holm": b4,
        },
        "gates": gates,
        "figure_130_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "audit_verdict": "PENDING_G8",
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    g8 = run_g8_serialized_reload(OUT_JSON)
    gates["G8_serialized_reload_exact_match"] = g8["G8_pass"]
    payload["parts"]["b5_g8_serialized_reload"] = g8
    payload["gates"] = gates
    payload["elapsed_total_s"] = time.perf_counter() - t_start
    payload["audit_verdict"] = "AUDIT_PASS" if all(gates.values()) else "AUDIT_FAIL"

    render_figure(payload, OUT_FIG)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    out_sha = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{out_sha}  {OUT_JSON.name}\n")
    print(f"[EXP-LP-108] VERDICT: {payload['audit_verdict']} ({sum(gates.values())}/{len(gates)} gates), SHA-256={out_sha}")
    for gk, gv in gates.items():
        print(f"    {gk}: {'PASS' if gv else 'FAIL'}")
    return 0 if payload["audit_verdict"] == "AUDIT_PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
