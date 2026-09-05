"""Pure qualification: planted fixtures and mocked dynamics; no RNG or training."""
import ast
import copy
import inspect
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from experiments.lm_core.nursery_arbitrary_association_v1 import run as r
from experiments.lm_core.nursery_arbitrary_association_v1 import recall as q


def good():
    return [{"histories": {
        h: {a: {"entry": True, "retention": True,
                "accuracy": {ep: (1.0 if a in ("learned_correct", "teacher_oracle") else .2)
                             for ep in ("cue", "release")}}
            for a in r.ARMS} for h in r.HISTORIES},
        "paired_experience_accuracy": {str(c): {"cue": 1., "release": 1.} for c in r.CUES}}
        for _ in r.P["seed_text"]]


class Contract(unittest.TestCase):
    def test_terminal_priority_and_all_gates(self):
        self.assertEqual(r.classify(good())[0], r.P["terminal_priority"][-1])
        for index in range(5):
            s = good()
            if index == 0:
                s[0]["histories"]["H1"]["teacher_oracle"]["entry"] = False
            elif index == 1:
                s[0]["histories"]["H1"]["learned_correct"]["entry"] = False
            elif index == 2:
                s[0]["histories"]["H1"]["fixed_copy"]["accuracy"]["cue"] = .8
            elif index == 3:
                s[0]["paired_experience_accuracy"]["1"]["cue"] = .5
            else:
                s[0]["histories"]["H1"]["learned_correct"]["retention"] = False
            self.assertEqual(r.classify(s)[0], r.P["terminal_priority"][index])

    def test_each_null_bank_history_endpoint_and_exact_margin(self):
        for null in r.P["null_arms"]:
            for history in r.HISTORIES:
                for ep in ("cue", "release"):
                    s = good()
                    s[3]["histories"][history][null]["accuracy"][ep] = .8
                    self.assertEqual(r.classify(s)[0], r.P["terminal_priority"][2 if ep == "cue" else 4])
        s = good()
        for bank in s:
            for history in r.HISTORIES:
                bank["histories"][history]["learned_correct"]["accuracy"] = dict(cue=.75, release=.75)
                bank["histories"][history]["fixed_copy"]["accuracy"] = dict(cue=.45, release=.45)
        self.assertEqual(r.classify(s)[0], r.P["terminal_priority"][-1])

    def test_nonidentity_histories_and_balanced_outputs(self):
        for mapping in r.P["histories"].values():
            self.assertEqual(sorted(mapping), list(r.CUES))
            self.assertTrue(all(c != t for c, t in zip(r.CUES, mapping)))
        self.assertTrue(all(a != b for a, b in zip(*r.P["histories"].values())))

    def test_pairing_nulls_and_no_cue_erasure(self):
        bank = np.arange(8 * 14, dtype=float).reshape(8, 14) / 100
        learned = {"H1": np.ones((7, 7), complex), "H2": 2j * np.ones((7, 7))}
        base = np.exp(1j * np.arange(49).reshape(7, 7))
        initial, cues, matrices, gains, meta, nulls = r.specifications(bank, learned, base)
        self.assertEqual(initial.shape, (400, 14))
        for state, cue, a, gain, (history, address, start, arm) in zip(
                initial, cues, matrices, gains, meta, strict=True):
            np.testing.assert_array_equal(state, bank[start])
            if arm == "learned_no_cue":
                np.testing.assert_array_equal(cue, np.zeros(7))
                self.assertEqual(gain, 0)
            if arm == "untrained_correct":
                np.testing.assert_array_equal(a, np.zeros((7, 7)))
            else:
                self.assertAlmostEqual(np.linalg.norm(a), np.linalg.norm(learned[history]))
            if arm == "random_phase":
                np.testing.assert_allclose(a / np.linalg.norm(a), base / np.linalg.norm(base))

    def test_inference_boundary_and_literal_release(self):
        text = inspect.getsource(q)
        tree = ast.parse(text)
        names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
        self.assertTrue(names.isdisjoint({"P", "PROTOCOL", "HISTORIES", "requested", "mapping", "teacher"}))
        self.assertNotIn("output_targets", text)
        self.assertNotIn("output_clamp_strengths", text)
        initial = np.arange(28).reshape(2, 14).astype(float)
        pulse = initial + .25
        def mock_pulse(states, rows, active, additive, a, **kwargs):
            np.testing.assert_array_equal(states, initial)
            np.testing.assert_array_equal(kwargs["cue_targets"][:, 7:], np.zeros((2, 7)))
            self.assertNotIn("output_targets", kwargs)
            return pulse.copy()
        def mock_release(states, rows, active, additive, **kwargs):
            np.testing.assert_array_equal(states, pulse)
            self.assertEqual(set(kwargs), {"duration", "dt", "deadline"})
            return states.copy()
        with patch.object(q.m, "evolve_association_rk4_batched", side_effect=mock_pulse), patch.object(
                q.m.v2, "evolve_rk4_batched_carriers", side_effect=mock_release):
            a, b = q.recall(initial, np.ones((2, 7)), np.zeros((2, 7, 7), complex), np.ones(2),
                            prefix=5, association_gain=8, pulse_duration=20,
                            release_duration=20, dt=.005, deadline=None)
        np.testing.assert_array_equal(a, b)

    def test_planted_complete_census_scoring_and_turnover(self):
        rows = []
        for h in r.HISTORIES:
            for cue in r.CUES:
                target = r.P["histories"][h][cue - 1]
                for start in range(8):
                    for arm in r.ARMS:
                        state = r.m.harmonic_state(target)
                        row = r.m.endpoint_receipt(state, 5, target)
                        rows.append({"history": h, "cue_address": cue, "start": start, "arm": arm,
                                     "requested": target, "initial_sha256": str(start),
                                     "cue": row, "release": row})
        s = r.summarize(rows)
        self.assertEqual(s["paired_experience_accuracy"]["1"], dict(cue=1., release=1.))
        self.assertTrue(s["histories"]["H1"]["learned_correct"]["entry"])
        self.assertEqual(s["histories"]["H1"]["learned_correct"]["turnover"]["retained"], 40)
        with self.assertRaises(ValueError):
            r.summarize(rows[:-1])
        flags = [{"cue": {"requested_output_correct": a},
                  "release": {"requested_output_correct": b}}
                 for a, b in [(True, True), (True, False), (False, True), (False, False)]]
        self.assertEqual(r.turnover(flags), dict(retained=1, lost=1, gained=1, neither=1))

    def test_initial_generator_has_no_target_arguments_or_rng_at_import(self):
        self.assertEqual(list(inspect.signature(r.initial_bank).parameters), ["seed_text"])
        tree = ast.parse(inspect.getsource(r.initial_bank))
        names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
        self.assertTrue(names.isdisjoint({"history", "cue", "requested", "mapping", "arm"}))
        self.assertNotEqual(r.P["initial_rng_namespace"], r.P["random_map_rng_namespace"])


if __name__ == "__main__":
    unittest.main()

