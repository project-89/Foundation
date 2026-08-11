"""Pure contract and lifecycle checks for an external Living Mind worker.

This module deliberately has no filesystem, process, socket, account, network,
Docker, or launch-service operations.  It validates a proposed boundary and
replays a synthetic custody journal.  Passing these checks is design evidence
only: it neither installs nor attests an operating-system boundary.
"""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any, Iterable, Mapping


class BoundaryContractError(ValueError):
    """Raised when a design contract or custody journal fails closed."""


HOST_MUTATION_ENABLED = False
SCHEMA_VERSION = 1
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
IDENTIFIER_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$")

BACKEND_KINDS = frozenset({
    "macos_seatbelt_exact_host_canary_v1",
    "docker_worker_near_term_v1",
    "microvm_future_v1",
})
REQUALIFICATION_FIELDS = (
    "account_graph_sha256",
    "broker_sha256",
    "gateway_sha256",
    "host_os_build_sha256",
    "launcher_sha256",
    "network_policy_sha256",
    "provider_binary_sha256",
    "relay_sha256",
    "sandbox_profile_sha256",
)
REQUIRED_CANARIES = (
    "credential_isolation",
    "cross_worker",
    "descriptor_closure",
    "docker_socket_denied",
    "double_fork",
    "drift_requalification",
    "execution_denied",
    "filesystem_denied",
    "gateway_only_network",
    "peer_uid",
    "reboot_fail_closed",
    "replay",
    "revocation",
    "stale_claim",
    "supervisor_crash",
)
EXPECTED_TOOLS = (
    "experiment_context",
    "formal_candidate_check",
    "formal_candidate_seal",
    "foundation_status",
    "intake_record",
    "patch_apply",
    "registered_run",
    "source_read",
    "source_search",
    "work_claim",
    "work_release",
)
LIVE_STATES = frozenset({
    "sealed",
    "peer_authenticated",
    "running",
    "revoked_pending_cleanup",
    "crashed_pending_cleanup",
})


