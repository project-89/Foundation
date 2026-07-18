#!/usr/bin/env python3
"""Materialize deterministic topology-instrument *input* fixtures only.

The program does not import the current reference, Rust candidate, successor
estimator, or independent certificate. It emits no contribution, prefix,
site-total, reference-total, certificate-trace, certificate-result, outcome,
or verdict byte.
"""

from __future__ import annotations

import argparse
import ctypes
import ctypes.util
import hashlib
import itertools
import json
import math
import struct
from pathlib import Path
from typing import Iterable, Sequence


ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / "artifacts" / "sha256"
FIXTURES = ROOT / "fixtures"
MUTATION_BASES = ROOT / "mutation_bases"

PURE_GAUGE_EXPRESSION = "R_i * transpose(R_j)"
PARENT_HEAD = "bb6aa28959148f6a24e6b17399af6a6b9eaffea0"
FROZEN_HASHES = {
    "fixture_schema": "4581e41fd8c43ee48b3b6dde7ea418552b3e710583dc69270dcf6ea0bf8b5f73",
    "negative_contract": "c5a331305b53030fd97450cc6a6a0045e05885058ab5afce8d9353b2df8df85e",
    "topology_rs": "c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647",
    "frame_rs": "b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c",
    "graph_rs": "1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06",
    "lean_module": "fc6b8ec60610ef139e80e8b7e68396d4b70f3666d2a375a3cc52dc093a131934",
}

IDENTITY_WORDS = [
    "3f800000", "00000000", "00000000",
    "00000000", "3f800000", "00000000",
    "00000000", "00000000", "3f800000",
]
ZERO_WORDS = ["00000000"] * 9


def canonical_bytes(value: object) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def write_exact(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != data:
            raise RuntimeError(f"refusing to overwrite nonidentical bytes: {path}")
        return
    path.write_bytes(data)


def write_json(path: Path, value: object) -> None:
    write_exact(path, canonical_bytes(value))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def store_bytes(data: bytes, encoding: str, count: int) -> dict:
    if not data or count < 1:
        raise ValueError("addressed artifacts require positive bytes and count")
    digest = sha256_bytes(data)
    path = STORE / digest
    write_exact(path, data)
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": digest,
        "bytes": len(data),
        "count": count,
        "encoding": encoding,
    }


def store_json(value: object, encoding: str, count: int) -> dict:
    return store_bytes(canonical_bytes(value), encoding, count)


def store_u32(values: Sequence[int]) -> dict:
    if any(value < 0 or value > 0xFFFF_FFFF for value in values):
        raise ValueError("u32 artifact contains an out-of-range value")
    return store_bytes(
        b"".join(struct.pack("<I", value) for value in values),
        "little-endian-u32-v1",
        len(values),
    )


def store_matrices(matrices: Sequence[Sequence[str]]) -> dict:
    if any(len(matrix) != 9 for matrix in matrices):
        raise ValueError("matrix artifact requires nine words per matrix")
    return store_json(list(map(list, matrices)), "mat3-f32-hex-row-major-v1", len(matrices))


def f32_word(value: float) -> str:
    return struct.pack(">f", value).hex()


def signed_word(value: int) -> str:
    if value == 0:
        return "00000000"
    if value == 1:
        return "3f800000"
    if value == -1:
        return "bf800000"
    raise ValueError(value)


def determinant3(matrix: Sequence[int]) -> int:
    return (
        matrix[0] * (matrix[4] * matrix[8] - matrix[5] * matrix[7])
        - matrix[1] * (matrix[3] * matrix[8] - matrix[5] * matrix[6])
        + matrix[2] * (matrix[3] * matrix[7] - matrix[4] * matrix[6])
    )


def g24() -> list[list[int]]:
    matrices = []
    for permutation in itertools.permutations((0, 1, 2)):
        for signs in itertools.product((-1, 1), repeat=3):
            matrix = [0] * 9
            for row, column in enumerate(permutation):
                matrix[row * 3 + column] = signs[row]
            if determinant3(matrix) == 1:
                matrices.append(matrix)
    matrices.sort()
    if len(matrices) != 24:
        raise AssertionError("G24 generator did not emit 24 matrices")
    return matrices


def transpose_int(matrix: Sequence[int]) -> list[int]:
    return [matrix[0], matrix[3], matrix[6], matrix[1], matrix[4], matrix[7], matrix[2], matrix[5], matrix[8]]


