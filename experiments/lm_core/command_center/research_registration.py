"""Compile and publish the small, repository-agnostic research manifest.

The manifest is intentionally much smaller than a Living Mind v2 WorkSpec.  It
captures the choices a researcher should make; this module derives the custody,
roles, receipt scope, environment binding, and content-addressed identity.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import secrets
import subprocess
import tempfile
from typing import Any

from experiments.lm_core.command_center import research_executor, research_hypotheses, work_objects


MANIFEST_SCHEMA = Path("experiments/lm_core/research_manifest.schema.json")
MANIFEST_ROOT = Path("experiments/lm_core/research_manifests")
GENERATED_PATHS = (
    "generated/program_status.md",
    "generated/program_graph.json",
    "generated/living_mind_status.md",
    "generated/living_mind_inventory.json",
)
SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS = {
    "RR02_QWEN_HYBRID_LEARNING_V2",
    "RR02_QWEN_HYBRID_LEARNING_V1",
    "SH06_FROZEN_TRANSFORMER_HYBRID_V1",
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_GOVERNED",
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_GOVERNED",
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_GOVERNED",
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_4_GOVERNED",
    "NURSERY_EP_ASSOCIATIVE_COMMIT_V1_GOVERNED",
    "NURSERY_MULTIWELL_APPEND_RECALL_V1_GOVERNED",
    "NURSERY_MULTIWELL_APPEND_RECALL_V2_GOVERNED",
    "TWO_SLOT_DELAY_COVARIANCE_V4_FREEZE_53A4F73C_"
    "PREREG_DBD1FD54_MANIFEST_28824_B824FF56"
}
TYPE_CONFIG: dict[str, dict[str, Any]] = {
    "toy": {
        "gate": "engineering",
        "reviews": ["software"],
        "separate_executor": False,
        "immutable_run_receipt": False,
    },
    "engineering": {
        "gate": "engineering",
        "reviews": ["software"],
        "separate_executor": False,
        "immutable_run_receipt": False,
    },
    "formal": {
        "gate": "engineering",
        "reviews": ["software"],
        "separate_executor": False,
        "immutable_run_receipt": False,
    },
    "scientific": {
        "gate": "scientific",
        "reviews": ["contract", "prereg", "software", "result"],
        "separate_executor": True,
        "immutable_run_receipt": True,
    },
}


class RegistrationError(RuntimeError):
    """A research manifest could not be compiled or registered safely."""


def stable_json(value: Any) -> str:
    return json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _reject_constant(value: str) -> None:
    raise ValueError(f"non-finite JSON number {value!r}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def load_manifest(path: Path, repo_root: Path) -> dict[str, Any]:
    try:
        value = json.loads(
            path.read_text(encoding="utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        raise RegistrationError(f"cannot read experiment manifest {path}: {exc}") from exc
    schema_path = repo_root / MANIFEST_SCHEMA
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RegistrationError(f"cannot read research manifest schema: {exc}") from exc
    errors = work_objects.schema_errors(value, schema)
    if errors:
        raise RegistrationError("invalid research manifest: " + "; ".join(errors))
    assert isinstance(value, dict)
    try:
        research_hypotheses.validate_manifest_links(value, repo_root)
    except research_hypotheses.HypothesisError as exc:
        raise RegistrationError(f"invalid hypothesis links: {exc}") from exc
    return value


def manifest_identity(manifest: dict[str, Any]) -> tuple[str, bytes]:
    raw = stable_json(manifest).encode("utf-8")
    return "lmw2-" + sha256_bytes(raw)[:32], raw


def _roles(experiment_type: str) -> dict[str, Any]:
    if experiment_type == "scientific":
        allowed = [
            "author", "producer", "contract_reviewer", "prereg_reviewer",
            "software_reviewer", "executor", "result_reviewer",
            "decision_maker", "integrator",
        ]
        separated = [
            ("author", "contract_reviewer"),
            ("author", "prereg_reviewer"),
            ("producer", "software_reviewer"),
            ("executor", "result_reviewer"),
            ("executor", "decision_maker"),
            ("result_reviewer", "decision_maker"),
        ]
    else:
        allowed = ["author", "producer", "software_reviewer", "decision_maker", "integrator"]
        separated = [
            ("author", "software_reviewer"),
            ("producer", "software_reviewer"),
            ("producer", "decision_maker"),
            ("software_reviewer", "decision_maker"),
        ]
    return {
        "allowed_roles": allowed,
        "required_separations": [
            {"left_role": left, "right_role": right} for left, right in separated
        ],
    }


def compile_work_spec(
    manifest: dict[str, Any],
    *,
    repo_root: Path,
    authority_commit: str,
    authority_tree: str,
    actor: str,
    session_id: str,
) -> tuple[dict[str, Any], dict[str, Any]]:
    work_id, manifest_raw = manifest_identity(manifest)
    experiment_type = manifest["experiment_type"]
    resource_class = manifest["scheduling"]["resource_class"]
    if (experiment_type == "formal") != (resource_class == "formalization"):
        raise RegistrationError(
            "formal experiment_type and formalization resource_class must be selected together"
        )
    config = TYPE_CONFIG[experiment_type]
    receipt_root = f"experiments/lm_core/reconciliation/v2_receipts/{work_id}"
    manifest_path = str(MANIFEST_ROOT / f"{work_id}.json")
    read_paths = sorted(set([*manifest["read_paths"], manifest_path, receipt_root]))
    write_paths = sorted(set([*manifest["write_paths"], receipt_root]))
    environment = research_executor.safe_environment_profile(
        formal=experiment_type == "formal"
    )
    command = dict(manifest["command"])
    command["environment_sha256"] = environment["sha256"]
    dependencies = sorted(manifest.get("dependencies", []), key=lambda row: row["work_id"])
    scheduling = dict(manifest["scheduling"])
    scheduling["conflicts_with"] = sorted(scheduling.get("conflicts_with", []))
    record: dict[str, Any] = {
        "author": {
            "actor_id": actor,
            "context_sha256": sha256_bytes(manifest_raw),
            "role": "author",
            "session_id": session_id,
        },
        "authorizing_decision_sha256": None,
        "claim_ceiling": [manifest["claim"]],
        "controls": {
            "required_review_kinds": config["reviews"],
            "require_clean_main_candidate": True,
            "require_separate_executor": config["separate_executor"],
            "require_immutable_run_receipt": config["immutable_run_receipt"],
            "require_complete_release_replay": True,
            "scheduling": scheduling,
        },
        "dependencies": dependencies,
        "display_id": manifest["display_id"],
        "exact_commands": [command],
        "gate": config["gate"],
        "generation": 0,
        "object_sha256": "",
        "object_type": "work_spec",
        "predecessor_work_spec_sha256": None,
        "prepublication_commit": authority_commit,
        "prepublication_tree": authority_tree,
        "question": {
            "protocol_evidence_id": manifest.get("protocol_evidence_id"),
            "question_key": manifest["question_key"],
            "statement": manifest["question"],
        },
        "roles": _roles(experiment_type),
        "schema_version": 2,
        "scope": {"read_paths": read_paths, "write_paths": write_paths},
        "work_id": work_id,
    }
    record = work_objects.seal_object(record)
    try:
        validated = work_objects.validate_record(repo_root, record)
    except work_objects.WorkObjectError as exc:
        raise RegistrationError(f"compiled WorkSpec is invalid: {exc}") from exc
    projection = {
        "environment": environment,
        "experiment_type": experiment_type,
        "hypothesis_links": manifest.get("hypothesis_links", []),
        "manifest_path": manifest_path,
        "receipt_root": receipt_root,
        "review_kinds": config["reviews"],
        "scientific_completion_supported": (
            experiment_type != "scientific"
            or manifest.get("protocol_evidence_id")
            in SUPPORTED_SCIENTIFIC_RESULT_PROTOCOLS
        ),
        "work_id": work_id,
        "work_spec_sha256": validated["object_sha256"],
    }
    return validated, projection


def _run(
    argv: list[str], *, cwd: Path, input_text: str | None = None, check: bool = True
) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        argv,
        cwd=cwd,
        input=input_text,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if check and result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "no output"
        raise RegistrationError(
            f"command failed ({result.returncode}): {' '.join(argv)}: {detail}"
        )
    return result


def _git(repo: Path, *args: str) -> str:
    return _run(["git", *args], cwd=repo).stdout.strip()


def _foundation(repo: Path, *args: str, input_text: str | None = None) -> str:
    executable = Path(os.environ.get("FOUNDATIONCTL", repo / "foundationctl")).resolve()
    return _run([str(executable), *args], cwd=repo, input_text=input_text).stdout.strip()


def canonical_main_root(repo_root: Path) -> Path:
    """Resolve the one checked-out symbolic ``main`` worktree."""
    raw = _run(
        ["git", "worktree", "list", "--porcelain", "-z"], cwd=repo_root
    ).stdout
    candidates: list[Path] = []
    for block in raw.strip("\0").split("\0\0") if raw else []:
        fields = block.split("\0")
        worktree_fields = [field[9:] for field in fields if field.startswith("worktree ")]
        if len(worktree_fields) == 1 and "branch refs/heads/main" in fields:
            candidates.append(Path(worktree_fields[0]).resolve())
    if len(candidates) != 1:
        raise RegistrationError(
            "registration requires exactly one checked-out symbolic main "
            f"worktree; found {len(candidates)}"
        )
    main_root = candidates[0]
    if _git(main_root, "branch", "--show-current") != "main":
        raise RegistrationError("resolved canonical worktree is not symbolic main")
    if _git(main_root, "status", "--porcelain"):
        raise RegistrationError("registration publication requires a clean main worktree")
    return main_root


def register_manifest(
    *,
    repo_root: Path,
    manifest_path: Path,
    actor: str | None,
    provider: str,
    model: str,
    dry_run: bool,
) -> dict[str, Any]:
    if dry_run:
        manifest = load_manifest(manifest_path, repo_root)
        if manifest["schema_version"] != 2:
            raise RegistrationError("new research registrations require manifest schema_version 2")
        authority_commit = _git(repo_root, "rev-parse", "HEAD")
        authority_tree = _git(repo_root, "rev-parse", "HEAD^{tree}")
        spec, projection = compile_work_spec(
            manifest,
            repo_root=repo_root,
            authority_commit=authority_commit,
            authority_tree=authority_tree,
            actor=actor or "dry-run-author",
            session_id="dry-run-unpublished",
        )
        try:
            proposed = work_objects.validate_proposed_object(repo_root, spec)
        except work_objects.WorkObjectError as exc:
            raise RegistrationError(f"proposed WorkSpec is not admissible: {exc}") from exc
        return {
            **projection,
            "proposed_object_validation": proposed["status"],
            "status": "dry_run",
            "work_spec": spec,
            "warning": (
                "scientific registration is supported, but autonomous scientific "
                "RunReceipt/review/Decision completion is not yet implemented"
                if manifest["experiment_type"] == "scientific" else None
            ),
        }

    publication_root = canonical_main_root(repo_root)
    # The manifest bytes may come from an agent worktree, but the schema that
    # admits them is always canonical main's schema.
    manifest = load_manifest(manifest_path, publication_root)
    if manifest["schema_version"] != 2:
        raise RegistrationError("new research registrations require manifest schema_version 2")
    authority_commit = _git(publication_root, "rev-parse", "HEAD")
    authority_tree = _git(publication_root, "rev-parse", "HEAD^{tree}")
    packet = json.loads((publication_root / "program/packets/LM-CORE-RIG.json").read_text())
    author = actor or packet["roles"]["author"]
    work_id, normalized_manifest = manifest_identity(manifest)
    nonce = secrets.token_hex(4)
    registration_branch = f"codex/register-{work_id[-8:]}-{nonce}"
    parent = Path(tempfile.mkdtemp(prefix="foundation-research-register."))
    worktree = parent / "worktree"
    session_id: str | None = None
    try:
        _run(
            ["git", "worktree", "add", "-b", registration_branch, str(worktree), authority_commit],
            cwd=publication_root,
        )
        manifest_destination = MANIFEST_ROOT / f"{work_id}.json"
        object_scope = f"program/living_mind/work_objects/{work_id}/work_spec"
        session_args = [
            "session-start", "--actor", author, "--provider", provider, "--model", model,
            "--packet", "LM-CORE-RIG", "--role", "author", "--mode", "write",
            "--ttl-hours", "2", "--path", str(manifest_destination), "--path", object_scope,
        ]
        for path in GENERATED_PATHS:
            session_args.extend(["--path", path])
        session_id = _foundation(worktree, *session_args).splitlines()[0]
        spec, projection = compile_work_spec(
            manifest,
            repo_root=worktree,
            authority_commit=authority_commit,
            authority_tree=authority_tree,
            actor=author,
            session_id=session_id,
        )
        destination = worktree / manifest_destination
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(normalized_manifest)
        publication = json.loads(
            _foundation(
                worktree, "lm-work-object-publish", "--record-file", "-",
                input_text=stable_json(spec),
            )
        )
        object_path = publication["path"]
        _run(["git", "add", "--", str(manifest_destination), object_path], cwd=worktree)
        _run(
            ["git", "commit", "-m", f"research: register {manifest['display_id']}"],
            cwd=worktree,
        )
        registration_commit = _git(worktree, "rev-parse", "HEAD")
        handoff_path = _foundation(
            worktree,
            "handoff", "--session", session_id, "--status", "complete",
            "--summary", f"Registered bounded research manifest {manifest['display_id']} ({work_id}).",
            "--validation", "WorkSpec schema and proposed-object publication PASS",
            "--next-action", f"researchctl plan --work {work_id}",
            "--render-generated",
        )
        session_id = None
        _run(["git", "add", "--", handoff_path, *GENERATED_PATHS], cwd=worktree)
        _run(
            ["git", "commit", "-m", f"research: settle registration {work_id}"],
            cwd=worktree,
        )
        final_commit = _git(worktree, "rev-parse", "HEAD")
        final_tree = _git(worktree, "rev-parse", "HEAD^{tree}")
        _foundation(worktree, "check", "--strict")
        if _git(publication_root, "rev-parse", "HEAD") != authority_commit:
            raise RegistrationError("main moved during registration; branch preserved for settlement")
        if _git(publication_root, "branch", "--show-current") != "main":
            raise RegistrationError("canonical worktree switched away from main during registration")
        if _git(publication_root, "status", "--porcelain"):
            raise RegistrationError("main became dirty during registration; branch preserved")
        _run(["git", "merge", "--ff-only", final_commit], cwd=publication_root)
        _foundation(publication_root, "lm-work-object-check", "--work", work_id)
        result = {
            **projection,
            "authority_before": authority_commit,
            "canonical_main_root": str(publication_root),
            "final_commit": final_commit,
            "final_tree": final_tree,
            "manifest_sha256": sha256_bytes(normalized_manifest),
            "object_path": object_path,
            "registration_commit": registration_commit,
            "status": "registered",
        }
        _run(["git", "worktree", "remove", str(worktree)], cwd=publication_root)
        _run(["git", "branch", "-d", registration_branch], cwd=publication_root)
        try:
            parent.rmdir()
        except OSError:
            pass
        return result
    except Exception as exc:
        if session_id and worktree.exists():
            _run(
                [str(worktree / "foundationctl"), "handoff", "--session", session_id,
                 "--status", "blocked", "--summary", f"Registration failed: {exc}"],
                cwd=worktree,
                check=False,
            )
        raise RegistrationError(f"{exc}; preserved registration worktree at {worktree}") from exc
