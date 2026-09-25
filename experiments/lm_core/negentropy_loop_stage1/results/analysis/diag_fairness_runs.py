#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC fairness diagnostics for the stage-1 run. NOT preregistered. NOT a
re-run of the frozen experiment and NOT a source of any rule verdict.

Purpose: measure whether the comparison asymmetries identified in fairness.md (task-mode masks,
cue-noise knowledge, parameter counts, E's direct-input channel, F's memory accounting, the T2
selection target, single world seed) are large enough to flip a stage-1 rule verdict.

Discipline:
  * Imports run_stage1.run_job and negloop READ-ONLY (bytecode writing disabled, so nothing is
    written next to the frozen sources). Writes only under results/analysis/.
  * Every variant below is fixed in this file before any of its results existed. No variant is
    chosen, and nothing about the treatment (A1) is tuned, on test data. Each variant gets the
    runner's own protocol: one 'select'-kind run (learner seed 1000, scored on VAL exactly as the
    runner scores selection) and 'final'-kind runs (learner seeds 0..2, scored on TEST with the
    runner's shared predict rng). Val and test are both reported; no variant is selected here.
  * At most 4 worker processes (--workers <= 4).

Groups (--group):
  D      D_backprop handicapped toward parity with A1 on T1/T2/T3 (base = the frozen run's selected
         D hp {'hidden': [12], 'lr': 0.003, 'wd': 0.0, 'input_noise_kappa': 8.0}).
  F      F_kv strict memory matching on T1/T2/T3 (base = the memory-matched run's selected hp per
         task; capacity / bandwidth overridden).
  A1T2   A1_replica on T2 at the candidate that is best on A'-only VAL (cand 39), finals only
         (val for it already exists in the frozen selection table).
  E      E_reservoir_pos / _signed without the direct-input channel and/or with random masks on
         T2/T3 (base = the frozen run's T2/T3 selected E hp for both signs).
  R2     A1_replica and C_gaussian_twin on T1 at extra WORLD seeds 1..4 with the T1 hp both
         selected at world seed 0 (cand 39). Robustness of the rule-2 T1 verdict only.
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
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))       # negentropy_loop/
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import argparse  # noqa: E402
import json  # noqa: E402
import time  # noqa: E402
from concurrent.futures import ProcessPoolExecutor, as_completed  # noqa: E402
import multiprocessing as mp  # noqa: E402

import numpy as np  # noqa: E402

LABEL = "EXPLORATORY/POST-HOC (not preregistered; diagnostics only)"

D_BASE = {"hidden": [12], "lr": 0.003, "wd": 0.0, "input_noise_kappa": 8.0}
D_VARIANTS = {   # name: (hp overrides, extra cfg)
    "D_sel_repro":      ({}, {}),
    "D_randmask":       ({}, {"mask_mode": "random"}),
    "D_nonoise":        ({"input_noise_kappa": None}, {}),
    "D_parity":         ({"input_noise_kappa": None}, {"mask_mode": "random"}),
    "D_parity_h6":      ({"input_noise_kappa": None, "hidden": [6]}, {"mask_mode": "random"}),
    "D_parity_h3":      ({"input_noise_kappa": None, "hidden": [3]}, {"mask_mode": "random"}),
    "D_linear_task":    ({"input_noise_kappa": None, "hidden": []}, {}),
}
F_BASE = {   # memory-matched run's selected hp per task (results/stage1_kv_matched)
    "T1": {"cue_noise_kappa": None, "eviction": "fifo", "auto_decay": 0.998},
    "T2": {"cue_noise_kappa": 8.0, "eviction": "reservoir", "auto_decay": 1.0},
    "T3": {"cue_noise_kappa": None, "eviction": "fifo", "auto_decay": 0.998},
}
F_VARIANTS = {   # bytes: stored = capacity * 6 (uint8); 'auto' adds the 3360-byte score table
    "F_c456_auto_repro": {"capacity": 456},                          # = stage1_kv_matched
    "F_c456_fixed":      {"capacity": 456, "bandwidth": "fixed"},    # 2736 B all-in (A1 n_hid 12, float64)
    "F_c208_auto":       {"capacity": 208},                          # 1248 B + table (A1 n_hid 6, float64)
    "F_c208_fixed":      {"capacity": 208, "bandwidth": "fixed"},    # 1248 B all-in
    "F_c57_fixed":       {"capacity": 57, "bandwidth": "fixed"},     # 342 B  (A1 n_hid 12 at 8 bit/param)
    "F_c26_fixed":       {"capacity": 26, "bandwidth": "fixed"},     # 156 B  (A1 n_hid 6 at 8 bit/param)
}
E_BASE = {"n_hid": 6, "g_in": 3.0, "g_rec": 1.0, "lr": 0.003, "include_input": True}
E_VARIANTS = {
    "noinput":       ({"include_input": False}, {}),
    "noinput_rand":  ({"include_input": False}, {"mask_mode": "random"}),
    "input_rand":    ({}, {"mask_mode": "random"}),
}
A1_T2_APRIME = {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5}   # T2 cand 39
T1_SEL = {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5}         # T1 cand 39 (A1 and C)


