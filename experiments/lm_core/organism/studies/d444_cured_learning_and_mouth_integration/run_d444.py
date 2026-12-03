"""
Stage S10-A2 (`d444_cured_learning_and_mouth_integration`) Runner, Reproducible Dev Grid Locker,
Pre-Fresh Cryptographic Lock Verifier, and Bit-Exact `python3 == python3 -O` Parity Auditor (`run_d444.py`).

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
from d444_body import S10A2BodyConfig  # noqa: E402
from d444_probes import (  # noqa: E402
    D444Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    benjamini_hochberg_directional,
    compute_selection_sha256,
    dp_wilcoxon_unit_check,
    evaluate_single_seed,
    holm_bonferroni,
    run_analytic_unit_checks,
    run_dev_hyperparam_grid_search,
    summarize_paired_diffs,
)
from d444_vault import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FOLDCORE_ARCHIVE_VERSION,
    _require,
    file_sha256,
)
from generate_report import generate_report  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d444_vault.py",
    "d444_body.py",
    "d444_probes.py",
    "check_seed_disjointness.py",
    "generate_report.py",
    "run_d444.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/dev_selected_hyperparams.json",
    "artifacts/results_dev.json",
    "artifacts/REPORT_DEV.md",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d444.json",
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

# Strictly Falsifiable Empirical Physical-Law Gates (ZERO analytic / construction tautologies!)
EMPIRICAL_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("clm1_obeta2_vs_obeta_empirical_scaling", "ep_physics_check", "slope_c>=1.85 & slope_u<=1.15 & ratio>5"),
    ("clm1_eps_dose_response_and_sign_null", "ep_physics_check", "acc(0)-acc(2.4)>0.10 & sign_max<0.25"),
    ("clm2_oja_noisy_recovery_and_continual_cos", "continual_physics_check", "rel_err<0.15 & d1>=0.85 & d2>=0.80"),
    ("clm3_zipf_skew_impossibility_and_mse_cal", "mouth_physics_check", "cap_sil>=0.95 & cap_rare>=0.80 & unc_joint<0.45 & mse_unc>=0.90"),
    ("clm4_adaptive_hard_gt_easy_and_budget_match", "halting_physics_check", "min_dt>40 & hard>=0.90 & easy>=0.95 & mean_t<=t_ceil+3"),
    ("clm4_zero_contrast_cmin0_false_commit", "negative_control", "cmin0_mean_acc < 0.15"),
)

# Deterministic Unit, Analytic, Construction, Hygiene & Custody Checks (Strictly Separate!)
UNIT_CHECK_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene", "== 0"),
    ("zero_forbidden_linalg_sort_argmax_in_d444_body", "body_purity", "ast==0 & text_argmax==0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene", "== True"),
    ("live_sys_setprofile_zero_banned_on_full_seed", "runtime_purity", "full_seed & 0 banned/pickle"),
    ("seed_disjointness_clean", "custody", "== True"),
    ("py_vs_pyo_bit_exact", "determinism", "== True"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "== True"),
    ("body_wire_rodrigues_givens_oja_serialization", "construction", "== True"),
    ("ep_5block_and_mouth_fd_gradcheck_and_sign_cos", "analytic_identity", "ep5 & rec cos>0.9999, sign<-0.9999"),
    ("subcritical_hollow_n_act_1_2_8_unit_check", "analytic_identity", "hol==1.0 (200&500) & mut_n1==0.0"),
    ("haar_so64_product_bundle_vault_unit_check", "construction", "err<1e-12 & Qt==1.0 & Qw<=0.25 & mut==0"),
    ("mouth_local_gershgorin_cap_projection_check", "construction", "row_l1<=0.82 & eigmax<=0.82"),
    ("clm2_total_byte_budget_exact_4096_match", "fairness_invariant", "prot==4096 & cen4==4096 & ex4==4096"),
    ("selection_sha256_recomputed_and_lock_custody", "custody", "sha256 exact match & dev_seeds match"),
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
    return evaluate_single_seed(int(seed), hp_doc, D444Config(), run_unit_checks=bool(run_uc))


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
        "from d444_probes import D444Config, evaluate_single_seed",
        f"hp = json.loads(pathlib.Path({str(hp_path)!r}).read_text(encoding='utf-8'))",
        f"row = evaluate_single_seed({int(seed)}, hp, D444Config(), run_unit_checks=True)",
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
    recomp_sha = compute_selection_sha256(hp_doc["selected_canonical_payload"])
    _require(recomp_sha == str(hp_doc["selection_sha256"]), "selection_sha256 mismatch!")

    locked_files: dict[str, dict[str, str]] = {}
    for rel in LOCKED_CODE_FILES:
        locked_files[f"code/{rel}"] = _portable_path_entry(_PKG_DIR / rel)
    for rel in LOCKED_DEV_ARTIFACTS:
        locked_files[f"dev/{rel}"] = _portable_path_entry(_PKG_DIR / rel)
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        locked_files[f"external_module/{label}"] = _portable_path_entry(ext_path)

    lock_doc = {
        "study_id": "d444_cured_learning_and_mouth_integration",
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "foldcore_archive_version": str(FOLDCORE_ARCHIVE_VERSION),
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "selection_sha256": str(hp_doc["selection_sha256"]),
        "d444_config": dataclasses.asdict(D444Config()),
        "body_config": dataclasses.asdict(S10A2BodyConfig()),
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


def _agg_nested(per_seed: list[dict[str, Any]], rung_key: str, sub_key: str) -> dict[str, dict[str, float]]:
    sample = per_seed[0][rung_key][sub_key]
    out: dict[str, dict[str, float]] = {}
    for ak, aval in sample.items():
        out[ak] = {
            mk: round(float(np.mean([r[rung_key][sub_key][ak][mk] for r in per_seed])), 6)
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
        dev_ok = bool(summ["direction_matched"] and summ["wins"] == n_s)
        fresh_ok = bool(summ["direction_matched"] and h["significant_at_0_05"])
        primary_out[cname] = {
            "rung": rung,
            "summary": summ,
            "holm": h,
            "dev_screen_passed": dev_ok,
            "passed": fresh_ok if is_fresh else dev_ok,
        }

    # Secondary Directional BH-FDR (m = 6, q = 0.05)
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
        summ = sec_summaries[cname]["summary"]
        secondary_out[cname] = {
            "rung": rung,
            "summary": summ,
            "bh": bh_res[cname],
            "dev_screen_passed": bool(summ["direction_matched"] and summ["wins"] == n_s),
        }

    t_ceil_dev = int(hp_doc["clm4"]["t_mean_ceil_dev"])
    clm1_eps = _agg_nested(per_seed, "CLM_1_ComputeMatchedEP", "eps_dose_response")
    clm2_arms = _agg_nested(per_seed, "CLM_2_ProtectedOjaVsReplay", "arms")
    clm3_arms = _agg_nested(per_seed, "CLM_3_SkewedRecurrentMouth", "arms")
    clm3_mse = _agg_nested(per_seed, "CLM_3_SkewedRecurrentMouth", "feedforward_mse_calibration")
    clm4_arms = _agg_nested(per_seed, "CLM_4_NoisyHaltingMixture", "arms")

    agg: dict[str, Any] = {
        # CLM-1
        "clm1_arms": _agg_nested(per_seed, "CLM_1_ComputeMatchedEP", "arms"),
        "clm1_eps_dose_response": clm1_eps,
        "clm1_min_slope_centered": float(min(r["CLM_1_ComputeMatchedEP"]["slope_centered_obeta2"] for r in per_seed)),
        "clm1_mean_slope_centered": float(np.mean([r["CLM_1_ComputeMatchedEP"]["slope_centered_obeta2"] for r in per_seed])),
        "clm1_max_slope_uncentered": float(max(r["CLM_1_ComputeMatchedEP"]["slope_uncentered_obeta1"] for r in per_seed)),
        "clm1_mean_slope_uncentered": float(np.mean([r["CLM_1_ComputeMatchedEP"]["slope_uncentered_obeta1"] for r in per_seed])),
        "clm1_min_err_ratio_010": float(min(r["CLM_1_ComputeMatchedEP"]["ratio_unc_over_cent_010"] for r in per_seed)),
        "clm1_mean_err_ratio_010": float(np.mean([r["CLM_1_ComputeMatchedEP"]["ratio_unc_over_cent_010"] for r in per_seed])),
        "clm1_sign_mut_max_acc": float(max(r["CLM_1_ComputeMatchedEP"]["arms"]["SignMutation_Null"]["test_acc"] for r in per_seed)),
        "clm1_eps0_minus_eps24_acc": float(clm1_eps["0.0"]["test_acc"] - clm1_eps["2.4"]["test_acc"]),
        # CLM-2
        "clm2_arms": clm2_arms,
        "clm2_max_oja_orth_err": float(max(r["CLM_2_ProtectedOjaVsReplay"]["oja_orth_err"] for r in per_seed)),
        "clm2_mean_oja_proj_err": float(np.mean([r["CLM_2_ProtectedOjaVsReplay"]["oja_rel_proj_err"] for r in per_seed])),
        "clm2_max_oja_proj_err": float(max(r["CLM_2_ProtectedOjaVsReplay"]["oja_rel_proj_err"] for r in per_seed)),
        "clm2_bytes_all_exact_4096": bool(all(
            r["CLM_2_ProtectedOjaVsReplay"]["byte_budget_receipt"]["protected_total_bytes"] == 4096
            and r["CLM_2_ProtectedOjaVsReplay"]["byte_budget_receipt"]["protected_y_bytes"] == 0
            and r["CLM_2_ProtectedOjaVsReplay"]["byte_budget_receipt"]["replay_centroid_total_bytes"] == 4096
            and r["CLM_2_ProtectedOjaVsReplay"]["byte_budget_receipt"]["replay_exemplar_total_bytes"] == 4096
            for r in per_seed
        )),
        # CLM-3
        "clm3_arms": clm3_arms,
        "clm3_feedforward_mse_calibration": clm3_mse,
        # CLM-4
        "clm4_arms": clm4_arms,
        "clm4_mean_t_easy": float(clm4_arms["Adaptive_LeaderContrast"]["mean_t_easy"]),
        "clm4_mean_t_hard": float(clm4_arms["Adaptive_LeaderContrast"]["mean_t_hard"]),
        "clm4_mean_t_adaptive": float(clm4_arms["Adaptive_LeaderContrast"]["mean_ticks"]),
        "clm4_min_t_hard_minus_t_easy": float(min(
            r["CLM_4_NoisyHaltingMixture"]["arms"]["Adaptive_LeaderContrast"]["t_hard_minus_t_easy"]
            for r in per_seed
        )),
        "clm4_n_seeds_hard_gt_easy": int(sum(
            1 for r in per_seed
            if r["CLM_4_NoisyHaltingMixture"]["arms"]["Adaptive_LeaderContrast"]["t_hard_minus_t_easy"] > 0.0
        )),
    }

    auc = per_seed[0].get("analytic_unit_checks") or run_analytic_unit_checks(seeds[0], D444Config())

    # 1. Strictly Falsifiable Empirical Physical-Law Gates (ZERO analytic / construction tautologies!)
    emp_obs: dict[str, tuple[Any, bool]] = {
        "clm1_obeta2_vs_obeta_empirical_scaling": (
            f"sc={agg['clm1_min_slope_centered']:.2f},su={agg['clm1_max_slope_uncentered']:.2f},r10={agg['clm1_min_err_ratio_010']:.1f}x",
            agg["clm1_min_slope_centered"] >= 1.85
            and agg["clm1_max_slope_uncentered"] <= 1.15
            and agg["clm1_min_err_ratio_010"] > 5.0,
        ),
        "clm1_eps_dose_response_and_sign_null": (
            f"d_eps={agg['clm1_eps0_minus_eps24_acc']:+.3f},sign_max={agg['clm1_sign_mut_max_acc']:.3f}",
            agg["clm1_eps0_minus_eps24_acc"] > 0.10 and agg["clm1_sign_mut_max_acc"] < 0.25,
        ),
        "clm2_oja_noisy_recovery_and_continual_cos": (
            f"err={agg['clm2_max_oja_proj_err']:.4f},d1={clm2_arms['Protected_Orth_EP']['d1_cos']:.3f},d2={clm2_arms['Protected_Orth_EP']['d2_cos']:.3f}",
            agg["clm2_max_oja_proj_err"] < 0.15
            and clm2_arms["Protected_Orth_EP"]["d1_cos"] >= 0.85
            and clm2_arms["Protected_Orth_EP"]["d2_cos"] >= 0.80,
        ),
        "clm3_zipf_skew_impossibility_and_mse_cal": (
            f"sil={clm3_arms['LocalSpecCap_EP_Mouth']['silence_score']:.3f},rare={clm3_arms['LocalSpecCap_EP_Mouth']['rare_reverb_acc']:.3f},unc={clm3_arms['Uncapped_DevGrid_EtaWd']['joint_silence_reverb']:.3f},mse={clm3_mse['Feedforward_MSE_EP_Uncapped']['rare_test_acc']:.3f}",
            clm3_arms["LocalSpecCap_EP_Mouth"]["silence_score"] >= 0.95
            and clm3_arms["LocalSpecCap_EP_Mouth"]["rare_reverb_acc"] >= 0.80
            and clm3_arms["Uncapped_DevGrid_EtaWd"]["joint_silence_reverb"] < 0.45
            and clm3_mse["Feedforward_MSE_EP_Uncapped"]["rare_test_acc"] >= 0.90
            and clm3_mse["Feedforward_MSE_EP_Uncapped"]["max_loop_gain"] < 0.85,
        ),
        "clm4_adaptive_hard_gt_easy_and_budget_match": (
            f"min_dt={agg['clm4_min_t_hard_minus_t_easy']:.1f},H={clm4_arms['Adaptive_LeaderContrast']['hard_acc']:.3f},E={clm4_arms['Adaptive_LeaderContrast']['easy_acc']:.3f},t={agg['clm4_mean_t_adaptive']:.1f}/{t_ceil_dev}",
            agg["clm4_min_t_hard_minus_t_easy"] > 40.0
            and clm4_arms["Adaptive_LeaderContrast"]["hard_acc"] >= 0.90
            and clm4_arms["Adaptive_LeaderContrast"]["easy_acc"] >= 0.95
            and agg["clm4_mean_t_adaptive"] <= float(t_ceil_dev) + 3.0,
        ),
        "clm4_zero_contrast_cmin0_false_commit": (
            round(clm4_arms["ZeroContrast_Cmin0_Ablation"]["overall_acc"], 4),
            clm4_arms["ZeroContrast_Cmin0_Ablation"]["overall_acc"] < 0.15,
        ),
    }

    empirical_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in EMPIRICAL_GATE_SPECS:
        obs, ok = emp_obs[gname]
        empirical_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    # 2. Deterministic Unit, Analytic, Construction, Hygiene & Custody Checks (Strictly Separate!)
    recomp_sha = compute_selection_sha256(hp_doc["selected_canonical_payload"])
    hp_custody_ok = bool(
        recomp_sha == str(hp_doc["selection_sha256"])
        and list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS)
        and (bool(lock_ver["verified"]) if (is_fresh and lock_ver is not None) else True)
    )
    fd_uc = auc["fd_gradcheck"]
    hol_uc = auc["hollow_n_act_check"]
    vlt_uc = auc["haar_so64_vault_check"]
    ger_uc = auc["gershgorin_cap_check"]
    bdy_uc = auc["body_unit_checks"]
    live_m = disj["live_runtime_sys_modules"]

    unit_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(disj["bare_assert_files"]), len(disj["bare_assert_files"]) == 0),
        "zero_forbidden_linalg_sort_argmax_in_d444_body": (
            f"ast={len(disj['d444_body_forbidden_hits'])},txt_argmax={disj['d444_body_argmax_text_count']}",
            len(disj["d444_body_forbidden_hits"]) == 0 and int(disj["d444_body_argmax_text_count"]) == 0,
        ),
        "pure_physics_ast_clean_all_executed_files": (
            bool(disj["pure_physics_ast_audit"]["clean"]),
            bool(disj["pure_physics_ast_audit"]["clean"]),
        ),
        "live_sys_setprofile_zero_banned_on_full_seed": (
            f"full={live_m['full_seed_profiled']},pk={len(live_m['pickle_runtime_calls_traced'])},b={len(live_m['body_banned_runtime_calls_traced'])}",
            bool(live_m["zero_scipy_ml_autograd_pickle_confirmed"] and live_m["full_seed_profiled"]),
        ),
        "seed_disjointness_clean": (bool(disj["clean"]), bool(disj["clean"])),
        "py_vs_pyo_bit_exact": (
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
        ),
        "dp_wilcoxon_unit_check_verified": (bool(wilc_uc["verified"]), bool(wilc_uc["verified"])),
        "body_wire_rodrigues_givens_oja_serialization": (bool(bdy_uc["passed"]), bool(bdy_uc["passed"])),
        "ep_5block_and_mouth_fd_gradcheck_and_sign_cos": (
            f"ep5={fd_uc['ep5_cos']:.6f},rec={fd_uc['rec_mouth_cos']:.6f}",
            bool(fd_uc["passed"]),
        ),
        "subcritical_hollow_n_act_1_2_8_unit_check": (
            f"hol={hol_uc['hollow_min_rate']:.2f},m200={hol_uc['mutant_n1_rate_200']:.2f},m500={hol_uc['mutant_n1_rate_500']:.2f}",
            bool(hol_uc["passed"]),
        ),
        "haar_so64_product_bundle_vault_unit_check": (
            f"err={vlt_uc['max_geom_equivariance_err']:.2e},Qt={vlt_uc['q_true_lookup_acc']:.2f},Qw={vlt_uc['q_wrong_lookup_acc']:.2f}",
            bool(vlt_uc["passed"]),
        ),
        "mouth_local_gershgorin_cap_projection_check": (
            f"rl1={ger_uc['max_row_l1']:.4f},eig={ger_uc['max_abs_eigval']:.4f}",
            bool(ger_uc["passed"]),
        ),
        "clm2_total_byte_budget_exact_4096_match": (
            bool(agg["clm2_bytes_all_exact_4096"]),
            bool(agg["clm2_bytes_all_exact_4096"]),
        ),
        "selection_sha256_recomputed_and_lock_custody": (recomp_sha[:12], hp_custody_ok),
    }

    unit_checks: dict[str, dict[str, Any]] = {}
    for uname, ucat, urule in UNIT_CHECK_SPECS:
        obs, ok = unit_obs[uname]
        unit_checks[uname] = {"category": ucat, "rule": urule, "observed": obs, "passed": bool(ok)}

    n_prim_holm = sum(1 for r in primary_out.values() if r["summary"]["direction_matched"] and r["holm"]["significant_at_0_05"])
    n_prim_dev = sum(1 for r in primary_out.values() if r["dev_screen_passed"])
    n_sec_bh = sum(1 for r in secondary_out.values() if r["bh"]["confirmed_directional"])
    n_sec_dev = sum(1 for r in secondary_out.values() if r["dev_screen_passed"])
    n_sec_rev = sum(1 for r in secondary_out.values() if r["bh"]["significant_reversal"])
    n_emp_pass = sum(1 for g in empirical_gates.values() if g["passed"])
    n_uc_pass = sum(1 for u in unit_checks.values() if u["passed"])

    overall_pass = bool(
        (n_prim_holm == len(PRIMARY_CONTRASTS) if is_fresh else n_prim_dev == len(PRIMARY_CONTRASTS))
        and n_sec_rev == 0
        and n_emp_pass == len(EMPIRICAL_GATE_SPECS)
        and n_uc_pass == len(UNIT_CHECK_SPECS)
    )

    verdict = {
        "mode": mode,
        "confirmatory": bool(is_fresh),
        "primary_holm_passed": int(n_prim_holm),
        "primary_dev_screen_passed": int(n_prim_dev),
        "primary_holm_total": len(PRIMARY_CONTRASTS),
        "secondary_bh_confirmed": int(n_sec_bh),
        "secondary_dev_screen_passed": int(n_sec_dev),
        "secondary_bh_total": len(SECONDARY_CONTRASTS),
        "secondary_bh_reversals": int(n_sec_rev),
        "empirical_gates_passed": int(n_emp_pass),
        "empirical_gates_total": len(EMPIRICAL_GATE_SPECS),
        "unit_checks_passed": int(n_uc_pass),
        "unit_checks_total": len(UNIT_CHECK_SPECS),
        "overall_pass": overall_pass,
    }

    return {
        "study_id": "d444_cured_learning_and_mouth_integration",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d444_config": dataclasses.asdict(D444Config()),
        "body_config": dataclasses.asdict(S10A2BodyConfig()),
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
    parser = argparse.ArgumentParser(description="Run Stage S10-A2 (d444) Cured LEARNING + MOUTH Study.")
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
            "selection_sha256": lock_doc["selection_sha256"],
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
        hp_doc = run_dev_hyperparam_grid_search(DEV_SEEDS, D444Config(), workers=int(args.workers))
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

    if args.mode == "dev":
        dev_out = art_dir / "results_dev.json"
        # Write provisional results_dev.json BEFORE running full disjointness + internal-dev-hit scan once!
        disj_stub = run_disjointness_audit(hp_path=hp_path, profile_seed=seeds[0])
        results_doc = _aggregate_and_judge(
            args.mode, seeds, per_seed, hp_doc, disj_stub, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
        )
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        # Scan written results_dev.json for any fresh-seed leak (fast JSON scan, zero duplicate subprocess!)
        from check_seed_disjointness import _scan_recursive_any_int  # noqa: E402
        dev_hits: list[tuple[str, int]] = []
        _scan_recursive_any_int(json.loads(dev_out.read_text(encoding="utf-8")), set(FRESH_SEEDS), dev_hits)
        disj_stub["internal_dev_json_hits"] = dev_hits[:20]
        disj_stub["clean"] = bool(disj_stub["clean"] and len(dev_hits) == 0)
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj_stub, indent=2) + "\n", encoding="utf-8")
        results_doc["unit_checks"]["seed_disjointness_clean"]["observed"] = bool(disj_stub["clean"])
        results_doc["unit_checks"]["seed_disjointness_clean"]["passed"] = bool(disj_stub["clean"])
        n_uc_pass = sum(1 for u in results_doc["unit_checks"].values() if u["passed"])
        results_doc["verdict"]["unit_checks_passed"] = int(n_uc_pass)
        results_doc["verdict"]["overall_pass"] = bool(
            results_doc["verdict"]["primary_dev_screen_passed"] == len(PRIMARY_CONTRASTS)
            and results_doc["verdict"]["secondary_bh_reversals"] == 0
            and results_doc["verdict"]["empirical_gates_passed"] == len(EMPIRICAL_GATE_SPECS)
            and n_uc_pass == len(UNIT_CHECK_SPECS)
        )
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        generate_report(dev_out, art_dir / "REPORT_DEV.md")
    else:
        disj = run_disjointness_audit(hp_path=hp_path, profile_seed=seeds[0])
        results_doc = _aggregate_and_judge(
            args.mode, seeds, per_seed, hp_doc, disj, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
        )
        res_out = _PKG_DIR / "results_d444.json"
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
                "status": v["bh"]["status"] if args.mode == "fresh" else ("DEV_SCREEN_OK" if v["dev_screen_passed"] else "DEV_FAIL"),
            }
            for k, v in results_doc["secondary_contrasts_bh_fdr"].items()
        },
        "failed_empirical_gates": [k for k, g in results_doc["empirical_gates"].items() if not g["passed"]],
        "failed_unit_checks": [k for k, u in results_doc["unit_checks"].items() if not u["passed"]],
    }, indent=2))
    return 0 if results_doc["verdict"]["overall_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
