from copy import deepcopy
from dataclasses import replace
import unittest

from . import missions as E
from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import world as W


def engine():
    w = W.World(("hall", "lab", "workshop"),
                (("hall", "workshop"), ("workshop", "lab"), ("lab", "hall")))
    w.append(W.Event(1, W.Key("kit", "at"), "workshop"))
    w.append(W.Event(2, W.Key("mira", "at"), "lab"))
    w.append(W.Event(3, W.Key("ivo", "at"), "hall"))
    return E.Engine(w, "hall")


def delivery(identity="first"):
    return E.Mission(identity, "kit", "mira", 5,
                     (W.Action("move", "workshop"), W.Action("pick"),
                      W.Action("move", "lab"), W.Action("deliver"), None))


class MissionTests(unittest.TestCase):
    def test_delivery_persists_item_position_and_history(self):
        e = engine()
        result = e.run(delivery())
        self.assertTrue(result.complete)
        self.assertEqual(e.pose, E.Pose(7, "lab", None))
        self.assertEqual(e.value_at(W.Key("kit", "at")), "lab")
        self.assertEqual(e.value_at(W.Key("kit", "at"), 5), "workshop")
        self.assertEqual(e.value_at(W.Key("kit", "at"), 6), "lab")
        self.assertEqual(result.valid_steps, 4)

    def test_second_mission_starts_from_actual_prior_consequences(self):
        e = engine()
        e.run(delivery())
        second = E.Mission("second", "kit", "ivo", 3,
                           (W.Action("pick"), W.Action("move", "hall"), W.Action("deliver")))
        result = e.run(second)
        self.assertTrue(result.complete)
        self.assertEqual(result.records[0].before, E.Pose(7, "lab", None))
        self.assertEqual(e.value_at(W.Key("kit", "at")), "hall")
        self.assertEqual(e.value_at(W.Key("kit", "at"), 7), "lab")

    def test_pick_ownership_survives_incomplete_mission(self):
        e = engine()
        e.run(E.Mission("pick", "kit", "mira", 2,
                        (W.Action("move", "workshop"), W.Action("pick"))))
        self.assertEqual(e.pose.held, "kit")
        result = e.run(E.Mission("double_pick", "kit", "mira", 1, (W.Action("pick"),)))
        self.assertFalse(result.records[0].valid)
        self.assertEqual(e.pose.held, "kit")
        result = e.run(E.Mission("finish", "kit", "mira", 2,
                                 (W.Action("move", "lab"), W.Action("deliver"))))
        self.assertTrue(result.complete)

    def test_held_item_moves_even_when_current_mission_names_another_item(self):
        e = engine()
        e.run(E.Mission("pick", "kit", "mira", 2,
                        (W.Action("move", "workshop"), W.Action("pick"))))
        e.run(E.Mission("other", "box", "mira", 1, (W.Action("move", "lab"),)))
        self.assertEqual(e.value_at(W.Key("kit", "at")), "lab")
        self.assertEqual(e.pose.held, "kit")

    def test_external_relocation_of_held_item_rejected(self):
        e = engine()
        e.run(E.Mission("pick", "kit", "mira", 2,
                        (W.Action("move", "workshop"), W.Action("pick"))))
        before = e.pose
        with self.assertRaises(ValueError):
            e.ingest(W.Event(6, W.Key("kit", "at"), "hall"))
        self.assertEqual(e.pose, before)
        e.ingest(W.Event(6, W.Key("kit", "at"), "workshop"))
        self.assertEqual(e.pose.clock, 6)

    def test_closed_passage_attempt_advances_time_without_teleport(self):
        e = engine()
        e.ingest(W.Event(4, W.Key("hall", "open", "workshop"), False))
        result = e.run(E.Mission("closed", "kit", "mira", 2,
                                 (W.Action("move", "workshop"), None)))
        self.assertFalse(result.complete)
        self.assertEqual(e.pose, E.Pose(5, "hall", None))
        self.assertEqual(result.valid_steps, 0)

    def test_abstention_and_padding_not_success_or_executed_tail(self):
        e = engine()
        result = e.run(E.Mission("stop", "kit", "mira", 3, (W.Action("abstain"), None, None)))
        self.assertFalse(result.complete)
        self.assertEqual(e.pose.clock, 4)
        self.assertEqual(result.records[1].before, result.records[1].after)

    def test_malformed_tail_rolls_back_prior_valid_actions(self):
        for actions in ((W.Action("move", "workshop"), None, W.Action("pick")),
                        (W.Action("abstain"), W.Action("move", "workshop"), None)):
            e = engine()
            before = e.pose
            with self.assertRaises(ValueError):
                e.run(E.Mission("bad", "kit", "mira", 3, actions))
            self.assertEqual(e.pose, before)
            self.assertEqual(e.value_at(W.Key("kit", "at")), "workshop")
            self.assertTrue(e.run(delivery("bad")).complete)

    def test_post_completion_action_is_not_allowed(self):
        e = engine()
        mission = delivery()
        bad = replace(mission, actions=mission.actions[:-1] + (W.Action("move", "hall"),))
        with self.assertRaises(ValueError):
            e.run(bad)
        self.assertEqual(e.pose, E.Pose(3, "hall", None))

    def test_duplicate_mission_identity_rejected(self):
        e = engine()
        e.run(delivery())
        before = e.pose
        with self.assertRaises(ValueError):
            e.run(delivery())
        self.assertEqual(e.pose, before)

    def test_complete_replay_binds_actual_action_pose_time_and_id(self):
        initial = engine()
        running = deepcopy(initial)
        mission = delivery()
        result = running.run(mission)
        replayed = E.verify(initial, (mission,), (result,))
        self.assertEqual(replayed.pose, running.pose)
        self.assertEqual(initial.pose, E.Pose(3, "hall", None))
        row = result.records[0]
        for altered in (replace(row, valid=False), replace(row, mission="other"),
                        replace(row, slot=1), replace(row, action=W.Action("pick")),
                        replace(row, after=replace(row.after, clock=20)),
                        replace(row, after=replace(row.after, position="lab"))):
            fake = replace(result, records=(altered,) + result.records[1:])
            with self.assertRaises(ValueError):
                E.verify(initial, (mission,), (fake,))

    def test_replay_rejects_forged_summary_and_census(self):
        e = engine()
        result = deepcopy(e).run(delivery())
        for outcomes in ((), (result, result), (replace(result, complete=False),),
                         (replace(result, valid_steps=3),)):
            with self.assertRaises(ValueError):
                E.verify(e, (delivery(),), outcomes)

    def test_boolean_integer_aliases_rejected(self):
        result = engine().run(delivery())
        for changes in ({"complete": 1}, {"valid_steps": True}):
            with self.assertRaises(ValueError):
                replace(result, **changes)
        with self.assertRaises(ValueError):
            replace(result.records[0], valid=1)
        with self.assertRaises(ValueError):
            replace(result.records[0], slot=False)

    def test_clock_exhaustion_is_atomic(self):
        e = engine()
        e.ingest(W.Event(2**31 - 1, W.Key("kit", "at"), "workshop"))
        before = e.pose
        with self.assertRaises(ValueError):
            e.run(delivery())
        self.assertEqual(e.pose, before)

    def test_engine_owns_copy_not_callers_mutable_world(self):
        w = W.World(("hall", "lab"), (("hall", "lab"),))
        e = E.Engine(w, "hall")
        w.append(W.Event(1, W.Key("kit", "at"), "lab"))
        self.assertIsNone(e.value_at(W.Key("kit", "at")))

    def test_typed_mission_inputs_rejected(self):
        for args in (("id", "kit", "kit", 1, (None,)),
                     ("id", "kit", "mira", True, (None,)),
                     ("id", "kit", "mira", 1, (True,)),
                     ("id", "kit", "mira", 2, (None,))):
            with self.assertRaises(ValueError):
                E.Mission(*args)
