#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC diagnostic. NOT part of the frozen stage-1 run. NOT preregistered.

Purpose: explain (not re-test) two thermodynamic readings of the frozen run
results/stage1_main (T1, task seed 0):
  EXP1  chain count x hyperparameter decomposition of the A1_onebody vs A1_replica heat gap.
        Configs: A1_onebody and A1_replica with R in {1, 4, 32} clamped replicas (+ the same number of
        free chains), each at the two T1 selection candidates that the two arms actually chose
        (cand 50 = onebody's pick: eta .02, lam 1e-2, n_hid 12, init .1;
         cand 39 = replica's pick: eta .02, lam 1e-4, n_hid 12, init .5).
        Scored on T1 VALIDATION only (never test), with the runner's val predict rng.
  EXP2  counterfactual "learning on" vs "learning frozen" heat at checkpoints n in {0, 300, 1000, 3000}:
        at each checkpoint the learner is deep-copied (identical body rng state = common random
        numbers) and both copies observe the SAME next 300 samples (the continuing train stream for
        n < 3000, fresh draws from the T1 world with a new rng key for n = 3000); the frozen copy's
        parameter update is a no-op. Heat difference = marginal dissipation caused by the updates.
Nothing is tuned; no test item is touched; the frozen run's files are only read.
Reproduction check: A1_replica R=32 @cand39 and A1_onebody @cand50, learner seeds 0-2, must reproduce
the frozen per-seed Q_bath exactly (same code, same seeds).

negloop is imported read-only. <= 4 worker processes. Output: results/analysis/diag_thermo_posthoc.json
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
PKG = os.path.dirname(os.path.dirname(HERE))          # negentropy_loop/
if PKG not in sys.path:
    sys.path.insert(0, PKG)

from negloop.learners import ARMS  # noqa: E402
from negloop.metrics import info_summary  # noqa: E402
from negloop.world import make_task  # noqa: E402

TASK_SEED = 0
HP = {"cand50": {"eta": 0.02, "lam": 0.01, "n_hid": 12, "init_scale": 0.1},
      "cand39": {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5}}
SEEDS = (0, 1, 2)
M_EXTRA = 300
CHECKPOINTS = (0, 300, 1000, 3000)

_TASK = None


def task():
    global _TASK
    if _TASK is None:
        _TASK = make_task("T1", None, TASK_SEED)
    return _TASK


def rng_val(ts):             # identical to run_stage1.rng_val
    return np.random.default_rng(np.random.SeedSequence([int(ts), 5, 0]))


def make_learner(arm, R, hp, seed):
    cfg = dict(hp)
    if arm == "A1_replica":
        cfg["R"] = int(R)
    return ARMS[arm](int(task()["n_vis"]), cfg, int(seed))


def led(lrn):
    d = lrn.ledger.as_dict()
    return {k: d[k] for k in ("Q_bath", "W_param", "W_clamp", "dU_total", "closure_residual",
                              "closure_rel")} | {"Q_by_tag": dict(d["Q_by_tag"]),
                                                   "n_chains": d["n_chains"]}


def coupling_stats(lrn):
    p = lrn.body.params
    nv = lrn.n_vis
    M = p["K"] + 1j * (p["L"] if p.get("L") is not None else 0.0)
    iu = np.triu_indices(M.shape[0], 1)
    vv = np.abs(M[:nv, :nv][np.triu_indices(nv, 1)])
    vh = np.abs(M[:nv, nv:]).ravel()
    hh = np.abs(M[nv:, nv:][np.triu_indices(M.shape[0] - nv, 1)])
    return {"K_fro": float(np.linalg.norm(p["K"])),
            "L_fro": float(np.linalg.norm(p["L"])) if p.get("L") is not None else None,
            "h_norm": float(np.linalg.norm(p["h"])) if p.get("h") is not None else None,
            "rms_abs_M_all": float(np.sqrt(np.mean(np.abs(M[iu]) ** 2))),
            "rms_abs_M_visvis": float(np.sqrt(np.mean(vv ** 2))),
            "rms_abs_M_vishid": float(np.sqrt(np.mean(vh ** 2))),
            "rms_abs_M_hidhid": float(np.sqrt(np.mean(hh ** 2)))}


def exp1_job(arm, R, hpname, seed):
    t0 = time.perf_counter()
    T = task()
    lrn = make_learner(arm, R, HP[hpname], seed)
    cue, mask, tg = T["val"]
    pr0 = lrn.predict(cue, mask, int(T["n_bins"]), rng_val(TASK_SEED))
    s0 = info_summary(pr0, tg, T["prior"])
    for x in T["train_stream"]:
        lrn.observe(np.asarray(x, dtype=float))
    pr = lrn.predict(cue, mask, int(T["n_bins"]), rng_val(TASK_SEED))
    s = info_summary(pr, tg, T["prior"])
    th = lrn.thermo()
    return {"exp": 1, "arm": arm, "R": (R if arm == "A1_replica" else None), "hp": hpname,
            "seed": seed, "val_bits": s["bits"], "val_se": s["se"],
            "val_bits_untrained": s0["bits"], "ledger": led(lrn),
            "closure_chain_mean_abs": th.get("closure_chain_mean_abs"),
            "couplings": coupling_stats(lrn), "wall_s": time.perf_counter() - t0}


def _freeze(lrn):
    lrn._update = lambda sc, sf: None      # instance override: parameters never change
    return lrn


def exp2_job(arm, R, hpname, seed):
    t0 = time.perf_counter()
    T = task()
    stream = T["train_stream"]
    world = T["world"]
    extra = world.sample(M_EXTRA, np.random.default_rng(np.random.SeedSequence([TASK_SEED, 77, seed])))
    lrn = make_learner(arm, R, HP[hpname], seed)
    rows = []
    i = 0
    for n in CHECKPOINTS:
        while i < n:
            lrn.observe(np.asarray(stream[i], dtype=float))
            i += 1
        block = stream[n:n + M_EXTRA] if n + M_EXTRA <= len(stream) else extra
        on = copy.deepcopy(lrn)
        off = _freeze(copy.deepcopy(lrn))
        res = {}
        for name, L in (("on", on), ("frozen", off)):
            b0 = led(L)
            for x in block:
                L.observe(np.asarray(x, dtype=float))
            b1 = led(L)
            res[name] = {k: b1[k] - b0[k] for k in ("Q_bath", "W_param", "W_clamp", "dU_total")}
            res[name]["Q_by_tag"] = {t: b1["Q_by_tag"].get(t, 0.0) - b0["Q_by_tag"].get(t, 0.0)
                                     for t in b1["Q_by_tag"]}
        rows.append({"checkpoint": n, "block": ("train_stream" if n + M_EXTRA <= len(stream)
                                               else "fresh_world_draws"),
                     "on": res["on"], "frozen": res["frozen"],
                     "couplings_at_checkpoint": coupling_stats(lrn)})
    full = led(lrn)
    return {"exp": 2, "arm": arm, "R": (R if arm == "A1_replica" else None), "hp": hpname,
            "seed": seed, "rows": rows, "ledger_after_stream": full,
            "wall_s": time.perf_counter() - t0}


def run(job):
    kind, arm, R, hpname, seed = job
    try:
        return (exp1_job if kind == 1 else exp2_job)(arm, R, hpname, seed)
    except Exception as e:  # recorded, not hidden
        import traceback
        return {"exp": kind, "arm": arm, "R": R, "hp": hpname, "seed": seed,
                "error": f"{type(e).__name__}: {e}", "traceback": traceback.format_exc()}


def main():
    jobs = []
    for hpname in ("cand39", "cand50"):
        for seed in SEEDS:
            jobs.append((1, "A1_replica", 32, hpname, seed))
    for hpname in ("cand39", "cand50"):
        for seed in SEEDS:
            jobs.append((2, "A1_replica", 32, hpname, seed))
            jobs.append((2, "A1_onebody", None, hpname, seed))
    for hpname in ("cand39", "cand50"):
        for seed in SEEDS:
            jobs.append((1, "A1_replica", 4, hpname, seed))
            jobs.append((1, "A1_replica", 1, hpname, seed))
            jobs.append((1, "A1_onebody", None, hpname, seed))
    t0 = time.time()
    out = {"label": "EXPLORATORY / POST-HOC diagnostic (not preregistered; VAL only; T1 task seed 0)",
           "hp": HP, "seeds": SEEDS, "M_extra": M_EXTRA, "checkpoints": CHECKPOINTS, "results": []}
    ctx = mp.get_context("spawn")
    with ProcessPoolExecutor(max_workers=4, mp_context=ctx) as ex:
        for r in ex.map(run, jobs):
            out["results"].append(r)
            print(json.dumps({k: r.get(k) for k in ("exp", "arm", "R", "hp", "seed", "val_bits",
                                                    "error", "wall_s")}), flush=True)
    out["wall_s_total"] = time.time() - t0
    # reproduction check against the frozen run
    f = sorted(glob.glob(os.path.join(os.path.dirname(HERE), "stage1_main", "stage1_T1_*_[0-9][0-9][0-9][0-9][0-9][0-9].json")))[0]
    d = json.load(open(f))
    chk = []
    for arm, hpname, R in (("A1_replica", "cand39", 32), ("A1_onebody", "cand50", None)):
        frozen = {r["seed"]: r["thermo"]["Q_bath"] for r in d["arms"][arm]["per_seed"]}
        for r in out["results"]:
            if r.get("exp") == 1 and r["arm"] == arm and r["hp"] == hpname and r["R"] == R \
                    and "ledger" in r:
                chk.append({"arm": arm, "seed": r["seed"], "Q_diag": r["ledger"]["Q_bath"],
                            "Q_frozen": frozen.get(r["seed"]),
                            "abs_diff": abs(r["ledger"]["Q_bath"] - frozen.get(r["seed"], np.nan))})
            if r.get("exp") == 2 and r["arm"] == arm and r["hp"] == hpname and r["R"] == R \
                    and "ledger_after_stream" in r:
                chk.append({"arm": arm, "seed": r["seed"], "which": "exp2_full_stream",
                            "Q_diag": r["ledger_after_stream"]["Q_bath"],
                            "Q_frozen": frozen.get(r["seed"]),
                            "abs_diff": abs(r["ledger_after_stream"]["Q_bath"] - frozen.get(r["seed"], np.nan))})
    out["reproduction_check"] = {"frozen_file": f, "rows": chk}
    with open(os.path.join(HERE, "diag_thermo_posthoc.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    print("reproduction check:", json.dumps(chk, indent=0, default=float))
    print("total wall", out["wall_s_total"])


if __name__ == "__main__":
    main()
