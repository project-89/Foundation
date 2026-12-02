"""
Hermetic Seed Disjointness (Including `d431-d436` + Entire Repo), Zero-Assert, Strict
Zero-Argmax/Zero-Sort-in-Body (Explicit, Disguised, & Manual-Sort/Best-Index), Automated
Docstring-and-Signature-vs-Config Hyperparameter Parity CI Gate (`d436 m4` Cure), Expanded
Pure-Physics AST & Full-Suite Live `sys.modules` + `sys.setprofile` Auditor
(`check_seed_disjointness.py`) for Stage S6 (`d437`).
"""
from __future__ import annotations

import argparse
import ast
import datetime
import inspect
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d437_body import LivingMindS6Body, S6BodyConfig  # noqa: E402
from d437_data import EXTERNAL_READONLY_MODULES  # noqa: E402
from d437_discovery import (  # noqa: E402
    discover_gauge_operators_from_stream_s6,
    estimate_wave20_lockstep_precision,
    wave20_lockstep_hybrid_weights,
)
from d437_probes import D437Config, DEV_SEEDS, FRESH_SEEDS  # noqa: E402

D431_REFERENCE_SEEDS: tuple[int, ...] = tuple([43101, 43102, 43103, 43104] + list(range(43111, 43131)))
D432_REFERENCE_SEEDS: tuple[int, ...] = tuple([43201, 43202, 43203, 43204] + list(range(43211, 43231)))
D433_REFERENCE_SEEDS: tuple[int, ...] = tuple([43301, 43302, 43303, 43304] + list(range(43311, 43331)))
D434_REFERENCE_SEEDS: tuple[int, ...] = tuple([43401, 43402, 43403, 43404] + list(range(43411, 43431)))
D435_REFERENCE_SEEDS: tuple[int, ...] = tuple([43501, 43502, 43503, 43504] + list(range(43511, 43531)))
D436_REFERENCE_SEEDS: tuple[int, ...] = tuple([43601, 43602, 43603, 43604] + list(range(43611, 43631)))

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

# Literal ZERO explicit, disguised, OR manual sort/ranking symbols in d437_body.py!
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
        for k, v in val.items():
            _scan_recursive_any_int(v, target, hits, f"{loc}.{k}")
    elif isinstance(val, list):
        for idx, item in enumerate(obj if isinstance(obj := val, list) else []):
            _scan_recursive_any_int(item, target, hits, f"{loc}[{idx}]")


def _all_executed_python_files() -> list[tuple[str, Path]]:
    files: list[tuple[str, Path]] = []
    for fpath in sorted(_PKG_DIR.rglob("*.py")):
        files.append((f"d437/{fpath.relative_to(_PKG_DIR)}", fpath))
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
        is_body_file = label == "d437/d437_body.py"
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
                if is_body_file and node.name.lower() in BODY_FORBIDDEN_RANKING_SYMBOLS:
                    body_argmax_hits.append({"file": label, "line": int(node.lineno), "name": node.name})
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
        "d437_body_argmax_hits": body_argmax_hits,
        "clean": (
            len(violations) == 0
            and len(bare_asserts) == 0
            and len(body_argmax_hits) == 0
            and len(scanned) >= 25
        ),
    }


