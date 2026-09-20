"""New integration fixtures; archived B10 witness is regression data, not training."""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
import unittest
from unittest.mock import patch
from . import experiment as X


class Planted(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = X.HERE.parent / "rr03_b10_feasibility_v1/artifacts/feasibility_v1/rows.jsonl"
        raw = path.read_bytes()
        X.L.require(sha256(raw).hexdigest() == "c396e227e09f853102e632cef6816192f9d849a1b5599f8674958238476d639c",
                    "B10 planted witness digest")
        cls.saved = {r["mode"]: r for r in map(json.loads, raw.splitlines()) if r["stream"] == "margin:8:0"}
        cls.table, cls.limits = X.D.domain()
        _, cls.key, cls.value = X.E.events(0)[4]

    def memory(self, arm="aligned"):
        memory = X.Memory(arm, 8)
        memory.inner = X.M.Memory.restore(bytes.fromhex(self.saved["interior"]["before_hex"])).inner
        return memory

    def result(self, mode="interior"):
        result = deepcopy(self.saved[mode]["result"])
        for name in ("primal", "dual"):
            if name in result:
                result[name] = [F(*v) for v in result[name]]
        result["objective"] = F(*result["objective"])
        return result

    def observe(self, memory, result):
        with patch.object(X.L, "solve", return_value=result) as solver:
            detail = memory.observe(self.key, self.value, 5, self.table, self.limits, lambda: None)
            self.assertEqual(solver.call_count, 1)
        return detail

    def test_all_checkpoint_roundtrips(self):
        for arm, h in (("aligned", 8), ("aligned", 24), ("nominal", 8), ("nominal", 24), ("kv", 0)):
            raw = X.Memory(arm, h).checkpoint()
            self.assertEqual(X.Memory.restore(raw).checkpoint(), raw)
            self.assertLessEqual(len(raw), 16384)

    def test_hostile_checkpoint(self):
        raw = X.Memory("aligned", 8).checkpoint()
        for corrupt in (raw + b"x", b"BADBAD" + raw[6:], raw[:6] + b"\xff" + raw[7:]):
            with self.assertRaises(ValueError):
                X.Memory.restore(corrupt)

    def test_witness_admitted_without_auxiliary_pass(self):
        memory = self.memory(); detail = self.observe(memory, self.result())
        self.assertTrue(detail["admitted"])
        self.assertFalse(detail["constraints"]["quantized_linear_feasible"])
        self.assertEqual(detail["proposal"], self.saved["interior"]["check"]["candidate"])

    def test_commit_metadata_and_knownness(self):
        memory = self.memory(); old = memory.inner
        detail = self.observe(memory, self.result())
        self.assertEqual((memory.inner.clock, memory.inner.cursor, memory.inner.count), (5, 5, 5))
        self.assertEqual(memory.inner.slots[old.cursor], (old.schema.index(self.key), 5))
        self.assertTrue(all(memory.inner.bank.known(a) for a in detail["targets"]))

    def test_auxiliary_infeasible_rolls_back(self):
        memory = self.memory("nominal"); before = memory.checkpoint()
        detail = self.observe(memory, self.result("nominal"))
        self.assertEqual(detail["reason"], "auxiliary_infeasible")
        self.assertIsNone(detail["proposal"])
        self.assertEqual(memory.checkpoint(), before)

    def test_unresolved_rolls_back(self):
        memory = self.memory(); before = memory.checkpoint()
        detail = self.observe(memory, {"status": "unresolved", "reason": "pivot_limit", "pivots": 1000})
        self.assertEqual(detail["reason"], "bounded_unresolved")
        self.assertEqual(memory.checkpoint(), before)

    def test_invalid_primal_is_fatal_not_rejection(self):
        memory = self.memory(); before = memory.checkpoint(); result = self.result(); result["primal"][0] = F(-1)
        with self.assertRaises(ValueError):
            self.observe(memory, result)
        self.assertEqual(memory.checkpoint(), before)

    def test_invalid_dual_is_fatal_not_rejection(self):
        memory = self.memory("nominal"); before = memory.checkpoint(); result = self.result("nominal")
        result["dual"][0] = F(-1)
        with self.assertRaises(ValueError):
            self.observe(memory, result)
        self.assertEqual(memory.checkpoint(), before)

    def test_queries_are_pure(self):
        memory = self.memory(); self.observe(memory, self.result()); before = memory.checkpoint()
        memory.read(self.key); memory.read(self.key, 5)
        self.assertEqual(memory.checkpoint(), before)

    def test_new_trajectories_start_empty(self):
        memory = X.Memory("aligned", 8)
        self.assertEqual((memory.inner.clock, memory.inner.cursor, memory.inner.count), (-1, 0, 0))
        self.assertTrue(all(v == 0 for v in memory.inner.bank.values))
        self.assertFalse(any(memory.inner.bank.known(a) for a in range(memory.inner.bank.atoms)))

    def test_attempted_truth_and_type_scoring(self):
        truth = [(1, self.key, False), (5, self.key, self.value)]
        self.assertEqual(X.expected_answer(truth, self.key, None), self.value)
        self.assertEqual(X.expected_answer(truth, self.key, 1), False)
        self.assertFalse(X.score(1, True)); self.assertFalse(X.score(None, self.value))

    def test_kv_fresh_memory(self):
        memory = X.Memory("kv", 0)
        detail = memory.observe(self.key, self.value, 5, None, None, lambda: None)
        self.assertTrue(detail["admitted"])
        self.assertIsNone(detail["solver"])
        self.assertEqual(memory.read(self.key)[0], self.value)
