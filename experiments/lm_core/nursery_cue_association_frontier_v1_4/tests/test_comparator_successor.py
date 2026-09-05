"""Pure arithmetic and routing tests; no scientific execution."""
import copy
from fractions import Fraction
import itertools
import math
import unittest
from unittest.mock import patch

from experiments.lm_core.nursery_cue_association_frontier_v1_2 import model as old
from experiments.lm_core.nursery_cue_association_frontier_v1_3 import model as oracle
from experiments.lm_core.nursery_cue_association_frontier_v1_3.tests.test_oracle_control_successor import _result_fixture
from experiments.lm_core.nursery_cue_association_frontier_v1_4 import model, runner, validate_results as validator


def rows(errors, correct=True):
    return [{"output_requested_error": e, "requested_output_correct": correct} for e in errors]


class ComparatorTests(unittest.TestCase):
    def test_raw_endpoint_scalar_cannot_forge_floor_advantage(self):
        raw = {
            "addresses": [1, 2], "requested": 1,
            "full_distance_by_address": [1e-13, 1.],
            "output_distance_by_address": [1e-13, 1.],
            "full_closest_address": 1, "full_requested_rank": 1,
            "full_unique": True, "full_margin_to_second": 1. - 1e-13,
            "output_closest_address": 1, "output_requested_rank": 1,
            "output_unique": True, "output_margin_to_second": 1. - 1e-13,
            "output_requested_error": 1e-13,
            "requested_output_correct": True, "state_sha256": "a" * 64,
        }
        self.assertEqual(validator._endpoint(raw, prefix=2, requested=1), raw)
        for value in (0., -1e-16, 2e-13, math.nextafter(1e-13, 0.)):
            corrupt = dict(raw, output_requested_error=value)
            with validator.bound_validator():
                with self.assertRaises(model.AssociationError):
                    validator._validator._endpoint(corrupt, prefix=2, requested=1)
        self.assertFalse(model.transport_summary([raw], [raw], [raw], [raw])["entry_passed"])

    def test_exact_rational_reference_and_monotonicity(self):
        values = [0., 1e-17, 1e-16, 7e-16, 1e-15, math.nextafter(1e-15, math.inf), 2e-15, 1e-10, .1, .2, .7, 1.]
        floor = Fraction.from_float(1e-15)
        for l, c in itertools.product(values, repeat=2):
            expected = 1 - max(Fraction(l), floor) / max(Fraction(c), floor)
            actual = model.paired_advantage(l, c)
            self.assertTrue(math.isclose(actual, float(expected), rel_tol=2e-15, abs_tol=2e-16))
            self.assertLessEqual(actual, 1. - l / max(c, 1e-15))
            if l >= c or max(l, c) <= 1e-15:
                self.assertLessEqual(actual, 0)

    def test_ties_cannot_pass_at_any_scale(self):
        for error in (0., 1e-16, 7e-16, 1e-15, .1):
            r = rows([error] * 4)
            actual = model.transport_summary(r, r, r, r)
            self.assertEqual(actual["paired_no_cue_relative_advantage_median"], 0.)
            self.assertEqual(actual["paired_untrained_relative_advantage_median"], 0.)
            self.assertFalse(actual["entry_passed"])
            self.assertFalse(actual["retained_entry_passed"])

    def test_true_gain_and_separate_null_veto(self):
        good, null = rows([.1] * 4), rows([.2] * 4)
        self.assertTrue(model.transport_summary(good, good, null, null)["entry_passed"])
        for a, b in ((good, null), (null, good)):
            self.assertFalse(model.transport_summary(good, good, a, b)["entry_passed"])
        self.assertFalse(model.transport_summary(good, rows([.3] * 4), null, null)["retained_entry_passed"])

    def test_pairwise_median_not_ratio_of_medians(self):
        cue, control = rows([.05, .05, .2, .2]), rows([.1, 1., .4, 1.])
        row = model.transport_summary(cue, cue, control, control)
        self.assertAlmostEqual(row["paired_no_cue_relative_advantage_median"], .65)
        self.assertEqual(row, validator._learned_summary(cue, cue, control, control))

    def test_validator_does_not_call_production_arithmetic(self):
        cue, null = rows([0., 1e-16, .1, .1]), rows([0., 7e-16, .2, .2])
        actual = model.transport_summary(cue, cue, null, null)
        with patch.object(model, "transport_summary", side_effect=AssertionError("production summary")), patch.object(model, "paired_advantage", side_effect=AssertionError("production advantage")):
            self.assertEqual(actual, validator._transport(actual, cue, cue, null, null, "learned"))
            for key in ("entry_passed", "retained_entry_passed", "release_passed"):
                corrupt = dict(actual, **{key: not actual[key]})
                with self.assertRaises(model.AssociationError):
                    validator._transport(corrupt, cue, cue, null, null, "learned")

    def test_missing_required_null_rejected(self):
        cue, null = rows([.1]), rows([.2])
        row = model.transport_summary(cue, cue, null, None)
        for label in ("learned", "dropout", "half"):
            with self.assertRaises(model.AssociationError):
                validator._transport(row, cue, cue, null, None, label)

    def test_invalid_errors_and_census(self):
        good = rows([.1])
        for invalid in (-1., float("nan"), float("inf"), True, "0.1"):
            bad = rows([invalid])
            for args in ((bad, good, good, good), (good, bad, good, good), (good, good, bad, good), (good, good, good, bad)):
                with self.assertRaises(model.AssociationError): model.transport_summary(*args)
                with self.assertRaises(model.AssociationError): validator._learned_summary(*args)
        for args in (([], [], [], []), (good, [], good, good), (good, good, [], good), (good, good, good, [])):
            with self.assertRaises(model.AssociationError): model.transport_summary(*args)

    def test_identity_and_unchanged_science(self):
        for name in ("train_association", "association_drift_batched", "evolve_association_rk4_batched", "completion_gated_observation", "classify_terminal"):
            self.assertIs(getattr(model, name), getattr(old, name))
        self.assertIs(model.oracle_transport_summary, oracle.oracle_transport_summary)
        self.assertTrue(set(model.SCIENTIFIC_SEED_TEXT).isdisjoint(old.SCIENTIFIC_SEED_TEXT))
        self.assertTrue(set(model.SCIENTIFIC_SEED_TEXT).isdisjoint(oracle.SCIENTIFIC_SEED_TEXT))

    def test_runtime_binding_and_exception_restoration(self):
        prior = runner._runtime.model
        with self.assertRaisesRegex(RuntimeError, "restore"):
            with runner.bound_runtime():
                self.assertIs(runner._runtime.model, model)
                raise RuntimeError("restore")
        self.assertIs(runner._runtime.model, prior)
        prior_transport = validator._validator._transport
        with validator.bound_validator(): self.assertIs(validator._validator._transport, validator._transport)
        self.assertIs(validator._validator._transport, prior_transport)

    def test_oracle_readjudication_preserves_learned_outcome_and_propagates(self):
        original = _result_fixture(0.)
        original["summary"]["entry_pass"] = [False] * 4
        original["summary"]["retained_entry_pass"] = [False] * 4
        before = copy.deepcopy(original)
        result = runner.readjudicate_oracle_controls(original)
        self.assertEqual(original, before)
        self.assertEqual(result["summary"]["entry_pass"], [False] * 4)
        self.assertEqual(result["summary"]["terminal_token"], "SUPPORTED_ORACLE_ENTRY_NO_LEARNED_CUE_ENTRY")
        self.assertEqual(result["training"], original["training"])
        original["units"][0]["prefixes"]["5"]["targets"]["1"]["distractors"]["99"]["arms"]["target_specific_oracle"]["release_end"]["output_requested_error"] = .3
        self.assertEqual(runner.readjudicate_oracle_controls(original)["summary"]["terminal_token"], "CUE_ASSOCIATION_ORACLE_NO_RELEASE_RETENTION")


if __name__ == "__main__":
    unittest.main()
