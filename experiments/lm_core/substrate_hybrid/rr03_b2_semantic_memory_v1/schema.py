"""Public finite types. Deliberately independent of evaluator world.py."""
from dataclasses import dataclass
import json
import re

MAX_BYTES = 1024 * 1024


def integer(value, low=0, high=2**31 - 1):
    if type(value) is not int or not low <= value <= high:
        raise ValueError("integer outside public bounds")
    return value


def fields(value, names):
    if type(value) is not dict or set(value) != set(names):
        raise ValueError("closed object fields")


def name(value):
    if type(value) is not str or re.fullmatch(r"[a-z][a-z0-9_]{0,31}", value) is None:
        raise ValueError("canonical name")
    return value


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def loads(data, limit=2 * MAX_BYTES):
    if type(data) is not bytes or len(data) > limit:
        raise ValueError("bounded JSON bytes")

    def pairs(rows):
        result = {}
        for key, value in rows:
            if key in result:
                raise ValueError("duplicate JSON field")
            result[key] = value
        return result

    def nonfinite(_):
        raise ValueError("nonfinite JSON constant")

    try:
        return json.loads(data.decode("ascii"), object_pairs_hook=pairs,
                          parse_constant=nonfinite)
    except (UnicodeError, RecursionError) as error:
        raise ValueError("invalid JSON encoding/depth") from error


@dataclass(frozen=True)
class Key:
    subject: str
    relation: str
    object: str = ""

    def wire(self):
        return {"subject": {"lit": self.subject}, "relation": self.relation,
                "object": {"lit": self.object}}


@dataclass(frozen=True)
class Schema:
    rooms: tuple[str, ...]
    people: tuple[str, ...]
    items: tuple[str, ...]
    edges: tuple[tuple[str, str], ...]

    def __post_init__(self):
        for values in (self.rooms, self.people, self.items):
            if type(values) is not tuple or any(name(x) != x for x in values):
                raise ValueError("canonical vocabulary")
            if tuple(sorted(set(values))) != values:
                raise ValueError("sorted unique vocabulary")
        all_names = self.rooms + self.people + self.items
        if len(set(all_names)) != len(all_names):
            raise ValueError("disjoint role vocabularies")
        integer(len(self.rooms), 1, 32)
        integer(len(self.people) + len(self.items), 1, 64)
        if (type(self.edges) is not tuple or any(type(e) is not tuple or len(e) != 2
                or e[0] not in self.rooms or e[1] not in self.rooms or e[0] == e[1]
                for e in self.edges) or tuple(sorted(set(self.edges))) != self.edges):
            raise ValueError("sorted unique directed topology")
        integer(len(self.keys), 1, 512)

    @property
    def keys(self):
        return (tuple(Key(x, "at") for x in self.people + self.items)
                + tuple(Key(a, "open", b) for a, b in self.edges)
                + tuple(Key(r, "restricted") for r in self.rooms))

    @property
    def bits(self):
        return (len(self.rooms) + 2).bit_length()

    def index(self, key):
        if type(key) is not Key or key not in self.keys:
            raise ValueError("key outside public schema")
        return self.keys.index(key)

    def encode(self, key, value):
        self.index(key)
        if value is None:
            return 0
        if key.relation == "at":
            if type(value) is not str or value not in self.rooms:
                raise ValueError("location needs room or unknown")
            return 3 + self.rooms.index(value)
        if type(value) is not bool:
            raise ValueError("predicate needs boolean or unknown")
        return 2 if value else 1

    def decode(self, key, code):
        self.index(key)
        integer(code, 0, 2**self.bits - 1)
        if code == 0:
            return None
        if key.relation == "at":
            return self.rooms[code - 3] if 3 <= code < 3 + len(self.rooms) else None
        return {1: False, 2: True}.get(code)

    def wire(self):
        return {"rooms": list(self.rooms), "people": list(self.people),
                "items": list(self.items), "edges": [list(e) for e in self.edges]}

    @classmethod
    def from_wire(cls, raw):
        fields(raw, ("rooms", "people", "items", "edges"))
        if any(type(raw[k]) is not list for k in raw):
            raise ValueError("schema arrays")
        if any(type(e) is not list for e in raw["edges"]):
            raise ValueError("edge arrays")
        return cls(tuple(raw["rooms"]), tuple(raw["people"]), tuple(raw["items"]),
                   tuple(tuple(e) for e in raw["edges"]))


def config(kind, schema, byte_budget=16384, learning=True, **options):
    result = {"kind": kind, "schema": schema.wire(), "byte_budget": byte_budget,
              "learning": learning, **options}
    validate_config(result)
    return result


def validate_config(raw):
    if type(raw) is not dict or type(raw.get("kind")) is not str:
        raise ValueError("memory config")
    kind = raw["kind"]
    if kind not in ("bank", "kv", "retrieval", "attention", "recurrent", "empty"):
        raise ValueError("memory kind")
    extra = {"dimension", "history_slots"} if kind in ("bank", "recurrent") else set()
    if kind == "bank":
        extra.add("support")
    fields(raw, {"kind", "schema", "byte_budget", "learning"} | extra)
    schema = Schema.from_wire(raw["schema"])
    integer(raw["byte_budget"], 1, MAX_BYTES)
    if type(raw["learning"]) is not bool:
        raise ValueError("learning flag")
    if extra:
        integer(raw["dimension"], 1, 4096)
        integer(raw["history_slots"], 1, 512)
        integer((len(schema.keys) + raw["history_slots"]) * schema.bits, 1, 65536)
    if kind == "bank" and (type(raw["support"]) is not int
            or raw["support"] not in (1, 4) or raw["support"] > raw["dimension"]):
        raise ValueError("bank support")
    return schema
