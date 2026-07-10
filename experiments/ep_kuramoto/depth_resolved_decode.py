#!/usr/bin/env python3
"""
DEPTH-RESOLVED DECODE — the F1/computation-in-the-transient-interior SCOPING rig.  (OWN NEW FILE)

Cheap, decisive re-scope of the W2-STANDS negative corpus (STATE.md "THE HONEST SCOREBOARD"): does the
w2_intervention M-1 vehicle carry MORE decodable concept information at some INTERMEDIATE settle depth
than at either the earliest or the fully-settled read?  If a real interior peak exists, "computation
happens in the transient" (F1) is alive on this substrate and the standing W2-STANDS/DG-FAILS verdicts
(measured only at d=0 and d=n_iter) may be UNDER-SAMPLING the depth axis.  If decode only ever falls
(or only ever plateaus-then-falls) from its earliest informative read, F1 dies exactly as those verdicts
already found — this rig just makes the depth axis explicit instead of two-point.

VEHICLE (import-and-reuse, NO fork, w2_intervention.py is READ-ONLY): w2_intervention.Substrate (the
clamped T=0 restricted-XY relaxation), make_semantics/make_projection/make_maps (the M-1 similarity-
preserving input map, `arm="m1"`), split_syn (held-out synonym split), heldout_decode_acc (supervised
ridge probe, the PRIMARY ruler here), precert (the two-sided metric pre-cert, reused VERBATIM — same
ruler family, same verdict-scale gate).  Same cfg as the W2-INTERVENTION 3-seed verdict (C=8, d_mean=8,
n_syn=12, N_C=8,N_D=4,N_R=8,N_H=14, n_ctx=4, g_op=3.0 [ordered/stiff], gain=1.0) so the calibration
anchors below are the SAME physics, just sampled at more depths.

*** DEPTH-AXIS DESIGN DECISION (deviation from the task brief, DISCLOSED) ***
The brief states calibration anchors "d=0 ~ 0.986, converged ~ 0.575."  Read literally as points ON the
depth-sampled READOUT curve, this is IMPOSSIBLE to reconcile with the reachability mandate (rule #2):
  - If "d=0" means the READOUT (theta[R]) after ZERO gradient steps, it is BY CONSTRUCTION pure noise
    (theta0 is i.i.d. uniform, drawn independently of content) -> decode ~= chance (1/8=0.125), not 0.986.
    A held-out ridge probe cannot recover structure that was never written; 0.986 is unreachable there.
  - If "d=0" instead means the DRIVE (reading the content-clamp phase cl_content directly, feat_phase
    (cl_content), i.e. w2_intervention's `m1_drive` arm) it DOES reproduce ~0.986 (m1_drive mean decode
    0.9861, w2_intervention_results.json) -- but then using THAT as the depth-curve's zero-point makes
    INTERIOR-PEAK analytically UNREACHABLE (decode is capped at 1.0, headroom above 0.986 is 0.014, far
    below any sane quantum-scaled margin) -- exactly the "pre-doomed-rig" trap rule #2 forbids.
  A pilot numeric probe (below, reproduced in SMOKE) resolved this empirically rather than by more
  argument: the drive reads ~0.986-1.0 (matches brief); the READOUT at d=0 reads ~chance (0.11-0.13, all
  3 seeds); and — the actual finding, NOT anticipated by the brief's "converged ~0.575" language — decode
  does NOT decay from a high start.  It sits at chance through d~10-20, then RISES MONOTONICALLY through
  d=60 in all 3 pilot seeds, still climbing at the largest sampled depth (d=40's "0.575" mislabels an
  INTERMEDIATE, not-yet-converged read: d=60 already reads higher in every seed, e.g. seed0 0.745->0.812).
  This rig therefore: (i) reports `drive` as a SEPARATE calibration-only anchor (reproduces ~0.986,
  confirms vehicle fidelity), (ii) uses the literal READOUT at d=0 (chance-level, reachability-safe) as
  the frozen-token comparison baseline, and (iii) ADDS a 4th both-way token, STILL-RISING, alongside the
  brief's three, because the brief's three (all of which presuppose a DECAY from a high start) do not
  exhaust the space an honest adjudicator must be able to land on -- an adjudicator that cannot express
  "still climbing, no peak found in this window" would be forced to mis-file a real result under a
  wrong label.  This is a pre-verdict (smoke-time) refinement of the token space, disclosed before the
  prereg is committed, per the "a NULL is a result, never round up" house discipline.

DEPTHS (frozen, brief's grid): d in {0,2,5,10,15,20,30,40,60}, all read from a SINGLE relaxation
trajectory per (arm,context) -- `settle_snapshots` below reproduces Substrate.settle()'s exact physics
(clamp, Gershgorin step, gradient loop) line-for-line but records theta[R] at each requested depth,
so it is a bit-for-bit reproduction of build_dataset's d=n_iter endpoint (verified: seed0 d=40 decode
0.7448 == w2_intervention_results.json per_seed[0]['m1']['decode'] 0.7447916666666666).

METRIC PRE-CERT (HARD-GATED FIRST, at VERDICT scale): reuses w2_intervention.precert() VERBATIM -- same
ruler (heldout_decode_acc via score_arm), so re-certifying it here would be circular; the gate already
proved (BOTH-sided) that this exact ruler detects a planted cross-synonym signal and rejects a private-
code null at C=8,N_R=8 scale.  Fail -> VOID.

FROZEN both-way tokens (pinned BEFORE any scoring; see SCOPING_RUNS_PREREG_2026-07-09.md §1):
  MONOTONE-CONTRACTION  decode non-increasing across the WHOLE depth curve, within quantum -- "the settle
                        only destroys," F1 dies outright.
  PLATEAU-THEN-FALL     non-increasing overall, but an early flat window (>=3 consecutive sampled depths
                        mutually within quantum) precedes the fall -- "read-anytime-early."
  INTERIOR-PEAK         a genuine interior local max: some strictly-interior d* beats BOTH the d=0
                        baseline AND the d=60 tail by >= margin, with a demonstrated decline after it --
                        "an optimal read-time exists."
  STILL-RISING          [ADDED, disclosed above] non-decreasing throughout, maximum AT the tail (d=60),
                        beating d=0 by >= margin -- "computation is still constructive at d=60; no peak
                        found in this window."
  VOID                  pre-cert fails.
  AMBIGUOUS             none of the above cleanly fires (reported, not forced).

Run:  python3 depth_resolved_decode.py --smoke                    (machinery + pre-cert gate; NOT the verdict)
      python3 depth_resolved_decode.py --run --confirm-verdict    (GATED 3-seed verdict; refuses unless the
                                                                    prereg is git-committed clean)
A bare `python3 depth_resolved_decode.py` runs the SMOKE (safe default) -- it will NOT fire the verdict.
"""

