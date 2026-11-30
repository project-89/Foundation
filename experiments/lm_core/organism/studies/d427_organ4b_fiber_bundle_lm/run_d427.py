"""
Organ 4B Fiber-Bundle Zero-NN Compositional Engine (`d427_organ4b_fiber_bundle_lm`)
Runner, Preregistration Locker, and Determinism Auditor (`run_d427.py`).

Modes:
  1. `--dev`: Run dev seeds [42701..42704] -> `artifacts/results_dev.json` and
     `artifacts/seed_disjointness.json` (plus `--verify-py-pyo-dev` on dev seed 42701).
     Strictly NEVER touches WikiText-2 `test` or Wikidata `fresh_test`!
  2. `--write-lock`: Cryptographically lock ALL execution scripts + `generate_report.py`
     + dev artifacts into `PREREG_LOCK.json` strictly BEFORE any fresh seed runs
     (verifies `fresh_files_present_at_lock == []`!).
  3. Default (confirmatory): Verify `PREREG_LOCK.json` SHA-256 digests, seed disjointness,
     zero bare `ast.Assert`s, pure-physics AST audit, CPU cap (`<= 3` workers), execute all
     20 fresh disjoint seeds (`42711..42730`) + FB4 zero-overlap canonical `fresh_test`
     (`n = 1,761`), evaluate exact `2^20` DP Wilcoxon (FB1/FB2/FB3/FB5/FB6) + **Nadeau-Bengio
     `p_NB` (PRIMARY for FB4 in Holm-Bonferroni `m = 6`!) + canonical `fresh_test` exact
     McNemar + entity bootstrap**, and verify bit-exact `python3` vs `python3 -O` parity!
"""
from __future__ import annotations

import argparse
import ast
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
for _env_k, _env_v in THREAD_ENV_PIN.items():
    os.environ[_env_k] = _env_v

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numpy as np  # noqa: E402
import scipy  # noqa: E402

from check_seed_disjointness import run_disjointness_audit  # noqa: E402
from d427_data import load_wikidata_zmath_dataset, load_wikitext2_dataset  # noqa: E402
from d427_engine import _require, verify_all_organ4b_invariants, verify_multislot_gauge_gradcheck  # noqa: E402
from d427_tasks import (  # noqa: E402
    D427Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    benjamini_hochberg,
    dp_wilcoxon_unit_check,
    eval_fb4_canonical_fixed_split,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d427_data.py",
    "d427_engine.py",
    "d427_tasks.py",
    "check_seed_disjointness.py",
    "run_d427.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d427.json",
    "audit_extract.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
)

# Strictly wall-clock keys excluded from deterministic bit-exact parity (`runtime_metrics` lives separately!)
WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "runtime_metrics",
    "duration_s",
    "elapsed_s",
    "elapsed_ms",
    "median_insert_ms",
    "max_insert_ms",
    "rebuild_ms",
    "full_build_ms",
    "speedup_vs_rebuild_x",
    "fb6_median_insert_ms",
    "fb6_speedup_vs_rebuild_x",
    "timestamp",
    "timestamp_utc",
    "wall_time_s",
    "created_at",
})


def _utc_now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _count_bare_asserts() -> int:
    total = 0
    for pf in sorted(_PKG_DIR.rglob("*.py")):
        tree = ast.parse(pf.read_text(encoding="utf-8"))
        total += sum(1 for node in ast.walk(tree) if isinstance(node, ast.Assert))
    return total


def _scan_existing_fresh_files() -> list[str]:
    return [rel for rel in FRESH_RESULT_CANDIDATES if (_PKG_DIR / rel).exists()]


