#!/usr/bin/env python3
"""
THE GRADED-K vs UNIFORM-K EDGE-MEMORY TEST  (z=4 selection keystone experiment)
================================================================================
Is bond-EQUIVALENCE (uniform K) LOAD-BEARING for the certified QLRO scale-free power-law memory?

Pre-registration (FROZEN):  docs/Z4_UNIFORM_K_PREREG_2026-07-07.md
Machinery re-used VERBATIM:  experiments/ep_kuramoto/edge_memory_v2.py  (IMPORTED, never edited).

WHAT THIS DECIDES.  The z=4 selection derivation (Z4_SELECTION_DERIVATION_2026-07-07.md, commit
bd6865b) closes the GEOMETRY half but leaves the PHYSICS half open on ONE link: the substrate physics
forces only ISOTROPY (z=5,z=6 frames satisfy it too), NOT edge-transitivity / uniform-K.  Route C's
z=5-elimination rides on the premise that uniform-K is LOAD-BEARING for the certified EDGE_MEMORY_V2
QLRO memory.  This rig measures that premise directly, on the certified vehicle, at matched degree +
matched mean-K + matched operating point, with bond-equivalence as the ONLY variable:

    COLLAPSE (graded-K destroys the power-law memory)  => uniform-K LOAD-BEARING
                                                       => z=5 excluded => z=4 DERIVED  (the closer)
    PRESERVATION (graded-K keeps the memory)           => uniform-K is a CONVENIENCE
                                                       => z=5 NOT excluded => z=4 stays SELECTED
                                                          (the honest negative that retires the keystone)

DESIGN (see prereg §2-§5).  The uniform arm is V2's scalar-K dynamics VERBATIM (c=0 is byte-identical).
The graded arm replaces the SCALAR K with a per-bond vector K_b of length 2 L^2, width knob
c = CoV(K_b) = std(K_b)/mean(K_b), swept {0,0.1,0.2,0.3,0.4,0.5}, PRIMARY uniform distribution +
SECONDARY bimodal stress (the >=2-inequivalent-edge-orbit analogue of a z=5 net).  Five fairness
guards hold everything but bond-equivalence fixed:
   G-DEG   structural degree identity (same lattice_neighbors torus, {4:L^2} both arms)
   G-MEAN  exact mean-K (mean(K_b)=beta to machine precision => identical coupling budget)
   G-OP    matched operating point (matched order-parameter r; + a beta_c-shift guard)
   G-SIGN  all-ferromagnetic (no frustration / universality-class change)
   G-ZERO  c=0 must reproduce V2 CONFIRMED (rig-validity HARD GATE + regression tripwire)
Every OBSERVABLE / FITTER / ADJUDICATOR / CALIBRATION-BATTERY is the certified V2 instrument, unchanged.

DISCIPLINE.  NO z=4 / diamond anywhere in the physics (SAME-VALUE-WRONG-OBJECT: z_vehicle=4 is a
held-fixed constant of the 2D torus, a DIFFERENT object from z_target=4).  Both tokens genuinely
reachable.  A NULL/NOT-NEEDED is a result.  NO git commit and NO verdict run happen here -- the
orchestrator commits the prereg and fires the verdict.

Run:  python3 z4_uniform_k.py --smoke                    # machinery + guards + adjudicator (fast; NOT the verdict)
      python3 z4_uniform_k.py --run --confirm-verdict    # GATED verdict grid (prereg committed + G2 + G-ZERO)
      python3 z4_uniform_k.py --run --confirm-verdict --with-helicity   # + secondary graded-helicity corroboration
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time
from collections import Counter

import numpy as np

# ----------------------------------------------------------------------------
# IMPORT edge_memory_v2 VERBATIM (no fork; V2 stays byte-frozen).  Add own dir to
# sys.path so the import works regardless of the invoking cwd.
# ----------------------------------------------------------------------------
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
import edge_memory_v2 as ev2  # noqa: E402
from edge_memory_v2 import (  # noqa: E402  (constants + certified observables, reused verbatim)
    DT, D_FIXED, K_BKT, K_ANNEAL_START, N_ANNEAL, N_RECORD, SAMPLE_EVERY, N_CORR_SITES,
    BETA_GRID, SEEDS, L_LATTICE, TAU_MARG_TIME, PLATEAU_MIN_CELLS, POINT_MAX_CELLS,
    lattice_neighbors, n_burn_beta, fss_cap_time,
    phase_two_time_acf_unbiased, fit_memory, lambda_mem,
    calibration_battery, adjudicate_memory, _cell_label,
)

# ============================================================================
# FROZEN GRADED CONSTANTS (prereg §2, §3, §5, §7)
# ============================================================================
GRADED_PREREG = "docs/Z4_UNIFORM_K_PREREG_2026-07-07.md"

# --- §2.1 width sweep + §2.2 distributions ---
GRADED_C_SWEEP = [0.00, 0.10, 0.20, 0.30, 0.40, 0.50]     # c = CoV(K_b); 0.00 = the uniform control
GRADED_DIST_C = {                                          # which widths per distribution (prereg §2.2)
    "uniform": [0.00, 0.10, 0.20, 0.30, 0.40, 0.50],      # PRIMARY headline arm
    "bimodal": [0.30, 0.50],                               # SECONDARY stress (>=2 edge-orbit analogue)
}
GRADED_K_RNG_OFFSET = 4242    # SEPARATE rng stream for the quenched K_b draws, so the seed+700
                              # DYNAMICS stream is byte-identical to V2 (=> c=0 == V2 exactly).

# --- §7 cost-bounding: reduced beta sub-grid for graded arms (c=0 always runs the FULL grid) ---
REDUCED_BETA_GRID = [0.20, 0.80, 1.00, 1.12, 1.30, 1.60, 2.00]   # keeps a low-beta BULK anchor
USE_REDUCED_GRADED_GRID = True

# --- §3 fairness-guard tolerances ---
GRADED_MEAN_TOL = 1e-12       # G-MEAN: |mean(K_b) - beta| < 1e-12
R_MATCH_BETA = 1.30           # G-OP: r* = r_uniform(beta=1.30) (the canonical POWER-MARGINAL lead cell)
BETA_C_WINDOW = (1.00, 1.60)  # G-OP beta_c-shift guard window (the QLRO window)
BETA_C_SHIFT_TOL = 0.05       # max|Delta r| <= 0.05 over the window => fixed-beta reading ALSO fair

# --- §5 frozen both-way token margins ---
LB_C_PRIMARY = 0.30           # LOAD-BEARING evaluated at c=0.30, must deepen at 0.40,0.50
NN_C_PRIMARY = 0.50           # NOT-NEEDED evaluated at the largest width c=0.50 + bimodal stress
TAU_DROP_MAX = 0.5            # C4: tau_e_graded / tau_e_uniform <= 0.5 (>=2x shortening)
TAU_KEEP_MIN = 0.7            # N4: tau_e_graded / tau_e_uniform >= 0.7 (within 30%)
ALPHA_KEEP_LO, ALPHA_KEEP_HI = 0.5, 1.5   # N4: alpha_graded in [0.5,1.5]*alpha_uniform
DEEPEN_TOL = 0.05             # tolerance on the LOAD-BEARING monotone-worsening check

RESULTS_JSON = "z4_uniform_k_results.json"
RESULTS_SMOKE_JSON = "z4_uniform_k_results_smoke.json"


# ============================================================================
# GRADED-K CONSTRUCTION (prereg §2) — the ONLY new physics
# ============================================================================
def build_K_bonds(beta, c, dist, M, seed):
    """Quenched per-bond coupling vector K_b (length M = 2 L^2, aligned to the (PI,PJ) bond order).

    Drawn ONCE per seed on a SEPARATE rng stream (so the seed+700 dynamics stream is untouched =>
    the c=0 path is byte-identical to ev2.run_lattice).  Rescaled so mean(K_b)=beta EXACTLY
    (G-MEAN, prereg §3.2) with all K_b>0 (G-SIGN, prereg §2.3/§3.4).  width knob c = CoV(K_b)."""
    if c == 0.0:
        return np.full(M, float(beta))            # exact uniform (byte-identical V2 path, G-ZERO)
    rng = np.random.default_rng(int(seed) + GRADED_K_RNG_OFFSET)
    if dist == "uniform":                         # PRIMARY: U[1-a,1+a], a=c*sqrt(3) => CoV=c
        a = c * math.sqrt(3.0)
        raw = rng.uniform(1.0 - a, 1.0 + a, size=M)
    elif dist == "bimodal":                       # SECONDARY stress: two classes {1-c,1+c}, CoV=c
        pick = rng.integers(0, 2, size=M)
        raw = np.where(pick == 1, 1.0 + c, 1.0 - c).astype(float)
    elif dist == "lognormal":                     # TERTIARY (optional): mean 1, positive, heavy tail
        sig = math.sqrt(math.log(1.0 + c * c))
        raw = rng.lognormal(mean=-0.5 * sig * sig, sigma=sig, size=M)
    else:
        raise ValueError(f"unknown graded distribution: {dist}")
    K_b = raw * (beta / raw.mean())
    K_b *= beta / K_b.mean()                       # 2nd pass nails mean to machine precision (CoV-preserving)
    return K_b


def grad_H_bonds_graded(theta, PI, PJ, N, K_bonds):
    """Graded generalization of ev2.grad_H_bonds: per-bond coupling.  With K_bonds constant the
    arithmetic is bit-identical to the scalar path (element-wise multiply of the SAME two operands)."""
    s = K_bonds * np.sin(theta[PI] - theta[PJ])
    g = np.zeros(N)
    np.add.at(g, PI, s)
    np.add.at(g, PJ, -s)
    return g


def anneal_lattice_graded(theta, PI, PJ, N, K_bonds, n_anneal, rng, dt=DT):
    """Graded ev2.anneal_lattice: ramp EACH bond from K_ANNEAL_START up to its target K_bonds[b].
    Same rng consumption (one standard_normal(N) per step) as V2 => byte-identical at c=0."""
    noise = math.sqrt(2.0 * D_FIXED * dt)
    for s in range(n_anneal):
        frac = (s + 1) / n_anneal
        Kv = K_ANNEAL_START + frac * (K_bonds - K_ANNEAL_START)
        g = grad_H_bonds_graded(theta, PI, PJ, N, Kv)
        theta = theta - g * dt + noise * rng.standard_normal(N)
    return theta


def run_lattice_graded(L, beta, seed, c=0.0, dist="uniform", n_record=N_RECORD,
                       sample_every=SAMPLE_EVERY, dt=DT, corr_sites=N_CORR_SITES, n_anneal=N_ANNEAL):
    """Graded ev2.run_lattice.  IDENTICAL RNG consumption on the seed+700 dynamics stream (so c=0 is
    byte-identical to ev2.run_lattice — G-ZERO); K_bonds drawn on a SEPARATE stream.  Asserts the
    in-code fairness guards (G-DEG bond-count, G-MEAN, G-SIGN).  Returns the same dict keys as
    ev2.run_lattice PLUS graded diagnostics (realized CoV, per-site incident-K spread covariate)."""
    PI, PJ, N = lattice_neighbors(L)
    M = len(PI)
    K_bonds = build_K_bonds(beta, c, dist, M, seed)
    # --- in-code fairness guards ---
    assert M == 2 * L * L and len(K_bonds) == M, "G-DEG: bond-count must be 2 L^2"
    assert abs(float(K_bonds.mean()) - beta) < GRADED_MEAN_TOL, "G-MEAN: mean(K_b) must equal beta"
    assert float(K_bonds.min()) > 0.0, "G-SIGN: all bonds must be ferromagnetic (K_b>0)"

    rng = np.random.default_rng(seed + 700)                          # == ev2.run_lattice
    theta = rng.uniform(-math.pi, math.pi, size=N)
    noise = math.sqrt(2.0 * D_FIXED * dt)
    sites = np.sort(rng.choice(N, size=min(corr_sites, N), replace=False))

    theta = anneal_lattice_graded(theta, PI, PJ, N, K_bonds, n_anneal, rng, dt)   # G4 anneal (graded)
    for _ in range(n_burn_beta(beta)):                               # G4 beta-dep burn (graded)
        g = grad_H_bonds_graded(theta, PI, PJ, N, K_bonds)
        theta = theta - g * dt + noise * rng.standard_normal(N)

    Z = np.empty((len(sites), n_record), dtype=np.complex64)
    r_ser = np.empty(n_record)
    e_ser = np.empty(n_record)
    step, ri = 0, 0
    while ri < n_record:
        g = grad_H_bonds_graded(theta, PI, PJ, N, K_bonds)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            m = np.mean(np.exp(1j * theta))
            u = m / abs(m) if abs(m) > 1e-12 else 1.0 + 0j
            Z[:, ri] = np.exp(1j * theta[sites]) * np.conj(u)        # co-rotating (k=0 zero-mode removed)
            r_ser[ri] = abs(m)
            e_ser[ri] = ev2.bond_energy(theta, PI, PJ)
            ri += 1

    # G-MEAN reported covariate: per-site incident-K spread (a downstream consequence of bond
    # inequivalence; reported, NOT matched — removing it would partly re-impose equivalence).
    incident = np.zeros(N)
    np.add.at(incident, PI, K_bonds)
    np.add.at(incident, PJ, K_bonds)
    incident_spread = float(np.std(incident / 4.0))
    return {"N": N, "K_mean": float(K_bonds.mean()), "c": c, "dist": dist, "D": D_FIXED,
            "Z": Z, "r_series": r_ser, "e_series": e_ser,
            "r_mean": float(np.mean(r_ser)), "r_std": float(np.std(r_ser)),
            "K_min": float(K_bonds.min()), "K_max": float(K_bonds.max()),
            "K_cov_realized": float(np.std(K_bonds) / np.mean(K_bonds)),
            "site_incident_K_spread": incident_spread}


# ============================================================================
# SECONDARY graded-helicity estimator (prereg §3.6, DERIVED) — off by default
# ============================================================================
def run_helicity_cell_graded(L, beta, seed, c=0.0, dist="uniform", n_anneal=None, n_burn=None,
                             n_samples=None, sample_every=None, dt=DT):
    """K-reduced helicity carrying K_b inside both the stiffness and the current (prereg §3.6):
        Upsilon/T = (1/N)<sum_x K_b cos dtheta> - (1/N) Var(sum_x K_b sin dtheta)  -> 2/pi
    At c=0 this reduces (numerically) to ev2.run_helicity_cell's beta*Upsilon.  Secondary/optional."""
    n_anneal = ev2.N_HEL_ANNEAL if n_anneal is None else n_anneal
    n_samples = ev2.N_HEL_SAMPLES if n_samples is None else n_samples
    sample_every = ev2.HEL_SAMPLE_EVERY if sample_every is None else sample_every
    PI, PJ, N = lattice_neighbors(L)
    M = len(PI)
    PIx, PJx = ev2.x_bonds(L)
    K_bonds = build_K_bonds(beta, c, dist, M, seed)
    Kx = K_bonds[0::2]                       # x-bonds are the even-indexed bonds (see G-DEG smoke check)
    if n_burn is None:
        n_burn = ev2.n_burn_beta(beta, base=ev2.N_HEL_BURN_BASE)
    rng = np.random.default_rng(seed + 1500)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    noise = math.sqrt(2.0 * D_FIXED * dt)
    theta = anneal_lattice_graded(theta, PI, PJ, N, K_bonds, n_anneal, rng, dt)
    for _ in range(n_burn):
        g = grad_H_bonds_graded(theta, PI, PJ, N, K_bonds)
        theta = theta - g * dt + noise * rng.standard_normal(N)
    s_cos = 0.0; s_I = 0.0; s_I2 = 0.0; s_r = 0.0; cnt = 0; step = 0
    while cnt < n_samples:
        g = grad_H_bonds_graded(theta, PI, PJ, N, K_bonds)
        theta = theta - g * dt + noise * rng.standard_normal(N)
        step += 1
        if step % sample_every == 0:
            d = theta[PIx] - theta[PJx]
            s_cos += float(np.sum(Kx * np.cos(d)))
            Ix = float(np.sum(Kx * np.sin(d)))
            s_I += Ix; s_I2 += Ix * Ix
            s_r += abs(np.mean(np.exp(1j * theta)))
            cnt += 1
    cosbar = (s_cos / cnt) / N
    meanI = s_I / cnt
    varI = s_I2 / cnt - meanI * meanI
    upsilon = cosbar - varI / N
    return {"L": L, "beta": beta, "seed": seed, "c": c, "dist": dist, "n_burn": int(n_burn),
            "upsilon_tilde": float(upsilon), "beta_upsilon": float(upsilon), "r_mean": float(s_r / cnt)}


