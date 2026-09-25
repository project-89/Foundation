#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (adversarial review of fairness.md; NOT preregistered, NOT a verdict source).

Question: fairness.md charges A1 "8 bits per parameter" to argue A1 beats byte-matched F by
0.18-0.47 bits, but A1 at 8-bit precision was never run. This script measures it.

Protocol, fixed before any result of this script existed:
  * Retrain A1_replica with the frozen code (negloop imported read-only, no bytecode), the frozen
    selected hp per task (T1/T3: cand 39, 342 params; T2: cand 1, 156 params) and also T2 cand 39,
    learner seeds 0..2, full 3000-sample stream, exactly as bughunt/d1_retrain_curves.py does.
  * Reproduction check: unquantised test bits must equal the frozen per-seed value (same predict rng
    run_stage1.rng_test(0, seed)).
  * Quantise the trained parameters: per-tensor symmetric uniform, b bits (b = 8 is the declared
    readout; 6 and 4 are reported as a curve), tensors = K upper triangle, L upper triangle, Re h,
    Im h; scale = max|x| / (2^(b-1) - 1) stored as one float per tensor (4 floats, not counted).
  * Score on TEST with the same predict rng as the frozen run. Nothing is selected on test.
  * <= 4 processes. Writes review_fairness_a1_quant.json and _items.npz here only.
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

HP = {"T1": {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5},
      "T2": {"eta": 0.005, "lam": 0.0001, "n_hid": 6, "init_scale": 0.5},
      "T2c39": {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5},
      "T3": {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5}}
BITS = (8, 6, 4)


def quantise(p, b):
    from negloop.body import copy_params
    q = copy_params(p)
    lev = 2 ** (b - 1) - 1

    def qt(x):
        m = float(np.max(np.abs(x)))
        if m == 0.0:
            return x
        s = m / lev
        return np.round(x / s) * s

    n = q["K"].shape[0]
    iu = np.triu_indices(n, 1)
    K = np.zeros_like(q["K"])
    K[iu] = qt(q["K"][iu])
    q["K"] = K + K.T
    if q.get("L") is not None:
        L = np.zeros_like(q["L"])
        L[iu] = qt(q["L"][iu])
        q["L"] = L - L.T
    if q.get("h") is not None:
        q["h"] = qt(q["h"].real) + 1j * qt(q["h"].imag)
    return q


def _run(arg):
    key, seed = arg
    import run_stage1
    from negloop.learners import ARMS
    from negloop.metrics import predictive_info_items
    from negloop.world import make_task
    t = key[:2]
    task = make_task(t, {"n_train": 3000}, 0)
    lrn = ARMS["A1_replica"](task["n_vis"], dict(HP[key]), seed)
    t0 = time.perf_counter()
    for x in task["train_stream"]:
        lrn.observe(np.asarray(x, dtype=float))
    if t == "T2":
        cue, mask, tg = task["test_sets"]["Aprime"]
        prior = task["priors"]["Aprime"]
    else:
        cue, mask, tg = task["test"]
        prior = task["prior"]
    nb = int(task["n_bins"])
    res = {"key": key, "seed": seed, "train_s": time.perf_counter() - t0, "n_params": lrn.n_params()}
    items = {}
    p0 = lrn.body.params
    for b in (None,) + BITS:
        pp = p0 if b is None else quantise(p0, b)
        probs = lrn.predict_with_params(pp, cue, mask, nb, run_stage1.rng_test(0, seed))
        it = predictive_info_items(probs, tg, prior).mean(1)
        lab = "fp64" if b is None else f"q{b}"
        items[lab] = it.astype(np.float32)
        res[lab] = float(it.mean())
        if b is not None:
            res[f"max_abs_param_err_{lab}"] = float(max(np.max(np.abs(pp["K"] - p0["K"])),
                                                        np.max(np.abs(pp["L"] - p0["L"])),
                                                        np.max(np.abs(pp["h"] - p0["h"]))))
    return res, items


def main():
    jobs = [(k, s) for k in ("T1", "T2", "T2c39", "T3") for s in range(3)]
    t0 = time.perf_counter()
    rows, per_item = [], {}
    with ProcessPoolExecutor(max_workers=4, mp_context=mp.get_context("spawn")) as ex:
        for res, items in ex.map(_run, jobs):
            rows.append(res)
            for lab, v in items.items():
                per_item[f"A1q/{res['key']}/seed{res['seed']}/{lab}"] = v
            print(f"[{time.perf_counter() - t0:6.0f}s] {res['key']} seed {res['seed']} "
                  + " ".join(f"{k} {res[k]:+.4f}" for k in ("fp64", "q8", "q6", "q4")), flush=True)
    out = {"label": "EXPLORATORY/POST-HOC (review of fairness.md; not preregistered)", "doc": __doc__,
           "rows": rows, "wall_s": time.perf_counter() - t0}
    with open(os.path.join(HERE, "review_fairness_a1_quant.json"), "w") as f:
        json.dump(out, f, indent=1)
    np.savez_compressed(os.path.join(HERE, "review_fairness_a1_quant_items.npz"), **per_item)
    print("wrote review_fairness_a1_quant.json", flush=True)


if __name__ == "__main__":
    main()
