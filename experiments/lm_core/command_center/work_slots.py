"""Deterministic Living Mind work-slot and scheduler projections.

The projection is intentionally creditless.  Architecture and mechanism
records describe the map; only concrete work-registry fields determine whether
work can launch.  In particular, prose, evidence dispositions, rung status and
adapter status never make work ready.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence


class WorkSlotError(ValueError):
    """Raised when a source record cannot support a total projection."""


PRIORITY_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
QUEUE_STATES = {"ready", "submitted", "paused", "blocked", "complete", "retired"}
TERMINAL_STATES = {"complete", "retired"}
V2_TERMINAL_STAGES = {"complete", "blocked", "corrected", "superseded"}
V2_LAUNCHABLE_STAGES = {
    "registered",
    "candidate_submitted",
    "execution_ready",
    "receipt_submitted",
    "decision_pending",
}
EXPECTED_RUNG_SLOTS = 54
EXPECTED_ADAPTER_SLOTS = 18


def canonical_json_bytes(value: Any) -> bytes:
    """Return the canonical JSON representation used by projection digests."""

    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def _digest(value: Any) -> str:
    return hashlib.sha256(canonical_json_bytes(value)).hexdigest()


def _records_by_id(records: Iterable[Mapping[str, Any]], label: str) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for raw in records:
        if not isinstance(raw, Mapping):
            raise WorkSlotError(f"{label} entry is not an object")
        identifier = raw.get("id")
        if not isinstance(identifier, str) or not identifier:
            raise WorkSlotError(f"{label} entry has no nonempty id")
        if identifier in result:
            raise WorkSlotError(f"duplicate {label} id: {identifier}")
        result[identifier] = dict(raw)
    return result


def _mechanisms_by_organ(mechanisms: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for raw in mechanisms.get("mechanisms", []):
        if not isinstance(raw, Mapping):
            raise WorkSlotError("mechanism entry is not an object")
        organ_id = raw.get("organ_id")
        if not isinstance(organ_id, str) or not organ_id:
            raise WorkSlotError("mechanism entry has no nonempty organ_id")
        if organ_id in result:
            raise WorkSlotError(f"duplicate mechanism organ_id: {organ_id}")
        result[organ_id] = dict(raw)
    return result


def _validate_work_registry(registry: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    work = _records_by_id(registry.get("work_items", []), "work")
    known = set(work)
    question_keys: set[str] = set()
    for work_id, item in work.items():
        state = item.get("queue_state")
        if state not in QUEUE_STATES:
            raise WorkSlotError(f"{work_id}: unknown queue_state {state!r}")
        priority = item.get("priority")
        if priority not in PRIORITY_ORDER:
            raise WorkSlotError(f"{work_id}: unknown priority {priority!r}")
        question_key = item.get("question_key")
        if not isinstance(question_key, str) or not question_key:
            raise WorkSlotError(f"{work_id}: missing question_key")
        if state not in TERMINAL_STATES and question_key in question_keys:
            raise WorkSlotError(f"duplicate live question_key: {question_key}")
        if state not in TERMINAL_STATES:
            question_keys.add(question_key)
        for field in ("depends_on", "conflicts_with"):
            values = item.get(field, [])
            if not isinstance(values, list) or any(not isinstance(value, str) for value in values):
                raise WorkSlotError(f"{work_id}: {field} must be a string list")
            unknown = sorted(set(values) - known)
            if unknown:
                raise WorkSlotError(f"{work_id}: unknown {field}: {unknown}")
            if work_id in values:
                raise WorkSlotError(f"{work_id}: cannot name itself in {field}")
        group = item.get("concurrency_group")
        if not isinstance(group, str) or not group:
            raise WorkSlotError(f"{work_id}: missing concurrency_group")
    return work


def _positive_limits(raw: Mapping[str, Any], label: str) -> dict[str, int]:
    result: dict[str, int] = {}
    for key, value in raw.items():
        if not isinstance(key, str) or not key:
            raise WorkSlotError(f"{label} has an invalid key")
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise WorkSlotError(f"{label}.{key} must be a positive integer")
        result[key] = value
    return result


def _conflict_pairs(work: Mapping[str, Mapping[str, Any]]) -> set[frozenset[str]]:
    pairs: set[frozenset[str]] = set()
    for work_id, item in work.items():
        for other in item.get("conflicts_with", []):
            pairs.add(frozenset((work_id, other)))
    return pairs


def _items_conflict(left: str, right: str, pairs: set[frozenset[str]]) -> bool:
    return left != right and frozenset((left, right)) in pairs


def _resource_class(item: Mapping[str, Any]) -> str:
    value = item.get("resource_class", item.get("concurrency_group"))
    if not isinstance(value, str) or not value:
        raise WorkSlotError("resource_class must be a nonempty string when present")
    return value


def _manual_only_work_ids(
    registry: Mapping[str, Any], work: Mapping[str, Mapping[str, Any]]
) -> set[str]:
    """Return ready work that may be claimed explicitly but never auto-suggested."""

    policy = registry.get("scheduler_policy", {})
    if not isinstance(policy, Mapping) or set(policy) - {"manual_only_work_ids"}:
        raise WorkSlotError("scheduler_policy may contain only manual_only_work_ids")
    values = policy.get("manual_only_work_ids", [])
    if (
        not isinstance(values, list)
        or any(not isinstance(value, str) or not value for value in values)
        or values != sorted(set(values))
    ):
        raise WorkSlotError("scheduler_policy.manual_only_work_ids must be sorted and unique")
    unknown = sorted(set(values) - set(work))
    if unknown:
        raise WorkSlotError(f"scheduler_policy names unknown work ids: {unknown}")
    return set(values)


def _provider_class(item: Mapping[str, Any]) -> str:
    # The registered work type is a provider-neutral class.  A future registry
    # may override it explicitly; launch credentials and provider secrets never
    # enter this projection.
    value = item.get("work_type")
    if not isinstance(value, str) or not value:
        raise WorkSlotError("work_type must be a nonempty string")
    return value


def build_scheduler_plan(
    work_registry: Mapping[str, Any],
    *,
    active_work_ids: Sequence[str] = (),
    resource_limits: Mapping[str, int] | None = None,
) -> dict[str, Any]:
    """Build a deterministic, non-dispatching scheduler plan.

    ``submitted`` work is always active.  ``active_work_ids`` lets the trusted
    coordinator project already-launched work whose durable queue transition
    has not yet landed.  Only ``queue_state == \"ready\"`` can yield a launch
    candidate, and only a ``complete`` dependency satisfies a hard work edge.
    """

    work = _validate_work_registry(work_registry)
    manual_only = _manual_only_work_ids(work_registry, work)
    concurrency_limits = _positive_limits(
        work_registry.get("concurrency_limits", {}), "concurrency_limits"
    )
    configured_resource_limits = (
        work_registry.get("resource_limits", {}) if resource_limits is None else resource_limits
    )
    resource_caps = _positive_limits(configured_resource_limits, "resource_limits")
    max_active = work_registry.get("max_active_claims")
    if not isinstance(max_active, int) or isinstance(max_active, bool) or max_active <= 0:
        raise WorkSlotError("max_active_claims must be a positive integer")

    explicit_active = set(active_work_ids)
    unknown_active = sorted(explicit_active - set(work))
    if unknown_active:
        raise WorkSlotError(f"unknown active work ids: {unknown_active}")
    invalid_active = sorted(
        work_id for work_id in explicit_active if work[work_id]["queue_state"] in TERMINAL_STATES
    )
    if invalid_active:
        raise WorkSlotError(f"terminal work cannot be active: {invalid_active}")
    active = {
        work_id for work_id, item in work.items() if item["queue_state"] == "submitted"
    } | explicit_active
    if len(active) > max_active:
        raise WorkSlotError("current active work exceeds max_active_claims")

    group_active: Counter[str] = Counter()
    resource_active: Counter[str] = Counter()
    for work_id in active:
        item = work[work_id]
        group = item["concurrency_group"]
        group_active[group] += 1
        resource_active[_resource_class(item)] += 1
    for group, count in group_active.items():
        if group not in concurrency_limits:
            raise WorkSlotError(f"active work uses unbounded concurrency group: {group}")
        if count > concurrency_limits[group]:
            raise WorkSlotError(f"active work exceeds concurrency limit for {group}")
    for resource_class, count in resource_active.items():
        if resource_class in resource_caps and count > resource_caps[resource_class]:
            raise WorkSlotError(f"active work exceeds resource limit for {resource_class}")

    conflicts = _conflict_pairs(work)
    active_conflict = [
        (left, right)
        for index, left in enumerate(sorted(active))
        for right in sorted(active)[index + 1 :]
        if _items_conflict(left, right, conflicts)
    ]
    if active_conflict:
        raise WorkSlotError(f"active work contains conflicts: {active_conflict}")

    evaluations: dict[str, dict[str, Any]] = {}
    candidates: list[str] = []
    for work_id in sorted(work):
        item = work[work_id]
        dependencies = list(item.get("depends_on", []))
        incomplete = sorted(
            dependency for dependency in dependencies if work[dependency]["queue_state"] != "complete"
        )
        incomplete_states = [
            {
                "work_id": dependency,
                "queue_state": work[dependency]["queue_state"],
            }
            for dependency in incomplete
        ]
        active_conflicts = sorted(
            other for other in active if _items_conflict(work_id, other, conflicts)
        )
        evaluation = {
            "work_id": work_id,
            "queue_state": item["queue_state"],
            "priority": item["priority"],
            "provider_class": _provider_class(item),
            "resource_class": _resource_class(item),
            "concurrency_group": item["concurrency_group"],
            "dependency_state": "satisfied" if not incomplete else "incomplete",
            "incomplete_dependency_ids": incomplete,
            "incomplete_dependencies": incomplete_states,
            "active_conflict_ids": active_conflicts,
            "readiness": item["queue_state"],
            "readiness_reasons": [],
        }
        if work_id in active:
            evaluation["readiness"] = "active"
            evaluation["readiness_reasons"] = ["registered_or_explicitly_active"]
        elif item["queue_state"] == "ready" and incomplete:
            evaluation["readiness"] = "blocked_dependencies"
            evaluation["readiness_reasons"] = ["dependencies_must_be_complete"]
        elif item["queue_state"] == "ready" and active_conflicts:
            evaluation["readiness"] = "blocked_conflict"
            evaluation["readiness_reasons"] = ["conflicts_with_active_work"]
        elif item["queue_state"] == "ready" and work_id in manual_only:
            evaluation["readiness"] = "manual_only"
            evaluation["readiness_reasons"] = ["manual_claim_only"]
        elif item["queue_state"] == "ready":
            candidates.append(work_id)
        elif item["queue_state"] in {"paused", "blocked"}:
            evaluation["readiness_reasons"] = [f"queue_state_{item['queue_state']}"]
        elif item["queue_state"] == "complete":
            evaluation["readiness_reasons"] = ["work_complete_no_slot_or_scientific_credit"]
        elif item["queue_state"] == "retired":
            evaluation["readiness_reasons"] = ["work_retired"]
        evaluations[work_id] = evaluation

    candidates.sort(key=lambda work_id: (PRIORITY_ORDER[work[work_id]["priority"]], work_id))
    selected: list[str] = []
    group_planned: Counter[str] = Counter()
    resource_planned: Counter[str] = Counter()
    for work_id in candidates:
        item = work[work_id]
        evaluation = evaluations[work_id]
        group = item["concurrency_group"]
        resource_class = _resource_class(item)
        units = 1
        planned_conflicts = sorted(
            other for other in selected if _items_conflict(work_id, other, conflicts)
        )
        reason: str | None = None
        if planned_conflicts:
            reason = "conflicts_with_planned_work"
        elif len(active) + len(selected) >= max_active:
            reason = "global_concurrency_limit"
        elif group not in concurrency_limits:
            reason = "unregistered_concurrency_group"
        elif group_active[group] + group_planned[group] >= concurrency_limits[group]:
            reason = "concurrency_group_limit"
        elif (
            resource_class in resource_caps
            and resource_active[resource_class] + resource_planned[resource_class] + units
            > resource_caps[resource_class]
        ):
            reason = "resource_class_limit"
        if reason is not None:
            evaluation["readiness"] = (
                "queued_conflict" if reason == "conflicts_with_planned_work" else "queued_capacity"
            )
            evaluation["readiness_reasons"] = [reason]
            if planned_conflicts:
                evaluation["planned_conflict_ids"] = planned_conflicts
            continue
        selected.append(work_id)
        group_planned[group] += 1
        resource_planned[resource_class] += units
        evaluation["readiness"] = "ready"
        evaluation["readiness_reasons"] = ["all_registered_scheduler_gates_satisfied"]

    registry_sha256 = _digest(work_registry)
    launch_candidates = []
    for work_id in selected:
        item = work[work_id]
        argv = ["./foundationctl", "lm-context", "--work", work_id, "--json"]
        command_binding = {
            "argv": argv,
            "registry_sha256": registry_sha256,
            "work_id": work_id,
        }
        launch_candidates.append(
            {
                "work_id": work_id,
                "provider_class": _provider_class(item),
                "resource_class": _resource_class(item),
                "priority": item["priority"],
                "dependency_state": "satisfied",
                "context_command": argv,
                "context_command_sha256": _digest(command_binding),
            }
        )

    all_groups = sorted(set(concurrency_limits) | set(group_active) | set(group_planned))
    group_occupancy = {
        group: {
            "capacity": concurrency_limits.get(group),
            "active": group_active[group],
            "planned": group_planned[group],
            "remaining": (
                concurrency_limits[group] - group_active[group] - group_planned[group]
                if group in concurrency_limits
                else None
            ),
        }
        for group in all_groups
    }
    all_resources = sorted(
        set(resource_caps)
        | set(resource_active)
        | set(resource_planned)
        | {_resource_class(item) for item in work.values()}
    )
    resource_occupancy = {
        resource_class: {
            "capacity": resource_caps.get(resource_class),
            "active_units": resource_active[resource_class],
            "planned_units": resource_planned[resource_class],
            "remaining_units": (
                resource_caps[resource_class]
                - resource_active[resource_class]
                - resource_planned[resource_class]
                if resource_class in resource_caps
                else None
            ),
        }
        for resource_class in all_resources
    }
    payload = {
        "schema_version": 1,
        "id": "LM-SCHEDULER-PLAN",
        "authority": "projection_only_no_dispatch_no_credit",
        "registry_sha256": registry_sha256,
        "active_work_ids": sorted(active),
        "launch_candidates": launch_candidates,
        "work": [evaluations[work_id] for work_id in sorted(evaluations)],
        "occupancy": {
            "global": {
                "capacity": max_active,
                "active": len(active),
                "planned": len(selected),
                "remaining": max_active - len(active) - len(selected),
            },
            "concurrency_groups": group_occupancy,
            "resource_classes": resource_occupancy,
        },
    }
    payload["plan_sha256"] = _digest(payload)
    return payload


def _stable_digest(value: Any) -> str:
    raw = (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode(
        "utf-8"
    )
    return hashlib.sha256(raw).hexdigest()


def _scope_prefix(value: Any, label: str) -> tuple[str, ...]:
    if not isinstance(value, str) or not value or value.startswith("/"):
        raise WorkSlotError(f"{label} must be a nonempty relative path")
    parts = tuple(value.replace("\\", "/").split("/"))
    if any(part in {"", ".", ".."} for part in parts):
        raise WorkSlotError(f"{label} contains an unsafe path component")
    return parts


def _prefix_intersects(left: tuple[str, ...], right: tuple[str, ...]) -> bool:
    limit = min(len(left), len(right))
    return left[:limit] == right[:limit]


def _v2_scopes(item: Mapping[str, Any]) -> tuple[list[tuple[str, ...]], list[tuple[str, ...]]]:
    scope = item.get("scope")
    if not isinstance(scope, Mapping):
        raise WorkSlotError(f"{item.get('work_id')}: scope is not an object")
    reads = scope.get("read_paths", [])
    writes = scope.get("write_paths", [])
    if not isinstance(reads, list) or not isinstance(writes, list):
        raise WorkSlotError(f"{item.get('work_id')}: scope paths are not arrays")
    return (
        [_scope_prefix(path, f"{item.get('work_id')}.read_paths") for path in reads],
        [_scope_prefix(path, f"{item.get('work_id')}.write_paths") for path in writes],
    )


def _v2_items_conflict(left: Mapping[str, Any], right: Mapping[str, Any]) -> bool:
    left_reads, left_writes = _v2_scopes(left)
    right_reads, right_writes = _v2_scopes(right)
    return any(
        _prefix_intersects(write, other)
        for write in left_writes
        for other in (*right_reads, *right_writes)
    ) or any(
        _prefix_intersects(write, other)
        for write in right_writes
        for other in left_reads
    )


def _v2_scheduling(item: Mapping[str, Any]) -> tuple[str, str, str, list[str]]:
    value = item.get("scheduling")
    if not isinstance(value, Mapping):
        raise WorkSlotError(f"{item.get('work_id')}: scheduling is not an object")
    priority = value.get("priority")
    group = value.get("concurrency_group")
    resource = value.get("resource_class")
    conflicts = value.get("conflicts_with", [])
    if priority not in PRIORITY_ORDER:
        raise WorkSlotError(f"{item.get('work_id')}: invalid priority")
    if not isinstance(group, str) or not group:
        raise WorkSlotError(f"{item.get('work_id')}: invalid concurrency_group")
    if not isinstance(resource, str) or not resource:
        raise WorkSlotError(f"{item.get('work_id')}: invalid resource_class")
    if not isinstance(conflicts, list) or not all(isinstance(value, str) for value in conflicts):
        raise WorkSlotError(f"{item.get('work_id')}: invalid conflicts_with")
    if conflicts != sorted(set(conflicts)):
        raise WorkSlotError(f"{item.get('work_id')}: conflicts_with is not sorted/unique")
    return priority, group, resource, list(conflicts)


def _v2_grandfather_item(record: Mapping[str, Any]) -> dict[str, Any]:
    """Normalize one immutable activation-certificate legacy snapshot."""

    work_id = record.get("work_id")
    if not isinstance(work_id, str) or not work_id:
        raise WorkSlotError("grandfather record lacks work_id")
    reads = record.get("read_scope", [])
    writes = record.get("write_scope", [])
    frozen_limits = record.get("resource_limits", [])
    if not isinstance(frozen_limits, list):
        raise WorkSlotError(f"{work_id}: frozen resource_limits are not an array")
    limit_map: dict[str, int] = {}
    for item in frozen_limits:
        if (
            not isinstance(item, Mapping)
            or set(item) != {"resource", "limit", "unit"}
            or not isinstance(item.get("resource"), str)
            or not isinstance(item.get("limit"), int)
            or isinstance(item.get("limit"), bool)
            or item.get("limit") < 0
            or item.get("unit") != "parallel_claims"
            or item["resource"] in limit_map
        ):
            raise WorkSlotError(f"{work_id}: malformed frozen resource limit")
        limit_map[str(item["resource"])] = int(item["limit"])
    normalized = {
        "work_id": work_id,
        "scope": {"read_paths": reads, "write_paths": writes},
        "scheduling": {
            "priority": record.get("priority", "P0"),
            "concurrency_group": record.get("concurrency_group"),
            "resource_class": record.get("resource_class"),
            "conflicts_with": record.get("conflicts_with", []),
        },
        "frozen_limits": limit_map,
    }
    _v2_scopes(normalized)
    _v2_scheduling(normalized)
    return normalized


def build_v2_scheduler_plan(
    work_items: Sequence[Mapping[str, Any]],
    *,
    active_work_ids: Sequence[str] = (),
    grandfathered_legacy_rows: Sequence[Mapping[str, Any]] = (),
    active_grandfather_ids: Sequence[str] = (),
    concurrency_limits: Mapping[str, int] | None = None,
    resource_limits: Mapping[str, int] | None = None,
    max_active: int = 64,
) -> dict[str, Any]:
    """Pure scheduler projection for immutable v2 work closures.

    Each ``work_items`` row combines an authoritative stage projection with the
    immutable WorkSpec scope/dependency/scheduling fields.  Expirable activity
    is reduced to ``active_work_ids`` before this function is called.  Frozen
    grandfather rows remain visible, but only the separately verified
    ``active_grandfather_ids`` overlay consumes capacity or blocks an
    intersecting v2 closure.
    """

    if not isinstance(max_active, int) or isinstance(max_active, bool) or max_active <= 0:
        raise WorkSlotError("max_active must be a positive integer")
    groups = _positive_limits(concurrency_limits or {}, "v2 concurrency_limits")
    resources = _positive_limits(resource_limits or {}, "v2 resource_limits")
    work: dict[str, dict[str, Any]] = {}
    for raw in work_items:
        if not isinstance(raw, Mapping):
            raise WorkSlotError("v2 work item is not an object")
        item = dict(raw)
        work_id = item.get("work_id")
        if not isinstance(work_id, str) or not work_id:
            raise WorkSlotError("v2 work item lacks work_id")
        if work_id in work:
            raise WorkSlotError(f"duplicate v2 work id: {work_id}")
        if item.get("stage") not in V2_LAUNCHABLE_STAGES | V2_TERMINAL_STAGES | {"FORENSIC_REQUIRED"}:
            raise WorkSlotError(f"{work_id}: invalid authoritative stage")
        dependencies = item.get("dependencies", [])
        if not isinstance(dependencies, list) or not all(
            isinstance(dependency, str) for dependency in dependencies
        ):
            raise WorkSlotError(f"{work_id}: dependencies are not string ids")
        if dependencies != sorted(set(dependencies)):
            raise WorkSlotError(f"{work_id}: dependencies are not sorted/unique")
        _v2_scopes(item)
        _v2_scheduling(item)
        work[work_id] = item
    unknown_dependencies = sorted({
        dependency
        for item in work.values()
        for dependency in item.get("dependencies", [])
        if dependency not in work
    })
    if unknown_dependencies:
        raise WorkSlotError(f"unknown v2 dependencies: {unknown_dependencies}")
    explicit_active = set(active_work_ids)
    unknown_active = sorted(explicit_active - set(work))
    if unknown_active:
        raise WorkSlotError(f"unknown active v2 work ids: {unknown_active}")
    terminal_active = sorted(
        work_id for work_id in explicit_active if work[work_id]["stage"] in V2_TERMINAL_STAGES
    )
    if terminal_active:
        raise WorkSlotError(f"terminal v2 work cannot be active: {terminal_active}")

    active = sorted(explicit_active)
    if len(active) > max_active:
        raise WorkSlotError("active v2 work exceeds max_active")
    group_active: Counter[str] = Counter()
    resource_active: Counter[str] = Counter()
    for work_id in active:
        _, group, resource, _ = _v2_scheduling(work[work_id])
        group_active[group] += 1
        resource_active[resource] += 1
    for group, count in group_active.items():
        if group in groups and count > groups[group]:
            raise WorkSlotError(f"active v2 work exceeds group limit {group}")
    for resource, count in resource_active.items():
        if resource in resources and count > resources[resource]:
            raise WorkSlotError(f"active v2 work exceeds resource limit {resource}")
    for index, left in enumerate(active):
        for right in active[index + 1 :]:
            left_conflicts = set(_v2_scheduling(work[left])[3])
            right_conflicts = set(_v2_scheduling(work[right])[3])
            if right in left_conflicts or left in right_conflicts or _v2_items_conflict(work[left], work[right]):
                raise WorkSlotError(f"active v2 work conflicts: {left}, {right}")

    grandfathered = [_v2_grandfather_item(record) for record in grandfathered_legacy_rows]
    grandfather_by_id = {row["work_id"]: row for row in grandfathered}
    if len(grandfather_by_id) != len(grandfathered):
        raise WorkSlotError("duplicate grandfathered legacy work id")
    raw_active_grandfathers = list(active_grandfather_ids)
    if (
        any(not isinstance(work_id, str) or not work_id for work_id in raw_active_grandfathers)
        or raw_active_grandfathers != sorted(set(raw_active_grandfathers))
    ):
        raise WorkSlotError("active grandfather ids must be sorted and unique")
    unknown_active_grandfathers = sorted(
        set(raw_active_grandfathers) - set(grandfather_by_id)
    )
    if unknown_active_grandfathers:
        raise WorkSlotError(
            f"unknown active grandfather ids: {unknown_active_grandfathers}"
        )
    active_grandfathered = [
        grandfather_by_id[work_id] for work_id in raw_active_grandfathers
    ]
    if len(active) + len(active_grandfathered) > max_active:
        raise WorkSlotError("active v2 plus legacy work exceeds max_active")
    grandfather_group_occupancy: Counter[str] = Counter()
    grandfather_resource_occupancy: Counter[str] = Counter()
    grandfather_group_caps: dict[str, set[int]] = defaultdict(set)
    grandfather_resource_caps: dict[str, set[int]] = defaultdict(set)
    for row in grandfathered:
        _, group, resource, _ = _v2_scheduling(row)
        frozen_limits = row["frozen_limits"]
        group_key = f"concurrency_group:{group}"
        resource_key = f"resource_class:{resource}"
        if group_key in frozen_limits:
            grandfather_group_caps[group].add(frozen_limits[group_key])
        if resource_key in frozen_limits:
            grandfather_resource_caps[resource].add(frozen_limits[resource_key])
    for row in active_grandfathered:
        _, group, resource, _ = _v2_scheduling(row)
        grandfather_group_occupancy[group] += 1
        grandfather_resource_occupancy[resource] += 1
    if any(len(values) > 1 for values in grandfather_group_caps.values()):
        raise WorkSlotError("inconsistent frozen concurrency-group limits")
    if any(len(values) > 1 for values in grandfather_resource_caps.values()):
        raise WorkSlotError("inconsistent frozen resource-class limits")
    frozen_group_caps = {
        key: next(iter(values)) for key, values in grandfather_group_caps.items()
    }
    frozen_resource_caps = {
        key: next(iter(values)) for key, values in grandfather_resource_caps.items()
    }
    for group, count in group_active.items():
        if (
            group in frozen_group_caps
            and grandfather_group_occupancy[group] + count > frozen_group_caps[group]
        ):
            raise WorkSlotError(
                f"active v2 work plus grandfather occupancy exceeds group limit {group}"
            )
    for resource, count in resource_active.items():
        if (
            resource in frozen_resource_caps
            and grandfather_resource_occupancy[resource] + count
            > frozen_resource_caps[resource]
        ):
            raise WorkSlotError(
                "active v2 work plus grandfather occupancy exceeds resource limit "
                f"{resource}"
            )
    evaluations: dict[str, dict[str, Any]] = {}
    candidates: list[str] = []
    for work_id, item in sorted(work.items()):
        priority, group, resource, explicit_conflicts = _v2_scheduling(item)
        dependencies = item.get("dependencies", [])
        incomplete = sorted(
            dependency for dependency in dependencies if work[dependency]["stage"] != "complete"
        )
        active_conflicts = sorted(
            other
            for other in active
            if other != work_id
            and (
                other in explicit_conflicts
                or work_id in _v2_scheduling(work[other])[3]
                or _v2_items_conflict(item, work[other])
            )
        )
        legacy_conflicts = sorted(
            row["work_id"]
            for row in active_grandfathered
            if (
                _v2_items_conflict(item, row)
                or row["work_id"] in explicit_conflicts
                or work_id in _v2_scheduling(row)[3]
                or (
                    _v2_scheduling(row)[1] == group
                    and bool(grandfather_group_caps.get(group))
                    and grandfather_group_occupancy[group]
                    >= next(iter(grandfather_group_caps[group]))
                )
                or (
                    _v2_scheduling(row)[2] == resource
                    and bool(grandfather_resource_caps.get(resource))
                    and grandfather_resource_occupancy[resource]
                    >= next(iter(grandfather_resource_caps[resource]))
                )
            )
        )
        stage = item["stage"]
        reasons: list[str] = []
        readiness = "ready"
        if work_id in explicit_active:
            readiness, reasons = "active", ["expirable_activity_overlay"]
        elif stage == "FORENSIC_REQUIRED":
            readiness, reasons = "forensic_required", ["affected_closure_ambiguous"]
        elif stage in V2_TERMINAL_STAGES:
            readiness, reasons = "terminal", [f"stage_{stage}"]
        elif incomplete:
            readiness, reasons = "blocked_dependencies", ["dependencies_must_be_complete"]
        elif active_conflicts:
            readiness, reasons = "blocked_conflict", ["conflicts_with_active_v2_work"]
        elif legacy_conflicts:
            readiness, reasons = "forensic_required", ["intersects_frozen_grandfather"]
        elif stage in V2_LAUNCHABLE_STAGES:
            candidates.append(work_id)
        evaluation = {
            "work_id": work_id,
            "stage": stage,
            "priority": priority,
            "concurrency_group": group,
            "resource_class": resource,
            "next_role": item.get("next_role"),
            "next_action": item.get("next_action"),
            "incomplete_dependency_ids": incomplete,
            "active_conflict_ids": active_conflicts,
            "grandfather_conflict_ids": legacy_conflicts,
            "readiness": readiness,
            "readiness_reasons": reasons,
        }
        evaluations[work_id] = evaluation

    candidates.sort(key=lambda identifier: (PRIORITY_ORDER[_v2_scheduling(work[identifier])[0]], identifier))
    selected: list[str] = []
    group_planned: Counter[str] = Counter()
    resource_planned: Counter[str] = Counter()
    for work_id in candidates:
        item = work[work_id]
        _, group, resource, explicit_conflicts = _v2_scheduling(item)
        planned_conflicts = sorted(
            other
            for other in selected
            if (
                other in explicit_conflicts
                or work_id in _v2_scheduling(work[other])[3]
                or _v2_items_conflict(item, work[other])
            )
        )
        reason: str | None = None
        if planned_conflicts:
            reason = "conflicts_with_planned_v2_work"
        elif len(active) + len(active_grandfathered) + len(selected) >= max_active:
            reason = "global_concurrency_limit"
        elif (
            (group in groups or group in frozen_group_caps)
            and grandfather_group_occupancy[group]
            + group_active[group]
            + group_planned[group]
            >= min(
                cap
                for cap in (groups.get(group), frozen_group_caps.get(group))
                if cap is not None
            )
        ):
            reason = "concurrency_group_limit"
        elif (
            (resource in resources or resource in frozen_resource_caps)
            and grandfather_resource_occupancy[resource]
            + resource_active[resource]
            + resource_planned[resource]
            >= min(
                cap
                for cap in (resources.get(resource), frozen_resource_caps.get(resource))
                if cap is not None
            )
        ):
            reason = "resource_class_limit"
        if reason:
            evaluations[work_id]["readiness"] = "queued_capacity"
            evaluations[work_id]["readiness_reasons"] = [reason]
            if planned_conflicts:
                evaluations[work_id]["planned_conflict_ids"] = planned_conflicts
            continue
        selected.append(work_id)
        group_planned[group] += 1
        resource_planned[resource] += 1

    launch_candidates = [
        {
            "work_id": work_id,
            "priority": _v2_scheduling(work[work_id])[0],
            "next_role": work[work_id].get("next_role"),
            "next_action": work[work_id].get("next_action"),
            "context_command": ["./foundationctl", "lm-context", "--work", work_id, "--json"],
        }
        for work_id in selected
    ]
    payload = {
        "schema_version": 2,
        "id": "LM-V2-SCHEDULER-PLAN",
        "authority": "pure_projection_no_dispatch_no_credit",
        "active_work_ids": active,
        "active_grandfathered_legacy_ids": raw_active_grandfathers,
        "grandfathered_legacy_ids": sorted(row["work_id"] for row in grandfathered),
        "inactive_grandfathered_legacy_ids": sorted(
            set(grandfather_by_id) - set(raw_active_grandfathers)
        ),
        "launch_candidates": launch_candidates,
        "work": [evaluations[work_id] for work_id in sorted(evaluations)],
        "occupancy": {
            "global": {
                "capacity": max_active,
                "active": len(active) + len(active_grandfathered),
                "active_legacy": len(active_grandfathered),
                "active_v2": len(active),
                "planned": len(selected),
                "remaining": (
                    max_active - len(active) - len(active_grandfathered) - len(selected)
                ),
            },
            "legacy": {
                "active": len(active_grandfathered),
                "concurrency_groups": dict(sorted(grandfather_group_occupancy.items())),
                "resource_classes": dict(sorted(grandfather_resource_occupancy.items())),
            },
        },
    }
    payload["plan_sha256"] = _stable_digest(payload)
    return payload


def _slot_readiness(
    linked_work_ids: Sequence[str], evaluations: Mapping[str, Mapping[str, Any]]
) -> tuple[str, list[str]]:
    if not linked_work_ids:
        return "needs_scoping", ["no_concrete_work_item_targets_this_slot"]
    live_ids = [
        work_id
        for work_id in linked_work_ids
        if evaluations[work_id]["queue_state"] != "retired"
    ]
    if not live_ids:
        return "needs_scoping", ["only_retired_work_items_target_this_slot"]
    states = {evaluations[work_id]["readiness"] for work_id in live_ids}
    if "ready" in states:
        return "ready", ["at_least_one_concrete_work_item_is_scheduler_ready"]
    if "active" in states:
        return "active", ["at_least_one_concrete_work_item_is_active"]
    if states & {"queued_capacity", "queued_conflict"}:
        return "queued", ["registered_work_is_ready_but_not_in_current_launch_set"]
    if states & {"blocked", "blocked_dependencies", "blocked_conflict"}:
        return "blocked", ["registered_work_is_blocked_by_machine_state"]
    if "paused" in states:
        return "paused", ["registered_work_is_paused"]
    if states == {"complete"}:
        return "work_complete_no_slot_credit", [
            "concrete_work_is_complete_but_slots_cannot_close_rungs_or_integration"
        ]
    return "scoped_not_ready", ["concrete_work_exists_but_no_registered_item_is_ready"]


def build_work_slots(
    architecture: Mapping[str, Any],
    mechanisms: Mapping[str, Any],
    evidence: Mapping[str, Any],
    work_registry: Mapping[str, Any],
    *,
    active_work_ids: Sequence[str] = (),
    resource_limits: Mapping[str, int] | None = None,
) -> dict[str, Any]:
    """Derive the complete non-claimable rung and adapter inventory."""

    organs = _records_by_id(architecture.get("organs", []), "organ")
    mechanism_by_organ = _mechanisms_by_organ(mechanisms)
    if set(organs) != set(mechanism_by_organ):
        raise WorkSlotError(
            "architecture/mechanism organ mismatch: "
            f"architecture_only={sorted(set(organs) - set(mechanism_by_organ))}, "
            f"mechanism_only={sorted(set(mechanism_by_organ) - set(organs))}"
        )

    rung_by_id: dict[str, dict[str, Any]] = {}
    rung_organ: dict[str, str] = {}
    for organ_id, organ in organs.items():
        ladder = organ.get("experiment_ladder", [])
        local_rungs = _records_by_id(ladder, f"{organ_id} rung")
        for rung_id, rung in local_rungs.items():
            if rung_id in rung_by_id:
                raise WorkSlotError(f"duplicate architecture rung id: {rung_id}")
            rung_by_id[rung_id] = rung
            rung_organ[rung_id] = organ_id
        registered_rungs = mechanism_by_organ[organ_id].get("rung_ids", [])
        if set(registered_rungs) != set(local_rungs) or len(registered_rungs) != len(
            set(registered_rungs)
        ):
            raise WorkSlotError(f"{organ_id}: mechanism rung_ids do not match architecture")
        architecture_dependencies = organ.get("depends_on", [])
        mechanism_dependencies = mechanism_by_organ[organ_id].get("depends_on", [])
        if set(architecture_dependencies) != set(mechanism_dependencies):
            raise WorkSlotError(f"{organ_id}: mechanism dependencies do not match architecture")
        unknown_dependencies = sorted(set(architecture_dependencies) - set(organs))
        if unknown_dependencies:
            raise WorkSlotError(f"{organ_id}: unknown architecture dependencies {unknown_dependencies}")

    work = _validate_work_registry(work_registry)
    valid_slot_ids = {
        *(f"LMRUNG-{rung_id}" for rung_id in rung_by_id),
        *(f"LMADAPTER-{organ_id}" for organ_id in organs),
    }
    work_by_rung: dict[str, list[str]] = defaultdict(list)
    work_by_organ: dict[str, list[str]] = defaultdict(list)
    for work_id, item in work.items():
        focus = item.get("focus", {})
        rung_ids = focus.get("rung_ids", [])
        organ_ids = focus.get("organ_ids", [])
        unknown_rungs = sorted(set(rung_ids) - set(rung_by_id))
        unknown_organs = sorted(set(organ_ids) - set(organs))
        if unknown_rungs or unknown_organs:
            raise WorkSlotError(
                f"{work_id}: unknown slot targets rungs={unknown_rungs}, organs={unknown_organs}"
            )
        if "target_slots" in item:
            target_slots = item.get("target_slots")
            if not isinstance(target_slots, list) or any(
                not isinstance(slot_id, str) for slot_id in target_slots
            ):
                raise WorkSlotError(f"{work_id}: target_slots must be a string list")
            if len(target_slots) != len(set(target_slots)):
                raise WorkSlotError(f"{work_id}: target_slots must be unique")
            unknown_slots = sorted(set(target_slots) - valid_slot_ids)
            if unknown_slots:
                raise WorkSlotError(f"{work_id}: unknown target_slots {unknown_slots}")
            primary = item.get("primary_target_slot")
            if primary is not None and primary not in target_slots:
                raise WorkSlotError(f"{work_id}: primary_target_slot is not in target_slots")
        elif item.get("work_type") in {"experiment", "formalization"} and item.get(
            "queue_state"
        ) not in TERMINAL_STATES:
            raise WorkSlotError(f"{work_id}: live research has no explicit target_slots")
        else:
            # The two pre-Phase-3 completed records predate target_slots.  Their
            # focus is retained as historical linkage only; no live work may
            # acquire readiness through this fallback.
            target_slots = [
                *(f"LMRUNG-{rung_id}" for rung_id in rung_ids),
                *(f"LMADAPTER-{organ_id}" for organ_id in organ_ids),
            ]
        for slot_id in set(target_slots):
            if slot_id.startswith("LMRUNG-"):
                work_by_rung[slot_id.removeprefix("LMRUNG-")].append(work_id)
            elif slot_id.startswith("LMADAPTER-"):
                work_by_organ[slot_id.removeprefix("LMADAPTER-")].append(work_id)

    evidence_by_rung: dict[str, list[str]] = defaultdict(list)
    evidence_by_organ: dict[str, list[str]] = defaultdict(list)
    evidence_records = _records_by_id(evidence.get("records", []), "evidence")
    for evidence_id, record in evidence_records.items():
        mapping = record.get("mapping", {})
        mapped_rungs = mapping.get("rung_ids", [])
        mapped_organs = mapping.get("organ_ids", [])
        unknown_rungs = sorted(set(mapped_rungs) - set(rung_by_id))
        unknown_organs = sorted(set(mapped_organs) - set(organs))
        if unknown_rungs or unknown_organs:
            raise WorkSlotError(
                f"{evidence_id}: unknown evidence mappings rungs={unknown_rungs}, "
                f"organs={unknown_organs}"
            )
        for rung_id in set(mapped_rungs):
            evidence_by_rung[rung_id].append(evidence_id)
        for organ_id in set(mapped_organs):
            evidence_by_organ[organ_id].append(evidence_id)

    scheduler = build_scheduler_plan(
        work_registry,
        active_work_ids=active_work_ids,
        resource_limits=resource_limits,
    )
    evaluations = {entry["work_id"]: entry for entry in scheduler["work"]}
    slots: list[dict[str, Any]] = []
    for rung_id in sorted(rung_by_id):
        organ_id = rung_organ[rung_id]
        rung = rung_by_id[rung_id]
        mechanism = mechanism_by_organ[organ_id]
        linked_work = sorted(work_by_rung[rung_id])
        readiness, reasons = _slot_readiness(linked_work, evaluations)
        slots.append(
            {
                "id": f"LMRUNG-{rung_id}",
                "slot_kind": "rung",
                "claimable": False,
                "target_id": rung_id,
                "organ_id": organ_id,
                "architecture_status": rung.get("status"),
                "architecture_evidence_class": rung.get("evidence_class"),
                "mechanism_context": {
                    "implementation_status": mechanism.get("implementation_status"),
                    "development_status": mechanism.get("development_status"),
                    "independent_validation": mechanism.get("independent_validation"),
                    "integration_status": mechanism.get("integration_status"),
                    "counts_toward_gate": mechanism.get("counts_toward_gate"),
                },
                "dependency_context": {
                    "adapter_slot_ids": [
                        f"LMADAPTER-{dependency}"
                        for dependency in sorted(organs[organ_id].get("depends_on", []))
                    ],
                    "semantics": "context_only_not_scheduler_dependency",
                },
                "linked_work_ids": linked_work,
                "linked_evidence_ids": sorted(evidence_by_rung[rung_id]),
                "readiness": readiness,
                "needs_scoping_reasons": reasons if readiness == "needs_scoping" else [],
                "readiness_reasons": reasons,
            }
        )
    for organ_id in sorted(organs):
        mechanism = mechanism_by_organ[organ_id]
        linked_work = sorted(work_by_organ[organ_id])
        readiness, reasons = _slot_readiness(linked_work, evaluations)
        slots.append(
            {
                "id": f"LMADAPTER-{organ_id}",
                "slot_kind": "adapter",
                "claimable": False,
                "target_id": organ_id,
                "organ_id": organ_id,
                "feature_flag": mechanism.get("feature_flag"),
                "mechanism_context": {
                    "implementation_status": mechanism.get("implementation_status"),
                    "development_status": mechanism.get("development_status"),
                    "independent_validation": mechanism.get("independent_validation"),
                    "integration_status": mechanism.get("integration_status"),
                    "counts_toward_gate": mechanism.get("counts_toward_gate"),
                },
                "dependency_context": {
                    "organ_ids": sorted(organs[organ_id].get("depends_on", [])),
                    "adapter_slot_ids": [
                        f"LMADAPTER-{dependency}"
                        for dependency in sorted(organs[organ_id].get("depends_on", []))
                    ],
                    "semantics": "context_only_not_scheduler_dependency",
                },
                "linked_work_ids": linked_work,
                "linked_evidence_ids": sorted(evidence_by_organ[organ_id]),
                "readiness": readiness,
                "needs_scoping_reasons": reasons if readiness == "needs_scoping" else [],
                "readiness_reasons": reasons,
            }
        )

    rung_count = sum(slot["slot_kind"] == "rung" for slot in slots)
    adapter_count = sum(slot["slot_kind"] == "adapter" for slot in slots)
    if rung_count != EXPECTED_RUNG_SLOTS or adapter_count != EXPECTED_ADAPTER_SLOTS:
        raise WorkSlotError(
            "Phase-3 slot cardinality drift: "
            f"expected {EXPECTED_RUNG_SLOTS}/{EXPECTED_ADAPTER_SLOTS}, "
            f"observed {rung_count}/{adapter_count}"
        )
    payload = {
        "schema_version": 1,
        "id": "LM-WORK-SLOTS",
        "authority": "derived_non_claimable_projection_no_credit",
        "source_ids": {
            "architecture": architecture.get("id"),
            "mechanisms": mechanisms.get("kind"),
            "evidence": evidence.get("id"),
            "work_registry": work_registry.get("id"),
        },
        "counts": {
            "rung_slots": rung_count,
            "adapter_slots": adapter_count,
            "total_slots": len(slots),
            "needs_scoping": sum(slot["readiness"] == "needs_scoping" for slot in slots),
        },
        "scheduler_plan_sha256": scheduler["plan_sha256"],
        "slots": slots,
    }
    payload["projection_sha256"] = _digest(payload)
    return payload


def load_work_slots(
    foundation_root: str | Path,
    *,
    active_work_ids: Sequence[str] = (),
    resource_limits: Mapping[str, int] | None = None,
) -> dict[str, Any]:
    """Load canonical Foundation inputs and derive their slot projection."""

    root = Path(foundation_root)

    def load(relative: str) -> dict[str, Any]:
        with (root / relative).open("r", encoding="utf-8") as handle:
            value = json.load(handle)
        if not isinstance(value, dict):
            raise WorkSlotError(f"{relative} is not a JSON object")
        return value

    return build_work_slots(
        load("program/architecture/living_mind.json"),
        load("experiments/lm_core/mechanisms.json"),
        load("program/living_mind/evidence.json"),
        load("program/living_mind/work_registry.json"),
        active_work_ids=active_work_ids,
        resource_limits=resource_limits,
    )


__all__ = [
    "WorkSlotError",
    "build_scheduler_plan",
    "build_v2_scheduler_plan",
    "build_work_slots",
    "canonical_json_bytes",
    "load_work_slots",
]
