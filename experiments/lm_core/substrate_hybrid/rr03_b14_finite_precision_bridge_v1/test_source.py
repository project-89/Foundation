"""Thirty frozen planted fixtures. Never uses evaluation geometry or labels."""
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from . import learner as L, controls as C, experiment as E


def hostile_census():
    c = (L.S//4,)*L.DIM
    v, trace = L.direction(c, [c], L.Meter(), "projected")
    if v is not None or trace.get("refusal") != "innovation_floor":
        raise RuntimeError("zero innovation ruler")
    ok, _, _ = L.direction_certificate(c, c, [c], L.Meter())
    if ok:
        raise RuntimeError("protection ruler")
    with unittest.TestCase().assertRaises(L.CertificateError):
        L.verify_error(L.TARGET_BOUND+1, L.TARGET_BOUND, L.Meter(), "planted")
    return {"zero_innovation_refused": True, "unprotected_direction_rejected": True,
            "invalid_error_certificate_fatal": True, "competence_credit": False}


class Source(unittest.TestCase):
    def test_01_signed_ties(self):
        for a, expected in ((1, 1), (-1, -1), (3, 2), (-3, -2), (0, 0)):
            self.assertEqual(L.Meter().rounded(a, 2)[0], expected)

    def test_02_round_certificate(self):
        for a in range(-17, 18):
            for b in range(1, 10):
                q, residual = L.Meter().rounded(a, b)
                self.assertEqual(residual, b*q-a)
                self.assertLessEqual(2*abs(residual), b)

    def test_03_width(self):
        for f in (lambda: L.Meter().add(L.HI, 1), lambda: L.Meter().absolute(L.LO),
                  lambda: L.Meter().rounded(L.HI, 1), lambda: L.Meter().mul(L.HI, 2)):
            with self.assertRaisesRegex(L.Refusal, "integer_width"): f()

    def test_04_meter(self):
        m = L.Meter(1)
        self.assertEqual(m.add(1, 2), 3)
        with self.assertRaisesRegex(L.Refusal, "integer_operations"): m.sub(2, 1)
        self.assertEqual(m.operations, 1)
        trace = {}
        with self.assertRaisesRegex(L.Refusal, "integer_operations"):
            L.propose(L.zeros(), (L.S//4,)*16, [], 3, L.Meter(450), "projected", trace)
        self.assertFalse(trace["proposal_complete"])
        self.assertIn("normalization_residuals", trace)
        self.assertGreater(len(trace["normalization_residuals"]), 0)

    def test_05_denominator(self):
        for b in (0, -1):
            with self.assertRaisesRegex(L.Refusal, "denominator"): L.Meter().rounded(1, b)

    def test_06_cue_exact_reference(self):
        for kind in ("C", "H"):
            fixed = L.cue(L.DOMAINS[0], 0, kind, 0)
            exact = C.R.cue(L.DOMAINS[0], 0, kind, 0)
            self.assertEqual(fixed, tuple(int(x*L.S) for x in exact))

    def test_07_no_protection(self):
        c = (L.S//4,)*16
        v, trace = L.direction(c, [], L.Meter(), "projected")
        self.assertEqual(v, c)
        self.assertEqual(trace["target_dot"], L.S2)

    def test_08_zero_innovation(self):
        self.assertTrue(hostile_census()["zero_innovation_refused"])

    def test_09_near_dependent(self):
        c = (L.S//4,)*16
        p = c[:-1]+(c[-1]+1,)
        v, trace = L.direction(c, [p], L.Meter(), "projected")
        self.assertIsNone(v)
        self.assertEqual(trace["refusal"], "innovation_floor")

    def test_10_target_certificate(self):
        c = (L.S//4,)*16
        self.assertFalse(L.direction_certificate(c, (0,)*16, [], L.Meter())[0])

    def test_11_protected_certificate(self):
        c = (L.S//4,)*16
        self.assertFalse(L.direction_certificate(c, c, [c], L.Meter())[0])

    def test_12_intermediate_range(self):
        with self.assertRaisesRegex(L.Refusal, "vector_bound"):
            L.sweep((4*L.S+1,)+(0,)*15, [], [], L.Meter())

    def test_13_learn_and_revise(self):
        m = L.Memory()
        self.assertTrue(m.observe(0, 3, 1)["current"]["admitted"])
        self.assertEqual(m.read(0)[0], 3)
        result = m.observe(0, 6, 2)
        self.assertEqual(result["current"]["protected_ids"], [])
        self.assertEqual(m.read(0)[0], 6)

    def test_14_retain_two(self):
        m = L.Memory()
        m.observe(0, 3, 1); result = m.observe(1, 6, 2)
        self.assertTrue(result["current"]["admitted"])
        self.assertEqual((m.read(0)[0], m.read(1)[0]), (3, 6))
        self.assertEqual(result["current"]["protected_ids"], [0])

    def test_15_coordinate_refusal(self):
        with self.assertRaisesRegex(L.Refusal, "coordinate_bound"):
            L.Meter().range((L.BOUND+1,)*16, L.BOUND)

    def test_16_ninth_key(self):
        m = L.Memory(); m.keys = list(range(8))
        r = m.observe(8, 3, 1)
        self.assertEqual(r["current"]["refusal"], "current_capacity")
        self.assertTrue(r["history"]["admitted"])

    def test_17_expiry_before_refusal(self):
        m = L.Memory(); m.observe(0, 3, 1)
        with patch.object(L, "propose", side_effect=L.Refusal("planted")):
            m.observe(1, 6, 5)
        self.assertEqual(m.tags, [None]*4)
        self.assertIsNone(m.read(0, 1)[0])
        self.assertEqual(m.read(0)[0], 3)

    def test_18_clock_bound(self):
        m = L.Memory(); m.observe(0, 3, 32); before = m.checkpoint()
        for tick in (32, 33, True, -1):
            with self.assertRaises(ValueError): m.observe(0, 2, tick)
        self.assertEqual(before, m.checkpoint())

    def test_19_invalid_input_atomic(self):
        m = L.Memory(); before = m.checkpoint()
        for args in ((True, 0, 1), (0, False, 1), (-1, 0, 1), (0, 8, 1)):
            with self.assertRaises(ValueError): m.observe(*args)
        self.assertEqual(m.checkpoint(), before)

    def test_20_codec_bound_and_type(self):
        for raw in (b" "*(L.BYTE_LIMIT+1), "{}", bytearray(b"{}")):
            with patch.object(L.json, "loads", side_effect=AssertionError("early parse")):
                with self.assertRaises(ValueError): L.Memory.restore(raw)

    def test_21_codec_schema(self):
        raw = L.Memory().checkpoint(); data = json.loads(raw)
        for field, bad in (("scale", True), ("clock", 33), ("keys", [True]),
                           ("tags", [[0, 1], None, None, None])):
            with self.assertRaises(ValueError): L.Memory.restore(L.canonical({**data, field: bad}))
        with self.assertRaises(ValueError): L.Memory.restore(raw+b" ")
        with self.assertRaises(ValueError): L.Memory.restore(b'{"version":0,"version":1}')

    def test_22_bad_coordinate_restore(self):
        data = json.loads(L.Memory().checkpoint())
        for value in (L.BOUND+1, True, 0.5):
            data["current"][0][0] = value
            with self.assertRaises(ValueError): L.Memory.restore(L.canonical(data))

    def test_23_read_immutable(self):
        m = L.Memory(); m.observe(0, 3, 1); before = m.checkpoint()
        self.assertEqual(L.Memory.restore(before).read(0)[0], 3)
        batch = C.read_batch(before, [[0, None], [0, 1]])
        self.assertEqual(batch["answers"], [3, 3])
        self.assertGreaterEqual(batch["restore_codec_cost"]["codec_bytes"], 3*len(before))
        self.assertEqual(batch["restore_codec_cost"]["dispatch_decode_bytes"], len(before))
        self.assertGreater(batch["restore_codec_cost"]["integer_operations"], 0)
        self.assertEqual(m.checkpoint(), before)

    def test_24_nulls(self):
        for mode, expected in (("zero", None), ("mismatch", 2)):
            m = L.Memory(mode); m.observe(0, 3, 1)
            self.assertEqual(m.read(0)[0], expected)
        m = L.Memory("reset"); m.observe(0, 3, 1); m.reset()
        self.assertEqual(m.checkpoint(), L.Memory("reset").checkpoint())

    def test_25_delta_not_gated_by_protection(self):
        c = (L.S//4,)*16
        v, _ = L.direction(c, [c], L.Meter(), "delta")
        self.assertEqual(v, c)

    def test_26_fatal_not_refusal(self):
        m = L.Memory(); before = m.checkpoint()
        with patch.object(L, "verify_error", side_effect=L.CertificateError("planted")):
            with self.assertRaises(L.CertificateError) as failure: m.observe(0, 3, 1)
        self.assertFalse(failure.exception.partial_observation["observation_committed"])
        self.assertIn("target_error_raw", failure.exception.partial_observation["current"]["bits"][0])
        self.assertEqual(m.checkpoint(), before)

    def test_27_accumulated_error(self):
        bound = 32*L.DRIFT_BOUND+L.S
        self.assertLess(4*bound, L.S2)
        with self.assertRaises(L.CertificateError):
            L.verify_error(bound+1, bound, L.Meter(), "episode bound")

    def test_28_fresh_process(self):
        from ..rr01_runtime_repair_v1 import process_control as pc
        m = L.Memory(); m.observe(0, 3, 1)
        requests = [[0, None], [0, 1]]
        payload = L.canonical({"checkpoint_hex": m.checkpoint().hex(), "requests": requests})
        budget = pc.Budget(seconds=45)
        child = pc.run_bounded([sys.executable, "-I", "-B", "-c", E.CHILD], budget, payload)
        self.assertEqual(json.loads(child), C.read_batch(m.checkpoint(), requests))

    def test_29_control_identity(self):
        exact, kv = C.make("exact", L.DOMAINS[0], 0), C.make("kv", L.DOMAINS[0], 0)
        self.assertIs(type(exact), C.R.Memory)
        self.assertIs(type(kv), C.B.Control)
        kv.observe(0, 3, 1); kv.observe(1, 6, 8)
        self.assertEqual(kv.read(0, 1)[0], 3)
        with self.assertRaises(ValueError): C.make("sh06", L.DOMAINS[0], 0)

    def test_30_source_and_schedule(self):
        source = Path(L.__file__).read_text()
        for forbidden in ("from fractions", "import numpy", "import random", "import math"):
            self.assertNotIn(forbidden, source)
        schedule = E.events(L.DOMAINS[0], 0)
        self.assertEqual(len(schedule), 32)
        self.assertEqual(len(C.ARMS), 7)
        self.assertEqual(sum(len(E.requests(schedule[:i])) for i in range(1, 33)), 484)