def _strip_wall_clock_fields(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {k: _strip_wall_clock_fields(v) for k, v in obj.items() if k not in WALL_CLOCK_KEYS}
    if isinstance(obj, list):
        return [_strip_wall_clock_fields(v) for v in obj]
    return obj


def _worker_eval(args_pair: tuple[int, bool]) -> dict[str, Any]:
    seed, run_uc = args_pair
    return evaluate_single_seed(int(seed), D427Config(), run_unit_checks=bool(run_uc))


def _summarize_cohort(
    per_seed: list[dict[str, Any]],
    canonical_fb4: dict[str, Any] | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    primary_summary: dict[str, Any] = {}
    secondary_summary: dict[str, Any] = {}
    if len(per_seed) >= 2:
        p_map: dict[str, float] = {}
        for cname, rung, direction, p_method in PRIMARY_CONTRASTS:
            vals = [float(r["contrasts"][cname]) for r in per_seed]
            use_nb = (p_method == "nadeau_bengio")
            st = summarize_paired_diffs(
                vals,
                expected_direction=direction,
                include_nadeau_bengio=use_nb,
            )
            st["rung"] = rung
            st["primary_p_method"] = p_method
            p_primary = float(st["nadeau_bengio_p_two_sided"]) if use_nb else float(st["exact_wilcoxon_p_exact"])
            st["primary_p_exact"] = p_primary
            primary_summary[cname] = st
            p_map[cname] = p_primary

        holm = holm_bonferroni(p_map, alpha=0.05)
        for cname, h_info in holm.items():
            st = primary_summary[cname]
            st["holm"] = h_info
            # For FB4, ALSO require canonical fresh_test exact McNemar p < 0.05 & positive entity-boot CI low!
            if st["rung"] == "FB4" and canonical_fb4 is not None:
                ct = canonical_fb4["canonical_tests"]
                can_diff = float(canonical_fb4["unweighted_swap_acc"]["fb"]) - float(canonical_fb4["unweighted_swap_acc"]["proc"])
                can_mc_p = float(ct["mcnemar_fb_vs_proc"]["exact_p"])
                can_ci_lo = float(ct["entity_boot_ci95_fb_minus_proc"][0])
                can_ok = bool(can_diff > 0.0 and can_mc_p < 0.05 and can_ci_lo > 0.0)
                st["canonical_fresh_test_confirmed"] = can_ok
                st["confirmed"] = bool(st["direction_matched"] and h_info["significant_at_0_05"] and can_ok)
            else:
                st["confirmed"] = bool(st["direction_matched"] and h_info["significant_at_0_05"])

        sec_keys = list(per_seed[0]["secondary_contrasts"].keys())
        sp_map: dict[str, float] = {}
        for sk in sec_keys:
            vals = [float(r["secondary_contrasts"][sk]) for r in per_seed]
            use_nb = sk.startswith("S7_") or sk.startswith("S8_")
            st = summarize_paired_diffs(
                vals,
                expected_direction="positive",
                include_nadeau_bengio=use_nb,
            )
            st["primary_p_method"] = "nadeau_bengio" if use_nb else "wilcoxon"
            p_use = float(st["nadeau_bengio_p_two_sided"]) if use_nb else float(st["exact_wilcoxon_p_exact"])
            st["primary_p_exact"] = p_use
            secondary_summary[sk] = st
            sp_map[sk] = p_use
        bh = benjamini_hochberg(sp_map, q=0.05)
        for sk, b_info in bh.items():
            secondary_summary[sk]["bh"] = b_info
    return primary_summary, secondary_summary


def write_prereg_lock() -> dict[str, Any]:
    """Cryptographically lock execution scripts + generate_report.py + dev receipts BEFORE fresh run."""
    fresh_present = _scan_existing_fresh_files()
    _require(len(fresh_present) == 0, f"Refusing to lock: fresh files already exist: {fresh_present}")
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), f"PREREG_LOCK.json already exists at {lock_path}")

    n_asserts = _count_bare_asserts()
    _require(n_asserts == 0, f"Detected {n_asserts} bare assert statements before locking")
    dp_chk = dp_wilcoxon_unit_check()
    pillar_chk = verify_all_organ4b_invariants()
    grad_chk = verify_multislot_gauge_gradcheck(seed=0)

    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed before locking: {disjoint}")
    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

    wt_prov = load_wikitext2_dataset(D427Config().fb5_vocab_size)["provenance"]
    wd_prov = load_wikidata_zmath_dataset()["provenance"]

    code_hashes: dict[str, str] = {}
    for rel in LOCKED_CODE_FILES:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required file for PREREG_LOCK: {rel}")
        code_hashes[rel] = _sha256_file(p)

    dev_hashes: dict[str, str] = {}
    for rel in LOCKED_DEV_ARTIFACTS:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required dev artifact for PREREG_LOCK: {rel}")
        dev_hashes[rel] = _sha256_file(p)

    lock_obj: dict[str, Any] = {
        "study_id": "d427_organ4b_fiber_bundle_lm",
        "schema_version": "d427_organ4b_prereg_v1",
        "locked_at_utc": _utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "fresh_files_present_at_lock": fresh_present,
        "libraries": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "platform": platform.platform(),
        },
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "n_fresh_seeds": len(FRESH_SEEDS),
        "dp_wilcoxon_unit_check": dp_chk,
        "pillar_invariants_check": pillar_chk,
        "multislot_gradcheck_seed0": grad_chk,
        "external_frozen_datasets": {
            "wikitext2_sha256": wt_prov["sha256"],
            "wikitext2_provenance": wt_prov,
            "wikidata_v4_dataset_sha256": wd_prov["v4_dataset_sha256"],
            "wikidata_v4_manifolds_npz_sha256": wd_prov["v4_manifolds_npz_sha256"],
            "wikidata_provenance": wd_prov,
        },
        "hyperparams": {
            "d427_cfg": dataclasses.asdict(D427Config()),
        },
        "primary_family_holm_m6": {
            "alpha": 0.05,
            "fb1_fb2_fb3_fb5_fb6_test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_unrounded_to_holm",
            "fb4_primary_test": "nadeau_bengio_corrected_paired_t_test_frac_0_50_to_holm_AND_canonical_fresh_test_exact_mcnemar_lt_0_05_plus_entity_boot_ci95_gt_0",
            "contrasts": [
                {"name": c[0], "rung": c[1], "direction": c[2], "p_method": c[3]}
                for c in PRIMARY_CONTRASTS
            ],
        },
        "deterministic_algebraic_gates": {
            "zero_bare_asserts": 0,
            "pure_physics_ast_clean": True,
            "lyapunov_and_capital_violations_total": 0,
            "max_orth_err_all_lt": 1e-12,
            "fb1_dof_exact_match": True,
            "fb1_dof_comm_max_commutator_fro_lt": 1e-12,
            "fb1_nonabelian_min_of_max_commutator_fro_gt": 1.0,
            "fb2_r_super_applied_total_gt": 0,
            "fb4_orth_split_err_lt": 1e-12,
            "fb4_max_base_spec_norm_le": 0.9500001,
            "all_coherence_capital_monotone": True,
            "fb6_anchor_drift_exact": 0.0,
            "fb6_prior_forgetting_exact": 0.0,
            "fb6_mdl_telescoping_err_lt": 1e-12,
            "py_vs_pyo_bit_exact": True,
        },
        "runtime_performance_targets": {
            "fb6_median_insert_ms_lt": 1.0,
        },
        "locked_code_sha256": code_hashes,
        "locked_dev_artifacts_sha256": dev_hashes,
    }
    lock_path.write_text(json.dumps(lock_obj, indent=2) + "\n", encoding="utf-8")
    return lock_obj