def multiply_int(left: Sequence[int], right: Sequence[int]) -> list[int]:
    return [
        sum(left[row * 3 + inner] * right[inner * 3 + column] for inner in range(3))
        for row in range(3)
        for column in range(3)
    ]


def diamond_graph(size: int) -> dict:
    if size < 1:
        raise ValueError("diamond size must be positive")
    node_count = 2 * size * size * size
    undirected = []
    for ix in range(size):
        for iy in range(size):
            for iz in range(size):
                cell = ix * size * size + iy * size + iz
                a = 2 * cell
                b = 2 * cell + 1
                undirected.append((a, b))
                cx = size - 1 if ix == 0 else ix - 1
                undirected.append((a, 2 * (cx * size * size + iy * size + iz) + 1))
                cy = size - 1 if iy == 0 else iy - 1
                undirected.append((a, 2 * (ix * size * size + cy * size + iz) + 1))
                cz = size - 1 if iz == 0 else iz - 1
                undirected.append((a, 2 * (ix * size * size + iy * size + cz) + 1))
    degree = [0] * node_count
    for left, right in undirected:
        degree[left] += 1
        degree[right] += 1
    row_ptr = [0]
    for value in degree:
        row_ptr.append(row_ptr[-1] + value)
    src = [0] * row_ptr[-1]
    dst = [0] * row_ptr[-1]
    cursor = row_ptr[:-1].copy()
    for left, right in undirected:
        src[cursor[left]] = left
        dst[cursor[left]] = right
        cursor[left] += 1
        src[cursor[right]] = right
        dst[cursor[right]] = left
        cursor[right] += 1
    neighbors = []
    for node in range(node_count):
        seen = set()
        ordered = []
        for destination in dst[row_ptr[node]:row_ptr[node + 1]]:
            if destination not in seen:
                seen.add(destination)
                ordered.append(destination)
        neighbors.append(ordered)
    return {
        "n_nodes": node_count,
        "n_edges": len(src),
        "src": src,
        "dst": dst,
        "row_ptr": row_ptr,
        "raw_outdegree": degree,
        "deduplicated_neighbors": neighbors,
    }


def graph_artifacts(graph: dict) -> dict:
    return {
        "n_nodes": graph["n_nodes"],
        "n_edges_declared": graph["n_edges"],
        "src": store_u32(graph["src"]),
        "dst": store_u32(graph["dst"]),
        "row_ptr": store_u32(graph["row_ptr"]),
        "raw_outdegree": store_u32(graph["raw_outdegree"]),
        "deduplicated_neighbors": store_json(
            graph["deduplicated_neighbors"], "canonical-json", graph["n_nodes"]
        ),
    }


class MpfrStruct(ctypes.Structure):
    _fields_ = [
        ("_mpfr_prec", ctypes.c_long),
        ("_mpfr_sign", ctypes.c_int),
        ("_mpfr_exp", ctypes.c_long),
        ("_mpfr_d", ctypes.POINTER(ctypes.c_ulong)),
    ]


class Mpfr:
    RNDN = 0

    def __init__(self) -> None:
        candidate = ctypes.util.find_library("mpfr")
        for fallback in (candidate, "/opt/homebrew/lib/libmpfr.dylib", "/usr/local/lib/libmpfr.dylib"):
            if fallback:
                try:
                    self.library = ctypes.CDLL(fallback)
                    self.path = str(fallback)
                    break
                except OSError:
                    continue
        else:
            raise RuntimeError("MPFR library not found; smooth fixtures cannot be materialized")
        pointer = ctypes.POINTER(MpfrStruct)
        self.library.mpfr_init2.argtypes = [pointer, ctypes.c_long]
        self.library.mpfr_clear.argtypes = [pointer]
        self.library.mpfr_set_ui.argtypes = [pointer, ctypes.c_ulong, ctypes.c_int]
        self.library.mpfr_set.argtypes = [pointer, pointer, ctypes.c_int]
        self.library.mpfr_const_pi.argtypes = [pointer, ctypes.c_int]
        self.library.mpfr_mul_ui.argtypes = [pointer, pointer, ctypes.c_ulong, ctypes.c_int]
        self.library.mpfr_div_ui.argtypes = [pointer, pointer, ctypes.c_ulong, ctypes.c_int]
        self.library.mpfr_sin.argtypes = [pointer, pointer, ctypes.c_int]
        self.library.mpfr_cos.argtypes = [pointer, pointer, ctypes.c_int]
        self.library.mpfr_neg.argtypes = [pointer, pointer, ctypes.c_int]
        self.library.mpfr_mul.argtypes = [pointer, pointer, pointer, ctypes.c_int]
        self.library.mpfr_add.argtypes = [pointer, pointer, pointer, ctypes.c_int]
        self.library.mpfr_get_flt.argtypes = [pointer, ctypes.c_int]
        self.library.mpfr_get_flt.restype = ctypes.c_float

    def number(self, value: int = 0) -> "MpNumber":
        number = MpNumber(self)
        self.library.mpfr_set_ui(ctypes.byref(number.raw), value, self.RNDN)
        return number


