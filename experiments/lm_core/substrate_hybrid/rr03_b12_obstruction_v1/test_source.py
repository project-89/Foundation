"""Twelve planted source fixtures; no saved-state performance search."""
from fractions import Fraction as F
from types import SimpleNamespace
import unittest
from . import diagnostic as Q


class Planted(unittest.TestCase):
    def setUp(self):
        self.memory = Q.B.Memory("aligned", 8)
        self.state = self.memory.inner.bank
        self.limit = len(self.memory.inner.schema.keys) * 3
        self.targets = {a: bool(a % 2) for a in (0, 1, 2, self.limit, self.limit + 1, self.limit + 2)}
        self.limits = {"z_min": F(-1, 2), "z_max": F(1, 2), "e_min": F(0), "e_max": F(1, 131072)}

    def test_original_outer_matches_antecedent(self):
        got = Q.system(self.state, self.targets, self.limit, "original_outer", self.limits)
        a, b, used, names = Q.D.system(self.state, self.targets, "outer", self.limits)
        self.assertEqual((got["matrix"], got["rhs"], got["coordinates"], got["row_names"]), (a, b, used, names))

    def test_inner_target_is_stronger(self):
        outer = Q.system(self.state, self.targets, self.limit, "original_outer", self.limits)
        inner = Q.system(self.state, self.targets, self.limit, "original_inner", self.limits)
        self.assertEqual(outer["matrix"], inner["matrix"])
        self.assertTrue(all(a > b for a, b in zip(outer["rhs"][:6], inner["rhs"][:6])))

    def test_current_only_exact_three(self):
        s = Q.system(self.state, self.targets, self.limit, "current_outer", self.limits)
        self.assertEqual(s["row_classes"].count("current_target"), 3)
        self.assertNotIn("history_target", s["row_classes"])

    def test_acquisition_keeps_six_omits_protection(self):
        flags = bytearray(self.state.seen)
        for atom in range(self.state.atoms):
            flags[atom // 8] |= 1 << (atom % 8)
        state = Q.A.C.State(self.state.values, self.state.atoms, 4, bytes(flags))
        s = Q.system(state, self.targets, self.limit, "acquisition_outer", self.limits)
        self.assertEqual(s["row_classes"].count("current_target") + s["row_classes"].count("history_target"), 6)
        self.assertFalse(any("protection" in k for k in s["row_classes"]))

    def test_original_protects_known_abstentions(self):
        flags = bytearray(self.state.seen); flags[0] |= 1 << 3
        state = Q.A.C.State(self.state.values, self.state.atoms, 4, bytes(flags))
        s = Q.system(state, self.targets, self.limit, "original_inner", self.limits)
        self.assertEqual(s["row_classes"].count("current_protection"), 2)

    def test_grid_strict_boundary(self):
        self.assertGreater(F(1, 32) + Q.QUANTUM, F(1, 32))
        for k in (-32768, -1, 0, 1, 32768):
            mean = Q.D.P.mean((k,) * 128, Q.A.partitioned_cue(self.state, 0))
            self.assertEqual((mean / Q.QUANTUM).denominator, 1)

    def test_bad_primal_is_fatal(self):
        with self.assertRaisesRegex(ValueError, "invalid primal"):
            Q.inspect(self.state, self.targets, self.limit, "original_outer", self.limits, [],
                      {"status": "feasible", "primal": [F(-1)]})

    def test_bad_dual_is_fatal(self):
        with self.assertRaisesRegex(ValueError, "invalid dual"):
            Q.inspect(self.state, self.targets, self.limit, "original_outer", self.limits, [],
                      {"status": "infeasible", "dual": []})

    def test_unresolved_is_not_obstruction(self):
        self.assertEqual(Q.conclusion(False, []), "UNRESOLVED")
        self.assertEqual(Q.conclusion(False, ["original_outer"]), "INFEASIBLE_CERTIFICATE")
        self.assertEqual(Q.conclusion(True, []), "FEASIBLE_WITNESS")
        with self.assertRaisesRegex(ValueError, "contradiction"):
            Q.conclusion(True, ["current_outer"])

    def test_scoring_distinguishes_boolean_integer(self):
        self.assertEqual(Q.transition(1, True, True), "incorrect_to_correct")
        self.assertEqual(Q.transition(None, None, "bay"), "incorrect_to_incorrect")

    def test_attempted_truth_and_protected_wrong(self):
        key, target = self.memory.inner.schema.keys[:2]
        old = SimpleNamespace(read=lambda key: ("bay", {}))
        new = SimpleNamespace(read=lambda key: ("bay", {}))
        rows = Q.current_census(old, new, [(1, key, "court"), (2, target, "bay")], target)
        self.assertEqual(rows[0]["transition"], "incorrect_to_incorrect")
        self.assertFalse(rows[0]["target"])

    def test_evicted_versus_never_admitted(self):
        key = self.memory.inner.schema.keys[0]
        truth = [(1, key, "bay")]
        yes = Q.query_provenance(self.memory, truth, {1: True}, key, 1)
        no = Q.query_provenance(self.memory, truth, {1: False}, key, 1)
        self.assertTrue(yes["admitted_source_evicted"])
        self.assertFalse(no["admitted_source_evicted"])
        self.assertFalse(no["source_admitted"])