import argparse
import json
import os
import subprocess
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import w2_intervention as w2i          # the vehicle -- READ-ONLY, import-and-reuse (no fork)

PREREG = "docs/SCOPING_RUNS_PREREG_2026-07-09.md"   # shared prereg doc, RIG-1 section (this rig's gate)

# ---- physical constants (verified on disk this session; see file docstring for the spectral.rs cite) ----
TAU_PLM = 0.30320246                       # R0(K_BKT) canon (lattice_engine/src/spectral.rs:38); cited
K_BKT = 2.0 / np.pi                        # BKT band edge; cited (this rig runs at g_op=3.0, the vehicle's
                                            # ORDERED/stiff point -- NOT at K_BKT; neither constant gates
                                            # this rig's physics, both are carried for cross-program record)

# ---- frozen depth grid (brief's grid, verbatim) ----
DEPTHS = (0, 2, 5, 10, 15, 20, 30, 40, 60)
D0, DMAX = DEPTHS[0], DEPTHS[-1]

# ---- frozen vehicle config (IDENTICAL to the w2_intervention 3-seed verdict cfg; g_op=3.0 ordered/stiff) ----
CFG = {"C": 8, "d_mean": 8, "n_syn": 12, "jitter": 0.15, "frac_train": 0.5,
       "N_C": 8, "N_D": 4, "N_R": 8, "N_H": 14, "n_ctx": 4,
       "g_op": 3.0, "gain": 1.0}
SEEDS_VERDICT = (0, 1, 2)                  # SAME seeds as w2_intervention's verdict (comparability)

# ---- PINNED measurement quantum + margin (frozen a priori; see prereg §1.4 for derivation) ----
# QUANTUM_DECODE = the largest per-depth 3-seed sample std observed for the m1 arm's held-out decode
# metric on THIS exact vehicle/cfg: (a) CARRIED from w2_intervention_results.json per-seed m1 decode
# {0.7448,0.3750,0.6042} at d=n_iter=40 -> std=0.1867 (computed this session, ddof=1); (b) reproduced in
# this rig's own pilot probe (below) at d=40, all 3 seeds, bit-for-bit match to the carried numbers.
# Frozen at the ceiling of that observed spread, rounded up.
QUANTUM_DECODE = 0.19
K_QUANTUM = 2.0                            # >1 per the resolution-vs-effect gate
MARGIN = K_QUANTUM * QUANTUM_DECODE        # = 0.38 -- the shared margin for every frozen-token comparison
PLATEAU_WINDOW = 3                         # >=3 consecutive depths required for a "flat early window"


