#!/usr/bin/env python3
"""Where d248's duplicates come from (a diagnosis logged AFTER d248 was scored; DESIGN 11.30; no criterion).

d248 found two-level filing carves MORE registers than MV583 (memorize 10.1 against 8.9) and exhausts all 16 in every
retain run. Hypothesis, stated after that result: under two-level filing a duplicate is by construction a gate miss
(a cue that already has a register is called new and goes straight to a spare), and the misses happen while that
register's key is young (n_acc 1-2: own-cue p05 0.306 at n = 1 against the young bar 0.401). The flat search reaches a
spare only after a rejected winner, so the same miss rarely becomes a duplicate there.

Each arm trains A6 (per_cue 24) on dev seeds 101-108 with the derive_*.py stream (rng [seed, 7], not the harness's
memorize stream). Every carving event is logged with the cue's identity. A carving for a cue that already has a
register is a duplicate; for each duplicate the ages (n_acc) and own key matches of the cue's existing registers are
recorded, and whether the cue's first competition winner was one of them.
usage: probe_d248_duplicates.py [--workers 8]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
from collections import Counter  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402

SEEDS = tuple(range(101, 109))
ARMS = ("lv-resC-cal-L4-MV583", "lv-resC-cal-L4-MV583-F")
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d248_two_level", "probe_duplicates.json")


def job(args):
    seed, arm = args
    world = T.make_bandit_world(seed)
    sc = T.make(seed, arm, world)
    regs = sc._registers()
    owner = {}                      # register -> cue it was carved for
    events = []
    base_find = sc.find_or_assign_register

    def logged(cue, mask, learn=True, rng=None, _c=None):
        carved0, n0 = sc.carved.copy(), sc.n_acc.copy()
        mine = [m for m, c in owner.items() if c == sc._cue_id]
        info = [{"n_acc": int(n0[m]), "match": round(sc.key_match(cue, mask, regs[m]), 3)} for m in mine]
        win = base_find(cue, mask, learn, rng)
        if learn and sc._accepted and not carved0[win]:
            owner[win] = sc._cue_id
            if mine:
                events.append({"cue": sc._cue_id, "existing": info, "presentation": sc._pres[sc._cue_id]})
        return win
    sc.find_or_assign_register = logged
    rng = np.random.default_rng([seed, 7])
    order = [c for c in world.cues("A") for _ in range(T.CFG["per_cue"])]
    rng.shuffle(order)
    sc._pres = Counter()
    for c in order:
        sc._cue_id = int(c)
        sc._pres[int(c)] += 1
        noisy, mask = world.present(c, rng, 1)
        truth = world.rule[c]
        T.episode(sc, noisy[0], mask[0], lambda a, t=truth: (float(a == t), sc.codes[t]))
    return {"seed": seed, "arm": arm, "carved": int(sc.carved.sum()), "duplicates": events}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    jobs = [(s, arm) for arm in ARMS for s in SEEDS]
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = list(pool.imap_unordered(job, jobs))
    res.sort(key=lambda r: (r["arm"], r["seed"]))
    for arm in ARMS:
        rows = [r for r in res if r["arm"] == arm]
        dup = [e for r in rows for e in r["duplicates"]]
        young = sum(1 for e in dup if min(x["n_acc"] for x in e["existing"]) <= 2)
        early = sum(1 for e in dup if e["presentation"] <= 4)
        print(f"{arm}: carved {[r['carved'] for r in rows]} (mean {np.mean([r['carved'] for r in rows]):.2f}); "
              f"duplicates {len(dup)}; existing register n_acc <= 2 in {young}; within a cue's first 4 presentations "
              f"{early}; existing own match median {np.median([x['match'] for e in dup for x in e['existing']]):.3f}")
    json.dump(res, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
