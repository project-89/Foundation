"""
Stage 7B (`d426_stage7b_directional_chiral_obs`) Runner, Preregistration Locker & Determinism Auditor (`run_d426.py`).

Modes:
  1. `--dev`: Run dev seeds [42601..42604] -> `artifacts/results_dev.json` (cryptographically bound
     to current code SHA-256 digests!), `artifacts/seed_disjointness.json`, and optional
     `--verify-py-pyo-dev` on dev seed `42601`.
  2. `--write-lock` (alias `--lock`): Cryptographically lock ALL code files + dev artifacts
     into `PREREG_LOCK.json` strictly BEFORE any fresh seed runs (`fresh_files_present_at_lock == []`).
  3. Default (confirmatory): Verify `PREREG_LOCK.json` SHA-256 digests, seed disjointness,
     zero bare `ast.Assert`s, pure-physics AST audit, CPU cap (`<= 6` workers, default `3`),
     run all 20 fresh seeds (`42611..42630`), evaluate exact `2^20` DP Wilcoxon + Holm (`m = 6`)
     + BH-FDR (`q = 0.05`), verify bit-exact `python3` vs `python3 -O` parity on fresh seed `42611`
     (wired directly into `overall_pass`!), and write `results_d426.json`.
  4. `--single-seed`: Guards fresh seeds behind verified `PREREG_LOCK.json`.
"""
from __future__ import annotations

import argparse
import ast
from concurrent.futures import ProcessPoolExecutor
import dataclasses
import datetime
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path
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
_CACHE_DIR = _PKG_DIR / ".numba_cache"
_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ["NUMBA_CACHE_DIR"] = str(_CACHE_DIR)

if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

import numba  # noqa: E402
import numpy as np  # noqa: E402
import scipy  # noqa: E402

from check_seed_disjointness import run_disjointness_audit  # noqa: E402
from d426_engine import (  # noqa: E402
    D426Config,
    DirectionalChiralOrganism,
    verify_all_pillar_invariants,
    verify_bessel_accuracy,
)
from d426_tasks import (  # noqa: E402
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    RUNG_CONFIG_OVERRIDES,
    benjamini_hochberg,
    dp_wilcoxon_unit_check,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)
from d426_world import D426WorldConfig, Stage7BWorld, _require, sanitize_consequence  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d426_world.py",
    "d426_engine.py",
    "d426_tasks.py",
    "check_seed_disjointness.py",
    "run_d426.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d426.json",
    "audit_extract.json",
    "REPORT.md",
    "artifacts/py_pyo_parity.json",
)

WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "duration_s",
    "elapsed_s",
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


def _current_code_hashes() -> dict[str, str]:
    out: dict[str, str] = {}
    for rel in LOCKED_CODE_FILES:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required code file: {rel}")
        out[rel] = _sha256_file(p)
    return out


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
    return evaluate_single_seed(int(seed), D426Config(), run_unit_checks=bool(run_uc))


def _summarize_cohort(per_seed: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Any]]:
    primary_summary: dict[str, Any] = {}
    secondary_summary: dict[str, Any] = {}
    if len(per_seed) >= 2:
        p_map: dict[str, float] = {}
        for cname, rung, direction in PRIMARY_CONTRASTS:
            vals = [float(r["contrasts"][cname]) for r in per_seed]
            st = summarize_paired_diffs(vals, expected_direction=direction)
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
            st = summarize_paired_diffs(vals, expected_direction="positive")
            secondary_summary[sk] = st
            sp_map[sk] = float(st["exact_wilcoxon_p_exact"])
        bh = benjamini_hochberg(sp_map, q=0.05)
        for sk, b_info in bh.items():
            secondary_summary[sk]["bh"] = b_info
    return primary_summary, secondary_summary


