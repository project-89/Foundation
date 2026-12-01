"""
Hermetic Seed Disjointness, Zero-Assert, Zero-Argmax-in-Body (Explicit & Disguised),
Expanded Pure-Physics AST & Full-Suite Live `sys.modules` + `sys.setprofile` Auditor
(`check_seed_disjointness.py`) for Stage S1B + Stage S2 (`d433`).

Verifies:
  1. `DEV_SEEDS` (`43301..43304`), `FRESH_SEEDS` (`43311..43330`), `D431_REFERENCE_SEEDS`
     (`43101..43104`, `43111..43130`), and `D432_REFERENCE_SEEDS` (`43201..43204`, `43211..43230`)
     are strictly pairwise disjoint.
  2. Zero seed collisions against ALL external `*.json` (structured seed keys) and `*.py`
     (AST integer constants) across the ENTIRE repository (including `d200..d432`!).
  3. Zero internal dev leakage: `artifacts/results_dev.json` contains zero occurrences of `FRESH_SEEDS`.
  4. Zero bare `ast.Assert` statements across ALL `d433/*.py` files AND ALL read-only imported
     external `.py` modules (`d425_data.py`, `d430_data.py`, `d431_data.py`, `d431_body.py`,
     `d432_data.py`, `d432_body.py`, `nematic_lohe.py`, `causal_nematic.py`).
  5. Zero forbidden AI/ML, autograd, optimization, `scipy`, `pickle`/`dill`/`marshal`/`shelve`,
     or discrete graph-search imports/submodules/identifiers across ALL executed `.py` files.
  6. Zero `argmax` / `argmin` / `argsort` / `argpartition` / `partition` / `sorted` OR disguised
     `max(..., key=...)` / `min(..., key=...)` / `max(range(...))` calls anywhere inside `d433_body.py`!
  7. Clean fresh-subprocess live `sys.modules` + `sys.setprofile` audit importing ALL FOUR modules
     (`d433_data`, `d433_body`, `d433_probes`, `run_d433`), confirming LITERAL `0` hits for
     `scipy|torch|jax|tensorflow|sklearn|mlx|autograd|optax|flax|dill|shelve` in `sys.modules`,
     `0` `pickle` added beyond bare `import numpy`, and `0` `pickle` runtime calls under `sys.setprofile`!
"""
from __future__ import annotations

import argparse
import ast
import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d433_data import EXTERNAL_READONLY_MODULES  # noqa: E402
from d433_probes import DEV_SEEDS, FRESH_SEEDS  # noqa: E402

D431_REFERENCE_SEEDS: tuple[int, ...] = tuple([43101, 43102, 43103, 43104] + list(range(43111, 43131)))
D432_REFERENCE_SEEDS: tuple[int, ...] = tuple([43201, 43202, 43203, 43204] + list(range(43211, 43231)))

SEED_KEYS = {
    "seed",
    "root_seed",
    "seeds",
    "fresh_seeds",
    "dev_seeds",
    "archived_v2_seeds",
    "archived_v3_seeds",
}

FORBIDDEN_IMPORTS: frozenset[str] = frozenset({
    "scipy",
    "torch",
    "jax",
    "tensorflow",
    "sklearn",
    "keras",
    "transformers",
    "datasets",
    "pyarrow",
    "heapq",
    "networkx",
    "igraph",
    "pickle",
    "dill",
    "marshal",
    "shelve",
    "mlx",
    "autograd",
    "optax",
    "flax",
    "chainer",
    "mxnet",
    "paddle",
    "cupy",
    "lightgbm",
    "xgboost",
    "catboost",
    "theano",
    "cntk",
})

FORBIDDEN_IDENTIFIERS: frozenset[str] = frozenset({
    "deque",
    "csgraph",
    "shortest_path",
    "dijkstra",
    "astar",
    "a_star",
    "floyd_warshall",
    "bellman_ford",
    "heappush",
    "heappop",
    "bfs",
    "dfs",
    "priorityqueue",
})

BODY_FORBIDDEN_RANKING_SYMBOLS: frozenset[str] = frozenset({
    "argmax",
    "argmin",
    "argsort",
    "argpartition",
    "partition",
    "sorted",
})

_SKIP_DIRS: frozenset[str] = frozenset({
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".numba_cache",
    "dist",
    "build",
    ".lake",
})


def _extract_ints(val: Any, target: set[int], hits: list[tuple[str, int]], loc: str) -> None:
    if isinstance(val, int) and not isinstance(val, bool):
        if val in target:
            hits.append((loc, int(val)))
    elif isinstance(val, list):
        for idx, item in enumerate(val):
            _extract_ints(item, target, hits, f"{loc}[{idx}]")
    elif isinstance(val, dict):
        for k, v in val.items():
            _extract_ints(v, target, hits, f"{loc}.{k}")


