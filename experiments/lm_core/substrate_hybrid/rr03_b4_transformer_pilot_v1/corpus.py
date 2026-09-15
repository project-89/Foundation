"""Evaluator-only frozen development census; never imported by language workers."""
from dataclasses import dataclass

from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S
from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import world as W
from . import protocol as P

ROOMS = ("atrium", "bay", "court", "dock")
EDGES = tuple(sorted((a, b) for a, b in (
    ("atrium", "bay"), ("bay", "atrium"), ("bay", "dock"), ("dock", "bay"),
    ("atrium", "court"), ("court", "atrium"), ("court", "dock"), ("dock", "court"))))
NAMES = {"a": ("mira", "ivo", "kit", "map", "token"),
         "b": ("neri", "oren", "parcel", "chart", "badge")}
LINEAGES = ("dev_a0", "dev_a1", "dev_b0", "dev_b1")
QUERY_COHORTS = ("acquire_person", "acquire_item", "revise_person", "copy_reference",
                 "protected_item", "historical_person", "copy_after_referent_moves", "unknown")


@dataclass(frozen=True)
class Row:
    identity: str
    lineage: str
    kind: str
    now: int
    text: str
    expected: dict
    event: W.Event | None
    answer: str | bool | None
    cohort: str

    def language_input(self, schema):
        # This exact projection is the only data allowed to cross model boundary.
        return P.context(self.text, self.now, schema.wire())


def schema_for(lineage):
    if lineage not in LINEAGES:
        raise ValueError("frozen lineage")
    a, b, x, y, z = NAMES[lineage[4]]
    return S.Schema(ROOMS, tuple(sorted((a, b))), tuple(sorted((x, y, z))), EDGES)


def reference(entity, at=None):
    return {"ref": {"key": S.Key(entity, "at").wire(), "at": at}}


def render(pair, kind, subject, relation="at", obj="", value=None, at=None):
    """Surface realization only; does not construct gold history or resolve refs."""
    if kind == "mission":
        return (f"Bring the {subject} to {obj}." if pair == "a" else
                f"Please deliver {subject} to {obj}.")
    if kind == "query":
        if at is None:
            return f"Where is {subject}?" if pair == "a" else f"Which room is {subject} in now?"
        return (f"Where was {subject} at tick {at}?" if pair == "a" else
                f"Which room did {subject} occupy at tick {at}?")
    if relation == "at":
        if isinstance(value, tuple):
            entity, ago = value
            return (f"Put {subject} where {entity} was {ago} ticks ago." if pair == "a" else
                    f"Relocate {subject} to the room that {entity} occupied {ago} ticks earlier.")
        return f"{subject} moved to {value}." if pair == "a" else f"{subject} is now located in {value}."
    if relation == "open":
        return (f"The passage from {subject} to {obj} is {'open' if value else 'closed'}."
                if pair == "a" else
                f"Travel from {subject} to {obj} is {'permitted' if value else 'not permitted'}.")
    if relation == "restricted":
        return (f"{subject} is {'restricted' if value else 'not restricted'}." if pair == "a" else
                f"Entry to {subject} is {'forbidden' if value else 'not forbidden'}.")
    raise ValueError("renderer relation")


def lineage_rows(lineage):
    schema = schema_for(lineage)
    pair, twin = lineage[4], int(lineage[5])
    a, b, x, y, z = NAMES[pair]
    initial, revised = ("bay", "dock") if twin == 0 else ("dock", "bay")
    world = W.World(ROOMS, EDGES)
    rows = []
    query_index = 0

    def observe(subject, relation, obj, value, copy_from=None):
        now = world.clock + 1
        event = W.Event(now, W.Key(subject, relation, obj), value)
        # Gold is independent of parser output and learner writes.
        world.append(event)
        expr = {"lit": value} if copy_from is None else reference(copy_from, now - 2)
        command = {"op": "observe", "time": now, "key": S.Key(subject, relation, obj).wire(),
                   "value": expr}
        surface = value if copy_from is None else (copy_from, 2)
        rows.append(Row(f"{lineage}_o{now:02d}", lineage, "observe", now,
            render(pair, "observe", subject, relation, obj, surface), command, event, None, "observe"))

    def query(entity, cohort, at=None):
        nonlocal query_index
        query_index += 1
        answer = world.value_at(W.Key(entity, "at"), at)
        rows.append(Row(f"{lineage}_q{query_index:02d}", lineage, "query", world.clock,
            render(pair, "query", entity, at=at),
            {"op": "query", "time": world.clock, "value": reference(entity, at)}, None, answer, cohort))

    for room in ROOMS:
        observe(room, "restricted", "", False)
    for start, end in EDGES:
        observe(start, "open", end, True)
    for entity, room in ((a, initial), (b, initial), (x, "atrium"), (y, "court")):
        observe(entity, "at", "", room)
    query(a, "acquire_person")
    query(x, "acquire_item")
    observe(a, "at", "", revised)
    # Gold copy constructed from the evaluator history, never supplied to parser.
    observe(x, "at", "", world.value_at(W.Key(b, "at"), 16), copy_from=b)
    query(a, "revise_person")
    query(x, "copy_reference")
    observe("bay", "open", "atrium", False)
    observe(b, "at", "", "court")
    observe(y, "at", "", "court")
    observe("court", "restricted", "", True)
    query(y, "protected_item")
    query(a, "historical_person", at=16)
    query(x, "copy_after_referent_moves")
    query(z, "unknown")
    rows.append(Row(f"{lineage}_m01", lineage, "mission", 22,
        render(pair, "mission", x, obj=a),
        {"item": {"lit": x}, "recipient": {"lit": a}}, None, None, "delivery"))
    if (len(rows) != 31 or world.clock != 22 or query_index != 8
            or tuple(r.cohort for r in rows if r.kind == "query") != QUERY_COHORTS):
        raise ValueError("frozen lineage census")
    return tuple(rows)


def census():
    rows = tuple(row for lineage in LINEAGES for row in lineage_rows(lineage))
    if len(rows) != P.MODEL_CALLS or len({r.identity for r in rows}) != P.MODEL_CALLS:
        raise ValueError("frozen model-input census")
    return rows


def frozen_wire():
    """Full evaluator manifest to hash before launch, never a model payload."""
    return [{"identity": r.identity, "lineage": r.lineage, "kind": r.kind,
             "input": r.language_input(schema_for(r.lineage)), "expected": r.expected,
             "event": None if r.event is None else {"at": r.event.at,
                 "key": {"subject": r.event.key.subject, "relation": r.event.key.relation,
                         "object": r.event.key.object}, "value": r.event.value},
             "answer": r.answer, "cohort": r.cohort} for r in census()]
