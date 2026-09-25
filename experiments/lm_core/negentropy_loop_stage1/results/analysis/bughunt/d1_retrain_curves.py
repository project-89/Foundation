#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (bug hunt). Not part of the frozen stage-1 run.

d1: retrain A1_replica (or another oscillator/Gaussian arm) with the run's code, a given hp and
learner seed, on the task's train stream, optionally EXTENDED with fresh samples from the same
training world (exploratory: tests whether learning has saturated at 3000 samples).
  * reproduction check: at n = 3000 with the SELECTED hp and learner seed 0 the test score must
    equal the frozen per-seed JSON value (same code path, same predict rng); this is the only
    use of the test split.
  * learning curve: VAL bits at checkpoints (T3: in-distribution val AND the diagnostics-only
    val_heldout; T2: every world's val set at the checkpoints).
  * saves the parameters at each checkpoint (and the learner at n = 3000) for d2-d5.
usage: d1_retrain_curves.py TASK TAG [--arm A1_replica] [--hp JSON] [--seed 0] [--extend 6000]
"""
import argparse
import json
import sys

import numpy as np

import common as C
from negloop.body import copy_params

ap = argparse.ArgumentParser()
ap.add_argument("task")
ap.add_argument("tag")
ap.add_argument("--arm", default="A1_replica")
ap.add_argument("--hp", default=None)
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--extend", type=int, default=0)
ap.add_argument("--checkpoints", default="250,500,1000,1500,2000,3000")
ap.add_argument("--no-test", action="store_true")
ap.add_argument("--train-world", default=None, help="T3 only: 'factorized' trains on all 16 combos")
args = ap.parse_args()

tk = C.task(args.task)
hp = json.loads(args.hp) if args.hp else dict(C.SEL[args.task])
cls = C.ARMS[args.arm]
lrn = cls(tk["n_vis"], dict(hp), args.seed)
stream = tk["train_stream"]
if args.train_world:
    w = tk["worlds"][args.train_world]
    stream = w.sample(3000, np.random.default_rng(np.random.SeedSequence([0, 77])))
if args.extend:
    wname = {"T1": "T1", "T3": args.train_world or "train"}[args.task]
    w = tk["worlds"][wname]
    more = w.sample(args.extend, np.random.default_rng(np.random.SeedSequence([0, 99])))
    stream = np.concatenate([stream, more])
cps = sorted(set(int(c) for c in args.checkpoints.split(",")) | ({len(stream)} if args.extend else set()))
cps = [c for c in cps if c <= len(stream)]
T = C.Timer()
out = {"task": args.task, "arm": args.arm, "hp": hp, "seed": args.seed, "n_stream": len(stream),
       "train_world": args.train_world, "curve": []}
snaps = {}
n_bins = tk["n_bins"]


def evalset(eset, prior):
    if hasattr(lrn, "body") and args.arm != "C_gaussian_twin":
        s, probs = C.bits_params(lrn.body.params, tk["n_vis"], eset, prior, n_bins, C.rng_val(0))
    else:
        cue, mask, tg = eset
        probs = lrn.predict(cue, mask, n_bins, C.rng_val(0))
        s = C.info_summary(probs, tg, prior)
    return {"bits": s["bits"], "se": s["se"], "per_coord": s["per_coord"]}


i = 0
for cp in cps:
    while i < cp:
        lrn.observe(np.asarray(stream[i], dtype=float))
        i += 1
    row = {"n": cp, "t": T()}
    if args.task == "T2":
        for wname in ("A", "B", "Aprime"):
            row["val_" + wname] = evalset(tk["val_sets"][wname], tk["priors"][wname])
    else:
        row["val"] = evalset(tk["val"], tk["prior"])
        if args.task == "T3":
            row["val_heldout"] = evalset(tk["val_heldout"], tk["prior"])
    if hasattr(lrn, "body") and args.arm != "C_gaussian_twin":
        p = lrn.body.params
        row["max_abs"] = {k: float(np.max(np.abs(v))) for k, v in p.items() if v is not None}
        row["fro"] = {k: float(np.linalg.norm(v)) for k, v in p.items() if v is not None}
        snaps[cp] = copy_params(p)
    out["curve"].append(row)
    print(json.dumps({k: (v if not isinstance(v, dict) or "bits" not in v else round(v["bits"], 4))
                      for k, v in row.items() if k not in ("fro",)}), flush=True)
    if cp == 3000 and not args.no_test and args.train_world is None:
        # reproduction check against the frozen JSON (same rng as run_stage1.rng_test(0, seed))
        cue, mask, tg = tk["test"]
        probs = lrn.predict(cue, mask, n_bins, C.rng_test(0, args.seed))
        s = C.info_summary(probs, tg, tk["prior"])
        out["test_at_3000"] = {"bits": s["bits"], "se": s["se"], "per_coord": s["per_coord"]}
        print("TEST@3000 (reproduction check)", s["bits"], flush=True)
        if hasattr(lrn, "body"):
            C.save(f"learner_{args.task}_{args.tag}.pkl", lrn)
out["wall_s"] = T()
if snaps:
    C.save(f"params_{args.task}_{args.tag}.pkl", snaps)
C.dump_json(f"d1_{args.task}_{args.tag}.json", out)
print("done", T())
