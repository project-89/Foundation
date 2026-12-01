"""
Stage S0B + Stage S1 (`d432_stage_s0b_s1_symmetric_metric_commit_slots`) Runner,
Pre-Fresh Cryptographic Locker, Permanent 5-Probe Baseline Ledger Exporter, Isolated `Probe E`
Verifier, and Determinism Auditor (`run_d432.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy — ZERO `scipy`, ZERO `pickle`,
ZERO bare `assert`s, single-threaded BLAS/OpenMP, max `<= 4` worker processes!).

Modes:
  1. `--mode dev` (or `--dev`): Run dev seeds `43201..43204` -> `artifacts/results_dev.json`,
     `artifacts/seed_disjointness.json`, `artifacts/py_pyo_parity_dev.json`, and
     `artifacts/probe_e_isolated_dev.json`. Strictly NEVER parses `wikitext-test.arrow`!
  2. `--write-lock`: Cryptographically lock ALL 7 `d432` `.py` files + ALL 6 read-only external
     `.py` modules + `d431` baseline reference + ALL 9 frozen external dataset files + ALL 4 dev
     artifacts into `PREREG_LOCK.json` strictly BEFORE any fresh seed runs!
  3. `--mode fresh` (default): Verify 100% of `PREREG_LOCK.json` SHA-256 digests, seed disjointness,
     zero bare `ast.Assert`s, zero explicit/disguised `argmax` in `d432_body.py`, expanded AST +
     full-suite live `sys.modules` + `sys.setprofile` purity, CPU cap (`<= 4` workers), execute all
     `20` fresh disjoint seeds (`43211..43230`), verify isolated subprocess `Probe E` empty language
     cache (`_FROZEN_EAR_MOUTH_CACHE == {}`), verify bit-exact `python3 == python3 -O` parity on
     fresh seed `43211`, evaluate exact `2^20` DP Wilcoxon inside Holm (`m = 6`) and Directional
     BH-FDR (`q = 0.05`), check ALL 20 non-tautological sanity gates, and export `results_d432.json`,
     `audit_extract.json`, `stage_s1_baseline_ledger.json`, and `REPORT.md`.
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
_D431_LEDGER_PATH = _PKG_DIR.parent / "d431_stage_s0_coherence_capital_body" / "stage_s0_baseline_ledger.json"
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402

from check_seed_disjointness import run_disjointness_audit  # noqa: E402
from d432_body import S1BodyConfig, verify_all_stage_s1_body_invariants  # noqa: E402
from d432_data import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FROZEN_DATASET_FILES,
    _require,
    file_sha256,
    load_wikitext2_fullvocab_dataset,
    verify_all_frozen_dataset_digests,
)
from d432_probes import (  # noqa: E402
    D432Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d432_data.py",
    "d432_body.py",
    "d432_probes.py",
    "check_seed_disjointness.py",
    "run_d432.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
    "artifacts/probe_e_isolated_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d432.json",
    "audit_extract.json",
    "stage_s1_baseline_ledger.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
    "artifacts/probe_e_isolated_fresh.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "runtime_metrics",
    "elapsed_s",
    "ear_atlas_build_s",
    "s1_sym_median_insert_ms",
    "s1_sym_p99_insert_ms",
    "context_harvest_ms",
    "s11_median_insert_ms",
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
    return evaluate_single_seed(int(seed), D432Config(), run_unit_checks=bool(run_uc))


def verify_probe_e_isolated_subprocess(
    seed: int,
    *,
    expected_top1: float,
    out_path: Path,
) -> dict[str, Any]:
    """
    Verify `Probe E` (`eval_s16_probe_e_detached_only`) in a completely isolated fresh subprocess
    confirming `d432_data._FROZEN_EAR_MOUTH_CACHE == {}` (ZERO WikiText-2 data loaded!) AND
    exact bit-level match against the pooled seed output!
    """
    code = "\n".join([
        "import json, sys",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "import d432_data",
        "from d432_probes import D432Config, eval_s16_probe_e_detached_only",
        f"res = eval_s16_probe_e_detached_only({int(seed)}, D432Config())",
        "print(json.dumps({",
        "  'cache_empty': len(d432_data._FROZEN_EAR_MOUTH_CACHE) == 0,",
        "  'top1': res['arms']['s1_detached_body']['top1'],",
        "  'noinh_top1': res['arms']['no_lat_inh_detached']['top1'],",
        "  'r3_diff': res['r3_detached_max_abs_diff'],",
        "  'r3_tamper_rejected': res['r3_1bit_tamper_rejected'],",
        "  'recall_retries': res['body_audit_detached']['recall_retries'],",
        "  'pct_single_lit': res['body_audit_detached']['pct_single_lit_races'],",
        "}))",
    ])
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True)
    iso = json.loads(proc.stdout)
    exact_match = abs(float(iso["top1"]) - float(expected_top1)) <= 1e-12
    passed = bool(
        iso["cache_empty"]
        and exact_match
        and float(iso["r3_diff"]) == 0.0
        and bool(iso["r3_tamper_rejected"])
        and int(iso["recall_retries"]) == 0
    )
    report = {
        "seed": int(seed),
        "timestamp_utc": _utc_now_iso(),
        "expected_pooled_top1": float(expected_top1),
        "exact_match_pooled": exact_match,
        "passed": passed,
        **iso,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    _require(passed, f"Isolated Probe E verification failed on seed {seed}: {report}")
    return report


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

        sp_map: dict[str, float] = {}
        sdir_map: dict[str, bool] = {}
        for sname, srung, sdir in SECONDARY_CONTRASTS:
            vals = [float(r["secondary_contrasts"][sname]) for r in per_seed]
            st = summarize_paired_diffs(vals, expected_direction=sdir)
            st["rung"] = srung
            st["primary_p_method"] = "wilcoxon"
            p_use = float(st["exact_wilcoxon_p_exact"])
            st["primary_p_exact"] = p_use
            secondary_summary[sname] = st
            sp_map[sname] = p_use
            sdir_map[sname] = bool(st["direction_matched"])

        bh = benjamini_hochberg_directional(sp_map, sdir_map, q=0.05)
        for sname, b_info in bh.items():
            secondary_summary[sname]["bh"] = b_info
    return primary_summary, secondary_summary


def write_prereg_lock() -> dict[str, Any]:
    """
    Cryptographically lock ALL 7 `d432` scripts + ALL 6 read-only external `.py` modules +
    `d431` Stage S0 baseline ledger + ALL 9 frozen dataset files + ALL 4 dev artifacts into
    `PREREG_LOCK.json` strictly BEFORE any fresh seed runs!
    """
    fresh_present = _scan_existing_fresh_files()
    _require(len(fresh_present) == 0, f"Refusing to lock: fresh files already exist: {fresh_present}")
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), f"PREREG_LOCK.json already exists at {lock_path}")

    dp_chk = dp_wilcoxon_unit_check()
    body_chk = verify_all_stage_s1_body_invariants()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & purity audit failed before locking: {disjoint}")

    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

    frozen_dataset_hashes = verify_all_frozen_dataset_digests()
    wt_prov = load_wikitext2_fullvocab_dataset(min_count=D432Config().wt2_min_count, include_test=False)["provenance"]
    _require(wt_prov["test_parsed_at_load"] is False, "WT2 test was parsed at lock!")

    code_hashes: dict[str, str] = {}
    for rel in LOCKED_CODE_FILES:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required d432 file for PREREG_LOCK: {rel}")
        code_hashes[rel] = file_sha256(p)

    ext_code_hashes: dict[str, dict[str, str]] = {}
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        _require(ext_path.is_file(), f"Missing read-only external module for PREREG_LOCK: {ext_path}")
        ext_code_hashes[label] = _portable_path_entry(ext_path)
    _require(_D431_LEDGER_PATH.is_file(), f"Missing d431 baseline reference: {_D431_LEDGER_PATH}")
    ext_code_hashes["d431_stage_s0_baseline_ledger.json"] = _portable_path_entry(_D431_LEDGER_PATH)

    dataset_lock_entries: dict[str, dict[str, str]] = {}
    for label, ds_path in sorted(FROZEN_DATASET_FILES.items()):
        dataset_lock_entries[label] = {"path": str(ds_path), "sha256": frozen_dataset_hashes[label]}

    dev_hashes: dict[str, str] = {}
    for rel in LOCKED_DEV_ARTIFACTS:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required dev artifact for PREREG_LOCK: {rel}")
        dev_hashes[rel] = file_sha256(p)

    lock_obj: dict[str, Any] = {
        "study_id": "d432_stage_s0b_s1_symmetric_metric_commit_slots",
        "schema_version": "d432_stage_s0b_s1_prereg_v1",
        "locked_at_utc": _utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "fresh_files_present_at_lock": fresh_present,
        "test_parsed_at_load": False,
        "wt2_test_sequential_look_count": 6,
        "libraries": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy_imported": False,
            "platform": platform.platform(),
        },
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "n_fresh_seeds": len(FRESH_SEEDS),
        "dp_wilcoxon_unit_check": dp_chk,
        "body_unit_invariants_check": body_chk,
        "wikitext2_prelock_provenance": wt_prov,
        "hyperparams": {
            "d432_cfg": dataclasses.asdict(D432Config()),
            "body_cfg_default": dataclasses.asdict(S1BodyConfig()),
        },
        "primary_family_holm_m6": {
            "alpha": 0.05,
            "all_6_rungs_test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_to_holm_m6",
            "contrasts": [
                {"name": c[0], "rung": c[1], "direction": c[2], "p_method": c[3]}
                for c in PRIMARY_CONTRASTS
            ],
        },
        "secondary_family_directional_bh_m12": {
            "q": 0.05,
            "directional_rule": "confirmed_directional := (bh_q <= 0.05) AND direction_matched; wrong-direction significant hits flagged separately as SIGNIFICANT_REVERSAL",
            "contrasts": [
                {"name": c[0], "rung": c[1], "direction": c[2]}
                for c in SECONDARY_CONTRASTS
            ],
        },
        "implementation_sanity_gates": {
            "classification_note": "20 algebraically non-tautological physical-law, zero-bypass, LEDGER-closure, and hygiene checks (NOT empirical hypothesis validation!)",
            "zero_bare_asserts_all_executed_files": 0,
            "zero_argmax_in_d432_body": 0,
            "pure_physics_ast_clean_all_executed_files": True,
            "live_zero_scipy_ml_autograd_pickle": True,
            "py_vs_pyo_bit_exact": True,
            "zero_recall_retries_all_s1_bodies": 0,
            "decoupled_gap_max_residual_power_lt": 0.05,
            "probe_a_non_bypass_k_mutation_min_diff_gt": 0.05,
            "probe_a_live_c0_not_equal_direct_oracle_gt": 0.005,
            "probe_a_sym_self_alignment_cos_kv_gt": 0.99,
            "probe_a_cross_seed_oov_overlap_exact_zero": 0.0,
            "probe_a_anchor_drift_exact_zero": 0.0,
            "sym_metric_w_inv_sqrt_identity_err_lt": 1e-11,
            "probe_b_outer_slot_filler_drift_exact_zero": 0.0,
            "probe_b_initial_encoding_zero_lit_exact_zero": 0.0,
            "probe_b_s0b_lag128_fast_bank_full_pct_ge": 95.0,
            "r3_byte_kill_restart_max_diff_exact_zero": 0.0,
            "r3_1bit_tamper_rejected_all_seeds": True,
            "probe_d_max_prob_norm_err_every_batch_lt": 1e-9,
            "probe_c_abelian_max_commutator_lt": 1e-12,
            "probe_e_isolated_subprocess_empty_lang_cache": True,
        },
        "locked_code_sha256": code_hashes,
        "locked_external_code_sha256": ext_code_hashes,
        "locked_frozen_datasets_sha256": dataset_lock_entries,
        "locked_dev_artifacts_sha256": dev_hashes,
    }
    lock_path.write_text(json.dumps(lock_obj, indent=2) + "\n", encoding="utf-8")
    return lock_obj


def verify_prereg_lock() -> dict[str, Any]:
    """Re-verify 100% of locked d432 files, external modules, d431 reference, frozen datasets, and dev artifacts."""
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(lock_path.is_file(), f"PREREG_LOCK.json missing at {lock_path}")
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    _require(
        lock.get("fresh_files_present_at_lock") == [],
        f"PREREG_LOCK recorded pre-existing fresh files: {lock.get('fresh_files_present_at_lock')}",
    )
    _require(lock.get("test_parsed_at_load") is False, "PREREG_LOCK did not record test_parsed_at_load == False!")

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
        "n_d432_code_files": len(lock.get("locked_code_sha256", {})),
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
    script = str(_PKG_DIR / "run_d432.py")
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
        "python_executable": sys.executable,
        "sha256_python": sha_py,
        "sha256_python_O": sha_pyo,
        "identical": identical,
        "pooled_vs_parity_exact": pooled_match,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    _require(identical, f"Bit-exact python3 vs python3 -O parity FAILED on seed {seed}: {sha_py} vs {sha_pyo}")
    if pooled_match is not None:
        _require(pooled_match, f"Pooled worker vs single-seed parity FAILED on seed {seed}!")
    return report


def _aggregate_all_rungs(per_seed: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Any]]:
    """Aggregate confirmatory summaries AND build the permanent `Probes A-E` Stage S0B/S1 baseline ledger."""
    # --- S1-1 (`Probe A` Live C0 Zero-Bypass) ---
    s11_all_oovs = [w for r in per_seed for w in r["S1_1_ProbeA"]["chosen_words"]]
    s11_unique_oovs = len(set(s11_all_oovs))
    s11_overlap_pct = round(100.0 * float(len(s11_all_oovs) - s11_unique_oovs) / float(max(len(s11_all_oovs), 1)), 6)
    s11_arms_agg: dict[str, Any] = {}
    for arm in ("s1_sym_metric_live_c0", "s0_asym_cc_live_c0", "s1_unwhitened_live_c0"):
        s11_arms_agg[arm] = {
            "full38494_mouth_mrr_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["full38494_mouth"]["mrr"] for r in per_seed])), 6),
            "full38494_mouth_top1_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["full38494_mouth"]["top1"] for r in per_seed])), 6),
            "full38494_mouth_top5_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["full38494_mouth"]["top5"] for r in per_seed])), 6),
            "oov64_top1_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["oov64"]["top1"] for r in per_seed])), 6),
            "oov64_mrr_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["oov64"]["mrr"] for r in per_seed])), 6),
            "strict_vs_anchors_top1_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["strict_vs_anchors"]["top1"] for r in per_seed])), 6),
            "strict_vs_anchors_mrr_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["strict_vs_anchors"]["mrr"] for r in per_seed])), 6),
            "mean_cos_K_V_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["mean_cos_K_V"] for r in per_seed])), 6),
            "bank_pr_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["bank_pr"] for r in per_seed])), 4),
            "n_active_regs_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"][arm]["n_active_regs"] for r in per_seed])), 2),
        }
    s11_arms_agg["sym_mahal_direct_oracle_ref"] = {
        "full38494_mrr_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"]["sym_mahal_direct_oracle_ref"]["full38494_mrr"] for r in per_seed])), 6),
        "oov64_top1_mean": round(float(np.mean([r["S1_1_ProbeA"]["arms"]["sym_mahal_direct_oracle_ref"]["oov64_top1"] for r in per_seed])), 6),
    }
    s11_summary = {
        "vocab_size_frozen": int(per_seed[0]["S1_1_ProbeA"]["vocab_size_frozen"]),
        "full_retrieval_pool_size": int(per_seed[0]["S1_1_ProbeA"]["full_retrieval_pool_size"]),
        "total_oov_draws": int(len(s11_all_oovs)),
        "unique_oovs": int(s11_unique_oovs),
        "cross_seed_oov_overlap_pct": float(s11_overlap_pct),
        "total_eval_queries": int(sum(r["S1_1_ProbeA"]["n_eval_queries"] for r in per_seed)),
        "min_k_mutation_mrr_diff": round(float(min(r["S1_1_ProbeA"]["invariants"]["non_bypass_k_mutation_mrr_diff"] for r in per_seed)), 6),
        "mean_k_mutation_mrr_diff": round(float(np.mean([r["S1_1_ProbeA"]["invariants"]["non_bypass_k_mutation_mrr_diff"] for r in per_seed])), 6),
        "min_live_vs_oracle_abs_diff": round(float(min(r["S1_1_ProbeA"]["invariants"]["live_c0_vs_direct_oracle_abs_diff"] for r in per_seed)), 6),
        "median_insert_ms_median": round(float(np.median([r["S1_1_ProbeA"]["runtime_metrics"]["s1_sym_median_insert_ms"] for r in per_seed])), 4),
        "anchor_drift_max": float(max(r["S1_1_ProbeA"]["invariants"]["anchor_drift_exact"] for r in per_seed)),
        "r3_oov_kill_restart_max_diff": float(max(r["S1_1_ProbeA"]["invariants"]["r3_oov_kill_restart_diff"] for r in per_seed)),
        "arms": s11_arms_agg,
    }

    # --- S1-2 (Tight-Budget M = 64 Hub-Hoarding Stress) ---
    s12_arms_agg: dict[str, Any] = {}
    for arm in ("s1_sym_metric", "s0_asym_cc", "s1_unwhitened_nocc"):
        s12_arms_agg[arm] = {
            "all_top1_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["all"]["top1"] for r in per_seed])), 6),
            "all_top1_sd": round(float(np.std([r["S1_2_TightM64"]["arms"][arm]["all"]["top1"] for r in per_seed], ddof=1)), 6) if len(per_seed) > 1 else 0.0,
            "hub_top1_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["hub_subset"]["top1"] for r in per_seed])), 6),
            "rare_top1_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["rare_subset"]["top1"] for r in per_seed])), 6),
            "all_cos_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["all"]["mean_cos"] for r in per_seed])), 6),
            "mean_cos_k_t_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["mean_cos_k_t"] for r in per_seed])), 6),
            "bank_pr_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["bank_pr"] for r in per_seed])), 4),
            "n_in_use_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["n_in_use"] for r in per_seed])), 2),
            "hub_recruits_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["hub_recruits"] for r in per_seed])), 2),
            "rare_recruits_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["rare_recruits"] for r in per_seed])), 2),
            "rare_starved_mean": round(float(np.mean([r["S1_2_TightM64"]["arms"][arm]["rare_starved_bank_full"] for r in per_seed])), 2),
        }
    s12_summary = {
        "n_hub_concepts": int(per_seed[0]["S1_2_TightM64"]["n_hub_concepts"]),
        "n_rare_concepts": int(per_seed[0]["S1_2_TightM64"]["n_rare_concepts"]),
        "n_registers_tight": int(per_seed[0]["S1_2_TightM64"]["n_registers_tight"]),
        "stream_length": int(per_seed[0]["S1_2_TightM64"]["stream_length"]),
        "arms": s12_arms_agg,
    }

    # --- S1-3 (`Probe B` Saturated Lag-16/64/128 Working-Memory Wall) ---
    s13_per_lag: dict[str, Any] = {}
    for lag_k in per_seed[0]["S1_3_ProbeB"]["per_lag"].keys():
        row_agg: dict[str, Any] = {
            "lag": int(per_seed[0]["S1_3_ProbeB"]["per_lag"][lag_k]["lag"]),
            "total_trials": int(sum(r["S1_3_ProbeB"]["per_lag"][lag_k]["n_trials"] for r in per_seed)),
        }
        for arm in ("s1_factored_iouter_qin", "s0b_no_commit_slots", "s1_unfactored_coupled_m24", "query_cond_decaying_hebbian", "query_cond_bigram_cache"):
            arm_d: dict[str, Any] = {
                "top1_mean": round(float(np.mean([r["S1_3_ProbeB"]["per_lag"][lag_k][arm]["top1"] for r in per_seed])), 6),
                "mrr_mean": round(float(np.mean([r["S1_3_ProbeB"]["per_lag"][lag_k][arm]["mrr"] for r in per_seed])), 6),
            }
            if arm == "s1_factored_iouter_qin":
                arm_d["pct_fast_bank_full_mean"] = round(float(np.mean([r["S1_3_ProbeB"]["per_lag"][lag_k][arm]["pct_fast_bank_full"] for r in per_seed])), 2)
                arm_d["pct_query_lit_outer_only_mean"] = round(float(np.mean([r["S1_3_ProbeB"]["per_lag"][lag_k][arm]["pct_query_lit_outer_only"] for r in per_seed])), 2)
                arm_d["recent_qin_mean_cos_mean"] = round(float(np.mean([r["S1_3_ProbeB"]["per_lag"][lag_k][arm]["recent_qin_mean_cos"] for r in per_seed])), 4)
                arm_d["recent_qin_lit_fast_pct_mean"] = round(float(np.mean([r["S1_3_ProbeB"]["per_lag"][lag_k][arm]["recent_qin_lit_fast_pct"] for r in per_seed])), 2)
            elif arm in ("s0b_no_commit_slots", "s1_unfactored_coupled_m24"):
                arm_d["pct_bank_full_mean"] = round(float(np.mean([r["S1_3_ProbeB"]["per_lag"][lag_k][arm]["pct_bank_full"] for r in per_seed])), 2)
            row_agg[arm] = arm_d
        s13_per_lag[lag_k] = row_agg
    s13_summary = {
        "m_fast": int(per_seed[0]["S1_3_ProbeB"]["m_fast"]),
        "m_outer": int(per_seed[0]["S1_3_ProbeB"]["m_outer"]),
        "outer_slot_filler_drift_max_all_seeds": float(max(r["S1_3_ProbeB"]["invariants"]["outer_slot_filler_drift_max"] for r in per_seed)),
        "initial_encoding_zero_lit_rate_max": float(max(r["S1_3_ProbeB"]["invariants"]["initial_encoding_zero_lit_rate"] for r in per_seed)),
        "per_lag": s13_per_lag,
    }

    # --- S1-4 (`Probe C` Zero-Oracle Directed AB != BA & Nested Center-Embedding Ledger) ---
    s14_per_depth: dict[str, Any] = {}
    for dep_k in per_seed[0]["S1_4_ProbeC"]["per_depth"].keys():
        row_d: dict[str, Any] = {
            "depth": int(per_seed[0]["S1_4_ProbeC"]["per_depth"][dep_k]["depth"]),
            "total_minimal_pairs": int(sum(r["S1_4_ProbeC"]["per_depth"][dep_k]["n_minimal_pairs"] for r in per_seed)),
        }
        for arm in ("s1_directed_body", "s1_symmetric_bag_body", "commuting_abelian"):
            entry: dict[str, Any] = {
                "minimal_pair_joint_acc_mean": round(float(np.mean([r["S1_4_ProbeC"]["per_depth"][dep_k][arm]["minimal_pair_joint_acc"] for r in per_seed])), 6),
                "single_query_role_acc_mean": round(float(np.mean([r["S1_4_ProbeC"]["per_depth"][dep_k][arm]["single_query_role_acc"] for r in per_seed])), 6),
            }
            if arm == "s1_directed_body":
                emb_vals = [r["S1_4_ProbeC"]["per_depth"][dep_k][arm]["embedded_clause_lv1_joint_acc"] for r in per_seed]
                entry["embedded_clause_lv1_joint_acc_mean"] = (
                    round(float(np.mean([float(v) for v in emb_vals])), 6) if emb_vals[0] is not None else None
                )
            row_d[arm] = entry
        s14_per_depth[dep_k] = row_d
    s14_summary = {
        "zero_oracle_index_splits": True,
        "abelian_max_commutator_max": float(max(r["S1_4_ProbeC"]["abelian_max_commutator_fro"] for r in per_seed)),
        "per_depth": s14_per_depth,
    }

    # --- S1-5 (`Probe D` De-Bundled Real WT-2 20 Disjoint Chunks) ---
    s15_arms_agg: dict[str, Any] = {}
    strata_keys = list(per_seed[0]["S1_5_ProbeD"]["arms"]["mkn3_unigram_cache"].keys())
    for arm in per_seed[0]["S1_5_ProbeD"]["arms"].keys():
        s15_arms_agg[arm] = {}
        for st_nm in strata_keys:
            ns = np.array([float(r["S1_5_ProbeD"]["arms"][arm][st_nm]["n"]) for r in per_seed], dtype=np.float64)
            tot_n = max(float(np.sum(ns)), 1.0)
            tw_nll = float(np.sum([ns[i] * float(per_seed[i]["S1_5_ProbeD"]["arms"][arm][st_nm]["nll"]) for i in range(len(per_seed))]) / tot_n)
            tw_t1 = float(np.sum([ns[i] * float(per_seed[i]["S1_5_ProbeD"]["arms"][arm][st_nm]["top1"]) for i in range(len(per_seed))]) / tot_n)
            tw_t5 = float(np.sum([ns[i] * float(per_seed[i]["S1_5_ProbeD"]["arms"][arm][st_nm]["top5"]) for i in range(len(per_seed))]) / tot_n)
            tw_mrr = float(np.sum([ns[i] * float(per_seed[i]["S1_5_ProbeD"]["arms"][arm][st_nm]["mrr"]) for i in range(len(per_seed))]) / tot_n)
            s15_arms_agg[arm][st_nm] = {
                "total_positions": int(round(tot_n)),
                "tw_nll": round(tw_nll, 6),
                "tw_ppl": round(math.exp(tw_nll), 3),
                "chunk_mean_nll": round(float(np.mean([r["S1_5_ProbeD"]["arms"][arm][st_nm]["nll"] for r in per_seed])), 6),
                "tw_top1": round(tw_t1, 6),
                "tw_top5": round(tw_t5, 6),
                "tw_mrr": round(tw_mrr, 6),
            }
    s15_summary = {
        "n_chunks": int(len(per_seed)),
        "total_eval_positions": int(sum(r["S1_5_ProbeD"]["n_eval_positions"] for r in per_seed)),
        "wt2_test_sequential_look_count": 6,
        "max_prob_norm_err": float(max(r["S1_5_ProbeD"]["invariants"]["max_prob_norm_err"] for r in per_seed)),
        "s1_mean_episode_hit_rate": round(float(np.mean([r["S1_5_ProbeD"]["live_s1_oscillator_stats"]["episode_hit_rate"] for r in per_seed])), 6),
        "s1_total_outer_hits": int(sum(r["S1_5_ProbeD"]["live_s1_oscillator_stats"]["n_episode_lit_outer_hits"] for r in per_seed)),
        "s1_total_fast_hits": int(sum(r["S1_5_ProbeD"]["live_s1_oscillator_stats"]["n_episode_lit_fast_hits"] for r in per_seed)),
        "s1_total_writes_outer": int(sum(r["S1_5_ProbeD"]["live_s1_oscillator_stats"]["n_episode_writes_outer"] for r in per_seed)),
        "s1_total_writes_fast": int(sum(r["S1_5_ProbeD"]["live_s1_oscillator_stats"]["n_episode_writes_fast"] for r in per_seed)),
        "s0_mean_episode_hit_rate": round(float(np.mean([r["S1_5_ProbeD"]["live_s0_oscillator_stats"]["episode_hit_rate"] for r in per_seed])), 6),
        "arms": s15_arms_agg,
    }

    # --- S1-6 (`Probe E` Detached + Core BODY `45 deg`-Noise Stress) ---
    s16_det_arms: dict[str, Any] = {}
    for arm in per_seed[0]["S1_6_ProbeE_45deg"]["detached"]["arms"].keys():
        s16_det_arms[arm] = {
            "top1_mean": round(float(np.mean([r["S1_6_ProbeE_45deg"]["detached"]["arms"][arm]["top1"] for r in per_seed])), 6),
            "mrr_mean": round(float(np.mean([r["S1_6_ProbeE_45deg"]["detached"]["arms"][arm]["mrr"] for r in per_seed])), 6),
            "mean_cos_mean": round(float(np.mean([r["S1_6_ProbeE_45deg"]["detached"]["arms"][arm]["mean_cos"] for r in per_seed])), 6),
        }
    s16_core_pairs = [tuple(p) for r in per_seed for p in r["S1_6_ProbeE_45deg"]["core_45deg"]["pair_word_ids"]]
    s16_core_arms: dict[str, Any] = {}
    for arm in per_seed[0]["S1_6_ProbeE_45deg"]["core_45deg"]["arms"].keys():
        s16_core_arms[arm] = {
            "top1_mean": round(float(np.mean([r["S1_6_ProbeE_45deg"]["core_45deg"]["arms"][arm]["top1"] for r in per_seed])), 6),
            "mrr_mean": round(float(np.mean([r["S1_6_ProbeE_45deg"]["core_45deg"]["arms"][arm]["mrr"] for r in per_seed])), 6),
            "mean_cos_mean": round(float(np.mean([r["S1_6_ProbeE_45deg"]["core_45deg"]["arms"][arm]["mean_cos"] for r in per_seed])), 6),
        }
    s16_summary = {
        "detached": {
            "n_clusters": int(per_seed[0]["S1_6_ProbeE_45deg"]["detached"]["n_clusters"]),
            "n_total_concepts": int(per_seed[0]["S1_6_ProbeE_45deg"]["detached"]["n_total_concepts"]),
            "r3_detached_max_diff": float(max(r["S1_6_ProbeE_45deg"]["detached"]["r3_detached_max_abs_diff"] for r in per_seed)),
            "mean_pct_single_lit_races": round(float(np.mean([r["S1_6_ProbeE_45deg"]["detached"]["body_audit_detached"]["pct_single_lit_races"] for r in per_seed])), 6),
            "arms": s16_det_arms,
        },
        "core_45deg": {
            "sigma_sphere": float(per_seed[0]["S1_6_ProbeE_45deg"]["core_45deg"]["sigma_sphere"]),
            "unique_pairs": int(len(set(s16_core_pairs))),
            "total_pair_draws": int(len(s16_core_pairs)),
            "mean_signed_gap_vs_oracle_top1": round(float(np.mean([r["S1_6_ProbeE_45deg"]["core_45deg"]["signed_gap_vs_oracle_top1"] for r in per_seed])), 6),
            "mean_pct_single_lit_races": round(float(np.mean([r["S1_6_ProbeE_45deg"]["core_45deg"]["body_audit_core"]["pct_single_lit_races"] for r in per_seed])), 6),
            "arms": s16_core_arms,
        },
    }

    rung_summaries = {
        "S1_1_ProbeA": s11_summary,
        "S1_2_TightM64": s12_summary,
        "S1_3_ProbeB": s13_summary,
        "S1_4_ProbeC": s14_summary,
        "S1_5_ProbeD": s15_summary,
        "S1_6_ProbeE_45deg": s16_summary,
    }

    permanent_ledger = {
        "schema_version": "unified_living_mind_5probe_ledger_v2",
        "stage": "S0B_S1_symmetric_metric_commit_slots",
        "study_id": "d432_stage_s0b_s1_symmetric_metric_commit_slots",
        "generated_at_utc": _utc_now_iso(),
        "n_seeds": int(len(per_seed)),
        "seeds": [int(r["seed"]) for r in per_seed],
        "Probe_A_LiveC0_ZeroBypass_OOV_Full38494": s11_summary,
        "Probe_B_Saturated_Lag16_64_128_CommitSlots": s13_summary,
        "Probe_C_ZeroOracle_Directed_And_Nested_RoleSwap": s14_summary,
        "Probe_D_DeBundled_LiveOsc_FullVocab38430_LM": s15_summary,
        "Probe_E_Detached_Core_And_45deg_Stress": s16_summary,
        "Stage_S0B_TightM64_HubHoarding_Stress": s12_summary,
    }
    return rung_summaries, permanent_ledger


def _evaluate_sanity_gates(
    per_seed: list[dict[str, Any]],
    rung_summaries: dict[str, Any],
    disjoint: dict[str, Any],
    parity_report: dict[str, Any],
    probe_e_iso: dict[str, Any],
) -> dict[str, Any]:
    """Evaluate all 21 algebraically non-tautological sanity & LEDGER-closure gates."""
    ast_a = disjoint["pure_physics_ast_audit"]
    live_a = disjoint["live_runtime_sys_modules"]

    total_retries = int(sum(r["invariants"]["recall_retries_total"] for r in per_seed))
    max_gap_p = float(max(r["invariants"]["decoupled_gap_max_residual_power"] for r in per_seed))
    min_k_mut = float(min(r["invariants"]["probe_a_non_bypass_k_mutation_mrr_diff"] for r in per_seed))
    min_vs_or = float(min(r["invariants"]["probe_a_live_c0_vs_oracle_abs_diff"] for r in per_seed))
    min_cos_kv = float(min(r["invariants"]["probe_a_sym_mean_cos_K_V"] for r in per_seed))
    max_anchor = float(max(r["invariants"]["probe_a_anchor_drift_exact"] for r in per_seed))
    max_w_err = float(max(r["invariants"]["sym_metric_w_inv_sqrt_identity_err"] for r in per_seed))
    max_outer_drift = float(max(r["invariants"]["probe_b_outer_slot_filler_drift_max"] for r in per_seed))
    max_init_zl = float(max(r["invariants"]["probe_b_initial_encoding_zero_lit_rate"] for r in per_seed))
    mean_s0b_l128_full = float(np.mean([r["invariants"]["probe_b_s0b_lag128_pct_fast_bank_full"] for r in per_seed]))
    max_r3 = float(max(r["invariants"]["r3_byte_kill_restart_max_diff"] for r in per_seed))
    all_tamper_rej = bool(all(r["invariants"]["r3_1bit_tamper_rejected"] for r in per_seed))
    max_prob_err = float(max(r["invariants"]["probe_d_max_prob_norm_err"] for r in per_seed))
    max_comm = float(max(r["invariants"]["probe_c_abelian_max_commutator"] for r in per_seed))

    gates: dict[str, dict[str, Any]] = {
        "zero_bare_asserts_all_executed_files": {
            "category": "hygiene_check",
            "actual": len(ast_a["bare_assert_files"]),
            "threshold": "== 0",
            "passed": len(ast_a["bare_assert_files"]) == 0,
        },
        "zero_argmax_in_d432_body": {
            "category": "physical_law_check",
            "actual": len(ast_a["d432_body_argmax_hits"]),
            "threshold": "== 0",
            "passed": len(ast_a["d432_body_argmax_hits"]) == 0,
        },
        "pure_physics_ast_clean_all_executed_files": {
            "category": "hygiene_check",
            "actual": bool(ast_a["clean"]),
            "threshold": "== True",
            "passed": bool(ast_a["clean"]),
        },
        "live_zero_scipy_ml_autograd_pickle": {
            "category": "hygiene_check",
            "actual": bool(live_a["zero_scipy_ml_autograd_pickle_confirmed"]),
            "threshold": "== True",
            "passed": bool(live_a["zero_scipy_ml_autograd_pickle_confirmed"]),
        },
        "py_vs_pyo_bit_exact": {
            "category": "hygiene_check",
            "actual": bool(parity_report["identical"] and (parity_report["pooled_vs_parity_exact"] in (True, None))),
            "threshold": "== True",
            "passed": bool(parity_report["identical"] and (parity_report["pooled_vs_parity_exact"] in (True, None))),
        },
        "zero_recall_retries_all_s1_bodies": {
            "category": "ledger_physics_closure",
            "actual": total_retries,
            "threshold": "== 0",
            "passed": total_retries == 0,
        },
        "decoupled_gap_max_residual_power_lt": {
            "category": "ledger_physics_closure",
            "actual": float(f"{max_gap_p:.6e}"),
            "threshold": "< 0.05",
            "passed": max_gap_p < 0.05,
        },
        "probe_a_non_bypass_k_mutation_min_diff_gt": {
            "category": "anti_bypass_check",
            "actual": round(min_k_mut, 6),
            "threshold": "> 0.05",
            "passed": min_k_mut > 0.05,
        },
        "probe_a_live_c0_not_equal_direct_oracle_gt": {
            "category": "anti_bypass_check",
            "actual": round(min_vs_or, 6),
            "threshold": "> 0.005",
            "passed": min_vs_or > 0.005,
        },
        "probe_a_sym_self_alignment_cos_kv_gt": {
            "category": "physical_law_check",
            "actual": round(min_cos_kv, 6),
            "threshold": "> 0.99",
            "passed": min_cos_kv > 0.99,
        },
        "probe_a_cross_seed_oov_overlap_exact_zero": {
            "category": "design_independence_check",
            "actual": float(rung_summaries["S1_1_ProbeA"]["cross_seed_oov_overlap_pct"]),
            "threshold": "== 0.0",
            "passed": float(rung_summaries["S1_1_ProbeA"]["cross_seed_oov_overlap_pct"]) == 0.0,
        },
        "probe_a_anchor_drift_exact_zero": {
            "category": "implementation_sanity",
            "actual": max_anchor,
            "threshold": "== 0.0",
            "passed": max_anchor == 0.0,
        },
        "sym_metric_w_inv_sqrt_identity_err_lt": {
            "category": "numerical_identity",
            "actual": max_w_err,
            "threshold": "< 1e-11",
            "passed": max_w_err < 1e-11,
        },
        "probe_b_outer_slot_filler_drift_exact_zero": {
            "category": "physical_law_check",
            "actual": max_outer_drift,
            "threshold": "== 0.0",
            "passed": max_outer_drift == 0.0,
        },
        "probe_b_initial_encoding_zero_lit_exact_zero": {
            "category": "implementation_sanity",
            "actual": max_init_zl,
            "threshold": "== 0.0",
            "passed": max_init_zl == 0.0,
        },
        "probe_b_s0b_lag128_fast_bank_full_pct_ge": {
            "category": "saturation_check",
            "actual": round(mean_s0b_l128_full, 2),
            "threshold": ">= 95.0",
            "passed": mean_s0b_l128_full >= 95.0,
        },
        "r3_byte_kill_restart_max_diff_exact_zero": {
            "category": "implementation_sanity",
            "actual": max_r3,
            "threshold": "== 0.0",
            "passed": max_r3 == 0.0,
        },
        "r3_1bit_tamper_rejected_all_seeds": {
            "category": "implementation_sanity",
            "actual": all_tamper_rej,
            "threshold": "== True",
            "passed": all_tamper_rej,
        },
        "probe_d_max_prob_norm_err_every_batch_lt": {
            "category": "numerical_identity",
            "actual": max_prob_err,
            "threshold": "< 1e-9",
            "passed": max_prob_err < 1e-9,
        },
        "probe_c_abelian_max_commutator_lt": {
            "category": "numerical_identity",
            "actual": max_comm,
            "threshold": "< 1e-12",
            "passed": max_comm < 1e-12,
        },
        "probe_e_isolated_subprocess_empty_lang_cache": {
            "category": "detachment_check",
            "actual": bool(probe_e_iso["passed"]),
            "threshold": "== True",
            "passed": bool(probe_e_iso["passed"]),
        },
    }
    n_pass = sum(1 for g in gates.values() if g["passed"])
    return {
        "n_passed": int(n_pass),
        "n_total": int(len(gates)),
        "all_passed": bool(n_pass == len(gates)),
        "gates": gates,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Stage S0B + S1 (d432_stage_s0b_s1_symmetric_metric_commit_slots) study.")
    parser.add_argument("--mode", choices=["dev", "fresh"], default=None, help="Execution mode: dev (43201-43204) or fresh (43211-43230).")
    parser.add_argument("--dev", action="store_true", help="Alias for --mode dev.")
    parser.add_argument("--write-lock", action="store_true", help="Write cryptographic pre-fresh PREREG_LOCK.json.")
    parser.add_argument("--verify-lock", action="store_true", help="Verify PREREG_LOCK.json SHA-256 digests.")
    parser.add_argument("--single-seed", type=int, default=None, help="Run single seed and print JSON to stdout.")
    parser.add_argument("--unit-checks", action="store_true", help="Include body unit invariant check in single-seed output.")
    parser.add_argument("--workers", type=int, default=4, help="Worker processes (hard cap <= 4).")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 4, f"CPU cap violated: workers={args.workers} must be in [1, 4]")

    if args.single_seed is not None:
        rec = evaluate_single_seed(int(args.single_seed), D432Config(), run_unit_checks=bool(args.unit_checks))
        print(json.dumps(rec, sort_keys=True))
        return 0

    if args.verify_lock:
        ver = verify_prereg_lock()
        print(json.dumps(ver, indent=2))
        return 0

    if args.write_lock:
        lock = write_prereg_lock()
        print(json.dumps({
            "locked": True,
            "locked_at_utc": lock["locked_at_utc"],
            "n_d432_code_files": len(lock["locked_code_sha256"]),
            "n_external_code_files": len(lock["locked_external_code_sha256"]),
            "n_frozen_datasets": len(lock["locked_frozen_datasets_sha256"]),
            "n_dev_artifacts": len(lock["locked_dev_artifacts_sha256"]),
            "fresh_files_present_at_lock": lock["fresh_files_present_at_lock"],
            "test_parsed_at_load": lock["test_parsed_at_load"],
        }, indent=2))
        return 0

    is_dev = bool(args.dev or args.mode == "dev")
    t_wall0 = time.perf_counter()

    if is_dev:
        seeds = list(DEV_SEEDS)
        print(f"[d432 --mode dev] Running {len(seeds)} dev seeds {seeds} with {args.workers} workers (test_parsed_at_load=False)...", flush=True)
        with ProcessPoolExecutor(max_workers=int(args.workers)) as ex:
            per_seed = list(ex.map(_worker_eval, [(s, s == seeds[0]) for s in seeds]))
        prim, sec = _summarize_cohort(per_seed)
        rungs, _ = _aggregate_all_rungs(per_seed)

        probe_e_dev = verify_probe_e_isolated_subprocess(
            DEV_SEEDS[0],
            expected_top1=float(per_seed[0]["S1_6_ProbeE_45deg"]["detached"]["arms"]["s1_detached_body"]["top1"]),
            out_path=_PKG_DIR / "artifacts" / "probe_e_isolated_dev.json",
        )
        parity_dev = verify_py_vs_pyo_parity(
            DEV_SEEDS[0],
            out_path=_PKG_DIR / "artifacts" / "py_pyo_parity_dev.json",
            pooled_seed_rec=per_seed[0],
        )
        disjoint = run_disjointness_audit()
        (_PKG_DIR / "artifacts" / "seed_disjointness.json").write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")
        gates_dev = _evaluate_sanity_gates(per_seed, rungs, disjoint, parity_dev, probe_e_dev)

        dev_out = {
            "mode": "dev",
            "study_id": "d432_stage_s0b_s1_symmetric_metric_commit_slots",
            "timestamp_utc": _utc_now_iso(),
            "wall_time_s": round(time.perf_counter() - t_wall0, 3),
            "test_parsed_at_load": False,
            "dev_seeds": seeds,
            "implementation_sanity_gates": gates_dev,
            "primary_summary": prim,
            "secondary_summary": sec,
            "rung_summaries": rungs,
            "per_seed": per_seed,
        }
        dev_path = _PKG_DIR / "artifacts" / "results_dev.json"
        dev_path.parent.mkdir(parents=True, exist_ok=True)
        dev_path.write_text(json.dumps(dev_out, indent=2) + "\n", encoding="utf-8")

        # Re-run disjointness AFTER results_dev.json is written to confirm zero fresh seed leakage inside results_dev.json!
        disjoint = run_disjointness_audit()
        (_PKG_DIR / "artifacts" / "seed_disjointness.json").write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

        print(json.dumps({
            "mode": "dev",
            "wall_time_s": dev_out["wall_time_s"],
            "disjoint_and_purity_clean": disjoint["clean"],
            "py_pyo_dev_parity": parity_dev["identical"],
            "pooled_vs_parity_exact": parity_dev["pooled_vs_parity_exact"],
            "probe_e_isolated_dev_passed": probe_e_dev["passed"],
            "sanity_gates_dev": f"{gates_dev['n_passed']}/{gates_dev['n_total']}",
            "failed_gates_dev": [k for k, v in gates_dev["gates"].items() if not v["passed"]],
            "primary_means_dev": {k: {"mean": v["mean_diff"], "W_T_L": f"{v['wins']}/{v['ties']}/{v['losses']}"} for k, v in prim.items()},
            "secondary_means_dev": {k: {"mean": v["mean_diff"], "W_T_L": f"{v['wins']}/{v['ties']}/{v['losses']}"} for k, v in sec.items()},
        }, indent=2))
        return 0 if (disjoint["clean"] and parity_dev["identical"] and gates_dev["all_passed"]) else 1

    # --- CONFIRMATORY FRESH MODE (n = 20 fresh seeds 43211..43230) ---
    lock_ver = verify_prereg_lock()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Pre-confirmatory purity/disjointness audit failed: {disjoint}")
    dp_chk = dp_wilcoxon_unit_check()
    body_chk = verify_all_stage_s1_body_invariants()

    seeds = list(FRESH_SEEDS)
    print(f"[d432 --mode fresh] PREREG_LOCK verified ({lock_ver['n_total_locked_verified']} files ALL MATCH). Running {len(seeds)} fresh seeds with {args.workers} workers...", flush=True)
    with ProcessPoolExecutor(max_workers=int(args.workers)) as ex:
        per_seed = list(ex.map(_worker_eval, [(s, s == seeds[0]) for s in seeds]))

    prim, sec = _summarize_cohort(per_seed)
    rungs, permanent_ledger = _aggregate_all_rungs(per_seed)

    probe_e_fresh = verify_probe_e_isolated_subprocess(
        FRESH_SEEDS[0],
        expected_top1=float(per_seed[0]["S1_6_ProbeE_45deg"]["detached"]["arms"]["s1_detached_body"]["top1"]),
        out_path=_PKG_DIR / "artifacts" / "probe_e_isolated_fresh.json",
    )
    parity_fresh = verify_py_vs_pyo_parity(
        FRESH_SEEDS[0],
        out_path=_PKG_DIR / "artifacts" / "py_pyo_parity.json",
        pooled_seed_rec=per_seed[0],
    )
    gates = _evaluate_sanity_gates(per_seed, rungs, disjoint, parity_fresh, probe_e_fresh)

    n_prim_conf = sum(1 for v in prim.values() if v["confirmed"])
    n_sec_dir = sum(1 for v in sec.values() if v["bh"]["confirmed_directional"])
    n_sec_rev = sum(1 for v in sec.values() if v["bh"]["significant_reversal"])
    wall_s = round(time.perf_counter() - t_wall0, 3)

    if n_prim_conf == len(PRIMARY_CONTRASTS) and gates["all_passed"]:
        verdict = f"CONFIRMED ({n_prim_conf}/{len(PRIMARY_CONTRASTS)} PRIMARY HOLM CONFIRMED)"
    elif n_prim_conf > 0:
        verdict = f"PARTIAL / HONEST OUTCOME ({n_prim_conf}/{len(PRIMARY_CONTRASTS)} PRIMARY HOLM CONFIRMED)"
    else:
        verdict = f"NOT CONFIRMED (0/{len(PRIMARY_CONTRASTS)} PRIMARY HOLM CONFIRMED)"

    results_obj: dict[str, Any] = {
        "study_id": "d432_stage_s0b_s1_symmetric_metric_commit_slots",
        "mode": "confirmatory",
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": wall_s,
        "workers": int(args.workers),
        "verdict": verdict,
        "n_primary_confirmed": int(n_prim_conf),
        "n_primary_total": int(len(PRIMARY_CONTRASTS)),
        "n_secondary_confirmed_directional": int(n_sec_dir),
        "n_secondary_significant_reversals": int(n_sec_rev),
        "n_secondary_total": int(len(SECONDARY_CONTRASTS)),
        "prereg_lock_verification": lock_ver,
        "seed_disjointness_and_purity": disjoint,
        "dp_wilcoxon_unit_check": dp_chk,
        "body_unit_invariants_check": body_chk,
        "py_vs_pyo_parity_fresh": parity_fresh,
        "probe_e_isolated_fresh": probe_e_fresh,
        "implementation_sanity_gates": gates,
        "primary_summary": prim,
        "secondary_summary": sec,
        "rung_summaries": rungs,
        "per_seed": per_seed,
    }
    (_PKG_DIR / "results_d432.json").write_text(json.dumps(results_obj, indent=2) + "\n", encoding="utf-8")

    audit_extract = {k: v for k, v in results_obj.items() if k != "per_seed"}
    (_PKG_DIR / "audit_extract.json").write_text(json.dumps(audit_extract, indent=2) + "\n", encoding="utf-8")

    permanent_ledger["prereg_lock_sha256"] = lock_ver["prereg_lock_sha256"]
    permanent_ledger["verdict"] = verdict
    (_PKG_DIR / "stage_s1_baseline_ledger.json").write_text(json.dumps(permanent_ledger, indent=2) + "\n", encoding="utf-8")

    from generate_report import render_report_from_files  # noqa: E402
    render_report_from_files(_PKG_DIR)

    print(json.dumps({
        "verdict": verdict,
        "wall_time_s": wall_s,
        "n_primary_confirmed": f"{n_prim_conf}/{len(PRIMARY_CONTRASTS)}",
        "n_secondary_confirmed_directional": f"{n_sec_dir}/{len(SECONDARY_CONTRASTS)}",
        "n_secondary_significant_reversals": n_sec_rev,
        "sanity_gates": f"{gates['n_passed']}/{gates['n_total']}",
        "prereg_lock_verified": lock_ver["verified"],
        "py_pyo_fresh_identical": parity_fresh["identical"],
        "probe_e_isolated_passed": probe_e_fresh["passed"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
