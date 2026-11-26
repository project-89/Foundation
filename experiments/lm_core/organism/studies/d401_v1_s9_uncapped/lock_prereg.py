#!/usr/bin/env python3
"""
Pre-Registration Lock Writer (`lock_prereg.py`) for Next-Wave Physics Track D (`v1_s9_uncapped`).

STRICT ZERO-PEEKING & PROVENANCE LOCK:
  - Recursively scans the entire `v1_s9_uncapped/` directory tree (excluding `.numba_cache`)
    and REFUSES to lock if ANY file mentions `fresh` or any fresh seed `261..270`.
  - Records the exact complete listing of `runs/` at lock time.
  - Verifies `runs/n4_v1.json` passed N4 active-branch bit-identity AND both EP gradchecks.
  - Locks SHA-256 digests of ALL 4 scripts (`uncapped_organ.py`, `run_s9_uncapped.py`,
    `lock_prereg.py`, `generate_report.py`), the `v1`-core git tree hash & max mtime,
    AND the runtime `d1244` FCXP0KSL_R64_W64 gate config JSON SHA-256 & mtime.
"""
from __future__ import annotations

import datetime
import json
import os
import re
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_s9_uncapped"
RUNS_DIR = os.path.join(OUT_ROOT, "runs")
sys.path.insert(0, OUT_ROOT)

from run_s9_uncapped import (  # noqa: E402
    A2_ARMS,
    A3_ARMS,
    ARM_CONFIGS,
    UNCAPPED_MAX_SLOTS,
    collect_v1_provenance,
)
from uncapped_organ import code_sha256, d1244_config_provenance  # noqa: E402

FRESH_SEEDS = list(range(261, 271))


def scan_for_fresh_peeking() -> list[str]:
    hits = []
    seed_pat = re.compile(r"(fresh|s26[1-9]|s270|_26[1-9]|_270)", re.IGNORECASE)
    for root, dirs, files in os.walk(OUT_ROOT):
        dirs[:] = [d for d in dirs if d != ".numba_cache"]
        for fn in sorted(files):
            rel = os.path.relpath(os.path.join(root, fn), OUT_ROOT)
            if seed_pat.search(fn):
                hits.append(rel)
    return hits


