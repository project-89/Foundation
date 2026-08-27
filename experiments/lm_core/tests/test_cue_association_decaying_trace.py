"""Focused hostile tests for the single-half-life decaying-trace assay."""

from __future__ import annotations

import copy
import inspect
import json
import math
from pathlib import Path
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_decaying_trace_v1 import (
    model,
    runner,
)


class CueAssociationDecayingTraceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = (ROOT / runner.RESULT_RELATIVE).read_bytes()
        cls.summary = json.loads(cls.raw)
        cls.binding, cls.fixtures = runner.load_predecessor()

    def test_48e_and_f45_bindings_and_claim_ceiling_are_exact(self) -> None:
        self.assertEqual(self.summary["predecessor_binding"], self.binding)
        self.assertEqual(
            self.binding["output_latch"]["result_sha256"],
            runner.OUTPUT_LATCH_RESULT_SHA256,
        )
        self.assertEqual(
            self.binding["output_latch"]["terminal_token"],
            "OUTPUT_TEACHER_LATCH_REPAIR_SUPPORTED",
        )
        self.assertEqual(
            self.binding["completion_gate"]["result_sha256"],
            runner.COMPLETION_RESULT_SHA256,
        )
        self.assertTrue(self.binding["inherited_carrier_bls_controls_pass"])
        self.assertFalse(self.summary["scientific_credit"])
        ceiling = self.summary["claim_ceiling"]
        self.assertIn("no scientific result", ceiling)
        self.assertIn("biology", ceiling)
        self.assertIn("biological plausibility", ceiling)

    def test_frozen_teacher_s20_and_l20_fixtures_replay_exactly(self) -> None:
        for prefix in model.PREFIXES:
            with self.subTest(prefix=prefix):
                training = self.summary["training"][str(prefix)]
                rows = training["presentations"]
                fixture = self.fixtures[prefix]
                self.assertTrue(training["teacher_replay_matches"])
                self.assertTrue(training["source_held_no_latch_matches"])
                self.assertTrue(training["ideal_latch_ceiling_matches"])
                self.assertEqual(
                    tuple(row["transient_endpoint_sha256"] for row in rows),
                    tuple(fixture["transient_endpoint_digests"]),
                )
                self.assertEqual(
                    tuple(row["branches"]["S20"]["state_sha256"] for row in rows),
                    tuple(fixture["s20_completion_digests"]),
                )
                self.assertEqual(
                    tuple(row["branches"]["L20"]["state_sha256"] for row in rows),
                    tuple(fixture["l20_completion_digests"]),
                )
                self.assertEqual(
                    training["arm_association_sha256"]["S20"],
                    fixture["s20_cnlms_digest"],
                )
                self.assertEqual(
                    training["arm_association_sha256"]["L20"],
                    fixture["l20_cnlms_digest"],
                )

    def test_trace_is_one_exact_exponential_without_renormalization(self) -> None:
        self.assertEqual(model.TRACE_HALF_LIFE, 20.0)
        self.assertEqual(model.TRACE_TAU, 20.0 / math.log(2.0))
        self.assertEqual(model.TRACE_RHO, 2.0 ** (-model.cue.DT / 20.0))
        source = inspect.getsource(model.trace_step)
        self.assertIn("return TRACE_RHO * value", source)
        self.assertNotIn("np.abs", source)
        self.assertNotIn("np.angle", source)
        trace = model.capture_local_teacher_trace(model.cue.harmonic_state(4))
        checkpoints = {0: trace.copy()}
        for step in range(1, int(20.0 / model.cue.DT) + 1):
            trace = model.trace_step(trace)
            if step in (1000, 2000, 4000):
                checkpoints[step] = trace.copy()
        for step, expected in zip(
            (0, 1000, 2000, 4000),
            model.TRACE_EXPECTED_AMPLITUDES,
            strict=True,
        ):
            np.testing.assert_allclose(
                np.abs(checkpoints[step]),
                np.full(model.cue.N_OUTPUT, expected),
                rtol=0.0,
                atol=model.ALGEBRA_TOLERANCE,
            )
            np.testing.assert_allclose(
                np.angle(checkpoints[step] * np.conj(checkpoints[0])),
                np.zeros(model.cue.N_OUTPUT),
                rtol=0.0,
                atol=model.ALGEBRA_TOLERANCE,
            )
        self.assertAlmostEqual(
            model.TRACE_INTEGRATED_EXPOSURE,
            10.0 / math.log(2.0),
            places=14,
        )

    def test_completion_api_is_local_and_cnlms_is_literal(self) -> None:
        self.assertEqual(
            tuple(inspect.signature(model.decaying_trace_completion).parameters),
            ("transient", "carrier", "source_cue", "captured_trace", "deadline"),
        )
        completion_source = inspect.getsource(model.decaying_trace_completion)
        self.assertNotIn("harmonic_state", completion_source)
        self.assertNotIn("target:", completion_source)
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

    def test_thresholds_are_inclusive_without_tolerance_widening(self) -> None:
        effect = model.COMPARATOR_ADVANTAGE_MIN
        below_effect = np.nextafter(effect, -np.inf)
        self.assertTrue(model.effect_gate(effect, effect))
        self.assertFalse(model.effect_gate(below_effect, effect))
        self.assertFalse(model.effect_gate(effect, below_effect))
        drop = model.FIDELITY_DROP_MAX
        self.assertTrue(model.release_drop_gate(drop))
        self.assertFalse(model.release_drop_gate(np.nextafter(drop, np.inf)))
        gain = model.MAP_GAIN_MIN
        bound = model.ENDPOINT_ERROR_MAX
        self.assertTrue(
            model.map_target_gate(
                signed_gain=gain, error=bound, crosstalk=bound
            )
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
        self.assertTrue(model.association_norm_gate(14.0, 14.0))
        self.assertFalse(
            model.association_norm_gate(np.nextafter(14.0, np.inf), 14.0)
        )

    def test_exact_census_full_hd_starts_and_no_trace_at_recall(self) -> None:
        configuration = self.summary["configuration"]
        self.assertEqual(configuration["completion_endpoint_receipt_count"], 72)
        self.assertEqual(configuration["dynamic_cell_count"], 80)
        self.assertEqual(configuration["dynamic_endpoint_receipt_count"], 160)
        self.assertEqual(configuration["total_endpoint_receipt_count"], 256)
        cells = self.summary["dynamics_cells"]
        self.assertEqual(sum(row["condition"] == "correct" for row in cells), 56)
        self.assertEqual(sum(row["condition"] == "no_cue" for row in cells), 24)
        for field in model.FIELD_NAMES:
            self.assertEqual(sum(row["field"] == field for row in cells), 20)
        for row in cells:
            expected = model.cue.harmonic_state(int(row["distractor"]))
            self.assertEqual(row["initial_sha256"], model.cue.digest_float64(expected))
            self.assertFalse(row["trace_active"])
            self.assertFalse(row["teacher_active"])

    def test_classifier_precedence_cuts_the_causal_chain(self) -> None:
        base = {
            "bls_ceiling_pass": True,
            "candidate_full_repair_pass": True,
            "candidate_map_pass": True,
            "candidate_passage_pass": True,
            "candidate_transport_pass": True,
            "carrier_hd_retention_pass": True,
            "cnlms_update_pass": True,
            "l20_ceiling_matches": True,
            "p2_nonregression_pass": True,
            "p4_source_control_pass": True,
            "probe_valid": True,
            "s20_control_matches": True,
            "teacher_endpoint_replay_matches": True,
            "trace_decay_contract_pass": True,
            "trace_write_contract_pass": True,
        }
        ordered_failures = (
            ("probe_valid", model.TERMINAL_TOKENS[0]),
            ("teacher_endpoint_replay_matches", model.TERMINAL_TOKENS[1]),
            ("s20_control_matches", model.TERMINAL_TOKENS[2]),
            ("l20_ceiling_matches", model.TERMINAL_TOKENS[3]),
            ("carrier_hd_retention_pass", model.TERMINAL_TOKENS[4]),
            ("bls_ceiling_pass", model.TERMINAL_TOKENS[5]),
            ("trace_write_contract_pass", model.TERMINAL_TOKENS[6]),
            ("trace_decay_contract_pass", model.TERMINAL_TOKENS[7]),
            ("cnlms_update_pass", model.TERMINAL_TOKENS[8]),
            ("p2_nonregression_pass", model.TERMINAL_TOKENS[9]),
            ("p4_source_control_pass", model.TERMINAL_TOKENS[10]),
            ("candidate_passage_pass", model.TERMINAL_TOKENS[11]),
            ("candidate_map_pass", model.TERMINAL_TOKENS[12]),
            ("candidate_transport_pass", model.TERMINAL_TOKENS[13]),
        )
        for key, expected in ordered_failures:
            fixture = copy.deepcopy(base)
            fixture[key] = False
            with self.subTest(key=key):
                self.assertEqual(model.classifier(fixture), expected)
        self.assertEqual(model.classifier(base), model.TERMINAL_TOKENS[14])
        unlocalized = copy.deepcopy(base)
        unlocalized["candidate_full_repair_pass"] = False
        self.assertEqual(model.classifier(unlocalized), model.TERMINAL_TOKENS[15])
        self.assertEqual(
            self.summary["terminal_token"],
            model.classifier(self.summary["classification_inputs"]),
        )


if __name__ == "__main__":
    unittest.main()
