#!/usr/bin/env python3
"""Read-only Foundation contract for a future Hermes dispatcher.

This module has no Hermes dependency and performs no Foundation mutation.  It
projects authoritative v2 work into external cards, prepares a trusted-launcher
bundle for one exact role, and reconciles an untrusted external card snapshot
back toward Foundation truth.  Foundation remains the court; Hermes is a
projection and process runtime.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping

from experiments.lm_core.command_center import (
    research_executor,
    research_intake,
    research_runtime,
)


SCHEMA_VERSION = 1
WORK_ID_RE = re.compile(r"lmw2-[0-9a-f]{32}")
SHA256_RE = re.compile(r"[0-9a-f]{64}")
TERMINAL_STAGES = {"complete", "corrected", "superseded"}
PACKET_ID = "LM-CORE-RIG"

# Work-object roles are deliberately distinct from packet custody roles.
# Hermes receives both and must never invent either.
ROLE_BINDINGS: dict[str, tuple[str, str]] = {
    "author": ("author", "experiment-author"),
    "producer": ("builder", "experiment-builder"),
    "contract_reviewer": ("referee", "contract-referee"),
    "prereg_reviewer": ("referee", "prereg-referee"),
    "software_reviewer": ("built_rig_referee", "software-referee"),
    "executor": ("executor", "executor"),
    "result_reviewer": ("referee", "result-referee"),
    "decision_maker": ("adjudicator", "evidence-adjudicator"),
    "integrator": ("integrator", "integrator"),
    "forensic_integrator": ("integrator", "forensic-integrator"),
}
EXACT_COMMAND_ROLES = {"producer", "executor"}


class AdapterError(ValueError):
    """The external projection or requested launch is not admissible."""


def stable_json(value: Any) -> str:
    try:
        return json.dumps(
            value,
            indent=2,
            sort_keys=True,
            ensure_ascii=False,
            allow_nan=False,
        ) + "\n"
    except (TypeError, ValueError) as exc:
        raise AdapterError(f"value is not finite JSON: {exc}") from exc


def canonical_bytes(value: Any) -> bytes:
    return stable_json(value).encode("utf-8")


def sha256_json(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise AdapterError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path: Path, *, stable: bool = False) -> Any:
    try:
        raw = path.read_bytes()
        value = json.loads(
            raw.decode("utf-8", errors="strict"),
            object_pairs_hook=_unique_object,
            parse_constant=lambda value: (_ for _ in ()).throw(
                AdapterError(f"non-finite JSON value: {value}")
            ),
        )
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise AdapterError(f"cannot read strict JSON {path}: {exc}") from exc
    if stable and canonical_bytes(value) != raw:
        raise AdapterError(f"JSON is not exact Foundation stable_json: {path}")
    return value


def run(
    argv: list[str], cwd: Path, *, timeout: float = 600.0, check: bool = True
) -> subprocess.CompletedProcess[str]:
    try:
        result = subprocess.run(
            argv,
            cwd=cwd,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            check=False,
            env={**os.environ, "PYTHONNOUSERSITE": "1"},
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise AdapterError(f"command unavailable or timed out: {argv[0]}") from exc
    if len(result.stdout.encode("utf-8")) > 64 * 1024 * 1024:
        raise AdapterError("command output exceeds 64 MiB adapter ceiling")
    if check and result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise AdapterError(f"command failed ({result.returncode}): {detail[:4096]}")
    return result


def run_json(argv: list[str], cwd: Path, *, timeout: float = 600.0) -> dict[str, Any]:
    result = run(argv, cwd, timeout=timeout)
    try:
        value = json.loads(result.stdout, object_pairs_hook=_unique_object)
    except (json.JSONDecodeError, AdapterError) as exc:
        raise AdapterError(f"command did not return strict JSON: {argv[0]}") from exc
    if not isinstance(value, dict):
        raise AdapterError(f"command JSON is not an object: {argv[0]}")
    return value


def git(repo_root: Path, *parts: str) -> str:
    return run(["git", *parts], repo_root).stdout.strip()


def authority(repo_root: Path) -> dict[str, Any]:
    branch = git(repo_root, "branch", "--show-current") or "DETACHED"
    dirty = git(repo_root, "status", "--porcelain")
    return {
        "branch": branch,
        "clean": not bool(dirty),
        "commit": git(repo_root, "rev-parse", "HEAD"),
        "tree": git(repo_root, "rev-parse", "HEAD^{tree}"),
    }


def _head_bound_bytes(repo_root: Path, relative: str) -> bytes:
    path = repo_root / relative
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise AdapterError(f"authority path is unavailable: {relative}") from exc
    committed = run(
        ["git", "show", f"HEAD:{relative}"], repo_root
    ).stdout.encode("utf-8")
    if raw != committed:
        raise AdapterError(f"authority path differs from HEAD: {relative}")
    return raw


def packet_record(repo_root: Path) -> dict[str, Any]:
    relative = f"program/packets/{PACKET_ID}.json"
    raw = _head_bound_bytes(repo_root, relative)
    try:
        packet = json.loads(raw, object_pairs_hook=_unique_object)
    except (json.JSONDecodeError, AdapterError) as exc:
        raise AdapterError("packet is not strict JSON") from exc
    if not isinstance(packet, dict) or packet.get("id") != PACKET_ID:
        raise AdapterError("packet identity is malformed")
    roles = packet.get("roles")
    if not isinstance(roles, dict):
        raise AdapterError("packet role map is malformed")
    return packet


def _object_sha256(record: Mapping[str, Any]) -> str:
    preimage = dict(record)
    preimage.pop("object_sha256", None)
    return sha256_json(preimage)


def active_work_specs(repo_root: Path) -> dict[str, dict[str, Any]]:
    root = repo_root / "program/living_mind/work_objects"
    specs: dict[str, dict[str, Any]] = {}
    if not root.is_dir():
        raise AdapterError("Living Mind work-object root is absent")
    for work_dir in sorted(root.glob("lmw2-*")):
        work_id = work_dir.name
        if not WORK_ID_RE.fullmatch(work_id):
            continue
        spec_dir = work_dir / "work_spec"
        if not spec_dir.is_dir():
            continue
        candidates: list[dict[str, Any]] = []
        for path in sorted(spec_dir.glob("*.json")):
            relative = path.relative_to(repo_root).as_posix()
            raw = _head_bound_bytes(repo_root, relative)
            try:
                record = json.loads(raw, object_pairs_hook=_unique_object)
            except (json.JSONDecodeError, AdapterError) as exc:
                raise AdapterError(f"WorkSpec is not strict JSON: {relative}") from exc
            if (
                not isinstance(record, dict)
                or record.get("object_type") != "work_spec"
                or record.get("work_id") != work_id
                or record.get("object_sha256") != path.stem
                or _object_sha256(record) != path.stem
                or not isinstance(record.get("generation"), int)
            ):
                raise AdapterError(f"WorkSpec identity is malformed: {relative}")
            candidates.append(record)
        if candidates:
            generation = max(record["generation"] for record in candidates)
            latest = [record for record in candidates if record["generation"] == generation]
            if len(latest) != 1:
                raise AdapterError(f"ambiguous active WorkSpec generation: {work_id}")
            specs[work_id] = latest[0]
    return specs


def external_state(stage: str, readiness: str, *, dispatchable: bool = False) -> str:
    if readiness == "active":
        return "running"
    if stage == "complete":
        return "done"
    if stage in {"corrected", "superseded"}:
        return "archived"
    if stage in {"blocked", "FORENSIC_REQUIRED"} or readiness.startswith("blocked"):
        return "blocked"
    if dispatchable or readiness == "ready":
        return "ready"
    if readiness == "forensic_required":
        return "blocked"
    if readiness == "queued_capacity":
        return "todo"
    return "todo"


def role_binding(packet: Mapping[str, Any], work_role: str) -> dict[str, str]:
    binding = ROLE_BINDINGS.get(work_role)
    if binding is None:
        raise AdapterError(f"no trusted launcher mapping for work role: {work_role}")
    packet_role, profile_hint = binding
    actor = packet.get("roles", {}).get(packet_role)
    if not isinstance(actor, str) or not actor:
        raise AdapterError(f"packet has no actor for role: {packet_role}")
    return {
        "actor": actor,
        "packet_role": packet_role,
        "profile_hint": profile_hint,
        "work_role": work_role,
    }


def build_intake_cards(intake_record: Mapping[str, Any] | None) -> list[dict[str, Any]]:
    """Project inert research intake beside, but never into, executable Work."""
    if intake_record is None:
        return []
    rows = intake_record.get("proposals")
    if not isinstance(rows, list):
        raise AdapterError("Foundation intake snapshot lacks proposal rows")
    cards: list[dict[str, Any]] = []
    for row in rows:
        if not isinstance(row, Mapping):
            raise AdapterError("Foundation intake contains a malformed row")
        intake_id = row.get("intake_id")
        intake_sha256 = row.get("intake_projection_sha256")
        if not isinstance(intake_id, str) or not intake_id:
            raise AdapterError("Foundation intake identity is malformed")
        if not isinstance(intake_sha256, str) or not SHA256_RE.fullmatch(intake_sha256):
            raise AdapterError(f"Foundation intake digest is malformed: {intake_id}")
        if any(row.get(field) is not False for field in (
            "action_authorized", "execution_authorized", "credit"
        )):
            raise AdapterError(f"Foundation intake exceeds its inert ceiling: {intake_id}")
        status = row.get("status")
        card = {
            "action_authorized": False,
            "adoption": row.get("adoption"),
            "authority": row.get("authority"),
            "authority_domain": "foundation_intake",
            "card_key": f"intake:{intake_id}:{intake_sha256}",
            "content_sha256": row.get("content_sha256"),
            "domain_id": row.get("domain_id"),
            "execution_authorized": False,
            "external_state": "todo" if status == "adopted_for_scoping" else "triage",
            "hypothesis_ids": row.get("hypothesis_ids", []),
            "idempotency_key": f"intake:{intake_id}:{intake_sha256}",
            "intake_id": intake_id,
            "intake_projection_sha256": intake_sha256,
            "legacy_sources": row.get("legacy_sources", []),
            "priority": row.get("priority"),
            "projection_only": True,
            "risks": row.get("risks", []),
            "scientific_credit": False,
            "source": row.get("source"),
            "status": status,
            "subdomain_id": row.get("subdomain_id"),
            "success_criteria": row.get("success_criteria", []),
            "suggested_read_paths": row.get("suggested_read_paths", []),
            "suggested_write_paths": row.get("suggested_write_paths", []),
            "summary": row.get("summary"),
            "title": row.get("title"),
            "work_kind": row.get("work_kind"),
        }
        card["projection_sha256"] = sha256_json(card)
        cards.append(card)
    keys = [card["card_key"] for card in cards]
    if len(keys) != len(set(keys)):
        raise AdapterError("Foundation intake card keys are not unique")
    return sorted(cards, key=lambda card: card["card_key"])


def build_snapshot(
    *,
    plan: Mapping[str, Any],
    specs: Mapping[str, Mapping[str, Any]],
    packet: Mapping[str, Any],
    authority_record: Mapping[str, Any],
    active_legacy_work_ids: set[str] | None = None,
    intake_record: Mapping[str, Any] | None = None,
    operational_states: Mapping[str, Mapping[str, Any]] | None = None,
    executed_command_ids_by_work: Mapping[str, list[str]] | None = None,
) -> dict[str, Any]:
    rows = plan.get("work")
    if not isinstance(rows, list):
        raise AdapterError("Foundation schedule lacks work rows")
    cards: list[dict[str, Any]] = []
    live_legacy = active_legacy_work_ids or set()
    work_states = operational_states or {}
    executed_commands = executed_command_ids_by_work or {}
    for row in rows:
        if not isinstance(row, dict):
            raise AdapterError("Foundation schedule contains a malformed row")
        work_id = row.get("work_id")
        spec = specs.get(work_id)
        if not isinstance(work_id, str) or spec is None:
            raise AdapterError(f"schedule row has no exact active WorkSpec: {work_id}")
        raw_role = row.get("next_role")
        role = (
            raw_role
            if isinstance(raw_role, str) and raw_role not in {"", "none"}
            else None
        )
        binding = role_binding(packet, role) if role is not None else None
        scope = spec.get("scope", {})
        scheduling = spec.get("controls", {}).get("scheduling", {})
        stage = str(row.get("stage"))
        readiness = str(row.get("readiness"))
        readiness_reasons = row.get("readiness_reasons", [])
        legacy_conflicts = set(row.get("grandfather_conflict_ids", []))
        dormant_grandfather_only = bool(
            readiness_reasons == ["intersects_frozen_grandfather"]
            and not row.get("active_conflict_ids")
            and not row.get("incomplete_dependency_ids")
            and not legacy_conflicts.intersection(live_legacy)
        )
        dispatchable = readiness == "ready" or dormant_grandfather_only
        operational = work_states.get(work_id)
        operational_state = (
            operational.get("state") if isinstance(operational, Mapping) else None
        )
        command_ids = sorted(set(executed_commands.get(work_id, [])))
        recovery_required = bool(
            operational_state != "withdrawn"
            and command_ids
            and role in EXACT_COMMAND_ROLES
            and stage not in TERMINAL_STAGES
        )
        runtime_blockers: list[str] = []
        if operational_state == "withdrawn":
            dispatchable = False
            runtime_blockers.append("operationally_withdrawn")
        elif recovery_required:
            dispatchable = False
            runtime_blockers.append("command_already_executed")
        projected_external_state = external_state(
            stage, readiness, dispatchable=dispatchable
        )
        if operational_state == "withdrawn":
            projected_external_state = "archived"
        elif recovery_required:
            projected_external_state = "blocked"
        card = {
            "authority_domain": "foundation",
            "card_key": f"{work_id}:{spec['object_sha256']}",
            "display_id": spec.get("display_id"),
            "external_state": projected_external_state,
            "foundation_state": {
                "blockers": sorted(
                    [
                        *row.get("incomplete_dependency_ids", []),
                        *row.get("active_conflict_ids", []),
                        *runtime_blockers,
                    ]
                ),
                "executed_command_ids": command_ids,
                "next_action": row.get("next_action"),
                "next_role": role,
                "operational_state": operational_state,
                "operator_acknowledgement_required": bool(
                    dormant_grandfather_only and dispatchable
                ),
                "readiness": readiness,
                "readiness_reasons": readiness_reasons,
                "recovery_required": recovery_required,
                "stage": stage,
                "dispatchable": dispatchable,
            },
            "generation": spec.get("generation"),
            "idempotency_key": f"{work_id}:{spec['object_sha256']}:{role or 'terminal'}",
            "priority": scheduling.get("priority", row.get("priority")),
            "profile_hint": binding["profile_hint"] if binding else None,
            "projection_only": True,
            "question": spec.get("question", {}).get("statement"),
            "resource_class": scheduling.get(
                "resource_class", row.get("resource_class")
            ),
            "scientific_credit": False,
            "scope": {
                "read_count": len(scope.get("read_paths", [])),
                "sha256": sha256_json(scope),
                "write_paths": scope.get("write_paths", []),
            },
            "work_id": work_id,
            "work_spec_sha256": spec["object_sha256"],
        }
        card["projection_sha256"] = sha256_json(card)
        cards.append(card)
    result = {
        "authority": dict(authority_record),
        "cards": sorted(cards, key=lambda card: card["card_key"]),
        "execution_authorized": False,
        "intake_cards": build_intake_cards(intake_record),
        "intake_snapshot_sha256": (
            intake_record.get("snapshot_sha256") if intake_record is not None else None
        ),
        "kind": "foundation_hermes_snapshot",
        "plan_sha256": plan.get("plan_sha256"),
        "projection_only": True,
        "schema_version": SCHEMA_VERSION,
        "scientific_credit": False,
    }
    result["snapshot_sha256"] = sha256_json(result)
    return result


def snapshot(repo_root: Path) -> dict[str, Any]:
    authority_record = authority(repo_root)
    if not authority_record["clean"]:
        raise AdapterError("Hermes snapshot requires a clean Foundation checkout")
    plan = run_json(["./foundationctl", "lm-schedule", "--json"], repo_root, timeout=900)
    coord_home = research_runtime.default_coord_home(repo_root)
    operational_states = {
        row["work_id"]: row
        for row in research_runtime.all_latest_states(coord_home)
        if isinstance(row.get("work_id"), str)
    }
    executed_command_ids_by_work: dict[str, list[str]] = {}
    for row in research_executor.execution_status(coord_home):
        work_id = row.get("work_id")
        command_id = row.get("command_id")
        if isinstance(work_id, str) and isinstance(command_id, str) and command_id:
            executed_command_ids_by_work.setdefault(work_id, []).append(command_id)
    return build_snapshot(
        plan=plan,
        specs=active_work_specs(repo_root),
        packet=packet_record(repo_root),
        authority_record=authority_record,
        active_legacy_work_ids=research_runtime.legacy_active_work_ids(coord_home),
        intake_record=research_intake.snapshot(repo_root),
        operational_states=operational_states,
        executed_command_ids_by_work=executed_command_ids_by_work,
    )


def load_snapshot(path: Path, repo_root: Path) -> dict[str, Any]:
    """Load a cached projection only while its exact Foundation authority is live."""
    value = read_json(path, stable=True)
    if not isinstance(value, dict):
        raise AdapterError("cached Hermes snapshot is not an object")
    if value.get("kind") != "foundation_hermes_snapshot":
        raise AdapterError("cached Hermes snapshot has the wrong kind")
    if value.get("schema_version") != SCHEMA_VERSION:
        raise AdapterError("cached Hermes snapshot has an unsupported schema version")
    claimed_sha256 = value.get("snapshot_sha256")
    unsigned = dict(value)
    unsigned.pop("snapshot_sha256", None)
    if not isinstance(claimed_sha256, str) or sha256_json(unsigned) != claimed_sha256:
        raise AdapterError("cached Hermes snapshot self-digest is invalid")
    current = authority(repo_root)
    if not current["clean"]:
        raise AdapterError("cached Hermes snapshot requires a clean Foundation checkout")
    if value.get("authority") != current:
        raise AdapterError("cached Hermes snapshot authority is stale")
    cards = value.get("cards")
    intake_cards = value.get("intake_cards")
    if not isinstance(cards, list) or not isinstance(intake_cards, list):
        raise AdapterError("cached Hermes snapshot cards are malformed")
    keys: set[str] = set()
    for card in [*cards, *intake_cards]:
        if not isinstance(card, dict):
            raise AdapterError("cached Hermes snapshot contains a malformed card")
        key = card.get("card_key")
        projection_sha256 = card.get("projection_sha256")
        unsigned_card = dict(card)
        unsigned_card.pop("projection_sha256", None)
        if not isinstance(key, str) or not key or key in keys:
            raise AdapterError("cached Hermes snapshot card keys are invalid")
        if (
            not isinstance(projection_sha256, str)
            or sha256_json(unsigned_card) != projection_sha256
        ):
            raise AdapterError(f"cached Hermes card self-digest is invalid: {key}")
        keys.add(key)
    return value


def resolve_snapshot(path: Path | None, repo_root: Path) -> dict[str, Any]:
    return load_snapshot(path.resolve(), repo_root) if path is not None else snapshot(repo_root)


def _agent_prompt(card: Mapping[str, Any], binding: Mapping[str, str]) -> str:
    role = binding["work_role"]
    work_id = card["work_id"]
    action = card["foundation_state"]["next_action"]
    return (
        f"You are the bounded {role} for Foundation Work {work_id}. "
        f"The next lawful action is {action}. Treat Foundation as authority; "
        "the Hermes card is projection-only. Begin by checking the exact Work "
        f"with ./foundationctl lm-work-object-check --work {work_id}. Reuse sealed "
        "evidence, do not rerun unchanged tests during Review, stop only for P0 or "
        "scientific-claim invalidity, publish only the one role-appropriate object, "
        "close custody, and stop at the next role boundary. Never grant yourself "
        "authority, scientific credit, or a retry."
    )


def prepare_launch(
    *,
    repo_root: Path,
    snapshot_record: Mapping[str, Any],
    work_id: str,
    provider: str,
    model: str,
    profile: str | None,
    min_free_gb: float,
    execute_preflight: bool,
) -> dict[str, Any]:
    if not WORK_ID_RE.fullmatch(work_id):
        raise AdapterError("invalid Foundation v2 work id")
    cards = [card for card in snapshot_record.get("cards", []) if card.get("work_id") == work_id]
    if len(cards) != 1:
        raise AdapterError("launch preparation requires one exact projected card")
    card = cards[0]
    if card.get("external_state") != "ready":
        raise AdapterError(f"Foundation card is not ready: {card.get('external_state')}")
    work_role = card["foundation_state"].get("next_role")
    if not isinstance(work_role, str):
        raise AdapterError("ready Foundation card has no next role")
    packet = packet_record(repo_root)
    binding = role_binding(packet, work_role)
    specs = active_work_specs(repo_root)
    spec = specs.get(work_id)
    if spec is None or spec.get("object_sha256") != card.get("work_spec_sha256"):
        raise AdapterError("projected WorkSpec moved during launch preparation")
    environment = {
        "FOUNDATION_ACTOR": binding["actor"],
        "FOUNDATION_PACKET_ID": PACKET_ID,
        "FOUNDATION_ROLE": work_role,
        "FOUNDATION_WORK_ID": work_id,
        "FOUNDATION_WORK_SPEC_SHA256": spec["object_sha256"],
    }
    mode = "official_harness_agent"
    invocation: list[str] = []
    preflight: dict[str, Any] = {"required": False, "status": "not_applicable"}
    if work_role in EXACT_COMMAND_ROLES:
        commands = spec.get("exact_commands", [])
        if not isinstance(commands, list) or len(commands) != 1:
            raise AdapterError("automatic execution requires exactly one registered command")
        command_id = commands[0].get("command_id")
        if not isinstance(command_id, str):
            raise AdapterError("registered command identity is malformed")
        no_seal = work_role == "executor"
        preflight_argv = [
            "./foundationctl", "lm-run-preflight", "--work", work_id,
            "--work-spec-sha", spec["object_sha256"],
            "--command", command_id, "--actor", binding["actor"],
            "--min-free-gb", str(min_free_gb),
        ]
        if no_seal:
            preflight_argv.append("--no-seal-candidate")
        preflight = {
            "argv": preflight_argv,
            "required": True,
            "status": "required",
        }
        if execute_preflight:
            preflight["result"] = run_json(preflight_argv, repo_root, timeout=900)
            preflight["status"] = "passed"
        invocation = [
            "./researchctl", "run", "--work", work_id, "--command", command_id,
            "--actor", binding["actor"], "--provider", provider,
            "--model", model, "--min-free-gb", str(min_free_gb), "--json",
        ]
        # An explicit work-only acknowledgement can release only the exact
        # dormant frozen-grandfather predicate; researchctl rechecks it.
        invocation.append("--acknowledge-grandfather")
        if no_seal:
            invocation.append("--no-seal-candidate")
        mode = "registered_exact_command"
    bundle = {
        "authority": snapshot_record["authority"],
        "controls": {
            "caller_supplied_identity_allowed": False,
            "foundation_mutation_authorized_by_bundle": False,
            "one_worker_per_profile_home": True,
            "preflight_must_pass_immediately_before_dispatch": bool(invocation),
            "scientific_credit": False,
        },
        "dispatch": {
            "argv": invocation,
            "cwd": ".",
            "environment": environment,
            "mode": mode,
            "official_provider_harness_required": True,
            "profile": profile or binding["profile_hint"],
            "prompt": _agent_prompt(card, binding),
            "provider": provider,
            "model": model,
        },
        "identity": {**binding, "packet_id": PACKET_ID},
        "kind": "foundation_hermes_launch_bundle",
        "preflight": preflight,
        "projection_sha256": card["projection_sha256"],
        "schema_version": SCHEMA_VERSION,
        "work": {
            "card_key": card["card_key"],
            "display_id": card["display_id"],
            "next_action": card["foundation_state"]["next_action"],
            "work_id": work_id,
            "work_spec_sha256": card["work_spec_sha256"],
        },
    }
    bundle["launch_bundle_sha256"] = sha256_json(bundle)
    return bundle


def reconcile(
    snapshot_record: Mapping[str, Any], external_cards: list[Mapping[str, Any]]
) -> dict[str, Any]:
    expected_cards = [
        *snapshot_record.get("cards", []),
        *snapshot_record.get("intake_cards", []),
    ]
    expected = {card["card_key"]: card for card in expected_cards}
    observed: dict[str, Mapping[str, Any]] = {}
    for card in external_cards:
        if not isinstance(card, Mapping):
            raise AdapterError("external card is not an object")
        key = card.get("card_key")
        if not isinstance(key, str) or key in observed:
            raise AdapterError("external card keys must be unique nonblank strings")
        observed[key] = card
    actions: list[dict[str, Any]] = []
    for key, card in sorted(expected.items()):
        external = observed.get(key)
        if external is None:
            actions.append({"action": "upsert_external_projection", "card": card})
            continue
        if (
            external.get("projection_sha256") != card["projection_sha256"]
            or external.get("external_state") != card["external_state"]
        ):
            actions.append({
                "action": "reset_external_projection",
                "card": card,
                "reason": "Foundation projection dominates external card state",
            })
    for key in sorted(set(observed) - set(expected)):
        actions.append({
            "action": "archive_external_projection",
            "card_key": key,
            "reason": "card has no current Foundation projection",
        })
    result = {
        "actions": actions,
        "foundation_mutation_authorized": False,
        "kind": "foundation_hermes_reconciliation",
        "schema_version": SCHEMA_VERSION,
        "snapshot_sha256": snapshot_record.get("snapshot_sha256"),
    }
    result["reconciliation_sha256"] = sha256_json(result)
    return result


def write_output(value: Mapping[str, Any], output: Path | None) -> None:
    rendered = stable_json(value)
    if output is None:
        print(rendered, end="")
        return
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(f".{output.name}.tmp-{os.getpid()}")
    temporary.write_text(rendered, encoding="utf-8")
    os.replace(temporary, output)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="foundation-hermes-adapter",
        description="read-only Foundation projection and trusted-launch contract",
    )
    parser.add_argument("--repo-root", type=Path, default=Path.cwd(), help=argparse.SUPPRESS)
    sub = parser.add_subparsers(dest="command", required=True)
    snapshot_cmd = sub.add_parser("snapshot", help="project Foundation work into Hermes cards")
    snapshot_cmd.add_argument("--output", type=Path)
    prepare = sub.add_parser("prepare", help="prepare one trusted-launcher bundle")
    prepare.add_argument("--work", required=True)
    prepare.add_argument("--provider", default="openai", choices=["openai", "anthropic", "hermes", "human", "other"])
    prepare.add_argument("--model", default="foundation-hermes-worker-v1")
    prepare.add_argument("--profile")
    prepare.add_argument("--min-free-gb", type=float, default=5.0)
    prepare.add_argument("--preflight", action="store_true")
    prepare.add_argument(
        "--snapshot",
        type=Path,
        help="reuse an exact clean-HEAD-bound snapshot instead of replaying the scheduler",
    )
    prepare.add_argument("--output", type=Path)
    reconcile_cmd = sub.add_parser("reconcile", help="compare external cards to Foundation truth")
    reconcile_cmd.add_argument("--cards", type=Path, required=True)
    reconcile_cmd.add_argument(
        "--snapshot",
        type=Path,
        help="reuse an exact clean-HEAD-bound snapshot instead of replaying the scheduler",
    )
    reconcile_cmd.add_argument("--output", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_root = args.repo_root.resolve()
    try:
        if args.command == "snapshot":
            snap = snapshot(repo_root)
            write_output(snap, args.output)
        elif args.command == "prepare":
            snap = resolve_snapshot(args.snapshot, repo_root)
            bundle = prepare_launch(
                repo_root=repo_root,
                snapshot_record=snap,
                work_id=args.work,
                provider=args.provider,
                model=args.model,
                profile=args.profile,
                min_free_gb=args.min_free_gb,
                execute_preflight=args.preflight,
            )
            write_output(bundle, args.output)
        elif args.command == "reconcile":
            snap = resolve_snapshot(args.snapshot, repo_root)
            value = read_json(args.cards.resolve())
            cards = value.get("cards") if isinstance(value, dict) else value
            if not isinstance(cards, list):
                raise AdapterError("external card input must be an array or {cards: [...]} object")
            write_output(reconcile(snap, cards), args.output)
        else:  # pragma: no cover - argparse makes this unreachable
            raise AdapterError(f"unknown adapter command: {args.command}")
        return 0
    except AdapterError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
