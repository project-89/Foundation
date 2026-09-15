"""Evaluator-only chronological memory experiment with complete outer census."""
import base64
from copy import deepcopy
from dataclasses import asdict
from hashlib import sha256
import time

from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1.client import Client
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1.memory import Memory
from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1.mission_bridge import Bridge, replay
from experiments.lm_core.substrate_hybrid.rr03_b1_controller_world_v1.missions import Engine
from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import world as W
from . import corpus as C
from . import grammar

ARMS = ("bank", "kv", "retrieval", "attention", "recurrent", "empty", "grammar_kv",
        "oracle_kv", "no_writes_bank", "reset_bank", "mismatched_bank")


def configuration(arm, schema):
    if arm not in ARMS:
        raise ValueError("frozen arm")
    kind = "bank" if arm.endswith("_bank") else "kv" if arm.endswith("_kv") else arm
    extra = {"dimension": 128, "history_slots": 8} if kind in ("bank", "recurrent") else {}
    if kind == "bank":
        extra["support"] = 4
    return S.config(kind, schema, byte_budget=16384, learning=arm != "no_writes_bank", **extra)


def expected_census():
    return tuple(f"{arm}:{row.identity}" for arm in ARMS for row in C.census())


class TrackedClient:
    """Parent audit wrapper; only accepted Client's checkpoint/command enter child."""
    def __init__(self, checkpoint, budget, emit, capture, prefix, reset_goals=False):
        self.client = Client(checkpoint)
        self.budget, self.emit, self.prefix = budget, emit, prefix
        self.capture = capture
        self.sequence = 0
        self.reset_goals = reset_goals

    @property
    def checkpoint(self):
        return self.client.checkpoint

    def call(self, command):
        if self.reset_goals and command.get("op") == "goal":
            self._call({"op": "reset"})
        return self._call(command)

    def _call(self, command):
        self.sequence += 1
        identity = f"{self.prefix}:{self.sequence}"
        self.budget.check()
        # The inherited synchronous supervisor owns a hard 60-second command
        # ceiling; reserve that much within this experiment's shared deadline.
        if self.budget.deadline - time.monotonic() < 60:
            raise TimeoutError("insufficient shared time for bounded memory call")
        before = self.checkpoint
        self.emit("operations", {"identity": identity, "stage": "started", "command": command,
            "checkpoint_before": base64.b64encode(before).decode("ascii"),
            "before_sha256": sha256(before).hexdigest(), "before_bytes": len(before)})
        span = {}
        try:
            with self.capture() as span:
                result = self.client.call(command)
            self.budget.check()
        except BaseException as error:
            self.emit("operations", {"identity": identity, "stage": "failed",
                                     "raw_span": span,
                                     "error": type(error).__name__ + ": " + str(error)})
            raise
        self.emit("operations", {"identity": identity, "stage": "complete", "result": result,
            "raw_span": span,
            "checkpoint_after": base64.b64encode(self.checkpoint).decode("ascii"),
            "audit": self.client.audits[-1]})
        return result


class Experiment:
    def __init__(self, parsed, budget, emit, capture):
        if set(parsed) != {r.identity for r in C.census()}:
            raise ValueError("complete externally fixed model census required")
        self.parsed, self.budget, self.emit = parsed, budget, emit
        self.capture = capture
        self.completed = set()

    def command(self, arm, row, schema):
        if arm == "oracle_kv":
            return deepcopy(row.expected)
        if arm == "grammar_kv":
            return grammar.translate(row.language_input(schema))
        key = row.identity
        if arm == "mismatched_bank" and row.kind == "observe":
            paired = row.lineage[:-1] + str(1 - int(row.lineage[-1]))
            key = paired + row.identity[len(row.lineage):]
        return deepcopy(self.parsed[key])

    def record(self, arm, row, result):
        identity = f"{arm}:{row.identity}"
        if identity in self.completed or identity not in expected_census():
            raise ValueError("duplicate or extra scored identity")
        self.emit("scores", {"identity": identity, "arm": arm, "lineage": row.lineage,
                            "kind": row.kind, "cohort": row.cohort, **result})
        self.completed.add(identity)

    def lineage(self, arm, lineage):
        schema = C.schema_for(lineage)
        client = TrackedClient(Memory(configuration(arm, schema)).checkpoint(),
                               self.budget, self.emit, self.capture, f"{arm}:{lineage}:train")
        world = W.World(schema.rooms, schema.edges)
        for row in C.lineage_rows(lineage):
            self.budget.check()
            command = self.command(arm, row, schema)
            self.emit("opportunities", {"identity": f"{arm}:{row.identity}",
                                        "command": command, "kind": row.kind})
            if row.event is not None:
                world.append(row.event)  # always independent of parsed command
            valid = isinstance(command, dict)
            if row.kind in ("observe", "query"):
                valid = valid and command.get("op") == row.kind and command.get("time") == row.now
            else:
                valid = valid and set(command) == {"item", "recipient"}
            if not valid:
                result = {"status": "language_error", "correct": False, "covered": False}
                if row.kind == "mission":
                    result.update(planned_slots=12, reached_slots=0, valid_steps=0,
                                  unexecuted_slots=12, complete=False, trace=None)
                self.record(arm, row, result)
                continue
            if row.kind == "observe":
                reply = client.call(command)
                S.fields(reply, ("wrote", "unknown_destination"))
                self.record(arm, row, {"status": "executed", "correct": command == row.expected,
                                      "reply": reply, "covered": True})
            elif row.kind == "query":
                active = client
                if arm == "reset_bank":
                    active = TrackedClient(client.checkpoint, self.budget, self.emit, self.capture,
                                            f"{arm}:{row.identity}:reset")
                    active.call({"op": "reset"})
                reply = active.call(command)
                S.fields(reply, ("value",))
                self.record(arm, row, {"status": "executed", "value": reply["value"],
                    "gold": row.answer, "answerable": row.answer is not None,
                    "correct": reply["value"] == row.answer, "covered": reply["value"] is not None,
                    "semantic_parse_correct": command == row.expected})
            else:
                active = client
                if arm == "reset_bank":
                    active = TrackedClient(client.checkpoint, self.budget, self.emit, self.capture,
                        f"{arm}:{row.identity}:reset", reset_goals=True)
                item, recipient = command["item"].get("lit"), command["recipient"].get("lit")
                if item not in schema.items or recipient not in schema.people:
                    raise ValueError("compiled mission role boundary")
                bridge = Bridge(Engine(world, "atrium"), active)
                try:
                    trace = bridge.deliver(row.identity, item, recipient, 12)
                except BaseException:
                    self.emit("mission_failures", {"identity": f"{arm}:{row.identity}",
                        "trace": [asdict(t) for t in bridge.log], "planned_slots": 12})
                    raise
                replay(bridge.initial, tuple(bridge.log))  # actions only; no memory rerun
                self.record(arm, row, {"status": "executed", **trace.score,
                    "correct": trace.complete and command == row.expected,
                    "covered": bool(trace.steps), "semantic_parse_correct": command == row.expected,
                    "trace": asdict(trace)})

    def run(self):
        for arm in ARMS:
            for lineage in C.LINEAGES:
                self.lineage(arm, lineage)
        if self.completed != set(expected_census()):
            raise ValueError("missing scored identities")