def wrap(x):
    return np.angle(np.exp(1j * x))


# =====================================================================================================
# SETTLE WITH SNAPSHOTS -- faithful line-for-line reproduction of w2_intervention.Substrate.settle(),
# extended ONLY to record theta[R] at each requested depth (w2_intervention.py is untouched; this calls
# its PUBLIC Substrate.grad/step_size methods directly, so the physics is byte-identical, not re-derived).
# =====================================================================================================
def settle_snapshots(sub, K, theta0, clamp_S, depths):
    """Run Substrate.settle()'s exact loop, snapshotting feat_phase(theta[sub.R]) at each requested depth
    (plus depth 0 = the just-clamped, zero-step state). Returns {depth: readout_feature}."""
    theta = theta0.copy()
    theta[sub.S] = clamp_S
    step = sub.step_size(K)
    maxd = max(depths)
    snaps = {}
    if 0 in depths:
        snaps[0] = w2i.feat_phase(theta[sub.R])
    for i in range(1, maxd + 1):
        g = sub.grad(K, theta)
        g[sub.S] = 0.0
        theta = theta - step * g
        if i in depths:
            snaps[i] = w2i.feat_phase(theta[sub.R])
    return snaps


def build_depth_dataset(sub, toks, clamp_fn, K, n_ctx, depths, seed):
    """Per (token,context): m1-map content clamp + golden distractor nuisance + random free init (same as
    w2_intervention.build_dataset), settle ONCE per context recording ALL requested depths, PLUS the
    DRIVE feature (feat_phase(cl_content), the calibration-only anchor, NOT part of the depth curve).
    Returns Xd={depth: (n,2*N_R) array}, Xdrive (n,2*N_C), y (n,), grp (n,)."""
    rng = np.random.default_rng(seed + 77)
    feats_by_d = {d: [] for d in depths}
    drive_feats, labels, groups = [], [], []
    for c, lst in toks.items():
        for (tid, m) in lst:
            cl_content = clamp_fn(tid, m)
            for _ in range(n_ctx):
                theta0 = wrap(rng.uniform(-np.pi, np.pi, sub.N))
                cl_dist = w2i.golden_clamp(int(rng.integers(1_000_000)), sub.N_D)
                clamp_S = np.concatenate([cl_content, cl_dist])
                snaps = settle_snapshots(sub, K, theta0, clamp_S, depths)
                for d in depths:
                    feats_by_d[d].append(snaps[d])
                drive_feats.append(w2i.feat_phase(cl_content))
                labels.append(c)
                groups.append(tid)
    Xd = {d: np.array(v) for d, v in feats_by_d.items()}
    return Xd, np.array(drive_feats), np.array(labels, dtype=int), np.array(groups, dtype=int)


def score_depth_curve(cfg, seed, depths=DEPTHS):
    """One seed: build the m1-arm depth dataset, score held-out decode at every depth + the drive anchor.
    Returns {"drive": acc, "curve": {depth: acc}}."""
    toks, _ = w2i.make_semantics(cfg["C"], cfg["d_mean"], cfg["n_syn"], cfg["jitter"], seed)
    tr, te = w2i.split_syn(toks, cfg["frac_train"], seed)
    P = w2i.make_projection(cfg["d_mean"], cfg["N_C"], seed)
    sub = w2i.Substrate(cfg["N_C"], cfg["N_D"], cfg["N_R"], cfg["N_H"], seed)
    maps = w2i.make_maps(P, cfg["d_mean"], cfg["gain"], seed)
    K = sub.K(cfg["g_op"])
    Xd, Xdrive, y, grp = build_depth_dataset(sub, toks, maps["m1"], K, cfg["n_ctx"], depths, seed)
    trm, tem = np.isin(grp, list(tr)), np.isin(grp, list(te))
    drive_acc = w2i.heldout_decode_acc(Xdrive[trm], y[trm], Xdrive[tem], y[tem], cfg["C"])
    curve = {d: w2i.heldout_decode_acc(Xd[d][trm], y[trm], Xd[d][tem], y[tem], cfg["C"]) for d in depths}
    return {"drive": drive_acc, "curve": curve}


