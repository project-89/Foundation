"""Deterministic planted/unit fixtures; never calls the development census."""
from dataclasses import replace
import unittest
from unittest.mock import patch

from . import mechanism as M
from . import benchmark as B

# Refresh to a word above every cutoff -> endpoint False -> returned bit True.
TRUE_ENDPOINT_TAPE = bytes((0, 255, 255)) * M.R.STEPS
FALSE_ENDPOINT_TAPE = bytes((0, 0, 0)) * M.R.STEPS
TRAIN = FALSE_ENDPOINT_TAPE * (2 * M.R.TRIALS)


def planted(positives):
    return TRUE_ENDPOINT_TAPE * positives + FALSE_ENDPOINT_TAPE * (M.SAMPLES - positives)


def ready(arm="treatment", memory=(12000, -9000)):
    learner = M.Learner(arm, M.R.checkpoint(M.R.Runtime(memory)))
    learner.acquire(B.CENTERS[1], False, TRAIN)
    return learner


class ReadoutTests(unittest.TestCase):
    def test_exact_strict_boundaries_and_center(self):
        for count, expected in ((0, False), (3967, False), (3968, None),
                                (4032, None), (4096, None), (4097, True), (8192, True)):
            self.assertIs(M.classify(count, 8192), expected)
            read = M.sampled_read((0, 0), B.CENTERS[0], planted(count))
            self.assertEqual(read.positives, count)
            self.assertEqual(read.samples, 8192)
            self.assertIs(read.decision, expected)

    def test_no_coordinate_sign_fallback(self):
        for memory in ((-32768, 32768), (32768, -32768)):
            self.assertIs(M.sampled_read(memory, 32768, planted(8192)).decision, True)
            self.assertIs(M.sampled_read(memory, 32768, planted(0)).decision, False)
            self.assertIsNone(M.sampled_read(memory, 32768, planted(4032)).decision)

    def test_first_endpoint_matches_inherited_read(self):
        for memory in ((-32768, 32768), (0, 0), (32768, -32768)):
            for tape in (planted(0), planted(1), bytes((1, 0, 0)) * (6 * 8192)):
                for sample in (32768, 65536, 98304):
                    actual = M.sampled_read(memory, sample, tape, aggregate=False)
                    self.assertIs(actual.decision, M.R.read(memory, sample, False, tape[:18]))

    def test_invalid_input_and_ambiguity(self):
        for count, n in ((True, 8192), (0, False), (-1, 8192), (8193, 8192), (0, 0)):
            with self.assertRaises(ValueError):
                M.classify(count, n)
        for bad in (b"", bytearray(planted(0)), bytes((2, 0, 0)) * (6 * 8192)):
            with self.assertRaises(ValueError):
                M.sampled_read((0, 0), 32768, bad)
        self.assertIsNone(M.sampled_read((0, 0), 65536, planted(0)).decision)
        self.assertIsNone(M.sign_diagnostic((0, 0), 32768).decision)
        self.assertIs(M.sign_diagnostic((0, 0), 32768, historical_recurrent=True).decision, False)


