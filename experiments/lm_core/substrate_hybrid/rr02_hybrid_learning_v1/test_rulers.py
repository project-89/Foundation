"""Registered engineering fixtures only; no evaluation-domain generation or model."""
import copy
import itertools
import unittest

from . import fixture_data as F, metrics as M, model_records, protocol as P


class Rulers(unittest.TestCase):
    def test_exact_boolean_rulers(self):
        rows = [(facts, operation) for facts, operation, order in itertools.product(P.WORLDS, P.OPERATIONS, range(2))]
        score = lambda rule: sum(rule(facts, op) is P.truth(facts, op) for facts, op in rows)
        self.assertEqual([score(lambda f, o: P.truth(f, o)), score(lambda f, o: not P.truth(f, o)),
            score(lambda f, o: False), score(lambda f, o: True), score(lambda f, o: f[0]),
            score(lambda f, o: f[1]), score(lambda f, o: o in {"either", "not_both"}),
            score(lambda f, o: None)], [32, 0, 16, 16, 16, 16, 24, 0])

    def test_positive_and_strong_control_ties(self):
        result = M.summarize(*F.planted())
        self.assertTrue(all(result["primary_predicates"].values()))
        self.assertEqual(result["status"], "finite_compositional_memory_learning_observed")
        self.assertFalse(result["strong_memory_advantage"])
        self.assertFalse(result["transformer_performance_advantage"])
        self.assertEqual(result["measurements"]["treatment"]["complete_paths"]["13"], dict(correct=8, denominator=8))

    def test_acquisition_gain_and_absolute_accuracy_are_separate(self):
        comp, paths, lineages = F.planted()
        for row in comp:
            if row["arm"] == "treatment" and row["boundary"] == 0:
                row["action"] = row["truth"]
        result = M.summarize(comp, paths, lineages)
        self.assertFalse(result["primary_predicates"]["acquisition_gain"])
        self.assertTrue(result["primary_predicates"]["acquired_reliability"])
        self.assertIn("not_demonstrated", result["status"])

    def test_unconditional_no_change_revision_fails(self):
        comp, paths, lineages = F.planted()
        for row in comp:
            if row["arm"] == "treatment" and row["boundary"] == 13:
                row["action"] = P.truth(P.WORLDS[row["world"]], row["operation"])
        result = M.summarize(comp, paths, lineages)
        self.assertFalse(result["primary_predicates"]["revision_gain"])
        self.assertFalse(result["primary_predicates"]["final_reliability"])

    def test_exact_acquired_and_final_reliability_thresholds(self):
        for boundary, predicate in ((4, "acquired_reliability"), (13, "final_reliability")):
            for errors, expected in ((1, True), (2, False)):
                comp, paths, lineages = F.planted()
                rows = [r for r in comp if r["arm"] == "treatment" and r["boundary"] == boundary]
                for row in rows[:errors]: row["action"] = not row["truth"]
                self.assertIs(M.summarize(comp, paths, lineages)["primary_predicates"][predicate], expected)

    def test_transformer_advantage_ruler_can_pass_on_determinate_partial_facts(self):
        comp, paths, lineages = F.planted()
        for row in comp:
            if row["arm"] in {"treatment", "symbolic_bypass"} and row["boundary"] != 0 and row["facts"][0] is False and row["operation"] in {"both", "not_both"}:
                row["facts"] = [False, None]
                if row["arm"] == "symbolic_bypass":
                    row["action"] = row["forced_action"] = None
        self.assertTrue(M.summarize(comp, paths, lineages)["transformer_performance_advantage"])

    def test_each_ablation_can_defeat_causal_gate(self):
        for arm in ("reset", "no_learning", "scramble"):
            with self.subTest(arm=arm):
                comp, paths, lineages = F.planted()
                for row in comp:
                    if row["arm"] == arm:
                        row["action"] = row["truth"]  # honest correct UNKNOWN guesses count
                result = M.summarize(comp, paths, lineages)
                self.assertFalse(result["primary_predicates"]["causal_vs_" + arm])
                self.assertIn("not_demonstrated", result["status"])

    def test_each_strong_memory_can_defeat_advantage(self):
        comp, paths, lineages = F.planted()
        for row in comp:
            if row["arm"] in {"lookup", "recurrent", "attention"}:
                row["action"] = not row["truth"]
        self.assertTrue(M.summarize(comp, paths, lineages)["strong_memory_advantage"])
        for arm in ("lookup", "recurrent", "attention"):
            changed = copy.deepcopy(comp)
            for row in changed:
                if row["arm"] == arm:
                    row["action"] = row["truth"]
            self.assertFalse(M.summarize(changed, paths, lineages)["strong_memory_advantage"])

    def test_each_retention_predicate_can_fail(self):
        for field in ("restored_memory", "after_b_memory", "after", "after_b", "protected_B_exact"):
            with self.subTest(field=field):
                comp, paths, lineages = F.planted()
                target = next(r for r in lineages if r["arm"] == "treatment")
                if field == "protected_B_exact":
                    target[field] = False
                elif "memory" in field:
                    target["persistence"][field][0] = 1
                else:
                    target["persistence"][field]["decision"] = True
                self.assertFalse(M.summarize(comp, paths, lineages)["primary_predicates"]["retention"])

    def test_tail_keeps_all_denominators_and_bypass_path(self):
        comp, paths, lineages = F.planted()
        for row in paths:
            if row["arm"] == "treatment" and row["boundary"] == 13 and row["world"] == 0:
                if row["step"] == 0:
                    row["action"] = None
                else:
                    for name in ("state", "operation", "truth", "action", "forced_action", "model_id"):
                        row[name] = None
        result = M.summarize(comp, paths, lineages)
        self.assertFalse(result["primary_predicates"]["final_complete_paths"])
        self.assertEqual(result["measurements"]["treatment"]["complete_paths"]["13"], dict(correct=6, denominator=8))
        self.assertEqual(result["measurements"]["treatment"]["trajectory_steps"]["13"]["denominator"], 32)
        self.assertEqual(result["measurements"]["symbolic_bypass"]["complete_paths"]["13"]["correct"], 8)
        stopped = next(r for r in paths if r["arm"] == "treatment" and r["state"] is None)
        stopped["action"] = True
        with self.assertRaises(ValueError):
            M.summarize(comp, paths, lineages)

    def test_permission_diagnostics_never_filter_lineages(self):
        comp, paths, lineages = F.planted()
        for row in lineages:
            row["permission"] = row["arm"] == "unchanged_world_twin"
            row["final_snapshot"]["permission"] = row["permission"]
            row["costs"]["saturations"] = 1
        result = M.summarize(comp, paths, lineages)
        self.assertEqual(result["treatment_missed_permissions"]["correct"], 8)
        self.assertEqual(result["twin_false_permissions"]["correct"], 8)
        self.assertEqual(result["measurements"]["treatment"]["exposed"]["denominator"], 64)

    def test_malformed_censuses_and_boolean_aliases(self):
        for stream, mutation in ((0, "missing"), (0, "duplicate"), (1, "missing"), (1, "duplicate"), (2, "missing"), (2, "duplicate")):
            data = list(F.planted())
            if mutation == "missing":
                data[stream].pop()
            else:
                data[stream][-1] = copy.deepcopy(data[stream][0])
            with self.subTest(stream=stream, mutation=mutation), self.assertRaises(ValueError):
                M.summarize(*data)
        for field, value in (("action", 0), ("truth", 1), ("world", False), ("order", True), ("facts", [0, False])):
            comp, paths, lineages = F.planted()
            comp[0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                M.summarize(comp, paths, lineages)

    def test_actual_reached_state_and_truth(self):
        for field, value in (("state", 1), ("operation", "either"), ("truth", True)):
            comp, paths, lineages = F.planted()
            paths[0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                M.summarize(comp, paths, lineages)

    def test_nonfinite_cost_and_model_records(self):
        for bad in (float("nan"), float("inf"), -1.):
            comp, paths, lineages = F.planted()
            lineages[0]["costs"]["worker_message_seconds"] = bad
            with self.assertRaises(ValueError):
                M.summarize(comp, paths, lineages)
        context = P.query([True, False], "either", 0)
        row = F.model_row(context)
        model_records.validate_row(row, context)
        for field, value in (("scores", [float("nan"), 0.]), ("reference", [-9., -8.]), ("margin", 99), ("action", 1),
                             ("joint_ids", [[1], [2]]), ("forward_counts", dict(full=1, reference=1, greedy=2))):
            changed = copy.deepcopy(row); changed[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                model_records.validate_row(changed, context)

    def test_strict_greedy_and_forced_are_separate(self):
        context = P.query([True, True], "both", 1)
        row = F.model_row(context)
        row["generation"].update(answer_text="TRUE because yes", action=None)
        model_records.validate_row(row, context)
        self.assertIsNone(model_records.primary(row))
        self.assertIs(row["action"], True)
        row["generation"].update(ids=[20611] * 8, text="TRUE", answer_text="TRUE", action=True, stop="limit")
        row["forward_counts"]["greedy"] = 8
        model_records.validate_row(row, context)
        self.assertIsNone(model_records.primary(row))
