#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC diagnostic for the adversarial review of thermo.md. NOT preregistered.
NOT part of the frozen stage-1 run. Tunes nothing. Scores nothing (no val, no test item is touched).

Question: thermo.md section 5 (D2) measured, on T1 only, that at the trained state the parameter
updates cause ~4.7% of A1_replica's heat (the rest is paid by a parameter-frozen copy fed the same
samples with common random numbers). thermo.md then uses "~95% of the heat is data injection" when
reading rule 5 on all three tasks and in the Goldt-Seifert section. This script repeats the same
counterfactual on T2 and T3 (and T1 for comparability) at each task's FROZEN selected A1_replica
hyperparameters (read from the frozen JSON, not chosen here).

Differences from diag_thermo_posthoc.py: the counterfactual blocks are always taken from the train
stream (checkpoints 0, 300, 1000, 2000, 2700), so no fresh world draws are made. In T3 the task's
`world` is the held-out (test) world, so fresh draws would have fed test-distribution combinations.

negloop is imported read-only. <= 4 worker processes. Writes only
results/analysis/review_thermo_d2_t2t3.json.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import copy  # noqa: E402
import glob  # noqa: E402
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402
import multiprocessing as mp  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(os.path.dirname(HERE))
if PKG not in sys.path:
    sys.path.insert(0, PKG)

from negloop.learners import ARMS  # noqa: E402
from negloop.world import make_task  # noqa: E402

TASK_SEED = 0
SEEDS = (0, 1, 2)
M_BLOCK = 300
CHECKPOINTS = (0, 300, 1000, 2000, 2700)
MAIN = os.path.join(os.path.dirname(HERE), "stage1_main")


def frozen(task):
    f = sorted(glob.glob(os.path.join(MAIN, f"stage1_{task}_*_[0-9][0-9][0-9][0-9][0-9][0-9].json")))
    assert len(f) == 1, f
    return f[0], json.load(open(f[0]))


def led(lrn):
    d = lrn.ledger.as_dict()
    return {k: d[k] for k in ("Q_bath", "W_param", "W_clamp", "dU_total")} | {
        "Q_by_tag": dict(d["Q_by_tag"])}


def job(args):
    task_name, hp, seed = args
    t0 = time.perf_counter()
    T = make_task(task_name, None, TASK_SEED)
    stream = T["train_stream"]
    lrn = ARMS["A1_replica"](int(T["n_vis"]), dict(hp), int(seed))
    rows, i = [], 0
    for n in CHECKPOINTS:
        while i < n:
            lrn.observe(np.asarray(stream[i], dtype=float))
            i += 1
        block = stream[n:n + M_BLOCK]
        on = copy.deepcopy(lrn)
        off = copy.deepcopy(lrn)
        off._update = lambda sc, sf: None          # parameters never change in this copy
        res = {}
        for name, L in (("on", on), ("frozen", off)):
            b0 = led(L)
            for x in block:
                L.observe(np.asarray(x, dtype=float))
            b1 = led(L)
            res[name] = {k: b1[k] - b0[k] for k in ("Q_bath", "W_param", "W_clamp", "dU_total")}
            res[name]["Q_by_tag"] = {t: b1["Q_by_tag"].get(t, 0.0) - b0["Q_by_tag"].get(t, 0.0)
                                     for t in b1["Q_by_tag"]}
        rows.append({"checkpoint": n, "on": res["on"], "frozen": res["frozen"],
                     "share_caused_by_updates": (res["on"]["Q_bath"] - res["frozen"]["Q_bath"])
                     / res["on"]["Q_bath"]})
    while i < len(stream):
        lrn.observe(np.asarray(stream[i], dtype=float))
        i += 1
    return {"task": task_name, "seed": seed, "hp": hp, "rows": rows,
            "Q_full_stream": led(lrn)["Q_bath"], "wall_s": time.perf_counter() - t0}


def main():
    jobs, frozen_q, hps = [], {}, {}
    for tname in ("T1", "T2", "T3"):
        f, d = frozen(tname)
        hp = d["arms"]["A1_replica"]["selection"]["selected_hp"]
        hps[tname] = {"hp": hp, "cand": d["arms"]["A1_replica"]["selection"].get("selected_cand_idx"),
                      "file": f}
        frozen_q[tname] = {r["seed"]: r["thermo_full"]["Q_bath"]
                           for r in d["arms"]["A1_replica"]["per_seed"]}
        for s in SEEDS:
            jobs.append((tname, hp, s))
    t0 = time.time()
    out = {"label": "EXPLORATORY / POST-HOC review diagnostic (not preregistered; train stream only; "
                    "no val/test scoring)", "checkpoints": CHECKPOINTS, "block": M_BLOCK,
           "selected": hps, "results": []}
    ctx = mp.get_context("spawn")
    with ProcessPoolExecutor(max_workers=4, mp_context=ctx) as ex:
        for r in ex.map(job, jobs):
            r["Q_frozen_run"] = frozen_q[r["task"]][r["seed"]]
            r["repro_abs_diff"] = abs(r["Q_full_stream"] - r["Q_frozen_run"])
            out["results"].append(r)
            print(json.dumps({"task": r["task"], "seed": r["seed"],
                              "shares": [round(x["share_caused_by_updates"], 4) for x in r["rows"]],
                              "repro_abs_diff": r["repro_abs_diff"], "wall_s": round(r["wall_s"], 1)}),
                  flush=True)
    summ = {}
    for tname in ("T1", "T2", "T3"):
        rr = [r for r in out["results"] if r["task"] == tname]
        summ[tname] = {}
        for k, n in enumerate(CHECKPOINTS):
            sh = np.array([r["rows"][k]["share_caused_by_updates"] for r in rr])
            wc_on = np.mean([r["rows"][k]["on"]["W_clamp"] for r in rr])
            wc_off = np.mean([r["rows"][k]["frozen"]["W_clamp"] for r in rr])
            wp_on = np.mean([r["rows"][k]["on"]["W_param"] for r in rr])
            q_on = np.mean([r["rows"][k]["on"]["Q_bath"] for r in rr])
            q_off = np.mean([r["rows"][k]["frozen"]["Q_bath"] for r in rr])
            summ[tname][n] = {"share_mean": float(sh.mean()), "share_sd": float(sh.std(ddof=1)),
                              "per_seed": sh.tolist(), "Q_on": q_on, "Q_frozen": q_off,
                              "W_clamp_on": wc_on, "W_clamp_frozen": wc_off, "W_param_on": wp_on}
    out["summary"] = summ
    out["wall_s_total"] = time.time() - t0
    with open(os.path.join(HERE, "review_thermo_d2_t2t3.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    for tname, s in summ.items():
        print(tname, hps[tname]["hp"], {n: f"{v['share_mean']:+.3f}±{v['share_sd']:.3f}" for n, v in s.items()})
    print("total wall", out["wall_s_total"])


if __name__ == "__main__":
    main()