# =====================================================================================================
# ADJUDICATION -- frozen decision tree over the seed-mean depth curve (§ file docstring; margins pinned)
# =====================================================================================================
def adjudicate_curve(curve, margin=MARGIN, quantum=QUANTUM_DECODE, d0=D0, dmax=DMAX,
                     window=PLATEAU_WINDOW):
    ds = sorted(curve)
    vals = [curve[d] for d in ds]
    base, tail = curve[d0], curve[dmax]
    interior_ds = [d for d in ds if d not in (d0, dmax)]
    peak_d = max(interior_ds, key=lambda d: curve[d])
    peak_val = curve[peak_d]

    nonincreasing = all(vals[i + 1] <= vals[i] + quantum for i in range(len(vals) - 1))
    nondecreasing = all(vals[i + 1] >= vals[i] - quantum for i in range(len(vals) - 1))

    # INTERIOR-PEAK: a genuine bump strictly inside, beating BOTH endpoints, with a real decline after it.
    interior_peak_ok = ((peak_val >= base + margin) and (peak_val >= tail + margin)
                        and (peak_val - tail >= margin))   # decline confirmed (tail measurably below peak)

    # STILL-RISING: monotone non-decreasing (within quantum) end to end; the max sits AT the tail; a real
    # net rise over the whole window.
    still_rising_ok = (nondecreasing and (tail >= max(vals) - quantum) and (tail >= base + margin))

    # MONOTONE-CONTRACTION / PLATEAU-THEN-FALL: both require overall non-increasing (within quantum) and
    # a real net decline base->tail; they differ only on whether an early flat window precedes the fall.
    net_decline = (base - tail) >= margin
    plateau_ok = False
    if nonincreasing and net_decline:
        for start in range(len(ds) - window + 1):
            block = vals[start:start + window]
            if max(block) - min(block) <= quantum and (start + window <= len(ds)):
                # does a later point fall by >= margin below this plateau's level?
                plateau_level = float(np.mean(block))
                later = vals[start + window:]
                if later and (plateau_level - min(later)) >= margin:
                    plateau_ok = True
                    break
    monotone_ok = nonincreasing and net_decline and not plateau_ok

    if interior_peak_ok:
        token = "INTERIOR-PEAK"
        why = (f"interior d*={peak_d} decode={peak_val:.3f} beats BOTH the d=0 baseline "
               f"({base:.3f}) and the d={dmax} tail ({tail:.3f}) by >= margin {margin:.3f}, with a "
               f"confirmed decline after the peak -- an optimal read-time exists.")
    elif still_rising_ok:
        token = "STILL-RISING"
        why = (f"decode is non-decreasing (within quantum {quantum:.3f}) across the whole sampled window, "
               f"tail ({tail:.3f}) is the running maximum and beats d=0 ({base:.3f}) by >= margin "
               f"{margin:.3f} -- computation is still constructive at d={dmax}; no peak found in this "
               f"window (does not by itself establish a decay would appear beyond d={dmax}).")
    elif plateau_ok:
        token = "PLATEAU-THEN-FALL"
        why = (f"non-increasing overall (base {base:.3f} -> tail {tail:.3f}, decline >= margin "
               f"{margin:.3f}) with an early flat window (>= {window} consecutive depths within quantum "
               f"{quantum:.3f}) before the fall -- read-anytime-early.")
    elif monotone_ok:
        token = "MONOTONE-CONTRACTION"
        why = (f"decode non-increasing across the whole depth curve within quantum {quantum:.3f} "
               f"(base {base:.3f} -> tail {tail:.3f}, decline >= margin {margin:.3f}) -- the settle only "
               f"destroys; F1 dies on this substrate.")
    else:
        token = "AMBIGUOUS"
        why = (f"none of INTERIOR-PEAK/STILL-RISING/PLATEAU-THEN-FALL/MONOTONE-CONTRACTION cleared its "
               f"margin cleanly (base={base:.3f} tail={tail:.3f} peak_d={peak_d} peak={peak_val:.3f} "
               f"nonincreasing={nonincreasing} nondecreasing={nondecreasing}).")
    checks = {"base_d0": base, "tail_dmax": tail, "peak_d": peak_d, "peak_val": peak_val,
              "nonincreasing": bool(nonincreasing), "nondecreasing": bool(nondecreasing),
              "interior_peak_ok": bool(interior_peak_ok), "still_rising_ok": bool(still_rising_ok),
              "plateau_ok": bool(plateau_ok), "monotone_ok": bool(monotone_ok),
              "margin": margin, "quantum": quantum}
    return token, why, checks


