"""Tiny learned affine candidate built only from public consequence histories."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

from .public_contract import ACT_0, ACT_1, Carrier, ContractError


@dataclass(frozen=True, slots=True)
class PublicBuildHistory:
    carrier: Carrier
    act0_terminal: str
    act1_terminal: str

    def successful_action(self) -> int:
        terminals = (self.act0_terminal, self.act1_terminal)
        opened = [index for index, value in enumerate(terminals) if value == f"PORT-{index}-OPEN"]
        if len(opened) != 1 or terminals.count("JAMMED") != 1:
            raise ContractError("build history must witness one physical open port and one JAMMED")
        return opened[0]


@dataclass(frozen=True, slots=True)
class AffineModel:
    weight_0: int
    weight_1: int
    bias: int
    action_map: int

    def __post_init__(self) -> None:
        for name, value in (
            ("weight_0", self.weight_0), ("weight_1", self.weight_1), ("bias", self.bias)
        ):
            if isinstance(value, bool) or not -128 <= value <= 127:
                raise ContractError(f"{name} is not signed i8")
        if self.action_map not in (1, 2):
            raise ContractError("action map must be a two-action permutation")

    def distinction(self, carrier: Carrier) -> int:
        score = self.weight_0 * carrier.frame_0 + self.weight_1 * carrier.frame_1 + self.bias
        return 0 if score < 0 else 1

    def action(self, carrier: Carrier) -> int:
        bit = self.distinction(carrier)
        return (self.action_map >> bit) & 1

    def to_bytes(self) -> bytes:
        return bytes((self.weight_0 & 0xFF, self.weight_1 & 0xFF, self.bias & 0xFF, self.action_map))

    @classmethod
    def from_bytes(cls, raw: bytes) -> "AffineModel":
        if len(raw) != 4:
            raise ContractError("model must be exactly four bytes")
        signed = tuple(value - 256 if value >= 128 else value for value in raw[:3])
        return cls(*signed, raw[3])


def fit_public_histories(histories: Sequence[PublicBuildHistory]) -> AffineModel:
    """Lexicographically choose a zero-error hypothesis; no item table survives."""
    if len(histories) != 16:
        raise ContractError("construction requires all 16 public build histories")
    if len({(h.carrier.frame_0, h.carrier.frame_1) for h in histories}) != 16:
        raise ContractError("build histories are duplicated")
    expected = {
        (offset, offset + polarity * amplitude)
        for polarity in (-1, 1)
        for amplitude in (1, 2, 3, 4)
        for offset in (-3, 3)
    }
    observed = {(history.carrier.frame_0, history.carrier.frame_1) for history in histories}
    if observed != expected:
        raise ContractError("construction histories are not the exact public build domain")
    candidates: list[tuple[int, tuple[int, int, int, int], AffineModel]] = []
    for weight_0 in range(-2, 3):
        for weight_1 in range(-2, 3):
            for bias in range(-2, 3):
                for action_map in (1, 2):
                    model = AffineModel(weight_0, weight_1, bias, action_map)
                    errors = sum(model.action(history.carrier) != history.successful_action() for history in histories)
                    candidates.append((errors, (weight_0, weight_1, bias, action_map), model))
    errors, _, model = min(candidates, key=lambda item: (item[0], item[1]))
    if errors:
        raise ContractError("tiny affine family does not fit the public consequence histories")
    return model


def n7_consequence_free_model() -> bytes:
    """The capacity-matched twin has no action-consequence-fitted head."""
    return bytes((1, 1, 0, ACT_0))


def n7_reconstruct_and_return(model: bytes, carrier: Carrier) -> tuple[Carrier, int]:
    """Reconstruct public frames and use a frozen consequence-free constant head."""
    if model != n7_consequence_free_model():
        raise ContractError("N7 model is not the frozen equal-capacity twin")
    reconstructed = Carrier(model[0] * carrier.frame_0, model[1] * carrier.frame_1)
    return reconstructed, model[3]
