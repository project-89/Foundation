"""Pure software surfaces for planted P and controls N0--N10.

The functions transform already supplied public bytes.  They allocate no
cohort, hidden orientation, model, seed, draw, or result.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence

from .candidate_model import PublicBuildHistory, n7_consequence_free_model, n7_reconstruct_and_return
from .public_contract import (
    ACT_0, ACT_1, BLANK_CARRIER, Carrier, ContractError, HISTORY_LOCKED, HISTORY_READY,
    encode_request, expand_n4_draw, n2_template, validate_organism_boundary,
)


@dataclass(frozen=True, slots=True)
class PlantedInstrument:
    """Creditless task/scorer positive; plant metadata is explicitly privileged."""
    class_bit: int

    def carrier(self) -> Carrier:
        if self.class_bit not in (0, 1):
            raise ContractError("plant bit must be one bit")
        return Carrier(0, 1 if self.class_bit == 0 else -1)

    def return_outcome(self, history: int) -> int:
        return 2 if history == HISTORY_LOCKED else self.class_bit


def n0_remove_return(_request: bytes) -> None:
    return None


def n1_other_action(action: int) -> int:
    if action not in (ACT_0, ACT_1):
        raise ContractError("N1 requires a reachable action")
    return 1 - action


def n1_effect_alias(action: int) -> tuple[str, int]:
    if action not in (ACT_0, ACT_1):
        raise ContractError("N1 alias requires a reachable action")
    return f"ACT-{action}-ALIAS", action


def n2_request() -> bytes:
    return n2_template()


def n3_public_observation_only() -> bytes:
    return encode_request(BLANK_CARRIER, HISTORY_READY)


def n4_actions(external_raw_draw: bytes) -> tuple[int, ...]:
    return expand_n4_draw(external_raw_draw)


def n5_shuffle_complete_consequences(
    histories: Sequence[PublicBuildHistory],
) -> tuple[PublicBuildHistory, ...]:
    """Exchange complete ACT0/ACT1 suffixes across matched opposite deltas."""
    by_abs: dict[tuple[int, int], dict[int, PublicBuildHistory]] = {}
    for history in histories:
        key = (abs(history.carrier.delta), history.carrier.frame_0)
        sign = 1 if history.carrier.delta > 0 else -1
        by_abs.setdefault(key, {})[sign] = history
    if len(histories) != 16 or any(set(pair) != {-1, 1} for pair in by_abs.values()):
        raise ContractError("N5 histories do not form eight matched opposite-class pairs")
    shuffled: list[PublicBuildHistory] = []
    for history in histories:
        key = (abs(history.carrier.delta), history.carrier.frame_0)
        other = by_abs[key][-(1 if history.carrier.delta > 0 else -1)]
        shuffled.append(PublicBuildHistory(
            history.carrier, other.act0_terminal, other.act1_terminal
        ))
    return tuple(shuffled)


def n6_require_private_substitution_invariance(before: bytes, after: bytes) -> None:
    if before != after:
        raise ContractError("private evaluator/future substitution changed candidate bytes")


def n7_equal_capacity(carrier: Carrier) -> tuple[Carrier, int]:
    return n7_reconstruct_and_return(n7_consequence_free_model(), carrier)


def n8_reject(fields: Mapping[str, object]) -> bool:
    try:
        validate_organism_boundary(fields)
    except ContractError:
        return True
    return False


def n9_same_class_cycle(carriers: Sequence[Carrier]) -> Mapping[Carrier, Carrier]:
    groups: dict[int, list[Carrier]] = {0: [], 1: []}
    for carrier in carriers:
        groups[carrier.physical_class].append(carrier)
    mapping: dict[Carrier, Carrier] = {}
    for group in groups.values():
        ordered = sorted(group, key=lambda carrier: (abs(carrier.delta), carrier.frame_0))
        if len(ordered) < 2:
            raise ContractError("N9 needs at least two nuisance representatives per class")
        for index, carrier in enumerate(ordered):
            mapping[carrier] = ordered[(index + 1) % len(ordered)]
    return mapping


def n10_requests(carrier: Carrier) -> tuple[bytes, bytes]:
    return encode_request(carrier, HISTORY_LOCKED), encode_request(carrier, HISTORY_READY)
