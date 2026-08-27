"""Focused hostile tests for the seedless completion-gate diagnostic."""

from __future__ import annotations

import ast
import copy
import json
from pathlib import Path
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_completion_gate_v1 import (
    model,
    runner,
)


class CueAssociationCompletionGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = (ROOT / runner.RESULT_RELATIVE).read_bytes()
        cls.summary = json.loads(cls.raw)

    def test_predecessor_result_and_claim_ceiling_are_bound(self) -> None:
        self.assertEqual(
            self.summary["predecessor_binding"],
            {
                "diagnostic_id": "NURSERY_CUE_ASSOCIATION_P2_P4_LOCALIZATION_V1",
                "result_sha256": runner.PREDECESSOR_RESULT_SHA256,
                "terminal_token": "CARRIER_ONLY_BIAS_OR_TRANSPORT",
            },
        )
        self.assertFalse(self.summary["scientific_credit"])
        self.assertIn("No scientific", self.summary["claim_ceiling"])

    def test_teacher_and_autonomous_fixture_replay_are_exact(self) -> None:
        for prefix in model.PREFIXES:
            with self.subTest(prefix=prefix):
                training = self.summary["training"][str(prefix)]
                rows = training["presentations"]
                self.assertTrue(training["teacher_replay_matches"])
                self.assertTrue(training["autonomous_replay_matches"])
                self.assertEqual(
                    tuple(row["transient_endpoint_sha256"] for row in rows),
                    model.EXPECTED_TRANSIENT_DIGESTS[prefix],
                )
                self.assertEqual(
                    tuple(row["autonomous"]["state_sha256"] for row in rows),
                    model.EXPECTED_AUTONOMOUS_COMPLETION_DIGESTS[prefix],
                )
                self.assertEqual(
                    training["autonomous_crm_sha256"],
                    model.EXPECTED_CRM_DIGESTS[prefix],
                )
                self.assertEqual(
                    training["autonomous_cnlms_sha256"],
                    model.EXPECTED_ACNLMS_DIGESTS[prefix],
                )
                self.assertTrue(
                    all(
                        row[gate]["interpolation_residual"]
                        <= model.ALGEBRA_TOLERANCE
                        for row in rows
                        for gate in model.COMPLETION_GATES
                    )
                )

    def test_common_hd_starts_and_static_only_s0_are_literal(self) -> None:
        cells = self.summary["dynamics_cells"]
        for row in cells:
            expected = model.cue.digest_float64(
                model.cue.harmonic_state(int(row["distractor"]))
            )
            self.assertEqual(row["initial_sha256"], expected)
        self.assertTrue(self.summary["configuration"]["no_dynamic_s0"])
        for prefix in model.PREFIXES:
            for field in (*model.FIELD_NAMES, "ACRM_STATIC_ONLY", "HCRM_STATIC_ONLY"):
                self.assertEqual(
                    self.summary["field_maps"][str(prefix)][field]["s0_dynamic_cells"],
                    0,
                )
        source = (ROOT / runner.PACKAGE_RELATIVE / "model.py").read_text(encoding="utf-8")
        self.assertNotIn("neutral_initial", source)

    def test_dynamic_census_is_deduplicated_and_receipts_are_exact(self) -> None:
        cells = self.summary["dynamics_cells"]
        self.assertEqual(len(cells), 80)
        correct = [row for row in cells if row["condition"] == "correct"]
        no_cue = [row for row in cells if row["condition"] == "no_cue"]
        self.assertEqual(len(correct), 56)
        self.assertEqual(len(no_cue), 24)
        self.assertEqual(
            {field: sum(row["field"] == field for row in cells) for field in model.FIELD_NAMES},
            {field: 20 for field in model.FIELD_NAMES},
        )
        self.assertEqual(
            self.summary["configuration"]["total_endpoint_receipt_count"],
            208,
        )
        no_cue_keys = {
            (row["prefix"], row["distractor"], row["field"])
            for row in no_cue
        }
        self.assertEqual(len(no_cue_keys), 24)

    def test_literal_cnlms_and_bls_static_controls(self) -> None:
        state = model.cue.wrap(
            model.cue.harmonic_state(1)
            + np.linspace(-0.12, 0.13, model.cue.N, dtype=np.float64)
        )
        association = np.full(
            (model.cue.N_OUTPUT, model.cue.N_SOURCE),
            0.03 + 0.02j,
            dtype=np.complex128,
        )
        updated, residual = model.update_cnlms(association, state)
        source, output = model.phasors(state)
        denominator = float(np.vdot(source, source).real)
        expected = association + (
            model.cue.N_SOURCE
            * np.outer(
                output - association @ source / model.cue.N_SOURCE,
                np.conj(source),
            )
            / denominator
        )
        np.testing.assert_array_equal(updated, expected)
        self.assertLessEqual(residual, model.ALGEBRA_TOLERANCE)
        for prefix in model.PREFIXES:
            algebra = self.summary["controls"]["bls_algebra"][str(prefix)]
            field = self.summary["field_maps"][str(prefix)]["BLS"]
            self.assertTrue(algebra["passed"])
            self.assertTrue(field["map_pass"])
            self.assertLessEqual(field["s0_response_norm"], model.ALGEBRA_TOLERANCE)

    def test_classifier_first_true_precedence(self) -> None:
        base = {
            "autonomous_completion_replay_matches": True,
            "autonomous_transport_pass": False,
            "bls_control_pass": True,
            "carrier_compatible_hd_retention_pass": True,
            "cnlms_update_pass": True,
            "completion_gate_effect_pass": True,
            "held_command_map_pass": True,
            "held_geometry_pass": True,
            "held_output_latch_pass": True,
            "held_s0_leakage_pass": True,
            "held_source_control_pass": True,
            "held_transport_pass": True,
            "probe_valid": True,
            "teacher_endpoint_replay_matches": True,
        }
        cases = (
            ({"probe_valid": False}, model.TERMINAL_TOKENS[0]),
            ({"teacher_endpoint_replay_matches": False}, model.TERMINAL_TOKENS[1]),
            ({"autonomous_completion_replay_matches": False}, model.TERMINAL_TOKENS[2]),
            ({"carrier_compatible_hd_retention_pass": False}, model.TERMINAL_TOKENS[3]),
            ({"bls_control_pass": False}, model.TERMINAL_TOKENS[4]),
            ({"held_source_control_pass": False}, model.TERMINAL_TOKENS[5]),
            ({"held_output_latch_pass": False}, model.TERMINAL_TOKENS[6]),
            ({"held_geometry_pass": False}, model.TERMINAL_TOKENS[7]),
            ({"cnlms_update_pass": False}, model.TERMINAL_TOKENS[8]),
            ({"held_s0_leakage_pass": False}, model.TERMINAL_TOKENS[9]),
            ({"held_command_map_pass": False}, model.TERMINAL_TOKENS[10]),
            ({"held_transport_pass": False}, model.TERMINAL_TOKENS[11]),
            ({"autonomous_transport_pass": True}, model.TERMINAL_TOKENS[12]),
            ({}, model.TERMINAL_TOKENS[13]),
            ({"completion_gate_effect_pass": False}, model.TERMINAL_TOKENS[14]),
        )
        for changes, expected in cases:
            fixture = copy.deepcopy(base)
            fixture.update(changes)
            with self.subTest(expected=expected):
                self.assertEqual(model.classifier(fixture), expected)

    def test_source_and_result_are_seedless_stable_and_bounded(self) -> None:
        source = (ROOT / runner.PACKAGE_RELATIVE / "model.py").read_text(encoding="utf-8")
        tree = ast.parse(source)
        forbidden = {
            "direct_perturbations",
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
        self.assertEqual(self.summary["configuration"]["wall_seconds"], 90)
        self.assertEqual(self.summary["configuration"]["output_limit_bytes"], 512 * 1024)
        self.assertEqual(
            self.summary["terminal_token"],
            model.classifier(self.summary["classification_inputs"]),
        )
        self.assertEqual(self.raw, runner.stable_bytes(self.summary))
        self.assertLessEqual(len(self.raw), runner.RESULT_LIMIT_BYTES)


if __name__ == "__main__":
    unittest.main()
