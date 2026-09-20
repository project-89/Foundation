"""Planted B13 fixtures only. No evaluation lineage, SH06 sampling or compiler."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from . import learner as L, controls as C, experiment as E, formal_check as Q


def dense_cues():
    return (F(1, 4),) * 16, (F(-1, 4),) * 4 + (F(1, 4),) * 12


def hostile_census():
    c, d = dense_cues()
    aliases, alias_trace = L.propose(L.zeros(), c, [c], 7, L.Meter(), "projected")
    near = (c[0] + F(1, 256),) + c[1:]
    low, low_trace = L.propose(L.zeros(), c, [near], 7, L.Meter(), "projected")
    boundary = ((F(32),) + (F(-32),) * 15,) * 3
    capped, cap_trace = L.propose(boundary, c, [], 7, L.Meter(), "projected")
    m = L.Memory()
    m.keys = list(range(8))  # Explicit planted capacity prestate; not an acquired trajectory.
    old = m.current
    over = m.observe(8, 7, 1)
    tests = {"alias_refused": aliases is None and alias_trace["energy"] == [0, 1],
             "self_protection_refused": aliases is None,
             "below_floor_refused": low is None and low_trace["refusal"] == "innovation_floor",
             "coordinate_bound_refused": capped is None and cap_trace["refusal"] == "coordinate_bound",
             "ninth_key_refused": not over["current"]["admitted"] and m.current == old,
             "ninth_key_history_independent": over["history"]["admitted"] and m.read(8, 1)[0] == 7,
             "unknown_key": m.read(8)[0] is None}
    for name, call in (("fraction_bits", lambda: L.Meter().mul(F(2**127), F(2))),
                       ("operation_budget", lambda: L.Meter(0).dot(c, d)),
                       ("workspace_budget", lambda: L.Meter().reserve(121))):
        try:
            call()
        except L.Refusal:
            tests[name] = True
        else:
            tests[name] = False
    expired = L.Memory()
    expired.observe(0, 3, 1); expired.observe(0, 4, 5)
    tests["expired_history"] = expired.read(0, 1)[0] is None
    try:
        L.Memory.restore(expired.checkpoint() + b" ")
    except ValueError:
        tests["noncanonical_checkpoint"] = True
    else:
        tests["noncanonical_checkpoint"] = False
    if not all(tests.values()):
        raise AssertionError(tests)
    return {"checks": tests, "capacity_prestate": "constructed metadata boundary, not eight successful acquisitions",
            "scope": "planted boundary correctness, not competence", "alias_certificate": alias_trace,
            "below_floor_certificate": low_trace, "bound_certificate": cap_trace}


class Planted(unittest.TestCase):
    def test_hostile_boundaries(self):
        self.assertTrue(all(hostile_census()["checks"].values()))

    def test_nonorthogonal_exact_correction(self):
        c, d = dense_cues()
        a, _ = L.propose(L.zeros(), c, [], 5, L.Meter(), "projected")
        b, trace = L.propose(a, d, [c], 2, L.Meter(), "projected")
        self.assertEqual(L.Meter().dot(c, d), F(1, 2))
        for bit in range(3):
            self.assertEqual(L.Meter().dot(b[bit], c), F(1 if 5 >> bit & 1 else -1))
            self.assertEqual(L.Meter().dot(b[bit], d), F(1 if 2 >> bit & 1 else -1))
        self.assertEqual(trace["protected_dots"], [[0, 1]])
        self.assertTrue(trace["coordinate_bound_passed"])
        self.assertTrue(trace["triangle_and_gain_are_diagnostics_not_extra_admission_gates"])
        self.assertEqual(len(trace["coordinate_headroom"]), 3)
        self.assertEqual(len(trace["gains"]), 3)

    def test_revisions_exclude_old_target(self):
        c, d = dense_cues()
        a, _ = L.propose(L.zeros(), c, [], 7, L.Meter(), "projected")
        b, _ = L.propose(a, d, [c], 7, L.Meter(), "projected")
        revised, _ = L.propose(b, c, [d], 0, L.Meter(), "projected")
        self.assertTrue(all(L.Meter().dot(w, c) == -1 and L.Meter().dot(w, d) == 1 for w in revised))

    def test_dependent_protected_basis_is_not_original_cues(self):
        c, d = dense_cues()
        _, trace = L.propose(L.zeros(), d, [c, c], 7, L.Meter(), "projected")
        self.assertEqual(len(trace["basis"]), 1)
        self.assertEqual(trace["protected_dots"], [[0, 1], [0, 1]])

    def test_projection_certificate_is_load_bearing(self):
        c, d = dense_cues()
        meter = L.Meter()
        real = meter.dot
        def corrupt(a, b):
            value = real(a, b)
            return value + 1 if tuple(a) == c and tuple(b) == d else value
        # The general certificate consumer must reject a corrupted target dot.
        with patch.object(meter, "dot", side_effect=corrupt):
            with self.assertRaises(L.CertificateError):
                L.propose(L.zeros(), c, [d], 7, meter, "projected")

    def test_unprotected_delta_can_destroy_old_competence(self):
        c, d = dense_cues()
        a, _ = L.propose(L.zeros(), c, [], 7, L.Meter(), "delta")
        b, _ = L.propose(a, d, [c], 0, L.Meter(), "delta")
        self.assertEqual(L.Meter().dot(b[0], d), -1)
        self.assertLess(L.Meter().dot(b[0], c), F(1, 2))
        class ForbiddenGeometry:
            def __iter__(self):
                raise AssertionError("delta inspected irrelevant protected geometry")
        clean, _ = L.propose(a, d, [], 0, L.Meter(), "delta")
        untouched, _ = L.propose(a, d, ForbiddenGeometry(), 0, L.Meter(), "delta")
        self.assertEqual(untouched, clean)

    def test_protection_does_not_make_wrong_answers_true(self):
        c, d = dense_cues()
        wrong, _ = L.propose(L.zeros(), c, [], 0, L.Meter(), "projected")
        after, _ = L.propose(wrong, d, [c], 7, L.Meter(), "projected")
        self.assertEqual(L.Meter().dot(after[0], c), -1)

    def test_costs_include_discarded_candidates(self):
        c, _ = dense_cues()
        meter = L.Meter()
        result, _ = L.propose(((F(32),) + (F(-32),)*15,)*3, c, [], 7, meter, "projected")
        self.assertIsNone(result)
        self.assertGreater(meter.operations, 100)
        self.assertLessEqual(meter.peak_slots_bound, L.SLOT_LIMIT)
        division = L.Meter()
        self.assertEqual(division.div(F(1), F(1)), 1)
        self.assertEqual(division.operations, 2)  # Denominator comparison and division.
        cancellation, trace = L.propose(((F(32),) * 16,) * 3, c, [], 7, L.Meter(), "projected")
        self.assertIsNotNone(cancellation)
        self.assertTrue(trace["coordinate_bound_passed"])
        self.assertFalse(any(p for row in trace["triangle_headroom_premises"] for p in row))

    def test_budget_does_not_reset_after_refusal(self):
        meter = L.Meter(1)
        meter.add(F(1), F(1))
        for _ in range(2):
            with self.assertRaisesRegex(L.Refusal, "rational_operations"):
                meter.add(F(1), F(1))
        self.assertEqual(meter.operations, 1)

    def test_repeated_key_and_attempted_time_history(self):
        m = L.Memory()
        m.observe(0, 7, 1)
        old_current = m.current
        m.observe(0, 7, 2)
        self.assertEqual(m.current, old_current)
        m.observe(0, 0, 5)
        self.assertEqual(m.read(0)[0], 0)
        self.assertIsNone(m.read(0, 1)[0])
        self.assertEqual(m.read(0, 2)[0], 7)
        self.assertEqual(m.read(0, 5)[0], 0)

    def test_gap_expires_all_tags(self):
        m = L.Memory()
        m.observe(0, 1, 1); m.observe(0, 2, 2); m.observe(0, 3, 10)
        self.assertEqual(sum(tag is not None for tag in m.tags), 1)
        self.assertEqual(m.read(0, 10)[0], 3)

    def test_current_history_commits_are_independent(self):
        m = L.Memory(); m.keys = list(range(8))
        before = m.current
        result = m.observe(8, 4, 1)
        self.assertFalse(result["current"]["admitted"])
        self.assertTrue(result["history"]["admitted"])
        self.assertEqual(m.current, before)
        self.assertEqual(m.clock, 1)

    def test_zero_write_keeps_no_answer_metadata(self):
        m = L.Memory("zero")
        result = m.observe(0, 7, 1)
        self.assertFalse(result["current"]["admitted"])
        self.assertGreater(result["cost"]["rational_operations"], 100)
        self.assertEqual((m.keys, m.tags, m.current), ([], [None]*4, L.zeros()))
        self.assertIsNone(m.read(0)[0])

    def test_reset_clears_every_mutable_field(self):
        m = L.Memory("reset")
        m.observe(0, 7, 1); m.reset()
        self.assertEqual(m.checkpoint(), L.Memory("reset").checkpoint())

    def test_mismatch_is_causal_xor_not_evaluator_access(self):
        m = L.Memory("mismatch")
        m.observe(0, 2, 1)
        self.assertEqual(m.read(0)[0], 3)

    def test_reader_needs_learned_coordinates(self):
        m = L.Memory(); m.observe(0, 5, 1)
        self.assertEqual(m.read(0)[0], 5)
        m.current = m.history = L.zeros()
        self.assertIsNone(m.read(0)[0]); self.assertIsNone(m.read(0, 1)[0])

    def test_codec_roundtrip_and_no_label_field(self):
        m = L.Memory(); m.observe(0, 3, 1)
        raw = m.checkpoint()
        clone = L.Memory.restore(raw)
        self.assertEqual(clone.checkpoint(), raw)
        self.assertEqual(clone.read(0)[0], 3)
        data = json.loads(raw)
        self.assertEqual(set(data), {"version", "mode", "domain", "lineage", "clock", "keys", "tags", "current", "history"})

    def test_codec_rejects_noncanonical_rationals(self):
        raw = json.loads(L.Memory().checkpoint())
        for value in ([2, 2], [0, -1], [2**128, 1], [True, 1]):
            raw["current"][0][0] = value
            with self.assertRaises(ValueError): L.Memory.restore(L.canonical(raw))

    def test_codec_rejects_expired_duplicate_and_extra(self):
        initial = L.Memory().checkpoint()
        bad = json.loads(initial); bad["answer"] = 7
        with self.assertRaises(ValueError): L.Memory.restore(L.canonical(bad))
        bad = json.loads(initial); bad.update(clock=5, tags=[[0, 1], None, None, None])
        with self.assertRaises(ValueError): L.Memory.restore(L.canonical(bad))
        with self.assertRaises(ValueError): L.Memory.restore(initial.replace(b'"clock":0', b'"clock":0,"clock":0'))
        with patch.object(C.json, "loads", side_effect=AssertionError("parsed before byte guard")):
            for bad in (b" " * (L.BYTE_LIMIT + 1), "not bytes"):
                with self.assertRaises(ValueError): C.restore(bad)

    def test_invalid_observation_is_atomic(self):
        m = L.Memory(); m.observe(0, 1, 1); raw = m.checkpoint()
        for args in ((True, 1, 2), (0, True, 2), (0, 8, 2), (0, 1, 1)):
            with self.assertRaises(ValueError): m.observe(*args)
            self.assertEqual(m.checkpoint(), raw)

    def test_strong_kv_has_no_artificial_slot_limit(self):
        m = C.Control("kv")
        for k in range(9): m.observe(k, k % 8, k + 1)
        self.assertEqual(len(m.current), 9)
        self.assertEqual(m.read(8)[0], 0)
        self.assertEqual(m.read(0, 1)[0], 0)
        self.assertEqual(C.Control.restore(m.checkpoint()).checkpoint(), m.checkpoint())
        tiny = C.Control("kv")
        tiny.clock, tiny.records = 1, [[1, 0, 0]]  # Planted codec boundary, not competence.
        ceiling = len(tiny.checkpoint())
        with patch.object(L, "BYTE_LIMIT", ceiling):
            report = tiny.observe(65535, 7, 2)
        self.assertFalse(report["current"]["admitted"])
        self.assertFalse(report["history"]["admitted"])
        self.assertEqual(tiny.records, [[1, 0, 0]])
        self.assertEqual(tiny.current, {})
        self.assertEqual(report["cost"]["record_evictions"], 0)
        self.assertEqual(report["cost"]["attempted_record_evictions"], 2)
        self.assertEqual(report["cost"]["discarded_record_evictions"], 2)
        self.assertEqual(report["cost"]["checkpoint_serialization_refusals"], 4)
        self.assertEqual(report["cost"]["checkpoint_serializations"], 7)
        self.assertGreater(report["cost"]["codec_bytes"], 8 * ceiling)

    def test_sh06_wrapper_calls_unchanged_atoms_without_sampling(self):
        m = C.Control("sh06")
        calls = []
        def observe(state, atom, value, *args):
            calls.append((atom, value))
            flags = bytearray(state.seen); flags[atom//8] |= 1 << (atom % 8)
            fields = {k: 0 for k in ("rounds", "proposals", "admitted_proposals", "saturations",
                "changed_coordinates", "endpoint_samples", "provided_training_bytes", "used_training_bytes")}
            return SimpleNamespace(state=C.C.State(state.values, 75, 4, bytes(flags)), mode="fixture",
                                   prediction=None, knownness_changed=True, **fields)
        stream = SimpleNamespace(read=lambda: b"", training=lambda _: (), audit=lambda: {"bytes": 0, "tapes": 0})
        with patch.object(C.C, "observe", side_effect=observe):
            result = m.observe(0, 5, 1, stream)
        self.assertEqual(calls, [(0, True), (1, False), (2, True), (51, True), (52, False), (53, True)])
        self.assertTrue(result["current"]["admitted"] and result["history"]["admitted"])

    def test_sh06_exception_has_no_partial_bank_commit(self):
        m = C.Control("sh06"); before = m.checkpoint()
        stream = SimpleNamespace(read=lambda: b"", training=lambda _: (), audit=lambda: {})
        with patch.object(C.C, "observe", side_effect=RuntimeError("planted primitive failure")):
            with self.assertRaises(RuntimeError): m.observe(0, 7, 1, stream)
        self.assertEqual(m.checkpoint(), before)

    def test_fresh_process_reads_checkpoint_without_observations(self):
        m = L.Memory(); m.observe(0, 5, 1)
        req, nonce = [[0, None], [0, 1]], bytes(32)
        payload = L.canonical({"checkpoint_hex": m.checkpoint().hex(), "requests": req, "nonce": nonce.hex()})
        completed = subprocess.run([sys.executable, "-I", "-B", "-c", E.CHILD], input=payload,
                                   capture_output=True, timeout=20, check=True)
        self.assertEqual(json.loads(completed.stdout), C.read_batch(m.checkpoint(), req, nonce))

    def test_fixed_schedule_census_uses_fixture_domain_only(self):
        history, counts, latest, revisions = [], {}, {}, 0
        for tick, key, value in E.events(L.DOMAINS[0], 0):
            if key in latest:
                self.assertNotEqual(latest[key], value); revisions += 1
            latest[key] = value; history.append((tick, key, value))
            for row in E.requests(history):
                counts[row["cohort"]] = counts.get(row["cohort"], 0) + 1
        self.assertEqual(revisions, 24)
        self.assertEqual(counts, {"known_current": 228, "unknown_current": 28, "window_history": 122, "expired_history": 106})

    def test_restore_nonce_is_repeatable_and_separate(self):
        self.assertEqual(E.restore_nonce(0, "sh06", 16), E.restore_nonce(0, "sh06", 16))
        self.assertNotEqual(E.restore_nonce(0, "sh06", 16), E.restore_nonce(1, "sh06", 16))
        with patch.object(C, "restore", side_effect=AssertionError("decoded before nonce guard")):
            for bad in (b"", bytes(31), bytes(33), "0" * 32):
                with self.assertRaises(ValueError): C.read_batch(b"unused", [], bad)

    def test_formal_source_inventory_and_reversible_assembly(self):
        source = Path(__file__).with_name("ProjectedLearner.lean").read_text()
        assembled, names = Q.assemble(source)
        self.assertEqual(len(Q.OWNED), 24)
        self.assertEqual(assembled.count(b"RR03_B13_BEGIN "), len(names))
        with self.assertRaises(ValueError): Q.source_check(source.replace("by\n", "by\n  sorry\n", 1))

    def test_formal_axiom_ruler_both_directions(self):
        lines = [f"'{Q.NAMESPACE}.{name}' depends on axioms: [propext, Quot.sound]" for name in Q.OWNED]
        self.assertEqual(len(Q.parse_axioms("\n".join(lines))), 24)
        for text in ("\n".join(lines[:-1]), "\n".join(lines + [lines[0]]),
                     "\n".join(lines).replace("propext", "sorryAx", 1)):
            with self.assertRaises(ValueError): Q.parse_axioms(text)


if __name__ == "__main__":
    unittest.main()
