"""
Hermetic Seed Disjointness, Zero-Assert, & Pure-Physics Import Auditor (`check_seed_disjointness.py`).

Verifies:
  1. `DEV_SEEDS` (`[41601, 41602, 41603]`) and `FRESH_SEEDS` (`41611..41630`) are strictly disjoint.
  2. Zero seed collisions against all `*.json` and `*.py` files under
     `experiments/lm_core/organism/studies/` (excluding self) and non-`studies` `*.py`
     files under `experiments/lm_core/organism/`.
  3. Zero internal dev-leakage: `dev_*.py` and `dev_sweep_d416.json` contain zero AST/regex/JSON
     occurrences of `FRESH_SEEDS`.
  4. Zero bare `ast.Assert` nodes across all `.py` files in `d416_continuous_curiosity_probe/`.
  5. Zero neural-network / ML library imports (`torch`, `jax`, `tensorflow`, `sklearn`, `keras`).
"""
from __future__ import annotations

import argparse
import ast
import datetime
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d416_tasks import DEV_SEEDS, FRESH_SEEDS  # noqa: E402

SEED_KEYS = {
    "seed",
    "root_seed",
    "seeds",
    "fresh_seeds",
    "dev_seeds",
    "archived_v2_seeds",
    "archived_v3_seeds",
}

FORBIDDEN_ML_MODULES = {"torch", "jax", "tensorflow", "sklearn", "keras", "flax", "equinox"}


def _collect_json_seeds(obj: Any, target: set[int], hits: list[tuple[str, int]], path: str = "") -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            kl = str(k).lower()
            if kl in SEED_KEYS:
                _extract_ints(v, target, hits, f"{path}.{k}")
            else:
                _collect_json_seeds(v, target, hits, f"{path}.{k}")
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            _collect_json_seeds(item, target, hits, f"{path}[{idx}]")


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


def run_disjointness_audit() -> dict[str, Any]:
    organism_dir = _PKG_DIR.parents[1]
    studies_dir = _PKG_DIR.parent
    target_all = set(DEV_SEEDS) | set(FRESH_SEEDS)
    fresh_set = set(FRESH_SEEDS)

    self_disjoint = (set(DEV_SEEDS) & fresh_set) == set()

    external_json_overlaps: list[dict[str, Any]] = []
    external_py_overlaps: list[dict[str, Any]] = []
    n_json = 0
    n_py = 0

    for jf in sorted(studies_dir.rglob("*.json")):
        if _PKG_DIR in jf.parents:
            continue
        n_json += 1
        try:
            data = json.loads(jf.read_text(encoding="utf-8"))
        except Exception:
            continue
        hits: list[tuple[str, int]] = []
        _collect_json_seeds(data, target_all, hits)
        if hits:
            external_json_overlaps.append({"file": str(jf), "hits": hits[:10]})

    for pf in sorted(studies_dir.rglob("*.py")):
        if _PKG_DIR in pf.parents:
            continue
        n_py += 1
        try:
            tree = ast.parse(pf.read_text(encoding="utf-8"))
        except Exception:
            continue
        py_hits: list[int] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and type(node.value) is int and node.value in target_all:
                py_hits.append(int(node.value))
        if py_hits:
            external_py_overlaps.append({"file": str(pf), "hits": sorted(set(py_hits))})

    for pf in sorted(organism_dir.rglob("*.py")):
        if studies_dir in pf.parents or pf.parent == studies_dir:
            continue
        n_py += 1
        try:
            tree = ast.parse(pf.read_text(encoding="utf-8"))
        except Exception:
            continue
        py_hits = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and type(node.value) is int and node.value in target_all:
                py_hits.append(int(node.value))
        if py_hits:
            external_py_overlaps.append({"file": str(pf), "hits": sorted(set(py_hits))})

    internal_dev_ast_hits: list[dict[str, Any]] = []
    internal_dev_regex_hits: list[dict[str, Any]] = []
    dev_scripts = [p for p in sorted(_PKG_DIR.glob("*.py")) if p.name.startswith("dev_")]
    for dp in dev_scripts:
        txt = dp.read_text(encoding="utf-8")
        tree = ast.parse(txt)
        ahits = [
            int(node.value)
            for node in ast.walk(tree)
            if isinstance(node, ast.Constant) and type(node.value) is int and node.value in fresh_set
        ]
        if ahits:
            internal_dev_ast_hits.append({"file": str(dp), "hits": sorted(set(ahits))})
        rhits = [int(s) for s in FRESH_SEEDS if re.search(rf"\b{s}\b", txt)]
        if rhits:
            internal_dev_regex_hits.append({"file": str(dp), "hits": rhits})

    dev_json = _PKG_DIR / "dev_sweep_d416.json"
    internal_dev_json_hits: list[tuple[str, int]] = []
    if dev_json.exists():
        data = json.loads(dev_json.read_text(encoding="utf-8"))
        _scan_recursive_any_int(data, fresh_set, internal_dev_json_hits)

    bare_asserts: list[dict[str, Any]] = []
    forbidden_imports: list[dict[str, Any]] = []
    for pf in sorted(_PKG_DIR.rglob("*.py")):
        tree = ast.parse(pf.read_text(encoding="utf-8"))
        lines = [int(n.lineno) for n in ast.walk(tree) if isinstance(n, ast.Assert)]
        if lines:
            bare_asserts.append({"file": str(pf.relative_to(_PKG_DIR)), "lines": sorted(lines)})
        bad_mods: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    root = alias.name.split(".")[0]
                    if root in FORBIDDEN_ML_MODULES:
                        bad_mods.add(root)
            elif isinstance(node, ast.ImportFrom) and node.module:
                root = node.module.split(".")[0]
                if root in FORBIDDEN_ML_MODULES:
                    bad_mods.add(root)
        if bad_mods:
            forbidden_imports.append({"file": str(pf.relative_to(_PKG_DIR)), "modules": sorted(bad_mods)})

    clean = bool(
        self_disjoint
        and len(external_json_overlaps) == 0
        and len(external_py_overlaps) == 0
        and len(internal_dev_ast_hits) == 0
        and len(internal_dev_regex_hits) == 0
        and len(internal_dev_json_hits) == 0
        and len(bare_asserts) == 0
        and len(forbidden_imports) == 0
    )

    return {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "self_disjoint": self_disjoint,
        "n_external_json_scanned": n_json,
        "n_external_py_scanned": n_py,
        "external_json_overlaps": external_json_overlaps,
        "external_py_overlaps": external_py_overlaps,
        "internal_dev_ast_hits": internal_dev_ast_hits,
        "internal_dev_regex_hits": internal_dev_regex_hits,
        "internal_dev_json_hits": internal_dev_json_hits[:20],
        "bare_assert_files": bare_asserts,
        "forbidden_ml_imports": forbidden_imports,
        "clean": clean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify d416 seed disjointness, zero bare asserts, and pure-physics hygiene.")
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
        "internal_dev_ast_hits": len(report["internal_dev_ast_hits"]),
        "internal_dev_regex_hits": len(report["internal_dev_regex_hits"]),
        "internal_dev_json_hits": len(report["internal_dev_json_hits"]),
        "bare_assert_files": len(report["bare_assert_files"]),
        "forbidden_ml_imports": len(report["forbidden_ml_imports"]),
    }, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
