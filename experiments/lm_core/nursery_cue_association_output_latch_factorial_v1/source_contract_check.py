#!/usr/bin/env python3
"""Validate source custody and the compact output-latch factorial result."""

from __future__ import annotations

import argparse
import ast
import inspect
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

from experiments.lm_core.nursery_cue_association_output_latch_factorial_v1 import (
    model,
    runner,
)


DESIGN_SHA256 = "4dc2276129351ccc48dd60ad3f387069d674af332cc1d4931380d0c78330b06e"
COMPLETION_MODEL_SHA256 = (
    "2548d99fb06680a9cf70241c1aabbc63b8528b0eaa7839fc9944b86046c34be3"
)
COMPLETION_RUNNER_SHA256 = (
    "ff99217e87f718c67b54dfd5c10e88dea851a8ba5b33e6bee2f18d40e26a7034"
)
ACTIVATED_V1_1_MODEL_SHA256 = (
    "05c95c9456657ac307907b7c9600fb8ea4a7d69c993e6adaf729c031fa2a1d8d"
)
ACTIVATED_V1_MODEL_SHA256 = (
    "150a61e0872139eff22892b303e724246b6d7bbfc216844e31e62a4a519a3043"
)
LOCALIZATION_MODEL_SHA256 = (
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
    custody = {
        "experiments/lm_core/nursery_cue_association_completion_gate_v1/model.py": COMPLETION_MODEL_SHA256,
        "experiments/lm_core/nursery_cue_association_completion_gate_v1/runner.py": COMPLETION_RUNNER_SHA256,
        "experiments/lm_core/nursery_cue_association_frontier_v1_1/model.py": ACTIVATED_V1_1_MODEL_SHA256,
        "experiments/lm_core/nursery_cue_association_frontier_v1/model.py": ACTIVATED_V1_MODEL_SHA256,
        "experiments/lm_core/nursery_cue_association_p2_p4_localization_v1/model.py": LOCALIZATION_MODEL_SHA256,
    }
    for relative, expected in custody.items():
        require(
            runner.sha256_file(ROOT / relative) == expected,
            f"upstream source digest drift: {relative}",
        )
    binding, fixtures = runner.load_predecessor()
    require(
        binding
        == {
            "diagnostic_id": "NURSERY_CUE_ASSOCIATION_COMPLETION_GATE_V1",
            "inherited_hd_bls_control_pass": True,
            "result_sha256": runner.PREDECESSOR_RESULT_SHA256,
            "terminal_token": "SOURCE_HELD_COMPLETION_OUTPUT_LATCH_FAILED",
        },
        "predecessor evidence binding drift",
    )
    require(tuple(sorted(fixtures)) == model.PREFIXES, "fixture prefixes drift")
    for prefix in model.PREFIXES:
        fixture = fixtures[prefix]
        require(
            len(fixture["transient_endpoint_digests"]) == 4 * prefix
            and len(fixture["a20_completion_digests"]) == 4 * prefix
            and len(fixture["s20_completion_digests"]) == 4 * prefix,
            f"P{prefix} derived fixture census drift",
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
            == "experiments.lm_core.nursery_cue_association_completion_gate_v1"
            and any(alias.name == "model" and alias.asname == "completion" for alias in node.names)
            for node in imports
        ),
        "completion predecessor model is not imported directly",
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
        "EXPECTED_S20" not in model_text
        and "EXPECTED_A20" not in model_text
        and "load_predecessor" in (ROOT / runner.PACKAGE_RELATIVE / "runner.py").read_text(
            encoding="utf-8"
        ),
        "A20/S20 fixtures are not derived from bound predecessor",
    )
    signature = inspect.signature(model.factorial_completions)
    require(
        tuple(signature.parameters)
        == (
            "transient",
            "carrier",
            "source_cue",
            "baseline_association",
            "teacher_trace",
            "deadline",
        ),
        "factorial completion API leaked another label channel",
    )
    factorial_source = inspect.getsource(model.factorial_completions)
    require(
        "source.shape == (cue.N_SOURCE,)" in factorial_source
        and "cue_target[: cue.N_SOURCE] = source" in factorial_source
        and "harmonic_state" not in factorial_source
        and "target:" not in factorial_source,
        "factorial completion is not source/trace local",
    )
    update_source = inspect.getsource(model.update_cnlms)
    require(
        "cue.N_SOURCE\n        * np.outer" in update_source
        and "/ denominator" in update_source,
        "literal seven-times-outer over x-H-x update drift",
    )
    require(
        model.COMPLETION_ARMS == ("A20", "S20", "D40", "C20", "L20", "CL20")
        and model.FACTORIAL_ARMS == ("S20", "C20", "L20", "CL20")
        and model.FIELD_NAMES == ("D40", "C20", "L20", "CL20")
        and len(model.PAIR_ORDER) == 14
        and len(model.NO_CUE_ORDER) == 6
        and model.EXPECTED_TEACHER_ENDPOINT_COUNT == 24
        and model.EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT == 144
        and model.EXPECTED_DYNAMIC_CELL_COUNT == 80
        and model.EXPECTED_DYNAMIC_ENDPOINT_RECEIPT_COUNT == 160
        and model.EXPECTED_TOTAL_ENDPOINT_RECEIPT_COUNT == 328,
        "frozen arm or receipt census drift",
    )
    for prefix, distractor in model.NO_CUE_ORDER:
        state = model.common_hd_initial(distractor)
        expected = model.cue.harmonic_state(distractor)
        require(np.array_equal(state, expected), "common h_d start drift")
        require(prefix in model.PREFIXES, "no-cue prefix drift")
    require(
        model.LATCH_STRENGTH == model.COUPLING_STRENGTH == 8.0
        and model.COMPLETION_DURATION == 20.0
        and model.LONG_COMPLETION_DURATION == 40.0
        and model.cue.N_OUTPUT == 7,
        "local mechanism constants drift",
    )
    require(
        "source_target[: cue.N_SOURCE].copy()" in model_text
        and "baseline_before = baseline_crm.copy()" in model_text
        and "d40 = completion.source_held_completion(\n                s20" in model_text,
        "source-only API, pre-presentation coupling, or D40 midpoint drift",
    )
    return {
        "completion_endpoint_receipts": model.EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT,
        "derived_fixture_prefixes": len(fixtures),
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
    binding, fixtures = runner.load_predecessor()
    require(result.get("predecessor_binding") == binding, "predecessor binding drift")
    configuration = result.get("configuration", {})
    require(
        configuration.get("rng_calls") == 0
        and configuration.get("scientific_seed_instantiation") is False
        and configuration.get("zero_perturbation") is True
        and configuration.get("teacher_endpoint_count") == 24
        and configuration.get("completion_endpoint_receipt_count") == 144
        and configuration.get("dynamic_cell_count") == 80
        and configuration.get("dynamic_endpoint_receipt_count") == 160
        and configuration.get("total_endpoint_receipt_count") == 328
        and configuration.get("latch_cell_count") == 7
        and configuration.get("no_latch_at_recall") is True,
        "seedless, latch, or receipt configuration drift",
    )
    cells = result.get("dynamics_cells")
    require(isinstance(cells, list) and len(cells) == 80, "result cell census drift")
    correct = [row for row in cells if row.get("condition") == "correct"]
    no_cue = [row for row in cells if row.get("condition") == "no_cue"]
    require(len(correct) == 56 and len(no_cue) == 24, "condition census drift")
    require(
        all(sum(row.get("field") == field for row in cells) == 20 for field in model.FIELD_NAMES),
        "field census drift",
    )
    for row in cells:
        expected = model.cue.digest_float64(
            model.cue.harmonic_state(int(row["distractor"]))
        )
        require(row["initial_sha256"] == expected, "dynamic start is not exact h_d")
    for prefix in model.PREFIXES:
        training = result["training"][str(prefix)]
        rows = training["presentations"]
        require(len(rows) == 4 * prefix, f"P{prefix} training census drift")
        require(
            training["teacher_replay_matches"]
            and training["predecessor_replay_matches"]
            and training["d40_midpoint_matches"],
            f"P{prefix} replay or midpoint fixture failed",
        )
        require(
            tuple(row["transient_endpoint_sha256"] for row in rows)
            == tuple(fixtures[prefix]["transient_endpoint_digests"])
            and tuple(row["branches"]["A20"]["state_sha256"] for row in rows)
            == tuple(fixtures[prefix]["a20_completion_digests"])
            and tuple(row["branches"]["S20"]["state_sha256"] for row in rows)
            == tuple(fixtures[prefix]["s20_completion_digests"]),
            f"P{prefix} derived fixture replay mismatch",
        )
        require(
            all(
                row["branches"]["D40"]["midpoint_state_sha256"]
                == row["branches"]["S20"]["state_sha256"]
                for row in rows
            ),
            f"P{prefix} D40 midpoint is not exact S20",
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
        raise TimeoutError("output-latch source contract exceeded 120 seconds")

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
                "status": "NURSERY_CUE_ASSOCIATION_OUTPUT_LATCH_FACTORIAL_SOURCE_PASS",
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
        model.OutputLatchError,
        model.cue.AssociationError,
        TimeoutError,
        OSError,
        ValueError,
    ) as exc:
        print(f"INVALID_OUTPUT_LATCH_FACTORIAL: {exc}", file=sys.stderr)
        raise SystemExit(2)
