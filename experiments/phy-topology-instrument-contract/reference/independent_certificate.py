#!/usr/bin/env python3
"""Separately authored exact signed-preimage certificate implementation.

Dependency boundary: standard-library typing only. This file does not import
the fixture generator, Rust candidate, current reference, or successor module.
The builder may syntax-compile and hash it but must not call ``certify``.
"""

from __future__ import annotations

from typing import Iterable, Mapping, Sequence


def permutation_sign(mapped: Sequence[int], selected: Sequence[int]) -> int | None:
    if len(mapped) != 4 or len(selected) != 4:
        raise ValueError("top cells must have four ordered vertices")
    if len(set(mapped)) != 4 or set(mapped) != set(selected):
        return None
    positions = [selected.index(value) for value in mapped]
    inversions = sum(
        positions[left] > positions[right]
        for left in range(4)
        for right in range(left + 1, 4)
    )
    return 1 if inversions % 2 == 0 else -1


def certify(
    source_cells: Iterable[Mapping[str, object]],
    vertex_map: Sequence[int],
    selected_cell: Mapping[str, object],
) -> dict:
    """Return an exact trace. Calling this is forbidden in the builder stage."""
    selected = tuple(int(value) for value in selected_cell["vertices"])
    target_coefficient = int(selected_cell["coefficient"])
    if target_coefficient not in (-1, 1):
        raise ValueError("target coefficient must be +/-1")
    trace = []
    degree = 0
    for source_index, cell in enumerate(source_cells):
        vertices = tuple(int(value) for value in cell["vertices"])
        coefficient = int(cell["coefficient"])
        if coefficient not in (-1, 1):
            raise ValueError("source coefficient must be +/-1")
        mapped = tuple(vertex_map[vertex] for vertex in vertices)
        sign = permutation_sign(mapped, selected)
        contribution = 0 if sign is None else coefficient * target_coefficient * sign
        degree += contribution
        trace.append(
            {
                "source_index": source_index,
                "mapped": list(mapped),
                "degenerate": sign is None,
                "permutation_sign": 0 if sign is None else sign,
                "contribution": contribution,
            }
        )
    return {"degree": degree, "trace": trace}


if __name__ == "__main__":
    raise SystemExit("EXECUTION_FORBIDDEN: independent certificate is source-only")

