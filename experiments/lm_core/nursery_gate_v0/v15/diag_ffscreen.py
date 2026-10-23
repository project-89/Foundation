#!/usr/bin/env python3
"""DESIGN 11.58 step 1 diagnostic (dev seeds, no claim): can PHYSICAL SELECTION replace the scaffold's screen? IW
(FEMSG + lit-only inhibition + the between-item clear; no screen), 64 registers, width 16, trained on A24 by reward
(96 presentations per cue), then the frozen evaluation (12 reps per cue) of the same trained memory under:
  base        as built (the clear at depth 4)
  q8          the clear at depth 8 (11.52 section 2: nothing lit when the window opens)
  top2        the scaffold's screen as the reference: all but the 2 carved registers the cue drives hardest quenched in
              the competitions (11.52's capacity measure)
  ffi g/b0    the clear at depth 8 plus FEEDFORWARD INHIBITION in the substrate (fast_kernel; FeedforwardScreen.lean):
              every hidden unit decays at g x the sum over registers of (key match against the current sensory state
              - b0)+, the register drives above the floor b0
usage: diag_ffscreen.py [--seeds 101,102] [--out DIR]"""

from __future__ import annotations

import os

os.environ.setdefault("NURSERY_KERNEL", "1")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402

import numpy as np  # noqa: E402

import gate_life as GL  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

ARM = "lv-resC-cal-L4-MV583-FEMSGIW"
GAINS = (1.0, 3.0, 10.0, 30.0)
FLOORS = (0.3, 0.45, 0.6)
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d277_ffscreen")


def top2(sc, k=2):
    """Install the scaffold reference: in evaluation competitions, quench all but the k carved registers the cue
    drives hardest (the familiarity read). Returns the restore function."""
    orig = sc._compete
    regs = sc._registers()

    def compete(cue, mask, mu, rng, first):
        if sc._evaluating:
            c, mk = np.asarray(cue).ravel(), np.asarray(mask, dtype=bool).ravel()
            carved = [m for m in range(sc.n_registers) if sc.carved[m]]
            keep = set(sorted(carved, key=lambda m: -sc.key_match(c, mk, regs[m]))[:k])
            mu = mu.copy()
            for m, u in enumerate(regs):
                if m not in keep:
                    mu[u] -= sc.branch_quench
        return orig(cue, mask, mu, rng, first)

    sc._compete = compete
    return lambda: setattr(sc, "_compete", orig)


def run_seed(seed):
    T.BODY_EXTRA.clear()
    T.BODY_EXTRA.update(n_hidden=128, modules=64)
    world = make_bandit_world(seed, n_ladder_max=96)
    sc = T.make(seed, ARM, world, 24)
    GL.train(sc, world, world.cues("A24"), 96, np.random.default_rng([seed, 7, 24]), "bandit")
    q0 = sc.clear_q
    out = {"seed": seed, "carved": int(sc.carved.sum()), "reads": {}}

    def read(tag):
        acc, _ = T.evaluate(sc, world, "A24", 24)
        out["reads"][tag] = acc
        print(f"  {seed} {tag:14s} {acc:.3f}", flush=True)

    read("base")
    sc.clear_q = 8.0
    read("q8")
    sc.clear_q = q0
    restore = top2(sc)
    read("top2")
    restore()
    sc.clear_q = 8.0
    for g in GAINS:
        for b0 in FLOORS:
            sc.sub.ffi_gain, sc.sub.ffi_floor = g, b0
            read(f"ffi {g:g}/{b0:g}")
    sc.sub.ffi_gain, sc.clear_q = 0.0, q0
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="101,102")
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--gains", default="")
    ap.add_argument("--floors", default="")
    a = ap.parse_args()
    global GAINS, FLOORS
    if a.gains:
        GAINS = tuple(float(x) for x in a.gains.split(","))
    if a.floors:
        FLOORS = tuple(float(x) for x in a.floors.split(","))
    res = [run_seed(int(s)) for s in a.seeds.split(",")]
    os.makedirs(a.out, exist_ok=True)
    json.dump(res, open(os.path.join(a.out, "ffscreen.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
