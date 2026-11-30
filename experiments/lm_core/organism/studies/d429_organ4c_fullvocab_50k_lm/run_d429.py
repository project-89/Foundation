"""
Organ 4C Full-Vocabulary (`38,430`-word) Zero-NN Fiber-Bundle LM (`d429_organ4c_fullvocab_50k_lm`)
Runner, Pre-Fresh Cryptographic Locker, and Determinism Auditor (`run_d429.py`).

Modes:
  1. `--dev`: Run dev seeds [42901..42906] -> `artifacts/results_dev.json` and
     `artifacts/seed_disjointness.json` (plus `--verify-py-pyo-dev` on seed 42901).
     Strictly NEVER parses `wikitext-test.arrow` or touches Wikidata `fresh_test`!
  2. `--write-lock`: Cryptographically lock ALL `d429` `.py` files + ALL 5 read-only
     external `.py` modules + ALL 9 frozen external dataset files + dev artifacts into
     `PREREG_LOCK.json` strictly BEFORE any fresh seed runs (`fresh_files_present_at_lock == []`).
  3. Default (confirmatory): Verify 100% of `PREREG_LOCK.json` SHA-256 digests (`24/24`),
     seed disjointness, zero bare `ast.Assert`s, pure-physics AST across ALL executed files,
     CPU cap (`<= 3` workers), execute all 20 fresh disjoint seeds (`42911..42930`) + FV5
     canonical `fresh_test` (`n = 1,761`), evaluate exact `2^20` DP Wilcoxon + zero-dev-overlap
     Nadeau-Bengio `p_NB` inside Holm-Bonferroni (`m = 6`), and verify bit-exact `python3` vs
     `python3 -O` parity!
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import dataclasses
import datetime
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
from typing import Any

sys.dont_write_bytecode = True

THREAD_ENV_PIN: dict[str, str] = {
    "PYTHONDONTWRITEBYTECODE": "1",
    "OMP_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "NUMBA_NUM_THREADS": "1",
    "VECLIB_MAXIMUM_THREADS": "1",
}
for _ek, _ev in THREAD_ENV_PIN.items():
    os.environ[_ek] = _ev

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402
import scipy  # noqa: E402

from check_seed_disjointness import audit_pure_physics_ast, run_disjointness_audit  # noqa: E402
from d429_data import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FROZEN_DATASET_FILES,
    file_sha256,
    load_wikidata_zmath_dataset,
    load_wikitext2_fullvocab_dataset,
    verify_all_frozen_dataset_digests,
)
from d429_engine import _require, verify_all_organ4c_invariants  # noqa: E402
from d429_tasks import (  # noqa: E402
    D429Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    benjamini_hochberg,
    dp_wilcoxon_unit_check,
    eval_fv5_canonical_fixed_split,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d429_data.py",
    "d429_engine.py",
    "d429_tasks.py",
    "check_seed_disjointness.py",
    "run_d429.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d429.json",
    "audit_extract.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "runtime_metrics",
    "elapsed_s",
    "cc_atlas_build_s",
    "elapsed_ms",
    "whitened_unrelaxed_median_insert_ms",
    "whitened_unrelaxed_max_insert_ms",
    "whitened_relaxed_median_insert_ms",
    "direct_sparse_cc_amortized_ms_per_tok",
    "fv6_whitened_median_insert_ms",
    "fv6_direct_scc_amortized_ms",
    "timestamp",
    "timestamp_utc",
    "wall_time_s",
    "created_at",
})


def _utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _scan_existing_fresh_files() -> list[str]:
    return [rel for rel in FRESH_RESULT_CANDIDATES if (_PKG_DIR / rel).exists()]


def _strip_wall_clock_fields(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {k: _strip_wall_clock_fields(v) for k, v in obj.items() if k not in WALL_CLOCK_KEYS}
    if isinstance(obj, list):
        return [_strip_wall_clock_fields(v) for v in obj]
    return obj


def _worker_eval(args_pair: tuple[int, bool]) -> dict[str, Any]:
    seed, run_uc = args_pair
    return evaluate_single_seed(int(seed), D429Config(), run_unit_checks=bool(run_uc))


def _summarize_cohort(
    per_seed: list[dict[str, Any]],
    canonical_fv5: dict[str, Any] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    primary_summary: dict[str, Any] = {}
    secondary_summary: dict[str, Any] = {}
    if len(per_seed) >= 2:
        p_map: dict[str, float] = {}
        for cname, rung, direction, p_method in PRIMARY_CONTRASTS:
            vals = [float(r["contrasts"][cname]) for r in per_seed]
            use_nb = p_method == "nadeau_bengio"
            st = summarize_paired_diffs(vals, expected_direction=direction, include_nadeau_bengio=use_nb)
            st["rung"] = rung
            st["primary_p_method"] = p_method
            p_primary = float(st["nadeau_bengio_p_two_sided"]) if use_nb else float(st["exact_wilcoxon_p_exact"])
            st["primary_p_exact"] = p_primary
            primary_summary[cname] = st
            p_map[cname] = p_primary

        holm = holm_bonferroni(p_map, alpha=0.05)
        for cname, h_info in holm.items():
            st = primary_summary[cname]
            st["holm"] = h_info
            if st["rung"] == "FV5" and canonical_fv5 is not None:
                ct = canonical_fv5["canonical_tests"]
                can_diff = float(canonical_fv5["unweighted_swap_acc"]["fb"]) - float(canonical_fv5["unweighted_swap_acc"]["proc"])
                can_mc_p = float(ct["mcnemar_fb_vs_proc"]["exact_p"])
                can_ci_lo = float(ct["entity_boot_ci95_fb_minus_proc"][0])
                can_ok = bool(can_diff > 0.0 and can_mc_p < 0.05 and can_ci_lo > 0.0)
                st["canonical_fresh_test_confirmed"] = can_ok
                st["confirmed"] = bool(st["direction_matched"] and h_info["significant_at_0_05"] and can_ok)
            else:
                st["confirmed"] = bool(st["direction_matched"] and h_info["significant_at_0_05"])

        sec_keys = list(per_seed[0]["secondary_contrasts"].keys())
        sp_map: dict[str, float] = {}
        for sk in sec_keys:
            vals = [float(r["secondary_contrasts"][sk]) for r in per_seed]
            use_nb = sk.startswith("S10_") or sk.startswith("S11_")
            st = summarize_paired_diffs(vals, expected_direction="positive", include_nadeau_bengio=use_nb)
            st["primary_p_method"] = "nadeau_bengio" if use_nb else "wilcoxon"
            p_use = float(st["nadeau_bengio_p_two_sided"]) if use_nb else float(st["exact_wilcoxon_p_exact"])
            st["primary_p_exact"] = p_use
            secondary_summary[sk] = st
            sp_map[sk] = p_use
        bh = benjamini_hochberg(sp_map, q=0.05)
        for sk, b_info in bh.items():
            secondary_summary[sk]["bh"] = b_info
    return primary_summary, secondary_summary


def write_prereg_lock() -> dict[str, Any]:
    """
    Cryptographically lock ALL d429 scripts + ALL 5 read-only external modules +
    ALL 9 frozen dataset files + dev artifacts into `PREREG_LOCK.json` BEFORE fresh run!
    """
    fresh_present = _scan_existing_fresh_files()
    _require(len(fresh_present) == 0, f"Refusing to lock: fresh files already exist: {fresh_present}")
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), f"PREREG_LOCK.json already exists at {lock_path}")

    dp_chk = dp_wilcoxon_unit_check()
    pillar_chk = verify_all_organ4c_invariants()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed before locking: {disjoint}")

    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

    # Pre-lock split hygiene: hash ALL 9 frozen datasets WITHOUT parsing wikitext-test.arrow!
    frozen_dataset_hashes = verify_all_frozen_dataset_digests()
    wt_prov = load_wikitext2_fullvocab_dataset(min_count=D429Config().wt2_min_count, include_test=False)["provenance"]
    wd_prov = load_wikidata_zmath_dataset()["provenance"]

    code_hashes: dict[str, str] = {}
    for rel in LOCKED_CODE_FILES:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required d429 file for PREREG_LOCK: {rel}")
        code_hashes[rel] = file_sha256(p)

    ext_code_hashes: dict[str, dict[str, str]] = {}
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        _require(ext_path.is_file(), f"Missing read-only external module for PREREG_LOCK: {ext_path}")
        ext_code_hashes[label] = {"path": str(ext_path), "sha256": file_sha256(ext_path)}

    dataset_lock_entries: dict[str, dict[str, str]] = {}
    for label, ds_path in sorted(FROZEN_DATASET_FILES.items()):
        dataset_lock_entries[label] = {"path": str(ds_path), "sha256": frozen_dataset_hashes[label]}

    dev_hashes: dict[str, str] = {}
    for rel in LOCKED_DEV_ARTIFACTS:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required dev artifact for PREREG_LOCK: {rel}")
        dev_hashes[rel] = file_sha256(p)

    lock_obj: dict[str, Any] = {
        "study_id": "d429_organ4c_fullvocab_50k_lm",
        "schema_version": "d429_organ4c_prereg_v1",
        "locked_at_utc": _utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "fresh_files_present_at_lock": fresh_present,
        "libraries": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "platform": platform.platform(),
        },
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "n_fresh_seeds": len(FRESH_SEEDS),
        "dp_wilcoxon_unit_check": dp_chk,
        "pillar_invariants_check": pillar_chk,
        "external_frozen_datasets_provenance": {
            "wikitext2_prelock_provenance": wt_prov,
            "wikidata_provenance": wd_prov,
        },
        "hyperparams": {
            "d429_cfg": dataclasses.asdict(D429Config()),
        },
        "primary_family_holm_m6": {
            "alpha": 0.05,
            "fv1_fv2_fv3_fv4_fv6_test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_unrounded_to_holm",
            "fv5_primary_test": "zero_dev_overlap_fresh_test_only_nadeau_bengio_paired_t_frac_0_50_to_holm_AND_canonical_fresh_test_exact_mcnemar_lt_0_05_plus_entity_boot_ci95_gt_0",
            "contrasts": [
                {"name": c[0], "rung": c[1], "direction": c[2], "p_method": c[3]}
                for c in PRIMARY_CONTRASTS
            ],
        },
        "deterministic_algebraic_gates": {
            "zero_bare_asserts_all_executed_files": 0,
            "pure_physics_ast_clean_all_executed_files": True,
            "full_vocab_size_ge": 33000,
            "all_coherence_capital_monotone": True,
            "fv1_max_prob_norm_err_lt": 1e-9,
            "max_orth_err_all_lt": 1e-12,
            "fv2_mean_word_curvature_fro_gt": 0.05,
            "fv3_n_r_super_applied_total_gt": 0,
            "fv4_dof_exact_match": True,
            "fv4_comm_max_commutator_fro_lt": 1e-12,
            "fv4_fb_min_of_max_commutator_fro_gt": 1.0,
            "fv4_max_base_spec_norm_le": 0.9500001,
            "fv5_orth_split_err_lt": 1e-12,
            "fv5_max_base_spec_norm_le": 0.9500001,
            "fv6_anchor_drift_exact": 0.0,
            "fv6_inter_query_drift_exact": 0.0,
            "fv6_mdl_telescoping_err_lt": 1e-12,
            "fv6_lyapunov_violations_total": 0,
            "py_vs_pyo_bit_exact": True,
        },
        "runtime_performance_targets": {
            "fv6_whitened_median_insert_ms_lt": 1.0,
            "fv6_direct_scc_amortized_ms_lt": 1.0,
        },
        "locked_code_sha256": code_hashes,
        "locked_external_code_sha256": ext_code_hashes,
        "locked_frozen_datasets_sha256": dataset_lock_entries,
        "locked_dev_artifacts_sha256": dev_hashes,
    }
    lock_path.write_text(json.dumps(lock_obj, indent=2) + "\n", encoding="utf-8")
    return lock_obj


def verify_prereg_lock() -> dict[str, Any]:
    """Re-verify 100% of locked d429 files, external read-only modules, frozen datasets, and dev artifacts."""
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(lock_path.is_file(), f"PREREG_LOCK.json missing at {lock_path}")
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    _require(
        lock.get("fresh_files_present_at_lock") == [],
        f"PREREG_LOCK recorded pre-existing fresh files: {lock.get('fresh_files_present_at_lock')}",
    )

    mismatches: list[dict[str, str]] = []
    n_checked = 0

    for section in ("locked_code_sha256", "locked_dev_artifacts_sha256"):
        for rel, expected in lock.get(section, {}).items():
            n_checked += 1
            p = _PKG_DIR / rel
            if not p.is_file():
                mismatches.append({"section": section, "file": rel, "expected": expected, "actual": "MISSING"})
                continue
            actual = file_sha256(p)
            if actual != expected:
                mismatches.append({"section": section, "file": rel, "expected": expected, "actual": actual})

    for section in ("locked_external_code_sha256", "locked_frozen_datasets_sha256"):
        for label, entry in lock.get(section, {}).items():
            n_checked += 1
            p = Path(entry["path"])
            expected = entry["sha256"]
            if not p.is_file():
                mismatches.append({"section": section, "file": label, "expected": expected, "actual": "MISSING"})
                continue
            actual = file_sha256(p)
            if actual != expected:
                mismatches.append({"section": section, "file": label, "expected": expected, "actual": actual})

    _require(len(mismatches) == 0, f"PREREG_LOCK SHA-256 mismatch: {mismatches}")
    return {
        "verified": True,
        "prereg_lock_sha256": file_sha256(lock_path),
        "locked_at_utc": lock.get("locked_at_utc"),
        "n_d429_code_files": len(lock.get("locked_code_sha256", {})),
        "n_external_code_files": len(lock.get("locked_external_code_sha256", {})),
        "n_frozen_datasets": len(lock.get("locked_frozen_datasets_sha256", {})),
        "n_dev_artifacts": len(lock.get("locked_dev_artifacts_sha256", {})),
        "n_total_locked_verified": int(n_checked),
        "mismatches": mismatches,
    }


def verify_py_vs_pyo_parity(
    seed: int,
    *,
    out_path: Path,
    pooled_seed_rec: dict[str, Any] | None = None,
) -> dict[str, Any]:
    script = str(_PKG_DIR / "run_d429.py")
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)

    def _run_flag(opt_flag: list[str]) -> dict[str, Any]:
        cmd = [sys.executable, *opt_flag, script, "--single-seed", str(int(seed)), "--unit-checks"]
        proc = subprocess.run(cmd, env=env, capture_output=True, text=True, check=True)
        return json.loads(proc.stdout)

    rec_py = _run_flag([])
    rec_pyo = _run_flag(["-O"])
    norm_py = json.dumps(_strip_wall_clock_fields(rec_py), sort_keys=True, separators=(",", ":"))
    norm_pyo = json.dumps(_strip_wall_clock_fields(rec_pyo), sort_keys=True, separators=(",", ":"))
    sha_py = hashlib.sha256(norm_py.encode("utf-8")).hexdigest()
    sha_pyo = hashlib.sha256(norm_pyo.encode("utf-8")).hexdigest()
    identical = bool(norm_py == norm_pyo and sha_py == sha_pyo)

    pooled_match: bool | None = None
    if pooled_seed_rec is not None:
        norm_pool = json.dumps(_strip_wall_clock_fields(pooled_seed_rec), sort_keys=True, separators=(",", ":"))
        pooled_match = bool(norm_pool == norm_py)

    report = {
        "seed": int(seed),
        "timestamp_utc": _utc_now_iso(),
        "identical": identical,
        "sha256_py": sha_py,
        "sha256_pyo": sha_pyo,
        "pooled_vs_parity_exact": pooled_match,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    _require(identical, f"python3 vs python3 -O parity FAILED on seed {seed}!")
    if pooled_match is not None:
        _require(pooled_match, f"Pooled worker output != single-seed parity output on seed {seed}!")
    return report


def run_cohort(
    seeds: list[int],
    *,
    cohort_name: str,
    workers: int,
    out_path: Path,
    include_canonical_fv5: bool = False,
) -> dict[str, Any]:
    _require(1 <= int(workers) <= 3, f"CPU cap violated: workers must be in [1, 3], got {workers}")
    t0 = time.perf_counter()
    tasks = [(int(s), idx == 0) for idx, s in enumerate(seeds)]
    if int(workers) == 1:
        per_seed = [_worker_eval(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=int(workers)) as ex:
            per_seed = list(ex.map(_worker_eval, tasks))

    per_seed.sort(key=lambda r: int(r["seed"]))
    canonical_fv5 = eval_fv5_canonical_fixed_split(D429Config()) if include_canonical_fv5 else None
    primary_summary, secondary_summary = _summarize_cohort(per_seed, canonical_fv5=canonical_fv5)

    # Aggregate token-weighted full-vocab WikiText-2 FV1 table across all evaluated chunks!
    tot_wt2_eval = sum(int(r["FV1"]["n_eval_positions"]) for r in per_seed)
    tot_wt2_tokens = sum(int(r["FV1"]["total_chunk_tokens"]) for r in per_seed)
    arm_names = list(per_seed[0]["FV1"]["arms"].keys())
    wt2_arms_agg: dict[str, dict[str, float]] = {}
    for nm in arm_names:
        nll_w = sum(float(r["FV1"]["arms"][nm]["nll"]) * int(r["FV1"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        t1_w = sum(float(r["FV1"]["arms"][nm]["top1"]) * int(r["FV1"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        t5_w = sum(float(r["FV1"]["arms"][nm]["top5"]) * int(r["FV1"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        mrr_w = sum(float(r["FV1"]["arms"][nm]["mrr"]) * int(r["FV1"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        wt2_arms_agg[nm] = {
            "nll": round(nll_w, 6),
            "ppl": round(math.exp(nll_w), 3),
            "top1": round(t1_w, 6),
            "top5": round(t5_w, 6),
            "mrr": round(mrr_w, 6),
        }
    uni_nll_w = sum(float(r["FV1"]["unigram_baseline"]["nll"]) * int(r["FV1"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)

    # Paired Top-1 & MRR checks (Hybrid Curved KN-3 vs TRUE KN-3) for honest reporting!
    t1_diffs = [float(r["FV1"]["arms"]["hybrid_curved_rws_kn3_sm"]["top1"]) - float(r["FV1"]["arms"]["true_interp_kn3"]["top1"]) for r in per_seed]
    mrr_diffs = [float(r["FV1"]["arms"]["hybrid_curved_rws_kn3_sm"]["mrr"]) - float(r["FV1"]["arms"]["true_interp_kn3"]["mrr"]) for r in per_seed]
    paired_t1_vs_kn3 = summarize_paired_diffs(t1_diffs, expected_direction="positive") if len(per_seed) >= 2 else None
    paired_mrr_vs_kn3 = summarize_paired_diffs(mrr_diffs, expected_direction="positive") if len(per_seed) >= 2 else None

    wt2_agg = {
        "eval_split": per_seed[0]["FV1"]["eval_split"],
        "vocab_size_total": int(per_seed[0]["FV1"]["vocab_size_total"]),
        "vocab_size_words": int(per_seed[0]["FV1"]["vocab_size_words"]),
        "n_chunks": len(per_seed),
        "total_chunk_tokens": int(tot_wt2_tokens),
        "total_eval_positions": int(tot_wt2_eval),
        "arms": wt2_arms_agg,
        "unigram_nll": round(uni_nll_w, 6),
        "unigram_ppl": round(math.exp(uni_nll_w), 3),
        "mean_sm_gate_w": round(float(np.mean([float(r["FV1"]["sm_gate_stats"]["mean_w_sm"]) for r in per_seed])), 5),
        "mean_frac_zero_c2_novel": round(float(np.mean([float(r["FV1"]["sm_gate_stats"]["frac_zero_c2_novel_ctx"]) for r in per_seed])), 5),
        "kn_discounts_ney_essen": per_seed[0]["FV1"]["kn_discounts_ney_essen"],
        "storage_accounting": per_seed[0]["FV1"]["storage_accounting"],
        "paired_top1_hybrid_minus_kn3": paired_t1_vs_kn3,
        "paired_mrr_hybrid_minus_kn3": paired_mrr_vs_kn3,
    }

    # Aggregate deterministic algebraic invariants & runtime targets
    agg_invariants = {
        "vocab_size_total": int(per_seed[0]["invariants"]["vocab_size_total"]),
        "all_coherence_capital_monotone": all(bool(r["invariants"]["all_coherence_capital_monotone"]) for r in per_seed),
        "fv1_max_prob_norm_err": float(f"{max(float(r['invariants']['fv1_max_prob_norm_err']) for r in per_seed):.3e}"),
        "max_orth_err_all": float(f"{max(float(r['invariants']['max_orth_err_all']) for r in per_seed):.3e}"),
        "fv2_mean_word_curvature_fro": round(float(np.mean([float(r["invariants"]["fv2_mean_word_curvature_fro"]) for r in per_seed])), 5),
        "fv3_n_r_super_applied_total": int(sum(int(r["invariants"]["fv3_n_r_super_applied"]) for r in per_seed)),
        "fv4_dof_exact_match_all": all(bool(r["invariants"]["fv4_dof_exact_match"]) for r in per_seed),
        "fv4_comm_max_commutator_fro": float(f"{max(float(r['invariants']['fv4_comm_max_commutator_fro']) for r in per_seed):.3e}"),
        "fv4_fb_min_of_max_commutator_fro": round(min(float(r["invariants"]["fv4_fb_max_commutator_fro"]) for r in per_seed), 5),
        "fv4_max_base_spec_norm": round(max(float(r["invariants"]["fv4_base_spec_norm"]) for r in per_seed), 6),
        "fv4_max_unique_noun_clusters": int(max(int(r["invariants"]["fv4_unique_noun_clusters"]) for r in per_seed)),
        "fv5_max_orth_split_err": float(f"{max(float(r['invariants']['fv5_orth_split_err']) for r in per_seed):.3e}"),
        "fv5_max_base_spec_norm": round(max(float(r["invariants"]["fv5_max_base_spec_norm"]) for r in per_seed), 6),
        "fv6_max_anchor_drift_exact": float(max(float(r["invariants"]["fv6_anchor_drift_exact"]) for r in per_seed)),
        "fv6_max_inter_query_drift_exact": float(max(float(r["invariants"]["fv6_inter_query_drift_exact"]) for r in per_seed)),
        "fv6_max_mdl_telescoping_err": float(f"{max(float(r['invariants']['fv6_mdl_telescoping_err']) for r in per_seed):.3e}"),
        "fv6_lyapunov_violations_total": int(sum(int(r["invariants"]["fv6_lyapunov_violations"]) for r in per_seed)),
    }
    agg_runtime = {
        "mean_cc_atlas_build_s": round(float(np.mean([float(r["runtime_metrics"]["cc_atlas_build_s"]) for r in per_seed])), 3),
        "fv6_whitened_median_insert_ms": round(float(np.median([float(r["runtime_metrics"]["fv6_whitened_median_insert_ms"]) for r in per_seed])), 5),
        "fv6_direct_scc_amortized_ms": round(float(np.median([float(r["runtime_metrics"]["fv6_direct_scc_amortized_ms"]) for r in per_seed])), 5),
    }

    payload: dict[str, Any] = {
        "study_id": "d429_organ4c_fullvocab_50k_lm",
        "cohort": cohort_name,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(time.perf_counter() - t0, 3),
        "seeds": [int(s) for s in seeds],
        "n_seeds": len(seeds),
        "workers": int(workers),
        "dp_wilcoxon_unit_check": dp_wilcoxon_unit_check(),
        "aggregate_invariants": agg_invariants,
        "aggregate_runtime_metrics": agg_runtime,
        "fv1_aggregate_wikitext2": wt2_agg,
        "fv5_canonical_fixed_split": canonical_fv5,
        "primary_summary": primary_summary,
        "secondary_summary": secondary_summary,
        "per_seed": per_seed,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Run d429 Organ 4C Full-Vocab Fiber-Bundle LM study.")
    parser.add_argument("--dev", action="store_true", help="Run dev seeds [42901..42906] only.")
    parser.add_argument("--verify-py-pyo-dev", action="store_true", help="Verify python3 vs python3 -O parity on dev seed 42901.")
    parser.add_argument("--write-lock", "--lock", dest="write_lock", action="store_true", help="Write PREREG_LOCK.json before fresh execution.")
    parser.add_argument("--verify-py-pyo", action="store_true", help="Verify python3 vs python3 -O parity on fresh seed 42911.")
    parser.add_argument("--single-seed", type=int, default=None, help="Run a single seed and print JSON to stdout.")
    parser.add_argument("--unit-checks", action="store_true", help="Include deterministic pillar unit checks on --single-seed.")
    parser.add_argument("--workers", type=int, default=3, help="Max worker processes (strictly capped at 3).")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 3, f"Workers capped at <= 3, got {args.workers}")

    if args.single_seed is not None:
        s = int(args.single_seed)
        if s in FRESH_SEEDS:
            verify_prereg_lock()
        rec = evaluate_single_seed(s, D429Config(), run_unit_checks=bool(args.unit_checks))
        print(json.dumps(rec))
        return 0

    if args.write_lock:
        lock = write_prereg_lock()
        print(json.dumps({
            "locked": True,
            "locked_at_utc": lock["locked_at_utc"],
            "fresh_files_present_at_lock": lock["fresh_files_present_at_lock"],
            "n_d429_code_files": len(lock["locked_code_sha256"]),
            "n_external_code_files": len(lock["locked_external_code_sha256"]),
            "n_frozen_datasets": len(lock["locked_frozen_datasets_sha256"]),
            "n_dev_artifacts": len(lock["locked_dev_artifacts_sha256"]),
        }, indent=2))
        return 0

    if args.dev:
        disjoint = run_disjointness_audit()
        disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
        disjoint_path.parent.mkdir(parents=True, exist_ok=True)
        disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")
        _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed: {disjoint}")

        dev_res = run_cohort(
            DEV_SEEDS,
            cohort_name="dev_calibration",
            workers=int(args.workers),
            out_path=_PKG_DIR / "artifacts" / "results_dev.json",
            include_canonical_fv5=False,
        )
        parity_dev = None
        if args.verify_py_pyo_dev:
            parity_dev = verify_py_vs_pyo_parity(
                DEV_SEEDS[0],
                out_path=_PKG_DIR / "artifacts" / "py_pyo_parity_dev.json",
                pooled_seed_rec=dev_res["per_seed"][0],
            )
        print(json.dumps({
            "cohort": "dev_calibration",
            "wall_time_s": dev_res["wall_time_s"],
            "aggregate_invariants": dev_res["aggregate_invariants"],
            "aggregate_runtime_metrics": dev_res["aggregate_runtime_metrics"],
            "primary_means": {k: (v["mean_diff"], f"{v['wins']}/{v['ties']}/{v['losses']}") for k, v in dev_res["primary_summary"].items()},
            "secondary_means": {k: (v["mean_diff"], f"{v['wins']}/{v['ties']}/{v['losses']}") for k, v in dev_res["secondary_summary"].items()},
            "fv1_aggregate_wikitext2": dev_res["fv1_aggregate_wikitext2"]["arms"],
            "py_pyo_parity_dev": parity_dev,
        }, indent=2))
        return 0

    # Confirmatory fresh execution (n = 20 fresh disjoint seeds 42911..42930)
    lock_ver = verify_prereg_lock()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed: {disjoint}")
    ast_chk = audit_pure_physics_ast()
    _require(bool(ast_chk["clean"]), f"AST hygiene failed before confirmatory run: {ast_chk}")

    fresh_res = run_cohort(
        FRESH_SEEDS,
        cohort_name="confirmatory_fresh_n20",
        workers=int(args.workers),
        out_path=_PKG_DIR / "results_d429.json",
        include_canonical_fv5=True,
    )
    fresh_res["prereg_verification"] = lock_ver
    parity_fresh = None
    if args.verify_py_pyo:
        parity_fresh = verify_py_vs_pyo_parity(
            FRESH_SEEDS[0],
            out_path=_PKG_DIR / "artifacts" / "py_pyo_parity.json",
            pooled_seed_rec=fresh_res["per_seed"][0],
        )
        fresh_res["py_pyo_parity"] = parity_fresh
    (_PKG_DIR / "results_d429.json").write_text(json.dumps(fresh_res, indent=2) + "\n", encoding="utf-8")

    n_confirmed = sum(1 for v in fresh_res["primary_summary"].values() if bool(v["confirmed"]))
    print(json.dumps({
        "cohort": "confirmatory_fresh_n20",
        "verdict": f"{n_confirmed}/6 CONFIRMED",
        "wall_time_s": fresh_res["wall_time_s"],
        "prereg_verified": lock_ver["verified"],
        "n_total_locked_verified": lock_ver["n_total_locked_verified"],
        "aggregate_invariants": fresh_res["aggregate_invariants"],
        "aggregate_runtime_metrics": fresh_res["aggregate_runtime_metrics"],
        "primary_summary": {
            k: {
                "mean_diff": v["mean_diff"],
                "sd": v["sd_diff_ddof1"],
                "w_t_l": f"{v['wins']}/{v['ties']}/{v['losses']}",
                "p_method": v["primary_p_method"],
                "primary_p": v["primary_p_exact"],
                "holm_p": v["holm"]["holm_adj_p"],
                "confirmed": v["confirmed"],
            }
            for k, v in fresh_res["primary_summary"].items()
        },
        "fv1_aggregate_wikitext2": fresh_res["fv1_aggregate_wikitext2"]["arms"],
        "fv5_canonical_summary": {
            "unweighted_swap_acc": fresh_res["fv5_canonical_fixed_split"]["unweighted_swap_acc"],
            "query_weighted_swap_acc": fresh_res["fv5_canonical_fixed_split"]["query_weighted_swap_acc"],
            "canonical_tests": fresh_res["fv5_canonical_fixed_split"]["canonical_tests"],
        },
        "py_pyo_parity": parity_fresh,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
