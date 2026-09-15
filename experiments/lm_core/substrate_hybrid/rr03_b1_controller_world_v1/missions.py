"""Evaluator-only persistent single-agent missions and complete replay checking.

Not a worker interface, external authentication, or process confinement. Gold
history and the audit ledger must never be provided to language/memory workers.
"""
from copy import deepcopy
from dataclasses import dataclass

from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import world as W
from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import metrics as Q


@dataclass(frozen=True)
class Pose:
    clock: int
    position: str
    held: str | None

    def __post_init__(self):
        W.tick(self.clock)
        W.name(self.position)
        if self.held is not None:
            W.name(self.held)


@dataclass(frozen=True)
class Mission:
    identity: str
    item: str
    recipient: str
    slots: int
    actions: tuple[W.Action | None, ...]

    def __post_init__(self):
        Q.label(self.identity)
        W.name(self.item)
        W.name(self.recipient)
        if self.item == self.recipient:
            raise ValueError("item and recipient must differ")
        if type(self.slots) is not int or not 1 <= self.slots <= 64:
            raise ValueError("mission slots")
        if type(self.actions) is not tuple or len(self.actions) != self.slots:
            raise ValueError("exact action census")
        if any(a is not None and type(a) is not W.Action for a in self.actions):
            raise ValueError("action type")


@dataclass(frozen=True)
class Record:
    mission: str
    slot: int
    action: W.Action | None
    before: Pose
    after: Pose
    valid: bool
    complete: bool

    def __post_init__(self):
        Q.label(self.mission)
        if type(self.slot) is not int or not 0 <= self.slot < 64:
            raise ValueError("record slot")
        if self.action is not None and type(self.action) is not W.Action:
            raise ValueError("record action")
        if type(self.before) is not Pose or type(self.after) is not Pose:
            raise ValueError("record pose")
        if type(self.valid) is not bool or type(self.complete) is not bool:
            raise ValueError("record flags")


@dataclass(frozen=True)
class Outcome:
    records: tuple[Record, ...]
    valid_steps: int
    complete: bool

    def __post_init__(self):
        if (type(self.records) is not tuple or not self.records
                or any(type(row) is not Record for row in self.records)):
            raise ValueError("outcome records")
        if type(self.valid_steps) is not int or not 0 <= self.valid_steps <= len(self.records):
            raise ValueError("outcome valid count")
        if type(self.complete) is not bool:
            raise ValueError("outcome complete flag")


class Engine:
    def __init__(self, world, position):
        if type(world) is not W.World or position not in world.rooms:
            raise ValueError("initial evaluator world/position")
        self._world = deepcopy(world)
        self._position = position
        self._held = None
        self._missions = set()

    @property
    def pose(self):
        return Pose(self._world.clock, self._position, self._held)

    def value_at(self, key, at=None):
        return self._world.value_at(key, at)

    def ingest(self, event):
        if type(event) is not W.Event:
            raise ValueError("world event")
        if (self._held is not None and event.key == W.Key(self._held, "at")
                and event.value != self._position):
            raise ValueError("external relocation of held item")
        self._world.append(event)

    def run(self, mission):
        if type(mission) is not Mission or mission.identity in self._missions:
            raise ValueError("mission type or repeated identity")
        # Invalid tail or clock exhaustion must not partially mutate this engine.
        candidate = deepcopy(self)
        result = candidate._run(mission)
        self._world = candidate._world
        self._position = candidate._position
        self._held = candidate._held
        self._missions = candidate._missions
        return result

    def _run(self, mission):
        records, score_rows = [], []
        terminal = complete = False
        for slot, action in enumerate(mission.actions):
            before = self.pose
            if action is None:
                terminal = True
                records.append(Record(mission.identity, slot, None, before, before,
                                      False, complete))
                score_rows.append(None)
                continue
            if terminal:
                raise ValueError("resumed or post-completion tail")
            next_time = W.tick(before.clock + 1)
            carrying = self._held == mission.item
            transition = self._world.act(self._position, carrying, mission.item,
                                         mission.recipient, action)
            if action.kind == "pick" and self._held is not None:
                transition = W.Transition(self._position, carrying, False, False)
            if transition.valid:
                self._position = transition.position
                if action.kind == "pick":
                    self._held = mission.item
                moved_item = self._held
                if action.kind == "deliver":
                    moved_item = mission.item
                    self._held = None
                if moved_item is not None:
                    self._world.append(W.Event(next_time, W.Key(moved_item, "at"),
                                               self._position))
                else:
                    self._world.clock = next_time
            else:
                self._world.clock = next_time
            complete = transition.complete and transition.valid
            terminal = complete or not transition.valid
            records.append(Record(mission.identity, slot, action, before, self.pose,
                                  transition.valid, complete))
            score_rows.append((transition.valid, complete))
        self._missions.add(mission.identity)
        score = Q.mission_score(mission.slots, tuple(score_rows))
        return Outcome(tuple(records), score["valid_steps"], score["complete"])


def verify(initial, missions, outcomes):
    """Re-execute supplied actions, compare every field; leave initial untouched.

    The caller must bind the initial snapshot and Mission census to its frozen
    experiment. This verifies transitions, not the provenance of that input.
    """
    if type(initial) is not Engine or type(missions) is not tuple or type(outcomes) is not tuple:
        raise ValueError("immutable replay census")
    if not missions or len(missions) != len(outcomes):
        raise ValueError("missing/extra mission outcomes")
    replay = deepcopy(initial)
    for mission, claimed in zip(missions, outcomes, strict=True):
        if type(claimed) is not Outcome or claimed != replay.run(mission):
            raise ValueError("transition provenance mismatch")
    return replay
