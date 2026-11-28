"""
Stage 2 Dev Calibration & Determinism Runner (`run_d414_dev.py`).

Evaluates ONLY `DEV_SEEDS` ([14101, 14102, 14103, 14104, 14105]) across all 6
rungs (`WORLD-1`, `WORLD-2`, `THOUGHT-3`, `AGENCY-1`, `AGENCY-2`, `AGENCY-3`),
`C1` EP-exclusion invariants, AST zero-assert verification, and bit-exact
`python3` vs `python3 -O` (`py == pyO`) parity.

Zero AI, zero neural networks, zero bare `assert` statements.
"""
from __future__ import annotations

import argparse
import ast
from concurrent.futures import ProcessPoolExecutor
import datetime
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("ORGANISM_SPARSE", "0")
os.environ.setdefault("ORGANISM_NOISE_THREAD", "0")
os.environ.setdefault("ORGANISM_KERNEL", "exact")

_PKG_DIR = Path(__file__).resolve().parent
_CACHE_DIR = _PKG_DIR / ".numba_cache"
_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("NUMBA_CACHE_DIR", str(_CACHE_DIR))

if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d414_amoeba_engine import AmoebaConfig, _require  # noqa: E402
from d414_tasks import (  # noqa: E402
    DEV_SEEDS,
    PRIMARY_CONTRASTS,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _code_hashes() -> dict[str, str]:
    files = [
        "__init__.py",
        "d414_amoeba_engine.py",
        "d414_world.py",
        "d414_tasks.py",
        "check_seed_disjointness.py",
        "run_d414_dev.py",
    ]
    return {fn: _sha256_file(_PKG_DIR / fn) for fn in files if (_PKG_DIR / fn).exists()}


def _count_bare_asserts() -> int:
    total = 0
    for pf in sorted(_PKG_DIR.rglob("*.py")):
        tree = ast.parse(pf.read_text(encoding="utf-8"))
        total += sum(1 for n in ast.walk(tree) if isinstance(n, ast.Assert))
    return total


def _worker_eval(seed: int) -> dict[str, Any]:
    cfg = AmoebaConfig()
    return evaluate_single_seed(int(seed), cfg)


def _strip_runtime_keys(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {
            k: _strip_runtime_keys(v)
            for k, v in obj.items()
            if k not in ("runtime_seconds", "timestamp_utc", "python_optimize_flag")
        }
    if isinstance(obj, list):
        return [_strip_runtime_keys(x) for x in obj]
    return obj


def verify_py_pyo_parity(seed: int = 14101) -> dict[str, Any]:
    """Run identical seed under `python3` and `python3 -O` and verify SHA-256 parity."""
    script = str(Path(__file__).resolve())
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    env["NUMBA_NUM_THREADS"] = "1"
    env["VECLIB_MAXIMUM_THREADS"] = "1"

    p0 = subprocess.run(
        [sys.executable, script, "--single-seed", str(seed), "--stdout-json"],
        capture_output=True, text=True, check=True, env=env,
    )
    p1 = subprocess.run(
        [sys.executable, "-O", script, "--single-seed", str(seed), "--stdout-json"],
        capture_output=True, text=True, check=True, env=env,
    )
    raw0 = json.loads(p0.stdout)
    raw1 = json.loads(p1.stdout)
    _require(int(raw0.get("python_optimize_flag", -1)) == 0, "Expected optimize=0 for python3")
    _require(int(raw1.get("python_optimize_flag", -1)) == 1, "Expected optimize=1 for python3 -O")
    d0 = _strip_runtime_keys(raw0)
    d1 = _strip_runtime_keys(raw1)

    s0 = json.dumps(d0, sort_keys=True, separators=(",", ":"))
    s1 = json.dumps(d1, sort_keys=True, separators=(",", ":"))
    h0 = hashlib.sha256(s0.encode("utf-8")).hexdigest()
    h1 = hashlib.sha256(s1.encode("utf-8")).hexdigest()
    exact = (h0 == h1 and s0 == s1)
    _require(exact, f"python3 vs python3 -O parity mismatch: {h0} != {h1}")
    return {
        "seed": int(seed),
        "py_sha256": h0,
        "pyo_sha256": h1,
        "bit_exact": exact,
    }


def run_dev_suite(seeds: list[int], workers: int = 1, verify_parity: bool = False) -> dict[str, Any]:
    _require(1 <= workers <= 2, f"Local CPU worker cap is <= 2, got {workers}")
    _require(all(s in DEV_SEEDS for s in seeds), "run_d414_dev.py accepts ONLY DEV_SEEDS")
    t0 = time.monotonic()

    if workers == 1 or len(seeds) == 1:
        per_seed = [_worker_eval(s) for s in seeds]
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            per_seed = list(pool.map(_worker_eval, seeds))

    # C1 invariants & THOUGHT-3 language channel audit across all seeds
    max_refrac = max(r["c1_invariants"]["max_refrac_inh_during_ep"] for r in per_seed)
    max_onset = max(r["c1_invariants"]["max_onset_pulse_during_ep"] for r in per_seed)
    max_gate = max(r["c1_invariants"]["max_gate_during_ep"] for r in per_seed)
    max_c4_ep = max(r["c1_invariants"]["max_c4_delta_during_ep"] for r in per_seed)
    max_rel_err = max(r["c1_invariants"]["ep_grad_rel_err"] for r in per_seed)
    max_herm_err = max(r["c1_invariants"]["max_hermiticity_error"] for r in per_seed)
    c1_all_ok = bool(
        all(r["c1_invariants"]["ep_invariant_ok"] for r in per_seed)
        and max_refrac == 0.0
        and max_onset == 0.0
        and max_gate == 0.0
        and max_c4_ep == 0.0
        and max_rel_err <= 1e-12
        and max_herm_err <= 1e-12
    )
    max_lang = max(r["THOUGHT-3"]["language_channel_count"] for r in per_seed)
    n_asserts = _count_bare_asserts()

    summary: dict[str, Any] = {}
    if len(per_seed) >= 2:
        p_map: dict[str, float] = {}
        for cname, rung, direction in PRIMARY_CONTRASTS:
            vals = [float(r["contrasts"][cname]) for r in per_seed]
            st = summarize_paired_diffs(vals, expected_direction=direction)
            st["rung"] = rung
            summary[cname] = st
            p_map[cname] = st["exact_wilcoxon_p_two_sided"]
        holm = holm_bonferroni(p_map, alpha=0.05)
        for cname in holm:
            summary[cname]["holm"] = holm[cname]

    parity = verify_py_pyo_parity(seeds[0]) if verify_parity else None
    dt_sec = round(time.monotonic() - t0, 4)

    all_directional_ok = all(
        summary[cname]["direction_matched"] and summary[cname]["wins"] == len(per_seed)
        for cname, _, _ in PRIMARY_CONTRASTS
    ) if len(per_seed) >= 2 else True

    min_w1 = min(r["WORLD-1"]["min_seed_bundle_diff"] for r in per_seed)
    a1_vs_aa = float(sum(r["AGENCY-1"]["delta_vs_always_act"] for r in per_seed) / float(len(per_seed)))
    a1_vs_aw = float(sum(r["AGENCY-1"]["delta_vs_always_wait"] for r in per_seed) / float(len(per_seed)))
    a3_vs_wc0 = float(sum(r["AGENCY-3"]["delta_vs_wc_zero"] for r in per_seed) / float(len(per_seed)))
    a3_vs_el0 = float(sum(r["AGENCY-3"]["delta_vs_elig_zero"] for r in per_seed) / float(len(per_seed)))
    a2_alw_distinct = len({round(float(r["AGENCY-2"]["always_learn_viability"]), 6) for r in per_seed})
    a2_fix_distinct = len({round(float(r["AGENCY-2"]["fixed_replay_viability"]), 6) for r in per_seed})
    a2_distinct = len({
        (
            round(float(r["AGENCY-2"]["always_learn_viability"]), 6),
            round(float(r["AGENCY-2"]["fixed_replay_viability"]), 6),
        )
        for r in per_seed
    })
    a2_nondeg = (a2_distinct > 1) if len(per_seed) >= 2 else True
    a2_r7_sd_pos = (
        float(summary["R7_A2_vs_AlwaysLearn"]["sd_diff_ddof1"]) > 0.0
        and float(summary["R8_A2_vs_FixedReplay"]["sd_diff_ddof1"]) > 0.0
    ) if len(per_seed) >= 2 else True
    secondary_diagnostics = {
        "agency1_mean_vs_always_act": round(a1_vs_aa, 6),
        "agency1_mean_vs_always_wait": round(a1_vs_aw, 6),
        "agency3_mean_vs_wc_zero": round(a3_vs_wc0, 6),
        "agency3_mean_vs_elig_zero": round(a3_vs_el0, 6),
        "agency2_always_learn_distinct_count": int(a2_alw_distinct),
        "agency2_fixed_replay_distinct_count": int(a2_fix_distinct),
        "agency2_null_pair_distinct_count": int(a2_distinct),
        "agency2_nondegenerate_nulls": bool(a2_nondeg),
        "agency2_r7_sd_positive": bool(a2_r7_sd_pos),
        "secondary_all_ok": bool(
            a1_vs_aa > 0.0
            and a1_vs_aw > 0.0
            and a3_vs_wc0 > 0.0
            and a3_vs_el0 > 0.0
            and a2_nondeg
            and a2_r7_sd_pos
        ),
    }

    return {
        "study_id": "d414_resonant_amoeba_observatory",
        "phase": "dev_calibration",
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "python_optimize_flag": int(sys.flags.optimize),
        "dev_seeds": [int(s) for s in seeds],
        "code_sha256": _code_hashes(),
        "ast_count_bare_asserts": n_asserts,
        "c1_invariants": {
            "all_seeds_ok": c1_all_ok,
            "max_refrac_inh_during_ep": max_refrac,
            "max_onset_pulse_during_ep": max_onset,
            "max_gate_during_ep": max_gate,
            "max_c4_delta_during_ep": max_c4_ep,
            "max_ep_grad_rel_err": max_rel_err,
            "max_hermiticity_error": max_herm_err,
        },
        "thought3_max_language_channels": int(max_lang),
        "world1_min_seed_bundle_diff": float(min_w1),
        "all_directional_ok": bool(all_directional_ok),
        "secondary_diagnostics": secondary_diagnostics,
        "py_pyo_parity": parity,
        "summary": summary,
        "per_seed": per_seed,
        "runtime_seconds": dt_sec,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run d414 dev calibration suite.")
    parser.add_argument(
        "--out",
        type=str,
        default=str(_PKG_DIR / "artifacts" / "dev_results.json"),
        help="Output JSON path.",
    )
    parser.add_argument("--workers", type=int, default=2, help="Worker count (<= 2).")
    parser.add_argument("--single-seed", type=int, default=None, help="Run a single dev seed.")
    parser.add_argument("--stdout-json", action="store_true", help="Print full JSON to stdout without writing file.")
    parser.add_argument("--verify-py-pyo", action="store_true", help="Verify bit-exact python3 == python3 -O parity.")
    args = parser.parse_args()

    _require(1 <= args.workers <= 2, f"--workers must be in [1, 2], got {args.workers}")
    seeds = [int(args.single_seed)] if args.single_seed is not None else list(DEV_SEEDS)

    results = run_dev_suite(seeds, workers=args.workers, verify_parity=bool(args.verify_py_pyo))

    if args.stdout_json:
        print(json.dumps(results, sort_keys=True))
        return 0

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    # Compact console summary
    compact = {
        "dev_seeds": results["dev_seeds"],
        "ast_count_bare_asserts": results["ast_count_bare_asserts"],
        "c1_all_seeds_ok": results["c1_invariants"]["all_seeds_ok"],
        "thought3_max_language_channels": results["thought3_max_language_channels"],
        "world1_min_seed_bundle_diff": results["world1_min_seed_bundle_diff"],
        "all_directional_ok": results["all_directional_ok"],
        "secondary_diagnostics": results["secondary_diagnostics"],
        "py_pyo_bit_exact": results["py_pyo_parity"]["bit_exact"] if results["py_pyo_parity"] else None,
        "runtime_seconds": results["runtime_seconds"],
        "contrasts": {
            k: {
                "mean_diff": v["mean_diff"],
                "wins": v["wins"],
                "wilcoxon_p": v["exact_wilcoxon_p_two_sided"],
            }
            for k, v in results["summary"].items()
        },
    }
    print(json.dumps(compact, indent=2))

    ok = bool(
        results["ast_count_bare_asserts"] == 0
        and results["c1_invariants"]["all_seeds_ok"]
        and results["thought3_max_language_channels"] == 0
        and results["world1_min_seed_bundle_diff"] >= 0.05
        and results["all_directional_ok"]
        and results["secondary_diagnostics"]["secondary_all_ok"]
        and (True if not args.verify_py_pyo else bool(results["py_pyo_parity"]["bit_exact"]))
    )
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
