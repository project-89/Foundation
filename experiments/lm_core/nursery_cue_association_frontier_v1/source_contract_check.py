#!/usr/bin/env python3
"""Synthetic-only source qualification for the frozen cue-association donor."""

from __future__ import annotations

import ast
import io
import json
from pathlib import Path
import signal
import sys
import time
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.command_center import research_hypotheses
from experiments.lm_core.nursery_cue_association_frontier_v1 import model, runner


DESIGN_SHA256 = "d2a229a62ad708ac94ee70fb57982ee8f5ffa3b88cd7ee8d9c6817c9eb9ae6f5"
PREREGISTRATION_SHA256 = "ccfd93adeb6c80023d15831f89fc41d8548d1879815e82c2f8cbd983bccb8dd6"
HYPOTHESIS_DEFINITION_SHA256 = (
    "cda21674dea107abe61cc2c4cc2704ef484e493aa004b1165b3653bee1691073"
)
V2_RESULT_SHA256 = "5971d248384456ece96c46ed50ef571d00aba6effef8edc9ce5a12c2366c6e2e"
FAILED_RUN_SCAR_SHA256 = (
    "06130128774e3de4e8bb8a5c9f996cc232353f3442425690f33e056eda97a963"
)
PACKAGE_PATHS = {
    Path(relative).relative_to("experiments/lm_core/nursery_cue_association_frontier_v1")
    for relative in runner.SOURCE_PATHS
    if relative.startswith("experiments/lm_core/nursery_cue_association_frontier_v1/")
}


def _function(tree: ast.Module, name: str) -> ast.FunctionDef:
    rows = [row for row in tree.body if isinstance(row, ast.FunctionDef) and row.name == name]
    model.require(len(rows) == 1, f"function census drift: {name}")
    return rows[0]


