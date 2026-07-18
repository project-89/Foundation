#!/usr/bin/env python3
"""Independent binary32 current-meter reference; execution currently forbidden.

This module shares no code with the Rust candidate or fixture generator. The
builder may syntax-compile and hash it, but must not call ``characterize``.
"""

from __future__ import annotations

import math
import struct
from dataclasses import dataclass
from typing import Sequence


CUTOFF_WORD = 0x322BCC77
BRANCH_EXPRESSION = "atan(numerator/denominator)"


def f32(value: float) -> float:
    return struct.unpack(">f", struct.pack(">f", value))[0]


def word(value: float) -> str:
    return struct.pack(">f", f32(value)).hex()


def add(left: float, right: float) -> float:
    return f32(f32(left) + f32(right))


def sub(left: float, right: float) -> float:
    return f32(f32(left) - f32(right))


def mul(left: float, right: float) -> float:
    return f32(f32(left) * f32(right))


def transpose(matrix: Sequence[float]) -> tuple[float, ...]:
    return (
        matrix[0], matrix[3], matrix[6],
        matrix[1], matrix[4], matrix[7],
        matrix[2], matrix[5], matrix[8],
    )


def matrix_product(left: Sequence[float], right: Sequence[float]) -> tuple[float, ...]:
    result = []
    for row in range(3):
        for column in range(3):
            p0 = mul(left[row * 3], right[column])
            p1 = mul(left[row * 3 + 1], right[3 + column])
            p2 = mul(left[row * 3 + 2], right[6 + column])
            result.append(add(add(p0, p1), p2))
    return tuple(result)


def matrix_trace(matrix: Sequence[float]) -> float:
    return add(add(matrix[0], matrix[4]), matrix[8])


@dataclass(frozen=True)
class PairRecord:
    site: int
    left_position: int
    right_position: int
    tr_a: str
    tr_b: str
    tr_ab: str
    numerator: str
    denominator: str
    branch_taken: bool
    atan_word: str
    prefix_word: str


def characterize(
    frames: Sequence[Sequence[float]],
    neighbors: Sequence[Sequence[int]],
) -> dict:
    """Return the frozen trace. Calling this is forbidden in the builder stage."""
    if len(frames) != len(neighbors):
        raise ValueError("frames/neighbors length mismatch")
    records = []
    sites = []
    total = f32(0.0)
    cutoff = struct.unpack(">f", struct.pack(">I", CUTOFF_WORD))[0]
    for site, outgoing in enumerate(neighbors):
        center_t = transpose(frames[site])
        local = f32(0.0)
        for left_position in range(len(outgoing)):
            for right_position in range(left_position + 1, len(outgoing)):
                left = outgoing[left_position]
                right = outgoing[right_position]
                a = matrix_product(center_t, frames[left])
                b = matrix_product(center_t, frames[right])
                ab = matrix_product(a, b)
                tr_a = matrix_trace(a)
                tr_b = matrix_trace(b)
                tr_ab = matrix_trace(ab)
                numerator = sub(add(add(sub(tr_ab, mul(tr_a, tr_b)), tr_a), tr_b), 1.0)
                denominator = add(add(add(1.0, tr_a), tr_b), tr_ab)
                branch_taken = abs(denominator) > cutoff
                if branch_taken:
                    contribution = f32(math.atan(numerator / denominator))
                else:
                    contribution = f32(0.0)
                local = add(local, contribution)
                total = add(total, contribution)
                records.append(
                    PairRecord(
                        site=site,
                        left_position=left_position,
                        right_position=right_position,
                        tr_a=word(tr_a),
                        tr_b=word(tr_b),
                        tr_ab=word(tr_ab),
                        numerator=word(numerator),
                        denominator=word(denominator),
                        branch_taken=branch_taken,
                        atan_word=word(contribution),
                        prefix_word=word(total),
                    ).__dict__
                )
        sites.append(word(f32(local / f32(f32(4.0) * f32(math.pi)))))
    return {
        "pairs": records,
        "site_words": sites,
        "total_word": word(f32(total / f32(f32(4.0) * f32(math.pi)))),
    }


if __name__ == "__main__":
    raise SystemExit("EXECUTION_FORBIDDEN: independent current reference is source-only")

