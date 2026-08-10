"""Focused non-scoring tests for RETENTION-WRITE-READ-LOCALIZE-1.

Only the frozen burned qualification seed may reach the input generator here.
The three scoring integers are inspected as constants but never evaluated.
"""

from __future__ import annotations

import unittest
from unittest import mock
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments/lm_core"))

from experiments.lm_core.adapters import retention_write_read_localize as localize


def passing_synthetic() -> dict[str, object]:
    return {
        "trials": 120,
        "direct_successes": 120,
        "functional_successes": 120,
        "functional_nonconverged": 0,
        "oracle_successes": 120,
        "passed": True,
    }


def summary(
    *,
    oracle: tuple[int, int, int] = (80, 20, 20),
    direct: tuple[int, int, int] = (70, 20, 20),
    functional: tuple[int, int, int] = (20, 20, 20),
    functional_nonconverged: tuple[int, int, int] = (120, 120, 120),
) -> dict[str, object]:
    value = {
        "trials": 120,
        "oracle_successes": {
            "K": oracle[0],
            "K0": oracle[1],
            "Kw": oracle[2],
            "cue_only": 20,
        },
        "reader_successes": {
            "K_direct": direct[0],
            "K0_direct": direct[1],
            "Kw_direct": direct[2],
            "K_functional": functional[0],
            "K0_functional": functional[1],
            "Kw_functional": functional[2],
        },
        "reader_nonconverged": {
            "K_direct": 0,
            "K0_direct": 0,
            "Kw_direct": 0,
            "K_functional": functional_nonconverged[0],
            "K0_functional": functional_nonconverged[1],
            "Kw_functional": functional_nonconverged[2],
        },
        "write_signal_pass": False,
        "direct_reader_pass": False,
        "functional_reader_pass": False,
    }
    value["write_signal_pass"] = localize.write_signal_pass(value)
    value["direct_reader_pass"] = localize.reader_pass(value, "direct")
    value["functional_reader_pass"] = localize.reader_pass(value, "functional")
    return value


def cohort(value: dict[str, object]) -> dict[str, dict[str, object]]:
    return {
        str(seed): {"synthetic": passing_synthetic(), "summary": value}
        for seed in localize.SCORING_SEEDS
    }


class InstrumentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.qualification = localize.qualification()

    def test_burned_seed_passes_all_qualification_controls(self) -> None:
        self.assertEqual(self.qualification["root_seed"], localize.QUALIFICATION_SEED)
        self.assertEqual(self.qualification["scoring_seed_execution_count"], 0)
        self.assertTrue(self.qualification["passed"])
        self.assertTrue(all(self.qualification["checks"].values()))
        self.assertEqual(self.qualification["cue_only_successes"], 20)

    def test_scoring_seed_cannot_enter_qualification(self) -> None:
        for seed in localize.SCORING_SEEDS:
            with self.subTest(seed=seed), self.assertRaisesRegex(
                localize.LocalizationError, "burned seed"
            ):
                localize.qualification(seed)

    def test_hybrid_candidates_share_exact_cue_coordinates(self) -> None:
        bank = np.arange(144, dtype=np.float64).reshape(6, 24) / 100.0
        cue = {
            "trial_index": 0,
            "indices": list(range(8)),
            "phases": [float(index) / 10.0 for index in range(8)],
        }
        candidates = localize.hybrid_candidates(bank, cue)
        expected = np.repeat(np.asarray(cue["phases"])[None, :], 6, axis=0)
        self.assertTrue(np.array_equal(candidates[:, :8], expected))

    def test_lawful_request_has_no_truth_or_bank_field(self) -> None:
        cue = {
            "trial_index": 0,
            "indices": list(range(8)),
            "phases": [0.0] * 8,
        }
        request = localize.lawful_reader_request(localize.synthetic_carrier(), cue, "direct")
        self.assertEqual(set(request), {"constants", "decoder", "payload"})
        self.assertEqual(set(request["payload"]), {"coupling", "cue"})
        flattened = localize.canonical_bytes(request)
        for forbidden in (b"bank", b"class", b"unseen", b"candidate", b"score"):
            self.assertNotIn(forbidden, flattened)

    def test_nonfinite_coupling_is_rejected(self) -> None:
        carrier = localize.synthetic_carrier()
        carrier[0, 1] = carrier[1, 0] = np.nan
        cue = {
            "trial_index": 0,
            "indices": list(range(8)),
            "phases": [0.0] * 8,
        }
        with self.assertRaisesRegex(localize.LocalizationError, "finite"):
            localize.lawful_reader_request(carrier, cue, "direct")

    def test_tests_never_dispatch_a_scoring_seed(self) -> None:
        with mock.patch.object(
            localize, "_carriers", side_effect=AssertionError("scoring dispatch")
        ) as carriers:
            for seed in localize.SCORING_SEEDS:
                self.assertIn(seed, localize.SCORING_SEEDS)
        carriers.assert_not_called()


class OutcomeTests(unittest.TestCase):
    def test_structural_failure_has_first_precedence(self) -> None:
        self.assertEqual(
            localize.outcome_token(cohort(summary()), structural_valid=False),
            "RUN_INVALID",
        )

    def test_instrument_failure_precedes_science(self) -> None:
        value = cohort(summary())
        value[str(localize.SCORING_SEEDS[0])]["synthetic"] = {
            **passing_synthetic(),
            "direct_successes": 119,
            "passed": False,
        }
        self.assertEqual(
            localize.outcome_token(value, structural_valid=True),
            "READER_INSTRUMENT_INVALID",
        )

    def test_write_signal_absence_precedes_reader(self) -> None:
        value = summary(oracle=(40, 20, 20), direct=(80, 20, 20))
        self.assertEqual(
            localize.outcome_token(cohort(value), structural_valid=True),
            "WRITE_SIGNAL_ABSENT",
        )

    def test_signal_present_reader_failure(self) -> None:
        value = summary(direct=(40, 20, 20))
        self.assertEqual(
            localize.outcome_token(cohort(value), structural_valid=True),
            "SIGNAL_PRESENT_READER_FAIL",
        )

    def test_write_read_pass_requires_matched_content_specific_reader(self) -> None:
        value = summary(direct=(70, 20, 20))
        self.assertEqual(
            localize.outcome_token(cohort(value), structural_valid=True),
            "WRITE_READ_PASS",
        )
        baseline_leak = summary(direct=(70, 70, 20))
        self.assertEqual(
            localize.outcome_token(cohort(baseline_leak), structural_valid=True),
            "SIGNAL_PRESENT_READER_FAIL",
        )
        wrong_content_leak = summary(direct=(70, 20, 70))
        self.assertEqual(
            localize.outcome_token(cohort(wrong_content_leak), structural_valid=True),
            "SIGNAL_PRESENT_READER_FAIL",
        )

    def test_functional_reader_requires_convergence_in_all_matched_arms(self) -> None:
        valid = summary(
            direct=(20, 20, 20),
            functional=(70, 20, 20),
            functional_nonconverged=(0, 0, 0),
        )
        self.assertEqual(
            localize.outcome_token(cohort(valid), structural_valid=True),
            "WRITE_READ_PASS",
        )
        invalid = summary(
            direct=(20, 20, 20),
            functional=(70, 20, 20),
            functional_nonconverged=(0, 7, 0),
        )
        self.assertEqual(
            localize.outcome_token(cohort(invalid), structural_valid=True),
            "SIGNAL_PRESENT_READER_FAIL",
        )


if __name__ == "__main__":
    unittest.main()
