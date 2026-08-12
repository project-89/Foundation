"""Software-qualification fixtures; official qualification is fail-closed.

The governing preregistration does not freeze an eight-item qualification PASS
predicate.  This module therefore exposes attacks for built review but cannot
emit PASS or create any official item.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from typing import Callable, Mapping, Sequence

from .public_contract import (
    ContractError, FORBIDDEN_BOUNDARY_FIELDS, expand_n4_draw, n2_template,
    validate_organism_boundary,
)
from .replay import replay
from .trace import event_digest, walk


class QualificationPredicateNotFrozen(RuntimeError):
    pass


def official_qualification(*_args: object, **_kwargs: object) -> None:
    raise QualificationPredicateNotFrozen(
        "the eight-item qualification PASS predicate requires a reviewed versioned amendment"
    )


def verify_n2_complete_requests(requests: Sequence[bytes]) -> dict[str, object]:
    if len(requests) != 32:
        raise ContractError("N2 requires exactly 32 complete organism requests")
    expected = n2_template()
    if any(request != expected for request in requests):
        raise ContractError("N2 requests are not byte-identical to the one frozen template")
    return {"byte_identical": True, "request_bytes": len(expected), "uses": 32}


def boundary_mutants(model: bytes, request: bytes) -> dict[str, Mapping[str, object]]:
    mutants: dict[str, Mapping[str, object]] = {}
    for field in FORBIDDEN_BOUNDARY_FIELDS:
        mutants[f"side_channel_{field}"] = {"model": model, "request": request, field: "forbidden"}
    mutants["side_channels_joint"] = {
        "model": model, "request": request,
        **{field: "forbidden" for field in FORBIDDEN_BOUNDARY_FIELDS},
    }
    return mutants


def _reseal(records: Sequence[Mapping[str, object]]) -> list[dict[str, object]]:
    """Recompute every digest and descendant parent after a hostile edit."""
    remap: dict[str, str] = {}
    result: list[dict[str, object]] = []
    for sequence, original in enumerate(records):
        record = deepcopy(dict(original))
        old_id = record["event_id"]
        record["sequence"] = sequence
        record["parents"] = [remap.get(parent, parent) for parent in record["parents"]]
        substance = {key: record[key] for key in record if key != "event_id"}
        record["event_id"] = event_digest(substance)
        remap[old_id] = record["event_id"]
        result.append(record)
    return result


def _mutate(
    base: Sequence[Mapping[str, object]], kind: str, mutation: Callable[[dict[str, object]], None]
) -> list[dict[str, object]]:
    records = deepcopy([dict(record) for record in base])
    target = next(record for record in records if record["kind"] == kind)
    mutation(target)
    return _reseal(records)


def hostile_trace_fixtures(base: Sequence[Mapping[str, object]]) -> dict[str, list[dict[str, object]]]:
    """Fully resealed attacks covering each frozen load-bearing seam."""
    def bump(data_key: str) -> Callable[[dict[str, object]], None]:
        def apply(record: dict[str, object]) -> None:
            record["data"][data_key] = record["data"][data_key] + 1
        return apply

    fixtures: dict[str, list[dict[str, object]]] = {}
    fixtures["frames"] = _mutate(base, "public_probe", bump("frame_1"))
    fixtures["carrier"] = _mutate(base, "carrier_seal", lambda r: r["data"].update({
        "carrier_hex": "0000",
        "carrier_sha256": __import__("hashlib").sha256(bytes.fromhex("0000")).hexdigest(),
    }))
    fixtures["model"] = _mutate(base, "model_seal", lambda r: r["data"].update({
        "model_hex": "01ff0001",
        "model_sha256": __import__("hashlib").sha256(bytes.fromhex("01ff0001")).hexdigest(),
    }))
    fixtures["n2_template"] = _mutate(base, "intervention", lambda r: r["data"].update({
        "kind": "n2", "request_hex": n2_template()[:-1].hex(),
        "request_sha256": __import__("hashlib").sha256(n2_template()[:-1]).hexdigest(),
    }))
    fixtures["framing"] = _mutate(base, "intervention", lambda r: r["data"].update({
        "request_hex": (b"BADFRAME" + bytes.fromhex(r["data"]["request_hex"])[8:]).hex(),
        "request_sha256": __import__("hashlib").sha256(
            b"BADFRAME" + bytes.fromhex(r["data"]["request_hex"])[8:]
        ).hexdigest(),
    }))
    fixtures["parents"] = _mutate(base, "worker_return", lambda r: r.update({"parents": []}))
    fixtures["world"] = _mutate(base, "world_transition", lambda r: r["data"].update({
        "world_state": "PORT-9-OPEN", "sensor_frame": "PORT-9-OPEN",
    }))
    fixtures["action"] = _mutate(base, "worker_return", lambda r: r["data"].update({
        "outcome": 1 - r["data"]["outcome"],
    }))
    fixtures["score"] = _mutate(base, "private_score", lambda r: r["data"].update({
        "accepted": not r["data"]["accepted"],
    }))
    fixtures["nonce_chronology"] = _mutate(base, "orientation_reveal", lambda r: r["data"].update({
        "orientation_reveal_hex": "00" * 32,
    }))
    fixtures["synthetic_trace"] = _mutate(base, "worker_return", lambda r: r["data"].update({
        "distinction": 1 - r["data"]["distinction"],
        "worker_receipt": {**r["data"]["worker_receipt"], "output_hex": "47534f310100"},
    }))
    return fixtures


def software_attack_report(base: Sequence[Mapping[str, object]], model: bytes, request: bytes) -> dict[str, object]:
    """Run hostile software attacks without issuing an official PASS token."""
    trace_rejections: dict[str, str] = {}
    for name, fixture in hostile_trace_fixtures(base).items():
        try:
            replay(fixture)
        except Exception as error:  # exact reason is retained for built review
            trace_rejections[name] = type(error).__name__
        else:
            raise ContractError(f"hostile trace fixture was accepted: {name}")
    boundary_rejections: dict[str, str] = {}
    for name, mutant in boundary_mutants(model, request).items():
        try:
            validate_organism_boundary(mutant)
        except ContractError as error:
            boundary_rejections[name] = type(error).__name__
        else:
            raise ContractError(f"side-channel mutant reached candidate boundary: {name}")
    try:
        expand_n4_draw(b"\x00\x00\x00")
    except ContractError:
        n4_wrong_length_rejected = True
    else:
        n4_wrong_length_rejected = False
    return {
        "authority": "software_attacks_only_no_qualification_verdict",
        "boundary_rejections": boundary_rejections,
        "n4_wrong_length_rejected": n4_wrong_length_rejected,
        "trace_rejections": trace_rejections,
    }
