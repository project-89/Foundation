#!/usr/bin/env python3
"""Fresh-process RETENTION v1.4-v1.6 functional/direct/theta reader.

The import surface is deliberately barren: this module imports no writer,
runner, evaluator, replay, WORLD, or state-store code.  One canonical request
enters, one exact reader object leaves, and the process exits.
"""

from __future__ import annotations

import json
import math
import sys
from typing import Any

import numpy as np


READER_ID = "lm-core-retention-static-k-reader-v1.6"
NODES = 24
CUE_SITES = 8
FUNCTIONAL_MAX_STEPS = 5000
FUNCTIONAL_TOLERANCE = 1e-10
STEP_MULTIPLIER = 0.5
DECODERS = {"functional", "direct", "theta"}
PUBLIC_CONSTANTS = {
    "cue_sites": CUE_SITES,
    "functional_max_steps": FUNCTIONAL_MAX_STEPS,
    "functional_tolerance": FUNCTIONAL_TOLERANCE,
    "nodes": NODES,
    "step_multiplier": STEP_MULTIPLIER,
}


class ReaderError(ValueError):
    """A strict reader request is malformed or numerically unusable."""


def _reject_constant(token: str) -> None:
    raise ReaderError(f"non-finite JSON token is forbidden: {token}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ReaderError(f"duplicate JSON key is forbidden: {key}")
        result[key] = value
    return result


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(
        value,
        allow_nan=False,
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")


def parse_canonical_stdin(raw: bytes) -> dict[str, Any]:
    if not raw or raw.endswith(b"\n") is False or raw.count(b"\n") != 1:
        raise ReaderError("stdin must be one canonical JSON object followed by one newline")
    try:
        value = json.loads(
            raw[:-1].decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as error:
        raise ReaderError(f"stdin is not strict JSON: {error}") from error
    if not isinstance(value, dict) or canonical_bytes(value) + b"\n" != raw:
        raise ReaderError("stdin is not in the frozen canonical JSON encoding")
    return value


def _float_vector(value: Any, length: int, label: str) -> np.ndarray:
    if not isinstance(value, list) or len(value) != length:
        raise ReaderError(f"{label} must contain exactly {length} entries")
    if any(type(item) is not float or not math.isfinite(item) for item in value):
        raise ReaderError(f"{label} entries must be finite float64 JSON numbers")
    vector = np.ascontiguousarray(value, dtype=np.float64)
    if vector.shape != (length,) or not np.all(np.isfinite(vector)):
        raise ReaderError(f"{label} does not materialize as finite float64")
    return vector


def _coupling(value: Any) -> np.ndarray:
    if not isinstance(value, list) or len(value) != NODES:
        raise ReaderError("coupling must contain exactly 24 rows")
    matrix = np.empty((NODES, NODES), dtype=np.float64)
    for i, row in enumerate(value):
        matrix[i] = _float_vector(row, NODES, f"coupling row {i}")
    if np.any(matrix < 0.0) or not np.array_equal(matrix, matrix.T):
        raise ReaderError("coupling must be reciprocal and entrywise nonnegative")
    if np.any(np.diag(matrix) != 0.0):
        raise ReaderError("coupling diagonal must be exactly zero")
    return np.ascontiguousarray(matrix, dtype=np.float64)


def _cue(value: Any) -> tuple[np.ndarray, np.ndarray]:
    if not isinstance(value, dict) or set(value) != {"indices", "phases"}:
        raise ReaderError("cue has unexpected fields")
    indices = value["indices"]
    if (
        not isinstance(indices, list)
        or len(indices) != CUE_SITES
        or any(type(item) is not int for item in indices)
        or indices != sorted(set(indices))
        or not all(0 <= item < NODES for item in indices)
    ):
        raise ReaderError("cue indices must be eight distinct sorted site indices")
    return np.asarray(indices, dtype=np.int64), _float_vector(value["phases"], CUE_SITES, "cue phases")


def _lipschitz_bound(coupling: np.ndarray) -> float:
    off_diagonal = np.array(coupling, copy=True)
    np.fill_diagonal(off_diagonal, 0.0)
    bound = math.sqrt(2.0) * float(np.sum(np.abs(off_diagonal), dtype=np.float64))
    if not math.isfinite(bound) or bound <= 0.0:
        raise ReaderError("coupling has no usable Lipschitz bound")
    return bound


def _functional(coupling: np.ndarray, cue_indices: np.ndarray, cue_phases: np.ndarray) -> dict[str, Any]:
    phase = np.zeros(NODES, dtype=np.float64)
    phase[cue_indices] = cue_phases
    unseen = np.setdiff1d(np.arange(NODES, dtype=np.int64), cue_indices, assume_unique=True)
    step_size = STEP_MULTIPLIER / _lipschitz_bound(coupling)
    converged = False
    applied_steps = 0
    for applied_steps in range(1, FUNCTIONAL_MAX_STEPS + 1):
        differences = phase[np.newaxis, :] - phase[:, np.newaxis]
        drift = np.sum(coupling * np.sin(differences), axis=1, dtype=np.float64)
        update = step_size * drift[unseen]
        nxt = np.array(phase, copy=True)
        nxt[unseen] = phase[unseen] + update
        nxt[cue_indices] = cue_phases
        if not np.all(np.isfinite(nxt)):
            raise ReaderError("functional reader produced a non-finite prediction")
        phase = nxt
        if float(np.max(np.abs(update))) < FUNCTIONAL_TOLERANCE:
            converged = True
            break
    return {
        "applied_steps": applied_steps,
        "converged": converged,
        "prediction": [float(item) for item in phase.tolist()],
    }


def _direct(coupling: np.ndarray, cue_indices: np.ndarray, cue_phases: np.ndarray) -> dict[str, Any]:
    prediction = np.zeros(NODES, dtype=np.float64)
    prediction[cue_indices] = cue_phases
    cue_phasors = np.exp(1j * cue_phases)
    for site in range(NODES):
        if site in cue_indices:
            continue
        z = np.sum(coupling[site, cue_indices] * cue_phasors)
        prediction[site] = math.atan2(float(np.imag(z)), float(np.real(z)))
    return {
        "applied_steps": 0,
        "converged": True,
        "prediction": [float(item) for item in prediction.tolist()],
    }


def read_once(request: dict[str, Any]) -> dict[str, Any]:
    if set(request) != {"constants", "decoder", "payload"}:
        raise ReaderError("reader request has unexpected fields")
    if request["constants"] != PUBLIC_CONSTANTS:
        raise ReaderError("reader constants do not match the frozen decoder constants")
    decoder = request["decoder"]
    payload = request["payload"]
    if decoder not in DECODERS or not isinstance(payload, dict):
        raise ReaderError("reader decoder is not registered")
    if decoder == "theta":
        if set(payload) != {"theta"}:
            raise ReaderError("theta reader received a forbidden field")
        theta = _float_vector(payload["theta"], NODES, "theta")
        return {
            "applied_steps": 0,
            "converged": True,
            "prediction": [float(item) for item in theta.tolist()],
        }
    if set(payload) != {"coupling", "cue"}:
        raise ReaderError("coupling reader received a forbidden field")
    coupling = _coupling(payload["coupling"])
    cue_indices, cue_phases = _cue(payload["cue"])
    return (
        _functional(coupling, cue_indices, cue_phases)
        if decoder == "functional"
        else _direct(coupling, cue_indices, cue_phases)
    )


def main() -> int:
    try:
        output = read_once(parse_canonical_stdin(sys.stdin.buffer.read()))
    except (ReaderError, FloatingPointError) as error:
        sys.stderr.write(f"RETENTION_READER_REFUSED: {error}\n")
        return 2
    sys.stdout.buffer.write(canonical_bytes(output) + b"\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
