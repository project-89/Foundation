"""
Stage 2 Confirmatory Runner & Determinism Auditor (`run_d414.py`).

Executes the preregistered Stage 2 confirmatory cohort (`FRESH_SEEDS = 3001..3020`,
`n = 20` independent seeds) across all 6 rungs (`WORLD-1`, `WORLD-2`, `THOUGHT-3`,
`AGENCY-1`, `AGENCY-2`, `AGENCY-3`), verifying:
  1. `PREREG_LOCK.json` cryptographic integrity (all 9 locked files + metadata).
  2. In-memory seed disjointness and zero-bare-assert AST audit (`check_seed_disjointness`).
  3. Single-threaded numerical pinning (`OMP/OPENBLAS/MKL/NUMBA/VECLIB = 1`) and
     local CPU worker cap (`1 <= workers <= 2`).
  4. `C1` EP-exclusion invariants and `THOUGHT-3` zero-language-channel invariants.
  5. Exact nonparametric inference (DP Wilcoxon signed-rank, Holm-Bonferroni `m = 10`,
     exact binomial sign test, exact `2^n` sign-flip permutation test, Student-t CI,
     deterministic percentile bootstrap `B = 20000`, LOO robustness).
  6. Deterministic `python3` vs `python3 -O` (`py == pyO`) parity (`--verify-py-pyo`).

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

from check_seed_disjointness import run_disjointness_audit  # noqa: E402
from d414_amoeba_engine import AmoebaConfig, _require  # noqa: E402
from d414_tasks import (  # noqa: E402
    DEV_SEEDS,
    FRESH_SEEDS,
    PRIMARY_CONTRASTS,
    evaluate_single_seed,
    holm_bonferroni,
    summarize_paired_diffs,
)

ALL_RUNGS: tuple[str, ...] = (
    "WORLD-1",
    "WORLD-2",
    "THOUGHT-3",
    "AGENCY-1",
    "AGENCY-2",
    "AGENCY-3",
)
WALL_CLOCK_KEYS: frozenset[str] = frozenset({
    "duration_s",
    "elapsed_s",
    "timestamp",
    "wall_time_s",
    "created_at",
    "utc",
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


def _code_hashes() -> dict[str, str]:
    files = (
        "__init__.py",
        "d414_amoeba_engine.py",
        "d414_world.py",
        "d414_tasks.py",
        "check_seed_disjointness.py",
        "run_d414_dev.py",
        "run_d414.py",
        "PREREGISTRATION.md",
    )
    return {fn: _sha256_file(_PKG_DIR / fn) for fn in files if (_PKG_DIR / fn).exists()}


def _strip_wall_clock_fields(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {
            k: _strip_wall_clock_fields(v)
            for k, v in obj.items()
            if k not in WALL_CLOCK_KEYS
        }
    if isinstance(obj, list):
        return [_strip_wall_clock_fields(v) for v in obj]
    return obj


def _worker_eval(seed: int) -> dict[str, Any]:
    cfg = AmoebaConfig()
    return evaluate_single_seed(int(seed), cfg)


def verify_preflight(
    out_path: Path | None = None,
    parity_out_path: Path | None = None,
    allow_overwrite_confirmatory: bool = False,
) -> dict[str, Any]:
    """Verify PREREG_LOCK.json hashes, protected-path immutability, and seed disjointness."""
    lock_path = _PKG_DIR / "PREREG_LOCK.json"
    _require(lock_path.is_file(), f"Missing PREREG_LOCK.json at {lock_path}")
    lock_sha256 = _sha256_file(lock_path)
    lock_data = json.loads(lock_path.read_text(encoding="utf-8"))

    _require(
        lock_data.get("study_id") == "d414_resonant_amoeba_observatory",
        f"Unexpected study_id in PREREG_LOCK.json: {lock_data.get('study_id')!r}",
    )
    _require(
        lock_data.get("schema_version") == "d414_stage2_prereg_v1",
        f"Unexpected schema_version in PREREG_LOCK.json: {lock_data.get('schema_version')!r}",
    )
    _require(lock_data.get("dev_seeds") == DEV_SEEDS, "PREREG_LOCK.json dev_seeds mismatch")
    _require(lock_data.get("fresh_seeds") == FRESH_SEEDS, "PREREG_LOCK.json fresh_seeds mismatch")
    _require(int(lock_data.get("n_fresh_seeds", -1)) == len(FRESH_SEEDS), "PREREG_LOCK.json n_fresh_seeds mismatch")

    locked_code = lock_data.get("locked_code_sha256", {})
    locked_dev = lock_data.get("locked_dev_artifacts_sha256", {})
    _require(isinstance(locked_code, dict) and len(locked_code) == 7, "Expected 7 locked code hashes")
    _require(isinstance(locked_dev, dict) and len(locked_dev) == 2, "Expected 2 locked dev artifact hashes")

    protected_paths: set[Path] = {lock_path.resolve()}
    for section in (locked_code, locked_dev):
        for rel, expected_hash in section.items():
            target = (_PKG_DIR / rel).resolve()
            protected_paths.add(target)
            _require(target.is_file(), f"Locked file missing: {rel}")
            actual_hash = _sha256_file(target)
            _require(
                actual_hash == expected_hash,
                f"Locked file SHA-256 mismatch for {rel}: expected {expected_hash}, got {actual_hash}",
            )

    if out_path is not None:
        _require(
            out_path.resolve() not in protected_paths,
            f"Refusing to overwrite locked file or PREREG_LOCK.json: {out_path}",
        )
    if parity_out_path is not None:
        _require(
            parity_out_path.resolve() not in protected_paths,
            f"Refusing to overwrite locked file or PREREG_LOCK.json: {parity_out_path}",
        )

    conf_default = (_PKG_DIR / "artifacts" / "confirmatory_results.json").resolve()
    parity_default = (_PKG_DIR / "artifacts" / "py_pyo_parity.json").resolve()
    if not allow_overwrite_confirmatory:
        if out_path is not None and out_path.resolve() == conf_default and conf_default.exists():
            raise ValueError(
                f"Refusing to overwrite existing {conf_default} without --allow-overwrite-confirmatory"
            )
        if parity_out_path is not None and parity_out_path.resolve() == parity_default and parity_default.exists():
            raise ValueError(
                f"Refusing to overwrite existing {parity_default} without --allow-overwrite-confirmatory"
            )

    disjoint = run_disjointness_audit()
    _require(
        bool(disjoint.get("clean")),
        f"Seed disjointness / hygiene audit failed: "
        f"ext_json={len(disjoint.get('external_json_overlaps', []))}, "
        f"ext_py={len(disjoint.get('external_py_overlaps', []))}, "
        f"dev_ast={len(disjoint.get('internal_dev_ast_hits', []))}, "
        f"dev_json={len(disjoint.get('internal_dev_json_hits', []))}, "
        f"asserts={len(disjoint.get('bare_assert_files', []))}",
    )

    n_asserts = _count_bare_asserts()
    _require(n_asserts == 0, f"Detected {n_asserts} bare assert statement(s) in study package")

    return {
        "prereg_lock_sha256": lock_sha256,
        "prereg_lock_verified": True,
        "schema_version": str(lock_data["schema_version"]),
        "seed_disjointness_clean": True,
        "ast_count_bare_asserts": n_asserts,
    }


def evaluate_rung_verdicts(
    per_seed: list[dict[str, Any]],
    summary: dict[str, Any],
    secondary_diagnostics: dict[str, Any],
    is_full_confirmatory: bool,
) -> dict[str, dict[str, Any]]:
    """Evaluate all 6 preregistered per-rung compound verdicts."""
    n = len(per_seed)
    has_stats = n >= 2 and len(summary) == len(PRIMARY_CONTRASTS)

    def _is_holm_pos(cname: str) -> bool:
        entry = summary.get(cname, {})
        holm = entry.get("holm", {})
        return bool(entry.get("direction_matched")) and bool(holm.get("significant_at_0_05"))

    min_w1 = min(float(r["WORLD-1"]["min_seed_bundle_diff"]) for r in per_seed)
    w1_all_ge_005 = all(float(r["WORLD-1"]["min_seed_bundle_diff"]) >= 0.05 for r in per_seed)
    max_lang = max(int(r["THOUGHT-3"]["language_channel_count"]) for r in per_seed)

    w1_ok = has_stats and w1_all_ge_005 and _is_holm_pos("R1_W1")
    w2_ok = has_stats and _is_holm_pos("R2_W2_vs_Scripted") and _is_holm_pos("R3_W2_vs_ObsReplay")
    t3_ok = has_stats and _is_holm_pos("R4_T3_vs_bwdOFF") and _is_holm_pos("R5_T3_vs_WrongManifold") and (max_lang == 0)
    a1_ok = (
        has_stats
        and _is_holm_pos("R6_A1_vs_RandomGate")
        and float(secondary_diagnostics["agency1_mean_vs_always_act"]) > 0.0
        and float(secondary_diagnostics["agency1_mean_vs_always_wait"]) > 0.0
    )
    a2_ok = (
        has_stats
        and _is_holm_pos("R7_A2_vs_AlwaysLearn")
        and _is_holm_pos("R8_A2_vs_FixedReplay")
        and bool(secondary_diagnostics["agency2_nondegenerate_nulls"])
        and bool(secondary_diagnostics["agency2_r7_sd_positive"])
    )
    a3_ok = (
        has_stats
        and _is_holm_pos("R9_A3_vs_OpenLoop")
        and _is_holm_pos("R10_A3_vs_ObsReplay")
        and float(secondary_diagnostics["agency3_mean_vs_wc_zero"]) > 0.0
        and float(secondary_diagnostics["agency3_mean_vs_elig_zero"]) > 0.0
    )

    if is_full_confirmatory and n != len(FRESH_SEEDS):
        w1_ok = w2_ok = t3_ok = a1_ok = a2_ok = a3_ok = False

    def _entry(rung: str, confirmed: bool, details: dict[str, Any]) -> dict[str, Any]:
        if n < 2:
            status = "INSUFFICIENT_SEEDS"
        else:
            status = "CONFIRMED" if confirmed else "FAILED"
        return {
            "rung": rung,
            "status": status,
            "confirmed": bool(confirmed),
            **details,
        }

    return {
        "WORLD-1": _entry("WORLD-1", w1_ok, {
            "min_seed_bundle_diff": round(min_w1, 6),
            "all_seeds_ge_0_05": bool(w1_all_ge_005),
            "R1_W1_holm_sig": _is_holm_pos("R1_W1"),
        }),
        "WORLD-2": _entry("WORLD-2", w2_ok, {
            "R2_W2_vs_Scripted_holm_sig": _is_holm_pos("R2_W2_vs_Scripted"),
            "R3_W2_vs_ObsReplay_holm_sig": _is_holm_pos("R3_W2_vs_ObsReplay"),
        }),
        "THOUGHT-3": _entry("THOUGHT-3", t3_ok, {
            "R4_T3_vs_bwdOFF_holm_sig": _is_holm_pos("R4_T3_vs_bwdOFF"),
            "R5_T3_vs_WrongManifold_holm_sig": _is_holm_pos("R5_T3_vs_WrongManifold"),
            "max_language_channel_count": int(max_lang),
        }),
        "AGENCY-1": _entry("AGENCY-1", a1_ok, {
            "R6_A1_vs_RandomGate_holm_sig": _is_holm_pos("R6_A1_vs_RandomGate"),
            "mean_vs_always_act": float(secondary_diagnostics["agency1_mean_vs_always_act"]),
            "mean_vs_always_wait": float(secondary_diagnostics["agency1_mean_vs_always_wait"]),
        }),
        "AGENCY-2": _entry("AGENCY-2", a2_ok, {
            "R7_A2_vs_AlwaysLearn_holm_sig": _is_holm_pos("R7_A2_vs_AlwaysLearn"),
            "R8_A2_vs_FixedReplay_holm_sig": _is_holm_pos("R8_A2_vs_FixedReplay"),
            "nondegenerate_nulls": bool(secondary_diagnostics["agency2_nondegenerate_nulls"]),
            "r7_sd_positive": bool(secondary_diagnostics["agency2_r7_sd_positive"]),
        }),
        "AGENCY-3": _entry("AGENCY-3", a3_ok, {
            "R9_A3_vs_OpenLoop_holm_sig": _is_holm_pos("R9_A3_vs_OpenLoop"),
            "R10_A3_vs_ObsReplay_holm_sig": _is_holm_pos("R10_A3_vs_ObsReplay"),
            "mean_vs_wc_zero": float(secondary_diagnostics["agency3_mean_vs_wc_zero"]),
            "mean_vs_elig_zero": float(secondary_diagnostics["agency3_mean_vs_elig_zero"]),
        }),
    }


def verify_py_pyo_parity(
    parity_seed: int,
    prereg_lock_sha256: str,
    pooled_seed0_per_seed: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run identical seed under `python3` and `python3 -O` and verify bit-exact parity."""
    t0 = time.monotonic()
    script = str(Path(__file__).resolve())
    env = dict(os.environ)
    env.update(THREAD_ENV_PIN)
    env["NUMBA_CACHE_DIR"] = str(_CACHE_DIR)

    cmd_args = [script, "--single-seed", str(int(parity_seed)), "--workers", "1", "--parity-probe"]
    p0 = subprocess.run([sys.executable, *cmd_args], capture_output=True, text=True, env=env)
    p1 = subprocess.run([sys.executable, "-O", *cmd_args], capture_output=True, text=True, env=env)

    _require(p0.returncode == 0, f"python3 parity probe failed (rc={p0.returncode}): {p0.stderr}")
    _require(p1.returncode == 0, f"python3 -O parity probe failed (rc={p1.returncode}): {p1.stderr}")

    wrap0 = json.loads(p0.stdout)
    wrap1 = json.loads(p1.stdout)
    _require(int(wrap0.get("python_optimize_flag", -1)) == 0, "Expected optimize=0 for python3 run")
    _require(int(wrap1.get("python_optimize_flag", -1)) == 1, "Expected optimize=1 for python3 -O run")

    d0 = _strip_wall_clock_fields(wrap0["payload"])
    d1 = _strip_wall_clock_fields(wrap1["payload"])
    s0 = json.dumps(d0, sort_keys=True, separators=(",", ":"))
    s1 = json.dumps(d1, sort_keys=True, separators=(",", ":"))
    h0 = hashlib.sha256(s0.encode("utf-8")).hexdigest()
    h1 = hashlib.sha256(s1.encode("utf-8")).hexdigest()
    exact = bool(h0 == h1 and s0 == s1 and p0.returncode == 0 and p1.returncode == 0)
    _require(exact, f"python3 vs python3 -O parity mismatch: {h0} != {h1}")

    pooled_seed0_exact: bool | None = None
    if pooled_seed0_per_seed is not None:
        pooled_s0 = json.dumps(
            _strip_wall_clock_fields(pooled_seed0_per_seed),
            sort_keys=True,
            separators=(",", ":"),
        )
        parity_s0 = json.dumps(
            _strip_wall_clock_fields(wrap0["payload"]["per_seed"][0]),
            sort_keys=True,
            separators=(",", ":"),
        )
        pooled_seed0_exact = bool(pooled_s0 == parity_s0)
        _require(
            pooled_seed0_exact,
            "Pooled run per_seed[0] does not match py_pyo parity probe per_seed[0]",
        )

    return {
        "study_id": "d414_resonant_amoeba_observatory",
        "seed": int(parity_seed),
        "seeds_tested": [int(parity_seed)],
        "py_exit": int(p0.returncode),
        "pyO_exit": int(p1.returncode),
        "py_optimize_flag": int(wrap0["python_optimize_flag"]),
        "pyo_optimize_flag": int(wrap1["python_optimize_flag"]),
        "py_sha256": h0,
        "pyo_sha256": h1,
        "identical": exact,
        "bit_exact": exact,
        "parity_ok": exact,
        "pooled_vs_parity_seed0_exact": pooled_seed0_exact,
        "ok": exact and (True if pooled_seed0_exact is None else pooled_seed0_exact),
        "prereg_lock_sha256": prereg_lock_sha256,
        "timestamp": _utc_now_iso(),
        "duration_s": round(time.monotonic() - t0, 4),
    }


