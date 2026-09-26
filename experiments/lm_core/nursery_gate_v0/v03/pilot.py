#!/usr/bin/env python3
"""DEVELOPMENT pilot for organism v0.3 (unregistered, creditless). Dev seeds 101-102 only; the registered
seeds (1-5) are never touched here.

Purpose: choose the shared learning rate eta and the hidden-population initial coupling scale before freezing
the registered Gate run. Rule, fixed before running: choose (eta, init_scale) maximizing the mean final A
accuracy (native learner, A-only, 96 episodes per cue) over all six bodies and both dev seeds; flat bodies do
not depend on init_scale. The training budget (96 episodes per cue for A and for B) is fixed in advance.
"""
import itertools
import json
import multiprocessing as mp
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.dirname(HERE))

from gate import BODIES, run_job  # noqa: E402

ETAS = (0.05, 0.2, 0.5)
SCALES = (0.1, 0.25, 0.5)
SEEDS = (101, 102)
PER_CUE = 96


def main(out):
    jobs = []
    for eta, s in itertools.product(ETAS, SCALES):
        for b in BODIES:
            if b.startswith("flat") and s != SCALES[0]:
                continue
            for seed in SEEDS:
                jobs.append((b, "native", seed, eta, PER_CUE, True, s))
    jobs.sort(key=lambda j: not j[0].startswith("flat"), reverse=True)
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            rows.append(row)
            print(json.dumps({"body": row["body"], "seed": row["seed"], "eta": row["eta"],
                              "scale": row["init_scale"], "A": row["A_after_A"], "secs": secs}),
                  flush=True)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({"jobs": jobs, "rows": rows}, open(out, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main(sys.argv[1])
