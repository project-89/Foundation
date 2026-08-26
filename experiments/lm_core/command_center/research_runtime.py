#!/usr/bin/env python3
"""Minimum viable research coordinator layered over ``foundationctl``.

This module intentionally does not replace Living Mind authority.  It filters the
existing deterministic schedule, provides an append-only operational withdrawal
switch, and exposes a small review budget for autonomous coordinators.  Scientific
records and terminal Decisions remain Foundation objects.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
from typing import Any, Iterable

from experiments.lm_core.command_center import (
    research_backlog,
    research_executor,
    research_hypotheses,
    research_registration,
    scientific_result_publisher,
)


REVIEW_LIMIT_PER_KIND = 2
AUTO_CANDIDATE_LIMIT = 3
WORK_ID_RE = re.compile(r"^(?:lmw2-[0-9a-f]{32}|LMWORK-[0-9]{4})$")
REVIEW_KINDS = ("contract", "prereg", "software", "result")
WITHDRAWAL_STATES = ("active", "withdrawn")


class ResearchRuntimeError(RuntimeError):
    """A bounded coordinator operation could not be completed safely."""


@contextlib.contextmanager
def bounded_operation_timeout(seconds: float, label: str) -> Iterable[None]:
    if not isinstance(seconds, (int, float)) or isinstance(seconds, bool) or not 1 <= seconds <= 900:
        raise ResearchRuntimeError(f"{label} timeout must be between 1 and 900 seconds")
    previous_handler = signal.getsignal(signal.SIGALRM)

    def expired(_signum: int, _frame: Any) -> None:
        raise ResearchRuntimeError(f"{label} exceeded its {seconds:g}-second phase ceiling")

    signal.signal(signal.SIGALRM, expired)
    signal.setitimer(signal.ITIMER_REAL, float(seconds))
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous_handler)


def stable_json(value: Any) -> str:
    return json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")


def _run(argv: list[str], *, cwd: Path) -> str:
    completed = subprocess.run(
        argv,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode != 0:
        detail = completed.stderr.strip() or completed.stdout.strip() or "no output"
        raise ResearchRuntimeError(
            f"command failed ({completed.returncode}): {' '.join(argv)}: {detail}"
        )
    return completed.stdout


def git_value(repo_root: Path, *args: str) -> str:
    return _run(["git", *args], cwd=repo_root).strip()


def default_coord_home(repo_root: Path) -> Path:
    override = os.environ.get("FOUNDATION_COORD_HOME")
    if override:
        return Path(override).resolve()
    common = Path(git_value(repo_root, "rev-parse", "--git-common-dir"))
    if not common.is_absolute():
        common = (repo_root / common).resolve()
    return common / "foundation-coordination-v1"


def foundationctl_path(repo_root: Path) -> Path:
    override = os.environ.get("FOUNDATIONCTL")
    return Path(override).resolve() if override else repo_root / "foundationctl"


def foundation_json(repo_root: Path, *args: str) -> dict[str, Any]:
    raw = _run([str(foundationctl_path(repo_root)), *args], cwd=repo_root)
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ResearchRuntimeError(f"foundationctl returned invalid JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise ResearchRuntimeError("foundationctl JSON result must be an object")
    return value


def registered_launch_preflight(
    repo_root: Path,
    *,
    work_id: str,
    work_spec_sha256: str,
    command_id: str,
    actor: str,
    authority_commit: str,
    authority_tree: str,
    min_free_gb: float,
    allow_new_attempt: bool,
    readiness_candidate: bool,
    no_seal_candidate: bool,
) -> dict[str, Any]:
    """Require Foundation's exact launch gate before runtime preparation."""
    argv = [
        "lm-run-preflight",
        "--work", work_id,
        "--work-spec-sha", work_spec_sha256,
        "--command", command_id,
        "--actor", actor,
        "--min-free-gb", str(min_free_gb),
    ]
    if allow_new_attempt:
        argv.append("--allow-new-attempt")
    if readiness_candidate:
        argv.append("--readiness-candidate")
    if no_seal_candidate:
        argv.append("--no-seal-candidate")
    result = foundation_json(repo_root, *argv)
    expected = {
        "actor": actor,
        "allow_new_attempt": allow_new_attempt,
        "authority_commit": authority_commit,
        "authority_tree": authority_tree,
        "command_id": command_id,
        "credit": False,
        "dispatch_authorized": False,
        "no_seal_candidate": no_seal_candidate,
        "readiness_candidate": readiness_candidate,
        "schema_version": 1,
        "work_id": work_id,
        "work_spec_sha256": work_spec_sha256,
    }
    mismatched = {
        key: {"expected": value, "observed": result.get(key)}
        for key, value in expected.items()
        if result.get(key) != value
    }
    digest = result.get("preflight_sha256")
    if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        mismatched["preflight_sha256"] = {
            "expected": "lowercase SHA-256",
            "observed": digest,
        }
    else:
        preimage = dict(result)
        preimage.pop("preflight_sha256", None)
        raw = (
            json.dumps(
                preimage,
                sort_keys=True,
                separators=(",", ":"),
                ensure_ascii=False,
                allow_nan=False,
            )
            + "\n"
        ).encode("utf-8")
        actual = hashlib.sha256(raw).hexdigest()
        if digest != actual:
            mismatched["preflight_sha256"] = {
                "expected": actual,
                "observed": digest,
            }
    if mismatched:
        raise ResearchRuntimeError(
            f"Foundation launch preflight returned a mismatched capability: {mismatched}"
        )
    return result


