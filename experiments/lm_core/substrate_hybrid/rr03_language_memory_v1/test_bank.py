"""Planted primitive conformance/adversarial fixtures, no science or RNG."""
import unittest
from unittest.mock import patch

from . import bank as B

LOW = bytes((0, 0, 0)) * B.R.STEPS
HIGH = bytes((0, 255, 255)) * B.R.STEPS
MID = bytes((0, 0, 128)) * B.R.STEPS
UP = LOW * B.R.TRIALS + HIGH * B.R.TRIALS
DOWN = HIGH * B.R.TRIALS + LOW * B.R.TRIALS
READ = MID * B.M.SAMPLES


class BankTests(unittest.TestCase):
    def test_positive_one_hot_read_matches_inherited_both_cells(self):
        for values in ((0, 0), (-32768, 32768), (1234, -5678)):
            for cue, sample in (((1, 0), 0), ((0, 1), 131072)):
                for tape in (READ, LOW * B.M.SAMPLES, HIGH * B.M.SAMPLES):
                    old = B.M.sampled_read(values, sample, tape)
                    new = B.read(values, cue, tape)
                    self.assertEqual((new.decision, new.positives, new.samples),
                                     (old.decision, old.positives, old.samples))

    def test_positive_one_hot_write_matches_actual_inherited_primitive(self):
        for cell in (0, 1):
            before = (-100, 100)
            cue = tuple(int(i == cell) for i in range(2))
            for observed in (False, True):
                old, flag = B.R.guarded_train(before, cell, False, not observed, UP)
                new = B.write(before, cue, observed, (UP,))
                self.assertEqual(new.values, old)
                self.assertEqual(new.saturations, int(flag))
                self.assertEqual(new.endpoints, 2 * B.R.TRIALS)

    def test_negative_orientation_read_and_write_refinement(self):
        values = (1200, -3400)
        expected = B.M.sampled_read((-1200, 0), 0, READ)
        self.assertEqual(B.read(values, (-1, 0), READ).decision, expected.decision)
        expected, flag = B.R.guarded_train((1200, 0), 0, False, True, DOWN)
        actual = B.write(values, (-1, 0), True, (DOWN,))
        self.assertEqual(actual.values, (expected[0], -3400))
        self.assertEqual(actual.saturations, int(flag))

    def test_overlap_can_change_prior_sampled_readout(self):
        before = (-100, -100, -100, -100)
        after = B.write(before, (1, 1, 0, 0), True, (UP, UP)).values
        self.assertIs(B.read(before, (0, 1, 0, 0), READ).decision, False)
        self.assertIs(B.read(after, (0, 1, 0, 0), READ).decision, True)
        self.assertEqual(B.support_displacement(before, after, (0, 1, 0, 0)), 32768)

    def test_disjoint_readout_unchanged_and_zero_support_locality(self):
        before = (-100, -100, -100, -100)
        after = B.write(before, (1, 1, 0, 0), True, (UP, UP)).values
        self.assertEqual(after[2:], before[2:])
        self.assertEqual(B.read(before, (0, 0, 1, 0), READ),
                         B.read(after, (0, 0, 1, 0), READ))
        self.assertEqual(B.support_displacement(before, after, (0, 0, 1, 0)), 0)

    def test_shared_cue_reads_actual_mixed_coordinates(self):
        result = B.read((-100, 100), (1, 1), READ)
        self.assertEqual(result.positives, B.M.SAMPLES // 2)
        self.assertIsNone(result.decision)
        self.assertEqual(result.samples, B.M.SAMPLES)

    def test_no_sign_fallback(self):
        self.assertIs(B.read((-32768,), (1,), HIGH * B.M.SAMPLES).decision, True)
        self.assertIs(B.read((32768,), (1,), LOW * B.M.SAMPLES).decision, False)

    def test_strict_thresholds_unchanged(self):
        for count, result in ((3967, False), (3968, None), (4096, None), (4097, True)):
            tape = HIGH * count + LOW * (B.M.SAMPLES - count)
            self.assertIs(B.read((0,), (1,), tape).decision, result)

    def test_saturation_is_local_and_counted(self):
        result = B.write((1, -100), (1, 1), True, (UP, UP))
        self.assertEqual(result.values, (1, 32668))
        self.assertEqual((result.proposals, result.admitted, result.changed,
                          result.saturations), (2, 1, 1, 1))

    def test_no_learning_discards_but_charges_real_proposals(self):
        result = B.write((-100,), (1,), True, (UP,), enabled=False)
        self.assertEqual(result.values, (-100,))
        self.assertEqual((result.proposals, result.admitted, result.changed), (1, 1, 0))
        self.assertEqual(result.endpoints, 2 * B.R.TRIALS)

    def test_tapes_prevalidated_before_first_proposal(self):
        with patch.object(B.R, "guarded_train") as primitive:
            with self.assertRaises(ValueError):
                B.write((0, 0), (1, 1), True, (UP, b"bad"))
            primitive.assert_not_called()

    def test_bad_states_and_cues_fail_closed(self):
        for values, cue in (([0], (1,)), ((), ()), ((True,), (1,)),
                            ((32769,), (1,)), ((0,), (True,)), ((0,), (0,)),
                            ((0,), (2,)), ((0,), [1]), ((0,), (1, 0)),
                            ((0, 0, 0), (1, 1, 1))):
            with self.assertRaises(ValueError):
                B.read(values, cue, READ)

    def test_bad_tapes_and_flags_fail_closed(self):
        for tape in (b"", bytearray(READ), bytes((2, 0, 0)) * (6 * 8192)):
            with self.assertRaises(ValueError):
                B.read((0,), (1,), tape)
        for observed, enabled, tapes in ((1, True, (UP,)), (True, 1, (UP,)),
                                        (True, True, [UP]), (True, True, ())):
            with self.assertRaises(ValueError):
                B.write((0,), (1,), observed, tapes, enabled=enabled)

    def test_checkpoint_roundtrip_canonical_size(self):
        for values in ((-32768, 0, 32768), (123,), (0,) * 512):
            raw = B.checkpoint(values)
            self.assertEqual(len(raw), 8 + 3 * len(values))
            self.assertEqual(B.restore(raw), values)
            self.assertEqual(B.checkpoint(B.restore(raw)), raw)

    def test_checkpoint_rejects_noncanonical_codes_headers_lengths(self):
        good = B.checkpoint((0,))
        for raw in (b"", good + b"\0", bytearray(good), b"wrong!" + good[6:],
                    B.MAGIC + b"\0\0", B.MAGIC + b"\1\0" + b"\1\0\1",
                    B.MAGIC + b"\1\x10" + bytes(3 * 4097)):
            with self.assertRaises(ValueError):
                B.restore(raw)

    def test_diagnostic_is_not_dimension_bypass(self):
        with self.assertRaises(ValueError):
            B.support_displacement((0,), (0, 0), (1,))
