#!/usr/bin/env python3
"""
Pre-Registration Lock Writer (`lock_prereg.py`) for Experiment 2 (`v1_mouth_arbitration`).
Locks SHA-256 digests of ALL scripts + `dev_tune.json` + exact `v1`-core tree hash BEFORE
a single fresh seed (241-260) is ever executed!
"""
from __future__ import annotations

import datetime
import glob
import json
import os
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_mouth_arbitration"
RUNS_DIR = os.path.join(OUT_ROOT, "runs")
sys.path.insert(0, OUT_ROOT)

from arbitrated_organ import G2_PERM, code_sha256
from run_experiments import (
    ARBITRATED_STUDENT_CONFIG,
    BASELINE_D393_J16_CONFIG,
    RATE_MATCHED_NULL_P,
    collect_v1_provenance,
)


def main():
    fresh_existing = glob.glob(os.path.join(RUNS_DIR, "fresh_*.json")) + glob.glob(
        os.path.join(RUNS_DIR, "s9_fresh_*.json")
    )
    if fresh_existing:
        raise RuntimeError(f"REFUSING TO LOCK: found {len(fresh_existing)} existing fresh run files: {fresh_existing[:3]}")

    n4_path = os.path.join(RUNS_DIR, "n4_v1.json")
    if not os.path.exists(n4_path):
        raise RuntimeError("Run `n4_v1` first before locking PREREG_LOCK.json!")
    n4 = json.load(open(n4_path))
    if not n4["n4_active_op_branch_bit_identity"]["pass"]:
        raise RuntimeError("N4 bit-identity did NOT pass!")
    for gname, g in n4["gradchecks"].items():
        if not g["pass"]:
            raise RuntimeError(f"Gradcheck {gname} did NOT pass!")

    dev_tune_path = os.path.join(OUT_ROOT, "dev_tune.json")
    if not os.path.exists(dev_tune_path):
        raise RuntimeError("Compile `dev_tune.json` via `summarize_dev` before locking!")

    prov = collect_v1_provenance()
    lock_files = [
        "arbitrated_organ.py",
        "run_experiments.py",
        "lock_prereg.py",
        "generate_report.py",
        "dev_tune.json",
    ]
    shas = {fn: code_sha256(os.path.join(OUT_ROOT, fn)) for fn in lock_files}

    lock = {
        "locked_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fresh_runs_present_at_lock_time": 0,
        "fresh_factor_seeds": list(range(241, 261)),
        "n_fresh_factor_seeds": 20,
        "fresh_s9_seeds": list(range(241, 251)),
        "n_fresh_s9_seeds": 10,
        "canonical_split": "10_train_6_held_out",
        "per_cue": 96,
        "eval_reps": 24,
        "tag": 60,
        "g2_perm": list(G2_PERM),
        "v1_core_tree_sha256": prov["v1_core_tree_sha256"],
        "v1_core_max_mtime_utc": prov["v1_core_max_mtime_utc"],
        "foundation_lean_integrate2_head": prov["foundation_lean_integrate2_head"],
        "env_overrides": {
            "ORGANISM_SPARSE": "0",
            "ORGANISM_NOISE_THREAD": "0",
            "PYTHONDONTWRITEBYTECODE": "1",
            "OMP_NUM_THREADS": "1",
            "OPENBLAS_NUM_THREADS": "1",
            "NUMBA_NUM_THREADS": "1",
        },
        "script_sha256": shas,
        "baseline_d393_J16_config": dict(BASELINE_D393_J16_CONFIG),
        "arbitrated_student_config": dict(ARBITRATED_STUDENT_CONFIG),
        "rate_matched_null_p": RATE_MATCHED_NULL_P,
        "factor_arms": [
            "baseline_d393_J16_g2_perm",
            "arbitrated_student_g2",
            "arbitrated_student_g2_perm",
            "arbitrated_student_xor",
            "arbitrated_student_rate_matched_null",
        ],
        "s9_arms": ["baseline_d393_J16", "arbitrated_student"],
        "preregistered_endpoints": {
            "E1_g2_survival": "arbitrated_student_g2 lower 95% t-CI > 0.50",
            "E2_g2_perm_order_free_rescue": "arbitrated_student_g2_perm lower 95% t-CI > 0.50",
            "E3_beats_d393_baseline_on_g2_perm": "arbitrated_student_g2_perm > baseline_d393_J16_g2_perm (paired Wilcoxon 1-sided p < 0.05)",
            "E4_s4_equivariance": "arbitrated_student_g2 vs arbitrated_student_g2_perm statistically indistinguishable (two-sided Wilcoxon p > 0.05 or |diff| < 0.15)",
            "E5_beats_xor_impossible_rule": "Both arbitrated_student_g2 and arbitrated_student_g2_perm > arbitrated_student_xor (paired Wilcoxon 1-sided p < 0.05)",
            "E6_beats_rate_matched_null": "Both arbitrated_student_g2 and arbitrated_student_g2_perm > arbitrated_student_rate_matched_null (paired Wilcoxon 1-sided p < 0.01)",
            "E7_s9_arbitration_fix": "On fresh S9 (n=10, 241-250, 256-cue uncapped stream), arbitrated_student trigger rate < 0.001 (0.1%) AND post-stream Set-A retention >= 0.95 with 0 Set-A mouth flips, strictly beating baseline_d393_J16 trigger/flip rates",
        },
        "note_on_scientific_honesty": "All endpoints, configs, and scripts are SHA-256 locked strictly BEFORE executing any fresh seed 241-260. Every pass and fail will be reported verbatim from disk.",
    }
    p = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
    with open(p, "w") as f:
        json.dump(lock, f, indent=2)
    print(f"[PREREG_LOCK] Locked {p} at {lock['locked_utc']} | v1_tree={lock['v1_core_tree_sha256']}", flush=True)
    for k, v in shas.items():
        print(f"  {k:22s}: {v}", flush=True)


if __name__ == "__main__":
    main()
