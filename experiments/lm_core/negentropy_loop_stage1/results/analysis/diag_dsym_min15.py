#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (not preregistered). VARIANT OF diag_dsym_min.py: identical widths / lr grid /
val-argmax pick, mask_mode='random' with n_masks_per_sample=15 (15 random masks of the CURRENT sample
per Adam step; still one pass, no replay), bracketing the 1-mask-per-sample handicap. Original doc:
Follow-up to diag_dsym.py after it showed that
mask_mode='random' gives D one softmax head per coordinate (6 heads), so widths [6] / [3] are
786 / 441 parameters, not A1-matched. The only mask-agnostic D at or below A1's parameter count
is width [2] (115*2 + 96 = 326 params; A1 T1/T3 342) or [1] (211; A1 T2 156, no smaller D exists).
Pre-declared family per task: widths {[1], [2]} x lr {3e-3, 1e-2, 3e-2}, no cue-noise knowledge,
mask_mode='random'; val-argmax pick (runner's val criterion, learner seed 1000); test on seeds 0..2.
Also a task-mode control at the same widths (mask_mode='task') to isolate the mask effect at
matched size. Writes diag_Dmin15.json / diag_Dmin15_items.npz. <= 4 procs.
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
from concurrent.futures import ProcessPoolExecutor  # noqa: E402

import numpy as np  # noqa: E402


def cands():
    return {f"w{w}_lr{lr:g}": {"hidden": [w], "lr": lr, "wd": 0.0, "input_noise_kappa": None}
            for w in (1, 2) for lr in (3e-3, 1e-2, 3e-2)}


def _run(a):
    import run_stage1
    fam, cn, t, kind, seed, hp, mode = a
    j = {"kind": kind, "arm": "D_backprop", "hp": hp, "learner_seed": seed, "task": t,
         "task_spec": {"name": t, "cfg": {"n_train": 3000}, "seed": 0},
         "extra_cfg": {"mask_mode": mode, "n_masks_per_sample": 15}, "nulls": False, "null_draws": 0, "untrained": False}
    return fam, cn, t, kind, seed, run_stage1.run_job(j)


def main():
    import run_stage1
    items = []
    for t in ("T1", "T2", "T3"):
        for fam, mode in (("min_rand15", "random"),):
            for cn, hp in cands().items():
                for k, s in [("select", 1000)] + [("final", s) for s in range(3)]:
                    items.append((fam, cn, t, k, s, hp, mode))
    rows, per_item = [], {}
    with ProcessPoolExecutor(max_workers=4, mp_context=mp.get_context("spawn")) as ex:
        for fam, cn, t, k, s, r in ex.map(_run, items):
            for lab, v in (r.pop("_items", None) or {}).items():
                per_item[f"Dmin15_{fam}_{cn}/{t}/ts0/seed{s}/{lab}"] = np.asarray(v, dtype=np.float32)
            rows.append(run_stage1.sanitize({"family": fam, "cand": cn, "task": t, "kind": k, "seed": s,
                                             "n_params": r.get("n_params"), "val_score": r.get("val_score"),
                                             "test": r.get("test"), "eval_points": r.get("eval_points"),
                                             "error": r.get("error")}))
    picks = {}
    for t in ("T1", "T2", "T3"):
        for fam in ("min_rand15",):
            for w in (1, 2):
                sel = [r for r in rows if r["task"] == t and r["family"] == fam and r["kind"] == "select"
                       and r["cand"].startswith(f"w{w}_")]
                b = max(sel, key=lambda r: r["val_score"])
                fin = sorted([r for r in rows if r["task"] == t and r["family"] == fam and r["kind"] == "final"
                              and r["cand"] == b["cand"]], key=lambda r: r["seed"])
                picks[f"{t}/{fam}/w{w}"] = {"picked_by_val": b["cand"], "val": b["val_score"],
                                            "n_params": b["n_params"],
                                            "test_seeds": [f["test"]["bits"] for f in fin],
                                            "test_mean": float(np.mean([f["test"]["bits"] for f in fin]))}
                print(t, fam, w, picks[f"{t}/{fam}/w{w}"], flush=True)
    with open(os.path.join(HERE, "diag_Dmin15.json"), "w") as f:
        json.dump({"label": "EXPLORATORY/POST-HOC (not preregistered)", "doc": __doc__,
                   "rows": rows, "picks": picks}, f, indent=1)
    np.savez_compressed(os.path.join(HERE, "diag_Dmin15_items.npz"), **per_item)


if __name__ == "__main__":
    main()
