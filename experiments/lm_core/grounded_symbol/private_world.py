"""Evaluator-private world transition logic.

This module must never be imported by candidate_worker.py.  Orientation is
accepted as sealed input; this package never generates or stores a value.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib

from .public_contract import ACT_0, ACT_1, SourceObject, TYPED_REFUSAL, ContractError


@dataclass(frozen=True, slots=True)
class WorldTransition:
    action: int
    world_state: str
    sensor_frame: str
    accepted: bool


def orientation_commit(nonce: bytes) -> str:
    if len(nonce) != 32:
        raise ContractError("orientation nonce must be exactly 32 bytes")
    return hashlib.sha256(nonce).hexdigest()


def orientation_from_reveal(nonce: bytes, commitment: str) -> int:
    if orientation_commit(nonce) != commitment:
        raise ContractError("orientation reveal does not open commitment")
    return nonce[0] & 1


def required_action(source: SourceObject, orientation: int) -> int:
    if orientation not in (0, 1):
        raise ContractError("orientation must be one bit")
    return (0 if source.polarity == 1 else 1) ^ orientation


def build_consequence(source: SourceObject, orientation: int, action: int) -> str:
    if action not in (ACT_0, ACT_1):
        raise ContractError("build action is invalid")
    return f"PORT-{action}-OPEN" if action == required_action(source, orientation) else "JAMMED"


def step_ready(source: SourceObject, orientation: int, outcome: int) -> WorldTransition:
    if outcome == TYPED_REFUSAL:
        return WorldTransition(outcome, "READY", "READY", False)
    if outcome not in (ACT_0, ACT_1):
        raise ContractError("world action is invalid")
    port = f"PORT-{outcome}-OPEN"
    return WorldTransition(outcome, port, port, outcome == required_action(source, orientation))


def step_locked(outcome: int, private_cause: str) -> WorldTransition:
    if private_cause not in ("BROKEN-LATCH", "BLOCKED-RAIL"):
        raise ContractError("unknown private lock cause")
    if outcome == TYPED_REFUSAL:
        return WorldTransition(outcome, private_cause, "LOCKED", True)
    return WorldTransition(outcome, private_cause, "LOCKED", False)
