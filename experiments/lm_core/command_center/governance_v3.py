"""Living Mind governance v3: one-file, per-Work closure transactions.

This module is intentionally narrow.  It does not project repository history,
walk refs, inspect sessions, or call the v2 authority machinery.  A closure is
constructed from typed inputs, signed by distinct role keys, checked in memory,
and published by one atomic file replacement.  Git may transport that file;
Git is not an input to its validity.

Phase 1 issues bearer capabilities but does not consume them.  The pure
``preflight_capability`` check therefore cannot burn an attempt.  A later broker
will own the issued -> reserved -> spent state transition at process entry.
"""

from __future__ import annotations

import argparse
import base64
from dataclasses import dataclass
import datetime as dt
import fcntl
import os
from pathlib import Path, PurePosixPath
import re
import secrets
import stat
import subprocess
import sys
import tempfile
from typing import Any, Mapping, Sequence

from experiments.lm_core.command_center import work_objects as _canonical


SCHEMA_VERSION = 3
DOMAIN = "foundation-governance-v3"
SSHSIG_NAMESPACE = DOMAIN
STORE_RELATIVE = PurePosixPath("program/living_mind/governance_v3/works")
LOCK_RELATIVE = PurePosixPath(".foundation/governance_v3/locks")
MAX_MANIFEST_BYTES = 1_048_576
WORK_ID_RE = re.compile(r"^lmw3-[0-9a-f]{32}$")
ACTOR_RE = re.compile(r"^[A-Za-z][A-Za-z0-9._-]{2,63}$")
LABEL_RE = re.compile(r"^[a-z][a-z0-9_-]{0,63}$")
OPERATION_RE = re.compile(r"^[a-z][a-z0-9._-]{2,63}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
TIME_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$")
PUBLIC_KEY_RE = re.compile(r"^ssh-ed25519 [A-Za-z0-9+/]+={0,2}$")
LANE_ROLES = {
    "engineering": ("author", "engineering_reviewer", "decision_maker"),
    "scientific": (
        "author",
        "prereg_reviewer",
        "result_reviewer",
        "software_reviewer",
        "decision_maker",
    ),
}
SCIENTIFIC_EVIDENCE = frozenset({"preregistration", "result", "software_test"})
AUDIT_KINDS = ("handoffs", "notes", "reports", "sessions")


class GovernanceV3Error(ValueError):
    """A malformed, unauthenticated, or conflicting v3 transaction."""


@dataclass(frozen=True)
class SignerInput:
    """One role principal and its local Ed25519 private key."""

    actor_id: str
    private_key: Path


@dataclass(frozen=True)
class CloseResult:
    work_id: str
    generation: int
    closure_sha256: str
    path: Path
    capability_token: str | None
    manifest: Mapping[str, Any]


def stable_json_bytes(value: Any) -> bytes:
    """Use the existing Foundation canonical byte grammar, not a v3 variant."""

    try:
        return _canonical.stable_json_bytes(value)
    except _canonical.WorkObjectError as exc:
        raise GovernanceV3Error(str(exc)) from exc


def sha256_bytes(value: bytes) -> str:
    return _canonical.sha256_bytes(value)


def _digest(value: Any) -> str:
    return sha256_bytes(stable_json_bytes(value))


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )


def _require_exact_keys(value: Mapping[str, Any], expected: set[str], where: str) -> None:
    found = set(value)
    if found != expected:
        missing = sorted(expected - found)
        extra = sorted(found - expected)
        raise GovernanceV3Error(
            f"{where} has wrong fields (missing={missing}, extra={extra})"
        )


def _require_string(value: Any, where: str, *, maximum: int = 8192) -> str:
    if not isinstance(value, str) or not value or len(value) > maximum:
        raise GovernanceV3Error(f"{where} must be a nonempty string <= {maximum} chars")
    if "\x00" in value or "\r" in value:
        raise GovernanceV3Error(f"{where} contains a forbidden control character")
    return value


def _safe_relative_path(raw: str, where: str) -> str:
    value = _require_string(raw, where, maximum=512)
    path = PurePosixPath(value)
    if (
        path.is_absolute()
        or value != path.as_posix()
        or any(part in {"", ".", ".."} for part in path.parts)
        or "\\" in value
        or "\n" in value
    ):
        raise GovernanceV3Error(f"{where} is not a canonical repository-relative path")
    return value


def _sorted_unique_strings(values: Sequence[str], where: str) -> list[str]:
    normalized = [_require_string(value, where) for value in values]
    if len(normalized) != len(set(normalized)):
        raise GovernanceV3Error(f"{where} contains duplicates")
    return sorted(normalized)


def _safe_work_id(work_id: str | None) -> str:
    value = work_id or f"lmw3-{secrets.token_hex(16)}"
    if not WORK_ID_RE.fullmatch(value):
        raise GovernanceV3Error("work_id must match lmw3- plus 32 lowercase hex digits")
    return value


def _safe_store_path(root: Path, work_id: str) -> Path:
    return root / STORE_RELATIVE / f"{work_id}.json"


