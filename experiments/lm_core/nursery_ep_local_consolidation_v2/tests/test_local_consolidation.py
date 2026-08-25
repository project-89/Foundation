from __future__ import annotations

import unittest
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_ep_local_consolidation_v2.model import (
    ConsolidatedCarrier,
    base_carrier,
    consolidated_delta,
    exact_hardness,
    merge_consolidated_carrier,
    split_consolidated_carrier,
)


class LocalConsolidationTests(unittest.TestCase):
    def fixture(self) -> ConsolidatedCarrier:
        rng = np.random.Generator(np.random.PCG64(81))
        upper_k = np.triu(rng.normal(size=(32, 32)), 1)
        upper_h = np.triu(rng.uniform(size=(32, 32)), 1)
        return ConsolidatedCarrier(
            upper_k + upper_k.T,
            upper_h + upper_h.T,
            tuple((index,) for index in range(32)),
        )

    def test_base_carrier_is_exact(self) -> None:
        carrier = base_carrier()
        self.assertTrue(exact_hardness(carrier.hardness))
        self.assertEqual(carrier.coupling.shape, (32, 32))

    def test_consolidation_only_scales_opposing_updates(self) -> None:
        self.assertEqual(consolidated_delta(0.4, 0.2, 0.7, 8.0), 0.4)
        self.assertEqual(consolidated_delta(-0.4, 0.2, 0.0, 8.0), -0.4)
        protected = consolidated_delta(-0.4, 0.2, 0.7, 8.0)
        self.assertLess(abs(protected), 0.4)
        self.assertLess(protected, 0.0)

    def test_hardness_split_merge_roundtrip_is_exact_without_write(self) -> None:
        carrier = self.fixture()
        grown, selected = split_consolidated_carrier(carrier, count=4, sibling_coupling=3.0)
        self.assertEqual(len(selected), 4)
        self.assertTrue(exact_hardness(grown.hardness))
        merged = merge_consolidated_carrier(grown)
        self.assertTrue(np.array_equal(merged.coupling, carrier.coupling))
        self.assertTrue(np.array_equal(merged.hardness, carrier.hardness))

    def test_merge_hardness_never_softens_a_preimage(self) -> None:
        carrier = self.fixture()
        grown, _ = split_consolidated_carrier(carrier, count=4, sibling_coupling=3.0)
        changed = grown.hardness.copy()
        group = next(group for group in grown.groups if len(group) == 2)
        other = next(index for index, members in enumerate(grown.groups) if group != members)
        changed[group[1], grown.groups[other][0]] = 1.5
        changed[grown.groups[other][0], group[1]] = 1.5
        merged = merge_consolidated_carrier(
            ConsolidatedCarrier(grown.coupling, changed, grown.groups)
        )
        self.assertEqual(merged.hardness[grown.groups.index(group), other], 1.5)


if __name__ == "__main__":
    unittest.main()
