#!/usr/bin/env python3
"""Single-use, detached review certification and guarded main cutover.

The expensive Foundation review suites are deliberately fused: one review id,
one candidate commit/tree, and one invocation of each required suite.  Cheap
currentness checks happen before the fuse is consumed.  A failed or interrupted
certification is immutable evidence; it is never retried under the same review
or for the same candidate commit.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import fcntl
import hashlib
import json
import os
import runpy
from pathlib import Path, PurePosixPath
import re
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import threading
import time
from typing import Any, Iterable, Mapping, Sequence


SCHEMA_VERSION = 1
KIND_FUSE = "foundation-review-gate-fuse"
KIND_ATTESTATION = "foundation-review-gate-attestation"
KIND_CUTOVER = "foundation-review-gate-cutover"
KIND_READINESS = "foundation-review-readiness"
REVIEW_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
PACKET_ID_RE = re.compile(r"^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
CONTROL_DIRECTORY = "foundation-review-control-v1"
SUITES: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("positive", ("bash", "ci/check.sh")),
    ("negative", ("bash", "ci/negative_test.sh")),
    ("rung-negative", ("bash", "ci/rung_negative_test.sh")),
)
PREFLIGHT_NAMES = ("review-smoke", "lean-cache")


class ReviewGateError(RuntimeError):
    """The review transaction cannot proceed without weakening its contract."""


def reject_duplicate_json_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, item in pairs:
        if key in value:
            raise ValueError(f"duplicate JSON key: {key}")
        value[key] = item
    return value


def stable_json_bytes(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode(
        "utf-8"
    )


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def iso_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def run_git(
    repo: Path,
    *arguments: str,
    check: bool = True,
    text: bool = True,
) -> subprocess.CompletedProcess[Any]:
    result = subprocess.run(
        ["git", *arguments],
        cwd=repo,
        capture_output=True,
        text=text,
        check=False,
    )
    if check and result.returncode:
        stderr = result.stderr.strip() if text else result.stderr.decode(errors="replace")
        raise ReviewGateError(
            f"Git command failed ({' '.join(arguments)}): {stderr or result.returncode}"
        )
    return result


def git_text(repo: Path, *arguments: str, check: bool = True) -> str:
    return run_git(repo, *arguments, check=check).stdout.strip()


def resolve_commit(repo: Path, revision: str) -> str:
    commit = git_text(repo, "rev-parse", "--verify", f"{revision}^{{commit}}")
    if COMMIT_RE.fullmatch(commit) is None:
        raise ReviewGateError(f"revision did not resolve to one full commit: {revision}")
    return commit


def resolve_tree(repo: Path, commit: str) -> str:
    tree = git_text(repo, "rev-parse", f"{commit}^{{tree}}")
    if COMMIT_RE.fullmatch(tree) is None:
        raise ReviewGateError("candidate tree identity is malformed")
    return tree


def common_git_dir(repo: Path) -> Path:
    value = git_text(repo, "rev-parse", "--path-format=absolute", "--git-common-dir")
    path = Path(value)
    if not path.is_dir() or path.is_symlink():
        raise ReviewGateError("Git common directory is absent or symbolic")
    return path.resolve()


def ensure_private_directory(path: Path, *, create: bool = False) -> None:
    if create:
        path.mkdir(mode=0o700, parents=True, exist_ok=True)
    metadata = path.lstat()
    if not stat.S_ISDIR(metadata.st_mode) or path.is_symlink():
        raise ReviewGateError(f"review path is not a plain directory: {path}")
    if stat.S_IMODE(metadata.st_mode) & 0o077:
        raise ReviewGateError(f"review directory must be mode 0700: {path}")


def control_root(repo: Path) -> Path:
    root = common_git_dir(repo) / CONTROL_DIRECTORY
    if not root.exists():
        root.mkdir(mode=0o700)
    ensure_private_directory(root)
    for name in (
        "readiness",
        "readiness-runs",
        "fuses-by-review",
        "fuses-by-candidate",
        "attestations",
        "cutovers",
    ):
        child = root / name
        if not child.exists():
            child.mkdir(mode=0o700)
        ensure_private_directory(child)
    return root


@contextlib.contextmanager
def exclusive_control_lock(root: Path):
    lock_path = root / ".lock"
    descriptor = os.open(
        lock_path,
        os.O_RDWR | os.O_APPEND | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0),
        0o600,
    )
    try:
        try:
            fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise ReviewGateError("another Foundation review transaction is active") from exc
        yield
    finally:
        fcntl.flock(descriptor, fcntl.LOCK_UN)
        os.close(descriptor)


def exclusive_write(path: Path, payload: bytes) -> None:
    descriptor = os.open(
        path,
        os.O_WRONLY
        | os.O_CREAT
        | os.O_EXCL
        | getattr(os, "O_NOFOLLOW", 0),
        0o600,
    )
    try:
        offset = 0
        while offset < len(payload):
            offset += os.write(descriptor, payload[offset:])
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    fsync_directory(path.parent)


def atomic_replace_write(path: Path, payload: bytes) -> None:
    """Durably replace one repeatable readiness pointer without following links."""
    if path.exists() or path.is_symlink():
        metadata = path.lstat()
        if (
            not stat.S_ISREG(metadata.st_mode)
            or path.is_symlink()
            or stat.S_IMODE(metadata.st_mode) != 0o600
        ):
            raise ReviewGateError(f"readiness pointer has unsafe identity: {path}")
    pending = path.parent / f".{path.name}.{sha256_bytes(os.urandom(32))}.pending"
    exclusive_write(pending, payload)
    try:
        os.replace(pending, path)
        fsync_directory(path.parent)
    finally:
        pending.unlink(missing_ok=True)


def fsync_directory(path: Path) -> None:
    descriptor = os.open(
        path,
        os.O_RDONLY
        | getattr(os, "O_DIRECTORY", 0)
        | getattr(os, "O_NOFOLLOW", 0),
    )
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def publish_active_lease(
    root: Path,
    *,
    review_id: str,
    candidate: str,
    run_root: Path,
    nonce: str,
) -> Path:
    """Publish diagnostic lease coordinates while the kernel lock is held."""
    path = root / ".active.json"
    pending = root / f".active.{nonce}.pending"
    record = {
        "schema_version": SCHEMA_VERSION,
        "diagnostic_only": True,
        "review_id": review_id,
        "candidate_commit": candidate,
        "run_root": str(run_root),
        "controller_pid": os.getpid(),
        "nonce": nonce,
        "acquired_at": iso_now(),
    }
    exclusive_write(pending, stable_json_bytes(record))
    try:
        os.replace(pending, path)
        fsync_directory(root)
    finally:
        pending.unlink(missing_ok=True)
    return path


def read_json(path: Path, *, maximum_bytes: int = 1024 * 1024) -> dict[str, Any]:
    metadata = path.lstat()
    if (
        not stat.S_ISREG(metadata.st_mode)
        or path.is_symlink()
        or metadata.st_size > maximum_bytes
        or stat.S_IMODE(metadata.st_mode) != 0o600
    ):
        raise ReviewGateError(f"review record has unsafe identity: {path}")
    try:
        value = json.loads(
            path.read_text(encoding="utf-8"),
            object_pairs_hook=reject_duplicate_json_keys,
        )
    except (OSError, UnicodeError, ValueError) as exc:
        raise ReviewGateError(f"cannot read review record: {path}") from exc
    if not isinstance(value, dict):
        raise ReviewGateError(f"review record is not an object: {path}")
    return value


def validate_review_id(review_id: str) -> str:
    if REVIEW_ID_RE.fullmatch(review_id) is None:
        raise ReviewGateError(
            "review id must be 1-128 ASCII letters, digits, dot, underscore, or dash"
        )
    return review_id


def validate_packet_id(packet_id: str) -> str:
    if PACKET_ID_RE.fullmatch(packet_id) is None:
        raise ReviewGateError("packet id does not satisfy the Foundation packet grammar")
    return packet_id


def git_blob(repo: Path, commit: str, path: str) -> bytes | None:
    result = run_git(repo, "show", f"{commit}:{path}", check=False, text=False)
    return result.stdout if result.returncode == 0 else None


def parse_json_blob(payload: bytes, label: str) -> dict[str, Any]:
    if len(payload) > 4 * 1024 * 1024:
        raise ReviewGateError(f"{label} exceeds the readiness JSON size bound")
    try:
        value = json.loads(
            payload.decode("utf-8"), object_pairs_hook=reject_duplicate_json_keys
        )
    except (UnicodeError, ValueError) as exc:
        raise ReviewGateError(f"{label} is not canonical parseable JSON") from exc
    if not isinstance(value, dict):
        raise ReviewGateError(f"{label} is not a JSON object")
    return value


def candidate_changed_paths(repo: Path, expected_main: str, candidate: str) -> list[str]:
    result = run_git(
        repo,
        "diff",
        "--name-only",
        "--no-renames",
        "-z",
        f"{expected_main}..{candidate}",
        text=False,
    )
    paths: list[str] = []
    for raw in result.stdout.split(b"\0"):
        if not raw:
            continue
        try:
            path = raw.decode("utf-8")
        except UnicodeError as exc:
            raise ReviewGateError("candidate contains a non-UTF-8 path") from exc
        if (
            not path
            or path.startswith("/")
            or ".." in PurePosixPath(path).parts
            or any(part in {"", "."} for part in path.split("/"))
        ):
            raise ReviewGateError(f"candidate path has an unsafe identity: {path!r}")
        paths.append(path)
    return sorted(set(paths))


def packet_scope_allows_path(path: str, patterns: Sequence[Any]) -> bool:
    candidate = PurePosixPath(path)
    for item in patterns:
        if not isinstance(item, str) or not item:
            continue
        pattern = item.strip().replace("\\", "/").rstrip("/")
        if pattern == "*":
            return True
        if pattern.startswith("/") or ".." in PurePosixPath(pattern).parts:
            continue
        if any(character in pattern for character in "?[]*"):
            if candidate.match(pattern):
                return True
        elif path == pattern or path.startswith(pattern + "/"):
            return True
    return False


def concrete_report_path(value: str) -> str:
    path = value.strip().replace("\\", "/").rstrip("/")
    if (
        not path
        or path.startswith("/")
        or ".." in PurePosixPath(path).parts
        or any(part in {"", "."} for part in path.split("/"))
        or any(character in path for character in "?[]*")
        or not path.startswith("docs/referee_transcripts/")
        or not path.endswith(".md")
    ):
        raise ReviewGateError(
            "referee report must be one concrete Foundation-relative Markdown path "
            "under docs/referee_transcripts"
        )
    return path


def readiness_path(root: Path, packet_id: str, candidate: str) -> Path:
    validate_packet_id(packet_id)
    if COMMIT_RE.fullmatch(candidate) is None:
        raise ReviewGateError("readiness candidate identity is malformed")
    return root / "readiness" / f"{packet_id}.{candidate}.json"


def _blocker(code: str, message: str, **details: Any) -> dict[str, Any]:
    value: dict[str, Any] = {"code": code, "message": message}
    if details:
        value["details"] = details
    return value


def certification_plan(repo: Path, base: str, candidate: str, packet: str) -> dict[str, Any]:
    """Only a prior certified cutover of this exact base permits incremental work."""
    full = {"profile": "full"}
    router = Path(__file__).with_name("verify_tracks.py")
    if (git_blob(repo, candidate, "ci/verify_tracks.py") != router.read_bytes()
            or git_blob(repo, candidate, "ci/review_gate.py") != Path(__file__).read_bytes()):
        return full
    profile = runpy.run_path(str(router))["integration_profile"](repo, base, candidate, packet)
    if profile == "full":
        return full
    root = common_git_dir(repo) / CONTROL_DIRECTORY
    for path in sorted((root / "cutovers").glob("*.json")):
        receipt = read_json(path)
        if receipt.get("new_main") != base:
            continue
        tree = resolve_tree(repo, base)
        report = root / "attestations" / path.name
        if (receipt.get("kind") != KIND_CUTOVER or receipt.get("new_tree") != tree
                or receipt.get("review_id") != path.stem or not report.is_file()
                or receipt.get("attestation_sha256") != sha256_file(report)):
            return full
        prior = read_json(report, maximum_bytes=4 * 1024 * 1024)
        if (prior.get("kind") != KIND_ATTESTATION or prior.get("review_id") != path.stem
                or prior.get("candidate") != {"commit": base, "tree": tree}
                or prior.get("outcome") != "green" or prior.get("cutover_eligible") is not True):
            return full
        return {"profile": profile, "base": base, "tree": tree, "review_id": path.stem,
                "cutover_sha256": sha256_file(path)}
    return full


def required_suites(binding: Mapping[str, Any]) -> tuple[tuple[str, tuple[str, ...]], ...]:
    plan = binding.get("certification", {})
    profile = plan.get("profile", "full")
    if profile == "full":
        return SUITES
    if profile not in ("documentation", "organization", "math", "living-mind"):
        raise ReviewGateError("unknown certification profile")
    return ((profile, (plan["python"], "-I", "-B", "ci/verify_tracks.py", "--track", profile)),)


def owner_checks(repo: Path, python: Path, profile: str):
    checks = readiness_commands(repo, python)
    if profile in ("full", "living-mind"):
        return checks
    current = tuple(row for row in checks if row[0] in ("program-strict", "program-views", "formal-map"))
    if profile == "math":
        return (*current, ("source-bindings", (str(python), "-B", "-m", "unittest",
                                                "discover", "-s", "experiments/lm_core/tests",
                                                "-p", "test_*opaque*audit.py")))
    return ((profile, (str(python), "-I", "-B", "ci/verify_docs.py", profile)), *current)


def immutable_readiness_contract(
    repo: Path,
    *,
    packet_id: str,
    candidate: str,
    candidate_tree: str,
    expected_main: str,
    referee_report: str,
    owner_role: str,
    full_review: bool = False,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Recompute packet/diff readiness using only immutable Git objects."""
    validate_packet_id(packet_id)
    report_path = concrete_report_path(referee_report)
    blockers: list[dict[str, Any]] = []
    descendant = (
        run_git(
            repo,
            "merge-base",
            "--is-ancestor",
            expected_main,
            candidate,
            check=False,
        ).returncode
        == 0
    )
    if not descendant:
        blockers.append(
            _blocker(
                "candidate_not_main_descendant",
                "candidate must first absorb current main; merge/rebase compatibility belongs to the owner",
            )
        )
    changed_paths = candidate_changed_paths(repo, expected_main, candidate)
    if not changed_paths:
        blockers.append(
            _blocker("empty_candidate", "candidate has no changes relative to expected main")
        )

    policy_payload = git_blob(repo, candidate, "program/policy.json")
    packet_payload = git_blob(
        repo, candidate, f"program/packets/{packet_id}.json"
    )
    policy: dict[str, Any] = {}
    packet: dict[str, Any] = {}
    if policy_payload is None:
        blockers.append(_blocker("policy_missing", "candidate has no program/policy.json"))
    else:
        try:
            policy = parse_json_blob(policy_payload, "candidate policy")
        except ReviewGateError as exc:
            blockers.append(_blocker("policy_malformed", str(exc)))
    if packet_payload is None:
        blockers.append(
            _blocker("packet_missing", f"candidate has no packet {packet_id}")
        )
    else:
        try:
            packet = parse_json_blob(packet_payload, f"candidate packet {packet_id}")
        except ReviewGateError as exc:
            blockers.append(_blocker("packet_malformed", str(exc)))

    stage = packet.get("stage") if packet else None
    work_kind = packet.get("work_kind") if packet else None
    roles = packet.get("roles", {}) if isinstance(packet.get("roles"), dict) else {}
    scopes = (
        packet.get("write_scope", [])
        if isinstance(packet.get("write_scope"), list)
        else []
    )
    owner_actor = roles.get(owner_role) if isinstance(roles.get(owner_role), str) else ""
    referee_actor = roles.get("referee") if isinstance(roles.get("referee"), str) else ""
    if packet and packet.get("id") != packet_id:
        blockers.append(
            _blocker("packet_identity_mismatch", "packet filename and embedded id differ")
        )
    if packet and stage != "proposed":
        blockers.append(
            _blocker(
                "packet_not_proposed",
                f"packet is {stage!r}; independent design/prereg review requires 'proposed'",
                actual_stage=stage,
                required_stage="proposed",
            )
        )
    if packet and not owner_actor:
        blockers.append(
            _blocker(
                "owner_role_unassigned",
                f"packet has no assigned actor for owner role {owner_role!r}",
            )
        )
    if packet and not referee_actor:
        blockers.append(
            _blocker("referee_unassigned", "packet has no independent referee actor")
        )
    if owner_actor and referee_actor and owner_actor == referee_actor:
        blockers.append(
            _blocker(
                "referee_not_independent",
                "bundle owner and referee resolve to the same actor",
                actor=owner_actor,
            )
        )
    if packet and not packet_scope_allows_path(report_path, scopes):
        blockers.append(
            _blocker(
                "referee_report_out_of_scope",
                "reserved referee-report path is outside packet write_scope",
                path=report_path,
            )
        )
    out_of_scope = [
        path for path in changed_paths if not packet_scope_allows_path(path, scopes)
    ] if packet else changed_paths
    if out_of_scope:
        blockers.append(
            _blocker(
                "candidate_paths_out_of_scope",
                "candidate changes paths not owned by its work packet",
                paths=out_of_scope,
            )
        )

    active_stages = set(policy.get("active_stages", [])) if policy else set()
    packet_paths_result = run_git(
        repo,
        "ls-tree",
        "-r",
        "--name-only",
        "-z",
        candidate,
        "--",
        "program/packets",
        text=False,
    )
    packet_rows: list[dict[str, Any]] = []
    for raw in packet_paths_result.stdout.split(b"\0"):
        if not raw or not raw.endswith(b".json"):
            continue
        try:
            path = raw.decode("utf-8")
        except UnicodeError:
            blockers.append(_blocker("packet_census_malformed", "packet path is not UTF-8"))
            continue
        payload = git_blob(repo, candidate, path)
        if payload is None:
            blockers.append(_blocker("packet_census_malformed", f"packet vanished: {path}"))
            continue
        try:
            packet_rows.append(parse_json_blob(payload, path))
        except ReviewGateError as exc:
            blockers.append(_blocker("packet_census_malformed", str(exc)))
    active = [row for row in packet_rows if row.get("stage") in active_stages]
    prospective_active = list(active)
    if packet and stage not in active_stages:
        prospective_active.append({**packet, "stage": "proposed"})
    limits = policy.get("wip_limits", {}) if isinstance(policy.get("wip_limits"), dict) else {}
    total_limit = limits.get("active_packets")
    kind_limits = limits.get("by_work_kind", {}) if isinstance(limits.get("by_work_kind"), dict) else {}
    prospective_total = len(prospective_active)
    prospective_kind = sum(row.get("work_kind") == work_kind for row in prospective_active)
    kind_limit = kind_limits.get(work_kind)
    if isinstance(total_limit, int) and prospective_total > total_limit:
        blockers.append(
            _blocker(
                "prospective_wip_exceeded",
                f"proposed packet would make active WIP {prospective_total} > {total_limit}",
                active=prospective_total,
                limit=total_limit,
            )
        )
    if isinstance(kind_limit, int) and prospective_kind > kind_limit:
        blockers.append(
            _blocker(
                "prospective_kind_wip_exceeded",
                f"proposed {work_kind} WIP would be {prospective_kind} > {kind_limit}",
                work_kind=work_kind,
                active=prospective_kind,
                limit=kind_limit,
            )
        )
    packet_index = {
        row.get("id"): row for row in packet_rows if isinstance(row.get("id"), str)
    }
    unmet = []
    for requirement in packet.get("prerequisites", []) if packet else []:
        if not isinstance(requirement, dict):
            continue
        dependency = requirement.get("packet")
        actual = packet_index.get(dependency, {}).get("stage")
        acceptable = requirement.get("acceptable_stages", [])
        if actual not in acceptable:
            unmet.append(
                {"packet": dependency, "actual": actual, "acceptable": acceptable}
            )
    if unmet:
        blockers.append(
            _blocker(
                "prerequisites_unsatisfied",
                "packet prerequisites do not permit proposed review",
                prerequisites=unmet,
            )
        )

    contract = {
        "candidate": {"commit": candidate, "tree": candidate_tree},
        "expected_main": expected_main,
        "fast_forward_descendant": descendant,
        "packet": {
            "id": packet_id,
            "stage": stage,
            "work_kind": work_kind,
            "owner_role": owner_role,
            "owner_actor": owner_actor,
            "referee_actor": referee_actor,
            "write_scope_sha256": sha256_bytes(stable_json_bytes(scopes)),
        },
        "referee_report_path": report_path,
        "changed_paths": changed_paths,
        "changed_paths_sha256": sha256_bytes(stable_json_bytes(changed_paths)),
        "wip": {
            "prospective_active_packets": prospective_total,
            "active_packet_limit": total_limit,
            "prospective_work_kind_packets": prospective_kind,
            "work_kind_limit": kind_limit,
        },
    }
    contract["certification"] = (
        {"profile": "full", "requested": True} if full_review
        else certification_plan(repo, expected_main, candidate, packet_id)
    )
    return contract, blockers


