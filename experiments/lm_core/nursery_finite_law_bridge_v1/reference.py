"""Independent full-directed-matrix reconstruction. Never imports bridge.py."""

from __future__ import annotations

from copy import deepcopy
from typing import Any


class ReferenceError(ValueError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ReferenceError(message)


def _word(values: Any, n: int) -> None:
    require(type(values) is list and len(values) == n, "wrong phase size")
    require(all(type(v) is int and v in range(4) for v in values), "invalid phase")


def _neighbors(task: int) -> tuple[int, list[int]]:
    return 2 * task + 1, [0 if task == 0 else 2 * task - 1,
                         2 * task + 2, 2 * task + 3]


def _initial(m: int) -> list[list[tuple[int, int]]]:
    n = 2 * m + 2
    matrix = [[(0, 0) for _ in range(n)] for _ in range(n)]
    spine = [0] + list(range(1, n, 2))
    for index, (i, j) in enumerate(zip(spine, spine[1:])):
        coefficient = 0 if index == 0 else (index - 1) % 2
        matrix[i][j] = matrix[j][i] = (2, coefficient)
    for task in range(m):
        i, j = 2 * task + 1, 2 * task + 2
        matrix[i][j] = matrix[j][i] = (2, task % 2)
    return matrix


def _select(matrix: list[list[tuple[int, int]]]) -> int | None:
    hot = []
    for task in range((len(matrix) - 2) // 2):
        center, arms = _neighbors(task)
        observed_constant, observed_d = 0, 0
        for arm in arms:
            for row, column in ((center, arm), (arm, center)):
                c, d = matrix[row][column]
                observed_constant += c
                observed_d += d
        # 3*(a+b) +/- 5*d with a=2 and b=2+d; no producer residual formula.
        target_constant = 3 * (2 + 2)
        target_d = 3 + (5 if task % 2 == 0 else -5)
        require(target_constant == observed_constant, "unsupported symbolic comparison")
        if abs(target_d - observed_d) > 7:
            hot.append(task)
    return hot[0] if len(hot) == 1 else None


def _alignment(task: int, word: list[int]) -> bool:
    center, arms = _neighbors(task)
    differences = [(word[center] - word[arm]) % 4 for arm in arms]
    # Equality at even tasks; perpendicular phases at odd tasks.
    return (all(d == 0 for d in differences) if task % 2 == 0
            else all(d in (1, 3) for d in differences))


def _adjacent(before: list[int], after: list[int]) -> bool:
    return (sum(x != y for x, y in zip(before, after)) == 1
            and all((x - y) % 4 != 2 for x, y in zip(before, after)))


def _apply(matrix: list[list[tuple[int, int]]], task: int,
           before: list[int], after: list[int]) -> None:
    require(_select(matrix) == task, "wrong selected task in archive")
    require(_adjacent(before, after) and _alignment(task, after), "inadmissible archive")
    center, arms = _neighbors(task)
    expected = (2, 0) if task % 2 == 0 else (2, 1)
    replacement = (2, 1) if task % 2 == 0 else (2, 0)
    require(all(matrix[center][a] == matrix[a][center] == expected for a in arms),
            "two-level Euler reduction does not apply")
    for arm in arms:
        matrix[center][arm] = matrix[arm][center] = replacement


def _validate_and_decode(state: Any) -> list[list[tuple[int, int]]]:
    require(type(state) is dict and set(state) == {"volume", "budget", "phase", "history"},
            "unexpected state fields")
    m, budget = state["volume"], state["budget"]
    require(type(m) is int and 0 <= m <= 16 and type(budget) is int and 0 <= budget <= m,
            "wrong volume/budget")
    n = 2 * m + 2
    _word(state["phase"], n)
    require(type(state["history"]) is list and len(state["history"]) <= budget,
            "invalid archive length")
    matrix = _initial(m)
    for event in state["history"]:
        require(type(event) is dict and set(event) == {"action", "before", "after"},
                "unexpected event fields")
        task = event["action"]
        require(type(task) is int and 0 <= task < m, "invalid archive action")
        _word(event["before"], n)
        _word(event["after"], n)
        _apply(matrix, task, event["before"], event["after"])
    return matrix


def _snapshot(state: dict[str, Any], matrix: list[list[tuple[int, int]]]) -> dict[str, Any]:
    coupling = []
    for i, row in enumerate(matrix):
        for j, (constant, d) in enumerate(row):
            if (constant, d) != (0, 0):
                require(constant == 2 and d in (0, 1), "unsupported coupling")
                coupling.append([i, j, d])
    return {**deepcopy(state), "count": len(state["history"]),
            "policy": _select(matrix), "coupling": coupling}


def expected(raw: Any) -> dict[str, Any]:
    require(type(raw) is dict and set(raw) in ({"state", "proposal"},
                                              {"state", "proposal", "action"}),
            "unexpected transition fields")
    state = deepcopy(raw["state"])
    matrix = _validate_and_decode(state)
    initial = _snapshot(state, matrix)
    address = raw["proposal"]
    require(type(address) is dict and set(address) == {"site", "forward"}, "bad address")
    site = address["site"]
    require(type(site) is int and 0 <= site < len(matrix) and type(address["forward"]) is bool,
            "bad site/direction")
    destination = state["phase"].copy()
    destination[site] = ((destination[site] + 1) % 4 if address["forward"]
                         else (destination[site] + 3) % 4)
    chosen = _select(matrix)
    action = raw.get("action", chosen)
    require(action is None or (type(action) is int and 0 <= action < state["volume"]),
            "invalid supplied action")
    accepted = False
    if len(state["history"]) < state["budget"] and destination != state["phase"]:
        if (action is not None and action == chosen
                and _adjacent(state["phase"], destination) and _alignment(action, destination)):
            _apply(matrix, action, state["phase"], destination)
            state["history"].append({"action": action, "before": state["phase"].copy(),
                                     "after": destination.copy()})
            accepted = True
        state["phase"] = destination
    return {
        "schema_version": 1, "kind": "finite_addressed_update",
        "event_source": "externally_addressed_not_sampled",
        "scientific_credit": False, "sampled_path_law": False,
        "before": initial, "proposal": deepcopy(address),
        "proposed_phase": destination, "supplied_action": action,
        "write_accepted": accepted, "after": _snapshot(state, matrix),
    }


def verify(raw: Any, receipt: Any) -> None:
    # Do not trust receipt conclusions, counts, replay fields or a self-hash.
    import json
    try:
        actual_bytes = json.dumps(receipt, sort_keys=True, separators=(",", ":"), allow_nan=False)
        expected_bytes = json.dumps(expected(raw), sort_keys=True, separators=(",", ":"), allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ReferenceError("invalid receipt") from exc
    require(actual_bytes == expected_bytes, "receipt differs from independent reconstruction")
