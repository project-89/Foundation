#!/usr/bin/env python3
"""Materialize M01--M12 byte pairs without executing any mutation predicate."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FOUNDATION = ROOT.parents[1]
OUTPUT = ROOT / "mutations"
STORE = ROOT / "artifacts" / "sha256"
NEGATIVE_CONTRACT = FOUNDATION / "docs/PHY_TOPOLOGY_INSTRUMENT_NEGATIVE_CONTRACT_V2_2_2026-07-18.json"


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


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def address(data: bytes) -> dict:
    sha = digest(data)
    path = STORE / sha
    write_exact(path, data)
    return {
        "path": str(path.relative_to(ROOT)),
        "sha256": sha,
        "bytes": len(data),
    }


def load_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def json_mutation(path: Path, transform) -> tuple[bytes, bytes]:
    original = path.read_bytes()
    value = json.loads(original)
    transform(value)
    return original, canonical_bytes(value)


def m01(path: Path) -> tuple[bytes, bytes, dict]:
    original = path.read_bytes()
    declaration = b"pub fn skyrmion_charge_bare"
    start = original.index(declaration)
    opening = original.index(b"{", start)
    offset = opening + 1
    while original[offset:offset + 1].isspace():
        offset += 1
    mutated = bytearray(original)
    mutated[offset] ^= 0x01
    return original, bytes(mutated), {"resolved_offset": offset, "original_hex": original[offset:offset + 1].hex()}


def m02(path: Path) -> tuple[bytes, bytes, dict]:
    original = path.read_bytes()
    declaration = b"pub fn mat3_trace"
    start = original.index(declaration)
    opening = original.index(b"{", start)
    depth = 0
    closing = None
    for offset in range(opening, len(original)):
        if original[offset:offset + 1] == b"{":
            depth += 1
        elif original[offset:offset + 1] == b"}":
            depth -= 1
            if depth == 0:
                closing = offset
                break
    if closing is None:
        raise ValueError("mat3_trace closing brace not found")
    mutated = original[:opening + 1] + original[closing:]
    return original, mutated, {"body_start": opening + 1, "body_end_exclusive": closing}


def m03(path: Path) -> tuple[bytes, bytes, dict]:
    def transform(value: dict) -> None:
        vertices = value["cells"][0]["vertices"]
        vertices[0], vertices[1] = vertices[1], vertices[0]

    original, mutated = json_mutation(path, transform)
    return original, mutated, {"cell_index": 0, "positions": [0, 1], "expected_degree_retained": True}


def replace_once(path: Path, old: bytes, new: bytes) -> tuple[bytes, bytes, dict]:
    original = path.read_bytes()
    count = original.count(old)
    if count != 1:
        raise ValueError(f"expected one lexical target in {path}, got {count}")
    offset = original.index(old)
    return original, original.replace(old, new, 1), {"resolved_offset": offset, "lexical_from": old.decode(), "lexical_to": new.decode()}


def m05(path: Path) -> tuple[bytes, bytes, dict]:
    def transform(value: dict) -> None:
        value["constant_null_comparison"] = {
            "mode": "absolute-tolerance",
            "tolerance": "1/10",
        }

    original, mutated = json_mutation(path, transform)
    return original, mutated, {"tolerance": "1/10", "exact_zero_removed": True}


def m06(path: Path) -> tuple[bytes, bytes, dict]:
    def transform(value: dict) -> None:
        del value["contributions"][0]

    original, mutated = json_mutation(path, transform)
    return original, mutated, {"deleted_index": 0, "reported_total_retained": True, "structural_scaffold": True}


def m07(path: Path) -> tuple[bytes, bytes, dict]:
    def transform(value: dict) -> None:
        rows = []
        for node in range(value["n_nodes"]):
            seen = set()
            destinations = []
            start = value["row_ptr"][node]
            end = value["row_ptr"][node + 1]
            for destination in value["dst"][start:end]:
                if destination not in seen:
                    seen.add(destination)
                    destinations.append(destination)
            rows.append(destinations)
        value["src"] = [node for node, row in enumerate(rows) for _ in row]
        value["dst"] = [destination for row in rows for destination in row]
        value["row_ptr"] = [0]
        for row in rows:
            value["row_ptr"].append(value["row_ptr"][-1] + len(row))
        value["raw_multiplicity_preserved"] = False

    original, mutated = json_mutation(path, transform)
    return original, mutated, {"fixture_id": "A0-L1-PARALLEL", "aliases_used": False}


def m09(path: Path) -> tuple[bytes, bytes, dict]:
    def transform(value: dict) -> None:
        value["payload"][0], value["payload"][1] = value["payload"][1], value["payload"][0]

    original, mutated = json_mutation(path, transform)
    return original, mutated, {"indices": [0, 1], "declared_sha256_retained": True}


def m10(path: Path) -> tuple[bytes, bytes, dict]:
    def transform(value: dict) -> None:
        value["independent_degree"] += 1

    original, mutated = json_mutation(path, transform)
    return original, mutated, {"delta": 1, "candidate_output_retained": True, "structural_scaffold": True}


def m11(path: Path) -> tuple[bytes, bytes, dict]:
    def transform(value: dict) -> None:
        value["mutation_ids"].remove("M10")

    original, mutated = json_mutation(path, transform)
    return original, mutated, {"removed_mutation_id": "M10"}


def m12(path: Path) -> tuple[bytes, bytes, dict]:
    def transform(value: dict) -> None:
        value["pair_prefix_order"].reverse()

    original, mutated = json_mutation(path, transform)
    return original, mutated, {"pair_prefix_order_reversed": True, "local_total_retained": True, "structural_scaffold": True}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--materialize-bytes", action="store_true")
    arguments = parser.parse_args()
    if not arguments.materialize_bytes:
        raise SystemExit("refusing default invocation; pass --materialize-bytes")

    contract_bytes = NEGATIVE_CONTRACT.read_bytes()
    contract = json.loads(contract_bytes)
    if digest(contract_bytes) != "c5a331305b53030fd97450cc6a6a0045e05885058ab5afce8d9353b2df8df85e":
        raise AssertionError("negative contract SHA drift")
    expected_ids = [f"M{index:02d}" for index in range(1, 13)]
    if [item["id"] for item in contract["mutations"]] != expected_ids:
        raise AssertionError("negative contract is not exact ordered M01-M12")

    targets = {
        "M01": (FOUNDATION / "docs/PHY_TOPOLOGY_INSTRUMENT_SOURCE_TOPOLOGY_RS_2026-07-18.rs", m01),
        "M02": (FOUNDATION / "docs/PHY_TOPOLOGY_INSTRUMENT_SOURCE_FRAME_RS_2026-07-18.rs", m02),
        "M03": (ROOT / "mutation_bases/source_orientation.json", m03),
        "M04": (
            ROOT / "generator/fixture_generator.py",
            lambda path: replace_once(path, b'"R_i * transpose(R_j)"', b'"transpose(R_i) * R_j"'),
        ),
        "M05": (ROOT / "policy/numeric_policy.json", m05),
        "M06": (ROOT / "policy/ordered_contributions_scaffold.json", m06),
        "M07": (ROOT / "mutation_bases/raw_adjacency.json", m07),
        "M08": (
            ROOT / "reference/current_reference.py",
            lambda path: replace_once(
                path,
                b"math.atan(numerator / denominator)",
                b"math.atan2(numerator, denominator)",
            ),
        ),
        "M09": (ROOT / "mutation_bases/fixture_payload.json", m09),
        "M10": (ROOT / "policy/degree_result_scaffold.json", m10),
        "M11": (ROOT / "policy/default_invocation_manifest.json", m11),
        "M12": (ROOT / "policy/evaluation_order_scaffold.json", m12),
    }

    receipts = []
    for specification in contract["mutations"]:
        mutation_id = specification["id"]
        source_path, materializer = targets[mutation_id]
        original, mutated, detail = materializer(source_path)
        if original == mutated:
            raise AssertionError(f"{mutation_id} did not change bytes")
        directory = OUTPUT / mutation_id
        original_path = directory / "unmutated.bin"
        mutated_path = directory / "mutated.bin"
        operation_path = directory / "operation.json"
        write_exact(original_path, original)
        write_exact(mutated_path, mutated)
        operation_bytes = canonical_bytes(specification["operation"])
        write_exact(operation_path, operation_bytes)
        original_address = address(original)
        mutated_address = address(mutated)
        operation_address = address(operation_bytes)
        receipt = {
            "mutation_id": mutation_id,
            "target_role": specification["target_role"],
            "unmutated_artifact_path_sha256_bytes": {
                "source_path": str(source_path.relative_to(FOUNDATION)),
                "materialized_path": str(original_path.relative_to(ROOT)),
                **original_address,
            },
            "mutation_operation_canonical_json": {
                "materialized_path": str(operation_path.relative_to(ROOT)),
                **operation_address,
                "operation": specification["operation"],
                "resolution_detail": detail,
            },
            "mutated_artifact_path_sha256_bytes": {
                "materialized_path": str(mutated_path.relative_to(ROOT)),
                **mutated_address,
            },
            "expected_first_false_predicate": specification["expected_first_false"],
            "expected_token": specification["expected_token"],
            "predicate_executed": False,
            "mutation_executed_against_rig": False,
            "scientific_evidence": False,
        }
        receipt_bytes = canonical_bytes(receipt)
        receipt_path = directory / "receipt.json"
        write_exact(receipt_path, receipt_bytes)
        receipt["receipt_artifact"] = address(receipt_bytes)
        receipts.append(receipt)

    cohort = {
        "schema_version": "phy-topology-instrument-negative-byte-cohort-v1",
        "negative_contract_sha256": digest(contract_bytes),
        "mutation_ids": expected_ids,
        "all_mutations_required": True,
        "bytes_materialized": True,
        "predicates_executed": False,
        "mutations_executed_against_rig": False,
        "scientific_tokens_emitted": [],
        "execution_authorized": False,
        "receipts": receipts,
    }
    cohort_bytes = canonical_bytes(cohort)
    cohort_path = OUTPUT / "cohort_manifest.json"
    write_exact(cohort_path, cohort_bytes)
    cohort_address = address(cohort_bytes)
    write_exact(
        OUTPUT / "materialization_receipt.json",
        canonical_bytes(
            {
                "action": "mutation-byte-materialization-only",
                "cohort": cohort_address,
                "mutation_count": len(receipts),
                "predicate_executions": 0,
                "rig_executions": 0,
                "scientific_tokens_emitted": [],
            }
        ),
    )
    print("mutation-bytes-materialized=M01-M12")
    print(f"negative-cohort-sha256={cohort_address['sha256']}")
    print("predicate-executions=0")
    print("rig-executions=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

