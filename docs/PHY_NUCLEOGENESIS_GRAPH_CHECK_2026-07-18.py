#!/usr/bin/env python3
"""Fail-closed structural check for the PHY nucleogenesis audit graph.

This checker certifies ledger structure and executable dependency coverage.  It
does not certify that any topology observable identifies a physical particle.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import defaultdict, deque
from pathlib import Path
from typing import Optional


EXPECTED_COUNTS = {"nodes": 67, "edges": 93, "contradictions": 23}
PREDECESSOR_NAME = "PHY_NUCLEOGENESIS_DEPENDENCY_GRAPH_2026-07-17.json"
PREDECESSOR_SHA256 = "de08130f42036e3e0ab78b1ebe2efd1d2d12ce26e44060b0ca8e3052435e0e33"
PREDECESSOR_BYTES = 54145
EXPECTED_CLASSIFICATIONS = {
    "kernel-proved in Lean",
    "established external mathematics imported with provenance",
    "algebraically derived but not formalized",
    "executable Rust implementation",
    "numerically/empirically supported",
    "fitted or calibrated",
    "assumed/input",
    "open",
    "falsified/retired",
    "analogy or speculative interpretation",
}

REQUIRED_DIRECT = {
    "E089": (
        "Q-PROTON-RUST",
        {
            "lattice_engine/src/bin/proton_mass.rs:304",
            "lattice_engine/src/bin/proton_mass.rs:322",
            "lattice_engine/src/bin/proton_mass.rs:397",
            "lattice_engine/src/bin/proton_mass.rs:407",
            "lattice_engine/src/bin/proton_mass.rs:464",
        },
    ),
    "E090": (
        "A-HYDROGEN-RUST",
        {
            "lattice_engine/src/bin/hydrogen.rs:253",
            "lattice_engine/src/bin/hydrogen.rs:318",
            "lattice_engine/src/bin/hydrogen.rs:385",
            "lattice_engine/src/bin/hydrogen.rs:395",
        },
    ),
    "E091": (
        "A-DEUTERIUM-RUST",
        {
            "lattice_engine/src/bin/deuterium.rs:286",
            "lattice_engine/src/bin/deuterium.rs:308",
            "lattice_engine/src/bin/deuterium.rs:353",
            "lattice_engine/src/bin/deuterium.rs:366",
        },
    ),
    "E092": (
        "A-TRANSMUTATION-RUST",
        {
            "lattice_engine/src/bin/transmutation.rs:257",
            "lattice_engine/src/bin/transmutation.rs:265",
            "lattice_engine/src/bin/transmutation.rs:337",
            "lattice_engine/src/bin/transmutation.rs:385",
            "lattice_engine/src/bin/transmutation.rs:394",
        },
    ),
    "E093": (
        "U-RUST",
        {
            "lattice_engine/src/bin/universe.rs:314",
            "lattice_engine/src/bin/universe.rs:336",
            "lattice_engine/src/bin/universe.rs:367",
            "lattice_engine/src/bin/universe.rs:381",
            "lattice_engine/src/bin/universe.rs:410",
            "lattice_engine/src/bin/universe.rs:414",
        },
    ),
}

REQUIRED_REACHABLE = {
    "T-RUST-CLUSTER",
    "Q-PROTON-RUST",
    "A-HYDROGEN-RUST",
    "A-DEUTERIUM-RUST",
    "A-TRANSMUTATION-RUST",
    "A-GENESIS-RUST",
    "F-EM-RUST",
    "F-GRAV-RUST",
    "U-RUST",
}

# The fatal repair must not make the old unfavorable edges disappear or change
# their epistemic class.  These are every open/retired/analogy edge in E001-E088.
PRESERVED_CLASSES = {
    "open": {
        "E006", "E022", "E025", "E026", "E033", "E041", "E042", "E055",
        "E062", "E063", "E066", "E074", "E075", "E076", "E078", "E080",
        "E081", "E088",
    },
    "falsified/retired": {"E021", "E030", "E034", "E058", "E086"},
    "analogy or speculative interpretation": {
        "E028", "E032", "E040", "E044", "E045", "E047", "E048", "E050",
        "E053", "E087",
    },
}


def duplicate_values(values: list[str]) -> set[str]:
    seen: set[str] = set()
    duplicates: set[str] = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return duplicates


def load_predecessor() -> dict:
    path = Path(__file__).with_name(PREDECESSOR_NAME)
    payload = path.read_bytes()
    if len(payload) != PREDECESSOR_BYTES:
        raise ValueError(
            f"predecessor byte-count drift: expected {PREDECESSOR_BYTES}, got {len(payload)}"
        )
    digest = hashlib.sha256(payload).hexdigest()
    if digest != PREDECESSOR_SHA256:
        raise ValueError(
            f"predecessor SHA-256 drift: expected {PREDECESSOR_SHA256}, got {digest}"
        )
    return json.loads(payload)


def check_graph(graph: dict, predecessor: Optional[dict] = None) -> list[str]:
    errors: list[str] = []
    if predecessor is None:
        try:
            predecessor = load_predecessor()
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            errors.append(f"cannot verify immutable predecessor: {exc}")
            predecessor = {}
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    contradictions = graph.get("contradiction_register", [])

    actual_counts = {
        "nodes": len(nodes),
        "edges": len(edges),
        "contradictions": len(contradictions),
    }
    if actual_counts != EXPECTED_COUNTS:
        errors.append(f"count drift: expected {EXPECTED_COUNTS}, got {actual_counts}")
    if graph.get("frozen_counts") != EXPECTED_COUNTS:
        errors.append("graph frozen_counts does not match the independently frozen checker counts")

    if predecessor:
        if nodes != predecessor.get("nodes"):
            errors.append("R2 nodes do not exactly preserve the immutable predecessor nodes")
        if edges[:88] != predecessor.get("edges"):
            errors.append("R2 E001-E088 do not exactly preserve the immutable predecessor edges")
        for key in (
            "packet",
            "claim",
            "scope",
            "epistemic_rule",
            "source_inventory",
            "classification_vocabulary",
            "required_bridge_audit",
            "ranked_vertical_slices",
            "adjudication",
        ):
            if graph.get(key) != predecessor.get(key):
                errors.append(f"R2 changed predecessor field {key!r}")

        predecessor_edge_ids = {
            edge.get("id") for edge in predecessor.get("edges", [])
        }
        added_edge_ids = set(REQUIRED_DIRECT)
        r2_contradictions = {
            item.get("id"): item for item in contradictions
        }
        for old_item in predecessor.get("contradiction_register", []):
            item_id = old_item.get("id")
            new_item = r2_contradictions.get(item_id, {})
            for key in ("id", "severity", "claim", "against", "effect"):
                if new_item.get(key) != old_item.get(key):
                    errors.append(f"{item_id}: changed predecessor contradiction field {key!r}")
            new_refs = new_item.get("edges", [])
            preserved_refs = [ref for ref in new_refs if ref in predecessor_edge_ids]
            if preserved_refs != old_item.get("edges", []):
                errors.append(f"{item_id}: changed predecessor contradiction edge references")
            unauthorized_refs = set(new_refs) - predecessor_edge_ids - added_edge_ids
            if unauthorized_refs:
                errors.append(
                    f"{item_id}: unauthorized new contradiction references {sorted(unauthorized_refs)}"
                )

    node_ids = [node.get("id") for node in nodes]
    edge_ids = [edge.get("id") for edge in edges]
    contradiction_ids = [item.get("id") for item in contradictions]
    for label, values in (
        ("node", node_ids),
        ("edge", edge_ids),
        ("contradiction", contradiction_ids),
    ):
        duplicates = duplicate_values(values)
        if duplicates:
            errors.append(f"duplicate {label} ids: {sorted(duplicates)}")

    expected_edge_ids = [f"E{index:03d}" for index in range(1, 94)]
    if edge_ids != expected_edge_ids:
        errors.append("edge ids must be the complete ordered sequence E001..E093")
    expected_contradiction_ids = [f"C{index:02d}" for index in range(1, 24)]
    if contradiction_ids != expected_contradiction_ids:
        errors.append("contradiction ids must be the complete ordered sequence C01..C23")

    vocabulary = graph.get("classification_vocabulary", [])
    if len(vocabulary) != len(set(vocabulary)) or set(vocabulary) != EXPECTED_CLASSIFICATIONS:
        errors.append("classification_vocabulary is not the frozen ten-class vocabulary")

    node_set = set(node_ids)
    edge_by_id = {edge.get("id"): edge for edge in edges}
    adjacency: dict[str, set[str]] = defaultdict(set)
    for edge in edges:
        edge_id = edge.get("id")
        source = edge.get("source")
        target = edge.get("target")
        classification = edge.get("classification")
        if source not in node_set or target not in node_set:
            errors.append(f"{edge_id}: endpoint absent from nodes: {source!r} -> {target!r}")
        if classification not in EXPECTED_CLASSIFICATIONS:
            errors.append(f"{edge_id}: invalid classification {classification!r}")
        adjacency[source].add(target)

    for edge_id, (target, required_evidence) in REQUIRED_DIRECT.items():
        edge = edge_by_id.get(edge_id)
        if edge is None:
            errors.append(f"missing required direct edge {edge_id}")
            continue
        if edge.get("source") != "T-RUST-Q" or edge.get("target") != target:
            errors.append(f"{edge_id}: must be T-RUST-Q -> {target}")
        if edge.get("classification") != "executable Rust implementation":
            errors.append(f"{edge_id}: must be classified executable Rust implementation")
        evidence = set(edge.get("evidence", []))
        missing_evidence = required_evidence - evidence
        if missing_evidence:
            errors.append(f"{edge_id}: missing exact source anchors {sorted(missing_evidence)}")
        caveat = edge.get("caveat", "").lower()
        if "computation flow only" not in caveat or "physical" not in caveat:
            errors.append(f"{edge_id}: caveat must separate computation flow from physical identity")

    reached = {"T-RUST-Q"}
    queue = deque(reached)
    while queue:
        source = queue.popleft()
        for target in adjacency.get(source, set()):
            if target not in reached:
                reached.add(target)
                queue.append(target)
    missing_reachable = REQUIRED_REACHABLE - reached
    if missing_reachable:
        errors.append(f"T-RUST-Q cannot reach required consumers: {sorted(missing_reachable)}")

    contract = graph.get("fail_closed_dependency_contract", {})
    if contract.get("checker") != "docs/PHY_NUCLEOGENESIS_GRAPH_CHECK_2026-07-18.py":
        errors.append("fail_closed_dependency_contract checker path drift")
    if contract.get("source") != "T-RUST-Q":
        errors.append("fail_closed_dependency_contract source drift")
    if set(contract.get("required_direct_executable_targets", [])) != {
        target for target, _ in REQUIRED_DIRECT.values()
    }:
        errors.append("fail_closed_dependency_contract direct target drift")
    if set(contract.get("required_reachable_targets", [])) != REQUIRED_REACHABLE:
        errors.append("fail_closed_dependency_contract reachability target drift")

    for classification, required_ids in PRESERVED_CLASSES.items():
        for edge_id in required_ids:
            edge = edge_by_id.get(edge_id)
            if edge is None or edge.get("classification") != classification:
                errors.append(f"{edge_id}: required preserved classification is {classification!r}")

    edge_set = set(edge_ids)
    contradiction_by_id = {item.get("id"): item for item in contradictions}
    for item in contradictions:
        unknown = set(item.get("edges", [])) - edge_set
        if unknown:
            errors.append(f"{item.get('id')}: unknown edge references {sorted(unknown)}")
    c01_edges = set(contradiction_by_id.get("C01", {}).get("edges", []))
    missing_fatal_propagation = set(REQUIRED_DIRECT) - c01_edges
    if missing_fatal_propagation:
        errors.append(f"C01 omits direct fatal propagation edges: {sorted(missing_fatal_propagation)}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--graph",
        type=Path,
        default=Path(__file__).with_name(
            "PHY_NUCLEOGENESIS_DEPENDENCY_GRAPH_R2_2026-07-18.json"
        ),
    )
    args = parser.parse_args()
    try:
        graph = json.loads(args.graph.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"PHY NUCLEOGENESIS GRAPH CHECK FAIL: {exc}", file=sys.stderr)
        return 2

    errors = check_graph(graph)
    if errors:
        print("PHY NUCLEOGENESIS GRAPH CHECK FAIL", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(
        "PHY NUCLEOGENESIS GRAPH CHECK PASS: "
        "67 nodes, 93 edges, 23 contradictions, "
        "5 direct charge consumers, 9 reachable Rust consumers"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
