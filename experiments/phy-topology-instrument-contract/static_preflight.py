#!/usr/bin/env python3
"""Static, non-scientific preflight and candidate sealer."""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FOUNDATION = ROOT.parents[1]

DESIGN_FILES = {
    "fixture_schema": (
        FOUNDATION / "docs/PHY_TOPOLOGY_INSTRUMENT_FIXTURE_SCHEMA_V2_2_2026-07-18.json",
        "4581e41fd8c43ee48b3b6dde7ea418552b3e710583dc69270dcf6ea0bf8b5f73",
    ),
    "fixture_catalog": (
        FOUNDATION / "docs/PHY_TOPOLOGY_INSTRUMENT_FIXTURE_CATALOG_V2_2_2026-07-18.json",
        "d51ce5fda482cfb49150b920c7f3d28d1e13c1ba441e9091e011ea27b11c1312",
    ),
    "negative_contract": (
        FOUNDATION / "docs/PHY_TOPOLOGY_INSTRUMENT_NEGATIVE_CONTRACT_V2_2_2026-07-18.json",
        "c5a331305b53030fd97450cc6a6a0045e05885058ab5afce8d9353b2df8df85e",
    ),
    "source_observation": (
        FOUNDATION / "docs/PHY_TOPOLOGY_INSTRUMENT_SOURCE_OBSERVATION_V2_2_2026-07-18.json",
        "0c7d7817750b1af3a5eeae366ca2e92d4baa30b39704b9a991c73d746345df9f",
    ),
    "schema_regression": (
        FOUNDATION / "docs/PHY_TOPOLOGY_INSTRUMENT_SCHEMA_REGRESSIONS_V2_2_2026-07-18.py",
        "64cd0b2d56c9206f500ba02c66372280f9390a81e0eec6d4a691359ed8451f00",
    ),
    "preregistration": (
        FOUNDATION / "docs/PHY_TOPOLOGY_INSTRUMENT_PREREG_V2_2_2026-07-18.md",
        "ee1a79a4a36a355339e033f8d191b46861663db59dda683a78d575d75c317408",
    ),
}

SOURCE_PATHS = [
    "README.md",
    "Cargo.toml",
    "Cargo.lock",
    "rig.py",
    "static_preflight.py",
    "src/lib.rs",
    "src/current_meter.rs",
    "src/successor.rs",
    "generator/fixture_generator.py",
    "negative/materialize_negative.py",
    "reference/current_reference.py",
    "reference/independent_certificate.py",
    "policy/numeric_policy.json",
    "policy/default_invocation_manifest.json",
    "policy/evaluation_order_scaffold.json",
    "policy/ordered_contributions_scaffold.json",
    "policy/degree_result_scaffold.json",
]


def canonical_bytes(value: object) -> bytes:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def artifact(path: Path, base: Path = ROOT) -> dict:
    data = path.read_bytes()
    return {
        "path": str(path.relative_to(base)),
        "sha256": sha256(data),
        "bytes": len(data),
    }


