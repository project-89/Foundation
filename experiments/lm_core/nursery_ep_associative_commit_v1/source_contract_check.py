#!/usr/bin/env python3
"""Fast, non-scientific qualification of the Nursery EP source contract."""

from __future__ import annotations

import hashlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import unittest


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.command_center import research_registration
from experiments.lm_core.command_center import scientific_result_publisher


PROTOCOL_ID = "NURSERY_EP_ASSOCIATIVE_COMMIT_V1_GOVERNED"


CONTROL_TEST_MODULES = (
    "experiments.lm_core.tests.test_research_executor",
    "experiments.lm_core.tests.test_research_runtime",
    "experiments.lm_core.tests.test_scientific_result_publisher",
)
FOUNDATION_CONTROL_TESTS = (
    "ProgramValidationTests.test_launch_preflight_is_read_only_and_fail_closed",
    "ProgramValidationTests.test_launch_preflight_attempt_census_excludes_readiness_candidate",
)
HYPOTHESIS_DEFINITION = "20b42008371c35ca561e5f1d3f2986c4236fd6ac6a48c2f0ab65f624ede44187"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def run_control_tests() -> int:
    suite = unittest.defaultTestLoader.loadTestsFromNames(CONTROL_TEST_MODULES)
    foundation_spec = importlib.util.spec_from_file_location(
        "nursery_ep_foundation_control_tests", ROOT / "tests/test_foundationctl.py"
    )
    require(
        foundation_spec is not None and foundation_spec.loader is not None,
        "cannot load Foundation preflight tests",
    )
    foundation_tests = importlib.util.module_from_spec(foundation_spec)
    sys.modules[foundation_spec.name] = foundation_tests
    foundation_spec.loader.exec_module(foundation_tests)
    suite.addTests(
        unittest.defaultTestLoader.loadTestsFromNames(
            FOUNDATION_CONTROL_TESTS, foundation_tests
        )
    )
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=1).run(suite)
    require(result.wasSuccessful(), f"Foundation control tests failed: {stream.getvalue()}")
    return result.testsRun


def run_transaction_tests() -> None:
    path = HERE / "tests/test_transaction.py"
    spec = importlib.util.spec_from_file_location("nursery_ep_source_contract_tests", path)
    require(spec is not None and spec.loader is not None, "cannot load transaction tests")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    suite = unittest.defaultTestLoader.loadTestsFromModule(module)
    result = unittest.TextTestRunner(stream=sys.stderr, verbosity=1).run(suite)
    require(result.wasSuccessful() and result.testsRun == 2, "transaction tests failed or drifted")


def main() -> int:
    import numpy as np

    require(sys.version_info[:3] == (3, 12, 11), "exact Python runtime drifted")
    require(np.__version__ == "2.2.6", "exact NumPy runtime drifted")
    prereg_path = HERE / "scientific_preregistration.json"
    prereg = json.loads(prereg_path.read_text(encoding="utf-8"))
    require(prereg["protocol_evidence_id"] == PROTOCOL_ID, "protocol identity drifted")
    require(prereg["status"] == "scientific-preregistered", "preregistration status drifted")
    require(prereg["hypothesis_id"] == "LMHYP-0029", "hypothesis identity drifted")
    require(prereg["claim"]["max_rung"] == 0, "claim rung drifted")
    require(prereg["execution"]["phase_timeout_seconds"] == 900, "phase ceiling drifted")
    require(prereg["storage"]["output_files_max"] == 64, "file ceiling drifted")
    require(prereg["storage"]["output_bytes_max"] == 50_000_000, "byte ceiling drifted")
    hypothesis = json.loads(
        (ROOT / "experiments/lm_core/hypotheses/LMHYP-0029.json").read_text(encoding="utf-8")
    )
    require(
        hypothesis["definition_sha256"] == HYPOTHESIS_DEFINITION,
        "hypothesis definition drifted",
    )
    require(
        PROTOCOL_ID in research_registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        "registration has no Nursery scientific completion route",
    )
    require(
        scientific_result_publisher.PROTOCOL_ADAPTERS.get(PROTOCOL_ID)
        is scientific_result_publisher._validate_nursery_ep_v1,
        "publisher has no direct reviewed Nursery adapter",
    )
    runner_spec = importlib.util.spec_from_file_location("nursery_ep_source_contract_runner", HERE / "runner.py")
    require(runner_spec is not None and runner_spec.loader is not None, "cannot load governed runner")
    runner = importlib.util.module_from_spec(runner_spec)
    sys.modules[runner_spec.name] = runner
    runner_spec.loader.exec_module(runner)
    registered = sorted(
        (ROOT / "program/living_mind/work_objects").glob("*/work_spec/*.json")
    )
    nursery_specs = [
        path for path in registered
        if json.loads(path.read_text(encoding="utf-8")).get("question", {}).get("protocol_evidence_id")
        == PROTOCOL_ID
    ]
    require(nursery_specs, "no registered Nursery WorkSpec is available for custody check")
    selected_spec = nursery_specs[-1]
    selected_work = selected_spec.parents[1].name
    selected_sha = selected_spec.stem
    selected = runner.select_governed_activity({"active": [{
        "actor": "foundation-ci", "object_sha256": selected_sha, "work_id": selected_work,
    }]})
    require(selected["actor"] == "foundation-ci", "executor custody selector drifted")
    refused = runner.select_governed_activity({"active": [{
        "actor": "codex-retention-builder-v1-4", "object_sha256": selected_sha, "work_id": selected_work,
    }]})
    require(refused["actor"] != "foundation-ci", "producer custody was mistaken for executor custody")
    run_transaction_tests()
    control_tests = run_control_tests()
    print(json.dumps({
        "control_tests": control_tests,
        "experiment_execution": False,
        "hypothesis_definition_sha256": HYPOTHESIS_DEFINITION,
        "preregistration_sha256": sha256_file(prereg_path),
        "protocol_evidence_id": PROTOCOL_ID,
        "publisher_adapter_registered": True,
        "scientific_credit": False,
        "executor_custody_checks": 2,
        "transaction_tests": 2,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
