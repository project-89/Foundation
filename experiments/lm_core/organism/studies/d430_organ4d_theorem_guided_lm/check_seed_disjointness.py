"""
Hermetic Seed Disjointness, Zero-Assert, Expanded Pure-Physics AST & Live `sys.modules` Auditor
(`check_seed_disjointness.py`).

Verifies:
  1. `DEV_SEEDS` (`43001..43004`) and `FRESH_SEEDS` (`43011..43030`) are strictly disjoint.
  2. Zero seed collisions against ALL external `*.json` (structured seed keys) and `*.py`
     (AST integer constants) across the ENTIRE repository (`experiments/lm_core/organism/studies/`
     and all other repo paths).
  3. Zero internal dev leakage: `artifacts/results_dev.json` contains zero occurrences of `FRESH_SEEDS`.
  4. Zero bare `ast.Assert` statements across ALL `d430/*.py` files AND ALL 6 read-only imported
     external `.py` modules (`d425_data.py`, `nematic_lohe.py`, `causal_nematic.py`,
     `sparse_coherence_capital.py`, `procrustes_gauge.py`, `fiber_bundle_lm.py`).
  5. Zero forbidden AI/ML, autograd, optimization, pickle, or discrete graph-search imports/submodules/symbols
     across ALL executed `.py` files (including `mlx`, `autograd`, `optax`, `flax`, `scipy.optimize`,
     `scipy.sparse.csgraph`, `torch`, `jax`, `tensorflow`, `sklearn`, `pickle`, `heapq`, etc.).
  6. Clean subprocess live `sys.modules` audit confirming zero ML/autograd/optimization libraries loaded at runtime.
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

from d430_data import EXTERNAL_READONLY_MODULES  # noqa: E402
from d430_tasks import DEV_SEEDS, FRESH_SEEDS  # noqa: E402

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

FORBIDDEN_SUBMODULES: frozenset[str] = frozenset({
    "scipy.optimize",
    "scipy.sparse.csgraph",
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
        files.append((f"d430/{fpath.relative_to(_PKG_DIR)}", fpath))
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        files.append((f"external/{label}", ext_path))
    return files


def audit_pure_physics_ast() -> dict[str, Any]:
    violations: list[dict[str, Any]] = []
    bare_asserts: list[dict[str, Any]] = []
    scanned: list[str] = []

    for label, fpath in _all_executed_python_files():
        scanned.append(label)
        if not fpath.is_file():
            violations.append({"file": label, "line": 0, "kind": "missing_file", "name": str(fpath)})
            continue
        tree = ast.parse(fpath.read_text(encoding="utf-8"))
        assert_lines: list[int] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Assert):
                assert_lines.append(int(node.lineno))
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    full_nm = alias.name.lower()
                    top = full_nm.split(".")[0]
                    if (
                        top in FORBIDDEN_IMPORTS
                        or full_nm in FORBIDDEN_SUBMODULES
                        or any(full_nm.startswith(sub + ".") for sub in FORBIDDEN_SUBMODULES)
                        or any(f in full_nm for f in FORBIDDEN_IDENTIFIERS)
                    ):
                        violations.append({"file": label, "line": int(node.lineno), "kind": "import", "name": alias.name})
            elif isinstance(node, ast.ImportFrom):
                mod = (node.module or "").lower()
                top = mod.split(".")[0] if mod else ""
                if (
                    top in FORBIDDEN_IMPORTS
                    or mod in FORBIDDEN_SUBMODULES
                    or any(mod.startswith(sub + ".") for sub in FORBIDDEN_SUBMODULES)
                    or any(f in mod for f in FORBIDDEN_IDENTIFIERS)
                ):
                    violations.append({"file": label, "line": int(node.lineno), "kind": "import_from", "name": mod})
                for alias in node.names:
                    nm = alias.name.lower()
                    combo = f"{mod}.{nm}" if mod else nm
                    if (
                        nm in FORBIDDEN_IMPORTS
                        or nm in FORBIDDEN_IDENTIFIERS
                        or combo in FORBIDDEN_SUBMODULES
                    ):
                        violations.append({"file": label, "line": int(node.lineno), "kind": "import_sym", "name": combo})
            elif isinstance(node, ast.FunctionDef):
                if node.name.lower() in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "func_def", "name": node.name})
            elif isinstance(node, ast.Name):
                if node.id.lower() in FORBIDDEN_IDENTIFIERS or node.id.lower() in FORBIDDEN_IMPORTS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "name", "name": node.id})
            elif isinstance(node, ast.Attribute):
                if node.attr.lower() in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "attr", "name": node.attr})
                if isinstance(node.value, ast.Name) and f"{node.value.id.lower()}.{node.attr.lower()}" in FORBIDDEN_SUBMODULES:
                    violations.append(
                        {"file": label, "line": int(node.lineno), "kind": "attr_submod", "name": f"{node.value.id}.{node.attr}"}
                    )
        if assert_lines:
            bare_asserts.append({"file": label, "lines": sorted(assert_lines)})

    return {
        "files_scanned": scanned,
        "n_files_scanned": len(scanned),
        "violations": violations,
        "bare_assert_files": bare_asserts,
        "clean": len(violations) == 0 and len(bare_asserts) == 0 and len(scanned) >= 12,
    }


def audit_live_sys_modules() -> dict[str, Any]:
    """Subprocess live runtime `sys.modules` audit after importing `d430_engine` + pillar check."""
    probe_code = (
        "import json, sys; "
        f"sys.path.insert(0, {str(_PKG_DIR)!r}); "
        "import d430_engine; "
        "inv = d430_engine.verify_all_organ4d_invariants(); "
        "mods = sorted(sys.modules.keys()); "
        "tops = sorted({m.split('.')[0] for m in mods}); "
        "print(json.dumps({'invariants_passed': inv['passed'], 'n_modules': len(mods), "
        "'top_level_modules': tops, "
        "'pm_zero_nn_modules': [m for m in mods if m.startswith('_pm_zero_nn')], "
        "'scipy_submodules': [m for m in mods if m.startswith('scipy.')]}))"
    )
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
    ml_ban = FORBIDDEN_IMPORTS - {"heapq", "pickle"}
    ml_hits = [m for m in live["top_level_modules"] if m.lower() in ml_ban] + [
        m
        for m in live["scipy_submodules"]
        if m.lower() in FORBIDDEN_SUBMODULES or m.lower().startswith("scipy.optimize.") or "csgraph" in m.lower()
    ]
    return {
        "invariants_passed": bool(live["invariants_passed"]),
        "n_total_loaded_modules": int(live["n_modules"]),
        "non_stdlib_top_level_modules": non_stdlib_tops,
        "pm_zero_nn_loaded": live["pm_zero_nn_modules"],
        "scipy_submodules_loaded": live["scipy_submodules"],
        "ml_autograd_opt_runtime_hits": ml_hits,
        "zero_ml_autograd_opt_confirmed": bool(len(ml_hits) == 0 and live["invariants_passed"]),
    }


def run_disjointness_audit() -> dict[str, Any]:
    repo_root = _PKG_DIR.parents[4]
    target_all = set(DEV_SEEDS) | set(FRESH_SEEDS)
    fresh_set = set(FRESH_SEEDS)
    self_disjoint = (set(DEV_SEEDS) & fresh_set) == set()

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
        and len(external_json_overlaps) == 0
        and len(external_py_overlaps) == 0
        and len(internal_dev_json_hits) == 0
        and bool(pure_physics["clean"])
        and bool(live_sys["zero_ml_autograd_opt_confirmed"])
    )

    return {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scan_root": str(repo_root),
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "self_disjoint": self_disjoint,
        "n_external_json_scanned": n_json,
        "n_external_py_scanned": n_py,
        "external_json_overlaps": external_json_overlaps,
        "external_py_overlaps": external_py_overlaps,
        "internal_dev_json_hits": internal_dev_json_hits[:20],
        "bare_assert_files": pure_physics["bare_assert_files"],
        "pure_physics_ast_audit": pure_physics,
        "live_runtime_sys_modules": live_sys,
        "clean": clean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify d430 seed disjointness, zero-assert, AST & live sys.modules purity.")
    parser.add_argument("--out", type=str, default=str(_PKG_DIR / "artifacts" / "seed_disjointness.json"))
    args = parser.parse_args()
    report = run_disjointness_audit()
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "clean": report["clean"],
        "n_external_json_scanned": report["n_external_json_scanned"],
        "n_external_py_scanned": report["n_external_py_scanned"],
        "external_json_overlaps": len(report["external_json_overlaps"]),
        "external_py_overlaps": len(report["external_py_overlaps"]),
        "internal_dev_json_hits": len(report["internal_dev_json_hits"]),
        "n_executed_py_files_audited": report["pure_physics_ast_audit"]["n_files_scanned"],
        "bare_assert_files": len(report["bare_assert_files"]),
        "pure_physics_ast_clean": report["pure_physics_ast_audit"]["clean"],
        "live_zero_ml_autograd_opt": report["live_runtime_sys_modules"]["zero_ml_autograd_opt_confirmed"],
    }, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
