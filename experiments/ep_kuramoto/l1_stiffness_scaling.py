#!/usr/bin/env python3
"""
THE L1 STIFFNESS-SCALING TEST — convert x_para from EMPIRICAL-ANCHORED to PREDICTED (2026-07-07).

WHAT THIS RIG IS FOR.  The L1 LEMMA (`L1_LEMMA_2026-07-05.md`) decomposed the frozen-vortex helicity as
`Upsilon = K_eff_all*(1 - x_sw - x_vortex(core) - x_para)`, with x_sw DERIVED, x_vortex(core) DERIVED-form +
exact-from-the-deterministic-profile, and x_para EMPIRICAL-ANCHORED: its FORM `C*ln(L/2)/L^2` is derived
(the vortex-pair log over L^2 bonds, `L1_LEMMA §4.2`), but the coefficient `C_PARA=4.6553` is fixed by a
SINGLE anchor (the scha L=32 aa diagnostic, `x_para(32)=0.01261`).  A single-anchored constant is not a
prediction.  THE ONLY WAY x_para becomes PREDICTED is its SIZE-SCALING: measure x_para INDEPENDENTLY at a
LADDER of sizes and test whether it follows the derived `ln(L/2)/L^2` law WITHOUT re-anchoring at each size.

  * If it does  => x_para's scaling is PREDICTED (the shape, not just one point, is right) => the L1 link
                   [H-STIFF] closes to DERIVED (its last EMPIRICAL-ANCHORED term is now shape-predicted).
  * If it scales but as a DIFFERENT law => the L1-LEMMA decomposition is INCOMPLETE (report the exponent).
  * If it does not scale (~const / noise) => x_para stays FITTED, the link stays EMPIRICAL-ANCHORED.

This is the CHEAPEST closable piece of the 2/pi ledger (SCOPE item-1: distinct + already-built/runnable):
it reuses the L1-lemma rig VERBATIM and only adds the multi-size loop + a frozen scaling adjudicator.

DELIBERATE NON-FORK.  The per-arm apples-to-apples helicity + x_para extraction (`measure_arm`), the frozen
prediction `x_para_pred = C_PARA*ln(L/2)/L^2`, ARM_D, the budgets and the git-gate PATTERN are IMPORTED
from `l1_lemma_check` (which imports `l1_direct_check` + `scha_check` + `edge_memory_v2`).  The frozen-vortex
CONSTRUCTION (`build_frozen_vortex`) and the four objects (`four_objects`) are used directly, exactly as
`l1_lemma_check` uses them.  The ONLY additions here are (a) the L-ladder loop, (b) three frozen scaling
statistics (log-log slope p_fit; compensated-B trend s_B; B relative spread), and (c) the both-way token.

THE MEASURED OBJECT (kept distinct — the program's 4th same-value-wrong-object guard):
  x_para_meas(L) := param_aa(L)/K_eff_all(L)  at the cold ANNEAL point (D=0.05), the vortex paramagnetic
  soft-mode SCHA misses.  It is `measure_arm(...,'ANNEAL')['x_para_measured']` — the SAME estimator the L1
  lemma uses at L=32, now swept over L.  x_para(D=0)=0 EXACTLY, so ANNEAL is the correct measurement point.

THE FROZEN PREDICTION (declared in `docs/L1_STIFFNESS_SCALING_PREREG_2026-07-07.md` BEFORE any verdict run):
  x_para(L) = C * ln(L/2)/L^2.  Two anchor-free signatures of THIS specific form (both frozen):
    (1) compensated B(L) := x_para_meas(L)*L^2/ln(L/2) is CONSTANT across L (the log is present) -- a pure
        1/L^2 (no log) makes B DECREASE ~2x over the ladder; a constant x_para makes B EXPLODE upward ~14x.
    (2) the free log-log slope p_fit ~ -1.61 (the DERIVED form's effective slope over {12..64}; NOT -2,
        the ln(L/2) numerator lifts it) -- a flat x_para gives ~0.

FROZEN BOTH-WAY TOKENS (frozen BEFORE any run):
  L1-SCALING-CONFIRMED : x_para SCALES (|p_fit|>=0.80) AND follows the ln/L^2 form (B does not decrease:
        s_B>=-0.20, AND B relative spread<=0.60).  => x_para is PREDICTED not fitted => [H-STIFF] DERIVED.
  L1-SCALING-WRONG-LAW : x_para SCALES (|p_fit|>=0.80) but NOT as ln/L^2 (s_B<-0.20 OR spread>0.60).
        => the decomposition is INCOMPLETE; report the empirical exponent.  A NULL is a result.
  L1-NO-SCALING        : x_para does NOT scale (|p_fit|<0.80): ~const or noise.  => still FITTED, the link
        stays EMPIRICAL-ANCHORED.  A NULL is a result.

HONEST TIERS (mandatory): STANDARD / DERIVED / EMPIRICAL / IMPORTED / DESIGN-CHOICE / CONJECTURAL /
HYPOTHESIS.  Never round up.  A NULL is a result.  The anchor C_PARA is used ONLY as a reference constant
for the reported prediction table -- the ADJUDICATION is anchor-FREE (it tests the SHAPE, not the scale).

Run:  python3 l1_stiffness_scaling.py --smoke                 # machinery + synthetic-adjudicator (fast)
      python3 l1_stiffness_scaling.py --run --confirm-verdict  # GATED verdict (prereg + rig committed FIRST)
"""