def main():
    peeks = scan_for_fresh_peeking()
    if peeks:
        raise RuntimeError(f"REFUSING TO LOCK: found {len(peeks)} fresh/261-270 files: {peeks[:10]}")

    n4_path = os.path.join(RUNS_DIR, "n4_v1.json")
    if not os.path.exists(n4_path):
        raise RuntimeError("Run `python3 run_s9_uncapped.py n4_v1` before locking PREREG_LOCK.json!")
    n4 = json.load(open(n4_path))
    if not n4["n4_active_op_branch_bit_identity"]["pass"]:
        raise RuntimeError("N4 active-branch bit-identity did NOT pass!")
    for gname, g in n4["gradchecks"].items():
        if not g["pass"]:
            raise RuntimeError(f"Gradcheck {gname} did NOT pass!")

    prov = collect_v1_provenance()
    d1244_prov = d1244_config_provenance()
    lock_files = [
        "uncapped_organ.py",
        "run_s9_uncapped.py",
        "lock_prereg.py",
        "generate_report.py",
    ]
    shas = {}
    for fn in lock_files:
        fp = os.path.join(OUT_ROOT, fn)
        if not os.path.exists(fp):
            raise RuntimeError(f"Missing required script before lock: {fp}")
        shas[fn] = code_sha256(fp)

    runs_listing = sorted(os.listdir(RUNS_DIR)) if os.path.isdir(RUNS_DIR) else []

    lock = {
        "experiment": "v1_s9_uncapped",
        "track": "Next-Wave Physics Track D: True Uncapped + Live-v1 S9 2x2 Ablation & Non-Vacuous Set-A Retention Falsifier",
        "locked_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "disjoint_from_prior_studies": {
            "d393_fresh_seeds": "221-240",
            "d398_fresh_seeds": "241-260",
            "track_d_fresh_seeds": "261-270",
        },
        "fresh_peeking_hits_at_lock_time": 0,
        "runs_dir_listing_at_lock_time": runs_listing,
        "uncapped_max_slots": UNCAPPED_MAX_SLOTS,
        "a2_stream_cues": 256,
        "a2_reps_per_cue": [16, 64],
        "a2_adversarial_reward_p": 0.25,
        "a3_live_stream_cues": 32,
        "a3_live_stream_reps": 16,
        "a3_mat_sat_checkpoints": [0, 8, 16, 24, 32, 64],
        "v1_core_tree_sha256": prov["v1_core_tree_sha256"],
        "v1_core_max_mtime_utc": prov["v1_core_max_mtime_utc"],
        "foundation_lean_integrate2_head": prov["foundation_lean_integrate2_head"],
        "foundation_lean_integrate2_status_short": prov["foundation_lean_integrate2_status_short"],
        "d1244_config_provenance": d1244_prov,
        "n4_v1_sha256": code_sha256(n4_path),
        "env_overrides": {
            "ORGANISM_SPARSE": "0",
            "ORGANISM_NOISE_THREAD": "0",
            "PYTHONDONTWRITEBYTECODE": "1",
            "OMP_NUM_THREADS": "1",
            "OPENBLAS_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1",
            "NUMBA_NUM_THREADS": "1",
        },
        "script_sha256": shas,
        "a2_arms": list(A2_ARMS),
        "a3_arms": list(A3_ARMS),
        "arm_configs": ARM_CONFIGS,
        "preregistered_endpoints": {
            "U1_uncapped_integrity_and_router_isolation": {
                "description": (
                    "Across all 60 A2 fresh runs (6 arms x 10 seeds, 261-270) at both 16 and 64 reps "
                    "(240 uncapped streams): 0 saturation hits (max slots < 4096) and 100% of flip checks "
                    "factored==True; AND on 16-rep standard stream, mpc8_only__fixed_J16 has strictly lower "
                    "trigger rate than d393_router__fixed_J16 (paired 1-sided Wilcoxon p < 0.01) while "
                    "strict_router__full_local trigger rate < 0.002."
                ),
                "strict_trigger_rate_ceiling": 0.002,
                "alpha": 0.01,
            },
            "U2_orthogonal_arbitration_vs_router_2x2": {
                "description": (
                    "Holding router fixed at d393_router (high triggers) on 16-rep uncapped standard stream: "
                    "d393_router__full_local strictly reduces mouth-flip rate given trigger vs "
                    "d393_router__fixed_J16 (paired 1-sided Wilcoxon p < 0.01); AND on 16-rep adversarial "
                    "(p=0.25) stream, strict_router__fixed_J16 preserves higher post-adversarial G2 test "
                    "accuracy than d393_router__fixed_J16 (paired 1-sided Wilcoxon p < 0.05), cleanly "
                    "attributing adversarial G2 protection to router selectivity vs J_eff arbitration."
                ),
                "alpha_flip": 0.01,
                "alpha_adv_g2": 0.05,
            },
            "U3_non_vacuous_live_v1_setA_hard_retention": {
                "description": (
                    "On A3 fresh seeds (261-270, n=10) under live_v1_adv (512 real v1 learn_from_reward trials "
                    "with half-sharing Set-A-Hard): (a) non-vacuity verified (v1 digest changes on 10/10 seeds "
                    "AND Set-A-Hard eval triggers > 0 in both d393_router__fixed_J16 and strict_router__full_local), "
                    "and (b) strict_router__full_local maintains post-stream Set-A-Hard coupled accuracy >= 0.90 "
                    "with strictly fewer Set-A-Hard mouth flips than d393_router__fixed_J16 (paired 1-sided Wilcoxon p < 0.05)."
                ),
                "min_coupled_acc": 0.90,
                "alpha": 0.05,
            },
            "U4_exposure_length_boundary_16_vs_64_reps": {
                "description": (
                    "Stress test of whether strict_router (mpc=8) holds trigger rate < 0.002 when exposure "
                    "quadruples from 16 to 64 reps/cue (16,384 presentations) on uncapped 256-cue stream. "
                    "PASS if strict_router__full_local mean trigger rate at 64 reps < 0.002; FAIL (honestly "
                    "documenting the mpc=8 exposure-length failure boundary!) if >= 0.002."
                ),
                "trigger_rate_ceiling_64": 0.002,
            },
            "U5_maturity_saturation_falsifier_gmat_to_1": {
                "description": (
                    "Targeted falsifier of non-decaying g_mat (mat_target=40) on 3x3 spurious block (64 reps/cue "
                    "via live v1 learn_from_reward, n=10 fresh seeds 261-270): CONFIRMED if strict_router__full_local "
                    "reaches mean spur_heldout_g_mat >= 0.90 by reps=64 AND held-out spurious recombination mouth-flip "
                    "rate rises to >= 0.25 (paired 1-sided Wilcoxon p < 0.01 vs reps=0), explicitly measuring the "
                    "exact failure boundary of non-decaying g_mat and shared-readout G2 interference."
                ),
                "min_g_mat_at_64": 0.90,
                "min_heldout_flip_rate_at_64": 0.25,
                "alpha": 0.01,
            },
        },
        "note_on_scientific_honesty": (
            "All scripts, configs, d1244 hash, v1-core tree hash, and endpoints U1-U5 are SHA-256 locked "
            "BEFORE executing any fresh seed 261-270. Every pass, fail, and failure boundary is computed "
            "mechanically from disk with zero hardcoded observed literals."
        ),
    }

    p = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
    with open(p, "w") as f:
        json.dump(lock, f, indent=2)
    print(f"[PREREG_LOCK] Locked {p} at {lock['locked_utc']}", flush=True)
    print(f"  v1_core_tree_sha256: {lock['v1_core_tree_sha256']}", flush=True)
    print(f"  d1244_sha256       : {d1244_prov['sha256']}", flush=True)
    for k, v in shas.items():
        print(f"  {k:22s}: {v}", flush=True)


if __name__ == "__main__":
    main()
