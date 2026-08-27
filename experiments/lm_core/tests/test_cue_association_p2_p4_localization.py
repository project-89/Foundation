"""Focused hostile tests for the seedless P2/P4 causal-localization result."""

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

from experiments.lm_core.nursery_cue_association_p2_p4_localization_v1 import (
    model,
    runner,
)


class CueAssociationP2P4LocalizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = (ROOT / runner.RESULT_RELATIVE).read_bytes()
        cls.summary = json.loads(cls.raw)

    def test_predecessor_result_review_and_claim_ceiling_are_bound(self) -> None:
        self.assertEqual(
            self.summary["predecessor_binding"],
            {
                "result_review_object_sha256": runner.RESULT_REVIEW_OBJECT_SHA256,
                "result_sha256": runner.PREDECESSOR_RESULT_SHA256,
            },
        )
        self.assertFalse(self.summary["scientific_credit"])
        self.assertIn("No scientific", self.summary["claim_ceiling"])
        self.assertEqual(self.summary["predecessor_margins"], runner.PREDECESSOR_MARGINS)

    def test_activated_crm_replay_and_nlms_interpolation_are_exact(self) -> None:
        for prefix in model.PREFIXES:
            with self.subTest(prefix=prefix):
                training = self.summary["training"][str(prefix)]
                self.assertTrue(training["replay_matches"])
                self.assertEqual(
                    training["crm_association_sha256"],
                    model.EXPECTED_CRM_DIGESTS[prefix],
                )
                self.assertEqual(
                    tuple(row["transient_endpoint_sha256"] for row in training["presentations"]),
                    model.EXPECTED_TRANSIENT_DIGESTS[prefix],
                )
                self.assertTrue(
                    all(
                        row["nlms_interpolation_residual"] <= model.ALGEBRA_TOLERANCE
                        for row in training["presentations"]
                    )
                )

    def test_literal_nlms_and_prefix_scaled_crm_algebra(self) -> None:
        state = model.cue.wrap(
            model.cue.harmonic_state(1)
            + np.linspace(-0.12, 0.13, model.cue.N, dtype=np.float64)
        )
        association = np.full(
            (model.cue.N_OUTPUT, model.cue.N_SOURCE),
            0.03 + 0.02j,
            dtype=np.complex128,
        )
        updated, residual = model.update_nlms(association, state)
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
            crm = self.summary["field_maps"][str(prefix)]["CRM"]["targets"]
            scaled = self.summary["field_maps"][str(prefix)]["CRM_XP"]["targets"]
            for crm_row, scaled_row in zip(crm, scaled, strict=True):
                self.assertLessEqual(
                    abs(
                        prefix * crm_row["signed_target_gain"]
                        - scaled_row["signed_target_gain"]
                    ),
                    model.ALGEBRA_TOLERANCE,
                )

    def test_all_conditions_share_one_neutral_initial_per_pair(self) -> None:
        cells = self.summary["dynamics_cells"]
        self.assertEqual(len(cells), model.EXPECTED_CELL_COUNT)
        self.assertEqual(2 * len(cells), model.EXPECTED_ENDPOINT_RECEIPT_COUNT)
        groups: dict[tuple[int, int, int], list[dict[str, object]]] = {}
        for row in cells:
            key = (row["prefix"], row["requested_target"], row["distractor"])
            groups.setdefault(key, []).append(row)
        self.assertEqual(len(groups), 14)
        for key, rows in groups.items():
            with self.subTest(pair=key):
                self.assertEqual(len(rows), 15)
                self.assertEqual({row["field"] for row in rows}, set(model.FIELD_NAMES))
                self.assertEqual({row["condition"] for row in rows}, set(model.CONDITIONS))
                self.assertEqual(len({row["initial_sha256"] for row in rows}), 1)

    def test_target_conditioned_representative_gram_is_not_raw_sample_rank(self) -> None:
        for prefix in model.PREFIXES:
            metrics = self.summary["training"][str(prefix)]["metrics"]
            self.assertEqual(len(metrics["gram_abs"]), prefix)
            self.assertTrue(all(len(row) == prefix for row in metrics["gram_abs"]))
            self.assertEqual(len(metrics["singular_values"]), prefix)
            self.assertLessEqual(metrics["gram_rank"], prefix)

    def test_classifier_first_true_precedence(self) -> None:
        base = {
            "bls_control_pass": True,
            "carrier_control_pass": True,
            "completion_labels_pass": True,
            "crm_dilution_localized": False,
            "crm_pass": False,
            "crm_xp_pass": False,
            "cue_geometry_pass": True,
            "nlms_pass": False,
            "nlms_update_pass": True,
            "positive_only_nlms_neutral_leakage": False,
            "probe_valid": True,
            "scaled_crm_dilution_signature_pass": True,
        }
        cases = (
            ({"probe_valid": False}, model.TERMINAL_TOKENS[0]),
            ({"carrier_control_pass": False}, model.TERMINAL_TOKENS[1]),
            ({"bls_control_pass": False}, model.TERMINAL_TOKENS[2]),
            ({"completion_labels_pass": False}, model.TERMINAL_TOKENS[3]),
            ({"cue_geometry_pass": False}, model.TERMINAL_TOKENS[4]),
            ({"nlms_update_pass": False}, model.TERMINAL_TOKENS[5]),
            ({"positive_only_nlms_neutral_leakage": True}, model.TERMINAL_TOKENS[6]),
            ({"crm_dilution_localized": True, "crm_xp_pass": True, "nlms_pass": True}, model.TERMINAL_TOKENS[7]),
            ({"crm_pass": True}, model.TERMINAL_TOKENS[8]),
            ({"nlms_pass": True}, model.TERMINAL_TOKENS[9]),
            ({}, model.TERMINAL_TOKENS[10]),
        )
        for changes, expected in cases:
            fixture = copy.deepcopy(base)
            fixture.update(changes)
            with self.subTest(expected=expected):
                self.assertEqual(model.classifier(fixture), expected)

    def test_source_and_result_are_seedless_and_terminal_recomputes(self) -> None:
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
        self.assertTrue(self.summary["configuration"]["zero_perturbation"])
        self.assertEqual(
            self.summary["terminal_token"],
            model.classifier(self.summary["classification_inputs"]),
        )
        self.assertEqual(self.raw, runner.stable_bytes(self.summary))


if __name__ == "__main__":
    unittest.main()
