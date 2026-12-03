"""
Stage S10-B3 (`d447_final_temporal_and_homeostat_integration`) Runner, Reproducible Dev Grid Locker,
Pre-Fresh Cryptographic Lock Verifier, and Bit-Exact `python3 == python3 -O` Parity Auditor (`run_d447.py`).

Pure Python stdlib + NumPy ONLY (ZERO `scipy`, ZERO `pickle`, ZERO bare `assert`s,
single-threaded BLAS/OpenMP, `<= 4` workers).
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
from d447_body import S10B3BodyConfig, require, verify_s10b3_body_unit_checks  # noqa: E402
from d447_probes import (  # noqa: E402
    D447Config,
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
    "d447_body.py",
    "d447_probes.py",
    "check_seed_disjointness.py",
    "generate_report.py",
    "run_d447.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/dev_selected_hyperparams.json",
    "artifacts/results_dev.json",
    "artifacts/REPORT_DEV.md",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d447.json",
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

# 8 Strictly Falsifiable Empirical Physical-Law Gates (ZERO analytic/construction tautologies!)
EMPIRICAL_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    ("fth1_pacemaker_latch_beats_ema_and_subspacepow8", "temporal_equal_norm", "commit>=0.85 & margin>=+0.15 & lag32_vs_sub8>=+0.20"),
    ("fth2_2x2_and_nonabelian_beats_abelian_nonid", "temporal_2x2_wire", "full>=0.85 & credit>=+0.15 & wm>=+0.15 & vs_abelian>=+0.15 & abba>=+0.30"),
    ("fth3_equal_norm_unsup_c4_beats_81pt_static_all_4_slices", "homeostat_factorial", "occ25>+0.20 & occ75>+0.20 & M64>+0.20 & M256>+0.20"),
    ("fth3_zero_retune_m256_worst_cell_phase_swap_and_oracle_static", "homeostat_transfer", "min64>=0.78 & min256>=0.78 & swap>=0.80 & swap_diff>+0.20 & beats_oracle_static"),
    ("fth3_equal_norm_81pt_static_3way_impossibility_ceiling", "homeostat_impossibility", "minR<0.35 & maxR>=0.75 & mean<=0.65"),
    ("fth4_multiphase_life_all_3_components_strong", "homeostat_life", "util>=0.82 & d1>=0.82 & d2>=0.78"),
    ("fth4_beats_best_comp_static_and_openloop_wrongphase", "homeostat_closed_loop", "vs_best>=+0.12 & vs_openloop>=+0.20 & vs_static>=+0.20"),
    ("fth4_uncancelled_nonabelian_wire_and_thermal_erosion", "homeostat_wire_thermal", "vs_abelian_wire>=+0.10 & seq_abba>=+0.30 & thermal_d1_drop>=+0.25"),
)

# 16 Deterministic Unit, Analytic, Construction, Custody & Hygiene Checks (Strictly Separate!)
UNIT_CHECK_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene", "== 0"),
    ("zero_forbidden_ast_and_argmax_text_in_d447_body", "body_purity", "ast==0 & text_argmax==0"),
    ("zero_if_regime_arm_T_ast_in_fth4_and_body", "branch_purity", "fth4_if==0 & body_bad==0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene", "== True"),
    ("live_setprofile_zero_pickle_and_banned", "hygiene", "dev(44701) & fresh(44711 in fresh mode) clean"),
    ("seed_disjointness_clean_d400_to_d446", "custody", "== True"),
    ("py_vs_pyo_bit_exact", "determinism", "== True"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "== True"),
    ("no_duplicate_contrast_vectors_all_8", "statistical_hygiene", "n_duplicates == 0"),
    ("strict_equal_unit_norm_fth1_fth2_and_all_3_fth3_regimes", "construction", "max| ||x||-1 | <= 1e-14"),
    ("fth1_so64_prototype_rotation_invariance_and_matched_subproj", "construction", "rot_diff<1e-13 & |t0-dist|<0.05 & std(w^8)>0.10"),
    ("so64_nonabelian_vs_abelian_nonid_wire_algebra", "construction", "orth<1e-12 & |det-1|<1e-12 & na_comm>4 & ab_comm<=1e-13 & ab_nid>4 & drift==0"),
    ("ep_and_full_episode_bptt_fd_gradcheck_cos_ge_0999999", "analytic_ep", "ep>=0.999999 & bptt1>=0.999999 & bptt2>=0.999999"),
    ("fth3_dynamical_nov_and_R_amplitude_sensitivity", "dynamical_emergence", "|d_nov|>0.50 & |d_R|>0.50 for identical x"),
    ("fth3_uniform_init_phases_and_unsupervised_3means_order_inv", "construction", "R_init_M64<0.28 & M256<0.16 & perm_diff<=1e-14"),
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
    return evaluate_single_seed(int(seed), hp_doc, D447Config(), run_unit_checks=bool(run_uc))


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
        "from d447_probes import D447Config, evaluate_single_seed",
        f"hp = json.loads(pathlib.Path({str(hp_path)!r}).read_text(encoding='utf-8'))",
        f"row = evaluate_single_seed({int(seed)}, hp, D447Config(), run_unit_checks=True)",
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
        "study_id": "d447_final_temporal_and_homeostat_integration",
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "selection_sha256": str(hp_doc["selection_sha256"]),
        "d447_config": dataclasses.asdict(D447Config()),
        "body_config": dataclasses.asdict(S10B3BodyConfig()),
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
        holm_passed = bool(summ["direction_matched"] and h["significant_at_0_05"])
        dev_dir_passed = bool(summ["direction_matched"] and summ["wins"] == n_s)
        primary_out[cname] = {
            "rung": rung,
            "summary": summ,
            "holm": h,
            "passed": holm_passed,
            "dev_directional_passed": dev_dir_passed,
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

    # Check strictly 0 duplicate contrast vectors & measure max |r| across Primary x Secondary pairs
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

    # Per-cell FTH-3 aggregates for M = 64 and M = 256
    fth3_cells: dict[str, dict[str, dict[str, float]]] = {}
    fth3_obs: dict[str, dict[str, dict[str, float]]] = {}
    for m_key in ("M64", "M256"):
        fth3_cells[m_key] = {}
        sample_obs = per_seed[0]["FTH_3_EqualNormUnsupHomeostat"][m_key]["observables"]
        cell_keys = sorted(sample_obs.keys())
        for aname in ("Endogenous_UnsupC4_Selector", "BestStatic_81pt_DevGridWinner"):
            fth3_cells[m_key][aname] = {
                ck: round(
                    float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"][m_key]["arms"][aname][ck] for r in per_seed])),
                    6,
                )
                for ck in cell_keys
            }
        fth3_obs[m_key] = {
            ck: {
                mk: round(
                    float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"][m_key]["observables"][ck][mk] for r in per_seed])),
                    6,
                )
                for mk in ("mean_R_init", "mean_R_probe", "mean_nov_probe")
            }
            for ck in cell_keys
        }

    fth1_arms = _agg_arms(per_seed, "FTH_1_PacemakerLatchDelayedCredit", "arms")
    fth2_arms = _agg_arms(per_seed, "FTH_2_NonAbelian2x2VsAbelianWire", "arms")
    fth3_arms = _agg_arms(per_seed, "FTH_3_EqualNormUnsupHomeostat", "arms")
    fth4_arms = _agg_arms(per_seed, "FTH_4_BranchlessNonAbelianLife", "arms")

    max_norm_err_fth1 = max(float(r["FTH_1_PacemakerLatchDelayedCredit"]["max_unit_norm_err"]) for r in per_seed)
    max_norm_err_fth2 = max(float(r["FTH_2_NonAbelian2x2VsAbelianWire"]["max_unit_norm_err"]) for r in per_seed)
    max_norm_err_fth3 = max(float(r["FTH_3_EqualNormUnsupHomeostat"]["max_unit_norm_err"]) for r in per_seed)
    max_norm_err_all = max(max_norm_err_fth1, max_norm_err_fth2, max_norm_err_fth3)

    fth3_max_r_init_m64 = max(float(v["mean_R_init"]) for v in fth3_obs["M64"].values())
    fth3_max_r_init_m256 = max(float(v["mean_R_init"]) for v in fth3_obs["M256"].values())

    fth1_s1_diff = round(float(np.mean([r["FTH_1_PacemakerLatchDelayedCredit"]["s1_lag32_vs_subspacepow8_diff"] for r in per_seed])), 6)
    fth2_pure_credit = round(float(np.mean([r["FTH_2_NonAbelian2x2VsAbelianWire"]["pure_credit_matched_wm_diff"] for r in per_seed])), 6)
    fth2_pure_wm = round(float(np.mean([r["FTH_2_NonAbelian2x2VsAbelianWire"]["pure_wm_matched_credit_diff"] for r in per_seed])), 6)
    fth2_vs_abelian = round(float(np.mean([r["FTH_2_NonAbelian2x2VsAbelianWire"]["vs_abelian_all4_diff"] for r in per_seed])), 6)
    fth2_s2_abba = round(float(np.mean([r["FTH_2_NonAbelian2x2VsAbelianWire"]["s2_order_pair_ab_ba_diff"] for r in per_seed])), 6)
    fth3_swap_diff = round(float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"]["phase_swap_diff"] for r in per_seed])), 6)
    fth4_vs_static = round(float(np.mean([r["FTH_4_BranchlessNonAbelianLife"]["vs_static_diff"] for r in per_seed])), 6)
    fth4_vs_openloop = round(float(np.mean([r["FTH_4_BranchlessNonAbelianLife"]["vs_openloop_diff"] for r in per_seed])), 6)
    fth4_vs_abelian = round(float(np.mean([r["FTH_4_BranchlessNonAbelianLife"]["vs_abelian_wire_diff"] for r in per_seed])), 6)
    fth4_seq_vs_abelian = round(float(np.mean([r["FTH_4_BranchlessNonAbelianLife"]["seq_abba_vs_abelian_diff"] for r in per_seed])), 6)
    fth4_s4_thermal = round(float(np.mean([r["FTH_4_BranchlessNonAbelianLife"]["s4_thermal_erosion_protection_diff"] for r in per_seed])), 6)

    agg: dict[str, Any] = {
        "max_unit_norm_err_fth1": float(max_norm_err_fth1),
        "max_unit_norm_err_fth2": float(max_norm_err_fth2),
        "max_unit_norm_err_fth3": float(max_norm_err_fth3),
        "max_unit_norm_err_all": float(max_norm_err_all),
        "max_primary_secondary_abs_r": float(max_ps_abs_r),
        "primary_secondary_abs_r_pairs": ps_corrs,
        "fth1_arms": fth1_arms,
        "fth1_mean_subproj_t0": round(float(np.mean([r["FTH_1_PacemakerLatchDelayedCredit"]["mean_subproj_t0"] for r in per_seed])), 6),
        "fth1_mean_subproj_dist": round(float(np.mean([r["FTH_1_PacemakerLatchDelayedCredit"]["mean_subproj_dist"] for r in per_seed])), 6),
        "fth1_std_subproj_pow8": round(float(np.mean([r["FTH_1_PacemakerLatchDelayedCredit"]["std_subproj_pow8"] for r in per_seed])), 6),
        "fth1_gate_precision": fth1_arms["CommitSlot_PacemakerLatch_EP"]["gate_precision"],
        "fth1_gate_recall": fth1_arms["CommitSlot_PacemakerLatch_EP"]["gate_recall"],
        "fth1_gate_f1": fth1_arms["CommitSlot_PacemakerLatch_EP"]["gate_f1"],
        "fth2_arms": fth2_arms,
        "fth2_max_outer_drift": round(
            float(max(r["FTH_2_NonAbelian2x2VsAbelianWire"]["arms"]["GatedWire_GatedCredit"]["i_outer_max_drift"] for r in per_seed)), 12
        ),
        "fth3_arms": fth3_arms,
        "fth3_cells": fth3_cells,
        "fth3_obs": fth3_obs,
        "fth3_max_r_init_m64": round(fth3_max_r_init_m64, 6),
        "fth3_max_r_init_m256": round(fth3_max_r_init_m256, 6),
        "fth3_purity_m64": round(float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"]["M64"]["cluster_purity"] for r in per_seed])), 6),
        "fth3_purity_m256": round(float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"]["M256"]["cluster_purity"] for r in per_seed])), 6),
        "fth3_purity_swap": round(float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"]["PhaseSwap_M64"]["cluster_purity"] for r in per_seed])), 6),
        "fth3_mean_occ25_diff": round(float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"]["occ25_diff"] for r in per_seed])), 6),
        "fth3_mean_occ75_diff": round(float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"]["occ75_diff"] for r in per_seed])), 6),
        "fth3_mean_m64_diff": round(float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"]["m64_diff"] for r in per_seed])), 6),
        "fth3_mean_m256_diff": round(float(np.mean([r["FTH_3_EqualNormUnsupHomeostat"]["m256_diff"] for r in per_seed])), 6),
        "fth3_endo_min_mean_cell_m64": round(float(min(fth3_cells["M64"]["Endogenous_UnsupC4_Selector"].values())), 6),
        "fth3_endo_min_mean_cell_m256": round(float(min(fth3_cells["M256"]["Endogenous_UnsupC4_Selector"].values())), 6),
        "fth4_arms": fth4_arms,
        "fth4_endo_max_outer_drift": round(
            float(max(r["FTH_4_BranchlessNonAbelianLife"]["arms"]["Endogenous_Multiphase_NonAbelian"]["i_outer_max_drift"] for r in per_seed)), 12
        ),
        "fth4_endo_max_hbar": round(
            float(max(r["FTH_4_BranchlessNonAbelianLife"]["arms"]["Endogenous_Multiphase_NonAbelian"]["max_hbar_seen"] for r in per_seed)), 6
        ),
        "fth4_endo_max_raw_norm": round(
            float(max(r["FTH_4_BranchlessNonAbelianLife"]["arms"]["Endogenous_Multiphase_NonAbelian"]["max_raw_norm_before_cap"] for r in per_seed)), 6
        ),
        "fth4_endo_max_capped_norm": round(
            float(max(r["FTH_4_BranchlessNonAbelianLife"]["arms"]["Endogenous_Multiphase_NonAbelian"]["max_capped_norm_seen"] for r in per_seed)), 6
        ),
        "causality_killtests": {
            "fth1_s1_l32_vs_subspacepow8": fth1_s1_diff,
            "fth2_pure_credit": fth2_pure_credit,
            "fth2_pure_wm": fth2_pure_wm,
            "fth2_vs_abelian_all4": fth2_vs_abelian,
            "fth2_s2_abba_vs_abelian": fth2_s2_abba,
            "fth3_phase_swap_diff": fth3_swap_diff,
            "fth4_vs_static": fth4_vs_static,
            "fth4_vs_openloop": fth4_vs_openloop,
            "fth4_vs_abelian_wire": fth4_vs_abelian,
            "fth4_seq_vs_abelian": fth4_seq_vs_abelian,
            "fth4_s4_thermal_d1_drop": fth4_s4_thermal,
        },
    }

    body_uc = per_seed[0].get("body_unit_checks") or verify_s10b3_body_unit_checks(seeds[0])

    # 1. Eight Strictly Falsifiable Empirical Physical-Law Gates
    f1_commit = fth1_arms["CommitSlot_PacemakerLatch_EP"]["mean_acc"]
    f1_margin = primary_out["FTH_1_PacemakerLatch_vs_BestBaseline_InSubspaceEqualNormAcc"]["summary"]["mean_diff"]
    f2_full = fth2_arms["GatedWire_GatedCredit"]["test_acc"]
    f3_orac_diff = fth3_arms["PerSeed_OracleStatic_Diag"]["endo_minus_oracle_static_M64"]
    f4_endo = fth4_arms["Endogenous_Multiphase_NonAbelian"]
    f4_margin = primary_out["FTH_4_EndogenousMultiphaseNonAbelian_vs_BestComparator_JointLifeScore"]["summary"]["mean_diff"]

    emp_obs: dict[str, tuple[Any, bool]] = {
        "fth1_pacemaker_latch_beats_ema_and_subspacepow8": (
            f"commit={f1_commit:.3f},margin={f1_margin:+.3f},l32_sub8={fth1_s1_diff:+.3f}",
            f1_commit >= 0.85 and f1_margin >= 0.15 and fth1_s1_diff >= 0.20,
        ),
        "fth2_2x2_and_nonabelian_beats_abelian_nonid": (
            f"full={f2_full:.3f},cred={fth2_pure_credit:+.3f},wm={fth2_pure_wm:+.3f},ab4={fth2_vs_abelian:+.3f},abba={fth2_s2_abba:+.3f}",
            f2_full >= 0.85
            and fth2_pure_credit >= 0.15
            and fth2_pure_wm >= 0.15
            and fth2_vs_abelian >= 0.15
            and fth2_s2_abba >= 0.30,
        ),
        "fth3_equal_norm_unsup_c4_beats_81pt_static_all_4_slices": (
            f"o25={agg['fth3_mean_occ25_diff']:+.3f},o75={agg['fth3_mean_occ75_diff']:+.3f},m64={agg['fth3_mean_m64_diff']:+.3f},m256={agg['fth3_mean_m256_diff']:+.3f}",
            agg["fth3_mean_occ25_diff"] > 0.20
            and agg["fth3_mean_occ75_diff"] > 0.20
            and agg["fth3_mean_m64_diff"] > 0.20
            and agg["fth3_mean_m256_diff"] > 0.20,
        ),
        "fth3_zero_retune_m256_worst_cell_phase_swap_and_oracle_static": (
            f"min64={agg['fth3_endo_min_mean_cell_m64']:.3f},min256={agg['fth3_endo_min_mean_cell_m256']:.3f},swap={fth3_arms['Endogenous_UnsupC4_Selector']['phase_swap_mean_M64']:.3f},sw_d={fth3_swap_diff:+.3f},orac_d={f3_orac_diff:+.3f}",
            agg["fth3_endo_min_mean_cell_m64"] >= 0.78
            and agg["fth3_endo_min_mean_cell_m256"] >= 0.78
            and fth3_arms["Endogenous_UnsupC4_Selector"]["phase_swap_mean_M64"] >= 0.80
            and fth3_swap_diff > 0.20
            and f3_orac_diff > 0.20,
        ),
        "fth3_equal_norm_81pt_static_3way_impossibility_ceiling": (
            f"minR={fth3_arms['BestStatic_81pt_DevGridWinner']['min_regime_M64']:.3f},maxR={fth3_arms['BestStatic_81pt_DevGridWinner']['max_regime_M64']:.3f},mean={fth3_arms['BestStatic_81pt_DevGridWinner']['mean_joint']:.3f}",
            fth3_arms["BestStatic_81pt_DevGridWinner"]["min_regime_M64"] < 0.35
            and fth3_arms["BestStatic_81pt_DevGridWinner"]["max_regime_M64"] >= 0.75
            and fth3_arms["BestStatic_81pt_DevGridWinner"]["mean_joint"] <= 0.65,
        ),
        "fth4_multiphase_life_all_3_components_strong": (
            f"util={f4_endo['mean_multiphase_utility']:.3f},d1={f4_endo['final_day1_retention']:.3f},d2={f4_endo['final_day2_recall']:.3f}",
            f4_endo["mean_multiphase_utility"] >= 0.82
            and f4_endo["final_day1_retention"] >= 0.82
            and f4_endo["final_day2_recall"] >= 0.78,
        ),
        "fth4_beats_best_comp_static_and_openloop_wrongphase": (
            f"vs_best={f4_margin:+.3f},vs_ol={fth4_vs_openloop:+.3f},vs_st={fth4_vs_static:+.3f}",
            f4_margin >= 0.12 and fth4_vs_openloop >= 0.20 and fth4_vs_static >= 0.20,
        ),
        "fth4_uncancelled_nonabelian_wire_and_thermal_erosion": (
            f"vs_ab={fth4_vs_abelian:+.3f},seq={fth4_seq_vs_abelian:+.3f},d1_hot={fth4_s4_thermal:+.3f}",
            fth4_vs_abelian >= 0.10 and fth4_seq_vs_abelian >= 0.30 and fth4_s4_thermal >= 0.25,
        ),
    }

    empirical_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in EMPIRICAL_GATE_SPECS:
        obs, ok = emp_obs[gname]
        empirical_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    # 2. Sixteen Deterministic Unit, Analytic, Construction & Custody Checks
    recomp_sha = _canonical_sha256(hp_doc.get("selected"))
    hp_sha_ok = bool(
        recomp_sha == str(hp_doc.get("selection_sha256"))
        and list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS)
        and (lock_ver is None or bool(lock_ver.get("selection_sha256_verified")))
    )
    so64_ok = bool(
        body_uc["so64_wire_ok"]
        and body_uc.get("so64_det_ok", True)
        and agg["fth2_max_outer_drift"] == 0.0
        and agg["fth4_endo_max_outer_drift"] == 0.0
    )
    caps_and_sha_ok = bool(
        body_uc["caps_ok"]
        and agg["fth4_endo_max_raw_norm"] > 1.05
        and agg["fth4_endo_max_capped_norm"] <= 1.05 + 1e-12
        and agg["fth4_endo_max_hbar"] <= 0.96 + 1e-12
        and hp_sha_ok
    )
    rot_and_sub_ok = bool(
        body_uc["pm_rot_inv_ok"]
        and abs(agg["fth1_mean_subproj_t0"] - agg["fth1_mean_subproj_dist"]) < 0.05
        and agg["fth1_std_subproj_pow8"] > 0.10
    )
    uniform_and_km_ok = bool(
        fth3_max_r_init_m64 < 0.28
        and fth3_max_r_init_m256 < 0.16
        and body_uc["selector_ok"]
    )
    br_aud = disj["fth4_and_body_branch_audit"]
    live_fresh_doc = disj.get("live_runtime_evaluate_fresh_seed")
    live_prof_ok = bool(
        disj["live_runtime_all_clean"]
        and ((not is_fresh) or (live_fresh_doc is not None and bool(live_fresh_doc["zero_scipy_ml_autograd_pickle_confirmed"])))
    )

    unit_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (len(disj["bare_assert_files"]), len(disj["bare_assert_files"]) == 0),
        "zero_forbidden_ast_and_argmax_text_in_d447_body": (
            f"ast={len(disj['d447_body_forbidden_hits'])},txt={disj['d447_body_argmax_text_count']}",
            len(disj["d447_body_forbidden_hits"]) == 0 and int(disj["d447_body_argmax_text_count"]) == 0,
        ),
        "zero_if_regime_arm_T_ast_in_fth4_and_body": (
            f"fth4_if={br_aud['fth4_arm_if_count']},body_bad={len(br_aud['body_bad_branch_hits'])}",
            bool(br_aud["clean"]),
        ),
        "pure_physics_ast_clean_all_executed_files": (bool(disj["pure_physics_ast_audit"]["clean"]), bool(disj["pure_physics_ast_audit"]["clean"])),
        "live_setprofile_zero_pickle_and_banned": (
            f"dev44701={disj['live_runtime_evaluate_dev_seed']['zero_scipy_ml_autograd_pickle_confirmed']},fresh44711={live_fresh_doc['zero_scipy_ml_autograd_pickle_confirmed'] if live_fresh_doc else 'pre_lock_skipped'}",
            live_prof_ok,
        ),
        "seed_disjointness_clean_d400_to_d446": (bool(disj["clean"]), bool(disj["clean"])),
        "py_vs_pyo_bit_exact": (
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
        ),
        "dp_wilcoxon_unit_check_verified": (bool(wilc_uc["verified"]), bool(wilc_uc["verified"])),
        "no_duplicate_contrast_vectors_all_8": (f"dup={len(dup_pairs)},max_ps_r={max_ps_abs_r:.3f}", len(dup_pairs) == 0),
        "strict_equal_unit_norm_fth1_fth2_and_all_3_fth3_regimes": (
            f"f1={max_norm_err_fth1:.1e},f2={max_norm_err_fth2:.1e},f3={max_norm_err_fth3:.1e}",
            max_norm_err_all <= 1e-14,
        ),
        "fth1_so64_prototype_rotation_invariance_and_matched_subproj": (
            f"rot={body_uc['pm_rot_max_gate_diff']:.1e},sub=({agg['fth1_mean_subproj_t0']:.3f},{agg['fth1_mean_subproj_dist']:.3f}),std8={agg['fth1_std_subproj_pow8']:.3f}",
            rot_and_sub_ok,
        ),
        "so64_nonabelian_vs_abelian_nonid_wire_algebra": (
            f"orth={body_uc['so64_max_orth_err']:.1e},na_c={body_uc['so64_nonabelian_comm_fro']:.2f},ab_c={body_uc['so64_abelian_comm_fro']:.1e},ab_nid={body_uc['so64_abelian_nid_a']:.2f},drift={agg['fth4_endo_max_outer_drift']:.1e}",
            so64_ok,
        ),
        "ep_and_full_episode_bptt_fd_gradcheck_cos_ge_0999999": (
            f"ep={body_uc['ep_fd_cos']:.9f},bptt1={body_uc['bptt_fth1_full_ep_cos']:.9f},bptt2={body_uc['bptt_fth2_full_ep_cos']:.9f}",
            bool(body_uc["ep_fd_ok"]),
        ),
        "fth3_dynamical_nov_and_R_amplitude_sensitivity": (
            f"d_nov={body_uc['dyn_delta_nov_same_x']:.3f},d_R={body_uc['dyn_delta_R_same_x']:.3f}",
            bool(body_uc["dyn_amp_sens_ok"]),
        ),
        "fth3_uniform_init_phases_and_unsupervised_3means_order_inv": (
            f"M64={fth3_max_r_init_m64:.3f},M256={fth3_max_r_init_m256:.3f},perm={body_uc['kmeans_perm_max_diff']:.1e}",
            uniform_and_km_ok,
        ),
        "answer_homeostasis_binding_satcap_and_selection_sha256": (
            f"raw={agg['fth4_endo_max_raw_norm']:.3f},cap={agg['fth4_endo_max_capped_norm']:.3f},hbar={agg['fth4_endo_max_hbar']:.3f},sha={recomp_sha[:10]}",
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
        "study_id": "d447_final_temporal_and_homeostat_integration",
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_total_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d447_config": dataclasses.asdict(D447Config()),
        "body_config": dataclasses.asdict(S10B3BodyConfig()),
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
            "live_setprofile_dev_44701_clean": bool(disj["live_runtime_evaluate_dev_seed"]["zero_scipy_ml_autograd_pickle_confirmed"]),
            "live_setprofile_fresh_44711_clean": (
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
    parser = argparse.ArgumentParser(description="Run Stage S10-B3 (d447) Final TEMPORAL + HOMEOSTAT Organ Integration Study.")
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
        hp_doc = run_dev_hyperparam_grid_search(DEV_SEEDS, D447Config(), workers=int(args.workers))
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

    # In dev mode: ONLY profile dev seed 44701 (zero fresh-seed contact pre-lock!).
    # In fresh mode: profile BOTH dev seed 44701 AND fresh seed 44711!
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
        results_doc["unit_checks"]["seed_disjointness_clean_d400_to_d446"]["observed"] = bool(disj2["clean"])
        results_doc["unit_checks"]["seed_disjointness_clean_d400_to_d446"]["passed"] = bool(disj2["clean"])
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
        res_out = _PKG_DIR / "results_d447.json"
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
