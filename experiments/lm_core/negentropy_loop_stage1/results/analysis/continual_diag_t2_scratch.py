#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC DIAGNOSTIC (not preregistered; not part of the frozen stage-1 run).

Question (design rule 6 / endpoint "marginal dissipation for B, with and without A"): the frozen
T2 run gives per-segment ledgers for A -> B -> A' but has no "B learned WITHOUT A" or "A' learned
WITHOUT history" counterfactual. This script supplies them, with NO tuning: every arm runs its
FROZEN selected hyperparameters (read from the frozen T2 JSON) and the frozen final learner seeds
0, 1, 2, on the frozen T2 task (make_task('T2', {'n_train': 3000}, 0)), using the SAME stream
samples and the SAME test sets / priors / predict rng (SeedSequence([0, 6, seed, 0])) as the
frozen runner. Nothing is selected or tuned on test data; test sets are only scored.

Jobs per (arm, seed):
  J1 withA    : fresh learner, observe stream[0:1000] (the A segment).  Scores A test (MUST equal
                the frozen A_after_A bits; reproduction check) and B test ("B before B, given A").
                Segment-A ledger (MUST equal the frozen segment_ledger['A']).
  J2 scratchB : fresh learner (identical init), score B and A tests untrained, observe
                stream[1000:2000] only (the exact B segment), score B test (B learned WITHOUT A)
                and A test (a model that never saw A: the complete-forgetting reference).
  J3 scratchAp: fresh learner, score A' test untrained (MUST equal the frozen untrained_test
                bits), observe stream[2000:3000] only, score A' test (A' WITHOUT history).
Ledger-only arms (I_frozen) skip scoring. B_precise skips J1 (cost; its reproduction is covered
by the other arms and its with-A ledger is in the frozen JSON).
G_heat_matched and I_shuffled are not run (tied controls whose meaning depends on the full
sequence). Runs with <= 4 worker processes. Imports negloop read-only; writes only
results/analysis/continual_diag_t2*.{json,npz,log}.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import sys  # noqa: E402

sys.dont_write_bytecode = True

import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from concurrent.futures import ProcessPoolExecutor, as_completed  # noqa: E402

import numpy as np  # noqa: E402

ROOT = ("/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-"
        "intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/"
        "scratchpad/negentropy_loop")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
A_DIR = ROOT + "/results/analysis"
MAIN_T2 = ROOT + "/results/stage1_main/stage1_T2_ts0_n3000_k4_s3_20260922_151526.json"
KVM_T2 = ROOT + "/results/stage1_kv_matched/stage1_T2_ts0_n3000_k4_s3_20260922_161312.json"
OUT_JSON = A_DIR + "/continual_diag_t2.json"
OUT_NPZ = A_DIR + "/continual_diag_t2_items.npz"
TS = 0
ARMS_RUN = ["A1_onebody", "A1_replica", "B_precise", "C_gaussian_twin", "D_backprop",
            "E_reservoir_pos", "E_reservoir_signed", "F_kv", "F_kv_m456", "H_native_clr",
            "I_frozen"]
LEDGER_ONLY = {"I_frozen"}
SKIP_J1 = {"B_precise"}
COST = {"B_precise": 360.0, "E_reservoir_signed": 45.0, "H_native_clr": 35.0, "A1_replica": 28.0,
        "E_reservoir_pos": 28.0, "A1_onebody": 22.0, "C_gaussian_twin": 20.0, "I_frozen": 22.0,
        "F_kv": 4.0, "F_kv_m456": 4.0, "D_backprop": 1.0}
_TASK = {}


def get_task():
    if "t" not in _TASK:
        from negloop.world import make_task
        _TASK["t"] = make_task("T2", {"n_train": 3000}, TS)
    return _TASK["t"]


def rng_test(ls):
    return np.random.default_rng(np.random.SeedSequence([TS, 6, int(ls), 0]))


def arm_cfg(cls, hp, task, extra):
    cfg = json.loads(json.dumps(hp))
    if "target_idx" in cls.defaults:
        cfg["target_idx"] = [int(v) for v in task["target_idx"]]
    if extra:
        cfg.update(extra)
    return cfg


def score(lrn, task, world, ls):
    from negloop.api import check_predict_output
    from negloop.metrics import info_summary, predictive_info_items
    cue, mask, tg = task["test_sets"][world]
    probs = lrn.predict(cue, mask, int(task["n_bins"]), rng_test(ls))
    check_predict_output(probs, len(cue), int((~np.asarray(mask)).sum()), int(task["n_bins"]))
    s = info_summary(probs, tg, task["priors"][world])
    items = predictive_info_items(probs, tg, task["priors"][world]).mean(1)
    return {"bits": s["bits"], "se": s["se"], "per_coord": s["per_coord"]}, items.astype(np.float32)


