#!/usr/bin/env python3
"""Fail-closed OPS-DOMAIN-ROLE-SCOPE v1.2 execution runner.

Authorship may invoke only ``self-check``.  Every other mode is deliberately
separated behind explicit lifecycle, clone, and output arguments.
"""

from __future__ import annotations

import argparse
import base64
import copy
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import stat as stat_module
import subprocess
import sys
import tempfile
from typing import Any, Callable, Iterable


PACKET_ID = "OPS-DOMAIN-ROLE-SCOPE"
TARGET_COMMIT = "3d64adc738d34338ddd364f79c0169fc9875b4cf"
TARGET_TREE = "4ffb9dab6d34ce5cc5f9cf32acc4e89ff9fb7f0a"
STRICT_LINE = "PROGRAM CHECK PASS: 29 claims, 11 packets, 205 events, 18 organs, 189 Lean nodes"
PYTHON = "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/bin/python"
GIT = "/opt/homebrew/bin/git"
CONTRACT_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_CONTRACT_AMENDMENT_V1_2_2026-07-19.json"
RUNNER_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_RUNNER_V1_2_2026-07-19.py"
REPORT_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_CLOSEOUT_SOFTWARE_REFEREE_V1_2_2026-07-19.md"
PREFLIGHT_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_PREFLIGHT_V1_2_2026-07-19.json"
LOG_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_LOG_V1_2_2026-07-19.json"
VERDICT_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_VERDICT_V1_2_2026-07-19.json"
INCIDENT_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_INCIDENT_V1_2_2026-07-19.json"
ADJUDICATION_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_ADJUDICATION_V1_2_2026-07-19.md"
PACKET_PATH = "program/packets/OPS-DOMAIN-ROLE-SCOPE.json"
BASE_RECEIPT_ID = "20260718T214745Z-OPS-DOMAIN-ROLE-SCOPE-artifact-97d065d40381"
BASE_EXECUTION_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_MANIFEST_V1_0_2026-07-18.json"
BASE_EXECUTION_COMMIT = "9f616e6f09f1d3d72a689164cd0d3c955dcfa2d0"
BASE_EXECUTION_BYTES = 12979
BASE_EXECUTION_SHA256 = "71f27e00b8d1ee339e90eedaf2bc33ada7ee77b8e3d292afd6ee26b3d1ba5ebf"
V1_1_CONTRACT_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_CONTRACT_AMENDMENT_V1_1_2026-07-18.json"
V1_1_RUNNER_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_RUNNER_V1_1_2026-07-18.py"
V1_1_FATAL_REPORT_PATH = "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_CLOSEOUT_SOFTWARE_REFEREE_V1_1_2026-07-18.md"
V1_1_BUILDER_HANDOFF_COMMIT = "447fed2e08644d43fd7a07bae9d0fc2d5b99aaef"
V1_1_FATAL_REPORT_COMMIT = "c352e25a3829ab89605bb3484682002edb26a740"
V1_1_FATAL_REPORT_BYTES = 5511
V1_1_FATAL_REPORT_SHA256 = "693f393bd7c417356ad7d4bf18b4a5b8c2979cef9e7c036a98cb515938cea5dd"
V1_1_FATAL_REVIEW_ID = "20260719T020714Z-OPS-DOMAIN-ROLE-SCOPE-referee-5fb8f000370e"
V1_1_FATAL_REVIEW_INTRO = "527c8f04b0e7472e3cc8e54193972bfa67367b33"
V1_1_FATAL_REVIEW_CONTENT_SHA256 = "5fb8f000370ee9cb8fe6e1171dd1c570f350d35209642cef75f13f5a5a7a6bcb"
V1_1_FATAL_REVIEW_FILE_SHA256 = "8697063ac63be5498490de823b00e823f3b29e08a374bb5cfa94350cc2cfdff1"
V1_1_FATAL_TRANSITION_ID = "20260719T020822Z-OPS-DOMAIN-ROLE-SCOPE-transition-35c2e525451e"
V1_1_FATAL_TRANSITION_INTRO = V1_1_FATAL_REVIEW_INTRO
V1_1_FATAL_TRANSITION_CONTENT_SHA256 = "35c2e525451e2bc3b22e7f3dc6fae7ec9ba3ef8264e35d3442fc6bd2dbeae3ef"
V1_1_FATAL_TRANSITION_FILE_SHA256 = "c1b37edf22a39b8070c47a2e969c2b6d4ef51ae514afa3f2352822028d551e9b"
V1_1_FATAL_HANDOFF_ID = "20260719T020922Z-OPS-DOMAIN-ROLE-SCOPE-handoff-9fc5d165960f"
V1_1_FATAL_HANDOFF_INTRO = "f8e62da3a988d4d2ca9eebfb50613a071eb4c1cd"
V1_1_FATAL_HANDOFF_CONTENT_SHA256 = "9fc5d165960fae98720b31d2c612ba8e1f38cf63b1b0b3ed7ecf46921241368b"
V1_1_FATAL_HANDOFF_FILE_SHA256 = "f9271202c4babef5d0de7d72226c7e3a944dd8b5a8f9522968f8ec95c2229332"
OLD_BUILT = {
    "docs/DOMAIN_ROLE_SCOPE_SOFTWARE_MANIFEST_2026-07-17.json": (
        "20260718T003010Z-OPS-DOMAIN-ROLE-SCOPE-artifact-7442a33aa517",
        "verified",
    ),
    "docs/referee_transcripts/DOMAIN_ROLE_SCOPE_EXECUTION_CLOSEOUT_SOFTWARE_MANIFEST_V1_0_2026-07-18.json": (
        "20260718T214816Z-OPS-DOMAIN-ROLE-SCOPE-artifact-df1e82e31347",
        "present",
    ),
    V1_1_CONTRACT_PATH: (
        "20260719T014703Z-OPS-DOMAIN-ROLE-SCOPE-artifact-d672ae47cf2b",
        "present",
    ),
    V1_1_RUNNER_PATH: (
        "20260719T014746Z-OPS-DOMAIN-ROLE-SCOPE-artifact-f522561a96c4",
        "present",
    ),
}
NEW_BUILT_KINDS = {
    CONTRACT_PATH: "domain-role-scope-execution-contract-amendment-v1.2",
    RUNNER_PATH: "domain-role-scope-execution-runner-v1.2",
}
EVENT_TOP_KEYS = {
    "actor",
    "at",
    "branch",
    "commit",
    "content_sha256",
    "id",
    "kind",
    "packet",
    "payload",
    "schema_version",
}
HEX40 = re.compile(r"[0-9a-f]{40}\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
EVENT_ID = re.compile(r"[0-9]{8}T[0-9]{6}Z-OPS-DOMAIN-ROLE-SCOPE-[a-z_]+-[0-9a-f]{12}\Z")
TIMESTAMP = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?Z\Z")
FROZEN_REPOSITORY_FILES = {
    "foundationctl": (259385, "1a0dfec2339e1f04136240b947c75047d58911c39e5c3101c298ef4b11d6a487"),
    "program/policy.json": (9633, "3d120a85d1fb3e3a764da42ec42ba2e996ed271d8c05823a2a6be3601840c6e1"),
    "program/schema/event.schema.json": (831, "4f9d7ba3a872b1eb1b3ceb0e795dc67325f1f0500b23d23d90e9cc27e12c4158"),
    "program/schema/packet.schema.json": (3792, "2035a574de011fd1730ec767c6a808e407e2490d73d82540c3b0531bd75e980c"),
    "tests/test_foundationctl_integration.py": (73605, "1de10c56cb2f5ff4618846578f80bf351b0ff57229cdfb972c670b6fa225c24c"),
    "program/README.md": (11920, "c7d1149558680d81566349fa2417d8c55bd6ed3bacf63ef5b3f2f18f54b180ea"),
}
PYTHON_REAL = "/Users/parzival/.pyenv/versions/3.11.7/bin/python3.11"
PYTHON_BYTES = 33816
PYTHON_SHA256 = "6999015a1fc8a43b8fe5381135cd1b49b0349a77b9717fae9f92d58fd662a8ab"
PYTHON_VERSION = "3.11.7"
PYTHON_VERSION_LONG = (
    "3.11.7 (main, Jan 13 2024, 11:55:36) [Clang 15.0.0 (clang-1500.1.0.2.5)]"
)
PYTHON_CACHE_TAG = "cpython-311"
PYTHON_SOABI = "cpython-311-darwin"
PYTHON_VENV_PREFIX = "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv"
PYTHON_BASE_PREFIX = "/Users/parzival/.pyenv/versions/3.11.7"
PIP_VERSION = "25.3"
PYVENV_CFG = "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/coherence_lattice/.venv/pyvenv.cfg"
PYVENV_BYTES = 336
PYVENV_SHA256 = "8118e5c297f7f33d66eb737e894732b8de72c196ac6dec075608263ad75bf098"
HOST_OPERATING_SYSTEM = "macOS 15.6.1 build 24G90"
HOST_ARCHITECTURE = "arm64"
HOST_PLATFORM_STRING = "macOS-15.6.1-arm64-arm-64bit"
GIT_VERSION_STDOUT = b"git version 2.44.0\n"
PROCESS_DENY_PATTERNS = (
    "ci/check.sh",
    "lake build",
    "Tools/GenViews",
    "Tools.GenViews",
    "test_role_scoped_non_promoting_domain_architect_is_confined_and_revoked",
    "foundationctl check --strict",
)
FORBIDDEN_GIT_ENV = (
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_COMMON_DIR",
    "GIT_DIR",
    "GIT_OBJECT_DIRECTORY",
    "GIT_REPLACE_REF_BASE",
    "GIT_WORK_TREE",
)
COMMANDS = (
    (
        PYTHON,
        "-m",
        "unittest",
        "tests.test_foundationctl_integration.ControlPlaneIntegrationTests.test_role_scoped_non_promoting_domain_architect_is_confined_and_revoked",
    ),
    ("./foundationctl", "check", "--strict"),
)
COMMAND_NAMES = ("focused-domain-role-scope-regression", "strict-program-check")
COMMAND_TIMEOUTS_SECONDS = (1800, 300)
PRESERVED_V1_0_COMMANDS = (
    {
        "argv": list(COMMANDS[0]),
        "capture": "Redirect stdout and stderr separately to fresh temporary raw files; record exit code without set -e truncation.",
        "display_command": "python -m unittest tests.test_foundationctl_integration.ControlPlaneIntegrationTests.test_role_scoped_non_promoting_domain_architect_is_confined_and_revoked",
        "name": COMMAND_NAMES[0],
        "operator_invocation_count": 1,
        "ordinal": 1,
        "working_directory": "isolated clone root",
    },
    {
        "argv": list(COMMANDS[1]),
        "capture": "Redirect stdout and stderr separately to fresh temporary raw files; record exit code without set -e truncation.",
        "display_command": "./foundationctl check --strict",
        "expected_success_line": STRICT_LINE,
        "name": COMMAND_NAMES[1],
        "operator_invocation_count": 1,
        "ordinal": 2,
        "working_directory": "isolated clone root",
    },
)
PRESERVED_V1_0_INTERPRETER = {
    "argv_executable": PYTHON,
    "base_prefix": PYTHON_BASE_PREFIX,
    "cache_tag": PYTHON_CACHE_TAG,
    "dependency_note": "The named integration test and foundationctl use the repository and Python standard-library control-plane surface; no scientific Python dependency is part of this execution claim.",
    "executable_bytes": PYTHON_BYTES,
    "executable_sha256": PYTHON_SHA256,
    "implementation": "CPython",
    "pip_version": PIP_VERSION,
    "pyvenv_cfg_bytes": PYVENV_BYTES,
    "pyvenv_cfg_sha256": PYVENV_SHA256,
    "real_executable": PYTHON_REAL,
    "soabi": PYTHON_SOABI,
    "venv_prefix": PYTHON_VENV_PREFIX,
    "version": PYTHON_VERSION,
    "version_long": PYTHON_VERSION_LONG,
}
PRESERVED_V1_0_HOST = {
    "architecture": HOST_ARCHITECTURE,
    "git_version": GIT_VERSION_STDOUT.decode("ascii").strip().removeprefix("git version "),
    "operating_system": HOST_OPERATING_SYSTEM,
    "platform_string": HOST_PLATFORM_STRING,
}
TARGET_ENVIRONMENT = {
    "HOME": "/var/empty",
    "LANG": "C",
    "LC_ALL": "C",
    "PATH": f"{Path(PYTHON).parent}:/opt/homebrew/bin:/usr/bin:/bin",
    "PYTHONDONTWRITEBYTECODE": "1",
    "PYTHONHASHSEED": "0",
    "TMPDIR": "/private/tmp",
    "TZ": "UTC",
}
PREFLIGHT_CHECK_IDS = (
    "official_outputs",
    "interpreter_git",
    "lifecycle_frozen_files",
    "process_census",
    "clone_destination",
    "attempt_destination",
    "target_object",
    "clone_materialization",
    "clone_checkout",
    "clone_identity",
    "lifecycle_recheck",
)
AUTHORITY_BOUNDARY = (
    "Finite cooperative OPS control-plane execution evidence only; no OS-sandbox, security-replication, "
    "science, physics, theorem, claim, packet-integration, promotion, or Living Mind rung authority."
)


class ContractError(RuntimeError):
    """A frozen contract predicate failed."""


class PreflightFailure(ContractError):
    """A trusted preflight reached a frozen STOP predicate."""

    def __init__(self, check_id: str, detail: str):
        super().__init__(f"{check_id}: {detail}")
        self.check_id = check_id
        self.detail = detail


def _reject_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ContractError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_constant(value: str) -> Any:
    raise ContractError(f"non-finite JSON number: {value}")


def canonical_json(value: Any) -> bytes:
    _validate_finite(value)
    return (
        json.dumps(
            value,
            allow_nan=False,
            ensure_ascii=True,
            indent=2,
            sort_keys=True,
        )
        + "\n"
    ).encode("utf-8")


def _validate_finite(value: Any) -> None:
    if isinstance(value, float) and not math.isfinite(value):
        raise ContractError("non-finite value")
    if isinstance(value, dict):
        for child in value.values():
            _validate_finite(child)
    elif isinstance(value, list):
        for child in value:
            _validate_finite(child)


def strict_load(path: Path) -> Any:
    raw, _stat = safe_read_regular(path, f"strict_load[{path}]")
    value = json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=_reject_pairs,
        parse_constant=_reject_constant,
    )
    if canonical_json(value) != raw:
        raise ContractError(f"noncanonical JSON bytes: {path}")
    return value


