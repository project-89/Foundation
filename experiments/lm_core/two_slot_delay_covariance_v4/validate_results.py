#!/usr/bin/env python3
"""Independent validator and terminalizer for Two-Slot Delay Covariance V4.

The scientific runner writes only append-only blobs, hash-chained raw chunks,
and ``raw-index.json``.  This module reopens those bytes, replays the complete
28,824-row seed bank, checks the write and reciprocity laws before scoring,
executes the two frozen hostile sentinels, computes the preregistered paired
statistics, and only then publishes one terminal result and manifest.

Importing this module is inert.  Its CLI requires the same externally governed
authorization receipt used by the runner.  There is no path that treats a
result directory, a filename, or this validator's own opinion as execution
authority.
"""

from __future__ import annotations

import argparse
import copy
import math
import stat
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from common import (
    CHUNK_INDEX_SCHEMA,
    CHUNK_SCHEMA,
    INDEX_GENESIS_SHA256,
    LEDGER_GENESIS_SHA256,
    OUTPUT_MANIFEST_SCHEMA,
    RESULT_SCHEMA,
    ROOT,
    V4Error,
    f64le_bytes,
    jcs_bytes,
    jcs_sha256,
    parse_f64le,
    parse_i64le,
    parse_json_bytes,
    pcg64_state_sha256,
    publish_no_replace,
    read_jsonl,
    require,
    sha256_bytes,
    sha256_file,
    strict_relative_path,
    validate_authorization,
    validate_static_contract,
    verify_blob,
)
from model import (
    CUE_PERM,
    FORWARD,
    LABELS,
    REVERSE,
    SCORED_ARMS,
    SWAP,
    TRAINED_ARMS,
    adjoint_witness,
    codebook_from_offsets,
    decode_slot,
    ep_update,
    exact_reciprocity,
    hebb_update,
    live_loss,
    seed_row_receipt_sha256,
    slot_swap_matrix,
    slot_swap_unordered_observables,
    student_langevin,
    teacher_transition,
    unordered_observables,
    validate_scientific_seed_plan,
)


RAW_INDEX_SCHEMA = "two-slot-delay-covariance-v4-raw-index-v1"
RESULTS_NAME = "terminal-results.json"
OUTPUT_MANIFEST_NAME = "output-manifest.json"
COMPLETE_NAME = "COMPLETE.json"
RESULT_SENTINEL_SCHEMA = "two-slot-delay-covariance-v4-complete-v1"
EXPECTED_UNIT_IDS = tuple(range(1000, 1024))
BOOTSTRAP_DENOMINATOR = 1 << 24
LOSS_DEFINITION = "loss(theta,target)=sum_{j in logical L}(1-cos(theta_j-theta_L(target,j)))/16"
NUDGE_FORCE_DEFINITION = "minus:H+nudge*loss;plus:H-nudge*loss;same_nonnudge_inputs_and_signed_noise"
OBSERVABLE_DEFINITION = "O_ij(theta)=cos(theta_i-theta_j),canonical_unordered_pairs_lexicographic"
TEACHER_PREDICATES = {
    "FWD": "decoded==forward_map(source) and decoded!=source",
    "REV": "decoded==reverse_map(source) and decoded!=source",
    "PASS_SHUFFLED": "decoded==pass_shift_target(pass,source) and decoded!=source and decoded!=forward_map(source)",
}
INVALID_PRIORITY = (
    "INVALID-ENVIRONMENT",
    "INVALID-SEED",
    "INVALID-EXECUTION",
    "INVALID-WRITE",
    "INVALID-RECIPROCITY",
    "INVALID-VALIDATOR",
)


class StageError(V4Error):
    """A frozen terminal validity failure with its first-priority token."""

    def __init__(self, token: str, message: str):
        require(token in INVALID_PRIORITY, f"unknown invalid token: {token}")
        self.token = token
        super().__init__(message)


def stage_require(condition: bool, token: str, message: str) -> None:
    if not condition:
        raise StageError(token, message)


def exact_keys(value: Mapping[str, Any], expected: Iterable[str], label: str, *, token: str) -> None:
    expected_set = set(expected)
    stage_require(
        set(value) == expected_set,
        token,
        f"{label} keys differ: expected {sorted(expected_set)}, got {sorted(value)}",
    )


def canonical_json_file(path: Path, label: str, *, token: str) -> dict[str, Any]:
    stage_require(path.exists() and not path.is_symlink(), token, f"{label} is unavailable")
    info = path.stat(follow_symlinks=False)
    stage_require(
        stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_mode & 0o222 == 0,
        token,
        f"{label} is not a sealed singly linked regular file",
    )
    raw = path.read_bytes()
    try:
        value = parse_json_bytes(raw, label)
    except V4Error as exc:
        raise StageError(token, str(exc)) from exc
    stage_require(isinstance(value, dict), token, f"{label} is not an object")
    stage_require(jcs_bytes(value) + b"\n" == raw, token, f"{label} is not canonical JCS plus newline")
    return value


def _without(value: Mapping[str, Any], key: str) -> dict[str, Any]:
    answer = dict(value)
    answer.pop(key, None)
    return answer


@dataclass(frozen=True)
class ChunkCorpus:
    chunks: tuple[dict[str, Any], ...]
    by_reference: dict[tuple[str, str], dict[str, Any]]
    unit_arms: dict[tuple[int, str], dict[str, Any]]
    seed_chunks: tuple[dict[str, Any], ...]
    raw_index: dict[str, Any]


def load_chunk_corpus(root: Path, freeze: Mapping[str, Any]) -> ChunkCorpus:
    """Validate the append-only index chain and every raw chunk envelope."""

    token = "INVALID-EXECUTION"
    index_path = root / "chunk-index.jsonl"
    try:
        index_rows = read_jsonl(index_path, "chunk index")
    except V4Error as exc:
        raise StageError(token, str(exc)) from exc
    stage_require(bool(index_rows), token, "chunk index is empty")
    previous = INDEX_GENESIS_SHA256
    chunks: list[dict[str, Any]] = []
    by_reference: dict[tuple[str, str], dict[str, Any]] = {}
    for sequence, record in enumerate(index_rows):
        exact_keys(
            record,
            {
                "schema",
                "sequence",
                "chunk_path",
                "chunk_sha256",
                "chunk_bytes",
                "previous_index_sha256",
                "index_sha256",
            },
            f"chunk index record {sequence}",
            token=token,
        )
        stage_require(record["schema"] == CHUNK_INDEX_SCHEMA, token, "wrong chunk-index schema")
        stage_require(record["sequence"] == sequence, token, "chunk-index sequence gap")
        stage_require(record["previous_index_sha256"] == previous, token, "chunk-index chain break")
        stage_require(jcs_sha256(_without(record, "index_sha256")) == record["index_sha256"], token, "chunk-index digest mismatch")
        expected_name = f"{sequence:06d}-{record['chunk_sha256']}.json"
        stage_require(record["chunk_path"] == f"chunks/{expected_name}", token, "chunk path is not content-addressed")
        chunk_path = strict_relative_path(root, record["chunk_path"], "chunk_path")
        chunk = canonical_json_file(chunk_path, f"chunk {sequence}", token=token)
        stage_require(len(chunk_path.read_bytes()) == record["chunk_bytes"], token, "chunk byte count mismatch")
        stage_require(chunk.get("schema") == CHUNK_SCHEMA, token, "wrong raw chunk schema")
        stage_require(chunk.get("sequence") == sequence, token, "raw chunk sequence mismatch")
        stage_require(chunk.get("previous_chunk_index_sha256") == record["previous_index_sha256"], token, "raw chunk previous-index mismatch")
        stage_require(chunk.get("chunk_sha256") == record["chunk_sha256"], token, "raw chunk/index digest mismatch")
        stage_require(jcs_sha256(_without(chunk, "chunk_sha256")) == record["chunk_sha256"], token, "raw chunk self-digest mismatch")
        reference = (record["chunk_path"], record["chunk_sha256"])
        stage_require(reference not in by_reference, token, "duplicate chunk reference")
        by_reference[reference] = chunk
        chunks.append(chunk)
        previous = record["index_sha256"]

    chunk_entries = list((root / "chunks").iterdir())
    for path in chunk_entries:
        info = path.stat(follow_symlinks=False)
        stage_require(
            not path.is_symlink()
            and stat.S_ISREG(info.st_mode)
            and info.st_nlink == 1
            and info.st_mode & 0o222 == 0,
            token,
            "chunk directory contains an unsealed, non-regular, linked, or symlinked entry",
        )
    actual_chunk_paths = {path.relative_to(root).as_posix() for path in chunk_entries}
    stage_require(
        actual_chunk_paths == {record["chunk_path"] for record in index_rows},
        token,
        "chunk directory differs from the hash-chain index",
    )

    raw_index = canonical_json_file(root / "raw-index.json", "raw index", token=token)
    exact_keys(
        raw_index,
        {
            "schema",
            "authorization_sha256",
            "unit_arm_chunks",
            "seed_consumption_chunks",
            "bootstrap_rows",
            "chunk_count",
            "final_chunk_index_sha256",
            "sealed_chunk_index",
            "seed_rows_consumed",
            "seed_manifest_sha256",
            "credit",
        },
        "raw index",
        token=token,
    )
    stage_require(raw_index["schema"] == RAW_INDEX_SCHEMA, token, "wrong raw-index schema")
    stage_require(raw_index["credit"] is False, token, "raw index claims credit")
    stage_require(raw_index["chunk_count"] == len(chunks), token, "raw-index chunk count mismatch")
    stage_require(raw_index["final_chunk_index_sha256"] == previous, token, "raw-index terminal chain digest mismatch")
    stage_require(
        raw_index["sealed_chunk_index"]
        == {
            "path": "chunk-index.jsonl",
            "sha256": sha256_file(index_path),
            "bytes": index_path.stat().st_size,
        },
        token,
        "raw-index chunk-index seal mismatch",
    )
    stage_require(index_path.stat(follow_symlinks=False).st_mode & 0o222 == 0, token, "chunk index remains writable")
    stage_require(raw_index["seed_rows_consumed"] == 28824, token, "raw-index seed-row count mismatch")
    stage_require(raw_index["seed_manifest_sha256"] == freeze["seed_contract"]["manifest"]["sha256"], token, "raw-index manifest seal mismatch")

    def resolve_reference(reference: Mapping[str, Any], label: str) -> dict[str, Any]:
        exact_keys(reference, {"unit_id", "arm_id", "path", "sha256", "bytes", "index_sha256"} if "unit_id" in reference else {"path", "sha256", "bytes", "index_sha256"}, label, token=token)
        key = (reference["path"], reference["sha256"])
        stage_require(key in by_reference, token, f"{label} does not bind one indexed chunk")
        chunk = by_reference[key]
        stage_require(len(jcs_bytes(chunk) + b"\n") == reference["bytes"], token, f"{label} byte count mismatch")
        return chunk

    unit_arms: dict[tuple[int, str], dict[str, Any]] = {}
    for reference in raw_index["unit_arm_chunks"]:
        chunk = resolve_reference(reference, "unit-arm reference")
        key = (reference["unit_id"], reference["arm_id"])
        stage_require(chunk.get("kind") == "unit-arm", token, "unit-arm reference names another chunk kind")
        stage_require((chunk.get("unit_id"), chunk.get("arm_id")) == key, token, "unit-arm reference identity mismatch")
        stage_require(key not in unit_arms, token, "duplicate unit-arm chunk")
        unit_arms[key] = chunk
    expected_pairs = {(unit, arm) for unit in EXPECTED_UNIT_IDS for arm in SCORED_ARMS}
    stage_require(set(unit_arms) == expected_pairs, token, "unit-arm corpus is incomplete or contains extras")

    seed_chunks: list[dict[str, Any]] = []
    for reference in raw_index["seed_consumption_chunks"]:
        chunk = resolve_reference(reference, "seed-consumption reference")
        stage_require(chunk.get("kind") == "seed-consumption", token, "seed reference names another chunk kind")
        seed_chunks.append(chunk)
    referenced_paths = {ref["path"] for ref in raw_index["unit_arm_chunks"] + raw_index["seed_consumption_chunks"]}
    stage_require(referenced_paths == {row["chunk_path"] for row in index_rows}, token, "raw index does not reference every chunk exactly once")
    return ChunkCorpus(tuple(chunks), by_reference, unit_arms, tuple(seed_chunks), raw_index)


