"""Pure engineering tests: no model loading, task sampling, or scientific scores.

Not a Lean translation validation. Full batches in these tests are deliberate
adversarial constant tapes, never reported as acquisition evidence.
"""
import json
import unittest

import adapter
import port
import runtime as R

HOLD = bytes((1, 0, 0)) * R.STEPS
LOW = bytes((0, 0, 0)) * R.STEPS
HIGH = bytes((0, 255, 255)) * R.STEPS
NO_WRITE = HOLD * (2 * R.TRIALS)
# At cue=False: totals -16384 and +16384 give the maximal raw +32768.
POSITIVE = LOW * R.TRIALS + HIGH * R.TRIALS
NEGATIVE = HIGH * R.TRIALS + LOW * R.TRIALS


class SourceChecks(unittest.TestCase):
    def test_cutoff_zero(self):
        self.assertEqual(R.cutoff(0), 32768)

    def test_cutoff_domain_endpoints(self):
        self.assertTrue(0 < R.cutoff(-65536) < 32768 < R.cutoff(65536) < 65536)

    def test_cutoff_rejects_bool_and_out_of_domain(self):
        for value in (True, 65537, -65537, 0.0):
            with self.assertRaises(ValueError):
                R.cutoff(value)

    def test_predict_lazy_and_strict_boundary(self):
        self.assertTrue(R.predict(0, False, HOLD))
        for value, expected in ((32767, True), (32768, False)):
            tape = bytes((0, value % 256, value // 256)) * R.STEPS
            self.assertIs(R.predict(0, False, tape), expected)

    def test_tapes_are_closed(self):
        for data in (b"", HOLD + b"x", bytearray(HOLD), bytes((2, 0, 0)) * 6):
            with self.assertRaises(ValueError):
                R.predict(0, False, data)

    def test_sensor_strict_boundaries(self):
        self.assertEqual([R.sense(x) for x in (0, 49151, 49152, 81920, 81921, 131072)],
                         [0, 0, None, None, 1, 1])

    def test_alignment_of_read(self):
        self.assertIs(R.read((0, 0), 0, False, LOW), False)
        self.assertIs(R.read((0, 0), 0, False, HIGH), True)

    def test_raw_proposal_is_not_silently_clipped(self):
        self.assertEqual(R.proposal((11, 7), 0, False, True, POSITIVE), (32779, 7))

    def test_saturation_retains_current_not_zero(self):
        self.assertEqual(R.guarded_train((11, 7), 0, False, True, POSITIVE), ((11, 7), True))

    def test_admitted_boundary_and_other_cell(self):
        self.assertEqual(R.guarded_train((0, 7), 0, False, True, POSITIVE), ((32768, 7), False))
        self.assertEqual(R.guarded_train((7, 0), 1, False, False, NEGATIVE), ((7, -32768), False))

    def test_acquire_both_cells_and_observation_conversion(self):
        from unittest.mock import patch
        for sample, cell in ((0, 0), (131072, 1)):
            with patch.object(R, "guarded_train", return_value=((2, 3), False)) as update:
                self.assertEqual(R.acquire(R.Runtime(), sample, True, NO_WRITE).memory, (2, 3))
                update.assert_called_once_with((0, 0), cell, False, False, NO_WRITE)

    def test_busy_and_ambiguous_acquisition_refuse(self):
        busy = R.Runtime(pending=(0, True))
        self.assertEqual(R.acquire(busy, 0, True, NO_WRITE), busy)
        self.assertEqual(R.acquire(R.Runtime(), 65536, True, NO_WRITE), R.Runtime())

    def test_query_latches_own_prediction(self):
        state, prediction = R.query(R.Runtime(), 0, False, HOLD)
        self.assertEqual(state.pending, (0, False))
        self.assertIs(prediction, False)
        self.assertEqual(R.query(state, 131072, False, HIGH), (state, None))

    def test_mismatch_grant_and_duplicate_observation(self):
        state, _ = R.query(R.Runtime(), 0, False, HOLD)
        state = R.observe(state, True)
        self.assertTrue(state.control.permitted)
        self.assertEqual(state.control.remaining, 8)
        self.assertEqual(R.observe(state, False), state)

    def test_match_and_protected_cell_cannot_grant(self):
        for sample, observed in ((0, False), (131072, True)):
            state, _ = R.query(R.Runtime(), sample, False, HOLD)
            self.assertEqual(R.observe(state, observed).control, R.Control())

    def test_eight_advances_consume_and_preserve_cell_one(self):
        state, _ = R.query(R.Runtime((0, 19)), 0, False, HOLD)
        state = R.observe(state, True)
        for remaining in range(7, -1, -1):
            state = R.advance(state, NO_WRITE)
            self.assertEqual(state.memory[1], 19)
            self.assertEqual(state.control.remaining, remaining)
        self.assertEqual(state.control, R.Control())
        self.assertEqual(R.advance(state, POSITIVE), state)

    def test_checkpoint_current_memory_and_clear_transients(self):
        for x in (-32768, 0, 32768):
            for y in (-32768, 0, 32768):
                state = R.Runtime((x, y), (0, False), R.Control(0, False, True, True, 8))
                self.assertEqual(R.restore(R.checkpoint(state)), R.Runtime((x, y)))

    def test_checkpoint_rejects_unused_codes_and_extra_bytes(self):
        for raw in (b"", bytes(6), (2**34).to_bytes(5, "little"),
                    (65537).to_bytes(5, "little"), (65537 * 131072).to_bytes(5, "little")):
            with self.assertRaises(ValueError):
                R.restore(raw)
        self.assertEqual(R.restore((65536 * 131072).to_bytes(5, "little")).memory,
                         (32768, -32768))

    def test_prompt_has_no_outcome_input(self):
        self.assertIn("unavailable", adapter.prompt("amber", None))
        self.assertIn("suggests: LEFT", adapter.prompt("amber", False))
        self.assertIn("suggests: RIGHT", adapter.prompt("violet", True))
        with self.assertRaises(ValueError):
            adapter.prompt("secret-answer", True)

    def frozen_mock(self):
        from types import SimpleNamespace
        frozen = object.__new__(adapter.FrozenTransformer)
        parameter = SimpleNamespace(requires_grad=False)
        frozen.model = SimpleNamespace(training=False, parameters=lambda: (parameter,))
        current = {"digest": "original"}
        frozen.parameter_digest = lambda: current["digest"]
        frozen.before = "original"
        return frozen, parameter, current

    def test_frozen_boundary_rejects_mutation_before_inference(self):
        from unittest.mock import Mock
        for mode in ("weights", "buffers", "training", "gradients"):
            with self.subTest(mode=mode):
                frozen, parameter, current = self.frozen_mock()
                frozen._scores = Mock(return_value=(-2.0, -1.0))
                if mode in ("weights", "buffers"):
                    current["digest"] = mode
                elif mode == "training":
                    frozen.model.training = True
                else:
                    parameter.requires_grad = True
                with self.assertRaises(RuntimeError):
                    frozen.decide("amber", True)
                frozen._scores.assert_not_called()

    def test_frozen_boundary_rejects_mutation_during_inference(self):
        for mode in ("weights", "buffers", "training", "gradients"):
            with self.subTest(mode=mode):
                frozen, parameter, current = self.frozen_mock()
                def mutated_scores(*_):
                    if mode in ("weights", "buffers"):
                        current["digest"] = mode
                    elif mode == "training":
                        frozen.model.training = True
                    else:
                        parameter.requires_grad = True
                    return (-2.0, -1.0)
                frozen._scores = mutated_scores
                with self.assertRaises(RuntimeError):
                    frozen.decide("amber", True)

    def test_frozen_boundary_preserves_scores_and_tie_rule(self):
        frozen, _, _ = self.frozen_mock()
        frozen._scores = lambda *_: (-2.0, -1.0)
        self.assertEqual(frozen.decide("amber", True), (True, (-2.0, -1.0)))
        frozen._scores = lambda *_: (-1.0, -1.0)
        self.assertEqual(frozen.decide("amber", True), (False, (-1.0, -1.0)))

    def test_port_consumes_actual_prediction_and_does_not_write(self):
        class Echo:
            def __init__(self):
                self.calls = []
            def decide(self, name, prediction):
                self.calls.append((name, prediction))
                return prediction, (0.0, 0.0)
        echo = Echo()
        state = R.Runtime()
        left = port.decide(state, 0, LOW, echo)
        right = port.decide(state, 131072, HIGH, echo)
        self.assertEqual(echo.calls, [("amber", False), ("violet", True)])
        self.assertIs(left.action, False)
        self.assertIs(right.action, True)
        self.assertEqual(state, R.Runtime())

    def test_port_abstains_without_model_call(self):
        self.assertEqual(port.decide(R.Runtime(), 65536, HOLD, None), port.Decision(None, None, None))

    def test_closed_parser_valid(self):
        raw = json.dumps({"kind": "query", "sample": 0, "words": HOLD.hex()}).encode()
        self.assertEqual(port.parse_request(raw)["words"], HOLD)

    def test_closed_parser_rejects_authority_injection(self):
        for field in ("target", "prediction", "memory", "remaining", "path", "episode_id"):
            raw = json.dumps({"kind": "observe", "observed": True, field: 1}).encode()
            with self.assertRaises(ValueError):
                port.parse_request(raw)

    def test_closed_parser_rejects_duplicate_and_coercions(self):
        for raw in (b'{"kind":"observe","observed":true,"observed":false}',
                    b'{"kind":"observe","observed":1}', b'[]',
                    b'{"kind":["observe"]}', b'{"kind":"restore","wire":0}'):
            with self.assertRaises(ValueError):
                port.parse_request(raw)


if __name__ == "__main__":
    unittest.main(verbosity=2)
