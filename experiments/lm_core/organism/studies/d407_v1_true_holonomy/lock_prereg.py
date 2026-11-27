#!/usr/bin/env python3
"""
Pre-Registration Lock Writer (`lock_prereg.py`) for Wave 5 Track 5D (`d407_v1_true_holonomy`).

STRICT ZERO-PEEKING, ZERO-BARE-ASSERT & PROVENANCE LOCK:
  - Scans `v1_true_holonomy/` (excluding `.numba_cache`) and REFUSES to lock if ANY filename
    mentions `fresh` or any fresh seed `286..300`.
  - Runs AST check across ALL 4 locked scripts and REFUSES to lock if ANY bare `assert` exists!
  - Verifies `runs/n4_v1.json` passed multi-seed N4 (101, 102), `_force_op_off`, cross-commit d401,
    and Bank-0 + Bank-1 shared-slot zero-leakage gradchecks.
  - Records SHA-256 digests of ALL 4 locked scripts (`true_holonomy_organ.py`, `run_d407.py`,
    `lock_prereg.py`, `generate_report.py`), `runs/n4_v1.json`, `d1244` config, `v1` HEAD + tree hash,
    and preregistered endpoints H1-H5 with exact Holm-Bonferroni (`m=5`) + exact `2^m` sign-flip enumeration.
"""
from __future__ import annotations

import ast
import datetime
import json
import os
import re
import sys

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/v1_true_holonomy"
RUNS_DIR = os.path.join(OUT_ROOT, "runs")
sys.path.insert(0, OUT_ROOT)

from run_d407 import (  # noqa: E402
    ARM_CONFIGS,
    EXPECTED_V1_TREE_SHA256,
    FRESH_SEEDS,
    PRE_STREAM_MAX_SLOTS,
    UNCAPPED_MAX_SLOTS,
    collect_v1_provenance,
)
from true_holonomy_organ import code_sha256, d1244_config_provenance  # noqa: E402


def scan_for_fresh_peeking() -> list[str]:
    hits = []
    seed_pat = re.compile(r"(fresh|s28[6-9]|s29[0-9]|s300|_28[6-9]|_29[0-9]|_300)", re.IGNORECASE)
    for root, dirs, files in os.walk(OUT_ROOT):
        dirs[:] = [d for d in dirs if d != ".numba_cache"]
        for fn in sorted(files):
            rel = os.path.relpath(os.path.join(root, fn), OUT_ROOT)
            if seed_pat.search(fn):
                hits.append(rel)
    return hits


def check_zero_bare_asserts(lock_files: list[str]) -> dict[str, int]:
    counts = {}
    for fn in lock_files:
        fp = os.path.join(OUT_ROOT, fn)
        tree = ast.parse(open(fp).read(), fp)
        n = sum(isinstance(node, ast.Assert) for node in ast.walk(tree))
        counts[fn] = n
        if n > 0:
            raise RuntimeError(f"REFUSING TO LOCK: {fn} contains {n} bare assert statements!")
    return counts


