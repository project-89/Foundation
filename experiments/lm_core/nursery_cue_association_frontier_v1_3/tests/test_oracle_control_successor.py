"""Hostiles for the dry V1.3 absolute-oracle-control successor."""

from __future__ import annotations

import ast
import copy
import hashlib
import json
from pathlib import Path
import unittest

from experiments.lm_core.command_center import research_registration
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import (
    model as v1_2_model,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import (
    runner as v1_2_runner,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import (
    validate_results as v1_2_validator,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_3 import (
    model,
    runner,
    validate_results,
)


ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parents[1]

V1_2_SOURCE_SHA256 = {
    "model.py": "fd779322fd53fa570f9dafe61fc023c73296665f90f766cbd5236861baaa7dbe",
    "runner.py": "efc00211ee22a12fd2a83af8dbd43ce1c924e8b79824eb7fb92fe4a6c01f6643",
    "validate_results.py": "b34682cbe581d47e46fffb9b8f3c9000399b023df20a6355164228027d6316c2",
}
SEED_COMMITMENTS = (
    "7c7225d1690fbf4568276f41146a694ef62d954494a1c2b46b48c48067e58305",
    "e89bcbe5c8b72f88e931991e9549b1e5e3eeb68a1e9d196936ce08b46e5d8a32",
    "4c074c6f578f381e24501b1fa10fa9c78a9040a7ae1426123d3f39ec1215bd9a",
    "bb4df906edaf38cbdc9de8d412fbfc98263c8900728e03060b8726447566883c",
)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _endpoint(correct: bool, error: float) -> dict[str, object]:
    return {
        "output_requested_error": error,
        "requested_output_correct": correct,
    }


def _receipts(
    correctness: tuple[bool, ...], error: float
) -> list[dict[str, object]]:
    return [_endpoint(value, error) for value in correctness]


def _result_fixture(no_cue_error: float) -> dict[str, object]:
    prefixes: dict[str, object] = {}
    for prefix in model.ALL_PREFIXES:
        pair = {
            "arms": {
                "target_specific_oracle": {
                    "cue_end": _endpoint(True, 0.1),
                    "release_end": _endpoint(True, 0.1),
                },
                "learned_no_cue": {
                    "cue_end": _endpoint(False, no_cue_error),
                    "release_end": _endpoint(False, no_cue_error),
                },
            },
            "opaque_endpoint_payload": f"prefix-{prefix}",
        }
        target = {
            "distractors": {"99": pair},
            "summary": {
                "learned": {"frozen": f"learned-{prefix}"},
                "oracle": {"old": f"relative-{prefix}"},
            },
        }
        prefixes[str(prefix)] = {
            "summary": {
                "direct_passed": True,
                "learned_entry_passed": True,
                "learned_retained_entry_passed": True,
                "oracle_entry_passed": False,
                "oracle_retention_passed": False,
                "wrong_cue_passed": True,
            },
            "targets": {"1": target},
        }
    return {
        "summary": {
            "controls": {
                "direct_passed": True,
                "oracle_entry_passed": False,
                "oracle_retention_passed": False,
                "wrong_cue_passed": True,
            },
            "degraded_cue": {"frozen": True},
            "entry_pass": [True, True, True, True],
            "retained_entry_pass": [True, True, True, True],
            "terminal_token": "CUE_ASSOCIATION_ORACLE_NO_ENTRY",
        },
        "training": {"frozen": "exact-v1.2"},
        "units": [
            {
                "controls": {
                    "direct_passed": True,
                    "oracle_entry_passed": False,
                    "oracle_retention_passed": False,
                    "wrong_cue_passed": True,
                },
                "degraded_cue": {"frozen": True},
                "entry_pass": [True, True, True, True],
                "prefixes": prefixes,
                "retained_entry_pass": [True, True, True, True],
            }
        ],
    }


def _restore_allowed_adjudication_paths(
    revised: dict[str, object], original: dict[str, object]
) -> None:
    revised_summary = revised["summary"]
    original_summary = original["summary"]
    assert isinstance(revised_summary, dict) and isinstance(original_summary, dict)
    revised_summary["terminal_token"] = original_summary["terminal_token"]
    revised_controls = revised_summary["controls"]
    original_controls = original_summary["controls"]
    assert isinstance(revised_controls, dict) and isinstance(original_controls, dict)
    for key in ("oracle_entry_passed", "oracle_retention_passed"):
        revised_controls[key] = original_controls[key]
    revised_units = revised["units"]
    original_units = original["units"]
    assert isinstance(revised_units, list) and isinstance(original_units, list)
    for revised_unit, original_unit in zip(
        revised_units, original_units, strict=True
    ):
        revised_unit_controls = revised_unit["controls"]
        original_unit_controls = original_unit["controls"]
        for key in ("oracle_entry_passed", "oracle_retention_passed"):
            revised_unit_controls[key] = original_unit_controls[key]
        for prefix_key, revised_prefix in revised_unit["prefixes"].items():
            original_prefix = original_unit["prefixes"][prefix_key]
            for key in ("oracle_entry_passed", "oracle_retention_passed"):
                revised_prefix["summary"][key] = original_prefix["summary"][key]
            for target_key, revised_target in revised_prefix["targets"].items():
                revised_target["summary"]["oracle"] = original_prefix["targets"][
                    target_key
                ]["summary"]["oracle"]


class OracleControlSuccessorTests(unittest.TestCase):
    def test_new_identity_and_fresh_text_commitments_are_exact_and_disjoint(self) -> None:
        self.assertEqual(model.EXPERIMENT_ID, "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3")
        self.assertEqual(
            model.PROTOCOL_ID,
            "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3_GOVERNED",
        )
        self.assertEqual(
            model.COMMAND_ID,
            "RUN_NURSERY_CUE_ASSOCIATION_FRONTIER_V1_3_SCIENTIFIC",
        )
        self.assertEqual(len(set(model.SCIENTIFIC_SEED_TEXT)), 4)
        self.assertTrue(
            set(model.SCIENTIFIC_SEED_TEXT).isdisjoint(v1_2_model.SCIENTIFIC_SEED_TEXT)
        )
        self.assertEqual(
            tuple(model.seed_commitment(seed) for seed in model.SCIENTIFIC_SEED_TEXT),
            SEED_COMMITMENTS,
        )
        self.assertTrue(
            set(SEED_COMMITMENTS).isdisjoint(
                v1_2_model.seed_commitment(seed)
                for seed in v1_2_model.SCIENTIFIC_SEED_TEXT
            )
        )

    def test_v1_2_dynamics_training_learned_gates_and_terminal_are_exact(self) -> None:
        predecessor = ROOT / "experiments/lm_core/nursery_cue_association_frontier_v1_2"
        for name, expected in V1_2_SOURCE_SHA256.items():
            self.assertEqual(_sha256(predecessor / name), expected)
        self.assertIs(model.train_association, v1_2_model.train_association)
        self.assertIs(model.transport_summary, v1_2_model.transport_summary)
        self.assertIs(model.classify_terminal, v1_2_model.classify_terminal)
        self.assertIs(model.TERMINAL_TOKENS, v1_2_model.TERMINAL_TOKENS)
        self.assertIs(model.association_drift_batched, v1_2_model.association_drift_batched)
        self.assertIs(
            model.evolve_association_rk4_batched,
            v1_2_model.evolve_association_rk4_batched,
        )
        self.assertIs(model.endpoint_receipt, v1_2_model.endpoint_receipt)
        self.assertIs(runner._BASE_BUILD_RESULT, v1_2_runner._runtime.build_result)
        self.assertIs(runner._BASE_RUN_UNIT, v1_2_runner._runtime.run_unit)
        self.assertIs(validate_results._validator, v1_2_validator._validator)
        self.assertEqual(len(model.TERMINAL_TOKENS), 11)

    def test_absolute_cue_and_release_boundaries_are_exact(self) -> None:
        three_of_four = (True, True, True, False)
        cue = _receipts(three_of_four, 0.25)
        release = _receipts(three_of_four, 0.25)
        no_cue = _receipts((False, False, False, False), 0.01)
        row = model.oracle_transport_summary(cue, release, no_cue)
        self.assertTrue(row["entry_passed"])
        self.assertTrue(row["release_passed"])
        self.assertTrue(row["retained_entry_passed"])
        self.assertEqual(row["cue_fidelity"], 0.75)
        self.assertEqual(row["release_fidelity"], 0.75)
        self.assertEqual(row["release_fidelity_drop"], 0.0)

        cue_low = _receipts((True, True, False, False), 0.25)
        self.assertFalse(
            model.oracle_transport_summary(cue_low, release, no_cue)["entry_passed"]
        )
        cue_error = _receipts(three_of_four, 0.2500000001)
        self.assertFalse(
            model.oracle_transport_summary(cue_error, release, no_cue)[
                "entry_passed"
            ]
        )
        release_low = _receipts((True, True, False, False), 0.25)
        self.assertFalse(
            model.oracle_transport_summary(cue, release_low, no_cue)[
                "release_passed"
            ]
        )
        release_error = _receipts(three_of_four, 0.2500000001)
        self.assertFalse(
            model.oracle_transport_summary(cue, release_error, no_cue)[
                "release_passed"
            ]
        )
        cue_full = _receipts((True, True, True, True), 0.1)
        release_three = _receipts(three_of_four, 0.1)
        drop = model.oracle_transport_summary(cue_full, release_three, no_cue)
        self.assertEqual(drop["release_fidelity_drop"], 0.25)
        self.assertFalse(drop["release_passed"])
        self.assertFalse(drop["retained_entry_passed"])

    def test_relative_oracle_ratio_is_diagnostic_only(self) -> None:
        cue = _receipts((True, True, True, True), 0.1)
        release = _receipts((True, True, True, True), 0.1)
        hostile = model.oracle_transport_summary(
            cue, release, _receipts((False, False, False, False), 0.01)
        )
        generous = model.oracle_transport_summary(
            cue, release, _receipts((False, False, False, False), 1.0)
        )
        self.assertNotEqual(
            hostile["paired_no_cue_relative_advantage_median"],
            generous["paired_no_cue_relative_advantage_median"],
        )
        for key in ("entry_passed", "release_passed", "retained_entry_passed"):
            self.assertEqual(hostile[key], generous[key])
        terminals = {
            model.classify_terminal(
                direct_passed=True,
                oracle_entry_passed=bool(row["entry_passed"]),
                oracle_retention_passed=bool(row["retained_entry_passed"]),
                wrong_cue_passed=True,
                entry_pass=[True, True, True, True],
                retained_entry_pass=[True, True, True, True],
            )
            for row in (hostile, generous)
        }
        self.assertEqual(terminals, {"SUPPORTED_LEARNED_CUE_ASSOCIATION_THROUGH_P5"})

    def test_learned_gate_remains_relative_and_unchanged(self) -> None:
        cue = _receipts((True, True, True, True), 0.1)
        release = _receipts((True, True, True, True), 0.1)
        weak_comparator = _receipts((False, False, False, False), 1.0)
        strong_comparator = _receipts((False, False, False, False), 0.11)
        passed = model.transport_summary(cue, release, weak_comparator, weak_comparator)
        failed = model.transport_summary(
            cue, release, strong_comparator, strong_comparator
        )
        self.assertTrue(passed["entry_passed"])
        self.assertFalse(failed["entry_passed"])

    def test_readjudicator_changes_only_oracle_closure_and_terminal(self) -> None:
        original = _result_fixture(0.01)
        frozen = copy.deepcopy(original)
        revised = runner.readjudicate_oracle_controls(original)
        self.assertEqual(original, frozen, "readjudicator mutated its input")
        self.assertTrue(revised["summary"]["controls"]["oracle_entry_passed"])
        self.assertTrue(revised["summary"]["controls"]["oracle_retention_passed"])
        self.assertEqual(
            revised["summary"]["terminal_token"],
            "SUPPORTED_LEARNED_CUE_ASSOCIATION_THROUGH_P5",
        )
        normalized = copy.deepcopy(revised)
        _restore_allowed_adjudication_paths(normalized, frozen)
        self.assertEqual(normalized, frozen)

    def test_readjudicator_terminal_is_invariant_to_relative_ratio(self) -> None:
        hostile = runner.readjudicate_oracle_controls(_result_fixture(0.01))
        generous = runner.readjudicate_oracle_controls(_result_fixture(1.0))
        hostile_oracle = hostile["units"][0]["prefixes"]["2"]["targets"]["1"][
            "summary"
        ]["oracle"]
        generous_oracle = generous["units"][0]["prefixes"]["2"]["targets"]["1"][
            "summary"
        ]["oracle"]
        self.assertNotEqual(
            hostile_oracle["paired_no_cue_relative_advantage_median"],
            generous_oracle["paired_no_cue_relative_advantage_median"],
        )
        self.assertEqual(hostile["summary"]["controls"], generous["summary"]["controls"])
        self.assertEqual(
            hostile["summary"]["terminal_token"],
            generous["summary"]["terminal_token"],
        )

    def test_validator_has_independent_absolute_oracle_arithmetic(self) -> None:
        cue = _receipts((True, True, True, False), 0.25)
        release = _receipts((True, True, True, False), 0.25)
        no_cue = _receipts((False, False, False, False), 0.001)
        expected = validate_results._oracle_summary(cue, release, no_cue)
        actual = model.oracle_transport_summary(cue, release, no_cue)
        self.assertEqual(expected, actual)
        tree = ast.parse(Path(validate_results.__file__).read_text())
        oracle_function = next(
            node
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "_oracle_summary"
        )
        calls = {
            node.func.attr
            for node in ast.walk(oracle_function)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
        }
        self.assertNotIn("oracle_transport_summary", calls)

    def test_schema_and_prereg_define_every_control_key(self) -> None:
        schema = json.loads((HERE / "oracle_control.schema.json").read_text())
        prereg = json.loads((HERE / "scientific_preregistration.json").read_text())
        semantics = schema["x-control-key-semantics"]
        self.assertEqual(
            set(semantics),
            {
                "entry_passed",
                "oracle_entry_passed",
                "oracle_retention_passed",
                "paired_no_cue_relative_advantage_median",
                "release_passed",
                "retained_entry_passed",
            },
        )
        self.assertIn("diagnostic only", semantics["paired_no_cue_relative_advantage_median"])
        self.assertEqual(
            prereg["oracle_control_semantics"]["schema_sha256"],
            _sha256(HERE / "oracle_control.schema.json"),
        )
        self.assertFalse(
            prereg["primary_endpoints"][
                "oracle_paired_no_cue_relative_advantage_gate"
            ]
        )

    def test_v1_2_negative_and_physical_metrics_are_falsifier_not_support(self) -> None:
        prereg = json.loads((HERE / "scientific_preregistration.json").read_text())
        row = prereg["predecessor_result_falsifier"]
        self.assertEqual(
            row["result_sha256"],
            "772bc86d63a098815a9b2a0927d59095332404e97badc8dccd3f5a116ba89241",
        )
        self.assertEqual(row["terminal_token"], "CUE_ASSOCIATION_ORACLE_NO_ENTRY")
        self.assertEqual(row["oracle_cue_correct"], "160/160")
        self.assertEqual(row["oracle_release_correct"], "160/160")
        self.assertEqual(row["oracle_absolute_entry_target_passes"], "56/56")
        self.assertEqual(row["oracle_old_relative_entry_target_passes"], "2/56")
        self.assertFalse(row["eligible_as_v1_3_support"])
        self.assertFalse(row["use_as_seed_selection_or_pooling"])
        self.assertFalse(
            prereg["selection_budget"]["predecessor_observations_count_as_support"]
        )

    def test_source_donor_is_unregistered_and_excludes_assay_artifacts(self) -> None:
        self.assertNotIn(
            model.PROTOCOL_ID,
            research_registration.SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS,
        )
        self.assertNotIn(runner.GOVERNED_CLAIM.as_posix(), runner.SOURCE_PATHS)
        self.assertFalse(
            any(
                relative.startswith(f"{runner.GOVERNED_OUTPUT.as_posix()}/")
                for relative in runner.SOURCE_PATHS
            )
        )
        prereg = json.loads((HERE / "scientific_preregistration.json").read_text())
        self.assertEqual(prereg["status"], "source-only-unregistered")
        self.assertFalse(prereg["execution"]["source_donor_assay_executed"])
        self.assertEqual(prereg["execution"]["source_donor_rng_calls"], 0)
        self.assertFalse(prereg["execution"]["source_donor_seed_conversion"])

    def test_qualification_and_hostile_files_cannot_enter_science(self) -> None:
        forbidden = {
            "build_result",
            "direct_perturbations",
            "pair_perturbation",
            "rng_for",
            "run_unit",
            "scientific_seed_values",
        }
        for relative in (
            Path("source_contract_check.py"),
            Path("tests/test_oracle_control_successor.py"),
        ):
            path = HERE / relative
            tree = ast.parse(path.read_text())
            called = set()
            for node in ast.walk(tree):
                if (
                    not isinstance(node, ast.Call)
                    or not isinstance(node.func, ast.Attribute)
                    or not isinstance(node.func.value, ast.Name)
                    or node.func.value.id not in {"model", "runner"}
                ):
                    continue
                called.add(node.func.attr)
            self.assertTrue(forbidden.isdisjoint(called), f"science entry in {relative}")


if __name__ == "__main__":
    unittest.main()
