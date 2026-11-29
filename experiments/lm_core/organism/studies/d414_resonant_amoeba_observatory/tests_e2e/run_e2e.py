"""CLI runner for Stage 2 (d414_resonant_amoeba_observatory) opaque-box 4-tier E2E suite."""

from __future__ import annotations

import os

THREAD_ENV_PIN: dict[str, str] = {
    "OMP_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "NUMBA_NUM_THREADS": "1",
    "VECLIB_MAXIMUM_THREADS": "1",
}
for _env_k, _env_v in THREAD_ENV_PIN.items():
    os.environ[_env_k] = _env_v

import argparse
import concurrent.futures
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

_THIS_DIR = str(Path(__file__).resolve().parent)
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)

from e2e_common import (
    E2E_SEEDS,
    STUDY_DIR,
    TESTS_DIR,
    TestCaseSpec,
    TestResult,
    audit_e2e_seed_disjointness,
    audit_no_ai_or_cdn,
    audit_zero_bare_asserts,
    execute_test_spec,
    probe_milestones,
    verify_py_pyo_snippet,
)
from tier1_features import get_tier1_specs
from tier2_boundaries import get_tier2_specs
from tier3_pairwise import get_tier3_specs
from tier4_scenarios import get_tier4_specs
from tier5_adversarial import get_tier5_specs


def collect_all_specs() -> list[TestCaseSpec]:
    return [
        *get_tier1_specs(),
        *get_tier2_specs(),
        *get_tier3_specs(),
        *get_tier4_specs(),
    ]


def collect_all_with_tier5_specs() -> list[TestCaseSpec]:
    return [
        *collect_all_specs(),
        *get_tier5_specs(),
    ]


def filter_specs(
    specs: list[TestCaseSpec],
    tier: str,
    features_arg: str | None,
) -> list[TestCaseSpec]:
    if tier == "all5":
        out = collect_all_with_tier5_specs()
    elif tier == "5":
        out = list(get_tier5_specs())
    else:
        out = list(specs)
        if tier != "all":
            t_num = int(tier)
            out = [s for s in out if s.tier == t_num]
    if features_arg:
        wanted = {f.strip().upper() for f in features_arg.split(",") if f.strip()}
        valid_feats = {f"F{i}" for i in range(1, 9)}
        bad = sorted(wanted - valid_feats)
        if bad:
            raise ValueError(f"Unknown feature filter(s): {bad}")
        out = [
            s
            for s in out
            if any(w in s.feature.upper() for w in wanted)
        ]
    return out


def run_self_check() -> tuple[int, dict[str, Any]]:
    core_specs = collect_all_specs()
    t5_specs = get_tier5_specs()
    all_specs = [*core_specs, *t5_specs]
    tier_counts = {
        "tier1": sum(1 for s in core_specs if s.tier == 1),
        "tier2": sum(1 for s in core_specs if s.tier == 2),
        "tier3": sum(1 for s in core_specs if s.tier == 3),
        "tier4": sum(1 for s in core_specs if s.tier == 4),
        "tier5": len(t5_specs),
        "total": len(core_specs),
        "total_with_tier5": len(all_specs),
    }
    ids = [s.test_id for s in all_specs]
    unique_ids_ok = len(ids) == len(set(ids)) and len(core_specs) == 119 and len(t5_specs) == 24

    # Compile check all tests_e2e/*.py at optimize=0 and optimize=1
    compile_errors: list[str] = []
    for p in sorted(TESTS_DIR.glob("*.py")):
        src = p.read_text(encoding="utf-8")
        try:
            compile(src, str(p), "exec", optimize=0)
            compile(src, str(p), "exec", optimize=1)
        except SyntaxError as exc:
            compile_errors.append(f"{p.name}:{exc}")

    az = audit_zero_bare_asserts(STUDY_DIR)
    ai_cdn = audit_no_ai_or_cdn(STUDY_DIR)
    disjoint = audit_e2e_seed_disjointness(E2E_SEEDS, STUDY_DIR)

    deps = {
        pkg: (importlib.util.find_spec(pkg) is not None)
        for pkg in ("fastapi", "uvicorn", "websockets", "numpy", "scipy", "numba", "PIL")
    }
    milestones = probe_milestones(STUDY_DIR)
    milestone_states = {
        m: ("READY" if milestones[m]["ready"] else "PENDING")
        for m in ("M1", "M2", "M3")
    }

    # Verify deterministic python3 vs python3 -O parity of the test harness enumeration itself
    parity_code = (
        "import json, sys; "
        f"sys.path.insert(0, {str(TESTS_DIR)!r}); "
        "import run_e2e; "
        "specs = run_e2e.collect_all_with_tier5_specs(); "
        "print(json.dumps({'count': len(specs), 'ids': [s.test_id for s in specs], 'seeds': run_e2e.E2E_SEEDS}, sort_keys=True))"
    )
    parity_ok = False
    parity_error = ""
    try:
        res_p = verify_py_pyo_snippet(parity_code, cwd=STUDY_DIR)
        parity_ok = bool(res_p.get("identical"))
    except Exception as exc:
        parity_error = str(exc)

    env_pin_ok = all(os.environ.get(k) == v for k, v in THREAD_ENV_PIN.items())
    healthy = (
        unique_ids_ok
        and len(compile_errors) == 0
        and az["ok"]
        and ai_cdn["ok"]
        and disjoint["ok"]
        and all(deps.values())
        and bool(milestones["chrome_available"])
        and parity_ok
        and env_pin_ok
    )

    report = {
        "status": "OK" if healthy else "FAIL",
        "thread_env_pinned": env_pin_ok,
        "thread_env": dict(THREAD_ENV_PIN),
        "test_counts": tier_counts,
        "unique_ids_ok": unique_ids_ok,
        "compile_errors": compile_errors,
        "ast_zero_bare_asserts": az,
        "forbidden_ai_or_cdn": ai_cdn,
        "e2e_seed_disjointness": disjoint,
        "dependencies": deps,
        "chrome_available": bool(milestones["chrome_available"]),
        "milestones": milestone_states,
        "missing_by_milestone": {
            m: milestones[m]["missing"] for m in ("M1", "M2", "M3")
        },
        "py_pyo_harness_parity": parity_ok,
        "py_pyo_harness_error": parity_error,
    }
    return (0 if healthy else 1), report


