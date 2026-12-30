# SPDX-License-Identifier: AGPL-3.0-only
"""CPU controls for the recorded device output."""

from pathlib import Path
import unittest

import numpy as np

from check_ramp import check, pack, unpack


class RampControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = unpack(Path(__file__).with_name("sm120.u32.xz").read_bytes())

    def test_capture_and_lossless_round_trip(self):
        self.assertEqual(unpack(pack(self.raw)).tobytes(), self.raw.tobytes())
        result = check(self.raw)
        self.assertFalse(any(result["mismatches"].values()))
        self.assertEqual(result["states"], 524288)
        self.assertEqual(result["eight_value_states"], 259080)
        self.assertEqual(result["endpoint_pair_minus127_minus128"], [-1.0] * 7 + [1.0])
        self.assertGreater(result["worst_ramp7"]["absolute_error"], 0.02)
        self.assertGreater(result["dot_64_times_one_eighth_at_32_minus16_code3"], 1.10)

    def test_corrupt_green_linear_second_slot(self):
        raw = self.raw.copy()
        raw.view("<u4")[1, 2, 512, 1] ^= 1
        counts = check(raw)["mismatches"]
        for name in ("slot", "filter", "channel"):
            self.assertEqual(counts[name], 1)

    def test_perfect_symmetry_can_still_be_wrong(self):
        counts = check(np.zeros_like(self.raw))["mismatches"]
        for name in ("slot", "filter", "channel"):
            self.assertEqual(counts[name], 0)
        for name in ("fixed_model", "conversion", "ramp43"):
            self.assertGreater(counts[name], 0)

    def test_nonfinite(self):
        raw = self.raw.copy()
        raw[1, 2, 0, 1] = np.nan
        with self.assertRaises(ValueError):
            check(raw)


if __name__ == "__main__":
    unittest.main()
