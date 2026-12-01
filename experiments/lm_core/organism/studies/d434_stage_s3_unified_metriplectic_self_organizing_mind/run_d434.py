"""
Stage S3 (`d434_stage_s3_unified_metriplectic_self_organizing_mind`) Runner,
Pre-Fresh Cryptographic Locker, Permanent Stage S3 Ledger Exporter, Isolated `Probe E`
Verifier, and Determinism Auditor (`run_d434.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy — ZERO `scipy`, ZERO `pickle`,
ZERO bare `assert`s, ZERO dead-code sanity gates, single-threaded BLAS/OpenMP, max `<= 4` workers!).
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
_D433_LEDGER_PATH = _PKG_DIR.parent / "d433_stage_s1b_s2_metriplectic_dual_task_nonabelian" / "stage_s2_baseline_ledger.json"
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402

from check_seed_disjointness import run_disjointness_audit  # noqa: E402
from d434_body import S3BodyConfig, verify_all_stage_s3_body_invariants  # noqa: E402
from d434_data import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FROZEN_DATASET_FILES,
    _require,
    file_sha256,
    load_wikitext2_fullvocab_dataset,
    verify_all_frozen_dataset_digests,
)
from d434_probes import (  # noqa: E402
    D434Config,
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
    "d434_data.py",
    "d434_body.py",
    "d434_probes.py",
    "check_seed_disjointness.py",
    "run_d434.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
    "artifacts/probe_e_isolated_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d434.json",
    "audit_extract.json",
    "stage_s3_baseline_ledger.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
    "artifacts/probe_e_isolated_fresh.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "runtime_metrics",
    "elapsed_s",
    "ear_atlas_build_s",
    "s34_median_insert_ms",
    "s3_sym_median_insert_ms",
    "timestamp",
    "timestamp_utc",
    "wall_time_s",
    "created_at",
})

# Single source of truth for EVERY non-tautological sanity gate (exact 1-to-1 match with PREREG_LOCK.json!)
SANITY_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene_check", "== 0"),
    ("zero_argmax_in_d434_body", "physical_law_check", "== 0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene_check", "== True"),
    ("live_zero_scipy_ml_autograd_pickle", "hygiene_check", "== True"),
    ("py_vs_pyo_bit_exact", "hygiene_check", "== True"),
    ("decoupled_gap_max_residual_power_lt", "physical_law_check", "< 0.05"),
    ("probe_c_discovered_filler_f1_ge", "unsupervised_discovery_check", ">= 0.99"),
    ("probe_c_o64_max_orth_err_lt", "numerical_identity", "< 1e-11"),
    ("probe_c_abelian_max_commutator_lt", "numerical_identity", "< 1e-11"),
    ("probe_c_o64_min_commutator_gt", "physical_law_check", "> 1.0"),
    ("probe_c_noether_norm_err_lt", "physical_law_check", "< 1e-12"),
    ("probe_c_outer_slot_filler_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("probe_c_non_bypass_k_mutation_min_drop_gt", "anti_bypass_check", "> 0.50"),
    ("probe_c_op_commit_zero_lit_exact_zero", "implementation_sanity", "== 0.0"),
    ("probe_b_discovered_binding_op_f1_ge", "unsupervised_discovery_check", ">= 0.99"),
    ("probe_b_outer_slot_filler_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("probe_b_initial_encoding_zero_lit_exact_zero", "implementation_sanity", "== 0.0"),
    ("probe_b_s0b_nogate_lag128_fast_bank_full_pct_ge", "saturation_check", ">= 95.0"),
    ("s33_m26_monotone_legal_all_seeds", "physical_law_check", "== True"),
    ("s33_m26_jacobi_noether_rate_err_lt", "physical_law_check", "< 1e-12"),
    ("s33_m26_abs_chirality_min_gt", "physical_law_check", "> 0.9999"),
    ("s33_equivariance_tau_clean_minus_heavy_min_gt", "physical_law_check", "> 0.50"),
    ("s33_equivariance_non_bypass_k_mutation_min_drop_gt", "anti_bypass_check", "> 0.50"),
    ("probe_a_non_bypass_k_mutation_strict_mrr_min_diff_gt", "anti_bypass_check", "> 0.05"),
    ("probe_a_direct_oracle_exceeds_live_c0_strict_mrr_mean_gt", "anti_bypass_check", "> 0.005"),
    ("probe_a_sym_self_alignment_cos_kv_gt", "physical_law_check", "> 0.99"),
    ("probe_a_cross_seed_oov_overlap_exact_zero", "design_independence_check", "== 0.0"),
    ("probe_a_anchor_drift_exact_zero", "implementation_sanity", "== 0.0"),
    ("sym_metric_w_inv_sqrt_identity_err_lt", "numerical_identity", "< 1e-11"),
    ("s34_tight_m64_uncond_bg_mean_starved_rares_le", "physical_law_check", "<= 0.25"),
    ("s35_const_h1_rivalry_monotonic_and_span", "physical_law_check", "== True"),
    ("probe_d_max_prob_norm_err_every_batch_lt", "numerical_identity", "< 1e-9"),
    ("probe_d_r_flat_orth_err_lt", "numerical_identity", "< 1e-12"),
    ("r3_byte_kill_restart_max_diff_exact_zero", "implementation_sanity", "== 0.0"),
    ("r3_1bit_tamper_rejected_all_seeds", "implementation_sanity", "== True"),
    ("probe_e_isolated_subprocess_empty_lang_cache", "detachment_check", "== True"),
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
    return evaluate_single_seed(int(seed), D434Config(), run_unit_checks=bool(run_uc))


def verify_probe_e_isolated_subprocess(
    seed: int,
    *,
    expected_top1: float,
    out_path: Path,
) -> dict[str, Any]:
    """Verify `Probe E` (`eval_s36_probe_e_detached_only`) in a fresh subprocess with `_FROZEN_EAR_MOUTH_CACHE == {}`."""
    code = "\n".join([
        "import json, sys",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "import d434_data",
        "from d434_probes import D434Config, eval_s36_probe_e_detached_only",
        f"res = eval_s36_probe_e_detached_only({int(seed)}, D434Config())",
        "print(json.dumps({",
        "  'cache_empty': len(d434_data._FROZEN_EAR_MOUTH_CACHE) == 0,",
        "  'top1': res['arms']['s3_detached_body']['top1'],",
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
        iso["cache_empty"]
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
    """Cryptographically lock ALL `d434` scripts, read-only external modules, frozen datasets, and dev artifacts BEFORE fresh runs."""
    fresh_present = _scan_existing_fresh_files()
    _require(len(fresh_present) == 0, f"Refusing to lock: fresh files already exist: {fresh_present}")
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), f"PREREG_LOCK.json already exists at {lock_path}")

    dp_chk = dp_wilcoxon_unit_check()
    body_chk = verify_all_stage_s3_body_invariants()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & purity audit failed before locking: {disjoint}")

    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

    frozen_dataset_hashes = verify_all_frozen_dataset_digests()
    wt_prov = load_wikitext2_fullvocab_dataset(min_count=D434Config().wt2_min_count, include_test=False)["provenance"]
    _require(wt_prov["test_parsed_at_load"] is False, "WT2 test was parsed at lock!")

    code_hashes: dict[str, str] = {}
    for rel in LOCKED_CODE_FILES:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required d434 file for PREREG_LOCK: {rel}")
        code_hashes[rel] = file_sha256(p)

    ext_code_hashes: dict[str, dict[str, str]] = {}
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        _require(ext_path.is_file(), f"Missing read-only external module for PREREG_LOCK: {ext_path}")
        ext_code_hashes[label] = _portable_path_entry(ext_path)
    _require(_D433_LEDGER_PATH.is_file(), f"Missing d433 baseline reference: {_D433_LEDGER_PATH}")
    ext_code_hashes["d433_stage_s2_baseline_ledger.json"] = _portable_path_entry(_D433_LEDGER_PATH)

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
        "study_id": "d434_stage_s3_unified_metriplectic_self_organizing_mind",
        "schema_version": "d434_stage_s3_prereg_v1",
        "locked_at_utc": _utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "fresh_files_present_at_lock": fresh_present,
        "test_parsed_at_load": False,
        "wt2_test_sequential_look_count": 8,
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
            "d434_cfg": dataclasses.asdict(D434Config()),
            "body_cfg_default": dataclasses.asdict(S3BodyConfig()),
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
            "classification_note": (
                f"{len(SANITY_GATE_SPECS)} algebraically non-tautological physical-law, zero-bypass, "
                "unsupervised-discovery, Module 26 Noether/chiral, and hygiene checks (ZERO dead-code counters!)"
            ),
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
        "n_d434_code_files": len(lock.get("locked_code_sha256", {})),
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
    script = str(_PKG_DIR / "run_d434.py")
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
    # --- S3-1 (Probe C: Raw-Stream Haar SO(64) Zero-Oracle Composition + 90% Fillers) ---
    pc_arms = (
        "s3_self_discovered_o64",
        "dof_matched_commuting_abelian",
        "d433_su2_tiled_ansatz",
        "s3_raw_ungated_no_filler_snap",
        "unfac_owg",
    )
    s31_per_depth: dict[str, Any] = {}
    for dep_k in per_seed[0]["S3_1_ProbeC"]["per_depth"].keys():
        row_d: dict[str, Any] = {
            "depth": int(per_seed[0]["S3_1_ProbeC"]["per_depth"][dep_k]["depth"]),
            "stream_len": int(per_seed[0]["S3_1_ProbeC"]["per_depth"][dep_k]["stream_len"]),
            "filler_fraction": float(per_seed[0]["S3_1_ProbeC"]["per_depth"][dep_k]["filler_fraction"]),
            "total_minimal_pairs": int(sum(r["S3_1_ProbeC"]["per_depth"][dep_k]["n_minimal_pairs"] for r in per_seed)),
            "kmut_comp_acc_mean": round(float(np.mean([r["S3_1_ProbeC"]["per_depth"][dep_k]["kmut_comp_acc"] for r in per_seed])), 6),
        }
        for arm in pc_arms:
            row_d[arm] = {
                "comp_acc_mean": round(float(np.mean([r["S3_1_ProbeC"]["per_depth"][dep_k][arm]["comp_acc"] for r in per_seed])), 6),
                "qin_filler_acc_mean": round(float(np.mean([r["S3_1_ProbeC"]["per_depth"][dep_k][arm]["qin_filler_acc"] for r in per_seed])), 6),
                "dual_task_joint_mean": round(float(np.mean([r["S3_1_ProbeC"]["per_depth"][dep_k][arm]["dual_task_joint"] for r in per_seed])), 6),
            }
        s31_per_depth[dep_k] = row_d

    s31_summary = {
        "discovered_op_f1_mean": round(float(np.mean([r["S3_1_ProbeC"]["discovered_op_f1"] for r in per_seed])), 6),
        "discovered_filler_f1_mean": round(float(np.mean([r["S3_1_ProbeC"]["discovered_filler_f1"] for r in per_seed])), 6),
        "discovered_filler_f1_min": round(float(min(r["S3_1_ProbeC"]["discovered_filler_f1"] for r in per_seed)), 6),
        "single_hop_test_cos_mean": {
            k: round(float(np.mean([r["S3_1_ProbeC"]["single_hop_test_cos"][k] for r in per_seed])), 6)
            for k in ("s3_o64", "ab_rot", "su2_tiled")
        },
        "mean_multidepth_comp_acc": {
            arm: round(float(np.mean([r["S3_1_ProbeC"]["mean_multidepth_comp_acc"][arm] for r in per_seed])), 6) for arm in pc_arms
        },
        "mean_multidepth_qin_acc": {
            arm: round(float(np.mean([r["S3_1_ProbeC"]["mean_multidepth_qin_acc"][arm] for r in per_seed])), 6) for arm in pc_arms
        },
        "mean_multidepth_dual_task_joint": {
            arm: round(float(np.mean([r["S3_1_ProbeC"]["mean_multidepth_dual_task_joint"][arm] for r in per_seed])), 6) for arm in pc_arms
        },
        "kmut_non_bypass_comp_acc_mean": round(float(np.mean([r["S3_1_ProbeC"]["kmut_non_bypass_comp_acc"] for r in per_seed])), 6),
        "kmut_non_bypass_drop_min": round(float(min(r["S3_1_ProbeC"]["kmut_non_bypass_drop"] for r in per_seed)), 6),
        "abelian_max_commutator_max": float(max(r["S3_1_ProbeC"]["invariants"]["abelian_max_commutator_fro"] for r in per_seed)),
        "o64_min_commutator_min": float(min(r["S3_1_ProbeC"]["invariants"]["o64_min_commutator_fro"] for r in per_seed)),
        "max_noether_norm_err": float(max(r["S3_1_ProbeC"]["invariants"]["max_noether_norm_err"] for r in per_seed)),
        "outer_slot_filler_drift_max": float(max(r["S3_1_ProbeC"]["invariants"]["outer_slot_filler_drift_max"] for r in per_seed)),
        "per_depth": s31_per_depth,
    }

    # --- S3-2 (Probe B: Zero-Oracle Curvature-Gated Dual-Task) ---
    pb_arms = (
        "s3_curvature_gated_12_12",
        "s1_unfac_m24_no_gate",
        "unfac_m24_oracle_write_gate",
        "s0b_m12_no_gate",
        "s2_endog_freq_heuristic",
        "query_cond_bigram_cache",
    )
    s32_per_lag: dict[str, Any] = {}
    for lag_k in per_seed[0]["S3_2_ProbeB"]["per_lag"].keys():
        row_l: dict[str, Any] = {
            "lag": int(per_seed[0]["S3_2_ProbeB"]["per_lag"][lag_k]["lag"]),
            "total_trials": int(sum(r["S3_2_ProbeB"]["per_lag"][lag_k]["n_trials"] for r in per_seed)),
        }
        for arm in pb_arms:
            row_l[arm] = {
                "fact_top1_mean": round(float(np.mean([r["S3_2_ProbeB"]["per_lag"][lag_k][arm]["fact_top1"] for r in per_seed])), 6),
                "qin_top1_48_mean": round(float(np.mean([r["S3_2_ProbeB"]["per_lag"][lag_k][arm]["qin_top1_48"] for r in per_seed])), 6),
                "qin_cos_mean": round(float(np.mean([r["S3_2_ProbeB"]["per_lag"][lag_k][arm]["qin_cos"] for r in per_seed])), 4),
                "dual_joint_mean": round(float(np.mean([r["S3_2_ProbeB"]["per_lag"][lag_k][arm]["dual_joint_mean"] for r in per_seed])), 6),
                "dual_joint_sd": round(float(np.std([r["S3_2_ProbeB"]["per_lag"][lag_k][arm]["dual_joint_mean"] for r in per_seed], ddof=1)), 6) if len(per_seed) > 1 else 0.0,
                "outer_writes_mean": round(float(np.mean([r["S3_2_ProbeB"]["per_lag"][lag_k][arm]["outer_writes_mean"] for r in per_seed])), 2),
                "max_outer_drift": round(float(max(r["S3_2_ProbeB"]["per_lag"][lag_k][arm]["max_outer_drift"] for r in per_seed)), 6),
            }
        s32_per_lag[lag_k] = row_l
    s32_summary = {
        "m_fast": int(per_seed[0]["S3_2_ProbeB"]["m_fast"]),
        "m_outer": int(per_seed[0]["S3_2_ProbeB"]["m_outer"]),
        "discovered_binding_op_f1_mean": round(float(np.mean([r["S3_2_ProbeB"]["discovered_binding_op_f1"] for r in per_seed])), 6),
        "discovered_binding_op_f1_min": round(float(min(r["S3_2_ProbeB"]["discovered_binding_op_f1"] for r in per_seed)), 6),
        "outer_slot_filler_drift_max_all_seeds": float(max(r["S3_2_ProbeB"]["invariants"]["outer_slot_filler_drift_max"] for r in per_seed)),
        "initial_encoding_zero_lit_rate_max": float(max(r["S3_2_ProbeB"]["invariants"]["initial_encoding_zero_lit_rate"] for r in per_seed)),
        "per_lag": s32_per_lag,
    }

    # --- S3-3 (Module 26 Co-Evolution + Verifier-Free Equivariance Trust tau_s) ---
    tau_diffs = [float(r["S3_3_MetriplecticAndEquivariance"]["part_b_equivariance_trust"]["tau_clean_minus_tau_heavy"]) for r in per_seed]
    tau_summary = summarize_paired_diffs(tau_diffs, "positive") if len(per_seed) >= 2 else None
    n_left_chiral = sum(1 for r in per_seed if float(r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["chi_final"]) > 0.9999)
    n_right_chiral = sum(1 for r in per_seed if float(r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["chi_final"]) < -0.9999)
    s33_summary = {
        "part_a_m26": {
            "n_monotone_legal": int(sum(1 for r in per_seed if r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["monotone_legal"])),
            "min_delta_C_uni_min": float(min(r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["min_delta_C_uni"] for r in per_seed)),
            "max_jacobi_noether_rate_err": float(max(r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["jacobi_noether_rate_err"] for r in per_seed)),
            "max_finite_ham_invariance_err": float(max(r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["finite_ham_invariance_err"] for r in per_seed)),
            "min_abs_chi_final": round(float(min(r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["abs_chi_final"] for r in per_seed)), 8),
            "n_su2_L_crystals": int(n_left_chiral),
            "n_su2_R_crystals": int(n_right_chiral),
            "C_uni_gain_mean": round(float(np.mean([r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["C_uni_gain"] for r in per_seed])), 6),
            "d7_crystallized_su2_acc_mean": round(float(np.mean([r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["d7_crystallized_su2_order_sep_acc"] for r in per_seed])), 6),
            "d7_commuting_cartan_acc_mean": round(float(np.mean([r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["d7_commuting_cartan_order_sep_acc"] for r in per_seed])), 6),
            "d7_kmut_non_bypass_acc_mean": round(float(np.mean([r["S3_3_MetriplecticAndEquivariance"]["part_a_m26_coevolution"]["d7_kmut_non_bypass_acc"] for r in per_seed])), 6),
        },
        "part_b_equivariance": {
            "tau_clean_mean": round(float(np.mean([r["S3_3_MetriplecticAndEquivariance"]["part_b_equivariance_trust"]["tau_clean"] for r in per_seed])), 6),
            "tau_moderate_mean": round(float(np.mean([r["S3_3_MetriplecticAndEquivariance"]["part_b_equivariance_trust"]["tau_moderate"] for r in per_seed])), 6),
            "tau_heavy_mean": round(float(np.mean([r["S3_3_MetriplecticAndEquivariance"]["part_b_equivariance_trust"]["tau_heavy"] for r in per_seed])), 6),
            "tau_clean_minus_heavy_min": round(float(min(tau_diffs)), 6),
            "tau_clean_minus_heavy_summary": tau_summary,
            "n_inconsistent_filtered_mean": round(float(np.mean([r["S3_3_MetriplecticAndEquivariance"]["part_b_equivariance_trust"]["n_inconsistent_filtered"] for r in per_seed])), 2),
            "kmut_non_bypass_drop_min": round(float(min(r["S3_3_MetriplecticAndEquivariance"]["part_b_equivariance_trust"]["kmut_non_bypass_drop"] for r in per_seed)), 6),
            "arms": {
                arm: {
                    "traj_top1_mean": round(float(np.mean([r["S3_3_MetriplecticAndEquivariance"]["part_b_equivariance_trust"]["arms"][arm]["traj_top1"] for r in per_seed])), 6),
                    "traj_top1_sd": round(float(np.std([r["S3_3_MetriplecticAndEquivariance"]["part_b_equivariance_trust"]["arms"][arm]["traj_top1"] for r in per_seed], ddof=1)), 6) if len(per_seed) > 1 else 0.0,
                }
                for arm in ("s3_equivariance_weighted_live_c0", "s3_uniform_unweighted_live_c0", "s3_random_sector_pick_live_c0", "s3_equiv_kmut_non_bypass")
            },
        },
    }

    # --- S3-4 (Probe A + Tight M = 64) ---
    s34_all_oovs = [w for r in per_seed for w in r["S3_4_ProbeA_And_TightM64"]["probe_a"]["chosen_words"]]
    s34_unique_oovs = len(set(s34_all_oovs))
    s34_overlap_pct = round(100.0 * float(len(s34_all_oovs) - s34_unique_oovs) / float(max(len(s34_all_oovs), 1)), 6)
    pa_arms_agg: dict[str, Any] = {}
    for arm in ("s3_uncond_bg_hbar_sym_live_c0", "s0_asym_cc_90_live_c0", "d433_blind_fixed_bg_hbar_sym_live_c0", "unwhitened_live_c0", "s0_nocc_90_live_c0"):
        pa_arms_agg[arm] = {
            "strict_vs_anchors_mrr_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["strict_vs_anchors"]["mrr"] for r in per_seed])), 6),
            "strict_vs_anchors_top1_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["strict_vs_anchors"]["top1"] for r in per_seed])), 6),
            "strict_vs_anchors_top5_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["strict_vs_anchors"]["top5"] for r in per_seed])), 6),
            "oov64_top1_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["oov64"]["top1"] for r in per_seed])), 6),
            "mean_cos_K_V_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["mean_cos_K_V"] for r in per_seed])), 6),
            "n_active_regs_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["n_active_regs"] for r in per_seed])), 2),
            "max_h_bar_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"][arm]["audit"].get("max_h_bar_seen", 0.0) for r in per_seed])), 4),
        }
    pa_arms_agg["direct_oracle_strict_ceiling"] = {
        "strict_vs_anchors_mrr_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"]["direct_oracle_strict_ceiling"]["strict_vs_anchors_mrr"] for r in per_seed])), 6),
        "strict_vs_anchors_top1_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"]["direct_oracle_strict_ceiling"]["strict_vs_anchors_top1"] for r in per_seed])), 6),
        "oov64_top1_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["probe_a"]["arms"]["direct_oracle_strict_ceiling"]["oov64_top1"] for r in per_seed])), 6),
    }
    tight_arms_agg: dict[str, Any] = {}
    for arm in ("s3_uncond_bg_hbar_sym", "d433_blind_fixed_bg_hbar_sym", "s0_asym_cc", "s3_uncond_bg_hbar_unw"):
        tight_arms_agg[arm] = {
            "all_top1_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["all"]["top1"] for r in per_seed])), 6),
            "all_top1_sd": round(float(np.std([r["S3_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["all"]["top1"] for r in per_seed], ddof=1)), 6) if len(per_seed) > 1 else 0.0,
            "hub_top1_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["hub_subset"]["top1"] for r in per_seed])), 6),
            "rare_top1_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["rare_subset"]["top1"] for r in per_seed])), 6),
            "rare_starved_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["rare_starved_bank_full"] for r in per_seed])), 2),
            "max_h_bar_mean": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["tight_m64"]["arms"][arm]["max_h_bar"] for r in per_seed])), 4),
        }
    s34_summary = {
        "probe_a": {
            "vocab_size_frozen": int(per_seed[0]["S3_4_ProbeA_And_TightM64"]["probe_a"]["vocab_size_frozen"]),
            "full_retrieval_pool_size": int(per_seed[0]["S3_4_ProbeA_And_TightM64"]["probe_a"]["full_retrieval_pool_size"]),
            "total_oov_draws": int(len(s34_all_oovs)),
            "unique_oovs": int(s34_unique_oovs),
            "cross_seed_oov_overlap_pct": float(s34_overlap_pct),
            "total_eval_queries": int(sum(r["S3_4_ProbeA_And_TightM64"]["probe_a"]["n_eval_queries"] for r in per_seed)),
            "min_k_mutation_strict_mrr_diff": round(float(min(r["S3_4_ProbeA_And_TightM64"]["invariants"]["non_bypass_k_mutation_strict_mrr_diff"] for r in per_seed)), 6),
            "mean_oracle_minus_live_strict_mrr": round(float(np.mean([r["S3_4_ProbeA_And_TightM64"]["invariants"]["oracle_minus_live_strict_mrr"] for r in per_seed])), 6),
            "n_seeds_s3_hbar_ge_092": int(sum(1 for r in per_seed if float(r["S3_4_ProbeA_And_TightM64"]["invariants"]["s3_probe_a_max_h_bar"]) >= 0.92)),
            "anchor_drift_max": float(max(r["S3_4_ProbeA_And_TightM64"]["invariants"]["anchor_drift_exact"] for r in per_seed)),
            "r3_oov_kill_restart_max_diff": float(max(r["S3_4_ProbeA_And_TightM64"]["invariants"]["r3_oov_kill_restart_diff"] for r in per_seed)),
            "arms": pa_arms_agg,
        },
        "tight_m64": {
            "n_registers_tight": int(per_seed[0]["S3_4_ProbeA_And_TightM64"]["tight_m64"]["n_registers_tight"]),
            "arms": tight_arms_agg,
        },
    }

    # --- S3-5 (Constant-h_1 = 0.65 Adaptive Settling + Real WT-2 Probe D) ---
    delta_keys = [f"delta_{d_v:.2f}" for d_v in D434Config().s35_delta_grid]
    sweep_agg: dict[str, Any] = {}
    mean_ticks_seq: list[float] = []
    for dk in delta_keys:
        mt = float(np.mean([r["S3_5_ConstH1_And_ProbeD"]["const_h1_adaptive_settling"]["sweep"][dk]["mean_ticks"] for r in per_seed]))
        mean_ticks_seq.append(mt)
        sweep_agg[dk] = {
            "h1": float(per_seed[0]["S3_5_ConstH1_And_ProbeD"]["const_h1_adaptive_settling"]["sweep"][dk]["h1"]),
            "h2": float(per_seed[0]["S3_5_ConstH1_And_ProbeD"]["const_h1_adaptive_settling"]["sweep"][dk]["h2"]),
            "delta": float(per_seed[0]["S3_5_ConstH1_And_ProbeD"]["const_h1_adaptive_settling"]["sweep"][dk]["delta"]),
            "g1_eff": float(per_seed[0]["S3_5_ConstH1_And_ProbeD"]["const_h1_adaptive_settling"]["sweep"][dk]["g1_eff"]),
            "mean_ticks": round(mt, 4),
            "sd_ticks": round(float(np.std([r["S3_5_ConstH1_And_ProbeD"]["const_h1_adaptive_settling"]["sweep"][dk]["mean_ticks"] for r in per_seed], ddof=1)), 4) if len(per_seed) > 1 else 0.0,
            "top1_mean": round(float(np.mean([r["S3_5_ConstH1_And_ProbeD"]["const_h1_adaptive_settling"]["sweep"][dk]["top1"] for r in per_seed])), 6),
            "pct_single_lit_mean": round(float(np.mean([r["S3_5_ConstH1_And_ProbeD"]["const_h1_adaptive_settling"]["sweep"][dk]["pct_single_lit"] for r in per_seed])), 6),
        }
    strictly_monotonic = all(mean_ticks_seq[i + 1] > mean_ticks_seq[i] for i in range(len(mean_ticks_seq) - 1))
    rivalry_monotonic_and_span = bool(
        len(mean_ticks_seq) == 6
        and (
            mean_ticks_seq[5]
            > mean_ticks_seq[4]
            > mean_ticks_seq[3]
            > max(mean_ticks_seq[2], mean_ticks_seq[1], mean_ticks_seq[0])
        )
        and ((mean_ticks_seq[5] - mean_ticks_seq[0]) > 1.5)
    )

    pd_arms_agg: dict[str, Any] = {}
    strata_keys = list(per_seed[0]["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"]["mkn3_unigram_cache"].keys())
    for arm in per_seed[0]["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"].keys():
        pd_arms_agg[arm] = {}
        for st_nm in strata_keys:
            ns = np.array([float(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"][arm][st_nm]["n"]) for r in per_seed], dtype=np.float64)
            tot_n = max(float(np.sum(ns)), 1.0)
            tw_nll = float(np.sum([ns[i] * float(per_seed[i]["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"][arm][st_nm]["nll"]) for i in range(len(per_seed))]) / tot_n)
            tw_t1 = float(np.sum([ns[i] * float(per_seed[i]["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"][arm][st_nm]["top1"]) for i in range(len(per_seed))]) / tot_n)
            tw_t5 = float(np.sum([ns[i] * float(per_seed[i]["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"][arm][st_nm]["top5"]) for i in range(len(per_seed))]) / tot_n)
            tw_mrr = float(np.sum([ns[i] * float(per_seed[i]["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"][arm][st_nm]["mrr"]) for i in range(len(per_seed))]) / tot_n)
            pd_arms_agg[arm][st_nm] = {
                "total_positions": int(round(tot_n)),
                "tw_nll": round(tw_nll, 6),
                "tw_ppl": round(math.exp(tw_nll), 3),
                "tw_top1": round(tw_t1, 6),
                "tw_top5": round(tw_t5, 6),
                "tw_mrr": round(tw_mrr, 6),
            }

    def _debundled_shares(sym_base: str, no_osc_arm: str, live_arm: str) -> dict[str, Any]:
        b0 = float(pd_arms_agg[sym_base]["all"]["tw_nll"])
        b1 = float(pd_arms_agg[no_osc_arm]["all"]["tw_nll"])
        b2 = float(pd_arms_agg[live_arm]["all"]["tw_nll"])
        tot_g = max(b0 - b2, 1e-12)
        froz_g = b0 - b1
        live_g = b1 - b2
        return {
            "symbolic_tw_nll": round(b0, 6),
            "no_osc_tw_nll": round(b1, 6),
            "live_s3_tw_nll": round(b2, 6),
            "frozen_zero_nn_gain": round(froz_g, 6),
            "live_s3_osc_gain": round(live_g, 6),
            "frozen_zero_nn_share_pct": round(100.0 * froz_g / tot_g, 2),
            "live_s3_osc_share_pct": round(100.0 * live_g / tot_g, 2),
        }

    pd_strata_disclosures: dict[str, Any] = {}
    if len(per_seed) >= 2:
        for st_nm in strata_keys:
            nll_d = [float(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"]["no_osc_frozen_zero_nn_mix"][st_nm]["nll"]) - float(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"]["s3_80_0_70_uncond_bg_live_osc_mix"][st_nm]["nll"]) for r in per_seed]
            t1_d = [float(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"]["s3_80_0_70_uncond_bg_live_osc_mix"][st_nm]["top1"]) - float(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"]["no_osc_frozen_zero_nn_mix"][st_nm]["top1"]) for r in per_seed]
            t5_d = [float(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"]["s3_80_0_70_uncond_bg_live_osc_mix"][st_nm]["top5"]) - float(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"]["no_osc_frozen_zero_nn_mix"][st_nm]["top5"]) for r in per_seed]
            mrr_d = [float(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"]["s3_80_0_70_uncond_bg_live_osc_mix"][st_nm]["mrr"]) - float(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["arms"]["no_osc_frozen_zero_nn_mix"][st_nm]["mrr"]) for r in per_seed]
            pd_strata_disclosures[st_nm] = {
                "nll_gain": summarize_paired_diffs(nll_d, "positive"),
                "top1_gain": summarize_paired_diffs(t1_d, "positive"),
                "top5_gain": summarize_paired_diffs(t5_d, "positive"),
                "mrr_gain": summarize_paired_diffs(mrr_d, "positive"),
            }

    osc_rates: dict[str, Any] = {}
    for ok in ("s3_80_0_70_uncond_bg", "s0_80_70_asym_cc", "s0_80_70_nocc_sym"):
        tot_t = sum(int(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["oscillator_stats"][ok]["n_total_tokens"]) for r in per_seed)
        tot_q = sum(int(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["oscillator_stats"][ok]["n_episode_queries"]) for r in per_seed)
        tot_l = sum(int(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["oscillator_stats"][ok]["n_episode_lit_hits"]) for r in per_seed)
        osc_rates[ok] = {
            "total_tokens": int(tot_t),
            "total_queries": int(tot_q),
            "total_lit_hits": int(tot_l),
            "pct_all_tokens_lit": round(100.0 * float(tot_l) / float(max(tot_t, 1)), 2),
            "pct_queried_lit": round(100.0 * float(tot_l) / float(max(tot_q, 1)), 2),
        }

    s35_summary = {
        "const_h1_adaptive_settling": {
            "h1_fixed": float(D434Config().s35_const_h1),
            "rivalry_monotonic_and_span": bool(rivalry_monotonic_and_span),
            "strictly_monotonic_all_6": bool(strictly_monotonic),
            "sweep": sweep_agg,
        },
        "probe_d": {
            "n_chunks": int(len(per_seed)),
            "total_eval_positions": int(sum(r["S3_5_ConstH1_And_ProbeD"]["probe_d"]["n_eval_positions"] for r in per_seed)),
            "wt2_test_sequential_look_count": 8,
            "max_prob_norm_err": float(max(r["S3_5_ConstH1_And_ProbeD"]["invariants"]["probe_d_max_prob_norm_err"] for r in per_seed)),
            "r_flat_orth_err": float(max(r["S3_5_ConstH1_And_ProbeD"]["invariants"]["probe_d_r_flat_orth_err"] for r in per_seed)),
            "oscillator_firing_rates": osc_rates,
            "debundled_cache_shares": {
                "2scale_unicache": _debundled_shares("val_2scale_unicache", "no_osc_2scale_mix", "s3_live_osc_2scale_mix"),
                "uni_plus_bicache": _debundled_shares("val_uni_plus_bicache_ref", "no_osc_uni_plus_bicache_mix", "s3_live_osc_uni_plus_bicache_mix"),
            },
            "strata_disclosures": pd_strata_disclosures,
            "arms": pd_arms_agg,
        },
    }

    # --- S3-6 (Probe E Detached + Core BODY 45-deg Stress) ---
    s36_det_arms = {
        arm: {
            "top1_mean": round(float(np.mean([r["S3_6_ProbeE_45deg"]["detached"]["arms"][arm]["top1"] for r in per_seed])), 6),
            "mrr_mean": round(float(np.mean([r["S3_6_ProbeE_45deg"]["detached"]["arms"][arm]["mrr"] for r in per_seed])), 6),
            "mean_cos_mean": round(float(np.mean([r["S3_6_ProbeE_45deg"]["detached"]["arms"][arm]["mean_cos"] for r in per_seed])), 6),
        }
        for arm in per_seed[0]["S3_6_ProbeE_45deg"]["detached"]["arms"].keys()
    }
    s36_core_pairs = [tuple(p) for r in per_seed for p in r["S3_6_ProbeE_45deg"]["core_45deg"]["pair_word_ids"]]
    s36_core_arms = {
        arm: {
            "top1_mean": round(float(np.mean([r["S3_6_ProbeE_45deg"]["core_45deg"]["arms"][arm]["top1"] for r in per_seed])), 6),
            "mrr_mean": round(float(np.mean([r["S3_6_ProbeE_45deg"]["core_45deg"]["arms"][arm]["mrr"] for r in per_seed])), 6),
            "mean_cos_mean": round(float(np.mean([r["S3_6_ProbeE_45deg"]["core_45deg"]["arms"][arm]["mean_cos"] for r in per_seed])), 6),
        }
        for arm in per_seed[0]["S3_6_ProbeE_45deg"]["core_45deg"]["arms"].keys()
    }
    s36_summary = {
        "detached": {
            "n_clusters": int(per_seed[0]["S3_6_ProbeE_45deg"]["detached"]["n_clusters"]),
            "n_total_concepts": int(per_seed[0]["S3_6_ProbeE_45deg"]["detached"]["n_total_concepts"]),
            "r3_detached_max_diff": float(max(r["S3_6_ProbeE_45deg"]["detached"]["r3_detached_max_abs_diff"] for r in per_seed)),
            "mean_pct_single_lit_races": round(float(np.mean([r["S3_6_ProbeE_45deg"]["detached"]["body_audit_detached"]["pct_single_lit_races"] for r in per_seed])), 6),
            "set_a_minus_set_b_summary": summarize_paired_diffs([float(r["S3_6_ProbeE_45deg"]["detached"]["set_a_minus_set_b_top1"]) for r in per_seed], "positive") if len(per_seed) >= 2 else None,
            "arms": s36_det_arms,
        },
        "core_45deg": {
            "sigma_sphere": float(per_seed[0]["S3_6_ProbeE_45deg"]["core_45deg"]["sigma_sphere"]),
            "unique_pairs": int(len(set(s36_core_pairs))),
            "total_pair_draws": int(len(s36_core_pairs)),
            "core_minus_oracle_summary": summarize_paired_diffs([float(r["S3_6_ProbeE_45deg"]["core_45deg"]["signed_gap_vs_oracle_top1"]) for r in per_seed], "positive") if len(per_seed) >= 2 else None,
            "mean_pct_single_lit_races": round(float(np.mean([r["S3_6_ProbeE_45deg"]["core_45deg"]["body_audit_core"]["pct_single_lit_races"] for r in per_seed])), 6),
            "arms": s36_core_arms,
        },
    }

    rung_summaries = {
        "S3_1_ProbeC": s31_summary,
        "S3_2_ProbeB": s32_summary,
        "S3_3_MetriplecticAndEquivariance": s33_summary,
        "S3_4_ProbeA_And_TightM64": s34_summary,
        "S3_5_ConstH1_And_ProbeD": s35_summary,
        "S3_6_ProbeE_45deg": s36_summary,
    }
    permanent_ledger = {
        "schema_version": "unified_living_mind_stage_s3_ledger_v4",
        "stage": "S3_unified_metriplectic_self_organizing_mind",
        "study_id": "d434_stage_s3_unified_metriplectic_self_organizing_mind",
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
) -> dict[str, Any]:
    ast_a = disjoint["pure_physics_ast_audit"]
    live_a = disjoint["live_runtime_sys_modules"]

    max_gap_p = float(max(r["invariants"]["decoupled_gap_max_residual_power"] for r in per_seed))
    min_pc_f1 = float(min(r["invariants"]["probe_c_discovered_filler_f1"] for r in per_seed))
    max_pc_orth = float(max(r["invariants"]["probe_c_o64_max_orth_err"] for r in per_seed))
    max_pc_ab = float(max(r["invariants"]["probe_c_abelian_max_commutator"] for r in per_seed))
    min_pc_comm = float(min(r["invariants"]["probe_c_o64_min_commutator"] for r in per_seed))
    max_pc_noe = float(max(r["invariants"]["probe_c_noether_norm_err"] for r in per_seed))
    max_pc_drift = float(max(r["invariants"]["probe_c_outer_slot_filler_drift_max"] for r in per_seed))
    min_pc_kmut = float(min(r["invariants"]["probe_c_kmut_non_bypass_drop"] for r in per_seed))
    max_pc_zl = float(max(r["invariants"]["probe_c_op_commit_zero_lit_rate"] for r in per_seed))

    min_pb_f1 = float(min(r["invariants"]["probe_b_discovered_binding_op_f1"] for r in per_seed))
    max_pb_drift = float(max(r["invariants"]["probe_b_outer_slot_filler_drift_max"] for r in per_seed))
    max_pb_zl = float(max(r["invariants"]["probe_b_initial_encoding_zero_lit_rate"] for r in per_seed))
    mean_pb_full = float(np.mean([r["invariants"]["probe_b_s0b_nogate_lag128_pct_fast_bank_full"] for r in per_seed]))

    all_m26_mono = bool(all(r["invariants"]["s33_m26_monotone_legal"] for r in per_seed))
    max_m26_noe = float(max(r["invariants"]["s33_m26_jacobi_noether_rate_err"] for r in per_seed))
    min_m26_chi = float(min(r["invariants"]["s33_m26_abs_chi_final"] for r in per_seed))
    min_tau_diff = float(min(r["invariants"]["s33_tau_clean_minus_tau_heavy"] for r in per_seed))
    min_eq_kmut = float(min(r["invariants"]["s33_equiv_kmut_drop"] for r in per_seed))

    min_pa_kmut = float(min(r["invariants"]["probe_a_non_bypass_k_mutation_strict_mrr_diff"] for r in per_seed))
    mean_pa_or = float(np.mean([r["invariants"]["probe_a_oracle_minus_live_strict_mrr"] for r in per_seed]))
    min_pa_kv = float(min(r["invariants"]["probe_a_sym_mean_cos_K_V"] for r in per_seed))
    pa_ovlp = float(rung_summaries["S3_4_ProbeA_And_TightM64"]["probe_a"]["cross_seed_oov_overlap_pct"])
    max_pa_anc = float(max(r["invariants"]["probe_a_anchor_drift_exact"] for r in per_seed))
    max_w_err = float(max(r["invariants"]["sym_metric_w_inv_sqrt_identity_err"] for r in per_seed))
    mean_starved = float(np.mean([r["invariants"]["s34_tight_m64_starved_rares"] for r in per_seed]))

    s35_rivalry_mono = bool(rung_summaries["S3_5_ConstH1_And_ProbeD"]["const_h1_adaptive_settling"]["rivalry_monotonic_and_span"])
    max_prob_err = float(max(r["invariants"]["probe_d_max_prob_norm_err"] for r in per_seed))
    max_rflat_err = float(max(r["invariants"]["probe_d_r_flat_orth_err"] for r in per_seed))
    max_r3 = float(max(r["invariants"]["r3_byte_kill_restart_max_diff"] for r in per_seed))
    all_tamper = bool(all(r["invariants"]["r3_1bit_tamper_rejected"] for r in per_seed))

    eval_map: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(ast_a["bare_assert_files"]), len(ast_a["bare_assert_files"]) == 0),
        "zero_argmax_in_d434_body": (len(ast_a["d434_body_argmax_hits"]), len(ast_a["d434_body_argmax_hits"]) == 0),
        "pure_physics_ast_clean_all_executed_files": (bool(ast_a["clean"]), bool(ast_a["clean"])),
        "live_zero_scipy_ml_autograd_pickle": (bool(live_a["zero_scipy_ml_autograd_pickle_confirmed"]), bool(live_a["zero_scipy_ml_autograd_pickle_confirmed"])),
        "py_vs_pyo_bit_exact": (
            bool(parity_report["identical"] and (parity_report["pooled_vs_parity_exact"] in (True, None))),
            bool(parity_report["identical"] and (parity_report["pooled_vs_parity_exact"] in (True, None))),
        ),
        "decoupled_gap_max_residual_power_lt": (float(f"{max_gap_p:.6e}"), max_gap_p < 0.05),
        "probe_c_discovered_filler_f1_ge": (round(min_pc_f1, 6), min_pc_f1 >= 0.99),
        "probe_c_o64_max_orth_err_lt": (float(f"{max_pc_orth:.3e}"), max_pc_orth < 1e-11),
        "probe_c_abelian_max_commutator_lt": (float(f"{max_pc_ab:.3e}"), max_pc_ab < 1e-11),
        "probe_c_o64_min_commutator_gt": (round(min_pc_comm, 6), min_pc_comm > 1.0),
        "probe_c_noether_norm_err_lt": (float(f"{max_pc_noe:.3e}"), max_pc_noe < 1e-12),
        "probe_c_outer_slot_filler_drift_exact_zero": (max_pc_drift, max_pc_drift == 0.0),
        "probe_c_non_bypass_k_mutation_min_drop_gt": (round(min_pc_kmut, 6), min_pc_kmut > 0.50),
        "probe_c_op_commit_zero_lit_exact_zero": (max_pc_zl, max_pc_zl == 0.0),
        "probe_b_discovered_binding_op_f1_ge": (round(min_pb_f1, 6), min_pb_f1 >= 0.99),
        "probe_b_outer_slot_filler_drift_exact_zero": (max_pb_drift, max_pb_drift == 0.0),
        "probe_b_initial_encoding_zero_lit_exact_zero": (max_pb_zl, max_pb_zl == 0.0),
        "probe_b_s0b_nogate_lag128_fast_bank_full_pct_ge": (round(mean_pb_full, 2), mean_pb_full >= 95.0),
        "s33_m26_monotone_legal_all_seeds": (all_m26_mono, all_m26_mono),
        "s33_m26_jacobi_noether_rate_err_lt": (float(f"{max_m26_noe:.3e}"), max_m26_noe < 1e-12),
        "s33_m26_abs_chirality_min_gt": (round(min_m26_chi, 8), min_m26_chi > 0.9999),
        "s33_equivariance_tau_clean_minus_heavy_min_gt": (round(min_tau_diff, 6), min_tau_diff > 0.50),
        "s33_equivariance_non_bypass_k_mutation_min_drop_gt": (round(min_eq_kmut, 6), min_eq_kmut > 0.50),
        "probe_a_non_bypass_k_mutation_strict_mrr_min_diff_gt": (round(min_pa_kmut, 6), min_pa_kmut > 0.05),
        "probe_a_direct_oracle_exceeds_live_c0_strict_mrr_mean_gt": (round(mean_pa_or, 6), mean_pa_or > 0.005),
        "probe_a_sym_self_alignment_cos_kv_gt": (round(min_pa_kv, 6), min_pa_kv > 0.99),
        "probe_a_cross_seed_oov_overlap_exact_zero": (pa_ovlp, pa_ovlp == 0.0),
        "probe_a_anchor_drift_exact_zero": (max_pa_anc, max_pa_anc == 0.0),
        "sym_metric_w_inv_sqrt_identity_err_lt": (max_w_err, max_w_err < 1e-11),
        "s34_tight_m64_uncond_bg_mean_starved_rares_le": (round(mean_starved, 2), mean_starved <= 0.25),
        "s35_const_h1_rivalry_monotonic_and_span": (s35_rivalry_mono, s35_rivalry_mono),
        "probe_d_max_prob_norm_err_every_batch_lt": (max_prob_err, max_prob_err < 1e-9),
        "probe_d_r_flat_orth_err_lt": (max_rflat_err, max_rflat_err < 1e-12),
        "r3_byte_kill_restart_max_diff_exact_zero": (max_r3, max_r3 == 0.0),
        "r3_1bit_tamper_rejected_all_seeds": (all_tamper, all_tamper),
        "probe_e_isolated_subprocess_empty_lang_cache": (bool(probe_e_iso["passed"]), bool(probe_e_iso["passed"])),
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
    parser = argparse.ArgumentParser(description="Run Stage S3 (d434_stage_s3_unified_metriplectic_self_organizing_mind) study.")
    parser.add_argument("--mode", choices=["dev", "fresh"], default=None, help="Execution mode: dev (43401-43404) or fresh (43411-43430).")
    parser.add_argument("--dev", action="store_true", help="Alias for --mode dev.")
    parser.add_argument("--write-lock", action="store_true", help="Write cryptographic pre-fresh PREREG_LOCK.json.")
    parser.add_argument("--verify-lock", action="store_true", help="Verify PREREG_LOCK.json SHA-256 digests.")
    parser.add_argument("--single-seed", type=int, default=None, help="Run single seed and print JSON to stdout.")
    parser.add_argument("--unit-checks", action="store_true", help="Include body unit invariant check in single-seed output.")
    parser.add_argument("--workers", type=int, default=4, help="Worker processes (hard cap <= 4).")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 4, f"CPU cap violated: workers={args.workers} must be in [1, 4]")

    if args.single_seed is not None:
        rec = evaluate_single_seed(int(args.single_seed), D434Config(), run_unit_checks=bool(args.unit_checks))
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
            "n_d434_code_files": len(lock["locked_code_sha256"]),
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
        print(f"[d434 --mode dev] Running {len(seeds)} dev seeds {seeds} with {args.workers} workers (test_parsed_at_load=False)...", flush=True)
        with ProcessPoolExecutor(max_workers=int(args.workers)) as ex:
            per_seed = list(ex.map(_worker_eval, [(s, s == seeds[0]) for s in seeds]))
        prim, sec = _summarize_cohort(per_seed)
        rungs, _ = _aggregate_all_rungs(per_seed)

        probe_e_dev = verify_probe_e_isolated_subprocess(
            DEV_SEEDS[0],
            expected_top1=float(per_seed[0]["S3_6_ProbeE_45deg"]["detached"]["arms"]["s3_detached_body"]["top1"]),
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
            "study_id": "d434_stage_s3_unified_metriplectic_self_organizing_mind",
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
            "sanity_gates_dev": f"{gates_dev['n_passed']}/{gates_dev['n_total']}",
            "failed_gates_dev": {k: v for k, v in gates_dev["gates"].items() if not v["passed"]},
            "primary_means_dev": {k: {"mean": v["mean_diff"], "W_T_L": f"{v['wins']}/{v['ties']}/{v['losses']}"} for k, v in prim.items()},
            "secondary_means_dev": {k: {"mean": v["mean_diff"], "W_T_L": f"{v['wins']}/{v['ties']}/{v['losses']}"} for k, v in sec.items()},
        }, indent=2))
        return 0 if (disjoint["clean"] and parity_dev["identical"] and gates_dev["all_passed"]) else 1

    # --- CONFIRMATORY FRESH MODE (n = 20 fresh seeds 43411..43430) ---
    lock_ver = verify_prereg_lock()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Pre-confirmatory purity/disjointness audit failed: {disjoint}")
    dp_chk = dp_wilcoxon_unit_check()
    body_chk = verify_all_stage_s3_body_invariants()

    seeds = list(FRESH_SEEDS)
    print(f"[d434 --mode fresh] PREREG_LOCK verified ({lock_ver['n_total_locked_verified']} files ALL MATCH). Running {len(seeds)} fresh seeds with {args.workers} workers...", flush=True)
    with ProcessPoolExecutor(max_workers=int(args.workers)) as ex:
        per_seed = list(ex.map(_worker_eval, [(s, s == seeds[0]) for s in seeds]))

    prim, sec = _summarize_cohort(per_seed)
    rungs, permanent_ledger = _aggregate_all_rungs(per_seed)

    probe_e_fresh = verify_probe_e_isolated_subprocess(
        FRESH_SEEDS[0],
        expected_top1=float(per_seed[0]["S3_6_ProbeE_45deg"]["detached"]["arms"]["s3_detached_body"]["top1"]),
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
        "study_id": "d434_stage_s3_unified_metriplectic_self_organizing_mind",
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
    (_PKG_DIR / "results_d434.json").write_text(json.dumps(results_obj, indent=2) + "\n", encoding="utf-8")

    audit_extract = {k: v for k, v in results_obj.items() if k != "per_seed"}
    (_PKG_DIR / "audit_extract.json").write_text(json.dumps(audit_extract, indent=2) + "\n", encoding="utf-8")

    permanent_ledger["prereg_lock_sha256"] = lock_ver["prereg_lock_sha256"]
    permanent_ledger["verdict"] = verdict
    (_PKG_DIR / "stage_s3_baseline_ledger.json").write_text(json.dumps(permanent_ledger, indent=2) + "\n", encoding="utf-8")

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
