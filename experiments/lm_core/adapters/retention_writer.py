#!/usr/bin/env python3
"""One-shot RETENTION v1.4-v1.6 normalized Hebbian proposal writer.

This executable is intentionally tiny and separate from every reader.  It
accepts one canonical-JSON request on stdin, emits one canonical-JSON proposal
on stdout, and exits.  It has no seed, carrier, class, evaluator, or state-store
input.  The trusted coordinator owns the causal reads which authorize the
request and records the resulting proposal.
"""

from __future__ import annotations

import json
import math
import sys
from typing import Any

import numpy as np


WRITER_ID = "lm-core-retention-static-k-writer-v1.6"
NODES = 24
PATTERNS = 6
MASK_PAIRS = 55


class WriterError(ValueError):
    """A strict writer request is malformed or numerically unusable."""


def _reject_constant(token: str) -> None:
    raise WriterError(f"non-finite JSON token is forbidden: {token}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise WriterError(f"duplicate JSON key is forbidden: {key}")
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
        raise WriterError("stdin must be one canonical JSON object followed by one newline")
    try:
        value = json.loads(
            raw[:-1].decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as error:
        raise WriterError(f"stdin is not strict JSON: {error}") from error
    if not isinstance(value, dict) or canonical_bytes(value) + b"\n" != raw:
        raise WriterError("stdin is not in the frozen canonical JSON encoding")
    return value


def _float_matrix(value: Any, rows: int, columns: int, label: str) -> np.ndarray:
    if not isinstance(value, list) or len(value) != rows:
        raise WriterError(f"{label} must contain exactly {rows} rows")
    for row in value:
        if not isinstance(row, list) or len(row) != columns:
            raise WriterError(f"{label} rows must contain exactly {columns} entries")
        if any(type(item) is not float or not math.isfinite(item) for item in row):
            raise WriterError(f"{label} entries must be finite float64 JSON numbers")
    matrix = np.ascontiguousarray(value, dtype=np.float64)
    if matrix.shape != (rows, columns) or not np.all(np.isfinite(matrix)):
        raise WriterError(f"{label} does not materialize as finite float64")
    return matrix


def _pair_mask(value: Any) -> tuple[tuple[int, int], ...]:
    if not isinstance(value, list) or len(value) != MASK_PAIRS:
        raise WriterError(f"mask must contain exactly {MASK_PAIRS} unordered pairs")
    pairs: list[tuple[int, int]] = []
    for item in value:
        if (
            not isinstance(item, list)
            or len(item) != 2
            or type(item[0]) is not int
            or type(item[1]) is not int
        ):
            raise WriterError("each mask entry must be an integer pair")
        i, j = item
        if not 0 <= i < j < NODES:
            raise WriterError("mask pairs must satisfy 0 <= i < j < 24")
        pairs.append((i, j))
    if pairs != sorted(set(pairs)):
        raise WriterError("mask pairs must be unique and lexicographically sorted")
    return tuple(pairs)


def normalized_proposal(request: dict[str, Any]) -> dict[str, Any]:
    if set(request) != {"bank", "dimensions", "mask"}:
        raise WriterError("writer request has unexpected fields")
    if request["dimensions"] != {"nodes": NODES, "patterns": PATTERNS}:
        raise WriterError("writer dimensions are not the frozen 6 by 24 dimensions")
    bank = _float_matrix(request["bank"], PATTERNS, NODES, "bank")
    mask = _pair_mask(request["mask"])
    raw = np.zeros((NODES, NODES), dtype=np.float64)
    with np.errstate(over="raise", invalid="raise"):
        for i, j in mask:
            value = float(np.sum(np.cos(bank[:, i] - bank[:, j]), dtype=np.float64) / PATTERNS)
            raw[i, j] = value
            raw[j, i] = value
        norm = float(np.linalg.norm(raw, ord="fro"))
    if not math.isfinite(norm) or norm == 0.0:
        raise WriterError("raw Hebbian proposal has zero or non-finite Frobenius norm")
    proposal = np.ascontiguousarray(raw / norm, dtype=np.float64)
    if not np.all(np.isfinite(proposal)):
        raise WriterError("normalized proposal is non-finite")
    return {"proposal": [[float(item) for item in row] for row in proposal.tolist()]}


def main() -> int:
    try:
        output = normalized_proposal(parse_canonical_stdin(sys.stdin.buffer.read()))
    except (WriterError, FloatingPointError) as error:
        sys.stderr.write(f"RETENTION_WRITER_REFUSED: {error}\n")
        return 2
    sys.stdout.buffer.write(canonical_bytes(output) + b"\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
