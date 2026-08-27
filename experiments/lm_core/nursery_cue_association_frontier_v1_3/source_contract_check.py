#!/usr/bin/env python3
"""Dry source qualification for the V1.3 absolute-oracle-control successor."""

from __future__ import annotations

import ast
import hashlib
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

from experiments.lm_core.command_center import research_registration
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import (
    model as v1_2_model,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import (
    runner as v1_2_runner,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_3 import (
    model,
    runner,
    validate_results,
)


DESIGN_SHA256 = "7274c5a9c0559de98ee8d5dd1ccc779ac34a31afc0020c62eb7c53508e516fbb"
PREREGISTRATION_SHA256 = (
    "235ef403d80aa6afad4552b1302c5f075925fa0176347526f3926ff3b0570dc0"
)
ORACLE_SCHEMA_SHA256 = (
    "37d2216552b0893f1b977d9801be35cd4807f609d007af7f6bc7f5053df70f01"
)
V1_2_SOURCE_SHA256 = {
    "model.py": "fd779322fd53fa570f9dafe61fc023c73296665f90f766cbd5236861baaa7dbe",
    "runner.py": "efc00211ee22a12fd2a83af8dbd43ce1c924e8b79824eb7fb92fe4a6c01f6643",
    "validate_results.py": "b34682cbe581d47e46fffb9b8f3c9000399b023df20a6355164228027d6316c2",
}
V1_2_RESULT_SHA256 = (
    "772bc86d63a098815a9b2a0927d59095332404e97badc8dccd3f5a116ba89241"
)
SEED_COMMITMENTS = (
    "7c7225d1690fbf4568276f41146a694ef62d954494a1c2b46b48c48067e58305",
    "e89bcbe5c8b72f88e931991e9549b1e5e3eeb68a1e9d196936ce08b46e5d8a32",
    "4c074c6f578f381e24501b1fa10fa9c78a9040a7ae1426123d3f39ec1215bd9a",
    "bb4df906edaf38cbdc9de8d412fbfc98263c8900728e03060b8726447566883c",
)
PACKAGE_PATHS = {
    Path(relative).relative_to(
        "experiments/lm_core/nursery_cue_association_frontier_v1_3"
    )
    for relative in runner.SOURCE_PATHS
    if relative.startswith(
        "experiments/lm_core/nursery_cue_association_frontier_v1_3/"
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


def _called_science_entries(path: Path) -> set[str]:
    tree = ast.parse(path.read_text())
    forbidden = {
        "build_result",
        "direct_perturbations",
        "pair_perturbation",
        "rng_for",
        "run_unit",
        "scientific_seed_values",
    }
    found: set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
            continue
        if (
            isinstance(node.func.value, ast.Name)
            and node.func.value.id in {"model", "runner"}
            and node.func.attr in forbidden
        ):
            found.add(f"{node.func.value.id}.{node.func.attr}")
    return found


def check_static_source() -> dict[str, object]:
    model.require(
        _sha256(ROOT / runner.DESIGN_RELATIVE) == DESIGN_SHA256,
        "design digest drift",
    )
    model.require(
        _sha256(ROOT / runner.PREREG_RELATIVE) == PREREGISTRATION_SHA256,
        "preregistration digest drift",
    )
    model.require(
        _sha256(ROOT / runner.ORACLE_SCHEMA_RELATIVE) == ORACLE_SCHEMA_SHA256,
        "oracle schema digest drift",
    )
    predecessor = (
        ROOT / "experiments/lm_core/nursery_cue_association_frontier_v1_2"
    )
    for name, expected in V1_2_SOURCE_SHA256.items():
        model.require(
            _sha256(predecessor / name) == expected,
            f"V1.2 source drift: {name}",
        )

    prereg = json.loads((ROOT / runner.PREREG_RELATIVE).read_text())
    schema = json.loads((ROOT / runner.ORACLE_SCHEMA_RELATIVE).read_text())
    model.require(
        prereg["schema"]
        == "nursery-cue-association-frontier-v1-3-scientific-preregistration-v1"
        and prereg["experiment_id"] == model.EXPERIMENT_ID
        and prereg["protocol_evidence_id"] == model.PROTOCOL_ID
        and prereg["execution"]["command_id"] == model.COMMAND_ID
        and prereg["question_key"]
        == "SCIENTIFIC:NURSERY:CUE_ASSOCIATION_FRONTIER:FINITE_FOUR_SEED:V1_3"
        and prereg["status"] == "source-only-unregistered",
        "V1.3 identity or source-only status drift",
    )
    model.require(
        prereg["execution"]["master_seed_text"]
        == list(model.SCIENTIFIC_SEED_TEXT)
        and tuple(prereg["execution"]["master_seed_commitments_sha256"])
        == SEED_COMMITMENTS
        == tuple(
            model.seed_commitment(value) for value in model.SCIENTIFIC_SEED_TEXT
        )
        and len(set(model.SCIENTIFIC_SEED_TEXT)) == 4
        and set(model.SCIENTIFIC_SEED_TEXT).isdisjoint(
            v1_2_model.SCIENTIFIC_SEED_TEXT
        ),
        "fresh textual seed custody drift",
    )
    model.require(
        prereg["execution"]["source_donor_assay_executed"] is False
        and prereg["execution"]["source_donor_rng_calls"] == 0
        and prereg["execution"]["source_donor_seed_conversion"] is False,
        "source donor claimed an assay or stochastic entry",
    )

    model.require(
        model.train_association is v1_2_model.train_association
        and model.transport_summary is v1_2_model.transport_summary
        and model.classify_terminal is v1_2_model.classify_terminal
        and model.TERMINAL_TOKENS is v1_2_model.TERMINAL_TOKENS
        and model.association_drift_batched
        is v1_2_model.association_drift_batched
        and model.evolve_association_rk4_batched
        is v1_2_model.evolve_association_rk4_batched
        and runner._BASE_BUILD_RESULT is v1_2_runner._runtime.build_result
        and runner._BASE_RUN_UNIT is v1_2_runner._runtime.run_unit,
        "V1.2 dynamics/training/learned/terminal delegation drift",
    )
    model.require(
        tuple(prereg["terminal_tokens_in_order"]) == model.TERMINAL_TOKENS
        and len(model.TERMINAL_TOKENS) == 11,
        "terminal vocabulary/order drift",
    )

    control_semantics = schema.get("x-control-key-semantics")
    model.require(
        isinstance(control_semantics, dict)
        and set(control_semantics)
        == {
            "entry_passed",
            "oracle_entry_passed",
            "oracle_retention_passed",
            "paired_no_cue_relative_advantage_median",
            "release_passed",
            "retained_entry_passed",
        }
        and "diagnostic only"
        in control_semantics["paired_no_cue_relative_advantage_median"]
        and prereg["oracle_control_semantics"]["schema_sha256"]
        == ORACLE_SCHEMA_SHA256
        and prereg["primary_endpoints"][
            "oracle_paired_no_cue_relative_advantage_gate"
        ]
        is False,
        "absolute oracle control schema drift",
    )
    predecessor_result = prereg["predecessor_result_falsifier"]
    model.require(
        predecessor_result["result_sha256"] == V1_2_RESULT_SHA256
        and predecessor_result["terminal_token"]
        == "CUE_ASSOCIATION_ORACLE_NO_ENTRY"
        and predecessor_result["oracle_cue_correct"] == "160/160"
        and predecessor_result["oracle_release_correct"] == "160/160"
        and predecessor_result["oracle_absolute_entry_target_passes"]
        == "56/56"
        and predecessor_result["oracle_absolute_retained_target_passes"]
        == "56/56"
        and predecessor_result["oracle_old_relative_entry_target_passes"]
        == "2/56"
        and predecessor_result["eligible_as_v1_3_support"] is False
        and predecessor_result["use_as_seed_selection_or_pooling"] is False
        and prereg["selection_budget"][
            "predecessor_observations_count_as_support"
        ]
        is False,
        "V1.2 falsifier/provenance binding drift",
    )

    model_tree = ast.parse((HERE / "model.py").read_text())
    local_functions = {
        row.name for row in model_tree.body if isinstance(row, ast.FunctionDef)
    }
    model.require(
        "oracle_transport_summary" in local_functions
        and not {
            "association_drift_batched",
            "classify_terminal",
            "completion_gated_observation",
            "evolve_association_rk4_batched",
            "train_association",
            "transport_summary",
        }.intersection(local_functions),
        "V1.3 duplicated predecessor science",
    )
    oracle = _function(model_tree, "oracle_transport_summary")
    oracle_source = ast.get_source_segment((HERE / "model.py").read_text(), oracle)
    model.require(
        isinstance(oracle_source, str)
        and "CUE_COMPARATOR_ADVANTAGE_MIN" not in oracle_source
        and "no_cue_advantage" in oracle_source
        and '"entry_passed": entry_passed' in oracle_source
        and '"retained_entry_passed": bool(entry_passed and release_passed)'
        in oracle_source,
        "oracle gate acquired a relative control path",
    )
    validator_tree = ast.parse((HERE / "validate_results.py").read_text())
    independent = _function(validator_tree, "_oracle_summary")
    model.require(
        not any(
            isinstance(node, ast.Attribute)
            and node.attr == "oracle_transport_summary"
            for node in ast.walk(independent)
        ),
        "validator delegates oracle adjudication back to production",
    )

    for path in (
        HERE / "source_contract_check.py",
        HERE / "tests/test_oracle_control_successor.py",
    ):
        model.require(
            not _called_science_entries(path),
            f"source qualification can enter science: {path.name}",
        )
    model.require(
        model.PROTOCOL_ID
        not in research_registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        "source-only protocol was registered",
    )
    model.require(
        runner.GOVERNED_CLAIM.as_posix() not in runner.SOURCE_PATHS
        and not any(
            relative.startswith(f"{runner.GOVERNED_OUTPUT.as_posix()}/")
            for relative in runner.SOURCE_PATHS
        ),
        "V1.3 source closure acquired an assay artifact",
    )

    actual = {
        path.relative_to(HERE)
        for path in HERE.rglob("*")
        if path.is_file()
        and "__pycache__" not in path.parts
        and path.suffix != ".pyc"
    }
    model.require(actual == PACKAGE_PATHS, "V1.3 package path census drift")
    model.require(
        not any(
            path.name == "__pycache__" or path.suffix == ".pyc"
            for path in HERE.rglob("*")
        ),
        "bytecode cache leaked into V1.3 source custody",
    )
    for relative in runner.SOURCE_PATHS:
        model.require(
            (ROOT / relative).is_file(), f"source closure absent: {relative}"
        )
    return {
        "governance_objects_created": 0,
        "package_paths": len(actual),
        "predecessor_result_role": "falsifier_and_provenance_only",
        "publisher_routes_registered": 0,
        "scientific_assays_executed": 0,
        "scientific_rng_calls": 0,
        "scientific_seed_conversion": False,
        "terminal_tokens": len(model.TERMINAL_TOKENS),
        "v1_2_source_hashes": len(V1_2_SOURCE_SHA256),
    }


def run_focused_tests() -> int:
    name = (
        "experiments.lm_core.nursery_cue_association_frontier_v1_3.tests."
        "test_oracle_control_successor"
    )
    suite = unittest.defaultTestLoader.loadTestsFromName(name)
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=1).run(suite)
    model.require(result.wasSuccessful(), f"focused tests failed:\n{stream.getvalue()}")
    model.require(result.testsRun == 12, "focused hostile-test census drift")
    return result.testsRun


def main() -> int:
    started = time.monotonic()

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("V1.3 source qualification exceeded 60 seconds")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(60)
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
                "status": "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3_SOURCE_PASS",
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
