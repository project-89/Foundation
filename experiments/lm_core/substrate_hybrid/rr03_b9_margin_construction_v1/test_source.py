"""Twenty planted fixtures; no archived experimental state is inspected here."""
from fractions import Fraction as F
import unittest
from unittest.mock import patch
import numpy as np
from . import mechanism as M

P, A = M.P, M.A


class Planted(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table = P.domain()  # REAL original nonlinear integer inverse domain.

    def test_strong_floor(self):
        self.assertEqual(M.protection_interval(F(3, 5)), (F(17, 32), None, True, F(1, 32)))
        self.assertEqual(M.protection_interval(F(2, 5)), (None, F(29, 64), False, F(1, 32)))

    def test_weak_exact_floor(self):
        old = F(1, 2) + F(1, 100003)
        self.assertEqual(M.protection_interval(old)[3], F(1, 100003))
        self.assertEqual(M.protection_interval(old)[0], old)

    def test_weak_must_not_weaken(self):
        old = F(1, 2) + F(1, 100003)
        self.assertTrue(M.protection_passes(old, old))
        self.assertFalse(M.protection_passes(old, old - F(1, 200006)))
        old_false = F(31, 64) - F(1, 100003)
        self.assertFalse(M.protection_passes(old_false, old_false + F(1, 200006)))

    def test_closed_abstention_boundaries(self):
        for old in (F(31, 64), F(63, 128), F(1, 2)):
            for new in (F(31, 64), F(63, 128), F(1, 2)):
                self.assertTrue(M.protection_passes(old, new))

    def test_abstention_not_new_answer(self):
        self.assertFalse(M.protection_passes(F(63, 128), F(1, 2) + F(1, 100000)))
        self.assertFalse(M.protection_passes(F(63, 128), F(31, 64) - F(1, 100000)))

    def test_real_slack_can_move(self):
        before = P.mean((32768,) * 4, (1,) * 4)
        after = P.mean((20000,) * 4, (1,) * 4)
        self.assertGreater(abs(before - after), F(1, 4096))
        self.assertTrue(M.protection_passes(before, after))

    def test_answer_cannot_flip(self):
        self.assertFalse(M.protection_passes(F(3, 5), F(2, 5)))
        self.assertFalse(M.protection_passes(F(2, 5), F(3, 5)))

    def test_real_inverse_two_targets(self):
        rows = np.array([[.25] * 4 + [0.] * 4, [0.] * 4 + [-.25] * 4])
        values, info = M.dykstra((0,) * 8, rows, np.array([1/14, 1/14]), self.table)
        self.assertGreater(P.margin(P.mean(values, (1,) * 4 + (0,) * 4), True), F(1, 32))
        self.assertGreater(P.margin(P.mean(values, (0,) * 4 + (1,) * 4), False), F(1, 32))
        self.assertEqual(info["sweeps"], 256)

    def test_real_inverse_protected_memory(self):
        old = (0,) * 4 + (32768,) * 4
        rows = np.array([[.25] * 4 + [0.] * 4, [0.] * 4 + [.25] * 4])
        floor = float((F(17, 32) + M.PAD - M.BASE) / M.SCALE)
        values, _ = M.dykstra(old, rows, np.array([1/14, floor]), self.table)
        cue = (0,) * 4 + (1,) * 4
        self.assertGreater(P.margin(P.mean(values, (1,) * 4 + (0,) * 4), True), F(1, 32))
        self.assertTrue(M.protection_passes(P.mean(old, cue), P.mean(values, cue)))

    def test_incompatible_remains_unresolved(self):
        values, info = M.dykstra((0,), np.array([[1.], [-1.]]), np.array([.1, .1]), self.table)
        self.assertGreater(info["terminal_max_violation"], .09)
        self.assertNotIn("infeasible", info)
        self.assertTrue(-32768 <= values[0] <= 32768)

    def test_bad_halfspace(self):
        with self.assertRaises(ValueError):
            M.dykstra((0,), np.array([[float("nan")]]), np.array([0.]), self.table)
        with self.assertRaises(ValueError):
            M.dykstra((0,), np.array([[0.]]), np.array([1.]), self.table)

    def test_checkpoint_all_arms(self):
        for arm in M.ARMS:
            for h in ((0,) if arm == "kv" else (8, 24)):
                memory = M.Memory(arm, h)
                self.assertEqual(M.Memory.restore(memory.checkpoint()).checkpoint(), memory.checkpoint())
                self.assertLessEqual(len(memory.checkpoint()), 16384)

    def test_checkpoint_hostile(self):
        raw = M.Memory("margin", 8).checkpoint()
        for corrupt in (b"", raw + b"x", b"X" + raw[1:], raw[:6] + b"\xff" + raw[7:]):
            with self.assertRaises(ValueError):
                M.Memory.restore(corrupt)

    def test_commit_knownness_metadata(self):
        memory = M.Memory("margin", 8).inner
        key = A.S.Key("atrium", "restricted")
        targets = M.target_atoms(memory, key, False)
        new = M.commit_bank(memory, memory.bank.values, targets, key, 7)
        self.assertEqual((new.clock, new.cursor, new.count), (7, 1, 1))
        self.assertEqual(new.slots[0], (new.schema.index(key), 7))
        self.assertTrue(all(new.bank.known(a) for a in targets))
        self.assertTrue(all(not memory.bank.known(a) for a in targets))
        self.assertEqual(A.D.Memory.restore(new.checkpoint()).checkpoint(), new.checkpoint())

    def test_admitted_ring_rollover(self):
        memory = M.Memory("margin", 8).inner
        key = A.S.Key("atrium", "restricted")
        for tick in range(1, 10):
            memory = M.commit_bank(memory, memory.bank.values, M.target_atoms(memory, key, False), key, tick)
        self.assertEqual((memory.clock, memory.cursor, memory.count), (9, 1, 8))
        self.assertEqual(sorted(t for _, t in memory.slots), list(range(2, 10)))

    def test_identity_rejects_whole_checkpoint(self):
        memory = M.Memory("identity", 8)
        before = memory.checkpoint()
        result = memory.observe(A.S.Key("atrium", "restricted"), False, 1, self.table)
        self.assertFalse(result["admitted"])
        self.assertEqual(memory.checkpoint(), before)

    def test_unknown_and_missing_history(self):
        memory = M.Memory("margin", 8)
        key = A.S.Key("atrium", "restricted")
        self.assertIsNone(memory.read(key)[0])
        self.assertTrue(memory.read(key, 1)[1]["unavailable_history"])

    def test_known_reader_and_query_purity(self):
        memory = M.Memory("margin", 8)
        key = A.S.Key("atrium", "restricted")
        targets = M.target_atoms(memory.inner, key, False)
        memory.inner = M.commit_bank(memory.inner, memory.inner.bank.values, targets, key, 1)
        before = memory.checkpoint()
        with patch.object(P, "mean", side_effect=[F(3, 5), F(2, 5), F(2, 5)]):
            self.assertIs(memory.read(key)[0], False)
        self.assertEqual(memory.checkpoint(), before)

    def test_kv_current_and_history(self):
        memory = M.Memory("kv")
        key = A.S.Key("alix", "at")
        memory.observe(key, "bay", 1, self.table)
        memory.observe(key, "dock", 2, self.table)
        memory = M.Memory.restore(memory.checkpoint())
        self.assertEqual(memory.read(key)[0], "dock")
        self.assertEqual(memory.read(key, 1)[0], "bay")

    def test_frozen_operation_census(self):
        for case in (0, 1):
            ops = list(M.E.operations(case))
            self.assertEqual(sum(op[1] == "observe" for op in ops), 24)
            self.assertEqual(sum(op[1] == "query" for op in ops), 28)
