"""
Hermetic Seed Disjointness, Zero-Assert & Pure-Physics AST Hygiene Auditor (`check_seed_disjointness.py`).

Verifies:
  1. `DEV_SEEDS` ([42001, 42002, 42003]) and `FRESH_SEEDS` (42011..42030) are strictly disjoint.
  2. Zero collisions against all external `*.json` (structured seed keys) and `*.py`
     (AST integer constants) files across the entire `foundation-frontier/` repository.
  3. Zero internal dev-leakage: `artifacts/results_dev.json` contains zero occurrences of `FRESH_SEEDS`.
  4. Zero bare `ast.Assert` statements across ALL `.py` files in `d420_egocentric_bells_maze/`.
  5. Zero forbidden AI/ML or discrete graph-search imports/symbols (`torch`, `jax`, `tensorflow`,
     `sklearn`, `keras`, `heapq`, `deque`, `csgraph`, `networkx`, `dijkstra`, `astar`,
     `shortest_path`, `floyd_warshall`, `bfs`, `dfs`, `PriorityQueue`) across ALL core
     organism/world/task files (`d420_engine.py`, `d420_world.py`, `d420_tasks.py`).

Zero bare `assert` statements.
"""
from __future__ import annotations

import argparse
import ast
import datetime
import json
import os
import sys
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d420_tasks import DEV_SEEDS, FRESH_SEEDS  # noqa: E402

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
    "heapq",
    "networkx",
    "igraph",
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

CORE_PHYSICS_FILES: tuple[str, ...] = (
    "d420_engine.py",
    "d420_world.py",
    "d420_tasks.py",
)

_SKIP_DIRS: frozenset[str] = frozenset({
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".numba_cache",
    "dist",
    "build",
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


def audit_pure_physics_ast() -> dict[str, Any]:
    """AST-level audit verifying zero AI/ML libraries and zero discrete graph-search primitives."""
    violations: list[dict[str, Any]] = []
    scanned: list[str] = []
    for fname in CORE_PHYSICS_FILES:
        fpath = _PKG_DIR / fname
        if not fpath.is_file():
            continue
        scanned.append(fname)
        tree = ast.parse(fpath.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    top = alias.name.split(".")[0].lower()
                    if top in FORBIDDEN_IMPORTS or any(f in alias.name.lower() for f in FORBIDDEN_IDENTIFIERS):
                        violations.append({"file": fname, "line": int(node.lineno), "kind": "import", "name": alias.name})
            elif isinstance(node, ast.ImportFrom):
                mod = (node.module or "").lower()
                top = mod.split(".")[0] if mod else ""
                if top in FORBIDDEN_IMPORTS or any(f in mod for f in FORBIDDEN_IDENTIFIERS):
                    violations.append({"file": fname, "line": int(node.lineno), "kind": "import_from", "name": mod})
                for alias in node.names:
                    nm = alias.name.lower()
                    if nm in FORBIDDEN_IMPORTS or nm in FORBIDDEN_IDENTIFIERS:
                        violations.append({"file": fname, "line": int(node.lineno), "kind": "import_sym", "name": alias.name})
            elif isinstance(node, ast.FunctionDef):
                if node.name.lower() in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": fname, "line": int(node.lineno), "kind": "func_def", "name": node.name})
            elif isinstance(node, ast.Name):
                if node.id.lower() in FORBIDDEN_IDENTIFIERS or node.id.lower() in FORBIDDEN_IMPORTS:
                    violations.append({"file": fname, "line": int(node.lineno), "kind": "name", "name": node.id})
            elif isinstance(node, ast.Attribute):
                if node.attr.lower() in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": fname, "line": int(node.lineno), "kind": "attr", "name": node.attr})
    return {
        "files_scanned": scanned,
        "violations": violations,
        "clean": len(violations) == 0 and len(scanned) == len(CORE_PHYSICS_FILES),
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

    bare_asserts: list[dict[str, Any]] = []
    for pf in sorted(_PKG_DIR.rglob("*.py")):
        tree = ast.parse(pf.read_text(encoding="utf-8"))
        lines = [int(n.lineno) for n in ast.walk(tree) if isinstance(n, ast.Assert)]
        if lines:
            bare_asserts.append({"file": str(pf.relative_to(_PKG_DIR)), "lines": sorted(lines)})

    pure_physics = audit_pure_physics_ast()

    clean = bool(
        self_disjoint
        and len(external_json_overlaps) == 0
        and len(external_py_overlaps) == 0
        and len(internal_dev_json_hits) == 0
        and len(bare_asserts) == 0
        and bool(pure_physics["clean"])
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
        "bare_assert_files": bare_asserts,
        "pure_physics_ast_audit": pure_physics,
        "clean": clean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify d420 seed disjointness, zero-assert, and pure-physics AST hygiene.")
    parser.add_argument(
        "--out",
        type=str,
        default=str(_PKG_DIR / "artifacts" / "seed_disjointness.json"),
        help="Output JSON report path.",
    )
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
        "bare_assert_files": len(report["bare_assert_files"]),
        "pure_physics_ast_clean": report["pure_physics_ast_audit"]["clean"],
    }, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
