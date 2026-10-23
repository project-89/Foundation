#!/usr/bin/env python3
"""RESONANT_ORGANISM test 1, the PRIMING CURVE (DESIGN 11.56; dev seeds, no claim). Does a memory that was ringing a
moment ago re-light faster under a weak, partial cue, and how does that fade with the delay?

The organism: IW (FEMSG + lit-only inhibition + the between-item clear; no screen, so every race is the physics'),
16 registers, width 16, trained on A12 by reward (96 presentations per cue). Then, for each cue c and delay d:
  1. a clean start: the organism's own gap with the clear (sc.gap steps);
  2. the PRIME: c (primed) or another cue c' (control), full cue at full clamp, one window, every register racing;
  3. the DELAY: d free steps; condition 'ring' leaves the substrate alone, condition 'clear' applies the organism's
     between-item clear for the first min(d, gap) steps, as it does before every presentation;
  4. the PROBE: c at a fraction of the clamp on a fixed half of the sites, 400 steps recorded every 4.
Read from the probe: the step at which c's own register first lights (power above the lit threshold theta; 400 if
never), and whether it is the most powerful register at the end (the probe recalls c). The priming effect is primed
minus control. The owner of c is the register most powerful at the end of a full-cue window (the mode of 3).
Expectation (MemoryKernel, 11.13-11.17): in 'ring' an effect fading within about 5 time units (500 steps), roughly
exponentially; in 'clear' little or none. A power law needs the slow bank (RESONANT_ORGANISM.md), not built.
usage: diag_priming.py [--seeds 101,102] [--out DIR]"""

from __future__ import annotations

import os

os.environ.setdefault("NURSERY_KERNEL", "1")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
from collections import Counter  # noqa: E402
from dataclasses import replace  # noqa: E402

import numpy as np  # noqa: E402

import gate_life as GL  # noqa: E402
import test_minimal_scaffold as T  # noqa: E402
from physical_filing import VIS  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

ARM = "lv-resC-cal-L4-MV583-FEMSGIW"
DELAYS = (0, 25, 50, 100, 200, 400, 800, 1600, 3200)
STRENGTHS = (0.2, 0.4)          # the probe's clamp, as a fraction of the organism's
PROBE, REC, REPS = 400, 4, 3
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d275_priming")


def powers(sc, w):
    R = sc.n_registers
    return (np.abs(w[..., VIS:]) ** 2).reshape(*w.shape[:-1], R, -1).sum(axis=-1)


def window(sc, phases, mask, steps, rng, record=0, scale=1.0, mu=None):
    org, phys = sc.organism, sc.organism.phys
    org.phys = replace(phys, clamp_strength=phys.clamp_strength * scale)
    try:
        return sc.sub.run(steps, phases[None, :], mask[None, :], mu_extra=mu, rng=rng, record_every=record)
    finally:
        org.phys = phys


def run_seed(seed):
    world = make_bandit_world(seed, n_ladder_max=96)
    sc = T.make(seed, ARM, world, 12)
    GL.train(sc, world, world.cues("A12"), 96, np.random.default_rng([seed, 7, 12]), "bandit")
    cues = list(world.cues("A12"))
    full = np.ones(world.cue_codes.shape[1], dtype=bool)
    rng = np.random.default_rng([seed, 31])
    owner = {}
    for c in cues:
        wins = []
        for _ in range(3):
            sc.sub.run(sc.gap, mu_extra=sc._gap_mu(), rng=rng)
            window(sc, world.cue_codes[c], full, sc.window, rng)
            wins.append(int(np.argmax(powers(sc, sc.sub.w)[0])))
        owner[c] = Counter(wins).most_common(1)[0][0]
    half = {c: np.random.default_rng([seed, 41, c]).permutation(len(full)) < len(full) // 2 for c in cues}
    rows = []
    for strength in STRENGTHS:
        for cond in ("ring", "clear"):
            for d in DELAYS:
                for prime in ("primed", "control"):
                    for c in cues:
                        other = cues[(cues.index(c) + 1) % len(cues)]
                        for r in range(REPS):
                            rr = np.random.default_rng([seed, 53, int(strength * 10), cond == "clear", d,
                                                        prime == "primed", c, r])
                            sc.sub.run(sc.gap, mu_extra=sc._gap_mu(), rng=rr)
                            window(sc, world.cue_codes[c if prime == "primed" else other], full, sc.window, rr)
                            if d:
                                k = min(d, sc.gap) if cond == "clear" else 0
                                if k:
                                    sc.sub.run(k, mu_extra=sc._gap_mu(), rng=rr)
                                if d - k:
                                    sc.sub.run(d - k, rng=rr)
                            rec = window(sc, world.cue_codes[c], half[c], PROBE, rr, record=REC, scale=strength)
                            A = powers(sc, rec)[:, 0, :]                     # (records, registers)
                            lit = np.flatnonzero(A[:, owner[c]] > sc.sub.theta)
                            rows.append({"strength": strength, "cond": cond, "delay": d, "prime": prime, "cue": int(c),
                                         "t_light": int((lit[0] + 1) * REC) if len(lit) else PROBE,
                                         "recall": int(np.argmax(A[-1]) == owner[c])})
    return {"seed": seed, "owners": {int(k): v for k, v in owner.items()}, "rows": rows}


def report(results):
    lines = []
    for strength in STRENGTHS:
        for cond in ("ring", "clear"):
            lines.append(f"probe clamp x{strength}, delay condition '{cond}':  delay (steps): priming of the step to "
                         f"light [primed vs control], recall primed / control")
            for d in DELAYS:
                g = lambda p, key: np.array([x[key] for res in results for x in res["rows"] if x["strength"] == strength
                                             and x["cond"] == cond and x["delay"] == d and x["prime"] == p], float)
                tp, tc, rp, rc = g("primed", "t_light"), g("control", "t_light"), g("primed", "recall"), g("control", "recall")
                eff = tc.mean() - tp.mean()
                se = np.sqrt(tp.var() / len(tp) + tc.var() / len(tc))
                lines.append(f"  {d:5d}: {eff:+7.1f} +- {se:4.1f} steps  [{tp.mean():6.1f} vs {tc.mean():6.1f}]   "
                             f"recall {rp.mean():.2f} / {rc.mean():.2f}")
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
