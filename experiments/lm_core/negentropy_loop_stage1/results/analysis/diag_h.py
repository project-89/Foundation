#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (not preregistered). H_native_clr at the program's canonical radius
r* = 6.92 (lam = 1/6.92), which none of H's 4 drawn candidates in the frozen run contained (they
had r = 4.6 three times and r = 13.84 once). Pre-declared configs, eta 0.02, n_hid 12,
init_scale 0.1 and 0.5; one select-kind run (val) + finals on seeds 0..2 (test) per task, with
the runner's protocol. Nothing is chosen on test. Writes diag_H.json / diag_H_items.npz. <= 4 procs.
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

R_STAR = 6.92
CFGS = {f"rstar_init{s}": {"eta": 0.02, "lam": 1.0 / R_STAR, "n_hid": 12, "init_scale": s}
        for s in (0.1, 0.5)}


def _run(a):
    import run_stage1
    name, t, kind, seed, hp = a
    j = {"kind": kind, "arm": "H_native_clr", "hp": hp, "learner_seed": seed, "task": t,
         "task_spec": {"name": t, "cfg": {"n_train": 3000}, "seed": 0}, "extra_cfg": None,
         "nulls": False, "null_draws": 0, "untrained": kind == "final"}
    return name, t, kind, seed, run_stage1.run_job(j)


def main():
    import run_stage1
    items = [(n, t, k, s, hp) for t in ("T1", "T2", "T3") for n, hp in CFGS.items()
             for k, s in [("select", 1000)] + [("final", s) for s in range(3)]]
    rows, per_item = [], {}
    with ProcessPoolExecutor(max_workers=4, mp_context=mp.get_context("spawn")) as ex:
        for n, t, k, s, r in ex.map(_run, items):
            for lab, v in (r.pop("_items", None) or {}).items():
                per_item[f"H_{n}/{t}/ts0/seed{s}/{lab}"] = np.asarray(v, dtype=np.float32)
            rows.append(run_stage1.sanitize({"cfg": n, "task": t, "kind": k, "seed": s, "hp": r.get("hp"),
                                             "val_score": r.get("val_score"), "test": r.get("test"),
                                             "untrained_test": r.get("untrained_test"),
                                             "eval_points": r.get("eval_points"),
                                             "thermo": r.get("thermo"), "error": r.get("error")}))
            sc = r.get("val_score") if k == "select" else (r.get("test") or {}).get("bits")
            print(n, t, k, s, sc, r.get("error"), flush=True)
    with open(os.path.join(HERE, "diag_H.json"), "w") as f:
        json.dump({"label": "EXPLORATORY/POST-HOC (not preregistered)", "doc": __doc__, "rows": rows}, f, indent=1)
    np.savez_compressed(os.path.join(HERE, "diag_H_items.npz"), **per_item)


if __name__ == "__main__":
    main()