def load_legacy_frozen_json(raw: bytes, label: str) -> Any:
    try:
        text = raw.decode("utf-8", errors="strict")
        value = json.loads(
            text,
            object_pairs_hook=_reject_pairs,
            parse_constant=_reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ContractError(f"{label}: invalid frozen legacy UTF-8 JSON") from exc
    _validate_finite(value)
    return value


def require_keys(value: Any, keys: set[str], label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ContractError(f"{label}: expected object")
    actual = set(value)
    if actual != keys:
        raise ContractError(
            f"{label}: keys differ; missing={sorted(keys - actual)} unknown={sorted(actual - keys)}"
        )
    return value


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def stream_record(raw: bytes) -> dict[str, Any]:
    return {
        "base64": base64.b64encode(raw).decode("ascii"),
        "bytes": len(raw),
        "sha256": sha256(raw),
    }


def validate_stream(value: Any, label: str) -> None:
    obj = require_keys(value, {"base64", "bytes", "sha256"}, label)
    if not isinstance(obj["base64"], str):
        raise ContractError(f"{label}: base64 must be string")
    if not isinstance(obj["bytes"], int) or isinstance(obj["bytes"], bool) or obj["bytes"] < 0:
        raise ContractError(f"{label}: invalid byte count")
    _hex(obj["sha256"], 64, f"{label}.sha256")
    try:
        raw = base64.b64decode(obj["base64"], validate=True)
    except Exception as exc:
        raise ContractError(f"{label}: invalid base64") from exc
    if len(raw) != obj["bytes"] or sha256(raw) != obj["sha256"]:
        raise ContractError(f"{label}: stream identity mismatch")


def _string(value: Any, label: str, *, nonempty: bool = True) -> str:
    if not isinstance(value, str) or (nonempty and not value):
        raise ContractError(f"{label}: expected {'nonempty ' if nonempty else ''}string")
    return value


def _integer(value: Any, label: str, *, minimum: int = 0) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < minimum:
        raise ContractError(f"{label}: expected integer >= {minimum}")
    return value


def _boolean(value: Any, label: str) -> bool:
    if not isinstance(value, bool):
        raise ContractError(f"{label}: expected boolean")
    return value


def _enum(value: Any, allowed: set[str], label: str) -> str:
    text = _string(value, label)
    if text not in allowed:
        raise ContractError(f"{label}: expected one of {sorted(allowed)}, got {text!r}")
    return text


def _hex(value: Any, length: int, label: str) -> str:
    text = _string(value, label)
    pattern = HEX40 if length == 40 else HEX64
    if not pattern.fullmatch(text):
        raise ContractError(f"{label}: expected lowercase hex{length}")
    return text


def _event_id(value: Any, label: str) -> str:
    text = _string(value, label)
    if not EVENT_ID.fullmatch(text):
        raise ContractError(f"{label}: invalid event id")
    return text


def _timestamp(value: Any, label: str) -> str:
    text = _string(value, label)
    if not TIMESTAMP.fullmatch(text):
        raise ContractError(f"{label}: invalid UTC timestamp")
    return text


def _string_list(value: Any, label: str, *, length: int | None = None) -> list[str]:
    if not isinstance(value, list):
        raise ContractError(f"{label}: expected array")
    if length is not None and len(value) != length:
        raise ContractError(f"{label}: expected {length} entries")
    return [_string(item, f"{label}[{index}]") for index, item in enumerate(value)]


def validate_identity(value: Any, label: str) -> None:
    obj = require_keys(
        value, {"device", "inode", "link_count", "logical_path", "real_path"}, label
    )
    _integer(obj["device"], f"{label}.device")
    _integer(obj["inode"], f"{label}.inode", minimum=1)
    _integer(obj["link_count"], f"{label}.link_count", minimum=1)
    logical_path = _string(obj["logical_path"], f"{label}.logical_path")
    real_path = _string(obj["real_path"], f"{label}.real_path")
    if not Path(logical_path).is_absolute() or not Path(real_path).is_absolute():
        raise ContractError(f"{label}: identity paths must be absolute")
    if os.path.realpath(logical_path) != real_path:
        raise ContractError(f"{label}: real_path is not the canonical resolution of logical_path")


def validate_absent_path_ref(value: Any, label: str) -> None:
    obj = require_keys(value, {"logical_path", "parent", "real_path"}, label)
    logical_path = _string(obj["logical_path"], f"{label}.logical_path")
    validate_identity(obj["parent"], f"{label}.parent")
    real_path = _string(obj["real_path"], f"{label}.real_path")
    if not Path(logical_path).is_absolute() or not Path(real_path).is_absolute():
        raise ContractError(f"{label}: absent paths must be absolute")
    if os.path.realpath(logical_path) != real_path:
        raise ContractError(f"{label}: real_path is not the canonical resolution of logical_path")
    if str(Path(logical_path).parent) != obj["parent"]["logical_path"]:
        raise ContractError(f"{label}: parent identity does not bind logical path parent")


def validate_environment_ref(value: Any, label: str) -> None:
    obj = require_keys(value, set(TARGET_ENVIRONMENT), label)
    for key, expected in TARGET_ENVIRONMENT.items():
        if _string(obj[key], f"{label}.{key}", nonempty=False) != expected:
            raise ContractError(f"{label}.{key}: sanitized environment drift")


def validate_execution_identity_ref(value: Any, label: str) -> None:
    obj = require_keys(value, {"host", "interpreter"}, label)
    host = require_keys(obj["host"], set(PRESERVED_V1_0_HOST), f"{label}.host")
    if host != PRESERVED_V1_0_HOST:
        raise ContractError(f"{label}.host: preserved v1.0 identity drift")
    interpreter = require_keys(
        obj["interpreter"], set(PRESERVED_V1_0_INTERPRETER), f"{label}.interpreter"
    )
    if interpreter != PRESERVED_V1_0_INTERPRETER:
        raise ContractError(f"{label}.interpreter: preserved v1.0 identity drift")


def validate_generation_ref(value: Any, label: str) -> None:
    obj = require_keys(
        value,
        {
            "builder_handoff_event_id",
            "built_review_event_id",
            "built_transition_event_id",
            "contract_receipt_event_id",
            "runner_receipt_event_id",
            "source_commit",
        },
        label,
    )
    _event_id(obj["builder_handoff_event_id"], f"{label}.builder_handoff_event_id")
    _event_id(obj["built_review_event_id"], f"{label}.built_review_event_id")
    _event_id(obj["built_transition_event_id"], f"{label}.built_transition_event_id")
    _event_id(obj["contract_receipt_event_id"], f"{label}.contract_receipt_event_id")
    _event_id(obj["runner_receipt_event_id"], f"{label}.runner_receipt_event_id")
    _hex(obj["source_commit"], 40, f"{label}.source_commit")
    event_ids = [value[key] for key in value if key.endswith("_event_id")]
    if len(set(event_ids)) != len(event_ids):
        raise ContractError(f"{label}: generation event IDs must be distinct")


def validate_lifecycle_ref(value: Any, label: str, stages: set[str]) -> None:
    obj = require_keys(
        value, {"branch", "common_dir", "head", "porcelain", "root", "stage", "tree"}, label
    )
    _string(obj["branch"], f"{label}.branch")
    validate_identity(obj["common_dir"], f"{label}.common_dir")
    _hex(obj["head"], 40, f"{label}.head")
    validate_stream(obj["porcelain"], f"{label}.porcelain")
    validate_identity(obj["root"], f"{label}.root")
    _enum(obj["stage"], stages, f"{label}.stage")
    _hex(obj["tree"], 40, f"{label}.tree")


def validate_clone_ref(value: Any, label: str) -> None:
    obj = require_keys(
        value,
        {"common_dir", "detached", "head", "porcelain", "root", "source_root", "tree"},
        label,
    )
    validate_identity(obj["common_dir"], f"{label}.common_dir")
    if _boolean(obj["detached"], f"{label}.detached") is not True:
        raise ContractError(f"{label}.detached: must be true")
    if _hex(obj["head"], 40, f"{label}.head") != TARGET_COMMIT:
        raise ContractError(f"{label}.head: wrong target")
    validate_stream(obj["porcelain"], f"{label}.porcelain")
    validate_identity(obj["root"], f"{label}.root")
    validate_identity(obj["source_root"], f"{label}.source_root")
    if _hex(obj["tree"], 40, f"{label}.tree") != TARGET_TREE:
        raise ContractError(f"{label}.tree: wrong target")


def validate_times(value: Any, label: str) -> None:
    obj = require_keys(value, {"finished_at", "started_at"}, label)
    started = _timestamp(obj["started_at"], f"{label}.started_at")
    finished = _timestamp(obj["finished_at"], f"{label}.finished_at")
    if finished < started:
        raise ContractError(f"{label}: finish precedes start")


def validate_check_records(value: Any, label: str) -> None:
    if not isinstance(value, list) or not value:
        raise ContractError(f"{label}: expected nonempty array")
    seen: list[str] = []
    for index, record in enumerate(value):
        item = require_keys(record, {"detail", "id", "ok"}, f"{label}[{index}]")
        check_id = _string(item["id"], f"{label}[{index}].id")
        if check_id in seen:
            raise ContractError(f"{label}: duplicate check id {check_id}")
        seen.append(check_id)
        _string(item["detail"], f"{label}[{index}].detail", nonempty=False)
        _boolean(item["ok"], f"{label}[{index}].ok")
    expected_prefix = list(PREFLIGHT_CHECK_IDS[: len(seen)])
    if seen != expected_prefix:
        raise ContractError(
            f"{label}: check IDs/order drift; expected prefix={expected_prefix} actual={seen}"
        )


def validate_materialization(value: Any, label: str) -> None:
    obj = require_keys(
        value,
        {"checkout_stderr", "checkout_stdout", "clone_stderr", "clone_stdout"},
        label,
    )
    for key in sorted(obj):
        validate_stream(obj[key], f"{label}.{key}")


def validate_file_ref(value: Any, label: str) -> None:
    obj = require_keys(
        value, {"bytes", "device", "inode", "link_count", "path", "sha256"}, label
    )
    _integer(obj["bytes"], f"{label}.bytes")
    _integer(obj["device"], f"{label}.device")
    _integer(obj["inode"], f"{label}.inode", minimum=1)
    if _integer(obj["link_count"], f"{label}.link_count", minimum=1) != 1:
        raise ContractError(f"{label}.link_count: hardlinks refused")
    _string(obj["path"], f"{label}.path")
    _hex(obj["sha256"], 64, f"{label}.sha256")


def validate_raw_file_ref(value: Any, label: str) -> None:
    obj = require_keys(
        value,
        {
            "bytes",
            "command_ordinal",
            "device",
            "inode",
            "link_count",
            "path",
            "sha256",
            "stream",
        },
        label,
    )
    _integer(obj["bytes"], f"{label}.bytes")
    _integer(obj["device"], f"{label}.device")
    _integer(obj["inode"], f"{label}.inode", minimum=1)
    if _integer(obj["link_count"], f"{label}.link_count", minimum=1) != 1:
        raise ContractError(f"{label}.link_count: hardlinks refused")
    ordinal = _integer(obj["command_ordinal"], f"{label}.command_ordinal", minimum=1)
    if ordinal not in (1, 2):
        raise ContractError(f"{label}.command_ordinal: expected 1 or 2")
    _string(obj["path"], f"{label}.path")
    _hex(obj["sha256"], 64, f"{label}.sha256")
    _enum(obj["stream"], {"stderr", "stdout"}, f"{label}.stream")


def validate_preflight(value: Any) -> None:
    obj = require_keys(
        value,
        {
            "artifact_kind",
            "attempt",
            "checks",
            "clone",
            "environment",
            "execution_identity",
            "generation",
            "kind",
            "lifecycle",
            "materialization",
            "packet",
            "process_census",
            "schema_version",
            "status",
            "strict_expected_line",
            "target_command_launches",
            "timestamps",
            "token",
            "transition_reason_template",
        },
        "preflight",
    )
    _enum(obj["artifact_kind"], {"domain-role-scope-execution-preflight-v1.2"}, "preflight.artifact_kind")
    validate_absent_path_ref(obj["attempt"], "preflight.attempt")
    validate_check_records(obj["checks"], "preflight.checks")
    if obj["clone"] is not None:
        validate_clone_ref(obj["clone"], "preflight.clone")
    validate_environment_ref(obj["environment"], "preflight.environment")
    if obj["execution_identity"] is not None:
        validate_execution_identity_ref(
            obj["execution_identity"], "preflight.execution_identity"
        )
    validate_generation_ref(obj["generation"], "preflight.generation")
    _enum(obj["kind"], {"preflight"}, "preflight.kind")
    validate_lifecycle_ref(obj["lifecycle"], "preflight.lifecycle", {"ready_to_fire"})
    validate_materialization(obj["materialization"], "preflight.materialization")
    _enum(obj["packet"], {PACKET_ID}, "preflight.packet")
    validate_stream(obj["process_census"], "preflight.process_census")
    _enum(obj["schema_version"], {"1.1"}, "preflight.schema_version")
    status = _enum(obj["status"], {"PASS", "STOP"}, "preflight.status")
    if obj["strict_expected_line"] != STRICT_LINE:
        raise ContractError("preflight.strict_expected_line: drift")
    if _integer(obj["target_command_launches"], "preflight.target_command_launches") != 0:
        raise ContractError("preflight.target_command_launches: must be zero")
    validate_times(obj["timestamps"], "preflight.timestamps")
    expected = f"DOMAIN-ROLE-SCOPE-V1-2-PREFLIGHT-{status}"
    if obj["token"] != expected:
        raise ContractError("preflight.token: inconsistent with status")
    expected_template = (
        "DOMAIN_ROLE_SCOPE_V1_2_LAUNCH attempt_root="
        + obj["attempt"]["logical_path"]
        + " preflight_receipt={RECEIPT_EVENT_ID}; no-rerun launch journal"
    )
    if obj["transition_reason_template"] != expected_template:
        raise ContractError("preflight.transition_reason_template: drift")
    if status == "PASS" and obj["clone"] is None:
        raise ContractError("preflight.clone: PASS requires clone identity")
    if status == "PASS" and obj["execution_identity"] is None:
        raise ContractError("preflight.execution_identity: PASS requires exact preserved identity")
    if obj["clone"] is not None:
        expected_attempt = obj["clone"]["root"]["logical_path"] + ".attempt-v1-2"
        if (
            obj["attempt"]["logical_path"] != expected_attempt
            or obj["attempt"]["real_path"] != os.path.realpath(expected_attempt)
            or obj["attempt"]["parent"]["logical_path"]
            != str(Path(expected_attempt).parent)
            or obj["attempt"]["parent"]["real_path"]
            != os.path.realpath(Path(expected_attempt).parent)
        ):
            raise ContractError("preflight.attempt: must be the exact clone sibling C+'.attempt-v1-2'")
    if status == "PASS" and any(not item["ok"] for item in obj["checks"]):
        raise ContractError("preflight.checks: PASS contains failed check")
    if status == "PASS" and len(obj["checks"]) != len(PREFLIGHT_CHECK_IDS):
        raise ContractError("preflight.checks: PASS lacks exact full check cohort")
    if status == "STOP":
        if obj["checks"][-1]["ok"] or any(not item["ok"] for item in obj["checks"][:-1]):
            raise ContractError("preflight.checks: STOP must be the exact passing prefix plus first failure")


def validate_command_record(value: Any, label: str, ordinal: int) -> None:
    obj = require_keys(
        value,
        {
            "argv",
            "cwd",
            "ended_at",
            "exit_code",
            "name",
            "ordinal",
            "started_at",
            "stderr",
            "stdout",
            "timed_out",
            "timeout_seconds",
        },
        label,
    )
    argv = _string_list(obj["argv"], f"{label}.argv")
    if argv != list(COMMANDS[ordinal - 1]):
        raise ContractError(f"{label}.argv: command drift")
    _string(obj["cwd"], f"{label}.cwd")
    _timestamp(obj["ended_at"], f"{label}.ended_at")
    _integer(obj["exit_code"], f"{label}.exit_code", minimum=-255)
    expected_name = COMMAND_NAMES[ordinal - 1]
    if obj["name"] != expected_name or obj["ordinal"] != ordinal:
        raise ContractError(f"{label}: name/order drift")
    _timestamp(obj["started_at"], f"{label}.started_at")
    if obj["ended_at"] < obj["started_at"]:
        raise ContractError(f"{label}: finish precedes start")
    validate_stream(obj["stderr"], f"{label}.stderr")
    validate_stream(obj["stdout"], f"{label}.stdout")
    if _boolean(obj["timed_out"], f"{label}.timed_out") is not False:
        raise ContractError(f"{label}.timed_out: complete record must be false")
    if obj["timeout_seconds"] != COMMAND_TIMEOUTS_SECONDS[ordinal - 1]:
        raise ContractError(f"{label}.timeout_seconds: drift")


def validate_log(value: Any) -> None:
    obj = require_keys(
        value,
        {
            "artifact_kind",
            "attempt",
            "environment",
            "clone",
            "commands",
            "generation",
            "execution_identity",
            "journal",
            "kind",
            "launch_markers",
            "lifecycle",
            "packet",
            "post_run_porcelain",
            "preflight",
            "process_census",
            "rerun_permitted",
            "running_transition_event_id",
            "schema_version",
            "status",
            "timestamps",
            "token",
        },
        "log",
    )
    _enum(obj["artifact_kind"], {"domain-role-scope-execution-log-v1.2"}, "log.artifact_kind")
    validate_identity(obj["attempt"], "log.attempt")
    validate_clone_ref(obj["clone"], "log.clone")
    validate_environment_ref(obj["environment"], "log.environment")
    if not isinstance(obj["commands"], list) or len(obj["commands"]) != 2:
        raise ContractError("log.commands: exactly two required")
    for index, command in enumerate(obj["commands"], start=1):
        validate_command_record(command, f"log.commands[{index - 1}]", index)
    if obj["commands"][1]["cwd"] != obj["commands"][0]["cwd"]:
        raise ContractError("log.commands: cwd mismatch")
    if obj["commands"][0]["cwd"] != obj["clone"]["root"]["real_path"]:
        raise ContractError("log.commands: cwd is not clone real path")
    validate_generation_ref(obj["generation"], "log.generation")
    validate_execution_identity_ref(obj["execution_identity"], "log.execution_identity")
    validate_file_ref(obj["journal"], "log.journal")
    if not isinstance(obj["launch_markers"], list) or len(obj["launch_markers"]) != 2:
        raise ContractError("log.launch_markers: exactly two required")
    for index, marker_ref in enumerate(obj["launch_markers"]):
        validate_file_ref(marker_ref, f"log.launch_markers[{index}]")
    _enum(obj["kind"], {"execution_log"}, "log.kind")
    validate_lifecycle_ref(obj["lifecycle"], "log.lifecycle", {"running"})
    _enum(obj["packet"], {PACKET_ID}, "log.packet")
    validate_stream(obj["post_run_porcelain"], "log.post_run_porcelain")
    if base64.b64decode(obj["post_run_porcelain"]["base64"], validate=True) != b"":
        raise ContractError("log.post_run_porcelain: complete cohort requires clean clone")
    validate_file_ref(obj["preflight"], "log.preflight")
    validate_stream(obj["process_census"], "log.process_census")
    if _boolean(obj["rerun_permitted"], "log.rerun_permitted") is not False:
        raise ContractError("log.rerun_permitted: must be false")
    _event_id(obj["running_transition_event_id"], "log.running_transition_event_id")
    _enum(obj["schema_version"], {"1.1"}, "log.schema_version")
    _enum(obj["status"], {"COMPLETE"}, "log.status")
    validate_times(obj["timestamps"], "log.timestamps")
    _enum(obj["token"], {"DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-CAPTURE-COMPLETE"}, "log.token")


def validate_verdict(value: Any) -> None:
    obj = require_keys(
        value,
        {
            "artifact_kind",
            "authority_boundary",
            "command_exit_codes",
            "command_log",
            "decision",
            "generation",
            "kind",
            "journal",
            "launch_markers",
            "lifecycle_target",
            "observations",
            "packet",
            "preflight",
            "raw_streams",
            "rerun_permitted",
            "running_transition_event_id",
            "schema_version",
            "timestamp",
            "token",
        },
        "verdict",
    )
    _enum(obj["artifact_kind"], {"domain-role-scope-execution-verdict-v1.2"}, "verdict.artifact_kind")
    if obj["authority_boundary"] != AUTHORITY_BOUNDARY:
        raise ContractError("verdict.authority_boundary: drift")
    if not isinstance(obj["command_exit_codes"], list) or len(obj["command_exit_codes"]) != 2:
        raise ContractError("verdict.command_exit_codes: exactly two required")
    for index, code in enumerate(obj["command_exit_codes"]):
        _integer(code, f"verdict.command_exit_codes[{index}]", minimum=-255)
    validate_file_ref(obj["command_log"], "verdict.command_log")
    if obj["command_log"]["path"] != LOG_PATH:
        raise ContractError("verdict.command_log.path: drift")
    decision = _enum(obj["decision"], {"FAIL", "PASS"}, "verdict.decision")
    validate_generation_ref(obj["generation"], "verdict.generation")
    _enum(obj["kind"], {"execution_verdict"}, "verdict.kind")
    validate_file_ref(obj["journal"], "verdict.journal")
    if not isinstance(obj["launch_markers"], list) or len(obj["launch_markers"]) != 2:
        raise ContractError("verdict.launch_markers: exactly two required")
    for index, marker_ref in enumerate(obj["launch_markers"]):
        validate_file_ref(marker_ref, f"verdict.launch_markers[{index}]")
    _enum(obj["lifecycle_target"], {"adjudicating"}, "verdict.lifecycle_target")
    observations = require_keys(
        obj["observations"],
        {"strict_expected_line_count", "unittest_ok_count", "unittest_ran_one_count"},
        "verdict.observations",
    )
    observation_counts = [
        _integer(observations[key], f"verdict.observations.{key}")
        for key in ("strict_expected_line_count", "unittest_ok_count", "unittest_ran_one_count")
    ]
    _enum(obj["packet"], {PACKET_ID}, "verdict.packet")
    validate_file_ref(obj["preflight"], "verdict.preflight")
    if obj["preflight"]["path"] != PREFLIGHT_PATH:
        raise ContractError("verdict.preflight.path: drift")
    if not isinstance(obj["raw_streams"], list) or len(obj["raw_streams"]) != 4:
        raise ContractError("verdict.raw_streams: exactly four required")
    raw_pairs: list[tuple[int, str]] = []
    for index, raw_ref in enumerate(obj["raw_streams"]):
        validate_raw_file_ref(raw_ref, f"verdict.raw_streams[{index}]")
        raw_pairs.append((raw_ref["command_ordinal"], raw_ref["stream"]))
    if raw_pairs != [(1, "stdout"), (1, "stderr"), (2, "stdout"), (2, "stderr")]:
        raise ContractError("verdict.raw_streams: order/coverage drift")
    if _boolean(obj["rerun_permitted"], "verdict.rerun_permitted") is not False:
        raise ContractError("verdict.rerun_permitted: must be false")
    _event_id(obj["running_transition_event_id"], "verdict.running_transition_event_id")
    _enum(obj["schema_version"], {"1.1"}, "verdict.schema_version")
    _timestamp(obj["timestamp"], "verdict.timestamp")
    expected_pass = obj["command_exit_codes"] == [0, 0] and observation_counts == [1, 1, 1]
    if (decision == "PASS") != expected_pass:
        raise ContractError("verdict.decision: inconsistent with exits/strict line")
    if obj["token"] != f"DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-{decision}":
        raise ContractError("verdict.token: inconsistent with decision")


def validate_incident(value: Any) -> None:
    obj = require_keys(
        value,
        {
            "artifact_kind",
            "attempt",
            "authority_boundary",
            "failure_class",
            "generation",
            "journal",
            "kind",
            "launch_counts",
            "launch_markers",
            "lifecycle_target",
            "lifecycle",
            "message",
            "no_rerun",
            "packet",
            "preflight",
            "raw_captures",
            "raw_files",
            "rerun_permitted",
            "running_transition_event_id",
            "schema_version",
            "timestamp",
            "token",
        },
        "incident",
    )
    _enum(obj["artifact_kind"], {"domain-role-scope-execution-incident-v1.2"}, "incident.artifact_kind")
    if obj["attempt"] is not None:
        validate_identity(obj["attempt"], "incident.attempt")
    if obj["authority_boundary"] != AUTHORITY_BOUNDARY:
        raise ContractError("incident.authority_boundary: drift")
    failure = _enum(
        obj["failure_class"],
        {
            "post_running_incomplete",
            "post_running_interrupted",
            "post_running_prelaunch",
            "post_running_prejournal",
            "preflight_stop",
        },
        "incident.failure_class",
    )
    validate_generation_ref(obj["generation"], "incident.generation")
    if obj["journal"] is not None:
        validate_file_ref(obj["journal"], "incident.journal")
    _enum(obj["kind"], {"execution_incident"}, "incident.kind")
    launches = require_keys(obj["launch_counts"], {"focused", "strict"}, "incident.launch_counts")
    focused = _integer(launches["focused"], "incident.launch_counts.focused")
    strict = _integer(launches["strict"], "incident.launch_counts.strict")
    if focused > 1 or strict > 1 or strict > focused:
        raise ContractError("incident.launch_counts: impossible launch history")
    if not isinstance(obj["launch_markers"], list) or len(obj["launch_markers"]) not in (0, 1, 2):
        raise ContractError("incident.launch_markers: expected zero, one, or two refs")
    for index, marker_ref in enumerate(obj["launch_markers"]):
        validate_file_ref(marker_ref, f"incident.launch_markers[{index}]")
    if len(obj["launch_markers"]) != focused + strict:
        raise ContractError("incident.launch_markers: count does not match launch ledger")
    expected_stage = {"ready_to_fire"} if failure == "preflight_stop" else {"running"}
    _enum(obj["lifecycle_target"], {"blocked"}, "incident.lifecycle_target")
    validate_lifecycle_ref(obj["lifecycle"], "incident.lifecycle", expected_stage)
    _string(obj["message"], "incident.message")
    if _boolean(obj["no_rerun"], "incident.no_rerun") is not True:
        raise ContractError("incident.no_rerun: must be true")
    _enum(obj["packet"], {PACKET_ID}, "incident.packet")
    validate_file_ref(obj["preflight"], "incident.preflight")
    if obj["preflight"]["path"] != PREFLIGHT_PATH:
        raise ContractError("incident.preflight.path: drift")
    if not isinstance(obj["raw_captures"], list):
        raise ContractError("incident.raw_captures: expected array")
    for index, capture in enumerate(obj["raw_captures"]):
        validate_stream(capture, f"incident.raw_captures[{index}]")
    if not isinstance(obj["raw_files"], list):
        raise ContractError("incident.raw_files: expected array")
    for index, raw_ref in enumerate(obj["raw_files"]):
        validate_raw_file_ref(raw_ref, f"incident.raw_files[{index}]")
    if _boolean(obj["rerun_permitted"], "incident.rerun_permitted") is not False:
        raise ContractError("incident.rerun_permitted: must be false")
    if len(obj["raw_captures"]) != len(obj["raw_files"]):
        raise ContractError("incident: raw capture/reference cardinality mismatch")
    expected_pairs = [(1, "stdout"), (1, "stderr"), (2, "stdout"), (2, "stderr")]
    actual_pairs = [
        (item["command_ordinal"], item["stream"]) for item in obj["raw_files"]
    ]
    if actual_pairs != expected_pairs[: len(actual_pairs)]:
        raise ContractError("incident.raw_files: order/coverage drift")
    if failure == "preflight_stop":
        if (
            obj["attempt"] is not None
            or obj["journal"] is not None
            or obj["launch_markers"]
            or obj["raw_files"]
            or obj["running_transition_event_id"] is not None
            or focused != 0
            or strict != 0
            or obj["raw_captures"]
        ):
            raise ContractError("incident: preflight STOP cannot have transition or launches")
    elif failure == "post_running_prejournal":
        if (
            obj["attempt"] is None
            or obj["journal"] is not None
            or obj["launch_markers"]
            or obj["raw_files"]
            or obj["raw_captures"]
            or focused != 0
            or strict != 0
        ):
            raise ContractError("incident: pre-journal recovery must bind only the empty attempt scar")
        _event_id(obj["running_transition_event_id"], "incident.running_transition_event_id")
    elif failure == "post_running_prelaunch":
        if (
            obj["attempt"] is None
            or obj["journal"] is None
            or obj["launch_markers"]
            or len(obj["raw_files"]) > 4
            or focused != 0
            or strict != 0
        ):
            raise ContractError("incident: pre-launch recovery must bind journal plus raw prefix only")
        _event_id(obj["running_transition_event_id"], "incident.running_transition_event_id")
    else:
        if (
            obj["attempt"] is None
            or obj["journal"] is None
            or len(obj["raw_files"]) != 4
            or len(obj["raw_captures"]) != 4
        ):
            raise ContractError("incident: post-running incident requires attempt/journal/raw refs")
        _event_id(obj["running_transition_event_id"], "incident.running_transition_event_id")
    _enum(obj["schema_version"], {"1.1"}, "incident.schema_version")
    _timestamp(obj["timestamp"], "incident.timestamp")
    _enum(obj["token"], {"DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT"}, "incident.token")


def foundation_json(value: Any) -> bytes:
    _validate_finite(value)
    return (
        json.dumps(value, allow_nan=False, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    ).encode("utf-8")


def event_content_sha256(event: dict[str, Any]) -> str:
    core = {key: value for key, value in event.items() if key not in {"id", "content_sha256"}}
    return sha256(foundation_json(core))


def validate_event(event: Any, expected_id: str) -> dict[str, Any]:
    obj = require_keys(event, EVENT_TOP_KEYS, f"event[{expected_id}]")
    if _event_id(obj["id"], f"event[{expected_id}].id") != expected_id:
        raise ContractError(f"event[{expected_id}]: id mismatch")
    _string(obj["actor"], f"event[{expected_id}].actor")
    _timestamp(obj["at"], f"event[{expected_id}].at")
    _string(obj["branch"], f"event[{expected_id}].branch")
    _hex(obj["commit"], 40, f"event[{expected_id}].commit")
    digest = _hex(obj["content_sha256"], 64, f"event[{expected_id}].content_sha256")
    if digest != event_content_sha256(obj):
        raise ContractError(f"event[{expected_id}]: content digest mismatch")
    _enum(
        obj["kind"],
        {"artifact", "handoff", "referee", "transition"},
        f"event[{expected_id}].kind",
    )
    _enum(obj["packet"], {PACKET_ID}, f"event[{expected_id}].packet")
    if obj["schema_version"] != 1:
        raise ContractError(f"event[{expected_id}].schema_version: expected 1")
    if not isinstance(obj["payload"], dict):
        raise ContractError(f"event[{expected_id}].payload: expected object")
    return obj


def validate_artifact_receipt(
    event: dict[str, Any],
    row: dict[str, Any],
    expected_path: str,
    expected_kind: str,
    *,
    expected_actor: str = "codex-role-scope-builder",
    expected_role: str = "builder",
) -> None:
    event_id = event["id"]
    if event["kind"] != "artifact" or event["actor"] != expected_actor:
        raise ContractError(f"event[{event_id}]: wrong artifact actor/kind")
    payload = require_keys(
        event["payload"],
        {"bytes", "claim", "command", "kind", "path", "repo", "role", "session", "sha256"},
        f"event[{event_id}].payload",
    )
    _integer(payload["bytes"], f"event[{event_id}].payload.bytes")
    if payload["claim"] != "":
        raise ContractError(f"event[{event_id}].payload.claim: expected empty")
    _string(payload["command"], f"event[{event_id}].payload.command")
    if payload["kind"] != expected_kind or payload["path"] != expected_path:
        raise ContractError(f"event[{event_id}]: artifact kind/path drift")
    if payload["repo"] != "foundation" or payload["role"] != expected_role:
        raise ContractError(f"event[{event_id}]: artifact repo/role drift")
    _string(payload["session"], f"event[{event_id}].payload.session")
    _hex(payload["sha256"], 64, f"event[{event_id}].payload.sha256")
    for field in ("bytes", "kind", "path", "sha256"):
        if payload[field] != row[field]:
            raise ContractError(f"event[{event_id}]: payload/packet {field} mismatch")
    if event["commit"] != row["commit"] or event_id != row["receipt_event_id"]:
        raise ContractError(f"event[{event_id}]: commit/receipt join mismatch")


def _artifact_rows(packet: dict[str, Any]) -> dict[str, dict[str, Any]]:
    artifacts = packet["artifacts"]
    if not isinstance(artifacts, list):
        raise ContractError("packet.artifacts: expected array")
    rows: dict[str, dict[str, Any]] = {}
    for index, row in enumerate(artifacts):
        if not isinstance(row, dict):
            raise ContractError(f"packet.artifacts[{index}]: expected object")
        path = _string(row.get("path"), f"packet.artifacts[{index}].path")
        if path in rows:
            raise ContractError(f"packet.artifacts: duplicate path {path}")
        rows[path] = row
    return rows


def validate_generation_records(
    packet: Any,
    events: dict[str, Any],
    intro_by_event: dict[str, str],
    parents_by_commit: dict[str, tuple[str, ...]],
    changed_paths_by_commit: dict[str, set[str]],
    file_identities: dict[str, dict[str, Any]],
    report_identity: dict[str, Any],
) -> dict[str, str]:
    packet_obj = require_keys(
        packet,
        {
            "$schema",
            "artifacts",
            "claim_ids",
            "history",
            "id",
            "lane",
            "next_action",
            "objective",
            "prerequisites",
            "priority",
            "roles",
            "stage",
            "success_criteria",
            "title",
            "work_kind",
            "write_scope",
        },
        "packet",
    )
    if packet_obj["id"] != PACKET_ID:
        raise ContractError("packet.id: wrong packet")
    stage = _enum(
        packet_obj["stage"],
        {"adjudicating", "blocked", "complete", "ready_to_fire", "refuted", "running"},
        "packet.stage",
    )
    if not isinstance(packet_obj["history"], list) or not packet_obj["history"]:
        raise ContractError("packet.history: expected nonempty array")
    latest = packet_obj["history"][-1]
    if not isinstance(latest, dict) or latest.get("stage") != stage:
        raise ContractError("packet.history: latest stage does not match packet")
    rows = _artifact_rows(packet_obj)
    base = rows.get(BASE_EXECUTION_PATH)
    if not isinstance(base, dict):
        raise ContractError("packet: missing frozen v1.0 execution manifest")
    require_keys(
        base,
        {"bytes", "commit", "gate_role", "kind", "path", "receipt_event_id", "sha256", "status"},
        "packet.base_execution_manifest",
    )
    if (
        base["bytes"] != BASE_EXECUTION_BYTES
        or base["commit"] != BASE_EXECUTION_COMMIT
        or base["gate_role"] != "execution_manifest"
        or base["kind"] != "domain-role-scope-execution-manifest-v1.0"
        or base["receipt_event_id"] != BASE_RECEIPT_ID
        or base["sha256"] != BASE_EXECUTION_SHA256
        or base["status"] != "verified"
    ):
        raise ContractError("packet: frozen v1.0 execution manifest drift")
    base_identity = require_keys(
        file_identities.get(BASE_EXECUTION_PATH),
        {"bytes", "commit", "sha256"},
        "file_identity[base_execution_manifest]",
    )
    if base_identity != {
        "bytes": BASE_EXECUTION_BYTES,
        "commit": BASE_EXECUTION_COMMIT,
        "sha256": BASE_EXECUTION_SHA256,
    }:
        raise ContractError("packet: frozen v1.0 execution manifest bytes drift")
    built_rows = {
        path: row for path, row in rows.items() if row.get("gate_role") == "built_candidate"
    }
    expected_built_paths = set(OLD_BUILT) | set(NEW_BUILT_KINDS)
    if set(built_rows) != expected_built_paths:
        raise ContractError(
            f"packet: built-candidate path drift; expected={sorted(expected_built_paths)} actual={sorted(built_rows)}"
        )
    for path, (receipt_id, _old_status) in OLD_BUILT.items():
        row = built_rows[path]
        if row.get("receipt_event_id") != receipt_id or row.get("status") != "superseded":
            raise ContractError(f"packet: older built candidate not superseded: {path}")
    new_rows: dict[str, dict[str, Any]] = {}
    source_commits: set[str] = set()
    receipt_ids: list[str] = []
    receipt_sessions: set[str] = set()
    for path, kind in NEW_BUILT_KINDS.items():
        row = built_rows[path]
        require_keys(
            row,
            {"bytes", "commit", "gate_role", "kind", "path", "receipt_event_id", "sha256", "status"},
            f"packet.artifact[{path}]",
        )
        if row["kind"] != kind or row["path"] != path or row["status"] != "verified":
            raise ContractError(f"packet: v1.2 row drift: {path}")
        _integer(row["bytes"], f"packet.artifact[{path}].bytes")
        source_commits.add(_hex(row["commit"], 40, f"packet.artifact[{path}].commit"))
        receipt_ids.append(_event_id(row["receipt_event_id"], f"packet.artifact[{path}].receipt"))
        _hex(row["sha256"], 64, f"packet.artifact[{path}].sha256")
        identity = require_keys(
            file_identities.get(path), {"bytes", "commit", "sha256"}, f"file_identity[{path}]"
        )
        if any(identity[field] != row[field] for field in ("bytes", "commit", "sha256")):
            raise ContractError(f"packet: file identity mismatch: {path}")
        receipt = validate_event(events.get(row["receipt_event_id"]), row["receipt_event_id"])
        validate_artifact_receipt(receipt, row, path, kind)
        receipt_sessions.add(
            _string(receipt["payload"].get("session"), f"receipt[{path}].payload.session")
        )
        new_rows[path] = row
    if len(source_commits) != 1:
        raise ContractError("packet: v1.2 candidates do not share one source commit")
    if len(receipt_sessions) != 1:
        raise ContractError("generation: v1.2 receipts do not share one builder session")
    source_commit = next(iter(source_commits))
    receipt_intros = {intro_by_event.get(receipt_id) for receipt_id in receipt_ids}
    if None in receipt_intros or len(receipt_intros) != 1:
        raise ContractError("generation: v1.2 receipts lack one atomic introduction commit")
    receipt_intro = next(iter(receipt_intros))
    if parents_by_commit.get(receipt_intro) != (source_commit,):
        raise ContractError("generation: receipt introduction is not a sole-parent child of source commit")
    expected_receipt_paths = {PACKET_PATH} | {
        f"program/events/{receipt_id}.json" for receipt_id in receipt_ids
    }
    if changed_paths_by_commit.get(source_commit) != set(NEW_BUILT_KINDS):
        raise ContractError("generation: source commit must change exactly contract+runner")
    if changed_paths_by_commit.get(receipt_intro) != expected_receipt_paths:
        raise ContractError("generation: receipt commit must change exactly packet+two artifact events")
    base_event = validate_event(events.get(BASE_RECEIPT_ID), BASE_RECEIPT_ID)
    validate_artifact_receipt(
        base_event,
        base,
        BASE_EXECUTION_PATH,
        "domain-role-scope-execution-manifest-v1.0",
    )
    ready_entries = [
        item
        for item in packet_obj["history"]
        if isinstance(item, dict)
        and item.get("stage") == "ready_to_fire"
        and item.get("actor") == "fresh-role-scope-built-referee"
    ]
    if not ready_entries:
        raise ContractError("generation: no fresh built-review ready_to_fire transition")
    transition_id = _event_id(ready_entries[-1].get("event_id"), "generation.transition_id")
    transition = validate_event(events.get(transition_id), transition_id)
    if transition["kind"] != "transition" or transition["actor"] != "fresh-role-scope-built-referee":
        raise ContractError("generation: wrong transition actor/kind")
    transition_payload = require_keys(
        transition["payload"],
        {
            "artifact_receipt_ids",
            "artifact_status_updates",
            "evidence_event_id",
            "from",
            "reason",
            "role",
            "session",
            "to",
        },
        "generation.transition.payload",
    )
    if (
        transition_payload["from"] != "building"
        or transition_payload["to"] != "ready_to_fire"
        or transition_payload["role"] != "built_rig_referee"
    ):
        raise ContractError("generation: transition semantics drift")
    if transition_payload["artifact_receipt_ids"] != receipt_ids:
        raise ContractError("generation: transition receipt cohort drift")
    expected_updates = {
        (
            OLD_BUILT[path][1],
            "built_candidate",
            path,
            OLD_BUILT[path][0],
            "superseded",
        )
        for path in OLD_BUILT
    } | {
        ("present", "built_candidate", path, new_rows[path]["receipt_event_id"], "verified")
        for path in NEW_BUILT_KINDS
    }
    updates = transition_payload["artifact_status_updates"]
    if not isinstance(updates, list) or len(updates) != 6:
        raise ContractError("generation: transition must contain exactly six status updates")
    actual_updates: set[tuple[str, str, str, str, str]] = set()
    for index, update in enumerate(updates):
        item = require_keys(
            update,
            {"from_status", "gate_role", "path", "receipt_event_id", "to_status"},
            f"generation.transition.update[{index}]",
        )
        actual_updates.add(
            (
                _string(item["from_status"], f"update[{index}].from_status"),
                _string(item["gate_role"], f"update[{index}].gate_role"),
                _string(item["path"], f"update[{index}].path"),
                _event_id(item["receipt_event_id"], f"update[{index}].receipt_event_id"),
                _string(item["to_status"], f"update[{index}].to_status"),
            )
        )
    if actual_updates != expected_updates:
        raise ContractError("generation: transition status rotation drift")
    review_id = _event_id(transition_payload["evidence_event_id"], "generation.review_id")
    review = validate_event(events.get(review_id), review_id)
    if review["kind"] != "referee" or review["actor"] != "fresh-role-scope-built-referee":
        raise ContractError("generation: wrong review actor/kind")
    review_payload = require_keys(
        review["payload"],
        {
            "artifact_receipt_ids",
            "independence",
            "punch_closure_receipt_ids",
            "report",
            "review_kind",
            "reviewed_commit",
            "role",
            "session",
            "sha256",
            "summary",
            "verdict",
        },
        "generation.review.payload",
    )
    if (
        review_payload["artifact_receipt_ids"] != receipt_ids
        or review_payload["punch_closure_receipt_ids"] != []
        or review_payload["report"] != REPORT_PATH
        or review_payload["review_kind"] != "software"
        or review_payload["role"] != "built_rig_referee"
        or review_payload["verdict"] != "PASS"
        or review_payload["reviewed_commit"] != transition["commit"]
    ):
        raise ContractError("generation: built review binding drift")
    report = require_keys(report_identity, {"commit", "sha256"}, "generation.report_identity")
    if report["commit"] != review_payload["reviewed_commit"] or report["sha256"] != review_payload["sha256"]:
        raise ContractError("generation: built report identity mismatch")
    review_intro = intro_by_event.get(review_id)
    transition_intro = intro_by_event.get(transition_id)
    if review_intro is None or transition_intro != review_intro:
        raise ContractError("generation: review and transition are not atomically introduced")
    handoff_candidates = [
        event
        for event in events.values()
        if isinstance(event, dict)
        and event.get("kind") == "handoff"
        and event.get("actor") == "codex-role-scope-builder"
    ]
    if len(handoff_candidates) != 1:
        raise ContractError("generation: expected exactly one v1.2 builder handoff event")
    handoff = validate_event(handoff_candidates[0], handoff_candidates[0].get("id", ""))
    handoff_id = handoff["id"]
    handoff_intro = intro_by_event.get(handoff_id)
    if handoff_intro is None:
        raise ContractError("generation: builder handoff introduction missing")
    handoff_payload = require_keys(
        handoff["payload"],
        {
            "dirty_paths",
            "model",
            "next_actions",
            "provider",
            "role",
            "session",
            "status",
            "summary",
            "validation",
        },
        "generation.builder_handoff.payload",
    )
    if (
        handoff["commit"] != receipt_intro
        or handoff_payload["dirty_paths"] != []
        or handoff_payload["role"] != "builder"
        or handoff_payload["status"] != "complete"
        or handoff_payload["session"] != next(iter(receipt_sessions))
    ):
        raise ContractError("generation: builder handoff binding drift")
    reviewed_commit = review_payload["reviewed_commit"]
    if parents_by_commit.get(handoff_intro) != (receipt_intro,):
        raise ContractError("generation: builder handoff is not sole-parent child of receipt commit")
    if parents_by_commit.get(reviewed_commit) != (handoff_intro,):
        raise ContractError("generation: review report commit is not sole-parent child of handoff commit")
    if parents_by_commit.get(review_intro) != (review_payload["reviewed_commit"],):
        raise ContractError("generation: review introduction is not sole-parent child of reviewed commit")
    expected_handoff_paths = {
        "generated/program_graph.json",
        "generated/program_status.md",
        f"program/events/{handoff_id}.json",
    }
    if changed_paths_by_commit.get(handoff_intro) != expected_handoff_paths:
        raise ContractError("generation: handoff commit must change exactly handoff event+two views")
    if changed_paths_by_commit.get(reviewed_commit) != {REPORT_PATH}:
        raise ContractError("generation: review report commit must change exactly the report")
    expected_review_paths = {
        PACKET_PATH,
        f"program/events/{review_id}.json",
        f"program/events/{transition_id}.json",
    }
    if changed_paths_by_commit.get(review_intro) != expected_review_paths:
        raise ContractError("generation: review commit must change exactly packet+referee+transition events")
    return {
        "builder_handoff_event_id": handoff_id,
        "built_review_event_id": review_id,
        "built_transition_event_id": transition_id,
        "contract_receipt_event_id": new_rows[CONTRACT_PATH]["receipt_event_id"],
        "runner_receipt_event_id": new_rows[RUNNER_PATH]["receipt_event_id"],
        "source_commit": source_commit,
    }


def _git(root: Path, *args: str) -> bytes:
    completed = run_checked((GIT, "-C", str(root), *args))
    return completed.stdout


def _git_text(root: Path, *args: str) -> str:
    return _git(root, *args).decode("utf-8").strip()


def _introduction_commit(root: Path, relative_path: str) -> str:
    lines = [
        line
        for line in _git_text(
            root, "log", "--diff-filter=A", "--format=%H", "HEAD", "--", relative_path
        ).splitlines()
        if line
    ]
    if len(lines) != 1 or not HEX40.fullmatch(lines[0]):
        raise ContractError(f"generation: expected one introduction commit for {relative_path}")
    return lines[0]


def _commit_parents(root: Path, commit: str) -> tuple[str, ...]:
    fields = _git_text(root, "rev-list", "--parents", "-n", "1", commit).split()
    if not fields or fields[0] != commit:
        raise ContractError(f"generation: cannot resolve parents for {commit}")
    return tuple(fields[1:])


def _require_ancestor(root: Path, ancestor: str, descendant: str) -> None:
    completed = subprocess.run(
        [GIT, "-C", str(root), "merge-base", "--is-ancestor", ancestor, descendant],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=os.environ.copy(),
    )
    if completed.returncode != 0:
        raise ContractError(f"generation: {ancestor} is not an ancestor of {descendant}")


def _require_current_blob_identity(
    root: Path, relative_path: str, commit: str, label: str
) -> bytes:
    current_raw, _current_stat = safe_read_regular(root / relative_path, f"{label}.current")
    committed_raw = _git(root, "show", f"{commit}:{relative_path}")
    if current_raw != committed_raw:
        raise ContractError(
            f"{label}: current bytes differ from immutable commit blob {commit}:{relative_path}"
        )
    return current_raw


def validate_preserved_v1_0_contract(value: Any) -> None:
    base = value if isinstance(value, dict) else {}
    if base.get("top_level_commands") != list(PRESERVED_V1_0_COMMANDS):
        raise ContractError("generation: preserved v1.0 top-level command metadata drift")
    if base.get("interpreter") != PRESERVED_V1_0_INTERPRETER:
        raise ContractError("generation: preserved v1.0 interpreter metadata drift")
    host = base.get("host_environment")
    if not isinstance(host, dict):
        raise ContractError("generation: preserved v1.0 host metadata absent")
    for key, expected in PRESERVED_V1_0_HOST.items():
        if host.get(key) != expected:
            raise ContractError(f"generation: preserved v1.0 host field drift: {key}")
    if host.get("shell_requirement") != (
        "/bin/bash or /bin/zsh with byte-preserving redirection and pipefail disabled for the "
        "two independently captured exit codes"
    ):
        raise ContractError("generation: v1.0 superseded shell clause identity drift")
    if host.get("locale_rule") != (
        "Record LC_ALL and LANG in the execution log. Do not change them after preflight."
    ):
        raise ContractError("generation: v1.0 superseded locale clause identity drift")


def verify_v1_1_fatal_authority(root: Path, head: str) -> None:
    report_raw = _require_current_blob_identity(
        root,
        V1_1_FATAL_REPORT_PATH,
        V1_1_FATAL_REPORT_COMMIT,
        "generation.v1_1_fatal_report",
    )
    if (
        len(report_raw) != V1_1_FATAL_REPORT_BYTES
        or sha256(report_raw) != V1_1_FATAL_REPORT_SHA256
    ):
        raise ContractError("generation: v1.1 FATAL report identity drift")
    event_specs = (
        (
            V1_1_FATAL_REVIEW_ID,
            V1_1_FATAL_REVIEW_INTRO,
            V1_1_FATAL_REVIEW_CONTENT_SHA256,
            V1_1_FATAL_REVIEW_FILE_SHA256,
            "referee",
            V1_1_FATAL_REPORT_COMMIT,
        ),
        (
            V1_1_FATAL_TRANSITION_ID,
            V1_1_FATAL_TRANSITION_INTRO,
            V1_1_FATAL_TRANSITION_CONTENT_SHA256,
            V1_1_FATAL_TRANSITION_FILE_SHA256,
            "transition",
            V1_1_FATAL_REPORT_COMMIT,
        ),
        (
            V1_1_FATAL_HANDOFF_ID,
            V1_1_FATAL_HANDOFF_INTRO,
            V1_1_FATAL_HANDOFF_CONTENT_SHA256,
            V1_1_FATAL_HANDOFF_FILE_SHA256,
            "handoff",
            V1_1_FATAL_REVIEW_INTRO,
        ),
    )
    authority_events: dict[str, dict[str, Any]] = {}
    for event_id, intro, content_digest, file_digest, kind, event_commit in event_specs:
        relative = f"program/events/{event_id}.json"
        if _introduction_commit(root, relative) != intro:
            raise ContractError(f"generation: v1.1 authority introduction drift: {event_id}")
        raw = _require_current_blob_identity(
            root, relative, intro, f"generation.v1_1_authority[{event_id}]"
        )
        if sha256(raw) != file_digest:
            raise ContractError(f"generation: v1.1 authority file digest drift: {event_id}")
        event = validate_event(strict_load(root / relative), event_id)
        if (
            event["content_sha256"] != content_digest
            or event["kind"] != kind
            or event["commit"] != event_commit
        ):
            raise ContractError(f"generation: v1.1 authority event drift: {event_id}")
        authority_events[event_id] = event
    review = authority_events[V1_1_FATAL_REVIEW_ID]
    review_payload = review["payload"]
    if (
        review["actor"] != "fresh-role-scope-built-referee"
        or review_payload.get("verdict") != "FATAL"
        or review_payload.get("report") != V1_1_FATAL_REPORT_PATH
        or review_payload.get("sha256") != V1_1_FATAL_REPORT_SHA256
        or review_payload.get("reviewed_commit") != V1_1_FATAL_REPORT_COMMIT
    ):
        raise ContractError("generation: v1.1 FATAL review binding drift")
    transition = authority_events[V1_1_FATAL_TRANSITION_ID]
    transition_payload = transition["payload"]
    if (
        transition["actor"] != "fresh-role-scope-built-referee"
        or transition_payload.get("from") != "building"
        or transition_payload.get("to") != "built_referee_blocked"
        or transition_payload.get("evidence_event_id") != V1_1_FATAL_REVIEW_ID
    ):
        raise ContractError("generation: v1.1 FATAL transition binding drift")
    handoff = authority_events[V1_1_FATAL_HANDOFF_ID]
    handoff_payload = handoff["payload"]
    if (
        handoff["actor"] != "fresh-role-scope-built-referee"
        or handoff_payload.get("role") != "built_rig_referee"
        or handoff_payload.get("status") != "failed"
    ):
        raise ContractError("generation: v1.1 FATAL handoff binding drift")
    if _commit_parents(root, V1_1_FATAL_REPORT_COMMIT) != (V1_1_BUILDER_HANDOFF_COMMIT,):
        raise ContractError("generation: v1.1 FATAL report parent drift")
    if _commit_parents(root, V1_1_FATAL_REVIEW_INTRO) != (V1_1_FATAL_REPORT_COMMIT,):
        raise ContractError("generation: v1.1 FATAL review parent drift")
    if _commit_parents(root, V1_1_FATAL_HANDOFF_INTRO) != (V1_1_FATAL_REVIEW_INTRO,):
        raise ContractError("generation: v1.1 FATAL handoff parent drift")
    if _changed_paths(root, V1_1_FATAL_REPORT_COMMIT) != {V1_1_FATAL_REPORT_PATH}:
        raise ContractError("generation: v1.1 FATAL report changed-path drift")
    if _changed_paths(root, V1_1_FATAL_REVIEW_INTRO) != {
        PACKET_PATH,
        f"program/events/{V1_1_FATAL_REVIEW_ID}.json",
        f"program/events/{V1_1_FATAL_TRANSITION_ID}.json",
    }:
        raise ContractError("generation: v1.1 FATAL review changed-path drift")
    if _changed_paths(root, V1_1_FATAL_HANDOFF_INTRO) != {
        "generated/program_graph.json",
        "generated/program_status.md",
        f"program/events/{V1_1_FATAL_HANDOFF_ID}.json",
    }:
        raise ContractError("generation: v1.1 FATAL handoff changed-path drift")
    _require_ancestor(root, V1_1_FATAL_HANDOFF_INTRO, head)


def verify_current_generation(root: Path) -> dict[str, str]:
    root = root.absolute()
    packet = strict_load(root / PACKET_PATH)
    rows = _artifact_rows(packet)
    event_ids = {BASE_RECEIPT_ID}
    for path in NEW_BUILT_KINDS:
        row = rows.get(path)
        if not isinstance(row, dict) or not isinstance(row.get("receipt_event_id"), str):
            raise ContractError(f"generation: missing v1.2 packet row: {path}")
        event_ids.add(row["receipt_event_id"])
    ready_entries = [
        item
        for item in packet.get("history", [])
        if isinstance(item, dict)
        and item.get("stage") == "ready_to_fire"
        and item.get("actor") == "fresh-role-scope-built-referee"
    ]
    if not ready_entries:
        raise ContractError("generation: no ready_to_fire review transition")
    transition_id = _string(ready_entries[-1].get("event_id"), "generation.transition_id")
    transition = strict_load(root / "program" / "events" / f"{transition_id}.json")
    event_ids.add(transition_id)
    review_id = _string(transition.get("payload", {}).get("evidence_event_id"), "generation.review_id")
    event_ids.add(review_id)
    review = strict_load(root / "program" / "events" / f"{review_id}.json")
    reviewed_commit = _hex(
        review.get("payload", {}).get("reviewed_commit"), 40, "generation.reviewed_commit"
    )
    report_parents = _commit_parents(root, reviewed_commit)
    if len(report_parents) != 1:
        raise ContractError("generation: review report commit must have one handoff parent")
    handoff_intro = report_parents[0]
    handoff_changed = _changed_paths(root, handoff_intro)
    handoff_event_paths = sorted(
        path
        for path in handoff_changed
        if path.startswith("program/events/")
        and path.endswith(".json")
        and "-OPS-DOMAIN-ROLE-SCOPE-handoff-" in path
    )
    if len(handoff_event_paths) != 1:
        raise ContractError("generation: handoff commit must introduce exactly one packet handoff event")
    handoff_id = handoff_event_paths[0].removeprefix("program/events/").removesuffix(".json")
    _event_id(handoff_id, "generation.builder_handoff_event_id")
    event_ids.add(handoff_id)
    events = {
        event_id: strict_load(root / "program" / "events" / f"{event_id}.json")
        for event_id in event_ids
    }
    head = _git_text(root, "rev-parse", "HEAD")
    verify_v1_1_fatal_authority(root, head)
    file_identities: dict[str, dict[str, Any]] = {}
    base_row = rows.get(BASE_EXECUTION_PATH)
    if not isinstance(base_row, dict):
        raise ContractError("generation: missing frozen v1.0 execution manifest row")
    if (
        base_row.get("commit") != BASE_EXECUTION_COMMIT
        or base_row.get("bytes") != BASE_EXECUTION_BYTES
        or base_row.get("sha256") != BASE_EXECUTION_SHA256
    ):
        raise ContractError("generation: frozen v1.0 row commit/bytes/SHA identity drift")
    base_source_raw = _git(root, "show", f"{base_row.get('commit')}:{BASE_EXECUTION_PATH}")
    if len(base_source_raw) != BASE_EXECUTION_BYTES or sha256(base_source_raw) != BASE_EXECUTION_SHA256:
        raise ContractError("generation: frozen v1.0 commit blob bytes/SHA identity drift")
    base_current_raw, _base_stat = safe_read_regular(
        root / BASE_EXECUTION_PATH, "generation.base_execution_manifest"
    )
    if base_source_raw != base_current_raw:
        raise ContractError("generation: current v1.0 execution manifest bytes drift")
    base_object = load_legacy_frozen_json(
        base_source_raw, "generation.base_execution_manifest"
    )
    validate_preserved_v1_0_contract(base_object)
    file_identities[BASE_EXECUTION_PATH] = {
        "bytes": len(base_source_raw),
        "commit": base_row.get("commit"),
        "sha256": sha256(base_source_raw),
    }
    for path in NEW_BUILT_KINDS:
        row = rows[path]
        source_raw = _git(root, "show", f"{row['commit']}:{path}")
        current_raw, _current_stat = safe_read_regular(root / path, f"generation.source[{path}]")
        if source_raw != current_raw:
            raise ContractError(f"generation: current source drift: {path}")
        file_identities[path] = {
            "bytes": len(source_raw),
            "commit": row["commit"],
            "sha256": sha256(source_raw),
        }
        _require_ancestor(root, row["commit"], head)
    intro_by_event: dict[str, str] = {}
    parents_by_commit: dict[str, tuple[str, ...]] = {}
    for event_id in event_ids:
        relative = f"program/events/{event_id}.json"
        intro = _introduction_commit(root, relative)
        intro_by_event[event_id] = intro
        parents_by_commit[intro] = _commit_parents(root, intro)
        _require_ancestor(root, intro, head)
        _require_current_blob_identity(root, relative, intro, f"generation.event[{event_id}]")
    parents_by_commit[reviewed_commit] = _commit_parents(root, reviewed_commit)
    report_raw = _require_current_blob_identity(
        root, REPORT_PATH, reviewed_commit, "generation.built_review_report"
    )
    report_identity = {"commit": reviewed_commit, "sha256": sha256(report_raw)}
    source_commit = rows[CONTRACT_PATH]["commit"]
    receipt_intro = intro_by_event[rows[CONTRACT_PATH]["receipt_event_id"]]
    review_intro = intro_by_event[review_id]
    changed_paths_by_commit = {
        source_commit: _changed_paths(root, source_commit),
        receipt_intro: _changed_paths(root, receipt_intro),
        handoff_intro: handoff_changed,
        reviewed_commit: _changed_paths(root, reviewed_commit),
        review_intro: _changed_paths(root, review_intro),
    }
    result = validate_generation_records(
        packet,
        events,
        intro_by_event,
        parents_by_commit,
        changed_paths_by_commit,
        file_identities,
        report_identity,
    )
    _require_ancestor(root, result["source_commit"], reviewed_commit)
    return result


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def lstat_no_symlink_ancestors(path: Path, label: str) -> os.stat_result:
    absolute = Path(os.path.abspath(str(path)))
    current = Path(absolute.anchor)
    result = os.lstat(current)
    if stat_module.S_ISLNK(result.st_mode):
        raise ContractError(f"{label}: symlink ancestor refused: {current}")
    for part in absolute.parts[1:]:
        current = current / part
        result = os.lstat(current)
        if stat_module.S_ISLNK(result.st_mode):
            raise ContractError(f"{label}: symlink ancestor refused: {current}")
    return result


def _open_parent_directory(path: Path, label: str) -> tuple[int, str]:
    """Open every parent component with O_NOFOLLOW under the cooperative-local model."""
    absolute = Path(os.path.abspath(str(path)))
    if absolute.name in {"", ".", ".."}:
        raise ContractError(f"{label}: invalid leaf path")
    directory_flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0)
    current_fd = os.open(absolute.anchor, directory_flags)
    try:
        for part in absolute.parts[1:-1]:
            next_fd = os.open(part, directory_flags, dir_fd=current_fd)
            os.close(current_fd)
            current_fd = next_fd
            current_stat = os.fstat(current_fd)
            if not stat_module.S_ISDIR(current_stat.st_mode):
                raise ContractError(f"{label}: non-directory ancestor {part}")
        return current_fd, absolute.name
    except BaseException:
        os.close(current_fd)
        raise


def safe_read_regular(path: Path, label: str) -> tuple[bytes, os.stat_result]:
    parent_fd, leaf = _open_parent_directory(path, label)
    file_fd = -1
    try:
        file_fd = os.open(leaf, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0), dir_fd=parent_fd)
        before = os.fstat(file_fd)
        if not stat_module.S_ISREG(before.st_mode):
            raise ContractError(f"{label}: expected regular file")
        if before.st_nlink != 1:
            raise ContractError(f"{label}: hardlink count {before.st_nlink} refused")
        chunks: list[bytes] = []
        while True:
            chunk = os.read(file_fd, 1024 * 1024)
            if not chunk:
                break
            chunks.append(chunk)
        after = os.fstat(file_fd)
        path_stat = os.stat(leaf, dir_fd=parent_fd, follow_symlinks=False)
        stable_fields = (
            before.st_dev,
            before.st_ino,
            before.st_nlink,
            before.st_size,
            before.st_mtime_ns,
        )
        if stable_fields != (
            after.st_dev,
            after.st_ino,
            after.st_nlink,
            after.st_size,
            after.st_mtime_ns,
        ) or (after.st_dev, after.st_ino) != (path_stat.st_dev, path_stat.st_ino):
            raise ContractError(f"{label}: file identity changed during descriptor read")
        raw = b"".join(chunks)
        if len(raw) != after.st_size:
            raise ContractError(f"{label}: descriptor byte count changed during read")
        return raw, after
    finally:
        if file_fd >= 0:
            os.close(file_fd)
        os.close(parent_fd)


def _snapshot_optional_regular(path: Path, label: str) -> dict[str, Any] | None:
    if not os.path.lexists(path):
        return None
    raw, file_stat = safe_read_regular(path, label)
    return {
        "bytes": raw,
        "device": file_stat.st_dev,
        "inode": file_stat.st_ino,
        "link_count": file_stat.st_nlink,
        "mode": file_stat.st_mode,
    }


def regular_file_stat(path: Path, label: str) -> os.stat_result:
    result = lstat_no_symlink_ancestors(path, label)
    if not stat_module.S_ISREG(result.st_mode):
        raise ContractError(f"{label}: expected regular file")
    if result.st_nlink != 1:
        raise ContractError(f"{label}: hardlink count {result.st_nlink} refused")
    return result


def _create_new_rw_file(path: Path, mode: int = 0o600) -> Any:
    parent_fd, leaf = _open_parent_directory(path, f"create[{path}]")
    fd = -1
    try:
        flags = os.O_RDWR | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(leaf, flags, mode, dir_fd=parent_fd)
        os.fsync(parent_fd)
        handle = os.fdopen(fd, "w+b", buffering=0)
        fd = -1
        return handle
    finally:
        if fd >= 0:
            os.close(fd)
        os.close(parent_fd)


def _mkdir_new_directory(path: Path, mode: int = 0o700) -> None:
    parent_fd, leaf = _open_parent_directory(path, f"mkdir[{path}]")
    try:
        os.mkdir(leaf, mode, dir_fd=parent_fd)
        os.fsync(parent_fd)
    finally:
        os.close(parent_fd)


def path_identity(path: Path, label: str) -> dict[str, Any]:
    logical = Path(os.path.abspath(str(path)))
    stat = lstat_no_symlink_ancestors(logical, label)
    if not stat_module.S_ISDIR(stat.st_mode):
        raise ContractError(f"{label}: expected directory")
    return {
        "device": stat.st_dev,
        "inode": stat.st_ino,
        "link_count": stat.st_nlink,
        "logical_path": str(logical),
        "real_path": os.path.realpath(logical),
    }


def _path_within(child: str, parent: str) -> bool:
    try:
        return os.path.commonpath((child, parent)) == parent
    except ValueError:
        return False


def _capture(
    argv: Iterable[str],
    cwd: Path | None = None,
    *,
    timeout: int = 600,
    env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[bytes]:
    command = tuple(argv)
    if command in COMMANDS:
        raise ContractError("preflight guard refused frozen target command")
    return subprocess.run(
        list(command),
        cwd=None if cwd is None else str(cwd),
        check=False,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=os.environ.copy() if env is None else dict(env),
        timeout=timeout,
    )


def _timeout_partial_bytes(value: bytes | None, label: str) -> bytes:
    if value is None:
        return b""
    if not isinstance(value, bytes):
        raise ContractError(f"{label}: binary subprocess yielded nonbytes timeout capture")
    return value


def _require_zero(completed: subprocess.CompletedProcess[bytes], label: str) -> None:
    if completed.returncode != 0:
        raise PreflightFailure(
            label,
            f"exit={completed.returncode} stdout_sha256={sha256(completed.stdout)} stderr_sha256={sha256(completed.stderr)}",
        )


def _official_output_paths(root: Path) -> list[Path]:
    return [root / path for path in (PREFLIGHT_PATH, LOG_PATH, VERDICT_PATH, INCIDENT_PATH)]


def _require_output_components(root: Path, output: Path) -> None:
    relative = output.relative_to(root)
    cursor = root
    for part in relative.parts[:-1]:
        cursor = cursor / part
        if cursor.is_symlink():
            raise PreflightFailure("official_outputs", f"symlink component refused: {cursor}")


def _verify_frozen_files(root: Path, label: str) -> None:
    for relative, (expected_bytes, expected_sha) in FROZEN_REPOSITORY_FILES.items():
        raw, _stat = safe_read_regular(root / relative, f"{label}[{relative}]")
        if len(raw) != expected_bytes or sha256(raw) != expected_sha:
            raise PreflightFailure(label, f"frozen file drift: {relative}")


def _porcelain_paths(raw: bytes) -> set[str]:
    paths: set[str] = set()
    for record in raw.split(b"\x00"):
        if not record:
            continue
        if len(record) < 4 or record[2:3] != b" ":
            raise ContractError("lifecycle: unsupported porcelain record")
        paths.add(record[3:].decode("utf-8"))
    return paths


def _lifecycle_ref(
    root: Path, expected_stage: str, allowed_dirty_paths: set[str] | None = None
) -> dict[str, Any]:
    root_id = path_identity(root, "lifecycle_root")
    common_path = Path(_git_text(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    branch = _git_text(root, "symbolic-ref", "--quiet", "--short", "HEAD")
    head = _git_text(root, "rev-parse", "HEAD")
    tree = _git_text(root, "rev-parse", "HEAD^{tree}")
    porcelain = _git(root, "status", "--porcelain=v1", "-z")
    packet = strict_load(root / PACKET_PATH)
    stage = packet.get("stage")
    if stage != expected_stage:
        raise ContractError(f"lifecycle: expected stage {expected_stage}, got {stage!r}")
    value = {
        "branch": branch,
        "common_dir": path_identity(common_path, "lifecycle_common_dir"),
        "head": head,
        "porcelain": stream_record(porcelain),
        "root": root_id,
        "stage": stage,
        "tree": tree,
    }
    validate_lifecycle_ref(value, "lifecycle", {expected_stage})
    if porcelain:
        dirty_paths = _porcelain_paths(porcelain)
        if allowed_dirty_paths is None or not dirty_paths <= allowed_dirty_paths:
            raise ContractError(
                f"lifecycle: disallowed dirty paths {sorted(dirty_paths)} ({len(porcelain)} porcelain bytes)"
            )
    return value


def _verify_interpreter_and_git() -> dict[str, Any]:
    if os.path.realpath(PYTHON) != PYTHON_REAL:
        raise PreflightFailure("interpreter", "resolved interpreter path drift")
    python_raw, _python_stat = safe_read_regular(Path(PYTHON_REAL), "interpreter.executable")
    if len(python_raw) != PYTHON_BYTES or sha256(python_raw) != PYTHON_SHA256:
        raise PreflightFailure("interpreter", "interpreter executable identity drift")
    cfg_raw, _cfg_stat = safe_read_regular(Path(PYVENV_CFG), "interpreter.pyvenv_cfg")
    if len(cfg_raw) != PYVENV_BYTES or sha256(cfg_raw) != PYVENV_SHA256:
        raise PreflightFailure("interpreter", "pyvenv.cfg identity drift")
    probe_script = (
        "import importlib.metadata,json,platform,sys,sysconfig;"
        "print(json.dumps({"
        "'architecture':platform.machine(),"
        "'base_prefix':sys.base_prefix,"
        "'cache_tag':sys.implementation.cache_tag,"
        "'executable':sys.executable,"
        "'implementation':platform.python_implementation(),"
        "'pip_version':importlib.metadata.version('pip'),"
        "'platform_string':platform.platform(),"
        "'soabi':sysconfig.get_config_var('SOABI'),"
        "'venv_prefix':sys.prefix,"
        "'version':platform.python_version(),"
        "'version_long':sys.version},sort_keys=True,separators=(',',':')))"
    )
    probe = _capture((PYTHON, "-I", "-c", probe_script), env=TARGET_ENVIRONMENT)
    _require_zero(probe, "interpreter")
    if probe.stderr != b"" or not probe.stdout.endswith(b"\n"):
        raise PreflightFailure("interpreter", "interpreter probe bytes drift")
    try:
        observed = json.loads(
            probe.stdout.decode("utf-8"),
            object_pairs_hook=_reject_pairs,
            parse_constant=_reject_constant,
        )
    except (ContractError, UnicodeError, json.JSONDecodeError) as exc:
        raise PreflightFailure("interpreter", "interpreter probe JSON invalid") from exc
    expected_probe = {
        "architecture": HOST_ARCHITECTURE,
        "base_prefix": PYTHON_BASE_PREFIX,
        "cache_tag": PYTHON_CACHE_TAG,
        "executable": PYTHON,
        "implementation": "CPython",
        "pip_version": PIP_VERSION,
        "platform_string": HOST_PLATFORM_STRING,
        "soabi": PYTHON_SOABI,
        "venv_prefix": PYTHON_VENV_PREFIX,
        "version": PYTHON_VERSION,
        "version_long": PYTHON_VERSION_LONG,
    }
    if observed != expected_probe:
        raise PreflightFailure("interpreter", "preserved interpreter/architecture/platform drift")
    product_version = _capture(
        ("/usr/bin/sw_vers", "-productVersion"), env=TARGET_ENVIRONMENT
    )
    build_version = _capture(
        ("/usr/bin/sw_vers", "-buildVersion"), env=TARGET_ENVIRONMENT
    )
    _require_zero(product_version, "host_environment")
    _require_zero(build_version, "host_environment")
    if (
        product_version.stdout != b"15.6.1\n"
        or product_version.stderr != b""
        or build_version.stdout != b"24G90\n"
        or build_version.stderr != b""
    ):
        raise PreflightFailure("host_environment", "preserved macOS version/build drift")
    git_probe = _capture((GIT, "--version"), env=TARGET_ENVIRONMENT)
    _require_zero(git_probe, "git")
    if git_probe.stdout != GIT_VERSION_STDOUT or git_probe.stderr != b"":
        raise PreflightFailure("git", "Git version bytes drift")
    contaminated = sorted(name for name in FORBIDDEN_GIT_ENV if name in os.environ)
    if contaminated:
        raise PreflightFailure("git_environment", f"forbidden Git environment: {contaminated}")
    if "FOUNDATION_COORD_HOME" in os.environ:
        raise PreflightFailure("coordination_environment", "FOUNDATION_COORD_HOME must be absent")
    selected_python3 = shutil.which("python3", path=TARGET_ENVIRONMENT["PATH"])
    if selected_python3 is None or os.path.realpath(selected_python3) != PYTHON_REAL:
        raise PreflightFailure("interpreter", "sanitized PATH does not select the frozen python3")
    selected_raw, _selected_stat = safe_read_regular(
        Path(os.path.realpath(selected_python3)), "interpreter.selected_python3"
    )
    if len(selected_raw) != PYTHON_BYTES or sha256(selected_raw) != PYTHON_SHA256:
        raise PreflightFailure("interpreter", "sanitized PATH python3 bytes drift")
    identity = {
        "host": dict(PRESERVED_V1_0_HOST),
        "interpreter": dict(PRESERVED_V1_0_INTERPRETER),
    }
    validate_execution_identity_ref(identity, "execution_identity")
    return identity


def _process_census() -> bytes:
    completed = _capture(("/bin/ps", "-axo", "pid=,ppid=,etime=,command="))
    _require_zero(completed, "process_census")
    if completed.stderr:
        raise PreflightFailure("process_census", "ps emitted stderr")
    processes: dict[int, tuple[int, str]] = {}
    for raw_line in completed.stdout.decode("utf-8", errors="strict").splitlines():
        fields = raw_line.strip().split(None, 3)
        if len(fields) != 4 or not fields[0].isdigit() or not fields[1].isdigit():
            continue
        processes[int(fields[0])] = (int(fields[1]), fields[3])
    ancestors = {os.getpid()}
    cursor = os.getpid()
    while cursor in processes:
        parent = processes[cursor][0]
        if parent <= 0 or parent in ancestors:
            break
        ancestors.add(parent)
        cursor = parent
    conflicts = []
    for pid, (_parent, command) in processes.items():
        if pid in ancestors:
            continue
        matched = [pattern for pattern in PROCESS_DENY_PATTERNS if pattern in command]
        if matched:
            conflicts.append((pid, matched))
    if conflicts:
        raise PreflightFailure("process_census", f"competing process matches: {conflicts}")
    return completed.stdout


def _worktree_paths(root: Path) -> list[str]:
    raw = _git(root, "worktree", "list", "--porcelain", "-z")
    paths = []
    for field in raw.split(b"\x00"):
        if field.startswith(b"worktree "):
            paths.append(os.path.realpath(field[len(b"worktree ") :].decode("utf-8")))
    if not paths:
        raise PreflightFailure("clone_destination", "Git reported no live worktrees")
    return paths


def _validate_clone_destination(root: Path, clone_root: Path) -> tuple[Path, list[str]]:
    clone = Path(os.path.abspath(str(clone_root)))
    if not clone.is_absolute():
        raise PreflightFailure("clone_destination", "clone path must be absolute")
    if os.path.lexists(clone):
        raise PreflightFailure("clone_destination", "clone destination already exists or is symlink")
    parent = clone.parent
    try:
        parent_stat = lstat_no_symlink_ancestors(parent, "clone_parent")
    except FileNotFoundError as exc:
        raise PreflightFailure("clone_destination", "clone parent is absent") from exc
    if not stat_module.S_ISDIR(parent_stat.st_mode):
        raise PreflightFailure("clone_destination", "clone parent must be an existing nonsymlink directory")
    clone_real = os.path.realpath(clone)
    worktrees = _worktree_paths(root)
    for worktree in worktrees:
        if _path_within(clone_real, worktree) or _path_within(worktree, clone_real):
            raise PreflightFailure("clone_destination", f"clone overlaps live worktree: {worktree}")
    return clone, worktrees


def _attempt_ref(clone_root: Path) -> dict[str, Any]:
    attempt = Path(os.path.abspath(str(clone_root) + ".attempt-v1-2"))
    return {
        "logical_path": str(attempt),
        "parent": path_identity(attempt.parent, "attempt_parent"),
        "real_path": os.path.realpath(attempt),
    }


def _validate_attempt_destination(
    attempt_ref: dict[str, Any], clone_root: Path, worktrees: list[str]
) -> None:
    validate_absent_path_ref(attempt_ref, "attempt")
    attempt = Path(attempt_ref["logical_path"])
    expected_attempt = Path(os.path.abspath(str(clone_root) + ".attempt-v1-2"))
    if attempt != expected_attempt or attempt_ref["real_path"] != os.path.realpath(expected_attempt):
        raise PreflightFailure("attempt_destination", "attempt root is not exact C sibling")
    if os.path.lexists(attempt):
        raise PreflightFailure("attempt_destination", "attempt root already exists or is symlink")
    if path_identity(attempt.parent, "attempt_parent") != attempt_ref["parent"]:
        raise PreflightFailure("attempt_destination", "attempt parent identity drift")
    attempt_real = attempt_ref["real_path"]
    clone_real = os.path.realpath(clone_root)
    if _path_within(attempt_real, clone_real) or _path_within(clone_real, attempt_real):
        raise PreflightFailure("attempt_destination", "attempt root overlaps clone root")
    for worktree in worktrees:
        if _path_within(attempt_real, worktree) or _path_within(worktree, attempt_real):
            raise PreflightFailure("attempt_destination", f"attempt root overlaps live worktree: {worktree}")


def _clone_ref(
    clone_root: Path, source_ref: dict[str, Any], *, require_clean: bool = True
) -> dict[str, Any]:
    head = _git_text(clone_root, "rev-parse", "HEAD")
    tree = _git_text(clone_root, "rev-parse", "HEAD^{tree}")
    porcelain = _git(clone_root, "status", "--porcelain=v1", "-z")
    symbolic = _capture((GIT, "-C", str(clone_root), "symbolic-ref", "--quiet", "--short", "HEAD"))
    if symbolic.returncode != 1 or symbolic.stdout or symbolic.stderr:
        raise PreflightFailure("clone_identity", "clone is branch-attached or symbolic-ref probe drifted")
    common_path = Path(
        _git_text(clone_root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    )
    value = {
        "common_dir": path_identity(common_path, "clone_common_dir"),
        "detached": True,
        "head": head,
        "porcelain": stream_record(porcelain),
        "root": path_identity(clone_root, "clone_root"),
        "source_root": source_ref["root"],
        "tree": tree,
    }
    validate_clone_ref(value, "clone")
    if require_clean and porcelain:
        raise PreflightFailure("clone_identity", "clone is dirty")
    if value["common_dir"]["real_path"] == source_ref["common_dir"]["real_path"]:
        raise PreflightFailure("clone_identity", "clone shares source Git common directory")
    _verify_frozen_files(clone_root, "clone_frozen_files")
    return value


def perform_preflight(lifecycle_root: Path, clone_root: Path) -> int:
    started_at = utc_now()
    root = Path(os.path.abspath(str(lifecycle_root)))
    normalized_clone = Path(os.path.abspath(str(clone_root)))
    preflight_output = root / PREFLIGHT_PATH
    try:
        generation = verify_current_generation(root)
        lifecycle = _lifecycle_ref(root, "ready_to_fire")
        require_absent_output(preflight_output)
    except (ContractError, OSError, UnicodeError, ValueError, KeyboardInterrupt) as exc:
        raise ContractError(
            "preflight: preauthority/publication-path refusal; no official carrier or target launch"
        ) from exc
    try:
        attempt = _attempt_ref(normalized_clone)
    except (ContractError, OSError, UnicodeError, ValueError, KeyboardInterrupt) as exc:
        raise ContractError(
            "preflight: publication-impossible attempt-reference refusal; no official carrier or target launch"
        ) from exc
    checks: list[dict[str, Any]] = []
    process_raw = b""
    clone_value: dict[str, Any] | None = None
    execution_identity: dict[str, Any] | None = None
    materialization_raw = {
        "checkout_stderr": b"",
        "checkout_stdout": b"",
        "clone_stderr": b"",
        "clone_stdout": b"",
    }

    def passed(check_id: str, detail: str) -> None:
        checks.append({"detail": detail, "id": check_id, "ok": True})

    current_check_id = PREFLIGHT_CHECK_IDS[0]
    try:
        current_check_id = "official_outputs"
        for output in _official_output_paths(root):
            _require_output_components(root, output)
            if output != preflight_output:
                require_absent_output(output)
        passed("official_outputs", "all four official execution outputs absent and nonsymlinked")
        current_check_id = "interpreter_git"
        execution_identity = _verify_interpreter_and_git()
        passed("interpreter_git", "exact interpreter, pyvenv.cfg, Git version, and clean Git environment")
        current_check_id = "lifecycle_frozen_files"
        _verify_frozen_files(root, "lifecycle_frozen_files")
        passed("lifecycle_frozen_files", "all frozen repository control files match")
        current_check_id = "process_census"
        process_raw = _process_census()
        passed("process_census", "no competing build, target test, strict check, or generated-view process")
        current_check_id = "clone_destination"
        clone, worktrees = _validate_clone_destination(root, normalized_clone)
        passed("clone_destination", "fresh destination is outside every live worktree")
        current_check_id = "attempt_destination"
        _validate_attempt_destination(attempt, clone, worktrees)
        passed("attempt_destination", "derived attempt root is fresh and outside clone/live worktrees")
        current_check_id = "target_object"
        target_tree = _git_text(root, "rev-parse", f"{TARGET_COMMIT}^{{tree}}")
        if target_tree != TARGET_TREE:
            raise PreflightFailure("target_object", "source target tree drift")
        passed("target_object", "exact target commit/tree exists in lifecycle source")
        current_check_id = "clone_materialization"
        clone_command = (GIT, "clone", "--no-local", "--no-hardlinks", "--no-checkout", str(root), str(clone))
        try:
            clone_process = _capture(clone_command)
        except subprocess.TimeoutExpired as exc:
            materialization_raw["clone_stdout"] = _timeout_partial_bytes(
                exc.stdout, "clone_materialization.stdout"
            )
            materialization_raw["clone_stderr"] = _timeout_partial_bytes(
                exc.stderr, "clone_materialization.stderr"
            )
            raise PreflightFailure(
                "clone_materialization",
                f"timed out after {exc.timeout} seconds with exact partial streams retained",
            ) from exc
        materialization_raw["clone_stdout"] = clone_process.stdout
        materialization_raw["clone_stderr"] = clone_process.stderr
        _require_zero(clone_process, "clone_materialization")
        passed("clone_materialization", "fresh --no-local --no-hardlinks --no-checkout clone complete")
        current_check_id = "clone_checkout"
        checkout_command = (GIT, "-C", str(clone), "checkout", "--detach", TARGET_COMMIT)
        try:
            checkout_process = _capture(checkout_command)
        except subprocess.TimeoutExpired as exc:
            materialization_raw["checkout_stdout"] = _timeout_partial_bytes(
                exc.stdout, "clone_checkout.stdout"
            )
            materialization_raw["checkout_stderr"] = _timeout_partial_bytes(
                exc.stderr, "clone_checkout.stderr"
            )
            raise PreflightFailure(
                "clone_checkout",
                f"timed out after {exc.timeout} seconds with exact partial streams retained",
            ) from exc
        materialization_raw["checkout_stdout"] = checkout_process.stdout
        materialization_raw["checkout_stderr"] = checkout_process.stderr
        _require_zero(checkout_process, "clone_checkout")
        passed("clone_checkout", "exact target checked out detached")
        current_check_id = "clone_identity"
        clone_value = _clone_ref(clone, lifecycle)
        passed("clone_identity", "target commit/tree, detached state, cleanliness, common-dir separation, and frozen files verified")
        current_check_id = "lifecycle_recheck"
        generation_after = verify_current_generation(root)
        lifecycle_after = _lifecycle_ref(root, "ready_to_fire")
        if generation_after != generation or lifecycle_after != lifecycle:
            raise PreflightFailure("lifecycle_recheck", "lifecycle or built generation changed during preflight")
        passed("lifecycle_recheck", "source lineage and current built generation unchanged after materialization")
        status = "PASS"
    except (Exception, KeyboardInterrupt) as exc:
        detail = exc.detail if isinstance(exc, PreflightFailure) else f"{type(exc).__name__}: {exc}"
        checks.append({"detail": detail, "id": current_check_id, "ok": False})
        status = "STOP"
    materialization = {key: stream_record(raw) for key, raw in materialization_raw.items()}
    carrier = {
        "artifact_kind": "domain-role-scope-execution-preflight-v1.2",
        "attempt": attempt,
        "checks": checks,
        "clone": clone_value,
        "environment": dict(TARGET_ENVIRONMENT),
        "execution_identity": execution_identity,
        "generation": generation,
        "kind": "preflight",
        "lifecycle": lifecycle,
        "materialization": materialization,
        "packet": PACKET_ID,
        "process_census": stream_record(process_raw),
        "schema_version": "1.1",
        "status": status,
        "strict_expected_line": STRICT_LINE,
        "target_command_launches": 0,
        "timestamps": {"finished_at": utc_now(), "started_at": started_at},
        "token": f"DOMAIN-ROLE-SCOPE-V1-2-PREFLIGHT-{status}",
        "transition_reason_template": (
            "DOMAIN_ROLE_SCOPE_V1_2_LAUNCH attempt_root="
            + attempt["logical_path"]
            + " preflight_receipt={RECEIPT_EVENT_ID}; no-rerun launch journal"
        ),
    }
    try:
        validate_preflight(carrier)
        lifecycle_final = _lifecycle_ref(root, "ready_to_fire")
        generation_final = verify_current_generation(root)
        if lifecycle_final != lifecycle or generation_final != generation:
            raise ContractError("preflight: lifecycle drift before output publication")
        write_new_canonical(preflight_output, carrier)
    except (ContractError, OSError, UnicodeError, ValueError, KeyboardInterrupt) as exc:
        raise ContractError(
            "preflight: canonical preflight publication impossible; preserve any scar and publish no substitute"
        ) from exc
    if status == "STOP":
        preflight_ref = file_ref(preflight_output, PREFLIGHT_PATH)
        failed = [item for item in checks if not item["ok"]]
        incident = {
            "artifact_kind": "domain-role-scope-execution-incident-v1.2",
            "attempt": None,
            "authority_boundary": AUTHORITY_BOUNDARY,
            "failure_class": "preflight_stop",
            "generation": generation,
            "journal": None,
            "kind": "execution_incident",
            "launch_counts": {"focused": 0, "strict": 0},
            "launch_markers": [],
            "lifecycle": lifecycle,
            "lifecycle_target": "blocked",
            "message": "preflight STOP: "
            + "; ".join(f"{item['id']}={item['detail']}" for item in failed),
            "no_rerun": True,
            "packet": PACKET_ID,
            "preflight": preflight_ref,
            "raw_captures": [],
            "raw_files": [],
            "rerun_permitted": False,
            "running_transition_event_id": None,
            "schema_version": "1.1",
            "timestamp": utc_now(),
            "token": "DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT",
        }
        try:
            validate_incident(incident)
            write_new_canonical(root / INCIDENT_PATH, incident)
        except (ContractError, OSError, UnicodeError, ValueError, KeyboardInterrupt) as exc:
            raise ContractError(
                "preflight: canonical STOP incident publication impossible after preflight; "
                "preserve the partial official cohort for blocked invalidity"
            ) from exc
    print(carrier["token"])
    return 0 if status == "PASS" else 1


def file_ref(path: Path, display_path: str | None = None) -> dict[str, Any]:
    raw, stat = safe_read_regular(path, f"file_ref[{path}]")
    return {
        "bytes": len(raw),
        "device": stat.st_dev,
        "inode": stat.st_ino,
        "link_count": stat.st_nlink,
        "path": str(path) if display_path is None else display_path,
        "sha256": sha256(raw),
    }


def _changed_paths(root: Path, commit: str) -> set[str]:
    raw = _git(root, "diff-tree", "--no-commit-id", "--name-only", "-r", "-z", commit)
    return {item.decode("utf-8") for item in raw.split(b"\x00") if item}


def verify_execution_authority(
    root: Path,
    allowed_dirty_paths: set[str] | None = None,
) -> tuple[dict[str, Any], dict[str, str], dict[str, Any], dict[str, Any], str]:
    generation = verify_current_generation(root)
    lifecycle = _lifecycle_ref(root, "running", allowed_dirty_paths)
    packet = strict_load(root / PACKET_PATH)
    rows = _artifact_rows(packet)
    row = rows.get(PREFLIGHT_PATH)
    if not isinstance(row, dict):
        raise ContractError("execute: missing registered preflight row")
    require_keys(
        row,
        {"bytes", "commit", "kind", "path", "receipt_event_id", "sha256", "status"},
        "execute.preflight_row",
    )
    if (
        row["kind"] != "domain-role-scope-execution-preflight-v1.2"
        or row["path"] != PREFLIGHT_PATH
        or row["status"] != "verified"
    ):
        raise ContractError("execute: preflight packet row drift")
    preflight = strict_load(root / PREFLIGHT_PATH)
    validate_preflight(preflight)
    if preflight["status"] != "PASS" or preflight["clone"] is None:
        raise ContractError("execute: only a complete PASS preflight can launch")
    if preflight["generation"] != generation:
        raise ContractError("execute: preflight/current generation mismatch")
    preflight_raw, _preflight_stat = safe_read_regular(
        root / PREFLIGHT_PATH, "execute.preflight_source"
    )
    if (
        len(preflight_raw) != row["bytes"]
        or sha256(preflight_raw) != row["sha256"]
        or _git(root, "show", f"{row['commit']}:{PREFLIGHT_PATH}") != preflight_raw
    ):
        raise ContractError("execute: preflight source identity drift")
    preflight_source = _hex(row["commit"], 40, "execute.preflight_row.commit")
    preflight_parents = _commit_parents(root, preflight_source)
    if preflight_parents != (preflight["lifecycle"]["head"],):
        raise ContractError("execute: preflight source is not sole-parent child of frozen ready head")
    if _changed_paths(root, preflight_source) != {PREFLIGHT_PATH}:
        raise ContractError("execute: preflight source commit changed unexpected paths")
    receipt_id = _event_id(row["receipt_event_id"], "execute.preflight_row.receipt_event_id")
    receipt_path = f"program/events/{receipt_id}.json"
    receipt = strict_load(root / receipt_path)
    receipt = validate_event(receipt, receipt_id)
    validate_artifact_receipt(
        receipt,
        row,
        PREFLIGHT_PATH,
        "domain-role-scope-execution-preflight-v1.2",
        expected_actor="foundation-ci",
        expected_role="executor",
    )
    receipt_intro = _introduction_commit(root, receipt_path)
    _require_current_blob_identity(
        root, receipt_path, receipt_intro, "execute.preflight_receipt_event"
    )
    if _commit_parents(root, receipt_intro) != (preflight_source,):
        raise ContractError("execute: preflight receipt registration is not sole-parent atomic child")
    if _changed_paths(root, receipt_intro) != {PACKET_PATH, receipt_path}:
        raise ContractError("execute: preflight receipt registration changed unexpected paths")
    history = packet["history"]
    latest = history[-1]
    if not isinstance(latest, dict) or latest.get("stage") != "running":
        raise ContractError("execute: latest packet history is not running")
    transition_id = _event_id(latest.get("event_id"), "execute.running_transition_event_id")
    transition_path = f"program/events/{transition_id}.json"
    transition = validate_event(strict_load(root / transition_path), transition_id)
    if transition["actor"] != "foundation-ci" or transition["kind"] != "transition":
        raise ContractError("execute: wrong running transition actor/kind")
    payload = require_keys(
        transition["payload"],
        {"evidence_event_id", "from", "reason", "role", "session", "to"},
        "execute.running_transition.payload",
    )
    expected_reason = preflight["transition_reason_template"].replace(
        "{RECEIPT_EVENT_ID}", receipt_id
    )
    if (
        payload["evidence_event_id"] is not None
        or payload["from"] != "ready_to_fire"
        or payload["to"] != "running"
        or payload["role"] != "executor"
        or payload["reason"] != expected_reason
        or not isinstance(payload["session"], str)
        or not payload["session"]
    ):
        raise ContractError("execute: running transition semantics/reason drift")
    if transition["commit"] != receipt_intro:
        raise ContractError("execute: running transition.commit is not preflight registration intro")
    transition_intro = _introduction_commit(root, transition_path)
    _require_current_blob_identity(
        root, transition_path, transition_intro, "execute.running_transition_event"
    )
    if transition_intro != lifecycle["head"]:
        raise ContractError("execute: running transition is not exact current HEAD")
    if _commit_parents(root, transition_intro) != (receipt_intro,):
        raise ContractError("execute: running transition is not sole-parent child of receipt intro")
    if _changed_paths(root, transition_intro) != {PACKET_PATH, transition_path}:
        raise ContractError("execute: running transition changed unexpected paths")
    if latest.get("actor") != transition["actor"] or latest.get("at") != transition["at"]:
        raise ContractError("execute: packet history/transition identity mismatch")
    if preflight["clone"]["source_root"] != lifecycle["root"]:
        raise ContractError("execute: lifecycle root identity drift since preflight")
    return preflight, generation, lifecycle, row, transition_id


def _revalidate_launch_frontier(
    root: Path,
    preflight: dict[str, Any],
    generation: dict[str, str],
    lifecycle: dict[str, Any],
    transition_id: str,
) -> bytes:
    current_preflight, current_generation, current_lifecycle, _row, current_transition = (
        verify_execution_authority(root)
    )
    if (
        current_preflight != preflight
        or current_generation != generation
        or current_lifecycle != lifecycle
        or current_transition != transition_id
    ):
        raise ContractError("execute: launch authority changed at command frontier")
    clone_now = _clone_ref(Path(preflight["clone"]["root"]["logical_path"]), lifecycle)
    if clone_now != preflight["clone"]:
        raise ContractError("execute: clone changed at command frontier")
    _verify_frozen_files(root, "lifecycle_frozen_files")
    if _verify_interpreter_and_git() != preflight["execution_identity"]:
        raise ContractError("execute: preserved interpreter/host identity changed at frontier")
    process_raw = _process_census()
    for path in (root / LOG_PATH, root / VERDICT_PATH, root / INCIDENT_PATH):
        _require_output_components(root, path)
        require_absent_output(path)
    return process_raw


def validate_journal(value: Any) -> None:
    obj = require_keys(
        value,
        {
            "attempt",
            "clone",
            "commands",
            "generation",
            "kind",
            "lifecycle",
            "packet",
            "preflight",
            "rerun_permitted",
            "running_transition_event_id",
            "schema_version",
            "timestamp",
            "token",
        },
        "journal",
    )
    validate_identity(obj["attempt"], "journal.attempt")
    validate_clone_ref(obj["clone"], "journal.clone")
    if not isinstance(obj["commands"], list) or len(obj["commands"]) != 2:
        raise ContractError("journal.commands: exactly two required")
    for index, command in enumerate(obj["commands"], start=1):
        item = require_keys(
            command,
            {
                "argv",
                "launch_marker_path",
                "ordinal",
                "stderr_path",
                "stdout_path",
                "timeout_seconds",
            },
            f"journal.commands[{index - 1}]",
        )
        if _string_list(item["argv"], f"journal.commands[{index - 1}].argv") != list(
            COMMANDS[index - 1]
        ):
            raise ContractError(f"journal.commands[{index - 1}].argv: drift")
        if item["ordinal"] != index or item["timeout_seconds"] != COMMAND_TIMEOUTS_SECONDS[index - 1]:
            raise ContractError(f"journal.commands[{index - 1}]: ordinal/timeout drift")
        expected_paths = {
            "launch_marker_path": os.path.join(
                obj["attempt"]["logical_path"], f"command-{index}.launch.json"
            ),
            "stderr_path": os.path.join(
                obj["attempt"]["logical_path"], f"command-{index}.stderr.raw"
            ),
            "stdout_path": os.path.join(
                obj["attempt"]["logical_path"], f"command-{index}.stdout.raw"
            ),
        }
        for key, expected_path in expected_paths.items():
            path = _string(item[key], f"journal.commands[{index - 1}].{key}")
            if path != expected_path:
                raise ContractError(f"journal.commands[{index - 1}].{key}: exact path drift")
    validate_generation_ref(obj["generation"], "journal.generation")
    _enum(obj["kind"], {"launch_journal"}, "journal.kind")
    validate_lifecycle_ref(obj["lifecycle"], "journal.lifecycle", {"running"})
    _enum(obj["packet"], {PACKET_ID}, "journal.packet")
    validate_file_ref(obj["preflight"], "journal.preflight")
    if obj["preflight"]["path"] != PREFLIGHT_PATH:
        raise ContractError("journal.preflight.path: drift")
    if _boolean(obj["rerun_permitted"], "journal.rerun_permitted") is not False:
        raise ContractError("journal.rerun_permitted: must be false")
    _event_id(obj["running_transition_event_id"], "journal.running_transition_event_id")
    _enum(obj["schema_version"], {"1.1"}, "journal.schema_version")
    _timestamp(obj["timestamp"], "journal.timestamp")
    _enum(obj["token"], {"DOMAIN-ROLE-SCOPE-V1-2-LAUNCH-ARMED"}, "journal.token")


def validate_launch_marker(value: Any, ordinal: int, journal_sha256: str) -> None:
    obj = require_keys(
        value,
        {
            "argv",
            "command_ordinal",
            "journal_sha256",
            "kind",
            "packet",
            "running_transition_event_id",
            "schema_version",
            "timestamp",
            "token",
        },
        f"launch_marker[{ordinal}]",
    )
    if _string_list(obj["argv"], f"launch_marker[{ordinal}].argv") != list(COMMANDS[ordinal - 1]):
        raise ContractError(f"launch_marker[{ordinal}].argv: drift")
    if obj["command_ordinal"] != ordinal:
        raise ContractError(f"launch_marker[{ordinal}].command_ordinal: drift")
    if obj["journal_sha256"] != journal_sha256:
        raise ContractError(f"launch_marker[{ordinal}].journal_sha256: drift")
    _enum(obj["kind"], {"command_launch_marker"}, f"launch_marker[{ordinal}].kind")
    _enum(obj["packet"], {PACKET_ID}, f"launch_marker[{ordinal}].packet")
    _event_id(obj["running_transition_event_id"], f"launch_marker[{ordinal}].transition")
    _enum(obj["schema_version"], {"1.1"}, f"launch_marker[{ordinal}].schema_version")
    _timestamp(obj["timestamp"], f"launch_marker[{ordinal}].timestamp")
    if obj["token"] != f"DOMAIN-ROLE-SCOPE-V1-2-COMMAND-{ordinal}-LAUNCH-CLAIMED":
        raise ContractError(f"launch_marker[{ordinal}].token: drift")


def _raw_paths(attempt_root: Path) -> list[tuple[int, str, Path]]:
    return [
        (1, "stdout", attempt_root / "command-1.stdout.raw"),
        (1, "stderr", attempt_root / "command-1.stderr.raw"),
        (2, "stdout", attempt_root / "command-2.stdout.raw"),
        (2, "stderr", attempt_root / "command-2.stderr.raw"),
    ]


def _raw_file_ref(ordinal: int, stream_name: str, path: Path) -> dict[str, Any]:
    raw, stat = safe_read_regular(path, f"raw_file_ref[{path}]")
    return {
        "bytes": len(raw),
        "command_ordinal": ordinal,
        "device": stat.st_dev,
        "inode": stat.st_ino,
        "link_count": stat.st_nlink,
        "path": str(path),
        "sha256": sha256(raw),
        "stream": stream_name,
    }


def derive_launch_counts(marker_exists: tuple[bool, bool]) -> list[int]:
    if marker_exists == (False, True):
        raise ContractError("recovery: command-2 marker exists without command-1 marker")
    return [int(marker_exists[0]), int(marker_exists[1])]


def classify_output_cohort(
    preflight_status: str, incident_exists: bool, log_exists: bool, verdict_exists: bool
) -> str:
    if incident_exists and (log_exists or verdict_exists):
        raise ContractError("verify: incident cannot coexist with log or verdict")
    if verdict_exists:
        if not log_exists or preflight_status != "PASS":
            raise ContractError("verify: verdict lacks PASS preflight/log cohort")
        return "complete"
    if log_exists:
        raise ContractError("verify: orphan log without verdict")
    if incident_exists:
        return "incident"
    if preflight_status == "STOP":
        raise ContractError("verify: bare STOP preflight is invalid partial publication")
    raise ContractError("verify: PASS preflight has no execution closeout")


def derive_observations(command_one_stderr: bytes, command_two_stdout: bytes) -> dict[str, int]:
    return {
        "strict_expected_line_count": sum(
            line == STRICT_LINE.encode("utf-8") for line in command_two_stdout.splitlines()
        ),
        "unittest_ok_count": sum(line == b"OK" for line in command_one_stderr.splitlines()),
        "unittest_ran_one_count": len(
            re.findall(
                rb"(?m)^Ran 1 test in [0-9]+(?:\.[0-9]+)?s$", command_one_stderr
            )
        ),
    }


def derive_decision(exit_codes: list[int], observations: dict[str, int]) -> str:
    exact_observations = [
        observations.get("strict_expected_line_count"),
        observations.get("unittest_ok_count"),
        observations.get("unittest_ran_one_count"),
    ]
    return "PASS" if exit_codes == [0, 0] and exact_observations == [1, 1, 1] else "FAIL"


def _write_execution_incident(
    root: Path,
    preflight: dict[str, Any],
    generation: dict[str, str],
    lifecycle: dict[str, Any],
    attempt_identity: dict[str, Any],
    journal_ref: dict[str, Any],
    transition_id: str,
    launch_counts: list[int],
    raw_paths: list[tuple[int, str, Path]],
    failure_class: str,
    message: str,
) -> None:
    _validate_current_recovery_crosslinks(
        root,
        preflight,
        generation,
        lifecycle,
        transition_id,
        attempt_identity,
        journal_ref,
    )
    captures = [
        stream_record(safe_read_regular(path, f"incident.raw[{index}]")[0])
        for index, (_ordinal, _stream, path) in enumerate(raw_paths)
    ]
    journal = strict_load(Path(journal_ref["path"]))
    validate_journal(journal)
    marker_refs = []
    for command in journal["commands"]:
        marker_path = Path(command["launch_marker_path"])
        if os.path.lexists(marker_path):
            marker_refs.append(file_ref(marker_path))
    incident = {
        "artifact_kind": "domain-role-scope-execution-incident-v1.2",
        "attempt": attempt_identity,
        "authority_boundary": AUTHORITY_BOUNDARY,
        "failure_class": failure_class,
        "generation": generation,
        "journal": journal_ref,
        "kind": "execution_incident",
        "launch_counts": {"focused": launch_counts[0], "strict": launch_counts[1]},
        "launch_markers": marker_refs,
        "lifecycle_target": "blocked",
        "lifecycle": lifecycle,
        "message": message,
        "no_rerun": True,
        "packet": PACKET_ID,
        "preflight": file_ref(root / PREFLIGHT_PATH, PREFLIGHT_PATH),
        "raw_captures": captures,
        "raw_files": [
            _raw_file_ref(ordinal, stream_name, path)
            for ordinal, stream_name, path in raw_paths
        ],
        "rerun_permitted": False,
        "running_transition_event_id": transition_id,
        "schema_version": "1.1",
        "timestamp": utc_now(),
        "token": "DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT",
    }
    validate_incident(incident)
    write_new_canonical(root / INCIDENT_PATH, incident)


def _write_prejournal_incident(
    root: Path,
    preflight: dict[str, Any],
    generation: dict[str, str],
    lifecycle: dict[str, Any],
    attempt_identity: dict[str, Any],
    transition_id: str,
) -> None:
    _validate_current_recovery_crosslinks(
        root,
        preflight,
        generation,
        lifecycle,
        transition_id,
        attempt_identity,
        None,
    )
    incident = {
        "artifact_kind": "domain-role-scope-execution-incident-v1.2",
        "attempt": attempt_identity,
        "authority_boundary": AUTHORITY_BOUNDARY,
        "failure_class": "post_running_prejournal",
        "generation": generation,
        "journal": None,
        "kind": "execution_incident",
        "launch_counts": {"focused": 0, "strict": 0},
        "launch_markers": [],
        "lifecycle": lifecycle,
        "lifecycle_target": "blocked",
        "message": "recovery closeout from an empty durable attempt root created before journal publication; zero target launches",
        "no_rerun": True,
        "packet": PACKET_ID,
        "preflight": file_ref(root / PREFLIGHT_PATH, PREFLIGHT_PATH),
        "raw_captures": [],
        "raw_files": [],
        "rerun_permitted": False,
        "running_transition_event_id": transition_id,
        "schema_version": "1.1",
        "timestamp": utc_now(),
        "token": "DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT",
    }
    validate_incident(incident)
    write_new_canonical(root / INCIDENT_PATH, incident)


def perform_execute(lifecycle_root: Path) -> int:
    root = Path(os.path.abspath(str(lifecycle_root)))
    preflight, generation, lifecycle, _preflight_row, transition_id = verify_execution_authority(root)
    clone_root = Path(preflight["clone"]["root"]["logical_path"])
    clone_now = _clone_ref(clone_root, lifecycle)
    if clone_now != preflight["clone"]:
        raise ContractError("execute: clone identity drift since preflight")
    if preflight["environment"] != TARGET_ENVIRONMENT:
        raise ContractError("execute: sanitized target environment drift since preflight")
    process_raw = _revalidate_launch_frontier(
        root, preflight, generation, lifecycle, transition_id
    )
    attempt_spec = preflight["attempt"]
    worktrees = _worktree_paths(root)
    _validate_attempt_destination(attempt_spec, clone_root, worktrees)
    attempt_root = Path(attempt_spec["logical_path"])
    _mkdir_new_directory(attempt_root, 0o700)
    attempt_identity = path_identity(attempt_root, "attempt_root")
    if (
        attempt_identity["logical_path"] != attempt_spec["logical_path"]
        or attempt_identity["real_path"] != attempt_spec["real_path"]
        or path_identity(attempt_root.parent, "attempt_parent") != attempt_spec["parent"]
    ):
        raise ContractError("execute: created attempt root identity drift")
    raw_paths = _raw_paths(attempt_root)
    handles: dict[tuple[int, str], Any] = {}
    try:
        preflight_ref = file_ref(root / PREFLIGHT_PATH, PREFLIGHT_PATH)
        journal = {
            "attempt": attempt_identity,
            "clone": clone_now,
            "commands": [
                {
                    "argv": list(COMMANDS[index]),
                    "launch_marker_path": str(attempt_root / f"command-{index + 1}.launch.json"),
                    "ordinal": index + 1,
                    "stderr_path": str(raw_paths[index * 2 + 1][2]),
                    "stdout_path": str(raw_paths[index * 2][2]),
                    "timeout_seconds": COMMAND_TIMEOUTS_SECONDS[index],
                }
                for index in range(2)
            ],
            "generation": generation,
            "kind": "launch_journal",
            "lifecycle": lifecycle,
            "packet": PACKET_ID,
            "preflight": preflight_ref,
            "rerun_permitted": False,
            "running_transition_event_id": transition_id,
            "schema_version": "1.1",
            "timestamp": utc_now(),
            "token": "DOMAIN-ROLE-SCOPE-V1-2-LAUNCH-ARMED",
        }
        validate_journal(journal)
        journal_path = attempt_root / "launch-journal.json"
        write_new_canonical(journal_path, journal)
        journal_ref = file_ref(journal_path)
        created_raw_paths: list[tuple[int, str, Path]] = []
        try:
            for ordinal, stream_name, path in raw_paths:
                handles[(ordinal, stream_name)] = _create_new_rw_file(path, 0o600)
                created_raw_paths.append((ordinal, stream_name, path))
        except (OSError, ContractError) as exc:
            for handle in handles.values():
                handle.flush()
                os.fsync(handle.fileno())
                handle.close()
            handles.clear()
            _write_execution_incident(
                root,
                preflight,
                generation,
                lifecycle,
                attempt_identity,
                journal_ref,
                transition_id,
                [0, 0],
                created_raw_paths,
                "post_running_prelaunch",
                f"raw capture setup failed before any target launch ({type(exc).__name__}); attempt={attempt_root}; journal={journal_path}",
            )
            print("DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT")
            return 1
        launch_counts = [0, 0]
        command_records: list[dict[str, Any]] = []
        incomplete: tuple[str, str] | None = None
        for index, argv in enumerate(COMMANDS):
            ordinal = index + 1
            if launch_counts[index] != 0:
                raise ContractError(f"execute: duplicate launch attempt for command {ordinal}")
            try:
                process_raw = _revalidate_launch_frontier(
                    root, preflight, generation, lifecycle, transition_id
                )
            except (ContractError, OSError) as exc:
                incomplete = (
                    "post_running_incomplete",
                    f"command {ordinal} frontier revalidation failed ({type(exc).__name__}); attempt={attempt_root}; journal={journal_path}",
                )
                break
            marker = {
                "argv": list(argv),
                "command_ordinal": ordinal,
                "journal_sha256": journal_ref["sha256"],
                "kind": "command_launch_marker",
                "packet": PACKET_ID,
                "running_transition_event_id": transition_id,
                "schema_version": "1.1",
                "timestamp": utc_now(),
                "token": f"DOMAIN-ROLE-SCOPE-V1-2-COMMAND-{ordinal}-LAUNCH-CLAIMED",
            }
            validate_launch_marker(marker, ordinal, journal_ref["sha256"])
            write_new_canonical(Path(journal["commands"][index]["launch_marker_path"]), marker)
            launch_counts[index] = 1
            started_at = utc_now()
            try:
                completed = subprocess.run(
                    list(argv),
                    cwd=clone_now["root"]["logical_path"],
                    check=False,
                    stdin=subprocess.DEVNULL,
                    stdout=handles[(ordinal, "stdout")],
                    stderr=handles[(ordinal, "stderr")],
                    env=dict(TARGET_ENVIRONMENT),
                    timeout=COMMAND_TIMEOUTS_SECONDS[index],
                )
            except subprocess.TimeoutExpired:
                incomplete = (
                    "post_running_incomplete",
                    f"command {ordinal} exceeded frozen timeout {COMMAND_TIMEOUTS_SECONDS[index]} seconds; attempt={attempt_root}; journal={journal_path}",
                )
                break
            except KeyboardInterrupt:
                incomplete = (
                    "post_running_interrupted",
                    f"operator interruption during command {ordinal}; attempt={attempt_root}; journal={journal_path}",
                )
                break
            except OSError as exc:
                incomplete = (
                    "post_running_incomplete",
                    f"command {ordinal} launch/capture error {type(exc).__name__}; attempt={attempt_root}; journal={journal_path}",
                )
                break
            ended_at = utc_now()
            for stream_name in ("stdout", "stderr"):
                handle = handles[(ordinal, stream_name)]
                handle.flush()
                os.fsync(handle.fileno())
            stdout_raw, _stdout_stat = safe_read_regular(
                raw_paths[(ordinal - 1) * 2][2], f"execute.command[{ordinal}].stdout"
            )
            stderr_raw, _stderr_stat = safe_read_regular(
                raw_paths[(ordinal - 1) * 2 + 1][2], f"execute.command[{ordinal}].stderr"
            )
            command_records.append(
                {
                    "argv": list(argv),
                    "cwd": clone_now["root"]["real_path"],
                    "ended_at": ended_at,
                    "exit_code": completed.returncode,
                    "name": COMMAND_NAMES[ordinal - 1],
                    "ordinal": ordinal,
                    "started_at": started_at,
                    "stderr": stream_record(stderr_raw),
                    "stdout": stream_record(stdout_raw),
                    "timed_out": False,
                    "timeout_seconds": COMMAND_TIMEOUTS_SECONDS[index],
                }
            )
            try:
                process_raw = _revalidate_launch_frontier(
                    root, preflight, generation, lifecycle, transition_id
                )
            except (ContractError, OSError) as exc:
                incomplete = (
                    "post_running_incomplete",
                    f"command {ordinal} post-launch revalidation failed ({type(exc).__name__}); attempt={attempt_root}; journal={journal_path}",
                )
                break
        for handle in handles.values():
            handle.flush()
            os.fsync(handle.fileno())
            handle.close()
        handles.clear()
        if incomplete is not None:
            _write_execution_incident(
                root,
                preflight,
                generation,
                lifecycle,
                attempt_identity,
                journal_ref,
                transition_id,
                launch_counts,
                raw_paths,
                incomplete[0],
                incomplete[1],
            )
            print("DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT")
            return 1
        if launch_counts != [1, 1] or len(command_records) != 2:
            _write_execution_incident(
                root,
                preflight,
                generation,
                lifecycle,
                attempt_identity,
                journal_ref,
                transition_id,
                launch_counts,
                raw_paths,
                "post_running_incomplete",
                f"incomplete launch ledger; attempt={attempt_root}; journal={journal_path}",
            )
            return 1
        lifecycle_after = _lifecycle_ref(root, "running")
        generation_after = verify_current_generation(root)
        if lifecycle_after != lifecycle or generation_after != generation:
            _write_execution_incident(
                root,
                preflight,
                generation,
                lifecycle,
                attempt_identity,
                journal_ref,
                transition_id,
                launch_counts,
                raw_paths,
                "post_running_incomplete",
                f"lifecycle/generation drift after commands; attempt={attempt_root}; journal={journal_path}",
            )
            return 1
        post_porcelain = _git(clone_root, "status", "--porcelain=v1", "-z")
        marker_refs = [
            file_ref(Path(command["launch_marker_path"])) for command in journal["commands"]
        ]
        log = {
            "artifact_kind": "domain-role-scope-execution-log-v1.2",
            "attempt": attempt_identity,
            "clone": clone_now,
            "commands": command_records,
            "environment": preflight["environment"],
            "execution_identity": preflight["execution_identity"],
            "generation": generation,
            "journal": journal_ref,
            "kind": "execution_log",
            "launch_markers": marker_refs,
            "lifecycle": lifecycle,
            "packet": PACKET_ID,
            "post_run_porcelain": stream_record(post_porcelain),
            "preflight": preflight_ref,
            "process_census": stream_record(process_raw),
            "rerun_permitted": False,
            "running_transition_event_id": transition_id,
            "schema_version": "1.1",
            "status": "COMPLETE",
            "timestamps": {
                "finished_at": command_records[-1]["ended_at"],
                "started_at": command_records[0]["started_at"],
            },
            "token": "DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-CAPTURE-COMPLETE",
        }
        validate_log(log)
        log_raw = canonical_json(log)
        command_one_stderr = base64.b64decode(
            command_records[0]["stderr"]["base64"], validate=True
        )
        command_two_stdout = base64.b64decode(
            command_records[1]["stdout"]["base64"], validate=True
        )
        observations = derive_observations(command_one_stderr, command_two_stdout)
        exit_codes = [record["exit_code"] for record in command_records]
        decision = derive_decision(exit_codes, observations)
        require_absent_output(root / LOG_PATH)
        require_absent_output(root / VERDICT_PATH)
        require_absent_output(root / INCIDENT_PATH)
        write_new_canonical(root / LOG_PATH, log)
        log_ref = file_ref(root / LOG_PATH, LOG_PATH)
        verdict = {
            "artifact_kind": "domain-role-scope-execution-verdict-v1.2",
            "authority_boundary": AUTHORITY_BOUNDARY,
            "command_exit_codes": exit_codes,
            "command_log": log_ref,
            "decision": decision,
            "generation": generation,
            "journal": journal_ref,
            "kind": "execution_verdict",
            "launch_markers": marker_refs,
            "lifecycle_target": "adjudicating",
            "observations": observations,
            "packet": PACKET_ID,
            "preflight": preflight_ref,
            "raw_streams": [
                _raw_file_ref(ordinal, stream_name, path)
                for ordinal, stream_name, path in raw_paths
            ],
            "rerun_permitted": False,
            "running_transition_event_id": transition_id,
            "schema_version": "1.1",
            "timestamp": utc_now(),
            "token": f"DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-{decision}",
        }
        validate_verdict(verdict)
        try:
            write_new_canonical(root / VERDICT_PATH, verdict)
        except (OSError, ContractError) as exc:
            raise ContractError(
                "execute: verdict publication failed after log publication; retain orphan/partial cohort, "
                f"create no incident, and take blocked invalidity path ({type(exc).__name__}); "
                f"attempt={attempt_root}; journal={journal_path}"
            ) from exc
        print(verdict["token"])
        return 0
    finally:
        for handle in handles.values():
            try:
                handle.flush()
                os.fsync(handle.fileno())
                handle.close()
            except OSError:
                pass


def _same_clone_identity(left: dict[str, Any], right: dict[str, Any]) -> bool:
    keys = {"common_dir", "detached", "head", "root", "source_root", "tree"}
    return all(left.get(key) == right.get(key) for key in keys)


def _same_lifecycle_identity(left: dict[str, Any], right: dict[str, Any]) -> bool:
    keys = {"branch", "common_dir", "head", "root", "stage", "tree"}
    return all(left.get(key) == right.get(key) for key in keys)


def _validate_current_recovery_crosslinks(
    root: Path,
    preflight: dict[str, Any],
    generation: dict[str, str],
    lifecycle: dict[str, Any],
    transition_id: str,
    attempt_identity: dict[str, Any],
    journal_ref: dict[str, Any] | None,
) -> dict[str, Any] | None:
    current_preflight, current_generation, current_lifecycle, _row, current_transition = (
        verify_execution_authority(root, {LOG_PATH, VERDICT_PATH, INCIDENT_PATH})
    )
    if (
        current_preflight != preflight
        or current_generation != generation
        or current_lifecycle != lifecycle
        or current_transition != transition_id
    ):
        raise ContractError("recovery: current preflight/generation/lifecycle/transition drift")
    expected_attempt = Path(preflight["attempt"]["logical_path"])
    if (
        attempt_identity != path_identity(expected_attempt, "recovery.current_attempt")
        or attempt_identity["logical_path"] != preflight["attempt"]["logical_path"]
        or attempt_identity["real_path"] != preflight["attempt"]["real_path"]
        or path_identity(expected_attempt.parent, "recovery.current_attempt_parent")
        != preflight["attempt"]["parent"]
    ):
        raise ContractError("recovery: current attempt/preflight cross-link drift")
    clone_now = _clone_ref(
        Path(preflight["clone"]["root"]["logical_path"]), lifecycle, require_clean=False
    )
    if not _same_clone_identity(clone_now, preflight["clone"]):
        raise ContractError("recovery: current clone/preflight cross-link drift")
    if _verify_interpreter_and_git() != preflight["execution_identity"]:
        raise ContractError("recovery: current preserved interpreter/host identity drift")
    if journal_ref is None:
        return None
    journal_path = expected_attempt / "launch-journal.json"
    if journal_ref["path"] != str(journal_path) or file_ref(journal_path) != journal_ref:
        raise ContractError("recovery: current journal file identity drift")
    journal = strict_load(journal_path)
    validate_journal(journal)
    current_preflight_ref = file_ref(root / PREFLIGHT_PATH, PREFLIGHT_PATH)
    if (
        journal["attempt"] != attempt_identity
        or journal["clone"] != preflight["clone"]
        or journal["generation"] != generation
        or journal["lifecycle"] != lifecycle
        or journal["preflight"] != current_preflight_ref
        or journal["running_transition_event_id"] != transition_id
    ):
        raise ContractError(
            "recovery: journal/current preflight+attempt+clone+generation+lifecycle+transition drift"
        )
    return journal


def _load_attempt_journal(
    root: Path,
    preflight: dict[str, Any],
    generation: dict[str, str],
    lifecycle: dict[str, Any],
    transition_id: str,
) -> tuple[dict[str, Any], Path, dict[str, Any], list[tuple[int, str, Path]], list[int]]:
    attempt_root = Path(preflight["attempt"]["logical_path"])
    attempt_identity = path_identity(attempt_root, "attempt_root")
    if (
        attempt_identity["logical_path"] != preflight["attempt"]["logical_path"]
        or attempt_identity["real_path"] != preflight["attempt"]["real_path"]
        or path_identity(attempt_root.parent, "attempt_parent") != preflight["attempt"]["parent"]
    ):
        raise ContractError("attempt: identity drift from preflight")
    journal_path = attempt_root / "launch-journal.json"
    journal_ref = file_ref(journal_path)
    journal = strict_load(journal_path)
    validate_journal(journal)
    if (
        journal["attempt"] != attempt_identity
        or journal["clone"] != preflight["clone"]
        or journal["generation"] != generation
        or journal["preflight"] != file_ref(root / PREFLIGHT_PATH, PREFLIGHT_PATH)
        or journal["running_transition_event_id"] != transition_id
        or not _same_lifecycle_identity(journal["lifecycle"], lifecycle)
    ):
        raise ContractError("attempt: journal cross-link drift")
    raw_paths = _raw_paths(attempt_root)
    for index, (ordinal, stream_name, path) in enumerate(raw_paths):
        regular_file_stat(path, f"attempt.raw[{index}]")
        command = journal["commands"][ordinal - 1]
        if command[f"{stream_name}_path"] != str(path):
            raise ContractError(f"attempt: raw path/journal mismatch {path}")
    markers: list[bool] = []
    for ordinal in (1, 2):
        marker_path = Path(journal["commands"][ordinal - 1]["launch_marker_path"])
        exists = os.path.lexists(marker_path)
        markers.append(exists)
        if exists:
            file_ref(marker_path)
            marker = strict_load(marker_path)
            validate_launch_marker(marker, ordinal, journal_ref["sha256"])
            if marker["running_transition_event_id"] != transition_id:
                raise ContractError(f"attempt: command-{ordinal} transition marker drift")
    launch_counts = derive_launch_counts((markers[0], markers[1]))
    return attempt_identity, journal_path, journal_ref, raw_paths, launch_counts


def _verify_complete_cohort(
    root: Path,
    preflight: dict[str, Any],
    generation: dict[str, str],
    transition_id: str,
) -> tuple[dict[str, Any], dict[str, Any]]:
    log = strict_load(root / LOG_PATH)
    verdict = strict_load(root / VERDICT_PATH)
    validate_log(log)
    validate_verdict(verdict)
    preflight_ref = file_ref(root / PREFLIGHT_PATH, PREFLIGHT_PATH)
    if (
        log["generation"] != generation
        or verdict["generation"] != generation
        or log["clone"] != preflight["clone"]
        or log["environment"] != preflight["environment"]
        or log["execution_identity"] != preflight["execution_identity"]
        or log["preflight"] != preflight_ref
        or verdict["preflight"] != preflight_ref
        or log["running_transition_event_id"] != transition_id
        or verdict["running_transition_event_id"] != transition_id
    ):
        raise ContractError("complete cohort: preflight/generation/transition cross-link drift")
    if verdict["command_log"] != file_ref(root / LOG_PATH, LOG_PATH):
        raise ContractError("complete cohort: verdict/log identity drift")
    journal_path = Path(log["journal"]["path"])
    if file_ref(journal_path) != log["journal"] or verdict["journal"] != log["journal"]:
        raise ContractError("complete cohort: journal identity drift")
    journal = strict_load(journal_path)
    validate_journal(journal)
    if (
        journal["generation"] != generation
        or journal["running_transition_event_id"] != transition_id
        or journal["attempt"] != log["attempt"]
        or journal["clone"] != log["clone"]
        or journal["lifecycle"] != log["lifecycle"]
        or journal["preflight"] != preflight_ref
    ):
        raise ContractError("complete cohort: journal cross-link drift")
    if verdict["launch_markers"] != log["launch_markers"]:
        raise ContractError("complete cohort: launch-marker cohort drift")
    for index, marker_ref in enumerate(log["launch_markers"], start=1):
        marker_path = Path(marker_ref["path"])
        if file_ref(marker_path) != marker_ref:
            raise ContractError(f"complete cohort: launch-marker identity drift {marker_path}")
        marker = strict_load(marker_path)
        validate_launch_marker(marker, index, log["journal"]["sha256"])
        if (
            marker_ref["path"] != journal["commands"][index - 1]["launch_marker_path"]
            or marker["running_transition_event_id"] != transition_id
        ):
            raise ContractError(f"complete cohort: launch-marker path/transition drift {index}")
    expected_raw_pairs = [(1, "stdout"), (1, "stderr"), (2, "stdout"), (2, "stderr")]
    for index, (ordinal, stream_name) in enumerate(expected_raw_pairs):
        raw_ref = verdict["raw_streams"][index]
        raw_path = Path(raw_ref["path"])
        if str(raw_path) != journal["commands"][ordinal - 1][f"{stream_name}_path"]:
            raise ContractError(f"complete cohort: raw/journal path drift {raw_path}")
        if _raw_file_ref(ordinal, stream_name, raw_path) != raw_ref:
            raise ContractError(f"complete cohort: raw reference drift {raw_path}")
        raw, _raw_stat = safe_read_regular(raw_path, f"complete.raw[{index}]")
        if stream_record(raw) != log["commands"][ordinal - 1][stream_name]:
            raise ContractError(f"complete cohort: raw/log stream mismatch {raw_path}")
    command_one_stderr = base64.b64decode(
        log["commands"][0]["stderr"]["base64"], validate=True
    )
    command_two_stdout = base64.b64decode(
        log["commands"][1]["stdout"]["base64"], validate=True
    )
    observations = derive_observations(command_one_stderr, command_two_stdout)
    exits = [command["exit_code"] for command in log["commands"]]
    decision = derive_decision(exits, observations)
    if (
        verdict["observations"] != observations
        or verdict["command_exit_codes"] != exits
        or verdict["decision"] != decision
        or verdict["token"] != f"DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-{decision}"
    ):
        raise ContractError("complete cohort: recomputed decision drift")
    return log, verdict


def _verify_incident_cohort(
    root: Path,
    preflight: dict[str, Any],
    generation: dict[str, str],
) -> dict[str, Any]:
    incident = strict_load(root / INCIDENT_PATH)
    validate_incident(incident)
    if incident["generation"] != generation:
        raise ContractError("incident cohort: generation drift")
    if incident["preflight"] != file_ref(root / PREFLIGHT_PATH, PREFLIGHT_PATH):
        raise ContractError("incident cohort: preflight identity drift")
    if incident["failure_class"] == "preflight_stop":
        if preflight["status"] != "STOP":
            raise ContractError("incident cohort: preflight-stop incident lacks STOP preflight")
        return incident
    if preflight["status"] != "PASS":
        raise ContractError("incident cohort: post-running incident lacks PASS preflight")
    if incident["failure_class"] == "post_running_prejournal":
        attempt_root = Path(preflight["attempt"]["logical_path"])
        if path_identity(attempt_root, "incident.prejournal.attempt") != incident["attempt"]:
            raise ContractError("incident cohort: pre-journal attempt identity drift")
        directory_fd = os.open(
            attempt_root,
            os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0),
        )
        try:
            retained = os.listdir(directory_fd)
        finally:
            os.close(directory_fd)
        if retained:
            raise ContractError("incident cohort: pre-journal attempt root is not empty")
        return incident
    journal_path = Path(incident["journal"]["path"])
    if file_ref(journal_path) != incident["journal"]:
        raise ContractError("incident cohort: journal identity drift")
    journal = strict_load(journal_path)
    validate_journal(journal)
    if (
        journal["attempt"] != incident["attempt"]
        or journal["clone"] != preflight["clone"]
        or journal["generation"] != generation
        or journal["lifecycle"] != incident["lifecycle"]
        or journal["preflight"] != incident["preflight"]
        or journal["running_transition_event_id"]
        != incident["running_transition_event_id"]
    ):
        raise ContractError("incident cohort: journal cross-link drift")
    for index, raw_ref in enumerate(incident["raw_files"]):
        raw_path = Path(raw_ref["path"])
        ordinal = index // 2 + 1
        stream_name = "stdout" if index % 2 == 0 else "stderr"
        if str(raw_path) != journal["commands"][ordinal - 1][f"{stream_name}_path"]:
            raise ContractError(f"incident cohort: raw/journal path drift {raw_path}")
        if _raw_file_ref(ordinal, stream_name, raw_path) != raw_ref:
            raise ContractError(f"incident cohort: raw reference drift {raw_path}")
        raw, _raw_stat = safe_read_regular(raw_path, f"incident.raw[{index}]")
        if stream_record(raw) != incident["raw_captures"][index]:
            raise ContractError(f"incident cohort: raw capture drift {raw_path}")
    planned_raw_paths = [path for _ordinal, _stream, path in _raw_paths(Path(incident["attempt"]["logical_path"]))]
    actual_raw_presence = [os.path.lexists(path) for path in planned_raw_paths]
    if incident["failure_class"] == "post_running_prelaunch":
        expected_presence = [index < len(incident["raw_files"]) for index in range(4)]
        if actual_raw_presence != expected_presence:
            raise ContractError("incident cohort: pre-launch raw prefix presence drift")
    elif actual_raw_presence != [True, True, True, True]:
        raise ContractError("incident cohort: post-running raw cohort is incomplete")
    marker_exists = tuple(
        os.path.lexists(Path(journal["commands"][ordinal - 1]["launch_marker_path"]))
        for ordinal in (1, 2)
    )
    counts = derive_launch_counts((bool(marker_exists[0]), bool(marker_exists[1])))
    if incident["launch_counts"] != {"focused": counts[0], "strict": counts[1]}:
        raise ContractError("incident cohort: launch-count drift")
    if len(incident["launch_markers"]) != sum(counts):
        raise ContractError("incident cohort: launch-marker count drift")
    for index, marker_ref in enumerate(incident["launch_markers"], start=1):
        marker_path = Path(marker_ref["path"])
        if file_ref(marker_path) != marker_ref:
            raise ContractError(f"incident cohort: launch-marker identity drift {marker_path}")
        marker = strict_load(marker_path)
        validate_launch_marker(marker, index, incident["journal"]["sha256"])
        if (
            marker_ref["path"] != journal["commands"][index - 1]["launch_marker_path"]
            or marker["running_transition_event_id"]
            != incident["running_transition_event_id"]
        ):
            raise ContractError(f"incident cohort: marker path/transition drift {index}")
    return incident


def _verify_registered_output(
    root: Path,
    packet: dict[str, Any],
    relative_path: str,
    expected_kind: str,
    expected_gate_role: str | None,
) -> dict[str, str] | None:
    row = _artifact_rows(packet).get(relative_path)
    if row is None:
        probe = _capture((GIT, "-C", str(root), "cat-file", "-e", f"HEAD:{relative_path}"))
        if probe.returncode == 0:
            raise ContractError(f"verify: committed output lacks packet row: {relative_path}")
        return None
    expected_keys = {"bytes", "commit", "kind", "path", "receipt_event_id", "sha256", "status"}
    if expected_gate_role is not None:
        expected_keys.add("gate_role")
    require_keys(row, expected_keys, f"registered_output[{relative_path}]")
    if (
        row["kind"] != expected_kind
        or row["path"] != relative_path
        or row["status"] != "verified"
        or (expected_gate_role is not None and row["gate_role"] != expected_gate_role)
    ):
        raise ContractError(f"verify: registered output metadata drift: {relative_path}")
    if expected_gate_role is None and "gate_role" in row:
        raise ContractError(f"verify: ordinary output row must omit gate_role: {relative_path}")
    raw, _output_stat = safe_read_regular(
        root / relative_path, f"registered_output[{relative_path}]"
    )
    if len(raw) != row["bytes"] or sha256(raw) != row["sha256"]:
        raise ContractError(f"verify: registered output byte drift: {relative_path}")
    if _git(root, "show", f"{row['commit']}:{relative_path}") != raw:
        raise ContractError(f"verify: registered output source drift: {relative_path}")
    receipt_id = _event_id(row["receipt_event_id"], f"registered_output[{relative_path}].receipt")
    receipt_path = f"program/events/{receipt_id}.json"
    receipt = validate_event(strict_load(root / receipt_path), receipt_id)
    validate_artifact_receipt(
        receipt,
        row,
        relative_path,
        expected_kind,
        expected_actor="foundation-ci",
        expected_role="executor",
    )
    intro = _introduction_commit(root, receipt_path)
    _require_current_blob_identity(
        root, receipt_path, intro, f"registered_output[{relative_path}].receipt_event"
    )
    source_intro = _introduction_commit(root, relative_path)
    if source_intro != row["commit"]:
        raise ContractError(f"verify: output introduction/source commit drift: {relative_path}")
    if _commit_parents(root, intro) != (row["commit"],):
        raise ContractError(f"verify: registered output receipt parent drift: {relative_path}")
    _require_ancestor(root, intro, _git_text(root, "rev-parse", "HEAD"))
    return {
        "event_path": receipt_path,
        "receipt_event_id": receipt_id,
        "receipt_intro": intro,
        "session": receipt["payload"]["session"],
        "source_commit": row["commit"],
    }


def _packet_history_entry(packet: dict[str, Any], event_id: str) -> tuple[int, dict[str, Any]]:
    matches = [
        (index, item)
        for index, item in enumerate(packet.get("history", []))
        if isinstance(item, dict) and item.get("event_id") == event_id
    ]
    if len(matches) != 1:
        raise ContractError(f"lifecycle: expected one packet-history entry for {event_id}")
    return matches[0]


def _verify_output_transaction(
    root: Path,
    registrations: list[dict[str, str]],
    expected_source_paths: set[str],
    expected_source_parent: str,
) -> tuple[str, str]:
    if not registrations:
        raise ContractError("registration: empty output transaction")
    source_commits = {item["source_commit"] for item in registrations}
    receipt_intros = {item["receipt_intro"] for item in registrations}
    sessions = {item["session"] for item in registrations}
    if len(source_commits) != 1 or len(receipt_intros) != 1 or len(sessions) != 1:
        raise ContractError("registration: output cohort lacks one source/receipt/session transaction")
    source_commit = next(iter(source_commits))
    receipt_intro = next(iter(receipt_intros))
    if _commit_parents(root, source_commit) != (expected_source_parent,):
        raise ContractError("registration: output source is not sole-parent child of phase authority")
    if _changed_paths(root, source_commit) != expected_source_paths:
        raise ContractError("registration: output source changed-path cohort drift")
    expected_receipt_paths = {PACKET_PATH} | {
        item["event_path"] for item in registrations
    }
    if _commit_parents(root, receipt_intro) != (source_commit,):
        raise ContractError("registration: receipt commit is not sole-parent child of output source")
    if _changed_paths(root, receipt_intro) != expected_receipt_paths:
        raise ContractError("registration: receipt commit changed-path cohort drift")
    return source_commit, receipt_intro


def _verify_plain_transition(
    root: Path,
    packet: dict[str, Any],
    event_id: str,
    *,
    actor: str,
    role: str,
    from_stage: str,
    to_stage: str,
    reason: str,
    parent_commit: str,
) -> tuple[str, int]:
    event_path = f"program/events/{event_id}.json"
    event = validate_event(strict_load(root / event_path), event_id)
    if event["kind"] != "transition" or event["actor"] != actor:
        raise ContractError(f"lifecycle[{event_id}]: transition actor/kind drift")
    payload = require_keys(
        event["payload"],
        {"evidence_event_id", "from", "reason", "role", "session", "to"},
        f"lifecycle[{event_id}].payload",
    )
    if (
        payload["evidence_event_id"] is not None
        or payload["from"] != from_stage
        or payload["to"] != to_stage
        or payload["role"] != role
        or payload["reason"] != reason
        or not isinstance(payload["session"], str)
        or not payload["session"]
        or event["commit"] != parent_commit
    ):
        raise ContractError(f"lifecycle[{event_id}]: transition semantics drift")
    intro = _introduction_commit(root, event_path)
    _require_current_blob_identity(
        root, event_path, intro, f"lifecycle[{event_id}].transition_event"
    )
    if _commit_parents(root, intro) != (parent_commit,):
        raise ContractError(f"lifecycle[{event_id}]: transition parent drift")
    if _changed_paths(root, intro) != {PACKET_PATH, event_path}:
        raise ContractError(f"lifecycle[{event_id}]: transition changed-path drift")
    history_index, history = _packet_history_entry(packet, event_id)
    if history != {
        "actor": actor,
        "at": event["at"],
        "event_id": event_id,
        "reason": reason,
        "stage": to_stage,
    }:
        raise ContractError(f"lifecycle[{event_id}]: packet history/event drift")
    return intro, history_index


def _verify_running_authority_history(
    root: Path,
    packet: dict[str, Any],
    preflight: dict[str, Any],
    preflight_registration: dict[str, str],
    transition_id: str,
) -> tuple[str, int]:
    expected_reason = preflight["transition_reason_template"].replace(
        "{RECEIPT_EVENT_ID}", preflight_registration["receipt_event_id"]
    )
    return _verify_plain_transition(
        root,
        packet,
        transition_id,
        actor="foundation-ci",
        role="executor",
        from_stage="ready_to_fire",
        to_stage="running",
        reason=expected_reason,
        parent_commit=preflight_registration["receipt_intro"],
    )


def _next_history_transition(
    packet: dict[str, Any], after_index: int, expected_stage: str
) -> str:
    history = packet.get("history", [])
    if after_index + 1 >= len(history):
        raise ContractError(f"lifecycle: missing {expected_stage} transition after index {after_index}")
    item = history[after_index + 1]
    if not isinstance(item, dict) or item.get("stage") != expected_stage:
        raise ContractError(f"lifecycle: expected immediate {expected_stage} transition")
    return _event_id(item.get("event_id"), f"lifecycle.{expected_stage}.event_id")


def _verify_terminal_adjudication(
    root: Path,
    packet: dict[str, Any],
    verdict: dict[str, Any],
    verdict_registration: dict[str, str],
    adjudicating_intro: str,
    adjudicating_history_index: int,
) -> None:
    decision = verdict["decision"]
    terminal_stage = "complete" if decision == "PASS" else "refuted"
    if packet.get("stage") != terminal_stage:
        raise ContractError(
            f"lifecycle: decision {decision} requires terminal stage {terminal_stage}"
        )
    terminal_id = _next_history_transition(packet, adjudicating_history_index, terminal_stage)
    terminal_path = f"program/events/{terminal_id}.json"
    terminal = validate_event(strict_load(root / terminal_path), terminal_id)
    if terminal["kind"] != "transition" or terminal["actor"] != "fresh-role-scope-adjudicator":
        raise ContractError("lifecycle: terminal adjudicator actor/kind drift")
    payload = require_keys(
        terminal["payload"],
        {
            "artifact_receipt_ids",
            "artifact_status_updates",
            "evidence_event_id",
            "from",
            "reason",
            "role",
            "session",
            "to",
        },
        "lifecycle.terminal.payload",
    )
    review_id = _event_id(payload["evidence_event_id"], "lifecycle.terminal.review_id")
    expected_reason = (
        f"DOMAIN_ROLE_SCOPE_V1_2_ADJUDICATED_{decision} "
        f"verdict_receipt={verdict_registration['receipt_event_id']} "
        f"adjudication_referee={review_id}"
    )
    expected_update = [
        {
            "from_status": "verified",
            "gate_role": "verdict",
            "path": VERDICT_PATH,
            "receipt_event_id": verdict_registration["receipt_event_id"],
            "to_status": "verified",
        }
    ]
    if (
        payload["artifact_receipt_ids"] != [verdict_registration["receipt_event_id"]]
        or payload["artifact_status_updates"] != expected_update
        or payload["from"] != "adjudicating"
        or payload["to"] != terminal_stage
        or payload["role"] != "adjudicator"
        or payload["reason"] != expected_reason
        or terminal["commit"] == ""
    ):
        raise ContractError("lifecycle: terminal transition semantics drift")
    review_path = f"program/events/{review_id}.json"
    review = validate_event(strict_load(root / review_path), review_id)
    review_payload = require_keys(
        review["payload"],
        {
            "artifact_receipt_ids",
            "independence",
            "punch_closure_receipt_ids",
            "report",
            "review_kind",
            "reviewed_commit",
            "role",
            "session",
            "sha256",
            "summary",
            "verdict",
        },
        "lifecycle.terminal.review.payload",
    )
    if (
        review["kind"] != "referee"
        or review["actor"] != "fresh-role-scope-adjudicator"
        or review_payload["artifact_receipt_ids"] != [verdict_registration["receipt_event_id"]]
        or review_payload["punch_closure_receipt_ids"] != []
        or review_payload["report"] != ADJUDICATION_PATH
        or review_payload["review_kind"] != "artifact"
        or review_payload["role"] != "adjudicator"
        or review_payload["verdict"] != "PASS"
        or review_payload["reviewed_commit"] != terminal["commit"]
        or review_payload["session"] != payload["session"]
    ):
        raise ContractError("lifecycle: terminal adjudication review drift")
    report_commit = review_payload["reviewed_commit"]
    report_raw = _require_current_blob_identity(
        root, ADJUDICATION_PATH, report_commit, "lifecycle.adjudication_report"
    )
    if sha256(report_raw) != review_payload["sha256"]:
        raise ContractError("lifecycle: adjudication report digest drift")
    if _commit_parents(root, report_commit) != (adjudicating_intro,):
        raise ContractError("lifecycle: adjudication report parent drift")
    if _changed_paths(root, report_commit) != {ADJUDICATION_PATH}:
        raise ContractError("lifecycle: adjudication report changed-path drift")
    review_intro = _introduction_commit(root, review_path)
    terminal_intro = _introduction_commit(root, terminal_path)
    _require_current_blob_identity(
        root, review_path, review_intro, "lifecycle.adjudication_review_event"
    )
    _require_current_blob_identity(
        root, terminal_path, terminal_intro, "lifecycle.terminal_transition_event"
    )
    if terminal_intro != review_intro:
        raise ContractError("lifecycle: adjudication review/transition not atomic")
    if _commit_parents(root, review_intro) != (report_commit,):
        raise ContractError("lifecycle: terminal review commit parent drift")
    if _changed_paths(root, review_intro) != {PACKET_PATH, review_path, terminal_path}:
        raise ContractError("lifecycle: terminal review commit changed-path drift")
    _history_index, history = _packet_history_entry(packet, terminal_id)
    if history != {
        "actor": terminal["actor"],
        "at": terminal["at"],
        "event_id": terminal_id,
        "reason": expected_reason,
        "stage": terminal_stage,
    }:
        raise ContractError("lifecycle: terminal packet history drift")


def perform_recover_closeout(lifecycle_root: Path) -> int:
    root = Path(os.path.abspath(str(lifecycle_root)))
    allowed = {LOG_PATH, VERDICT_PATH, INCIDENT_PATH}
    preflight, generation, lifecycle, _row, transition_id = verify_execution_authority(
        root, allowed
    )
    if os.path.lexists(root / INCIDENT_PATH):
        raise ContractError("recover-closeout: incident already exists; overwrite refused")
    if os.path.lexists(root / LOG_PATH):
        if os.path.lexists(root / VERDICT_PATH):
            try:
                _verify_complete_cohort(root, preflight, generation, transition_id)
            except ContractError as exc:
                raise ContractError(
                    f"recover-closeout: complete-looking cohort is invalid; repair refused: {exc}"
                ) from exc
            raise ContractError("recover-closeout: valid complete cohort exists")
        raise ContractError("recover-closeout: orphan log exists; incident repair refused")
    if os.path.lexists(root / VERDICT_PATH):
        raise ContractError("recover-closeout: orphan verdict exists; artifact repair refused")
    clone_now = _clone_ref(
        Path(preflight["clone"]["root"]["logical_path"]), lifecycle, require_clean=False
    )
    if not _same_clone_identity(clone_now, preflight["clone"]):
        raise ContractError("recover-closeout: clone identity drift")
    attempt_root = Path(preflight["attempt"]["logical_path"])
    attempt = path_identity(attempt_root, "recover.attempt_root")
    if (
        attempt["logical_path"] != preflight["attempt"]["logical_path"]
        or attempt["real_path"] != preflight["attempt"]["real_path"]
        or path_identity(attempt_root.parent, "recover.attempt_parent")
        != preflight["attempt"]["parent"]
    ):
        raise ContractError("recover-closeout: attempt identity drift")
    journal_candidate = attempt_root / "launch-journal.json"
    if not os.path.lexists(journal_candidate):
        directory_fd = os.open(
            attempt_root,
            os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0),
        )
        try:
            if os.listdir(directory_fd):
                raise ContractError(
                    "recover-closeout: pre-journal attempt root is not empty; invalid scar preserved"
                )
        finally:
            os.close(directory_fd)
        _write_prejournal_incident(
            root, preflight, generation, lifecycle, attempt, transition_id
        )
        print("DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT")
        return 0
    journal_ref_preview = file_ref(journal_candidate)
    journal_preview = strict_load(journal_candidate)
    validate_journal(journal_preview)
    planned_raw = _raw_paths(attempt_root)
    raw_exists = [os.path.lexists(path) for _ordinal, _stream, path in planned_raw]
    if not all(raw_exists):
        first_absent = raw_exists.index(False)
        if any(raw_exists[first_absent:]):
            raise ContractError("recover-closeout: raw setup scar is not an exact ordered prefix")
        if any(
            os.path.lexists(Path(command["launch_marker_path"]))
            for command in journal_preview["commands"]
        ):
            raise ContractError("recover-closeout: launch marker exists before complete raw setup")
        created_prefix = planned_raw[:first_absent]
        _write_execution_incident(
            root,
            preflight,
            generation,
            lifecycle,
            attempt,
            journal_ref_preview,
            transition_id,
            [0, 0],
            created_prefix,
            "post_running_prelaunch",
            "recovery closeout from journaled ordered raw-setup prefix before any target launch",
        )
        print("DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT")
        return 0
    attempt, journal_path, journal_ref, raw_paths, launch_counts = _load_attempt_journal(
        root, preflight, generation, lifecycle, transition_id
    )
    _write_execution_incident(
        root,
        preflight,
        generation,
        lifecycle,
        attempt,
        journal_ref,
        transition_id,
        launch_counts,
        raw_paths,
        "post_running_incomplete",
        f"recovery closeout from durable no-rerun journal; attempt={attempt['logical_path']}; journal={journal_path}",
    )
    print("DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT")
    return 0


def perform_verify(lifecycle_root: Path) -> int:
    root = Path(os.path.abspath(str(lifecycle_root)))
    output_paths = (PREFLIGHT_PATH, INCIDENT_PATH, LOG_PATH, VERDICT_PATH)
    before_status = _git(root, "status", "--porcelain=v1", "-z")
    before_outputs = {
        path: _snapshot_optional_regular(root / path, f"verify.before[{path}]")
        for path in output_paths
    }
    generation = verify_current_generation(root)
    packet = strict_load(root / PACKET_PATH)
    stage = _string(packet.get("stage"), "verify.packet.stage")
    _lifecycle_ref(root, stage)
    if not os.path.lexists(root / PREFLIGHT_PATH):
        raise ContractError("verify: canonical preflight file is required")
    safe_read_regular(root / PREFLIGHT_PATH, "verify.preflight")
    preflight = strict_load(root / PREFLIGHT_PATH)
    validate_preflight(preflight)
    if preflight["generation"] != generation:
        raise ContractError("verify: preflight generation drift")
    incident_exists = os.path.lexists(root / INCIDENT_PATH)
    log_exists = os.path.lexists(root / LOG_PATH)
    verdict_exists = os.path.lexists(root / VERDICT_PATH)
    for present, path in (
        (incident_exists, INCIDENT_PATH),
        (log_exists, LOG_PATH),
        (verdict_exists, VERDICT_PATH),
    ):
        if present:
            safe_read_regular(root / path, f"verify.output[{path}]")
    cohort = classify_output_cohort(
        preflight["status"], incident_exists, log_exists, verdict_exists
    )
    registrations = {
        PREFLIGHT_PATH: _verify_registered_output(
            root,
            packet,
            PREFLIGHT_PATH,
            "domain-role-scope-execution-preflight-v1.2",
            None,
        ),
        INCIDENT_PATH: _verify_registered_output(
            root,
            packet,
            INCIDENT_PATH,
            "domain-role-scope-execution-incident-v1.2",
            None,
        ),
        LOG_PATH: _verify_registered_output(
            root, packet, LOG_PATH, "domain-role-scope-execution-log-v1.2", None
        ),
        VERDICT_PATH: _verify_registered_output(
            root,
            packet,
            VERDICT_PATH,
            "domain-role-scope-execution-verdict-v1.2",
            "verdict",
        ),
    }
    preflight_registration = registrations[PREFLIGHT_PATH]
    if preflight_registration is None:
        raise ContractError("verify: preflight must be registered")
    built_history_index, _built_history = _packet_history_entry(
        packet, generation["built_transition_event_id"]
    )
    if cohort == "incident":
        incident = _verify_incident_cohort(root, preflight, generation)
        incident_registration = registrations[INCIDENT_PATH]
        if incident_registration is None:
            raise ContractError("verify: incident must be registered")
        if registrations[LOG_PATH] is not None or registrations[VERDICT_PATH] is not None:
            raise ContractError("verify: incident cohort has stale log/verdict rows")
        if incident["failure_class"] == "preflight_stop":
            if preflight["status"] != "STOP" or stage != "blocked":
                raise ContractError("verify: preflight STOP must terminate blocked")
            _source, receipt_intro = _verify_output_transaction(
                root,
                [preflight_registration, incident_registration],
                {PREFLIGHT_PATH, INCIDENT_PATH},
                preflight["lifecycle"]["head"],
            )
            blocked_id = _next_history_transition(packet, built_history_index, "blocked")
            reason = (
                "DOMAIN_ROLE_SCOPE_V1_2_PREFLIGHT_STOP "
                f"preflight_receipt={preflight_registration['receipt_event_id']} "
                f"incident_receipt={incident_registration['receipt_event_id']}; "
                "zero target launches; no rerun"
            )
            _blocked_intro, blocked_index = _verify_plain_transition(
                root,
                packet,
                blocked_id,
                actor="foundation-ci",
                role="executor",
                from_stage="ready_to_fire",
                to_stage="blocked",
                reason=reason,
                parent_commit=receipt_intro,
            )
            if blocked_index != len(packet["history"]) - 1:
                raise ContractError("verify: STOP blocked transition is not terminal history")
        else:
            if preflight["status"] != "PASS" or stage != "blocked":
                raise ContractError("verify: post-running incident must terminate blocked")
            _preflight_source, _preflight_receipt_intro = _verify_output_transaction(
                root,
                [preflight_registration],
                {PREFLIGHT_PATH},
                preflight["lifecycle"]["head"],
            )
            transition_id = _event_id(
                incident["running_transition_event_id"], "verify.running_transition"
            )
            running_intro, running_index = _verify_running_authority_history(
                root, packet, preflight, preflight_registration, transition_id
            )
            _incident_source, incident_receipt_intro = _verify_output_transaction(
                root,
                [incident_registration],
                {INCIDENT_PATH},
                running_intro,
            )
            blocked_id = _next_history_transition(packet, running_index, "blocked")
            reason = (
                "DOMAIN_ROLE_SCOPE_V1_2_EXECUTION_INCIDENT "
                f"incident_receipt={incident_registration['receipt_event_id']} "
                f"running_transition={transition_id}; no rerun"
            )
            _blocked_intro, blocked_index = _verify_plain_transition(
                root,
                packet,
                blocked_id,
                actor="foundation-ci",
                role="executor",
                from_stage="running",
                to_stage="blocked",
                reason=reason,
                parent_commit=incident_receipt_intro,
            )
            if blocked_index != len(packet["history"]) - 1:
                raise ContractError("verify: incident blocked transition is not terminal history")
    elif cohort == "complete":
        log_preview = strict_load(root / LOG_PATH)
        transition_id = _event_id(
            log_preview.get("running_transition_event_id"), "verify.running_transition"
        )
        log, verdict = _verify_complete_cohort(root, preflight, generation, transition_id)
        log_registration = registrations[LOG_PATH]
        verdict_registration = registrations[VERDICT_PATH]
        if log_registration is None or verdict_registration is None:
            raise ContractError("verify: complete outputs must both be registered")
        if registrations[INCIDENT_PATH] is not None:
            raise ContractError("verify: complete cohort has stale incident row")
        _preflight_source, _preflight_receipt_intro = _verify_output_transaction(
            root,
            [preflight_registration],
            {PREFLIGHT_PATH},
            preflight["lifecycle"]["head"],
        )
        running_intro, running_index = _verify_running_authority_history(
            root, packet, preflight, preflight_registration, transition_id
        )
        _output_source, output_receipt_intro = _verify_output_transaction(
            root,
            [log_registration, verdict_registration],
            {LOG_PATH, VERDICT_PATH},
            running_intro,
        )
        adjudicating_id = _next_history_transition(packet, running_index, "adjudicating")
        reason = (
            f"DOMAIN_ROLE_SCOPE_V1_2_EXECUTION_{verdict['decision']} "
            f"verdict_receipt={verdict_registration['receipt_event_id']} "
            f"log_receipt={log_registration['receipt_event_id']}; distinct adjudication required"
        )
        adjudicating_intro, adjudicating_index = _verify_plain_transition(
            root,
            packet,
            adjudicating_id,
            actor="foundation-ci",
            role="executor",
            from_stage="running",
            to_stage="adjudicating",
            reason=reason,
            parent_commit=output_receipt_intro,
        )
        if stage == "adjudicating":
            if adjudicating_index != len(packet["history"]) - 1:
                raise ContractError("verify: adjudicating transition is not current history")
        elif stage in {"complete", "refuted"}:
            _verify_terminal_adjudication(
                root,
                packet,
                verdict,
                verdict_registration,
                adjudicating_intro,
                adjudicating_index,
            )
        else:
            raise ContractError("verify: complete cohort requires adjudicating/complete/refuted stage")
        if log["lifecycle"]["head"] != running_intro:
            raise ContractError("verify: log lifecycle head is not exact running transition intro")
    after_status = _git(root, "status", "--porcelain=v1", "-z")
    after_outputs = {
        path: _snapshot_optional_regular(root / path, f"verify.after[{path}]")
        for path in output_paths
    }
    if after_status != before_status or after_outputs != before_outputs:
        raise ContractError("verify: read-only state changed during verification")
    print(f"DOMAIN-ROLE-SCOPE-V1-2-VERIFY-PASS cohort={cohort}")
    return 0


def require_absent_output(path: Path) -> None:
    if os.path.lexists(path):
        raise ContractError(f"official output already exists or is symlink: {path}")
    parent_stat = lstat_no_symlink_ancestors(path.parent, f"output_parent[{path}]")
    if not stat_module.S_ISDIR(parent_stat.st_mode):
        raise ContractError(f"official output parent is not directory: {path.parent}")


def write_new_canonical(path: Path, value: Any) -> None:
    require_absent_output(path)
    raw = canonical_json(value)
    parent_fd, leaf = _open_parent_directory(path, f"canonical_output[{path}]")
    fd = -1
    try:
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(leaf, flags, 0o644, dir_fd=parent_fd)
        offset = 0
        while offset < len(raw):
            written = os.write(fd, raw[offset:])
            if written <= 0:
                raise OSError("short canonical output write")
            offset += written
        os.fsync(fd)
        os.fsync(parent_fd)
    finally:
        # Any partial O_EXCL publication is retained as an immutable failure scar.
        if fd >= 0:
            try:
                os.fsync(fd)
                os.fsync(parent_fd)
            except OSError:
                pass
            os.close(fd)
        os.close(parent_fd)


def run_checked(argv: tuple[str, ...] | list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        list(argv),
        cwd=None if cwd is None else str(cwd),
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=os.environ.copy(),
    )


def _fixture_event(
    event_id: str, kind: str, actor: str, commit: str, payload: dict[str, Any]
) -> dict[str, Any]:
    event = {
        "actor": actor,
        "at": "2026-07-18T23:00:00Z",
        "branch": "codex/self-check",
        "commit": commit,
        "content_sha256": "",
        "id": event_id,
        "kind": kind,
        "packet": PACKET_ID,
        "payload": payload,
        "schema_version": 1,
    }
    event["content_sha256"] = event_content_sha256(event)
    return event


def _valid_carrier_fixtures() -> dict[str, dict[str, Any]]:
    tmp_parent = path_identity(Path("/private/tmp"), "self-check.tmp_parent")
    identity = {
        "device": 1,
        "inode": 2,
        "link_count": 1,
        "logical_path": "/private/tmp/role-scope-carrier",
        "real_path": "/private/tmp/role-scope-carrier",
    }

    def fixture_file_ref(raw: bytes, path: str, inode: int) -> dict[str, Any]:
        return {
            "bytes": len(raw),
            "device": 1,
            "inode": inode,
            "link_count": 1,
            "path": path,
            "sha256": sha256(raw),
        }
    generation = {
        "builder_handoff_event_id": "20260718T230003Z-OPS-DOMAIN-ROLE-SCOPE-handoff-cccccccccccc",
        "built_review_event_id": "20260718T230004Z-OPS-DOMAIN-ROLE-SCOPE-referee-dddddddddddd",
        "built_transition_event_id": "20260718T230005Z-OPS-DOMAIN-ROLE-SCOPE-transition-eeeeeeeeeeee",
        "contract_receipt_event_id": "20260718T230001Z-OPS-DOMAIN-ROLE-SCOPE-artifact-aaaaaaaaaaaa",
        "runner_receipt_event_id": "20260718T230002Z-OPS-DOMAIN-ROLE-SCOPE-artifact-bbbbbbbbbbbb",
        "source_commit": "1" * 40,
    }
    clone = {
        "common_dir": dict(identity),
        "detached": True,
        "head": TARGET_COMMIT,
        "porcelain": stream_record(b""),
        "root": dict(identity),
        "source_root": dict(identity),
        "tree": TARGET_TREE,
    }
    lifecycle_ready = {
        "branch": "codex/self-check",
        "common_dir": dict(identity),
        "head": "5" * 40,
        "porcelain": stream_record(b""),
        "root": dict(identity),
        "stage": "ready_to_fire",
        "tree": "6" * 40,
    }
    lifecycle_running = dict(lifecycle_ready)
    lifecycle_running["stage"] = "running"
    times = {
        "finished_at": "2026-07-18T23:00:01Z",
        "started_at": "2026-07-18T23:00:00Z",
    }
    attempt_path = "/private/tmp/role-scope-carrier.attempt-v1-2"
    attempt_identity = dict(identity)
    attempt_identity["logical_path"] = attempt_path
    attempt_identity["real_path"] = "/private/tmp/role-scope-carrier.attempt-v1-2"
    preflight = {
        "artifact_kind": "domain-role-scope-execution-preflight-v1.2",
        "attempt": {
            "logical_path": attempt_path,
            "parent": tmp_parent,
            "real_path": "/private/tmp/role-scope-carrier.attempt-v1-2",
        },
        "checks": [
            {"detail": "synthetic", "id": check_id, "ok": True}
            for check_id in PREFLIGHT_CHECK_IDS
        ],
        "clone": clone,
        "environment": dict(TARGET_ENVIRONMENT),
        "execution_identity": {
            "host": dict(PRESERVED_V1_0_HOST),
            "interpreter": dict(PRESERVED_V1_0_INTERPRETER),
        },
        "generation": generation,
        "kind": "preflight",
        "lifecycle": lifecycle_ready,
        "materialization": {
            "checkout_stderr": stream_record(b""),
            "checkout_stdout": stream_record(b""),
            "clone_stderr": stream_record(b""),
            "clone_stdout": stream_record(b""),
        },
        "packet": PACKET_ID,
        "process_census": stream_record(b""),
        "schema_version": "1.1",
        "status": "PASS",
        "strict_expected_line": STRICT_LINE,
        "target_command_launches": 0,
        "timestamps": times,
        "token": "DOMAIN-ROLE-SCOPE-V1-2-PREFLIGHT-PASS",
        "transition_reason_template": (
            "DOMAIN_ROLE_SCOPE_V1_2_LAUNCH attempt_root="
            + attempt_path
            + " preflight_receipt={RECEIPT_EVENT_ID}; no-rerun launch journal"
        ),
    }
    command_records = []
    for ordinal, argv in enumerate(COMMANDS, start=1):
        command_records.append(
            {
                "argv": list(argv),
                "cwd": clone["root"]["real_path"],
                "ended_at": "2026-07-18T23:00:01Z",
                "exit_code": 0,
                "name": COMMAND_NAMES[ordinal - 1],
                "ordinal": ordinal,
                "started_at": "2026-07-18T23:00:00Z",
                "stderr": stream_record(
                    b"Ran 1 test in 1.000s\nOK\n" if ordinal == 1 else b""
                ),
                "stdout": stream_record(
                    b"focused pass\n" if ordinal == 1 else (STRICT_LINE + "\n").encode("utf-8")
                ),
                "timed_out": False,
                "timeout_seconds": COMMAND_TIMEOUTS_SECONDS[ordinal - 1],
            }
        )
    preflight_raw = canonical_json(preflight)
    preflight_ref = fixture_file_ref(preflight_raw, PREFLIGHT_PATH, 10)
    journal = {
        "attempt": attempt_identity,
        "clone": clone,
        "commands": [
            {
                "argv": list(COMMANDS[index]),
                "launch_marker_path": f"/private/tmp/role-scope-carrier.attempt-v1-2/command-{index + 1}.launch.json",
                "ordinal": index + 1,
                "stderr_path": f"/private/tmp/role-scope-carrier.attempt-v1-2/command-{index + 1}.stderr.raw",
                "stdout_path": f"/private/tmp/role-scope-carrier.attempt-v1-2/command-{index + 1}.stdout.raw",
                "timeout_seconds": COMMAND_TIMEOUTS_SECONDS[index],
            }
            for index in range(2)
        ],
        "generation": generation,
        "kind": "launch_journal",
        "lifecycle": lifecycle_running,
        "packet": PACKET_ID,
        "preflight": preflight_ref,
        "rerun_permitted": False,
        "running_transition_event_id": generation["built_transition_event_id"],
        "schema_version": "1.1",
        "timestamp": "2026-07-18T23:00:00Z",
        "token": "DOMAIN-ROLE-SCOPE-V1-2-LAUNCH-ARMED",
    }
    journal_raw = canonical_json(journal)
    marker_refs = [
        fixture_file_ref(
            f"marker-{ordinal}".encode("ascii"),
            f"/private/tmp/role-scope-carrier.attempt-v1-2/command-{ordinal}.launch.json",
            30 + ordinal,
        )
        for ordinal in (1, 2)
    ]
    log = {
        "artifact_kind": "domain-role-scope-execution-log-v1.2",
        "attempt": attempt_identity,
        "clone": clone,
        "commands": command_records,
        "environment": dict(TARGET_ENVIRONMENT),
        "execution_identity": preflight["execution_identity"],
        "generation": generation,
        "journal": fixture_file_ref(
            journal_raw,
            "/private/tmp/role-scope-carrier.attempt-v1-2/launch-journal.json",
            11,
        ),
        "kind": "execution_log",
        "launch_markers": marker_refs,
        "lifecycle": lifecycle_running,
        "packet": PACKET_ID,
        "post_run_porcelain": stream_record(b""),
        "preflight": preflight_ref,
        "process_census": stream_record(b""),
        "rerun_permitted": False,
        "running_transition_event_id": generation["built_transition_event_id"],
        "schema_version": "1.1",
        "status": "COMPLETE",
        "timestamps": times,
        "token": "DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-CAPTURE-COMPLETE",
    }
    log_raw = canonical_json(log)
    raw_refs = []
    for ordinal, command in enumerate(command_records, start=1):
        for stream_name in ("stdout", "stderr"):
            stream = command[stream_name]
            raw_refs.append(
                {
                    "bytes": stream["bytes"],
                    "command_ordinal": ordinal,
                    "device": 1,
                    "inode": 20 + len(raw_refs),
                    "link_count": 1,
                    "path": f"/private/tmp/role-scope-carrier.attempt-v1-2/command-{ordinal}.{stream_name}.raw",
                    "sha256": stream["sha256"],
                    "stream": stream_name,
                }
            )
    verdict = {
        "artifact_kind": "domain-role-scope-execution-verdict-v1.2",
        "authority_boundary": AUTHORITY_BOUNDARY,
        "command_exit_codes": [0, 0],
        "command_log": fixture_file_ref(log_raw, LOG_PATH, 12),
        "decision": "PASS",
        "generation": generation,
        "kind": "execution_verdict",
        "journal": log["journal"],
        "lifecycle_target": "adjudicating",
        "launch_markers": marker_refs,
        "observations": {
            "strict_expected_line_count": 1,
            "unittest_ok_count": 1,
            "unittest_ran_one_count": 1,
        },
        "packet": PACKET_ID,
        "preflight": log["preflight"],
        "raw_streams": raw_refs,
        "rerun_permitted": False,
        "running_transition_event_id": generation["built_transition_event_id"],
        "schema_version": "1.1",
        "timestamp": "2026-07-18T23:00:01Z",
        "token": "DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-PASS",
    }
    incident = {
        "artifact_kind": "domain-role-scope-execution-incident-v1.2",
        "attempt": None,
        "authority_boundary": AUTHORITY_BOUNDARY,
        "failure_class": "preflight_stop",
        "generation": generation,
        "journal": None,
        "kind": "execution_incident",
        "launch_counts": {"focused": 0, "strict": 0},
        "launch_markers": [],
        "lifecycle_target": "blocked",
        "lifecycle": lifecycle_ready,
        "message": "synthetic preflight stop",
        "no_rerun": True,
        "packet": PACKET_ID,
        "preflight": fixture_file_ref(b"x", PREFLIGHT_PATH, 13),
        "raw_captures": [],
        "raw_files": [],
        "rerun_permitted": False,
        "running_transition_event_id": None,
        "schema_version": "1.1",
        "timestamp": "2026-07-18T23:00:01Z",
        "token": "DOMAIN-ROLE-SCOPE-V1-2-EXECUTION-INCIDENT",
    }
    return {
        "incident": incident,
        "journal": journal,
        "log": log,
        "preflight": preflight,
        "verdict": verdict,
    }


def _valid_generation_fixture() -> tuple[
    dict[str, Any],
    dict[str, Any],
    dict[str, str],
    dict[str, tuple[str, ...]],
    dict[str, set[str]],
    dict[str, dict[str, Any]],
    dict[str, Any],
]:
    source = "1" * 40
    receipt_intro = "2" * 40
    handoff_intro = "3" * 40
    reviewed = "4" * 40
    review_intro = "5" * 40
    contract_receipt = "20260718T230001Z-OPS-DOMAIN-ROLE-SCOPE-artifact-aaaaaaaaaaaa"
    runner_receipt = "20260718T230002Z-OPS-DOMAIN-ROLE-SCOPE-artifact-bbbbbbbbbbbb"
    handoff_id = "20260718T230003Z-OPS-DOMAIN-ROLE-SCOPE-handoff-cccccccccccc"
    review_id = "20260718T230004Z-OPS-DOMAIN-ROLE-SCOPE-referee-dddddddddddd"
    transition_id = "20260718T230005Z-OPS-DOMAIN-ROLE-SCOPE-transition-eeeeeeeeeeee"
    base = {
        "bytes": BASE_EXECUTION_BYTES,
        "commit": BASE_EXECUTION_COMMIT,
        "gate_role": "execution_manifest",
        "kind": "domain-role-scope-execution-manifest-v1.0",
        "path": BASE_EXECUTION_PATH,
        "receipt_event_id": BASE_RECEIPT_ID,
        "sha256": BASE_EXECUTION_SHA256,
        "status": "verified",
    }
    old_rows = []
    for path, (receipt, _status) in OLD_BUILT.items():
        old_rows.append(
            {
                "bytes": 1,
                "commit": "0" * 40,
                "gate_role": "built_candidate",
                "kind": "historical-built-candidate",
                "path": path,
                "receipt_event_id": receipt,
                "sha256": "9" * 64,
                "status": "superseded",
            }
        )
    new_rows = []
    receipts = [contract_receipt, runner_receipt]
    for index, (path, kind) in enumerate(NEW_BUILT_KINDS.items()):
        new_rows.append(
            {
                "bytes": 100 + index,
                "commit": source,
                "gate_role": "built_candidate",
                "kind": kind,
                "path": path,
                "receipt_event_id": receipts[index],
                "sha256": str(index + 1) * 64,
                "status": "verified",
            }
        )
    updates = []
    for path, (receipt, old_status) in OLD_BUILT.items():
        updates.append(
            {
                "from_status": old_status,
                "gate_role": "built_candidate",
                "path": path,
                "receipt_event_id": receipt,
                "to_status": "superseded",
            }
        )
    for row in new_rows:
        updates.append(
            {
                "from_status": "present",
                "gate_role": "built_candidate",
                "path": row["path"],
                "receipt_event_id": row["receipt_event_id"],
                "to_status": "verified",
            }
        )
    packet = {
        "$schema": "../schema/packet.schema.json",
        "artifacts": [base, *old_rows, *new_rows],
        "claim_ids": ["OPS-CONTROL-INTEGRITY"],
        "history": [
            {
                "actor": "fresh-role-scope-built-referee",
                "at": "2026-07-18T23:00:00Z",
                "event_id": transition_id,
                "reason": "synthetic PASS",
                "stage": "ready_to_fire",
            }
        ],
        "id": PACKET_ID,
        "lane": "operations",
        "next_action": "self-check",
        "objective": "self-check",
        "prerequisites": [],
        "priority": "P0",
        "roles": {},
        "stage": "ready_to_fire",
        "success_criteria": [],
        "title": "self-check",
        "work_kind": "operations",
        "write_scope": [],
    }
    events: dict[str, Any] = {}
    for row in [base, *new_rows]:
        events[row["receipt_event_id"]] = _fixture_event(
            row["receipt_event_id"],
            "artifact",
            "codex-role-scope-builder",
            row["commit"],
            {
                "bytes": row["bytes"],
                "claim": "",
                "command": "synthetic self-check",
                "kind": row["kind"],
                "path": row["path"],
                "repo": "foundation",
                "role": "builder",
                "session": "self-check",
                "sha256": row["sha256"],
            },
        )
    report_sha = "f" * 64
    events[handoff_id] = _fixture_event(
        handoff_id,
        "handoff",
        "codex-role-scope-builder",
        receipt_intro,
        {
            "dirty_paths": [],
            "model": "gpt-5",
            "next_actions": ["synthetic fresh review"],
            "provider": "openai",
            "role": "builder",
            "session": "self-check",
            "status": "complete",
            "summary": "synthetic builder handoff",
            "validation": ["synthetic static checks"],
        },
    )
    events[review_id] = _fixture_event(
        review_id,
        "referee",
        "fresh-role-scope-built-referee",
        reviewed,
        {
            "artifact_receipt_ids": receipts,
            "independence": "synthetic fresh review",
            "punch_closure_receipt_ids": [],
            "report": REPORT_PATH,
            "review_kind": "software",
            "reviewed_commit": reviewed,
            "role": "built_rig_referee",
            "session": "self-check-review",
            "sha256": report_sha,
            "summary": "synthetic PASS",
            "verdict": "PASS",
        },
    )
    events[transition_id] = _fixture_event(
        transition_id,
        "transition",
        "fresh-role-scope-built-referee",
        reviewed,
        {
            "artifact_receipt_ids": receipts,
            "artifact_status_updates": updates,
            "evidence_event_id": review_id,
            "from": "building",
            "reason": "synthetic PASS",
            "role": "built_rig_referee",
            "session": "self-check-review",
            "to": "ready_to_fire",
        },
    )
    intro = {
        BASE_RECEIPT_ID: "8" * 40,
        contract_receipt: receipt_intro,
        runner_receipt: receipt_intro,
        handoff_id: handoff_intro,
        review_id: review_intro,
        transition_id: review_intro,
    }
    parents = {
        receipt_intro: (source,),
        handoff_intro: (receipt_intro,),
        reviewed: (handoff_intro,),
        review_intro: (reviewed,),
    }
    changed = {
        source: set(NEW_BUILT_KINDS),
        receipt_intro: {
            PACKET_PATH,
            f"program/events/{contract_receipt}.json",
            f"program/events/{runner_receipt}.json",
        },
        handoff_intro: {
            "generated/program_graph.json",
            "generated/program_status.md",
            f"program/events/{handoff_id}.json",
        },
        reviewed: {REPORT_PATH},
        review_intro: {
            PACKET_PATH,
            f"program/events/{review_id}.json",
            f"program/events/{transition_id}.json",
        },
    }
    files = {
        row["path"]: {"bytes": row["bytes"], "commit": source, "sha256": row["sha256"]}
        for row in new_rows
    }
    files[BASE_EXECUTION_PATH] = {
        "bytes": BASE_EXECUTION_BYTES,
        "commit": BASE_EXECUTION_COMMIT,
        "sha256": BASE_EXECUTION_SHA256,
    }
    report = {"commit": reviewed, "sha256": report_sha}
    return packet, events, intro, parents, changed, files, report


def self_check() -> None:
    original_run = subprocess.run
    original_popen = subprocess.Popen

    def forbidden(*_args: Any, **_kwargs: Any) -> Any:
        raise AssertionError("self-check attempted subprocess")

    subprocess.run = forbidden  # type: ignore[assignment]
    subprocess.Popen = forbidden  # type: ignore[assignment]
    try:
        def expect_rejection(action: Callable[[], Any], label: str) -> None:
            try:
                action()
            except ContractError:
                return
            raise AssertionError(f"mutation survived: {label}")

        sample = {"a": [1, True, None], "z": "signal"}
        raw = canonical_json(sample)
        if raw != b'{\n  "a": [\n    1,\n    true,\n    null\n  ],\n  "z": "signal"\n}\n':
            raise AssertionError("canonical encoding drift")
        json.loads(raw, object_pairs_hook=_reject_pairs, parse_constant=_reject_constant)
        legacy = b'{"z":1,"a":2}\n'
        if load_legacy_frozen_json(legacy, "self-check.legacy") != {"z": 1, "a": 2}:
            raise AssertionError("legacy frozen JSON loader drift")
        for bad_legacy in (b'{"x":1,"x":2}\n', b'{"x":1e999}\n', b'\xff'):
            expect_rejection(
                lambda bad_legacy=bad_legacy: load_legacy_frozen_json(
                    bad_legacy, "self-check.legacy-mutant"
                ),
                "legacy-frozen-json",
            )
        for bad in (b'{"x":1,"x":2}\n', b'{"x":NaN}\n'):
            try:
                json.loads(
                    bad.decode("utf-8"),
                    object_pairs_hook=_reject_pairs,
                    parse_constant=_reject_constant,
                )
            except ContractError:
                pass
            else:
                raise AssertionError("malformed JSON mutation survived")
        good_stream = stream_record(b"heap-signal\x00")
        validate_stream(good_stream, "self-check.stream")
        for key, replacement in (
            ("base64", "%%%"),
            ("bytes", good_stream["bytes"] + 1),
            ("sha256", "0" * 64),
        ):
            mutant = dict(good_stream)
            mutant[key] = replacement
            try:
                validate_stream(mutant, "self-check.mutant")
            except ContractError:
                pass
            else:
                raise AssertionError(f"stream mutation survived: {key}")
        if (
            _timeout_partial_bytes(b"partial", "self-check.timeout") != b"partial"
            or _timeout_partial_bytes(None, "self-check.timeout") != b""
        ):
            raise AssertionError("timeout partial stream preservation drift")
        try:
            require_keys({"a": 1, "extra": 2}, {"a"}, "unknown-key")
        except ContractError:
            pass
        else:
            raise AssertionError("unknown key survived")
        try:
            require_keys({}, {"a"}, "missing-key")
        except ContractError:
            pass
        else:
            raise AssertionError("missing key survived")
        try:
            canonical_json({"x": float("nan")})
        except ContractError:
            pass
        else:
            raise AssertionError("NaN survived")
        carriers = _valid_carrier_fixtures()
        carrier_validators: dict[str, Callable[[Any], None]] = {
            "incident": validate_incident,
            "journal": validate_journal,
            "log": validate_log,
            "preflight": validate_preflight,
            "verdict": validate_verdict,
        }
        for name, validator in carrier_validators.items():
            validator(carriers[name])
        carrier_mutations: list[tuple[str, str, Callable[[dict[str, Any]], None]]] = [
            ("preflight", "unknown-key", lambda item: item.__setitem__("extra", True)),
            ("preflight", "wrong-token", lambda item: item.__setitem__("token", "PASS")),
            (
                "preflight",
                "wrong-check-id",
                lambda item: item["checks"][0].__setitem__("id", "wrong"),
            ),
            (
                "preflight",
                "environment-extra",
                lambda item: item["environment"].__setitem__("PYTHONPATH", "/tmp"),
            ),
            (
                "preflight",
                "attempt-not-clone-sibling",
                lambda item: item["attempt"].__setitem__(
                    "logical_path", "/private/tmp/wrong.attempt-v1-2"
                ),
            ),
            ("log", "command-order", lambda item: item["commands"].reverse()),
            ("log", "missing-key", lambda item: item.pop("status")),
            (
                "log",
                "dirty-clone-pass",
                lambda item: item.__setitem__("post_run_porcelain", stream_record(b"?? drift\x00")),
            ),
            ("verdict", "false-pass", lambda item: item["command_exit_codes"].__setitem__(0, 1)),
            ("incident", "impossible-launch", lambda item: item["launch_counts"].__setitem__("strict", 1)),
            ("journal", "timeout-drift", lambda item: item["commands"][0].__setitem__("timeout_seconds", 1)),
        ]
        for carrier_name, mutation_name, mutate in carrier_mutations:
            mutant = copy.deepcopy(carriers[carrier_name])
            mutate(mutant)
            expect_rejection(
                lambda mutant=mutant, validator=carrier_validators[carrier_name]: validator(mutant),
                f"{carrier_name}.{mutation_name}",
            )
        generation = _valid_generation_fixture()
        valid_generation_ref = validate_generation_records(*generation)
        validate_generation_ref(valid_generation_ref, "self-check.generation_ref")
        generation_mutations: list[tuple[str, Callable[[tuple[Any, ...]], None]]] = [
            (
                "old-not-superseded",
                lambda parts: next(
                    row
                    for row in parts[0]["artifacts"]
                    if row.get("path") == next(iter(OLD_BUILT))
                ).__setitem__("status", "verified"),
            ),
            (
                "mixed-source-commit",
                lambda parts: next(
                    row for row in parts[0]["artifacts"] if row.get("path") == RUNNER_PATH
                ).__setitem__("commit", "7" * 40),
            ),
            (
                "base-not-verified",
                lambda parts: next(
                    row for row in parts[0]["artifacts"] if row.get("path") == BASE_EXECUTION_PATH
                ).__setitem__("status", "present"),
            ),
            (
                "report-digest-drift",
                lambda parts: parts[6].__setitem__("sha256", "0" * 64),
            ),
            (
                "receipt-handoff-sibling",
                lambda parts: parts[3].__setitem__("3" * 40, ("7" * 40,)),
            ),
            (
                "handoff-report-sibling",
                lambda parts: parts[3].__setitem__("4" * 40, ("7" * 40,)),
            ),
            (
                "handoff-extra-path",
                lambda parts: parts[4]["3" * 40].add("unexpected.txt"),
            ),
            (
                "source-extra-path",
                lambda parts: parts[4]["1" * 40].add("unexpected.txt"),
            ),
            (
                "receipt-extra-path",
                lambda parts: parts[4]["2" * 40].add("unexpected.txt"),
            ),
            (
                "base-live-bytes-drift",
                lambda parts: parts[5][BASE_EXECUTION_PATH].__setitem__(
                    "bytes", BASE_EXECUTION_BYTES + 1
                ),
            ),
        ]
        for name, mutate in generation_mutations:
            mutant_parts = copy.deepcopy(generation)
            mutate(mutant_parts)
            expect_rejection(
                lambda mutant_parts=mutant_parts: validate_generation_records(*mutant_parts),
                f"generation.{name}",
            )
        with tempfile.TemporaryDirectory(
            prefix="role-scope-v1-2-self-check-", dir="/private/tmp"
        ) as tmp:
            root = Path(tmp)
            existing = root / "existing.json"
            existing.write_bytes(b"x")
            for path in (existing, root / "link.json"):
                if path.name == "link.json":
                    path.symlink_to(existing)
                try:
                    require_absent_output(path)
                except ContractError:
                    pass
                else:
                    raise AssertionError("existing/symlink output survived")
            output = root / "fresh.json"
            write_new_canonical(output, sample)
            if strict_load(output) != sample:
                raise AssertionError("canonical round trip failed")
        if derive_launch_counts((False, False)) != [0, 0]:
            raise AssertionError("recovery launch-count derivation drift")
        if derive_launch_counts((True, True)) != [1, 1]:
            raise AssertionError("recovery two-launch derivation drift")
        expect_rejection(lambda: derive_launch_counts((False, True)), "recovery.out-of-order-marker")
        expect_rejection(
            lambda: classify_output_cohort("STOP", False, False, False),
            "verify.bare-stop-partial-publication",
        )
        if classify_output_cohort("PASS", False, True, True) != "complete":
            raise AssertionError("verify complete cohort drift")
        expect_rejection(
            lambda: classify_output_cohort("PASS", True, True, True),
            "verify.incident-verdict-collision",
        )
        expect_rejection(
            lambda: classify_output_cohort("PASS", True, True, False),
            "verify.incident-log-collision",
        )
        observations = derive_observations(
            b"Ran 1 test in 1.000s\nOK\n", (STRICT_LINE + "\n").encode("utf-8")
        )
        if derive_decision([0, 0], observations) != "PASS":
            raise AssertionError("verify decision derivation drift")
        stderr_only = derive_observations(
            b"Ran 1 test in 1.000s\nOK\n", b""
        )
        if derive_decision([0, 0], stderr_only) != "FAIL":
            raise AssertionError("strict stderr-only mutation survived")
        observations["strict_expected_line_count"] = 2
        if derive_decision([0, 0], observations) != "FAIL":
            raise AssertionError("verify duplicate-line mutation survived")
    finally:
        subprocess.run = original_run  # type: ignore[assignment]
        subprocess.Popen = original_popen  # type: ignore[assignment]
    print("DOMAIN-ROLE-SCOPE-EXECUTION-RUNNER-V1-2-SELF-CHECK-PASS")


def unavailable_mode(name: str) -> None:
    raise ContractError(f"{name}: implementation not sealed; refuse execution")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="mode", required=True)
    sub.add_parser("self-check")
    preflight = sub.add_parser("preflight")
    preflight.add_argument("--lifecycle-root", type=Path, required=True)
    preflight.add_argument("--clone-root", type=Path, required=True)
    for name in ("execute", "recover-closeout", "verify"):
        mode = sub.add_parser(name)
        mode.add_argument("--lifecycle-root", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.mode == "self-check":
            self_check()
        elif args.mode == "preflight":
            return perform_preflight(args.lifecycle_root, args.clone_root)
        elif args.mode == "execute":
            return perform_execute(args.lifecycle_root)
        elif args.mode == "recover-closeout":
            return perform_recover_closeout(args.lifecycle_root)
        elif args.mode == "verify":
            return perform_verify(args.lifecycle_root)
        else:
            unavailable_mode(args.mode)
    except (ContractError, OSError, ValueError) as exc:
        print(f"DOMAIN-ROLE-SCOPE-EXECUTION-RUNNER-V1-2-STOP: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
