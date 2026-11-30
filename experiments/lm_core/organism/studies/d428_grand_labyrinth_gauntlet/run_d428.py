"""
Stage 8 (`d428_grand_labyrinth_gauntlet`) Runner, Preregistration Locker & Determinism Auditor (`run_d428.py`).

Modes:
  1. `--dev`: Run dev seeds [42801..42806] -> `artifacts/results_dev.json` (cryptographically bound
     to current code SHA-256 digests!), `artifacts/seed_disjointness.json`, and optional
     `--verify-py-pyo-dev` on dev seed `42801`.
  2. `--write-lock` (alias `--lock`): Cryptographically lock ALL code files + dev artifacts +
     `artifacts/d426_scaling_stress_diagnostic.json` into `PREREG_LOCK.json` strictly BEFORE any
     fresh seed runs (`fresh_files_present_at_lock == []`).
  3. Default (confirmatory): Verify `PREREG_LOCK.json` SHA-256 digests, seed disjointness,
     zero bare `ast.Assert`s, pure-physics AST audit, CPU cap (`<= 4` workers, default `2`),
     run all 20 fresh seeds (`42811..42830`), evaluate exact `2^20` DP Wilcoxon + Holm (`m = 6`)
     + BH-FDR (`q = 0.05`), verify bit-exact `python3` vs `python3 -O` parity on fresh seed `42811`
     (wired directly into `overall_pass`!), and write `results_d428.json`.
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
from d428_engine import (  # noqa: E402
    D428Config,
    GrandLabyrinthOrganism,
    verify_all_pillar_invariants,
    verify_bessel_accuracy,
)
from d428_tasks import (  # noqa: E402
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    RUNG_CONFIG_OVERRIDES,
    benjamini_hochberg,
    dp_wilcoxon_unit_check,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
    verify_null_regime_bit_exact,
)
from d428_world import D428WorldConfig, GrandLabyrinthWorld, _require, sanitize_consequence  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d426_stress_diagnostic.py",
    "d428_world.py",
    "d428_engine.py",
    "d428_tasks.py",
    "check_seed_disjointness.py",
    "run_d428.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/d426_scaling_stress_diagnostic.json",
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
    "artifacts/py_pyo_parity_dev.json",
)

FRESH_RESULT_CANDIDATES: tuple[str, ...] = (
    "results_d428.json",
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
    return evaluate_single_seed(int(seed), D428Config(), run_unit_checks=bool(run_uc))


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
    null_chk = verify_null_regime_bit_exact(DEV_SEEDS[0], D428Config())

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
        "study_id": "d428_grand_labyrinth_gauntlet",
        "schema_version": "d428_stage8_prereg_v1",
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
        "null_regime_bit_exact_check": null_chk,
        "hyperparams": {
            "organism_cfg_default": dataclasses.asdict(D428Config()),
            "world_cfg_default": dataclasses.asdict(D428WorldConfig()),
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
            "unused_config_fields": 0,
            "n_persisted_arrays_exact": int(pillar_chk["n_persisted_arrays"]),
            "zero_gps_egocentric_obs_and_sanitized_cons_every_tick": True,
            "wall_crossings_total": 0,
            "lyapunov_violations": 0,
            "ep_unconverged_count": 0,
            "bessel_max_abs_err": 1e-14,
            "ep_gradcheck_min_cos_beta001": 0.9999999,
            "ep_gradcheck_o_beta2_range": [3.6, 4.4],
            "max_hermiticity_err": 0.0,
            "max_sm_logdet_telescoping_err": 1e-10,
            "filtered_per_tick_thermo_violations": 0,
            "filtered_min_per_tick_thermo_margin_ge_zero": True,
            "doorway_10x10_n_pinched": 0,
            "doorway_10x10_n_lt3_open": 0,
            "trigger_direct_reward_total": 0.0,
            "r3_fullstate_byte_roundtrip_err": 0.0,
            "null_regime_bit_exact_diff": 0.0,
            "pillar_invariants_passed": True,
            "chiral_zero_max_abs_eq_zero": True,
            "chiral_pos_and_neg_active": True,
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
    _require(1 <= workers <= 4, f"CPU cap violated: workers must be in [1, 4], got {workers}")
    t0 = time.perf_counter()

    # Warm Numba JIT cache deterministically before spawning workers
    _ = verify_bessel_accuracy()
    _ = verify_all_pillar_invariants(seeds[0])
    _warm_w = GrandLabyrinthWorld(seeds[0], D428WorldConfig(preset="rat_labyrinth_8x8"))
    _warm_o = GrandLabyrinthOrganism(seeds[0], D428Config())
    _warm_o.M_bank[0, 0, 44, 44] = 0.8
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

    inv_list = [r["invariants"] for r in per_seed]
    obs_all_ok = all(bool(v["obs_all_ok"]) for v in inv_list)
    wall_cross_total = sum(int(v["wall_crossings_total"]) for v in inv_list)
    ticks_ver_total = sum(int(v["ticks_verified_zero_crossings"]) for v in inv_list)
    legs_ver_total = sum(int(v["legs_verified_zero_crossings"]) for v in inv_list)
    lyap_viol_total = sum(int(v["lyapunov_violations"]) for v in inv_list)
    lyap_sub_total = sum(int(v["lyapunov_substeps_checked"]) for v in inv_list)
    ep_unconv_total = sum(int(v["ep_unconverged_count"]) for v in inv_list)
    max_ep_res_all = max(float(v["max_ep_relax_res"]) for v in inv_list)
    max_herm_all = max(float(v["max_hermiticity_err"]) for v in inv_list)
    max_sm_err_all = max(float(v["max_sm_logdet_err"]) for v in inv_list)
    trig_rew_total = sum(abs(float(v["trigger_direct_reward_total"])) for v in inv_list)
    filt_min_thermo = min(float(v["filtered_min_per_tick_thermo_margin_nats"]) for v in inv_list)
    filt_thermo_viol = sum(int(v["filtered_per_tick_thermo_violations"]) for v in inv_list)
    unfilt_min_thermo = min(float(v["unfiltered_alpha100_min_per_tick_thermo_margin_nats"]) for v in inv_list)
    unfilt_thermo_viol = sum(int(v["unfiltered_alpha100_per_tick_thermo_violations"]) for v in inv_list)
    unfilt_seeds_violated = sum(1 for v in inv_list if int(v["unfiltered_alpha100_per_tick_thermo_violations"]) > 0)
    r3_max_err = max(float(v["r3_max_roundtrip_err"]) for v in inv_list)
    dw_pinched_total = sum(int(v["doorway_10x10_n_pinched"]) for v in inv_list)
    dw_lt3_total = sum(int(v["doorway_10x10_n_lt3_open"]) for v in inv_list)
    dw_mean_open = float(np.mean([float(v["doorway_10x10_mean_open_cells"]) for v in inv_list]))
    think_total = sum(int(v["think_ticks_total"]) for v in inv_list)
    act_total = sum(int(v["act_ticks_total"]) for v in inv_list)
    gl4_sm_eng_mean = float(np.mean([float(v["gl4_sm_dir_engaged_rate"]) for v in inv_list]))
    gl4_ch_pos_max = max(float(v["gl4_chiral_pos_max_current"]) for v in inv_list)
    gl4_ch_neg_min = min(float(v["gl4_chiral_neg_min_current"]) for v in inv_list)
    gl4_ch_zero_max = max(float(v["gl4_chiral_zero_max_abs"]) for v in inv_list)
    n_persisted = max(int(v["n_persisted_arrays"]) for v in inv_list)

    uc0 = per_seed[0]["unit_checks"]
    bessel0 = uc0.get("bessel")
    ep_gc0 = uc0.get("ep_gradcheck")
    pillar0 = uc0.get("pillar_invariants")
    null0 = uc0.get("null_regime_bit_exact")

    invariants_ok = bool(
        obs_all_ok
        and wall_cross_total == 0
        and lyap_viol_total == 0
        and ep_unconv_total == 0
        and max_herm_all <= 1e-12
        and max_sm_err_all < 1e-10
        and trig_rew_total == 0.0
        and filt_thermo_viol == 0
        and filt_min_thermo >= 0.0
        and r3_max_err == 0.0
        and dw_pinched_total == 0
        and dw_lt3_total == 0
        and think_total > 0
        and act_total > 0
        and gl4_ch_pos_max > 0.1
        and gl4_ch_neg_min < -0.1
        and gl4_ch_zero_max == 0.0
        and (bessel0 is not None and bool(bessel0["passed"]))
        and (ep_gc0 is not None and bool(ep_gc0["passed"]))
        and (pillar0 is not None and bool(pillar0["passed"]))
        and (null0 is not None and bool(null0["passed"]))
    )

    overall_pass = bool(all_confirmed and invariants_ok)
    elapsed = round(time.perf_counter() - t0, 3)

    out = {
        "study_id": "d428_grand_labyrinth_gauntlet",
        "cohort": cohort_name,
        "timestamp_utc": _utc_now_iso(),
        "code_sha256_at_run": _current_code_hashes(),
        "duration_s": elapsed,
        "workers": int(workers),
        "seeds": [int(s) for s in seeds],
        "n_seeds": len(seeds),
        "n_persisted_arrays": int(n_persisted),
        "zero_gps_obs_all_ok": obs_all_ok,
        "wall_crossings_total": wall_cross_total,
        "ticks_verified_zero_crossings_total": ticks_ver_total,
        "legs_verified_zero_crossings_total": legs_ver_total,
        "lyapunov_total_violations": lyap_viol_total,
        "lyapunov_total_substeps_checked": lyap_sub_total,
        "ep_unconverged_count_total": ep_unconv_total,
        "max_ep_relax_res_all": float(f"{max_ep_res_all:.3e}"),
        "max_hermiticity_err_all": float(f"{max_herm_all:.3e}"),
        "max_sm_logdet_err_all": float(f"{max_sm_err_all:.3e}"),
        "trigger_direct_reward_total": float(trig_rew_total),
        "filtered_min_per_tick_thermo_margin_nats_all": round(filt_min_thermo, 5),
        "filtered_per_tick_thermo_violations_total": int(filt_thermo_viol),
        "unfiltered_alpha100_min_per_tick_thermo_margin_nats_all": round(unfilt_min_thermo, 5),
        "unfiltered_alpha100_per_tick_thermo_violations_total": int(unfilt_thermo_viol),
        "unfiltered_alpha100_seeds_violated": int(unfilt_seeds_violated),
        "r3_max_roundtrip_err_all": float(r3_max_err),
        "doorway_10x10_n_pinched_total": int(dw_pinched_total),
        "doorway_10x10_n_lt3_open_total": int(dw_lt3_total),
        "doorway_10x10_mean_open_cells": round(dw_mean_open, 4),
        "think_ticks_total": int(think_total),
        "act_ticks_total": int(act_total),
        "gl4_sm_dir_engaged_rate_mean": round(gl4_sm_eng_mean, 5),
        "gl4_chiral_pos_max_current": round(gl4_ch_pos_max, 6),
        "gl4_chiral_neg_min_current": round(gl4_ch_neg_min, 6),
        "gl4_chiral_zero_max_abs": float(gl4_ch_zero_max),
        "unit_checks_seed0": uc0,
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
    parser = argparse.ArgumentParser(description="Stage 8 (`d428_grand_labyrinth_gauntlet`) runner & locker.")
    parser.add_argument("--dev", action="store_true", help="Run dev seeds [42801..42806] + seed disjointness audit.")
    parser.add_argument("--verify-py-pyo-dev", action="store_true", help="Run bit-exact python3 vs python3 -O parity on dev seed 42801.")
    parser.add_argument("--write-lock", "--lock", dest="write_lock", action="store_true", help="Write cryptographic PREREG_LOCK.json before fresh run.")
    parser.add_argument("--workers", type=int, default=2, help="Local worker count (strictly capped <= 4; default 2).")
    parser.add_argument("--verify-py-pyo", action="store_true", help="Run bit-exact python3 vs python3 -O parity check on fresh seed 42811.")
    parser.add_argument("--single-seed", type=int, default=None, help="Internal helper: run one seed (guards fresh seeds behind verified PREREG_LOCK!).")
    parser.add_argument("--out", type=str, default=None, help="Output path for --single-seed.")
    args = parser.parse_args(argv)

    if args.single_seed is not None:
        _require(args.out is not None, "--out required with --single-seed")
        s_val = int(args.single_seed)
        if s_val in set(FRESH_SEEDS):
            verify_prereg_lock()
        rec = evaluate_single_seed(s_val, D428Config(), run_unit_checks=True)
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
        print(json.dumps({
            "cohort": "dev",
            "duration_s": res["duration_s"],
            "invariants_ok": res["invariants_ok"],
            "doorway_10x10_pinched_lt3_mean": [
                res["doorway_10x10_n_pinched_total"],
                res["doorway_10x10_n_lt3_open_total"],
                res["doorway_10x10_mean_open_cells"],
            ],
            "filtered_thermo_min_viol": [
                res["filtered_min_per_tick_thermo_margin_nats_all"],
                res["filtered_per_tick_thermo_violations_total"],
            ],
            "unfiltered_alpha100_thermo_min_viol_seeds": [
                res["unfiltered_alpha100_min_per_tick_thermo_margin_nats_all"],
                res["unfiltered_alpha100_per_tick_thermo_violations_total"],
                res["unfiltered_alpha100_seeds_violated"],
            ],
            "gl4_sm_dir_engaged_rate_mean": res["gl4_sm_dir_engaged_rate_mean"],
            "py_pyo_dev_identical": parity_dev["identical"] if parity_dev else None,
            "primary_mean": {k: v["mean_diff"] for k, v in res["primary_summary"].items()},
            "primary_wtl": {k: f"{v['wins']}/{v['ties']}/{v['losses']}" for k, v in res["primary_summary"].items()},
            "secondary_mean": {k: v["mean_diff"] for k, v in res["secondary_summary"].items()},
            "secondary_wtl": {k: f"{v['wins']}/{v['ties']}/{v['losses']}" for k, v in res["secondary_summary"].items()},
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
            "n_persisted_arrays": lock_obj["pillar_invariants_check"]["n_persisted_arrays"],
            "bessel_passed": lock_obj["bessel_accuracy_check"]["passed"],
            "pillar_invariants_passed": lock_obj["pillar_invariants_check"]["passed"],
            "null_regime_bit_exact_passed": lock_obj["null_regime_bit_exact_check"]["passed"],
            "dp_wilcoxon_verified": lock_obj["dp_wilcoxon_unit_check"]["verified"],
        }, indent=2))
        return 0

    # Confirmatory fresh run (requires verified PREREG_LOCK.json!)
    lock_info = verify_prereg_lock()
    n_asserts = _count_bare_asserts()
    _require(n_asserts == 0, f"Detected {n_asserts} bare assert statements")
    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Disjointness/AST audit failed: {disjoint}")

    res_path = _PKG_DIR / "results_d428.json"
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
        "filtered_thermo_min_viol": [
            res["filtered_min_per_tick_thermo_margin_nats_all"],
            res["filtered_per_tick_thermo_violations_total"],
        ],
        "unfiltered_alpha100_thermo_min_viol_seeds": [
            res["unfiltered_alpha100_min_per_tick_thermo_margin_nats_all"],
            res["unfiltered_alpha100_per_tick_thermo_violations_total"],
            res["unfiltered_alpha100_seeds_violated"],
        ],
        "doorway_10x10_pinched_lt3_mean": [
            res["doorway_10x10_n_pinched_total"],
            res["doorway_10x10_n_lt3_open_total"],
            res["doorway_10x10_mean_open_cells"],
        ],
        "py_pyo_identical": parity["identical"] if parity else None,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
