from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from model import (
    base_groups,
    coarse_state,
    exact_reciprocity,
    fingerprint,
    fingerprint_distance,
    merge_carrier,
    split_carrier,
    train_association,
)


class ModeLineageTests(unittest.TestCase):
    def fixture(self) -> np.ndarray:
        rng = np.random.Generator(np.random.PCG64(71))
        upper = np.triu(rng.normal(size=(32, 32)), 1)
        return upper + upper.T

    def test_split_conserves_every_external_interaction(self) -> None:
        coupling = self.fixture()
        grown, groups, selected = split_carrier(coupling, count=4, sibling_coupling=3.0)
        self.assertEqual(grown.shape, (36, 36))
        self.assertEqual(len(selected), 4)
        self.assertTrue(exact_reciprocity(grown))
        for left in range(32):
            for right in range(left + 1, 32):
                carried = sum(grown[i, j] for i in groups[left] for j in groups[right])
                self.assertEqual(carried, coupling[left, right])

    def test_split_then_merge_is_byte_exact_without_intervening_write(self) -> None:
        coupling = self.fixture()
        grown, groups, _ = split_carrier(coupling, count=4, sibling_coupling=3.0)
        merged = merge_carrier(grown, groups)
        self.assertTrue(np.array_equal(merged, coupling))

    def test_coarse_state_is_exact_on_prolonged_phase(self) -> None:
        coupling = self.fixture()
        _, groups, _ = split_carrier(coupling, count=4, sibling_coupling=3.0)
        theta = np.linspace(-2.0, 2.0, 32)
        prolonged = np.empty(36)
        for base, group in enumerate(groups):
            prolonged[list(group)] = theta[base]
        self.assertTrue(np.allclose(coarse_state(prolonged, groups), theta, atol=1e-15, rtol=0.0))

    def test_fingerprint_is_global_phase_and_permutation_invariant(self) -> None:
        theta = np.linspace(-2.0, 2.0, 32)
        permutation = np.random.Generator(np.random.PCG64(19)).permutation(32)
        baseline = fingerprint(theta)
        shifted = fingerprint(theta + 0.713)
        permuted = fingerprint(theta[permutation])
        self.assertLess(fingerprint_distance(baseline, shifted), 1e-14)
        self.assertLess(fingerprint_distance(baseline, permuted), 1e-14)

    def test_input_boundary_is_never_split(self) -> None:
        coupling = self.fixture()
        _, groups, selected = split_carrier(coupling, count=8, sibling_coupling=3.0)
        self.assertTrue(all(index >= 16 for index in selected))
        self.assertTrue(all(group == (index,) for index, group in enumerate(groups[:16])))

    def test_conflict_protection_parameter_must_be_nonnegative(self) -> None:
        with self.assertRaisesRegex(Exception, "conflict protection strength is negative"):
            train_association(
                np.zeros((32, 32)),
                groups=base_groups(),
                source=-2,
                target=-1,
                codes=np.zeros((2, 5, 16)),
                master_seed=1,
                stage="negative-guard",
                passes=0,
                conflict_protection_strength=-1.0,
            )

    def test_post_growth_innovation_requires_new_nodes(self) -> None:
        with self.assertRaisesRegex(Exception, "innovation base size does not expose new nodes"):
            train_association(
                np.zeros((32, 32)),
                groups=base_groups(),
                source=-2,
                target=-1,
                codes=np.zeros((2, 5, 16)),
                master_seed=1,
                stage="innovation-guard",
                passes=0,
                innovation_base_size=32,
            )

    def test_post_growth_base_scale_is_bounded(self) -> None:
        grown = np.zeros((33, 33))
        groups = list(base_groups())
        groups[16] = (16, 32)
        with self.assertRaisesRegex(Exception, "base update scale is outside"):
            train_association(
                grown,
                groups=tuple(groups),
                source=-2,
                target=-1,
                codes=np.zeros((2, 5, 16)),
                master_seed=1,
                stage="base-scale-guard",
                passes=0,
                innovation_base_size=32,
                base_update_scale=1.01,
            )

    def test_split_selection_is_equivariant_within_output_boundary(self) -> None:
        coupling = self.fixture()
        _, _, selected = split_carrier(coupling, count=4, sibling_coupling=3.0)
        output_permutation = np.random.Generator(np.random.PCG64(23)).permutation(16) + 16
        permutation = np.concatenate((np.arange(16), output_permutation))
        permuted = coupling[permutation][:, permutation]
        _, _, permuted_selected = split_carrier(permuted, count=4, sibling_coupling=3.0)
        mapped_back = tuple(sorted(int(permutation[index]) for index in permuted_selected))
        self.assertEqual(mapped_back, selected)


if __name__ == "__main__":
    unittest.main()
