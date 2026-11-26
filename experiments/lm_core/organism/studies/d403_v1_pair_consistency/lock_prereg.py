#!/usr/bin/env python3
"""
Pre-Registration Lock Writer (`lock_prereg.py`) for Wave 4 Track 4B (`d403_v1_pair_consistency`).

STRICT ZERO-PEEKING & PROVENANCE LOCK:
  - Scans `runs/` and the entire `v1_pair_consistency/` directory tree (excluding `.numba_cache`)
    and REFUSES to lock if ANY file name mentions `fresh` or any fresh seed `271..285`.
  - Verifies `runs/n4_v1.json` passed BOTH N4 bit-identity checks (`I_op=0` and `_force_op_off=True`)
    AND both Bank-0 and Bank-1 (zero cross-bank leakage) EP gradchecks.
  - Verifies `v1_core_tree_sha256` matches `3e7b7ef57143efec266ff5b6dfb3a4ad95b69c3b467c68c4183a94e16f16db52`
    and `experiments/lm_core/organism/` working tree is clean.
  - Records SHA-256 digests of ALL 4 locked scripts (`pair_consistency_organ.py`, `run_d403.py`,
    `lock_prereg.py`, `generate_report.py`), `runs/n4_v1.json`, `d1244` config, `v1` HEAD + tree hash,
    exact `runs/` listing (`0` fresh files), and preregistered endpoints P1-P5 with exact Holm-Bonferroni family.
"""
from __future__ import annotations

import datetime
import json
import os
import re
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_pair_consistency"
RUNS_DIR = os.path.join(OUT_ROOT, "runs")
sys.path.insert(0, OUT_ROOT)

from pair_consistency_organ import code_sha256, d1244_config_provenance  # noqa: E402
from run_d403 import (  # noqa: E402
    ARM_CONFIGS,
    EXPECTED_V1_TREE_SHA256,
    FRESH_SEEDS,
    PRE_STREAM_MAX_SLOTS,
    UNCAPPED_MAX_SLOTS,
    collect_v1_provenance,
)