def fuse_paths(root: Path, review_id: str, candidate: str) -> tuple[Path, Path]:
    return (
        root / "fuses-by-review" / f"{review_id}.json",
        root / "fuses-by-candidate" / f"{candidate}.json",
    )


def consume_review_fuse(
    root: Path,
    *,
    review_id: str,
    candidate: str,
    candidate_tree: str,
    expected_main: str,
    readiness: Mapping[str, Any],
    run_root: Path,
) -> tuple[dict[str, Any], str]:
    """Atomically consume both the review id and candidate commit.

    There is intentionally no retry/override path.  A correction creates a new
    candidate and a new review.  Preflight calls this only after every cheap
    currentness check is green.
    """
    validate_review_id(review_id)
    review_path, candidate_path = fuse_paths(root, review_id, candidate)
    if review_path.exists():
        raise ReviewGateError(f"review gate already consumed: {review_id}")
    if candidate_path.exists():
        raise ReviewGateError(f"candidate already received its one review run: {candidate}")
    # The review record is the authoritative fuse.  Scan it as well as the
    # candidate index so a crash after the record write but before index-link
    # creation still leaves the candidate irrevocably consumed.
    for existing_path in sorted((root / "fuses-by-review").glob("*.json")):
        existing = read_json(existing_path)
        if (
            existing.get("schema_version") != SCHEMA_VERSION
            or existing.get("kind") != KIND_FUSE
        ):
            raise ReviewGateError(f"existing review fuse is malformed: {existing_path}")
        if existing.get("candidate_commit") == candidate:
            raise ReviewGateError(
                f"candidate already received its one review run: {candidate}"
            )
    record = {
        "schema_version": SCHEMA_VERSION,
        "kind": KIND_FUSE,
        "review_id": review_id,
        "candidate_commit": candidate,
        "candidate_tree": candidate_tree,
        "expected_main": expected_main,
        "readiness": dict(readiness),
        "run_root": str(run_root),
        "consumed_at": iso_now(),
        "controller_pid": os.getpid(),
        "suite_policy": [
            {"name": name, "argv": list(argv), "maximum_invocations": 1}
            for name, argv in required_suites(readiness)
        ],
        "retry_authorized": False,
    }
    payload = stable_json_bytes(record)
    try:
        exclusive_write(review_path, payload)
        os.link(review_path, candidate_path, follow_symlinks=False)
        fsync_directory(candidate_path.parent)
    except FileExistsError as exc:
        # Never roll back the authoritative record.  Once created, failure is
        # fail-closed and the review/candidate remains consumed.
        raise ReviewGateError(
            f"candidate review fuse index already exists: {candidate}"
        ) from exc
    except OSError as exc:
        raise ReviewGateError(
            "review fuse was consumed but its candidate index could not be sealed"
        ) from exc
    return record, sha256_bytes(payload)


