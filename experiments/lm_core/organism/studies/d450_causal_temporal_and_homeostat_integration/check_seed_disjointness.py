"""
Hermetic Seed Disjointness (Covering `d400-d449`, Repo-Wide JSON/PY, & `platonic-manifolds`),
Zero-Assert, Strict Zero-Forbidden-AST (incl. `det`) & Zero-`"argmax"`-Text in `d450_body.py`,
Comprehensive `ast.If` + `ast.IfExp` + `np.where` Branch-Purity Audit (`Opus m1` cure!) on
`_run_cth4_arm` & `d450_body.py`, Pure-Physics AST Audit, and Live `sys.setprofile` Full-`evaluate_single_seed`
Runtime Purity Auditor (`check_seed_disjointness.py`) for Stage S10-B4 (`d450`).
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
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d450_probes import DEV_SEEDS, FRESH_SEEDS  # noqa: E402

# Verify strict disjointness across ALL prior stages d400..d449!
PRIOR_STAGE_SEEDS: dict[str, tuple[int, ...]] = {
    f"d{st}": tuple(
        [st * 100 + 1, st * 100 + 2, st * 100 + 3, st * 100 + 4, st * 100 + 5]
        + list(range(st * 100 + 11, st * 100 + 31))
    )
    for st in range(400, 450)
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

# Exact forbidden AST symbol set in d450_body.py (ranking, sorting, AND factorized linear algebra incl. det!)
BODY_FORBIDDEN_AST_SYMBOLS: frozenset[str] = frozenset({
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
        for k, v in val.items():
            _scan_recursive_any_int(v, target, hits, f"{loc}.{k}")
    elif isinstance(val, list):
        for idx, item in enumerate(val):
            _scan_recursive_any_int(item, target, hits, f"{loc}[{idx}]")


def _all_executed_python_files() -> list[tuple[str, Path]]:
    files: list[tuple[str, Path]] = []
    for fpath in sorted(_PKG_DIR.rglob("*.py")):
        files.append((f"d450/{fpath.relative_to(_PKG_DIR)}", fpath))
    return files


def _is_np_where_call(node: ast.AST) -> bool:
    if not isinstance(node, ast.Call):
        return False
    if isinstance(node.func, ast.Attribute) and node.func.attr == "where":
        return True
    if isinstance(node.func, ast.Name) and node.func.id == "where":
        return True
    return False


def audit_cth4_and_body_branch_purity() -> dict[str, Any]:
    """
    Comprehensive AST branch purity audit curing ALL `Opus m1` coverage holes:
      1. `_run_cth4_arm` in `d450_probes.py` has LITERAL ZERO `ast.If`, ZERO `ast.IfExp`,
         AND ZERO `np.where` calls!
      2. ALL functions in `d450_body.py` have ZERO `ast.If`, ZERO `ast.IfExp`, and ZERO `np.where`
         nodes referencing `regime`, `arm`, `phase_kind`, `arm_name`, `wire_mode`, OR ANY comparison
         (`<, <=, >, >=, ==, !=`) on temperature variables (`t`, `t_noise`, `t_val`, `t_tgt`, `t_live`).
    """
    cth4_if_lines: list[int] = []
    cth4_ifexp_lines: list[int] = []
    cth4_where_lines: list[int] = []
    cth4_found = False
    probes_path = _PKG_DIR / "d450_probes.py"
    if probes_path.is_file():
        ptree = ast.parse(probes_path.read_text(encoding="utf-8"))
        for node in ptree.body:
            if isinstance(node, ast.FunctionDef) and node.name == "_run_cth4_arm":
                cth4_found = True
                for sub in ast.walk(node):
                    if isinstance(sub, ast.If):
                        cth4_if_lines.append(int(sub.lineno))
                    elif isinstance(sub, ast.IfExp):
                        cth4_ifexp_lines.append(int(sub.lineno))
                    elif _is_np_where_call(sub):
                        cth4_where_lines.append(int(sub.lineno))

    body_bad_branches: list[dict[str, Any]] = []
    body_path = _PKG_DIR / "d450_body.py"
    banned_branch_names = {"regime", "arm", "phase_kind", "arm_name", "wire_mode"}
    temp_var_names = {"t", "t_noise", "t_val", "t_tgt", "t_live"}

    def _inspect_cond(expr: ast.AST, line: int, kind: str) -> None:
        names = {n.id.lower() for n in ast.walk(expr) if isinstance(n, ast.Name)}
        attrs = {n.attr.lower() for n in ast.walk(expr) if isinstance(n, ast.Attribute)}
        all_sym = names | attrs
        if all_sym & banned_branch_names:
            body_bad_branches.append({"line": line, "kind": kind, "reason": f"banned_name:{sorted(all_sym & banned_branch_names)}"})
        for cmp_node in ast.walk(expr):
            if isinstance(cmp_node, ast.Compare):
                cmp_names = {n.id.lower() for n in ast.walk(cmp_node) if isinstance(n, ast.Name)}
                if cmp_names & temp_var_names:
                    body_bad_branches.append({"line": line, "kind": kind, "reason": f"temp_cmp:{sorted(cmp_names & temp_var_names)}"})

    if body_path.is_file():
        btree = ast.parse(body_path.read_text(encoding="utf-8"))
        for node in ast.walk(btree):
            if isinstance(node, ast.If):
                _inspect_cond(node.test, int(node.lineno), "If")
            elif isinstance(node, ast.IfExp):
                _inspect_cond(node.test, int(node.lineno), "IfExp")
            elif _is_np_where_call(node) and len(node.args) >= 1:
                _inspect_cond(node.args[0], int(node.lineno), "np.where")

    clean = bool(
        cth4_found
        and len(cth4_if_lines) == 0
        and len(cth4_ifexp_lines) == 0
        and len(cth4_where_lines) == 0
        and len(body_bad_branches) == 0
    )
    return {
        "cth4_arm_found": cth4_found,
        "cth4_arm_if_count": len(cth4_if_lines),
        "cth4_arm_ifexp_count": len(cth4_ifexp_lines),
        "cth4_arm_where_count": len(cth4_where_lines),
        "cth4_arm_if_lines": cth4_if_lines,
        "cth4_arm_ifexp_lines": cth4_ifexp_lines,
        "cth4_arm_where_lines": cth4_where_lines,
        "body_bad_branch_hits": body_bad_branches,
        "clean": clean,
    }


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
        is_body_file = label == "d450/d450_body.py"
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
            elif isinstance(node, ast.FunctionDef):
                ln = node.name.lower()
                if ln in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "func_def", "name": node.name})
                if is_body_file and ln in BODY_FORBIDDEN_AST_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.name})
            elif isinstance(node, ast.Name):
                li = node.id.lower()
                if li in FORBIDDEN_IDENTIFIERS or li in FORBIDDEN_IMPORTS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "name", "name": node.id})
                if is_body_file and li in BODY_FORBIDDEN_AST_SYMBOLS:
                    body_forbidden_hits.append({"file": label, "line": int(node.lineno), "name": node.id})
            elif isinstance(node, ast.Attribute):
                la = node.attr.lower()
                if la in FORBIDDEN_IDENTIFIERS:
                    violations.append({"file": label, "line": int(node.lineno), "kind": "attr", "name": node.attr})
                if is_body_file and la in BODY_FORBIDDEN_AST_SYMBOLS:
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

    branch_audit = audit_cth4_and_body_branch_purity()
    return {
        "files_scanned": scanned,
        "n_files_scanned": len(scanned),
        "violations": violations,
        "bare_assert_files": bare_asserts,
        "d450_body_forbidden_hits": body_forbidden_hits,
        "d450_body_argmax_text_count": int(body_argmax_text_count),
        "cth4_and_body_branch_audit": branch_audit,
        "clean": (
            len(violations) == 0
            and len(bare_asserts) == 0
            and len(body_forbidden_hits) == 0
            and body_argmax_text_count == 0
            and bool(branch_audit["clean"])
            and len(scanned) >= 6
        ),
    }


def audit_live_evaluate_single_seed(seed: int = 45001) -> dict[str, Any]:
    """
    Fresh-subprocess `sys.setprofile` runtime audit tracing an ACTUAL full `evaluate_single_seed`
    execution (`45001` in dev mode; BOTH `45001` AND `45011` in fresh mode!), verifying ZERO
    `scipy`/ML/autograd/`pickle`/`_pickle` calls.
    """
    target_seed = int(seed)
    hp_path = _PKG_DIR / "artifacts" / "dev_selected_hyperparams.json"
    hp_path_str = str(hp_path) if hp_path.is_file() else ""
    code = "\n".join([
        "import json, pathlib, sys",
        "import numpy as np",
        "before_pickle = ('pickle' in sys.modules) or ('_pickle' in sys.modules)",
        "pickle_calls = []",
        "banned_calls = []",
        "strict_banned = {'scipy','torch','jax','tensorflow','sklearn','keras','transformers','datasets','pyarrow','mlx','autograd','optax','flax','dill','nltk','spacy'}",
        "def _prof(frame, event, arg):",
        "    if event == 'call':",
        "        mod = frame.f_globals.get('__name__', '') or ''",
        "        top = mod.split('.')[0].lower()",
        "        if top in ('pickle', '_pickle'):",
        "            pickle_calls.append(f'py:{mod}.{frame.f_code.co_name}')",
        "        elif top in strict_banned:",
        "            banned_calls.append(f'py:{mod}.{frame.f_code.co_name}')",
        "    elif event == 'c_call':",
        "        mod = getattr(arg, '__module__', '') or ''",
        "        top = mod.split('.')[0].lower()",
        "        if top in ('pickle', '_pickle'):",
        "            pickle_calls.append(f'c:{mod}.{getattr(arg, \"__name__\", str(arg))}')",
        "        elif top in strict_banned:",
        "            banned_calls.append(f'c:{mod}.{getattr(arg, \"__name__\", str(arg))}')",
        "sys.setprofile(_prof)",
        f"sys.path.insert(0, {str(_PKG_DIR)!r})",
        "import d450_body, d450_probes",
        f"hp_file = {hp_path_str!r}",
        "hp_doc = json.loads(pathlib.Path(hp_file).read_text(encoding='utf-8'))",
        f"row = d450_probes.evaluate_single_seed({target_seed}, hp_doc, d450_probes.D450Config(), run_unit_checks=True)",
        "sys.setprofile(None)",
        "hits = sorted([m for m in sys.modules if m.split('.')[0].lower() in strict_banned])",
        "after_pickle = ('pickle' in sys.modules) or ('_pickle' in sys.modules)",
        "print(json.dumps({",
        "  'evaluated_seed': int(row['seed']),",
        "  'unit_checks_passed': bool(row['body_unit_checks']['passed']),",
        "  'strict_banned_sys_modules_hits': hits,",
        "  'pickle_added_by_d450_eval': bool((not before_pickle) and after_pickle),",
        "  'pickle_runtime_calls_traced': pickle_calls[:10],",
        "  'banned_runtime_calls_traced': banned_calls[:10],",
        "}))",
    ])
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    env["VECLIB_MAXIMUM_THREADS"] = "1"
    env["NUMEXPR_NUM_THREADS"] = "1"
    proc = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, check=True)
    live = json.loads(proc.stdout)
    confirmed = bool(
        live["evaluated_seed"] == target_seed
        and live["unit_checks_passed"]
        and len(live["strict_banned_sys_modules_hits"]) == 0
        and (not live["pickle_added_by_d450_eval"])
        and len(live["pickle_runtime_calls_traced"]) == 0
        and len(live["banned_runtime_calls_traced"]) == 0
    )
    return {
        "evaluated_seed": int(live["evaluated_seed"]),
        "unit_checks_passed": bool(live["unit_checks_passed"]),
        "strict_banned_sys_modules_hits": live["strict_banned_sys_modules_hits"],
        "pickle_added_by_d450_eval": bool(live["pickle_added_by_d450_eval"]),
        "pickle_runtime_calls_traced": live["pickle_runtime_calls_traced"],
        "banned_runtime_calls_traced": live["banned_runtime_calls_traced"],
        "zero_scipy_ml_autograd_pickle_confirmed": confirmed,
    }


def run_disjointness_audit(
    *,
    include_fresh_live_profile: bool = False,
    reuse_live_dev: dict[str, Any] | None = None,
) -> dict[str, Any]:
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

    pure_physics = audit_pure_physics_ast()
    live_dev = reuse_live_dev if reuse_live_dev is not None else audit_live_evaluate_single_seed(DEV_SEEDS[0])
    live_fresh = audit_live_evaluate_single_seed(FRESH_SEEDS[0]) if include_fresh_live_profile else None
    live_ok = bool(
        live_dev["zero_scipy_ml_autograd_pickle_confirmed"]
        and (live_fresh is None or live_fresh["zero_scipy_ml_autograd_pickle_confirmed"])
    )
    clean = bool(
        self_disjoint
        and all(prior_disjoint.values())
        and len(external_json_overlaps) == 0
        and len(external_py_overlaps) == 0
        and len(internal_dev_json_hits) == 0
        and bool(pure_physics["clean"])
        and live_ok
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
        "d450_body_forbidden_hits": pure_physics["d450_body_forbidden_hits"],
        "d450_body_argmax_text_count": int(pure_physics["d450_body_argmax_text_count"]),
        "cth4_and_body_branch_audit": pure_physics["cth4_and_body_branch_audit"],
        "pure_physics_ast_audit": pure_physics,
        "live_runtime_evaluate_dev_seed": live_dev,
        "live_runtime_evaluate_fresh_seed": live_fresh,
        "live_runtime_all_clean": live_ok,
        "clean": clean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify d450 seed disjointness (d400-d449), zero-assert, zero-forbidden-AST, full If/IfExp/where branch purity, and live sys.setprofile purity."
    )
    parser.add_argument("--out", type=str, default=str(_PKG_DIR / "artifacts" / "seed_disjointness.json"))
    parser.add_argument("--include-fresh-profile", action="store_true")
    args = parser.parse_args()
    report = run_disjointness_audit(include_fresh_live_profile=bool(args.include_fresh_profile))
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    br = report["cth4_and_body_branch_audit"]
    print(json.dumps({
        "clean": report["clean"],
        "self_disjoint": report["self_disjoint"],
        "n_prior_stages_checked": report["n_prior_stages_checked"],
        "all_prior_stages_disjoint": report["all_prior_stages_disjoint"],
        "n_external_json_scanned": report["n_external_json_scanned"],
        "n_external_py_scanned": report["n_external_py_scanned"],
        "external_json_overlaps": len(report["external_json_overlaps"]),
        "external_py_overlaps": len(report["external_py_overlaps"]),
        "internal_dev_json_hits": len(report["internal_dev_json_hits"]),
        "n_executed_py_files_audited": report["pure_physics_ast_audit"]["n_files_scanned"],
        "bare_assert_files": len(report["bare_assert_files"]),
        "d450_body_forbidden_hits": len(report["d450_body_forbidden_hits"]),
        "d450_body_argmax_text_count": report["d450_body_argmax_text_count"],
        "cth4_arm_if_ifexp_where": [br["cth4_arm_if_count"], br["cth4_arm_ifexp_count"], br["cth4_arm_where_count"]],
        "body_bad_branch_hits": len(br["body_bad_branch_hits"]),
        "pure_physics_ast_clean": report["pure_physics_ast_audit"]["clean"],
        "live_runtime_all_clean": report["live_runtime_all_clean"],
    }, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