def verify_prereg_lock() -> dict[str, Any]:
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(lock_path.is_file(), f"PREREG_LOCK.json missing at {lock_path}")
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    _require(
        lock.get("fresh_files_present_at_lock") == [],
        f"PREREG_LOCK recorded pre-existing fresh files: {lock.get('fresh_files_present_at_lock')}",
    )

    mismatches: list[dict[str, str]] = []
    for section in ("locked_code_sha256", "locked_dev_artifacts_sha256"):
        for rel, expected in lock.get(section, {}).items():
            p = _PKG_DIR / rel
            if not p.is_file():
                mismatches.append({"file": rel, "expected": expected, "actual": "MISSING"})
                continue
            actual = _sha256_file(p)
            if actual != expected:
                mismatches.append({"file": rel, "expected": expected, "actual": actual})

    _require(len(mismatches) == 0, f"PREREG_LOCK SHA-256 mismatch: {mismatches}")
    return {
        "verified": True,
        "prereg_lock_sha256": _sha256_file(lock_path),
        "locked_at_utc": lock.get("locked_at_utc"),
        "n_code_files": len(lock.get("locked_code_sha256", {})),
        "n_dev_artifacts": len(lock.get("locked_dev_artifacts_sha256", {})),
        "mismatches": mismatches,
    }


