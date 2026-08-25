from __future__ import annotations

import unittest
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_plm_write_readout_bridge_v1 import model


FIXTURE_SEED = 990001


class BridgeTests(unittest.TestCase):
    def test_balanced_codes_are_zero_concentration_and_orthogonal(self) -> None:
        source, target = model.balanced_codes(FIXTURE_SEED)
        self.assertEqual(source.shape, (4, 16))
        self.assertEqual(target.shape, (4, 16))
        for bank in (source, target):
            for row in bank:
                self.assertLess(abs(np.exp(1j * row).mean()), 1e-12)
            for left in range(4):
                for right in range(left + 1, 4):
                    self.assertLess(abs(np.exp(1j * (bank[left] - bank[right])).mean()), 1e-12)

    def test_exact_template_decoder_is_rotation_invariant(self) -> None:
        _, targets = model.balanced_codes(FIXTURE_SEED)
        for intended, target in enumerate(targets):
            state = np.concatenate((np.zeros(16), model.wrap(target + 1.234)))
            record = model.template_record(state, targets, intended)
            self.assertTrue(record["correct"])
            self.assertGreater(record["margin"], 0.9)

    def test_write_directions_are_paired_sparse_and_opposed(self) -> None:
        support = model.build_support(FIXTURE_SEED, "deep_sparse")
        sources, targets = model.balanced_codes(FIXTURE_SEED)
        legacy = model.train_one(
            support,
            sources[0],
            targets[0],
            master_seed=FIXTURE_SEED,
            geometry="balanced_harmonic",
            association=0,
            direction="legacy_negative",
            passes=1,
        )
        corrected = model.train_one(
            support,
            sources[0],
            targets[0],
            master_seed=FIXTURE_SEED,
            geometry="balanced_harmonic",
            association=0,
            direction="ep_descent_positive",
            passes=1,
        )
        self.assertFalse(np.any(legacy[~support.edge_mask]))
        self.assertFalse(np.any(corrected[~support.edge_mask]))
        self.assertTrue(np.array_equal(legacy, legacy.T))
        self.assertTrue(np.array_equal(corrected, corrected.T))
        self.assertLess(float(np.vdot(legacy[support.edge_mask], corrected[support.edge_mask])), 0.0)

    def test_paired_query_changes_only_perturbation(self) -> None:
        support = model.build_support(FIXTURE_SEED, "deep_sparse")
        sources, _ = model.balanced_codes(FIXTURE_SEED)
        ordinary = model.source_trial(
            support.coupling,
            sources[0],
            master_seed=FIXTURE_SEED,
            geometry="balanced_harmonic",
            association=0,
            replicate=0,
            perturbed=False,
        )
        perturbed = model.source_trial(
            support.coupling,
            sources[0],
            master_seed=FIXTURE_SEED,
            geometry="balanced_harmonic",
            association=0,
            replicate=0,
            perturbed=True,
        )
        self.assertTrue(np.array_equal(ordinary.cue, perturbed.cue))
        self.assertFalse(np.array_equal(ordinary.washout, perturbed.washout))


if __name__ == "__main__":
    unittest.main()
