#!/usr/bin/env python3
"""
HELICITY V4 (2026-07-08) — the SHARPEST numerical certification of the universal jump VALUE on OUR lattice.

V3 certified the LOCATION (JUMP-AT-EDGE-CONFIRMED, beta_c^WM=1.109) but read the VALUE by a LINEAR-in-1/lnL
extrapolation over sizes L<=96, giving g_inf=0.668 -- ~5% ABOVE the Nelson-Kosterlitz value 2/pi=0.63662.
V4 asks the single frozen question: does the FREE-amplitude Weber-Minnhagen finite-size FORM fit of the
renormalized stiffness g=beta*Upsilon converge onto 2/pi as the ladder extends to L=256 (v3's 0.668 should
drop)?  It reports honest seed-bootstrap error bars on g_inf, and an INDEPENDENT eta(beta_c) via the
correlation route (eta -> 1/4 <=> g_inf -> 2/pi) as a cross-check.

Pre-registration: docs/HELICITY_V4_PREREG_2026-07-08.md (FROZEN -- the rig REFUSES --run until it is
git-committed clean; the v3 gate copied verbatim).

v3 MACHINERY REUSED VERBATIM (imported from helicity_v3.py, which imports edge_memory_v2.py):
  * anneal_from_order, estimator_from_moments        -- the ordered-start equilibration + K-reduced estimator
  * run_helicity_cell_v3                             -- the frozen cell engine (bit-reproduction check + the
                                                       v3-style corroborating leg)
  * adjudicate_jump_v3                               -- the v3 WM-2/pi self-consistency locator (leg 2, CORROB)
  * lattice_neighbors, x_bonds, grad_H_bonds, _interp_cross, K_BKT(=2/pi), D_FIXED, DT, BETA_BKT_LATTICE_REF
run_helicity_cell_v4 mirrors run_helicity_cell_v3's trajectory BIT-FOR-BIT (identical RNG consumption) and
only ADDS an FFT spin-correlation C(r) accumulation at the sample points (reads theta, consumes ZERO RNG).
A smoke unit-check asserts run_helicity_cell_v4's Upsilon_tilde == run_helicity_cell_v3's to <1e-12.

ANTI-SMUGGLING (prereg PARAMOUNT): (1) the WM fit g(L)=g_inf*(1+1/(2 ln L + c)) has g_inf AND c BOTH FREE;
2/pi appears ONLY in the adjudication comparison (is 2/pi inside the bootstrap CI of g_inf).  The smoke
PROVES this by fitting synthetic data with a planted g_inf=0.70 -> the fitter returns ~0.70, token
JUMP-ELSEWHERE (never snaps to 2/pi).  (2) beta_c is located AMPLITUDE-FREE (curve-crossing), so no 2/pi
leaks into the value via the location.

Run:  python3 helicity_v4.py --smoke                    # machinery only (default); NOT the verdict
      python3 helicity_v4.py --run --confirm-verdict    # GATED verdict ladder (prereg committed clean)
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

# --- IMPORT the FROZEN v3 rig (which imports the frozen v2 rig); do not fork ------------------------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import helicity_v3 as v3  # noqa: E402
from helicity_v3 import (  # noqa: E402
    anneal_from_order, estimator_from_moments, run_helicity_cell_v3, adjudicate_jump_v3,
)
from edge_memory_v2 import (  # noqa: E402
    lattice_neighbors, x_bonds, grad_H_bonds, _interp_cross,
    K_BKT, D_FIXED, DT, BETA_BKT_LATTICE_REF,
)
try:
    from scipy.optimize import curve_fit
    _HAVE_SCIPY = True
except Exception:  # noqa: BLE001
    _HAVE_SCIPY = False

JUMP_TARGET = K_BKT              # 2/pi = 0.63662... [UNIV-2/pi]/[RENORM-Upsilon] -- enters ONLY adjudication.

# ============================================================================
# FROZEN CONSTANTS (prereg §2)
# ============================================================================
# --- §2.1 the ladder: per-L schedule (v3 machinery; big-L equilibration scaled ~linearly in L) ---
BG_SMALL = [0.90, 0.95, 1.00, 1.05, 1.08, 1.10, 1.12, 1.14, 1.16, 1.18, 1.20, 1.25, 1.35, 1.50]  # v3 verbatim
BG_BIG6 = [1.02, 1.06, 1.09, 1.12, 1.15, 1.20]         # focused around v3 crossing (beta*~1.09, beta_c~1.11)
BG_BIG5 = [1.04, 1.08, 1.11, 1.14, 1.18]

# (betas, seeds, anneal, burn_min, burn_max, n_samples, sample_every)
PER_L = {
    32:  (BG_SMALL, [101, 102, 103],      15_000, 20_000,  60_000, 3_000, 10),
    48:  (BG_SMALL, [101, 102, 103],      15_000, 20_000,  60_000, 3_000, 10),
    64:  (BG_SMALL, [101, 102, 103],      15_000, 20_000,  60_000, 3_000, 10),
    96:  (BG_SMALL, [101, 102, 103],      15_000, 20_000,  60_000, 3_000, 10),
    128: (BG_BIG6,  [101, 102, 103, 104], 30_000, 40_000,  80_000, 3_000, 12),
    192: (BG_BIG6,  [101, 102, 103, 104], 45_000, 50_000, 100_000, 3_000, 14),
    256: (BG_BIG5,  [101, 102, 103, 104], 55_000, 55_000, 105_000, 3_000, 16),
}
LADDER_L = [32, 48, 64, 96, 128, 192, 256]
L_LARGE_BLOCK = [96, 128, 192, 256]      # least-biased sizes for amplitude-free curve-crossing beta_c

# --- E2/E3 burn + censor (v3 values, reused) ---
BURN_BLOCK = 2_000
R_BURN_SAMPLE_EVERY = 20
R_PLATEAU_ABS = 0.01
R_PLATEAU_WIN = 4
UPS_STAT_TOL = 0.10              # Upsilon half-split stationarity censor (v3)
R_STAT_TOL = 0.03               # recorded diagnostic (not a censor)
UPS_NEG_FLOOR = 0.05            # trapped-vortex / negative floor censor (v3)

# --- §2.2 Step F: eta(beta_c) via correlation route (independent cross-check) ---
ETA_R_MIN = 2                   # log-log fit window lower bound (avoid lattice-scale contamination)
ETA_R_FRAC = 0.25              # ... upper bound r <= L*ETA_R_FRAC (avoid periodicity contamination)

# --- §2.2 Step D-E + §2.3: FROZEN joint-WM-surface-fit + adjudicator constants ---
TWO_OVER_PI = JUMP_TARGET       # 0.63662 [IMPORTED] -- appears ONLY in the token comparison
B_BOOT = 1_000                  # seed-bootstrap replicas for the g_inf CI
MIN_SEEDS_PER_CELL = 2          # v3
FIT_WIN = (1.02, 1.20)          # critical beta window for the joint surface fit (brackets beta_c ~1.11)
FIT_L = [32, 48, 64, 96, 128, 192, 256]  # all ladder sizes feed the joint fit (max lever arm)
MIN_FIT_L = 5                   # distinct sizes with in-window points needed for a stable fit + CI
# joint model  g(L,beta) = g_inf*(1 + 1/(2 ln L + c)) + S*(beta-beta_c) + Q*(beta-beta_c)^2
#   -> at beta=beta_c the beta-terms vanish and g(L,beta_c) = g_inf*(1+1/(2 ln L + c)) = the WM FORM.
#   g_inf, c, beta_c, S, Q ALL FREE; 2/pi appears NOWHERE in the fit.  beta_c is thus AMPLITUDE-FREE.
G_INF_BOUNDS = (0.45, 0.85)     # physical bound on the WM amplitude (prevents noise-driven blow-up)
SANE_C_FIT = (-1.0, 60.0)       # WM log-correction c bound (must be strictly interior at the token stage)
BETA_C_FIT_BOUNDS = (1.05, 1.18)
S_FIT_BOUNDS = (0.3, 3.5)
Q_FIT_BOUNDS = (-4.0, 4.0)
CI_MAX_WIDTH = 0.26             # 95% CI full-width ceiling for a RESOLVED fit. The log-correction c trades
                                # against g_inf, so g_inf is intrinsically under-determined at these sizes:
                                # a clean fit still spreads ~0.20 (the g_inf prior range is 0.40). This
                                # ceiling calls a <=0.26 CI "resolved (weak)"; a wider one = uninformative
                                # (data ~ flat in the prior) = NO-CONVERGENCE. Frozen from the intrinsic
                                # resolution, NOT tuned to a verdict; a CONVERGES here is inclusion (2/pi in
                                # a wide CI = consistent-with / not-excluded), NOT a razor-sharp pin.
BOOT_FAIL_MAX = 0.10            # max fraction of bootstrap replicas allowed to fail
BETA_C_LATTICE = BETA_BKT_LATTICE_REF  # 1.12 [IMPORTED] [BARE-K]
BETA_C_TOL = 0.06               # |beta_c^fit - 1.12| <= this => at edge (reported corroboration)
LOC_AGREE_TOL = 0.05            # |beta_c^fit - beta_c^WM(v3)| <= this => locators agree (reported)
ETA_TARGET = 0.25               # 1/4 [IMPORTED] -- eta cross-check target (reported corroboration)
ETA_TOL = 0.06                  # |eta(beta_c) - 1/4| <= this => eta_ok (reported)

# --- v3-REPRODUCTION FITTER-TRUST gate (the BKT-referee blocker) --------------------------------------
# The production value channel (adjudicate_value_v4) fits g_inf FREE on the 7-size ladder (MIN_FIT_L=5).
# v3 has only 4 sizes {32,48,64,96}: the 5-free-param joint fit is UNDER-CONSTRAINED there (a free fit
# collapses to the parameter bounds -> g_inf~0.50, beta_c at the 1.05 bound -- verified pre-fix), so the
# v3-repro leg does NOT run the production fit.  It runs a PROFILED consistency check: pin beta_c to v3's
# own amplitude-free location, then fit the WM FORM g(L)=g_inf*(1+1/(2 ln L+c)) with g_inf AND c BOTH FREE.
# 2/pi appears NOWHERE (anti-smuggling intact); the recovery (WM 0.649 / linear 0.6676) sits ABOVE 2/pi,
# proving the fitter recovers the KNOWN case and does NOT snap to 2/pi.  Reported, never in production.
V3_G_INF_REF = 0.668            # v3's PUBLISHED g_inf (linear-in-1/lnL read) -- the KNOWN case
V3_BETA_C_REF = 1.1090          # v3's PUBLISHED beta_c^WM location
V3_REPRO_G_TOL = 0.03           # |g_inf_repro - 0.668| tol (brackets WM-form 0.649 AND linear 0.6676)
V3_REPRO_BC_TOL = 0.02          # |beta_c_repro - 1.109| tol
V3_REPRO_BOOT = 1_000           # seed-bootstrap replicas for the reported CI (PASS reads the point estimate)

BUDGET_HOURS = 7.0              # worst-case ceiling (typical ~5 h); smoke re-measures on the run machine

PREREG = "docs/HELICITY_V4_PREREG_2026-07-08.md"
RNG_BOOT_SEED = 20260708


# ============================================================================
# THE v4 CELL RUNNER — v3 trajectory BIT-FOR-BIT + an ADDED FFT C(r) accumulation (zero RNG)
# ============================================================================
def _axis_corr(theta, L, N):
    """Axis-averaged spin correlation C(r)=<cos(th(0)-th(r))>, r=1..L//2, via the FFT structure factor:
    C(d) = Re IFFT2(|FFT2(e^{i theta})|^2)/N.  Reads theta only; consumes ZERO RNG (trajectory unchanged).
    Site index is r*L+c (edge_memory_v2.lattice_neighbors), so reshape(L,L)[row,col] is the 2D grid."""
    psi = np.exp(1j * theta).reshape(L, L)
    S = np.abs(np.fft.fft2(psi)) ** 2
    G = np.fft.ifft2(S).real / N                       # G[dr,dc], G[0,0]=1
    rmax = L // 2
    return 0.5 * (G[1:rmax + 1, 0] + G[0, 1:rmax + 1])  # avg of the two lattice axes, r=1..L//2


def run_helicity_cell_v4(L, beta, seed, *, ordered_start=True, n_anneal, n_burn_min, n_burn_max,
                         n_samples, sample_every, measure_corr=True, dt=DT):
    """v3's run_helicity_cell_v3 trajectory reproduced BIT-FOR-BIT (identical RNG sequence: ordered-start
    anneal_from_order, adaptive r-plateau burn, half-split Upsilon stationarity censor) with an ADDED FFT
    C(r) accumulation at the sample points.  With measure_corr=False and v3's schedule this returns v3's
    exact cell dict (smoke asserts Upsilon_tilde identity to <1e-12)."""
    PI, PJ, N = lattice_neighbors(L)
    PIx, PJx = x_bonds(L)
    K = beta
    rng = np.random.default_rng(seed + 1500)           # v3 seeding, verbatim
    noise = math.sqrt(2.0 * D_FIXED * dt)

    # --- init (v3 verbatim) ---
    if ordered_start:
        theta = np.zeros(N)
        theta = anneal_from_order(theta, PI, PJ, N, beta, n_anneal, rng, dt)
    else:
        theta = rng.uniform(-math.pi, math.pi, size=N)
        for _ in range(n_anneal):
            g = grad_H_bonds(theta, PI, PJ, N, K)
            theta = theta - g * dt + noise * rng.standard_normal(N)

    # --- E2 adaptive burn: r-plateau EARLY-STOP only (v3 verbatim) ---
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
        if (n_burned >= n_burn_min) and (len(block_r) == R_PLATEAU_WIN):
            half = R_PLATEAU_WIN // 2
            older = np.mean(list(block_r)[:half]); recent = np.mean(list(block_r)[half:])
            if abs(recent - older) <= R_PLATEAU_ABS:
                r_plateaued = True
                break

    # --- E3 sampling with half-split stationarity accumulators (v3 verbatim) + ADDED C(r) accumulation ---
    half = n_samples // 2
    acc = [dict(s_cos=0.0, s_I=0.0, s_I2=0.0, s_r=0.0, cnt=0) for _ in range(2)]
    corr_acc = np.zeros(L // 2) if measure_corr else None
    corr_cnt = 0
    step, cnt = 0, 0
    while cnt < n_samples:
        g = grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * dt + noise * rng.standard_normal(N)   # <-- identical RNG draw to v3
        step += 1
        if step % sample_every == 0:
            d = theta[PIx] - theta[PJx]
            cval = float(np.sum(np.cos(d)))
            Ix = float(np.sum(np.sin(d)))
            rval = abs(np.mean(np.exp(1j * theta)))
            h = 0 if cnt < half else 1
            a = acc[h]
            a["s_cos"] += cval; a["s_I"] += Ix; a["s_I2"] += Ix * Ix; a["s_r"] += rval; a["cnt"] += 1
            if measure_corr:
                corr_acc += _axis_corr(theta, L, N); corr_cnt += 1   # reads theta only; no RNG
            cnt += 1

    tot = dict(s_cos=acc[0]["s_cos"] + acc[1]["s_cos"], s_I=acc[0]["s_I"] + acc[1]["s_I"],
               s_I2=acc[0]["s_I2"] + acc[1]["s_I2"], s_r=acc[0]["s_r"] + acc[1]["s_r"],
               cnt=acc[0]["cnt"] + acc[1]["cnt"])
    e1, varI, ups = estimator_from_moments(tot["s_cos"], tot["s_I"], tot["s_I2"], tot["cnt"], N, beta)
    _, _, ups1 = estimator_from_moments(acc[0]["s_cos"], acc[0]["s_I"], acc[0]["s_I2"], acc[0]["cnt"], N, beta)
    _, _, ups2 = estimator_from_moments(acc[1]["s_cos"], acc[1]["s_I"], acc[1]["s_I2"], acc[1]["cnt"], N, beta)
    r_full = tot["s_r"] / tot["cnt"]
    r1 = acc[0]["s_r"] / acc[0]["cnt"]; r2 = acc[1]["s_r"] / acc[1]["cnt"]

    ups_drift = abs(ups2 - ups1); r_drift = abs(r2 - r1)
    ups_stationary = ups_drift <= UPS_STAT_TOL
    non_negative = ups >= -UPS_NEG_FLOOR
    censored = not (ups_stationary and non_negative)           # v3 censor, verbatim

    out = {"L": L, "beta": beta, "seed": seed, "N": N,
           "upsilon_tilde": float(ups), "beta_upsilon": float(beta * ups),
           "upsilon_first": float(ups1), "upsilon_second": float(ups2), "ups_drift": float(ups_drift),
           "r_mean": float(r_full), "r_first": float(r1), "r_second": float(r2), "r_drift": float(r_drift),
           "n_burned": int(n_burned), "r_plateaued": bool(r_plateaued),
           "ups_stationary": bool(ups_stationary), "r_sampling_stationary": bool(r_drift <= R_STAT_TOL),
           "non_negative": bool(non_negative), "censored": bool(censored),
           "ordered_start": bool(ordered_start), "e1": float(e1), "varI_over_N": float(varI / N)}
    if measure_corr:
        cr = (corr_acc / max(corr_cnt, 1)).tolist()
        out["corr_r"] = cr
        out["eta"] = eta_from_corr(cr, L)
    return out


# ============================================================================
# eta FROM THE CORRELATION DECAY (Step F) — INDEPENDENT of the stiffness route
# ============================================================================
def eta_from_corr(cr, L):
    """eta = -slope of log C(r) vs log r over r in [ETA_R_MIN, L*ETA_R_FRAC].  C(r) stored for r=1..L//2 as
    cr[0..]. Uses the correlation DECAY only (no Upsilon / K_R) => an independent read of criticality."""
    r_hi = max(ETA_R_MIN + 1, int(math.floor(L * ETA_R_FRAC)))
    rs, ys = [], []
    for idx in range(len(cr)):
        r = idx + 1
        if ETA_R_MIN <= r <= r_hi and cr[idx] > 1e-6:
            rs.append(math.log(r)); ys.append(math.log(cr[idx]))
    if len(rs) < 3:
        return None
    slope, _ = np.polyfit(np.asarray(rs), np.asarray(ys), 1)
    return float(-slope)


# ============================================================================
# THE FROZEN v4 VALUE ADJUDICATOR (prereg §2.2 Steps A-F, §2.3) — CENSORED, seed-averaged
# ============================================================================
def _wm_form(L, g_inf, c):
    """The Weber-Minnhagen finite-size FORM (the L-dependence at criticality): g(L)=g_inf*(1+1/(2 ln L+c))."""
    return g_inf * (1.0 + 1.0 / (2.0 * np.log(L) + c))


def _seed_avg_curves(cells, rng_boot=None):
    """g_L(beta) = mean over surviving seeds of beta*Upsilon.  If rng_boot is given, resample the surviving
    seeds WITH REPLACEMENT within each (L,beta) cell (the bootstrap).  Returns {L:{beta:g}} and per-(L,beta)
    eta means (survivors only, no bootstrap on eta)."""
    by_L, eta_by_L = {}, {}
    for L in LADDER_L:
        betas = PER_L[L][0]
        gmap, emap = {}, {}
        for beta in betas:
            surv = [c for c in cells if c["L"] == L and abs(c["beta"] - beta) < 1e-9 and not c["censored"]]
            if len(surv) < MIN_SEEDS_PER_CELL:
                gmap[beta] = float("nan"); emap[beta] = float("nan"); continue
            gvals = [c["beta_upsilon"] for c in surv]
            if rng_boot is not None:
                gvals = [gvals[i] for i in rng_boot.integers(0, len(gvals), len(gvals))]
            gmap[beta] = float(np.mean(gvals))
            evals = [c["eta"] for c in surv if c.get("eta") is not None]
            emap[beta] = float(np.mean(evals)) if evals else float("nan")
        by_L[L] = gmap; eta_by_L[L] = emap
    return by_L, eta_by_L


def _curve(by_L, L):
    betas = PER_L[L][0]
    xs = [b for b in betas if not math.isnan(by_L[L][b])]
    ys = [by_L[L][b] for b in xs]
    return xs, ys


def _collect_surface(by_L):
    """The critical-window surface points {(L, beta, g_L(beta))} that feed the joint fit (FIT_WIN, FIT_L).
    Returns (Ls, betas, gs, n_distinct_L)."""
    Ls, bs, gs = [], [], []
    for L in FIT_L:
        for b in PER_L[L][0]:
            if FIT_WIN[0] <= b <= FIT_WIN[1] and not math.isnan(by_L[L][b]):
                Ls.append(float(L)); bs.append(float(b)); gs.append(float(by_L[L][b]))
    n_L = len(set(int(x) for x in Ls))
    return np.asarray(Ls), np.asarray(bs), np.asarray(gs), n_L


def _joint_wm_fit(by_L):
    """The FROZEN joint WM-surface fit (prereg §2.2 Steps A/C/D fused; PRIMARY).  Fit the critical-window
    surface to  g(L,beta) = g_inf*(1+1/(2 ln L + c)) + S*(beta-beta_c) + Q*(beta-beta_c)^2  with g_inf, c,
    beta_c, S, Q ALL FREE and BOUNDED to physical ranges.  2/pi is NOT used anywhere -> g_inf and beta_c are
    both AMPLITUDE-FREE.  Returns dict(g_inf, c, beta_c, S, Q, rms, ok) or ok=False."""
    Ls, bs, gs, n_L = _collect_surface(by_L)
    if n_L < MIN_FIT_L or len(gs) < 8:
        return {"ok": False, "n_L": n_L, "n_pts": int(len(gs))}

    def model(X, gi, c, bc, S, Q):
        L, b = X
        return gi * (1.0 + 1.0 / (2.0 * np.log(L) + c)) + S * (b - bc) + Q * (b - bc) ** 2
    lo = [G_INF_BOUNDS[0], SANE_C_FIT[0], BETA_C_FIT_BOUNDS[0], S_FIT_BOUNDS[0], Q_FIT_BOUNDS[0]]
    hi = [G_INF_BOUNDS[1], SANE_C_FIT[1], BETA_C_FIT_BOUNDS[1], S_FIT_BOUNDS[1], Q_FIT_BOUNDS[1]]
    p0 = [0.64, 7.0, 1.11, 1.6, 0.0]
    try:
        if _HAVE_SCIPY:
            popt, _ = curve_fit(model, (Ls, bs), gs, p0=p0, bounds=(lo, hi), maxfev=60000)
            gi, c, bc, S, Q = (float(v) for v in popt)
        else:
            gi, c, bc, S, Q = _joint_fit_grid(Ls, bs, gs, lo, hi)
        pred = model((Ls, bs), gi, c, bc, S, Q)
        rms = float(np.sqrt(np.mean((gs - pred) ** 2)))
        ok = all(np.isfinite(v) for v in (gi, c, bc, S, Q))
        return {"ok": bool(ok), "g_inf": gi, "c": c, "beta_c": bc, "S": S, "Q": Q,
                "rms": rms, "n_L": n_L, "n_pts": int(len(gs))}
    except Exception:  # noqa: BLE001
        return {"ok": False, "n_L": n_L, "n_pts": int(len(gs))}


def _joint_fit_grid(Ls, bs, gs, lo, hi):
    """Fallback (no scipy): coarse grid over (c, beta_c); (g_inf, S, Q) linear given them (LS closed form)."""
    best = None
    for c in np.linspace(lo[1] + 0.5, hi[1] - 0.5, 30):
        wmL = 1.0 + 1.0 / (2.0 * np.log(Ls) + c)
        for bc in np.linspace(lo[2], hi[2], 30):
            db = bs - bc
            A = np.vstack([wmL, db, db * db]).T           # columns: g_inf, S, Q
            coef, *_ = np.linalg.lstsq(A, gs, rcond=None)
            gi, S, Q = float(coef[0]), float(coef[1]), float(coef[2])
            if not (lo[0] <= gi <= hi[0]):
                continue
            rms = float(np.sqrt(np.mean((gs - A @ coef) ** 2)))
            if best is None or rms < best[0]:
                best = (rms, gi, float(c), float(bc), S, Q)
    if best is None:
        raise RuntimeError("grid fit found no in-bound solution")
    return best[1], best[2], best[3], best[4], best[5]


def eta_at(by_eta, L, beta):
    betas = PER_L[L][0]
    xs = [b for b in betas if not math.isnan(by_eta[L].get(b, float("nan")))]
    ys = [by_eta[L][b] for b in xs]
    if len(xs) >= 2 and min(xs) <= beta <= max(xs):
        return float(np.interp(beta, xs, ys))
    return None


def adjudicate_value_v4(cells):
    """The FROZEN v4 value adjudicator (prereg §2.2-§2.3).  Joint WM-surface fit (PRIMARY, 2/pi-free,
    amplitude-free beta_c) + seed-bootstrap CI + v3 WM-2/pi corroboration + independent eta(beta_c).
    Token JUMP-CONVERGES-TO-2/pi / JUMP-ELSEWHERE / NO-CONVERGENCE reads the FREE-fit g_inf CI vs 2/pi."""
    by_L, eta_by_L = _seed_avg_curves(cells)
    out = {"jump_target_2overpi": TWO_OVER_PI, "eta_target": ETA_TARGET,
           "by_L_g": {str(L): by_L[L] for L in LADDER_L},
           "tolerances": {"MIN_FIT_L": MIN_FIT_L, "SANE_C_FIT": list(SANE_C_FIT),
                          "G_INF_BOUNDS": list(G_INF_BOUNDS), "CI_MAX_WIDTH": CI_MAX_WIDTH,
                          "BOOT_FAIL_MAX": BOOT_FAIL_MAX, "BETA_C_TOL": BETA_C_TOL,
                          "LOC_AGREE_TOL": LOC_AGREE_TOL, "ETA_TOL": ETA_TOL, "B_BOOT": B_BOOT,
                          "FIT_WIN": list(FIT_WIN)}}

    # --- Steps A/C/D fused: the joint WM-surface fit (PRIMARY, amplitude-free) ---
    fit = _joint_wm_fit(by_L)
    out["joint_fit"] = fit
    if not fit.get("ok"):
        out.update({"JUMP_VERDICT": "NO-CONVERGENCE",
                    "reason": f"joint WM fit did not converge (n_L={fit.get('n_L')}, n_pts={fit.get('n_pts')})"})
        return out
    g_inf, c_fit, beta_c = fit["g_inf"], fit["c"], fit["beta_c"]
    out.update({"g_inf": g_inf, "c_fit": c_fit, "beta_c_fit": beta_c, "fit_rms": fit["rms"],
                "fit_n_L": fit["n_L"], "fit_n_pts": fit["n_pts"]})

    # --- Step B: corroborating v3 WM-2/pi locator (reported only; NOT in the value channel) ---
    try:
        v3adj = adjudicate_jump_v3([c for c in cells if c["L"] in v3.HELICITY_L])
        beta_c_WM = v3adj.get("beta_c_WM")
    except Exception:  # noqa: BLE001
        beta_c_WM = None
    out["beta_c_WM_v3leg"] = beta_c_WM
    out["loc_agree"] = bool(beta_c_WM is not None and abs(beta_c - beta_c_WM) <= LOC_AGREE_TOL)

    # --- Step E: seed-bootstrap CI on g_inf (re-fit the whole surface each replica) ---
    rboot = np.random.default_rng(RNG_BOOT_SEED)
    g_inf_boot, n_fail = [], 0
    for _ in range(B_BOOT):
        bL, _e = _seed_avg_curves(cells, rng_boot=rboot)
        bfit = _joint_wm_fit(bL)
        if not bfit.get("ok") or not (SANE_C_FIT[0] < bfit["c"] < SANE_C_FIT[1]):
            n_fail += 1; continue
        g_inf_boot.append(bfit["g_inf"])
    boot_fail_frac = n_fail / B_BOOT if B_BOOT else 1.0
    if g_inf_boot:
        ci_lo = float(np.percentile(g_inf_boot, 2.5)); ci_hi = float(np.percentile(g_inf_boot, 97.5))
        g_inf_se = float(np.std(g_inf_boot))
    else:
        ci_lo = ci_hi = g_inf_se = float("nan")
    out.update({"g_inf_ci95": [ci_lo, ci_hi], "g_inf_se": g_inf_se,
                "boot_fail_frac": boot_fail_frac, "n_boot_ok": len(g_inf_boot)})

    # --- Step F: independent eta(beta_c) cross-check (at the FIT's amplitude-free beta_c) ---
    eta_vals, eta_per_L = [], {}
    usable_L = []
    for L in LADDER_L:
        if _g_at_ok(by_L, L, beta_c):
            usable_L.append(L)
        e = eta_at(eta_by_L, L, beta_c)
        if e is not None:
            eta_per_L[L] = e; eta_vals.append(e)
    eta_at_bc = float(np.mean(eta_vals)) if eta_vals else float("nan")
    eta_spread = float(np.std(eta_vals)) if len(eta_vals) > 1 else float("nan")
    out.update({"usable_L": usable_L, "eta_at_bc": eta_at_bc, "eta_spread": eta_spread,
                "eta_per_L": {str(L): eta_per_L[L] for L in eta_per_L}})

    # --- §2.3 FROZEN tokens ---
    c_interior = bool(SANE_C_FIT[0] < c_fit < SANE_C_FIT[1])
    fit_ok = bool(fit["n_L"] >= MIN_FIT_L and c_interior and boot_fail_frac <= BOOT_FAIL_MAX)
    ci_width = (ci_hi - ci_lo) if (fit_ok and np.isfinite(ci_lo)) else float("inf")
    resolved = bool(fit_ok and np.isfinite(ci_width) and ci_width <= CI_MAX_WIDTH)
    within = bool(resolved and ci_lo <= TWO_OVER_PI <= ci_hi)
    at_edge = bool(abs(beta_c - BETA_C_LATTICE) <= BETA_C_TOL)
    eta_ok = bool(np.isfinite(eta_at_bc) and abs(eta_at_bc - ETA_TARGET) <= ETA_TOL)
    out["checks"] = {"fit_ok": fit_ok, "c_interior": c_interior, "resolved": resolved,
                     "ci_width": ci_width, "within_CI": within, "at_edge": at_edge, "eta_ok": eta_ok}

    if not resolved:
        why = []
        if fit["n_L"] < MIN_FIT_L: why.append(f"fit_n_L={fit['n_L']}<{MIN_FIT_L}")
        if not c_interior: why.append(f"c_fit={c_fit:.2f} at boundary")
        if boot_fail_frac > BOOT_FAIL_MAX: why.append(f"boot_fail={boot_fail_frac:.2f}>{BOOT_FAIL_MAX}")
        if np.isfinite(ci_width) and ci_width > CI_MAX_WIDTH:
            why.append(f"CI width {ci_width:.3f}>{CI_MAX_WIDTH} (g_inf under-determined at these sizes)")
        if not np.isfinite(ci_width): why.append("CI not finite")
        out.update({"JUMP_VERDICT": "NO-CONVERGENCE", "reason": "; ".join(why) or "unresolved"})
    elif within:
        out["JUMP_VERDICT"] = "JUMP-CONVERGES-TO-2/pi"
    else:
        side = "above" if TWO_OVER_PI < ci_lo else "below"
        out.update({"JUMP_VERDICT": "JUMP-ELSEWHERE",
                    "reason": f"g_inf CI [{ci_lo:.4f},{ci_hi:.4f}] excludes 2/pi={TWO_OVER_PI:.4f} "
                              f"(2/pi {side} CI) -- XY-class / WM-form alarm"})
    return out


def _g_at_ok(by_L, L, beta):
    xs, _ = _curve(by_L, L)
    return len(xs) >= 2 and (min(xs) <= beta <= max(xs))


# ============================================================================
# v3-REPRODUCTION FITTER-TRUST CHECK (the BKT-referee gate) — recover the KNOWN case
# ============================================================================
def _wm_form_grid(Ls, gs):
    """No-scipy fallback: scan the WM log-correction c; g_inf is the closed-form LS amplitude given c."""
    best = None
    for c in np.linspace(SANE_C_FIT[0] + 0.5, SANE_C_FIT[1] - 0.5, 200):
        w = 1.0 + 1.0 / (2.0 * np.log(Ls) + c)
        gi = float(np.dot(w, gs) / np.dot(w, w))
        if not (G_INF_BOUNDS[0] <= gi <= G_INF_BOUNDS[1]):
            continue
        rms = float(np.sqrt(np.mean((gs - gi * w) ** 2)))
        if best is None or rms < best[0]:
            best = (rms, gi, float(c))
    if best is None:
        raise RuntimeError("wm-form grid found no in-bound solution")
    return best[1], best[2]


def _wm_form_ginf(by_L, Lsizes, beta_c):
    """Read the seed-avg g_L(beta_c) band across Lsizes; fit the WM FORM g(L)=g_inf*(1+1/(2 ln L + c)) with
    g_inf AND c BOTH FREE (2/pi appears NOWHERE), plus v3's linear-in-1/lnL intercept as a cross-check.
    Returns dict(g_inf_wm, c_wm, g_inf_lin, gband) or None if the band is unusable (beta_c not bracketed)."""
    Ls, gs = [], []
    for L in Lsizes:
        xs = [b for b in PER_L[L][0] if not math.isnan(by_L[L][b])]
        ys = [by_L[L][b] for b in xs]
        if len(xs) < 2 or not (min(xs) <= beta_c <= max(xs)):
            return None
        Ls.append(float(L)); gs.append(float(np.interp(beta_c, xs, ys)))
    if len(Ls) < 3:
        return None
    Ls = np.asarray(Ls); gs = np.asarray(gs)

    def wm(L, gi, c):
        return gi * (1.0 + 1.0 / (2.0 * np.log(L) + c))
    try:
        if _HAVE_SCIPY:
            popt, _ = curve_fit(wm, Ls, gs, p0=[0.63, 7.5],
                                bounds=([G_INF_BOUNDS[0], SANE_C_FIT[0]], [G_INF_BOUNDS[1], SANE_C_FIT[1]]),
                                maxfev=100000)
            gi, c = float(popt[0]), float(popt[1])
        else:
            gi, c = _wm_form_grid(Ls, gs)
    except Exception:  # noqa: BLE001
        return None
    x = 1.0 / np.log(Ls); A = np.vstack([np.ones_like(x), x]).T
    lin, *_ = np.linalg.lstsq(A, gs, rcond=None)
    return {"g_inf_wm": gi, "c_wm": c, "g_inf_lin": float(lin[0]),
            "gband": {int(L): round(float(g), 4) for L, g in zip(Ls, gs)}}


def v3_repro_consistency(cells):
    """FITTER-TRUST on the KNOWN case (the BKT-referee blocker): does the WM-form fitter RECOVER v3's
    published region (beta_c^WM=1.109, g_inf=0.668) on v3's 4-size data?  The production 5-free-param joint
    fit (adjudicate_value_v4) is UNDER-CONSTRAINED at 4 sizes (needs MIN_FIT_L=5; a free fit there collapses
    to the parameter bounds), so this leg does the PROFILED consistency check the production channel does
    NOT: (a) LOCATION -- pin beta_c to v3's own amplitude-free location (adjudicate_jump_v3 on v3's cells,
    reproduces beta_c^WM deterministically); (b) VALUE -- read the seed-avg g_L(beta_c) band and fit the WM
    FORM g(L)=g_inf*(1+1/(2 ln L + c)) with g_inf AND c BOTH FREE (2/pi NOWHERE), cross-checked by v3's own
    linear-in-1/lnL read; (c) a seed-bootstrap CI on the WM g_inf (reported error bar; PASS reads the
    deterministic point estimate).  This REPRODUCES a KNOWN result -- it is reported, NEVER fed into the
    production value channel, which keeps g_inf genuinely FREE on the L=256 ladder.  Anti-smuggling intact:
    the recovered g_inf (WM 0.649 / linear 0.6676) is ABOVE 2/pi, proving the fit does not snap to 2/pi."""
    Lsizes = sorted(set(c["L"] for c in cells))
    # (a) LOCATION: v3's own adjudicator on v3's own cells (reproduces beta_c^WM)
    try:
        v3adj = adjudicate_jump_v3(cells)
        beta_c = v3adj.get("beta_c_WM")
    except Exception:  # noqa: BLE001
        beta_c = None
    if beta_c is None:
        return {"pass": False, "reason": "v3 locator did not return beta_c_WM", "Lsizes": Lsizes}

    # (b) VALUE: free-(g_inf,c) WM-FORM fit of the g_L(beta_c) band + linear-in-1/lnL cross-check
    by_L, _ = _seed_avg_curves(cells)
    pt = _wm_form_ginf(by_L, Lsizes, beta_c)
    if pt is None:
        return {"pass": False, "reason": "WM-form fit failed on v3 band", "beta_c": float(beta_c),
                "Lsizes": Lsizes}

    # (c) seed-bootstrap CI on the WM-form g_inf (reported honest error bar)
    rng = np.random.default_rng(RNG_BOOT_SEED)
    boot, nfail = [], 0
    for _ in range(V3_REPRO_BOOT):
        bL, _e = _seed_avg_curves(cells, rng_boot=rng)
        r = _wm_form_ginf(bL, Lsizes, beta_c)
        if r is None:
            nfail += 1; continue
        boot.append(r["g_inf_wm"])
    ci = ([float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))]
          if boot else [float("nan"), float("nan")])

    # tokens: recover v3's KNOWN region (location + BOTH value reads), and NOT snap to 2/pi
    beta_c_ok = bool(abs(beta_c - V3_BETA_C_REF) <= V3_REPRO_BC_TOL)
    ginf_wm_ok = bool(abs(pt["g_inf_wm"] - V3_G_INF_REF) <= V3_REPRO_G_TOL)
    ginf_lin_ok = bool(abs(pt["g_inf_lin"] - V3_G_INF_REF) <= V3_REPRO_G_TOL)
    no_snap = bool(pt["g_inf_wm"] > TWO_OVER_PI)
    ok = bool(beta_c_ok and ginf_wm_ok and ginf_lin_ok and no_snap)
    return {"pass": ok, "beta_c": float(beta_c), "g_inf_wm": pt["g_inf_wm"], "c_wm": pt["c_wm"],
            "g_inf_lin": pt["g_inf_lin"], "g_inf_wm_ci95": ci, "boot_fail": int(nfail),
            "gband": pt["gband"], "Lsizes": Lsizes,
            "checks": {"beta_c_ok": beta_c_ok, "ginf_wm_ok": ginf_wm_ok,
                       "ginf_lin_ok": ginf_lin_ok, "no_2pi_snap": no_snap},
            "refs": {"V3_G_INF_REF": V3_G_INF_REF, "V3_BETA_C_REF": V3_BETA_C_REF,
                     "V3_REPRO_G_TOL": V3_REPRO_G_TOL, "V3_REPRO_BC_TOL": V3_REPRO_BC_TOL}}


# ============================================================================
# RUNTIME PROJECTION (honest; on-machine micro-benchmark x frozen ladder, worst-case burn)
# ============================================================================
def project_runtime():
    PI, PJ, N = lattice_neighbors(128)
    rng = np.random.default_rng(0)
    theta = rng.uniform(-math.pi, math.pi, N)
    noise = math.sqrt(2.0 * D_FIXED * DT)
    for _ in range(10):
        g = grad_H_bonds(theta, PI, PJ, N, 1.12); theta = theta - g * DT + noise * rng.standard_normal(N)
    nb = 60; t0 = time.time()
    for _ in range(nb):
        g = grad_H_bonds(theta, PI, PJ, N, 1.12); theta = theta - g * DT + noise * rng.standard_normal(N)
    sps = (time.time() - t0) / nb / N

    worst = typ = 0.0
    per_L = {}
    for L in LADDER_L:
        betas, seeds, an, bmin, bmax, nsamp, se = PER_L[L]
        sw = an + bmax + nsamp * se
        st = an + (bmin + bmax) // 2 + nsamp * se
        cw = sw * L * L * len(betas) * len(seeds) * sps
        ct = st * L * L * len(betas) * len(seeds) * sps
        worst += cw; typ += ct
        per_L[str(L)] = {"cells": len(betas) * len(seeds), "worst_min": cw / 60.0, "typ_min": ct / 60.0}
    total_cells = sum(len(PER_L[L][0]) * len(PER_L[L][1]) for L in LADDER_L)
    return {"sec_per_site_step": sps, "cells_total": total_cells, "per_L": per_L,
            "projected_h_worst": worst / 3600.0, "projected_h_typ": typ / 3600.0,
            "budget_h": BUDGET_HOURS, "under_budget": bool(worst / 3600.0 < BUDGET_HOURS)}


# ============================================================================
# SYNTHETICS for the adjudicator smoke (planted g_inf; proves both-way + anti-smuggling)
# ============================================================================
def _synthetic_cells(g_inf_true, c_true=7.0, noise=0.0, seed=0, n_seeds=16):
    """Cells whose seed-averaged surface follows the JOINT model the adjudicator fits:
        g(L,beta) = g_inf_true*(1+1/(2 ln L + c_true)) + 1.6*(beta-beta_c) + 0.3*(beta-beta_c)^2
    (beta_c=1.10) plus per-seed gaussian noise, with n_seeds seeds/cell so the seed-bootstrap has
    resolution.  eta baked as 1/(2 pi g_at_bc) purely to exercise the eta WIRING (NOT how real eta is
    measured).  These synthetics are chosen to drive each token branch -- they are NOT physics."""
    rng = np.random.default_rng(seed)
    cells = []
    bc = 1.10
    for L in LADDER_L:
        betas = PER_L[L][0]
        lift = g_inf_true / (2.0 * math.log(L) + c_true)
        g_bc = g_inf_true + lift
        eta = 1.0 / (2.0 * math.pi * max(g_bc, 1e-3))
        cr = [max(1e-6, r ** (-eta)) for r in range(1, L // 2 + 1)]
        for beta in betas:
            base = g_inf_true + lift + 1.6 * (beta - bc) + 0.3 * (beta - bc) ** 2
            for sd in range(n_seeds):
                g = max(0.02, base + (noise * rng.standard_normal() if noise else 0.0))
                cells.append({"L": L, "beta": beta, "seed": sd, "beta_upsilon": g, "upsilon_tilde": g / beta,
                              "censored": False, "eta": eta, "corr_r": cr})
    return cells


# ============================================================================
# SMOKE — machinery only (NOT the verdict)
# ============================================================================
def _r4(v):
    """Round for console printing; pass through None/NaN safely."""
    return round(v, 4) if isinstance(v, (int, float)) and v == v else v


def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"mode": "smoke", "frozen_constants": frozen_constants()}
    print("=" * 96)
    print("HELICITY V4 [SMOKE] — machinery only (NOT the verdict)")
    print("=" * 96)

    # --- SMOKE 0: v3 BIT-REPRODUCTION (v4 cell runner == run_helicity_cell_v3, same schedule) ---
    print("\n[0] v3 BIT-REPRODUCTION: run_helicity_cell_v4 (v3 schedule) == run_helicity_cell_v3 to <1e-12")
    L0, b0, sd0 = 24, 1.12, 101
    c3 = run_helicity_cell_v3(L0, b0, sd0, ordered_start=True, n_anneal=6000,
                              n_burn_min=6000, n_burn_max=10000, n_samples=800, sample_every=10)
    c4 = run_helicity_cell_v4(L0, b0, sd0, ordered_start=True, n_anneal=6000,
                              n_burn_min=6000, n_burn_max=10000, n_samples=800, sample_every=10,
                              measure_corr=True)
    d_ups = abs(c3["upsilon_tilde"] - c4["upsilon_tilde"])
    repro_ok = d_ups < 1e-12 and (c3["n_burned"] == c4["n_burned"])
    out["v3_bit_repro"] = {"upsilon_v3": c3["upsilon_tilde"], "upsilon_v4": c4["upsilon_tilde"],
                           "max_abs_diff": d_ups, "eta_v4": c4.get("eta"), "pass": bool(repro_ok)}
    print(f"    Upsilon_v3={c3['upsilon_tilde']:+.8f} Upsilon_v4={c4['upsilon_tilde']:+.8f} "
          f"|diff|={d_ups:.2e} burn_eq={c3['n_burned']==c4['n_burned']} eta_v4={c4.get('eta')}  "
          f"{'PASS' if repro_ok else 'FAIL'}")

    # --- SMOKE 1: v3-DATA REPRODUCTION — FITTER-TRUST on the KNOWN case (the BKT-referee gate) ---
    print("\n[1] v3-DATA REPRODUCTION (fitter-trust): recover v3's KNOWN region on v3's 4-size data")
    v3path = os.path.join(here, "helicity_v3_results.json")
    if os.path.exists(v3path):
        v3cells = json.load(open(v3path))["cells"]
        rep = v3_repro_consistency(v3cells)
        out["v3_data_repro"] = rep
        print(f"    v3 data (sizes {rep.get('Lsizes')}) -> beta_c={rep.get('beta_c')} "
              f"g_inf(WM-form, free g_inf&c)={_r4(rep.get('g_inf_wm'))} "
              f"CI95={[_r4(x) for x in rep.get('g_inf_wm_ci95', [])]} c={_r4(rep.get('c_wm'))}")
        print(f"    g_inf(linear-1/lnL, v3's own read)={_r4(rep.get('g_inf_lin'))} (v3 published 0.6676); "
              f"gband={rep.get('gband')}")
        print(f"    recover v3 region (beta_c~1.109, g_inf~0.668; WM-form pulls to ~0.649, ABOVE 2/pi=no snap): "
              f"{'PASS' if rep['pass'] else 'FAIL'}  checks={rep.get('checks')}")
        if not rep["pass"]:
            print(f"    reason: {rep.get('reason', 'token(s) out of tolerance')}")
    else:
        out["v3_data_repro"] = {"pass": False, "reason": "helicity_v3_results.json absent"}
        print("    helicity_v3_results.json ABSENT — cannot reproduce (FAIL)")

    # --- SMOKE 2: THE LADDER RUNS TINY — v4 cell (C(r)+eta+censor) end-to-end at small L/short steps ---
    print("\n[2] LADDER-TINY: v4 cell runner (C(r)+eta+censor) end-to-end, small L/short steps")
    tiny = run_helicity_cell_v4(32, 1.12, 101, ordered_start=True, n_anneal=2000,
                                n_burn_min=2000, n_burn_max=4000, n_samples=400, sample_every=10)
    tiny_ok = (tiny.get("eta") is not None) and ("corr_r" in tiny) and (len(tiny["corr_r"]) == 16) \
        and isinstance(tiny["censored"], bool)
    out["ladder_tiny"] = {"beta_upsilon": tiny["beta_upsilon"], "eta": tiny["eta"],
                          "censored": tiny["censored"], "n_corr": len(tiny.get("corr_r", [])),
                          "pass": bool(tiny_ok)}
    print(f"    L=32 tiny: beta*Upsilon={tiny['beta_upsilon']:+.4f} eta={tiny['eta']} "
          f"censored={tiny['censored']} C(r)_pts={len(tiny.get('corr_r', []))}  "
          f"{'PASS' if tiny_ok else 'FAIL'}")

    # --- SMOKE 3: FITTER + ADJUDICATOR both-way on synthetics (incl. ANTI-SMUGGLING) ---
    print("\n[3] ADJUDICATOR both-way on synthetics (ANTI-SMUGGLING: planted g_inf=0.80 must NOT snap to 2/pi)")
    syn_2pi = adjudicate_value_v4(_synthetic_cells(TWO_OVER_PI, noise=0.002, seed=1))     # -> CONVERGES
    syn_hi = adjudicate_value_v4(_synthetic_cells(0.80, noise=0.002, seed=2))            # -> ELSEWHERE
    syn_few = adjudicate_value_v4([c for c in _synthetic_cells(TWO_OVER_PI, noise=0.002, seed=3)
                                   if c["L"] in (32, 48, 64)])                            # -> NO-CONVERGENCE
    t_2pi = syn_2pi["JUMP_VERDICT"]; t_hi = syn_hi["JUMP_VERDICT"]; t_few = syn_few["JUMP_VERDICT"]
    gi_hi = syn_hi.get("g_inf")
    # ANTI-SMUGGLING: planted g_inf=0.80 must be RECOVERED well ABOVE 2/pi (NOT snapped to 2/pi) => ELSEWHERE
    antismuggle = (gi_hi is not None and gi_hi > 0.70 and t_hi == "JUMP-ELSEWHERE")
    both_way = (t_2pi == "JUMP-CONVERGES-TO-2/pi") and (t_hi == "JUMP-ELSEWHERE") \
        and (t_few == "NO-CONVERGENCE")
    out["adjudicator_bothway"] = {
        "planted_2overpi": {"g_inf": syn_2pi.get("g_inf"), "ci": syn_2pi.get("g_inf_ci95"), "token": t_2pi},
        "planted_0.80": {"g_inf": gi_hi, "ci": syn_hi.get("g_inf_ci95"), "token": t_hi},
        "few_sizes": {"token": t_few, "reason": syn_few.get("reason")},
        "anti_smuggling_pass": bool(antismuggle), "both_way_pass": bool(both_way),
        "pass": bool(both_way and antismuggle)}
    print(f"    planted g_inf=2/pi  -> g_inf={syn_2pi.get('g_inf'):.4f} CI={[round(x,3) for x in syn_2pi.get('g_inf_ci95')]} token={t_2pi}")
    print(f"    planted g_inf=0.80  -> g_inf={gi_hi:.4f} CI={[round(x,3) for x in syn_hi.get('g_inf_ci95')]} token={t_hi}  "
          f"(ANTI-SMUGGLING: g_inf>0.70 not 2/pi: {'PASS' if antismuggle else 'FAIL'})")
    print(f"    few sizes (3<{MIN_FIT_L}) -> token={t_few}")
    print(f"    -> three-way discrimination (CONVERGES / ELSEWHERE / NO-CONVERGENCE): {'PASS' if both_way else 'FAIL'}")

    # --- SMOKE 4: runtime projection (< BUDGET_HOURS) ---
    print("\n[4] RUNTIME PROJECTION (on-machine micro-benchmark x frozen ladder, worst-case burn):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/site-step(L=128)={proj['sec_per_site_step']:.2e}  cells={proj['cells_total']} "
          f"ladder L={LADDER_L}")
    for L in LADDER_L:
        p = proj["per_L"][str(L)]
        print(f"      L={L:4d}: {p['cells']:2d} cells  worst {p['worst_min']:6.1f} min  typ {p['typ_min']:6.1f} min")
    print(f"    projected: WORST {proj['projected_h_worst']:.2f} h | typ {proj['projected_h_typ']:.2f} h "
          f"(budget {proj['budget_h']:.1f} h) -> {'UNDER BUDGET' if proj['under_budget'] else 'OVER BUDGET'}")

    # --- gate self-check ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": PREREG}
    print(f"\n[GATE] prereg '{PREREG}' committed-clean = {ok} ({why})")

    out["smoke_pass"] = bool(out["v3_bit_repro"]["pass"] and out["v3_data_repro"]["pass"]
                             and out["ladder_tiny"]["pass"] and out["adjudicator_bothway"]["pass"]
                             and proj["under_budget"])
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"SMOKE SUMMARY: v3_bit_repro={out['v3_bit_repro']['pass']} "
          f"v3_data_repro={out['v3_data_repro']['pass']} ladder_tiny={out['ladder_tiny']['pass']} "
          f"adjudicator={out['adjudicator_bothway']['pass']} under_budget={proj['under_budget']}  => "
          f"{'ALL PASS' if out['smoke_pass'] else 'FAIL'}")
    print(f"({out['runtime_seconds']}s) — SMOKE proves machinery only; the VERDICT is GATED on {PREREG} "
          f"committed clean AND --run --confirm-verdict.")
    print("=" * 96)
    with open(os.path.join(here, "helicity_v4_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


def frozen_constants():
    return {"K_BKT_import_ROLE": "[UNIV-2/pi]/[RENORM-Upsilon] renormalized universal jump VALUE "
                                 "(NOT bare coupling); enters ONLY the adjudication comparison",
            "TWO_OVER_PI": TWO_OVER_PI, "eta_target_1over4": ETA_TARGET, "D_fixed": D_FIXED, "DT": DT,
            "ladder_L": LADDER_L, "L_large_block": L_LARGE_BLOCK,
            "per_L_schedule": {str(L): {"betas": PER_L[L][0], "seeds": PER_L[L][1], "anneal": PER_L[L][2],
                                        "burn_min": PER_L[L][3], "burn_max": PER_L[L][4],
                                        "n_samples": PER_L[L][5], "sample_every": PER_L[L][6]}
                               for L in LADDER_L},
            "censor_rule": "NOT(ups_stationary AND non_negative) [v3, imported]; r-plateau only sizes burn",
            "ups_stat_tol": UPS_STAT_TOL, "ups_neg_floor": UPS_NEG_FLOOR,
            "wm_form": "joint surface g(L,b)=g_inf*(1+1/(2 ln L+c))+S*(b-beta_c)+Q*(b-beta_c)^2; "
                       "g_inf,c,beta_c,S,Q ALL FREE & bounded; at b=beta_c -> WM form; 2/pi NOT in the fit",
            "beta_c_route": "AMPLITUDE-FREE (free param of the joint WM-surface fit) [PRIMARY]; "
                            "v3 WM-2/pi locator [CORROB, reported only]",
            "fit_win": list(FIT_WIN), "fit_L": FIT_L, "g_inf_bounds": list(G_INF_BOUNDS),
            "eta_route": "eta = -slope log C(r) vs log r, C(r) via FFT structure factor [INDEPENDENT of Upsilon]",
            "B_boot": B_BOOT, "min_fit_L": MIN_FIT_L, "sane_c_fit": list(SANE_C_FIT),
            "ci_max_width": CI_MAX_WIDTH, "boot_fail_max": BOOT_FAIL_MAX,
            "beta_c_lattice_import": BETA_C_LATTICE, "beta_c_tol": BETA_C_TOL, "loc_agree_tol": LOC_AGREE_TOL,
            "eta_tol": ETA_TOL, "budget_hours": BUDGET_HOURS,
            "imported_from": "helicity_v3.py (anneal_from_order, estimator_from_moments, run_helicity_cell_v3, "
                             "adjudicate_jump_v3) -> edge_memory_v2.py (lattice/estimator primitives)"}


# ============================================================================
# THE GIT GATE (copied verbatim from helicity_v3.py) — new PREREG path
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
    print("=" * 96)
    print("HELICITY V4 [VERDICT] — the frozen ladder to L=256 (THIS is the pre-registered run)")
    print("=" * 96)
    results = {"mode": "verdict", "frozen_constants": frozen_constants(), "cells": []}
    for L in LADDER_L:
        betas, seeds, an, bmin, bmax, nsamp, se = PER_L[L]
        for beta in betas:
            for seed in seeds:
                c = run_helicity_cell_v4(L, beta, seed, ordered_start=True, n_anneal=an,
                                         n_burn_min=bmin, n_burn_max=bmax, n_samples=nsamp, sample_every=se,
                                         measure_corr=True)
                results["cells"].append(c)
                print(f"  L={L:3d} beta={beta:.3f} seed{seed}: beta*Upsilon={c['beta_upsilon']:+.4f} "
                      f"eta={c['eta']} r={c['r_mean']:.3f} burn={c['n_burned']} "
                      f"CENSORED={int(c['censored'])}")
    adj = adjudicate_value_v4(results["cells"])
    results["value_verdict"] = adj
    results["VERDICT"] = {"JUMP VALUE (g_inf vs 2/pi)": adj["JUMP_VERDICT"]}
    results["n_censored"] = sum(1 for c in results["cells"] if c["censored"])
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"FROZEN VALUE VERDICT: {adj['JUMP_VERDICT']}")
    print(f"  beta_c^fit={adj.get('beta_c_fit')} (WM-2/pi leg={adj.get('beta_c_WM_v3leg')}) "
          f"g_inf(FREE-WM)={adj.get('g_inf')} CI95={adj.get('g_inf_ci95')} c_fit={adj.get('c_fit')}")
    print(f"  eta(beta_c)={adj.get('eta_at_bc')} (target 1/4) usable_L={adj.get('usable_L')} "
          f"reason={adj.get('reason','')}")
    print("=" * 96)
    with open(os.path.join(here, "helicity_v4_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery only (fast, default); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict ladder (GATED)")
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