def main():
    peeks = scan_for_fresh_peeking()
    if peeks:
        raise RuntimeError(f"REFUSING TO LOCK: found {len(peeks)} fresh/286-300 files: {peeks[:10]}")

    lock_files = [
        "true_holonomy_organ.py",
        "run_d407.py",
        "lock_prereg.py",
        "generate_report.py",
    ]
    for fn in lock_files:
        fp = os.path.join(OUT_ROOT, fn)
        if not os.path.exists(fp):
            raise RuntimeError(f"Missing required script before lock: {fp}")
    assert_counts = check_zero_bare_asserts(lock_files)

    n4_path = os.path.join(RUNS_DIR, "n4_v1.json")
    if not os.path.exists(n4_path):
        raise RuntimeError("Run `python3 run_d407.py n4_v1` before locking PREREG_LOCK.json!")
    n4 = json.load(open(n4_path))
    if not n4.get("all_pass", False):
        raise RuntimeError("runs/n4_v1.json did NOT pass all checks!")

    prov = collect_v1_provenance()
    if prov["v1_core_tree_sha256"] != EXPECTED_V1_TREE_SHA256:
        raise RuntimeError(f"v1_core_tree_sha256 mismatch: {prov['v1_core_tree_sha256']}")
    if prov["v1_organism_status_short"] != "":
        raise RuntimeError(f"v1 organism working tree is NOT clean: {prov['v1_organism_status_short']!r}")

    shas = {fn: code_sha256(os.path.join(OUT_ROOT, fn)) for fn in lock_files}
    if n4["provenance"]["true_holonomy_organ_sha256"] != shas["true_holonomy_organ.py"]:
        raise RuntimeError("n4_v1.json true_holonomy_organ_sha256 does NOT match current file! Re-run n4_v1.")
    if n4["provenance"]["run_d407_sha256"] != shas["run_d407.py"]:
        raise RuntimeError("n4_v1.json run_d407_sha256 does NOT match current file! Re-run n4_v1.")

    runs_listing = sorted(os.listdir(RUNS_DIR)) if os.path.isdir(RUNS_DIR) else []
    if any("fresh" in fn for fn in runs_listing):
        raise RuntimeError(f"Fresh files already present in runs/: {runs_listing}")

    d1244_prov = d1244_config_provenance()
    lock = {
        "experiment": "d407_v1_true_holonomy",
        "track": "Wave 5 Track 5D: True Label-Free Circular Plaquette Holonomy (M1') + Settled-Manifold Edge-Partitioned Bank-Scoped Multi-Readout (M2')",
        "locked_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fresh_seeds": FRESH_SEEDS,
        "n_fresh_seeds": len(FRESH_SEEDS),
        "disjoint_from_prior_studies": {
            "d393_fresh_seeds": "221-240",
            "d398_fresh_seeds": "241-260",
            "d401_fresh_seeds": "261-270",
            "d403_fresh_seeds": "271-285",
            "d407_fresh_seeds": "286-300",
        },
        "fresh_peeking_hits_at_lock_time": 0,
        "bare_assert_counts": assert_counts,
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
            "VECLIB_MAXIMUM_THREADS": "1",
            "NUMBA_NUM_THREADS": "1",
        },
        "script_sha256": shas,
        "arm_configs": ARM_CONFIGS,
        "statistical_method": {
            "wilcoxon_p": "Exact brute-force 2^m conditional sign-flip enumeration over doubled integer midranks (zeros dropped); ZERO asymptotic fallback.",
            "holm_family_m": 5,
            "alpha_fwer": 0.05,
            "members": ["H1", "H2", "H3", "H4", "H5"],
            "conjunction_rule": "Intersection-Union Test (IUT): endpoint p = max(component p-values), level-alpha valid without inflating FWER.",
        },
        "preregistered_endpoints": {
            "H1_true_holonomy_rejection_vs_d403_and_G2": {
                "description": (
                    "On n=15 fresh seeds 286-300 at 64 reps/cue: "
                    "(H1a) M1' (plaquette_holonomy) achieves strictly fewer U5b (7-edge frustrated 3x3) held-out flips "
                    "than d403 (plaquette_flatness) (1-sided exact sign-flip Wilcoxon) AND pooled M1' U5b flip rate < 0.10, "
                    "pooled M1' U5c (provably-impossible zero-adjacent-equality 3x3) flip rate < 0.10, and pooled M1' U5 (6-cycle) flip rate < 0.05; "
                    "(H1b) M1'+M2' simultaneously generalizes on G2 strictly above 0.25 chance (1-sided exact x144 sign-flip Wilcoxon vs 0.25) "
                    "with mean G2_pre >= 0.55 and disjoint G2_B_perm mean >= 0.40. "
                    "Transparently report U5_add6 (C4-free additive Z_4 6-cycle) false-negative rate. "
                    "IUT p_H1 = max(p_H1a, p_H1b), requiring p_holm < 0.05."
                ),
                "max_u5_pooled_flip_rate": 0.05,
                "max_u5b_pooled_flip_rate": 0.10,
                "max_u5c_pooled_flip_rate": 0.10,
                "min_g2_pre_mean": 0.55,
                "min_g2b_disj_mean": 0.40,
                "alpha_holm": 0.05,
            },
            "H2_P5prime_unconfounded_2x2_factorial": {
                "description": (
                    "Common-base 2x2 factorial on Base B post-Set-A-Hard under live_v1_adv (512 real v1 learn_from_reward trials, "
                    "n=15 fresh seeds 286-300): non-vacuity verified (v1 digest changed 15/15 on all 4 cells AND Set-A-Hard eval triggers > 0 on 15/15). "
                    "(H2a) Unconfounded pure M1' holonomy main effect (g_v1 == 1.0, g_mat == 1.0): F3_fixed_hol achieves strictly higher "
                    "Set-A-Hard coupled accuracy than F4_fixed_none (1-sided exact x144 sign-flip Wilcoxon) AND mean(gap_F3) >= -0.01; "
                    "(H2b) Full M1'+g_v1 defense-in-depth: F1_full_hol achieves strictly higher Set-A-Hard coupled accuracy than F4_fixed_none "
                    "(1-sided exact x144 sign-flip Wilcoxon) AND mean(gap_F1) >= -0.01. "
                    "IUT p_H2 = max(p_H2a, p_H2b), requiring p_holm < 0.05."
                ),
                "integer_scale": 144,
                "min_coupled_minus_off_gap": -0.01,
                "alpha_holm": 0.05,
            },
            "H3_M2prime_shared_factor_and_bridge2_merge_stress": {
                "description": (
                    "Shared-factor & multi-bridge merge stress tests comparing M2' (settled_edge_multi) vs d403 M2 (cluster_multi) on n=15 fresh seeds 286-300: "
                    "(H3a) G2_B_shared (sharing f1=0 half-key with G2): M2' achieves strictly better G2 retention (G2_post_shared - G2_pre) than d403 M2 "
                    "(1-sided exact x144 sign-flip Wilcoxon) AND M2' mean delta >= -0.05; "
                    "(H3b) SetA_bridge2 (bridge halves each have 2 core partners into G2): M2' achieves strictly better G2 retention (G2_post_br2 - G2_pre) "
                    "than d403 M2 (1-sided exact x144 sign-flip Wilcoxon) AND M2' mean delta >= -0.05. "
                    "IUT p_H3 = max(p_H3a, p_H3b), requiring p_holm < 0.05."
                ),
                "integer_scale": 144,
                "min_g2_delta_m2prime": -0.05,
                "alpha_holm": 0.05,
            },
            "H4_P3bprime_clean_common_base_stream_protection": {
                "description": (
                    "Common-base fork on Base A (post-G2 + disjoint Set-A, n=15 fresh seeds 286-300): compare A4_baseline vs mode-switched A4_M1M2prime "
                    "scoring stream-induced loss only relative to each fork's OWN 64-rep standard stream: loss = max(0, -(G2_64adv - G2_64std)). "
                    "Primary test restricted to pre-treatment learned-G2 seeds (G2_A4_pre_stream >= 0.90; all-15 and G2_64std>=0.90 also reported): "
                    "loss(A4_baseline) > loss(A4_M1M2prime) (1-sided exact x144 sign-flip Wilcoxon, p_holm < 0.05) AND mean(loss_A4_M1M2prime) <= 0.05."
                ),
                "integer_scale": 144,
                "learned_g2_threshold": 0.90,
                "max_m1m2prime_loss": 0.05,
                "alpha_holm": 0.05,
            },
            "H5_64rep_uncapped_trigger_reduction_and_drift": {
                "description": (
                    "Uncapped (max_slots=4096, 0 saturation hits) 256-cue x 64-rep S9 stream on n=15 fresh seeds 286-300: "
                    "(H5a) Common-base A4_M1M2prime produces strictly fewer 64-rep std false triggers than A4_baseline (1-sided exact integer sign-flip Wilcoxon) "
                    "AND pooled 64-rep std trigger rate < 0.002; "
                    "(H5b) End-to-end B5 (M1'+M2') produces strictly fewer 64-rep std false triggers than A4_baseline (1-sided exact integer sign-flip Wilcoxon) "
                    "AND pooled 64-rep std trigger rate < 0.002 AND |mean(G2_B5_64adv - G2_B5_pre)| <= 0.05. "
                    "IUT p_H5 = max(p_H5a, p_H5b), requiring p_holm < 0.05."
                ),
                "trigger_rate_ceiling_64": 0.002,
                "max_abs_64adv_g2_delta": 0.05,
                "alpha_holm": 0.05,
            },
        },
        "note_on_scientific_honesty": (
            "All 4 scripts (0 bare asserts), configs, d1244 hash, v1-core tree hash, multi-seed N4 bit-identity, "
            "Bank-0/Bank-1 shared-slot gradchecks, and H1-H5 endpoints with exact brute-force 2^m conditional "
            "sign-flip p-values and Holm-Bonferroni FWER control are SHA-256 locked BEFORE executing any fresh seed 286-300."
        ),
    }

    p = os.path.join(OUT_ROOT, "PREREG_LOCK.json")
    with open(p, "w") as f:
        json.dump(lock, f, indent=2)
    print(f"[PREREG_LOCK] Locked {p} at {lock['locked_utc']}", flush=True)
    print(f"  v1_core_tree_sha256: {lock['v1_core_tree_sha256']}", flush=True)
    print(f"  bare_assert_counts : {assert_counts}", flush=True)
    for k, v in shas.items():
        print(f"  {k:28s}: {v}", flush=True)


if __name__ == "__main__":
    main()
