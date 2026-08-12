"""Causal coordinator for later confined execution.

This module defines the pipeline but has no command-line entrypoint and never
creates an official cohort, orientation, model, N4 draw, or scientific output.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
from pathlib import Path
import subprocess
import tempfile
from typing import Mapping, Sequence

from .candidate_model import AffineModel, PublicBuildHistory, fit_public_histories
from .private_world import (
    build_consequence, orientation_commit, orientation_from_reveal, step_locked, step_ready,
)
from .public_contract import (
    ACT_0, ACT_1, HISTORY_LOCKED, HISTORY_READY, SourceObject, Carrier, ContractError,
    decode_response, encode_request, sha256, validate_organism_boundary,
)
from .trace import TraceBuilder, records


WORKER_PATH = Path(__file__).with_name("candidate_worker.py")
WORKER_ARGV_SUFFIX = ("-I", "-S", "-B", str(WORKER_PATH))
PINNED_PYTHON_SHA256 = "6999015a1fc8a43b8fe5381135cd1b49b0349a77b9717fae9f92d58fd662a8ab"


@dataclass(frozen=True, slots=True)
class WorkerReceipt:
    argv: tuple[str, ...]
    environment: Mapping[str, str]
    input_sha256: str
    input_bytes: int
    output_hex: str
    output_sha256: str
    returncode: int
    runtime_sha256: str
    stderr_hex: str
    worker_source_sha256: str


def public_histories(
    sources: Sequence[SourceObject], orientation: int
) -> tuple[PublicBuildHistory, ...]:
    """Materialize only public OPEN/JAMMED histories from externally supplied orientation."""
    return tuple(
        PublicBuildHistory(
            source.probe(),
            build_consequence(source, orientation, ACT_0),
            build_consequence(source, orientation, ACT_1),
        )
        for source in sources
    )


def construct_model(histories: Sequence[PublicBuildHistory]) -> AffineModel:
    return fit_public_histories(histories)


def launch_worker(python_executable: Path, model: bytes, request: bytes) -> WorkerReceipt:
    """Launch only the fixed worker with empty environment and an empty cwd."""
    if not python_executable.is_absolute() or not python_executable.is_file():
        raise ContractError("worker runtime must be an absolute regular file")
    runtime_sha256 = hashlib.sha256(python_executable.resolve().read_bytes()).hexdigest()
    if runtime_sha256 != PINNED_PYTHON_SHA256:
        raise ContractError("worker runtime differs from the pinned CPython 3.11.7 binary")
    stdin = validate_organism_boundary({"model": model, "request": request})
    argv = (str(python_executable), *WORKER_ARGV_SUFFIX)
    with tempfile.TemporaryDirectory(prefix="gsmcc-worker-") as empty_cwd:
        completed = subprocess.run(
            argv,
            input=stdin,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=empty_cwd,
            env={},
            close_fds=True,
            timeout=5,
            check=False,
        )
    if completed.returncode != 0:
        raise ContractError(f"isolated worker refused input with exit {completed.returncode}")
    decode_response(completed.stdout)
    return WorkerReceipt(
        argv, {}, sha256(stdin), len(stdin), completed.stdout.hex(), sha256(completed.stdout),
        completed.returncode, runtime_sha256, completed.stderr.hex(), sha256(WORKER_PATH.read_bytes()),
    )


def trace_synthetic_software_fixture(
    *, python_executable: Path, orientation_nonce: bytes, orientation_commitment: str,
    model: bytes, source: SourceObject, history: int, intervention: str = "intact",
    request_override: bytes | None = None, lock_cause: str = "BROKEN-LATCH",
) -> list[dict[str, object]]:
    """Create one non-scientific fixture; caller supplies all custody-sensitive bytes.

    The helper is intentionally not a scientific runner.  Its final event
    reveals orientation only after the fixture's sole output and score are
    sealed.  An official cohort requires a later registered runner.
    """
    orientation = orientation_from_reveal(orientation_nonce, orientation_commitment)
    trace = TraceBuilder()
    commit = trace.append("orientation_commit", "custody", {
        "commitment": orientation_commitment,
    })
    build_events = []
    for history_item in public_histories(
        tuple(
            SourceObject(polarity, amplitude, offset)
            for polarity in (-1, 1)
            for amplitude in (1, 2, 3, 4)
            for offset in (-3, 3)
        ),
        orientation,
    ):
        build_events.append(trace.append("public_build_history", "WORLD", {
            "act0_terminal": history_item.act0_terminal,
            "act1_terminal": history_item.act1_terminal,
            "frame_0": history_item.carrier.frame_0,
            "frame_1": history_item.carrier.frame_1,
        }, (commit.event_id,)))
    model_event = trace.append("model_seal", "LEARNING", {
        "model_hex": model.hex(), "model_sha256": sha256(model), "model_bytes": len(model),
    }, tuple(event.event_id for event in build_events))
    probe = trace.append("public_probe", "WORLD", {
        "frame_0": source.probe().frame_0,
        "frame_1": source.probe().frame_1,
    }, (model_event.event_id,))
    carrier = source.probe()
    carrier_event = trace.append("carrier_seal", "BINDING", {
        "carrier_hex": carrier.payload_bytes().hex(),
        "carrier_sha256": sha256(carrier.payload_bytes()),
    }, (probe.event_id,))
    request = request_override if request_override is not None else encode_request(carrier, history)
    intervention_event = trace.append("intervention", "custody", {
        "kind": intervention, "request_hex": request.hex(), "request_sha256": sha256(request),
    }, (carrier_event.event_id,))
    receipt = launch_worker(python_executable, model, request)
    distinction, outcome = decode_response(bytes.fromhex(receipt.output_hex))
    worker = trace.append("worker_return", "WIRE", {
        "distinction": distinction,
        "outcome": outcome,
        "worker_receipt": {
            "argv": list(receipt.argv), "environment": dict(receipt.environment),
            "input_bytes": receipt.input_bytes, "input_sha256": receipt.input_sha256,
            "output_hex": receipt.output_hex, "output_sha256": receipt.output_sha256,
            "returncode": receipt.returncode, "runtime_sha256": receipt.runtime_sha256,
            "stderr_hex": receipt.stderr_hex,
            "worker_source_sha256": receipt.worker_source_sha256,
        },
    }, (model_event.event_id, carrier_event.event_id, intervention_event.event_id))
    transition = (
        step_ready(source, orientation, outcome)
        if history == HISTORY_READY else step_locked(outcome, lock_cause)
    )
    world = trace.append("world_transition", "WORLD", {
        "action": transition.action, "sensor_frame": transition.sensor_frame,
        "world_state": transition.world_state,
    }, (worker.event_id,))
    score = trace.append("private_score", "evaluator", {
        "accepted": transition.accepted,
        "source": {"amplitude": source.amplitude, "offset": source.offset, "polarity": source.polarity},
    }, (world.event_id, commit.event_id))
    trace.append("orientation_reveal", "custody", {
        "orientation_reveal_hex": orientation_nonce.hex(),
    }, (score.event_id,))
    return records(trace.events)
