#!/usr/bin/env python3
"""d235: latch depth, derived (DESIGN 11.13), tested. The hidden site potential is scaled by k (mu_h, g_h, s6_h -> k x
the W1 values; latch positions fixed, barrier dV = k x 0.00745, switch-on threshold h_on = k x 0.0358).

derive_latch_depth.py found the window EMPTY for the W1 body: coexistence at lam 1.0 needs k >= 57.9, refusing false
writes through random birth keys (init_ph 0.3) needs k > 154, and writing with a learned key needs k < 14. Even ideal
formed keys leave the 1%/99% current tails overlapping (selectivity 0.96). With weak inhibition (lam 0.1: coexist
k >= 5.8) and small birth keys (init_ph 0.03: untrained false writes k > 12.9, own-cue writes k < 31.1, other trained
cues at their median k > 17.6, at q99 k > 45.1), the most favourable band is k ~ 20-30 (isolated latch dwell ~30 tu
at k 20, most still engaged at 400 tu at k 30).

Declared predictions (written from that output before this probe ran):
  P1  arm W1 (lam 1.0, init_ph 0.3): no k gives a hidden-held overtone; X's register is not kept latched through Y
      for k < 58, and for k >= 154 writes fail (training accuracy falls).
  P2  arm WEAK (lam 0.1, init_ph 0.03): the hidden-held trace (p_reset H_own at delays >= 300) is largest for k in
      20-30, absent at k = 1 (no hold) and gone by k = 60 (writes fail); false latching of untrained registers stays
      low for k >= 13.
  P3  where writes fail, training accuracy (frozen A6) drops toward chance.
Per organism (seeds 101-108): the d230 scaffold (coupling gate, supervised) trains A6 (per_cue 24) on the scaled body;
then the trained couplings run continuously (living_substrate) with every register excitable, no gate, no learning:
X (one of the first four trained cues) 200 steps, 100 free, Y (the sixth trained cue, full clamp) 200 steps; read at
0, 100, 300, 1000, 3000 steps after Y. Readouts and controls as d234 (H with the sensory reference and with its own,
reset before Y, P re-drawn after Y). Latch fractions: X's register, Y's register, and the other ten registers.
Overtone reading as d234 (75% of organisms).
usage: probe_d235_latch_depth.py [--seeds 101..108] [--ks 1,10,20,30,60,150] [--workers 7] [--out DIR]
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

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]

from living_substrate import LivingSubstrate, features  # noqa: E402
from minimal_scaffold import W1_BODY, MinimalScaffold  # noqa: E402
from probe_d231_overtones import DELAYS, GAP, INP, WARM, cv_accuracy, present  # noqa: E402
from test_minimal_scaffold import code_version, evaluate, train  # noqa: E402
from w1.organism_w1 import Body, Organism, init_state  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

ARMS = {"W1": dict(lam=1.0, init_ph=0.3), "WEAK": dict(lam=0.1, init_ph=0.03)}
BARRIER = 0.526
OUT_DEFAULT = os.path.join(ROOT, "v09", "artifacts", "v014_dev", "d235_latch_depth")


def body_kw(arm, k):
    return {**W1_BODY, **ARMS[arm], "mu_h": W1_BODY["mu_h"] * k, "g_h": W1_BODY["g_h"] * k, "s6_h": W1_BODY["s6_h"] * k}


def run_job(job):
    arm, k, seed, per_class, per_cue, code = job
    t0 = time.time()
    world = make_bandit_world(seed)
    org = Organism.grow(Body(**body_kw(arm, k)), [seed, 101], [seed, 202, 0], triad=False)
    sc = MinimalScaffold(organism=org, codes=world.action_codes, hard_gate=True)
    train_success = train(sc, world, world.cues("A"), per_cue, np.random.default_rng([seed, 7]))
    frozen_acc, _ = evaluate(sc, world, "A", 0)
    full = np.ones(16, dtype=bool)
    regs = {c: sc.find_or_assign_register(world.cue_codes[c], full, learn=False) for c in world.cues("A")}
    A = world.cues("A")
    X4, Y = A[:4], A[5]
    size = org.body.n_hidden // org.body.modules
    units = lambda r: np.arange(32 + r * size, 32 + (r + 1) * size)  # noqa: E731
    res = {"arm": arm, "k": k, "seed": seed, "code": code, "train_success": train_success, "frozen_A6": frozen_acc,
           "registers": {int(c): int(r) for c, r in regs.items()},
           "x_registers_distinct": len({regs[c] for c in X4}) == 4, "y_register_separate": regs[Y] not in {regs[c] for c in X4}}
    labels = np.repeat(np.arange(4), per_class)
    x_units = np.stack([units(regs[X4[i]]) for i in labels])
    other = [r for r in range(org.body.modules) if r not in {regs[c] for c in X4} | {regs[Y]}]
    for control in ("native", "reset", "p_reset"):
        sub = LivingSubstrate.start(sc.organism, len(labels), rng=np.random.default_rng([seed, 12]))
        prng, dyn = np.random.default_rng([seed, 11, 2]), np.random.default_rng([seed, 13, 2])
        sub.run(WARM, rng=dyn)
        sub.run(INP, *present(world, np.array(X4)[labels], prng, False), rng=dyn)
        sub.run(GAP, rng=dyn)
        if control == "reset":
            sub.reset(np.random.default_rng([seed, 14]))
        sub.run(INP, *present(world, np.full(len(labels), Y), prng, True), rng=dyn)
        if control == "p_reset":
            sub.w[:, 0:16] = init_state(np.random.default_rng([seed, 15]), len(labels), 16)
        out, t = {}, 0
        for d in DELAYS:
            sub.run(d - t, rng=dyn)
            t = d
            w = sub.w
            H = slice(32, 64)
            amp = lambda us: np.abs(w[:, us]).mean(axis=-1) > BARRIER  # noqa: E731
            out[d] = {"acc": cv_accuracy(features(w, H), labels, 4, np.random.default_rng([seed, 99, d])),
                      "acc_own": cv_accuracy(features(w, H, ref="own"), labels, 4, np.random.default_rng([seed, 99, d])),
                      "x_latched": float(np.mean(np.abs(np.take_along_axis(w, x_units, axis=1)).mean(1) > BARRIER)),
                      "y_latched": float(np.mean(amp(units(regs[Y])))),
                      "others_latched": float(np.mean([np.mean(amp(units(r))) for r in other])) if other else None}
        res[control] = out
    res["seconds"] = round(time.time() - t0, 1)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default=",".join(str(s) for s in range(101, 109)))
    ap.add_argument("--ks", default="1,10,20,30,60,150")
    ap.add_argument("--arms", default="W1,WEAK")
    ap.add_argument("--per-class", type=int, default=128)
    ap.add_argument("--per-cue", type=int, default=24)
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--out", default=OUT_DEFAULT)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    code = code_version()
    print("code:", code, flush=True)
    ks = [float(x) for x in a.ks.split(",")]
    jobs = [(arm, k, int(s), a.per_class, a.per_cue, code) for arm in a.arms.split(",") for k in ks for s in a.seeds.split(",")]
    rows = []
    with mp.get_context("spawn").Pool(min(a.workers, 8, len(jobs))) as pool:
        for r in pool.imap_unordered(run_job, jobs):
            rows.append(r)
            with open(os.path.join(a.out, f"{r['arm']}_k{r['k']:g}_{r['seed']}.json"), "w") as f:
                json.dump(r, f, indent=1)
            print(f"done {r['arm']} k={r['k']:g} {r['seed']} frozen_A6 {r['frozen_A6']:.3f} ({r['seconds']}s)", flush=True)
    for arm in a.arms.split(","):
        print(f"\n## arm {arm} {ARMS[arm]}: means over organisms; delays {DELAYS}")
        for k in ks:
            rr = [r for r in rows if r["arm"] == arm and r["k"] == k]
            need = int(np.ceil(0.75 * len(rr)))
            f = lambda c, key: " ".join(f"{np.mean([r[c][d][key] for r in rr]):.3f}" for d in DELAYS)  # noqa: E731
            hits = sum(any(r["native"][d]["acc"] - max(0.25, r["reset"][d]["acc"]) >= 0.10
                           and r["p_reset"][d]["acc_own"] >= 0.35 for d in DELAYS if d >= 300) for r in rr)
            print(f"  k {k:g}: frozen A6 {np.mean([r['frozen_A6'] for r in rr]):.3f} | overtone {hits}/{len(rr)} "
                  f"{'YES' if hits >= need else 'no'}")
            print(f"     T2 H acc       {f('native', 'acc')}   reset {f('reset', 'acc')}")
            print(f"     p_reset H_own  {f('p_reset', 'acc_own')}")
            print(f"     latched X {f('native', 'x_latched')} | Y {f('native', 'y_latched')} | others {f('native', 'others_latched')}")


if __name__ == "__main__":
    main()
