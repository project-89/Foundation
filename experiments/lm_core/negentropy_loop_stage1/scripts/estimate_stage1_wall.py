#!/usr/bin/env python3
"""Wall-time estimate for a stage-1 run of run_stage1.py (T1/T2/T3), from MEASURED unit costs.

Step 1 (bench, parallel, --workers processes, same contention as a real run): for every arm and
every hidden size its hp_space uses, measure
    c_train  seconds per train sample (observe), over --bench-samples samples after 20 warm-up
    c_pred   seconds per predicted item (predict on --bench-items T1 test items)
at that candidate's hp (the arm's first hp_space entry with that n_hid).
Step 2 (simulate): build the exact job list run_stage1.py would run (the SAME deterministic
candidate draw, draw_candidates), with job cost = c_train * n_stream + c_pred * items, where
items = predicts per job x set size (T1: select 1 x val, final 2 x test (+ nulls); T2: select 4
x val, final 5 x test; T3: select 1 x val, final 2 x test + 1 x val; A1_replica finals add
2 * null_draws test predicts + time-constant null root finds (measured separately)). Final
jobs use the MAX cost over the arm's candidates (the selected hp is unknown in advance:
conservative). Jobs are list-scheduled longest-first on W workers with the runner's
dependencies (finals after the arm's selection; tied arms after A1_replica's selection).
Two cost bases: wall seconds measured under the bench's (external) load, and CPU seconds (the
unloaded proxy: a single-threaded job's wall time on an idle core). Two schedules: 'sequential'
(one invocation per task) and 'packed' (run_stage1.py --task T1,T2,T3: one shared pool).
'B-tied' rows model --tie B_precise. Reports total wall, CPU-hours and CPU by arm.

usage: python3 scripts/estimate_stage1_wall.py [--bench-json PATH] [--workers 8] ...
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import heapq  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402

import numpy as np  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import run_stage1 as R  # noqa: E402
from negloop.learners import ARMS  # noqa: E402
from negloop.world import make_task  # noqa: E402


def bench_unit(args):
    arm, hp, n_samp, n_items = args
    task = make_task("T1", {}, 0)
    cfg = R.arm_cfg(arm, hp, task)
    lrn = ARMS[arm](6, cfg, 0)
    st = task["train_stream"]
    for x in st[:20]:
        lrn.observe(x)
    t0 = time.perf_counter()
    c0 = time.process_time()
    for x in st[20:20 + n_samp]:
        lrn.observe(x)
    c_train = (time.perf_counter() - t0) / n_samp
    c_train_cpu = (time.process_time() - c0) / n_samp
    cue, mask, tg = task["test"]
    t0 = time.perf_counter()
    c0 = time.process_time()
    lrn.predict(cue[:n_items], mask, 16, np.random.default_rng(0))
    c_pred = (time.perf_counter() - t0) / n_items
    c_pred_cpu = (time.process_time() - c0) / n_items
    return {"arm": arm, "n_hid": hp.get("n_hid"), "hp": hp, "c_train": c_train,
            "c_train_cpu": c_train_cpu, "c_pred": c_pred, "c_pred_cpu": c_pred_cpu}


def bench_tc_null(_):
    """Seconds for one time-constant null + one spectrum null on a trained-ish A1 body."""
    from negloop.interventions import spectrum_null_params, timeconstant_null_params
    task = make_task("T1", {}, 0)
    lrn = ARMS["A1_replica"](6, {}, 0)
    for x in task["train_stream"][:300]:
        lrn.observe(x)
    t0 = time.perf_counter()
    timeconstant_null_params(lrn.body.params, np.random.default_rng(1))
    t_tc = time.perf_counter() - t0
    t0 = time.perf_counter()
    spectrum_null_params(lrn.body.params, np.random.default_rng(1))
    t_sp = time.perf_counter() - t0
    return {"t_timeconstant": t_tc, "t_spectrum": t_sp}


def hp_by_nhid(arm):
    out = {}
    for hp in ARMS[arm].hp_space():
        nh = hp.get("n_hid")
        if nh not in out:
            out[nh] = hp
    return out


def run_bench(workers, n_samp, n_items):
    units = []
    for arm in R.ALL_ARMS:
        for nh, hp in hp_by_nhid(arm).items():
            ns = max(5, n_samp // 10) if arm == "B_precise" else n_samp
            units.append((arm, hp, ns, n_items))
    units.sort(key=lambda u: -R.est_cost(u[0], u[1], u[2], 0))
    ctx = mp.get_context("spawn")
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as ex:
        fut_null = ex.submit(bench_tc_null, None)
        res = list(ex.map(bench_unit, units))
        null = fut_null.result()
    return {"units": res, "nulls": null, "workers": workers, "n_samp": n_samp,
            "n_items": n_items, "loadavg": list(os.getloadavg())}


COST_SUFFIX = ""          # "" = wall seconds under the bench's load; "_cpu" = CPU seconds


def unit_cost(bench, arm, hp, key="c_train"):
    key = key + COST_SUFFIX
    rows = [u for u in bench["units"] if u["arm"] == arm]
    nh = hp.get("n_hid")
    for u in rows:
        if u["n_hid"] == nh:
            return u[key]
    return max(u[key] for u in rows)


def simulate(bench, tasks, n_stream, k, seeds, workers, null_draws, n_val=300, n_test=600,
             tied=True, arms=None, packed=False, tie_b=False):
    arms = arms or list(R.ALL_ARMS)
    tie = {a: t for a, t in R.TIED_DEFAULT.items() if a in arms} if tied else {}
    if tie_b and "B_precise" in arms:
        tie["B_precise"] = "A1_replica"
    sel_arms = [a for a in arms if a not in tie]
    tn = bench["nulls"]
    total = 0.0
    per_task = {}
    cpu_by_arm = {a: 0.0 for a in arms}
    all_jobs = {}
    for task in tasks:
        n_sel_pred = 4 if task == "T2" else 1
        fin_items = {"T1": 2 * n_test, "T2": 5 * n_test, "T3": 2 * n_test + n_val}[task]
        jobs = {}       # id -> (cost, deps)
        cands = {a: R.draw_candidates(a, k, R.DEFAULT_SELECTION_SEED)[0] for a in sel_arms}
        for a in sel_arms:
            for ci, hp in cands[a]:
                c = (unit_cost(bench, a, hp) * n_stream
                     + unit_cost(bench, a, hp, "c_pred") * n_sel_pred * n_val)
                jobs[(task, "sel", a, ci)] = (c, [])
                cpu_by_arm[a] += c
        for a in arms:
            src = tie.get(a, a)
            hps = [hp for _, hp in cands[src]]
            c_fin = max(unit_cost(bench, a, hp) * n_stream
                        + unit_cost(bench, a, hp, "c_pred") * fin_items for hp in hps)
            if a == "A1_replica":
                c_fin += null_draws * (tn["t_timeconstant"] + tn["t_spectrum"]
                                       + 2 * n_test * max(unit_cost(bench, a, hp, "c_pred")
                                                          for hp in hps))
            deps = [(task, "sel", src, ci) for ci, _ in cands[src]]
            for s in range(seeds):
                jobs[(task, "fin", a, s)] = (c_fin, deps)
                cpu_by_arm[a] += c_fin
        if packed:
            all_jobs.update(jobs)
            if task != tasks[-1]:
                continue
            jobs = all_jobs
            task = "packed"
        # list scheduling, longest ready job first
        done_at = {}
        free = [0.0] * workers
        heapq.heapify(free)
        remaining = dict(jobs)
        t_now = 0.0
        running = []
        while remaining or running:
            ready = [j for j, (c, d) in remaining.items() if all(x in done_at for x in d)]
            ready.sort(key=lambda j: -remaining[j][0])
            while ready and len(running) < workers:
                j = ready.pop(0)
                c, d = remaining.pop(j)
                start = max(t_now, max([done_at[x] for x in d], default=0.0))
                heapq.heappush(running, (start + c, j))
            t_end, j = heapq.heappop(running)
            t_now = t_end
            done_at[j] = t_end
        per_task[task] = t_now
        total += t_now
    return {"per_task_wall_s": per_task, "total_wall_s": total, "cpu_s_by_arm": cpu_by_arm,
            "critical_path_note": "list scheduling, longest ready job first; finals at max cand cost",
            "cpu_s_total": sum(cpu_by_arm.values())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench-json", default=os.path.join(ROOT, "results", "stage1", "bench_costs.json"))
    ap.add_argument("--rebench", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--bench-samples", type=int, default=100)
    ap.add_argument("--bench-items", type=int, default=150)
    args = ap.parse_args()
    if args.rebench or not os.path.exists(args.bench_json):
        t0 = time.perf_counter()
        bench = run_bench(args.workers, args.bench_samples, args.bench_items)
        bench["bench_wall_s"] = time.perf_counter() - t0
        os.makedirs(os.path.dirname(args.bench_json), exist_ok=True)
        with open(args.bench_json, "w") as f:
            json.dump(bench, f, indent=1)
    else:
        bench = json.load(open(args.bench_json))
    print(f"bench: {len(bench['units'])} units, loadavg during/after {bench['loadavg']}")
    print(f"{'arm':20s} {'n_hid':>5s} {'ms/sample':>10s} {'ms/sample cpu':>13s} {'ms/item':>8s} {'ms/item cpu':>11s}")
    for u in bench["units"]:
        print(f"{u['arm']:20s} {str(u['n_hid']):>5s} {1e3 * u['c_train']:10.2f} "
              f"{1e3 * u['c_train_cpu']:13.2f} {1e3 * u['c_pred']:8.2f} {1e3 * u['c_pred_cpu']:11.2f}")
    print(f"nulls: time-constant {bench['nulls']['t_timeconstant']:.1f}s, spectrum "
          f"{bench['nulls']['t_spectrum']:.3f}s")
    print()
    global COST_SUFFIX
    out = {}
    for suffix, label_c in (("", "wall under bench load"), ("_cpu", "CPU s (unloaded proxy)")):
        COST_SUFFIX = suffix
        print(f"--- costs = {label_c}; W = {args.workers} workers; T1+T2+T3, stream 3000, 3 seeds, "
              f"3 null draws ---")
        for k in (6, 4, 3, 2):
            for packed in (False, True):
                for tie_b in (False, True):
                    sim = simulate(bench, ["T1", "T2", "T3"], 3000, k, 3, args.workers, 3,
                                   packed=packed, tie_b=tie_b)
                    lab = f"k{k} {'packed' if packed else 'sequential'}{' B-tied' if tie_b else ''}"
                    out[f"{label_c} | {lab}"] = sim
                    pt = sim["per_task_wall_s"]
                    det = ", ".join(f"{t} {v / 60:.1f}" for t, v in pt.items())
                    print(f"  {lab:24s} total {sim['total_wall_s'] / 60:6.1f} min  ({det})  "
                          f"CPU {sim['cpu_s_total'] / 3600:5.2f} h, B share "
                          f"{sim['cpu_s_by_arm']['B_precise'] / sim['cpu_s_total']:.0%}")
    COST_SUFFIX = ""
    top = simulate(bench, ["T1", "T2", "T3"], 3000, 6, 3, args.workers, 3)["cpu_s_by_arm"]
    print("\nCPU minutes by arm (k6, wall-under-load costs, all 3 tasks):")
    for a, v in sorted(top.items(), key=lambda kv: -kv[1]):
        print(f"  {a:20s} {v / 60:7.1f}")
    print("\nk=6 candidate n_hid per arm (deterministic draw):")
    for a in R.ALL_ARMS:
        c, _ = R.draw_candidates(a, 6, R.DEFAULT_SELECTION_SEED)
        print(f"  {a:20s} {[hp.get('n_hid') for _, hp in c]}")
    with open(args.bench_json.replace(".json", "_sim.json"), "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
