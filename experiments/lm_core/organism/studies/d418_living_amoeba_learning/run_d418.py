"""
Stage 4 Runner, Preregistration Locker, and Determinism Auditor (`run_d418.py`).

Modes:
  1. `--dev`: Run dev seeds [41801, 41802, 41803] -> `artifacts/results_dev.json`
     and `artifacts/seed_disjointness.json`.
  2. `--lock`: Cryptographically lock ALL execution scripts + `generate_report.py`
     + dev artifacts into `PREREG_LOCK.json` strictly BEFORE any fresh seed runs
     (refuses to lock if `results_d418.json` already exists!).
  3. Default (confirmatory): Verify `PREREG_LOCK.json` SHA-256 digests, seed
     disjointness, zero bare `ast.Assert`s, CPU cap (`1 <= workers <= 2`), run all
     20 fresh seeds (`41811..41830`), evaluate exact `2^20` DP Wilcoxon +
     Holm-Bonferroni (`m = 5`) + secondary BH-FDR + sign/permutation/bootstrap/LOO,
     and verify bit-exact `python3` vs `python3 -O` (`py == pyO`) parity on fresh
     seed `41811` (`--verify-py-pyo`).

Zero AI, zero neural networks, zero bare `assert` statements.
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
    "ORGANISM_SPARSE": "0",
    "ORGANISM_NOISE_THREAD": "0",
    "ORGANISM_KERNEL": "exact",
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
from d418_engine import D418Config, _require  # noqa: E402
from d418_tasks import (  # noqa: E402
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    benjamini_hochberg,
    dp_wilcoxon_unit_check,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)
from d418_world import D418WorldConfig  # noqa: E402

LOCKED_CODE_FILES: tuple[str, ...] = (
    "__init__.py",
    "d418_engine.py",
    "d418_world.py",
    "d418_tasks.py",
    "check_seed_disjointness.py",
    "run_d418.py",
    "generate_report.py",
)

LOCKED_DEV_ARTIFACTS: tuple[str, ...] = (
    "artifacts/results_dev.json",
    "artifacts/seed_disjointness.json",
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


def _count_bare_asserts() -> int:
    total = 0
    for pf in sorted(_PKG_DIR.rglob("*.py")):
        tree = ast.parse(pf.read_text(encoding="utf-8"))
        total += sum(1 for node in ast.walk(tree) if isinstance(node, ast.Assert))
    return total


def _strip_wall_clock_fields(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {k: _strip_wall_clock_fields(v) for k, v in obj.items() if k not in WALL_CLOCK_KEYS}
    if isinstance(obj, list):
        return [_strip_wall_clock_fields(v) for v in obj]
    return obj


def _worker_eval(args_pair: tuple[int, bool]) -> dict[str, Any]:
    seed, run_gc = args_pair
    return evaluate_single_seed(int(seed), D418Config(), run_gradcheck=bool(run_gc))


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
            p_map[cname] = float(st["exact_wilcoxon_p_two_sided"])
        holm = holm_bonferroni(p_map, alpha=0.05)
        for cname, h_info in holm.items():
            primary_summary[cname]["holm"] = h_info

        sec_keys = list(per_seed[0]["secondary_contrasts"].keys())
        sp_map: dict[str, float] = {}
        for sk in sec_keys:
            vals = [float(r["secondary_contrasts"][sk]) for r in per_seed]
            st = summarize_paired_diffs(vals, expected_direction="positive")
            secondary_summary[sk] = st
            sp_map[sk] = float(st["exact_wilcoxon_p_two_sided"])
        bh = benjamini_hochberg(sp_map, q=0.05)
        for sk, b_info in bh.items():
            secondary_summary[sk]["bh"] = b_info
    return primary_summary, secondary_summary


def write_prereg_lock() -> dict[str, Any]:
    """Cryptographically lock execution scripts + generate_report.py + dev receipts BEFORE fresh run."""
    fresh_path = _PKG_DIR / "results_d418.json"
    _require(not fresh_path.exists(), f"Refusing to lock: fresh results already exist at {fresh_path}")
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(not lock_path.exists(), f"PREREG_LOCK.json already exists at {lock_path}")

    n_asserts = _count_bare_asserts()
    _require(n_asserts == 0, f"Detected {n_asserts} bare assert statements before locking")
    dp_chk = dp_wilcoxon_unit_check()

    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), f"Seed disjointness audit failed before locking: {disjoint}")
    disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
    disjoint_path.parent.mkdir(parents=True, exist_ok=True)
    disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")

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
        "study_id": "d418_living_amoeba_learning",
        "schema_version": "d418_stage4_prereg_v1",
        "locked_at_utc": _utc_now_iso(),
        "sys_flags_optimize": int(sys.flags.optimize),
        "fresh_files_present_at_lock": [],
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
        "hyperparams": {
            "amoeba_cfg": dataclasses.asdict(D418Config()),
            "world_cfg_default": dataclasses.asdict(D418WorldConfig()),
        },
        "primary_family_holm_m5": {
            "alpha": 0.05,
            "test": "exact_two_sided_2pow20_dp_wilcoxon_signed_rank_round12_zero_dropped",
            "secondary_tests": [
                "exact_two_sided_binomial_sign_test",
                "exact_two_sided_sign_flip_perm_2pow20",
                "student_t_ci95_df19",
                "bootstrap_percentile_ci95_B20000_seed20261128",
                "leave_one_seed_out_loo",
            ],
            "contrasts": [c[0] for c in PRIMARY_CONTRASTS],
        },
        "deterministic_invariant_gates": {
            "zero_bare_asserts": 0,
            "py_vs_pyo_bit_exact": True,
            "tabula_rasa_color_perm_diff": 0.0,
            "ep_gradcheck_min_cos": 0.9999,
            "ep_gradcheck_o_beta2_range": [3.5, 4.5],
            "max_refrac_inh_during_ep": 0.0,
            "max_onset_pulse_during_ep": 0.0,
            "max_gate_during_ep": 0.0,
            "max_c4_delta_during_ep": 0.0,
            "max_ep_grad_rel_err": 1e-12,
            "max_hermiticity_error": 1e-12,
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
    _require(lock_data.get("study_id") == "d418_living_amoeba_learning", "study_id mismatch")
    _require(lock_data.get("dev_seeds") == DEV_SEEDS, "dev_seeds mismatch")
    _require(lock_data.get("fresh_seeds") == FRESH_SEEDS, "fresh_seeds mismatch")

    for section_key in ("locked_code_sha256", "locked_dev_artifacts_sha256"):
        sec = lock_data.get(section_key, {})
        _require(isinstance(sec, dict) and len(sec) > 0, f"Empty {section_key}")
        for rel, expected_h in sec.items():
            p = _PKG_DIR / rel
            _require(p.is_file(), f"Locked file missing: {rel}")
            actual_h = _sha256_file(p)
            _require(actual_h == expected_h, f"Locked SHA-256 mismatch for {rel}: {actual_h} != {expected_h}")

    disjoint = run_disjointness_audit()
    _require(bool(disjoint["clean"]), "Seed disjointness audit failed during preflight")
    n_asserts = _count_bare_asserts()
    _require(n_asserts == 0, f"Detected {n_asserts} bare assert statements")
    dp_chk = dp_wilcoxon_unit_check()
    return {
        "prereg_lock_sha256": lock_sha256,
        "prereg_lock_verified": True,
        "seed_disjointness_clean": True,
        "ast_count_bare_asserts": n_asserts,
        "dp_wilcoxon_unit_check": dp_chk,
    }


def verify_py_pyo_parity(
    parity_seed: int,
    prereg_lock_sha256: str,
    pooled_seed0_per_seed: dict[str, Any] | None = None,
) -> dict[str, Any]:
    t0 = time.monotonic()
    script = str(Path(__file__).resolve())
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    env["NUMBA_CACHE_DIR"] = str(_CACHE_DIR)

    cmd_args = [script, "--single-seed", str(int(parity_seed)), "--workers", "1", "--parity-probe"]
    p0 = subprocess.run([sys.executable, *cmd_args], capture_output=True, text=True, env=env)
    p1 = subprocess.run([sys.executable, "-O", *cmd_args], capture_output=True, text=True, env=env)
    _require(p0.returncode == 0, f"python3 parity probe failed: {p0.stderr}")
    _require(p1.returncode == 0, f"python3 -O parity probe failed: {p1.stderr}")

    wrap0 = json.loads(p0.stdout)
    wrap1 = json.loads(p1.stdout)
    _require(int(wrap0.get("python_optimize_flag", -1)) == 0, "Expected optimize=0 for python3")
    _require(int(wrap1.get("python_optimize_flag", -1)) == 1, "Expected optimize=1 for python3 -O")

    d0 = _strip_wall_clock_fields(wrap0["payload"])
    d1 = _strip_wall_clock_fields(wrap1["payload"])
    s0 = json.dumps(d0, sort_keys=True, separators=(",", ":"))
    s1 = json.dumps(d1, sort_keys=True, separators=(",", ":"))
    h0 = hashlib.sha256(s0.encode("utf-8")).hexdigest()
    h1 = hashlib.sha256(s1.encode("utf-8")).hexdigest()
    exact = bool(h0 == h1 and s0 == s1)
    _require(exact, f"py vs pyO mismatch: {h0} != {h1}")

    pooled_exact: bool | None = None
    if pooled_seed0_per_seed is not None:
        ps0 = json.dumps(_strip_wall_clock_fields(pooled_seed0_per_seed), sort_keys=True, separators=(",", ":"))
        pr0 = json.dumps(_strip_wall_clock_fields(wrap0["payload"]["per_seed"][0]), sort_keys=True, separators=(",", ":"))
        pooled_exact = bool(ps0 == pr0)
        _require(pooled_exact, "Pooled run seed0 does not match parity probe seed0")

    return {
        "study_id": "d418_living_amoeba_learning",
        "seed": int(parity_seed),
        "py_exit": int(p0.returncode),
        "pyO_exit": int(p1.returncode),
        "py_optimize_flag": int(wrap0["python_optimize_flag"]),
        "pyo_optimize_flag": int(wrap1["python_optimize_flag"]),
        "py_sha256": h0,
        "pyo_sha256": h1,
        "identical": exact,
        "pooled_vs_parity_seed0_exact": pooled_exact,
        "ok": exact and (True if pooled_exact is None else pooled_exact),
        "prereg_lock_sha256": prereg_lock_sha256,
        "timestamp_utc": _utc_now_iso(),
        "duration_s": round(time.monotonic() - t0, 4),
    }


def run_suite(
    seeds: list[int],
    workers: int,
    *,
    phase: str,
    preflight: dict[str, Any] | None = None,
    verify_parity: bool = False,
) -> dict[str, Any]:
    _require(not isinstance(workers, bool) and isinstance(workers, int) and 1 <= workers <= 2, f"Worker cap is [1, 2], got {workers}")
    _require(len(seeds) >= 1 and len(set(seeds)) == len(seeds), "Seeds must be non-empty and unique")
    t0 = time.monotonic()

    tasks = [(int(s), idx == 0) for idx, s in enumerate(seeds)]
    if workers == 1 or len(tasks) == 1:
        per_seed = [_worker_eval(item) for item in tasks]
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            per_seed = list(pool.map(_worker_eval, tasks))

    primary_summary, secondary_summary = _summarize_cohort(per_seed)

    tabula_ok = all(bool(r["tabula_rasa"]["tabula_rasa_verified"]) for r in per_seed)
    c1_ok = all(bool(r["c1_invariants"]["ep_invariant_ok"]) for r in per_seed)
    nonling_ok = all(bool(r["L1"]["non_linguistic"].get("verified")) for r in per_seed)
    gc0 = per_seed[0].get("ep_gradcheck")
    gc_ok = bool(gc0 is not None and gc0.get("passed"))

    verdicts: dict[str, dict[str, Any]] = {}
    all_confirmed = True
    if len(per_seed) >= 2:
        for cname, rung, _ in PRIMARY_CONTRASTS:
            st = primary_summary[cname]
            confirmed = bool(st["direction_matched"] and st["holm"]["significant_at_0_05"])
            if not confirmed:
                all_confirmed = False
            verdicts[rung] = {
                "contrast": cname,
                "confirmed": confirmed,
                "status": "CONFIRMED" if confirmed else "NOT_CONFIRMED",
                "mean_diff": st["mean_diff"],
                "wins": st["wins"],
                "exact_wilcoxon_p": st["exact_wilcoxon_p_two_sided"],
                "holm_adj_p": st["holm"]["holm_adj_p"],
            }
    else:
        all_confirmed = False

    parity = None
    if verify_parity and preflight is not None:
        parity = verify_py_pyo_parity(seeds[0], preflight["prereg_lock_sha256"], pooled_seed0_per_seed=per_seed[0])

    is_full_fresh = (list(seeds) == list(FRESH_SEEDS))
    overall_pass = bool(
        is_full_fresh
        and preflight is not None
        and preflight["prereg_lock_verified"]
        and preflight["seed_disjointness_clean"]
        and tabula_ok
        and c1_ok
        and nonling_ok
        and gc_ok
        and all_confirmed
        and (True if parity is None else bool(parity["ok"]))
    )

    return {
        "study_id": "d418_living_amoeba_learning",
        "phase": phase,
        "timestamp_utc": _utc_now_iso(),
        "duration_s": round(time.monotonic() - t0, 4),
        "workers": int(workers),
        "thread_env": {k: os.environ[k] for k in (
            "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
            "NUMBA_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
        )},
        "seeds": [int(s) for s in seeds],
        "n_seeds": len(seeds),
        "is_full_confirmatory": is_full_fresh,
        "prereg_lock_sha256": (preflight["prereg_lock_sha256"] if preflight else None),
        "prereg_lock_verified": (bool(preflight["prereg_lock_verified"]) if preflight else False),
        "tabula_rasa_all_ok": tabula_ok,
        "c1_all_seeds_ok": c1_ok,
        "non_linguistic_all_ok": nonling_ok,
        "ep_gradcheck_seed0_ok": gc_ok,
        "ep_gradcheck_seed0": gc0,
        "primary_summary": primary_summary,
        "secondary_summary": secondary_summary,
        "rung_verdicts": verdicts,
        "py_pyo_parity": parity,
        "overall_pass": overall_pass,
        "per_seed": per_seed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run d418 Living Amoeba Learning dev, lock, or confirmatory suite.")
    parser.add_argument("--dev", action="store_true", help="Run dev seeds [41801..41803] and write artifacts/results_dev.json.")
    parser.add_argument("--lock", action="store_true", help="Write PREREG_LOCK.json before running fresh seeds.")
    parser.add_argument("--workers", type=int, default=2, help="Local CPU worker cap (1 <= workers <= 2).")
    parser.add_argument("--single-seed", type=int, default=None, help="Run a single seed (for parity probe).")
    parser.add_argument("--verify-py-pyo", action="store_true", help="Verify python3 vs python3 -O parity on fresh seed[0].")
    parser.add_argument("--parity-probe", action="store_true", help="Internal parity probe emitting JSON to stdout.")
    parser.add_argument("--out", type=str, default=None, help="Optional custom output JSON path.")
    args = parser.parse_args()

    if isinstance(args.workers, bool) or not (1 <= args.workers <= 2):
        print(f"Error: --workers must be in [1, 2], got {args.workers}", file=sys.stderr)
        return 2

    if args.dev:
        disjoint = run_disjointness_audit()
        disjoint_path = _PKG_DIR / "artifacts" / "seed_disjointness.json"
        disjoint_path.parent.mkdir(parents=True, exist_ok=True)
        disjoint_path.write_text(json.dumps(disjoint, indent=2) + "\n", encoding="utf-8")
        res = run_suite(list(DEV_SEEDS), workers=args.workers, phase="stage4_dev")
        out_path = Path(args.out) if args.out else (_PKG_DIR / "artifacts" / "results_dev.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({
            "phase": res["phase"],
            "n_seeds": res["n_seeds"],
            "duration_s": res["duration_s"],
            "tabula_rasa_all_ok": res["tabula_rasa_all_ok"],
            "c1_all_seeds_ok": res["c1_all_seeds_ok"],
            "non_linguistic_all_ok": res["non_linguistic_all_ok"],
            "ep_gradcheck_seed0_ok": res["ep_gradcheck_seed0_ok"],
            "primary_means": {k: v["mean_diff"] for k, v in res["primary_summary"].items()},
            "primary_wins": {k: v["wins"] for k, v in res["primary_summary"].items()},
        }, indent=2))
        return 0

    if args.lock:
        lock_obj = write_prereg_lock()
        print(json.dumps({
            "locked": True,
            "locked_at_utc": lock_obj["locked_at_utc"],
            "n_locked_code": len(lock_obj["locked_code_sha256"]),
            "n_locked_dev": len(lock_obj["locked_dev_artifacts_sha256"]),
            "prereg_lock_sha256": _sha256_file(_PKG_DIR / "PREREG_LOCK.json"),
        }, indent=2))
        return 0

    preflight = verify_prereg_lock()

    if args.parity_probe:
        _require(args.single_seed is not None, "--parity-probe requires --single-seed")
        res = run_suite([int(args.single_seed)], workers=1, phase="stage4_parity_probe", preflight=preflight)
        print(json.dumps({"python_optimize_flag": int(sys.flags.optimize), "payload": res}, sort_keys=True))
        return 0

    seeds = [int(args.single_seed)] if args.single_seed is not None else list(FRESH_SEEDS)
    out_path = Path(args.out) if args.out else (_PKG_DIR / "results_d418.json")
    _require(not out_path.exists(), f"Refusing to overwrite existing confirmatory results at {out_path}")

    res = run_suite(
        seeds,
        workers=args.workers,
        phase="stage4_confirmatory" if len(seeds) == len(FRESH_SEEDS) else "stage4_subset",
        preflight=preflight,
        verify_parity=bool(args.verify_py_pyo),
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")

    if res["py_pyo_parity"] is not None:
        parity_path = _PKG_DIR / "artifacts" / "py_pyo_parity.json"
        parity_path.parent.mkdir(parents=True, exist_ok=True)
        parity_path.write_text(json.dumps(res["py_pyo_parity"], indent=2) + "\n", encoding="utf-8")

    compact = {
        "phase": res["phase"],
        "n_seeds": res["n_seeds"],
        "duration_s": res["duration_s"],
        "prereg_lock_sha256": res["prereg_lock_sha256"],
        "tabula_rasa_all_ok": res["tabula_rasa_all_ok"],
        "c1_all_seeds_ok": res["c1_all_seeds_ok"],
        "ep_gradcheck_seed0_ok": res["ep_gradcheck_seed0_ok"],
        "py_pyo_identical": (res["py_pyo_parity"]["identical"] if res["py_pyo_parity"] else None),
        "rung_verdicts": {k: v["status"] for k, v in res["rung_verdicts"].items()},
        "overall_pass": res["overall_pass"],
        "contrasts": {
            cname: {
                "mean_diff": st["mean_diff"],
                "wins": st["wins"],
                "wilcoxon_p": st["exact_wilcoxon_p_two_sided"],
                "holm_adj_p": st["holm"]["holm_adj_p"],
                "holm_sig": st["holm"]["significant_at_0_05"],
            }
            for cname, st in res["primary_summary"].items()
        },
    }
    print(json.dumps(compact, indent=2))
    return 0 if (res["overall_pass"] if res["is_full_confirmatory"] else True) else 1


if __name__ == "__main__":
    raise SystemExit(main())