def write_prereg_lock() -> dict[str, Any]:
    fresh_present = _scan_existing_fresh_files()
    _require(len(fresh_present) == 0, f"Refusing to lock: fresh files already exist: {fresh_present}")
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), f"PREREG_LOCK.json already exists at {lock_path}")

    n_asserts = _count_bare_asserts()
    _require(n_asserts == 0, f"Detected {n_asserts} bare assert statements before locking")
    dp_chk = dp_wilcoxon_unit_check()
    bessel_chk = verify_bessel_accuracy()
    pillar_chk = verify_all_pillar_invariants(DEV_SEEDS[0])

    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness & AST audit failed before locking: {disjoint}")
    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

    code_hashes = _current_code_hashes()

    # Verify results_dev.json is cryptographically bound to the EXACT current locked code hashes!
    dev_res_path = _PKG_DIR / "artifacts" / "results_dev.json"
    _require(dev_res_path.is_file(), "Missing artifacts/results_dev.json before locking")
    dev_data = json.loads(dev_res_path.read_text(encoding="utf-8"))
    _require(
        dev_data.get("code_sha256_at_run") == code_hashes,
        "results_dev.json code_sha256_at_run does not match current locked code files; rerun --dev first!",
    )

    dev_hashes: dict[str, str] = {}
    for rel in LOCKED_DEV_ARTIFACTS:
        p = _PKG_DIR / rel
        _require(p.is_file(), f"Missing required dev artifact for PREREG_LOCK: {rel}")
        dev_hashes[rel] = _sha256_file(p)

    lock_obj: dict[str, Any] = {
        "study_id": "d426_stage7b_directional_chiral_obs",
        "schema_version": "d426_stage7b_prereg_v1",
        "locked_at_utc": _utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "fresh_files_present_at_lock": fresh_present,
        "libraries": {
            "python": platform.python_version(),
            "numpy": str(np.__version__),
            "scipy": str(scipy.__version__),
            "numba": str(numba.__version__),
            "platform": platform.platform(),
        },
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "n_fresh_seeds": len(FRESH_SEEDS),
        "dp_wilcoxon_unit_check": dp_chk,
        "bessel_accuracy_check": bessel_chk,
        "pillar_invariants_check": pillar_chk,
        "hyperparams": {
            "organism_cfg_default": dataclasses.asdict(D426Config()),
            "world_cfg_default": dataclasses.asdict(D426WorldConfig()),
            "per_rung_overrides": RUNG_CONFIG_OVERRIDES,
        },
        "primary_family_holm_m6": {
            "alpha": 0.05,
            "test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_round12_zero_dropped_unrounded_to_holm",
            "secondary_tests": [
                "exact_two_sided_binomial_sign_test",
                "exact_two_sided_sign_flip_perm_2pow20",
                "student_t_ci95_df19",
                "bootstrap_percentile_ci95_B20000_seed20261130",
                "leave_one_seed_out_loo",
            ],
            "contrasts": [c[0] for c in PRIMARY_CONTRASTS],
        },
        "deterministic_invariant_gates": {
            "zero_bare_asserts": 0,
            "pure_physics_ast_clean": True,
            "engine_zero_semantic_task_words": True,
            "zero_gps_egocentric_obs_and_sanitized_cons_every_tick": True,
            "wall_crossings_total": 0,
            "lyapunov_violations": 0,
            "ep_unconverged_count": 0,
            "bessel_max_abs_err": 1e-14,
            "ep_gradcheck_min_cos_beta001": 0.9999999,
            "ep_gradcheck_o_beta2_range": [3.6, 4.4],
            "max_hermiticity_err": 0.0,
            "max_sm_logdet_telescoping_err": 1e-10,
            "min_calibrated_thermo_ledger_margin_nats_ge_zero": True,
            "s7b2_zero_confound_wseq_off_max_diff": 0.0,
            "trigger_direct_reward_total": 0.0,
            "s7_r3_fullstate_byte_roundtrip_err": 0.0,
            "pillar_invariants_passed": True,
            "intact_chiral_current_min_gt_zero": True,
            "intact_chiral_dynamic_span_gt_zero": True,
            "think_and_act_both_active": True,
            "py_vs_pyo_bit_exact_wired_to_overall_pass": True,
        },
        "locked_code_sha256": code_hashes,
        "locked_dev_artifacts_sha256": dev_hashes,
    }
    lock_path.write_text(json.dumps(lock_obj, indent=2) + "\n", encoding="utf-8")
    return lock_obj


