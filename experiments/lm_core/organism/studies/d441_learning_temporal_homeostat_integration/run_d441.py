"""
Stage S10 (`d441_learning_temporal_homeostat_integration`) Runner, Pre-Fresh Cryptographic Locker,
Lock Verifier, and Determinism / `python3 == python3 -O` Parity Auditor (`run_d441.py`).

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
from d441_body import S10BodyConfig, verify_all_stage_s10_body_invariants  # noqa: E402
from d441_probes import (  # noqa: E402
    D441Config,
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
from d441_vault import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FOLDCORE_ARCHIVE_VERSION,
    _require,
    file_sha256,
)
from generate_report import generate_report  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d441_vault.py",
    "d441_body.py",
    "d441_probes.py",
    "check_seed_disjointness.py",
    "generate_report.py",
    "run_d441.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/REPORT_DEV.md",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d441.json",
    "audit_extract.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "runtime_metrics",
    "elapsed_s",
    "timestamp",
    "timestamp_utc",
    "wall_time_s",
    "created_at",
})

# 26 Strictly Non-Tautological Sanity & Physical-Law Gates
SANITY_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene_check", "== 0"),
    ("zero_argmax_sort_or_svd_in_d441_body", "physical_law_check", "== 0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene_check", "== True"),
    ("live_zero_scipy_ml_autograd_pickle", "hygiene_check", "== True"),
    ("seed_disjointness_clean", "hygiene_check", "== True"),
    ("py_vs_pyo_bit_exact", "hygiene_check", "== True"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "== True"),
    ("s10_body_unit_invariants_passed", "physical_law_check", "== True"),
    ("lth1_exact_fd_gradcheck_cos_gt_0999", "physical_law_check", "> 0.999"),
    ("lth1_overlay_on_1_over_beta_bias_blowup", "physical_law_check", "> 2.5"),
    ("lth1_homeostat_drift_1_over_beta_bias_blowup", "physical_law_check", "> 2.5"),
    ("lth1_sign_mutation_null_acc_lt_025", "negative_control", "< 0.25"),
    ("lth2_hollow_inhibition_n1_recruits_cleanly", "d440_b1_cure_check", "hollow==1.0 & mutant==0.0"),
    ("lth2_haar_so64_vault_geom_err_lt_1e12", "d440_neon_m1_cure_check", "< 1e-12 & ||Q-I||>5"),
    ("lth2_haar_so64_vault_symbolic_exact_100pct", "d440_neon_m1_cure_check", "pb==1.0 & mut==0.0"),
    ("lth3_mid_delay_causal_ablation_collapse_gt_030", "causal_ablation_check", "> 0.30"),
    ("lth3_null_broadcast_sym_force_lt_1e14", "physical_law_check", "< 1e-14"),
    ("lth3_i_outer_distractor_drift_exact_zero", "non_interference_check", "== 0.0 & ||Q_in-I||>2"),
    ("lth4_switching_cycle_outer_and_active_wire_drift_zero", "non_interference_check", "== 0.0 & ||R-I||>2"),
    ("lth4_switching_cycle_recall_loss_lt_001", "non_destructive_switch", "< 0.01 & mouth_cap"),
    ("lth5_equal_total_capacity_72_all_arms", "d440_b3_cure_check", "== True"),
    ("lth5_active_wire_nonidentity_and_zero_drift", "d440_b3_cure_check", "== 0.0 & ||R-I||>2"),
    ("lth5_zero_exact_key_matches_max_cos_lt_098", "d440_b3_cure_check", "< 0.98"),
    ("lth6_mouth_exact_fd_gradcheck_cos_gt_0999", "physical_law_check", "> 0.999 & sign<-0.999"),
    ("lth6_mouth_backaction_homeostasis_fillerloop_bounds_satisfied", "physical_law_check", "== True"),
    ("lth6_s12_hard_and_easy_halting_acc_ge_080", "d440_b5_cure_check", "hard>=0.80 & easy>=0.90 & >cut"),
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
    return evaluate_single_seed(int(seed), D441Config(), run_unit_checks=bool(run_uc))


def verify_py_pyo_parity(seed: int, *, pooled_row: dict[str, Any] | None, out_path: Path) -> dict[str, Any]:
    code = "\n".join([
        "import json, sys",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "from d441_probes import D441Config, evaluate_single_seed",
        f"row = evaluate_single_seed({int(seed)}, D441Config(), run_unit_checks=True)",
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

    lock_doc = {
        "study_id": "d441_learning_temporal_homeostat_integration",
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "foldcore_archive_version": str(FOLDCORE_ARCHIVE_VERSION),
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "d441_config": dataclasses.asdict(D441Config()),
        "body_config": dataclasses.asdict(S10BodyConfig()),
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


def _agg_arms(per_seed: list[dict[str, Any]], rung_key: str, arms_key: str) -> dict[str, dict[str, float]]:
    sample_arms = per_seed[0][rung_key][arms_key]
    out: dict[str, dict[str, float]] = {}
    for ak, aval in sample_arms.items():
        out[ak] = {
            mk: round(float(np.mean([r[rung_key][arms_key][ak][mk] for r in per_seed])), 6)
            for mk, mv in aval.items()
            if isinstance(mv, (int, float))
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
    for cname, rung, _direction, _test in PRIMARY_CONTRASTS:
        summ = prim_summaries[cname]["summary"]
        h = holm_res[cname]
        passed = (
            bool(summ["direction_matched"] and h["significant_at_0_05"])
            if is_fresh
            else bool(summ["direction_matched"] and summ["wins"] == n_s)
        )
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

    # Aggregates across all 6 rungs
    agg: dict[str, Any] = {
        "lth1_arms": _agg_arms(per_seed, "LTH_1_CenteredEP_Invariant2", "arms"),
        "lth1_min_fd_grad_cos": float(min(r["LTH_1_CenteredEP_Invariant2"]["fd_gradcheck_cos_exact"] for r in per_seed)),
        "lth1_mean_fd_grad_cos": float(np.mean([r["LTH_1_CenteredEP_Invariant2"]["fd_gradcheck_cos_exact"] for r in per_seed])),
        "lth1_overlay_blowup_min": float(min(r["LTH_1_CenteredEP_Invariant2"]["bias_blowup_1_over_beta"]["overlay_ratio_001_over_010"] for r in per_seed)),
        "lth1_overlay_blowup_mean": float(np.mean([r["LTH_1_CenteredEP_Invariant2"]["bias_blowup_1_over_beta"]["overlay_ratio_001_over_010"] for r in per_seed])),
        "lth1_homeodrift_blowup_min": float(min(r["LTH_1_CenteredEP_Invariant2"]["bias_blowup_1_over_beta"]["homeostat_ratio_001_over_010"] for r in per_seed)),
        "lth1_homeodrift_blowup_mean": float(np.mean([r["LTH_1_CenteredEP_Invariant2"]["bias_blowup_1_over_beta"]["homeostat_ratio_001_over_010"] for r in per_seed])),
        "lth1_sign_mut_max_acc": float(max(r["LTH_1_CenteredEP_Invariant2"]["arms"]["SignMutation_Null"]["test_acc"] for r in per_seed)),
        "lth2_arms": _agg_arms(per_seed, "LTH_2_ProtectedContinual_Cures", "arms"),
        "lth2_hollow_min_rate": float(min(r["LTH_2_ProtectedContinual_Cures"]["hollow_b1_gate"]["hollow_n1_lit1_rate"] for r in per_seed)),
        "lth2_mutant_max_rate": float(max(r["LTH_2_ProtectedContinual_Cures"]["hollow_b1_gate"]["d440_self_inclusive_mutant_lit1_rate"] for r in per_seed)),
        "lth2_vault_min_q_fro": float(min(r["LTH_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["q_nonidentity_fro"] for r in per_seed)),
        "lth2_vault_max_geom_err": float(max(r["LTH_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["max_geom_equivariance_err"] for r in per_seed)),
        "lth2_vault_min_sym_exact": float(min(r["LTH_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["product_bundle_symbolic_exact_rate"] for r in per_seed)),
        "lth2_vault_max_mut_sym_exact": float(max(r["LTH_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["d440_bitpacked_mutant_symbolic_exact_rate"] for r in per_seed)),
        "lth3_arms": _agg_arms(per_seed, "LTH_3_TemporalCommitSlotCredit", "arms"),
        "lth3_passive_rho_sweep": {
            rk: round(float(np.mean([r["LTH_3_TemporalCommitSlotCredit"]["passive_rho_sweep"][rk] for r in per_seed])), 6)
            for rk in per_seed[0]["LTH_3_TemporalCommitSlotCredit"]["passive_rho_sweep"].keys()
        },
        "lth3_min_ablation_drop": float(min(r["LTH_3_TemporalCommitSlotCredit"]["mid_delay_ablation_drop_L16_L32_mean"] for r in per_seed)),
        "lth3_mean_ablation_drop": float(np.mean([r["LTH_3_TemporalCommitSlotCredit"]["mid_delay_ablation_drop_L16_L32_mean"] for r in per_seed])),
        "lth3_max_null_broadcast_sym": float(max(r["LTH_3_TemporalCommitSlotCredit"]["null_broadcast_sym_norm"] for r in per_seed)),
        "lth3_max_outer_drift": float(max(r["LTH_3_TemporalCommitSlotCredit"]["i_outer_distractor_max_drift"] for r in per_seed)),
        "lth3_min_qin_fro": float(min(r["LTH_3_TemporalCommitSlotCredit"]["min_qin_wire_nonidentity_fro"] for r in per_seed)),
        "lth3_mean_bptt_gap": float(np.mean([r["LTH_3_TemporalCommitSlotCredit"]["bptt_oracle_gap"] for r in per_seed])),
        "lth4_m64_arms": _agg_arms(per_seed, "LTH_4_EndogenousMultiphaseHomeostat", "m64_arms"),
        "lth4_m256_arms": _agg_arms(per_seed, "LTH_4_EndogenousMultiphaseHomeostat", "m256_arms"),
        "lth4_sw_max_outer_drift": float(max(r["LTH_4_EndogenousMultiphaseHomeostat"]["switching_cycle_gate"]["outer_drift"] for r in per_seed)),
        "lth4_sw_max_wire_drift": float(max(r["LTH_4_EndogenousMultiphaseHomeostat"]["switching_cycle_gate"]["wire_drift"] for r in per_seed)),
        "lth4_sw_min_wire_fro": float(min(r["LTH_4_EndogenousMultiphaseHomeostat"]["switching_cycle_gate"]["min_wire_nonidentity_fro"] for r in per_seed)),
        "lth4_sw_min_wire_cmp": int(min(r["LTH_4_EndogenousMultiphaseHomeostat"]["switching_cycle_gate"]["wire_arrays_compared"] for r in per_seed)),
        "lth4_sw_max_recall_loss": float(max(r["LTH_4_EndogenousMultiphaseHomeostat"]["switching_cycle_gate"]["recall_loss"] for r in per_seed)),
        "lth4_sw_mouth_caps_all": bool(all(r["LTH_4_EndogenousMultiphaseHomeostat"]["switching_cycle_gate"]["mouth_bounds_ok"] for r in per_seed)),
        "lth5_arms": _agg_arms(per_seed, "LTH_5_EqualCapacitySleepReplay", "arms"),
        "lth5_equal_72_all": bool(all(r["LTH_5_EqualCapacitySleepReplay"]["equal_total_capacity_72_all_arms"] for r in per_seed)),
        "lth5_max_test_raw_cos": float(max(r["LTH_5_EqualCapacitySleepReplay"]["max_test_to_raw_cos"] for r in per_seed)),
        "lth5_max_outer_drift": float(max(r["LTH_5_EqualCapacitySleepReplay"]["active_wire_sleep_receipt"]["max_night_outer_drift"] for r in per_seed)),
        "lth5_max_wire_drift": float(max(r["LTH_5_EqualCapacitySleepReplay"]["active_wire_sleep_receipt"]["max_night_wire_drift"] for r in per_seed)),
        "lth5_min_wire_fro": float(min(r["LTH_5_EqualCapacitySleepReplay"]["active_wire_sleep_receipt"]["min_night_wire_nonidentity_fro"] for r in per_seed)),
        "lth5_min_wire_cmp": int(min(r["LTH_5_EqualCapacitySleepReplay"]["active_wire_sleep_receipt"]["total_wire_arrays_compared"] for r in per_seed)),
        "lth6_arms": _agg_arms(per_seed, "LTH_6_EPMouth_DifficultyHalting", "arms"),
        "lth6_min_mouth_fd_cos": float(min(r["LTH_6_EPMouth_DifficultyHalting"]["mouth_fd_gradcheck"]["cos_ep_vs_fd"] for r in per_seed)),
        "lth6_max_mouth_sign_cos": float(max(r["LTH_6_EPMouth_DifficultyHalting"]["mouth_fd_gradcheck"]["cos_sign_mutation"] for r in per_seed)),
        "lth6_bounds_all_ok": bool(all(r["LTH_6_EPMouth_DifficultyHalting"]["legal_bounds_receipt"]["all_bounds_satisfied"] for r in per_seed)),
        "lth6_max_col_norm": float(max(r["LTH_6_EPMouth_DifficultyHalting"]["legal_bounds_receipt"]["max_col_norm"] for r in per_seed)),
        "lth6_max_loop_gain": float(max(r["LTH_6_EPMouth_DifficultyHalting"]["legal_bounds_receipt"]["max_loop_gain"] for r in per_seed)),
        "lth6_s12_mean_t_easy": float(np.mean([r["LTH_6_EPMouth_DifficultyHalting"]["s12_difficulty_halting"]["mean_t_easy"] for r in per_seed])),
        "lth6_s12_mean_t_hard": float(np.mean([r["LTH_6_EPMouth_DifficultyHalting"]["s12_difficulty_halting"]["mean_t_hard"] for r in per_seed])),
        "lth6_s12_mean_easy_acc": float(np.mean([r["LTH_6_EPMouth_DifficultyHalting"]["s12_difficulty_halting"]["easy_acc"] for r in per_seed])),
        "lth6_s12_mean_hard_acc": float(np.mean([r["LTH_6_EPMouth_DifficultyHalting"]["s12_difficulty_halting"]["hard_acc"] for r in per_seed])),
        "lth6_s12_mean_hard_cut_acc": float(np.mean([r["LTH_6_EPMouth_DifficultyHalting"]["s12_difficulty_halting"]["hard_fixed_early_cutoff_acc"] for r in per_seed])),
    }

    body_uc = per_seed[0].get("body_unit_invariants") or verify_all_stage_s10_body_invariants(seeds[0])

    gate_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(disj["bare_assert_files"]), len(disj["bare_assert_files"]) == 0),
        "zero_argmax_sort_or_svd_in_d441_body": (len(disj["d441_body_forbidden_hits"]), len(disj["d441_body_forbidden_hits"]) == 0),
        "pure_physics_ast_clean_all_executed_files": (bool(disj["pure_physics_ast_audit"]["clean"]), bool(disj["pure_physics_ast_audit"]["clean"])),
        "live_zero_scipy_ml_autograd_pickle": (bool(disj["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"]), bool(disj["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"])),
        "seed_disjointness_clean": (bool(disj["clean"]), bool(disj["clean"])),
        "py_vs_pyo_bit_exact": (bool(parity["identical"] and parity["pooled_vs_parity_exact"]), bool(parity["identical"] and parity["pooled_vs_parity_exact"])),
        "dp_wilcoxon_unit_check_verified": (bool(wilc_uc["verified"]), bool(wilc_uc["verified"])),
        "s10_body_unit_invariants_passed": (bool(body_uc["passed"]), bool(body_uc["passed"])),
        "lth1_exact_fd_gradcheck_cos_gt_0999": (round(agg["lth1_min_fd_grad_cos"], 6), agg["lth1_min_fd_grad_cos"] > 0.999),
        "lth1_overlay_on_1_over_beta_bias_blowup": (round(agg["lth1_overlay_blowup_min"], 3), agg["lth1_overlay_blowup_min"] > 2.5),
        "lth1_homeostat_drift_1_over_beta_bias_blowup": (round(agg["lth1_homeodrift_blowup_min"], 3), agg["lth1_homeodrift_blowup_min"] > 2.5),
        "lth1_sign_mutation_null_acc_lt_025": (round(agg["lth1_sign_mut_max_acc"], 4), agg["lth1_sign_mut_max_acc"] < 0.25),
        "lth2_hollow_inhibition_n1_recruits_cleanly": (
            f"hollow={agg['lth2_hollow_min_rate']:.2f},mut={agg['lth2_mutant_max_rate']:.2f}",
            agg["lth2_hollow_min_rate"] == 1.0 and agg["lth2_mutant_max_rate"] == 0.0,
        ),
        "lth2_haar_so64_vault_geom_err_lt_1e12": (
            f"err={agg['lth2_vault_max_geom_err']:.2e},Q={agg['lth2_vault_min_q_fro']:.2f}",
            agg["lth2_vault_max_geom_err"] < 1e-12 and agg["lth2_vault_min_q_fro"] > 5.0,
        ),
        "lth2_haar_so64_vault_symbolic_exact_100pct": (
            f"pb={agg['lth2_vault_min_sym_exact']:.2f},mut={agg['lth2_vault_max_mut_sym_exact']:.2f}",
            agg["lth2_vault_min_sym_exact"] == 1.0 and agg["lth2_vault_max_mut_sym_exact"] == 0.0,
        ),
        "lth3_mid_delay_causal_ablation_collapse_gt_030": (round(agg["lth3_min_ablation_drop"], 4), agg["lth3_min_ablation_drop"] > 0.30),
        "lth3_null_broadcast_sym_force_lt_1e14": (agg["lth3_max_null_broadcast_sym"], agg["lth3_max_null_broadcast_sym"] < 1e-14),
        "lth3_i_outer_distractor_drift_exact_zero": (
            f"drift={agg['lth3_max_outer_drift']:.1f},Q_in={agg['lth3_min_qin_fro']:.2f}",
            agg["lth3_max_outer_drift"] == 0.0 and agg["lth3_min_qin_fro"] > 2.0,
        ),
        "lth4_switching_cycle_outer_and_active_wire_drift_zero": (
            f"out={agg['lth4_sw_max_outer_drift']:.1f},wire={agg['lth4_sw_max_wire_drift']:.1f},R={agg['lth4_sw_min_wire_fro']:.2f},cmp={agg['lth4_sw_min_wire_cmp']}",
            agg["lth4_sw_max_outer_drift"] == 0.0
            and agg["lth4_sw_max_wire_drift"] == 0.0
            and agg["lth4_sw_min_wire_fro"] > 2.0
            and agg["lth4_sw_min_wire_cmp"] >= 2,
        ),
        "lth4_switching_cycle_recall_loss_lt_001": (
            f"loss={agg['lth4_sw_max_recall_loss']:.4f},caps={agg['lth4_sw_mouth_caps_all']}",
            agg["lth4_sw_max_recall_loss"] < 0.01 and agg["lth4_sw_mouth_caps_all"],
        ),
        "lth5_equal_total_capacity_72_all_arms": (agg["lth5_equal_72_all"], agg["lth5_equal_72_all"]),
        "lth5_active_wire_nonidentity_and_zero_drift": (
            f"out={agg['lth5_max_outer_drift']:.1f},wire={agg['lth5_max_wire_drift']:.1f},R={agg['lth5_min_wire_fro']:.2f},cmp={agg['lth5_min_wire_cmp']}",
            agg["lth5_max_outer_drift"] == 0.0
            and agg["lth5_max_wire_drift"] == 0.0
            and agg["lth5_min_wire_fro"] > 2.0
            and agg["lth5_min_wire_cmp"] >= 6,
        ),
        "lth5_zero_exact_key_matches_max_cos_lt_098": (round(agg["lth5_max_test_raw_cos"], 4), agg["lth5_max_test_raw_cos"] < 0.98),
        "lth6_mouth_exact_fd_gradcheck_cos_gt_0999": (
            f"cos={agg['lth6_min_mouth_fd_cos']:.6f},sign={agg['lth6_max_mouth_sign_cos']:.6f}",
            agg["lth6_min_mouth_fd_cos"] > 0.999 and agg["lth6_max_mouth_sign_cos"] < -0.999,
        ),
        "lth6_mouth_backaction_homeostasis_fillerloop_bounds_satisfied": (
            f"ok={agg['lth6_bounds_all_ok']},col={agg['lth6_max_col_norm']:.3f},loop={agg['lth6_max_loop_gain']:.3f}",
            agg["lth6_bounds_all_ok"],
        ),
        "lth6_s12_hard_and_easy_halting_acc_ge_080": (
            f"hard={agg['lth6_s12_mean_hard_acc']:.3f},easy={agg['lth6_s12_mean_easy_acc']:.3f},cut={agg['lth6_s12_mean_hard_cut_acc']:.3f}",
            agg["lth6_s12_mean_hard_acc"] >= 0.80
            and agg["lth6_s12_mean_easy_acc"] >= 0.90
            and agg["lth6_s12_mean_hard_acc"] > agg["lth6_s12_mean_hard_cut_acc"],
        ),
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
        "study_id": "d441_learning_temporal_homeostat_integration",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d441_config": dataclasses.asdict(D441Config()),
        "body_config": dataclasses.asdict(S10BodyConfig()),
        "provenance": {
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "foldcore_archive_version": str(FOLDCORE_ARCHIVE_VERSION),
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
    parser = argparse.ArgumentParser(description="Run Stage S10 (d441) Living Mind Integration Study.")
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
            "verify_immediately": lv,
        }, indent=2))
        return 0 if lv["verified"] else 1

    _require(args.mode in ("dev", "fresh"), "Must specify --mode dev, --mode fresh, --write-lock, or --verify-lock")

    t_all = time.perf_counter()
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
        # Re-run disjointness audit after writing results_dev.json so internal_dev_json_hits is verified!
        disj2 = run_disjointness_audit()
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj2, indent=2) + "\n", encoding="utf-8")
        results_doc["sanity_gates"]["seed_disjointness_clean"]["observed"] = bool(disj2["clean"])
        results_doc["sanity_gates"]["seed_disjointness_clean"]["passed"] = bool(disj2["clean"])
        n_g_pass = sum(1 for g in results_doc["sanity_gates"].values() if g["passed"])
        results_doc["verdict"]["sanity_gates_passed"] = int(n_g_pass)
        results_doc["verdict"]["overall_pass"] = bool(
            results_doc["verdict"]["primary_holm_passed"] == len(PRIMARY_CONTRASTS)
            and results_doc["verdict"]["secondary_bh_reversals"] == 0
            and n_g_pass == len(SANITY_GATE_SPECS)
        )
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        generate_report(dev_out, art_dir / "REPORT_DEV.md")
    else:
        res_out = _PKG_DIR / "results_d441.json"
        res_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        audit_extract = {k: v for k, v in results_doc.items() if k != "per_seed"}
        (_PKG_DIR / "audit_extract.json").write_text(json.dumps(audit_extract, indent=2) + "\n", encoding="utf-8")
        generate_report(res_out, _PKG_DIR / "REPORT.md")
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