def run_confirmatory_suite(
    seeds: list[int],
    workers: int = 2,
    verify_parity: bool = False,
    preflight: dict[str, Any] | None = None,
) -> dict[str, Any]:
    _require(
        not isinstance(workers, bool) and isinstance(workers, int) and 1 <= workers <= 2,
        f"Local CPU worker cap is [1, 2], got {workers!r}",
    )
    _require(len(seeds) >= 1, "At least one seed is required")
    _require(len(set(seeds)) == len(seeds), "Duplicate seeds are not allowed")

    if preflight is None:
        preflight = verify_preflight()

    t0 = time.monotonic()
    is_full_confirmatory = (list(seeds) == list(FRESH_SEEDS))

    if workers == 1 or len(seeds) == 1:
        per_seed = [_worker_eval(s) for s in seeds]
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            per_seed = list(pool.map(_worker_eval, seeds))

    max_refrac = max(float(r["c1_invariants"]["max_refrac_inh_during_ep"]) for r in per_seed)
    max_onset = max(float(r["c1_invariants"]["max_onset_pulse_during_ep"]) for r in per_seed)
    max_gate = max(float(r["c1_invariants"]["max_gate_during_ep"]) for r in per_seed)
    max_c4_ep = max(float(r["c1_invariants"]["max_c4_delta_during_ep"]) for r in per_seed)
    max_rel_err = max(float(r["c1_invariants"]["ep_grad_rel_err"]) for r in per_seed)
    max_herm_err = max(float(r["c1_invariants"]["max_hermiticity_error"]) for r in per_seed)
    c1_all_ok = bool(
        all(bool(r["c1_invariants"]["ep_invariant_ok"]) for r in per_seed)
        and max_refrac == 0.0
        and max_onset == 0.0
        and max_gate == 0.0
        and max_c4_ep == 0.0
        and max_rel_err <= 1e-12
        and max_herm_err <= 1e-12
    )
    max_lang = max(int(r["THOUGHT-3"]["language_channel_count"]) for r in per_seed)
    n_asserts = int(preflight["ast_count_bare_asserts"])

    summary: dict[str, Any] = {}
    if len(per_seed) >= 2:
        p_map: dict[str, float] = {}
        for cname, rung, direction in PRIMARY_CONTRASTS:
            vals = [float(r["contrasts"][cname]) for r in per_seed]
            st = summarize_paired_diffs(vals, expected_direction=direction)
            st["rung"] = rung
            summary[cname] = st
            p_map[cname] = float(st["exact_wilcoxon_p_two_sided"])
        holm = holm_bonferroni(p_map, alpha=0.05)
        for cname, h_info in holm.items():
            summary[cname]["holm"] = h_info

    all_directional_ok = (
        all(
            bool(summary[cname]["direction_matched"]) and int(summary[cname]["wins"]) == len(per_seed)
            for cname, _, _ in PRIMARY_CONTRASTS
        )
        if len(per_seed) >= 2
        else True
    )

    min_w1 = min(float(r["WORLD-1"]["min_seed_bundle_diff"]) for r in per_seed)
    a1_vs_aa = float(sum(float(r["AGENCY-1"]["delta_vs_always_act"]) for r in per_seed) / float(len(per_seed)))
    a1_vs_aw = float(sum(float(r["AGENCY-1"]["delta_vs_always_wait"]) for r in per_seed) / float(len(per_seed)))
    a3_vs_wc0 = float(sum(float(r["AGENCY-3"]["delta_vs_wc_zero"]) for r in per_seed) / float(len(per_seed)))
    a3_vs_el0 = float(sum(float(r["AGENCY-3"]["delta_vs_elig_zero"]) for r in per_seed) / float(len(per_seed)))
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

    rung_verdicts = evaluate_rung_verdicts(per_seed, summary, secondary_diagnostics, is_full_confirmatory)
    parity = (
        verify_py_pyo_parity(
            seeds[0],
            preflight["prereg_lock_sha256"],
            pooled_seed0_per_seed=per_seed[0],
        )
        if verify_parity
        else None
    )

    deterministic_gates = {
        "zero_bare_asserts": bool(n_asserts == 0),
        "c1_ep_invariants_ok": bool(c1_all_ok),
        "thought3_zero_language_channels": bool(max_lang == 0),
        "py_vs_pyo_bit_exact": (bool(parity["identical"]) if parity is not None else None),
        "pooled_vs_parity_seed0_exact": (
            bool(parity.get("pooled_vs_parity_seed0_exact")) if parity is not None else None
        ),
        "deterministic_gates_ok": bool(
            n_asserts == 0
            and c1_all_ok
            and max_lang == 0
            and (
                True
                if parity is None
                else (bool(parity["identical"]) and bool(parity.get("pooled_vs_parity_seed0_exact")))
            )
        ),
    }

    all_rungs_confirmed = all(bool(rung_verdicts[r]["confirmed"]) for r in ALL_RUNGS)
    subset_invariants_ok = bool(
        preflight["prereg_lock_verified"]
        and preflight["seed_disjointness_clean"]
        and deterministic_gates["deterministic_gates_ok"]
    )
    overall_pass = bool(
        is_full_confirmatory
        and len(per_seed) == len(FRESH_SEEDS)
        and subset_invariants_ok
        and all_rungs_confirmed
        and secondary_diagnostics["secondary_all_ok"]
    )
    dt_sec = round(time.monotonic() - t0, 4)

    return {
        "study_id": "d414_resonant_amoeba_observatory",
        "phase": "stage2_confirmatory" if is_full_confirmatory else "stage2_subset",
        "schema_version": preflight["schema_version"],
        "timestamp": _utc_now_iso(),
        "duration_s": dt_sec,
        "workers": int(workers),
        "thread_env": {k: os.environ[k] for k in (
            "OMP_NUM_THREADS",
            "OPENBLAS_NUM_THREADS",
            "MKL_NUM_THREADS",
            "NUMBA_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS",
        )},
        "seeds": [int(s) for s in seeds],
        "n_seeds": int(len(seeds)),
        "is_full_confirmatory": bool(is_full_confirmatory),
        "prereg_lock_sha256": preflight["prereg_lock_sha256"],
        "prereg_lock_verified": bool(preflight["prereg_lock_verified"]),
        "seed_disjointness_clean": bool(preflight["seed_disjointness_clean"]),
        "disjointness_clean": bool(preflight["seed_disjointness_clean"]),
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
        "summary": summary,
        "rung_verdicts": rung_verdicts,
        "deterministic_gates": deterministic_gates,
        "subset_invariants_ok": subset_invariants_ok,
        "overall_pass": overall_pass,
        "py_pyo_parity": parity,
        "per_seed": per_seed,
    }