import argparse
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l1_lemma_check as lem      # noqa: E402  (measure_arm, x_para_pred, C_PARA, ARM_D, budgets) -- REUSED VERBATIM
import l1_direct_check as l1      # noqa: E402  (build_frozen_vortex)  -- same import lem uses
import scha_check as sc           # noqa: E402  (four_objects, measure_flat_control) -- same import lem uses

# ============================================================================
# FROZEN CONSTANTS — inherited (each named by WHICH OBJECT it is)
# ============================================================================
C_PARA = lem.C_PARA               # 4.6553 anchor (L=32); REFERENCE-ONLY here, the adjudication is anchor-free [IMPORTED]
D_ANNEAL = lem.ARM_D["ANNEAL"]    # 0.05 cold eval noise (x_para(D=0)=0 exactly -> ANNEAL is the read point)  [DESIGN]

L_LADDER = [12, 16, 24, 32, 48, 64]   # size ladder (L=8 EXCLUDED: cores cramped alive~0.86, x_para~0.10       [DESIGN]
                                      #   non-perturbative, ln/L^2 far from asymptote -- slope 8->12 = -1.37)
SEEDS = [201, 202, 203, 204, 205]     # 5 seeds (match l1/scha 201.. family; +2 over lemma for tighter SEM)     [DESIGN]

# measurement budgets — match the L1 lemma's frozen measurement so x_para(L=32) reproduces it exactly
N_MEAS_BURN = lem.N_MEAS_BURN     # 4_000
N_MEAS_SAMPLES = lem.N_MEAS_SAMPLES  # 12_000
N_FLAT_BURN = lem.N_FLAT_BURN     # 8_000  (flat control, for the SECONDARY FSS-route cross-check)
N_FLAT_SAMPLES = lem.N_FLAT_SAMPLES  # 16_000

# ============================================================================
# FROZEN REFERENCE (the DERIVED form's own numbers over THIS ladder; computed, not fitted)
# ============================================================================
# Effective global log-log slope of x_para = C*ln(L/2)/L^2 over L_LADDER (OLS of ln f vs ln L):
P_DERIVED_REF = -1.609            # [DERIVED] the ln(L/2)/L^2 form's slope; pure 1/L^2 -> -2.0, const -> 0.0
# The DERIVED form's compensated B is EXACTLY constant (s_B=0, spread=0 by construction); the finite-L
# subleading core drift (seen in x_vortex's A: 1.92->2.24, +17% up over {16..48}) makes real B drift mildly
# UPWARD -> s_B >= 0 for a true DERIVED law.  A pure 1/L^2 makes B DECREASE (s_B ~ -0.39); const explodes.

# ============================================================================
# FROZEN adjudication cuts (both-way falsifier; frozen BEFORE any run)
# ============================================================================
P_MIN_SCALE = 0.80                # |p_fit| >= this => x_para SCALES (else NO-SCALING).  DERIVED |p|=1.61.
SB_MIN = -0.20                    # normalized B-trend slope >= this => the ln(L/2) log is present (not 1/L^2).
                                  #   DERIVED s_B >= 0 (flat/up); pure 1/L^2 s_B = -0.39 (fails by margin).
SPREAD_MAX = 0.60                 # B relative spread (max-min)/mean <= this => no const-style explosion.
                                  #   DERIVED+drift+noise spread ~0.2-0.45; const spread ~2.4 (fails).

