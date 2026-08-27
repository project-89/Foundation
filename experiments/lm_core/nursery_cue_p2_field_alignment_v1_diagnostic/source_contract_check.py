#!/usr/bin/env python3
"""Validate source custody and the compact deterministic P2 diagnostic."""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path
import stat
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_frontier_v1 import model as cue
from experiments.lm_core.nursery_cue_p2_field_alignment_v1_diagnostic import run


DESIGN_SHA256 = "ea41a89d8d945829ca39e435810c2a6fba9d172f84a4f6e0397c214fc3a3895a"
CUE_MODEL_SHA256 = "4ca1dc7c6c1eaa39d016a197d27ff477276c06eb4dfd73d37566c1128e26337c"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def check_static_source(*, allow_result: bool) -> dict[str, object]:
    require(
        run.sha256_file(ROOT / run.DESIGN_RELATIVE) == DESIGN_SHA256,
        "protocol design digest drift",
    )
    cue_model = ROOT / "experiments/lm_core/nursery_cue_association_frontier_v1/model.py"
    require(run.sha256_file(cue_model) == CUE_MODEL_SHA256, "activated cue model digest drift")
    require(cue.EXPERIMENT_ID == "NURSERY_CUE_ASSOCIATION_FRONTIER_V1", "cue identity drift")
    require(cue.SYNTHETIC_SEED == 990307, "synthetic fixture drift")
    require(
        run.PULSE_DURATION == cue.CUE_DURATION
        and run.RELEASE_DURATION == cue.RELEASE_DURATION,
        "activated duration import drift",
    )
    expected_package = {
        relative
        for relative in run.SOURCE_PATHS
        if relative.startswith(run.PACKAGE_RELATIVE.as_posix() + "/")
    }
    if allow_result:
        expected_package.add(run.RESULT_RELATIVE.as_posix())
    package = ROOT / run.PACKAGE_RELATIVE
    actual_package = {
        path.relative_to(ROOT).as_posix()
        for path in package.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }
    require(actual_package == expected_package, "package path census drift")
    require(len(run.SOURCE_PATHS) == 7, "source path census drift")
    require(
        not any(path.name == "__pycache__" or path.suffix == ".pyc" for path in package.rglob("*")),
        "bytecode cache leaked into source custody",
    )
    source_text = "\n".join(
        (ROOT / relative).read_text(encoding="utf-8") for relative in run.SOURCE_PATHS
    )
    require(
        all(seed not in source_text for seed in cue.SCIENTIFIC_SEED_TEXT),
        "scientific seed text leaked into deterministic diagnostic",
    )
    preserved_run_id = (
        "20260826T222007Z-cc341031-run-"
        + "nursery-cue-associat-c87d7b3b"
    )
    require(
        preserved_run_id not in source_text,
        "preserved run identifier leaked into diagnostic source",
    )
    tree = ast.parse((package / "run.py").read_text(encoding="utf-8"))
    imports = [node for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)]
    require(
        any(
            node.module == "experiments.lm_core.nursery_cue_association_frontier_v1"
            and any(alias.name == "model" and alias.asname == "cue" for alias in node.names)
            for node in imports
        ),
        "activated cue model is not imported directly",
    )
    calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
    require(
        not any(
            isinstance(node.func, ast.Attribute)
            and node.func.attr == "scientific_seed_values"
            for node in calls
        ),
        "scientific seed conversion appears in diagnostic source",
    )
    return {
        "activated_cue_model_imported_directly": True,
        "package_paths": len(actual_package),
        "scientific_seed_instantiation": False,
        "source_paths": len(run.SOURCE_PATHS),
    }


def validate_result(path: Path) -> dict[str, object]:
    require(
        path.resolve() == (ROOT / run.RESULT_RELATIVE).resolve(),
        "result is not at the canonical package path",
    )
    raw = path.read_bytes()
    require(len(raw) <= run.RESULT_LIMIT_BYTES, "result exceeds 256 KiB")
    metadata = path.stat(follow_symlinks=False)
    require(stat.S_ISREG(metadata.st_mode), "result is not a regular file")
    require(metadata.st_nlink == 1, "result has unexpected hard links")
    require(metadata.st_mode & 0o222 == 0, "result is writable")
    result = json.loads(raw)
    require(raw == run.stable_bytes(result), "result is not stable JSON")
    require(cue.all_finite(result), "result contains unsupported/nonfinite evidence")
    require(result["schema"] == run.SCHEMA, "result schema drift")
    require(result["diagnostic_id"] == run.DIAGNOSTIC_ID, "diagnostic identity drift")
    require(result["scientific_credit"] is False, "diagnostic claimed scientific credit")
    require(result["status"] == "diagnostic_complete", "diagnostic incomplete")
    require(result["terminal_token"] in run.TERMINAL_TOKENS, "terminal vocabulary drift")
    require(
        result["terminal_token"] == run.classifier(result["classification_inputs"]),
        "terminal classifier does not recompute",
    )
    require(
        result["source_manifest"] == run.source_manifest(),
        "result source manifest drift",
    )
    recomputed = run.build_summary(deadline=time.monotonic() + run.INTERNAL_WALL_SECONDS)
    require(raw == run.stable_bytes(recomputed), "result does not exactly recompute")
    return {
        "bytes": len(raw),
        "result_sha256": run.sha256_bytes(raw),
        "terminal_token": result["terminal_token"],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--source-only", action="store_true")
    group.add_argument("--result", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    static = check_static_source(allow_result=args.result is not None)
    result = None if args.result is None else validate_result(args.result)
    print(
        json.dumps(
            {
                "elapsed_seconds": round(time.monotonic() - started, 6),
                "result": result,
                "static": static,
                "status": "NURSERY_CUE_P2_FIELD_ALIGNMENT_V1_SOURCE_PASS",
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, run.ProbeError, cue.AssociationError, OSError, ValueError) as exc:
        print(f"INVALID_PROBE: {exc}", file=sys.stderr)
        raise SystemExit(2)