class MpNumber:
    def __init__(self, context: Mpfr) -> None:
        self.context = context
        self.raw = MpfrStruct()
        self.live = True
        context.library.mpfr_init2(ctypes.byref(self.raw), 256)

    def __del__(self) -> None:
        if getattr(self, "live", False):
            self.context.library.mpfr_clear(ctypes.byref(self.raw))
            self.live = False

    def copy(self) -> "MpNumber":
        result = MpNumber(self.context)
        self.context.library.mpfr_set(
            ctypes.byref(result.raw), ctypes.byref(self.raw), Mpfr.RNDN
        )
        return result

    def word(self) -> str:
        value = self.context.library.mpfr_get_flt(ctypes.byref(self.raw), Mpfr.RNDN)
        return f32_word(value)


def mp_unary(context: Mpfr, operation: str, value: MpNumber) -> MpNumber:
    result = MpNumber(context)
    getattr(context.library, operation)(ctypes.byref(result.raw), ctypes.byref(value.raw), Mpfr.RNDN)
    return result


def mp_binary(context: Mpfr, operation: str, left: MpNumber, right: MpNumber) -> MpNumber:
    result = MpNumber(context)
    getattr(context.library, operation)(
        ctypes.byref(result.raw), ctypes.byref(left.raw), ctypes.byref(right.raw), Mpfr.RNDN
    )
    return result


def smooth_mpfr_matrices(size: int, graph: dict, context: Mpfr) -> tuple[list[list[str]], list[list[str]]]:
    high_precision = {}
    word_matrices = {}
    for ix in range(size):
        angle = context.number()
        context.library.mpfr_const_pi(ctypes.byref(angle.raw), Mpfr.RNDN)
        context.library.mpfr_mul_ui(ctypes.byref(angle.raw), ctypes.byref(angle.raw), 2 * ix, Mpfr.RNDN)
        context.library.mpfr_div_ui(ctypes.byref(angle.raw), ctypes.byref(angle.raw), size, Mpfr.RNDN)
        angle = mp_unary(context, "mpfr_sin", angle)
        context.library.mpfr_div_ui(ctypes.byref(angle.raw), ctypes.byref(angle.raw), 16, Mpfr.RNDN)
        sine = mp_unary(context, "mpfr_sin", angle)
        cosine = mp_unary(context, "mpfr_cos", angle)
        negative_sine = mp_unary(context, "mpfr_neg", sine)
        zero = context.number(0)
        one = context.number(1)
        matrix = [cosine, negative_sine, zero, sine, cosine, zero, zero, zero, one]
        high_precision[ix] = matrix
        word_matrices[ix] = [entry.word() for entry in matrix]

    frames = []
    site_ix = []
    for site in range(graph["n_nodes"]):
        cell = site // 2
        ix = cell // (size * size)
        site_ix.append(ix)
        frames.append(word_matrices[ix])

    link_cache = {}
    links = []
    for source, destination in zip(graph["src"], graph["dst"]):
        key = (site_ix[source], site_ix[destination])
        if key not in link_cache:
            left = high_precision[key[0]]
            right_raw = high_precision[key[1]]
            right = [
                right_raw[0], right_raw[3], right_raw[6],
                right_raw[1], right_raw[4], right_raw[7],
                right_raw[2], right_raw[5], right_raw[8],
            ]
            product = []
            for row in range(3):
                for column in range(3):
                    p0 = mp_binary(context, "mpfr_mul", left[row * 3], right[column])
                    p1 = mp_binary(context, "mpfr_mul", left[row * 3 + 1], right[3 + column])
                    p2 = mp_binary(context, "mpfr_mul", left[row * 3 + 2], right[6 + column])
                    partial = mp_binary(context, "mpfr_add", p0, p1)
                    total = mp_binary(context, "mpfr_add", partial, p2)
                    product.append(total.word())
            link_cache[key] = product
        links.append(link_cache[key])
    return frames, links


