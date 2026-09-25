#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (not preregistered). D_backprop re-selected under the runner's own
symmetric protocol, but with mask-agnostic training (mask_mode='random'), so that D gets the same
kind of val-based tuning A1 got instead of the task-mode-selected lr.

Two pre-declared candidate families per task, each selected by the runner's val criterion
(select-kind run, learner seed 1000; T2 = mean of the 4 eval-point val sets; T3 = in-distribution
val). The val-argmax candidate is the family's pick; its test score (seeds 0..2) is the reported
number. Test scores of all candidates are stored for transparency but never used for the pick.
  rand4 : the frozen run's 4 drawn D candidates (cand 9, 13, 23, 45), mask_mode='random'.
  pm3   : width matched to A1_replica's selected parameter count on that task (T1/T3: [6] = 338
          vs A1 342; T2: [3] = 185 vs A1 156), no cue-noise knowledge, lr in {3e-3, 1e-2, 3e-2},
          mask_mode='random'.
Reads nothing but the task generator; writes diag_Dsym.json / diag_Dsym_items.npz here. <= 4 procs.
"""

from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402

import numpy as np  # noqa: E402

FROZEN_D_CANDS = {9: {"hidden": [6], "lr": 0.03, "wd": 0.0, "input_noise_kappa": 8.0},
                  13: {"hidden": [12], "lr": 0.003, "wd": 0.0, "input_noise_kappa": 8.0},
                  23: {"hidden": [12], "lr": 0.03, "wd": 0.0001, "input_noise_kappa": 8.0},
                  45: {"hidden": [8, 8], "lr": 0.03, "wd": 0.0, "input_noise_kappa": 8.0}}
PM_WIDTH = {"T1": [6], "T2": [3], "T3": [6]}
EXTRA = {"mask_mode": "random"}


def fams(t):
    out = {"rand4": {f"c{i}": hp for i, hp in FROZEN_D_CANDS.items()},
           "pm3": {f"lr{lr:g}": {"hidden": PM_WIDTH[t], "lr": lr, "wd": 0.0, "input_noise_kappa": None}
                   for lr in (3e-3, 1e-2, 3e-2)}}
    return out


def _run(args):
    import run_stage1
    fam, cand, t, kind, seed, hp = args
    j = {"kind": kind, "arm": "D_backprop", "hp": hp, "learner_seed": seed, "task": t,
         "task_spec": {"name": t, "cfg": {"n_train": 3000}, "seed": 0}, "extra_cfg": EXTRA,
         "nulls": False, "null_draws": 0, "untrained": False}
    r = run_stage1.run_job(j)
    return fam, cand, t, kind, seed, r


def main():
    import run_stage1
    items = []
    for t in ("T1", "T2", "T3"):
        for fam, cands in fams(t).items():
            for cn, hp in cands.items():
                items.append((fam, cn, t, "select", 1000, hp))
                for s in range(3):
                    items.append((fam, cn, t, "final", s, hp))
    rows, per_item = [], {}
    with ProcessPoolExecutor(max_workers=4, mp_context=mp.get_context("spawn")) as ex:
        for fam, cn, t, kind, seed, r in ex.map(_run, items):
            its = r.pop("_items", None) or {}
            for lab, v in its.items():
                per_item[f"Dsym_{fam}_{cn}/{t}/ts0/seed{seed}/{lab}"] = np.asarray(v, dtype=np.float32)
            rows.append(run_stage1.sanitize({"family": fam, "cand": cn, "task": t, "kind": kind,
                                             "seed": seed, "hp": r.get("hp"), "n_params": r.get("n_params"),
                                             "val_score": r.get("val_score"), "test": r.get("test"),
                                             "eval_points": r.get("eval_points"), "error": r.get("error")}))
    picks = {}
    for t in ("T1", "T2", "T3"):
        for fam in ("rand4", "pm3"):
            sel = [r for r in rows if r["task"] == t and r["family"] == fam and r["kind"] == "select"]
            best = max(sel, key=lambda r: r["val_score"])
            fin = [r for r in rows if r["task"] == t and r["family"] == fam and r["kind"] == "final"
                   and r["cand"] == best["cand"]]
            picks[f"{t}/{fam}"] = {"picked_by_val": best["cand"], "val": best["val_score"],
                                   "n_params": best["n_params"],
                                   "test_seeds": [f["test"]["bits"] for f in sorted(fin, key=lambda f: f["seed"])],
                                   "test_mean": float(np.mean([f["test"]["bits"] for f in fin]))}
            print(t, fam, picks[f"{t}/{fam}"])
    out = {"label": "EXPLORATORY/POST-HOC (not preregistered)", "rows": rows, "picks": picks,
           "doc": __doc__}
    with open(os.path.join(HERE, "diag_Dsym.json"), "w") as f:
        json.dump(out, f, indent=1)
    np.savez_compressed(os.path.join(HERE, "diag_Dsym_items.npz"), **per_item)


if __name__ == "__main__":
    t0 = time.perf_counter()
    main()
    print(f"done {time.perf_counter() - t0:.0f}s")