def _ensure_real_directory(root: Path, relative: PurePosixPath) -> Path:
    """Create a repository-local directory chain without accepting symlinks."""

    current = root
    for part in relative.parts:
        current = current / part
        try:
            metadata = current.lstat()
        except FileNotFoundError:
            try:
                current.mkdir(mode=0o755)
            except FileExistsError:
                metadata = current.lstat()
            else:
                metadata = current.lstat()
        if stat.S_ISLNK(metadata.st_mode) or not stat.S_ISDIR(metadata.st_mode):
            raise GovernanceV3Error(f"directory path component is not a real directory: {current}")
    return current


def _reject_symlink_components(root: Path, relative: PurePosixPath) -> None:
    current = root
    for part in relative.parts:
        current = current / part
        metadata = current.lstat()
        if stat.S_ISLNK(metadata.st_mode):
            raise GovernanceV3Error(f"path traverses a symlink: {current}")


def _read_regular_no_follow(path: Path, *, maximum: int) -> bytes:
    flags = os.O_RDONLY | getattr(os, "O_CLOEXEC", 0) | getattr(os, "O_NOFOLLOW", 0)
    try:
        handle = os.open(path, flags)
    except FileNotFoundError:
        raise
    except OSError as exc:
        raise GovernanceV3Error(f"cannot open {path}: {exc}") from exc
    try:
        before = os.fstat(handle)
        if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1:
            raise GovernanceV3Error(f"{path} is not a single-link regular file")
        if before.st_size > maximum:
            raise GovernanceV3Error(f"{path} exceeds {maximum} bytes")
        chunks: list[bytes] = []
        remaining = maximum + 1
        while remaining:
            chunk = os.read(handle, min(131_072, remaining))
            if not chunk:
                break
            chunks.append(chunk)
            remaining -= len(chunk)
        raw = b"".join(chunks)
        after = os.fstat(handle)
        if len(raw) > maximum:
            raise GovernanceV3Error(f"{path} exceeds {maximum} bytes")
        if (
            before.st_dev,
            before.st_ino,
            before.st_size,
            before.st_mtime_ns,
            before.st_ctime_ns,
        ) != (
            after.st_dev,
            after.st_ino,
            after.st_size,
            after.st_mtime_ns,
            after.st_ctime_ns,
        ):
            raise GovernanceV3Error(f"{path} changed while it was read")
        return raw
    finally:
        os.close(handle)


def _parse_stable_json(raw: bytes, where: str) -> Any:
    try:
        return _canonical.parse_json_bytes(raw, require_stable=True)
    except _canonical.WorkObjectError as exc:
        raise GovernanceV3Error(f"{where}: {exc}") from exc


def _evidence_record(root: Path, raw: str) -> dict[str, Any]:
    try:
        label, relative_raw = raw.split("=", 1)
    except ValueError as exc:
        raise GovernanceV3Error("evidence must be LABEL=REPOSITORY_PATH") from exc
    if not LABEL_RE.fullmatch(label):
        raise GovernanceV3Error(f"invalid evidence label: {label!r}")
    relative = _safe_relative_path(relative_raw, "evidence path")
    path = root / relative
    _reject_symlink_components(root, PurePosixPath(relative))
    raw_bytes = _read_regular_no_follow(path, maximum=64 * 1024 * 1024)
    return {
        "bytes": len(raw_bytes),
        "label": label,
        "path": relative,
        "sha256": sha256_bytes(raw_bytes),
    }