def _parse_seeds_arg(raw_tokens: list[str] | None, single_seed: int | None) -> list[int]:
    if single_seed is not None and raw_tokens is not None:
        raise ValueError("Specify either --seeds or --single-seed, not both")
    if single_seed is not None:
        if single_seed < 0:
            raise ValueError(f"--single-seed must be non-negative, got {single_seed}")
        return [int(single_seed)]
    if raw_tokens is None:
        return list(FRESH_SEEDS)

    parsed: list[int] = []
    for tok in raw_tokens:
        for piece in tok.split(","):
            piece_s = piece.strip()
            if not piece_s:
                continue
            try:
                val = int(piece_s)
            except ValueError as exc:
                raise ValueError(f"Invalid integer seed {piece_s!r}") from exc
            if val < 0:
                raise ValueError(f"Seed must be non-negative, got {val}")
            parsed.append(val)
    if not parsed:
        raise ValueError("--seeds provided without any valid integer seeds")
    if len(set(parsed)) != len(parsed):
        raise ValueError(f"Duplicate seeds in --seeds: {parsed}")
    return parsed


def main() -> int:
    parser = argparse.ArgumentParser(description="Run d414 Stage 2 confirmatory suite.")
    parser.add_argument(
        "--out",
        type=str,
        default=str(_PKG_DIR / "artifacts" / "confirmatory_results.json"),
        help="Output JSON path (must not overwrite PREREG_LOCK.json or locked M1 files).",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=2,
        help="Worker count (strictly 1 <= workers <= 2).",
    )
    parser.add_argument(
        "--seeds",
        type=str,
        nargs="+",
        default=None,
        help="Optional explicit seed list (defaults to FRESH_SEEDS 3001..3020).",
    )
    parser.add_argument(
        "--single-seed",
        type=int,
        default=None,
        help="Optional single seed to execute.",
    )
    parser.add_argument(
        "--verify-py-pyo",
        action="store_true",
        help="Verify deterministic python3 vs python3 -O parity on seeds[0].",
    )
    parser.add_argument(
        "--parity-out",
        type=str,
        default=None,
        help="Optional explicit parity JSON path (defaults beside --out).",
    )
    parser.add_argument(
        "--stdout-json",
        action="store_true",
        help="Print full JSON to stdout without writing output files.",
    )
    parser.add_argument(
        "--parity-probe",
        action="store_true",
        help="Internal parity probe emitting sys.flags.optimize + full JSON payload to stdout.",
    )
    parser.add_argument(
        "--allow-overwrite-confirmatory",
        action="store_true",
        help="Allow overwriting existing artifacts/confirmatory_results.json or artifacts/py_pyo_parity.json.",
    )
    args = parser.parse_args()

    if isinstance(args.workers, bool) or not (1 <= args.workers <= 2):
        print(f"Error: --workers must be in [1, 2], got {args.workers}", file=sys.stderr)
        return 2

    try:
        seeds = _parse_seeds_arg(args.seeds, args.single_seed)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    stdout_only = bool(args.stdout_json or args.parity_probe)
    out_path: Path | None = None
    parity_out_path: Path | None = None
    if not stdout_only:
        out_path = Path(args.out)
        if args.parity_out is not None:
            parity_out_path = Path(args.parity_out)
        elif args.verify_py_pyo:
            if out_path.resolve() == (_PKG_DIR / "artifacts" / "confirmatory_results.json").resolve():
                parity_out_path = _PKG_DIR / "artifacts" / "py_pyo_parity.json"
            else:
                parity_out_path = out_path.parent / "py_pyo_parity.json"

    try:
        preflight = verify_preflight(
            out_path=out_path,
            parity_out_path=parity_out_path,
            allow_overwrite_confirmatory=bool(args.allow_overwrite_confirmatory),
        )
    except (ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(f"Preflight error: {exc}", file=sys.stderr)
        return 2

    if not stdout_only and out_path is not None:
        try:
            if out_path.exists() and out_path.is_dir():
                print(f"Error: --out points to an existing directory: {out_path}", file=sys.stderr)
                return 2
            out_path.parent.mkdir(parents=True, exist_ok=True)
            if parity_out_path is not None:
                if parity_out_path.exists() and parity_out_path.is_dir():
                    print(f"Error: --parity-out points to a directory: {parity_out_path}", file=sys.stderr)
                    return 2
                parity_out_path.parent.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            print(f"Error preparing output path: {exc}", file=sys.stderr)
            return 2

    results = run_confirmatory_suite(
        seeds=seeds,
        workers=args.workers,
        verify_parity=bool(args.verify_py_pyo) and not args.parity_probe,
        preflight=preflight,
    )

    if args.parity_probe:
        probe_obj = {
            "python_optimize_flag": int(sys.flags.optimize),
            "payload": results,
        }
        print(json.dumps(probe_obj, sort_keys=True))
        return 0 if results["subset_invariants_ok"] else 1

    if args.stdout_json:
        print(json.dumps(results, sort_keys=True))
        return 0 if results["subset_invariants_ok"] else 1

    _require(out_path is not None, "Internal error: out_path is None")
    try:
        out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
        if parity_out_path is not None and results["py_pyo_parity"] is not None:
            parity_out_path.write_text(
                json.dumps(results["py_pyo_parity"], indent=2) + "\n",
                encoding="utf-8",
            )
    except OSError as exc:
        print(f"Error writing output artifact: {exc}", file=sys.stderr)
        return 2

    compact = {
        "phase": results["phase"],
        "n_seeds": results["n_seeds"],
        "workers": results["workers"],
        "prereg_lock_sha256": results["prereg_lock_sha256"],
        "ast_count_bare_asserts": results["ast_count_bare_asserts"],
        "c1_all_seeds_ok": results["c1_invariants"]["all_seeds_ok"],
        "thought3_max_language_channels": results["thought3_max_language_channels"],
        "world1_min_seed_bundle_diff": results["world1_min_seed_bundle_diff"],
        "secondary_diagnostics": results["secondary_diagnostics"],
        "rung_verdicts": {k: v["status"] for k, v in results["rung_verdicts"].items()},
        "py_pyo_identical": (
            results["py_pyo_parity"]["identical"] if results["py_pyo_parity"] is not None else None
        ),
        "overall_pass": results["overall_pass"],
        "duration_s": results["duration_s"],
        "contrasts": {
            cname: {
                "mean_diff": st["mean_diff"],
                "wins": st["wins"],
                "wilcoxon_p": st["exact_wilcoxon_p_two_sided"],
                "holm_adj_p": st["holm"]["holm_adj_p"],
                "holm_sig": st["holm"]["significant_at_0_05"],
            }
            for cname, st in results["summary"].items()
        },
    }
    print(json.dumps(compact, indent=2))

    if results["is_full_confirmatory"]:
        return 0 if results["overall_pass"] else 1
    return 0 if results["subset_invariants_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
