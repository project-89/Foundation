#!/usr/bin/env python3
"""Does the merge do what it should, over a whole run? (DESIGN 11.31; held-out seeds 201-208; no learning outcome.)

derive_merge_census.py set THETA_MERGE from snapshots. A running organism checks every pair before every search, so a
pair of registers holding different cues has many chances to cross the boundary. Here the merging arms train A6 then
B6 (the derive_*.py stream) with every accepted presentation logged against its cue (the census), and every merge is
logged with both registers' majority cues and purities. Reported per arm: merges, merges joining two registers whose
majority cues DIFFER (false merges), and registers carved at the end of A and of B against the arm without merging.
Expected, stated before the run: no false merge in at least 15 of the 16 runs, and fewer carved registers than the
twin at the end of A. (Result for -FM/-FEM: 15/16 runs with none, but only 1.5 merges per run.)
--arms co: the co-recognition arms -FC/-FEC (_CoRecognitionMerge). Expected, stated before that run: at most 1 false
merge per arm over its 8 runs, at least 3 merges per run on average, and a mean of at most 7.5 carved registers at the
end of A.
usage: derive_merge_check.py [--workers 8] [--arms overlap|co]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
from collections import Counter, defaultdict  # noqa: E402

import numpy as np  # noqa: E402

import test_minimal_scaffold as T  # noqa: E402

SEEDS = tuple(range(201, 209))
ARMS = {"lv-resC-cal-L4-MV583-FM": "lv-resC-cal-L4-MV583-F", "lv-resC-cal-L4-MV583-FEM": "lv-resC-cal-L4-MV583-FE"}
OUT = os.path.join(T.ROOT, "v09", "artifacts", "v014_dev", "d249_merge", "derive_merge_check.json")


def job(args):
    seed, arm = args
    world = T.make_bandit_world(seed)
    sc = T.make(seed, arm, world)
    census = defaultdict(Counter)
    merges = []
    base_find, base_merge = sc.find_or_assign_register, getattr(sc, "_merge_pair", None)

    def logged(cue, mask, learn=True, rng=None):
        win = base_find(cue, mask, learn, rng)
        if learn and sc._accepted:
            census[win][sc._cue_id] += 1
        return win

    def logged_merge(s, d):
        maj = {m: (census[m].most_common(1)[0] if census[m] else (None, 0)) for m in (s, d)}
        pur = {m: maj[m][1] / max(sum(census[m].values()), 1) for m in (s, d)}
        merges.append({"survivor": s, "freed": d, "cues": [maj[s][0], maj[d][0]], "purity": [pur[s], pur[d]],
                       "n": [int(sc.n_acc[s]), int(sc.n_acc[d])], "phase": sc._phase})
        base_merge(s, d)
        census[s].update(census.pop(d, Counter()))
    sc.find_or_assign_register = logged
    if base_merge is not None:
        sc._merge_pair = logged_merge
    rng = np.random.default_rng([seed, 7])
    out = {"seed": seed, "arm": arm}
    for which in ("A", "B"):
        sc._phase = which
        order = [c for c in world.cues(which) for _ in range(T.CFG["per_cue"])]
        rng.shuffle(order)
        for c in order:
            sc._cue_id = int(c)
            noisy, mask = world.present(c, rng, 1)
            truth = world.rule[c]
            T.episode(sc, noisy[0], mask[0], lambda a, t=truth: (float(a == t), sc.codes[t]))
        out[f"carved_{which}"] = int(sc.carved.sum())
    out["merges"] = merges
    return out


def main():
    global ARMS, OUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--arms", default="overlap", choices=("overlap", "co"))
    a = ap.parse_args()
    if a.arms == "co":
        ARMS = {"lv-resC-cal-L4-MV583-FC": "lv-resC-cal-L4-MV583-F", "lv-resC-cal-L4-MV583-FEC": "lv-resC-cal-L4-MV583-FE"}
        OUT = OUT.replace(".json", "_co.json")
    jobs = [(s, arm) for arm in list(ARMS) + list(ARMS.values()) for s in SEEDS]
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = list(pool.imap_unordered(job, jobs))
    res.sort(key=lambda r: (r["arm"], r["seed"]))
    by = {(r["arm"], r["seed"]): r for r in res}
    for arm, twin in ARMS.items():
        rows = [by[(arm, s)] for s in SEEDS]
        false = [sum(m["cues"][0] != m["cues"][1] for m in r["merges"]) for r in rows]
        print(f"{arm}: merges {[len(r['merges']) for r in rows]}; false merges {false} (runs with none: "
              f"{sum(f == 0 for f in false)}/8); carved end of A {[r['carved_A'] for r in rows]} vs twin "
              f"{[by[(twin, s)]['carved_A'] for s in SEEDS]}; end of B {[r['carved_B'] for r in rows]} vs twin "
              f"{[by[(twin, s)]['carved_B'] for s in SEEDS]}")
    json.dump(res, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()
