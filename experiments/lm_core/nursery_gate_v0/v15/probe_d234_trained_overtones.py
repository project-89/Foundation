#!/usr/bin/env python3
"""d234: overtones in a TRAINED organism, as a function of the inhibition between modules (DESIGN 11.9).

d231 found the untrained organism input-slaved: dense random keys drive every register and inhibition leaves one
winner set per input, so a later input erases an earlier one. Prediction (declared before the run): a W1 hidden unit is
bistable only while mu_eff >= -g^2/(4s) = -0.25; an engaged two-unit module carries A = 2 x 0.724 = 1.45 and inhibits
every other module by 2 lam A. So the register of an earlier input can stay latched through a later input's
engagement only if lam < (mu_h + 0.25) / (2 x 1.45) = 0.017. Expect the T2 overtone at lam 0.01 and 0, not at 1.0 or 0.03.

Per organism (seeds 101-108): the d230 scaffold (coupling gate, supervised) trains A6 (per_cue 24), which makes the six
registers' sensory keys cue-specific. The trained couplings are then run continuously (living_substrate) with every
register excitable, no gate, no quench and no learning, at lam in {1.0, 0.03, 0.01, 0.0}:
  T2  X (one of the first 4 trained cues) clamped 200 steps, 100 free, then Y (the 6th trained cue) clamped on all 16
      sites 200 steps; read at 0, 100, 300, 1000, 3000 steps after Y. Decode X from H (ridge, as d231); controls reset
      (state re-drawn before Y) and p_reset (sensory units re-drawn after Y).
  latch  the fraction of trials whose X register is engaged (mean |w| > 0.526, the barrier) at each read, and the same
      for the Y register: the mechanism read directly.
Declared reading: an overtone as d231 (H-only T2 >= chance + 0.10 and >= reset + 0.10 at a delay >= 300 on >= 75% of
organisms), held by the hidden units (under p_reset, decoding from H with H's own phase reference >= chance + 0.10 at
the same delay).
usage: probe_d234_trained_overtones.py [--seeds 101..108] [--per-class 128] [--workers 4] [--out DIR]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from dataclasses import replace  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]

from living_substrate import LivingSubstrate, features  # noqa: E402
from minimal_scaffold import W1_BODY, MinimalScaffold  # noqa: E402
from probe_d231_overtones import DELAYS, GAP, INP, WARM, cv_accuracy, present  # noqa: E402
from test_minimal_scaffold import code_version, train  # noqa: E402
from w1.organism_w1 import Body, Organism, init_state  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

LAMS = (1.0, 0.03, 0.01, 0.0)
BARRIER = 0.526
OUT_DEFAULT = os.path.join(ROOT, "v09", "artifacts", "v014_dev", "d234_trained_overtones")


def trained(seed, per_cue):
    world = make_bandit_world(seed)
    org = Organism.grow(Body(**W1_BODY), [seed, 101], [seed, 202, 0], triad=False)
    sc = MinimalScaffold(organism=org, codes=world.action_codes, hard_gate=True)
    train(sc, world, world.cues("A"), per_cue, np.random.default_rng([seed, 7]))
    full = np.ones(16, dtype=bool)
    regs = {c: sc.find_or_assign_register(world.cue_codes[c], full, learn=False) for c in world.cues("A")}
    return world, sc.organism, regs


def run(seed, world, org, regs, lam, control, per_class):
    o = Organism(body=replace(org.body, lam=lam), phys=org.phys, C=org.C.copy(), mask=org.mask,
                 rng=np.random.default_rng([seed, 202, 9]), T=None)
    A = world.cues("A")
    X4, Y = A[:4], A[5]
    labels = np.repeat(np.arange(4), per_class)
    prng, dyn = np.random.default_rng([seed, 11, 2]), np.random.default_rng([seed, 13, 2])
    sub = LivingSubstrate.start(o, len(labels), rng=np.random.default_rng([seed, 12]))
    sub.run(WARM, rng=dyn)
    sub.run(INP, *present(world, np.array(X4)[labels], prng, False), rng=dyn)
    sub.run(GAP, rng=dyn)
    if control == "reset":
        sub.reset(np.random.default_rng([seed, 14]))
    sub.run(INP, *present(world, np.full(len(labels), Y), prng, True), rng=dyn)
    if control == "p_reset":
        sub.w[:, 0:16] = init_state(np.random.default_rng([seed, 15]), len(labels), 16)
    size = o.body.n_hidden // o.body.modules
    units = lambda r: np.arange(32 + r * size, 32 + (r + 1) * size)  # noqa: E731
    x_units = np.stack([units(regs[X4[k]]) for k in labels])
    y_units = units(regs[Y])
    out, t = {}, 0
    for d in DELAYS:
        sub.run(d - t, rng=dyn)
        t = d
        w = sub.w
        H = slice(32, 64)
        out[d] = {"acc": cv_accuracy(features(w, H), labels, 4, np.random.default_rng([seed, 99, d])),
                  "acc_own": cv_accuracy(features(w, H, ref="own"), labels, 4, np.random.default_rng([seed, 99, d])),
                  "x_latched": float(np.mean(np.abs(np.take_along_axis(w, x_units, axis=1)).mean(1) > BARRIER)),
                  "y_latched": float(np.mean(np.abs(w[:, y_units]).mean(1) > BARRIER))}
    return out


def run_job(job):
    seed, per_class, per_cue, code = job
    t0 = time.time()
    world, org, regs = trained(seed, per_cue)
    res = {"seed": seed, "code": code, "registers": {int(c): int(r) for c, r in regs.items()},
           "x_registers_distinct": len({regs[c] for c in world.cues("A")[:4]}) == 4,
           "y_register_separate": regs[world.cues("A")[5]] not in {regs[c] for c in world.cues("A")[:4]}}
    for lam in LAMS:
        for control in ("native", "reset", "p_reset"):
            res[f"{lam}|{control}"] = run(seed, world, org, regs, lam, control, per_class)
    res["seconds"] = round(time.time() - t0, 1)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default=",".join(str(s) for s in range(101, 109)))
    ap.add_argument("--per-class", type=int, default=128)
    ap.add_argument("--per-cue", type=int, default=24)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default=OUT_DEFAULT)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    code = code_version()
    print("code:", code, flush=True)
    jobs = [(int(s), a.per_class, a.per_cue, code) for s in a.seeds.split(",")]
    rows = []
    with mp.get_context("spawn").Pool(min(a.workers, 8, len(jobs))) as pool:
        for r in pool.imap_unordered(run_job, jobs):
            rows.append(r)
            with open(os.path.join(a.out, f"trained_{r['seed']}.json"), "w") as f:
                json.dump(r, f, indent=1)
            print(f"done {r['seed']} ({r['seconds']}s) registers {r['registers']}", flush=True)
    print(f"\nmean over {len(rows)} organisms, by delay {DELAYS}")
    need = int(np.ceil(0.75 * len(rows)))
    for lam in LAMS:
        for control in ("native", "reset", "p_reset"):
            for key in ("acc", "acc_own"):
                acc = [np.mean([r[f"{lam}|{control}"][d][key] for r in rows]) for d in DELAYS]
                print(f"  lam {lam:<5} {control:8s} T2 H {key:7s} " + " ".join(f"{x:.3f}" for x in acc))
        for key in ("x_latched", "y_latched"):
            v = [np.mean([r[f"{lam}|native"][d][key] for r in rows]) for d in DELAYS]
            print(f"  lam {lam:<5} {key:9s}               " + " ".join(f"{x:.3f}" for x in v))
        hits = 0
        for r in rows:
            ok = [r[f"{lam}|native"][d]["acc"] - max(0.25, r[f"{lam}|reset"][d]["acc"]) >= 0.10
                  and r[f"{lam}|p_reset"][d]["acc_own"] >= 0.35 for d in DELAYS if d >= 300]
            hits += any(ok)
        print(f"  lam {lam:<5} OVERTONE (declared): {hits}/{len(rows)} -> {'YES' if hits >= need else 'no'}\n")


if __name__ == "__main__":
    main()