# ============================================================================
# ARM RUNNER + FINALIZER (reuses the certified V2 observables + adjudicator)
# ============================================================================
def run_arm(dist, c, beta_grid, seeds, L=L_LATTICE, verbose=True, tag=""):
    """Run one arm (dist,c) across its beta grid & seeds; score each cell with the CERTIFIED V2
    observables (phase_two_time_acf_unbiased -> fit_memory -> lambda_mem) and finalize with the
    certified adjudicate_memory.  No new observable/fitter/threshold."""
    cells = []
    sample_dt = SAMPLE_EVERY * DT
    for beta in beta_grid:
        for seed in seeds:
            res = run_lattice_graded(L, beta, seed, c=c, dist=dist)
            Cu = phase_two_time_acf_unbiased(res["Z"])                       # PRIMARY unbiased A(t)
            fit_u = fit_memory(Cu, sample_dt, t_hi_time=fss_cap_time(L, beta))
            lm = lambda_mem(Cu, sample_dt)
            cell = {"vehicle": "lattice", "beta": beta, "seed": seed, "c": c, "dist": dist,
                    "r_mean": res["r_mean"], "r_std": res["r_std"], "fit": fit_u, "lambda_mem": lm,
                    "K_cov_realized": res["K_cov_realized"],
                    "site_incident_K_spread": res["site_incident_K_spread"]}
            cells.append(cell)
            if verbose:
                print(f"  [{tag}dist={dist} c={c:.2f}] beta={beta:.5f} seed{seed}: "
                      f"r={res['r_mean']:.3f} fit={fit_u['token']:26s} "
                      f"tau_e={lm['tau_e_time']:.2f} marg={int(lm['marginal'])} "
                      f"CoV={res['K_cov_realized']:.3f}")
    arm = _finalize_arm(cells)
    arm["dist"] = dist
    arm["c"] = c
    if verbose:
        print(f"    -> arm dist={dist} c={c:.2f}: MEMORY_VERDICT = {arm['MEMORY_VERDICT']} "
              f"(plateau_power={arm['plateau_power']}, n_pm={arm['n_pm']}, "
              f"low_beta_bulk={arm['low_beta_is_bulk']})")
    return arm