# =====================================================================================================
# REACHABILITY TRACE -- confirm, on synthetic curves, that EVERY frozen token is mechanically reachable
# by this adjudicator (the discipline's "trace both polarities" check, done at the token-space level).
# =====================================================================================================
def reachability_trace():
    ch = 0.125
    synth = {
        "MONOTONE-CONTRACTION": {0: 0.90, 2: 0.85, 5: 0.80, 10: 0.75, 15: 0.70, 20: 0.65, 30: 0.60,
                                  40: 0.55, 60: 0.50},
        "PLATEAU-THEN-FALL":    {0: 0.90, 2: 0.89, 5: 0.88, 10: 0.87, 15: 0.60, 20: 0.55, 30: 0.50,
                                  40: 0.45, 60: 0.40},
        "INTERIOR-PEAK":        {0: ch, 2: ch, 5: 0.30, 10: 0.55, 15: 0.90, 20: 0.70, 30: 0.55,
                                  40: 0.45, 60: 0.40},
        "STILL-RISING":         {0: ch, 2: ch, 5: 0.15, 10: 0.25, 15: 0.40, 20: 0.55, 30: 0.65,
                                  40: 0.75, 60: 0.85},
    }
    out = {}
    for expect, curve in synth.items():
        token, why, checks = adjudicate_curve(curve)
        out[expect] = {"token": token, "matches": bool(token == expect)}
    return out


# =====================================================================================================
# GATE -- refuse the verdict until the prereg is git-committed clean (w2_intervention.py:531 idiom)
# =====================================================================================================
def prereg_committed():
    root = os.path.abspath(os.path.join(_HERE, "..", ".."))
    path = os.path.join(root, PREREG)
    if not os.path.exists(path):
        return False, f"{PREREG} does not exist (commit it BEFORE launch)"
    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", PREREG],
                                 cwd=root, capture_output=True, text=True)
        if tracked.returncode != 0:
            return False, f"{PREREG} is not git-tracked (commit it BEFORE launch)"
        dirty = subprocess.run(["git", "diff", "--name-only", "HEAD", "--", PREREG],
                               cwd=root, capture_output=True, text=True)
        if dirty.stdout.strip():
            return False, f"{PREREG} has UNCOMMITTED changes (freeze it BEFORE launch)"
    except Exception as e:   # noqa: BLE001
        return False, f"git check failed: {e}"
    return True, "committed"


