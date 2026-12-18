#!/usr/bin/env python3
"""
EXP-LP-108 (R2 Remediated) — Rung 2.13: Unpinned Dynamical 3D Two-Body Attraction,
Live Continuing-CLR Galileo WEP Drop Test & Conserved-Budget Sub-Fold Anti-Collapse Rescue.

Companion to Lean 4 Module 108:
  `Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean`

Zero neural networks. Zero hand-coded gravitational potentials. Zero fitted-Yukawa fills.
All living dynamics descend directly from `CliffordMotherPrimitive` (d = 1 U(1)) and
alignment-coupled `CliffordCLR`:
    dK_e / dt = eta * [ c_e * R_U1(K_e) - K_e / 3 ],   r = 6 (3D cubic lattice).

Scientific Scope Note:
  - Part B1 audits unpinned dynamical 3D two-body attraction on a live `dK/dt != 0` lattice
    using the exact work-separated Hamiltonian Poynting energy-current transport
    `Delta_y_J = (1/E_0) * int_0^T dt sum_s J_{s,y}(t)` (with exact discrete continuity
    decomposition `Delta(y_H H) = J + W_mom` proving why raw H-centroid carries the `dK/dt`
    work offset), benchmarked against Frozen, Raw Local-CLR, Matched Diagonal-Susceptibility
    Local-CLR (`chi_diag = beta * var_single` from locked EXP-LP-107A), AND Strongest-Possible
    Uniform-Gain Local-CLR (`chi_unif = beta * cp_mean` collapsed onto `P_off = 0`).
  - Part B1 (H2) audits approximate Poynting momentum-exchange reciprocity (`P_A`, `P_B`) and
    explicitly records the dynamical medium-momentum residual `P_med = -(P_A + P_B)`.
  - Part B2 audits Galileo 3D WEP universality vs. bare-mass Eotvos violation PRIMARILY on a
    live continuing-CLR 3D XY + CliffordCLR lattice (`B2b`, `dK/dt != 0` throughout every drop,
    with active central source `h_src = 0.001` and probe back-reaction paired against CRN
    source-off living vacuum), corroborated by the stationary-bowl benchmark (`B2a`, exact
    centered summation with Frozen `< 1e-14`, Anti-Well flip, and exact frequency-matched
    `B1_matched` probe).
  - Part B3 audits finite-box conserved-budget (`sum_e dK_e/dt = 0`) anti-collapse rescue and
    exterior potential deepening across the living spinodal fold (`beta = 0.695 < beta_fold`)
    using matched CRN streams across arms at BOTH `L = 12` and `L = 16`. Continuum `1/r`
    radial scaling and localized acoustic/trapping horizons are explicitly reserved for
    Rung 2.14 (`EXP-LP-109`).

Preregistered Primary Hypotheses (16 independent blocks / paired-CRN seeds, exact one-sided
sign test + Intersection-Union Test + Holm-Bonferroni at alpha = 0.05; disjoint Philox
namespaces: `0x213B` confirmatory vs `0x213E` pilot, both disjoint from R1 `0x213A`,
`107A: 0x212C`, `107B: 0x212B`):
  - H1 (Unpinned Two-Body Living Poynting Transport Attraction — Channel A Pure Thermal W = I):
        On a live `L = 20` 3D XY + CliffordCLR lattice (`dK/dt != 0`, W = I), two unpinned
        cleanly separated Brillouin-edge cannonballs starting from uniform `K_inf` exhibit
        strict inward work-separated Poynting energy-current transport (`dJ_A > 0`, `dJ_B < 0`,
        `dJ_mutual = dJ_A - dJ_B > 0`), strictly exceeding Frozen (`0`), Raw Local-CLR, Matched
        Diagonal-Susceptibility Local-CLR (`chi_diag`), AND Uniform-Gain Local-CLR (`chi_unif`,
        `P_off = 0`), with flat-metric centroid also strictly exceeding Uniform-Gain Local-CLR.
  - H2 (Approximate Poynting Momentum-Exchange Reciprocity & Lighter-Body Deflection Hierarchy):
        For an asymmetric-energy unpinned pair (`E_B = 2 E_A`) under Channel A living CLR, BOTH
        bodies' integrated Poynting impulses exceed the matched asymmetric Uniform-Gain Local-CLR
        control (`P_A > P_A_LocU`, `-P_B > -P_B_LocU`), the lighter body deflects strictly
        farther per unit energy (`|dJ_A| > |dJ_B|`), AND per-block fractional impulse imbalance
        satisfies `|P_A + P_B| / (|P_A| + |P_B|) < 0.50` (with ensemble-mean impulse balance
        `< 0.15` checked in G5 and explicit medium-momentum residual `P_med = -(P_A + P_B)`).
  - H3 (Live Continuing-CLR Galileo WEP Universality vs. Frequency-Matched Bare-Mass Violation):
        On the 16 locked `EXP-LP-107A` `L = 24` near bowls with continuing live 3D XY + CLR
        updates (`dK/dt != 0`) paired against CRN source-off living vacuum (`B2b`), purely
        geometric quadrature-virialized Brillouin cannonballs (`G1_1ax`, `G2_2ax`, `G3_100E`)
        fall inward via exact Poynting transport with small finite-envelope Eotvos discrepancy
        (`eta(G1, G2) < 0.08`, `eta(G1, G3) < 1e-4`), whereas exact frequency-matched bare-mass
        probe `B1_matched` (`omega_tot == omega_G2`) and heavy bare-mass `B2_m4p0` fall strictly
        slower (`|a_G1| > |a_Bm| > |a_B2|`, `eta(G2, Bm) > 5 * eta(G1, G2)`), matching Module
        108's analytic curve `Omega_geom^2 / (Omega_geom^2 + m0^2)` within 2%, corroborated by
        B2a Anti-Well outward flip (`16/16`) and exact `< 1e-14` Frozen zero.
  - H4 (Conserved-Budget Anti-Collapse Rescue & Potential Deepening Beyond Unconstrained &
        Conserved Far Regimes):
        Using true direct microscopic thermal alignment `c_e = <cos(dtheta_e)> - src_e` (zero
        `c_inf` pinning) and matched CRN streams across arms at `beta = 0.695 < beta_fold`,
        unconstrained living CLR collapses globally (`min_K -> 0`, `mean_K -> 0`), whereas
        zero-parameter global budget conservation (`sum_e dK_e/dt = 0`) keeps the 3D lattice
        100% alive (`min_K > 0.60`, `mean_K == K_inf`) AND deepens the antipode-referenced
        exterior potential drop `pot_drop(1-3 vs far)` strictly beyond BOTH unconstrained `far`
        AND conserved `far` (`L = 12` primary `n = 16`; `L = 16` corroboration `n = 4`).

Preregistered Gates G1-G8:
  - G1: Clean git tree (confirmatory), locked Mod 108 + 107A JSON/NPZ sidecar verification,
        disjoint Philox namespace (`0x213B` confirmatory / `0x213E` pilot), deterministic replay
        exact match (`0.0`).
  - G2: 55-digit mpmath verification of ALL FOUR Module 108 analytical fixtures (M-matrix
        binding, WEP beta & exact Eotvos `2 m0^2 / (2 mu^2 K + m0^2)`, 3-shell Laplacian L_3
        massless deepening, AND 3-shell core-clamped exterior barrier `[1, 15/31, 9/31]`) to
        `< 1e-45`.
  - G3: Symplectic energy conservation (`|dH/H| < 1e-3`) on stationary Galileo drops (`B2a`),
        exact discrete work balance (`|((Hf - H0) - W) - dH_frozen| / H0 < 1e-4`) AND discrete
        Hamiltonian continuity decomposition (`|Delta(y_H H) - (J + W_mom)| / (|J| + |W_mom|) < 0.05`)
        on live `dK/dt != 0` two-body runs (`B1`).
  - G4: Complete matched arms across all 16 blocks, all primary living runs smoothly alive
        (`min_K > 0.60` in B1, B2b, and conserved B3), exact zero Frozen mutual deflection AND
        exact zero centered Frozen Galileo acceleration (`< 1e-14` strictly enforced).
  - G5: Step-halving (`dt/2`) convergence (`< 5%` on B1 Poynting & B2a/B2b WEP), deterministic
        Channel B touching-star attraction exceeding Raw Local-CLR plus monotone weak-field 1:2
        reciprocity convergence (`p_imb < 0.05` at `amp = 0.03`), Channel A ensemble-mean 1:2
        Poynting impulse balance (`< 0.15`), and orthogonal-parity single-field U(1) confirmation
        vs BOTH Frozen AND Uniform-Gain Local-CLR.
  - G6: Quantitative agreement (`< 0.02`) between empirical bare-mass ratios (`Bm/G1`, `B2/G1`)
        and Module 108's analytical prediction on BOTH live continuing-CLR (`B2b`) AND stationary
        (`B2a`) drops, plus `L = 16` sub-fold conserved-budget survival rescue (`4/4` vs `0/4`)
        AND `L = 16` potential drop exceeding unconstrained `far` (`4/4`).
  - G7: Complete H1-H4 exact sign / IUT / Holm-Bonferroni family (all `p_Holm < 0.05`).
  - G8: Independent serialized reload recomputation from saved raw per-block arrays (`< 1e-12`).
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

MOD108_LEAN = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean"
IN_107A_JSON = RESULTS_DIR / "exp_lp107a_results.json"
IN_107A_NPZ = RESULTS_DIR / "exp_lp107a_transfer_maps.npz"

OUT_JSON = RESULTS_DIR / "exp_lp108_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp108_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig130_exp_lp108_3d_living_two_body_wep_and_conserved_budget.png"

MAX_WORKERS = 8

# Strictly disjoint Philox namespaces (107A=0x212C, 107B=0x212B, 108-R1=0x213A, 108-R2=0x213B, pilot=0x213E)
PHILOX_108_CONFIRMATORY_NS = 0x213B
PHILOX_108_PILOT_NS = 0x213E
ACTIVE_PHILOX_NS = PHILOX_108_CONFIRMATORY_NS

# Preregistered primary parameters — Part B1 (Unpinned 3D Two-Body Cannonballs)
N_BLOCKS = 16
L_TWOBODY = 20
TWOBODY_AMP = 0.135
TWOBODY_SIGMA_XZ = 1.20
TWOBODY_SIGMA_Y = 0.85
TWOBODY_SEP = 5.0
TWOBODY_DT = 0.015
TWOBODY_NSTEPS = 168       # T = 2.52 (clean separation: LocUnif ~ 16% of Living ChA, wbal < 6e-5, cont < 0.03)
TWOBODY_CLR_STRIDE = 3     # 56 live CLR epochs during free evolution
TWOBODY_SWEEPS_PER_CLR = 24
TWOBODY_ETA_DT = 0.85
ANTITHETIC_Y_BIT = 0x80000000  # Exact parity-preserving RNG mirror y_rng = (L - y) % L (unbiased!)

# Preregistered primary parameters — Part B2 (Galileo WEP Drop Test: B2a Stationary & B2b Live CLR)
L_WEP_STAT = 32
L_WEP_LIVE = 24
WEP_IMPACT_B = 3.0
WEP_SIGMA_XZ = 1.8
WEP_SIGMA_Y = 2.4
WEP_DT = 0.01
WEP_NSTEPS = 100           # T = 1.0
WEP_FIT_STEPS = 100
WEP_LIVE_CLR_STRIDE = 10   # 10 continuing live CLR epochs during free fall
WEP_LIVE_SWEEPS = 16
WEP_LIVE_ETA_DT = 0.30
WEP_LIVE_PRE_SWEEPS = 30
WEP_LIVE_H_SRC = 0.001
WEP_AMP_WEAK = 1e-4
WEP_AMP_STRONG = 1e-3
WEP_BARE_M1_REF = 2.0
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
    k0 = (ACTIVE_PHILOX_NS << 16) | (stage_id << 8)
    k1 = int(job_id)
    return k0, k1


def load_107a_operating_points() -> dict[str, float]:
    """Load exact locked EXP-LP-107A vacuum operating points & local thermal susceptibilities."""
    d = json.loads(IN_107A_JSON.read_text())
    by_l = d["parts"]["a1_uniform_3d_xy_living_fold_calibration"]["by_L"]["L8"]["operating_points"]
    op_near = by_l["near"]
    op_far = by_l["far"]
    near_beta = float(op_near["beta_eq"])
    return {
        "NEAR_BETA": near_beta,
        "NEAR_K_INF": float(op_near["K_eq"]),
        "NEAR_C_INF": float(op_near["c_mean"]),
        "NEAR_VAR_SINGLE": float(op_near["var_single"]),
        "NEAR_CP_MEAN": float(op_near["cp_mean"]),
        "CHI_DIAG": near_beta * float(op_near["var_single"]),
        "CHI_UNIF": near_beta * float(op_near["cp_mean"]),
        "FAR_BETA": float(op_far["beta_eq"]),
        "FAR_K_INF": float(op_far["K_eq"]),
        "FAR_C_INF": float(op_far["c_mean"]),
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
# COMPILED C99 3D LIVING TWO-BODY, LIVE/STATIONARY GALILEO WEP & CONSERVED-BUDGET ENGINE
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
                    philox4x32_10((uint32_t)((x * L + ((k1 & 0x80000000u) ? ((L - y) % L) : y)) * L + z),
                                  sweep_id, (uint32_t)par, 0u, k0, k1 & 0x7FFFFFFFu, rnd);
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
                    philox4x32_10((uint32_t)((x * L + ((k1 & 0x80000000u) ? ((L - y) % L) : y)) * L + z),
                                  sweep_id, (uint32_t)par, 0u, k0, k1 & 0x7FFFFFFFu, rnd);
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

/* Centered-summation exact Hamiltonian H and centroid y_com = y_ref + sum(dy * es) / sum(es).
   Centered summation removes O(1e-13) cancellation noise on symmetric frozen controls (< 1e-15). */
static double compute_energy_and_centroid_3d(int L, const double *th, const double *p,
                                             const double *K_norm, double m0_sq,
                                             double y_ref, int y_half_filter,
                                             int use_metric_weight,
                                             double *y_com_out, double *e_sub_out) {
    double H = 0.0;
    double w_sum = 0.0, wdy_sum = 0.0;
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
                    wdy_sum += dy * es;
                }
            }
        }
    }
    if (y_com_out) *y_com_out = y_ref + ((w_sum > 1e-30) ? (wdy_sum / w_sum) : 0.0);
    if (e_sub_out) *e_sub_out = w_sum;
    return H;
}

/* Exact work-separated discrete Hamiltonian Poynting energy current J_y during one KDK drift step:
     J_{s,y} = -0.5 * (p_s + p_{s+y}) * K_{s,y} * sin(th_{s+y, mid} - th_{s, mid})
   Exact periodic summation-by-parts continuity equation:
     d/dt sum_s (dy_s E_s) = sum_s J_{s,y} - L * J_{cut} + sum_b dy_b (dK_b/dt)(1 - cos dth_b),
   where J_{cut} is the flux across the single antipode branch cut where dy wraps from +L/2 to -L/2. */
static double poynting_flux_y_step(int L, const double *th_after_drift, const double *p_mid,
                                   const double *K_norm, double dt, int y_half_filter,
                                   double y_ref, double *cut_flux_out) {
    double hdt = 0.5 * dt;
    double flux = 0.0, cut_flux = 0.0;
    int halfL = L / 2;
    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            if (y_half_filter < 0 && y >= halfL) continue;
            if (y_half_filter > 0 && y <  halfL) continue;
            int yp = (y + 1 == L) ? 0 : y + 1;
            double dy0 = (double)y - y_ref; while (dy0 > 0.5 * L) dy0 -= L; while (dy0 <= -0.5 * L) dy0 += L;
            double dy1 = (double)yp - y_ref; while (dy1 > 0.5 * L) dy1 -= L; while (dy1 <= -0.5 * L) dy1 += L;
            int is_cut = ((dy1 - dy0) < -0.5 * (double)L);
            for (int z = 0; z < L; ++z) {
                int s = (x * L + y) * L + z;
                int syp = (x * L + yp) * L + z;
                double dth_mid = (th_after_drift[syp] - th_after_drift[s])
                               - hdt * (p_mid[syp] - p_mid[s]);
                double jf = -0.5 * dt * K_norm[3 * s + 1] * (p_mid[s] + p_mid[syp]) * sin(dth_mid);
                flux += jf;
                if (is_cut) cut_flux += jf;
            }
        }
    }
    if (cut_flux_out) *cut_flux_out = cut_flux;
    return flux;
}

/* ============================================================================
   1. UNPINNED 3D TWO-BODY LIVING ATTRACTION ENGINE (dK/dt != 0)
   mode = 0: Frozen uniform (K_e == K_inf)
   mode = 1: Local-CLR (P_off = 0) with parameterized on-bond local susceptibility `chi_loc`:
             chi_loc = 0        -> Raw Local-CLR
             chi_loc = CHI_DIAG -> Matched Diagonal-Susceptibility Local-CLR
             chi_loc = CHI_UNIF -> Strongest Possible Uniform-Gain Local-CLR
   mode = 2: Living Channel A (3D XY Thermal Bath + CliffordCLR, W = I, paired CRN)
   mode = 3: Living Channel B (Deterministic Touching-Star CliffordCLR, zero MC noise)
   ============================================================================ */
int run_unpinned_two_body_3d(int L, int mode, int single_field, double chi_loc,
                             const double *thA0, const double *pA0,
                             const double *thB0, const double *pB0,
                             double yA_ref, double yB_ref,
                             double beta, double K_inf, double c_inf,
                             double dt, int n_steps, int clr_stride,
                             int sweeps_per_clr, double eta_dt,
                             uint32_t k0, uint32_t k1,
                             double *yA_flat_traj, double *yB_flat_traj,
                             double *dJA_traj, double *dJB_traj,
                             double *out_stats) {
    /* out_stats[16]:
       0:HA0, 1:HB0, 2:H0_tot, 3:Hf_tot, 4:work_tot,
       5:PA_int, 6:PB_int, 7:dHmomA, 8:JA_plus_WA, 9:dHmomB, 10:JB_plus_WB,
       11:WA_mom, 12:WB_mom, 13:min_K, 14:max_dK, 15:rms_dK */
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
    for (int e = 0; e < Nb; ++e) { K_live[e] = K_inf; K_norm[e] = 1.0; }

    uint32_t sw = 0;
    if (mode == 2) {
        for (int i = 0; i < 60; ++i) {
            mc_sweep_coupled_3d(L, th_ref, th_pert, K_inf, K_live, beta, 2, k0, k1, sw++);
        }
    }

    compute_accel_periodic_3d(L, thA, K_norm, 0.0, acA);
    if (!single_field) compute_accel_periodic_3d(L, thB, K_norm, 0.0, acB);

    double yA0_f, yB0_f, yA0_H, yB0_H, EA0_sub, EB0_sub, HA0, HB0 = 0.0;
    if (single_field) {
        HA0 = compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, -1, 0, &yA0_f, &EA0_sub);
        compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yB_ref, +1, 0, &yB0_f, &EB0_sub);
        compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, -1, 1, &yA0_H, NULL);
        compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yB_ref, +1, 1, &yB0_H, NULL);
    } else {
        HA0 = compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, 0, 1, &yA0_H, &EA0_sub);
        HB0 = compute_energy_and_centroid_3d(L, thB, pB, K_norm, 0.0, yB_ref, 0, 1, &yB0_H, &EB0_sub);
        compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, 0, 0, &yA0_f, NULL);
        compute_energy_and_centroid_3d(L, thB, pB, K_norm, 0.0, yB_ref, 0, 0, &yB0_f, NULL);
    }
    double normA = (EA0_sub > 1e-30) ? EA0_sub : 1.0;
    double normB = (EB0_sub > 1e-30) ? EB0_sub : 1.0;

    yA_flat_traj[0] = yA0_f; yB_flat_traj[0] = yB0_f;
    dJA_traj[0] = 0.0; dJB_traj[0] = 0.0;

    double hdt = 0.5 * dt;
    double work_tot = 0.0, JA = 0.0, JB = 0.0, JA_cut = 0.0, JB_cut = 0.0, WA_mom = 0.0, WB_mom = 0.0;
    double min_K = K_inf, max_dK = 0.0, sum_sq_dK = 0.0;
    int n_clr = 0;

    for (int step = 0; step < n_steps; ++step) {
        /* 1. Complete constant-K symplectic Kick-Drift-Kick step (exact work-free wave transport) */
        for (int s = 0; s < Ns; ++s) { pA[s] += hdt * acA[s]; thA[s] += dt * pA[s]; }
        if (!single_field) {
            for (int s = 0; s < Ns; ++s) { pB[s] += hdt * acB[s]; thB[s] += dt * pB[s]; }
            double ca = 0.0, cb = 0.0;
            JA += poynting_flux_y_step(L, thA, pA, K_norm, dt, 0, yA_ref, &ca);
            JB += poynting_flux_y_step(L, thB, pB, K_norm, dt, 0, yB_ref, &cb);
            JA_cut += ca; JB_cut += cb;
        } else {
            JA += poynting_flux_y_step(L, thA, pA, K_norm, dt, -1, yA_ref, NULL);
            JB += poynting_flux_y_step(L, thA, pA, K_norm, dt, +1, yB_ref, NULL);
        }
        compute_accel_periodic_3d(L, thA, K_norm, 0.0, acA);
        for (int s = 0; s < Ns; ++s) pA[s] += hdt * acA[s];
        if (!single_field) {
            compute_accel_periodic_3d(L, thB, K_norm, 0.0, acB);
            for (int s = 0; s < Ns; ++s) pB[s] += hdt * acB[s];
        }

        /* 2. Live CliffordCLR coupling update between completed KDK steps (exact work & work-moment) */
        if (mode != 0 && ((step + 1) % clr_stride == 0)) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sxp = (xp * L + y) * L + z, syp = (x * L + yp) * L + z, szp = (x * L + y) * L + zp;
                        double wx = one_minus_cos(thA[sxp] - thA[s]);
                        double wy = one_minus_cos(thA[syp] - thA[s]);
                        double wz = one_minus_cos(thA[szp] - thA[s]);
                        if (!single_field) {
                            wx += one_minus_cos(thB[sxp] - thB[s]);
                            wy += one_minus_cos(thB[syp] - thB[s]);
                            wz += one_minus_cos(thB[szp] - thB[s]);
                        }
                        s_wave[3 * s + 0] = wx; s_wave[3 * s + 1] = wy; s_wave[3 * s + 2] = wz;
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
                                int sxp = (xp * L + y) * L + z, syp = (x * L + yp) * L + z, szp = (x * L + y) * L + zp;
                                dE_acc[3 * s + 0] += cos(th_pert[sxp] - th_pert[s]) - cos(th_ref[sxp] - th_ref[s]);
                                dE_acc[3 * s + 1] += cos(th_pert[syp] - th_pert[s]) - cos(th_ref[syp] - th_ref[s]);
                                dE_acc[3 * s + 2] += cos(th_pert[szp] - th_pert[s]) - cos(th_ref[szp] - th_ref[s]);
                            }
                        }
                    }
                }
            } else if (mode == 3) {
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
            }

            double inv_sw = 1.0 / (double)sweeps_per_clr;
            const double rho_star = 0.18;
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    double dyA = (double)y - yA_ref; while (dyA > 0.5 * L) dyA -= L; while (dyA <= -0.5 * L) dyA += L;
                    double dyAp = (double)yp - yA_ref; while (dyAp > 0.5 * L) dyAp -= L; while (dyAp <= -0.5 * L) dyAp += L;
                    double dyB = (double)y - yB_ref; while (dyB > 0.5 * L) dyB -= L; while (dyB <= -0.5 * L) dyB += L;
                    double dyBp = (double)yp - yB_ref; while (dyBp > 0.5 * L) dyBp -= L; while (dyBp <= -0.5 * L) dyBp += L;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int nbr[3] = { (xp * L + y) * L + z, (x * L + yp) * L + z, (x * L + y) * L + zp };
                        double ymidA[3] = { dyA, 0.5 * (dyA + dyAp), dyA };
                        double ymidB[3] = { dyB, 0.5 * (dyB + dyBp), dyB };
                        for (int mu = 0; mu < 3; ++mu) {
                            int e = 3 * s + mu;
                            double c_eff;
                            if (mode == 2) {
                                c_eff = c_inf + dE_acc[e] * inv_sw - s_wave[e];
                            } else if (mode == 1) {
                                c_eff = c_inf + chi_loc * (K_live[e] - K_inf) - s_wave[e];
                            } else {
                                c_eff = c_inf + rho_star * 0.5 * (dE_acc[s] + dE_acc[nbr[mu]]) - s_wave[e];
                            }
                            if (c_eff < 0.0) c_eff = 0.0;
                            double k_old = K_live[e];
                            double k_new = k_old + eta_dt * (c_eff * bessel_R_U1(k_old) - k_old / 3.0);
                            if (k_new < 1e-6) k_new = 1e-6;
                            double kn_old = K_norm[e];
                            double kn_new = k_new / K_inf;
                            double dkn = kn_new - kn_old;
                            work_tot += dkn * s_wave[e];
                            if (!single_field) {
                                WA_mom += ymidA[mu] * dkn * one_minus_cos(thA[nbr[mu]] - thA[s]);
                                WB_mom += ymidB[mu] * dkn * one_minus_cos(thB[nbr[mu]] - thB[s]);
                            }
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
            /* Refresh accelerations for next KDK step using updated K_norm */
            compute_accel_periodic_3d(L, thA, K_norm, 0.0, acA);
            if (!single_field) compute_accel_periodic_3d(L, thB, K_norm, 0.0, acB);
        }

        double yA, yB;
        if (single_field) {
            compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, -1, 0, &yA, NULL);
            compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yB_ref, +1, 0, &yB, NULL);
        } else {
            compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, 0, 0, &yA, NULL);
            compute_energy_and_centroid_3d(L, thB, pB, K_norm, 0.0, yB_ref, 0, 0, &yB, NULL);
        }
        yA_flat_traj[step + 1] = yA;
        yB_flat_traj[step + 1] = yB;
        dJA_traj[step + 1] = JA / normA;
        dJB_traj[step + 1] = JB / normB;
    }

    double yAf_H = yA_ref, yBf_H = yB_ref, HAf, HBf = 0.0;
    if (single_field) {
        HAf = compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, -1, 1, &yAf_H, NULL);
        compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yB_ref, +1, 1, &yBf_H, NULL);
    } else {
        HAf = compute_energy_and_centroid_3d(L, thA, pA, K_norm, 0.0, yA_ref, 0, 1, &yAf_H, NULL);
        HBf = compute_energy_and_centroid_3d(L, thB, pB, K_norm, 0.0, yB_ref, 0, 1, &yBf_H, NULL);
    }

    out_stats[0]  = EA0_sub;
    out_stats[1]  = EB0_sub;
    out_stats[2]  = HA0 + HB0;
    out_stats[3]  = HAf + HBf;
    out_stats[4]  = work_tot;
    out_stats[5]  = JA;
    out_stats[6]  = JB;
    out_stats[7]  = (yAf_H - yA_ref) * HAf - (yA0_H - yA_ref) * HA0;
    out_stats[8]  = JA - (double)L * JA_cut + WA_mom;
    out_stats[9]  = (yBf_H - yB_ref) * HBf - (yB0_H - yB_ref) * HB0;
    out_stats[10] = JB - (double)L * JB_cut + WB_mom;
    out_stats[11] = WA_mom;
    out_stats[12] = WB_mom;
    out_stats[13] = min_K;
    out_stats[14] = max_dK;
    out_stats[15] = (n_clr > 0) ? sqrt(sum_sq_dK / ((double)n_clr * (double)Nb)) : 0.0;

    free(thA); free(pA); free(acA); free(thB); free(pB); free(acB);
    free(K_live); free(K_norm); free(th_ref); free(th_pert); free(dE_acc); free(s_wave);
    return 0;
}

/* ============================================================================
   2A. STATIONARY-BOWL GALILEO WEP DROP BENCHMARK (CENTERED SUMMATION)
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
        for (int s = 0; s < Ns; ++s) { p[s] += hdt * ac[s]; th[s] += dt * p[s]; }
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
   2B. LIVE CONTINUING-CLR GALILEO 3D WEP DROP (dK/dt != 0 DURING FREE FALL)
   Actively evolves K_live via 3D XY + CliffordCLR with central source `h_src`
   AND probe wave-energy back-reaction `s_wave` at every CLR epoch during drop.
   ============================================================================ */
int run_live_galileo_wep_drop_3d(int L, const double *K_init, double h_src,
                                 const double *th0, const double *p0,
                                 double m0_sq, double y_ref,
                                 double beta, double K_inf, double c_inf,
                                 double dt, int n_steps, int clr_stride,
                                 int n_pre_sweeps, int sweeps_per_clr, double eta_dt,
                                 uint32_t k0, uint32_t k1,
                                 double *yJ_traj, double *yF_traj,
                                 double *H0_out, double *min_K_out, double *rms_dK_step_out) {
    int Ns = L * L * L;
    int Nb = 3 * Ns;
    double *th      = (double *)malloc((size_t)Ns * sizeof(double));
    double *p       = (double *)malloc((size_t)Ns * sizeof(double));
    double *ac      = (double *)malloc((size_t)Ns * sizeof(double));
    double *K_live  = (double *)malloc((size_t)Nb * sizeof(double));
    double *K_norm  = (double *)malloc((size_t)Nb * sizeof(double));
    double *th_ref  = (double *)calloc((size_t)Ns, sizeof(double));
    double *th_pert = (double *)calloc((size_t)Ns, sizeof(double));
    double *dE_acc  = (double *)calloc((size_t)Nb, sizeof(double));
    double *src     = (double *)calloc((size_t)Nb, sizeof(double));

    memcpy(th, th0, (size_t)Ns * sizeof(double));
    memcpy(p,  p0,  (size_t)Ns * sizeof(double));
    double min_K = K_inf;
    for (int e = 0; e < Nb; ++e) {
        K_live[e] = K_init[e];
        K_norm[e] = K_init[e] / K_inf;
        if (K_live[e] < min_K) min_K = K_live[e];
    }

    int c = L / 2, cm = c - 1;
    int sc = (c * L + c) * L + c;
    src[3 * sc + 0] = h_src; src[3 * ((cm * L + c) * L + c) + 0] = h_src;
    src[3 * sc + 1] = h_src; src[3 * ((c * L + cm) * L + c) + 1] = h_src;
    src[3 * sc + 2] = h_src; src[3 * ((c * L + c) * L + cm) + 2] = h_src;

    uint32_t sw = 0;
    for (int i = 0; i < n_pre_sweeps; ++i) {
        mc_sweep_coupled_3d(L, th_ref, th_pert, K_inf, K_live, beta, 2, k0, k1, sw++);
    }

    compute_accel_periodic_3d(L, th, K_norm, m0_sq, ac);
    double y0_f, H0;
    H0 = compute_energy_and_centroid_3d(L, th, p, K_norm, m0_sq, y_ref, 0, 0, &y0_f, NULL);
    *H0_out = H0;
    yJ_traj[0] = 0.0;
    yF_traj[0] = 0.0;

    double hdt = 0.5 * dt, J_acc = 0.0, sum_sq_dk = 0.0;
    int n_clr = 0;

    for (int step = 0; step < n_steps; ++step) {
        /* Complete constant-K symplectic KDK step before live CLR update */
        for (int s = 0; s < Ns; ++s) { p[s] += hdt * ac[s]; th[s] += dt * p[s]; }
        J_acc += poynting_flux_y_step(L, th, p, K_norm, dt, 0, y_ref, NULL);
        compute_accel_periodic_3d(L, th, K_norm, m0_sq, ac);
        for (int s = 0; s < Ns; ++s) p[s] += hdt * ac[s];

        if ((step + 1) % clr_stride == 0) {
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
                            int sxp = (xp * L + y) * L + z, syp = (x * L + yp) * L + z, szp = (x * L + y) * L + zp;
                            dE_acc[3 * s + 0] += cos(th_pert[sxp] - th_pert[s]) - cos(th_ref[sxp] - th_ref[s]);
                            dE_acc[3 * s + 1] += cos(th_pert[syp] - th_pert[s]) - cos(th_ref[syp] - th_ref[s]);
                            dE_acc[3 * s + 2] += cos(th_pert[szp] - th_pert[s]) - cos(th_ref[szp] - th_ref[s]);
                        }
                    }
                }
            }
            double inv_sw = 1.0 / (double)sweeps_per_clr;
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1 == L) ? 0 : x + 1;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1 == L) ? 0 : y + 1;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1 == L) ? 0 : z + 1;
                        int s = (x * L + y) * L + z;
                        int sxp = (xp * L + y) * L + z, syp = (x * L + yp) * L + z, szp = (x * L + y) * L + zp;
                        double swv[3] = {
                            one_minus_cos(th[sxp] - th[s]),
                            one_minus_cos(th[syp] - th[s]),
                            one_minus_cos(th[szp] - th[s])
                        };
                        for (int mu = 0; mu < 3; ++mu) {
                            int e = 3 * s + mu;
                            double c_eff = c_inf + dE_acc[e] * inv_sw - src[e] - swv[mu];
                            if (c_eff < 0.0) c_eff = 0.0;
                            double k_old = K_live[e];
                            double k_new = k_old + eta_dt * (c_eff * bessel_R_U1(k_old) - k_old / 3.0);
                            if (k_new < 1e-6) k_new = 1e-6;
                            double dk = k_new - k_old;
                            sum_sq_dk += dk * dk;
                            K_live[e] = k_new; K_norm[e] = k_new / K_inf;
                            if (k_new < min_K) min_K = k_new;
                        }
                    }
                }
            }
            n_clr += 1;
            compute_accel_periodic_3d(L, th, K_norm, m0_sq, ac);
        }

        double yf;
        compute_energy_and_centroid_3d(L, th, p, K_norm, m0_sq, y_ref, 0, 0, &yf, NULL);
        yJ_traj[step + 1] = J_acc / (H0 + 1e-30);
        yF_traj[step + 1] = yf - y0_f;
    }

    *min_K_out = min_K;
    *rms_dK_step_out = (n_clr > 0) ? sqrt(sum_sq_dk / ((double)n_clr * (double)Nb)) : 0.0;
    free(th); free(p); free(ac); free(K_live); free(K_norm);
    free(th_ref); free(th_pert); free(dE_acc); free(src);
    return 0;
}

/* ============================================================================
   3. DIRECT-ALIGNMENT CONSERVED-BUDGET VS. UNCONSTRAINED LIVING 3D XY + CLR
   Zero c_inf pinning: uses true microscopic thermal alignment <cos(dth)> - src_e.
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
    src[3 * s0  + 0] = h_src; src[3 * sxm + 0] = h_src;
    src[3 * s0  + 1] = h_src; src[3 * sym + 1] = h_src;
    src[3 * s0  + 2] = h_src; src[3 * szm + 2] = h_src;

    uint32_t sw = 0;
    for (int i = 0; i < n_pre_sweeps; ++i) {
        mc_sweep_single_3d(L, th, K_live, beta, 2, k0, k1, sw++);
    }

    int burn = n_epochs / 2;
    int n_meas = 0;
    double min_K = K_inf, mean_curr = K_inf;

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
                        int sxp = (xp * L + y) * L + z, syp = (x * L + yp) * L + z, szp = (x * L + y) * L + zp;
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
    tmpdir = Path(tempfile.mkdtemp(prefix="exp_lp108_r2_"))
    src = tmpdir / "engine108_r2.c"
    lib_path = tmpdir / "libengine108_r2.so"
    src.write_text(_C99_SRC)
    subprocess.run(["clang", "-O3", "-shared", "-fPIC", "-lm", str(src), "-o", str(lib_path)], check=True)
    lib = ctypes.CDLL(str(lib_path))

    dbl_p = ctypes.POINTER(ctypes.c_double)
    lib.run_unpinned_two_body_3d.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_double,
        dbl_p, dbl_p, dbl_p, dbl_p,
        ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_double,
        ctypes.c_uint32, ctypes.c_uint32,
        dbl_p, dbl_p, dbl_p, dbl_p, dbl_p,
    ]
    lib.run_unpinned_two_body_3d.restype = ctypes.c_int

    lib.run_galileo_wep_drop_3d.argtypes = [
        ctypes.c_int, dbl_p, dbl_p, dbl_p,
        ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int,
        dbl_p, dbl_p, dbl_p,
    ]
    lib.run_galileo_wep_drop_3d.restype = ctypes.c_int

    lib.run_live_galileo_wep_drop_3d.argtypes = [
        ctypes.c_int, dbl_p, ctypes.c_double,
        dbl_p, dbl_p,
        ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.c_double,
        ctypes.c_uint32, ctypes.c_uint32,
        dbl_p, dbl_p, dbl_p, dbl_p, dbl_p,
    ]
    lib.run_live_galileo_wep_drop_3d.restype = ctypes.c_int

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


def shift_dK_to_center_3d(dK_map: np.ndarray) -> np.ndarray:
    """Roll periodic L^3 x 3 dK map so source at (0,0,0) sits at (L/2, L/2, L/2)."""
    L = dK_map.shape[0]
    sh = L // 2
    rolled = np.roll(np.roll(np.roll(dK_map, sh, axis=0), sh, axis=1), sh, axis=2)
    return np.ascontiguousarray(rolled.ravel(), dtype=np.float64)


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

def run_b0_fixtures(allow_dirty: bool, ops: dict[str, float]) -> dict[str, Any]:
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
    mu1, mu2, m0, Kval = mp.mpf("1.0"), mp.mpf("2.5"), mp.mpf("1.3"), mp.mpf(str(ops["NEAR_K_INF"]))
    b1 = (mu1 ** 2 * Kval) / (2 * (mu1 ** 2 * Kval))
    b2 = (mu2 ** 2 * Kval) / (2 * (mu2 ** 2 * Kval))
    bm = (mu2 ** 2 * Kval) / (2 * (mu2 ** 2 * Kval + m0 ** 2))
    eta_geom = 2 * abs(b1 - b2) / abs(b1 + b2)
    eta_mix = 2 * abs(b1 - bm) / abs(b1 + bm)
    eta_mix_exact = (2 * m0 ** 2) / (2 * mu2 ** 2 * Kval + m0 ** 2)
    err_wep = max(abs(b1 - mp.mpf("0.5")), abs(eta_geom), abs(eta_mix - eta_mix_exact))

    # 3. Exact 3-shell Laplacian L_3 conserved-budget massless deepening (Module 108 Parts 3B & 4)
    L3 = 2 * (I3 - T)
    sdip = mp.matrix([1, 0, -1])
    m_sq = mp.mpf("0.25")
    um = (m_sq * I3 + L3) ** -1 * sdip
    e0 = (sdip.T * sdip)[0, 0]
    em = (sdip.T * um)[0, 0]
    diff_lhs = e0 - em
    diff_rhs = ((sdip - um).T * L3 * (sdip - um))[0, 0] + m_sq * (um.T * um)[0, 0]
    err_lap = max(abs(em - mp.mpf(2) / (1 + m_sq)), abs(diff_lhs - diff_rhs))

    # 4. Exact 3-shell core-clamped exterior barrier (Module 108 Parts 3C & 4): u = [1, 15/31, 9/31]
    J_3q = I3 - mp.mpf("0.75") * T
    u_bar = mp.matrix([mp.mpf(1), mp.mpf(15) / mp.mpf(31), mp.mpf(9) / mp.mpf(31)])
    Ju = J_3q * u_bar
    err_core_barrier = max(abs(Ju[1, 0]), abs(Ju[2, 0]))
    core_barrier_strict = (u_bar[1, 0] < mp.mpf(1)) and (u_bar[2, 0] < mp.mpf(1))

    g2_pass = (
        (float(err_vint) < 1e-45) and
        (float(err_wep) < 1e-45) and
        (float(err_lap) < 1e-45) and
        (float(err_core_barrier) < 1e-45) and
        bool(core_barrier_strict)
    )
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
        "philox_namespace": hex(ACTIVE_PHILOX_NS),
        "calibrated_107a_ops": ops,
        "mp55_err_vint": float(err_vint),
        "mp55_err_wep": float(err_wep),
        "mp55_err_lap": float(err_lap),
        "mp55_err_core_barrier": float(err_core_barrier),
        "core_barrier_strict_lt_1": bool(core_barrier_strict),
        "G1_fixtures_ok": bool(g1_fixtures_ok),
        "G2_pass": bool(g2_pass),
    }


# ==============================================================================
# PART B1 — UNPINNED 3D TWO-BODY LIVING POYNTING ATTRACTION & RECIPROCITY (H1, H2)
# ==============================================================================

def _run_one_two_body_call(lib: ctypes.CDLL, ops: dict[str, float], L: int, mode: int,
                           single_field: int, chi_loc: float,
                           thA0: np.ndarray, pA0: np.ndarray,
                           thB0: np.ndarray, pB0: np.ndarray,
                           yA_ref: float, yB_ref: float,
                           dt: float, n_steps: int, clr_stride: int,
                           sweeps_per_clr: int, eta_dt: float,
                           stage_id: int, job_id: int,
                           antithetic_flip: bool = False) -> dict[str, Any]:
    k0, k1 = make_108_philox_key(stage_id, job_id)
    if antithetic_flip:
        k1 |= ANTITHETIC_Y_BIT
    yA_f = np.zeros(n_steps + 1, dtype=np.float64)
    yB_f = np.zeros(n_steps + 1, dtype=np.float64)
    dJA_tr = np.zeros(n_steps + 1, dtype=np.float64)
    dJB_tr = np.zeros(n_steps + 1, dtype=np.float64)
    st = np.zeros(16, dtype=np.float64)
    dbl_p = ctypes.POINTER(ctypes.c_double)
    lib.run_unpinned_two_body_3d(
        L, mode, single_field, chi_loc,
        thA0.ctypes.data_as(dbl_p), pA0.ctypes.data_as(dbl_p),
        thB0.ctypes.data_as(dbl_p), pB0.ctypes.data_as(dbl_p),
        yA_ref, yB_ref, ops["NEAR_BETA"], ops["NEAR_K_INF"], ops["NEAR_C_INF"],
        dt, n_steps, clr_stride, sweeps_per_clr, eta_dt,
        k0, k1,
        yA_f.ctypes.data_as(dbl_p), yB_f.ctypes.data_as(dbl_p),
        dJA_tr.ctypes.data_as(dbl_p), dJB_tr.ctypes.data_as(dbl_p),
        st.ctypes.data_as(dbl_p),
    )
    EA0, EB0, H0, Hf, W = (float(st[i]) for i in range(5))
    PA, PB = float(st[5]), float(st[6])
    dHmA, JpWA, dHmB, JpWB = float(st[7]), float(st[8]), float(st[9]), float(st[10])
    WAm, WBm = float(st[11]), float(st[12])
    c_errA = abs(dHmA - JpWA) / (abs(PA) + abs(WAm) + 1e-30) if (abs(PA) + abs(WAm)) > 1e-18 else 0.0
    c_errB = abs(dHmB - JpWB) / (abs(PB) + abs(WBm) + 1e-30) if (abs(PB) + abs(WBm)) > 1e-18 else 0.0
    return {
        "yA_flat_traj": yA_f, "yB_flat_traj": yB_f,
        "dJA_traj": dJA_tr, "dJB_traj": dJB_tr,
        "yA_flat_final": float(yA_f[-1]), "yB_flat_final": float(yB_f[-1]),
        "EA0": EA0, "EB0": EB0, "H0": H0, "Hf": Hf, "dH": Hf - H0, "work": W,
        "PA": PA, "PB": PB,
        "dJA_final": float(dJA_tr[-1]), "dJB_final": float(dJB_tr[-1]),
        "continuity_rel_err": float(max(c_errA, c_errB)),
        "dHmomA": dHmA, "JA_plus_WA": JpWA, "WA_mom": WAm,
        "min_K": float(st[13]), "max_dK": float(st[14]), "rms_dK": float(st[15]),
    }


def run_b1_unpinned_two_body(lib: ctypes.CDLL, ops: dict[str, float], n_blocks: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    L = L_TWOBODY
    c = 0.5 * L
    yA0_pos = c - 0.5 * TWOBODY_SEP
    yB0_pos = c + 0.5 * TWOBODY_SEP

    zeros = np.zeros(L ** 3, dtype=np.float64)
    thA_eq, pA_eq = make_brillouin_cannonball_3d(L, c, yA0_pos, c, TWOBODY_AMP, math.pi, math.pi, TWOBODY_SIGMA_XZ, TWOBODY_SIGMA_Y)
    thB_eq, pB_eq = make_brillouin_cannonball_3d(L, c, yB0_pos, c, TWOBODY_AMP, math.pi, math.pi, TWOBODY_SIGMA_XZ, TWOBODY_SIGMA_Y)
    thB_2x, pB_2x = make_brillouin_cannonball_3d(L, c, yB0_pos, c, TWOBODY_AMP * math.sqrt(2.0), math.pi, math.pi, TWOBODY_SIGMA_XZ, TWOBODY_SIGMA_Y)
    # Orthogonal-parity single-field U(1) pair: Body A (kx=pi, kz=0) + Body B (kx=0, kz=pi)
    # Orthogonal parity eliminates linear wave cross-interference across the midplane.
    thA_sf, pA_sf = make_brillouin_cannonball_3d(L, c, yA0_pos, c, TWOBODY_AMP * 1.15, math.pi, 0.0, TWOBODY_SIGMA_XZ, TWOBODY_SIGMA_Y)
    thB_sf, pB_sf = make_brillouin_cannonball_3d(L, c, yB0_pos, c, TWOBODY_AMP * 1.15, 0.0, math.pi, TWOBODY_SIGMA_XZ, TWOBODY_SIGMA_Y)
    th_sf_AB = np.ascontiguousarray(thA_sf + thB_sf, dtype=np.float64)
    p_sf_AB = np.ascontiguousarray(pA_sf + pB_sf, dtype=np.float64)

    def _run_triplet_raw(mode: int, sf: int, chi_loc: float, A: np.ndarray, pA: np.ndarray,
                         B: np.ndarray, pB: np.ndarray, dt: float, nst: int, stride: int,
                         stage_id: int, job_id: int, antithetic_flip: bool = False) -> dict[str, Any]:
        if sf:
            rAB = _run_one_two_body_call(lib, ops, L, mode, 1, chi_loc, A, pA, zeros, zeros, yA0_pos, yB0_pos,
                                         dt, nst, stride, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, stage_id, job_id, antithetic_flip)
            rA  = _run_one_two_body_call(lib, ops, L, mode, 1, chi_loc, thA_sf, pA_sf, zeros, zeros, yA0_pos, yB0_pos,
                                         dt, nst, stride, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, stage_id, job_id, antithetic_flip)
            rB  = _run_one_two_body_call(lib, ops, L, mode, 1, chi_loc, thB_sf, pB_sf, zeros, zeros, yA0_pos, yB0_pos,
                                         dt, nst, stride, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, stage_id, job_id, antithetic_flip)
        else:
            rAB = _run_one_two_body_call(lib, ops, L, mode, 0, chi_loc, A, pA, B, pB, yA0_pos, yB0_pos,
                                         dt, nst, stride, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, stage_id, job_id, antithetic_flip)
            rA  = _run_one_two_body_call(lib, ops, L, mode, 0, chi_loc, A, pA, zeros, zeros, yA0_pos, yB0_pos,
                                         dt, nst, stride, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, stage_id, job_id, antithetic_flip)
            rB  = _run_one_two_body_call(lib, ops, L, mode, 0, chi_loc, zeros, zeros, B, pB, yA0_pos, yB0_pos,
                                         dt, nst, stride, TWOBODY_SWEEPS_PER_CLR, TWOBODY_ETA_DT, stage_id, job_id, antithetic_flip)
        dyA_f = rAB["yA_flat_final"] - rA["yA_flat_final"]
        dyB_f = rAB["yB_flat_final"] - rB["yB_flat_final"]
        PA_net = rAB["PA"] - rA["PA"]
        PB_net = rAB["PB"] - rB["PB"]
        dJA = PA_net / (rAB["EA0"] + 1e-30)
        dJB = PB_net / (rAB["EB0"] + 1e-30)
        dJ_inw_traj = (rAB["dJA_traj"] - rA["dJA_traj"]) - (rAB["dJB_traj"] - rB["dJB_traj"])
        dd_flat_traj = (rAB["yB_flat_traj"] - rB["yB_flat_traj"]) - (rAB["yA_flat_traj"] - rA["yA_flat_traj"])
        return {
            "dyA_flat": float(dyA_f), "dyB_flat": float(dyB_f),
            "dd_flat_inward": float(dyA_f - dyB_f),
            "PA": float(PA_net), "PB": float(PB_net),
            "P_medium_residual": float(-(PA_net + PB_net)),
            "dJA": float(dJA), "dJB": float(dJB),
            "dJ_inward": float(dJA - dJB),
            "dJ_inw_traj": dJ_inw_traj, "dd_flat_traj": dd_flat_traj,
            "EA0": rAB["EA0"], "EB0": rAB["EB0"],
            "H0": rAB["H0"], "dH": rAB["dH"], "work": rAB["work"],
            "continuity_rel_err": float(rAB["continuity_rel_err"]),
            "min_K": float(min(rAB["min_K"], rA["min_K"], rB["min_K"])),
            "max_dK": float(rAB["max_dK"]), "rms_dK": float(rAB["rms_dK"]),
        }

    def _run_triplet(mode: int, sf: int, chi_loc: float, A: np.ndarray, pA: np.ndarray,
                     B: np.ndarray, pB: np.ndarray, dt: float, nst: int, stride: int,
                     stage_id: int, job_id: int, use_antithetic: bool = False) -> dict[str, Any]:
        if not use_antithetic:
            return _run_triplet_raw(mode, sf, chi_loc, A, pA, B, pB, dt, nst, stride, stage_id, job_id, False)
        r0 = _run_triplet_raw(mode, sf, chi_loc, A, pA, B, pB, dt, nst, stride, stage_id, job_id, False)
        r1 = _run_triplet_raw(mode, sf, chi_loc, A, pA, B, pB, dt, nst, stride, stage_id, job_id, True)
        PA = 0.5 * (r0["PA"] + r1["PA"])
        PB = 0.5 * (r0["PB"] + r1["PB"])
        dJA = 0.5 * (r0["dJA"] + r1["dJA"])
        dJB = 0.5 * (r0["dJB"] + r1["dJB"])
        return {
            "dyA_flat": 0.5 * (r0["dyA_flat"] + r1["dyA_flat"]),
            "dyB_flat": 0.5 * (r0["dyB_flat"] + r1["dyB_flat"]),
            "dd_flat_inward": 0.5 * (r0["dd_flat_inward"] + r1["dd_flat_inward"]),
            "PA": PA, "PB": PB, "P_medium_residual": float(-(PA + PB)),
            "dJA": dJA, "dJB": dJB, "dJ_inward": float(dJA - dJB),
            "dJ_inw_traj": 0.5 * (r0["dJ_inw_traj"] + r1["dJ_inw_traj"]),
            "dd_flat_traj": 0.5 * (r0["dd_flat_traj"] + r1["dd_flat_traj"]),
            "EA0": r0["EA0"], "EB0": r0["EB0"], "H0": r0["H0"],
            "dH": 0.5 * (r0["dH"] + r1["dH"]), "work": 0.5 * (r0["work"] + r1["work"]),
            "continuity_rel_err": float(max(r0["continuity_rel_err"], r1["continuity_rel_err"])),
            "min_K": float(min(r0["min_K"], r1["min_K"])),
            "max_dK": float(max(r0["max_dK"], r1["max_dK"])),
            "rms_dK": float(0.5 * (r0["rms_dK"] + r1["rms_dK"])),
        }

    # Deterministic controls: Frozen, Raw Local-CLR, Matched Local-CLR-Diag, Uniform-Gain Local-CLR, ChB Living-Star
    ctrl: dict[str, Any] = {}
    ctrl_specs = [
        ("frozen",           0, 0.0,            1),
        ("local_clr_raw",    1, 0.0,            2),
        ("local_clr_diag",   1, ops["CHI_DIAG"], 3),
        ("local_clr_unif",   1, ops["CHI_UNIF"], 4),
        ("living_chB_star",  3, 0.0,            5),
    ]
    for cname, mode, chi_loc, stg in ctrl_specs:
        tr = _run_triplet(mode, 0, chi_loc, thA_eq, pA_eq, thB_eq, pB_eq,
                          TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, stg, 0)
        ctrl[cname] = {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in tr.items()}

    # Matched asymmetric 1:2 controls (Uniform-Gain Local-CLR and Channel B Living-Star)
    as_locU = _run_triplet(1, 0, ops["CHI_UNIF"], thA_eq, pA_eq, thB_2x, pB_2x,
                           TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, 6, 0)
    as_chB  = _run_triplet(3, 0, 0.0, thA_eq, pA_eq, thB_2x, pB_2x,
                           TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, 7, 0)
    ctrl["asym_local_clr_unif"] = {
        "PA": as_locU["PA"], "PB": as_locU["PB"], "dJA": as_locU["dJA"], "dJB": as_locU["dJB"],
        "deflection_ratio_A_over_B": abs(as_locU["dJA"]) / (abs(as_locU["dJB"]) + 1e-30),
    }
    ctrl["asym_living_chB_star"] = {
        "PA": as_chB["PA"], "PB": as_chB["PB"], "dJA": as_chB["dJA"], "dJB": as_chB["dJB"],
        "energy_ratio": as_chB["EB0"] / as_chB["EA0"],
        "deflection_ratio_A_over_B": abs(as_chB["dJA"]) / (abs(as_chB["dJB"]) + 1e-30),
        "p_imbalance": abs(as_chB["PA"] + as_chB["PB"]) / (abs(as_chB["PA"]) + abs(as_chB["PB"]) + 1e-30),
    }

    # Deterministic Channel B weak-field 1:2 reciprocity convergence sweep (amp = 0.135 -> 0.08 -> 0.03)
    chB_wf_sweep = []
    for wf_idx, wf_amp in enumerate((TWOBODY_AMP, 0.08, 0.03)):
        tA_w, pA_w = make_brillouin_cannonball_3d(L, c, yA0_pos, c, wf_amp, math.pi, math.pi, TWOBODY_SIGMA_XZ, TWOBODY_SIGMA_Y)
        tB_w, pB_w = make_brillouin_cannonball_3d(L, c, yB0_pos, c, wf_amp * math.sqrt(2.0), math.pi, math.pi, TWOBODY_SIGMA_XZ, TWOBODY_SIGMA_Y)
        rw = _run_triplet(3, 0, 0.0, tA_w, pA_w, tB_w, pB_w, TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, 14, wf_idx)
        chB_wf_sweep.append({
            "amp": wf_amp, "PA": rw["PA"], "PB": rw["PB"],
            "p_imbalance": abs(rw["PA"] + rw["PB"]) / (abs(rw["PA"]) + abs(rw["PB"]) + 1e-30),
            "deflection_ratio_A_over_B": abs(rw["dJA"]) / (abs(rw["dJB"]) + 1e-30),
            "min_K": rw["min_K"],
        })
    ctrl["asym_living_chB_weak_field_sweep"] = chB_wf_sweep

    # Single-field U(1) Frozen & Uniform-Gain Local-CLR baselines (orthogonal parity sectors)
    sf_frz = _run_triplet(0, 1, 0.0, th_sf_AB, p_sf_AB, zeros, zeros,
                          TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, 8, 0)
    sf_locU = _run_triplet(1, 1, ops["CHI_UNIF"], th_sf_AB, p_sf_AB, zeros, zeros,
                           TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, 9, 0)
    ctrl["single_field_frozen"] = {"dJ_inward": sf_frz["dJ_inward"], "dd_flat_inward": sf_frz["dd_flat_inward"]}
    ctrl["single_field_local_clr_unif"] = {"dJ_inward": sf_locU["dJ_inward"], "dd_flat_inward": sf_locU["dd_flat_inward"]}

    frz_dH = ctrl["frozen"]["dH"]
    frz_H0 = ctrl["frozen"]["H0"]
    frz_dJ = ctrl["frozen"]["dJ_inward"]
    locR_dJ = ctrl["local_clr_raw"]["dJ_inward"]
    locD_dJ = ctrl["local_clr_diag"]["dJ_inward"]
    locU_dJ = ctrl["local_clr_unif"]["dJ_inward"]
    locU_flat = ctrl["local_clr_unif"]["dd_flat_inward"]

    # Parallel 16-block paired-CRN Living Channel A (3D XY + CliffordCLR, W = I)
    # Uses exact parity-preserving antithetic thermal-bath variates (y_rng = (L-y)%L, unbiased)
    # to cancel long-wavelength k_y = 2pi/L Goldstone bath dipole noise without biasing physical asymmetry.
    def run_sym_block(b: int) -> dict[str, Any]:
        tr = _run_triplet(2, 0, 0.0, thA_eq, pA_eq, thB_eq, pB_eq,
                          TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, 10, b, use_antithetic=True)
        work_bal = abs((tr["dH"] - tr["work"]) - frz_dH) / (frz_H0 + 1e-30)
        return {
            "block": b,
            "dJA": tr["dJA"], "dJB": tr["dJB"], "dJ_inward": tr["dJ_inward"],
            "PA": tr["PA"], "PB": tr["PB"], "P_medium_residual": tr["P_medium_residual"],
            "dyA_flat": tr["dyA_flat"], "dyB_flat": tr["dyB_flat"], "dd_flat_inward": tr["dd_flat_inward"],
            "EA0": tr["EA0"], "EB0": tr["EB0"],
            "min_K": tr["min_K"], "max_dK": tr["max_dK"], "rms_dK": tr["rms_dK"],
            "work_balance_err_norm": float(work_bal),
            "continuity_rel_err": tr["continuity_rel_err"],
            "dJ_inw_traj": tr["dJ_inw_traj"].tolist(),
        }

    def run_asym_block(b: int) -> dict[str, Any]:
        tr = _run_triplet(2, 0, 0.0, thA_eq, pA_eq, thB_2x, pB_2x,
                          TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, 11, b, use_antithetic=True)
        p_imb = abs(tr["PA"] + tr["PB"]) / (abs(tr["PA"]) + abs(tr["PB"]) + 1e-30)
        return {
            "block": b,
            "PA": tr["PA"], "PB": tr["PB"], "P_medium_residual": tr["P_medium_residual"],
            "dJA": tr["dJA"], "dJB": tr["dJB"],
            "dyA_flat": tr["dyA_flat"], "dyB_flat": tr["dyB_flat"],
            "EA0": tr["EA0"], "EB0": tr["EB0"],
            "energy_ratio": tr["EB0"] / tr["EA0"],
            "deflection_ratio_A_over_B": abs(tr["dJA"]) / (abs(tr["dJB"]) + 1e-30),
            "p_imbalance": float(p_imb),
            "min_K": tr["min_K"],
            "continuity_rel_err": tr["continuity_rel_err"],
        }

    def run_sf_block(b: int) -> dict[str, Any]:
        tr = _run_triplet(2, 1, 0.0, th_sf_AB, p_sf_AB, zeros, zeros,
                          TWOBODY_DT, TWOBODY_NSTEPS, TWOBODY_CLR_STRIDE, 12, b, use_antithetic=False)
        return {
            "block": b,
            "dJ_inward": tr["dJ_inward"],
            "dJ_excess_vs_frozen": float(tr["dJ_inward"] - sf_frz["dJ_inward"]),
            "dJ_excess_vs_local_unif": float(tr["dJ_inward"] - sf_locU["dJ_inward"]),
            "dd_flat_inward": tr["dd_flat_inward"],
            "dd_flat_excess_vs_local_unif": float(tr["dd_flat_inward"] - sf_locU["dd_flat_inward"]),
            "min_K": tr["min_K"],
        }

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        sym_blocks = list(ex.map(run_sym_block, range(n_blocks)))
        asym_blocks = list(ex.map(run_asym_block, range(n_blocks)))
        sf_blocks = list(ex.map(run_sf_block, range(min(8, n_blocks))))

    # Step-halving check (block 0 at dt/2, 2*n_steps, 2*clr_stride -> identical physical CLR instants)
    sh = _run_triplet(2, 0, 0.0, thA_eq, pA_eq, thB_eq, pB_eq,
                      0.5 * TWOBODY_DT, 2 * TWOBODY_NSTEPS, 2 * TWOBODY_CLR_STRIDE, 10, 0, use_antithetic=True)
    b0_dJ = sym_blocks[0]["dJ_inward"]
    step_half_rel = abs(sh["dJ_inward"] - b0_dJ) / (abs(b0_dJ) + 1e-12)

    # Exact deterministic replay check (block 0)
    rep_b0 = run_sym_block(0)
    replay_diff = abs(rep_b0["dJ_inward"] - b0_dJ)

    mean_dJ_traj = np.mean([r["dJ_inw_traj"] for r in sym_blocks], axis=0).tolist()
    sym_rows = [{k: v for k, v in r.items() if k != "dJ_inw_traj"} for r in sym_blocks]

    dJ_arr = np.array([r["dJ_inward"] for r in sym_rows], dtype=np.float64)
    dJA_arr = np.array([r["dJA"] for r in sym_rows], dtype=np.float64)
    dJB_arr = np.array([r["dJB"] for r in sym_rows], dtype=np.float64)
    flat_arr = np.array([r["dd_flat_inward"] for r in sym_rows], dtype=np.float64)

    as_PA = np.array([r["PA"] for r in asym_blocks], dtype=np.float64)
    as_PB = np.array([r["PB"] for r in asym_blocks], dtype=np.float64)
    as_dJA = np.array([r["dJA"] for r in asym_blocks], dtype=np.float64)
    as_dJB = np.array([r["dJB"] for r in asym_blocks], dtype=np.float64)
    as_pimb = np.array([r["p_imbalance"] for r in asym_blocks], dtype=np.float64)
    mean_PA, mean_PB = float(np.mean(as_PA)), float(np.mean(as_PB))
    ens_p_imb = abs(mean_PA + mean_PB) / (abs(mean_PA) + abs(mean_PB) + 1e-30)

    sf_ex_frz = np.array([r["dJ_excess_vs_frozen"] for r in sf_blocks], dtype=np.float64)
    sf_ex_locU = np.array([r["dJ_excess_vs_local_unif"] for r in sf_blocks], dtype=np.float64)

    return {
        "elapsed_s": time.perf_counter() - t0,
        "params": {
            "L": L, "amp": TWOBODY_AMP, "sigma_xz": TWOBODY_SIGMA_XZ, "sigma_y": TWOBODY_SIGMA_Y,
            "sep": TWOBODY_SEP, "dt": TWOBODY_DT, "n_steps": TWOBODY_NSTEPS,
            "clr_stride": TWOBODY_CLR_STRIDE, "sweeps_per_clr": TWOBODY_SWEEPS_PER_CLR,
            "eta_dt": TWOBODY_ETA_DT,
            "chi_diag": ops["CHI_DIAG"], "chi_unif": ops["CHI_UNIF"],
        },
        "controls": ctrl,
        "symmetric_blocks": sym_rows,
        "mean_dJ_inw_traj": mean_dJ_traj,
        "asymmetric_blocks": asym_blocks,
        "single_field_blocks": sf_blocks,
        "summaries": {
            "dJ_inward_vs_frozen": exact_sign_summary(dJ_arr - frz_dJ),
            "dJ_inward_vs_local_clr_raw": exact_sign_summary(dJ_arr - locR_dJ),
            "dJ_inward_vs_local_clr_diag": exact_sign_summary(dJ_arr - locD_dJ),
            "dJ_inward_vs_local_clr_unif": exact_sign_summary(dJ_arr - locU_dJ),
            "dJ_body_A_inward": exact_sign_summary(dJA_arr),
            "dJ_body_B_inward": exact_sign_summary(-dJB_arr),
            "flat_inward_vs_local_clr_unif": exact_sign_summary(flat_arr - locU_flat),
            "locU_over_living_dJ_ratio": float(locU_dJ / (float(np.mean(dJ_arr)) + 1e-30)),
            "locD_over_living_dJ_ratio": float(locD_dJ / (float(np.mean(dJ_arr)) + 1e-30)),
            "asym_PA_exceeds_local_unif": exact_sign_summary(as_PA - as_locU["PA"]),
            "asym_PB_exceeds_local_unif": exact_sign_summary((-as_PB) - (-as_locU["PB"])),
            "asym_lighter_deflects_more_dJ": exact_sign_summary(np.abs(as_dJA) - np.abs(as_dJB)),
            "asym_p_imbalance_below_0p50": exact_sign_summary(0.50 - as_pimb),
            "asym_mean_PA": mean_PA,
            "asym_mean_PB": mean_PB,
            "asym_mean_P_medium_residual": float(-(mean_PA + mean_PB)),
            "asym_ensemble_p_imbalance": float(ens_p_imb),
            "asym_mean_block_p_imbalance": float(np.mean(as_pimb)),
            "asym_ratio_of_mean_dJA_over_dJB": float(abs(np.mean(as_dJA)) / (abs(np.mean(as_dJB)) + 1e-30)),
            "asym_mean_energy_ratio": float(np.mean([r["energy_ratio"] for r in asym_blocks])),
            "single_field_dJ_vs_frozen": exact_sign_summary(sf_ex_frz),
            "single_field_dJ_vs_local_unif": exact_sign_summary(sf_ex_locU),
        },
        "diagnostics": {
            "min_K_all_living": float(min(min(r["min_K"] for r in sym_rows), min(r["min_K"] for r in asym_blocks))),
            "max_work_balance_err_norm": float(max(r["work_balance_err_norm"] for r in sym_rows)),
            "max_continuity_rel_err": float(max(max(r["continuity_rel_err"] for r in sym_rows),
                                                max(r["continuity_rel_err"] for r in asym_blocks))),
            "chB_over_local_raw_dJ_ratio": float(ctrl["living_chB_star"]["dJ_inward"] / (locR_dJ + 1e-30)),
            "chB_weak_field_p_imb_monotone": bool(
                chB_wf_sweep[0]["p_imbalance"] > chB_wf_sweep[1]["p_imbalance"] > chB_wf_sweep[2]["p_imbalance"]
                and chB_wf_sweep[2]["p_imbalance"] < 0.05
            ),
            "step_halving_dJ_b0": float(sh["dJ_inward"]),
            "step_halving_rel_diff": float(step_half_rel),
            "deterministic_replay_diff": float(replay_diff),
        },
    }


# ==============================================================================
# PART B2 — LIVE CONTINUING-CLR (B2b) & STATIONARY-BOWL (B2a) GALILEO WEP (H3)
# ==============================================================================

def _build_wep_probes(lib: ctypes.CDLL, L: int, y0_pos: float) -> tuple[dict[str, tuple[np.ndarray, np.ndarray, float]], dict[str, float], dict[str, float], float]:
    c = 0.5 * L
    K_unif = np.ones(3 * (L ** 3), dtype=np.float64)
    zeros = np.zeros(L ** 3, dtype=np.float64)
    dbl_p = ctypes.POINTER(ctypes.c_double)

    def _measure_om2(psi: np.ndarray, m0sq: float) -> float:
        tr0 = np.zeros(2, dtype=np.float64)
        H0, Hf = ctypes.c_double(), ctypes.c_double()
        lib.run_galileo_wep_drop_3d(
            L, psi.ctypes.data_as(dbl_p), zeros.ctypes.data_as(dbl_p), K_unif.ctypes.data_as(dbl_p),
            m0sq, y0_pos, WEP_DT, 1, tr0.ctypes.data_as(dbl_p), ctypes.byref(H0), ctypes.byref(Hf),
        )
        return float(2.0 * float(H0.value) / float(np.dot(psi, psi)))

    psi_g1, _ = make_brillouin_cannonball_3d(L, c, y0_pos, c, WEP_AMP_WEAK, math.pi, 0.0, WEP_SIGMA_XZ, WEP_SIGMA_Y)
    psi_g2, _ = make_brillouin_cannonball_3d(L, c, y0_pos, c, WEP_AMP_WEAK, math.pi, math.pi, WEP_SIGMA_XZ, WEP_SIGMA_Y)
    om2_g1 = _measure_om2(psi_g1, 0.0)
    om2_g2 = _measure_om2(psi_g2, 0.0)
    # Exact frequency-matched bare-mass squared: omega_tot(B1_matched) == omega_tot(G2_2ax)
    m_matched_sq = om2_g2 - om2_g1

    raw_specs = {
        "G1_1ax":     (WEP_AMP_WEAK,   math.pi, 0.0,     0.0),
        "G2_2ax":     (WEP_AMP_WEAK,   math.pi, math.pi, 0.0),
        "G3_100E":    (WEP_AMP_STRONG, math.pi, 0.0,     0.0),
        "B1_matched": (WEP_AMP_WEAK,   math.pi, 0.0,     m_matched_sq),
        "B1_m2p0":    (WEP_AMP_WEAK,   math.pi, 0.0,     WEP_BARE_M1_REF ** 2),
        "B2_m4p0":    (WEP_AMP_WEAK,   math.pi, 0.0,     WEP_BARE_M2 ** 2),
    }
    probes: dict[str, tuple[np.ndarray, np.ndarray, float]] = {}
    omega_sq_geom: dict[str, float] = {}
    omega_sq_tot: dict[str, float] = {}
    for pname, (amp, kx, kz, m0sq) in raw_specs.items():
        psi, _ = make_brillouin_cannonball_3d(L, c, y0_pos, c, amp, kx, kz, WEP_SIGMA_XZ, WEP_SIGMA_Y)
        om2_t = _measure_om2(psi, m0sq)
        omega_sq_tot[pname] = om2_t
        omega_sq_geom[pname] = om2_t - m0sq
        probes[pname] = (psi, np.ascontiguousarray(math.sqrt(om2_t) * psi, dtype=np.float64), m0sq)
    return probes, omega_sq_geom, omega_sq_tot, float(m_matched_sq)


def run_b2_galileo_wep(lib: ctypes.CDLL, ops: dict[str, float], n_blocks: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    npz = np.load(IN_107A_NPZ)
    K_inf = float(npz["L24_near_chA_h0p001_K_inf"][0])
    dK_blocks = np.asarray(npz["L24_near_chA_h0p001_dK_blocks_sym"], dtype=np.float64)
    L_src = int(dK_blocks.shape[1])
    dbl_p = ctypes.POINTER(ctypes.c_double)

    # --- B2a: Stationary-Bowl High-Precision Benchmark (L=32, centered summation) ---
    Ls = L_WEP_STAT
    y0_s = 0.5 * Ls + WEP_IMPACT_B
    K_unif_s = np.ones(3 * (Ls ** 3), dtype=np.float64)
    zeros_s = np.zeros(Ls ** 3, dtype=np.float64)
    probes_s, om2_g_s, om2_t_s, m_match_sq_s = _build_wep_probes(lib, Ls, y0_s)

    def _drop_stat(K_map: np.ndarray, pname: str, dt: float = WEP_DT, n_steps: int = WEP_NSTEPS) -> dict[str, Any]:
        psi, p_sin, m0sq = probes_s[pname]
        ys, drifts = [], []
        for th_i, p_i in ((psi, zeros_s), (zeros_s, p_sin)):
            y_tr = np.zeros(n_steps + 1, dtype=np.float64)
            H0, Hf = ctypes.c_double(), ctypes.c_double()
            lib.run_galileo_wep_drop_3d(
                Ls, th_i.ctypes.data_as(dbl_p), p_i.ctypes.data_as(dbl_p), K_map.ctypes.data_as(dbl_p),
                m0sq, y0_s, dt, n_steps, y_tr.ctypes.data_as(dbl_p), ctypes.byref(H0), ctypes.byref(Hf),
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

    frozen_controls = {pn: {k: v for k, v in _drop_stat(K_unif_s, pn).items() if k != "y_traj"} for pn in probes_s}
    K_loc0 = embed_dK_map_periodic_3d(L_src, K_inf, dK_blocks[0], Ls, WEP_R_CUT, sign=+1.0, core_only=True)
    local_core_g1 = _drop_stat(K_loc0, "G1_1ax")

    def run_stat_blk(b: int) -> dict[str, Any]:
        K_liv = embed_dK_map_periodic_3d(L_src, K_inf, dK_blocks[b], Ls, WEP_R_CUT, sign=+1.0)
        K_ant = embed_dK_map_periodic_3d(L_src, K_inf, dK_blocks[b], Ls, WEP_R_CUT, sign=-1.0)
        res = {pn: _drop_stat(K_liv, pn) for pn in probes_s}
        ant = _drop_stat(K_ant, "G1_1ax")
        aG1, aG2, aG3 = res["G1_1ax"]["accel"], res["G2_2ax"]["accel"], res["G3_100E"]["accel"]
        aBm, aB1, aB2 = res["B1_matched"]["accel"], res["B1_m2p0"]["accel"], res["B2_m4p0"]["accel"]
        return {
            "block": b,
            "a_G1": aG1, "a_G2": aG2, "a_G3": aG3, "a_Bm": aBm, "a_B1": aB1, "a_B2": aB2,
            "a_anti_G1": ant["accel"],
            "eta_G1_G2": eotvos_param(aG1, aG2), "eta_G1_G3": eotvos_param(aG1, aG3),
            "eta_G2_Bm": eotvos_param(aG2, aBm), "eta_G2_B1": eotvos_param(aG2, aB1),
            "ratio_Bm_G1": aBm / aG1, "ratio_B1_G1": aB1 / aG1, "ratio_B2_G1": aB2 / aG1,
            "max_energy_drift": max(max(v["energy_rel_drift"] for v in res.values()), ant["energy_rel_drift"]),
            "anti_traj": (ant["y_traj"] - y0_s).tolist(),
        }

    # --- B2b: PRIMARY LIVE CONTINUING-CLR GALILEO 3D WEP DROP (L=24, dK/dt != 0) ---
    Ll = L_WEP_LIVE
    y0_l = 0.5 * Ll + WEP_IMPACT_B
    zeros_l = np.zeros(Ll ** 3, dtype=np.float64)
    K_unif_l = np.full(3 * (Ll ** 3), K_inf, dtype=np.float64)
    probes_l, om2_g_l, om2_t_l, m_match_sq_l = _build_wep_probes(lib, Ll, y0_l)
    live_probe_names = ("G1_1ax", "G2_2ax", "G3_100E", "B1_matched", "B2_m4p0")

    def _drop_live_paired(K_bowl: np.ndarray, pname: str, blk: int,
                          dt: float = WEP_DT, n_steps: int = WEP_NSTEPS,
                          clr_stride: int = WEP_LIVE_CLR_STRIDE) -> dict[str, Any]:
        psi, p_sin, m0sq = probes_l[pname]
        k0, k1 = make_108_philox_key(20, blk)
        trJ_diff = np.zeros(n_steps + 1, dtype=np.float64)
        min_K_v = K_inf
        rms_dk_v = 0.0
        for th_i, p_i in ((psi, zeros_l), (zeros_l, p_sin)):
            yJs, yFs = np.zeros(n_steps + 1, dtype=np.float64), np.zeros(n_steps + 1, dtype=np.float64)
            yJ0, yF0 = np.zeros(n_steps + 1, dtype=np.float64), np.zeros(n_steps + 1, dtype=np.float64)
            H0s, mKs, rms_s = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
            H00, mK0, rms_0 = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
            lib.run_live_galileo_wep_drop_3d(
                Ll, K_bowl.ctypes.data_as(dbl_p), WEP_LIVE_H_SRC,
                th_i.ctypes.data_as(dbl_p), p_i.ctypes.data_as(dbl_p),
                m0sq, y0_l, ops["NEAR_BETA"], K_inf, ops["NEAR_C_INF"],
                dt, n_steps, clr_stride, WEP_LIVE_PRE_SWEEPS, WEP_LIVE_SWEEPS, WEP_LIVE_ETA_DT,
                k0, k1, yJs.ctypes.data_as(dbl_p), yFs.ctypes.data_as(dbl_p),
                ctypes.byref(H0s), ctypes.byref(mKs), ctypes.byref(rms_s),
            )
            lib.run_live_galileo_wep_drop_3d(
                Ll, K_unif_l.ctypes.data_as(dbl_p), 0.0,
                th_i.ctypes.data_as(dbl_p), p_i.ctypes.data_as(dbl_p),
                m0sq, y0_l, ops["NEAR_BETA"], K_inf, ops["NEAR_C_INF"],
                dt, n_steps, clr_stride, WEP_LIVE_PRE_SWEEPS, WEP_LIVE_SWEEPS, WEP_LIVE_ETA_DT,
                k0, k1, yJ0.ctypes.data_as(dbl_p), yF0.ctypes.data_as(dbl_p),
                ctypes.byref(H00), ctypes.byref(mK0), ctypes.byref(rms_0),
            )
            trJ_diff += 0.5 * (yJs - yJ0)
            min_K_v = min(min_K_v, float(mKs.value), float(mK0.value))
            rms_dk_v = max(rms_dk_v, float(rms_s.value))
        fit_st = int(round(WEP_FIT_STEPS * (WEP_DT / dt)))
        return {
            "accel_J": fit_early_free_fall_accel(trJ_diff, dt, fit_st),
            "yJ_traj": trJ_diff,
            "min_K": float(min_K_v),
            "rms_dK_step": float(rms_dk_v),
        }

    def run_live_blk(b: int) -> dict[str, Any]:
        K_bowl = np.ascontiguousarray(K_inf - shift_dK_to_center_3d(dK_blocks[b]), dtype=np.float64)
        res = {pn: _drop_live_paired(K_bowl, pn, b) for pn in live_probe_names}
        aG1, aG2, aG3 = res["G1_1ax"]["accel_J"], res["G2_2ax"]["accel_J"], res["G3_100E"]["accel_J"]
        aBm, aB2 = res["B1_matched"]["accel_J"], res["B2_m4p0"]["accel_J"]
        return {
            "block": b,
            "a_G1": aG1, "a_G2": aG2, "a_G3": aG3, "a_Bm": aBm, "a_B2": aB2,
            "eta_G1_G2": eotvos_param(aG1, aG2),
            "eta_G1_G3": eotvos_param(aG1, aG3),
            "eta_G2_Bm": eotvos_param(aG2, aBm),
            "eta_G1_Bm": eotvos_param(aG1, aBm),
            "eta_G1_B2": eotvos_param(aG1, aB2),
            "ratio_Bm_G1": aBm / aG1,
            "ratio_B2_G1": aB2 / aG1,
            "min_K": float(min(v["min_K"] for v in res.values())),
            "rms_dK_step": float(max(v["rms_dK_step"] for v in res.values())),
            "trajs": {pn: res[pn]["yJ_traj"].tolist() for pn in live_probe_names},
        }

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        stat_all = list(ex.map(run_stat_blk, range(n_blocks)))
        live_all = list(ex.map(run_live_blk, range(n_blocks)))

    # Step-halving checks on block 0 (both stationary B2a and live continuing-CLR B2b)
    K_liv0 = embed_dK_map_periodic_3d(L_src, K_inf, dK_blocks[0], Ls, WEP_R_CUT, sign=+1.0)
    sh_s_g1 = _drop_stat(K_liv0, "G1_1ax", dt=0.5 * WEP_DT, n_steps=2 * WEP_NSTEPS)
    sh_s_bm = _drop_stat(K_liv0, "B1_matched", dt=0.5 * WEP_DT, n_steps=2 * WEP_NSTEPS)
    K_bowl0 = np.ascontiguousarray(K_inf - shift_dK_to_center_3d(dK_blocks[0]), dtype=np.float64)
    sh_l_g1 = _drop_live_paired(K_bowl0, "G1_1ax", 0, dt=0.5 * WEP_DT, n_steps=2 * WEP_NSTEPS, clr_stride=2 * WEP_LIVE_CLR_STRIDE)

    sh_rel_s_g1 = abs(sh_s_g1["accel"] - stat_all[0]["a_G1"]) / (abs(stat_all[0]["a_G1"]) + 1e-30)
    sh_rel_s_bm = abs(sh_s_bm["accel"] - stat_all[0]["a_Bm"]) / (abs(stat_all[0]["a_Bm"]) + 1e-30)
    sh_rel_l_g1 = abs(sh_l_g1["accel_J"] - live_all[0]["a_G1"]) / (abs(live_all[0]["a_G1"]) + 1e-30)

    mean_live_trajs = {pn: np.mean([r["trajs"][pn] for r in live_all], axis=0).tolist() for pn in live_probe_names}
    mean_anti_traj = np.mean([r["anti_traj"] for r in stat_all], axis=0).tolist()
    stat_rows = [{k: v for k, v in r.items() if k != "anti_traj"} for r in stat_all]
    live_rows = [{k: v for k, v in r.items() if k != "trajs"} for r in live_all]

    om_g1 = om2_g_l["G1_1ax"]
    pred_ratio_Bm = om_g1 / (om_g1 + m_match_sq_l)
    pred_ratio_B2 = om_g1 / (om_g1 + WEP_BARE_M2 ** 2)
    pred_eta_Bm = (2.0 * m_match_sq_l) / (2.0 * om_g1 + m_match_sq_l)
    pred_eta_B2 = (2.0 * WEP_BARE_M2 ** 2) / (2.0 * om_g1 + WEP_BARE_M2 ** 2)

    laG1 = np.array([r["a_G1"] for r in live_rows])
    laG2 = np.array([r["a_G2"] for r in live_rows])
    laG3 = np.array([r["a_G3"] for r in live_rows])
    laBm = np.array([r["a_Bm"] for r in live_rows])
    laB2 = np.array([r["a_B2"] for r in live_rows])
    leta12 = np.array([r["eta_G1_G2"] for r in live_rows])
    leta13 = np.array([r["eta_G1_G3"] for r in live_rows])
    leta2Bm = np.array([r["eta_G2_Bm"] for r in live_rows])
    lratBm = np.array([r["ratio_Bm_G1"] for r in live_rows])
    lratB2 = np.array([r["ratio_B2_G1"] for r in live_rows])

    saAnt = np.array([r["a_anti_G1"] for r in stat_rows])
    sratBm = np.array([r["ratio_Bm_G1"] for r in stat_rows])
    sratB2 = np.array([r["ratio_B2_G1"] for r in stat_rows])

    return {
        "elapsed_s": time.perf_counter() - t0,
        "params": {
            "L_stat": Ls, "L_live": Ll, "b": WEP_IMPACT_B, "sigma_xz": WEP_SIGMA_XZ, "sigma_y": WEP_SIGMA_Y,
            "dt": WEP_DT, "n_steps": WEP_NSTEPS, "live_clr_stride": WEP_LIVE_CLR_STRIDE,
            "live_sweeps": WEP_LIVE_SWEEPS, "live_eta_dt": WEP_LIVE_ETA_DT, "live_h_src": WEP_LIVE_H_SRC,
            "m_matched_sq_live": m_match_sq_l, "m_matched_sq_stat": m_match_sq_s, "bare_m2": WEP_BARE_M2,
        },
        "omega_sq_geom_live": om2_g_l,
        "omega_sq_tot_live": om2_t_l,
        "mass_ratio_G2_over_G1": math.sqrt(om2_t_l["G2_2ax"] / om2_t_l["G1_1ax"]),
        "freq_match_err_G2_vs_Bm": abs(om2_t_l["G2_2ax"] - om2_t_l["B1_matched"]),
        "mod108_predictions": {
            "pred_ratio_Bm_over_G1": pred_ratio_Bm,
            "pred_ratio_B2_over_G1": pred_ratio_B2,
            "pred_eta_G1_Bm": pred_eta_Bm,
            "pred_eta_G1_B2": pred_eta_B2,
        },
        "controls": {
            "frozen_stationary_centered": frozen_controls,
            "local_core_only_G1_accel": local_core_g1["accel"],
        },
        "live_blocks": live_rows,
        "stationary_blocks": stat_rows,
        "mean_live_trajs": mean_live_trajs,
        "mean_anti_traj": mean_anti_traj,
        "summaries": {
            "live_G1_inward_fall": exact_sign_summary(-laG1),
            "live_G2_inward_fall": exact_sign_summary(-laG2),
            "live_G3_inward_fall": exact_sign_summary(-laG3),
            "stat_anti_well_outward_flip": exact_sign_summary(saAnt),
            "live_Bm_strictly_slower_than_G1": exact_sign_summary(np.abs(laG1) - np.abs(laBm)),
            "live_B2_strictly_slower_than_Bm": exact_sign_summary(np.abs(laBm) - np.abs(laB2)),
            "live_eta_G1_G2_below_0p08": exact_sign_summary(0.08 - leta12),
            "live_eta_G2_Bm_gt_5x_eta_G1_G2": exact_sign_summary(leta2Bm - 5.0 * leta12),
            "live_mean_eta_G1_G2": float(np.mean(leta12)),
            "live_mean_eta_G1_G3": float(np.mean(leta13)),
            "live_mean_eta_G2_Bm": float(np.mean(leta2Bm)),
            "live_mean_ratio_Bm_G1": float(np.mean(lratBm)),
            "live_mean_ratio_B2_G1": float(np.mean(lratB2)),
            "live_abs_err_ratio_Bm_vs_mod108": abs(float(np.mean(lratBm)) - pred_ratio_Bm),
            "live_abs_err_ratio_B2_vs_mod108": abs(float(np.mean(lratB2)) - pred_ratio_B2),
            "stat_mean_ratio_Bm_G1": float(np.mean(sratBm)),
            "stat_mean_ratio_B2_G1": float(np.mean(sratB2)),
            "stat_abs_err_ratio_Bm_vs_mod108": abs(float(np.mean(sratBm)) - pred_ratio_Bm),
            "stat_abs_err_ratio_B2_vs_mod108": abs(float(np.mean(sratB2)) - pred_ratio_B2),
        },
        "diagnostics": {
            "max_stat_energy_drift": float(max(r["max_energy_drift"] for r in stat_rows)),
            "min_K_live_wep": float(min(r["min_K"] for r in live_rows)),
            "mean_live_rms_dK_step": float(np.mean([r["rms_dK_step"] for r in live_rows])),
            "step_halving_rel_stat_G1": float(sh_rel_s_g1),
            "step_halving_rel_stat_Bm": float(sh_rel_s_bm),
            "step_halving_rel_live_G1": float(sh_rel_l_g1),
        },
    }


# ==============================================================================
# PART B3 — DIRECT-ALIGNMENT CONSERVED-BUDGET SUB-FOLD RESCUE (H4)
# ==============================================================================

def run_b3_conserved_budget(lib: ctypes.CDLL, ops: dict[str, float], n_seeds: int) -> dict[str, Any]:
    t0 = time.perf_counter()
    dbl_p = ctypes.POINTER(ctypes.c_double)

    regimes = [
        {"name": "far_t1p20",      "beta": ops["FAR_BETA"],  "K_inf": ops["FAR_K_INF"]},
        {"name": "near_t0p96",     "beta": ops["NEAR_BETA"], "K_inf": ops["NEAR_K_INF"]},
        {"name": "subfold_b0p695", "beta": B3_SUBFOLD_BETA,  "K_inf": ops["NEAR_K_INF"]},
    ]

    def _run_paired(L: int, cb: int, reg: dict[str, Any], seed_idx: int) -> dict[str, Any]:
        # Exact matched CRN stream across unconstrained (cb=0) and conserved-budget (cb=1)!
        stage_id = 30 + (0 if L == 12 else 1)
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
    # L=16 runs BOTH far_t1p20 AND subfold_b0p695 for both arms (matched CRN)
    tasks_L16 = [(16, cb, reg, s) for cb in (0, 1) for reg in (regimes[0], regimes[2]) for s in range(min(4, n_seeds))]

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        rows_L12 = list(ex.map(lambda a: _run_paired(*a), tasks_L12))
        rows_L16 = list(ex.map(lambda a: _run_paired(*a), tasks_L16))

    by_key12: dict[tuple[int, str], list[dict[str, Any]]] = {}
    for r in rows_L12:
        by_key12.setdefault((int(r["conserve_budget"]), r["regime"]), []).append(r)

    regime_summary: dict[str, Any] = {}
    for reg in regimes:
        rn = reg["name"]
        unc = sorted(by_key12[(0, rn)], key=lambda x: x["seed"])
        con = sorted(by_key12[(1, rn)], key=lambda x: x["seed"])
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

    unc_sub = sorted(by_key12[(0, "subfold_b0p695")], key=lambda x: x["seed"])
    con_sub = sorted(by_key12[(1, "subfold_b0p695")], key=lambda x: x["seed"])
    unc_far = sorted(by_key12[(0, "far_t1p20")], key=lambda x: x["seed"])
    con_far = sorted(by_key12[(1, "far_t1p20")], key=lambda x: x["seed"])

    rescue_margin = np.array([c["min_K"] - u["min_K"] for c, u in zip(con_sub, unc_sub)], dtype=np.float64)
    pot_vs_unc_far = np.array([c["pot_drop_1_3_vs_far"] - f["pot_drop_1_3_vs_far"] for c, f in zip(con_sub, unc_far)], dtype=np.float64)
    pot_vs_con_far = np.array([c["pot_drop_1_3_vs_far"] - f["pot_drop_1_3_vs_far"] for c, f in zip(con_sub, con_far)], dtype=np.float64)

    # L=16 matched comparison
    l16_con_sub = sorted([r for r in rows_L16 if r["conserve_budget"] and r["regime"] == "subfold_b0p695"], key=lambda x: x["seed"])
    l16_unc_sub = sorted([r for r in rows_L16 if (not r["conserve_budget"]) and r["regime"] == "subfold_b0p695"], key=lambda x: x["seed"])
    l16_unc_far = sorted([r for r in rows_L16 if (not r["conserve_budget"]) and r["regime"] == "far_t1p20"], key=lambda x: x["seed"])
    l16_con_far = sorted([r for r in rows_L16 if r["conserve_budget"] and r["regime"] == "far_t1p20"], key=lambda x: x["seed"])
    l16_pot_vs_unc = np.array([c["pot_drop_1_3_vs_far"] - f["pot_drop_1_3_vs_far"] for c, f in zip(l16_con_sub, l16_unc_far)], dtype=np.float64)
    l16_pot_vs_con = np.array([c["pot_drop_1_3_vs_far"] - f["pot_drop_1_3_vs_far"] for c, f in zip(l16_con_sub, l16_con_far)], dtype=np.float64)

    return {
        "elapsed_s": time.perf_counter() - t0,
        "scope_note": "Audits finite-box conserved-budget anti-collapse rescue and exterior potential deepening across the spinodal fold; continuum 1/r radial scaling and localized horizon trapping are reserved for Rung 2.14 (EXP-LP-109).",
        "L12_regime_summary": regime_summary,
        "L16_summary": {
            "unconstrained_subfold_alive_frac": float(np.mean([not x["collapsed"] for x in l16_unc_sub])),
            "conserved_subfold_alive_frac": float(np.mean([not x["collapsed"] for x in l16_con_sub])),
            "unconstrained_far_mean_pot_drop": float(np.mean([x["pot_drop_1_3_vs_far"] for x in l16_unc_far])),
            "conserved_far_mean_pot_drop": float(np.mean([x["pot_drop_1_3_vs_far"] for x in l16_con_far])),
            "conserved_subfold_mean_pot_drop": float(np.mean([x["pot_drop_1_3_vs_far"] for x in l16_con_sub])),
            "conserved_subfold_gt_unconstrained_far_wins": int(np.sum(l16_pot_vs_unc > 0.0)),
            "conserved_subfold_gt_conserved_far_wins": int(np.sum(l16_pot_vs_con > 0.0)),
            "n_seeds": len(l16_con_sub),
        },
        "L12_rows": rows_L12,
        "L16_rows": rows_L16,
        "summaries": {
            "subfold_b0p695_rescue_minK": exact_sign_summary(rescue_margin),
            "subfold_b0p695_pot_drop_exceeds_unconstrained_far": exact_sign_summary(pot_vs_unc_far),
            "subfold_b0p695_pot_drop_exceeds_conserved_far": exact_sign_summary(pot_vs_con_far),
        },
        "diagnostics": {
            "min_K_conserved_all": float(min(r["min_K"] for r in (rows_L12 + rows_L16) if r["conserve_budget"])),
            "max_budget_meanK_dev": float(max(abs(r["mean_K_final"] - r["K_inf"]) for r in (rows_L12 + rows_L16) if r["conserve_budget"])),
        },
    }


# ==============================================================================
# HYPOTHESIS COURT & G8 SERIALIZED RELOAD
# ==============================================================================

def evaluate_primary_court(b1: dict[str, Any], b2: dict[str, Any], b3: dict[str, Any]) -> dict[str, Any]:
    s1 = b1["summaries"]
    p_H1 = max(
        s1["dJ_inward_vs_frozen"]["p_sign_exact_one_sided"],
        s1["dJ_inward_vs_local_clr_raw"]["p_sign_exact_one_sided"],
        s1["dJ_inward_vs_local_clr_diag"]["p_sign_exact_one_sided"],
        s1["dJ_inward_vs_local_clr_unif"]["p_sign_exact_one_sided"],
        s1["dJ_body_A_inward"]["p_sign_exact_one_sided"],
        s1["dJ_body_B_inward"]["p_sign_exact_one_sided"],
        s1["flat_inward_vs_local_clr_unif"]["p_sign_exact_one_sided"],
    )
    p_H2 = max(
        s1["asym_PA_exceeds_local_unif"]["p_sign_exact_one_sided"],
        s1["asym_PB_exceeds_local_unif"]["p_sign_exact_one_sided"],
        s1["asym_lighter_deflects_more_dJ"]["p_sign_exact_one_sided"],
        s1["asym_p_imbalance_below_0p50"]["p_sign_exact_one_sided"],
    )
    s2 = b2["summaries"]
    p_H3 = max(
        s2["live_G1_inward_fall"]["p_sign_exact_one_sided"],
        s2["live_G2_inward_fall"]["p_sign_exact_one_sided"],
        s2["live_G3_inward_fall"]["p_sign_exact_one_sided"],
        s2["stat_anti_well_outward_flip"]["p_sign_exact_one_sided"],
        s2["live_eta_G1_G2_below_0p08"]["p_sign_exact_one_sided"],
        s2["live_Bm_strictly_slower_than_G1"]["p_sign_exact_one_sided"],
        s2["live_B2_strictly_slower_than_Bm"]["p_sign_exact_one_sided"],
        s2["live_eta_G2_Bm_gt_5x_eta_G1_G2"]["p_sign_exact_one_sided"],
    )
    s3 = b3["summaries"]
    p_H4 = max(
        s3["subfold_b0p695_rescue_minK"]["p_sign_exact_one_sided"],
        s3["subfold_b0p695_pot_drop_exceeds_unconstrained_far"]["p_sign_exact_one_sided"],
        s3["subfold_b0p695_pot_drop_exceeds_conserved_far"]["p_sign_exact_one_sided"],
    )

    raw_p = {
        "H1_unpinned_two_body_poynting": p_H1,
        "H2_poynting_reciprocity_and_hierarchy": p_H2,
        "H3_live_continuing_clr_galileo_wep": p_H3,
        "H4_conserved_budget_rescue_and_deepening": p_H4,
    }
    adj_p = holm_adjust(raw_p)
    verdicts = {k: bool(adj_p[k] < 0.05) for k in raw_p}
    return {"raw_p_iut": raw_p, "holm_p": adj_p, "pass": verdicts, "all_pass": all(verdicts.values())}


def run_g8_serialized_reload(json_path: Path) -> dict[str, Any]:
    data = json.loads(json_path.read_text())
    b1 = data["parts"]["b1_unpinned_two_body"]
    b2 = data["parts"]["b2_galileo_wep"]
    b3 = data["parts"]["b3_conserved_budget"]

    c1 = b1["controls"]
    dJ_arr = np.array([r["dJ_inward"] for r in b1["symmetric_blocks"]], dtype=np.float64)
    dJA_arr = np.array([r["dJA"] for r in b1["symmetric_blocks"]], dtype=np.float64)
    dJB_arr = np.array([r["dJB"] for r in b1["symmetric_blocks"]], dtype=np.float64)
    flat_arr = np.array([r["dd_flat_inward"] for r in b1["symmetric_blocks"]], dtype=np.float64)

    p1 = max(
        exact_sign_summary(dJ_arr - c1["frozen"]["dJ_inward"])["p_sign_exact_one_sided"],
        exact_sign_summary(dJ_arr - c1["local_clr_raw"]["dJ_inward"])["p_sign_exact_one_sided"],
        exact_sign_summary(dJ_arr - c1["local_clr_diag"]["dJ_inward"])["p_sign_exact_one_sided"],
        exact_sign_summary(dJ_arr - c1["local_clr_unif"]["dJ_inward"])["p_sign_exact_one_sided"],
        exact_sign_summary(dJA_arr)["p_sign_exact_one_sided"],
        exact_sign_summary(-dJB_arr)["p_sign_exact_one_sided"],
        exact_sign_summary(flat_arr - c1["local_clr_unif"]["dd_flat_inward"])["p_sign_exact_one_sided"],
    )

    as_PA = np.array([r["PA"] for r in b1["asymmetric_blocks"]], dtype=np.float64)
    as_PB = np.array([r["PB"] for r in b1["asymmetric_blocks"]], dtype=np.float64)
    as_dJA = np.array([r["dJA"] for r in b1["asymmetric_blocks"]], dtype=np.float64)
    as_dJB = np.array([r["dJB"] for r in b1["asymmetric_blocks"]], dtype=np.float64)
    as_pimb = np.array([r["p_imbalance"] for r in b1["asymmetric_blocks"]], dtype=np.float64)
    p2 = max(
        exact_sign_summary(as_PA - c1["asym_local_clr_unif"]["PA"])["p_sign_exact_one_sided"],
        exact_sign_summary((-as_PB) - (-c1["asym_local_clr_unif"]["PB"]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.abs(as_dJA) - np.abs(as_dJB))["p_sign_exact_one_sided"],
        exact_sign_summary(0.50 - as_pimb)["p_sign_exact_one_sided"],
    )

    laG1 = np.array([r["a_G1"] for r in b2["live_blocks"]], dtype=np.float64)
    laG2 = np.array([r["a_G2"] for r in b2["live_blocks"]], dtype=np.float64)
    laG3 = np.array([r["a_G3"] for r in b2["live_blocks"]], dtype=np.float64)
    laBm = np.array([r["a_Bm"] for r in b2["live_blocks"]], dtype=np.float64)
    laB2 = np.array([r["a_B2"] for r in b2["live_blocks"]], dtype=np.float64)
    leta12 = np.array([r["eta_G1_G2"] for r in b2["live_blocks"]], dtype=np.float64)
    leta2Bm = np.array([r["eta_G2_Bm"] for r in b2["live_blocks"]], dtype=np.float64)
    saAnt = np.array([r["a_anti_G1"] for r in b2["stationary_blocks"]], dtype=np.float64)
    p3 = max(
        exact_sign_summary(-laG1)["p_sign_exact_one_sided"],
        exact_sign_summary(-laG2)["p_sign_exact_one_sided"],
        exact_sign_summary(-laG3)["p_sign_exact_one_sided"],
        exact_sign_summary(saAnt)["p_sign_exact_one_sided"],
        exact_sign_summary(0.08 - leta12)["p_sign_exact_one_sided"],
        exact_sign_summary(np.abs(laG1) - np.abs(laBm))["p_sign_exact_one_sided"],
        exact_sign_summary(np.abs(laBm) - np.abs(laB2))["p_sign_exact_one_sided"],
        exact_sign_summary(leta2Bm - 5.0 * leta12)["p_sign_exact_one_sided"],
    )

    unc_sub = sorted([r for r in b3["L12_rows"] if (not r["conserve_budget"]) and r["regime"] == "subfold_b0p695"], key=lambda x: x["seed"])
    con_sub = sorted([r for r in b3["L12_rows"] if r["conserve_budget"] and r["regime"] == "subfold_b0p695"], key=lambda x: x["seed"])
    unc_far = sorted([r for r in b3["L12_rows"] if (not r["conserve_budget"]) and r["regime"] == "far_t1p20"], key=lambda x: x["seed"])
    con_far = sorted([r for r in b3["L12_rows"] if r["conserve_budget"] and r["regime"] == "far_t1p20"], key=lambda x: x["seed"])
    p4 = max(
        exact_sign_summary(np.array([c["min_K"] - u["min_K"] for c, u in zip(con_sub, unc_sub)]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([c["pot_drop_1_3_vs_far"] - f["pot_drop_1_3_vs_far"] for c, f in zip(con_sub, unc_far)]))["p_sign_exact_one_sided"],
        exact_sign_summary(np.array([c["pot_drop_1_3_vs_far"] - f["pot_drop_1_3_vs_far"] for c, f in zip(con_sub, con_far)]))["p_sign_exact_one_sided"],
    )

    re_holm = holm_adjust({
        "H1_unpinned_two_body_poynting": p1,
        "H2_poynting_reciprocity_and_hierarchy": p2,
        "H3_live_continuing_clr_galileo_wep": p3,
        "H4_conserved_budget_rescue_and_deepening": p4,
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

    fig, axes = plt.subplots(2, 2, figsize=(13.8, 9.4), dpi=180)
    fig.patch.set_facecolor("white")

    # Panel A: Work-Separated Poynting Inward Energy-Current Transport
    ax = axes[0, 0]
    ts1 = np.arange(len(b1["mean_dJ_inw_traj"])) * TWOBODY_DT
    ax.plot(ts1, b1["mean_dJ_inw_traj"], color="#0b6e4f", lw=2.5, label="Living Ch A: 3D XY + CliffordCLR (W = I)")
    ax.plot(ts1, b1["controls"]["living_chB_star"]["dJ_inw_traj"], color="#0284c7", ls="-.", lw=2.0,
            label="Living Ch B: Touching-Star CliffordCLR")
    ax.plot(ts1, b1["controls"]["local_clr_unif"]["dJ_inw_traj"], color="#d97706", ls=":", lw=2.0,
            label="Uniform-Gain Local-CLR (strongest local null)")
    ax.plot(ts1, b1["controls"]["local_clr_diag"]["dJ_inw_traj"], color="#dc2626", ls="--", lw=1.6,
            label="Matched Local-CLR-Diag (χ_diag, P_off = 0)")
    ax.axhline(0.0, color="#555555", ls="--", lw=1.2, label="Frozen Control (dK/dt = 0)")
    ax.set_title("A. Unpinned Two-Body Poynting Transport Δy_J (dK/dt ≠ 0)", fontweight="bold")
    ax.set_xlabel("Time t (lattice units)")
    ax.set_ylabel("Mutual Inward Poynting Transport Δy_J  (> 0 = Attraction)")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=7.6, frameon=True)

    # Panel B: Asymmetric 1:2 Poynting Momentum Exchange
    ax = axes[0, 1]
    ab = b1["asymmetric_blocks"]
    idx = np.arange(len(ab))
    PA = [r["PA"] for r in ab]
    PB = [r["PB"] for r in ab]
    ax.bar(idx - 0.18, PA, width=0.35, color="#0ea5e9", label="Lighter Body A (1× E): Poynting Impulse P_A > 0")
    ax.bar(idx + 0.18, PB, width=0.35, color="#ef4444", label="Heavier Body B (2× E): Poynting Impulse P_B < 0")
    ax.axhline(b1["controls"]["asym_local_clr_unif"]["PA"], color="#d97706", ls=":", lw=1.4, label="Uniform-Gain Local-CLR P_A / P_B")
    ax.axhline(b1["controls"]["asym_local_clr_unif"]["PB"], color="#d97706", ls=":", lw=1.4)
    ax.axhline(0.0, color="#222222", lw=0.9)
    ax.set_title("B. 1:2 Asymmetric Poynting Momentum Exchange (Ch A)", fontweight="bold")
    ax.set_xlabel("Independent Paired-CRN Block")
    ax.set_ylabel("Integrated Poynting Impulse P_y")
    ax.grid(alpha=0.25, axis="y")
    ax.legend(fontsize=7.8, frameon=True)

    # Panel C: Live Continuing-CLR Galileo 3D WEP Drops (dK/dt != 0)
    ax = axes[1, 0]
    ts2 = np.arange(len(b2["mean_live_trajs"]["G1_1ax"])) * WEP_DT
    ax.plot(ts2, b2["mean_live_trajs"]["G1_1ax"], color="#0b6e4f", lw=2.6, label="G1 1-Axis Geometric (live dK/dt ≠ 0)")
    ax.plot(ts2, b2["mean_live_trajs"]["G2_2ax"], color="#10b981", ls="--", lw=2.2, label="G2 2-Axis Geometric (1.38× mass)")
    ax.plot(ts2, b2["mean_live_trajs"]["G3_100E"], color="#047857", ls=":", lw=2.2, label="G3 100× Energy Geometric")
    ax.plot(ts2, b2["mean_live_trajs"]["B1_matched"], color="#f59e0b", lw=2.3, label="B1 Freq-Matched Bare Mass (ω == ω_G2)")
    ax.plot(ts2, b2["mean_live_trajs"]["B2_m4p0"], color="#dc2626", lw=2.2, label="B2 Heavy Bare Mass (m0 = 4)")
    ax.plot(ts2, b2["mean_anti_traj"], color="#7c3aed", ls="-.", lw=1.7, label="Anti-Well Outward Flip (B2a)")
    ax.axhline(0.0, color="#666666", lw=0.9, ls="--")
    ax.set_title("C. Live Continuing-CLR Galileo 3D WEP Drop (dK/dt ≠ 0)", fontweight="bold")
    ax.set_xlabel("Drop Time t")
    ax.set_ylabel("Poynting Displacement Δy_J(t)  (< 0 = Toward Source)")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=7.5, frameon=True, loc="upper left")

    # Panel D: Conserved-Budget Spinodal Rescue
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
    ax.set_title("D. Conserved-Budget Anti-Collapse Across Spinodal Fold", fontweight="bold")
    ax.set_ylabel("Minimum Bond Coupling min(K_e)")
    ax.grid(alpha=0.25, axis="y")
    ax.legend(fontsize=8.0, frameon=True)

    fig.suptitle("EXP-LP-108 (Rung 2.13 R2) — Living Two-Body Poynting Attraction, Live Continuing-CLR WEP & Conserved-Budget Rescue",
                 fontsize=12.6, fontweight="bold", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=180)
    plt.close(fig)


# ==============================================================================
# MAIN DRIVER
# ==============================================================================

def main() -> int:
    global ACTIVE_PHILOX_NS
    parser = argparse.ArgumentParser(description="EXP-LP-108 (R2) Rung 2.13 Living Two-Body, Live WEP & Conserved-Budget Suite")
    parser.add_argument("--pilot", action="store_true", help="Fast 4-block pilot using disjoint namespace 0x213E")
    parser.add_argument("--allow-dirty", action="store_true", help="Allow dirty git tree (pilot only)")
    args = parser.parse_args()

    ACTIVE_PHILOX_NS = PHILOX_108_PILOT_NS if args.pilot else PHILOX_108_CONFIRMATORY_NS
    t_start = time.perf_counter()
    n_blk = 4 if args.pilot else N_BLOCKS
    print(f"[EXP-LP-108 R2] Starting ({'PILOT n=4 ns=0x213E' if args.pilot else f'CONFIRMATORY n={n_blk} ns=0x213B'})...", flush=True)

    ops = load_107a_operating_points()
    b0 = run_b0_fixtures(allow_dirty=(args.allow_dirty or args.pilot), ops=ops)
    print(f"  [B0] G1_fixtures={b0['G1_fixtures_ok']} G2_mp55={b0['G2_pass']} dirty={b0['git_dirty']} "
          f"chi_diag={ops['CHI_DIAG']:.5f} chi_unif={ops['CHI_UNIF']:.5f} ({b0['elapsed_s']:.2f}s)", flush=True)

    lib = compile_c99_engine()
    b1 = run_b1_unpinned_two_body(lib, ops, n_blk)
    s1 = b1["summaries"]
    print(f"  [B1] ChA Poynting dJ={s1['dJ_inward_vs_frozen']['mean']:+.4e} "
          f"(vs LocU: {s1['dJ_inward_vs_local_clr_unif']['n_pos']}/{n_blk}, LocU/Liv={s1['locU_over_living_dJ_ratio']:.3f}, "
          f"flat vs LocU: {s1['flat_inward_vs_local_clr_unif']['n_pos']}/{n_blk}, minK={b1['diagnostics']['min_K_all_living']:.3f}, "
          f"wbal={b1['diagnostics']['max_work_balance_err_norm']:.2e}, cont={b1['diagnostics']['max_continuity_rel_err']:.2e}) | "
          f"Asym PA={s1['asym_mean_PA']:+.3e} PB={s1['asym_mean_PB']:+.3e} ens_imb={s1['asym_ensemble_p_imbalance']:.3f} "
          f"blk_imb<0.5:{s1['asym_p_imbalance_below_0p50']['n_pos']}/{n_blk} ({b1['elapsed_s']:.1f}s)", flush=True)

    b2 = run_b2_galileo_wep(lib, ops, n_blk)
    s2 = b2["summaries"]
    print(f"  [B2] LIVE Continuing-CLR WEP (dK/dt!=0): G1={-s2['live_G1_inward_fall']['mean']:+.4e}, "
          f"G2={-s2['live_G2_inward_fall']['mean']:+.4e}, eta(G1,G2)={s2['live_mean_eta_G1_G2']:.4f}, "
          f"eta(G1,G3)={s2['live_mean_eta_G1_G3']:.7f}, eta(G2,Bm)={s2['live_mean_eta_G2_Bm']:.4f}, "
          f"Bm/G1={s2['live_mean_ratio_Bm_G1']:.4f} (Mod108={b2['mod108_predictions']['pred_ratio_Bm_over_G1']:.4f}), "
          f"B2/G1={s2['live_mean_ratio_B2_G1']:.4f} (Mod108={b2['mod108_predictions']['pred_ratio_B2_over_G1']:.4f}), "
          f"maxFrz={max(abs(v['accel']) for v in b2['controls']['frozen_stationary_centered'].values()):.2e} ({b2['elapsed_s']:.1f}s)", flush=True)

    b3 = run_b3_conserved_budget(lib, ops, n_blk)
    rs = b3["L12_regime_summary"]
    l16 = b3["L16_summary"]
    print(f"  [B3] Conserved-Budget L=12 subfold(0.695): unc_alive={rs['subfold_b0p695']['unconstrained_alive_frac']:.2f} "
          f"vs con_alive={rs['subfold_b0p695']['conserved_alive_frac']:.2f} (minK={rs['subfold_b0p695']['conserved_mean_minK']:.3f}, "
          f"pot_drop: unc_far={rs['far_t1p20']['unconstrained_mean_pot_drop']:.5f}, con_far={rs['far_t1p20']['conserved_mean_pot_drop']:.5f} "
          f"-> con_sub={rs['subfold_b0p695']['conserved_mean_pot_drop']:.5f}) | "
          f"L=16 rescue={l16['conserved_subfold_alive_frac']:.2f}/{l16['unconstrained_subfold_alive_frac']:.2f} "
          f"pot>uncFar={l16['conserved_subfold_gt_unconstrained_far_wins']}/{l16['n_seeds']} ({b3['elapsed_s']:.1f}s)", flush=True)

    b4 = evaluate_primary_court(b1, b2, b3)
    print(f"  [B4] Primary Court Holm-p: {b4['holm_p']} -> all_pass={b4['all_pass']}", flush=True)

    gates = {
        "G1_clean_digests_disjoint_philox_and_replay": bool(
            b0["G1_fixtures_ok"] and (b1["diagnostics"]["deterministic_replay_diff"] == 0.0)
        ),
        "G2_mp55_mod108_analytical_fixtures": bool(b0["G2_pass"]),
        "G3_symplectic_energy_work_balance_and_continuity": bool(
            (b2["diagnostics"]["max_stat_energy_drift"] < 1e-3) and
            (b1["diagnostics"]["max_work_balance_err_norm"] < 1e-4) and
            (b1["diagnostics"]["max_continuity_rel_err"] < 0.05)
        ),
        "G4_matched_arms_alive_and_exact_zero_frozen": bool(
            (b1["diagnostics"]["min_K_all_living"] > 0.60) and
            (b2["diagnostics"]["min_K_live_wep"] > 0.60) and
            (b3["diagnostics"]["min_K_conserved_all"] > 0.60) and
            (abs(b1["controls"]["frozen"]["dJ_inward"]) < 1e-14) and
            (abs(b1["controls"]["frozen"]["dd_flat_inward"]) < 1e-14) and
            (all(abs(v["accel"]) < 1e-14 for v in b2["controls"]["frozen_stationary_centered"].values()))
        ),
        "G5_step_halving_chB_impulse_balance_and_single_field": bool(
            (b1["diagnostics"]["step_halving_rel_diff"] < 0.05) and
            (b2["diagnostics"]["step_halving_rel_stat_G1"] < 0.05) and
            (b2["diagnostics"]["step_halving_rel_stat_Bm"] < 0.05) and
            (b2["diagnostics"]["step_halving_rel_live_G1"] < 0.05) and
            (b1["diagnostics"]["chB_over_local_raw_dJ_ratio"] > 1.0) and
            (b1["diagnostics"]["chB_weak_field_p_imb_monotone"]) and
            (s1["asym_ensemble_p_imbalance"] < 0.15) and
            (s1["single_field_dJ_vs_frozen"]["n_pos"] == s1["single_field_dJ_vs_frozen"]["n"]) and
            (s1["single_field_dJ_vs_local_unif"]["n_pos"] == s1["single_field_dJ_vs_local_unif"]["n"])
        ),
        "G6_mod108_live_and_stat_wep_ratios_and_L16_rescue": bool(
            (s2["live_abs_err_ratio_Bm_vs_mod108"] < 0.02) and
            (s2["live_abs_err_ratio_B2_vs_mod108"] < 0.02) and
            (s2["stat_abs_err_ratio_Bm_vs_mod108"] < 0.02) and
            (s2["stat_abs_err_ratio_B2_vs_mod108"] < 0.02) and
            (l16["conserved_subfold_alive_frac"] == 1.0) and
            (l16["unconstrained_subfold_alive_frac"] == 0.0) and
            (l16["conserved_subfold_gt_unconstrained_far_wins"] == l16["n_seeds"])
        ),
        "G7_primary_hypotheses_H1_to_H4_holm_pass": bool(b4["all_pass"]),
        "G8_serialized_reload_exact_match": False,
    }

    if args.pilot:
        print(f"  [PILOT GATES] {json.dumps(gates, indent=2)}")
        print(f"[EXP-LP-108 R2 PILOT] Finished in {time.perf_counter() - t_start:.2f}s (locked confirmatory untouched).")
        return 0

    payload = {
        "experiment": "EXP-LP-108",
        "revision": "R2_remediated",
        "rung": "2.13",
        "companion_lean_module": "Foundation/Rung2_Matter_3D/LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit.lean",
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(SCRIPT_PATH),
        "total_elapsed_s": time.perf_counter() - t_start,
        "parts": {
            "b0_provenance_and_mod108_fixtures": b0,
            "b1_unpinned_two_body": b1,
            "b2_galileo_wep": b2,
            "b3_conserved_budget": b3,
            "b4_primary_hypotheses_holm": b4,
        },
        "gates": gates,
        "verdict": "PENDING_G8",
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    g8 = run_g8_serialized_reload(OUT_JSON)
    payload["parts"]["b5_g8_serialized_reload"] = g8
    payload["gates"]["G8_serialized_reload_exact_match"] = bool(g8["G8_pass"])
    n_pass = sum(1 for v in payload["gates"].values() if v)
    payload["gates_passed"] = f"{n_pass}/{len(payload['gates'])}"
    payload["verdict"] = "AUDIT_PASS" if all(payload["gates"].values()) else "AUDIT_FAIL"
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    digest = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")
    render_figure(payload, OUT_FIG)

    print(f"[EXP-LP-108 R2 CONFIRMATORY] Verdict={payload['verdict']} ({payload['gates_passed']}) | "
          f"SHA256={digest} | Elapsed={payload['total_elapsed_s']:.2f}s", flush=True)
    for gk, gv in payload["gates"].items():
        print(f"    {gk}: {'PASS' if gv else 'FAIL'}")
    return 0 if payload["verdict"] == "AUDIT_PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