def input_bundle(
    control_id: str,
    fixture_class: str,
    track: str,
    variant: str,
    scale: object,
    payload: dict,
    deferred: Sequence[str],
    notes: Sequence[str] = (),
) -> dict:
    return {
        "schema_version": "phy-topology-instrument-input-bundle-v1",
        "control_id": control_id,
        "fixture_class": fixture_class,
        "instrument_track": track,
        "variant": variant,
        "scale": scale,
        "source_binding": {"parent_head": PARENT_HEAD, **FROZEN_HASHES},
        "payload": payload,
        "deferred_runtime_outputs": list(deferred),
        "notes": list(notes),
        "execution_authorized": False,
        "scientific_evidence": False,
    }


def register_fixture(index: list[dict], bundle: dict) -> dict:
    data = canonical_bytes(bundle)
    artifact = store_bytes(data, "canonical-json", 1)
    entry = {
        "fixture_id": "sha256:" + artifact["sha256"],
        "control_id": bundle["control_id"],
        "fixture_class": bundle["fixture_class"],
        "instrument_track": bundle["instrument_track"],
        "variant": bundle["variant"],
        "scale": bundle["scale"],
        "input_bundle": artifact,
        "deferred_runtime_outputs": bundle["deferred_runtime_outputs"],
        "schema_v2_2_manifest_materialized": False,
    }
    index.append(entry)
    return entry


CURRENT_DEFERRED = [
    "ordered_pair_schedule",
    "ordered_pair_contributions",
    "ordered_prefixes",
    "site_results",
    "reference_total",
    "expected.reference_behavior",
]
SUCCESSOR_DEFERRED = [
    "certificate_input_bundle",
    "certificate_trace",
    "certificate_result",
    "expected.reference_behavior",
]


def current_payload(graph: dict, frames: Sequence[Sequence[str]], links: Sequence[Sequence[str]] | None, mode: str) -> dict:
    payload = graph_artifacts(graph)
    payload.update(
        {
            "frames": store_matrices(frames),
            "gauge_links": None if links is None else store_matrices(links),
            "evaluation_mode": mode,
            "pure_gauge_expression": PURE_GAUGE_EXPRESSION,
        }
    )
    return payload


def reorder_outgoing(graph: dict, mode: str) -> dict:
    dst = []
    src = []
    for node in range(graph["n_nodes"]):
        row = list(enumerate(graph["dst"][graph["row_ptr"][node]:graph["row_ptr"][node + 1]]))
        if mode == "reverse":
            row.reverse()
        elif mode == "rotate-left-one":
            row = row[1:] + row[:1]
        elif mode == "destination-stable-sort":
            row = sorted(row, key=lambda pair: (pair[1], pair[0]))
        elif mode != "original":
            raise ValueError(mode)
        dst.extend(destination for _, destination in row)
        src.extend([node] * len(row))
    result = dict(graph)
    result["src"] = src
    result["dst"] = dst
    return result


def permutation_sign(permutation: Sequence[int]) -> int:
    inversions = sum(
        permutation[left] > permutation[right]
        for left in range(len(permutation))
        for right in range(left + 1, len(permutation))
    )
    return 1 if inversions % 2 == 0 else -1


BOUNDARY_CELLS = [
    {"vertices": [1, 2, 3, 4], "coefficient": 1},
    {"vertices": [0, 2, 3, 4], "coefficient": -1},
    {"vertices": [0, 1, 3, 4], "coefficient": 1},
    {"vertices": [0, 1, 2, 4], "coefficient": -1},
    {"vertices": [0, 1, 2, 3], "coefficient": 1},
]


def boundary_complex(offset: int = 0) -> dict:
    return {
        "vertices": list(range(offset, offset + 5)),
        "vertex_origins": [[vertex] for vertex in range(offset, offset + 5)],
        "top_cells": [
            {
                "vertices": [vertex + offset for vertex in cell["vertices"]],
                "coefficient": cell["coefficient"],
            }
            for cell in BOUNDARY_CELLS
        ],
    }


