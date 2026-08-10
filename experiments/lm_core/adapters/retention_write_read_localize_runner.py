#!/usr/bin/env python3
"""Manifest, qualification, and one-shot runner for write/read localization.

The manifest is generated only from a clean committed implementation.  The
qualification path can use only the burned seed.  The run path has no seed,
pilot, resume, or overwrite option and consumes one repository-global cohort
claim before evaluating the frozen three-seed cohort.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import stat
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

import numpy as np

# The inherited retention input module intentionally imports ``rig`` as the
# standalone chassis module.  Make that frozen import resolvable when this
# runner is launched as ``python -m`` from the repository root.
_BOOTSTRAP_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(_BOOTSTRAP_ROOT / "experiments/lm_core"))

from .retention_write_read_localize import (
    OUTCOME_TOKENS,
    PROTOCOL_ID,
    QUALIFICATION_SEED,
    SCORING_SEEDS,
    canonical_bytes,
    evaluate_seed,
    outcome_token,
    qualification,
    replay_seed_result,
    sha256_bytes,
)


ROOT = _BOOTSTRAP_ROOT
RUNNER_PATH = "experiments/lm_core/adapters/retention_write_read_localize_runner.py"
MANIFEST_PATH = "experiments/lm_core/dev/RETENTION_WRITE_READ_LOCALIZE_1_MANIFEST.json"
QUALIFICATION_PATH = "experiments/lm_core/dev/RETENTION_WRITE_READ_LOCALIZE_1_QUALIFICATION.json"
REVIEW_PATH = "experiments/lm_core/dev/RETENTION_WRITE_READ_LOCALIZE_1_BUILT_REVIEW.json"
OUTPUT_PATH = Path("/tmp/lm-core-retention-write-read-localize-1-official-v1")
MODULE = "experiments.lm_core.adapters.retention_write_read_localize_runner"
AUTHORITY = "development_only_no_claim_packet_capability_rung_or_integration_credit"
MANIFEST_KIND = "lm_core_retention_write_read_localize_manifest_v1"
QUALIFICATION_KIND = "lm_core_retention_write_read_localize_qualification_v1"
REVIEW_KIND = "lm_core_retention_write_read_localize_built_review_v1"
PAYLOAD_KIND = "lm_core_retention_write_read_localize_payload_v1"
TERMINAL_KIND = "lm_core_retention_write_read_localize_terminal_v1"

PROTOCOL_PINS = (
    (
        "experiments/lm_core/dev/RETENTION_WRITE_READ_LOCALIZE_1_PREREG.md",
        "e3b2b980aaedb766343d07ea78f0514fc2058c18",
    ),
    (
        "experiments/lm_core/dev/RETENTION_WRITE_READ_LOCALIZE_1_V1_1_AMENDMENT.md",
        "c2c61cb1e57e968c37e8dc00e73cb675e71bebde",
    ),
)
SOURCE_PATHS = (
    "experiments/lm_core/__init__.py",
    "experiments/lm_core/adapters/__init__.py",
    "experiments/lm_core/rig.py",
    "experiments/lm_core/adapters/u1_body.py",
    "experiments/lm_core/adapters/u1_causal_seam.py",
    "experiments/lm_core/adapters/u1_substrate_seam.py",
    "experiments/lm_core/adapters/retention_inputs.py",
    "experiments/lm_core/adapters/retention_reader.py",
    "experiments/lm_core/adapters/retention_write_read_localize.py",
    RUNNER_PATH,
    "experiments/lm_core/tests/test_retention_write_read_localize.py",
    "experiments/lm_core/tests/test_retention_write_read_localize_runner.py",
)


class RunnerError(RuntimeError):
    """Custody or deterministic scientific execution failed closed."""


def _reject_constant(token: str) -> None:
    raise RunnerError(f"non-finite JSON token is forbidden: {token}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise RunnerError(f"duplicate JSON key is forbidden: {key}")
        result[key] = value
    return result


def strict_json(raw: bytes, label: str) -> dict[str, Any]:
    if not raw or not raw.endswith(b"\n") or raw.count(b"\n") != 1:
        raise RunnerError(f"{label} must be exactly one canonical JSON line")
    try:
        value = json.loads(
            raw[:-1].decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as error:
        raise RunnerError(f"{label} is not strict JSON: {error}") from error
    if not isinstance(value, dict) or canonical_bytes(value) + b"\n" != raw:
        raise RunnerError(f"{label} is not canonical JSON")
    return value


def _git(*args: str, input_bytes: bytes | None = None, check: bool = True) -> bytes:
    completed = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        input=input_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if check and completed.returncode != 0:
        raise RunnerError(
            f"git {' '.join(args)} failed: "
            f"{completed.stderr.decode('utf-8', errors='replace').strip()}"
        )
    return completed.stdout


def _clean() -> None:
    if _git("status", "--porcelain=v1", "--untracked-files=all"):
        raise RunnerError("worktree must be exactly clean")


def _identity_at(commit: str, relative: str) -> dict[str, Any]:
    if _git("cat-file", "-t", f"{commit}:{relative}").decode().strip() != "blob":
        raise RunnerError(f"{relative} is not a blob at {commit}")
    raw = _git("show", f"{commit}:{relative}")
    return {
        "path": relative,
        "commit": commit,
        "blob": _git("rev-parse", f"{commit}:{relative}").decode().strip(),
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
    }


def _file_identity(path: Path) -> dict[str, Any]:
    try:
        resolved = path.resolve(strict=True)
        relative = resolved.relative_to(ROOT.resolve()).as_posix()
    except (OSError, ValueError) as error:
        raise RunnerError("bound file must resolve inside the repository") from error
    if path.absolute() != ROOT / relative or path.is_symlink() or not path.is_file():
        raise RunnerError("bound file must be a literal regular repository path")
    raw = path.read_bytes()
    return {
        "path": relative,
        "blob": _git("hash-object", "--stdin", input_bytes=raw).decode().strip(),
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
    }


def _runtime_identity() -> dict[str, Any]:
    executable = Path(sys.executable).absolute()
    realpath = executable.resolve(strict=True)
    binary = realpath.read_bytes()
    numpy_file = Path(np.__file__).resolve(strict=True)
    numpy_raw = numpy_file.read_bytes()
    return {
        "python": {
            "executable": str(executable),
            "realpath": str(realpath),
            "version": sys.version,
            "bytes": len(binary),
            "sha256": sha256_bytes(binary),
        },
        "numpy": {
            "version": np.__version__,
            "module_file": str(numpy_file),
            "bytes": len(numpy_raw),
            "sha256": sha256_bytes(numpy_raw),
        },
        "environment": {
            "LANG": "C",
            "LC_ALL": "C",
            "PYTHONHASHSEED": "0",
            "PYTHONNOUSERSITE": "1",
            "TZ": "UTC",
        },
    }


def _commands(runtime: Mapping[str, Any]) -> dict[str, list[str]]:
    python = runtime["python"]["executable"]
    return {
        "qualification": [
            python,
            "-m",
            MODULE,
            "--qualify",
            "--manifest",
            str(ROOT / MANIFEST_PATH),
            "--output",
            str(ROOT / QUALIFICATION_PATH),
        ],
        "run": [
            python,
            "-m",
            MODULE,
            "--run",
            "--manifest",
            str(ROOT / MANIFEST_PATH),
            "--qualification",
            str(ROOT / QUALIFICATION_PATH),
            "--built-review",
            str(ROOT / REVIEW_PATH),
            "--output-dir",
            str(OUTPUT_PATH),
        ],
    }


def build_manifest() -> dict[str, Any]:
    _clean()
    head = _git("rev-parse", "HEAD").decode().strip()
    tree = _git("rev-parse", "HEAD^{tree}").decode().strip()
    runtime = _runtime_identity()
    return {
        "schema_version": 1,
        "kind": MANIFEST_KIND,
        "authority": AUTHORITY,
        "protocol_id": PROTOCOL_ID,
        "protocols": [_identity_at(commit, path) for path, commit in PROTOCOL_PINS],
        "implementation": {"commit": head, "tree": tree},
        "sources": [_identity_at(head, path) for path in SOURCE_PATHS],
        "runtime": runtime,
        "seeds": {
            "qualification": QUALIFICATION_SEED,
            "scoring": list(SCORING_SEEDS),
        },
        "commands": _commands(runtime),
        "output_directory": str(OUTPUT_PATH),
    }


def _validate_identity(identity: Any, *, commit: str | None = None) -> None:
    expected = {"path", "commit", "blob", "bytes", "sha256"}
    if not isinstance(identity, dict) or set(identity) != expected:
        raise RunnerError("source identity has unexpected fields")
    revision = commit if commit is not None else identity["commit"]
    if identity != _identity_at(revision, identity["path"]):
        raise RunnerError(f"source identity drift: {identity.get('path')}")
    current = ROOT / identity["path"]
    if not current.is_file() or current.is_symlink() or current.read_bytes() != _git(
        "show", f"{revision}:{identity['path']}"
    ):
        raise RunnerError(f"current source bytes drift: {identity['path']}")


def validate_manifest(value: Mapping[str, Any]) -> None:
    expected = {
        "schema_version",
        "kind",
        "authority",
        "protocol_id",
        "protocols",
        "implementation",
        "sources",
        "runtime",
        "seeds",
        "commands",
        "output_directory",
    }
    if set(value) != expected:
        raise RunnerError("manifest has unexpected fields")
    if (
        value["schema_version"] != 1
        or value["kind"] != MANIFEST_KIND
        or value["authority"] != AUTHORITY
        or value["protocol_id"] != PROTOCOL_ID
        or value["seeds"]
        != {"qualification": QUALIFICATION_SEED, "scoring": list(SCORING_SEEDS)}
        or value["output_directory"] != str(OUTPUT_PATH)
    ):
        raise RunnerError("manifest frozen identity drift")
    implementation = value["implementation"]
    if not isinstance(implementation, dict) or set(implementation) != {"commit", "tree"}:
        raise RunnerError("manifest implementation identity is malformed")
    commit = implementation["commit"]
    if _git("rev-parse", f"{commit}^{{tree}}").decode().strip() != implementation["tree"]:
        raise RunnerError("implementation tree drift")
    ancestry = subprocess.run(
        ["git", "merge-base", "--is-ancestor", commit, "HEAD"], cwd=ROOT, check=False
    )
    if ancestry.returncode != 0:
        raise RunnerError("implementation commit is not ancestral to HEAD")
    if not isinstance(value["protocols"], list) or len(value["protocols"]) != 2:
        raise RunnerError("manifest protocol cohort is incomplete")
    for identity, (path, pinned_commit) in zip(value["protocols"], PROTOCOL_PINS):
        if identity.get("path") != path or identity.get("commit") != pinned_commit:
            raise RunnerError("protocol identity order or commit drift")
        _validate_identity(identity)
    if not isinstance(value["sources"], list) or [item.get("path") for item in value["sources"]] != list(SOURCE_PATHS):
        raise RunnerError("manifest source cohort is incomplete or reordered")
    for identity in value["sources"]:
        if identity.get("commit") != commit:
            raise RunnerError("source is not bound to implementation commit")
        _validate_identity(identity, commit=commit)
    if value["runtime"] != _runtime_identity():
        raise RunnerError("runtime identity drift")
    if value["commands"] != _commands(value["runtime"]):
        raise RunnerError("authorized command drift")


def load_manifest(path: Path) -> dict[str, Any]:
    if path.absolute() != ROOT / MANIFEST_PATH:
        raise RunnerError("manifest path is not the frozen literal path")
    value = strict_json(path.read_bytes(), "manifest")
    validate_manifest(value)
    return value


def _write_new(path: Path, value: Mapping[str, Any], mode: int = 0o444) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = canonical_bytes(value) + b"\n"
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    with os.fdopen(descriptor, "wb") as handle:
        os.fchmod(handle.fileno(), mode)
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())


def write_manifest(path: Path) -> dict[str, Any]:
    if path.absolute() != ROOT / MANIFEST_PATH or path.exists():
        raise RunnerError("manifest output must be the absent frozen path")
    value = build_manifest()
    _write_new(path, value, 0o644)
    return value


def _committed_file(path: Path, head: str) -> dict[str, Any]:
    identity = _file_identity(path)
    relative = identity["path"]
    if _git("cat-file", "-t", f"{head}:{relative}").decode().strip() != "blob":
        raise RunnerError(f"{relative} is not committed at HEAD")
    committed = _git("show", f"{head}:{relative}")
    if committed != path.read_bytes():
        raise RunnerError(f"{relative} differs from HEAD")
    return identity


def run_qualification(manifest_path: Path, output: Path) -> dict[str, Any]:
    _clean()
    manifest = load_manifest(manifest_path)
    expected_argv = manifest["commands"]["qualification"]
    if [sys.executable, "-m", MODULE, *sys.argv[1:]] != expected_argv:
        raise RunnerError("qualification argv drift")
    if output.absolute() != ROOT / QUALIFICATION_PATH or output.exists():
        raise RunnerError("qualification output must be the absent frozen path")
    detail = qualification()
    if not detail["passed"] or detail["scoring_seed_execution_count"] != 0:
        raise RunnerError("burned-seed qualification failed")
    env = dict(manifest["runtime"]["environment"])
    completed = subprocess.run(
        [
            manifest["runtime"]["python"]["executable"],
            "-m",
            "unittest",
            "experiments.lm_core.tests.test_retention_write_read_localize",
            "experiments.lm_core.tests.test_retention_write_read_localize_runner",
            "-v",
        ],
        cwd=ROOT,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode != 0:
        raise RunnerError("focused qualification tests failed")
    head = _git("rev-parse", "HEAD").decode().strip()
    value = {
        "schema_version": 1,
        "kind": QUALIFICATION_KIND,
        "authority": AUTHORITY,
        "verdict": "PASS",
        "qualified_head": head,
        "qualified_tree": _git("rev-parse", "HEAD^{tree}").decode().strip(),
        "manifest": _committed_file(manifest_path, head),
        "qualification": detail,
        "tests": {
            "argv": [
                manifest["runtime"]["python"]["executable"],
                "-m",
                "unittest",
                "experiments.lm_core.tests.test_retention_write_read_localize",
                "experiments.lm_core.tests.test_retention_write_read_localize_runner",
                "-v",
            ],
            "exit": completed.returncode,
            "stdout_sha256": sha256_bytes(completed.stdout),
            "stderr_sha256": sha256_bytes(completed.stderr),
        },
    }
    _write_new(output, value, 0o444)
    return value


def _validate_qualification(value: Mapping[str, Any], manifest_path: Path) -> None:
    expected = {
        "schema_version",
        "kind",
        "authority",
        "verdict",
        "qualified_head",
        "qualified_tree",
        "manifest",
        "qualification",
        "tests",
    }
    if (
        set(value) != expected
        or value["schema_version"] != 1
        or value["kind"] != QUALIFICATION_KIND
        or value["authority"] != AUTHORITY
        or value["verdict"] != "PASS"
        or value["qualification"].get("root_seed") != QUALIFICATION_SEED
        or value["qualification"].get("scoring_seed_execution_count") != 0
        or value["qualification"].get("passed") is not True
        or value["tests"].get("exit") != 0
    ):
        raise RunnerError("qualification receipt is not a frozen PASS")
    if value["manifest"] != _file_identity(manifest_path):
        raise RunnerError("qualification manifest binding drift")
    if _git("rev-parse", f"{value['qualified_head']}^{{tree}}").decode().strip() != value["qualified_tree"]:
        raise RunnerError("qualification commit/tree drift")


def _validate_review(
    value: Mapping[str, Any], qualification_path: Path, manifest_path: Path
) -> None:
    expected = {
        "schema_version",
        "kind",
        "authority",
        "verdict",
        "reviewer",
        "reviewed_head",
        "reviewed_tree",
        "manifest",
        "qualification",
        "findings",
        "punches",
    }
    if (
        set(value) != expected
        or value["schema_version"] != 1
        or value["kind"] != REVIEW_KIND
        or value["authority"] != AUTHORITY
        or value["verdict"] != "PASS"
        or value["findings"] != []
        or value["punches"] != []
        or not isinstance(value["reviewer"], dict)
        or value["reviewer"].get("independent") is not True
        or value["reviewer"].get("fresh_context") is not True
        or value["manifest"] != _file_identity(manifest_path)
        or value["qualification"] != _file_identity(qualification_path)
    ):
        raise RunnerError("built review is not an exact unpunched independent PASS")
    if _git("rev-parse", f"{value['reviewed_head']}^{{tree}}").decode().strip() != value["reviewed_tree"]:
        raise RunnerError("built-review head/tree drift")


def scientific_cohort_id() -> str:
    return sha256_bytes(
        canonical_bytes(
            {
                "protocol_id": PROTOCOL_ID,
                "protocol_commits": [commit for _, commit in PROTOCOL_PINS],
                "scoring_seeds": list(SCORING_SEEDS),
                "trials": 120,
            }
        )
    )


def _common_claim_paths() -> tuple[Path, Path]:
    raw = _git("rev-parse", "--git-common-dir").decode().strip()
    common = Path(raw)
    if not common.is_absolute():
        common = ROOT / common
    common = common.resolve(strict=True)
    base = common / "foundation-consumptions" / "scientific-cohorts"
    base.mkdir(mode=0o700, parents=True, exist_ok=True)
    if base.is_symlink() or not base.is_dir():
        raise RunnerError("global claim directory is not a literal directory")
    cohort = scientific_cohort_id()
    return base / f"{cohort}.claim.json", base / f"{cohort}.terminal.json"


def _claim(head: str, tree: str) -> tuple[Path, Path, dict[str, Any]]:
    claim_path, terminal_path = _common_claim_paths()
    value = {
        "schema_version": 1,
        "kind": "lm_core_retention_write_read_localize_claim_v1",
        "authority": AUTHORITY,
        "cohort_id": scientific_cohort_id(),
        "phase": "claimed_incomplete",
        "default_outcome": "RUN_INVALID",
        "head": head,
        "tree": tree,
        "pid": os.getpid(),
    }
    try:
        _write_new(claim_path, value, 0o444)
    except FileExistsError as error:
        raise RunnerError("the frozen scoring cohort has already been consumed") from error
    return claim_path, terminal_path, value


def _seal_tree(output: Path) -> list[dict[str, Any]]:
    inventory: list[dict[str, Any]] = []
    for path in sorted(item for item in output.rglob("*") if item.is_file()):
        if path.is_symlink() or not stat.S_ISREG(path.stat(follow_symlinks=False).st_mode):
            raise RunnerError("output contains a non-regular file")
        os.chmod(path, 0o444)
        raw = path.read_bytes()
        inventory.append(
            {
                "path": path.relative_to(output).as_posix(),
                "bytes": len(raw),
                "sha256": sha256_bytes(raw),
                "mode": "0444",
            }
        )
    for directory in sorted(
        [item for item in output.rglob("*") if item.is_dir()],
        key=lambda item: len(item.parts),
        reverse=True,
    ):
        os.chmod(directory, 0o555)
    os.chmod(output, 0o555)
    return inventory


def _validate_sealed_tree(output: Path, inventory: Sequence[Mapping[str, Any]]) -> None:
    expected_paths = {item["path"] for item in inventory}
    actual_paths = {
        path.relative_to(output).as_posix()
        for path in output.rglob("*")
        if path.is_file()
    }
    if actual_paths != expected_paths:
        raise RunnerError("sealed output inventory path mismatch")
    for item in inventory:
        if set(item) != {"path", "bytes", "sha256", "mode"} or item["mode"] != "0444":
            raise RunnerError("sealed output inventory entry is malformed")
        path = output / item["path"]
        mode = path.stat(follow_symlinks=False).st_mode
        raw = path.read_bytes()
        if (
            path.is_symlink()
            or not stat.S_ISREG(mode)
            or stat.S_IMODE(mode) != 0o444
            or len(raw) != item["bytes"]
            or sha256_bytes(raw) != item["sha256"]
        ):
            raise RunnerError(f"sealed output file mismatch: {item['path']}")
    for directory in [output, *[item for item in output.rglob("*") if item.is_dir()]]:
        mode = directory.stat(follow_symlinks=False).st_mode
        if directory.is_symlink() or not stat.S_ISDIR(mode) or stat.S_IMODE(mode) != 0o555:
            raise RunnerError("sealed output directory mode mismatch")


def _require_absent_output(path: Path, expected: Path) -> None:
    if path != expected or not path.is_absolute() or path.exists():
        raise RunnerError("official output must be the absent frozen absolute path")


def run_scoring(
    manifest_path: Path,
    qualification_path: Path,
    review_path: Path,
    output: Path,
) -> dict[str, Any]:
    _clean()
    manifest = load_manifest(manifest_path)
    expected_argv = manifest["commands"]["run"]
    if [sys.executable, "-m", MODULE, *sys.argv[1:]] != expected_argv:
        raise RunnerError("official run argv drift")
    _require_absent_output(output, OUTPUT_PATH)
    qualification_value = strict_json(qualification_path.read_bytes(), "qualification")
    review_value = strict_json(review_path.read_bytes(), "built review")
    _validate_qualification(qualification_value, manifest_path)
    _validate_review(review_value, qualification_path, manifest_path)
    head = _git("rev-parse", "HEAD").decode().strip()
    tree = _git("rev-parse", "HEAD^{tree}").decode().strip()
    if _git("rev-parse", "HEAD^").decode().strip() != review_value["reviewed_head"]:
        raise RunnerError("built-review receipt must be the only child of reviewed HEAD")
    changed = _git("diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD").decode().splitlines()
    if changed != [REVIEW_PATH]:
        raise RunnerError("built-review commit must change exactly its receipt")
    claim_path, terminal_path, claim = _claim(head, tree)
    try:
        os.mkdir(output, 0o700)
    except OSError as error:
        raise RunnerError("official output could not be atomically claimed") from error
    (output / "seeds").mkdir(mode=0o700)
    (output / "replay").mkdir(mode=0o700)
    _write_new(
        output / "ownership.json",
        {
            "schema_version": 1,
            "kind": "lm_core_retention_write_read_localize_ownership_v1",
            "authority": AUTHORITY,
            "cohort_id": scientific_cohort_id(),
            "head": head,
            "tree": tree,
            "pid": os.getpid(),
            "claim_sha256": sha256_bytes(claim_path.read_bytes()),
        },
        0o444,
    )
    results: dict[str, Any] = {}
    replay: dict[str, Any] = {}
    for seed in SCORING_SEEDS:
        result = evaluate_seed(seed)
        raw = canonical_bytes(result) + b"\n"
        seed_path = output / "seeds" / f"seed_{seed}.json"
        descriptor = os.open(seed_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(descriptor, "wb") as handle:
            os.fchmod(handle.fileno(), 0o444)
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        results[str(seed)] = result
        retained = strict_json(seed_path.read_bytes(), f"seed {seed} result")
        replay[str(seed)] = replay_seed_result(retained)
        if replay[str(seed)]["root_seed"] != seed:
            raise RunnerError("replay seed identity drift")
        _write_new(output / "replay" / f"seed_{seed}.json", replay[str(seed)], 0o444)
    token = outcome_token(results, structural_valid=all(item["accepted"] for item in replay.values()))
    if token not in OUTCOME_TOKENS:
        raise RunnerError("outcome token is outside the frozen vocabulary")
    summaries = {seed: result["summary"] for seed, result in results.items()}
    payload = {
        "schema_version": 1,
        "kind": PAYLOAD_KIND,
        "authority": AUTHORITY,
        "cohort_id": scientific_cohort_id(),
        "head": head,
        "tree": tree,
        "outcome": token,
        "scoring_seeds": list(SCORING_SEEDS),
        "seed_summaries": summaries,
        "replay": replay,
        "credit": {
            "claim": False,
            "packet": False,
            "capability": False,
            "rung": False,
            "integration": False,
            "independent_validation": False,
        },
    }
    _write_new(output / "payload.json", payload, 0o444)
    _write_new(
        output / "COMPLETED.json",
        {
            "schema_version": 1,
            "kind": "lm_core_retention_write_read_localize_completed_v1",
            "cohort_id": scientific_cohort_id(),
            "outcome": token,
            "payload_sha256": sha256_bytes((output / "payload.json").read_bytes()),
        },
        0o444,
    )
    inventory = _seal_tree(output)
    _validate_sealed_tree(output, inventory)
    terminal = {
        "schema_version": 1,
        "kind": TERMINAL_KIND,
        "authority": AUTHORITY,
        "cohort_id": scientific_cohort_id(),
        "phase": "completed",
        "outcome": token,
        "head": head,
        "tree": tree,
        "claim_sha256": sha256_bytes(claim_path.read_bytes()),
        "output_directory": str(output),
        "payload_sha256": sha256_bytes((output / "payload.json").read_bytes()),
        "inventory": inventory,
    }
    _write_new(terminal_path, terminal, 0o444)
    return terminal


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write-manifest", action="store_true")
    mode.add_argument("--qualify", action="store_true")
    mode.add_argument("--run", action="store_true")
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--qualification", type=Path)
    parser.add_argument("--built-review", type=Path)
    parser.add_argument("--output-dir", type=Path)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.write_manifest:
            if any(
                value is not None
                for value in (
                    args.manifest,
                    args.output,
                    args.qualification,
                    args.built_review,
                    args.output_dir,
                )
            ):
                raise RunnerError("manifest mode accepts no additional arguments")
            value = write_manifest(ROOT / MANIFEST_PATH)
            print(f"WRITE-READ-LOCALIZE-MANIFEST {sha256_bytes(canonical_bytes(value))}")
        elif args.qualify:
            if (
                args.manifest is None
                or args.output is None
                or any(value is not None for value in (args.qualification, args.built_review, args.output_dir))
            ):
                raise RunnerError("qualification arguments are incomplete or excessive")
            value = run_qualification(args.manifest, args.output)
            print(f"WRITE-READ-LOCALIZE-QUALIFICATION {value['verdict']}")
        else:
            if (
                args.manifest is None
                or args.qualification is None
                or args.built_review is None
                or args.output_dir is None
                or args.output is not None
            ):
                raise RunnerError("run arguments are incomplete or excessive")
            value = run_scoring(
                args.manifest, args.qualification, args.built_review, args.output_dir
            )
            print(f"WRITE-READ-LOCALIZE {value['outcome']}")
    except (RunnerError, OSError, ValueError, FloatingPointError) as error:
        sys.stderr.write(f"WRITE-READ-LOCALIZE-REFUSED: {error}\n")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
