#!/usr/bin/env python3
"""Static, synthetic design regressions for topology-instrument contract v2.6.

This file parses design JSON and constructs synthetic in-memory manifests. It
does not import or call rig.py, reference.py, certificate.py, negative.py,
candidate Rust, an estimator, a detector, a mutation runner, or a simulation.
It writes no fixture, transaction, runtime, certificate, result or token bytes.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SCHEMA_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_FIXTURE_SCHEMA_V2_6_2026-07-18.json"
CATALOG_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_FIXTURE_CATALOG_V2_6_2026-07-18.json"
NEGATIVE_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_NEGATIVE_CONTRACT_V2_6_2026-07-18.json"
ORCHESTRATOR_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_ORCHESTRATOR_CONTRACT_V2_6_2026-07-18.json"
REGRESSION_PATH = Path(__file__).resolve()
PREREG_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_PREREG_V2_6_2026-07-18.md"
PACKET_PATH = ROOT / "program/packets/PHY-TOPOLOGY-INSTRUMENT-CONTRACT.json"
CLAIM_PATH = ROOT / "program/claims/PHY-TOPOLOGY-INSTRUMENT-CONTRACT.json"

PREDICATES = [
    "P_INVOCATION_AUTHORITY", "P_NO_OVERWRITE", "P_SCHEMA_PHASE",
    "P_CONTENT_ADDRESS", "P_SOURCE_CLOSURE", "P_TOOLCHAIN_CONFIG_SEEDS",
    "P_POLICY_BINDING", "P_DEFAULT_NEGATIVE_COHORT", "P_GRAPH_SHAPE",
    "P_FINITE_BINARY32_WORDS", "P_REVERSE_LINK_CONVENTION",
    "C_RAW_MULTIPLICITY", "C_BRANCH_SEMANTICS", "C_LOCAL_COMPLETENESS",
    "C_PREFIX_TRACE", "S_DEGREE_SIGN", "D_CERTIFICATE_REPLAY",
    "S_PURE_GAUGE_NULL", "S0_TRIVIALITY_REPLAY", "S0_INTERVAL_REPLAY",
    "K0_STAR_CONTIGUITY_REPLAY", "K0_STAR_CHAIN_REPLAY",
    "P_SCALE_CERTIFICATE", "P_PLANTED_POSITIVE", "P_STRONGEST_NULL",
]
MUTATION_IDS = [f"M{i:02d}" for i in range(1, 13)]
FIRST_FALSE = {
    "M01": "P_SOURCE_CLOSURE", "M02": "P_SOURCE_CLOSURE",
    "M03": "S_DEGREE_SIGN", "M04": "S_PURE_GAUGE_NULL",
    "M05": "P_POLICY_BINDING", "M06": "C_LOCAL_COMPLETENESS",
    "M07": "C_RAW_MULTIPLICITY", "M08": "C_BRANCH_SEMANTICS",
    "M09": "P_CONTENT_ADDRESS", "M10": "D_CERTIFICATE_REPLAY",
    "M11": "P_DEFAULT_NEGATIVE_COHORT", "M12": "C_PREFIX_TRACE",
}
TOKENS = {
    "M01": "RIG_INVALID_PROVENANCE", "M02": "RIG_INVALID_PROVENANCE",
    "M03": "NEGATIVE_CAUGHT:M03", "M04": "NEGATIVE_CAUGHT:M04",
    "M05": "RIG_INVALID_PROVENANCE", "M06": "NEGATIVE_CAUGHT:M06",
    "M07": "NEGATIVE_CAUGHT:M07", "M08": "NEGATIVE_CAUGHT:M08",
    "M09": "RIG_INVALID_PROVENANCE", "M10": "NEGATIVE_CAUGHT:M10",
    "M11": "RIG_INVALID_PROVENANCE", "M12": "NEGATIVE_CAUGHT:M12",
}
STALE = {
    "M01": ["candidate_git_tree_relation"],
    "M02": ["candidate_git_tree_relation"],
    "M05": ["baseline_science_policy_binding"],
    "M09": ["deliberately_stale_nested_payload_sha256"],
}
DOMAIN_TX = "foundation:PHY-TOPOLOGY-INSTRUMENT-CONTRACT:mutation-transaction:v2.6"
DOMAIN_SIG = "foundation:PHY-TOPOLOGY-INSTRUMENT-CONTRACT:mutation-test-signature:v2.6"
ZERO_COMMIT = "0" * 40
CANDIDATE_COMMIT = "2" * 40
CANDIDATE_TREE = hashlib.sha1(("tree:" + CANDIDATE_COMMIT).encode()).hexdigest()
BUILT_EVENT_COMMIT = "4" * 40
TRANSITION_EVENT_COMMIT = "6" * 40
RESULT_COMMIT = "7" * 40
SOURCE_MANIFEST_SHA256 = "a43aee12fee45d5b215c820e76dd0a1aa8e40010c2fece635f42cb432323758f"
TOPOLOGY_SOURCE_SHA256 = "c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647"
FRAME_SOURCE_SHA256 = "b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c"
SCHEDULE_DOMAIN = "foundation:PHY-TOPOLOGY-INSTRUMENT-CONTRACT:source-operation-schedule:v2.6"
RECORD_DOMAIN = b"foundation:PHY-TOPOLOGY-INSTRUMENT-CONTRACT:mpfr-record:v2.6"
CHAIN_DOMAIN = b"foundation:PHY-TOPOLOGY-INSTRUMENT-CONTRACT:mpfr-chain:v2.6"
OUTPUT_DOMAIN = b"foundation:PHY-TOPOLOGY-INSTRUMENT-CONTRACT:operation-output:v2.6"
OPERAND_VECTOR_DOMAIN = b"foundation:PHY-TOPOLOGY-INSTRUMENT-CONTRACT:resolved-operand-vector:v2.6"
BRANCH_COPY_DOMAIN = b"foundation:PHY-TOPOLOGY-INSTRUMENT-CONTRACT:false-branch-copy:v2.6"
DATAFLOW_DOMAIN = b"foundation:PHY-TOPOLOGY-INSTRUMENT-CONTRACT:dataflow-closure:v2.6"
FIXED_SYNTHETIC_INPUT_ID = "sha256:" + hashlib.sha256(b"v2.6-fixed-three-edge-input").hexdigest()
FIXED_EXPECTED_OPERATION_COUNT = 455
FAILED_V2_5_SCHEDULE_SHA256 = "05ad24491a52d5c7fe87ea5190fd3bb350cb5418a7a435febc78f1a4fb7f25ea"
FIXED_EXPECTED_SCHEDULE_SHA256 = "__V2_6_SCHEDULE_SHA256__"
FIXED_EXPECTED_DATAFLOW_SHA256 = "__V2_6_DATAFLOW_SHA256__"
FIXED_EXPECTED_FIRST_OPERATION_ID = "op:edge:e000:dress-left:r0:c0:mul0"
FIXED_EXPECTED_LAST_OPERATION_ID = "op:final:normalization-div"
FIXED_REPRESENTATIVE_OPERATION_IDS = [
    "op:edge:e000:dress-left:r0:c0:mul0",
    "op:edge:e002:dress-right:r2:c2:add012",
    "op:pair:s000:a000:b001:e000:e001:matrix:r0:c0:mul0",
    "op:pair:s000:a001:b002:e001:e002:prefix:add",
    "op:pair:s000:a001:b002:e001:e002:den:add-trab",
    "op:final:normalization-div",
]
EXPECTED_PACKET_ARTIFACT_ROWS = 48
EXPECTED_PACKET_ARTIFACTS_SHA256_WITH_NEWLINE = "8953e208356a0cec77df2b56a8381ec8848d345e884e3de7280f96af28d19b71"
EXPECTED_PACKET_HISTORY_SHA256_WITH_NEWLINE = "0906e64d3fcd54636d8202684f0d2d53983c070ffc99fd6b1e83336cdf46a2be"
EXPECTED_PACKET_ROLES_SHA256_WITH_NEWLINE = "e3739dc8e45241ab358e0177504a45f891e58f9403894595c2241070b17aff68"
EXPECTED_PRE_V2_6_DESIGN_FINDINGS = 17
EXPECTED_PRE_V2_6_DESIGN_FINDINGS_SHA256_WITH_NEWLINE = "403e37902d1462920a2e38a9fb82ad8481e2295f1eb30b4a34630779a5d2430b"
EXPECTED_BUILT_RECEIPTS = [
    "20260718T000002Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-000000000002",
    "20260718T000005Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-000000000005",
    "20260718T000006Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-000000000006",
    "20260718T000007Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-000000000007",
    "20260718T000008Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-000000000008",
    "20260718T000009Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-000000000009",
    "20260718T000010Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-000000000010",
]
BUILT_GATE_ROLES = [
    "candidate-source-closure", "exact-input-cohort", "detector-vectors", "negative-contract",
    "orchestrator-default-deny", "toolchain-configuration", "static-validation-receipt",
]
SYNTHETIC_STORE: dict[str, bytes] = {}
INPUT_ARTIFACTS_BY_ID: dict[str, dict] = {}
ACTIVE_VALIDATOR: Draft202012Validator | None = None


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def canonical(value: object) -> bytes:
    """JCS-compatible encoding for this synthetic I-JSON subset."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def foundation_event_content_sha256(event: dict) -> str:
    core = {key: value for key, value in event.items() if key not in {"id", "content_sha256", "_path"}}
    stable = json.dumps(core, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    return sha_bytes(stable.encode())


def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha_file(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def mid(label: str) -> str:
    return "sha256:" + sha_bytes(label.encode())


def manifest_id_for_bytes(data: bytes) -> str:
    return "sha256:" + sha_bytes(data)


def internal_manifest_id(value: dict) -> str:
    core = {key: item for key, item in value.items() if key != "manifest_id"}
    return "sha256:" + sha_bytes(canonical(core))


def bind_internal_manifest_id(value: dict) -> dict:
    value["manifest_id"] = internal_manifest_id(value)
    return value


def artifact(label: str, encoding: str = "canonical-json", *, payload: bytes | None = None) -> dict:
    data = payload if payload is not None else canonical({"synthetic_design_payload": label})
    path = f"synthetic/{label}"
    if path in SYNTHETIC_STORE:
        assert SYNTHETIC_STORE[path] == data, f"synthetic artifact path collision with unequal bytes: {path}"
    SYNTHETIC_STORE[path] = data
    return {
        "path": path,
        "sha256": sha_bytes(data),
        "bytes": len(data),
        "encoding": encoding,
    }


def resolve(item: dict) -> bytes:
    data = SYNTHETIC_STORE[item["path"]]
    assert len(data) == item["bytes"] and sha_bytes(data) == item["sha256"]
    return data


def resolve_path(path: str) -> bytes:
    return SYNTHETIC_STORE[path]


def source(label: str, language: str = "python") -> dict:
    item = artifact(f"source/{label}", "utf-8-source")
    item.update(language=language, entrypoint="main")
    return item


def bindings(tag: str) -> dict:
    return {
        "candidate_commit": ZERO_COMMIT,
        "candidate_tree": "1" * 40,
        "source_closure_manifest": artifact(f"{tag}-source-closure"),
        "orchestrator_source": source(f"{tag}-orchestrator.py"),
        "configuration": artifact(f"{tag}-configuration"),
        "toolchain_lock": artifact(f"{tag}-toolchain"),
        "seed_manifest": artifact(f"{tag}-seeds"),
        "policy_manifest": artifact(f"{tag}-policy"),
    }


def neighbor_contract(tag: str = "control") -> dict:
    return {
        "algorithm_id": "build_site_neighbors-global-first-occurrence-v2.6",
        "source_order": "scan global raw edge index e from 0 through src.len-1; set i=src[e], j=dst[e]",
        "duplicate_rule": "append j to neighbors[i] iff neighbors[i] does not already contain j; never sort; first global occurrence wins",
        "derived_neighbor_list": artifact(f"{tag}-derived-neighbors"),
        "derivation_trace": artifact(f"{tag}-neighbor-trace"),
    }


def design_matrix_words(kind: str, count: int) -> dict:
    """Literal finite-word fixture bytes for plumbing tests, never arithmetic evidence."""
    base = 0x3F000000 if kind == "frames" else 0x3E800000
    matrices = []
    for matrix_index in range(count):
        words = [f"{base + matrix_index * 0x20 + word_index + 1:08x}" for word_index in range(9)]
        matrices.append({"matrix_index": matrix_index, "words": words})
    return {
        "format_version": "literal-mat3-f32-word-row-major-v2.6-design-only",
        "design_only": True,
        "kind": kind,
        "matrices": matrices,
    }


def design_graph_words(n_edges: int) -> dict[str, list[int]]:
    return {
        "src": [0] * n_edges,
        "dst": [1] * n_edges,
        "row_ptr": [0, n_edges, n_edges],
    }


def current_input(control_id: str, mode: str, tag: str) -> dict:
    dressed = mode == "gauge-dressed-normative"
    scalar = control_id in {"CUT-POS-NEG", "BRANCH-ATAN-VS-ATAN2"}
    n_edges = 3 if control_id == "S0-SMOOTH-PERIODIC-RZ" else 4
    graph_words = design_graph_words(n_edges)
    return {
        "mode": mode,
        "n_nodes": 2,
        "n_edges": n_edges,
        "src": artifact(f"{tag}-src", "canonical-json", payload=canonical(graph_words["src"])),
        "dst": artifact(f"{tag}-dst", "canonical-json", payload=canonical(graph_words["dst"])),
        "row_ptr": artifact(f"{tag}-row-ptr", "canonical-json", payload=canonical(graph_words["row_ptr"])),
        "frames": artifact(
            f"{tag}-frames", "mat3-f32-word-row-major-v2.6",
            payload=canonical(design_matrix_words("frames", 2)),
        ),
        "gauge_links": (
            artifact(
                f"{tag}-links", "mat3-f32-word-row-major-v2.6",
                payload=canonical(design_matrix_words("gauge-links", n_edges)),
            )
            if dressed else None
        ),
        "raw_edge_order": "stored-array-order-no-dedup-no-reorder",
        "numeric_policy": "binary32-round-after-every-named-operation-v2.6",
        "neighbor_derivation": neighbor_contract(tag) if mode == "bare-diagnostic" else None,
        "s0_triviality_input": artifact(f"{tag}-s0-triviality-input") if control_id == "S0-SMOOTH-PERIODIC-RZ" else None,
        "scalar_adversary_input": artifact(f"{tag}-scalar") if scalar else None,
    }


def successor_input(control_id: str, tag: str) -> dict:
    k0_star = control_id == "K0-STAR-NONCONSTANT"
    return {
        "source_complex": artifact(f"{tag}-source-complex", "oriented-complex-v2.6"),
        "source_orientation": artifact(f"{tag}-source-orientation", "integer-chain-v2.6"),
        "target_complex": artifact(f"{tag}-target-complex", "oriented-complex-v2.6"),
        "target_orientation": artifact(f"{tag}-target-orientation", "integer-chain-v2.6"),
        "simplicial_map": artifact(f"{tag}-simplicial-map", "vertex-map-v2.6"),
        "subdivision_transport": artifact(f"{tag}-subdivision", "subdivision-v2.6"),
        "selected_target_cell": artifact(f"{tag}-selected-cell", "oriented-cell-v2.6"),
        "certificate_input_bundle": artifact(f"{tag}-certificate-input"),
        "k0_star_contiguity_input": artifact(f"{tag}-k0-contiguity") if k0_star else None,
        "k0_star_chain_input": artifact(f"{tag}-k0-chain") if k0_star else None,
    }


def input_manifest(
    control_id: str,
    *,
    fixture_class: str | None = None,
    mode: str | None = None,
    instance_index: int = 0,
    subdivision_level: int | None = None,
) -> dict:
    successor = control_id == "K0-STAR-NONCONSTANT"
    default_fixtures = {
        "S0-SMOOTH-PERIODIC-RZ": "smooth-trivial-null",
        "CUT-POS-NEG": "cutoff-adversary",
        "BRANCH-ATAN-VS-ATAN2": "atan-branch-adversary",
        "K0-STAR-NONCONSTANT": "known-degree-zero",
    }
    if control_id in {"K0-CONSTANT", "K0-STAR-NONCONSTANT", "K1-IDENTITY", "K-1-SWAP01", "KADD-TWO-IDENTITIES"}:
        successor = True
    selected_fixture = fixture_class or default_fixtures[control_id]
    selected_mode = mode or ("gauge-dressed-normative" if control_id == "S0-SMOOTH-PERIODIC-RZ" else "bare-diagnostic")
    tag = f"input-{control_id}-{instance_index}-L{subdivision_level if successor else 'NA'}"
    value = {
        "schema_version": "phy-topology-instrument-manifest-v2.6",
        "manifest_phase": "input-manifest",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "design_only": False,
        "execution_authorized": False,
        "evidence_class": "content-addressed-input-only",
        "manifest_id": mid("temporary"),
        "control_id": control_id,
        "instrument_track": "successor-oriented-degree" if successor else "current-meter-characterization",
        "fixture_class": selected_fixture,
        "instance_index": instance_index,
        "subdivision_level": (0 if subdivision_level is None else subdivision_level) if successor else None,
        "bindings": bindings(tag),
        "current_input": None if successor else current_input(control_id, selected_mode, tag),
        "successor_input": successor_input(control_id, tag) if successor else None,
        "expected_both_way_tokens": (
            ["TOPOLOGY_INSTRUMENT_VALID", "SUCCESSOR_ESTIMATOR_K0_MISMATCH"]
            if control_id == "K0-STAR-NONCONSTANT" else
            (["TOPOLOGY_INSTRUMENT_VALID", "TOPOLOGY_INSTRUMENT_INVALID"] if successor else
             ["CURRENT_METER_NULL_VALID", "CURRENT_METER_NULL_INVALID"])
        ),
    }
    return bind_internal_manifest_id(value)


def build_input_cohort(catalog: dict, validator: Draft202012Validator) -> tuple[list[dict], dict, dict]:
    manifests: list[dict] = []
    for row in catalog["control_cohort"]["current_controls"]:
        for instance_index in range(row["count"]):
            manifests.append(input_manifest(
                row["control_id"], fixture_class=row["fixture_class"], mode=row["mode"],
                instance_index=instance_index,
            ))
    for row in catalog["control_cohort"]["successor_controls"]:
        assert row["count"] == len(row["levels"])
        for instance_index, level in enumerate(row["levels"]):
            manifests.append(input_manifest(
                row["control_id"], fixture_class=row["fixture_class"],
                instance_index=instance_index, subdivision_level=level,
            ))
    assert len(manifests) == 74
    artifacts = []
    INPUT_ARTIFACTS_BY_ID.clear()
    for ordinal, manifest in enumerate(manifests):
        assert_valid(validator, f"cohort-input-{ordinal:02d}", manifest)
        assert manifest["manifest_id"] == internal_manifest_id(manifest)
        item = artifact(
            f"input-manifests/{ordinal:02d}-{manifest['control_id']}-{manifest['instance_index']}.json",
            payload=canonical(manifest),
        )
        artifacts.append(item)
        assert manifest["manifest_id"] not in INPUT_ARTIFACTS_BY_ID
        INPUT_ARTIFACTS_BY_ID[manifest["manifest_id"]] = item
    ids = [manifest["manifest_id"] for manifest in manifests]
    cohort = bind_internal_manifest_id({
        "schema_version": "phy-topology-instrument-manifest-v2.6",
        "manifest_phase": "input-cohort-manifest",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "design_only": False,
        "execution_authorized": False,
        "evidence_class": "content-addressed-input-cohort-only",
        "manifest_id": mid("temporary"),
        "immutable": True,
        "input_manifest_ids": ids,
        "input_manifests": artifacts,
        "mutation_ids": MUTATION_IDS,
    })
    assert_valid(validator, "exact-74-input-cohort", cohort)
    cohort_artifact = artifact("input-cohort/exact-74.json", payload=canonical(cohort))
    return manifests, cohort, cohort_artifact


def detector_manifest(vector_id: str) -> dict:
    return bind_internal_manifest_id({
        "schema_version": "phy-topology-instrument-manifest-v2.6",
        "manifest_phase": "detector-vector-manifest",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "design_only": False,
        "execution_authorized": False,
        "evidence_class": "non-scientific-planted-detector-vector",
        "manifest_id": mid("temporary"),
        "vector_id": vector_id,
        "detector_ids": ["M06", "M12"] if vector_id.endswith("PREFIX") else ["M10"],
        "source_input_manifest": artifact(f"{vector_id}-input"),
        "planted_trace": artifact(f"{vector_id}-trace"),
        "planted_result": artifact(f"{vector_id}-result"),
        "construction_spec": artifact(f"{vector_id}-construction"),
        "independent_expected_replay": artifact(f"{vector_id}-replay"),
        "forbidden_inferences": ["runtime-output", "scientific-evidence", "physical-particle-identity", "continuum-topology"],
    })


def test_binding(domain: bytes, value: object) -> str:
    return sha_bytes(domain + b"\x00" + canonical(value))


def resign_nested_invocation(state: dict) -> None:
    invocation = state["invocation_authority"]["nested_invocation"]
    state["invocation_authority"]["nested_invocation_id"] = manifest_id_for_bytes(canonical(invocation))
    state["invocation_authority"]["nested_invocation_test_binding"] = test_binding(
        b"topology-v2.6-nested-test-invocation", invocation
    )


def rebind_source(state: dict, payload: bytes) -> None:
    state["source_closure"]["payload"] = payload
    digest = sha_bytes(payload)
    state["source_closure"]["declared_sha256"] = digest
    state["source_closure"]["parent_child_id"] = "sha256:" + digest
    state["source_closure"]["rebind_trace_complete"] = True


def set_graph(state: dict, *, n_nodes: int, src: list[int], dst: list[int], row_ptr: list[int], gauge_links: list[str]) -> None:
    graph = {"n_nodes": n_nodes, "n_edges": len(src), "src": src, "dst": dst, "row_ptr": row_ptr, "gauge_links": gauge_links}
    state["graph"]["bundle"] = graph
    state["graph"]["declared_sha256"] = sha_bytes(canonical(graph))
    state["graph"]["coherent_rebind_complete"] = True
    state["graph"]["reverse_link_words"] = [f"transpose({word})" for word in gauge_links]
    state["graph"]["declared_reverse_link_words"] = [f"transpose({word})" for word in gauge_links]
    state["raw_parallel_destinations"] = dst.copy()


def baseline_probe_state(input_manifest_ids: list[str] | None = None) -> dict:
    payload = [11, 22, 33]
    nested_invocation = {
        "mutation_cohort": MUTATION_IDS.copy(),
        "scope": "one-isolated-test-only-probe",
        "launch_capability": False,
        "science_capability": False,
    }
    exact_input_ids = input_manifest_ids if input_manifest_ids is not None else [mid(f"input-{index:02d}") for index in range(74)]
    assert len(exact_input_ids) == len(set(exact_input_ids)) == 74
    outer_authority = {
        "mutation_cohort": MUTATION_IDS.copy(),
        "input_manifest_ids": exact_input_ids.copy(),
        "immutable": True,
        "test_only": True,
    }
    state = {
        "invocation_authority": {
            "nested_invocation": nested_invocation,
            "nested_invocation_id": "",
            "nested_invocation_test_binding": "",
            "outer_authority": outer_authority,
            "outer_authority_test_binding": test_binding(b"topology-v2.6-outer-test-authority", outer_authority),
            "signer_role": "negative-test-only",
        },
        "no_overwrite": {"result_path_exists": False, "exclusive_create": True, "atomic_directory": True},
        "schema_phase": {"schema_valid": True, "phase": "mutation-transaction-envelope", "closed_roles": True},
        "nested_payload": payload,
        "nested_declared_sha256": sha_bytes(canonical(payload)),
        "source_closure": {"payload": b"baseline-source-v2.6", "declared_sha256": "", "parent_child_id": "", "rebind_trace_complete": False},
        "toolchain_config_seeds": {
            "toolchain_actual": sha_bytes(b"toolchain"), "toolchain_declared": sha_bytes(b"toolchain"),
            "configuration_actual": sha_bytes(b"configuration"), "configuration_declared": sha_bytes(b"configuration"),
            "seeds_actual": sha_bytes(b"seeds"), "seeds_declared": sha_bytes(b"seeds"),
        },
        "policy_mode": "exact-binary32-zero",
        "expected_policy_mode": "exact-binary32-zero",
        "graph": {"bundle": {}, "declared_sha256": "", "coherent_rebind_complete": False, "reverse_link_words": [], "declared_reverse_link_words": []},
        "finite_binary32_words": ["00000000", "3f800000", "bf800000"],
        "raw_parallel_destinations": [7, 7, 7, 7],
        "branch_opcode": "atan-ratio",
        "expected_branch_opcode": "atan-ratio",
        "local_record_keys": ["r0", "r1", "r2"],
        "expected_record_keys": ["r0", "r1", "r2"],
        "prefix_record_order": ["r0", "r1", "r2"],
        "expected_prefix_order": ["r0", "r1", "r2"],
        "orientation_sign": 1,
        "expected_degree_sign": 1,
        "certificate_result": 1,
        "certificate_replay_result": 1,
        "gauge_link_expression": "R_i * transpose(R_j)",
        "expected_gauge_link_expression": "R_i * transpose(R_j)",
        "s0_triviality": {"certificate_valid": True, "replay_valid": True, "degree": 0},
        "s0_interval": {"construction_valid": True, "replay_valid": True, "lower": -1, "upper": 1},
        "k0_contiguity": {"certificate_valid": True, "replay_valid": True, "expected_degree": 0},
        "k0_chain": {"certificate_valid": True, "replay_valid": True, "chain_boundary_zero": True},
        "scale_certificate": {"valid": True, "instrument_resolution": 24, "required_resolution": 24},
        "planted_positive": {"trace_valid": True, "expected": "caught", "observed": "caught"},
        "strongest_null": {"trace_valid": True, "expected": "null", "observed": "null"},
    }
    resign_nested_invocation(state)
    rebind_source(state, state["source_closure"]["payload"])
    set_graph(
        state,
        n_nodes=8, src=[0, 0, 0, 0], dst=[7, 7, 7, 7], row_ptr=[0, 4, 4, 4, 4, 4, 4, 4, 4],
        gauge_links=["g0", "g1", "g2", "g3"],
    )
    return state


def construct_probe(mutation_id: str, input_manifest_ids: list[str] | None = None) -> dict:
    baseline = baseline_probe_state(input_manifest_ids)
    mutated = copy.deepcopy(baseline)
    if mutation_id == "M01":
        baseline_bytes = b"fn skyrmion_charge_bare() { 1 }\n"
        at = baseline_bytes.index(b"1")
        mutated_bytes = baseline_bytes[:at] + bytes([baseline_bytes[at] ^ 0x01]) + baseline_bytes[at + 1:]
        operation = {"kind": "flip-byte", "offset_policy": "first non-whitespace byte after skyrmion_charge_bare declaration", "xor_hex": "01"}
    elif mutation_id == "M02":
        baseline_bytes = b"fn mat3_trace() { a + b + c }\n"
        mutated_bytes = b"fn mat3_trace();\n"
        operation = {"kind": "delete-declaration-body", "declaration": "mat3_trace"}
    elif mutation_id == "M03":
        baseline_value = [0, 1, 2, 3, 4]
        mutated_value = [1, 0, 2, 3, 4]
        baseline_bytes, mutated_bytes = canonical(baseline_value), canonical(mutated_value)
        mutated["orientation_sign"] = -1
        operation = {"kind": "swap-oriented-cell-vertices", "cell_index": 0, "positions": [0, 1], "leave_expected_degree_unchanged": True}
    elif mutation_id == "M04":
        baseline_value = "R_i * transpose(R_j)"
        mutated_value = "transpose(R_i) * R_j"
        baseline_bytes, mutated_bytes = baseline_value.encode(), mutated_value.encode()
        mutated["gauge_link_expression"] = mutated_value
        operation = {"kind": "replace-expression", "from": baseline_value, "to": mutated_value}
    elif mutation_id == "M05":
        baseline_value = {"zero_rule": "exact-binary32-zero"}
        mutated_value = {"zero_rule": "absolute-tolerance", "tolerance": "1/10"}
        baseline_bytes, mutated_bytes = canonical(baseline_value), canonical(mutated_value)
        mutated["policy_mode"] = "absolute-tolerance-1/10"
        operation = {"kind": "replace-exact-zero-with-absolute-tolerance", "tolerance": "1/10"}
    elif mutation_id == "M06":
        baseline_value = [{"key": key, "value": index} for index, key in enumerate(baseline["local_record_keys"])]
        mutated_value = baseline_value[1:]
        baseline_bytes, mutated_bytes = canonical(baseline_value), canonical(mutated_value)
        mutated["local_record_keys"] = mutated["local_record_keys"][1:]
        operation = {"kind": "delete-real-planted-contribution-record", "canonical_key_index": 0, "retain_reported_total": True, "forbid_scaffold_target": True}
    elif mutation_id == "M07":
        baseline_value = {"n_nodes": 8, "src": [0, 0, 0, 0], "dst": [7, 7, 7, 7], "n_edges": 4, "row_ptr": [0, 4, 4, 4, 4, 4, 4, 4, 4], "gauge_links": ["g0", "g1", "g2", "g3"]}
        mutated_value = {"n_nodes": 8, "src": [0], "dst": [7], "n_edges": 1, "row_ptr": [0, 1, 1, 1, 1, 1, 1, 1, 1], "gauge_links": ["g0"]}
        baseline_bytes, mutated_bytes = canonical(baseline_value), canonical(mutated_value)
        mutated["raw_parallel_destinations"] = [7]
        operation = {"kind": "deduplicate-parallel-destinations", "fixture_id": "A0-L1-PARALLEL", "coherently_recompute": ["src", "dst", "row_ptr", "n_edges"]}
    elif mutation_id == "M08":
        baseline_value, mutated_value = "atan-ratio", "atan2"
        baseline_bytes, mutated_bytes = baseline_value.encode(), mutated_value.encode()
        mutated["branch_opcode"] = mutated_value
        operation = {"kind": "replace-operation", "from": "atan(numerator/denominator)", "to": "atan2(numerator,denominator)"}
    elif mutation_id == "M09":
        baseline_value = baseline["nested_payload"]
        mutated_value = [baseline_value[1], baseline_value[0], *baseline_value[2:]]
        baseline_bytes, mutated_bytes = canonical(baseline_value), canonical(mutated_value)
        mutated["nested_payload"] = mutated_value
        operation = {"kind": "swap-canonical-array-elements", "indices": [0, 1], "retain_declared_sha256": True}
    elif mutation_id == "M10":
        baseline_value, mutated_value = 1, 2
        baseline_bytes, mutated_bytes = canonical(baseline_value), canonical(mutated_value)
        mutated["certificate_result"] = mutated_value
        operation = {"kind": "increment-real-planted-certificate-result", "delta": 1, "retain_planted_trace": True, "retain_candidate_output": True, "forbid_scaffold_target": True}
    elif mutation_id == "M11":
        baseline_value = MUTATION_IDS.copy()
        mutated_value = [item for item in baseline_value if item != "M10"]
        baseline_bytes, mutated_bytes = canonical(baseline_value), canonical(mutated_value)
        mutated["invocation_authority"]["nested_invocation"]["mutation_cohort"] = mutated_value
        resign_nested_invocation(mutated)
        operation = {"kind": "remove-mutation-id", "mutation_id": "M10", "outer_supervisor_unchanged": True}
    elif mutation_id == "M12":
        baseline_value = [{"key": key, "prefix": index + 1} for index, key in enumerate(baseline["prefix_record_order"])]
        mutated_value = list(reversed(baseline_value))
        baseline_bytes, mutated_bytes = canonical(baseline_value), canonical(mutated_value)
        mutated["prefix_record_order"] = list(reversed(mutated["prefix_record_order"]))
        operation = {"kind": "reverse-real-planted-prefix-record-order", "retain_final_total": True, "preserve_complete_record_set": True, "forbid_scaffold_target": True}
    else:
        raise AssertionError(mutation_id)
    if mutation_id in {"M01", "M02", "M04", "M08"}:
        rebind_source(baseline, baseline_bytes)
        if mutation_id in {"M04", "M08"}:
            rebind_source(mutated, mutated_bytes)
        else:
            mutated["source_closure"]["payload"] = mutated_bytes
    if mutation_id == "M07":
        set_graph(
            mutated, n_nodes=8, src=[0], dst=[7], row_ptr=[0, 1, 1, 1, 1, 1, 1, 1, 1], gauge_links=["g0"],
        )
    assert baseline_bytes != mutated_bytes
    return {"operation": operation, "baseline_bytes": baseline_bytes, "mutated_bytes": mutated_bytes, "baseline_state": baseline, "mutated_state": mutated}


def token_from_observed_false(mutation_id: str, predicate: str) -> str:
    if predicate in {"P_SOURCE_CLOSURE", "P_POLICY_BINDING", "P_CONTENT_ADDRESS", "P_DEFAULT_NEGATIVE_COHORT"}:
        return "RIG_INVALID_PROVENANCE"
    return f"NEGATIVE_CAUGHT:{mutation_id}"


def p_invocation_authority(state: dict) -> bool:
    value = state["invocation_authority"]
    nested = value["nested_invocation"]
    outer = value["outer_authority"]
    return (
        value["signer_role"] == "negative-test-only"
        and value["nested_invocation_id"] == manifest_id_for_bytes(canonical(nested))
        and value["nested_invocation_test_binding"] == test_binding(b"topology-v2.6-nested-test-invocation", nested)
        and value["outer_authority_test_binding"] == test_binding(b"topology-v2.6-outer-test-authority", outer)
        and outer["immutable"] is True and outer["test_only"] is True
        and nested["launch_capability"] is False and nested["science_capability"] is False
    )


def p_no_overwrite(state: dict) -> bool:
    fact = state["no_overwrite"]
    return not fact["result_path_exists"] and fact["exclusive_create"] and fact["atomic_directory"]


def p_schema_phase(state: dict) -> bool:
    fact = state["schema_phase"]
    return fact == {"schema_valid": True, "phase": "mutation-transaction-envelope", "closed_roles": True}


def p_content_address(state: dict) -> bool:
    return sha_bytes(canonical(state["nested_payload"])) == state["nested_declared_sha256"]


def p_source_closure(state: dict) -> bool:
    fact = state["source_closure"]
    digest = sha_bytes(fact["payload"])
    return fact["declared_sha256"] == digest and fact["parent_child_id"] == "sha256:" + digest and fact["rebind_trace_complete"]


def p_toolchain_config_seeds(state: dict) -> bool:
    fact = state["toolchain_config_seeds"]
    return all(fact[f"{role}_actual"] == fact[f"{role}_declared"] for role in ("toolchain", "configuration", "seeds"))


def p_policy_binding(state: dict) -> bool:
    return state["policy_mode"] == state["expected_policy_mode"] == "exact-binary32-zero"


def p_default_negative_cohort(state: dict) -> bool:
    value = state["invocation_authority"]
    nested = value["nested_invocation"]["mutation_cohort"]
    outer = value["outer_authority"]
    return (
        nested == MUTATION_IDS and outer["mutation_cohort"] == MUTATION_IDS
        and len(outer["input_manifest_ids"]) == len(set(outer["input_manifest_ids"])) == 74
    )


def p_graph_shape(state: dict) -> bool:
    fact = state["graph"]
    graph = fact["bundle"]
    return (
        graph["n_nodes"] == len(graph["row_ptr"]) - 1
        and graph["n_edges"] == len(graph["src"]) == len(graph["dst"]) == len(graph["gauge_links"])
        and graph["row_ptr"][0] == 0 and graph["row_ptr"][-1] == graph["n_edges"]
        and all(graph["row_ptr"][index] <= graph["row_ptr"][index + 1] for index in range(graph["n_nodes"]))
        and all(0 <= endpoint < graph["n_nodes"] for endpoint in graph["src"] + graph["dst"])
        and all(
            all(graph["src"][edge] == node for edge in range(graph["row_ptr"][node], graph["row_ptr"][node + 1]))
            for node in range(graph["n_nodes"])
        )
        and fact["declared_sha256"] == sha_bytes(canonical(graph)) and fact["coherent_rebind_complete"]
    )


def p_finite_binary32_words(state: dict) -> bool:
    return all(len(word) == 8 and int(word, 16) & 0x7F800000 != 0x7F800000 for word in state["finite_binary32_words"])


def p_reverse_link_convention(state: dict) -> bool:
    fact = state["graph"]
    graph = fact["bundle"]
    expected = [f"transpose({word})" for word in graph["gauge_links"]]
    return fact["reverse_link_words"] == fact["declared_reverse_link_words"] == expected


def c_raw_multiplicity(state: dict) -> bool:
    return state["raw_parallel_destinations"] == [7, 7, 7, 7]


def c_branch_semantics(state: dict) -> bool:
    return state["branch_opcode"] == state["expected_branch_opcode"] == "atan-ratio"


def c_local_completeness(state: dict) -> bool:
    return len(state["local_record_keys"]) == len(state["expected_record_keys"]) and set(state["local_record_keys"]) == set(state["expected_record_keys"])


def c_prefix_trace(state: dict) -> bool:
    return state["prefix_record_order"] == state["expected_prefix_order"]


def s_degree_sign(state: dict) -> bool:
    return state["orientation_sign"] == state["expected_degree_sign"]


def d_certificate_replay(state: dict) -> bool:
    return state["certificate_result"] == state["certificate_replay_result"]


def s_pure_gauge_null(state: dict) -> bool:
    return state["gauge_link_expression"] == state["expected_gauge_link_expression"]


def s0_triviality_replay(state: dict) -> bool:
    fact = state["s0_triviality"]
    return fact["certificate_valid"] and fact["replay_valid"] and fact["degree"] == 0


def s0_interval_replay(state: dict) -> bool:
    fact = state["s0_interval"]
    return fact["construction_valid"] and fact["replay_valid"] and fact["lower"] <= fact["upper"]


def k0_star_contiguity_replay(state: dict) -> bool:
    fact = state["k0_contiguity"]
    return fact["certificate_valid"] and fact["replay_valid"] and fact["expected_degree"] == 0


def k0_star_chain_replay(state: dict) -> bool:
    fact = state["k0_chain"]
    return fact["certificate_valid"] and fact["replay_valid"] and fact["chain_boundary_zero"]


def p_scale_certificate(state: dict) -> bool:
    fact = state["scale_certificate"]
    return fact["valid"] and fact["instrument_resolution"] >= fact["required_resolution"]


def p_planted_positive(state: dict) -> bool:
    fact = state["planted_positive"]
    return fact["trace_valid"] and fact["expected"] == fact["observed"] == "caught"


def p_strongest_null(state: dict) -> bool:
    fact = state["strongest_null"]
    return fact["trace_valid"] and fact["expected"] == fact["observed"] == "null"


PREDICATE_EVALUATORS = {
    "P_INVOCATION_AUTHORITY": p_invocation_authority,
    "P_NO_OVERWRITE": p_no_overwrite,
    "P_SCHEMA_PHASE": p_schema_phase,
    "P_CONTENT_ADDRESS": p_content_address,
    "P_SOURCE_CLOSURE": p_source_closure,
    "P_TOOLCHAIN_CONFIG_SEEDS": p_toolchain_config_seeds,
    "P_POLICY_BINDING": p_policy_binding,
    "P_DEFAULT_NEGATIVE_COHORT": p_default_negative_cohort,
    "P_GRAPH_SHAPE": p_graph_shape,
    "P_FINITE_BINARY32_WORDS": p_finite_binary32_words,
    "P_REVERSE_LINK_CONVENTION": p_reverse_link_convention,
    "C_RAW_MULTIPLICITY": c_raw_multiplicity,
    "C_BRANCH_SEMANTICS": c_branch_semantics,
    "C_LOCAL_COMPLETENESS": c_local_completeness,
    "C_PREFIX_TRACE": c_prefix_trace,
    "S_DEGREE_SIGN": s_degree_sign,
    "D_CERTIFICATE_REPLAY": d_certificate_replay,
    "S_PURE_GAUGE_NULL": s_pure_gauge_null,
    "S0_TRIVIALITY_REPLAY": s0_triviality_replay,
    "S0_INTERVAL_REPLAY": s0_interval_replay,
    "K0_STAR_CONTIGUITY_REPLAY": k0_star_contiguity_replay,
    "K0_STAR_CHAIN_REPLAY": k0_star_chain_replay,
    "P_SCALE_CERTIFICATE": p_scale_certificate,
    "P_PLANTED_POSITIVE": p_planted_positive,
    "P_STRONGEST_NULL": p_strongest_null,
}


def evaluate_predicates(state: dict) -> dict[str, bool]:
    assert list(PREDICATE_EVALUATORS) == PREDICATES
    return {predicate: bool(PREDICATE_EVALUATORS[predicate](state)) for predicate in PREDICATES}


def tamper_exact_predicate(predicate: str, input_manifest_ids: list[str] | None = None) -> dict:
    state = baseline_probe_state(input_manifest_ids)
    if predicate == "P_INVOCATION_AUTHORITY":
        state["invocation_authority"]["nested_invocation_test_binding"] = sha_bytes(b"tampered")
    elif predicate == "P_NO_OVERWRITE":
        state["no_overwrite"]["result_path_exists"] = True
    elif predicate == "P_SCHEMA_PHASE":
        state["schema_phase"]["closed_roles"] = False
    elif predicate == "P_CONTENT_ADDRESS":
        state["nested_payload"].append(44)
    elif predicate == "P_SOURCE_CLOSURE":
        state["source_closure"]["payload"] += b"-tampered"
    elif predicate == "P_TOOLCHAIN_CONFIG_SEEDS":
        state["toolchain_config_seeds"]["toolchain_actual"] = sha_bytes(b"tampered-toolchain")
    elif predicate == "P_POLICY_BINDING":
        state["policy_mode"] = "absolute-tolerance"
    elif predicate == "P_DEFAULT_NEGATIVE_COHORT":
        state["invocation_authority"]["nested_invocation"]["mutation_cohort"] = MUTATION_IDS[:-1]
        resign_nested_invocation(state)
    elif predicate == "P_GRAPH_SHAPE":
        state["graph"]["bundle"]["row_ptr"][-1] = 3
    elif predicate == "P_FINITE_BINARY32_WORDS":
        state["finite_binary32_words"][0] = "7fc00000"
    elif predicate == "P_REVERSE_LINK_CONVENTION":
        state["graph"]["reverse_link_words"][0] = "not-a-transpose"
    elif predicate == "C_RAW_MULTIPLICITY":
        set_graph(state, n_nodes=8, src=[0], dst=[7], row_ptr=[0, 1, 1, 1, 1, 1, 1, 1, 1], gauge_links=["g0"])
    elif predicate == "C_BRANCH_SEMANTICS":
        state["branch_opcode"] = "atan2"
    elif predicate == "C_LOCAL_COMPLETENESS":
        state["local_record_keys"].pop()
    elif predicate == "C_PREFIX_TRACE":
        state["prefix_record_order"].reverse()
    elif predicate == "S_DEGREE_SIGN":
        state["orientation_sign"] = -1
    elif predicate == "D_CERTIFICATE_REPLAY":
        state["certificate_result"] += 1
    elif predicate == "S_PURE_GAUGE_NULL":
        state["gauge_link_expression"] = "transpose(R_i) * R_j"
    elif predicate == "S0_TRIVIALITY_REPLAY":
        state["s0_triviality"]["replay_valid"] = False
    elif predicate == "S0_INTERVAL_REPLAY":
        state["s0_interval"]["lower"], state["s0_interval"]["upper"] = 2, 1
    elif predicate == "K0_STAR_CONTIGUITY_REPLAY":
        state["k0_contiguity"]["replay_valid"] = False
    elif predicate == "K0_STAR_CHAIN_REPLAY":
        state["k0_chain"]["chain_boundary_zero"] = False
    elif predicate == "P_SCALE_CERTIFICATE":
        state["scale_certificate"]["instrument_resolution"] = 23
    elif predicate == "P_PLANTED_POSITIVE":
        state["planted_positive"]["observed"] = "missed"
    elif predicate == "P_STRONGEST_NULL":
        state["strongest_null"]["observed"] = "non-null"
    else:
        raise AssertionError(predicate)
    return state


def replay_from_evaluation(evaluation: dict[str, bool], applicability_sha: str) -> list[dict]:
    false_positions = [index for index, predicate in enumerate(PREDICATES) if not evaluation[predicate]]
    assert false_positions
    stop = false_positions[0]
    rows = []
    for index, predicate in enumerate(PREDICATES):
        if index < stop:
            status, mutated_pass, evaluated = "PASS", True, True
        elif index == stop:
            status, mutated_pass, evaluated = "FIRST_FALSE", False, True
        else:
            status, mutated_pass, evaluated = "NOT_REACHED_AFTER_FIRST_FALSE", False, False
        rows.append({
            "order": index + 1,
            "predicate": predicate,
            "applicability_source_sha256": applicability_sha,
            "status": status,
            "baseline_pass": True,
            "mutated_pass": mutated_pass,
            "evaluated": evaluated,
        })
    return rows


def mutation_envelope(mutation_id: str, input_ids: list[str]) -> dict:
    probe = construct_probe(mutation_id, input_ids)
    evaluation = evaluate_predicates(probe["mutated_state"])
    assert len(input_ids) == len(set(input_ids)) == 74
    supervisor_value = {"mutation_ids": MUTATION_IDS, "input_manifest_ids": input_ids, "immutable": True}
    supervisor_artifact = artifact("immutable-supervisor", payload=canonical(supervisor_value))
    applicability_value = {
        "version": "v2.6",
        "mutation_id": mutation_id,
        "source": "frozen-negative-contract",
        "predicate_records": [
            {"order": index + 1, "predicate": predicate, "applicable": True, "na_reason": None}
            for index, predicate in enumerate(PREDICATES)
        ],
    }
    applicability_artifact = artifact(f"frozen-applicability-v2.6-{mutation_id}", payload=canonical(applicability_value))
    baseline_policy = artifact("baseline-policy")
    mutated_policy = artifact("mutated-policy-M05" if mutation_id == "M05" else "rebound-policy")
    baseline_leaf = {"role": "leaf", "artifact_sha256": sha_bytes(probe["baseline_bytes"])}
    mutated_leaf = {"role": "leaf", "artifact_sha256": sha_bytes(probe["mutated_bytes"])}
    baseline_leaf_bytes, mutated_leaf_bytes = canonical(baseline_leaf), canonical(mutated_leaf)
    baseline_leaf_id, mutated_leaf_id = manifest_id_for_bytes(baseline_leaf_bytes), manifest_id_for_bytes(mutated_leaf_bytes)
    baseline_parent = {"role": "containing-manifest", "child_id": baseline_leaf_id, "mutation_id": mutation_id}
    mutated_parent = {"role": "containing-manifest", "child_id": mutated_leaf_id, "mutation_id": mutation_id}
    baseline_parent_bytes, mutated_parent_bytes = canonical(baseline_parent), canonical(mutated_parent)
    baseline_parent_id, mutated_parent_id = manifest_id_for_bytes(baseline_parent_bytes), manifest_id_for_bytes(mutated_parent_bytes)
    baseline_invocation = {"role": "test-invocation", "child_id": baseline_parent_id, "supervisor_sha256": supervisor_artifact["sha256"]}
    mutated_invocation = {"role": "test-invocation", "child_id": mutated_parent_id, "supervisor_sha256": supervisor_artifact["sha256"]}
    baseline_invocation_bytes, mutated_invocation_bytes = canonical(baseline_invocation), canonical(mutated_invocation)
    baseline_id, mutated_id = manifest_id_for_bytes(baseline_invocation_bytes), manifest_id_for_bytes(mutated_invocation_bytes)
    rebind_nodes = [
        {"order": 1, "role": "leaf", "baseline_preimage": artifact(f"{mutation_id}-leaf-baseline-preimage", payload=baseline_leaf_bytes), "mutated_preimage": artifact(f"{mutation_id}-leaf-mutated-preimage", payload=mutated_leaf_bytes), "baseline_id": baseline_leaf_id, "mutated_id": mutated_leaf_id, "consumes_prior_mutated_id": None, "reason": "changed leaf bytes"},
        {"order": 2, "role": "containing-manifest", "baseline_preimage": artifact(f"{mutation_id}-parent-baseline-preimage", payload=baseline_parent_bytes), "mutated_preimage": artifact(f"{mutation_id}-parent-mutated-preimage", payload=mutated_parent_bytes), "baseline_id": baseline_parent_id, "mutated_id": mutated_parent_id, "consumes_prior_mutated_id": mutated_leaf_id, "reason": "parent consumes rebound leaf"},
        {"order": 3, "role": "test-invocation", "baseline_preimage": artifact(f"{mutation_id}-invocation-baseline-preimage", payload=baseline_invocation_bytes), "mutated_preimage": artifact(f"{mutation_id}-invocation-mutated-preimage", payload=mutated_invocation_bytes), "baseline_id": baseline_id, "mutated_id": mutated_id, "consumes_prior_mutated_id": mutated_parent_id, "reason": "test invocation consumes rebound parent"},
    ]
    core = {
        "mutation_id": mutation_id,
        "supervisor_sha256": supervisor_artifact["sha256"],
        "baseline_manifest_id": baseline_id,
        "mutated_manifest_id": mutated_id,
        "baseline_policy_sha256": baseline_policy["sha256"],
        "mutated_policy_sha256": mutated_policy["sha256"],
        "candidate_commit": ZERO_COMMIT,
    }
    core_id = "sha256:" + sha_bytes(b"mutation-core-v2.6\x00" + canonical(core))
    authority_event_id = "20260718T000000Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-decision-000000000000"
    signer_identity = artifact("negative-test-signer")
    signed_preimage = {
        "domain_separator": DOMAIN_SIG,
        "transaction_core_id": core_id,
        "supervisor_sha256": supervisor_artifact["sha256"],
        "baseline_manifest_id": baseline_id,
        "mutated_manifest_id": mutated_id,
        "baseline_policy_sha256": baseline_policy["sha256"],
        "mutated_policy_sha256": mutated_policy["sha256"],
        "candidate_commit": ZERO_COMMIT,
        "test_signer_identity_sha256": signer_identity["sha256"],
        "authority_event_id": authority_event_id,
        "permitted_mutation_id": mutation_id,
        "capability": "test-only-negative-harness-rebind",
        "launch_capability": False,
        "scientific_capability": False,
        "final_result_capability": False,
    }
    signature_binding = {
        "algorithm": "sha256-domain-separated-test-binding-v2.6-not-a-cryptographic-signature",
        "signer_identity_sha256": signer_identity["sha256"],
        "signed_preimage_sha256": sha_bytes(canonical(signed_preimage)),
    }
    signature_binding["binding_sha256"] = sha_bytes(
        b"foundation:topology:negative-test-binding:v2.6\x00" + canonical(signature_binding)
    )
    baseline_bytes = artifact(f"{mutation_id}-baseline-bytes", "opaque-test-bytes", payload=probe["baseline_bytes"])
    mutated_bytes = artifact(f"{mutation_id}-mutated-bytes", "opaque-test-bytes", payload=probe["mutated_bytes"])
    envelope = {
        "schema_version": "phy-topology-instrument-manifest-v2.6",
        "manifest_phase": "mutation-transaction-envelope",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "design_only": False,
        "execution_authorized": False,
        "evidence_class": "test-only-negative-transaction",
        "transaction_id": mid("temporary"),
        "transaction_core_id": core_id,
        "domain_separator": DOMAIN_TX,
        "mutation_id": mutation_id,
        "supervisor": {
            "supervisor_manifest": supervisor_artifact,
            "mutation_ids": MUTATION_IDS,
            "input_manifest_ids": input_ids,
            "probe_mutation_id": mutation_id,
            "probe_may_mutate_supervisor": False,
            "isolation_policy": "immutable-outer-supervisor-launches-one-addressed-probe-then-replays-all-predicates",
        },
        "baseline_manifest_id": baseline_id,
        "mutated_manifest_id": mutated_id,
        "deliberate_changes": [{
            "role": f"{mutation_id}-target",
            "operation": probe["operation"],
            "baseline_bytes": baseline_bytes,
            "baseline_sha256": baseline_bytes["sha256"],
            "mutated_bytes": mutated_bytes,
            "mutated_sha256": mutated_bytes["sha256"],
            "address_recomputed": True,
        }],
        "bottom_up_rebinding": rebind_nodes,
        "mutation_authority": {
            "capability": "test-only-negative-harness-rebind",
            "authority_event": authority_event_id,
            "test_signer_identity": signer_identity,
            "signed_preimage": signed_preimage,
            "signature_algorithm": "sha256-domain-separated-test-binding-v2.6-not-a-cryptographic-signature",
            "signature": artifact(f"{mutation_id}-signature", "synthetic-design-test-binding", payload=canonical(signature_binding)),
            "science_authority_inherited": False,
            "launch_capability": False,
            "scientific_capability": False,
            "final_result_capability": False,
            "permitted_mutation_id": mutation_id,
        },
        "policy_binding": {
            "baseline_policy": baseline_policy,
            "mutated_policy": mutated_policy,
            "policy_delta_intent": "deliberate-M05-policy-binding-negative" if mutation_id == "M05" else "none-rebound",
            "baseline_science_policy_reused": False,
        },
        "ordered_predicate_replay": replay_from_evaluation(evaluation, applicability_artifact["sha256"]),
        "applicability_matrix": applicability_artifact,
        "applicability_frozen": True,
        "intentionally_stale_fields": STALE.get(mutation_id, []),
        "expected_first_false": next(predicate for predicate in PREDICATES if not evaluation[predicate]),
        "outcome_token": token_from_observed_false(mutation_id, next(predicate for predicate in PREDICATES if not evaluation[predicate])),
        "forbidden_science_use": True,
    }
    unsigned = copy.deepcopy(envelope)
    del unsigned["transaction_id"]
    envelope["transaction_id"] = "sha256:" + sha_bytes(DOMAIN_TX.encode() + b"\x00" + canonical(unsigned))
    return envelope


class DataflowViolation(AssertionError):
    def __init__(self, code: str):
        super().__init__(code)
        self.code = code


def df_require(condition: bool, code: str) -> None:
    if not condition:
        raise DataflowViolation(code)


def source_operation_graph_value() -> dict:
    return {
        "format_version": "source-operation-template-graph-v2.6",
        "authority": {
            "source_manifest_sha256": SOURCE_MANIFEST_SHA256,
            "topology_source_sha256": TOPOLOGY_SOURCE_SHA256,
            "frame_source_sha256": FRAME_SOURCE_SHA256,
        },
        "templates": [
            {"template_id": "T01-DRESSED-LEFT-MATMUL", "callsite": "TOPOLOGY-DRESSED-EDGE-287-289", "implementation": "FRAME-MAT3-MUL-47-56", "rounded_ops_per_instance": 45},
            {"template_id": "T02-DRESSED-RIGHT-MATMUL", "callsite": "TOPOLOGY-DRESSED-EDGE-287-289", "implementation": "FRAME-MAT3-MUL-47-56", "rounded_ops_per_instance": 45},
            {"template_id": "T03-PAIR-MATMUL", "callsite": "TOPOLOGY-PAIR-315-325", "implementation": "FRAME-MAT3-MUL-47-56", "rounded_ops_per_instance": 45},
            {"template_id": "T04-TRACE-A", "callsite": "TOPOLOGY-PAIR-315-325", "implementation": "FRAME-MAT3-TRACE-68-70", "rounded_ops_per_instance": 2},
            {"template_id": "T05-TRACE-B", "callsite": "TOPOLOGY-PAIR-315-325", "implementation": "FRAME-MAT3-TRACE-68-70", "rounded_ops_per_instance": 2},
            {"template_id": "T06-TRACE-AB", "callsite": "TOPOLOGY-PAIR-315-325", "implementation": "FRAME-MAT3-TRACE-68-70", "rounded_ops_per_instance": 2},
            {"template_id": "T07-NUMERATOR", "callsite": "TOPOLOGY-PAIR-315-325", "rounded_ops_per_instance": 5},
            {"template_id": "T08-DENOMINATOR", "callsite": "TOPOLOGY-PAIR-315-325", "rounded_ops_per_instance": 3},
            {"template_id": "T09-BRANCH-DIVIDE", "callsite": "TOPOLOGY-PAIR-315-325", "rounded_ops_per_taken_branch": 1},
            {"template_id": "T10-BRANCH-ATAN", "callsite": "TOPOLOGY-PAIR-315-325", "rounded_ops_per_taken_branch": 1},
            {"template_id": "T11-PREFIX-ADD", "callsite": "TOPOLOGY-PREFIX-325", "rounded_ops_per_taken_branch": 1},
            {"template_id": "T12-NORMALIZATION-MUL", "callsite": "TOPOLOGY-NORMALIZE-331", "rounded_ops_per_result": 1},
            {"template_id": "T13-NORMALIZATION-DIV", "callsite": "TOPOLOGY-NORMALIZE-331", "rounded_ops_per_result": 1},
        ],
        "matrix_entry_order": ["mul-k0", "mul-k1", "add-k01", "mul-k2", "add-k012"],
        "trace_order": ["add-diagonal-01", "add-diagonal-012"],
        "numerator_order": ["mul-traces", "sub-from-trace-ab", "add-trace-a", "add-trace-b", "sub-one"],
        "denominator_order": ["add-one-trace-a", "add-trace-b", "add-trace-ab"],
        "conditional_taken_suffix": ["divide", "atan", "q-total-prefix-add"],
        "operand_kinds": ["fixture-input", "frozen-constant", "operation-result"],
        "dataflow_law": "producer index strictly lower; exact producer entry/result binding; same carrier and same branch where frozen; terminal selected word is the consumer word",
        "nonrounded_exclusions": [
            "mat3-transpose-index-permutation",
            "array-indexing-and-raw-edge-loop-control",
            "denominator-abs-sign-bit-clear",
            "strict-cutoff-word-comparison",
            "numeric-constants-as-stored-binary32-words",
            "false-branch-unchanged-prefix-copy",
            "serialization-and-site-grouping",
        ],
        "site_grouping_semantics": "non-arithmetic grouping of source-normative contribution records; no per-site sum or normalization is added",
    }


def input_manifest_value(input_manifest_id: str) -> dict:
    item = INPUT_ARTIFACTS_BY_ID[input_manifest_id]
    value = json.loads(resolve(item))
    assert value["manifest_id"] == input_manifest_id
    return value


def expected_branch_facts_value(input_manifest_id: str) -> dict:
    manifest = input_manifest_value(input_manifest_id)
    current = manifest["current_input"]
    graph = {
        "n_nodes": current["n_nodes"],
        "src": json.loads(resolve(current["src"])),
        "dst": json.loads(resolve(current["dst"])),
        "row_ptr": json.loads(resolve(current["row_ptr"])),
        "raw_edge_order": list(range(current["n_edges"])),
    }
    assert graph == {
        "n_nodes": 2,
        "src": [0, 0, 0],
        "dst": [1, 1, 1],
        "row_ptr": [0, 3, 3],
        "raw_edge_order": [0, 1, 2],
    }
    pairs = [
        ("s000:a000:b001:e000:e001", True),
        ("s000:a000:b002:e000:e002", False),
        ("s000:a001:b002:e001:e002", True),
    ]
    return {
        "format_version": "verified-branch-facts-v2.6-design-synthetic",
        "design_only": True,
        "input_manifest_id": input_manifest_id,
        "graph": graph,
        "pairs": [
            {
                "pair_key": key,
                "denominator_operation_id": f"op:pair:{key}:den:add-trab",
                "denominator_word": "3f800000" if taken else "00000000",
                "absolute_word": "3f800000" if taken else "00000000",
                "cutoff_word": "322bcc77",
                "strict_comparison": "greater-than" if taken else "less-than-or-equal",
                "branch_taken": taken,
                "false_branch_prefix_action": None if taken else "exact-unchanged-prefix-copy-no-rounded-operation",
            }
            for key, taken in pairs
        ],
        "verification_boundary": "Synthetic branch words are design plumbing only; a future independent implementation must derive them from terminal denominator outputs before schedule expansion.",
    }


def fixture_word_authority_value(input_manifest_id: str) -> dict:
    manifest = input_manifest_value(input_manifest_id)
    current = manifest["current_input"]
    assert manifest["control_id"] == "S0-SMOOTH-PERIODIC-RZ"
    assert current["mode"] == "gauge-dressed-normative"
    frame_value = json.loads(resolve(current["frames"]))
    gauge_value = json.loads(resolve(current["gauge_links"]))
    words: list[dict] = []
    for site, matrix in enumerate(frame_value["matrices"]):
        for word_index, word in enumerate(matrix["words"]):
            row, column = divmod(word_index, 3)
            words.append({
                "binding_key": f"fixture:frame:s{site:03d}:r{row}:c{column}",
                "artifact_role": "frames",
                "artifact_path": current["frames"]["path"],
                "artifact_sha256": current["frames"]["sha256"],
                "artifact_bytes": current["frames"]["bytes"],
                "source_pointer": f"/matrices/{site}/words/{word_index}",
                "source_location": f"topology.rs:287:frames[{site}][{word_index}]",
                "f32_word": word,
            })
    for edge, matrix in enumerate(gauge_value["matrices"]):
        for word_index, word in enumerate(matrix["words"]):
            row, column = divmod(word_index, 3)
            words.append({
                "binding_key": f"fixture:gauge:e{edge:03d}:r{row}:c{column}",
                "artifact_role": "gauge-links",
                "artifact_path": current["gauge_links"]["path"],
                "artifact_sha256": current["gauge_links"]["sha256"],
                "artifact_bytes": current["gauge_links"]["bytes"],
                "source_pointer": f"/matrices/{edge}/words/{word_index}",
                "source_location": f"topology.rs:288:gauge[{edge}][{word_index}]",
                "f32_word": word,
            })
    return {
        "format_version": "fixture-word-authority-v2.6-design-only",
        "design_only": True,
        "input_manifest_id": input_manifest_id,
        "input_manifest_artifact": INPUT_ARTIFACTS_BY_ID[input_manifest_id],
        "graph_artifacts": {key: current[key] for key in ("src", "dst", "row_ptr")},
        "graph_values": {
            "src": json.loads(resolve(current["src"])),
            "dst": json.loads(resolve(current["dst"])),
            "row_ptr": json.loads(resolve(current["row_ptr"])),
        },
        "words": words,
    }


def constant_authority_value() -> dict:
    return {
        "format_version": "frozen-constant-authority-v2.6",
        "source_manifest_sha256": SOURCE_MANIFEST_SHA256,
        "constants": [
            {"constant_id": "q-total-positive-zero", "binding_key": "constant:q-total-positive-zero", "source_anchor_id": "TOPOLOGY-QTOTAL-300", "source_location": "topology.rs:300:0.0f32", "f32_word": "00000000"},
            {"constant_id": "one", "binding_key": "constant:one", "source_anchor_id": "TOPOLOGY-PAIR-321-322", "source_location": "topology.rs:321-322:1.0f32", "f32_word": "3f800000"},
            {"constant_id": "four", "binding_key": "constant:four", "source_anchor_id": "TOPOLOGY-NORMALIZE-331", "source_location": "topology.rs:331:4.0f32", "f32_word": "40800000"},
            {"constant_id": "pi", "binding_key": "constant:pi", "source_anchor_id": "FRAME-F32-PI", "source_location": "std::f32::consts::PI used at topology.rs:331", "f32_word": "40490fdb"},
        ],
    }


def authority_artifacts(input_manifest_id: str) -> tuple[dict, dict]:
    fixture = artifact(
        f"authorities/v2.6/{input_manifest_id.removeprefix('sha256:')}-fixture-words.json",
        payload=canonical(fixture_word_authority_value(input_manifest_id)),
    )
    constants = artifact(
        "authorities/v2.6/frozen-constants.json",
        payload=canonical(constant_authority_value()),
    )
    return fixture, constants


def lookup_authority_word(authority: dict, binding_key: str, collection: str) -> dict:
    value = json.loads(resolve(authority))
    matches = [item for item in value[collection] if item["binding_key"] == binding_key]
    assert len(matches) == 1
    return matches[0]


def fixture_operand(authority: dict, binding_key: str, access_semantics: str) -> dict:
    word = lookup_authority_word(authority, binding_key, "words")
    return {
        "kind": "fixture-input",
        "binding_key": binding_key,
        "input_manifest_id": json.loads(resolve(authority))["input_manifest_id"],
        "authority_path": authority["path"],
        "authority_sha256": authority["sha256"],
        "authority_bytes": authority["bytes"],
        "artifact_path": word["artifact_path"],
        "artifact_sha256": word["artifact_sha256"],
        "artifact_bytes": word["artifact_bytes"],
        "source_pointer": word["source_pointer"],
        "source_location": word["source_location"],
        "access_semantics": access_semantics,
        "f32_word": word["f32_word"],
    }


def constant_operand(authority: dict, constant_id: str) -> dict:
    value = json.loads(resolve(authority))
    matches = [item for item in value["constants"] if item["constant_id"] == constant_id]
    assert len(matches) == 1
    constant = matches[0]
    return {
        "kind": "frozen-constant",
        "binding_key": constant["binding_key"],
        "authority_path": authority["path"],
        "authority_sha256": authority["sha256"],
        "authority_bytes": authority["bytes"],
        "constant_id": constant_id,
        "source_anchor_id": constant["source_anchor_id"],
        "source_location": constant["source_location"],
        "f32_word": constant["f32_word"],
    }


def derive_source_operation_schedule(
    input_manifest_id: str,
    branch_facts: dict,
    *,
    require_independent_branch_facts: bool = True,
) -> dict:
    observed_branch_facts = json.loads(resolve(branch_facts))
    if require_independent_branch_facts:
        df_require(
            observed_branch_facts == expected_branch_facts_value(input_manifest_id),
            "EXPECTED_BRANCH_FACTS_MISMATCH",
        )
    fixture_authority, constant_authority = authority_artifacts(input_manifest_id)
    entries: list[dict] = []
    entries_by_id: dict[str, dict] = {}
    branch_copy_specs: list[dict] = []
    carrier_scope = f"current-carrier:{input_manifest_id}"

    def result_operand(
        operation_id: str,
        consumer_branch_scope_id: str,
        scope_rule: str,
        through_copy_specs: list[str] | None = None,
    ) -> dict:
        producer = entries_by_id[operation_id]
        return {
            "kind": "operation-result",
            "binding_key": producer["result_binding"],
            "producer_operation_id": operation_id,
            "producer_operation_index": producer["operation_index"],
            "producer_schedule_entry_sha256": producer["entry_sha256"],
            "producer_result_binding": producer["result_binding"],
            "producer_carrier_scope_id": producer["carrier_scope_id"],
            "producer_branch_scope_id": producer["branch_scope_id"],
            "consumer_carrier_scope_id": carrier_scope,
            "consumer_branch_scope_id": consumer_branch_scope_id,
            "scope_rule": scope_rule,
            "source_location": f"{producer['source_anchor_id']}:{producer['result_binding']}",
            "through_branch_copy_spec_ids": list(through_copy_specs or []),
        }

    def append_operation(
        operation_id: str,
        opcode: str,
        template_id: str,
        source_anchor_id: str,
        operands: list[dict],
        result_binding: str,
        branch_scope_id: str,
        branch_guard: str | None = None,
    ) -> str:
        ordered = []
        for ordinal, operand in enumerate(operands):
            item = copy.deepcopy(operand)
            item["ordinal"] = ordinal
            ordered.append(item)
        core = {
            "operation_index": len(entries),
            "operation_id": operation_id,
            "opcode": opcode,
            "template_id": template_id,
            "source_anchor_id": source_anchor_id,
            "carrier_scope_id": carrier_scope,
            "branch_scope_id": branch_scope_id,
            "ordered_operands": ordered,
            "result_binding": result_binding,
            "branch_guard": branch_guard,
        }
        core["entry_sha256"] = sha_bytes(
            SCHEDULE_DOMAIN.encode() + b"\x00entry\x00" + canonical(core)
        )
        entries.append(core)
        entries_by_id[operation_id] = core
        return operation_id

    def fixture_matrix(role: str, index: int, *, transposed: bool = False) -> dict[tuple[int, int], dict]:
        cells = {}
        for row in range(3):
            for column in range(3):
                source_row, source_column = (column, row) if transposed else (row, column)
                binding = (
                    f"fixture:frame:s{index:03d}:r{source_row}:c{source_column}"
                    if role == "frame" else
                    f"fixture:gauge:e{index:03d}:r{source_row}:c{source_column}"
                )
                access = (
                    f"transpose-exact-output-r{row}-c{column}-from-source-r{source_row}-c{source_column}"
                    if transposed else
                    f"row-major-direct-r{row}-c{column}"
                )
                cells[(row, column)] = fixture_operand(fixture_authority, binding, access)
        return cells

    def operation_matrix(operation_ids: dict[tuple[int, int], str], consumer_scope: str, scope_rule: str) -> dict[tuple[int, int], dict]:
        return {
            cell: result_operand(operation_id, consumer_scope, scope_rule)
            for cell, operation_id in operation_ids.items()
        }

    def matrix_multiply(
        instance: str,
        template_id: str,
        left: dict[tuple[int, int], dict],
        right: dict[tuple[int, int], dict],
        out: str,
        branch_scope_id: str,
    ) -> dict[tuple[int, int], str]:
        output_operations = {}
        for row in range(3):
            for column in range(3):
                prefix = f"{instance}:r{row}:c{column}"
                mul0 = append_operation(
                    f"op:{prefix}:mul0", "f32-mul", template_id, "FRAME-MAT3-MUL-47-56",
                    [left[(row, 0)], right[(0, column)]],
                    f"{out}:r{row}:c{column}:m0", branch_scope_id,
                )
                mul1 = append_operation(
                    f"op:{prefix}:mul1", "f32-mul", template_id, "FRAME-MAT3-MUL-47-56",
                    [left[(row, 1)], right[(1, column)]],
                    f"{out}:r{row}:c{column}:m1", branch_scope_id,
                )
                add01 = append_operation(
                    f"op:{prefix}:add01", "f32-add", template_id, "FRAME-MAT3-MUL-47-56",
                    [result_operand(mul0, branch_scope_id, "same-branch"), result_operand(mul1, branch_scope_id, "same-branch")],
                    f"{out}:r{row}:c{column}:s01", branch_scope_id,
                )
                mul2 = append_operation(
                    f"op:{prefix}:mul2", "f32-mul", template_id, "FRAME-MAT3-MUL-47-56",
                    [left[(row, 2)], right[(2, column)]],
                    f"{out}:r{row}:c{column}:m2", branch_scope_id,
                )
                output_operations[(row, column)] = append_operation(
                    f"op:{prefix}:add012", "f32-add", template_id, "FRAME-MAT3-MUL-47-56",
                    [result_operand(add01, branch_scope_id, "same-branch"), result_operand(mul2, branch_scope_id, "same-branch")],
                    f"{out}:r{row}:c{column}", branch_scope_id,
                )
        return output_operations

    def trace(prefix: str, template_id: str, matrix: dict[tuple[int, int], str], branch_scope_id: str) -> str:
        add01 = append_operation(
            f"op:{prefix}:add01", "f32-add", template_id, "FRAME-MAT3-TRACE-68-70",
            [result_operand(matrix[(0, 0)], branch_scope_id, "same-carrier"), result_operand(matrix[(1, 1)], branch_scope_id, "same-carrier")],
            f"{prefix}:s01", branch_scope_id,
        )
        return append_operation(
            f"op:{prefix}:add012", "f32-add", template_id, "FRAME-MAT3-TRACE-68-70",
            [result_operand(add01, branch_scope_id, "same-branch"), result_operand(matrix[(2, 2)], branch_scope_id, "same-carrier")],
            f"{prefix}:value", branch_scope_id,
        )

    graph = observed_branch_facts["graph"]
    dressed_matrices: dict[int, dict[tuple[int, int], str]] = {}
    for edge, (src, dst) in enumerate(zip(graph["src"], graph["dst"])):
        edge_key = f"edge:e{edge:03d}"
        edge_scope = edge_key
        left = matrix_multiply(
            f"{edge_key}:dress-left", "T01-DRESSED-LEFT-MATMUL",
            fixture_matrix("frame", src, transposed=True), fixture_matrix("gauge", edge),
            f"tmp:{edge_key}:left", edge_scope,
        )
        dressed_matrices[edge] = matrix_multiply(
            f"{edge_key}:dress-right", "T02-DRESSED-RIGHT-MATMUL",
            operation_matrix(left, edge_scope, "same-branch"), fixture_matrix("frame", dst),
            f"edge:{edge_key}:dressed", edge_scope,
        )

    prefix_operation_id: str | None = None
    prefix_copy_spec_ids: list[str] = []

    def current_prefix_operand(consumer_scope: str) -> dict:
        if prefix_operation_id is None:
            return constant_operand(constant_authority, "q-total-positive-zero")
        return result_operand(prefix_operation_id, consumer_scope, "same-carrier", prefix_copy_spec_ids)

    for branch_fact in observed_branch_facts["pairs"]:
        pair_key = branch_fact["pair_key"]
        edge_a = int(pair_key.split(":e", 1)[1].split(":e", 1)[0])
        edge_b = int(pair_key.rsplit(":e", 1)[1])
        pair_prefix = f"pair:{pair_key}"
        pair_scope = pair_prefix
        pair_matrix = matrix_multiply(
            f"{pair_prefix}:matrix", "T03-PAIR-MATMUL",
            operation_matrix(dressed_matrices[edge_a], pair_scope, "same-carrier"),
            operation_matrix(dressed_matrices[edge_b], pair_scope, "same-carrier"),
            f"tmp:{pair_prefix}:ab", pair_scope,
        )
        tr_a = trace(f"{pair_prefix}:trace-a", "T04-TRACE-A", dressed_matrices[edge_a], pair_scope)
        tr_b = trace(f"{pair_prefix}:trace-b", "T05-TRACE-B", dressed_matrices[edge_b], pair_scope)
        tr_ab = trace(f"{pair_prefix}:trace-ab", "T06-TRACE-AB", pair_matrix, pair_scope)
        n0 = append_operation(
            f"op:{pair_prefix}:num:mul-traces", "f32-mul", "T07-NUMERATOR", "TOPOLOGY-PAIR-315-325",
            [result_operand(tr_a, pair_scope, "same-branch"), result_operand(tr_b, pair_scope, "same-branch")],
            f"{pair_prefix}:num:p0", pair_scope,
        )
        n1 = append_operation(
            f"op:{pair_prefix}:num:sub-from-trab", "f32-sub", "T07-NUMERATOR", "TOPOLOGY-PAIR-315-325",
            [result_operand(tr_ab, pair_scope, "same-branch"), result_operand(n0, pair_scope, "same-branch")],
            f"{pair_prefix}:num:p1", pair_scope,
        )
        n2 = append_operation(
            f"op:{pair_prefix}:num:add-tra", "f32-add", "T07-NUMERATOR", "TOPOLOGY-PAIR-315-325",
            [result_operand(n1, pair_scope, "same-branch"), result_operand(tr_a, pair_scope, "same-branch")],
            f"{pair_prefix}:num:p2", pair_scope,
        )
        n3 = append_operation(
            f"op:{pair_prefix}:num:add-trb", "f32-add", "T07-NUMERATOR", "TOPOLOGY-PAIR-315-325",
            [result_operand(n2, pair_scope, "same-branch"), result_operand(tr_b, pair_scope, "same-branch")],
            f"{pair_prefix}:num:p3", pair_scope,
        )
        numerator = append_operation(
            f"op:{pair_prefix}:num:sub-one", "f32-sub", "T07-NUMERATOR", "TOPOLOGY-PAIR-315-325",
            [result_operand(n3, pair_scope, "same-branch"), constant_operand(constant_authority, "one")],
            f"{pair_prefix}:numerator", pair_scope,
        )
        d0 = append_operation(
            f"op:{pair_prefix}:den:add-one-tra", "f32-add", "T08-DENOMINATOR", "TOPOLOGY-PAIR-315-325",
            [constant_operand(constant_authority, "one"), result_operand(tr_a, pair_scope, "same-branch")],
            f"{pair_prefix}:den:d0", pair_scope,
        )
        d1 = append_operation(
            f"op:{pair_prefix}:den:add-trb", "f32-add", "T08-DENOMINATOR", "TOPOLOGY-PAIR-315-325",
            [result_operand(d0, pair_scope, "same-branch"), result_operand(tr_b, pair_scope, "same-branch")],
            f"{pair_prefix}:den:d1", pair_scope,
        )
        denominator = append_operation(
            f"op:{pair_prefix}:den:add-trab", "f32-add", "T08-DENOMINATOR", "TOPOLOGY-PAIR-315-325",
            [result_operand(d1, pair_scope, "same-branch"), result_operand(tr_ab, pair_scope, "same-branch")],
            f"{pair_prefix}:denominator", pair_scope,
        )
        assert denominator == branch_fact["denominator_operation_id"]
        if branch_fact["branch_taken"]:
            guard = f"branch:{pair_key}:taken"
            ratio = append_operation(
                f"op:{pair_prefix}:ratio:div", "f32-div", "T09-BRANCH-DIVIDE", "TOPOLOGY-PAIR-315-325",
                [result_operand(numerator, pair_scope, "same-branch"), result_operand(denominator, pair_scope, "same-branch")],
                f"{pair_prefix}:ratio", pair_scope, guard,
            )
            angle = append_operation(
                f"op:{pair_prefix}:atan", "f32-atan", "T10-BRANCH-ATAN", "TOPOLOGY-PAIR-315-325",
                [result_operand(ratio, pair_scope, "same-branch")],
                f"{pair_prefix}:contribution", pair_scope, guard,
            )
            prefix_operation_id = append_operation(
                f"op:{pair_prefix}:prefix:add", "f32-add", "T11-PREFIX-ADD", "TOPOLOGY-PREFIX-325",
                [current_prefix_operand(pair_scope), result_operand(angle, pair_scope, "same-branch")],
                f"q-total:after:{pair_key}", pair_scope, guard,
            )
            prefix_copy_spec_ids = []
        else:
            assert branch_fact["false_branch_prefix_action"] == "exact-unchanged-prefix-copy-no-rounded-operation"
            copy_core = {
                "copy_index": len(branch_copy_specs),
                "pair_key": pair_key,
                "branch_fact_sha256": branch_facts["sha256"],
                "source_reference": {**current_prefix_operand(pair_scope), "ordinal": 0},
                "target_binding": f"q-total:after:{pair_key}",
                "source_location": "topology.rs:324-326:false-branch-unchanged-q-total",
                "semantics": "exact-unchanged-prefix-copy-no-rounded-operation",
            }
            copy_sha = sha_bytes(BRANCH_COPY_DOMAIN + b"\x00spec\x00" + canonical(copy_core))
            copy_spec = {**copy_core, "copy_spec_sha256": copy_sha, "copy_spec_id": "sha256:" + copy_sha}
            branch_copy_specs.append(copy_spec)
            prefix_copy_spec_ids.append(copy_spec["copy_spec_id"])

    final_scope = "final-normalization"
    normalization = append_operation(
        "op:final:normalization-mul", "f32-mul", "T12-NORMALIZATION-MUL", "TOPOLOGY-NORMALIZE-331",
        [constant_operand(constant_authority, "four"), constant_operand(constant_authority, "pi")],
        "final:normalization", final_scope,
    )
    append_operation(
        "op:final:normalization-div", "f32-div", "T13-NORMALIZATION-DIV", "TOPOLOGY-NORMALIZE-331",
        [current_prefix_operand(final_scope), result_operand(normalization, final_scope, "same-branch")],
        "final:total", final_scope,
    )
    schedule_preimage = {
        "derivation_domain": SCHEDULE_DOMAIN,
        "source_manifest_sha256": SOURCE_MANIFEST_SHA256,
        "topology_source_sha256": TOPOLOGY_SOURCE_SHA256,
        "frame_source_sha256": FRAME_SOURCE_SHA256,
        "input_manifest_id": input_manifest_id,
        "branch_facts_sha256": branch_facts["sha256"],
        "fixture_word_authority": fixture_authority,
        "constant_authority": constant_authority,
        "branch_copy_specs": branch_copy_specs,
        "entries": entries,
    }
    return {
        "format_version": "source-operation-schedule-v2.6",
        "derivation_domain": SCHEDULE_DOMAIN,
        "source_manifest_sha256": SOURCE_MANIFEST_SHA256,
        "topology_source_sha256": TOPOLOGY_SOURCE_SHA256,
        "frame_source_sha256": FRAME_SOURCE_SHA256,
        "input_manifest_id": input_manifest_id,
        "branch_facts": branch_facts,
        "fixture_word_authority": fixture_authority,
        "constant_authority": constant_authority,
        "branch_copy_specs": branch_copy_specs,
        "operation_count": len(entries),
        "entries": entries,
        "schedule_sha256": sha_bytes(SCHEDULE_DOMAIN.encode() + b"\x00schedule\x00" + canonical(schedule_preimage)),
        "first_operation_id": entries[0]["operation_id"],
        "last_operation_id": entries[-1]["operation_id"],
        "nonrounded_exclusions": source_operation_graph_value()["nonrounded_exclusions"],
        "site_grouping_semantics": source_operation_graph_value()["site_grouping_semantics"],
    }


def expected_dataflow_value(schedule: dict) -> dict:
    operation_edges = []
    fixture_roots = []
    constant_roots = []
    for consumer in schedule["entries"]:
        for operand in consumer["ordered_operands"]:
            if operand["kind"] == "operation-result":
                operation_edges.append({
                    "producer_operation_id": operand["producer_operation_id"],
                    "producer_operation_index": operand["producer_operation_index"],
                    "consumer_operation_id": consumer["operation_id"],
                    "consumer_operation_index": consumer["operation_index"],
                    "operand_ordinal": operand["ordinal"],
                    "scope_rule": operand["scope_rule"],
                    "through_branch_copy_spec_ids": operand["through_branch_copy_spec_ids"],
                })
            elif operand["kind"] == "fixture-input":
                fixture_roots.append({key: operand[key] for key in (
                    "binding_key", "input_manifest_id", "authority_sha256", "artifact_path",
                    "artifact_sha256", "source_pointer", "f32_word",
                )})
            else:
                constant_roots.append({key: operand[key] for key in (
                    "binding_key", "authority_sha256", "constant_id", "source_anchor_id", "f32_word",
                )})
    fixture_roots = [json.loads(item) for item in sorted({canonical(item).decode() for item in fixture_roots})]
    constant_roots = [json.loads(item) for item in sorted({canonical(item).decode() for item in constant_roots})]
    consumed = {edge["producer_operation_id"] for edge in operation_edges}
    branch_facts = json.loads(resolve(schedule["branch_facts"]))
    control_terminals = [
        {"operation_id": fact["denominator_operation_id"], "sink_kind": "branch-denominator-control", "pair_key": fact["pair_key"]}
        for fact in branch_facts["pairs"]
    ]
    control_ids = {item["operation_id"] for item in control_terminals}
    false_pairs = {fact["pair_key"] for fact in branch_facts["pairs"] if not fact["branch_taken"]}
    allowed_sinks = []
    for entry in schedule["entries"]:
        operation_id = entry["operation_id"]
        if operation_id in consumed or operation_id in control_ids:
            continue
        if operation_id == schedule["last_operation_id"]:
            sink_kind = "final-result"
        elif entry["template_id"] == "T03-PAIR-MATMUL" and operation_id.endswith(":add012"):
            result = entry["result_binding"]
            tail = result.rsplit(":r", 1)[1]
            row, column = tail.split(":c")
            df_require(row != column, "UNEXPECTED_DIAGONAL_MATRIX_SINK")
            sink_kind = "source-computed-trace-ignored-off-diagonal"
        elif entry["template_id"] == "T07-NUMERATOR" and entry["result_binding"].endswith(":numerator"):
            pair_key = entry["result_binding"].split("pair:", 1)[1].rsplit(":numerator", 1)[0]
            df_require(pair_key in false_pairs, "UNEXPECTED_NUMERATOR_SINK")
            sink_kind = "source-computed-false-branch-unused-numerator"
        else:
            raise DataflowViolation(f"ORPHAN_OPERATION:{operation_id}")
        allowed_sinks.append({"operation_id": operation_id, "sink_kind": sink_kind})
    reverse_edges: dict[str, list[str]] = {}
    for edge in operation_edges:
        reverse_edges.setdefault(edge["consumer_operation_id"], []).append(edge["producer_operation_id"])
    reachable = {item["operation_id"] for item in control_terminals + allowed_sinks}
    frontier = list(reachable)
    while frontier:
        consumer = frontier.pop()
        for producer in reverse_edges.get(consumer, []):
            if producer not in reachable:
                reachable.add(producer)
                frontier.append(producer)
    expected_ids = {entry["operation_id"] for entry in schedule["entries"]}
    df_require(reachable == expected_ids, "INCOMPLETE_REACHABLE_OPERATION_CLOSURE")
    core = {
        "format_version": "expected-dataflow-v2.6",
        "schedule_sha256": schedule["schedule_sha256"],
        "fixture_roots": fixture_roots,
        "constant_roots": constant_roots,
        "operation_edges": operation_edges,
        "branch_copy_specs": schedule["branch_copy_specs"],
        "control_terminals": control_terminals,
        "allowed_source_sinks": allowed_sinks,
        "reachable_operation_ids": [entry["operation_id"] for entry in schedule["entries"] if entry["operation_id"] in reachable],
        "final_operation_id": schedule["last_operation_id"],
    }
    digest = sha_bytes(DATAFLOW_DOMAIN + b"\x00expected\x00" + canonical(core))
    return {**core, "dataflow_sha256": digest}


def resolved_operand_vector_sha256(operands: list[dict]) -> str:
    return sha_bytes(OPERAND_VECTOR_DOMAIN + b"\x00" + canonical(operands))


def bind_record_identity(record: dict) -> dict:
    core = {key: value for key, value in record.items() if key not in {"record_id", "record_sha256"}}
    digest = sha_bytes(RECORD_DOMAIN + b"\x00" + canonical(core))
    record["record_sha256"] = digest
    record["record_id"] = "sha256:" + digest
    return record


def bind_chain_identity(chain: dict) -> dict:
    core = {key: value for key, value in chain.items() if key not in {"chain_id", "chain_sha256"}}
    digest = sha_bytes(CHAIN_DOMAIN + b"\x00" + canonical(core))
    chain["chain_sha256"] = digest
    chain["chain_id"] = "sha256:" + digest
    return chain


def synthetic_design_output_word(entry: dict, input_words: list[str], schedule: dict) -> str:
    """A deterministic finite plumbing word; explicitly not MPFR or arithmetic evidence."""
    branch_facts = json.loads(resolve(schedule["branch_facts"]))
    denominator_words = {
        fact["denominator_operation_id"]: fact["denominator_word"]
        for fact in branch_facts["pairs"]
    }
    if entry["operation_id"] in denominator_words:
        return denominator_words[entry["operation_id"]]
    digest = hashlib.sha256(canonical({
        "design_only": True,
        "operation_id": entry["operation_id"],
        "opcode": entry["opcode"],
        "input_f32_words": input_words,
    })).digest()
    return f"{0x3F000000 | (int.from_bytes(digest[:3], 'big') & 0x007FFFFF):08x}"


def resolved_branch_copy(spec: dict, producer_output: dict, predecessor_copy: dict | None) -> dict:
    core = {
        "format_version": "resolved-false-branch-copy-v2.6",
        "copy_spec_id": spec["copy_spec_id"],
        "copy_spec_sha256": spec["copy_spec_sha256"],
        "pair_key": spec["pair_key"],
        "source_operation_output_id": producer_output["output_id"],
        "source_operation_output_sha256": producer_output["output_sha256"],
        "predecessor_copy_id": None if predecessor_copy is None else predecessor_copy["copy_id"],
        "predecessor_copy_sha256": None if predecessor_copy is None else predecessor_copy["copy_sha256"],
        "source_binding": producer_output["result_binding"],
        "target_binding": spec["target_binding"],
        "copied_f32_word": producer_output["selected_f32_word"],
        "semantics": "exact-unchanged-prefix-copy-no-rounded-operation",
        "design_only": True,
    }
    digest = sha_bytes(BRANCH_COPY_DOMAIN + b"\x00resolved\x00" + canonical(core))
    return {**core, "copy_sha256": digest, "copy_id": "sha256:" + digest}


def resolve_operation_operands(
    entry: dict,
    schedule: dict,
    outputs_by_operation: dict[str, dict],
    resolved_copies: dict[str, dict],
) -> list[dict]:
    fixture_value = json.loads(resolve(schedule["fixture_word_authority"]))
    constant_value = json.loads(resolve(schedule["constant_authority"]))
    fixture_by_key = {item["binding_key"]: item for item in fixture_value["words"]}
    constant_by_id = {item["constant_id"]: item for item in constant_value["constants"]}
    resolved = []
    copy_specs = {item["copy_spec_id"]: item for item in schedule["branch_copy_specs"]}
    for operand in entry["ordered_operands"]:
        if operand["kind"] == "fixture-input":
            authoritative = fixture_by_key[operand["binding_key"]]
            item = {
                **copy.deepcopy(operand),
                "resolved_f32_word": authoritative["f32_word"],
                "resolution_kind": "immutable-fixture-byte",
            }
        elif operand["kind"] == "frozen-constant":
            authoritative = constant_by_id[operand["constant_id"]]
            item = {
                **copy.deepcopy(operand),
                "resolved_f32_word": authoritative["f32_word"],
                "resolution_kind": "immutable-frozen-constant",
            }
        else:
            producer = outputs_by_operation.get(operand["producer_operation_id"])
            df_require(producer is not None, "MISSING_PREDECESSOR")
            df_require(producer["operation_index"] < entry["operation_index"], "FORWARD_OR_CYCLIC_PREDECESSOR")
            df_require(producer["schedule_entry_sha256"] == operand["producer_schedule_entry_sha256"], "PREDECESSOR_ENTRY_MISMATCH")
            df_require(producer["result_binding"] == operand["producer_result_binding"], "PREDECESSOR_BINDING_MISMATCH")
            df_require(producer["carrier_scope_id"] == entry["carrier_scope_id"] == operand["consumer_carrier_scope_id"], "CROSS_CARRIER_REUSE")
            if operand["scope_rule"] == "same-branch":
                df_require(producer["branch_scope_id"] == entry["branch_scope_id"], "CROSS_BRANCH_REUSE")
            copy_refs = []
            predecessor_copy = None
            for copy_spec_id in operand["through_branch_copy_spec_ids"]:
                spec = copy_specs[copy_spec_id]
                copy_value = resolved_branch_copy(spec, producer, predecessor_copy)
                existing = resolved_copies.get(copy_spec_id)
                df_require(existing is None or existing == copy_value, "BRANCH_COPY_REUSE_MISMATCH")
                resolved_copies[copy_spec_id] = copy_value
                predecessor_copy = copy_value
                copy_refs.append({"copy_id": copy_value["copy_id"], "copy_sha256": copy_value["copy_sha256"]})
            item = {
                **copy.deepcopy(operand),
                "producer_chain_id": producer["chain_id"],
                "producer_chain_sha256": producer["chain_sha256"],
                "producer_terminal_record_id": producer["terminal_record_id"],
                "producer_terminal_record_sha256": producer["terminal_record_sha256"],
                "producer_output_id": producer["output_id"],
                "producer_output_sha256": producer["output_sha256"],
                "resolved_branch_copies": copy_refs,
                "resolved_f32_word": producer["selected_f32_word"],
                "resolution_kind": "producer-terminal-selected-word",
            }
        resolved.append(item)
    return resolved


def mpfr_record(
    entry: dict,
    resolved_operands: list[dict],
    operand_vector_sha256: str,
    output_word: str,
    record_kind: str,
    attempt: int,
    predecessor: dict | None,
    label: str,
) -> dict:
    terminal = record_kind == "terminal"
    selected = output_word if terminal else None
    precision = [128, 256, 512][attempt]
    record = {
        "format_version": "mpfr-can-round-proof-v2.6",
        "record_id": mid("temporary"),
        "record_sha256": sha_bytes(b"temporary"),
        "record_kind": record_kind,
        "operation_index": entry["operation_index"],
        "operation_id": entry["operation_id"],
        "opcode": entry["opcode"],
        "template_id": entry["template_id"],
        "source_anchor_id": entry["source_anchor_id"],
        "schedule_entry_sha256": entry["entry_sha256"],
        "resolved_operand_vector_sha256": operand_vector_sha256,
        "input_f32_words": [operand["resolved_f32_word"] for operand in resolved_operands],
        "working_precision_bits": precision,
        "endpoint_encoding": "canonical-mpfr-hex-significand-p-exponent-with-signed-zero-v2.6",
        "rndd_hex": f"synthetic-design-exact:{output_word}",
        "rndu_hex": f"synthetic-design-exact:{output_word}",
        "rndd_ternary": 0,
        "rndu_ternary": 0,
        "can_round_calls": [
            {"endpoint_role": "lower-rndd", "error_bits": precision - 8, "source_mode": "MPFR_RNDD", "target_mode": "MPFR_RNDN", "target_precision": 24, "result": terminal, "selected_f32_word": selected},
            {"endpoint_role": "upper-rndu", "error_bits": precision - 8, "source_mode": "MPFR_RNDU", "target_mode": "MPFR_RNDN", "target_precision": 24, "result": terminal, "selected_f32_word": selected},
        ],
        "lower_f32_word": output_word,
        "upper_f32_word": output_word,
        "midpoint_relation": "exact-representable",
        "tie_even_lsb": int(output_word, 16) & 1,
        "selected_f32_word": selected,
        "escalation": {
            "attempt_index": attempt,
            "predecessor_record_sha256": None if predecessor is None else predecessor["record_sha256"],
            "predecessor_precision_bits": None if predecessor is None else predecessor["working_precision_bits"],
            "terminal": terminal,
            "terminal_reason": "can-round-proved" if terminal else "escalate-precision",
        },
        "mpfr_version": "synthetic-design-not-mpfr-evidence",
        "gmp_version": "synthetic-design-not-mpfr-evidence",
        "mpfr_library_sha256": sha_bytes(b"mpfr-library-design-placeholder"),
        "gmp_library_sha256": sha_bytes(b"gmp-library-design-placeholder"),
        "mpfr_header_sha256": sha_bytes(b"mpfr-header-design-placeholder"),
        "binding_source_sha256": sha_bytes(b"binding-source-design-placeholder"),
        "dependency_manifest_sha256": sha_bytes(b"dependency-manifest-design-placeholder"),
        "reference_source_sha256": sha_bytes(b"reference-source-design-placeholder"),
        "independent_verifier_source_sha256": sha_bytes(b"independent-verifier-design-placeholder"),
        "trusted_base_disclosure": artifact(
            f"{label}-trusted-base-op-{entry['operation_index']:04d}-attempt-{attempt}"
        ),
        "design_only_synthetic_record": True,
    }
    return bind_record_identity(record)


def operation_chain(entry: dict, resolved_operands: list[dict], output_word: str, label: str) -> dict:
    vector_sha = resolved_operand_vector_sha256(resolved_operands)
    start = mpfr_record(entry, resolved_operands, vector_sha, output_word, "start", 0, None, label)
    attempt = mpfr_record(entry, resolved_operands, vector_sha, output_word, "attempt", 1, start, label)
    terminal = mpfr_record(entry, resolved_operands, vector_sha, output_word, "terminal", 2, attempt, label)
    return bind_chain_identity({
        "chain_id": mid("temporary"),
        "chain_sha256": sha_bytes(b"temporary"),
        "operation_index": entry["operation_index"],
        "operation_id": entry["operation_id"],
        "opcode": entry["opcode"],
        "template_id": entry["template_id"],
        "source_anchor_id": entry["source_anchor_id"],
        "carrier_scope_id": entry["carrier_scope_id"],
        "branch_scope_id": entry["branch_scope_id"],
        "schedule_entry_sha256": entry["entry_sha256"],
        "resolved_operands": resolved_operands,
        "resolved_operand_vector_sha256": vector_sha,
        "records": [start, attempt, terminal],
    })


def operation_output(entry: dict, chain: dict) -> dict:
    terminal = chain["records"][-1]
    core = {
        "format_version": "content-addressed-operation-output-v2.6",
        "operation_index": entry["operation_index"],
        "operation_id": entry["operation_id"],
        "schedule_entry_sha256": entry["entry_sha256"],
        "chain_id": chain["chain_id"],
        "chain_sha256": chain["chain_sha256"],
        "terminal_record_id": terminal["record_id"],
        "terminal_record_sha256": terminal["record_sha256"],
        "result_binding": entry["result_binding"],
        "selected_f32_word": terminal["selected_f32_word"],
        "carrier_scope_id": entry["carrier_scope_id"],
        "branch_scope_id": entry["branch_scope_id"],
        "design_only": True,
    }
    digest = sha_bytes(OUTPUT_DOMAIN + b"\x00" + canonical(core))
    return {**core, "output_sha256": digest, "output_id": "sha256:" + digest}


def resolved_dataflow_value(schedule: dict, outputs: list[dict], resolved_copies: list[dict]) -> dict:
    expected = expected_dataflow_value(schedule)
    return {
        "format_version": "resolved-dataflow-closure-v2.6",
        "expected_dataflow_sha256": expected["dataflow_sha256"],
        "schedule_sha256": schedule["schedule_sha256"],
        "operation_outputs": [
            {"operation_id": item["operation_id"], "output_id": item["output_id"], "output_sha256": item["output_sha256"]}
            for item in outputs
        ],
        "resolved_branch_copies": [
            {"copy_spec_id": item["copy_spec_id"], "copy_id": item["copy_id"], "copy_sha256": item["copy_sha256"]}
            for item in resolved_copies
        ],
        "operation_edges": expected["operation_edges"],
        "control_terminals": expected["control_terminals"],
        "allowed_source_sinks": expected["allowed_source_sinks"],
        "reachable_operation_ids": expected["reachable_operation_ids"],
        "final_output_id": outputs[-1]["output_id"],
        "final_output_sha256": outputs[-1]["output_sha256"],
        "design_only": True,
    }


def chain_index_value(
    schedule: dict,
    chains: list[dict],
    outputs: list[dict],
    expected_dataflow_sha256: str,
) -> dict:
    return {
        "format_version": "operation-chain-index-v2.6",
        "schedule_sha256": schedule["schedule_sha256"],
        "expected_dataflow_sha256": expected_dataflow_sha256,
        "operation_count": schedule["operation_count"],
        "ordered_chains": [
            {
                "operation_id": chain["operation_id"],
                "chain_id": chain["chain_id"],
                "chain_sha256": chain["chain_sha256"],
                "resolved_operand_vector_sha256": chain["resolved_operand_vector_sha256"],
                "terminal_output_id": output["output_id"],
                "terminal_output_sha256": output["output_sha256"],
                "ordered_record_ids": [record["record_id"] for record in chain["records"]],
                "ordered_record_sha256": [record["record_sha256"] for record in chain["records"]],
            }
            for chain, output in zip(chains, outputs)
        ],
    }


def build_mpfr_carrier(
    input_manifest_id: str,
    label: str,
    *,
    branch_facts_value: dict | None = None,
    require_independent_branch_facts: bool = True,
) -> dict:
    selected_branch_facts = (
        expected_branch_facts_value(input_manifest_id)
        if branch_facts_value is None else branch_facts_value
    )
    branch_facts = artifact(
        f"{label}-verified-branch-facts.json",
        payload=canonical(selected_branch_facts),
    )
    schedule = derive_source_operation_schedule(
        input_manifest_id,
        branch_facts,
        require_independent_branch_facts=require_independent_branch_facts,
    )
    chains = []
    outputs = []
    outputs_by_operation = {}
    resolved_copies: dict[str, dict] = {}
    for entry in schedule["entries"]:
        operands = resolve_operation_operands(entry, schedule, outputs_by_operation, resolved_copies)
        output_word = synthetic_design_output_word(
            entry, [operand["resolved_f32_word"] for operand in operands], schedule
        )
        chain = operation_chain(entry, operands, output_word, label)
        output = operation_output(entry, chain)
        chains.append(chain)
        outputs.append(output)
        outputs_by_operation[entry["operation_id"]] = output
    expected_dataflow = expected_dataflow_value(schedule)
    ordered_copies = [resolved_copies[spec["copy_spec_id"]] for spec in schedule["branch_copy_specs"]]
    resolved_dataflow = resolved_dataflow_value(schedule, outputs, ordered_copies)
    graph_value = source_operation_graph_value()
    derivation_value = {
        "format_version": "schedule-derivation-trace-v2.6-design-synthetic",
        "source_operation_graph_sha256": sha_bytes(canonical(graph_value)),
        "input_manifest_id": input_manifest_id,
        "branch_facts_sha256": branch_facts["sha256"],
        "fixture_word_authority_sha256": schedule["fixture_word_authority"]["sha256"],
        "constant_authority_sha256": schedule["constant_authority"]["sha256"],
        "operation_count": schedule["operation_count"],
        "schedule_sha256": schedule["schedule_sha256"],
        "expected_dataflow_sha256": expected_dataflow["dataflow_sha256"],
        "design_only": True,
        "synthetic_words_are_not_mpfr_evidence": True,
    }
    return {
        "source_operation_graph": artifact(
            f"{label}-source-operation-graph.json", payload=canonical(graph_value)
        ),
        "schedule_derivation_trace": artifact(
            f"{label}-schedule-derivation-trace.json", payload=canonical(derivation_value)
        ),
        "carrier_schedule": schedule,
        "fixture_word_authority": schedule["fixture_word_authority"],
        "constant_authority": schedule["constant_authority"],
        "dataflow_closure_artifact": artifact(
            f"{label}-resolved-dataflow.json", payload=canonical(resolved_dataflow)
        ),
        "chain_index_artifact": artifact(
            f"{label}-chain-index.json",
            payload=canonical(chain_index_value(schedule, chains, outputs, expected_dataflow["dataflow_sha256"])),
        ),
        "record_schema": "#/$defs/mpfrProofRecord",
        "operation_chains": chains,
        "operation_outputs": outputs,
        "resolved_branch_copies": ordered_copies,
        "independent_verifier": source(f"{label}-mpfr-independent-verifier.py"),
        "evidence_boundary": "synthetic design-only addresses exercise resolver closure; no MPFR, reference implementation, estimator or topology machinery ran",
    }


SYNTHETIC_ROLE_MAP = {
    "author": "synthetic-author",
    "builder": "synthetic-builder",
    "built_rig_referee": "synthetic-built-referee",
    "executor": "synthetic-executor",
    "referee": "synthetic-prereg-referee",
}


def synthetic_git_dag_value() -> dict:
    return {
        "parents": {
            CANDIDATE_COMMIT: [],
            BUILT_EVENT_COMMIT: [CANDIDATE_COMMIT],
            TRANSITION_EVENT_COMMIT: [BUILT_EVENT_COMMIT],
            RESULT_COMMIT: [TRANSITION_EVENT_COMMIT],
        }
    }


def is_ancestor(dag: dict, ancestor: str, descendant: str) -> bool:
    frontier = [descendant]
    seen: set[str] = set()
    while frontier:
        current = frontier.pop()
        if current == ancestor:
            return True
        if current in seen:
            continue
        seen.add(current)
        frontier.extend(dag["parents"].get(current, []))
    return False


def built_closure() -> dict:
    actor = SYNTHETIC_ROLE_MAP["built_rig_referee"]
    reviewed_commit = CANDIDATE_COMMIT
    reviewed_tree = CANDIDATE_TREE
    report = artifact("built-report.md", "utf-8", payload=b"synthetic design-only built review PASS\n")
    receipts = EXPECTED_BUILT_RECEIPTS.copy()
    artifact_bindings = [
        {"gate_role": gate_role, "receipt_event_id": receipt_id}
        for gate_role, receipt_id in zip(BUILT_GATE_ROLES, receipts)
    ]
    candidate_value = {
        "candidate_commit": reviewed_commit,
        "candidate_tree": reviewed_tree,
        "artifact_receipt_ids": receipts,
        "artifact_bindings": artifact_bindings,
        "builder": SYNTHETIC_ROLE_MAP["builder"],
        "author": SYNTHETIC_ROLE_MAP["author"],
    }
    candidate = artifact("built-reviewed-candidate.json", payload=canonical(candidate_value))
    reviewed_packet_value = {
        "id": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "stage": "building",
        "roles": SYNTHETIC_ROLE_MAP,
        "artifacts": [
            {**binding, "candidate_commit": reviewed_commit, "candidate_tree": reviewed_tree, "status": "present"}
            for binding in artifact_bindings
        ],
    }
    reviewed_packet = artifact("built-reviewed-packet.json", payload=canonical(reviewed_packet_value))
    git_dag = artifact("synthetic-git-dag.json", payload=canonical(synthetic_git_dag_value()))
    event = {
        "actor": actor,
        "at": "2026-07-18T00:00:01Z",
        "branch": "codex/synthetic-design",
        "commit": reviewed_commit,
        "content_sha256": "",
        "id": "20260718T000001Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-referee-000000000001",
        "kind": "referee",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "payload": {
            "artifact_receipt_ids": receipts,
            "report": report["path"],
            "review_kind": "built_rig",
            "reviewed_commit": reviewed_commit,
            "role": "built_rig_referee",
            "sha256": report["sha256"],
            "verdict": "PASS",
        },
        "schema_version": 1,
    }
    event["content_sha256"] = foundation_event_content_sha256(event)
    event_artifact = artifact("built-review-event.json", payload=canonical(event))
    return {
        "event_bytes": event_artifact,
        "event_id": event["id"],
        "event_kind": event["kind"],
        "review_kind": event["payload"]["review_kind"],
        "verdict": event["payload"]["verdict"],
        "actor": event["actor"],
        "payload_role": event["payload"]["role"],
        "reviewed_commit": event["payload"]["reviewed_commit"],
        "derived_reviewed_tree": reviewed_tree,
        "reviewed_candidate_manifest": candidate,
        "reviewed_packet_snapshot": reviewed_packet,
        "git_dag": git_dag,
        "report_path": event["payload"]["report"],
        "report_sha256": event["payload"]["sha256"],
        "bound_receipt_ids": event["payload"]["artifact_receipt_ids"],
        "event_payload_commit": event["commit"],
        "event_introduction_commit": BUILT_EVENT_COMMIT,
        "ancestor_of_result_commit": True,
        "actor_distinct_from_author": True,
        "semantic_join_trace": artifact("built-review-join"),
    }


def authority_closure(input_manifest_id: str, signed_invocation: dict, result_bindings: dict) -> dict:
    exact_command = result_bindings["exact_command"]
    authority_preimage = {
        "input_manifest_id": input_manifest_id,
        "signed_invocation_sha256": signed_invocation["sha256"],
        "source_closure_sha256": result_bindings["source_closure_manifest"]["sha256"],
        "configuration_sha256": result_bindings["configuration"]["sha256"],
        "toolchain_sha256": result_bindings["toolchain_receipt"]["sha256"],
        "seeds_sha256": result_bindings["seeds"]["sha256"],
        "policy_sha256": result_bindings["policy_manifest"]["sha256"],
        "exact_command_sha256": sha_bytes(canonical(exact_command)),
    }
    closure_tag = sha_bytes(canonical(authority_preimage))
    execution_manifest_value = {
        "candidate_commit": CANDIDATE_COMMIT,
        "candidate_tree": CANDIDATE_TREE,
        "input_manifest_id": input_manifest_id,
        "signed_invocation_sha256": signed_invocation["sha256"],
        "source_closure_sha256": result_bindings["source_closure_manifest"]["sha256"],
        "configuration_sha256": result_bindings["configuration"]["sha256"],
        "toolchain_sha256": result_bindings["toolchain_receipt"]["sha256"],
        "seeds_sha256": result_bindings["seeds"]["sha256"],
        "policy_sha256": result_bindings["policy_manifest"]["sha256"],
        "exact_command": exact_command,
        "exact_command_sha256": sha_bytes(canonical(exact_command)),
        "capability": "one-exact-execution-manifest-and-signed-invocation",
        "execution_authorized": True,
    }
    execution_manifest = artifact(f"execution-manifest-{closure_tag}.json", payload=canonical(execution_manifest_value))
    receipt_id = "20260718T000004Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-artifact-000000000004"
    packet_value = {
        "id": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "stage": "running",
        "roles": SYNTHETIC_ROLE_MAP,
        "artifacts": [{
            "receipt_event_id": receipt_id,
            "gate_role": "execution_manifest",
            "status": "verified",
            "path": execution_manifest["path"],
            "sha256": execution_manifest["sha256"],
            "bytes": execution_manifest["bytes"],
        }],
    }
    packet_snapshot = artifact(f"running-packet-snapshot-{closure_tag}.json", payload=canonical(packet_value))
    transition = {
        "actor": SYNTHETIC_ROLE_MAP["executor"],
        "at": "2026-07-18T00:00:03Z",
        "branch": "codex/synthetic-design",
        "commit": BUILT_EVENT_COMMIT,
        "content_sha256": "",
        "id": "20260718T000003Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-transition-000000000003",
        "kind": "transition",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "payload": {
            "evidence_event_id": None,
            "from": "ready_to_fire",
            "reason": "synthetic design closure only",
            "role": "executor",
            "session": "synthetic-session",
            "to": "running",
        },
        "schema_version": 1,
    }
    transition["content_sha256"] = foundation_event_content_sha256(transition)
    transition_artifact = artifact("running-transition-event.json", payload=canonical(transition))
    return {
        "transition_event": {
            "event_bytes": transition_artifact,
            "event_id": transition["id"],
            "event_kind": transition["kind"],
            "from_stage": transition["payload"]["from"],
            "to_stage": transition["payload"]["to"],
            "actor": transition["actor"],
            "actor_role": transition["payload"]["role"],
            "reason": transition["payload"]["reason"],
            "event_payload_commit": transition["commit"],
            "event_content_sha256": transition["content_sha256"],
            "ancestor_of_result_commit": True,
            "actor_distinct_from_builder_and_referee": True,
        },
        "transition_introduction_commit": TRANSITION_EVENT_COMMIT,
        "packet_snapshot": packet_snapshot,
        "git_dag": artifact("synthetic-git-dag.json", payload=canonical(synthetic_git_dag_value())),
        "verified_execution_manifest_receipt_id": receipt_id,
        "execution_manifest": execution_manifest,
        "candidate_commit": execution_manifest_value["candidate_commit"],
        "candidate_tree": execution_manifest_value["candidate_tree"],
        "input_manifest_id": execution_manifest_value["input_manifest_id"],
        "source_closure_sha256": execution_manifest_value["source_closure_sha256"],
        "configuration_sha256": execution_manifest_value["configuration_sha256"],
        "toolchain_sha256": execution_manifest_value["toolchain_sha256"],
        "seeds_sha256": execution_manifest_value["seeds_sha256"],
        "policy_sha256": execution_manifest_value["policy_sha256"],
        "exact_command_sha256": execution_manifest_value["exact_command_sha256"],
        "signed_invocation_sha256": execution_manifest_value["signed_invocation_sha256"],
        "capability": execution_manifest_value["capability"],
        "semantic_join_trace": artifact(f"authority-join-{closure_tag}"),
        "all_join_checks_pass": True,
    }


def structured_artifact(label: str, role: str, **facts: object) -> dict:
    return artifact(label, payload=canonical({"role": role, **facts}))


def s0_machinery_carrier(input_manifest_id: str, certificate: str, requested_classification: str) -> dict:
    valid = certificate != "S0_CERTIFICATE_INVALID"
    assert requested_classification in {"S0_CONTAINS_ZERO", "S0_EXCLUDES_ZERO"}
    classification = requested_classification if valid else "S0_CERTIFICATE_INVALID"
    lower, upper = (-1, 1) if requested_classification == "S0_CONTAINS_ZERO" else (1, 2)
    contains_zero = lower <= 0 <= upper
    prefix = f"s0-machinery-{certificate}-{classification}"
    return {
        "input_manifest_id": input_manifest_id,
        "triviality_input": structured_artifact(f"{prefix}-triviality-input", "triviality-input", degree=0),
        "triviality_certificate": structured_artifact(f"{prefix}-triviality-certificate", "triviality-certificate", valid=valid),
        "triviality_replay": structured_artifact(f"{prefix}-triviality-replay", "triviality-replay", valid=valid, degree=0),
        "interval_construction": structured_artifact(f"{prefix}-interval-construction", "interval-construction", lower=lower, upper=upper),
        "interval_certificate": structured_artifact(f"{prefix}-interval-certificate", "interval-certificate", valid=valid, lower=lower, upper=upper, contains_zero=contains_zero),
        "interval_replay": structured_artifact(f"{prefix}-interval-replay", "interval-replay", valid=valid, lower=lower, upper=upper, contains_zero=contains_zero),
        "classification_record": structured_artifact(f"{prefix}-classification", "classification", value=classification),
        "triviality_replay_valid": valid,
        "interval_replay_valid": valid,
        "classification": classification,
    }


def k0_machinery_carrier(input_manifest_id: str, certificate: str, requested_classification: str) -> dict:
    valid = certificate != "K0_REPLAY_INVALID"
    assert requested_classification in {"K0_ESTIMATOR_MATCH", "K0_ESTIMATOR_MISMATCH"}
    classification = requested_classification if valid else "K0_REPLAY_INVALID"
    observed = 0 if classification == "K0_ESTIMATOR_MATCH" else 1
    prefix = f"k0-machinery-{certificate}-{classification}"
    return {
        "input_manifest_id": input_manifest_id,
        "contiguity_input": structured_artifact(f"{prefix}-contiguity-input", "contiguity-input", expected_degree=0),
        "contiguity_certificate": structured_artifact(f"{prefix}-contiguity-certificate", "contiguity-certificate", valid=valid),
        "contiguity_replay": structured_artifact(f"{prefix}-contiguity-replay", "contiguity-replay", valid=valid),
        "chain_input": structured_artifact(f"{prefix}-chain-input", "chain-input", expected_degree=0),
        "chain_certificate": structured_artifact(f"{prefix}-chain-certificate", "chain-certificate", valid=valid),
        "chain_replay": structured_artifact(f"{prefix}-chain-replay", "chain-replay", valid=valid, boundary_zero=valid),
        "signed_preimage_trace": structured_artifact(f"{prefix}-signed-preimage", "signed-preimage", valid=valid),
        "estimator_result": structured_artifact(f"{prefix}-estimator", "estimator-result", replay_valid=valid, observed_degree=observed),
        "classification_record": structured_artifact(f"{prefix}-classification", "classification", value=classification),
        "contiguity_replay_valid": valid,
        "chain_replay_valid": valid,
        "signed_preimage_valid": valid,
        "estimator_replay_valid": valid,
        "expected_degree": 0,
        "observed_degree": observed,
        "classification": classification,
    }


def output_object(
    schema: dict,
    def_name: str,
    *,
    certificate: str,
    null_status: str,
    machinery_s0_classification: str,
    machinery_k0_classification: str,
    transactions: dict[str, dict] | None = None,
    input_ids: list[str] | None = None,
    s0_input_id: str | None = None,
    k0_input_id: str | None = None,
    machinery_artifact: dict | None = None,
) -> dict:
    result = {role: artifact(f"{def_name}-{role}") for role in schema["$defs"][def_name]["required"]}
    if def_name == "machineryOutputs":
        assert transactions is not None and input_ids is not None and s0_input_id and k0_input_id
        result["input_cohort_74"] = artifact("machinery-input-cohort-74", payload=canonical(input_ids))
        for mutation_id in MUTATION_IDS:
            result[f"mutation_{mutation_id}"] = artifact(
                f"machinery-transaction-{mutation_id}", payload=canonical(transactions[mutation_id])
            )
        result["s0_control_result"] = s0_machinery_carrier(s0_input_id, certificate, machinery_s0_classification)
        result["k0_star_control_result"] = k0_machinery_carrier(k0_input_id, certificate, machinery_k0_classification)
    elif def_name in {"currentScienceOutputs", "successorScienceOutputs"}:
        assert machinery_artifact is not None
        result["machinery_result_manifest"] = copy.deepcopy(machinery_artifact)
        if def_name == "currentScienceOutputs":
            contains_zero = null_status == "S0_CONTAINS_ZERO"
            lower, upper = (-1, 1) if contains_zero else (1, 2)
            result["s0_triviality_replay"] = structured_artifact(f"science-{null_status}-s0-triviality", "triviality-replay", valid=True, degree=0)
            result["s0_interval_certificate"] = structured_artifact(f"science-{null_status}-s0-interval", "interval-certificate", valid=True, lower=lower, upper=upper, contains_zero=contains_zero)
            result["s0_classification"] = structured_artifact(f"science-{null_status}-s0-classification", "classification", value=null_status)
        else:
            observed = 0 if null_status == "K0_ESTIMATOR_MATCH" else 1
            result["successor_signed_preimage_trace"] = structured_artifact(f"science-{null_status}-signed-preimage", "signed-preimage", valid=True)
            result["successor_degree_result"] = structured_artifact(f"science-{null_status}-degree", "estimator-result", replay_valid=True, observed_degree=observed)
            result["k0_star_contiguity_replay"] = structured_artifact(f"science-{null_status}-contiguity", "contiguity-replay", valid=True)
            result["k0_star_chain_replay"] = structured_artifact(f"science-{null_status}-chain", "chain-replay", valid=True, boundary_zero=True)
            result["k0_star_classification"] = structured_artifact(f"science-{null_status}-classification", "classification", value=null_status)
    return result


def result_manifest(
    schema: dict,
    phase: str,
    *,
    input_artifact: dict,
    certificate: str | None = None,
    null_status: str | None = None,
    transactions: dict[str, dict] | None = None,
    input_ids: list[str] | None = None,
    s0_input_id: str | None = None,
    k0_input_id: str | None = None,
    machinery_s0_classification: str = "S0_CONTAINS_ZERO",
    machinery_k0_classification: str = "K0_ESTIMATOR_MATCH",
    machinery_artifact: dict | None = None,
) -> dict:
    if phase in {"machinery-invalid-prefix", "machinery-validation"}:
        control, track, evidence = "MACHINERY-COHORT-74", "machinery-both-tracks", "machinery-validation-result"
        def_name = "machineryInvalidPrefixOutputs" if phase == "machinery-invalid-prefix" else "machineryOutputs"
        certificate = certificate or ("NOT_REACHED" if phase == "machinery-invalid-prefix" else "ALL_VALID")
        null_status = "NOT_EVALUATED"
        machinery = "TOPOLOGY_MACHINERY_VALID" if certificate == "ALL_VALID" else "TOPOLOGY_MACHINERY_INVALID"
        science = "NOT_RUN"
    elif phase == "current-science":
        control, track, evidence = "S0-SMOOTH-PERIODIC-RZ", "current-meter-characterization", "scientific-execution-result"
        def_name = "currentScienceOutputs"
        certificate, null_status, machinery = "ALL_VALID", null_status or "S0_EXCLUDES_ZERO", "TOPOLOGY_MACHINERY_VALID"
        science = "CURRENT_METER_NULL_VALID" if null_status == "S0_CONTAINS_ZERO" else "CURRENT_METER_NULL_INVALID"
    else:
        control, track, evidence = "K0-STAR-NONCONSTANT", "successor-oriented-degree", "scientific-execution-result"
        def_name = "successorScienceOutputs"
        certificate, null_status, machinery = "ALL_VALID", null_status or "K0_ESTIMATOR_MISMATCH", "TOPOLOGY_MACHINERY_VALID"
        science = "TOPOLOGY_INSTRUMENT_VALID" if null_status == "K0_ESTIMATOR_MATCH" else "SUCCESSOR_ESTIMATOR_K0_MISMATCH"
    outputs = output_object(
        schema, def_name, certificate=certificate, null_status=null_status,
        machinery_s0_classification=machinery_s0_classification,
        machinery_k0_classification=machinery_k0_classification,
        transactions=transactions, input_ids=input_ids,
        s0_input_id=s0_input_id, k0_input_id=k0_input_id, machinery_artifact=machinery_artifact,
    )
    resolved_input = json.loads(resolve(input_artifact))
    resolved_id = resolved_input["manifest_id"]
    assert resolved_id == internal_manifest_id(resolved_input)
    if phase == "current-science":
        outputs["mpfr_proof_records"] = build_mpfr_carrier(
            resolved_id, f"result-{phase}"
        )
    if resolved_input["manifest_phase"] == "input-cohort-manifest":
        resolved_fixture = "exact-59-current-plus-15-successor"
        resolved_mode = None
        resolved_level = None
    else:
        resolved_fixture = resolved_input["fixture_class"]
        resolved_mode = None if resolved_input["current_input"] is None else resolved_input["current_input"]["mode"]
        resolved_level = resolved_input["subdivision_level"]
    exact_command = ["topology_orchestrator_v2_5", "--input-manifest-id", resolved_id]
    source_closure = artifact(
        f"result-{phase}-source-closure.json",
        payload=canonical({"candidate_commit": CANDIDATE_COMMIT, "candidate_tree": CANDIDATE_TREE, "closure_complete": True}),
    )
    result_bindings = {
        "source_closure_manifest": source_closure,
        "configuration": artifact(f"result-{phase}-configuration"),
        "toolchain_receipt": artifact(f"result-{phase}-toolchain"),
        "seeds": artifact(f"result-{phase}-seeds"),
        "policy_manifest": artifact(f"result-{phase}-policy"),
        "exact_command": exact_command,
    }
    signed_invocation_value = {
        "candidate_commit": CANDIDATE_COMMIT,
        "candidate_tree": CANDIDATE_TREE,
        "input_manifest_id": resolved_id,
        "source_closure_sha256": source_closure["sha256"],
        "configuration_sha256": result_bindings["configuration"]["sha256"],
        "toolchain_sha256": result_bindings["toolchain_receipt"]["sha256"],
        "seeds_sha256": result_bindings["seeds"]["sha256"],
        "policy_sha256": result_bindings["policy_manifest"]["sha256"],
        "exact_command": exact_command,
        "one_run": True,
    }
    signed_invocation = artifact(f"authority-signed-invocation-{phase}.json", payload=canonical(signed_invocation_value))
    authority = authority_closure(resolved_id, signed_invocation, result_bindings)
    value = {
        "schema_version": "phy-topology-instrument-manifest-v2.6",
        "manifest_phase": "post-authorization-result-manifest",
        "packet": "PHY-TOPOLOGY-INSTRUMENT-CONTRACT",
        "design_only": False,
        "execution_authorized": True,
        "evidence_class": evidence,
        "result_phase": phase,
        "control_id": control,
        "instrument_track": track,
        "manifest_id": mid("temporary"),
        "result_commit": RESULT_COMMIT,
        "candidate_commit": CANDIDATE_COMMIT,
        "candidate_tree": CANDIDATE_TREE,
        "input_manifest": input_artifact,
        "input_binding": {
            "resolved_input_manifest_id": resolved_id,
            "resolved_control_id": control,
            "resolved_instrument_track": track,
            "resolved_fixture_class": resolved_fixture,
            "resolved_mode": resolved_mode,
            "resolved_subdivision_level": resolved_level,
            "resolution_trace": artifact(f"binding-{phase}"),
        },
        "built_rig_pass_closure": built_closure(),
        "execution_authority_closure": authority,
        "signed_invocation": signed_invocation,
        "atomic_result_directory": "results/" + signed_invocation["sha256"],
        "source_closure_manifest": result_bindings["source_closure_manifest"],
        "configuration": result_bindings["configuration"],
        "toolchain_receipt": result_bindings["toolchain_receipt"],
        "policy_manifest": result_bindings["policy_manifest"],
        "runtime_identity": artifact("result-runtime"),
        "exact_command": exact_command,
        "seeds": result_bindings["seeds"],
        "outputs": outputs,
        "carrier_alias_policy": "all semantic output roles have pairwise-distinct paths and independently pairwise-distinct sha256 content identities; no alias allowlist; aliases are fatal",
        "certificate_replay_status": certificate,
        "scientific_null_status": null_status,
        "machinery_token": machinery,
        "scientific_token": science,
    }
    return bind_internal_manifest_id(value)


def assert_valid(validator: Draft202012Validator, name: str, value: dict) -> None:
    errors = sorted(validator.iter_errors(value), key=lambda error: list(error.absolute_path))
    if errors:
        details = "\n".join(f"{name} {list(e.absolute_path)}: {e.message}" for e in errors[:12])
        raise AssertionError(f"expected schema-valid synthetic design object:\n{details}")


def assert_invalid(validator: Draft202012Validator, name: str, value: dict) -> None:
    if not list(validator.iter_errors(value)):
        raise AssertionError(f"expected schema rejection: {name}")


def assert_semantic_reject(name: str, checker, value: dict) -> None:
    if value.get("manifest_phase") == "post-authorization-result-manifest":
        bind_internal_manifest_id(value)
    try:
        checker(value)
    except AssertionError:
        return
    raise AssertionError(f"expected semantic rejection: {name}")


def check_transaction(value: dict) -> None:
    mutation_id = value["mutation_id"]
    probe = construct_probe(mutation_id, value["supervisor"]["input_manifest_ids"])
    change = value["deliberate_changes"][0]
    assert change["operation"] == probe["operation"]
    assert resolve(change["baseline_bytes"]) == probe["baseline_bytes"]
    assert resolve(change["mutated_bytes"]) == probe["mutated_bytes"]
    assert change["baseline_sha256"] == sha_bytes(probe["baseline_bytes"])
    assert change["mutated_sha256"] == sha_bytes(probe["mutated_bytes"])
    assert value["supervisor"]["mutation_ids"] == MUTATION_IDS
    assert len(value["supervisor"]["input_manifest_ids"]) == 74
    assert len(set(value["supervisor"]["input_manifest_ids"])) == 74
    assert value["supervisor"]["probe_mutation_id"] == mutation_id
    assert value["supervisor"]["probe_may_mutate_supervisor"] is False
    assert value["applicability_frozen"] is True
    assert value["expected_first_false"] == FIRST_FALSE[mutation_id]
    assert value["intentionally_stale_fields"] == STALE.get(mutation_id, [])
    orders = [item["order"] for item in value["bottom_up_rebinding"]]
    assert orders == sorted(set(orders)) and orders == list(range(1, len(orders) + 1))
    prior_mutated_id = None
    for node in value["bottom_up_rebinding"]:
        baseline_preimage = resolve(node["baseline_preimage"])
        mutated_preimage = resolve(node["mutated_preimage"])
        assert node["baseline_id"] == manifest_id_for_bytes(baseline_preimage)
        assert node["mutated_id"] == manifest_id_for_bytes(mutated_preimage)
        assert node["consumes_prior_mutated_id"] == prior_mutated_id
        if prior_mutated_id is not None:
            assert json.loads(mutated_preimage)["child_id"] == prior_mutated_id
        prior_mutated_id = node["mutated_id"]
    assert value["baseline_manifest_id"] == value["bottom_up_rebinding"][-1]["baseline_id"]
    assert value["mutated_manifest_id"] == value["bottom_up_rebinding"][-1]["mutated_id"]
    authority = value["mutation_authority"]
    preimage = authority["signed_preimage"]
    assert authority["permitted_mutation_id"] == mutation_id
    assert preimage["permitted_mutation_id"] == mutation_id
    assert preimage["transaction_core_id"] == value["transaction_core_id"]
    assert preimage["supervisor_sha256"] == value["supervisor"]["supervisor_manifest"]["sha256"]
    assert preimage["baseline_manifest_id"] == value["baseline_manifest_id"]
    assert preimage["mutated_manifest_id"] == value["mutated_manifest_id"]
    assert preimage["baseline_policy_sha256"] == value["policy_binding"]["baseline_policy"]["sha256"]
    assert preimage["mutated_policy_sha256"] == value["policy_binding"]["mutated_policy"]["sha256"]
    assert preimage["candidate_commit"] == ZERO_COMMIT
    assert preimage["test_signer_identity_sha256"] == authority["test_signer_identity"]["sha256"]
    assert preimage["authority_event_id"] == authority["authority_event"]
    core = {
        "mutation_id": mutation_id,
        "supervisor_sha256": value["supervisor"]["supervisor_manifest"]["sha256"],
        "baseline_manifest_id": value["baseline_manifest_id"],
        "mutated_manifest_id": value["mutated_manifest_id"],
        "baseline_policy_sha256": value["policy_binding"]["baseline_policy"]["sha256"],
        "mutated_policy_sha256": value["policy_binding"]["mutated_policy"]["sha256"],
        "candidate_commit": ZERO_COMMIT,
    }
    assert value["transaction_core_id"] == "sha256:" + sha_bytes(b"mutation-core-v2.6\x00" + canonical(core))
    expected_binding = {
        "algorithm": "sha256-domain-separated-test-binding-v2.6-not-a-cryptographic-signature",
        "signer_identity_sha256": authority["test_signer_identity"]["sha256"],
        "signed_preimage_sha256": sha_bytes(canonical(preimage)),
    }
    expected_binding["binding_sha256"] = sha_bytes(
        b"foundation:topology:negative-test-binding:v2.6\x00" + canonical(expected_binding)
    )
    assert json.loads(resolve(authority["signature"])) == expected_binding
    assert authority["launch_capability"] is authority["scientific_capability"] is authority["final_result_capability"] is False
    rows = value["ordered_predicate_replay"]
    evaluation = evaluate_predicates(probe["mutated_state"])
    observed_first_false = next(predicate for predicate in PREDICATES if not evaluation[predicate])
    assert observed_first_false == FIRST_FALSE[mutation_id]
    assert value["outcome_token"] == token_from_observed_false(mutation_id, observed_first_false) == TOKENS[mutation_id]
    applicability_sha = value["applicability_matrix"]["sha256"]
    applicability = json.loads(resolve(value["applicability_matrix"]))
    assert applicability["mutation_id"] == mutation_id and applicability["source"] == "frozen-negative-contract"
    assert [row["predicate"] for row in applicability["predicate_records"]] == PREDICATES
    assert [row["order"] for row in applicability["predicate_records"]] == list(range(1, 26))
    assert all(row["applicable"] is True and row["na_reason"] is None for row in applicability["predicate_records"])
    assert all(row["applicability_source_sha256"] == applicability_sha for row in rows)
    assert rows == replay_from_evaluation(evaluation, applicability_sha)
    assert [row["predicate"] for row in rows] == PREDICATES
    assert [row["order"] for row in rows] == list(range(1, 26))
    false_rows = [row for row in rows if row["evaluated"] and not row["mutated_pass"]]
    assert len(false_rows) == 1 and false_rows[0]["predicate"] == FIRST_FALSE[mutation_id]
    stop = PREDICATES.index(FIRST_FALSE[mutation_id])
    for index, row in enumerate(rows):
        if index < stop:
            assert row["status"] == "PASS" and row["evaluated"] and row["mutated_pass"]
        elif index == stop:
            assert row["status"] == "FIRST_FALSE" and row["evaluated"] and not row["mutated_pass"]
        else:
            assert row["status"] == "NOT_REACHED_AFTER_FIRST_FALSE" and not row["evaluated"]
    unsigned = copy.deepcopy(value)
    claimed = unsigned.pop("transaction_id")
    actual = "sha256:" + sha_bytes(DOMAIN_TX.encode() + b"\x00" + canonical(unsigned))
    assert claimed == actual


def artifact_identities(value: object) -> list[tuple[str, str]]:
    if isinstance(value, dict) and {"path", "sha256", "bytes", "encoding"}.issubset(value):
        return [(value["path"], value["sha256"])]
    if isinstance(value, dict):
        return [identity for item in value.values() for identity in artifact_identities(item)]
    if isinstance(value, list):
        return [identity for item in value for identity in artifact_identities(item)]
    return []


def selected_word_from_rounding_record(record: dict) -> str:
    relation = record["midpoint_relation"]
    lower, upper = record["lower_f32_word"], record["upper_f32_word"]
    if relation == "below-midpoint":
        return lower
    if relation in {"above-midpoint", "exact-representable"}:
        return upper
    assert relation == "exact-midpoint" and record["tie_even_lsb"] == 0
    candidates = [word for word in (lower, upper) if int(word, 16) & 1 == 0]
    assert len(candidates) == 1
    return candidates[0]


def operation_entry_digest(entry: dict) -> str:
    core = {key: value for key, value in entry.items() if key != "entry_sha256"}
    return sha_bytes(SCHEDULE_DOMAIN.encode() + b"\x00entry\x00" + canonical(core))


def operation_schedule_digest(schedule: dict) -> str:
    preimage = {
        "derivation_domain": schedule["derivation_domain"],
        "source_manifest_sha256": schedule["source_manifest_sha256"],
        "topology_source_sha256": schedule["topology_source_sha256"],
        "frame_source_sha256": schedule["frame_source_sha256"],
        "input_manifest_id": schedule["input_manifest_id"],
        "branch_facts_sha256": schedule["branch_facts"]["sha256"],
        "entries": schedule["entries"],
    }
    return sha_bytes(SCHEDULE_DOMAIN.encode() + b"\x00schedule\x00" + canonical(preimage))


def rebind_record(record: dict) -> None:
    bind_record_identity(record)


def rebind_chain(chain: dict) -> None:
    core = {key: value for key, value in chain.items() if key not in {"chain_id", "chain_sha256"}}
    digest = sha_bytes(CHAIN_DOMAIN + b"\x00" + canonical(core))
    chain["chain_sha256"] = digest
    chain["chain_id"] = "sha256:" + digest


def rebind_chain_from(chain: dict, changed_record_index: int) -> None:
    for index_in_chain in range(changed_record_index, len(chain["records"])):
        record = chain["records"][index_in_chain]
        if index_in_chain:
            previous = chain["records"][index_in_chain - 1]
            record["escalation"]["predecessor_record_sha256"] = previous["record_sha256"]
            record["escalation"]["predecessor_precision_bits"] = previous["working_precision_bits"]
        rebind_record(record)
    rebind_chain(chain)


def rebind_mpfr_index(carrier: dict, label: str) -> None:
    carrier["chain_index_artifact"] = artifact(
        label,
        payload=canonical(
            chain_index_value(carrier["carrier_schedule"], carrier["operation_chains"])
        ),
    )


def rebind_carrier_schedule(carrier: dict) -> None:
    schedule = carrier["carrier_schedule"]
    schedule["operation_count"] = len(schedule["entries"])
    schedule["first_operation_id"] = schedule["entries"][0]["operation_id"]
    schedule["last_operation_id"] = schedule["entries"][-1]["operation_id"]
    schedule["schedule_sha256"] = operation_schedule_digest(schedule)


def check_mpfr(carrier: dict, input_manifest_id: str) -> None:
    graph = json.loads(resolve(carrier["source_operation_graph"]))
    assert graph == source_operation_graph_value()
    schedule = carrier["carrier_schedule"]
    expected_schedule = derive_source_operation_schedule(
        input_manifest_id, schedule["branch_facts"]
    )
    assert schedule == expected_schedule
    assert schedule["operation_count"] == len(schedule["entries"])
    assert schedule["first_operation_id"] == schedule["entries"][0]["operation_id"]
    assert schedule["last_operation_id"] == schedule["entries"][-1]["operation_id"]
    assert schedule["schedule_sha256"] == operation_schedule_digest(schedule)
    operation_ids = [entry["operation_id"] for entry in schedule["entries"]]
    entry_digests = [entry["entry_sha256"] for entry in schedule["entries"]]
    assert len(operation_ids) == len(set(operation_ids))
    assert len(entry_digests) == len(set(entry_digests))
    for operation_index, entry in enumerate(schedule["entries"]):
        assert entry["operation_index"] == operation_index
        assert entry["entry_sha256"] == operation_entry_digest(entry)

    derivation = json.loads(resolve(carrier["schedule_derivation_trace"]))
    assert derivation == {
        "format_version": "schedule-derivation-trace-v2.6-design-synthetic",
        "source_operation_graph_sha256": sha_bytes(canonical(graph)),
        "input_manifest_id": input_manifest_id,
        "branch_facts_sha256": schedule["branch_facts"]["sha256"],
        "operation_count": schedule["operation_count"],
        "schedule_sha256": schedule["schedule_sha256"],
        "design_only": True,
    }
    chains = carrier["operation_chains"]
    assert len(chains) == len(schedule["entries"])
    assert [chain["operation_id"] for chain in chains] == operation_ids
    assert [chain["operation_index"] for chain in chains] == list(range(len(chains)))
    assert len({chain["chain_id"] for chain in chains}) == len(chains)
    assert len({chain["chain_sha256"] for chain in chains}) == len(chains)
    all_record_ids: list[str] = []
    all_record_digests: list[str] = []
    for entry, chain in zip(schedule["entries"], chains):
        assert {
            "operation_index": chain["operation_index"],
            "operation_id": chain["operation_id"],
            "opcode": chain["opcode"],
            "template_id": chain["template_id"],
            "source_anchor_id": chain["source_anchor_id"],
            "schedule_entry_sha256": chain["schedule_entry_sha256"],
        } == {
            "operation_index": entry["operation_index"],
            "operation_id": entry["operation_id"],
            "opcode": entry["opcode"],
            "template_id": entry["template_id"],
            "source_anchor_id": entry["source_anchor_id"],
            "schedule_entry_sha256": entry["entry_sha256"],
        }
        records = chain["records"]
        assert len(records) >= 3
        assert records[0]["record_kind"] == "start"
        assert records[-1]["record_kind"] == "terminal"
        assert all(record["record_kind"] == "attempt" for record in records[1:-1])
        assert sum(record["record_kind"] == "start" for record in records) == 1
        assert sum(record["record_kind"] == "terminal" for record in records) == 1
        assert sum(record["record_kind"] == "attempt" for record in records) >= 1
        assert chain["chain_sha256"] == sha_bytes(
            CHAIN_DOMAIN
            + b"\x00"
            + canonical({key: value for key, value in chain.items() if key not in {"chain_id", "chain_sha256"}})
        )
        assert chain["chain_id"] == "sha256:" + chain["chain_sha256"]
        for index_in_chain, record in enumerate(records):
            all_record_ids.append(record["record_id"])
            all_record_digests.append(record["record_sha256"])
            assert {
                "operation_index": record["operation_index"],
                "operation_id": record["operation_id"],
                "opcode": record["opcode"],
                "template_id": record["template_id"],
                "source_anchor_id": record["source_anchor_id"],
                "schedule_entry_sha256": record["schedule_entry_sha256"],
            } == {
                "operation_index": chain["operation_index"],
                "operation_id": chain["operation_id"],
                "opcode": chain["opcode"],
                "template_id": chain["template_id"],
                "source_anchor_id": chain["source_anchor_id"],
                "schedule_entry_sha256": chain["schedule_entry_sha256"],
            }
            record_core = {
                key: value for key, value in record.items()
                if key not in {"record_id", "record_sha256"}
            }
            assert record["record_sha256"] == sha_bytes(
                RECORD_DOMAIN + b"\x00" + canonical(record_core)
            )
            assert record["record_id"] == "sha256:" + record["record_sha256"]
            escalation = record["escalation"]
            assert escalation["attempt_index"] == index_in_chain
            calls = record["can_round_calls"]
            assert [call["endpoint_role"] for call in calls] == ["lower-rndd", "upper-rndu"]
            assert [call["source_mode"] for call in calls] == ["MPFR_RNDD", "MPFR_RNDU"]
            assert [call["target_mode"] for call in calls] == ["MPFR_RNDN", "MPFR_RNDN"]
            assert [call["target_precision"] for call in calls] == [24, 24]
            if index_in_chain == 0:
                assert record["working_precision_bits"] == 128
                assert escalation["predecessor_record_sha256"] is None
                assert escalation["predecessor_precision_bits"] is None
            else:
                previous = records[index_in_chain - 1]
                assert escalation["predecessor_record_sha256"] == previous["record_sha256"]
                assert escalation["predecessor_precision_bits"] == previous["working_precision_bits"]
                assert record["working_precision_bits"] == 2 * previous["working_precision_bits"]
            if record["record_kind"] != "terminal":
                assert not escalation["terminal"]
                assert escalation["terminal_reason"] == "escalate-precision"
                assert [call["result"] for call in calls] == [False, False]
                assert [call["selected_f32_word"] for call in calls] == [None, None]
                assert record["selected_f32_word"] is None
            else:
                assert escalation["terminal"]
                assert escalation["terminal_reason"] in {"can-round-proved", "exact-representable"}
                assert [call["result"] for call in calls] == [True, True]
                derived = selected_word_from_rounding_record(record)
                assert (
                    calls[0]["selected_f32_word"]
                    == calls[1]["selected_f32_word"]
                    == record["selected_f32_word"]
                    == derived
                )
    assert len(all_record_ids) == len(set(all_record_ids))
    assert len(all_record_digests) == len(set(all_record_digests))
    assert json.loads(resolve(carrier["chain_index_artifact"])) == chain_index_value(
        schedule, chains
    )


def check_built_closure(closure: dict, result_commit: str) -> None:
    event = json.loads(resolve(closure["event_bytes"]))
    payload = event["payload"]
    candidate = json.loads(resolve(closure["reviewed_candidate_manifest"]))
    packet = json.loads(resolve(closure["reviewed_packet_snapshot"]))
    dag = json.loads(resolve(closure["git_dag"]))
    assert event["id"] == closure["event_id"]
    assert event["kind"] == closure["event_kind"] == "referee"
    assert payload["review_kind"] == closure["review_kind"] == "built_rig"
    assert payload["verdict"] == closure["verdict"] == "PASS"
    assert event["actor"] == closure["actor"] == packet["roles"]["built_rig_referee"]
    assert event["actor"] not in {packet["roles"]["author"], packet["roles"]["builder"]}
    assert payload["role"] == closure["payload_role"] == "built_rig_referee"
    assert payload["reviewed_commit"] == closure["reviewed_commit"] == candidate["candidate_commit"]
    derived_tree = hashlib.sha1(("tree:" + candidate["candidate_commit"]).encode()).hexdigest()
    assert closure["derived_reviewed_tree"] == candidate["candidate_tree"] == derived_tree == CANDIDATE_TREE
    assert payload["report"] == closure["report_path"]
    report_bytes = resolve_path(payload["report"])
    assert payload["sha256"] == closure["report_sha256"] == sha_bytes(report_bytes)
    assert [row["gate_role"] for row in candidate["artifact_bindings"]] == BUILT_GATE_ROLES
    expected_receipts = [row["receipt_event_id"] for row in candidate["artifact_bindings"]]
    assert candidate["artifact_receipt_ids"] == expected_receipts
    matching_rows = [row for row in packet["artifacts"] if row["candidate_commit"] == candidate["candidate_commit"] and row["candidate_tree"] == candidate["candidate_tree"] and row["status"] == "present"]
    assert [row["gate_role"] for row in matching_rows] == BUILT_GATE_ROLES
    packet_receipts = [row["receipt_event_id"] for row in matching_rows]
    assert expected_receipts == packet_receipts
    assert payload["artifact_receipt_ids"] == closure["bound_receipt_ids"] == expected_receipts
    assert event["commit"] == closure["event_payload_commit"]
    expected_content = foundation_event_content_sha256(event)
    assert event["content_sha256"] == expected_content
    derived_ancestor = is_ancestor(dag, closure["event_introduction_commit"], result_commit)
    assert is_ancestor(dag, event["commit"], closure["event_introduction_commit"])
    derived_distinct = event["actor"] not in {packet["roles"]["author"], packet["roles"]["builder"]}
    assert closure["ancestor_of_result_commit"] is derived_ancestor is True
    assert closure["actor_distinct_from_author"] is derived_distinct is True


def check_authority_closure(closure: dict, result_commit: str) -> dict:
    transition = json.loads(resolve(closure["transition_event"]["event_bytes"]))
    transition_view = closure["transition_event"]
    payload = transition["payload"]
    dag = json.loads(resolve(closure["git_dag"]))
    assert transition["id"] == transition_view["event_id"]
    assert transition["kind"] == transition_view["event_kind"] == "transition"
    assert payload["from"] == transition_view["from_stage"] == "ready_to_fire"
    assert payload["to"] == transition_view["to_stage"] == "running"
    assert payload["role"] == transition_view["actor_role"] == "executor"
    assert transition["actor"] == transition_view["actor"]
    assert payload["reason"] == transition_view["reason"]
    assert transition["commit"] == transition_view["event_payload_commit"]
    expected_content = foundation_event_content_sha256(transition)
    assert transition["content_sha256"] == transition_view["event_content_sha256"] == expected_content
    packet = json.loads(resolve(closure["packet_snapshot"]))
    assert packet["id"] == "PHY-TOPOLOGY-INSTRUMENT-CONTRACT" and packet["stage"] == "running"
    assert packet["roles"]["executor"] == transition["actor"]
    derived_ancestor = is_ancestor(dag, closure["transition_introduction_commit"], result_commit)
    assert is_ancestor(dag, transition["commit"], closure["transition_introduction_commit"])
    derived_distinct = transition["actor"] not in {packet["roles"]["builder"], packet["roles"]["built_rig_referee"], packet["roles"]["referee"]}
    assert transition_view["ancestor_of_result_commit"] is derived_ancestor is True
    assert transition_view["actor_distinct_from_builder_and_referee"] is derived_distinct is True
    matching = [row for row in packet["artifacts"] if row["receipt_event_id"] == closure["verified_execution_manifest_receipt_id"]]
    assert len(matching) == 1
    row = matching[0]
    assert row["gate_role"] == "execution_manifest" and row["status"] == "verified"
    manifest_bytes = resolve(closure["execution_manifest"])
    assert row["path"] == closure["execution_manifest"]["path"]
    assert row["sha256"] == sha_bytes(manifest_bytes) == closure["execution_manifest"]["sha256"]
    assert row["bytes"] == len(manifest_bytes)
    manifest = json.loads(manifest_bytes)
    assert manifest["candidate_commit"] == closure["candidate_commit"]
    assert manifest["candidate_tree"] == closure["candidate_tree"]
    assert manifest["input_manifest_id"] == closure["input_manifest_id"]
    assert manifest["signed_invocation_sha256"] == closure["signed_invocation_sha256"]
    for field in ("source_closure_sha256", "configuration_sha256", "toolchain_sha256", "seeds_sha256", "policy_sha256", "exact_command_sha256"):
        assert manifest[field] == closure[field]
    assert manifest["exact_command_sha256"] == sha_bytes(canonical(manifest["exact_command"]))
    assert manifest["capability"] == closure["capability"] == "one-exact-execution-manifest-and-signed-invocation"
    assert manifest["execution_authorized"] is True and closure["all_join_checks_pass"] is True
    return manifest


def structured_payload(item: dict, role: str) -> dict:
    payload = json.loads(resolve(item))
    assert isinstance(payload, dict) and payload.get("role") == role
    return payload


def check_s0_machinery(carrier: dict, certificate_status: str) -> None:
    expected_valid = certificate_status != "S0_CERTIFICATE_INVALID"
    assert structured_payload(carrier["triviality_input"], "triviality-input")["degree"] == 0
    assert structured_payload(carrier["triviality_certificate"], "triviality-certificate")["valid"] is expected_valid
    replay = structured_payload(carrier["triviality_replay"], "triviality-replay")
    assert replay["valid"] is expected_valid and replay["degree"] == 0
    construction = structured_payload(carrier["interval_construction"], "interval-construction")
    certificate = structured_payload(carrier["interval_certificate"], "interval-certificate")
    interval_replay = structured_payload(carrier["interval_replay"], "interval-replay")
    bounds = [(item["lower"], item["upper"]) for item in (construction, certificate, interval_replay)]
    assert bounds[0] == bounds[1] == bounds[2] and bounds[0][0] <= bounds[0][1]
    derived_contains_zero = bounds[0][0] <= 0 <= bounds[0][1]
    assert certificate["valid"] is interval_replay["valid"] is expected_valid
    assert certificate["contains_zero"] is interval_replay["contains_zero"] is derived_contains_zero
    derived_classification = (
        ("S0_CONTAINS_ZERO" if derived_contains_zero else "S0_EXCLUDES_ZERO")
        if expected_valid else "S0_CERTIFICATE_INVALID"
    )
    assert structured_payload(carrier["classification_record"], "classification")["value"] == derived_classification
    assert carrier["triviality_replay_valid"] is carrier["interval_replay_valid"] is expected_valid
    assert carrier["classification"] == derived_classification


def check_k0_machinery(carrier: dict, certificate_status: str) -> None:
    expected_valid = certificate_status != "K0_REPLAY_INVALID"
    assert structured_payload(carrier["contiguity_input"], "contiguity-input")["expected_degree"] == 0
    assert structured_payload(carrier["contiguity_certificate"], "contiguity-certificate")["valid"] is expected_valid
    assert structured_payload(carrier["contiguity_replay"], "contiguity-replay")["valid"] is expected_valid
    assert structured_payload(carrier["chain_input"], "chain-input")["expected_degree"] == 0
    assert structured_payload(carrier["chain_certificate"], "chain-certificate")["valid"] is expected_valid
    assert structured_payload(carrier["chain_replay"], "chain-replay")["valid"] is expected_valid
    assert structured_payload(carrier["signed_preimage_trace"], "signed-preimage")["valid"] is expected_valid
    estimator = structured_payload(carrier["estimator_result"], "estimator-result")
    assert estimator["replay_valid"] is expected_valid and estimator["observed_degree"] == carrier["observed_degree"]
    expected_classification = carrier["classification"] if expected_valid else "K0_REPLAY_INVALID"
    if expected_valid:
        assert expected_classification in {"K0_ESTIMATOR_MATCH", "K0_ESTIMATOR_MISMATCH"}
    assert structured_payload(carrier["classification_record"], "classification")["value"] == expected_classification
    assert carrier["contiguity_replay_valid"] is carrier["chain_replay_valid"] is expected_valid
    assert carrier["signed_preimage_valid"] is carrier["estimator_replay_valid"] is expected_valid
    assert carrier["expected_degree"] == 0
    assert carrier["classification"] == expected_classification
    if expected_valid:
        assert (carrier["observed_degree"] == 0) == (carrier["classification"] == "K0_ESTIMATOR_MATCH")


def check_result(value: dict) -> None:
    assert ACTIVE_VALIDATOR is not None
    assert value["manifest_id"] == internal_manifest_id(value)
    binding = value["input_binding"]
    resolved_input = json.loads(resolve(value["input_manifest"]))
    assert not list(ACTIVE_VALIDATOR.iter_errors(resolved_input))
    assert resolved_input["manifest_id"] == internal_manifest_id(resolved_input) == binding["resolved_input_manifest_id"]
    if resolved_input["manifest_phase"] == "input-cohort-manifest":
        assert value["result_phase"] in {"machinery-invalid-prefix", "machinery-validation"}
        assert binding["resolved_control_id"] == value["control_id"] == "MACHINERY-COHORT-74"
        assert binding["resolved_instrument_track"] == value["instrument_track"] == "machinery-both-tracks"
        assert binding["resolved_fixture_class"] == "exact-59-current-plus-15-successor"
        assert binding["resolved_mode"] is None and binding["resolved_subdivision_level"] is None
        ids = resolved_input["input_manifest_ids"]
        assert len(ids) == len(set(ids)) == 74
        assert len(resolved_input["input_manifests"]) == 74
        for expected_id, item in zip(ids, resolved_input["input_manifests"]):
            member = json.loads(resolve(item))
            assert not list(ACTIVE_VALIDATOR.iter_errors(member))
            assert member["manifest_phase"] == "input-manifest"
            assert member["manifest_id"] == internal_manifest_id(member) == expected_id
    else:
        assert resolved_input["manifest_phase"] == "input-manifest"
        assert binding["resolved_control_id"] == value["control_id"] == resolved_input["control_id"]
        assert binding["resolved_instrument_track"] == value["instrument_track"] == resolved_input["instrument_track"]
        assert binding["resolved_fixture_class"] == resolved_input["fixture_class"]
        expected_mode = None if resolved_input["current_input"] is None else resolved_input["current_input"]["mode"]
        assert binding["resolved_mode"] == expected_mode
        assert binding["resolved_subdivision_level"] == resolved_input["subdivision_level"]
        if value["result_phase"] == "current-science":
            assert resolved_input["control_id"] == "S0-SMOOTH-PERIODIC-RZ"
            assert resolved_input["fixture_class"] == "smooth-trivial-null" and expected_mode == "gauge-dressed-normative"
            assert resolved_input["subdivision_level"] is None
        else:
            assert value["result_phase"] == "successor-science"
            assert resolved_input["control_id"] == "K0-STAR-NONCONSTANT" and resolved_input["fixture_class"] == "known-degree-zero"
            assert resolved_input["subdivision_level"] in {0, 1, 2}
    identities = artifact_identities(value["outputs"])
    paths = [path for path, _ in identities]
    digests = [digest for _, digest in identities]
    assert len(paths) == len(set(paths))
    assert len(digests) == len(set(digests))
    check_built_closure(value["built_rig_pass_closure"], value["result_commit"])
    execution_manifest = check_authority_closure(value["execution_authority_closure"], value["result_commit"])
    assert value["candidate_commit"] == value["execution_authority_closure"]["candidate_commit"] == value["built_rig_pass_closure"]["reviewed_commit"]
    assert value["candidate_tree"] == value["execution_authority_closure"]["candidate_tree"] == value["built_rig_pass_closure"]["derived_reviewed_tree"]
    assert value["execution_authority_closure"]["input_manifest_id"] == binding["resolved_input_manifest_id"]
    assert value["execution_authority_closure"]["signed_invocation_sha256"] == value["signed_invocation"]["sha256"]
    signed_invocation = json.loads(resolve(value["signed_invocation"]))
    assert signed_invocation["candidate_commit"] == value["candidate_commit"]
    assert signed_invocation["candidate_tree"] == value["candidate_tree"]
    assert signed_invocation["input_manifest_id"] == binding["resolved_input_manifest_id"]
    source_closure = json.loads(resolve(value["source_closure_manifest"]))
    assert source_closure == {"candidate_commit": value["candidate_commit"], "candidate_tree": value["candidate_tree"], "closure_complete": True}
    digest_joins = {
        "source_closure_sha256": value["source_closure_manifest"]["sha256"],
        "configuration_sha256": value["configuration"]["sha256"],
        "toolchain_sha256": value["toolchain_receipt"]["sha256"],
        "seeds_sha256": value["seeds"]["sha256"],
        "policy_sha256": value["policy_manifest"]["sha256"],
    }
    for field, expected in digest_joins.items():
        assert signed_invocation[field] == execution_manifest[field] == expected
    assert signed_invocation["exact_command"] == execution_manifest["exact_command"] == value["exact_command"]
    assert execution_manifest["exact_command_sha256"] == sha_bytes(canonical(value["exact_command"]))
    if value["result_phase"] == "machinery-validation":
        input_ids = json.loads(resolve(value["outputs"]["input_cohort_74"]))
        assert input_ids == resolved_input["input_manifest_ids"]
        for mutation_id in MUTATION_IDS:
            transaction = json.loads(resolve(value["outputs"][f"mutation_{mutation_id}"]))
            assert transaction["supervisor"]["input_manifest_ids"] == input_ids
            check_transaction(transaction)
        s0_ids = [manifest_id for manifest_id, item in zip(input_ids, resolved_input["input_manifests"]) if json.loads(resolve(item))["control_id"] == "S0-SMOOTH-PERIODIC-RZ"]
        k0_ids = [manifest_id for manifest_id, item in zip(input_ids, resolved_input["input_manifests"]) if json.loads(resolve(item))["control_id"] == "K0-STAR-NONCONSTANT"]
        assert value["outputs"]["s0_control_result"]["input_manifest_id"] in s0_ids
        assert value["outputs"]["k0_star_control_result"]["input_manifest_id"] in k0_ids
        check_s0_machinery(value["outputs"]["s0_control_result"], value["certificate_replay_status"])
        check_k0_machinery(value["outputs"]["k0_star_control_result"], value["certificate_replay_status"])
    elif value["result_phase"] in {"current-science", "successor-science"}:
        machinery = json.loads(resolve(value["outputs"]["machinery_result_manifest"]))
        assert machinery["result_phase"] == "machinery-validation"
        assert machinery["machinery_token"] == "TOPOLOGY_MACHINERY_VALID"
        check_result(machinery)
        carrier_role = "s0_control_result" if value["result_phase"] == "current-science" else "k0_star_control_result"
        assert machinery["outputs"][carrier_role]["input_manifest_id"] == binding["resolved_input_manifest_id"]
        if value["result_phase"] == "current-science":
            triviality = structured_payload(value["outputs"]["s0_triviality_replay"], "triviality-replay")
            interval = structured_payload(value["outputs"]["s0_interval_certificate"], "interval-certificate")
            classification = structured_payload(value["outputs"]["s0_classification"], "classification")["value"]
            assert triviality["valid"] and triviality["degree"] == 0 and interval["valid"]
            assert interval["lower"] <= interval["upper"]
            derived_contains_zero = interval["lower"] <= 0 <= interval["upper"]
            derived_classification = "S0_CONTAINS_ZERO" if derived_contains_zero else "S0_EXCLUDES_ZERO"
            assert interval["contains_zero"] is derived_contains_zero
            assert classification == derived_classification == value["scientific_null_status"] == machinery["outputs"][carrier_role]["classification"]
            expected_token = "CURRENT_METER_NULL_VALID" if derived_contains_zero else "CURRENT_METER_NULL_INVALID"
            assert value["scientific_token"] == expected_token
        else:
            signed = structured_payload(value["outputs"]["successor_signed_preimage_trace"], "signed-preimage")
            degree = structured_payload(value["outputs"]["successor_degree_result"], "estimator-result")
            contiguity = structured_payload(value["outputs"]["k0_star_contiguity_replay"], "contiguity-replay")
            chain = structured_payload(value["outputs"]["k0_star_chain_replay"], "chain-replay")
            classification = structured_payload(value["outputs"]["k0_star_classification"], "classification")["value"]
            assert signed["valid"] and degree["replay_valid"] and contiguity["valid"] and chain["valid"] and chain["boundary_zero"]
            assert degree["observed_degree"] == machinery["outputs"][carrier_role]["observed_degree"]
            assert classification == value["scientific_null_status"] == machinery["outputs"][carrier_role]["classification"]
            expected_token = "TOPOLOGY_INSTRUMENT_VALID" if degree["observed_degree"] == 0 else "SUCCESSOR_ESTIMATOR_K0_MISMATCH"
            assert value["scientific_token"] == expected_token
    if value["result_phase"] == "current-science":
        check_mpfr(
            value["outputs"]["mpfr_proof_records"],
            binding["resolved_input_manifest_id"],
        )


def derive_neighbors(n_nodes: int, src: list[int], dst: list[int]) -> tuple[list[list[int]], list[dict]]:
    assert len(src) == len(dst)
    neighbors = [[] for _ in range(n_nodes)]
    trace = []
    for edge, (i, j) in enumerate(zip(src, dst)):
        append = j not in neighbors[i]
        if append:
            neighbors[i].append(j)
        trace.append({"edge": edge, "i": i, "j": j, "append": append})
    return neighbors, trace


def marked_json(text: str, start: str, end: str):
    assert text.count(start) == text.count(end) == 1
    return json.loads(text.split(start, 1)[1].split(end, 1)[0])


def main() -> None:
    global ACTIVE_VALIDATOR
    SYNTHETIC_STORE.clear()
    INPUT_ARTIFACTS_BY_ID.clear()
    schema = load_json(SCHEMA_PATH)
    catalog = load_json(CATALOG_PATH)
    negative = load_json(NEGATIVE_PATH)
    orchestrator = load_json(ORCHESTRATOR_PATH)
    packet = load_json(PACKET_PATH)
    claim = load_json(CLAIM_PATH)
    prereg = PREREG_PATH.read_text(encoding="utf-8")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    ACTIVE_VALIDATOR = validator

    initial_failure = marked_json(
        prereg,
        "<!-- INITIAL_SCHEMA_FAILURE_JSON\n",
        "\nEND_INITIAL_SCHEMA_FAILURE_JSON -->",
    )
    assert initial_failure == {
        "attempt": "first-v2.4-static-schema-regression",
        "exit_code": 1,
        "object": "K0-STAR-NONCONSTANT-positive-input",
        "schema_layer": "top-level-oneOf-via-nested-composition",
        "cause": "generic-successor-token-conditional-collided-with-K0-star-specialized-both-way-token-tuple",
        "machinery_ran": False,
        "science_ran": False,
        "repair": "exclude-K0-STAR-NONCONSTANT-from-the-generic-successor-token-conditional-and-retain-its-specialized-exact-token-tuple",
        "pass_scope": "post-repair-only-not-retroactive-erasure",
    }
    post_refactor_failures = marked_json(
        prereg,
        "<!-- POST_REFACTOR_STATIC_FAILURES_JSON\n",
        "\nEND_POST_REFACTOR_STATIC_FAILURES_JSON -->",
    )
    assert post_refactor_failures == [{
        "attempt": "post-refactor-static-regression-1",
        "exit_code": 1,
        "failure": "authority-packet-snapshot-byte-hash-resolution-assertion",
        "cause": "input-id-only-authority-path-aliased-different-phase-binding-bytes",
        "machinery_ran": False,
        "science_ran": False,
        "repair": "full-canonical-authority-preimage-address-plus-unequal-path-collision-rejection-and-same-input-different-phase-regression",
        "pass_scope": "future-post-repair-only-not-retroactive-erasure",
    }]
    author_repair_findings = marked_json(
        prereg,
        "<!-- AUTHOR_REPAIR_FINDINGS_JSON\n",
        "\nEND_AUTHOR_REPAIR_FINDINGS_JSON -->",
    )
    assert author_repair_findings == [
        {
            "id": "AR1-S0-BOUNDS-DERIVED-SIGN",
            "review_class": "replacement-read-only-consistency-review",
            "prior_defect": "excluding-scenario-reused-minus-one-to-one-and-trusted-stored-boolean-or-label",
            "repair": "use-one-to-two-excluding-bounds-require-construction-certificate-replay-agreement-and-derive-sign-from-bounds-plus-validity",
            "attacks": ["boolean-vs-bounds", "label-vs-bounds", "certificate-vs-construction-replay-bounds"],
            "machinery_ran": False,
            "science_ran": False,
        },
        {
            "id": "AR2-MPFR-TERMINAL-CHAIN",
            "review_class": "replacement-read-only-consistency-review",
            "prior_defect": "duplicate-terminals-and-records-after-terminal-were-not-closed",
            "repair": "exactly-one-terminal-terminal-last-prior-calls-false-and-escalating-terminal-calls-true",
            "attacks": ["duplicate-terminal", "post-terminal-record"],
            "machinery_ran": False,
            "science_ran": False,
        },
    ]
    nonofficial_finding = marked_json(
        prereg,
        "<!-- NONOFFICIAL_V2_4_FINDING_JSON\n",
        "\nEND_NONOFFICIAL_V2_4_FINDING_JSON -->",
    )
    assert nonofficial_finding == {
        "authority": "nonofficial-read-only-adversarial-author-input",
        "official_referee_event": None,
        "finding": "v2.4-carrier-schedule-singleton-atan-ratio-and-global-one-terminal-contradiction",
        "falsifier": "favorable-S0-schema-and-semantic-valid-without-matrix-trace-numerator-denominator-prefix-normalization-rounding-chains",
        "v2_4_candidate_commit": "3d6774ed8aa4d5b7b911859f9da685819a6c34a6",
        "amendment_scope": "new-v2.6-bytes-only",
        "execution_ran": False,
        "science_ran": False,
    }
    tooling_miss = marked_json(
        prereg,
        "<!-- V2_6_TOOLING_MISS_JSON\n",
        "\nEND_V2_6_TOOLING_MISS_JSON -->",
    )
    assert tooling_miss == {
        "attempt": "system-python-digest-only-module-import",
        "exit_code": 1,
        "error": "ModuleNotFoundError: No module named 'jsonschema'",
        "validator_ran": False,
        "topology_machinery_ran": False,
        "authorized_retry_interpreter": "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python",
        "authorized_retry_python": "3.11.7",
        "retry_exit_code": 0,
        "derived_operation_count": 455,
        "derived_schedule_sha256": "05ad24491a52d5c7fe87ea5190fd3bb350cb5418a7a435febc78f1a4fb7f25ea",
    }

    fixed_branch_facts = artifact(
        "fixed-v2.6-three-edge-mixed-branch-facts.json",
        payload=canonical(expected_branch_facts_value(FIXED_SYNTHETIC_INPUT_ID)),
    )
    fixed_schedule = derive_source_operation_schedule(
        FIXED_SYNTHETIC_INPUT_ID, fixed_branch_facts
    )
    assert [row["branch_taken"] for row in expected_branch_facts_value(FIXED_SYNTHETIC_INPUT_ID)["pairs"]] == [True, False, True]
    assert fixed_schedule["operation_count"] == FIXED_EXPECTED_OPERATION_COUNT
    assert fixed_schedule["schedule_sha256"] == FIXED_EXPECTED_SCHEDULE_SHA256
    assert fixed_schedule["first_operation_id"] == FIXED_EXPECTED_FIRST_OPERATION_ID
    assert fixed_schedule["last_operation_id"] == FIXED_EXPECTED_LAST_OPERATION_ID
    fixed_ids = {entry["operation_id"] for entry in fixed_schedule["entries"]}
    assert all(operation_id in fixed_ids for operation_id in FIXED_REPRESENTATIVE_OPERATION_IDS)
    assert "op:pair:s000:a000:b002:e000:e002:ratio:div" not in fixed_ids
    assert "op:pair:s000:a000:b002:e000:e002:atan" not in fixed_ids
    assert "op:pair:s000:a000:b002:e000:e002:prefix:add" not in fixed_ids

    cohort_manifests, cohort_value, cohort_artifact = build_input_cohort(catalog, validator)
    input_ids = cohort_value["input_manifest_ids"]
    s0_manifest = next(value for value in cohort_manifests if value["control_id"] == "S0-SMOOTH-PERIODIC-RZ")
    k0_manifest = next(value for value in cohort_manifests if value["control_id"] == "K0-STAR-NONCONSTANT")
    s0_input_artifact = INPUT_ARTIFACTS_BY_ID[s0_manifest["manifest_id"]]
    k0_input_artifact = INPUT_ARTIFACTS_BY_ID[k0_manifest["manifest_id"]]

    # F2: exact control and detector identities.
    controls = {name: input_manifest(name) for name in ["S0-SMOOTH-PERIODIC-RZ", "CUT-POS-NEG", "BRANCH-ATAN-VS-ATAN2", "K0-STAR-NONCONSTANT"]}
    vectors = {name: detector_manifest(name) for name in ["DV-CURRENT-CONTRIBUTION-PREFIX", "DV-DEGREE-SIGNED-PREIMAGE"]}
    for name, value in {**controls, **vectors}.items():
        assert_valid(validator, name, value)

    bad = copy.deepcopy(controls["S0-SMOOTH-PERIODIC-RZ"]); del bad["current_input"]["s0_triviality_input"]; assert_invalid(validator, "S0 witness deleted", bad)
    bad = copy.deepcopy(controls["S0-SMOOTH-PERIODIC-RZ"]); bad["current_input"]["s0_triviality_input"] = None; assert_invalid(validator, "S0 witness null", bad)
    bad = copy.deepcopy(controls["S0-SMOOTH-PERIODIC-RZ"]); bad["control_id"] += "-TYPO"; assert_invalid(validator, "control suffix", bad)
    bad = copy.deepcopy(controls["S0-SMOOTH-PERIODIC-RZ"]); bad["instrument_track"] = "successor-oriented-degree"; assert_invalid(validator, "S0 wrong track", bad)
    bad = copy.deepcopy(controls["S0-SMOOTH-PERIODIC-RZ"]); bad["current_input"]["mode"] = "bare-diagnostic"; bad["current_input"]["gauge_links"] = None; bad["current_input"]["neighbor_derivation"] = neighbor_contract(); assert_invalid(validator, "S0 wrong mode", bad)
    bad = copy.deepcopy(controls["S0-SMOOTH-PERIODIC-RZ"]); bad["fixture_class"] = "identity-null"; assert_invalid(validator, "S0 wrong fixture", bad)
    for control_id in ("CUT-POS-NEG", "BRANCH-ATAN-VS-ATAN2"):
        bad = copy.deepcopy(controls[control_id]); del bad["current_input"]["scalar_adversary_input"]; assert_invalid(validator, f"{control_id} scalar deleted", bad)
        bad = copy.deepcopy(controls[control_id]); bad["current_input"]["scalar_adversary_input"] = None; assert_invalid(validator, f"{control_id} scalar null", bad)
        bad = copy.deepcopy(controls[control_id]); bad["fixture_class"] = "wrong"; assert_invalid(validator, f"{control_id} fixture spoof", bad)
    for field in ("k0_star_contiguity_input", "k0_star_chain_input"):
        bad = copy.deepcopy(controls["K0-STAR-NONCONSTANT"]); del bad["successor_input"][field]; assert_invalid(validator, f"K0 {field} deleted", bad)
        bad = copy.deepcopy(controls["K0-STAR-NONCONSTANT"]); bad["successor_input"][field] = None; assert_invalid(validator, f"K0 {field} null", bad)
    bad = copy.deepcopy(controls["K0-STAR-NONCONSTANT"]); bad["fixture_class"] = "known-degree-plus-one"; assert_invalid(validator, "K0 fixture spoof", bad)
    bad = copy.deepcopy(controls["K0-STAR-NONCONSTANT"]); bad["subdivision_level"] = None; assert_invalid(validator, "K0 missing level", bad)
    for detector_ids in (["M06"], ["M06", "M12", "M10"], ["M12", "M06"], ["M10"]):
        bad = copy.deepcopy(vectors["DV-CURRENT-CONTRIBUTION-PREFIX"]); bad["detector_ids"] = detector_ids; assert_invalid(validator, f"vector exact set {detector_ids}", bad)
    bad = copy.deepcopy(vectors["DV-DEGREE-SIGNED-PREIMAGE"]); bad["detector_ids"] = ["M06", "M12"]; assert_invalid(validator, "vector cross substitution", bad)

    # F3: every exact transaction is schema-valid and semantically first-false.
    baseline_evaluation = evaluate_predicates(baseline_probe_state(input_ids))
    assert list(baseline_evaluation) == PREDICATES and all(baseline_evaluation.values())
    for predicate in PREDICATES:
        tampered_evaluation = evaluate_predicates(tamper_exact_predicate(predicate, input_ids))
        false_predicates = [name for name in PREDICATES if not tampered_evaluation[name]]
        assert false_predicates == [predicate]
        assert all(tampered_evaluation[name] for name in PREDICATES[:PREDICATES.index(predicate)])

    for mutation_id in ("M04", "M08"):
        probe = construct_probe(mutation_id, input_ids)
        evaluation = evaluate_predicates(probe["mutated_state"])
        assert evaluation["P_SOURCE_CLOSURE"] is True and evaluation[FIRST_FALSE[mutation_id]] is False
        probe["mutated_state"]["source_closure"]["parent_child_id"] = mid("stale-source-parent")
        attacked = evaluate_predicates(probe["mutated_state"])
        assert next(name for name in PREDICATES if not attacked[name]) == "P_SOURCE_CLOSURE"
    m07_probe = construct_probe("M07", input_ids)
    m07_eval = evaluate_predicates(m07_probe["mutated_state"])
    assert m07_eval["P_GRAPH_SHAPE"] and m07_eval["P_REVERSE_LINK_CONVENTION"] and not m07_eval["C_RAW_MULTIPLICITY"]
    m11_probe = construct_probe("M11", input_ids)
    m11_eval = evaluate_predicates(m11_probe["mutated_state"])
    assert m11_eval["P_INVOCATION_AUTHORITY"] and not m11_eval["P_DEFAULT_NEGATIVE_COHORT"]
    attacked = copy.deepcopy(m11_probe["mutated_state"]); attacked["invocation_authority"]["nested_invocation_test_binding"] = sha_bytes(b"stale-nested-binding")
    assert next(name for name in PREDICATES if not evaluate_predicates(attacked)[name]) == "P_INVOCATION_AUTHORITY"
    attacked = copy.deepcopy(m11_probe["mutated_state"]); attacked["invocation_authority"]["outer_authority_test_binding"] = sha_bytes(b"stale-outer-authority")
    assert next(name for name in PREDICATES if not evaluate_predicates(attacked)[name]) == "P_INVOCATION_AUTHORITY"

    transactions = {mutation_id: mutation_envelope(mutation_id, input_ids) for mutation_id in MUTATION_IDS}
    for mutation_id, value in transactions.items():
        assert_valid(validator, mutation_id, value)
        check_transaction(value)
    bad = copy.deepcopy(transactions["M06"]); bad["ordered_predicate_replay"][0], bad["ordered_predicate_replay"][1] = bad["ordered_predicate_replay"][1], bad["ordered_predicate_replay"][0]; assert_invalid(validator, "predicate tuple reorder", bad)
    bad = copy.deepcopy(transactions["M06"]); bad["supervisor"]["mutation_ids"] = MUTATION_IDS[:-1]; assert_invalid(validator, "outer cohort deletion", bad)
    bad = copy.deepcopy(transactions["M06"]); bad["supervisor"]["input_manifest_ids"] = bad["supervisor"]["input_manifest_ids"][:-1]; assert_invalid(validator, "74 cohort deletion", bad)
    bad = copy.deepcopy(transactions["M06"]); bad["mutation_authority"]["launch_capability"] = True; assert_invalid(validator, "test signer launch scope", bad)
    bad = copy.deepcopy(transactions["M06"]); bad["applicability_frozen"] = False; assert_invalid(validator, "mutable applicability", bad)
    bad = copy.deepcopy(transactions["M06"]); bad["mutation_authority"]["signature"]["sha256"] = sha_bytes(b"wrong"); assert_semantic_reject("swapped signature", check_transaction, bad)
    bad = copy.deepcopy(transactions["M06"]); bad["mutation_authority"]["test_signer_identity"] = artifact("wrong-negative-test-signer"); assert_semantic_reject("swapped signer identity", check_transaction, bad)
    bad = copy.deepcopy(transactions["M06"]); bad["mutation_authority"]["authority_event"] = "20260718T000009Z-PHY-TOPOLOGY-INSTRUMENT-CONTRACT-decision-000000000009"; assert_semantic_reject("swapped test authority event", check_transaction, bad)
    bad = copy.deepcopy(transactions["M06"]); bad["transaction_id"] = mid("wrong-transaction"); assert_semantic_reject("swapped transaction", check_transaction, bad)
    bad = copy.deepcopy(transactions["M06"]); bad["baseline_manifest_id"] = mid("wrong-baseline"); assert_semantic_reject("swapped baseline", check_transaction, bad)
    bad = copy.deepcopy(transactions["M06"]); bad["mutation_authority"]["signed_preimage"]["candidate_commit"] = "9" * 40; unsigned = copy.deepcopy(bad); unsigned.pop("transaction_id"); bad["transaction_id"] = "sha256:" + sha_bytes(DOMAIN_TX.encode() + b"\x00" + canonical(unsigned)); assert_semantic_reject("swapped candidate", check_transaction, bad)
    bad = copy.deepcopy(transactions["M06"]); bad["bottom_up_rebinding"].pop(1); assert_semantic_reject("omitted rebind", check_transaction, bad)
    bad = copy.deepcopy(transactions["M06"]); later = PREDICATES.index(FIRST_FALSE["M06"]) + 1; bad["ordered_predicate_replay"][later].update(status="FIRST_FALSE", evaluated=True, mutated_pass=False); assert_semantic_reject("second false", check_transaction, bad)
    bad = copy.deepcopy(transactions["M06"]); bad["outcome_token"] = "NEGATIVE_CAUGHT:M07"; assert_invalid(validator, "wrong exact token", bad)
    bad = copy.deepcopy(transactions["M06"]); bad["intentionally_stale_fields"] = ["undeclared-stale-ancestor"]; assert_invalid(validator, "undeclared stale ancestor", bad)
    bad = copy.deepcopy(transactions["M06"]); stop = PREDICATES.index(FIRST_FALSE["M06"]); bad["ordered_predicate_replay"][stop]["mutated_pass"] = True; assert_semantic_reject("FIRST_FALSE pass contradiction", check_transaction, bad)

    # F1/F4: exact result carrier sets and reachable honest negative science.
    machinery_valid = result_manifest(
        schema, "machinery-validation", input_artifact=cohort_artifact, transactions=transactions, input_ids=input_ids,
        s0_input_id=s0_manifest["manifest_id"], k0_input_id=k0_manifest["manifest_id"],
    )
    machinery_artifact = artifact(
        "complete-machinery-result.json", payload=canonical(machinery_valid)
    )
    machinery_s0_negative = result_manifest(
        schema, "machinery-validation", input_artifact=cohort_artifact, transactions=transactions, input_ids=input_ids,
        s0_input_id=s0_manifest["manifest_id"], k0_input_id=k0_manifest["manifest_id"],
        machinery_s0_classification="S0_EXCLUDES_ZERO",
    )
    machinery_s0_negative_artifact = artifact(
        "complete-machinery-s0-excludes-zero.json", payload=canonical(machinery_s0_negative)
    )
    machinery_k0_mismatch = result_manifest(
        schema, "machinery-validation", input_artifact=cohort_artifact, transactions=transactions, input_ids=input_ids,
        s0_input_id=s0_manifest["manifest_id"], k0_input_id=k0_manifest["manifest_id"],
        machinery_k0_classification="K0_ESTIMATOR_MISMATCH",
    )
    machinery_k0_mismatch_artifact = artifact(
        "complete-machinery-k0-mismatch.json", payload=canonical(machinery_k0_mismatch)
    )
    results = {
        "early-invalid": result_manifest(schema, "machinery-invalid-prefix", input_artifact=cohort_artifact),
        "machinery-valid": machinery_valid,
        "machinery-s0-negative-scenario": machinery_s0_negative,
        "machinery-k0-mismatch-scenario": machinery_k0_mismatch,
        "s0-cert-invalid": result_manifest(schema, "machinery-validation", input_artifact=cohort_artifact, certificate="S0_CERTIFICATE_INVALID", transactions=transactions, input_ids=input_ids, s0_input_id=s0_manifest["manifest_id"], k0_input_id=k0_manifest["manifest_id"]),
        "k0-replay-invalid": result_manifest(schema, "machinery-validation", input_artifact=cohort_artifact, certificate="K0_REPLAY_INVALID", transactions=transactions, input_ids=input_ids, s0_input_id=s0_manifest["manifest_id"], k0_input_id=k0_manifest["manifest_id"]),
        "s0-valid-negative": result_manifest(schema, "current-science", input_artifact=s0_input_artifact, null_status="S0_EXCLUDES_ZERO", machinery_artifact=machinery_s0_negative_artifact),
        "s0-valid-positive": result_manifest(schema, "current-science", input_artifact=s0_input_artifact, null_status="S0_CONTAINS_ZERO", machinery_artifact=machinery_artifact),
        "k0-mismatch": result_manifest(schema, "successor-science", input_artifact=k0_input_artifact, null_status="K0_ESTIMATOR_MISMATCH", machinery_artifact=machinery_k0_mismatch_artifact),
        "k0-match": result_manifest(schema, "successor-science", input_artifact=k0_input_artifact, null_status="K0_ESTIMATOR_MATCH", machinery_artifact=machinery_artifact),
    }
    early_authority = results["early-invalid"]["execution_authority_closure"]
    machinery_authority = results["machinery-valid"]["execution_authority_closure"]
    assert early_authority["input_manifest_id"] == machinery_authority["input_manifest_id"]
    assert early_authority["signed_invocation_sha256"] != machinery_authority["signed_invocation_sha256"]
    assert early_authority["execution_manifest"]["path"] != machinery_authority["execution_manifest"]["path"]
    assert early_authority["packet_snapshot"]["path"] != machinery_authority["packet_snapshot"]["path"]
    for name, value in results.items():
        assert_valid(validator, name, value)
        check_result(value)
    assert results["s0-valid-negative"]["machinery_token"] == "TOPOLOGY_MACHINERY_VALID"
    assert results["s0-valid-negative"]["scientific_token"] == "CURRENT_METER_NULL_INVALID"
    assert results["k0-mismatch"]["machinery_token"] == "TOPOLOGY_MACHINERY_VALID"
    assert results["k0-mismatch"]["scientific_token"] == "SUCCESSOR_ESTIMATOR_K0_MISMATCH"
    for name in ("machinery-valid", "s0-valid-positive", "s0-valid-negative", "k0-match", "k0-mismatch"):
        for role in tuple(results[name]["outputs"]):
            bad = copy.deepcopy(results[name]); del bad["outputs"][role]; assert_invalid(validator, f"{name} carrier deletion {role}", bad)
    bad = copy.deepcopy(results["s0-valid-positive"]); bad["outputs"] = {"outcome_record": artifact("token-only")}; assert_invalid(validator, "token-only favorable", bad)
    bad = copy.deepcopy(results["s0-valid-positive"]); bad["outputs"]["current_total_result"] = copy.deepcopy(bad["outputs"]["current_site_results"]); assert_semantic_reject("output alias", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-positive"]); original = bad["outputs"]["current_site_results"]; bad["outputs"]["current_total_result"] = artifact("same-content-different-path", payload=resolve(original)); assert_semantic_reject("same content different path alias", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-positive"]); bad["control_id"] = "K0-STAR-NONCONSTANT"; assert_invalid(validator, "current result control spoof", bad)
    bad = copy.deepcopy(results["k0-mismatch"]); bad["scientific_token"] = "TOPOLOGY_INSTRUMENT_VALID"; assert_invalid(validator, "K0 mismatch favorable escape", bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["scientific_token"] = "CURRENT_METER_NULL_VALID"; assert_invalid(validator, "S0 excludes-zero favorable escape", bad)
    bad = copy.deepcopy(results["machinery-valid"]); bad["certificate_replay_status"] = "NOT_REACHED"; assert_invalid(validator, "complete machinery NOT_REACHED escape", bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["input_binding"]["resolved_control_id"] = "spoof"; assert_semantic_reject("result/input discriminant mismatch", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); spoofed = json.loads(resolve(bad["input_manifest"])); spoofed["manifest_id"] = mid("spoofed-internal-id"); bad["input_manifest"] = artifact("attack-valid-input-spoofed-internal-id.json", payload=canonical(spoofed)); bad["input_binding"]["resolved_input_manifest_id"] = spoofed["manifest_id"]; assert_semantic_reject("addressed valid input with spoofed internal manifest id", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["input_manifest"] = artifact("attack-generic-non-input.json", payload=canonical({"generic": "not-an-input-manifest"})); assert_semantic_reject("generic addressed bytes substituted for input", check_result, bad)
    bad = copy.deepcopy(results["machinery-valid"]); bad["outputs"]["s0_control_result"] = artifact("attack-opaque-s0-carrier"); assert_invalid(validator, "opaque S0 machinery carrier", bad)
    bad = copy.deepcopy(results["machinery-valid"]); bad["outputs"]["k0_star_control_result"]["classification_record"] = structured_artifact("attack-k0-classification", "classification", value="K0_ESTIMATOR_MISMATCH"); assert_semantic_reject("typed K0 classification replay mismatch", check_result, bad)
    bad = copy.deepcopy(results["machinery-s0-negative-scenario"]); replay = structured_payload(bad["outputs"]["s0_control_result"]["interval_replay"], "interval-replay"); replay["contains_zero"] = True; bad["outputs"]["s0_control_result"]["interval_replay"] = artifact("attack-s0-replay-boolean-vs-bounds.json", payload=canonical(replay)); assert_semantic_reject("S0 replay Boolean must derive from bounds", check_result, bad)
    bad = copy.deepcopy(results["machinery-s0-negative-scenario"]); bad["outputs"]["s0_control_result"]["classification"] = "S0_CONTAINS_ZERO"; bad["outputs"]["s0_control_result"]["classification_record"] = structured_artifact("attack-s0-label-vs-bounds.json", "classification", value="S0_CONTAINS_ZERO"); assert_semantic_reject("S0 machinery label must derive from bounds", check_result, bad)
    bad = copy.deepcopy(results["machinery-s0-negative-scenario"]); certificate_payload = structured_payload(bad["outputs"]["s0_control_result"]["interval_certificate"], "interval-certificate"); certificate_payload.update(lower=-1, upper=1, contains_zero=True); bad["outputs"]["s0_control_result"]["interval_certificate"] = artifact("attack-s0-certificate-bounds-disagree.json", payload=canonical(certificate_payload)); assert_semantic_reject("S0 construction certificate replay bounds agree", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["outputs"]["machinery_result_manifest"] = machinery_artifact; assert_semantic_reject("S0 science sign must match machinery ancestor", check_result, bad)
    bad = copy.deepcopy(results["k0-mismatch"]); bad["outputs"]["machinery_result_manifest"] = machinery_artifact; assert_semantic_reject("K0 science sign must match machinery ancestor", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["outputs"]["s0_classification"] = artifact("attack-generic-s0-science-sign"); assert_semantic_reject("generic S0 artifact cannot assert sign", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); interval_payload = structured_payload(bad["outputs"]["s0_interval_certificate"], "interval-certificate"); interval_payload["contains_zero"] = True; bad["outputs"]["s0_interval_certificate"] = artifact("attack-science-s0-boolean-vs-bounds.json", payload=canonical(interval_payload)); assert_semantic_reject("science S0 Boolean must derive from bounds", check_result, bad)
    bad = copy.deepcopy(results["k0-mismatch"]); bad["outputs"]["k0_star_classification"] = structured_artifact("attack-k0-science-sign", "classification", value="K0_ESTIMATOR_MATCH"); assert_semantic_reject("K0 science classification mismatch", check_result, bad)

    # Exact global-e first-occurrence neighbor semantics.
    neighbors, trace = derive_neighbors(3, [1, 0, 1, 1, 0, 2], [2, 2, 0, 2, 1, 1])
    assert neighbors == [[2, 1], [2, 0], [1]]
    assert [row["append"] for row in trace] == [True, True, True, False, True, True]

    # Event and MPFR typed-carrier attacks.
    bad = copy.deepcopy(results["s0-valid-negative"]); del bad["built_rig_pass_closure"]["event_bytes"]; assert_invalid(validator, "built event bytes deleted", bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["built_rig_pass_closure"]["actor_distinct_from_author"] = False; assert_invalid(validator, "built actor separation", bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["execution_authority_closure"]["all_join_checks_pass"] = False; assert_invalid(validator, "transition without authority closure", bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["built_rig_pass_closure"]["report_sha256"] = sha_bytes(b"wrong-report"); assert_semantic_reject("built report digest swap", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["built_rig_pass_closure"]["actor"] = "synthetic-author"; assert_semantic_reject("built actor swap", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["built_rig_pass_closure"]["derived_reviewed_tree"] = "9" * 40; assert_semantic_reject("reviewed tree swap", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["built_rig_pass_closure"]["bound_receipt_ids"] = EXPECTED_BUILT_RECEIPTS[:1]; assert_semantic_reject("built receipt subset", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); dag = json.loads(resolve(bad["built_rig_pass_closure"]["git_dag"])); dag["parents"][RESULT_COMMIT] = []; bad["built_rig_pass_closure"]["git_dag"] = artifact("attack-built-dag.json", payload=canonical(dag)); assert_semantic_reject("built ancestry derived from DAG", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); built_packet = json.loads(resolve(bad["built_rig_pass_closure"]["reviewed_packet_snapshot"])); built_packet["roles"]["author"] = built_packet["roles"]["built_rig_referee"]; bad["built_rig_pass_closure"]["reviewed_packet_snapshot"] = artifact("attack-built-role-map.json", payload=canonical(built_packet)); assert_semantic_reject("built actor distinctness derived from packet roles", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"])
    tampered_event = json.loads(resolve(bad["built_rig_pass_closure"]["event_bytes"])); tampered_event["content_sha256"] = sha_bytes(b"wrong-event-core")
    bad["built_rig_pass_closure"]["event_bytes"] = artifact("attack-built-event-content.json", payload=canonical(tampered_event)); assert_semantic_reject("built event content hash", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"])
    subset_event = json.loads(resolve(bad["built_rig_pass_closure"]["event_bytes"])); subset_event["payload"]["artifact_receipt_ids"] = EXPECTED_BUILT_RECEIPTS[:1]; subset_event["content_sha256"] = foundation_event_content_sha256(subset_event)
    bad["built_rig_pass_closure"]["event_bytes"] = artifact("attack-built-event-subset.json", payload=canonical(subset_event)); bad["built_rig_pass_closure"]["bound_receipt_ids"] = EXPECTED_BUILT_RECEIPTS[:1]; assert_semantic_reject("built event+closure receipt subset", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"])
    transition_event = json.loads(resolve(bad["execution_authority_closure"]["transition_event"]["event_bytes"])); transition_event["payload"]["from"] = "proposed"; transition_event["content_sha256"] = foundation_event_content_sha256(transition_event)
    bad["execution_authority_closure"]["transition_event"]["event_bytes"] = artifact("attack-transition-stage.json", payload=canonical(transition_event)); assert_semantic_reject("transition stage bytes", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"])
    packet_snapshot = json.loads(resolve(bad["execution_authority_closure"]["packet_snapshot"])); packet_snapshot["artifacts"] = []
    bad["execution_authority_closure"]["packet_snapshot"] = artifact("attack-packet-snapshot.json", payload=canonical(packet_snapshot)); assert_semantic_reject("packet snapshot receipt deletion", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"])
    execution_manifest = json.loads(resolve(bad["execution_authority_closure"]["execution_manifest"])); execution_manifest["input_manifest_id"] = mid("wrong-authority-input")
    attacked_execution = artifact("attack-execution-manifest.json", payload=canonical(execution_manifest)); bad["execution_authority_closure"]["execution_manifest"] = attacked_execution; bad["execution_authority_closure"]["input_manifest_id"] = execution_manifest["input_manifest_id"]
    packet_snapshot = json.loads(resolve(bad["execution_authority_closure"]["packet_snapshot"])); packet_snapshot["artifacts"][0].update(path=attacked_execution["path"], sha256=attacked_execution["sha256"], bytes=attacked_execution["bytes"]); bad["execution_authority_closure"]["packet_snapshot"] = artifact("attack-execution-input-packet.json", payload=canonical(packet_snapshot)); assert_semantic_reject("execution invocation binding", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); dag = json.loads(resolve(bad["execution_authority_closure"]["git_dag"])); dag["parents"][RESULT_COMMIT] = []; bad["execution_authority_closure"]["git_dag"] = artifact("attack-authority-dag.json", payload=canonical(dag)); assert_semantic_reject("execution ancestry derived from DAG", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); running_packet = json.loads(resolve(bad["execution_authority_closure"]["packet_snapshot"])); running_packet["roles"]["builder"] = running_packet["roles"]["executor"]; bad["execution_authority_closure"]["packet_snapshot"] = artifact("attack-executor-role-map.json", payload=canonical(running_packet)); assert_semantic_reject("executor distinctness derived from packet roles", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["candidate_commit"] = "8" * 40; assert_semantic_reject("result candidate cross join", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["source_closure_manifest"] = artifact("attack-source-closure.json", payload=canonical({"candidate_commit": "8" * 40, "candidate_tree": CANDIDATE_TREE, "closure_complete": True})); assert_semantic_reject("source closure candidate join", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); bad["configuration"] = artifact("attack-configuration"); assert_semantic_reject("configuration execution-manifest join", check_result, bad)
    bad = copy.deepcopy(results["s0-valid-negative"]); invocation = json.loads(resolve(bad["signed_invocation"])); invocation["input_manifest_id"] = mid("wrong-signed-input"); bad["signed_invocation"] = artifact("attack-signed-invocation.json", payload=canonical(invocation)); assert_semantic_reject("signed invocation exact bytes join", check_result, bad)
    # V2.6 exact source-operation coverage and per-operation-chain attacks.
    bad = copy.deepcopy(results["s0-valid-negative"])
    terminal = bad["outputs"]["mpfr_proof_records"]["operation_chains"][0]["records"][-1]
    del terminal["can_round_calls"][1]
    assert_invalid(validator, "upper can-round call deleted", bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    terminal = bad["outputs"]["mpfr_proof_records"]["operation_chains"][0]["records"][-1]
    terminal["can_round_calls"][0], terminal["can_round_calls"][1] = terminal["can_round_calls"][1], terminal["can_round_calls"][0]
    assert_invalid(validator, "can-round calls swapped", bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    terminal = bad["outputs"]["mpfr_proof_records"]["operation_chains"][0]["records"][-1]
    del terminal["dependency_manifest_sha256"]
    assert_invalid(validator, "MPFR dependency boundary deleted", bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    carrier = bad["outputs"]["mpfr_proof_records"]
    chain = carrier["operation_chains"][0]
    terminal = chain["records"][-1]
    terminal["escalation"]["predecessor_record_sha256"] = sha_bytes(b"wrong predecessor")
    rebind_record(terminal)
    rebind_chain(chain)
    rebind_mpfr_index(carrier, "attack-mpfr-predecessor-index")
    bind_internal_manifest_id(bad)
    assert_valid(validator, "MPFR wrong predecessor schema precondition", bad)
    assert_semantic_reject("MPFR predecessor swap", check_result, bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    terminal = bad["outputs"]["mpfr_proof_records"]["operation_chains"][0]["records"][-1]
    terminal["can_round_calls"][1]["result"] = False
    terminal["can_round_calls"][1]["selected_f32_word"] = None
    assert_invalid(validator, "terminal both can-round true", bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    carrier = bad["outputs"]["mpfr_proof_records"]
    chain = carrier["operation_chains"][0]
    terminal = chain["records"][-1]
    terminal["selected_f32_word"] = "3f7fffff"
    terminal["can_round_calls"][0]["selected_f32_word"] = "3f7fffff"
    terminal["can_round_calls"][1]["selected_f32_word"] = "3f7fffff"
    rebind_record(terminal)
    rebind_chain(chain)
    rebind_mpfr_index(carrier, "attack-mpfr-selection-index")
    bind_internal_manifest_id(bad)
    assert_valid(validator, "MPFR wrong selection schema precondition", bad)
    assert_semantic_reject("derived midpoint selection", check_result, bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    bad["outputs"]["mpfr_proof_records"]["chain_index_artifact"] = artifact("attack-mpfr-stale-index")
    bind_internal_manifest_id(bad)
    assert_semantic_reject("MPFR ordered chain/record index", check_result, bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    carrier = bad["outputs"]["mpfr_proof_records"]
    del carrier["operation_chains"][137]
    rebind_mpfr_index(carrier, "attack-mpfr-omitted-operation-index")
    bind_internal_manifest_id(bad)
    assert_valid(validator, "omitted operation schema precondition", bad)
    assert_semantic_reject("omitted required operation chain", check_result, bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    carrier = bad["outputs"]["mpfr_proof_records"]
    chain = carrier["operation_chains"][0]
    chain["records"].append(copy.deepcopy(chain["records"][-1]))
    rebind_chain(chain)
    rebind_mpfr_index(carrier, "attack-mpfr-duplicate-terminal-index")
    assert_invalid(validator, "duplicate terminal within one operation chain", bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    carrier = bad["outputs"]["mpfr_proof_records"]
    source_chain = carrier["operation_chains"][0]
    target_chain = carrier["operation_chains"][1]
    target_chain["records"][1] = copy.deepcopy(source_chain["records"][1])
    rebind_chain(target_chain)
    rebind_mpfr_index(carrier, "attack-mpfr-cross-operation-record-reuse-index")
    bind_internal_manifest_id(bad)
    assert_valid(validator, "cross-operation exact-record reuse schema precondition", bad)
    assert_semantic_reject("cross-operation exact-record reuse", check_result, bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    carrier = bad["outputs"]["mpfr_proof_records"]
    carrier["operation_chains"][0], carrier["operation_chains"][1] = (
        carrier["operation_chains"][1],
        carrier["operation_chains"][0],
    )
    rebind_mpfr_index(carrier, "attack-mpfr-wrong-chain-order-index")
    bind_internal_manifest_id(bad)
    assert_valid(validator, "wrong operation-chain order schema precondition", bad)
    assert_semantic_reject("wrong operation-chain order", check_result, bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    carrier = bad["outputs"]["mpfr_proof_records"]
    chain = carrier["operation_chains"][0]
    del chain["records"][1]
    chain["records"][1]["escalation"]["attempt_index"] = 1
    rebind_chain_from(chain, 1)
    rebind_mpfr_index(carrier, "attack-mpfr-missing-attempt-index")
    assert_invalid(validator, "missing mandatory attempt record", bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    carrier = bad["outputs"]["mpfr_proof_records"]
    chain = carrier["operation_chains"][0]
    chain["records"][1]["working_precision_bits"] = 384
    rebind_chain_from(chain, 1)
    rebind_mpfr_index(carrier, "attack-mpfr-wrong-working-precision-index")
    assert_invalid(validator, "wrong working precision", bad)

    for label, call_index, field, value in [
        ("wrong-lower-source-rounding", 0, "source_mode", "MPFR_RNDU"),
        ("wrong-upper-source-rounding", 1, "source_mode", "MPFR_RNDD"),
        ("wrong-target-rounding", 0, "target_mode", "MPFR_RNDZ"),
        ("wrong-target-precision", 1, "target_precision", 53),
    ]:
        bad = copy.deepcopy(results["s0-valid-negative"])
        carrier = bad["outputs"]["mpfr_proof_records"]
        chain = carrier["operation_chains"][0]
        chain["records"][1]["can_round_calls"][call_index][field] = value
        rebind_chain_from(chain, 1)
        rebind_mpfr_index(carrier, f"attack-mpfr-{label}-index")
        assert_invalid(validator, label, bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    carrier = bad["outputs"]["mpfr_proof_records"]
    chain = carrier["operation_chains"][0]
    post_terminal = copy.deepcopy(chain["records"][1])
    previous = chain["records"][-1]
    post_terminal["working_precision_bits"] = 1024
    post_terminal["escalation"] = {
        "attempt_index": 3,
        "predecessor_record_sha256": previous["record_sha256"],
        "predecessor_precision_bits": previous["working_precision_bits"],
        "terminal": False,
        "terminal_reason": "escalate-precision",
    }
    post_terminal["trusted_base_disclosure"] = artifact("attack-mpfr-post-terminal-trusted-base")
    rebind_record(post_terminal)
    chain["records"].append(post_terminal)
    rebind_chain(chain)
    rebind_mpfr_index(carrier, "attack-mpfr-post-terminal-index")
    bind_internal_manifest_id(bad)
    assert_valid(validator, "MPFR post-terminal schema precondition", bad)
    assert_semantic_reject("MPFR record after terminal", check_result, bad)

    bad = copy.deepcopy(results["s0-valid-negative"])
    input_manifest_id = bad["input_binding"]["resolved_input_manifest_id"]
    narrowed_facts = expected_branch_facts_value(input_manifest_id)
    narrowed = narrowed_facts["pairs"][-1]
    narrowed.update(
        denominator_word="00000000",
        absolute_word="00000000",
        strict_comparison="less-than-or-equal",
        branch_taken=False,
        false_branch_prefix_action="exact-unchanged-prefix-copy-no-rounded-operation",
    )
    bad["outputs"]["mpfr_proof_records"] = build_mpfr_carrier(
        input_manifest_id,
        "attack-schedule-self-narrowing",
        branch_facts_value=narrowed_facts,
        require_independent_branch_facts=False,
    )
    assert bad["outputs"]["mpfr_proof_records"]["carrier_schedule"]["operation_count"] == 452
    bind_internal_manifest_id(bad)
    assert_valid(validator, "fully readdressed schedule self-narrowing schema precondition", bad)
    assert_semantic_reject("carrier and schedule self-narrowing", check_result, bad)

    bad = copy.deepcopy(results["s0-valid-positive"])
    assert bad["scientific_token"] == "CURRENT_METER_NULL_VALID"
    carrier = bad["outputs"]["mpfr_proof_records"]
    del carrier["operation_chains"][211]
    rebind_mpfr_index(carrier, "attack-favorable-token-omitted-chain-index")
    bind_internal_manifest_id(bad)
    assert_valid(validator, "favorable-token leakage schema precondition", bad)
    assert_semantic_reject("favorable token cannot survive incomplete operation coverage", check_result, bad)

    # Cross-file laws and immutable old evidence.
    assert negative["predicate_order"] == PREDICATES == orchestrator["mandatory_predicate_order"]
    assert [item["id"] for item in negative["mutations"]] == MUTATION_IDS
    assert {item["id"]: item["expected_first_false"] for item in negative["mutations"]} == FIRST_FALSE
    assert catalog["control_cohort"]["input_manifest_count"] == 74
    assert catalog["control_cohort"]["current_count"] + catalog["control_cohort"]["successor_count"] == 74
    assert packet["stage"] == "building" and packet["execution_authorized"] is False
    assert len(packet["artifacts"]) == EXPECTED_PACKET_ARTIFACT_ROWS
    assert sha_bytes(canonical(packet["artifacts"]) + b"\n") == EXPECTED_PACKET_ARTIFACTS_SHA256_WITH_NEWLINE
    assert sha_bytes(canonical(packet["history"]) + b"\n") == EXPECTED_PACKET_HISTORY_SHA256_WITH_NEWLINE
    assert sha_bytes(canonical(packet["roles"]) + b"\n") == EXPECTED_PACKET_ROLES_SHA256_WITH_NEWLINE
    assert len(packet["design_findings"]) == EXPECTED_PRE_V2_6_DESIGN_FINDINGS + 2
    assert sha_bytes(
        canonical(packet["design_findings"][:EXPECTED_PRE_V2_6_DESIGN_FINDINGS]) + b"\n"
    ) == EXPECTED_PRE_V2_6_DESIGN_FINDINGS_SHA256_WITH_NEWLINE
    assert packet["roles"] == {
        "adjudicator": "fresh-phy-topology-adjudicator",
        "auditor": "codex-phy-topology-v2-3-design-referee",
        "author": "codex-phy-topology-author",
        "builder": "codex-phy-topology-builder",
        "built_rig_referee": "codex-phy-topology-built-referee",
        "executor": "foundation-ci",
        "integrator": "codex-phy-topology-integrator",
        "orchestrator": "michael",
        "referee": "codex-phy-topology-referee",
        "scout": "codex-phy-topology-scout",
    }
    assert claim["status"] == "frontier"
    assert catalog["source_operation_graph_v2_5"]["fixed_synthetic_guard"] == {
        "graph": {"n_nodes": 2, "src": [0, 0, 0], "dst": [1, 1, 1], "raw_edge_order": [0, 1, 2]},
        "pair_order": [
            "s000:a000:b001:e000:e001",
            "s000:a000:b002:e000:e002",
            "s000:a001:b002:e001:e002",
        ],
        "branch_taken": [True, False, True],
        "expected_operation_count": FIXED_EXPECTED_OPERATION_COUNT,
        "expected_schedule_sha256": FIXED_EXPECTED_SCHEDULE_SHA256,
        "first_operation_id": FIXED_EXPECTED_FIRST_OPERATION_ID,
        "last_operation_id": FIXED_EXPECTED_LAST_OPERATION_ID,
        "representative_operation_ids": FIXED_REPRESENTATIVE_OPERATION_IDS,
        "required_absent_false_branch_ids": [
            "op:pair:s000:a000:b002:e000:e002:ratio:div",
            "op:pair:s000:a000:b002:e000:e002:atan",
            "op:pair:s000:a000:b002:e000:e002:prefix:add",
        ],
        "evidence_class": "synthetic design-only derivation; no MPFR or topology machinery ran",
    }
    assert negative["mpfr_source_operation_coverage_negatives"]["fixed_guard"] == {
        "expected_count": FIXED_EXPECTED_OPERATION_COUNT,
        "expected_schedule_sha256": FIXED_EXPECTED_SCHEDULE_SHA256,
        "branches": [True, False, True],
        "count_law": "90*3 raw edges + 59*3 pairs + 3*2 taken branches + 2 final operations",
    }
    assert orchestrator["source_operation_orchestration"]["fixed_design_guard"] == {
        "operation_count": FIXED_EXPECTED_OPERATION_COUNT,
        "schedule_sha256": FIXED_EXPECTED_SCHEDULE_SHA256,
        "mixed_branch_pattern": [True, False, True],
        "false_branch_has_no_divide_atan_prefix_operations": True,
    }
    preserved_receipt_ids = (
        catalog["immutable_history"]["preserved_v2_2_built_receipts"]
        + catalog["immutable_history"]["preserved_v2_3_design_receipts"]
        + catalog["immutable_history"]["preserved_v2_4_design_receipts"]
    )
    old_rows = [
        row for row in packet["artifacts"]
        if row.get("receipt_event_id") in set(preserved_receipt_ids)
    ]
    assert len(old_rows) == 19
    for row in old_rows:
        path = ROOT / row["path"]
        assert path.is_file() and path.stat().st_size == row["bytes"] and sha_file(path) == row["sha256"]
    report = ROOT / catalog["bindings"]["v2_3_design_fatal_report_path"]
    assert sha_file(report) == catalog["bindings"]["v2_3_design_fatal_report_sha256"]

    expected_bindings = {
        "manifest_schema_sha256": sha_file(SCHEMA_PATH),
        "negative_contract_sha256": sha_file(NEGATIVE_PATH),
        "orchestrator_contract_sha256": sha_file(ORCHESTRATOR_PATH),
    }
    for key, expected in expected_bindings.items():
        assert catalog["bindings"][key] == expected
    hashes = marked_json(prereg, "<!-- DESIGN_COHORT_HASHES_JSON\n", "\nEND_DESIGN_COHORT_HASHES_JSON -->")
    assert hashes == {
        SCHEMA_PATH.name: sha_file(SCHEMA_PATH),
        CATALOG_PATH.name: sha_file(CATALOG_PATH),
        NEGATIVE_PATH.name: sha_file(NEGATIVE_PATH),
        ORCHESTRATOR_PATH.name: sha_file(ORCHESTRATOR_PATH),
        REGRESSION_PATH.name: sha_file(REGRESSION_PATH),
    }
    receipts = marked_json(prereg, "<!-- PRESERVED_RECEIPTS_JSON\n", "\nEND_PRESERVED_RECEIPTS_JSON -->")
    assert receipts == {
        "v2_2_built": catalog["immutable_history"]["preserved_v2_2_built_receipts"],
        "v2_3_design": catalog["immutable_history"]["preserved_v2_3_design_receipts"],
        "v2_4_design": catalog["immutable_history"]["preserved_v2_4_design_receipts"],
    }
    for phrase in ("execution_authorized: false", "packet stage `building`", "FATAL", "role-capacity", "no execution"):
        assert phrase in prereg

    print("schema-v2.6-draft-2020-12-meta-pass")
    print("f1-exact-role-carriers-and-no-token-only-pass")
    print("f2-control-conditionals-and-exact-detector-identities-pass")
    print("f3-exact-m01-m12-content-addressed-first-false-transactions-pass")
    print("f4-valid-negative-null-vs-invalid-machinery-reachability-pass")
    print("source-operation-schedule-455-mixed-branch-coverage-pass")
    print("per-operation-start-attempt-terminal-and-rounding-mode-negatives-pass")
    print("neighbor-event-s0-k0-and-mpfr-finality-regressions-pass")
    print("immutable-48-artifacts-old-receipts-fatal-and-execution-false-pass")
    print("design-only: no candidate import, runtime byte, mutation, estimator, Rust or science run")


if __name__ == "__main__":
    main()