def spec(task: str, ts: int = 0) -> dict:
    return {"name": task, "cfg": {"n_train": 3000}, "seed": int(ts)}


def job(kind, arm, hp, task, seed, extra=None, ts=0):
    return {"kind": kind, "arm": arm, "hp": hp, "learner_seed": int(seed), "task": task,
            "task_spec": spec(task, ts), "extra_cfg": extra or None, "nulls": False,
            "null_draws": 0, "untrained": False}


def plan(group: str) -> list:
    out = []
    if group == "D":
        for t in ("T1", "T2", "T3"):
            for name, (hpo, ex) in D_VARIANTS.items():
                hp = dict(D_BASE, **hpo)
                out.append((name, job("select", "D_backprop", hp, t, 1000, ex)))
                for s in range(3):
                    out.append((name, job("final", "D_backprop", hp, t, s, ex)))
    elif group == "F":
        for t in ("T1", "T2", "T3"):
            for name, ex in F_VARIANTS.items():
                out.append((name, job("select", "F_kv", F_BASE[t], t, 1000, ex)))
                for s in range(3):
                    out.append((name, job("final", "F_kv", F_BASE[t], t, s, ex)))
    elif group == "A1T2":
        for s in range(3):
            out.append(("A1_replica_T2_cand39", job("final", "A1_replica", A1_T2_APRIME, "T2", s)))
    elif group == "E":
        for arm in ("E_reservoir_pos", "E_reservoir_signed"):
            out.append((f"{arm}__sel_repro", job("final", arm, E_BASE, "T3", 0)))
            for t in ("T2", "T3"):
                for name, (hpo, ex) in E_VARIANTS.items():
                    hp = dict(E_BASE, **hpo)
                    out.append((f"{arm}__{name}", job("select", arm, hp, t, 1000, ex)))
                    for s in range(3):
                        out.append((f"{arm}__{name}", job("final", arm, hp, t, s, ex)))
    elif group == "R2":
        for ts in (1, 2, 3, 4):
            for arm in ("A1_replica", "C_gaussian_twin"):
                for s in range(3):
                    out.append((f"{arm}_T1_ts{ts}", job("final", arm, T1_SEL, "T1", s, ts=ts)))
    else:
        raise SystemExit(f"unknown group {group}")
    return out


def _run(item):
    import run_stage1                     # read-only import of the frozen runner
    name, j = item
    r = run_stage1.run_job(j)
    return name, j, r


def slim(r: dict) -> dict:
    keep = ("kind", "arm", "seed", "hp", "cfg_full", "error", "val_score", "val", "test",
            "eval_points", "val_in_distribution", "n_params", "memory_bytes", "state_bytes",
            "optimizer_state_bytes", "n_fixed_params", "thermo", "efficiency", "train_s",
            "predict_s", "train_s_per_sample", "wall_s", "cpu_s")
    return {k: r.get(k) for k in keep if k in r}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", required=True)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    workers = max(1, min(4, args.workers))
    items = plan(args.group)
    t0 = time.perf_counter()
    rows, per_item = [], {}
    ctx = mp.get_context("spawn")
    import run_stage1
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as ex:
        futs = [ex.submit(_run, it) for it in items]
        for f in as_completed(futs):
            name, j, r = f.result()
            its = r.pop("_items", None)
            if its is not None:
                for lab, v in its.items():
                    ts = j["task_spec"]["seed"]
                    per_item[f"{name}/{j['task']}/ts{ts}/seed{j['learner_seed']}/{lab}"] = \
                        np.asarray(v, dtype=np.float32)
            row = {"variant": name, "task": j["task"], "task_seed": j["task_spec"]["seed"],
                   "extra_cfg": j["extra_cfg"], **slim(r)}
            rows.append(run_stage1.sanitize(row))
            sc = r.get("val_score") if j["kind"] == "select" else (r.get("test") or {}).get("bits")
            print(f"[{time.perf_counter() - t0:7.1f}s] {name:34s} {j['task']} ts{j['task_spec']['seed']} "
                  f"{j['kind']:6s} seed {j['learner_seed']:4d} "
                  f"{'ERR ' + str(r['error']) if r.get('error') else f'{sc:+.4f}'} "
                  f"({r.get('wall_s', 0):.1f}s)", flush=True)
    out = {"label": LABEL, "group": args.group, "workers": workers,
           "wall_s": time.perf_counter() - t0, "rows": rows,
           "variants": {"D": D_VARIANTS, "D_base": D_BASE, "F": F_VARIANTS, "F_base": F_BASE,
                        "E": E_VARIANTS, "E_base": E_BASE, "A1_T2_Aprime": A1_T2_APRIME,
                        "T1_sel": T1_SEL}}
    path = os.path.join(HERE, f"diag_{args.group}.json")
    with open(path, "w") as f:
        json.dump(run_stage1.sanitize(out), f, indent=1)
    np.savez_compressed(os.path.join(HERE, f"diag_{args.group}_items.npz"), **per_item)
    print(f"wrote {path} ({out['wall_s']:.0f}s)")


if __name__ == "__main__":
    main()
