"""
Stage S12 (`d448_world_agency_and_detachment_integration`) Runner, Pre-Fresh Cryptographic Locker,
Fresh `n = 20` Confirmatory Evaluator, `python3 == python3 -O` Parity Auditor, & Report Generator
(`run_d448.py`).

100% Pure Physics / Math / Geometry (Python stdlib + NumPy ONLY — ZERO `scipy`, ZERO `pickle`,
ZERO bare `assert`s, single-threaded BLAS/OpenMP).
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

from d448_body import _require  # noqa: E402
from d448_stats import (  # noqa: E402
    audit_live_sys_setprofile,
    audit_pure_physics_ast,
    audit_seed_disjointness,
    benjamini_hochberg_directional,
    dp_wilcoxon_unit_check,
    file_sha256,
    holm_bonferroni,
    summarize_paired_diffs,
    verify_rk4_lohe_and_group_unit_checks,
)
from d448_worlds import (  # noqa: E402
    D448Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    SECONDARY_CONTRASTS,
    compute_selection_sha256,
    evaluate_single_seed,
    run_dev_hyperparam_selection,
)

STUDY_ID = "d448_world_agency_and_detachment_integration"

LOCKED_CODE_AND_PROTOCOL_FILES: tuple[str, ...] = (
    "__init__.py",
    "d448_body.py",
    "d448_lang.py",
    "d448_worlds.py",
    "d448_stats.py",
    "run_d448.py",
    "test_d448.py",
    "PROTOCOL.md",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/dev_selected_hyperparams.json",
    "artifacts/results_dev.json",
    "artifacts/parity_dev.json",
    "artifacts/REPORT_DEV.md",
)

FRESH_OUTPUT_FILES: tuple[str, ...] = (
    "results_fresh.json",
    "parity_receipt.json",
    "REPORT.md",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "timestamp_utc",
    "wall_time_s",
    "elapsed_s",
})

# Strictly Falsifiable Empirical Gates (ZERO algebraic/architectural tautologies!)
EMPIRICAL_GATE_SPECS: tuple[tuple[str, str, str], ...] = (
    (
        "wad1_causal_world_intervention_and_nondegenerate_abelian",
        "world_causality_and_baseline",
        "perm_obs_div>0.25 & abelian_viab>=0.30 & live_viab>=0.75",
    ),
    (
        "wad2_nondegenerate_working_baselines_and_interior_wait",
        "agency1_baseline_sanity",
        "always_speak_acc>=0.65 & always_wait_acc>=0.85 & wait_rate in [0.15, 0.75]",
    ),
    (
        "wad3_threeway_all_modes_active_and_nondegenerate_periodic",
        "agency2_threeway_activity",
        "n_learn>=12 & n_replay>=3 & n_skip>=12 & periodic>=0.35 & live>=0.80",
    ),
    (
        "wad4_live_lang_expressive_utterance_diversity",
        "lang_non_triviality",
        "min_seed_distinct_utterances >= 16",
    ),
    (
        "wad4_leaky_core_works_attached_and_collapses_detached",
        "negative_control_validity",
        "leaky_attached>=0.70 & 0.30<=leaky_detached<=0.60",
    ),
    (
        "wad_lohe_oscillator_physical_concentration",
        "oscillator_convergence",
        "mean winner_mass >= 0.80 across WAD-1/2/3",
    ),
)

# Deterministic Unit, Algebraic, Architectural, Purity & Custody Checks (Strictly Separate!)
UNIT_CHECK_SPECS: tuple[tuple[str, str, str], ...] = (
    ("zero_bare_asserts_all_executed_files", "hygiene", "== 0"),
    ("zero_forbidden_linalg_sort_argmax_in_d448_body", "body_purity", "ast==0 & txt_argmax==0"),
    ("pure_physics_ast_clean_all_executed_files", "hygiene", "== True"),
    ("live_sys_setprofile_zero_banned_on_full_seed", "runtime_purity", "full_seed & 0 banned/pickle"),
    ("seed_disjointness_clean", "custody", "dev vs fresh vs d400..d447 == 0"),
    ("py_vs_pyo_bit_exact", "determinism", "python3 == python3 -O == pooled"),
    ("dp_wilcoxon_unit_check_verified", "numerical_identity", "== True"),
    ("strict_equal_unit_norm_all_observations", "norm_invariant", "max | ||x|| - 1 | < 1e-12"),
    ("rk4_lohe_sphere_conservation_and_analytic_parity", "analytic_identity", "err<1e-8 & norm<1e-8 & dissip"),
    ("s3_nonabelian_vs_abelian_so12_group_axioms", "algebraic_identity", "noncomm>2 & orth/det/comm<1e-12 & nonid>2"),
    ("wad3_hard_energy_and_archive_budget_invariant", "budget_invariant", "E<=E_max & slots<=M_max"),
    ("wad4_attached_vs_detached_exact_zero_invariance", "architectural_invariant", "core==0 & act==0 & viab==0 & CoreSys sig"),
    ("wad4_lang_poe_grounding_and_4phase_grammar_check", "grounding_invariant", "ungrounded==0.0 & 100% 4-phase & Z<1"),
    ("selection_sha256_recomputed_and_lock_custody", "custody", "sha256 match & lock verified"),
)


def _utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _strip_wall_clock(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {k: _strip_wall_clock(v) for k, v in obj.items() if k not in WALL_CLOCK_KEYS}
    if isinstance(obj, list):
        return [_strip_wall_clock(v) for v in obj]
    return obj


def _portable_entry(fpath: Path) -> dict[str, str]:
    resolved = fpath.resolve()
    try:
        rel = resolved.relative_to(_REPO_ROOT.resolve())
        return {"repo_rel_path": str(rel), "sha256": file_sha256(resolved)}
    except ValueError:
        return {"path": str(resolved), "sha256": file_sha256(resolved)}


def _resolve_entry(entry: dict[str, str]) -> Path:
    if "repo_rel_path" in entry:
        return _REPO_ROOT / entry["repo_rel_path"]
    return Path(entry["path"])


def _worker_eval(args_pair: tuple[int, dict[str, Any]]) -> dict[str, Any]:
    seed, hp_doc = args_pair
    return evaluate_single_seed(int(seed), hp_doc, D448Config())


def verify_py_pyo_parity(
    seed: int,
    hp_path: Path,
    *,
    pooled_row: dict[str, Any] | None,
    out_path: Path,
) -> dict[str, Any]:
    """Run exact single-seed evaluation under `python3` and `python3 -O` and verify bit-exact parity."""
    code = "\n".join([
        "import json, pathlib, sys",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "from d448_worlds import D448Config, evaluate_single_seed",
        f"hp = json.loads(pathlib.Path({str(hp_path)!r}).read_text(encoding='utf-8'))",
        f"row = evaluate_single_seed({int(seed)}, hp, D448Config())",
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

    s1 = json.dumps(_strip_wall_clock(json.loads(out1)), sort_keys=True, separators=(",", ":")).encode("utf-8")
    s2 = json.dumps(_strip_wall_clock(json.loads(out2)), sort_keys=True, separators=(",", ":")).encode("utf-8")
    h1 = hashlib.sha256(s1).hexdigest()
    h2 = hashlib.sha256(s2).hexdigest()
    pooled_exact = True
    h_pooled: str | None = None
    if pooled_row is not None:
        sp = json.dumps(_strip_wall_clock(pooled_row), sort_keys=True, separators=(",", ":")).encode("utf-8")
        h_pooled = hashlib.sha256(sp).hexdigest()
        pooled_exact = bool(h_pooled == h1)

    report = {
        "study_id": STUDY_ID,
        "seed": int(seed),
        "timestamp_utc": _utc_now_iso(),
        "python_executable": sys.executable,
        "sha256_python": h1,
        "sha256_python_O": h2,
        "sha256_pooled": h_pooled,
        "identical": bool(h1 == h2),
        "pooled_vs_parity_exact": bool(pooled_exact),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def write_prereg_lock() -> dict[str, Any]:
    """Generate cryptographic `PREREG_LOCK.json` BEFORE any fresh seed is ever executed."""
    fresh_present = [rel for rel in FRESH_OUTPUT_FILES if (_PKG_DIR / rel).exists()]
    _require(len(fresh_present) == 0, f"Refusing to write lock while fresh files exist: {fresh_present}")

    for rel in LOCKED_CODE_AND_PROTOCOL_FILES:
        _require((_PKG_DIR / rel).is_file(), f"Missing required code/protocol file: {rel}")
    for rel in LOCKED_DEV_ARTIFACTS:
        _require((_PKG_DIR / rel).is_file(), f"Missing required dev artifact (run --mode dev first): {rel}")

    hp_doc = json.loads((_PKG_DIR / "artifacts" / "dev_selected_hyperparams.json").read_text(encoding="utf-8"))
    _require(list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS), "dev_seeds mismatch in dev_selected_hyperparams.json")
    recomp_sha = compute_selection_sha256(hp_doc["selected_canonical_payload"])
    _require(recomp_sha == str(hp_doc["selection_sha256"]), "selection_sha256 mismatch!")

    dev_parity = json.loads((_PKG_DIR / "artifacts" / "parity_dev.json").read_text(encoding="utf-8"))
    _require(bool(dev_parity.get("identical")) and bool(dev_parity.get("pooled_vs_parity_exact")), "dev parity failed!")

    ast_res = audit_pure_physics_ast(_PKG_DIR)
    _require(bool(ast_res["clean"]), f"AST purity audit failed before lock: {ast_res}")
    disj_res = audit_seed_disjointness(DEV_SEEDS, FRESH_SEEDS)
    _require(bool(disj_res["clean"]), f"Seed disjointness failed before lock: {disj_res}")

    locked_files: dict[str, dict[str, str]] = {}
    for rel in LOCKED_CODE_AND_PROTOCOL_FILES:
        locked_files[f"code/{rel}"] = _portable_entry(_PKG_DIR / rel)
    for rel in LOCKED_DEV_ARTIFACTS:
        locked_files[f"dev/{rel}"] = _portable_entry(_PKG_DIR / rel)

    lock_doc = {
        "study_id": STUDY_ID,
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "fresh_files_present_at_lock": fresh_present,
        "selection_sha256": str(hp_doc["selection_sha256"]),
        "d448_config": dataclasses.asdict(D448Config()),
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
    locked = lock_doc["locked_files"]
    mismatches: list[dict[str, Any]] = []
    n_ok = 0
    for label, entry in locked.items():
        fpath = _resolve_entry(entry)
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
        "n_verified": int(n_ok),
        "n_total": int(len(locked)),
        "mismatches": mismatches,
        "lock_sha256": file_sha256(lock_path),
    }


def _agg_arms(per_seed: list[dict[str, Any]], rung_key: str) -> dict[str, dict[str, float]]:
    sample = per_seed[0][rung_key]["arms"]
    out: dict[str, dict[str, float]] = {}
    for arm_name, metrics in sample.items():
        out[arm_name] = {
            mk: round(float(np.mean([r[rung_key]["arms"][arm_name][mk] for r in per_seed])), 6)
            for mk, mv in metrics.items()
            if isinstance(mv, (int, float)) and not isinstance(mv, bool)
        }
    return out


def _aggregate_and_judge(
    mode: str,
    seeds: list[int],
    per_seed: list[dict[str, Any]],
    hp_doc: dict[str, Any],
    ast_res: dict[str, Any],
    disj_res: dict[str, Any],
    prof_res: dict[str, Any],
    parity: dict[str, Any],
    lock_ver: dict[str, Any] | None,
    wilc_uc: dict[str, Any],
    alg_uc: dict[str, Any],
    elapsed_s: float,
) -> dict[str, Any]:
    is_fresh = mode == "fresh"
    n_s = len(per_seed)
    cfg = D448Config()

    # 1. Primary Holm-Bonferroni (m = 4, alpha = 0.05)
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

    # 2. Secondary Directional BH-FDR (m = 4, q = 0.05)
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

    # 3. Aggregates
    wad1_arms = _agg_arms(per_seed, "WAD_1_NonAbelianS3World")
    wad2_arms = _agg_arms(per_seed, "WAD_2_OscAgency1SpeakWait")
    wad3_arms = _agg_arms(per_seed, "WAD_3_OscAgency2ThreeWay")
    wad4_arms = _agg_arms(per_seed, "WAD_4_LangDetachmentAndLeakyControl")

    max_obs_norm_err = float(max(r["max_obs_norm_err"] for r in per_seed))
    max_lohe_norm_err = float(max(r["max_lohe_norm_err"] for r in per_seed))
    max_energy_any = float(max(r["WAD_3_OscAgency2ThreeWay"]["max_energy_used_any_arm"] for r in per_seed))
    max_slots_any = int(max(r["WAD_3_OscAgency2ThreeWay"]["max_archive_slots_any_arm"] for r in per_seed))
    max_core_diff = float(max(r["WAD_4_LangDetachmentAndLeakyControl"]["invariance"]["max_abs_core_diff"] for r in per_seed))
    max_act_diff = float(max(r["WAD_4_LangDetachmentAndLeakyControl"]["invariance"]["max_abs_action_diff"] for r in per_seed))
    max_viab_diff = float(max(r["WAD_4_LangDetachmentAndLeakyControl"]["invariance"]["max_abs_viab_diff"] for r in per_seed))

    min_distinct_utts = int(min(r["WAD_4_LangDetachmentAndLeakyControl"]["lang_diagnostics"]["n_distinct_utterances"] for r in per_seed))
    mean_distinct_utts = float(np.mean([r["WAD_4_LangDetachmentAndLeakyControl"]["lang_diagnostics"]["n_distinct_utterances"] for r in per_seed]))
    all_grammar_ok = bool(all(r["WAD_4_LangDetachmentAndLeakyControl"]["lang_diagnostics"]["all_grammar_ok"] for r in per_seed))
    all_poe_strict = bool(all(r["WAD_4_LangDetachmentAndLeakyControl"]["lang_diagnostics"]["all_poe_strict_veto"] for r in per_seed))
    max_ungr_prob = float(max(r["WAD_4_LangDetachmentAndLeakyControl"]["lang_diagnostics"]["max_ungrounded_prob"] for r in per_seed))

    mean_w1_mass = float(np.mean([r["WAD_1_NonAbelianS3World"]["mean_winner_mass"] for r in per_seed]))
    mean_w2_pmass = float(np.mean([r["WAD_2_OscAgency1SpeakWait"]["mean_percept_winner_mass"] for r in per_seed]))
    mean_w2_gmass = float(np.mean([r["WAD_2_OscAgency1SpeakWait"]["mean_gate_winner_mass"] for r in per_seed]))
    mean_w3_3mass = float(np.mean([r["WAD_3_OscAgency2ThreeWay"]["mean_osc3_winner_mass"] for r in per_seed]))
    min_osc_mass = min(mean_w1_mass, mean_w2_pmass, mean_w2_gmass, mean_w3_3mass)

    agg: dict[str, Any] = {
        "wad1_arms": wad1_arms,
        "wad2_arms": wad2_arms,
        "wad3_arms": wad3_arms,
        "wad4_arms": wad4_arms,
        "max_obs_norm_err": max_obs_norm_err,
        "max_lohe_norm_err": max_lohe_norm_err,
        "wad3_max_energy_used_any_arm": max_energy_any,
        "wad3_max_archive_slots_any_arm": max_slots_any,
        "wad4_max_abs_core_diff": max_core_diff,
        "wad4_max_abs_action_diff": max_act_diff,
        "wad4_max_abs_viab_diff": max_viab_diff,
        "wad4_min_distinct_utterances": min_distinct_utts,
        "wad4_mean_distinct_utterances": round(mean_distinct_utts, 2),
        "wad4_all_grammar_ok": all_grammar_ok,
        "wad4_all_poe_strict_veto": all_poe_strict,
        "wad4_max_ungrounded_prob": max_ungr_prob,
        "wad4_sample_utterances_seed0": per_seed[0]["WAD_4_LangDetachmentAndLeakyControl"]["lang_diagnostics"]["sample_utterances"],
        "oscillator_winner_mass": {
            "wad1_s3_6osc": round(mean_w1_mass, 6),
            "wad2_percept_8osc": round(mean_w2_pmass, 6),
            "wad2_gate_2osc": round(mean_w2_gmass, 6),
            "wad3_mode_3osc": round(mean_w3_3mass, 6),
        },
    }

    # 4. Strictly Falsifiable Empirical Gates (ZERO analytic / architectural tautologies!)
    emp_obs: dict[str, tuple[Any, bool]] = {
        "wad1_causal_world_intervention_and_nondegenerate_abelian": (
            f"div={wad1_arms['ActionPermuted_Null']['mean_obs_divergence']:.3f},ab={wad1_arms['AbelianNonId_Core']['viability']:.3f},live={wad1_arms['LiveMind_S3Core']['viability']:.3f}",
            wad1_arms["ActionPermuted_Null"]["mean_obs_divergence"] > 0.25
            and wad1_arms["AbelianNonId_Core"]["viability"] >= 0.30
            and wad1_arms["LiveMind_S3Core"]["viability"] >= 0.75,
        ),
        "wad2_nondegenerate_working_baselines_and_interior_wait": (
            f"spk={wad2_arms['AlwaysSpeak']['accuracy']:.3f},wt={wad2_arms['AlwaysWait']['accuracy']:.3f},wr={wad2_arms['LiveMind_OscAgency1']['wait_rate']:.3f}",
            wad2_arms["AlwaysSpeak"]["accuracy"] >= 0.65
            and wad2_arms["AlwaysWait"]["accuracy"] >= 0.85
            and 0.15 <= wad2_arms["LiveMind_OscAgency1"]["wait_rate"] <= 0.75,
        ),
        "wad3_threeway_all_modes_active_and_nondegenerate_periodic": (
            f"L={wad3_arms['LiveMind_OscAgency2']['n_learn']:.1f},R={wad3_arms['LiveMind_OscAgency2']['n_replay']:.1f},S={wad3_arms['LiveMind_OscAgency2']['n_skip']:.1f},per={wad3_arms['FixedPeriodicReplay_Budgeted']['viability']:.3f},live={wad3_arms['LiveMind_OscAgency2']['viability']:.3f}",
            wad3_arms["LiveMind_OscAgency2"]["n_learn"] >= 12.0
            and wad3_arms["LiveMind_OscAgency2"]["n_replay"] >= 3.0
            and wad3_arms["LiveMind_OscAgency2"]["n_skip"] >= 12.0
            and wad3_arms["FixedPeriodicReplay_Budgeted"]["viability"] >= 0.35
            and wad3_arms["LiveMind_OscAgency2"]["viability"] >= 0.80,
        ),
        "wad4_live_lang_expressive_utterance_diversity": (
            f"min={min_distinct_utts},mean={mean_distinct_utts:.1f}",
            min_distinct_utts >= 16,
        ),
        "wad4_leaky_core_works_attached_and_collapses_detached": (
            f"att={wad4_arms['LeakyCore_LangCoupled_Attached']['viability']:.3f},det={wad4_arms['LeakyCore_LangCoupled_Detached']['viability']:.3f}",
            wad4_arms["LeakyCore_LangCoupled_Attached"]["viability"] >= 0.70
            and 0.30 <= wad4_arms["LeakyCore_LangCoupled_Detached"]["viability"] <= 0.60,
        ),
        "wad_lohe_oscillator_physical_concentration": (
            f"min_mass={min_osc_mass:.4f} (w1={mean_w1_mass:.3f},w2p={mean_w2_pmass:.3f},w2g={mean_w2_gmass:.3f},w3={mean_w3_3mass:.3f})",
            min_osc_mass >= 0.80,
        ),
    }
    empirical_gates: dict[str, dict[str, Any]] = {}
    for gname, gcat, grule in EMPIRICAL_GATE_SPECS:
        obs, ok = emp_obs[gname]
        empirical_gates[gname] = {"category": gcat, "rule": grule, "observed": obs, "passed": bool(ok)}

    # 5. Strictly Separate Deterministic Unit, Algebraic, Architectural & Custody Checks
    recomp_sha = compute_selection_sha256(hp_doc["selected_canonical_payload"])
    hp_custody_ok = bool(
        recomp_sha == str(hp_doc["selection_sha256"])
        and list(hp_doc.get("dev_seeds", [])) == list(DEV_SEEDS)
        and (bool(lock_ver["verified"]) if (is_fresh and lock_ver is not None) else True)
    )
    rk4_c = alg_uc["rk4_check"]
    grp_c = alg_uc["group_check"]
    sig_c = alg_uc["core_sig_check"]

    unit_obs: dict[str, tuple[Any, bool]] = {
        "zero_bare_asserts_all_executed_files": (
            len(ast_res["bare_assert_files"]),
            len(ast_res["bare_assert_files"]) == 0,
        ),
        "zero_forbidden_linalg_sort_argmax_in_d448_body": (
            f"ast={len(ast_res['d448_body_forbidden_hits'])},txt_argmax={ast_res['d448_body_argmax_text_count']}",
            len(ast_res["d448_body_forbidden_hits"]) == 0 and int(ast_res["d448_body_argmax_text_count"]) == 0,
        ),
        "pure_physics_ast_clean_all_executed_files": (
            bool(ast_res["clean"]),
            bool(ast_res["clean"]),
        ),
        "live_sys_setprofile_zero_banned_on_full_seed": (
            f"full={prof_res['full_seed_profiled']},mod={len(prof_res['strict_banned_modules'])},pk={len(prof_res['pickle_calls'])},b={len(prof_res['body_banned_calls'])}",
            bool(prof_res["clean"]),
        ),
        "seed_disjointness_clean": (
            bool(disj_res["clean"]),
            bool(disj_res["clean"]),
        ),
        "py_vs_pyo_bit_exact": (
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
            bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
        ),
        "dp_wilcoxon_unit_check_verified": (
            bool(wilc_uc["verified"]),
            bool(wilc_uc["verified"]),
        ),
        "strict_equal_unit_norm_all_observations": (
            f"{max_obs_norm_err:.2e}",
            max_obs_norm_err < 1e-12,
        ),
        "rk4_lohe_sphere_conservation_and_analytic_parity": (
            f"e2={rk4_c['err_2osc']:.2e},e3={rk4_c['err_3osc']:.2e},run_norm={max_lohe_norm_err:.2e}",
            bool(rk4_c["passed"] and max_lohe_norm_err < 1e-8),
        ),
        "s3_nonabelian_vs_abelian_so12_group_axioms": (
            f"nc={grp_c['s3_noncomm_frob']:.2f},orth={grp_c['max_orth_err']:.1e},det={grp_c['max_det_err']:.1e},ab_c={grp_c['ab_max_comm_err']:.1e},nonid={grp_c['ab_min_nonid_dist']:.2f}",
            bool(grp_c["passed"]),
        ),
        "wad3_hard_energy_and_archive_budget_invariant": (
            f"E={max_energy_any:.2f}/{cfg.wad3_e_max:.2f},slots={max_slots_any}/{cfg.wad3_m_max}",
            max_energy_any <= cfg.wad3_e_max + 1e-9 and max_slots_any <= cfg.wad3_m_max,
        ),
        "wad4_attached_vs_detached_exact_zero_invariance": (
            f"core={max_core_diff:.1e},act={max_act_diff:.1e},viab={max_viab_diff:.1e},sig={sig_c['passed']}",
            max_core_diff == 0.0 and max_act_diff == 0.0 and max_viab_diff == 0.0 and bool(sig_c["passed"]),
        ),
        "wad4_lang_poe_grounding_and_4phase_grammar_check": (
            f"ungr={max_ungr_prob:.1e},gram={all_grammar_ok},poeZ<1={all_poe_strict}",
            max_ungr_prob == 0.0 and all_grammar_ok and all_poe_strict,
        ),
        "selection_sha256_recomputed_and_lock_custody": (
            recomp_sha[:12],
            hp_custody_ok,
        ),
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
        "study_id": STUDY_ID,
        "mode": mode,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(elapsed_s, 3),
        "n_seeds": n_s,
        "seeds": list(seeds),
        "d448_config": dataclasses.asdict(cfg),
        "dev_selected_hyperparams": hp_doc,
        "provenance": {
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "lock_verified": bool(lock_ver["verified"]) if lock_ver is not None else None,
            "n_locked_files_verified": int(lock_ver["n_verified"]) if lock_ver is not None else 0,
            "n_locked_files_total": int(lock_ver["n_total"]) if lock_ver is not None else 0,
            "lock_sha256": lock_ver["lock_sha256"] if lock_ver is not None else None,
            "py_pyo_parity_identical": bool(parity["identical"] and parity["pooled_vs_parity_exact"]),
            "parity_sha256": parity["sha256_python"],
        },
        "verdict": verdict,
        "primary_contrasts_holm": primary_out,
        "secondary_contrasts_bh_fdr": secondary_out,
        "aggregates": agg,
        "empirical_gates": empirical_gates,
        "unit_checks": unit_checks,
        "per_seed": per_seed,
    }


def render_report(results_doc: dict[str, Any], out_path: Path) -> None:
    """Render an honest, audit-ready markdown report (`REPORT.md` or `REPORT_DEV.md`)."""
    v = results_doc["verdict"]
    prov = results_doc["provenance"]
    hp = results_doc["dev_selected_hyperparams"]
    agg = results_doc["aggregates"]
    is_fresh = results_doc["mode"] == "fresh"
    tag = "SEALED FRESH CONFIRMATORY REPORT (n = 20)" if is_fresh else "DEV PILOT SCREENING REPORT (n = 5)"
    status_str = "PASS" if v["overall_pass"] else "FAIL"

    lines: list[str] = [
        f"# Stage S12 (`{STUDY_ID}`) — {tag} ({status_str})",
        "",
        f"- **Overall Verdict:** **`{status_str}`** — Primary {'Holm' if is_fresh else 'Dev Screen'} "
        f"`{v['primary_holm_passed'] if is_fresh else v['primary_dev_screen_passed']}/{v['primary_holm_total']}`, "
        f"Secondary Directional BH-FDR `{v['secondary_bh_confirmed'] if is_fresh else v['secondary_dev_screen_passed']}/{v['secondary_bh_total']}` "
        f"(reversals: `{v['secondary_bh_reversals']}`), Empirical Gates `{v['empirical_gates_passed']}/{v['empirical_gates_total']}`, "
        f"Unit & Architectural Checks `{v['unit_checks_passed']}/{v['unit_checks_total']}`.",
        "- **Wave 22 Lean 4 Realization:** `Foundation/Rung0_Substrate/UnifiedOrganIntegrationAndGroundingLaws.lean` "
        "— Theorem 4 `(b, c)` (`autonomous_freeroll_thought_threeway_agency_and_detached_world_viability`) "
        "plus Theorem 1 `(b, c)` PoE grounding & 4-phase clause grammar.",
        f"- **Timestamp (UTC):** `{results_doc['timestamp_utc']}` | **Seeds (`n = {results_doc['n_seeds']}`):** "
        f"`{results_doc['seeds'][0]}..{results_doc['seeds'][-1]}` | **Wall Time:** `{results_doc['wall_time_s']}s`",
        f"- **Python / NumPy:** `{prov['python_version']}` / `{prov['numpy_version']}`",
        f"- **Pre-Fresh Lock Verified:** `{prov['lock_verified']}` "
        f"(`{prov['n_locked_files_verified']}/{prov['n_locked_files_total']}`, `lock_sha256 = {prov['lock_sha256']}`)",
        f"- **Locked Dev Hyperparams `selection_sha256`:** `{hp['selection_sha256']}`",
        f"- **Bit-Exact `python3 == python3 -O` Parity:** `{prov['py_pyo_parity_identical']}` "
        f"(`sha256 = {prov['parity_sha256']}`)",
        "",
        "## 1. Four Primary Confirmatory Contrasts (Holm-Bonferroni `m = 4`, `alpha = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw Exact Wilcoxon `p` | Holm `p_adj` | Status |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for cname, row in results_doc["primary_contrasts_holm"].items():
        s = row["summary"]
        h = row["holm"]
        st = "**CONFIRMED**" if row["passed"] else "**FAIL**"
        lines.append(
            f"| `{row['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | "
            f"`[{s['student_t_ci95_low']:+.4f}, {s['student_t_ci95_high']:+.4f}]` | "
            f"`{s['wins']}/{s['ties']}/{s['losses']}` | `{s['exact_wilcoxon_p_exact']:.2e}` | "
            f"`{h['holm_adj_p']:.2e}` | {st} |"
        )

    lines.extend([
        "",
        "## 2. Four Pruned Non-Redundant Secondary Contrasts (Directional BH-FDR `m = 4`, `q = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff | 95% Student-t CI | W/T/L | Raw `p` | BH `q` | Status |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ])
    for cname, row in results_doc["secondary_contrasts_bh_fdr"].items():
        s = row["summary"]
        b = row["bh"]
        st = b["status"] if is_fresh else ("DEV_SCREEN_OK" if row["dev_screen_passed"] else "DEV_FAIL")
        lines.append(
            f"| `{row['rung']}` | `{cname}` | `{s['mean_diff']:+.6f}` | "
            f"`[{s['student_t_ci95_low']:+.4f}, {s['student_t_ci95_high']:+.4f}]` | "
            f"`{s['wins']}/{s['ties']}/{s['losses']}` | `{s['exact_wilcoxon_p_exact']:.2e}` | "
            f"`{b['bh_q']:.2e}` | `{st}` |"
        )

    w1 = agg["wad1_arms"]
    w2 = agg["wad2_arms"]
    w3 = agg["wad3_arms"]
    w4 = agg["wad4_arms"]
    lines.extend([
        "",
        "## 3. Per-Rung Physical Arm Breakdowns & Locked Dev Hyperparameters",
        "",
        "### `WAD-1` (`WORLD-1` & `WORLD-2` — Multi-Step Non-Abelian `S_3` Consequence World)",
        f"- **Locked Dev Parameters (`44801..44805`):** `abelian_z6_phi = {hp['wad1']['abelian_z6_phi']}` "
        f"(exhaustive best of 60 distinct `Z_6` group laws / 120 bijections), `open_loop_script = {hp['wad1']['open_loop_script']}`.",
        f"- **Action-Permuted Causal Observation Divergence (`Delta_obs`):** `{w1['ActionPermuted_Null']['mean_obs_divergence']:.4f}`.",
        "",
        "| Arm (`T = 6` ticks, `24` episodes/seed, `||o_t|| == 1.0`) | Viability | Post-t0 Commuting Acc | Post-t0 Non-Commuting Acc |",
        "|---|---:|---:|---:|",
        f"| `LiveMind_S3Core` (`SO(12)` left/right `S_3`) | **`{w1['LiveMind_S3Core']['viability']:.4f}`** | `{w1['LiveMind_S3Core']['comm_acc_post_t0']:.4f}` | `{w1['LiveMind_S3Core']['noncomm_acc_post_t0']:.4f}` |",
        f"| `OrderReversed_S3Core` (`SO(12)` swapped `L(d)`) | **`{w1['OrderReversed_S3Core']['viability']:.4f}`** | `{w1['OrderReversed_S3Core']['comm_acc_post_t0']:.4f}` | `{w1['OrderReversed_S3Core']['noncomm_acc_post_t0']:.4f}` |",
        f"| `AbelianNonId_Core` (commuting `Z_6 subset SO(12)`) | **`{w1['AbelianNonId_Core']['viability']:.4f}`** | `{w1['AbelianNonId_Core']['comm_acc_post_t0']:.4f}` | `{w1['AbelianNonId_Core']['noncomm_acc_post_t0']:.4f}` |",
        f"| `ActionPermuted_Null` | `{w1['ActionPermuted_Null']['viability']:.4f}` | `—` | `—` |",
        f"| `OpenLoop_DevBestScript` | `{w1['OpenLoop_DevBestScript']['viability']:.4f}` | `—` | `—` |",
        f"| `ObservationReplay_ClosedLoop` | `{w1['ObservationReplay_ClosedLoop']['viability']:.4f}` | `—` | `—` |",
        "",
        "### `WAD-2` (`AGENCY-1` — Pure-Oscillator Continuous-SNR Speak-vs-Wait, Curing `d440 B1/B2`)",
        f"- **Locked Dev Smooth Calibration Map (`s(a_0) = -0.5 log(1 - H(a_0) + 1e-4) -> p_hat`):** `p0=(slope={hp['wad2']['p0_slope']}, mid={hp['wad2']['p0_mid']})`, "
        f"`p_after=(slope={hp['wad2']['pa_slope']}, mid={hp['wad2']['pa_mid']})` (Brier-fitted on dev seeds only).",
        "",
        "| Arm (`48` trials/seed, `alpha ~ U(0.18, 0.90)`, `||x|| == 1.0`, identical 8-osc readout) | Net Utility | Accuracy | Wait Rate |",
        "|---|---:|---:|---:|",
        f"| `LiveMind_OscAgency1` (`twoOscAmpQuat` RK4) | **`{w2['LiveMind_OscAgency1']['utility']:+.4f}`** | `{w2['LiveMind_OscAgency1']['accuracy']:.4f}` | `{w2['LiveMind_OscAgency1']['wait_rate']:.4f}` |",
        f"| `AlwaysWait` | **`{w2['AlwaysWait']['utility']:+.4f}`** | `{w2['AlwaysWait']['accuracy']:.4f}` | `{w2['AlwaysWait']['wait_rate']:.4f}` |",
        f"| `AlwaysSpeak` | **`{w2['AlwaysSpeak']['utility']:+.4f}`** | `{w2['AlwaysSpeak']['accuracy']:.4f}` | `{w2['AlwaysSpeak']['wait_rate']:.4f}` |",
        f"| `RandomMatched_Gate` | `{w2['RandomMatched_Gate']['utility']:+.4f}` | `{w2['RandomMatched_Gate']['accuracy']:.4f}` | `{w2['RandomMatched_Gate']['wait_rate']:.4f}` |",
        f"| `ShuffledEvidence_OscGate` | `{w2['ShuffledEvidence_OscGate']['utility']:+.4f}` | `{w2['ShuffledEvidence_OscGate']['accuracy']:.4f}` | `{w2['ShuffledEvidence_OscGate']['wait_rate']:.4f}` |",
        f"| `FixedNorm_Gate` (`||x_0|| == 1.0` constant) | `{w2['FixedNorm_Gate']['utility']:+.4f}` | `{w2['FixedNorm_Gate']['accuracy']:.4f}` | `{w2['FixedNorm_Gate']['wait_rate']:.4f}` |",
        "",
        "### `WAD-3` (`AGENCY-2` — 3-Way `{Learn, Replay, Skip}` under Strict Budget `E_max = 24.0`, `M_max = 20`)",
        f"- **Locked Dev Parameters:** `drive_params = {hp['wad3']['drive_params']}`, "
        f"`FixedPeriodicReplay = (learn_stride={hp['wad3']['periodic_learn_stride']}, replay_stride={hp['wad3']['periodic_replay_stride']})`.",
        "",
        "| Arm (`T = 60` unlabeled ticks, 3 domains x 6 concepts, `||x|| == 1.0`) | Final Viab | Dom 0 | Dom 1 | Dom 2 | Energy | Slots | L / R / S |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for ak in (
        "LiveMind_OscAgency2",
        "NoReplay_LearnOrSkip_Ablation",
        "FixedPeriodicReplay_Budgeted",
        "AlwaysLearn_Budgeted",
        "RandomMatched_3Way",
        "AlwaysSkip_Budgeted",
    ):
        a = w3[ak]
        lines.append(
            f"| `{ak}` | **`{a['viability']:.4f}`** | `{a['domain0_acc']:.4f}` | `{a['domain1_acc']:.4f}` | "
            f"`{a['domain2_acc']:.4f}` | `{a['energy_used']:.2f}` | `{a['archive_slots']:.1f}` | "
            f"`{a['n_learn']:.1f}/{a['n_replay']:.1f}/{a['n_skip']:.1f}` |"
        )

    lines.extend([
        "",
        "### `WAD-4` (`AGENCY-3` + Global Invariant #6 — Live Executing `LangInterface` Detachment & `LeakyCore` Negative Control)",
        f"- **Architectural Detachment Diff (`LiveMind_Attached` vs `LiveMind_Detached`, across all `{results_doc['n_seeds']}` seeds):** "
        f"`max_abs_core_diff = {agg['wad4_max_abs_core_diff']:.6e}`, `max_abs_action_diff = {agg['wad4_max_abs_action_diff']:.6e}`, "
        f"`max_abs_viab_diff = {agg['wad4_max_abs_viab_diff']:.6e}` *(classified under `unit_checks` as an architectural invariant)*.",
        f"- **Live `ReadOnlyLangInterface` Diversity:** `min = {agg['wad4_min_distinct_utterances']}`, "
        f"`mean = {agg['wad4_mean_distinct_utterances']}` distinct grounded grammatical utterances/seed "
        f"(PoE ungrounded mass = `{agg['wad4_max_ungrounded_prob']:.1e}`, 4-phase grammar = `{agg['wad4_all_grammar_ok']}`).",
        "",
        "| Arm (`T = 6` ticks, `24` episodes/seed) | Closed-Loop Viability |",
        "|---|---:|",
        f"| `LiveMind_Attached` (live PoE + 4-phase `ReadOnlyLangInterface`) | **`{w4['LiveMind_Attached']['viability']:.4f}`** |",
        f"| `LiveMind_Detached` (`lang = None`) | **`{w4['LiveMind_Detached']['viability']:.4f}`** |",
        f"| `LeakyCore_LangCoupled_Attached` (`ACTUATOR-ROUTE-V1` violator, attached) | **`{w4['LeakyCore_LangCoupled_Attached']['viability']:.4f}`** |",
        f"| `LeakyCore_LangCoupled_Detached` (`ACTUATOR-ROUTE-V1` violator, `lang = None`) | **`{w4['LeakyCore_LangCoupled_Detached']['viability']:.4f}`** |",
        f"| `OpenLoop_Detached` | `{w4['OpenLoop_Detached']['viability']:.4f}` |",
        f"| `ObsReplay_Detached` | `{w4['ObsReplay_Detached']['viability']:.4f}` |",
        "",
        "**Sample Live Emitted Utterances (Seed 0):**",
    ])
    for utt in agg["wad4_sample_utterances_seed0"][:6]:
        lines.append(f"- `{utt}`")

    lines.extend([
        "",
        "## 4. Strictly Falsifiable Empirical Gates (Zero Analytic / Architectural Tautologies)",
        "",
        "| Empirical Gate | Category | Rule | Observed | Status |",
        "|---|---|---|---|---|",
    ])
    for gname, g in results_doc["empirical_gates"].items():
        lines.append(
            f"| `{gname}` | `{g['category']}` | `{g['rule']}` | `{g['observed']}` | {'PASS' if g['passed'] else 'FAIL'} |"
        )

    lines.extend([
        "",
        "## 5. Deterministic Unit, Algebraic, Architectural & Custody Checks (Strictly Separate)",
        "",
        "| Unit Check | Category | Rule | Observed | Status |",
        "|---|---|---|---|---|",
    ])
    for uname, u in results_doc["unit_checks"].items():
        lines.append(
            f"| `{uname}` | `{u['category']}` | `{u['rule']}` | `{u['observed']}` | {'PASS' if u['passed'] else 'FAIL'} |"
        )

    lines.extend([
        "",
        "## 6. Honest Scope & Caveats",
        "- **`WAD-1` / `WAD-4` Finite Group Scope:** The closed-loop consequence world uses the order-6 non-Abelian symmetric group `S_3` with partial 2-to-1 coset observations (`g(0) in {0,1,2}`) and exact unit-norm noisy embeddings on `S^{15}`. Continuous Lie-group world transitions (`SO(3)` / `SE(3)`) are outside Stage S12 scope.",
        "- **`WAD-2` Oscillator Realization Scope:** The `twoOscAmpQuat` `loheRHS` ODE dynamically realizes the expected-utility Speak/Wait phase boundary of Wave 22 Thm 4 `(b1)` from the smooth log-Herfindahl concentration `s(a_0) = -0.5 log(1 - H(a_0) + 1e-4)` of the settled 8-oscillator perception state via a dev-fitted monotone calibration curve; no claim is made that `twoOscAmpQuat` beats an oracle Bayes threshold with identical calibration.",
        "- **`WAD-3` Local Coherence Scope:** Incoherent distractors are distinguished from novel concepts via a strictly local 2-sample burst coherence `<x_t^(1), x_t^(2)>` (exact unit norm, zero oracle tags). Single-sample outlier rejection without temporal correlation is outside scope.",
        "- **`WAD-4` Invariance Classification:** Exact `0.000000e+00` `LiveMind_Attached == LiveMind_Detached` equality is an architectural consequence of `CoreSys` taking zero `LangState`/`Utterance` inputs (`ACTUATOR-ROUTE-V1`) and is explicitly classified under `unit_checks` rather than `empirical_gates`.",
    ])

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Stage S12 (d448) WORLD + AGENCY + Language Detachment Study.")
    parser.add_argument("--mode", choices=("dev", "lock", "fresh", "parity", "verify"), default=None)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--seed", type=int, default=44811, help="Seed for standalone --mode parity.")
    parser.add_argument("--verify-lock", action="store_true")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 4, f"workers must be in [1, 4], got {args.workers}")

    if args.verify_lock or args.mode == "verify":
        lv = verify_prereg_lock()
        print(json.dumps(lv, indent=2))
        return 0 if lv["verified"] else 1

    if args.mode == "lock":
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

    art_dir = _PKG_DIR / "artifacts"
    hp_path = art_dir / "dev_selected_hyperparams.json"

    if args.mode == "parity":
        _require(hp_path.is_file(), f"Missing dev_selected_hyperparams.json at {hp_path}")
        out_p = _PKG_DIR / "parity_receipt.json" if int(args.seed) in FRESH_SEEDS else art_dir / "parity_dev.json"
        rep = verify_py_pyo_parity(int(args.seed), hp_path, pooled_row=None, out_path=out_p)
        print(json.dumps(rep, indent=2))
        return 0 if rep["identical"] else 1

    _require(args.mode in ("dev", "fresh"), "Specify --mode dev|lock|fresh|parity|verify or --verify-lock")

    t0 = time.perf_counter()
    art_dir.mkdir(parents=True, exist_ok=True)
    wilc_uc = dp_wilcoxon_unit_check()
    ast_res = audit_pure_physics_ast(_PKG_DIR)
    disj_res = audit_seed_disjointness(DEV_SEEDS, FRESH_SEEDS)

    lock_ver: dict[str, Any] | None = None
    if args.mode == "dev":
        hp_doc = run_dev_hyperparam_selection(DEV_SEEDS, D448Config())
        hp_path.write_text(json.dumps(hp_doc, indent=2) + "\n", encoding="utf-8")
        seeds = list(DEV_SEEDS)
    else:
        lock_ver = verify_prereg_lock()
        _require(bool(lock_ver["verified"]), f"PREREG_LOCK verification failed before fresh run: {lock_ver}")
        _require(hp_path.is_file(), f"Missing locked dev_selected_hyperparams.json at {hp_path}")
        hp_doc = json.loads(hp_path.read_text(encoding="utf-8"))
        seeds = list(FRESH_SEEDS)

    alg_uc = verify_rk4_lohe_and_group_unit_checks(tuple(int(x) for x in hp_doc["wad1"]["abelian_z6_phi"]))
    jobs = [(sd, hp_doc) for sd in seeds]
    if int(args.workers) == 1:
        per_seed = [_worker_eval(j) for j in jobs]
    else:
        with ProcessPoolExecutor(max_workers=int(args.workers)) as pool:
            per_seed = list(pool.map(_worker_eval, jobs))

    parity_out = art_dir / "parity_dev.json" if args.mode == "dev" else _PKG_DIR / "parity_receipt.json"
    parity = verify_py_pyo_parity(seeds[0], hp_path, pooled_row=per_seed[0], out_path=parity_out)
    prof_res = audit_live_sys_setprofile(hp_path, seeds[0])

    results_doc = _aggregate_and_judge(
        args.mode,
        seeds,
        per_seed,
        hp_doc,
        ast_res,
        disj_res,
        prof_res,
        parity,
        lock_ver,
        wilc_uc,
        alg_uc,
        time.perf_counter() - t0,
    )

    if args.mode == "dev":
        (art_dir / "results_dev.json").write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        render_report(results_doc, art_dir / "REPORT_DEV.md")
    else:
        (_PKG_DIR / "results_fresh.json").write_text(json.dumps(results_doc, indent=2) + "\n", encoding="utf-8")
        render_report(results_doc, _PKG_DIR / "REPORT.md")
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
