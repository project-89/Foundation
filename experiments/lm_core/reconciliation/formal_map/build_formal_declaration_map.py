#!/usr/bin/env python3
"""Build the creditless Living Mind formal-declaration map.

The map is intentionally conservative.  It copies the registered declaration
inventory, joins declarations to claims only through the claims' exact
``formalization.lean_decls`` entries, joins claims to organs/frontiers only by
exact ``claim_id`` equality in the architecture, and assigns no experiment rung
because the current sources contain no declaration-specific rung relation.

This is an index, not an authority surface.  It creates no claim, packet,
review, capability, organ status, rung status, or gate credit.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from importlib.machinery import SourceFileLoader
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FOUNDATIONCTL_PATH = ROOT / "foundationctl"
ARCHITECTURE_PATH = ROOT / "program/architecture/living_mind.json"
CLAIMS_DIR = ROOT / "program/claims"
JSON_OUTPUT_PATH = HERE / "formal_declaration_map.json"
TSV_OUTPUT_PATH = HERE / "formal_declaration_map.tsv"
REPORT_OUTPUT_PATH = HERE.parent / "FORMAL_DECLARATION_MAP_2026-08-07.md"

AUTHORITY = "creditless_index_only"
SCHEMA_VERSION = 2


class MapError(RuntimeError):
    """The inputs or generated map violate the conservative mapping contract."""


def read_bytes(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError as error:
        raise MapError(f"cannot read {path.relative_to(ROOT)}: {error}") from error


def load_json(path: Path) -> Any:
    raw = read_bytes(path)

    def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise MapError(f"duplicate JSON key {key!r} in {path.relative_to(ROOT)}")
            result[key] = value
        return result

    try:
        return json.loads(
            raw,
            object_pairs_hook=unique_object,
            parse_constant=lambda token: (_ for _ in ()).throw(
                MapError(f"non-finite JSON token {token!r} in {path.relative_to(ROOT)}")
            ),
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise MapError(f"invalid JSON in {path.relative_to(ROOT)}: {error}") from error


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def git_blob_oid(raw: bytes) -> str:
    header = f"blob {len(raw)}\0".encode("ascii")
    return hashlib.sha1(header + raw, usedforsecurity=False).hexdigest()


def load_foundationctl() -> Any:
    name = "foundation_formal_map_control"
    loader = SourceFileLoader(name, str(FOUNDATIONCTL_PATH))
    spec = importlib.util.spec_from_loader(
        name, loader
    )
    if spec is None or spec.loader is None:
        raise MapError("cannot load foundationctl")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def source_binding(path: Path) -> dict[str, Any]:
    raw = read_bytes(path)
    return {
        "path": path.relative_to(ROOT).as_posix(),
        "bytes": len(raw),
        "sha256": sha256(raw),
        "git_blob_oid": git_blob_oid(raw),
    }


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def require_dict(value: Any, label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise MapError(f"{label} must be an object")
    return value


def require_list(value: Any, label: str) -> list[Any]:
    if not isinstance(value, list):
        raise MapError(f"{label} must be an array")
    return value


def require_string(value: Any, label: str) -> str:
    if type(value) is not str or not value:
        raise MapError(f"{label} must be a non-empty string")
    return value


def build() -> dict[str, Any]:
    control = load_foundationctl()
    errors, warnings, context = control.validate_program(strict=True)
    if errors or warnings:
        raise MapError(
            "program authority is not strict-clean: "
            + "; ".join([*errors, *warnings])
        )
    formal_frontier = require_dict(
        control.living_mind_formal_frontier(context), "formal frontier"
    )
    architecture = require_dict(context["architecture"], "architecture")
    declarations = require_list(formal_frontier.get("rows"), "formal frontier rows")
    if not declarations:
        raise MapError("registered declaration inventory is empty")

    claim_paths = sorted(CLAIMS_DIR.glob("*.json"))
    if not claim_paths:
        raise MapError("no claim files found")

    claims: dict[str, dict[str, Any]] = {}
    declaration_claims: dict[str, set[str]] = defaultdict(set)
    for path in claim_paths:
        claim = require_dict(load_json(path), str(path.relative_to(ROOT)))
        claim_id = require_string(claim.get("id"), f"{path.name}.id")
        if claim_id in claims:
            raise MapError(f"duplicate claim id {claim_id}")
        claims[claim_id] = claim
        formalization = require_dict(
            claim.get("formalization"), f"{path.name}.formalization"
        )
        lean_decls = require_list(
            formalization.get("lean_decls"), f"{path.name}.formalization.lean_decls"
        )
        if len(lean_decls) != len(set(lean_decls)):
            raise MapError(f"duplicate declaration in {path.name}.formalization.lean_decls")
        for declaration in lean_decls:
            declaration_claims[require_string(declaration, path.name)].add(claim_id)

    inventory_by_decl: dict[str, dict[str, Any]] = {}
    for index, raw_entry in enumerate(declarations):
        status_row = require_dict(raw_entry, f"formal_frontier.rows[{index}]")
        declaration = require_string(
            status_row.get("declaration"), f"formal_frontier.rows[{index}].declaration"
        )
        if declaration in inventory_by_decl:
            raise MapError(f"duplicate registered declaration {declaration}")
        kind = status_row.get("kernel_status")
        if kind not in {"proven", "assumed", "not_registered"}:
            raise MapError(f"unexpected theorem kind {kind!r} for {declaration}")
        claim_ids = require_list(
            status_row.get("claim_ids"), f"formal_frontier.rows[{index}].claim_ids"
        )
        living_ids = sorted(claim_id for claim_id in claim_ids if claim_id.startswith("LM-"))
        if living_ids != sorted(set(living_ids)):
            raise MapError(f"living_mind_claim_ids are not sorted and unique for {declaration}")
        inventory_by_decl[declaration] = {
            "kind": kind,
            "classification": (
                "living_mind_claim_basis" if living_ids else "unclassified_for_living_mind"
            ),
            "living_mind_claim_ids": living_ids,
            "formal_status": status_row,
        }

    unknown_claim_declarations = sorted(set(declaration_claims) - set(inventory_by_decl))
    if unknown_claim_declarations:
        raise MapError(
            "claim files cite unregistered declarations: "
            + ", ".join(unknown_claim_declarations)
        )

    # Prove the shared projector's exact claim join agrees with the claim files.
    for declaration, entry in inventory_by_decl.items():
        expected_lm = sorted(
            claim_id
            for claim_id in declaration_claims.get(declaration, set())
            if claim_id.startswith("LM-")
        )
        if entry["living_mind_claim_ids"] != expected_lm:
            raise MapError(
                f"inventory/claim mismatch for {declaration}: "
                f"{entry['living_mind_claim_ids']} != {expected_lm}"
            )

    organ_by_claim: dict[str, str] = {}
    all_rung_ids: set[str] = set()
    for organ_index, raw_organ in enumerate(
        require_list(architecture.get("organs"), "architecture.organs")
    ):
        organ = require_dict(raw_organ, f"architecture.organs[{organ_index}]")
        organ_id = require_string(organ.get("id"), f"architecture.organs[{organ_index}].id")
        claim_id = require_string(
            organ.get("claim_id"), f"architecture.organs[{organ_index}].claim_id"
        )
        if claim_id in organ_by_claim:
            raise MapError(f"claim {claim_id} carried by multiple organs")
        organ_by_claim[claim_id] = organ_id
        for rung_index, raw_rung in enumerate(
            require_list(organ.get("experiment_ladder"), f"{organ_id}.experiment_ladder")
        ):
            rung = require_dict(raw_rung, f"{organ_id}.experiment_ladder[{rung_index}]")
            rung_id = require_string(rung.get("id"), f"{organ_id}.rung[{rung_index}].id")
            if rung_id in all_rung_ids:
                raise MapError(f"duplicate architecture rung id {rung_id}")
            all_rung_ids.add(rung_id)

    frontier_by_claim: dict[str, list[str]] = defaultdict(list)
    for frontier_index, raw_frontier in enumerate(
        require_list(architecture.get("coverage_frontier"), "architecture.coverage_frontier")
    ):
        frontier = require_dict(
            raw_frontier, f"architecture.coverage_frontier[{frontier_index}]"
        )
        frontier_id = require_string(
            frontier.get("id"), f"architecture.coverage_frontier[{frontier_index}].id"
        )
        claim_id = frontier.get("claim_id")
        if claim_id is not None:
            frontier_by_claim[require_string(claim_id, f"{frontier_id}.claim_id")].append(
                frontier_id
            )

    rows: list[dict[str, Any]] = []
    for declaration in sorted(inventory_by_decl):
        entry = inventory_by_decl[declaration]
        all_claim_ids = sorted(declaration_claims.get(declaration, set()))
        living_claim_ids = list(entry["living_mind_claim_ids"])
        organ_ids = sorted(
            {organ_by_claim[claim_id] for claim_id in all_claim_ids if claim_id in organ_by_claim}
        )
        frontier_ids = sorted(
            {
                frontier_id
                for claim_id in all_claim_ids
                for frontier_id in frontier_by_claim.get(claim_id, [])
            }
        )
        unresolved_claim_ids = sorted(
            claim_id
            for claim_id in all_claim_ids
            if claim_id not in organ_by_claim and claim_id not in frontier_by_claim
        )

        if living_claim_ids:
            claim_assignment = "living_mind_claim_linked"
        elif all_claim_ids:
            claim_assignment = "non_living_mind_claim_linked_only"
        elif entry["kind"] == "proven":
            claim_assignment = "claim_orphaned_proven"
        elif entry["kind"] == "assumed":
            claim_assignment = "claim_orphaned_assumed"
        else:
            claim_assignment = "claim_orphaned_not_registered"

        if organ_ids:
            organ_assignment = "assigned_by_exact_claim_id"
        elif all_claim_ids:
            organ_assignment = "unassigned_claim_not_carried_by_architecture_organ"
        else:
            organ_assignment = "unassigned_no_claim_link"

        if frontier_ids:
            frontier_assignment = "assigned_by_exact_claim_id"
        elif all_claim_ids:
            frontier_assignment = "unassigned_claim_has_no_coverage_frontier"
        else:
            frontier_assignment = "unassigned_no_claim_link"

        rows.append(
            {
                "declaration": declaration,
                "kind": entry["kind"],
                "inventory_classification": entry["classification"],
                "claim_ids": all_claim_ids,
                "living_mind_claim_ids": living_claim_ids,
                "organ_ids": organ_ids,
                "rung_ids": [],
                "frontier_ids": frontier_ids,
                "unresolved_claim_ids": unresolved_claim_ids,
                "assignment": {
                    "claim": claim_assignment,
                    "organ": organ_assignment,
                    "rung": (
                        "unassigned_no_declaration_specific_rung_relation_in_sources"
                    ),
                    "frontier": frontier_assignment,
                },
                "kernel_status": entry["formal_status"]["kernel_status"],
                "work_status": entry["formal_status"]["work_status"],
                "claim_link_status": entry["formal_status"]["claim_link_status"],
                "packet_scope_status": entry["formal_status"]["packet_scope_status"],
                "work_ids": entry["formal_status"]["work_ids"],
                "context_work_ids": entry["formal_status"]["context_work_ids"],
                "candidate_sources": entry["formal_status"]["candidate_sources"],
                "authority": entry["formal_status"]["authority"],
                "credit": entry["formal_status"]["credit"],
            }
        )

    kind_counts = Counter(row["kind"] for row in rows)
    assignment_counts = Counter(row["assignment"]["claim"] for row in rows)
    organ_mapped = sum(bool(row["organ_ids"]) for row in rows)
    frontier_mapped = sum(bool(row["frontier_ids"]) for row in rows)
    all_claim_linked = sum(bool(row["claim_ids"]) for row in rows)
    lm_claim_linked = sum(bool(row["living_mind_claim_ids"]) for row in rows)
    claim_orphaned_proven = sum(
        row["assignment"]["claim"] == "claim_orphaned_proven" for row in rows
    )
    claim_orphaned_assumed = sum(
        row["assignment"]["claim"] == "claim_orphaned_assumed" for row in rows
    )
    claim_orphaned_not_registered = sum(
        row["assignment"]["claim"] == "claim_orphaned_not_registered" for row in rows
    )

    if any(row["rung_ids"] for row in rows):
        raise MapError("rung ids appeared without a declaration-specific source relation")

    source_bindings = [source_binding(ARCHITECTURE_PATH)]
    source_bindings.extend(source_binding(path) for path in claim_paths)

    return {
        "schema_version": SCHEMA_VERSION,
        "id": "LM-FORMAL-DECLARATION-MAP-V2",
        "authority": AUTHORITY,
        "scope": {
            "statement": (
                "A deterministic, non-promoting join of the shared formal-frontier row "
                "universe to existing claim, organ, and coverage-frontier identifiers."
            ),
            "rung_rule": (
                "No rung is assigned because neither the generated inventory nor the "
                "architecture/claim sources contain a declaration-specific rung relation."
            ),
            "not_authority_for": [
                "claim truth",
                "claim creation",
                "organ status",
                "rung status or closure",
                "frontier closure",
                "capability or gate credit",
                "packet lifecycle",
                "empirical validation",
            ],
        },
        "mechanical_rules": [
            "claim_ids are exact formalization.lean_decls membership in program/claims/*.json",
            "living_mind_claim_ids must agree with the shared pure projector's exact claim join",
            "organ_ids are exact equality joins from claim id to architecture organs[].claim_id",
            "frontier_ids are exact equality joins from claim id to coverage_frontier[].claim_id",
            "rung_ids remain empty absent a declaration-specific relation",
            "every credit field is false",
        ],
        "source_bindings": source_bindings,
        "summary": {
            "formal_frontier_rows": len(rows),
            "registered_declarations": kind_counts["proven"] + kind_counts["assumed"],
            "proven_declarations": kind_counts["proven"],
            "assumed_declarations": kind_counts["assumed"],
            "not_registered_declarations": kind_counts["not_registered"],
            "claim_files": len(claim_paths),
            "all_claim_reference_edges": sum(len(row["claim_ids"]) for row in rows),
            "all_claim_linked_unique_declarations": all_claim_linked,
            "living_mind_claim_reference_edges": sum(
                len(row["living_mind_claim_ids"]) for row in rows
            ),
            "living_mind_claim_linked_unique_declarations": lm_claim_linked,
            "claim_orphaned_proven_declarations": claim_orphaned_proven,
            "claim_orphaned_assumed_declarations": claim_orphaned_assumed,
            "claim_orphaned_not_registered_declarations": claim_orphaned_not_registered,
            "claim_orphaned_assumed_declaration_ids": [
                row["declaration"]
                for row in rows
                if row["assignment"]["claim"] == "claim_orphaned_assumed"
            ],
            "non_living_mind_claim_linked_only_declarations": assignment_counts[
                "non_living_mind_claim_linked_only"
            ],
            "non_living_mind_claim_ids_on_non_lm_only_declarations": sorted(
                {
                    claim_id
                    for row in rows
                    if row["assignment"]["claim"]
                    == "non_living_mind_claim_linked_only"
                    for claim_id in row["claim_ids"]
                }
            ),
            "living_mind_unlinked_declarations": len(rows) - lm_claim_linked,
            "organ_mapped_declarations": organ_mapped,
            "rung_mapped_declarations": 0,
            "frontier_mapped_declarations": frontier_mapped,
            "claim_assignment_counts": dict(sorted(assignment_counts.items())),
            "architecture_organs": len(organ_by_claim),
            "architecture_rungs": len(all_rung_ids),
            "coverage_frontiers": sum(len(ids) for ids in frontier_by_claim.values())
            + sum(
                1
                for item in architecture["coverage_frontier"]
                if item.get("claim_id") is None
            ),
        },
        "formal_frontier": {
            "source_snapshot": formal_frontier["source_snapshot"],
            "status_vocabularies": formal_frontier["status_vocabularies"],
            "summary": formal_frontier["summary"],
        },
        "declarations": rows,
    }


def render_tsv(payload: dict[str, Any]) -> str:
    def render_ids(values: list[str]) -> str:
        # Preserve all eight TSV columns without emitting Git-trailing tabs for
        # empty suffix columns. The marker is display-only; JSON remains the
        # machine authority.
        return ",".join(values) if values else "[]"

    columns = [
        "declaration",
        "kind",
        "kernel_status",
        "work_status",
        "claim_link_status",
        "packet_scope_status",
        "claim_assignment",
        "claim_ids",
        "living_mind_claim_ids",
        "organ_ids",
        "rung_ids",
        "frontier_ids",
    ]
    lines = ["\t".join(columns)]
    for row in payload["declarations"]:
        values = [
            row["declaration"],
            row["kind"],
            row["kernel_status"],
            row["work_status"],
            row["claim_link_status"],
            row["packet_scope_status"],
            row["assignment"]["claim"],
            render_ids(row["claim_ids"]),
            render_ids(row["living_mind_claim_ids"]),
            render_ids(row["organ_ids"]),
            render_ids(row["rung_ids"]),
            render_ids(row["frontier_ids"]),
        ]
        if any("\t" in value or "\n" in value for value in values):
            raise MapError(f"TSV-unsafe value in {row['declaration']}")
        lines.append("\t".join(values))
    return "\n".join(lines) + "\n"


def render_report(payload: dict[str, Any]) -> str:
    summary = payload["summary"]
    formal_summary = payload["formal_frontier"]["summary"]
    orphan_assumed_ids = summary["claim_orphaned_assumed_declaration_ids"]
    if (
        summary["claim_orphaned_proven_declarations"] == 207
        and orphan_assumed_ids == ["Foundation.Rung1.K_BKT"]
    ):
        prior_census_note = f"""The previously reported “207 claim-orphaned declarations” is correct for the