def subdivide(complex_record: dict) -> tuple[dict, dict[tuple[int, ...], int]]:
    faces = set()
    for cell in complex_record["top_cells"]:
        vertices = tuple(cell["vertices"])
        for size in range(1, 5):
            faces.update(tuple(sorted(face)) for face in itertools.combinations(vertices, size))
    ordered_faces = sorted(faces, key=lambda face: (len(face), face))
    face_to_vertex = {face: index for index, face in enumerate(ordered_faces)}
    cells = []
    for cell in complex_record["top_cells"]:
        vertices = tuple(cell["vertices"])
        for permutation in itertools.permutations(range(4)):
            prefixes = [
                tuple(sorted(vertices[permutation[index]] for index in range(depth)))
                for depth in range(1, 5)
            ]
            cells.append(
                {
                    "vertices": [face_to_vertex[prefix] for prefix in prefixes],
                    "coefficient": cell["coefficient"] * permutation_sign(permutation),
                }
            )
    return {
        "vertices": list(range(len(ordered_faces))),
        "vertex_origins": [list(face) for face in ordered_faces],
        "top_cells": cells,
    }, face_to_vertex


def transport_map(
    source_subdivision: dict,
    target_face_to_vertex: dict[tuple[int, ...], int],
    old_vertex_map: Sequence[int],
) -> list[int]:
    transported = []
    for face in source_subdivision["vertex_origins"]:
        target_face = tuple(sorted(set(old_vertex_map[vertex] for vertex in face)))
        transported.append(target_face_to_vertex[target_face])
    return transported


def selected_descendant(selected: dict, target_face_to_vertex: dict[tuple[int, ...], int]) -> dict:
    vertices = selected["vertices"]
    prefixes = [tuple(sorted(vertices[:depth])) for depth in range(1, 5)]
    return {
        "vertices": [target_face_to_vertex[prefix] for prefix in prefixes],
        "coefficient": selected["coefficient"],
    }


def complex_artifact(complex_record: dict) -> dict:
    return store_json(complex_record, "oriented-simplicial-complex-v1", len(complex_record["top_cells"]))


def orientation_artifact(complex_record: dict) -> dict:
    return store_json(
        complex_record["top_cells"], "orientation-chain-v1", len(complex_record["top_cells"])
    )