def _majority_token(tokens):
    return Counter(tokens).most_common(1)[0][0] if tokens else ""


def _finalize_arm(cells):
    """Score cells with the certified adjudicate_memory and build seed-aggregated + per-seed
    per-beta summaries (r, tau_e, alpha, token) used by the frozen graded adjudicator."""
    mem = adjudicate_memory({"lattice": {"cells": cells}})
    latt = mem.get("lattice", {})
    lab_by_beta = {p["beta"]: p["label"] for p in latt.get("per_beta", [])}
    by_beta = {}
    for c in cells:
        by_beta.setdefault(c["beta"], []).append(c)
    per_beta = []
    per_seed = {}
    for beta in sorted(by_beta):
        group = by_beta[beta]
        rs = [g["r_mean"] for g in group]
        taus = [g["lambda_mem"]["tau_e_time"] for g in group]
        als = [g["fit"].get("alpha") for g in group
               if isinstance(g["fit"].get("alpha"), (int, float)) and math.isfinite(g["fit"].get("alpha"))]
        toks = [g["fit"].get("token", "") for g in group]
        spreads = [g.get("site_incident_K_spread") for g in group if g.get("site_incident_K_spread") is not None]
        nseed = len(group)
        per_beta.append({"beta": beta, "r": float(np.mean(rs)), "tau_e": float(np.mean(taus)),
                         "alpha": (float(np.mean(als)) if als else float("nan")),
                         "token": _majority_token(toks), "n_power": toks.count("POWER"),
                         "nseed": nseed, "power_2of3": toks.count("POWER") >= math.ceil(2 * nseed / 3),
                         "label": lab_by_beta.get(beta, "?"),
                         "incident_spread": (float(np.mean(spreads)) if spreads else None)})
        for g in group:
            per_seed.setdefault(g["seed"], []).append(
                {"beta": beta, "r": g["r_mean"], "tau_e": g["lambda_mem"]["tau_e_time"],
                 "alpha": g["fit"].get("alpha"), "token": g["fit"].get("token", "")})
    return {"cells": cells, "memory": mem, "MEMORY_VERDICT": mem["MEMORY_VERDICT"],
            "plateau_power": latt.get("plateau_with_power_len", 0),
            "n_pm": latt.get("n_power_marginal_beta", 0),
            "low_beta_is_bulk": latt.get("low_beta_is_bulk", False),
            "per_beta": per_beta, "per_seed": per_seed}


# ============================================================================
# G-OP machinery (prereg §3 G-OP): matched-r operating point + beta_c-shift guard
# ============================================================================
def _lin_interp(xs, ys, x0):
    """Linear interpolation of ys(xs) at x0 (xs sorted ascending); clamp to the endpoints."""
    if x0 <= xs[0]:
        return ys[0]
    if x0 >= xs[-1]:
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x0 <= xs[i + 1]:
            f = (x0 - xs[i]) / (xs[i + 1] - xs[i]) if xs[i + 1] != xs[i] else 0.0
            return ys[i] + f * (ys[i + 1] - ys[i])
    return ys[-1]


def _matched_r_beta(betas, rs, r_star):
    """Frozen G-OP: beta_g with r(beta_g)=r* (linear interp on the grid; r monotone on the ordered
    side).  If r never reaches r* on the grid, clamp to the nearest cell and flag out-of-range."""
    bg = ev2._interp_cross(betas, rs, r_star)
    if bg is not None:
        return float(bg), True
    j = int(np.argmin([abs(r - r_star) for r in rs]))
    return float(betas[j]), False


def _at_beta(per_beta, beta):
    for p in per_beta:
        if abs(p["beta"] - beta) < 1e-9:
            return p
    return None


def matched_cell(arm, r_star):
    """The arm's matched-r comparison cell (prereg §3 G-OP): tau_e & alpha LINEARLY INTERPOLATED at
    beta_g (frozen rule); the fit token is a per-seed matched-r majority (>=2/3)."""
    pb = arm["per_beta"]
    betas = [p["beta"] for p in pb]
    rs = [p["r"] for p in pb]
    taus = [p["tau_e"] for p in pb]
    als = [p["alpha"] for p in pb]
    bg, in_range = _matched_r_beta(betas, rs, r_star)
    tau = _lin_interp(betas, taus, bg)
    alpha = _lin_interp(betas, als, bg)
    seed_tokens = []
    for _seed, ser in arm["per_seed"].items():
        ser = sorted(ser, key=lambda d: d["beta"])
        brs = [d["r"] for d in ser]
        j = int(np.argmin([abs(r - r_star) for r in brs]))          # bracket cell nearest r*
        seed_tokens.append(ser[j]["token"])
    n = len(seed_tokens)
    n_pow = seed_tokens.count("POWER")
    return {"beta_g": bg, "in_range": in_range, "tau_e": float(tau), "alpha": float(alpha),
            "token_majority": _majority_token(seed_tokens), "n_power_seeds": n_pow, "nseed": n,
            "power_2of3": n_pow >= math.ceil(2 * n / 3), "seed_tokens": seed_tokens}