def iter_blob_descriptors(value: Any) -> Iterable[dict[str, Any]]:
    if isinstance(value, dict):
        if set(value) == {"path", "sha256", "bytes", "kind"}:
            yield value
        else:
            for child in value.values():
                yield from iter_blob_descriptors(child)
    elif isinstance(value, list):
        for child in value:
            yield from iter_blob_descriptors(child)


def verify_all_blobs(root: Path, corpus: ChunkCorpus) -> dict[str, dict[str, Any]]:
    token = "INVALID-EXECUTION"
    descriptors: dict[str, dict[str, Any]] = {}
    for chunk in corpus.chunks:
        for descriptor in iter_blob_descriptors(chunk):
            digest = descriptor["sha256"]
            if digest in descriptors:
                first = descriptors[digest]
                stage_require(
                    all(first[field] == descriptor[field] for field in ("path", "sha256", "bytes")),
                    token,
                    "one blob digest has inconsistent content identity",
                )
                # `kind` is use-site metadata, not part of content identity.
                # Zero states and unchanged writes intentionally reuse one blob
                # under several honest semantic roles.
                continue
            try:
                verify_blob(root, descriptor)
            except V4Error as exc:
                raise StageError(token, str(exc)) from exc
            descriptors[digest] = descriptor
    blob_entries = list((root / "blobs").iterdir())
    for path in blob_entries:
        info = path.stat(follow_symlinks=False)
        stage_require(
            not path.is_symlink()
            and stat.S_ISREG(info.st_mode)
            and info.st_nlink == 1
            and info.st_mode & 0o222 == 0
            and path.suffix == ".bin",
            token,
            "blob directory contains a non-content-addressed or linked entry",
        )
    actual = {path.stem for path in blob_entries}
    stage_require(actual == set(descriptors), token, "blob store contains unreferenced or missing objects")
    return descriptors


def _i64le_bytes(array: Any) -> bytes:
    import numpy as np

    value = np.asarray(array, dtype="<i8", order="C")
    header = bytearray(b"I64LEv1\0")
    header.extend(len(value.shape).to_bytes(8, "big"))
    for dimension in value.shape:
        header.extend(int(dimension).to_bytes(8, "big"))
    return bytes(header) + value.tobytes(order="C")


def replay_seed_row(row: Mapping[str, Any]) -> tuple[str, str, bytes]:
    """Replay one frozen row exactly.  Called only after execution authority."""

    import numpy as np

    generator = np.random.Generator(np.random.PCG64(row["u63"]))
    before = pcg64_state_sha256(generator.bit_generator.state)
    distribution = row["draw_distribution"]
    count = row["draw_count"]
    if distribution == "uniform_float64_[0,2pi)":
        array = generator.uniform(0.0, 2.0 * np.pi, size=count).astype(np.float64, copy=False)
        payload = f64le_bytes(array)
    elif distribution in {
        "standard_normal_float64",
        "standard_normal_float64_reused_identically_for_minus_and_plus",
    }:
        array = generator.standard_normal(size=count, dtype=np.float64)
        payload = f64le_bytes(array)
    elif distribution == "integer_[0,24)_row_major":
        array = generator.integers(0, 24, size=count, dtype=np.int64)
        payload = _i64le_bytes(array)
    else:
        raise StageError("INVALID-SEED", f"unsupported frozen seed distribution: {distribution}")
    after = pcg64_state_sha256(generator.bit_generator.state)
    return before, after, payload


