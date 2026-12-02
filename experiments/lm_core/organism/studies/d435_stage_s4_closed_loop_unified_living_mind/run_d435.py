"""
Stage S4 (`d435_stage_s4_closed_loop_unified_living_mind`) Runner,
Pre-Fresh Cryptographic Locker, Permanent Stage S4 Ledger Exporter, Isolated `Probe E`
Verifier, and Determinism Auditor (`run_d435.py`).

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
_D434_LEDGER_PATH = _PKG_DIR.parent / "d434_stage_s3_unified_metriplectic_self_organizing_mind" / "stage_s3_baseline_ledger.json"
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402

from check_seed_disjointness import run_disjointness_audit  # noqa: E402
from d435_body import S4BodyConfig, verify_all_stage_s4_body_invariants  # noqa: E402
from d435_data import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FROZEN_DATASET_FILES,
    _require,
    file_sha256,
    get_frozen_wt2_ear_mouth,
    load_exp_next_15_traces,
    load_ptb_dataset,
    load_wikitext2_fullvocab_dataset,
    verify_all_frozen_dataset_digests,
)
from d435_probes import (  # noqa: E402
    D435Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    eval_d434_outlier_43428_cure,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d435_data.py",
    "d435_discovery.py",
    "d435_body.py",
    "d435_probes.py",
    "check_seed_disjointness.py",
    "run_d435.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
    "artifacts/probe_e_isolated_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d435.json",
    "audit_extract.json",
    "stage_s4_baseline_ledger.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
    "artifacts/probe_e_isolated_fresh.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "runtime_metrics",
    "elapsed_s",
    "wt2_ear_build_s",
    "ptb_ear_build_s",
    "s44_median_insert_ms",
    "s4_sym_median_insert_ms",
    "timestamp",
    "timestamp_utc",
    "wall_time_s",
    "created_at",
})

# Single source of truth for EVERY non-tautological sanity gate (exact 1-to-1 match with PREREG_LOCK.json!)
SANITY_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene_check", "== 0"),
    ("zero_argmax_or_sort_in_d435_body", "physical_law_check", "== 0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene_check", "== True"),
    ("live_zero_scipy_ml_autograd_pickle", "hygiene_check", "== True"),
    ("py_vs_pyo_bit_exact", "hygiene_check", "== True"),
    ("decoupled_gap_max_residual_power_lt", "physical_law_check", "< 0.05"),
    ("s41_m26_monotone_legal_all_seeds", "physical_law_check", "== True"),
    ("s41_m26_jacobi_noether_rate_err_lt", "physical_law_check", "< 1e-12"),
    ("s41_m26_abs_chirality_min_gt", "physical_law_check", "> 0.9999"),
    ("s41_discovered_filler_f1_ge", "unsupervised_discovery_check", ">= 0.99"),
    ("s41_discovered_op_f1_ge", "unsupervised_discovery_check", ">= 0.99"),
    ("s41_multisector_tau_clean_minus_heavy_min_gt", "physical_law_check", "> 0.45"),
    ("s41_o64_max_orth_err_lt", "numerical_identity", "< 1e-11"),
    ("s41_cartan_max_commutator_lt", "numerical_identity", "< 1e-11"),
    ("s41_o64_min_commutator_gt", "physical_law_check", "> 1.0"),
    ("s41_noether_norm_err_lt", "physical_law_check", "< 1e-12"),
    ("s41_outer_slot_filler_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("s41_closed_loop_transport_steps_gt_zero", "physical_law_check", "> 0"),
    ("s41_non_bypass_k_mutation_min_drop_gt", "anti_bypass_check", "> 0.50"),
    ("s41_op_commit_zero_lit_exact_zero", "implementation_sanity", "== 0.0"),
    ("s42_grounded_tau_clean_minus_max_wrong_min_gt", "physical_law_check", "> 0.80"),
    ("s42_grounded_non_bypass_k_mutation_min_drop_gt", "anti_bypass_check", "> 0.50"),
    ("s42_k5_zero_ver_consensus_all_seeds", "physical_law_check", "== True"),
    ("s42_real_exp15_non_bypass_k_mutation_mean_drop_gt", "anti_bypass_check", "> 0.30"),
    ("s43_probe_b_discovered_binding_op_f1_ge", "unsupervised_discovery_check", ">= 0.99"),
    ("s43_probe_b_live_transport_steps_min_gt_zero", "physical_law_check", "> 0"),
    ("s43_probe_b_outer_slot_filler_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("s43_probe_b_initial_encoding_zero_lit_exact_zero", "implementation_sanity", "== 0.0"),
    ("s43_probe_b_noether_norm_err_lt", "physical_law_check", "< 1e-12"),
    ("s44_probe_a_non_bypass_k_mutation_min_diff_gt", "anti_bypass_check", "> 0.05"),
    ("s44_probe_a_direct_oracle_exceeds_live_c0_mean_gt", "anti_bypass_check", "> 0.005"),
    ("s44_probe_a_sym_self_alignment_cos_kv_gt", "physical_law_check", "> 0.99"),
    ("s44_probe_a_cross_seed_oov_overlap_exact_zero", "design_independence_check", "== 0.0"),
    ("s44_probe_a_anchor_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("s44_sym_metric_w_inv_sqrt_identity_err_lt", "numerical_identity", "< 1e-11"),
    ("s44_tight_m64_mean_starved_rares_le", "physical_law_check", "<= 0.15"),
    ("s44_historical_d434_seed43428_cured_7_to_0", "physical_law_check", "== True"),
    ("s45_exact_const_g1_max_drift_lt", "numerical_identity", "< 1e-12"),
    ("s45_exact_const_g1_rivalry_monotonic_and_span", "physical_law_check", "== True"),
    ("s45_probe_d_ptb_max_prob_norm_err_lt", "numerical_identity", "< 1e-9"),
    ("s45_probe_d_ptb_r_flat_orth_err_lt", "numerical_identity", "< 1e-12"),
    ("s45_probe_d_wt2_max_prob_norm_err_lt", "numerical_identity", "< 1e-9"),
    ("s46_aniso_wt2_n0_s014_fill_f1_ge", "unsupervised_discovery_check", ">= 0.99"),
    ("s46_aniso_wt2_n0_s030_fill_f1_ge", "unsupervised_discovery_check", ">= 0.99"),
    ("s46_aniso_wt2_n0_zero_false_positives", "unsupervised_discovery_check", "== 0"),
    ("s46_aniso_wt2_small_angle_025_op_f1_ge", "unsupervised_discovery_check", ">= 0.95"),
    ("r3_byte_kill_restart_max_diff_exact_zero", "implementation_sanity", "== 0.0"),
    ("r3_1bit_tamper_rejected_all_seeds", "implementation_sanity", "== True"),
    ("probe_e_isolated_subprocess_empty_lang_caches", "detachment_check", "== True"),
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
    return evaluate_single_seed(int(seed), D435Config(), run_unit_checks=bool(run_uc))


def verify_probe_e_isolated_subprocess(
    seed: int,
    *,
    expected_top1: float,
    out_path: Path,
) -> dict[str, Any]:
    """Verify `Probe E` in a fresh subprocess with BOTH WT-2 and PTB Ear/Mouth caches strictly empty (`{}`)!"""
    code = "\n".join([
        "import json, sys",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "import d435_data",
        "from d435_probes import D435Config, eval_s46_probe_e_detached_only",
        f"res = eval_s46_probe_e_detached_only({int(seed)}, D435Config())",
        "print(json.dumps({",
        "  'wt2_cache_empty': len(d435_data._FROZEN_EAR_MOUTH_CACHE) == 0,",
        "  'ptb_cache_empty': len(d435_data._FROZEN_PTB_EAR_MOUTH_CACHE) == 0,",
        "  'top1': res['arms']['s4_detached_body']['top1'],",
        "  'noinh_top1': res['arms']['no_lat_inh_detached']['top1'],",
        "  'r3_diff': res['r3_detached_max_abs_diff'],",
        "  'r3_tamper_rejected': res['r3_1bit_tamper_rejected'],",
        "  'pct_single_lit': res['body_audit_detached']['pct_single_lit_races'],",
        "}))",
    ])
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True)
    iso = json.loads(proc.stdout)
    exact_match = abs(float(iso["top1"]) - float(expected_top1)) <= 1e-12
    passed = bool(
        iso["wt2_cache_empty"]
        and iso["ptb_cache_empty"]
        and exact_match
        and float(iso["r3_diff"]) == 0.0
        and bool(iso["r3_tamper_rejected"])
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
    """Cryptographically lock ALL `d435` scripts, read-only external modules, frozen datasets, and dev artifacts BEFORE fresh runs."""
    fresh_present = _scan_existing_fresh_files()
    _require(len(fresh_present) == 0, f"Refusing to lock: fresh files already exist: {fresh_present}")
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), f"PREREG_LOCK.json already exists at {lock_path}")

    dp_chk = dp_wilcoxon_unit_check()
    body_chk = verify_all_stage_s4_body_invariants()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & purity audit failed before locking: {disjoint}")

    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

    frozen_dataset_hashes = verify_all_frozen_dataset_digests()
    wt_prov = load_wikitext2_fullvocab_dataset(min_count=D435Config().wt2_min_count, include_test=False)["provenance"]
    ptb_prov = load_ptb_dataset(include_test=False, sents_per_doc=D435Config().ptb_sents_per_doc)["provenance"]
    exp15_prov = load_exp_next_15_traces(include_test=False)["provenance"]
    _require(wt_prov["test_parsed_at_load"] is False, "WT2 test was parsed at lock!")
    _require(ptb_prov["test_parsed_at_load"] is False, "PTB test was parsed at lock!")
    _require(exp15_prov["test_parsed_at_load"] is False, "exp_next_15 test was parsed at lock!")

    code_hashes: dict[str, str] = {}
    for rel in LOCKED_CODE_FILES:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required d435 file for PREREG_LOCK: {rel}")
        code_hashes[rel] = file_sha256(p)

    ext_code_hashes: dict[str, dict[str, str]] = {}
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        _require(ext_path.is_file(), f"Missing read-only external module for PREREG_LOCK: {ext_path}")
        ext_code_hashes[label] = _portable_path_entry(ext_path)
    _require(_D434_LEDGER_PATH.is_file(), f"Missing d434 baseline reference: {_D434_LEDGER_PATH}")
    ext_code_hashes["d434_stage_s3_baseline_ledger.json"] = _portable_path_entry(_D434_LEDGER_PATH)

    dataset_lock_entries: dict[str, dict[str, str]] = {}
    for label, ds_path in sorted(FROZEN_DATASET_FILES.items()):
        dataset_lock_entries[label] = {"path": str(ds_path), "sha256": frozen_dataset_hashes[label]}

    dev_hashes: dict[str, str] = {}
    for rel in LOCKED_DEV_ARTIFACTS:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required dev artifact for PREREG_LOCK: {rel}")
        dev_hashes[rel] = file_sha256(p)

    gate_spec_map = {name: {"category": cat, "threshold": thresh} for name, cat, thresh in SANITY_GATE_SPECS}

    lock_obj: dict[str, Any] = {
        "study_id": "d435_stage_s4_closed_loop_unified_living_mind",
        "schema_version": "d435_stage_s4_prereg_v1",
        "locked_at_utc": _utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "fresh_files_present_at_lock": fresh_present,
        "test_parsed_at_load": False,
        "ptb_test_sequential_look_count": 1,
        "wt2_test_sequential_look_count_nonprimary_regression": 9,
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
        "ptb_prelock_provenance": ptb_prov,
        "wikitext2_prelock_provenance": wt_prov,
        "exp_next_15_prelock_provenance": exp15_prov,
        "hyperparams": {
            "d435_cfg": dataclasses.asdict(D435Config()),
            "body_cfg_default": dataclasses.asdict(S4BodyConfig()),
        },
        "primary_family_holm_m6": {
            "alpha": 0.05,
            "all_6_rungs_test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_to_holm_m6",
            "contrasts": [
                {"name": c[0], "rung": c[1], "direction": c[2], "p_method": c[3]}
                for c in PRIMARY_CONTRASTS
            ],
        },
        "secondary_family_directional_bh_m15": {
            "q": 0.05,
            "directional_rule": "confirmed_directional := (bh_q <= 0.05) AND direction_matched; wrong-direction significant hits flagged separately as SIGNIFICANT_REVERSAL",
            "contrasts": [
                {"name": c[0], "rung": c[1], "direction": c[2]}
                for c in SECONDARY_CONTRASTS
            ],
        },
        "implementation_sanity_gates": {
            "n_gates": len(SANITY_GATE_SPECS),
            "specs": gate_spec_map,
        },
        "locked_code_sha256": code_hashes,
        "locked_external_code_sha256": ext_code_hashes,
        "locked_frozen_datasets_sha256": dataset_lock_entries,
        "locked_dev_artifacts_sha256": dev_hashes,
    }
    lock_path.write_text(json.dumps(lock_obj, indent=2) + "\n", encoding="utf-8")
    return lock_obj


def verify_prereg_lock() -> dict[str, Any]:
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(lock_path.is_file(), f"PREREG_LOCK.json missing at {lock_path}")
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    _require(lock.get("fresh_files_present_at_lock") == [], f"PREREG_LOCK recorded pre-existing fresh files: {lock.get('fresh_files_present_at_lock')}")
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
        "n_d435_code_files": len(lock.get("locked_code_sha256", {})),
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
    script = str(_PKG_DIR / "run_d435.py")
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


def _aggregate_probe_d_cohort(per_seed: list[dict[str, Any]], key: str) -> dict[str, Any]:
    first = per_seed[0]["S4_5_ProbeD_PTB_And_Settling"][key]
    arms_agg: dict[str, Any] = {}
    strata_keys = list(first["arms"]["mkn3_unigram_cache"].keys())
    for arm in first["arms"].keys():
        arms_agg[arm] = {}
        for st_nm in strata_keys:
            ns = np.array([float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"][arm][st_nm]["n"]) for r in per_seed], dtype=np.float64)
            tot_n = max(float(np.sum(ns)), 1.0)
            tw_nll = float(np.sum([ns[i] * float(per_seed[i]["S4_5_ProbeD_PTB_And_Settling"][key]["arms"][arm][st_nm]["nll"]) for i in range(len(per_seed))]) / tot_n)
            tw_t1 = float(np.sum([ns[i] * float(per_seed[i]["S4_5_ProbeD_PTB_And_Settling"][key]["arms"][arm][st_nm]["top1"]) for i in range(len(per_seed))]) / tot_n)
            tw_t5 = float(np.sum([ns[i] * float(per_seed[i]["S4_5_ProbeD_PTB_And_Settling"][key]["arms"][arm][st_nm]["top5"]) for i in range(len(per_seed))]) / tot_n)
            tw_mrr = float(np.sum([ns[i] * float(per_seed[i]["S4_5_ProbeD_PTB_And_Settling"][key]["arms"][arm][st_nm]["mrr"]) for i in range(len(per_seed))]) / tot_n)
            arms_agg[arm][st_nm] = {
                "total_positions": int(round(tot_n)),
                "tw_nll": round(tw_nll, 6),
                "tw_ppl": round(math.exp(tw_nll), 3),
                "tw_top1": round(tw_t1, 6),
                "tw_top5": round(tw_t5, 6),
                "tw_mrr": round(tw_mrr, 6),
            }

    osc_rates: dict[str, Any] = {}
    for ok in first["oscillator_stats"].keys():
        tot_t = sum(int(r["S4_5_ProbeD_PTB_And_Settling"][key]["oscillator_stats"][ok]["n_total_tokens"]) for r in per_seed)
        tot_q = sum(int(r["S4_5_ProbeD_PTB_And_Settling"][key]["oscillator_stats"][ok]["n_episode_queries"]) for r in per_seed)
        tot_l = sum(int(r["S4_5_ProbeD_PTB_And_Settling"][key]["oscillator_stats"][ok]["n_episode_lit_hits"]) for r in per_seed)
        osc_rates[ok] = {
            "total_tokens": int(tot_t),
            "total_queries": int(tot_q),
            "total_lit_hits": int(tot_l),
            "pct_all_tokens_lit": round(100.0 * float(tot_l) / float(max(tot_t, 1)), 2),
            "pct_queried_lit": round(100.0 * float(tot_l) / float(max(tot_q, 1)), 2),
        }

    out: dict[str, Any] = {
        "n_chunks": int(len(per_seed)),
        "total_eval_positions": int(sum(r["S4_5_ProbeD_PTB_And_Settling"][key]["n_eval_positions"] for r in per_seed)),
        "max_prob_norm_err": float(max(r["S4_5_ProbeD_PTB_And_Settling"][key]["max_prob_norm_err"] for r in per_seed)),
        "r_flat_orth_err": float(max(r["S4_5_ProbeD_PTB_And_Settling"][key]["r_flat_orth_err"] for r in per_seed)),
        "oscillator_firing_rates": osc_rates,
        "arms": arms_agg,
    }
    if "val_2scale_unicache" in arms_agg:
        def _deb(sym_b: str, no_o: str, liv: str) -> dict[str, Any]:
            b0 = float(arms_agg[sym_b]["all"]["tw_nll"])
            b1 = float(arms_agg[no_o]["all"]["tw_nll"])
            b2 = float(arms_agg[liv]["all"]["tw_nll"])
            tot_g = max(b0 - b2, 1e-12)
            return {
                "symbolic_tw_nll": round(b0, 6),
                "no_osc_tw_nll": round(b1, 6),
                "live_s4_tw_nll": round(b2, 6),
                "frozen_zero_nn_gain": round(b0 - b1, 6),
                "live_s4_osc_gain": round(b1 - b2, 6),
                "frozen_zero_nn_share_pct": round(100.0 * (b0 - b1) / tot_g, 2),
                "live_s4_osc_share_pct": round(100.0 * (b1 - b2) / tot_g, 2),
            }
        out["debundled_cache_shares"] = {
            "2scale_unicache": _deb("val_2scale_unicache", "no_osc_2scale_mix", "s4_live_osc_2scale_mix"),
            "uni_plus_bicache": _deb("val_uni_plus_bicache_ref", "no_osc_uni_plus_bicache_mix", "s4_live_osc_uni_plus_bicache_mix"),
        }
    if len(per_seed) >= 2:
        strata_disc: dict[str, Any] = {}
        for st_nm in strata_keys:
            nll_d = [float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["no_osc_frozen_zero_nn_mix"][st_nm]["nll"]) - float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["s4_damped_safe_bg_live_osc_mix"][st_nm]["nll"]) for r in per_seed]
            t1_d = [float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["s4_damped_safe_bg_live_osc_mix"][st_nm]["top1"]) - float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["no_osc_frozen_zero_nn_mix"][st_nm]["top1"]) for r in per_seed]
            t5_d = [float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["s4_damped_safe_bg_live_osc_mix"][st_nm]["top5"]) - float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["no_osc_frozen_zero_nn_mix"][st_nm]["top5"]) for r in per_seed]
            mrr_d = [float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["s4_damped_safe_bg_live_osc_mix"][st_nm]["mrr"]) - float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["no_osc_frozen_zero_nn_mix"][st_nm]["mrr"]) for r in per_seed]
            strata_disc[st_nm] = {
                "nll_gain": summarize_paired_diffs(nll_d, "positive"),
                "top1_gain": summarize_paired_diffs(t1_d, "positive"),
                "top5_gain": summarize_paired_diffs(t5_d, "positive"),
                "mrr_gain": summarize_paired_diffs(mrr_d, "positive"),
            }
        out["strata_disclosures"] = strata_disc
        if "matched_s0_nocc_sym_mix" in arms_agg:
            d_nocc = [float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["matched_s0_nocc_sym_mix"]["all"]["nll"]) - float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["s4_damped_safe_bg_live_osc_mix"]["all"]["nll"]) for r in per_seed]
            d_bl = [float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["matched_blind_fixed_bg_mix"]["all"]["nll"]) - float(r["S4_5_ProbeD_PTB_And_Settling"][key]["arms"]["s4_damped_safe_bg_live_osc_mix"]["all"]["nll"]) for r in per_seed]
            out["matched_attribution_contrasts"] = {
                "s4_vs_matched_s0_nocc_sym": summarize_paired_diffs(d_nocc, "positive"),
                "s4_vs_matched_blind_fixed_bg": summarize_paired_diffs(d_bl, "positive"),
            }
    return out


def _aggregate_all_rungs(
    per_seed: list[dict[str, Any]],
    outlier_43428: dict[str, Any],
) -> tuple[dict[str, Any], dict[str, Any]]:
    # --- S4-1: Closed-Loop Unified Living Mind ---
    s41_arms = (
        "s4_full_closed_loop",
        "s4_closed_loop_uniform_sector",
        "lesion_no_module26_cartan",
        "lesion_no_filler_snap_raw_ungated",
        "lesion_no_iouter_unfac_owg",
    )
    s41_per_depth: dict[str, Any] = {}
    for dep_k in per_seed[0]["S4_1_ClosedLoop"]["per_depth"].keys():
        row_d: dict[str, Any] = {
            "depth": int(per_seed[0]["S4_1_ClosedLoop"]["per_depth"][dep_k]["depth"]),
            "stream_len": int(per_seed[0]["S4_1_ClosedLoop"]["per_depth"][dep_k]["stream_len"]),
            "filler_fraction": float(per_seed[0]["S4_1_ClosedLoop"]["per_depth"][dep_k]["filler_fraction"]),
            "kmut_comp_acc_mean": round(float(np.mean([r["S4_1_ClosedLoop"]["per_depth"][dep_k]["kmut_comp_acc"] for r in per_seed])), 6),
        }
        for arm in s41_arms:
            row_d[arm] = {
                "comp_acc_mean": round(float(np.mean([r["S4_1_ClosedLoop"]["per_depth"][dep_k][arm]["comp_acc"] for r in per_seed])), 6),
                "qin_filler_acc_mean": round(float(np.mean([r["S4_1_ClosedLoop"]["per_depth"][dep_k][arm]["qin_filler_acc"] for r in per_seed])), 6),
                "dual_task_joint_mean": round(float(np.mean([r["S4_1_ClosedLoop"]["per_depth"][dep_k][arm]["dual_task_joint"] for r in per_seed])), 6),
            }
        s41_per_depth[dep_k] = row_d

    n_su2_l = sum(1 for r in per_seed if float(r["S4_1_ClosedLoop"]["m26_closed_loop"]["chi_final"]) > 0.9999)
    n_su2_r = sum(1 for r in per_seed if float(r["S4_1_ClosedLoop"]["m26_closed_loop"]["chi_final"]) < -0.9999)
    s41_summary = {
        "m26_n_monotone_legal": int(sum(1 for r in per_seed if r["S4_1_ClosedLoop"]["m26_closed_loop"]["monotone_legal"])),
        "m26_max_jacobi_noether_err": float(max(r["S4_1_ClosedLoop"]["m26_closed_loop"]["jacobi_noether_rate_err"] for r in per_seed)),
        "m26_min_abs_chi_final": round(float(min(r["S4_1_ClosedLoop"]["m26_closed_loop"]["abs_chi_final"] for r in per_seed)), 8),
        "m26_n_su2_L": int(n_su2_l),
        "m26_n_su2_R": int(n_su2_r),
        "discovered_op_f1_mean": round(float(np.mean([r["S4_1_ClosedLoop"]["discovered_op_f1"] for r in per_seed])), 6),
        "discovered_filler_f1_mean": round(float(np.mean([r["S4_1_ClosedLoop"]["discovered_filler_f1"] for r in per_seed])), 6),
        "tau_clean_mean": round(float(np.mean([r["S4_1_ClosedLoop"]["tau_clean"] for r in per_seed])), 6),
        "tau_heavy_mean": round(float(np.mean([r["S4_1_ClosedLoop"]["tau_heavy"] for r in per_seed])), 6),
        "mean_multidepth_comp_acc": {arm: round(float(np.mean([r["S4_1_ClosedLoop"]["mean_multidepth_comp_acc"][arm] for r in per_seed])), 6) for arm in s41_arms},
        "mean_multidepth_qin_acc": {arm: round(float(np.mean([r["S4_1_ClosedLoop"]["mean_multidepth_qin_acc"][arm] for r in per_seed])), 6) for arm in s41_arms},
        "mean_multidepth_dual_task_joint": {arm: round(float(np.mean([r["S4_1_ClosedLoop"]["mean_multidepth_dual_task_joint"][arm] for r in per_seed])), 6) for arm in s41_arms},
        "kmut_non_bypass_comp_acc_mean": round(float(np.mean([r["S4_1_ClosedLoop"]["kmut_non_bypass_comp_acc"] for r in per_seed])), 6),
        "kmut_non_bypass_drop_min": round(float(min(r["S4_1_ClosedLoop"]["kmut_non_bypass_drop"] for r in per_seed)), 6),
        "per_depth": s41_per_depth,
    }

    # --- S4-2: Unified Equivariance + Real 3-Company exp_next_15 ---
    def _ms(vals: list[float]) -> dict[str, float]:
        a = np.asarray(vals, dtype=np.float64)
        return {
            "mean": round(float(np.mean(a)), 6),
            "sd": round(float(np.std(a, ddof=1)), 6) if len(a) > 1 else 0.0,
        }

    s42_summary = {
        "part_a_det_bijective_wrong": {
            "n_grounding_anchors": int(per_seed[0]["S4_2_UnifiedEquivariance"]["part_a_det_bijective_wrong"]["n_grounding_anchors"]),
            "anchor_fraction": float(per_seed[0]["S4_2_UnifiedEquivariance"]["part_a_det_bijective_wrong"]["anchor_fraction"]),
            "tau_grounded_clean_mean": round(float(np.mean([r["S4_2_UnifiedEquivariance"]["part_a_det_bijective_wrong"]["tau_grounded_clean"] for r in per_seed])), 6),
            "tau_grounded_max_wrong_mean": round(float(np.mean([r["S4_2_UnifiedEquivariance"]["part_a_det_bijective_wrong"]["tau_grounded_max_wrong"] for r in per_seed])), 6),
            "arms": {
                arm: _ms([r["S4_2_UnifiedEquivariance"]["part_a_det_bijective_wrong"]["arms"][arm]["traj_top1"] for r in per_seed])
                for arm in ("s4_grounded_equivariance_live_c0", "s3_single_sector_equiv_live_c0", "s4_grounded_kmut_non_bypass")
            },
        },
        "part_b_all_noisy_filter_retirement": {
            "arms": {
                arm: _ms([r["S4_2_UnifiedEquivariance"]["part_b_all_noisy_filter_retirement"]["arms"][arm]["traj_top1"] for r in per_seed])
                for arm in ("s4_unfilt_tau_live_c0", "s3_bundled_filt_tau_live_c0", "uniform_live_c0")
            },
            "unfilt_vs_uniform": summarize_paired_diffs(
                [r["S4_2_UnifiedEquivariance"]["part_b_all_noisy_filter_retirement"]["arms"]["s4_unfilt_tau_live_c0"]["traj_top1"]
                 - r["S4_2_UnifiedEquivariance"]["part_b_all_noisy_filter_retirement"]["arms"]["uniform_live_c0"]["traj_top1"] for r in per_seed],
                "positive",
            ) if len(per_seed) >= 2 else None,
        },
        "part_c_zero_verifier_k5_consensus": {
            "arms": {
                arm: _ms([r["S4_2_UnifiedEquivariance"]["part_c_zero_verifier_k5_consensus"]["arms"][arm]["traj_top1"] for r in per_seed])
                for arm in ("s4_cross_sector_consensus_live_c0", "s3_single_sector_equiv_live_c0")
            },
        },
        "part_d_real_exp_next_15": {
            "eval_split": str(per_seed[0]["S4_2_UnifiedEquivariance"]["part_d_real_exp_next_15"]["eval_split"]),
            "total_eval_problems": int(sum(r["S4_2_UnifiedEquivariance"]["part_d_real_exp_next_15"]["n_eval_problems"] for r in per_seed)),
            "arms": {
                arm: _ms([r["S4_2_UnifiedEquivariance"]["part_d_real_exp_next_15"]["arms"][arm] for r in per_seed])
                for arm in (
                    "s4_real_multicompany_equiv_weighted_live_c0",
                    "s4_real_multicompany_equal_pooled_live_c0",
                    "qwen3_4b_live_c0",
                    "phi4_mini_live_c0",
                    "gemma3_4b_live_c0",
                    "best_single_company_live_c0",
                    "worst_single_company_live_c0",
                    "s4_real_kmut_non_bypass",
                )
            },
            "kmut_drop_mean": round(float(np.mean([r["S4_2_UnifiedEquivariance"]["part_d_real_exp_next_15"]["kmut_non_bypass_drop"] for r in per_seed])), 6),
        },
    }

    # --- S4-3: Real Live-Transport Compositional Relational Probe B ---
    s43_per_lag: dict[str, Any] = {}
    for lag_k in per_seed[0]["S4_3_ProbeB_LiveTransport"]["per_lag"].keys():
        first_l = per_seed[0]["S4_3_ProbeB_LiveTransport"]["per_lag"][lag_k]
        arms_l = [k for k in first_l.keys() if k not in ("lag", "n_trials")]
        row_l: dict[str, Any] = {
            "lag": int(first_l["lag"]),
            "total_trials": int(sum(r["S4_3_ProbeB_LiveTransport"]["per_lag"][lag_k]["n_trials"] for r in per_seed)),
        }
        for arm in arms_l:
            row_l[arm] = {
                "fact_top1_mean": round(float(np.mean([r["S4_3_ProbeB_LiveTransport"]["per_lag"][lag_k][arm]["fact_top1"] for r in per_seed])), 6),
                "qin_top1_48_mean": round(float(np.mean([r["S4_3_ProbeB_LiveTransport"]["per_lag"][lag_k][arm]["qin_top1_48"] for r in per_seed])), 6),
                "dual_joint_mean": round(float(np.mean([r["S4_3_ProbeB_LiveTransport"]["per_lag"][lag_k][arm]["dual_joint_mean"] for r in per_seed])), 6),
                "dual_joint_sd": round(float(np.std([r["S4_3_ProbeB_LiveTransport"]["per_lag"][lag_k][arm]["dual_joint_mean"] for r in per_seed], ddof=1)), 6) if len(per_seed) > 1 else 0.0,
                "transport_steps_mean": round(float(np.mean([r["S4_3_ProbeB_LiveTransport"]["per_lag"][lag_k][arm]["transport_steps_mean"] for r in per_seed])), 2),
                "max_outer_drift": round(float(max(r["S4_3_ProbeB_LiveTransport"]["per_lag"][lag_k][arm]["max_outer_drift"] for r in per_seed)), 6),
            }
        s43_per_lag[lag_k] = row_l
    s43_summary = {
        "discovered_binding_op_f1_mean": round(float(np.mean([r["S4_3_ProbeB_LiveTransport"]["discovered_binding_op_f1"] for r in per_seed])), 6),
        "total_live_transport_steps_min": int(min(r["invariants"]["s43_total_live_transport_steps"] for r in per_seed)),
        "outer_slot_filler_drift_max": float(max(r["invariants"]["s43_outer_slot_filler_drift_max"] for r in per_seed)),
        "per_lag": s43_per_lag,
    }

    # --- S4-4: DampedSafeBgHbar Probe A + Tight M = 64 + Historical Seed 43428 Cure ---
    s44_all_oovs = [w for r in per_seed for w in r["S4_4_ProbeA_And_TightM64"]["probe_a"]["chosen_words"]]
    s44_unique_oovs = len(set(s44_all_oovs))
    s44_ovlp_pct = round(100.0 * float(len(s44_all_oovs) - s44_unique_oovs) / float(max(len(s44_all_oovs), 1)), 6)
    pa_arms = ("s4_damped_safe_bg_sym_live_c0", "s0_asym_cc_90_live_c0", "matched_blind_fixed_bg_sym_live_c0", "matched_unwhitened_live_c0", "s0_nocc_90_live_c0")
    pa_agg: dict[str, Any] = {}
    for arm in pa_arms:
        pa_agg[arm] = {
            "strict_vs_anchors_mrr_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["strict_vs_anchors"]["mrr"] for r in per_seed])), 6),
            "strict_vs_anchors_top1_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["strict_vs_anchors"]["top1"] for r in per_seed])), 6),
            "strict_vs_anchors_top5_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["strict_vs_anchors"]["top5"] for r in per_seed])), 6),
            "oov64_top1_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["oov64"]["top1"] for r in per_seed])), 6),
            "mean_cos_K_V_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["mean_cos_K_V"] for r in per_seed])), 6),
            "n_active_regs_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["n_active_regs"] for r in per_seed])), 2),
            "max_h_bar_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["audit"].get("max_h_bar_seen", 0.0) for r in per_seed])), 4),
        }
    pa_agg["direct_oracle_strict_ceiling"] = {
        "strict_vs_anchors_mrr_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"]["direct_oracle_strict_ceiling"]["strict_vs_anchors_mrr"] for r in per_seed])), 6),
        "strict_vs_anchors_top1_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"]["direct_oracle_strict_ceiling"]["strict_vs_anchors_top1"] for r in per_seed])), 6),
        "oov64_top1_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"]["direct_oracle_strict_ceiling"]["oov64_top1"] for r in per_seed])), 6),
    }
    parity_s0_nocc = summarize_paired_diffs(
        [float(r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"]["s4_damped_safe_bg_sym_live_c0"]["strict_vs_anchors"]["mrr"])
         - float(r["S4_4_ProbeA_And_TightM64"]["probe_a"]["arms"]["s0_nocc_90_live_c0"]["strict_vs_anchors"]["mrr"]) for r in per_seed],
        "positive",
    ) if len(per_seed) >= 2 else None

    tight_agg: dict[str, Any] = {}
    for arm in ("s4_damped_safe_bg_sym", "matched_blind_fixed_bg_sym", "s0_asym_cc", "s4_damped_safe_bg_unw"):
        st_l = [int(r["S4_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["rare_starved_bank_full"]) for r in per_seed]
        tight_agg[arm] = {
            "all_top1_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["all"]["top1"] for r in per_seed])), 6),
            "all_top1_sd": round(float(np.std([r["S4_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["all"]["top1"] for r in per_seed], ddof=1)), 6) if len(per_seed) > 1 else 0.0,
            "hub_top1_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["hub_subset"]["top1"] for r in per_seed])), 6),
            "rare_top1_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["rare_subset"]["top1"] for r in per_seed])), 6),
            "rare_starved_mean": round(float(np.mean(st_l)), 3),
            "n_zero_starved_seeds": int(sum(1 for x in st_l if x == 0)),
            "rare_starved_per_seed": st_l,
            "max_h_bar_mean": round(float(np.mean([r["S4_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["max_h_bar"] for r in per_seed])), 4),
        }
    s44_summary = {
        "probe_a": {
            "full_retrieval_pool_size": int(per_seed[0]["S4_4_ProbeA_And_TightM64"]["probe_a"]["full_retrieval_pool_size"]),
            "unique_oovs": int(s44_unique_oovs),
            "total_oov_draws": int(len(s44_all_oovs)),
            "cross_seed_oov_overlap_pct": float(s44_ovlp_pct),
            "total_eval_queries": int(sum(r["S4_4_ProbeA_And_TightM64"]["probe_a"]["n_eval_queries"] for r in per_seed)),
            "s4_vs_s0_nocc_90_parity": parity_s0_nocc,
            "arms": pa_agg,
        },
        "tight_m64": {
            "n_registers_tight": 64,
            "arms": tight_agg,
            "historical_d434_seed43428_cure": outlier_43428,
        },
    }

    # --- S4-5: 1st-Ever Look PTB Probe D + Exact-Const-g1_eff Settling + WT-2 Regression ---
    ptb_agg = _aggregate_probe_d_cohort(per_seed, "probe_d_ptb")
    ptb_agg["sequential_look_count"] = 1
    wt2_agg = _aggregate_probe_d_cohort(per_seed, "probe_d_wt2_historical_regression")
    wt2_agg["sequential_look_count"] = 9
    wt2_agg["non_primary_regression_note"] = "9th WT-2 sequential look; historical continuity check ONLY (non-primary)."

    delta_keys = [f"delta_{d_v:.2f}" for d_v in D435Config().s45_delta_grid]
    sweep_agg: dict[str, Any] = {}
    mt_seq: list[float] = []
    for dk in delta_keys:
        mt = float(np.mean([r["S4_5_ProbeD_PTB_And_Settling"]["exact_const_g1_adaptive_settling"]["sweep"][dk]["mean_ticks"] for r in per_seed]))
        mt_seq.append(mt)
        sweep_agg[dk] = {
            "h1": float(per_seed[0]["S4_5_ProbeD_PTB_And_Settling"]["exact_const_g1_adaptive_settling"]["sweep"][dk]["h1"]),
            "h2": float(per_seed[0]["S4_5_ProbeD_PTB_And_Settling"]["exact_const_g1_adaptive_settling"]["sweep"][dk]["h2"]),
            "delta": float(per_seed[0]["S4_5_ProbeD_PTB_And_Settling"]["exact_const_g1_adaptive_settling"]["sweep"][dk]["delta"]),
            "g1_eff": float(per_seed[0]["S4_5_ProbeD_PTB_And_Settling"]["exact_const_g1_adaptive_settling"]["sweep"][dk]["g1_eff"]),
            "mean_ticks": round(mt, 4),
            "sd_ticks": round(float(np.std([r["S4_5_ProbeD_PTB_And_Settling"]["exact_const_g1_adaptive_settling"]["sweep"][dk]["mean_ticks"] for r in per_seed], ddof=1)), 4) if len(per_seed) > 1 else 0.0,
            "top1_mean": round(float(np.mean([r["S4_5_ProbeD_PTB_And_Settling"]["exact_const_g1_adaptive_settling"]["sweep"][dk]["top1"] for r in per_seed])), 6),
        }
    rivalry_mono_and_span = bool(
        len(mt_seq) == 6
        and mt_seq[5] > mt_seq[4] > mt_seq[3] > max(mt_seq[2], mt_seq[1], mt_seq[0])
        and (mt_seq[5] - mt_seq[0]) > 1.5
    )
    s45_summary = {
        "probe_d_ptb": ptb_agg,
        "probe_d_wt2_historical_regression": wt2_agg,
        "exact_const_g1_adaptive_settling": {
            "max_delta_g1_eff": float(max(r["invariants"]["s45_exact_const_g1_max_drift"] for r in per_seed)),
            "rivalry_monotonic_and_span": rivalry_mono_and_span,
            "strictly_monotonic_all_6": all(mt_seq[i + 1] > mt_seq[i] for i in range(len(mt_seq) - 1)),
            "sweep": sweep_agg,
        },
    }

    # --- S4-6: Probe E + Core BODY 45 deg + Anisotropic WT-2 n_ops=0 Discovery Guard ---
    s46_summary = {
        "detached": {
            "n_clusters": int(per_seed[0]["S4_6_ProbeE_45deg_And_Guard"]["detached"]["n_clusters"]),
            "n_total_concepts": int(per_seed[0]["S4_6_ProbeE_45deg_And_Guard"]["detached"]["n_total_concepts"]),
            "r3_detached_max_diff": float(max(r["S4_6_ProbeE_45deg_And_Guard"]["detached"]["r3_detached_max_abs_diff"] for r in per_seed)),
            "mean_pct_single_lit_races": round(float(np.mean([r["S4_6_ProbeE_45deg_And_Guard"]["detached"]["body_audit_detached"]["pct_single_lit_races"] for r in per_seed])), 6),
            "set_a_minus_set_b_summary": summarize_paired_diffs([r["S4_6_ProbeE_45deg_And_Guard"]["detached"]["set_a_minus_set_b_top1"] for r in per_seed], "positive") if len(per_seed) >= 2 else None,
            "arms": {
                arm: {
                    "top1_mean": round(float(np.mean([r["S4_6_ProbeE_45deg_And_Guard"]["detached"]["arms"][arm]["top1"] for r in per_seed])), 6),
                    "mrr_mean": round(float(np.mean([r["S4_6_ProbeE_45deg_And_Guard"]["detached"]["arms"][arm]["mrr"] for r in per_seed])), 6),
                    "mean_cos_mean": round(float(np.mean([r["S4_6_ProbeE_45deg_And_Guard"]["detached"]["arms"][arm]["mean_cos"] for r in per_seed])), 6),
                }
                for arm in ("s4_detached_body", "s4_detached_set_a", "s4_detached_set_b", "no_lat_inh_detached", "shuffled_detached_null")
            },
        },
        "core_45deg": {
            "sigma_sphere": float(per_seed[0]["S4_6_ProbeE_45deg_And_Guard"]["core_45deg"]["sigma_sphere"]),
            "mean_pct_single_lit_races": round(float(np.mean([r["S4_6_ProbeE_45deg_And_Guard"]["core_45deg"]["body_audit_core"]["pct_single_lit_races"] for r in per_seed])), 6),
            "core_minus_oracle_summary": summarize_paired_diffs([r["S4_6_ProbeE_45deg_And_Guard"]["core_45deg"]["signed_gap_vs_oracle_top1"] for r in per_seed], "positive") if len(per_seed) >= 2 else None,
            "arms": {
                arm: {
                    "top1_mean": round(float(np.mean([r["S4_6_ProbeE_45deg_And_Guard"]["core_45deg"]["arms"][arm]["top1"] for r in per_seed])), 6),
                    "mrr_mean": round(float(np.mean([r["S4_6_ProbeE_45deg_And_Guard"]["core_45deg"]["arms"][arm]["mrr"] for r in per_seed])), 6),
                    "mean_cos_mean": round(float(np.mean([r["S4_6_ProbeE_45deg_And_Guard"]["core_45deg"]["arms"][arm]["mean_cos"] for r in per_seed])), 6),
                }
                for arm in ("s4_core_body_45deg", "no_lat_inh_45deg", "computed_argmax_oracle_45deg")
            },
        },
        "anisotropic_wt2_discovery_guard": {
            "n_ops_0_sigma_014_fill_f1_mean": round(float(np.mean([r["invariants"]["s46_aniso_n0_s014_fill_f1"] for r in per_seed])), 6),
            "n_ops_0_sigma_030_fill_f1_mean": round(float(np.mean([r["invariants"]["s46_aniso_n0_s030_fill_f1"] for r in per_seed])), 6),
            "n_ops_0_total_fp_all_seeds": int(sum(r["invariants"]["s46_aniso_n0_total_fp"] for r in per_seed)),
            "small_angle_025_op_f1_mean": round(float(np.mean([r["invariants"]["s46_aniso_small_025_op_f1"] for r in per_seed])), 6),
        },
    }

    rung_summaries = {
        "S4_1_ClosedLoop": s41_summary,
        "S4_2_UnifiedEquivariance": s42_summary,
        "S4_3_ProbeB_LiveTransport": s43_summary,
        "S4_4_ProbeA_And_TightM64": s44_summary,
        "S4_5_ProbeD_PTB_And_Settling": s45_summary,
        "S4_6_ProbeE_45deg_And_Guard": s46_summary,
    }
    permanent_ledger = {
        "schema_version": "unified_living_mind_stage_s4_ledger_v5",
        "stage": "S4_closed_loop_unified_living_mind",
        "study_id": "d435_stage_s4_closed_loop_unified_living_mind",
        "generated_at_utc": _utc_now_iso(),
        "n_seeds": int(len(per_seed)),
        "seeds": [int(r["seed"]) for r in per_seed],
        **rung_summaries,
    }
    return rung_summaries, permanent_ledger


def _evaluate_sanity_gates(
    per_seed: list[dict[str, Any]],
    rung_summaries: dict[str, Any],
    disjoint: dict[str, Any],
    parity_report: dict[str, Any],
    probe_e_iso: dict[str, Any],
    outlier_43428: dict[str, Any],
) -> dict[str, Any]:
    ast_a = disjoint["pure_physics_ast_audit"]
    live_a = disjoint["live_runtime_sys_modules"]

    eval_map: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(ast_a["bare_assert_files"]), len(ast_a["bare_assert_files"]) == 0),
        "zero_argmax_or_sort_in_d435_body": (len(ast_a["d435_body_argmax_hits"]), len(ast_a["d435_body_argmax_hits"]) == 0),
        "pure_physics_ast_clean_all_executed_files": (bool(ast_a["clean"]), bool(ast_a["clean"])),
        "live_zero_scipy_ml_autograd_pickle": (bool(live_a["zero_scipy_ml_autograd_pickle_confirmed"]), bool(live_a["zero_scipy_ml_autograd_pickle_confirmed"])),
        "py_vs_pyo_bit_exact": (
            bool(parity_report["identical"] and (parity_report["pooled_vs_parity_exact"] in (True, None))),
            bool(parity_report["identical"] and (parity_report["pooled_vs_parity_exact"] in (True, None))),
        ),
        "decoupled_gap_max_residual_power_lt": (
            float(f"{max(r['invariants']['decoupled_gap_max_residual_power'] for r in per_seed):.6e}"),
            max(r["invariants"]["decoupled_gap_max_residual_power"] for r in per_seed) < 0.05,
        ),
        "s41_m26_monotone_legal_all_seeds": (
            all(r["invariants"]["s41_m26_monotone_legal"] for r in per_seed),
            all(r["invariants"]["s41_m26_monotone_legal"] for r in per_seed),
        ),
        "s41_m26_jacobi_noether_rate_err_lt": (
            float(f"{max(r['invariants']['s41_m26_jacobi_noether_rate_err'] for r in per_seed):.3e}"),
            max(r["invariants"]["s41_m26_jacobi_noether_rate_err"] for r in per_seed) < 1e-12,
        ),
        "s41_m26_abs_chirality_min_gt": (
            round(float(min(r["invariants"]["s41_m26_abs_chi_final"] for r in per_seed)), 8),
            min(r["invariants"]["s41_m26_abs_chi_final"] for r in per_seed) > 0.9999,
        ),
        "s41_discovered_filler_f1_ge": (
            round(float(min(r["invariants"]["s41_discovered_filler_f1"] for r in per_seed)), 6),
            min(r["invariants"]["s41_discovered_filler_f1"] for r in per_seed) >= 0.99,
        ),
        "s41_discovered_op_f1_ge": (
            round(float(min(r["invariants"]["s41_discovered_op_f1"] for r in per_seed)), 6),
            min(r["invariants"]["s41_discovered_op_f1"] for r in per_seed) >= 0.99,
        ),
        "s41_multisector_tau_clean_minus_heavy_min_gt": (
            round(float(min(r["invariants"]["s41_tau_clean_minus_heavy"] for r in per_seed)), 6),
            min(r["invariants"]["s41_tau_clean_minus_heavy"] for r in per_seed) > 0.45,
        ),
        "s41_o64_max_orth_err_lt": (
            float(f"{max(r['invariants']['s41_o64_max_orth_err'] for r in per_seed):.3e}"),
            max(r["invariants"]["s41_o64_max_orth_err"] for r in per_seed) < 1e-11,
        ),
        "s41_cartan_max_commutator_lt": (
            float(f"{max(r['invariants']['s41_cartan_max_commutator'] for r in per_seed):.3e}"),
            max(r["invariants"]["s41_cartan_max_commutator"] for r in per_seed) < 1e-11,
        ),
        "s41_o64_min_commutator_gt": (
            round(float(min(r["invariants"]["s41_o64_min_commutator"] for r in per_seed)), 6),
            min(r["invariants"]["s41_o64_min_commutator"] for r in per_seed) > 1.0,
        ),
        "s41_noether_norm_err_lt": (
            float(f"{max(r['invariants']['s41_noether_norm_err'] for r in per_seed):.3e}"),
            max(r["invariants"]["s41_noether_norm_err"] for r in per_seed) < 1e-12,
        ),
        "s41_outer_slot_filler_drift_exact_zero": (
            float(max(r["invariants"]["s41_outer_slot_filler_drift_max"] for r in per_seed)),
            max(r["invariants"]["s41_outer_slot_filler_drift_max"] for r in per_seed) == 0.0,
        ),
        "s41_closed_loop_transport_steps_gt_zero": (
            int(min(r["invariants"]["s41_total_transport_steps"] for r in per_seed)),
            min(r["invariants"]["s41_total_transport_steps"] for r in per_seed) > 0,
        ),
        "s41_non_bypass_k_mutation_min_drop_gt": (
            round(float(min(r["invariants"]["s41_kmut_non_bypass_drop"] for r in per_seed)), 6),
            min(r["invariants"]["s41_kmut_non_bypass_drop"] for r in per_seed) > 0.50,
        ),
        "s41_op_commit_zero_lit_exact_zero": (
            float(max(r["invariants"]["s41_op_commit_zero_lit_rate"] for r in per_seed)),
            max(r["invariants"]["s41_op_commit_zero_lit_rate"] for r in per_seed) == 0.0,
        ),
        "s42_grounded_tau_clean_minus_max_wrong_min_gt": (
            round(float(min(r["invariants"]["s42_grounded_tau_clean_minus_max_wrong"] for r in per_seed)), 6),
            min(r["invariants"]["s42_grounded_tau_clean_minus_max_wrong"] for r in per_seed) > 0.80,
        ),
        "s42_grounded_non_bypass_k_mutation_min_drop_gt": (
            round(float(min(r["invariants"]["s42_grounded_kmut_drop"] for r in per_seed)), 6),
            min(r["invariants"]["s42_grounded_kmut_drop"] for r in per_seed) > 0.50,
        ),
        "s42_k5_zero_ver_consensus_all_seeds": (
            all(r["invariants"]["s42_k5_zero_ver_tau_clean_gt_wrong"] for r in per_seed),
            all(r["invariants"]["s42_k5_zero_ver_tau_clean_gt_wrong"] for r in per_seed),
        ),
        "s42_real_exp15_non_bypass_k_mutation_mean_drop_gt": (
            round(float(np.mean([r["invariants"]["s42_real_exp15_kmut_drop"] for r in per_seed])), 6),
            float(np.mean([r["invariants"]["s42_real_exp15_kmut_drop"] for r in per_seed])) > 0.30,
        ),
        "s43_probe_b_discovered_binding_op_f1_ge": (
            round(float(min(r["invariants"]["s43_discovered_binding_op_f1"] for r in per_seed)), 6),
            min(r["invariants"]["s43_discovered_binding_op_f1"] for r in per_seed) >= 0.99,
        ),
        "s43_probe_b_live_transport_steps_min_gt_zero": (
            int(min(r["invariants"]["s43_total_live_transport_steps"] for r in per_seed)),
            min(r["invariants"]["s43_total_live_transport_steps"] for r in per_seed) > 0,
        ),
        "s43_probe_b_outer_slot_filler_drift_exact_zero": (
            float(max(r["invariants"]["s43_outer_slot_filler_drift_max"] for r in per_seed)),
            max(r["invariants"]["s43_outer_slot_filler_drift_max"] for r in per_seed) == 0.0,
        ),
        "s43_probe_b_initial_encoding_zero_lit_exact_zero": (
            float(max(r["invariants"]["s43_initial_encoding_zero_lit_rate"] for r in per_seed)),
            max(r["invariants"]["s43_initial_encoding_zero_lit_rate"] for r in per_seed) == 0.0,
        ),
        "s43_probe_b_noether_norm_err_lt": (
            float(f"{max(r['invariants']['s43_noether_norm_err'] for r in per_seed):.3e}"),
            max(r["invariants"]["s43_noether_norm_err"] for r in per_seed) < 1e-12,
        ),
        "s44_probe_a_non_bypass_k_mutation_min_diff_gt": (
            round(float(min(r["invariants"]["s44_probe_a_kmut_diff"] for r in per_seed)), 6),
            min(r["invariants"]["s44_probe_a_kmut_diff"] for r in per_seed) > 0.05,
        ),
        "s44_probe_a_direct_oracle_exceeds_live_c0_mean_gt": (
            round(float(np.mean([r["invariants"]["s44_probe_a_oracle_minus_live"] for r in per_seed])), 6),
            float(np.mean([r["invariants"]["s44_probe_a_oracle_minus_live"] for r in per_seed])) > 0.005,
        ),
        "s44_probe_a_sym_self_alignment_cos_kv_gt": (
            round(float(min(r["invariants"]["s44_probe_a_sym_mean_cos_K_V"] for r in per_seed)), 6),
            min(r["invariants"]["s44_probe_a_sym_mean_cos_K_V"] for r in per_seed) > 0.99,
        ),
        "s44_probe_a_cross_seed_oov_overlap_exact_zero": (
            float(rung_summaries["S4_4_ProbeA_And_TightM64"]["probe_a"]["cross_seed_oov_overlap_pct"]),
            float(rung_summaries["S4_4_ProbeA_And_TightM64"]["probe_a"]["cross_seed_oov_overlap_pct"]) == 0.0,
        ),
        "s44_probe_a_anchor_drift_exact_zero": (
            float(max(r["invariants"]["s44_probe_a_anchor_drift_exact"] for r in per_seed)),
            max(r["invariants"]["s44_probe_a_anchor_drift_exact"] for r in per_seed) == 0.0,
        ),
        "s44_sym_metric_w_inv_sqrt_identity_err_lt": (
            float(max(r["invariants"]["s44_sym_metric_w_err"] for r in per_seed)),
            max(r["invariants"]["s44_sym_metric_w_err"] for r in per_seed) < 1e-11,
        ),
        "s44_tight_m64_mean_starved_rares_le": (
            round(float(np.mean([r["invariants"]["s44_tight_m64_starved_rares"] for r in per_seed])), 3),
            float(np.mean([r["invariants"]["s44_tight_m64_starved_rares"] for r in per_seed])) <= 0.15,
        ),
        "s44_historical_d434_seed43428_cured_7_to_0": (
            bool(outlier_43428["cured_7_to_0"]),
            bool(outlier_43428["cured_7_to_0"]),
        ),
        "s45_exact_const_g1_max_drift_lt": (
            float(f"{max(r['invariants']['s45_exact_const_g1_max_drift'] for r in per_seed):.3e}"),
            max(r["invariants"]["s45_exact_const_g1_max_drift"] for r in per_seed) < 1e-12,
        ),
        "s45_exact_const_g1_rivalry_monotonic_and_span": (
            bool(rung_summaries["S4_5_ProbeD_PTB_And_Settling"]["exact_const_g1_adaptive_settling"]["rivalry_monotonic_and_span"]),
            bool(rung_summaries["S4_5_ProbeD_PTB_And_Settling"]["exact_const_g1_adaptive_settling"]["rivalry_monotonic_and_span"]),
        ),
        "s45_probe_d_ptb_max_prob_norm_err_lt": (
            float(max(r["invariants"]["s45_ptb_max_prob_norm_err"] for r in per_seed)),
            max(r["invariants"]["s45_ptb_max_prob_norm_err"] for r in per_seed) < 1e-9,
        ),
        "s45_probe_d_ptb_r_flat_orth_err_lt": (
            float(max(r["invariants"]["s45_ptb_r_flat_orth_err"] for r in per_seed)),
            max(r["invariants"]["s45_ptb_r_flat_orth_err"] for r in per_seed) < 1e-12,
        ),
        "s45_probe_d_wt2_max_prob_norm_err_lt": (
            float(max(r["invariants"]["s45_wt2_max_prob_norm_err"] for r in per_seed)),
            max(r["invariants"]["s45_wt2_max_prob_norm_err"] for r in per_seed) < 1e-9,
        ),
        "s46_aniso_wt2_n0_s014_fill_f1_ge": (
            round(float(min(r["invariants"]["s46_aniso_n0_s014_fill_f1"] for r in per_seed)), 6),
            min(r["invariants"]["s46_aniso_n0_s014_fill_f1"] for r in per_seed) >= 0.99,
        ),
        "s46_aniso_wt2_n0_s030_fill_f1_ge": (
            round(float(min(r["invariants"]["s46_aniso_n0_s030_fill_f1"] for r in per_seed)), 6),
            min(r["invariants"]["s46_aniso_n0_s030_fill_f1"] for r in per_seed) >= 0.99,
        ),
        "s46_aniso_wt2_n0_zero_false_positives": (
            int(sum(r["invariants"]["s46_aniso_n0_total_fp"] for r in per_seed)),
            int(sum(r["invariants"]["s46_aniso_n0_total_fp"] for r in per_seed)) == 0,
        ),
        "s46_aniso_wt2_small_angle_025_op_f1_ge": (
            round(float(np.mean([r["invariants"]["s46_aniso_small_025_op_f1"] for r in per_seed])), 6),
            float(np.mean([r["invariants"]["s46_aniso_small_025_op_f1"] for r in per_seed])) >= 0.95,
        ),
        "r3_byte_kill_restart_max_diff_exact_zero": (
            float(max(r["invariants"]["r3_byte_kill_restart_max_diff"] for r in per_seed)),
            max(r["invariants"]["r3_byte_kill_restart_max_diff"] for r in per_seed) == 0.0,
        ),
        "r3_1bit_tamper_rejected_all_seeds": (
            all(r["invariants"]["r3_1bit_tamper_rejected"] for r in per_seed),
            all(r["invariants"]["r3_1bit_tamper_rejected"] for r in per_seed),
        ),
        "probe_e_isolated_subprocess_empty_lang_caches": (
            bool(probe_e_iso["passed"]),
            bool(probe_e_iso["passed"]),
        ),
    }

    gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, gthresh in SANITY_GATE_SPECS:
        actual, ok = eval_map[gname]
        gates[gname] = {"category": gcat, "actual": actual, "threshold": gthresh, "passed": bool(ok)}
    _require(len(gates) == len(SANITY_GATE_SPECS), "Gate spec length mismatch!")
    n_pass = sum(1 for g in gates.values() if g["passed"])
    return {
        "n_passed": int(n_pass),
        "n_total": int(len(gates)),
        "all_passed": bool(n_pass == len(gates)),
        "gates": gates,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Stage S4 (d435_stage_s4_closed_loop_unified_living_mind) study.")
    parser.add_argument("--mode", choices=["dev", "fresh"], default=None)
    parser.add_argument("--dev", action="store_true")
    parser.add_argument("--write-lock", action="store_true")
    parser.add_argument("--verify-lock", action="store_true")
    parser.add_argument("--single-seed", type=int, default=None)
    parser.add_argument("--unit-checks", action="store_true")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 4, f"CPU cap violated: workers={args.workers} must be in [1, 4]")

    if args.single_seed is not None:
        rec = evaluate_single_seed(int(args.single_seed), D435Config(), run_unit_checks=bool(args.unit_checks))
        print(json.dumps(rec, sort_keys=True))
        return 0

    if args.verify_lock:
        print(json.dumps(verify_prereg_lock(), indent=2))
        return 0

    if args.write_lock:
        lock = write_prereg_lock()
        print(json.dumps({
            "locked": True,
            "locked_at_utc": lock["locked_at_utc"],
            "n_d435_code_files": len(lock["locked_code_sha256"]),
            "n_external_code_files": len(lock["locked_external_code_sha256"]),
            "n_frozen_datasets": len(lock["locked_frozen_datasets_sha256"]),
            "n_dev_artifacts": len(lock["locked_dev_artifacts_sha256"]),
            "n_sanity_gates": lock["implementation_sanity_gates"]["n_gates"],
            "fresh_files_present_at_lock": lock["fresh_files_present_at_lock"],
            "test_parsed_at_load": lock["test_parsed_at_load"],
        }, indent=2))
        return 0

    is_dev = bool(args.dev or args.mode == "dev")
    t_wall0 = time.perf_counter()

    if is_dev:
        seeds = list(DEV_SEEDS)
        print(f"[d435 --mode dev] Running {len(seeds)} dev seeds {seeds} with {args.workers} workers (test_parsed_at_load=False)...", flush=True)
        with ProcessPoolExecutor(max_workers=int(args.workers)) as ex:
            per_seed = list(ex.map(_worker_eval, [(s, s == seeds[0]) for s in seeds]))
        ear_wt2 = get_frozen_wt2_ear_mouth()
        outlier_43428 = eval_d434_outlier_43428_cure(ear_wt2)
        prim, sec = _summarize_cohort(per_seed)
        rungs, _ = _aggregate_all_rungs(per_seed, outlier_43428)

        probe_e_dev = verify_probe_e_isolated_subprocess(
            DEV_SEEDS[0],
            expected_top1=float(per_seed[0]["S4_6_ProbeE_45deg_And_Guard"]["detached"]["arms"]["s4_detached_body"]["top1"]),
            out_path=_PKG_DIR / "artifacts" / "probe_e_isolated_dev.json",
        )
        parity_dev = verify_py_vs_pyo_parity(
            DEV_SEEDS[0],
            out_path=_PKG_DIR / "artifacts" / "py_pyo_parity_dev.json",
            pooled_seed_rec=per_seed[0],
        )
        disjoint = run_disjointness_audit()
        (_PKG_DIR / "artifacts" / "seed_disjointness.json").write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")
        gates_dev = _evaluate_sanity_gates(per_seed, rungs, disjoint, parity_dev, probe_e_dev, outlier_43428)

        dev_out = {
            "mode": "dev",
            "study_id": "d435_stage_s4_closed_loop_unified_living_mind",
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

        disjoint = run_disjointness_audit()
        (_PKG_DIR / "artifacts" / "seed_disjointness.json").write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

        print(json.dumps({
            "mode": "dev",
            "wall_time_s": dev_out["wall_time_s"],
            "disjoint_and_purity_clean": disjoint["clean"],
            "py_pyo_dev_parity": parity_dev["identical"],
            "pooled_vs_parity_exact": parity_dev["pooled_vs_parity_exact"],
            "probe_e_isolated_dev_passed": probe_e_dev["passed"],
            "outlier_43428_cured": outlier_43428["cured_7_to_0"],
            "sanity_gates_dev": f"{gates_dev['n_passed']}/{gates_dev['n_total']}",
            "failed_gates_dev": {k: v for k, v in gates_dev["gates"].items() if not v["passed"]},
            "primary_means_dev": {k: {"mean": v["mean_diff"], "W_T_L": f"{v['wins']}/{v['ties']}/{v['losses']}"} for k, v in prim.items()},
            "secondary_means_dev": {k: {"mean": v["mean_diff"], "W_T_L": f"{v['wins']}/{v['ties']}/{v['losses']}"} for k, v in sec.items()},
        }, indent=2))
        return 0 if (disjoint["clean"] and parity_dev["identical"] and gates_dev["all_passed"]) else 1

    # --- CONFIRMATORY FRESH MODE (n = 20 fresh seeds 43511..43530) ---
    lock_ver = verify_prereg_lock()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Pre-confirmatory purity/disjointness audit failed: {disjoint}")
    dp_chk = dp_wilcoxon_unit_check()
    body_chk = verify_all_stage_s4_body_invariants()

    seeds = list(FRESH_SEEDS)
    print(f"[d435 --mode fresh] PREREG_LOCK verified ({lock_ver['n_total_locked_verified']} files ALL MATCH). Running {len(seeds)} fresh seeds with {args.workers} workers...", flush=True)
    with ProcessPoolExecutor(max_workers=int(args.workers)) as ex:
        per_seed = list(ex.map(_worker_eval, [(s, s == seeds[0]) for s in seeds]))

    ear_wt2 = get_frozen_wt2_ear_mouth()
    outlier_43428 = eval_d434_outlier_43428_cure(ear_wt2)
    prim, sec = _summarize_cohort(per_seed)
    rungs, permanent_ledger = _aggregate_all_rungs(per_seed, outlier_43428)

    probe_e_fresh = verify_probe_e_isolated_subprocess(
        FRESH_SEEDS[0],
        expected_top1=float(per_seed[0]["S4_6_ProbeE_45deg_And_Guard"]["detached"]["arms"]["s4_detached_body"]["top1"]),
        out_path=_PKG_DIR / "artifacts" / "probe_e_isolated_fresh.json",
    )
    parity_fresh = verify_py_vs_pyo_parity(
        FRESH_SEEDS[0],
        out_path=_PKG_DIR / "artifacts" / "py_pyo_parity.json",
        pooled_seed_rec=per_seed[0],
    )
    gates = _evaluate_sanity_gates(per_seed, rungs, disjoint, parity_fresh, probe_e_fresh, outlier_43428)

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
        "study_id": "d435_stage_s4_closed_loop_unified_living_mind",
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
    (_PKG_DIR / "results_d435.json").write_text(json.dumps(results_obj, indent=2) + "\n", encoding="utf-8")

    audit_extract = {k: v for k, v in results_obj.items() if k != "per_seed"}
    (_PKG_DIR / "audit_extract.json").write_text(json.dumps(audit_extract, indent=2) + "\n", encoding="utf-8")

    permanent_ledger["prereg_lock_sha256"] = lock_ver["prereg_lock_sha256"]
    permanent_ledger["verdict"] = verdict
    (_PKG_DIR / "stage_s4_baseline_ledger.json").write_text(json.dumps(permanent_ledger, indent=2) + "\n", encoding="utf-8")

    from generate_report import render_report_from_files  # noqa: E402
    render_report_from_files(_PKG_DIR)

    print(json.dumps({
        "verdict": verdict,
        "wall_time_s": wall_s,
        "n_primary_confirmed": f"{n_prim_conf}/{len(PRIMARY_CONTRASTS)}",
        "n_secondary_confirmed_directional": f"{n_sec_dir}/{len(SECONDARY_CONTRASTS)}",
        "n_secondary_significant_reversals": n_sec_rev,
        "sanity_gates": f"{gates['n_passed']}/{gates['n_total']}",
        "failed_gates": [k for k, v in gates["gates"].items() if not v["passed"]],
        "prereg_lock_verified": lock_ver["verified"],
        "py_pyo_fresh_identical": parity_fresh["identical"],
        "probe_e_isolated_passed": probe_e_fresh["passed"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
