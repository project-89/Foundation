#!/usr/bin/env python3
"""
Hardened Confirmatory Launcher for Mute-Home Part B (`d402_mute_home_partB`).

Implements Opus 5.5 R6, R9, R10, R11, N5:
  - Clears inherited ORGANISM_* / PROBE_* / HISTORY_* / NUMBA_* / PYTHONOPTIMIZE before setting locked env.
  - Uses study-private pre-warmed NUMBA_CACHE_DIR strictly outside the git repo (N5).
  - Refuses to overwrite existing artifacts unless --allow-rerun-killed is explicitly passed (logged in manifest.jsonl!).
  - Tees every child's stdout/stderr to <run>.log.
  - Enforces R6 descendant-commit git lock & refuses --per-combo != 256 or --gate-base-cfg-json in confirmatory mode.
  - Enables PROBE_LAW_TRACE=1, PROBE_CERT=1, PROBE_LOG_R0=1, PROBE_QUIET=1, PROBE_REQUIRE_EXACT_KERNEL=1,
    ORGANISM_REQUIRE_EXACT_KERNEL=1, and real PROBE_FINAL_PKL=<out>.final.pkl.
  - Passes explicit per_cue=96, eval_reps=24 on Cohort 2 Gate and records law_trace_codes & runtime_record.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import subprocess
import sys
import time

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
EXP_ROOT = os.path.join(REPO_ROOT, "experiments")
RUN_PROBE = os.path.join(EXP_ROOT, "lm_core", "organism", "studies", "d1213_law", "run_probe.py")

if HERE not in sys.path:
    sys.path.insert(0, HERE)
from analyze_partb import (  # noqa: E402
    LOCKED_COHORT1_EXTRA,
    LOCKED_COHORT2_FCXP0KSL_CFG,
    verify_git_lock,
)

DEFAULT_OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_partb_runs"


def build_clean_locked_env(numba_cache_dir: str) -> dict[str, str]:
    """R10: Clear inherited ORGANISM_*/PROBE_*/HISTORY_*/NUMBA_*/PYTHONOPTIMIZE and set exact locked env."""
    env = {
        k: v for k, v in os.environ.items()
        if not (k.startswith(("ORGANISM_", "PROBE_", "HISTORY_", "NUMBA_")) or k == "PYTHONOPTIMIZE")
    }
    env.update({
        "OMP_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
        "VECLIB_MAXIMUM_THREADS": "1",
        "NUMBA_NUM_THREADS": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "ORGANISM_KERNEL": "exact",
        "ORGANISM_SPARSE": "0",
        "ORGANISM_NOISE_THREAD": "0",
        "PROBE_REQUIRE_EXACT_KERNEL": "1",
        "ORGANISM_REQUIRE_EXACT_KERNEL": "1",
        "HISTORY_VOCAB": "16",
        "PROBE_CERT": "1",
        "PROBE_LOG_R0": "1",
        "PROBE_LAW_TRACE": "1",
        "PROBE_QUIET": "1",
        "NUMBA_CACHE_DIR": numba_cache_dir,
        "PYTHONPATH": EXP_ROOT,
    })
    return env


def append_manifest(out_dir: str, entry: dict) -> None:
    os.makedirs(out_dir, exist_ok=True)
    mf = os.path.join(out_dir, "manifest.jsonl")
    with open(mf, "a") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")


def prewarm_exact_kernel(numba_cache_dir: str) -> None:
    """N5: Pre-warm ONLY the exact kernel into the study-private NUMBA_CACHE_DIR."""
    os.makedirs(numba_cache_dir, exist_ok=True)
    marker = os.path.join(numba_cache_dir, ".exact_prewarmed")
    if os.path.exists(marker):
        return
    env = build_clean_locked_env(numba_cache_dir)
    code = (
        "from lm_core.organism import dynamics, gate; "
        "from lm_core.organism.worlds import make_bandit_world; "
        "dynamics.enforce_exact_kernel_if_required(); "
        "w = make_bandit_world(105, width=16); "
        "o = gate.make_organism({'selection':'physical','registers':8,'width':16,'bank':48,'bank_source':'slots'}, w, 105); "
        "o.substrate.run(2); print('EXACT_KERNEL_PREWARMED')"
    )
    subprocess.run([sys.executable, "-c", code], env=env, check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    with open(marker, "w") as f:
        f.write(time.strftime("%Y-%m-%dT%H:%M:%SZ\n", time.gmtime()))


def run_cohort1_one(
    seed: int, arm: str, out_dir: str, numba_cache: str, git_info: dict, *,
    per_combo: int = 256, depth: int = 32, allow_rerun_killed: bool = False, dev_dryrun: bool = False,
) -> str:
    if os.path.abspath(out_dir).startswith(os.path.abspath(REPO_ROOT)):
        raise RuntimeError(f"R6: Cohort 1 output dir {out_dir} must live OUTSIDE git repo {REPO_ROOT}")
    os.makedirs(out_dir, exist_ok=True)
    out_json = os.path.join(out_dir, f"C1_d{depth}_{seed}_{arm}.json")
    out_pkl = out_json[:-len(".json")] + ".final.pkl"
    log_path = out_json[:-len(".json")] + ".log"

    if os.path.exists(out_json) and not allow_rerun_killed:
        raise FileExistsError(f"R10: refusing to overwrite existing artifact {out_json} (pass --allow-rerun-killed only for killed jobs)")

    prewarm_exact_kernel(numba_cache)
    extra = dict(LOCKED_COHORT1_EXTRA)
    extra["bank_target"] = arm
    env = build_clean_locked_env(numba_cache)
    env["PROBE_FINAL_PKL"] = out_pkl
    cmd = [sys.executable, RUN_PROBE, str(seed), "8", str(depth), out_json, str(per_combo), json.dumps(extra)]

    t0 = time.time()
    append_manifest(out_dir, {
        "event": "launch", "cohort": "cohort1", "seed": seed, "arm": arm, "per_combo": per_combo, "depth": depth,
        "allow_rerun_killed": allow_rerun_killed, "dev_dryrun": dev_dryrun, "git_head": git_info["git_head"],
        "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "out_json": out_json,
    })
    with open(log_path, "w") as lf:
        p = subprocess.run(cmd, env=env, stdout=lf, stderr=subprocess.STDOUT)
    if p.returncode != 0:
        append_manifest(out_dir, {
            "event": "failed", "cohort": "cohort1", "seed": seed, "arm": arm, "returncode": p.returncode,
            "seconds": round(time.time() - t0, 2), "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        })
        raise RuntimeError(f"Cohort 1 run failed (rc={p.returncode}); see {log_path}")

    append_manifest(out_dir, {
        "event": "completed", "cohort": "cohort1", "seed": seed, "arm": arm,
        "seconds": round(time.time() - t0, 2), "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    })
    return out_json


def run_cohort2_one(
    seed: int, arm: str, out_dir: str, numba_cache: str, git_info: dict, *,
    allow_rerun_killed: bool = False, dev_dryrun: bool = False,
) -> list[str]:
    if os.path.abspath(out_dir).startswith(os.path.abspath(REPO_ROOT)):
        raise RuntimeError(f"R6: Cohort 2 output dir {out_dir} must live OUTSIDE git repo {REPO_ROOT}")
    arm_dir = os.path.join(out_dir, arm)
    os.makedirs(arm_dir, exist_ok=True)
    prewarm_exact_kernel(numba_cache)

    env = build_clean_locked_env(numba_cache)
    # Run in a clean child process so inherited env is 100% sanitized (R10)
    written = []
    for part in ("life", "controls"):
        out_p = os.path.join(arm_dir, f"FCXP0KSL_bt-{arm}_R64_W64_{part}_{seed}.json")
        log_p = out_p[:-len(".json")] + ".log"
        if os.path.exists(out_p) and not allow_rerun_killed:
            raise FileExistsError(f"R10: refusing to overwrite existing artifact {out_p}")
        append_manifest(out_dir, {
            "event": "launch", "cohort": "cohort2", "seed": seed, "arm": arm, "part": part,
            "allow_rerun_killed": allow_rerun_killed, "dev_dryrun": dev_dryrun, "git_head": git_info["git_head"],
            "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "out_json": out_p,
        })
        child_code = (
            "import json, os, platform, sys, time, numpy as np\n"
            "import numba, llvmlite\n"
            "from lm_core.organism import dynamics, gate\n"
            "dynamics.enforce_exact_kernel_if_required()\n"
            f"cfg = {repr(dict(LOCKED_COHORT2_FCXP0KSL_CFG, bank_target=arm))}\n"
            f"seed, part, arm, out_p, git_head = {seed!r}, {part!r}, {arm!r}, {out_p!r}, {git_info['git_head']!r}\n"
            "exp_code = str(dynamics.resolve_bank_target(arm))\n"
            "counts = {}\n"
            "orig_run = dynamics._run\n"
            "def _traced(sub, *a, **kw):\n"
            "    c = str(dynamics.substrate_bank_target(sub))\n"
            "    counts[c] = counts.get(c, 0) + 1\n"
            "    return orig_run(sub, *a, **kw)\n"
            "t0 = time.time()\n"
            "dynamics._run = _traced\n"
            "try:\n"
            "    rec = gate.run_part(part, seed, cfg, per_cue=96, eval_reps=24)\n"
            "finally:\n"
            "    dynamics._run = orig_run\n"
            "if set(counts.keys()) != {exp_code} or counts.get(exp_code, 0) <= 0:\n"
            "    raise RuntimeError(f'Gate law-trace violation: {counts}')\n"
            "rec.update({\n"
            "    'name': 'FCXP0KSL', 'config': cfg, 'bank_target': arm, 'part': part, 'seed': seed,\n"
            "    'per_cue': 96, 'eval_reps': 24,\n"
            "    'seconds': round(time.time() - t0, 2),\n"
            "    'law_trace_codes': counts,\n"
            "    'partb_env': {'ORGANISM_KERNEL': dynamics.KERNEL, 'ORGANISM_SPARSE': int(dynamics.SPARSE), 'ORGANISM_NOISE_THREAD': int(dynamics.NOISE_THREAD), 'git_commit': git_head},\n"
            "    'runtime_record': {'resolved_kernel': dynamics.KERNEL, 'sparse': bool(dynamics.SPARSE), 'noise_thread': bool(dynamics.NOISE_THREAD), 'optimize': int(sys.flags.optimize), 'numpy_version': np.__version__, 'numba_version': numba.__version__, 'llvmlite_version': llvmlite.__version__, 'machine': platform.machine(), 'git_head': git_head, 'law_trace_codes': counts},\n"
            "})\n"
            "with open(out_p + '.tmp', 'w') as f: json.dump(rec, f, indent=1)\n"
            "os.replace(out_p + '.tmp', out_p)\n"
            "print(f'OK gate {arm} {part} seed={seed} calls={counts}')\n"
        )
        t0 = time.time()
        with open(log_p, "w") as lf:
            p = subprocess.run([sys.executable, "-c", child_code], env=env, stdout=lf, stderr=subprocess.STDOUT)
        if p.returncode != 0:
            append_manifest(out_dir, {
                "event": "failed", "cohort": "cohort2", "seed": seed, "arm": arm, "part": part,
                "returncode": p.returncode, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            })
            raise RuntimeError(f"Cohort 2 Gate failed (rc={p.returncode}); see {log_p}")
        append_manifest(out_dir, {
            "event": "completed", "cohort": "cohort2", "seed": seed, "arm": arm, "part": part,
            "seconds": round(time.time() - t0, 2), "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        })
        written.append(out_p)
    return written


def main():
    ap = argparse.ArgumentParser(description="Hardened Mute-Home Part B Launcher (d402)")
    ap.add_argument("--cohort", choices=("cohort1", "cohort2"), required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--arm", choices=("monopole", "unit0_phasor", "power_ceiling"), required=True)
    ap.add_argument("--out-dir", default=DEFAULT_OUT_ROOT)
    ap.add_argument("--numba-cache", default=os.path.join(DEFAULT_OUT_ROOT, ".numba_cache_exact"))
    ap.add_argument("--lock-commit", default=None)
    ap.add_argument("--allow-rerun-killed", action="store_true")
    ap.add_argument("--per-combo", type=int, default=256, help="DEV-ONLY override (refused without --dev-dryrun)")
    ap.add_argument("--depth", type=int, default=32, help="DEV-ONLY override (refused without --dev-dryrun)")
    ap.add_argument("--dev-dryrun", action="store_true")
    args = ap.parse_args()

    if (not args.dev_dryrun) and (args.per_combo != 256 or args.depth != 32):
        raise SystemExit("R10: --per-combo and --depth overrides are forbidden in confirmatory mode!")

    git_info = verify_git_lock(args.lock_commit, dev_dryrun=args.dev_dryrun)
    if args.cohort == "cohort1":
        if args.arm == "power_ceiling":
            raise SystemExit("S9: power_ceiling is NOT run on Cohort 1")
        p = run_cohort1_one(
            args.seed, args.arm, args.out_dir, args.numba_cache, git_info,
            per_combo=args.per_combo, depth=args.depth,
            allow_rerun_killed=args.allow_rerun_killed, dev_dryrun=args.dev_dryrun,
        )
        print(f"OK cohort1 {p}", flush=True)
    else:
        ps = run_cohort2_one(
            args.seed, args.arm, args.out_dir, args.numba_cache, git_info,
            allow_rerun_killed=args.allow_rerun_killed, dev_dryrun=args.dev_dryrun,
        )
        print(f"OK cohort2 {ps}", flush=True)


if __name__ == "__main__":
    main()
