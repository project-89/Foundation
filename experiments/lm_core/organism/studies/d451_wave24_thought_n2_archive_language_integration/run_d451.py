"""
Stage S11-v2 (`d451_wave24_thought_n2_archive_language_integration`) Runner, Reproducible Dev
Grid Locker, Pre-Fresh Cryptographic Lock Verifier, and Bit-Exact `python3 == python3 -O` Parity
Auditor (`run_d451.py`).

Pure Python stdlib + NumPy + read-only `FoldCoreArchive` ONLY (ZERO `scipy`, ZERO `pickle`,
ZERO bare assertions, single-threaded BLAS/OpenMP, `--workers 2`).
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
    "NUMEXPR_NUM_THREADS": "1",
}
for _ek, _ev in THREAD_ENV_PIN.items():
    os.environ[_ek] = _ev

_PKG_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _PKG_DIR.parents[4]
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402

from d451_body import S11V2BodyConfig, require  # noqa: E402
from d451_probes import (  # noqa: E402
    D451Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    evaluate_single_seed,
    run_dev_hyperparam_grid_search,
)
from d451_stats import (  # noqa: E402
    audit_contrast_nonredundancy,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    holm_bonferroni,
    run_disjointness_and_purity_audit,
    summarize_paired_diffs,
)
from d451_vault import EXTERNAL_READONLY_MODULES  # noqa: E402
from generate_report import generate_report  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "PROTOCOL.md",
    "d451_body.py",
    "d451_vault.py",
    "d451_stats.py",
    "d451_probes.py",
    "generate_report.py",
    "run_d451.py",
    "test_d451.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/dev_selected_hyperparams.json",
    "artifacts/results_dev.json",
    "artifacts/REPORT_DEV.md",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d451.json",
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

# 6 Strictly Falsifiable Empirical Behavioral Gates (ZERO algebraic/construction/custody tautologies!)
EMPIRICAL_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("w24_1_path_hazard_thought_empirical_separation", "thought_freeroll", "main>=0.85 & vsCompMax>=0.18 & myopic>=0.58 & abelian>=0.55"),
    ("w24_2_continuous_phase_n2_empirical_separation", "n2_continuous_phase", "main>=0.80 & vsCompMax>=0.25 & vsNoRelax>=0.30 & altProc>=0.40"),
    ("w24_3_transitive_sleep_archive_empirical_consolidation", "archive_transitive", "sleepJoint>=0.85 & sleepAC>=0.82 & vsCompMax>=0.18 & awakeAB>=0.88 & rlsAB>=0.85"),
    ("w24_4_integrated_lang_ext_world_empirical_separation", "language_ext_world", "full>=0.80 & vsCompMax>=0.14 & sgTuned>=0.52 & no4p>=0.52 & euc>=0.52"),
    ("w24_4_cross_organ_live_w_sleep_coupling", "cross_organ_coupling", "awakeSwapDrop>=0.30 & awakeSwapKnown<=0.15"),
    ("nonredundant_primary_secondary_low_correlation", "contrast_nonredundancy", "zero_dups & max_abs_r < 0.80"),
)

# 14 Deterministic Unit, Algebraic, Construction, Purity & Custody Checks (Strictly Separate!)
UNIT_CHECK_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene", "== 0"),
    ("zero_forbidden_ast_text_and_arm_branches_in_d451_body", "body_purity", "ast==0 & raw_text==0 & arm_regime_branches==0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene", "== True (>=12 files)"),
    ("live_sys_setprofile_zero_banned_and_pickle_full_seed", "runtime_purity", "full_seed & 0 banned/pickle"),
    ("seed_disjointness_clean_d400_to_d450", "custody", "dev vs fresh vs d400..d450 & repo == 0"),
    ("py_vs_pyo_bit_exact", "determinism", "python3 == python3 -O == pooled"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "2^9 brute-force exact match"),
    ("wave24_thm1a_pacemaker_and_same_endpoint_path_hazard_witness", "analytic_thm1a", "roots/slopes/period & M0==M1 & 0 drift & 0 inter-opens"),
    ("wave24_thm1bc_involution_zero_skew_strictmin_hessian_and_alt_procrustes", "analytic_thm1bc", "skew<1e-13 & lam_min>=0.5 & saddle esc & comm<1e-12 & SO det==1"),
    ("wave24_thm2_causal_awake_zero_ac_and_newton_schulz_accuracy", "analytic_thm2", "ns<1e-11 & awake_ac<1e-13 & sleep_ac>0.75"),
    ("haar_so48_foldcore_vault_invariance_and_real_nbytes", "construction_vault", "geom<1e-11 & sym==100% & bitpack_fail & W==18432B all arms"),
    ("wave24_thm3_lohe_z2_poe_4phase_and_constructional_controls", "analytic_thm3", "lohe<1e-7 & Z2<1e-14 & IsSymSPD & MaskedSyn==1.0 & BannedExt==0.0"),
    ("w24_1_tie_deadband_genuinely_invoked", "numerical_hygiene", "StatelessEndpoint tie_breaks > 0 on all seeds"),
    ("selection_sha256_lock_custody_and_honest_interiority", "custody", "sha match & 4/4 core strictly interior & lock verified"),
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
    return evaluate_single_seed(int(seed), hp_doc, D451Config(), run_unit_checks=bool(run_uc))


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
        "from d451_probes import D451Config, evaluate_single_seed",
        f"hp = json.loads(pathlib.Path({str(hp_path)!r}).read_text(encoding='utf-8'))",
        f"row = evaluate_single_seed({int(seed)}, hp, D451Config(), run_unit_checks=True)",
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

    for rel in LOCKED_CODE_FILES:
        require((_PKG_DIR / rel).is_file(), f"Missing required locked code/protocol file: {rel}")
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
    for ext_lbl, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        locked_files[f"ext/{ext_lbl}"] = _portable_path_entry(ext_path)
    for rel in LOCKED_DEV_ARTIFACTS:
        locked_files[f"dev/{rel}"] = _portable_path_entry(_PKG_DIR / rel)

    lock_doc = {
        "study_id": "d451_wave24_thought_n2_archive_language_integration",
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "selection_sha256": str(hp_doc["selection_sha256"]),
        "d451_config": dataclasses.asdict(D451Config()),
        "body_config": dataclasses.asdict(S11V2BodyConfig()),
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


def _agg_arms(per_seed: list[dict[str, Any]], rung_key: str) -> dict[str, dict[str, float]]:
    sample_arms = per_seed[0][rung_key]["arms"]
    out: dict[str, dict[str, float]] = {}
    for ak, aval in sample_arms.items():
        out[ak] = {
            mk: round(float(np.mean([r[rung_key]["arms"][ak][mk] for r in per_seed])), 6)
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
    prim_vecs: dict[str, np.ndarray] = {}
    for cname, rung, direction, _test in PRIMARY_CONTRASTS:
        diffs = [float(r["contrasts"][cname]) for r in per_seed]
        prim_vecs[cname] = np.array(diffs, dtype=np.float64)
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
    sec_vecs: dict[str, np.ndarray] = {}
    for cname, rung, direction in SECONDARY_CONTRASTS:
        diffs = [float(r["secondary_contrasts"][cname]) for r in per_seed]
        sec_vecs[cname] = np.array(diffs, dtype=np.float64)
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

    nonred = audit_contrast_nonredundancy(prim_vecs, sec_vecs, r_threshold=0.80)
    within_rung_r = [
        abs(float(nonred["primary_x_secondary_r"][PRIMARY_CONTRASTS[i][0]][SECONDARY_CONTRASTS[i][0]]))
        for i in range(4)
    ]
    max_within_rung_r = max(within_rung_r)

    w1_arms = _agg_arms(per_seed, "W24_1_PathHazardThought")
    w2_arms = _agg_arms(per_seed, "W24_2_ContinuousPhaseN2")
    w3_arms = _agg_arms(per_seed, "W24_3_TransitiveSleepArchive")
    w4_arms = _agg_arms(per_seed, "W24_4_IntegratedLangWorld")

    agg: dict[str, Any] = {
        "w1_arms": w1_arms,
        "w1_mean_world_comm": round(float(np.mean([r["W24_1_PathHazardThought"]["world_commutator_fro"] for r in per_seed])), 6),
        "w1_max_true_endpoint_diff": float(max(r["W24_1_PathHazardThought"]["max_true_endpoint_diff"] for r in per_seed)),
        "w1_max_true_k0_k4_haz": float(max(r["W24_1_PathHazardThought"]["max_true_k0_k4_haz"] for r in per_seed)),
        "w1_max_outer_drift": float(max(r["W24_1_PathHazardThought"]["arms"]["Pacemaker_PathHazard_FreeRoll"]["i_outer_max_drift"] for r in per_seed)),
        "w1_max_main_inter_opens": float(max(r["W24_1_PathHazardThought"]["arms"]["Pacemaker_PathHazard_FreeRoll"]["inter_gate_opens"] for r in per_seed)),
        "w1_min_stateless_tie_breaks": int(min(r["W24_1_PathHazardThought"]["arms"]["StatelessEndpoint_MatrixPower_Null"]["tie_breaks_invoked"] for r in per_seed)),
        "w2_arms": w2_arms,
        "w2_max_alt_comm": float(max(r["W24_2_ContinuousPhaseN2"]["abelian_alt_procrustes_meta"]["commutator_fro"] for r in per_seed)),
        "w2_mean_alt_tr": round(float(np.mean([r["W24_2_ContinuousPhaseN2"]["abelian_alt_procrustes_meta"]["tr_align_alt_procrustes"] for r in per_seed])), 4),
        "w2_mean_skew_tr": round(float(np.mean([r["W24_2_ContinuousPhaseN2"]["abelian_alt_procrustes_meta"]["tr_align_skew_only"] for r in per_seed])), 4),
        "w2_alt_beats_skew_all_seeds": bool(all(
            r["W24_2_ContinuousPhaseN2"]["abelian_alt_procrustes_meta"]["tr_align_alt_procrustes"]
            > r["W24_2_ContinuousPhaseN2"]["abelian_alt_procrustes_meta"]["tr_align_skew_only"]
            for r in per_seed
        )),
        "w2_max_pw_comm": float(max(r["W24_2_ContinuousPhaseN2"]["commuting_power_pair_meta"]["commutator_fro"] for r in per_seed)),
        "w2_mean_sym_exact": round(float(np.mean([r["W24_2_ContinuousPhaseN2"]["sym_table_exact_16"] for r in per_seed])), 4),
        "w3_arms": w3_arms,
        "w3_synaptic_nbytes_all_equal": bool(all(r["W24_3_TransitiveSleepArchive"]["synaptic_matrix_nbytes_all_equal"] for r in per_seed)),
        "w3_synaptic_nbytes": int(per_seed[0]["W24_3_TransitiveSleepArchive"]["w_synaptic_nbytes"]),
        "w3_archive_geom_nbytes": int(per_seed[0]["W24_3_TransitiveSleepArchive"]["archive_geom_nbytes"]),
        "w4_arms": w4_arms,
        "w4_spd_all_seeds": bool(all(r["W24_4_IntegratedLangWorld"]["spd_all_ok"] for r in per_seed)),
        "w4_awake_swap_drop": round(float(np.mean([r["W24_4_IntegratedLangWorld"]["cross_organ_sleep_vs_awake_drop"] for r in per_seed])), 6),
        "w4_masked_random_min_syntax": float(min(r["W24_4_IntegratedLangWorld"]["arms"]["MaskedRandomLM_Null"]["missing_syntax_pass_rate"] for r in per_seed)),
        "w4_banned_verb_max_missing_ext": float(max(r["W24_4_IntegratedLangWorld"]["arms"]["Ablate_BannedMainVerb_Only"]["missing_question_ext_acc"] for r in per_seed)),
    }

    body_uc = per_seed[0].get("body_unit_checks")
    require(body_uc is not None, "Missing body_unit_checks on seed 0")

    # 1. Six Strictly Falsifiable Empirical Behavioral Gates
    p1_m = primary_out["W24_1_PathHazardThought_vs_MaxComparator"]["summary"]["mean_diff"]
    p2_m = primary_out["W24_2_ContinuousPhaseN2_vs_MaxComparator"]["summary"]["mean_diff"]
    p3_m = primary_out["W24_3_TransitiveSleepArchive_vs_MaxComparator"]["summary"]["mean_diff"]
    p4_m = primary_out["W24_4_IntegratedLangWorld_vs_MaxComparator"]["summary"]["mean_diff"]
    s2_m = secondary_out["S2_W24_2_StrictMin_vs_NoRelax_PhaseDrift"]["summary"]["mean_diff"]

    w1_main = w1_arms["Pacemaker_PathHazard_FreeRoll"]["decision_acc"]
    w1_myo = w1_arms["SinglePath_Myopic_Null"]["decision_acc"]
    w1_ab = w1_arms["AbelianCommuting_Thought_Null"]["decision_acc"]

    w2_main = w2_arms["StrictMin_NonAbelian_N2"]["acc_all"]
    w2_alt = w2_arms["AbelianCommutingWire_AltProcrustes"]["acc_all"]

    w3_joint = w3_arms["Sleep_TransitiveFoldCore_Archive"]["joint_score"]
    w3_ac = w3_arms["Sleep_TransitiveFoldCore_Archive"]["acc_ac_1step"]
    w3_aw_ab = w3_arms["AwakeEndOfDayOrth"]["acc_ab"]
    w3_rls_ab = w3_arms["OnlineRLS_Causal"]["acc_ab"]

    w4_full = w4_arms["Full_Integrated_Mind"]["ext_world_task_success"]
    w4_sg = w4_arms["Ablate_SentenceGate_TunedSamples_Only"]["ext_world_task_success"]
    w4_no4p = w4_arms["Ablate_UnconstrainedNo4Phase_Only"]["ext_world_task_success"]
    w4_euc = w4_arms["Ablate_EuclideanSense_Only"]["ext_world_task_success"]
    w4_swap_known = w4_arms["Diagnostic_AwakeMemorySwap"]["known_answer_acc"]

    # On fresh n=20 enforce full 4x4 |r| < 0.80; on dev n=5 (df=3) enforce within-rung |r| < 0.80
    nonred_r_ok = bool(nonred["ok"]) if is_fresh else bool(nonred["zero_duplicates"] and max_within_rung_r < 0.80)
    nonred_obs = (
        f"dups={nonred['n_duplicates']},max|r|={nonred['max_abs_primary_secondary_r']:.3f},within={max_within_rung_r:.3f}"
    )

    emp_obs: dict[str, tuple[Any, bool]] = {
        "w24_1_path_hazard_thought_empirical_separation": (
            f"main={w1_main:.3f},vsMax={p1_m:+.3f},myo={w1_myo:.3f},ab={w1_ab:.3f}",
            w1_main >= 0.85 and p1_m >= 0.18 and w1_myo >= 0.58 and w1_ab >= 0.55,
        ),
        "w24_2_continuous_phase_n2_empirical_separation": (
            f"main={w2_main:.3f},vsMax={p2_m:+.3f},vsNoRel={s2_m:+.3f},altP={w2_alt:.3f}",
            w2_main >= 0.80 and p2_m >= 0.25 and s2_m >= 0.30 and w2_alt >= 0.40,
        ),
        "w24_3_transitive_sleep_archive_empirical_consolidation": (
            f"joint={w3_joint:.3f},AC={w3_ac:.3f},vsMax={p3_m:+.3f},awAB={w3_aw_ab:.3f},rlsAB={w3_rls_ab:.3f}",
            w3_joint >= 0.85 and w3_ac >= 0.82 and p3_m >= 0.18 and w3_aw_ab >= 0.88 and w3_rls_ab >= 0.85,
        ),
        "w24_4_integrated_lang_ext_world_empirical_separation": (
            f"full={w4_full:.3f},vsMax={p4_m:+.3f},sg={w4_sg:.3f},no4p={w4_no4p:.3f},euc={w4_euc:.3f}",
            w4_full >= 0.80 and p4_m >= 0.14 and w4_sg >= 0.52 and w4_no4p >= 0.52 and w4_euc >= 0.52,
        ),
        "w24_4_cross_organ_live_w_sleep_coupling": (
            f"drop={agg['w4_awake_swap_drop']:+.3f},swapKnown={w4_swap_known:.3f}",
            agg["w4_awake_swap_drop"] >= 0.30 and w4_swap_known <= 0.15,
        ),
        "nonredundant_primary_secondary_low_correlation": (nonred_obs, nonred_r_ok),
    }

    empirical_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in EMPIRICAL_GATE_SPECS:
        obs, ok = emp_obs[gname]
        empirical_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    # 2. Fourteen Deterministic Unit, Algebraic, Construction, Purity & Custody Checks (Strictly Separate!)
    recomp_sha = _canonical_sha256(hp_doc.get("selected"))
    hp_ok = bool(
        recomp_sha == str(hp_doc.get("selection_sha256"))
        and list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS)
        and (lock_ver is None or bool(lock_ver.get("selection_sha256_verified")))
        and bool(hp_doc.get("all_core_hyperparams_strictly_interior"))
    )
    hess_uc = body_uc["n2_hessian_spd_check"]
    vault_uc = body_uc["haar_so48_vault_check"]
    raw_txt = disj["d451_body_raw_text_counts"]
    raw_sum = int(sum(raw_txt.values()))

    unit_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (
            len(disj["bare_assert_files"]),
            len(disj["bare_assert_files"]) == 0,
        ),
        "zero_forbidden_ast_text_and_arm_branches_in_d451_body": (
            f"ast={len(disj['d451_body_forbidden_hits'])},txt={raw_sum},arm_br={len(disj['d451_body_arm_regime_branch_hits'])}",
            len(disj["d451_body_forbidden_hits"]) == 0
            and raw_sum == 0
            and len(disj["d451_body_arm_regime_branch_hits"]) == 0,
        ),
        "pure_physics_ast_clean_all_executed_files": (
            f"clean={disj['pure_physics_ast_audit']['clean']},n={disj['pure_physics_ast_audit']['n_files_scanned']}",
            bool(disj["pure_physics_ast_audit"]["clean"]),
        ),
        "live_sys_setprofile_zero_banned_and_pickle_full_seed": (
            bool(disj["live_runtime_evaluate_seed"]["zero_scipy_ml_autograd_pickle_confirmed"]),
            bool(disj["live_runtime_evaluate_seed"]["zero_scipy_ml_autograd_pickle_confirmed"]),
        ),
        "seed_disjointness_clean_d400_to_d450": (
            f"clean={disj['clean']},stages={disj['n_prior_stages_checked']}",
            bool(disj["clean"]),
        ),
        "py_vs_pyo_bit_exact": (
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
        ),
        "dp_wilcoxon_unit_check_verified": (
            bool(wilc_uc["verified"]),
            bool(wilc_uc["verified"]),
        ),
        "wave24_thm1a_pacemaker_and_same_endpoint_path_hazard_witness": (
            f"pm={body_uc['pacemaker_ok']},pw={body_uc['path_witness_ok']},Mdiff={agg['w1_max_true_endpoint_diff']:.1e},drift={agg['w1_max_outer_drift']:.1e},inter={agg['w1_max_main_inter_opens']:.0f}",
            bool(
                body_uc["pacemaker_ok"]
                and body_uc["path_witness_ok"]
                and agg["w1_max_true_endpoint_diff"] < 1e-12
                and agg["w1_max_true_k0_k4_haz"] < 1e-12
                and agg["w1_max_outer_drift"] == 0.0
                and agg["w1_max_main_inter_opens"] == 0.0
            ),
        ),
        "wave24_thm1bc_involution_zero_skew_strictmin_hessian_and_alt_procrustes": (
            f"skew={body_uc['refl_skew_norm']:.1e},lam={hess_uc['global_min_eig']:.2f},sad={body_uc['saddle_escaped']},altC={agg['w2_max_alt_comm']:.1e},alt>sk={agg['w2_alt_beats_skew_all_seeds']},so={body_uc['so_det_all_ok']}",
            bool(
                body_uc["n2_body_ok"]
                and hess_uc["ok"]
                and body_uc["so_det_all_ok"]
                and agg["w2_max_alt_comm"] < 1e-12
                and agg["w2_max_pw_comm"] < 1e-12
                and agg["w2_alt_beats_skew_all_seeds"]
            ),
        ),
        "wave24_thm2_causal_awake_zero_ac_and_newton_schulz_accuracy": (
            f"ns={body_uc['ns_isq_err']:.1e},pol={body_uc['ns_polar_orth_err']:.1e},awAC={body_uc['awake_ac_max']:.1e},slAC={body_uc['sleep_ac_diag']:.3f}",
            bool(body_uc["thm2_body_ok"]),
        ),
        "haar_so48_foldcore_vault_invariance_and_real_nbytes": (
            f"geom={vault_uc['max_geom_equiv_err']:.1e},sym={vault_uc['symbolic_fiber_exact']},m1={vault_uc['d440_m1_bitpack_mutant_corrupted']},W={agg['w3_synaptic_nbytes']}B(eq={agg['w3_synaptic_nbytes_all_equal']})",
            bool(vault_uc["ok"] and agg["w3_synaptic_nbytes_all_equal"]),
        ),
        "wave24_thm3_lohe_z2_poe_4phase_and_constructional_controls": (
            f"t3={body_uc['thm3_body_ok']},spd={agg['w4_spd_all_seeds']},mSyn={agg['w4_masked_random_min_syntax']:.3f},banExt={agg['w4_banned_verb_max_missing_ext']:.3f}",
            bool(
                body_uc["thm3_body_ok"]
                and agg["w4_spd_all_seeds"]
                and agg["w4_masked_random_min_syntax"] == 1.0
                and agg["w4_banned_verb_max_missing_ext"] == 0.0
            ),
        ),
        "w24_1_tie_deadband_genuinely_invoked": (
            f"min_ties={agg['w1_min_stateless_tie_breaks']}",
            bool(agg["w1_min_stateless_tie_breaks"] > 0),
        ),
        "selection_sha256_lock_custody_and_honest_interiority": (
            f"{recomp_sha[:10]},core_int={hp_doc.get('all_core_hyperparams_strictly_interior')}",
            hp_ok,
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
            and n_sec_bh == len(SECONDARY_CONTRASTS)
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
        "study_id": "d451_wave24_thought_n2_archive_language_integration",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d451_config": dataclasses.asdict(D451Config()),
        "body_config": dataclasses.asdict(S11V2BodyConfig()),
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
            "py_pyo_parity_sha256": str(parity["sha256_python"]),
        },
        "verdict": verdict,
        "primary_contrasts_holm": primary_out,
        "secondary_contrasts_bh_fdr": secondary_out,
        "nonredundant_contrast_audit": nonred,
        "aggregates": agg,
        "empirical_gates": empirical_gates,
        "unit_checks": unit_checks,
        "per_seed": per_seed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Stage S11-v2 (d451) Wave 24 Integration Study.")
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
        hp_doc = run_dev_hyperparam_grid_search(DEV_SEEDS, D451Config(), workers=int(args.workers))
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

    if args.mode == "dev":
        disj = run_disjointness_and_purity_audit()
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj, indent=2) + "\n", encoding="utf-8")
        results_doc = _aggregate_and_judge(
            args.mode, seeds, per_seed, hp_doc, disj, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
        )
        dev_out = art_dir / "results_dev.json"
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        generate_report(dev_out, art_dir / "REPORT_DEV.md")
    else:
        disj = run_disjointness_and_purity_audit()
        results_doc = _aggregate_and_judge(
            args.mode, seeds, per_seed, hp_doc, disj, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
        )
        res_out = _PKG_DIR / "results_d451.json"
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
                "holm_p": v["holm"]["holm_adj_p"],
            }
            for k, v in results_doc["primary_contrasts_holm"].items()
        },
        "secondary_summary": {
            k: {
                "mean": v["summary"]["mean_diff"],
                "wtl": f"{v['summary']['wins']}/{v['summary']['ties']}/{v['summary']['losses']}",
                "bh_q": v["bh"]["bh_q"],
            }
            for k, v in results_doc["secondary_contrasts_bh_fdr"].items()
        },
        "max_abs_ps_r": results_doc["nonredundant_contrast_audit"]["max_abs_primary_secondary_r"],
        "empirical_gates_failed": [k for k, v in results_doc["empirical_gates"].items() if not v["passed"]],
        "unit_checks_failed": [k for k, v in results_doc["unit_checks"].items() if not v["passed"]],
    }, indent=2))
    return 0 if results_doc["verdict"]["overall_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
