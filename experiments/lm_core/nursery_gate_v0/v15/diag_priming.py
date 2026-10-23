#!/usr/bin/env python3
"""RESONANT_ORGANISM test 1, the PRIMING CURVE (DESIGN 11.56; dev seeds, no claim), version 3. Does a memory that was
ringing a moment ago come back more easily under a weak, partial cue, and how does that fade with the delay?

The organism: IW (FEMSG + lit-only inhibition + the between-item clear; no screen, so every race is the physics'),
16 registers, width 16, trained on A12 by reward (96 presentations per cue). Every presentation is the organism's
own (sc.present, frozen: its gap, encoding-mode competition and recall window). Version 1 drove the race directly
without encoding mode, and one hub register won every cue's window: an invalid instrument, its reads discarded.
For each cue c, prime, delay d and probe strength s:
  1. the PRIME, presented by the organism (full cue, frozen): c itself ('own'), another cue with the SAME answer
     ('same'), or another cue with a different answer ('diff'). Version 2's control was any other cue, and the mouth
     holding its last answer carried its effect (11.56);
  2. the DELAY: d free steps;
  3. the PROBE: c presented on a fixed half of its sites at s times the clamp, frozen. Condition 'clear' is the
     organism as it is (the between-item clear in the probe's gap); condition 'ring' sets the clear's depth to 0 for
     the probe's gap only.
Read: whether the probe answers c's rule. REAWAKENING of the memory = P(own) - P(same); the MOUTH holding its last
answer = P(same) - P(diff).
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
from physical_filing import VIS  # noqa: E402
from w1.organism_w1 import L, P  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

ARM = "lv-resC-cal-L4-MV583-FEMSGIW"
DELAYS = (0, 25, 50, 100, 200, 400, 800, 1600, 3200)
STRENGTHS = (0.1, 0.2, 0.35)     # the probe's clamp, as a fraction of the organism's
# the probe's gap: 'ring' no clear, 'clear' the organism's (P and H), then version 4's carriers (one layer, or with L)
CONDS = ("ring", "clear", "P", "H", "PHL")
RUN_CONDS = ("ring", "clear")
REPS2 = 3
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d275_priming_v3")


def run_seed(seed):
    world = make_bandit_world(seed, n_ladder_max=96)
    sc = T.make(seed, ARM, world, 12)
    GL.train(sc, world, world.cues("A12"), 96, np.random.default_rng([seed, 7, 12]), "bandit")
    base, _ = T.evaluate(sc, world, "A12", 12)
    cues = list(world.cues("A12"))
    full = np.ones(world.cue_codes.shape[1], dtype=bool)
    half = {c: np.random.default_rng([seed, 41, c]).permutation(len(full)) < len(full) // 2 for c in cues}
    q0, phys = sc.clear_q, sc.organism.phys
    partner = {}                        # a learned cue with the same answer, and one with a different answer
    for i, c in enumerate(cues):
        later = cues[i + 1:] + cues[:i]
        same = [x for x in later if world.rule[x] == world.rule[c]]
        diff = [x for x in later if world.rule[x] != world.rule[c]]
        if same and diff:
            partner[c] = (same[0], diff[0])
    usable = [c for c in cues if c in partner]
    rows = []
    gap_mu = sc._gap_mu

    def layered(layers):
        mu = np.zeros(sc.organism.N)
        for idx in layers:
            mu[idx] -= q0
        return lambda: mu.copy()

    custom = {"P": layered([P]), "H": layered([slice(VIS, None)]), "PHL": layered([P, slice(VIS, None), L])}
    for strength in STRENGTHS:
        for cond in RUN_CONDS:
            for d in DELAYS:
                for prime in ("own", "same", "diff"):
                    for c in usable:
                        pc = {"own": c, "same": partner[c][0], "diff": partner[c][1]}[prime]
                        for r in range(REPS2):
                            rr = np.random.default_rng([seed, 59, int(strength * 100), CONDS.index(cond), d,
                                                        ("own", "same", "diff").index(prime), c, r])
                            sc.present(world.cue_codes[pc], full, learn=False, rng=rr)
                            if d:
                                sc.sub.run(d, rng=rr)
                            sc.clear_q = 0.0 if cond == "ring" else q0
                            if cond in custom:
                                sc._gap_mu = custom[cond]
                            sc.organism.phys = replace(phys, clamp_strength=phys.clamp_strength * strength)
                            try:
                                a = sc.present(world.cue_codes[c], half[c], learn=False, rng=rr)[1]
                            finally:
                                sc.clear_q, sc.organism.phys, sc._gap_mu = q0, phys, gap_mu
                            rows.append({"strength": strength, "cond": cond, "delay": d, "prime": prime, "cue": int(c),
                                         "correct": int(a == world.rule[c])})
    return {"seed": seed, "frozen_accuracy": base, "usable_cues": len(usable), "rows": rows}


def report(results):
    lines = ["frozen A12 accuracy (the organism's own evaluation): " +
             "  ".join(f"{res['seed']} {res['frozen_accuracy']:.2f} ({res['usable_cues']} cues with both partners)"
                       for res in results)]
    for strength in STRENGTHS:
        for cond in RUN_CONDS:
            lines.append(f"probe clamp x{strength}, '{cond}':  delay: reawakening own-same, mouth same-diff "
                         f"[P own, same, diff]")
            for d in DELAYS:
                g = lambda p: np.array([x["correct"] for res in results for x in res["rows"] if x["strength"] == strength
                                        and x["cond"] == cond and x["delay"] == d and x["prime"] == p], float)
                po, ps, pd = g("own"), g("same"), g("diff")
                se = lambda a, b: np.sqrt(a.var() / len(a) + b.var() / len(b))
                lines.append(f"  {d:5d}: {po.mean() - ps.mean():+.3f} +- {se(po, ps):.3f}   {ps.mean() - pd.mean():+.3f} "
                             f"+- {se(ps, pd):.3f}   [{po.mean():.2f}, {ps.mean():.2f}, {pd.mean():.2f}]")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="101,102")
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--delays", default="", help="version 4: e.g. 0,1000,3000,10000,30000,100000")
    ap.add_argument("--strengths", default="")
    ap.add_argument("--conds", default="", help="among ring, clear, P, H, PHL")
    a = ap.parse_args()
    global DELAYS, STRENGTHS, RUN_CONDS
    if a.delays:
        DELAYS = tuple(int(x) for x in a.delays.split(","))
    if a.strengths:
        STRENGTHS = tuple(float(x) for x in a.strengths.split(","))
    if a.conds:
        RUN_CONDS = tuple(a.conds.split(","))
    results = [run_seed(int(s)) for s in a.seeds.split(",")]
    os.makedirs(a.out, exist_ok=True)
    json.dump(results, open(os.path.join(a.out, "priming.json"), "w"))
    text = report(results)
    open(os.path.join(a.out, "report.txt"), "w").write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
