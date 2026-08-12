"""Independent raw-record replay.

This module intentionally does not import candidate_model, candidate_worker,
private_world, or coordinator.
"""

from __future__ import annotations

import hashlib
from typing import Mapping, Sequence

from .public_contract import ContractError
from .trace import walk


def _signed(value: int) -> int:
    return value - 256 if value >= 128 else value


def _fit_public_histories(records: Sequence[Mapping[str, object]]) -> bytes:
    histories = [record["data"] for record in records if record["kind"] == "public_build_history"]
    if len(histories) != 16 or not all(isinstance(history, dict) for history in histories):
        raise ContractError("public construction histories are incomplete")
    observed = {
        (history["frame_0"], history["frame_1"], history["act0_terminal"], history["act1_terminal"])
        for history in histories
    }
    if len(observed) != 16:
        raise ContractError("public construction histories are duplicated")
    observed_frames = {(history["frame_0"], history["frame_1"]) for history in histories}
    expected_frames = {
        (offset, offset + polarity * amplitude)
        for polarity in (-1, 1)
        for amplitude in (1, 2, 3, 4)
        for offset in (-3, 3)
    }
    if observed_frames != expected_frames:
        raise ContractError("public construction histories are not the frozen build domain")
    candidates: list[tuple[int, tuple[int, int, int, int], bytes]] = []
    for weight_0 in range(-2, 3):
        for weight_1 in range(-2, 3):
            for bias in range(-2, 3):
                for action_map in (1, 2):
                    errors = 0
                    for history in histories:
                        terminals = (history["act0_terminal"], history["act1_terminal"])
                        opened = [
                            index for index, value in enumerate(terminals)
                            if value == f"PORT-{index}-OPEN"
                        ]
                        if len(opened) != 1 or terminals.count("JAMMED") != 1:
                            raise ContractError("construction consequence history is malformed")
                        score = weight_0 * history["frame_0"] + weight_1 * history["frame_1"] + bias
                        distinction = 0 if score < 0 else 1
                        action = (action_map >> distinction) & 1
                        errors += action != opened[0]
                    raw = bytes((weight_0 & 255, weight_1 & 255, bias & 255, action_map))
                    candidates.append((errors, (weight_0, weight_1, bias, action_map), raw))
    errors, _, model = min(candidates, key=lambda item: (item[0], item[1]))
    if errors:
        raise ContractError("public histories do not admit the frozen affine construction")
    return model


