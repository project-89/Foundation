"""
Stage S11-v3 (`d452_opus_proof_thought_n2_archive_language`) Runner, Reproducible Dev Grid
Locker, Pre-Fresh Cryptographic Lock Verifier, and Dual-Seed Bit-Exact `python3 == python3 -O`
Parity Auditor (`run_d452.py`).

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
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
from typing import Any, Sequence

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

from d452_body import S11V3BodyConfig, require  # noqa: E402
from d452_probes import (  # noqa: E402
    D452Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    evaluate_single_seed,
    run_dev_hyperparam_grid_search,
)
from d452_stats import (  # noqa: E402
    audit_contrast_nonredundancy,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    holm_bonferroni,
    run_disjointness_and_purity_audit,
    summarize_paired_diffs,
)
from d452_vault import EXTERNAL_READONLY_MODULES  # noqa: E402
from generate_report import generate_report  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "PROTOCOL.md",
    "d452_body.py",
    "d452_vault.py",
    "d452_stats.py",
    "d452_probes.py",
    "generate_report.py",
    "run_d452.py",
    "test_d452.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/dev_selected_hyperparams.json",
    "artifacts/results_dev.json",
    "artifacts/REPORT_DEV.md",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d452.json",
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

# 5 Strictly Falsifiable Empirical Behavioral Gates (ZERO algebraic/constructional/W:=0 tautologies!)
EMPIRICAL_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("w24_1_jittered_path_hazard_thought_separation", "thought_freeroll", "main>=0.85 & vsCompMax>=0.15 & ad_cb_margin>=0.12 & vsFixedTick>=0.18"),
    ("w24_2_continuous_so48_strictmin_n2_separation", "n2_continuous_so48", "main>=0.82 & vsCompMax>=0.20 & vsExactD4>=0.20 & vsSymTab16>=0.25 & vsNoRelaxIndep>=0.25"),
    ("w24_3_day15_eroded_archive_sleep_consolidation", "archive_day15_necessity", "sleepJoint>=0.85 & sleepAB>=0.85 & sleepBC>=0.85 & sleepAC>=0.82 & vsCompMax>=0.25 & awakeBC>=0.88 & afW2_AC<=0.35 & afBwd_AC<=0.35"),
    ("w24_4_integrated_poe_dfa_lang_ext_world_separation", "language_poe_dfa", "full>=0.80 & vsCompMax>=0.14 & vsTemplate>=0.35 & vsSG1024>=0.14 & vsNo4P>=0.14 & afW2SwapDrop>=0.25"),
    ("nonredundant_primary_secondary_low_correlation", "contrast_nonredundancy", "zero_dups & full 4x4 max_abs_r < 0.80 (identical dev & fresh)"),
)

# 12 Deterministic Unit, Stability, Causality, Purity & Custody Checks (Strictly Separate!)
UNIT_CHECK_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene", "== 0"),
    ("zero_forbidden_ast_text_and_arm_branches_in_d452_body", "body_purity", "ast==0 & raw_text==0 & arm_regime_branches==0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene", "== True (>=12 files)"),
    ("live_sys_setprofile_zero_banned_and_pickle_full_seed", "runtime_purity", "full_seed & 0 banned/pickle"),
    ("seed_disjointness_clean_d400_to_d451", "custody", "dev vs fresh vs d400..d451 & repo == 0"),
    ("py_vs_pyo_bit_exact_dual_seed", "determinism", "python3 == python3 -O == pooled (first & last seed)"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "2^9 brute-force exact match"),
    ("wave24_thm1a_resonant_gate_and_endpoint_witness", "analytic_thm1a", "bistable & M0==M1 & 0 drift & tie_breaks>0 & varlen latch"),
    ("wave24_thm1bc_rk4_stability_500_contraction_and_so48_lie_algebra", "stability_thm1bc", "max|R|<0.85 & 500/500<1e-3 & lam>=0.5 & exp/log<1e-10 & SO det==1 & [Ka,Kb]<1e-12"),
    ("wave24_thm2_live_inloop_haar_so48_archive_and_byte_accounting", "archive_thm2", "ns<1e-11 & awake_ac<1e-13 & live Haar ||Q-I||>8 & err<1e-11 all seeds & W==18432B"),
    ("wave24_thm3_w4_pbase_noise_and_dfa_removal_causality_proofs", "causality_thm3", "pbaseDrop>=0.25 & dfaDrop>=0.25 & minSupp>=3 & zeroW<=0.05 & lohe/Z2/SPD/banned"),
    ("selection_sha256_and_prereg_lock_custody", "custody", "canonical sha match & lock verified"),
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
    return evaluate_single_seed(int(seed), hp_doc, D452Config(), run_unit_checks=bool(run_uc))


def verify_py_pyo_parity_dual(
    seed_specs: Sequence[tuple[int, bool, dict[str, Any] | None]],
    hp_path: Path,
    *,
    out_path: Path,
) -> dict[str, Any]:
    """Verify bit-exact `python3 == python3 -O == pooled` on BOTH first and last seeds."""
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    entries: list[dict[str, Any]] = []
    for seed, run_uc, pooled_row in seed_specs:
        code = "\n".join([
            "import json, pathlib, sys",
            f"sys.path.insert(0, {str(_PKG_DIR)!r})",
            "from d452_probes import D452Config, evaluate_single_seed",
            f"hp = json.loads(pathlib.Path({str(hp_path)!r}).read_text(encoding='utf-8'))",
            f"row = evaluate_single_seed({int(seed)}, hp, D452Config(), run_unit_checks={bool(run_uc)!r})",
            "print(json.dumps(row, sort_keys=True, separators=(',', ':')))",
        ])
        p1 = subprocess.Popen([sys.executable, "-c", code], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        p2 = subprocess.Popen([sys.executable, "-O", "-c", code], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        out1, err1 = p1.communicate()
        out2, err2 = p2.communicate()
        require(p1.returncode == 0, f"python3 parity failed on seed {seed}: {err1}")
        require(p2.returncode == 0, f"python3 -O parity failed on seed {seed}: {err2}")
        d1 = _strip_wall_clock_fields(json.loads(out1))
        d2 = _strip_wall_clock_fields(json.loads(out2))
        h1 = hashlib.sha256(json.dumps(d1, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
        h2 = hashlib.sha256(json.dumps(d2, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
        pooled_exact = True
        if pooled_row is not None:
            dp = _strip_wall_clock_fields(pooled_row)
            hp_s = hashlib.sha256(json.dumps(dp, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
            pooled_exact = hp_s == h1
        entries.append({
            "seed": int(seed),
            "run_unit_checks": bool(run_uc),
            "sha256_python": h1,
            "sha256_python_O": h2,
            "identical": bool(h1 == h2),
            "pooled_vs_parity_exact": bool(pooled_exact),
        })

    all_ok = all(e["identical"] and e["pooled_vs_parity_exact"] for e in entries)
    report = {
        "timestamp_utc": _utc_now_iso(),
        "python_executable": sys.executable,
        "seeds": entries,
        "all_identical": bool(all_ok),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def write_prereg_lock() -> dict[str, Any]:
    fresh_present = _scan_existing_fresh_files()
    require(len(fresh_present) == 0, f"Refusing to write lock while fresh outputs exist: {fresh_present}")

    for rel in LOCKED_CODE_FILES:
        require((_PKG_DIR / rel).is_file(), f"Missing required locked file: {rel}")
    for rel in LOCKED_DEV_ARTIFACTS:
        require((_PKG_DIR / rel).is_file(), f"Missing required dev artifact: {rel}")

    disj = json.loads((_PKG_DIR / "artifacts" / "seed_disjointness.json").read_text(encoding="utf-8"))
    require(bool(disj.get("clean")), "seed_disjointness.json is not clean!")
    parity_dev = json.loads((_PKG_DIR / "artifacts" / "py_pyo_parity_dev.json").read_text(encoding="utf-8"))
    require(bool(parity_dev.get("all_identical")), "dev parity not clean!")
    hp_doc = json.loads((_PKG_DIR / "artifacts" / "dev_selected_hyperparams.json").read_text(encoding="utf-8"))
    require(list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS), "dev_selected_hyperparams.json seeds mismatch!")
    require(_canonical_sha256(hp_doc["selected"]) == str(hp_doc["selection_sha256"]), "selection_sha256 mismatch!")

    locked_files: dict[str, dict[str, str]] = {}
    for rel in LOCKED_CODE_FILES:
        locked_files[f"code/{rel}"] = _portable_path_entry(_PKG_DIR / rel)
    for ext_lbl, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        locked_files[f"ext/{ext_lbl}"] = _portable_path_entry(ext_path)
    for rel in LOCKED_DEV_ARTIFACTS:
        locked_files[f"dev/{rel}"] = _portable_path_entry(_PKG_DIR / rel)

    lock_doc = {
        "study_id": "d452_opus_proof_thought_n2_archive_language",
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "selection_sha256": str(hp_doc["selection_sha256"]),
        "d452_config": dataclasses.asdict(D452Config()),
        "body_config": dataclasses.asdict(S11V3BodyConfig()),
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

    # Exact SAME full 4x4 max |r| < 0.80 rule on BOTH dev AND fresh!
    nonred = audit_contrast_nonredundancy(prim_vecs, sec_vecs, r_threshold=0.80)

    w1_arms = _agg_arms(per_seed, "W24_1_PathHazardThought")
    w2_arms = _agg_arms(per_seed, "W24_2_ContinuousPhaseN2")
    w3_arms = _agg_arms(per_seed, "W24_3_TransitiveSleepArchive")
    w4_arms = _agg_arms(per_seed, "W24_4_IntegratedLangWorld")

    body_uc = per_seed[0].get("body_unit_checks")
    require(body_uc is not None, "Missing body_unit_checks on seed 0")
    w4_cuc = body_uc["w4_causality_unit_checks"]

    sg_ov = {
        k: round(float(np.mean([r["W24_4_IntegratedLangWorld"]["sg_compute_curve_overall"][k] for r in per_seed])), 4)
        for k in ("16", "64", "256", "1024")
    }
    sg_kn = {
        k: round(float(np.mean([r["W24_4_IntegratedLangWorld"]["sg_compute_curve_known"][k] for r in per_seed])), 4)
        for k in ("16", "64", "256", "1024")
    }

    agg: dict[str, Any] = {
        "w1_arms": w1_arms,
        "w1_mean_world_comm": round(float(np.mean([r["W24_1_PathHazardThought"]["world_commutator_fro"] for r in per_seed])), 6),
        "w1_max_true_endpoint_diff": float(max(r["W24_1_PathHazardThought"]["max_true_endpoint_diff"] for r in per_seed)),
        "w1_mean_learned_endpoint_diff": round(float(np.mean([r["W24_1_PathHazardThought"]["mean_learned_endpoint_diff"] for r in per_seed])), 6),
        "w1_max_learned_endpoint_diff": round(float(max(r["W24_1_PathHazardThought"]["max_learned_endpoint_diff"] for r in per_seed)), 6),
        "w1_max_true_k0_k4_haz": float(max(r["W24_1_PathHazardThought"]["max_true_k0_k4_haz"] for r in per_seed)),
        "w1_min_ep_len": int(min(r["W24_1_PathHazardThought"]["min_ep_len"] for r in per_seed)),
        "w1_max_ep_len": int(max(r["W24_1_PathHazardThought"]["max_ep_len"] for r in per_seed)),
        "w1_max_outer_drift": float(max(r["W24_1_PathHazardThought"]["arms"]["ResonantGate_PathHazard_FreeRoll"]["i_outer_max_drift"] for r in per_seed)),
        "w1_max_rollout_opens": float(max(r["W24_1_PathHazardThought"]["arms"]["ResonantGate_PathHazard_FreeRoll"]["rollout_gate_opens"] for r in per_seed)),
        "w1_min_stateless_ties": int(min(r["W24_1_PathHazardThought"]["arms"]["StatelessEndpoint_MatrixPower_Diagnostic"]["tie_breaks_invoked"] for r in per_seed)),
        "w1_mean_ad_cb_margin": round(float(np.mean([r["W24_1_PathHazardThought"]["ad_cb_main_vs_abelian"] for r in per_seed])), 6),
        "w1_mean_vs_fixed_tick": round(float(np.mean([r["W24_1_PathHazardThought"]["main_vs_fixed_tick"] for r in per_seed])), 6),
        "w2_arms": w2_arms,
        "w2_locked_rk4_dt": float(per_seed[0]["W24_2_ContinuousPhaseN2"]["locked_rk4_dt"]),
        "w2_locked_rk4_steps": int(per_seed[0]["W24_2_ContinuousPhaseN2"]["locked_rk4_steps"]),
        "w2_rk4_max_amp": float(body_uc["rk4_max_amp_factor"]),
        "w2_mean_world_lie_comm": round(float(np.mean([r["W24_2_ContinuousPhaseN2"]["world_lie_comm_fro"] for r in per_seed])), 4),
        "w2_mean_learned_lie_comm": round(float(np.mean([r["W24_2_ContinuousPhaseN2"]["learned_lie_comm_fro"] for r in per_seed])), 4),
        "w2_max_ab_lie_comm": float(max(r["W24_2_ContinuousPhaseN2"]["abelian_lie_meta"]["lie_commutator_fro"] for r in per_seed)),
        "w2_mean_vs_exact_d4": round(float(np.mean([r["W24_2_ContinuousPhaseN2"]["vs_exact_d4_strictmin"] for r in per_seed])), 6),
        "w2_mean_vs_symtab16": round(float(np.mean([r["W24_2_ContinuousPhaseN2"]["vs_symtab16_strictmin"] for r in per_seed])), 6),
        "w3_arms": w3_arms,
        "w3_synaptic_nbytes_all_equal": bool(all(r["W24_3_TransitiveSleepArchive"]["synaptic_matrix_nbytes_all_equal"] for r in per_seed)),
        "w3_synaptic_nbytes": int(per_seed[0]["W24_3_TransitiveSleepArchive"]["w_synaptic_nbytes"]),
        "w3_archive_geom_nbytes": int(per_seed[0]["W24_3_TransitiveSleepArchive"]["archive_geom_nbytes"]),
        "w3_archive_vault_nbytes": int(per_seed[0]["W24_3_TransitiveSleepArchive"]["archive_vault_nbytes"]),
        "w3_sleep_transient_nbytes": int(per_seed[0]["W24_3_TransitiveSleepArchive"]["sleep_transient_nbytes"]),
        "w3_live_vault_all_ok": bool(all(r["W24_3_TransitiveSleepArchive"]["live_haar_vault_receipt"]["ok"] for r in per_seed)),
        "w3_min_haar_nonid": round(float(min(r["W24_3_TransitiveSleepArchive"]["live_haar_vault_receipt"]["haar_nonid_fro"] for r in per_seed)), 4),
        "w3_max_vault_err": float(max(
            max(
                r["W24_3_TransitiveSleepArchive"]["live_haar_vault_receipt"]["max_geom_equiv_err"],
                r["W24_3_TransitiveSleepArchive"]["live_haar_vault_receipt"]["roundtrip_err"],
            )
            for r in per_seed
        )),
        "w4_arms": w4_arms,
        "w4_sg_compute_curve_overall": sg_ov,
        "w4_sg_compute_curve_known": sg_kn,
        "w4_spd_all_seeds": bool(all(r["W24_4_IntegratedLangWorld"]["spd_all_ok"] for r in per_seed)),
        "w4_archive_free_w2_swap_drop": round(float(np.mean([r["W24_4_IntegratedLangWorld"]["cross_organ_archive_free_w2_swap_drop"] for r in per_seed])), 6),
        "w4_awake_swap_drop": round(float(np.mean([r["W24_4_IntegratedLangWorld"]["cross_organ_awake_swap_drop"] for r in per_seed])), 6),
        "w4_vs_template": round(float(np.mean([r["W24_4_IntegratedLangWorld"]["vs_template_filler"] for r in per_seed])), 6),
        "w4_vs_sg1024": round(float(np.mean([r["W24_4_IntegratedLangWorld"]["vs_sentence_gate_1024x"] for r in per_seed])), 6),
        "w4_vs_no4p": round(float(np.mean([r["W24_4_IntegratedLangWorld"]["vs_no4phase_free5"] for r in per_seed])), 6),
        "w4_banned_verb_max_missing_ext": float(max(r["W24_4_IntegratedLangWorld"]["arms"]["Diagnostic_BannedMainVerb_d440"]["missing_question_ext_acc"] for r in per_seed)),
        "w4_pbase_noise_drop": float(w4_cuc["pbase_random_noise_drop"]),
        "w4_dfa_removal_drop": float(w4_cuc["dfa_removal_drop"]),
        "w4_min_poe_support": int(w4_cuc["min_poe_support_size"]),
    }

    # 1. Five Strictly Falsifiable Empirical Behavioral Gates
    p1_m = primary_out["W24_1_PathHazardThought_vs_MaxComparator"]["summary"]["mean_diff"]
    p2_m = primary_out["W24_2_ContinuousPhaseN2_vs_MaxComparator"]["summary"]["mean_diff"]
    p3_m = primary_out["W24_3_TransitiveSleepArchive_vs_MaxComparator"]["summary"]["mean_diff"]
    p4_m = primary_out["W24_4_IntegratedLangWorld_vs_MaxComparator"]["summary"]["mean_diff"]
    s2_m = secondary_out["S2_W24_2_StrictMin_vs_NoRelax_Indep"]["summary"]["mean_diff"]

    w1_main = w1_arms["ResonantGate_PathHazard_FreeRoll"]["decision_acc"]
    w2_main = w2_arms["ContinuousSO48_StrictMin_N2"]["acc_all"]
    w3_sl = w3_arms["Sleep_TransitiveFoldCore_Archive"]
    w3_aw_bc = w3_arms["AwakeEndOfDayOrth"]["acc_bc"]
    w3_afw2_ac = w3_arms["ArchiveFree_SelfComp_W_Plus_EtaW2_DevTuned"]["acc_ac_1step"]
    w3_afbwd_ac = w3_arms["ArchiveFree_BackwardRecall_Sleep_DevTuned"]["acc_ac_1step"]
    w4_full = w4_arms["Full_Integrated_Mind"]["ext_world_task_success"]

    emp_obs: dict[str, tuple[Any, bool]] = {
        "w24_1_jittered_path_hazard_thought_separation": (
            f"main={w1_main:.3f},vsMax={p1_m:+.3f},adcb={agg['w1_mean_ad_cb_margin']:+.3f},vsFix={agg['w1_mean_vs_fixed_tick']:+.3f}",
            w1_main >= 0.85 and p1_m >= 0.15 and agg["w1_mean_ad_cb_margin"] >= 0.12 and agg["w1_mean_vs_fixed_tick"] >= 0.18,
        ),
        "w24_2_continuous_so48_strictmin_n2_separation": (
            f"main={w2_main:.3f},vsMax={p2_m:+.3f},vsD4={agg['w2_mean_vs_exact_d4']:+.3f},vsTab={agg['w2_mean_vs_symtab16']:+.3f},s2={s2_m:+.3f}",
            w2_main >= 0.82 and p2_m >= 0.20 and agg["w2_mean_vs_exact_d4"] >= 0.20 and agg["w2_mean_vs_symtab16"] >= 0.25 and s2_m >= 0.25,
        ),
        "w24_3_day15_eroded_archive_sleep_consolidation": (
            f"J={w3_sl['joint_score']:.3f},AB={w3_sl['acc_ab']:.3f},BC={w3_sl['acc_bc']:.3f},AC={w3_sl['acc_ac_1step']:.3f},vsMax={p3_m:+.3f},awBC={w3_aw_bc:.3f},afW2={w3_afw2_ac:.3f},afBwd={w3_afbwd_ac:.3f}",
            w3_sl["joint_score"] >= 0.85 and w3_sl["acc_ab"] >= 0.85 and w3_sl["acc_bc"] >= 0.85
            and w3_sl["acc_ac_1step"] >= 0.82 and p3_m >= 0.25 and w3_aw_bc >= 0.88
            and w3_afw2_ac <= 0.35 and w3_afbwd_ac <= 0.35,
        ),
        "w24_4_integrated_poe_dfa_lang_ext_world_separation": (
            f"full={w4_full:.3f},vsMax={p4_m:+.3f},vsTpl={agg['w4_vs_template']:+.3f},vsSG={agg['w4_vs_sg1024']:+.3f},vsNo4={agg['w4_vs_no4p']:+.3f},afSwap={agg['w4_archive_free_w2_swap_drop']:+.3f}",
            w4_full >= 0.80 and p4_m >= 0.14 and agg["w4_vs_template"] >= 0.35
            and agg["w4_vs_sg1024"] >= 0.14 and agg["w4_vs_no4p"] >= 0.14
            and agg["w4_archive_free_w2_swap_drop"] >= 0.25,
        ),
        "nonredundant_primary_secondary_low_correlation": (
            f"dups={nonred['n_duplicates']},max_4x4_|r|={nonred['max_abs_primary_secondary_r']:.4f}",
            bool(nonred["ok"]),
        ),
    }

    empirical_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in EMPIRICAL_GATE_SPECS:
        obs, ok = emp_obs[gname]
        empirical_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    # 2. Twelve Deterministic Unit, Stability, Causality, Purity & Custody Checks
    recomp_sha = _canonical_sha256(hp_doc.get("selected"))
    hp_ok = bool(
        recomp_sha == str(hp_doc.get("selection_sha256"))
        and list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS)
        and (lock_ver is None or bool(lock_ver.get("verified")))
    )
    hess_uc = body_uc["n2_hessian_spd_check"]
    vault_uc = body_uc["haar_so48_vault_check"]
    raw_txt = disj["d452_body_raw_text_counts"]
    raw_sum = int(sum(raw_txt.values()))

    unit_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (
            len(disj["bare_assert_files"]),
            len(disj["bare_assert_files"]) == 0,
        ),
        "zero_forbidden_ast_text_and_arm_branches_in_d452_body": (
            f"ast={len(disj['d452_body_forbidden_hits'])},txt={raw_sum},arm_br={len(disj['d452_body_arm_regime_branch_hits'])}",
            len(disj["d452_body_forbidden_hits"]) == 0
            and raw_sum == 0
            and len(disj["d452_body_arm_regime_branch_hits"]) == 0,
        ),
        "pure_physics_ast_clean_all_executed_files": (
            f"clean={disj['pure_physics_ast_audit']['clean']},n={disj['pure_physics_ast_audit']['n_files_scanned']}",
            bool(disj["pure_physics_ast_audit"]["clean"]),
        ),
        "live_sys_setprofile_zero_banned_and_pickle_full_seed": (
            bool(disj["live_runtime_evaluate_seed"]["zero_scipy_ml_autograd_pickle_confirmed"]),
            bool(disj["live_runtime_evaluate_seed"]["zero_scipy_ml_autograd_pickle_confirmed"]),
        ),
        "seed_disjointness_clean_d400_to_d451": (
            f"clean={disj['clean']},stages={disj['n_prior_stages_checked']}",
            bool(disj["clean"]),
        ),
        "py_vs_pyo_bit_exact_dual_seed": (
            f"all_eq={parity['all_identical']},seeds={[e['seed'] for e in parity['seeds']]}",
            bool(parity["all_identical"]),
        ),
        "dp_wilcoxon_unit_check_verified": (
            bool(wilc_uc["verified"]),
            bool(wilc_uc["verified"]),
        ),
        "wave24_thm1a_resonant_gate_and_endpoint_witness": (
            f"gate={body_uc['resonant_gate_ok']},pw={body_uc['path_witness_ok']},Mdiff={agg['w1_max_true_endpoint_diff']:.1e},drift={agg['w1_max_outer_drift']:.1e},ties={agg['w1_min_stateless_ties']}",
            bool(
                body_uc["resonant_gate_ok"]
                and body_uc["path_witness_ok"]
                and agg["w1_max_true_endpoint_diff"] < 1e-12
                and agg["w1_max_true_k0_k4_haz"] < 1e-12
                and agg["w1_max_outer_drift"] == 0.0
                and agg["w1_max_rollout_opens"] == 0.0
                and agg["w1_min_stateless_ties"] > 0
            ),
        ),
        "wave24_thm1bc_rk4_stability_500_contraction_and_so48_lie_algebra": (
            f"|R|={body_uc['rk4_max_amp_factor']:.4f},c500={body_uc['n_contract_500']}/500({body_uc['max_contract_dist_500']:.1e}),lam={hess_uc['global_min_eig']:.2f},expLog={body_uc['exp_log_err']:.1e},[Ka,Kb]={agg['w2_max_ab_lie_comm']:.1e},so={body_uc['so_det_all_ok']}",
            bool(
                body_uc["n2_body_ok"]
                and hess_uc["ok"]
                and body_uc["so_det_all_ok"]
                and agg["w2_max_ab_lie_comm"] < 1e-12
            ),
        ),
        "wave24_thm2_live_inloop_haar_so48_archive_and_byte_accounting": (
            f"ns={body_uc['ns_isq_err']:.1e},awAC={body_uc['awake_ac_max']:.1e},liveOk={agg['w3_live_vault_all_ok']},min|Q-I|={agg['w3_min_haar_nonid']:.2f},err={agg['w3_max_vault_err']:.1e},W={agg['w3_synaptic_nbytes']}B(eq={agg['w3_synaptic_nbytes_all_equal']})",
            bool(
                body_uc["thm2_body_ok"]
                and vault_uc["ok"]
                and agg["w3_live_vault_all_ok"]
                and agg["w3_synaptic_nbytes_all_equal"]
            ),
        ),
        "wave24_thm3_w4_pbase_noise_and_dfa_removal_causality_proofs": (
            f"pbaseDrop={w4_cuc['pbase_random_noise_drop']:+.3f},dfaDrop={w4_cuc['dfa_removal_drop']:+.3f},supp={w4_cuc['min_poe_support_size']},w0Kn={w4_cuc['zero_w_known_acc']:.3f},spd={agg['w4_spd_all_seeds']},ban={agg['w4_banned_verb_max_missing_ext']:.3f}",
            bool(
                body_uc["thm3_body_ok"]
                and w4_cuc["pbase_causally_necessary"]
                and w4_cuc["dfa_causally_necessary"]
                and w4_cuc["zero_w_sanity_ok"]
                and w4_cuc["non_one_hot_support_ok"]
                and agg["w4_spd_all_seeds"]
                and agg["w4_banned_verb_max_missing_ext"] == 0.0
            ),
        ),
        "selection_sha256_and_prereg_lock_custody": (
            f"sha={recomp_sha[:10]},lock={lock_ver['verified'] if lock_ver else 'dev'}",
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
        "study_id": "d452_opus_proof_thought_n2_archive_language",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d452_config": dataclasses.asdict(D452Config()),
        "body_config": dataclasses.asdict(S11V3BodyConfig()),
        "dev_selected_hyperparams": hp_doc,
        "provenance": {
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "lock_verified": bool(lock_ver["verified"]) if lock_ver is not None else None,
            "n_locked_files_verified": int(lock_ver["n_verified"]) if lock_ver is not None else 0,
            "n_locked_files_total": int(lock_ver["n_total"]) if lock_ver is not None else 0,
            "lock_sha256": lock_ver["lock_sha256"] if lock_ver is not None else None,
            "selection_sha256": str(hp_doc["selection_sha256"]),
            "py_pyo_parity_identical": bool(parity["all_identical"]),
            "py_pyo_parity_seeds": parity["seeds"],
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
    parser = argparse.ArgumentParser(description="Run Stage S11-v3 (d452) Opus-Proof Integration Study.")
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
        hp_doc = run_dev_hyperparam_grid_search(DEV_SEEDS, D452Config(), workers=int(args.workers))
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

    # Dual-seed parity check: BOTH first and last seed (`45211` & `45230` in fresh; `45201` & `45205` in dev!)
    parity_path = art_dir / ("py_pyo_parity_dev.json" if args.mode == "dev" else "py_pyo_parity.json")
    parity = verify_py_pyo_parity_dual(
        [(seeds[0], True, per_seed[0]), (seeds[-1], False, per_seed[-1])],
        hp_path,
        out_path=parity_path,
    )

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
        res_out = _PKG_DIR / "results_d452.json"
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