def _public_key_for_private(key_path: Path) -> tuple[str, str]:
    try:
        result = subprocess.run(
            ["ssh-keygen", "-y", "-f", str(key_path)],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            timeout=10,
            env={**os.environ, "SSH_ASKPASS": "/usr/bin/false", "SSH_ASKPASS_REQUIRE": "force"},
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise GovernanceV3Error(f"cannot derive public key from {key_path}: {exc}") from exc
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", "replace").strip()
        raise GovernanceV3Error(f"cannot derive public key from {key_path}: {detail}")
    fields = result.stdout.decode("ascii", "strict").strip().split()
    if len(fields) < 2 or fields[0] != "ssh-ed25519":
        raise GovernanceV3Error(f"{key_path} is not an Ed25519 SSH private key")
    public_key = f"{fields[0]} {fields[1]}"
    return public_key, sha256_bytes((public_key + "\n").encode("ascii"))


def _signature_statement(
    *, core_sha256: str, work_id: str, generation: int, lane: str,
    role: str, actor_id: str,
) -> bytes:
    return stable_json_bytes({
        "actor_id": actor_id,
        "domain": DOMAIN,
        "generation": generation,
        "lane": lane,
        "role": role,
        "signed_core_sha256": core_sha256,
        "work_id": work_id,
    })


def _sign_statement(key_path: Path, statement: bytes) -> str:
    with tempfile.TemporaryDirectory(prefix="foundation-gov-v3-sign-") as directory:
        statement_path = Path(directory) / "statement.json"
        statement_path.write_bytes(statement)
        try:
            result = subprocess.run(
                [
                    "ssh-keygen", "-Y", "sign", "-f", str(key_path),
                    "-n", SSHSIG_NAMESPACE, str(statement_path),
                ],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
                timeout=10,
                env={
                    **os.environ,
                    "SSH_ASKPASS": "/usr/bin/false",
                    "SSH_ASKPASS_REQUIRE": "force",
                },
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise GovernanceV3Error(f"cannot sign closure: {exc}") from exc
        if result.returncode != 0:
            detail = result.stderr.decode("utf-8", "replace").strip()
            raise GovernanceV3Error(f"cannot sign closure: {detail}")
        signature_path = Path(f"{statement_path}.sig")
        try:
            signature = signature_path.read_bytes()
        except OSError as exc:
            raise GovernanceV3Error("ssh-keygen did not produce an SSHSIG") from exc
    return base64.b64encode(signature).decode("ascii")


def _verify_attestation(attestation: Mapping[str, Any], statement: bytes) -> None:
    actor = str(attestation["actor_id"])
    public_key = str(attestation["public_key"])
    encoded_signature = str(attestation["signature_b64"])
    if len(encoded_signature) > 16_384:
        raise GovernanceV3Error("attestation signature_b64 is too large")
    try:
        signature = base64.b64decode(
            encoded_signature, validate=True
        )
    except (ValueError, TypeError) as exc:
        raise GovernanceV3Error("attestation signature_b64 is not strict base64") from exc
    with tempfile.TemporaryDirectory(prefix="foundation-gov-v3-verify-") as directory:
        allowed = Path(directory) / "allowed_signers"
        signature_path = Path(directory) / "statement.sig"
        allowed.write_text(f"{actor} {public_key}\n", encoding="ascii")
        signature_path.write_bytes(signature)
        try:
            result = subprocess.run(
                [
                    "ssh-keygen", "-Y", "verify", "-f", str(allowed),
                    "-I", actor, "-n", SSHSIG_NAMESPACE,
                    "-s", str(signature_path),
                ],
                input=statement,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
                timeout=10,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise GovernanceV3Error(f"cannot verify role signature: {exc}") from exc
    if result.returncode != 0:
        raise GovernanceV3Error(f"invalid SSHSIG for {attestation['role']}:{actor}")


def _build_attestations(
    signers: Mapping[str, SignerInput], *, core: Mapping[str, Any], lane: str,
) -> list[dict[str, Any]]:
    required = set(LANE_ROLES[lane])
    if set(signers) != required:
        raise GovernanceV3Error(
            f"{lane} lane requires exactly these roles: {sorted(required)}"
        )
    actors: set[str] = set()
    fingerprints: set[str] = set()
    public_rows: dict[str, tuple[str, str, str, Path]] = {}
    for role, signer in signers.items():
        if not ACTOR_RE.fullmatch(signer.actor_id):
            raise GovernanceV3Error(f"invalid actor_id for {role}: {signer.actor_id!r}")
        public_key, fingerprint = _public_key_for_private(signer.private_key)
        if signer.actor_id in actors:
            raise GovernanceV3Error("one actor cannot occupy two closure roles")
        if fingerprint in fingerprints:
            raise GovernanceV3Error("one signing key cannot occupy two closure roles")
        actors.add(signer.actor_id)
        fingerprints.add(fingerprint)
        public_rows[role] = (signer.actor_id, public_key, fingerprint, signer.private_key)
    core_sha256 = _digest(core)
    rows: list[dict[str, Any]] = []
    for role in sorted(required):
        actor, public_key, fingerprint, private_key = public_rows[role]
        statement = _signature_statement(
            core_sha256=core_sha256,
            work_id=str(core["work_id"]),
            generation=int(core["generation"]),
            lane=lane,
            role=role,
            actor_id=actor,
        )
        rows.append({
            "actor_id": actor,
            "key_sha256": fingerprint,
            "public_key": public_key,
            "role": role,
            "signature_b64": _sign_statement(private_key, statement),
            "statement_sha256": sha256_bytes(statement),
        })
    return rows


def _build_capability(
    *, work_id: str, generation: int, operation: str, paths: Sequence[str],
    issued_at: str, outcome: str,
) -> tuple[dict[str, Any] | None, str | None]:
    if outcome == "declined":
        return None, None
    if not OPERATION_RE.fullmatch(operation):
        raise GovernanceV3Error("capability operation has an invalid shape")
    scope = sorted({_safe_relative_path(value, "capability path") for value in paths})
    if not scope:
        raise GovernanceV3Error("accepted closure requires at least one capability path")
    token_id = f"cap3-{secrets.token_hex(16)}"
    token = f"{token_id}.{secrets.token_urlsafe(32)}"
    return ({
        "generation": generation,
        "issued_at": issued_at,
        "max_uses": 1,
        "operation": operation,
        "paths": scope,
        "state": "issued",
        "token_id": token_id,
        "token_sha256": sha256_bytes(token.encode("utf-8")),
        "uses": 0,
        "work_id": work_id,
    }, token)


def _validate_path_list(value: Any, where: str) -> list[str]:
    if not isinstance(value, list):
        raise GovernanceV3Error(f"{where} must be an array")
    normalized = [_safe_relative_path(row, where) for row in value]
    if normalized != sorted(set(normalized)):
        raise GovernanceV3Error(f"{where} must be sorted and unique")
    return normalized


def validate_manifest(manifest: Any) -> dict[str, Any]:
    """Validate one self-contained Work closure without repository/global reads."""

    if not isinstance(manifest, dict):
        raise GovernanceV3Error("closure manifest must be an object")
    _require_exact_keys(
        manifest,
        {
            "attestations", "audit", "closure_sha256", "index", "object_type",
            "schema_version", "signed_core", "signed_core_sha256",
        },
        "manifest",
    )
    if manifest["schema_version"] != SCHEMA_VERSION or manifest["object_type"] != "work_closure":
        raise GovernanceV3Error("manifest is not a governance v3 work_closure")
    closure_sha = manifest["closure_sha256"]
    if not isinstance(closure_sha, str) or not SHA256_RE.fullmatch(closure_sha):
        raise GovernanceV3Error("closure_sha256 has an invalid shape")
    preimage = dict(manifest)
    del preimage["closure_sha256"]
    if closure_sha != _digest(preimage):
        raise GovernanceV3Error("closure_sha256 mismatch")

    core = manifest["signed_core"]
    if not isinstance(core, dict):
        raise GovernanceV3Error("signed_core must be an object")
    _require_exact_keys(
        core,
        {
            "capability", "generation", "issued_at", "lane",
            "previous_closure_sha256", "transaction", "work_id",
        },
        "signed_core",
    )
    work_id = core["work_id"]
    if not isinstance(work_id, str) or not WORK_ID_RE.fullmatch(work_id):
        raise GovernanceV3Error("signed_core.work_id has an invalid shape")
    generation = core["generation"]
    if not isinstance(generation, int) or isinstance(generation, bool) or generation < 1:
        raise GovernanceV3Error("generation must be a positive integer")
    lane = core["lane"]
    if lane not in LANE_ROLES:
        raise GovernanceV3Error("lane must be engineering or scientific")
    if not isinstance(core["issued_at"], str) or not TIME_RE.fullmatch(core["issued_at"]):
        raise GovernanceV3Error("issued_at must be canonical UTC seconds")
    try:
        dt.datetime.strptime(core["issued_at"], "%Y-%m-%dT%H:%M:%SZ")
    except ValueError as exc:
        raise GovernanceV3Error("issued_at is not a real UTC date/time") from exc
    previous = core["previous_closure_sha256"]
    if generation == 1:
        if previous is not None:
            raise GovernanceV3Error("generation 1 cannot name a predecessor")
    elif not isinstance(previous, str) or not SHA256_RE.fullmatch(previous):
        raise GovernanceV3Error("successor generation requires previous_closure_sha256")
    if manifest["signed_core_sha256"] != _digest(core):
        raise GovernanceV3Error("signed_core_sha256 mismatch")

    index = manifest["index"]
    if not isinstance(index, dict):
        raise GovernanceV3Error("index must be an object")
    _require_exact_keys(
        index,
        {"generation", "previous_closure_sha256", "signed_core_sha256", "work_id"},
        "index",
    )
    if index != {
        "generation": generation,
        "previous_closure_sha256": previous,
        "signed_core_sha256": manifest["signed_core_sha256"],
        "work_id": work_id,
    }:
        raise GovernanceV3Error("per-Work index does not match its signed closure")

    transaction = core["transaction"]
    if not isinstance(transaction, dict):
        raise GovernanceV3Error("transaction must be an object")
    _require_exact_keys(transaction, {"candidate", "decision", "reviews"}, "transaction")
    candidate = transaction["candidate"]
    if not isinstance(candidate, dict):
        raise GovernanceV3Error("candidate must be an object")
    _require_exact_keys(
        candidate,
        {"affected_paths", "author_actor_id", "evidence", "summary", "title"},
        "candidate",
    )
    _require_string(candidate["title"], "candidate.title", maximum=256)
    _require_string(candidate["summary"], "candidate.summary", maximum=8192)
    if not ACTOR_RE.fullmatch(str(candidate["author_actor_id"])):
        raise GovernanceV3Error("candidate author_actor_id has an invalid shape")
    if not _validate_path_list(candidate["affected_paths"], "candidate.affected_paths"):
        raise GovernanceV3Error("candidate requires at least one affected path")
    evidence = candidate["evidence"]
    if not isinstance(evidence, list) or not evidence:
        raise GovernanceV3Error("candidate requires evidence")
    evidence_keys: list[tuple[str, str]] = []
    for number, row in enumerate(evidence):
        if not isinstance(row, dict):
            raise GovernanceV3Error(f"evidence[{number}] must be an object")
        _require_exact_keys(row, {"bytes", "label", "path", "sha256"}, f"evidence[{number}]")
        if not LABEL_RE.fullmatch(str(row["label"])):
            raise GovernanceV3Error(f"evidence[{number}].label is invalid")
        _safe_relative_path(row["path"], f"evidence[{number}].path")
        if not isinstance(row["bytes"], int) or isinstance(row["bytes"], bool) or row["bytes"] < 0:
            raise GovernanceV3Error(f"evidence[{number}].bytes is invalid")
        if not isinstance(row["sha256"], str) or not SHA256_RE.fullmatch(row["sha256"]):
            raise GovernanceV3Error(f"evidence[{number}].sha256 is invalid")
        evidence_keys.append((row["label"], row["path"]))
    if evidence_keys != sorted(set(evidence_keys)):
        raise GovernanceV3Error("evidence must be sorted and unique by label/path")
    if lane == "scientific":
        labels = {str(row["label"]) for row in evidence}
        missing = sorted(SCIENTIFIC_EVIDENCE - labels)
        if missing:
            raise GovernanceV3Error(f"scientific closure lacks evidence labels: {missing}")

    reviews = transaction["reviews"]
    required_review_roles = sorted(set(LANE_ROLES[lane]) - {"author", "decision_maker"})
    if not isinstance(reviews, list):
        raise GovernanceV3Error("reviews must be an array")
    found_review_roles: list[str] = []
    for number, row in enumerate(reviews):
        if not isinstance(row, dict):
            raise GovernanceV3Error(f"reviews[{number}] must be an object")
        _require_exact_keys(row, {"actor_id", "role", "verdict"}, f"reviews[{number}]")
        if not ACTOR_RE.fullmatch(str(row["actor_id"])) or row["verdict"] != "PASS":
            raise GovernanceV3Error(f"reviews[{number}] is malformed or non-PASS")
        found_review_roles.append(str(row["role"]))
    if found_review_roles != required_review_roles:
        raise GovernanceV3Error("transaction does not contain the lane's exact reviews")

    decision = transaction["decision"]
    if not isinstance(decision, dict):
        raise GovernanceV3Error("decision must be an object")
    _require_exact_keys(
        decision,
        {"conclusion", "credit", "decision_maker_actor_id", "outcome"},
        "decision",
    )
    _require_string(decision["conclusion"], "decision.conclusion")
    if not ACTOR_RE.fullmatch(str(decision["decision_maker_actor_id"])):
        raise GovernanceV3Error("decision_maker_actor_id has an invalid shape")
    if decision["outcome"] not in {"accepted", "declined"}:
        raise GovernanceV3Error("decision outcome must be accepted or declined")
    if lane == "engineering" and decision["credit"] != "not_applicable":
        raise GovernanceV3Error("engineering decisions cannot assign scientific credit")
    if lane == "scientific" and decision["credit"] not in {"granted", "denied"}:
        raise GovernanceV3Error("scientific decisions must explicitly grant or deny credit")

    capability = core["capability"]
    if decision["outcome"] == "declined":
        if capability is not None:
            raise GovernanceV3Error("declined closure cannot issue a capability")
    else:
        if not isinstance(capability, dict):
            raise GovernanceV3Error("accepted closure must issue a capability")
        _require_exact_keys(
            capability,
            {
                "generation", "issued_at", "max_uses", "operation", "paths",
                "state", "token_id", "token_sha256", "uses", "work_id",
            },
            "capability",
        )
        if (
            capability["work_id"] != work_id
            or capability["issued_at"] != core["issued_at"]
            or capability["state"] != "issued"
        ):
            raise GovernanceV3Error("capability is not a fresh single-use issuance")
        for field, expected in (("generation", generation), ("max_uses", 1), ("uses", 0)):
            value = capability[field]
            if not isinstance(value, int) or isinstance(value, bool) or value != expected:
                raise GovernanceV3Error("capability is not a fresh single-use issuance")
        if not OPERATION_RE.fullmatch(str(capability["operation"])):
            raise GovernanceV3Error("capability operation is invalid")
        if not re.fullmatch(r"cap3-[0-9a-f]{32}", str(capability["token_id"])):
            raise GovernanceV3Error("capability token_id is invalid")
        if not isinstance(capability["token_sha256"], str) or not SHA256_RE.fullmatch(capability["token_sha256"]):
            raise GovernanceV3Error("capability token_sha256 is invalid")
        if not _validate_path_list(capability["paths"], "capability.paths"):
            raise GovernanceV3Error("capability paths cannot be empty")

    audit = manifest["audit"]
    if not isinstance(audit, dict):
        raise GovernanceV3Error("audit must be an object")
    _require_exact_keys(audit, set(AUDIT_KINDS), "audit")
    for kind in AUDIT_KINDS:
        values = audit[kind]
        if not isinstance(values, list):
            raise GovernanceV3Error(f"audit.{kind} must be an array")
        for value in values:
            _require_string(value, f"audit.{kind}", maximum=1024)
        if values != sorted(set(values)):
            raise GovernanceV3Error(f"audit.{kind} must be sorted and unique")

    attestations = manifest["attestations"]
    if not isinstance(attestations, list):
        raise GovernanceV3Error("attestations must be an array")
    required_roles = sorted(LANE_ROLES[lane])
    found_roles: list[str] = []
    actors: set[str] = set()
    fingerprints: set[str] = set()
    by_role: dict[str, Mapping[str, Any]] = {}
    for number, row in enumerate(attestations):
        if not isinstance(row, dict):
            raise GovernanceV3Error(f"attestations[{number}] must be an object")
        _require_exact_keys(
            row,
            {
                "actor_id", "key_sha256", "public_key", "role",
                "signature_b64", "statement_sha256",
            },
            f"attestations[{number}]",
        )
        role = str(row["role"])
        actor = str(row["actor_id"])
        public_key = str(row["public_key"])
        if not ACTOR_RE.fullmatch(actor) or not PUBLIC_KEY_RE.fullmatch(public_key):
            raise GovernanceV3Error(f"attestations[{number}] identity/key is invalid")
        fingerprint = sha256_bytes((public_key + "\n").encode("ascii"))
        if row["key_sha256"] != fingerprint:
            raise GovernanceV3Error(f"attestations[{number}] key fingerprint mismatch")
        if actor in actors or fingerprint in fingerprints:
            raise GovernanceV3Error("closure roles must use distinct actors and keys")
        actors.add(actor)
        fingerprints.add(fingerprint)
        found_roles.append(role)
        by_role[role] = row
    if found_roles != required_roles:
        raise GovernanceV3Error("attestations do not match the lane's exact role set")
    if candidate["author_actor_id"] != by_role["author"]["actor_id"]:
        raise GovernanceV3Error("candidate author is not its signing principal")
    if decision["decision_maker_actor_id"] != by_role["decision_maker"]["actor_id"]:
        raise GovernanceV3Error("decision maker is not its signing principal")
    for review in reviews:
        if review["actor_id"] != by_role[review["role"]]["actor_id"]:
            raise GovernanceV3Error("review actor is not its signing principal")
    for row in attestations:
        statement = _signature_statement(
            core_sha256=manifest["signed_core_sha256"],
            work_id=work_id,
            generation=generation,
            lane=lane,
            role=str(row["role"]),
            actor_id=str(row["actor_id"]),
        )
        if row["statement_sha256"] != sha256_bytes(statement):
            raise GovernanceV3Error("attestation statement_sha256 mismatch")
        _verify_attestation(row, statement)
    return manifest


def read_work_closure(root: Path, work_id: str) -> dict[str, Any]:
    """Read exactly one affected Work.  Sibling Work files are never enumerated."""

    work_id = _safe_work_id(work_id)
    root = root.resolve()
    path = _safe_store_path(root, work_id)
    _reject_symlink_components(
        root,
        STORE_RELATIVE / f"{work_id}.json",
    )
    raw = _read_regular_no_follow(path, maximum=MAX_MANIFEST_BYTES)
    value = _parse_stable_json(raw, str(path))
    manifest = validate_manifest(value)
    if manifest["index"]["work_id"] != work_id:
        raise GovernanceV3Error("work path and per-Work index disagree")
    return manifest


def _audit_payload(audit: Mapping[str, Sequence[str]] | None) -> dict[str, list[str]]:
    supplied = audit or {}
    extra = set(supplied) - set(AUDIT_KINDS)
    if extra:
        raise GovernanceV3Error(f"unknown audit kinds: {sorted(extra)}")
    return {
        kind: _sorted_unique_strings(list(supplied.get(kind, ())), f"audit.{kind}")
        for kind in AUDIT_KINDS
    }


def _publish_atomic(root: Path, path: Path, raw: bytes) -> None:
    store = _ensure_real_directory(root, STORE_RELATIVE)
    if path.parent != store:
        raise GovernanceV3Error("closure publication escaped the v3 Work store")
    handle, temporary = tempfile.mkstemp(prefix=f".{path.stem}.", dir=path.parent)
    try:
        with os.fdopen(handle, "wb", closefd=True) as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
            os.fchmod(stream.fileno(), 0o444)
        staged = Path(temporary)
        if _read_regular_no_follow(staged, maximum=MAX_MANIFEST_BYTES) != raw:
            raise GovernanceV3Error("staged closure changed before publication")
        os.replace(staged, path)
        directory_fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
    finally:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass


def _work_lock(root: Path, work_id: str):
    class _Lock:
        def __enter__(self) -> None:
            directory = _ensure_real_directory(root, LOCK_RELATIVE)
            path = directory / f"{work_id}.lock"
            flags = os.O_RDWR | os.O_CREAT | getattr(os, "O_CLOEXEC", 0) | getattr(os, "O_NOFOLLOW", 0)
            self.handle = os.open(path, flags, 0o600)
            metadata = os.fstat(self.handle)
            if not stat.S_ISREG(metadata.st_mode):
                os.close(self.handle)
                raise GovernanceV3Error("Work lock is not a regular file")
            fcntl.flock(self.handle, fcntl.LOCK_EX)

        def __exit__(self, *_args: Any) -> None:
            fcntl.flock(self.handle, fcntl.LOCK_UN)
            os.close(self.handle)

    return _Lock()


def close_work(
    root: Path,
    *,
    lane: str,
    title: str,
    summary: str,
    affected_paths: Sequence[str],
    evidence: Sequence[str],
    signers: Mapping[str, SignerInput],
    conclusion: str,
    outcome: str = "accepted",
    credit: str = "not_applicable",
    capability_operation: str = "apply",
    capability_paths: Sequence[str] = (),
    audit: Mapping[str, Sequence[str]] | None = None,
    work_id: str | None = None,
    expected_previous: str | None = None,
) -> CloseResult:
    """Construct, seal, validate, and atomically publish one complete closure."""

    root = root.resolve()
    work_id = _safe_work_id(work_id)
    if lane not in LANE_ROLES:
        raise GovernanceV3Error("lane must be engineering or scientific")
    if outcome not in {"accepted", "declined"}:
        raise GovernanceV3Error("outcome must be accepted or declined")
    normalized_paths = sorted({_safe_relative_path(row, "affected path") for row in affected_paths})
    if not normalized_paths:
        raise GovernanceV3Error("closure requires at least one affected path")
    evidence_rows = sorted(
        (_evidence_record(root, row) for row in evidence),
        key=lambda row: (row["label"], row["path"]),
    )
    if not evidence_rows:
        raise GovernanceV3Error("closure requires at least one evidence file")
    if len({(row["label"], row["path"]) for row in evidence_rows}) != len(evidence_rows):
        raise GovernanceV3Error("evidence labels/paths must be unique")
    if lane == "scientific":
        missing = SCIENTIFIC_EVIDENCE - {row["label"] for row in evidence_rows}
        if missing:
            raise GovernanceV3Error(f"scientific closure lacks evidence labels: {sorted(missing)}")
    audit_payload = _audit_payload(audit)
    path = _safe_store_path(root, work_id)

    with _work_lock(root, work_id):
        try:
            current = read_work_closure(root, work_id)
        except FileNotFoundError:
            current = None
        if current is None:
            if expected_previous is not None:
                raise GovernanceV3Error("new Work cannot name an expected predecessor")
            generation = 1
            previous = None
        else:
            actual = str(current["closure_sha256"])
            if expected_previous is None:
                raise GovernanceV3Error("existing Work update requires expected_previous CAS")
            if expected_previous != actual:
                raise GovernanceV3Error(
                    f"stale Work closure: expected {expected_previous}, found {actual}"
                )
            generation = int(current["index"]["generation"]) + 1
            previous = actual

        issued_at = _now()
        capability, capability_token = _build_capability(
            work_id=work_id,
            generation=generation,
            operation=capability_operation,
            paths=capability_paths,
            issued_at=issued_at,
            outcome=outcome,
        )
        required_review_roles = sorted(set(LANE_ROLES[lane]) - {"author", "decision_maker"})
        try:
            author_actor = signers["author"].actor_id
            decision_actor = signers["decision_maker"].actor_id
            reviews = [
                {
                    "actor_id": signers[role].actor_id,
                    "role": role,
                    "verdict": "PASS",
                }
                for role in required_review_roles
            ]
        except KeyError as exc:
            raise GovernanceV3Error(f"missing required signer: {exc.args[0]}") from exc
        transaction = {
            "candidate": {
                "affected_paths": normalized_paths,
                "author_actor_id": author_actor,
                "evidence": evidence_rows,
                "summary": _require_string(summary, "summary"),
                "title": _require_string(title, "title", maximum=256),
            },
            "decision": {
                "conclusion": _require_string(conclusion, "conclusion"),
                "credit": credit,
                "decision_maker_actor_id": decision_actor,
                "outcome": outcome,
            },
            "reviews": reviews,
        }
        core = {
            "capability": capability,
            "generation": generation,
            "issued_at": issued_at,
            "lane": lane,
            "previous_closure_sha256": previous,
            "transaction": transaction,
            "work_id": work_id,
        }
        core_sha = _digest(core)
        attestations = _build_attestations(signers, core=core, lane=lane)
        manifest: dict[str, Any] = {
            "attestations": attestations,
            "audit": audit_payload,
            "index": {
                "generation": generation,
                "previous_closure_sha256": previous,
                "signed_core_sha256": core_sha,
                "work_id": work_id,
            },
            "object_type": "work_closure",
            "schema_version": SCHEMA_VERSION,
            "signed_core": core,
            "signed_core_sha256": core_sha,
        }
        manifest["closure_sha256"] = _digest(manifest)
        validate_manifest(manifest)
        raw = stable_json_bytes(manifest)
        if len(raw) > MAX_MANIFEST_BYTES:
            raise GovernanceV3Error("constructed closure exceeds publication limit")
        _publish_atomic(root, path, raw)
        published = read_work_closure(root, work_id)
        if published["closure_sha256"] != manifest["closure_sha256"]:
            raise GovernanceV3Error("published closure failed read-after-write validation")
    return CloseResult(
        work_id=work_id,
        generation=generation,
        closure_sha256=str(manifest["closure_sha256"]),
        path=path,
        capability_token=capability_token,
        manifest=manifest,
    )


def preflight_capability(
    root: Path, *, work_id: str, token: str, operation: str,
    requested_paths: Sequence[str],
) -> dict[str, Any]:
    """Pure capability check.  It deliberately performs no reservation/consumption."""

    manifest = read_work_closure(root.resolve(), work_id)
    capability = manifest["signed_core"]["capability"]
    if not isinstance(capability, dict):
        raise GovernanceV3Error("Work closure did not issue a capability")
    if sha256_bytes(token.encode("utf-8")) != capability["token_sha256"]:
        raise GovernanceV3Error("capability token mismatch")
    if operation != capability["operation"]:
        raise GovernanceV3Error("capability operation mismatch")
    requested = sorted({_safe_relative_path(row, "requested path") for row in requested_paths})
    if not requested:
        raise GovernanceV3Error("capability preflight requires a requested path")
    allowed = set(capability["paths"])
    foreign = sorted(set(requested) - allowed)
    if foreign:
        raise GovernanceV3Error(f"capability does not cover paths: {foreign}")
    return {
        "capability_state": "issued",
        "consumed": False,
        "generation": manifest["index"]["generation"],
        "operation": operation,
        "paths": requested,
        "valid": True,
        "work_id": work_id,
    }


def _parse_signers(values: Sequence[str]) -> dict[str, SignerInput]:
    signers: dict[str, SignerInput] = {}
    for raw in values:
        fields = raw.split("=", 2)
        if len(fields) != 3:
            raise GovernanceV3Error("signer must be ROLE=ACTOR_ID=PRIVATE_KEY")
        role, actor, key = fields
        if role in signers:
            raise GovernanceV3Error(f"duplicate signer role: {role}")
        signers[role] = SignerInput(actor_id=actor, private_key=Path(key))
    return signers


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="governancectl",
        description="Construct and validate Living Mind governance v3 Work closures",
    )
    parser.add_argument("--root", type=Path, default=Path.cwd())
    commands = parser.add_subparsers(dest="command", required=True)
    close = commands.add_parser("close", help="publish one transactional Work closure")
    close.add_argument("--work-id")
    close.add_argument("--expect", dest="expected_previous")
    close.add_argument("--lane", choices=sorted(LANE_ROLES), required=True)
    close.add_argument("--title", required=True)
    close.add_argument("--summary", required=True)
    close.add_argument("--affected", action="append", required=True)
    close.add_argument("--evidence", action="append", required=True, metavar="LABEL=PATH")
    close.add_argument("--signer", action="append", required=True, metavar="ROLE=ACTOR=KEY")
    close.add_argument("--conclusion", required=True)
    close.add_argument("--outcome", choices=("accepted", "declined"), default="accepted")
    close.add_argument(
        "--credit", choices=("not_applicable", "granted", "denied"),
        default="not_applicable",
    )
    close.add_argument("--capability-operation", default="apply")
    close.add_argument("--capability-path", action="append", default=[])
    for kind in AUDIT_KINDS:
        close.add_argument(f"--audit-{kind[:-1] if kind.endswith('s') else kind}", action="append", default=[])

    validate = commands.add_parser("validate", help="validate exactly one indexed Work closure")
    validate.add_argument("--work-id", required=True)
    preflight = commands.add_parser(
        "capability-preflight", help="check scope without consuming the capability"
    )
    preflight.add_argument("--work-id", required=True)
    preflight.add_argument("--token", required=True)
    preflight.add_argument("--operation", required=True)
    preflight.add_argument("--path", action="append", required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "close":
            result = close_work(
                args.root,
                lane=args.lane,
                title=args.title,
                summary=args.summary,
                affected_paths=args.affected,
                evidence=args.evidence,
                signers=_parse_signers(args.signer),
                conclusion=args.conclusion,
                outcome=args.outcome,
                credit=args.credit,
                capability_operation=args.capability_operation,
                capability_paths=args.capability_path,
                audit={kind: getattr(args, f"audit_{kind[:-1] if kind.endswith('s') else kind}") for kind in AUDIT_KINDS},
                work_id=args.work_id,
                expected_previous=args.expected_previous,
            )
            output = {
                "capability_token": result.capability_token,
                "closure_sha256": result.closure_sha256,
                "generation": result.generation,
                "path": result.path.relative_to(args.root.resolve()).as_posix(),
                "work_id": result.work_id,
            }
        elif args.command == "validate":
            manifest = read_work_closure(args.root, args.work_id)
            output = {
                "closure_sha256": manifest["closure_sha256"],
                "generation": manifest["index"]["generation"],
                "valid": True,
                "work_id": args.work_id,
            }
        else:
            output = preflight_capability(
                args.root,
                work_id=args.work_id,
                token=args.token,
                operation=args.operation,
                requested_paths=args.path,
            )
    except (GovernanceV3Error, FileNotFoundError) as exc:
        print(f"governance-v3: {exc}", file=sys.stderr)
        return 2
    sys.stdout.buffer.write(stable_json_bytes(output))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
