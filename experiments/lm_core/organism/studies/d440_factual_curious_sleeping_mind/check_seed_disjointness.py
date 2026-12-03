"""
Hermetic Seed Disjointness (Including `d390-d439`, Repo-Wide JSON/PY, & `EXP-NEXT` Receipts),
Zero-Assert, Strict Zero-Argmax/Zero-Sort-in-`d440_body.py`, Zero-`source_6grams`-Peeking,
Zero-External-Side-Dict (`page_roles_by_id`), Pure-Physics AST Audit (incl. `clr_runtime/__init__.py`!),
& Live `sys.modules` + `sys.setprofile` Auditor (`check_seed_disjointness.py`) for Stage S9 (`d440`).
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

from d440_data import EXTERNAL_READONLY_MODULES  # noqa: E402
from d440_probes import DEV_SEEDS, FRESH_SEEDS  # noqa: E402

PRIOR_STAGE_SEEDS: dict[str, tuple[int, ...]] = {
    "d431": tuple([43101, 43102, 43103, 43104] + list(range(43111, 43131))),
    "d432": tuple([43201, 43202, 43203, 43204] + list(range(43211, 43231))),
    "d433": tuple([43301, 43302, 43303, 43304] + list(range(43311, 43331))),
    "d434": tuple([43401, 43402, 43403, 43404] + list(range(43411, 43431))),
    "d435": tuple([43501, 43502, 43503, 43504] + list(range(43511, 43531))),
    "d436": tuple([43601, 43602, 43603, 43604] + list(range(43611, 43631))),
    "d437": tuple([43701, 43702, 43703, 43704] + list(range(43711, 43731))),
    "d438": tuple([43801, 43802, 43803, 43804] + list(range(43811, 43831))),
    "d439": tuple([43901, 43902, 43903, 43904, 43905] + list(range(43911, 43931))),
}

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
    "nltk",
    "spacy",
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

# Literal ZERO explicit, disguised, OR manual sort/ranking symbols anywhere in d440_body.py!
BODY_FORBIDDEN_RANKING_SYMBOLS: frozenset[str] = frozenset({
    "argmax",
    "argmin",
    "argsort",
    "argpartition",
    "partition",
    "sorted",
    "sort",
    "_insertion_sort_floats",
    "insertion_sort",
    "best_k",
    "best_idx",
    "best_i",
    "best_s",
    "best_gap",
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
        for k, v in obj_items(val):
            _scan_recursive_any_int(v, target, hits, f"{loc}.{k}")
    elif isinstance(val, list):
        for idx, item in enumerate(val):
            _scan_recursive_any_int(item, target, hits, f"{loc}[{idx}]")


def obj_items(d: dict[Any, Any]) -> Any:
    return d.items()


def _all_executed_python_files() -> list[tuple[str, Path]]:
    files: list[tuple[str, Path]] = []
    for fpath in sorted(_PKG_DIR.rglob("*.py")):
        files.append((f"d440/{fpath.relative_to(_PKG_DIR)}", fpath))
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        files.append((f"external/{label}", ext_path))
    return files


def audit_pure_physics_ast() -> dict[str, Any]:
    violations: list[dict[str, Any]] = []
    bare_asserts: list[dict[str, Any]] = []
    body_argmax_hits: list[dict[str, Any]] = []
    source_peek_hits: list[dict[str, Any]] = []
    side_dict_hits: list[dict[str, Any]] = []
    scanned: list[str] = []

    for label, fpath in _all_executed_python_files():
        scanned.append(label)
        if not fpath.is_file():
            violations.append({"file": label, "line": 0, "kind": "missing_file", "name": str(fpath)})
            continue
        src = fpath.read_text(encoding="utf-8")
        tree = ast.parse(src)
        assert_lines: list[int] = []
        is_body_file = label == "d440/d440_body.py"
        is_d440_file = label.startswith("d440/")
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
                ln = node.name.lower()
                if ln in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "func_def", "name": node.name})
                if is_body_file and ln in BODY_FORBIDDEN_RANKING_SYMBOLS:
                    body_argmax_hits.append({"file": label, "line": int(node.lineno), "name": node.name})
                if is_d440_file and "source_6g" in ln:
                    source_peek_hits.append({"file": label, "line": int(node.lineno), "name": node.name})
                if is_d440_file and "page_roles_by_id" in ln:
                    side_dict_hits.append({"file": label, "line": int(node.lineno), "name": node.name})
            elif isinstance(node, ast.arg):
                la = node.arg.lower()
                if is_d440_file and "source_6g" in la:
                    source_peek_hits.append({"file": label, "line": int(node.lineno), "name": node.arg})
                if is_d440_file and "page_roles_by_id" in la:
                    side_dict_hits.append({"file": label, "line": int(node.lineno), "name": node.arg})
            elif isinstance(node, ast.Name):
                li = node.id.lower()
                if li in FORBIDDEN_IDENTIFIERS or li in FORBIDDEN_IMPORTS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "name", "name": node.id})
                if is_body_file and li in BODY_FORBIDDEN_RANKING_SYMBOLS:
                    body_argmax_hits.append({"file": label, "line": int(node.lineno), "name": node.id})
                if is_d440_file and "source_6g" in li:
                    source_peek_hits.append({"file": label, "line": int(node.lineno), "name": node.id})
                if is_d440_file and "page_roles_by_id" in li:
                    side_dict_hits.append({"file": label, "line": int(node.lineno), "name": node.id})
            elif isinstance(node, ast.Attribute):
                la = node.attr.lower()
                if la in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "attr", "name": node.attr})
                if is_body_file and la in BODY_FORBIDDEN_RANKING_SYMBOLS:
                    body_argmax_hits.append({"file": label, "line": int(node.lineno), "name": node.attr})
                if is_d440_file and "source_6g" in la:
                    source_peek_hits.append({"file": label, "line": int(node.lineno), "name": node.attr})
                if is_d440_file and "page_roles_by_id" in la:
                    side_dict_hits.append({"file": label, "line": int(node.lineno), "name": node.attr})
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
        "d440_body_argmax_hits": body_argmax_hits,
        "d440_source_peek_hits": source_peek_hits,
        "d440_side_dict_hits": side_dict_hits,
        "clean": (
            len(violations) == 0
            and len(bare_asserts) == 0
            and len(body_argmax_hits) == 0
            and len(source_peek_hits) == 0
            and len(side_dict_hits) == 0
            and len(scanned) >= 20
        ),
    }


def audit_live_sys_modules() -> dict[str, Any]:
    """Fresh-subprocess runtime audit verifying ZERO scipy/ML/autograd/pickle imports or runtime calls."""
    code = "\n".join([
        "import json, sys",
        "import numpy as np",
        "before_pickle = 'pickle' in sys.modules",
        "pickle_calls = []",
        "def _prof(frame, event, arg):",
        "    if event == 'call':",
        "        mod = frame.f_globals.get('__name__', '')",
        "        if mod == 'pickle' or mod.startswith('pickle.'):",
        "            pickle_calls.append(f'{mod}.{frame.f_code.co_name}')",
        "sys.setprofile(_prof)",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "import d440_data, d440_body, d440_voice, d440_probes",
        "inv = d440_body.verify_all_stage_s9_body_invariants()",
        "sys.setprofile(None)",
        "strict_banned = {'scipy','torch','jax','tensorflow','sklearn','keras','transformers','datasets','pyarrow','mlx','autograd','optax','flax','dill','nltk','spacy'}",
        "hits = sorted([m for m in sys.modules if m.split('.')[0].lower() in strict_banned])",
        "after_pickle = 'pickle' in sys.modules",
        "print(json.dumps({",
        "  'invariants_passed': bool(inv['passed']),",
        "  'strict_banned_sys_modules_hits': hits,",
        "  'pickle_added_by_d440_imports': bool((not before_pickle) and after_pickle),",
        "  'pickle_runtime_calls_traced': pickle_calls[:10],",
        "}))",
    ])
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True)
    live = json.loads(proc.stdout)
    confirmed = bool(
        live["invariants_passed"]
        and len(live["strict_banned_sys_modules_hits"]) == 0
        and (not live["pickle_added_by_d440_imports"])
        and len(live["pickle_runtime_calls_traced"]) == 0
    )
    return {
        "invariants_passed": bool(live["invariants_passed"]),
        "strict_banned_sys_modules_hits": live["strict_banned_sys_modules_hits"],
        "pickle_added_by_d440_imports": bool(live["pickle_added_by_d440_imports"]),
        "pickle_runtime_calls_traced": live["pickle_runtime_calls_traced"],
        "zero_scipy_ml_autograd_pickle_confirmed": confirmed,
    }


def run_disjointness_audit() -> dict[str, Any]:
    repo_root = _PKG_DIR.parents[4]
    target_all = set(DEV_SEEDS) | set(FRESH_SEEDS)
    fresh_set = set(FRESH_SEEDS)
    self_disjoint = (set(DEV_SEEDS) & fresh_set) == set()
    prior_disjoint = {k: (target_all & set(v)) == set() for k, v in PRIOR_STAGE_SEEDS.items()}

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

    pm_exp_dir = Path("/Users/parzival/workspace/oneirocom/project89/coherence-lattice/platonic-manifolds/experiments")
    if pm_exp_dir.is_dir():
        for jpath in sorted(pm_exp_dir.rglob("*.json")):
            if jpath.stat().st_size > 15_000_000:
                continue
            n_json += 1
            try:
                data = json.loads(jpath.read_text(encoding="utf-8"))
            except Exception:
                continue
            hits_pm: list[tuple[str, int]] = []
            _collect_json_seeds(data, target_all, hits_pm)
            if hits_pm:
                external_json_overlaps.append({"file": str(jpath), "hits": hits_pm[:10]})

    dev_json = _PKG_DIR / "artifacts" / "results_dev.json"
    internal_dev_json_hits: list[tuple[str, int]] = []
    if dev_json.exists():
        data = json.loads(dev_json.read_text(encoding="utf-8"))
        _scan_recursive_any_int(data, fresh_set, internal_dev_json_hits)

    pure_physics = audit_pure_physics_ast()
    live_sys = audit_live_sys_modules()
    clean = bool(
        self_disjoint
        and all(prior_disjoint.values())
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
        "prior_stages_disjoint": prior_disjoint,
        "n_external_json_scanned": n_json,
        "n_external_py_scanned": n_py,
        "external_json_overlaps": external_json_overlaps,
        "external_py_overlaps": external_py_overlaps,
        "internal_dev_json_hits": internal_dev_json_hits[:20],
        "bare_assert_files": pure_physics["bare_assert_files"],
        "d440_body_argmax_hits": pure_physics["d440_body_argmax_hits"],
        "d440_source_peek_hits": pure_physics["d440_source_peek_hits"],
        "d440_side_dict_hits": pure_physics["d440_side_dict_hits"],
        "pure_physics_ast_audit": pure_physics,
        "live_runtime_sys_modules": live_sys,
        "clean": clean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify d440 seed disjointness, zero-assert, zero-argmax-in-body, zero-source-peek, zero-side-dict, AST & live purity."
    )
    parser.add_argument("--out", type=str, default=str(_PKG_DIR / "artifacts" / "seed_disjointness.json"))
    args = parser.parse_args()
    report = run_disjointness_audit()
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "clean": report["clean"],
        "self_disjoint": report["self_disjoint"],
        "prior_stages_disjoint": report["prior_stages_disjoint"],
        "n_external_json_scanned": report["n_external_json_scanned"],
        "n_external_py_scanned": report["n_external_py_scanned"],
        "external_json_overlaps": len(report["external_json_overlaps"]),
        "external_py_overlaps": len(report["external_py_overlaps"]),
        "internal_dev_json_hits": len(report["internal_dev_json_hits"]),
        "n_executed_py_files_audited": report["pure_physics_ast_audit"]["n_files_scanned"],
        "bare_assert_files": len(report["bare_assert_files"]),
        "d440_body_argmax_hits": len(report["d440_body_argmax_hits"]),
        "d440_source_peek_hits": len(report["d440_source_peek_hits"]),
        "d440_side_dict_hits": len(report["d440_side_dict_hits"]),
        "pure_physics_ast_clean": report["pure_physics_ast_audit"]["clean"],
        "live_zero_scipy_ml_autograd_pickle": report["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"],
    }, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
