#!/usr/bin/env python3
"""
THE NUMERIC SQUEEZE PRE-TEST (2026-07-08) — the falsifiable on-lattice test of the H3 SQUEEZE.

Pre-registration: docs/SQUEEZE_PRETEST_PREREG_2026-07-08.md (FROZEN — the rig REFUSES --run until the
prereg is git-committed clean; the git-gate is copied verbatim from helicity_v3.py:547-568).

THE PREDICTION (H3_SQUEEZE §8, the kernel side = nk_squeeze in NelsonKosterlitz.lean):
  the decay-CHARACTER flip (power-law <-> exponential two-point decay) must COINCIDE with the
  K_R = 2/pi crossing (the F=0 point).  On our lattice: the coupling beta_x where g(r)=<cos(theta_r-
  theta_0)> flips power<->exponential must equal the coupling beta_c where the MEASURED renormalized
  stiffness K_R(beta)=beta*Upsilon_tilde(beta) crosses 2/pi.  NO 2/pi is fed into the character test.

THIS RIG REUSES THE FROZEN MACHINERY (does NOT fork it):
  * edge_memory_v2.py : lattice_neighbors, x_bonds, grad_H_bonds, D_FIXED, DT, K_BKT, BETA_BKT_LATTICE_REF,
                        _interp_cross
  * helicity_v3.py    : anneal_from_order, estimator_from_moments (K-reduced Upsilon_tilde, IDENTICAL to
                        edge_memory_v2.py:583-587), the ordered-start equilibration + stationarity censor
  * edge_memory_test.py : _ols_loglin, _ols_loglog, _aic, _bow, _runs_z  (the FROZEN exp-vs-power
                        discriminator primitives) — reused for the SPATIAL two-point function g(r).

The ONLY new observable is the spatial two-point function g(r); the ONLY new arithmetic is the
spatial-adapted classifier (§3 of the prereg), built on the imported fit primitives.

FROZEN both-way verdict tokens (prereg §4):
  CROSSOVER-COINCIDES  |beta_x - beta_c| <  BX_TOL  => the squeeze picture HOLDS on our object
  CROSSOVER-DISPLACED  |beta_x - beta_c| >= BX_TOL  => the squeeze picture FAILS (major honest negative)
  UNRESOLVED           < MIN_USABLE_L sizes resolve both a crossing and a flip => honest null

Run:  python3 squeeze_pretest.py --smoke                     # machinery only (default); NOT the verdict
      python3 squeeze_pretest.py --run --confirm-verdict     # GATED verdict grid (prereg committed clean)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

# --- IMPORT the FROZEN rigs (do not fork) -----------------------------------------------------------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edge_memory_v2 import (  # noqa: E402
    lattice_neighbors, x_bonds, grad_H_bonds, _interp_cross,
    D_FIXED, DT, K_BKT, BETA_BKT_LATTICE_REF,
)
from helicity_v3 import anneal_from_order, estimator_from_moments  # noqa: E402
from edge_memory_test import _ols_loglin, _ols_loglog, _aic, _bow, _runs_z  # noqa: E402

JUMP_TARGET = K_BKT  # 2/pi = 0.63662... the Nelson-Kosterlitz UNIVERSAL line; the F=0 point (K_R=2/pi).
PREREG = "docs/SQUEEZE_PRETEST_PREREG_2026-07-08.md"

# ============================================================================
# FROZEN GRID (prereg §2)
# ============================================================================
SQUEEZE_L = [16, 24, 32, 48]                                            # FSS ladder (H3_SQUEEZE §8)
SEEDS = [101, 102, 103]                                                 # 3 seeds (helicity floor)
BETA_GRID = [0.70, 0.80, 0.90, 1.00, 1.05, 1.09, 1.11, 1.13, 1.15, 1.20, 1.30]
                                        # straddles beta_c ~ 1.1; low betas (0.70,0.80) anchor the
                                        # confined-ξ EXPONENTIAL end (ξ << L/2), high betas the QLRO end

# --- equilibration (imported convention) ---
K_DEEP_ORDER = 4.0
N_ANNEAL = 15_000            # ordered-start ramp K_DEEP -> beta (helicity_v3 convention)
N_BURN = 30_000             # post-anneal burn to the equilibrium dilute vortex gas
N_SAMPLES = 2_000           # equilibrium configs into g(r) + helicity moments
SAMPLE_EVERY = 10           # decorrelation stride

# --- helicity stationarity censor (helicity_v3 convention) ---
UPS_STAT_TOL = 0.10         # |Upsilon(2nd half) - Upsilon(1st half)| <= this => stationary
UPS_NEG_FLOOR = 0.05        # Upsilon < -this => trapped vortex / unphysical => CENSOR

# ============================================================================
# FROZEN SPATIAL DISCRIMINATOR thresholds (prereg §3) — LOOSER than the temporal fitter (no 2-decade
# scale-free floor) because the test is which model WINS the character, not a scale-free certification.
# ============================================================================
R_LO = 1                    # first spatial lag
G_FLOOR = 1e-3              # stop the window where g(r) first falls to the noise floor
DECR_SLACK = 0.05          # stop the window at the plateau onset (first r with g rising > 5% above prev)
MIN_POINTS_SP = 6           # need >= this many positive decreasing points to classify
# --- the FSS box-saturation character (primary; H3_SQUEEZE §8 "ξ~L saturation flags QLRO") ---
SAT_FRAC = 0.5             # QLRO(POWER) iff ξ_fit >= SAT_FRAC*(L/2) (box-limited); else EXPONENTIAL (confined)
R2_FLOOR_SP = 0.90         # loose winning-model R^2 floor (the ξ-ratio is the primary signal)
ETA_BAND = (0.01, 2.5)     # physical power-law exponent band (QLRO eta small; disordered slope can be large)
# --- recorded diagnostics only (the imported edge_memory discriminator; NOT gated) ---
DAIC_MIN_SP = 6.0          # AIC_exp - AIC_pow (>0 favours power) — RECORDED
CURV_RATIO_MIN_SP = 2.0    # residual-bow ratio (anti-mirage) — RECORDED

# ============================================================================
# FROZEN ADJUDICATOR tolerances (prereg §4)
# ============================================================================
BX_TOL = 0.06              # |beta_x - beta_c| < this => COINCIDES (matches helicity_v3 BETA_C_TOL)
DRIFT_TOL = 0.06           # beta_x FSS-drift across sizes >= this => the crossover has NOT converged
                           # (finite-size rounding, BKT ξ-divergence) => UNRESOLVED, not a false DISPLACED
MIN_USABLE_L = 3           # >= this many sizes must yield a beta_c crossing (and >=2 sizes a beta_x flip)


# ============================================================================
# THE SPATIAL TWO-POINT FUNCTION g(r) = <cos(theta_x - theta_{x+r})>, axis-averaged on the L x L torus
# ============================================================================
def gr_accumulate(theta, L, acc):
    """Add this config's axis-averaged two-point function to the accumulator array acc[1..L//2].
    g(d) = mean over grid, both axes, of Re( z * conj(shift(z,d)) ) = <cos(theta - theta_shift)>.
    Uses np.roll on the L x L complex field (site index i = row*L + col, edge_memory_v2 convention)."""
    z = np.exp(1j * theta).reshape(L, L)
    for d in range(1, L // 2 + 1):
        gx = np.real(z * np.conj(np.roll(z, -d, axis=1))).mean()   # horizontal separation d
        gy = np.real(z * np.conj(np.roll(z, -d, axis=0))).mean()   # vertical separation d
        acc[d] += 0.5 * (gx + gy)


# ============================================================================
# ONE CELL — ordered-start equilibration -> sample g(r) + helicity moments on the SAME configs
# ============================================================================
def run_squeeze_cell(L, beta, seed, *, n_anneal=N_ANNEAL, n_burn=N_BURN, n_samples=N_SAMPLES,
                     sample_every=SAMPLE_EVERY, dt=DT):
    """Equilibrate at (L,beta) via the frozen ordered-start anneal + burn, then sample equilibrium configs
    accumulating BOTH the spatial g(r) (character leg) and the K-reduced helicity moments (K_R leg).
    Returns a cell dict; `censored=True` means the helicity leg FAILED the stationarity gate."""
    PI, PJ, N = lattice_neighbors(L)
    PIx, PJx = x_bonds(L)
    K = beta
    rng = np.random.default_rng(seed + 1500)
    noise = math.sqrt(2.0 * D_FIXED * dt)

    # --- ordered-start anneal (imported) then burn ---
    theta = np.zeros(N)
    theta = anneal_from_order(theta, PI, PJ, N, beta, n_anneal, rng, dt, k_deep=K_DEEP_ORDER)
    for _ in range(n_burn):
        theta = theta - grad_H_bonds(theta, PI, PJ, N, K) * dt + noise * rng.standard_normal(N)

    # --- sampling: g(r) accumulator + half-split helicity accumulators (for the stationarity censor) ---
    gacc = np.zeros(L // 2 + 1)
    half = n_samples // 2
    hacc = [dict(s_cos=0.0, s_I=0.0, s_I2=0.0, s_r=0.0, cnt=0) for _ in range(2)]
    step, cnt = 0, 0
    while cnt < n_samples:
        theta = theta - grad_H_bonds(theta, PI, PJ, N, K) * dt + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            gr_accumulate(theta, L, gacc)
            d = theta[PIx] - theta[PJx]
            cval = float(np.sum(np.cos(d)))
            Ix = float(np.sum(np.sin(d)))
            rval = abs(np.mean(np.exp(1j * theta)))
            h = 0 if cnt < half else 1
            a = hacc[h]
            a["s_cos"] += cval; a["s_I"] += Ix; a["s_I2"] += Ix * Ix; a["s_r"] += rval; a["cnt"] += 1
            cnt += 1

    g_of_r = (gacc / n_samples).tolist()  # index d = 0..L//2 ; g[0] is the raw (uncounted) 0-shift slot

    # --- helicity K_R = beta * Upsilon_tilde, with the half-split stationarity censor (helicity_v3) ---
    tot = dict(s_cos=hacc[0]["s_cos"] + hacc[1]["s_cos"], s_I=hacc[0]["s_I"] + hacc[1]["s_I"],
               s_I2=hacc[0]["s_I2"] + hacc[1]["s_I2"], s_r=hacc[0]["s_r"] + hacc[1]["s_r"],
               cnt=hacc[0]["cnt"] + hacc[1]["cnt"])
    _, _, ups = estimator_from_moments(tot["s_cos"], tot["s_I"], tot["s_I2"], tot["cnt"], N, beta)
    _, _, ups1 = estimator_from_moments(hacc[0]["s_cos"], hacc[0]["s_I"], hacc[0]["s_I2"], hacc[0]["cnt"], N, beta)
    _, _, ups2 = estimator_from_moments(hacc[1]["s_cos"], hacc[1]["s_I"], hacc[1]["s_I2"], hacc[1]["cnt"], N, beta)
    r_mean = tot["s_r"] / tot["cnt"]
    ups_drift = abs(ups2 - ups1)
    ups_stationary = ups_drift <= UPS_STAT_TOL
    non_negative = ups >= -UPS_NEG_FLOOR
    censored = not (ups_stationary and non_negative)

    fit = classify_gr(g_of_r, L)

    return {"L": L, "beta": beta, "seed": seed, "N": N,
            "upsilon_tilde": float(ups), "K_R": float(beta * ups), "r_mean": float(r_mean),
            "ups_drift": float(ups_drift), "ups_stationary": bool(ups_stationary),
            "non_negative": bool(non_negative), "censored": bool(censored),
            "g_of_r": g_of_r, "character": fit["token"], "fit": fit}


# ============================================================================
# THE SPATIAL DISCRIMINATOR — power-law g~r^-eta vs exponential g~e^-r/xi (imported fit primitives)
# ============================================================================
def classify_gr(g_of_r, L):
    """FROZEN spatial model-comparison of g(r): power-law vs exponential, with the anti-mirage curvature
    guard (prereg §3). g_of_r[d] = axis-averaged two-point at separation d (index 0 unused). Returns a
    dict with token POWER / EXPONENTIAL / AMBIGUOUS(<reason>)."""
    g = np.asarray(g_of_r, float)
    hi_cap = L // 2
    # window = the DECREASING ENVELOPE r in [R_LO, hi_cap]: positive (g > G_FLOOR) AND still falling.
    # The torus makes g(r) plateau (QLRO: g((L/2))~(L/2)^-eta ; disordered: g->m^2~r_mean^2); fitting into
    # the plateau flattens BOTH shapes -> AMBIGUOUS. Restricting to the decreasing prefix gives the pure
    # power (QLRO, monotone to L/2) and pure exp (disordered, decay before the plateau onset) a fair fit.
    rs, gs = [], []
    prev = None
    for d in range(R_LO, hi_cap + 1):
        gd = g[d]
        if gd <= G_FLOOR:
            break
        if prev is not None and gd > prev * (1.0 + DECR_SLACK):   # plateau / noise uptick onset
            break
        rs.append(d); gs.append(gd); prev = gd
    rs = np.asarray(rs, float); gs = np.asarray(gs, float)
    if len(rs) < MIN_POINTS_SP:
        return {"token": f"AMBIGUOUS(too-few-points={len(rs)})", "n_points": int(len(rs))}
    decades = math.log10(rs[-1] / rs[0]) if rs[0] > 0 else 0.0
    logr = np.log(rs)
    logg = np.log(gs)

    a_e, b_e, rss_e, r2_e, res_e = _ols_loglin(rs, logg)       # exponential: log g = a + b r  (xi=-1/b)
    a_p, b_p, rss_p, r2_p, res_p = _ols_loglog(logr, logg)     # power:       log g = a + b log r (eta=-b)
    eta = -b_p
    xi = (-1.0 / b_e) if b_e < 0 else float("inf")

    daic = _aic(rss_e, len(rs)) - _aic(rss_p, len(rs))         # >0 favours power, <0 favours exp
    bow_exp = _bow(rs, res_e)                                  # systematic curvature of each fit
    bow_pow = _bow(logr, res_p)
    curv_ratio_exp_over_pow = bow_exp / (bow_pow + 1e-12)      # >1 => exp is the worse shape
    curv_ratio_pow_over_exp = bow_pow / (bow_exp + 1e-12)      # >1 => power is the worse shape

    # THE FSS BOX-SATURATION CHARACTER (prereg §3, H3_SQUEEZE §8: "the ξ ~ L saturation flags QLRO").
    # Near β_c the disordered ξ diverges (BKT essential singularity), so a per-cell power-vs-exp AIC token
    # misreads a large-ξ (ξ ≳ box) disordered curve as POWER on a small box. The FSS-honest character is
    # whether the fitted ξ is BOX-LIMITED (ξ ≳ SAT_FRAC·L/2 → QLRO/power, correlation spans the box, ξ→∞
    # as L→∞) or CONFINED (ξ < SAT_FRAC·L/2 → exponential, a finite ξ_∞). The dAIC / curvature / runs-z
    # are RECORDED as diagnostics; the box-saturation ξ-ratio is the character (with a loose fit floor).
    xi_ratio = (xi / hi_cap) if math.isfinite(xi) else float("inf")   # ξ_fit / (L/2)
    out = {"n_points": int(len(rs)), "r_lo": int(rs[0]), "r_hi": int(rs[-1]), "decades": float(decades),
           "eta": float(eta), "xi": float(xi), "xi_ratio": float(xi_ratio),
           "delta_aic_exp_minus_pow": float(daic), "r2_exp": float(r2_e), "r2_pow": float(r2_p),
           "bow_exp": float(bow_exp), "bow_pow": float(bow_pow),
           "curv_ratio_exp_over_pow": float(curv_ratio_exp_over_pow),
           "runs_z_exp": float(_runs_z(res_e)), "runs_z_pow": float(_runs_z(res_p))}

    power_ok = (xi_ratio >= SAT_FRAC and r2_p >= R2_FLOOR_SP and ETA_BAND[0] < eta < ETA_BAND[1])
    exp_ok = (xi_ratio < SAT_FRAC and r2_e >= R2_FLOOR_SP)
    if power_ok:
        out["token"] = "POWER"
    elif exp_ok:
        out["token"] = "EXPONENTIAL"
    else:
        reasons = []
        if xi_ratio >= SAT_FRAC and r2_p < R2_FLOOR_SP:
            reasons.append(f"box-limited-but-poor-power-fit(r2={r2_p:.2f})")
        elif xi_ratio < SAT_FRAC and r2_e < R2_FLOOR_SP:
            reasons.append(f"confined-but-poor-exp-fit(r2={r2_e:.2f})")
        elif not (ETA_BAND[0] < eta < ETA_BAND[1]):
            reasons.append(f"eta-out-of-band({eta:.2f})")
        out["token"] = "AMBIGUOUS(" + ",".join(reasons or ["indecisive"]) + ")"
    return out


# ============================================================================
# THE FROZEN ADJUDICATOR (prereg §4) — beta_c (F=0 crossing) vs beta_x (character flip)
# ============================================================================
def _beta_c_for_L(cells_L):
    """beta_c(L): the seed-averaged universal line g_univ(beta)=beta*Upsilon_tilde crossing 2/pi.
    Uses only UN-censored cells; needs the curve to bracket 2/pi. Returns None if no clean crossing."""
    by_beta = {}
    for c in cells_L:
        if c["censored"]:
            continue
        by_beta.setdefault(c["beta"], []).append(c["K_R"])
    betas = sorted(by_beta)
    if len(betas) < 2:
        return None
    kr = [float(np.mean(by_beta[b])) for b in betas]
    if not (min(kr) <= JUMP_TARGET <= max(kr)):
        return None
    return _interp_cross(betas, kr, JUMP_TARGET)


def _beta_x_for_L(cells_L):
    """beta_x(L): the character crossover. As beta increases the seed-MAJORITY character flips
    EXPONENTIAL -> POWER; beta_x = midpoint between the highest majority-EXPONENTIAL beta and the lowest
    majority-POWER beta. Returns None if there is no clean single flip."""
    by_beta = {}
    for c in cells_L:
        by_beta.setdefault(c["beta"], []).append(c["character"])
    betas = sorted(by_beta)
    label = {}  # beta -> "POWER" / "EXPONENTIAL" / "AMBIGUOUS" (seed majority)
    for b in betas:
        toks = by_beta[b]
        npow = sum(1 for t in toks if t == "POWER")
        nexp = sum(1 for t in toks if t == "EXPONENTIAL")
        if npow > nexp and npow >= 1:
            label[b] = "POWER"
        elif nexp > npow and nexp >= 1:
            label[b] = "EXPONENTIAL"
        else:
            label[b] = "AMBIGUOUS"
    # highest EXPONENTIAL below the lowest POWER (a single clean flip)
    pow_betas = [b for b in betas if label[b] == "POWER"]
    exp_betas = [b for b in betas if label[b] == "EXPONENTIAL"]
    if not pow_betas or not exp_betas:
        return None
    lowest_pow = min(pow_betas)
    highest_exp_below = max([b for b in exp_betas if b < lowest_pow], default=None)
    if highest_exp_below is None:
        return None
    # single-flip sanity: no EXPONENTIAL should sit ABOVE the lowest POWER (else the flip is not clean)
    if any(b > lowest_pow for b in exp_betas):
        return None
    return 0.5 * (highest_exp_below + lowest_pow)


def adjudicate_squeeze(cells):
    """FROZEN adjudicator (prereg §4). beta_c = median per-L (K_R=2/pi crossing, robust). beta_x = the
    FSS-CONVERGED character crossover: the box-saturation character flip drifts with L (small boxes
    over-call QLRO because ξ ≳ box), so the LARGEST resolved L gives the honest crossover. Report per-L
    beta_x to expose the drift/convergence."""
    by_L = {}
    for c in cells:
        by_L.setdefault(c["L"], []).append(c)
    per_L = {}
    bc_list = []
    bx_by_L = {}
    for L in sorted(by_L):
        bc = _beta_c_for_L(by_L[L])
        bx = _beta_x_for_L(by_L[L])
        per_L[L] = {"beta_c": bc, "beta_x": bx}
        if bc is not None:
            bc_list.append(bc)
        if bx is not None:
            bx_by_L[L] = bx
    n_bc = len(bc_list)
    n_bx = len(bx_by_L)
    out = {"per_L": per_L, "n_sizes_beta_c": int(n_bc), "n_sizes_beta_x": int(n_bx),
           "min_usable_L": MIN_USABLE_L, "bx_tol": BX_TOL}
    # need the K_R crossing on >= MIN_USABLE_L sizes AND a character flip resolved on >= 2 sizes (for FSS)
    if n_bc < MIN_USABLE_L or n_bx < 2:
        out["beta_c"] = None; out["beta_x"] = None; out["delta"] = None
        out["VERDICT"] = "UNRESOLVED"
        out["reason"] = (f"beta_c on {n_bc}/{MIN_USABLE_L} sizes; beta_x on {n_bx}/2 sizes "
                         f"(insufficient to locate an FSS-converged crossover)")
        return out
    beta_c = float(np.median(bc_list))
    Lmax_bx = max(bx_by_L)
    beta_x = float(bx_by_L[Lmax_bx])                      # FSS: the largest resolved box is the honest one
    beta_x_drift = float(max(bx_by_L.values()) - min(bx_by_L.values()))
    delta = abs(beta_x - beta_c)
    out["beta_c"] = beta_c; out["beta_x"] = beta_x; out["beta_x_at_L"] = int(Lmax_bx)
    out["beta_x_drift_over_L"] = beta_x_drift; out["delta"] = float(delta)
    # FSS-convergence guard: if the character crossover still drifts >= DRIFT_TOL across the size ladder,
    # it has NOT converged (BKT ξ-divergence makes the near-β_c disordered side hard to resolve on small
    # boxes) — an honest UNRESOLVED, NOT a finite-size-artifact CROSSOVER-DISPLACED.
    if beta_x_drift >= DRIFT_TOL:
        out["VERDICT"] = "UNRESOLVED"
        out["reason"] = (f"beta_x FSS-drift over sizes = {beta_x_drift:.3f} >= DRIFT_TOL={DRIFT_TOL} "
                         f"(character crossover NOT converged on L<=48; needs larger L — BKT ξ-divergence)")
        return out
    out["VERDICT"] = "CROSSOVER-COINCIDES" if delta < BX_TOL else "CROSSOVER-DISPLACED"
    out["reason"] = (f"|beta_x(L={Lmax_bx}) - beta_c| = {delta:.4f} "
                     f"{'<' if delta < BX_TOL else '>='} BX_TOL={BX_TOL}; "
                     f"beta_x FSS-drift over sizes = {beta_x_drift:.3f} < DRIFT_TOL={DRIFT_TOL} "
                     f"(converged; beta_c on {n_bc} sizes)")
    return out


# ============================================================================
# RUNTIME PROJECTION
# ============================================================================
def project_runtime():
    Lp = 48
    PI, PJ, N = lattice_neighbors(Lp)
    rng = np.random.default_rng(0)
    theta = rng.uniform(-math.pi, math.pi, N)
    noise = math.sqrt(2.0 * D_FIXED * DT)
    for _ in range(20):
        theta = theta - grad_H_bonds(theta, PI, PJ, N, 1.12) * DT + noise * rng.standard_normal(N)
    nb = 100; t0 = time.time()
    for _ in range(nb):
        theta = theta - grad_H_bonds(theta, PI, PJ, N, 1.12) * DT + noise * rng.standard_normal(N)
    sec_per_site_step = (time.time() - t0) / nb / N
    # g(r) accumulation cost per sampled config (measured on L=48)
    gacc = np.zeros(Lp // 2 + 1); ng = 50; tg = time.time()
    for _ in range(ng):
        gr_accumulate(theta, Lp, gacc)
    sec_per_gr = (time.time() - tg) / ng

    steps_per_cell = N_ANNEAL + N_BURN + N_SAMPLES * SAMPLE_EVERY
    sumL2 = sum(L * L for L in SQUEEZE_L)
    ncells_per_L = len(BETA_GRID) * len(SEEDS)
    em_sec = steps_per_cell * sumL2 * ncells_per_L * sec_per_site_step
    # g(r) cost: N_SAMPLES configs per cell, scaled by (L//2) shifts vs the L=48 calibration
    gr_sec = 0.0
    for L in SQUEEZE_L:
        gr_sec += N_SAMPLES * ncells_per_L * sec_per_gr * ((L // 2) / (Lp // 2))
    total_sec = em_sec + gr_sec
    return {"sec_per_site_step": sec_per_site_step, "sec_per_gr_L48": sec_per_gr,
            "steps_per_cell": int(steps_per_cell), "sum_L2": int(sumL2),
            "cells_total": int(len(SQUEEZE_L) * ncells_per_L),
            "em_sec": float(em_sec), "gr_sec": float(gr_sec),
            "projected_sec": float(total_sec), "projected_min": float(total_sec / 60.0),
            "budget_min": 120.0, "under_budget": bool(total_sec / 60.0 < 120.0)}


# ============================================================================
# SMOKE — machinery only (NOT the verdict)
# ============================================================================
def frozen_constants():
    return {"prediction": "character flip (power<->exp) COINCIDES with K_R=2/pi crossing (F=0)",
            "JUMP_TARGET_2overpi": JUMP_TARGET, "D_fixed": D_FIXED, "DT": DT,
            "squeeze_L": SQUEEZE_L, "seeds": SEEDS, "beta_grid": BETA_GRID,
            "k_deep_order": K_DEEP_ORDER, "n_anneal": N_ANNEAL, "n_burn": N_BURN,
            "n_samples": N_SAMPLES, "sample_every": SAMPLE_EVERY,
            "ups_stat_tol": UPS_STAT_TOL, "ups_neg_floor": UPS_NEG_FLOOR,
            "discriminator": {"r_lo": R_LO, "g_floor": G_FLOOR, "decr_slack": DECR_SLACK,
                              "min_points": MIN_POINTS_SP, "sat_frac": SAT_FRAC, "r2_floor": R2_FLOOR_SP,
                              "eta_band": list(ETA_BAND),
                              "recorded_diagnostics": {"daic_min": DAIC_MIN_SP,
                                                       "curv_ratio_min": CURV_RATIO_MIN_SP},
                              "character_rule": "POWER(QLRO) iff xi_fit >= SAT_FRAC*(L/2) [box-limited]; "
                                                "EXPONENTIAL iff xi_fit < SAT_FRAC*(L/2) [confined]; "
                                                "beta_x taken at the LARGEST resolved L (FSS-honest)"},
            "bx_tol": BX_TOL, "drift_tol": DRIFT_TOL, "min_usable_L": MIN_USABLE_L,
            "verdict_tokens": ["CROSSOVER-COINCIDES", "CROSSOVER-DISPLACED", "UNRESOLVED"],
            "imported_frozen": "edge_memory_v2 (lattice+Langevin+_interp_cross); helicity_v3 "
                               "(anneal_from_order, estimator_from_moments); edge_memory_test "
                               "(_ols_loglin,_ols_loglog,_aic,_bow,_runs_z discriminator primitives)",
            "K_R_definition": "K_R(beta) = beta * Upsilon_tilde(beta), Upsilon_tilde = e1 - beta*Var(I_x)/N"
                              " (identical to edge_memory_v2.py:583-587); K_R=2/pi <=> F=0 (NO 2/pi fed"
                              " into the character test)"}


def _synthetic_gr(kind, L, eta=0.12, xi=3.0, noise=1e-4, seed=0):
    """Synthetic g(r) for the both-way discriminator unit-test: pure power r^-eta or pure exp e^-r/xi."""
    rng = np.random.default_rng(seed)
    g = np.zeros(L // 2 + 1)
    for d in range(1, L // 2 + 1):
        base = d ** (-eta) if kind == "power" else math.exp(-d / xi)
        g[d] = max(base + rng.normal(0, noise), 1e-9)
    return g.tolist()


def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"mode": "smoke", "frozen_constants": frozen_constants()}
    print("=" * 92)
    print("SQUEEZE PRE-TEST [SMOKE] — machinery only (NOT the verdict)")
    print("=" * 92)

    # (1) discriminator BOTH-WAY unit-test on synthetic g(r) ---------------------------------------
    print("\n[1] discriminator both-way unit-test (synthetic g(r), L=48):")
    syn = {}
    for kind, expect in [("power", "POWER"), ("exp", "EXPONENTIAL")]:
        g = _synthetic_gr(kind, 48)
        fit = classify_gr(g, 48)
        syn[kind] = {"expect": expect, "token": fit["token"], "eta": fit.get("eta"),
                     "xi": fit.get("xi"), "dAIC": fit.get("delta_aic_exp_minus_pow")}
        ok = fit["token"] == expect
        print(f"    {kind:>5s}: token={fit['token']:<14s} expect={expect:<12s} "
              f"dAIC={fit.get('delta_aic_exp_minus_pow', float('nan')):+.1f}  {'OK' if ok else 'MISS'}")
    out["discriminator_unit_test"] = syn

    # (2) tiny live cell both ends: deep-order beta (power-ish) vs low beta (exponential) -----------
    print("\n[2] tiny live cells (L=16, 1 seed, reduced sampling) — character both ends:")
    live = {}
    for beta, tag in [(0.60, "low-beta(disordered->exp)"), (1.50, "high-beta(ordered->power)")]:
        c = run_squeeze_cell(16, beta, 101, n_anneal=3000, n_burn=4000, n_samples=400)
        live[f"beta={beta}"] = {"tag": tag, "character": c["character"], "K_R": c["K_R"],
                                "eta": c["fit"].get("eta"), "xi": c["fit"].get("xi"),
                                "censored": c["censored"], "r_mean": c["r_mean"]}
        print(f"    beta={beta:.2f} {tag:<26s}: char={c['character']:<28s} "
              f"K_R={c['K_R']:+.3f} r={c['r_mean']:.3f} cens={int(c['censored'])}")
    out["live_cells"] = live

    # (3) adjudicator both-way on synthetic cells --------------------------------------------------
    print("\n[3] adjudicator both-way on synthetic cells:")
    adj_tests = {}
    for scen, shift in [("coincide", 0.0), ("displaced", 0.10)]:
        cells = _synthetic_cells(shift)
        adj = adjudicate_squeeze(cells)
        adj_tests[scen] = {"VERDICT": adj["VERDICT"], "beta_c": adj.get("beta_c"),
                           "beta_x": adj.get("beta_x"), "delta": adj.get("delta")}
        print(f"    {scen:<10s}: {adj['VERDICT']:<20s} beta_c={adj.get('beta_c')} "
              f"beta_x={adj.get('beta_x')} delta={adj.get('delta')}")
    out["adjudicator_test"] = adj_tests

    # (4) runtime projection -----------------------------------------------------------------------
    print("\n[4] runtime projection:")
    rt = project_runtime()
    out["runtime_projection"] = rt
    print(f"    sec/site-step={rt['sec_per_site_step']:.2e}  cells={rt['cells_total']}  "
          f"steps/cell={rt['steps_per_cell']}")
    print(f"    projected: EM={rt['em_sec']/60:.1f}min + g(r)={rt['gr_sec']/60:.1f}min = "
          f"{rt['projected_min']:.1f}min  (budget {rt['budget_min']:.0f}min; "
          f"under={rt['under_budget']})")

    # (5) git-gate self-check ----------------------------------------------------------------------
    ok, why = prereg_committed()
    out["gate"] = {"prereg": PREREG, "committed_clean": bool(ok), "detail": why}
    print(f"\n[5] git-gate: prereg committed clean = {ok}  ({why})")
    print("    (verdict run is GATED on this being True AND --run --confirm-verdict)")

    out["runtime_seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(here, "squeeze_pretest_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=float)
    print("\n" + "=" * 92)
    print(f"SMOKE OK ({out['runtime_seconds']}s) -> squeeze_pretest_results_smoke.json")
    print("=" * 92)
    return out


def _synthetic_cells(bx_shift):
    """Synthetic cells for the adjudicator test: K_R(beta) crosses 2/pi at beta_c=1.10; the character
    flips at beta_c + bx_shift. Three sizes."""
    cells = []
    betas = BETA_GRID
    beta_c_true = 1.10
    beta_x_true = beta_c_true + bx_shift
    for L in [24, 32, 48]:
        for b in betas:
            # linear K_R(beta) crossing 2/pi at 1.10 (slope so it brackets on the grid)
            kr = JUMP_TARGET + 1.2 * (b - beta_c_true)
            char = "POWER" if b > beta_x_true else "EXPONENTIAL"
            for seed in SEEDS:
                cells.append({"L": L, "beta": b, "seed": seed, "K_R": kr,
                              "censored": False, "character": char})
    return cells


# ============================================================================
# THE GIT GATE (copied verbatim from helicity_v3.py:547-568 — new PREREG path)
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
    print("=" * 92)
    print("SQUEEZE PRE-TEST [VERDICT] — the frozen grid (THIS is the pre-registered run)")
    print("=" * 92)
    results = {"mode": "verdict", "frozen_constants": frozen_constants(), "cells": []}
    for L in SQUEEZE_L:
        for beta in BETA_GRID:
            for seed in SEEDS:
                c = run_squeeze_cell(L, beta, seed)
                # keep g(r) out of the flat log line; store full in json
                results["cells"].append(c)
                print(f"  L={L:3d} beta={beta:.3f} seed{seed}: K_R={c['K_R']:+.4f} "
                      f"char={c['character']:<28s} r={c['r_mean']:.3f} CENSORED={int(c['censored'])}")
    adj = adjudicate_squeeze(results["cells"])
    results["squeeze_verdict"] = adj
    results["VERDICT"] = adj["VERDICT"]
    results["n_censored"] = sum(1 for c in results["cells"] if c["censored"])
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 92)
    print(f"FROZEN VERDICT: {adj['VERDICT']}")
    print(f"  beta_c(F=0)={adj.get('beta_c')}  beta_x(character)={adj.get('beta_x')}  "
          f"delta={adj.get('delta')}  usable_L={adj.get('usable_L')}")
    print(f"  reason: {adj.get('reason')}")
    print("=" * 92)
    with open(os.path.join(here, "squeeze_pretest_results.json"), "w") as f:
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
