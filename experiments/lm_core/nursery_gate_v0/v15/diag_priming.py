#!/usr/bin/env python3
"""RESONANT_ORGANISM test 1, the PRIMING CURVE (DESIGN 11.56; dev seeds, no claim), version 2. Does a memory that was
ringing a moment ago come back more easily under a weak, partial cue, and how does that fade with the delay?

The organism: IW (FEMSG + lit-only inhibition + the between-item clear; no screen, so every race is the physics'),
16 registers, width 16, trained on A12 by reward (96 presentations per cue). Every presentation is the organism's
own (sc.present, frozen: its gap, encoding-mode competition and recall window). Version 1 drove the race directly
without encoding mode, and one hub register won every cue's window: an invalid instrument, its reads discarded.
For each cue c, prime, delay d and probe strength s:
  1. the PRIME: the organism presented c (primed) or another cue c' (control), full cue, frozen;
  2. the DELAY: d free steps;
  3. the PROBE: c presented on a fixed half of its sites at s times the clamp, frozen. Condition 'clear' is the
     organism as it is (the between-item clear in the probe's gap); condition 'ring' sets the clear's depth to 0 for
     the probe's gap only.
Read: whether the probe answers c's rule. The priming effect is P(correct | primed) - P(correct | control).
Expectation (MemoryKernel, 11.13-11.17): 'ring' shows an effect fading within about 5 time units (500 steps),
roughly exponentially; 'clear' little or none. A power law needs the slow bank (RESONANT_ORGANISM.md), not built.
usage: diag_priming.py [--seeds 101,102] [--out DIR]"""

from __future__ import annotations

import os

os.environ.setdefault("NURSERY_KERNEL", "1")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
from dataclasses import replace  # noqa: E402

import numpy as np  # noqa: E402

import gate_life as GL  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

ARM = "lv-resC-cal-L4-MV583-FEMSGIW"
DELAYS = (0, 25, 50, 100, 200, 400, 800, 1600, 3200)
STRENGTHS = (0.1, 0.2, 0.35)     # the probe's clamp, as a fraction of the organism's
REPS2 = 3
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d275_priming")


def run_seed(seed):
    world = make_bandit_world(seed, n_ladder_max=96)
    sc = T.make(seed, ARM, world, 12)
    GL.train(sc, world, world.cues("A12"), 96, np.random.default_rng([seed, 7, 12]), "bandit")
    base, _ = T.evaluate(sc, world, "A12", 12)
    cues = list(world.cues("A12"))
    full = np.ones(world.cue_codes.shape[1], dtype=bool)
    half = {c: np.random.default_rng([seed, 41, c]).permutation(len(full)) < len(full) // 2 for c in cues}
    q0, phys = sc.clear_q, sc.organism.phys
    rows = []
    for strength in STRENGTHS:
        for cond in ("ring", "clear"):
            for d in DELAYS:
                for prime in ("primed", "control"):
                    for c in cues:
                        other = cues[(cues.index(c) + 1) % len(cues)]
                        for r in range(REPS2):
                            rr = np.random.default_rng([seed, 53, int(strength * 100), cond == "clear", d,
                                                        prime == "primed", c, r])
                            sc.present(world.cue_codes[c if prime == "primed" else other], full, learn=False, rng=rr)
                            if d:
                                sc.sub.run(d, rng=rr)
                            sc.clear_q = q0 if cond == "clear" else 0.0
                            sc.organism.phys = replace(phys, clamp_strength=phys.clamp_strength * strength)
                            try:
                                a = sc.present(world.cue_codes[c], half[c], learn=False, rng=rr)[1]
                            finally:
                                sc.clear_q, sc.organism.phys = q0, phys
                            rows.append({"strength": strength, "cond": cond, "delay": d, "prime": prime, "cue": int(c),
                                         "correct": int(a == world.rule[c])})
    return {"seed": seed, "frozen_accuracy": base, "rows": rows}


def report(results):
    lines = ["frozen A12 accuracy (the organism's own evaluation): " +
             "  ".join(f"{res['seed']} {res['frozen_accuracy']:.2f}" for res in results)]
    for strength in STRENGTHS:
        for cond in ("ring", "clear"):
            lines.append(f"probe clamp x{strength}, '{cond}':  delay (steps): P(correct) primed - control [primed, control]")
            for d in DELAYS:
                g = lambda p: np.array([x["correct"] for res in results for x in res["rows"] if x["strength"] == strength
                                        and x["cond"] == cond and x["delay"] == d and x["prime"] == p], float)
                p1, p0 = g("primed"), g("control")
                se = np.sqrt(p1.var() / len(p1) + p0.var() / len(p0))
                lines.append(f"  {d:5d}: {p1.mean() - p0.mean():+.3f} +- {se:.3f}   [{p1.mean():.2f}, {p0.mean():.2f}]")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="101,102")
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args()
    results = [run_seed(int(s)) for s in a.seeds.split(",")]
    os.makedirs(a.out, exist_ok=True)
    json.dump(results, open(os.path.join(a.out, "priming.json"), "w"))
    text = report(results)
    open(os.path.join(a.out, "report.txt"), "w").write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
