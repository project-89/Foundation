"""Planted/fake source checks; no sampler, training or model calls."""
from fractions import Fraction
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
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


class CustodyTests(unittest.TestCase):
    @staticmethod
    def fake_tape(tapes, size):
        # Deliberate fixture: no call to secrets, SHAKE, endpoint or training.
        tapes.nonce = bytes(32)
        tapes.counter += 1
        tapes.bytes += size
        tapes.chain = bytes([7]) * 32
        return b"fixture"

    def test_partial_operation_retains_generated_tape_and_cost(self):
        rows, failures, cost = [], [], D.D.costs()
        writer = SimpleNamespace(emit=rows.append)
        memory = SimpleNamespace(checkpoint=lambda: b"after")
        tapes = D.AuditedTapes(rows.append)
        with patch.object(D.D.Tapes, "tape", self.fake_tape) as _:
            with self.assertRaisesRegex(ValueError, "delegation"):
                with D.pending_operation(writer, "op", memory, b"before", tapes, cost, failures):
                    tapes.tape(9)
                    cost["endpoint_samples"] = 17
                    raise ValueError("delegation")
        self.assertEqual([r["kind"] for r in rows], ["started", "tape_generated", "interrupted"])
        self.assertEqual(failures[0]["tapes"]["bytes"], 9)
        self.assertEqual(failures[0]["observed_partial_cost"]["endpoint_samples"], 17)
        self.assertFalse(failures[0]["complete_cost_known"])
        self.assertIsNone(failures[0]["unmeasured_consumption"])
        self.assertEqual(failures[0]["checkpoint_hex_available"], b"after".hex())

    def test_trace_error_preserves_generated_not_consumed_tape(self):
        rows, failures, cost = [], [], D.D.costs()
        def emit(row):
            if row["kind"] == "tape_generated":
                raise OSError("trace")
            rows.append(row)
        writer = SimpleNamespace(emit=emit)
        tapes = D.AuditedTapes(emit)
        with patch.object(D.D.Tapes, "tape", self.fake_tape):
            with self.assertRaisesRegex(OSError, "trace"):
                with D.pending_operation(writer, "op", SimpleNamespace(checkpoint=lambda: b"x"),
                                         b"x", tapes, cost, failures):
                    tapes.tape(9)
                    self.fail("generation's trace failure must interrupt before consumption")
        self.assertEqual(failures[0]["tapes"]["tapes"], 1)
        self.assertEqual(failures[0]["observed_partial_cost"]["endpoint_samples"], 0)
        self.assertTrue(failures[0]["generated_bytes_are_not_consumption"])
        self.assertFalse(failures[0]["complete_cost_known"])

    def test_failed_checkpoint_and_failure_record_keep_primary(self):
        failures, stderr = [], io.StringIO()
        writer = SimpleNamespace(emit=lambda row: (_ for _ in ()).throw(OSError("storage")))
        memory = SimpleNamespace(checkpoint=lambda: (_ for _ in ()).throw(ValueError("checkpoint")))
        with redirect_stderr(stderr):
            with self.assertRaisesRegex(OSError, "storage"):
                with D.pending_operation(writer, "op", memory, b"before", D.D.Tapes(), D.D.costs(), failures):
                    self.fail("started write failed before delegation")
        self.assertIsNone(failures[0]["checkpoint_hex_available"])
        self.assertEqual(len(failures[0]["audit_errors"]), 2)
        row = json.loads(stderr.getvalue())
        self.assertEqual(row["primary_error"], "OSError: storage")
        self.assertFalse(row["complete_cost_known"])

    def test_ordinary_operation_no_fabricated_failure(self):
        rows, failures = [], []
        writer = SimpleNamespace(emit=rows.append)
        with D.pending_operation(writer, "op", SimpleNamespace(checkpoint=lambda: b"x"),
                                 b"x", D.D.Tapes(), D.D.costs(), failures):
            writer.emit({"kind": "complete", "id": "op"})
        self.assertEqual([r["kind"] for r in rows], ["started", "complete"])
        self.assertEqual(failures, [])

    @staticmethod
    def summary(errors):
        return {"errors": errors, "counts": {"observations": 0, "queries": 0},
                "expected": D.EXPECTED, "failed_operations": []}

    def test_actual_writer_close_summary_manifest_errors_preserve_primary(self):
        for phase in ("close", "summary.json", "manifest.json"):
            with self.subTest(phase=phase), TemporaryDirectory() as tmp:
                writer = D.Writer(Path(tmp) / "output")
                stream, stderr = writer.stream, io.StringIO()
                original_open = Path.open
                def opening(path, *args, **kwargs):
                    if path.name == phase:
                        raise OSError(phase)
                    return original_open(path, *args, **kwargs)
                if phase == "close":
                    writer.stream = SimpleNamespace(close=lambda: (_ for _ in ()).throw(OSError("close")))
                try:
                    with patch.object(Path, "open", opening), redirect_stderr(stderr):
                        with self.assertRaisesRegex(ValueError, "primary"):
                            try:
                                raise ValueError("primary")
                            except ValueError:
                                D.finish_safely(writer, self.summary(["ValueError: primary"]))
                                raise
                    row = json.loads(stderr.getvalue())
                    self.assertEqual(row["primary_errors"], ["ValueError: primary"])
                    self.assertEqual(row["finalization_errors"], ["OSError: " + phase])
                    self.assertFalse(row["sealed"])
                finally:
                    stream.close()

    def test_terminal_failure_without_primary_fails_execution(self):
        writer = SimpleNamespace(finish=lambda _: (_ for _ in ()).throw(OSError("seal")))
        with redirect_stderr(io.StringIO()), self.assertRaisesRegex(OSError, "seal"):
            D.finish_safely(writer, self.summary([]))
        with patch.object(D.sys, "stderr", SimpleNamespace(write=lambda _: (_ for _ in ()).throw(OSError()))):
            self.assertFalse(D.native_fallback({"kind": "test"}))

    def test_exclusive_writer_and_successful_manifest(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "output"
            writer = D.Writer(root)
            writer.emit({"kind": "fixture"})
            D.finish_safely(writer, self.summary([]))
            inventory = json.loads((root / "manifest.json").read_text())
            self.assertEqual(set(inventory), {"rows.jsonl", "summary.json"})
            for name, meta in inventory.items():
                self.assertEqual(meta["sha256"], D.sha256((root / name).read_bytes()).hexdigest())
            with self.assertRaises(FileExistsError):
                D.Writer(root)

    def test_full_driver_fake_memories_fixed_completion_census(self):
        # Actual driver seams with exact KV fakes for all three arms. This is
        # plumbing, not a bank result. No sampler/model/subprocess/filesystem.
        real_memory = D.D.Memory
        def fake_memory(_configuration):
            memory = real_memory(D.S.config("kv", D.SCHEMA))
            memory.bank = D.C.initial(128, 75, 4)
            return memory
        fake_memory.restore = real_memory.restore
        rows, summaries = [], []
        writer = SimpleNamespace(emit=rows.append, finish=summaries.append)
        with patch.object(D.D, "Memory", fake_memory), patch.object(D, "Writer", return_value=writer), \
             patch.object(D.subprocess, "check_output", side_effect=["codex/run-fake", b""]), \
             patch.object(D.shutil, "disk_usage", return_value=SimpleNamespace(free=21*1024**3)), \
             patch.object(D, "state_audit", return_value=None), \
             patch.object(D, "query_diagnosis", return_value={"category": "correct"}), \
             redirect_stdout(io.StringIO()):
            D.main()
        self.assertEqual(len(summaries), 1)
        self.assertEqual(summaries[0]["counts"], D.EXPECTED)
        self.assertEqual(summaries[0]["failed_operations"], [])
        self.assertEqual(sum(r["kind"] == "started" for r in rows), 240)
        self.assertEqual(sum(r["kind"] == "complete" for r in rows), 240)
        self.assertEqual(len({r["id"] for r in rows if r["kind"] == "complete"}), 240)
        self.assertFalse(any(r["kind"] in ("tape_generated", "bit_write", "bit_read") for r in rows))


if __name__ == "__main__":
    unittest.main()
