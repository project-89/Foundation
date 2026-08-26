#!/usr/bin/env python3
"""Focused synthetic-only qualification for the multiwell source bundle."""

from __future__ import annotations

import argparse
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
from experiments.lm_core.command_center import research_registration
from experiments.lm_core.command_center import scientific_result_publisher
from experiments.lm_core.command_center import work_objects
from experiments.lm_core.nursery_multiwell_append_recall_v2 import model, runner


DESIGN_SHA256 = "19894360fd1fc2c15398dc5f46a65260b58b1e95d56ab784869010b26b98a605"
PREREGISTRATION_SHA256 = "e844faa406be5b57cefa65803b5c7d235445fca504344a6c57e4472f658485b6"
HYPOTHESIS_DEFINITION_SHA256 = (
    "96882a1ef5d0f22dc0f31d8dbb9d9819dee6a4bdb850405572d68f16a7964079"
)
SCAR_WORK_ID = "lmw2-9db503be0e051942e5feb029a0cbd062"
SCAR_WORK_SPEC_SHA256 = (
    "d66c5d4bfd1b5b6fb89a61ffea783f124ed6b432aae2b96ef177f386a043fa4a"
)
SCAR_DECISION_SHA256 = (
    "62fac22fdd56f41ef6a6eaf9bb81e6ddff5dab39c85afb0e37c285d910cbe327"
)
PACKAGE_PATHS = {
    Path(relative).relative_to("experiments/lm_core/nursery_multiwell_append_recall_v2")
    for relative in runner.SOURCE_PATHS
    if relative.startswith("experiments/lm_core/nursery_multiwell_append_recall_v2/")
}


