#!/usr/bin/env python3
"""Validate source custody and the compact completion-gate result."""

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

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_completion_gate_v1 import (
    model,
    runner,
)


DESIGN_SHA256 = "00df5efef89ddd958238b71b99af26f4f771139c0d0c5b90fd9d012ac366fe6e"
ACTIVATED_V1_1_MODEL_SHA256 = (
    "05c95c9456657ac307907b7c9600fb8ea4a7d69c993e6adaf729c031fa2a1d8d"
)
ACTIVATED_V1_MODEL_SHA256 = (
    "150a61e0872139eff22892b303e724246b6d7bbfc216844e31e62a4a519a3043"
)
PREDECESSOR_MODEL_SHA256 = (
    "f56b2dc13d6af2739904572f803b05a9ab4cc1d33a48defdbc8034d486052aba"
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
    require(
        runner.sha256_file(
            ROOT
            / "experiments/lm_core/nursery_cue_association_p2_p4_localization_v1/model.py"
        )
        == PREDECESSOR_MODEL_SHA256,
        "predecessor diagnostic mechanics drift",
    )
    binding = runner.validate_predecessor_binding()
    require(
        binding
        == {
            "diagnostic_id": "NURSERY_CUE_ASSOCIATION_P2_P4_LOCALIZATION_V1",
            "result_sha256": runner.PREDECESSOR_RESULT_SHA256,
            "terminal_token": "CARRIER_ONLY_BIAS_OR_TRANSPORT",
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
    tree = ast.parse(model_text)
    imports = [node for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)]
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
    calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
    require(
        not any(
            isinstance(node.func, ast.Attribute) and node.func.attr in forbidden_calls
            for node in calls
        ),
        "RNG, perturbation, or scientific seed call appears in model",
    )
    require("np." + "random" not in model_text, "random namespace appears in model")
    require(
        model.FIELD_NAMES == ("A0", "BLS", "ACNLMS", "HCNLMS")
        and model.COMPLETION_GATES == ("autonomous", "source_held")
        and model.CONDITIONS == ("correct", "no_cue")
        and len(model.PAIR_ORDER) == 14
        and len(model.NO_CUE_ORDER) == 6
        and model.EXPECTED_TEACHER_ENDPOINT_COUNT == 24
        and model.EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT == 48
        and model.EXPECTED_DYNAMIC_CELL_COUNT == 80
        and model.EXPECTED_DYNAMIC_ENDPOINT_RECEIPT_COUNT == 160
        and model.EXPECTED_TOTAL_ENDPOINT_RECEIPT_COUNT == 208,
        "frozen arm or receipt census drift",
    )
    for prefix, distractor in model.NO_CUE_ORDER:
        state = model.common_hd_initial(distractor)
        expected = model.cue.harmonic_state(distractor)
        require(np.array_equal(state, expected), "common h_d start drift")
        require(
            float(model.cue.relational_error(state, expected))
            <= model.ALGEBRA_TOLERANCE,
            "common h_d start is not one carrier mode",
        )
        require(prefix in model.PREFIXES, "no-cue prefix drift")
    require(
        "s0_phasor = np.ones" in model_text
        and '"s0_dynamic_cells": 0' in model_text
        and "neutral_initial" not in model_text,
        "static-only s0 boundary drift",
    )
    return {
        "completion_endpoint_receipts": model.EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT,
        "dynamic_cells": model.EXPECTED_DYNAMIC_CELL_COUNT,
        "dynamic_endpoint_receipts": model.EXPECTED_DYNAMIC_ENDPOINT_RECEIPT_COUNT,
        "package_paths": len(actual_package),
        "rng_calls": 0,
        "scientific_seed_instantiation": False,
        "source_paths": len(runner.SOURCE_PATHS),
        "total_endpoint_receipts": model.EXPECTED_TOTAL_ENDPOINT_RECEIPT_COUNT,
    }


def validate_result(path: Path) -> dict[str, Any]:
    require(
        path.resolve() == (ROOT / runner.RESULT_RELATIVE).resolve(),
        "result is not at the canonical package path",
    )
    raw = path.read_bytes()
    require(len(raw) <= runner.RESULT_LIMIT_BYTES, "result exceeds 512 KiB")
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
        and configuration.get("teacher_endpoint_count") == 24
        and configuration.get("completion_endpoint_receipt_count") == 48
        and configuration.get("dynamic_cell_count") == 80
        and configuration.get("dynamic_endpoint_receipt_count") == 160
        and configuration.get("total_endpoint_receipt_count") == 208
        and configuration.get("no_dynamic_s0") is True,
        "seedless or receipt configuration drift",
    )
    cells = result.get("dynamics_cells")
    require(isinstance(cells, list) and len(cells) == 80, "result cell census drift")
    correct = [row for row in cells if row.get("condition") == "correct"]
    no_cue = [row for row in cells if row.get("condition") == "no_cue"]
    require(len(correct) == 56 and len(no_cue) == 24, "condition census drift")
    field_counts = {
        field: sum(row.get("field") == field for row in cells)
        for field in model.FIELD_NAMES
    }
    require(all(value == 20 for value in field_counts.values()), "field census drift")
    correct_groups: dict[tuple[int, int, int], set[str]] = {}
    for row in correct:
        key = (
            int(row["prefix"]),
            int(row["requested_address"]),
            int(row["distractor"]),
        )
        correct_groups.setdefault(key, set()).add(str(row["initial_sha256"]))
    require(
        len(correct_groups) == 14
        and all(len(digests) == 1 for digests in correct_groups.values()),
        "correct cells do not share common h_d starts",
    )
    no_cue_groups: dict[tuple[int, int], set[str]] = {}
    for row in no_cue:
        key = (int(row["prefix"]), int(row["distractor"]))
        no_cue_groups.setdefault(key, set()).add(str(row["initial_sha256"]))
    require(
        len(no_cue_groups) == 6
        and all(len(digests) == 1 for digests in no_cue_groups.values()),
        "no-cue cells are not deduplicated h_d starts",
    )
    for prefix in model.PREFIXES:
        training = result["training"][str(prefix)]
        require(
            training["teacher_replay_matches"]
            and training["autonomous_replay_matches"],
            f"P{prefix} replay fixture failed",
        )
        require(
            len(training["presentations"]) == 4 * prefix,
            f"P{prefix} completion receipt census drift",
        )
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
        raise TimeoutError("completion-gate source contract exceeded 90 seconds")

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
                "status": "NURSERY_CUE_ASSOCIATION_COMPLETION_GATE_SOURCE_PASS",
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
        model.CompletionGateError,
        model.cue.AssociationError,
        TimeoutError,
        OSError,
        ValueError,
    ) as exc:
        print(f"INVALID_COMPLETION_GATE_DIAGNOSTIC: {exc}", file=sys.stderr)
        raise SystemExit(2)