PREREG = "docs/L1_STIFFNESS_SCALING_PREREG_2026-07-07.md"
RIG = "experiments/ep_kuramoto/l1_stiffness_scaling.py"


# ============================================================================
# SCALING STATISTICS — the three frozen anchor-free signatures
# ============================================================================
def _lnh(L):
    return math.log(L / 2.0)


def loglog_slope(Ls, xs, w=None):
    """Free power-law exponent p: OLS slope of ln(x) vs ln(L) (optionally 1/sem^2-weighted)."""
    x = np.log(np.asarray(Ls, float))
    y = np.log(np.asarray(xs, float))
    if w is None:
        A = np.vstack([x, np.ones_like(x)]).T
        return float(np.linalg.lstsq(A, y, rcond=None)[0][0])
    w = np.asarray(w, float)
    W = np.diag(w)
    A = np.vstack([x, np.ones_like(x)]).T
    beta = np.linalg.solve(A.T @ W @ A, A.T @ W @ y)
    return float(beta[0])


def compensated_B(Ls, xs):
    """B(L) = x_para(L) * L^2 / ln(L/2).  Constant iff the ln(L/2)/L^2 FORM holds (tests the log too)."""
    return np.array([xs[i] * Ls[i] * Ls[i] / _lnh(Ls[i]) for i in range(len(Ls))], float)


def sB_normalized(Ls, xs):
    """Normalized OLS slope of B vs ln(L/2), divided by mean(B).  ~0 (or +) for DERIVED; ~-0.39 for 1/L^2."""
    B = compensated_B(Ls, xs)
    u = np.array([_lnh(L) for L in Ls], float)
    A = np.vstack([u, np.ones_like(u)]).T
    slope = float(np.linalg.lstsq(A, B, rcond=None)[0][0])
    return slope / float(np.mean(B))


def B_spread(Ls, xs):
    """Relative spread of B: (max - min)/mean.  0 for exact DERIVED; ~2.4 for a constant x_para."""
    B = compensated_B(Ls, xs)
    return float((B.max() - B.min()) / np.mean(B))


def reduced_chi2(Ls, xs, sems, model_fn, n_params):
    """Reduced chi^2 of a 1-parameter (amplitude) model against measured x_para +/- sem.  REPORTED, not
    adjudicating (chi^2 is sem-estimate-sensitive; the token rests on the three transparent cuts)."""
    xs = np.asarray(xs, float); sems = np.asarray(sems, float)
    shape = np.array([model_fn(L) for L in Ls], float)
    sems = np.where(sems <= 0, np.nan, sems)
    C = np.nansum(xs * shape / sems**2) / np.nansum(shape**2 / sems**2)   # weighted amplitude
    resid = (xs - C * shape) / sems
    dof = max(len(Ls) - n_params, 1)
    return float(np.nansum(resid**2) / dof), float(C)


# ============================================================================
# PER-SIZE MEASUREMENT — x_para(L), reusing lem.measure_arm VERBATIM
# ============================================================================
def measure_xpara_at(L, seeds, budgets, with_fss=True):
    """Measure x_para(L) = param_aa/K_eff_all at ANNEAL over `seeds` (the PRIMARY, direct route).
    Optionally also the SECONDARY FSS-route x_para_FSS = (rho_C - rho_A) - x_sw (rho_C free at D=0; x_sw
    from the vortex-free flat control) -- an independent cross-check, REPORTED not adjudicated."""
    st = l1.build_frozen_vortex(L, seeds[0])          # deterministic construction (seed unused by the imprint)
    obj = sc.four_objects(st)
    keff = obj["K_CLR"]
    x_direct = []; rho_A = []
    for seed in seeds:
        r = lem.measure_arm(st, "ANNEAL", D_ANNEAL, seed, obj, budgets)
        x_direct.append(r["x_para_measured"])
        rho_A.append(r["rho_aa"])
    x_direct = np.asarray(x_direct, float)
    row = {
        "L": L, "K_eff_all": float(keff), "n_alive_x": int(obj["n_alive_x"]),
        "x_para_mean": float(np.mean(x_direct)),
        "x_para_sem": float(np.std(x_direct, ddof=1) / math.sqrt(len(seeds))) if len(seeds) > 1 else 0.0,
        "x_para_by_seed": [float(v) for v in x_direct],
        "x_para_pred": float(lem.x_para_pred(L)),
        "rho_A_mean": float(np.mean(rho_A)),
    }
    if with_fss:
        r_c = lem.measure_arm(st, "CONSOLIDATE", 0.0, seeds[0], obj, budgets)   # D=0 -> free (no Langevin)
        flat = sc.measure_flat_control(L, keff, D_ANNEAL, seeds[0],
                                       n_burn=N_FLAT_BURN, n_samples=N_FLAT_SAMPLES)
        x_sw = 1.0 - flat["rho"]
        row["rho_C"] = float(r_c["rho_aa"])
        row["x_sw_flat"] = float(x_sw)
        row["x_para_fss"] = float((r_c["rho_aa"] - row["rho_A_mean"]) - x_sw)   # (rho_C - rho_A) - x_sw
    return row


