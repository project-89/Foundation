"""Shared typed resolver and conservative planner, using only own memory."""
from . import schema as S
from .memory import Tapes, costs


def validate_time_selector(at):
    if at is None:
        return
    if type(at) is dict:
        S.fields(at, ("delta",))
        S.integer(at["delta"], -(2**31 - 1), 0)
    else:
        S.integer(at)


def validate_key(raw, depth=0):
    S.fields(raw, ("subject", "relation", "object"))
    if type(raw["relation"]) is not str or raw["relation"] not in ("at", "open", "restricted"):
        raise ValueError("relation grammar")
    validate_expr(raw["subject"], depth + 1)
    validate_expr(raw["object"], depth + 1)


def validate_expr(raw, depth=0):
    if depth > 8 or type(raw) is not dict or len(raw) != 1:
        raise ValueError("bounded expression grammar")
    if "lit" in raw:
        value = raw["lit"]
        if value is not None and type(value) is not bool:
            if value != "":
                S.name(value)
    elif "not" in raw:
        validate_expr(raw["not"], depth + 1)
    elif "ref" in raw:
        S.fields(raw["ref"], ("key", "at"))
        validate_key(raw["ref"]["key"], depth + 1)
        validate_time_selector(raw["ref"]["at"])
    else:
        raise ValueError("unknown expression operation")


def validate_command(command):
    if type(command) is not dict or type(command.get("op")) is not str:
        raise ValueError("command grammar")
    op = command["op"]
    if op == "reset":
        S.fields(command, ("op",))
        return
    if op == "observe":
        S.fields(command, ("op", "time", "key", "value"))
        validate_key(command["key"])
        validate_expr(command["value"])
    elif op == "query":
        S.fields(command, ("op", "time", "value"))
        validate_expr(command["value"])
    elif op == "goal":
        S.fields(command, ("op", "time", "item", "recipient", "position", "held"))
        validate_expr(command["item"])
        validate_expr(command["recipient"])
        S.name(command["position"])
        if command["held"] is not None:
            S.name(command["held"])
    else:
        raise ValueError("unknown command operation")
    S.integer(command["time"])


class Resolver:
    def __init__(self, memory, now, tapes, audit):
        self.memory, self.now, self.tapes, self.audit = memory, now, tapes, audit
        self.reads = 0

    def read(self, key, at=None):
        self.reads += 1
        if self.reads > 64:
            raise ValueError("semantic read ceiling")
        return self.memory.read(key, at, tapes=self.tapes, audit=self.audit)

    def key(self, raw):
        subject, obj = self.expr(raw["subject"]), self.expr(raw["object"])
        if subject is None or obj is None:
            return None
        key = S.Key(subject, raw["relation"], obj)
        self.memory.schema.index(key)
        return key

    def expr(self, raw):
        if "lit" in raw:
            return raw["lit"]
        if "not" in raw:
            value = self.expr(raw["not"])
            if value is None:
                return None
            if type(value) is not bool:
                raise ValueError("negation needs predicate")
            return not value
        ref = raw["ref"]
        at = ref["at"]
        if type(at) is dict:
            at = self.now + at["delta"]
        if at is not None and at > self.now:
            raise ValueError("future reference")
        key = self.key(ref["key"])
        if key is None or (at is not None and at < 0):
            return None
        return self.read(key, at)

    def plan(self, command):
        schema = self.memory.schema
        position, held = command["position"], command["held"]
        if position not in schema.rooms or (held is not None and held not in schema.items):
            raise ValueError("body pose outside schema")
        item, recipient = self.expr(command["item"]), self.expr(command["recipient"])
        abstain = {"kind": "abstain", "target": ""}
        if item is None or recipient is None:
            return abstain
        if item not in schema.items or recipient not in schema.people:
            raise ValueError("delivery roles")
        if held is not None and held != item:
            return abstain
        carrying = held == item
        destination = self.read(S.Key(recipient if carrying else item, "at"))
        if destination is None:
            return abstain
        if position == destination:
            return {"kind": "deliver" if carrying else "pick",
                    "target": recipient if carrying else item}
        # Per-call memoization contains only own reads and vanishes on return.
        restrictions = {}
        queue, visited = [(position, ())], {position}
        for room, path in queue:
            for source, target in schema.edges:
                if source != room or target in visited:
                    continue
                if self.read(S.Key(source, "open", target)) is not True:
                    continue
                if target not in restrictions:
                    restrictions[target] = self.read(S.Key(target, "restricted"))
                if restrictions[target] is not False:
                    continue
                next_path = path + (target,)
                if target == destination:
                    return {"kind": "move", "target": next_path[0]}
                visited.add(target)
                queue.append((target, next_path))
        return abstain


def execute(memory, command, *, tapes=None, audit=None):
    """Resolve transaction before the sole write; malformed input never writes."""
    validate_command(command)
    audit = costs() if audit is None else audit
    tapes = Tapes() if tapes is None else tapes
    if command["op"] == "reset":
        fresh = type(memory)(memory.config)
        memory.__dict__.update(fresh.__dict__)
        return {"reset": True}
    now = command["time"]
    S.integer(now, max(0, memory.clock + (command["op"] == "observe")))
    resolver = Resolver(memory, now, tapes, audit)
    if command["op"] == "query":
        return {"value": resolver.expr(command["value"])}
    if command["op"] == "goal":
        return {"action": resolver.plan(command)}
    key = resolver.key(command["key"])
    value = resolver.expr(command["value"])
    if key is None:
        return {"wrote": False, "unknown_destination": True}
    memory.observe(key, value, now, tapes=tapes, audit=audit)
    return {"wrote": memory.config["learning"] and memory.kind != "empty",
            "unknown_destination": False}