def canonical_json_bytes(value: Any) -> bytes:
    """Return deterministic JSON bytes for digests and receipts."""

    try:
        text = json.dumps(
            value,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise BoundaryContractError(f"value is not canonical JSON: {exc}") from exc
    return text.encode("utf-8")


def digest_json(value: Any) -> str:
    """Hash one canonical JSON value."""

    return hashlib.sha256(canonical_json_bytes(value)).hexdigest()


def _object(value: Any, label: str, keys: set[str]) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise BoundaryContractError(f"{label} must be an object")
    if set(value) != keys:
        missing = sorted(keys - set(value))
        extra = sorted(set(value) - keys)
        raise BoundaryContractError(f"{label} keys drifted: missing={missing} extra={extra}")
    return value


def _exact_bool(value: Any, expected: bool, label: str) -> None:
    if type(value) is not bool or value is not expected:
        raise BoundaryContractError(f"{label} must be exactly {expected}")


def _identifier(value: Any, label: str) -> str:
    if not isinstance(value, str) or not IDENTIFIER_RE.fullmatch(value):
        raise BoundaryContractError(f"{label} is not a bounded identifier")
    return value


def _sha256(value: Any, label: str) -> str:
    if not isinstance(value, str) or not SHA256_RE.fullmatch(value):
        raise BoundaryContractError(f"{label} is not a lowercase SHA-256")
    return value


def _positive_int(value: Any, label: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise BoundaryContractError(f"{label} must be a positive integer")
    return value


def _sorted_unique_strings(value: Any, label: str) -> list[str]:
    if (
        not isinstance(value, list)
        or any(not isinstance(item, str) or not item for item in value)
        or value != sorted(set(value))
    ):
        raise BoundaryContractError(f"{label} must be a sorted unique string list")
    return value


def _validate_authority(value: Any) -> Mapping[str, Any]:
    authority = _object(
        value,
        "authority",
        {
            "claim_digest",
            "claim_id",
            "context_sha256",
            "execution_id",
            "foundation_commit",
            "foundation_tree",
            "session_id",
        },
    )
    for field in (
        "claim_digest",
        "context_sha256",
        "foundation_commit",
        "foundation_tree",
    ):
        _sha256(authority[field], f"authority.{field}")
    for field in ("claim_id", "execution_id", "session_id"):
        _identifier(authority[field], f"authority.{field}")
    return authority


def _validate_worker(value: Any) -> Mapping[str, Any]:
    worker = _object(
        value,
        "worker",
        {
            "dedicated_nonstaff_principal",
            "docker_socket_visible",
            "epoch",
            "groups",
            "installed",
            "login_enabled",
            "one_live_job_per_uid_epoch",
            "principal_kind",
            "uid",
        },
    )
    if worker["principal_kind"] != "dedicated_service_uid":
        raise BoundaryContractError("worker principal must be a dedicated service UID")
    _positive_int(worker["uid"], "worker.uid")
    _sha256(worker["epoch"], "worker.epoch")
    groups = _sorted_unique_strings(worker["groups"], "worker.groups")
    forbidden = {"staff", "admin", "_developer", "docker"}
    if forbidden.intersection(groups):
        raise BoundaryContractError("worker belongs to a privileged or host-readable group")
    _exact_bool(worker["dedicated_nonstaff_principal"], True, "worker principal isolation")
    _exact_bool(worker["one_live_job_per_uid_epoch"], True, "worker one-live-job rule")
    _exact_bool(worker["docker_socket_visible"], False, "worker Docker visibility")
    _exact_bool(worker["login_enabled"], False, "worker login")
    # This generation must describe a future installation, never claim one.
    _exact_bool(worker["installed"], False, "worker installed")
    return worker


def _validate_custody(value: Any) -> Mapping[str, Any]:
    custody = _object(
        value,
        "custody",
        {
            "bus_owner",
            "executor_owner",
            "git_owner",
            "repository_owner",
            "worker_direct_access",
        },
    )
    for field in ("bus_owner", "executor_owner", "git_owner", "repository_owner"):
        if custody[field] != "trusted_court":
            raise BoundaryContractError(f"custody.{field} must remain with the trusted court")
    _exact_bool(custody["worker_direct_access"], False, "custody.worker_direct_access")
    return custody


def _validate_broker(value: Any) -> Mapping[str, Any]:
    broker = _object(
        value,
        "broker",
        {
            "fixed_tool_surface",
            "peer_authentication",
            "socket_directory_owner",
            "socket_directory_worker_writable",
            "transport",
            "worker_supplies_identity",
        },
    )
    if broker["transport"] != "unix_domain_socket":
        raise BoundaryContractError("local broker transport must be a Unix-domain socket")
    if broker["peer_authentication"] != "darwin_getpeereid":
        raise BoundaryContractError("broker must authenticate the kernel peer UID")
    if broker["socket_directory_owner"] != "root":
        raise BoundaryContractError("broker socket directory must be root-owned")
    tools = _sorted_unique_strings(broker["fixed_tool_surface"], "broker.fixed_tool_surface")
    if tuple(tools) != EXPECTED_TOOLS:
        raise BoundaryContractError("broker tool surface differs from the reviewed eleven tools")
    _exact_bool(
        broker["socket_directory_worker_writable"],
        False,
        "broker socket directory worker writability",
    )
    _exact_bool(broker["worker_supplies_identity"], False, "broker worker identity")
    return broker


def _validate_descriptors(value: Any) -> Mapping[str, Any]:
    descriptors = _object(
        value,
        "descriptors",
        {"allowed_inherited_fds", "ambient_handles", "close_from"},
    )
    if descriptors["allowed_inherited_fds"] != [0, 1, 2]:
        raise BoundaryContractError("worker may inherit only stdin, stdout, and stderr")
    if descriptors["close_from"] != 3:
        raise BoundaryContractError("descriptor closure must begin at fd 3")
    _exact_bool(descriptors["ambient_handles"], False, "descriptor ambient handles")
    return descriptors


def _validate_gateway(value: Any) -> Mapping[str, Any]:
    gateway = _object(
        value,
        "gateway",
        {
            "direct_dns",
            "direct_network",
            "generic_connect_proxy",
            "real_provider_credentials",
            "token_scope",
            "worker_credential",
        },
    )
    if gateway["real_provider_credentials"] != "trusted_gateway_only":
        raise BoundaryContractError("real provider credentials left the trusted gateway")
    if gateway["worker_credential"] != "one_job_dummy_token":
        raise BoundaryContractError("worker credential is not the one-job dummy token")
    if gateway["token_scope"] != "one_uid_epoch_job":
        raise BoundaryContractError("worker token is not bound to one UID, epoch, and job")
    for field in ("direct_dns", "direct_network", "generic_connect_proxy"):
        _exact_bool(gateway[field], False, f"gateway.{field}")
    return gateway


def _validate_macos_backend(value: Any) -> None:
    backend = _object(
        value,
        "backends.macos",
        {
            "dedicated_nonstaff_uid_required",
            "host_os_build",
            "installed",
            "kind",
            "pf_deny_default_required",
            "portable_proof",
            "requalify_on_drift",
            "root_owned_launchd_required",
            "sandbox_profile_sha256",
            "scope",
            "seatbelt_deprecated",
        },
    )
    if backend["kind"] != "macos_seatbelt_exact_host_canary_v1":
        raise BoundaryContractError("macOS backend kind drifted")
    if backend["scope"] != "exact_host_creditless_canary":
        raise BoundaryContractError("macOS backend exceeded exact-host canary scope")
    _identifier(backend["host_os_build"], "backends.macos.host_os_build")
    _sha256(backend["sandbox_profile_sha256"], "backends.macos.sandbox_profile_sha256")
    for field in (
        "dedicated_nonstaff_uid_required",
        "pf_deny_default_required",
        "requalify_on_drift",
        "root_owned_launchd_required",
        "seatbelt_deprecated",
    ):
        _exact_bool(backend[field], True, f"backends.macos.{field}")
    for field in ("installed", "portable_proof"):
        _exact_bool(backend[field], False, f"backends.macos.{field}")


def _validate_docker_backend(value: Any) -> None:
    backend = _object(
        value,
        "backends.docker",
        {
            "docker_socket_mounted",
            "drop_all_capabilities",
            "eci_required",
            "explicit_seccomp_profile",
            "installed",
            "kind",
            "network_policy",
            "no_host_binds",
            "non_root",
            "read_only_root",
            "requalify_on_drift",
            "scope",
            "seccomp_profile_sha256",
        },
    )
    if backend["kind"] != "docker_worker_near_term_v1":
        raise BoundaryContractError("Docker backend kind drifted")
    if backend["scope"] != "preferred_near_term_production_candidate":
        raise BoundaryContractError("Docker backend is not the preferred near-term candidate")
    if backend["network_policy"] != "trusted_gateway_only_no_dns":
        raise BoundaryContractError("Docker backend network is not gateway-only")
    _sha256(backend["seccomp_profile_sha256"], "backends.docker.seccomp_profile_sha256")
    for field in (
        "drop_all_capabilities",
        "eci_required",
        "explicit_seccomp_profile",
        "no_host_binds",
        "non_root",
        "read_only_root",
        "requalify_on_drift",
    ):
        _exact_bool(backend[field], True, f"backends.docker.{field}")
    for field in ("docker_socket_mounted", "installed"):
        _exact_bool(backend[field], False, f"backends.docker.{field}")


def _validate_microvm_backend(value: Any) -> None:
    backend = _object(
        value,
        "backends.microvm",
        {"installed", "kind", "production_ready", "scope"},
    )
    if backend["kind"] != "microvm_future_v1" or backend["scope"] != "future_only":
        raise BoundaryContractError("microVM must remain an explicit future-only backend")
    _exact_bool(backend["installed"], False, "backends.microvm.installed")
    _exact_bool(backend["production_ready"], False, "backends.microvm.production_ready")


def _validate_runtime(value: Any) -> Mapping[str, Any]:
    runtime = _object(
        value,
        "runtime",
        {"backends", "bindings", "selected_near_term_backend"},
    )
    if runtime["selected_near_term_backend"] != "docker_worker_near_term_v1":
        raise BoundaryContractError("Docker must remain the preferred near-term worker")
    backends = _object(runtime["backends"], "runtime.backends", {"docker", "macos", "microvm"})
    kinds = {backend.get("kind") for backend in backends.values() if isinstance(backend, Mapping)}
    if kinds != BACKEND_KINDS:
        raise BoundaryContractError("runtime backend comparison is incomplete")
    _validate_docker_backend(backends["docker"])
    _validate_macos_backend(backends["macos"])
    _validate_microvm_backend(backends["microvm"])
    bindings = _object(runtime["bindings"], "runtime.bindings", set(REQUALIFICATION_FIELDS))
    for field in REQUALIFICATION_FIELDS:
        _sha256(bindings[field], f"runtime.bindings.{field}")
    return runtime


def _validate_parallax(value: Any) -> Mapping[str, Any]:
    parallax = _object(
        value,
        "parallax",
        {
            "accesses_authority_storage",
            "can_override_argv",
            "grants_credit",
            "role",
        },
    )
    if parallax["role"] != "scheduler_only":
        raise BoundaryContractError("Parallax may only schedule")
    for field in ("accesses_authority_storage", "can_override_argv", "grants_credit"):
        _exact_bool(parallax[field], False, f"parallax.{field}")
    return parallax


def validate_contract(value: Any) -> dict[str, Any]:
    """Validate one design-only boundary contract and return a detached copy."""

    contract = _object(
        value,
        "contract",
        {
            "authority",
            "boundary_id",
            "broker",
            "canaries",
            "credit",
            "custody",
            "deployment_class",
            "descriptors",
            "execution_enabled",
            "gateway",
            "host_mutation_authorized",
            "parallax",
            "runtime",
            "schema_version",
            "science_authorized",
            "worker",
        },
    )
    if contract["schema_version"] != SCHEMA_VERSION:
        raise BoundaryContractError("unsupported boundary schema version")
    _identifier(contract["boundary_id"], "boundary_id")
    if contract["deployment_class"] != "design_only_unprivileged":
        raise BoundaryContractError("first generation must remain design-only")
    for field in (
        "credit",
        "execution_enabled",
        "host_mutation_authorized",
        "science_authorized",
    ):
        _exact_bool(contract[field], False, field)
    _validate_authority(contract["authority"])
    _validate_worker(contract["worker"])
    _validate_custody(contract["custody"])
    _validate_broker(contract["broker"])
    _validate_descriptors(contract["descriptors"])
    _validate_gateway(contract["gateway"])
    _validate_runtime(contract["runtime"])
    _validate_parallax(contract["parallax"])
    canaries = _sorted_unique_strings(contract["canaries"], "canaries")
    if tuple(canaries) != REQUIRED_CANARIES:
        raise BoundaryContractError("required hostile canary matrix is incomplete")
    return json.loads(canonical_json_bytes(contract))


def contract_digest(contract: Mapping[str, Any]) -> str:
    """Validate and hash a proposed boundary contract."""

    return digest_json(validate_contract(contract))


def _event(value: Any, index: int) -> Mapping[str, Any]:
    event = _object(
        value,
        f"journal[{index}]",
        {"job_id", "kind", "payload", "sequence"},
    )
    if event["sequence"] != index:
        raise BoundaryContractError("custody journal sequence is not contiguous")
    _identifier(event["job_id"], f"journal[{index}].job_id")
    if not isinstance(event["payload"], Mapping):
        raise BoundaryContractError(f"journal[{index}].payload must be an object")
    return event


def _matching_payload(payload: Mapping[str, Any], expected: Mapping[str, Any], label: str) -> None:
    if set(payload) != set(expected):
        raise BoundaryContractError(f"{label} payload keys drifted")
    for field, value in expected.items():
        if payload.get(field) != value:
            raise BoundaryContractError(f"{label}.{field} differs from the sealed contract")


def replay_journal(
    contract_value: Mapping[str, Any],
    events: Iterable[Mapping[str, Any]],
    *,
    require_quiescent: bool = True,
) -> dict[str, Any]:
    """Replay a synthetic broker journal with total fail-closed transitions.

    The replay proves only that the proposed state rules are deterministic.  A
    later privileged canary must obtain peer credentials and confinement facts
    from the installed operating system rather than constructing these events.
    """

    contract = validate_contract(contract_value)
    authority = contract["authority"]
    worker = contract["worker"]
    bindings = contract["runtime"]["bindings"]
    runtime_digest = digest_json(bindings)
    jobs: dict[str, dict[str, Any]] = {}
    used_nonces: set[str] = set()
    used_dummy_tokens: set[str] = set()
    live_principals: dict[tuple[int, str], str] = {}
    materialized_events: list[Mapping[str, Any]] = []

    for index, raw in enumerate(events):
        event = _event(raw, index)
        materialized_events.append(event)
        job_id = event["job_id"]
        kind = event["kind"]
        payload = event["payload"]
        job = jobs.get(job_id)
        principal = (worker["uid"], worker["epoch"])

        if kind == "seal":
            if job is not None:
                raise BoundaryContractError("a job id was sealed more than once")
            expected_keys = {
                "authority_commit",
                "claim_digest",
                "dummy_token_sha256",
                "epoch",
                "nonce_sha256",
                "runtime_digest",
                "uid",
            }
            if set(payload) != expected_keys:
                raise BoundaryContractError("seal payload keys drifted")
            nonce = _sha256(payload["nonce_sha256"], "seal.nonce_sha256")
            token = _sha256(payload["dummy_token_sha256"], "seal.dummy_token_sha256")
            if nonce in used_nonces:
                raise BoundaryContractError("one-job nonce was replayed")
            if token in used_dummy_tokens:
                raise BoundaryContractError("one-job dummy token was reused")
            _matching_payload(
                payload,
                {
                    "authority_commit": authority["foundation_commit"],
                    "claim_digest": authority["claim_digest"],
                    "dummy_token_sha256": token,
                    "epoch": worker["epoch"],
                    "nonce_sha256": nonce,
                    "runtime_digest": runtime_digest,
                    "uid": worker["uid"],
                },
                "seal",
            )
            if principal in live_principals:
                raise BoundaryContractError("UID and epoch already own a live job")
            used_nonces.add(nonce)
            used_dummy_tokens.add(token)
            live_principals[principal] = job_id
            jobs[job_id] = {
                "state": "sealed",
                "nonce_sha256": nonce,
                "dummy_token_sha256": token,
                "uid": worker["uid"],
                "epoch": worker["epoch"],
            }
            continue

        if job is None:
            raise BoundaryContractError("journal event names an unsealed job")
        state = job["state"]

        if kind == "peer_authenticate":
            if state != "sealed":
                raise BoundaryContractError("peer authentication occurred out of order")
            _matching_payload(
                payload,
                {
                    "dummy_token_sha256": job["dummy_token_sha256"],
                    "observed_epoch": job["epoch"],
                    "observed_uid": job["uid"],
                },
                "peer_authenticate",
            )
            job["state"] = "peer_authenticated"
            continue

        if kind in {"activate", "broker_call"}:
            required_state = "peer_authenticated" if kind == "activate" else "running"
            if state != required_state:
                raise BoundaryContractError(f"{kind} occurred from state {state}")
            expected = {
                "dummy_token_sha256": job["dummy_token_sha256"],
                "inherited_fds": [0, 1, 2],
                "live_authority_commit": authority["foundation_commit"],
                "live_claim_digest": authority["claim_digest"],
                "live_claim_state": "active",
                "live_runtime_digest": runtime_digest,
                "observed_epoch": job["epoch"],
                "observed_uid": job["uid"],
            }
            if kind == "broker_call":
                expected["tool"] = payload.get("tool")
                if payload.get("tool") not in EXPECTED_TOOLS:
                    raise BoundaryContractError("broker call escaped the reviewed tool surface")
            _matching_payload(payload, expected, kind)
            if kind == "activate":
                job["state"] = "running"
            continue

        if kind == "revoke":
            if state not in {"sealed", "peer_authenticated", "running"}:
                raise BoundaryContractError("revocation occurred from a terminal or pending state")
            _matching_payload(
                payload,
                {"reason": payload.get("reason"), "worker_acknowledged": False},
                "revoke",
            )
            _identifier(payload.get("reason"), "revoke.reason")
            job["state"] = "revoked_pending_cleanup"
            continue

        if kind == "crash":
            if state not in {"peer_authenticated", "running"}:
                raise BoundaryContractError("crash occurred outside an owned live process")
            _matching_payload(
                payload,
                {"automatic_restart": False, "exit_observed": True},
                "crash",
            )
            job["state"] = "crashed_pending_cleanup"
            continue

        if kind == "cleanup":
            if state not in {"revoked_pending_cleanup", "crashed_pending_cleanup"}:
                raise BoundaryContractError("cleanup did not follow revocation or crash")
            _matching_payload(
                payload,
                {
                    "descriptors_remaining": 0,
                    "dummy_token_revoked": True,
                    "processes_remaining": 0,
                    "socket_unlinked": True,
                },
                "cleanup",
            )
            if live_principals.get(principal) != job_id:
                raise BoundaryContractError("cleanup cannot prove exclusive principal ownership")
            del live_principals[principal]
            job["state"] = "cleaned"
            continue

        raise BoundaryContractError(f"unknown custody event kind: {kind!r}")

    pending = sorted(job_id for job_id, job in jobs.items() if job["state"] != "cleaned")
    if require_quiescent and pending:
        raise BoundaryContractError(f"journal ended with live or unclean jobs: {pending}")
    return {
        "contract_sha256": digest_json(contract),
        "event_count": len(materialized_events),
        "journal_sha256": digest_json(materialized_events),
        "jobs": {job_id: jobs[job_id]["state"] for job_id in sorted(jobs)},
        "pending_job_ids": pending,
        "quiescent": not pending,
        "credit": False,
        "execution_authorized": False,
        "science_authorized": False,
    }