# ============================================================================
# ADJUDICATION — the L1-SCALING both-way token (frozen BEFORE any run)
# ============================================================================
def adjudicate(Ls, x_mean, x_sem):
    """Ls, x_mean, x_sem parallel arrays.  Returns the frozen token + the three statistics."""
    w = np.array([1.0 / max(s, 1e-9) ** 2 for s in x_sem], float) if all(s > 0 for s in x_sem) else None
    p_fit = loglog_slope(Ls, x_mean, w=w)
    s_B = sB_normalized(Ls, x_mean)
    spread = B_spread(Ls, x_mean)
    B = compensated_B(Ls, x_mean)

    scales = abs(p_fit) >= P_MIN_SCALE
    form_ok = (s_B >= SB_MIN) and (spread <= SPREAD_MAX)

    if not scales:
        token = "L1-NO-SCALING"
        plain = ("x_para does NOT scale with system size (|p_fit| < 0.80): it is ~constant or noise-"
                 "dominated.  Its size-dependence is NOT resolved => x_para stays EMPIRICAL-ANCHORED "
                 "(fitted at one size), and the L1 link [H-STIFF] stays EMPIRICAL-ANCHORED.  A NULL is a "
                 "result.")
    elif form_ok:
        token = "L1-SCALING-CONFIRMED"
        plain = ("x_para SCALES (|p_fit|>=0.80) and follows the DERIVED ln(L/2)/L^2 form: the compensated "
                 "B = x_para*L^2/ln(L/2) does NOT decrease (s_B>=-0.20, the vortex-pair LOG is present, "
                 "ruling out a pure 1/L^2) and does not explode (spread<=0.60, ruling out a constant).  The "
                 "shape -- not just one anchor point -- is right => x_para's size-scaling is PREDICTED, not "
                 "fitted.  Its coefficient stays anchored, but the FORM the L1 lemma derived is confirmed "
                 "across the ladder => the last EMPIRICAL-ANCHORED term of [H-STIFF] closes to DERIVED-form.")
    else:
        token = "L1-SCALING-WRONG-LAW"
        why = []
        if s_B < SB_MIN:
            why.append(f"B DECREASES (s_B={s_B:+.3f}<{SB_MIN}: the ln(L/2) log is weaker/absent, ~pure 1/L^2)")
        if spread > SPREAD_MAX:
            why.append(f"B spread {spread:.3f}>{SPREAD_MAX} (not a clean single-power form)")
        plain = ("x_para SCALES (|p_fit|>=0.80) but NOT as the DERIVED ln(L/2)/L^2 form: " + "; ".join(why) +
                 f".  Empirical exponent p_fit={p_fit:+.3f} (DERIVED ref {P_DERIVED_REF}).  The L1-LEMMA "
                 "decomposition is INCOMPLETE -- a term is missing or the log structure is mis-derived.  A "
                 "NULL is a result.")

    return {
        "PRIMARY_TOKEN": token, "plain_language": plain,
        "p_fit": float(p_fit), "P_DERIVED_REF": P_DERIVED_REF, "s_B": float(s_B), "B_spread": float(spread),
        "scales": bool(scales), "form_ok": bool(form_ok),
        "B_by_L": {int(Ls[i]): float(B[i]) for i in range(len(Ls))},
        "cuts": {"P_MIN_SCALE": P_MIN_SCALE, "SB_MIN": SB_MIN, "SPREAD_MAX": SPREAD_MAX},
    }


