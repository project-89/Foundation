import ast
from pathlib import Path
import unittest

from .world import World, Key, Event, Action
from .metrics import Query, Response, score, mission_score


def world():
    return World(("hall", "lab", "workshop"),
                 (("hall", "lab"), ("hall", "workshop"), ("workshop", "lab")))


class WorldTests(unittest.TestCase):
    def test_revision_preserves_historical_truth(self):
        w = world()
        key = Key("kit", "at")
        w.append(Event(1, key, "lab"))
        w.append(Event(4, key, "workshop"))
        self.assertEqual(w.value_at(key), "workshop")
        self.assertEqual(w.value_at(key, 2), "lab")
        self.assertIsNone(w.value_at(key, 0))

    def test_reference_is_resolved_at_named_time_not_later_query(self):
        w = world()
        source, destination = Key("ivo", "at"), Key("kit", "at")
        w.append(Event(1, source, "lab"))
        w.append(Event(2, source, "workshop"))
        w.copy_reference(3, destination, source, 1)
        self.assertEqual(w.value_at(destination), "lab")

    def test_unknown_is_not_false(self):
        w = world()
        key = Key("hall", "open", "lab")
        self.assertIsNone(w.value_at(key))
        w.append(Event(1, key, False))
        self.assertIs(w.value_at(key), False)

    def test_invalid_future_unknown_reference_and_nonmonotone_time(self):
        w = world()
        key = Key("kit", "at")
        w.append(Event(2, key, "lab"))
        for event in (Event(1, key, "lab"), Event(2, key, "workshop")):
            with self.assertRaises(ValueError):
                w.append(event)
        with self.assertRaises(ValueError):
            w.value_at(key, 3)
        with self.assertRaises(ValueError):
            w.copy_reference(3, key, Key("unknown", "at"), 1)
        self.assertEqual(w.clock, 2)

    def test_actual_closed_passage_refuses_movement(self):
        w = world()
        w.append(Event(1, Key("hall", "open", "lab"), False))
        step = w.act("hall", False, "kit", "mira", Action("move", "lab"))
        self.assertFalse(step.valid)
        self.assertEqual(step.position, "hall")

    def test_restricted_room_refuses_movement(self):
        w = world()
        w.append(Event(1, Key("lab", "restricted"), True))
        self.assertFalse(w.act("hall", False, "kit", "mira", Action("move", "lab")).valid)

    def test_item_delivery_uses_actual_position_and_carry_state(self):
        w = world()
        w.append(Event(1, Key("kit", "at"), "workshop"))
        w.append(Event(2, Key("mira", "at"), "lab"))
        position, carrying, rows = "hall", False, []
        for action in (Action("move", "workshop"), Action("pick"),
                       Action("move", "lab"), Action("deliver")):
            step = w.act(position, carrying, "kit", "mira", action)
            position, carrying = step.position, step.carrying
            rows.append((step.valid, step.complete))
        self.assertEqual(position, "lab")
        self.assertFalse(carrying)
        self.assertTrue(mission_score(4, tuple(rows))["complete"])

    def test_impossible_pick_delivery_and_abstention_fail(self):
        w = world()
        for action in (Action("pick"), Action("deliver"), Action("abstain")):
            step = w.act("hall", False, "kit", "mira", action)
            self.assertFalse(step.valid)
            self.assertFalse(step.complete)

    def test_counterfactual_worlds_same_query_different_answers(self):
        key = Key("kit", "at")
        left, right = world(), world()
        left.append(Event(1, key, "lab"))
        right.append(Event(1, key, "workshop"))
        self.assertNotEqual(left.value_at(key), right.value_at(key))

    def test_invalid_typed_events_do_not_change_world(self):
        w = world()
        for event in (Event(1, Key("kit", "at"), True),
                      Event(1, Key("hall", "open", "lab"), "lab"),
                      Event(1, Key("lab", "restricted"), "lab")):
            with self.assertRaises(ValueError):
                w.append(event)
        self.assertEqual(w.clock, 0)
        with self.assertRaises(ValueError):
            Event(True, Key("kit", "at"), "lab")
        with self.assertRaises(ValueError):
            Key("../../truth", "at")


class MetricsTests(unittest.TestCase):
    def census(self):
        return (Query("a", "world0", "after", "protected", True),
                Query("b", "world0", "after", "revised", False),
                Query("c", "world0", "after", "unknown", None))

    def test_planted_and_opposite_rulers(self):
        correct = score(self.census(), (Response("a", True), Response("b", False), Response("c", None)))
        self.assertEqual(sum(g["correct"] for g in correct.values()), 2)
        opposite = score(self.census(), (Response("a", False), Response("b", True), Response("c", True)))
        self.assertEqual(sum(g["correct"] for g in opposite.values()), 0)
        self.assertEqual(sum(g["unknown_abstentions"] for g in opposite.values()), 0)

    def test_abstention_not_free_credit_on_answerable_items(self):
        result = score(self.census(), tuple(Response(q.identity, None) for q in self.census()))
        self.assertEqual(sum(g["correct"] for g in result.values()), 0)
        self.assertEqual(sum(g["answerable_abstentions"] for g in result.values()), 2)
        self.assertEqual(sum(g["unknown_abstentions"] for g in result.values()), 1)

    def test_census_missing_extra_duplicate_and_renamed_rejected(self):
        rows = (Response("a", True), Response("b", False), Response("c", None))
        for bad in (rows[:-1], rows + (Response("d", True),),
                    (rows[0], rows[0], rows[2]), (rows[0], rows[1], Response("x", None))):
            with self.assertRaises(ValueError):
                score(self.census(), bad)
        with self.assertRaises(ValueError):
            score((self.census()[0], self.census()[0]), (rows[0],))

    def test_protected_failure_cannot_be_pooled_away(self):
        result = score(self.census(), (Response("a", False), Response("b", False), Response("c", None)))
        self.assertEqual(result[("world0", "after", "protected")]["correct"], 0)
        self.assertEqual(result[("world0", "after", "revised")]["correct"], 1)

    def test_answer_type_is_strict(self):
        for value in (0, 1, [], {}, ""):
            with self.assertRaises(ValueError):
                Response("a", value)
        self.assertEqual(sum(g["correct"] for g in score(
            self.census(), (Response("a", "True"), Response("b", "False"), Response("c", None))).values()), 0)

    def test_stopped_mission_tail_is_failure(self):
        result = mission_score(4, ((True, False), None, None, None))
        self.assertEqual(result["steps"], 4)
        self.assertFalse(result["complete"])

    def test_early_completion_has_terminal_padding_not_failed_tail(self):
        self.assertTrue(mission_score(4, ((True, True), None, None, None))["complete"])

    def test_mission_ruler_rejects_census_and_forgery(self):
        for rows in (((True, False),), (None, (True, True)),
                     ((False, True), None), ((True, True), (True, False)),
                     ((1, True), None)):
            with self.assertRaises(ValueError):
                mission_score(2, rows)
        self.assertFalse(mission_score(2, ((False, False), (True, True)))["complete"])

    def test_bank_and_storage_do_not_import_gold_world_or_metrics(self):
        # Static direct-import seam, not OS confinement or a transitive proof.
        for filename in ("bank.py", "storage.py"):
            tree = ast.parse(Path(__file__).with_name(filename).read_text())
            imports = [node.module or "" for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)]
            imports += [alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names]
            self.assertFalse(any(part in item.split(".") for item in imports
                                 for part in ("world", "metrics", "torch", "transformers", "random")))
