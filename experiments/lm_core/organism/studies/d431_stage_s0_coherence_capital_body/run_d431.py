"""
Stage S0 (`d431_stage_s0_coherence_capital_body`) Runner, Pre-Fresh Cryptographic Locker,
Permanent `Probes A-E` Baseline Ledger Exporter, and Determinism Auditor (`run_d431.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy — ZERO `scipy`, ZERO `pickle`,
ZERO bare `assert`s, single-threaded BLAS/OpenMP, max `<= 4` worker processes!).

Modes:
  1. `--dev`: Run dev seeds `43101..43104` -> `artifacts/results_dev.json`,
     `artifacts/seed_disjointness.json`, and `artifacts/py_pyo_parity_dev.json` (on dev seed `43101`).
     Strictly NEVER parses `wikitext-test.arrow` (`test_parsed_at_load = false`)!
  2. `--write-lock`: Cryptographically lock ALL 7 `d431` `.py` files + ALL 4 read-only external `.py`
     modules + ALL 9 frozen external dataset files + ALL 3 dev artifacts into `PREREG_LOCK.json`
     strictly BEFORE any fresh seed runs (`fresh_files_present_at_lock == []`, `test_parsed_at_load = false`).
  3. Default (confirmatory): Verify 100% of `PREREG_LOCK.json` SHA-256 digests (`23/23`),
     seed disjointness, zero bare `ast.Assert`s, zero `argmax` in `d431_body.py`, expanded AST +
     full-suite live `sys.modules` purity (`0` `scipy`/ML/autograd/opt), CPU cap (`<= 4` workers),
     execute all `20` fresh disjoint seeds (`43111..43130`), verify `0.00%` cross-seed OOV &
     concept-pair overlap, verify bit-exact `python3 == python3 -O` parity on fresh seed `43111`,
     evaluate exact `2^20` DP Wilcoxon inside Holm (`m = 6`) and Directional BH-FDR (`q = 0.05`),
     and export `results_d431.json`, `audit_extract.json`, `stage_s0_baseline_ledger.json`, and `REPORT.md`.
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
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402

from check_seed_disjointness import run_disjointness_audit  # noqa: E402
from d431_body import BodyConfig, verify_all_stage_s0_body_invariants  # noqa: E402
from d431_data import (  # noqa: E402
    EXTERNAL_READONLY_MODULES,
    FROZEN_DATASET_FILES,
    _require,
    file_sha256,
    load_wikitext2_fullvocab_dataset,
    verify_all_frozen_dataset_digests,
)
from d431_probes import (  # noqa: E402
    D431Config,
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
    "d431_data.py",
    "d431_body.py",
    "d431_probes.py",
    "check_seed_disjointness.py",
    "run_d431.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d431.json",
    "audit_extract.json",
    "stage_s0_baseline_ledger.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "runtime_metrics",
    "elapsed_s",
    "ear_atlas_build_s",
    "oscillator_sym_median_insert_ms",
    "oscillator_sym_p99_insert_ms",
    "context_harvest_ms",
    "s04_oscillator_median_insert_ms",
    "timestamp",
    "timestamp_utc",
    "wall_time_s",
    "created_at",
})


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
    return evaluate_single_seed(int(seed), D431Config(), run_unit_checks=bool(run_uc))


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
    """
    Cryptographically lock ALL 7 `d431` scripts + ALL 4 read-only external `.py` modules +
    ALL 9 frozen dataset files + ALL 3 dev artifacts into `PREREG_LOCK.json` strictly BEFORE fresh run!
    """
    fresh_present = _scan_existing_fresh_files()
    _require(len(fresh_present) == 0, f"Refusing to lock: fresh files already exist: {fresh_present}")
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), f"PREREG_LOCK.json already exists at {lock_path}")

    dp_chk = dp_wilcoxon_unit_check()
    body_chk = verify_all_stage_s0_body_invariants()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & purity audit failed before locking: {disjoint}")

    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

    frozen_dataset_hashes = verify_all_frozen_dataset_digests()
    wt_prov = load_wikitext2_fullvocab_dataset(min_count=D431Config().wt2_min_count, include_test=False)["provenance"]
    _require(wt_prov["test_parsed_at_load"] is False, "WT2 test was parsed at lock!")

    code_hashes: dict[str, str] = {}
    for rel in LOCKED_CODE_FILES:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required d431 file for PREREG_LOCK: {rel}")
        code_hashes[rel] = file_sha256(p)

    ext_code_hashes: dict[str, dict[str, str]] = {}
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        _require(ext_path.is_file(), f"Missing read-only external module for PREREG_LOCK: {ext_path}")
        ext_code_hashes[label] = _portable_path_entry(ext_path)

    dataset_lock_entries: dict[str, dict[str, str]] = {}
    for label, ds_path in sorted(FROZEN_DATASET_FILES.items()):
        dataset_lock_entries[label] = {"path": str(ds_path), "sha256": frozen_dataset_hashes[label]}

    dev_hashes: dict[str, str] = {}
    for rel in LOCKED_DEV_ARTIFACTS:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required dev artifact for PREREG_LOCK: {rel}")
        dev_hashes[rel] = file_sha256(p)

    lock_obj: dict[str, Any] = {
        "study_id": "d431_stage_s0_coherence_capital_body",
        "schema_version": "d431_stage_s0_prereg_v1",
        "locked_at_utc": _utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "fresh_files_present_at_lock": fresh_present,
        "test_parsed_at_load": False,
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
            "d431_cfg": dataclasses.asdict(D431Config()),
            "body_cfg_default": dataclasses.asdict(BodyConfig()),
        },
        "primary_family_holm_m6": {
            "alpha": 0.05,
            "all_6_rungs_test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_to_holm_m6",
            "contrasts": [
                {"name": c[0], "rung": c[1], "direction": c[2], "p_method": c[3]}
                for c in PRIMARY_CONTRASTS
            ],
        },
        "secondary_family_directional_bh_m12": {
            "q": 0.05,
            "directional_rule": "confirmed_directional := (bh_q <= 0.05) AND direction_matched; wrong-direction significant hits flagged separately as SIGNIFICANT_REVERSAL",
            "contrasts": [
                {"name": c[0], "rung": c[1], "direction": c[2]}
                for c in SECONDARY_CONTRASTS
            ],
        },
        "implementation_sanity_gates": {
            "classification_note": "Deterministic algebraic, physical-law, and hygiene checks (NOT empirical hypothesis validation!)",
            "zero_bare_asserts_all_executed_files": 0,
            "zero_argmax_in_d431_body": 0,
            "pure_physics_ast_clean_all_executed_files": True,
            "live_zero_scipy_ml_autograd_pickle": True,
            "py_vs_pyo_bit_exact": True,
            "full_vocab_size_ge": 33000,
            "atlas_coherence_capital_monotone": True,
            "body_cc_monotone_violations_exact_zero": 0,
            "r3_byte_kill_restart_max_diff_exact_zero": 0.0,
            "s01_cross_seed_concept_overlap_exact_zero": 0.0,
            "s04_cross_seed_oov_overlap_exact_zero": 0.0,
            "s04_anchor_drift_exact_zero": 0.0,
            "s04_w_inv_sqrt_identity_err_lt": 1e-11,
            "s06_max_prob_norm_err_every_batch_lt": 1e-9,
            "s06_r_flat_orth_err_lt": 1e-12,
            "probec_abelian_max_commutator_lt": 1e-12,
        },
        "locked_code_sha256": code_hashes,
        "locked_external_code_sha256": ext_code_hashes,
        "locked_frozen_datasets_sha256": dataset_lock_entries,
        "locked_dev_artifacts_sha256": dev_hashes,
    }
    lock_path.write_text(json.dumps(lock_obj, indent=2) + "\n", encoding="utf-8")
    return lock_obj


def verify_prereg_lock() -> dict[str, Any]:
    """Re-verify 100% of locked d431 files, external read-only modules, frozen datasets, and dev artifacts."""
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
        "n_d431_code_files": len(lock.get("locked_code_sha256", {})),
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
    script = str(_PKG_DIR / "run_d431.py")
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
    """Aggregate confirmatory summaries AND build the permanent `Probes A-E` Stage S0 baseline ledger."""
    # --- S0-1 ---
    s01_all_pairs = [tuple(p) for r in per_seed for p in r["S0_1"]["pair_word_ids"]]
    s01_unique_pairs = len(set(s01_all_pairs))
    s01_overlap_pct = round(100.0 * float(len(s01_all_pairs) - s01_unique_pairs) / float(max(len(s01_all_pairs), 1)), 6)
    s01_arms_agg: dict[str, Any] = {}
    for arm in per_seed[0]["S0_1"]["arms"].keys():
        s01_arms_agg[arm] = {
            "top1_mean": round(float(np.mean([r["S0_1"]["arms"][arm]["top1"] for r in per_seed])), 6),
            "top1_sd": round(float(np.std([r["S0_1"]["arms"][arm]["top1"] for r in per_seed], ddof=1)), 6) if len(per_seed) > 1 else 0.0,
            "mrr_mean": round(float(np.mean([r["S0_1"]["arms"][arm]["mrr"] for r in per_seed])), 6),
            "mean_cos_mean": round(float(np.mean([r["S0_1"]["arms"][arm]["mean_cos"] for r in per_seed])), 6),
        }
    s01_summary = {
        "n_pairs_per_seed": int(per_seed[0]["S0_1"]["n_concept_pairs"]),
        "total_pair_draws": int(len(s01_all_pairs)),
        "unique_pairs": int(s01_unique_pairs),
        "cross_seed_pair_overlap_pct": float(s01_overlap_pct),
        "mean_pct_single_lit_races": round(float(np.mean([r["S0_1"]["body_audit_phys"]["pct_single_lit_races"] for r in per_seed])), 6),
        "mean_pct_multi_lit_races": round(float(np.mean([r["S0_1"]["body_audit_phys"]["pct_multi_lit_races"] for r in per_seed])), 6),
        "mean_pct_zero_lit_races": round(float(np.mean([r["S0_1"]["body_audit_phys"]["pct_zero_lit_races"] for r in per_seed])), 6),
        "mean_signed_gap_phys_minus_oracle_top1": round(float(np.mean([r["S0_1"]["signed_gap_phys_minus_oracle_top1"] for r in per_seed])), 6),
        "mean_abs_gap_vs_oracle_top1": round(float(np.mean([r["S0_1"]["abs_gap_vs_oracle_top1"] for r in per_seed])), 6),
        "arms": s01_arms_agg,
    }

    # --- S0-2 ---
    s02_arms_agg: dict[str, Any] = {}
    for arm in per_seed[0]["S0_2"]["arms"].keys():
        s02_arms_agg[arm] = {
            "joint_ab_top1_mean": round(float(np.mean([r["S0_2"]["arms"][arm]["joint_ab"]["top1"] for r in per_seed])), 6),
            "set_a_retention_top1_mean": round(float(np.mean([r["S0_2"]["arms"][arm]["set_a_retention"]["top1"] for r in per_seed])), 6),
            "set_b_acquisition_top1_mean": round(float(np.mean([r["S0_2"]["arms"][arm]["set_b_acquisition"]["top1"] for r in per_seed])), 6),
            "joint_ab_cos_mean": round(float(np.mean([r["S0_2"]["arms"][arm]["joint_ab"]["mean_cos"] for r in per_seed])), 6),
        }
    s02_summary = {
        "pre_kill_set_a_top1_mean": round(float(np.mean([r["S0_2"]["pre_kill_set_a"]["top1"] for r in per_seed])), 6),
        "post_kill_set_a_top1_mean": round(float(np.mean([r["S0_2"]["post_kill_set_a"]["top1"] for r in per_seed])), 6),
        "r3_max_abs_diff_all_seeds": float(max(r["S0_2"]["r3_persistence"]["max_abs_diff"] for r in per_seed)),
        "r3_max_recall_drift_all_seeds": float(max(r["S0_2"]["r3_persistence"]["post_restart_recall_drift"] for r in per_seed)),
        "arms": s02_arms_agg,
    }

    # --- S0-3 ---
    s03_arms_agg: dict[str, Any] = {}
    for arm in per_seed[0]["S0_3"]["arms"].keys():
        s03_arms_agg[arm] = {
            "all_top1_mean": round(float(np.mean([r["S0_3"]["arms"][arm]["all"]["top1"] for r in per_seed])), 6),
            "hub_top1_mean": round(float(np.mean([r["S0_3"]["arms"][arm]["hub_subset"]["top1"] for r in per_seed])), 6),
            "rare_top1_mean": round(float(np.mean([r["S0_3"]["arms"][arm]["rare_subset"]["top1"] for r in per_seed])), 6),
            "all_cos_mean": round(float(np.mean([r["S0_3"]["arms"][arm]["all"]["mean_cos"] for r in per_seed])), 6),
            "bank_pr_mean": round(float(np.mean([r["S0_3"]["arms"][arm]["bank_cc"]["pr"] for r in per_seed])), 4),
            "bank_capital_mean": round(float(np.mean([r["S0_3"]["arms"][arm]["bank_cc"]["capital"] for r in per_seed])), 4),
            "bank_I_phi_mean": round(float(np.mean([r["S0_3"]["arms"][arm]["bank_cc"]["I_phi"] for r in per_seed])), 4),
            "n_in_use_mean": round(float(np.mean([r["S0_3"]["arms"][arm]["audit"]["n_in_use"] for r in per_seed])), 2),
        }
    s03_summary = {
        "n_hub_concepts": int(per_seed[0]["S0_3"]["n_hub_concepts"]),
        "n_rare_concepts": int(per_seed[0]["S0_3"]["n_rare_concepts"]),
        "stream_length": int(per_seed[0]["S0_3"]["stream_length"]),
        "arms": s03_arms_agg,
    }

    # --- S0-4 (`Probe A`) ---
    s04_all_oovs = [w for r in per_seed for w in r["S0_4_ProbeA"]["chosen_words"]]
    s04_unique_oovs = len(set(s04_all_oovs))
    s04_oov_overlap_pct = round(100.0 * float(len(s04_all_oovs) - s04_unique_oovs) / float(max(len(s04_all_oovs), 1)), 6)
    s04_arms_agg: dict[str, Any] = {}
    for arm in per_seed[0]["S0_4_ProbeA"]["arms"].keys():
        s04_arms_agg[arm] = {
            "full38494_mrr_mean": round(float(np.mean([r["S0_4_ProbeA"]["arms"][arm]["full38494"]["mrr"] for r in per_seed])), 6),
            "full38494_top1_mean": round(float(np.mean([r["S0_4_ProbeA"]["arms"][arm]["full38494"]["top1"] for r in per_seed])), 6),
            "full38494_top5_mean": round(float(np.mean([r["S0_4_ProbeA"]["arms"][arm]["full38494"]["top5"] for r in per_seed])), 6),
            "full38494_top10_mean": round(float(np.mean([r["S0_4_ProbeA"]["arms"][arm]["full38494"]["top10"] for r in per_seed])), 6),
            "full38494_median_rank_mean": round(float(np.mean([r["S0_4_ProbeA"]["arms"][arm]["full38494"]["median_rank"] for r in per_seed])), 1),
            "oov64_mrr_mean": round(float(np.mean([r["S0_4_ProbeA"]["arms"][arm]["oov64"]["mrr"] for r in per_seed])), 6),
            "oov64_top1_mean": round(float(np.mean([r["S0_4_ProbeA"]["arms"][arm]["oov64"]["top1"] for r in per_seed])), 6),
        }
    s04_summary = {
        "vocab_size_frozen": int(per_seed[0]["S0_4_ProbeA"]["vocab_size_frozen"]),
        "full_retrieval_pool_size": int(per_seed[0]["S0_4_ProbeA"]["full_retrieval_pool_size"]),
        "n_eligible_oov_words": int(per_seed[0]["S0_4_ProbeA"]["n_eligible_oov_words"]),
        "total_oov_draws": int(len(s04_all_oovs)),
        "unique_oovs": int(s04_unique_oovs),
        "cross_seed_oov_overlap_pct": float(s04_oov_overlap_pct),
        "total_eval_queries": int(sum(r["S0_4_ProbeA"]["n_eval_queries"] for r in per_seed)),
        "mean_unique_registers_sym": round(float(np.mean([r["S0_4_ProbeA"]["n_unique_registers_sym"] for r in per_seed])), 2),
        "mean_unique_registers_unw": round(float(np.mean([r["S0_4_ProbeA"]["n_unique_registers_unw"] for r in per_seed])), 2),
        "live_c0_oov64_top1_mean": round(float(np.mean([r["S0_4_ProbeA"]["live_c0_oov64_top1"] for r in per_seed])), 6),
        "oscillator_median_insert_ms_median": round(float(np.median([r["S0_4_ProbeA"]["runtime_metrics"]["oscillator_sym_median_insert_ms"] for r in per_seed])), 4),
        "anchor_drift_max": float(max(r["S0_4_ProbeA"]["invariants"]["anchor_drift_exact"] for r in per_seed)),
        "r3_oov_kill_restart_max_diff": float(max(r["S0_4_ProbeA"]["invariants"]["r3_oov_kill_restart_diff"] for r in per_seed)),
        "arms": s04_arms_agg,
    }

    # --- S0-5 (`Probe E`) ---
    s05_arms_agg: dict[str, Any] = {}
    for arm in per_seed[0]["S0_5_ProbeE"]["arms"].keys():
        s05_arms_agg[arm] = {
            "top1_mean": round(float(np.mean([r["S0_5_ProbeE"]["arms"][arm]["top1"] for r in per_seed])), 6),
            "mrr_mean": round(float(np.mean([r["S0_5_ProbeE"]["arms"][arm]["mrr"] for r in per_seed])), 6),
            "mean_cos_mean": round(float(np.mean([r["S0_5_ProbeE"]["arms"][arm]["mean_cos"] for r in per_seed])), 6),
        }
    s05_summary = {
        "n_clusters": int(per_seed[0]["S0_5_ProbeE"]["n_clusters"]),
        "n_total_concepts": int(per_seed[0]["S0_5_ProbeE"]["n_total_concepts"]),
        "r3_detached_max_diff": float(max(r["S0_5_ProbeE"]["r3_detached_max_abs_diff"] for r in per_seed)),
        "mean_pct_single_lit_races": round(float(np.mean([r["S0_5_ProbeE"]["body_audit_detached"]["pct_single_lit_races"] for r in per_seed])), 6),
        "arms": s05_arms_agg,
    }

    # --- S0-6 (`Probe D`) ---
    s06_arms_agg: dict[str, Any] = {}
    strata_keys = list(per_seed[0]["S0_6_ProbeD"]["arms"]["mkn3"].keys())
    for arm in per_seed[0]["S0_6_ProbeD"]["arms"].keys():
        s06_arms_agg[arm] = {}
        for st_nm in strata_keys:
            ns = np.array([float(r["S0_6_ProbeD"]["arms"][arm][st_nm]["n"]) for r in per_seed], dtype=np.float64)
            tot_n = max(float(np.sum(ns)), 1.0)
            tw_nll = float(np.sum([ns[i] * float(per_seed[i]["S0_6_ProbeD"]["arms"][arm][st_nm]["nll"]) for i in range(len(per_seed))]) / tot_n)
            tw_t1 = float(np.sum([ns[i] * float(per_seed[i]["S0_6_ProbeD"]["arms"][arm][st_nm]["top1"]) for i in range(len(per_seed))]) / tot_n)
            tw_t5 = float(np.sum([ns[i] * float(per_seed[i]["S0_6_ProbeD"]["arms"][arm][st_nm]["top5"]) for i in range(len(per_seed))]) / tot_n)
            tw_mrr = float(np.sum([ns[i] * float(per_seed[i]["S0_6_ProbeD"]["arms"][arm][st_nm]["mrr"]) for i in range(len(per_seed))]) / tot_n)
            s06_arms_agg[arm][st_nm] = {
                "total_positions": int(round(tot_n)),
                "tw_nll": round(tw_nll, 6),
                "tw_ppl": round(math.exp(tw_nll), 3),
                "chunk_mean_nll": round(float(np.mean([r["S0_6_ProbeD"]["arms"][arm][st_nm]["nll"] for r in per_seed])), 6),
                "tw_top1": round(tw_t1, 6),
                "tw_top5": round(tw_t5, 6),
                "tw_mrr": round(tw_mrr, 6),
            }
    s06_summary = {
        "n_chunks": int(len(per_seed)),
        "total_eval_positions": int(sum(r["S0_6_ProbeD"]["n_eval_positions"] for r in per_seed)),
        "max_prob_norm_err": float(max(r["S0_6_ProbeD"]["invariants"]["max_prob_norm_err"] for r in per_seed)),
        "mean_episode_hit_rate": round(float(np.mean([r["S0_6_ProbeD"]["live_oscillator_episode_stats"]["episode_hit_rate"] for r in per_seed])), 6),
        "total_episode_writes": int(sum(r["S0_6_ProbeD"]["live_oscillator_episode_stats"]["n_episode_writes"] for r in per_seed)),
        "arms": s06_arms_agg,
    }

    # --- Probe B Baseline Ledger (Non-Claim) ---
    probeb_agg: dict[str, Any] = {}
    for lag_k in per_seed[0]["ProbeB_Ledger"]["per_lag"].keys():
        probeb_agg[lag_k] = {
            "lag": int(per_seed[0]["ProbeB_Ledger"]["per_lag"][lag_k]["lag"]),
            "total_trials": int(sum(r["ProbeB_Ledger"]["per_lag"][lag_k]["n_trials"] for r in per_seed)),
        }
        for arm in ("s0_bare_body", "val_tuned_decaying_ema", "symbolic_2scale_cache"):
            probeb_agg[lag_k][arm] = {
                "top1_mean": round(float(np.mean([r["ProbeB_Ledger"]["per_lag"][lag_k][arm]["top1"] for r in per_seed])), 6),
                "mrr_mean": round(float(np.mean([r["ProbeB_Ledger"]["per_lag"][lag_k][arm]["mrr"] for r in per_seed])), 6),
            }

    # --- Probe C Baseline Ledger (Non-Claim) ---
    probec_agg: dict[str, Any] = {}
    for dep_k in per_seed[0]["ProbeC_Ledger"]["per_depth"].keys():
        probec_agg[dep_k] = {
            "depth": int(per_seed[0]["ProbeC_Ledger"]["per_depth"][dep_k]["depth"]),
            "total_minimal_pairs": int(sum(r["ProbeC_Ledger"]["per_depth"][dep_k]["n_minimal_pairs"] for r in per_seed)),
        }
        for arm in ("s0_bare_body", "commuting_abelian"):
            probec_agg[dep_k][arm] = {
                "minimal_pair_joint_acc_mean": round(float(np.mean([r["ProbeC_Ledger"]["per_depth"][dep_k][arm]["minimal_pair_joint_acc"] for r in per_seed])), 6),
                "single_query_role_acc_mean": round(float(np.mean([r["ProbeC_Ledger"]["per_depth"][dep_k][arm]["single_query_role_acc"] for r in per_seed])), 6),
            }

    rung_summaries = {
        "S0_1": s01_summary,
        "S0_2": s02_summary,
        "S0_3": s03_summary,
        "S0_4_ProbeA": s04_summary,
        "S0_5_ProbeE": s05_summary,
        "S0_6_ProbeD": s06_summary,
        "ProbeB_Ledger": {"classification": "NON_CLAIM_LOCKED_BASELINE_LEDGER_FOR_S1_S3", "per_lag": probeb_agg},
        "ProbeC_Ledger": {
            "classification": "NON_CLAIM_LOCKED_BASELINE_LEDGER_FOR_S2_S4",
            "zero_oracle_index_splits": True,
            "abelian_max_commutator_max": float(max(r["ProbeC_Ledger"]["abelian_max_commutator_fro"] for r in per_seed)),
            "per_depth": probec_agg,
        },
    }

    permanent_ledger = {
        "schema_version": "unified_living_mind_5probe_ledger_v1",
        "stage": "S0_coherence_capital_body",
        "study_id": "d431_stage_s0_coherence_capital_body",
        "generated_at_utc": _utc_now_iso(),
        "n_seeds": int(len(per_seed)),
        "seeds": [int(r["seed"]) for r in per_seed],
        "Probe_A_Online_OOV_Full38494": s04_summary,
        "Probe_B_LongRange_Fact_Recall": rung_summaries["ProbeB_Ledger"],
        "Probe_C_ZeroOracle_Nested_RoleSwap": rung_summaries["ProbeC_Ledger"],
        "Probe_D_FullVocab38430_LinearMix_LM": s06_summary,
        "Probe_E_Detached_NonLanguage_Core": s05_summary,
        "Core_S0_Body_Learning_CC_Metrics": {
            "S0_1_PhysicalSelection_NoArgmax": s01_summary,
            "S0_2_ContinualLearning_R3": s02_summary,
            "S0_3_CoherenceCapital_SkewedHubs": s03_summary,
        },
    }
    return rung_summaries, permanent_ledger


def _evaluate_sanity_gates(
    per_seed: list[dict[str, Any]],
    rung_summaries: dict[str, Any],
    disjoint: dict[str, Any],
    parity_report: dict[str, Any],
) -> dict[str, Any]:
    """Evaluate 100% of PREREG_LOCK `implementation_sanity_gates` with exact 1-to-1 correspondence!"""
    ast_a = disjoint["pure_physics_ast_audit"]
    live_a = disjoint["live_runtime_sys_modules"]
    gates: dict[str, dict[str, Any]] = {
        "zero_bare_asserts_all_executed_files": {
            "category": "hygiene_check",
            "actual": len(ast_a["bare_assert_files"]),
            "threshold": "== 0",
            "passed": len(ast_a["bare_assert_files"]) == 0,
        },
        "zero_argmax_in_d431_body": {
            "category": "physical_law_check",
            "actual": len(ast_a["d431_body_argmax_hits"]),
            "threshold": "== 0",
            "passed": len(ast_a["d431_body_argmax_hits"]) == 0,
        },
        "pure_physics_ast_clean_all_executed_files": {
            "category": "hygiene_check",
            "actual": bool(ast_a["clean"]),
            "threshold": "== True",
            "passed": bool(ast_a["clean"]),
        },
        "live_zero_scipy_ml_autograd_pickle": {
            "category": "hygiene_check",
            "actual": bool(live_a["zero_scipy_ml_autograd_pickle_confirmed"]),
            "threshold": "== True",
            "passed": bool(live_a["zero_scipy_ml_autograd_pickle_confirmed"]),
        },
        "py_vs_pyo_bit_exact": {
            "category": "hygiene_check",
            "actual": bool(parity_report["identical"] and (parity_report["pooled_vs_parity_exact"] in (True, None))),
            "threshold": "== True",
            "passed": bool(parity_report["identical"] and (parity_report["pooled_vs_parity_exact"] in (True, None))),
        },
        "full_vocab_size_ge": {
            "category": "implementation_sanity",
            "actual": int(min(r["invariants"]["vocab_size_total"] for r in per_seed)),
            "threshold": ">= 33000",
            "passed": int(min(r["invariants"]["vocab_size_total"] for r in per_seed)) >= 33000,
        },
        "atlas_coherence_capital_monotone": {
            "category": "implementation_sanity",
            "actual": bool(all(r["invariants"]["atlas_coherence_capital_monotone"] for r in per_seed)),
            "threshold": "== True",
            "passed": bool(all(r["invariants"]["atlas_coherence_capital_monotone"] for r in per_seed)),
        },
        "body_cc_monotone_violations_exact_zero": {
            "category": "physical_law_check",
            "actual": int(sum(r["invariants"]["body_cc_monotone_violations"] for r in per_seed)),
            "threshold": "== 0",
            "passed": int(sum(r["invariants"]["body_cc_monotone_violations"] for r in per_seed)) == 0,
        },
        "r3_byte_kill_restart_max_diff_exact_zero": {
            "category": "implementation_sanity",
            "actual": float(max(r["invariants"]["r3_byte_kill_restart_max_diff"] for r in per_seed)),
            "threshold": "== 0.0",
            "passed": float(max(r["invariants"]["r3_byte_kill_restart_max_diff"] for r in per_seed)) == 0.0,
        },
        "s01_cross_seed_concept_overlap_exact_zero": {
            "category": "design_independence_check",
            "actual": float(rung_summaries["S0_1"]["cross_seed_pair_overlap_pct"]),
            "threshold": "== 0.0",
            "passed": float(rung_summaries["S0_1"]["cross_seed_pair_overlap_pct"]) == 0.0,
        },
        "s04_cross_seed_oov_overlap_exact_zero": {
            "category": "design_independence_check",
            "actual": float(rung_summaries["S0_4_ProbeA"]["cross_seed_oov_overlap_pct"]),
            "threshold": "== 0.0",
            "passed": float(rung_summaries["S0_4_ProbeA"]["cross_seed_oov_overlap_pct"]) == 0.0,
        },
        "s04_anchor_drift_exact_zero": {
            "category": "implementation_sanity",
            "actual": float(max(r["invariants"]["s04_anchor_drift_exact"] for r in per_seed)),
            "threshold": "== 0.0",
            "passed": float(max(r["invariants"]["s04_anchor_drift_exact"] for r in per_seed)) == 0.0,
        },
        "s04_w_inv_sqrt_identity_err_lt": {
            "category": "numerical_identity",
            "actual": float(max(r["invariants"]["s04_w_inv_sqrt_identity_err"] for r in per_seed)),
            "threshold": "< 1e-11",
            "passed": float(max(r["invariants"]["s04_w_inv_sqrt_identity_err"] for r in per_seed)) < 1e-11,
        },
        "s06_max_prob_norm_err_every_batch_lt": {
            "category": "numerical_identity",
            "actual": float(max(r["invariants"]["s06_max_prob_norm_err"] for r in per_seed)),
            "threshold": "< 1e-9",
            "passed": float(max(r["invariants"]["s06_max_prob_norm_err"] for r in per_seed)) < 1e-9,
        },
        "s06_r_flat_orth_err_lt": {
            "category": "numerical_identity",
            "actual": float(max(r["invariants"]["s06_r_flat_orth_err"] for r in per_seed)),
            "threshold": "< 1e-12",
            "passed": float(max(r["invariants"]["s06_r_flat_orth_err"] for r in per_seed)) < 1e-12,
        },
        "probec_abelian_max_commutator_lt": {
            "category": "numerical_identity",
            "actual": float(max(r["invariants"]["probec_abelian_max_commutator"] for r in per_seed)),
            "threshold": "< 1e-12",
            "passed": float(max(r["invariants"]["probec_abelian_max_commutator"] for r in per_seed)) < 1e-12,
        },
    }
    n_pass = sum(1 for g in gates.values() if g["passed"])
    return {
        "n_passed": int(n_pass),
        "n_total": int(len(gates)),
        "all_passed": bool(n_pass == len(gates)),
        "gates": gates,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Stage S0 (d431_stage_s0_coherence_capital_body) study.")
    parser.add_argument("--dev", action="store_true", help="Run dev seeds [43101..43104] strictly without parsing test.")
    parser.add_argument("--write-lock", action="store_true", help="Write cryptographic pre-fresh PREREG_LOCK.json.")
    parser.add_argument("--verify-lock", action="store_true", help="Verify PREREG_LOCK.json SHA-256 digests.")
    parser.add_argument("--single-seed", type=int, default=None, help="Run single seed and print JSON to stdout.")
    parser.add_argument("--unit-checks", action="store_true", help="Include body unit invariant check in single-seed output.")
    parser.add_argument("--workers", type=int, default=4, help="Worker processes (hard cap <= 4).")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 4, f"CPU cap violated: workers={args.workers} must be in [1, 4]")

    if args.single_seed is not None:
        rec = evaluate_single_seed(int(args.single_seed), D431Config(), run_unit_checks=bool(args.unit_checks))
        print(json.dumps(rec, sort_keys=True))
        return 0

    if args.verify_lock:
        ver = verify_prereg_lock()
        print(json.dumps(ver, indent=2))
        return 0

    if args.write_lock:
        lock = write_prereg_lock()
        print(json.dumps({
            "locked": True,
            "locked_at_utc": lock["locked_at_utc"],
            "n_d431_code_files": len(lock["locked_code_sha256"]),
            "n_external_code_files": len(lock["locked_external_code_sha256"]),
            "n_frozen_datasets": len(lock["locked_frozen_datasets_sha256"]),
            "n_dev_artifacts": len(lock["locked_dev_artifacts_sha256"]),
            "fresh_files_present_at_lock": lock["fresh_files_present_at_lock"],
            "test_parsed_at_load": lock["test_parsed_at_load"],
        }, indent=2))
        return 0

    t_wall0 = time.perf_counter()

    if args.dev:
        seeds = list(DEV_SEEDS)
        print(f"[d431 --dev] Running {len(seeds)} dev seeds {seeds} with {args.workers} workers (test_parsed_at_load=False)...", flush=True)
        with ProcessPoolExecutor(max_workers=int(args.workers)) as ex:
            per_seed = list(ex.map(_worker_eval, [(s, s == seeds[0]) for s in seeds]))
        prim, sec = _summarize_cohort(per_seed)
        rungs, ledger = _aggregate_all_rungs(per_seed)

        dev_out = {
            "mode": "dev",
            "study_id": "d431_stage_s0_coherence_capital_body",
            "timestamp_utc": _utc_now_iso(),
            "wall_time_s": round(time.perf_counter() - t_wall0, 3),
            "test_parsed_at_load": False,
            "dev_seeds": seeds,
            "primary_summary": prim,
            "secondary_summary": sec,
            "rung_summaries": rungs,
            "per_seed": per_seed,
        }
        dev_path = _PKG_DIR / "artifacts" / "results_dev.json"
        dev_path.parent.mkdir(parents=True, exist_ok=True)
        dev_path.write_text(json.dumps(dev_out, indent=2) + "\n", encoding="utf-8")

        parity_dev = verify_py_vs_pyo_parity(
            DEV_SEEDS[0],
            out_path=_PKG_DIR / "artifacts" / "py_pyo_parity_dev.json",
            pooled_seed_rec=per_seed[0],
        )
        disjoint = run_disjointness_audit()
        (_PKG_DIR / "artifacts" / "seed_disjointness.json").write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

        print(json.dumps({
            "mode": "dev",
            "wall_time_s": dev_out["wall_time_s"],
            "disjoint_and_purity_clean": disjoint["clean"],
            "py_pyo_dev_parity": parity_dev["identical"],
            "pooled_vs_parity_exact": parity_dev["pooled_vs_parity_exact"],
            "primary_means_dev": {k: {"mean": v["mean_diff"], "W_T_L": f"{v['wins']}/{v['ties']}/{v['losses']}"} for k, v in prim.items()},
            "secondary_means_dev": {k: {"mean": v["mean_diff"], "W_T_L": f"{v['wins']}/{v['ties']}/{v['losses']}"} for k, v in sec.items()},
        }, indent=2))
        return 0 if (disjoint["clean"] and parity_dev["identical"]) else 1

    # --- CONFIRMATORY MODE (n = 20 fresh seeds 43111..43130) ---
    lock_ver = verify_prereg_lock()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Pre-confirmatory purity/disjointness audit failed: {disjoint}")
    dp_chk = dp_wilcoxon_unit_check()
    body_chk = verify_all_stage_s0_body_invariants()

    seeds = list(FRESH_SEEDS)
    print(f"[d431 confirmatory] PREREG_LOCK verified ({lock_ver['n_total_locked_verified']} files ALL MATCH). Running {len(seeds)} fresh seeds with {args.workers} workers...", flush=True)
    with ProcessPoolExecutor(max_workers=int(args.workers)) as ex:
        per_seed = list(ex.map(_worker_eval, [(s, s == seeds[0]) for s in seeds]))

    prim, sec = _summarize_cohort(per_seed)
    rungs, permanent_ledger = _aggregate_all_rungs(per_seed)

    parity_fresh = verify_py_vs_pyo_parity(
        FRESH_SEEDS[0],
        out_path=_PKG_DIR / "artifacts" / "py_pyo_parity.json",
        pooled_seed_rec=per_seed[0],
    )
    gates = _evaluate_sanity_gates(per_seed, rungs, disjoint, parity_fresh)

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
        "study_id": "d431_stage_s0_coherence_capital_body",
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
        "implementation_sanity_gates": gates,
        "primary_summary": prim,
        "secondary_summary": sec,
        "rung_summaries": rungs,
        "per_seed": per_seed,
    }
    (_PKG_DIR / "results_d431.json").write_text(json.dumps(results_obj, indent=2) + "\n", encoding="utf-8")

    audit_extract = {k: v for k, v in results_obj.items() if k != "per_seed"}
    (_PKG_DIR / "audit_extract.json").write_text(json.dumps(audit_extract, indent=2) + "\n", encoding="utf-8")

    permanent_ledger["prereg_lock_sha256"] = lock_ver["prereg_lock_sha256"]
    permanent_ledger["verdict"] = verdict
    (_PKG_DIR / "stage_s0_baseline_ledger.json").write_text(json.dumps(permanent_ledger, indent=2) + "\n", encoding="utf-8")

    # Render REPORT.md programmatically
    from generate_report import render_report_from_files  # noqa: E402
    render_report_from_files(_PKG_DIR)

    print(json.dumps({
        "verdict": verdict,
        "wall_time_s": wall_s,
        "n_primary_confirmed": f"{n_prim_conf}/{len(PRIMARY_CONTRASTS)}",
        "n_secondary_confirmed_directional": f"{n_sec_dir}/{len(SECONDARY_CONTRASTS)}",
        "n_secondary_significant_reversals": n_sec_rev,
        "sanity_gates": f"{gates['n_passed']}/{gates['n_total']}",
        "prereg_lock_verified": lock_ver["verified"],
        "py_pyo_fresh_identical": parity_fresh["identical"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
