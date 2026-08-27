#!/usr/bin/env python3
"""Source qualification for the V1.2 decaying-trace protocol successor."""

from __future__ import annotations

import ast
import hashlib
import io
import json
import math
from pathlib import Path
import signal
import sys
import time
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.command_center import research_registration
from experiments.lm_core.command_center import scientific_result_publisher as publisher
from experiments.lm_core.command_center import work_objects
from experiments.lm_core.nursery_cue_association_frontier_v1_1 import (
    model as v1_model,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import model, runner


DESIGN_SHA256 = "1969ecb73fe249d4252107051a02bdc216ac45cc645596dddeae13cb00a41faf"
PREREGISTRATION_SHA256 = (
    "da463421903642e4dcab56caaa4d28553e2dea5ca40c84b38b0a820d8f8b4a52"
)
DECISIONS = (
    (
        "lmw2-0f845171e9ed11b4153ac7a9d373ae79",
        "6b31892898e002be8820fead64c749355d05de558a280657e69a662a8a52c02c",
        "ef3c72ff7203bb33c0c1da9445c32099341b7e48995a04d28e54fa63457680ec",
    ),
    (
        "lmw2-d9bce706b000f2281ea274239b13cb28",
        "f88813df3af7e26f83820b315f935e6dac21ba8481ad46198ed6a6b9e5827b24",
        "33db6f6ae606f7b4d4d04a3c49baaf90fcd93d2845b1b85bbd0f9716c1ebf5bc",
    ),
    (
        "lmw2-563867e5eda4d9649ad7fa6c14de7709",
        "6ddc466eb0e24a28df8fdd63adf859044b24d819350d4367b2631272cd776081",
        "5ef6a3064b034bd6a81d288eed22221fd6607ba8a754dfe53c99cfa1852edc96",
    ),
    (
        "lmw2-de56eb0b2fbddc3ed7306de60422f8aa",
        "f9723f4634f722e24ccfb2aecf4ed5a69e9cc4f4e55e3781e30fae523d710abe",
        "5012743593da55d04d0696c4c116c3d56c09b68378ae17a29886278df749691a",
    ),
    (
        "lmw2-3d02b7649019dfd1213d951c8cdad5c0",
        "4d080fc4b2f01e5ec4d7eb351d18f4275c1d3809955424facb4ab388849670f6",
        "5429c923e505bb49d20a08bc2c1a3b4cad94dca49afc99083127d02bbadaa464",
    ),
    (
        "lmw2-dfa073d341ce8a21b8296fd6b404bb64",
        "4558ee0eb84721d4a217dcdd93651df789bec8b5e740b794dd05a81ac78e7d1a",
        "1da50142d517bf22f4663a09f7885d2b87d77a8127aeb61a5344f092f16485c4",
    ),
    (
        "lmw2-5c60bc398454c1ac2232f33cf57fdb30",
        "201648f3d3f63fb8ff1155b8310e003f1e454ff8d4bb806756d129cead541c6f",
        "a20ea81d718fdfbe8270fcb013f636a5d70b2c87ff2cbf8efddeb6e14f4e52b5",
    ),
)
PACKAGE_PATHS = {
    Path(relative).relative_to(
        "experiments/lm_core/nursery_cue_association_frontier_v1_2"
    )
    for relative in runner.SOURCE_PATHS
    if relative.startswith(
        "experiments/lm_core/nursery_cue_association_frontier_v1_2/"
    )
}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _function(tree: ast.Module, name: str) -> ast.FunctionDef:
    rows = [
        row
        for row in tree.body
        if isinstance(row, ast.FunctionDef) and row.name == name
    ]
    model.require(len(rows) == 1, f"function census drift: {name}")
    return rows[0]


def check_static_source() -> dict[str, object]:
    model.require(
        _sha256(ROOT / runner.DESIGN_RELATIVE) == DESIGN_SHA256,
        "design digest drift",
    )
    model.require(
        _sha256(ROOT / runner.PREREG_RELATIVE) == PREREGISTRATION_SHA256,
        "preregistration digest drift",
    )
    prereg = json.loads((ROOT / runner.PREREG_RELATIVE).read_text())
    model.require(
        prereg["schema"]
        == "nursery-cue-association-frontier-v1-2-scientific-preregistration-v1"
        and prereg["experiment_id"] == model.EXPERIMENT_ID
        and prereg["protocol_evidence_id"] == model.PROTOCOL_ID
        and prereg["execution"]["command_id"] == model.COMMAND_ID
        and prereg["question_key"]
        == "SCIENTIFIC:NURSERY:CUE_ASSOCIATION_FRONTIER:FINITE_FOUR_SEED:V1_2"
        and prereg["execution"]["master_seed_text"]
        == list(model.SCIENTIFIC_SEED_TEXT)
        and prereg["training"]["plasticity_at_transient_endpoint"] is False
        and prereg["training"]["completion_duration"]
        == model.TRAIN_COMPLETION_DURATION
        and prereg["training"]["next_transient_uses_updated_association"] is True
        and prereg["training"]["output_teacher_trace"]["half_life"]
        == model.OUTPUT_TEACHER_TRACE_HALF_LIFE
        and prereg["training"]["output_teacher_trace"]["rho"]
        == model.OUTPUT_TEACHER_TRACE_RHO
        and prereg["training"]["output_teacher_trace"]["strength"]
        == model.OUTPUT_TEACHER_TRACE_STRENGTH
        and prereg["training"]["output_teacher_trace"][
            "discarded_before_cnlms_and_recall"
        ]
        is True,
        "versioned preregistration binding drift",
    )
    model.require(
        tuple(prereg["execution"]["master_seed_commitments_sha256"])
        == tuple(model.seed_commitment(value) for value in model.SCIENTIFIC_SEED_TEXT),
        "textual seed commitment drift",
    )
    model.require(
        model.train_association is not v1_model.train_association
        and model.v1 is v1_model
        and model.completion_gated_observation
        is v1_model.completion_gated_observation
        and model.TRAIN_COMPLETION_DURATION == 20.0
        and model.OUTPUT_TEACHER_TRACE_HALF_LIFE == 20.0
        and model.OUTPUT_TEACHER_TRACE_STRENGTH == 8.0
        and model.OUTPUT_TEACHER_TRACE_TAU == 20.0 / math.log(2.0)
        and model.OUTPUT_TEACHER_TRACE_RHO
        == 2.0 ** (-model.DT / model.OUTPUT_TEACHER_TRACE_HALF_LIFE)
        and model.OUTPUT_TEACHER_TRACE_RHO_HALF
        == math.sqrt(model.OUTPUT_TEACHER_TRACE_RHO),
        "decaying-trace production constants or ownership drift",
    )

    model_tree = ast.parse((HERE / "model.py").read_text())
    forbidden_definitions = {
        "association_drift_batched",
        "completion_gated_observation",
        "evolve_association_rk4_batched",
    }
    actual_definitions = {
        row.name for row in model_tree.body if isinstance(row, ast.FunctionDef)
    }
    model.require(
        not forbidden_definitions.intersection(actual_definitions),
        "production repair duplicated inference mechanics",
    )
    repair_functions = {
        "capture_output_teacher_trace",
        "_decay_output_teacher_trace",
        "_output_teacher_drive",
        "_rk4_decaying_trace_step",
        "_source_held_trace_completion",
        "_literal_cnlms_update",
        "train_association",
    }
    model.require(
        repair_functions.issubset(actual_definitions),
        "decaying-trace repair function census drift",
    )
    imported_modules = {
        row.module
        for row in model_tree.body
        if isinstance(row, ast.ImportFrom) and row.module is not None
    }
    model.require(
        not any(
            fragment in module
            for module in imported_modules
            for fragment in (
                "nursery_cue_association_decaying_trace_v1",
                "nursery_cue_association_output_latch_factorial_v1",
                "nursery_cue_association_completion_gate_v1",
                "nursery_cue_association_p2_p4_localization_v1",
            )
        ),
        "production repair imports a mechanism diagnostic",
    )
    local_helpers = tuple(
        _function(model_tree, name)
        for name in (
            "capture_output_teacher_trace",
            "_decay_output_teacher_trace",
            "_output_teacher_drive",
            "_rk4_decaying_trace_step",
            "_source_held_trace_completion",
            "_literal_cnlms_update",
        )
    )
    for helper in local_helpers:
        parameter_names = {
            argument.arg
            for argument in (*helper.args.posonlyargs, *helper.args.args, *helper.args.kwonlyargs)
        }
        attributes = {
            node.attr for node in ast.walk(helper) if isinstance(node, ast.Attribute)
        }
        names = {node.id for node in ast.walk(helper) if isinstance(node, ast.Name)}
        model.require(
            "target" not in parameter_names
            and not {
                "harmonic_state",
                "MemoryBank",
                "pinv",
                "lstsq",
                "solve",
            }.intersection(attributes | names),
            f"local helper acquired label/global-solver authority: {helper.name}",
        )
    trace_helpers = tuple(
        _function(model_tree, name)
        for name in (
            "capture_output_teacher_trace",
            "_decay_output_teacher_trace",
            "_output_teacher_drive",
            "_rk4_decaying_trace_step",
        )
    )
    model.require(
        not {
            "abs",
            "angle",
        }.intersection(
            node.attr
            for helper in trace_helpers
            for node in ast.walk(helper)
            if isinstance(node, ast.Attribute)
        ),
        "trace helper recovers phase or renormalizes modulus",
    )
    cnlms = _function(model_tree, "_literal_cnlms_update")
    cnlms_attributes = {
        node.attr for node in ast.walk(cnlms) if isinstance(node, ast.Attribute)
    }
    model.require(
        {"outer", "vdot", "conj"}.issubset(cnlms_attributes)
        and not {"pinv", "lstsq", "solve"}.intersection(cnlms_attributes),
        "literal complex CNLMS syntax drift",
    )
    conversion = _function(model_tree, "scientific_seed_values")
    first = conversion.body[0]
    model.require(
        isinstance(first, ast.Expr)
        and isinstance(first.value, ast.Call)
        and isinstance(first.value.func, ast.Name)
        and first.value.func.id == "require",
        "scientific seed conversion is not custody-guarded first",
    )
    for path in HERE.rglob("*.py"):
        if path.name == "model.py":
            continue
        tree = ast.parse(path.read_text())
        model.require(
            not any(
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "scientific_seed_values"
                for node in ast.walk(tree)
            ),
            f"source qualification could convert scientific seeds: {path.name}",
        )

    actual = {
        path.relative_to(HERE)
        for path in HERE.rglob("*")
        if path.is_file()
        and "__pycache__" not in path.parts
        and path.suffix != ".pyc"
    }
    model.require(actual == PACKAGE_PATHS, "V1.2 package path census drift")
    model.require(
        not any(
            path.name == "__pycache__" or path.suffix == ".pyc"
            for path in HERE.rglob("*")
        ),
        "bytecode cache leaked into V1.2 source custody",
    )
    for relative in runner.SOURCE_PATHS:
        model.require((ROOT / relative).is_file(), f"source closure absent: {relative}")

    decisions = []
    for work_id, work_spec_sha256, decision_sha256 in DECISIONS:
        path = (
            ROOT
            / f"program/living_mind/work_objects/{work_id}/decision/{decision_sha256}.json"
        )
        decision = json.loads(path.read_text())
        validated = work_objects.validate_record(ROOT, decision)
        model.require(
            validated["object_sha256"] == decision_sha256
            and decision["work_id"] == work_id
            and decision["work_spec_sha256"] == work_spec_sha256
            and decision["disposition"] == "complete",
            f"required COMPLETE Decision drift: {decision_sha256}",
        )
        decisions.append(decision_sha256)

    binding = publisher.NURSERY_CUE_ASSOCIATION_V1_2_BINDING
    model.require(
        model.PROTOCOL_ID
        in research_registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS
        and publisher._protocol_adapter(model.PROTOCOL_ID)
        is publisher._validate_nursery_cue_association_frontier_v1_2
        and binding.protocol_id == model.PROTOCOL_ID
        and binding.command_id == model.COMMAND_ID
        and binding.output == runner.GOVERNED_OUTPUT.as_posix()
        and binding.claim == runner.GOVERNED_CLAIM.as_posix()
        and binding.result_schema == runner.RESULT_SCHEMA
        and binding.complete_schema == runner.COMPLETE_SCHEMA
        and binding.base_package
        == "experiments.lm_core.nursery_cue_association_frontier_v1_1"
        and binding.required_dependencies
        == publisher.NURSERY_CUE_ASSOCIATION_V1_2_REQUIRED_DEPENDENCIES
        and tuple(
            {
                key: row[key]
                for key in ("decision_sha256", "work_id", "work_spec_sha256")
            }
            for row in prereg["authority_dependencies"]
        )
        == binding.required_dependencies
        and len(binding.required_dependencies) == 7
        and binding.required_dependencies[-1]
        == publisher.NURSERY_CUE_ASSOCIATION_E20_ACTIVATION_DEPENDENCY,
        "registration or publisher route binding drift",
    )
    return {
        "delegated_inference_functions": 2,
        "local_repair_functions": len(repair_functions),
        "authority_decisions": decisions,
        "package_paths": len(actual),
        "publisher_dependencies": len(binding.required_dependencies),
        "seedless_closed_loop_cells": 20,
        "seedless_correct_cue_cells": 14,
        "seedless_closed_loop_qualification": True,
        "seedless_no_cue_cells": 6,
        "governed_fresh_seed_assay_executed": False,
        "scientific_rng_calls": 0,
        "scientific_seed_conversion": False,
    }


def run_focused_tests() -> int:
    names = (
        "experiments.lm_core.nursery_cue_association_frontier_v1_2.tests.test_successor_bindings",
        "experiments.lm_core.tests.test_research_runtime.ResearchRuntimeTests."
        "test_nursery_cue_v1_2_protocol_has_reviewed_completion_route",
        "experiments.lm_core.tests.test_scientific_result_publisher."
        "ScientificResultPublisherTests."
        "test_nursery_cue_v1_2_adapter_is_registered_directly",
    )
    suite = unittest.defaultTestLoader.loadTestsFromNames(names)
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=1).run(suite)
    model.require(result.wasSuccessful(), f"focused tests failed:\n{stream.getvalue()}")
    return result.testsRun


def main() -> int:
    started = time.monotonic()

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("V1.2 source qualification exceeded 120 seconds")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(120)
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
                "focused_tests": tests,
                "static": static,
                "status": "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_SOURCE_PASS",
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