def betac_shift_guard(uniform_arm, graded_arm, window=BETA_C_WINDOW):
    """G-OP beta_c-shift guard: max|Delta r| over the QLRO window.  <=BETA_C_SHIFT_TOL => beta_c
    preserved => fixed-beta is ALSO fair; else fixed-beta is FLAGGED CONFOUNDED (matched-r mandatory)."""
    pu = {round(p["beta"], 6): p["r"] for p in uniform_arm["per_beta"]}
    drs = []
    for p in graded_arm["per_beta"]:
        b = round(p["beta"], 6)
        if window[0] - 1e-9 <= p["beta"] <= window[1] + 1e-9 and b in pu:
            drs.append(abs(p["r"] - pu[b]))
    max_dr = max(drs) if drs else float("nan")
    return {"max_abs_delta_r": max_dr, "n_common_beta": len(drs),
            "fixed_beta_fair": bool(math.isfinite(max_dr) and max_dr <= BETA_C_SHIFT_TOL)}


# ============================================================================
# FROZEN BOTH-WAY GRADED ADJUDICATOR (prereg §5) — LOAD-BEARING / NOT-NEEDED / PARTIAL / VOID
# ============================================================================
def _is_confirmed(verdict):
    return isinstance(verdict, str) and verdict.startswith("CONFIRMED")


def _arm(graded_arms, dist, c):
    return graded_arms.get((dist, round(c, 2)))


def _nonincreasing(seq, tol=DEEPEN_TOL):
    for a, b in zip(seq[:-1], seq[1:]):
        if not (math.isfinite(a) and math.isfinite(b)):
            return False
        if b > a + tol:
            return False
    return True


def adjudicate_graded(uniform_arm, graded_arms):
    """Frozen §5 adjudication.  uniform_arm = the c=0 uniform-dist arm (full grid).  graded_arms =
    {(dist,c): finalized arm}.  Precondition (G-ZERO): uniform CONFIRMED, else VOID."""
    out = {"tokens_frozen": "prereg Z4_UNIFORM_K §5"}

    # --- precondition gate (C1/N1, G-ZERO) ---
    if not _is_confirmed(uniform_arm["MEMORY_VERDICT"]):
        out["token"] = f"VOID(uniform c=0 not CONFIRMED: {uniform_arm['MEMORY_VERDICT']})"
        out["uniform_verdict"] = uniform_arm["MEMORY_VERDICT"]
        return out

    p130 = _at_beta(uniform_arm["per_beta"], R_MATCH_BETA)
    if p130 is None:
        out["token"] = f"VOID(uniform arm missing beta={R_MATCH_BETA} cell)"
        return out
    r_star = p130["r"]
    tau_u = p130["tau_e"]
    alpha_u = p130["alpha"]
    uniform_power = bool(p130["power_2of3"])
    out["uniform"] = {"r_star": r_star, "tau_e": tau_u, "alpha": alpha_u,
                      "token": p130["token"], "power_2of3": uniform_power,
                      "MEMORY_VERDICT": uniform_arm["MEMORY_VERDICT"]}

    # --- per-arm matched-r comparison + beta_c-shift guard (reported for every arm) ---
    arm_report = {}
    for (dist, c), arm in graded_arms.items():
        if c == 0.0:
            continue
        mc = matched_cell(arm, r_star)
        bc = betac_shift_guard(uniform_arm, arm)
        tau_ratio = (mc["tau_e"] / tau_u) if tau_u > 0 else float("inf")
        arm_report[f"{dist}@c={c:.2f}"] = {
            "MEMORY_VERDICT": arm["MEMORY_VERDICT"], "plateau_power": arm["plateau_power"],
            "n_pm": arm["n_pm"], "matched": mc, "tau_ratio": tau_ratio,
            "out_of_marginal": bool(mc["tau_e"] < TAU_MARG_TIME <= tau_u),
            "shape_flip_from_power": bool(uniform_power and not mc["power_2of3"]),
            "betac_shift": bc,
            "incident_spread": next((p["incident_spread"] for p in arm["per_beta"]
                                     if p["incident_spread"] is not None), None)}
    out["arms"] = arm_report

    # --- dose-response across the uniform-dist width sweep (always reported) ---
    dose = {}
    c_star = None
    for c in [x for x in GRADED_DIST_C["uniform"] if x > 0.0]:
        a = _arm(graded_arms, "uniform", c)
        if a is None:
            continue
        mc = matched_cell(a, r_star)
        dose[f"c={c:.2f}"] = {"plateau_power": a["plateau_power"], "n_pm": a["n_pm"],
                              "MEMORY_VERDICT": a["MEMORY_VERDICT"],
                              "tau_ratio": (mc["tau_e"] / tau_u) if tau_u > 0 else float("inf"),
                              "alpha": mc["alpha"], "token": mc["token_majority"]}
        if c_star is None and a["plateau_power"] < PLATEAU_MIN_CELLS:
            c_star = c
    out["dose_response"] = dose
    out["crossover_c_star"] = c_star

    # --- LOAD-BEARING (prereg §5 ★): collapse at c=0.30, deepening at 0.40,0.50 (uniform dist) ---
    lb = {"C1_uniform_confirmed": True}
    a30 = _arm(graded_arms, "uniform", LB_C_PRIMARY)
    lb_fires = False
    if a30 is not None:
        mc30 = matched_cell(a30, r_star)
        tau_ratio30 = (mc30["tau_e"] / tau_u) if tau_u > 0 else float("inf")
        lb["C2_phase_destroyed"] = bool(a30["plateau_power"] <= POINT_MAX_CELLS
                                        and not _is_confirmed(a30["MEMORY_VERDICT"]))
        lb["C3_shape_flip"] = bool(uniform_power and not mc30["power_2of3"]
                                   and mc30["token_majority"] != "POWER")
        lb["C4_horizon_drop"] = bool(tau_ratio30 <= TAU_DROP_MAX
                                     and mc30["tau_e"] < TAU_MARG_TIME <= tau_u)
        # deepening: plateau stays collapsed and tau-ratio worsens (non-increasing) over c=.3,.4,.5
        plats, ratios = [], []
        for c in (0.30, 0.40, 0.50):
            a = _arm(graded_arms, "uniform", c)
            if a is None:
                plats, ratios = [], []
                break
            plats.append(a["plateau_power"])
            mc = matched_cell(a, r_star)
            ratios.append((mc["tau_e"] / tau_u) if tau_u > 0 else float("inf"))
        lb["deepening"] = bool(plats and all(p <= POINT_MAX_CELLS for p in plats)
                               and _nonincreasing(ratios))
        lb_fires = all(lb.get(k) for k in ("C1_uniform_confirmed", "C2_phase_destroyed",
                                           "C3_shape_flip", "C4_horizon_drop", "deepening"))
    out["load_bearing_checks"] = lb

    # --- NOT-NEEDED (prereg §5 ★): survives c=0.50 uniform AND bimodal c=0.50 stress ---
    nn = {"N1_uniform_confirmed": True}
    a50 = _arm(graded_arms, "uniform", NN_C_PRIMARY)
    b50 = _arm(graded_arms, "bimodal", NN_C_PRIMARY)
    nn_fires = False
    if a50 is not None:
        mc50 = matched_cell(a50, r_star)
        tau_ratio50 = (mc50["tau_e"] / tau_u) if tau_u > 0 else float("inf")
        nn["N2_phase_preserved"] = bool(_is_confirmed(a50["MEMORY_VERDICT"]))
        nn["N3_shape_preserved"] = bool(mc50["power_2of3"])
        alpha_ok = (math.isfinite(mc50["alpha"]) and math.isfinite(alpha_u)
                    and ALPHA_KEEP_LO * alpha_u <= mc50["alpha"] <= ALPHA_KEEP_HI * alpha_u)
        nn["N4_horizon_preserved"] = bool(tau_ratio50 >= TAU_KEEP_MIN and alpha_ok)
        nn["bimodal_stress_confirmed"] = bool(b50 is not None and _is_confirmed(b50["MEMORY_VERDICT"]))
        nn_fires = all(nn.get(k) for k in ("N1_uniform_confirmed", "N2_phase_preserved",
                                           "N3_shape_preserved", "N4_horizon_preserved",
                                           "bimodal_stress_confirmed"))
    out["not_needed_checks"] = nn

    # --- decide (LOAD-BEARING and NOT-NEEDED are mutually exclusive by construction) ---
    if lb_fires:
        out["token"] = "UNIFORM-K-LOAD-BEARING"
        out["interpretation"] = ("graded-K collapses the certified QLRO power-law memory at fixed "
                                 "degree/mean-K/operating-point => uniform-K LOAD-BEARING => "
                                 "edge-transitivity required => z=5 excluded => z=4 DERIVED (Route C).")
    elif nn_fires:
        out["token"] = "UNIFORM-K-NOT-NEEDED"
        out["interpretation"] = ("graded-K preserves the certified memory => uniform-K is a "
                                 "CONVENIENCE => z=5-with-inequivalent-bonds NOT excluded on memory "
                                 "grounds => z=4 stays SELECTED-not-DERIVED (honest keystone-retiring).")
    else:
        sub = "PARTIAL-DOSE-RESPONSE" if (c_star and c_star > GRADED_DIST_C["uniform"][1]) else "PARTIAL-FRAGILE"
        out["token"] = f"PARTIAL({sub}; crossover_c_star={c_star})"
        out["interpretation"] = ("graded-K degrades but does not cleanly collapse or cleanly survive; "
                                 "report the full dose-response + crossover c_* (prereg §5 PARTIAL).")
    return out


