#!/usr/bin/env python3
"""Vigilance for CRM keys under W1 cue noise, calibrated without learning (d237 pre-registration, DESIGN 11.19).

The W1 search accepts a carved winner iff key_match(cue, its key) >= vigilance (0.5 in learners_w1). A d237 smoke run
(per_cue 3) carved 9-10 registers for 6 cues: a young key often fails its own cue's next presentation, so the search
recruits a duplicate register. As DESIGN 11.3 did for the prototype table, measure the match distributions from the
physics alone, with no writes other than the key itself and no learning outcome:

  on the W1 body (seeds 201-208, held out from the dev seeds), for each of 6 cues: present it n times (W1 cue noise,
  settle-and-read with every register excitable), let the competition pick the winner on the first presentation, and
  form that register's CRM key from the n settles (learners_w1.crm_key's running mean, row norm 4 init_ph);
  then present the SAME cue 24 more times and every OTHER cue 8 times, and record key_match of each fresh presentation
  against the key. n = 1, 2, 4, 8, 16.
Rule (declared before any d237 learning run): vigilance_cal = the midpoint between the 5th percentile of own-cue
matches of 1-presentation keys and the 99th percentile of other-cue matches of 16-presentation keys, so that a young
register usually recognizes its own cue and a mature register rarely accepts a different one.
usage: calibrate_vigilance.py [--workers 6]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]

NS = (1, 2, 4, 8, 16)
OUT = os.path.join(ROOT, "v09", "artifacts", "v014_dev", "d237_filing")


def job(seed):
    from minimal_scaffold import W1_BODY
    from physical_filing import SRAddressC
    from w1.organism_w1 import Body, Organism
    from world1 import make_bandit_world
    world = make_bandit_world(seed)
    org = Organism.grow(Body(**W1_BODY), [seed, 101], [seed, 202, 0])
    C_birth = org.C.copy()
    rng = np.random.default_rng([seed, 11])
    cues = world.cues("A")
    own = {n: [] for n in NS}
    other = {n: [] for n in NS}
    for c in cues:
        for n in NS:
            org.C = C_birth.copy()
            sc = SRAddressC(organism=org, codes=world.action_codes)
            regs = sc._registers()
            x, m = world.present(c, rng, n)
            w, rec = sc._compete(x[:1], m[:1], np.zeros(org.N), rng, True)
            win = sc._winner(rec)
            sc._crm(rec, regs[win], win)
            for i in range(1, n):
                _, rec = sc._compete(x[i:i + 1], m[i:i + 1], np.zeros(org.N), rng, True)
                sc._crm(rec, regs[win], win)
            y, my = world.present(c, rng, 24)
            own[n] += [sc.key_match(y[k], my[k], regs[win]) for k in range(24)]
            for d in cues:
                if d != c:
                    z, mz = world.present(d, rng, 8)
                    other[n] += [sc.key_match(z[k], mz[k], regs[win]) for k in range(8)]
    return {"seed": seed, "own": own, "other": other}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    with mp.get_context("spawn").Pool(min(a.workers, 8)) as pool:
        rows = pool.map(job, range(201, 209))
    summary = {}
    for n in NS:
        o = np.concatenate([r["own"][n] for r in rows])
        x = np.concatenate([r["other"][n] for r in rows])
        summary[n] = {"own_p05": float(np.percentile(o, 5)), "own_p50": float(np.median(o)),
                      "other_p50": float(np.median(x)), "other_p99": float(np.percentile(x, 99)),
                      "own_below_0.5": float(np.mean(o < 0.5)), "other_above_0.5": float(np.mean(x >= 0.5))}
        s = summary[n]
        print(f"n {n:2d}: own match p05 {s['own_p05']:.3f} median {s['own_p50']:.3f} (below 0.5: {s['own_below_0.5']:.2f})"
              f" | other median {s['other_p50']:.3f} p99 {s['other_p99']:.3f} (at or above 0.5: {s['other_above_0.5']:.3f})")
    cal = 0.5 * (summary[1]["own_p05"] + summary[16]["other_p99"])
    o1 = np.concatenate([r["own"][1] for r in rows])
    x16 = np.concatenate([r["other"][16] for r in rows])
    print(f"vigilance_cal = midpoint(own p05 at n 1, other p99 at n 16) = {cal:.3f}: own n=1 below it "
          f"{np.mean(o1 < cal):.3f}, other n=16 at or above it {np.mean(x16 >= cal):.4f}")
    with open(os.path.join(OUT, "calibrate_vigilance.json"), "w") as f:
        json.dump({"summary": summary, "vigilance_cal": cal, "seeds": list(range(201, 209))}, f, indent=1)


if __name__ == "__main__":
    main()