def run_suite(
    specs: list[TestCaseSpec],
    workers: int,
    seed_base: int,
    screenshots_dir: str | None,
    require_all: bool,
) -> tuple[int, dict[str, Any]]:
    ctx: dict[str, Any] = {
        "seed_base": seed_base,
        "screenshots_dir": screenshots_dir,
    }
    results: list[TestResult] = []
    if workers <= 1:
        for spec in specs:
            results.append(execute_test_spec(spec, ctx))
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            futs = [pool.submit(execute_test_spec, spec, dict(ctx)) for spec in specs]
            for fut in futs:
                results.append(fut.result())

    for r in results:
        extra = f" — {r.message}" if r.message else ""
        print(f"[{r.status}] {r.test_id} ({r.feature}) {r.name} ({r.duration_s:.3f}s){extra}")

    passed = sum(1 for r in results if r.status == "PASS")
    failed = sum(1 for r in results if r.status == "FAIL")
    skipped = sum(1 for r in results if r.status == "SKIP_NOT_BUILT")
    errored = sum(1 for r in results if r.status == "ERROR")

    gate_ok = (failed == 0 and errored == 0) and (not require_all or skipped == 0)
    summary = {
        "status": "PASS" if gate_ok else "FAIL",
        "require_all": bool(require_all),
        "workers": int(workers),
        "seed_base": int(seed_base),
        "total": len(results),
        "passed": passed,
        "failed": failed,
        "skipped_not_built": skipped,
        "errored": errored,
        "milestones": probe_milestones(STUDY_DIR),
        "results": [r.to_dict() for r in results],
    }
    return (0 if gate_ok else 1), summary


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Stage 2 (d414) Opaque-Box 4-Tier E2E Runner")
    p.add_argument("--tier", choices=("1", "2", "3", "4", "5", "all", "all5"), default="all", help="Test tier to execute")
    p.add_argument("--features", default=None, help="Comma-separated feature filter (e.g., F1,F2)")
    p.add_argument("--self-check", action="store_true", help="Run harness & static self-check")
    p.add_argument("--require-all", action="store_true", help="Fail if any test returns SKIP_NOT_BUILT")
    p.add_argument("--json-out", default=None, help="Optional path to write JSON report")
    p.add_argument("--screenshots-dir", default=None, help="Optional directory to save Tier 4 PNG screenshots")
    p.add_argument("--seed-base", type=int, default=E2E_SEEDS[0], help="Base E2E seed (must be in 24101..24110)")
    p.add_argument("--workers", type=int, default=1, help="Worker count (strictly 1 <= workers <= 2)")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    if not (1 <= args.workers <= 2):
        print(f"Error: --workers must be in [1, 2], got {args.workers}", file=sys.stderr)
        return 2
    if args.seed_base not in E2E_SEEDS:
        print(f"Error: --seed-base must be in E2E_SEEDS {E2E_SEEDS}, got {args.seed_base}", file=sys.stderr)
        return 2

    if args.self_check:
        rc, report = run_self_check()
        out_txt = json.dumps(report, indent=2, sort_keys=True)
        print(out_txt)
        if args.json_out:
            out_p = Path(args.json_out)
            out_p.parent.mkdir(parents=True, exist_ok=True)
            out_p.write_text(out_txt + "\n", encoding="utf-8")
        return rc

    try:
        specs = filter_specs(collect_all_specs(), args.tier, args.features)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    rc, summary = run_suite(
        specs=specs,
        workers=args.workers,
        seed_base=args.seed_base,
        screenshots_dir=args.screenshots_dir,
        require_all=args.require_all,
    )
    print(
        json.dumps(
            {
                "status": summary["status"],
                "total": summary["total"],
                "passed": summary["passed"],
                "failed": summary["failed"],
                "skipped_not_built": summary["skipped_not_built"],
                "errored": summary["errored"],
                "require_all": summary["require_all"],
            },
            sort_keys=True,
        )
    )
    if args.json_out:
        out_p = Path(args.json_out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
