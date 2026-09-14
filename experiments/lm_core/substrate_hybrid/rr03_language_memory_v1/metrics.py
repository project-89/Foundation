"""Exact frozen-census rulers; no inference, selection or world generation."""
from dataclasses import dataclass


def label(value):
    if type(value) is not str or not value or len(value) > 128:
        raise ValueError("invalid census label")


def answer(value):
    if value is not None and type(value) not in (str, bool):
        raise ValueError("invalid answer type")
    if type(value) is str and (not value or len(value) > 128):
        raise ValueError("invalid answer text")


@dataclass(frozen=True)
class Query:
    identity: str
    lineage: str
    phase: str
    cohort: str
    truth: str | bool | None

    def __post_init__(self):
        for value in (self.identity, self.lineage, self.phase, self.cohort):
            label(value)
        answer(self.truth)


@dataclass(frozen=True)
class Response:
    identity: str
    value: str | bool | None

    def __post_init__(self):
        label(self.identity)
        answer(self.value)


def score(expected, responses):
    if type(expected) is not tuple or not expected or any(type(q) is not Query for q in expected):
        raise ValueError("nonempty immutable query census required")
    if type(responses) is not tuple or any(type(r) is not Response for r in responses):
        raise ValueError("immutable response census required")
    ids = [q.identity for q in expected]
    got = [r.identity for r in responses]
    if len(ids) != len(set(ids)) or len(got) != len(set(got)) or set(ids) != set(got):
        raise ValueError("missing, extra or duplicate census identity")
    by_id = {r.identity: r.value for r in responses}
    groups = {}
    for query in expected:
        group = groups.setdefault((query.lineage, query.phase, query.cohort),
                                  dict(total=0, answerable=0, correct=0,
                                       answerable_abstentions=0, unknown=0,
                                       unknown_abstentions=0))
        value = by_id[query.identity]
        group["total"] += 1
        if query.truth is None:
            group["unknown"] += 1
            group["unknown_abstentions"] += int(value is None)
        else:
            group["answerable"] += 1
            group["correct"] += int(type(value) is type(query.truth) and value == query.truth)
            group["answerable_abstentions"] += int(value is None)
    return groups


def mission_score(slots, rows):
    """Rows include every fixed step; None pads a terminal/stopped trajectory.

    This ruler validates census, not the provenance of booleans: a production
    scorer must derive validity/completion from actual World.act transitions.
    """
    if type(slots) is not int or not 1 <= slots <= 64 or type(rows) is not tuple or len(rows) != slots:
        raise ValueError("mission slot census")
    stopped = False
    completed = False
    valid_count = 0
    for row in rows:
        if row is None:
            if not completed:
                stopped = True
            continue
        if stopped or completed or type(row) is not tuple or len(row) != 2:
            raise ValueError("resumed tail, post-completion action or malformed row")
        valid, delivered = row
        if type(valid) is not bool or type(delivered) is not bool or (delivered and not valid):
            raise ValueError("invalid transition evidence")
        valid_count += int(valid)
        completed = delivered
    return {"steps": slots, "valid_steps": valid_count,
            "complete": completed and not stopped and
            valid_count == sum(row is not None for row in rows)}