# ============================================================================
# THE GIT GATE — copied from lem.prereg_committed, pointed at THIS prereg + THIS rig
# ============================================================================
def prereg_committed():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(os.path.join(here, "..", ".."))     # foundation/
    for rel, label in ((PREREG, "prereg"), (RIG, "rig")):
        path = os.path.join(root, rel)
        if not os.path.exists(path):
            return False, f"{rel} does not exist"
        try:
            tracked = subprocess.run(["git", "ls-files", "--error-unmatch", rel],
                                     cwd=root, capture_output=True, text=True)
            if tracked.returncode != 0:
                return False, f"{rel} is not git-tracked (commit it BEFORE launch)"
            dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", rel],
                                   cwd=root, capture_output=True, text=True)
            if dirty.stdout.strip():
                return False, f"{rel} has UNCOMMITTED changes (freeze it BEFORE launch)"
        except Exception as e:  # noqa: BLE001
            return False, f"git check failed: {e}"
    return True, "committed"


# ============================================================================
# RUNTIME PROJECTION (micro-benchmark based)
# ============================================================================
def project_runtime():
    import edge_memory_v2 as v2
    PI, PJ, N = v2.lattice_neighbors(32)
    rng = np.random.default_rng(0)
    theta = rng.uniform(-math.pi, math.pi, N)
    Kbond = np.full(len(PI), 1.0)
    noise = math.sqrt(2.0 * 1.0 * lem.DT)
    for _ in range(20):
        g = l1.grad_H_perbond(theta, PI, PJ, N, Kbond); theta = theta - g * lem.DT + noise * rng.standard_normal(N)
    t0 = time.time(); nb = 120
    for _ in range(nb):
        g = l1.grad_H_perbond(theta, PI, PJ, N, Kbond); theta = theta - g * lem.DT + noise * rng.standard_normal(N)
    sps = (time.time() - t0) / nb
    arm = N_MEAS_BURN + N_MEAS_SAMPLES * lem.MEAS_SAMPLE_EVERY          # ANNEAL per seed
    flat = N_FLAT_BURN + N_FLAT_SAMPLES * lem.MEAS_SAMPLE_EVERY         # flat control (seed0)
    total = 0.0
    for L in L_LADDER:
        scale = (L * L) / (32 * 32)
        total += (len(SEEDS) * arm + flat) * scale                     # CONSOLIDATE D=0 is free
    return {"sec_per_step_L32": sps, "projected_total_sec": total * sps,
            "projected_total_min": total * sps / 60.0, "ladder": L_LADDER, "seeds": len(SEEDS)}


# ============================================================================
# MONTE-CARLO CALIBRATION — the frozen cuts' both-way separation under realistic noise (committed receipt)
# ============================================================================
def mc_calibration(noise_levels=(0.06, 0.12), n_trials=2000, seed=7):
    """Draw synthetic x_para(L) from each true law with Gaussian per-point noise and tally the token rate.
    TRUE-DERIVED uses an x_vortex-like UPWARD finite-L drift (B ~ C*(0.85+0.11*ln(L/2)), +~25% over the
    ladder) so the receipt is honest about the subleading core drift.  This makes the prereg's calibration
    reproducible from the committed rig (not just an inline claim)."""
    rng = np.random.default_rng(seed)
    x32 = lem.x_para_pred(32)
    laws = {
        "DERIVED_drift": lambda L: C_PARA * (0.85 + 0.11 * _lnh(L)) * _lnh(L) / (L * L),
        "PURE_1_L2":     lambda L: x32 * (32.0 / L) ** 2,
        "CONST":         lambda L: x32,
    }
    rates = {}
    for nz in noise_levels:
        rates[nz] = {}
        for name, fn in laws.items():
            tally = {}
            for _ in range(n_trials):
                xs = [max(fn(L) * (1.0 + nz * rng.standard_normal()), 1e-9) for L in L_LADDER]
                tok = adjudicate(L_LADDER, xs, [0.0] * len(L_LADDER))["PRIMARY_TOKEN"]
                tally[tok] = tally.get(tok, 0) + 1
            rates[nz][name] = {k: v / n_trials for k, v in tally.items()}
    return {"noise_levels": list(noise_levels), "n_trials": n_trials, "rates": rates}