def repository_identity(repo: Path) -> dict[str, Any]:
    head = git_text(repo, "rev-parse", "HEAD")
    tree = git_text(repo, "rev-parse", "HEAD^{tree}")
    symbolic = git_text(repo, "symbolic-ref", "--quiet", "HEAD", check=False)
    status_bytes = run_git(
        repo,
        "status",
        "--porcelain=v1",
        "-z",
        "--untracked-files=all",
        text=False,
    ).stdout
    return {
        "head": head,
        "tree": tree,
        "detached": not bool(symbolic),
        "status_sha256": sha256_bytes(status_bytes),
        "clean": status_bytes == b"",
    }


def repository_watch_identity(
    repo: Path, allowed_transient_paths: Iterable[str] = ()
) -> dict[str, Any]:
    allowed = set(allowed_transient_paths)
    unstaged = set(
        filter(None, git_text(repo, "diff", "--name-only", "--no-renames").splitlines())
    ) - allowed
    staged = set(
        filter(
            None,
            git_text(
                repo, "diff", "--cached", "--name-only", "--no-renames"
            ).splitlines(),
        )
    )
    untracked = set(
        filter(
            None,
            git_text(repo, "ls-files", "--others", "--exclude-standard").splitlines(),
        )
    )
    return {
        "head": git_text(repo, "rev-parse", "HEAD"),
        "tree": git_text(repo, "rev-parse", "HEAD^{tree}"),
        "detached": not bool(
            git_text(repo, "symbolic-ref", "--quiet", "HEAD", check=False)
        ),
        "unexpected_unstaged": sorted(unstaged),
        "staged": sorted(staged),
        "untracked": sorted(untracked),
    }


def require_exact_detached_candidate(repo: Path, commit: str, tree: str) -> dict[str, Any]:
    identity = repository_identity(repo)
    if identity != {
        "head": commit,
        "tree": tree,
        "detached": True,
        "status_sha256": sha256_bytes(b""),
        "clean": True,
    }:
        raise ReviewGateError(
            "review worktree is not the exact clean detached candidate: "
            + json.dumps(identity, sort_keys=True)
        )
    return identity


