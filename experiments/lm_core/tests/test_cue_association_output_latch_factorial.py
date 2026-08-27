"""Focused hostile tests for the seedless output-latch factorial."""

from __future__ import annotations

import ast
import copy
import inspect
import json
from pathlib import Path
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_output_latch_factorial_v1 import (
    model,
    runner,
)


class CueAssociationOutputLatchFactorialTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = (ROOT / runner.RESULT_RELATIVE).read_bytes()
        cls.summary = json.loads(cls.raw)
        cls.binding, cls.fixtures = runner.load_predecessor()

    def test_f45_binding_and_credit_ceiling_are_exact(self) -> None:
        self.assertEqual(self.summary["predecessor_binding"], self.binding)
        self.assertEqual(
            self.binding["result_sha256"], runner.PREDECESSOR_RESULT_SHA256
        )
        self.assertEqual(
            self.binding["terminal_token"],
            "SOURCE_HELD_COMPLETION_OUTPUT_LATCH_FAILED",
        )
        self.assertFalse(self.summary["scientific_credit"])
        self.assertIn("engineered ideal", self.summary["claim_ceiling"])
        self.assertIn("not evidence of biological plausibility", self.summary["claim_ceiling"])

    def test_every_fixture_is_derived_from_bound_f45_and_replays(self) -> None:
        source = (ROOT / runner.PACKAGE_RELATIVE / "model.py").read_text(
            encoding="utf-8"
        )
        self.assertNotIn("EXPECTED_A20", source)
        self.assertNotIn("EXPECTED_S20", source)
        for prefix in model.PREFIXES:
            with self.subTest(prefix=prefix):
                training = self.summary["training"][str(prefix)]
                rows = training["presentations"]
                fixture = self.fixtures[prefix]
                self.assertTrue(training["teacher_replay_matches"])
                self.assertTrue(training["predecessor_replay_matches"])
                self.assertEqual(
                    tuple(row["transient_endpoint_sha256"] for row in rows),
                    tuple(fixture["transient_endpoint_digests"]),
                )
                self.assertEqual(
                    tuple(row["branches"]["A20"]["state_sha256"] for row in rows),
                    tuple(fixture["a20_completion_digests"]),
                )
                self.assertEqual(
                    tuple(row["branches"]["S20"]["state_sha256"] for row in rows),
                    tuple(fixture["s20_completion_digests"]),
                )
                self.assertEqual(
                    training["arm_association_sha256"]["A20"],
                    fixture["a20_cnlms_digest"],
                )
                self.assertEqual(
                    training["arm_association_sha256"]["S20"],
                    fixture["s20_cnlms_digest"],
                )

    def test_factorial_locality_midpoint_and_trace_are_literal(self) -> None:
        signature = inspect.signature(model.factorial_completions)
        self.assertEqual(
            tuple(signature.parameters),
            (
                "transient",
                "carrier",
                "source_cue",
                "baseline_association",
                "teacher_trace",
                "deadline",
            ),
        )
        function_source = inspect.getsource(model.factorial_completions)
        self.assertNotIn("harmonic_state", function_source)
        self.assertIn("source.shape == (cue.N_SOURCE,)", function_source)
        for prefix in model.PREFIXES:
            for row in self.summary["training"][str(prefix)]["presentations"]:
                target = int(row["target"])
                trace = model.local_teacher_trace(model.cue.harmonic_state(target))
                self.assertEqual(trace.shape, (7,))
                np.testing.assert_allclose(
                    np.abs(trace),
                    np.ones(7),
                    atol=model.ALGEBRA_TOLERANCE,
                    rtol=0.0,
                )
                self.assertEqual(row["teacher_trace_sha256"], model.trace_digest(trace))
                self.assertEqual(
                    row["branches"]["D40"]["midpoint_state_sha256"],
                    row["branches"]["S20"]["state_sha256"],
                )

    def test_literal_cnlms_expression_is_array_exact(self) -> None:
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
        source_text = inspect.getsource(model.update_cnlms)
        self.assertIn("cue.N_SOURCE\n        * np.outer", source_text)
        self.assertIn("/ denominator", source_text)

    def test_exact_and_nextafter_threshold_boundaries(self) -> None:
        algebra = model.ALGEBRA_TOLERANCE
        self.assertTrue(algebra <= model.ALGEBRA_TOLERANCE)
        self.assertTrue(
            np.nextafter(algebra, -np.inf) <= model.ALGEBRA_TOLERANCE
        )
        self.assertFalse(
            np.nextafter(algebra, np.inf) <= model.ALGEBRA_TOLERANCE
        )

        effect = model.COMPARATOR_ADVANTAGE_MIN
        below_effect = np.nextafter(effect, -np.inf)
        above_effect = np.nextafter(effect, np.inf)
        self.assertTrue(model.effect_gate(effect, effect))
        self.assertTrue(model.effect_gate(above_effect, above_effect))
        self.assertFalse(model.effect_gate(below_effect, effect))
        self.assertFalse(model.effect_gate(effect, below_effect))

        drop = model.FIDELITY_DROP_MAX
        self.assertTrue(model.release_drop_gate(drop))
        self.assertTrue(model.release_drop_gate(np.nextafter(drop, -np.inf)))
        self.assertFalse(model.release_drop_gate(np.nextafter(drop, np.inf)))

        gain = model.MAP_GAIN_MIN
        bound = model.ENDPOINT_ERROR_MAX
        self.assertTrue(
            model.map_target_gate(signed_gain=gain, error=bound, crosstalk=bound)
        )
        self.assertFalse(
            model.map_target_gate(
                signed_gain=np.nextafter(gain, -np.inf),
                error=bound,
                crosstalk=bound,
            )
        )
        self.assertFalse(
            model.map_target_gate(
                signed_gain=gain,
                error=np.nextafter(bound, np.inf),
                crosstalk=bound,
            )
        )
        self.assertFalse(
            model.map_target_gate(
                signed_gain=gain,
                error=bound,
                crosstalk=np.nextafter(bound, np.inf),
            )
        )
        self.assertTrue(
            model.map_target_gate(
                signed_gain=np.nextafter(gain, np.inf),
                error=np.nextafter(bound, -np.inf),
                crosstalk=np.nextafter(bound, -np.inf),
            )
        )

        norm_limit = 14.0
        self.assertTrue(model.association_norm_gate(norm_limit, norm_limit))
        self.assertTrue(
            model.association_norm_gate(
                np.nextafter(norm_limit, -np.inf), norm_limit
            )
        )
        self.assertFalse(
            model.association_norm_gate(
                np.nextafter(norm_limit, np.inf), norm_limit
            )
        )

    def test_duration_and_factorial_classifier_precedence_is_causal(self) -> None:
        base = {
            "cnlms_update_pass": True,
            "combined_repair_pass": False,
            "coupling_repair_pass": False,
            "d40_full_repair": False,
            "d40_midpoint_matches": True,
            "inherited_controls_pass": True,
            "latch_dynamic_pass": False,
            "latch_map_pass": False,
            "latch_passage_pass": False,
            "latch_repair_pass": False,
            "local_latch_contract_pass": True,
            "p2_nonregression_pass": True,
            "predecessor_replay_matches": True,
            "probe_valid": True,
            "teacher_endpoint_replay_matches": True,
        }
        cases = (
            ({"d40_full_repair": True}, model.TERMINAL_TOKENS[8]),
            (
                {"d40_full_repair": True, "coupling_repair_pass": True},
                model.TERMINAL_TOKENS[9],
            ),
            (
                {"d40_full_repair": True, "latch_repair_pass": True},
                model.TERMINAL_TOKENS[9],
            ),
            (
                {"d40_full_repair": True, "combined_repair_pass": True},
                model.TERMINAL_TOKENS[9],
            ),
            (
                {"coupling_repair_pass": True, "latch_repair_pass": True},
                model.TERMINAL_TOKENS[10],
            ),
            ({"coupling_repair_pass": True}, model.TERMINAL_TOKENS[11]),
            ({"latch_repair_pass": True}, model.TERMINAL_TOKENS[12]),
            ({"combined_repair_pass": True}, model.TERMINAL_TOKENS[13]),
            ({"latch_passage_pass": True}, model.TERMINAL_TOKENS[14]),
            (
                {"latch_passage_pass": True, "latch_map_pass": True},
                model.TERMINAL_TOKENS[15],
            ),
            ({}, model.TERMINAL_TOKENS[16]),
        )
        for changes, expected in cases:
            fixture = copy.deepcopy(base)
            fixture.update(changes)
            with self.subTest(changes=changes):
                self.assertEqual(model.classifier(fixture), expected)

    def test_latch_evidence_cannot_splice_across_arms(self) -> None:
        l20 = model.latch_chain_stage(
            passage=True, command_map=False, transport=False
        )
        cl20 = model.latch_chain_stage(
            passage=False, command_map=True, transport=True
        )
        self.assertEqual(
            model.aggregate_latch_chains({"L20": l20, "CL20": cl20}),
            (True, False, False),
        )
        for row in self.summary["latch_branch_chain"].values():
            self.assertFalse(row["map"] and not row["passage"])
            self.assertFalse(row["transport"] and not row["map"])

    def test_dynamic_census_h_d_starts_and_no_latch_at_recall(self) -> None:
        cells = self.summary["dynamics_cells"]
        self.assertEqual(len(cells), 80)
        self.assertEqual(
            {field: sum(row["field"] == field for row in cells) for field in model.FIELD_NAMES},
            {field: 20 for field in model.FIELD_NAMES},
        )
        self.assertEqual(sum(row["condition"] == "correct" for row in cells), 56)
        self.assertEqual(sum(row["condition"] == "no_cue" for row in cells), 24)
        for row in cells:
            expected = model.cue.digest_float64(
                model.cue.harmonic_state(int(row["distractor"]))
            )
            self.assertEqual(row["initial_sha256"], expected)
        self.assertTrue(self.summary["configuration"]["no_latch_at_recall"])
        self.assertEqual(
            self.summary["configuration"]["total_endpoint_receipt_count"], 328
        )

    def test_source_and_result_are_seedless_stable_and_bounded(self) -> None:
        source = (ROOT / runner.PACKAGE_RELATIVE / "model.py").read_text(
            encoding="utf-8"
        )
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
        self.assertEqual(self.summary["configuration"]["wall_seconds"], 120)
        self.assertEqual(self.summary["configuration"]["output_limit_bytes"], 512 * 1024)
        self.assertEqual(
            self.summary["terminal_token"],
            model.classifier(self.summary["classification_inputs"]),
        )
        self.assertEqual(self.raw, runner.stable_bytes(self.summary))
        self.assertLessEqual(len(self.raw), runner.RESULT_LIMIT_BYTES)


if __name__ == "__main__":
    unittest.main()