# ============================================================================
# SMOKE — single-size L1-lemma reproduction + multi-size loop + SYNTHETIC adjudicator (NOT the verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    print("=" * 98)
    print("L1 STIFFNESS-SCALING TEST [SMOKE] — reproduce-L1-lemma + multi-size loop + synthetic adjudicator")
    print("  (NOT the verdict; the verdict is git-gated on the prereg + this rig being committed clean)")
    print("=" * 98)
    out = {"mode": "smoke"}

    # [1] FROZEN reference table (the DERIVED form's own numbers over the ladder; anchor is REFERENCE-only)
    print("\n[1] FROZEN reference: x_para_pred = C_PARA*ln(L/2)/L^2 (C_PARA=%.4f, L=32 anchor):" % C_PARA)
    print(f"    {'L':>4} {'x_para_pred':>12} {'B=x*L^2/ln(L/2)':>16}")
    ref = {}
    for L in L_LADDER:
        xp = lem.x_para_pred(L); B = xp * L * L / _lnh(L)
        ref[L] = {"x_para_pred": xp, "B": B}
        print(f"    {L:4d} {xp:12.6f} {B:16.4f}")
    p_ref = loglog_slope(L_LADDER, [lem.x_para_pred(L) for L in L_LADDER])
    print(f"    -> DERIVED-form log-log slope over the ladder = {p_ref:+.4f} (frozen ref {P_DERIVED_REF}); "
          f"B is constant by construction (s_B=0, spread=0).")
    out["smoke1_reference"] = {"ref": {str(k): v for k, v in ref.items()}, "p_derived_recomputed": p_ref}

    # [2] SINGLE-SIZE reproduce the L1-lemma 4-digit match (L=32 seed201, short budget)
    print("\n[2] SINGLE-SIZE reproduce L1-lemma (L=32 seed201, short budget) — x_para extractor is the lemma's:")
    st32 = l1.build_frozen_vortex(32, 201); obj32 = sc.four_objects(st32)
    bud = {"burn": 2000, "samples": 4000}
    r_c = lem.measure_arm(st32, "CONSOLIDATE", 0.0, 201, obj32, bud)
    r_a = lem.measure_arm(st32, "ANNEAL", D_ANNEAL, 201, obj32, bud)
    xv_det = 1.0 - obj32["diamag0"] / obj32["K_CLR"]
    consol_ok = abs(r_c["rho_aa"] - (1.0 - xv_det)) < 1e-4          # CONSOLIDATE == 1 - x_vortex(det), 4 digits
    anneal_ok = abs(r_a["rho_aa"] - 0.976) < 0.02                  # ANNEAL ~ scha 0.976 short-budget
    xpara_ok = abs(r_a["x_para_measured"] - lem.x_para_pred(32)) < 0.008
    print(f"    CONSOLIDATE rho_aa={r_c['rho_aa']:.4f}  (1-x_vortex(det)={1.0-xv_det:.4f})  match4dig={consol_ok}")
    print(f"    ANNEAL      rho_aa={r_a['rho_aa']:.4f}  x_para_meas={r_a['x_para_measured']:.5f}  "
          f"(pred {lem.x_para_pred(32):.5f})  ok={anneal_ok and xpara_ok}")
    single_ok = consol_ok and anneal_ok and xpara_ok
    print(f"    -> reproduces the L1-lemma single-size numbers: {'PASS' if single_ok else 'FAIL'}")
    out["smoke2_single_size"] = {"rho_C": r_c["rho_aa"], "one_minus_xvortex": 1.0 - xv_det,
                                 "rho_A": r_a["rho_aa"], "x_para_meas": r_a["x_para_measured"],
                                 "x_para_pred": lem.x_para_pred(32), "pass": bool(single_ok)}

    # [3] MULTI-SIZE loop runs tiny (2 sizes x 2 seeds, short budget) — x_para extracted per size
    print("\n[3] MULTI-SIZE loop runs tiny ({16,32} x 2 seeds, short budget) — x_para(L) extracted per size:")
    tiny = {}
    for L in (16, 32):
        row = measure_xpara_at(L, [201, 202], bud, with_fss=False)
        tiny[L] = row
        print(f"    L={L:3d}: x_para_mean={row['x_para_mean']:.5f} +/- {row['x_para_sem']:.5f} "
              f"(pred {row['x_para_pred']:.5f})  seeds={['%.5f'%v for v in row['x_para_by_seed']]}")
    loop_ok = all(math.isfinite(tiny[L]["x_para_mean"]) and tiny[L]["x_para_mean"] > 0 for L in tiny)
    print(f"    -> loop mechanically extracts a finite x_para(L) per size: {'PASS' if loop_ok else 'FAIL'}")
    out["smoke3_loop"] = {str(L): {k: tiny[L][k] for k in ("x_para_mean", "x_para_sem", "x_para_pred")}
                          for L in tiny}
    out["smoke3_loop"]["pass"] = bool(loop_ok)

    # [4] SYNTHETIC adjudicator FIRES CORRECTLY on the three hypotheses (the key both-way smoke)
    print("\n[4] SYNTHETIC adjudicator (feed idealized x_para(L); the token must fire correctly):")
    def synth(kind):
        if kind == "DERIVED":    return [lem.x_para_pred(L) for L in L_LADDER]
        if kind == "PURE_1_L2":  return [lem.x_para_pred(32) * (32.0 / L) ** 2 for L in L_LADDER]
        if kind == "CONST":      return [lem.x_para_pred(32) for _ in L_LADDER]
        if kind == "STEEP_2.5":  return [lem.x_para_pred(32) * (32.0 / L) ** 2.5 for L in L_LADDER]
    expect = {"DERIVED": "L1-SCALING-CONFIRMED", "PURE_1_L2": "L1-SCALING-WRONG-LAW",
              "CONST": "L1-NO-SCALING", "STEEP_2.5": "L1-SCALING-WRONG-LAW"}
    synth_ok = True; synth_out = {}
    for kind in ("DERIVED", "PURE_1_L2", "CONST", "STEEP_2.5"):
        xs = synth(kind)
        adj = adjudicate(L_LADDER, xs, [0.0] * len(L_LADDER))
        ok = adj["PRIMARY_TOKEN"] == expect[kind]
        synth_ok = synth_ok and ok
        synth_out[kind] = {"token": adj["PRIMARY_TOKEN"], "expect": expect[kind],
                           "p_fit": adj["p_fit"], "s_B": adj["s_B"], "B_spread": adj["B_spread"], "pass": ok}
        print(f"    {kind:10s}: token={adj['PRIMARY_TOKEN']:22s} (expect {expect[kind]:22s})  "
              f"p_fit={adj['p_fit']:+.3f} s_B={adj['s_B']:+.3f} spread={adj['B_spread']:.3f}  "
              f"{'PASS' if ok else 'FAIL'}")
    print(f"    -> adjudicator fires the correct token on all synthetic laws: {'PASS' if synth_ok else 'FAIL'}")
    out["smoke4_synthetic"] = synth_out
    out["smoke4_synthetic"]["pass"] = bool(synth_ok)

    # [4b] MONTE-CARLO CALIBRATION of the frozen cuts under realistic per-point noise (committed receipt)
    print("\n[4b] MC calibration of the frozen cuts (per-point Gaussian noise; the prereg's robustness receipt):")
    mc = mc_calibration(noise_levels=(0.06, 0.12), n_trials=2000, seed=7)
    mc_ok = True
    for nz in mc["noise_levels"]:
        rates = mc["rates"][nz]
        der = rates["DERIVED_drift"].get("L1-SCALING-CONFIRMED", 0.0)
        pur = rates["PURE_1_L2"].get("L1-SCALING-WRONG-LAW", 0.0)
        con = rates["CONST"].get("L1-NO-SCALING", 0.0)
        ok = (der >= 0.90) and (pur >= 0.90) and (con >= 0.99)
        mc_ok = mc_ok and ok
        print(f"    noise={nz:.2f}: DERIVED->CONFIRMED {der:.3f}  pure1/L2->WRONG-LAW {pur:.3f}  "
              f"const->NO-SCALING {con:.3f}  {'PASS' if ok else 'FAIL'}")
    print(f"    -> the frozen cuts separate the hypotheses under noise: {'PASS' if mc_ok else 'FAIL'}")
    out["smoke4b_mc_calibration"] = {"rates": mc["rates"], "pass": bool(mc_ok)}

    # [5] gate + runtime projection
    committed, why = prereg_committed()
    proj = project_runtime()
    print(f"\n[5] GATE: prereg_committed={committed} ({why})")
    print(f"    RUNTIME PROJECTION: {proj['projected_total_min']:.2f} min "
          f"(sec/step L=32={proj['sec_per_step_L32']:.2e}; {proj['seeds']} seeds; ladder {proj['ladder']})")
    out["smoke5_gate"] = {"committed": bool(committed), "why": why}
    out["runtime_projection"] = proj

    out["smoke_pass"] = bool(single_ok and loop_ok and synth_ok and mc_ok)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 98)
    print(f"SMOKE SUMMARY: single_size={single_ok} multi_loop={loop_ok} synthetic_adjudicator={synth_ok} "
          f"mc_calibration={mc_ok} => {'ALL PASS' if out['smoke_pass'] else 'FAIL'}  ({out['runtime_seconds']}s)")
    print(f"LAUNCH (after git-committing prereg + rig): python3 l1_stiffness_scaling.py --run --confirm-verdict")
    print("=" * 98)
    with open(os.path.join(here, "l1_stiffness_scaling_results_smoke.json"), "w") as f:
        json.dump(out, f, indent=2, default=lambda o: None if o is None else float(o))
    return out


