#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC REVIEW DIAGNOSTIC (not preregistered; not part of the frozen run).

Purpose: adversarial review of results/analysis/continual.md, section 5. That analysis explains
the rule-6b heat saving (Q_B given A / Q_B from scratch = 0.718 for A1_replica) as "the one-off
cost of moving off the random initialisation", i.e. content-free and transient. It offers no
direct test of either word. This script tests both, with NO tuning and NO selection:

  * "one-off"  -> record the heat ledger every 50 samples inside each segment, so the saving can
                  be located in time (front-loaded transient vs. spread over the whole segment).
  * "content-free" -> pre-train on 1000 samples that carry no cross-coordinate structure
                  (shufA: A segment with every coordinate column independently permuted;
                   unif: iid uniform phases), then learn the exact B segment. If B's heat drops
                  as much as after real A, the saving does not depend on A's content.
  * init-scale sensitivity (continual.md caveat "not tested at init 0.1"): A->B and scratch-B
                  at init_scale 0.1 with every other frozen hp unchanged. This is a sensitivity
                  readout, not a selection; nothing is chosen from it.

Arms: A1_replica and C_gaussian_twin with their FROZEN selected T2 hyperparameters (read from the
frozen T2 JSON) and frozen learner seeds 0, 1, 2, on make_task('T2', {'n_train': 3000}, 0).
No test set is scored (heat and parameter norms only). Reproduction check: the A->B job's heat on
samples 1000..2000 must equal the frozen segment_ledger['B'] (the frozen runner only calls
predict between segments, which does not touch the body).

Imports negloop read-only; <= 4 worker processes; writes only
results/analysis/review_continual_heat_timecourse.{json,log}.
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
OUT_JSON = A_DIR + "/review_continual_heat_timecourse.json"
TS = 0
STEP = 50


def pnorms(lrn):
    p = lrn.body.params
    p0 = lrn.params0
    out = {}
    for k in ("K", "L", "h"):
        if p.get(k) is not None:
            out[f"|{k}|"] = float(np.linalg.norm(p[k]))
            out[f"|{k}-{k}0|"] = float(np.linalg.norm(p[k] - p0[k]))
    return out


def run_job(job):
    t0 = time.perf_counter()
    out = {k: job[k] for k in ("arm", "seed", "kind", "init_scale")}
    out["error"] = None
    try:
        from negloop.learners import ARMS
        from negloop.learners.osc_nulls import shuffle_stream_columns
        from negloop.world import make_task
        task = make_task("T2", {"n_train": 3000}, TS)
        stream = np.asarray(task["train_stream"], dtype=float)
        cls = ARMS[job["arm"]]
        cfg = json.loads(json.dumps(job["hp"]))
        if "target_idx" in cls.defaults:
            cfg["target_idx"] = [int(v) for v in task["target_idx"]]
        if job["init_scale"] is not None:
            cfg["init_scale"] = float(job["init_scale"])
        ls = int(job["seed"])
        lrn = cls(int(task["n_vis"]), cfg, ls)
        kind = job["kind"]
        A, B = stream[0:1000], stream[1000:2000]
        if kind == "AB":
            pre = A
        elif kind == "B":
            pre = None
        elif kind == "shufAB":
            pre = shuffle_stream_columns(A, np.random.default_rng(np.random.SeedSequence([TS, 901, ls])))
        elif kind == "unifAB":
            pre = np.random.default_rng(np.random.SeedSequence([TS, 902, ls])).uniform(
                -np.pi, np.pi, size=A.shape)
        else:
            raise ValueError(kind)
        seq = ([("pre", pre)] if pre is not None else []) + [("B", B)]
        trace = []
        n = 0
        th = lrn.thermo()
        trace.append({"n": n, "seg": "start", "Q": th["Q_bath"], "Wc": th["W_clamp"],
                      "Wp": th["W_param"], **pnorms(lrn)})
        for seg, data in seq:
            for j in range(len(data)):
                lrn.observe(np.asarray(data[j], dtype=float))
                n += 1
                if (j + 1) % STEP == 0:
                    th = lrn.thermo()
                    trace.append({"n": n, "seg": seg, "Q": th["Q_bath"], "Wc": th["W_clamp"],
                                  "Wp": th["W_param"], **pnorms(lrn)})
        out["trace"] = trace
        out["closure_rel"] = th.get("closure_rel")
    except Exception as e:  # recorded, not hidden
        out["error"] = f"{type(e).__name__}: {e}"
        out["traceback"] = traceback.format_exc()
    out["wall_s"] = time.perf_counter() - t0
    return out


def main():
    d = json.load(open(MAIN_T2))
    hps = {a: d["arms"][a]["selection"]["selected_hp"] for a in d["arms"]}
    jobs = []
    for s in (0, 1, 2):
        for kind in ("AB", "B", "shufAB", "unifAB"):
            jobs.append({"arm": "A1_replica", "seed": s, "kind": kind, "init_scale": None,
                         "hp": hps["A1_replica"]})
        for kind in ("AB", "B"):
            jobs.append({"arm": "A1_replica", "seed": s, "kind": kind, "init_scale": 0.1,
                         "hp": hps["A1_replica"]})
        for kind in ("AB", "B", "shufAB"):
            jobs.append({"arm": "C_gaussian_twin", "seed": s, "kind": kind, "init_scale": None,
                         "hp": hps["C_gaussian_twin"]})
    print(f"[EXPLORATORY/POST-HOC review diag] {len(jobs)} jobs, 4 workers", flush=True)
    t0 = time.perf_counter()
    res = []
    with ProcessPoolExecutor(max_workers=4, mp_context=mp.get_context("spawn")) as ex:
        futs = [ex.submit(run_job, j) for j in jobs]
        for f in as_completed(futs):
            r = f.result()
            res.append(r)
            print(f"{time.perf_counter()-t0:7.1f}s {r['arm']:16s} s{r['seed']} {r['kind']:7s} "
                  f"init={r['init_scale']} err={r['error']} ({r['wall_s']:.1f}s)", flush=True)
    meta = {"label": "EXPLORATORY / POST-HOC review diagnostic; not preregistered; no selection",
            "frozen_source": MAIN_T2, "hp": {a: hps[a] for a in ("A1_replica", "C_gaussian_twin")},
            "shufA_rng": "SeedSequence([0, 901, seed])", "unif_rng": "SeedSequence([0, 902, seed])",
            "wall_s": time.perf_counter() - t0, "numpy": np.__version__}
    json.dump({"meta": meta, "results": sorted(res, key=lambda r: (r["arm"], str(r["init_scale"]),
                                                                    r["seed"], r["kind"]))},
              open(OUT_JSON, "w"), indent=1, default=float)
    print("wrote", OUT_JSON, f"wall {meta['wall_s']:.0f}s", flush=True)


if __name__ == "__main__":
    main()