**proven** subset. The complete current denominator is {summary['registered_declarations']},
so the exact unlinked total is 207 proven declarations plus the single assumption
`Foundation.Rung1.K_BKT`."""
    else:
        prior_census_note = (
            "The earlier 207-proven-orphan baseline no longer matches these bound inputs: "
            f"the current map has {summary['claim_orphaned_proven_declarations']} proven "
            f"and {summary['claim_orphaned_assumed_declarations']} assumed claim-orphans. "
            "That drift must be reviewed rather than silently normalized."
        )
    non_lm_claims = ", ".join(
        f"`{claim_id}`"
        for claim_id in summary["non_living_mind_claim_ids_on_non_lm_only_declarations"]
    ) or "no non-Living-Mind claim"
    return f"""# Formal declaration map — 2026-08-07

Status: **creditless index only**. This document and its generated map create no
claim, packet, organ status, experiment-rung status, frontier closure, capability,
or gate credit.

## Census

- Registered Lean declarations: **{summary['registered_declarations']}**
  ({summary['proven_declarations']} proven, {summary['assumed_declarations']} assumed).
- Formal-frontier rows: **{summary['formal_frontier_rows']}**, including
  **{summary['not_registered_declarations']}** exact claim/submission outputs not yet registered.
- Work status: `{json.dumps(formal_summary['work_status'], sort_keys=True)}`.
- Claim-link status: `{json.dumps(formal_summary['claim_link_status'], sort_keys=True)}`.
- Current packet-scope status: `{json.dumps(formal_summary['packet_scope_status'], sort_keys=True)}`.
- True credit bits: **{formal_summary['credit_true_total']}** (required to remain zero).
- Linked by at least one of all {summary['claim_files']} current claim files: **{summary['all_claim_linked_unique_declarations']}**
  unique declarations across {summary['all_claim_reference_edges']} claim/declaration edges.
