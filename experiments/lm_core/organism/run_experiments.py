#!/usr/bin/env python3
"""
RUNNING EXPERIMENTS: many seeds, many parts, a few worker processes
===================================================================

One organism takes seconds to minutes to live through one part of the Gate (gate.py), and a claim needs several
seeds, so experiments are batches of independent JOBS. A job is

    (config, part, cues, seed)

    config   a plain dict of Organism arguments (gate.py explains): which organism
    part     which test: life, controls, ladder, G1, G2, chain, similar, or ladder_n / ladder_n_reads /
             ladder_n_shuffled (the scaling study's ladders, which learn `cues` cues)
    cues     only for the ladder_n parts: how many cues to learn (0 for the others)
    seed     the number that grows the organism and its world

This script builds every combination you ask for, runs them in a pool of worker processes, writes ONE JSON FILE PER
JOB into an output folder, and prints a short summary. A job whose result file already exists is skipped, so an
interrupted run is resumed by running the same command again (a file is written to a temporary name first and renamed,
so a crash never leaves a half-written result that would be mistaken for a finished job). To redo a job, delete its file.

It depends only on this package (nothing from the v15 folder).


EXAMPLES (from the repository root)
-----------------------------------

    # the unified organism's Gate life and chain on seeds 241-244, two workers, 8 presentations per cue (a smoke run)
    python3 experiments/lm_core/organism/run_experiments.py --configs unified --parts life,chain \\
        --seeds 241,242,243,244 --per-cue 8 --workers 2 --out runs/smoke

    # a ladder of 96 cues at 64 registers
    python3 experiments/lm_core/organism/run_experiments.py --configs screen --registers 64 --parts ladder_n \\
        --cues 96 --seeds 101,102 --eval-reps 12 --out runs/ladder96

    # physical selection at width 64
    python3 experiments/lm_core/organism/run_experiments.py --configs physical --registers 64 --width 64 \\
        --parts ladder_n --cues 24 --seeds 101 --out runs/physical64

    # your own organism: any Organism arguments, by name
    python3 experiments/lm_core/organism/run_experiments.py \\
        --config-json '{"mine": {"selection": "screen", "beat": true, "race_size": 3}}' --configs mine ...

    # score the Gate's rungs from a finished folder
    python3 experiments/lm_core/organism/run_experiments.py --score --configs unified --seeds 241,242 --out runs/gate


THE WORKER CAP
--------------

`--workers` is the most processes that run at once (default 2). The processes are started fresh ("spawn"), one job
each, so a long run does not accumulate memory. Machine-wide the project allows about 8 compute workers in all, shared
with whoever else is running: check before raising it. Every worker is limited to one BLAS thread.

Result file name: <config>_R<registers>_W<width>_<part>[<cues>]_<seed>.json, holding the part's record plus the job's
parameters (config, part, cues, seed, per_cue, eval_reps, seconds).
"""

from __future__ import annotations

import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import glob  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

if __package__ in (None, ""):
    # Run as a script: put experiments/ on the path so the package imports as lm_core.organism (the bare name
    # `organism` belongs to an older file in the nursery folder).
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from lm_core.organism import dynamics, gate  # noqa: E402
from lm_core.organism.organism import canonical_config_tag_dict, validate_organism_config  # noqa: E402

# The three configurations with published results (README: "The three configurations with published results").
PRESETS = {
    "unified": {"selection": "screen", "beat": True},
    "screen": {"selection": "screen", "beat": False},
    "physical": {"selection": "physical"},
}
LADDER_PARTS = ("ladder_n", "ladder_n_reads", "ladder_n_shuffled")


def _jsonable(value):
    """Numpy numbers and arrays become plain JSON values."""
    if hasattr(value, "tolist"):
        return value.tolist()
    return str(value)


def result_name(job: dict) -> str:
    cfg = job["config"]
    tag_cfg = canonical_config_tag_dict(cfg)
    bt_suffix = f"_bt-{tag_cfg['bank_target']}" if "bank_target" in tag_cfg else ""
    cues = job["cues"] if job["part"] in LADDER_PARTS else ""
    return (
        f"{job['name']}{bt_suffix}_R{cfg.get('registers', 16)}_W{cfg.get('width', 16)}_"
        f"{job['part']}{cues}_{job['seed']}.json"
    )


def run_job(job: dict) -> tuple:
    """Run one job in this process and write its result file (atomically). Returns (file name, seconds)."""
    validate_organism_config(job["config"])
    dynamics.enforce_exact_kernel_if_required()
    t0 = time.time()
    record = gate.run_part(job["part"], job["seed"], job["config"], job["per_cue"], job["eval_reps"], job["cues"])
    record.update({"name": job["name"], "config": job["config"],
                   "bank_target": job["config"].get("bank_target", "monopole"),
                   "part": job["part"], "cues": job["cues"],
                   "seed": job["seed"], "per_cue": job["per_cue"], "eval_reps": job["eval_reps"],
                   "seconds": round(time.time() - t0, 1)})
    path = os.path.join(job["out"], result_name(job))
    with open(path + ".tmp", "w") as f:
        json.dump(record, f, indent=1, default=_jsonable)
    os.replace(path + ".tmp", path)
    return os.path.basename(path), record["seconds"]


