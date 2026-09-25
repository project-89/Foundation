#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC review diagnostics. NOT preregistered; cannot change any verdict.

Imports negloop read-only (no bytecode), writes only results/analysis/review/review_diag.json,
max 4 worker processes. No hyperparameter is selected: configs are the frozen selected hp.

R7a  Could rule 7's bar (test bits <= 0) have failed for a bias-free learner?  H has h == 0 by
     construction (R0(0) = 0). Train A1_replica at the frozen T1 hp with bias=False (seeds 0..2)
     and also score the frozen-hp A1 (bias=True, reproduced) with h zeroed at predict time.
     Scored on T1 val (runner rng_val) and, for reference only, T1 test (runner rng_test).
D2c  Is D2's cheap relearn-A a savings effect?  Fresh A1_replica (frozen T2 hp): B segment
     (stream 1000:2000) then the SAME 1000 fresh A samples D2 used (SeedSequence([0,77,seed])).
     Compare Q of that A segment (no prior A) with D2's relearn-A Q (prior A).
"""
import os, sys, json, time
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "1")
import glob
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
RES = os.path.join(ROOT, "results")


def frozen(t):
    return json.load(open(sorted(glob.glob(os.path.join(RES, "stage1_main", f"stage1_{t}_*[0-9].json")))[0]))


def score(lrn, eset, prior, rng, params=None):
    from negloop.metrics import predictive_info_items
    cue, mask, tg = eset
    probs = lrn.predict(cue, mask, 16, rng) if params is None else lrn.predict_with_params(params, cue, mask, 16, rng)
    return float(predictive_info_items(probs, tg, prior).mean())


def job_r7(arg):
    kind, seed, hp = arg
    sys.path.insert(0, ROOT)
    from negloop.learners import ARMS
    from negloop.world import make_task
    from negloop.body import copy_params
    t0 = time.perf_counter()
    task = make_task("T1", {"n_train": 3000}, 0)
    cfg = json.loads(json.dumps(hp))
    if kind == "biasfree":
        cfg["bias"] = False
    lrn = ARMS["A1_replica"](int(task["n_vis"]), cfg, int(seed))
    for x in task["train_stream"]:
        lrn.observe(np.asarray(x, dtype=float))
    rv = lambda: np.random.default_rng(np.random.SeedSequence([0, 5, 0]))
    rt = lambda: np.random.default_rng(np.random.SeedSequence([0, 6, int(seed), 0]))
    out = {"kind": kind, "seed": seed, "hp": cfg, "Q_bath": lrn.thermo()["Q_bath"],
           "val": score(lrn, task["val"], task["prior"], rv()),
           "test": score(lrn, task["test"], task["prior"], rt())}
    if kind == "withbias":
        p = copy_params(lrn.body.params)
        p["h"] = np.zeros_like(p["h"])
        out["val_h0"] = score(lrn, task["val"], task["prior"], rv(), params=p)
        out["test_h0"] = score(lrn, task["test"], task["prior"], rt(), params=p)
    out["secs"] = time.perf_counter() - t0
    return out


def job_d2c(arg):
    seed, hp = arg
    sys.path.insert(0, ROOT)
    from negloop.learners import ARMS
    from negloop.world import make_task
    t0 = time.perf_counter()
    task = make_task("T2", {"n_train": 3000}, 0)
    s = task["train_stream"]
    lrn = ARMS["A1_replica"](int(task["n_vis"]), json.loads(json.dumps(hp)), int(seed))
    for x in s[1000:2000]:
        lrn.observe(np.asarray(x, dtype=float))
    qB = lrn.thermo()["Q_bath"]
    fresh = task["worlds"]["A"].sample(1000, np.random.default_rng(np.random.SeedSequence([0, 77, int(seed)])))
    for x in fresh:
        lrn.observe(np.asarray(x, dtype=float))
    th = lrn.thermo()
    return {"seed": seed, "Q_B_first": qB, "Q_A_after_B_noPriorA": th["Q_bath"] - qB,
            "closure_rel": th["closure_rel"], "secs": time.perf_counter() - t0}


def main():
    f1, f2 = frozen("T1"), frozen("T2")
    hp1 = f1["arms"]["A1_replica"]["selection"]["selected_hp"]
    hp2 = f2["arms"]["A1_replica"]["selection"]["selected_hp"]
    jobs7 = [(k, s, hp1) for k in ("withbias", "biasfree") for s in (0, 1, 2)]
    jobsd = [(s, hp2) for s in (0, 1, 2)]
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4, mp_context=mp.get_context("spawn")) as ex:
        fd = [ex.submit(job_d2c, a) for a in jobsd]
        f7 = [ex.submit(job_r7, a) for a in jobs7]
        rd = [x.result() for x in fd]
        r7 = [x.result() for x in f7]
    fz = {r["seed"]: r for r in f1["arms"]["A1_replica"]["per_seed"]}
    for r in r7:
        if r["kind"] == "withbias":
            r["Q_frozen"] = fz[r["seed"]]["thermo"]["Q_bath"]
            r["test_frozen"] = fz[r["seed"]]["test"]["bits"]
    d2 = json.load(open(os.path.join(RES, "analysis", "diag_exploratory.json")))
    rel = {r["seed"]: r["segments"]["relearn_A"]["Q_bath"] for r in d2["continual"] if r["mode"] == "chain"}
    bscr = {r["seed"]: r["segments"]["B_scratch"]["Q_bath"] for r in d2["continual"] if r["mode"] == "scratch"}
    for r in rd:
        r["Q_relearnA_D2"] = rel[r["seed"]]
        r["Q_Bscratch_D2"] = bscr[r["seed"]]
    out = {"label": "EXPLORATORY / POST-HOC review diagnostic; not preregistered",
           "wall_s": time.perf_counter() - t0, "r7": r7, "d2c": rd}
    json.dump(out, open(os.path.join(HERE, "review_diag.json"), "w"), indent=1, default=float)
    for r in r7:
        print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if k != "hp"}))
    for r in rd:
        print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}))
    print("wall", round(out["wall_s"], 1))


if __name__ == "__main__":
    main()