- Therefore unlinked by every claim: **{summary['claim_orphaned_proven_declarations']} proven + {summary['claim_orphaned_assumed_declarations']} assumed = {summary['claim_orphaned_proven_declarations'] + summary['claim_orphaned_assumed_declarations']}**.
- Linked specifically by Living Mind claims: **{summary['living_mind_claim_linked_unique_declarations']}**
  unique declarations across {summary['living_mind_claim_reference_edges']} edges; **{summary['living_mind_unlinked_declarations']}**
  registered declarations have no Living Mind claim link.
- Exact claim joins mechanically map **{summary['organ_mapped_declarations']}** declarations to at
  least one organ and **{summary['frontier_mapped_declarations']}** to at least one named coverage
  frontier.
- Experiment-rung mappings: **0**. The current inventory, claims, and architecture
  contain 54 rungs but no declaration-specific theorem-to-rung relation. Assigning a
  theorem to a rung by name or intuition would repeat the scope-promotion defect this
  index is meant to expose.

{prior_census_note} For Living Mind claims alone, the current map leaves
{summary['living_mind_unlinked_declarations']} declarations unlinked; {summary['non_living_mind_claim_linked_only_declarations']} of those are linked only outside the Living Mind claim
family, through {non_lm_claims}.

## Mechanical boundary

