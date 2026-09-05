"""Restricted, exact-symbolic deterministic update; no clock or sampled events."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


class BridgeError(ValueError):
    """An input is malformed or outside the checked two-level scalar slice."""


def natural(value: Any, label: str) -> int:
    if type(value) is not int or value < 0:
        raise BridgeError(f"{label} must be a nonnegative integer")
    return value


def phase_word(value: Any, size: int) -> tuple[int, ...]:
    if type(value) is not list or len(value) != size:
        raise BridgeError("phase carrier mismatch")
    if any(type(x) is not int or not 0 <= x < 4 for x in value):
        raise BridgeError("phase is not a Z4 word")
    return tuple(value)


def exact_keys(value: Any, keys: set[str]) -> None:
    if type(value) is not dict or set(value) != keys:
        raise BridgeError(f"expected exactly {sorted(keys)}")


@dataclass(frozen=True)
class Record:
    action: int
    before: tuple[int, ...]
    after: tuple[int, ...]

    def data(self) -> dict[str, Any]:
        return {"action": self.action, "before": list(self.before), "after": list(self.after)}


@dataclass(frozen=True)
class State:
    volume: int
    budget: int
    phase: tuple[int, ...]
    history: tuple[Record, ...] = ()

    def data(self) -> dict[str, Any]:
        return {"volume": self.volume, "budget": self.budget,
                "phase": list(self.phase), "history": [r.data() for r in self.history]}


def parse_state(raw: Any) -> State:
    exact_keys(raw, {"volume", "budget", "phase", "history"})
    volume, budget = natural(raw["volume"], "volume"), natural(raw["budget"], "budget")
    if volume > 16 or budget > volume:
        raise BridgeError("requires budget <= volume <= 16")
    size = 2 * volume + 2
    phase = phase_word(raw["phase"], size)
    if type(raw["history"]) is not list or len(raw["history"]) > budget:
        raise BridgeError("invalid bounded history")
    records = []
    for row in raw["history"]:
        exact_keys(row, {"action", "before", "after"})
        action = natural(row["action"], "record action")
        if action >= volume:
            raise BridgeError("record action outside task carrier")
        records.append(Record(action, phase_word(row["before"], size),
                              phase_word(row["after"], size)))
    state = State(volume, budget, phase, tuple(records))
    decode(state)
    return state


def star(task: int) -> tuple[int, int, int, int]:
    return 2 * task + 1, max(0, 2 * task - 1), 2 * task + 2, 2 * task + 3


def edges(task: int) -> tuple[tuple[int, int], ...]:
    center, *arms = star(task)
    return tuple(tuple(sorted((center, arm))) for arm in arms)


def initial_field(volume: int) -> dict[tuple[int, int], int]:
    # Values are coefficients t in a + t*d, not floating-point couplings.
    result = {(max(0, 2 * q - 1), 2 * q + 1): 0 if q == 0 else (q - 1) % 2
              for q in range(volume + 1)}
    result.update({(2 * k + 1, 2 * k + 2): k % 2 for k in range(volume)})
    return result


def hot_error(error_in_d_units: int) -> bool:
    return abs(error_in_d_units) > 7


def policy(volume: int, field: dict[tuple[int, int], int]) -> int | None:
    hot = []
    for task in range(volume):
        sign = 1 if task % 2 == 0 else -1
        residual = 3 + 5 * sign - 2 * sum(field[edge] for edge in edges(task))
        if hot_error(residual):
            hot.append(task)
    return hot[0] if len(hot) == 1 else None


def aligned(task: int, phase: tuple[int, ...]) -> bool:
    center, *arms = star(task)
    expected = 1 if task % 2 == 0 else 0
    cosine = (1, 0, -1, 0)
    return all(cosine[(phase[center] - phase[arm]) % 4] == expected for arm in arms)


def is_move(before: tuple[int, ...], after: tuple[int, ...]) -> bool:
    changed = [i for i, (a, b) in enumerate(zip(before, after)) if a != b]
    return (len(before) == len(after) and len(changed) == 1
            and (after[changed[0]] - before[changed[0]]) % 4 in (1, 3))


def actuate(field: dict[tuple[int, int], int], task: int,
            destination: tuple[int, ...]) -> dict[tuple[int, int], int]:
    selected = edges(task)
    if not aligned(task, destination) or any(field[e] != task % 2 for e in selected):
        raise BridgeError("CLR reduction premises fail; generic real actuator is not implemented")
    updated = dict(field)
    for edge in selected:
        updated[edge] = 1 - field[edge]
    return updated


def decode(state: State) -> dict[tuple[int, int], int]:
    field = initial_field(state.volume)
    for record in state.history:
        if policy(state.volume, field) != record.action:
            raise BridgeError("record action was not the field-derived policy")
        if not is_move(record.before, record.after) or not aligned(record.action, record.after):
            raise BridgeError("record fails the local write gate")
        field = actuate(field, record.action, record.after)
    return field


def proposed_phase(state: State, raw: Any) -> tuple[int, ...]:
    exact_keys(raw, {"site", "forward"})
    site = natural(raw["site"], "site")
    if site >= len(state.phase) or type(raw["forward"]) is not bool:
        raise BridgeError("invalid site/direction address")
    result = list(state.phase)
    result[site] = (result[site] + (1 if raw["forward"] else -1)) % 4
    return tuple(result)


def advance(state: State, action: int | None, after: tuple[int, ...]) -> State:
    if len(state.history) == state.budget or state.phase == after:
        return state
    selected = policy(state.volume, decode(state))
    accept = (action is not None and action == selected
              and is_move(state.phase, after) and aligned(action, after))
    history = state.history
    if accept:
        actuate(decode(state), action, after)  # Check reduction before appending.
        history += (Record(action, state.phase, after),)
    return State(state.volume, state.budget, after, history)


def snapshot(state: State) -> dict[str, Any]:
    field = decode(state)
    directed = sorted([i, j, tag] for (a, b), tag in field.items()
                      for i, j in ((a, b), (b, a)))
    return {**state.data(), "count": len(state.history),
            "policy": policy(state.volume, field), "coupling": directed}


def produce(raw: Any) -> dict[str, Any]:
    if type(raw) is not dict or set(raw) not in ({"state", "proposal"},
                                                {"state", "proposal", "action"}):
        raise BridgeError("invalid transition input")
    state = parse_state(raw["state"])
    destination = proposed_phase(state, raw["proposal"])
    selected = policy(state.volume, decode(state))
    action = raw.get("action", selected)
    if action is not None and (type(action) is not int or not 0 <= action < state.volume):
        raise BridgeError("invalid supplied action")
    updated = advance(state, action, destination)
    return {
        "schema_version": 1, "kind": "finite_addressed_update",
        "event_source": "externally_addressed_not_sampled",
        "scientific_credit": False, "sampled_path_law": False,
        "before": snapshot(state), "proposal": dict(raw["proposal"]),
        "proposed_phase": list(destination), "supplied_action": action,
        "write_accepted": len(updated.history) == len(state.history) + 1,
        "after": snapshot(updated),
    }
