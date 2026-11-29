"""
Organ 4 Compositional Engine (`d425_organ4_procrustes_gauge_npd`) Runner,
Preregistration Locker, and Determinism Auditor (`run_d425.py`).

Modes:
  1. `--dev`: Run dev seeds [42501, 42502, 42503, 42504] -> `artifacts/results_dev.json`
     and `artifacts/seed_disjointness.json` (plus `--verify-py-pyo-dev` verifying
     bit-exact `python3` vs `python3 -O` parity on dev seed `42501`).
  2. `--write-lock`: Cryptographically lock ALL execution scripts + `generate_report.py`
     + dev artifacts into `PREREG_LOCK.json` strictly BEFORE any fresh seed executes
     (actively verifies `fresh_files_present_at_lock == []`!).
  3. Default (confirmatory): Verify `PREREG_LOCK.json` SHA-256 digests, seed disjointness,
     zero bare `ast.Assert`s, pure-physics AST audit, CPU cap (`<= 2` workers), run all 20
     fresh disjoint seeds (`42511..42530`) + OG6 single canonical fixed split (`fresh_test`),
     evaluate exact `2^20` DP Wilcoxon + Holm-Bonferroni (`m = 6`, unrounded exact p-values)
     + secondary BH-FDR (`q = 0.05`) + Nadeau-Bengio `p_NB` for `OG6`, and verify bit-exact
     `python3` vs `python3 -O` (`--verify-py-pyo`) on fresh seed `42511`.
  4. `--single-seed`: Strictly refuses any seed in `FRESH_SEEDS` unless `PREREG_LOCK.json`
     exists AND passes full SHA-256 verification!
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
from d425_data import load_wikidata_zmath_dataset, load_wikitext2_dataset  # noqa: E402
from d425_engine import _require, verify_all_organ4_invariants, verify_coupled_energy_gradcheck  # noqa: E402
from d425_tasks import (  # noqa: E402
    D425Config,
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    benjamini_hochberg,
    dp_wilcoxon_unit_check,
    eval_og6_canonical_fixed_split,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d425_data.py",
    "d425_engine.py",
    "d425_tasks.py",
    "check_seed_disjointness.py",
    "run_d425.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d425.json",
    "audit_extract.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "duration_s",
    "elapsed_s",
    "elapsed_ms",
    "median_insert_ms",
    "max_insert_ms",
    "rebuild_ms",
    "full_build_ms",
    "speedup_vs_rebuild_x",
    "og4_median_insert_ms",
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
    return evaluate_single_seed(int(seed), D425Config(), run_unit_checks=bool(run_uc))


def _summarize_cohort(per_seed: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Any]]:
    primary_summary: dict[str, Any] = {}
    secondary_summary: dict[str, Any] = {}
    if len(per_seed) >= 2:
        p_map: dict[str, float] = {}
        for cname, rung, direction in PRIMARY_CONTRASTS:
            vals = [float(r["contrasts"][cname]) for r in per_seed]
            st = summarize_paired_diffs(
                vals,
                expected_direction=direction,
                include_nadeau_bengio=(rung == "OG6"),
            )
            st["rung"] = rung
            primary_summary[cname] = st
            p_map[cname] = float(st["exact_wilcoxon_p_exact"])
        holm = holm_bonferroni(p_map, alpha=0.05)
        for cname, h_info in holm.items():
            primary_summary[cname]["holm"] = h_info

        sec_keys = list(per_seed[0]["secondary_contrasts"].keys())
        sp_map: dict[str, float] = {}
        for sk in sec_keys:
            vals = [float(r["secondary_contrasts"][sk]) for r in per_seed]
            st = summarize_paired_diffs(
                vals,
                expected_direction="positive",
                include_nadeau_bengio=sk.startswith("S8_") or sk.startswith("S9_"),
            )
            secondary_summary[sk] = st
            sp_map[sk] = float(st["exact_wilcoxon_p_exact"])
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
    pillar_chk = verify_all_organ4_invariants()
    grad_chk = verify_coupled_energy_gradcheck(seed=0)

    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed before locking: {disjoint}")
    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

    wt_prov = load_wikitext2_dataset(D425Config().og5_vocab_size)["provenance"]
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
        "study_id": "d425_organ4_procrustes_gauge_npd",
        "schema_version": "d425_organ4_prereg_v1",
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
        "coupled_energy_gradcheck_seed0": grad_chk,
        "external_frozen_datasets": {
            "wikitext2_sha256": wt_prov["sha256"],
            "wikidata_v4_dataset_sha256": wd_prov["v4_dataset_sha256"],
            "wikidata_v4_manifolds_npz_sha256": wd_prov["v4_manifolds_npz_sha256"],
        },
        "hyperparams": {
            "d425_cfg": dataclasses.asdict(D425Config()),
        },
        "primary_family_holm_m6": {
            "alpha": 0.05,
            "test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_round12_zero_dropped_unrounded_to_holm",
            "secondary_tests": [
                "exact_two_sided_binomial_sign_test",
                "exact_two_sided_sign_flip_perm_2pow20",
                "student_t_ci95_df19",
                "bootstrap_percentile_ci95_B20000_seed20261129",
                "leave_one_seed_out_loo",
                "nadeau_bengio_p_nb_for_og6_repeated_splits_plus_canonical_fresh_test",
            ],
            "contrasts": [c[0] for c in PRIMARY_CONTRASTS],
        },
        "deterministic_invariant_gates": {
            "zero_bare_asserts": 0,
            "pure_physics_ast_clean": True,
            "lyapunov_violations_total": 0,
            "max_orth_err_all_lt": 1e-12,
            "abelian_max_commutator_fro_lt": 1e-12,
            "nonabelian_min_commutator_fro_gt": 1.0,
            "all_coherence_capital_monotone": True,
            "og4_anchor_drift_exact": 0.0,
            "og4_prior_forgetting_exact": 0.0,
            "og4_mdl_telescoping_err_lt": 1e-11,
            "og4_median_insert_ms_lt": 1.0,
            "py_vs_pyo_bit_exact": True,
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
    """Subprocess bit-exact determinism check (`python3` vs `python3 -O`) stripping ONLY wall-clock keys."""
    script = str(_PKG_DIR / "run_d425.py")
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
    include_canonical_og6: bool = False,
) -> dict[str, Any]:
    _require(1 <= int(workers) <= 2, f"CPU cap violated: workers must be in [1, 2], got {workers}")
    t0 = time.perf_counter()
    tasks = [(int(s), idx == 0) for idx, s in enumerate(seeds)]
    if int(workers) == 1:
        per_seed = [_worker_eval(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=int(workers)) as ex:
            per_seed = list(ex.map(_worker_eval, tasks))

    per_seed.sort(key=lambda r: int(r["seed"]))
    primary_summary, secondary_summary = _summarize_cohort(per_seed)
    canonical_og6 = eval_og6_canonical_fixed_split(D425Config()) if include_canonical_og6 else None

    lyap_viol_sum = sum(int(r["invariants"]["lyapunov_violations_total"]) for r in per_seed)
    lyap_sub_sum = sum(int(r["invariants"]["lyapunov_substeps_checked_total"]) for r in per_seed)
    max_orth_all = max(float(r["invariants"]["max_orth_err_all"]) for r in per_seed)
    max_ab_comm = max(float(r["invariants"]["abelian_max_commutator_fro"]) for r in per_seed)
    min_nonab_comm = min(float(r["invariants"]["nonabelian_min_commutator_fro"]) for r in per_seed)
    all_cc_mono = all(bool(r["invariants"]["all_coherence_capital_monotone"]) for r in per_seed)
    max_anchor_drift = max(float(r["invariants"]["og4_anchor_drift"]) for r in per_seed)
    max_iq_drift = max(float(r["invariants"]["og4_inter_query_drift"]) for r in per_seed)
    max_forgetting = max(float(r["invariants"]["og4_prior_forgetting"]) for r in per_seed)
    max_mdl_err = max(float(r["invariants"]["og4_mdl_telescoping_err"]) for r in per_seed)
    med_insert_ms = float(np.median([float(r["invariants"]["og4_median_insert_ms"]) for r in per_seed]))
    mean_npd_d2 = float(np.mean([float(r["invariants"]["og2_mean_npd_depth_d2"]) for r in per_seed]))
    mean_npd_d3 = float(np.mean([float(r["invariants"]["og2_mean_npd_depth_d3"]) for r in per_seed]))
    tot_og5_folds = sum(int(r["invariants"]["og5_npd_folds_triggered"]) for r in per_seed)

    # Full-cohort aggregate WikiText-2 test metrics (token-weighted across all chunks!)
    tot_wt2_eval = sum(int(r["OG5"]["n_eval_positions"]) for r in per_seed)
    def _wt2_wmean(arm_key: str, metric_key: str) -> float:
        return sum(float(r["OG5"][arm_key][metric_key]) * int(r["OG5"]["n_eval_positions"]) for r in per_seed) / float(tot_wt2_eval)

    wt2_agg = {
        "eval_split": per_seed[0]["OG5"]["eval_split"],
        "total_eval_positions": int(tot_wt2_eval),
        "intact_nll": round(_wt2_wmean("intact_gauge_npd_relax", "nll"), 6),
        "intact_ppl": round(math.exp(_wt2_wmean("intact_gauge_npd_relax", "nll")), 3),
        "intact_top1": round(_wt2_wmean("intact_gauge_npd_relax", "top1"), 6),
        "intact_top5": round(_wt2_wmean("intact_gauge_npd_relax", "top5"), 6),
        "intact_mrr": round(_wt2_wmean("intact_gauge_npd_relax", "mrr"), 6),
        "intact_matched_beta_nll": round(_wt2_wmean("intact_matched_beta", "nll"), 6),
        "intact_matched_beta_ppl": round(math.exp(_wt2_wmean("intact_matched_beta", "nll")), 3),
        "static_imm_nll": round(_wt2_wmean("static_immediate_atlas", "nll"), 6),
        "static_imm_ppl": round(math.exp(_wt2_wmean("static_immediate_atlas", "nll")), 3),
        "static_imm_top1": round(_wt2_wmean("static_immediate_atlas", "top1"), 6),
        "static_imm_top5": round(_wt2_wmean("static_immediate_atlas", "top5"), 6),
        "static_imm_mrr": round(_wt2_wmean("static_immediate_atlas", "mrr"), 6),
        "static_ema_nll": round(_wt2_wmean("static_ema_atlas", "nll"), 6),
        "static_ema_ppl": round(math.exp(_wt2_wmean("static_ema_atlas", "nll")), 3),
        "unigram_nll": round(_wt2_wmean("unigram_baseline", "nll"), 6),
        "unigram_ppl": round(math.exp(_wt2_wmean("unigram_baseline", "nll")), 3),
        "kn_bigram_nll": round(_wt2_wmean("classical_kn_bigram", "nll"), 6),
        "kn_bigram_ppl": round(math.exp(_wt2_wmean("classical_kn_bigram", "nll")), 3),
        "kn_trigram_nll": round(_wt2_wmean("classical_kn_trigram", "nll"), 6),
        "kn_trigram_ppl": round(math.exp(_wt2_wmean("classical_kn_trigram", "nll")), 3),
    }

    payload: dict[str, Any] = {
        "study_id": "d425_organ4_procrustes_gauge_npd",
        "cohort": cohort_name,
        "timestamp_utc": _utc_now_iso(),
        "wall_time_s": round(time.perf_counter() - t0, 3),
        "seeds": [int(s) for s in seeds],
        "n_seeds": len(seeds),
        "workers": int(workers),
        "dp_wilcoxon_unit_check": dp_wilcoxon_unit_check(),
        "aggregate_invariants": {
            "lyapunov_violations_total": int(lyap_viol_sum),
            "lyapunov_substeps_checked_total": int(lyap_sub_sum),
            "max_orth_err_all": float(f"{max_orth_all:.3e}"),
            "abelian_max_commutator_fro": float(f"{max_ab_comm:.3e}"),
            "nonabelian_min_commutator_fro": round(min_nonab_comm, 5),
            "all_coherence_capital_monotone": bool(all_cc_mono),
            "og4_max_anchor_drift": float(max_anchor_drift),
            "og4_max_inter_query_drift": float(f"{max_iq_drift:.3e}"),
            "og4_max_prior_forgetting": float(max_forgetting),
            "og4_max_mdl_telescoping_err": float(f"{max_mdl_err:.3e}"),
            "og4_median_insert_ms": round(med_insert_ms, 5),
            "og2_mean_npd_depth_d2": round(mean_npd_d2, 4),
            "og2_mean_npd_depth_d3": round(mean_npd_d3, 4),
            "og5_total_npd_folds_triggered": int(tot_og5_folds),
        },
        "og5_aggregate_wikitext2": wt2_agg,
        "og6_canonical_fixed_split": canonical_og6,
        "primary_summary": primary_summary,
        "secondary_summary": secondary_summary,
        "per_seed": per_seed,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Run d425 Organ 4 Compositional Engine study.")
    parser.add_argument("--dev", action="store_true", help="Run dev seeds [42501..42504] only.")
    parser.add_argument("--verify-py-pyo-dev", action="store_true", help="Verify python3 vs python3 -O parity on dev seed 42501.")
    parser.add_argument("--write-lock", "--lock", dest="write_lock", action="store_true", help="Write cryptographic PREREG_LOCK.json before fresh execution.")
    parser.add_argument("--verify-py-pyo", action="store_true", help="Verify python3 vs python3 -O parity on fresh seed 42511.")
    parser.add_argument("--single-seed", type=int, default=None, help="Run a single seed and print JSON to stdout.")
    parser.add_argument("--unit-checks", action="store_true", help="Include deterministic pillar unit checks on --single-seed.")
    parser.add_argument("--workers", type=int, default=2, help="Max worker processes (strictly capped at 2).")
    args = parser.parse_args()

    _require(1 <= int(args.workers) <= 2, f"Workers capped at <= 2, got {args.workers}")

    if args.single_seed is not None:
        s = int(args.single_seed)
        if s in FRESH_SEEDS:
            verify_prereg_lock()
        rec = evaluate_single_seed(s, D425Config(), run_unit_checks=bool(args.unit_checks))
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
            include_canonical_og6=False,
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
            "primary_means": {k: v["mean_diff"] for k, v in dev_res["primary_summary"].items()},
            "og5_aggregate_wikitext2": dev_res["og5_aggregate_wikitext2"],
            "py_pyo_parity_dev": parity_dev,
        }, indent=2))
        return 0

    # Confirmatory fresh execution (n = 20 fresh disjoint seeds 42511..42530)
    lock_ver = verify_prereg_lock()
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed: {disjoint}")
    _require(_count_bare_asserts() == 0, "Bare assert detected before confirmatory run!")

    fresh_res = run_cohort(
        FRESH_SEEDS,
        cohort_name="confirmatory_fresh_n20",
        workers=int(args.workers),
        out_path=_PKG_DIR / "results_d425.json",
        include_canonical_og6=True,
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
    (_PKG_DIR / "results_d425.json").write_text(json.dumps(fresh_res, indent=2) + "\n", encoding="utf-8")

    n_confirmed = sum(
        1
        for k, v in fresh_res["primary_summary"].items()
        if bool(v["direction_matched"]) and bool(v["holm"]["significant_at_0_05"])
    )
    print(json.dumps({
        "cohort": "confirmatory_fresh_n20",
        "verdict": f"{n_confirmed}/6 CONFIRMED",
        "wall_time_s": fresh_res["wall_time_s"],
        "prereg_verified": lock_ver["verified"],
        "aggregate_invariants": fresh_res["aggregate_invariants"],
        "primary_summary": {
            k: {
                "mean_diff": v["mean_diff"],
                "sd": v["sd_diff_ddof1"],
                "w_t_l": f"{v['wins']}/{v['ties']}/{v['losses']}",
                "wilcoxon_p": v["exact_wilcoxon_p_exact"],
                "holm_p": v["holm"]["holm_adj_p"],
                "sig": v["holm"]["significant_at_0_05"],
            }
            for k, v in fresh_res["primary_summary"].items()
        },
        "og5_aggregate_wikitext2": fresh_res["og5_aggregate_wikitext2"],
        "py_pyo_parity": parity_fresh,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