def generate_successor(index: list[dict]) -> None:
    controls = [
        ("K0-CONSTANT", "known-degree-zero", [0, 0, 0, 0, 0], 0, False),
        ("K0-STAR-NONCONSTANT", "known-degree-zero", [0, 1, 2, 3, 0], 0, True),
        ("K1-IDENTITY", "known-degree-plus-one", [0, 1, 2, 3, 4], 1, False),
        ("K-1-SWAP01", "known-degree-minus-one", [1, 0, 2, 3, 4], -1, False),
        (
            "KADD-TWO-IDENTITIES",
            "known-degree-additivity",
            [0, 1, 2, 3, 4, 0, 1, 2, 3, 4],
            2,
            False,
        ),
    ]
    for control_id, fixture_class, initial_map, expected_degree, needs_homotopy in controls:
        if control_id == "KADD-TWO-IDENTITIES":
            first = boundary_complex(0)
            second = boundary_complex(5)
            source = {
                "vertices": first["vertices"] + second["vertices"],
                "vertex_origins": first["vertex_origins"] + second["vertex_origins"],
                "top_cells": first["top_cells"] + second["top_cells"],
            }
        else:
            source = boundary_complex()
        target = boundary_complex()
        vertex_map = list(initial_map)
        selected = {"vertices": [0, 1, 2, 3], "coefficient": 1}
        for level in range(3):
            transport = {
                "level": level,
                "source_vertex_origins": source["vertex_origins"],
                "target_vertex_origins": target["vertex_origins"],
                "rule": "barycenter face maps to barycenter of sorted unique vertex images",
            }
            payload = {
                "subdivision_level": level,
                "source_complex": complex_artifact(source),
                "source_orientation": orientation_artifact(source),
                "target_complex": complex_artifact(target),
                "target_orientation": orientation_artifact(target),
                "simplicial_map": store_json(vertex_map, "simplicial-vertex-map-v1", len(vertex_map)),
                "subdivision_transport": store_json(
                    transport, "subdivision-transport-v1", len(source["vertex_origins"])
                ),
                "selected_target_cell": store_json(
                    selected, "selected-oriented-cell-v1", 1
                ),
                "preregistered_expected_degree": {
                    "value": expected_degree,
                    "origin": "frozen catalog control label; not independently computed",
                    "scientific_evidence": False,
                },
                "smooth_homotopy_proposal": None,
            }
            deferred = list(SUCCESSOR_DEFERRED)
            notes = []
            if needs_homotopy:
                proposal = {
                    "control_id": control_id,
                    "level": level,
                    "image_subcomplex": [0, 1, 2, 3],
                    "proposed_contraction_vertex": 0,
                    "replay_status": "not-executed",
                    "certificate_complete": False,
                }
                payload["smooth_homotopy_proposal"] = store_json(
                    proposal, "canonical-json", 1
                )
                deferred.append("smooth_homotopy_certificate")
                notes.append("homotopy claim is a proposal, not a replayed certificate")
            bundle = input_bundle(
                control_id,
                fixture_class,
                "successor-oriented-degree",
                f"level-{level}",
                {"subdivision_level": level},
                payload,
                deferred,
                notes,
            )
            register_fixture(index, bundle)
            if control_id == "K1-IDENTITY" and level == 0:
                write_json(
                    MUTATION_BASES / "source_orientation.json",
                    {
                        "cells": source["top_cells"],
                        "expected_degree": expected_degree,
                        "computed": False,
                        "provenance": "frozen K1 input orientation; no estimator execution",
                    },
                )
                write_json(
                    MUTATION_BASES / "fixture_payload.json",
                    {
                        "declared_sha256": payload["simplicial_map"]["sha256"],
                        "payload": vertex_map,
                        "provenance": "K1 simplicial map input",
                    },
                )
            if level < 2:
                source_next, _ = subdivide(source)
                target_next, target_faces = subdivide(target)
                vertex_map = transport_map(source_next, target_faces, vertex_map)
                selected = selected_descendant(selected, target_faces)
                source = source_next
                target = target_next


