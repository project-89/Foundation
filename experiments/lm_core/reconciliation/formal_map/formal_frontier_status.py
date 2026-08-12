"""Pure, conservative formal-frontier status projection.

This module has no filesystem or Git access.  Callers must supply parsed,
content-bound authorities.  It intentionally keeps kernel, work, claim-link,
and present packet-scope status independent and grants no credit.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Mapping
from typing import Any


KERNEL_STATUSES = frozenset({"proven", "assumed", "not_registered"})
WORK_STATUSES = frozenset({
    "mapped_submitted",
    "mapped_complete",
    "mapped_blocked",
    "mapped_retired",
    "legacy_unlinked",
    "missing_no_durable_relation",
    "ambiguous_multiple_relations",
})
CLAIM_LINK_STATUSES = frozenset({
    "exact_claim_linked",
    "claim_orphaned",
    "unresolved_claim_reference",
})
PACKET_SCOPE_STATUSES = frozenset({
    "within_current_scope",
    "outside_current_scope",
    "unknown_no_candidate_source_binding",
    "unknown_missing_packet",
    "ambiguous_source_binding",
    "not_applicable_no_work_relation",
})
CREDIT_FIELDS = (
    "claim",
    "theorem",
    "evidence",
    "integration",
    "capability",
    "rung",
    "packet",
    "gate",
)


class ProjectionError(ValueError):
    """A supplied authority cannot support a deterministic status projection."""


def _mapping(value: Any, label: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise ProjectionError(f"{label} must be an object")
    return value


def _string(value: Any, label: str) -> str:
    if type(value) is not str or not value:
        raise ProjectionError(f"{label} must be a nonempty string")
    return value


def _sorted_unique_strings(value: Any, label: str) -> list[str]:
    if not isinstance(value, (list, tuple, set, frozenset)):
        raise ProjectionError(f"{label} must be a string collection")
    rows = [_string(item, label) for item in value]
    if len(rows) != len(set(rows)):
        raise ProjectionError(f"{label} must be unique")
    return sorted(rows)


def _formal_work_index(work_registry: Mapping[str, Any]) -> dict[str, Mapping[str, Any]]:
    raw_items = work_registry.get("work_items")
    if not isinstance(raw_items, list):
        raise ProjectionError("work registry work_items must be an array")
    result: dict[str, Mapping[str, Any]] = {}
    for index, raw in enumerate(raw_items):
        work = _mapping(raw, f"work_items[{index}]")
        work_id = _string(work.get("id"), f"work_items[{index}].id")
        if work_id in result:
            raise ProjectionError(f"duplicate work item {work_id}")
        if work.get("work_type") == "formalization":
            result[work_id] = work
    return result


def _formal_context_declarations(work: Mapping[str, Any], work_id: str) -> list[str]:
    focus = _mapping(work.get("focus"), f"work {work_id}.focus")
    rows = focus.get("formal_context", [])
    if not isinstance(rows, list):
        raise ProjectionError(f"work {work_id}.focus.formal_context must be an array")
    declarations: list[str] = []
    for index, raw in enumerate(rows):
        row = _mapping(raw, f"work {work_id}.formal_context[{index}]")
        if row.get("relation") != "explicit_unlinked_context":
            raise ProjectionError(
                f"work {work_id}.formal_context[{index}] has an unknown relation"
            )
        declarations.append(_string(
            row.get("declaration"),
            f"work {work_id}.formal_context[{index}].declaration",
        ))
    if len(declarations) != len(set(declarations)):
        raise ProjectionError(f"work {work_id}.formal_context contains duplicate declarations")
    return sorted(declarations)


def _claim_links(claims: Mapping[str, Mapping[str, Any]]) -> dict[str, list[str]]:
    links: dict[str, list[str]] = defaultdict(list)
    for claim_id, raw in sorted(claims.items()):
        claim = _mapping(raw, f"claim {claim_id}")
        formalization = _mapping(claim.get("formalization"), f"claim {claim_id}.formalization")
        declarations = _sorted_unique_strings(
            formalization.get("lean_decls", []),
            f"claim {claim_id}.formalization.lean_decls",
        )
        for declaration in declarations:
            links[declaration].append(claim_id)
    return dict(links)


def _submission_relations(
    events: Mapping[str, Mapping[str, Any]],
    formal_work: Mapping[str, Mapping[str, Any]],
) -> dict[str, list[dict[str, Any]]]:
    relations: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for event_id, raw in sorted(events.items()):
        event = _mapping(raw, f"event {event_id}")
        payload = event.get("payload")
        if event.get("kind") != "decision" or not isinstance(payload, Mapping):
            continue
        if payload.get("decision") != "submit_living_mind_work":
            continue
        work_id = payload.get("work_id")
        if work_id not in formal_work:
            continue
        binding = payload.get("formal_submission")
        if not isinstance(binding, Mapping) or binding.get("binding_version") != 1:
            continue
        declarations = _sorted_unique_strings(
            binding.get("declared_outputs"),
            f"event {event_id}.formal_submission.declared_outputs",
        )
        sources = binding.get("candidate_sources")
        if not isinstance(sources, list) or not sources:
            raise ProjectionError(f"event {event_id} has no candidate sources")
        source_rows: list[dict[str, Any]] = []
        for index, source_raw in enumerate(sources):
            source = _mapping(source_raw, f"event {event_id}.candidate_sources[{index}]")
            source_rows.append({
                "path": _string(source.get("path"), "candidate source path"),
                "git_blob_oid": _string(source.get("git_blob_oid"), "candidate source blob"),
                "sha256": _string(source.get("sha256"), "candidate source SHA-256"),
                "bytes": source.get("bytes"),
            })
        if source_rows != sorted(source_rows, key=lambda row: row["path"]):
            raise ProjectionError(f"event {event_id} candidate sources are not sorted")
        relation = {
            "event_id": event_id,
            "event_content_sha256": _string(
                event.get("content_sha256"), f"event {event_id}.content_sha256"
            ),
            "work_id": work_id,
            "work_queue_state": formal_work[work_id].get("queue_state"),
            "packet_id": formal_work[work_id].get("packet_id"),
            "formal_request_sha256": _string(
                binding.get("formal_request_sha256"),
                f"event {event_id}.formal_request_sha256",
            ),
            "candidate_sources": source_rows,
        }
        for declaration in declarations:
            relations[declaration].append(relation)
    return dict(relations)


def _work_status(relations: list[dict[str, Any]], legacy: bool) -> str:
    if len(relations) > 1:
        return "ambiguous_multiple_relations"
    if not relations:
        return "legacy_unlinked" if legacy else "missing_no_durable_relation"
    queue_state = relations[0]["work_queue_state"]
    if queue_state == "submitted":
        return "mapped_submitted"
    if queue_state == "complete":
        return "mapped_complete"
    if queue_state in {"blocked", "paused", "failed"}:
        return "mapped_blocked"
    if queue_state == "retired":
        return "mapped_retired"
    raise ProjectionError(f"mapped work has unsupported queue state {queue_state!r}")


def _packet_status(
    relations: list[dict[str, Any]],
    legacy: bool,
    packets: Mapping[str, Mapping[str, Any]],
    packet_scope_allows: Callable[[str, list[str]], bool],
) -> tuple[str, Mapping[str, Any] | None]:
    if len(relations) > 1:
        return "ambiguous_source_binding", None
    if not relations:
        return (
            "unknown_no_candidate_source_binding" if legacy
            else "not_applicable_no_work_relation",
            None,
        )
    relation = relations[0]
    packet_id = relation["packet_id"]
    packet = packets.get(packet_id)
    if not isinstance(packet, Mapping):
        return "unknown_missing_packet", None
    allowed = packet.get("write_scope")
    if not isinstance(allowed, list):
        raise ProjectionError(f"packet {packet_id} write_scope must be an array")
    status = (
        "within_current_scope"
        if all(packet_scope_allows(source["path"], allowed) for source in relation["candidate_sources"])
        else "outside_current_scope"
    )
    return status, packet


def project_formal_frontier(
    *,
    proof_registry: Mapping[str, str],
    claims: Mapping[str, Mapping[str, Any]],
    work_registry: Mapping[str, Any],
    events: Mapping[str, Mapping[str, Any]],
    packets: Mapping[str, Mapping[str, Any]],
    legacy_declarations: Iterable[str],
    registry_authority: Mapping[str, Any],
    work_registry_authority: Mapping[str, Any],
    work_record_authorities: Mapping[str, Mapping[str, Any]],
    cutover_authority: Mapping[str, Any],
    claim_authorities: Mapping[str, Mapping[str, Any]],
    packet_authorities: Mapping[str, Mapping[str, Any]],
    packet_scope_allows: Callable[[str, list[str]], bool],
) -> dict[str, Any]:
    """Return deterministic rows and counts from exact supplied authorities."""
    proof = dict(proof_registry)
    if any(kind not in {"proven", "assumed"} for kind in proof.values()):
        raise ProjectionError("proof registry contains an unknown kernel kind")
    legacy = set(_sorted_unique_strings(list(legacy_declarations), "legacy declarations"))
    formal_work = _formal_work_index(work_registry)
    formal_context = {
        work_id: _formal_context_declarations(work, work_id)
        for work_id, work in formal_work.items()
    }
    claim_links = _claim_links(claims)
    relations = _submission_relations(events, formal_work)
    universe = sorted(set(proof) | set(claim_links) | set(relations))
    rows: list[dict[str, Any]] = []
    for declaration in universe:
        declaration_relations = relations.get(declaration, [])
        declaration_claims = sorted(claim_links.get(declaration, []))
        kernel_status = proof.get(declaration, "not_registered")
        work_status = _work_status(declaration_relations, declaration in legacy)
        if declaration_claims and declaration not in proof and declaration not in relations:
            claim_status = "unresolved_claim_reference"
        elif declaration_claims:
            claim_status = "exact_claim_linked"
        else:
            claim_status = "claim_orphaned"
        packet_status, packet = _packet_status(
            declaration_relations,
            declaration in legacy,
            packets,
            packet_scope_allows,
        )
        context_work_ids = sorted(
            work_id
            for work_id, declarations in formal_context.items()
            if declaration in declarations
        )
        row = {
            "declaration": declaration,
            "kernel_status": kernel_status,
            "work_status": work_status,
            "claim_link_status": claim_status,
            "packet_scope_status": packet_status,
            "claim_ids": declaration_claims,
            "work_ids": sorted({relation["work_id"] for relation in declaration_relations}),
            "context_work_ids": context_work_ids,
            "candidate_sources": sorted(
                {
                    (source["path"], source["git_blob_oid"], source["sha256"], source["bytes"])
                    for relation in declaration_relations
                    for source in relation["candidate_sources"]
                }
            ),
            "authority": {
                "kernel": dict(registry_authority) if declaration in proof else None,
                "claims": [dict(claim_authorities[claim_id]) for claim_id in declaration_claims],
                "work_relations": [
                    {
                        key: relation[key]
                        for key in (
                            "event_id",
                            "event_content_sha256",
                            "work_id",
                            "work_queue_state",
                            "formal_request_sha256",
                        )
                    }
                    for relation in declaration_relations
                ],
                "work_status": (
                    {
                        "registry": dict(work_registry_authority),
                        "records": [
                            dict(work_record_authorities[relation["work_id"]])
                            for relation in declaration_relations
                        ],
                    }
                    if declaration_relations
                    else ({"cutover": dict(cutover_authority)} if declaration in legacy else None)
                ),
                "current_packet": (
                    dict(packet_authorities[declaration_relations[0]["packet_id"]])
                    if packet is not None
                    else None
                ),
            },
            "credit": {field: False for field in CREDIT_FIELDS},
        }
        # JSON wants records, not tuple encodings used above for deterministic dedupe.
        row["candidate_sources"] = [
            {"path": path, "git_blob_oid": blob, "sha256": digest, "bytes": size}
            for path, blob, digest, size in row["candidate_sources"]
        ]
        if kernel_status not in KERNEL_STATUSES:
            raise ProjectionError("projector emitted an unknown kernel status")
        if work_status not in WORK_STATUSES:
            raise ProjectionError("projector emitted an unknown work status")
        if claim_status not in CLAIM_LINK_STATUSES:
            raise ProjectionError("projector emitted an unknown claim status")
        if packet_status not in PACKET_SCOPE_STATUSES:
            raise ProjectionError("projector emitted an unknown packet status")
        if any(row["credit"].values()):
            raise ProjectionError("formal status projection attempted credit")
        rows.append(row)
    summary = {
        "rows": len(rows),
        "kernel_status": dict(sorted(Counter(row["kernel_status"] for row in rows).items())),
        "work_status": dict(sorted(Counter(row["work_status"] for row in rows).items())),
        "claim_link_status": dict(sorted(Counter(row["claim_link_status"] for row in rows).items())),
        "packet_scope_status": dict(sorted(Counter(row["packet_scope_status"] for row in rows).items())),
        "credit_true_total": sum(
            bool(value) for row in rows for value in row["credit"].values()
        ),
    }
    return {
        "schema_version": 2,
        "authority": "derived_creditless_formal_frontier_status",
        "status_vocabularies": {
            "kernel_status": sorted(KERNEL_STATUSES),
            "work_status": sorted(WORK_STATUSES),
            "claim_link_status": sorted(CLAIM_LINK_STATUSES),
            "packet_scope_status": sorted(PACKET_SCOPE_STATUSES),
        },
        "summary": summary,
        "rows": rows,
    }
