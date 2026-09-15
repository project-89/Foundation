import base64
from copy import deepcopy
from dataclasses import replace
import os
import unittest

from . import schema as S
from .client import Client
from .memory import Memory
from .mission_bridge import Bridge, MissionRecord, ObservationRecord, replay
from .semantics import execute, Resolver
from .memory import Tapes, costs
from .test_semantics import fixture, observe, query
from .test_memory import bank_fixture
from .worker import handle
from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import world as W
from experiments.lm_core.substrate_hybrid.rr03_b1_controller_world_v1 import missions as B1


def event_for(command):
    raw = command["key"]
    return W.Event(command["time"], W.Key(raw["subject"]["lit"], raw["relation"], raw["object"]["lit"]),
                   command["value"]["lit"])


def engine():
    schema = fixture()
    return B1.Engine(W.World(schema.rooms, schema.edges), "blue")


def teach(bridge):
    for command in (observe("parcel", "blue", 1), observe("alice", "green", 2),
                    observe("blue", True, 3, "open", "green"),
                    observe("green", False, 4, "restricted")):
        bridge.observe(event_for(command), command)


class WorkerTests(unittest.TestCase):
    def test_real_distinct_pid_restarts_keep_only_checkpoint(self):
        client = Client(Memory(S.config("kv", fixture())).checkpoint())
        original = client.checkpoint
        self.assertTrue(client.call(observe("alice", "blue", 1))["wrote"])
        after_write = client.checkpoint
        self.assertEqual(client.call(query("alice", 1)), {"value": "blue"})
        self.assertEqual(client.checkpoint, after_write)
        self.assertEqual(client.call({"op": "reset"}), {"reset": True})
        self.assertEqual(client.checkpoint, original)
        self.assertEqual(client.call(query("alice", 2)), {"value": None})
        pids = [a["pid"] for a in client.audits]
        self.assertEqual(len(set(pids)), 4)
        for audit in client.audits:
            self.assertTrue(audit["reaped_with_two_empty_censuses"])
            self.assertLessEqual(audit["checkpoint_bytes"], audit["byte_budget"])
            self.assertGreater(audit["peak_rss_bytes"], 0)
            with self.assertRaises(ProcessLookupError):
                os.kill(audit["pid"], 0)

    def test_all_arm_checkpoints_cross_real_process_boundary(self):
        for kind in ("kv", "retrieval", "attention", "recurrent", "empty"):
            options = {"dimension": 32, "history_slots": 2} if kind == "recurrent" else {}
            memory = Memory(S.config(kind, fixture(), **options))
            memory.observe(S.Key("alice", "at"), "red", 1)
            client = Client(memory.checkpoint())
            expected = memory.read(S.Key("alice", "at"), 1)
            self.assertEqual(client.call(query("alice", 1, 1)), {"value": expected})
        memory = bank_fixture()
        client = Client(memory.checkpoint())
        command = {"op": "query", "time": 0,
                   "value": {"ref": {"key": S.Key("parcel", "at").wire(), "at": None}}}
        self.assertEqual(client.call(command), {"value": None})
        self.assertEqual(client.audits[-1]["endpoint_samples"], 2 * 8192)
        self.assertEqual(client.audits[-1]["tapes"]["tapes"], 2)

    def test_disabled_actual_bank_worker_charges_proposals_without_persistence(self):
        memory = bank_fixture(learning=False)
        client = Client(memory.checkpoint())
        self.assertEqual(client.call(observe("parcel", "blue", 1)),
                         {"wrote": False, "unknown_destination": False})
        self.assertEqual(client.checkpoint, memory.checkpoint())
        audit = client.audits[-1]
        self.assertGreater(audit["proposals"], 0)
        self.assertGreater(audit["provided_training_bytes"], audit["used_training_bytes"])
        self.assertEqual(audit["changed_coordinates"], 0)
        self.assertEqual(audit["tapes"]["bytes"], audit["provided_training_bytes"] + 4 * 147456)

    def test_protocol_rejects_oracle_seed_tape_transcript_and_malformed_payload(self):
        encoded = base64.b64encode(Memory(S.config("kv", fixture())).checkpoint()).decode("ascii")
        request = {"checkpoint": encoded, "command": query("alice", 0)}
        for field in ("world", "gold", "seed", "tapes", "transcript", "arm_label", "path"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                handle(S.canonical({**request, field: "forbidden"}))
        for raw in (b'{"checkpoint":"","checkpoint":"","command":{}}',
                    S.canonical({**request, "checkpoint": "not_base64"}), b"x" * (2 * S.MAX_BYTES + 1)):
            with self.assertRaises(ValueError):
                handle(raw)

    def test_failed_worker_leaves_parent_checkpoint_unchanged(self):
        client = Client(Memory(S.config("kv", fixture())).checkpoint())
        before = client.checkpoint
        # Valid JSON grammar but forbidden future reference reaches the worker.
        with self.assertRaises(RuntimeError):
            client.call(query("alice", 0, 1))
        self.assertEqual(client.checkpoint, before)
        self.assertEqual(client.audits, [])


class MissionTests(unittest.TestCase):
    def test_actual_closed_loop_for_strong_controls_and_interleaved_replay(self):
        for kind in ("kv", "retrieval", "attention"):
            with self.subTest(kind=kind):
                client = Client(Memory(S.config(kind, fixture())).checkpoint())
                bridge = Bridge(engine(), client)
                teach(bridge)
                record = bridge.deliver("delivery", "parcel", "alice", 5)
                self.assertTrue(record.complete)
                self.assertEqual(record.score, {"planned_slots": 5, "reached_slots": 3,
                    "valid_steps": 3, "unexecuted_slots": 2, "valid_fraction": 0.6, "complete": True,
                    "protocol_status": "complete"})
                self.assertEqual(record.feedback_ack, (True, True, True))
                self.assertEqual([r.records[0].action.kind for r in record.steps], ["pick", "move", "deliver"])
                self.assertEqual(bridge.engine.pose, B1.Pose(7, "green", None))
                self.assertEqual(bridge.engine.value_at(W.Key("parcel", "at")), "green")
                self.assertEqual(replay(bridge.initial, tuple(bridge.log)).pose, bridge.engine.pose)
                # The old parent mission is consumed, even if requested again.
                with self.assertRaises(ValueError):
                    bridge.deliver("delivery", "parcel", "alice", 5)
                # New exogenous event followed by a second, distinct mission.
                command = observe("alice", "green", 8)
                bridge.observe(event_for(command), command)
                second = bridge.deliver("delivery_two", "parcel", "alice", 2)
                self.assertTrue(second.complete)
                self.assertEqual(replay(bridge.initial, tuple(bridge.log)).pose, bridge.engine.pose)

    def test_empty_abstention_is_attempted_not_padding(self):
        bridge = Bridge(engine(), Client(Memory(S.config("empty", fixture())).checkpoint()))
        record = bridge.deliver("unknown", "parcel", "alice", 4)
        self.assertFalse(record.complete)
        self.assertEqual(record.score["reached_slots"], 1)
        self.assertEqual(record.score["valid_fraction"], 0)
        self.assertEqual(record.steps[0].records[0].action, W.Action("abstain"))
        self.assertEqual(bridge.engine.pose.clock, 1)
        self.assertEqual(replay(bridge.initial, tuple(bridge.log)).pose, bridge.engine.pose)

    def test_unknown_route_and_closed_route_do_not_leak_evaluator_defaults(self):
        memory = Memory(S.config("kv", fixture()))
        memory.observe(S.Key("parcel", "at"), "green", 1)
        goal = {"op": "goal", "time": 1, "item": {"lit": "parcel"},
                "recipient": {"lit": "alice"}, "position": "blue", "held": None}
        self.assertEqual(execute(memory, goal)["action"], {"kind": "abstain", "target": ""})
        memory.observe(S.Key("blue", "open", "green"), True, 2)
        goal["time"] = 2
        self.assertEqual(execute(memory, goal)["action"]["kind"], "abstain")
        memory.observe(S.Key("green", "restricted"), False, 3)
        goal["time"] = 3
        self.assertEqual(execute(memory, goal)["action"], {"kind": "move", "target": "green"})
        memory.observe(S.Key("blue", "open", "green"), False, 4)
        goal["time"] = 4
        self.assertEqual(execute(memory, goal)["action"]["kind"], "abstain")

    def test_semantic_read_ceiling(self):
        resolver = Resolver(Memory(S.config("kv", fixture())), 0, Tapes(), costs())
        for _ in range(64):
            self.assertIsNone(resolver.read(S.Key("alice", "at")))
        with self.assertRaises(ValueError):
            resolver.read(S.Key("alice", "at"))

    def test_invalid_action_and_tampered_resume_feedback_denominator(self):
        class Scripted:
            # Planted invalid action, not an alternative scientific arm.
            def call(self, command):
                return {"action": {"kind": "move", "target": "red"}}

        bridge = Bridge(engine(), Scripted())
        record = bridge.deliver("bad_route", "parcel", "alice", 3)
        self.assertFalse(record.complete)
        self.assertEqual(record.score["valid_steps"], 0)
        self.assertEqual(record.score["unexecuted_slots"], 2)
        replay(bridge.initial, tuple(bridge.log))
        row = record.steps[0].records[0]
        mutations = [replace(record, identity="wrong"),
                     replace(record, slots=0),
                     replace(record, steps=record.steps * 2, feedback=(None, None)),
                     replace(record, feedback=({"op": "reset"},)),
                     replace(record, steps=(replace(record.steps[0], records=(replace(row, action=None),)),))]
        for changed in mutations:
            with self.assertRaises(ValueError):
                replay(bridge.initial, (changed,))

    def test_unfinished_prefix_is_preserved_but_not_accepted_as_completed_replay(self):
        class Failing:
            calls = 0

            def call(self, command):
                self.calls += 1
                if self.calls == 1:
                    return {"action": {"kind": "move", "target": "green"}}
                raise RuntimeError("planted next-process failure")

        bridge = Bridge(engine(), Failing())
        with self.assertRaises(RuntimeError):
            bridge.deliver("interrupted", "parcel", "alice", 3)
        self.assertEqual(bridge.log[-1].score["reached_slots"], 1)
        self.assertEqual(bridge.log[-1].score["unexecuted_slots"], 2)
        self.assertFalse(bridge.log[-1].complete)
        self.assertEqual(bridge.log[-1].protocol_status, "failed")
        self.assertEqual(bridge.log[-1].failure_stage, "goal")
        with self.assertRaises(ValueError):
            replay(bridge.initial, tuple(bridge.log))

    def test_planner_actions_match_inherited_abi_without_normalization(self):
        memory = Memory(S.config("kv", fixture()))
        memory.observe(S.Key("parcel", "at"), "blue", 1)
        memory.observe(S.Key("alice", "at"), "blue", 2)
        goal = {"op": "goal", "time": 2, "item": {"lit": "parcel"},
                "recipient": {"lit": "alice"}, "position": "blue", "held": None}
        for held, kind in ((None, "pick"), ("parcel", "deliver")):
            goal["held"] = held
            action = execute(memory, goal)["action"]
            self.assertEqual(action, {"kind": kind, "target": ""})
            self.assertEqual(W.Action(**action), W.Action(kind))

    def test_first_goal_and_invalid_action_failure_keep_zero_step_census(self):
        class Broken:
            def __init__(self, malformed):
                self.malformed = malformed

            def call(self, command):
                if self.malformed:
                    return {"action": {"kind": "pick", "target": "parcel"}}
                raise RuntimeError("planted first-goal worker failure")

        for malformed in (False, True):
            bridge = Bridge(engine(), Broken(malformed))
            before = bridge.engine.pose
            with self.assertRaises(ValueError if malformed else RuntimeError):
                bridge.deliver("first_failure", "parcel", "alice", 4)
            record = bridge.log[0]
            self.assertEqual(record.score["planned_slots"], 4)
            self.assertEqual(record.score["reached_slots"], 0)
            self.assertEqual(record.score["unexecuted_slots"], 4)
            self.assertEqual(record.score["valid_fraction"], 0)
            self.assertFalse(record.complete)
            self.assertEqual(record.protocol_status, "failed")
            self.assertEqual(record.failure_stage, "action" if malformed else "goal")
            self.assertEqual(bridge.engine.pose, before)
            with self.assertRaises(ValueError):
                replay(bridge.initial, tuple(bridge.log))
            with self.assertRaises(ValueError):
                bridge.deliver("first_failure", "parcel", "alice", 4)

    def test_terminal_and_final_slot_feedback_failures_and_ack_tampering(self):
        class FeedbackClient:
            def __init__(self, fail_feedback):
                self.fail_feedback = fail_feedback
                self.goals = self.feedbacks = 0

            def call(self, command):
                if command["op"] == "goal":
                    self.goals += 1
                    return {"action": {"kind": "pick" if self.goals == 1 else "deliver", "target": ""}}
                self.feedbacks += 1
                if self.feedbacks == self.fail_feedback:
                    raise RuntimeError("planted feedback worker failure")
                return {"wrote": True, "unknown_destination": False}

        initial = engine()
        initial.ingest(W.Event(1, W.Key("parcel", "at"), "blue"))
        initial.ingest(W.Event(2, W.Key("alice", "at"), "blue"))
        for failed_feedback, slots, physical_complete in ((1, 1, False), (2, 2, True)):
            bridge = Bridge(initial, FeedbackClient(failed_feedback))
            with self.assertRaises(RuntimeError):
                bridge.deliver("feedback_failure", "parcel", "alice", slots)
            record = bridge.log[0]
            self.assertEqual(len(record.steps), slots)
            self.assertEqual(record.complete, physical_complete)
            self.assertEqual(record.protocol_status, "failed")
            self.assertEqual(record.failure_stage, "feedback")
            self.assertIs(record.feedback_ack[-1], False)
            self.assertEqual(bridge.engine.pose.clock, 2 + slots)
            self.assertEqual(bridge.engine.pose.held, None if physical_complete else "parcel")
            with self.assertRaises(ValueError):
                replay(bridge.initial, tuple(bridge.log))
        bridge = Bridge(initial, FeedbackClient(None))
        good = bridge.deliver("feedback_ok", "parcel", "alice", 2)
        self.assertTrue(good.complete)
        self.assertEqual(good.protocol_status, "complete")
        self.assertEqual(good.feedback_ack, (True, True))
        self.assertEqual(replay(bridge.initial, (good,)).pose, bridge.engine.pose)
        for bad in (replace(good, feedback_ack=(True, False)), replace(good, feedback_ack=(True,)),
                    replace(good, feedback_ack=(True, 1)), replace(good, protocol_status="running"),
                    replace(good, protocol_status="failed"), replace(good, failure_stage="feedback")):
            with self.assertRaises(ValueError):
                replay(bridge.initial, (bad,))


if __name__ == "__main__":
    unittest.main()