def _collect_json_seeds(obj: Any, target: set[int], hits: list[tuple[str, int]], path: str = "") -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() in SEED_KEYS:
                _extract_ints(v, target, hits, f"{path}.{k}")
            else:
                _collect_json_seeds(v, target, hits, f"{path}.{k}")
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            _collect_json_seeds(item, target, hits, f"{path}[{idx}]")


def _scan_recursive_any_int(val: Any, target: set[int], hits: list[tuple[str, int]], loc: str = "") -> None:
    if isinstance(val, int) and not isinstance(val, bool):
        if val in target:
            hits.append((loc, int(val)))
    elif isinstance(val, dict):
        for k, v in val.items():
            _scan_recursive_any_int(v, target, hits, f"{loc}.{k}")
    elif isinstance(val, list):
        for idx, item in enumerate(val):
            _scan_recursive_any_int(item, target, hits, f"{loc}[{idx}]")


def _all_executed_python_files() -> list[tuple[str, Path]]:
    files: list[tuple[str, Path]] = []
    for fpath in sorted(_PKG_DIR.rglob("*.py")):
        files.append((f"d433/{fpath.relative_to(_PKG_DIR)}", fpath))
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        files.append((f"external/{label}", ext_path))
    return files


def audit_pure_physics_ast() -> dict[str, Any]:
    violations: list[dict[str, Any]] = []
    bare_asserts: list[dict[str, Any]] = []
    body_argmax_hits: list[dict[str, Any]] = []
    scanned: list[str] = []

    for label, fpath in _all_executed_python_files():
        scanned.append(label)
        if not fpath.is_file():
            violations.append({"file": label, "line": 0, "kind": "missing_file", "name": str(fpath)})
            continue
        tree = ast.parse(fpath.read_text(encoding="utf-8"))
        assert_lines: list[int] = []
        is_body_file = label == "d433/d433_body.py"
        for node in ast.walk(tree):
            if isinstance(node, ast.Assert):
                assert_lines.append(int(node.lineno))
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    full_nm = alias.name.lower()
                    top = full_nm.split(".")[0]
                    if top in FORBIDDEN_IMPORTS or any(f in full_nm for f in FORBIDDEN_IDENTIFIERS):
                        violations.append({"file": label, "line": int(node.lineno), "kind": "import", "name": alias.name})
            elif isinstance(node, ast.ImportFrom):
                mod = (node.module or "").lower()
                top = mod.split(".")[0] if mod else ""
                if top in FORBIDDEN_IMPORTS or any(f in mod for f in FORBIDDEN_IDENTIFIERS):
                    violations.append({"file": label, "line": int(node.lineno), "kind": "import_from", "name": mod})
                for alias in node.names:
                    nm = alias.name.lower()
                    if nm in FORBIDDEN_IMPORTS or nm in FORBIDDEN_IDENTIFIERS:
                        violations.append({"file": label, "line": int(node.lineno), "kind": "import_sym", "name": alias.name})
            elif isinstance(node, ast.FunctionDef):
                if node.name.lower() in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "func_def", "name": node.name})
            elif isinstance(node, ast.Name):
                if node.id.lower() in FORBIDDEN_IDENTIFIERS or node.id.lower() in FORBIDDEN_IMPORTS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "name", "name": node.id})
                if is_body_file and node.id.lower() in BODY_FORBIDDEN_RANKING_SYMBOLS:
                    body_argmax_hits.append({"file": label, "line": int(node.lineno), "name": node.id})
            elif isinstance(node, ast.Attribute):
                if node.attr.lower() in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "attr", "name": node.attr})
                if is_body_file and node.attr.lower() in BODY_FORBIDDEN_RANKING_SYMBOLS:
                    body_argmax_hits.append({"file": label, "line": int(node.lineno), "name": node.attr})
            elif is_body_file and isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id in ("max", "min"):
                    has_key_kw = any(kw.arg == "key" for kw in node.keywords)
                    has_range_or_gen = any(
                        isinstance(a, ast.GeneratorExp)
                        or (isinstance(a, ast.Call) and isinstance(a.func, ast.Name) and a.func.id == "range")
                        for a in node.args
                    )
                    if has_key_kw or has_range_or_gen:
                        body_argmax_hits.append({"file": label, "line": int(node.lineno), "name": f"disguised_{node.func.id}"})
        if assert_lines:
            bare_asserts.append({"file": label, "lines": sorted(assert_lines)})

    return {
        "files_scanned": scanned,
        "n_files_scanned": len(scanned),
        "violations": violations,
        "bare_assert_files": bare_asserts,
        "d433_body_argmax_hits": body_argmax_hits,
        "clean": (
            len(violations) == 0
            and len(bare_asserts) == 0
            and len(body_argmax_hits) == 0
            and len(scanned) >= 14
        ),
    }