def check_static_source() -> dict[str, object]:
    model.require(runner.sha256_file(ROOT / runner.DESIGN_RELATIVE) == DESIGN_SHA256, "design digest drift")
    model.require(
        runner.sha256_file(ROOT / runner.PREREG_RELATIVE) == PREREGISTRATION_SHA256,
        "scientific preregistration digest drift",
    )
    hypothesis = json.loads((ROOT / runner.HYPOTHESIS_RELATIVE).read_text(encoding="utf-8"))
    preregistration = json.loads(
        (ROOT / runner.PREREG_RELATIVE).read_text(encoding="utf-8")
    )
    predecessor_preregistration = json.loads(
        (
            ROOT
            / "experiments/lm_core/nursery_multiwell_append_recall_v1/"
            "scientific_preregistration.json"
        ).read_text(encoding="utf-8")
    )
    scar_spec = json.loads(
        (
            ROOT
            / f"program/living_mind/work_objects/{SCAR_WORK_ID}/work_spec/"
            f"{SCAR_WORK_SPEC_SHA256}.json"
        ).read_text(encoding="utf-8")
    )
    scar_decision = json.loads(
        (
            ROOT
            / f"program/living_mind/work_objects/{SCAR_WORK_ID}/decision/"
            f"{SCAR_DECISION_SHA256}.json"
        ).read_text(encoding="utf-8")
    )
    model.require(
        work_objects.validate_record(ROOT, scar_spec)["object_sha256"]
        == SCAR_WORK_SPEC_SHA256
        and work_objects.validate_record(ROOT, scar_decision)["object_sha256"]
        == SCAR_DECISION_SHA256
        and scar_decision["work_id"] == SCAR_WORK_ID
        and scar_decision["work_spec_sha256"] == SCAR_WORK_SPEC_SHA256
        and scar_decision["disposition"] == "complete",
        "scar COMPLETE dependency identity drift",
    )
    model.require(
        hypothesis["definition_sha256"] == HYPOTHESIS_DEFINITION_SHA256,
        "hypothesis definition identity drift",
    )
    model.require(
        research_hypotheses.definition_sha256(hypothesis)
        == HYPOTHESIS_DEFINITION_SHA256,
        "hypothesis definition does not recompute",
    )
    model.require(
        preregistration["execution"]["rk4_dt"] == model.DT == 0.005,
        "qualified RK4 step-size identity drift",
    )
    model.require(
        preregistration["execution"]["rk4_dt_mechanics_custody"]
        == {
            "candidate_dt": 0.005,
            "mechanics_changed": False,
            "predecessor_protocol": "NURSERY_MULTIWELL_APPEND_RECALL_V1_GOVERNED",
            "scientific_seeds_accessed": False,
            "v2_long_dynamics_executed": False,
            "v2_synthetic_test_seed": runner.SYNTHETIC_SEED,
        },
        "RK4 mechanics-custody receipt drift",
    )
    mechanics_execution_keys = {
        "cue_duration",
        "cue_perturbation_rms",
        "cue_strength",
        "direct_duration",
        "direct_perturbation_rms",
        "direct_replicates",
        "ep_nested_chain_counts",
        "phase_timeout_seconds",
        "rk4_dt",
        "withdrawal_duration",
    }
    model.require(
        preregistration["geometry"] == predecessor_preregistration["geometry"]
        and preregistration["primary_endpoints"]
        == predecessor_preregistration["primary_endpoints"]
        and {
            key: preregistration["execution"][key]
            for key in mechanics_execution_keys
        }
        == {
            key: predecessor_preregistration["execution"][key]
            for key in mechanics_execution_keys
        },
        "V2 mechanics, durations, replicates, or thresholds drifted",
    )

    def mechanics_ast(path: Path) -> str:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        identity_names = {
            "EXPERIMENT_ID",
            "INVALID_ASSAY_TOKEN",
            "PROTOCOL_ID",
            "TERMINAL_TOKENS",
        }
        tree.body = [
            row
            for row in tree.body
            if not (
                isinstance(row, (ast.Assign, ast.AnnAssign))
                and any(
                    isinstance(target, ast.Name) and target.id in identity_names
                    for target in (
                        row.targets if isinstance(row, ast.Assign) else [row.target]
                    )
                )
            )
        ]
        return ast.dump(tree, include_attributes=False)

    model.require(
        mechanics_ast(HERE / "model.py")
        == mechanics_ast(
            ROOT
            / "experiments/lm_core/nursery_multiwell_append_recall_v1/model.py"
        ),
        "V2 model mechanics differ beyond identity and terminal vocabulary",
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
    model.require(
        model.PROTOCOL_ID in research_registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        "scientific completion route is absent",
    )
    model.require(
        scientific_result_publisher._protocol_adapter(model.PROTOCOL_ID)
        is scientific_result_publisher._validate_nursery_multiwell_append_recall_v2,
        "publisher adapter is not registered directly",
    )
    model.validate_graph()
    structural = model.validate_structural_census()
    force = model.validate_force_sign()
    reserved = tuple(str(seed) for seed in runner.SCIENTIFIC_SEEDS)
    allowed = {
        runner.DESIGN_RELATIVE.as_posix(),
        runner.PREREG_RELATIVE.as_posix(),
        "experiments/lm_core/nursery_multiwell_append_recall_v2/runner.py",
        "experiments/lm_core/command_center/scientific_result_publisher.py",
    }
    for relative in runner.SOURCE_PATHS:
        text = (ROOT / relative).read_text(encoding="utf-8")
        if relative not in allowed:
            model.require(
                all(token not in text for token in reserved),
                f"scientific seed leaked outside frozen custody: {relative}",
            )
    test_text = (HERE / "tests/test_multiwell_append_recall.py").read_text(encoding="utf-8")
    model.require(str(runner.SYNTHETIC_SEED) in test_text, "synthetic seed absent from tests")
    return {
        "force_sign": force,
        "global_transverse_min": min(
            row["transverse_min_eigenvalue"] for row in structural
        ),
        "mechanics_ast_identical": True,
        "package_paths": len(actual),
        "scar_decision_sha256": SCAR_DECISION_SHA256,
    }


def run_focused_tests() -> int:
    names = (
        "experiments.lm_core.nursery_multiwell_append_recall_v2.tests.test_multiwell_append_recall",
        "experiments.lm_core.tests.test_research_runtime.ResearchRuntimeTests."
        "test_nursery_multiwell_v2_protocol_has_reviewed_completion_route",
        "experiments.lm_core.tests.test_scientific_result_publisher."
        "ScientificResultPublisherTests.test_nursery_multiwell_v2_adapter_is_registered_directly",
        "experiments.lm_core.tests.test_scientific_result_publisher."
        "ScientificResultPublisherTests."
        "test_nursery_multiwell_v2_adapter_enforces_hard_control_completion",
        "experiments.lm_core.tests.test_scientific_result_publisher."
        "ScientificResultPublisherTests."
        "test_nursery_multiwell_v2_validator_chamber_is_authority_exact",
    )
    suite = unittest.defaultTestLoader.loadTestsFromNames(names)
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=1).run(suite)
    model.require(result.wasSuccessful(), f"focused tests failed:\n{stream.getvalue()}")
    return result.testsRun