def validate_work_id(work_id: str) -> str:
    if not WORK_ID_RE.fullmatch(work_id):
        raise ResearchRuntimeError(f"invalid work id: {work_id}")
    return work_id


def _review_files(repo_root: Path, work_id: str) -> Iterable[Path]:
    if work_id.startswith("lmw2-"):
        root = repo_root / "program" / "living_mind" / "work_objects" / work_id / "review"
        if root.is_dir():
            yield from sorted(root.glob("*.json"))


def review_budget(repo_root: Path, work_id: str) -> dict[str, Any]:
    validate_work_id(work_id)
    counts = {kind: 0 for kind in REVIEW_KINDS}
    verdicts = {kind: [] for kind in REVIEW_KINDS}
    malformed: list[str] = []
    for path in _review_files(repo_root, work_id):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            malformed.append(str(path.relative_to(repo_root)))
            continue
        kind = record.get("review_kind")
        if kind not in counts or record.get("work_id") != work_id:
            malformed.append(str(path.relative_to(repo_root)))
            continue
        counts[kind] += 1
        verdicts[kind].append(record.get("verdict"))
    kinds = {
        kind: {
            "used": counts[kind],
            "remaining": max(0, REVIEW_LIMIT_PER_KIND - counts[kind]),
            "allowed": counts[kind] < REVIEW_LIMIT_PER_KIND,
            "verdicts": verdicts[kind],
        }
        for kind in REVIEW_KINDS
    }
    return {
        "work_id": work_id,
        "limit_per_kind": REVIEW_LIMIT_PER_KIND,
        "kinds": kinds,
        "malformed_records": malformed,
    }


def _runtime_root(coord_home: Path) -> Path:
    return coord_home / "research-runtime-v1"


def _event_dir(coord_home: Path, work_id: str) -> Path:
    return _runtime_root(coord_home) / "work_state" / validate_work_id(work_id)


def append_work_state(
    repo_root: Path,
    coord_home: Path,
    *,
    work_id: str,
    state: str,
    reason: str,
    actor: str,
) -> dict[str, Any]:
    validate_work_id(work_id)
    if state not in WITHDRAWAL_STATES:
        raise ResearchRuntimeError(f"invalid operational state: {state}")
    if not reason.strip():
        raise ResearchRuntimeError("reason must not be empty")
    if not actor.strip() or len(actor) > 128:
        raise ResearchRuntimeError("actor must contain 1-128 characters")

    # The work must exist in the authoritative control plane before an overlay is made.
    foundation_json(repo_root, "lm-work-show", "--work", work_id, "--json")
    created_at = utc_now()
    core = {
        "actor": actor,
        "authority_commit": git_value(repo_root, "rev-parse", "HEAD"),
        "authority_tree": git_value(repo_root, "rev-parse", "HEAD^{tree}"),
        "created_at": created_at,
        "reason": reason.strip(),
        "schema_version": 1,
        "state": state,
        "work_id": work_id,
    }
    digest = hashlib.sha256(stable_json(core).encode("utf-8")).hexdigest()
    record = {**core, "event_sha256": digest}
    timestamp = created_at.replace("-", "").replace(":", "").replace(".", "")
    directory = _event_dir(coord_home, work_id)
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = directory / f"{timestamp}-{digest[:16]}.json"
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    except FileExistsError as exc:
        raise ResearchRuntimeError(f"operational event already exists: {path}") from exc
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(stable_json(record))
        handle.flush()
        os.fsync(handle.fileno())
    return {**record, "path": str(path)}