def sanitize_environment(extra: Mapping[str, str] | None = None) -> dict[str, str]:
    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith("FOUNDATION_")
    }
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    if extra:
        environment.update(extra)
    return environment


def resolve_cert_python(repo: Path, explicit: Path | None = None) -> Path:
    common = common_git_dir(repo)
    common_root = common.parent
    candidates: list[Path] = []
    if explicit is not None:
        candidates.append(explicit)
    candidates.extend(
        (
            repo / ".venv/bin/python",
            common_root.parent / ".venv/bin/python",
            repo.parent / ".venv/bin/python",
        )
    )
    found = shutil.which("python3")
    if found:
        candidates.append(Path(found))
    for candidate in candidates:
        if not candidate.is_file() or not os.access(candidate, os.X_OK):
            continue
        result = subprocess.run(
            [str(candidate), "-c", "import numpy, scipy"],
            cwd=repo,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
            env=sanitize_environment(),
        )
        if result.returncode == 0:
            # Preserve the invoked venv path.  Resolving its ``python`` symlink
            # to the Cellar/system executable discards ``pyvenv.cfg`` discovery
            # and silently loses the certified numpy/scipy environment.
            return Path(os.path.abspath(candidate))
    raise ReviewGateError("no review Python with numpy+scipy is available")


def cache_source_path(value: Path) -> Path:
    path = value / ".lake" if value.name != ".lake" else value
    if not path.is_dir() or path.is_symlink():
        raise ReviewGateError("cache source must be a plain .lake directory")
    receipts = list((path / "foundation-cache").glob("foundation-lean-v1-*.json"))
    if len(receipts) != 1:
        raise ReviewGateError("cache source must contain exactly one Foundation receipt")
    return path.resolve()


def _tree_entries(root: Path) -> dict[str, tuple[str, int, str | None]]:
    entries: dict[str, tuple[str, int, str | None]] = {}
    for current, directory_names, file_names in os.walk(root, followlinks=False):
        current_path = Path(current)
        for name in sorted(directory_names):
            path = current_path / name
            relative = path.relative_to(root).as_posix()
            if path.is_symlink():
                entries[relative] = ("symlink", 0, os.readlink(path))
            else:
                entries[relative] = ("directory", 0, None)
        for name in sorted(file_names):
            path = current_path / name
            relative = path.relative_to(root).as_posix()
            if path.is_symlink():
                entries[relative] = ("symlink", 0, os.readlink(path))
            elif path.is_file():
                entries[relative] = ("file", path.stat().st_size, None)
            else:
                raise ReviewGateError(f"cache contains a non-regular entry: {relative}")
    return entries


def verify_cache_clone(source: Path, destination: Path) -> dict[str, Any]:
    source_entries = _tree_entries(source)
    destination_entries = _tree_entries(destination)
    if source_entries != destination_entries:
        raise ReviewGateError("COW cache clone path/type/size census differs")
    aggregate = hashlib.sha256()
    regular_count = 0
    symlink_count = 0
    directory_count = 0
    for relative, (kind, size, target) in sorted(source_entries.items()):
        aggregate.update(relative.encode("utf-8") + b"\0" + kind.encode("ascii") + b"\0")
        if kind == "symlink":
            symlink_count += 1
            aggregate.update((target or "").encode("utf-8") + b"\0")
            continue
        if kind == "directory":
            directory_count += 1
            continue
        regular_count += 1
        source_file = source / relative
        destination_file = destination / relative
        source_stat = source_file.stat()
        destination_stat = destination_file.stat()
        if (source_stat.st_dev, source_stat.st_ino) == (
            destination_stat.st_dev,
            destination_stat.st_ino,
        ):
            raise ReviewGateError(f"cache clone shares an inode: {relative}")
        source_digest = sha256_file(source_file)
        if source_digest != sha256_file(destination_file):
            raise ReviewGateError(f"cache clone bytes differ: {relative}")
        aggregate.update(size.to_bytes(8, "big") + bytes.fromhex(source_digest))
    return {
        "regular_files": regular_count,
        "symlinks": symlink_count,
        "directories": directory_count,
        "canonical_manifest_sha256": aggregate.hexdigest(),
        "all_regular_inodes_distinct": True,
        "all_bytes_and_symlink_targets_equal": True,
    }


