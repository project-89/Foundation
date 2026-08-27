#!/usr/bin/env python3
"""Validate source custody and the compact P2/P4 localization result."""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path
import signal
import stat
import sys
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_p2_p4_localization_v1 import (
    model,
    runner,
)


DESIGN_SHA256 = "5503d1e1fe9d115d65ecaafee30e621f99bf1f7c144d89285a45c17262c4281f"
ACTIVATED_V1_1_MODEL_SHA256 = (
    "05c95c9456657ac307907b7c9600fb8ea4a7d69c993e6adaf729c031fa2a1d8d"
)
ACTIVATED_V1_MODEL_SHA256 = (
    "150a61e0872139eff22892b303e724246b6d7bbfc216844e31e62a4a519a3043"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def check_static_source(*, allow_result: bool) -> dict[str, Any]:
    require(
        runner.sha256_file(ROOT / runner.DESIGN_RELATIVE) == DESIGN_SHA256,
        "protocol design digest drift",
    )
    require(
        runner.sha256_file(
            ROOT / "experiments/lm_core/nursery_cue_association_frontier_v1_1/model.py"
        )
        == ACTIVATED_V1_1_MODEL_SHA256,
        "activated V1.1 model digest drift",
    )
    require(
        runner.sha256_file(
            ROOT / "experiments/lm_core/nursery_cue_association_frontier_v1/model.py"
        )
        == ACTIVATED_V1_MODEL_SHA256,
        "activated V1 mechanics digest drift",
    )
    binding = runner.validate_predecessor_binding()
    require(
        binding
        == {
            "result_review_object_sha256": runner.RESULT_REVIEW_OBJECT_SHA256,
            "result_sha256": runner.PREDECESSOR_RESULT_SHA256,
        },
        "predecessor evidence binding drift",
    )
    expected_package = {
        relative
        for relative in runner.SOURCE_PATHS
        if relative.startswith(runner.PACKAGE_RELATIVE.as_posix() + "/")
    }
    if allow_result:
        expected_package.add(runner.RESULT_RELATIVE.as_posix())
    package = ROOT / runner.PACKAGE_RELATIVE
    actual_package = {
        path.relative_to(ROOT).as_posix()
        for path in package.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }
    require(actual_package == expected_package, "package path census drift")
    require(len(runner.SOURCE_PATHS) == 7, "source path census drift")
    require(
        not any(
            path.name == "__pycache__" or path.suffix == ".pyc"
            for path in package.rglob("*")
        ),
        "bytecode cache leaked into source custody",
    )
    source_text = "\n".join(
        (ROOT / relative).read_text(encoding="utf-8")
        for relative in runner.SOURCE_PATHS
    )
    require(
        all(seed not in source_text for seed in model.cue.SCIENTIFIC_SEED_TEXT),
        "scientific seed text leaked into diagnostic",
    )
    require(
        "/private" + "/var/folders/" not in source_text,
        "preserved-run path leaked into diagnostic",
    )
    model_path = ROOT / runner.PACKAGE_RELATIVE / "model.py"
    model_text = model_path.read_text(encoding="utf-8")
    model_tree = ast.parse(model_text)
    imports = [node for node in ast.walk(model_tree) if isinstance(node, ast.ImportFrom)]
    require(
        any(
            node.module
            == "experiments.lm_core.nursery_cue_association_frontier_v1_1"
            and any(alias.name == "model" and alias.asname == "cue" for alias in node.names)
            for node in imports
        ),
        "activated V1.1 model is not imported directly",
    )
    forbidden_calls = {
        "direct_perturbations",
        "pair_perturbation",
        "rng_for",
        "scientific_seed_values",
        "stable_seed",
    }
    calls = [node for node in ast.walk(model_tree) if isinstance(node, ast.Call)]
    require(
        not any(
            isinstance(node.func, ast.Attribute) and node.func.attr in forbidden_calls
            for node in calls
        ),
        "RNG, perturbation, or scientific seed call appears in model",
    )
    require("np." + "random" not in model_text, "random namespace appears in model")
    require(
        model.FIELD_NAMES == ("A0", "CRM", "CRM_XP", "CNLMS", "BLS")
        and model.CONDITIONS == ("correct", "mismatched", "neutral")
        and len(model.PAIR_ORDER) == 14
        and model.EXPECTED_CELL_COUNT == 210
        and model.EXPECTED_ENDPOINT_RECEIPT_COUNT == 420,
        "frozen arm or receipt census drift",
    )
    for prefix, target, distractor in model.PAIR_ORDER:
        neutral = model.neutral_initial(distractor)
        require(
            float(abs(neutral[: model.cue.N_SOURCE]).max()) == 0.0,
            "neutral source start drift",
        )
        require(prefix in model.PREFIXES and target != distractor, "pair order drift")
    require(
        "representatives" in model_text
        and "np.linalg.svd(matrix / math.sqrt(cue.N_SOURCE)" in model_text,
        "target-conditioned representative Gram implementation drift",
    )
    return {
        "activated_v1_1_import_direct": True,
        "dynamic_cells": model.EXPECTED_CELL_COUNT,
        "endpoint_receipts": model.EXPECTED_ENDPOINT_RECEIPT_COUNT,
        "package_paths": len(actual_package),
        "rng_calls": 0,
        "scientific_seed_instantiation": False,
        "source_paths": len(runner.SOURCE_PATHS),
    }


def validate_result(path: Path) -> dict[str, Any]:
    require(
        path.resolve() == (ROOT / runner.RESULT_RELATIVE).resolve(),
        "result is not at the canonical package path",
    )
    raw = path.read_bytes()
    require(len(raw) <= runner.RESULT_LIMIT_BYTES, "result exceeds 2 MiB")
    metadata = path.stat(follow_symlinks=False)
    require(stat.S_ISREG(metadata.st_mode), "result is not a regular file")
    require(metadata.st_nlink == 1, "result has unexpected hard links")
    require(metadata.st_mode & 0o222 == 0, "result is writable")
    result = json.loads(raw)
    require(raw == runner.stable_bytes(result), "result is not stable JSON")
    require(model.cue.all_finite(result), "result contains unsupported evidence")
    require(result.get("schema") == model.SCHEMA, "schema drift")
    require(result.get("diagnostic_id") == model.DIAGNOSTIC_ID, "identity drift")
    require(result.get("scientific_credit") is False, "result claimed scientific credit")
    require(result.get("status") == "diagnostic_complete", "result incomplete")
    require(result.get("terminal_token") in model.TERMINAL_TOKENS, "terminal drift")
    require(
        result["terminal_token"] == model.classifier(result["classification_inputs"]),
        "terminal classifier does not recompute",
    )
    require(result.get("source_manifest") == runner.source_manifest(), "manifest drift")
    require(
        result.get("predecessor_binding") == runner.validate_predecessor_binding(),
        "result predecessor binding drift",
    )
    configuration = result.get("configuration", {})
    require(
        configuration.get("rng_calls") == 0
        and configuration.get("scientific_seed_instantiation") is False
        and configuration.get("zero_perturbation") is True
        and configuration.get("cell_count") == 210
        and configuration.get("endpoint_receipt_count") == 420,
        "seedless or receipt configuration drift",
    )
    cells = result.get("dynamics_cells")
    require(isinstance(cells, list) and len(cells) == 210, "result cell census drift")
    groups: dict[tuple[int, int, int], set[str]] = {}
    for row in cells:
        key = (int(row["prefix"]), int(row["requested_target"]), int(row["distractor"]))
        groups.setdefault(key, set()).add(str(row["initial_sha256"]))
    require(len(groups) == 14, "result pair-group census drift")
    require(all(len(digests) == 1 for digests in groups.values()), "condition initial states differ")
    recomputed = runner.build_summary(
        deadline=time.monotonic() + runner.INTERNAL_WALL_SECONDS
    )
    require(raw == runner.stable_bytes(recomputed), "result does not exactly recompute")
    return {
        "bytes": len(raw),
        "result_sha256": runner.sha256_bytes(raw),
        "terminal_token": result["terminal_token"],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--source-only", action="store_true")
    group.add_argument("--result", type=Path)
    args = parser.parse_args()

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("P2/P4 localization source contract exceeded 120 seconds")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(runner.INTERNAL_WALL_SECONDS)
    started = time.monotonic()
    try:
        static = check_static_source(allow_result=args.result is not None)
        result = None if args.result is None else validate_result(args.result)
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)
    print(
        json.dumps(
            {
                "elapsed_seconds": round(time.monotonic() - started, 6),
                "result": result,
                "static": static,
                "status": "NURSERY_CUE_ASSOCIATION_P2_P4_LOCALIZATION_SOURCE_PASS",
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (
        RuntimeError,
        model.LocalizationError,
        model.cue.AssociationError,
        TimeoutError,
        OSError,
        ValueError,
    ) as exc:
        print(f"INVALID_MECHANISM_DIAGNOSTIC: {exc}", file=sys.stderr)
        raise SystemExit(2)
