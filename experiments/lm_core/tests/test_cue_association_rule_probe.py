"""Focused hostile tests for the seedless P2 cue-association rule probe."""

from __future__ import annotations

import ast
import copy
from pathlib import Path
import sys
import time
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_rule_probe_v1 import model, runner


class CueAssociationRuleProbeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.summary = runner.build_summary(
            deadline=time.monotonic() + runner.INTERNAL_WALL_SECONDS
        )

    def test_activated_predecessor_and_cue_are_bound_directly(self) -> None:
        self.assertIs(model.predecessor.cue, model.cue)
        self.assertEqual(
            self.summary["predecessor_binding"],
            {
                "decision_sha256": runner.PREDECESSOR_DECISION_SHA256,
                "result_sha256": runner.PREDECESSOR_RESULT_SHA256,
            },
        )
        self.assertFalse(self.summary["scientific_credit"])

    def test_replay_fixtures_and_completed_label_control(self) -> None:
        replay = self.summary["training_replay"]
        self.assertTrue(replay["endpoint_replay_matches"])
        self.assertEqual(
            replay["baseline_association_sha256"], model.EXPECTED_BASELINE_DIGEST
        )
        self.assertEqual(
            tuple(
                row["transient_endpoint_sha256"]
                for row in replay["presentations"]
            ),
            model.EXPECTED_ENDPOINT_DIGESTS,
        )
        self.assertTrue(
            all(
                row["completed_endpoint"]["endpoint_pass"]
                for row in replay["presentations"]
            )
        )

    def test_literal_running_mean_and_nlms_updates(self) -> None:
        state = model.cue.wrap(
            model.cue.harmonic_state(1)
            + np.linspace(-0.12, 0.13, model.cue.N, dtype=np.float64)
        )
        association = np.full(
            (model.cue.N_OUTPUT, model.cue.N_SOURCE),
            0.03 + 0.02j,
            dtype=np.complex128,
        )
        mean, _mean_residual = model.update_rule("TRM", association, state, 3)
        expected_mean = association + (model.observation(state) - association) / 3.0
        np.testing.assert_array_equal(mean, expected_mean)

        nlms, residual = model.update_rule("TNLMS", association, state, 3)
        source, output = model.phasors(state)
        expected_nlms = association + np.outer(
            output - association @ source / 7.0, np.conj(source)
        )
        np.testing.assert_array_equal(nlms, expected_nlms)
        self.assertLessEqual(residual, model.ALGEBRA_TOLERANCE)
        np.testing.assert_allclose(nlms @ source / 7.0, output, atol=1e-12, rtol=0.0)

    def test_all_rules_emit_update_regressions_maps_and_transport(self) -> None:
        receipts = self.summary["rule_receipts"]
        self.assertEqual(set(receipts), set(model.RULE_NAMES))
        for rule in model.RULE_NAMES:
            with self.subTest(rule=rule):
                receipt = receipts[rule]
                self.assertEqual(len(receipt["updates"]), 8)
                self.assertEqual(len(receipt["final_response_by_target"]), 2)
                self.assertGreaterEqual(receipt["max_prior_response_regression"], 0.0)
                self.assertEqual(len(receipt["map"]["targets"]), 2)
                self.assertIs(type(receipt["transport_pass"]), bool)
                self.assertIs(type(receipt["rule_pass"]), bool)
        self.assertEqual(len(self.summary["dynamics_cells"]), 12)
        self.assertEqual(
            {row["field"] for row in self.summary["dynamics_cells"]},
            set(model.FIELD_NAMES),
        )

    def test_classifier_first_true_order(self) -> None:
        base = {
            "baseline_failure_reproduced": True,
            "completion_label_control_pass": True,
            "endpoint_replay_matches": True,
            "ideal_control_pass": True,
            "probe_valid": True,
            "rule_pass": {"TRM": False, "CRM": True, "TNLMS": False, "CNLMS": True},
            "zero_control_pass": True,
        }
        cases = (
            ({"probe_valid": False}, model.TERMINAL_TOKENS[0]),
            ({"endpoint_replay_matches": False}, model.TERMINAL_TOKENS[1]),
            ({"zero_control_pass": False}, model.TERMINAL_TOKENS[2]),
            ({"ideal_control_pass": False}, model.TERMINAL_TOKENS[3]),
            ({"completion_label_control_pass": False}, model.TERMINAL_TOKENS[4]),
            ({"rule_pass": {"TRM": True, "CRM": True, "TNLMS": True, "CNLMS": True}}, model.TERMINAL_TOKENS[5]),
            ({"rule_pass": {"TRM": False, "CRM": True, "TNLMS": False, "CNLMS": False}}, model.TERMINAL_TOKENS[6]),
            ({"rule_pass": {"TRM": False, "CRM": False, "TNLMS": False, "CNLMS": False}}, model.TERMINAL_TOKENS[7]),
            ({}, model.TERMINAL_TOKENS[8]),
            ({"rule_pass": {"TRM": False, "CRM": False, "TNLMS": True, "CNLMS": True}}, model.TERMINAL_TOKENS[9]),
            ({"rule_pass": {"TRM": False, "CRM": True, "TNLMS": True, "CNLMS": True}}, model.TERMINAL_TOKENS[10]),
            ({"rule_pass": {"TRM": False, "CRM": False, "TNLMS": False, "CNLMS": True}}, model.TERMINAL_TOKENS[11]),
        )
        for changes, expected in cases:
            fixture = copy.deepcopy(base)
            fixture.update(changes)
            with self.subTest(expected=expected):
                self.assertEqual(model.classifier(fixture), expected)

    def test_source_has_no_rng_or_scientific_seed_call(self) -> None:
        source = (ROOT / runner.PACKAGE_RELATIVE / "model.py").read_text(encoding="utf-8")
        tree = ast.parse(source)
        forbidden = {
            "pair_perturbation",
            "rng_for",
            "scientific_seed_values",
            "stable_seed",
        }
        calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
        self.assertFalse(
            any(
                isinstance(node.func, ast.Attribute) and node.func.attr in forbidden
                for node in calls
            )
        )
        self.assertNotIn("np.random", source)
        self.assertEqual(self.summary["configuration"]["rng_calls"], 0)
        self.assertTrue(self.summary["configuration"]["zero_perturbation"])
        self.assertEqual(
            self.summary["terminal_token"],
            model.classifier(self.summary["classification_inputs"]),
        )


if __name__ == "__main__":
    unittest.main()
