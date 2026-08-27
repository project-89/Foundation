#!/usr/bin/env python3
"""Validate source custody and the compact decaying-trace result."""

from __future__ import annotations

import argparse
import ast
import inspect
import json
import math
from pathlib import Path
import stat
import sys
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_decaying_trace_v1 import (
    model,
    runner,
)


DESIGN_SHA256 = "3f3f60d4db38fe7d0b49cec80c585509bd71b66203c761fe3eab1c91ab28c996"
OUTPUT_LATCH_MODEL_SHA256 = (
    "7107ff718112e7568fe2bf87c120b2221010ffd05d5d1dce31d3f5955ed19cde"
)
OUTPUT_LATCH_RUNNER_SHA256 = (
    "d410d21bd60b845f6f0f8e1eaf0f3bf738e14816a99315c097529cab5ebf029d"
)
COMPLETION_MODEL_SHA256 = (
    "2548d99fb06680a9cf70241c1aabbc63b8528b0eaa7839fc9944b86046c34be3"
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
        "experiments/lm_core/nursery_cue_association_output_latch_factorial_v1/model.py": OUTPUT_LATCH_MODEL_SHA256,
        "experiments/lm_core/nursery_cue_association_output_latch_factorial_v1/runner.py": OUTPUT_LATCH_RUNNER_SHA256,
        "experiments/lm_core/nursery_cue_association_completion_gate_v1/model.py": COMPLETION_MODEL_SHA256,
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
            "completion_gate": {
                "diagnostic_id": "NURSERY_CUE_ASSOCIATION_COMPLETION_GATE_V1",
                "result_sha256": runner.COMPLETION_RESULT_SHA256,
                "terminal_token": "SOURCE_HELD_COMPLETION_OUTPUT_LATCH_FAILED",
            },
            "inherited_carrier_bls_controls_pass": True,
            "output_latch": {
                "diagnostic_id": "NURSERY_CUE_ASSOCIATION_OUTPUT_LATCH_FACTORIAL_V1",
                "result_sha256": runner.OUTPUT_LATCH_RESULT_SHA256,
                "terminal_token": "OUTPUT_TEACHER_LATCH_REPAIR_SUPPORTED",
            },
        },
        "predecessor evidence binding drift",
    )
    require(tuple(sorted(fixtures)) == model.PREFIXES, "fixture prefixes drift")
    for prefix in model.PREFIXES:
        fixture = fixtures[prefix]
        require(
            all(
                len(fixture[key]) == 4 * prefix
                for key in (
                    "baseline_after_digests",
                    "baseline_before_digests",
                    "l20_completion_digests",
                    "s20_completion_digests",
                    "teacher_trace_digests",
                    "transient_endpoint_digests",
                )
            ),
            f"P{prefix} fixture census drift",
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
            == "experiments.lm_core.nursery_cue_association_output_latch_factorial_v1"
            and any(
                alias.name == "model" and alias.asname == "latch"
                for alias in node.names
            )
            for node in imports
        ),
        "output-latch predecessor model is not imported directly",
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
    signature = inspect.signature(model.decaying_trace_completion)
    require(
        tuple(signature.parameters)
        == (
            "transient",
            "carrier",
            "source_cue",
            "captured_trace",
            "deadline",
        ),
        "decaying completion API leaked another label channel",
    )
    completion_source = inspect.getsource(model.decaying_trace_completion)
    require(
        "source.shape == (cue.N_SOURCE,)" in completion_source
        and "captured.shape == (cue.N_OUTPUT,)" in completion_source
        and "harmonic_state" not in completion_source
        and "target:" not in completion_source,
        "decaying completion is not source/trace local",
    )
    step_source = inspect.getsource(model.trace_step)
    require(
        "return TRACE_RHO * value" in step_source
        and "np.abs" not in step_source
        and "np.angle" not in step_source,
        "trace step renormalizes or rotates the trace",
    )
    update_source = inspect.getsource(model.update_cnlms)
    require(
        "cue.N_SOURCE\n        * np.outer" in update_source
        and "/ denominator" in update_source,
        "literal seven-times-outer over x-H-x update drift",
    )
    require(
        model.COMPLETION_ARMS == ("S20", "E20", "L20")
        and model.FIELD_NAMES == ("S20", "E20", "L20", "BLS")
        and len(model.PAIR_ORDER) == 14
        and len(model.NO_CUE_ORDER) == 6
        and model.EXPECTED_TEACHER_ENDPOINT_COUNT == 24
        and model.EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT == 72
        and model.EXPECTED_DYNAMIC_CELL_COUNT == 80
        and model.EXPECTED_DYNAMIC_ENDPOINT_RECEIPT_COUNT == 160
        and model.EXPECTED_TOTAL_ENDPOINT_RECEIPT_COUNT == 256,
        "frozen arm or receipt census drift",
    )
    require(
        model.TRACE_HALF_LIFE == model.COMPLETION_DURATION == 20.0
        and model.TRACE_STRENGTH == 8.0
        and model.cue.DT == 0.005
        and model.cue.N_OUTPUT == 7
        and math.isclose(
            model.TRACE_TAU,
            20.0 / math.log(2.0),
            rel_tol=0.0,
            abs_tol=0.0,
        )
        and math.isclose(
            model.TRACE_RHO,
            2.0 ** (-0.005 / 20.0),
            rel_tol=0.0,
            abs_tol=0.0,
        ),
        "single-half-life constants drift",
    )
    for prefix, distractor in model.NO_CUE_ORDER:
        state = model.common_hd_initial(distractor)
        require(
            np.array_equal(state, model.cue.harmonic_state(distractor)),
            "common h_d start drift",
        )
        require(prefix in model.PREFIXES, "no-cue prefix drift")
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
    require(result.get("scientific_credit") is False, "scientific credit drift")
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
        and configuration.get("completion_endpoint_receipt_count") == 72
        and configuration.get("dynamic_cell_count") == 80
        and configuration.get("dynamic_endpoint_receipt_count") == 160
        and configuration.get("total_endpoint_receipt_count") == 256
        and configuration.get("latch_cell_count") == 7
        and configuration.get("no_trace_at_recall") is True,
        "seedless, trace, or receipt configuration drift",
    )
    trace = result.get("trace_contract", {})
    require(
        trace.get("no_modulus_renormalization") is True
        and trace.get("audit_times") == list(model.TRACE_AUDIT_TIMES)
        and trace.get("expected_amplitudes")
        == list(model.TRACE_EXPECTED_AMPLITUDES)
        and trace.get("rho") == model.TRACE_RHO
        and trace.get("tau") == model.TRACE_TAU,
        "trace contract summary drift",
    )
    cells = result.get("dynamics_cells")
    require(isinstance(cells, list) and len(cells) == 80, "result cell census drift")
    require(
        sum(row.get("condition") == "correct" for row in cells) == 56
        and sum(row.get("condition") == "no_cue" for row in cells) == 24
        and all(
            sum(row.get("field") == field for row in cells) == 20
            for field in model.FIELD_NAMES
        )
        and all(
            row.get("trace_active") is False
            and row.get("teacher_active") is False
            for row in cells
        ),
        "condition, field, or recall trace census drift",
    )
    for prefix in model.PREFIXES:
        training = result.get("training", {}).get(str(prefix), {})
        rows = training.get("presentations", [])
        fixture = fixtures[prefix]
        require(len(rows) == 4 * prefix, f"P{prefix} result training census drift")
        require(
            tuple(row["transient_endpoint_sha256"] for row in rows)
            == tuple(fixture["transient_endpoint_digests"])
            and tuple(row["branches"]["S20"]["state_sha256"] for row in rows)
            == tuple(fixture["s20_completion_digests"])
            and tuple(row["branches"]["L20"]["state_sha256"] for row in rows)
            == tuple(fixture["l20_completion_digests"])
            and training["arm_association_sha256"]["S20"]
            == fixture["s20_cnlms_digest"]
            and training["arm_association_sha256"]["L20"]
            == fixture["l20_cnlms_digest"],
            f"P{prefix} frozen control fixture drift",
        )
        for row in rows:
            audit = row.get("trace_audit", {})
            require(
                audit.get("write_pass") is True
                and audit.get("decay_pass") is True
                and len(audit.get("amplitudes", []))
                == len(model.TRACE_EXPECTED_AMPLITUDES)
                and all(
                    abs(actual - expected) <= model.ALGEBRA_TOLERANCE
                    for actual, expected in zip(
                        audit["amplitudes"],
                        model.TRACE_EXPECTED_AMPLITUDES,
                        strict=True,
                    )
                )
                and abs(audit.get("terminal_amplitude", math.inf) - 0.5)
                <= model.ALGEBRA_TOLERANCE
                and audit.get("max_drive")
                <= model.TRACE_STRENGTH + model.ALGEBRA_TOLERANCE,
                "per-presentation trace audit drift",
            )
    claim = str(result.get("claim_ceiling", ""))
    require(
        "no scientific result" in claim
        and "biology" in claim
        and "biological plausibility" in claim,
        "claim ceiling drift",
    )
    return {
        "bytes": len(raw),
        "result_sha256": runner.sha256_bytes(raw),
        "terminal_token": result["terminal_token"],
        "trace_decay_contract_pass": trace.get("decay_pass"),
        "trace_write_contract_pass": trace.get("write_pass"),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--source-only", action="store_true")
    mode.add_argument("--result", type=Path)
    args = parser.parse_args()
    source = check_static_source(allow_result=bool(args.result))
    output: dict[str, Any] = {"source": source, "status": "PASS"}
    if args.result:
        output["result"] = validate_result(args.result)
    print(json.dumps(output, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"SOURCE_CONTRACT_FAIL: {exc}", file=sys.stderr)
        raise SystemExit(2)
