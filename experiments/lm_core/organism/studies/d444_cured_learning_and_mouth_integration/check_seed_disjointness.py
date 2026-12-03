"""
Hermetic Seed Disjointness (`d400-d443`, Repo-Wide JSON/PY, & `platonic-manifolds`),
Zero-Assert, Strict Zero-Forbidden-AST & Zero-"argmax"-Text Audit on `d444_body.py`,
Pure-Physics AST Audit, and Live `sys.setprofile` (`call` & `c_call`) Full-Seed Runtime Auditor
(`check_seed_disjointness.py`) for Stage S10-A2 (`d444`).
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

from d444_probes import DEV_SEEDS, FRESH_SEEDS  # noqa: E402
from d444_vault import EXTERNAL_READONLY_MODULES  # noqa: E402

# Verify strict disjointness across ALL prior d400..d443 stages!
PRIOR_STAGE_SEEDS: dict[str, tuple[int, ...]] = {
    f"d{st}": tuple(
        [st * 100 + 1, st * 100 + 2, st * 100 + 3, st * 100 + 4, st * 100 + 5]
        + list(range(st * 100 + 11, st * 100 + 31))
    )
    for st in range(400, 444)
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
    "_pickle",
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

# Mandatory 16 forbidden AST symbols in d444_body.py (+ disguised ranking aliases)
BODY_FORBIDDEN_SYMBOLS: frozenset[str] = frozenset({
    "argmax",
    "argmin",
    "argsort",
    "argpartition",
    "partition",
    "sorted",
    "sort",
    "svd",
    "eigh",
    "eig",
    "qr",
    "cholesky",
    "pinv",
    "lstsq",
    "solve",
    "det",
    "eigvals",
    "eigvalsh",
    "slogdet",
    "expm_skew_so_d",
    "make_haar_so_d",
    "_insertion_sort_floats",
    "insertion_sort",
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
        files.append((f"d444/{fpath.relative_to(_PKG_DIR)}", fpath))
    for label, ext_path in sorted(EXTERNAL_READONLY_MODULES.items()):
        files.append((f"external/{label}", ext_path))
    return files


def audit_pure_physics_ast() -> dict[str, Any]:
    violations: list[dict[str, Any]] = []
    bare_asserts: list[dict[str, Any]] = []
    body_forbidden_hits: list[dict[str, Any]] = []
    body_argmax_text_count = 0
    scanned: list[str] = []

    for label, fpath in _all_executed_python_files():
        scanned.append(label)
        if not fpath.is_file():
            violations.append({"file": label, "line": 0, "kind": "missing_file", "name": str(fpath)})
            continue
        src = fpath.read_text(encoding="utf-8")
        tree = ast.parse(src)
        assert_lines: list[int] = []
        is_body_file = label == "d444/d444_body.py"
        if is_body_file:
            body_argmax_text_count = src.lower().count("argmax")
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
                    if is_body_file and nm in BODY_FORBIDDEN_SYMBOLS:
                        body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": alias.name})
            elif isinstance(node, ast.FunctionDef):
                ln = node.name.lower()
                if ln in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "func_def", "name": node.name})
                if is_body_file and ln in BODY_FORBIDDEN_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.name})
            elif isinstance(node, ast.Name):
                li = node.id.lower()
                if li in FORBIDDEN_IDENTIFIERS or li in FORBIDDEN_IMPORTS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "name", "name": node.id})
                if is_body_file and li in BODY_FORBIDDEN_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.id})
            elif isinstance(node, ast.Attribute):
                la = node.attr.lower()
                if la in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "attr", "name": node.attr})
                if is_body_file and la in BODY_FORBIDDEN_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.attr})
            elif is_body_file and isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id in ("max", "min"):
                    has_key_kw = any(kw.arg == "key" for kw in node.keywords)
                    has_range_or_gen = any(
                        isinstance(a, ast.GeneratorExp)
                        or (isinstance(a, ast.Call) and isinstance(a.func, ast.Name) and a.func.id == "range")
                        for a in node.args
                    )
                    if has_key_kw or has_range_or_gen:
                        body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": f"disguised_{node.func.id}"})
        if assert_lines:
            bare_asserts.append({"file": label, "lines": sorted(assert_lines)})

    return {
        "files_scanned": scanned,
        "n_files_scanned": len(scanned),
        "violations": violations,
        "bare_assert_files": bare_asserts,
        "d444_body_forbidden_hits": body_forbidden_hits,
        "d444_body_argmax_text_count": int(body_argmax_text_count),
        "clean": (
            len(violations) == 0
            and len(bare_asserts) == 0
            and len(body_forbidden_hits) == 0
            and body_argmax_text_count == 0
            and len(scanned) >= 10
        ),
    }


def audit_live_sys_modules_full_seed(hp_path: Path | None = None, seed: int = 44401) -> dict[str, Any]:
    """
    Fresh-subprocess runtime `sys.setprofile` (`call` & `c_call`) audit over a **FULL**
    `evaluate_single_seed(seed, hp, D444Config(), run_unit_checks=True)` execution (cures Neon d442 m5!):
      - Verifies ZERO `scipy`/ML/autograd/`pickle`/`_pickle` module loads or runtime calls.
      - Verifies ZERO calls from `d444_body` into banned matrix factorizations or sort/argmax ops.
    """
    hp_path_str = str(hp_path) if (hp_path is not None and hp_path.is_file()) else ""
    code = "\n".join([
        "import json, pathlib, sys",
        "import numpy as np",
        "before_pickle = ('pickle' in sys.modules) or ('_pickle' in sys.modules)",
        "pickle_calls = []",
        "body_banned_calls = []",
        "BANNED_BODY_FUNCS = {'argmax','argmin','argsort','argpartition','partition','sorted','sort','svd','eigh','eig','qr','cholesky','pinv','lstsq','solve','det','eigvals','eigvalsh'}",
        "def _prof(frame, event, arg):",
        "    if event == 'call':",
        "        mod = frame.f_globals.get('__name__', '')",
        "        fn = frame.f_code.co_name",
        "        if mod in ('pickle', '_pickle') or mod.startswith('pickle.'):",
        "            pickle_calls.append(f'py:{mod}.{fn}')",
        "        if fn in BANNED_BODY_FUNCS:",
        "            caller = frame.f_back",
        "            if caller is not None and caller.f_globals.get('__name__', '') == 'd444_body':",
        "                body_banned_calls.append(f'py:{mod}.{fn}')",
        "    elif event == 'c_call':",
        "        mod = getattr(arg, '__module__', '') or ''",
        "        fn = getattr(arg, '__name__', str(arg))",
        "        if mod in ('pickle', '_pickle') or mod.startswith('pickle.'):",
        "            pickle_calls.append(f'c:{mod}.{fn}')",
        "        if fn in BANNED_BODY_FUNCS and frame.f_globals.get('__name__', '') == 'd444_body':",
        "            body_banned_calls.append(f'c:{mod}.{fn}')",
        "sys.setprofile(_prof)",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "import d444_vault, d444_body, d444_probes",
        "inv = d444_body.verify_s10a2_body_unit_checks()",
        f"hp_p = {hp_path_str!r}",
        "full_seed_profiled = False",
        "if hp_p:",
        "    hp = json.loads(pathlib.Path(hp_p).read_text(encoding='utf-8'))",
        f"    _row = d444_probes.evaluate_single_seed({int(seed)}, hp, d444_probes.D444Config(), run_unit_checks=True)",
        "    full_seed_profiled = bool(_row is not None and _row['seed'] == " + str(int(seed)) + ")",
        "sys.setprofile(None)",
        "strict_banned = {'scipy','torch','jax','tensorflow','sklearn','keras','transformers','datasets','pyarrow','mlx','autograd','optax','flax','dill','nltk','spacy'}",
        "hits = sorted([m for m in sys.modules if m.split('.')[0].lower() in strict_banned])",
        "after_pickle = ('pickle' in sys.modules) or ('_pickle' in sys.modules)",
        "print(json.dumps({",
        "  'unit_checks_passed': bool(inv['passed']),",
        "  'full_seed_profiled': bool(full_seed_profiled),",
        "  'profiled_seed': " + str(int(seed)) + ",",
        "  'strict_banned_sys_modules_hits': hits,",
        "  'pickle_added_by_d444_imports': bool((not before_pickle) and after_pickle),",
        "  'pickle_runtime_calls_traced': pickle_calls[:10],",
        "  'body_banned_runtime_calls_traced': body_banned_calls[:10],",
        "}))",
    ])
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True)
    live = json.loads(proc.stdout)
    confirmed = bool(
        live["unit_checks_passed"]
        and (live["full_seed_profiled"] if hp_path_str else True)
        and len(live["strict_banned_sys_modules_hits"]) == 0
        and (not live["pickle_added_by_d444_imports"])
        and len(live["pickle_runtime_calls_traced"]) == 0
        and len(live["body_banned_runtime_calls_traced"]) == 0
    )
    return {
        "unit_checks_passed": bool(live["unit_checks_passed"]),
        "full_seed_profiled": bool(live["full_seed_profiled"]),
        "profiled_seed": int(live["profiled_seed"]),
        "strict_banned_sys_modules_hits": live["strict_banned_sys_modules_hits"],
        "pickle_added_by_d444_imports": bool(live["pickle_added_by_d444_imports"]),
        "pickle_runtime_calls_traced": live["pickle_runtime_calls_traced"],
        "body_banned_runtime_calls_traced": live["body_banned_runtime_calls_traced"],
        "zero_scipy_ml_autograd_pickle_confirmed": confirmed,
    }


def run_disjointness_audit(*, hp_path: Path | None = None, profile_seed: int = 44401) -> dict[str, Any]:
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

    hp_json = _PKG_DIR / "artifacts" / "dev_selected_hyperparams.json"
    if hp_json.exists():
        hp_data = json.loads(hp_json.read_text(encoding="utf-8"))
        _scan_recursive_any_int(hp_data, fresh_set, internal_dev_json_hits)

    eff_hp = hp_path if hp_path is not None else (hp_json if hp_json.is_file() else None)
    pure_physics = audit_pure_physics_ast()
    live_sys = audit_live_sys_modules_full_seed(hp_path=eff_hp, seed=profile_seed)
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
        "n_prior_stages_checked": len(prior_disjoint),
        "all_prior_stages_disjoint": all(prior_disjoint.values()),
        "n_external_json_scanned": n_json,
        "n_external_py_scanned": n_py,
        "external_json_overlaps": external_json_overlaps,
        "external_py_overlaps": external_py_overlaps,
        "internal_dev_json_hits": internal_dev_json_hits[:20],
        "bare_assert_files": pure_physics["bare_assert_files"],
        "d444_body_forbidden_hits": pure_physics["d444_body_forbidden_hits"],
        "d444_body_argmax_text_count": int(pure_physics["d444_body_argmax_text_count"]),
        "pure_physics_ast_audit": pure_physics,
        "live_runtime_sys_modules": live_sys,
        "clean": clean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify d444 seed disjointness, zero-assert, zero-forbidden-AST/text in body, and live full-seed purity."
    )
    parser.add_argument("--out", type=str, default=str(_PKG_DIR / "artifacts" / "seed_disjointness.json"))
    parser.add_argument("--profile-seed", type=int, default=44401)
    args = parser.parse_args()
    report = run_disjointness_audit(profile_seed=int(args.profile_seed))
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "clean": report["clean"],
        "self_disjoint": report["self_disjoint"],
        "n_prior_stages_checked": report["n_prior_stages_checked"],
        "all_prior_stages_disjoint": report["all_prior_stages_disjoint"],
        "external_json_overlaps": len(report["external_json_overlaps"]),
        "external_py_overlaps": len(report["external_py_overlaps"]),
        "internal_dev_json_hits": len(report["internal_dev_json_hits"]),
        "n_executed_py_files_audited": report["pure_physics_ast_audit"]["n_files_scanned"],
        "bare_assert_files": len(report["bare_assert_files"]),
        "d444_body_forbidden_hits": len(report["d444_body_forbidden_hits"]),
        "d444_body_argmax_text_count": report["d444_body_argmax_text_count"],
        "full_seed_profiled": report["live_runtime_sys_modules"]["full_seed_profiled"],
        "live_zero_scipy_ml_autograd_pickle": report["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"],
    }, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