def audit_docstring_hyperparam_parity() -> dict[str, Any]:
    """
    Automated Docstring & Signature vs `D437Config` / `S6BodyConfig` Hyperparameter Parity CI Gate
    (permanently eliminates `d436 m4`-style docstring/code constant drift!).

    Checks TWO layers:
      1. Signature-default parity: default kwargs of `step_online_gauge_observation`,
         `wave20_lockstep_hybrid_weights`, and `estimate_wave20_lockstep_precision` match
         `D437Config()` verbatim.
      2. Docstring numeric citation parity: every `key = <number>` citation across ALL module,
         class, and function docstrings in `d437` `.py` files matches the exact live value in
         `D437Config()`, `S6BodyConfig()`, or `discover_gauge_operators_from_stream_s6` defaults
         (allowing explicitly tagged ablation mentions like `NoM26` `eta_m26 = 0.00`).
    """
    cfg = D437Config()
    bcfg = S6BodyConfig()
    sig_disc = inspect.signature(discover_gauge_operators_from_stream_s6).parameters
    sig_w20 = inspect.signature(wave20_lockstep_hybrid_weights).parameters
    sig_est = inspect.signature(estimate_wave20_lockstep_precision).parameters
    sig_onl = inspect.signature(LivingMindS6Body.step_online_gauge_observation).parameters

    # 1. Function signature default vs D437Config parity checks
    sig_checks: list[tuple[str, float, float]] = [
        ("wave20_lockstep_hybrid_weights.tau_gate", float(sig_w20["tau_gate"].default), float(cfg.s62_soft_tau_gate)),
        ("wave20_lockstep_hybrid_weights.gate_width", float(sig_w20["gate_width"].default), float(cfg.s62_soft_gate_width)),
        ("wave20_lockstep_hybrid_weights.p_soft", float(sig_w20["p_soft"].default), float(cfg.s62_soft_p)),
        ("wave20_lockstep_hybrid_weights.gamma_lock", float(sig_w20["gamma_lock"].default), float(cfg.s62_gamma_lock)),
        ("wave20_lockstep_hybrid_weights.lock_width", float(sig_w20["lock_width"].default), float(cfg.s62_lock_width)),
        ("estimate_wave20_lockstep_precision.tau_gate", float(sig_est["tau_gate"].default), float(cfg.s62_soft_tau_gate)),
        ("estimate_wave20_lockstep_precision.gate_width", float(sig_est["gate_width"].default), float(cfg.s62_soft_gate_width)),
        ("estimate_wave20_lockstep_precision.p_soft", float(sig_est["p_soft"].default), float(cfg.s62_soft_p)),
        ("estimate_wave20_lockstep_precision.gamma_lock", float(sig_est["gamma_lock"].default), float(cfg.s62_gamma_lock)),
        ("estimate_wave20_lockstep_precision.lock_width", float(sig_est["lock_width"].default), float(cfg.s62_lock_width)),
        ("step_online_gauge_observation.eta_sens", float(sig_onl["eta_sens"].default), float(cfg.s61_eta_sens)),
        ("step_online_gauge_observation.eta_m26", float(sig_onl["eta_m26"].default), float(cfg.s61_eta_m26)),
        ("step_online_gauge_observation.ridge_frac", float(sig_onl["ridge_frac"].default), float(cfg.s61_ridge_frac)),
        ("step_online_gauge_observation.m26_max_step_norm", float(sig_onl["m26_max_step_norm"].default), float(cfg.s61_m26_max_step_norm)),
        ("step_online_gauge_observation.update_stride", float(sig_onl["update_stride"].default), float(cfg.s61_update_stride)),
    ]
    sig_mismatches: list[dict[str, Any]] = []
    for label, actual_v, expected_v in sig_checks:
        if abs(actual_v - expected_v) > 1e-12:
            sig_mismatches.append({"symbol": label, "signature_default": actual_v, "config_value": expected_v})

    # 2. Docstring numeric citation map against canonical live defaults
    canonical_constants: dict[str, float] = {
        "fiber_block_size": float(cfg.s61_fiber_block_size),
        "eta_sens": float(cfg.s61_eta_sens),
        "eta_m26": float(cfg.s61_eta_m26),
        "tau_gate": float(cfg.s62_soft_tau_gate),
        "gate_width": float(cfg.s62_soft_gate_width),
        "p_soft": float(cfg.s62_soft_p),
        "gamma_lock": float(cfg.s62_gamma_lock),
        "lock_width": float(cfg.s62_lock_width),
        "h_bar_kappa": float(bcfg.h_bar_kappa),
        "h_cap_uncrowded": float(bcfg.h_cap_uncrowded),
        "h_cap_crowd_max": float(bcfg.h_cap_crowd_max),
        "h_cap_min": float(bcfg.h_cap_min),
        "h_occ_rho_lo": float(bcfg.h_occ_rho_lo),
        "h_occ_rho_hi": float(bcfg.h_occ_rho_hi),
        "h_tgt_eps": float(bcfg.h_tgt_eps),
        "s65_const_h1_ref": float(cfg.s65_const_h1_ref),
        "g_oob_abs_floor": float(sig_disc["g_oob_abs_floor"].default),
        "g_oob_z_thresh": float(sig_disc["g_oob_z_thresh"].default),
        "bg_min_frac": float(sig_disc["bg_min_frac"].default),
        "jump_abs_min": float(sig_disc["jump_abs_min"].default),
        "jump_z_thresh": float(sig_disc["jump_z_thresh"].default),
        "gap_vs_inner_min": float(sig_disc["gap_vs_inner_min"].default),
    }

    pat = re.compile(
        r"\b(" + "|".join(re.escape(k) for k in sorted(canonical_constants.keys(), key=len, reverse=True)) + r")\s*=\s*([-+]?\d+(?:\.\d+)?)"
    )
    oracle_gate_pat = re.compile(r"Oracle\s*-\s*Live\s*>=\s*([-+]?\d+(?:\.\d+)?)")

    checked_citations: list[dict[str, Any]] = []
    doc_mismatches: list[dict[str, Any]] = []
    seen_keys: set[str] = set()
    oracle_gate_checked = 0

    for fpath in sorted(_PKG_DIR.glob("*.py")):
        if fpath.name == "check_seed_disjointness.py":
            continue
        tree = ast.parse(fpath.read_text(encoding="utf-8"))
        doc_nodes: list[tuple[str, str]] = []
        mod_doc = ast.get_docstring(tree)
        if mod_doc:
            doc_nodes.append((f"{fpath.name}:<module>", mod_doc))
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                ndoc = ast.get_docstring(node)
                if ndoc:
                    doc_nodes.append((f"{fpath.name}:{node.name}", ndoc))

        for loc, doc in doc_nodes:
            for m in pat.finditer(doc):
                key = m.group(1)
                cited = float(m.group(2))
                expected = canonical_constants[key]
                ctx = doc[max(0, m.start() - 55) : min(len(doc), m.end() + 55)].lower()
                # Explicitly tagged ablation contrast (`NoM26` with `eta_m26 = 0.00`) is intentional!
                if key == "eta_m26" and abs(cited - 0.0) <= 1e-12 and ("nom26" in ctx or "no_m26" in ctx or "riemannianonly" in ctx):
                    checked_citations.append({"loc": loc, "key": key, "cited": cited, "expected": 0.0, "ablation_tag": True})
                    continue
                seen_keys.add(key)
                if abs(cited - expected) > 1e-9:
                    doc_mismatches.append({"loc": loc, "key": key, "cited": cited, "expected": expected})
                else:
                    checked_citations.append({"loc": loc, "key": key, "cited": cited, "expected": expected})

            for mo in oracle_gate_pat.finditer(doc):
                oracle_gate_checked += 1
                cited_thr = float(mo.group(1))
                if abs(cited_thr - (-0.05)) > 1e-9:
                    doc_mismatches.append({"loc": loc, "key": "Oracle - Live >=", "cited": cited_thr, "expected": -0.05})

    required_core_keys = {
        "eta_sens", "eta_m26", "tau_gate", "gate_width", "p_soft", "gamma_lock", "lock_width",
        "h_bar_kappa", "h_cap_uncrowded", "h_cap_crowd_max", "h_cap_min", "h_occ_rho_lo",
        "h_occ_rho_hi", "h_tgt_eps", "g_oob_abs_floor", "bg_min_frac", "jump_z_thresh",
    }
    missing_core_keys = sorted(required_core_keys - seen_keys)

    clean = bool(
        len(sig_mismatches) == 0
        and len(doc_mismatches) == 0
        and len(missing_core_keys) == 0
        and len(checked_citations) >= 25
        and oracle_gate_checked >= 1
    )
    return {
        "n_signature_checks": len(sig_checks),
        "signature_mismatches": sig_mismatches,
        "n_docstring_citations_checked": len(checked_citations),
        "n_oracle_gate_citations_checked": int(oracle_gate_checked),
        "missing_core_docstring_keys": missing_core_keys,
        "docstring_mismatches": doc_mismatches,
        "clean": clean,
    }