def audit_live_sys_modules() -> dict[str, Any]:
    """
    Fresh-subprocess live runtime `sys.modules` + `sys.setprofile` audit importing ALL FOUR modules:
    `d433_data`, `d433_body`, `d433_probes`, `run_d433`.
    """
    probe_code = "\n".join([
        "import json, sys",
        "import numpy as np",
        "mods_after_numpy = set(sys.modules.keys())",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "pickle_calls = []",
        "def _prof(frame, event, arg):",
        "    if event == 'call':",
        "        mn = frame.f_globals.get('__name__', '')",
        "        if mn in ('pickle', '_pickle', 'dill', 'shelve') or mn.startswith('pickle.'):",
        "            pickle_calls.append((mn, frame.f_code.co_name))",
        "sys.setprofile(_prof)",
        "import d433_data, d433_body, d433_probes, run_d433",
        "inv = d433_body.verify_all_stage_s2_body_invariants()",
        "dp = d433_probes.dp_wilcoxon_unit_check()",
        "sys.setprofile(None)",
        "mods_all = sorted(sys.modules.keys())",
        "mods_added = sorted(set(mods_all) - mods_after_numpy)",
        "tops_all = sorted({m.split('.')[0] for m in mods_all})",
        "banned_strict = ['scipy','torch','jax','tensorflow','sklearn','mlx','autograd','optax','flax','dill','shelve']",
        "strict_hits = [m for m in mods_all if any(m == b or m.startswith(b + '.') for b in banned_strict)]",
        "pickle_in_numpy = 'pickle' in mods_after_numpy",
        "pickle_added = [m for m in mods_added if m == 'pickle' or m.startswith('pickle.') or m == '_pickle']",
        "print(json.dumps({",
        "  'body_invariants_passed': bool(inv['passed']),",
        "  'dp_wilcoxon_passed': bool(dp['verified']),",
        "  'n_total_modules': len(mods_all),",
        "  'top_level_modules': tops_all,",
        "  'strict_banned_hits': strict_hits,",
        "  'pickle_loaded_by_bare_numpy': bool(pickle_in_numpy),",
        "  'pickle_added_by_d433_imports': pickle_added,",
        "  'pickle_runtime_calls_traced': pickle_calls,",
        "}))",
    ])
    env = dict(os.environ)
    env.update({
        "PYTHONDONTWRITEBYTECODE": "1",
        "OMP_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
        "NUMBA_NUM_THREADS": "1",
        "VECLIB_MAXIMUM_THREADS": "1",
    })
    proc = subprocess.run([sys.executable, "-c", probe_code], env=env, capture_output=True, text=True, check=True)
    live = json.loads(proc.stdout)
    stdlib_names = set(getattr(sys, "stdlib_module_names", set())) | {"__main__", "builtins"}
    non_stdlib_tops = sorted(m for m in live["top_level_modules"] if m not in stdlib_names and not m.startswith("_"))
    confirmed = bool(
        len(live["strict_banned_hits"]) == 0
        and len(live["pickle_added_by_d433_imports"]) == 0
        and len(live["pickle_runtime_calls_traced"]) == 0
        and live["body_invariants_passed"]
        and live["dp_wilcoxon_passed"]
    )
    return {
        "imported_modules": ["d433_data", "d433_body", "d433_probes", "run_d433"],
        "body_invariants_passed": bool(live["body_invariants_passed"]),
        "dp_wilcoxon_passed": bool(live["dp_wilcoxon_passed"]),
        "n_total_loaded_modules": int(live["n_total_modules"]),
        "non_stdlib_top_level_modules": non_stdlib_tops,
        "strict_banned_sys_modules_hits": live["strict_banned_hits"],
        "pickle_loaded_by_bare_numpy_baseline": bool(live["pickle_loaded_by_bare_numpy"]),
        "pickle_added_by_d433_imports": live["pickle_added_by_d433_imports"],
        "pickle_runtime_calls_traced": live["pickle_runtime_calls_traced"],
        "zero_scipy_ml_autograd_pickle_confirmed": confirmed,
    }


