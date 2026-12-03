"""
Stage S10-A (`d442_learning_and_mouth_organ_integration`) Runner, Reproducible Dev Grid Locker,
Pre-Fresh Cryptographic Lock Verifier, and Bit-Exact `python3 == python3 -O` Parity Auditor (`run_d442.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy — ZERO `scipy`, ZERO `pickle`,
ZERO bare `assert`s, single-threaded BLAS/OpenMP, max `<= 4` workers).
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
from d442_body import S10ABodyConfig, verify_s10a_body_unit_checks  # noqa: E402
from d442_probes import (  # noqa: E402
    D442Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    evaluate_single_seed,
    holm_bonferroni,
    run_dev_hyperparam_grid_search,
    summarize_paired_diffs,
)
from d442_vault import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FOLDCORE_ARCHIVE_VERSION,
    _require,
    file_sha256,
)
from generate_report import generate_report  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d442_vault.py",
    "d442_body.py",
    "d442_probes.py",
    "check_seed_disjointness.py",
    "generate_report.py",
    "run_d442.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/dev_selected_hyperparams.json",
    "artifacts/results_dev.json",
    "artifacts/REPORT_DEV.md",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d442.json",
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
    "grid_search_wall_time_s",
})

# Strictly Falsifiable Empirical Physical-Law Gates (kept strictly separate from Unit Checks!)
EMPIRICAL_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("lm1_exact_fd_gradcheck_cos_gt_09999", "ep_physics_check", "> 0.9999"),
    ("lm1_obeta2_vs_obeta_empirical_scaling", "ep_physics_check", "slope_c>=1.85 & slope_u<=1.15 & ratio>5"),
    ("lm1_sign_mutation_null_fails", "negative_control", "max_acc < 0.25"),
    ("lm2_subcritical_hollow_inhibition_n200_cure", "hollow_physics_check", "hollow==1.0 all n & mut==0.0 & p<0.01"),
    ("lm2_haar_so64_vault_equivariance_and_wrong_frame_control", "vault_equivariance_check", "err<1e-12 & Q_true==1.0 & Q_wrong<=0.25 & mut==0.0"),
    ("lm3_mouth_exact_fd_gradcheck_cos_gt_09999", "mouth_physics_check", "cos>0.9999 & sign<-0.999"),
    ("lm3_capped_mouth_bounds_and_uncapped_runaway", "mouth_capture_check", "cap_ok & cap_gl<0.95 & uncap_gl>1.0"),
    ("lm4_adaptive_c12_hard_gt_easy_all_seeds_and_budget_matched", "adaptive_settling_check", "min_dt>5 & hard>=0.80 & easy>=0.90 & mean_t<=t_fix+2"),
)

# Deterministic Construction, Hygiene & Custody Unit Checks (NOT counted as empirical gates!)
UNIT_CHECK_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene", "== 0"),
    ("zero_argmax_sort_svd_ast_and_text_in_d442_body", "body_purity", "ast==0 & text_argmax==0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene", "== True"),
    ("live_zero_scipy_ml_autograd_pickle", "hygiene", "== True"),
    ("seed_disjointness_clean", "custody", "== True"),
    ("py_vs_pyo_bit_exact", "determinism", "== True"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "== True"),
    ("body_wire_and_serialization_unit_checks", "construction", "== True"),
    ("lm2_byte_budget_exact_2048_match", "fairness_invariant", "prot<=2048 & rep==2048"),
    ("dev_selected_hyperparams_verified", "custody", "== True"),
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


def _worker_eval(args_triple: tuple[int, dict[str, Any], bool]) -> dict[str, Any]:
    seed, hp_doc, run_uc = args_triple
    return evaluate_single_seed(int(seed), hp_doc, D442Config(), run_unit_checks=bool(run_uc))


def verify_py_pyo_parity(
    seed: int,
    hp_path: Path,
    *,
    pooled_row: dict[str, Any] | None,
    out_path: Path,
) -> dict[str, Any]:
    code = "\n".join([
        "import json, pathlib, sys",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "from d442_probes import D442Config, evaluate_single_seed",
        f"hp = json.loads(pathlib.Path({str(hp_path)!r}).read_text(encoding='utf-8'))",
        f"row = evaluate_single_seed({int(seed)}, hp, D442Config(), run_unit_checks=True)",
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
    hp_doc = json.loads((_PKG_DIR / "artifacts" / "dev_selected_hyperparams.json").read_text(encoding="utf-8"))
    _require(list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS), "dev_selected_hyperparams.json seeds mismatch!")

    locked_files: dict[str, dict[str, str]] = {}
    for rel in LOCKED_CODE_FILES:
        locked_files[f"code/{rel}"] = _portable_path_entry(_PKG_DIR / rel)
    for rel in LOCKED_DEV_ARTIFACTS:
        locked_files[f"dev/{rel}"] = _portable_path_entry(_PKG_DIR / rel)
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        locked_files[f"external_module/{label}"] = _portable_path_entry(ext_path)

    lock_doc = {
        "study_id": "d442_learning_and_mouth_organ_integration",
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "foldcore_archive_version": str(FOLDCORE_ARCHIVE_VERSION),
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "dev_selected_hyperparams_sha256": str(hp_doc["selection_sha256"]),
        "d442_config": dataclasses.asdict(D442Config()),
        "body_config": dataclasses.asdict(S10ABodyConfig()),
        "primary_contrasts": [list(x) for x in PRIMARY_CONTRASTS],
        "secondary_contrasts": [list(x) for x in SECONDARY_CONTRASTS],
        "empirical_gate_specs": [list(x) for x in EMPIRICAL_GATE_SPECS],
        "unit_check_specs": [list(x) for x in UNIT_CHECK_SPECS],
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
            if isinstance(mv, (int, float)) and not isinstance(mv, bool)
        }
    return out


def _aggregate_and_judge(
    mode: str,
    seeds: list[int],
    per_seed: list[dict[str, Any]],
    hp_doc: dict[str, Any],
    disj: dict[str, Any],
    parity: dict[str, Any],
    lock_ver: dict[str, Any] | None,
    wilc_uc: dict[str, Any],
    elapsed_total_s: float,
) -> dict[str, Any]:
    is_fresh = mode == "fresh"
    n_s = len(per_seed)

    # Primary Holm-Bonferroni (m = 4, alpha = 0.05)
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

    # Secondary Directional BH-FDR (m = 8, q = 0.05)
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

    # Dose-response aggregation for LM-3
    dr_keys = list(per_seed[0]["LM_3_EPMouth_FillerCapture"]["dose_response"].keys())
    lm3_dr_agg: dict[str, dict[str, float]] = {}
    for gk in dr_keys:
        sample_d = per_seed[0]["LM_3_EPMouth_FillerCapture"]["dose_response"][gk]
        lm3_dr_agg[gk] = {
            mk: round(float(np.mean([r["LM_3_EPMouth_FillerCapture"]["dose_response"][gk][mk] for r in per_seed])), 6)
            for mk, mv in sample_d.items()
            if isinstance(mv, (int, float))
        }

    t_fix_dev = int(hp_doc["lm4"]["t_fixed_dev"])
    agg: dict[str, Any] = {
        # LM-1
        "lm1_arms": _agg_arms(per_seed, "LM_1_CenteredEP", "arms"),
        "lm1_finite_t_grad_cos": {
            ak: round(float(np.mean([r["LM_1_CenteredEP"]["finite_t_grad_cos"][ak] for r in per_seed])), 6)
            for ak in per_seed[0]["LM_1_CenteredEP"]["finite_t_grad_cos"].keys()
        },
        "lm1_det_grad_cos_010": {
            "HardOff_CenteredEP": round(float(np.mean([r["LM_1_CenteredEP"]["beta_scaling"]["0.10"]["centered_cos"] for r in per_seed])), 6),
            "DevTuned_Uncentered_EP": round(float(np.mean([r["LM_1_CenteredEP"]["beta_scaling"]["0.10"]["uncentered_cos"] for r in per_seed])), 6),
            "StaticOverlay_On": round(float(np.mean([r["LM_1_CenteredEP"]["beta_scaling"]["0.10"]["static_overlay_cos"] for r in per_seed])), 6),
        },
        "lm1_min_fd_grad_cos": float(min(r["LM_1_CenteredEP"]["fd_gradcheck_cos_exact"] for r in per_seed)),
        "lm1_mean_fd_grad_cos": float(np.mean([r["LM_1_CenteredEP"]["fd_gradcheck_cos_exact"] for r in per_seed])),
        "lm1_min_slope_centered": float(min(r["LM_1_CenteredEP"]["slope_centered_obeta2"] for r in per_seed)),
        "lm1_mean_slope_centered": float(np.mean([r["LM_1_CenteredEP"]["slope_centered_obeta2"] for r in per_seed])),
        "lm1_max_slope_uncentered": float(max(r["LM_1_CenteredEP"]["slope_uncentered_obeta1"] for r in per_seed)),
        "lm1_mean_slope_uncentered": float(np.mean([r["LM_1_CenteredEP"]["slope_uncentered_obeta1"] for r in per_seed])),
        "lm1_min_err_ratio_010": float(min(r["LM_1_CenteredEP"]["ratio_unc_over_cent_010"] for r in per_seed)),
        "lm1_mean_err_ratio_010": float(np.mean([r["LM_1_CenteredEP"]["ratio_unc_over_cent_010"] for r in per_seed])),
        "lm1_sign_mut_max_acc": float(max(r["LM_1_CenteredEP"]["arms"]["SignMutation_Null"]["test_acc"] for r in per_seed)),
        # LM-2
        "lm2_arms": _agg_arms(per_seed, "LM_2_ProtectedContinual_Cures", "arms"),
        "lm2_max_protected_bytes": int(max(r["LM_2_ProtectedContinual_Cures"]["byte_budget_receipt"]["protected_bytes"] for r in per_seed)),
        "lm2_replay_matched_bytes_all_2048": bool(all(
            int(r["LM_2_ProtectedContinual_Cures"]["byte_budget_receipt"]["replay_matched_bytes"]) == 2048
            for r in per_seed
        )),
        "lm2_hollow_min_rate_all_n": float(min(r["LM_2_ProtectedContinual_Cures"]["subcritical_hollow_gate"]["hollow_min_rate_all_n"] for r in per_seed)),
        "lm2_mutant_max_rate": float(max(r["LM_2_ProtectedContinual_Cures"]["subcritical_hollow_gate"]["d440_self_inclusive_mutant_n1_rate"] for r in per_seed)),
        "lm2_mutant_max_power": float(max(r["LM_2_ProtectedContinual_Cures"]["subcritical_hollow_gate"]["d440_self_inclusive_mutant_max_power"] for r in per_seed)),
        "lm2_vault_min_q_true_fro": float(min(r["LM_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["q_true_nonidentity_fro"] for r in per_seed)),
        "lm2_vault_min_q_wrong_diff_fro": float(min(r["LM_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["q_wrong_minus_true_fro"] for r in per_seed)),
        "lm2_vault_max_geom_err": float(max(r["LM_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["max_geom_equivariance_err"] for r in per_seed)),
        "lm2_vault_min_true_lookup": float(min(r["LM_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["true_frame_geom_keyed_lookup_acc"] for r in per_seed)),
        "lm2_vault_max_wrong_lookup": float(max(r["LM_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["wrong_frame_geom_keyed_lookup_acc"] for r in per_seed)),
        "lm2_vault_mean_wrong_lookup": float(np.mean([r["LM_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["wrong_frame_geom_keyed_lookup_acc"] for r in per_seed])),
        "lm2_vault_max_bitpacked_mut": float(max(r["LM_2_ProtectedContinual_Cures"]["haar_so64_vault_gate"]["d440_bitpacked_mutant_exact_rate"] for r in per_seed)),
        # LM-3
        "lm3_g_test_primary": float(per_seed[0]["LM_3_EPMouth_FillerCapture"]["g_test_primary"]),
        "lm3_arms": _agg_arms(per_seed, "LM_3_EPMouth_FillerCapture", "arms"),
        "lm3_dose_response": lm3_dr_agg,
        "lm3_min_mouth_fd_cos": float(min(r["LM_3_EPMouth_FillerCapture"]["mouth_fd_gradcheck"]["cos_ep_vs_fd"] for r in per_seed)),
        "lm3_max_mouth_sign_cos": float(max(r["LM_3_EPMouth_FillerCapture"]["mouth_fd_gradcheck"]["cos_sign_mutation"] for r in per_seed)),
        "lm3_capped_bounds_all_ok": bool(all(r["LM_3_EPMouth_FillerCapture"]["arms"]["Capped_EP_Mouth"]["bounds_all_ok"] for r in per_seed)),
        "lm3_capped_max_col": float(max(r["LM_3_EPMouth_FillerCapture"]["arms"]["Capped_EP_Mouth"]["max_col_norm"] for r in per_seed)),
        "lm3_capped_max_g_loop": float(max(r["LM_3_EPMouth_FillerCapture"]["arms"]["Capped_EP_Mouth"]["max_loop_gain"] for r in per_seed)),
        "lm3_uncapped_min_g_loop": float(min(r["LM_3_EPMouth_FillerCapture"]["arms"]["Uncapped_SameG_MatchedEta"]["max_loop_gain"] for r in per_seed)),
        "lm3_uncapped_mean_g_loop": float(np.mean([r["LM_3_EPMouth_FillerCapture"]["arms"]["Uncapped_SameG_MatchedEta"]["max_loop_gain"] for r in per_seed])),
        # LM-4
        "lm4_arms": _agg_arms(per_seed, "LM_4_AdaptiveSettling_SpeedAccuracy", "arms"),
        "lm4_mean_t_easy": float(np.mean([r["LM_4_AdaptiveSettling_SpeedAccuracy"]["mean_t_easy"] for r in per_seed])),
        "lm4_mean_t_hard": float(np.mean([r["LM_4_AdaptiveSettling_SpeedAccuracy"]["mean_t_hard"] for r in per_seed])),
        "lm4_mean_t_adaptive": float(np.mean([r["LM_4_AdaptiveSettling_SpeedAccuracy"]["mean_t_adaptive"] for r in per_seed])),
        "lm4_min_t_hard_minus_t_easy": float(min(r["LM_4_AdaptiveSettling_SpeedAccuracy"]["t_hard_minus_t_easy"] for r in per_seed)),
        "lm4_n_seeds_hard_gt_easy": int(sum(1 for r in per_seed if r["LM_4_AdaptiveSettling_SpeedAccuracy"]["t_hard_minus_t_easy"] > 0.0)),
        "lm4_mean_easy_acc": float(np.mean([r["LM_4_AdaptiveSettling_SpeedAccuracy"]["arms"]["Adaptive_C12_Halting"]["easy_acc"] for r in per_seed])),
        "lm4_mean_hard_acc": float(np.mean([r["LM_4_AdaptiveSettling_SpeedAccuracy"]["arms"]["Adaptive_C12_Halting"]["hard_acc"] for r in per_seed])),
    }

    body_uc = per_seed[0].get("body_unit_checks") or verify_s10a_body_unit_checks(seeds[0])

    # 1. Strictly Falsifiable Empirical Physical-Law Gates
    emp_obs: dict[str, tuple[Any, bool]] = {
        "lm1_exact_fd_gradcheck_cos_gt_09999": (
            round(agg["lm1_min_fd_grad_cos"], 8),
            agg["lm1_min_fd_grad_cos"] > 0.9999,
        ),
        "lm1_obeta2_vs_obeta_empirical_scaling": (
            f"sc={agg['lm1_min_slope_centered']:.2f},su={agg['lm1_max_slope_uncentered']:.2f},r10={agg['lm1_min_err_ratio_010']:.1f}x",
            agg["lm1_min_slope_centered"] >= 1.85
            and agg["lm1_max_slope_uncentered"] <= 1.15
            and agg["lm1_min_err_ratio_010"] > 5.0,
        ),
        "lm1_sign_mutation_null_fails": (
            round(agg["lm1_sign_mut_max_acc"], 4),
            agg["lm1_sign_mut_max_acc"] < 0.25,
        ),
        "lm2_subcritical_hollow_inhibition_n200_cure": (
            f"hol={agg['lm2_hollow_min_rate_all_n']:.2f},mut={agg['lm2_mutant_max_rate']:.2f},p={agg['lm2_mutant_max_power']:.2e}",
            agg["lm2_hollow_min_rate_all_n"] == 1.0
            and agg["lm2_mutant_max_rate"] == 0.0
            and agg["lm2_mutant_max_power"] < 0.01,
        ),
        "lm2_haar_so64_vault_equivariance_and_wrong_frame_control": (
            f"err={agg['lm2_vault_max_geom_err']:.2e},Qt={agg['lm2_vault_min_true_lookup']:.2f},Qw={agg['lm2_vault_max_wrong_lookup']:.2f},mut={agg['lm2_vault_max_bitpacked_mut']:.2f}",
            agg["lm2_vault_min_q_true_fro"] > 5.0
            and agg["lm2_vault_min_q_wrong_diff_fro"] > 5.0
            and agg["lm2_vault_max_geom_err"] < 1e-12
            and agg["lm2_vault_min_true_lookup"] == 1.0
            and agg["lm2_vault_max_wrong_lookup"] <= 0.25
            and agg["lm2_vault_max_bitpacked_mut"] == 0.0,
        ),
        "lm3_mouth_exact_fd_gradcheck_cos_gt_09999": (
            f"cos={agg['lm3_min_mouth_fd_cos']:.8f},sign={agg['lm3_max_mouth_sign_cos']:.6f}",
            agg["lm3_min_mouth_fd_cos"] > 0.9999 and agg["lm3_max_mouth_sign_cos"] < -0.999,
        ),
        "lm3_capped_mouth_bounds_and_uncapped_runaway": (
            f"ok={agg['lm3_capped_bounds_all_ok']},cap_gl={agg['lm3_capped_max_g_loop']:.2f},unc_min_gl={agg['lm3_uncapped_min_g_loop']:.2f}",
            agg["lm3_capped_bounds_all_ok"]
            and agg["lm3_capped_max_g_loop"] < 0.95
            and agg["lm3_uncapped_min_g_loop"] > 1.0,
        ),
        "lm4_adaptive_c12_hard_gt_easy_all_seeds_and_budget_matched": (
            f"min_dt={agg['lm4_min_t_hard_minus_t_easy']:.2f},H={agg['lm4_mean_hard_acc']:.3f},E={agg['lm4_mean_easy_acc']:.3f},t={agg['lm4_mean_t_adaptive']:.2f}/{t_fix_dev}",
            agg["lm4_min_t_hard_minus_t_easy"] > 5.0
            and agg["lm4_mean_hard_acc"] >= 0.80
            and agg["lm4_mean_easy_acc"] >= 0.90
            and agg["lm4_mean_t_adaptive"] <= float(t_fix_dev) + 2.0,
        ),
    }

    empirical_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in EMPIRICAL_GATE_SPECS:
        obs, ok = emp_obs[gname]
        empirical_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    # 2. Deterministic Unit, Construction & Hygiene Checks (Strictly Separate!)
    hp_ok = bool(
        isinstance(hp_doc.get("selection_sha256"), str)
        and len(hp_doc["selection_sha256"]) == 64
        and list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS)
    )
    unit_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(disj["bare_assert_files"]), len(disj["bare_assert_files"]) == 0),
        "zero_argmax_sort_svd_ast_and_text_in_d442_body": (
            f"ast={len(disj['d442_body_forbidden_hits'])},txt={disj['d442_body_argmax_text_count']}",
            len(disj["d442_body_forbidden_hits"]) == 0 and int(disj["d442_body_argmax_text_count"]) == 0,
        ),
        "pure_physics_ast_clean_all_executed_files": (bool(disj["pure_physics_ast_audit"]["clean"]), bool(disj["pure_physics_ast_audit"]["clean"])),
        "live_zero_scipy_ml_autograd_pickle": (bool(disj["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"]), bool(disj["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"])),
        "seed_disjointness_clean": (bool(disj["clean"]), bool(disj["clean"])),
        "py_vs_pyo_bit_exact": (bool(parity["identical"] and parity["pooled_vs_parity_exact"]), bool(parity["identical"] and parity["pooled_vs_parity_exact"])),
        "dp_wilcoxon_unit_check_verified": (bool(wilc_uc["verified"]), bool(wilc_uc["verified"])),
        "body_wire_and_serialization_unit_checks": (bool(body_uc["passed"]), bool(body_uc["passed"])),
        "lm2_byte_budget_exact_2048_match": (
            f"prot={agg['lm2_max_protected_bytes']},rep_ok={agg['lm2_replay_matched_bytes_all_2048']}",
            agg["lm2_max_protected_bytes"] <= 2048 and agg["lm2_replay_matched_bytes_all_2048"],
        ),
        "dev_selected_hyperparams_verified": (hp_doc["selection_sha256"][:12], hp_ok),
    }

    unit_checks: dict[str, dict[str, Any]] = {}
    for uname, ucat, urule in UNIT_CHECK_SPECS:
        obs, ok = unit_obs[uname]
        unit_checks[uname] = {"category": ucat, "rule": urule, "observed": obs, "passed": bool(ok)}

    n_prim_pass = sum(1 for r in primary_out.values() if r["passed"])
    n_sec_conf = (
        sum(1 for r in secondary_out.values() if r["bh"]["confirmed_directional"])
        if is_fresh
        else sum(1 for r in secondary_out.values() if r["summary"]["direction_matched"] and r["summary"]["wins"] == n_s)
    )
    n_sec_rev = sum(1 for r in secondary_out.values() if r["bh"]["significant_reversal"])
    n_emp_pass = sum(1 for g in empirical_gates.values() if g["passed"])
    n_uc_pass = sum(1 for u in unit_checks.values() if u["passed"])

    verdict = {
        "primary_holm_passed": int(n_prim_pass),
        "primary_holm_total": len(PRIMARY_CONTRASTS),
        "secondary_bh_confirmed": int(n_sec_conf),
        "secondary_bh_total": len(SECONDARY_CONTRASTS),
        "secondary_bh_reversals": int(n_sec_rev),
        "empirical_gates_passed": int(n_emp_pass),
        "empirical_gates_total": len(EMPIRICAL_GATE_SPECS),
        "unit_checks_passed": int(n_uc_pass),
        "unit_checks_total": len(UNIT_CHECK_SPECS),
        "overall_pass": bool(
            n_prim_pass == len(PRIMARY_CONTRASTS)
            and n_sec_rev == 0
            and n_emp_pass == len(EMPIRICAL_GATE_SPECS)
            and n_uc_pass == len(UNIT_CHECK_SPECS)
        ),
    }

    return {
        "study_id": "d442_learning_and_mouth_organ_integration",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d442_config": dataclasses.asdict(D442Config()),
        "body_config": dataclasses.asdict(S10ABodyConfig()),
        "dev_selected_hyperparams": hp_doc,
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
        "empirical_gates": empirical_gates,
        "unit_checks": unit_checks,
        "per_seed": per_seed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Stage S10-A (d442) LEARNING + MOUTH Organ Integration Study.")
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
    art_dir = _PKG_DIR / "artifacts"
    art_dir.mkdir(parents=True, exist_ok=True)
    hp_path = art_dir / "dev_selected_hyperparams.json"

    lock_ver: dict[str, Any] | None = None
    if args.mode == "dev":
        hp_doc = run_dev_hyperparam_grid_search(DEV_SEEDS, D442Config(), workers=int(args.workers))
        hp_path.write_text(json.dumps(hp_doc, indent=2) + "\n", encoding="utf-8")
    else:
        lock_ver = verify_prereg_lock()
        _require(bool(lock_ver["verified"]), f"PREREG_LOCK verification failed before fresh run: {lock_ver}")
        _require(hp_path.is_file(), f"Missing locked dev_selected_hyperparams.json at {hp_path}")
        hp_doc = json.loads(hp_path.read_text(encoding="utf-8"))

    seeds = list(DEV_SEEDS) if args.mode == "dev" else list(FRESH_SEEDS)
    jobs = [(sd, hp_doc, idx == 0) for idx, sd in enumerate(seeds)]

    if int(args.workers) == 1:
        per_seed = [_worker_eval(j) for j in jobs]
    else:
        with ProcessPoolExecutor(max_workers=int(args.workers)) as pool:
            per_seed = list(pool.map(_worker_eval, jobs))

    parity_path = art_dir / ("py_pyo_parity_dev.json" if args.mode == "dev" else "py_pyo_parity.json")
    parity = verify_py_pyo_parity(seeds[0], hp_path, pooled_row=per_seed[0], out_path=parity_path)

    disj = run_disjointness_audit()
    if args.mode == "dev":
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj, indent=2) + "\n", encoding="utf-8")

    results_doc = _aggregate_and_judge(
        args.mode, seeds, per_seed, hp_doc, disj, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
    )

    if args.mode == "dev":
        dev_out = art_dir / "results_dev.json"
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        # Re-run disjointness audit after writing results_dev.json so internal_dev_json_hits is verified!
        disj2 = run_disjointness_audit()
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj2, indent=2) + "\n", encoding="utf-8")
        results_doc["unit_checks"]["seed_disjointness_clean"]["observed"] = bool(disj2["clean"])
        results_doc["unit_checks"]["seed_disjointness_clean"]["passed"] = bool(disj2["clean"])
        n_uc_pass = sum(1 for u in results_doc["unit_checks"].values() if u["passed"])
        results_doc["verdict"]["unit_checks_passed"] = int(n_uc_pass)
        results_doc["verdict"]["overall_pass"] = bool(
            results_doc["verdict"]["primary_holm_passed"] == len(PRIMARY_CONTRASTS)
            and results_doc["verdict"]["secondary_bh_reversals"] == 0
            and results_doc["verdict"]["empirical_gates_passed"] == len(EMPIRICAL_GATE_SPECS)
            and n_uc_pass == len(UNIT_CHECK_SPECS)
        )
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        generate_report(dev_out, art_dir / "REPORT_DEV.md")
    else:
        res_out = _PKG_DIR / "results_d442.json"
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
        "failed_empirical_gates": [k for k, g in results_doc["empirical_gates"].items() if not g["passed"]],
        "failed_unit_checks": [k for k, u in results_doc["unit_checks"].items() if not u["passed"]],
    }, indent=2))
    return 0 if results_doc["verdict"]["overall_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