def check_static_source() -> dict[str, object]:
    model.require(runner.sha256_file(ROOT / runner.DESIGN_RELATIVE) == DESIGN_SHA256, "design digest drift")
    model.require(
        runner.sha256_file(ROOT / runner.PREREG_RELATIVE) == PREREGISTRATION_SHA256,
        "scientific preregistration digest drift",
    )
    hypothesis = json.loads((ROOT / runner.HYPOTHESIS_RELATIVE).read_text(encoding="utf-8"))
    prereg = json.loads((ROOT / runner.PREREG_RELATIVE).read_text(encoding="utf-8"))
    predecessor = json.loads((ROOT / runner.V2_RESULT_RELATIVE).read_text(encoding="utf-8"))
    model.require(
        hypothesis["definition_sha256"] == HYPOTHESIS_DEFINITION_SHA256
        and research_hypotheses.definition_sha256(hypothesis) == HYPOTHESIS_DEFINITION_SHA256,
        "hypothesis definition identity drift",
    )
    registry = research_hypotheses.load_registry(ROOT)
    model.require(registry["LMHYP-0035"]["state"] == "open", "hypothesis registry drift")
    model.require(
        runner.sha256_file(ROOT / runner.V2_RESULT_RELATIVE) == V2_RESULT_SHA256
        and predecessor["terminal_token"] == "MULTIWELL_OVERWRITE_CONTROL_FAILED",
        "sealed V2 result identity drift",
    )
    model.require(
        runner.sha256_file(ROOT / runner.FAILED_RUN_SCAR_RELATIVE)
        == FAILED_RUN_SCAR_SHA256,
        "failed-run custody scar identity drift",
    )
    model.require(
        prereg["base_commit"] == "1e8ee407a65a5f406380d318403fee6750e390bf"
        and prereg["status"] == "source-donor-frozen"
        and prereg["execution"]["master_seed_text"] == list(model.SCIENTIFIC_SEED_TEXT)
        and prereg["execution"]["synthetic_seed"] == model.SYNTHETIC_SEED,
        "preregistration identity or seed custody drift",
    )
    model.require(
        prereg["training"]["target_clamp_schedule"] == list(model.TRAIN_TARGET_CLAMP_SCHEDULE)
        and prereg["training"]["stage_duration"] == model.TRAIN_STAGE_DURATION
        and prereg["training"]["association_drive_strength"] == model.ASSOCIATION_DRIVE_STRENGTH
        and prereg["selection_budget"]["parameter_search"] is False,
        "frozen training contract drift",
    )

    actual = {
        path.relative_to(HERE)
        for path in HERE.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }
    model.require(actual == PACKAGE_PATHS, "package path census drift")
    model.require(
        not any(path.name == "__pycache__" or path.suffix == ".pyc" for path in HERE.rglob("*")),
        "bytecode cache leaked into source custody",
    )

    allowed_seed_paths = {
        runner.DESIGN_RELATIVE.as_posix(),
        runner.PREREG_RELATIVE.as_posix(),
        "experiments/lm_core/nursery_cue_association_frontier_v1/README.md",
        "experiments/lm_core/nursery_cue_association_frontier_v1/model.py",
    }
    for relative in runner.SOURCE_PATHS:
        text = (ROOT / relative).read_text(encoding="utf-8")
        if relative not in allowed_seed_paths:
            model.require(
                all(seed not in text for seed in model.SCIENTIFIC_SEED_TEXT),
                f"scientific seed leaked outside textual custody: {relative}",
            )

    model_tree = ast.parse((HERE / "model.py").read_text(encoding="utf-8"))
    seed_function = _function(model_tree, "scientific_seed_values")
    model.require(
        isinstance(seed_function.body[0], ast.Expr)
        and isinstance(seed_function.body[0].value, ast.Call)
        and isinstance(seed_function.body[0].value.func, ast.Name)
        and seed_function.body[0].value.func.id == "require",
        "scientific seed conversion is not guarded first",
    )
    runner_tree = ast.parse((HERE / "runner.py").read_text(encoding="utf-8"))
    main = _function(runner_tree, "main")
    calls = [
        node
        for node in ast.walk(main)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    ]
    custody_lines = [node.lineno for node in calls if node.func.id == "require_governed_executor_custody"]
    prereg_load_lines = [node.lineno for node in calls if node.func.id == "load_json"]
    claim_lines = [node.lineno for node in calls if node.func.id == "write_governed_claim"]
    result_lines = [node.lineno for node in calls if node.func.id == "build_result"]
    prereg_guard_lines = [
        node.lineno
        for node in ast.walk(main)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "require"
        and any(
            isinstance(descendant, ast.Name) and descendant.id == "prereg"
            for argument in node.args
            for descendant in ast.walk(argument)
        )
    ]
    seed_lines = [
        node.lineno
        for node in ast.walk(main)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "scientific_seed_values"
    ]
    model.require(
        len(custody_lines)
        == len(prereg_load_lines)
        == len(claim_lines)
        == len(seed_lines)
        == len(result_lines)
        == 1
        and len(prereg_guard_lines) == 3
        and custody_lines[0] < prereg_load_lines[0]
        and prereg_load_lines[0] < min(prereg_guard_lines)
        and max(prereg_guard_lines) < claim_lines[0]
        and claim_lines[0] < seed_lines[0] < result_lines[0],
        "custody/preregistration/claim/seed/dynamics source order drifted",
    )
    model.require(model.Carrier is model.v2.Carrier, "V2 carrier was copied or wrapped")
    model.validate_graph()
    model.validate_structural_census()
    return {
        "hypothesis_definition_sha256": HYPOTHESIS_DEFINITION_SHA256,
        "package_paths": len(actual),
        "scientific_seed_instantiation": False,
        "v2_carrier_imported_directly": True,
    }


def run_focused_tests() -> int:
    suite = unittest.defaultTestLoader.loadTestsFromName(
        "experiments.lm_core.nursery_cue_association_frontier_v1.tests.test_cue_association_frontier"
    )
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=1).run(suite)
    model.require(result.wasSuccessful(), f"focused tests failed:\n{stream.getvalue()}")
    return result.testsRun


def main() -> int:
    started = time.monotonic()

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("cue-association source qualification exceeded 300 seconds")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(300)
    try:
        static = check_static_source()
        tests = run_focused_tests()
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)
    print(
        json.dumps(
            {
                "elapsed_seconds": round(time.monotonic() - started, 6),
                "static": static,
                "status": "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_SOURCE_PASS",
                "synthetic_tests": tests,
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (model.AssociationError, TimeoutError, OSError, ValueError) as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)
