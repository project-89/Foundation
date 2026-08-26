"""Focused and hostile synthetic-only tests for the cue-association donor."""

from __future__ import annotations

import copy
import json
from pathlib import Path
import tempfile
import time
import unittest

import numpy as np

from experiments.lm_core.nursery_cue_association_frontier_v1 import model, runner
from experiments.lm_core.nursery_cue_association_frontier_v1 import validate_results


class CueAssociationMechanicsTests(unittest.TestCase):
    def test_v2_carrier_is_imported_directly(self) -> None:
        self.assertIs(model.Carrier, model.v2.Carrier)
        self.assertIs(model.MemoryBank, model.v2.MemoryBank)
        self.assertIs(model.evolve_rk4, model.v2.evolve_rk4)
        self.assertEqual(model.graph_census(), model.v2.graph_census())
        self.assertEqual(
            model.EXPECTED_STRUCTURAL_CENSUS_SHA256,
            model.v2.EXPECTED_STRUCTURAL_CENSUS_SHA256,
        )

    def test_seed_custody_and_pairing_are_fail_closed(self) -> None:
        with self.assertRaises(model.AssociationError):
            model.scientific_seed_values(executor_custody=False)
        self.assertEqual(len(model.SCIENTIFIC_SEED_TEXT), 4)
        self.assertTrue(all(type(value) is str and value.isdigit() for value in model.SCIENTIFIC_SEED_TEXT))
        left = model.pair_perturbation(model.SYNTHETIC_SEED, 1, 2)
        right = model.pair_perturbation(model.SYNTHETIC_SEED, 1, 2)
        self.assertEqual(model.digest_float64(left), model.digest_float64(right))
        self.assertAlmostEqual(float(np.sqrt(np.mean(left**2))), 0.10, places=13)
        for forbidden in ("arm", "prefix", "outcome", "terminal", "passed", "failed"):
            with self.assertRaises(model.AssociationError):
                model.stable_seed(model.SYNTHETIC_SEED, forbidden)

    def test_association_path_changes_only_output_coordinates(self) -> None:
        state = np.linspace(-1.2, 1.1, model.N, dtype=np.float64)[None, :]
        carrier = model.shared_carrier(2)
        row, active, additive = model.padded_carrier(carrier)
        carrier_rows = row[None, ...]
        carrier_active = active[None, ...]
        carrier_additive = np.asarray([additive], dtype=bool)
        base = model.v2.batched_carrier_drift(
            state, carrier_rows, carrier_active, carrier_additive
        )
        changed = model.association_drift_batched(
            state,
            carrier_rows,
            carrier_active,
            carrier_additive,
            np.full((1, model.N_OUTPUT, model.N_SOURCE), 1.0j, dtype=np.complex128),
            cue_targets=state.copy(),
            cue_strengths=np.zeros(1),
            source_masks=np.ones((1, model.N_SOURCE)),
            association_strengths=np.asarray([model.ASSOCIATION_DRIVE_STRENGTH]),
        )
        np.testing.assert_array_equal(
            changed[:, : model.N_SOURCE], base[:, : model.N_SOURCE]
        )
        self.assertGreater(
            float(np.max(np.abs(changed[:, model.N_SOURCE :] - base[:, model.N_SOURCE :]))),
            1e-6,
        )

    def test_frozen_training_is_deterministic_and_preserves_carrier(self) -> None:
        carrier_before = model.shared_carrier(3).bank.digest()
        first, first_receipt = model.train_association(3)
        second, second_receipt = model.train_association(3)
        self.assertEqual(model.association_digest(first), model.association_digest(second))
        self.assertEqual(first_receipt, second_receipt)
        self.assertEqual(carrier_before, model.shared_carrier(3).bank.digest())
        self.assertTrue(first_receipt["carrier_bytes_preserved"])
        self.assertEqual(first_receipt["target_clamp_schedule"], [8.0, 4.0, 2.0, 1.0])
        self.assertEqual(first_receipt["presentation_count"], 12)

    def test_endpoint_receipt_contains_every_prefix_center(self) -> None:
        receipt = model.endpoint_receipt(model.harmonic_state(2), 5, 2)
        self.assertEqual(receipt["addresses"], [1, 2, 3, 4, 5])
        self.assertEqual(len(receipt["full_distance_by_address"]), 5)
        self.assertEqual(len(receipt["output_distance_by_address"]), 5)
        self.assertEqual(receipt["output_closest_address"], 2)
        self.assertEqual(receipt["output_requested_rank"], 1)
        self.assertTrue(receipt["requested_output_correct"])