def validate_seed_receipts(root: Path, corpus: ChunkCorpus, freeze: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    token = "INVALID-SEED"
    expected_rows: dict[str, dict[str, Any]] = {}
    manifest_raw = (ROOT / freeze["seed_contract"]["manifest"]["path"]).read_bytes()
    stage_require(sha256_bytes(manifest_raw) == freeze["seed_contract"]["manifest"]["sha256"], token, "seed manifest changed")
    for number, line in enumerate(manifest_raw.splitlines(keepends=True), 1):
        stage_require(line.endswith(b"\n"), token, f"manifest line {number} lacks newline")
        try:
            row = parse_json_bytes(line, f"manifest:{number}")
        except V4Error as exc:
            raise StageError(token, str(exc)) from exc
        stage_require(isinstance(row, dict), token, "manifest row is not an object")
        stage_require(row["row_id"] not in expected_rows, token, "manifest row ID repeats")
        expected_rows[row["row_id"]] = row
    stage_require(len(expected_rows) == 28824, token, "manifest row census is not 28,824")

    receipts: dict[str, dict[str, Any]] = {}
    for chunk in corpus.seed_chunks:
        exact_keys(
            chunk,
            {"schema", "sequence", "previous_chunk_index_sha256", "kind", "receipts", "chunk_sha256"},
            "seed-consumption chunk",
            token=token,
        )
        stage_require(isinstance(chunk["receipts"], list) and 1 <= len(chunk["receipts"]) <= 64, token, "seed receipt batch size invalid")
        for receipt in chunk["receipts"]:
            exact_keys(
                receipt,
                {
                    "row_id",
                    "row_sha256",
                    "u63_sha256",
                    "draw_distribution",
                    "draw_count",
                    "state_before_sha256",
                    "state_after_sha256",
                    "raw_array",
                },
                "seed receipt",
                token=token,
            )
            row_id = receipt["row_id"]
            stage_require(row_id in expected_rows, token, f"undeclared seed receipt: {row_id}")
            stage_require(row_id not in receipts, token, f"seed row reused: {row_id}")
            row = expected_rows[row_id]
            stage_require(receipt["row_sha256"] == seed_row_receipt_sha256(row), token, "seed-row digest mismatch")
            stage_require(receipt["u63_sha256"] == sha256_bytes(str(row["u63"]).encode("ascii")), token, "u63 receipt mismatch")
            stage_require(receipt["draw_distribution"] == row["draw_distribution"], token, "seed distribution receipt mismatch")
            stage_require(receipt["draw_count"] == row["draw_count"], token, "seed draw-count receipt mismatch")
            try:
                raw = verify_blob(root, receipt["raw_array"])
            except V4Error as exc:
                raise StageError(token, str(exc)) from exc
            before, after, expected_payload = replay_seed_row(row)
            stage_require(receipt["state_before_sha256"] == before, token, "PCG64 before-state mismatch")
            stage_require(receipt["state_after_sha256"] == after, token, "PCG64 after-state mismatch")
            stage_require(raw == expected_payload, token, "seed raw array differs from exact replay")
            receipts[row_id] = receipt
    stage_require(set(receipts) == set(expected_rows), token, "seed receipts do not cover the manifest exactly")

    bootstrap = corpus.raw_index["bootstrap_rows"]
    stage_require(len(bootstrap) == len(freeze["statistics"]["bootstrap_comparison_ids"]), token, "bootstrap-row census mismatch")
    for expected_id, binding in zip(freeze["statistics"]["bootstrap_comparison_ids"], bootstrap):
        exact_keys(
            binding,
            {"comparison_id", "row_id", "array", "state_before_sha256", "state_after_sha256"},
            "bootstrap binding",
            token=token,
        )
        expected_row_id = f"ALL/COMPARISON/{expected_id}/unit_bootstrap/0"
        stage_require((binding["comparison_id"], binding["row_id"]) == (expected_id, expected_row_id), token, "bootstrap binding order/identity mismatch")
        receipt = receipts[expected_row_id]
        stage_require(binding["array"] == receipt["raw_array"], token, "bootstrap array binding mismatch")
        stage_require(binding["state_before_sha256"] == receipt["state_before_sha256"], token, "bootstrap before-state binding mismatch")
        stage_require(binding["state_after_sha256"] == receipt["state_after_sha256"], token, "bootstrap after-state binding mismatch")
    return receipts


def load_f64_descriptor(root: Path, descriptor: Mapping[str, Any], shape: tuple[int, ...] | None = None) -> Any:
    import numpy as np

    raw = verify_blob(root, descriptor)
    observed_shape, payload = parse_f64le(raw)
    if shape is not None:
        require(observed_shape == shape, f"float artifact shape {observed_shape} differs from {shape}")
    return np.frombuffer(payload, dtype="<f8").reshape(observed_shape).copy()


def _expected_target(arm_id: str, source: int, pass_index: int, freeze: Mapping[str, Any]) -> int:
    if "REV" in arm_id:
        return REVERSE[source]
    if "TIME_SHUFFLE" in arm_id:
        source_index = LABELS.index(source)
        shift = freeze["frozen_interventions"]["time_shuffle"]["pass_shift_schedule"][pass_index]
        return LABELS[(source_index + shift) % len(LABELS)]
    return FORWARD[source]


def _seed_f64(
    root: Path,
    seed_receipts: Mapping[str, Mapping[str, Any]],
    row_id: str,
    shape: tuple[int, ...],
) -> Any:
    require(row_id in seed_receipts, f"seed receipt is absent: {row_id}")
    return load_f64_descriptor(root, seed_receipts[row_id]["raw_array"], shape)


def _require_exact_array(
    root: Path,
    descriptor: Mapping[str, Any],
    expected: Any,
    label: str,
) -> None:
    import numpy as np

    expected_array = np.asarray(expected, dtype=np.float64)
    observed = load_f64_descriptor(root, descriptor, expected_array.shape)
    require(np.array_equal(observed, expected_array), f"{label} differs from deterministic replay")


def _replay_training_step(
    root: Path,
    unit: int,
    arm_id: str,
    ordinal: int,
    event: Mapping[str, Any],
    stage: Mapping[str, Any],
    arm_contract: Mapping[str, Any],
    logical_codes: Any,
    expected_before: Any,
    freeze: Mapping[str, Any],
    seed_receipts: Mapping[str, Mapping[str, Any]],
    telemetry: Mapping[str, Any],
) -> Any:
    """Re-derive one accepted write from frozen seeds and equations."""

    import numpy as np

    expected_stage_fields = {
        "ordinal",
        "K_before_raw",
        "K_before_canonical",
        "delta_raw",
        "delta_canonical",
        "K_after_raw",
        "K_after_canonical",
        "teacher_before",
        "teacher_after",
        "canonical_stage_artifacts",
        "physical_stage_artifacts",
        "physical_swap",
        "telemetry",
    }
    require(set(stage) == expected_stage_fields, "training stage artifact keys drifted")
    pass_index, source_index = divmod(ordinal, 5)
    source = LABELS[source_index]
    commanded = _expected_target(arm_id, source, pass_index, freeze)
    teacher_row = f"{unit}/UNIT_SHARED/SHARED/teacher_training_initial/{ordinal}"
    teacher_noise = _seed_f64(root, seed_receipts, teacher_row, (10,))
    teacher = teacher_transition(source, commanded, teacher_noise, freeze)
    _require_exact_array(root, stage["teacher_before"], teacher["before"], "teacher pre-write state")
    _require_exact_array(root, stage["teacher_after"], teacher["after"], "teacher post-release state")
    if arm_contract["teach"] == "PASS_SHUFFLED":
        teacher_valid = (
            teacher["decoded"] == commanded
            and teacher["decoded"] != source
            and teacher["decoded"] != FORWARD[source]
        )
    else:
        teacher_valid = teacher["decoded"] == commanded and teacher["decoded"] != source
    require(teacher_valid, "deterministic teacher replay fails its frozen validation predicate")
    require(
        event["decoded_post_release_target"] == teacher["decoded"]
        and event["teacher_valid"] is teacher_valid
        and event["write_applied"] is teacher_valid,
        "write receipt differs from deterministic teacher replay",
    )

    scope = arm_contract["seed_scope"]
    owner = arm_contract["seed_owner"]
    initial_row = f"{unit}/{scope}/{owner}/training_initial/{ordinal}"
    initial = _seed_f64(root, seed_receipts, initial_row, (32,))
    student = freeze["operational_dynamics"]["student"]
    canonical_stage = stage["canonical_stage_artifacts"]
    require(isinstance(canonical_stage, dict), "canonical stage artifacts are not an object")
    require(np.array_equal(load_f64_descriptor(root, stage["K_before_canonical"], (32, 32)), expected_before), "K_before differs from replay state")

    if arm_contract["rule"] == "HEBB":
        expected_artifacts = {"training_initial", "terminal", "delta", "noise"}
        require(set(canonical_stage) == expected_artifacts, "Hebb stage artifact set drifted")
        noise_row = f"{unit}/{scope}/{owner}/hebb_langevin/{ordinal}"
        noise = _seed_f64(
            root,
            seed_receipts,
            noise_row,
            (student["hebb_relax_steps"] * 32,),
        )
        p_label, l_label = (
            (commanded, commanded)
            if arm_contract["train_ports"] == "LIVE_LIVE"
            else (source, commanded)
        )
        terminal, samples = student_langevin(
            initial,
            expected_before,
            noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=logical_codes[0, LABELS.index(p_label)],
            clamp_strength=student["previous_cue_strength"],
            secondary_clamp_indices=slice(16, 32),
            secondary_clamp_code=logical_codes[1, LABELS.index(l_label)],
            secondary_clamp_strength=student["live_hebb_clamp_strength"],
        )
        require(samples.size == 0, "Hebb replay unexpectedly sampled")
        proposal, delta = hebb_update(expected_before, terminal, freeze)
        _require_exact_array(root, canonical_stage["training_initial"], initial, "Hebb initial")
        _require_exact_array(root, canonical_stage["noise"], noise, "Hebb noise")
        _require_exact_array(root, canonical_stage["terminal"], terminal, "Hebb terminal")
        _require_exact_array(root, canonical_stage["delta"], delta, "Hebb delta")
    else:
        expected_artifacts = {
            "loss_target",
            "free_start",
            "free_terminal",
            "minus_start",
            "plus_start",
            "minus_terminal",
            "plus_terminal",
            "free_samples",
            "minus_samples",
            "plus_samples",
            "free_loss_samples",
            "minus_loss_samples",
            "plus_loss_samples",
            "free_observables",
            "minus_observables",
            "plus_observables",
            "measured_contrast",
            "implemented_direction",
            "nominal_ep_write",
            "physical_after",
            "free_noise",
            "signed_noise",
        }
        require(set(canonical_stage) == expected_artifacts, "EP stage artifact set drifted")
        free_row = f"{unit}/{scope}/{owner}/ep_free_langevin/{ordinal}"
        signed_row = f"{unit}/{scope}/{owner}/ep_signed_langevin/{ordinal}"
        phase_draws = student["ep_total_steps_per_phase"] * 32
        free_noise = _seed_f64(root, seed_receipts, free_row, (phase_draws,))
        signed_noise = _seed_f64(root, seed_receipts, signed_row, (phase_draws,))
        p_label = commanded if arm_contract["train_ports"] == "LIVE_LIVE" else source
        target_code = logical_codes[1, LABELS.index(commanded)]
        free_terminal, free_samples = student_langevin(
            initial,
            expected_before,
            free_noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=logical_codes[0, LABELS.index(p_label)],
            clamp_strength=student["previous_cue_strength"],
            burn_in=student["ep_burn_in_steps_per_phase"],
            sample_count=student["ep_samples_per_phase"],
            sample_stride=student["ep_sample_stride_steps"],
        )
        ep = freeze["learning"]["centered_ep"]
        minus_terminal, minus_samples = student_langevin(
            free_terminal.copy(),
            expected_before,
            signed_noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=logical_codes[0, LABELS.index(p_label)],
            clamp_strength=student["previous_cue_strength"],
            loss_code=target_code,
            signed_nudge=ep["nudge"],
            burn_in=student["ep_burn_in_steps_per_phase"],
            sample_count=student["ep_samples_per_phase"],
            sample_stride=student["ep_sample_stride_steps"],
        )
        plus_terminal, plus_samples = student_langevin(
            free_terminal.copy(),
            expected_before,
            signed_noise,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=slice(0, 16),
            clamp_code=logical_codes[0, LABELS.index(p_label)],
            clamp_strength=student["previous_cue_strength"],
            loss_code=target_code,
            signed_nudge=-ep["nudge"],
            burn_in=student["ep_burn_in_steps_per_phase"],
            sample_count=student["ep_samples_per_phase"],
            sample_stride=student["ep_sample_stride_steps"],
        )
        free_observables = unordered_observables(free_samples)
        minus_observables = unordered_observables(minus_samples)
        plus_observables = unordered_observables(plus_samples)
        proposal, delta, contrast = ep_update(
            expected_before,
            minus_observables,
            plus_observables,
            freeze,
        )
        expected_arrays = {
            "loss_target": target_code,
            "free_start": initial,
            "free_terminal": free_terminal,
            "minus_start": free_terminal,
            "plus_start": free_terminal,
            "minus_terminal": minus_terminal,
            "plus_terminal": plus_terminal,
            "free_samples": free_samples,
            "minus_samples": minus_samples,
            "plus_samples": plus_samples,
            "free_loss_samples": live_loss(free_samples, target_code),
            "minus_loss_samples": live_loss(minus_samples, target_code),
            "plus_loss_samples": live_loss(plus_samples, target_code),
            "free_observables": free_observables,
            "minus_observables": minus_observables,
            "plus_observables": plus_observables,
            "measured_contrast": contrast,
            "implemented_direction": delta,
            "nominal_ep_write": delta,
            "physical_after": proposal,
            "free_noise": free_noise,
            "signed_noise": signed_noise,
        }
        for name, expected in expected_arrays.items():
            _require_exact_array(root, canonical_stage[name], expected, f"EP {name}")
        common_input = jcs_sha256(
            {
                "free_terminal": canonical_stage["free_terminal"]["sha256"],
                "signed_noise": canonical_stage["signed_noise"]["sha256"],
                "clamp_code": sha256_bytes(f64le_bytes(logical_codes[0, LABELS.index(p_label)])),
                "K_before": stage["K_before_canonical"]["sha256"],
                "nudge_force_definition": sha256_bytes(NUDGE_FORCE_DEFINITION.encode("utf-8")),
            }
        )
        require(
            telemetry.get("minus_nonnudge_inputs_sha256") == common_input
            and telemetry.get("plus_nonnudge_inputs_sha256") == common_input,
            "EP paired non-nudge input receipt differs from replay",
        )

    _require_exact_array(root, stage["delta_canonical"], delta, "write delta")
    _require_exact_array(root, stage["K_after_canonical"], proposal, "write after-state")
    require(exact_reciprocity(proposal), "replayed proposal is not exactly reciprocal")
    return proposal


def _replay_query(
    root: Path,
    unit: int,
    arm_id: str,
    counter: int,
    query: Mapping[str, Any],
    arm_contract: Mapping[str, Any],
    physical_coupling: Any,
    evaluation_codes: Any,
    initial_canonical: Any,
    initial_raw: Any,
    noise_canonical: Any,
    noise_raw: Any,
    terminal_raw: Any,
    freeze: Mapping[str, Any],
    seed_receipts: Mapping[str, Mapping[str, Any]],
    *,
    covariance_derived: bool,
) -> dict[str, Any]:
    """Re-derive a direct query, or bind a covariance-derived query to its seeds."""

    import numpy as np

    source_index, _replica = divmod(counter, 10)
    source = LABELS[source_index]
    presented = CUE_PERM[source] if arm_contract["read_ports"] == "CUE_PERM_ONLY" else source
    row_ids = [
        f"{unit}/UNIT_SHARED/SHARED/query_student_initial/{counter}",
        f"{unit}/UNIT_SHARED/SHARED/query_student_langevin/{counter}",
        f"{unit}/UNIT_SHARED/SHARED/teacher_query_initial/{counter}",
    ]
    initial_seed = _seed_f64(root, seed_receipts, row_ids[0], (32,))
    student = freeze["operational_dynamics"]["student"]
    noise_seed = _seed_f64(
        root,
        seed_receipts,
        row_ids[1],
        (student["query_steps"] * 32,),
    )
    teacher_seed = _seed_f64(root, seed_receipts, row_ids[2], (10,))
    artifacts = query["artifacts"]
    require(np.array_equal(initial_canonical, initial_seed), "query initial differs from frozen seed replay")
    require(np.array_equal(noise_canonical, noise_seed), "query noise differs from frozen seed replay")

    if arm_contract["read_ports"] == "SWAPPED":
        clamp_slice, read_slice = slice(16, 32), slice(0, 16)
        clamp_code = evaluation_codes[1, LABELS.index(presented)]
        read_codes = evaluation_codes[0]
    else:
        clamp_slice, read_slice = slice(0, 16), slice(16, 32)
        clamp_code = evaluation_codes[0, LABELS.index(presented)]
        read_codes = evaluation_codes[1]
    if not covariance_derived:
        terminal, samples = student_langevin(
            initial_raw,
            physical_coupling,
            noise_raw,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=clamp_slice,
            clamp_code=clamp_code,
            clamp_strength=student["previous_cue_strength"],
        )
        require(samples.size == 0, "query replay unexpectedly sampled")
        require(np.array_equal(terminal_raw, terminal), "query terminal differs from deterministic replay")

    decoded, tie, scores = decode_slot(terminal_raw[read_slice], read_codes)
    require(
        query["decoded_label"] == decoded
        and query["tie"] is tie
        and query["scores"] == scores,
        "query scores or decode differ from retained terminal state",
    )
    teacher = teacher_transition(
        source,
        None if decoded == 99 else decoded,
        teacher_seed,
        freeze,
    )
    _require_exact_array(root, artifacts["teacher_before"], teacher["before"], "query teacher before-state")
    _require_exact_array(root, artifacts["teacher_after"], teacher["after"], "query teacher after-state")
    require(query["teacher_decoded"] == teacher["decoded"], "query teacher decode differs from replay")
    delivered = decoded != 99 and teacher["decoded"] == decoded
    return {
        "decoded": decoded,
        "tie": tie,
        "scores": scores,
        "teacher_decoded": teacher["decoded"],
        "delivered": delivered,
        "forward_correct": bool(delivered and teacher["decoded"] == FORWARD[source]),
        "reverse_correct": bool(delivered and teacher["decoded"] == REVERSE[source]),
    }


def ledger_defect_code(
    root: Path,
    unit: int,
    arm_id: str,
    chunk: Mapping[str, Any],
    freeze: Mapping[str, Any],
    seed_receipts: Mapping[str, Mapping[str, Any]],
    *,
    sentinel_mode: bool = False,
) -> str | None:
    """Return the first write-law defect without scoring any query."""

    import numpy as np

    ledger = chunk.get("training_ledger")
    artifacts = chunk.get("training_raw_artifacts")
    if arm_id not in TRAINED_ARMS:
        if ledger != [] or artifacts != []:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        return None
    if not isinstance(ledger, list) or len(ledger) != 40:
        return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
    if not isinstance(artifacts, list) or len(artifacts) != 40:
        return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
    required_fields = set(freeze["write_ledger"]["required_per_event"])
    arm_contract = {arm["id"]: arm for arm in freeze["arms"]}[arm_id]
    try:
        offset_rows = [
            f"{unit}/UNIT_SHARED/SHARED/code_offset/{counter}"
            for counter in range(10)
        ]
        offsets = [
            float(_seed_f64(root, seed_receipts, row_id, (1,))[0])
            for row_id in offset_rows
        ]
        logical_codes = codebook_from_offsets(offsets)
    except (KeyError, V4Error):
        return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
    previous = LEDGER_GENESIS_SHA256
    previous_after: str | None = None
    replay_coupling = np.zeros((32, 32), dtype=np.float64)
    for ordinal, (event, stage) in enumerate(zip(ledger, artifacts)):
        pass_index, source_index = divmod(ordinal, 5)
        source = LABELS[source_index]
        if set(event) != required_fields:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        expected_identity = (
            event.get("write_id") == f"{unit}/{arm_id}/TRAIN_AFTER_TEACHER_VALIDATION/{pass_index}/{source}"
            and event.get("unit_id") == unit
            and event.get("arm_id") == arm_id
            and event.get("stage") == "TRAIN_AFTER_TEACHER_VALIDATION"
            and event.get("pass") == pass_index
            and event.get("source_label") == source
            and event.get("scientific_forward_target") == FORWARD[source]
            and event.get("commanded_teacher_target") == _expected_target(arm_id, source, pass_index, freeze)
        )
        if not expected_identity:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if event.get("previous_event_sha256") != previous:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if jcs_sha256(_without(event, "event_sha256")) != event.get("event_sha256"):
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if not event.get("teacher_valid") or not event.get("write_applied"):
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if event.get("reciprocity_exact") is not True:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if event.get("decoded_post_release_target") != event.get("commanded_teacher_target"):
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        scope = arm_contract["seed_scope"]
        owner = arm_contract["seed_owner"]
        expected_rng_rows = [
            f"{unit}/UNIT_SHARED/SHARED/teacher_training_initial/{ordinal}",
            f"{unit}/{scope}/{owner}/training_initial/{ordinal}",
        ]
        if arm_contract["rule"] == "HEBB":
            expected_rng_rows.append(f"{unit}/{scope}/{owner}/hebb_langevin/{ordinal}")
        else:
            expected_rng_rows.extend(
                [
                    f"{unit}/{scope}/{owner}/ep_free_langevin/{ordinal}",
                    f"{unit}/{scope}/{owner}/ep_signed_langevin/{ordinal}",
                ]
            )
        if event.get("rng_manifest_row_ids") != expected_rng_rows:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if any(row_id not in seed_receipts for row_id in expected_rng_rows):
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        expected_before = {row_id: seed_receipts[row_id]["state_before_sha256"] for row_id in expected_rng_rows}
        expected_after = {row_id: seed_receipts[row_id]["state_after_sha256"] for row_id in expected_rng_rows}
        if event.get("rng_state_before_sha256_by_role") != expected_before or event.get("rng_state_after_sha256_by_role") != expected_after:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        predicate_key = "PASS_SHUFFLED" if "TIME_SHUFFLE" in arm_id else "REV" if "REV" in arm_id else "FWD"
        if event.get("teacher_validation_predicate_sha256") != sha256_bytes(TEACHER_PREDICATES[predicate_key].encode("utf-8")):
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if event.get("seed_manifest_sha256") != freeze["seed_contract"]["manifest"]["sha256"]:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if event.get("thermal_beta_or_null") != freeze["operational_dynamics"]["student"]["thermal_inverse_temperature_beta"]:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if arm_contract["rule"] == "HEBB":
            expected_parameters = (
                event.get("nudge_or_null") is None
                and event.get("step_size") == freeze["learning"]["hebb"]["step_size"]
                and event.get("loss_id_or_null") is None
                and event.get("loss_definition_sha256_or_null") is None
            )
        else:
            expected_parameters = (
                event.get("nudge_or_null") == freeze["learning"]["centered_ep"]["nudge"]
                and event.get("step_size") == freeze["learning"]["centered_ep"]["step_size"]
                and event.get("loss_id_or_null") == freeze["learning"]["centered_ep"]["loss_id"]
                and event.get("loss_definition_sha256_or_null") == sha256_bytes(LOSS_DEFINITION.encode("utf-8"))
            )
        if not expected_parameters:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if stage.get("ordinal") != ordinal:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        descriptor_pairs = {
            "K_before_raw_sha256": "K_before_raw",
            "K_before_canonical_sha256": "K_before_canonical",
            "delta_raw_sha256": "delta_raw",
            "delta_canonical_sha256": "delta_canonical",
            "K_after_raw_sha256": "K_after_raw",
            "K_after_canonical_sha256": "K_after_canonical",
        }
        try:
            for field, descriptor_name in descriptor_pairs.items():
                if event.get(field) != stage[descriptor_name]["sha256"]:
                    return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
            before = load_f64_descriptor(root, stage["K_before_canonical"], (32, 32))
            delta = load_f64_descriptor(root, stage["delta_canonical"], (32, 32))
            after = load_f64_descriptor(root, stage["K_after_canonical"], (32, 32))
            telemetry_raw = verify_blob(root, stage["telemetry"])
            telemetry = parse_json_bytes(telemetry_raw, "training telemetry")
            if not isinstance(telemetry, dict) or telemetry_raw != jcs_bytes(telemetry) + b"\n":
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        except (KeyError, V4Error):
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        canonical_stage = stage.get("canonical_stage_artifacts", {})
        if arm_contract["rule"] == "HEBB":
            expected_telemetry = {
                "schema": "two-slot-delay-covariance-v4-hebb-telemetry-v1",
                "training_initial_sha256": canonical_stage.get("training_initial", {}).get("sha256"),
                "terminal_state_sha256": canonical_stage.get("terminal", {}).get("sha256"),
                "delta_sha256": canonical_stage.get("delta", {}).get("sha256"),
                "noise_sha256": canonical_stage.get("noise", {}).get("sha256"),
            }
            if telemetry != expected_telemetry or event.get("telemetry_record_sha256") != stage["telemetry"]["sha256"]:
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        else:
            expected_fields = set(freeze["learning"]["eight_debt_telemetry"]["required_ep_event_fields"])
            if set(telemetry) != expected_fields:
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
            if jcs_sha256(_without(telemetry, "telemetry_record_sha256")) != telemetry.get("telemetry_record_sha256"):
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
            if event.get("telemetry_record_sha256") != telemetry.get("telemetry_record_sha256"):
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
            artifact_fields = {
                "loss_target_sha256": "loss_target",
                "free_loss_samples_sha256": "free_loss_samples",
                "minus_loss_samples_sha256": "minus_loss_samples",
                "plus_loss_samples_sha256": "plus_loss_samples",
                "free_start_state_sha256": "free_start",
                "minus_start_state_sha256": "minus_start",
                "plus_start_state_sha256": "plus_start",
                "free_terminal_state_sha256": "free_terminal",
                "minus_terminal_state_sha256": "minus_terminal",
                "plus_terminal_state_sha256": "plus_terminal",
                "free_sample_array_sha256": "free_samples",
                "minus_sample_array_sha256": "minus_samples",
                "plus_sample_array_sha256": "plus_samples",
                "free_observable_samples_sha256": "free_observables",
                "minus_observable_samples_sha256": "minus_observables",
                "plus_observable_samples_sha256": "plus_observables",
                "measured_contrast_sha256": "measured_contrast",
                "implemented_direction_sha256": "implemented_direction",
                "nominal_ep_write_sha256": "nominal_ep_write",
                "physical_after_sha256": "physical_after",
            }
            if any(telemetry.get(field) != canonical_stage.get(name, {}).get("sha256") for field, name in artifact_fields.items()):
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
            ep = freeze["learning"]["centered_ep"]
            student = freeze["operational_dynamics"]["student"]
            fixed_telemetry = {
                "thermal_beta": ep["thermal_inverse_temperature_beta"],
                "nudge": ep["nudge"],
                "step_size": ep["step_size"],
                "weight_decay": ep["weight_decay"],
                "loss_id": ep["loss_id"],
                "loss_definition_sha256": sha256_bytes(LOSS_DEFINITION.encode("utf-8")),
                "nudge_force_definition_sha256": sha256_bytes(NUDGE_FORCE_DEFINITION.encode("utf-8")),
                "sample_count": student["ep_samples_per_phase"],
                "sample_stride": student["ep_sample_stride_steps"],
                "local_observable_definition_sha256": sha256_bytes(OBSERVABLE_DEFINITION.encode("utf-8")),
                "measured_contrast_status": "MEASURED",
                "implemented_direction_status": "MEASURED",
            }
            if any(telemetry.get(field) != expected for field, expected in fixed_telemetry.items()):
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
            expected_debt = {
                "DEVICE_WRITE": "UNAVAILABLE",
                "PROJECTION": "UNAVAILABLE",
                "ALIGNMENT": "UNAVAILABLE",
                "NUDGE": "UNAVAILABLE",
                "SETTLE": "UNAVAILABLE",
                "SAMPLING": "UNAVAILABLE",
                "CALIBRATION": "UNAVAILABLE",
                "OBSERVATION": "UNAVAILABLE",
            }
            if telemetry.get("debt_status_record_sha256") != jcs_sha256(expected_debt):
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
            if telemetry.get("minus_nonnudge_inputs_sha256") != telemetry.get("plus_nonnudge_inputs_sha256"):
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
            unavailable_fields = {
                "exact_gradient_value_or_null": None,
                "exact_gradient_status": "UNAVAILABLE",
                "exact_gradient_source_sha256_or_null": None,
                "ideal_gain_value_or_null": None,
                "ideal_gain_status": "UNAVAILABLE",
                "ideal_gain_chart_sha256_or_null": None,
                "ideal_innovation_sha256_or_null": None,
                "ideal_innovation_status": "UNAVAILABLE",
                "device_write_residual_sha256_or_null": None,
                "device_write_residual_norm_or_null": None,
                "device_write_residual_status": "UNAVAILABLE",
                "projection_residual_sha256_or_null": None,
                "projection_residual_norm_or_null": None,
                "projection_residual_status": "UNAVAILABLE",
                "alignment_residual_or_null": None,
                "alignment_residual_status": "UNAVAILABLE",
                "nudge_error_or_null": None,
                "nudge_error_status": "UNAVAILABLE",
                "settle_error_or_null": None,
                "settle_error_status": "UNAVAILABLE",
                "sampling_error_or_null": None,
                "sampling_error_status": "UNAVAILABLE",
                "calibration_error_or_null": None,
                "calibration_error_status": "UNAVAILABLE",
                "observation_error_or_null": None,
                "observation_error_status": "UNAVAILABLE",
            }
            if any(telemetry.get(field) != expected for field, expected in unavailable_fields.items()):
                return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        try:
            replay_coupling = _replay_training_step(
                root,
                unit,
                arm_id,
                ordinal,
                event,
                stage,
                arm_contract,
                logical_codes,
                replay_coupling,
                freeze,
                seed_receipts,
                telemetry,
            )
        except (KeyError, TypeError, ValueError, V4Error):
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if previous_after is not None and event["K_before_canonical_sha256"] != previous_after:
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        if ordinal == 0 and not np.array_equal(before, np.zeros((32, 32), dtype=np.float64)):
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        tolerance = 1e-12
        if not np.allclose(before + delta, after, rtol=0.0, atol=tolerance):
            return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
        previous_after = event["K_after_canonical_sha256"]
        previous = event["event_sha256"]
    artifact = chunk.get("artifact", {})
    if artifact.get("canonical_matrix", {}).get("sha256") != previous_after:
        return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
    try:
        final = load_f64_descriptor(root, artifact["canonical_matrix"], (32, 32))
    except (KeyError, V4Error):
        return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
    if not np.array_equal(final, replay_coupling):
        return "INVALID-WRITE-SENTINEL" if sentinel_mode else "INVALID-WRITE"
    return None


def reciprocity_defect_code(root: Path, unit: int, arm_id: str, chunk: Mapping[str, Any]) -> str | None:
    """Validate every retained matrix and raw/logical slot permutation."""

    import numpy as np

    try:
        artifact = chunk["artifact"]
        canonical = load_f64_descriptor(root, artifact["canonical_matrix"], (32, 32))
        physical = load_f64_descriptor(root, artifact["physical_matrix"], (32, 32))
    except (KeyError, V4Error):
        return "INVALID-RECIPROCITY"
    if not exact_reciprocity(canonical) or not exact_reciprocity(physical):
        return "INVALID-RECIPROCITY"
    expected_physical = slot_swap_matrix(canonical) if artifact.get("physical_swap") else canonical
    if not np.array_equal(physical, expected_physical):
        return "INVALID-RECIPROCITY"
    for stage in chunk.get("training_raw_artifacts", []):
        try:
            for prefix in ("K_before", "delta", "K_after"):
                logical = load_f64_descriptor(root, stage[f"{prefix}_canonical"], (32, 32))
                raw = load_f64_descriptor(root, stage[f"{prefix}_raw"], (32, 32))
                expected = slot_swap_matrix(logical) if artifact.get("physical_swap") else logical
                if not np.array_equal(raw, expected):
                    return "INVALID-RECIPROCITY"
                if not exact_reciprocity(logical) or not exact_reciprocity(raw):
                    return "INVALID-RECIPROCITY"
            canonical_stage = stage["canonical_stage_artifacts"]
            physical_stage = stage["physical_stage_artifacts"]
            if set(canonical_stage) != set(physical_stage):
                return "INVALID-RECIPROCITY"
            if stage.get("physical_swap") is not bool(artifact.get("physical_swap")):
                return "INVALID-RECIPROCITY"
            matrix_names = {
                "delta",
                "measured_contrast",
                "implemented_direction",
                "nominal_ep_write",
                "physical_after",
            }
            vector_names = {
                "training_initial",
                "terminal",
                "free_start",
                "free_terminal",
                "minus_start",
                "plus_start",
                "minus_terminal",
                "plus_terminal",
            }
            sample_names = {"free_samples", "minus_samples", "plus_samples"}
            flattened_names = {"noise", "free_noise", "signed_noise"}
            observable_names = {"free_observables", "minus_observables", "plus_observables"}
            for name in canonical_stage:
                logical_value = load_f64_descriptor(root, canonical_stage[name])
                physical_value = load_f64_descriptor(root, physical_stage[name])
                if artifact.get("physical_swap"):
                    if name in matrix_names:
                        expected_value = slot_swap_matrix(logical_value)
                    elif name in vector_names or name in sample_names:
                        expected_value = logical_value[..., list(SWAP)]
                    elif name in flattened_names:
                        expected_value = logical_value.reshape((-1, 32))[:, list(SWAP)].reshape(logical_value.shape)
                    elif name in observable_names:
                        expected_value = slot_swap_unordered_observables(logical_value)
                    else:
                        expected_value = logical_value
                else:
                    expected_value = logical_value
                if not np.array_equal(physical_value, expected_value):
                    return "INVALID-RECIPROCITY"
        except (KeyError, V4Error):
            return "INVALID-RECIPROCITY"
    if arm_id == "V4_NO_WRITE" and not np.array_equal(canonical, np.zeros((32, 32), dtype=np.float64)):
        return "INVALID-RECIPROCITY"
    return None


def validate_unit_arms(
    root: Path,
    corpus: ChunkCorpus,
    freeze: Mapping[str, Any],
    seed_receipts: Mapping[str, Mapping[str, Any]],
) -> dict[int, dict[str, Any]]:
    """Validate execution/write/reciprocity in frozen priority order."""

    metrics: dict[int, dict[str, Any]] = {}
    expected_arm_contracts = {arm["id"]: arm for arm in freeze["arms"]}
    for unit in EXPECTED_UNIT_IDS:
        metrics[unit] = {}
        for arm_id in SCORED_ARMS:
            chunk = corpus.unit_arms[(unit, arm_id)]
            exact_keys(
                chunk,
                {
                    "schema",
                    "sequence",
                    "previous_chunk_index_sha256",
                    "kind",
                    "unit_id",
                    "arm_id",
                    "rule",
                    "role",
                    "execution_mode",
                    "codebook",
                    "artifact",
                    "training_ledger",
                    "training_raw_artifacts",
                    "queries",
                    "forward_fidelity",
                    "reverse_fidelity",
                    "adjoint_witness",
                    "canonical_complete_trace_sha256",
                    "canonical_complete_trace",
                    "claim_ceiling",
                    "chunk_sha256",
                },
                f"unit-arm chunk {unit}/{arm_id}",
                token="INVALID-EXECUTION",
            )
            contract = expected_arm_contracts[arm_id]
            stage_require(chunk["rule"] == contract["rule"] and chunk["role"] == contract["role"], "INVALID-EXECUTION", "unit-arm contract identity drift")
            stage_require(chunk["claim_ceiling"] == "finite_five_label_toy_only_no_credit", "INVALID-EXECUTION", "unit-arm claim ceiling widened")
            stage_require(jcs_sha256(chunk["canonical_complete_trace"]) == chunk["canonical_complete_trace_sha256"], "INVALID-EXECUTION", "canonical trace digest mismatch")
            codebook = chunk["codebook"]
            exact_keys(
                codebook,
                {"canonical", "training_raw", "evaluation_raw", "training_global_swap", "evaluation_global_swap"},
                "codebook binding",
                token="INVALID-EXECUTION",
            )
            try:
                logical_codes = load_f64_descriptor(root, codebook["canonical"], (2, 5, 16))
                training_codes = load_f64_descriptor(root, codebook["training_raw"], (2, 5, 16))
                evaluation_codes = load_f64_descriptor(root, codebook["evaluation_raw"], (2, 5, 16))
            except V4Error as exc:
                raise StageError("INVALID-EXECUTION", str(exc)) from exc
            import numpy as np

            offset_rows = [
                f"{unit}/UNIT_SHARED/SHARED/code_offset/{counter}"
                for counter in range(10)
            ]
            stage_require(all(row_id in seed_receipts for row_id in offset_rows), "INVALID-EXECUTION", "unit codebook offset row missing")
            offsets = [
                float(load_f64_descriptor(root, seed_receipts[row_id]["raw_array"], (1,))[0])
                for row_id in offset_rows
            ]
            stage_require(np.array_equal(logical_codes, codebook_from_offsets(offsets)), "INVALID-EXECUTION", "unit codebook is not derived from frozen offsets")

            expected_training_swap = contract["train_ports"] == "SWAPPED"
            expected_evaluation_swap = arm_id in {"V4_H_SIMULTANEOUS", "V4_E_SIMULTANEOUS"}
            expected_execution_mode = (
                "exact_slot_permutation_of_covariance_base"
                if expected_evaluation_swap
                else "direct"
            )
            stage_require(
                chunk["execution_mode"] == expected_execution_mode,
                "INVALID-EXECUTION",
                "unit-arm execution mode drift",
            )
            stage_require(codebook["training_global_swap"] is expected_training_swap, "INVALID-EXECUTION", "training codebook swap flag drift")
            stage_require(codebook["evaluation_global_swap"] is expected_evaluation_swap, "INVALID-EXECUTION", "evaluation codebook swap flag drift")
            stage_require(np.array_equal(training_codes, logical_codes[::-1] if expected_training_swap else logical_codes), "INVALID-EXECUTION", "training raw codebook is not Pi(logical)")
            stage_require(np.array_equal(evaluation_codes, logical_codes[::-1] if expected_evaluation_swap else logical_codes), "INVALID-EXECUTION", "evaluation raw codebook is not Pi(logical)")
            try:
                physical_coupling = load_f64_descriptor(
                    root,
                    chunk["artifact"]["physical_matrix"],
                    (32, 32),
                )
            except (KeyError, V4Error) as exc:
                raise StageError("INVALID-EXECUTION", str(exc)) from exc
            queries = chunk["queries"]
            stage_require(isinstance(queries, list) and len(queries) == 50, "INVALID-EXECUTION", "query census is not 50")
            forward = reverse = 0
            canonical_queries: list[dict[str, Any]] = []
            for counter, query in enumerate(queries):
                exact_keys(
                    query,
                    {
                        "counter",
                        "source_label",
                        "query_replica",
                        "presented_cue",
                        "scored_forward_target",
                        "scored_reverse_target",
                        "decoded_label",
                        "tie",
                        "scores",
                        "teacher_command",
                        "teacher_decoded",
                        "delivered",
                        "forward_correct",
                        "reverse_correct",
                        "rng_manifest_row_ids",
                        "student_initial_sha256",
                        "student_noise_sha256",
                        "teacher_initial_noise_sha256",
                        "artifacts",
                    },
                    "query record",
                    token="INVALID-EXECUTION",
                )
                source_index, replica = divmod(counter, 10)
                source = LABELS[source_index]
                stage_require((query["counter"], query["source_label"], query["query_replica"]) == (counter, source, replica), "INVALID-EXECUTION", "query coordinate drift")
                stage_require(query["scored_forward_target"] == FORWARD[source] and query["scored_reverse_target"] == REVERSE[source], "INVALID-EXECUTION", "query score-map drift")
                expected_presented = CUE_PERM[source] if arm_id in {"V4_H_CUE_PERM", "V4_E_CUE_PERM"} else source
                stage_require(query["presented_cue"] == expected_presented, "INVALID-EXECUTION", "query presented cue drift")
                stage_require(isinstance(query["scores"], list) and len(query["scores"]) == 5, "INVALID-EXECUTION", "query score vector malformed")
                stage_require(all(type(score) is float and math.isfinite(score) for score in query["scores"]), "INVALID-EXECUTION", "query score is non-finite")
                sorted_scores = sorted(query["scores"])
                expected_tie = sorted_scores[-1] - sorted_scores[-2] <= 1e-12
                expected_decoded = 99 if expected_tie else LABELS[max(range(5), key=lambda index: query["scores"][index])]
                stage_require(query["tie"] is expected_tie and query["decoded_label"] == expected_decoded, "INVALID-EXECUTION", "query decoder/tie rule drift")
                stage_require(query["teacher_command"] == (None if expected_decoded == 99 else expected_decoded), "INVALID-EXECUTION", "query teacher command drift")
                expected_delivered = query["decoded_label"] != 99 and query["teacher_decoded"] == query["decoded_label"]
                expected_forward = bool(expected_delivered and query["teacher_decoded"] == FORWARD[source])
                expected_reverse = bool(expected_delivered and query["teacher_decoded"] == REVERSE[source])
                stage_require(query["delivered"] is expected_delivered and query["forward_correct"] is expected_forward and query["reverse_correct"] is expected_reverse, "INVALID-EXECUTION", "query outcome flags disagree")
                artifacts = query["artifacts"]
                exact_keys(
                    artifacts,
                    {
                        "student_initial_canonical",
                        "student_initial_raw",
                        "student_noise_canonical",
                        "student_noise_raw",
                        "student_terminal_canonical",
                        "student_terminal_raw",
                        "teacher_before",
                        "teacher_after",
                        "physical_coordinate_map",
                    },
                    "query artifacts",
                    token="INVALID-EXECUTION",
                )
                try:
                    initial_canonical = load_f64_descriptor(root, artifacts["student_initial_canonical"], (32,))
                    initial_raw = load_f64_descriptor(root, artifacts["student_initial_raw"], (32,))
                    noise_canonical = load_f64_descriptor(root, artifacts["student_noise_canonical"], (25600,))
                    noise_raw = load_f64_descriptor(root, artifacts["student_noise_raw"], (25600,))
                    terminal_canonical = load_f64_descriptor(root, artifacts["student_terminal_canonical"], (32,))
                    terminal_raw = load_f64_descriptor(root, artifacts["student_terminal_raw"], (32,))
                except V4Error as exc:
                    raise StageError("INVALID-EXECUTION", str(exc)) from exc
                expected_rng_rows = [
                    f"{unit}/UNIT_SHARED/SHARED/query_student_initial/{counter}",
                    f"{unit}/UNIT_SHARED/SHARED/query_student_langevin/{counter}",
                    f"{unit}/UNIT_SHARED/SHARED/teacher_query_initial/{counter}",
                ]
                stage_require(query["rng_manifest_row_ids"] == expected_rng_rows, "INVALID-EXECUTION", "query RNG row binding drift")
                stage_require(all(row_id in seed_receipts for row_id in expected_rng_rows), "INVALID-EXECUTION", "query references absent seed row")
                stage_require(query["student_initial_sha256"] == seed_receipts[expected_rng_rows[0]]["raw_array"]["sha256"], "INVALID-EXECUTION", "query initial seed digest mismatch")
                stage_require(query["student_noise_sha256"] == seed_receipts[expected_rng_rows[1]]["raw_array"]["sha256"], "INVALID-EXECUTION", "query noise seed digest mismatch")
                stage_require(query["teacher_initial_noise_sha256"] == seed_receipts[expected_rng_rows[2]]["raw_array"]["sha256"], "INVALID-EXECUTION", "query teacher seed digest mismatch")
                stage_require(
                    artifacts["student_initial_canonical"] == seed_receipts[expected_rng_rows[0]]["raw_array"],
                    "INVALID-EXECUTION",
                    "query canonical initial descriptor differs from seed receipt",
                )
                stage_require(
                    artifacts["student_noise_canonical"] == seed_receipts[expected_rng_rows[1]]["raw_array"],
                    "INVALID-EXECUTION",
                    "query canonical noise descriptor differs from seed receipt",
                )
                if expected_evaluation_swap:
                    expected_noise = noise_canonical.reshape((-1, 32))[:, list(SWAP)].reshape(noise_canonical.shape)
                    stage_require(np.array_equal(initial_raw, initial_canonical[list(SWAP)]), "INVALID-EXECUTION", "simultaneous query initial is not Pi(base)")
                    stage_require(np.array_equal(noise_raw, expected_noise), "INVALID-EXECUTION", "simultaneous query noise is not Pi(base)")
                    stage_require(np.array_equal(terminal_raw, terminal_canonical[list(SWAP)]), "INVALID-EXECUTION", "simultaneous query terminal is not Pi(base)")
                    stage_require(artifacts["physical_coordinate_map"].startswith("Pi(P,L)"), "INVALID-EXECUTION", "simultaneous query coordinate receipt missing")
                else:
                    stage_require(np.array_equal(initial_raw, initial_canonical), "INVALID-EXECUTION", "direct query initial raw/canonical mismatch")
                    stage_require(np.array_equal(noise_raw, noise_canonical), "INVALID-EXECUTION", "direct query noise raw/canonical mismatch")
                    stage_require(np.array_equal(terminal_raw, terminal_canonical), "INVALID-EXECUTION", "direct query terminal raw/canonical mismatch")
                    stage_require(artifacts["physical_coordinate_map"] == "identity", "INVALID-EXECUTION", "direct query coordinate receipt drift")
                try:
                    replayed = _replay_query(
                        root,
                        unit,
                        arm_id,
                        counter,
                        query,
                        contract,
                        physical_coupling,
                        evaluation_codes,
                        initial_canonical,
                        initial_raw,
                        noise_canonical,
                        noise_raw,
                        terminal_raw,
                        freeze,
                        seed_receipts,
                        covariance_derived=expected_evaluation_swap,
                    )
                except (KeyError, TypeError, ValueError, V4Error) as exc:
                    raise StageError("INVALID-EXECUTION", f"query replay failed: {unit}/{arm_id}/{counter}: {exc}") from exc
                stage_require(
                    replayed["delivered"] is expected_delivered
                    and replayed["forward_correct"] is expected_forward
                    and replayed["reverse_correct"] is expected_reverse,
                    "INVALID-EXECUTION",
                    "query outcomes differ from deterministic trajectory/teacher replay",
                )
                canonical_queries.append(
                    {
                        "counter": query["counter"],
                        "source_label": query["source_label"],
                        "presented_cue": query["presented_cue"],
                        "decoded_label": query["decoded_label"],
                        "tie": query["tie"],
                        "teacher_decoded": query["teacher_decoded"],
                        "delivered": query["delivered"],
                        "rng_manifest_row_ids": query["rng_manifest_row_ids"],
                        "student_initial_canonical_sha256": artifacts["student_initial_canonical"]["sha256"],
                        "student_noise_canonical_sha256": artifacts["student_noise_canonical"]["sha256"],
                        "student_terminal_canonical_sha256": artifacts["student_terminal_canonical"]["sha256"],
                        "teacher_command": query["teacher_command"],
                    }
                )
                forward += int(expected_forward)
                reverse += int(expected_reverse)
            observed_forward = forward / 50.0
            observed_reverse = reverse / 50.0
            stage_require(chunk["forward_fidelity"] == observed_forward and chunk["reverse_fidelity"] == observed_reverse, "INVALID-EXECUTION", "unit fidelity mismatch")
            defect = ledger_defect_code(root, unit, arm_id, chunk, freeze, seed_receipts)
            stage_require(defect is None, "INVALID-WRITE", f"write ledger invalid for {unit}/{arm_id}")
            reciprocal = reciprocity_defect_code(root, unit, arm_id, chunk)
            stage_require(reciprocal is None, "INVALID-RECIPROCITY", f"reciprocity invalid for {unit}/{arm_id}")
            artifact = chunk["artifact"]
            expected_physical_swap = arm_id in {
                "V4_H_SIMULTANEOUS",
                "V4_E_SIMULTANEOUS",
                "V4_H_TRAIN_ONLY",
                "V4_E_TRAIN_ONLY",
            }
            stage_require(artifact.get("physical_swap") is expected_physical_swap, "INVALID-WRITE", "artifact physical-swap lineage drift")
            if contract["rule"] in {"HEBB", "CENTERED_EP"}:
                exact_keys(
                    artifact,
                    {"physical_matrix", "canonical_matrix", "physical_swap", "source_semantic_arm_id"},
                    "trained artifact",
                    token="INVALID-WRITE",
                )
                expected_source = {
                    "V4_H_SIMULTANEOUS": "V4_H_FWD",
                    "V4_E_SIMULTANEOUS": "V4_E_FWD",
                }.get(arm_id, arm_id)
                stage_require(artifact["source_semantic_arm_id"] == expected_source, "INVALID-WRITE", "trained artifact source lineage drift")
            elif contract["rule"] == "COPY":
                exact_keys(
                    artifact,
                    {"physical_matrix", "canonical_matrix", "physical_swap", "copied_from"},
                    "copied artifact",
                    token="INVALID-WRITE",
                )
                expected_source = contract["artifact"].removeprefix("COPY_")
                stage_require(artifact["copied_from"] == expected_source, "INVALID-WRITE", "copied artifact source ID drift")
                source_artifact = corpus.unit_arms[(unit, expected_source)]["artifact"]
                stage_require(artifact["physical_matrix"] == source_artifact["physical_matrix"], "INVALID-WRITE", "copy does not retain exact physical source artifact")
                stage_require(artifact["canonical_matrix"] == source_artifact["canonical_matrix"], "INVALID-WRITE", "copy does not retain exact canonical source artifact")
            else:
                exact_keys(
                    artifact,
                    {"physical_matrix", "canonical_matrix", "physical_swap", "zero_matrix"},
                    "zero-write artifact",
                    token="INVALID-WRITE",
                )
                stage_require(artifact["zero_matrix"] is True, "INVALID-WRITE", "zero-write artifact flag drift")
            if arm_id in {"V4_H_FWD", "V4_E_FWD"}:
                canonical_matrix = load_f64_descriptor(root, artifact["canonical_matrix"], (32, 32))
                stage_require(chunk["adjoint_witness"] == adjoint_witness(canonical_matrix, logical_codes), "INVALID-EXECUTION", "adjoint witness is not mechanically derived")
            else:
                stage_require(chunk["adjoint_witness"] is None, "INVALID-EXECUTION", "non-primary arm carries an adjoint witness")
            if arm_id in TRAINED_ARMS:
                canonical_training = {
                    "training_steps": [
                        {
                            "ordinal": ordinal,
                            "source": event["source_label"],
                            "scientific_target": event["scientific_forward_target"],
                            "commanded_target": event["commanded_teacher_target"],
                            "teacher_decoded": event["decoded_post_release_target"],
                            "teacher_valid": event["teacher_valid"],
                            "rng_manifest_row_ids": event["rng_manifest_row_ids"],
                            "telemetry_record_sha256": event["telemetry_record_sha256"],
                            "delta_canonical_sha256": event["delta_canonical_sha256"],
                            "K_after_canonical_sha256": event["K_after_canonical_sha256"],
                        }
                        for ordinal, event in enumerate(chunk["training_ledger"])
                    ],
                    "final_canonical_matrix_sha256": chunk["artifact"]["canonical_matrix"]["sha256"],
                }
            elif arm_id == "V4_NO_WRITE":
                canonical_training = {
                    "zero_matrix_sha256": chunk["artifact"]["canonical_matrix"]["sha256"]
                }
            else:
                canonical_training = {
                    "copied_from": chunk["artifact"]["copied_from"],
                    "source_canonical_sha256": chunk["artifact"]["canonical_matrix"]["sha256"],
                }
            expected_trace = {**canonical_training, "queries": canonical_queries}
            stage_require(chunk["canonical_complete_trace"] == expected_trace, "INVALID-EXECUTION", "canonical complete trace is not derived from raw records")
            metrics[unit][arm_id] = {
                "forward_fidelity": observed_forward,
                "reverse_fidelity": observed_reverse,
                "canonical_complete_trace_sha256": chunk["canonical_complete_trace_sha256"],
                "adjoint_witness": chunk["adjoint_witness"],
            }
    return metrics


def validate_covariance(corpus: ChunkCorpus) -> dict[str, bool]:
    receipts: dict[str, bool] = {}
    for prefix in ("H", "E"):
        comparison_id = f"COV_{prefix}_NORMAL_SIMULTANEOUS"
        normal_id = f"V4_{prefix}_FWD"
        simultaneous_id = f"V4_{prefix}_SIMULTANEOUS"
        passed = True
        for unit in EXPECTED_UNIT_IDS:
            normal = corpus.unit_arms[(unit, normal_id)]
            simultaneous = corpus.unit_arms[(unit, simultaneous_id)]
            passed = passed and (
                normal["canonical_complete_trace_sha256"]
                == simultaneous["canonical_complete_trace_sha256"]
                and jcs_bytes(normal["canonical_complete_trace"])
                == jcs_bytes(simultaneous["canonical_complete_trace"])
            )
        receipts[comparison_id] = passed
    return receipts


def run_validator_sentinels(
    root: Path,
    corpus: ChunkCorpus,
    freeze: Mapping[str, Any],
    seed_receipts: Mapping[str, Mapping[str, Any]],
) -> dict[str, str]:
    """Require both frozen disposable mutants to die before any scoring."""

    import numpy as np

    base = corpus.unit_arms[(EXPECTED_UNIT_IDS[0], "V4_H_FWD")]
    incomplete = copy.deepcopy(base)
    incomplete["training_ledger"] = incomplete["training_ledger"][:-1]
    code = ledger_defect_code(
        root,
        EXPECTED_UNIT_IDS[0],
        "V4_H_FWD",
        incomplete,
        freeze,
        seed_receipts,
        sentinel_mode=True,
    )
    stage_require(code == "INVALID-WRITE-SENTINEL", "INVALID-VALIDATOR", "incomplete-write sentinel survived")

    try:
        canonical = load_f64_descriptor(root, base["artifact"]["canonical_matrix"], (32, 32))
    except V4Error as exc:
        raise StageError("INVALID-VALIDATOR", str(exc)) from exc
    asymmetric = canonical.copy()
    asymmetric[0, 16] = np.nextafter(asymmetric[0, 16], np.inf)
    stage_require(not exact_reciprocity(asymmetric), "INVALID-VALIDATOR", "asymmetric-entry sentinel survived")
    return {
        "V4_INCOMPLETE_WRITE_SENTINEL": "INVALID-WRITE-SENTINEL",
        "V4_ASYMMETRIC_ENTRY_SENTINEL": "INVALID-RECIPROCITY",
    }


def endpoint_values(expression: str, metrics: Mapping[int, Mapping[str, Any]]) -> list[float]:
    if expression == "constant(0.2)":
        return [0.2] * 24
    prefixes = {
        "unit_forward_fidelity(": "forward_fidelity",
        "unit_reverse_fidelity(": "reverse_fidelity",
    }
    for prefix, field in prefixes.items():
        if expression.startswith(prefix) and expression.endswith(")"):
            arm_id = expression[len(prefix) : -1]
            return [float(metrics[unit][arm_id][field]) for unit in EXPECTED_UNIT_IDS]
    raise V4Error(f"unsupported frozen endpoint expression: {expression}")


def exact_sign_p(differences: Sequence[float]) -> tuple[int, int, float]:
    require(len(differences) == 24, "sign test requires exactly 24 units")
    successes = sum(value > 0.0 for value in differences)
    numerator = sum(math.comb(24, count) for count in range(successes, 25))
    return successes, numerator, numerator / BOOTSTRAP_DENOMINATOR


def load_bootstrap_indices(root: Path, descriptor: Mapping[str, Any]) -> Any:
    import numpy as np

    raw = verify_blob(root, descriptor)
    shape, payload = parse_i64le(raw)
    require(shape == (2_400_000,), "bootstrap array does not contain 100000x24 indices")
    indices = np.frombuffer(payload, dtype="<i8").reshape((100000, 24))
    require(bool(((0 <= indices) & (indices < 24)).all()), "bootstrap index is outside [0,24)")
    return indices


def directional_comparison(
    root: Path,
    comparison: Mapping[str, Any],
    metrics: Mapping[int, Mapping[str, Any]],
    bootstrap_binding: Mapping[str, Any],
) -> dict[str, Any]:
    import numpy as np

    left = np.asarray(endpoint_values(comparison["left_endpoint"], metrics), dtype=np.float64)
    right = np.asarray(endpoint_values(comparison["right_endpoint"], metrics), dtype=np.float64)
    differences = left - right
    successes, numerator, raw_p = exact_sign_p(differences.tolist())
    indices = load_bootstrap_indices(root, bootstrap_binding["array"])
    means = differences[indices].mean(axis=1)
    lower, upper = np.quantile(means, [0.025, 0.975], method="linear")
    return {
        "id": comparison["id"],
        "left_endpoint": comparison["left_endpoint"],
        "right_endpoint": comparison["right_endpoint"],
        "unit_differences": [float(value) for value in differences],
        "mean_difference": float(differences.mean()),
        "positive_units": successes,
        "nonpositive_units": 24 - successes,
        "raw_p_numerator": numerator,
        "raw_p_denominator": BOOTSTRAP_DENOMINATOR,
        "raw_p": raw_p,
        "bootstrap_lower_0_025": float(lower),
        "bootstrap_upper_0_975": float(upper),
        "bootstrap_pass": bool(lower > 0.0),
        "holm_rejected": False,
        "pass": False,
        "conditional_gate": comparison["conditional_gate"],
    }


def apply_holm(family: Mapping[str, Any], results: Mapping[str, dict[str, Any]]) -> bool:
    ordered = sorted((results[member] for member in family["members"]), key=lambda row: (row["raw_p"], row["id"].encode("utf-8")))
    still_rejecting = True
    count = len(ordered)
    for index, row in enumerate(ordered):
        divisor = count - index
        threshold = 0.05 / divisor
        rejected = still_rejecting and (
            row["raw_p_numerator"] * 20 * divisor
            <= row["raw_p_denominator"]
        )
        row["holm_rank"] = index + 1
        row["holm_threshold"] = threshold
        row["holm_rejected"] = rejected
        row["pass"] = bool(rejected and row["bootstrap_pass"])
        if not rejected:
            still_rejecting = False
    return all(results[member]["pass"] for member in family["members"])


def compute_statistics(
    root: Path,
    corpus: ChunkCorpus,
    freeze: Mapping[str, Any],
    metrics: Mapping[int, Mapping[str, Any]],
    covariance: Mapping[str, bool],
) -> tuple[dict[str, Any], dict[str, bool], bool]:
    comparisons = {item["id"]: item for item in freeze["statistics"]["comparison_contracts"]}
    bootstrap_by_id = {row["comparison_id"]: row for row in corpus.raw_index["bootstrap_rows"]}
    all_witnesses = all(
        bool(metrics[unit][arm_id]["adjoint_witness"] and metrics[unit][arm_id]["adjoint_witness"].get("passed"))
        for unit in EXPECTED_UNIT_IDS
        for arm_id in ("V4_H_FWD", "V4_E_FWD")
    )
    results: dict[str, dict[str, Any]] = {}
    for comparison_id in freeze["comparison_ids"]:
        comparison = comparisons[comparison_id]
        if comparison_id in covariance:
            results[comparison_id] = {
                "id": comparison_id,
                "exact_equal": covariance[comparison_id],
                "conditional_gate": None,
                "pass": covariance[comparison_id],
            }
        elif comparison["conditional_gate"] == "ALL_ADJOINT_WITNESSES" and not all_witnesses:
            results[comparison_id] = {
                "id": comparison_id,
                "conditional_gate": "ALL_ADJOINT_WITNESSES",
                "status": "NOT_EVALUATED_CONDITIONAL_GATE_FALSE",
                "pass": False,
            }
        else:
            results[comparison_id] = directional_comparison(
                root,
                comparison,
                metrics,
                bootstrap_by_id[comparison_id],
            )

    family_pass: dict[str, bool] = {}
    for family in freeze["statistics"]["family_contracts"]:
        family_id = family["id"]
        if family_id == "FAMILY_COVARIANCE_EXACT":
            family_pass[family_id] = all(results[member]["pass"] for member in family["members"])
        elif family["conditional_gate"] == "ALL_ADJOINT_WITNESSES" and not all_witnesses:
            family_pass[family_id] = False
        else:
            family_pass[family_id] = apply_holm(family, results)
    return results, family_pass, all_witnesses


def terminal_status(freeze: Mapping[str, Any], family_pass: Mapping[str, bool], all_witnesses: bool) -> tuple[str, dict[str, bool]]:
    base_families = freeze["statistics"]["terminal_dependencies"]["BASE_SUPPORT_FAMILIES"]
    adjoint_families = freeze["statistics"]["terminal_dependencies"]["ADJOINT_SUPPORT_FAMILIES"]
    base = all(family_pass[family] for family in base_families)
    adjoint = base and all_witnesses and all(family_pass[family] for family in adjoint_families)
    status = "SUPPORTED-ADJOINT-TOY" if adjoint else "SUPPORTED-TOY" if base else "NEGATIVE"
    return status, {
        "ENVIRONMENT_VALID": True,
        "SEED_MANIFEST_VALID": True,
        "EXECUTION_COMPLETE": True,
        "WRITE_LEDGER_VALID": True,
        "RECIPROCITY_VALID": True,
        "VALIDATOR_SENTINELS_REJECTED": True,
        "BASE_SUPPORT_FAMILIES": base,
        "ALL_ADJOINT_WITNESSES": all_witnesses,
        "ADJOINT_SUPPORT_FAMILIES": all(family_pass[family] for family in adjoint_families) if all_witnesses else False,
    }


def output_file_inventory(root: Path, *, exclude: set[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in sorted(root.rglob("*"), key=lambda item: item.relative_to(root).as_posix()):
        relative = path.relative_to(root).as_posix()
        if relative in exclude:
            continue
        require(not path.is_symlink(), f"output contains symlink: {relative}")
        info = path.stat(follow_symlinks=False)
        if stat.S_ISDIR(info.st_mode):
            require(relative in {"blobs", "chunks"}, f"output contains unexpected directory: {relative}")
            continue
        require(
            stat.S_ISREG(info.st_mode)
            and info.st_nlink == 1
            and info.st_mode & 0o222 == 0,
            f"output contains an unsealed, non-regular, or multiply linked entry: {relative}",
        )
        rows.append({"path": relative, "sha256": sha256_file(path), "bytes": info.st_size})
    return rows


def publish_terminal(root: Path, result: Mapping[str, Any], *, max_output_bytes: int) -> dict[str, Any]:
    result_raw = jcs_bytes(result) + b"\n"
    result_path = root / RESULTS_NAME
    inventory = output_file_inventory(
        root,
        exclude={RESULTS_NAME, OUTPUT_MANIFEST_NAME, COMPLETE_NAME},
    )
    inventory.append(
        {"path": RESULTS_NAME, "sha256": sha256_bytes(result_raw), "bytes": len(result_raw)}
    )
    inventory.sort(key=lambda row: row["path"])
    manifest = {
        "schema": OUTPUT_MANIFEST_SCHEMA,
        "result_path": RESULTS_NAME,
        "result_sha256": sha256_bytes(result_raw),
        "files": inventory,
        "file_count": len(inventory),
        "covered_bytes": sum(row["bytes"] for row in inventory),
        "exclusions": [OUTPUT_MANIFEST_NAME, COMPLETE_NAME],
        "credit": False,
    }
    manifest_raw = jcs_bytes(manifest) + b"\n"
    complete = {
        "schema": RESULT_SENTINEL_SCHEMA,
        "terminal_status": result["terminal_status"],
        "result_sha256": sha256_bytes(result_raw),
        "output_manifest_sha256": sha256_bytes(manifest_raw),
        "credit": False,
    }
    complete_raw = jcs_bytes(complete) + b"\n"
    total_bytes = sum(row["bytes"] for row in inventory) + len(manifest_raw) + len(complete_raw)
    stage_require(total_bytes <= max_output_bytes, "INVALID-EXECUTION", "terminalized output exceeds authorized byte quota")
    publish_no_replace(result_path, result_raw)
    publish_no_replace(root / OUTPUT_MANIFEST_NAME, manifest_raw)
    publish_no_replace(root / COMPLETE_NAME, complete_raw)
    return {**dict(result), "output_manifest_sha256": complete["output_manifest_sha256"]}


def validate_final_files(root: Path, result: Mapping[str, Any]) -> dict[str, Any]:
    manifest = canonical_json_file(root / OUTPUT_MANIFEST_NAME, "output manifest", token="INVALID-EXECUTION")
    complete = canonical_json_file(root / COMPLETE_NAME, "complete marker", token="INVALID-EXECUTION")
    exact_keys(manifest, {"schema", "result_path", "result_sha256", "files", "file_count", "covered_bytes", "exclusions", "credit"}, "output manifest", token="INVALID-EXECUTION")
    stage_require(manifest["schema"] == OUTPUT_MANIFEST_SCHEMA and manifest["credit"] is False, "INVALID-EXECUTION", "output manifest authority drift")
    expected_inventory = output_file_inventory(root, exclude={OUTPUT_MANIFEST_NAME, COMPLETE_NAME})
    stage_require(manifest["files"] == expected_inventory, "INVALID-EXECUTION", "output manifest file inventory mismatch")
    stage_require(manifest["file_count"] == len(expected_inventory), "INVALID-EXECUTION", "output manifest count mismatch")
    stage_require(manifest["covered_bytes"] == sum(row["bytes"] for row in expected_inventory), "INVALID-EXECUTION", "output manifest byte total mismatch")
    result_raw = (root / RESULTS_NAME).read_bytes()
    stage_require(manifest["result_sha256"] == sha256_bytes(result_raw), "INVALID-EXECUTION", "result digest mismatch")
    stage_require(complete["schema"] == RESULT_SENTINEL_SCHEMA and complete["credit"] is False, "INVALID-EXECUTION", "complete marker authority drift")
    stage_require(complete["terminal_status"] == result["terminal_status"], "INVALID-EXECUTION", "complete/result status mismatch")
    stage_require(complete["result_sha256"] == sha256_bytes(result_raw), "INVALID-EXECUTION", "complete/result digest mismatch")
    stage_require(complete["output_manifest_sha256"] == sha256_file(root / OUTPUT_MANIFEST_NAME), "INVALID-EXECUTION", "complete/manifest digest mismatch")
    return {**dict(result), "output_manifest_sha256": complete["output_manifest_sha256"]}


def validate_and_finalize(
    root: Path,
    *,
    authorization_path: Path,
    authorization_sha256: str,
    finalize: bool,
) -> dict[str, Any]:
    root = root.resolve(strict=True)
    authorization = validate_authorization(
        authorization_path,
        authorization_sha256,
        expected_output=root,
        verify_runtime_environment=True,
        post_execution=True,
    )
    static = validate_static_contract(hostile=True)
    freeze = static["freeze"]
    seed_plan = validate_scientific_seed_plan(freeze)
    base = {
        "schema": RESULT_SCHEMA,
        "authorization_sha256": authorization.sha256,
        "work_id": authorization.value["work_id"],
        "work_spec_sha256": authorization.value["work_spec_sha256"],
        "decision_sha256": authorization.value["decision_sha256"],
        "freeze_sha256": authorization.value["bindings"]["freeze_sha256"],
        "seed_manifest_sha256": static["manifest_sha256"],
        "hostile_contract_mutants_rejected": 36,
        "claim_ceiling": freeze["claim_ceiling"],
        "scientific_credit": False,
        "ep_refinement_status": "UNASSESSED",
    }
    try:
        start = canonical_json_file(root / "execution-start.json", "execution start", token="INVALID-EXECUTION")
        exact_keys(
            start,
            {
                "schema",
                "started_at_utc",
                "authorization_sha256",
                "lease_consumption_sha256",
                "freeze_sha256",
                "manifest_sha256",
                "runner_seed_plan_rows",
                "runner_seed_plan_sha256",
                "hostile_contract_mutants_rejected",
                "credit",
            },
            "execution start",
            token="INVALID-EXECUTION",
        )
        try:
            started = datetime.fromisoformat(start["started_at_utc"].replace("Z", "+00:00"))
        except (AttributeError, ValueError) as exc:
            raise StageError("INVALID-EXECUTION", "execution start timestamp is invalid") from exc
        stage_require(start["schema"] == "two-slot-delay-covariance-v4-execution-start-v1", "INVALID-EXECUTION", "execution-start schema drift")
        stage_require(
            isinstance(start["started_at_utc"], str)
            and start["started_at_utc"].endswith("Z")
            and started.tzinfo is not None
            and started.utcoffset().total_seconds() == 0,
            "INVALID-EXECUTION",
            "execution-start timestamp is not canonical UTC Z",
        )
        stage_require(start["authorization_sha256"] == authorization.sha256, "INVALID-EXECUTION", "execution start authorization mismatch")
        stage_require(start["lease_consumption_sha256"] == sha256_file(authorization.lease_claim_path), "INVALID-EXECUTION", "execution start lease receipt mismatch")
        stage_require(start["freeze_sha256"] == authorization.value["bindings"]["freeze_sha256"], "INVALID-EXECUTION", "execution start freeze mismatch")
        stage_require(start["manifest_sha256"] == static["manifest_sha256"], "INVALID-EXECUTION", "execution start manifest mismatch")
        stage_require(
            start["runner_seed_plan_rows"] == seed_plan["planned_rows"]
            and start["runner_seed_plan_sha256"] == seed_plan["planned_row_ids_sha256"],
            "INVALID-EXECUTION",
            "execution start seed-plan receipt mismatch",
        )
        stage_require(start["hostile_contract_mutants_rejected"] == 36 and start["credit"] is False, "INVALID-EXECUTION", "execution start hostile/credit receipt drift")
        corpus = load_chunk_corpus(root, freeze)
        stage_require(corpus.raw_index["authorization_sha256"] == authorization.sha256, "INVALID-EXECUTION", "raw index does not bind authorization")
        verify_all_blobs(root, corpus)
        seed_receipts = validate_seed_receipts(root, corpus, freeze)
        metrics = validate_unit_arms(root, corpus, freeze, seed_receipts)
        covariance = validate_covariance(corpus)
        sentinels = run_validator_sentinels(root, corpus, freeze, seed_receipts)
        comparisons, family_pass, all_witnesses = compute_statistics(root, corpus, freeze, metrics, covariance)
        status, gates = terminal_status(freeze, family_pass, all_witnesses)
        result = {
            **base,
            "terminal_status": status,
            "validation_failure": None,
            "seed_rows_consumed": 28824,
            "validator_sentinels": sentinels,
            "gate_receipts": gates,
            "unit_metrics": {str(unit): metrics[unit] for unit in EXPECTED_UNIT_IDS},
            "comparisons": [comparisons[comparison_id] for comparison_id in freeze["comparison_ids"]],
            "family_pass": family_pass,
        }
    except StageError as exc:
        failed_index = INVALID_PRIORITY.index(exc.token)
        gate_names = (
            "ENVIRONMENT_VALID",
            "SEED_MANIFEST_VALID",
            "EXECUTION_COMPLETE",
            "WRITE_LEDGER_VALID",
            "RECIPROCITY_VALID",
            "VALIDATOR_SENTINELS_REJECTED",
        )
        gates = {
            name: index < failed_index
            for index, name in enumerate(gate_names)
        }
        gates.update(
            {
                "BASE_SUPPORT_FAMILIES": False,
                "ALL_ADJOINT_WITNESSES": False,
                "ADJOINT_SUPPORT_FAMILIES": False,
            }
        )
        result = {
            **base,
            "terminal_status": exc.token,
            "validation_failure": str(exc),
            "seed_rows_consumed": corpus.raw_index.get("seed_rows_consumed") if "corpus" in locals() else None,
            "validator_sentinels": None,
            "gate_receipts": gates,
            "unit_metrics": None,
            "comparisons": None,
            "family_pass": None,
        }
    if finalize:
        stage_require(not (root / RESULTS_NAME).exists(), "INVALID-EXECUTION", "terminal result already exists")
        return publish_terminal(
            root,
            result,
            max_output_bytes=authorization.value["bindings"]["max_output_bytes"],
        )
    observed = canonical_json_file(root / RESULTS_NAME, "terminal results", token="INVALID-EXECUTION")
    stage_require(observed == result, "INVALID-EXECUTION", "recomputed result differs from terminal bytes")
    total_bytes = sum(path.stat().st_size for path in root.rglob("*") if path.is_file() and not path.is_symlink())
    stage_require(total_bytes <= authorization.value["bindings"]["max_output_bytes"], "INVALID-EXECUTION", "final output exceeds authorized byte quota")
    return validate_final_files(root, observed)


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--authorization", required=True, type=Path)
    parser.add_argument("--authorization-sha256", required=True)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--finalize", action="store_true", help="publish terminal files once; default is read-only revalidation")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        require(args.out_dir.is_absolute(), "--out-dir must be absolute")
        result = validate_and_finalize(
            args.out_dir,
            authorization_path=args.authorization,
            authorization_sha256=args.authorization_sha256,
            finalize=args.finalize,
        )
        print(jcs_bytes(result).decode("utf-8"))
        return 0
    except StageError as exc:
        print(
            jcs_bytes(
                {
                    "schema": "two-slot-delay-covariance-v4-validation-failure-v1",
                    "terminal_status": exc.token,
                    "reason": str(exc),
                    "scientific_credit": False,
                }
            ).decode("utf-8"),
            file=sys.stderr,
        )
        return 3
    except V4Error as exc:
        print(
            jcs_bytes(
                {
                    "schema": "two-slot-delay-covariance-v4-validator-rejection-v1",
                    "status": "REJECTED",
                    "reason": str(exc),
                    "scientific_credit": False,
                }
            ).decode("utf-8"),
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
