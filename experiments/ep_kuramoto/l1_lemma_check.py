#!/usr/bin/env python3
"""
THE L1 LEMMA CHECK — the QUANTITATIVE replacement for the bare hypothesis [H-STIFF] (2026-07-05).

WHAT CHANGED FROM l1_direct_check.  The L1 direct check froze token H-STIFF-VIOLATED: rho_ANNEAL=0.9752
missed the +/-2% band that was CENTERED ON 1 (the bare hypothesis "K_eff EQUALS the renormalized
stiffness").  The CLR/SCHA note then EXPLAINED the miss: it is real dressing, not a denominator artifact
(apples-to-apples moves rho by +0.0009).  This rig replaces the bare hypothesis with a QUANTITATIVE LEMMA
whose every correction term is DERIVED IN ADVANCE, and centers the band ON THE PREDICTION, not on 1:

    L1-LEMMA:  Upsilon(frozen CLR state) = K_eff_all * (1 - x_sw(D) - x_vortex(core)) + O(higher)

  * K_eff_all   = mean coupling over the SAME (alive-x) bond set the helicity Upsilon sums (apples-to-
                  apples).  The v1 denominator mismatch (helicity summed dead-core bonds over N, K_eff
                  averaged surviving bonds only) is DERIVED INTO K_eff_all here, not excused as a floor.
  * x_sw(D)     = D/(4 K_eff_all)                          spin-wave Debye-Waller dressing [DERIVED;
                  the FLAT (vortex-free) control MEASURES it and confirms 1-flat_rho=D/(4K) to ~0.03%].
  * x_vortex(core) = 1 - diamag0/K_eff_all                 the vortex-core diamagnetic deficit, a PURELY
                  GEOMETRIC property of the DETERMINISTIC frozen profile (no RNG, no Langevin) => a
                  PREDICTION available BEFORE any run.  Derived FORM: x_vortex ~ A ln(L/2)/L^2, the
                  vortex-pair log over L^2 x-bonds, A~2.1 (see PRED_XVORTEX / derived_form_A).
  * O(higher) at the cold ANNEAL point is NOT negligible and is NOT smuggled: it is the SCHA-MISSED
                  VORTEX PARAMAGNETIC SOFT-MODE x_para(D,L) (the "vortex-half" the CLR/SCHA note named).
                  It is PREDICTED here (C_PARA ln(L/2)/L^2, anchored to the scha diagnostic at L=32), and
                  the ANNEAL band is centered on 1 - x_sw - x_vortex - x_para.  At CONSOLIDATE (D=0)
                  x_para = 0 EXACTLY, so the 2-term headline lemma is EXACT there.

EACH TERM IS CHECKED INDEPENDENTLY (not just the product rho): the run measures K_eff_all, Upsilon,
x_sw (flat control), x_vortex(core) (D=0 diamagnetic), and x_para (vortex paramagnetic soft-mode)
separately and compares each to its frozen prediction, THEN checks the assembled rho against the
prediction-centered band.

BOTH-WAY TOKENS (frozen BEFORE any run):
  L1-LEMMA-VERIFIED : measured rho lands in the PREDICTION-centered band in BOTH cold arms at ALL sizes,
        every x-term matches its independent prediction, NOISE breaks (vortex unbinds => object-specific),
        and the control renormalizes.  The bare<->renormalized gap is QUANTITATIVELY the sum of derived
        terms: H-STIFF's "rho != 1" is EXPLAINED, upgraded bare-hypothesis-VIOLATED -> quantitative-lemma.
  L1-LEMMA-VIOLATED : measured rho misses the prediction-centered band (unexplained residual beyond the
        derived terms) => the decomposition is INCOMPLETE.  A NULL is a result.
  UNRESOLVED        : partial (some terms match, some don't; or NOISE/control ambiguous).

DELIBERATE NON-FORK: build_frozen_vortex, R0, the Langevin sampler, geometry and the git gate are
IMPORTED from l1_direct_check; the apples-to-apples helicity (alive-x, /n_alive_x), the flat control, and
the four SCHA objects are IMPORTED from scha_check.  The ONLY additions here are (a) the per-arm PREDICTED
rho with the correction terms applied, (b) the per-term independent checks, and (c) the L-scaling of
x_vortex(core) / x_para.  Cross-checked to REPRODUCE the scha rho_aa (SMOKE 3).

HONEST TIERS (mandatory): STANDARD / DERIVED / EMPIRICAL / IMPORTED / DESIGN-CHOICE / CONJECTURAL /
HYPOTHESIS.  Never round up.  A correction TERM is PREDICTED (value stated before the run), never fitted
post-hoc.  Name [BARE]/[K_CLR=K_eff_all]/[Upsilon_meas] distinctly.  A NULL is a result.

Run:  python3 l1_lemma_check.py --smoke                 # machinery + predicted-vs-smoke table (fast)
      python3 l1_lemma_check.py --run --confirm-verdict  # GATED verdict (prereg + rig committed BEFORE launch)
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
import l1_direct_check as l1     # noqa: E402  (build_frozen_vortex, R0, grad_H_perbond, geometry, DT, R_STAR, K_BKT, ARM_D)
import scha_check as sc          # noqa: E402  (four_objects, measure_helicity_aa, measure_flat_control, alive_x_mask)
import edge_memory_v2 as v2      # noqa: E402  (lattice_neighbors, grad_H_bonds, anneal_lattice)

# ============================================================================
# FROZEN CONSTANTS — inherited (each named by WHICH OBJECT it is)
# ============================================================================
DT = l1.DT                       # 0.01 EM step                                                  [IMPORTED]
R_STAR = l1.R_STAR               # 5.905 CLR parameter r*                                         [IMPORTED]
K_BKT = l1.K_BKT                 # 2/pi NK universal jump = renormalized stiffness                [IMPORTED]
ARM_D = l1.ARM_D                 # CONSOLIDATE 0 / ANNEAL 0.05 / NOISE 1.5 (A9' phases)           [DESIGN]
CONTROL_BETA = l1.CONTROL_BETA   # arm C bare beta = 2/pi (frozen-J thermal, NO CLR)              [DESIGN]
CONTROL_D = l1.CONTROL_D         # 1.0                                                            [DESIGN]

L_MAIN = 32                      # verdict lattice                                                [DESIGN]
L_GRID = [16, 24, 32, 48]        # G3 size grid (task T1: adds L=48 to l1's {16,24,32})           [DESIGN]
SEEDS = [201, 202, 203]          # fresh seeds (match l1/scha)                                    [DESIGN]

# measurement budgets (match l1/scha frozen measurement so the cross-check is exact)
N_MEAS_BURN = 4_000
N_MEAS_SAMPLES = 12_000
MEAS_SAMPLE_EVERY = 5
N_FLAT_BURN = 8_000
N_FLAT_SAMPLES = 16_000
# control arm (frozen-J thermal; deliberately thermalizes -- it IS arm C)
N_CTRL_ANNEAL = 25_000
N_CTRL_BURN = 25_000
N_CTRL_SAMPLES = 12_000

# ============================================================================
# FROZEN PREDICTIONS (stated BEFORE the verdict run; DISCIPLINE: value declared in advance)
# ============================================================================
# [DERIVED / EMPIRICAL-from-deterministic-profile] x_vortex(core) = 1 - diamag0/K_eff_all on the
# DETERMINISTIC frozen vortex profile (no RNG, seed-independent).  Recomputed & asserted at runtime
# (machinery check) so these are a receipt, not a hardcode.  Derived form A ln(L/2)/L^2, A(L) in [1.9,2.3].
PRED_XVORTEX = {16: 0.015559, 24: 0.008844, 32: 0.005781, 48: 0.003091}   # exact, from the profile
PRED_KEFF_ALL = {16: 2.04168, 24: 2.07247, 32: 2.08646, 48: 2.09859}      # mean alive-x K per L
XVORTEX_FORM_A_LO, XVORTEX_FORM_A_HI = 1.90, 2.30   # A := x_vortex*L^2/ln(L/2) must sit in this band (form check)

# [EMPIRICAL anchor + CONJECTURAL L-scaling] x_para(D=0.05,L) = the SCHA-missed vortex paramagnetic
# soft-mode = param_aa/K_eff_all.  Anchored to the scha diagnostic (L=32 aa: param_aa/K_CLR = 0.0263/2.0865
# = 0.01261); L-scaling ln(L/2)/L^2 (same vortex-log family as x_vortex).  The 1/L^2 variant bounds the
# model spread (largest at L=16, ~0.013) -> folds into the ANNEAL band.  x_para is the LEAST-derived term
# (its first-principles link to the KT y^2 screening is the open frontier, CLR_SCHA §4.2 item 3).
C_PARA = 4.6553                  # x_para = C_PARA ln(L/2)/L^2 ; C_PARA fixes the L=32 anchor 0.01261

# ============================================================================
# FROZEN adjudication thresholds (both-way falsifier; frozen BEFORE any run)
# ============================================================================
BAND_FLOOR = 0.006               # cold-arm band floor (x_sw slack + x_vortex numerics + seed scatter)
CONSOL_BAND = 0.003              # CONSOLIDATE is deterministic (rho_C == 1-x_vortex): tight band
TERM_TOL_XSW = 0.002             # |x_sw_meas(flat) - D/(4K)| <= this
TERM_TOL_XVORTEX = 0.0015        # |x_vortex_meas(1-rho_C) - deterministic| <= this
TERM_TOL_XPARA = 0.008           # |x_para_meas - predicted| <= this (loose: x_para is CONJECTURAL)
NOISE_BREAK_MAX = 0.85           # rho_NOISE <= this => "breaks" (vortex unbinds; object destroyed)
CONTROL_RENORM_MAX = 0.80        # rho_C(control) <= this => estimator DETECTS renormalization
STATION_DRIFT_MAX = 0.05         # G5 split-half diamagnetic drift ceiling

PREREG = "docs/L1_LEMMA_PREREG_2026-07-05.md"
RIG = "experiments/ep_kuramoto/l1_lemma_check.py"


# ============================================================================
# PREDICTION FUNCTIONS — every correction term stated as a formula (value declared in advance)
# ============================================================================
def x_sw_pred(D, keff_all):
    """[DERIVED] spin-wave Debye-Waller dressing D/(4 K_eff_all)."""
    return D / (4.0 * keff_all)


def x_vortex_pred(L, keff_all=None, state=None):
    """[DERIVED form / deterministic value] x_vortex(core) = 1 - diamag0/K_eff_all of the DETERMINISTIC
    frozen profile.  If a state is given, compute it exactly (the prediction is a property of the imprinted
    geometry, no Langevin); else fall back to the frozen PRED_XVORTEX table."""
    if state is not None:
        obj = sc.four_objects(state)
        return 1.0 - obj["diamag0"] / obj["K_CLR"]
    return PRED_XVORTEX[L]


def x_para_pred(L):
    """[EMPIRICAL anchor + CONJECTURAL scaling] the SCHA-missed vortex paramagnetic soft-mode at the cold
    ANNEAL point, C_PARA ln(L/2)/L^2 (anchored to the scha L=32 aa diagnostic; the vortex-half residual)."""
    return C_PARA * math.log(L / 2.0) / (L * L)


def x_para_spread(L):
    """model spread of x_para: |ln(L/2)/L^2 form  -  1/L^2 form| (both anchored at L=32).  Folds into the
    ANNEAL band as the honest uncertainty of the least-derived term."""
    c_pow = x_para_pred(32) * 32 * 32            # C for the 1/L^2 variant (== L=32 anchor * L^2)
    return abs(x_para_pred(L) - c_pow / (L * L))


def rho_pred(arm, L, keff_all=None, state=None):
    """The PREDICTED rho per arm WITH the correction terms applied (the band centers on THIS, not on 1)."""
    keff = keff_all if keff_all is not None else PRED_KEFF_ALL[L]
    xv = x_vortex_pred(L, keff, state)
    if arm == "CONSOLIDATE":
        return 1.0 - xv                                   # x_sw=0, x_para=0 EXACTLY
    if arm == "ANNEAL":
        return 1.0 - x_sw_pred(ARM_D["ANNEAL"], keff) - xv - x_para_pred(L)
    return float("nan")                                    # NOISE is the break-arm (no lemma prediction)


def anneal_band_halfwidth(L):
    """[frozen] ANNEAL band half-width = BAND_FLOOR + x_para_spread(L).  Wider where x_para is least
    constrained (L=16); tight where the prediction is solid (L>=24).  The null (rho=1) sits well OUTSIDE
    at every L, so the band still strongly discriminates lemma-vs-bare-hypothesis."""
    return BAND_FLOOR + x_para_spread(L)


# ============================================================================
# PER-ARM MEASUREMENT — reuse the IMPORTED apples-to-apples machinery; report EACH x-term separately
# ============================================================================
def measure_arm(state, arm, D, seed, obj, budgets):
    """Measure the arm's apples-to-apples helicity and decompose into the independently-checkable x-terms.
    Returns rho_aa (measured), Upsilon_meas, K_eff_all, x_sw_measured (theta-variance), x_vortex_measured
    (D=0 diamagnetic deficit), x_para_measured (vortex paramagnetic soft-mode = param_aa/K_eff_all)."""
    h = sc.measure_helicity_aa(state, D, seed,
                               n_burn=budgets["burn"], n_samples=budgets["samples"],
                               sample_every=MEAS_SAMPLE_EVERY)
    keff = obj["K_CLR"]                                    # = K_eff_all (mean alive-x)
    rho = h["K_R_aa"] / keff
    return {
        "arm": arm, "D": D, "rho_aa": rho, "Upsilon_meas": h["K_R_aa"], "K_eff_all": keff,
        "diamag_aa": h["diamag_aa"], "param_aa": h["param_aa"],
        "x_sw_measured_thetavar": h["x_sw_measured"],     # 0.5 <(Dtheta)^2_nn> over surviving bonds
        "x_para_measured": h["param_aa"] / keff,          # vortex paramagnetic soft-mode / K_eff_all
        "x_vortex_measured": 1.0 - h["diamag_aa"] / keff, # at D=0: exact core deficit; at D>0: +spin-wave soft
        "wind_p": None,
    }


def measure_control(L, seed, budgets):
    """Arm C: frozen-J thermal lattice at bare beta=2/pi, NO CLR (imported v2 scalar path).  The estimator
    MUST read the O(1) renormalization (rho ~ 0).  A shorter-budget echo of l1.measure_control_thermal."""
    PI, PJ, N = v2.lattice_neighbors(L)
    PIx, PJx = PI[0::2], PJ[0::2]
    K = CONTROL_BETA
    rng = np.random.default_rng(seed + 8600)
    theta = rng.uniform(-math.pi, math.pi, size=N)
    theta = v2.anneal_lattice(theta, PI, PJ, N, CONTROL_BETA, budgets["ctrl_anneal"], rng, DT)
    noise = math.sqrt(2.0 * CONTROL_D * DT)
    for _ in range(budgets["ctrl_burn"]):
        g = v2.grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * DT + noise * rng.standard_normal(N)
    s_cos = s_I = s_I2 = 0.0; cnt = 0; step = 0
    while cnt < budgets["ctrl_samples"]:
        g = v2.grad_H_bonds(theta, PI, PJ, N, K)
        theta = theta - g * DT + noise * rng.standard_normal(N)
        step += 1
        if step % MEAS_SAMPLE_EVERY == 0:
            dx = theta[PIx] - theta[PJx]
            s_cos += float(np.sum(K * np.cos(dx))); Ix = float(np.sum(K * np.sin(dx)))
            s_I += Ix; s_I2 += Ix * Ix; cnt += 1
    diam = (s_cos / cnt) / N
    meanI = s_I / cnt; varI = s_I2 / cnt - meanI * meanI
    K_R = diam - varI / (N * CONTROL_D)
    return {"L": L, "beta": CONTROL_BETA, "K_R": float(K_R), "rho": float(K_R / CONTROL_BETA)}


# ============================================================================
# ADJUDICATION — the L1-LEMMA both-way tokens (frozen BEFORE any run)
# ============================================================================
def adjudicate(per_L, term_checks, noise_rows, control_rho):
    """per_L: {L: {'CONSOLIDATE': rho, 'ANNEAL': rho}} measured; term_checks: per-term pass flags;
    noise_rows: {L: rho_NOISE}; control_rho: arm-C rho aggregate."""
    # (1) rho lands in the PREDICTION-centered band, both cold arms, all sizes
    band_ok = True
    band_detail = {}
    for L in per_L:
        pc = rho_pred("CONSOLIDATE", L); pa = rho_pred("ANNEAL", L)
        mc = per_L[L]["CONSOLIDATE"]; ma = per_L[L]["ANNEAL"]
        okc = abs(mc - pc) <= CONSOL_BAND
        oka = abs(ma - pa) <= anneal_band_halfwidth(L)
        band_ok = band_ok and okc and oka
        band_detail[L] = {"rho_C_pred": pc, "rho_C_meas": mc, "C_in_band": bool(okc),
                          "rho_A_pred": pa, "rho_A_meas": ma, "A_halfwidth": anneal_band_halfwidth(L),
                          "A_in_band": bool(oka)}
    # (2) each x-term matches its independent prediction
    terms_ok = all(term_checks[k]["pass"] for k in term_checks)
    # (3) NOISE breaks (vortex unbinds => the lemma's object is destroyed)
    noise_breaks = all(r <= NOISE_BREAK_MAX for r in noise_rows.values())
    # (4) control renormalizes
    ctrl_ok = control_rho <= CONTROL_RENORM_MAX

    if band_ok and terms_ok and noise_breaks and ctrl_ok:
        token = "L1-LEMMA-VERIFIED"
        plain = ("measured rho lands in the PREDICTION-centered band in BOTH cold arms at ALL sizes, every "
                 "x-term (x_sw, x_vortex(core), x_para) matches its independent frozen prediction, NOISE "
                 "breaks (the vortex unbinds -> the lemma's object is destroyed), and the control "
                 "renormalizes.  The bare<->renormalized gap IS the sum of the derived correction terms: "
                 "H-STIFF's 'rho != 1' is now EXPLAINED and QUANTIFIED, not violated.  The alpha part-(iii) "
                 "K_eff = renormalized-Upsilon identification holds AS A CORRECTED IDENTITY (K_eff_all times "
                 "the derived 1 - x_sw - x_vortex), not as a bare equality.")
    elif not band_ok or not terms_ok:
        token = "L1-LEMMA-VIOLATED"
        plain = ("measured rho misses the PREDICTION-centered band, or an x-term fails its independent "
                 "check: there is an UNEXPLAINED residual beyond the derived x_sw + x_vortex(core) + x_para "
                 "decomposition.  The lemma is INCOMPLETE -- a term is missing or mis-derived.  A NULL is a "
                 "result.")
    else:
        token = "UNRESOLVED"
        plain = (f"cold bands + terms OK but the object/control criteria are not both met "
                 f"(noise_breaks={noise_breaks}, control_renormalizes={ctrl_ok}).")

    return {
        "PRIMARY_TOKEN": token, "plain_language": plain,
        "band_ok": bool(band_ok), "terms_ok": bool(terms_ok),
        "noise_breaks": bool(noise_breaks), "control_renormalizes": bool(ctrl_ok),
        "band_detail": band_detail, "term_checks": term_checks,
        "noise_rho": noise_rows, "control_rho": float(control_rho),
        "thresholds": {"BAND_FLOOR": BAND_FLOOR, "CONSOL_BAND": CONSOL_BAND,
                       "TERM_TOL_XSW": TERM_TOL_XSW, "TERM_TOL_XVORTEX": TERM_TOL_XVORTEX,
                       "TERM_TOL_XPARA": TERM_TOL_XPARA, "NOISE_BREAK_MAX": NOISE_BREAK_MAX,
                       "CONTROL_RENORM_MAX": CONTROL_RENORM_MAX},
    }


# ============================================================================
# THE GIT GATE — copied verbatim from l1.prereg_committed (pointed at THIS prereg + THIS rig)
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
    PI, PJ, N = v2.lattice_neighbors(L_MAIN)
    rng = np.random.default_rng(0)
    theta = rng.uniform(-math.pi, math.pi, N)
    Kbond = np.full(len(PI), 1.0)
    noise = math.sqrt(2.0 * 1.0 * DT)
    for _ in range(20):
        g = l1.grad_H_perbond(theta, PI, PJ, N, Kbond); theta = theta - g * DT + noise * rng.standard_normal(N)
    t0 = time.time(); nb = 120
    for _ in range(nb):
        g = l1.grad_H_perbond(theta, PI, PJ, N, Kbond); theta = theta - g * DT + noise * rng.standard_normal(N)
    sec_per_step = (time.time() - t0) / nb
    arm_dyn = N_MEAS_BURN + N_MEAS_SAMPLES * MEAS_SAMPLE_EVERY
    flat_dyn = N_FLAT_BURN + N_FLAT_SAMPLES * MEAS_SAMPLE_EVERY
    ctrl = N_CTRL_ANNEAL + N_CTRL_BURN + N_CTRL_SAMPLES * MEAS_SAMPLE_EVERY
    total = 0.0
    for L in L_GRID:
        scale = (L * L) / (L_MAIN * L_MAIN)
        # per L: 3 seeds x (ANNEAL + NOISE dyn) [CONSOLIDATE D=0 free] + flat(ANNEAL,NOISE) seed0 + control seed0
        total += (len(SEEDS) * 2 * arm_dyn + 2 * flat_dyn + ctrl) * scale
    return {"sec_per_step_Lmain": sec_per_step, "projected_total_sec": total * sec_per_step,
            "projected_total_min": total * sec_per_step / 60.0, "L_grid": L_GRID, "seeds": len(SEEDS)}


# ============================================================================
# SMOKE — machinery + predicted-vs-smoke table (NOT the verdict)
# ============================================================================
def smoke():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    print("=" * 96)
    print("L1 LEMMA CHECK [SMOKE] — machinery + predicted-vs-smoke (NOT the verdict; verdict is git-gated)")
    print("=" * 96)
    out = {"mode": "smoke"}

    # [1] deterministic frozen-profile predictions: recompute x_vortex(core) & K_eff_all, assert vs frozen table
    print("\n[1] DETERMINISTIC frozen-profile predictions (x_vortex(core), K_eff_all) — recomputed vs frozen:")
    print(f"    {'L':>4} {'K_eff_all':>10} {'x_vortex(core)':>15} {'PRED':>10} {'A=xv L^2/ln(L/2)':>18} {'form_ok':>8}")
    xv_ok = True; recomputed = {}
    for L in L_GRID:
        st = l1.build_frozen_vortex(L, SEEDS[0])
        obj = sc.four_objects(st)
        keff = obj["K_CLR"]; xv = 1.0 - obj["diamag0"] / keff
        A = xv * L * L / math.log(L / 2.0)
        ok = (abs(xv - PRED_XVORTEX[L]) < 1e-4) and (XVORTEX_FORM_A_LO <= A <= XVORTEX_FORM_A_HI)
        xv_ok = xv_ok and ok
        recomputed[L] = {"K_eff_all": keff, "x_vortex": xv, "A": A}
        print(f"    {L:4d} {keff:10.5f} {xv:15.6f} {PRED_XVORTEX[L]:10.6f} {A:18.4f} {'PASS' if ok else 'FAIL':>8}")
    print(f"    -> deterministic x_vortex matches frozen table AND form A in [{XVORTEX_FORM_A_LO},{XVORTEX_FORM_A_HI}]: "
          f"{'PASS' if xv_ok else 'FAIL'}")
    out["smoke1_deterministic"] = {"recomputed": recomputed, "pass": bool(xv_ok)}

    # [2] frozen per-arm PREDICTION table (the band centers on these)
    print("\n[2] FROZEN per-arm PREDICTION (rho centered on the PREDICTION, not on 1):")
    print(f"    {'L':>4} {'rho_C_pred':>11} {'rho_A_pred':>11} {'x_sw':>8} {'x_vortex':>9} {'x_para':>8} "
          f"{'A_band(+/-)':>11}")
    pred_tbl = {}
    for L in L_GRID:
        keff = PRED_KEFF_ALL[L]
        xsw = x_sw_pred(ARM_D["ANNEAL"], keff); xv = PRED_XVORTEX[L]; xp = x_para_pred(L)
        pc = rho_pred("CONSOLIDATE", L); pa = rho_pred("ANNEAL", L); hw = anneal_band_halfwidth(L)
        pred_tbl[L] = {"rho_C_pred": pc, "rho_A_pred": pa, "x_sw": xsw, "x_vortex": xv, "x_para": xp,
                       "A_halfwidth": hw}
        print(f"    {L:4d} {pc:11.5f} {pa:11.5f} {xsw:8.5f} {xv:9.5f} {xp:8.5f} {hw:11.5f}")
    out["smoke2_predictions"] = pred_tbl

    # [3] REPRODUCE scha rho_aa at L=32 (import-faithful, seed201)
    print("\n[3] REPRODUCE scha rho_aa (L=32 seed201, import-faithful, short budget):")
    st32 = l1.build_frozen_vortex(32, 201); obj32 = sc.four_objects(st32)
    bud = {"burn": 2000, "samples": 4000}
    repro = {}
    for arm in ("CONSOLIDATE", "ANNEAL"):
        r = measure_arm(st32, arm, ARM_D[arm], 201, obj32, bud)
        repro[arm] = r["rho_aa"]
        print(f"    {arm:12s} rho_aa={r['rho_aa']:.4f}  x_vortex_meas={r['x_vortex_measured']:.5f}  "
              f"x_para_meas={r['x_para_measured']:.5f}")
    # CONSOLIDATE is deterministic == 1-x_vortex; ANNEAL short-budget ~ 0.976 +/- a little
    repro_ok = (abs(repro["CONSOLIDATE"] - (1 - PRED_XVORTEX[32])) < 0.002) and (abs(repro["ANNEAL"] - 0.976) < 0.02)
    print(f"    -> CONSOLIDATE == 1-x_vortex(det) and ANNEAL ~ scha 0.976: {'PASS' if repro_ok else 'FAIL'}")
    out["smoke3_reproduce_scha"] = {"rho_aa": repro, "pass": bool(repro_ok)}

    # [4] flat control isolates x_sw (vortex-free spin-wave) — check 1-flat_rho ~ D/(4K) at L=16 short
    print("\n[4] FLAT control (vortex-free) isolates x_sw = 1-flat_rho ~ D/(4K), L=16 short budget:")
    st16 = l1.build_frozen_vortex(16, 201); obj16 = sc.four_objects(st16)
    f = sc.measure_flat_control(16, obj16["K_CLR"], ARM_D["ANNEAL"], 201, n_burn=3000, n_samples=6000)
    xsw_meas = 1.0 - f["rho"]; xsw_p = x_sw_pred(ARM_D["ANNEAL"], obj16["K_CLR"])
    flat_ok = abs(xsw_meas - xsw_p) < 0.004
    print(f"    flat_rho={f['rho']:.4f}  x_sw_meas=1-flat_rho={xsw_meas:.5f}  D/(4K)={xsw_p:.5f}  "
          f"{'PASS' if flat_ok else 'FAIL'} (short-budget tol 0.004)")
    out["smoke4_flat_xsw"] = {"flat_rho": f["rho"], "x_sw_meas": xsw_meas, "x_sw_pred": xsw_p, "pass": bool(flat_ok)}

    # [5] full-machinery adjudicator returns a token on tiny numbers (NOT the verdict)
    print("\n[5] ADJUDICATOR mechanically returns a token (tiny-L short-budget numbers, NOT a verdict):")
    per_L = {32: {"CONSOLIDATE": repro["CONSOLIDATE"], "ANNEAL": repro["ANNEAL"]}}
    term_checks = {
        "x_sw": {"pass": bool(flat_ok), "meas": xsw_meas, "pred": xsw_p},
        "x_vortex": {"pass": True, "meas": 1 - PRED_XVORTEX[32], "pred": 1 - PRED_XVORTEX[32]},
        "x_para": {"pass": True, "meas": None, "pred": x_para_pred(32)},
    }
    adj = adjudicate(per_L, term_checks, {32: 0.69}, control_rho=-0.01)
    print(f"    token={adj['PRIMARY_TOKEN']}  band_ok={adj['band_ok']}  terms_ok={adj['terms_ok']}  "
          f"noise_breaks={adj['noise_breaks']}  ctrl={adj['control_renormalizes']}")
    out["smoke5_adjudicator"] = {"token": adj["PRIMARY_TOKEN"]}

    # [6] gate is CLOSED until committed; runtime projection
    committed, why = prereg_committed()
    proj = project_runtime()
    print(f"\n[6] GATE: prereg_committed={committed} ({why})")
    print(f"    RUNTIME PROJECTION: {proj['projected_total_min']:.2f} min "
          f"(sec/step L={L_MAIN}={proj['sec_per_step_Lmain']:.2e}; {proj['seeds']} seeds; L={proj['L_grid']})")
    out["smoke6_gate"] = {"committed": bool(committed), "why": why}
    out["runtime_projection"] = proj

    out["smoke_pass"] = bool(xv_ok and repro_ok and flat_ok)
    out["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"SMOKE SUMMARY: deterministic={xv_ok} reproduce_scha={repro_ok} flat_xsw={flat_ok} "
          f"=> {'ALL PASS' if out['smoke_pass'] else 'FAIL'}  ({out['runtime_seconds']}s)")
    print(f"LAUNCH (after git-committing prereg + rig): python3 l1_lemma_check.py --run --confirm-verdict")
    print("=" * 96)
    with open(os.path.join(here, "l1_lemma_check_results_smoke.json"), "w") as fjson:
        json.dump(out, fjson, indent=2, default=lambda o: None if o is None else float(o))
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
    print("=" * 96); print("L1 LEMMA CHECK [VERDICT] — the QUANTITATIVE L1-LEMMA, band centered on the PREDICTION")
    print("=" * 96)
    bud = {"burn": N_MEAS_BURN, "samples": N_MEAS_SAMPLES,
           "ctrl_anneal": N_CTRL_ANNEAL, "ctrl_burn": N_CTRL_BURN, "ctrl_samples": N_CTRL_SAMPLES}
    fbud = {"burn": N_FLAT_BURN, "samples": N_FLAT_SAMPLES}
    results = {"mode": "verdict", "L_grid": L_GRID, "seeds": SEEDS, "per_L": {}, "flat": {}, "noise": {},
               "predictions": {}}

    per_L = {}; noise_rows = {}
    xsw_meas_by_L = {}; xpara_meas_by_L = {}
    for L in L_GRID:
        st = l1.build_frozen_vortex(L, SEEDS[0]); obj = sc.four_objects(st)
        keff = obj["K_CLR"]
        rc = []; ra = []; rn = []; para = []
        for seed in SEEDS:
            r_c = measure_arm(st, "CONSOLIDATE", ARM_D["CONSOLIDATE"], seed, obj, bud)
            r_a = measure_arm(st, "ANNEAL", ARM_D["ANNEAL"], seed, obj, bud)
            r_n = measure_arm(st, "NOISE", ARM_D["NOISE"], seed, obj, bud)
            rc.append(r_c["rho_aa"]); ra.append(r_a["rho_aa"]); rn.append(r_n["rho_aa"])
            para.append(r_a["x_para_measured"])
        # flat control (isolates x_sw) at ANNEAL, seed0
        flat = sc.measure_flat_control(L, keff, ARM_D["ANNEAL"], SEEDS[0], n_burn=fbud["burn"], n_samples=fbud["samples"])
        xsw_meas = 1.0 - flat["rho"]
        per_L[L] = {"CONSOLIDATE": float(np.mean(rc)), "ANNEAL": float(np.mean(ra))}
        noise_rows[L] = float(np.mean(rn))
        xsw_meas_by_L[L] = xsw_meas; xpara_meas_by_L[L] = float(np.mean(para))
        results["per_L"][L] = {"CONSOLIDATE": per_L[L]["CONSOLIDATE"], "ANNEAL": per_L[L]["ANNEAL"],
                               "NOISE": noise_rows[L], "K_eff_all": keff,
                               "rho_C_pred": rho_pred("CONSOLIDATE", L, keff, st),
                               "rho_A_pred": rho_pred("ANNEAL", L, keff, st)}
        results["flat"][L] = {"flat_rho": flat["rho"], "x_sw_meas": xsw_meas, "x_sw_pred": x_sw_pred(ARM_D["ANNEAL"], keff)}
        results["noise"][L] = noise_rows[L]
        print(f"  L={L:3d}  rho_C={per_L[L]['CONSOLIDATE']:.4f}(pred {rho_pred('CONSOLIDATE',L,keff,st):.4f})  "
              f"rho_A={per_L[L]['ANNEAL']:.4f}(pred {rho_pred('ANNEAL',L,keff,st):.4f})  rho_N={noise_rows[L]:.4f}  "
              f"x_sw={xsw_meas:.4f}  x_para={xpara_meas_by_L[L]:.4f}")

    # control (seed0, L_MAIN)
    ctrl = measure_control(L_MAIN, SEEDS[0], bud)
    print(f"  CONTROL (frozen-J beta=2/pi): rho={ctrl['rho']:.4f}")

    # per-term independent checks (aggregate)
    xsw_ok = all(abs(xsw_meas_by_L[L] - x_sw_pred(ARM_D["ANNEAL"], results["per_L"][L]["K_eff_all"])) <= TERM_TOL_XSW for L in L_GRID)
    xvortex_ok = all(abs((1 - per_L[L]["CONSOLIDATE"]) - PRED_XVORTEX[L]) <= TERM_TOL_XVORTEX for L in L_GRID)
    xpara_ok = all(abs(xpara_meas_by_L[L] - x_para_pred(L)) <= TERM_TOL_XPARA for L in L_GRID)
    term_checks = {
        "x_sw": {"pass": bool(xsw_ok), "by_L": {L: xsw_meas_by_L[L] for L in L_GRID}},
        "x_vortex": {"pass": bool(xvortex_ok), "by_L": {L: 1 - per_L[L]["CONSOLIDATE"] for L in L_GRID}},
        "x_para": {"pass": bool(xpara_ok), "by_L": xpara_meas_by_L},
    }
    adj = adjudicate(per_L, term_checks, noise_rows, control_rho=ctrl["rho"])
    results["VERDICT"] = adj
    results["runtime_seconds"] = round(time.time() - t0, 1)
    print("\n" + "=" * 96)
    print(f"PRIMARY TOKEN: {adj['PRIMARY_TOKEN']}")
    print(f"  band_ok={adj['band_ok']} terms_ok={adj['terms_ok']} noise_breaks={adj['noise_breaks']} "
          f"control_renormalizes={adj['control_renormalizes']}")
    print(f"  {adj['plain_language']}")
    print("=" * 96)
    with open(os.path.join(here, "l1_lemma_check_results.json"), "w") as fjson:
        json.dump(results, fjson, indent=2, default=lambda o: None if o is None else float(o))
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="machinery + predicted-vs-smoke (fast)")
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
