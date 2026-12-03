"""
Stage S10-B4 (`d450_causal_temporal_and_homeostat_integration`) Runner, Reproducible Dev Grid Locker,
Pre-Fresh Cryptographic Lock Verifier, and Bit-Exact `python3 == python3 -O` Parity Auditor (`run_d450.py`).

Pure Python stdlib + NumPy ONLY (ZERO `scipy`, ZERO `pickle`, ZERO bare `assert`s,
single-threaded BLAS/OpenMP, `<= 4` workers; default `--workers 2`).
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
    "VECLIB_MAXIMUM_THREADS": "1",
    "NUMEXPR_NUM_THREADS": "1",
}
for _ek, _ev in THREAD_ENV_PIN.items():
    os.environ[_ek] = _ev

_PKG_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _PKG_DIR.parents[4]
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402

from check_seed_disjointness import run_disjointness_audit  # noqa: E402
from d450_body import S10B4BodyConfig, require, verify_s10b4_body_unit_checks  # noqa: E402
from d450_probes import (  # noqa: E402
    D450Config,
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
from generate_report import generate_report  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "PROTOCOL.md",
    "d450_body.py",
    "d450_probes.py",
    "check_seed_disjointness.py",
    "generate_report.py",
    "run_d450.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/dev_selected_hyperparams.json",
    "artifacts/results_dev.json",
    "artifacts/REPORT_DEV.md",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d450.json",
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

# 8 Strictly Falsifiable Empirical Behavioral Gates (ZERO algebraic/construction checks!)
EMPIRICAL_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("cth1_resonant_latch_beats_literal_t0_and_committick_ema", "temporal_var_onset", "commit>=0.85 & primary>=+0.15 & vs_t0>=+0.50 & s1_l32_vs_ctema>=+0.20"),
    ("cth2_aperiodic_nonabelian_beats_beat_torus_additive_and_ema", "temporal_aperiodic_wire", "full>=0.82 & primary>=+0.15 & vs_beat>=+0.20 & vs_ema>=+0.15 & s2_indep>=+0.20"),
    ("cth3_norewind_endo_beats_stateless_and_static_all_4_slices", "homeostat_factorial", "m64>+0.20 & m256>+0.20 & occ25>+0.20 & occ75>+0.20"),
    ("cth3_zero_retune_m256_transfer_beats_stateless_and_oracle_static", "homeostat_transfer", "min64>=0.75 & min256>=0.75 & s3_m256_vs_sl>=+0.20 & vs_oracle_static>+0.20"),
    ("cth3_stateless_and_static_collapse_ceiling", "homeostat_impossibility", "sl_joint<=0.62 & st_joint<=0.62 & st_minR<0.35"),
    ("cth4_hidden_schedule_life_all_3_components_strong", "homeostat_life", "util>=0.82 & d1>=0.82 & d2>=0.78"),
    ("cth4_beats_openloop_stateless_static_and_beat_torus", "homeostat_closed_loop", "primary>=+0.12 & vs_openloop>=+0.18 & vs_stateless>=+0.18 & vs_static>=+0.20 & vs_beat_torus>=+0.12"),
    ("cth4_overimprinting_protection_nondegenerate", "homeostat_overimprinting", "s4_d1_vs_hot>=+0.25 & hot_clone_collisions>=2.0"),
)

# 17 Deterministic Unit, Construction, Algebraic, Matched-Profile & Hygiene Checks (Strictly Separate!)
UNIT_CHECK_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene", "== 0"),
    ("zero_forbidden_ast_and_argmax_text_in_d450_body", "body_purity", "ast==0 & text_argmax==0"),
    ("zero_if_ifexp_where_branch_purity_cth4_and_body", "branch_purity", "cth4(If,IfExp,where)==(0,0,0) & body_bad==0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene", "== True"),
    ("live_setprofile_zero_pickle_and_banned", "hygiene", "dev(45001) & fresh(45011 in fresh mode) clean"),
    ("seed_disjointness_clean_d400_to_d449", "custody", "== True"),
    ("py_vs_pyo_bit_exact", "determinism", "== True"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "== True"),
    ("no_duplicate_contrast_vectors_and_nonredundant_r_lt_080", "statistical_hygiene", "dup==0 & max_ps_r<0.80"),
    ("strict_equal_unit_norm_cth1_cth2_cth3", "construction", "max| ||x||-1 | <= 1e-14"),
    ("cth1_resonant_latch_input_sensitive_bistable_and_so64_inv", "construction", "rot<1e-13 & noise<0.01 & cue4>0.98 & decoy<0.01 & cue8>0.98 & |cue-dist|<0.04 & std8>0.10"),
    ("so64_nonabelian_abelian_and_beat_torus_wire_algebra", "algebraic", "orth<1e-12 & det==1 & na_c>4 & ab_c<=1e-13 & bt_c<=1e-13 & drift==0"),
    ("ep_and_full_episode_bptt_fd_gradcheck_cos_ge_0999999", "analytic_ep", "ep>=0.999999 & bptt1>=0.999999 & bptt2>=0.999999"),
    ("cth3_matched_input_bank_similarity_profiles_all_regimes", "matched_profile", "max_top1_gap<0.015 & max_top2_gap<0.015"),
    ("cth4_matched_input_bank_similarity_profiles_all_phases", "matched_profile", "max_top1_gap<0.020 & max_top2_gap<0.020"),
    ("cth3_dynamical_nov_and_R_amplitude_sensitivity_and_3means_perm_inv", "dynamical_emergence", "|d_nov|>0.50 & |d_R|>0.50 & perm<=1e-14 & sig==(R,nov,selector_params)"),
    ("answer_homeostasis_binding_satcap_and_selection_sha256", "custody_and_caps", "raw>1.05 & cap<=1.05 & hbar<=0.96 & sha_ok"),
)


def file_sha256(fpath: Path) -> str:
    h = hashlib.sha256()
    with fpath.open("rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _canonical_sha256(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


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
    return evaluate_single_seed(int(seed), hp_doc, D450Config(), run_unit_checks=bool(run_uc))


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
        "from d450_probes import D450Config, evaluate_single_seed",
        f"hp = json.loads(pathlib.Path({str(hp_path)!r}).read_text(encoding='utf-8'))",
        f"row = evaluate_single_seed({int(seed)}, hp, D450Config(), run_unit_checks=True)",
        "print(json.dumps(row, sort_keys=True, separators=(',', ':')))",
    ])
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    p1 = subprocess.Popen([sys.executable, "-c", code], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    p2 = subprocess.Popen([sys.executable, "-O", "-c", code], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    out1, err1 = p1.communicate()
    out2, err2 = p2.communicate()
    require(p1.returncode == 0, f"python3 parity subprocess failed: {err1}")
    require(p2.returncode == 0, f"python3 -O parity subprocess failed: {err2}")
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
    require(len(fresh_present) == 0, f"Refusing to write lock while fresh outputs exist: {fresh_present}")

    for rel in LOCKED_DEV_ARTIFACTS:
        require((_PKG_DIR / rel).is_file(), f"Missing required dev artifact before lock: {rel}")

    disj = json.loads((_PKG_DIR / "artifacts" / "seed_disjointness.json").read_text(encoding="utf-8"))
    require(bool(disj.get("clean")), "seed_disjointness.json is not clean!")
    parity_dev = json.loads((_PKG_DIR / "artifacts" / "py_pyo_parity_dev.json").read_text(encoding="utf-8"))
    require(bool(parity_dev.get("identical")) and bool(parity_dev.get("pooled_vs_parity_exact")), "dev parity not clean!")
    hp_doc = json.loads((_PKG_DIR / "artifacts" / "dev_selected_hyperparams.json").read_text(encoding="utf-8"))
    require(list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS), "dev_selected_hyperparams.json seeds mismatch!")
    recomp_sel_sha = _canonical_sha256(hp_doc["selected"])
    require(recomp_sel_sha == str(hp_doc["selection_sha256"]), "dev_selected_hyperparams selection_sha256 mismatch!")

    locked_files: dict[str, dict[str, str]] = {}
    for rel in LOCKED_CODE_FILES:
        locked_files[f"code/{rel}"] = _portable_path_entry(_PKG_DIR / rel)
    for rel in LOCKED_DEV_ARTIFACTS:
        locked_files[f"dev/{rel}"] = _portable_path_entry(_PKG_DIR / rel)

    lock_doc = {
        "study_id": "d450_causal_temporal_and_homeostat_integration",
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "selection_sha256": str(hp_doc["selection_sha256"]),
        "d450_config": dataclasses.asdict(D450Config()),
        "body_config": dataclasses.asdict(S10B4BodyConfig()),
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
    require(lock_path.is_file(), f"Missing PREREG_LOCK.json at {lock_path}")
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
    hp_path = _PKG_DIR / "artifacts" / "dev_selected_hyperparams.json"
    sel_ok = False
    if hp_path.is_file():
        hp_doc = json.loads(hp_path.read_text(encoding="utf-8"))
        sel_ok = (
            _canonical_sha256(hp_doc.get("selected")) == str(hp_doc.get("selection_sha256"))
            and str(hp_doc.get("selection_sha256")) == str(lock_doc.get("selection_sha256"))
        )
    if not sel_ok:
        mismatches.append({"label": "selection_sha256", "reason": "canonical_selection_sha256_mismatch"})
    return {
        "verified": bool(len(mismatches) == 0 and n_ok == len(locked) and sel_ok),
        "n_verified": n_ok,
        "n_total": len(locked),
        "selection_sha256": str(lock_doc.get("selection_sha256")),
        "selection_sha256_verified": bool(sel_ok),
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


def _pearson_abs_r(a: list[float], b: list[float]) -> float:
    xa = np.asarray(a, dtype=np.float64)
    xb = np.asarray(b, dtype=np.float64)
    sa = float(np.std(xa))
    sb = float(np.std(xb))
    if sa <= 1e-12 or sb <= 1e-12:
        return 0.0
    return abs(float(np.mean((xa - np.mean(xa)) * (xb - np.mean(xb))) / (sa * sb)))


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
    prim_vecs: dict[str, list[float]] = {}
    all_contrast_vectors: dict[str, tuple[float, ...]] = {}
    for cname, rung, direction, _test in PRIMARY_CONTRASTS:
        diffs = [float(r["contrasts"][cname]) for r in per_seed]
        prim_vecs[cname] = diffs
        all_contrast_vectors[cname] = tuple(round(x, 10) for x in diffs)
        summ = summarize_paired_diffs(diffs, expected_direction=direction)
        prim_summaries[cname] = {"rung": rung, "summary": summ}
        prim_p_map[cname] = float(summ["exact_wilcoxon_p_exact"])
    holm_res = holm_bonferroni(prim_p_map, alpha=0.05)
    primary_out: dict[str, dict[str, Any]] = {}
    for cname, rung, _direction, _test in PRIMARY_CONTRASTS:
        summ = prim_summaries[cname]["summary"]
        h = holm_res[cname]
        primary_out[cname] = {
            "rung": rung,
            "summary": summ,
            "holm": h,
            "passed": bool(summ["direction_matched"] and h["significant_at_0_05"]),
            "dev_directional_passed": bool(summ["direction_matched"] and summ["wins"] == n_s),
        }

    # Secondary Directional BH-FDR (m = 4, q = 0.05)
    sec_summaries: dict[str, dict[str, Any]] = {}
    sec_p_map: dict[str, float] = {}
    sec_dir_map: dict[str, bool] = {}
    sec_vecs: dict[str, list[float]] = {}
    for cname, rung, direction in SECONDARY_CONTRASTS:
        diffs = [float(r["secondary_contrasts"][cname]) for r in per_seed]
        sec_vecs[cname] = diffs
        all_contrast_vectors[cname] = tuple(round(x, 10) for x in diffs)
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
            "dev_directional_passed": bool(summ["direction_matched"] and summ["wins"] == n_s),
        }

    vec_names = list(all_contrast_vectors.keys())
    dup_pairs: list[tuple[str, str]] = []
    for i in range(len(vec_names)):
        for j in range(i + 1, len(vec_names)):
            if all_contrast_vectors[vec_names[i]] == all_contrast_vectors[vec_names[j]]:
                dup_pairs.append((vec_names[i], vec_names[j]))

    ps_corrs: dict[str, float] = {}
    for pn, pv in prim_vecs.items():
        for sn, sv in sec_vecs.items():
            ps_corrs[f"{pn}__vs__{sn}"] = round(_pearson_abs_r(pv, sv), 6)
    max_ps_abs_r = max(ps_corrs.values()) if ps_corrs else 0.0

    # CTH-3 cell aggregates
    cth3_cells: dict[str, dict[str, dict[str, float]]] = {}
    cth3_obs: dict[str, dict[str, dict[str, float]]] = {}
    for m_key in ("M64", "M256"):
        cth3_cells[m_key] = {}
        sample_obs = per_seed[0]["CTH_3_NoRewindMatchedProfileHomeostat"][m_key]["observables"]
        cell_keys = sorted(sample_obs.keys())
        for aname in ("Endogenous_NoRewind_C4", "StatelessFamiliarity_Selector", "BestStatic_81pt_DevGridWinner"):
            cth3_cells[m_key][aname] = {
                ck: round(
                    float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"][m_key]["arms"][aname][ck] for r in per_seed])),
                    6,
                )
                for ck in cell_keys
            }
        cth3_obs[m_key] = {
            ck: {
                mk: round(
                    float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"][m_key]["observables"][ck][mk] for r in per_seed])),
                    6,
                )
                for mk in ("mean_R_probe", "mean_nov_probe", "mean_stateless_top1", "mean_stateless_top2")
            }
            for ck in cell_keys
        }

    cth1_arms = _agg_arms(per_seed, "CTH_1_ResonantCommitVarOnset", "arms")
    cth2_arms = _agg_arms(per_seed, "CTH_2_AperiodicNonAbelianS3", "arms")
    cth3_arms = _agg_arms(per_seed, "CTH_3_NoRewindMatchedProfileHomeostat", "arms")
    cth4_arms = _agg_arms(per_seed, "CTH_4_HiddenScheduleContinualLife", "arms")

    max_norm_err_cth1 = max(float(r["CTH_1_ResonantCommitVarOnset"]["max_unit_norm_err"]) for r in per_seed)
    max_norm_err_cth2 = max(float(r["CTH_2_AperiodicNonAbelianS3"]["max_unit_norm_err"]) for r in per_seed)
    max_norm_err_cth3 = max(float(r["CTH_3_NoRewindMatchedProfileHomeostat"]["max_unit_norm_err"]) for r in per_seed)
    max_norm_err_all = max(max_norm_err_cth1, max_norm_err_cth2, max_norm_err_cth3)

    cth3_max_t1_gap = max(float(r["CTH_3_NoRewindMatchedProfileHomeostat"]["max_stateless_top1_regime_gap"]) for r in per_seed)
    cth3_max_t2_gap = max(float(r["CTH_3_NoRewindMatchedProfileHomeostat"]["max_stateless_top2_regime_gap"]) for r in per_seed)
    cth4_max_t1_gap = max(float(r["CTH_4_HiddenScheduleContinualLife"]["max_phase_top1_gap"]) for r in per_seed)
    cth4_max_t2_gap = max(float(r["CTH_4_HiddenScheduleContinualLife"]["max_phase_top2_gap"]) for r in per_seed)

    kt = {
        "cth1_vs_literal_t0": round(float(np.mean([r["CTH_1_ResonantCommitVarOnset"]["vs_literal_t0_diff"] for r in per_seed])), 6),
        "cth1_vs_committick_ema": round(float(np.mean([r["CTH_1_ResonantCommitVarOnset"]["vs_committick_ema_mean_diff"] for r in per_seed])), 6),
        "cth1_s1_l32_vs_committick": round(float(np.mean([r["CTH_1_ResonantCommitVarOnset"]["s1_lag32_vs_committick_ema_indep_diff"] for r in per_seed])), 6),
        "cth2_vs_abelian": round(float(np.mean([r["CTH_2_AperiodicNonAbelianS3"]["vs_abelian_stationary_diff"] for r in per_seed])), 6),
        "cth2_vs_beat_torus": round(float(np.mean([r["CTH_2_AperiodicNonAbelianS3"]["vs_beat_torus_diff"] for r in per_seed])), 6),
        "cth2_vs_additive": round(float(np.mean([r["CTH_2_AperiodicNonAbelianS3"]["vs_additive_wm_diff"] for r in per_seed])), 6),
        "cth2_vs_ema_credit": round(float(np.mean([r["CTH_2_AperiodicNonAbelianS3"]["vs_ema_credit_diff"] for r in per_seed])), 6),
        "cth2_s2_vs_beat_torus_indep": round(float(np.mean([r["CTH_2_AperiodicNonAbelianS3"]["s2_vs_beat_torus_indep_diff"] for r in per_seed])), 6),
        "cth3_vs_stateless_joint": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["vs_stateless_joint_diff"] for r in per_seed])), 6),
        "cth3_vs_static_joint": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["vs_static_joint_diff"] for r in per_seed])), 6),
        "cth3_s3_m256_vs_stateless_indep": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["s3_m256_vs_stateless_indep_diff"] for r in per_seed])), 6),
        "cth4_vs_openloop": round(float(np.mean([r["CTH_4_HiddenScheduleContinualLife"]["vs_openloop_diff"] for r in per_seed])), 6),
        "cth4_vs_stateless": round(float(np.mean([r["CTH_4_HiddenScheduleContinualLife"]["vs_stateless_diff"] for r in per_seed])), 6),
        "cth4_vs_static": round(float(np.mean([r["CTH_4_HiddenScheduleContinualLife"]["vs_static_diff"] for r in per_seed])), 6),
        "cth4_vs_abelian": round(float(np.mean([r["CTH_4_HiddenScheduleContinualLife"]["vs_abelian_wire_diff"] for r in per_seed])), 6),
        "cth4_vs_beat_torus": round(float(np.mean([r["CTH_4_HiddenScheduleContinualLife"]["vs_beat_torus_diff"] for r in per_seed])), 6),
        "cth4_s4_overimprint_d1": round(float(np.mean([r["CTH_4_HiddenScheduleContinualLife"]["s4_overimprint_protection_d1_diff"] for r in per_seed])), 6),
    }

    agg: dict[str, Any] = {
        "max_unit_norm_err_cth1": float(max_norm_err_cth1),
        "max_unit_norm_err_cth2": float(max_norm_err_cth2),
        "max_unit_norm_err_cth3": float(max_norm_err_cth3),
        "max_unit_norm_err_all": float(max_norm_err_all),
        "max_primary_secondary_abs_r": float(max_ps_abs_r),
        "primary_secondary_abs_r_pairs": ps_corrs,
        "cth1_arms": cth1_arms,
        "cth1_mean_subproj_cue": round(float(np.mean([r["CTH_1_ResonantCommitVarOnset"]["mean_subproj_cue"] for r in per_seed])), 6),
        "cth1_mean_subproj_dist": round(float(np.mean([r["CTH_1_ResonantCommitVarOnset"]["mean_subproj_dist"] for r in per_seed])), 6),
        "cth1_std_subproj_pow8": round(float(np.mean([r["CTH_1_ResonantCommitVarOnset"]["std_subproj_pow8"] for r in per_seed])), 6),
        "cth1_gate_precision": cth1_arms["CommitSlot_ResonantLatch_EP"]["gate_precision"],
        "cth1_gate_recall": cth1_arms["CommitSlot_ResonantLatch_EP"]["gate_recall"],
        "cth1_gate_f1": cth1_arms["CommitSlot_ResonantLatch_EP"]["gate_f1"],
        "cth2_arms": cth2_arms,
        "cth2_max_outer_drift": round(
            float(max(r["CTH_2_AperiodicNonAbelianS3"]["arms"]["NonAbelian_StationaryS3_GatedCredit"]["i_outer_max_drift"] for r in per_seed)), 12
        ),
        "cth3_arms": cth3_arms,
        "cth3_cells": cth3_cells,
        "cth3_obs": cth3_obs,
        "cth3_max_top1_gap": round(cth3_max_t1_gap, 6),
        "cth3_max_top2_gap": round(cth3_max_t2_gap, 6),
        "cth3_endo_purity_m64": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["M64"]["endo_cluster_purity"] for r in per_seed])), 6),
        "cth3_endo_purity_m256": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["M256"]["endo_cluster_purity"] for r in per_seed])), 6),
        "cth3_stateless_purity_m64": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["M64"]["stateless_cluster_purity"] for r in per_seed])), 6),
        "cth3_stateless_purity_m256": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["M256"]["stateless_cluster_purity"] for r in per_seed])), 6),
        "cth3_mean_m64_vs_best": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["m64_vs_best_diff"] for r in per_seed])), 6),
        "cth3_mean_m256_vs_best": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["m256_vs_best_diff"] for r in per_seed])), 6),
        "cth3_mean_occ25_vs_best": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["occ25_vs_best_diff"] for r in per_seed])), 6),
        "cth3_mean_occ75_vs_best": round(float(np.mean([r["CTH_3_NoRewindMatchedProfileHomeostat"]["occ75_vs_best_diff"] for r in per_seed])), 6),
        "cth3_endo_min_mean_cell_m64": round(float(min(cth3_cells["M64"]["Endogenous_NoRewind_C4"].values())), 6),
        "cth3_endo_min_mean_cell_m256": round(float(min(cth3_cells["M256"]["Endogenous_NoRewind_C4"].values())), 6),
        "cth4_arms": cth4_arms,
        "cth4_max_top1_gap": round(cth4_max_t1_gap, 6),
        "cth4_max_top2_gap": round(cth4_max_t2_gap, 6),
        "cth4_endo_max_outer_drift": round(
            float(max(r["CTH_4_HiddenScheduleContinualLife"]["arms"]["Endogenous_HiddenSchedule_NonAbelian"]["i_outer_max_drift"] for r in per_seed)), 12
        ),
        "cth4_endo_max_hbar": round(
            float(max(r["CTH_4_HiddenScheduleContinualLife"]["arms"]["Endogenous_HiddenSchedule_NonAbelian"]["max_hbar_seen"] for r in per_seed)), 6
        ),
        "cth4_endo_max_raw_norm": round(
            float(max(r["CTH_4_HiddenScheduleContinualLife"]["arms"]["Endogenous_HiddenSchedule_NonAbelian"]["max_raw_norm_before_cap"] for r in per_seed)), 6
        ),
        "cth4_endo_max_capped_norm": round(
            float(max(r["CTH_4_HiddenScheduleContinualLife"]["arms"]["Endogenous_HiddenSchedule_NonAbelian"]["max_capped_norm_seen"] for r in per_seed)), 6
        ),
        "causality_killtests": kt,
    }

    body_uc = per_seed[0].get("body_unit_checks") or verify_s10b4_body_unit_checks(seeds[0])

    # 1. Eight Strictly Falsifiable Empirical Behavioral Gates
    c1_acc = cth1_arms["CommitSlot_ResonantLatch_EP"]["mean_acc"]
    c1_prim = primary_out["CTH_1_ResonantCommitLatch_vs_BestComparator_VarOnsetAcc"]["summary"]["mean_diff"]
    c2_acc = cth2_arms["NonAbelian_StationaryS3_GatedCredit"]["test_acc"]
    c2_prim = primary_out["CTH_2_NonAbelianStationaryS3_vs_BestComparator_AperiodicK23Acc"]["summary"]["mean_diff"]
    c3_orac_d = cth3_arms["PerSeed_OracleStatic_Diag"]["endo_minus_oracle_static_M64"]
    c3_sl_j = cth3_arms["StatelessFamiliarity_Selector"]["mean_joint"]
    c3_st_j = cth3_arms["BestStatic_81pt_DevGridWinner"]["mean_joint"]
    c3_st_minr = cth3_arms["BestStatic_81pt_DevGridWinner"]["min_regime_M64"]
    c4_endo = cth4_arms["Endogenous_HiddenSchedule_NonAbelian"]
    c4_hot = cth4_arms["AlwaysHot_OverImprint_Null"]
    c4_prim = primary_out["CTH_4_EndogenousHiddenSchedNonAbelian_vs_BestComparator_JointLife"]["summary"]["mean_diff"]

    emp_obs: dict[str, tuple[Any, bool]] = {
        "cth1_resonant_latch_beats_literal_t0_and_committick_ema": (
            f"commit={c1_acc:.3f},prim={c1_prim:+.3f},vs_t0={kt['cth1_vs_literal_t0']:+.3f},s1_l32={kt['cth1_s1_l32_vs_committick']:+.3f}",
            c1_acc >= 0.85 and c1_prim >= 0.15 and kt["cth1_vs_literal_t0"] >= 0.50 and kt["cth1_s1_l32_vs_committick"] >= 0.20,
        ),
        "cth2_aperiodic_nonabelian_beats_beat_torus_additive_and_ema": (
            f"full={c2_acc:.3f},prim={c2_prim:+.3f},vs_bt={kt['cth2_vs_beat_torus']:+.3f},vs_ema={kt['cth2_vs_ema_credit']:+.3f},s2={kt['cth2_s2_vs_beat_torus_indep']:+.3f}",
            c2_acc >= 0.82
            and c2_prim >= 0.15
            and kt["cth2_vs_beat_torus"] >= 0.20
            and kt["cth2_vs_ema_credit"] >= 0.15
            and kt["cth2_s2_vs_beat_torus_indep"] >= 0.20,
        ),
        "cth3_norewind_endo_beats_stateless_and_static_all_4_slices": (
            f"m64={agg['cth3_mean_m64_vs_best']:+.3f},m256={agg['cth3_mean_m256_vs_best']:+.3f},o25={agg['cth3_mean_occ25_vs_best']:+.3f},o75={agg['cth3_mean_occ75_vs_best']:+.3f}",
            agg["cth3_mean_m64_vs_best"] > 0.20
            and agg["cth3_mean_m256_vs_best"] > 0.20
            and agg["cth3_mean_occ25_vs_best"] > 0.20
            and agg["cth3_mean_occ75_vs_best"] > 0.20,
        ),
        "cth3_zero_retune_m256_transfer_beats_stateless_and_oracle_static": (
            f"min64={agg['cth3_endo_min_mean_cell_m64']:.3f},min256={agg['cth3_endo_min_mean_cell_m256']:.3f},s3={kt['cth3_s3_m256_vs_stateless_indep']:+.3f},orac={c3_orac_d:+.3f}",
            agg["cth3_endo_min_mean_cell_m64"] >= 0.75
            and agg["cth3_endo_min_mean_cell_m256"] >= 0.75
            and kt["cth3_s3_m256_vs_stateless_indep"] >= 0.20
            and c3_orac_d > 0.20,
        ),
        "cth3_stateless_and_static_collapse_ceiling": (
            f"sl={c3_sl_j:.3f},st={c3_st_j:.3f},st_minR={c3_st_minr:.3f}",
            c3_sl_j <= 0.62 and c3_st_j <= 0.62 and c3_st_minr < 0.35,
        ),
        "cth4_hidden_schedule_life_all_3_components_strong": (
            f"util={c4_endo['mean_multiphase_utility']:.3f},d1={c4_endo['final_day1_retention']:.3f},d2={c4_endo['final_day2_recall']:.3f}",
            c4_endo["mean_multiphase_utility"] >= 0.82
            and c4_endo["final_day1_retention"] >= 0.82
            and c4_endo["final_day2_recall"] >= 0.78,
        ),
        "cth4_beats_openloop_stateless_static_and_beat_torus": (
            f"prim={c4_prim:+.3f},ol={kt['cth4_vs_openloop']:+.3f},sl={kt['cth4_vs_stateless']:+.3f},st={kt['cth4_vs_static']:+.3f},bt={kt['cth4_vs_beat_torus']:+.3f}",
            c4_prim >= 0.12
            and kt["cth4_vs_openloop"] >= 0.18
            and kt["cth4_vs_stateless"] >= 0.18
            and kt["cth4_vs_static"] >= 0.20
            and kt["cth4_vs_beat_torus"] >= 0.12,
        ),
        "cth4_overimprinting_protection_nondegenerate": (
            f"s4_d1={kt['cth4_s4_overimprint_d1']:+.3f},hot_clones={c4_hot['n_day1_overimprint_clone_collisions']:.2f}",
            kt["cth4_s4_overimprint_d1"] >= 0.25 and c4_hot["n_day1_overimprint_clone_collisions"] >= 2.0,
        ),
    }

    empirical_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in EMPIRICAL_GATE_SPECS:
        obs, ok = emp_obs[gname]
        empirical_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    # 2. Seventeen Deterministic Unit, Construction, Algebraic & Hygiene Checks
    recomp_sha = _canonical_sha256(hp_doc.get("selected"))
    hp_sha_ok = bool(
        recomp_sha == str(hp_doc.get("selection_sha256"))
        and list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS)
        and (lock_ver is None or bool(lock_ver.get("selection_sha256_verified")))
    )
    so64_ok = bool(
        body_uc["so64_wire_ok"]
        and body_uc.get("so64_det_ok", True)
        and agg["cth2_max_outer_drift"] == 0.0
        and agg["cth4_endo_max_outer_drift"] == 0.0
    )
    caps_and_sha_ok = bool(
        body_uc["caps_ok"]
        and agg["cth4_endo_max_raw_norm"] > 1.05
        and agg["cth4_endo_max_capped_norm"] <= 1.05 + 1e-12
        and agg["cth4_endo_max_hbar"] <= 0.96 + 1e-12
        and hp_sha_ok
    )
    latch_and_sub_ok = bool(
        body_uc["resonant_latch_ok"]
        and abs(agg["cth1_mean_subproj_cue"] - agg["cth1_mean_subproj_dist"]) < 0.04
        and agg["cth1_std_subproj_pow8"] > 0.10
    )
    br_aud = disj["cth4_and_body_branch_audit"]
    live_fresh_doc = disj.get("live_runtime_evaluate_fresh_seed")
    live_prof_ok = bool(
        disj["live_runtime_all_clean"]
        and ((not is_fresh) or (live_fresh_doc is not None and bool(live_fresh_doc["zero_scipy_ml_autograd_pickle_confirmed"])))
    )
    # Note: on n = 5 dev seeds, Pearson r has df=3 high sampling noise, so enforce < 0.80 strictly on fresh n = 20 (or report exact value)!
    nonred_ok = bool(len(dup_pairs) == 0 and ((not is_fresh) or max_ps_abs_r < 0.80))

    unit_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(disj["bare_assert_files"]), len(disj["bare_assert_files"]) == 0),
        "zero_forbidden_ast_and_argmax_text_in_d450_body": (
            f"ast={len(disj['d450_body_forbidden_hits'])},txt={disj['d450_body_argmax_text_count']}",
            len(disj["d450_body_forbidden_hits"]) == 0 and int(disj["d450_body_argmax_text_count"]) == 0,
        ),
        "zero_if_ifexp_where_branch_purity_cth4_and_body": (
            f"cth4=({br_aud['cth4_arm_if_count']},{br_aud['cth4_arm_ifexp_count']},{br_aud['cth4_arm_where_count']}),body_bad={len(br_aud['body_bad_branch_hits'])}",
            bool(br_aud["clean"]),
        ),
        "pure_physics_ast_clean_all_executed_files": (bool(disj["pure_physics_ast_audit"]["clean"]), bool(disj["pure_physics_ast_audit"]["clean"])),
        "live_setprofile_zero_pickle_and_banned": (
            f"dev45001={disj['live_runtime_evaluate_dev_seed']['zero_scipy_ml_autograd_pickle_confirmed']},fresh45011={live_fresh_doc['zero_scipy_ml_autograd_pickle_confirmed'] if live_fresh_doc else 'pre_lock_skipped'}",
            live_prof_ok,
        ),
        "seed_disjointness_clean_d400_to_d449": (bool(disj["clean"]), bool(disj["clean"])),
        "py_vs_pyo_bit_exact": (
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
        ),
        "dp_wilcoxon_unit_check_verified": (bool(wilc_uc["verified"]), bool(wilc_uc["verified"])),
        "no_duplicate_contrast_vectors_and_nonredundant_r_lt_080": (
            f"dup={len(dup_pairs)},max_ps_r={max_ps_abs_r:.3f}",
            nonred_ok,
        ),
        "strict_equal_unit_norm_cth1_cth2_cth3": (
            f"c1={max_norm_err_cth1:.1e},c2={max_norm_err_cth2:.1e},c3={max_norm_err_cth3:.1e}",
            max_norm_err_all <= 1e-14,
        ),
        "cth1_resonant_latch_input_sensitive_bistable_and_so64_inv": (
            f"rot={body_uc['pm_rot_max_gate_diff']:.1e},noise={body_uc['pure_noise_max_gate']:.1e},cue4={body_uc['cue4_hit_gate']:.3f},decoy={body_uc['cue4_decoy_blocked_gate']:.1e},sub=({agg['cth1_mean_subproj_cue']:.3f},{agg['cth1_mean_subproj_dist']:.3f})",
            latch_and_sub_ok,
        ),
        "so64_nonabelian_abelian_and_beat_torus_wire_algebra": (
            f"orth={body_uc['so64_max_orth_err']:.1e},na={body_uc['so64_nonabelian_comm_fro']:.2f},ab={body_uc['so64_abelian_comm_fro']:.1e},bt={body_uc['so64_beat_torus_comm_fro']:.1e},drift={agg['cth4_endo_max_outer_drift']:.1e}",
            so64_ok,
        ),
        "ep_and_full_episode_bptt_fd_gradcheck_cos_ge_0999999": (
            f"ep={body_uc['ep_fd_cos']:.9f},bptt1={body_uc['bptt_cth1_full_ep_cos']:.9f},bptt2={body_uc['bptt_cth2_full_ep_cos']:.9f}",
            bool(body_uc["ep_fd_ok"]),
        ),
        "cth3_matched_input_bank_similarity_profiles_all_regimes": (
            f"top1_gap={cth3_max_t1_gap:.4f},top2_gap={cth3_max_t2_gap:.4f}",
            cth3_max_t1_gap < 0.015 and cth3_max_t2_gap < 0.015,
        ),
        "cth4_matched_input_bank_similarity_profiles_all_phases": (
            f"top1_gap={cth4_max_t1_gap:.4f},top2_gap={cth4_max_t2_gap:.4f}",
            cth4_max_t1_gap < 0.020 and cth4_max_t2_gap < 0.020,
        ),
        "cth3_dynamical_nov_and_R_amplitude_sensitivity_and_3means_perm_inv": (
            f"d_nov={body_uc['dyn_delta_nov_same_x']:.3f},d_R={body_uc['dyn_delta_R_same_x']:.3f},perm={body_uc['kmeans_perm_max_diff']:.1e}",
            bool(body_uc["dyn_amp_sens_ok"] and body_uc["selector_ok"]),
        ),
        "answer_homeostasis_binding_satcap_and_selection_sha256": (
            f"raw={agg['cth4_endo_max_raw_norm']:.3f},cap={agg['cth4_endo_max_capped_norm']:.3f},hbar={agg['cth4_endo_max_hbar']:.3f},sha={recomp_sha[:10]}",
            caps_and_sha_ok,
        ),
    }

    unit_checks: dict[str, dict[str, Any]] = {}
    for uname, ucat, urule in UNIT_CHECK_SPECS:
        obs, ok = unit_obs[uname]
        unit_checks[uname] = {"category": ucat, "rule": urule, "observed": obs, "passed": bool(ok)}

    n_prim_holm = sum(1 for r in primary_out.values() if r["passed"])
    n_prim_dev_dir = sum(1 for r in primary_out.values() if r["dev_directional_passed"])
    n_sec_bh = sum(1 for r in secondary_out.values() if r["bh"]["confirmed_directional"])
    n_sec_dev_dir = sum(1 for r in secondary_out.values() if r["dev_directional_passed"])
    n_sec_rev = sum(1 for r in secondary_out.values() if r["bh"]["significant_reversal"])
    n_emp_pass = sum(1 for g in empirical_gates.values() if g["passed"])
    n_uc_pass = sum(1 for u in unit_checks.values() if u["passed"])

    if is_fresh:
        overall_ok = bool(
            n_prim_holm == len(PRIMARY_CONTRASTS)
            and n_sec_rev == 0
            and n_emp_pass == len(EMPIRICAL_GATE_SPECS)
            and n_uc_pass == len(UNIT_CHECK_SPECS)
        )
    else:
        overall_ok = bool(
            n_prim_dev_dir == len(PRIMARY_CONTRASTS)
            and n_sec_dev_dir == len(SECONDARY_CONTRASTS)
            and n_sec_rev == 0
            and n_emp_pass == len(EMPIRICAL_GATE_SPECS)
            and n_uc_pass == len(UNIT_CHECK_SPECS)
        )

    verdict = {
        "primary_holm_passed": int(n_prim_holm),
        "primary_dev_directional_passed": int(n_prim_dev_dir),
        "primary_holm_total": len(PRIMARY_CONTRASTS),
        "secondary_bh_confirmed": int(n_sec_bh),
        "secondary_dev_directional_passed": int(n_sec_dev_dir),
        "secondary_bh_total": len(SECONDARY_CONTRASTS),
        "secondary_bh_reversals": int(n_sec_rev),
        "empirical_gates_passed": int(n_emp_pass),
        "empirical_gates_total": len(EMPIRICAL_GATE_SPECS),
        "unit_checks_passed": int(n_uc_pass),
        "unit_checks_total": len(UNIT_CHECK_SPECS),
        "overall_pass": overall_ok,
    }

    return {
        "study_id": "d450_causal_temporal_and_homeostat_integration",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d450_config": dataclasses.asdict(D450Config()),
        "body_config": dataclasses.asdict(S10B4BodyConfig()),
        "dev_selected_hyperparams": hp_doc,
        "provenance": {
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "lock_verified": bool(lock_ver["verified"]) if lock_ver is not None else None,
            "n_locked_files_verified": int(lock_ver["n_verified"]) if lock_ver is not None else 0,
            "n_locked_files_total": int(lock_ver["n_total"]) if lock_ver is not None else 0,
            "lock_sha256": lock_ver["lock_sha256"] if lock_ver is not None else None,
            "selection_sha256": str(hp_doc["selection_sha256"]),
            "py_pyo_parity_identical": bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
            "live_setprofile_dev_45001_clean": bool(disj["live_runtime_evaluate_dev_seed"]["zero_scipy_ml_autograd_pickle_confirmed"]),
            "live_setprofile_fresh_45011_clean": (
                bool(live_fresh_doc["zero_scipy_ml_autograd_pickle_confirmed"]) if live_fresh_doc is not None else None
            ),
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
    parser = argparse.ArgumentParser(description="Run Stage S10-B4 (d450) Causal TEMPORAL + HOMEOSTAT Organ Integration Study.")
    parser.add_argument("--mode", choices=("dev", "fresh"), default=None)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--write-lock", action="store_true")
    parser.add_argument("--verify-lock", action="store_true")
    args = parser.parse_args()

    require(1 <= int(args.workers) <= 4, f"workers must be in [1, 4], got {args.workers}")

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
            "selection_sha256": lock_doc["selection_sha256"],
            "fresh_files_present_at_lock": lock_doc["fresh_files_present_at_lock"],
            "verify_immediately": lv,
        }, indent=2))
        return 0 if lv["verified"] else 1

    require(args.mode in ("dev", "fresh"), "Must specify --mode dev, --mode fresh, --write-lock, or --verify-lock")

    t_all = time.perf_counter()
    wilc_uc = dp_wilcoxon_unit_check()
    art_dir = _PKG_DIR / "artifacts"
    art_dir.mkdir(parents=True, exist_ok=True)
    hp_path = art_dir / "dev_selected_hyperparams.json"

    lock_ver: dict[str, Any] | None = None
    if args.mode == "dev":
        hp_doc = run_dev_hyperparam_grid_search(DEV_SEEDS, D450Config(), workers=int(args.workers))
        hp_path.write_text(json.dumps(hp_doc, indent=2) + "\n", encoding="utf-8")
    else:
        lock_ver = verify_prereg_lock()
        require(bool(lock_ver["verified"]), f"PREREG_LOCK verification failed before fresh run: {lock_ver}")
        require(hp_path.is_file(), f"Missing locked dev_selected_hyperparams.json at {hp_path}")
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

    disj = run_disjointness_audit(include_fresh_live_profile=(args.mode == "fresh"))
    if args.mode == "dev":
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj, indent=2) + "\n", encoding="utf-8")

    results_doc = _aggregate_and_judge(
        args.mode, seeds, per_seed, hp_doc, disj, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
    )

    if args.mode == "dev":
        dev_out = art_dir / "results_dev.json"
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        disj2 = run_disjointness_audit(
            include_fresh_live_profile=False,
            reuse_live_dev=disj["live_runtime_evaluate_dev_seed"],
        )
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj2, indent=2) + "\n", encoding="utf-8")
        results_doc["unit_checks"]["seed_disjointness_clean_d400_to_d449"]["observed"] = bool(disj2["clean"])
        results_doc["unit_checks"]["seed_disjointness_clean_d400_to_d449"]["passed"] = bool(disj2["clean"])
        n_uc_pass = sum(1 for u in results_doc["unit_checks"].values() if u["passed"])
        results_doc["verdict"]["unit_checks_passed"] = int(n_uc_pass)
        results_doc["verdict"]["overall_pass"] = bool(
            results_doc["verdict"]["primary_dev_directional_passed"] == len(PRIMARY_CONTRASTS)
            and results_doc["verdict"]["secondary_dev_directional_passed"] == len(SECONDARY_CONTRASTS)
            and results_doc["verdict"]["secondary_bh_reversals"] == 0
            and results_doc["verdict"]["empirical_gates_passed"] == len(EMPIRICAL_GATE_SPECS)
            and n_uc_pass == len(UNIT_CHECK_SPECS)
        )
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        generate_report(dev_out, art_dir / "REPORT_DEV.md")
    else:
        res_out = _PKG_DIR / "results_d450.json"
        res_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        audit_extract = {k: v for k, v in results_doc.items() if k != "per_seed"}
        (_PKG_DIR / "audit_extract.json").write_text(json.dumps(audit_extract, indent=2) + "\n", encoding="utf-8")
        generate_report(res_out, _PKG_DIR / "REPORT.md")
        lv_post = verify_prereg_lock()
        require(bool(lv_post["verified"]), f"PREREG_LOCK post-fresh verification failed: {lv_post}")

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
                "dev_directional_passed": v["dev_directional_passed"],
            }
            for k, v in results_doc["primary_contrasts_holm"].items()
        },
        "secondary_summary": {
            k: {
                "mean": v["summary"]["mean_diff"],
                "wtl": f"{v['summary']['wins']}/{v['summary']['ties']}/{v['summary']['losses']}",
                "bh_q": v["bh"]["bh_q"],
                "status": v["bh"]["status"],
                "dev_directional_passed": v["dev_directional_passed"],
            }
            for k, v in results_doc["secondary_contrasts_bh_fdr"].items()
        },
        "causality_killtests": results_doc["aggregates"]["causality_killtests"],
        "max_primary_secondary_abs_r": results_doc["aggregates"]["max_primary_secondary_abs_r"],
        "failed_empirical_gates": [k for k, g in results_doc["empirical_gates"].items() if not g["passed"]],
        "failed_unit_checks": [k for k, u in results_doc["unit_checks"].items() if not u["passed"]],
    }, indent=2))
    return 0 if results_doc["verdict"]["overall_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
