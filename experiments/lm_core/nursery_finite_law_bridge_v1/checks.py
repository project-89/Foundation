"""Fixed development/qualification fixtures; no RNG, sweeps or scientific runs."""

from __future__ import annotations

from copy import deepcopy
from hashlib import sha256
from itertools import product
import json
from typing import Any

import bridge
import reference


def demand(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def canonical(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def root(volume: int, budget: int, phase: list[int] | None = None) -> dict[str, Any]:
    return {"volume": volume, "budget": budget,
            "phase": phase if phase is not None else [1] + [0] * (2 * volume + 1),
            "history": []}


def state_only(snapshot: dict[str, Any]) -> dict[str, Any]:
    return {key: deepcopy(snapshot[key]) for key in ("volume", "budget", "phase", "history")}


def expected_field(volume: int, count: int) -> dict[tuple[int, int], int]:
    """Closed scheduled table used only as a check, never by the producer."""
    result = {}
    for q in range(volume + 1):
        level = (q + 1) % 2 if q < count else q % 2 if q == count else (q - 1) % 2
        result[(max(0, 2 * q - 1), 2 * q + 1)] = level
    for k in range(volume):
        result[(2 * k + 1, 2 * k + 2)] = ((k + 1) if k < count else k) % 2
    return result


def premise_census(state: dict[str, Any], radius: int) -> dict[str, bool]:
    parsed = bridge.parse_state(state)
    selected = bridge.policy(parsed.volume, bridge.decode(parsed))
    active = len(parsed.history) < parsed.budget
    return {
        "strict_buffer": parsed.budget < radius,
        "strict_core_inside_volume": radius < parsed.volume,
        "actual_field_adapted": bridge.decode(parsed) == expected_field(parsed.volume, len(parsed.history)),
        "active_current_task_nonalignment": not active or (selected is not None and
                                                           not bridge.aligned(selected, parsed.phase)),
    }


def check_pair_inputs(left: dict[str, Any], right: dict[str, Any], radius: int,
                      left_address: dict[str, Any], right_address: dict[str, Any]) -> None:
    demand(all(premise_census(left, radius).values()), "left IV-03 premises fail")
    demand(all(premise_census(right, radius).values()), "right IV-03 premises fail")
    demand(left["budget"] == right["budget"] and left["volume"] <= right["volume"],
           "incompatible budget/volumes")
    demand(len(left["history"]) == len(right["history"]), "different counts")
    demand(left["phase"][:2 * radius + 2] == right["phase"][:2 * radius + 2],
           "different halo phases")
    demand(left_address == right_address, "site AND direction must match")


def run_checks(protocol: dict[str, Any]) -> dict[str, Any]:
    digest = sha256()
    checked = 0

    def check(raw: dict[str, Any]) -> dict[str, Any]:
        nonlocal checked
        receipt = bridge.produce(raw)
        reference.verify(raw, receipt)
        digest.update(canonical({"input": raw, "receipt": receipt}))
        checked += 1
        return receipt

    # Nonvacuity: replay real raw records, rather than install a post-field.
    states = [root(3, 3)]
    for number, address in enumerate(protocol["three_write_proposals"]):
        receipt = check({"state": states[-1], "proposal": address})
        demand(receipt["before"]["policy"] == number and receipt["write_accepted"],
               "scripted nonzero-write fixture failed")
        demand(receipt["after"]["count"] == number + 1, "wrong record count")
        demand(receipt["before"]["coupling"] != receipt["after"]["coupling"], "counter-only write")
        demand(receipt["after"]["history"][:-1] == states[-1]["history"], "archive was rewritten")
        states.append(state_only(receipt["after"]))
        demand(bridge.decode(bridge.parse_state(states[-1])) == expected_field(3, number + 1),
               "replayed coupling differs from scheduled field")

    # Ambient phase profiles, not a claim that every profile is reachable.
    census = protocol["profile_census"]
    demand(census["volume"] == 3 and census["budget"] == 3, "unsupported census configuration")
    profile_count = 0
    writes = 0
    for stage in census["decoded_stages"]:
        for profile in product(census["star_phases"], repeat=4):
            state = deepcopy(states[stage])
            state["phase"] = [0] * 8
            for site, value in zip(bridge.star(stage), profile):
                state["phase"][site] = value
            for site, direction in product(range(8), census["directions"]):
                receipt = check({"state": state, "proposal": {"site": site, "forward": direction}})
                writes += int(receipt["write_accepted"])
                profile_count += 1
    demand(profile_count == census["expected_cases"], "incomplete profile census")
    demand(0 < writes < profile_count, "accept or reject branch is vacuous")

    # Exact positive IV-03 fixtures: count+core, not whole-history transport.
    iv = protocol["iv03_positive"]
    left = root(iv["inner_volume"], iv["budget"])
    right = root(iv["outer_volume"], iv["budget"])
    radius = iv["radius"]
    iv_receipts = {}
    for kind in ("core_proposal", "outside_proposal"):
        address = iv[kind]
        check_pair_inputs(left, right, radius, address, address)
        small, large = [check({"state": s, "proposal": address}) for s in (left, right)]
        observation = lambda r: (r["after"]["count"], r["after"]["phase"][:2 * radius + 1])
        demand(observation(small) == observation(large), "count/core compatibility failed")
        for receipt in (small, large):
            if kind == "core_proposal":
                demand(receipt["write_accepted"] and receipt["after"]["count"] == 1,
                       "positive core case became vacuous")
                demand(receipt["after"]["phase"][:5] != receipt["before"]["phase"][:5],
                       "core did not change")
            else:
                demand(receipt["after"]["history"] == receipt["before"]["history"],
                       "outside core changed history")
                demand(receipt["after"]["phase"][:5] == receipt["before"]["phase"][:5],
                       "outside core changed core")
                demand(receipt["after"]["phase"] != receipt["before"]["phase"],
                       "outside fixture had no physical move")
        iv_receipts[kind] = {"left": small, "right": large}

    # Each control drops a premise and obtains an actual record increment.
    obstructions = []
    for spec in protocol["ambient_controls"]:
        word = [1] * (2 * spec["volume"] + 2)
        word[spec["site"]] = 2
        state = root(spec["volume"], spec["budget"], word)
        premises = premise_census(state, spec["radius"])
        failed_premise = ("strict_buffer" if spec["name"] == "missing_strict_buffer"
                          else "active_current_task_nonalignment")
        demand(not premises[failed_premise], "hostile premise unexpectedly holds")
        demand(all(value for key, value in premises.items() if key != failed_premise),
               "counterexample broke more than the intended premise")
        receipt = check({"state": state, "proposal": {"site": spec["site"], "forward": False}})
        width = 2 * spec["radius"] + 1
        demand(receipt["write_accepted"] and receipt["after"]["count"] == 1,
               "ambient obstruction lost its write")
        demand(receipt["after"]["phase"][:width] == receipt["before"]["phase"][:width],
               "ambient obstruction changed the core")
        obstructions.append({"name": spec["name"], "ambient_only": True,
                             "premises": premises, "receipt": receipt})

    # Terminal states stop even with a policy still present.
    zero = check({"state": root(3, 0), "proposal": {"site": 0, "forward": False}})
    demand(zero["before"]["policy"] == 0 and zero["after"] == zero["before"],
           "zero budget is not stopped with policy present")
    full = check({"state": states[-1], "proposal": {"site": 0, "forward": True}})
    demand(full["after"] == full["before"], "full budget changed state")
    empty = check({"state": root(0, 0), "proposal": {"site": 0, "forward": False}})
    demand(empty["after"] == empty["before"] and empty["before"]["policy"] is None,
           "zero-volume terminal handling failed")
    for action in (None, 1):
        wrong = check({"state": root(3, 3), "proposal": {"site": 0, "forward": False},
                       "action": action})
        demand(not wrong["write_accepted"] and wrong["after"]["phase"] != wrong["before"]["phase"],
               "wrong action was recorded or erased its phase move")
    parsed = bridge.parse_state(states[0])
    demand(bridge.advance(parsed, 0, parsed.phase) == parsed, "self-loop appended history")
    demand(not bridge.hot_error(7) and not bridge.hot_error(-7)
           and bridge.hot_error(8) and bridge.hot_error(-8), "strict threshold lost")
    for field in ({edge: 0 for edge in bridge.initial_field(3)},
                  {edge: 1 for edge in bridge.initial_field(3)}):
        if len([k for k in range(3) if bridge.hot_error(
                3 + 5 * (1 if k % 2 == 0 else -1) - 2 * sum(field[e] for e in bridge.edges(k)))]) != 1:
            demand(bridge.policy(3, field) is None, "nonunique policy did not fail closed")

    # Mutation detection: reconstructed receipts cannot launder forged outputs.
    raw = {"state": root(3, 3), "proposal": {"site": 0, "forward": False}}
    good = check(raw)
    mutants = []
    for label, mutate in (
        ("count", lambda r: r["after"].__setitem__("count", 99)),
        ("phase", lambda r: r["after"]["phase"].__setitem__(0, 3)),
        ("policy", lambda r: r["before"].__setitem__("policy", 1)),
        ("direction", lambda r: r["proposal"].__setitem__("forward", True)),
        ("coupling", lambda r: r["after"]["coupling"][0].__setitem__(2, 0)),
        ("archive", lambda r: r["after"].__setitem__("history", [])),
        ("accepted", lambda r: r.__setitem__("write_accepted", False)),
        ("credit", lambda r: r.__setitem__("scientific_credit", True)),
        ("sampled_law", lambda r: r.__setitem__("sampled_path_law", True)),
        ("bool_as_int", lambda r: r.__setitem__("schema_version", True)),
        ("unknown_field", lambda r: r.__setitem__("approved", True)),
    ):
        bad = deepcopy(good)
        mutate(bad)
        try:
            reference.verify(raw, bad)
        except reference.ReferenceError:
            mutants.append(label)
        else:
            raise RuntimeError(f"validator accepted mutation: {label}")

    malformed = []
    for label, mutate in (
        ("phase_bool", lambda r: r["state"]["phase"].__setitem__(0, True)),
        ("phase_outside_z4", lambda r: r["state"]["phase"].__setitem__(0, 4)),
        ("direction_integer", lambda r: r["proposal"].__setitem__("forward", 0)),
        ("site_negative", lambda r: r["proposal"].__setitem__("site", -1)),
        ("site_outside", lambda r: r["proposal"].__setitem__("site", 8)),
        ("budget_over_volume", lambda r: r["state"].__setitem__("budget", 4)),
        ("claimed_count", lambda r: r["state"].__setitem__("count", 0)),
        ("unowned_field", lambda r: r["state"].__setitem__("coupling", [])),
        ("action_bool", lambda r: r.__setitem__("action", False)),
    ):
        bad = deepcopy(raw)
        mutate(bad)
        for implementation, error in ((bridge.produce, bridge.BridgeError),
                                      (reference.expected, reference.ReferenceError)):
            try:
                implementation(bad)
            except error:
                pass
            else:
                raise RuntimeError(f"malformed input accepted: {label}")
        malformed.append(label)
    # A forged archive cannot select by its length or claim a counter-only write.
    corrupt = {"state": deepcopy(states[1]), "proposal": {"site": 3, "forward": True}}
    corrupt["state"]["history"][0]["action"] = 1
    for implementation, error in ((bridge.produce, bridge.BridgeError),
                                  (reference.expected, reference.ReferenceError)):
        try:
            implementation(corrupt)
        except error:
            pass
        else:
            raise RuntimeError("forged raw history accepted")
    malformed.append("forged_raw_history")

    for bad_address, bad_right in (({"site": 0, "forward": True}, right),
                                    (iv["core_proposal"], {**right, "phase": [2] + right["phase"][1:]})):
        try:
            check_pair_inputs(left, bad_right, radius, iv["core_proposal"], bad_address)
        except RuntimeError:
            pass
        else:
            raise RuntimeError("IV-03 guard accepted mismatched direction or halo")

    return {
        "profile_census": {"cases": profile_count, "writes": writes,
                           "phase_only": profile_count - writes, "ambient_profiles": True},
        "differential_cases": checked, "case_stream_sha256": digest.hexdigest(),
        "scripted_writes": 3, "iv03_positive": iv_receipts,
        "ambient_obstructions": obstructions,
        "receipt_mutations_rejected": mutants, "invalid_inputs_rejected": malformed,
        "terminal_self_loop_action_threshold_and_pair_controls": "pass",
    }
