"""
Stage S7 (`d438_fluent_mind_driven_speech`) Runner, Pre-Fresh Cryptographic Locker,
Lock Verifier, and Determinism / `python3 == python3 -O` Parity Auditor (`run_d438.py`).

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
from d438_body import S7BodyConfig, verify_all_stage_s7_body_invariants  # noqa: E402
from d438_data import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FOLDCORE_ARCHIVE_VERSION,
    FROZEN_DATASET_FILES,
    _require,
    file_sha256,
    load_ptb_prose_dataset,
    load_wt2_prose_dataset,
    verify_all_frozen_dataset_digests,
)
from d438_probes import (  # noqa: E402
    D438Config,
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
from d438_voice import VoiceConfig  # noqa: E402
from generate_report import generate_all_reports  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d438_data.py",
    "d438_body.py",
    "d438_voice.py",
    "d438_probes.py",
    "check_seed_disjointness.py",
    "generate_report.py",
    "run_d438.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d438.json",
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

# Single source of truth for EVERY non-tautological sanity gate (exact 1-to-1 match with PREREG_LOCK.json!)
SANITY_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene_check", "== 0"),
    ("zero_argmax_or_sort_in_d438_body", "physical_law_check", "== 0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene_check", "== True"),
    ("live_zero_scipy_ml_autograd_pickle", "hygiene_check", "== True"),
    ("seed_disjointness_clean", "hygiene_check", "== True"),
    ("py_vs_pyo_bit_exact", "hygiene_check", "== True"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "== True"),
    ("stage_s7_body_unit_invariants_passed", "physical_law_check", "== True"),
    ("fms1_verbatim_6gram_train_exact_zero", "anti_copy_check", "== 0.0"),
    ("fms1_verbatim_6gram_source_exact_zero", "anti_copy_check", "== 0.0"),
    ("fms1_rep4_rate_exact_zero", "anti_loop_check", "== 0.0"),
    ("fms1_clean_clause_rate_exact_one", "grammar_gauge_check", "== 1.0"),
    ("fms1_archive_outer_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("fms1_archive_cold_index_pr_gt", "physical_law_check", "> 15.0"),
    ("fms1_archive_page_top2_hit_ge", "physical_law_check", ">= 0.90"),
    ("fms3_nonabelian_commutator_gt", "physical_law_check", "> 3.0"),
    ("fms3_abelian_commutator_lt", "numerical_identity", "< 1e-11"),
    ("fms3_outer_filler_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("fms3_noether_norm_err_lt", "physical_law_check", "< 1e-12"),
    ("fms4_r3_mid_paragraph_body_diff_exact_zero", "implementation_sanity", "== 0.0"),
    ("fms4_r3_mid_paragraph_procrustes_lt", "numerical_identity", "< 1e-12"),
    ("fms4_r3_mid_paragraph_exact_strings_all", "implementation_sanity", "== True"),
    ("fms5_wt2_prob_norm_err_lt", "numerical_identity", "< 1e-9"),
    ("fms5_ptb_prob_norm_err_lt", "numerical_identity", "< 1e-9"),
    ("fms5_wt2_causal_prefix_invariance_exact_zero", "causality_check", "== 0.0"),
    ("fms5_ptb_causal_prefix_invariance_exact_zero", "causality_check", "== 0.0"),
    ("fms6_10k_lit_only_1lit_recall_ge", "physical_law_check", ">= 0.99"),
    ("fms6_d11_per_sector_monotonic_all_seeds", "online_adaptation_check", "== True"),
    ("fms6_d12_goc_tap_byte_exact_all_seeds", "non_interference_check", "== True"),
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
    return evaluate_single_seed(int(seed), D438Config(), VoiceConfig(), run_unit_checks=bool(run_uc))


def verify_py_pyo_parity(seed: int, *, pooled_row: dict[str, Any] | None, out_path: Path) -> dict[str, Any]:
    """Verify bit-exact parity between `python3` and `python3 -O` on one full seed evaluation."""
    code = "\n".join([
        "import json, sys",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "from d438_probes import D438Config, evaluate_single_seed",
        "from d438_voice import VoiceConfig",
        f"row = evaluate_single_seed({int(seed)}, D438Config(), VoiceConfig(), run_unit_checks=True)",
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
        # Align body_unit_invariants (pooled run only sets it on seed 0)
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
    """Write cryptographic `PREREG_LOCK.json` strictly BEFORE fresh confirmatory execution."""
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
        "study_id": "d438_fluent_mind_driven_speech",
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
        "d438_config": dataclasses.asdict(D438Config()),
        "voice_config": dataclasses.asdict(VoiceConfig()),
        "body_config": dataclasses.asdict(S7BodyConfig()),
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
    """Verify every SHA-256 entry in `PREREG_LOCK.json` against disk (100% ALL MATCH required)."""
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
    out = {
        "verified": bool(len(mismatches) == 0 and n_ok == len(locked)),
        "n_verified": n_ok,
        "n_total": len(locked),
        "mismatches": mismatches,
        "lock_sha256": file_sha256(lock_path),
    }
    return out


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
    wt2_atlas = get_train_wt2_atlas(VoiceConfig())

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
        # In dev (n=4), smallest possible exact 2-sided Wilcoxon p is 2/16 = 0.125; report both Holm and direction!
        passed = bool(summ["direction_matched"] and h["significant_at_0_05"]) if is_fresh else bool(summ["direction_matched"] and summ["wins"] == n_s)
        primary_out[cname] = {"rung": rung, "summary": summ, "holm": h, "passed": passed}

    # Secondary Directional BH-FDR (m = 12, q = 0.05)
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

    # Aggregates across seeds
    arm_keys = list(per_seed[0]["FMS_1_2_LiveMindSpeech"]["arms"].keys())
    metric_keys = list(per_seed[0]["FMS_1_2_LiveMindSpeech"]["arms"][arm_keys[0]].keys())
    fms12_arms_agg = {
        ak: {mk: round(float(np.mean([r["FMS_1_2_LiveMindSpeech"]["arms"][ak][mk] for r in per_seed])), 6) for mk in metric_keys}
        for ak in arm_keys
    }
    fms3_arms_agg = {
        ak: round(float(np.mean([r["FMS_3_NonAbelianSpokenReasoning"]["arms"][ak]["joint_spoken_acc"] for r in per_seed])), 6)
        for ak in per_seed[0]["FMS_3_NonAbelianSpokenReasoning"]["arms"].keys()
    }

    agg = {
        "fms12_arms": fms12_arms_agg,
        "fms1_archive_cold_pr_mean": round(float(np.mean([r["FMS_1_2_LiveMindSpeech"]["archive_cold_index_pr"] for r in per_seed])), 4),
        "fms1_archive_page_top2_hit_mean": round(float(np.mean([r["FMS_1_2_LiveMindSpeech"]["archive_page_top2_hit_rate"] for r in per_seed])), 6),
        "fms1_max_outer_drift": float(max(r["invariants"]["fms1_archive_outer_drift"] for r in per_seed)),
        "d3_edit_flip_mean": round(float(np.mean([r["FMS_1_2_LiveMindSpeech"]["d3_edit_causal_flip"] for r in per_seed])), 6),
        "d3_unedited_flip_mean": round(float(np.mean([r["FMS_1_2_LiveMindSpeech"]["d3_unedited_control_flip"] for r in per_seed])), 6),
        "fms3_arms": fms3_arms_agg,
        "fms4_closed_loop_mean": round(float(np.mean([r["FMS_4_ClosedLoop3HopAndReboot"]["arms"]["closed_loop_3hop"]["hops23_grounding_cos"] for r in per_seed])), 6),
        "fms4_open_loop_mean": round(float(np.mean([r["FMS_4_ClosedLoop3HopAndReboot"]["arms"]["open_loop_static"]["hops23_grounding_cos"] for r in per_seed])), 6),
        "fms4_scrambled_mean": round(float(np.mean([r["FMS_4_ClosedLoop3HopAndReboot"]["arms"]["scrambled_ear_null"]["hops23_grounding_cos"] for r in per_seed])), 6),
        "fms4_max_r3_body_diff": float(max(r["invariants"]["fms4_r3_body_diff"] for r in per_seed)),
        "fms4_max_r3_procrustes": float(max(r["invariants"]["fms4_r3_procrustes_res"] for r in per_seed)),
        "fms4_r3_exact_strings_all": bool(all(r["invariants"]["fms4_r3_exact_strings"] for r in per_seed)),
        "fms5_wt2_nll_live": round(float(np.mean([r["FMS_5_CausalPerplexity"]["wt2"]["nll_live_poe"] for r in per_seed])), 6),
        "fms5_wt2_nll_sev": round(float(np.mean([r["FMS_5_CausalPerplexity"]["wt2"]["nll_severed_poe"] for r in per_seed])), 6),
        "fms5_wt2_nll_mkn5": round(float(np.mean([r["FMS_5_CausalPerplexity"]["wt2"]["nll_mkn5"] for r in per_seed])), 6),
        "fms5_wt2_ppl_live": round(float(np.mean([r["FMS_5_CausalPerplexity"]["wt2"]["ppl_live_poe"] for r in per_seed])), 4),
        "fms5_wt2_ppl_sev": round(float(np.mean([r["FMS_5_CausalPerplexity"]["wt2"]["ppl_severed_poe"] for r in per_seed])), 4),
        "fms5_wt2_ppl_mkn5": round(float(np.mean([r["FMS_5_CausalPerplexity"]["wt2"]["ppl_mkn5"] for r in per_seed])), 4),
        "fms5_wt2_gain_mkn5": round(float(np.mean([r["FMS_5_CausalPerplexity"]["wt2"]["gain_vs_mkn5"] for r in per_seed])), 6),
        "fms5_wt2_gain_sev": round(float(np.mean([r["FMS_5_CausalPerplexity"]["wt2"]["gain_vs_severed"] for r in per_seed])), 6),
        "fms5_wt2_max_norm_err": float(max(r["invariants"]["fms5_wt2_norm_err"] for r in per_seed)),
        "fms5_wt2_max_causal_diff": float(max(r["invariants"]["fms5_wt2_causal_diff"] for r in per_seed)),
        "fms5_ptb_nll_live": round(float(np.mean([r["FMS_5_CausalPerplexity"]["ptb"]["nll_live_poe"] for r in per_seed])), 6),
        "fms5_ptb_nll_sev": round(float(np.mean([r["FMS_5_CausalPerplexity"]["ptb"]["nll_severed_poe"] for r in per_seed])), 6),
        "fms5_ptb_nll_mkn5": round(float(np.mean([r["FMS_5_CausalPerplexity"]["ptb"]["nll_mkn5"] for r in per_seed])), 6),
        "fms5_ptb_ppl_live": round(float(np.mean([r["FMS_5_CausalPerplexity"]["ptb"]["ppl_live_poe"] for r in per_seed])), 4),
        "fms5_ptb_ppl_sev": round(float(np.mean([r["FMS_5_CausalPerplexity"]["ptb"]["ppl_severed_poe"] for r in per_seed])), 4),
        "fms5_ptb_ppl_mkn5": round(float(np.mean([r["FMS_5_CausalPerplexity"]["ptb"]["ppl_mkn5"] for r in per_seed])), 4),
        "fms5_ptb_gain_mkn5": round(float(np.mean([r["FMS_5_CausalPerplexity"]["ptb"]["gain_vs_mkn5"] for r in per_seed])), 6),
        "fms5_ptb_gain_sev": round(float(np.mean([r["FMS_5_CausalPerplexity"]["ptb"]["gain_vs_severed"] for r in per_seed])), 6),
        "fms5_ptb_max_norm_err": float(max(r["invariants"]["fms5_ptb_norm_err"] for r in per_seed)),
        "fms5_ptb_max_causal_diff": float(max(r["invariants"]["fms5_ptb_causal_diff"] for r in per_seed)),
        "fms6_10k_t_lit_mean": round(float(np.mean([r["FMS_6_10KAndStrides"]["scale_10k"]["mean_t_stop_lit_only"] for r in per_seed])), 4),
        "fms6_10k_t_all_mean": round(float(np.mean([r["FMS_6_10KAndStrides"]["scale_10k"]["mean_t_stop_all_osc"] for r in per_seed])), 4),
        "fms6_10k_ticks_saved_mean": round(float(np.mean([r["FMS_6_10KAndStrides"]["scale_10k"]["ticks_saved"] for r in per_seed])), 4),
        "fms6_10k_speedup_mean": round(float(np.mean([r["FMS_6_10KAndStrides"]["scale_10k"]["speedup_ratio"] for r in per_seed])), 4),
        "fms6_10k_recall_lit_mean": round(float(np.mean([r["invariants"]["fms6_10k_1lit_recall_lit_only"] for r in per_seed])), 6),
        "fms6_d11_per_tmid_mean": round(float(np.mean([r["FMS_6_10KAndStrides"]["d11_stride"]["per_sector_stride"]["acc_tmid"] for r in per_seed])), 6),
        "fms6_d11_glob_tmid_mean": round(float(np.mean([r["FMS_6_10KAndStrides"]["d11_stride"]["global_stride_d437_bug"]["acc_tmid"] for r in per_seed])), 6),
        "fms6_d11_per_mono_count": int(sum(1 for r in per_seed if r["invariants"]["fms6_d11_per_sector_monotonic"])),
        "fms6_d12_byte_exact_all": bool(all(r["invariants"]["fms6_d12_goc_tap_byte_exact"] for r in per_seed)),
        "fms6_d12_live_adj_mean": round(float(np.mean([r["FMS_1_2_LiveMindSpeech"]["d12_goc_live_adj_cos"] for r in per_seed])), 6),
        "fms6_d12_shuf_adj_mean": round(float(np.mean([r["FMS_1_2_LiveMindSpeech"]["d12_goc_shuf_adj_cos"] for r in per_seed])), 6),
    }

    # Evaluate every non-tautological sanity gate from SANITY_GATE_SPECS
    body_uc = per_seed[0].get("body_unit_invariants") or verify_all_stage_s7_body_invariants()
    gate_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(disj["bare_assert_files"]), len(disj["bare_assert_files"]) == 0),
        "zero_argmax_or_sort_in_d438_body": (len(disj["d438_body_argmax_hits"]), len(disj["d438_body_argmax_hits"]) == 0),
        "pure_physics_ast_clean_all_executed_files": (bool(disj["pure_physics_ast_audit"]["clean"]), bool(disj["pure_physics_ast_audit"]["clean"])),
        "live_zero_scipy_ml_autograd_pickle": (bool(disj["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"]), bool(disj["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"])),
        "seed_disjointness_clean": (bool(disj["clean"]), bool(disj["clean"])),
        "py_vs_pyo_bit_exact": (bool(parity["identical"] and parity["pooled_vs_parity_exact"]), bool(parity["identical"] and parity["pooled_vs_parity_exact"])),
        "dp_wilcoxon_unit_check_verified": (bool(wilc_uc["verified"]), bool(wilc_uc["verified"])),
        "stage_s7_body_unit_invariants_passed": (bool(body_uc["passed"]), bool(body_uc["passed"])),
        "fms1_verbatim_6gram_train_exact_zero": (max(r["invariants"]["fms1_verbatim_6gram_train"] for r in per_seed), max(r["invariants"]["fms1_verbatim_6gram_train"] for r in per_seed) == 0.0),
        "fms1_verbatim_6gram_source_exact_zero": (max(r["invariants"]["fms1_verbatim_6gram_source"] for r in per_seed), max(r["invariants"]["fms1_verbatim_6gram_source"] for r in per_seed) == 0.0),
        "fms1_rep4_rate_exact_zero": (max(r["invariants"]["fms1_rep4_rate"] for r in per_seed), max(r["invariants"]["fms1_rep4_rate"] for r in per_seed) == 0.0),
        "fms1_clean_clause_rate_exact_one": (min(r["invariants"]["fms1_clean_clause_rate"] for r in per_seed), min(r["invariants"]["fms1_clean_clause_rate"] for r in per_seed) == 1.0),
        "fms1_archive_outer_drift_exact_zero": (agg["fms1_max_outer_drift"], agg["fms1_max_outer_drift"] == 0.0),
        "fms1_archive_cold_index_pr_gt": (min(r["invariants"]["fms1_archive_cold_pr"] for r in per_seed), min(r["invariants"]["fms1_archive_cold_pr"] for r in per_seed) > 15.0),
        "fms1_archive_page_top2_hit_ge": (agg["fms1_archive_page_top2_hit_mean"], agg["fms1_archive_page_top2_hit_mean"] >= 0.90),
        "fms3_nonabelian_commutator_gt": (min(r["invariants"]["fms3_nonabelian_comm_fro"] for r in per_seed), min(r["invariants"]["fms3_nonabelian_comm_fro"] for r in per_seed) > 3.0),
        "fms3_abelian_commutator_lt": (max(r["invariants"]["fms3_abelian_comm_fro"] for r in per_seed), max(r["invariants"]["fms3_abelian_comm_fro"] for r in per_seed) < 1e-11),
        "fms3_outer_filler_drift_exact_zero": (max(r["invariants"]["fms3_outer_filler_drift"] for r in per_seed), max(r["invariants"]["fms3_outer_filler_drift"] for r in per_seed) == 0.0),
        "fms3_noether_norm_err_lt": (max(r["invariants"]["fms3_noether_norm_err"] for r in per_seed), max(r["invariants"]["fms3_noether_norm_err"] for r in per_seed) < 1e-12),
        "fms4_r3_mid_paragraph_body_diff_exact_zero": (agg["fms4_max_r3_body_diff"], agg["fms4_max_r3_body_diff"] == 0.0),
        "fms4_r3_mid_paragraph_procrustes_lt": (agg["fms4_max_r3_procrustes"], agg["fms4_max_r3_procrustes"] < 1e-12),
        "fms4_r3_mid_paragraph_exact_strings_all": (agg["fms4_r3_exact_strings_all"], agg["fms4_r3_exact_strings_all"]),
        "fms5_wt2_prob_norm_err_lt": (agg["fms5_wt2_max_norm_err"], agg["fms5_wt2_max_norm_err"] < 1e-9),
        "fms5_ptb_prob_norm_err_lt": (agg["fms5_ptb_max_norm_err"], agg["fms5_ptb_max_norm_err"] < 1e-9),
        "fms5_wt2_causal_prefix_invariance_exact_zero": (agg["fms5_wt2_max_causal_diff"], agg["fms5_wt2_max_causal_diff"] == 0.0),
        "fms5_ptb_causal_prefix_invariance_exact_zero": (agg["fms5_ptb_max_causal_diff"], agg["fms5_ptb_max_causal_diff"] == 0.0),
        "fms6_10k_lit_only_1lit_recall_ge": (agg["fms6_10k_recall_lit_mean"], agg["fms6_10k_recall_lit_mean"] >= 0.99),
        "fms6_d11_per_sector_monotonic_all_seeds": (agg["fms6_d11_per_mono_count"] == n_s, agg["fms6_d11_per_mono_count"] == n_s),
        "fms6_d12_goc_tap_byte_exact_all_seeds": (agg["fms6_d12_byte_exact_all"], agg["fms6_d12_byte_exact_all"]),
    }

    sanity_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in SANITY_GATE_SPECS:
        obs, ok = gate_obs[gname]
        sanity_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    n_prim_pass = sum(1 for r in primary_out.values() if r["passed"])
    n_sec_conf = sum(1 for r in secondary_out.values() if r["bh"]["confirmed_directional"]) if is_fresh else sum(
        1 for r in secondary_out.values() if r["summary"]["direction_matched"] and r["summary"]["wins"] == n_s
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
        "study_id": "d438_fluent_mind_driven_speech",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d438_config": dataclasses.asdict(D438Config()),
        "voice_config": dataclasses.asdict(VoiceConfig()),
        "body_config": dataclasses.asdict(S7BodyConfig()),
        "provenance": {
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "foldcore_archive_version": str(FOLDCORE_ARCHIVE_VERSION),
            "wt2_test_parsed_at_load": bool(wt2_prov["test_parsed_at_load"]),
            "ptb_test_parsed_at_load": bool(ptb_prov["test_parsed_at_load"]),
            "n_unsupervised_predicates": int(wt2_atlas.n_unsupervised_predicates),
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
    parser = argparse.ArgumentParser(description="Run Stage S7 (d438) Fluent Mind-Driven Speech Study.")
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

    # Write results_dev.json BEFORE seed_disjointness audit in dev so disjointness checks results_dev.json too!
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
        # Re-run disjointness audit now that results_dev.json exists (verifies 0 fresh seeds inside results_dev.json!)
        disj2 = run_disjointness_audit()
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj2, indent=2) + "\n", encoding="utf-8")
        results_doc["sanity_gates"]["seed_disjointness_clean"]["observed"] = bool(disj2["clean"])
        results_doc["sanity_gates"]["seed_disjointness_clean"]["passed"] = bool(disj2["clean"])
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        generate_all_reports(dev_out, art_dir / "REPORT_DEV.md", art_dir / "SPEECH_GALLERY_DEV.md")
    else:
        res_out = _PKG_DIR / "results_d438.json"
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