# ============================================================================
# GATE (identical pattern to ev2.prereg_committed, MY prereg path)
# ============================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))        # foundation/
    path = os.path.join(root, GRADED_PREREG)
    if not os.path.exists(path):
        return False, f"{GRADED_PREREG} does not exist"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", GRADED_PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{GRADED_PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", GRADED_PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{GRADED_PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:  # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# RUNTIME PROJECTION (honest micro-benchmark x frozen graded step budget)
# ============================================================================
def project_runtime():
    L = 96
    PI, PJ, N = lattice_neighbors(L)
    M = len(PI)
    rng = np.random.default_rng(0)
    theta = rng.uniform(-math.pi, math.pi, N)
    noise = math.sqrt(2.0 * D_FIXED * DT)
    Kb = build_K_bonds(1.30, 0.30, "uniform", M, 101)               # a REAL graded vector (elementwise cost)
    for _ in range(20):
        g = grad_H_bonds_graded(theta, PI, PJ, N, Kb); theta = theta - g * DT + noise * rng.standard_normal(N)
    nb = 120
    t0 = time.time()
    for _ in range(nb):
        g = grad_H_bonds_graded(theta, PI, PJ, N, Kb); theta = theta - g * DT + noise * rng.standard_normal(N)
    sec_per_site_step = (time.time() - t0) / nb / N

    def arm_site_steps(beta_grid):
        s = 0
        for beta in beta_grid:
            s += (N_ANNEAL + n_burn_beta(beta) + N_RECORD * SAMPLE_EVERY) * (L * L)
        return s

    graded_grid = REDUCED_BETA_GRID if USE_REDUCED_GRADED_GRID else BETA_GRID
    uni0_steps = arm_site_steps(BETA_GRID)                          # c=0 uniform arm: FULL grid
    n_uniform_graded = len([c for c in GRADED_DIST_C["uniform"] if c > 0.0])   # 5
    n_bimodal = len(GRADED_DIST_C["bimodal"])                       # 2
    graded_steps = (n_uniform_graded + n_bimodal) * arm_site_steps(graded_grid)
    total_site_steps = (uni0_steps + graded_steps) * len(SEEDS)
    sec_memory = total_site_steps * sec_per_site_step

    # optional helicity guard (secondary): {uniform, c=0.30} x HELICITY_L x HELICITY_BETA_GRID x HELICITY_SEEDS
    hel_site_steps = 0
    for Lh in ev2.HELICITY_L:
        for beta in ev2.HELICITY_BETA_GRID:
            steps = ev2.N_HEL_ANNEAL + ev2.n_burn_beta(beta, base=ev2.N_HEL_BURN_BASE) + \
                ev2.N_HEL_SAMPLES * ev2.HEL_SAMPLE_EVERY
            hel_site_steps += steps * (Lh * Lh)
    hel_site_steps *= len(ev2.HELICITY_SEEDS) * 2                   # uniform + one graded width
    sec_helicity = hel_site_steps * sec_per_site_step

    return {"sec_per_site_step": sec_per_site_step,
            "n_lattice_runs": (len(BETA_GRID) + (n_uniform_graded + n_bimodal) * len(graded_grid)) * len(SEEDS),
            "memory_site_steps": int(total_site_steps),
            "projected_sec_memory": float(sec_memory), "projected_min_memory": float(sec_memory / 60.0),
            "projected_sec_helicity_optional": float(sec_helicity),
            "projected_min_helicity_optional": float(sec_helicity / 60.0),
            "projected_total_min_with_helicity": float((sec_memory + sec_helicity) / 60.0),
            "projected_total_hr_with_helicity": float((sec_memory + sec_helicity) / 3600.0),
            "reduced_graded_grid": USE_REDUCED_GRADED_GRID}


def frozen_graded_constants():
    return {"prereg": GRADED_PREREG, "graded_c_sweep": GRADED_C_SWEEP, "graded_dist_c": GRADED_DIST_C,
            "graded_k_rng_offset": GRADED_K_RNG_OFFSET, "reduced_beta_grid": REDUCED_BETA_GRID,
            "use_reduced_graded_grid": USE_REDUCED_GRADED_GRID, "graded_mean_tol": GRADED_MEAN_TOL,
            "r_match_beta": R_MATCH_BETA, "beta_c_window": BETA_C_WINDOW,
            "beta_c_shift_tol": BETA_C_SHIFT_TOL, "lb_c_primary": LB_C_PRIMARY,
            "nn_c_primary": NN_C_PRIMARY, "tau_drop_max": TAU_DROP_MAX, "tau_keep_min": TAU_KEEP_MIN,
            "alpha_keep_band": [ALPHA_KEEP_LO, ALPHA_KEEP_HI], "deepen_tol": DEEPEN_TOL,
            "inherited_from_v2": {"beta_grid": BETA_GRID, "seeds": SEEDS, "L_lattice": L_LATTICE,
                                  "tau_marg_time": TAU_MARG_TIME, "plateau_min_cells": PLATEAU_MIN_CELLS,
                                  "point_max_cells": POINT_MAX_CELLS, "K_BKT": K_BKT}}


# ============================================================================
# SMOKE — machinery + guards + horizon extractor + adjudicator both-ways (NOT the verdict)
# ============================================================================
def _mk_cell(beta, seed, token, tau_e, alpha, r_mean, power_favoured=None, incident_spread=None):
    """Synthetic cell carrying exactly the fields _cell_label/adjudicate_memory + the graded
    adjudicator read (fit.token, fit.alpha, fit.power_favoured, lambda_mem.tau_e/marginal/bulk, r_mean)."""
    if power_favoured is None:
        power_favoured = token == "POWER"
    return {"vehicle": "lattice", "beta": beta, "seed": seed, "r_mean": r_mean,
            "fit": {"token": token, "alpha": alpha, "power_favoured": bool(power_favoured)},
            "lambda_mem": {"tau_e_time": tau_e, "marginal": tau_e >= TAU_MARG_TIME,
                           "bulk": tau_e <= 0.5, "censored": False},
            "site_incident_K_spread": incident_spread}


# reference r(beta) profile for synthetic arms (r monotone increasing, matched across arms by G-OP)
_R_PROFILE = {0.20: 0.05, 0.80: 0.42, 1.00: 0.50, 1.12: 0.60, 1.30: 0.70, 1.60: 0.80, 2.00: 0.88}


def _synth_arm(spec, seeds=(101, 102, 103)):
    """Build a finalized synthetic arm from a per-beta spec {beta: (token, tau_e, alpha)} using REAL
    adjudicate_memory + _finalize_arm (so this exercises the certified label/plateau logic)."""
    cells = []
    for beta, (token, tau_e, alpha) in spec.items():
        for seed in seeds:
            cells.append(_mk_cell(beta, seed, token, tau_e, alpha, _R_PROFILE[beta],
                                  incident_spread=0.0 if token else None))
    return _finalize_arm(cells)


def smoke():
    t0 = time.time()
    out = {"mode": "smoke", "frozen_graded_constants": frozen_graded_constants()}
    sample_dt = SAMPLE_EVERY * DT
    passes = {}
    print("=" * 92)
    print("GRADED-K vs UNIFORM-K EDGE-MEMORY TEST [SMOKE] — machinery + guards + adjudicator (NOT verdict)")
    print("=" * 92)

    # --- SMOKE 0: the GATE (must currently REFUSE — prereg not yet committed) ---
    ok, why = prereg_committed()
    out["gate_status"] = {"prereg_committed_clean": bool(ok), "detail": why, "prereg": GRADED_PREREG}
    print(f"\n[0] GATE: prereg '{GRADED_PREREG}' committed-clean = {ok} ({why})")
    print(f"    -> verdict run is {'ALLOWED' if ok else 'REFUSED'} (correct: commit prereg BEFORE --run).")

    # --- SMOKE 1: the certified V2 instrument (G2 bidirectional calibration battery) still passes ---
    print("\n[1] G2 BIDIRECTIONAL CALIBRATION BATTERY (imported from V2 verbatim; arm-agnostic HARD GATE):")
    battery_pass, battery = calibration_battery(verbose=True)
    out["calibration_battery"] = battery
    passes["G2_battery"] = bool(battery_pass)

    # --- SMOKE 2: G-ZERO byte-identity — run_lattice_graded(c=0) == ev2.run_lattice bit-for-bit ---
    print("\n[2] G-ZERO byte-identity (the uniform arm IS V2): run_lattice_graded(c=0) vs ev2.run_lattice:")
    gzero_ok = True
    for beta in (0.50, 1.30):
        rv = ev2.run_lattice(16, beta, seed=101, n_record=400, n_anneal=800)
        rg = run_lattice_graded(16, beta, seed=101, c=0.0, dist="uniform", n_record=400, n_anneal=800)
        z_eq = bool(np.array_equal(rv["Z"], rg["Z"]))
        r_eq = bool(np.array_equal(rv["r_series"], rg["r_series"]))
        gzero_ok = gzero_ok and z_eq and r_eq
        print(f"    beta={beta:.2f}: Z bit-identical={z_eq}  r_series bit-identical={r_eq}  "
              f"(r_v2={rv['r_mean']:.4f} r_graded={rg['r_mean']:.4f})")
    out["gzero_byte_identity"] = {"pass": bool(gzero_ok)}
    passes["G-ZERO_byte_identity"] = bool(gzero_ok)
    print(f"    -> c=0 graded dynamics is byte-identical to V2: {'PASS' if gzero_ok else 'FAIL'}")

    # --- SMOKE 3: fairness guards on the graded construction (G-DEG, G-MEAN, G-SIGN) + covariate ---
    print("\n[3] FAIRNESS GUARDS on graded K_b construction (G-DEG, G-MEAN, G-SIGN) + realized CoV:")
    PI, PJ, N = lattice_neighbors(96)
    M = len(PI)
    # G-DEG: degree histogram {4: L^2}; x-bond alignment (even-indexed bonds)
    deg = np.zeros(N, dtype=int); np.add.at(deg, PI, 1); np.add.at(deg, PJ, 1)
    deg_ok = bool(np.all(deg == 4) and M == 2 * 96 * 96)
    PIx, PJx = ev2.x_bonds(96)
    xalign_ok = bool(np.array_equal(PI[0::2], PIx) and np.array_equal(PJ[0::2], PJx))
    guard_rows = []
    guards_ok = deg_ok and xalign_ok
    for dist in ("uniform", "bimodal"):
        for c in (0.10, 0.30, 0.50):
            Kb = build_K_bonds(1.30, c, dist, M, seed=101)
            mean_err = abs(float(Kb.mean()) - 1.30)
            cov = float(np.std(Kb) / np.mean(Kb))
            kmin = float(Kb.min())
            gmean_ok = mean_err < GRADED_MEAN_TOL
            gsign_ok = kmin > 0.0
            cov_ok = abs(cov - c) < 0.03                       # realized CoV ~ target c
            row_ok = gmean_ok and gsign_ok and cov_ok
            guards_ok = guards_ok and row_ok
            guard_rows.append({"dist": dist, "c": c, "mean_err": mean_err, "cov_realized": cov,
                               "K_min": kmin, "gmean_ok": gmean_ok, "gsign_ok": gsign_ok, "cov_ok": cov_ok})
            print(f"    {dist:8s} c={c:.2f}: mean_err={mean_err:.2e} (G-MEAN {'ok' if gmean_ok else 'FAIL'})  "
                  f"K_min={kmin:.3f} (G-SIGN {'ok' if gsign_ok else 'FAIL'})  "
                  f"CoV={cov:.3f}~{c:.2f} ({'ok' if cov_ok else 'FAIL'})")
    print(f"    G-DEG degree-hist {{4:L^2}}={deg_ok}  x-bond-even-index-align={xalign_ok}")
    out["fairness_guards"] = {"G_DEG": deg_ok, "x_bond_align": xalign_ok, "rows": guard_rows,
                              "pass": bool(guards_ok)}
    passes["fairness_guards"] = bool(guards_ok)
    print(f"    -> all fairness guards on construction: {'PASS' if guards_ok else 'FAIL'}")

    # --- SMOKE 4: a graded lattice actually runs end-to-end + G-OP covariate reported ---
    print("\n[4] GRADED lattice runs end-to-end on a tiny torus (mechanism + covariate live):")
    e2e_ok = True
    e2e = []
    for dist, c in (("uniform", 0.30), ("bimodal", 0.50)):
        res = run_lattice_graded(16, 1.30, seed=101, c=c, dist=dist, n_record=600, n_anneal=800)
        Cu = phase_two_time_acf_unbiased(res["Z"])
        lm = lambda_mem(Cu, sample_dt)
        ok = math.isfinite(lm["tau_e_time"]) and res["K_min"] > 0 and abs(res["K_mean"] - 1.30) < 1e-12
        e2e_ok = e2e_ok and ok
        e2e.append({"dist": dist, "c": c, "r_mean": res["r_mean"], "K_cov_realized": res["K_cov_realized"],
                    "site_incident_K_spread": res["site_incident_K_spread"], "tau_e": lm["tau_e_time"]})
        print(f"    {dist:8s} c={c:.2f}: r={res['r_mean']:.3f} CoV={res['K_cov_realized']:.3f} "
              f"incident_spread={res['site_incident_K_spread']:.4f} tau_e={lm['tau_e_time']:.2f}  "
              f"{'ok' if ok else 'FAIL'}")
    out["graded_end_to_end"] = {"rows": e2e, "pass": bool(e2e_ok)}
    passes["graded_end_to_end"] = bool(e2e_ok)

    # --- SMOKE 5: the HORIZON EXTRACTOR fires on BOTH axes ---
    #   (a) marginal-vs-bulk (tau_e): a slow power-law C -> MARGINAL; a fast-decaying C -> BULK.
    #   (b) shape separation (fit_memory): real synthetic power reads POWER, exp reads EXPONENTIAL.
    print("\n[5] HORIZON EXTRACTOR (lambda_mem tau_e marginal/bulk + fit_memory POWER/EXP shape):")
    n = N_RECORD
    lags = np.arange(n)
    C_marg = (1.0 + lags).astype(float) ** (-0.05)          # slow power-law => censored/marginal tau_e
    C_bulk = np.exp(-(lags * sample_dt) / 0.15)             # fast exp (tau=0.15) => tau_e<=0.5 (BULK)
    lm_marg = lambda_mem(C_marg, sample_dt)
    lm_bulk = lambda_mem(C_bulk, sample_dt)
    Cu_pow, _ = ev2.synth_phase_acf("power", alpha=0.05, seed=7)
    Cu_exp, _ = ev2.synth_phase_acf("exp", seed=8)
    fit_pow = fit_memory(Cu_pow, sample_dt)
    fit_exp = fit_memory(Cu_exp, sample_dt)
    marg_bulk_ok = bool(lm_marg["marginal"] and lm_bulk["bulk"] and not lm_bulk["marginal"])
    shape_ok = bool(fit_pow["token"] == "POWER" and fit_exp["token"] == "EXPONENTIAL")
    horizon_ok = bool(marg_bulk_ok and shape_ok)
    out["horizon_extractor"] = {"marginal_series": {"tau_e": lm_marg["tau_e_time"], "marginal": lm_marg["marginal"]},
                                "bulk_series": {"tau_e": lm_bulk["tau_e_time"], "bulk": lm_bulk["bulk"]},
                                "shape_power_token": fit_pow["token"], "shape_exp_token": fit_exp["token"],
                                "marg_bulk_ok": marg_bulk_ok, "shape_ok": shape_ok, "pass": bool(horizon_ok)}
    passes["horizon_extractor"] = bool(horizon_ok)
    print(f"    marginal axis: power-law C -> tau_e={lm_marg['tau_e_time']:.1f} marginal={lm_marg['marginal']} ; "
          f"fast-exp C -> tau_e={lm_bulk['tau_e_time']:.3f} bulk={lm_bulk['bulk']}")
    print(f"    shape   axis: synth power -> {fit_pow['token']} ; synth exp -> {fit_exp['token']}")
    print(f"    -> horizon extractor fires on both axes (marginal/bulk + POWER/EXP): {'PASS' if horizon_ok else 'FAIL'}")

    # --- SMOKE 6: the FROZEN ADJUDICATOR fires all four tokens (both-way reachability) ---
    print("\n[6] FROZEN ADJUDICATOR — all four tokens reachable on synthetic arms:")
    POW = ("POWER", 50.0, 0.05); EXP = ("EXPONENTIAL", 0.30, 0.90)
    BULK = ("EXPONENTIAL", 0.20, 0.90)                  # low-beta bulk anchor
    # A CONFIRMED arm: low-beta BULK + a >=3-cell POWER-MARGINAL plateau
    confirmed_spec = {0.20: BULK, 1.00: POW, 1.12: POW, 1.30: POW, 1.60: POW}
    # A collapsed arm (LOAD-BEARING): plateau destroyed, EXPONENTIAL/bulk everywhere
    collapsed_spec = {0.20: BULK, 1.00: EXP, 1.12: EXP, 1.30: EXP, 1.60: EXP}
    # A preserved arm at reduced grid (NOT-NEEDED): POWER-MARGINAL plateau kept, tau within 30%
    POWk = ("POWER", 45.0, 0.06)
    preserved_spec = {0.20: BULK, 0.80: BULK, 1.00: POWk, 1.12: POWk, 1.30: POWk, 1.60: POWk, 2.00: POWk}
    # A degraded-but-surviving arm (PARTIAL): only a 2-cell power plateau
    partial_spec = {0.20: BULK, 0.80: BULK, 1.00: EXP, 1.12: POW, 1.30: POW, 1.60: EXP, 2.00: EXP}

    uniform_arm = _synth_arm(confirmed_spec)

    # (a) LOAD-BEARING: graded uniform c=.3/.4/.5 all collapsed (deepening tau ratios)
    lb_arms = {("uniform", 0.30): _synth_arm({0.20: BULK, 0.80: BULK, 1.00: ("EXPONENTIAL", 0.40, 0.9),
                                              1.12: ("EXPONENTIAL", 0.40, 0.9), 1.30: ("EXPONENTIAL", 0.40, 0.9),
                                              1.60: ("EXPONENTIAL", 0.40, 0.9), 2.00: ("EXPONENTIAL", 0.40, 0.9)}),
               ("uniform", 0.40): _synth_arm({0.20: BULK, 0.80: BULK, 1.00: ("EXPONENTIAL", 0.30, 0.9),
                                              1.12: ("EXPONENTIAL", 0.30, 0.9), 1.30: ("EXPONENTIAL", 0.30, 0.9),
                                              1.60: ("EXPONENTIAL", 0.30, 0.9), 2.00: ("EXPONENTIAL", 0.30, 0.9)}),
               ("uniform", 0.50): _synth_arm({0.20: BULK, 0.80: BULK, 1.00: ("EXPONENTIAL", 0.20, 0.9),
                                              1.12: ("EXPONENTIAL", 0.20, 0.9), 1.30: ("EXPONENTIAL", 0.20, 0.9),
                                              1.60: ("EXPONENTIAL", 0.20, 0.9), 2.00: ("EXPONENTIAL", 0.20, 0.9)})}
    adj_lb = adjudicate_graded(uniform_arm, lb_arms)

    # (b) NOT-NEEDED: graded uniform c=.5 preserved + bimodal c=.5 preserved
    nn_arms = {("uniform", 0.50): _synth_arm(preserved_spec),
               ("bimodal", 0.50): _synth_arm(preserved_spec)}
    adj_nn = adjudicate_graded(uniform_arm, nn_arms)

    # (c) PARTIAL: graded uniform c=.3 degrades to a 2-cell plateau; c=.5 also not confirmed
    partial_arms = {("uniform", 0.30): _synth_arm(partial_spec),
                    ("uniform", 0.50): _synth_arm(partial_spec),
                    ("bimodal", 0.50): _synth_arm(partial_spec)}
    adj_partial = adjudicate_graded(uniform_arm, partial_arms)

    # (d) VOID: uniform arm not CONFIRMED
    void_uniform = _synth_arm(collapsed_spec)
    adj_void = adjudicate_graded(void_uniform, nn_arms)

    tok_lb = adj_lb["token"]; tok_nn = adj_nn["token"]
    tok_partial = adj_partial["token"]; tok_void = adj_void["token"]
    reach_ok = (tok_lb == "UNIFORM-K-LOAD-BEARING" and tok_nn == "UNIFORM-K-NOT-NEEDED"
                and tok_partial.startswith("PARTIAL") and tok_void.startswith("VOID"))
    out["adjudicator_reachability"] = {"LOAD_BEARING_scenario": tok_lb, "NOT_NEEDED_scenario": tok_nn,
                                       "PARTIAL_scenario": tok_partial, "VOID_scenario": tok_void,
                                       "load_bearing_checks": adj_lb.get("load_bearing_checks"),
                                       "not_needed_checks": adj_nn.get("not_needed_checks"),
                                       "partial_crossover_c_star": adj_partial.get("crossover_c_star"),
                                       "pass": bool(reach_ok)}
    passes["adjudicator_reachability"] = bool(reach_ok)
    print(f"    LOAD-BEARING scenario -> {tok_lb}")
    print(f"    NOT-NEEDED   scenario -> {tok_nn}")
    print(f"    PARTIAL      scenario -> {tok_partial}")
    print(f"    VOID         scenario -> {tok_void}")
    print(f"    -> both-way tokens genuinely reachable: {'PASS' if reach_ok else 'FAIL'}")

    # --- SMOKE 7: secondary graded-helicity reduces to V2 at c=0 (sanity for the optional leg) ---
    print("\n[7] SECONDARY graded-helicity c=0 reduction to V2 (small L, optional leg sanity):")
    hg = run_helicity_cell_graded(24, 1.20, seed=101, c=0.0, dist="uniform",
                                  n_anneal=3000, n_burn=6000, n_samples=600, sample_every=8)
    hv = ev2.run_helicity_cell(24, 1.20, seed=101, n_anneal=3000, n_burn=6000, n_samples=600, sample_every=8)
    hel_ok = abs(hg["beta_upsilon"] - hv["beta_upsilon"]) < 1e-9
    out["helicity_graded_c0_reduction"] = {"graded": hg["beta_upsilon"], "v2": hv["beta_upsilon"],
                                           "abs_diff": abs(hg["beta_upsilon"] - hv["beta_upsilon"]),
                                           "pass": bool(hel_ok)}
    passes["helicity_c0_reduction"] = bool(hel_ok)
    print(f"    graded beta*Upsilon={hg['beta_upsilon']:+.6f}  V2 beta*Upsilon={hv['beta_upsilon']:+.6f}  "
          f"|diff|={abs(hg['beta_upsilon']-hv['beta_upsilon']):.2e}  {'PASS' if hel_ok else 'FAIL'}")

    # --- SMOKE 8: honest runtime projection for the frozen verdict grid ---
    print("\n[8] RUNTIME PROJECTION (micro-benchmark x frozen graded step budget):")
    proj = project_runtime()
    out["runtime_projection"] = proj
    print(f"    sec/site-step(L=96,graded)={proj['sec_per_site_step']:.2e}  lattice runs={proj['n_lattice_runs']}")
    print(f"    projected MEMORY runtime ~ {proj['projected_min_memory']:.1f} min "
          f"(~{proj['projected_min_memory']/60.0:.2f} hr)  "
          f"[+ optional helicity {proj['projected_min_helicity_optional']:.1f} min]")

    # --- summary ---
    smoke_pass = all(passes.values())
    out["passes"] = passes
    out["smoke_pass"] = bool(smoke_pass)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    out["launch_command"] = ("cd foundation/experiments/ep_kuramoto && "
                             "python3 -u z4_uniform_k.py --run --confirm-verdict")
    print("\n" + "=" * 92)
    print("SMOKE SUMMARY:")
    for k, val in passes.items():
        print(f"    {k:28s} : {'PASS' if val else 'FAIL'}")
    print(f"  => {'ALL PASS' if smoke_pass else 'FAIL'}  ({out['runtime_seconds']}s)")
    print(f"  VERDICT is GATED on {GRADED_PREREG} committed AND the G2 battery passing AND G-ZERO CONFIRMED.")
    print(f"  Launch (fired by the ORCHESTRATOR, not here):\n    {out['launch_command']}")
    print("=" * 92)
    with open(os.path.join(_HERE, RESULTS_SMOKE_JSON), "w") as f:
        json.dump(out, f, indent=2, default=float)
    return out


# ============================================================================
# VERDICT RUN (GATED — prereg committed BEFORE launch AND G2 battery passes AND G-ZERO CONFIRMED)
# ============================================================================
def run_verdict(with_helicity=False):
    t0 = time.time()
    print("=" * 92)
    print("GRADED-K vs UNIFORM-K EDGE-MEMORY TEST [VERDICT] — the frozen grid (this IS the pre-registered run)")
    print("=" * 92)

    # --- G2 HARD GATE: the certified V2 calibration battery must pass BEFORE any row ---
    battery_pass, battery = calibration_battery(verbose=True)
    if not battery_pass:
        sys.exit("VERDICT ABORTED (G2): the bidirectional calibration battery FAILED — NO rows written.")

    sample_dt = SAMPLE_EVERY * DT
    results = {"mode": "verdict", "frozen_graded_constants": frozen_graded_constants(),
               "sample_dt": sample_dt, "calibration_battery": battery, "arms": {}}
    graded_grid = REDUCED_BETA_GRID if USE_REDUCED_GRADED_GRID else BETA_GRID

    # --- (i) the UNIFORM arm (c=0) on the FULL beta grid — this IS V2; G-ZERO hard gate ---
    print("\n--- UNIFORM arm (c=0.0, dist=uniform, FULL beta grid) = the G-ZERO self-consistency gate ---")
    uniform_arm = run_arm("uniform", 0.0, BETA_GRID, SEEDS, tag="UNIFORM ")
    results["arms"]["uniform@c=0.00"] = {"MEMORY_VERDICT": uniform_arm["MEMORY_VERDICT"],
                                         "plateau_power": uniform_arm["plateau_power"],
                                         "n_pm": uniform_arm["n_pm"],
                                         "low_beta_is_bulk": uniform_arm["low_beta_is_bulk"],
                                         "per_beta": uniform_arm["per_beta"], "cells": uniform_arm["cells"]}
    if not _is_confirmed(uniform_arm["MEMORY_VERDICT"]):
        results["VERDICT"] = f"VOID(G-ZERO failed: uniform c=0 = {uniform_arm['MEMORY_VERDICT']})"
        results["runtime_seconds"] = round(time.time() - t0, 1)
        with open(os.path.join(_HERE, RESULTS_JSON), "w") as f:
            json.dump(results, f, indent=2, default=float)
        sys.exit(f"VERDICT VOID (G-ZERO): uniform c=0 arm is {uniform_arm['MEMORY_VERDICT']} "
                 "(expected CONFIRMED) — the rig is broken; NO interpretation.")

    # --- (ii) the GRADED arms: uniform dist c>0 + bimodal stress, on the reduced grid ---
    graded_arms = {}
    for dist, c_list in GRADED_DIST_C.items():
        for c in c_list:
            if c == 0.0 and dist == "uniform":
                continue                                    # the uniform arm above
            print(f"\n--- GRADED arm (dist={dist}, c={c:.2f}, reduced grid) ---")
            arm = run_arm(dist, c, graded_grid, SEEDS, tag="GRADED ")
            graded_arms[(dist, round(c, 2))] = arm
            results["arms"][f"{dist}@c={c:.2f}"] = {
                "MEMORY_VERDICT": arm["MEMORY_VERDICT"], "plateau_power": arm["plateau_power"],
                "n_pm": arm["n_pm"], "low_beta_is_bulk": arm["low_beta_is_bulk"],
                "per_beta": arm["per_beta"], "cells": arm["cells"]}

    # --- (iii) FROZEN both-way adjudication (prereg §5) ---
    graded_arms[("uniform", 0.0)] = uniform_arm
    adjudication = adjudicate_graded(uniform_arm, graded_arms)
    results["graded_adjudication"] = adjudication
    results["VERDICT"] = adjudication["token"]

    # --- (iv) OPTIONAL secondary graded-helicity corroboration ({uniform, c=0.30}) ---
    if with_helicity:
        print("\n--- SECONDARY graded-helicity corroboration ({uniform, c=0.30}) ---")
        hel_cells = []
        for dist_c in (("uniform", 0.0), ("uniform", 0.30)):
            for L in ev2.HELICITY_L:
                for beta in ev2.HELICITY_BETA_GRID:
                    for seed in ev2.HELICITY_SEEDS:
                        h = run_helicity_cell_graded(L, beta, seed, c=dist_c[1], dist=dist_c[0])
                        hel_cells.append(h)
        results["helicity_graded"] = {"cells": hel_cells}

    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 92)
    print("FROZEN GRADED VERDICT:", adjudication["token"])
    print("  interpretation:", adjudication.get("interpretation", ""))
    print("=" * 92)
    with open(os.path.join(_HERE, RESULTS_JSON), "w") as f:
        json.dump(results, f, indent=2, default=float)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + guards + adjudicator (fast); NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen verdict grid (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    ap.add_argument("--with-helicity", action="store_true", help="add the secondary graded-helicity corroboration")
    args = ap.parse_args()

    if args.smoke or not args.run:
        smoke()
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND the prereg ({GRADED_PREREG}) "
                 "git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_verdict(with_helicity=args.with_helicity)


if __name__ == "__main__":
    main()
