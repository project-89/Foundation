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
either receipt.  After the gate, it claims one absent directory atomically,
invokes the causal seam at most once for each frozen seed, independently runs
the numeric replay and structural walker, and emits one immutable canonical
result.  Every partial failure is retained and is always ``RUN_INVALID``.

The strongest expressible positive result is bounded static associative
storage.  No outcome grants claim, rung, integration, active-retention,
working-memory, sequence, plan, or production credit.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import secrets
import stat
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Sequence

from .retention_manifest import RetentionManifestError, load_manifest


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

RUNNER_KIND = "lm_core_retention_cohort_runner_v1_6"
QUALIFICATION_KIND = "lm_core_retention_qualification_receipt_v1_6"
BUILT_REVIEW_KIND = "lm_core_retention_built_review_receipt_v1_6"
RESULT_KIND = "lm_core_retention_cohort_result_v1_6"
FAILURE_KIND = "lm_core_retention_cohort_failure_v1_6"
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
    built_review_identity: Mapping[str, Any]
    qualification: Mapping[str, Any]
    built_review: Mapping[str, Any]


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
    checks = _exact_keys(
        top["qualification"],
        {
            "fixture_only",
            "synthetic_control_passed",
            "required_mutants_rejected",
            "scoring_seed_execution_count",
        },
        "qualification checks",
    )
    if (
        checks["fixture_only"] is not True
        or checks["synthetic_control_passed"] is not True
        or checks["required_mutants_rejected"] is not True
        or type(checks["scoring_seed_execution_count"]) is not int
        or checks["scoring_seed_execution_count"] != 0
    ):
        raise RetentionCohortError("qualification did not remain synthetic and scoring-free")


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
            "qualification",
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
    _exact_keys(
        top["qualification"], {"path", "blob", "bytes", "sha256"},
        "reviewed qualification",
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


def _validate_execution_gate(
    manifest_path: Path,
    qualification_path: Path,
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
    built_review_identity = _committed_identity(
        built_review_path, head, "built-review receipt"
    )
    qualification = _strict_json(
        qualification_path.read_bytes(), "qualification receipt", canonical_line=True
    )
    built_review = _strict_json(
        built_review_path.read_bytes(), "built-review receipt", canonical_line=True
    )
    _validate_qualification_shape(qualification)
    _validate_built_review_shape(built_review)

    qualification_relative = qualification_identity["path"]
    built_review_relative = built_review_identity["path"]
    if _changed_paths(review_parent) != [qualification_relative]:
        raise RetentionCohortError("Q must introduce only the qualification receipt")
    if _changed_paths(head) != [built_review_relative]:
        raise RetentionCohortError("R must introduce only the built-review receipt")
    if _object_exists(f"{source_commit}:{qualification_relative}"):
        raise RetentionCohortError("qualification receipt existed before Q")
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
        built_review["qualification"], qualification_identity,
        "reviewed qualification receipt",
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
        built_review_identity=built_review_identity,
        qualification=qualification,
        built_review=built_review,
    )


def _write_immutable(path: Path, raw: bytes) -> None:
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        # Partial bytes are a custody scar.  Never erase or overwrite them.
        raise


def _write_json(path: Path, value: Mapping[str, Any]) -> None:
    _write_immutable(path, canonical_bytes(value) + b"\n")


def _claim_output(path: Path, gate: ExecutionGate, run_nonce: str) -> None:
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
    try:
        os.mkdir(canonical, 0o700)
    except FileExistsError as error:
        raise RetentionCohortError("output directory must be absent; no resume or overwrite") from error
    for name in ("raw", "receipts", "logs"):
        os.mkdir(canonical / name, 0o700)
    _write_json(
        canonical / "ownership.json",
        {
            "schema_version": 1,
            "kind": "lm_core_retention_atomic_ownership_v1_6",
            "authority": AUTHORITY,
            "run_nonce": run_nonce,
            "pid": os.getpid(),
            "head": gate.head,
            "tree": gate.tree,
            "output_directory": str(canonical),
        },
    )
    directory = os.open(canonical, os.O_RDONLY)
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
        coordinator_argv = [
            interpreter,
            "-m",
            "adapters.retention_causal_seam",
            "--seed",
            str(seed),
            "--process-nonce",
            seed_nonce,
            "--manifest",
            str(manifest_path.resolve()),
            "--output",
            str(raw_path),
        ]
        coordinator = _invoke(
            stage="coordinator",
            seed=seed,
            argv=coordinator_argv,
            cwd=Path(runtime["cwd"]),
            environment=environment,
            output=output,
        )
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
        "kind": RESULT_KIND,
        "runner_kind": RUNNER_KIND,
        "authority": AUTHORITY,
        "outcome_token": token,
        "structural_valid": True,
        "head": gate.head,
        "tree": gate.tree,
        "source_commit": gate.source_commit,
        "qualification_commit": gate.qualification_commit,
        "manifest": gate.manifest_identity,
        "qualification": gate.qualification_identity,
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
        "kind": FAILURE_KIND,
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


def run(
    *,
    manifest_path: Path,
    qualification_path: Path,
    built_review_path: Path,
    output: Path,
) -> dict[str, Any]:
    # This call is deliberately first.  A failed gate must not create even an
    # empty output directory and must never expose the scoring tuple to a build.
    gate = _validate_execution_gate(
        manifest_path, qualification_path, built_review_path
    )
    run_nonce = secrets.token_hex(32)
    if HEX64.fullmatch(run_nonce) is None:
        raise RetentionCohortError("OS randomness returned a malformed ownership nonce")
    _claim_output(output, gate, run_nonce)
    try:
        result = _execute_cohort(gate, manifest_path, output, run_nonce)
        _write_json(output / "cohort_result.json", result)
    except BaseException as error:
        try:
            _write_json(
                output / "cohort_failure.json",
                _failure_record(gate, run_nonce, error, output),
            )
        finally:
            _seal_output(output)
        if isinstance(error, RetentionCohortError):
            raise
        raise RetentionCohortError(f"cohort failed: {type(error).__name__}: {error}") from error
    _seal_output(output)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--qualification-receipt", type=Path, required=True)
    parser.add_argument("--built-review-receipt", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = run(
            manifest_path=args.manifest,
            qualification_path=args.qualification_receipt,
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
                "structural_valid": result["structural_valid"],
            }
        ).decode("utf-8")
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