def clone_cache(source: Path, destination_worktree: Path) -> dict[str, Any]:
    destination = destination_worktree / ".lake"
    if destination.exists() or destination.is_symlink():
        raise ReviewGateError("fresh review worktree unexpectedly contains .lake")
    result = subprocess.run(
        ["cp", "-cR", str(source), str(destination)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    if result.returncode:
        raise ReviewGateError(f"COW cache clone failed: {result.stderr.strip()}")
    return verify_cache_clone(source, destination)


def create_detached_worktree(repo: Path, run_root: Path, name: str, commit: str) -> Path:
    worktree = run_root / name
    result = run_git(repo, "worktree", "add", "--detach", str(worktree), commit)
    if result.returncode:
        raise ReviewGateError(f"cannot create detached review worktree {name}")
    return worktree


def command_record(argv: Sequence[str]) -> list[str]:
    return [str(item) for item in argv]


def run_streamed(
    *,
    repo: Path,
    argv: Sequence[str],
    log_path: Path,
    environment: Mapping[str, str],
    expected_identity: Mapping[str, Any] | None = None,
    allowed_transient_paths: Iterable[str] = (),
) -> dict[str, Any]:
    started = time.monotonic()
    mutation: list[dict[str, Any]] = []
    stop = threading.Event()
    with log_path.open("xb") as log_handle:
        os.chmod(log_path, 0o600)
        process = subprocess.Popen(
            list(argv),
            cwd=repo,
            env=dict(environment),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            start_new_session=True,
        )

        def watch_repository() -> None:
            if expected_identity is None:
                return
            head_path = Path(
                git_text(
                    repo,
                    "rev-parse",
                    "--path-format=absolute",
                    "--git-path",
                    "HEAD",
                )
            )
            try:
                expected_head_bytes = head_path.read_bytes()
            except OSError as exc:
                mutation.append({"observer_error": type(exc).__name__})
                try:
                    os.killpg(process.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                return
            expected_watch = {
                "head": expected_identity["head"],
                "tree": expected_identity["tree"],
                "detached": expected_identity["detached"],
                "unexpected_unstaged": [],
                "staged": [],
                "untracked": [],
            }
            next_full_check = 0.0
            while not stop.wait(0.10):
                try:
                    if head_path.read_bytes() != expected_head_bytes:
                        observed = {"head_control_file_changed": True}
                    elif time.monotonic() >= next_full_check:
                        observed = repository_watch_identity(
                            repo, allowed_transient_paths
                        )
                        next_full_check = time.monotonic() + 5.0
                    else:
                        continue
                except BaseException as exc:  # diagnostic path must fail closed
                    observed = {"observer_error": type(exc).__name__}
                if observed != expected_watch:
                    mutation.append(observed)
                    try:
                        os.killpg(process.pid, signal.SIGTERM)
                    except ProcessLookupError:
                        pass
                    return

        watcher = threading.Thread(target=watch_repository, daemon=True)
        watcher.start()
        assert process.stdout is not None
        try:
            for block in iter(lambda: process.stdout.read(64 * 1024), b""):
                log_handle.write(block)
                log_handle.flush()
                sys.stdout.buffer.write(block)
                sys.stdout.buffer.flush()
        finally:
            process.stdout.close()
        try:
            exit_status = process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            exit_status = process.wait()
        stop.set()
        watcher.join(timeout=2)
        os.fsync(log_handle.fileno())
    elapsed = time.monotonic() - started
    final_identity = repository_identity(repo)
    if expected_identity is not None and (
        mutation or final_identity != expected_identity
    ):
        raise ReviewGateError(
            "review repository identity changed during command; "
            f"observed={mutation[:1] or [final_identity]}"
        )
    return {
        "argv": command_record(argv),
        "exit_status": exit_status,
        "elapsed_seconds": round(elapsed, 6),
        "log_path": str(log_path),
        "log_bytes": log_path.stat().st_size,
        "log_sha256": sha256_file(log_path),
        "repository_before": dict(expected_identity) if expected_identity else None,
        "repository_after": final_identity,
    }


def smoke_command(python: Path) -> tuple[str, ...]:
    return (str(python), "-I", "-B", "ci/review_smoke.py")


def preflight_commands(repo: Path, python: Path) -> tuple[tuple[str, tuple[str, ...]], ...]:
    return (
        ("review-smoke", (*smoke_command(python), "--quick")),
        (
            "lean-cache",
            (
                str(python), "-I", "-S", "ci/lean_cache.py", "--repo", str(repo),
                "verify",
            ),
        ),
    )


def readiness_commands(repo: Path, python: Path) -> tuple[tuple[str, tuple[str, ...]], ...]:
    return (
        ("review-smoke", smoke_command(python)),
        ("scoped-review-tests", (str(python), "-B", "-m", "unittest", "discover",
                                 "-s", "tests", "-p", "test_scoped_review.py")),
        ("program-strict", ("./foundationctl", "check", "--strict")),
        ("program-views", ("./foundationctl", "render", "--check")),
        (
            "formal-map",
            (
                str(python), "-I", "-B",
                "experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py",
                "--check",
            ),
        ),
        ("research-hypotheses", ("./researchctl", "hypotheses", "--check", "--json")),
        ("research-backlog", ("./researchctl", "backlog", "check", "--json")),
        (
            "living-mind-status",
            (str(python), "experiments/lm_core/render_status.py", "--check"),
        ),
        (
            "research-intake",
            (
                str(python), "-B", "-m", "unittest",
                "experiments.lm_core.tests.test_research_intake",
            ),
        ),
    )


def run_preflight_check(
    repo: Path,
    command: tuple[str, tuple[str, ...]],
    log_directory: Path,
    identity: Mapping[str, Any],
    lease_nonce: str,
) -> dict[str, Any]:
    name, argv = command
    print(f"== Review preflight: {name} ==", flush=True)
    row = run_streamed(
        repo=repo,
        argv=argv,
        log_path=log_directory / f"preflight-{name}.log",
        environment=sanitize_environment({"FOUNDATION_REVIEW_LEASE_NONCE": lease_nonce}),
        expected_identity=identity,
    )
    if row["exit_status"] != 0:
        raise ReviewGateError(f"review preflight failed before the one-shot fuse: {name}")
    return {"name": name, **row}


def _new_readiness_run_root(root: Path, packet_id: str, candidate: str) -> Path:
    path = Path(
        tempfile.mkdtemp(
            prefix=f"{packet_id}.{candidate[:12]}.", dir=root / "readiness-runs"
        )
    )
    os.chmod(path, 0o700)
    return path


def _python_binding(python: Path) -> dict[str, Any]:
    resolved = python.resolve()
    if not resolved.is_file():
        raise ReviewGateError("readiness Python target is absent")
    result = subprocess.run(
        [str(python), "-I", "-B", "-c", "import sys; print(sys.version.split()[0])"],
        capture_output=True,
        text=True,
        check=False,
        env=sanitize_environment(),
    )
    if result.returncode != 0 or not result.stdout.strip():
        raise ReviewGateError("readiness Python identity probe failed")
    return {
        "path": str(python),
        "resolved_path": str(resolved),
        "resolved_sha256": sha256_file(resolved),
        "version": result.stdout.strip(),
    }


def readiness_environment(root: Path, repo: Path, packet_id: str, candidate: str) -> dict[str, str]:
    """Bind owner checks to the worktree protected by the held controller lock."""
    nonce = sha256_bytes(os.urandom(32))
    publish_active_lease(
        root,
        review_id=f"readiness-{packet_id}",
        candidate=candidate,
        run_root=repo,
        nonce=nonce,
    )
    return sanitize_environment({"FOUNDATION_REVIEW_LEASE_NONCE": nonce})


def run_readiness(args: argparse.Namespace) -> int:
    repo = args.repo.resolve()
    if not repo.is_dir() or repo.is_symlink():
        raise ReviewGateError("readiness repository is not a plain directory")
    packet_id = validate_packet_id(args.packet)
    referee_report = concrete_report_path(args.referee_report)
    candidate = resolve_commit(repo, args.candidate)
    candidate_tree = resolve_tree(repo, candidate)
    expected_main = resolve_commit(repo, args.expected_main)
    root = control_root(repo)
    with exclusive_control_lock(root):
        candidate_fuse = root / "fuses-by-candidate" / f"{candidate}.json"
        consumed = candidate_fuse.exists()
        if not consumed:
            for fuse_path in sorted((root / "fuses-by-review").glob("*.json")):
                fuse = read_json(fuse_path)
                if fuse.get("candidate_commit") == candidate:
                    consumed = True
                    break
        if consumed:
            raise ReviewGateError(
                "readiness is immutable after this candidate's review fuse is consumed"
            )
        attempt_root = _new_readiness_run_root(root, packet_id, candidate)
        identity = repository_identity(repo)
        contract, blockers = immutable_readiness_contract(
            repo,
            packet_id=packet_id,
            candidate=candidate,
            candidate_tree=candidate_tree,
            expected_main=expected_main,
            referee_report=referee_report,
            owner_role=args.owner_role,
            full_review=getattr(args, "full", False),
        )
        profile = contract["certification"]["profile"]
        print(f"certification_profile={profile}", flush=True)
        if git_text(repo, "rev-parse", "refs/heads/main") != expected_main:
            blockers.append(
                _blocker("main_moved", "refs/heads/main differs from --expected-main")
            )
        if identity.get("head") != candidate or identity.get("tree") != candidate_tree:
            blockers.append(
                _blocker(
                    "candidate_worktree_mismatch",
                    "readiness must run from the exact candidate commit/tree",
                )
            )
        if identity.get("clean") is not True:
            blockers.append(
                _blocker("candidate_worktree_dirty", "candidate worktree is not clean")
            )

        checks: list[dict[str, Any]] = []
        runtime: dict[str, Any] | None = None
        if not blockers:
            try:
                python = (resolve_cert_python(repo, args.python)
                          if profile in ("full", "living-mind")
                          else Path(os.path.abspath(args.python or sys.executable)))
                runtime = _python_binding(python)
            except ReviewGateError as exc:
                blockers.append(_blocker("python_unavailable", str(exc)))
        if not blockers and runtime is not None:
            environment = readiness_environment(root, repo, packet_id, candidate)
            commands = owner_checks(repo, Path(runtime["path"]), profile)
            for index, (name, argv) in enumerate(commands):
                print(f"== Bundle-owner readiness: {name} ==", flush=True)
                row: dict[str, Any] = {
                    "name": name,
                    "argv": list(argv),
                    "invocation": 1,
                }
                row.update(
                    run_streamed(
                        repo=repo,
                        argv=argv,
                        log_path=attempt_root / f"{index:02d}-{name}.log",
                        environment=environment,
                        expected_identity=identity,
                    )
                )
                checks.append(row)
                if row["exit_status"] != 0:
                    blockers.append(
                        _blocker(
                            "readiness_check_failed",
                            f"readiness check failed: {name}",
                            check=name,
                            exit_status=row["exit_status"],
                            log_sha256=row["log_sha256"],
                        )
                    )
                    for skipped_name, skipped_argv in commands[index + 1 :]:
                        checks.append(
                            {
                                "name": skipped_name,
                                "argv": list(skipped_argv),
                                "invocation": 0,
                                "exit_status": None,
                                "not_run_after_first_red": True,
                            }
                        )
                    break

        checked_at = iso_now()
        controller_source = git_blob(repo, candidate, "ci/review_gate.py")
        if controller_source is None:
            blockers.append(
                _blocker("controller_missing", "candidate lacks ci/review_gate.py")
            )
            controller_sha256 = None
        else:
            controller_sha256 = sha256_bytes(controller_source)
        status_value = "green" if not blockers else "blocked"
        pointer = readiness_path(root, packet_id, candidate)
        record = {
            "schema_version": SCHEMA_VERSION,
            "kind": KIND_READINESS,
            "packet_id": packet_id,
            "candidate": {"commit": candidate, "tree": candidate_tree},
            "expected_main": expected_main,
            "owner_role": args.owner_role,
            "referee_report_path": referee_report,
            "controller": {
                "commit": candidate,
                "source_path": "ci/review_gate.py",
                "source_sha256": controller_sha256,
            },
            "structural_contract": contract,
            "worktree_identity": identity,
            "runtime": runtime,
            "attempt_root": str(attempt_root),
            "checks": checks,
            "blockers": blockers,
            "checked_at": checked_at,
            "status": status_value,
            "review_eligible": status_value == "green",
        }
        payload = stable_json_bytes(record)
        atomic_replace_write(pointer, payload)
        print(f"readiness_receipt={pointer}")
        print(payload.decode("utf-8"), end="")
        return 0 if status_value == "green" else 1


def _validate_green_readiness(
    repo: Path,
    root: Path,
    *,
    packet_id: str,
    candidate: str,
    candidate_tree: str,
    expected_main: str,
    referee_report: str,
    owner_role: str,
) -> tuple[dict[str, Any], dict[str, Any]]:
    path = readiness_path(root, packet_id, candidate)
    if not path.exists() or path.is_symlink():
        raise ReviewGateError("exact green review-readiness receipt is absent")
    record = read_json(path, maximum_bytes=4 * 1024 * 1024)
    payload = path.read_bytes()
    if payload != stable_json_bytes(record):
        raise ReviewGateError("readiness receipt bytes are not exact stable JSON")
    expected_fields = {
        "schema_version", "kind", "packet_id", "candidate", "expected_main",
        "owner_role", "referee_report_path", "controller",
        "structural_contract", "worktree_identity", "runtime", "attempt_root",
        "checks", "blockers", "checked_at", "status", "review_eligible",
    }
    if (
        set(record) != expected_fields
        or record.get("schema_version") != SCHEMA_VERSION
        or record.get("kind") != KIND_READINESS
        or record.get("packet_id") != packet_id
        or record.get("candidate")
        != {"commit": candidate, "tree": candidate_tree}
        or record.get("expected_main") != expected_main
        or record.get("owner_role") != owner_role
        or record.get("referee_report_path") != referee_report
        or record.get("status") != "green"
        or record.get("review_eligible") is not True
        or record.get("blockers") != []
    ):
        raise ReviewGateError("exact green review-readiness receipt is absent")
    controller = record.get("controller", {})
    controller_source = git_blob(repo, candidate, "ci/review_gate.py")
    if (
        controller_source is None
        or controller
        != {
            "commit": candidate,
            "source_path": "ci/review_gate.py",
            "source_sha256": sha256_bytes(controller_source),
        }
    ):
        raise ReviewGateError("readiness controller is not candidate-exact")
    contract, blockers = immutable_readiness_contract(
        repo,
        packet_id=packet_id,
        candidate=candidate,
        candidate_tree=candidate_tree,
        expected_main=expected_main,
        referee_report=referee_report,
        owner_role=owner_role,
        full_review=record["structural_contract"].get("certification", {}).get("requested") is True,
    )
    if blockers or record.get("structural_contract") != contract:
        raise ReviewGateError("readiness structural contract no longer recomputes green")
    worktree = record.get("worktree_identity", {})
    if (
        not isinstance(worktree, dict)
        or worktree.get("head") != candidate
        or worktree.get("tree") != candidate_tree
        or worktree.get("clean") is not True
        or worktree.get("status_sha256") != sha256_bytes(b"")
    ):
        raise ReviewGateError("readiness was not measured on the exact clean candidate")
    runtime = record.get("runtime", {})
    if not isinstance(runtime, dict) or set(runtime) != {
        "path", "resolved_path", "resolved_sha256", "version"
    }:
        raise ReviewGateError("readiness runtime binding is malformed")
    runtime_path = Path(runtime["path"])
    if (
        not runtime_path.is_file()
        or str(runtime_path.resolve()) != runtime["resolved_path"]
        or sha256_file(runtime_path.resolve()) != runtime["resolved_sha256"]
    ):
        raise ReviewGateError("readiness runtime moved after measurement")
    plan = contract["certification"]
    expected_commands = owner_checks(repo, runtime_path, plan["profile"])
    checks = record.get("checks")
    if (
        not isinstance(checks, list)
        or len(checks) != len(expected_commands)
        or [row.get("name") for row in checks if isinstance(row, dict)]
        != [name for name, _ in expected_commands]
    ):
        raise ReviewGateError("readiness check census is incomplete")
    attempt_root = Path(record.get("attempt_root", "")).resolve()
    if not attempt_root.is_dir() or attempt_root.is_symlink():
        raise ReviewGateError("readiness attempt root is absent or symbolic")
    try:
        attempt_root.relative_to((root / "readiness-runs").resolve())
    except ValueError as exc:
        raise ReviewGateError("readiness attempt root escapes local custody") from exc
    for row, (name, argv) in zip(checks, expected_commands, strict=True):
        if (
            not isinstance(row, dict)
            or row.get("name") != name
            or row.get("argv") != list(argv)
            or row.get("invocation") != 1
            or row.get("exit_status") != 0
            or row.get("repository_before") != worktree
            or row.get("repository_after") != worktree
        ):
            raise ReviewGateError(f"readiness check is not exact/green: {name}")
        log_path = Path(row.get("log_path", ""))
        try:
            log_path.resolve().relative_to(attempt_root)
        except ValueError as exc:
            raise ReviewGateError("readiness log escapes its attempt root") from exc
        if (
            not log_path.is_file()
            or log_path.is_symlink()
            or log_path.stat().st_size != row.get("log_bytes")
            or sha256_file(log_path) != row.get("log_sha256")
        ):
            raise ReviewGateError(f"readiness log changed: {name}")
    binding = {
        "packet_id": packet_id,
        "candidate_commit": candidate,
        "candidate_tree": candidate_tree,
        "expected_main": expected_main,
        "owner_role": owner_role,
        "referee_report_path": referee_report,
        "receipt_key": str(path.relative_to(root)),
        "receipt_sha256": sha256_bytes(payload),
    }
    if plan["profile"] != "full":
        binding["certification"] = {**plan, "python": str(runtime_path)}
    return record, binding


def validate_invocation_census(suites: Sequence[Mapping[str, Any]], policy=SUITES) -> None:
    expected = [(name, list(argv)) for name, argv in policy]
    observed = [
        (row.get("name"), row.get("argv"))
        for row in suites
        if isinstance(row, Mapping)
    ]
    if observed != expected:
        raise ReviewGateError("review suite invocation census differs from exactly-once policy")
    if any(row.get("invocation") != 1 for row in suites):
        raise ReviewGateError("a review suite was not invoked exactly once")


def write_attestation(root: Path, review_id: str, value: dict[str, Any]) -> Path:
    validate_invocation_census(value.get("suites", []), required_suites(value.get("readiness", {})))
    path = root / "attestations" / f"{review_id}.json"
    exclusive_write(path, stable_json_bytes(value))
    return path


def _new_run_root(review_id: str, requested: Path | None) -> Path:
    if requested is None:
        path = Path(tempfile.mkdtemp(prefix=f"foundation-review-{review_id}."))
        os.chmod(path, 0o700)
        return path
    if requested.exists() or requested.is_symlink():
        raise ReviewGateError("requested review output root already exists")
    requested.mkdir(mode=0o700, parents=False)
    return requested.resolve()


def run_review(args: argparse.Namespace) -> int:
    repo = args.repo.resolve()
    if not repo.is_dir() or repo.is_symlink():
        raise ReviewGateError("review controller repository is not a plain directory")
    review_id = validate_review_id(args.review_id)
    candidate = resolve_commit(repo, args.candidate)
    candidate_tree = resolve_tree(repo, candidate)
    expected_main = resolve_commit(repo, args.expected_main)
    if git_text(repo, "rev-parse", "refs/heads/main") != expected_main:
        raise ReviewGateError("main moved before review preparation")
    if run_git(repo, "merge-base", "--is-ancestor", expected_main, candidate, check=False).returncode:
        raise ReviewGateError("candidate is not a descendant of expected main")
    if git_text(repo, "rev-parse", "HEAD") != candidate:
        raise ReviewGateError("review controller must run from the exact candidate commit")
    if run_git(
        repo, "status", "--porcelain=v1", "-z", "--untracked-files=all", text=False
    ).stdout:
        raise ReviewGateError("review controller worktree must be clean")
    root = control_root(repo)
    with exclusive_control_lock(root):
        _readiness_record, readiness_binding = _validate_green_readiness(
            repo,
            root,
            packet_id=args.packet,
            candidate=candidate,
            candidate_tree=candidate_tree,
            expected_main=expected_main,
            referee_report=concrete_report_path(args.referee_report),
            owner_role=args.owner_role,
        )
        suites = required_suites(readiness_binding)
        profile = _readiness_record["structural_contract"]["certification"]["profile"]
        source_cache = None
        if profile in ("full", "math"):
            if args.cache_source is None:
                raise ReviewGateError(f"{profile} certification requires --cache-source")
            source_cache = cache_source_path(args.cache_source)
        review_path, candidate_path = fuse_paths(root, review_id, candidate)
        if review_path.exists():
            raise ReviewGateError(f"review gate already consumed: {review_id}")
        if candidate_path.exists():
            raise ReviewGateError(f"candidate already reviewed once: {candidate}")
        run_root = _new_run_root(review_id, args.output_root)
        lease_nonce = sha256_bytes(os.urandom(32))
        publish_active_lease(
            root,
            review_id=review_id,
            candidate=candidate,
            run_root=run_root,
            nonce=lease_nonce,
        )
        logs = run_root / "logs"
        telemetry = run_root / "telemetry-vault"
        logs.mkdir(mode=0o700)
        telemetry.mkdir(mode=0o700)
        positive = create_detached_worktree(repo, run_root, "positive", candidate)
        identity = require_exact_detached_candidate(positive, candidate, candidate_tree)
        python = (resolve_cert_python(positive, args.python) if profile == "full"
                  else Path(_readiness_record["runtime"]["path"]))
        smoke, lean_cache = preflight_commands(positive, python)
        # Preflight occurs before the irreversible review fuse.
        first = (smoke if profile in ("full", "living-mind") else
                 ("diff-check", ("git", "diff", "--check", expected_main, candidate, "--")))
        preflight = [run_preflight_check(positive, first, logs, identity, lease_nonce)]
        cache = None
        if source_cache is not None:
            cache = clone_cache(source_cache, positive)
            identity = require_exact_detached_candidate(positive, candidate, candidate_tree)
            preflight.append(run_preflight_check(positive, lean_cache, logs, identity, lease_nonce))
        # Re-resolve every authority immediately before spending the fuse.
        if git_text(repo, "rev-parse", "refs/heads/main") != expected_main:
            raise ReviewGateError("main moved during review preflight")
        require_exact_detached_candidate(positive, candidate, candidate_tree)
        fuse, fuse_sha256 = consume_review_fuse(
            root,
            review_id=review_id,
            candidate=candidate,
            candidate_tree=candidate_tree,
            expected_main=expected_main,
            readiness=readiness_binding,
            run_root=run_root,
        )
        started_at = iso_now()
        suite_rows: list[dict[str, Any]] = []
        outcome = "red"
        error: str | None = None
        hostile: Path | None = None
        try:
            positive_environment = sanitize_environment(
                {
                    "FOUNDATION_REVIEW_LEASE_NONCE": lease_nonce,
                    "FOUNDATION_TELEMETRY_OUTPUT_DIR": str(telemetry),
                }
            )
            name, argv = suites[0]
            print(f"== Review suite 1/{len(suites)}, single invocation: {name} ==", flush=True)
            suite_entry: dict[str, Any] = {
                "name": name,
                "argv": list(argv),
                "invocation": 1,
                "exit_status": None,
            }
            suite_rows.append(suite_entry)
            suite_entry.update(
                run_streamed(
                    repo=positive,
                    argv=argv,
                    log_path=logs / f"suite-{name}.log",
                    environment=positive_environment,
                    expected_identity=identity,
                    allowed_transient_paths=("generated/registry.yaml",) if profile == "full" else (),
                )
            )
            if suite_entry["exit_status"] != 0:
                raise ReviewGateError(f"single-use review suite failed: {name}")

            if len(suites) > 1:
                hostile = create_detached_worktree(repo, run_root, "hostile", candidate)
                hostile_cache = clone_cache(source_cache, hostile)
                hostile_identity = require_exact_detached_candidate(
                    hostile, candidate, candidate_tree
                )
                if hostile_cache != cache:
                    raise ReviewGateError("positive and hostile cache clone manifests differ")
                hostile_environment = sanitize_environment(
                    {"FOUNDATION_REVIEW_LEASE_NONCE": lease_nonce}
                )
            for suite_index, (name, argv) in enumerate(suites[1:], start=2):
                print(
                    f"== Review suite {suite_index}/{len(suites)}, single invocation: {name} ==",
                    flush=True,
                )
                suite_entry = {
                    "name": name,
                    "argv": list(argv),
                    "invocation": 1,
                    "exit_status": None,
                }
                suite_rows.append(suite_entry)
                suite_entry.update(
                    run_streamed(
                        repo=hostile,
                        argv=argv,
                        log_path=logs / f"suite-{name}.log",
                        environment=hostile_environment,
                        expected_identity=None,
                    )
                )
                # Hostile scripts may mutate only transiently; their final state is exact.
                final_identity = require_exact_detached_candidate(
                    hostile, candidate, candidate_tree
                )
                suite_entry["repository_before"] = hostile_identity
                suite_entry["repository_after"] = final_identity
                if suite_entry["exit_status"] != 0:
                    raise ReviewGateError(f"single-use review suite failed: {name}")
            validate_invocation_census(suite_rows, suites)
            outcome = "green"
        except BaseException as exc:
            error = f"{type(exc).__name__}: {exc}"
            # The census remains explicit even when later suites were never entered.
            entered = {row["name"] for row in suite_rows}
            for name, argv in suites:
                if name not in entered:
                    suite_rows.append(
                        {
                            "name": name,
                            "argv": list(argv),
                            "invocation": 0,
                            "exit_status": None,
                            "not_run_after_first_red": True,
                        }
                    )
        attestation = {
            "schema_version": SCHEMA_VERSION,
            "kind": KIND_ATTESTATION,
            "review_id": review_id,
            "candidate": {"commit": candidate, "tree": candidate_tree},
            "expected_main": expected_main,
            "readiness": readiness_binding,
            "controller": {
                "commit": resolve_commit(repo, "HEAD"),
                "source_path": "ci/review_gate.py",
                "source_sha256": sha256_file(Path(__file__)),
            },
            "fuse": fuse,
            "fuse_sha256": fuse_sha256,
            "started_at": started_at,
            "finished_at": iso_now(),
            "run_root": str(run_root),
            "cache_clone": cache,
            "preflight": preflight,
            "suites": suite_rows,
            "outcome": outcome,
            "cutover_eligible": outcome == "green",
            "error": error,
        }
        if outcome == "green":
            validate_invocation_census(suite_rows, suites)
        attestation_path = root / "attestations" / f"{review_id}.json"
        exclusive_write(attestation_path, stable_json_bytes(attestation))
        print(f"review_attestation={attestation_path}")
        print(f"review_outcome={outcome}")
        if outcome != "green":
            print(error or "review failed", file=sys.stderr)
            return 1
        if not args.keep_worktrees:
            for worktree in (hostile, positive):
                if worktree is not None and worktree.exists():
                    run_git(repo, "worktree", "remove", "--force", str(worktree))
        return 0


def _validate_green_attestation(
    repo: Path, root: Path, review_id: str
) -> dict[str, Any]:
    path = root / "attestations" / f"{review_id}.json"
    attestation = read_json(path, maximum_bytes=4 * 1024 * 1024)
    expected_fields = {
        "schema_version", "kind", "review_id", "candidate", "expected_main",
        "readiness", "controller", "fuse", "fuse_sha256", "started_at", "finished_at",
        "run_root", "cache_clone", "preflight", "suites", "outcome",
        "cutover_eligible", "error",
    }
    if (
        set(attestation) != expected_fields
        or attestation.get("schema_version") != SCHEMA_VERSION
        or attestation.get("kind") != KIND_ATTESTATION
        or attestation.get("review_id") != review_id
        or attestation.get("outcome") != "green"
        or attestation.get("cutover_eligible") is not True
    ):
        raise ReviewGateError("review attestation is not green/cutover-eligible")
    candidate = attestation.get("candidate", {})
    commit = candidate.get("commit")
    tree = candidate.get("tree")
    if (
        not isinstance(commit, str)
        or COMMIT_RE.fullmatch(commit) is None
        or not isinstance(tree, str)
        or COMMIT_RE.fullmatch(tree) is None
        or resolve_commit(repo, commit) != commit
        or resolve_tree(repo, commit) != tree
    ):
        raise ReviewGateError("attested candidate identity is invalid")
    readiness = attestation.get("readiness", {})
    if not isinstance(readiness, dict):
        raise ReviewGateError("attested readiness binding is malformed")
    try:
        _readiness_record, recomputed_readiness = _validate_green_readiness(
            repo,
            root,
            packet_id=readiness.get("packet_id", ""),
            candidate=commit,
            candidate_tree=tree,
            expected_main=attestation.get("expected_main", ""),
            referee_report=readiness.get("referee_report_path", ""),
            owner_role=readiness.get("owner_role", ""),
        )
    except (TypeError, ReviewGateError) as exc:
        raise ReviewGateError("attested readiness receipt is invalid") from exc
    if readiness != recomputed_readiness:
        raise ReviewGateError("attested readiness binding differs from its receipt")
    controller = attestation.get("controller", {})
    controller_path = controller.get("source_path")
    controller_source = run_git(
        repo,
        "show",
        f"{commit}:ci/review_gate.py",
        text=False,
        check=False,
    )
    if (
        controller.get("commit") != commit
        or controller_path != "ci/review_gate.py"
        or controller_source.returncode != 0
        or controller.get("source_sha256") != sha256_bytes(controller_source.stdout)
    ):
        raise ReviewGateError("attested controller source is not candidate-exact")
    profile = readiness.get("certification", {}).get("profile", "full")
    preflight_names = {
        "full": PREFLIGHT_NAMES, "math": ("diff-check", "lean-cache"),
        "documentation": ("diff-check",), "organization": ("diff-check",),
        "living-mind": ("review-smoke",),
    }[profile]
    preflight = attestation.get("preflight")
    if (
        not isinstance(preflight, list)
        or [row.get("name") for row in preflight if isinstance(row, dict)]
        != list(preflight_names)
        or any(row.get("exit_status") != 0 for row in preflight)
    ):
        raise ReviewGateError("attested cheap preflight is incomplete or non-green")
    cache = attestation.get("cache_clone", {})
    if profile not in ("full", "math"):
        if cache is not None:
            raise ReviewGateError("unexpected cache for scoped certification")
    elif (
        not isinstance(cache, dict)
        or cache.get("all_regular_inodes_distinct") is not True
        or cache.get("all_bytes_and_symlink_targets_equal") is not True
        or not isinstance(cache.get("canonical_manifest_sha256"), str)
        or re.fullmatch(r"[0-9a-f]{64}", cache["canonical_manifest_sha256"]) is None
    ):
        raise ReviewGateError("attested cache clone is non-green")
    validate_invocation_census(attestation.get("suites", []), required_suites(readiness))
    if any(row.get("exit_status") != 0 for row in attestation["suites"]):
        raise ReviewGateError("attested suite outcome is non-green")
    run_root = Path(attestation.get("run_root", "")).resolve()
    if not run_root.is_dir() or run_root.is_symlink():
        raise ReviewGateError("attested run root is absent or symbolic")
    for row in attestation["suites"]:
        log_path = Path(row.get("log_path", ""))
        try:
            log_path.resolve().relative_to(run_root)
        except ValueError as exc:
            raise ReviewGateError("attested suite log escapes the run root") from exc
        if (
            not log_path.is_file()
            or log_path.is_symlink()
            or log_path.stat().st_size != row.get("log_bytes")
            or sha256_file(log_path) != row.get("log_sha256")
        ):
            raise ReviewGateError(f"attested suite log changed: {row.get('name')}")
    fuse = attestation.get("fuse", {})
    expected_fuse_fields = {
        "schema_version", "kind", "review_id", "candidate_commit",
        "candidate_tree", "expected_main", "readiness", "run_root", "consumed_at",
        "controller_pid", "suite_policy", "retry_authorized",
    }
    if (
        set(fuse) != expected_fuse_fields
        or fuse.get("schema_version") != SCHEMA_VERSION
        or fuse.get("kind") != KIND_FUSE
        or fuse.get("review_id") != review_id
        or fuse.get("candidate_commit") != commit
        or fuse.get("candidate_tree") != tree
        or fuse.get("expected_main") != attestation.get("expected_main")
        or fuse.get("readiness") != readiness
        or fuse.get("run_root") != attestation.get("run_root")
        or fuse.get("suite_policy")
        != [
            {"name": name, "argv": list(argv), "maximum_invocations": 1}
            for name, argv in required_suites(readiness)
        ]
        or fuse.get("retry_authorized") is not False
    ):
        raise ReviewGateError("review fuse binding is malformed")
    review_fuse, candidate_fuse = fuse_paths(root, review_id, commit)
    for fuse_path in (review_fuse, candidate_fuse):
        fuse_bytes = stable_json_bytes(read_json(fuse_path))
        if (
            fuse_bytes != stable_json_bytes(fuse)
            or sha256_bytes(fuse_bytes) != attestation.get("fuse_sha256")
        ):
            raise ReviewGateError("review fuse differs from attestation")
    return attestation


def cutover_review(args: argparse.Namespace) -> int:
    repo = args.repo.resolve()
    review_id = validate_review_id(args.review_id)
    root = control_root(repo)
    main_worktree = args.main_worktree.resolve()
    with exclusive_control_lock(root):
        cutover_path = root / "cutovers" / f"{review_id}.json"
        if cutover_path.exists():
            raise ReviewGateError(f"review cutover already consumed: {review_id}")
        attestation = _validate_green_attestation(repo, root, review_id)
        candidate = attestation["candidate"]["commit"]
        candidate_tree = attestation["candidate"]["tree"]
        expected_main = attestation["expected_main"]
        if not main_worktree.is_dir() or main_worktree.is_symlink():
            raise ReviewGateError("main worktree is not a plain directory")
        if git_text(repo, "rev-parse", "refs/heads/main") != expected_main:
            raise ReviewGateError("main moved after review; cutover refused")
        if git_text(main_worktree, "symbolic-ref", "--quiet", "HEAD") != "refs/heads/main":
            raise ReviewGateError("cutover worktree is not attached to main")
        if git_text(main_worktree, "rev-parse", "HEAD") != expected_main:
            raise ReviewGateError("cutover worktree HEAD differs from expected main")
        if run_git(
            main_worktree,
            "status",
            "--porcelain=v1",
            "-z",
            "--untracked-files=all",
            text=False,
        ).stdout:
            raise ReviewGateError("cutover worktree is dirty")
        if run_git(
            repo, "merge-base", "--is-ancestor", expected_main, candidate, check=False
        ).returncode:
            raise ReviewGateError("attested candidate is no longer a main descendant")
        git_text(main_worktree, "switch", "--detach", expected_main)
        try:
            run_git(repo, "update-ref", "refs/heads/main", candidate, expected_main)
            git_text(main_worktree, "switch", "main")
        except BaseException:
            if git_text(repo, "rev-parse", "refs/heads/main", check=False) == candidate:
                run_git(repo, "update-ref", "refs/heads/main", expected_main, candidate)
            git_text(main_worktree, "switch", "main", check=False)
            raise
        if (
            git_text(main_worktree, "rev-parse", "HEAD") != candidate
            or git_text(main_worktree, "rev-parse", "HEAD^{tree}") != candidate_tree
            or run_git(
                main_worktree,
                "status",
                "--porcelain=v1",
                "-z",
                "--untracked-files=all",
                text=False,
            ).stdout
        ):
            raise ReviewGateError("post-cutover main identity is not exact and clean")
        record = {
            "schema_version": SCHEMA_VERSION,
            "kind": KIND_CUTOVER,
            "review_id": review_id,
            "expected_main": expected_main,
            "new_main": candidate,
            "new_tree": candidate_tree,
            "packet_id": attestation["readiness"]["packet_id"],
            "readiness_sha256": attestation["readiness"]["receipt_sha256"],
            "cutover_at": iso_now(),
            "attestation_sha256": sha256_file(root / "attestations" / f"{review_id}.json"),
            "profile": attestation["readiness"].get("certification", {}).get("profile", "full"),
            "suite_invocations": {row["name"]: row["invocation"] for row in attestation["suites"]},
        }
        exclusive_write(cutover_path, stable_json_bytes(record))
        print(f"MAIN CUTOVER PASS: {expected_main} -> {candidate}")
        return 0


def status_review(args: argparse.Namespace) -> int:
    repo = args.repo.resolve()
    review_id = validate_review_id(args.review_id)
    root = control_root(repo)
    rows: dict[str, Any] = {"review_id": review_id}
    for label, path in (
        ("fuse", root / "fuses-by-review" / f"{review_id}.json"),
        ("attestation", root / "attestations" / f"{review_id}.json"),
        ("cutover", root / "cutovers" / f"{review_id}.json"),
    ):
        rows[label] = read_json(path) if path.exists() else None
    print(stable_json_bytes(rows).decode("utf-8"), end="")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="foundation-review-gate")
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    commands = parser.add_subparsers(dest="command", required=True)
    readiness = commands.add_parser(
        "readiness", help="measure repeatable bundle-owner review readiness"
    )
    readiness.add_argument("--packet", required=True)
    readiness.add_argument("--candidate", required=True)
    readiness.add_argument("--expected-main", required=True)
    readiness.add_argument("--referee-report", required=True)
    readiness.add_argument("--owner-role", default="author")
    readiness.add_argument("--python", type=Path)
    readiness.add_argument("--full", action="store_true", help="Require full release certification")
    readiness.set_defaults(func=run_readiness)
    run = commands.add_parser("run", help="run one fused detached review transaction")
    run.add_argument("--review-id", required=True)
    run.add_argument("--packet", required=True)
    run.add_argument("--candidate", required=True)
    run.add_argument("--expected-main", required=True)
    run.add_argument("--referee-report", required=True)
    run.add_argument("--owner-role", default="author")
    run.add_argument("--cache-source", type=Path, help="Required for math and full certification")
    run.add_argument("--python", type=Path)
    run.add_argument("--output-root", type=Path)
    run.add_argument("--keep-worktrees", action="store_true")
    run.set_defaults(func=run_review)
    cutover = commands.add_parser("cutover", help="CAS-cut over one green review")
    cutover.add_argument("--review-id", required=True)
    cutover.add_argument("--main-worktree", type=Path, required=True)
    cutover.set_defaults(func=cutover_review)
    status = commands.add_parser("status", help="show local fused review state")
    status.add_argument("--review-id", required=True)
    status.set_defaults(func=status_review)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.func(args))
    except ReviewGateError as exc:
        print(f"REVIEW GATE ERROR: {exc}", file=sys.stderr)
        return 86
    except KeyboardInterrupt:
        print("review gate interrupted; fuse remains consumed if certification began", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
