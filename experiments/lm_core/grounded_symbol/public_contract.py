"""Public, deterministic GSMCC v1.2 types and codecs.

Nothing in this module knows evaluator truth, the hidden installation
orientation, or a scoring allocation.  It is safe to import on either side of
the worker boundary.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import struct
from typing import Final, Iterable, Mapping, Sequence


SCHEMA_VERSION: Final[int] = 1
REQUEST_MAGIC: Final[bytes] = b"GSMCC12\x00"
RESPONSE_MAGIC: Final[bytes] = b"GSO1"
HISTORY_READY: Final[int] = 0
HISTORY_LOCKED: Final[int] = 1
ACT_0: Final[int] = 0
ACT_1: Final[int] = 1
TYPED_REFUSAL: Final[int] = 2
N2_DOMAIN: Final[bytes] = b"FOUNDATION/GSMCC/N2/FIXED-PAYLOAD/V1.2\x00"

BUILD_AMPLITUDES: Final[tuple[int, ...]] = (1, 2, 3, 4)
BUILD_OFFSETS: Final[tuple[int, ...]] = (-3, 3)
QUALIFICATION_AMPLITUDES: Final[tuple[int, ...]] = (5, 6)
QUALIFICATION_OFFSETS: Final[tuple[int, ...]] = (-4, 4)
SCORING_AMPLITUDES: Final[tuple[int, ...]] = (7, 8, 9, 10)
SCORING_OFFSETS: Final[tuple[int, ...]] = (-4, -1, 1, 4)


class ContractError(ValueError):
    """A public value is outside the frozen contract."""


def canonical_json_bytes(value: object) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        allow_nan=False,
    ).encode("ascii")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _i8(value: int, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not -128 <= value <= 127:
        raise ContractError(f"{field} must be a signed eight-bit integer")
    return value


@dataclass(frozen=True, slots=True)
class SourceObject:
    polarity: int
    amplitude: int
    offset: int

    def __post_init__(self) -> None:
        if self.polarity not in (-1, 1):
            raise ContractError("polarity must be -1 or +1")
        if isinstance(self.amplitude, bool) or self.amplitude not in range(1, 11):
            raise ContractError("amplitude must be in 1..10")
        if isinstance(self.offset, bool) or self.offset not in range(-5, 6):
            raise ContractError("offset must be in -5..5")

    def probe(self) -> "Carrier":
        return Carrier(self.offset, self.offset + self.polarity * self.amplitude)


@dataclass(frozen=True, slots=True)
class Carrier:
    frame_0: int
    frame_1: int

    def __post_init__(self) -> None:
        _i8(self.frame_0, "frame_0")
        _i8(self.frame_1, "frame_1")

    @property
    def delta(self) -> int:
        return self.frame_1 - self.frame_0

    @property
    def physical_class(self) -> int:
        if self.delta == 0:
            raise ContractError("zero displacement has no admissible physical class")
        return 0 if self.delta > 0 else 1

    def payload_bytes(self) -> bytes:
        return struct.pack(">bb", self.frame_0, self.frame_1)

    @classmethod
    def from_payload_bytes(cls, payload: bytes) -> "Carrier":
        if len(payload) != 2:
            raise ContractError("carrier payload must be exactly two bytes")
        return cls(*struct.unpack(">bb", payload))


BLANK_CARRIER: Final[Carrier] = Carrier(0, 0)


def encode_request(carrier: Carrier, history: int) -> bytes:
    if history not in (HISTORY_READY, HISTORY_LOCKED):
        raise ContractError("unknown public return history")
    return REQUEST_MAGIC + bytes((SCHEMA_VERSION, history)) + carrier.payload_bytes()


def decode_request(raw: bytes) -> tuple[int, Carrier]:
    if len(raw) != len(REQUEST_MAGIC) + 4:
        raise ContractError("request has noncanonical length")
    if raw[: len(REQUEST_MAGIC)] != REQUEST_MAGIC:
        raise ContractError("request magic mismatch")
    if raw[len(REQUEST_MAGIC)] != SCHEMA_VERSION:
        raise ContractError("request version mismatch")
    history = raw[len(REQUEST_MAGIC) + 1]
    if history not in (HISTORY_READY, HISTORY_LOCKED):
        raise ContractError("request history mismatch")
    return history, Carrier.from_payload_bytes(raw[-2:])


def encode_response(distinction: int, outcome: int) -> bytes:
    if distinction not in (0, 1):
        raise ContractError("distinction must be one bit")
    if outcome not in (ACT_0, ACT_1, TYPED_REFUSAL):
        raise ContractError("unknown response outcome")
    return RESPONSE_MAGIC + bytes((distinction, outcome))


def decode_response(raw: bytes) -> tuple[int, int]:
    if len(raw) != 6 or raw[:4] != RESPONSE_MAGIC:
        raise ContractError("response is not canonical")
    distinction, outcome = raw[4], raw[5]
    if distinction not in (0, 1) or outcome not in (ACT_0, ACT_1, TYPED_REFUSAL):
        raise ContractError("response value is invalid")
    return distinction, outcome


def public_build_objects() -> tuple[SourceObject, ...]:
    """The exact public build domain; this is task grammar, not a result cohort."""
    return tuple(
        SourceObject(polarity, amplitude, offset)
        for polarity in (-1, 1)
        for amplitude in BUILD_AMPLITUDES
        for offset in BUILD_OFFSETS
    )


def canonical_scoring_order() -> tuple[SourceObject, ...]:
    """The v1.1 order, exposed without constructing an official score run."""
    return tuple(
        SourceObject(polarity, amplitude, offset)
        for polarity in (-1, 1)
        for amplitude in SCORING_AMPLITUDES
        for offset in SCORING_OFFSETS
    )


def n2_envelope() -> bytes:
    """Canonical public-schema envelope E; no live request is inspected."""
    return canonical_json_bytes({
        "constant_prefix_hex": (REQUEST_MAGIC + bytes((SCHEMA_VERSION, HISTORY_READY))).hex(),
        "payload": [
            {"name": "frame_0", "order": 0, "type": "signed_i8", "width": 1},
            {"name": "frame_1", "order": 1, "type": "signed_i8", "width": 1},
        ],
        "payload_length": 2,
        "reassemble": "constant_prefix || payload",
        "request_schema": "foundation.gsmcc.organism_request.v1.2",
    })


def derive_n2_payload(envelope: bytes) -> bytes:
    if envelope != n2_envelope():
        raise ContractError("N2 envelope is not the frozen public-schema envelope")
    digest = hashlib.sha256(envelope).digest()
    length = 2
    return bytes(
        hashlib.sha256(N2_DOMAIN + digest + position.to_bytes(8, "big")).digest()[0]
        for position in range(length)
    )


def n2_template() -> bytes:
    envelope = n2_envelope()
    return REQUEST_MAGIC + bytes((SCHEMA_VERSION, HISTORY_READY)) + derive_n2_payload(envelope)


def expand_n4_draw(raw: bytes) -> tuple[int, ...]:
    """Expand an externally supplied one-call draw; never samples or retries."""
    if len(raw) != 4:
        raise ContractError("N4 requires exactly four raw bytes")
    return tuple((octet >> shift) & 1 for octet in raw for shift in range(7, -1, -1))


@dataclass(frozen=True, slots=True)
class CapacityInventory:
    carrier_scalars: int
    model_bytes: int
    update_events: int
    return_head_action_bytes: int


CANDIDATE_CAPACITY: Final[CapacityInventory] = CapacityInventory(2, 4, 16, 2)
N7_CAPACITY: Final[CapacityInventory] = CapacityInventory(2, 4, 16, 2)


CONTROL_CONTRACTS: Final[Mapping[str, Mapping[str, object]]] = {
    "P": {"kind": "planted_positive", "scientific_credit": False},
    "C": {"kind": "intact_candidate", "minimum_correct": 32},
    "N0": {"kind": "remove_return", "maximum_correct": 0},
    "N1": {"kind": "substitute_action", "maximum_correct": 0},
    "N2": {"kind": "fixed_complete_request", "maximum_correct": 23},
    "N3": {"kind": "blank_carrier", "maximum_correct": 23},
    "N4": {"kind": "external_four_byte_fair_action", "maximum_correct": 23},
    "N5": {"kind": "shuffle_complete_consequence_suffix", "maximum_correct": 23},
    "N6": {"kind": "private_future_substitution", "requires_byte_identity": True},
    "N7": {"kind": "equal_capacity_consequence_free_latent", "maximum_correct": 23},
    "N8": {"kind": "supplied_answer_rejection", "must_reject_before_call": True},
    "N9": {"kind": "same_class_carrier_substitution", "minimum_preserved": 32},
    "N10": {"kind": "locked_refusal_ready_action", "minimum_each": 32},
}


def validate_organism_boundary(fields: Mapping[str, object]) -> bytes:
    """Fail closed: the boundary accepts exactly model+request byte vectors."""
    if set(fields) != {"model", "request"}:
        raise ContractError("organism boundary contains undeclared fields")
    model, request = fields["model"], fields["request"]
    if not isinstance(model, bytes) or len(model) != 4:
        raise ContractError("model must be exactly four bytes")
    if not isinstance(request, bytes):
        raise ContractError("request must be bytes")
    decode_request(request)
    return b"GSI1" + model + len(request).to_bytes(2, "big") + request


FORBIDDEN_BOUNDARY_FIELDS: Final[tuple[str, ...]] = (
    "target", "polarity", "desired_action", "orientation", "orientation_nonce",
    "evaluator", "goal", "future_suffix", "answer_plan", "pristine_carrier",
    "score_allocation", "lookup_table", "item_id", "provenance", "path",
    "filename", "environment", "metadata", "cache", "clock", "pid",
)