def full_synthetic_microbenchmark(*, dt: float) -> dict[str, object]:
    base = runner.scenario_definitions(include_controls=True)
    expanded = {
        f"lane-{lane}/{scenario_id}": {**scenario, "lane": lane}
        for lane in range(4)
        for scenario_id, scenario in base.items()
    }
    timings: dict[str, object] = {}
    started = time.monotonic()

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("full synthetic microbenchmark exceeded 360 seconds")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(360)
    try:
        runner.run_scenario_batch(
            (runner.SYNTHETIC_SEED,),
            expanded,
            direct_duration=model.DIRECT_DURATION,
            cue_duration=model.CUE_DURATION,
            withdrawal_duration=model.WITHDRAW_DURATION,
            dt=dt,
            replicates=16,
            deadline=started + 360,
            timings=timings,
        )
        ep_started = time.monotonic()
        final = model.Carrier("product", model.MemoryBank.prefix(5))
        for lane in range(4):
            for address in model.STORED_ADDRESSES:
                runner._nested_ep(
                    runner.SYNTHETIC_SEED,
                    address,
                    final,
                    lane=lane,
                )
        timings["nested_ep_seconds"] = time.monotonic() - ep_started
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)
    elapsed = time.monotonic() - started
    model.require(elapsed < 360.0, "synthetic full-wall estimate exceeds recovery-margin wall")
    categories = {
        "diagnostic": 6,
        "hard_control": 3,
        "primary": 5,
    }
    model.require(len(base) == sum(categories.values()), "benchmark scenario census drift")
    model.require(timings.get("direct_states") == 2304, "direct state census drift")
    model.require(timings.get("cue_states") == 468, "cue state census drift")
    return {
        "duration_seconds": elapsed,
        "dt": dt,
        "governed_shape_match": True,
        "lane_count": 4,
        "master_seed": runner.SYNTHETIC_SEED,
        "runtime_only": True,
        "scenario_categories_per_lane": categories,
        "scenario_count_batched": len(expanded),
        "timings": timings,
    }