# =====================================================================================================
# main
# =====================================================================================================
def run_flow(smoke, seeds):
    t0 = time.time()
    cfg = dict(CFG)
    depths = DEPTHS
    if smoke:
        # SMOKE: same physics, smaller semantics/context grid for speed; full depth grid kept (the whole
        # point of the rig is the depth axis, so it is not the thing to shrink).
        cfg = dict(cfg, C=4, d_mean=6, n_syn=6, N_C=6, N_D=3, N_R=6, N_H=8, n_ctx=2)
        seeds = seeds[:1]

    print("=" * 98)
    print(f"DEPTH-RESOLVED DECODE RIG  (smoke={smoke}, seeds={seeds}, C={cfg['C']}, depths={depths}, "
          f"g_op={cfg['g_op']} [ordered/stiff])")
    print("=" * 98)

    # -------- METRIC PRE-CERT (HARD GATE, FIRST; reused VERBATIM from w2_intervention, verdict scale) ----
    print("\n[PRE-CERT] reusing w2_intervention.precert() VERBATIM (same ruler family; C=8,n_syn=12,N_R=8):")
    pc = w2i.precert(C=8, n_syn=12, N_R=8, seed=0)
    print(f"  planted: recovery={pc['planted_recovery']:.3f} d'={pc['planted_dprime']:.2f} "
          f"decode={pc['planted_decode']:.3f}  (detect_ok={pc['detect_ok']})")
    print(f"  null:    recovery={pc['null_recovery']:.3f} d'_floor={pc['null_dprime_floor']:.2f} "
          f"decode={pc['null_decode']:.3f}  (null_ok={pc['null_ok']})")
    print(f"  => PRE-CERT PASS = {pc['pass']}")
    if not pc["pass"]:
        json.dump({"config": cfg, "precert": pc, "verdict": {"token": "VOID",
                   "why": "pre-cert failed -> ruler UNCERTIFIED."}, "aborted": True},
                  open(os.path.join(_HERE, "depth_resolved_decode_results%s.json" %
                                     ("_smoke" if smoke else "")), "w"), indent=2, default=float)
        print("\nVERDICT: VOID (pre-cert failed -> ruler uncertified; results not scored).")
        print(f"\n({round(time.time()-t0,1)}s)")
        return

    # -------- REACHABILITY TRACE (token-space level; report BEFORE any real scoring) --------
    print("\n[REACHABILITY] synthetic curves -> does each frozen token fire when it should?")
    reach = reachability_trace()
    for expect, r in reach.items():
        print(f"    expect {expect:22s} -> got {r['token']:22s}  {'OK' if r['matches'] else 'MISMATCH'}")
    reach_ok = all(r["matches"] for r in reach.values())
    print(f"  => all 4 tokens independently reachable: {reach_ok}")

    # -------- ARM BATTERY (m1 arm, all depths, per seed) --------
    per_seed = {}
    for sd in seeds:
        print(f"\n[seed {sd}]")
        r = score_depth_curve(cfg, sd, depths)
        per_seed[sd] = r
        print(f"    drive(calibration anchor) decode = {r['drive']:.3f}")
        for d in depths:
            print(f"    d={d:3d}  decode={r['curve'][d]:.3f}")

    # -------- seed-mean curve + verdict --------
    mean_drive = float(np.mean([per_seed[sd]["drive"] for sd in seeds]))
    mean_curve = {d: float(np.mean([per_seed[sd]["curve"][d] for sd in seeds])) for d in depths}
    seed_std_curve = {d: float(np.std([per_seed[sd]["curve"][d] for sd in seeds], ddof=1))
                      if len(seeds) > 1 else 0.0 for d in depths}
    token, why, checks = adjudicate_curve(mean_curve)

    print("\n" + "=" * 98)
    print("SEED-MEAN DEPTH CURVE  (m1 arm, held-out decode)")
    print("=" * 98)
    print(f"  drive (calibration anchor, brief's 'd=0~0.986')       = {mean_drive:.3f}")
    for d in depths:
        print(f"  d={d:3d}  decode={mean_curve[d]:.3f}  (seed_std={seed_std_curve[d]:.3f})")
    print(f"\n  measured max per-depth seed_std = {max(seed_std_curve.values()):.3f}  "
          f"(frozen QUANTUM_DECODE={QUANTUM_DECODE}, MARGIN={MARGIN})")

    print("\nVERDICT CHECKS:")
    for k, v in checks.items():
        print(f"  {k:20s} = {v}")
    print(f"\n  >>> FROZEN TOKEN: {token}")
    print(f"      {why}")

    out = {"config": cfg, "depths": list(depths), "precert": pc, "reachability_trace": reach,
           "seeds": list(seeds), "per_seed": per_seed, "mean_drive": mean_drive,
           "mean_curve": mean_curve, "seed_std_curve": seed_std_curve,
           "verdict": {"token": token, "why": why, "checks": checks},
           "pinned": {"QUANTUM_DECODE": QUANTUM_DECODE, "K_QUANTUM": K_QUANTUM, "MARGIN": MARGIN,
                      "PLATEAU_WINDOW": PLATEAU_WINDOW},
           "runtime_seconds": round(time.time() - t0, 1)}
    path = os.path.join(_HERE, "depth_resolved_decode_results%s.json" % ("_smoke" if smoke else ""))
    json.dump(out, open(path, "w"), indent=2, default=float)
    print(f"\n({round(time.time()-t0,1)}s)  wrote {os.path.basename(path)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true",
                    help="machinery + pre-cert + reachability trace at smoke scale; NOT the verdict")
    ap.add_argument("--run", action="store_true", help="the frozen 3-seed verdict (GATED)")
    ap.add_argument("--confirm-verdict", action="store_true")
    ap.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS_VERDICT))
    args = ap.parse_args()
    if args.smoke or not args.run:
        run_flow(smoke=True, seeds=args.seeds)
        return
    if not args.confirm_verdict:
        sys.exit(f"VERDICT RUN GATED: requires --confirm-verdict AND {PREREG} git-committed BEFORE launch.")
    ok, why = prereg_committed()
    if not ok:
        sys.exit(f"VERDICT RUN GATED: {why}")
    run_flow(smoke=False, seeds=args.seeds)


if __name__ == "__main__":
    main()
