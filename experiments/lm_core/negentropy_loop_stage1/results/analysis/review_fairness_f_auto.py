#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (adversarial review of fairness.md; NOT preregistered, NOT a verdict source).

fairness.md's 8-bit comparison gives F 57 / 26 stored samples (A1's parameter count at 1 byte each)
but runs F with its FIXED class-default bandwidth (no tuning), while A1 had its val-selected hp.
This script runs F_kv at the same capacities with F's own on-stream (prequential) bandwidth choice
('auto', the frozen default), i.e. excluding F's 3360-byte score table from the budget exactly as
A1's persistent chain state (6-9 KB) and D's Adam state are excluded.

Fixed before running: variants F_c57_auto {capacity 57}, F_c26_auto {capacity 26}; hp = the
memory-matched run's selected hp per task (same F_BASE as diag_fairness_runs.py); the runner's
own run_job ('select' seed 1000 on val, 'final' seeds 0..2 on test). Nothing is chosen on test.
negloop / run_stage1 imported read-only (no bytecode). <= 4 processes. Writes only here.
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
import time  # noqa: E402
import multiprocessing as mp  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402

import numpy as np  # noqa: E402

F_BASE = {
    "T1": {"cue_noise_kappa": None, "eviction": "fifo", "auto_decay": 0.998},
    "T2": {"cue_noise_kappa": 8.0, "eviction": "reservoir", "auto_decay": 1.0},
    "T3": {"cue_noise_kappa": None, "eviction": "fifo", "auto_decay": 0.998},
}
VARIANTS = {"F_c57_auto": {"capacity": 57}, "F_c26_auto": {"capacity": 26}}


def _run(item):
    import run_stage1
    name, t, kind, seed = item
    j = {"kind": kind, "arm": "F_kv", "hp": F_BASE[t], "learner_seed": seed, "task": t,
         "task_spec": {"name": t, "cfg": {"n_train": 3000}, "seed": 0},
         "extra_cfg": VARIANTS[name], "nulls": False, "null_draws": 0, "untrained": False}
    return name, t, kind, seed, run_stage1.run_job(j)


def main():
    import run_stage1
    items = [(n, t, k, s) for n in VARIANTS for t in ("T1", "T2", "T3")
             for k, s in [("select", 1000)] + [("final", s) for s in range(3)]]
    t0 = time.perf_counter()
    rows, per_item = [], {}
    with ProcessPoolExecutor(max_workers=4, mp_context=mp.get_context("spawn")) as ex:
        for name, t, k, s, r in ex.map(_run, items):
            for lab, v in (r.pop("_items", None) or {}).items():
                per_item[f"{name}/{t}/ts0/seed{s}/{lab}"] = np.asarray(v, dtype=np.float32)
            rows.append(run_stage1.sanitize({"variant": name, "task": t, "kind": k, "seed": s,
                                             "n_params": r.get("n_params"),
                                             "memory_bytes": r.get("memory_bytes"),
                                             "val_score": r.get("val_score"), "test": r.get("test"),
                                             "error": r.get("error")}))
            sc = r.get("val_score") if k == "select" else (r.get("test") or {}).get("bits")
            print(f"[{time.perf_counter() - t0:6.0f}s] {name} {t} {k} {s} "
                  f"{'ERR ' + str(r.get('error')) if r.get('error') else f'{sc:+.4f}'} "
                  f"mem {r.get('memory_bytes')}", flush=True)
    with open(os.path.join(HERE, "review_fairness_f_auto.json"), "w") as f:
        json.dump({"label": "EXPLORATORY/POST-HOC (review of fairness.md; not preregistered)",
                   "doc": __doc__, "rows": rows, "wall_s": time.perf_counter() - t0}, f, indent=1)
    np.savez_compressed(os.path.join(HERE, "review_fairness_f_auto_items.npz"), **per_item)
    print("wrote review_fairness_f_auto.json", flush=True)


if __name__ == "__main__":
    main()
