#!/usr/bin/env python3
"""
HELICITY V3 (2026-07-05) — certify or kill the SUGGESTED observation: the Nelson-Kosterlitz UNIVERSAL
JUMP K_R(T_c^-) = 2/pi located by helicity finite-size scaling AT the reference 2D-XY lattice's own bare
edge (beta_c ~ 1.12).  This is the single remaining measurement of the edge-memory arc's Column B
(CANON_LOCK_2026-07-05.md row D5; v2 left it SUGGESTED, not certified).

Pre-registration: docs/HELICITY_V3_PREREG_2026-07-05.md (FROZEN — the rig REFUSES --run until it is
git-committed clean; the v2 gate mechanism copied verbatim from edge_memory_v2.py:1093-1110).

This rig IMPORTS the FROZEN v2 primitives (edge_memory_v2.py) and DOES NOT FORK them:
  * lattice_neighbors, x_bonds, grad_H_bonds, bond_energy   — the lattice + Langevin gradient
  * run_helicity_cell                                       — the frozen (hot-start) estimator, used ONLY
                                                              for the small-L SANITY smoke leg
  * _interp_cross                                           — piecewise-linear crossing
  * K_BKT (=2/pi), D_FIXED (=1), DT (=0.01), BETA_BKT_LATTICE_REF (=1.12)
The v3 K-reduced Upsilon-tilde estimator arithmetic ( Upsilon_tilde = e1 - beta*Var(I_x)/N ) is asserted
IDENTICAL to edge_memory_v2.py:583-587 by a smoke unit-check (estimator_from_moments vs the inline v2
formula on a fixed random config).

FIXES over v2 (both diagnosed from edge_memory_v2_results.json helicity leg; see prereg §1-2):
  (a) EQUILIBRATION.  v2 under-equilibrated the ordered side at L>=64 (a NEGATIVE Upsilon-tilde cell at
      L=64 beta=1.05; L=96 beta=1.55 stiffness below beta=1.35; r scatter).  v3:
        E1  ORDERED-START annealed init: theta=0 (deep order, ZERO vortices), ramp K DOWN from K_DEEP=4.0
            to beta -> reach the equilibrium dilute vortex gas by gentle creation, not by O(L^2)
            annihilation of a hot-start soup.
        E2  ADAPTIVE burn gated by a MEASURED r-plateau (block-mean order parameter stationary),
            N_BURN_MIN..N_BURN_MAX.
        E3  Upsilon running-mean STATIONARITY GATE per cell (half-split |Upsilon2-Upsilon1| + r-stationary
            + non-negative floor).  A cell that FAILS is CENSORED (dropped, not used).
        E4  3 seeds (was 2).
        E5  helicity ONLY (the memory grid is settled; its whole budget is freed into helicity).
  (b) ANALYSIS.  v2's fragile pairwise adjacent-L curve-crossing choked on noise (g_cross~0.24) and its
      linear-in-1/lnL extrapolation choked to beta_c_inf~1.56 off one under-equilibrated L=96 point.  v3:
        PRIMARY  = Weber-Minnhagen finite-size self-consistency for the jump LOCATION beta_c^WM (robust:
                   uses each size's own monotone curve + the known log(L) correction to 2/pi).
        CORROB   = the per-L universal-line crossing beta*(L) where beta*Upsilon crosses 2/pi (v2 already
                   showed these converging 1.08->1.12); leg-agreement gates "clean".
      Both computed on CENSORED, seed-averaged curves.  Both-way frozen tokens (prereg §2.2):
        JUMP-AT-EDGE-CONFIRMED / JUMP-ELSEWHERE / NO-CLEAN-JUMP (censoring left too few cells = honest fail).

Run:  python3 helicity_v3.py --smoke                        # machinery only (default); NOT the verdict
      python3 helicity_v3.py --run --confirm-verdict        # GATED verdict grid (prereg committed clean)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time
from collections import deque

import numpy as np

# --- IMPORT the FROZEN v2 rig (do not fork) ---------------------------------------------------------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edge_memory_v2 as v2  # noqa: E402
from edge_memory_v2 import (  # noqa: E402
    lattice_neighbors, x_bonds, grad_H_bonds, bond_energy, run_helicity_cell, _interp_cross,
    K_BKT, D_FIXED, DT, BETA_BKT_LATTICE_REF,
)

JUMP_TARGET = K_BKT              # 2/pi = 0.63662... the Nelson-Kosterlitz UNIVERSAL line g = beta*Upsilon.
                                 # [UNIV-2/pi]/[RENORM-Upsilon] — NOT a bare coupling (prereg §0).

# ============================================================================
# FROZEN CONSTANTS (prereg §2.1-2.2)
# ============================================================================
# --- frozen grid ---
HELICITY_L = [32, 48, 64, 96]                                                        # sizes (mandate)
SEEDS = [101, 102, 103]                                                              # 3 seeds (floor)
BETA_GRID = [0.90, 0.95, 1.00, 1.05, 1.08, 1.10, 1.12, 1.14, 1.16, 1.18, 1.20, 1.25, 1.35, 1.50]
                                                                                     # dense in 1.00-1.25

# --- E1 ordered-start annealed init ---
K_DEEP_ORDER = 4.0               # deep-order ramp start coupling (r~0.9; >> beta_c and >> max grid beta)
N_ANNEAL_ORDER = 15_000          # steps to ramp K: K_DEEP -> beta, from theta=0 (zero vortices)

# --- E2 adaptive burn: r-plateau ONLY SIZES the burn (early stop); it is NOT a censor criterion.
#     (calibration 2026-07-05: near criticality r genuinely fluctuates block-to-block, so a hard
#     r-plateau censor wrongly drops WELL-equilibrated ordered cells — beta=1.35 ups_drift=0.001 but
#     block-r never "plateaus". The CENSOR is the Upsilon running-mean stationarity + non-negative floor,
#     per prereg §2.1: "a cell that fails STATIONARITY is CENSORED".) ---
N_BURN_MIN = 20_000
N_BURN_MAX = 60_000
BURN_BLOCK = 2_000               # r-plateau trend is checked once per BURN_BLOCK steps
R_BURN_SAMPLE_EVERY = 20         # r sampled this often inside a burn block (=> 100 r-samples/block)
R_PLATEAU_ABS = 0.01             # early-stop when |mean(last 2 block-r) - mean(prev 2 block-r)| <= this
R_PLATEAU_WIN = 4                # ... over a window of this many blocks (windowed trend, robust to r-noise)

# --- E3 sampling + STATIONARITY GATE (the censor) ---
N_SAMPLES = 3_000                # equilibrium configs into the online Upsilon moments (half-split)
SAMPLE_EVERY = 10                # decorrelation stride
UPS_STAT_TOL = 0.10              # |Upsilon_tilde(2nd half) - Upsilon_tilde(1st half)| <= this => stationary.
                                 # Calibrated (2026-07-05, N=3000): equilibrated NEAR-CROSSING drift <=0.062
                                 # (max at beta=1.05); UNDER-equilibrated hot-start >=0.114 (+ negative). 0.10
                                 # passes equilibrated critical cells, catches gross under-equilibration.
R_STAT_TOL = 0.03                # |r(2nd half)-r(1st half)| tol (RECORDED diagnostic; not a censor criterion)
UPS_NEG_FLOOR = 0.05             # Upsilon_tilde < -this => trapped vortex / unphysical => CENSOR (a leg of
                                 # the stationarity gate: the v2 failure signature was Upsilon_tilde=-0.39)

# --- FROZEN JUMP ADJUDICATOR tolerances (prereg §2.2 Step E) ---
BETA_C_LATTICE = BETA_BKT_LATTICE_REF   # 1.12 — IMPORTED bare square-lattice BKT (Hasenbusch 2005) [BARE-K]
BETA_C_TOL = 0.06                # |beta_c^WM - 1.12| <= this  => "at the edge"
LEG_AGREE_TOL = 0.05             # |beta*_inf - beta_c^WM| <= this  => legs agree
JUMP_G_TOL = 0.05                # |g_inf - 2/pi| <= this  (on g=beta*Upsilon; ~8% of 2/pi)
JUMP_G_SLACK = 0.06              # g_L(beta_c^WM) >= 2/pi - this for every usable L (WM approaches from ABOVE)
WM_SPREAD_TOL = 0.04             # std_L{beta_c^WM(L;c*)} <= this  => WM self-consistent (sizes collapse)
SANE_C = (-1.0, 40.0)            # Weber-Minnhagen log-correction constant c must be strictly interior
C_SCAN = np.linspace(SANE_C[0], SANE_C[1], 821)
MIN_SEEDS_PER_CELL = 2           # a (L,beta) grid point needs >= this many surviving seeds (of 3)
MIN_USABLE_L = 3                 # >= this many sizes must have a valid 2/pi crossing on censored data

PREREG = "docs/HELICITY_V3_PREREG_2026-07-05.md"


# ============================================================================
# THE K-REDUCED HELICITY ESTIMATOR (identical arithmetic to edge_memory_v2.py:583-587)
# ============================================================================
def estimator_from_moments(s_cos, s_I, s_I2, cnt, N, beta):
    """K-reduced helicity modulus from ONLINE x-current moments.  IDENTICAL to edge_memory_v2.py:583-587:
        e1 = (s_cos/cnt)/N ; meanI = s_I/cnt ; varI = s_I2/cnt - meanI^2 ; Upsilon_tilde = e1 - beta*varI/N
    Then g := beta*Upsilon_tilde = Upsilon/D -> 2/pi at the Nelson-Kosterlitz jump.  This is [RENORM-Upsilon]."""
    e1 = (s_cos / cnt) / N
    meanI = s_I / cnt
    varI = s_I2 / cnt - meanI * meanI
    upsilon_tilde = e1 - beta * varI / N
    return e1, varI, upsilon_tilde


# ============================================================================
# E1 — ORDERED-START annealed init (the fix): theta=0, ramp K DOWN from deep order to beta
# ============================================================================
def anneal_from_order(theta, PI, PJ, N, beta, n_anneal, rng, dt=DT, k_deep=K_DEEP_ORDER):
    """Ramp the coupling K DOWN from k_deep (deep order) to the cell's beta over n_anneal EM steps, from a
    perfectly ordered start.  Deep order => ZERO vortices; ramping down reaches the equilibrium dilute
    vortex gas by gentle thermal creation, never by O(L^2) annihilation of a hot-start soup (the v2 flaw,
    edge_memory_v2.py:218-228).  D=1 throughout."""
    noise = math.sqrt(2.0 * D_FIXED * dt)
    for s in range(n_anneal):
        frac = (s + 1) / n_anneal
        K = k_deep + frac * (beta - k_deep)          # k_deep -> beta
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
    return theta


# ============================================================================
# E2/E3 — one helicity cell: ordered-start init -> adaptive r-plateau burn -> stationarity-gated sampling
# ============================================================================
def run_helicity_cell_v3(L, beta, seed, *, ordered_start=True, n_anneal=N_ANNEAL_ORDER,
                         n_burn_min=N_BURN_MIN, n_burn_max=N_BURN_MAX, n_samples=N_SAMPLES,
                         sample_every=SAMPLE_EVERY, dt=DT):
    """Measure the K-reduced helicity modulus at (L,beta) with the v3 equilibration + censoring gate.
    Returns a cell dict; `censored=True` means the cell FAILED the stationarity gate and MUST be dropped
    by the adjudicator.  `ordered_start=False` reproduces a v2-style HOT random init (used only by the
    smoke to demonstrate the gate catches under-equilibration)."""
    PI, PJ, N = lattice_neighbors(L)
    PIx, PJx = x_bonds(L)
    K = beta
    rng = np.random.default_rng(seed + 1500)
    noise = math.sqrt(2.0 * D_FIXED * dt)

    # --- init ---
    if ordered_start:
        theta = np.zeros(N)                                        # deep order (zero vortices)
        theta = anneal_from_order(theta, PI, PJ, N, beta, n_anneal, rng, dt)
    else:
        theta = rng.uniform(-math.pi, math.pi, size=N)             # v2-style hot start (smoke only)
        for _ in range(n_anneal):                                  # (may be 0)
            g = grad_H_bonds(theta, PI, PJ, N, K)
            theta = theta - g * dt + noise * rng.standard_normal(N)

    # --- E2 adaptive burn: r-plateau sizes the burn (EARLY STOP only; NOT a censor) ---
    def r_now():
        return abs(np.mean(np.exp(1j * theta)))
    block_r = deque(maxlen=R_PLATEAU_WIN)
    n_burned = 0
    r_plateaued = False
    while n_burned < n_burn_max:
        r_acc, r_cnt = 0.0, 0
        for step in range(BURN_BLOCK):
            g = grad_H_bonds(theta, PI, PJ, N, K)
            theta = theta - g * dt + noise * rng.standard_normal(N)
            if step % R_BURN_SAMPLE_EVERY == 0:
                r_acc += r_now(); r_cnt += 1
        n_burned += BURN_BLOCK
        block_r.append(r_acc / max(r_cnt, 1))
        # windowed r-trend: |mean(recent half) - mean(older half)| over the last R_PLATEAU_WIN blocks
        if (n_burned >= n_burn_min) and (len(block_r) == R_PLATEAU_WIN):
            half = R_PLATEAU_WIN // 2
            older = np.mean(list(block_r)[:half]); recent = np.mean(list(block_r)[half:])
            if abs(recent - older) <= R_PLATEAU_ABS:
                r_plateaued = True
                break

    # --- E3 sampling with half-split stationarity accumulators ---
    half = n_samples // 2
    acc = [dict(s_cos=0.0, s_I=0.0, s_I2=0.0, s_r=0.0, cnt=0) for _ in range(2)]
    step, cnt = 0, 0
    while cnt < n_samples:
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            d = theta[PIx] - theta[PJx]
            cval = float(np.sum(np.cos(d)))
            Ix = float(np.sum(np.sin(d)))
            rval = abs(np.mean(np.exp(1j * theta)))
            h = 0 if cnt < half else 1
            a = acc[h]
            a["s_cos"] += cval; a["s_I"] += Ix; a["s_I2"] += Ix * Ix; a["s_r"] += rval; a["cnt"] += 1
            cnt += 1

    # full + per-half estimators
    tot = dict(s_cos=acc[0]["s_cos"] + acc[1]["s_cos"], s_I=acc[0]["s_I"] + acc[1]["s_I"],
               s_I2=acc[0]["s_I2"] + acc[1]["s_I2"], s_r=acc[0]["s_r"] + acc[1]["s_r"],
               cnt=acc[0]["cnt"] + acc[1]["cnt"])
    e1, varI, ups = estimator_from_moments(tot["s_cos"], tot["s_I"], tot["s_I2"], tot["cnt"], N, beta)
    _, _, ups1 = estimator_from_moments(acc[0]["s_cos"], acc[0]["s_I"], acc[0]["s_I2"], acc[0]["cnt"], N, beta)
    _, _, ups2 = estimator_from_moments(acc[1]["s_cos"], acc[1]["s_I"], acc[1]["s_I2"], acc[1]["cnt"], N, beta)
    r_full = tot["s_r"] / tot["cnt"]
    r1 = acc[0]["s_r"] / acc[0]["cnt"]; r2 = acc[1]["s_r"] / acc[1]["cnt"]

    ups_drift = abs(ups2 - ups1)
    r_drift = abs(r2 - r1)
    ups_stationary = ups_drift <= UPS_STAT_TOL
    r_sampling_stationary = r_drift <= R_STAT_TOL           # RECORDED diagnostic (not a censor criterion)
    non_negative = ups >= -UPS_NEG_FLOOR
    # CENSOR = fails the Upsilon running-mean STATIONARITY gate (drift) OR the physical non-negative floor
    # (the two legs of the v2-failure signature). r-plateau / r-sampling-stationarity are recorded, not gated.
    censored = not (ups_stationary and non_negative)

    return {"L": L, "beta": beta, "seed": seed, "N": N,
            "upsilon_tilde": float(ups), "beta_upsilon": float(beta * ups),
            "upsilon_first": float(ups1), "upsilon_second": float(ups2), "ups_drift": float(ups_drift),
            "r_mean": float(r_full), "r_first": float(r1), "r_second": float(r2), "r_drift": float(r_drift),
            "n_burned": int(n_burned), "r_plateaued": bool(r_plateaued),
            "ups_stationary": bool(ups_stationary), "r_sampling_stationary": bool(r_sampling_stationary),
            "non_negative": bool(non_negative), "censored": bool(censored),
            "ordered_start": bool(ordered_start), "e1": float(e1), "varI_over_N": float(varI / N)}


# ============================================================================
# THE FROZEN v3 JUMP ADJUDICATOR (prereg §2.2 Steps A-E) — CENSORED, seed-averaged
# ============================================================================
def _linfit_intercept(xs, ys):
    """Return (intercept, slope) of a linear fit ys ~ intercept + slope*xs (intercept = x->0 limit)."""
    m, c = np.polyfit(np.asarray(xs, float), np.asarray(ys, float), 1)
    return float(c), float(m)


def adjudicate_jump_v3(cells):
    """Weber-Minnhagen (PRIMARY) + per-L 2/pi crossing (CORROB) on CENSORED, seed-averaged g_L(beta).
    Returns the frozen token JUMP-AT-EDGE-CONFIRMED / JUMP-ELSEWHERE / NO-CLEAN-JUMP + full diagnostics."""
    grid = BETA_GRID
    # --- seed-average SURVIVING cells only; NaN a grid point with < MIN_SEEDS_PER_CELL survivors ---
    by_L_g = {}
    survivors = {}
    for L in HELICITY_L:
        gs, nsurv = [], []
        for beta in grid:
            vals = [c["beta_upsilon"] for c in cells
                    if c["L"] == L and abs(c["beta"] - beta) < 1e-9 and not c["censored"]]
            nsurv.append(len(vals))
            gs.append(float(np.mean(vals)) if len(vals) >= MIN_SEEDS_PER_CELL else float("nan"))
        by_L_g[L] = gs
        survivors[L] = nsurv

    # --- Step A: per-L universal-line (2/pi) crossing on censored curves ---
    beta_star = {}
    for L in HELICITY_L:
        gs = by_L_g[L]
        # crossing on the sub-grid where g is finite and 2/pi is bracketed
        xs = [grid[i] for i in range(len(grid)) if not math.isnan(gs[i])]
        ys = [gs[i] for i in range(len(grid)) if not math.isnan(gs[i])]
        beta_star[L] = _interp_cross(xs, ys, JUMP_TARGET) if (ys and min(ys) <= JUMP_TARGET <= max(ys)) else None
    usable = [L for L in HELICITY_L if beta_star[L] is not None]

    out = {"by_L_g": {str(k): v for k, v in by_L_g.items()},
           "survivors_per_grid": {str(k): v for k, v in survivors.items()},
           "beta_star_per_L": {str(k): beta_star[k] for k in HELICITY_L},
           "usable_L": usable, "jump_target_2overpi": JUMP_TARGET,
           "BETA_C_LATTICE": BETA_C_LATTICE, "tolerances": {
               "BETA_C_TOL": BETA_C_TOL, "LEG_AGREE_TOL": LEG_AGREE_TOL, "JUMP_G_TOL": JUMP_G_TOL,
               "JUMP_G_SLACK": JUMP_G_SLACK, "WM_SPREAD_TOL": WM_SPREAD_TOL, "SANE_C": list(SANE_C),
               "MIN_SEEDS_PER_CELL": MIN_SEEDS_PER_CELL, "MIN_USABLE_L": MIN_USABLE_L}}

    # --- Step B: CENSORING GATE ---
    if len(usable) < MIN_USABLE_L:
        out.update({"JUMP_VERDICT": "NO-CLEAN-JUMP",
                    "reason": f"stationarity censoring left too few usable sizes "
                              f"({len(usable)}<{MIN_USABLE_L}) — honest failure"})
        return out

    def g_of(L, beta):
        gs = by_L_g[L]
        xs = [grid[i] for i in range(len(grid)) if not math.isnan(gs[i])]
        ys = [gs[i] for i in range(len(grid)) if not math.isnan(gs[i])]
        return float(np.interp(beta, xs, ys)) if xs else float("nan")

    # --- corroborating leg-1: linear-in-1/lnL extrapolation of beta*(L) ---
    x1 = [1.0 / math.log(L) for L in usable]; y1 = [beta_star[L] for L in usable]
    beta_star_inf, beta_star_slope = _linfit_intercept(x1, y1)

    # --- Step C: Weber-Minnhagen self-consistent location (PRIMARY) ---
    best = None  # (var, c, mean, locs)
    for cc in C_SCAN:
        locs, ok = [], True
        for L in usable:
            tgt = JUMP_TARGET * (1.0 + 1.0 / (2.0 * math.log(L) + cc))
            gs = by_L_g[L]
            xs = [grid[i] for i in range(len(grid)) if not math.isnan(gs[i])]
            ys = [gs[i] for i in range(len(grid)) if not math.isnan(gs[i])]
            if not (ys and min(ys) <= tgt <= max(ys)):
                ok = False; break
            locs.append(_interp_cross(xs, ys, tgt))
        if ok and all(l is not None for l in locs):
            var = float(np.var(locs))
            if best is None or var < best[0]:
                best = (var, float(cc), float(np.mean(locs)), list(locs))
    if best is None:
        out.update({"JUMP_VERDICT": "NO-CLEAN-JUMP", "beta_star_inf": beta_star_inf,
                    "reason": "Weber-Minnhagen self-consistency: no c places the log-corrected target "
                              "inside every usable-L curve — crossings inconsistent"})
        return out
    wm_var, c_star, beta_c_WM, wm_locs = best
    wm_spread = math.sqrt(wm_var)

    # --- Step D: universal-value cross-check (finite-size g at beta_c^WM -> 2/pi from ABOVE) ---
    g_at_bc = {L: g_of(L, beta_c_WM) for L in usable}
    xg = [1.0 / math.log(L) for L in usable]; yg = [g_at_bc[L] for L in usable]
    g_inf, g_slope = _linfit_intercept(xg, yg)

    # --- Step E: FROZEN tokens ---
    legs_agree = abs(beta_star_inf - beta_c_WM) <= LEG_AGREE_TOL
    c_interior = SANE_C[0] < c_star < SANE_C[1]
    wm_ok = c_interior and (wm_spread <= WM_SPREAD_TOL)
    g_above = all(g_at_bc[L] >= JUMP_TARGET - JUMP_G_SLACK for L in usable)
    univ_ok = g_above and (abs(g_inf - JUMP_TARGET) <= JUMP_G_TOL)
    clean = legs_agree and wm_ok and univ_ok
    at_edge = abs(beta_c_WM - BETA_C_LATTICE) <= BETA_C_TOL

    out.update({"beta_star_inf": beta_star_inf, "beta_star_slope": beta_star_slope,
                "beta_c_WM": beta_c_WM, "wm_c_star": c_star, "wm_spread": wm_spread,
                "wm_locs_per_usable_L": {str(usable[i]): wm_locs[i] for i in range(len(usable))},
                "g_at_betaWM_per_L": {str(k): v for k, v in g_at_bc.items()},
                "g_inf_at_betaWM": g_inf,
                "checks": {"legs_agree": bool(legs_agree), "c_interior": bool(c_interior),
                           "wm_spread_ok": bool(wm_spread <= WM_SPREAD_TOL), "g_above_2pi": bool(g_above),
                           "g_inf_at_2pi": bool(abs(g_inf - JUMP_TARGET) <= JUMP_G_TOL),
                           "clean": bool(clean), "at_edge": bool(at_edge)}})
    if not clean:
        why = []
        if not legs_agree: why.append(f"legs disagree(|{beta_star_inf:.3f}-{beta_c_WM:.3f}|>{LEG_AGREE_TOL})")
        if not c_interior: why.append(f"WM c*={c_star:.2f} at scan boundary")
        if wm_spread > WM_SPREAD_TOL: why.append(f"WM not self-consistent(spread={wm_spread:.3f})")
        if not g_above: why.append("g(beta_c) falls below 2/pi (residual under-equilibration)")
        if abs(g_inf - JUMP_TARGET) > JUMP_G_TOL: why.append(f"g_inf={g_inf:.3f} not at 2/pi")
        out.update({"JUMP_VERDICT": "NO-CLEAN-JUMP", "reason": "; ".join(why)})
    elif at_edge:
        out["JUMP_VERDICT"] = "JUMP-AT-EDGE-CONFIRMED"
    else:
        out.update({"JUMP_VERDICT": "JUMP-ELSEWHERE",
                    "reason": f"clean universal jump at beta_c^WM={beta_c_WM:.3f}, "
                              f"|{beta_c_WM:.3f}-{BETA_C_LATTICE}|>{BETA_C_TOL}"})
    return out


# ============================================================================
# RUNTIME PROJECTION (honest; micro-benchmark x frozen grid, worst-case burn)
# ============================================================================
def project_runtime():
    PI, PJ, N = lattice_neighbors(96)
    rng = np.random.default_rng(0)
    theta = rng.uniform(-math.pi, math.pi, N)
    noise = math.sqrt(2.0 * D_FIXED * DT)
    for _ in range(20):
        g = grad_H_bonds(theta, PI, PJ, N, 1.12); theta = theta - g * DT + noise * rng.standard_normal(N)
    nb = 120; t0 = time.time()
    for _ in range(nb):
        g = grad_H_bonds(theta, PI, PJ, N, 1.12); theta = theta - g * DT + noise * rng.standard_normal(N)
    sec_per_site_step = (time.time() - t0) / nb / N

    steps_worst = N_ANNEAL_ORDER + N_BURN_MAX + N_SAMPLES * SAMPLE_EVERY
    steps_typ = N_ANNEAL_ORDER + (N_BURN_MIN + N_BURN_MAX) // 2 + N_SAMPLES * SAMPLE_EVERY
    sumL2 = sum(L * L for L in HELICITY_L)
    ncells_per_L = len(BETA_GRID) * len(SEEDS)
    site_steps_worst = steps_worst * sumL2 * ncells_per_L
    site_steps_typ = steps_typ * sumL2 * ncells_per_L
    return {"sec_per_site_step": sec_per_site_step,
            "steps_per_cell_worst": int(steps_worst), "steps_per_cell_typ": int(steps_typ),
            "sum_L2": int(sumL2), "cells_total": int(len(HELICITY_L) * ncells_per_L),
            "projected_sec_worst": float(site_steps_worst * sec_per_site_step),
            "projected_min_worst": float(site_steps_worst * sec_per_site_step / 60.0),
            "projected_min_typ": float(site_steps_typ * sec_per_site_step / 60.0),
            "budget_min": 90.0, "under_budget": bool(site_steps_worst * sec_per_site_step / 60.0 < 90.0)}


# ============================================================================
# SMOKE — machinery only (NOT the verdict): estimator identity, small-L sanity, stationarity-gate CATCH,
#         runtime projection, git-gate self-check
# ============================================================================
def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"mode": "smoke", "frozen_constants": frozen_constants()}
    print("=" * 90)
    print("HELICITY V3 [SMOKE] — machinery only (NOT the verdict)")
    print("=" * 90)

    # --- SMOKE 0: estimator IDENTITY vs edge_memory_v2.py:583-587 (proves "import not fork") ---
    print("\n[0] ESTIMATOR IDENTITY: v3 estimator_from_moments == inline v2 formula (edge_memory_v2.py:583-587)")
    rngc = np.random.default_rng(7)
    Lc = 24; PIc, PJc, Nc = lattice_neighbors(Lc); PIx, PJx = x_bonds(Lc)
    beta_c = 1.3
    s_cos = s_I = s_I2 = 0.0; cnt = 0
    for _ in range(50):
        th = rngc.uniform(-math.pi, math.pi, Nc)
        d = th[PIx] - th[PJx]
        s_cos += float(np.sum(np.cos(d))); Ix = float(np.sum(np.sin(d))); s_I += Ix; s_I2 += Ix * Ix; cnt += 1
    # v2 inline arithmetic, verbatim:
    e1_v2 = (s_cos / cnt) / Nc; meanI = s_I / cnt; varI_v2 = s_I2 / cnt - meanI * meanI
    ups_v2 = e1_v2 - beta_c * varI_v2 / Nc
    e1_v3, varI_v3, ups_v3 = estimator_from_moments(s_cos, s_I, s_I2, cnt, Nc, beta_c)
    ident = max(abs(e1_v2 - e1_v3), abs(varI_v2 - varI_v3), abs(ups_v2 - ups_v3))
    ident_ok = ident < 1e-12
    out["estimator_identity"] = {"max_abs_diff": ident, "pass": bool(ident_ok)}
    print(f"    max|v2-v3| over (e1, varI, Upsilon_tilde) = {ident:.2e}  {'PASS' if ident_ok else 'FAIL'}")

    # --- SMOKE 1: small-L SANITY via the IMPORTED FROZEN v2 estimator (beta*Upsilon rises through 2/pi) ---
    print("\n[1] SMALL-L SANITY (imported edge_memory_v2.run_helicity_cell, L=24): beta*Upsilon rises through 2/pi")
    san = {}
    for beta in (0.50, 1.00, 1.60):
        h = run_helicity_cell(24, beta, seed=101, n_anneal=3000, n_burn=6000, n_samples=600, sample_every=8)
        san[f"{beta:.2f}"] = {"beta_upsilon": h["beta_upsilon"], "upsilon_tilde": h["upsilon_tilde"], "r": h["r_mean"]}
        print(f"    beta={beta:.2f}: Upsilon~={h['upsilon_tilde']:+.4f} beta*Upsilon={h['beta_upsilon']:+.4f} "
              f"(2/pi={JUMP_TARGET:.4f}) r={h['r_mean']:.3f}")
    g_lo = san["0.50"]["beta_upsilon"]; g_mid = san["1.00"]["beta_upsilon"]; g_hi = san["1.60"]["beta_upsilon"]
    sane = (g_lo < JUMP_TARGET < g_hi) and (g_lo < g_mid < g_hi)
    out["small_L_sanity"] = {"points": san, "pass": bool(sane)}
    print(f"    -> disordered<2/pi<ordered, monotone: {'PASS' if sane else 'FAIL'}")

    # --- SMOKE 2: STATIONARITY GATE demonstration — CATCH an under-burned cell + PASS the ordered-start fix
    print("\n[2] STATIONARITY GATE (the v3 fix): must CENSOR a deliberately under-burned cell, PASS the fix")
    Lg, bg = 64, 1.05        # the EXACT v2 under-equilibrated cell (edge_memory_v2_results.json: Upsilon~=-0.39)
    # under-burned: v2-style HOT random init + near-zero burn -> frozen vortices -> negative / non-stationary
    under = run_helicity_cell_v3(Lg, bg, seed=101, ordered_start=False, n_anneal=0,
                                 n_burn_min=1000, n_burn_max=2000, n_samples=1200, sample_every=8)
    # fixed: v3 ORDERED-START + adequate burn + full samples -> stationary (censored=False)
    fixed = run_helicity_cell_v3(Lg, bg, seed=101, ordered_start=True, n_anneal=12000,
                                 n_burn_min=18000, n_burn_max=24000, n_samples=3000, sample_every=10)
    catch_ok = (under["censored"] is True) and (fixed["censored"] is False)
    out["stationarity_gate"] = {"under_burned": under, "ordered_start_fixed": fixed, "pass": bool(catch_ok)}
    print(f"    UNDER-burned (hot,burn<=2k): censored={under['censored']} "
          f"(ups_stat={under['ups_stationary']} r_plat={under['r_plateaued']} "
          f"non_neg={under['non_negative']} Upsilon~={under['upsilon_tilde']:+.3f} drift={under['ups_drift']:.3f})")
    print(f"    FIXED (ordered-start): censored={fixed['censored']} "
          f"(ups_stat={fixed['ups_stationary']} r_plat={fixed['r_plateaued']} "
          f"beta*Upsilon={fixed['beta_upsilon']:+.3f} r={fixed['r_mean']:.3f} n_burned={fixed['n_burned']})")
    print(f"    -> gate CATCHES under-equilibration AND passes the ordered-start fix: {'PASS' if catch_ok else 'FAIL'}")

    # --- SMOKE 3: adjudicator wiring on a tiny synthetic censored set (does it emit a valid token?) ---
    print("\n[3] ADJUDICATOR WIRING (synthetic clean curves): emits a valid frozen token")
    synth = _synthetic_clean_cells()
    adj = adjudicate_jump_v3(synth)
    valid_tok = adj["JUMP_VERDICT"] in ("JUMP-AT-EDGE-CONFIRMED", "JUMP-ELSEWHERE", "NO-CLEAN-JUMP")
    out["adjudicator_wiring"] = {"token": adj["JUMP_VERDICT"], "beta_c_WM": adj.get("beta_c_WM"),
                                 "beta_star_inf": adj.get("beta_star_inf"), "wm_c_star": adj.get("wm_c_star"),
                                 "pass": bool(valid_tok)}
    print(f"    synthetic -> token={adj['JUMP_VERDICT']} beta_c^WM={adj.get('beta_c_WM')} "
          f"beta*_inf={adj.get('beta_star_inf')} (wiring check only, NOT a verdict) "
          f"{'PASS' if valid_tok else 'FAIL'}")

    # --- SMOKE 4: honest runtime projection (< 90 min) ---
    print("\n[4] RUNTIME PROJECTION (micro-benchmark x frozen helicity-only grid, worst-case burn):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/site-step(L=96)={proj['sec_per_site_step']:.2e}  cells={proj['cells_total']} "
          f"(L{HELICITY_L} x {len(BETA_GRID)}beta x {len(SEEDS)}seed)")
    print(f"    steps/cell worst={proj['steps_per_cell_worst']} typ={proj['steps_per_cell_typ']}")
    print(f"    projected: WORST {proj['projected_min_worst']:.1f} min | typ {proj['projected_min_typ']:.1f} min "
          f"(budget {proj['budget_min']:.0f} min) -> {'UNDER BUDGET' if proj['under_budget'] else 'OVER BUDGET'}")

    # --- gate self-check ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    out["smoke_pass"] = bool(ident_ok and sane and catch_ok and valid_tok and proj["under_budget"])
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 90)
    print(f"SMOKE SUMMARY: estimator_identity={ident_ok} small_L_sanity={sane} stationarity_gate={catch_ok} "
          f"adjudicator={valid_tok} under_budget={proj['under_budget']}  => "
          f"{'ALL PASS' if out['smoke_pass'] else 'FAIL'}")
    print(f"({out['runtime_seconds']}s)  — SMOKE proves machinery only; the VERDICT is GATED on {PREREG} "
          f"committed clean AND --run --confirm-verdict.")
    print("=" * 90)
    with open(os.path.join(here, "helicity_v3_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


def _synthetic_clean_cells():
    """A tiny synthetic set of CLEAN cells (WM log-corrected jump at beta_c=1.12, g->2/pi) purely to
    exercise the adjudicator WIRING in smoke.  NOT physics, NOT a verdict — a monotone g_L(beta) with the
    Weber-Minnhagen finite-size offset baked in so the token machinery runs end-to-end."""
    cells = []
    bc, c0 = 1.12, 6.0
    for L in HELICITY_L:
        off = JUMP_TARGET * (1.0 / (2.0 * math.log(L) + c0))   # WM finite-size lift at beta_c
        for beta in BETA_GRID:
            # smooth monotone g crossing (2/pi + off) at beta_c; slope ~1.6; clipped low on disordered side
            g = JUMP_TARGET + off + 1.6 * (beta - bc)
            g = max(0.02, g)
            ups = g / beta
            for seed in SEEDS:
                cells.append({"L": L, "beta": beta, "seed": seed, "upsilon_tilde": ups,
                              "beta_upsilon": g, "censored": False})
    return cells


def frozen_constants():
    return {"K_BKT_import_ROLE": "[UNIV-2/pi]/[RENORM-Upsilon] renormalized universal jump (NOT bare coupling)",
            "JUMP_TARGET_2overpi": JUMP_TARGET, "D_fixed": D_FIXED, "DT": DT,
            "helicity_L": HELICITY_L, "seeds": SEEDS, "beta_grid": BETA_GRID,
            "K_deep_order": K_DEEP_ORDER, "n_anneal_order": N_ANNEAL_ORDER,
            "n_burn_min": N_BURN_MIN, "n_burn_max": N_BURN_MAX, "burn_block": BURN_BLOCK,
            "r_plateau_abs": R_PLATEAU_ABS, "r_plateau_win": R_PLATEAU_WIN,
            "censor_rule": "NOT(ups_stationary AND non_negative); r-plateau only sizes the burn",
            "n_samples": N_SAMPLES, "sample_every": SAMPLE_EVERY,
            "ups_stat_tol": UPS_STAT_TOL, "r_stat_tol": R_STAT_TOL, "ups_neg_floor": UPS_NEG_FLOOR,
            "beta_c_lattice_import": BETA_C_LATTICE, "beta_c_tol": BETA_C_TOL,
            "leg_agree_tol": LEG_AGREE_TOL, "jump_g_tol": JUMP_G_TOL, "jump_g_slack": JUMP_G_SLACK,
            "wm_spread_tol": WM_SPREAD_TOL, "sane_c": list(SANE_C),
            "min_seeds_per_cell": MIN_SEEDS_PER_CELL, "min_usable_L": MIN_USABLE_L,
            "imported_from": "edge_memory_v2.py (FROZEN): lattice_neighbors,x_bonds,grad_H_bonds,"
                             "bond_energy,run_helicity_cell,_interp_cross,K_BKT,D_FIXED,DT,BETA_BKT_LATTICE_REF",
            "estimator": "K-reduced Upsilon_tilde = e1 - beta*Var(I_x)/N  (identical to edge_memory_v2.py:583-587)"}


# ============================================================================
# THE GIT GATE (copied verbatim from edge_memory_v2.py:1093-1110) — new PREREG path
# ============================================================================
def prereg_committed():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(os.path.join(here, "..", ".."))     # foundation/
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# VERDICT RUN (GATED — prereg committed BEFORE launch AND --confirm-verdict)
# ============================================================================
def run_verdict():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    print("=" * 90)
    print("HELICITY V3 [VERDICT] — the frozen helicity-only grid (THIS is the pre-registered run)")
    print("=" * 90)
    results = {"mode": "verdict", "frozen_constants": frozen_constants(), "cells": []}
    for L in HELICITY_L:
        for beta in BETA_GRID:
            for seed in SEEDS:
                c = run_helicity_cell_v3(L, beta, seed)
                results["cells"].append(c)
                print(f"  L={L:3d} beta={beta:.3f} seed{seed}: Upsilon~={c['upsilon_tilde']:+.4f} "
                      f"beta*Upsilon={c['beta_upsilon']:+.4f} r={c['r_mean']:.3f} "
                      f"burn={c['n_burned']} plat={int(c['r_plateaued'])} "
                      f"stat={int(c['ups_stationary'])} CENSORED={int(c['censored'])}")
    adj = adjudicate_jump_v3(results["cells"])
    results["jump_verdict"] = adj
    results["VERDICT"] = {"JUMP (Column B)": adj["JUMP_VERDICT"]}
    n_cens = sum(1 for c in results["cells"] if c["censored"])
    results["n_censored"] = n_cens
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 90)
    print(f"FROZEN VERDICT — JUMP (Column B): {adj['JUMP_VERDICT']}")
    print(f"  beta_c^WM={adj.get('beta_c_WM')} beta*_inf={adj.get('beta_star_inf')} "
          f"wm_c*={adj.get('wm_c_star')} g_inf@bc={adj.get('g_inf_at_betaWM')}")
    print(f"  per-L beta*(L): {adj.get('beta_star_per_L')}  usable_L={adj.get('usable_L')}")
    print(f"  censored cells: {n_cens}/{len(results['cells'])}  reason={adj.get('reason','')}")
    print("=" * 90)
    with open(os.path.join(here, "helicity_v3_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery only (fast, default); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    args = ap.parse_args()

    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit("VERDICT RUN GATED: requires --confirm-verdict AND the prereg "
                 f"({PREREG}) git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict()


if __name__ == "__main__":
    main()