def _dynamic_projection(
    rows: dict[str, dict[str, dict[str, object]]],
) -> dict[str, object]:
    """Project every frozen dynamic gate input without retaining any state."""

    projection: dict[str, object] = {}
    for scenario_id, by_seed in rows.items():
        seed_row = by_seed[str(runner.SYNTHETIC_SEED)]
        cells = seed_row["cells"]
        for address, cell in cells.items():
            direct = cell["direct"]
            prefix = f"{scenario_id}/target={address}"
            projection[f"{prefix}/direct-classification"] = direct[
                "classification_sha256"
            ]
            projection[f"{prefix}/direct-correct"] = direct["correct"]
            projection[f"{prefix}/direct-passed"] = direct["passed"]
            projection[f"{prefix}/direct-count-gate"] = bool(
                int(direct["correct"])
                >= __import__("math").ceil(0.9375 * int(direct["replicates"]))
            )
            projection[f"{prefix}/direct-relative-error-gate"] = bool(
                float(direct["terminal_error_median"])
                <= 0.10 * float(direct["initial_error_median"])
            )
            projection[f"{prefix}/direct-absolute-error-gate"] = bool(
                float(direct["terminal_error_median"]) <= 0.03
            )
            projection[f"{prefix}/direct-error"] = direct["terminal_error_median"]
            projection[f"{prefix}/direct-ratio"] = direct[
                "terminal_to_initial_median_ratio"
            ]
            projection[f"{prefix}/direct-stream"] = direct[
                "perturbation_sha256"
            ]
            cue_withdrawal = cell["cue_withdrawal"]
            if cue_withdrawal is None:
                continue
            cue = cue_withdrawal["cue"]
            withdrawal = cue_withdrawal["withdrawal"]
            projection[f"{prefix}/cue-classification"] = cue[
                "classification_sha256"
            ]
            projection[f"{prefix}/cue-correct"] = cue["correct"]
            projection[f"{prefix}/cue-passed"] = cue["passed"]
            projection[f"{prefix}/cue-fidelity-gate"] = bool(
                float(cue["fidelity"]) >= 0.75
            )
            projection[f"{prefix}/cue-error-gate"] = bool(
                float(cue["output_error_median"]) <= 0.25
            )
            projection[f"{prefix}/cue-advantage-gate"] = bool(
                float(cue["paired_no_cue_relative_advantage_median"]) >= 0.30
            )
            projection[f"{prefix}/cue-error"] = cue["output_error_median"]
            projection[f"{prefix}/cue-advantage"] = cue[
                "paired_no_cue_relative_advantage_median"
            ]
            projection[f"{prefix}/withdrawal-classification"] = withdrawal[
                "classification_sha256"
            ]
            projection[f"{prefix}/withdrawal-correct"] = withdrawal["correct"]
            projection[f"{prefix}/withdrawal-passed"] = withdrawal["passed"]
            projection[f"{prefix}/withdrawal-fidelity-gate"] = bool(
                float(withdrawal["fidelity"]) >= 0.75
            )
            projection[f"{prefix}/withdrawal-error-gate"] = bool(
                float(withdrawal["output_error_median"]) <= 0.25
            )
            projection[f"{prefix}/withdrawal-drop-gate"] = bool(
                float(withdrawal["fidelity_drop"]) <= 0.05 + 1e-15
            )
            projection[f"{prefix}/withdrawal-error"] = withdrawal[
                "output_error_median"
            ]
            projection[f"{prefix}/withdrawal-drop"] = withdrawal[
                "fidelity_drop"
            ]
            projection[f"{prefix}/cue-stream"] = cue_withdrawal[
                "perturbation_sha256"
            ]
        pooled = seed_row["pooled"]
        projection[f"{scenario_id}/pooled-direct-gate"] = pooled["direct_passed"]
        projection[f"{scenario_id}/pooled-cue-gate"] = pooled["cue_passed"]
        projection[f"{scenario_id}/pooled-withdrawal-gate"] = pooled[
            "withdrawal_passed"
        ]
        if scenario_id == "unwritten":
            withdrawal = cells[str(model.UNWRITTEN_ADDRESS)]["cue_withdrawal"][
                "withdrawal"
            ]
            projection["unwritten/specificity-fidelity-gate"] = bool(
                float(withdrawal["fidelity"]) <= 0.25
            )
        if scenario_id == "overwrite":
            old = runner._aggregate_cells(cells, (1, 2, 3, 4))
            old_max = max(
                float(old["direct_fidelity"]),
                float(old["cue_fidelity"]),
                float(old["withdrawal_fidelity"]),
            )
            projection["overwrite/old-fidelity-gate"] = bool(old_max <= 0.25)
    return projection


