"""
Hermetic Seed Disjointness & Dev-Hygiene Auditor (`check_seed_disjointness.py`).

Verifies:
  1. `DEV_SEEDS` (14101..14105) and `FRESH_SEEDS` (3001..3020) are strictly disjoint.
  2. Zero collisions against all `*.json` and `*.py` files under
     `experiments/lm_core/organism/studies/` (excluding self) and non-`studies` `*.py`
     files under `experiments/lm_core/organism/`.
  3. Zero internal dev-leakage: `run_d414_dev.py` (and any `dev_*.py`) and
     `artifacts/dev_results.json` contain zero AST/regex/JSON occurrences of `FRESH_SEEDS`.
  4. Zero bare `ast.Assert` nodes across all `.py` files in `d414_resonant_amoeba_observatory/`.

Zero bare `assert` statements.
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

from d414_tasks import DEV_SEEDS, FRESH_SEEDS  # noqa: E402

SEED_KEYS = {
    "seed",
    "root_seed",
    "seeds",
    "fresh_seeds",
    "dev_seeds",
    "archived_v2_seeds",
    "archived_v3_seeds",
}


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

    # 1. Scan all JSON and PY under studies/ excluding d414_resonant_amoeba_observatory/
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

    # 2. Scan non-studies .py under experiments/lm_core/organism/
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

    # 3. Internal dev-hygiene check: run_d414_dev.py and any dev_*.py must have 0 hits of FRESH_SEEDS
    internal_dev_ast_hits: list[dict[str, Any]] = []
    internal_dev_regex_hits: list[dict[str, Any]] = []
    dev_scripts = [p for p in sorted(_PKG_DIR.glob("*.py")) if p.name == "run_d414_dev.py" or p.name.startswith("dev_")]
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
        rhits = []
        for s in FRESH_SEEDS:
            if re.search(rf"\b{s}\b", txt):
                rhits.append(int(s))
        if rhits:
            internal_dev_regex_hits.append({"file": str(dp), "hits": rhits})

    dev_json = _PKG_DIR / "artifacts" / "dev_results.json"
    internal_dev_json_hits: list[tuple[str, int]] = []
    if dev_json.exists():
        data = json.loads(dev_json.read_text(encoding="utf-8"))
        _scan_recursive_any_int(data, fresh_set, internal_dev_json_hits)

    # 4. Zero bare assert check inside d414_resonant_amoeba_observatory/
    bare_asserts: list[dict[str, Any]] = []
    for pf in sorted(_PKG_DIR.rglob("*.py")):
        tree = ast.parse(pf.read_text(encoding="utf-8"))
        lines = [int(n.lineno) for n in ast.walk(tree) if isinstance(n, ast.Assert)]
        if lines:
            bare_asserts.append({"file": str(pf.relative_to(_PKG_DIR)), "lines": sorted(lines)})

    clean = bool(
        self_disjoint
        and len(external_json_overlaps) == 0
        and len(external_py_overlaps) == 0
        and len(internal_dev_ast_hits) == 0
        and len(internal_dev_regex_hits) == 0
        and len(internal_dev_json_hits) == 0
        and len(bare_asserts) == 0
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
        "clean": clean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify d414 seed disjointness and dev hygiene.")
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
    }, indent=2))
    return 0 if report["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