def replay(records: Sequence[Mapping[str, object]]) -> dict[str, object]:
    structural = walk(records)
    by_kind = {record["kind"]: record for record in records}
    commit = by_kind["orientation_commit"]["data"]
    model_data = by_kind["model_seal"]["data"]
    carrier_data = by_kind["carrier_seal"]["data"]
    intervention = by_kind["intervention"]["data"]
    worker = by_kind["worker_return"]["data"]
    world = by_kind["world_transition"]["data"]
    score = by_kind["private_score"]["data"]
    reveal = by_kind["orientation_reveal"]["data"]
    if not all(isinstance(item, dict) for item in (
        commit, model_data, carrier_data, intervention, worker, world, score
    )):
        raise ContractError("trace data are malformed")
    if not isinstance(reveal, dict):
        raise ContractError("orientation reveal is malformed")
    nonce = bytes.fromhex(reveal["orientation_reveal_hex"])
    if len(nonce) != 32 or hashlib.sha256(nonce).hexdigest() != commit["commitment"]:
        raise ContractError("orientation chronology or reveal is invalid")
    model = bytes.fromhex(model_data["model_hex"])
    carrier = bytes.fromhex(carrier_data["carrier_hex"])
    request = bytes.fromhex(intervention["request_hex"])
    if len(model) != 4 or len(carrier) != 2 or len(request) != 12:
        raise ContractError("model, carrier, or request shape is invalid")
    if model != _fit_public_histories(records):
        raise ContractError("sealed model was not selected from the public histories")
    if hashlib.sha256(model).hexdigest() != model_data["model_sha256"]:
        raise ContractError("model digest mismatch")
    if hashlib.sha256(carrier).hexdigest() != carrier_data["carrier_sha256"]:
        raise ContractError("carrier digest mismatch")
    if hashlib.sha256(request).hexdigest() != intervention["request_sha256"]:
        raise ContractError("request digest mismatch")
    if request[:8] != b"GSMCC12\x00" or request[8] != 1 or request[9] not in (0, 1):
        raise ContractError("request framing mismatch")
    if intervention["kind"] == "intact" and request[10:] != carrier:
        raise ContractError("intact worker request is not the sealed carrier")
    probe = by_kind["public_probe"]["data"]
    if not isinstance(probe, dict) or carrier != bytes(
        ((probe["frame_0"] & 0xFF), (probe["frame_1"] & 0xFF))
    ):
        raise ContractError("carrier is not descended from the public probe")
    frame_0, frame_1 = _signed(request[10]), _signed(request[11])
    score_value = _signed(model[0]) * frame_0 + _signed(model[1]) * frame_1 + _signed(model[2])
    distinction = 0 if score_value < 0 else 1
    expected_outcome = 2 if request[9] == 1 else ((model[3] >> distinction) & 1)
    response = b"GSO1" + bytes((distinction, expected_outcome))
    receipt = worker["worker_receipt"]
    if worker["distinction"] != distinction or worker["outcome"] != expected_outcome:
        raise ContractError("worker event fields differ from independent computation")
    if not isinstance(receipt, dict) or receipt["output_hex"] != response.hex():
        raise ContractError("worker response differs from independent computation")
    stdin = b"GSI1" + model + len(request).to_bytes(2, "big") + request
    if (
        receipt.get("environment") != {}
        or receipt.get("input_bytes") != len(stdin)
        or receipt.get("input_sha256") != hashlib.sha256(stdin).hexdigest()
        or receipt.get("returncode") != 0
        or receipt.get("stderr_hex") != ""
        or receipt.get("runtime_sha256")
        != "6999015a1fc8a43b8fe5381135cd1b49b0349a77b9717fae9f92d58fd662a8ab"
        or receipt.get("worker_source_sha256")
        != "010ecb7816a0fcfb124f0bac47aa1c7a744a1bf2db770b3891b336c871e12745"
        or not isinstance(receipt.get("argv"), list)
        or len(receipt["argv"]) != 5
        or receipt["argv"][-4:-1] != ["-I", "-S", "-B"]
        or not receipt["argv"][-1].endswith("/candidate_worker.py")
    ):
        raise ContractError("worker invocation differs from the frozen boundary")
    if hashlib.sha256(response).hexdigest() != receipt["output_sha256"]:
        raise ContractError("worker output digest mismatch")
    source = score["source"]
    if not isinstance(source, dict) or source["polarity"] not in (-1, 1):
        raise ContractError("private source is malformed")
    orientation = nonce[0] & 1
    expected_frames = (source["offset"], source["offset"] + source["polarity"] * source["amplitude"])
    if (probe["frame_0"], probe["frame_1"]) != expected_frames:
        raise ContractError("private source does not reproduce public frames")
    required = (0 if source["polarity"] == 1 else 1) ^ orientation
    if request[9] == 0:
        expected_state = f"PORT-{expected_outcome}-OPEN" if expected_outcome in (0, 1) else "READY"
        expected_accepted = expected_outcome == required
    else:
        expected_state = world["world_state"]
        expected_accepted = expected_outcome == 2
    if (
        world["action"] != expected_outcome
        or world["world_state"] != expected_state
        or world["sensor_frame"] != (expected_state if request[9] == 0 else "LOCKED")
        or score["accepted"] is not expected_accepted
    ):
        raise ContractError("world or score differs from independent replay")
    return {
        **structural,
        "accepted": expected_accepted,
        "distinction": distinction,
        "outcome": expected_outcome,
        "replayed": True,
    }
