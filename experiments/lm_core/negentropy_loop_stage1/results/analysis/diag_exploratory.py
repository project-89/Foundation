#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC diagnostics. NOT preregistered; cannot change any preregistered verdict.

Imports negloop read-only (bytecode writing disabled), never writes outside results/analysis/,
uses at most 4 worker processes, and touches NO test split (val sets only for scores).
No hyperparameter is chosen here: every config is the one the frozen run selected (read from the
frozen JSON), and the learner seeds are the frozen final seeds 0..2.

D1  H_native_clr parameter norms. Re-trains H (and A1_replica for reference) at the frozen selected
    hp and learner seed, records |K|_F, |L|_F, |h| after every 1000 samples and the final Q_bath,
    and checks that Q_bath reproduces the frozen run (same code, same seed, same stream).
    Question: did H store coherence (non-zero couplings) or decay to K ~ 0?
D2  Rule 6, clause 2 ("marginal dissipation for B must be below relearn-A"), not measured by the
    frozen protocol. A1_replica at its T2-selected hp, seeds 0..2:
      chain  : A segment (stream 0:1000) -> B segment (stream 1000:2000) -> RELEARN-A (1000 FRESH
               samples from world A, rng SeedSequence([0, 77, seed]), not in any eval set)
      scratch: a fresh body on the B segment only (B without A held)
    Q_bath per segment; val bits (A val / B val, runner's val rng) after each segment.
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")

import glob  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402

import numpy as np  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RES = os.path.join(ROOT, "results")
OUT = os.path.join(RES, "analysis", "diag_exploratory.json")


def frozen(task):
    return json.load(open(sorted(glob.glob(os.path.join(RES, "stage1_main",
                                                        f"stage1_{task}_*[0-9].json")))[0]))


def norms(p):
    K = np.asarray(p["K"])
    out = {"K_fro": float(np.linalg.norm(K)), "K_maxabs": float(np.max(np.abs(K)))}
    if p.get("L") is not None:
        out["L_fro"] = float(np.linalg.norm(np.asarray(p["L"])))
    if p.get("h") is not None:
        out["h_norm"] = float(np.linalg.norm(np.asarray(p["h"])))
    return out


def val_bits(lrn, eset, prior):
    from negloop.metrics import predictive_info_items
    cue, mask, tg = eset
    rng = np.random.default_rng(np.random.SeedSequence([0, 5, 0]))   # runner's rng_val(0)
    probs = lrn.predict(cue, mask, 16, rng)
    return float(predictive_info_items(probs, tg, prior).mean())


def job_norms(arg):
    arm, task_name, seed, hp = arg
    sys.path.insert(0, ROOT)
    from negloop.learners import ARMS
    from negloop.world import make_task
    t0 = time.perf_counter()
    task = make_task(task_name, {"n_train": 3000}, 0)
    lrn = ARMS[arm](int(task["n_vis"]), json.loads(json.dumps(hp)), int(seed))
    traj = [{"n": 0, **norms(lrn.body.params), "Q_bath": 0.0}]
    for i, x in enumerate(task["train_stream"]):
        lrn.observe(np.asarray(x, dtype=float))
        if (i + 1) % 1000 == 0:
            traj.append({"n": i + 1, **norms(lrn.body.params), "Q_bath": lrn.thermo()["Q_bath"]})
    return {"arm": arm, "task": task_name, "seed": seed, "hp": hp, "traj": traj,
            "Q_final": traj[-1]["Q_bath"], "secs": time.perf_counter() - t0}


def job_continual(arg):
    mode, seed, hp = arg
    sys.path.insert(0, ROOT)
    from negloop.learners import ARMS
    from negloop.world import make_task
    t0 = time.perf_counter()
    task = make_task("T2", {"n_train": 3000}, 0)
    stream = task["train_stream"]
    lrn = ARMS["A1_replica"](int(task["n_vis"]), json.loads(json.dumps(hp)), int(seed))
    vA = (task["val_sets"]["A"], task["priors"]["A"])
    vB = (task["val_sets"]["B"], task["priors"]["B"])
    out = {"mode": mode, "seed": seed, "hp": hp, "segments": {}}

    def run(xs, name, evals):
        q0 = lrn.thermo()["Q_bath"]
        for x in xs:
            lrn.observe(np.asarray(x, dtype=float))
        th = lrn.thermo()
        seg = {"Q_bath": th["Q_bath"] - q0, "n": len(xs), **norms(lrn.body.params)}
        for lab, (es, pr) in evals.items():
            seg[f"val_{lab}"] = val_bits(lrn, es, pr)
        out["segments"][name] = seg
        out["Q_cum"] = th["Q_bath"]
        out["closure_rel"] = th["closure_rel"]

    if mode == "chain":
        run(stream[0:1000], "A", {"A": vA})
        run(stream[1000:2000], "B_after_A", {"A": vA, "B": vB})
        fresh = task["worlds"]["A"].sample(1000, np.random.default_rng(
            np.random.SeedSequence([0, 77, int(seed)])))
        run(fresh, "relearn_A", {"A": vA, "B": vB})
    else:
        run(stream[1000:2000], "B_scratch", {"B": vB})
    out["secs"] = time.perf_counter() - t0
    return out


def main():
    f = {t: frozen(t) for t in ("T1", "T2", "T3")}
    jobs_n = []
    for t in ("T1", "T2", "T3"):
        for arm in ("H_native_clr", "A1_replica"):
            hp = f[t]["arms"][arm]["selection"]["selected_hp"]
            seeds = (0, 1, 2) if arm == "H_native_clr" else (0,)
            jobs_n += [(arm, t, s, hp) for s in seeds]
    hp2 = f["T2"]["arms"]["A1_replica"]["selection"]["selected_hp"]
    jobs_c = [(m, s, hp2) for s in (0, 1, 2) for m in ("chain", "scratch")]
    t0 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4, mp_context=mp.get_context("spawn")) as ex:
        fc = [ex.submit(job_continual, a) for a in jobs_c]
        fn = [ex.submit(job_norms, a) for a in jobs_n]
        res_c = [x.result() for x in fc]
        res_n = [x.result() for x in fn]
    # reproducibility vs frozen run
    for r in res_n:
        ps = {p["seed"]: p for p in f[r["task"]]["arms"][r["arm"]]["per_seed"]}
        qf = ps[r["seed"]]["thermo"]["Q_bath"]
        r["Q_frozen"] = qf
        r["Q_abs_diff_vs_frozen"] = abs(r["Q_final"] - qf)
    for r in res_c:
        if r["mode"] == "chain":
            seg = f["T2"]["arms"]["A1_replica"]["per_seed"][r["seed"]]["segment_ledger"]
            r["frozen_segment_Q"] = {"A": seg["A"]["Q_bath"], "B": seg["B"]["Q_bath"]}
    out = {"label": "EXPLORATORY / POST-HOC; not preregistered", "wall_s": time.perf_counter() - t0,
           "norms": res_n, "continual": res_c}
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    for r in res_n:
        print(f"{r['arm']:14s} {r['task']} seed {r['seed']} Q {r['Q_final']:.6g} frozen {r['Q_frozen']:.6g}"
              f" |dQ| {r['Q_abs_diff_vs_frozen']:.3g} traj "
              + " ".join(f"n{x['n']}:K{x['K_fro']:.3f}/L{x.get('L_fro', 0):.3f}/h{x.get('h_norm', 0):.3f}"
                         for x in r["traj"]) + f" ({r['secs']:.0f}s)")
    for r in res_c:
        print(r["mode"], r["seed"], json.dumps(r["segments"]), r.get("frozen_segment_Q"),
              f"closure_rel {r['closure_rel']:.2e} ({r['secs']:.0f}s)")
    print("wrote", OUT, f"wall {out['wall_s']:.0f}s")


if __name__ == "__main__":
    main()