def verify_py_vs_pyo_parity(
    seed: int,
    *,
    out_path: Path,
    pooled_seed_rec: dict[str, Any] | None = None,
) -> dict[str, Any]:
    script = str(_PKG_DIR / "run_d427.py")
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
        "identical": identical,
        "sha256_py": sha_py,
        "sha256_pyo": sha_pyo,
        "pooled_vs_parity_exact": pooled_match,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    _require(identical, f"python3 vs python3 -O parity FAILED on seed {seed}!")
    if pooled_match is not None:
        _require(pooled_match, f"Pooled worker output != single-seed parity output on seed {seed}!")
    return report


def run_cohort(
    seeds: list[int],
    *,
    cohort_name: str,
    workers: int,
    out_path: Path,
    include_canonical_fb4: bool = False,
) -> dict[str, Any]:
    _require(1 <= int(workers) <= 3, f"CPU cap violated: workers must be in [1, 3], got {workers}")
    t0 = time.perf_counter()
    tasks = [(int(s), idx == 0) for idx, s in enumerate(seeds)]
    if int(workers) == 1:
        per_seed = [_worker_eval(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=int(workers)) as ex:
            per_seed = list(ex.map(_worker_eval, tasks))

    per_seed.sort(key=lambda r: int(r["seed"]))
    canonical_fb4 = eval_fb4_canonical_fixed_split(D427Config()) if include_canonical_fb4 else None
    primary_summary, secondary_summary = _summarize_cohort(per_seed, canonical_fb4=canonical_fb4)

    lyap_viol_sum = sum(int(r["invariants"]["lyapunov_and_capital_violations_total"]) for r in per_seed)
    fb3_cfl_steps_sum = sum(int(r["invariants"]["fb3_cfl_steps_executed"]) for r in per_seed)
    fb5_acc_sum = sum(int(r["invariants"]["fb5_lyapunov_accepted_moves"]) for r in per_seed)
    fb6_acc_sum = sum(int(r["invariants"]["fb6_lyapunov_accepted_moves"]) for r in per_seed)
    max_orth_all = max(float(r["invariants"]["max_orth_err_all"]) for r in per_seed)
    all_dof_match = all(bool(r["invariants"]["fb1_dof_exact_match"]) for r in per_seed)
    max_ab_comm = max(float(r["invariants"]["fb1_dof_comm_max_commutator_fro"]) for r in per_seed)
    min_of_max_na_comm = min(float(r["invariants"]["fb1_nonabelian_max_commutator_fro"]) for r in per_seed)
    fb2_rsuper_sum = sum(int(r["invariants"]["fb2_r_super_applied_total"]) for r in per_seed)
    mean_npd_d2 = float(np.mean([float(r["invariants"]["fb2_mean_npd_depth_d2"]) for r in per_seed]))
    mean_npd_d3 = float(np.mean([float(r["invariants"]["fb2_mean_npd_depth_d3"]) for r in per_seed]))
    fb4_max_orth_split = max(float(r["invariants"]["fb4_orth_split_err"]) for r in per_seed)
    fb4_max_base_spec = max(float(r["invariants"]["fb4_max_base_spec_norm"]) for r in per_seed)
    all_cc_mono = all(bool(r["invariants"]["all_coherence_capital_monotone"]) for r in per_seed)
    max_anchor_drift = max(float(r["invariants"]["fb6_anchor_drift"]) for r in per_seed)
    max_iq_drift = max(float(r["invariants"]["fb6_inter_query_drift"]) for r in per_seed)
    max_forgetting = max(float(r["invariants"]["fb6_prior_forgetting"]) for r in per_seed)
    max_mdl_err = max(float(r["invariants"]["fb6_mdl_telescoping_err"]) for r in per_seed)
    med_insert_ms = float(np.median([float(r["runtime_metrics"]["fb6_median_insert_ms"]) for r in per_seed]))
    mean_speedup = float(np.mean([float(r["runtime_metrics"]["fb6_speedup_vs_rebuild_x"]) for r in per_seed]))

    # Token-weighted WikiText-2 aggregate across all evaluated chunks!
    tot_wt2_eval = sum(int(r["FB5"]["n_eval_positions"]) for r in per_seed)
    tot_wt2_tokens = sum(int(r["FB5"]["total_chunk_tokens"]) for r in per_seed)
    arm_names = list(per_seed[0]["FB5"]["arms"].keys())
    wt2_arms_agg: dict[str, dict[str, float]] = {}
    for nm in arm_names:
        nll_w = sum(float(r["FB5"]["arms"][nm]["nll"]) * int(r["FB5"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        t1_w = sum(float(r["FB5"]["arms"][nm]["top1"]) * int(r["FB5"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        t5_w = sum(float(r["FB5"]["arms"][nm]["top5"]) * int(r["FB5"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        mrr_w = sum(float(r["FB5"]["arms"][nm]["mrr"]) * int(r["FB5"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)
        wt2_arms_agg[nm] = {
            "nll": round(nll_w, 6),
            "ppl": round(math.exp(nll_w), 3),
            "top1": round(t1_w, 6),
            "top5": round(t5_w, 6),
            "mrr": round(mrr_w, 6),
        }
    uni_nll_w = sum(float(r["FB5"]["unigram_baseline"]["nll"]) * int(r["FB5"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)

    wt2_agg = {
        "eval_split": per_seed[0]["FB5"]["eval_split"],
        "n_chunks": len(per_seed),
        "total_chunk_tokens": int(tot_wt2_tokens),
        "total_eval_positions": int(tot_wt2_eval),
        "in_vocab_eval_pair_fraction": round(float(tot_wt2_eval) / max(float(tot_wt2_tokens), 1.0), 6),
        "arms": wt2_arms_agg,
        "unigram_nll": round(uni_nll_w, 6),
        "unigram_ppl": round(math.exp(uni_nll_w), 3),
        "mean_sm_gate_w": round(float(np.mean([float(r["FB5"]["sm_gate_stats"]["mean_w_sm"]) for r in per_seed])), 5),
        "mean_frac_zero_c2_novel": round(float(np.mean([float(r["FB5"]["sm_gate_stats"]["frac_zero_c2_novel_ctx"]) for r in per_seed])), 5),
        "storage_accounting": per_seed[0]["FB5"]["storage_accounting"],
    }

    payload: dict[str, Any] = {
        "study_id": "d427_organ4b_fiber_bundle_lm",
        "cohort": cohort_name,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(time.perf_counter() - t0, 3),
        "seeds": [int(s) for s in seeds],
        "n_seeds": len(seeds),
        "workers": int(workers),
        "dp_wilcoxon_unit_check": dp_wilcoxon_unit_check(),
        "aggregate_invariants": {
            "lyapunov_and_capital_violations_total": int(lyap_viol_sum),
            "fb3_cfl_steps_executed_total": int(fb3_cfl_steps_sum),
            "fb5_lyapunov_accepted_moves_total": int(fb5_acc_sum),
            "fb6_lyapunov_accepted_moves_total": int(fb6_acc_sum),
            "max_orth_err_all": float(f"{max_orth_all:.3e}"),
            "fb1_dof_exact_match_all": bool(all_dof_match),
            "fb1_dof_comm_max_commutator_fro": float(f"{max_ab_comm:.3e}"),
            "fb1_min_over_seeds_of_nonabelian_max_commutator_fro": round(min_of_max_na_comm, 5),
            "fb2_r_super_applied_total": int(fb2_rsuper_sum),
            "fb2_mean_npd_depth_d2": round(mean_npd_d2, 4),
            "fb2_mean_npd_depth_d3": round(mean_npd_d3, 4),
            "fb4_max_orth_split_err": float(f"{fb4_max_orth_split:.3e}"),
            "fb4_max_base_spec_norm": round(fb4_max_base_spec, 6),
            "all_coherence_capital_monotone": bool(all_cc_mono),
            "fb6_max_anchor_drift": float(max_anchor_drift),
            "fb6_max_inter_query_drift": float(f"{max_iq_drift:.3e}"),
            "fb6_max_prior_forgetting": float(max_forgetting),
            "fb6_max_mdl_telescoping_err": float(f"{max_mdl_err:.3e}"),
        },
        "aggregate_runtime_metrics": {
            "fb6_median_insert_ms": round(med_insert_ms, 5),
            "fb6_mean_speedup_vs_rebuild_x": round(mean_speedup, 1),
        },
        "fb5_aggregate_wikitext2": wt2_agg,
        "fb4_canonical_fixed_split": canonical_fb4,
        "primary_summary": primary_summary,
        "secondary_summary": secondary_summary,
        "per_seed": per_seed,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Run d427 Organ 4B Fiber-Bundle Compositional LM study.")
    parser.add_argument("--dev", action="store_true", help="Run dev seeds [42701..42704] only.")
    parser.add_argument("--verify-py-pyo-dev", action="store_true", help="Verify python3 vs python3 -O parity on dev seed 42701.")
    parser.add_argument("--write-lock", "--lock", dest="write_lock", action="store_true", help="Write cryptographic PREREG_LOCK.json before fresh execution.")
    parser.add_argument("--verify-py-pyo", action="store_true", help="Verify python3 vs python3 -O parity on fresh seed 42711.")
    parser.add_argument("--single-seed", type=int, default=None, help="Run a single seed and print JSON to stdout.")
    parser.add_argument("--unit-checks", action="store_true", help="Include deterministic pillar unit checks on --single-seed.")
    parser.add_argument("--workers", type=int, default=3, help="Max worker processes (strictly capped at 3).")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 3, f"Workers capped at <= 3, got {args.workers}")

    if args.single_seed is not None:
        s = int(args.single_seed)
        if s in FRESH_SEEDS:
            verify_prereg_lock()
        rec = evaluate_single_seed(s, D427Config(), run_unit_checks=bool(args.unit_checks))
        print(json.dumps(rec))
        return 0

    if args.write_lock:
        lock = write_prereg_lock()
        print(json.dumps({
            "locked": True,
            "locked_at_utc": lock["locked_at_utc"],
            "fresh_files_present_at_lock": lock["fresh_files_present_at_lock"],
            "n_code_files": len(lock["locked_code_sha256"]),
            "n_dev_artifacts": len(lock["locked_dev_artifacts_sha256"]),
        }, indent=2))
        return 0

    if args.dev:
        disjoint = run_disjointness_audit()
        disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
        disjoint_path.parent.mkdir(parents=True, exist_ok=True)
        disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")
        _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed: {disjoint}")

        dev_res = run_cohort(
            DEV_SEEDS,
            cohort_name="dev_calibration",
            workers=int(args.workers),
            out_path=_PKG_DIR / "artifacts" / "results_dev.json",
            include_canonical_fb4=False,
        )
        parity_dev = None
        if args.verify_py_pyo_dev:
            parity_dev = verify_py_vs_pyo_parity(
                DEV_SEEDS[0],
                out_path=_PKG_DIR / "artifacts" / "py_pyo_parity_dev.json",
                pooled_seed_rec=dev_res["per_seed"][0],
            )
        print(json.dumps({
            "cohort": "dev_calibration",
            "wall_time_s": dev_res["wall_time_s"],
            "aggregate_invariants": dev_res["aggregate_invariants"],
            "aggregate_runtime_metrics": dev_res["aggregate_runtime_metrics"],
            "primary_means": {k: v["mean_diff"] for k, v in dev_res["primary_summary"].items()},
            "secondary_means": {k: v["mean_diff"] for k, v in dev_res["secondary_summary"].items()},
            "fb5_aggregate_wikitext2": dev_res["fb5_aggregate_wikitext2"],
            "py_pyo_parity_dev": parity_dev,
        }, indent=2))
        return 0

    # Confirmatory fresh execution (n = 20 fresh disjoint seeds 42711..42730)
    lock_ver = verify_prereg_lock()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed: {disjoint}")
    _require(_count_bare_asserts() == 0, "Bare assert detected before confirmatory run!")

    fresh_res = run_cohort(
        FRESH_SEEDS,
        cohort_name="confirmatory_fresh_n20",
        workers=int(args.workers),
        out_path=_PKG_DIR / "results_d427.json",
        include_canonical_fb4=True,
    )
    fresh_res["prereg_verification"] = lock_ver
    parity_fresh = None
    if args.verify_py_pyo:
        parity_fresh = verify_py_vs_pyo_parity(
            FRESH_SEEDS[0],
            out_path=_PKG_DIR / "artifacts" / "py_pyo_parity.json",
            pooled_seed_rec=fresh_res["per_seed"][0],
        )
        fresh_res["py_pyo_parity"] = parity_fresh
    (_PKG_DIR / "results_d427.json").write_text(json.dumps(fresh_res, indent=2) + "\n", encoding="utf-8")

    n_confirmed = sum(1 for v in fresh_res["primary_summary"].values() if bool(v["confirmed"]))
    print(json.dumps({
        "cohort": "confirmatory_fresh_n20",
        "verdict": f"{n_confirmed}/6 CONFIRMED",
        "wall_time_s": fresh_res["wall_time_s"],
        "prereg_verified": lock_ver["verified"],
        "aggregate_invariants": fresh_res["aggregate_invariants"],
        "aggregate_runtime_metrics": fresh_res["aggregate_runtime_metrics"],
        "primary_summary": {
            k: {
                "mean_diff": v["mean_diff"],
                "sd": v["sd_diff_ddof1"],
                "w_t_l": f"{v['wins']}/{v['ties']}/{v['losses']}",
                "p_method": v["primary_p_method"],
                "primary_p": v["primary_p_exact"],
                "holm_p": v["holm"]["holm_adj_p"],
                "confirmed": v["confirmed"],
            }
            for k, v in fresh_res["primary_summary"].items()
        },
        "fb5_aggregate_wikitext2": fresh_res["fb5_aggregate_wikitext2"],
        "fb4_canonical_summary": {
            "unweighted_swap_acc": fresh_res["fb4_canonical_fixed_split"]["unweighted_swap_acc"],
            "query_weighted_swap_acc": fresh_res["fb4_canonical_fixed_split"]["query_weighted_swap_acc"],
            "canonical_tests": fresh_res["fb4_canonical_fixed_split"]["canonical_tests"],
        },
        "py_pyo_parity": parity_fresh,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