class CueAssociationTerminalTests(unittest.TestCase):
    def classify(
        self,
        *,
        direct: bool = True,
        oracle_entry: bool = True,
        oracle_retention: bool = True,
        wrong: bool = True,
        entry: tuple[bool, ...] = (True, True, True, True),
        retained: tuple[bool, ...] = (True, True, True, True),
    ) -> str:
        return model.classify_terminal(
            direct_passed=direct,
            oracle_entry_passed=oracle_entry,
            oracle_retention_passed=oracle_retention,
            wrong_cue_passed=wrong,
            entry_pass=entry,
            retained_entry_pass=retained,
        )

    def test_control_precedence_is_exact(self) -> None:
        self.assertEqual(self.classify(direct=False), model.TERMINAL_TOKENS[0])
        self.assertEqual(self.classify(oracle_entry=False), model.TERMINAL_TOKENS[1])
        self.assertEqual(self.classify(oracle_retention=False), model.TERMINAL_TOKENS[2])
        self.assertEqual(self.classify(wrong=False), model.TERMINAL_TOKENS[3])

    def test_frontier_vocabulary_is_exhaustive(self) -> None:
        self.assertEqual(
            self.classify(entry=(False, True, False, False), retained=(False,) * 4),
            model.TERMINAL_TOKENS[4],
        )
        self.assertEqual(
            self.classify(entry=(False,) * 4, retained=(False,) * 4),
            model.TERMINAL_TOKENS[5],
        )
        self.assertEqual(
            self.classify(entry=(True, False, False, False), retained=(False,) * 4),
            model.TERMINAL_TOKENS[6],
        )
        patterns = (
            (True, False, False, False),
            (True, True, False, False),
            (True, True, True, False),
            (True, True, True, True),
        )
        for offset, pattern in enumerate(patterns, start=7):
            self.assertEqual(self.classify(entry=pattern, retained=pattern), model.TERMINAL_TOKENS[offset])
        with self.assertRaises(model.AssociationError):
            self.classify(entry=(False,) * 4, retained=(True, False, False, False))


class CueAssociationSyntheticCorpusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        prereg = json.loads((runner.ROOT / runner.PREREG_RELATIVE).read_text(encoding="utf-8"))
        cls.result = runner.build_result(
            (model.SYNTHETIC_SEED,),
            governed=False,
            pulse_duration=0.02,
            release_duration=0.02,
            direct_duration=0.02,
            direct_replicates=2,
            deadline=time.monotonic() + 120.0,
            activity=None,
            prereg=prereg,
        )

    def test_synthetic_result_and_four_file_corpus_validate(self) -> None:
        validate_results.validate_result(copy.deepcopy(self.result), governed=False)
        with tempfile.TemporaryDirectory(prefix="cue-association-frontier-test-") as temporary:
            out = Path(temporary) / "corpus"
            runner.write_corpus(out, self.result, elapsed=0.0)
            validated = validate_results.validate_corpus(out, governed=False)
            self.assertEqual(validated["summary"], self.result["summary"])
            self.assertEqual(sorted(path.name for path in out.iterdir()), sorted(runner.OUTPUT_FILES))

    def test_hostile_endpoint_arithmetic_mutation_is_rejected(self) -> None:
        hostile = copy.deepcopy(self.result)
        endpoint = hostile["units"][0]["prefixes"]["2"]["targets"]["1"]["distractors"]["2"]["arms"]["learned_correct"]["cue_end"]
        endpoint["output_requested_error"] += 0.125
        with self.assertRaises(model.AssociationError):
            validate_results.validate_result(hostile, governed=False)

    def test_hostile_cross_prefix_pairing_mutation_is_rejected(self) -> None:
        hostile = copy.deepcopy(self.result)
        pair = hostile["units"][0]["prefixes"]["3"]["targets"]["1"]["distractors"]["2"]
        pair["perturbation_sha256"] = "0" * 64
        with self.assertRaises(model.AssociationError):
            validate_results.validate_result(hostile, governed=False)

    def test_hostile_training_rule_and_terminal_mutations_are_rejected(self) -> None:
        hostile_rule = copy.deepcopy(self.result)
        hostile_rule["training"]["2"]["learning_rule"] = "searched"
        with self.assertRaises(model.AssociationError):
            validate_results.validate_result(hostile_rule, governed=False)
        hostile_terminal = copy.deepcopy(self.result)
        hostile_terminal["summary"]["terminal_token"] = model.TERMINAL_TOKENS[-1]
        if hostile_terminal["summary"]["terminal_token"] == self.result["summary"]["terminal_token"]:
            hostile_terminal["summary"]["terminal_token"] = model.TERMINAL_TOKENS[0]
        with self.assertRaises(model.AssociationError):
            validate_results.validate_result(hostile_terminal, governed=False)


if __name__ == "__main__":
    unittest.main()
