#!/usr/bin/env python3
"""Design-only regressions for PHY topology-instrument contract v2.2.

This program validates in-memory manifests. It does not materialize fixture
payloads, import or execute Rust, evaluate a topology estimator, or emit a
scientific token.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator


HERE = Path(__file__).resolve().parent
SCHEMA_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_FIXTURE_SCHEMA_V2_2_2026-07-18.json"
CATALOG_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_FIXTURE_CATALOG_V2_2_2026-07-18.json"
NEGATIVE_PATH = HERE / "PHY_TOPOLOGY_INSTRUMENT_NEGATIVE_CONTRACT_V2_2_2026-07-18.json"

ZERO_SHA = "0" * 64
NEGATIVE_SHA = "c5a331305b53030fd97450cc6a6a0045e05885058ab5afce8d9353b2df8df85e"


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def artifact(name: str, encoding: str) -> dict:
    return {
        "path": f"payload/{name}",
        "sha256": ZERO_SHA,
        "bytes": 1,
        "count": 1,
        "encoding": encoding,
    }


def source(name: str) -> dict:
    return {
        "path": f"source/{name}",
        "sha256": ZERO_SHA,
        "bytes": 1,
        "language": "python",
        "entrypoint": "main",
    }


def source_binding(track: str) -> dict:
    current = track == "current-meter-characterization"
    return {
        "parent_head": "bb6aa28959148f6a24e6b17399af6a6b9eaffea0",
        "topology_rs_sha256": "c51474f0e51ce9822240fc3f7e0b345e07ecfcffbec8f20b0d5232ea9d33e647",
        "frame_rs_sha256": "b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c",
        "graph_rs_sha256": "1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06",
        "lean_module_sha256": "fc6b8ec60610ef139e80e8b7e68396d4b70f3666d2a375a3cc52dc093a131934",
        "negative_contract_sha256": NEGATIVE_SHA,
        "fixture_generator_source": source("fixture_generator.py"),
        "current_reference_source": source("current_reference.py") if current else None,
        "successor_estimator_source": None if current else source("successor.py"),
        "independent_certificate_source": None if current else source("certificate.py"),
    }


def current_numeric() -> dict:
    return {
        "kind": "ieee754-binary32-current-meter-v2",
        "matrix_arithmetic": {"mode": "bitwise", "bound": 0},
        "atan_comparison": {
            "mode": "ulp",
            "max_ulp": 1,
            "reference": "independent-mpfr-round-to-nearest-ties-even",
        },
        "constant_null_comparison": {
            "mode": "bitwise-zero",
            "accepted_words": ["00000000", "80000000"],
            "bound": 0,
        },
        "evaluation_order": artifact("evaluation_order.json", "evaluation-order-v1"),
    }


def current_payload(
    *,
    gauge_links: bool,
    smooth_certificate: bool = False,
    scalar_trace: bool = False,
) -> dict:
    payload = {
        "n_nodes": 1,
        "n_edges_declared": 1,
        "src": artifact("src.bin", "little-endian-u32-v1"),
        "dst": artifact("dst.bin", "little-endian-u32-v1"),
        "row_ptr": artifact("row_ptr.bin", "little-endian-u32-v1"),
        "raw_outdegree": artifact("raw_outdegree.bin", "little-endian-u32-v1"),
        "deduplicated_neighbors": artifact("neighbors.json", "canonical-json"),
        "frames": artifact("frames.json", "mat3-f32-hex-row-major-v1"),
        "gauge_links": artifact("links.json", "mat3-f32-hex-row-major-v1") if gauge_links else None,
        "ordered_pair_schedule": artifact("pairs.json", "ordered-pair-indices-v1"),
        "ordered_pair_contributions": artifact("contributions.json", "indexed-f32-hex-v1"),
        "ordered_prefixes": artifact("prefixes.json", "indexed-prefix-f32-hex-v1"),
        "site_results": artifact("sites.json", "indexed-f32-hex-v1"),
        "reference_total": "00000000",
    }
    if smooth_certificate:
        payload["smooth_interval_certificate"] = artifact(
            "smooth_interval.json", "interval-certificate-v1"
        )
    if scalar_trace:
        payload["scalar_trace_case"] = {
            "tr_a_hex": "00000000",
            "tr_b_hex": "00000000",
            "tr_ab_hex": "00000000",
            "numerator_hex": "00000000",
            "denominator_hex": "322bcc77",
        }
    return payload


def current_fixture(
    control_id: str,
    fixture_class: str,
    criterion: str,
    token: str,
    *,
    gauge_links: bool,
    smooth_certificate: bool = False,
    scalar_trace: bool = False,
) -> dict:
    return {
        "schema_version": "phy-topology-instrument-fixture-v2.2",
        "fixture_id": "sha256:" + ZERO_SHA,
        "control_id": control_id,
        "instrument_track": "current-meter-characterization",
        "fixture_class": fixture_class,
        "source_binding": source_binding("current-meter-characterization"),
        "numeric_contract": current_numeric(),
        "current_payload": current_payload(
            gauge_links=gauge_links,
            smooth_certificate=smooth_certificate,
            scalar_trace=scalar_trace,
        ),
        "oriented_payload": None,
        "expected": {
            "reference_behavior": artifact("reference.json", "canonical-json"),
            "scientific_criterion": {"kind": criterion, "bound": 0},
            "independent_degree": None,
            "expected_track_token": token,
        },
    }


def oriented_payload(*, homotopy: bool) -> dict:
    return {
        "subdivision_level": 0,
        "source_complex": artifact("source_complex.json", "oriented-simplicial-complex-v1"),
        "source_orientation": artifact("source_orientation.json", "orientation-chain-v1"),
        "target_complex": artifact("target_complex.json", "oriented-simplicial-complex-v1"),
        "target_orientation": artifact("target_orientation.json", "orientation-chain-v1"),
        "simplicial_map": artifact("map.json", "simplicial-vertex-map-v1"),
        "subdivision_transport": artifact("subdivision.json", "subdivision-transport-v1"),
        "selected_target_cell": artifact("selected_cell.json", "selected-oriented-cell-v1"),
        "certificate_input_bundle": artifact("certificate_input.json", "canonical-json"),
        "certificate_trace": artifact("certificate_trace.json", "signed-preimage-trace-v1"),
        "certificate_result": artifact("certificate_result.json", "exact-integer-result-v1"),
        "smooth_homotopy_certificate": (
            artifact("homotopy.json", "smooth-homotopy-certificate-v1") if homotopy else None
        ),
    }


def successor_fixture(
    control_id: str,
    fixture_class: str,
    degree: int,
    *,
    homotopy: bool,
) -> dict:
    return {
        "schema_version": "phy-topology-instrument-fixture-v2.2",
        "fixture_id": "sha256:" + ZERO_SHA,
        "control_id": control_id,
        "instrument_track": "successor-oriented-degree",
        "fixture_class": fixture_class,
        "source_binding": source_binding("successor-oriented-degree"),
        "numeric_contract": {
            "kind": "exact-integer-degree-v2",
            "comparison": "integer-equality",
            "bound": 0,
        },
        "current_payload": None,
        "oriented_payload": oriented_payload(homotopy=homotopy),
        "expected": {
            "reference_behavior": artifact("degree_reference.json", "canonical-json"),
            "scientific_criterion": {"kind": "exact-integer-degree", "bound": 0},
            "independent_degree": degree,
            "expected_track_token": "TOPOLOGY_INSTRUMENT_VALID",
        },
    }


def assert_valid(validator: Draft202012Validator, name: str, instance: dict) -> None:
    errors = sorted(validator.iter_errors(instance), key=lambda error: list(error.absolute_path))
    if errors:
        details = "\n".join(
            f"{name}: {list(error.absolute_path)}: {error.message}" for error in errors
        )
        raise AssertionError(f"expected valid instance\n{details}")


def assert_invalid(validator: Draft202012Validator, name: str, instance: dict) -> None:
    if not list(validator.iter_errors(instance)):
        raise AssertionError(f"expected isolated mutation to be rejected: {name}")


def main() -> None:
    schema = load(SCHEMA_PATH)
    catalog = load(CATALOG_PATH)
    negative = load(NEGATIVE_PATH)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)

    identity = current_fixture(
        "N0-BARE-IDENTITY",
        "identity-null",
        "exact-binary32-zero",
        "CURRENT_METER_NULL_INVALID",
        gauge_links=False,
    )
    smooth = current_fixture(
        "S0-SMOOTH-PERIODIC-RZ",
        "smooth-trivial-null",
        "certified-interval-contains-zero",
        "CURRENT_METER_NULL_VALID",
        gauge_links=True,
        smooth_certificate=True,
    )
    local = current_fixture(
        "N3-LOCAL-PURE-GAUGE-G24",
        "local-pure-gauge-null",
        "exact-binary32-zero",
        "CURRENT_METER_NULL_VALID",
        gauge_links=True,
    )
    cutoff = current_fixture(
        "CUT-POS-NEG",
        "cutoff-adversary",
        "characterization-only",
        "CURRENT_METER_CHARACTERIZATION_CONFORMANT",
        gauge_links=False,
        scalar_trace=True,
    )
    atan_branch = current_fixture(
        "BRANCH-ATAN-VS-ATAN2",
        "atan-branch-adversary",
        "characterization-only",
        "CURRENT_METER_CHARACTERIZATION_CONFORMANT",
        gauge_links=False,
        scalar_trace=True,
    )
    successor = successor_fixture(
        "K1-IDENTITY", "known-degree-plus-one", 1, homotopy=False
    )
    star = successor_fixture(
        "K0-STAR-NONCONSTANT", "known-degree-zero", 0, homotopy=True
    )

    positives = {
        "current-identity": identity,
        "current-smooth": smooth,
        "current-local-pure-gauge": local,
        "current-cutoff": cutoff,
        "current-atan-branch": atan_branch,
        "successor-degree-one": successor,
        "successor-star-zero": star,
    }
    for name, instance in positives.items():
        assert_valid(validator, name, instance)

    negatives = {}

    candidate = copy.deepcopy(identity)
    candidate["fixture_class"] = "known-degree-zero"
    negatives["cross-track-class"] = candidate

    candidate = copy.deepcopy(successor)
    del candidate["oriented_payload"]["source_orientation"]
    negatives["missing-orientation"] = candidate

    candidate = copy.deepcopy(identity)
    candidate["expected"]["scientific_criterion"]["bound"] = 1
    negatives["weakened-exact-null"] = candidate

    candidate = copy.deepcopy(smooth)
    del candidate["current_payload"]["smooth_interval_certificate"]
    negatives["missing-smooth-interval"] = candidate

    candidate = copy.deepcopy(identity)
    candidate["expected"]["expected_track_token"] = "TOPOLOGY_INSTRUMENT_VALID"
    negatives["current-carries-successor-token"] = candidate

    candidate = copy.deepcopy(successor)
    candidate["expected"]["expected_track_token"] = "CURRENT_METER_NULL_VALID"
    negatives["successor-carries-current-token"] = candidate

    candidate = copy.deepcopy(successor)
    candidate["oriented_payload"]["source_complex"]["encoding"] = "mat3-f32-hex-row-major-v1"
    negatives["wrong-complex-encoding"] = candidate

    candidate = copy.deepcopy(identity)
    candidate["current_payload"]["frames"]["encoding"] = "canonical-json"
    negatives["wrong-frame-encoding"] = candidate

    candidate = copy.deepcopy(smooth)
    candidate["current_payload"]["gauge_links"] = None
    negatives["smooth-null-gauge-links"] = candidate

    candidate = copy.deepcopy(local)
    candidate["current_payload"]["gauge_links"] = None
    negatives["local-null-gauge-links"] = candidate

    candidate = copy.deepcopy(cutoff)
    del candidate["current_payload"]["scalar_trace_case"]
    negatives["cutoff-missing-scalar-trace"] = candidate

    candidate = copy.deepcopy(atan_branch)
    del candidate["current_payload"]["scalar_trace_case"]
    negatives["atan-missing-scalar-trace"] = candidate

    candidate = copy.deepcopy(star)
    candidate["oriented_payload"]["smooth_homotopy_certificate"] = None
    negatives["star-null-homotopy"] = candidate

    candidate = copy.deepcopy(identity)
    candidate["current_payload"]["frames"]["bytes"] = 0
    negatives["zero-byte-artifact"] = candidate

    candidate = copy.deepcopy(identity)
    candidate["current_payload"]["frames"]["count"] = 0
    negatives["zero-count-artifact"] = candidate

    for name, instance in negatives.items():
        assert_invalid(validator, name, instance)

    if sha256(NEGATIVE_PATH) != NEGATIVE_SHA:
        raise AssertionError("negative-contract SHA drift")
    if catalog["bindings"]["fixture_schema_sha256"] != sha256(SCHEMA_PATH):
        raise AssertionError("catalog/schema SHA drift")
    if catalog["bindings"]["negative_contract_sha256"] != sha256(NEGATIVE_PATH):
        raise AssertionError("catalog/negative-contract SHA drift")

    controls = {
        item["control_id"]
        for key in ("current_meter_controls", "successor_degree_controls")
        for item in catalog[key]
    }
    mutation_ids = [item["id"] for item in negative["mutations"]]
    if mutation_ids != [f"M{i:02d}" for i in range(1, 13)]:
        raise AssertionError(f"negative cohort is not exact M01-M12: {mutation_ids}")
    for mutation in negative["mutations"]:
        target = mutation["operation"].get("fixture_id")
        if target is not None and target not in controls:
            raise AssertionError(
                f"{mutation['id']} unresolved fixture_id {target!r}; aliases are forbidden"
            )
    m07 = next(item for item in negative["mutations"] if item["id"] == "M07")
    if m07["operation"]["fixture_id"] != "A0-L1-PARALLEL":
        raise AssertionError("M07 does not resolve to the normative parallel-edge control")

    print("schema-v2.2-draft-2020-12-meta-pass")
    print(f"schema-v2.2-{len(positives)}-positive-{len(negatives)}-isolated-negative-tests-pass")
    print("negative-v2.2-m01-m12-exact-target-resolution-pass")
    print("design-only: no fixture materialization, Rust import, estimator, or science run")


if __name__ == "__main__":
    main()