def ledger_delta(after, before):
    if after is None or before is None:
        return None
    return {k: float(after[k] - before[k]) for k in ("Q_bath", "W_param", "W_clamp", "dS_med")}


def run_job(job):
    t0 = time.perf_counter()
    out = {"arm": job["arm"], "seed": job["seed"], "kind": job["kind"], "error": None}
    try:
        from negloop.learners import ARMS
        task = get_task()
        base = "F_kv" if job["arm"] == "F_kv_m456" else job["arm"]
        cls = ARMS[base]
        cfg = arm_cfg(cls, job["hp"], task, job.get("extra"))
        ls = int(job["seed"])
        lrn = cls(int(task["n_vis"]), cfg, ls)
        stream = task["train_stream"]
        items = {}
        res = {}
        do_score = job["arm"] not in LEDGER_ONLY
        kind = job["kind"]
        if kind == "withA":
            lo, hi, pre, post = 0, 1000, [], ["A", "B"]
        elif kind == "scratchB":
            lo, hi, pre, post = 1000, 2000, ["B", "A"], ["B", "A"]
        elif kind == "scratchAp":
            lo, hi, pre, post = 2000, 3000, ["Aprime"], ["Aprime"]
        else:
            raise ValueError(kind)
        if do_score:
            for w in pre:
                res[f"untrained_{w}"], items[f"untrained_{w}"] = score(lrn, task, w, ls)
        th0 = lrn.thermo()
        ts = time.perf_counter()
        for i in range(lo, hi):
            lrn.observe(np.asarray(stream[i], dtype=float))
        out["train_s"] = time.perf_counter() - ts
        th1 = lrn.thermo()
        out["ledger"] = ledger_delta(th1, th0)
        if th1 is not None:
            out["n_chains"] = th1.get("n_chains")
            out["closure_rel"] = th1.get("closure_rel")
        if do_score:
            for w in post:
                res[f"trained_{w}"], items[f"trained_{w}"] = score(lrn, task, w, ls)
        out["scores"] = res
        out["_items"] = items
    except Exception as e:  # recorded, not hidden
        out["error"] = f"{type(e).__name__}: {e}"
        out["traceback"] = traceback.format_exc()
    out["wall_s"] = time.perf_counter() - t0
    return out


def main():
    d = json.load(open(MAIN_T2))
    k = json.load(open(KVM_T2))
    hps = {a: d["arms"][a]["selection"]["selected_hp"] for a in d["arms"]}
    hps["F_kv_m456"] = k["arms"]["F_kv"]["selection"]["selected_hp"]
    extra = {"F_kv_m456": {"capacity": 456}}
    jobs = []
    for arm in ARMS_RUN:
        for s in (0, 1, 2):
            for kind in ("withA", "scratchB", "scratchAp"):
                if kind == "withA" and arm in SKIP_J1:
                    continue
                jobs.append({"arm": arm, "seed": s, "kind": kind, "hp": hps[arm],
                             "extra": extra.get(arm)})
    jobs.sort(key=lambda j: -COST.get(j["arm"], 10.0))
    print(f"[POST-HOC T2 diag] {len(jobs)} jobs, 4 workers", flush=True)
    t0 = time.perf_counter()
    results = []
    ctx = mp.get_context("spawn")
    with ProcessPoolExecutor(max_workers=4, mp_context=ctx) as ex:
        futs = [ex.submit(run_job, j) for j in jobs]
        for f in as_completed(futs):
            r = f.result()
            results.append(r)
            sc = {kk: round(v["bits"], 4) for kk, v in (r.get("scores") or {}).items()}
            q = (r.get("ledger") or {}).get("Q_bath")
            print(f"{time.perf_counter()-t0:7.1f}s {r['arm']:18s} s{r['seed']} {r['kind']:9s} "
                  f"err={r['error']} Q={q} {sc} ({r['wall_s']:.1f}s)", flush=True)
    npz = {}
    for r in results:
        for kk, v in (r.pop("_items", None) or {}).items():
            npz[f"{r['arm']}/seed{r['seed']}/{r['kind']}/{kk}"] = v
    np.savez_compressed(OUT_NPZ, **npz)
    meta = {"label": "EXPLORATORY / POST-HOC diagnostic; not preregistered",
            "frozen_sources": [MAIN_T2, KVM_T2], "task": "T2 seed 0 n_train 3000",
            "predict_rng": "SeedSequence([0, 6, learner_seed, 0]) (same as frozen finals)",
            "wall_s": time.perf_counter() - t0, "numpy": np.__version__}
    json.dump({"meta": meta, "results": sorted(results, key=lambda r: (r["arm"], r["seed"],
                                                                        r["kind"]))},
              open(OUT_JSON, "w"), indent=1, default=float)
    print("wrote", OUT_JSON, OUT_NPZ, f"wall {meta['wall_s']:.0f}s", flush=True)


if __name__ == "__main__":
    main()
