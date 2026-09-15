"""Planted/fake source checks; no sampler, training or model calls."""
from fractions import Fraction
import unittest
from unittest.mock import patch

from . import diagnostic as D, prompt as P


class SourceTests(unittest.TestCase):
    def test_fixed_census(self):
        self.assertEqual(len(D.events(0)), 22)
        self.assertEqual(len(D.events(1)), 22)
        self.assertEqual(len(D.SCHEMA.keys), 17)
        self.assertEqual(D.SCHEMA.bits, 3)
        self.assertEqual(D.EXPECTED, {"observations": 132, "queries": 108})
        self.assertEqual(2 * len(D.ARMS) * len(D.events(0)), 132)
        self.assertEqual(2 * len(D.ARMS) * len(D.CHECKS) * len(D.queries()), 108)

    def test_gold_query_feasibility(self):
        for lineage in (0, 1):
            for tick in D.CHECKS:
                for key, at in D.queries():
                    candidates = [v for t, k, v in D.events(lineage) if k == key and t <= tick
                                  and (at is None or t <= at)]
                    self.assertTrue(candidates)
                    D.SCHEMA.encode(key, candidates[-1])

    def test_fixed_complementary_assignments(self):
        a, b = D.events(0), D.events(1)
        self.assertEqual(a[:12], b[:12])
        for i in (12, 13, 14, 15, 16, 17, 19, 20):
            self.assertNotEqual(a[i][2], b[i][2])
        self.assertEqual(a[15][2], a[20][2])
        self.assertEqual(sum(k.subject == "box" for _, k, _ in a), 1)

    def test_configuration_and_roundtrip(self):
        for arm in D.ARMS:
            memory = D.D.Memory(D.configuration(arm))
            checkpoint = memory.checkpoint()
            self.assertLessEqual(len(checkpoint), 16384)
            self.assertEqual(D.D.Memory.restore(checkpoint).checkpoint(), checkpoint)
        self.assertEqual(D.configuration("bank")["dimension"], 128)
        self.assertFalse(D.configuration("no_writes_bank")["learning"])
        with self.assertRaises(ValueError):
            D.configuration("extra")

    def test_exact_zero_mean_and_band(self):
        state = D.C.initial(128, 75, 4)
        self.assertEqual(D.mean(state, 0), Fraction(63, 128))
        self.assertEqual(D.truth_margin(D.mean(state, 0), True), Fraction(-1, 128))
        self.assertEqual(D.truth_margin(D.mean(state, 0), False), Fraction(-1, 128))
        self.assertEqual(D.M.classify(4096, 8192), None)
        self.assertEqual(D.M.classify(3968, 8192), None)
        self.assertIs(D.M.classify(4097, 8192), True)
        self.assertIs(D.M.classify(3967, 8192), False)

    def test_planted_positive_and_negative_margins(self):
        state = D.C.initial(128, 75, 4)
        cue = D.C.cue_for(state, 0)
        for target in (True, False):
            values = tuple(s * (20000 if target else -20000) for s in cue)
            planted = D.C.State(values, 75, 4, bytes(10))
            self.assertGreater(D.truth_margin(D.mean(planted, 0), target), 0)
            self.assertLess(D.truth_margin(D.mean(planted, 0), not target), 0)

    def test_disjoint_drift_zero(self):
        state = D.C.initial(128, 75, 4)
        cue = D.C.cue_for(state, 0)
        values = tuple(1000 if not x else 0 for x in cue)
        other = D.C.State(values, 75, 4, bytes(10))
        self.assertEqual(D.mean(other, 0), D.mean(state, 0))
        self.assertEqual(D.displacement(state, other, 0), 0)

    def test_drift_bound_and_overlap_detector(self):
        state = D.C.initial(128, 75, 4)
        values = tuple(s * 10000 for s in D.C.cue_for(state, 1))
        after = D.C.State(values, 75, 4, bytes(10))
        affected = 0
        for atom in range(75):
            delta = abs(D.mean(after, atom) - D.mean(state, atom))
            self.assertLessEqual(delta, D.displacement(state, after, atom))
            affected += delta > 0
        self.assertGreater(affected, 1)

    def test_read_observer_delegates_once(self):
        state = D.C.initial(128, 75, 4)
        readout = D.M.Readout(None, 4032, 8192, "fake")
        rows, token = [], object()
        with patch.object(D.C, "read", return_value=readout) as call:
            with D.observe_calls(rows.append):
                self.assertIs(D.C.read(state, 0, token), readout)
            call.assert_called_once_with(state, 0, token)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["sample_minus_mean"], [0, 1])

    def test_write_observer_delegates_once(self):
        state = D.C.initial(128, 75, 4)
        result = D.C.Observation(state, "acquire", None, 2, 8, 8, 0, 0, False,
                                 123, 456, 78)
        rows, read_tape, training = [], object(), object()
        with patch.object(D.C, "observe", return_value=result) as call:
            with D.observe_calls(rows.append):
                self.assertIs(D.C.observe(state, 0, True, read_tape, training, learning=False), result)
            call.assert_called_once_with(state, 0, True, read_tape, training, learning=False)
        self.assertEqual(rows[0]["rounds"], 2)
        self.assertEqual(rows[0]["endpoint_samples"], 123)
        self.assertEqual(rows[0]["signed_drift"], [0, 1])

    def test_observer_restores_on_exception(self):
        original = D.C.read
        with self.assertRaises(RuntimeError):
            with D.observe_calls(lambda _: None):
                raise RuntimeError("planted")
        self.assertIs(D.C.read, original)

    def test_unavailable_history_not_margin_failure(self):
        memory = D.D.Memory(D.configuration("bank"))
        result = D.query_diagnosis(memory, D.S.Key("alix", "at"), 13, "atrium", None, [])
        self.assertEqual(result["category"], "history_unavailable")

    def test_unknown_address_not_margin_failure(self):
        memory = D.D.Memory(D.configuration("no_writes_bank"))
        result = D.query_diagnosis(memory, D.S.Key("box", "at"), None, "atrium", None, [])
        self.assertEqual(result["category"], "unknown_address")
        self.assertEqual(D.known_targets(memory, D.events(0)), {})

    def test_strict_parser_is_original(self):
        self.assertIs(P.parse_answer, P.P.parse_answer)
        for raw in ('["get","box","at",null]', '["get","box","at","",null]',
                    '```["get",["ref","box",null]]```',
                    '["get",["ref","box",23]]', '["get",["ref","absent",null]]',
                    '["get",["ref","box",true]]'):
            with self.assertRaises(ValueError):
                P.parse_answer(raw, 22, D.SCHEMA)

    def test_prompt_fixtures_census_and_semantics(self):
        rows = P.query_fixtures(D.SCHEMA)
        self.assertEqual(len(rows), 24)
        self.assertEqual(len({r["id"] for r in rows}), 24)
        for row in rows:
            answer = P.parse_answer(D.S.canonical(row["expected"]).decode(), 22, D.SCHEMA)
            self.assertEqual(answer["op"], "query")
            self.assertEqual(answer["value"]["ref"]["at"], row["expected"][1][2])
            self.assertNotIn("expected", P.messages(row["context"])[1]["content"])
        self.assertNotEqual(P.SYSTEM, P.P.SYSTEM)

    def test_prompt_preparation_fake_tokenizer(self):
        class Tokenizer:
            chat_template = "qualified"
            eos_token_id = P.P.EOS
            bos_token_id = None
            def encode(self, text, add_special_tokens=False):
                return list(range(100))
            def apply_chat_template(self, chat, tokenize, **_):
                return (list(range(100)) if tokenize else
                    "".join("<|im_start|>" + m["role"] + "\n" + m["content"] + "<|im_end|>\n"
                            for m in chat) + "<|im_start|>assistant\n")
        raw = P.query_fixtures(D.SCHEMA)[0]["context"]
        text, ids = P.prepare(Tokenizer(), raw, "qualified")
        self.assertIn(P.SYSTEM, text)
        self.assertEqual(len(ids), 100)
        with self.assertRaises(ValueError):
            P.prepare(Tokenizer(), raw, "wrong")


if __name__ == "__main__":
    unittest.main()
