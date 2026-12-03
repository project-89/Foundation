"""
Stage S11 (`d446_thought_n2_archive_language_integration`) Runner, Reproducible Dev Grid Locker,
Pre-Fresh Cryptographic Lock Verifier, and Bit-Exact `python3 == python3 -O` Parity Auditor (`run_d446.py`).

Pure Python stdlib + NumPy + read-only `FoldCoreArchive` ONLY (ZERO `scipy`, ZERO `pickle`,
ZERO bare `assert`s, single-threaded BLAS/OpenMP, `<= 4` workers).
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
from d446_body import S11BodyConfig, require, verify_s11_body_unit_checks  # noqa: E402
from d446_probes import (  # noqa: E402
    D446Config,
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
from d446_vault import EXTERNAL_READONLY_MODULES  # noqa: E402
from generate_report import generate_report  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d446_body.py",
    "d446_vault.py",
    "d446_probes.py",
    "check_seed_disjointness.py",
    "generate_report.py",
    "run_d446.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/dev_selected_hyperparams.json",
    "artifacts/results_dev.json",
    "artifacts/REPORT_DEV.md",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d446.json",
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

# 8 Strictly Falsifiable Empirical Physical-Law Gates (ZERO analytic/construction invariants!)
EMPIRICAL_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("tnal1_freeroll_acc_and_wire_ablate_causality", "thought_freeroll", "acc>=0.85 & wireDrop>=0.30 & ablateDrop>=0.30 & vsMyopic>=0.25"),
    ("tnal1_non_myopic_beats_all_5_comparators", "thought_counterfactual", "margin>=0.25 & wins>=0.90*n"),
    ("tnal2_multihop_n2_steering_and_wire_causality", "n2_steering", "acc>=0.82 & wireDrop>=0.30 & vsCycleCut>=0.20"),
    ("tnal2_nonabelian_deep_hop_separation", "n2_nonabelian", "L34_vs_Abelian>=0.30 & L34_vs_OneStep>=0.35"),
    ("tnal3_sleep_orth_beats_equalcap72_awake_all_4_days", "archive_consolidation", "acc>=0.85 & vsAwakeMerge>=0.08 & vsStayAwake>=0.20 & minDay>=0.80"),
    ("tnal3_offline_orth_and_active_so64_wire_causality", "archive_causality", "orthGain>=0.08 & wireDrop>=0.30"),
    ("tnal4_unified_lang_beats_all_single_factor_ablations", "language_integration", "full>=0.88 & minAblMargin>=0.08"),
    ("tnal4_spd_polysemy_and_poe_z2_empirical_rescue", "language_grounding", "spd>=0.88 & vsEuc>=0.25 & poeZ2>=0.88 & vsSG>=0.25"),
)

# 14 Deterministic Unit, Analytic, Construction, Custody & Hygiene Checks (Strictly Separate!)
UNIT_CHECK_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene", "== 0"),
    ("zero_forbidden_ast_argmax_and_linalg_in_d446_body", "body_purity", "ast==0 & argmax==0 & linalg==0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene", "== True"),
    ("live_evaluate_single_seed_zero_pickle_and_banned", "hygiene", "== True"),
    ("seed_disjointness_clean_d400_to_d445", "custody", "== True"),
    ("py_vs_pyo_bit_exact", "determinism", "== True"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "== True"),
    ("pacemaker_quintic_bistable_exact_roots_slopes_period", "analytic_pacemaker", "roots/slopes/period & onsetGate exact"),
    ("n2_strict_minimum_hessian_positive_definite", "analytic_n2", "8 roots & grad<1e-14 & lam_min>=0.5"),
    ("so64_wire_orth_det_noncommutativity_i_outer_zero_drift", "construction", "orth<1e-12 & det==1 & comm>4 & drift==0 & ns<1e-11"),
    ("haar_so64_payload_fiber_vault_invariance", "construction", "geom_err<1e-11 & sym==100% & bitpack_fail"),
    ("tnal3_equal_capacity_m72_exact_byte_receipt", "construction", "M=72 & 36864B & 0 evict & sym 4-day & W22 M72"),
    ("tnal4_is_sym_spd_z2_poe_and_4phase_automaton_regex", "analytic_language", "IsSymSPD & Z2 equiv & PoE veto & 4-phase regex"),
    ("dev_selected_hyperparams_sha256_interiority_nondup", "custody", "sha match & all core interior & 0 dup contrasts"),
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
    return evaluate_single_seed(int(seed), hp_doc, D446Config(), run_unit_checks=bool(run_uc))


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
        "from d446_probes import D446Config, evaluate_single_seed",
        f"hp = json.loads(pathlib.Path({str(hp_path)!r}).read_text(encoding='utf-8'))",
        f"row = evaluate_single_seed({int(seed)}, hp, D446Config(), run_unit_checks=True)",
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
    for ext_lbl, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        locked_files[f"ext/{ext_lbl}"] = _portable_path_entry(ext_path)
    for rel in LOCKED_DEV_ARTIFACTS:
        locked_files[f"dev/{rel}"] = _portable_path_entry(_PKG_DIR / rel)

    lock_doc = {
        "study_id": "d446_thought_n2_archive_language_integration",
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "selection_sha256": str(hp_doc["selection_sha256"]),
        "d446_config": dataclasses.asdict(D446Config()),
        "body_config": dataclasses.asdict(S11BodyConfig()),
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


def _agg_arms(per_seed: list[dict[str, Any]], rung_key: str, arms_key: str = "arms") -> dict[str, dict[str, float]]:
    sample_arms = per_seed[0][rung_key][arms_key]
    out: dict[str, dict[str, float]] = {}
    for ak, aval in sample_arms.items():
        out[ak] = {
            mk: round(float(np.mean([r[rung_key][arms_key][ak][mk] for r in per_seed])), 6)
            for mk, mv in aval.items()
            if isinstance(mv, (int, float)) and not isinstance(mv, bool)
        }
    return out


def _check_nonduplicate_contrasts(per_seed: list[dict[str, Any]]) -> dict[str, Any]:
    """Verify ZERO duplicate difference vectors across all 4 primaries + 6 secondaries."""
    vecs: dict[str, np.ndarray] = {}
    for cname, _, _, _ in PRIMARY_CONTRASTS:
        vecs[cname] = np.array([float(r["contrasts"][cname]) for r in per_seed], dtype=np.float64)
    for cname, _, _ in SECONDARY_CONTRASTS:
        vecs[cname] = np.array([float(r["secondary_contrasts"][cname]) for r in per_seed], dtype=np.float64)
    names = list(vecs.keys())
    dups: list[tuple[str, str, float]] = []
    min_pair_diff = 1e9
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            max_diff = float(np.max(np.abs(vecs[names[i]] - vecs[names[j]])))
            if max_diff < min_pair_diff:
                min_pair_diff = max_diff
            if max_diff <= 1e-9:
                dups.append((names[i], names[j], max_diff))
    return {"n_duplicates": len(dups), "duplicates": dups, "min_pair_max_abs_diff": min_pair_diff, "ok": len(dups) == 0}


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
        holm_passed = bool(summ["direction_matched"] and h["significant_at_0_05"])
        dev_dir_passed = bool(summ["direction_matched"] and summ["wins"] == n_s)
        primary_out[cname] = {
            "rung": rung,
            "summary": summ,
            "holm": h,
            "passed": holm_passed,
            "dev_directional_passed": dev_dir_passed,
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
            "dev_directional_passed": bool(summ["direction_matched"] and summ["wins"] == n_s),
        }

    t1_arms = _agg_arms(per_seed, "TNAL_1_PacemakerFreeRollThought")
    t2_arms = _agg_arms(per_seed, "TNAL_2_StrictMinNonAbelianN2")
    t3_arms = _agg_arms(per_seed, "TNAL_3_EqualCap72SleepArchive")
    t4_arms = _agg_arms(per_seed, "TNAL_4_GroundedLanguageIntegration")
    sub4_keys = list(per_seed[0]["TNAL_4_GroundedLanguageIntegration"]["subscores"].keys())
    sub4_agg = {
        sk: round(float(np.mean([r["TNAL_4_GroundedLanguageIntegration"]["subscores"][sk] for r in per_seed])), 6)
        for sk in sub4_keys
    }

    agg: dict[str, Any] = {
        "tnal1_arms": t1_arms,
        "tnal1_mean_comm_fro": round(float(np.mean([r["TNAL_1_PacemakerFreeRollThought"]["world_commutator_fro"] for r in per_seed])), 6),
        "tnal1_max_outer_drift": float(max(r["TNAL_1_PacemakerFreeRollThought"]["arms"]["Pacemaker_Counterfactual_FreeRoll"]["i_outer_max_drift"] for r in per_seed)),
        "tnal1_max_inter_opens": float(max(r["TNAL_1_PacemakerFreeRollThought"]["arms"]["Pacemaker_Counterfactual_FreeRoll"]["inter_onset_gate_opens"] for r in per_seed)),
        "tnal1_wire_kill_drop": round(float(np.mean([r["TNAL_1_PacemakerFreeRollThought"]["wire_kill_drop"] for r in per_seed])), 6),
        "tnal1_s1_drop": round(float(np.mean([r["TNAL_1_PacemakerFreeRollThought"]["s1_ablate_ctx_drop"] for r in per_seed])), 6),
        "tnal2_arms": t2_arms,
        "tnal2_mean_world_comm": round(float(np.mean([r["TNAL_2_StrictMinNonAbelianN2"]["world_commutator_fro"] for r in per_seed])), 6),
        "tnal2_mean_learned_comm": round(float(np.mean([r["TNAL_2_StrictMinNonAbelianN2"]["learned_commutator_fro"] for r in per_seed])), 6),
        "tnal2_max_ab_comm": float(max(r["TNAL_2_StrictMinNonAbelianN2"]["abelian_commutator_fro"] for r in per_seed)),
        "tnal2_min_ab_nonid": round(float(min(min(r["TNAL_2_StrictMinNonAbelianN2"]["abelian_nonid_r_fro"], r["TNAL_2_StrictMinNonAbelianN2"]["abelian_nonid_f_fro"]) for r in per_seed)), 6),
        "tnal2_wire_kill_drop": round(float(np.mean([r["TNAL_2_StrictMinNonAbelianN2"]["wire_kill_drop"] for r in per_seed])), 6),
        "tnal2_s2_diff": round(float(np.mean([r["TNAL_2_StrictMinNonAbelianN2"]["s2_deep_hop_nonabelian_diff"] for r in per_seed])), 6),
        "tnal3_arms": t3_arms,
        "tnal3_mean_within_cos": round(float(np.mean([r["TNAL_3_EqualCap72SleepArchive"]["mean_within_day_cos"] for r in per_seed])), 6),
        "tnal3_equal_cap_all_seeds": bool(all(r["TNAL_3_EqualCap72SleepArchive"]["equal_cap_m72_verified"] for r in per_seed)),
        "tnal3_s3_orth_gain": round(float(np.mean([r["TNAL_3_EqualCap72SleepArchive"]["s3_pure_orth_gain"] for r in per_seed])), 6),
        "tnal3_s4_wire_drop": round(float(np.mean([r["TNAL_3_EqualCap72SleepArchive"]["s4_wire_causality_drop"] for r in per_seed])), 6),
        "tnal3_ab_wire_drop": round(float(np.mean([r["TNAL_3_EqualCap72SleepArchive"]["abelian_wire_drop"] for r in per_seed])), 6),
        "tnal4_arms": t4_arms,
        "tnal4_subscores": sub4_agg,
        "tnal4_spd_all_seeds": bool(all(r["TNAL_4_GroundedLanguageIntegration"]["spd_matrix_unit_check"]["ok"] for r in per_seed)),
        "tnal4_s5_diff": round(float(np.mean([r["TNAL_4_GroundedLanguageIntegration"]["s5_spd_polysemy_rescue"] for r in per_seed])), 6),
        "tnal4_s6_diff": round(float(np.mean([r["TNAL_4_GroundedLanguageIntegration"]["s6_poe_z2_grounding_gain"] for r in per_seed])), 6),
    }

    body_uc = per_seed[0].get("body_unit_checks")
    require(body_uc is not None, "Missing body_unit_checks on seed 0")

    # 1. Eight Strictly Falsifiable Empirical Physical-Law Gates
    t1_main = t1_arms["Pacemaker_Counterfactual_FreeRoll"]["decision_acc"]
    t1_vs_myo = t1_main - t1_arms["SinglePath_Myopic_Null"]["decision_acc"]
    p1_sum = primary_out["TNAL_1_PacemakerFreeRoll_vs_BestComparator_DecisionAcc"]["summary"]

    t2_main = t2_arms["StrictMin_NonAbelian_N2_Steerer"]["acc_all"]
    t2_vs_cc = t2_main - t2_arms["CycleCut_MechanismAblation"]["acc_all"]
    t2_l34_vs_1s = t2_arms["StrictMin_NonAbelian_N2_Steerer"]["acc_L34"] - t2_arms["OneStepLookup_Null"]["acc_L34"]

    t3_main = t3_arms["Sleep_OrthDenoise_Archive"]["acc_4day"]
    t3_vs_merge = t3_main - t3_arms["AwakeOnlineMerge_EqualCap72"]["acc_4day"]
    t3_vs_stay = t3_main - t3_arms["StayAwake_EqualCap72_NoEvict"]["acc_4day"]
    t3_min_day = min(t3_arms["Sleep_OrthDenoise_Archive"][f"day{d}_acc"] for d in (1, 2, 3, 4))

    t4_full = t4_arms["Full_Grounded_PoE_Z2_SPD_4Phase"]["unified_score"]
    t4_min_abl_margin = min(
        t4_full - t4_arms[ak]["unified_score"]
        for ak in (
            "Ablate_EuclideanPolysemy_Only",
            "Ablate_SentenceGateAndNoZ2_Only",
            "Ablate_UnconstrainedNo4Phase_Only",
            "Ablate_BannedMainVerb_Only",
        )
    )
    t4_poe_z2 = t4_arms["Full_Grounded_PoE_Z2_SPD_4Phase"]["poe_z2_factual_acc"]

    emp_obs: dict[str, tuple[Any, bool]] = {
        "tnal1_freeroll_acc_and_wire_ablate_causality": (
            f"acc={t1_main:.3f},wDrop={agg['tnal1_wire_kill_drop']:+.3f},aDrop={agg['tnal1_s1_drop']:+.3f},vsMyo={t1_vs_myo:+.3f}",
            t1_main >= 0.85 and agg["tnal1_wire_kill_drop"] >= 0.30 and agg["tnal1_s1_drop"] >= 0.30 and t1_vs_myo >= 0.25,
        ),
        "tnal1_non_myopic_beats_all_5_comparators": (
            f"margin={p1_sum['mean_diff']:+.3f},wins={p1_sum['wins']}/{n_s}",
            p1_sum["mean_diff"] >= 0.25 and p1_sum["wins"] >= int(math.ceil(0.90 * n_s)),
        ),
        "tnal2_multihop_n2_steering_and_wire_causality": (
            f"acc={t2_main:.3f},wDrop={agg['tnal2_wire_kill_drop']:+.3f},vsCC={t2_vs_cc:+.3f}",
            t2_main >= 0.82 and agg["tnal2_wire_kill_drop"] >= 0.30 and t2_vs_cc >= 0.20,
        ),
        "tnal2_nonabelian_deep_hop_separation": (
            f"L34_vs_Ab={agg['tnal2_s2_diff']:+.3f},L34_vs_1S={t2_l34_vs_1s:+.3f}",
            agg["tnal2_s2_diff"] >= 0.30 and t2_l34_vs_1s >= 0.35,
        ),
        "tnal3_sleep_orth_beats_equalcap72_awake_all_4_days": (
            f"acc={t3_main:.3f},vsMerge={t3_vs_merge:+.3f},vsStay={t3_vs_stay:+.3f},minDay={t3_min_day:.3f}",
            t3_main >= 0.85 and t3_vs_merge >= 0.08 and t3_vs_stay >= 0.20 and t3_min_day >= 0.80,
        ),
        "tnal3_offline_orth_and_active_so64_wire_causality": (
            f"orthGain={agg['tnal3_s3_orth_gain']:+.3f},wireDrop={agg['tnal3_s4_wire_drop']:+.3f}",
            agg["tnal3_s3_orth_gain"] >= 0.08 and agg["tnal3_s4_wire_drop"] >= 0.30,
        ),
        "tnal4_unified_lang_beats_all_single_factor_ablations": (
            f"full={t4_full:.3f},minAblM={t4_min_abl_margin:+.3f}",
            t4_full >= 0.88 and t4_min_abl_margin >= 0.08,
        ),
        "tnal4_spd_polysemy_and_poe_z2_empirical_rescue": (
            f"spd={sub4_agg['spd_polysemy_acc']:.3f},vsEuc={agg['tnal4_s5_diff']:+.3f},poeZ2={t4_poe_z2:.3f},vsSG={agg['tnal4_s6_diff']:+.3f}",
            sub4_agg["spd_polysemy_acc"] >= 0.88 and agg["tnal4_s5_diff"] >= 0.25 and t4_poe_z2 >= 0.88 and agg["tnal4_s6_diff"] >= 0.25,
        ),
    }

    empirical_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in EMPIRICAL_GATE_SPECS:
        obs, ok = emp_obs[gname]
        empirical_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    # 2. Fourteen Deterministic Unit, Analytic, Construction & Custody Checks (Strictly Separate!)
    recomp_sha = _canonical_sha256(hp_doc.get("selected"))
    nondup = _check_nonduplicate_contrasts(per_seed)
    hp_ok = bool(
        recomp_sha == str(hp_doc.get("selection_sha256"))
        and list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS)
        and (lock_ver is None or bool(lock_ver.get("selection_sha256_verified")))
        and bool(hp_doc.get("all_core_hyperparams_strictly_interior"))
        and bool(nondup["ok"])
    )
    so64_det = body_uc["so64_det_check"]
    hess_uc = body_uc["n2_hessian_spd_check"]
    vault_uc = body_uc["haar_payload_vault_check"]

    unit_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(disj["bare_assert_files"]), len(disj["bare_assert_files"]) == 0),
        "zero_forbidden_ast_argmax_and_linalg_in_d446_body": (
            f"ast={len(disj['d446_body_forbidden_hits'])},argmax={disj['d446_body_argmax_text_count']},linalg={disj['d446_body_linalg_text_count']}",
            len(disj["d446_body_forbidden_hits"]) == 0
            and int(disj["d446_body_argmax_text_count"]) == 0
            and int(disj["d446_body_linalg_text_count"]) == 0,
        ),
        "pure_physics_ast_clean_all_executed_files": (bool(disj["pure_physics_ast_audit"]["clean"]), bool(disj["pure_physics_ast_audit"]["clean"])),
        "live_evaluate_single_seed_zero_pickle_and_banned": (
            bool(disj["live_runtime_evaluate_seed"]["zero_scipy_ml_autograd_pickle_confirmed"]),
            bool(disj["live_runtime_evaluate_seed"]["zero_scipy_ml_autograd_pickle_confirmed"]),
        ),
        "seed_disjointness_clean_d400_to_d445": (bool(disj["clean"]), bool(disj["clean"])),
        "py_vs_pyo_bit_exact": (
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
        ),
        "dp_wilcoxon_unit_check_verified": (bool(wilc_uc["verified"]), bool(wilc_uc["verified"])),
        "pacemaker_quintic_bistable_exact_roots_slopes_period": (
            f"roots={body_uc['pacemaker_roots_err']:.1e},per={body_uc['pacemaker_period_err']:.1e},inter={agg['tnal1_max_inter_opens']:.0f}",
            bool(body_uc["pacemaker_ok"] and agg["tnal1_max_inter_opens"] == 0.0),
        ),
        "n2_strict_minimum_hessian_positive_definite": (
            f"n={hess_uc['n_roots']},grad={body_uc['n2_max_grad']:.1e},lam_min={hess_uc['global_min_eig']:.3f}",
            bool(body_uc["n2_body_ok"] and hess_uc["ok"]),
        ),
        "so64_wire_orth_det_noncommutativity_i_outer_zero_drift": (
            f"orth={body_uc['wire_orth_err']:.1e},det={so64_det['det']:.12f},comm={body_uc['wire_comm_fro']:.2f},drift={agg['tnal1_max_outer_drift']:.1e},ns={body_uc['ns_isq_err']:.1e}",
            bool(body_uc["so64_body_ok"] and so64_det["ok"] and agg["tnal1_max_outer_drift"] == 0.0),
        ),
        "haar_so64_payload_fiber_vault_invariance": (
            f"geom={vault_uc['max_geom_equiv_err']:.1e},sym={vault_uc['symbolic_fiber_exact']},m1_fail={vault_uc['d440_m1_bitpack_mutant_corrupted']}",
            bool(vault_uc["ok"]),
        ),
        "tnal3_equal_capacity_m72_exact_byte_receipt": (
            f"m72_all={agg['tnal3_equal_cap_all_seeds']},w22_m72={body_uc['eq_m72_ok']}",
            bool(agg["tnal3_equal_cap_all_seeds"] and body_uc["eq_m72_ok"]),
        ),
        "tnal4_is_sym_spd_z2_poe_and_4phase_automaton_regex": (
            f"spd={agg['tnal4_spd_all_seeds']},z2={body_uc['z2_equiv_err']:.1e},poe={body_uc['poe_veto_ok']},auto={body_uc['auto_ok']},re={body_uc['interrog_regex_check']}",
            bool(agg["tnal4_spd_all_seeds"] and body_uc["lohe_z2_ok"] and body_uc["poe_veto_ok"] and body_uc["auto_ok"] and body_uc["interrog_regex_check"]),
        ),
        "dev_selected_hyperparams_sha256_interiority_nondup": (
            f"{recomp_sha[:10]},int={hp_doc.get('all_core_hyperparams_strictly_interior')},dups={nondup['n_duplicates']}",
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
        "study_id": "d446_thought_n2_archive_language_integration",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d446_config": dataclasses.asdict(D446Config()),
        "body_config": dataclasses.asdict(S11BodyConfig()),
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
        },
        "verdict": verdict,
        "primary_contrasts_holm": primary_out,
        "secondary_contrasts_bh_fdr": secondary_out,
        "nonduplicate_contrast_audit": nondup,
        "aggregates": agg,
        "empirical_gates": empirical_gates,
        "unit_checks": unit_checks,
        "per_seed": per_seed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Stage S11 (d446) THOUGHT + N2 + ARCHIVE + LANGUAGE Integration Study.")
    parser.add_argument("--mode", choices=("dev", "fresh"), default=None)
    parser.add_argument("--workers", type=int, default=4)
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
        hp_doc = run_dev_hyperparam_grid_search(DEV_SEEDS, D446Config(), workers=int(args.workers))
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
        # Write results_dev.json with placeholder disjointness, then run disjointness ONCE to audit
        # external files + results_dev.json + dev_selected_hyperparams.json in a single fast pass!
        dev_out = art_dir / "results_dev.json"
        placeholder_disj: dict[str, Any] = {
            "clean": False,
            "bare_assert_files": [],
            "d446_body_forbidden_hits": [],
            "d446_body_argmax_text_count": 0,
            "d446_body_linalg_text_count": 0,
            "pure_physics_ast_audit": {"clean": False},
            "live_runtime_evaluate_seed": {"zero_scipy_ml_autograd_pickle_confirmed": False},
        }
        tmp_doc = _aggregate_and_judge(
            args.mode, seeds, per_seed, hp_doc, placeholder_disj, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
        )
        dev_out.write_text(json.dumps(tmp_doc, indent=2) + "\n", encoding="utf-8")
        disj = run_disjointness_audit()
        (art_dir / "seed_disjointness.json").write_text(json.dumps(disj, indent=2) + "\n", encoding="utf-8")
        results_doc = _aggregate_and_judge(
            args.mode, seeds, per_seed, hp_doc, disj, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
        )
        dev_out.write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        generate_report(dev_out, art_dir / "REPORT_DEV.md")
    else:
        disj = run_disjointness_audit()
        results_doc = _aggregate_and_judge(
            args.mode, seeds, per_seed, hp_doc, disj, parity, lock_ver, wilc_uc, time.perf_counter() - t_all,
        )
        res_out = _PKG_DIR / "results_d446.json"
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
        "failed_empirical_gates": [k for k, g in results_doc["empirical_gates"].items() if not g["passed"]],
        "failed_unit_checks": [k for k, u in results_doc["unit_checks"].items() if not u["passed"]],
    }, indent=2))
    return 0 if results_doc["verdict"]["overall_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