class ControllerTests(unittest.TestCase):
    def test_own_prediction_required_and_abstention_denies(self):
        learner = ready()
        with self.assertRaises(ValueError):
            learner.observe(False)
        own = learner.query(32768, planted(4032))
        self.assertIsNone(own.decision)
        with self.assertRaises(ValueError):
            learner.query(32768, planted(8192))
        learner.observe(False)
        self.assertFalse(learner.permission)
        self.assertFalse(learner.state.control.permitted)
        for _ in range(8):
            learner.advance(TRAIN)
        self.assertEqual(learner.proposals, 1)  # only B acquisition
        learner.close()
        with self.assertRaises(ValueError):
            learner.read(32768, planted(8192))

    def test_confident_disagreement_grants_exactly_eight_slots(self):
        learner = ready()
        retained = learner.state.memory[1]
        self.assertIs(learner.query(32768, planted(8192)).decision, True)
        learner.observe(False)
        self.assertTrue(learner.permission)
        self.assertEqual(learner.state.control.remaining, 8)
        for remaining in range(7, -1, -1):
            learner.advance(TRAIN)
            self.assertEqual(learner.state.memory[1], retained)
            self.assertEqual(learner.state.control.remaining, remaining)
        self.assertEqual(learner.proposals, 9)
        with self.assertRaises(ValueError):
            learner.advance(TRAIN)

    def test_read_gate_factorial_is_not_conflated(self):
        for arm, read_samples, gate_samples in (
                ("original", 1, 1), ("read_only", 8192, 1),
                ("gate_only", 1, 8192), ("treatment", 8192, 8192)):
            learner = ready(arm)
            before = learner.state
            result = learner.read(32768, planted(1))
            self.assertEqual(learner.state, before)
            self.assertEqual(result.samples, read_samples)
            self.assertIs(result.decision, read_samples == 1)
            result = learner.query(32768, planted(1))
            self.assertEqual(result.samples, gate_samples)
            learner.observe(False)
            self.assertIs(learner.permission, gate_samples == 1)

    def test_no_learning_discards_but_computes_and_reset_is_read_only(self):
        learner = M.Learner("no_learning")
        with patch.object(M.R, "guarded_train", return_value=((10, 0), False)) as train:
            learner.acquire(32768, True, TRAIN)
            train.assert_called_once()
        self.assertEqual(learner.state.memory, (0, 0))
        self.assertEqual((learner.proposals, learner.admitted, learner.changes), (1, 1, 0))
        learner = ready("reset")
        before = learner.state
        with patch.object(M, "sampled_read", wraps=M.sampled_read) as read:
            learner.read(32768, planted(0))
            self.assertEqual(read.call_args.args[0], (0, 0))
            learner.query(32768, planted(0))
            self.assertEqual(read.call_args.args[0], before.memory)
        self.assertEqual(learner.state, before)

    def test_actual_saturating_proposal_is_rejected(self):
        # Opposite constant endpoints propose a -32768 delta: boundary is legal.
        words = TRUE_ENDPOINT_TAPE * M.R.TRIALS + FALSE_ENDPOINT_TAPE * M.R.TRIALS
        values, saturated = M.R.guarded_train((0, 1234), 0, False, True, words)
        self.assertFalse(saturated)
        self.assertEqual(values, (-32768, 1234))
        values, saturated = M.R.guarded_train((-1, 1234), 0, False, True, words)
        self.assertTrue(saturated)
        self.assertEqual(values, (-1, 1234))

    def test_checkpoint_is_current_five_bytes_and_drops_control(self):
        learner = M.Learner("lookup")
        learner.acquire(32768, True, TRAIN)
        learner.acquire(32768, False, TRAIN)
        saved = learner.checkpoint()
        self.assertEqual(len(saved), 5)
        restored = M.Learner("lookup", saved)
        self.assertEqual(restored.state.memory, (-1, 0))
        self.assertEqual(restored.boundary, 3)
        self.assertIsNone(restored.pending)
        self.assertFalse(restored.state.busy)
        with self.assertRaises(ValueError):
            learner.acquire(98304, False, TRAIN)
        for bad in (saved + b"\0", bytes((255,)) * 5, b""):
            with self.assertRaises(ValueError):
                M.Learner("lookup", bad)

    def test_strong_controls_have_no_fake_endpoint_cost(self):
        for arm in ("lookup", "recurrent"):
            learner = ready(arm)
            learner.query(32768, planted(0))
            learner.observe(False)
            self.assertLess(learner.state.memory[0], 0)
            self.assertEqual(learner.endpoint_samples, 0)
            self.assertEqual(learner.proposals, 0)


class CensusTests(unittest.TestCase):
    def test_abstention_tail_is_failure_not_missing(self):
        rows = [{"action": True, "truth": True}] + [{"action": None, "truth": None}] * 7
        self.assertEqual(B.score_rows(rows), {"correct": 1, "total": 8, "accuracy": 0.125, "abstentions": 7})

    def test_full_identity_census_rejects_duplicate_at_same_size(self):
        routing = [{"world": w, "replicate": r, "arm": a, "boundary": b,
                    "point": p, "action": True, "truth": True}
                   for w in range(4) for r in range(8) for a in M.ARMS for b in (4, 13) for p in range(8)]
        paths = [{"world": w, "replicate": r, "arm": a, "boundary": b,
                  "start": s, "step": t, "action": True, "truth": True}
                 for w in range(4) for r in range(8) for a in M.ARMS for b in (4, 13) for s in range(2) for t in range(8)]
        self.assertEqual(B.summarize(routing, paths)["treatment"]["13"]["complete_trajectories"]["correct"], 64)
        routing[1] = routing[0]
        with self.assertRaises(ValueError):
            B.summarize(routing, paths)
        with self.assertRaises(ValueError):
            B.summarize([], paths)


if __name__ == "__main__":
    unittest.main()