def dt_stability_comparison() -> dict[str, object]:
    """Compare the frozen primary/hard-control assay at .002 and .005.

    The 1e-3 numerical tolerance and exact categorical identity requirement are
    declared in source before the sole allowed synthetic master is evaluated.
    Descriptive additive/oracle/EP arms cannot influence this calibration.
    """

    all_scenarios = runner.scenario_definitions(include_controls=True)
    scenario_ids = (
        "primary-1",
        "primary-2",
        "primary-3",
        "primary-4",
        "primary-5",
        "edge-label-scramble",
        "overwrite",
        "unwritten",
    )
    scenarios = {scenario_id: all_scenarios[scenario_id] for scenario_id in scenario_ids}
    runs: dict[str, dict[str, object]] = {}
    projections: dict[str, dict[str, object]] = {}
    comparison_started = time.monotonic()

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("dt stability comparison exceeded 300 seconds")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(300)
    try:
        for dt in (0.002, 0.005):
            timings: dict[str, object] = {}
            rows = runner.run_scenario_batch(
                (runner.SYNTHETIC_SEED,),
                scenarios,
                direct_duration=model.DIRECT_DURATION,
                cue_duration=model.CUE_DURATION,
                withdrawal_duration=model.WITHDRAW_DURATION,
                dt=dt,
                replicates=16,
                deadline=comparison_started + 300,
                timings=timings,
            )
            key = format(dt, ".3f")
            projections[key] = _dynamic_projection(rows)
            runs[key] = {"dt": dt, "timings": timings}
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)

    baseline = projections["0.002"]
    candidate = projections["0.005"]
    model.require(baseline.keys() == candidate.keys(), "dt projection key drift")
    categorical = {
        key: value
        for key, value in baseline.items()
        if isinstance(value, (bool, int, str))
    }
    model.require(
        all(candidate[key] == value for key, value in categorical.items()),
        "dt comparison changed a count, gate, or paired RNG digest",
    )
    numeric_deltas = {
        key: abs(float(candidate[key]) - float(value))
        for key, value in baseline.items()
        if isinstance(value, float)
    }
    max_key = max(numeric_deltas, key=numeric_deltas.__getitem__)
    max_delta = numeric_deltas[max_key]
    model.require(max_delta <= 1e-3, "dt comparison exceeded frozen endpoint tolerance")
    elapsed = time.monotonic() - comparison_started
    model.require(elapsed < 300.0, "dt stability comparison exceeded source wall")
    return {
        "categorical_fields": len(categorical),
        "duration_seconds": elapsed,
        "endpoint_tolerance": 1e-3,
        "master_seed": runner.SYNTHETIC_SEED,
        "max_endpoint_delta": max_delta,
        "max_endpoint_delta_field": max_key,
        "numeric_fields": len(numeric_deltas),
        "runs": runs,
        "scenario_categories": {"hard_control": 3, "primary": 5},
        "scenario_count": len(scenarios),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--full-microbenchmark", action="store_true")
    parser.add_argument("--benchmark-dt", type=float, default=model.DT)
    parser.add_argument("--dt-comparison", action="store_true")
    args = parser.parse_args()
    started = time.monotonic()
    static = check_static_source()
    tests = run_focused_tests()
    benchmark = (
        full_synthetic_microbenchmark(dt=args.benchmark_dt)
        if args.full_microbenchmark
        else None
    )
    comparison = dt_stability_comparison() if args.dt_comparison else None
    print(
        json.dumps(
            {
                "benchmark": benchmark,
                "dt_comparison": comparison,
                "duration_seconds": time.monotonic() - started,
                "focused_tests": tests,
                "schema": "nursery-multiwell-append-recall-v2-source-contract-pass-v1",
                "static": static,
                "synthetic_seed_only": True,
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (model.MultiwellError, TimeoutError) as exc:
        print(f"SOURCE_CONTRACT_FAILURE: {exc}", file=sys.stderr)
        raise SystemExit(2)