def generate_current(index: list[dict], mpfr: Mpfr) -> None:
    identity_cache = {}
    graph_cache = {}

    def graph(size: int) -> dict:
        graph_cache.setdefault(size, diamond_graph(size))
        return graph_cache[size]

    def identities(count: int) -> list[list[str]]:
        identity_cache.setdefault(count, [IDENTITY_WORDS] * count)
        return identity_cache[count]

    dummy = {
        "n_nodes": 1,
        "n_edges": 4,
        "src": [0, 0, 0, 0],
        "dst": [0, 0, 0, 0],
        "row_ptr": [0, 4],
        "raw_outdegree": [4],
        "deduplicated_neighbors": [[0]],
    }
    register_fixture(
        index,
        input_bundle(
            "C0-IDENTITY-TRACE",
            "identity-null",
            "current-meter-characterization",
            "dummy-degree-four",
            {"dummy_sites": 1},
            current_payload(dummy, identities(1), None, "bare-explicit-raw-neighbors"),
            CURRENT_DEFERRED,
            ["raw neighbor multiplicity is explicit; this is a direct trace control"],
        ),
    )

    for control_id, mode, links_required in (
        ("N0-BARE-IDENTITY", "bare-deduplicated", False),
        ("N1-DRESSED-IDENTITY", "dressed-raw", True),
    ):
        for size in (2, 4, 8, 16):
            value = graph(size)
            links = identities(value["n_edges"]) if links_required else None
            register_fixture(
                index,
                input_bundle(
                    control_id,
                    "identity-null",
                    "current-meter-characterization",
                    f"L{size}",
                    {"L": size},
                    current_payload(value, identities(value["n_nodes"]), links, mode),
                    CURRENT_DEFERRED,
                ),
            )

    rotations = g24()
    rotation_words = [[signed_word(value) for value in matrix] for matrix in rotations]
    value = graph(2)
    for variant, frame in enumerate(rotation_words):
        register_fixture(
            index,
            input_bundle(
                "N2-GLOBAL-G24",
                "global-rotation-null",
                "current-meter-characterization",
                f"g24-{variant:02d}",
                {"L": 2, "g24_index": variant},
                current_payload(
                    value,
                    [frame] * value["n_nodes"],
                    identities(value["n_edges"]),
                    "dressed-raw",
                ),
                CURRENT_DEFERRED,
            ),
        )

    for size in (2, 4, 8, 16):
        value = graph(size)
        integer_frames = [rotations[site % 24] for site in range(value["n_nodes"])]
        frames = [[signed_word(item) for item in matrix] for matrix in integer_frames]
        links = [
            [signed_word(item) for item in multiply_int(integer_frames[source], transpose_int(integer_frames[destination]))]
            for source, destination in zip(value["src"], value["dst"])
        ]
        register_fixture(
            index,
            input_bundle(
                "N3-LOCAL-PURE-GAUGE-G24",
                "local-pure-gauge-null",
                "current-meter-characterization",
                f"L{size}",
                {"L": size},
                current_payload(value, frames, links, "dressed-raw"),
                CURRENT_DEFERRED,
                ["signed-permutation multiplication is exact"],
            ),
        )

    for size in (8, 16, 32):
        value = graph(size)
        frames, links = smooth_mpfr_matrices(size, value, mpfr)
        register_fixture(
            index,
            input_bundle(
                "S0-SMOOTH-PERIODIC-RZ",
                "smooth-trivial-null",
                "current-meter-characterization",
                f"L{size}",
                {"L": size, "mpfr_precision_bits": 256, "mpfr_library": mpfr.path},
                current_payload(value, frames, links, "dressed-raw"),
                [*CURRENT_DEFERRED, "smooth_interval_certificate"],
                ["MPFR inputs are materialized; outward interval evaluation is not authorized"],
            ),
        )

    value = graph(1)
    register_fixture(
        index,
        input_bundle(
            "A0-L1-PARALLEL",
            "parallel-edge-adversary",
            "current-meter-characterization",
            "L1",
            {"L": 1},
            current_payload(
                value,
                identities(value["n_nodes"]),
                identities(value["n_edges"]),
                "bare-deduplicated-and-dressed-raw-comparison",
            ),
            CURRENT_DEFERRED,
        ),
    )
    write_json(
        MUTATION_BASES / "raw_adjacency.json",
        {
            "control_id": "A0-L1-PARALLEL",
            "n_nodes": value["n_nodes"],
            "src": value["src"],
            "dst": value["dst"],
            "row_ptr": value["row_ptr"],
            "raw_multiplicity_preserved": True,
        },
    )

    base = graph(2)
    for permutation in ("original", "reverse", "rotate-left-one", "destination-stable-sort"):
        value = reorder_outgoing(base, permutation)
        register_fixture(
            index,
            input_bundle(
                "A1-OUTGOING-ORDER",
                "outgoing-order-adversary",
                "current-meter-characterization",
                permutation,
                {"L": 2},
                current_payload(
                    value,
                    identities(value["n_nodes"]),
                    identities(value["n_edges"]),
                    "dressed-raw",
                ),
                CURRENT_DEFERRED,
            ),
        )

    cutoff_cases = [
        ("positive-below", "322bcc76"),
        ("positive-at", "322bcc77"),
        ("positive-above", "322bcc78"),
        ("negative-below", "b22bcc76"),
        ("negative-at", "b22bcc77"),
        ("negative-above", "b22bcc78"),
    ]
    scalar_graph = {
        "n_nodes": 3,
        "n_edges": 2,
        "src": [0, 0],
        "dst": [1, 2],
        "row_ptr": [0, 2, 2, 2],
        "raw_outdegree": [2, 0, 0],
        "deduplicated_neighbors": [[1, 2], [], []],
    }
    center = IDENTITY_WORDS
    a = ["bf800000", "00000000", "00000000", *ZERO_WORDS[3:]]
    for name, delta in cutoff_cases:
        b = list(ZERO_WORDS)
        b[4] = delta
        payload = current_payload(scalar_graph, [center, a, b], None, "scalar-kernel")
        payload["scalar_trace_case_input"] = {"delta_word": delta}
        register_fixture(
            index,
            input_bundle(
                "CUT-POS-NEG",
                "cutoff-adversary",
                "current-meter-characterization",
                name,
                {"case": name},
                payload,
                CURRENT_DEFERRED,
            ),
        )

    negative_identity = ["bf800000", "00000000", "00000000", "00000000", "bf800000", "00000000", "00000000", "00000000", "bf800000"]
    payload = current_payload(scalar_graph, [center, negative_identity, ZERO_WORDS], None, "scalar-kernel")
    payload["scalar_trace_case_input"] = {"case": "atan-vs-atan2"}
    register_fixture(
        index,
        input_bundle(
            "BRANCH-ATAN-VS-ATAN2",
            "atan-branch-adversary",
            "current-meter-characterization",
            "single",
            {"case": "atan-vs-atan2"},
            payload,
            CURRENT_DEFERRED,
        ),
    )

    shape_base = graph(2)
    shape_cases = (
        "src-dst-length-mismatch",
        "gauge-src-length-mismatch",
        "out-of-range-node-index",
        "frames-length-mismatch",
        "n-edges-inconsistent",
        "nonfinite-matrix-word",
        "broken-reverse-link-transpose-declaration",
    )
    for case in shape_cases:
        malformed = {key: list(value) if isinstance(value, list) else value for key, value in shape_base.items()}
        frames = [list(matrix) for matrix in identities(shape_base["n_nodes"])]
        links = [list(matrix) for matrix in identities(shape_base["n_edges"])]
        declared_edges = malformed["n_edges"]
        reverse_policy = "transpose"
        if case == "src-dst-length-mismatch":
            malformed["dst"] = malformed["dst"][:-1]
        elif case == "gauge-src-length-mismatch":
            links = links[:-1]
        elif case == "out-of-range-node-index":
            malformed["dst"][0] = malformed["n_nodes"]
        elif case == "frames-length-mismatch":
            frames = frames[:-1]
        elif case == "n-edges-inconsistent":
            declared_edges += 1
        elif case == "nonfinite-matrix-word":
            frames[0][0] = "7fc00000"
        elif case == "broken-reverse-link-transpose-declaration":
            reverse_policy = "same-direction-copy"
        artifacts = graph_artifacts(malformed)
        artifacts["n_edges_declared"] = declared_edges
        artifacts["frames"] = store_matrices(frames)
        artifacts["gauge_links"] = store_matrices(links)
        artifacts["evaluation_mode"] = "preflight-only"
        artifacts["reverse_link_policy"] = reverse_policy
        register_fixture(
            index,
            input_bundle(
                "SHAPE-REJECT",
                "malformed-preflight-only",
                "current-meter-characterization",
                case,
                {"case": case},
                artifacts,
                ["preflight rejection only; estimator invocation forbidden"],
                ["deliberately malformed planted input"],
            ),
        )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--materialize-inputs", action="store_true")
    arguments = parser.parse_args()
    if not arguments.materialize_inputs:
        raise SystemExit("refusing default invocation; pass --materialize-inputs")
    mpfr = Mpfr()
    index: list[dict] = []
    generate_current(index, mpfr)
    generate_successor(index)
    index.sort(key=lambda item: (item["control_id"], json.dumps(item["scale"], sort_keys=True), item["variant"]))
    if len(index) != 74:
        raise AssertionError(f"expected 74 input fixtures, got {len(index)}")
    document = {
        "schema_version": "phy-topology-instrument-input-index-v1",
        "execution_authorized": False,
        "fixture_count": len(index),
        "fixtures": index,
        "frozen_hashes": FROZEN_HASHES,
        "parent_head": PARENT_HEAD,
        "runtime_outputs_materialized": False,
        "scientific_tokens_emitted": [],
        "generator_dependency_boundary": ["python-standard-library", "system-libmpfr"],
        "mpfr_library": mpfr.path,
    }
    write_json(FIXTURES / "index.json", document)
    receipt = {
        "action": "input-fixture-materialization-only",
        "execution_authorized": False,
        "fixture_count": len(index),
        "index_sha256": sha256_bytes(canonical_bytes(document)),
        "mpfr_precision_bits": 256,
        "mpfr_library": mpfr.path,
        "runtime_outputs_materialized": False,
        "scientific_tokens_emitted": [],
    }
    write_json(FIXTURES / "materialization_receipt.json", receipt)
    print(f"input-fixtures-materialized={len(index)}")
    print(f"input-index-sha256={receipt['index_sha256']}")
    print("runtime-derived-fields=absent")
    print("scientific-execution=forbidden")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