def write_exact(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != data:
        raise RuntimeError(f"refusing to overwrite nonidentical bytes: {path}")
    if not path.exists():
        path.write_bytes(data)


def verify_address(record: dict) -> None:
    path = ROOT / record["path"]
    data = path.read_bytes()
    if sha256(data) != record["sha256"] or len(data) != record["bytes"]:
        raise AssertionError(f"content address mismatch: {record['path']}")


def imported_modules(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    modules = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            modules.append(node.module or "")
    return sorted(set(modules))


def dependency_graph() -> dict:
    python_sources = [
        "rig.py",
        "static_preflight.py",
        "generator/fixture_generator.py",
        "negative/materialize_negative.py",
        "reference/current_reference.py",
        "reference/independent_certificate.py",
    ]
    imports = {path: imported_modules(ROOT / path) for path in python_sources}
    certificate_imports = imports["reference/independent_certificate.py"]
    forbidden = [
        module
        for module in certificate_imports
        if any(fragment in module for fragment in ("generator", "successor", "current_reference"))
    ]
    if forbidden:
        raise AssertionError(f"independent certificate crosses dependency boundary: {forbidden}")
    return {
        "schema_version": "phy-topology-instrument-dependency-graph-v1",
        "execution_authorized": False,
        "python_imports": imports,
        "rust_modules": {
            "src/lib.rs": ["src/current_meter.rs", "src/successor.rs"],
            "src/current_meter.rs": [],
            "src/successor.rs": [],
        },
        "independent_certificate_boundary": {
            "source": "reference/independent_certificate.py",
            "forbidden_import_fragments": ["generator", "successor", "current_reference"],
            "observed_forbidden_imports": forbidden,
            "status": "static-pass",
            "runtime_independence_reviewed": False,
        },
        "cross_implementation_shared_code": [],
    }


def validate_fixtures() -> dict:
    index_path = ROOT / "fixtures/index.json"
    index = json.loads(index_path.read_bytes())
    if index["fixture_count"] != 74 or len(index["fixtures"]) != 74:
        raise AssertionError("fixture index is not the exact 74-member input cohort")
    if index["runtime_outputs_materialized"] is not False:
        raise AssertionError("builder input index claims runtime outputs")
    controls = {}
    for fixture in index["fixtures"]:
        verify_address(fixture["input_bundle"])
        bundle = json.loads((ROOT / fixture["input_bundle"]["path"]).read_bytes())
        if "execution_authorized" not in bundle or bundle["execution_authorized"] is not False:
            raise AssertionError("input bundle lacks execution prohibition")
        if not bundle["deferred_runtime_outputs"]:
            raise AssertionError("input bundle hides its deferred runtime fields")
        if fixture["fixture_id"] != "sha256:" + fixture["input_bundle"]["sha256"]:
            raise AssertionError("fixture ID is not its canonical input-bundle hash")
        controls[fixture["control_id"]] = controls.get(fixture["control_id"], 0) + 1
        for value in bundle["payload"].values():
            if isinstance(value, dict) and {"path", "sha256", "bytes"} <= set(value):
                verify_address(value)
    expected_counts = {
        "C0-IDENTITY-TRACE": 1,
        "N0-BARE-IDENTITY": 4,
        "N1-DRESSED-IDENTITY": 4,
        "N2-GLOBAL-G24": 24,
        "N3-LOCAL-PURE-GAUGE-G24": 4,
        "S0-SMOOTH-PERIODIC-RZ": 3,
        "A0-L1-PARALLEL": 1,
        "A1-OUTGOING-ORDER": 4,
        "CUT-POS-NEG": 6,
        "BRANCH-ATAN-VS-ATAN2": 1,
        "SHAPE-REJECT": 7,
        "K0-CONSTANT": 3,
        "K0-STAR-NONCONSTANT": 3,
        "K1-IDENTITY": 3,
        "K-1-SWAP01": 3,
        "KADD-TWO-IDENTITIES": 3,
    }
    if controls != expected_counts:
        raise AssertionError(f"fixture/control coverage mismatch: {controls}")
    return artifact(index_path)


def validate_mutations() -> dict:
    path = ROOT / "mutations/cohort_manifest.json"
    cohort = json.loads(path.read_bytes())
    expected_ids = [f"M{index:02d}" for index in range(1, 13)]
    if cohort["mutation_ids"] != expected_ids:
        raise AssertionError("mutation cohort is not exact ordered M01-M12")
    if cohort["predicates_executed"] or cohort["mutations_executed_against_rig"]:
        raise AssertionError("mutation materialization claims execution")
    for receipt in cohort["receipts"]:
        verify_address(receipt["unmutated_artifact_path_sha256_bytes"])
        verify_address(receipt["mutation_operation_canonical_json"])
        verify_address(receipt["mutated_artifact_path_sha256_bytes"])
        verify_address(receipt["receipt_artifact"])
        if receipt["predicate_executed"] or receipt["mutation_executed_against_rig"]:
            raise AssertionError(f"{receipt['mutation_id']} claims execution")
        if receipt["unmutated_artifact_path_sha256_bytes"]["sha256"] == receipt["mutated_artifact_path_sha256_bytes"]["sha256"]:
            raise AssertionError(f"{receipt['mutation_id']} did not change content address")
    return artifact(path)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seal", action="store_true")
    arguments = parser.parse_args()
    for name, (path, expected) in DESIGN_FILES.items():
        observed = sha256(path.read_bytes())
        if observed != expected:
            raise AssertionError(f"frozen design drift {name}: {observed} != {expected}")
    fixture_artifact = validate_fixtures()
    mutation_artifact = validate_mutations()
    graph = dependency_graph()
    graph_bytes = canonical_bytes(graph)
    graph_path = ROOT / "dependency_graph.json"
    if arguments.seal:
        write_exact(graph_path, graph_bytes)
    elif not graph_path.exists() or graph_path.read_bytes() != graph_bytes:
        raise AssertionError("dependency graph is absent or unsealed")
    sources = []
    for relative in SOURCE_PATHS:
        path = ROOT / relative
        if not path.is_file():
            raise AssertionError(f"candidate source absent: {relative}")
        sources.append(artifact(path))
    validation_path = ROOT / "validation_receipt.json"
    validation = json.loads(validation_path.read_bytes())
    if (
        validation["scientific_estimator_executions"] != 0
        or validation["mutation_executions"] != 0
        or validation["unit_test_executions"] != 0
        or validation["lake_runs"] != 0
        or validation["full_ci_runs"] != 0
    ):
        raise AssertionError("builder validation receipt crosses the execution boundary")
    current_commit = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=FOUNDATION,
        check=True,
        text=True,
        capture_output=True,
    ).stdout.strip()
    manifest_path = ROOT / "candidate_manifest.json"
    base_commit = current_commit
    if manifest_path.exists():
        existing = json.loads(manifest_path.read_bytes())
        base_commit = existing["builder_base_commit"]
        ancestry = subprocess.run(
            ["git", "merge-base", "--is-ancestor", base_commit, current_commit],
            cwd=FOUNDATION,
            check=False,
        )
        if ancestry.returncode != 0:
            raise AssertionError("sealed builder base is not an ancestor of current HEAD")
    manifest = {
        "schema_version": "phy-topology-instrument-built-candidate-v1",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "builder_base_commit": base_commit,
        "stage": "building",
        "execution_authorized": False,
        "scientific_execution_count": 0,
        "mutation_execution_count": 0,
        "outcome_tokens_emitted": [],
        "design_bindings": {
            name: {"path": str(path.relative_to(FOUNDATION)), "sha256": expected}
            for name, (path, expected) in DESIGN_FILES.items()
        },
        "sources": sources,
        "validation_receipt": artifact(validation_path),
        "dependency_graph": artifact(graph_path),
        "fixture_input_index": fixture_artifact,
        "mutation_byte_cohort": mutation_artifact,
        "fixture_input_count": 74,
        "mutation_byte_pair_count": 12,
        "runtime_outputs_materialized": False,
        "known_built_rig_punches": [
            "The frozen v2.2 schema requires current contribution/prefix/site/reference outputs that are forbidden to compute in this builder stage.",
            "S0 outward interval certificates are absent because interval/reference execution is not authorized.",
            "Successor certificate traces and results are absent because the independent certificate is source-only in this stage.",
            "K0-STAR-NONCONSTANT carries an unreplayed contraction proposal, not a completed homotopy certificate.",
            "M06, M10, and M12 byte pairs use explicitly non-scientific structural scaffolds; a built-rig referee must decide whether stronger post-authorization bases are mandatory.",
            "No Rust/reference/certificate conformance statement exists until a later frozen execution manifest is independently approved.",
        ],
        "next_legal_action": "newly authorized independent built-rig referee reviews these exact committed bytes; no execution",
    }
    manifest_bytes = canonical_bytes(manifest)
    if arguments.seal:
        write_exact(manifest_path, manifest_bytes)
    elif not manifest_path.exists() or manifest_path.read_bytes() != manifest_bytes:
        raise AssertionError("candidate manifest is absent or differs from current sources")
    print("STATIC_PREFLIGHT_PASS")
    print("fixture-input-count=74")
    print("mutation-byte-pairs=12")
    print("scientific-executions=0")
    print("runtime-derived-fields=absent")
    print(f"candidate-manifest-sha256={sha256(manifest_bytes)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