def latest_work_state(coord_home: Path, work_id: str) -> dict[str, Any] | None:
    directory = _event_dir(coord_home, work_id)
    if not directory.is_dir():
        return None
    valid: list[tuple[str, dict[str, Any]]] = []
    for path in sorted(directory.glob("*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            digest = record.pop("event_sha256")
            actual = hashlib.sha256(stable_json(record).encode("utf-8")).hexdigest()
            record["event_sha256"] = digest
            if digest != actual or record.get("work_id") != work_id:
                continue
            if record.get("state") not in WITHDRAWAL_STATES:
                continue
            valid.append((record.get("created_at", ""), {**record, "path": str(path)}))
        except (OSError, json.JSONDecodeError, KeyError, TypeError):
            continue
    return max(valid, key=lambda pair: (pair[0], pair[1]["event_sha256"]))[1] if valid else None


def all_latest_states(coord_home: Path) -> list[dict[str, Any]]:
    root = _runtime_root(coord_home) / "work_state"
    if not root.is_dir():
        return []
    states = []
    for path in sorted(root.iterdir()):
        if path.is_dir() and WORK_ID_RE.fullmatch(path.name):
            state = latest_work_state(coord_home, path.name)
            if state:
                states.append(state)
    return states


def legacy_active_work_ids(
    coord_home: Path, *, observed_at: dt.datetime | None = None
) -> set[str]:
    """Read the legacy occupancy overlay without mutating expired claims.

    Grandfather rows are historical authority, not perpetual resource leases.
    A still-live claim is the narrow compatibility fact that keeps one row
    occupying the laboratory after v2 activation.
    """
    root = coord_home / "work_claims"
    if not root.exists():
        return set()
    if root.is_symlink() or not root.is_dir():
        raise ResearchRuntimeError("legacy work-claim root is not a safe directory")
    now_value = observed_at or dt.datetime.now(dt.timezone.utc)
    active: set[str] = set()
    for path in sorted(root.glob("*.json")):
        if path.is_symlink() or not path.is_file():
            raise ResearchRuntimeError(f"unsafe legacy work-claim record: {path}")
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            expires = dt.datetime.fromisoformat(
                str(record["expires_at"]).replace("Z", "+00:00")
            )
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
            raise ResearchRuntimeError(f"malformed legacy work-claim record: {path}") from exc
        if expires.tzinfo is None:
            raise ResearchRuntimeError(f"legacy work-claim expiry lacks timezone: {path}")
        work_id = record.get("work_id")
        if record.get("status") == "active" and expires > now_value:
            if not isinstance(work_id, str) or not work_id:
                raise ResearchRuntimeError(f"active legacy claim lacks work id: {path}")
            active.add(work_id)
    return active


def _candidate_id(candidate: dict[str, Any]) -> str | None:
    value = candidate.get("work_id", candidate.get("id"))
    return value if isinstance(value, str) else None


def _apply_capacity_limits(
    candidates: list[dict[str, Any]],
    *,
    raw_plan: dict[str, Any],
    repo_root: Path,
    suppressed: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Reapply finite capacity after dormant-grandfather compatibility release."""
    registry_path = repo_root / "program/living_mind/work_registry.json"
    if not registry_path.is_file():
        return candidates
    try:
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ResearchRuntimeError(f"cannot load scheduler capacity registry: {exc}") from exc
    group_limits = registry.get("concurrency_limits", {})
    resource_limits = registry.get("resource_limits", {})
    global_limit = registry.get("max_active_claims")
    if (
        not isinstance(group_limits, dict)
        or not isinstance(resource_limits, dict)
        or not isinstance(global_limit, int)
        or global_limit < 1
    ):
        raise ResearchRuntimeError("scheduler capacity registry is malformed")

    rows = {
        row.get("work_id"): row
        for row in raw_plan.get("work", [])
        if isinstance(row, dict) and isinstance(row.get("work_id"), str)
    }
    active_ids = {
        work_id
        for work_id in raw_plan.get("active_work_ids", [])
        if isinstance(work_id, str)
    }
    missing_active = sorted(active_ids - set(rows))
    if missing_active:
        raise ResearchRuntimeError(
            "active schedule occupancy lacks capacity metadata: "
            + ", ".join(missing_active)
        )
    groups: dict[str, int] = {}
    resources: dict[str, int] = {}
    global_used = 0

    def occupy(row: dict[str, Any]) -> None:
        nonlocal global_used
        group = row.get("concurrency_group")
        resource = row.get("resource_class")
        if isinstance(group, str):
            groups[group] = groups.get(group, 0) + 1
        if isinstance(resource, str):
            resources[resource] = resources.get(resource, 0) + 1
        global_used += 1

    for work_id in sorted(active_ids):
        if work_id in rows:
            occupy(rows[work_id])

    admitted: list[dict[str, Any]] = []
    for candidate in candidates:
        work_id = _candidate_id(candidate)
        row = rows.get(work_id or "")
        if row is None:
            suppressed.append({"work_id": work_id, "reason": "missing_capacity_metadata"})
            continue
        group = row.get("concurrency_group")
        resource = row.get("resource_class")
        if not isinstance(group, str) or not isinstance(resource, str):
            suppressed.append({"work_id": work_id, "reason": "missing_capacity_metadata"})
            continue
        group_limit = group_limits.get(group, 1)
        resource_limit = resource_limits.get(resource)
        if (
            not isinstance(group_limit, int)
            or group_limit < 1
            or not isinstance(resource_limit, int)
            or resource_limit < 1
        ):
            suppressed.append({
                "work_id": work_id,
                "reason": "unknown_capacity_class",
                "concurrency_group": group,
                "resource_class": resource,
            })
            continue
        saturated = None
        if global_used >= global_limit:
            saturated = {"dimension": "global", "limit": global_limit}
        elif groups.get(group, 0) >= group_limit:
            saturated = {"dimension": f"concurrency_group:{group}", "limit": group_limit}
        elif resources.get(resource, 0) >= resource_limit:
            saturated = {"dimension": f"resource_class:{resource}", "limit": resource_limit}
        if saturated:
            suppressed.append({
                "work_id": work_id,
                "reason": "capacity_saturated",
                **saturated,
            })
            continue
        admitted.append(candidate)
        occupy(row)
    return admitted


def bounded_plan(
    raw_plan: dict[str, Any],
    *,
    repo_root: Path,
    coord_home: Path,
    selected_work: str | None,
    automatic: bool,
    auto_limit: int,
    acknowledge_grandfather: bool = False,
    release_dormant_grandfathers: bool = False,
    legacy_active_ids: set[str] | None = None,
    allow_executed: bool = False,
) -> dict[str, Any]:
    if selected_work and automatic:
        raise ResearchRuntimeError("--work and --auto are mutually exclusive")
    if acknowledge_grandfather and not selected_work:
        raise ResearchRuntimeError("--acknowledge-grandfather requires one explicit --work")
    original = raw_plan.get("launch_candidates")
    if not isinstance(original, list):
        raise ResearchRuntimeError("scheduler result has no launch_candidates array")

    available: list[dict[str, Any]] = []
    suppressed: list[dict[str, Any]] = []
    budgets: dict[str, Any] = {}
    for candidate in original:
        if not isinstance(candidate, dict) or not _candidate_id(candidate):
            suppressed.append({"reason": "malformed_candidate", "candidate": candidate})
            continue
        work_id = _candidate_id(candidate)
        assert work_id is not None
        state = latest_work_state(coord_home, work_id)
        budget = review_budget(repo_root, work_id)
        budgets[work_id] = budget
        if state and state["state"] == "withdrawn":
            suppressed.append({"work_id": work_id, "reason": "operationally_withdrawn"})
            continue
        if budget["malformed_records"]:
            suppressed.append({"work_id": work_id, "reason": "malformed_review_record"})
            continue
        executed = research_executor.executed_command_ids(coord_home, work_id)
        if executed and not allow_executed:
            suppressed.append({
                "work_id": work_id,
                "reason": "command_already_executed",
                "command_ids": executed,
            })
            continue
        available.append(candidate)

    compatibility_released: set[str] = set()
    compatibility_held: set[str] = set()
    active_legacy = legacy_active_ids or set()
    if release_dormant_grandfathers:
        frozen_ids = raw_plan.get("grandfathered_legacy_ids", [])
        if not isinstance(frozen_ids, list) or not all(
            isinstance(work_id, str) and work_id for work_id in frozen_ids
        ):
            raise ResearchRuntimeError("scheduler grandfather id set is malformed")
        compatibility_held.update(set(frozen_ids).intersection(active_legacy))
        compatibility_released.update(set(frozen_ids) - active_legacy)
        already_available = {_candidate_id(row) for row in available}
        for row in raw_plan.get("work", []):
            if not isinstance(row, dict) or not isinstance(row.get("work_id"), str):
                continue
            if row["work_id"] in already_available:
                continue
            if row.get("readiness_reasons") != ["intersects_frozen_grandfather"]:
                continue
            conflicts = set(row.get("grandfather_conflict_ids", []))
            live_conflicts = sorted(conflicts.intersection(active_legacy))
            if live_conflicts:
                compatibility_held.update(live_conflicts)
                suppressed.append({
                    "work_id": row["work_id"],
                    "reason": "live_legacy_claim",
                    "legacy_work_ids": live_conflicts,
                })
                continue
            if row.get("active_conflict_ids") or row.get("incomplete_dependency_ids"):
                continue
            state = latest_work_state(coord_home, row["work_id"])
            if state and state.get("state") == "withdrawn":
                suppressed.append({"work_id": row["work_id"], "reason": "operationally_withdrawn"})
                continue
            budget = review_budget(repo_root, row["work_id"])
            budgets[row["work_id"]] = budget
            if budget["malformed_records"]:
                suppressed.append({"work_id": row["work_id"], "reason": "malformed_review_record"})
                continue
            executed = research_executor.executed_command_ids(coord_home, row["work_id"])
            if executed and not allow_executed:
                suppressed.append({
                    "work_id": row["work_id"],
                    "reason": "command_already_executed",
                    "command_ids": executed,
                })
                continue
            compatibility_released.update(conflicts)
            available.append({
                "work_id": row["work_id"],
                "priority": row.get("priority"),
                "next_role": row.get("next_role"),
                "next_action": row.get("next_action"),
                "context_command": [
                    "./foundationctl", "lm-context", "--work", row["work_id"], "--json"
                ],
                "compatibility": "dormant_grandfather_nonoccupying",
            })

    capacity_candidates = (
        [row for row in available if _candidate_id(row) == selected_work]
        if selected_work
        else available
    )
    available = _apply_capacity_limits(
        capacity_candidates,
        raw_plan=raw_plan,
        repo_root=repo_root,
        suppressed=suppressed,
    )

    operator_override: dict[str, Any] | None = None
    if selected_work:
        validate_work_id(selected_work)
        chosen = [row for row in available if _candidate_id(row) == selected_work]
        if not chosen and acknowledge_grandfather:
            work_rows = raw_plan.get("work", [])
            row = next(
                (
                    item for item in work_rows
                    if isinstance(item, dict) and item.get("work_id") == selected_work
                ),
                None,
            )
            state = latest_work_state(coord_home, selected_work)
            reasons = row.get("readiness_reasons", []) if row else []
            safe_narrow_override = bool(
                row
                and reasons == ["intersects_frozen_grandfather"]
                and not row.get("active_conflict_ids")
                and not row.get("incomplete_dependency_ids")
                and (not state or state.get("state") != "withdrawn")
            )
            if safe_narrow_override:
                override_suppressed: list[dict[str, Any]] = []
                chosen = _apply_capacity_limits(
                    [dict(row)],
                    raw_plan=raw_plan,
                    repo_root=repo_root,
                    suppressed=override_suppressed,
                )
                suppressed.extend(override_suppressed)
                if chosen:
                    operator_override = {
                        "acknowledged_reason": "intersects_frozen_grandfather",
                        "scope": "explicit_single_work_only",
                        "work_id": selected_work,
                    }
        if not chosen:
            state = latest_work_state(coord_home, selected_work)
            if state and state.get("state") == "withdrawn":
                reason = "operationally_withdrawn"
            else:
                reason = next(
                    (row["reason"] for row in suppressed if row.get("work_id") == selected_work),
                    "not_ready_in_foundation_schedule",
                )
            raise ResearchRuntimeError(f"work {selected_work} is not dispatchable: {reason}")
        launch = chosen
        mode = "explicit"
    elif automatic:
        if auto_limit < 1 or auto_limit > 16:
            raise ResearchRuntimeError("--max-auto must be between 1 and 16")
        launch = available[:auto_limit]
        mode = "automatic_opt_in"
    else:
        launch = []
        mode = "explicit_required"

    result = dict(raw_plan)
    result.update(
        {
            "available_candidates": available,
            "dispatch_mode": mode,
            "launch_candidates": launch,
            "review_budgets": budgets,
            "suppressed_candidates": suppressed,
            "grandfather_cleanup": {
                "active_legacy_work_ids": sorted(active_legacy),
                "held_grandfather_ids": sorted(compatibility_held),
                "policy": "historical_rows_nonoccupying_unless_live_claim",
                "released_grandfather_ids": sorted(compatibility_released),
            },
        }
    )
    if operator_override:
        result["operator_override"] = operator_override
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="researchctl",
        description="Bounded operational coordinator over Foundation authority",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(os.environ.get("FOUNDATION_REPO_ROOT", Path.cwd())),
        help=argparse.SUPPRESS,
    )
    sub = parser.add_subparsers(dest="command", required=True)

    register = sub.add_parser(
        "register", help="compile and register one concise experiment manifest"
    )
    register.add_argument("manifest", type=Path)
    register.add_argument("--actor")
    register.add_argument(
        "--provider",
        default="openai",
        choices=["openai", "anthropic", "hermes", "human", "other"],
    )
    register.add_argument("--model", default="researchctl-registrar-v1")
    register.add_argument("--dry-run", action="store_true")
    register.add_argument("--json", action="store_true")

    plan = sub.add_parser("plan", help="show an explicit or opt-in automatic schedule")
    group = plan.add_mutually_exclusive_group()
    group.add_argument("--work", help="select exactly one ready work item")
    group.add_argument("--auto", action="store_true", help="opt in to bounded automatic selection")
    plan.add_argument("--max-auto", type=int, default=AUTO_CANDIDATE_LIMIT)
    plan.add_argument(
        "--acknowledge-grandfather",
        action="store_true",
        help=(
            "for one explicit --work only, acknowledge a frozen-grandfather-only block; "
            "never overrides active conflicts or dependencies"
        ),
    )
    plan.add_argument("--json", action="store_true")

    budget = sub.add_parser("review-budget", help="show or test the two-review budget")
    budget.add_argument("--work", required=True)
    budget.add_argument("--kind", choices=REVIEW_KINDS)
    budget.add_argument("--check", action="store_true", help="exit 42 when no review remains")
    budget.add_argument("--json", action="store_true")

    hypotheses = sub.add_parser(
        "hypotheses", help="list or validate the first-class research hypothesis spine"
    )
    hypotheses.add_argument("--id", dest="hypothesis_id")
    hypotheses.add_argument("--domain")
    hypotheses.add_argument("--subdomain")
    hypotheses.add_argument(
        "--state", choices=["open", "supported", "mixed", "refuted", "retired"]
    )
    hypotheses.add_argument("--check", action="store_true")
    hypotheses.add_argument("--json", action="store_true")

    backlog = sub.add_parser(
        "backlog", help="add, list, or validate creditless proposed research work"
    )
    backlog_sub = backlog.add_subparsers(dest="backlog_command", required=True)
    backlog_add = backlog_sub.add_parser(
        "add", help="compile one concise proposal into an inert content-addressed record"
    )
    backlog_add.add_argument("proposal", type=Path)
    backlog_add.add_argument("--actor", required=True)
    backlog_add.add_argument(
        "--provider", default="openai", choices=sorted(research_backlog.PROVIDERS)
    )
    backlog_add.add_argument("--dry-run", action="store_true")
    backlog_add.add_argument("--json", action="store_true")
    backlog_list = backlog_sub.add_parser("list", help="list queued proposals")
    backlog_list.add_argument("--json", action="store_true")
    backlog_check = backlog_sub.add_parser("check", help="validate the complete backlog")
    backlog_check.add_argument("--json", action="store_true")

    for name, state, help_text in (
        ("withdraw", "withdrawn", "operationally suppress work before a Candidate exists"),
        ("resume", "active", "resume operationally withdrawn work"),
    ):
        command = sub.add_parser(name, help=help_text)
        command.set_defaults(target_state=state)
        command.add_argument("--work", required=True)
        command.add_argument("--reason", required=True)
        command.add_argument("--actor", required=True)
        command.add_argument("--json", action="store_true")

    status = sub.add_parser("status", help="show operational state and execution receipts")
    status.add_argument("--work")
    status.add_argument("--json", action="store_true")

    run = sub.add_parser("run", help="execute one exact registered command once")
    run.add_argument("--work", required=True)
    run.add_argument("--command", dest="command_id")
    run.add_argument("--actor")
    run.add_argument("--provider", default="openai", choices=["openai", "anthropic", "hermes", "human", "other"])
    run.add_argument("--model", default="researchctl-executor-v1")
    run.add_argument("--timeout", type=float, default=3600.0)
    run.add_argument("--max-output-mb", type=int, default=16)
    run.add_argument("--min-free-gb", type=float, default=5.0)
    run.add_argument("--acknowledge-grandfather", action="store_true")
    run.add_argument("--allow-new-attempt", action="store_true")
    run.add_argument(
        "--readiness-candidate",
        action="store_true",
        help="invoke a scientific command once under producer custody to seal its fail-closed readiness Candidate",
    )
    run.add_argument(
        "--no-seal-candidate",
        action="store_true",
        help="run operationally without publishing a single-command Candidate",
    )
    run.add_argument("--json", action="store_true")

    for name, help_text in (
        (
            "publish-result",
            "validate and publish one completed scientific corpus as an immutable RunReceipt",
        ),
        (
            "recover-result",
            "roll forward one exact fenced scientific-result publication",
        ),
    ):
        publish = sub.add_parser(name, help=help_text)
        publish.add_argument("--work", required=True)
        publish.add_argument("--run", required=True)
        publish.add_argument("--actor", required=True)
        publish.add_argument(
            "--timeout",
            type=float,
            default=900.0,
            help="hard phase ceiling in seconds (default and maximum: 900)",
        )
        publish.add_argument("--json", action="store_true")

    stop = sub.add_parser("stop", help="stop one running research command")
    stop.add_argument("--work", required=True)
    stop.add_argument("--run")
    stop.add_argument("--actor", required=True)
    stop.add_argument("--reason", required=True)
    stop.add_argument("--json", action="store_true")
    return parser


def _print(value: Any, as_json: bool) -> None:
    if as_json:
        print(stable_json(value), end="")
    elif isinstance(value, dict):
        print(" ".join(f"{key}={value[key]}" for key in sorted(value) if key != "path"))
        if value.get("path"):
            print(f"path={value['path']}")
    else:
        print(value)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repo_root = args.repo_root.resolve()
    coord_home = default_coord_home(repo_root)
    try:
        if args.command == "register":
            value = research_registration.register_manifest(
                repo_root=repo_root,
                manifest_path=args.manifest.resolve(),
                actor=args.actor,
                provider=args.provider,
                model=args.model,
                dry_run=args.dry_run,
            )
            _print(value, args.json)
            return 0
        if args.command == "plan":
            raw = foundation_json(repo_root, "lm-schedule", "--json")
            active_legacy = legacy_active_work_ids(coord_home)
            plan = bounded_plan(
                raw,
                repo_root=repo_root,
                coord_home=coord_home,
                selected_work=args.work,
                automatic=args.auto,
                auto_limit=args.max_auto,
                acknowledge_grandfather=args.acknowledge_grandfather,
                release_dormant_grandfathers=True,
                legacy_active_ids=active_legacy,
            )
            if args.json:
                _print(plan, True)
            else:
                print(f"dispatch_mode={plan['dispatch_mode']}")
                for candidate in plan["launch_candidates"]:
                    print(f"launch {_candidate_id(candidate)}")
                if not plan["launch_candidates"]:
                    print("no work selected; use --work ID or explicitly opt in with --auto")
            return 0
        if args.command == "review-budget":
            value = review_budget(repo_root, args.work)
            if args.kind:
                value = {"work_id": args.work, "kind": args.kind, **value["kinds"][args.kind]}
            _print(value, args.json)
            if args.check:
                if not args.kind:
                    raise ResearchRuntimeError("--check requires --kind")
                return 0 if value["allowed"] else 42
            return 0
        if args.command == "hypotheses":
            value = research_hypotheses.snapshot(
                repo_root,
                hypothesis_id=args.hypothesis_id,
                domain=args.domain,
                subdomain=args.subdomain,
                state=args.state,
            )
            if args.check:
                value = {"count": value["count"], "status": "valid"}
            _print(value, args.json)
            return 0
        if args.command == "backlog":
            if args.backlog_command == "add":
                value = research_backlog.add_proposal(
                    repo_root,
                    args.proposal.resolve(),
                    actor=args.actor,
                    provider=args.provider,
                    dry_run=args.dry_run,
                )
            else:
                value = research_backlog.snapshot(repo_root)
                if args.backlog_command == "check":
                    value = {"count": value["count"], "status": "valid"}
            _print(value, args.json)
            return 0
        if args.command in {"withdraw", "resume"}:
            value = append_work_state(
                repo_root,
                coord_home,
                work_id=args.work,
                state=args.target_state,
                reason=args.reason,
                actor=args.actor,
            )
            _print(value, args.json)
            return 0
        if args.command == "status":
            if args.work:
                validate_work_id(args.work)
                operational: Any = latest_work_state(coord_home, args.work)
            else:
                operational = all_latest_states(coord_home)
            backlog_state = research_backlog.snapshot(repo_root)
            value = {
                "research_backlog": {
                    "count": backlog_state["count"],
                    "authority": backlog_state["authority"],
                    "execution_authorized": backlog_state["execution_authorized"],
                },
                "execution_runs": research_executor.execution_status(coord_home, args.work),
                "operational_state": operational,
            }
            _print(value, args.json)
            return 0
        if args.command == "run":
            validate_work_id(args.work)
            raw_plan = foundation_json(repo_root, "lm-schedule", "--json")
            bounded_plan(
                raw_plan, repo_root=repo_root, coord_home=coord_home,
                selected_work=args.work, automatic=False, auto_limit=1,
                acknowledge_grandfather=args.acknowledge_grandfather,
                release_dormant_grandfathers=True,
                legacy_active_ids=legacy_active_work_ids(coord_home),
                allow_executed=args.allow_new_attempt,
            )
            show = foundation_json(repo_root, "lm-work-show", "--work", args.work, "--json")
            projection = show["projection"]
            spec = research_executor.load_work_spec(
                repo_root, args.work, projection["work_spec_sha256"]
            )
            command = research_executor.choose_command(spec, args.command_id)
            if spec.get("gate") == "scientific" and args.allow_new_attempt:
                raise ResearchRuntimeError(
                    "scientific WorkSpecs are one-shot; --allow-new-attempt is forbidden"
                )
            if args.readiness_candidate and (
                spec.get("gate") != "scientific" or args.no_seal_candidate
            ):
                raise ResearchRuntimeError(
                    "--readiness-candidate requires a scientific Candidate-producing run"
                )
            actor = args.actor
            if actor is None:
                packet = json.loads((repo_root / "program/packets/LM-CORE-RIG.json").read_text())
                actor = packet["roles"][
                    "builder"
                    if args.readiness_candidate
                    else "executor"
                    if spec.get("gate") == "scientific"
                    else "builder"
                ]
            registered_launch_preflight(
                repo_root,
                work_id=args.work,
                work_spec_sha256=spec["object_sha256"],
                command_id=command["command_id"],
                actor=actor,
                authority_commit=show["authority_commit"],
                authority_tree=show["authority_tree"],
                min_free_gb=args.min_free_gb,
                allow_new_attempt=args.allow_new_attempt,
                readiness_candidate=args.readiness_candidate,
                no_seal_candidate=args.no_seal_candidate,
            )
            context = foundation_json(
                repo_root,
                "lm-context",
                "--work",
                args.work,
                "--expect-head",
                show["authority_commit"],
                "--json",
            )
            code, receipt = research_executor.execute_once(
                repo_root=repo_root, coord_home=coord_home, spec=spec, command=command,
                authority_commit=show["authority_commit"], authority_tree=show["authority_tree"],
                actor=actor, provider=args.provider, model=args.model,
                context_sha256=context["context_sha256"],
                timeout_seconds=args.timeout, max_output_bytes=args.max_output_mb * 1024 * 1024,
                min_free_bytes=int(args.min_free_gb * 1024**3),
                allow_new_attempt=args.allow_new_attempt,
                seal_candidate_after_run=not args.no_seal_candidate,
                scientific_readiness=args.readiness_candidate,
            )
            _print(receipt, args.json)
            return code
        if args.command in {"publish-result", "recover-result"}:
            validate_work_id(args.work)
            operation = (
                scientific_result_publisher.recover_result
                if args.command == "recover-result"
                else scientific_result_publisher.publish_result
            )
            with bounded_operation_timeout(args.timeout, args.command):
                value = operation(
                    repo_root=repo_root,
                    coord_home=coord_home,
                    work_id=args.work,
                    run_id=args.run,
                    publisher_actor=args.actor,
                )
            _print(value, args.json)
            return 0
        if args.command == "stop":
            validate_work_id(args.work)
            value = research_executor.stop_execution(
                coord_home, args.work, args.run, args.actor, args.reason
            )
            _print(value, args.json)
            return 0
        raise ResearchRuntimeError(f"unknown command: {args.command}")
    except (
        ResearchRuntimeError,
        research_executor.ExecutionError,
        research_registration.RegistrationError,
        research_hypotheses.HypothesisError,
        research_backlog.BacklogError,
        scientific_result_publisher.PublicationError,
    ) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