def audit_live_sys_modules() -> dict[str, Any]:
    """Fresh-subprocess live runtime `sys.modules` + `sys.setprofile` audit importing ALL `d437` modules."""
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
        "import d437_data, d437_discovery, d437_body, d437_probes, run_d437",
        "inv = d437_body.verify_all_stage_s6_body_invariants()",
        "dp = d437_probes.dp_wilcoxon_unit_check()",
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
        "  'pickle_added_by_d437_imports': pickle_added,",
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
        and len(live["pickle_added_by_d437_imports"]) == 0
        and len(live["pickle_runtime_calls_traced"]) == 0
        and live["body_invariants_passed"]
        and live["dp_wilcoxon_passed"]
    )
    return {
        "imported_modules": ["d437_data", "d437_discovery", "d437_body", "d437_probes", "run_d437"],
        "body_invariants_passed": bool(live["body_invariants_passed"]),
        "dp_wilcoxon_passed": bool(live["dp_wilcoxon_passed"]),
        "n_total_loaded_modules": int(live["n_total_modules"]),
        "non_stdlib_top_level_modules": non_stdlib_tops,
        "strict_banned_sys_modules_hits": live["strict_banned_hits"],
        "pickle_loaded_by_bare_numpy_baseline": bool(live["pickle_loaded_by_bare_numpy"]),
        "pickle_added_by_d437_imports": live["pickle_added_by_d437_imports"],
        "pickle_runtime_calls_traced": live["pickle_runtime_calls_traced"],
        "zero_scipy_ml_autograd_pickle_confirmed": confirmed,
    }