def run_disjointness_audit() -> dict[str, Any]:
    repo_root = _PKG_DIR.parents[4]
    target_all = set(DEV_SEEDS) | set(FRESH_SEEDS)
    fresh_set = set(FRESH_SEEDS)
    d431_set = set(D431_REFERENCE_SEEDS)
    d432_set = set(D432_REFERENCE_SEEDS)
    self_disjoint = (set(DEV_SEEDS) & fresh_set) == set()
    d431_disjoint = (target_all & d431_set) == set()
    d432_disjoint = (target_all & d432_set) == set()

    external_json_overlaps: list[dict[str, Any]] = []
    external_py_overlaps: list[dict[str, Any]] = []
    n_json = 0
    n_py = 0

    for root, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = sorted(d for d in dirnames if d not in _SKIP_DIRS)
        root_p = Path(root)
        if root_p == _PKG_DIR or _PKG_DIR in root_p.parents:
            dirnames[:] = []
            continue
        for fname in sorted(filenames):
            fpath = root_p / fname
            if fname.endswith(".json"):
                n_json += 1
                try:
                    data = json.loads(fpath.read_text(encoding="utf-8"))
                except Exception:
                    continue
                hits: list[tuple[str, int]] = []
                _collect_json_seeds(data, target_all, hits)
                if hits:
                    external_json_overlaps.append({"file": str(fpath), "hits": hits[:10]})
            elif fname.endswith(".py"):
                n_py += 1
                try:
                    tree = ast.parse(fpath.read_text(encoding="utf-8"))
                except Exception:
                    continue
                py_hits = [
                    int(node.value)
                    for node in ast.walk(tree)
                    if isinstance(node, ast.Constant) and type(node.value) is int and node.value in target_all
                ]
                if py_hits:
                    external_py_overlaps.append({"file": str(fpath), "hits": sorted(set(py_hits))})

    dev_json = _PKG_DIR / "artifacts" / "results_dev.json"
    internal_dev_json_hits: list[tuple[str, int]] = []
    if dev_json.exists():
        data = json.loads(dev_json.read_text(encoding="utf-8"))
        _scan_recursive_any_int(data, fresh_set, internal_dev_json_hits)

    pure_physics = audit_pure_physics_ast()
    live_sys = audit_live_sys_modules()
    clean = bool(
        self_disjoint
        and d431_disjoint
        and d432_disjoint
        and len(external_json_overlaps) == 0
        and len(external_py_overlaps) == 0
        and len(internal_dev_json_hits) == 0
        and bool(pure_physics["clean"])
        and bool(live_sys["zero_scipy_ml_autograd_pickle_confirmed"])
    )

    return {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scan_root": str(repo_root),
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "self_disjoint": self_disjoint,
        "d431_disjoint": d431_disjoint,
        "d432_disjoint": d432_disjoint,
        "n_external_json_scanned": n_json,
        "n_external_py_scanned": n_py,
        "external_json_overlaps": external_json_overlaps,
        "external_py_overlaps": external_py_overlaps,
        "internal_dev_json_hits": internal_dev_json_hits[:20],
        "bare_assert_files": pure_physics["bare_assert_files"],
        "d433_body_argmax_hits": pure_physics["d433_body_argmax_hits"],
        "pure_physics_ast_audit": pure_physics,
        "live_runtime_sys_modules": live_sys,
        "clean": clean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify d433 seed disjointness, zero-assert, zero-argmax-in-body, AST & live sys.modules purity.")
    parser.add_argument("--out", type=str, default=str(_PKG_DIR / "artifacts" / "seed_disjointness.json"))
    args = parser.parse_args()
    report = run_disjointness_audit()
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "clean": report["clean"],
        "self_disjoint": report["self_disjoint"],
        "d431_disjoint": report["d431_disjoint"],
        "d432_disjoint": report["d432_disjoint"],
        "n_external_json_scanned": report["n_external_json_scanned"],
        "n_external_py_scanned": report["n_external_py_scanned"],
        "external_json_overlaps": len(report["external_json_overlaps"]),
        "external_py_overlaps": len(report["external_py_overlaps"]),
        "internal_dev_json_hits": len(report["internal_dev_json_hits"]),
        "n_executed_py_files_audited": report["pure_physics_ast_audit"]["n_files_scanned"],
        "bare_assert_files": len(report["bare_assert_files"]),
        "d433_body_argmax_hits": len(report["d433_body_argmax_hits"]),
        "pure_physics_ast_clean": report["pure_physics_ast_audit"]["clean"],
        "strict_banned_sys_modules_hits": report["live_runtime_sys_modules"]["strict_banned_sys_modules_hits"],
        "pickle_added_by_d433_imports": report["live_runtime_sys_modules"]["pickle_added_by_d433_imports"],
        "pickle_runtime_calls_traced": len(report["live_runtime_sys_modules"]["pickle_runtime_calls_traced"]),
        "live_zero_scipy_ml_autograd_pickle": report["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"],
    }, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
