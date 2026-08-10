#!/usr/bin/env python3
"""One-shot RETENTION v1.4--v1.6 scoring-cohort runner.

This is the only executable allowed to know the three scoring seeds.  Its CLI
has no seed, pilot, tuning, resume, or overwrite surface.  Before it creates an
output directory it requires a clean, exact three-commit custody chain:

``M``
    committed execution manifest and complete source cohort;
``Q``
    a one-file PASS qualification receipt, introduced directly above ``M``;
``R``
    a one-file fresh independent built-review PASS, introduced directly above
    ``Q`` and equal to the current clean ``HEAD``.

The review is external input.  This program never creates, changes, or blesses
either receipt.  After the gate, it burns one repository-global cohort claim,
then claims one absent output directory, grants each frozen ordinal to the
causal seam exactly once, independently runs the numeric replay and structural
walker, seals the payload, and atomically replaces the claim's default
``RUN_INVALID`` terminal only after success.  Every partial failure therefore
remains unambiguously ``RUN_INVALID``.

The strongest expressible positive result is bounded static associative
storage.  No outcome grants claim, rung, integration, active-retention,
working-memory, sequence, plan, or production credit.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import hmac
import json
import os
import re
import secrets
import stat
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Sequence

from .retention_manifest import RetentionManifestError, load_manifest
from .retention_qualification import BURNED_SEED, qualify


ROOT = Path(__file__).resolve().parents[3]
RUNNER_PATH = "experiments/lm_core/adapters/retention_cohort_runner.py"
SCORING_SEEDS = (1618033, 2718281, 1414213)
ARMS = (
    "correct_functional",
    "correct_direct",
    "no_write_functional",
    "theta_snapshot",
    "wrong_content_functional",
)
FUNCTIONAL_ARMS = frozenset(
    {"correct_functional", "no_write_functional", "wrong_content_functional"}
)
TRIALS = 120
SCIENTIFIC_PROTOCOL_COMMITS = (
    "92f24840c4b87d629575da5ac398723c257e6da8",
    "f5a60907714ae47df06576e2b7ddf3f2b4d6cfc3",
    "e01629adb5c3971f779afe137d0e8afe9d329c26",
)
QUALIFICATION_ATTACK_IDS = tuple(
    [f"V14-{index:02d}" for index in range(1, 11)]
    + ["V15-01", "V15-02", "V15-03", "V15-04", "V15-05", "V15-06A", "V15-07", "V15-06B", "V15-08"]
)

RUNNER_KIND = "lm_core_retention_cohort_runner_v1_7"
QUALIFICATION_KIND = "lm_core_retention_qualification_receipt_v1_7"
BUILT_REVIEW_KIND = "lm_core_retention_built_review_receipt_v1_7"
PAYLOAD_KIND = "lm_core_retention_cohort_payload_v1_7"
FAILURE_DETAIL_KIND = "lm_core_retention_cohort_failure_detail_v1_7"
GLOBAL_CLAIM_KIND = "lm_core_retention_global_claim_v1_7"
GLOBAL_TERMINAL_KIND = "lm_core_retention_global_terminal_v1_7"
EXECUTION_GRANT_KIND = "lm_core_retention_scoring_execution_grant_v1_7"
AUTHORITY = "development_only_no_claim_rung_or_integration_credit"
QUALIFICATION_AUTHORITY = "build_qualification_only_no_science_execution"
REVIEW_AUTHORITY = "built_review_only_no_science_execution"

REQUIRED_SOURCE_BINDINGS = {
    "retention_causal_replay":
        "experiments/lm_core/adapters/retention_causal_replay.py",
    "retention_causal_seam":
        "experiments/lm_core/adapters/retention_causal_seam.py",
    "retention_cohort_runner": RUNNER_PATH,
    "retention_trace_walker":
        "experiments/lm_core/tests/retention_trace_walker.py",
}

HEX_OBJECT = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
HEX64 = re.compile(r"[0-9a-f]{64}")
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:@/+\-]{0,255}")


class RetentionCohortError(RuntimeError):
    """The official cohort cannot proceed without weakening its contract."""


@dataclass(frozen=True)
class ExecutionGate:
    head: str
    tree: str
    source_commit: str
    qualification_commit: str
    manifest: Mapping[str, Any]
    manifest_identity: Mapping[str, Any]
    qualification_identity: Mapping[str, Any]
    qualification_evidence_identity: Mapping[str, Any]
    qualification_fixture_identity: Mapping[str, Any]
    built_review_identity: Mapping[str, Any]
    qualification: Mapping[str, Any]
    qualification_evidence: Mapping[str, Any]
    built_review: Mapping[str, Any]


@dataclass(frozen=True)
class GlobalClaim:
    cohort_id: str
    claim_path: Path
    final_path: Path
    claim_sha256: str
    output: Path
    capability_root: bytes


def canonical_bytes(value: Any) -> bytes:
    try:
        return json.dumps(
            value,
            allow_nan=False,
            ensure_ascii=False,
            separators=(",", ":"),
            sort_keys=True,
        ).encode("utf-8")
    except (TypeError, ValueError) as error:
        raise RetentionCohortError(f"value is not canonical JSON: {error}") from error


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _reject_constant(token: str) -> None:
    raise RetentionCohortError(f"non-finite JSON token is forbidden: {token}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise RetentionCohortError(f"duplicate JSON key is forbidden: {key}")
        result[key] = value
    return result


def _strict_json(raw: bytes, label: str, *, canonical_line: bool) -> dict[str, Any]:
    if canonical_line and (
        not raw or not raw.endswith(b"\n") or raw.count(b"\n") != 1
    ):
        raise RetentionCohortError(f"{label} is not exactly one JSON line")
    payload = raw[:-1] if canonical_line else raw
    try:
        value = json.loads(
            payload.decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as error:
        raise RetentionCohortError(f"{label} is not strict JSON: {error}") from error
    if not isinstance(value, dict):
        raise RetentionCohortError(f"{label} must be a JSON object")
    if canonical_line and canonical_bytes(value) + b"\n" != raw:
        raise RetentionCohortError(f"{label} is not canonical JSON")
    return value


def _git(*args: str, check: bool = True) -> bytes:
    completed = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if check and completed.returncode != 0:
        detail = completed.stderr.decode("utf-8", errors="replace").strip()
        raise RetentionCohortError(f"git {' '.join(args)} failed: {detail}")
    return completed.stdout


def _exact_keys(value: Any, expected: set[str], label: str) -> Mapping[str, Any]:
    if not isinstance(value, dict) or set(value) != expected:
        raise RetentionCohortError(f"{label} has unexpected fields")
    return value


def _identifier(value: Any, label: str) -> str:
    if not isinstance(value, str) or IDENTIFIER.fullmatch(value) is None:
        raise RetentionCohortError(f"{label} is not a bounded identifier")
    return value


def _object_id(value: Any, label: str) -> str:
    if not isinstance(value, str) or HEX_OBJECT.fullmatch(value) is None:
        raise RetentionCohortError(f"{label} is not a full Git object ID")
    return value


def _digest(value: Any, label: str) -> str:
    if not isinstance(value, str) or HEX64.fullmatch(value) is None:
        raise RetentionCohortError(f"{label} is not a SHA-256 digest")
    return value


def _relative_file(path: Path, label: str) -> tuple[Path, str]:
    try:
        resolved = path.resolve(strict=True)
        relative = resolved.relative_to(ROOT).as_posix()
    except (OSError, ValueError) as error:
        raise RetentionCohortError(f"{label} must resolve inside the repository") from error
    if path.absolute() != ROOT / relative:
        raise RetentionCohortError(f"{label} must use its literal canonical repository path")
    cursor = ROOT
    for part in Path(relative).parts:
        cursor /= part
        if cursor.is_symlink():
            raise RetentionCohortError(f"{label} traverses a symbolic link")
    mode = resolved.stat().st_mode
    if not stat.S_ISREG(mode):
        raise RetentionCohortError(f"{label} is not a regular file")
    return resolved, relative


def _identity_at(revision: str, relative: str) -> dict[str, Any]:
    object_type = _git("cat-file", "-t", f"{revision}:{relative}").decode().strip()
    if object_type != "blob":
        raise RetentionCohortError(f"{relative} is not a blob at {revision}")
    raw = _git("show", f"{revision}:{relative}")
    return {
        "path": relative,
        "blob": _git("rev-parse", f"{revision}:{relative}").decode().strip(),
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
    }


def _committed_identity(path: Path, revision: str, label: str) -> dict[str, Any]:
    resolved, relative = _relative_file(path, label)
    identity = _identity_at(revision, relative)
    if resolved.read_bytes() != _git("show", f"{revision}:{relative}"):
        raise RetentionCohortError(f"{label} differs from the exact {revision} blob")
    return identity


def _single_parent(commit: str, label: str) -> str:
    fields = _git("rev-list", "--parents", "-n", "1", commit).decode().split()
    if len(fields) != 2 or fields[0] != commit:
        raise RetentionCohortError(f"{label} must be a non-merge commit with one parent")
    return fields[1]


def _changed_paths(commit: str) -> list[str]:
    raw = _git(
        "diff-tree", "--no-commit-id", "--name-only", "-r", commit
    ).decode("utf-8")
    return [line for line in raw.splitlines() if line]


def _object_exists(specification: str) -> bool:
    completed = subprocess.run(
        ["git", "cat-file", "-e", specification],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    return completed.returncode == 0


def _validate_file_identity(value: Any, expected: Mapping[str, Any], label: str) -> None:
    identity = _exact_keys(value, {"path", "blob", "bytes", "sha256"}, label)
    if dict(identity) != dict(expected):
        raise RetentionCohortError(f"{label} does not bind the exact committed bytes")


def _validate_qualification_shape(receipt: Mapping[str, Any]) -> None:
    top = _exact_keys(
        receipt,
        {
            "schema_version",
            "kind",
            "verdict",
            "authority",
            "actor",
            "session_id",
            "qualified_commit",
            "qualified_tree",
            "manifest",
            "qualification_evidence",
            "qualification_fixture",
            "source_cohort_sha256",
            "qualification",
        },
        "qualification receipt",
    )
    if (
        top["schema_version"] != 1
        or top["kind"] != QUALIFICATION_KIND
        or top["verdict"] != "PASS"
        or top["authority"] != QUALIFICATION_AUTHORITY
    ):
        raise RetentionCohortError("qualification receipt is not an exact scoped PASS")
    _identifier(top["actor"], "qualification actor")
    _identifier(top["session_id"], "qualification session")
    _object_id(top["qualified_commit"], "qualified commit")
    _object_id(top["qualified_tree"], "qualified tree")
    _digest(top["source_cohort_sha256"], "qualified source-cohort digest")
    _exact_keys(top["manifest"], {"path", "blob", "bytes", "sha256"}, "qualified manifest")
    _exact_keys(
        top["qualification_evidence"],
        {"path", "blob", "bytes", "sha256"},
        "qualification evidence",
    )
    fixture = _exact_keys(
        top["qualification_fixture"],
        {
            "path",
            "blob",
            "bytes",
            "sha256",
            "compression",
            "raw_bytes",
            "raw_sha256",
            "record_sha256",
            "root_seed",
        },
        "qualification fixture",
    )
    if (
        fixture["compression"] != "gzip-mtime-zero-v1"
        or fixture["root_seed"] != BURNED_SEED
        or type(fixture["raw_bytes"]) is not int
        or fixture["raw_bytes"] <= 0
    ):
        raise RetentionCohortError("qualification fixture metadata is invalid")
    _digest(fixture["raw_sha256"], "qualification raw fixture digest")
    _digest(fixture["record_sha256"], "qualification record digest")
    checks = _exact_keys(
        top["qualification"],
        {
            "fixture_only",
            "synthetic_control_passed",
            "required_mutants_rejected",
            "scoring_seed_execution_count",
            "mandatory_clause_count",
            "executed_attack_count",
            "attack_inventory_sha256",
            "control_sha256",
        },
        "qualification checks",
    )
    if (
        checks["fixture_only"] is not True
        or checks["synthetic_control_passed"] is not True
        or checks["required_mutants_rejected"] is not True
        or type(checks["scoring_seed_execution_count"]) is not int
        or checks["scoring_seed_execution_count"] != 0
        or checks["mandatory_clause_count"] != 18
        or checks["executed_attack_count"] != 19
    ):
        raise RetentionCohortError("qualification did not remain synthetic and scoring-free")
    _digest(checks["attack_inventory_sha256"], "qualification attack inventory")
    _digest(checks["control_sha256"], "qualification control digest")


def _validate_built_review_shape(receipt: Mapping[str, Any]) -> None:
    top = _exact_keys(
        receipt,
        {
            "schema_version",
            "kind",
            "verdict",
            "authority",
            "reviewer",
            "reviewed_head",
            "reviewed_tree",
            "manifest",
            "qualification_receipt",
            "qualification_evidence",
            "qualification_fixture",
            "source_cohort_sha256",
            "review",
            "findings",
            "punches",
        },
        "built-review receipt",
    )
    if (
        top["schema_version"] != 1
        or top["kind"] != BUILT_REVIEW_KIND
        or top["verdict"] != "PASS"
        or top["authority"] != REVIEW_AUTHORITY
        or top["findings"] != []
        or top["punches"] != []
    ):
        raise RetentionCohortError("built review is not an unpunched scoped PASS")
    reviewer = _exact_keys(
        top["reviewer"], {"actor", "session_id"}, "built-review reviewer"
    )
    _identifier(reviewer["actor"], "built-review actor")
    _identifier(reviewer["session_id"], "built-review session")
    _object_id(top["reviewed_head"], "reviewed HEAD")
    _object_id(top["reviewed_tree"], "reviewed tree")
    _digest(top["source_cohort_sha256"], "reviewed source-cohort digest")
    _exact_keys(top["manifest"], {"path", "blob", "bytes", "sha256"}, "reviewed manifest")
    for field in (
        "qualification_receipt",
        "qualification_evidence",
        "qualification_fixture",
    ):
        _exact_keys(
            top[field], {"path", "blob", "bytes", "sha256"},
            f"reviewed {field.replace('_', ' ')}",
        )
    review = _exact_keys(
        top["review"],
        {
            "fresh_context",
            "independent",
            "static_audit_passed",
            "scoring_seed_execution_count_before_review",
        },
        "built-review checks",
    )
    if (
        review["fresh_context"] is not True
        or review["independent"] is not True
        or review["static_audit_passed"] is not True
        or type(review["scoring_seed_execution_count_before_review"]) is not int
        or review["scoring_seed_execution_count_before_review"] != 0
    ):
        raise RetentionCohortError("built review is not fresh, independent, and pre-scoring")


def _validate_qualification_evidence(
    *,
    receipt: Mapping[str, Any],
    evidence: Mapping[str, Any],
    evidence_raw: bytes,
    fixture_compressed: bytes,
    manifest_path: Path,
) -> None:
    """Recompute the burned qualification instead of trusting PASS booleans."""

    if len(fixture_compressed) > 5_000_000:
        raise RetentionCohortError("compressed qualification fixture exceeds its custody cap")
    try:
        fixture_raw = gzip.decompress(fixture_compressed)
    except (OSError, EOFError) as error:
        raise RetentionCohortError("qualification fixture is not a complete gzip stream") from error
    if (
        len(fixture_raw) > 30_000_000
        or gzip.compress(fixture_raw, compresslevel=9, mtime=0) != fixture_compressed
    ):
        raise RetentionCohortError("qualification fixture is not the canonical gzip encoding")
    fixture = _strict_json(fixture_raw, "qualification raw fixture", canonical_line=True)
    fixture_binding = receipt["qualification_fixture"]
    if (
        len(fixture_raw) != fixture_binding["raw_bytes"]
        or sha256_bytes(fixture_raw) != fixture_binding["raw_sha256"]
        or fixture.get("root_seed") != BURNED_SEED
        or fixture.get("record_sha256") != fixture_binding["record_sha256"]
    ):
        raise RetentionCohortError("qualification fixture raw identity mismatch")

    expected_fields = {
        "qualification_id",
        "passed",
        "burned_seed",
        "scoring_seed_execution_count",
        "record_bytes",
        "record_file_sha256",
        "record_sha256",
        "control",
        "mandatory_clause_count",
        "executed_attack_count",
        "attack_inventory",
        "attack_inventory_sha256",
        "control_sha256",
        "attacks",
    }
    _exact_keys(evidence, expected_fields, "qualification evidence")
    attacks = evidence["attacks"]
    inventory = evidence["attack_inventory"]
    if (
        evidence["passed"] is not True
        or evidence["burned_seed"] != BURNED_SEED
        or evidence["scoring_seed_execution_count"] != 0
        or evidence["record_bytes"] != len(fixture_raw)
        or evidence["record_file_sha256"] != sha256_bytes(fixture_raw)
        or evidence["record_sha256"] != fixture.get("record_sha256")
        or evidence["mandatory_clause_count"] != 18
        or evidence["executed_attack_count"] != 19
        or not isinstance(attacks, list)
        or not isinstance(inventory, list)
        or len(attacks) != 19
        or len(inventory) != 19
        or [item.get("attack_id") for item in attacks] != list(QUALIFICATION_ATTACK_IDS)
        or [item.get("attack_id") for item in inventory] != list(QUALIFICATION_ATTACK_IDS)
        or any(item.get("passed") is not True for item in attacks)
        or any(item.get("passed") is not True for item in inventory)
    ):
        raise RetentionCohortError("qualification evidence is incomplete, reordered, or failed")
    expected_inventory = [
        {
            "attack_id": item["attack_id"],
            "clause": item["clause"],
            "passed": item["passed"],
            "detail_sha256": sha256_bytes(canonical_bytes(item)),
        }
        for item in attacks
    ]
    control = evidence.get("control")
    if not isinstance(control, dict) or control.get("passed") is not True:
        raise RetentionCohortError("qualification control did not pass")
    control_substance = {
        "coordinator_structural": control.get("coordinator_structural"),
        "independent_replay": control.get("independent_replay"),
        "independent_walker": control.get("independent_walker"),
    }
    checks = receipt["qualification"]
    if (
        inventory != expected_inventory
        or evidence["attack_inventory_sha256"] != sha256_bytes(canonical_bytes(inventory))
        or evidence["control_sha256"] != sha256_bytes(canonical_bytes(control_substance))
        or checks["attack_inventory_sha256"] != evidence["attack_inventory_sha256"]
        or checks["control_sha256"] != evidence["control_sha256"]
    ):
        raise RetentionCohortError("qualification evidence summary binding mismatch")

    # The exact committed evidence must be reproducible by the exact committed
    # qualifier over the exact committed burned fixture and manifest.
    with tempfile.NamedTemporaryFile(prefix="retention-q-v17-", suffix=".json") as handle:
        handle.write(fixture_raw)
        handle.flush()
        recomputed = qualify(Path(handle.name), manifest_path, require_committed_manifest=True)
    if canonical_bytes(recomputed) + b"\n" != evidence_raw:
        raise RetentionCohortError("qualification evidence is not exactly reproducible")


def _validate_execution_gate(
    manifest_path: Path,
    qualification_path: Path,
    qualification_evidence_path: Path,
    qualification_fixture_path: Path,
    built_review_path: Path,
) -> ExecutionGate:
    root = Path(_git("rev-parse", "--show-toplevel").decode().strip()).resolve()
    if root != ROOT.resolve():
        raise RetentionCohortError("runner is not executing from its canonical Git root")
    if _git("status", "--porcelain=v1", "--untracked-files=all") != b"":
        raise RetentionCohortError("official scoring requires an exactly clean worktree")

    head = _git("rev-parse", "HEAD^{commit}").decode().strip()
    tree = _git("rev-parse", "HEAD^{tree}").decode().strip()
    review_parent = _single_parent(head, "review receipt introduction")
    source_commit = _single_parent(review_parent, "qualification receipt introduction")

    try:
        manifest = load_manifest(
            manifest_path,
            root=ROOT,
            require_committed_sources=True,
            require_committed_manifest=True,
            source_revision="HEAD",
        )
    except (OSError, RetentionManifestError) as error:
        raise RetentionCohortError(f"execution manifest refused: {error}") from error
    sources = manifest.get("sources")
    if not isinstance(sources, dict):
        raise RetentionCohortError("manifest has no source cohort")
    for key, expected_path in REQUIRED_SOURCE_BINDINGS.items():
        identity = sources.get(key)
        if not isinstance(identity, dict) or identity.get("path") != expected_path:
            raise RetentionCohortError(f"manifest does not bind required source: {key}")
    if set(sources.get("retention_cohort_runner", {})) != {
        "path", "blob", "bytes", "sha256"
    }:
        raise RetentionCohortError("runner source binding is malformed")

    manifest_identity = _committed_identity(manifest_path, head, "manifest")
    qualification_identity = _committed_identity(
        qualification_path, head, "qualification receipt"
    )
    qualification_evidence_identity = _committed_identity(
        qualification_evidence_path, head, "qualification evidence"
    )
    qualification_fixture_identity = _committed_identity(
        qualification_fixture_path, head, "qualification fixture"
    )
    built_review_identity = _committed_identity(
        built_review_path, head, "built-review receipt"
    )
    qualification = _strict_json(
        qualification_path.read_bytes(), "qualification receipt", canonical_line=True
    )
    qualification_evidence_raw = qualification_evidence_path.read_bytes()
    qualification_evidence = _strict_json(
        qualification_evidence_raw, "qualification evidence", canonical_line=True
    )
    built_review = _strict_json(
        built_review_path.read_bytes(), "built-review receipt", canonical_line=True
    )
    _validate_qualification_shape(qualification)
    _validate_built_review_shape(built_review)
    _validate_qualification_evidence(
        receipt=qualification,
        evidence=qualification_evidence,
        evidence_raw=qualification_evidence_raw,
        fixture_compressed=qualification_fixture_path.read_bytes(),
        manifest_path=manifest_path,
    )

    qualification_relative = qualification_identity["path"]
    qualification_evidence_relative = qualification_evidence_identity["path"]
    qualification_fixture_relative = qualification_fixture_identity["path"]
    built_review_relative = built_review_identity["path"]
    if sorted(_changed_paths(review_parent)) != sorted(
        [
            qualification_relative,
            qualification_evidence_relative,
            qualification_fixture_relative,
        ]
    ):
        raise RetentionCohortError("Q must introduce only its three qualification artifacts")
    if _changed_paths(head) != [built_review_relative]:
        raise RetentionCohortError("R must introduce only the built-review receipt")
    for relative in (
        qualification_relative,
        qualification_evidence_relative,
        qualification_fixture_relative,
    ):
        if _object_exists(f"{source_commit}:{relative}"):
            raise RetentionCohortError("qualification artifact existed before Q")
    if _object_exists(f"{review_parent}:{built_review_relative}"):
        raise RetentionCohortError("built-review receipt existed before R")

    source_tree = _git("rev-parse", f"{source_commit}^{{tree}}").decode().strip()
    qualification_tree = _git("rev-parse", f"{review_parent}^{{tree}}").decode().strip()
    if qualification["qualified_commit"] != source_commit:
        raise RetentionCohortError("qualification does not bind its exact parent M")
    if qualification["qualified_tree"] != source_tree:
        raise RetentionCohortError("qualification source tree mismatch")
    if built_review["reviewed_head"] != review_parent:
        raise RetentionCohortError("built review does not bind its exact parent Q")
    if built_review["reviewed_tree"] != qualification_tree:
        raise RetentionCohortError("built-review source tree mismatch")

    source_digest = sha256_bytes(canonical_bytes(sources))
    if (
        qualification["source_cohort_sha256"] != source_digest
        or built_review["source_cohort_sha256"] != source_digest
    ):
        raise RetentionCohortError("qualification/review source-cohort digest mismatch")
    _validate_file_identity(qualification["manifest"], manifest_identity, "qualified manifest")
    _validate_file_identity(built_review["manifest"], manifest_identity, "reviewed manifest")
    _validate_file_identity(
        qualification["qualification_evidence"],
        qualification_evidence_identity,
        "qualified evidence",
    )
    fixture_committed = dict(qualification["qualification_fixture"])
    for metadata in (
        "compression",
        "raw_bytes",
        "raw_sha256",
        "record_sha256",
        "root_seed",
    ):
        fixture_committed.pop(metadata)
    _validate_file_identity(
        fixture_committed,
        qualification_fixture_identity,
        "qualified fixture",
    )
    _validate_file_identity(
        built_review["qualification_receipt"], qualification_identity,
        "reviewed qualification receipt",
    )
    _validate_file_identity(
        built_review["qualification_evidence"], qualification_evidence_identity,
        "reviewed qualification evidence",
    )
    _validate_file_identity(
        built_review["qualification_fixture"], qualification_fixture_identity,
        "reviewed qualification fixture",
    )
    if (
        qualification["actor"] == built_review["reviewer"]["actor"]
        or qualification["session_id"] == built_review["reviewer"]["session_id"]
    ):
        raise RetentionCohortError("qualification and built review are not actor/session-disjoint")

    # M is the byte-bearing source cohort.  Every manifest source and the
    # manifest itself must already exist there and must remain byte-identical
    # through Q and R.  This also proves the review was of the executed runner.
    if _identity_at(source_commit, manifest_identity["path"]) != manifest_identity:
        raise RetentionCohortError("manifest was not frozen at M")
    for name, identity in sources.items():
        if _identity_at(source_commit, identity["path"]) != identity:
            raise RetentionCohortError(f"manifest source was not frozen at M: {name}")

    return ExecutionGate(
        head=head,
        tree=tree,
        source_commit=source_commit,
        qualification_commit=review_parent,
        manifest=manifest,
        manifest_identity=manifest_identity,
        qualification_identity=qualification_identity,
        qualification_evidence_identity=qualification_evidence_identity,
        qualification_fixture_identity=qualification_fixture_identity,
        built_review_identity=built_review_identity,
        qualification=qualification,
        qualification_evidence=qualification_evidence,
        built_review=built_review,
    )


def _write_immutable(path: Path, raw: bytes) -> None:
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            # Creation mode is filtered by the ambient umask.  Custody requires
            # an exact mode, so set it explicitly before publishing any bytes.
            os.fchmod(handle.fileno(), 0o444)
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        # Partial bytes are a custody scar.  Never erase or overwrite them.
        raise


def _write_json(path: Path, value: Mapping[str, Any]) -> None:
    _write_immutable(path, canonical_bytes(value) + b"\n")


def _validate_output_target(path: Path) -> Path:
    if not path.is_absolute():
        raise RetentionCohortError("output directory must be an absolute path")
    try:
        parent = path.parent.resolve(strict=True)
    except OSError as error:
        raise RetentionCohortError("output parent does not resolve") from error
    canonical = parent / path.name
    if path != canonical or path.name in {"", ".", ".."}:
        raise RetentionCohortError("output directory path is not canonical")
    try:
        canonical.relative_to(ROOT.resolve())
    except ValueError:
        pass
    else:
        raise RetentionCohortError("official output must remain outside the Git worktree")
    if canonical.exists():
        raise RetentionCohortError("output directory must be absent; no resume or overwrite")
    return canonical


def _git_common_directory() -> Path:
    raw = _git("rev-parse", "--git-common-dir").decode().strip()
    candidate = Path(raw)
    if not candidate.is_absolute():
        candidate = ROOT / candidate
    try:
        common = candidate.resolve(strict=True)
    except OSError as error:
        raise RetentionCohortError("Git common directory does not resolve") from error
    if candidate.is_symlink() or not common.is_dir():
        raise RetentionCohortError("Git common directory is not a literal directory")
    return common


def _ensure_private_directory(path: Path, *, anchor: Path) -> None:
    try:
        path.relative_to(anchor)
    except ValueError as error:
        raise RetentionCohortError("global claim directory escaped Git common custody") from error
    cursor = anchor
    for part in path.relative_to(anchor).parts:
        cursor /= part
        try:
            os.mkdir(cursor, 0o700)
        except FileExistsError:
            pass
        mode = cursor.stat(follow_symlinks=False).st_mode
        if cursor.is_symlink() or not stat.S_ISDIR(mode):
            raise RetentionCohortError("global claim path traverses a non-directory alias")


def scientific_cohort_id() -> str:
    """Identity of the frozen scientific cohort, independent of build/review."""

    return sha256_bytes(
        canonical_bytes(
            {
                "protocol_commits": list(SCIENTIFIC_PROTOCOL_COMMITS),
                "scoring_seeds": list(SCORING_SEEDS),
                "trials_per_seed": TRIALS,
                "arms": list(ARMS),
            }
        )
    )


def _global_claim_path() -> Path:
    common = _git_common_directory()
    # The directory is deliberately not implementation-versioned.  A later
    # runner/reviewer generation for the same frozen science must collide with
    # this same cohort claim rather than minting a fresh execution budget.
    base = common / "foundation-consumptions" / "scientific-cohorts"
    _ensure_private_directory(base, anchor=common)
    return base / f"{scientific_cohort_id()}.claim.json"


def _fsync_directory(path: Path) -> None:
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _publish_no_replace(path: Path, raw: bytes) -> None:
    """Publish complete bytes atomically without ever replacing the target."""

    temporary = path.with_name(f".{path.name}.{secrets.token_hex(16)}.pending")
    _write_immutable(temporary, raw)
    try:
        temporary_mode = temporary.stat(follow_symlinks=False).st_mode
        if (
            temporary.is_symlink()
            or not stat.S_ISREG(temporary_mode)
            or stat.S_IMODE(temporary_mode) != 0o444
            or temporary.read_bytes() != raw
        ):
            raise RetentionCohortError("pending publication failed byte/mode validation")
        os.link(temporary, path, follow_symlinks=False)
        try:
            _fsync_directory(path.parent)
        except BaseException:
            # The complete inode was byte/mode-validated and fsynced before
            # the atomic link.  The link itself is the commit point: no
            # fallible validation follows it.  If a crash loses an unsynced
            # directory entry, the global claim's default RUN_INVALID remains
            # authoritative because no terminal then exists.
            pass
    finally:
        try:
            os.unlink(temporary)
        except OSError:
            pass


def _claim_global_cohort(
    gate: ExecutionGate,
    *,
    output: Path,
    run_nonce: str,
) -> GlobalClaim:
    cohort_id = scientific_cohort_id()
    claim_path = _global_claim_path()
    final_path = claim_path.with_name(f"{cohort_id}.terminal.json")
    capability_root = secrets.token_bytes(32)
    initial = {
        "schema_version": 1,
        "kind": GLOBAL_CLAIM_KIND,
        "authority": AUTHORITY,
        "phase": "claimed_incomplete",
        "default_outcome_token": "RUN_INVALID",
        "cohort_id": cohort_id,
        "head": gate.head,
        "tree": gate.tree,
        "source_cohort_sha256": sha256_bytes(canonical_bytes(gate.manifest["sources"])),
        "scientific_protocol_commits": list(SCIENTIFIC_PROTOCOL_COMMITS),
        "scoring_seed_tuple_sha256": sha256_bytes(canonical_bytes(SCORING_SEEDS)),
        "capability_root_sha256": sha256_bytes(capability_root),
        "output_directory": str(output),
        "run_nonce_sha256": sha256_bytes(run_nonce.encode("ascii")),
        "failure_default": "no valid final terminal means RUN_INVALID",
    }
    raw = canonical_bytes(initial) + b"\n"
    try:
        _publish_no_replace(claim_path, raw)
    except OSError as error:
        raise RetentionCohortError(
            f"this exact scoring cohort was already claimed: {claim_path}"
        ) from error
    return GlobalClaim(
        cohort_id=cohort_id,
        claim_path=claim_path,
        final_path=final_path,
        claim_sha256=sha256_bytes(raw),
        output=output,
        capability_root=capability_root,
    )


def _publish_global_terminal(
    claim: GlobalClaim, value: Mapping[str, Any]
) -> dict[str, Any]:
    # Validate the decision and every sealed byte before the append-only name
    # can exist.  Publication can therefore never expose an unvalidated
    # positive terminal under ordinary trusted-process operation.
    validated = _validate_terminal_value(claim, value)
    raw = canonical_bytes(validated) + b"\n"
    _publish_no_replace(claim.final_path, raw)
    # Publication is the commit point.  Re-reading after the link would create
    # a completed-terminal/raised-runner split if that read itself failed.
    return validated


def _claim_output(path: Path, gate: ExecutionGate, run_nonce: str) -> None:
    try:
        os.mkdir(path, 0o700)
    except OSError as error:
        raise RetentionCohortError("output directory could not be atomically claimed") from error
    for name in ("raw", "receipts", "logs"):
        os.mkdir(path / name, 0o700)
    _write_json(
        path / "ownership.json",
        {
            "schema_version": 1,
            "kind": "lm_core_retention_atomic_ownership_v1_6",
            "authority": AUTHORITY,
            "run_nonce": run_nonce,
            "pid": os.getpid(),
            "head": gate.head,
            "tree": gate.tree,
            "output_directory": str(path),
        },
    )
    directory = os.open(path, os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def _file_identity(path: Path, root: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    return {
        "path": path.relative_to(root).as_posix(),
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
    }


def _invoke(
    *,
    stage: str,
    seed: int,
    argv: Sequence[str],
    cwd: Path,
    environment: Mapping[str, str],
    output: Path,
    pass_fds: Sequence[int] = (),
) -> subprocess.CompletedProcess[bytes]:
    base = output / "receipts" / f"seed-{seed}.{stage}"
    _write_json(
        Path(f"{base}.invocation.json"),
        {
            "schema_version": 1,
            "kind": "lm_core_retention_process_invocation_v1_6",
            "stage": stage,
            "seed": seed,
            "argv": list(argv),
            "cwd": str(cwd),
            "environment": dict(environment),
            "stdin_bytes": 0,
            "stdin_sha256": sha256_bytes(b""),
            "inherited_capability_fd_count": len(pass_fds),
        },
    )
    try:
        completed = subprocess.run(
            list(argv),
            cwd=cwd,
            env=dict(environment),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            pass_fds=tuple(pass_fds),
            check=False,
        )
    except OSError as error:
        _write_json(
            Path(f"{base}.launch_failure.json"),
            {
                "schema_version": 1,
                "kind": "lm_core_retention_process_launch_failure_v1_6",
                "stage": stage,
                "seed": seed,
                "error_type": type(error).__name__,
                "error": str(error),
            },
        )
        raise RetentionCohortError(f"{stage} process could not launch") from error
    stdout_path = output / "logs" / f"seed-{seed}.{stage}.stdout"
    stderr_path = output / "logs" / f"seed-{seed}.{stage}.stderr"
    _write_immutable(stdout_path, completed.stdout)
    _write_immutable(stderr_path, completed.stderr)
    _write_json(
        Path(f"{base}.completion.json"),
        {
            "schema_version": 1,
            "kind": "lm_core_retention_process_completion_v1_6",
            "stage": stage,
            "seed": seed,
            "returncode": completed.returncode,
            "stdout": _file_identity(stdout_path, output),
            "stderr": _file_identity(stderr_path, output),
        },
    )
    return completed


def _summarize_record(record: Mapping[str, Any], expected_seed: int) -> dict[str, dict[str, int]]:
    if record.get("root_seed") != expected_seed or not isinstance(record.get("events"), list):
        raise RetentionCohortError("raw record seed or event sequence mismatch")
    by_arm: dict[str, dict[int, tuple[bool, bool]]] = {arm: {} for arm in ARMS}
    for event in record["events"]:
        if not isinstance(event, dict) or event.get("kind") != "state_write":
            continue
        state_key = event.get("state_key")
        if not isinstance(state_key, str) or not state_key.startswith("score."):
            continue
        parts = state_key.split(".", 2)
        if len(parts) != 3 or not parts[1].isdigit() or parts[2] not in by_arm:
            raise RetentionCohortError("terminal score key is malformed")
        trial = int(parts[1])
        arm = parts[2]
        value = event.get("payload", {}).get("value")
        if (
            not isinstance(value, dict)
            or value.get("arm") != arm
            or type(value.get("success")) is not bool
            or type(value.get("reader_converged")) is not bool
            or value.get("trial_index") != trial
            or trial in by_arm[arm]
        ):
            raise RetentionCohortError("terminal score payload is malformed or duplicated")
        by_arm[arm][trial] = (value["success"], value["reader_converged"])
    summary: dict[str, dict[str, int]] = {}
    for arm in ARMS:
        if set(by_arm[arm]) != set(range(TRIALS)):
            raise RetentionCohortError(f"{arm} does not contain exactly 120 indexed trials")
        values = by_arm[arm].values()
        summary[arm] = {
            "trials": TRIALS,
            "successes": sum(success for success, _ in values),
            "nonconverged": (
                sum(not converged for _, converged in values)
                if arm in FUNCTIONAL_ARMS
                else 0
            ),
        }
    return summary


def outcome_token(
    seed_summaries: Mapping[str, Mapping[str, Mapping[str, int]]],
    *,
    structural_valid: bool,
) -> str:
    """Apply the exact v1.4 total first-match precedence without pooling."""

    if not structural_valid:
        return "RUN_INVALID"
    if set(seed_summaries) != {str(seed) for seed in SCORING_SEEDS}:
        raise RetentionCohortError("outcome does not contain the frozen three-seed cohort")
    for seed, summary in seed_summaries.items():
        if set(summary) != set(ARMS):
            raise RetentionCohortError(f"seed {seed} does not contain all five arms")
        for arm, values in summary.items():
            if set(values) != {"trials", "successes", "nonconverged"}:
                raise RetentionCohortError(f"{seed}/{arm} summary shape drifted")
            if (
                values["trials"] != TRIALS
                or any(
                    type(values[key]) is not int or not 0 <= values[key] <= TRIALS
                    for key in ("successes", "nonconverged")
                )
            ):
                raise RetentionCohortError(f"{seed}/{arm} summary count is invalid")
    summaries = tuple(seed_summaries.values())
    if any(
        item["no_write_functional"]["successes"] > 30
        or item["theta_snapshot"]["successes"] > 30
        for item in summaries
    ):
        return "READ_NOT_CARRIER_NATIVE"
    if any(item["wrong_content_functional"]["successes"] > 30 for item in summaries):
        return "READ_NOT_CONTENT_SPECIFIC"
    if any(
        item[arm]["nonconverged"] >= 7
        for item in summaries
        for arm in FUNCTIONAL_ARMS
    ):
        return "INCONCLUSIVE_NONCONVERGENCE"
    if any(
        abs(
            item["correct_functional"]["successes"]
            - item["correct_direct"]["successes"]
        )
        > 18
        for item in summaries
    ):
        return "DECODER_SPLIT_INCONCLUSIVE"
    if any(item["correct_functional"]["successes"] < 60 for item in summaries):
        return "K_DOES_NOT_RETAIN"
    return "K_RETAINS_STATIC"


def _crosscheck_replay(
    replay: Mapping[str, Any], summary: Mapping[str, Mapping[str, int]]
) -> None:
    if replay.get("accepted") is not True or not isinstance(replay.get("detail"), dict):
        raise RetentionCohortError("independent numeric replay did not accept")
    detail = replay["detail"]
    successes = detail.get("successes")
    nonconverged = detail.get("nonconverged")
    if not isinstance(successes, dict) or not isinstance(nonconverged, dict):
        raise RetentionCohortError("replay omitted arm summaries")
    for arm in ARMS:
        if successes.get(arm) != summary[arm]["successes"]:
            raise RetentionCohortError(f"replay success count disagrees for {arm}")
        if nonconverged.get(arm) != summary[arm]["nonconverged"]:
            raise RetentionCohortError(f"replay nonconvergence count disagrees for {arm}")


def _execute_cohort(
    gate: ExecutionGate,
    manifest_path: Path,
    output: Path,
    run_nonce: str,
    claim: GlobalClaim,
) -> dict[str, Any]:
    runtime = gate.manifest["runtime"]
    interpreter = runtime["interpreter"]["executable"]
    environment = runtime["environment"]
    source_paths = {
        key: str((ROOT / gate.manifest["sources"][key]["path"]).resolve())
        for key in REQUIRED_SOURCE_BINDINGS
    }
    summaries: dict[str, dict[str, dict[str, int]]] = {}
    seed_records: dict[str, Any] = {}
    used_seed_nonces: set[str] = set()

    for ordinal, seed in enumerate(SCORING_SEEDS):
        seed_nonce = sha256_bytes(
            canonical_bytes(
                {"run_nonce": run_nonce, "ordinal": ordinal, "seed": seed}
            )
        )
        if seed_nonce in used_seed_nonces:
            raise RetentionCohortError("derived per-seed process nonce collided")
        used_seed_nonces.add(seed_nonce)
        raw_path = output / "raw" / f"seed-{seed}.json"
        grant_path = output / "receipts" / f"seed-{seed}.execution-grant.json"
        grant = {
            "schema_version": 1,
            "kind": EXECUTION_GRANT_KIND,
            "authority": "single_seed_execution_only_no_credit",
            "purpose": "scoring",
            "seed": seed,
            "ordinal": ordinal,
            "process_nonce": seed_nonce,
            "issuer_pid": os.getpid(),
            "head": gate.head,
            "tree": gate.tree,
            "source_cohort_sha256": sha256_bytes(canonical_bytes(gate.manifest["sources"])),
            "cohort_id": claim.cohort_id,
            "manifest_sha256": gate.manifest_identity["sha256"],
            "manifest_path": str(manifest_path.resolve()),
            "qualification_receipt_path": str((ROOT / gate.qualification_identity["path"]).resolve()),
            "qualification_evidence_path": str((ROOT / gate.qualification_evidence_identity["path"]).resolve()),
            "qualification_fixture_path": str((ROOT / gate.qualification_fixture_identity["path"]).resolve()),
            "built_review_receipt_path": str((ROOT / gate.built_review_identity["path"]).resolve()),
            "global_claim_path": str(claim.claim_path),
            "global_claim_sha256": claim.claim_sha256,
            "output_path": str(raw_path),
            "capability_root_sha256": sha256_bytes(claim.capability_root),
        }
        grant["grant_hmac_sha256"] = hmac.new(
            claim.capability_root, canonical_bytes(grant), hashlib.sha256
        ).hexdigest()
        _write_json(grant_path, grant)
        authorization_read, authorization_write = os.pipe()
        try:
            if os.write(authorization_write, claim.capability_root) != len(claim.capability_root):
                raise RetentionCohortError("capability pipe accepted a short write")
        finally:
            os.close(authorization_write)
        coordinator_argv = [
            interpreter,
            "-m",
            "adapters.retention_causal_seam",
            "--process-nonce",
            seed_nonce,
            "--manifest",
            str(manifest_path.resolve()),
            "--output",
            str(raw_path),
            "--execution-grant",
            str(grant_path),
            "--authorization-fd",
            str(authorization_read),
        ]
        try:
            coordinator = _invoke(
                stage="coordinator",
                seed=seed,
                argv=coordinator_argv,
                cwd=Path(runtime["cwd"]),
                environment=environment,
                output=output,
                pass_fds=(authorization_read,),
            )
        finally:
            os.close(authorization_read)
        if coordinator.returncode != 0 or coordinator.stderr != b"":
            raise RetentionCohortError(f"seed {seed} coordinator failed")
        if not raw_path.is_file() or raw_path.is_symlink():
            raise RetentionCohortError(f"seed {seed} did not create one regular raw record")
        if stat.S_IMODE(raw_path.stat().st_mode) != 0o444:
            raise RetentionCohortError(f"seed {seed} raw record is not immutable mode 0444")
        raw = raw_path.read_bytes()
        record = _strict_json(raw, f"seed {seed} raw record", canonical_line=True)
        coordinator_result = _strict_json(
            coordinator.stdout,
            f"seed {seed} coordinator output",
            canonical_line=True,
        )
        if (
            set(coordinator_result) != {"kind", "run_id", "record_sha256", "events"}
            or coordinator_result["kind"] != record.get("kind")
            or coordinator_result["run_id"] != record.get("run_id")
            or coordinator_result["record_sha256"] != record.get("record_sha256")
            or coordinator_result["events"] != record.get("counts", {}).get("events")
            or record.get("process_nonce") != seed_nonce
        ):
            raise RetentionCohortError(f"seed {seed} coordinator output disagrees with raw record")
        summary = _summarize_record(record, seed)

        replay_argv = [
            interpreter,
            source_paths["retention_causal_replay"],
            str(raw_path),
            "--manifest",
            str(manifest_path.resolve()),
        ]
        replay_process = _invoke(
            stage="replay",
            seed=seed,
            argv=replay_argv,
            cwd=ROOT,
            environment=environment,
            output=output,
        )
        replay = _strict_json(
            replay_process.stdout, f"seed {seed} replay output", canonical_line=False
        )
        _write_json(output / "receipts" / f"seed-{seed}.replay.json", replay)
        if replay_process.returncode != 0 or replay_process.stderr != b"":
            raise RetentionCohortError(f"seed {seed} replay process rejected")
        _crosscheck_replay(replay, summary)

        walker_argv = [
            interpreter,
            source_paths["retention_trace_walker"],
            str(raw_path),
        ]
        walker_process = _invoke(
            stage="walker",
            seed=seed,
            argv=walker_argv,
            cwd=ROOT,
            environment=environment,
            output=output,
        )
        walker = _strict_json(
            walker_process.stdout, f"seed {seed} walker output", canonical_line=False
        )
        _write_json(output / "receipts" / f"seed-{seed}.walker.json", walker)
        expected_walker = walker.get(str(raw_path))
        if (
            walker_process.returncode != 0
            or walker_process.stderr != b""
            or not isinstance(expected_walker, dict)
            or expected_walker.get("passed") is not True
        ):
            raise RetentionCohortError(f"seed {seed} structural walker rejected")

        summaries[str(seed)] = summary
        seed_records[str(seed)] = {
            "seed": seed,
            "process_nonce_sha256": sha256_bytes(seed_nonce.encode("ascii")),
            "raw": _file_identity(raw_path, output),
            "record_sha256": record.get("record_sha256"),
            "summary": summary,
            "replay": _file_identity(
                output / "receipts" / f"seed-{seed}.replay.json", output
            ),
            "walker": _file_identity(
                output / "receipts" / f"seed-{seed}.walker.json", output
            ),
        }

    token = outcome_token(summaries, structural_valid=True)
    inventory_paths = sorted(
        path for path in output.rglob("*") if path.is_file()
    )
    inventory = [_file_identity(path, output) for path in inventory_paths]
    return {
        "schema_version": 1,
        "kind": PAYLOAD_KIND,
        "runner_kind": RUNNER_KIND,
        "authority": AUTHORITY,
        "candidate_outcome_token": token,
        "structural_valid": True,
        "head": gate.head,
        "tree": gate.tree,
        "source_commit": gate.source_commit,
        "qualification_commit": gate.qualification_commit,
        "manifest": gate.manifest_identity,
        "qualification": gate.qualification_identity,
        "qualification_evidence": gate.qualification_evidence_identity,
        "qualification_fixture": gate.qualification_fixture_identity,
        "built_review": gate.built_review_identity,
        "run_nonce_sha256": sha256_bytes(run_nonce.encode("ascii")),
        "scoring_seeds": list(SCORING_SEEDS),
        "seed_records": seed_records,
        "inventory_before_result": inventory,
        "ceiling": {
            "positive_scope": "bounded_static_associative_storage_only",
            "active_retention": False,
            "working_memory": False,
            "sequence_or_plan_memory": False,
            "integrated_living_mind": False,
            "claim_credit": False,
            "rung_credit": False,
            "integration_credit": False,
            "production_credit": False,
        },
    }


def _failure_record(
    gate: ExecutionGate,
    run_nonce: str,
    error: BaseException,
    output: Path,
) -> dict[str, Any]:
    partial_inventory = [
        _file_identity(path, output)
        for path in sorted(item for item in output.rglob("*") if item.is_file())
    ]
    return {
        "schema_version": 1,
        "kind": FAILURE_DETAIL_KIND,
        "runner_kind": RUNNER_KIND,
        "authority": AUTHORITY,
        "outcome_token": "RUN_INVALID",
        "structural_valid": False,
        "head": gate.head,
        "tree": gate.tree,
        "source_commit": gate.source_commit,
        "qualification_commit": gate.qualification_commit,
        "manifest": gate.manifest_identity,
        "qualification": gate.qualification_identity,
        "qualification_evidence": gate.qualification_evidence_identity,
        "qualification_fixture": gate.qualification_fixture_identity,
        "built_review": gate.built_review_identity,
        "run_nonce_sha256": sha256_bytes(run_nonce.encode("ascii")),
        "error_type": type(error).__name__,
        "error": str(error),
        "preserved_partial_inventory": partial_inventory,
        "ceiling": {
            "claim_credit": False,
            "rung_credit": False,
            "integration_credit": False,
            "production_credit": False,
        },
    }


def _seal_output(output: Path) -> None:
    for path in output.rglob("*"):
        if path.is_file() and not path.is_symlink():
            os.chmod(path, 0o444)
    directories = sorted(
        (path for path in output.rglob("*") if path.is_dir()),
        key=lambda path: len(path.parts),
        reverse=True,
    )
    for directory in directories:
        descriptor = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
        os.chmod(directory, 0o555)
    descriptor = os.open(output, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    os.chmod(output, 0o555)
    parent = os.open(output.parent, os.O_RDONLY)
    try:
        os.fsync(parent)
    finally:
        os.close(parent)


def _sealed_output_inventory(output: Path) -> list[dict[str, Any]]:
    if stat.S_IMODE(output.stat(follow_symlinks=False).st_mode) != 0o555:
        raise RetentionCohortError("sealed output root is not mode 0555")
    inventory: list[dict[str, Any]] = []
    for path in sorted(output.rglob("*")):
        mode = path.stat(follow_symlinks=False).st_mode
        if path.is_symlink():
            raise RetentionCohortError("sealed output contains a symbolic link")
        if stat.S_ISDIR(mode):
            if stat.S_IMODE(mode) != 0o555:
                raise RetentionCohortError("sealed output contains a writable directory")
            continue
        if not stat.S_ISREG(mode) or stat.S_IMODE(mode) != 0o444:
            raise RetentionCohortError("sealed output contains a non-immutable file")
        identity = _file_identity(path, output)
        identity["mode"] = "0444"
        inventory.append(identity)
    return inventory


def _terminal_record(
    *,
    gate: ExecutionGate,
    claim: GlobalClaim,
    run_nonce: str,
    phase: str,
    outcome_token_value: str,
    payload: Mapping[str, Any] | None,
    failure: Mapping[str, Any] | None,
    inventory: list[dict[str, Any]] | None,
) -> dict[str, Any]:
    if (phase == "completed") != (payload is not None and failure is None):
        raise RetentionCohortError("terminal success/failure payload is ambiguous")
    if phase not in {"completed", "failed"}:
        raise RetentionCohortError("terminal phase is invalid")
    if phase == "failed" and (outcome_token_value != "RUN_INVALID" or failure is None):
        raise RetentionCohortError("failed terminal must be RUN_INVALID")
    return {
        "schema_version": 1,
        "kind": GLOBAL_TERMINAL_KIND,
        "authority": AUTHORITY,
        "phase": phase,
        "outcome_token": outcome_token_value,
        "cohort_id": claim.cohort_id,
        "head": gate.head,
        "tree": gate.tree,
        "source_cohort_sha256": sha256_bytes(canonical_bytes(gate.manifest["sources"])),
        "output_directory": str(claim.output),
        "run_nonce_sha256": sha256_bytes(run_nonce.encode("ascii")),
        "payload": payload,
        "failure": failure,
        "sealed_output_inventory": inventory,
        "sealed_output_inventory_sha256": (
            sha256_bytes(canonical_bytes(inventory)) if inventory is not None else None
        ),
        "seal_policy": "files-0444-directories-0555-before-positive-terminal",
    }


def _validate_terminal_value(
    claim: GlobalClaim,
    expected: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate a terminal and its sealed evidence before name publication."""

    if claim.claim_path.is_symlink():
        raise RetentionCohortError("global claim traverses a symbolic link")
    claim_raw = claim.claim_path.read_bytes()
    if sha256_bytes(claim_raw) != claim.claim_sha256:
        raise RetentionCohortError("global claim changed after cohort ownership")
    claim_value = _strict_json(claim_raw, "global claim", canonical_line=True)
    actual = dict(expected)
    required = {
        "schema_version",
        "kind",
        "authority",
        "phase",
        "outcome_token",
        "cohort_id",
        "head",
        "tree",
        "source_cohort_sha256",
        "output_directory",
        "run_nonce_sha256",
        "payload",
        "failure",
        "sealed_output_inventory",
        "sealed_output_inventory_sha256",
        "seal_policy",
    }
    _exact_keys(actual, required, "global final terminal")
    if (
        actual["schema_version"] != 1
        or actual["kind"] != GLOBAL_TERMINAL_KIND
        or actual["authority"] != AUTHORITY
        or actual["cohort_id"] != claim.cohort_id
        or actual["output_directory"] != str(claim.output)
        or actual["head"] != claim_value.get("head")
        or actual["tree"] != claim_value.get("tree")
        or actual["source_cohort_sha256"]
        != claim_value.get("source_cohort_sha256")
        or actual["run_nonce_sha256"] != claim_value.get("run_nonce_sha256")
    ):
        raise RetentionCohortError("global terminal identity is invalid")
    if actual["phase"] == "completed":
        if (
            actual["failure"] is not None
            or not isinstance(actual["payload"], dict)
            or not isinstance(actual["sealed_output_inventory"], list)
        ):
            raise RetentionCohortError("completed terminal has ambiguous payloads")
        inventory = _sealed_output_inventory(claim.output)
        if (
            actual["sealed_output_inventory"] != inventory
            or actual["sealed_output_inventory_sha256"]
            != sha256_bytes(canonical_bytes(inventory))
        ):
            raise RetentionCohortError("completed terminal inventory does not match sealed bytes")
        payload_identity = actual["payload"]
        _exact_keys(payload_identity, {"path", "bytes", "sha256"}, "terminal payload")
        if payload_identity["path"] != "cohort_payload.json":
            raise RetentionCohortError("terminal payload path is not canonical")
        payload_path = claim.output / "cohort_payload.json"
        if _file_identity(payload_path, claim.output) != payload_identity:
            raise RetentionCohortError("terminal payload identity mismatch")
        payload = _strict_json(payload_path.read_bytes(), "cohort payload", canonical_line=True)
        if (
            payload.get("kind") != PAYLOAD_KIND
            or payload.get("candidate_outcome_token") != actual["outcome_token"]
            or payload.get("head") != actual["head"]
            or payload.get("tree") != actual["tree"]
        ):
            raise RetentionCohortError("terminal outcome disagrees with the sealed payload")
    elif (
        actual["phase"] != "failed"
        or actual["outcome_token"] != "RUN_INVALID"
        or actual["payload"] is not None
        or not isinstance(actual["failure"], dict)
        or actual["sealed_output_inventory"] is not None
        or actual["sealed_output_inventory_sha256"] is not None
    ):
        raise RetentionCohortError("global terminal is neither a valid success nor failure")
    return actual


