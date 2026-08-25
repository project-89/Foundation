from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_npd_capacity_surface_v1.model import (
    ARMS,
    N_NODES,
    build_scaffold,
    exact_reciprocity,
    fairness_record,
    phase_codebook,
    train_association,
)
from experiments.lm_core.nursery_npd_capacity_surface_v1.calibrate import selectable


class CapacitySurfaceTests(unittest.TestCase):
    def test_exact_depth_ladder_and_matched_budget(self) -> None:
        row = fairness_record(2026082501, 0.025)
        self.assertTrue(row["passed"])
        self.assertEqual(row["edge_count"], 128)
        self.assertEqual(row["node_degree"], [8] * N_NODES)
        self.assertEqual(row["depths"], {"flat": 1, "shallow": 2, "deep": 3, "scrambled": 1})

    def test_every_weight_class_has_identical_node_strength(self) -> None:
        for arm in ARMS:
            scaffold = build_scaffold(2026082502, arm, 0.05)
            self.assertTrue(exact_reciprocity(scaffold.coupling))
            self.assertTrue(np.allclose(scaffold.coupling.sum(axis=1), 0.05 * 7.25, atol=1e-15, rtol=0.0))

    def test_codebooks_clear_pairwise_coherence_ceiling(self) -> None:
        for purpose in ("source", "target"):
            codes = phase_codebook(2026082501, purpose)
            for left in range(len(codes)):
                for right in range(left + 1, len(codes)):
                    coherence = abs(np.exp(1j * (codes[left] - codes[right])).mean())
                    self.assertLessEqual(coherence, 0.45)

    def test_training_preserves_sparse_reciprocal_support(self) -> None:
        scaffold = build_scaffold(2026082501, "deep", 0.025)
        source = phase_codebook(2026082501, "source")[0]
        target = phase_codebook(2026082501, "target")[0]
        residual = train_association(
            scaffold,
            np.zeros((N_NODES, N_NODES)),
            source_code=source,
            target_code=target,
            master_seed=2026082501,
            ordinal=0,
            passes=1,
        )
        self.assertTrue(exact_reciprocity(residual))
        self.assertFalse(np.any(residual[~scaffold.edge_mask]))
        self.assertGreater(np.count_nonzero(residual), 0)

    def test_gain_selection_requires_every_seed_margin(self) -> None:
        passing = {
            "2026082501": {"flat": 3, "shallow": 4, "deep": 5, "scrambled": 3},
            "2026082502": {"flat": 2, "shallow": 4, "deep": 5, "scrambled": 3},
        }
        self.assertTrue(selectable(passing))
        failing = {seed: dict(row) for seed, row in passing.items()}
        failing["2026082502"]["scrambled"] = 4
        self.assertFalse(selectable(failing))


if __name__ == "__main__":
    unittest.main()