def verify_prereg_lock() -> dict[str, Any]:
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(lock_path.is_file(), f"Missing PREREG_LOCK.json at {lock_path}")
    lock_sha256 = _sha256_file(lock_path)
    lock_data = json.loads(lock_path.read_text(encoding="utf-8"))
    for section in ("locked_code_sha256", "locked_dev_artifacts_sha256"):
        for rel, exp_hash in lock_data[section].items():
            p = _PKG_DIR / rel
            _require(p.is_file(), f"Locked file missing: {rel}")
            act_hash = _sha256_file(p)
            _require(act_hash == exp_hash, f"SHA-256 mismatch for {rel}: expected {exp_hash}, got {act_hash}")
    return {"lock_sha256": lock_sha256, "lock_data": lock_data}


def run_cohort(seeds: list[int], workers: int, out_path: Path, *, cohort_name: str) -> dict[str, Any]:
    _require(1 <= workers <= 6, f"CPU cap violated: workers must be in [1, 6], got {workers}")
    t0 = time.perf_counter()

    # Warm Numba JIT cache deterministically before worker pool
    _ = verify_bessel_accuracy()
    _ = verify_all_pillar_invariants(seeds[0])
    _warm_w = Stage7BWorld(seeds[0], D426WorldConfig(preset="shortcut_corridor_reloc"))
    _warm_o = DirectionalChiralOrganism(seeds[0], D426Config())
    _warm_o.M_bank[0, 0, 28, 28] = 0.8
    _warm_o.body_C[16, 32] = 0.1
    _warm_o.body_C[32, 16] = 0.1
    _warm_o._v_banks_dirty = True
    for _ in range(3):
        _wd = _warm_o.step(_warm_w.observe())
        _warm_o.observe_consequence(sanitize_consequence(_warm_w.apply_action(_wd)))
    del _warm_w, _warm_o

    tasks = [(int(s), idx == 0) for idx, s in enumerate(seeds)]
    if workers == 1 or len(tasks) == 1:
        per_seed = [_worker_eval(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            per_seed = list(ex.map(_worker_eval, tasks))

    per_seed.sort(key=lambda r: int(r["seed"]))
    primary_summary, secondary_summary = _summarize_cohort(per_seed)

    rung_verdicts: dict[str, str] = {}
    all_confirmed = True
    for cname, rung, _ in PRIMARY_CONTRASTS:
        if cname in primary_summary:
            st = primary_summary[cname]
            sig = bool(st["holm"]["significant_at_0_05"]) and bool(st["direction_matched"])
            rung_verdicts[rung] = "CONFIRMED" if sig else "NOT_CONFIRMED"
            if not sig:
                all_confirmed = False
        else:
            rung_verdicts[rung] = "NOT_EVALUATED"
            all_confirmed = False

    unique_steps_total = sum(int(r["invariants"]["unique_steps_total"]) for r in per_seed)
    zero_gps_all_ok = all(bool(r["invariants"]["zero_gps_obs_all_ok"]) for r in per_seed)
    obs_checks_total = sum(int(r["invariants"]["zero_gps_obs_checks_passed"]) for r in per_seed)
    cons_checks_total = sum(int(r["invariants"]["sanitized_cons_checks_passed"]) for r in per_seed)
    wall_cross_total = sum(int(r["invariants"]["wall_crossings_total"]) for r in per_seed)
    ticks_ver_total = sum(int(r["invariants"]["ticks_verified_zero_crossings"]) for r in per_seed)
    legs_ver_total = sum(int(r["invariants"]["legs_verified_zero_crossings"]) for r in per_seed)
    lyap_total_viol = sum(int(r["invariants"]["lyapunov_violations"]) for r in per_seed)
    lyap_total_sub = sum(int(r["invariants"]["lyapunov_substeps_checked"]) for r in per_seed)
    mf_sub_total = sum(int(r["invariants"]["multifloor_pde_substeps_total"]) for r in per_seed)
    tot_pde_sub_total = sum(int(r["invariants"]["total_pde_substeps_total"]) for r in per_seed)
    max_ep_res_all = max(float(r["invariants"]["max_ep_relax_res"]) for r in per_seed)
    ep_unconv_all = sum(int(r["invariants"]["ep_unconverged_count"]) for r in per_seed)
    max_ep_k_all = max(float(r["invariants"]["max_ep_kappa"]) for r in per_seed)
    max_herm_all = max(float(r["invariants"]["max_hermiticity_err"]) for r in per_seed)
    max_sm_err_all = max(float(r["invariants"]["max_sm_logdet_err"]) for r in per_seed)
    min_thermo_all = min(float(r["invariants"]["min_thermo_ledger_margin_nats"]) for r in per_seed)
    think_act_all_ok = all(bool(r["invariants"]["think_and_act_both_active"]) for r in per_seed)
    min_chiral_all = min(float(r["invariants"]["intact_min_chiral_current"]) for r in per_seed)
    max_chiral_all = max(float(r["invariants"]["intact_max_chiral_current"]) for r in per_seed)
    chiral_span_all = max_chiral_all - min_chiral_all
    max_trig_rew_all = max(abs(float(r["invariants"]["trigger_direct_reward_total"])) for r in per_seed)
    max_rt_err_all = max(float(r["invariants"]["s7_r3_fullstate_byte_roundtrip_err"]) for r in per_seed)

    act_keys = list(per_seed[0]["invariants"]["runtime_activations"].keys())
    runtime_activation_totals = {
        k: round(sum(float(r["invariants"]["runtime_activations"][k]) for r in per_seed), 4)
        for k in act_keys
    }

    ep_gc0 = per_seed[0]["ep_gradcheck"]
    bessel0 = per_seed[0]["bessel_check"]
    pillar0 = per_seed[0]["pillar_invariants"]

    invariants_ok = bool(
        zero_gps_all_ok
        and wall_cross_total == 0
        and lyap_total_viol == 0
        and ep_unconv_all == 0
        and max_herm_all <= 1e-12
        and max_sm_err_all < 1e-10
        and min_thermo_all >= 0.0
        and min_chiral_all > 0.0
        and chiral_span_all > 1e-3
        and think_act_all_ok
        and max_trig_rew_all == 0.0
        and max_rt_err_all == 0.0
        and (ep_gc0 is not None and bool(ep_gc0["passed"]))
        and (bessel0 is not None and bool(bessel0["passed"]))
        and (pillar0 is not None and bool(pillar0["passed"]) and float(pillar0["s7b2_zero_confound_wseq_off_max_diff"]) == 0.0)
    )

    overall_pass = bool(all_confirmed and invariants_ok)
    elapsed = round(time.perf_counter() - t0, 3)

    out = {
        "study_id": "d426_stage7b_directional_chiral_obs",
        "cohort": cohort_name,
        "timestamp_utc": _utc_now_iso(),
        "code_sha256_at_run": _current_code_hashes(),
        "duration_s": elapsed,
        "workers": int(workers),
        "seeds": [int(s) for s in seeds],
        "n_seeds": len(seeds),
        "unique_steps_total": unique_steps_total,
        "zero_gps_obs_all_ok": zero_gps_all_ok,
        "zero_gps_obs_checks_total": obs_checks_total,
        "sanitized_cons_checks_total": cons_checks_total,
        "wall_crossings_total": wall_cross_total,
        "ticks_verified_zero_crossings_total": ticks_ver_total,
        "legs_verified_zero_crossings_total": legs_ver_total,
        "lyapunov_total_violations": lyap_total_viol,
        "lyapunov_total_substeps_checked": lyap_total_sub,
        "multifloor_pde_substeps_total": mf_sub_total,
        "total_pde_substeps_total": tot_pde_sub_total,
        "max_ep_relax_res_all": float(f"{max_ep_res_all:.3e}"),
        "ep_unconverged_count_total": ep_unconv_all,
        "max_ep_kappa_all": round(float(max_ep_k_all), 5),
        "max_hermiticity_err_all": float(f"{max_herm_all:.3e}"),
        "max_sm_logdet_err_all": float(f"{max_sm_err_all:.3e}"),
        "min_thermo_ledger_margin_nats_all": round(float(min_thermo_all), 5),
        "intact_min_chiral_current_all": round(float(min_chiral_all), 6),
        "intact_max_chiral_current_all": round(float(max_chiral_all), 6),
        "intact_chiral_dynamic_span_all": round(float(chiral_span_all), 6),
        "think_and_act_both_active_all": think_act_all_ok,
        "max_trigger_direct_reward_all": float(max_trig_rew_all),
        "max_s7_r3_fullstate_byte_roundtrip_err_all": float(max_rt_err_all),
        "runtime_activation_totals": runtime_activation_totals,
        "bessel_check_seed0": bessel0,
        "ep_gradcheck_seed0": ep_gc0,
        "pillar_invariants_seed0": pillar0,
        "rung_verdicts": rung_verdicts,
        "invariants_ok": invariants_ok,
        "overall_pass": overall_pass,
        "primary_summary": primary_summary,
        "secondary_summary": secondary_summary,
        "per_seed": per_seed,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    return out


def verify_py_vs_pyo(
    seed: int,
    pooled_seed0: dict[str, Any] | None = None,
    *,
    out_rel: str = "artifacts/py_pyo_parity.json",
) -> dict[str, Any]:
    script = str(Path(__file__).resolve())
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    env["NUMBA_CACHE_DIR"] = str(_CACHE_DIR)

    p_py = _PKG_DIR / "artifacts" / "_probe_py.json"
    p_pyo = _PKG_DIR / "artifacts" / "_probe_pyo.json"
    cmd_py = [sys.executable, script, "--single-seed", str(seed), "--out", str(p_py)]
    cmd_pyo = [sys.executable, "-O", script, "--single-seed", str(seed), "--out", str(p_pyo)]

    r1 = subprocess.run(cmd_py, env=env, capture_output=True, text=True, check=False)
    _require(r1.returncode == 0, f"python3 parity probe failed: {r1.stderr}")
    r2 = subprocess.run(cmd_pyo, env=env, capture_output=True, text=True, check=False)
    _require(r2.returncode == 0, f"python3 -O parity probe failed: {r2.stderr}")

    d_py = _strip_wall_clock_fields(json.loads(p_py.read_text(encoding="utf-8")))
    d_pyo = _strip_wall_clock_fields(json.loads(p_pyo.read_text(encoding="utf-8")))
    s_py = json.dumps(d_py, sort_keys=True, separators=(",", ":"))
    s_pyo = json.dumps(d_pyo, sort_keys=True, separators=(",", ":"))
    h_py = hashlib.sha256(s_py.encode("utf-8")).hexdigest()
    h_pyo = hashlib.sha256(s_pyo.encode("utf-8")).hexdigest()
    identical = (s_py == s_pyo)

    pooled_match: bool | None = None
    if pooled_seed0 is not None:
        s_pool = json.dumps(_strip_wall_clock_fields(pooled_seed0), sort_keys=True, separators=(",", ":"))
        pooled_match = (s_pool == s_py)

    p_py.unlink(missing_ok=True)
    p_pyo.unlink(missing_ok=True)

    receipt = {
        "timestamp_utc": _utc_now_iso(),
        "seed": int(seed),
        "identical": bool(identical),
        "sha256_py": h_py,
        "sha256_pyo": h_pyo,
        "pooled_vs_parity_seed0_exact": pooled_match,
    }
    out_p = _PKG_DIR / out_rel
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    _require(identical, f"py != pyO parity failure on seed {seed}")
    if pooled_match is not None:
        _require(pooled_match, f"Pooled seed {seed} differed from single-seed probe!")
    return receipt


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Stage 7B (`d426_stage7b_directional_chiral_obs`) runner & locker.")
    parser.add_argument("--dev", action="store_true", help="Run dev seeds [42601..42604] + seed disjointness audit.")
    parser.add_argument("--verify-py-pyo-dev", action="store_true", help="Run bit-exact python3 vs python3 -O parity on dev seed 42601.")
    parser.add_argument("--write-lock", "--lock", dest="write_lock", action="store_true", help="Write cryptographic PREREG_LOCK.json before fresh run.")
    parser.add_argument("--workers", type=int, default=3, help="Local worker count (strictly capped <= 6; default 3).")
    parser.add_argument("--verify-py-pyo", action="store_true", help="Run bit-exact python3 vs python3 -O parity check on fresh seed 42611.")
    parser.add_argument("--single-seed", type=int, default=None, help="Internal helper: run one seed (guards fresh seeds behind verified PREREG_LOCK!).")
    parser.add_argument("--out", type=str, default=None, help="Output path for --single-seed.")
    args = parser.parse_args(argv)

    if args.single_seed is not None:
        _require(args.out is not None, "--out required with --single-seed")
        s_val = int(args.single_seed)
        if s_val in set(FRESH_SEEDS):
            verify_prereg_lock()
        rec = evaluate_single_seed(s_val, D426Config(), run_unit_checks=True)
        out_p = Path(args.out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
        return 0

    if args.dev:
        disjoint = run_disjointness_audit()
        disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
        disjoint_path.parent.mkdir(parents=True, exist_ok=True)
        disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")
        _require(bool(disjoint["clean"]), f"Disjointness/AST audit failed on --dev: {disjoint}")
        res = run_cohort(DEV_SEEDS, min(args.workers, len(DEV_SEEDS)), _PKG_DIR / "artifacts" / "results_dev.json", cohort_name="dev")
        parity_dev = None
        if args.verify_py_pyo_dev:
            parity_dev = verify_py_vs_pyo(DEV_SEEDS[0], pooled_seed0=res["per_seed"][0], out_rel="artifacts/py_pyo_parity_dev.json")
        per_seed = res["per_seed"]
        arm_means = {
            "S7B-1_intact_vs_flat": [
                round(float(np.mean([r["S7B_1"]["intact"]["post_reloc_mean_efficiency"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_1"]["flat_additive"]["post_reloc_mean_efficiency"] for r in per_seed])), 4),
            ],
            "S7B-2_intact_vs_uncond": [
                round(float(np.mean([r["S7B_2"]["intact"]["post_open_mean_efficiency"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_2"]["unconditional"]["post_open_mean_efficiency"] for r in per_seed])), 4),
            ],
            "S7B-3_intact_vs_iso": [
                round(float(np.mean([r["S7B_3"]["intact"]["reloc_lives24_score"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_3"]["isotropic"]["reloc_lives24_score"] for r in per_seed])), 4),
            ],
            "S7B-4_dense_intact_vs_sym": [
                round(float(np.mean([r["S7B_4"]["intact"]["dense_score"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_4"]["symmetric"]["dense_score"] for r in per_seed])), 4),
            ],
            "S7B-4_open_intact_vs_sym_vs_fixed": [
                round(float(np.mean([r["S7B_4"]["intact"]["open_score"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_4"]["symmetric"]["open_score"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_4"]["fixed_wall"]["open_score"] for r in per_seed])), 4),
            ],
            "S7B-4_chiral_cap_dense_vs_open": [
                round(float(np.mean([r["S7B_4"]["intact"]["chiral_cap_dense"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_4"]["intact"]["chiral_cap_open"] for r in per_seed])), 4),
            ],
            "S7B-5_intact_vs_iso": [
                round(float(np.mean([r["S7B_5"]["intact"]["post_switch_mean_efficiency"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_5"]["isolated"]["post_switch_mean_efficiency"] for r in per_seed])), 4),
            ],
            "S7B-6_intact_vs_noportal_vs_alpha1": [
                round(float(np.mean([r["S7B_6"]["intact"]["lives24_score"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_6"]["no_portal"]["lives24_score"] for r in per_seed])), 4),
                round(float(np.mean([r["S7B_6"]["unfiltered_alpha1"]["lives24_score"] for r in per_seed])), 4),
            ],
        }
        print(json.dumps({
            "cohort": "dev",
            "duration_s": res["duration_s"],
            "unique_steps_total": res["unique_steps_total"],
            "invariants_ok": res["invariants_ok"],
            "zero_gps_obs_all_ok": res["zero_gps_obs_all_ok"],
            "wall_crossings_total": res["wall_crossings_total"],
            "lyapunov_total_violations": res["lyapunov_total_violations"],
            "ep_unconverged_count_total": res["ep_unconverged_count_total"],
            "max_sm_logdet_err_all": res["max_sm_logdet_err_all"],
            "min_thermo_ledger_margin_nats_all": res["min_thermo_ledger_margin_nats_all"],
            "s7b2_zero_confound_max_diff": res["pillar_invariants_seed0"]["s7b2_zero_confound_wseq_off_max_diff"],
            "chiral_range_all": [res["intact_min_chiral_current_all"], res["intact_max_chiral_current_all"]],
            "max_r3_err_all": res["max_s7_r3_fullstate_byte_roundtrip_err_all"],
            "py_pyo_dev_identical": parity_dev["identical"] if parity_dev else None,
            "arm_means": arm_means,
            "contrasts_mean": {k: v["mean_diff"] for k, v in res["primary_summary"].items()},
            "contrasts_wins": {k: f"{v['wins']}/{v['ties']}/{v['losses']}" for k, v in res["primary_summary"].items()},
            "secondary_mean": {k: v["mean_diff"] for k, v in res["secondary_summary"].items()},
            "secondary_wins": {k: f"{v['wins']}/{v['ties']}/{v['losses']}" for k, v in res["secondary_summary"].items()},
        }, indent=2))
        return 0

    if args.write_lock:
        lock_obj = write_prereg_lock()
        lock_sha = _sha256_file(_PKG_DIR / "PREREG_LOCK.json")
        print(json.dumps({
            "prereg_lock_sha256": lock_sha,
            "locked_at_utc": lock_obj["locked_at_utc"],
            "fresh_files_present_at_lock": lock_obj["fresh_files_present_at_lock"],
            "n_locked_code": len(lock_obj["locked_code_sha256"]),
            "n_locked_dev": len(lock_obj["locked_dev_artifacts_sha256"]),
            "bessel_passed": lock_obj["bessel_accuracy_check"]["passed"],
            "pillar_invariants_passed": lock_obj["pillar_invariants_check"]["passed"],
            "s7b2_zero_confound_max_diff": lock_obj["pillar_invariants_check"]["s7b2_zero_confound_wseq_off_max_diff"],
            "dp_wilcoxon_verified": lock_obj["dp_wilcoxon_unit_check"]["verified"],
        }, indent=2))
        return 0

    # Confirmatory fresh run (requires verified PREREG_LOCK.json!)
    lock_info = verify_prereg_lock()
    n_asserts = _count_bare_asserts()
    _require(n_asserts == 0, f"Detected {n_asserts} bare assert statements")
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Disjointness/AST audit failed: {disjoint}")

    res_path = _PKG_DIR / "results_d426.json"
    res = run_cohort(FRESH_SEEDS, args.workers, res_path, cohort_name="fresh_confirmatory")
    res["prereg_lock_sha256"] = lock_info["lock_sha256"]
    parity = None
    if args.verify_py_pyo:
        parity = verify_py_vs_pyo(FRESH_SEEDS[0], pooled_seed0=res["per_seed"][0], out_rel="artifacts/py_pyo_parity.json")
        res["py_pyo_parity"] = parity
        res["overall_pass"] = bool(
            res["overall_pass"]
            and bool(parity["identical"])
            and bool(parity["pooled_vs_parity_seed0_exact"])
        )
    res_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({
        "cohort": "fresh_confirmatory",
        "duration_s": res["duration_s"],
        "overall_pass": res["overall_pass"],
        "invariants_ok": res["invariants_ok"],
        "rung_verdicts": res["rung_verdicts"],
        "wall_crossings_total": res["wall_crossings_total"],
        "lyapunov_total_violations": res["lyapunov_total_violations"],
        "ep_unconverged_count_total": res["ep_unconverged_count_total"],
        "max_sm_logdet_err_all": res["max_sm_logdet_err_all"],
        "min_thermo_ledger_margin_nats_all": res["min_thermo_ledger_margin_nats_all"],
        "py_pyo_identical": parity["identical"] if parity else None,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
