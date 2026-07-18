#!/usr/bin/env python3
"""Static design regressions for PHY topology-instrument contract v2.3.

This program reads only the six v2.3 design files, validates in-memory schema
examples, and prints design tokens. It does not import or call candidate rig,
reference, certificate, negative, Rust, estimator, mutation, or simulation
code. It writes no fixture, vector, runtime, result, or scientific bytes.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator


HERE = Path(__file__).resolve().parent
SCHEMA_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_FIXTURE_SCHEMA_V2_3_2026-07-18.json"
CATALOG_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_FIXTURE_CATALOG_V2_3_2026-07-18.json"
NEGATIVE_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_NEGATIVE_CONTRACT_V2_3_2026-07-18.json"
ORCHESTRATOR_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_ORCHESTRATOR_CONTRACT_V2_3_2026-07-18.json"
REGRESSION_PATH = Path(__file__).resolve()
PREREG_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_PREREG_V2_3_2026-07-18.md"

ZERO_SHA = "0" * 64
ZERO_COMMIT = "0" * 40
FATAL_EVENT = "20260718T124600Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-referee-67dc674eb4a6"
FATAL_COMMIT = "acd9843cbb4ac15c5d431777d90514134e8d185a"
OLD_RECEIPTS = [
    "20260718T081212Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-16d51e6a2c89",
    "20260718T081352Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-f3cc5e36a41b",
    "20260718T081519Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-dfe0f6e7294b",
    "20260718T081646Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-b73f6a6eca97",
    "20260718T081816Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-0439c08ff4c7",
    "20260718T081943Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-197aae4f8174",
    "20260718T082119Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-3e25bfaed4ae",
]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def artifact(name: str, encoding: str = "canonical-json") -> dict:
    return {
        "path": f"payload/{name}",
        "sha256": ZERO_SHA,
        "bytes": 1,
        "encoding": encoding,
        "records": 1,
    }


def source(name: str, language: str = "python") -> dict:
    item = artifact(f"source/{name}", "utf-8-source")
    item["language"] = language
    item["entrypoint"] = "main"
    return item


def bindings() -> dict:
    return {
        "candidate_commit": ZERO_COMMIT,
        "source_closure_manifest": artifact("source_closure.json"),
        "orchestrator_source": source("orchestrator.py"),
        "configuration": artifact("configuration.json"),
        "toolchain_lock": artifact("toolchain.json"),
        "seed_manifest": artifact("seeds.json"),
    }


def current_input(*, dressed: bool) -> dict:
    return {
        "mode": "gauge-dressed-normative" if dressed else "bare-diagnostic",
        "n_nodes": 2,
        "n_edges": 4,
        "src": artifact("src.bin", "little-endian-u32-v1"),
        "dst": artifact("dst.bin", "little-endian-u32-v1"),
        "row_ptr": artifact("row_ptr.bin", "little-endian-u32-v1"),
        "frames": artifact("frames.json", "mat3-f32-word-row-major-v2.3"),
        "gauge_links": (
            artifact("gauge_links.json", "mat3-f32-word-row-major-v2.3")
            if dressed
            else None
        ),
        "raw_edge_order": "stored-array-order-no-dedup-no-reorder",
        "numeric_policy": "binary32-round-after-every-named-operation-v2.3",
        "s0_triviality_input": None,
        "scalar_adversary_input": None,
    }


def successor_input() -> dict:
    return {
        "source_complex": artifact("source_complex.json", "oriented-complex-v2.3"),
        "source_orientation": artifact("source_orientation.json", "integer-chain-v2.3"),
        "target_complex": artifact("target_complex.json", "oriented-complex-v2.3"),
        "target_orientation": artifact("target_orientation.json", "integer-chain-v2.3"),
        "simplicial_map": artifact("map.json", "vertex-map-v2.3"),
        "subdivision_transport": artifact("subdivision.json", "subdivision-v2.3"),
        "selected_target_cell": artifact("selected_cell.json", "oriented-cell-v2.3"),
        "certificate_input_bundle": artifact("certificate_input.json"),
        "k0_star_contiguity_input": None,
        "k0_star_chain_input": None,
    }


def input_manifest(track: str) -> dict:
    current = track == "current-meter-characterization"
    return {
        "schema_version": "phy-topology-instrument-manifest-v2.3",
        "manifest_phase": "input-manifest",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "design_only": False,
        "execution_authorized": False,
        "evidence_class": "content-addressed-input-only",
        "manifest_id": "sha256:" + ZERO_SHA,
        "control_id": "N1-DRESSED-IDENTITY" if current else "K1-IDENTITY",
        "instrument_track": track,
        "fixture_class": "identity-null" if current else "known-degree-plus-one",
        "bindings": bindings(),
        "current_input": current_input(dressed=True) if current else None,
        "successor_input": None if current else successor_input(),
        "expected_both_way_tokens": (
            ["CURRENT_METER_NULL_VALID", "CURRENT_METER_NULL_INVALID"]
            if current
            else ["TOPOLOGY_INSTRUMENT_VALID", "TOPOLOGY_INSTRUMENT_INVALID"]
        ),
    }


def detector_manifest(vector_id: str) -> dict:
    detector_ids = (
        ["M06", "M12"]
        if vector_id == "DV-CURRENT-CONTRIBUTION-PREFIX"
        else ["M10"]
    )
    return {
        "schema_version": "phy-topology-instrument-manifest-v2.3",
        "manifest_phase": "detector-vector-manifest",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "design_only": False,
        "execution_authorized": False,
        "evidence_class": "non-scientific-planted-detector-vector",
        "manifest_id": "sha256:" + ZERO_SHA,
        "vector_id": vector_id,
        "detector_ids": detector_ids,
        "source_input_manifest": artifact("input_manifest.json"),
        "planted_trace": artifact("planted_trace.json"),
        "planted_result": artifact("planted_result.json"),
        "construction_spec": artifact("construction_spec.json"),
        "independent_expected_replay": artifact("independent_replay.json"),
        "forbidden_inferences": [
            "runtime-output",
            "scientific-evidence",
            "physical-particle-identity",
            "continuum-topology",
        ],
    }


def result_manifest(*, scientific: bool) -> dict:
    return {
        "schema_version": "phy-topology-instrument-manifest-v2.3",
        "manifest_phase": "post-authorization-result-manifest",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "design_only": False,
        "execution_authorized": True,
        "evidence_class": (
            "scientific-execution-result" if scientific else "machinery-validation-result"
        ),
        "manifest_id": "sha256:" + ZERO_SHA,
        "input_manifest": artifact("input_manifest.json"),
        "built_rig_pass_event": (
            "20260718T000000Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-referee-000000000000"
        ),
        "execution_authority_event": (
            "20260718T000001Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-decision-000000000001"
        ),
        "signed_invocation": artifact("signed_invocation.json"),
        "atomic_result_directory": "results/" + ZERO_SHA,
        "source_closure_manifest": artifact("source_closure.json"),
        "toolchain_receipt": artifact("toolchain_receipt.json"),
        "runtime_identity": artifact("runtime_identity.json"),
        "exact_command": ["topology_orchestrator_v2_3", "--invocation", "frozen.json"],
        "seeds": artifact("seeds.json"),
        "outputs": [
            {
                "role": "outcome-record",
                "artifact": artifact("outcome.json"),
            }
        ],
        "machinery_token": "TOPOLOGY_MACHINERY_VALID",
        "scientific_token": "TOPOLOGY_INSTRUMENT_VALID" if scientific else "NOT_RUN",
    }


def assert_valid(validator: Draft202012Validator, name: str, value: dict) -> None:
    errors = sorted(validator.iter_errors(value), key=lambda error: list(error.absolute_path))
    if errors:
        details = "\n".join(
            f"{name}: {list(error.absolute_path)}: {error.message}" for error in errors
        )
        raise AssertionError(f"expected valid in-memory manifest\n{details}")


def assert_invalid(validator: Draft202012Validator, name: str, value: dict) -> None:
    if not list(validator.iter_errors(value)):
        raise AssertionError(f"isolated phase mutation unexpectedly valid: {name}")


def prereg_hashes(text: str) -> dict[str, str]:
    start = "<!-- DESIGN_COHORT_HASHES_JSON\n"
    end = "\nEND_DESIGN_COHORT_HASHES_JSON -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise AssertionError("prereg has no unique machine-readable design hash block")
    payload = text.split(start, 1)[1].split(end, 1)[0]
    return json.loads(payload)


def prereg_receipts(text: str) -> list[str]:
    start = "<!-- PRESERVED_BUILT_RECEIPTS_JSON\n"
    end = "\nEND_PRESERVED_BUILT_RECEIPTS_JSON -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise AssertionError("prereg has no unique preserved receipt block")
    payload = text.split(start, 1)[1].split(end, 1)[0]
    return json.loads(payload)


def main() -> None:
    schema = load_json(SCHEMA_PATH)
    catalog = load_json(CATALOG_PATH)
    negative = load_json(NEGATIVE_PATH)
    orchestrator = load_json(ORCHESTRATOR_PATH)
    prereg_text = PREREG_PATH.read_text(encoding="utf-8")

    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)

    positives = {
        "current-input": input_manifest("current-meter-characterization"),
        "successor-input": input_manifest("successor-oriented-degree"),
        "current-detector-vector": detector_manifest("DV-CURRENT-CONTRIBUTION-PREFIX"),
        "degree-detector-vector": detector_manifest("DV-DEGREE-SIGNED-PREIMAGE"),
        "machinery-result": result_manifest(scientific=False),
        "scientific-result": result_manifest(scientific=True),
    }
    for name, value in positives.items():
        assert_valid(validator, name, value)

    invalids: dict[str, dict] = {}

    candidate = copy.deepcopy(positives["current-input"])
    candidate["execution_authorized"] = True
    invalids["input-cannot-authorize"] = candidate

    candidate = copy.deepcopy(positives["current-input"])
    candidate["runtime_outputs"] = []
    invalids["input-cannot-carry-runtime-output"] = candidate

    candidate = copy.deepcopy(positives["current-input"])
    candidate["scientific_token"] = "CURRENT_METER_NULL_VALID"
    invalids["input-cannot-carry-science-token"] = candidate

    candidate = copy.deepcopy(positives["current-input"])
    candidate["current_input"]["gauge_links"] = None
    invalids["dressed-requires-links"] = candidate

    candidate = copy.deepcopy(positives["current-input"])
    candidate["current_input"]["mode"] = "bare-diagnostic"
    invalids["bare-forbids-links"] = candidate

    candidate = copy.deepcopy(positives["current-input"])
    candidate["instrument_track"] = "successor-oriented-degree"
    invalids["cross-track-payload"] = candidate

    candidate = copy.deepcopy(positives["current-detector-vector"])
    candidate["execution_authorized"] = True
    invalids["detector-cannot-authorize"] = candidate

    candidate = copy.deepcopy(positives["current-detector-vector"])
    candidate["evidence_class"] = "scientific-execution-result"
    invalids["detector-cannot-be-science"] = candidate

    candidate = copy.deepcopy(positives["machinery-result"])
    candidate["execution_authorized"] = False
    invalids["result-requires-authority"] = candidate

    candidate = copy.deepcopy(positives["machinery-result"])
    del candidate["built_rig_pass_event"]
    invalids["result-requires-built-pass"] = candidate

    candidate = copy.deepcopy(positives["machinery-result"])
    candidate["scientific_token"] = "TOPOLOGY_INSTRUMENT_VALID"
    invalids["machinery-result-cannot-be-science"] = candidate

    candidate = copy.deepcopy(positives["scientific-result"])
    candidate["machinery_token"] = "TOPOLOGY_MACHINERY_INVALID"
    invalids["science-requires-machinery-valid"] = candidate

    for name, value in invalids.items():
        assert_invalid(validator, name, value)

    if schema["x_design_status"] != {
        "version": "2.3-design-candidate",
        "design_only": True,
        "execution_authorized": False,
        "materialized_instances": 0,
        "runtime_outputs": 0,
        "scientific_claims": 0,
    }:
        raise AssertionError("schema design-only zero-output boundary drift")
    for name, value in {
        "catalog": catalog,
        "negative": negative,
        "orchestrator": orchestrator,
    }.items():
        if not value.get("design_only") or value.get("execution_authorized") is not False:
            raise AssertionError(f"{name} is not design-only/execution-false")
    if orchestrator.get("implemented") is not False:
        raise AssertionError("orchestrator design falsely claims implementation")

    expected_hash_bindings = {
        "manifest_schema_sha256": sha256(SCHEMA_PATH),
        "negative_contract_sha256": sha256(NEGATIVE_PATH),
        "orchestrator_contract_sha256": sha256(ORCHESTRATOR_PATH),
    }
    for key, expected in expected_hash_bindings.items():
        if catalog["bindings"].get(key) != expected:
            raise AssertionError(f"catalog hash binding drift: {key}")

    current_count = sum(item["count"] for item in catalog["control_cohort"]["current_controls"])
    successor_count = sum(
        item["count"] for item in catalog["control_cohort"]["successor_controls"]
    )
    if (current_count, successor_count) != (59, 15):
        raise AssertionError(f"control cohort drift: {current_count}+{successor_count}")
    if catalog["control_cohort"]["input_manifest_count"] != 74:
        raise AssertionError("catalog no longer binds exact 74-input cohort")

    mutation_ids = [item["id"] for item in negative["mutations"]]
    expected_ids = [f"M{i:02d}" for i in range(1, 13)]
    if mutation_ids != expected_ids:
        raise AssertionError(f"negative cohort is not exact ordered M01-M12: {mutation_ids}")
    mutations = {item["id"]: item for item in negative["mutations"]}
    if mutations["M07"]["operation"].get("fixture_id") != "A0-L1-PARALLEL":
        raise AssertionError("M07 target regressed from A0-L1-PARALLEL")
    expected_vector_targets = {
        "M06": "detector-vector:DV-CURRENT-CONTRIBUTION-PREFIX:planted_trace",
        "M10": "detector-vector:DV-DEGREE-SIGNED-PREIMAGE:planted_result",
        "M12": "detector-vector:DV-CURRENT-CONTRIBUTION-PREFIX:planted_trace",
    }
    expected_detectors = {
        "M06": "C_LOCAL_COMPLETENESS",
        "M10": "D_CERTIFICATE_REPLAY",
        "M12": "C_PREFIX_TRACE",
    }
    for mutation_id in ("M06", "M10", "M12"):
        mutation = mutations[mutation_id]
        if mutation["target_role"] != expected_vector_targets[mutation_id]:
            raise AssertionError(f"{mutation_id} is not bound to real planted vector bytes")
        if "scaffold" in json.dumps(mutation).lower():
            if mutation["operation"].get("forbid_scaffold_target") is not True:
                raise AssertionError(f"{mutation_id} permits a scaffold target")
        if mutation["expected_first_false"] != expected_detectors[mutation_id]:
            raise AssertionError(f"{mutation_id} detector drift")
        if not mutation.get("detector_inputs") or not mutation.get("detector_algorithm"):
            raise AssertionError(f"{mutation_id} lacks executable detector contract")

    vector_ids = [item["vector_id"] for item in negative["planted_detector_vectors"]]
    catalog_vector_ids = [
        item["vector_id"] for item in catalog["future_detector_vector_materialization"]
    ]
    if vector_ids != [
        "DV-CURRENT-CONTRIBUTION-PREFIX",
        "DV-DEGREE-SIGNED-PREIMAGE",
    ] or catalog_vector_ids != vector_ids:
        raise AssertionError("planted detector-vector cohort drift")

    if negative["predicate_order"] != orchestrator["mandatory_predicate_order"]:
        raise AssertionError("negative/orchestrator predicate order mismatch")
    if orchestrator["mandatory_machinery_order"][1:13] != expected_ids:
        raise AssertionError("orchestrator M01-M12 order mismatch")

    if negative["immutable_history"].get("v2_2_built_fatal_event") != FATAL_EVENT:
        raise AssertionError("accepted built FATAL event not retained in negative contract")
    if negative["immutable_history"].get("v2_2_built_fatal_commit") != FATAL_COMMIT:
        raise AssertionError("accepted built FATAL commit not retained in negative contract")
    if catalog["bindings"].get("accepted_built_fatal_event") != FATAL_EVENT:
        raise AssertionError("accepted built FATAL event not retained in catalog")

    design_hashes = prereg_hashes(prereg_text)
    expected_design_hashes = {
        SCHEMA_PATH.name: sha256(SCHEMA_PATH),
        CATALOG_PATH.name: sha256(CATALOG_PATH),
        NEGATIVE_PATH.name: sha256(NEGATIVE_PATH),
        ORCHESTRATOR_PATH.name: sha256(ORCHESTRATOR_PATH),
        REGRESSION_PATH.name: sha256(REGRESSION_PATH),
    }
    if design_hashes != expected_design_hashes:
        raise AssertionError("prereg one-directional design cohort hashes drift")
    if prereg_receipts(prereg_text) != OLD_RECEIPTS:
        raise AssertionError("prereg does not preserve exact seven old built receipts")
    for required_text in (
        FATAL_EVENT,
        FATAL_COMMIT,
        "execution_authorized: false",
        "packet stage `building`",
        "codex-phy-topology-v2-3-design-referee",
        "FATAL",
    ):
        if required_text not in prereg_text:
            raise AssertionError(f"prereg missing required boundary text: {required_text}")

    print("schema-v2.3-draft-2020-12-meta-pass")
    print(f"schema-v2.3-{len(positives)}-positive-phase-manifests-pass")
    print(f"schema-v2.3-{len(invalids)}-isolated-phase-separation-negatives-pass")
    print("negative-v2.3-exact-m01-m12-and-real-vector-detectors-pass")
    print("design-v2.3-hash-fatal-receipt-execution-boundary-pass")
    print("design-only: no candidate import, runtime byte, detector run, or science run")


if __name__ == "__main__":
    main()
