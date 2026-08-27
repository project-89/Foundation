"""Focused synthetic tests for the deterministic P2 field-alignment probe."""

from __future__ import annotations

import copy
from pathlib import Path
import sys
import time
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_frontier_v1 import model as cue
from experiments.lm_core.nursery_cue_p2_field_alignment_v1_diagnostic import run


class P2FieldAlignmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.summary = run.build_summary(
            deadline=time.monotonic() + run.INTERNAL_WALL_SECONDS
        )

    def test_activated_model_and_frozen_fixture_identities(self) -> None:
        self.assertEqual(cue.EXPERIMENT_ID, "NURSERY_CUE_ASSOCIATION_FRONTIER_V1")
        self.assertEqual(run.PULSE_DURATION, cue.CUE_DURATION)
        self.assertEqual(run.RELEASE_DURATION, cue.RELEASE_DURATION)
        self.assertEqual(
            self.summary["learned_association"]["association_sha256"],
            run.EXPECTED_LEARNED_ASSOCIATION_SHA256,
        )
        self.assertEqual(
            [row["endpoint_sha256"] for row in self.summary["training_presentations"]],
            list(run.EXPECTED_TRAINING_ENDPOINT_SHA256),
        )
        by_target = {
            row["target"]: row
            for row in self.summary["transport_cells"]
            if row["arm"] == "zero_a"
        }
        for target, fixture in run.EXPECTED_SYNTHETIC_FIXTURES.items():
            self.assertEqual(by_target[target]["initial_sha256"], fixture["initial_sha256"])
            self.assertEqual(
                by_target[target]["perturbation_sha256"],
                fixture["perturbation_sha256"],
            )

    def test_shared_least_squares_field_spans_both_targets(self) -> None:
        algebra = self.summary["field_algebra"]
        self.assertTrue(algebra["rank_one_passed"])
        self.assertTrue(algebra["shared_ls_passed"])
        self.assertLessEqual(
            max(algebra["shared_ls_max_abs_error_by_target"].values()),
            run.FIELD_ALGEBRA_TOLERANCE,
        )
        self.assertEqual(
            tuple(self.summary["configuration"]["arms"]), run.ARMS
        )

    def test_teacher_labels_are_dirty_but_every_endpoint_is_in_its_basin(self) -> None:
        rows = self.summary["training_presentations"]
        self.assertEqual(len(rows), 8)
        self.assertTrue(all(not row["label_clean"] for row in rows))
        self.assertTrue(all(row["autonomous_release"]["passed"] for row in rows))
        self.assertGreater(min(row["epsilon_label"] for row in rows), 0.5)
        self.assertTrue(
            all(
                row["epsilon_label"]
                < row["observation_matrix_to_ideal_rms_error"]
                for row in rows
            )
        )

    def test_learned_sign_is_positive_but_pulse_hurts_zero_control(self) -> None:
        inputs = self.summary["classification_inputs"]
        self.assertTrue(all(value > 0.0 for value in inputs["learned_signed_gains"]))
        self.assertTrue(inputs["learned_hurts_zero_a"])
        self.assertTrue(inputs["learned_path_failed"])
        self.assertTrue(inputs["zero_a_baseline_passed"])
        self.assertTrue(inputs["ideal_paths_passed"])
        self.assertEqual(
            self.summary["terminal_token"], "P2_CLAMP_CONTAMINATED_LABELS"
        )

    def test_classifier_first_true_order_and_mechanism_vocabulary(self) -> None:
        base = {
            "all_labels_clean": True,
            "any_label_dirty": False,
            "crosstalk_exceeds_threshold": False,
            "ideal_paths_passed": True,
            "learned_hurts_zero_a": False,
            "learned_path_failed": False,
            "learned_signed_gains": [0.4, 0.4],
            "probe_valid": True,
            "shared_ls_field_span_passed": True,
            "target_rank_one_path_passed": True,
            "teacher_releases_all_passed": True,
            "zero_a_baseline_passed": True,
        }
        cases = (
            ({"probe_valid": False}, "INVALID_PROBE"),
            ({"zero_a_baseline_passed": False}, "P2_ZERO_A_BASELINE_FAILED"),
            ({"target_rank_one_path_passed": False}, "P2_TARGET_RANK_ONE_PATH_FAILED"),
            ({"shared_ls_field_span_passed": False}, "P2_SHARED_LS_FIELD_SPAN_FAILED"),
            ({"teacher_releases_all_passed": False}, "P2_TEACHER_ENDPOINT_OUTSIDE_TARGET_BASIN"),
            ({"learned_signed_gains": [-0.2, -0.1]}, "P2_LEARNED_FIELD_WRONG_SIGN"),
            ({"learned_signed_gains": [-0.2, 0.1]}, "P2_LEARNED_FIELD_MIXED_SIGN"),
            (
                {
                    "all_labels_clean": False,
                    "any_label_dirty": True,
                    "learned_path_failed": True,
                },
                "P2_CLAMP_CONTAMINATED_LABELS",
            ),
            (
                {
                    "crosstalk_exceeds_threshold": True,
                    "learned_path_failed": True,
                },
                "P2_LEARNED_FIELD_CROSSTALK_CANCELLATION",
            ),
            ({"learned_path_failed": True}, "P2_LEARNED_FIELD_TOO_WEAK"),
            ({}, "P2_LEARNED_TRANSPORT_PRESENT"),
        )
        for changes, expected in cases:
            fixture = copy.deepcopy(base)
            fixture.update(changes)
            with self.subTest(expected=expected):
                self.assertEqual(run.classifier(fixture), expected)

    def test_build_never_requests_scientific_seed_conversion(self) -> None:
        with mock.patch.object(
            cue,
            "scientific_seed_values",
            side_effect=AssertionError("scientific seed conversion forbidden"),
        ):
            replay = run.build_summary(
                deadline=time.monotonic() + run.INTERNAL_WALL_SECONDS
            )
        self.assertEqual(run.stable_bytes(replay), run.stable_bytes(self.summary))
        self.assertFalse(replay["configuration"]["scientific_seed_instantiation"])


if __name__ == "__main__":
    unittest.main()
