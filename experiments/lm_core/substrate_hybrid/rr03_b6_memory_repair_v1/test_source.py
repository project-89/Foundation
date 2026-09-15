"""Source qualification: planted/fake transitions only, no stochastic samples."""
import ast
from collections import Counter
from contextlib import redirect_stdout, redirect_stderr
import io
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from . import repair as P, experiment as E
from experiments.lm_core.substrate_hybrid.rr03_b5_clean_memory_v1 import test_source as OLD


class RepairTests(unittest.TestCase):
    def test_threshold_edges_and_types(self):
        for target, low, high in ((True, 4224, 4225), (False, 3840, 3839)):
            self.assertFalse(P.confident(low, 8192, target))
            self.assertTrue(P.confident(high, 8192, target))
        for args in ((True, 8192, True), (1, 8191, False), (8193, 8192, True), (1, 8192, 1)):
            with self.assertRaises(ValueError):
                P.confident(*args)

    def run_policy(self, counts, known=False, target=True):
        state = P.C.initial(128, 75, 4)
        if known:
            state = P.C.State(state.values, 75, 4, bytes([1]) + bytes(9))
        readings = iter(counts)
        rows = []

        def read(current, atom, tape):
            count = next(readings)
            return P.M.Readout(P.M.classify(count, 8192) if current.known(atom) else None,
                              count, 8192, "planted")

        def write(values, cue, observed, tapes, enabled):
            after = tuple(v + (100 if observed else -100) * sign if enabled else v
                          for v, sign in zip(values, cue, strict=True))
            return P.B.WriteResult(after, 4, 4, 4 if enabled else 0, 0, 4 * 2 * P.R.TRIALS)

        with patch.object(P.R, "checked_tape"), patch.object(P.C, "read", side_effect=read) as rd, \
             patch.object(P.B, "write", side_effect=write) as wr:
            result = P.checked_observe(state, 0, target, b"fake", ((b"fake",)*4,)*8,
                extra_read=lambda: b"extra", emit=rows.append)
        return result, rows, rd.call_count, wr.call_count

    def test_unknown_must_train_even_confident(self):
        result, rows, reads, writes = self.run_policy([4500, 4500])
        self.assertEqual((result.rounds, reads, writes), (2, 2, 2))
        self.assertFalse(rows[0]["stop"])
        self.assertTrue(result.state.known(0))

    def test_known_confident_skips_with_paid_read(self):
        result, rows, reads, writes = self.run_policy([4500], known=True)
        self.assertEqual((result.rounds, reads, writes), (0, 1, 0))
        self.assertEqual(result.endpoint_samples, 8192)
        self.assertEqual(result.used_training_bytes, 0)
        self.assertEqual(result.provided_training_bytes, 8 * 4 * P.R.TRAIN_BYTES)

    def test_every_even_stop_and_exhaustion(self):
        for rounds in (2, 4, 6, 8):
            for target in (True, False):
                result, rows, reads, writes = self.run_policy(
                    [4032] * (rounds//2) + [4500 if target else 3500], target=target)
                self.assertEqual((result.rounds, reads, writes), (rounds, 1 + rounds//2, rounds))
                self.assertEqual([r["rounds"] for r in rows], list(range(0, rounds + 1, 2)))
                self.assertFalse(rows[-1]["exhausted"])
        result, rows, reads, writes = self.run_policy([4032] * 5)
        self.assertEqual((result.rounds, reads, writes), (8, 5, 8))
        self.assertTrue(rows[-1]["exhausted"])
        self.assertFalse(rows[-1]["stop"])

    def test_known_weak_agreement_does_not_skip(self):
        result, _, _, _ = self.run_policy([4100, 4500], known=True)
        self.assertEqual(result.mode, "agree")
        self.assertEqual(result.rounds, 2)

    def test_known_revision_and_reacquisition(self):
        for first, mode in ((3500, "revise"), (4032, "reacquire")):
            result, _, _, _ = self.run_policy([first, 4500], known=True)
            self.assertEqual(result.mode, mode)
            self.assertEqual(result.rounds, 2)

    def test_costs_include_feedback_and_envelope(self):
        result, _, reads, writes = self.run_policy([4032, 4032, 4500])
        self.assertEqual(result.endpoint_samples, reads * 8192 + writes * 4 * 2 * P.R.TRIALS)
        self.assertEqual(result.proposals, writes * 4)
        self.assertEqual(result.changed_coordinates, writes * 4)
        self.assertEqual(result.used_training_bytes, writes * 4 * P.R.TRAIN_BYTES)
        self.assertEqual(result.provided_training_bytes, 8 * 4 * P.R.TRAIN_BYTES)

    def test_malformed_envelopes_rejected_before_read(self):
        state = P.C.initial(128, 75, 4)
        with patch.object(P.R, "checked_tape"), patch.object(P.C, "read") as rd:
            for training in ((), [], ((b"f",)*4,)*7, ((b"f",)*3,)*8):
                with self.assertRaises(ValueError):
                    P.checked_observe(state, 0, True, b"f", training,
                        extra_read=lambda: b"f", emit=lambda _: None)
            rd.assert_not_called()

    def test_partition_support_and_remaining_overlap(self):
        state = P.C.initial(128, 75, 4)
        cues = [dict(P.B.active_cue(P.partitioned_cue(state, a), 128)) for a in range(75)]
        for a, cue in enumerate(cues):
            self.assertEqual(len(cue), 4)
            self.assertTrue(all(i < 88 if a < 51 else i >= 88 for i in cue))
        self.assertTrue(all(not set(cues[a]) & set(cues[b]) for a in range(51) for b in range(51, 75)))
        self.assertTrue(any(set(cues[a]) & set(cues[b]) for a in range(51) for b in range(a+1, 51)))
        self.assertTrue(any(set(cues[a]) & set(cues[b]) for a in range(51, 75) for b in range(a+1, 75)))
        with self.assertRaises(ValueError):
            P.partitioned_cue(P.C.initial(64, 75, 4), 0)

    def test_partition_planted_history_changes_no_current_mean(self):
        state = P.C.initial(128, 75, 4)
        other = P.C.State(tuple(0 if i < 88 else 20000 for i in range(128)), 75, 4, bytes(10))
        with patch.object(P.C, "cue_for", P.partitioned_cue):
            self.assertTrue(all(P.G.mean(state, a) == P.G.mean(other, a) for a in range(51)))

    def test_wrapper_roundtrip_and_budget(self):
        for arm in P.ARMS:
            obj = P.Memory(arm)
            raw = obj.checkpoint()
            self.assertEqual(len(raw), len(obj.inner.checkpoint()) + 7)
            self.assertLessEqual(len(raw), 16384)
            restored = P.Memory.restore(raw)
            self.assertEqual(restored.arm, arm)
            self.assertEqual(restored.checkpoint(), raw)
        with self.assertRaises(ValueError):
            P.Memory("other")

    def test_wrapper_corruption_and_wrong_config(self):
        raw = P.Memory("baseline").checkpoint()
        bad = (b"", raw[:-1], raw + b"x", b"XXXXXX" + raw[6:], raw[:6] + b"\xff" + raw[7:],
               raw[:6] + bytes([4]) + raw[7:], bytearray(raw))
        for data in bad:
            with self.assertRaises(ValueError):
                P.Memory.restore(data)

    def test_scope_baseline_identity_and_restoration(self):
        cue, observe, read = P.C.cue_for, P.C.observe, P.C.read
        memory = P.Memory("baseline")
        self.assertIs(P.BASE_OBSERVE, observe)
        with memory.scope(P.D.Tapes(), lambda _: None):
            self.assertIs(P.C.cue_for, P.BASE_CUE)
            with self.assertRaises(RuntimeError):
                with memory.scope(P.D.Tapes(), lambda _: None):
                    pass
        self.assertIs(P.C.cue_for, cue)
        self.assertIs(P.C.observe, observe)
        self.assertIs(P.C.read, read)
        self.assertFalse(P._active)
        with self.assertRaisesRegex(ValueError, "planted"):
            with P.Memory("combined").scope(P.D.Tapes(), lambda _: None):
                raise ValueError("planted")
        self.assertIs(P.C.cue_for, cue)
        self.assertFalse(P._active)

    def test_baseline_delegates_exact_original_once(self):
        state = P.C.initial(128, 75, 4)
        result = P.C.Observation(state, "acquire", None, 2, 8, 8, 0, 0, False, 1, 2, 3)
        with patch.object(P, "BASE_OBSERVE", return_value=result) as delegate:
            with P.Memory("baseline").scope(P.D.Tapes(), lambda _: None):
                self.assertIs(P.C.observe(state, 0, True, b"r", b"t"), result)
            delegate.assert_called_once_with(state, 0, True, b"r", b"t", learning=True)

    def test_learner_has_no_mean_or_evaluator_access(self):
        tree = ast.parse(Path(P.__file__).read_text())
        function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "checked_observe")
        names = {n.attr for n in ast.walk(function) if isinstance(n, ast.Attribute)}
        self.assertFalse(names & {"mean", "truth_margin", "state_audit", "events", "query_diagnosis"})

    def test_all_bank_paths_planted_wiring_checkpoint_and_cost(self):
        key, code = P.S.Key("alix", "at"), 5  # court's public code
        for arm in P.ARMS[:-1]:
            obj, rows = P.Memory(arm), []
            tapes = SimpleNamespace(read=lambda: b"fake", training=lambda _: ((b"fake",)*4,)*8)
            def read(state, atom, tape):
                target = bool(code >> (atom % 3) & 1)
                return P.M.Readout(target if state.known(atom) else None,
                                  4500 if target else 3500, 8192, "planted")
            def write(values, cue, observed, innovation, enabled):
                after = tuple(v + s * (100 if observed else -100) for v, s in zip(values, cue, strict=True))
                return P.B.WriteResult(after, 4, 4, 4, 0, 4 * 2 * P.R.TRIALS)
            cost = P.D.costs()
            with patch.object(P.R, "checked_tape"), patch.object(P.C, "read", side_effect=read), \
                 patch.object(P.B, "write", side_effect=write):
                with obj.scope(tapes, rows.append) as inner:
                    inner.observe(key, "court", 13, tapes=tapes, audit=cost)
            expected_reads = 12 if arm in ("checked", "combined") else 6
            self.assertEqual(sum(r["kind"] == "bit_read" for r in rows), expected_reads)
            self.assertEqual(sum(r["kind"] == "bit_write" for r in rows), 6)
            self.assertEqual(cost["endpoint_samples"], expected_reads*8192 + 12*4*2*P.R.TRIALS)
            self.assertEqual(cost["proposals"], 48)
            self.assertEqual(cost["provided_training_bytes"], 6*8*4*P.R.TRAIN_BYTES)
            self.assertEqual(cost["used_training_bytes"], 6*2*4*P.R.TRAIN_BYTES)
            self.assertEqual(P.Memory.restore(obj.checkpoint()).checkpoint(), obj.checkpoint())
            self.assertEqual(obj.inner.slots[0], (0, 13))
            self.assertTrue(all(obj.inner.bank.known(a) for a in (0,1,2,51,52,53)))


class DriverTests(unittest.TestCase):
    def test_exact_frozen_census(self):
        ids = [E.identity(l, a, t, k, key, at) for l in (0, 1) for a in P.ARMS
               for t, k, key, at, _, _ in E.operations(l)]
        self.assertEqual(len(ids), 520)
        self.assertEqual(len(set(ids)), 520)
        for l in (0, 1):
            ops = list(E.operations(l))
            self.assertEqual(Counter(o[1] for o in ops), {"observe": 24, "query": 28})
            self.assertEqual(Counter(o[5] for o in ops if o[1] == "query"),
                             {"immediate": 4, "protected": 4, "current": 16, "historical": 4})
            self.assertEqual(sum(key.subject == "box" for _, key, _ in E.events(l)), 1)
            self.assertNotEqual(E.events(l)[12:17], P.G.events(l)[12:17])
            for tick, kind, key, at, _, _ in ops:
                if kind == "query":
                    gold = [v for t, k, v in E.events(l) if k == key and t <= tick and (at is None or t <= at)]
                    self.assertTrue(gold)
                    P.G.SCHEMA.encode(key, gold[-1])

    class FakeMemory(P.Memory):
        def __init__(self, arm):
            self.arm = arm
            self.inner = P.D.Memory(P.G.configuration("kv"))

        @classmethod
        def restore(cls, data):
            obj = cls(P.ARMS[data[6]])
            obj.inner = P.D.Memory.restore(data[7:])
            return obj

    def test_full_driver_with_exact_memory_fakes_only(self):
        rows, sealed = [], []
        writer = SimpleNamespace(emit=rows.append, finish=sealed.append)
        with patch.object(P, "Memory", self.FakeMemory), \
             patch.object(P.D.Tapes, "tape", side_effect=AssertionError("no tapes in fake driver")), \
             patch.object(E.shutil, "disk_usage", return_value=SimpleNamespace(free=100*1024**3)), \
             redirect_stdout(io.StringIO()):
            E.execute(writer)
        self.assertEqual(sealed[0]["counts"], E.EXPECTED)
        self.assertEqual(sealed[0]["errors"], [])
        self.assertEqual(len([r for r in rows if r["kind"] == "complete"]), 520)
        for arm in P.ARMS:
            self.assertEqual(sealed[0]["arms"][arm]["correct"], 56)
            self.assertEqual(sealed[0]["arms"][arm]["costs"]["observations"], 48)

    def test_complete_write_failure_retains_partial_custody(self):
        rows, sealed = [], []
        def emit(row):
            if row["kind"] == "complete":
                raise OSError("complete write")
            rows.append(row)
        with patch.object(P, "Memory", self.FakeMemory), \
             patch.object(E.shutil, "disk_usage", return_value=SimpleNamespace(free=100*1024**3)), \
             redirect_stdout(io.StringIO()), self.assertRaisesRegex(OSError, "complete write"):
            E.execute(SimpleNamespace(emit=emit, finish=sealed.append))
        self.assertEqual(sealed[0]["counts"], {"observations": 0, "queries": 0})
        failure = sealed[0]["failed_operations"][0]
        self.assertEqual(failure["observed_partial_cost"]["observations"], 1)
        self.assertFalse(failure["complete_cost_known"])
        self.assertIsNone(failure["unmeasured_consumption"])

    def test_wall_or_disk_stop_keeps_fixed_denominators(self):
        sealed = []
        with patch.object(E.shutil, "disk_usage", return_value=SimpleNamespace(free=0)), \
             self.assertRaisesRegex(RuntimeError, "wall/disk"):
            E.execute(SimpleNamespace(emit=lambda _: None, finish=sealed.append))
        self.assertEqual(sealed[0]["expected"], E.EXPECTED)
        self.assertEqual(sealed[0]["counts"], {"observations": 0, "queries": 0})

    def test_schema_value_time_rejections(self):
        memory = P.Memory("kv").inner
        memory.observe(P.S.Key("alix", "at"), "court", 13)
        for key, value, tick in ((P.S.Key("missing", "at"), "court", 14),
                (P.S.Key("alix", "at"), "missing", 14), (P.S.Key("alix", "at"), "bay", 13)):
            before = memory.checkpoint()
            with self.assertRaises(ValueError):
                memory.observe(key, value, tick)
            self.assertEqual(memory.checkpoint(), before)


# The unchanged qualified failure/finalization corpus remains in the source gate.
CustodyTests = OLD.CustodyTests


if __name__ == "__main__":
    unittest.main()
