"""
Organ 4D Wave-14 Theorem-Guided Full-Vocabulary (`V = 38,430`) Fiber-Bundle LM (`d430_organ4d_theorem_guided_lm`)
Runner, Pre-Fresh Cryptographic Locker, and Determinism Auditor (`run_d430.py`).

Modes:
  1. `--dev`: Run dev seeds [43001..43004] -> `artifacts/results_dev.json` and
     `artifacts/seed_disjointness.json` (plus `--verify-py-pyo-dev` on seed 43001).
     Strictly NEVER parses `wikitext-test.arrow` (`test_parsed_at_load = false`) or includes
     Wikidata `fresh_test` (`fresh_test_included_in_graph = false`)!
  2. `--write-lock`: Cryptographically lock ALL `d430` `.py` files + ALL 6 read-only
     external `.py` modules (portable repo-relative resolution for `d425_data.py`!) + ALL 9
     frozen external dataset files + dev artifacts into `PREREG_LOCK.json` strictly BEFORE
     any fresh seed runs (`fresh_files_present_at_lock == []`).
  3. Default (confirmatory): Verify 100% of `PREREG_LOCK.json` SHA-256 digests (`25/25`),
     seed disjointness, zero bare `ast.Assert`s, expanded pure-physics AST + live `sys.modules`,
     CPU cap (`<= 4` workers), execute all 20 fresh disjoint seeds (`43011..43030`) + canonical
     `TG5` full `fresh_test`, evaluate exact `2^20` DP Wilcoxon inside Holm-Bonferroni (`m = 6`)
     and BH (`q = 0.05`), verify exact `0.00%` cross-seed `TG1` OOV & `TG5` entity overlap, and
     verify bit-exact `python3` vs `python3 -O` parity!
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
_REPO_ROOT = _PKG_DIR.parents[4]
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402
import scipy  # noqa: E402

from check_seed_disjointness import audit_pure_physics_ast, run_disjointness_audit  # noqa: E402
from d430_data import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FROZEN_DATASET_FILES,
    _require,
    file_sha256,
    load_wikidata_zmath_split_safe,
    load_wikitext2_fullvocab_dataset,
    verify_all_frozen_dataset_digests,
)
from d430_engine import verify_all_organ4d_invariants  # noqa: E402
from d430_tasks import (  # noqa: E402
    D430Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    benjamini_hochberg,
    dp_wilcoxon_unit_check,
    eval_tg5_canonical_full,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d430_data.py",
    "d430_engine.py",
    "d430_tasks.py",
    "check_seed_disjointness.py",
    "run_d430.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d430.json",
    "audit_extract.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "runtime_metrics",
    "elapsed_s",
    "cc_atlas_build_s",
    "elapsed_ms",
    "sym_mahal_median_insert_ms",
    "sym_mahal_p99_insert_ms",
    "sym_mahal_max_insert_ms",
    "context_harvest_ms",
    "end_to_end_harvest_plus_insert_ms",
    "sym_batch_all_arms_loop_ms",
    "direct_scc_amortized_ms_per_tok",
    "tg1_sym_mahal_median_insert_ms",
    "tg1_context_harvest_ms",
    "tg1_end_to_end_ms",
    "tg1_direct_scc_amortized_ms",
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


def _portable_path_entry(fpath: Path) -> dict[str, str]:
    """Store repo-relative paths for in-repo files (portable across worktrees/merges!)."""
    resolved = fpath.resolve()
    try:
        rel = resolved.relative_to(_REPO_ROOT.resolve())
        return {"repo_rel_path": str(rel), "sha256": file_sha256(resolved)}
    except ValueError:
        return {"path": str(resolved), "sha256": file_sha256(resolved)}


def _resolve_locked_entry_path(entry: dict[str, str]) -> Path:
    if "repo_rel_path" in entry:
        return _REPO_ROOT / entry["repo_rel_path"]
    return Path(entry["path"])


def _worker_eval(args_pair: tuple[int, bool]) -> dict[str, Any]:
    seed, run_uc = args_pair
    return evaluate_single_seed(int(seed), D430Config(), run_unit_checks=bool(run_uc))


def _summarize_cohort(per_seed: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Any]]:
    primary_summary: dict[str, Any] = {}
    secondary_summary: dict[str, Any] = {}
    if len(per_seed) >= 2:
        p_map: dict[str, float] = {}
        for cname, rung, direction, p_method in PRIMARY_CONTRASTS:
            vals = [float(r["contrasts"][cname]) for r in per_seed]
            st = summarize_paired_diffs(vals, expected_direction=direction)
            st["rung"] = rung
            st["primary_p_method"] = p_method
            p_primary = float(st["exact_wilcoxon_p_exact"])
            st["primary_p_exact"] = p_primary
            primary_summary[cname] = st
            p_map[cname] = p_primary

        holm = holm_bonferroni(p_map, alpha=0.05)
        for cname, h_info in holm.items():
            st = primary_summary[cname]
            st["holm"] = h_info
            st["confirmed"] = bool(st["direction_matched"] and h_info["significant_at_0_05"])

        sec_keys = list(per_seed[0]["secondary_contrasts"].keys())
        sp_map: dict[str, float] = {}
        for sk in sec_keys:
            vals = [float(r["secondary_contrasts"][sk]) for r in per_seed]
            st = summarize_paired_diffs(vals, expected_direction="positive")
            st["primary_p_method"] = "wilcoxon"
            p_use = float(st["exact_wilcoxon_p_exact"])
            st["primary_p_exact"] = p_use
            secondary_summary[sk] = st
            sp_map[sk] = p_use
        bh = benjamini_hochberg(sp_map, q=0.05)
        for sk, b_info in bh.items():
            secondary_summary[sk]["bh"] = b_info
    return primary_summary, secondary_summary


def write_prereg_lock() -> dict[str, Any]:
    """
    Cryptographically lock ALL `d430` scripts + ALL 6 read-only external modules +
    ALL 9 frozen dataset files + dev artifacts into `PREREG_LOCK.json` strictly BEFORE fresh run!
    """
    fresh_present = _scan_existing_fresh_files()
    _require(len(fresh_present) == 0, f"Refusing to lock: fresh files already exist: {fresh_present}")
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), f"PREREG_LOCK.json already exists at {lock_path}")

    dp_chk = dp_wilcoxon_unit_check()
    pillar_chk = verify_all_organ4d_invariants()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed before locking: {disjoint}")

    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

    # Pre-lock split hygiene: hash ALL 9 frozen datasets WITHOUT parsing wikitext-test.arrow or fresh_test!
    frozen_dataset_hashes = verify_all_frozen_dataset_digests()
    wt_prov = load_wikitext2_fullvocab_dataset(min_count=D430Config().wt2_min_count, include_test=False)["provenance"]
    wd_prov = load_wikidata_zmath_split_safe(include_fresh_test=False)["provenance"]
    _require(wt_prov["test_parsed_at_load"] is False, "WT2 test was parsed at lock!")
    _require(wd_prov["fresh_test_included_in_graph"] is False, "Wikidata fresh_test was included at lock!")

    code_hashes: dict[str, str] = {}
    for rel in LOCKED_CODE_FILES:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required d430 file for PREREG_LOCK: {rel}")
        code_hashes[rel] = file_sha256(p)

    ext_code_hashes: dict[str, dict[str, str]] = {}
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        _require(ext_path.is_file(), f"Missing read-only external module for PREREG_LOCK: {ext_path}")
        ext_code_hashes[label] = _portable_path_entry(ext_path)

    dataset_lock_entries: dict[str, dict[str, str]] = {}
    for label, ds_path in sorted(FROZEN_DATASET_FILES.items()):
        dataset_lock_entries[label] = {"path": str(ds_path), "sha256": frozen_dataset_hashes[label]}

    dev_hashes: dict[str, str] = {}
    for rel in LOCKED_DEV_ARTIFACTS:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required dev artifact for PREREG_LOCK: {rel}")
        dev_hashes[rel] = file_sha256(p)

    lock_obj: dict[str, Any] = {
        "study_id": "d430_organ4d_theorem_guided_lm",
        "schema_version": "d430_organ4d_prereg_v1",
        "locked_at_utc": _utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "fresh_files_present_at_lock": fresh_present,
        "test_parsed_at_load": False,
        "fresh_test_included_in_dev_graph": False,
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
            "wikidata_prelock_provenance": wd_prov,
        },
        "hyperparams": {
            "d430_cfg": dataclasses.asdict(D430Config()),
        },
        "primary_family_holm_m6": {
            "alpha": 0.05,
            "all_6_rungs_test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_on_zero_overlap_disjoint_units_to_holm_m6",
            "contrasts": [
                {"name": c[0], "rung": c[1], "direction": c[2], "p_method": c[3]}
                for c in PRIMARY_CONTRASTS
            ],
        },
        "implementation_sanity_gates": {
            "classification_note": "Deterministic algebraic & hygiene sanity checks (NOT empirical validation!)",
            "zero_bare_asserts_all_executed_files": 0,
            "pure_physics_ast_clean_all_executed_files": True,
            "live_zero_ml_autograd_opt": True,
            "full_vocab_size_ge": 33000,
            "all_coherence_capital_monotone": True,
            "max_prob_norm_err_every_batch_lt": 1e-9,
            "max_orth_err_all_lt": 1e-12,
            "tg1_anchor_drift_exact": 0.0,
            "tg1_inter_query_drift_exact": 0.0,
            "tg1_cross_seed_oov_overlap_exact": 0.0,
            "tg1_mdl_telescoping_err_lt": 1e-12,
            "tg1_w_inv_sqrt_identity_err_lt": 1e-11,
            "tg3_max_outer_slot_drift_in_span_exact": 0.0,
            "tg3_r_super_min_det_gt": 0.999999999,
            "tg4_max_unit_norm_err_lt": 1e-12,
            "tg4_n_test_noun_leaks_exact": 0,
            "tg4_comm_nondegenerate_swap_diff_gt": 0.01,
            "tg4_comm_max_commutator_fro_lt": 1e-12,
            "tg4b_affine_involution_max_err_lt": 1e-12,
            "tg5_cross_fold_entity_overlap_exact": 0.0,
            "tg5_orth_split_err_lt": 1e-12,
            "py_vs_pyo_bit_exact": True,
        },
        "runtime_performance_targets": {
            "tg1_sym_mahal_median_insert_ms_lt": 1.0,
        },
        "locked_code_sha256": code_hashes,
        "locked_external_code_sha256": ext_code_hashes,
        "locked_frozen_datasets_sha256": dataset_lock_entries,
        "locked_dev_artifacts_sha256": dev_hashes,
    }
    lock_path.write_text(json.dumps(lock_obj, indent=2) + "\n", encoding="utf-8")
    return lock_obj


def verify_prereg_lock() -> dict[str, Any]:
    """Re-verify 100% of locked d430 files, external read-only modules, frozen datasets, and dev artifacts."""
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
            p = _resolve_locked_entry_path(entry)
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
        "n_d430_code_files": len(lock.get("locked_code_sha256", {})),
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
    script = str(_PKG_DIR / "run_d430.py")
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


def _aggregate_cohort_details(per_seed: list[dict[str, Any]]) -> dict[str, Any]:
    # 1. TG1 cross-seed OOV overlap & query-weighted full-38,494-way table
    seen_oov: set[str] = set()
    n_reused_oov = 0
    for r in per_seed:
        for w in r["TG1"]["chosen_words"]:
            if w in seen_oov:
                n_reused_oov += 1
            seen_oov.add(w)
    tot_oov_draws = sum(len(r["TG1"]["chosen_words"]) for r in per_seed)
    tg1_arm_keys = list(per_seed[0]["TG1"]["arms"].keys())
    tg1_agg: dict[str, Any] = {}
    tot_q = sum(int(r["TG1"]["n_eval_queries"]) for r in per_seed)
    for k in tg1_arm_keys:
        tg1_agg[k] = {
            "full38494_mrr": round(float(np.mean([r["TG1"]["arms"][k]["full38494"]["mrr"] for r in per_seed])), 6),
            "full38494_top1": round(float(np.mean([r["TG1"]["arms"][k]["full38494"]["top1"] for r in per_seed])), 6),
            "full38494_top5": round(float(np.mean([r["TG1"]["arms"][k]["full38494"]["top5"] for r in per_seed])), 6),
            "full38494_top10": round(float(np.mean([r["TG1"]["arms"][k]["full38494"]["top10"] for r in per_seed])), 6),
            "full38494_median_rank_mean": round(float(np.mean([r["TG1"]["arms"][k]["full38494"]["median_rank"] for r in per_seed])), 1),
            "full38494_high_hub_mrr": round(float(np.mean([r["TG1"]["arms"][k]["full38494"]["high_hub_mrr"] for r in per_seed])), 6),
            "full38494_low_hub_mrr": round(float(np.mean([r["TG1"]["arms"][k]["full38494"]["low_hub_mrr"] for r in per_seed])), 6),
            "full38494_train0_mrr": round(float(np.mean([r["TG1"]["arms"][k]["full38494"]["train0_mrr"] for r in per_seed])), 6),
            "full38494_hapax_mrr": round(float(np.mean([r["TG1"]["arms"][k]["full38494"]["hapax_mrr"] for r in per_seed])), 6),
            "oov64_mrr": round(float(np.mean([r["TG1"]["arms"][k]["oov64"]["mrr"] for r in per_seed])), 6),
        }

    # 2. TG2 aggregate standalone + in-MKN3 table
    tot_wt2_eval = sum(int(r["TG2"]["n_eval_positions"]) for r in per_seed)
    tg2_arm_keys = list(per_seed[0]["TG2"]["arms"].keys())
    tg2_agg: dict[str, Any] = {}
    for k in tg2_arm_keys:
        nll_w = sum(float(r["TG2"]["arms"][k]["nll"]) * int(r["TG2"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        t1_w = sum(float(r["TG2"]["arms"][k]["top1"]) * int(r["TG2"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        mrr_w = sum(float(r["TG2"]["arms"][k]["mrr"]) * int(r["TG2"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        tg2_agg[k] = {
            "tw_nll": round(nll_w, 6),
            "tw_ppl": round(math.exp(nll_w), 3),
            "chunk_mean_nll": round(float(np.mean([r["TG2"]["arms"][k]["nll"] for r in per_seed])), 6),
            "top1": round(t1_w, 6),
            "mrr": round(mrr_w, 6),
        }

    # 3. TG3 aggregate LR table
    tot_lr = sum(int(r["TG3"]["n_lr_positions"]) for r in per_seed)
    tg3_arm_keys = list(per_seed[0]["TG3"]["arms"].keys())
    tg3_agg: dict[str, Any] = {}
    for k in tg3_arm_keys:
        nll_w = sum(float(r["TG3"]["arms"][k]["nll"]) * int(r["TG3"]["n_lr_positions"]) for r in per_seed) / float(tot_lr)
        mrr_w = sum(float(r["TG3"]["arms"][k]["mrr"]) * int(r["TG3"]["n_lr_positions"]) for r in per_seed) / float(tot_lr)
        tg3_agg[k] = {
            "tw_nll": round(nll_w, 6),
            "tw_ppl": round(math.exp(nll_w), 2),
            "chunk_mean_nll": round(float(np.mean([r["TG3"]["arms"][k]["nll"] for r in per_seed])), 6),
            "mrr": round(mrr_w, 6),
            "median_rank_mean": round(float(np.mean([r["TG3"]["arms"][k]["median_rank"] for r in per_seed])), 1),
        }

    # 4. TG4 aggregate Part A & Part B
    tg4_arm_keys = list(per_seed[0]["TG4"]["arms"].keys())
    tg4_agg_a = {
        k: {
            "joint_4role_minpair_exact": round(float(np.mean([r["TG4"]["arms"][k]["joint_4role_minpair_exact"] for r in per_seed])), 6),
            "emb_minpair_exact": round(float(np.mean([r["TG4"]["arms"][k]["emb_minpair_exact"] for r in per_seed])), 6),
            "main_clause_exact": round(float(np.mean([r["TG4"]["arms"][k]["main_clause_exact"] for r in per_seed])), 6),
            "four_role_acc": round(float(np.mean([r["TG4"]["arms"][k]["four_role_acc"] for r in per_seed])), 6),
            "min_max_swap_state_diff": float(f"{min(float(r['TG4']['arms'][k]['max_swap_state_diff']) for r in per_seed):.3e}"),
        }
        for k in tg4_arm_keys
    }
    tg4_agg_b = {
        "k_axes": int(per_seed[0]["TG4"]["part_b_polarity_involution"]["k_axes"]),
        "bessel_theoretical_floor": float(per_seed[0]["TG4"]["part_b_polarity_involution"]["bessel_theoretical_floor"]),
        "mean_affine_midpoint_norm_swap_err": round(float(np.mean([r["TG4"]["part_b_polarity_involution"]["affine_midpoint_norm_swap_err"] for r in per_seed])), 6),
        "mean_origin_householder_norm_swap_err": round(float(np.mean([r["TG4"]["part_b_polarity_involution"]["origin_householder_norm_swap_err"] for r in per_seed])), 6),
        "mean_centered_rank1_householder_norm_swap_err": round(float(np.mean([r["TG4"]["part_b_polarity_involution"]["centered_rank1_householder_norm_swap_err"] for r in per_seed])), 6),
        "mean_affine_neutral_drift": round(float(np.mean([r["TG4"]["part_b_polarity_involution"]["affine_midpoint_mean_neutral_drift"] for r in per_seed])), 6),
        "mean_origin_householder_neutral_drift": round(float(np.mean([r["TG4"]["part_b_polarity_involution"]["origin_householder_mean_neutral_drift"] for r in per_seed])), 6),
        "all_obey_bessel_floor": all(bool(r["TG4"]["part_b_polarity_involution"]["origin_householder_obeys_bessel_floor"]) for r in per_seed),
    }

    # 5. TG5 cross-fold entity overlap check (must be 0.00%!) & fold-mean summary
    seen_ent: set[int] = set()
    n_reused_ent = 0
    for r in per_seed:
        for e in r["TG5"]["fold_entity_ids"]:
            if e in seen_ent:
                n_reused_ent += 1
            seen_ent.add(e)
    tot_ent_eval = sum(len(r["TG5"]["fold_entity_ids"]) for r in per_seed)
    tg5_arm_keys = list(per_seed[0]["TG5"]["query_weighted_auc"].keys())
    tg5_agg = {
        k: {
            "mean_fold_qw_auc": round(float(np.mean([r["TG5"]["query_weighted_auc"][k] for r in per_seed])), 6),
            "mean_fold_unw_auc": round(float(np.mean([r["TG5"]["chain_unweighted_auc"][k] for r in per_seed])), 6),
            "mean_fold_qw_swap_acc": round(float(np.mean([r["TG5"]["query_weighted_swap_acc"][k] for r in per_seed])), 6),
            "mean_fold_unw_swap_acc": round(float(np.mean([r["TG5"]["chain_unweighted_swap_acc"][k] for r in per_seed])), 6),
        }
        for k in tg5_arm_keys
    }

    # 6. TG6 full token-weighted 5-stratum table!
    tg6_arm_keys = list(per_seed[0]["TG6"]["arms"].keys())
    strata = ("all", "repeat_c_gt_0", "novel_c_eq_0", "in_vocab", "unk_target")
    tg6_agg: dict[str, dict[str, Any]] = {}
    stratum_totals = {st: sum(int(r["TG6"]["stratum_counts"][st]) for r in per_seed) for st in strata}
    for k in tg6_arm_keys:
        tg6_agg[k] = {}
        for st in strata:
            den = max(stratum_totals[st], 1)
            nll_w = sum(float(r["TG6"]["arms"][k][st]["nll"]) * int(r["TG6"]["arms"][k][st]["n"]) for r in per_seed) / float(den)
            t1_w = sum(float(r["TG6"]["arms"][k][st]["top1"]) * int(r["TG6"]["arms"][k][st]["n"]) for r in per_seed) / float(den)
            t5_w = sum(float(r["TG6"]["arms"][k][st]["top5"]) * int(r["TG6"]["arms"][k][st]["n"]) for r in per_seed) / float(den)
            mrr_w = sum(float(r["TG6"]["arms"][k][st]["mrr"]) * int(r["TG6"]["arms"][k][st]["n"]) for r in per_seed) / float(den)
            tg6_agg[k][st] = {
                "n": int(stratum_totals[st]),
                "nll": round(nll_w, 6),
                "ppl": round(math.exp(nll_w), 3),
                "top1": round(t1_w, 6),
                "top5": round(t5_w, 6),
                "mrr": round(mrr_w, 6),
            }

    return {
        "TG1_aggregate": {
            "oov_source_split": per_seed[0]["TG1"]["oov_source_split"],
            "n_eligible_oov_words": int(per_seed[0]["TG1"]["n_eligible_oov_words"]),
            "eligible_strata": per_seed[0]["TG1"]["eligible_strata"],
            "total_oov_draws": int(tot_oov_draws),
            "unique_oov_words_drawn": int(len(seen_oov)),
            "reused_oov_words_across_seeds": int(n_reused_oov),
            "cross_seed_oov_overlap_frac": round(float(n_reused_oov) / float(max(tot_oov_draws, 1)), 6),
            "total_eval_queries": int(tot_q),
            "total_queries_train0": int(sum(int(r["TG1"]["n_queries_train0"]) for r in per_seed)),
            "total_queries_hapax": int(sum(int(r["TG1"]["n_queries_hapax"]) for r in per_seed)),
            "arms": tg1_agg,
        },
        "TG2_aggregate": {
            "eval_split": per_seed[0]["TG2"]["eval_split"],
            "total_eval_positions": int(tot_wt2_eval),
            "mean_real_passing_snr_gate": round(float(np.mean([r["TG2"]["n_real_passing_snr_gate"] for r in per_seed])), 2),
            "mean_frac_passing_snr_gate": round(float(np.mean([r["TG2"]["frac_real_passing_snr_gate"] for r in per_seed])), 5),
            "mean_rand_passing_snr_gate": round(float(np.mean([r["TG2"]["n_rand_passing_snr_gate"] for r in per_seed])), 2),
            "mean_curv_snr_total_cells": round(float(np.mean([r["TG2"]["n_curv_snr_total_cells"] for r in per_seed])), 1),
            "mean_dof_flat_ops_fit": round(float(np.mean([r["TG2"]["n_dof_flat_ops_fit"] for r in per_seed])), 1),
            "arms": tg2_agg,
        },
        "TG3_aggregate": {
            "eval_split": per_seed[0]["TG3"]["eval_split"],
            "total_lr_positions": int(tot_lr),
            "total_dual_folds": int(sum(int(r["TG3"]["n_folds_dual"]) for r in per_seed)),
            "best_val_locked_nonfolding_ctrl": per_seed[0]["TG3"]["best_val_locked_nonfolding_ctrl"],
            "arms": tg3_agg,
        },
        "TG4_aggregate": {
            "part_a_arms": tg4_agg_a,
            "part_b_polarity": tg4_agg_b,
            "sweeps_executed_mean": {
                k: round(float(np.mean([r["TG4"]["sweeps_executed"][k] for r in per_seed])), 2)
                for k in ("fiber_bundle", "rigid_o20", "base_commuting_opt")
            },
        },
        "TG5_aggregate": {
            "split_mode": per_seed[0]["TG5"]["split_mode"],
            "total_entities_evaluated": int(tot_ent_eval),
            "unique_entities_evaluated": int(len(seen_ent)),
            "reused_entities_across_folds": int(n_reused_ent),
            "cross_fold_entity_overlap_frac": round(float(n_reused_ent) / float(max(tot_ent_eval, 1)), 6),
            "goldilocks_diagnostics": per_seed[0]["TG5"]["goldilocks_diagnostics"],
            "arms": tg5_agg,
        },
        "TG6_aggregate": {
            "eval_split": per_seed[0]["TG6"]["eval_split"],
            "vocab_size_total": int(per_seed[0]["TG6"]["vocab_size_total"]),
            "vocab_size_words": int(per_seed[0]["TG6"]["vocab_size_words"]),
            "n_chunks": len(per_seed),
            "total_eval_positions": int(tot_wt2_eval),
            "stratum_totals": stratum_totals,
            "stratum_fractions": {st: round(float(stratum_totals[st]) / float(max(tot_wt2_eval, 1)), 6) for st in strata},
            "mkn_discounts": per_seed[0]["TG6"]["mkn_discounts"],
            "arms": tg6_agg,
        },
    }


def run_cohort(
    seeds: list[int],
    *,
    cohort_name: str,
    workers: int,
    out_path: Path,
    include_canonical_tg5: bool = False,
) -> dict[str, Any]:
    _require(1 <= int(workers) <= 4, f"CPU cap violated: workers must be in [1, 4], got {workers}")
    t0 = time.perf_counter()
    tasks = [(int(s), idx == 0) for idx, s in enumerate(seeds)]
    if int(workers) == 1:
        per_seed = [_worker_eval(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=int(workers)) as ex:
            per_seed = list(ex.map(_worker_eval, tasks))

    per_seed.sort(key=lambda r: int(r["seed"]))
    canonical_tg5 = eval_tg5_canonical_full(D430Config()) if include_canonical_tg5 else None
    primary_summary, secondary_summary = _summarize_cohort(per_seed)
    agg_details = _aggregate_cohort_details(per_seed)

    # Verify exact 0.00% overlap on TG1 and TG5!
    _require(agg_details["TG1_aggregate"]["reused_oov_words_across_seeds"] == 0, "TG1 cross-seed OOV overlap != 0!")
    _require(agg_details["TG5_aggregate"]["reused_entities_across_folds"] == 0, "TG5 cross-fold entity overlap != 0!")

    agg_invariants = {
        "vocab_size_total": int(per_seed[0]["invariants"]["vocab_size_total"]),
        "all_coherence_capital_monotone": all(bool(r["invariants"]["all_coherence_capital_monotone"]) for r in per_seed),
        "max_prob_norm_err_every_batch": float(f"{max(float(r['invariants']['max_prob_norm_err']) for r in per_seed):.3e}"),
        "max_orth_err_all": float(f"{max(float(r['invariants']['max_orth_err_all']) for r in per_seed):.3e}"),
        "tg1_max_anchor_drift_exact": float(max(float(r["invariants"]["tg1_anchor_drift_exact"]) for r in per_seed)),
        "tg1_max_inter_query_drift_exact": float(max(float(r["invariants"]["tg1_inter_query_drift_exact"]) for r in per_seed)),
        "tg1_cross_seed_oov_overlap_exact": float(agg_details["TG1_aggregate"]["cross_seed_oov_overlap_frac"]),
        "tg1_max_mdl_telescoping_err": float(f"{max(float(r['invariants']['tg1_mdl_telescoping_err']) for r in per_seed):.3e}"),
        "tg1_max_w_inv_sqrt_identity_err": float(f"{max(float(r['invariants']['tg1_w_inv_sqrt_identity_err']) for r in per_seed):.3e}"),
        "tg3_max_outer_slot_drift_in_span": float(max(float(r["invariants"]["tg3_max_outer_slot_drift_in_span"]) for r in per_seed)),
        "tg3_min_r_super_det": round(min(float(r["invariants"]["tg3_r_super_min_det"]) for r in per_seed), 12),
        "tg4_max_unit_norm_err": float(f"{max(float(r['invariants']['tg4_max_unit_norm_err']) for r in per_seed):.3e}"),
        "tg4_total_test_noun_leaks": int(sum(int(r["invariants"]["tg4_n_test_noun_leaks"]) for r in per_seed)),
        "tg4_min_comm_nondegenerate_swap_diff": float(f"{min(float(r['invariants']['tg4_comm_nondegenerate_swap_diff']) for r in per_seed):.3e}"),
        "tg4_comm_max_commutator_fro": float(f"{max(float(r['invariants']['tg4_comm_max_commutator_fro']) for r in per_seed):.3e}"),
        "tg4_fb_min_of_max_commutator_fro": round(min(float(r["invariants"]["tg4_fb_max_commutator_fro"]) for r in per_seed), 5),
        "tg4_max_base_spec_norm": round(max(float(r["invariants"]["tg4_base_spec_norm"]) for r in per_seed), 6),
        "tg4b_max_affine_involution_err": float(f"{max(float(r['invariants']['tg4b_affine_involution_max_err']) for r in per_seed):.3e}"),
        "tg5_cross_fold_entity_overlap_exact": float(agg_details["TG5_aggregate"]["cross_fold_entity_overlap_frac"]),
        "tg5_max_orth_split_err": float(f"{max(float(r['invariants']['tg5_orth_split_err']) for r in per_seed):.3e}"),
        "tg5_max_base_spec_norm": round(max(float(r["invariants"]["tg5_max_base_spec_norm"]) for r in per_seed), 6),
    }
    agg_runtime = {
        "mean_cc_atlas_build_s": round(float(np.mean([float(r["runtime_metrics"]["cc_atlas_build_s"]) for r in per_seed])), 3),
        "tg1_sym_mahal_median_insert_ms": round(float(np.median([float(r["runtime_metrics"]["tg1_sym_mahal_median_insert_ms"]) for r in per_seed])), 5),
        "tg1_context_harvest_median_ms": round(float(np.median([float(r["runtime_metrics"]["tg1_context_harvest_ms"]) for r in per_seed])), 3),
        "tg1_end_to_end_median_ms": round(float(np.median([float(r["runtime_metrics"]["tg1_end_to_end_ms"]) for r in per_seed])), 3),
        "tg1_direct_scc_amortized_ms": round(float(np.median([float(r["runtime_metrics"]["tg1_direct_scc_amortized_ms"]) for r in per_seed])), 5),
    }

    payload: dict[str, Any] = {
        "study_id": "d430_organ4d_theorem_guided_lm",
        "cohort": cohort_name,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(time.perf_counter() - t0, 3),
        "seeds": [int(s) for s in seeds],
        "n_seeds": len(seeds),
        "workers": int(workers),
        "dp_wilcoxon_unit_check": dp_wilcoxon_unit_check(),
        "aggregate_invariants": agg_invariants,
        "aggregate_runtime_metrics": agg_runtime,
        **agg_details,
        "TG5_canonical_full": canonical_tg5,
        "primary_summary": primary_summary,
        "secondary_summary": secondary_summary,
        "per_seed": per_seed,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Run d430 Organ 4D Wave-14 Theorem-Guided LM study.")
    parser.add_argument("--dev", action="store_true", help="Run dev seeds [43001..43004] only (ZERO test/fresh_test!).")
    parser.add_argument("--verify-py-pyo-dev", action="store_true", help="Verify python3 vs python3 -O parity on dev seed 43001.")
    parser.add_argument("--write-lock", "--lock", dest="write_lock", action="store_true", help="Write PREREG_LOCK.json before fresh execution.")
    parser.add_argument("--verify-py-pyo", action="store_true", help="Verify python3 vs python3 -O parity on fresh seed 43011.")
    parser.add_argument("--single-seed", type=int, default=None, help="Run a single seed and print JSON to stdout.")
    parser.add_argument("--unit-checks", action="store_true", help="Include deterministic pillar unit checks on --single-seed.")
    parser.add_argument("--workers", type=int, default=4, help="Max worker processes (strictly capped at <= 4).")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 4, f"Workers strictly capped at <= 4, got {args.workers}")

    if args.single_seed is not None:
        s = int(args.single_seed)
        if s in FRESH_SEEDS:
            verify_prereg_lock()
        rec = evaluate_single_seed(s, D430Config(), run_unit_checks=bool(args.unit_checks))
        print(json.dumps(rec))
        return 0

    if args.write_lock:
        lock = write_prereg_lock()
        print(json.dumps({
            "locked": True,
            "locked_at_utc": lock["locked_at_utc"],
            "fresh_files_present_at_lock": lock["fresh_files_present_at_lock"],
            "test_parsed_at_load": lock["test_parsed_at_load"],
            "fresh_test_included_in_dev_graph": lock["fresh_test_included_in_dev_graph"],
            "n_d430_code_files": len(lock["locked_code_sha256"]),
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
            cohort_name="dev_calibration_n4",
            workers=int(args.workers),
            out_path=_PKG_DIR / "artifacts" / "results_dev.json",
            include_canonical_tg5=False,
        )
        parity_dev = None
        if args.verify_py_pyo_dev:
            parity_dev = verify_py_vs_pyo_parity(
                DEV_SEEDS[0],
                out_path=_PKG_DIR / "artifacts" / "py_pyo_parity_dev.json",
                pooled_seed_rec=dev_res["per_seed"][0],
            )
        print(json.dumps({
            "cohort": "dev_calibration_n4",
            "wall_time_s": dev_res["wall_time_s"],
            "aggregate_invariants": dev_res["aggregate_invariants"],
            "aggregate_runtime_metrics": dev_res["aggregate_runtime_metrics"],
            "primary_means": {k: (v["mean_diff"], f"{v['wins']}/{v['ties']}/{v['losses']}") for k, v in dev_res["primary_summary"].items()},
            "secondary_means": {k: (v["mean_diff"], f"{v['wins']}/{v['ties']}/{v['losses']}") for k, v in dev_res["secondary_summary"].items()},
            "tg6_all_nll": {k: (v["all"]["nll"], v["all"]["ppl"], v["novel_c_eq_0"]["nll"]) for k, v in dev_res["TG6_aggregate"]["arms"].items()},
            "py_pyo_parity_dev": parity_dev,
        }, indent=2))
        return 0

    # Confirmatory fresh execution (n = 20 fresh disjoint seeds 43011..43030)
    lock_ver = verify_prereg_lock()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed: {disjoint}")
    ast_chk = audit_pure_physics_ast()
    _require(bool(ast_chk["clean"]), f"AST hygiene failed before confirmatory run: {ast_chk}")

    fresh_res = run_cohort(
        FRESH_SEEDS,
        cohort_name="confirmatory_fresh_n20",
        workers=int(args.workers),
        out_path=_PKG_DIR / "results_d430.json",
        include_canonical_tg5=True,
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
    (_PKG_DIR / "results_d430.json").write_text(json.dumps(fresh_res, indent=2) + "\n", encoding="utf-8")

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
                "raw_p": v["primary_p_exact"],
                "holm_p": v["holm"]["holm_adj_p"],
                "confirmed": v["confirmed"],
            }
            for k, v in fresh_res["primary_summary"].items()
        },
        "secondary_summary": {
            k: {
                "mean_diff": v["mean_diff"],
                "w_t_l": f"{v['wins']}/{v['ties']}/{v['losses']}",
                "raw_p": v["primary_p_exact"],
                "bh_q": v["bh"]["bh_q"],
                "sig_q05": v["bh"]["significant_at_q_0_05"],
            }
            for k, v in fresh_res["secondary_summary"].items()
        },
        "py_pyo_parity": parity_fresh,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
