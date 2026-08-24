"""Append-only, creditless front door for proposed research work.

Backlog records are intentionally weaker than WorkSpecs.  Any agent may author
one on a non-main branch, but the record cannot execute work, grant credit, or
change a hypothesis.  Canonical adoption still happens through normal review.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
from typing import Any

from experiments.lm_core.command_center import research_hypotheses, work_objects


BACKLOG_ROOT = Path("program/research_backlog")
BACKLOG_SCHEMA = Path("program/schema/research_backlog.schema.json")
PROVIDERS = {"anthropic", "fable", "hermes", "human", "openai", "other"}
WORK_KINDS = {"architectural", "engineering", "empirical", "formal"}
PRIORITIES = {"P0", "P1", "P2", "P3"}


class BacklogError(RuntimeError):
    """A proposal cannot enter the inert backlog without losing its boundary."""


def _git(repo_root: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", *args], cwd=repo_root, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if completed.returncode != 0:
        raise BacklogError(completed.stderr.strip() or "git command failed")
    return completed.stdout.strip()


def _load(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise BacklogError(f"cannot read backlog JSON {path}: {exc}") from exc


def _safe_paths(values: Any, label: str) -> list[str]:
    if not isinstance(values, list) or any(not isinstance(item, str) for item in values):
        raise BacklogError(f"{label} must be an array of Foundation-relative paths")
    result = sorted(set(values))
    for value in result:
        path = PurePosixPath(value)
        if not value or path.is_absolute() or ".." in path.parts or value != path.as_posix():
            raise BacklogError(f"unsafe {label} path: {value!r}")
    return result


def _string_array(values: Any, label: str, *, nonempty: bool = False) -> list[str]:
    if (
        not isinstance(values, list)
        or any(not isinstance(item, str) or not item.strip() for item in values)
    ):
        raise BacklogError(f"{label} must be an array of nonblank strings")
    result = sorted(set(values))
    if nonempty and not result:
        raise BacklogError(f"{label} must not be empty")
    return result


def record_sha256(record: dict[str, Any]) -> str:
    core = {
        key: value for key, value in record.items()
        if key not in {"proposal_id", "content_sha256"}
    }
    return hashlib.sha256(work_objects.stable_json_bytes(core)).hexdigest()


def _validate_record(
    record: dict[str, Any], schema: dict[str, Any], hypotheses: dict[str, dict[str, Any]]
) -> list[str]:
    errors = work_objects.schema_errors(record, schema)
    digest = record_sha256(record)
    if record.get("content_sha256") != digest:
        errors.append("content_sha256 does not match the exact record preimage")
    if record.get("proposal_id") != f"RSCH-{digest[:20]}":
        errors.append("proposal_id does not match content_sha256")
    for link in record.get("hypothesis_links", []):
        hypothesis_id = link.get("hypothesis_id") if isinstance(link, dict) else None
        hypothesis = hypotheses.get(hypothesis_id)
        if hypothesis is None:
            errors.append(f"unknown backlog hypothesis {hypothesis_id!r}")
        elif link.get("definition_sha256") != hypothesis["definition_sha256"]:
            errors.append(f"backlog hypothesis definition drift: {hypothesis_id}")
    return sorted(set(errors))


def load_backlog(repo_root: Path) -> list[dict[str, Any]]:
    schema = _load(repo_root / BACKLOG_SCHEMA)
    hypotheses = research_hypotheses.load_registry(repo_root)
    rows: list[dict[str, Any]] = []
    root = repo_root / BACKLOG_ROOT
    for path in sorted(root.glob("RSCH-*.json")) if root.exists() else []:
        raw = path.read_bytes()
        try:
            record = work_objects.parse_json_bytes(raw, require_stable=True)
        except work_objects.WorkObjectError as exc:
            raise BacklogError(f"invalid backlog record {path}: {exc}") from exc
        errors = _validate_record(record, schema, hypotheses)
        if path.name != f"{record.get('proposal_id')}.json":
            errors.append("backlog filename does not match proposal_id")
        if errors:
            raise BacklogError(f"invalid backlog record {path}: {'; '.join(errors)}")
        rows.append(record)
    ids = [row["proposal_id"] for row in rows]
    if ids != sorted(set(ids)):
        raise BacklogError("backlog proposal identities must be sorted and unique")
    return rows


def add_proposal(
    repo_root: Path,
    proposal_path: Path,
    *,
    actor: str,
    provider: str,
    dry_run: bool = False,
) -> dict[str, Any]:
    if not actor.strip():
        raise BacklogError("--actor must be nonblank")
    if provider not in PROVIDERS:
        raise BacklogError(f"unsupported provider {provider!r}")
    proposal = _load(proposal_path)
    required = {"domain_id", "subdomain_id", "summary", "title"}
    allowed = {
        "domain_id", "hypothesis_ids", "priority", "risks", "subdomain_id",
        "success_criteria", "suggested_read_paths", "suggested_write_paths",
        "summary", "title", "work_kind",
    }
    if (
        not isinstance(proposal, dict)
        or not required.issubset(proposal)
        or not set(proposal).issubset(allowed)
    ):
        raise BacklogError(
            "proposal requires domain_id, subdomain_id, title, and summary; "
            "optional fields are: " + ", ".join(sorted(allowed - required))
        )
    priority = proposal.get("priority", "P2")
    work_kind = proposal.get("work_kind", "architectural")
    if priority not in PRIORITIES:
        raise BacklogError("priority must be P0, P1, P2, or P3")
    if work_kind not in WORK_KINDS:
        raise BacklogError("invalid work_kind")
    if not isinstance(proposal["title"], str) or not proposal["title"].strip():
        raise BacklogError("title must be nonblank")
    if not isinstance(proposal["summary"], str) or not proposal["summary"].strip():
        raise BacklogError("summary must be nonblank")

    hypotheses = research_hypotheses.load_registry(repo_root)
    # Intake is where a hypothesis may first be noticed.  Requiring an already
    # registered hypothesis here loses exactly the early signal this ledger is
    # meant to preserve.
    hypothesis_ids = _string_array(proposal.get("hypothesis_ids", []), "hypothesis_ids")
    unknown = sorted(set(hypothesis_ids) - hypotheses.keys())
    if unknown:
        raise BacklogError("unknown hypothesis_ids: " + ", ".join(unknown))
    domains = _load(repo_root / research_hypotheses.DOMAIN_REGISTRY)
    domain_map = {
        row["domain_id"]: {item["subdomain_id"] for item in row["subdomains"]}
        for row in domains["domains"]
    }
    if proposal["domain_id"] not in domain_map:
        raise BacklogError(f"unknown domain_id {proposal['domain_id']!r}")
    if proposal["subdomain_id"] not in domain_map[proposal["domain_id"]]:
        raise BacklogError("subdomain_id does not belong to domain_id")

    record: dict[str, Any] = {
        "$schema": "../schema/research_backlog.schema.json",
        "schema_version": 1,
        "authority": "unadjudicated_agent_proposal",
        "credit": False,
        "execution_authorized": False,
        "status": "queued_for_scoping",
        "submitted_at": dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
        "submitted_by": {
            "actor": actor,
            "provider": provider,
            "commit": _git(repo_root, "rev-parse", "HEAD"),
            "tree": _git(repo_root, "rev-parse", "HEAD^{tree}"),
        },
        "domain_id": proposal["domain_id"],
        "subdomain_id": proposal["subdomain_id"],
        "work_kind": work_kind,
        "priority": priority,
        "title": proposal["title"].strip(),
        "summary": proposal["summary"].strip(),
        "hypothesis_links": [
            {
                "hypothesis_id": item,
                "definition_sha256": hypotheses[item]["definition_sha256"],
            }
            for item in hypothesis_ids
        ],
        "success_criteria": _string_array(
            proposal.get("success_criteria", []), "success_criteria"
        ),
        "risks": _string_array(proposal.get("risks", []), "risks"),
        "suggested_read_paths": _safe_paths(
            proposal.get("suggested_read_paths", []), "suggested_read_paths"
        ),
        "suggested_write_paths": _safe_paths(
            proposal.get("suggested_write_paths", []), "suggested_write_paths"
        ),
    }
    digest = record_sha256(record)
    record["content_sha256"] = digest
    record["proposal_id"] = f"RSCH-{digest[:20]}"
    schema = _load(repo_root / BACKLOG_SCHEMA)
    errors = _validate_record(record, schema, hypotheses)
    if errors:
        raise BacklogError("compiled backlog record is invalid: " + "; ".join(errors))
    destination = repo_root / BACKLOG_ROOT / f"{record['proposal_id']}.json"
    if destination.exists():
        if destination.read_bytes() != work_objects.stable_json_bytes(record):
            raise BacklogError(f"proposal identity collision at {destination}")
    elif not dry_run:
        if _git(repo_root, "branch", "--show-current") == "main":
            raise BacklogError("backlog additions must be authored on a non-main branch")
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open("x", encoding="utf-8") as handle:
            handle.write(work_objects.stable_json(record))
    return {
        "proposal_id": record["proposal_id"],
        "content_sha256": digest,
        "path": str(destination.relative_to(repo_root)),
        "status": "dry_run" if dry_run else "queued_for_scoping",
    }


def snapshot(repo_root: Path) -> dict[str, Any]:
    rows = load_backlog(repo_root)
    return {
        "count": len(rows),
        "authority": "unadjudicated_only",
        "execution_authorized": False,
        "proposals": rows,
    }