The generator performs only exact joins already represented in machine sources:

1. declaration → claim through `formalization.lean_decls`;
2. claim → organ through exact equality with `organs[].claim_id`;
3. claim → frontier through exact equality with `coverage_frontier[].claim_id`.

Every row is present, including every unassigned row. Every credit flag is false.
The generator calls the same pure projector as `foundationctl`, then retains the
complete architecture/claim joins and offers `--check` byte equality for JSON, TSV,
and this report. It never reads the generated Living Mind inventory or this map as an
authority, so there is no generated-output cycle or competing ledger.

Run:

```sh
python3 experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py --check
```

The next lawful enrichment is to add reviewed, declaration-specific mapping edges to
an authority source. This index must not infer those edges from theorem names.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true", help="write deterministic outputs")
    group.add_argument("--check", action="store_true", help="verify outputs byte-for-byte")
    args = parser.parse_args()

    payload = build()
    outputs = {
        JSON_OUTPUT_PATH: canonical_json(payload),
        TSV_OUTPUT_PATH: render_tsv(payload),
        REPORT_OUTPUT_PATH: render_report(payload),
    }
    if args.write:
        HERE.mkdir(parents=True, exist_ok=True)
        for path, text in outputs.items():
            path.write_text(text, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)}")
        return 0

    stale: list[str] = []
    for path, expected in outputs.items():
        actual = path.read_text(encoding="utf-8") if path.exists() else ""
        if actual != expected:
            stale.append(path.relative_to(ROOT).as_posix())
    if stale:
        raise SystemExit("formal declaration map stale: " + ", ".join(stale))
    print(
        "FORMAL DECLARATION MAP CURRENT: "
        f"{payload['summary']['registered_declarations']} declarations; "
        f"{payload['summary']['claim_orphaned_proven_declarations']} proven + "
        f"{payload['summary']['claim_orphaned_assumed_declarations']} assumed claim-orphaned; "
        "0 inferred rung mappings"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
