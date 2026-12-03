"""
Stage S9 (`d440_factual_curious_sleeping_mind`) Runner, Pre-Fresh Cryptographic Locker,
Lock Verifier, and Determinism / `python3 == python3 -O` Parity Auditor (`run_d440.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy — ZERO `scipy`, ZERO `pickle`,
ZERO bare `assert`s, single-threaded BLAS/OpenMP, max `<= 4` workers!).
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import dataclasses
import datetime
import hashlib
import json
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

from check_seed_disjointness import run_disjointness_audit  # noqa: E402
from d440_body import S9BodyConfig, verify_all_stage_s9_body_invariants  # noqa: E402
from d440_data import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FOLDCORE_ARCHIVE_VERSION,
    FROZEN_DATASET_FILES,
    _require,
    file_sha256,
    load_ptb_prose_dataset,
    load_wt2_prose_dataset,
    verify_all_frozen_dataset_digests,
)
from d440_probes import (  # noqa: E402
    D440Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    evaluate_single_seed,
    get_train_wt2_atlas,
    holm_bonferroni,
    summarize_paired_diffs,
)
from d440_voice import VoiceConfigS9  # noqa: E402
from generate_report import generate_all_reports  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d440_data.py",
    "d440_body.py",
    "d440_voice.py",
    "d440_probes.py",
    "check_seed_disjointness.py",
    "generate_report.py",
    "run_d440.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d440.json",
    "audit_extract.json",
    "REPORT.md",
    "SPEECH_GALLERY.md",
    "artifacts/py_pyo_parity.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "runtime_metrics",
    "elapsed_s",
    "wt2_atlas_build_s",
    "ptb_atlas_build_s",
    "timestamp",
    "timestamp_utc",
    "wall_time_s",
    "created_at",
})

# Strictly Non-Tautological Sanity & Physical-Law Gates
SANITY_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene_check", "== 0"),
    ("zero_argmax_or_sort_in_d440_body", "physical_law_check", "== 0"),
    ("zero_source_peek_all_d440_files", "hygiene_check", "== 0"),
    ("zero_external_side_dict_all_d440_files", "hygiene_check", "== 0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene_check", "== True"),
    ("live_zero_scipy_ml_autograd_pickle", "hygiene_check", "== True"),
    ("seed_disjointness_clean", "hygiene_check", "== True"),
    ("py_vs_pyo_bit_exact", "hygiene_check", "== True"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "== True"),
    ("stage_s9_body_unit_invariants_passed", "physical_law_check", "== True"),
    ("body_reset_keep_gauge_outer_drift_zero", "non_interference_check", "== 0.0"),
    ("fcs1_body_v_role_active_on_recall_gt", "physical_law_check", "> 0.99"),
    ("fcs1_archive_outer_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("fcs1_archive_cold_index_pr_gt", "physical_law_check", "> 15.0"),
    ("fcs1_archive_page_top2_hit_ge", "physical_law_check", ">= 0.90"),
    ("fcs1_clean_goc_tap_byte_exact_all_seeds", "non_interference_check", "== True"),
    ("fcs1_clean_native_vault_roundtrip_exact_all_seeds", "implementation_sanity", "== True"),
    ("fcs2_it_was_not_until_rate_lt", "anti_boilerplate_check", "< 0.05"),
    ("fcs2_non_empty_subject_rate_ge", "anti_boilerplate_check", ">= 0.90"),
    ("fcs3_question_validity_rate_ge", "curiosity_grammar_check", ">= 0.85"),
    ("fcs3_ood_hallucination_rate_le", "abstention_safety_check", "<= 0.10"),
    ("fcs4_sleep_3nights_outer_drift_exact_zero", "non_interference_check", "== 0.0"),
    ("fcs5_all6_arms_prob_norm_err_lt", "numerical_identity", "< 1e-12"),
    ("fcs5_future_mutated_prefix_invariance_zero", "causality_check", "== 0.0"),
    ("fcs5_future_mutated_final_body_diff_gt", "causality_non_trivial_check", "> 0.05"),
    ("fcs6_10k_all4_regimes_1lit_recall_ge", "physical_law_check", ">= 0.99"),
    ("fcs6_stateless_c12_zero_per_query_violations", "physical_law_check", "== 0"),
    ("fcs6_stateless_c12_monotonic_all_seeds", "physical_law_check", "== True"),
    ("fcs6_d11_per_sector_monotonic_all_seeds", "online_adaptation_check", "== True"),
    ("fcs6_na_outer_filler_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("fcs6_na_noether_norm_err_lt", "physical_law_check", "< 1e-12"),
    ("fcs6_3hop_r3_body_diff_exact_zero", "implementation_sanity", "== 0.0"),
    ("fcs6_3hop_r3_procrustes_lt", "numerical_identity", "< 1e-12"),
    ("fcs6_3hop_r3_exact_strings_all", "implementation_sanity", "== True"),
    ("fcs6_3hop_r3_zero_pickle_calls_traced", "hygiene_check", "== 0"),
)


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
    return evaluate_single_seed(int(seed), D440Config(), VoiceConfigS9(), run_unit_checks=bool(run_uc))


def verify_py_pyo_parity(seed: int, *, pooled_row: dict[str, Any] | None, out_path: Path) -> dict[str, Any]:
    code = "\n".join([
        "import json, sys",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "from d440_probes import D440Config, evaluate_single_seed",
        "from d440_voice import VoiceConfigS9",
        f"row = evaluate_single_seed({int(seed)}, D440Config(), VoiceConfigS9(), run_unit_checks=True)",
        "print(json.dumps(row, sort_keys=True, separators=(',', ':')))",
    ])
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    p1 = subprocess.Popen([sys.executable, "-c", code], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    p2 = subprocess.Popen([sys.executable, "-O", "-c", code], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    out1, err1 = p1.communicate()
    out2, err2 = p2.communicate()
    _require(p1.returncode == 0, f"python3 parity subprocess failed: {err1}")
    _require(p2.returncode == 0, f"python3 -O parity subprocess failed: {err2}")
    d1 = _strip_wall_clock_fields(json.loads(out1))
    d2 = _strip_wall_clock_fields(json.loads(out2))
    s1 = json.dumps(d1, sort_keys=True, separators=(",", ":")).encode("utf-8")
    s2 = json.dumps(d2, sort_keys=True, separators=(",", ":")).encode("utf-8")
    h1 = hashlib.sha256(s1).hexdigest()
    h2 = hashlib.sha256(s2).hexdigest()
    pooled_exact = True
    if pooled_row is not None:
        dp = _strip_wall_clock_fields(pooled_row)
        if dp.get("body_unit_invariants") is None:
            d1_cmp = dict(d1)
            d1_cmp["body_unit_invariants"] = None
            sp = json.dumps(dp, sort_keys=True, separators=(",", ":")).encode("utf-8")
            s1_cmp = json.dumps(d1_cmp, sort_keys=True, separators=(",", ":")).encode("utf-8")
            pooled_exact = hashlib.sha256(sp).hexdigest() == hashlib.sha256(s1_cmp).hexdigest()
        else:
            sp = json.dumps(dp, sort_keys=True, separators=(",", ":")).encode("utf-8")
            pooled_exact = hashlib.sha256(sp).hexdigest() == h1

    report = {
        "seed": int(seed),
        "timestamp_utc": _utc_now_iso(),
        "python_executable": sys.executable,
        "sha256_python": h1,
        "sha256_python_O": h2,
        "identical": bool(h1 == h2),
        "pooled_vs_parity_exact": bool(pooled_exact),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def write_prereg_lock() -> dict[str, Any]:
    fresh_present = _scan_existing_fresh_files()
    _require(len(fresh_present) == 0, f"Refusing to write lock while fresh outputs exist: {fresh_present}")

    verify_all_frozen_dataset_digests()
    wt2_dev = load_wt2_prose_dataset(include_test=False)
    ptb_dev = load_ptb_prose_dataset(include_test=False)
    _require(not bool(wt2_dev["provenance"]["test_parsed_at_load"]), "WT-2 test parsed during lock!")
    _require(not bool(ptb_dev["provenance"]["test_parsed_at_load"]), "PTB test parsed during lock!")

    for rel in LOCKED_DEV_ARTIFACTS:
        _require((_PKG_DIR / rel).is_file(), f"Missing required dev artifact before lock: {rel}")

    disj = json.loads((_PKG_DIR / "artifacts" / "seed_disjointness.json").read_text(encoding="utf-8"))
    _require(bool(disj.get("clean")), "seed_disjointness.json is not clean!")
    parity_dev = json.loads((_PKG_DIR / "artifacts" / "py_pyo_parity_dev.json").read_text(encoding="utf-8"))
    _require(bool(parity_dev.get("identical")) and bool(parity_dev.get("pooled_vs_parity_exact")), "dev parity not clean!")

    locked_files: dict[str, dict[str, str]] = {}
    for rel in LOCKED_CODE_FILES:
        locked_files[f"code/{rel}"] = _portable_path_entry(_PKG_DIR / rel)
    for rel in LOCKED_DEV_ARTIFACTS:
        locked_files[f"dev/{rel}"] = _portable_path_entry(_PKG_DIR / rel)
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        locked_files[f"external_module/{label}"] = _portable_path_entry(ext_path)
    for label, ds_path in sorted(FROZEN_DATASET_FILES.items()):
        locked_files[f"dataset/{label}"] = _portable_path_entry(ds_path)

    lock_doc = {
        "study_id": "d440_factual_curious_sleeping_mind",
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "foldcore_archive_version": str(FOLDCORE_ARCHIVE_VERSION),
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "test_parsed_at_lock": {
            "wikitext2_test": bool(wt2_dev["provenance"]["test_parsed_at_load"]),
            "ptb_test": bool(ptb_dev["provenance"]["test_parsed_at_load"]),
        },
        "d440_config": dataclasses.asdict(D440Config()),
        "voice_config": dataclasses.asdict(VoiceConfigS9()),
        "body_config": dataclasses.asdict(S9BodyConfig()),
        "primary_contrasts": [list(x) for x in PRIMARY_CONTRASTS],
        "secondary_contrasts": [list(x) for x in SECONDARY_CONTRASTS],
        "sanity_gate_specs": [list(x) for x in SANITY_GATE_SPECS],
        "n_locked_files": len(locked_files),
        "locked_files": locked_files,
    }
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    lock_path.write_text(json.dumps(lock_doc, indent=2) + "\n", encoding="utf-8")
    return lock_doc


def verify_prereg_lock() -> dict[str, Any]:
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(lock_path.is_file(), f"Missing PREREG_LOCK.json at {lock_path}")
    lock_doc = json.loads(lock_path.read_text(encoding="utf-8"))
    mismatches: list[dict[str, Any]] = []
    n_ok = 0
    locked = lock_doc["locked_files"]
    for label, entry in locked.items():
        fpath = _resolve_locked_entry_path(entry)
        if not fpath.is_file():
            mismatches.append({"label": label, "reason": "missing", "path": str(fpath)})
            continue
        actual = file_sha256(fpath)
        if actual != entry["sha256"]:
            mismatches.append({"label": label, "expected": entry["sha256"], "actual": actual})
        else:
            n_ok += 1
    return {
        "verified": bool(len(mismatches) == 0 and n_ok == len(locked)),
        "n_verified": n_ok,
        "n_total": len(locked),
        "mismatches": mismatches,
        "lock_sha256": file_sha256(lock_path),
    }


def _aggregate_and_judge(
    mode: str,
    seeds: list[int],
    per_seed: list[dict[str, Any]],
    disj: dict[str, Any],
    parity: dict[str, Any],
    lock_ver: dict[str, Any] | None,
    wilc_uc: dict[str, Any],
    elapsed_total_s: float,
) -> dict[str, Any]:
    is_fresh = mode == "fresh"
    n_s = len(per_seed)
    wt2_prov = load_wt2_prose_dataset(include_test=is_fresh)["provenance"]
    ptb_prov = load_ptb_prose_dataset(include_test=is_fresh)["provenance"]
    wt2_atlas = get_train_wt2_atlas(VoiceConfigS9())

    # Primary Holm-Bonferroni (m = 6, alpha = 0.05)
    prim_summaries: dict[str, dict[str, Any]] = {}
    prim_p_map: dict[str, float] = {}
    for cname, rung, direction, _test in PRIMARY_CONTRASTS:
        diffs = [float(r["contrasts"][cname]) for r in per_seed]
        summ = summarize_paired_diffs(diffs, expected_direction=direction)
        prim_summaries[cname] = {"rung": rung, "summary": summ}
        prim_p_map[cname] = float(summ["exact_wilcoxon_p_exact"])
    holm_res = holm_bonferroni(prim_p_map, alpha=0.05)
    primary_out: dict[str, dict[str, Any]] = {}
    for cname, rung, direction, _test in PRIMARY_CONTRASTS:
        summ = prim_summaries[cname]["summary"]
        h = holm_res[cname]
        passed = (
            bool(summ["direction_matched"] and h["significant_at_0_05"])
            if is_fresh
            else bool(summ["direction_matched"] and summ["wins"] == n_s)
        )
        primary_out[cname] = {"rung": rung, "summary": summ, "holm": h, "passed": passed}

    # Secondary Directional BH-FDR (m = 14, q = 0.05)
    sec_summaries: dict[str, dict[str, Any]] = {}
    sec_p_map: dict[str, float] = {}
    sec_dir_map: dict[str, bool] = {}
    for cname, rung, direction in SECONDARY_CONTRASTS:
        diffs = [float(r["secondary_contrasts"][cname]) for r in per_seed]
        summ = summarize_paired_diffs(diffs, expected_direction=direction)
        sec_summaries[cname] = {"rung": rung, "summary": summ}
        sec_p_map[cname] = float(summ["exact_wilcoxon_p_exact"])
        sec_dir_map[cname] = bool(summ["direction_matched"])
    bh_res = benjamini_hochberg_directional(sec_p_map, sec_dir_map, q=0.05)
    secondary_out: dict[str, dict[str, Any]] = {}
    for cname, rung, _direction in SECONDARY_CONTRASTS:
        secondary_out[cname] = {
            "rung": rung,
            "summary": sec_summaries[cname]["summary"],
            "bh": bh_res[cname],
        }

    # Per-Rung Aggregates
    f1_mkeys = list(per_seed[0]["FCS_1_FactualLosslessUnfold"]["arms"]["factual_unfold_livemind"].keys())
    fcs1_arms = {
        ak: {mk: round(float(np.mean([r["FCS_1_FactualLosslessUnfold"]["arms"][ak][mk] for r in per_seed])), 6) for mk in f1_mkeys}
        for ak in per_seed[0]["FCS_1_FactualLosslessUnfold"]["arms"].keys()
    }
    fcs2_arms = {
        ak: {
            mk: round(float(np.mean([r["FCS_2_SubjectFirstRoleSwap"]["arms"][ak][mk] for r in per_seed])), 6)
            for mk in per_seed[0]["FCS_2_SubjectFirstRoleSwap"]["arms"][ak].keys()
        }
        for ak in per_seed[0]["FCS_2_SubjectFirstRoleSwap"]["arms"].keys()
    }
    fcs3_arms = {
        ak: {
            mk: round(float(np.mean([r["FCS_3_CuriousQuestionLearning"]["arms"][ak][mk] for r in per_seed])), 6)
            for mk in per_seed[0]["FCS_3_CuriousQuestionLearning"]["arms"][ak].keys()
        }
        for ak in per_seed[0]["FCS_3_CuriousQuestionLearning"]["arms"].keys()
    }
    fcs4_arms = {
        ak: {
            mk: round(float(np.mean([r["FCS_4_MultiDaySleepConsolidation"]["arms"][ak][mk] for r in per_seed])), 6)
            for mk in per_seed[0]["FCS_4_MultiDaySleepConsolidation"]["arms"][ak].keys()
        }
        for ak in per_seed[0]["FCS_4_MultiDaySleepConsolidation"]["arms"].keys()
    }

    def _agg_fcs5(ck: str) -> dict[str, Any]:
        out_l: dict[str, Any] = {}
        for l_key in ("L_1", "L_6", "L_10"):
            sample_lg = per_seed[0]["FCS_5_ConfGatedEpisodicReturnPPL"][ck]["by_lag"][l_key]
            arms_5 = list(sample_lg["nll_full"].keys())
            out_l[l_key] = {
                "nll_full": {a: round(float(np.mean([r["FCS_5_ConfGatedEpisodicReturnPPL"][ck]["by_lag"][l_key]["nll_full"][a] for r in per_seed])), 6) for a in arms_5},
                "nll_ret": {a: round(float(np.mean([r["FCS_5_ConfGatedEpisodicReturnPPL"][ck]["by_lag"][l_key]["nll_ret"][a] for r in per_seed])), 6) for a in arms_5},
                "nll_early24": {a: round(float(np.mean([r["FCS_5_ConfGatedEpisodicReturnPPL"][ck]["by_lag"][l_key]["nll_early24"][a] for r in per_seed])), 6) for a in arms_5},
                "lm_minus_sev_early24": round(float(np.mean([r["FCS_5_ConfGatedEpisodicReturnPPL"][ck]["by_lag"][l_key]["lm_minus_sev_early24"] for r in per_seed])), 6),
                "lm_gcm_minus_sev_gcm_early24": round(float(np.mean([r["FCS_5_ConfGatedEpisodicReturnPPL"][ck]["by_lag"][l_key]["lm_gcm_minus_sev_gcm_early24"] for r in per_seed])), 6),
                "lm_minus_sev_ret48": round(float(np.mean([r["FCS_5_ConfGatedEpisodicReturnPPL"][ck]["by_lag"][l_key]["lm_minus_sev_ret48"] for r in per_seed])), 6),
                "lm_minus_sev_full": round(float(np.mean([r["FCS_5_ConfGatedEpisodicReturnPPL"][ck]["by_lag"][l_key]["lm_minus_sev_full"] for r in per_seed])), 6),
            }
        return out_l

    reg_keys = list(per_seed[0]["FCS_6_Stateless10KSO64ClosedLoop"]["regimes_10k"].keys())
    fcs6_regimes = {
        rk: {
            mk: round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["regimes_10k"][rk][mk] for r in per_seed])), 6)
            for mk in ("mean_t_stop", "recall_1lit", "mean_c12_final")
        }
        for rk in reg_keys
    }
    fcs6_na_arms = {
        ak: {"lex_tfidf_acc": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["nonabelian_so64"]["arms"][ak]["lex_tfidf_acc"] for r in per_seed])), 6)}
        for ak in per_seed[0]["FCS_6_Stateless10KSO64ClosedLoop"]["nonabelian_so64"]["arms"].keys()
    }
    fcs6_cl_arms = {
        ak: {"hops23_lex_tfidf": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["closed_loop_3hop"]["arms"][ak]["hops23_lex_tfidf"] for r in per_seed])), 6)}
        for ak in per_seed[0]["FCS_6_Stateless10KSO64ClosedLoop"]["closed_loop_3hop"]["arms"].keys()
    }

    agg = {
        "fcs1_arms": fcs1_arms,
        "fcs1_archive_cold_pr_mean": round(float(np.mean([r["FCS_1_FactualLosslessUnfold"]["archive_cold_index_pr"] for r in per_seed])), 4),
        "fcs1_archive_page_top2_hit_mean": round(float(np.mean([r["FCS_1_FactualLosslessUnfold"]["archive_page_top2_hit_rate"] for r in per_seed])), 6),
        "fcs1_max_outer_drift": float(max(r["invariants"]["fcs1_archive_outer_drift"] for r in per_seed)),
        "fcs1_min_v_role_norm": float(min(r["invariants"]["fcs1_body_v_role_active_norm"] for r in per_seed)),
        "fcs1_native_edit_f1_flip": round(float(np.mean([r["FCS_1_FactualLosslessUnfold"]["native_edit_f1_flip"] for r in per_seed])), 6),
        "fcs1_clean_goc_exact_count": int(sum(1 for r in per_seed if r["invariants"]["fcs1_clean_goc_tap_byte_exact"])),
        "fcs1_clean_vault_exact_count": int(sum(1 for r in per_seed if r["invariants"]["fcs1_clean_vault_roundtrip_exact"])),
        "fcs1_goc_live_adj_mean": round(float(np.mean([r["FCS_1_FactualLosslessUnfold"]["goc_live_adj_cos"] for r in per_seed])), 6),
        "fcs1_goc_shuf_adj_mean": round(float(np.mean([r["FCS_1_FactualLosslessUnfold"]["goc_shuf_adj_cos"] for r in per_seed])), 6),
        "fcs2_arms": fcs2_arms,
        "fcs3_arms": fcs3_arms,
        "fcs4_arms": fcs4_arms,
        "fcs4_cold_pages_mean": round(float(np.mean([r["FCS_4_MultiDaySleepConsolidation"]["sleep_cold_pages_total"] for r in per_seed])), 2),
        "fcs4_cold_pr_mean": round(float(np.mean([r["FCS_4_MultiDaySleepConsolidation"]["sleep_cold_index_pr"] for r in per_seed])), 4),
        "fcs4_max_night_outer_drift": float(max(r["invariants"]["fcs4_sleep_max_outer_drift"] for r in per_seed)),
        "fcs4_max_night_wire_drift": float(max(r["FCS_4_MultiDaySleepConsolidation"]["max_night_wire_drift"] for r in per_seed)),
        "fcs5_wt2": _agg_fcs5("wt2"),
        "fcs5_ptb": _agg_fcs5("ptb_6th_look"),
        "fcs5_max_prob_norm_err": float(max(r["invariants"]["fcs5_max_prob_norm_err"] for r in per_seed)),
        "fcs5_max_causal_prefix_diff": float(max(r["invariants"]["fcs5_max_causal_prefix_diff"] for r in per_seed)),
        "fcs5_min_causal_final_diff": float(min(r["invariants"]["fcs5_min_causal_final_diff"] for r in per_seed)),
        "fcs6_regimes_10k": fcs6_regimes,
        "fcs6_h3b_all_osc_t": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["h3b_16_all_osc"]["mean_t_stop"] for r in per_seed])), 4),
        "fcs6_h3b_ticks_saved_mean": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["h3b_ticks_saved"] for r in per_seed])), 4),
        "fcs6_h3b_speedup_mean": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["h3b_speedup"] for r in per_seed])), 4),
        "fcs6_10k_min_1lit_recall": float(min(r["invariants"]["fcs6_10k_min_1lit_recall"] for r in per_seed)),
        "fcs6_c12_sweep": {
            "t_020": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["c12_counterfactual_sweep"]["c_020"]["mean_t_stop"] for r in per_seed])), 4),
            "t_055": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["c12_counterfactual_sweep"]["c_055"]["mean_t_stop"] for r in per_seed])), 4),
            "t_080": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["c12_counterfactual_sweep"]["c_080"]["mean_t_stop"] for r in per_seed])), 4),
        },
        "fcs6_c12_total_violations": int(sum(r["invariants"]["fcs6_c12_per_query_violations"] for r in per_seed)),
        "fcs6_c12_mono_count": int(sum(1 for r in per_seed if r["invariants"]["fcs6_c12_strict_monotonic"])),
        "fcs6_d11_per_tmid_mean": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["d11_stride"]["per_sector_stride"]["acc_tmid"] for r in per_seed])), 6),
        "fcs6_d11_glob_tmid_mean": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["d11_stride"]["global_stride_d437_bug"]["acc_tmid"] for r in per_seed])), 6),
        "fcs6_d11_per_mono_count": int(sum(1 for r in per_seed if r["invariants"]["fcs6_d11_per_sector_monotonic"])),
        "fcs6_na_arms": fcs6_na_arms,
        "fcs6_na_max_outer_drift": float(max(r["invariants"]["fcs6_na_outer_filler_drift"] for r in per_seed)),
        "fcs6_na_max_noether": float(max(r["invariants"]["fcs6_na_noether_norm_err"] for r in per_seed)),
        "fcs6_cl_arms": fcs6_cl_arms,
        "fcs6_cl_hop2_hit": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["closed_loop_3hop"]["hop2_page0_hit_rate"] for r in per_seed])), 6),
        "fcs6_cl_hop3_hit": round(float(np.mean([r["FCS_6_Stateless10KSO64ClosedLoop"]["closed_loop_3hop"]["hop3_page1_hit_rate"] for r in per_seed])), 6),
        "fcs6_cl_max_r3_body_diff": float(max(r["invariants"]["fcs6_cl_r3_body_diff"] for r in per_seed)),
        "fcs6_cl_max_r3_procrustes": float(max(r["invariants"]["fcs6_cl_r3_procrustes"] for r in per_seed)),
        "fcs6_cl_r3_exact_all": bool(all(r["invariants"]["fcs6_cl_r3_exact_strings"] for r in per_seed)),
        "fcs6_cl_total_pickle_calls": int(sum(r["invariants"]["fcs6_cl_r3_pickle_calls"] for r in per_seed)),
    }

    body_uc = per_seed[0].get("body_unit_invariants") or verify_all_stage_s9_body_invariants()
    fcs2_it_mean = float(fcs2_arms["role_bound_livemind"]["it_was_not_until_rate"])
    fcs2_ne_mean = float(fcs2_arms["role_bound_livemind"]["non_empty_subject_rate"])
    fcs3_qv_mean = float(fcs3_arms["curious_voluntary_gate_mind"]["question_validity_rate"])
    fcs3_ood_mean = float(fcs3_arms["curious_voluntary_gate_mind"]["ood_hallucination_rate"])

    gate_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(disj["bare_assert_files"]), len(disj["bare_assert_files"]) == 0),
        "zero_argmax_or_sort_in_d440_body": (len(disj["d440_body_argmax_hits"]), len(disj["d440_body_argmax_hits"]) == 0),
        "zero_source_peek_all_d440_files": (len(disj["d440_source_peek_hits"]), len(disj["d440_source_peek_hits"]) == 0),
        "zero_external_side_dict_all_d440_files": (len(disj["d440_side_dict_hits"]), len(disj["d440_side_dict_hits"]) == 0),
        "pure_physics_ast_clean_all_executed_files": (bool(disj["pure_physics_ast_audit"]["clean"]), bool(disj["pure_physics_ast_audit"]["clean"])),
        "live_zero_scipy_ml_autograd_pickle": (bool(disj["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"]), bool(disj["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"])),
        "seed_disjointness_clean": (bool(disj["clean"]), bool(disj["clean"])),
        "py_vs_pyo_bit_exact": (bool(parity["identical"] and parity["pooled_vs_parity_exact"]), bool(parity["identical"] and parity["pooled_vs_parity_exact"])),
        "dp_wilcoxon_unit_check_verified": (bool(wilc_uc["verified"]), bool(wilc_uc["verified"])),
        "stage_s9_body_unit_invariants_passed": (bool(body_uc["passed"]), bool(body_uc["passed"])),
        "body_reset_keep_gauge_outer_drift_zero": (
            float(body_uc["sleep_outer_drift"]),
            bool(body_uc["sleep_consolidate_ok"])
            and float(body_uc["sleep_outer_drift"]) == 0.0
            and float(body_uc["sleep_wire_drift"]) == 0.0,
        ),
        "fcs1_body_v_role_active_on_recall_gt": (agg["fcs1_min_v_role_norm"], agg["fcs1_min_v_role_norm"] > 0.99),
        "fcs1_archive_outer_drift_exact_zero": (agg["fcs1_max_outer_drift"], agg["fcs1_max_outer_drift"] == 0.0),
        "fcs1_archive_cold_index_pr_gt": (min(r["invariants"]["fcs1_archive_cold_pr"] for r in per_seed), min(r["invariants"]["fcs1_archive_cold_pr"] for r in per_seed) > 15.0),
        "fcs1_archive_page_top2_hit_ge": (agg["fcs1_archive_page_top2_hit_mean"], agg["fcs1_archive_page_top2_hit_mean"] >= 0.90),
        "fcs1_clean_goc_tap_byte_exact_all_seeds": (agg["fcs1_clean_goc_exact_count"] == n_s, agg["fcs1_clean_goc_exact_count"] == n_s),
        "fcs1_clean_native_vault_roundtrip_exact_all_seeds": (agg["fcs1_clean_vault_exact_count"] == n_s, agg["fcs1_clean_vault_exact_count"] == n_s),
        "fcs2_it_was_not_until_rate_lt": (fcs2_it_mean, fcs2_it_mean < 0.05),
        "fcs2_non_empty_subject_rate_ge": (fcs2_ne_mean, fcs2_ne_mean >= 0.90),
        "fcs3_question_validity_rate_ge": (fcs3_qv_mean, fcs3_qv_mean >= 0.85),
        "fcs3_ood_hallucination_rate_le": (fcs3_ood_mean, fcs3_ood_mean <= 0.10),
        "fcs4_sleep_3nights_outer_drift_exact_zero": (agg["fcs4_max_night_outer_drift"], agg["fcs4_max_night_outer_drift"] == 0.0 and agg["fcs4_max_night_wire_drift"] == 0.0),
        "fcs5_all6_arms_prob_norm_err_lt": (agg["fcs5_max_prob_norm_err"], agg["fcs5_max_prob_norm_err"] < 1e-12),
        "fcs5_future_mutated_prefix_invariance_zero": (agg["fcs5_max_causal_prefix_diff"], agg["fcs5_max_causal_prefix_diff"] == 0.0),
        "fcs5_future_mutated_final_body_diff_gt": (agg["fcs5_min_causal_final_diff"], agg["fcs5_min_causal_final_diff"] > 0.05),
        "fcs6_10k_all4_regimes_1lit_recall_ge": (agg["fcs6_10k_min_1lit_recall"], agg["fcs6_10k_min_1lit_recall"] >= 0.99),
        "fcs6_stateless_c12_zero_per_query_violations": (agg["fcs6_c12_total_violations"], agg["fcs6_c12_total_violations"] == 0),
        "fcs6_stateless_c12_monotonic_all_seeds": (agg["fcs6_c12_mono_count"] == n_s, agg["fcs6_c12_mono_count"] == n_s),
        "fcs6_d11_per_sector_monotonic_all_seeds": (agg["fcs6_d11_per_mono_count"] == n_s, agg["fcs6_d11_per_mono_count"] == n_s),
        "fcs6_na_outer_filler_drift_exact_zero": (agg["fcs6_na_max_outer_drift"], agg["fcs6_na_max_outer_drift"] == 0.0),
        "fcs6_na_noether_norm_err_lt": (agg["fcs6_na_max_noether"], agg["fcs6_na_max_noether"] < 1e-12),
        "fcs6_3hop_r3_body_diff_exact_zero": (agg["fcs6_cl_max_r3_body_diff"], agg["fcs6_cl_max_r3_body_diff"] == 0.0),
        "fcs6_3hop_r3_procrustes_lt": (agg["fcs6_cl_max_r3_procrustes"], agg["fcs6_cl_max_r3_procrustes"] < 1e-12),
        "fcs6_3hop_r3_exact_strings_all": (agg["fcs6_cl_r3_exact_all"], agg["fcs6_cl_r3_exact_all"]),
        "fcs6_3hop_r3_zero_pickle_calls_traced": (agg["fcs6_cl_total_pickle_calls"], agg["fcs6_cl_total_pickle_calls"] == 0),
    }

    sanity_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in SANITY_GATE_SPECS:
        obs, ok = gate_obs[gname]
        sanity_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    n_prim_pass = sum(1 for r in primary_out.values() if r["passed"])
    n_sec_conf = (
        sum(1 for r in secondary_out.values() if r["bh"]["confirmed_directional"])
        if is_fresh
        else sum(1 for r in secondary_out.values() if r["summary"]["direction_matched"] and r["summary"]["wins"] == n_s)
    )
    n_sec_rev = sum(1 for r in secondary_out.values() if r["bh"]["significant_reversal"])
    n_g_pass = sum(1 for g in sanity_gates.values() if g["passed"])

    verdict = {
        "primary_holm_passed": int(n_prim_pass),
        "primary_holm_total": len(PRIMARY_CONTRASTS),
        "secondary_bh_confirmed": int(n_sec_conf),
        "secondary_bh_total": len(SECONDARY_CONTRASTS),
        "secondary_bh_reversals": int(n_sec_rev),
        "sanity_gates_passed": int(n_g_pass),
        "sanity_gates_total": len(SANITY_GATE_SPECS),
        "overall_pass": bool(
            n_prim_pass == len(PRIMARY_CONTRASTS)
            and n_sec_rev == 0
            and n_g_pass == len(SANITY_GATE_SPECS)
        ),
    }

    return {
        "study_id": "d440_factual_curious_sleeping_mind",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d440_config": dataclasses.asdict(D440Config()),
        "voice_config": dataclasses.asdict(VoiceConfigS9()),
        "body_config": dataclasses.asdict(S9BodyConfig()),
        "provenance": {
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "foldcore_archive_version": str(FOLDCORE_ARCHIVE_VERSION),
            "wt2_test_parsed_at_load": bool(wt2_prov["test_parsed_at_load"]),
            "ptb_test_parsed_at_load": bool(ptb_prov["test_parsed_at_load"]),
            "ptb_sequential_look_count": int(ptb_prov.get("sequential_look_count", 6)),
            "n_unsupervised_predicates": int(wt2_atlas.n_unsupervised_predicates),
            "n_independent_broad_verbs": int(wt2_atlas.n_independent_broad_verbs),
            "lock_verified": bool(lock_ver["verified"]) if lock_ver is not None else None,
            "n_locked_files_verified": int(lock_ver["n_verified"]) if lock_ver is not None else 0,
            "n_locked_files_total": int(lock_ver["n_total"]) if lock_ver is not None else 0,
            "lock_sha256": lock_ver["lock_sha256"] if lock_ver is not None else None,
            "py_pyo_parity_identical": bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
        },
        "verdict": verdict,
        "primary_contrasts_holm": primary_out,
        "secondary_contrasts_bh_fdr": secondary_out,
        "aggregates": agg,
        "sanity_gates": sanity_gates,
        "per_seed": per_seed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Stage S9 (d440) Factual, Curious, & Sleeping Living Mind Study.")
    parser.add_argument("--mode", choices=("dev", "fresh"), default=None)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--write-lock", action="store_true")
    parser.add_argument("--verify-lock", action="store_true")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 4, f"workers must be in [1, 4], got {args.workers}")

    if args.verify_lock:
        lv = verify_prereg_lock()
        print(json.dumps(lv, indent=2))
        return 0 if lv["verified"] else 1

    if args.write_lock:
        lock_doc = write_prereg_lock()
        lv = verify_prereg_lock()
        print(json.dumps({
            "lock_written": True,
            "n_locked_files": lock_doc["n_locked_files"],
            "fresh_files_present_at_lock": lock_doc["fresh_files_present_at_lock"],
            "test_parsed_at_lock": lock_doc["test_parsed_at_lock"],
            "verify_immediately": lv,
        }, indent=2))
        return 0 if lv["verified"] else 1

    _require(args.mode in ("dev", "fresh"), "Must specify --mode dev, --mode fresh, --write-lock, or --verify-lock")

    t_all = time.perf_counter()
    verify_all_frozen_dataset_digests()
    wilc_uc = dp_wilcoxon_unit_check()

    lock_ver: dict[str, Any] | None = None
    if args.mode == "fresh":
        lock_ver = verify_prereg_lock()
        _require(bool(lock_ver["verified"]), f"PREREG_LOCK verification failed before fresh run: {lock_ver}")

    seeds = list(DEV_SEEDS) if args.mode == "dev" else list(FRESH_SEEDS)
    jobs = [(sd, idx == 0) for idx, sd in enumerate(seeds)]

    if int(args.workers) == 1:
        per_seed = [_worker_eval(j) for j in jobs]
    else:
        with ProcessPoolExecutor(max_workers=int(args.workers)) as pool:
            per_seed = list(pool.map(_worker_eval, jobs))

    art_dir = _PKG_DIR / "artifacts"
    art_dir.mkdir(parents=True, exist_ok=True)
    parity_path = art_dir / ("py_pyo_parity_dev.json" if args.mode == "dev" else "py_pyo_parity.json")
    parity = verify_py_pyo_parity(seeds[0], pooled_row=per_seed[0], out_path=parity_path)

    disj = run_disjointness_audit()
    if args.mode == "dev":
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj, indent=2) + "\n", encoding="utf-8")

    results_doc = _aggregate_and_judge(
        args.mode, seeds, per_seed, disj, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
    )

    if args.mode == "dev":
        dev_out = art_dir / "results_dev.json"
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        disj2 = run_disjointness_audit()
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj2, indent=2) + "\n", encoding="utf-8")
        results_doc["sanity_gates"]["seed_disjointness_clean"]["observed"] = bool(disj2["clean"])
        results_doc["sanity_gates"]["seed_disjointness_clean"]["passed"] = bool(disj2["clean"])
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        generate_all_reports(dev_out, art_dir / "REPORT_DEV.md", art_dir / "SPEECH_GALLERY_DEV.md")
    else:
        res_out = _PKG_DIR / "results_d440.json"
        res_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        audit_extract = {k: v for k, v in results_doc.items() if k != "per_seed"}
        (_PKG_DIR / "audit_extract.json").write_text(json.dumps(audit_extract, indent=2) + "\n", encoding="utf-8")
        generate_all_reports(res_out, _PKG_DIR / "REPORT.md", _PKG_DIR / "SPEECH_GALLERY.md")
        lv_post = verify_prereg_lock()
        _require(bool(lv_post["verified"]), f"PREREG_LOCK post-fresh verification failed: {lv_post}")

    print(json.dumps({
        "mode": args.mode,
        "wall_time_s": results_doc["wall_time_s"],
        "verdict": results_doc["verdict"],
        "primary_summary": {
            k: {
                "mean": v["summary"]["mean_diff"],
                "wtl": f"{v['summary']['wins']}/{v['summary']['ties']}/{v['summary']['losses']}",
                "p_holm": v["holm"]["holm_adj_p"],
                "passed": v["passed"],
            }
            for k, v in results_doc["primary_contrasts_holm"].items()
        },
        "secondary_summary": {
            k: {
                "mean": v["summary"]["mean_diff"],
                "wtl": f"{v['summary']['wins']}/{v['summary']['ties']}/{v['summary']['losses']}",
                "bh_q": v["bh"]["bh_q"],
                "status": v["bh"]["status"],
            }
            for k, v in results_doc["secondary_contrasts_bh_fdr"].items()
        },
        "failed_gates": [k for k, g in results_doc["sanity_gates"].items() if not g["passed"]],
    }, indent=2))
    return 0 if results_doc["verdict"]["overall_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