def make_jobs(configs: dict, parts, cue_counts, seeds, per_cue, eval_reps, out) -> list:
    """Every (config, part, cues, seed) combination. Parts that do not take `cues` appear once, not once per count."""
    jobs = []
    for name, config in configs.items():
        for part in parts:
            for cues in (cue_counts if part in LADDER_PARTS else [0]):
                for seed in seeds:
                    jobs.append({"name": name, "config": config, "part": part, "cues": cues, "seed": seed,
                                 "per_cue": per_cue, "eval_reps": eval_reps, "out": out})

    def cost(j):                     # the longest jobs first, so the pool does not end waiting on one straggler
        width, registers = j["config"].get("width", 16), j["config"].get("registers", 16)
        trials = j["cues"] if j["part"] in LADDER_PARTS else {"life": 14, "chain": 12, "controls": 24}.get(j["part"], 18)
        return (2 * width + 2 * registers) * trials
    return sorted(jobs, key=cost, reverse=True)


def load_results(out: str, name: str) -> dict:
    """Result files of one config in a folder, keyed by (part, seed) as gate.score wants them."""
    found = {}
    for path in glob.glob(os.path.join(out, f"{name}_*.json")):
        with open(path) as f:
            r = json.load(f)
        if r.get("name") == name:
            found[(r["part"], r["seed"])] = r
    return found


def summarize(out: str, jobs: list) -> None:
    """One line per (config, part, cues): the main number, averaged over seeds, with its range."""
    keys = {"life": ("A_after_A", "A_after_B"), "controls": ("frozen_A", "shuffled_A"), "ladder": ("A12", "A24"),
            "G1": ("native_test",), "G2": ("native_test",), "chain": ("chain", "a_only", "b_only"),
            "similar": ("A_kept",), "ladder_n": ("acc", "train_success"), "ladder_n_reads": ("acc", "acc_screen_off", "acc_top1"),
            "ladder_n_shuffled": ("acc",)}
    groups = {}
    for job in jobs:
        path = os.path.join(out, result_name(job))
        if os.path.exists(path):
            groups.setdefault((job["name"], job["part"], job["cues"]), []).append(path)
    print("summary (mean [min-max] over seeds):")
    for (name, part, cues), paths in sorted(groups.items()):
        records = [json.load(open(p)) for p in paths]
        fields = []
        for key in keys.get(part, ()):
            xs = [r[key] for r in records if r.get(key) is not None]
            if xs:
                fields.append(f"{key} {np.mean(xs):.3f} [{min(xs):.3f}-{max(xs):.3f}]")
        label = f"{name} {part}{cues if cues else ''}"
        print(f"  {label:34s} {len(records)} seeds  " + "  ".join(fields))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Run organism experiments: jobs = (config, part, cues, seed).")
    ap.add_argument("--configs", default="unified", help=f"comma list of config names: {sorted(PRESETS)} or your own "
                                                         "(see --config-json)")
    ap.add_argument("--config-json", default="", help='extra configs: \'{"name": {"selection": "screen", ...}}\'')
    ap.add_argument("--registers", type=int, default=None, help="override the configs' register count")
    ap.add_argument("--width", type=int, default=None, help="override the configs' width (16 or 64)")
    ap.add_argument("--parts", default="life", help=f"comma list of parts: {','.join(gate.PARTS)} and {','.join(LADDER_PARTS)}")
    ap.add_argument("--cues", default="24", help="comma list of cue counts, for the ladder_n parts")
    ap.add_argument("--seeds", default="241", help="comma list of seeds")
    ap.add_argument("--per-cue", type=int, default=gate.PER_CUE, help="presentations per cue while learning")
    ap.add_argument("--eval-reps", type=int, default=gate.EVAL_REPS, help="evaluation presentations per cue")
    ap.add_argument("--workers", type=int, default=2, help="the most processes running at once")
    ap.add_argument("--out", default="organism_runs", help="folder for the result files")
    ap.add_argument("--score", action="store_true", help="score the Gate's rungs from the folder; run nothing")
    a = ap.parse_args(argv)

    known = {**PRESETS, **(json.loads(a.config_json) if a.config_json else {})}
    names = [n for n in a.configs.split(",") if n]
    unknown = [n for n in names if n not in known]
    if unknown:
        ap.error(f"unknown config(s) {unknown}; known: {sorted(known)}")
    configs = {}
    for n in names:
        configs[n] = dict(known[n])
        if a.registers is not None:
            configs[n]["registers"] = a.registers
        if a.width is not None:
            configs[n]["width"] = a.width
    seeds = [int(s) for s in a.seeds.split(",") if s]
    parts = [p for p in a.parts.split(",") if p]
    cue_counts = [int(c) for c in a.cues.split(",") if c]

    if a.score:
        for n in configs:
            print(f"== {n} ==")
            gate.score(load_results(a.out, n), seeds)
        return

    os.makedirs(a.out, exist_ok=True)
    jobs = make_jobs(configs, parts, cue_counts, seeds, a.per_cue, a.eval_reps, a.out)
    todo = [j for j in jobs if not os.path.exists(os.path.join(a.out, result_name(j)))]
    print(f"{len(jobs)} jobs, {len(jobs) - len(todo)} already done, {len(todo)} to run, {a.workers} workers", flush=True)
    if todo:
        with mp.get_context("spawn").Pool(min(a.workers, len(todo)), maxtasksperchild=1) as pool:
            for name, seconds in pool.imap_unordered(run_job, todo):
                print(f"done {name} ({seconds}s)", flush=True)
    summarize(a.out, jobs)


if __name__ == "__main__":
    main()