# ============================================================================
# THE GATED VERDICT RUN
# ============================================================================
def run_verdict(confirm):
    here = os.path.dirname(os.path.abspath(__file__))
    committed, why = prereg_committed()
    if not committed:
        print(f"GATE CLOSED: {why}.  Commit {PREREG} and {RIG} clean BEFORE launch.", file=sys.stderr)
        sys.exit(2)
    if not confirm:
        print("Refusing to run the verdict without --confirm-verdict (frozen-runs discipline).", file=sys.stderr)
        sys.exit(2)

    t0 = time.time()
    print("=" * 98)
    print("L1 STIFFNESS-SCALING TEST [VERDICT] — does x_para(L) follow the DERIVED ln(L/2)/L^2 law?")
    print("=" * 98)
    bud = {"burn": N_MEAS_BURN, "samples": N_MEAS_SAMPLES}
    results = {"mode": "verdict", "ladder": L_LADDER, "seeds": SEEDS, "per_L": {}}

    Ls = []; x_mean = []; x_sem = []
    for L in L_LADDER:
        row = measure_xpara_at(L, SEEDS, bud, with_fss=True)
        results["per_L"][L] = row
        Ls.append(L); x_mean.append(row["x_para_mean"]); x_sem.append(row["x_para_sem"])
        print(f"  L={L:3d}  x_para={row['x_para_mean']:.5f}+/-{row['x_para_sem']:.5f} "
              f"(pred {row['x_para_pred']:.5f})  x_para_FSS={row.get('x_para_fss', float('nan')):.5f}  "
              f"B={row['x_para_mean']*L*L/_lnh(L):.4f}")

    adj = adjudicate(Ls, x_mean, x_sem)
    results["x_para_mean"] = x_mean; results["x_para_sem"] = x_sem
    # REPORTED (non-adjudicating) model comparison
    chi2_der, C_der = reduced_chi2(Ls, x_mean, x_sem, lambda L: _lnh(L) / (L * L), 1)
    chi2_pow, C_pow = reduced_chi2(Ls, x_mean, x_sem, lambda L: 1.0 / (L * L), 1)
    chi2_con, C_con = reduced_chi2(Ls, x_mean, x_sem, lambda L: 1.0, 1)
    results["model_comparison_reported"] = {
        "DERIVED_ln_over_L2": {"reduced_chi2": chi2_der, "amplitude_C": C_der, "C_anchor_ref": C_PARA},
        "PURE_1_over_L2": {"reduced_chi2": chi2_pow, "amplitude": C_pow},
        "CONST": {"reduced_chi2": chi2_con, "amplitude": C_con}}
    results["VERDICT"] = adj
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 98)
    print(f"PRIMARY TOKEN: {adj['PRIMARY_TOKEN']}")
    print(f"  p_fit={adj['p_fit']:+.3f} (DERIVED ref {P_DERIVED_REF})  s_B={adj['s_B']:+.3f}  "
          f"B_spread={adj['B_spread']:.3f}  scales={adj['scales']} form_ok={adj['form_ok']}")
    print(f"  reduced chi^2: DERIVED={chi2_der:.2f} (C={C_der:.3f} vs anchor {C_PARA})  "
          f"1/L^2={chi2_pow:.2f}  const={chi2_con:.2f}")
    print(f"  {adj['plain_language']}")
    print("=" * 98)
    with open(os.path.join(here, "l1_stiffness_scaling_results.json"), "w") as f:
        json.dump(results, f, indent=2, default=lambda o: None if o is None else float(o))
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + synthetic adjudicator (fast)")
    ap.add_argument("--run", action="store_true", help="the GATED verdict (prereg + rig committed BEFORE launch)")
    ap.add_argument("--confirm-verdict", action="store_true", help="required with --run (frozen-runs discipline)")
    args = ap.parse_args()
    if args.smoke:
        smoke()
    elif args.run:
        run_verdict(args.confirm_verdict)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