def scan_for_fresh_peeking() -> list[str]:
    hits = []
    seed_pat = re.compile(r"(fresh|s27[1-9]|s28[0-5]|_27[1-9]|_28[0-5])", re.IGNORECASE)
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
        raise RuntimeError(f"REFUSING TO LOCK: found {len(peeks)} fresh/271-285 files: {peeks[:10]}")

    n4_path = os.path.join(RUNS_DIR, "n4_v1.json")
    if not os.path.exists(n4_path):
        raise RuntimeError("Run `python3 run_d403.py n4_v1` before locking PREREG_LOCK.json!")
    n4 = json.load(open(n4_path))
    if not n4["n4_active_op_branch_bit_identity"]["pass"]:
        raise RuntimeError("N4 active-branch bit-identity did NOT pass!")
    if not n4["n4_force_op_off_bit_identity"]["pass"]:
        raise RuntimeError("N4 _force_op_off bit-identity did NOT pass!")
    if not n4["n4_vs_archived_d401_tree_bit_identity"]["pass"]:
        raise RuntimeError("N4 cross-commit bit-identity vs archived d401 (3e7b7ef5) did NOT pass!")
    for gname, g in n4["gradchecks"].items():
        if not g["pass"]:
            raise RuntimeError(f"Gradcheck {gname} did NOT pass!")

    prov = collect_v1_provenance()
    if prov["v1_core_tree_sha256"] != EXPECTED_V1_TREE_SHA256:
        raise RuntimeError(f"v1_core_tree_sha256 mismatch: {prov['v1_core_tree_sha256']}")
    if prov["v1_organism_status_short"] != "":
        raise RuntimeError(f"v1 organism working tree is NOT clean: {prov['v1_organism_status_short']!r}")

    d1244_prov = d1244_config_provenance()
    lock_files = [
        "pair_consistency_organ.py",
        "run_d403.py",
        "lock_prereg.py",
        "generate_report.py",
    ]
    shas = {}
    for fn in lock_files:
        fp = os.path.join(OUT_ROOT, fn)
        if not os.path.exists(fp):
            raise RuntimeError(f"Missing required script before lock: {fp}")
        shas[fn] = code_sha256(fp)

    # Confirm n4_v1.json was produced by the EXACT scripts being locked!
    if n4["provenance"]["pair_consistency_organ_sha256"] != shas["pair_consistency_organ.py"]:
        raise RuntimeError("n4_v1.json pair_consistency_organ_sha256 does NOT match current file! Re-run n4_v1.")
    if n4["provenance"]["run_d403_sha256"] != shas["run_d403.py"]:
        raise RuntimeError("n4_v1.json run_d403_sha256 does NOT match current file! Re-run n4_v1.")

    runs_listing = sorted(os.listdir(RUNS_DIR)) if os.path.isdir(RUNS_DIR) else []
    if any("fresh" in fn for fn in runs_listing):
        raise RuntimeError(f"Fresh files already present in runs/: {runs_listing}")

    lock = {
        "experiment": "d403_v1_pair_consistency",
        "track": "Wave 4 Track 4B: Pair-Level Plaquette-Flatness Compositional Consistency (M1) + Local Cluster-Routed Multi-Readout (M2)",
        "locked_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "disjoint_from_prior_studies": {
            "d393_fresh_seeds": "221-240",
            "d398_fresh_seeds": "241-260",
            "d401_fresh_seeds": "261-270",
            "d403_fresh_seeds": "271-285",
        },
        "fresh_peeking_hits_at_lock_time": 0,
        "runs_dir_listing_at_lock_time": runs_listing,
        "pre_stream_max_slots": PRE_STREAM_MAX_SLOTS,
        "uncapped_max_slots": UNCAPPED_MAX_SLOTS,
        "v1_core_tree_sha256": prov["v1_core_tree_sha256"],
        "v1_core_max_mtime_utc": prov["v1_core_max_mtime_utc"],
        "foundation_lean_integrate2_head": prov["foundation_lean_integrate2_head"],
        "foundation_lean_integrate2_status_short": prov["foundation_lean_integrate2_status_short"],
        "v1_organism_status_short": prov["v1_organism_status_short"],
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
        "arm_configs": ARM_CONFIGS,
        "holm_family": {
            "m": 5,
            "alpha_fwer": 0.05,
            "members": ["P1", "P2", "P3", "P4", "P5"],
            "conjunction_rule": "Intersection-Union Test (IUT): for multi-component endpoints, endpoint p = max(component p-values), which is level-alpha valid without inflating FWER.",
        },
        "preregistered_endpoints": {
            "P1_Wc_freeze_causal_proof": {
                "description": (
                    "Common-base forked on Base A (baseline_single post-G2, n=15 fresh seeds 271-285): "
                    "freezing (W, c_a) during Set-A-Hard training (Fork A2) yields strictly higher post-Set-A-Hard "
                    "G2 test accuracy than unfrozen (W, c_a) (Fork A1) (1-sided exact-integer x144 paired Wilcoxon, "
                    "p_holm < 0.05) AND preserves |mean(G2_post - G2_pre)| <= 0.05."
                ),
                "integer_scale": 144,
                "max_abs_frozen_g2_delta": 0.05,
                "alpha_holm": 0.05,
            },
            "P2_multi_readout_coexistence": {
                "description": (
                    "Local cluster-routed multi-readout (M2, zero task IDs) on n=15 fresh seeds 271-285: "
                    "(P2a) Fork B1 (pair_consistency_multi) achieves strictly better G2 retention (G2_post_SetA - G2_pre) "
                    "than baseline_single Fork A1 (1-sided x144 Wilcoxon) AND mean delta >= -0.05; AND "
                    "(P2b) Fork B2 achieves strictly better G2 retention after training a second distinct compositional "
                    "Z4-permuted block G2_B_perm (G2_post_G2B - G2_pre) than baseline_single Fork A3 (1-sided x144 Wilcoxon), "
                    "while G2_B_perm generalizes above chance (mean >= 0.40) in its own locally allocated bank. "
                    "IUT p_P2 = max(p_P2a, p_P2b), requiring p_holm < 0.05."
                ),
                "integer_scale": 144,
                "min_g2_delta_after_setA": -0.05,
                "min_g2b_perm_mean": 0.40,
                "alpha_holm": 0.05,
            },
            "P3_64rep_exposure_invariant_s9_protection": {
                "description": (
                    "Uncapped (max_slots=4096, 0 saturation hits) 256-cue x 64-rep S9 stream on n=15 fresh seeds 271-285: "
                    "(P3a) pair_consistency_multi (Fork B3) produces strictly fewer 64-rep std false triggers than "
                    "baseline_single (Fork A4) (1-sided exact-integer Wilcoxon) AND pooled 64-rep trigger rate < 0.002; AND "
                    "(P3b) Fork B3 achieves strictly better 64-rep adversarial G2 retention (G2_post_64adv - G2_pre) than "
                    "Fork A4 (1-sided x144 Wilcoxon) AND |mean(G2_post_64adv - G2_pre)| <= 0.05. "
                    "IUT p_P3 = max(p_P3a, p_P3b), requiring p_holm < 0.05."
                ),
                "trigger_rate_ceiling_64": 0.002,
                "max_abs_64adv_g2_delta": 0.05,
                "alpha_holm": 0.05,
            },
            "P4_U5_and_U5b_non_compositional_rejection_vs_G2": {
                "description": (
                    "On n=15 fresh seeds 271-285 at 64 reps/cue: "
                    "(P4a) pair_consistency_multi (Fork B4) achieves strictly fewer U5 (3x3 6-cycle) held-out flips than "
                    "baseline_single (Fork A5) (1-sided exact-integer Wilcoxon) AND pooled U5 flip rate < 0.05; "
                    "(P4b) Fork B4 achieves strictly fewer U5b (7-edge frustrated-plaquette 3x3) held-out flips than "
                    "Fork A5 (1-sided exact-integer Wilcoxon) AND pooled U5b flip rate < 0.10; AND "
                    "(P4c) pair_consistency_multi simultaneously passes G2 held-out generalization strictly above 0.25 chance "
                    "(1-sided x144 Wilcoxon vs 0.25) with mean G2_pre >= 0.55. "
                    "IUT p_P4 = max(p_P4a, p_P4b, p_P4c), requiring p_holm < 0.05."
                ),
                "max_u5_pooled_flip_rate": 0.05,
                "max_u5b_pooled_flip_rate": 0.10,
                "min_g2_pre_mean": 0.55,
                "alpha_holm": 0.05,
            },
            "P5_non_vacuous_live_v1_setA_hard_retention": {
                "description": (
                    "Common-base forked on Base B post-Set-A-Hard under live_v1_adv (512 real v1 learn_from_reward trials, "
                    "n=15 fresh seeds 271-285): non-vacuity verified (v1 digest changed 15/15 AND Set-A-Hard eval triggers > 0 "
                    "on 15/15 seeds), pair_consistency_multi achieves strictly higher Set-A-Hard coupled accuracy than the "
                    "common-base fixed_J16_no_comp fork (1-sided x144 Wilcoxon, p_holm < 0.05) AND maintains zero degradation "
                    "relative to v1 alone (mean(coupled - op_off) >= -0.01)."
                ),
                "integer_scale": 144,
                "min_coupled_minus_off_gap": -0.01,
                "alpha_holm": 0.05,
            },
        },
        "note_on_scientific_honesty": (
            "All 4 scripts, configs, d1244 hash, v1-core tree hash, N4 bit-identity, Bank-0/1 gradchecks, "
            "and P1-P5 endpoints with exact Holm-Bonferroni FWER control are SHA-256 locked BEFORE executing "
            "any fresh seed 271-285. Every number and verdict is computed mechanically from disk."
        ),
    }

    p = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
    with open(p, "w") as f:
        json.dump(lock, f, indent=2)
    print(f"[PREREG_LOCK] Locked {p} at {lock['locked_utc']}", flush=True)
    print(f"  v1_core_tree_sha256: {lock['v1_core_tree_sha256']}", flush=True)
    print(f"  d1244_sha256       : {d1244_prov['sha256']}", flush=True)
    for k, v in shas.items():
        print(f"  {k:28s}: {v}", flush=True)


if __name__ == "__main__":
    main()