def run_disjointness_audit() -> dict[str, Any]:
    repo_root = _PKG_DIR.parents[4]
    target_all = set(DEV_SEEDS) | set(FRESH_SEEDS)
    fresh_set = set(FRESH_SEEDS)
    self_disjoint = (set(DEV_SEEDS) & fresh_set) == set()
    d431_disjoint = (target_all & set(D431_REFERENCE_SEEDS)) == set()
    d432_disjoint = (target_all & set(D432_REFERENCE_SEEDS)) == set()
    d433_disjoint = (target_all & set(D433_REFERENCE_SEEDS)) == set()
    d434_disjoint = (target_all & set(D434_REFERENCE_SEEDS)) == set()
    d435_disjoint = (target_all & set(D435_REFERENCE_SEEDS)) == set()
    d436_disjoint = (target_all & set(D436_REFERENCE_SEEDS)) == set()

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
    docstring_parity = audit_docstring_hyperparam_parity()
    live_sys = audit_live_sys_modules()
    clean = bool(
        self_disjoint
        and d431_disjoint
        and d432_disjoint
        and d433_disjoint
        and d434_disjoint
        and d435_disjoint
        and d436_disjoint
        and len(external_json_overlaps) == 0
        and len(external_py_overlaps) == 0
        and len(internal_dev_json_hits) == 0
        and bool(pure_physics["clean"])
        and bool(docstring_parity["clean"])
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
        "d433_disjoint": d433_disjoint,
        "d434_disjoint": d434_disjoint,
        "d435_disjoint": d435_disjoint,
        "d436_disjoint": d436_disjoint,
        "n_external_json_scanned": n_json,
        "n_external_py_scanned": n_py,
        "external_json_overlaps": external_json_overlaps,
        "external_py_overlaps": external_py_overlaps,
        "internal_dev_json_hits": internal_dev_json_hits[:20],
        "bare_assert_files": pure_physics["bare_assert_files"],
        "d437_body_argmax_hits": pure_physics["d437_body_argmax_hits"],
        "pure_physics_ast_audit": pure_physics,
        "docstring_hyperparam_parity": docstring_parity,
        "live_runtime_sys_modules": live_sys,
        "clean": clean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify d437 seed disjointness, zero-assert, zero-argmax/sort-in-body, docstring parity, AST & live sys.modules purity."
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
        "d431_disjoint": report["d431_disjoint"],
        "d432_disjoint": report["d432_disjoint"],
        "d433_disjoint": report["d433_disjoint"],
        "d434_disjoint": report["d434_disjoint"],
        "d435_disjoint": report["d435_disjoint"],
        "d436_disjoint": report["d436_disjoint"],
        "n_external_json_scanned": report["n_external_json_scanned"],
        "n_external_py_scanned": report["n_external_py_scanned"],
        "external_json_overlaps": len(report["external_json_overlaps"]),
        "external_py_overlaps": len(report["external_py_overlaps"]),
        "internal_dev_json_hits": len(report["internal_dev_json_hits"]),
        "n_executed_py_files_audited": report["pure_physics_ast_audit"]["n_files_scanned"],
        "bare_assert_files": len(report["bare_assert_files"]),
        "d437_body_argmax_hits": len(report["d437_body_argmax_hits"]),
        "pure_physics_ast_clean": report["pure_physics_ast_audit"]["clean"],
        "docstring_hyperparam_parity_clean": report["docstring_hyperparam_parity"]["clean"],
        "docstring_citations_checked": report["docstring_hyperparam_parity"]["n_docstring_citations_checked"],
        "docstring_mismatches": report["docstring_hyperparam_parity"]["docstring_mismatches"],
        "signature_mismatches": report["docstring_hyperparam_parity"]["signature_mismatches"],
        "strict_banned_sys_modules_hits": report["live_runtime_sys_modules"]["strict_banned_sys_modules_hits"],
        "pickle_added_by_d437_imports": report["live_runtime_sys_modules"]["pickle_added_by_d437_imports"],
        "pickle_runtime_calls_traced": len(report["live_runtime_sys_modules"]["pickle_runtime_calls_traced"]),
        "live_zero_scipy_ml_autograd_pickle": report["live_runtime_sys_modules"]["zero_scipy_ml_autograd_pickle_confirmed"],
    }, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
