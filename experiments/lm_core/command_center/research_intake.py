"""Unified, creditless intake projection over native and preserved legacy sources.

New proposals enter through :mod:`research_backlog`.  Historical intake remains
immutable in place and is normalized here so operators and Hermes can see one
backlog without rewriting provenance.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any, Iterable, Mapping

from experiments.lm_core.command_center import research_backlog, work_objects


PROPOSAL_FIELDS = {
    "domain_id", "hypothesis_ids", "priority", "risks", "subdomain_id",
    "success_criteria", "suggested_read_paths", "suggested_write_paths",
    "summary", "title", "work_kind",
}
ADOPTED_PROGRAMS = (
    Path("docs/intake/EXPERIMENTAL_HARDWARE_BRIDGE_2026-08-19"),
    Path("docs/intake/SEQUENTIAL_CRITICAL_PHYSICAL_LEARNING_2026-08-20"),
)
TRANSFORMER_ROOT = Path("docs/intake/TRANSFORMER_LOHE_2026-08-18")
FABLE_ROOT = Path("docs/intake/FABLE_INTAKE_2026-08-17/manifests")
QUERY_INTAKE = Path(
    "experiments/lm_core/intake/"
    "QUERY_DEPENDENT_FLOW_AUTHORIZER_FORMALIZATION_PROPOSAL_2026-08-22.intake.json"
)
INTAKE_SCHEMA = Path("program/schema/research_intake_snapshot.schema.json")


class IntakeError(RuntimeError):
    """The unified intake projection cannot be reconstructed exactly."""


def _load(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise IntakeError(f"cannot read intake JSON {path}: {exc}") from exc


def _digest(value: Any) -> str:
    return hashlib.sha256(work_objects.stable_json_bytes(value)).hexdigest()


def _file_sha256(path: Path) -> str:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError as exc:
        raise IntakeError(f"cannot hash intake source {path}: {exc}") from exc


def _source(repo_root: Path, path: Path, *, origin_id: str | None = None) -> dict[str, Any]:
    absolute = repo_root / path
    result: dict[str, Any] = {
        "path": path.as_posix(),
        "sha256": _file_sha256(absolute),
    }
    if origin_id is not None:
        result["origin_id"] = origin_id
    return result


def _normalize(
    *,
    intake_id: str,
    content_sha256: str,
    authority: str,
    status: str,
    proposal: dict[str, Any],
    source: dict[str, Any],
    adoption: dict[str, Any] | None = None,
    legacy_sources: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    item = {
        "action_authorized": False,
        "adoption": adoption,
        "authority": authority,
        "content_sha256": content_sha256,
        "credit": False,
        "domain_id": proposal.get("domain_id"),
        "execution_authorized": False,
        "hypothesis_ids": sorted(set(proposal.get("hypothesis_ids", []))),
        "intake_id": intake_id,
        "legacy_sources": legacy_sources or [],
        "priority": proposal.get("priority", "P2"),
        "risks": sorted(set(proposal.get("risks", []))),
        "source": source,
        "status": status,
        "subdomain_id": proposal.get("subdomain_id"),
        "success_criteria": sorted(set(proposal.get("success_criteria", []))),
        "suggested_read_paths": sorted(set(proposal.get("suggested_read_paths", []))),
        "suggested_write_paths": sorted(set(proposal.get("suggested_write_paths", []))),
        "summary": proposal.get("summary", ""),
        "title": proposal.get("title", intake_id),
        "work_kind": proposal.get("work_kind", "architectural"),
    }
    item["intake_projection_sha256"] = _digest(item)
    return item


def _native(repo_root: Path) -> Iterable[dict[str, Any]]:
    for record in research_backlog.load_backlog(repo_root):
        proposal = {
            key: record[key]
            for key in (
                "domain_id", "priority", "risks", "subdomain_id", "success_criteria",
                "suggested_read_paths", "suggested_write_paths", "summary", "title",
                "work_kind",
            )
        }
        proposal["hypothesis_ids"] = [
            link["hypothesis_id"] for link in record["hypothesis_links"]
        ]
        relative = research_backlog.BACKLOG_ROOT / f"{record['proposal_id']}.json"
        yield _normalize(
            intake_id=record["proposal_id"],
            content_sha256=record["content_sha256"],
            authority=record["authority"],
            status=record["status"],
            proposal=proposal,
            source=_source(repo_root, relative, origin_id=record["proposal_id"]),
        )


def _adopted_program(repo_root: Path, root: Path) -> Iterable[dict[str, Any]]:
    traceability = _load(repo_root / root / "TRACEABILITY.json")
    decision_path = root / "ADOPTION_DECISION.json"
    decision = _load(repo_root / decision_path)
    files = sorted((repo_root / root).glob("[0-9][0-9]*_*.json"))
    origin_rows = [traceability["program"], *traceability["v2_dependency_order"]]
    if len(files) != len(origin_rows):
        raise IntakeError(f"legacy adoption/file cardinality drift: {root}")
    adopted = set(decision.get("adopted_proposal_ids", []))
    for absolute, origin in zip(files, origin_rows, strict=True):
        proposal = _load(absolute)
        if not isinstance(proposal, dict) or set(proposal) != PROPOSAL_FIELDS:
            raise IntakeError(f"legacy adopted proposal shape drift: {absolute}")
        origin_id = origin["proposal_id"]
        if origin_id not in adopted:
            raise IntakeError(f"legacy proposal lacks adoption grant: {origin_id}")
        relative = absolute.relative_to(repo_root)
        yield _normalize(
            intake_id=origin_id,
            content_sha256=origin["content_sha256"],
            authority="legacy_adopted_intake",
            status="adopted_for_scoping",
            proposal=proposal,
            source=_source(repo_root, relative, origin_id=origin_id),
            adoption={
                "decision_path": decision_path.as_posix(),
                "decision_sha256": _file_sha256(repo_root / decision_path),
                "outcome": decision["outcome"],
            },
        )


def _proposal_directory(repo_root: Path, root: Path) -> Iterable[dict[str, Any]]:
    for absolute in sorted((repo_root / root).glob("[0-9][0-9]_*.json")):
        proposal = _load(absolute)
        if not isinstance(proposal, dict) or set(proposal) != PROPOSAL_FIELDS:
            raise IntakeError(f"legacy proposal shape drift: {absolute}")
        digest = _digest(proposal)
        relative = absolute.relative_to(repo_root)
        yield _normalize(
            intake_id=f"RSCH-{digest[:20]}",
            content_sha256=digest,
            authority="legacy_unadjudicated_intake",
            status="queued_for_scoping",
            proposal=proposal,
            source=_source(repo_root, relative),
        )


def _living_mind_registry(repo_root: Path) -> Iterable[dict[str, Any]]:
    path = Path("program/living_mind/intake.json")
    registry = _load(repo_root / path)
    for record in registry.get("records", []):
        digest = _digest(record)
        kinds = {atom.get("kind") for atom in record.get("atoms", [])}
        proposal = {
            "domain_id": "living_mind",
            "hypothesis_ids": [],
            "priority": "P1",
            "risks": record.get("supplied_answer_risks", []),
            "subdomain_id": "nursery_architecture",
            "success_criteria": [],
            "suggested_read_paths": [record.get("source", {}).get("path", path.as_posix())],
            "suggested_write_paths": [],
            "summary": record.get("summary", ""),
            "title": f"{record['id']} preserved Living Mind intake",
            "work_kind": "formal" if "formalization_proposal" in kinds else "architectural",
        }
        yield _normalize(
            intake_id=record["id"],
            content_sha256=digest,
            authority="legacy_living_mind_intake",
            status=record.get("status", "queued_for_scoping"),
            proposal=proposal,
            source=_source(repo_root, path, origin_id=record["id"]),
        )


def _fable_manifests(repo_root: Path) -> Iterable[dict[str, Any]]:
    for absolute in sorted((repo_root / FABLE_ROOT).glob("manifest_*.json")):
        manifest = _load(absolute)
        digest = _digest(manifest)
        hypotheses = [
            row.get("hypothesis_id")
            for row in manifest.get("hypothesis_links", [])
            if isinstance(row, dict) and isinstance(row.get("hypothesis_id"), str)
        ]
        question_value = manifest.get("question", "")
        question = (
            question_value.get("statement", "")
            if isinstance(question_value, dict)
            else str(question_value)
        )
        claim = manifest.get("claim", {})
        scheduling = manifest.get("scheduling", {})
        proposal = {
            "domain_id": "formal_foundations",
            "hypothesis_ids": hypotheses,
            "priority": scheduling.get("priority", "P2"),
            "risks": ["Preserve the exact registered claim ceiling; intake grants no credit."],
            "subdomain_id": "dynamical_systems",
            "success_criteria": [claim.get("statement", question or "Scope exact formal work.")],
            "suggested_read_paths": manifest.get("read_paths", []),
            "suggested_write_paths": manifest.get("write_paths", []),
            "summary": question or manifest.get("display_id", ""),
            "title": manifest.get("display_id", absolute.stem),
            "work_kind": "formal",
        }
        relative = absolute.relative_to(repo_root)
        yield _normalize(
            intake_id=f"RSCH-{digest[:20]}",
            content_sha256=digest,
            authority="legacy_staged_manifest",
            status="staged_for_adoption",
            proposal=proposal,
            source=_source(repo_root, relative),
        )


def _query_intake(repo_root: Path) -> Iterable[dict[str, Any]]:
    value = _load(repo_root / QUERY_INTAKE)
    digest = _digest(value)
    atoms = value.get("atoms", [])
    paths = sorted({
        path
        for atom in atoms if isinstance(atom, dict)
        for path in atom.get("suggested_write_paths", [])
        if isinstance(path, str)
    })
    proposal = {
        "domain_id": "formal_foundations",
        "hypothesis_ids": [],
        "priority": "P1",
        "risks": value.get("supplied_answer_risks", []),
        "subdomain_id": "dynamical_systems",
        "success_criteria": [
            atom.get("text")
            for atom in atoms
            if isinstance(atom, dict)
            and atom.get("kind") == "formalization_proposal"
            and isinstance(atom.get("text"), str)
        ],
        "suggested_read_paths": [value.get("source_path", QUERY_INTAKE.as_posix())],
        "suggested_write_paths": paths,
        "summary": value.get("summary", ""),
        "title": "Query-dependent flow authorizer formalization",
        "work_kind": "formal",
    }
    yield _normalize(
        intake_id=f"RSCH-{digest[:20]}",
        content_sha256=digest,
        authority="legacy_unadjudicated_intake",
        status="queued_for_scoping",
        proposal=proposal,
        source=_source(repo_root, QUERY_INTAKE),
    )


def load_intake(repo_root: Path) -> list[dict[str, Any]]:
    rows_by_id: dict[str, dict[str, Any]] = {}

    def insert(row: dict[str, Any]) -> None:
        intake_id = row["intake_id"]
        existing = rows_by_id.get(intake_id)
        if existing is not None and existing != row:
            raise IntakeError(f"conflicting unified intake identity: {intake_id}")
        rows_by_id[intake_id] = row

    for row in [*_native(repo_root), *_living_mind_registry(repo_root)]:
        insert(row)
    # Preserve the canonical native record while enriching it with the exact
    # historical adoption that caused the import.
    for root in ADOPTED_PROGRAMS:
        for adopted in _adopted_program(repo_root, root):
            existing = rows_by_id.get(adopted["intake_id"])
            if existing is None:
                rows_by_id[adopted["intake_id"]] = adopted
                continue
            existing["adoption"] = adopted["adoption"]
            existing["status"] = "adopted_for_scoping"
            existing["legacy_sources"] = [adopted["source"]]
            existing["intake_projection_sha256"] = _digest({
                key: value
                for key, value in existing.items()
                if key != "intake_projection_sha256"
            })
    for row in _proposal_directory(repo_root, TRANSFORMER_ROOT):
        duplicate = next((
            existing for existing in rows_by_id.values()
            if existing["title"] == row["title"] and existing["summary"] == row["summary"]
        ), None)
        if duplicate is None:
            insert(row)
        else:
            duplicate["legacy_sources"] = [*duplicate["legacy_sources"], row["source"]]
            duplicate["intake_projection_sha256"] = _digest({
                key: value
                for key, value in duplicate.items()
                if key != "intake_projection_sha256"
            })
    for row in [*_fable_manifests(repo_root), *_query_intake(repo_root)]:
        insert(row)
    rows = sorted(rows_by_id.values(), key=lambda item: item["intake_id"])
    ids = [row["intake_id"] for row in rows]
    if len(ids) != len(set(ids)):
        raise IntakeError("unified intake identities are not unique")
    return rows


def snapshot(repo_root: Path) -> dict[str, Any]:
    rows = load_intake(repo_root)
    result = {
        "action_authorized": False,
        "count": len(rows),
        "credit": False,
        "execution_authorized": False,
        "kind": "foundation_research_intake_snapshot",
        "proposals": rows,
        "schema_version": 1,
    }
    result["snapshot_sha256"] = _digest(result)
    schema = _load(repo_root / INTAKE_SCHEMA)
    errors = work_objects.schema_errors(result, schema)
    if errors:
        raise IntakeError("unified intake snapshot is invalid: " + "; ".join(errors))
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="researchctl intake",
        description="canonical creditless research-intake ledger",
    )
    parser.add_argument("--repo-root", type=Path, default=Path.cwd(), help=argparse.SUPPRESS)
    commands = parser.add_subparsers(dest="intake_command", required=True)
    add = commands.add_parser(
        "add", help="compile one concise direction into immutable inert intake"
    )
    add.add_argument("proposal", type=Path)
    add.add_argument("--actor", required=True)
    add.add_argument("--provider", default="openai", choices=sorted(research_backlog.PROVIDERS))
    add.add_argument("--dry-run", action="store_true")
    add.add_argument("--json", action="store_true")
    listing = commands.add_parser("list", help="list the unified intake census")
    listing.add_argument("--json", action="store_true")
    check = commands.add_parser("check", help="validate the unified intake census")
    check.add_argument("--json", action="store_true")
    return parser


def _print(value: Mapping[str, Any], as_json: bool) -> None:
    if as_json:
        print(work_objects.stable_json(value), end="")
        return
    for key, item in value.items():
        print(f"{key}: {item}")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_root = args.repo_root.resolve()
    try:
        if args.intake_command == "add":
            value = research_backlog.add_proposal(
                repo_root,
                args.proposal.resolve(),
                actor=args.actor,
                provider=args.provider,
                dry_run=args.dry_run,
            )
        else:
            value = snapshot(repo_root)
            if args.intake_command == "check":
                value = {
                    "count": value["count"],
                    "snapshot_sha256": value["snapshot_sha256"],
                    "status": "valid",
                }
        _print(value, args.json)
        return 0
    except (IntakeError, research_backlog.BacklogError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