def _validate_final_terminal(
    claim: GlobalClaim,
    expected: Mapping[str, Any],
) -> dict[str, Any]:
    if claim.final_path.is_symlink():
        raise RetentionCohortError("global terminal traverses a symbolic link")
    final_mode = claim.final_path.stat(follow_symlinks=False).st_mode
    if not stat.S_ISREG(final_mode) or stat.S_IMODE(final_mode) != 0o444:
        raise RetentionCohortError("global terminal is not an immutable regular file")
    actual = _strict_json(
        claim.final_path.read_bytes(), "global final terminal", canonical_line=True
    )
    if actual != dict(expected):
        raise RetentionCohortError("global terminal bytes disagree with the in-memory decision")
    return _validate_terminal_value(claim, actual)


def run(
    *,
    manifest_path: Path,
    qualification_path: Path,
    qualification_evidence_path: Path,
    qualification_fixture_path: Path,
    built_review_path: Path,
    output: Path,
) -> dict[str, Any]:
    # This call is deliberately first.  A failed gate must not create even an
    # empty output directory and must never expose the scoring tuple to a build.
    gate = _validate_execution_gate(
        manifest_path,
        qualification_path,
        qualification_evidence_path,
        qualification_fixture_path,
        built_review_path,
    )
    canonical_output = _validate_output_target(output)
    run_nonce = secrets.token_hex(32)
    if HEX64.fullmatch(run_nonce) is None:
        raise RetentionCohortError("OS randomness returned a malformed ownership nonce")
    claim = _claim_global_cohort(gate, output=canonical_output, run_nonce=run_nonce)
    try:
        _claim_output(canonical_output, gate, run_nonce)
        result = _execute_cohort(
            gate, manifest_path, canonical_output, run_nonce, claim
        )
        payload_path = canonical_output / "cohort_payload.json"
        _write_json(payload_path, result)
        _seal_output(canonical_output)
        inventory = _sealed_output_inventory(canonical_output)
        terminal = _terminal_record(
            gate=gate,
            claim=claim,
            run_nonce=run_nonce,
            phase="completed",
            outcome_token_value=result["candidate_outcome_token"],
            payload=_file_identity(payload_path, canonical_output),
            failure=None,
            inventory=inventory,
        )
        terminal = _publish_global_terminal(claim, terminal)
    except BaseException as error:
        detail_identity = None
        try:
            if canonical_output.is_dir() and not canonical_output.is_symlink():
                detail_path = canonical_output / "cohort_failure_detail.json"
                if not detail_path.exists():
                    _write_json(
                        detail_path,
                        _failure_record(gate, run_nonce, error, canonical_output),
                    )
                    detail_identity = _file_identity(detail_path, canonical_output)
                try:
                    _seal_output(canonical_output)
                except BaseException:
                    pass
        except BaseException:
            pass
        failure_terminal = _terminal_record(
            gate=gate,
            claim=claim,
            run_nonce=run_nonce,
            phase="failed",
            outcome_token_value="RUN_INVALID",
            payload=None,
            failure={
                "error_type": type(error).__name__,
                "error": str(error),
                "detail": detail_identity,
            },
            inventory=None,
        )
        try:
            _publish_global_terminal(claim, failure_terminal)
        except BaseException:
            # The original global terminal already says RUN_INVALID.  Never
            # mask the initiating failure and never retry the scoring cohort.
            pass
        if isinstance(error, RetentionCohortError):
            raise
        raise RetentionCohortError(f"cohort failed: {type(error).__name__}: {error}") from error
    return terminal


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--qualification-receipt", type=Path, required=True)
    parser.add_argument("--qualification-evidence", type=Path, required=True)
    parser.add_argument("--qualification-fixture", type=Path, required=True)
    parser.add_argument("--built-review-receipt", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = run(
            manifest_path=args.manifest,
            qualification_path=args.qualification_receipt,
            qualification_evidence_path=args.qualification_evidence,
            qualification_fixture_path=args.qualification_fixture,
            built_review_path=args.built_review_receipt,
            output=args.output_dir,
        )
    except RetentionCohortError as error:
        print(f"RETENTION-COHORT-RUNNER-REFUSED: {error}", file=sys.stderr)
        return 1
    print(
        canonical_bytes(
            {
                "kind": result["kind"],
                "outcome_token": result["outcome_token"],
                "phase": result["phase"],
                "cohort_id": result["cohort_id"],
            }
        ).decode("utf-8")
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
