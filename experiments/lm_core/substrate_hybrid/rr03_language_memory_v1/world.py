"""Evaluator-only versioned world and actual-action ruler; NEVER a worker API.

This module stores gold history deliberately. Memory and language workers must
not import it or receive its objects. These deterministic fixtures are not a
language benchmark, renderer, learner or production process boundary.
"""
from dataclasses import dataclass
import re


def name(value):
    if type(value) is not str or re.fullmatch(r"[a-z][a-z0-9_]{0,31}", value) is None:
        raise ValueError("invalid entity/relation identifier")
    return value


def tick(value):
    if type(value) is not int or not 0 <= value <= 2**31 - 1:
        raise ValueError("invalid time")
    return value


def fact_value(value):
    if type(value) is bool:
        return value
    return name(value)


@dataclass(frozen=True)
class Key:
    subject: str
    relation: str
    object: str = ""

    def __post_init__(self):
        name(self.subject)
        name(self.relation)
        if self.object != "":
            name(self.object)
        elif type(self.object) is not str:
            raise ValueError("invalid object")


@dataclass(frozen=True)
class Event:
    at: int
    key: Key
    value: str | bool

    def __post_init__(self):
        tick(self.at)
        if type(self.key) is not Key:
            raise ValueError("event key")
        fact_value(self.value)


@dataclass(frozen=True)
class Action:
    kind: str
    target: str = ""

    def __post_init__(self):
        if self.kind not in ("move", "pick", "deliver", "abstain"):
            raise ValueError("unknown action")
        if self.kind == "move":
            name(self.target)
        elif self.target != "" or type(self.target) is not str:
            raise ValueError("unexpected action target")


@dataclass(frozen=True)
class Transition:
    position: str
    carrying: bool
    complete: bool
    valid: bool


class World:
    def __init__(self, rooms, edges):
        if type(rooms) is not tuple or not rooms or len(rooms) != len(set(rooms)):
            raise ValueError("nonempty unique room tuple required")
        self.rooms = tuple(name(room) for room in rooms)
        if type(edges) is not tuple:
            raise ValueError("edge tuple required")
        for edge in edges:
            if (type(edge) is not tuple or len(edge) != 2 or edge[0] == edge[1]
                    or any(room not in self.rooms for room in edge)):
                raise ValueError("invalid directed edge")
        if len(edges) != len(set(edges)):
            raise ValueError("duplicate edge")
        self.edges = frozenset(edges)
        self.clock = 0
        self._history = []

    def append(self, event):
        if type(event) is not Event or event.at <= self.clock:
            raise ValueError("events must have strictly increasing effective times")
        key, value = event.key, event.value
        if key.relation == "at":
            if key.object or type(value) is not str or value not in self.rooms:
                raise ValueError("location fact")
        elif key.relation == "open":
            if type(value) is not bool or (key.subject, key.object) not in self.edges:
                raise ValueError("passage fact")
        elif key.relation == "restricted":
            if key.object or key.subject not in self.rooms or type(value) is not bool:
                raise ValueError("restriction fact")
        self._history.append(event)
        self.clock = event.at

    def value_at(self, key, at=None):
        if type(key) is not Key:
            raise ValueError("query key")
        time = self.clock if at is None else tick(at)
        if time > self.clock:
            raise ValueError("future query")
        for event in reversed(self._history):
            if event.at <= time and event.key == key:
                return event.value
        return None

    def copy_reference(self, at, destination, source, source_at):
        """Gold fixture constructor, not a semantic resolver available to arms."""
        value = self.value_at(source, source_at)
        if value is None:
            raise ValueError("cannot resolve unknown reference")
        self.append(Event(at, destination, value))

    def act(self, position, carrying, item, recipient, action):
        name(position)
        name(item)
        name(recipient)
        if position not in self.rooms or type(carrying) is not bool or type(action) is not Action:
            raise ValueError("invalid mission state")
        if action.kind == "move":
            target = action.target
            # Public initial convention: topology edges open, rooms unrestricted.
            valid = ((position, target) in self.edges
                     and self.value_at(Key(position, "open", target)) is not False
                     and self.value_at(Key(target, "restricted")) is not True)
            return Transition(target if valid else position, carrying, False, valid)
        if action.kind == "pick":
            valid = not carrying and self.value_at(Key(item, "at")) == position
            return Transition(position, carrying or valid, False, valid)
        if action.kind == "deliver":
            valid = carrying and self.value_at(Key(recipient, "at")) == position
            return Transition(position, carrying and not valid, valid, valid)
        return Transition(position, carrying, False, False)
