"""Parent/evaluator only. Nothing in this module is imported by the worker."""
from copy import deepcopy
from dataclasses import dataclass

from . import schema as S
from .semantics import validate_command
from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import world as W
from experiments.lm_core.substrate_hybrid.rr03_b1_controller_world_v1 import missions as B1


@dataclass(frozen=True)
class ObservationRecord:
    event: W.Event
    command: dict


@dataclass(frozen=True)
class MissionRecord:
    identity: str
    item: str
    recipient: str
    slots: int
    steps: tuple[B1.Outcome, ...]
    feedback: tuple[dict | None, ...]
    feedback_ack: tuple[bool, ...]
    protocol_status: str
    failure_stage: str | None

    @property
    def complete(self):
        return bool(self.steps and self.steps[-1].complete)

    @property
    def score(self):
        valid = sum(out.valid_steps for out in self.steps)
        return {"planned_slots": self.slots, "reached_slots": len(self.steps),
                "valid_steps": valid, "unexecuted_slots": self.slots - len(self.steps),
                "valid_fraction": valid / self.slots, "complete": self.complete,
                "protocol_status": self.protocol_status}


def body_feedback(row, item):
    if not row.valid:
        return None
    sensed_item = item if row.action.kind == "deliver" else row.after.held
    if sensed_item is None:
        return None
    return {"op": "observe", "time": row.after.clock,
            "key": S.Key(sensed_item, "at").wire(), "value": {"lit": row.after.position}}


def identity_check(identity, item, recipient, slots):
    S.name(identity)
    if len(identity) > 24:
        raise ValueError("parent mission ID length")
    S.name(item)
    S.name(recipient)
    if item == recipient:
        raise ValueError("distinct mission roles")
    S.integer(slots, 1, 64)


def one_slot(identity, item, recipient, slot, action):
    return B1.Mission(f"{identity}_s{slot}", item, recipient, 1, (action,))


class Bridge:
    def __init__(self, engine, client):
        if type(engine) is not B1.Engine:
            raise ValueError("evaluator engine")
        self.initial = deepcopy(engine)
        self.engine = deepcopy(engine)
        self.client = client
        self.log = []
        self.used = set()

    def observe(self, event, command):
        validate_command(command)
        if command["op"] != "observe" or command["time"] != event.at:
            raise ValueError("observation event/command clock")
        candidate = deepcopy(self.engine)
        candidate.ingest(event)
        result = self.client.call(command)  # never pass event or evaluator to worker
        self.engine = candidate
        self.log.append(ObservationRecord(event, deepcopy(command)))
        return result

    def deliver(self, identity, item, recipient, slots):
        identity_check(identity, item, recipient, slots)
        if identity in self.used:
            raise ValueError("consumed parent mission")
        self.used.add(identity)
        steps, feedback, acknowledgements = [], [], []
        log_index = len(self.log)
        self.log.append(MissionRecord(identity, item, recipient, slots, (), (), (), "running", None))

        def save(status="running", failure_stage=None):
            record = MissionRecord(identity, item, recipient, slots, tuple(steps),
                tuple(deepcopy(feedback)), tuple(acknowledgements), status, failure_stage)
            self.log[log_index] = record
            return record

        stage = "goal"
        try:
            for slot in range(slots):
                stage = "goal"
                pose = self.engine.pose
                command = {"op": "goal", "time": pose.clock, "item": {"lit": item},
                           "recipient": {"lit": recipient}, "position": pose.position, "held": pose.held}
                result = self.client.call(command)
                stage = "action"
                S.fields(result, ("action",))
                S.fields(result["action"], ("kind", "target"))
                action = W.Action(**result["action"])
                outcome = self.engine.run(one_slot(identity, item, recipient, slot, action))
                steps.append(outcome)
                sensed = body_feedback(outcome.records[0], item)
                feedback.append(sensed)
                acknowledgements.append(sensed is None)
                save()  # executed world action survives even if required feedback fails
                if sensed is not None:
                    stage = "feedback"
                    reply = self.client.call(sensed)
                    S.fields(reply, ("wrote", "unknown_destination"))
                    if type(reply["wrote"]) is not bool or reply["unknown_destination"] is not False:
                        raise ValueError("invalid sensed-feedback acknowledgement")
                    acknowledgements[-1] = True
                    save()
                if outcome.complete or not outcome.records[0].valid:
                    break
        except BaseException:
            save("failed", stage)
            raise
        return save("complete")


def replay(initial, log):
    """Same-engine replay under trusted initial state AND outer invocation census.

    A self-supplied log cannot authenticate an entirely omitted invocation or
    forged self-consistent acknowledgements. No worker is re-executed here.
    """
    if type(initial) is not B1.Engine or type(log) is not tuple:
        raise ValueError("typed immutable replay census")
    engine = deepcopy(initial)
    used = set()
    for entry in log:
        if type(entry) is ObservationRecord:
            validate_command(entry.command)
            if entry.command["op"] != "observe" or entry.command["time"] != entry.event.at:
                raise ValueError("replay observation clock")
            engine.ingest(entry.event)
            continue
        if type(entry) is not MissionRecord:
            raise ValueError("replay record type")
        identity_check(entry.identity, entry.item, entry.recipient, entry.slots)
        if (entry.identity in used or type(entry.steps) is not tuple or type(entry.feedback) is not tuple
                or not 1 <= len(entry.steps) <= entry.slots or len(entry.steps) != len(entry.feedback)):
            raise ValueError("replay mission census")
        if (entry.protocol_status != "complete" or entry.failure_stage is not None
                or type(entry.feedback_ack) is not tuple or len(entry.feedback_ack) != len(entry.steps)
                or any(ack is not True for ack in entry.feedback_ack)):
            raise ValueError("failed/pending mission operation or feedback")
        used.add(entry.identity)
        terminal = False
        for slot, (claimed, sensed) in enumerate(zip(entry.steps, entry.feedback, strict=True)):
            if terminal or type(claimed) is not B1.Outcome or len(claimed.records) != 1:
                raise ValueError("resumed/invalid replay step")
            action = claimed.records[0].action
            if action is None:
                raise ValueError("unexecuted padding is not an attempted abstention")
            actual = engine.run(one_slot(entry.identity, entry.item, entry.recipient, slot, action))
            if claimed != actual or sensed != body_feedback(actual.records[0], entry.item):
                raise ValueError("replay action/feedback mismatch")
            terminal = actual.complete or not actual.records[0].valid
        # A process-failed prefix is preserved, but cannot pass completed-run replay.
        if len(entry.steps) < entry.slots and not terminal:
            raise ValueError("unfinished mission prefix")
    return engine
