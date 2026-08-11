#!/usr/bin/env python3
"""Trusted, creditless Docker supervisor for registered Living Mind runs.

This module is deliberately independent of the worker-facing MCP process.  It
accepts one canonical request whose command was already selected by Foundation,
re-derives that command from the committed registry, materialises only exact Git
blobs, and runs an immutable image behind a deny-by-default Docker boundary.

The supervisor is a custody mechanism, not scientific authority.  A successful
receipt always carries ``credit: false`` and cannot admit evidence, close a rung,
or mark an adapter integrated.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import fcntl
import hashlib
import io
import json
import math
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import threading
import time
from typing import Any, BinaryIO, Callable, Mapping, Sequence


SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
IMAGE_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
OID_RE = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
ENVIRONMENT_NAME_RE = re.compile(r"^[A-Z][A-Z0-9_]{0,63}$")
RESOURCE_NAME_RE = re.compile(
    r"^foundation-lm-[0-9a-f]{24}(?:-(?:collector|input|keeper))?$"
)
FORBIDDEN_EXECUTABLES = frozenset({"sh", "bash", "dash", "zsh", "ash", "fish"})
FORBIDDEN_CODE_ARGUMENTS = frozenset({"-c", "--eval"})
REGISTRY_PATH = "program/living_mind/work_registry.json"
NON_ROOT_USER = "65532:65532"
DEFAULT_LOG_LIMIT_BYTES = 16 * 1024 * 1024
HELPER_LOG_LIMIT_BYTES = 1024 * 1024
KEEPER_SLEEP_SECONDS = "2147483647"
MAX_REQUEST_BYTES = 16 * 1024 * 1024
INPUT_HELPER_IMAGE_ID = (
    "sha256:4b3c705bafc50e801b1c69e6a17a3ac51bec2391ec1201498e963cb929f3ffd0"
)

REQUEST_KEYS = frozenset({
    "schema_version", "request_id", "request_sha256", "idempotency_key",
    "authority", "identity", "command", "credit",
})
AUTHORITY_KEYS = frozenset({"commit", "tree", "registry_sha256", "context_sha256"})
IDENTITY_KEYS = frozenset({
    "actor", "provider", "model", "session_id", "work_id", "claim_id",
    "execution_id", "packet",
})
COMMAND_KEYS = frozenset({
    "id", "command_record_sha256", "class", "backend", "image_digest",
    "argv", "cwd", "environment", "stdin", "network", "timeout_seconds",
    "resources", "input_bindings", "output_contract",
})
RESOURCE_KEYS = frozenset({"cpus", "memory_bytes", "pids"})
INPUT_KEYS = frozenset({"path", "git_blob_oid", "sha256", "bytes"})
OUTPUT_CONTRACT_KEYS = frozenset({
    "required_paths", "allow_extra", "max_files", "max_total_bytes",
    "max_file_bytes",
})


class ExecutorError(RuntimeError):
    """Base class for trusted-executor failures."""


class PreflightError(ExecutorError):
    """Authority or request failure that must occur before child launch."""


class OutputViolation(ExecutorError):
    """The child emitted output outside its registered finite contract."""


class LogCollectionError(ExecutorError):
    """A log-custody failure that preserves whether the child flooded output."""

    def __init__(self, message: str, *, flooded: bool):
        super().__init__(message)
        self.flooded = flooded


def _reject_duplicate_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise PreflightError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_nonfinite(token: str) -> None:
    raise PreflightError(f"non-finite JSON number is forbidden: {token}")


def canonical_bytes(value: Any) -> bytes:
    try:
        rendered = json.dumps(
            value, ensure_ascii=False, allow_nan=False, sort_keys=True,
            separators=(",", ":"),
        )
    except (TypeError, ValueError) as exc:
        raise PreflightError(f"value is not canonical JSON: {exc}") from exc
    return rendered.encode("utf-8") + b"\n"


def strict_json(data: bytes, label: str = "JSON") -> Any:
    if len(data) > MAX_REQUEST_BYTES:
        raise PreflightError(f"{label} exceeds {MAX_REQUEST_BYTES} bytes")
    try:
        value = json.loads(
            data.decode("utf-8"), object_pairs_hook=_reject_duplicate_pairs,
            parse_constant=_reject_nonfinite,
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise PreflightError(f"invalid {label}: {exc}") from exc
    if canonical_bytes(value) != data:
        raise PreflightError(f"{label} is not canonical JSON with one terminal newline")
    return value


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _read_bounded_file(path: Path, limit: int, label: str) -> bytes:
    """Read at most one finite artifact, rejecting recovery-time file growth."""
    try:
        with path.open("rb") as handle:
            data = handle.read(limit + 1)
    except OSError as exc:
        raise ExecutorError(f"could not read {label}: {exc}") from exc
    if len(data) > limit:
        raise ExecutorError(f"{label} exceeds its {limit}-byte retention limit")
    return data


def _exact_keys(value: Any, expected: frozenset[str], label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise PreflightError(f"{label} must be an object")
    actual = set(value)
    if actual != expected:
        raise PreflightError(
            f"{label} keys differ: missing={sorted(expected - actual)}, "
            f"extra={sorted(actual - expected)}"
        )
    return value


def _plain_string(value: Any, label: str, *, max_bytes: int = 512) -> str:
    if (
        not isinstance(value, str)
        or not value
        or len(value.encode("utf-8")) > max_bytes
        or any(ord(character) < 32 or ord(character) == 127 for character in value)
    ):
        raise PreflightError(f"{label} must contain 1..{max_bytes} printable UTF-8 bytes")
    return value


def _sha256(value: Any, label: str) -> str:
    if not isinstance(value, str) or not SHA256_RE.fullmatch(value):
        raise PreflightError(f"{label} must be one lowercase SHA-256 digest")
    return value


def _git_oid(value: Any, label: str) -> str:
    if not isinstance(value, str) or not OID_RE.fullmatch(value):
        raise PreflightError(f"{label} must be one lowercase Git object ID")
    return value


def _positive_int(value: Any, label: str, lower: int, upper: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not lower <= value <= upper:
        raise PreflightError(f"{label} must be an integer in [{lower}, {upper}]")
    return value


def _safe_relative_path(value: Any, label: str) -> str:
    text = _plain_string(value, label, max_bytes=1024)
    path = PurePosixPath(text)
    if (
        path.is_absolute()
        or text != path.as_posix()
        or text in {".", ".."}
        or any(part in {"", ".", ".."} for part in path.parts)
        or path.parts[0] == ".git"
        or any("\\" in part for part in path.parts)
    ):
        raise PreflightError(f"{label} is not a normalized Foundation-relative path")
    return text


def request_substance(request: Mapping[str, Any]) -> dict[str, Any]:
    return {
        key: value for key, value in request.items()
        if key not in {"request_id", "request_sha256"}
    }


def request_digest(request: Mapping[str, Any]) -> str:
    return sha256_bytes(canonical_bytes(request_substance(request)))


FORMAL_REQUEST_KIND = "living_mind_creditless_formal_check_request"
FORMAL_RECEIPT_KIND = "living_mind_creditless_formal_check_receipt"


def formal_request_substance(request: Mapping[str, Any]) -> dict[str, Any]:
    return {
        key: value for key, value in request.items()
        if key not in {"request_id", "request_sha256"}
    }


def formal_request_digest(request: Mapping[str, Any]) -> str:
    return sha256_bytes(canonical_bytes(formal_request_substance(request)))


def validate_formal_request_shape(request: Any) -> dict[str, Any]:
    """Validate one sealed, non-executing formal-candidate request.

    The first registry generation deliberately has no checker image.  This
    validator therefore authenticates the future execution contract while
    structurally forbidding execution, theorem status, promotion, or credit.
    """
    required = {
        "schema_version", "kind", "request_id", "request_sha256",
        "idempotency_key", "authority", "identity", "profile", "candidate",
        "execution_authorized", "credit", "promotion", "theorem_status_granted",
    }
    request = _exact_keys(request, frozenset(required), "formal request")
    if request["schema_version"] != 1 or request["kind"] != FORMAL_REQUEST_KIND:
        raise PreflightError("formal request has an unknown schema or kind")
    if any(request[key] is not False for key in (
        "execution_authorized", "credit", "promotion", "theorem_status_granted"
    )):
        raise PreflightError("formal request attempts execution, credit, promotion, or theorem status")
    _plain_string(request["idempotency_key"], "formal request idempotency key", max_bytes=256)

    authority = _exact_keys(request["authority"], frozenset({
        "commit", "tree", "work_registry_sha256", "formal_registry_sha256",
        "profile_sha256", "context_sha256",
    }), "formal request authority")
    _git_oid(authority["commit"], "formal authority commit")
    _git_oid(authority["tree"], "formal authority tree")
    for key in (
        "work_registry_sha256", "formal_registry_sha256", "profile_sha256",
        "context_sha256",
    ):
        _sha256(authority[key], f"formal authority {key}")

    identity = _exact_keys(request["identity"], IDENTITY_KEYS, "formal request identity")
    for key in sorted(IDENTITY_KEYS):
        _plain_string(identity[key], f"formal identity.{key}", max_bytes=256)

    profile = _exact_keys(request["profile"], frozenset({
        "id", "version", "checker_kind", "checker_image_status",
        "checker_image_digest", "disabled_reason", "checker_source",
        "toolchain_inputs", "argv_template", "required_output_paths",
        "timeout_seconds", "max_stdout_bytes", "max_stderr_bytes",
        "max_output_bytes", "credit", "promotion",
    }), "formal request profile")
    _plain_string(profile["id"], "formal profile id", max_bytes=128)
    _positive_int(profile["version"], "formal profile version", 1, 1_000_000)
    if profile["checker_kind"] != "lean4_mathlib_candidate":
        raise PreflightError("formal checker kind is not Lean 4 + Mathlib")
    if (
        profile["checker_image_status"] != "not_installed"
        or profile["checker_image_digest"] is not None
    ):
        raise PreflightError("this formal-request generation must fail closed without an image")
    _plain_string(profile["disabled_reason"], "formal checker disabled reason", max_bytes=4096)
    for label in ("checker_source",):
        binding = _exact_keys(profile[label], INPUT_KEYS, f"formal profile {label}")
        _safe_relative_path(binding["path"], f"formal profile {label}.path")
        _git_oid(binding["git_blob_oid"], f"formal profile {label}.git_blob_oid")
        _sha256(binding["sha256"], f"formal profile {label}.sha256")
        _positive_int(binding["bytes"], f"formal profile {label}.bytes", 1, 1 << 30)
    toolchain = profile["toolchain_inputs"]
    if not isinstance(toolchain, list) or not toolchain:
        raise PreflightError("formal profile toolchain_inputs must be nonempty")
    toolchain_paths: list[str] = []
    for index, value in enumerate(toolchain):
        binding = _exact_keys(value, INPUT_KEYS, f"formal toolchain_inputs[{index}]")
        toolchain_paths.append(_safe_relative_path(
            binding["path"], f"formal toolchain_inputs[{index}].path"
        ))
        _git_oid(binding["git_blob_oid"], f"formal toolchain_inputs[{index}].git_blob_oid")
        _sha256(binding["sha256"], f"formal toolchain_inputs[{index}].sha256")
        _positive_int(binding["bytes"], f"formal toolchain_inputs[{index}].bytes", 1, 1 << 30)
    if toolchain_paths != sorted(set(toolchain_paths)):
        raise PreflightError("formal toolchain input paths must be sorted and unique")
    argv = profile["argv_template"]
    if not isinstance(argv, list) or len(argv) < 2 or any(
        not isinstance(item, str) or not item for item in argv
    ):
        raise PreflightError("formal checker argv template is malformed")
    outputs = profile["required_output_paths"]
    if not isinstance(outputs, list) or not outputs:
        raise PreflightError("formal checker required outputs must be nonempty")
    normalized_outputs = [
        _safe_relative_path(item, f"formal required output[{index}]")
        for index, item in enumerate(outputs)
    ]
    if normalized_outputs != sorted(set(normalized_outputs)):
        raise PreflightError("formal required output paths must be sorted and unique")
    _positive_int(profile["timeout_seconds"], "formal timeout", 1, 3600)
    for key, maximum in (
        ("max_stdout_bytes", 16_777_216),
        ("max_stderr_bytes", 16_777_216),
        ("max_output_bytes", 67_108_864),
    ):
        _positive_int(profile[key], f"formal {key}", 1, maximum)
    if profile["credit"] is not False or profile["promotion"] is not False:
        raise PreflightError("formal profile attempts credit or promotion")

    candidate = _exact_keys(
        request["candidate"], frozenset({"sources", "declarations"}),
        "formal request candidate",
    )
    sources = candidate["sources"]
    if not isinstance(sources, list) or not sources:
        raise PreflightError("formal candidate sources must be nonempty")
    source_paths: list[str] = []
    for index, value in enumerate(sources):
        binding = _exact_keys(value, INPUT_KEYS, f"formal candidate.sources[{index}]")
        path = _safe_relative_path(binding["path"], f"formal candidate.sources[{index}].path")
        if not path.endswith(".lean"):
            raise PreflightError("formal candidate source is not a Lean file")
        source_paths.append(path)
        _git_oid(binding["git_blob_oid"], f"formal candidate.sources[{index}].git_blob_oid")
        _sha256(binding["sha256"], f"formal candidate.sources[{index}].sha256")
        _positive_int(binding["bytes"], f"formal candidate.sources[{index}].bytes", 1, 1 << 30)
    if source_paths != sorted(set(source_paths)):
        raise PreflightError("formal candidate source paths must be sorted and unique")
    declarations = candidate["declarations"]
    declaration_re = re.compile(r"^[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)+$")
    if (
        not isinstance(declarations, list)
        or not declarations
        or declarations != sorted(set(declarations))
        or any(not isinstance(item, str) or not declaration_re.fullmatch(item) for item in declarations)
    ):
        raise PreflightError("formal candidate declarations must be sorted unique qualified names")
    digest = formal_request_digest(request)
    if request["request_id"] != digest or request["request_sha256"] != digest:
        raise PreflightError("formal request digest is invalid")
    return request


def formal_receipt_substance(receipt: Mapping[str, Any]) -> dict[str, Any]:
    return {
        key: value for key, value in receipt.items()
        if key not in {"receipt_id", "receipt_sha256"}
    }


def formal_receipt_digest(receipt: Mapping[str, Any]) -> str:
    return sha256_bytes(canonical_bytes(formal_receipt_substance(receipt)))


def finalize_formal_receipt(receipt: dict[str, Any]) -> dict[str, Any]:
    digest = formal_receipt_digest(receipt)
    receipt["receipt_id"] = receipt["receipt_sha256"] = digest
    verify_formal_receipt_shape(receipt)
    return receipt


def verify_formal_receipt_shape(receipt: Mapping[str, Any]) -> None:
    expected_keys = frozenset({
        "schema_version", "kind", "receipt_id", "receipt_sha256",
        "request_id", "request_sha256", "authority", "identity",
        "profile_sha256", "checker_image_digest", "toolchain_inputs_sha256",
        "candidate_sha256", "state", "check_passed", "exit_status",
        "timed_out", "output_flooded", "stdout", "stderr",
        "output_inventory", "error", "credit", "promotion",
        "theorem_status_granted",
    })
    if not isinstance(receipt, Mapping) or set(receipt) != expected_keys:
        raise ExecutorError("formal receipt fields differ from the exact contract")
    if receipt.get("schema_version") != 1 or receipt.get("kind") != FORMAL_RECEIPT_KIND:
        raise ExecutorError("formal receipt has an unknown schema or kind")
    if any(receipt.get(key) is not False for key in (
        "credit", "promotion", "theorem_status_granted"
    )):
        raise ExecutorError("formal receipt attempts credit, promotion, or theorem status")
    if receipt.get("state") not in {"complete", "failed"}:
        raise ExecutorError("formal receipt state is invalid")
    if not isinstance(receipt.get("check_passed"), bool):
        raise ExecutorError("formal receipt check_passed is not boolean")
    if receipt.get("state") == "complete" and receipt.get("check_passed") is not True:
        raise ExecutorError("complete formal receipt must carry check_passed:true")
    if receipt.get("check_passed") and (
        receipt.get("exit_status") != 0
        or receipt.get("timed_out") is not False
        or receipt.get("output_flooded") is not False
    ):
        raise ExecutorError("passing formal receipt has a failed execution condition")
    exit_status = receipt.get("exit_status")
    if exit_status is not None and (
        isinstance(exit_status, bool) or not isinstance(exit_status, int)
        or not 0 <= exit_status <= 255
    ):
        raise ExecutorError("formal receipt exit status is malformed")
    if not isinstance(receipt.get("timed_out"), bool) or not isinstance(
        receipt.get("output_flooded"), bool
    ):
        raise ExecutorError("formal receipt timeout/flood fields are malformed")
    for stream_name in ("stdout", "stderr"):
        stream = receipt.get(stream_name)
        stream_keys = {
            "observed_bytes", "retained_bytes", "full_sha256",
            "retained_sha256", "truncated",
        }
        if not isinstance(stream, Mapping) or set(stream) != stream_keys:
            raise ExecutorError(f"formal receipt {stream_name} metadata is malformed")
        for key in ("observed_bytes", "retained_bytes"):
            value = stream.get(key)
            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                raise ExecutorError(f"formal receipt {stream_name}.{key} is malformed")
        if stream["retained_bytes"] > stream["observed_bytes"]:
            raise ExecutorError(f"formal receipt {stream_name} retained impossible bytes")
        _sha256(stream["full_sha256"], f"formal receipt {stream_name}.full_sha256")
        _sha256(
            stream["retained_sha256"],
            f"formal receipt {stream_name}.retained_sha256",
        )
        if not isinstance(stream["truncated"], bool):
            raise ExecutorError(f"formal receipt {stream_name}.truncated is malformed")
    inventory = receipt.get("output_inventory")
    if not isinstance(inventory, list):
        raise ExecutorError("formal receipt lacks an output inventory")
    paths: list[str] = []
    for index, item in enumerate(inventory):
        if not isinstance(item, Mapping) or set(item) != {"path", "sha256", "bytes"}:
            raise ExecutorError(f"formal receipt output_inventory[{index}] is malformed")
        paths.append(_safe_relative_path(item["path"], f"formal receipt output[{index}].path"))
        _sha256(item["sha256"], f"formal receipt output[{index}].sha256")
        _positive_int(item["bytes"], f"formal receipt output[{index}].bytes", 0, 1 << 40)
    if paths != sorted(set(paths)):
        raise ExecutorError("formal receipt output paths must be sorted and unique")
    if receipt.get("checker_image_digest") is not None:
        image = receipt["checker_image_digest"]
        if not isinstance(image, str) or not IMAGE_RE.fullmatch(image):
            raise ExecutorError("formal receipt checker image digest is malformed")
    if not isinstance(receipt.get("error"), str):
        raise ExecutorError("formal receipt error must be text")
    for key in ("request_id", "request_sha256", "profile_sha256", "candidate_sha256"):
        _sha256(receipt.get(key), f"formal receipt {key}")
    _sha256(receipt.get("toolchain_inputs_sha256"), "formal receipt toolchain_inputs_sha256")
    if not isinstance(receipt.get("authority"), Mapping) or not isinstance(
        receipt.get("identity"), Mapping
    ):
        raise ExecutorError("formal receipt authority or identity is malformed")
    digest = formal_receipt_digest(receipt)
    if receipt.get("receipt_id") != digest or receipt.get("receipt_sha256") != digest:
        raise ExecutorError("formal receipt digest is invalid")


def verify_formal_receipt_request_binding(
    receipt: Mapping[str, Any], request: Mapping[str, Any]
) -> None:
    validate_formal_request_shape(request)
    verify_formal_receipt_shape(receipt)
    expected_candidate_sha = sha256_bytes(canonical_bytes(request["candidate"]))
    expected = {
        "request_id": request["request_id"],
        "request_sha256": request["request_sha256"],
        "profile_sha256": request["authority"]["profile_sha256"],
        "candidate_sha256": expected_candidate_sha,
        "authority": request["authority"],
        "identity": request["identity"],
        "checker_image_digest": request["profile"]["checker_image_digest"],
        "toolchain_inputs_sha256": sha256_bytes(canonical_bytes(
            request["profile"]["toolchain_inputs"]
        )),
    }
    for key, value in expected.items():
        if receipt.get(key) != value:
            raise ExecutorError(f"formal receipt differs from request field {key}")
    if receipt.get("check_passed") and request["profile"]["checker_image_status"] != "installed":
        raise ExecutorError("formal receipt for an uninstalled checker cannot pass")
    stdout = receipt["stdout"]
    stderr = receipt["stderr"]
    if stdout["retained_bytes"] > request["profile"]["max_stdout_bytes"]:
        raise ExecutorError("formal receipt stdout exceeds its bound")
    if stderr["retained_bytes"] > request["profile"]["max_stderr_bytes"]:
        raise ExecutorError("formal receipt stderr exceeds its bound")
    total_output = sum(item["bytes"] for item in receipt["output_inventory"])
    if total_output > request["profile"]["max_output_bytes"]:
        raise ExecutorError("formal receipt output inventory exceeds its bound")
    if receipt.get("check_passed") and [
        item["path"] for item in receipt["output_inventory"]
    ] != request["profile"]["required_output_paths"]:
        raise ExecutorError("passing formal receipt output set differs from its contract")


def _validate_output_contract(value: Any) -> dict[str, Any]:
    contract = _exact_keys(value, OUTPUT_CONTRACT_KEYS, "command.output_contract")
    required = contract["required_paths"]
    if not isinstance(required, list):
        raise PreflightError("output_contract.required_paths must be an array")
    normalized = [
        _safe_relative_path(item, f"output_contract.required_paths[{index}]")
        for index, item in enumerate(required)
    ]
    if len(normalized) != len(set(normalized)):
        raise PreflightError("output_contract.required_paths contains duplicates")
    for left in normalized:
        for right in normalized:
            if left != right and PurePosixPath(left) in PurePosixPath(right).parents:
                raise PreflightError("required output paths contain a file/descendant collision")
    if not isinstance(contract["allow_extra"], bool):
        raise PreflightError("output_contract.allow_extra must be boolean")
    max_files = _positive_int(contract["max_files"], "output_contract.max_files", 1, 100_000)
    max_total = _positive_int(
        contract["max_total_bytes"], "output_contract.max_total_bytes", 1,
        1_099_511_627_776,
    )
    max_file = _positive_int(
        contract["max_file_bytes"], "output_contract.max_file_bytes", 1,
        1_099_511_627_776,
    )
    if len(normalized) > max_files:
        raise PreflightError("required output paths exceed max_files")
    if max_file > max_total:
        raise PreflightError("max_file_bytes cannot exceed max_total_bytes")
    return contract


def validate_request_shape(request: Any) -> dict[str, Any]:
    request = _exact_keys(request, REQUEST_KEYS, "request")
    if request["schema_version"] != 1:
        raise PreflightError("request.schema_version must equal 1")
    if request["credit"] is not False:
        raise PreflightError("registered execution requests must carry credit:false")
    _plain_string(request["idempotency_key"], "request.idempotency_key", max_bytes=256)

    authority = _exact_keys(request["authority"], AUTHORITY_KEYS, "request.authority")
    _git_oid(authority["commit"], "authority.commit")
    _git_oid(authority["tree"], "authority.tree")
    _sha256(authority["registry_sha256"], "authority.registry_sha256")
    _sha256(authority["context_sha256"], "authority.context_sha256")

    identity = _exact_keys(request["identity"], IDENTITY_KEYS, "request.identity")
    for key in sorted(IDENTITY_KEYS):
        _plain_string(identity[key], f"identity.{key}", max_bytes=256)

    command = _exact_keys(request["command"], COMMAND_KEYS, "request.command")
    _plain_string(command["id"], "command.id", max_bytes=128)
    _sha256(command["command_record_sha256"], "command.command_record_sha256")
    if command["class"] != "scientific_creditless":
        raise PreflightError("command.class must be scientific_creditless")
    if command["backend"] != "docker_desktop_v1":
        raise PreflightError("command.backend must be docker_desktop_v1")
    if not isinstance(command["image_digest"], str) or not IMAGE_RE.fullmatch(
        command["image_digest"]
    ):
        raise PreflightError("command.image_digest must be sha256:<64 lowercase hex>")
    argv = command["argv"]
    if not isinstance(argv, list) or len(argv) < 2:
        raise PreflightError("command.argv must contain an executable and at least one argument")
    for index, item in enumerate(argv):
        _plain_string(item, f"command.argv[{index}]", max_bytes=4096)
    executable = PurePosixPath(argv[0])
    if not executable.is_absolute() or executable.name in FORBIDDEN_EXECUTABLES:
        raise PreflightError("command executable must be an absolute non-shell path")
    if any(argument in FORBIDDEN_CODE_ARGUMENTS for argument in argv[1:]):
        raise PreflightError("command argv contains a forbidden code-string switch")
    if command["cwd"] != "/foundation":
        raise PreflightError("command.cwd must equal /foundation")
    environment = command["environment"]
    if not isinstance(environment, dict):
        raise PreflightError("command.environment must be an object")
    for key, value in environment.items():
        if not isinstance(key, str) or not ENVIRONMENT_NAME_RE.fullmatch(key):
            raise PreflightError(f"invalid environment name: {key!r}")
        _plain_string(value, f"command.environment.{key}", max_bytes=4096)
    expected_environment = {
        "LANG": "C", "LC_ALL": "C", "PYTHONHASHSEED": "0",
        "PYTHONNOUSERSITE": "1", "TZ": "UTC",
        "PATH": "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
    }
    if environment != expected_environment:
        raise PreflightError("command.environment differs from the frozen allowlist")
    if command["stdin"] != "empty" or command["network"] != "none":
        raise PreflightError("command must freeze empty stdin and network none")
    _positive_int(command["timeout_seconds"], "command.timeout_seconds", 1, 14_400)

    resources = _exact_keys(command["resources"], RESOURCE_KEYS, "command.resources")
    cpus = resources["cpus"]
    if (
        isinstance(cpus, bool)
        or not isinstance(cpus, (int, float))
        or not math.isfinite(cpus)
        or not 0 < cpus <= 16
    ):
        raise PreflightError("resources.cpus must be finite and in (0, 16]")
    _positive_int(resources["memory_bytes"], "resources.memory_bytes", 67_108_864, 68_719_476_736)
    _positive_int(resources["pids"], "resources.pids", 8, 4096)

    bindings = command["input_bindings"]
    if not isinstance(bindings, list) or not bindings:
        raise PreflightError("command.input_bindings must be a nonempty array")
    paths: list[str] = []
    for index, value in enumerate(bindings):
        binding = _exact_keys(value, INPUT_KEYS, f"input_bindings[{index}]")
        paths.append(_safe_relative_path(binding["path"], f"input_bindings[{index}].path"))
        if not isinstance(binding["git_blob_oid"], str) or not OID_RE.fullmatch(
            binding["git_blob_oid"]
        ):
            raise PreflightError(f"input_bindings[{index}].git_blob_oid is malformed")
        _sha256(binding["sha256"], f"input_bindings[{index}].sha256")
        _positive_int(binding["bytes"], f"input_bindings[{index}].bytes", 0, 1 << 40)
    if len(paths) != len(set(paths)):
        raise PreflightError("command.input_bindings contains duplicate paths")
    _validate_output_contract(command["output_contract"])

    digest = request_digest(request)
    if request["request_id"] != digest or request["request_sha256"] != digest:
        raise PreflightError("request_id and request_sha256 must equal the substance digest")
    return request


def _default_git_binary() -> Path:
    located = shutil.which("git")
    if not located:
        raise PreflightError("Git executable is unavailable")
    return Path(located).resolve()


def _run_git(
    root: Path, *arguments: str, input_bytes: bytes | None = None,
    git_binary: Path | None = None,
) -> bytes:
    binary = git_binary or _default_git_binary()
    environment = {
        "PATH": f"{binary.parent}:/usr/bin:/bin", "LANG": "C", "LC_ALL": "C",
        "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_TERMINAL_PROMPT": "0",
    }
    completed = subprocess.run(
        [
            str(binary), "-c", "core.quotePath=false", "-c", "core.fsmonitor=false",
            "-c", "core.hooksPath=/dev/null", "-c", "core.attributesFile=/dev/null",
            *arguments,
        ], cwd=root, env=environment,
        input=input_bytes, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode != 0:
        raise PreflightError(
            f"git {' '.join(arguments)} failed: "
            f"{completed.stderr.decode('utf-8', 'replace').strip()}"
        )
    return completed.stdout


def _registry_command(root: Path, request: Mapping[str, Any]) -> dict[str, Any]:
    registry_path = root / REGISTRY_PATH
    if registry_path.is_symlink() or not registry_path.is_file():
        raise PreflightError("committed work registry is unavailable or aliased")
    registry_bytes = registry_path.read_bytes()
    if sha256_bytes(registry_bytes) != request["authority"]["registry_sha256"]:
        raise PreflightError("work registry digest drifted")
    try:
        registry = json.loads(
            registry_bytes.decode("utf-8"), object_pairs_hook=_reject_duplicate_pairs,
            parse_constant=_reject_nonfinite,
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise PreflightError(f"work registry is invalid JSON: {exc}") from exc
    matches = [item for item in registry.get("commands", []) if item.get("id") == request["command"]["id"]]
    if len(matches) != 1:
        raise PreflightError("request command does not identify exactly one registry record")
    record = matches[0]
    if sha256_bytes(canonical_bytes(record)) != request["command"]["command_record_sha256"]:
        raise PreflightError("command record digest drifted")
    execution = record.get("execution")
    if not isinstance(execution, dict) or execution.get("enabled") is not True:
        raise PreflightError("registry command is not execution-enabled")
    projection = {
        "class": execution.get("class"), "backend": execution.get("backend"),
        "image_digest": execution.get("image_digest"), "argv": execution.get("argv"),
        "cwd": execution.get("cwd"), "environment": execution.get("environment"),
        "stdin": execution.get("stdin"), "network": execution.get("network"),
        "timeout_seconds": execution.get("timeout_seconds"),
        "resources": execution.get("resources"),
        "output_contract": execution.get("output_contract"),
    }
    for key, expected in projection.items():
        if request["command"][key] != expected:
            raise PreflightError(f"request command.{key} differs from its registry record")
    if [item["path"] for item in request["command"]["input_bindings"]] != execution.get("input_paths"):
        raise PreflightError("input binding paths differ from the registered input_paths")
    return record


def _verify_clean_symbolic_main(
    root: Path, *, git_binary: Path | None = None,
) -> tuple[str, str]:
    """Return exact HEAD/tree only for a clean, ordinary local ``main``.

    Porcelain status deliberately does not report the two index flags that can
    hide worktree drift.  Inspect them separately so ``assume-unchanged`` and
    ``skip-worktree`` cannot turn a dirty scientific authority into a clean
    looking one.
    """
    status = _run_git(
        root, "status", "--porcelain=v1", "-z", "--untracked-files=all",
        git_binary=git_binary,
    )
    if status:
        raise PreflightError("Foundation authority tree is dirty")

    try:
        symbolic_head = _run_git(
            root, "symbolic-ref", "--quiet", "HEAD", git_binary=git_binary,
        ).decode("utf-8").strip()
    except (PreflightError, UnicodeDecodeError) as exc:
        raise PreflightError(
            "Foundation scientific authority must have symbolic HEAD refs/heads/main"
        ) from exc
    if symbolic_head != "refs/heads/main":
        raise PreflightError(
            "Foundation scientific authority must have symbolic HEAD refs/heads/main"
        )

    head = _run_git(root, "rev-parse", "HEAD", git_binary=git_binary).decode().strip()
    try:
        local_main = _run_git(
            root, "rev-parse", "--verify", "refs/heads/main^{commit}",
            git_binary=git_binary,
        ).decode("ascii").strip()
    except (PreflightError, UnicodeDecodeError) as exc:
        raise PreflightError("Foundation local main ref is unavailable") from exc
    if local_main != head:
        raise PreflightError("Foundation local main ref differs from HEAD")

    index_rows = _run_git(root, "ls-files", "-v", "-z", git_binary=git_binary)
    for row in (item for item in index_rows.split(b"\0") if item):
        if len(row) < 3 or row[1:2] != b" ":
            raise PreflightError("Foundation index flag census is malformed")
        tag = chr(row[0])
        if tag in {"S", "s"}:
            raise PreflightError("Foundation index contains skip-worktree entries")
        if tag.islower():
            raise PreflightError("Foundation index contains assume-unchanged entries")

    tree = _run_git(root, "rev-parse", "HEAD^{tree}", git_binary=git_binary).decode().strip()
    return head, tree


def coordination_bus_request_path(
    root: Path, request_sha256: str, *, git_binary: Path | None = None,
) -> Path:
    """Derive the sole executable request path from Git common-directory identity."""
    _sha256(request_sha256, "coordination bus request digest")
    try:
        raw = _run_git(
            root, "rev-parse", "--path-format=absolute", "--git-common-dir",
            git_binary=git_binary,
        ).decode("utf-8").strip()
    except UnicodeDecodeError as exc:
        raise PreflightError("Git common directory is not UTF-8") from exc
    common = Path(raw)
    if not common.is_absolute():
        raise PreflightError("Git common directory is not absolute")
    try:
        resolved_common = common.resolve(strict=True)
    except OSError as exc:
        raise PreflightError(f"Git common directory cannot be resolved: {exc}") from exc
    if common != resolved_common or common.is_symlink() or not common.is_dir():
        raise PreflightError("Git common directory is aliased or not a directory")
    bus = common / "foundation-coordination-v1"
    requests = bus / "run_requests"
    for directory, label in ((bus, "coordination bus"), (requests, "run-request directory")):
        if (
            directory.is_symlink() or not directory.is_dir()
            or directory.resolve() != directory
        ):
            raise PreflightError(f"{label} is unavailable or aliased")
    return requests / f"{request_sha256}.json"


def _verify_coordination_bus_request_bytes(
    root: Path, request: Mapping[str, Any], expected_bytes: bytes, *,
    git_binary: Path | None = None,
) -> None:
    """Require the content-addressed coordination-bus object, byte for byte.

    This is an application-level integrity guardrail. The owner-writable path
    does not prove which same-UID process authored the object.
    """
    path = coordination_bus_request_path(
        root, request["request_sha256"], git_binary=git_binary,
    )
    if path.is_symlink():
        raise PreflightError(
            "coordination-bus run request is missing, aliased, or not a regular file"
        )
    flags = os.O_RDONLY | getattr(os, "O_CLOEXEC", 0) | getattr(os, "O_NOFOLLOW", 0)
    try:
        path_before = path.lstat()
        descriptor = os.open(path, flags)
        opened_before = os.fstat(descriptor)
        if _stable_file_identity(path_before) != _stable_file_identity(opened_before):
            raise PreflightError(
                "coordination-bus run request changed before it could be opened"
            )
        if not stat.S_ISREG(opened_before.st_mode) or opened_before.st_size > MAX_REQUEST_BYTES:
            raise PreflightError(
                "coordination-bus run request is not one bounded regular file"
            )
        if opened_before.st_nlink != 1:
            raise PreflightError(
                "coordination-bus run request is not one single-link file"
            )
        with os.fdopen(descriptor, "rb", closefd=False) as handle:
            observed = handle.read(MAX_REQUEST_BYTES + 1)
        opened_after = os.fstat(descriptor)
        path_after = path.lstat()
    except OSError as exc:
        raise PreflightError(
            f"coordination-bus run request cannot be read: {exc}"
        ) from exc
    finally:
        if "descriptor" in locals():
            os.close(descriptor)
    if (
        _stable_file_identity(opened_before) != _stable_file_identity(opened_after)
        or _stable_file_identity(opened_after) != _stable_file_identity(path_after)
    ):
        raise PreflightError("coordination-bus run request changed while being read")
    if opened_after.st_nlink != 1 or len(observed) > MAX_REQUEST_BYTES:
        raise PreflightError(
            "coordination-bus run request is not one bounded single-link file"
        )
    if observed != expected_bytes:
        raise PreflightError(
            "coordination-bus run request bytes differ from the supplied request"
        )


def _stable_file_identity(metadata: os.stat_result) -> tuple[int, ...]:
    """Fields which must not change across a request-object read (atime excluded)."""
    return (
        metadata.st_dev, metadata.st_ino, metadata.st_mode, metadata.st_nlink,
        metadata.st_uid, metadata.st_gid, metadata.st_size,
        metadata.st_mtime_ns, metadata.st_ctime_ns,
    )


def verify_request(
    root: Path,
    request_or_bytes: Mapping[str, Any] | bytes,
    *,
    expected_context_sha256: str | None = None,
    authority_checker: Callable[[Mapping[str, Any]], None] | None = None,
    git_binary: Path | None = None,
) -> dict[str, Any]:
    """Validate canonical request bytes, live Git authority, registry, and blobs."""
    root = Path(root)
    if not root.is_absolute() or root.is_symlink() or root.resolve() != root or not root.is_dir():
        raise PreflightError("Foundation root must be one absolute canonical directory")
    if isinstance(request_or_bytes, bytes):
        request = strict_json(request_or_bytes, "run request")
        request_bytes = request_or_bytes
    else:
        request = dict(request_or_bytes)
        request_bytes = canonical_bytes(request)
    validate_request_shape(request)
    commit, tree = _verify_clean_symbolic_main(root, git_binary=git_binary)
    if commit != request["authority"]["commit"] or tree != request["authority"]["tree"]:
        raise PreflightError("Foundation HEAD or tree differs from the request authority")
    if expected_context_sha256 is not None:
        _sha256(expected_context_sha256, "expected context digest")
        if request["authority"]["context_sha256"] != expected_context_sha256:
            raise PreflightError("request context differs from the trusted launch binding")
    _registry_command(root, request)
    for binding in request["command"]["input_bindings"]:
        git_blob_bytes(root, commit, binding, git_binary=git_binary)
    _verify_coordination_bus_request_bytes(
        root, request, request_bytes, git_binary=git_binary,
    )
    if authority_checker is not None:
        authority_checker(request)
    return request


def git_blob_bytes(
    root: Path, commit: str, binding: Mapping[str, Any], *,
    git_binary: Path | None = None,
) -> bytes:
    """Return one exact regular Git blob after tree and byte identity checks."""
    path = _safe_relative_path(binding["path"], "input binding path")
    listing = _run_git(root, "ls-tree", "-z", commit, "--", path, git_binary=git_binary)
    entries = [entry for entry in listing.split(b"\0") if entry]
    if len(entries) != 1:
        raise PreflightError(f"input path is absent or ambiguous at authority commit: {path}")
    try:
        metadata, listed_path = entries[0].split(b"\t", 1)
        mode, object_type, oid = metadata.decode("ascii").split(" ")
        path_value = listed_path.decode("utf-8")
    except (ValueError, UnicodeDecodeError) as exc:
        raise PreflightError(f"cannot parse Git tree entry for {path}") from exc
    if path_value != path or mode not in {"100644", "100755"} or object_type != "blob":
        raise PreflightError(f"input path is not one exact regular Git blob: {path}")
    if oid != binding["git_blob_oid"]:
        raise PreflightError(f"input Git blob OID drifted: {path}")
    data = _run_git(root, "cat-file", "blob", oid, git_binary=git_binary)
    if len(data) != binding["bytes"] or sha256_bytes(data) != binding["sha256"]:
        raise PreflightError(f"input Git blob bytes drifted: {path}")
    return data


def materialize_inputs(
    root: Path, request: Mapping[str, Any], destination: Path, *,
    git_binary: Path | None = None,
) -> None:
    destination.mkdir(mode=0o700, parents=False, exist_ok=False)
    commit = request["authority"]["commit"]
    for binding in request["command"]["input_bindings"]:
        data = git_blob_bytes(root, commit, binding, git_binary=git_binary)
        target = destination / binding["path"]
        target.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
        descriptor = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        try:
            with os.fdopen(descriptor, "wb", closefd=False) as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
        finally:
            os.close(descriptor)
        os.chmod(target, 0o444)
    for directory, directories, _files in os.walk(destination, topdown=False):
        for name in directories:
            os.chmod(Path(directory) / name, 0o555)
    os.chmod(destination, 0o555)


def deterministic_resource_names(request: Mapping[str, Any]) -> tuple[str, str]:
    suffix = sha256_bytes(request["idempotency_key"].encode("utf-8"))[:24]
    name = f"foundation-lm-{suffix}"
    return name, name


def deterministic_input_resource_names(
    request: Mapping[str, Any]
) -> tuple[str, str, str]:
    suffix = sha256_bytes(request["idempotency_key"].encode("utf-8"))[:24]
    base = f"foundation-lm-{suffix}"
    return f"{base}-input", f"{base}-collector", f"{base}-keeper"


def _tmpfs_bytes(request: Mapping[str, Any]) -> int:
    memory = request["command"]["resources"]["memory_bytes"]
    return max(16 * 1024 * 1024, min(256 * 1024 * 1024, memory // 8))


def build_volume_create_argv(
    docker_binary: Path, request: Mapping[str, Any], volume_name: str
) -> list[str]:
    max_bytes = request["command"]["output_contract"]["max_total_bytes"]
    # A daemon-side tmpfs-backed named volume supplies both a byte ceiling and
    # non-root ownership without a host bind mount.
    options = f"size={max_bytes},uid=65532,gid=65532,mode=0700"
    return [
        str(docker_binary), "volume", "create", "--driver", "local",
        "--opt", "type=tmpfs", "--opt", "device=tmpfs", "--opt", f"o={options}",
        volume_name,
    ]


def build_input_volume_create_argv(
    docker_binary: Path, request: Mapping[str, Any], volume_name: str
) -> list[str]:
    payload_bytes = sum(
        binding["bytes"] for binding in request["command"]["input_bindings"]
    )
    max_bytes = max(16 * 1024 * 1024, payload_bytes * 4 + 1024 * 1024)
    options = f"size={max_bytes},uid=0,gid=0,mode=0755"
    return [
        str(docker_binary), "volume", "create", "--driver", "local",
        "--opt", "type=tmpfs", "--opt", "device=tmpfs", "--opt", f"o={options}",
        volume_name,
    ]


def build_input_helper_argv(
    docker_binary: Path,
    collector_name: str,
    input_volume_name: str,
    *,
    mode: str,
    target: str = "/foundation",
) -> list[str]:
    if mode not in {"extract", "archive"}:
        raise PreflightError("unknown input helper mode")
    if target not in {"/foundation", "/output"} or (
        mode == "extract" and target != "/foundation"
    ):
        raise PreflightError("input helper target is outside its frozen surface")
    mount = f"type=volume,source={input_volume_name},target={target}"
    if mode == "archive":
        mount += ",readonly"
    argv = [
        str(docker_binary), "run", "--name", collector_name,
        "--pull", "never", "--network", "none", "--read-only",
        "--user", NON_ROOT_USER if target == "/output" else "0:0",
        "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges=true",
        "--pids-limit", "8", "--memory", "67108864",
        "--memory-swap", "67108864", "--cpus", "0.25",
        "--mount", mount, "--log-driver", "none",
        "--entrypoint", "/bin/tar",
    ]
    if mode == "extract":
        argv.append("--interactive")
    argv.extend([
        INPUT_HELPER_IMAGE_ID,
        "-x" if mode == "extract" else "-c",
        "-C", target,
    ])
    if mode == "archive":
        argv.append(".")
    joined = "\0".join(argv)
    if (
        "type=bind" in joined
        or "/var/run/docker.sock" in joined
        or "--privileged" in argv
        or "--device" in argv
        or argv.count("--mount") != 1
    ):
        raise PreflightError("input collector exposes an undeclared authority surface")
    return argv


def build_volume_keeper_argv(
    docker_binary: Path,
    keeper_name: str,
    input_volume_name: str,
    output_volume_name: str,
) -> list[str]:
    argv = [
        str(docker_binary), "run", "--detach", "--name", keeper_name,
        "--pull", "never", "--network", "none", "--read-only",
        "--user", "0:0", "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges=true",
        "--pids-limit", "8", "--memory", "67108864",
        "--memory-swap", "67108864", "--cpus", "0.25",
        "--mount", f"type=volume,source={input_volume_name},target=/foundation",
        "--mount", f"type=volume,source={output_volume_name},target=/output",
        "--log-driver", "none", "--entrypoint", "/bin/sleep",
        INPUT_HELPER_IMAGE_ID, KEEPER_SLEEP_SECONDS,
    ]
    joined = "\0".join(argv)
    if (
        "type=bind" in joined
        or "/var/run/docker.sock" in joined
        or "--privileged" in argv
        or "--device" in argv
        or argv.count("--mount") != 2
    ):
        raise PreflightError("volume keeper exposes an undeclared authority surface")
    return argv


def build_input_archive(
    root: Path, request: Mapping[str, Any], *, git_binary: Path | None = None
) -> bytes:
    stream = io.BytesIO()
    commit = request["authority"]["commit"]
    with tarfile.open(fileobj=stream, mode="w", format=tarfile.USTAR_FORMAT) as archive:
        for binding in request["command"]["input_bindings"]:
            data = git_blob_bytes(root, commit, binding, git_binary=git_binary)
            member = tarfile.TarInfo(binding["path"])
            member.size = len(data)
            member.mode = 0o444
            member.uid = member.gid = 0
            member.uname = member.gname = ""
            member.mtime = 0
            archive.addfile(member, io.BytesIO(data))
    return stream.getvalue()


def verify_input_archive(archive_bytes: bytes, request: Mapping[str, Any]) -> None:
    expected = {
        binding["path"]: (binding["bytes"], binding["sha256"])
        for binding in request["command"]["input_bindings"]
    }
    maximum = sum(size for size, _digest in expected.values()) + 16 * 1024 * 1024
    if len(archive_bytes) > maximum:
        raise PreflightError("input verification archive exceeds its finite budget")
    actual: dict[str, tuple[int, str]] = {}
    try:
        with tarfile.open(fileobj=io.BytesIO(archive_bytes), mode="r:*") as archive:
            for member in archive:
                path = _normal_tar_path(member.name)
                if path is None or member.isdir():
                    continue
                if not member.isfile() or path in actual:
                    raise PreflightError("input verification archive has an unsafe member")
                stream = archive.extractfile(member)
                if stream is None:
                    raise PreflightError("input verification archive member is unreadable")
                data = stream.read()
                actual[path] = (len(data), sha256_bytes(data))
    except (tarfile.TarError, OSError) as exc:
        raise PreflightError(f"input verification archive is invalid: {exc}") from exc
    if actual != expected:
        raise PreflightError("populated input volume differs from the registered Git blobs")


def build_docker_create_argv(
    docker_binary: Path,
    request: Mapping[str, Any],
    container_name: str,
    volume_name: str,
    input_volume_name: str,
) -> list[str]:
    command = request["command"]
    resources = command["resources"]
    argv = [
        str(docker_binary), "create", "--name", container_name,
        "--network", "none", "--read-only", "--user", NON_ROOT_USER,
        "--cap-drop", "ALL", "--security-opt", "no-new-privileges=true",
        "--pids-limit", str(resources["pids"]), "--memory", str(resources["memory_bytes"]),
        "--memory-swap", str(resources["memory_bytes"]), "--cpus", str(resources["cpus"]),
        "--workdir", command["cwd"],
        "--tmpfs", f"/tmp:rw,noexec,nosuid,nodev,size={_tmpfs_bytes(request)}",
        "--mount", f"type=volume,source={input_volume_name},target=/foundation,readonly",
        "--mount", f"type=volume,source={volume_name},target=/output",
        "--log-driver", "local", "--log-opt", f"max-size={DEFAULT_LOG_LIMIT_BYTES}",
        "--log-opt", "max-file=1", "--log-opt", "compress=false",
        "--entrypoint", command["argv"][0],
    ]
    for name in sorted(command["environment"]):
        argv.extend(["--env", f"{name}={command['environment'][name]}"])
    argv.append(command["image_digest"])
    argv.extend(command["argv"][1:])
    inspect_docker_create_argv(
        argv, docker_binary, request, container_name, volume_name,
        input_volume_name,
    )
    return argv


def inspect_docker_create_argv(
    argv: Sequence[str], docker_binary: Path, request: Mapping[str, Any],
    container_name: str, volume_name: str, input_volume_name: str,
) -> None:
    """Fail closed if future edits weaken the reviewed Docker projection."""
    if not argv or argv[0] != str(docker_binary) or argv[1:2] != ["create"]:
        raise PreflightError("Docker create argv has an unexpected executable or verb")
    required_tokens = {
        "--network", "none", "--read-only", "--user", NON_ROOT_USER,
        "--cap-drop", "ALL", "--security-opt", "no-new-privileges=true",
        "--pids-limit", "--memory", "--memory-swap", "--cpus", "--workdir",
        "--tmpfs", "--mount", "--entrypoint",
    }
    if not required_tokens.issubset(set(argv)):
        raise PreflightError("Docker create argv lost a mandatory containment token")
    forbidden = {"--privileged", "--device", "--volume", "-v", "--network=host"}
    if any(token in forbidden for token in argv):
        raise PreflightError("Docker create argv contains a forbidden authority surface")
    joined = "\0".join(argv)
    if "/var/run/docker.sock" in joined or "type=bind" in joined or "source=/" in joined:
        raise PreflightError("Docker create argv exposes a host bind, root, or Docker socket")
    expected_mount = f"type=volume,source={volume_name},target=/output"
    expected_input_mount = (
        f"type=volume,source={input_volume_name},target=/foundation,readonly"
    )
    mounts = [argv[index + 1] for index, token in enumerate(argv[:-1]) if token == "--mount"]
    if mounts != [expected_input_mount, expected_mount]:
        raise PreflightError(
            "Docker child must have one read-only input and one isolated output volume"
        )
    if argv.count("--name") != 1 or argv[argv.index("--name") + 1] != container_name:
        raise PreflightError("Docker child name differs from deterministic custody")
    if argv[-len(request["command"]["argv"]) :] != [
        request["command"]["image_digest"], *request["command"]["argv"][1:]
    ]:
        raise PreflightError("Docker image or command suffix drifted")


def exact_docker_environment(raw_environment: Any) -> dict[str, str]:
    """Parse Config.Env as an unordered, duplicate-free exact mapping."""
    if not isinstance(raw_environment, list):
        raise PreflightError("Docker container environment has an unexpected shape")
    actual_environment: dict[str, str] = {}
    for index, binding in enumerate(raw_environment):
        if not isinstance(binding, str) or "=" not in binding:
            raise PreflightError(
                f"Docker container environment binding {index} is malformed"
            )
        key, value = binding.split("=", 1)
        if key in actual_environment:
            raise PreflightError("Docker container environment contains duplicate keys")
        actual_environment[key] = value
    return actual_environment


def inspect_created_container(
    inspection: Any,
    request: Mapping[str, Any],
    container_name: str,
    volume_name: str,
    input_volume_name: str,
) -> None:
    """Verify Docker interpreted the containment argv exactly as intended."""
    if not isinstance(inspection, list) or len(inspection) != 1 or not isinstance(inspection[0], dict):
        raise PreflightError("Docker container inspection has an unexpected shape")
    item = inspection[0]
    config = item.get("Config")
    host = item.get("HostConfig")
    mounts = item.get("Mounts")
    if not isinstance(config, dict) or not isinstance(host, dict) or not isinstance(mounts, list):
        raise PreflightError("Docker container inspection lacks Config, HostConfig, or Mounts")
    command = request["command"]
    actual_environment = exact_docker_environment(config.get("Env"))
    entrypoint = config.get("Entrypoint")
    if entrypoint != [command["argv"][0]] or config.get("Cmd") != command["argv"][1:]:
        raise PreflightError("Docker interpreted a different executable or argv")
    if config.get("Image") != command["image_digest"]:
        raise PreflightError("Docker interpreted a different image")
    if config.get("WorkingDir") != command["cwd"] or config.get("User") != NON_ROOT_USER:
        raise PreflightError("Docker interpreted a different cwd or user")
    if actual_environment != command["environment"]:
        raise PreflightError("Docker image contributed undeclared environment variables")
    if config.get("OpenStdin") is not False or config.get("AttachStdin") is not False:
        raise PreflightError("Docker child has a live standard-input surface")
    resources = command["resources"]
    required_host_values = {
        "NetworkMode": "none", "ReadonlyRootfs": True, "Privileged": False,
        "PidsLimit": resources["pids"], "Memory": resources["memory_bytes"],
        "MemorySwap": resources["memory_bytes"],
    }
    for key, expected in required_host_values.items():
        if host.get(key) != expected:
            raise PreflightError(f"Docker interpreted a different HostConfig.{key}")
    expected_nano_cpus = int(float(resources["cpus"]) * 1_000_000_000)
    if host.get("NanoCpus") != expected_nano_cpus:
        raise PreflightError("Docker interpreted a different CPU limit")
    if host.get("CapDrop") != ["ALL"]:
        raise PreflightError("Docker did not drop exactly all capabilities")
    if "no-new-privileges=true" not in (host.get("SecurityOpt") or []):
        raise PreflightError("Docker did not enable no-new-privileges")
    if host.get("Binds") not in (None, []) or host.get("Devices") not in (None, []):
        raise PreflightError("Docker inspection exposes a host bind or device")
    if host.get("LogConfig") != {
        "Type": "local",
        "Config": {
            "compress": "false",
            "max-file": "1",
            "max-size": str(DEFAULT_LOG_LIMIT_BYTES),
        },
    }:
        raise PreflightError("Docker logging limits differ from the reviewed projection")
    tmpfs = host.get("Tmpfs")
    if not isinstance(tmpfs, dict) or set(tmpfs) != {"/tmp"}:
        raise PreflightError("Docker child must have exactly one bounded temporary filesystem")
    tmpfs_options = tmpfs["/tmp"]
    if not all(token in tmpfs_options for token in ("noexec", "nosuid", "nodev", "size=")):
        raise PreflightError("Docker temporary filesystem lost a containment option")
    mount_by_destination = {
        mount.get("Destination"): mount
        for mount in mounts
        if isinstance(mount, dict) and isinstance(mount.get("Destination"), str)
    }
    if len(mounts) != 2 or set(mount_by_destination) != {"/foundation", "/output"}:
        raise PreflightError("Docker child gained an undeclared mount")
    input_mount = mount_by_destination["/foundation"]
    output_mount = mount_by_destination["/output"]
    if not (
        input_mount.get("Type") == "volume"
        and input_mount.get("Name") == input_volume_name
        and input_mount.get("RW") is False
    ):
        raise PreflightError("Docker input mount is not the declared read-only volume")
    if not (
        output_mount.get("Type") == "volume"
        and output_mount.get("Name") == volume_name
        and output_mount.get("RW") is True
    ):
        raise PreflightError("Docker output mount differs from the isolated named volume")
    if item.get("Name") not in {container_name, f"/{container_name}"}:
        raise PreflightError("Docker inspected a different deterministic container")


def _normal_tar_path(name: str) -> str | None:
    while name.startswith("./"):
        name = name[2:]
    name = name.rstrip("/")
    if not name or name == ".":
        return None
    return _safe_relative_path(name, "output archive path")


def extract_validated_output_tar(
    archive_path: Path,
    destination: Path,
    contract: Mapping[str, Any],
) -> list[dict[str, Any]]:
    """Validate an untrusted Docker archive before materialising regular files."""
    _validate_output_contract(contract)
    destination.mkdir(mode=0o700, parents=False, exist_ok=False)
    files: list[tuple[str, tarfile.TarInfo]] = []
    directories: set[str] = set()
    seen: set[str] = set()
    total = 0
    try:
        archive = tarfile.open(archive_path, mode="r:*")
    except (tarfile.TarError, OSError) as exc:
        raise OutputViolation(f"output archive is invalid: {exc}") from exc
    with archive:
        for member in archive:
            path = _normal_tar_path(member.name)
            if path is None:
                continue
            if path in seen:
                raise OutputViolation(f"duplicate output archive path: {path}")
            seen.add(path)
            if member.isdir():
                directories.add(path)
                continue
            sparse = bool(getattr(member, "sparse", None)) or any(
                key.startswith("GNU.sparse") for key in member.pax_headers
            )
            if not member.isfile() or member.islnk() or member.issym() or sparse:
                raise OutputViolation(f"output is not one nonsparse regular file: {path}")
            if member.size > contract["max_file_bytes"]:
                raise OutputViolation(f"output exceeds max_file_bytes: {path}")
            total += member.size
            if total > contract["max_total_bytes"]:
                raise OutputViolation("output exceeds max_total_bytes")
            files.append((path, member))
        if len(files) > contract["max_files"]:
            raise OutputViolation("output exceeds max_files")
        file_paths = {path for path, _member in files}
        required = set(contract["required_paths"])
        missing = sorted(required - file_paths)
        if missing:
            raise OutputViolation(f"required output paths are absent: {missing}")
        if not contract["allow_extra"]:
            extra = sorted(file_paths - required)
            if extra:
                raise OutputViolation(f"undeclared output paths are present: {extra}")
            implicit_directories = {
                parent.as_posix()
                for file_path in file_paths
                for parent in PurePosixPath(file_path).parents
                if parent.as_posix() != "."
            }
            orphan_directories = sorted(directories - implicit_directories)
            if orphan_directories:
                raise OutputViolation(
                    f"undeclared empty output directories are present: {orphan_directories}"
                )

        inventory: list[dict[str, Any]] = []
        for path, member in sorted(files):
            source = archive.extractfile(member)
            if source is None:
                raise OutputViolation(f"cannot read regular output: {path}")
            target = destination / path
            target.parent.mkdir(mode=0o755, parents=True, exist_ok=True)
            descriptor = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
            digest = hashlib.sha256()
            copied = 0
            try:
                with os.fdopen(descriptor, "wb", closefd=False) as output:
                    while True:
                        chunk = source.read(1024 * 1024)
                        if not chunk:
                            break
                        copied += len(chunk)
                        if copied > member.size:
                            raise OutputViolation(f"archive expanded beyond declared size: {path}")
                        digest.update(chunk)
                        output.write(chunk)
                    output.flush()
                    os.fsync(output.fileno())
            finally:
                os.close(descriptor)
                source.close()
            if copied != member.size:
                raise OutputViolation(f"archive output was truncated: {path}")
            os.chmod(target, 0o444)
            metadata = target.stat(follow_symlinks=False)
            if metadata.st_nlink != 1 or not stat.S_ISREG(metadata.st_mode):
                raise OutputViolation(f"materialized output is aliased or special: {path}")
            if metadata.st_size and metadata.st_blocks * 512 < metadata.st_size:
                raise OutputViolation(f"materialized output is sparse: {path}")
            inventory.append({
                "path": path, "bytes": copied, "sha256": digest.hexdigest(), "mode": "0444",
            })
    return inventory


def seal_tree(root: Path) -> None:
    for directory, directories, files in os.walk(root, topdown=False, followlinks=False):
        base = Path(directory)
        for name in files:
            path = base / name
            metadata = path.lstat()
            if not stat.S_ISREG(metadata.st_mode) or metadata.st_nlink != 1:
                raise ExecutorError(f"cannot seal non-regular or aliased run byte: {path}")
            os.chmod(path, 0o444, follow_symlinks=False)
        for name in directories:
            path = base / name
            if path.is_symlink():
                raise ExecutorError(f"cannot seal aliased run directory: {path}")
            os.chmod(path, 0o555)
    os.chmod(root, 0o555)


def _receipt_digest(receipt: Mapping[str, Any]) -> str:
    substance = {
        key: value for key, value in receipt.items()
        if key not in {"receipt_id", "receipt_sha256"}
    }
    return sha256_bytes(canonical_bytes(substance))


def finalize_receipt(receipt: dict[str, Any]) -> dict[str, Any]:
    digest = _receipt_digest(receipt)
    receipt["receipt_id"] = digest
    receipt["receipt_sha256"] = digest
    verify_receipt_shape(receipt)
    return receipt


def verify_receipt_shape(receipt: Mapping[str, Any]) -> None:
    if receipt.get("schema_version") != 1 or receipt.get("kind") != "living_mind_creditless_run":
        raise ExecutorError("run receipt has an unknown schema or kind")
    if receipt.get("credit") is not False:
        raise ExecutorError("run receipt attempts to grant scientific credit")
    digest = _receipt_digest(receipt)
    if receipt.get("receipt_id") != digest or receipt.get("receipt_sha256") != digest:
        raise ExecutorError("run receipt digest is invalid")
    if receipt.get("state") not in {"complete", "failed"}:
        raise ExecutorError("run receipt state is invalid")
    if not isinstance(receipt.get("output_inventory"), list):
        raise ExecutorError("run receipt lacks an output inventory")


def verify_receipt_request_binding(
    receipt: Mapping[str, Any], request: Mapping[str, Any]
) -> None:
    """Bind a self-consistent receipt to this exact verified request."""
    expected_command = {
        "id": request["command"]["id"],
        "command_record_sha256": request["command"]["command_record_sha256"],
        "image_digest": request["command"]["image_digest"],
        "argv": request["command"]["argv"],
    }
    expected = {
        "request_id": request["request_id"],
        "request_sha256": request["request_sha256"],
        "idempotency_key": request["idempotency_key"],
        "authority": request["authority"],
        "identity": request["identity"],
        "command": expected_command,
    }
    for key, value in expected.items():
        if receipt.get(key) != value:
            raise ExecutorError(
                "idempotency key was reused for a different request "
                f"(stored receipt field {key})"
            )


def _write_new(path: Path, data: bytes, mode: int = 0o444) -> None:
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    descriptor = os.open(path, flags, mode)
    try:
        with os.fdopen(descriptor, "wb", closefd=False) as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(descriptor)
    os.chmod(path, mode)


def _atomic_journal(path: Path, value: Mapping[str, Any]) -> None:
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    _write_new(temporary, canonical_bytes(value), 0o600)
    os.replace(temporary, path)
    with contextlib.suppress(OSError):
        descriptor = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


class DockerCLI:
    def __init__(self, binary: Path):
        self.binary = binary

    def run(
        self, arguments: Sequence[str], *, check: bool = True,
        stdout: int | BinaryIO = subprocess.PIPE, stderr: int | BinaryIO = subprocess.PIPE,
    ) -> subprocess.CompletedProcess[bytes]:
        completed = subprocess.run(
            [str(self.binary), *arguments], stdin=subprocess.DEVNULL,
            stdout=stdout, stderr=stderr, check=False,
        )
        if check and completed.returncode != 0:
            error = completed.stderr.decode("utf-8", "replace") if isinstance(completed.stderr, bytes) else ""
            raise ExecutorError(f"docker {' '.join(arguments[:3])} failed: {error.strip()}")
        return completed

    def run_input(
        self, arguments: Sequence[str], input_bytes: bytes
    ) -> subprocess.CompletedProcess[bytes]:
        completed = subprocess.run(
            [str(self.binary), *arguments], input=input_bytes,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        if completed.returncode != 0:
            raise ExecutorError(
                f"docker {' '.join(arguments[:3])} failed: "
                f"{completed.stderr.decode('utf-8', 'replace').strip()}"
            )
        return completed

    def popen(
        self, arguments: Sequence[str], *, stdout: BinaryIO,
        stderr: BinaryIO | int,
    ) -> subprocess.Popen[bytes]:
        return subprocess.Popen(
            [str(self.binary), *arguments], stdin=subprocess.DEVNULL,
            stdout=stdout, stderr=stderr,
        )


def verify_trusted_executable(path: Path, expected_sha256: str, label: str) -> None:
    _sha256(expected_sha256, f"{label} digest")
    if (
        not path.is_absolute() or path.is_symlink() or path.resolve() != path
        or not path.is_file() or not os.access(path, os.X_OK)
    ):
        raise PreflightError(f"{label} must be one absolute canonical executable")
    if sha256_bytes(path.read_bytes()) != expected_sha256:
        raise PreflightError(f"{label} digest drifted")


def verify_docker_binary(path: Path, expected_sha256: str) -> None:
    verify_trusted_executable(path, expected_sha256, "Docker binary")


class TrustedExecutor:
    """One trusted supervisor instance rooted in coordinator-owned storage."""

    def __init__(
        self, *, foundation_root: Path, storage_root: Path, docker_binary: Path,
        docker_sha256: str, git_binary: Path, git_sha256: str,
        expected_context_sha256: str,
    ):
        self.foundation_root = Path(foundation_root)
        self.storage_root = Path(storage_root)
        self.docker_binary = Path(docker_binary)
        self.docker_sha256 = docker_sha256
        self.git_binary = Path(git_binary)
        self.git_sha256 = git_sha256
        self.expected_context_sha256 = expected_context_sha256
        self.docker = DockerCLI(self.docker_binary)

    def _preflight_storage(self) -> None:
        if (
            not self.storage_root.is_absolute() or self.storage_root.is_symlink()
            or not self.storage_root.is_dir() or self.storage_root.resolve() != self.storage_root
        ):
            raise PreflightError("run storage must be one existing canonical directory")
        metadata = self.storage_root.stat()
        if metadata.st_uid != os.getuid() or stat.S_IMODE(metadata.st_mode) & 0o077:
            raise PreflightError("run storage must be current-user-owned and private")

    def _resource_exists(self, kind: str, name: str) -> bool:
        if kind not in {"container", "volume"}:
            raise ExecutorError(f"unsupported Docker resource kind: {kind}")
        completed = self.docker.run([kind, "inspect", name], check=False)
        if completed.returncode == 0:
            return True
        output = b"".join(
            value for value in (completed.stdout, completed.stderr)
            if isinstance(value, bytes)
        ).decode("utf-8", "replace")
        missing_marker = f"no such {kind}"
        if (
            completed.returncode == 1
            and missing_marker in output.lower()
            and name in output
        ):
            return False
        raise ExecutorError(
            f"Docker {kind} inspection failed without a positive absence proof: "
            f"exit={completed.returncode} output={output[:2048].strip()!r}"
        )

    def _container_state(self, name: str) -> str | None:
        completed = self.docker.run(
            ["container", "inspect", "--format", "{{.State.Status}}", name], check=False,
        )
        if completed.returncode == 0:
            return completed.stdout.decode("utf-8", "replace").strip()
        output = b"".join(
            value for value in (completed.stdout, completed.stderr)
            if isinstance(value, bytes)
        ).decode("utf-8", "replace")
        if (
            completed.returncode == 1
            and "no such container" in output.lower()
            and name in output
        ):
            return None
        raise ExecutorError(
            "Docker container-state inspection failed without a positive absence "
            f"proof: exit={completed.returncode} output={output[:2048].strip()!r}"
        )

    def _child_terminal_result(self, name: str) -> int:
        """Prove the child started and reached Docker's terminal exited state."""
        completed = self.docker.run([
            "container", "inspect", "--format",
            "{{.State.Status}}\t{{.State.StartedAt}}\t{{.State.ExitCode}}",
            name,
        ], check=False)
        if completed.returncode != 0:
            output = b"".join(
                value for value in (completed.stdout, completed.stderr)
                if isinstance(value, bytes)
            ).decode("utf-8", "replace")
            raise ExecutorError(
                "Docker could not prove the child terminal state: "
                f"exit={completed.returncode} output={output[:2048].strip()!r}"
            )
        try:
            rendered = completed.stdout.decode("utf-8").rstrip("\r\n")
        except UnicodeDecodeError as exc:
            raise ExecutorError("Docker child terminal state was not UTF-8") from exc
        fields = rendered.split("\t")
        if len(fields) != 3:
            raise ExecutorError("Docker child terminal state had an ambiguous shape")
        status, started_at, exit_text = fields
        if status != "exited":
            raise ExecutorError(
                f"Docker child did not reach the exact exited state: {status!r}"
            )
        if not started_at or started_at.startswith("0001-01-01T00:00:00"):
            raise ExecutorError("Docker could not prove that the child ever started")
        try:
            exit_status = int(exit_text)
        except ValueError as exc:
            raise ExecutorError("Docker child exit status was malformed") from exc
        if not 0 <= exit_status <= 255:
            raise ExecutorError("Docker child exit status was outside the byte range")
        return exit_status

    def _verify_tmpfs_volume(
        self,
        request: Mapping[str, Any],
        name: str,
        *,
        input_volume: bool,
    ) -> None:
        """Reject idempotent-create substitution with a non-tmpfs volume."""
        completed = self.docker.run(["volume", "inspect", name], check=False)
        if completed.returncode != 0:
            raise PreflightError(f"Docker could not inspect newly created volume {name}")
        try:
            inspected = json.loads(
                completed.stdout.decode("utf-8"),
                object_pairs_hook=_reject_duplicate_pairs,
                parse_constant=_reject_nonfinite,
            )
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise PreflightError("Docker returned invalid volume inspection JSON") from exc
        if not isinstance(inspected, list) or len(inspected) != 1:
            raise PreflightError("Docker volume inspection had an ambiguous shape")
        record = inspected[0]
        if not isinstance(record, dict):
            raise PreflightError("Docker volume inspection record is not an object")
        if input_volume:
            payload_bytes = sum(
                binding["bytes"] for binding in request["command"]["input_bindings"]
            )
            size = max(16 * 1024 * 1024, payload_bytes * 4 + 1024 * 1024)
            option_text = f"size={size},uid=0,gid=0,mode=0755"
        else:
            size = request["command"]["output_contract"]["max_total_bytes"]
            option_text = f"size={size},uid=65532,gid=65532,mode=0700"
        expected_options = {
            "type": "tmpfs",
            "device": "tmpfs",
            "o": option_text,
        }
        if (
            record.get("Name") != name
            or record.get("Driver") != "local"
            or record.get("Options") != expected_options
        ):
            raise PreflightError(
                "newly created volume differs from the exact tmpfs/owner contract"
            )

    def _cleanup(
        self, container: str, volume: str, input_volume: str, collector: str,
        keeper: str,
    ) -> dict[str, Any]:
        result = {
            "attempted": True,
            "container_removed": False,
            "collector_removed": False,
            "keeper_removed": False,
            "volume_removed": False,
            "input_volume_removed": False,
            "errors": [],
        }

        def remove(kind: str, name: str, result_key: str, label: str) -> None:
            try:
                present = self._resource_exists(kind, name)
            except ExecutorError as exc:
                result["errors"].append(f"{label} inspection failed: {exc}")
                return
            if not present:
                result[result_key] = True
                return
            completed = self.docker.run(
                [kind, "rm", "--force", name], check=False
            )
            if completed.returncode:
                rendered = b"".join(
                    value for value in (completed.stdout, completed.stderr)
                    if isinstance(value, bytes)
                ).decode("utf-8", "replace")
                result["errors"].append(
                    f"{label} removal failed: exit={completed.returncode} "
                    f"output={rendered[:2048].strip()!r}"
                )
                return
            try:
                still_present = self._resource_exists(kind, name)
            except ExecutorError as exc:
                result["errors"].append(
                    f"{label} post-removal inspection failed: {exc}"
                )
                return
            result[result_key] = not still_present
            if still_present:
                result["errors"].append(
                    f"{label} remained present after Docker reported successful removal"
                )

        remove("container", container, "container_removed", "container")
        remove("container", collector, "collector_removed", "output helper")
        remove("container", keeper, "keeper_removed", "volume keeper")
        remove("volume", volume, "volume_removed", "output volume")
        remove("volume", input_volume, "input_volume_removed", "input volume")
        return result

    def _wait_attached(
        self, container: str, stdout_path: Path, stderr_path: Path,
        timeout_seconds: int, keeper: str,
    ) -> tuple[bool, bool, int]:
        captures: dict[str, dict[str, Any]] = {
            "stdout": {
                "observed_bytes": 0,
                "sha256": hashlib.sha256(),
                "retained": bytearray(),
                "truncated": False,
                "error": None,
            },
            "stderr": {
                "observed_bytes": 0,
                "sha256": hashlib.sha256(),
                "retained": bytearray(),
                "truncated": False,
                "error": None,
            },
        }

        def drain(stream: BinaryIO, capture: dict[str, Any]) -> None:
            try:
                while True:
                    chunk = stream.read(64 * 1024)
                    if not chunk:
                        break
                    capture["observed_bytes"] += len(chunk)
                    capture["sha256"].update(chunk)
                    remaining = max(
                        0, DEFAULT_LOG_LIMIT_BYTES - len(capture["retained"])
                    )
                    if remaining:
                        capture["retained"].extend(chunk[:remaining])
                    if len(chunk) > remaining:
                        capture["truncated"] = True
            except BaseException as exc:
                capture["error"] = f"{type(exc).__name__}: {exc}"

        process = self.docker.popen(
            ["start", "--attach", container],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        threads: list[threading.Thread] = []
        started_threads: list[threading.Thread] = []
        timed_out = False
        flooded = False
        operation_error: BaseException | None = None
        try:
            if process.stdout is None or process.stderr is None:
                raise ExecutorError("Docker attach lacks bounded stdout/stderr pipes")
            threads = [
                threading.Thread(
                    target=drain,
                    args=(process.stdout, captures["stdout"]),
                    name="foundation-lm-child-stdout",
                    daemon=True,
                ),
                threading.Thread(
                    target=drain,
                    args=(process.stderr, captures["stderr"]),
                    name="foundation-lm-child-stderr",
                    daemon=True,
                ),
            ]
            for thread in threads:
                thread.start()
                started_threads.append(thread)
            deadline = time.monotonic() + timeout_seconds
            next_keeper_check = 0.0
            while process.poll() is None:
                now = time.monotonic()
                if now >= next_keeper_check:
                    if self._container_state(keeper) != "running":
                        raise ExecutorError(
                            "volume keeper stopped while the child was running"
                        )
                    next_keeper_check = now + 1.0
                if now >= deadline:
                    timed_out = True
                    self.docker.run(["container", "kill", container], check=False)
                    break
                if any(
                    capture["observed_bytes"] > DEFAULT_LOG_LIMIT_BYTES
                    for capture in captures.values()
                ):
                    flooded = True
                    self.docker.run(["container", "kill", container], check=False)
                    break
                if any(capture["error"] for capture in captures.values()):
                    raise ExecutorError("bounded child-log capture failed")
                time.sleep(0.05)
        except BaseException as exc:
            operation_error = exc
            self.docker.run(["container", "kill", container], check=False)
        finally:
            if process.poll() is None:
                process.kill()
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=10)
            for index, stream in enumerate((process.stdout, process.stderr)):
                thread = threads[index] if index < len(threads) else None
                if thread is not None and thread in started_threads:
                    thread.join(timeout=10)
                    if thread.is_alive() and stream is not None:
                        stream.close()
                        thread.join(timeout=10)
                elif stream is not None:
                    stream.close()
            flooded = flooded or any(
                capture["truncated"]
                or capture["observed_bytes"] > DEFAULT_LOG_LIMIT_BYTES
                for capture in captures.values()
            )

        persistence_errors: list[str] = []
        for label, path in (("stdout", stdout_path), ("stderr", stderr_path)):
            capture = captures[label]
            try:
                _write_new(path, bytes(capture["retained"]), 0o600)
                _atomic_journal(path.with_name(f"{path.name}.json"), {
                    "schema_version": 1,
                    "observed_bytes": capture["observed_bytes"],
                    "full_sha256": capture["sha256"].hexdigest(),
                    "truncated": capture["truncated"],
                    "capture_error": capture["error"],
                })
            except BaseException as exc:
                persistence_errors.append(f"{label}: {type(exc).__name__}: {exc}")
        if operation_error is not None or persistence_errors:
            details = []
            if operation_error is not None:
                details.append(
                    f"{type(operation_error).__name__}: {operation_error}"
                )
            details.extend(persistence_errors)
            raise LogCollectionError(
                "bounded child-log collection failed: " + "; ".join(details),
                flooded=flooded,
            ) from operation_error
        if self._container_state(keeper) != "running":
            raise ExecutorError("volume keeper stopped before child collection")
        exit_status = self._child_terminal_result(container)
        if (
            not timed_out
            and not flooded
            and process.returncode != exit_status
        ):
            raise ExecutorError(
                "Docker attach status disagreed with the proven child exit status: "
                f"attach={process.returncode} child={exit_status}"
            )
        return timed_out, flooded, exit_status

    def _copy_output_archive(
        self, volume: str, collector: str, keeper: str, path: Path, max_bytes: int
    ) -> None:
        archive_argv = build_input_helper_argv(
            self.docker_binary, collector, volume, mode="archive", target="/output",
        )
        helper_stderr_path = path.with_name("output-helper.stderr")
        helper_stderr_meta_path = path.with_name("output-helper.stderr.json")
        archive_limit = max_bytes + 16 * 1024 * 1024
        capture: dict[str, Any] = {
            "bytes": 0,
            "sha256": hashlib.sha256(),
            "truncated": False,
            "error": None,
        }
        archive_capture: dict[str, Any] = {
            "bytes": 0,
            "sha256": hashlib.sha256(),
            "truncated": False,
            "error": None,
        }

        def drain_helper_stderr(stream: BinaryIO) -> None:
            try:
                with helper_stderr_path.open("xb") as diagnostic:
                    while True:
                        chunk = stream.read(64 * 1024)
                        if not chunk:
                            break
                        capture["bytes"] += len(chunk)
                        capture["sha256"].update(chunk)
                        remaining = max(0, HELPER_LOG_LIMIT_BYTES - diagnostic.tell())
                        if remaining:
                            diagnostic.write(chunk[:remaining])
                        if len(chunk) > remaining:
                            capture["truncated"] = True
                    diagnostic.flush()
                    os.fsync(diagnostic.fileno())
            except BaseException as exc:
                capture["error"] = f"{type(exc).__name__}: {exc}"

        def drain_archive(stream: BinaryIO) -> None:
            try:
                with path.open("xb") as output:
                    while True:
                        chunk = stream.read(64 * 1024)
                        if not chunk:
                            break
                        archive_capture["bytes"] += len(chunk)
                        archive_capture["sha256"].update(chunk)
                        remaining = max(0, archive_limit + 1 - output.tell())
                        if remaining:
                            output.write(chunk[:remaining])
                        if len(chunk) > remaining:
                            archive_capture["truncated"] = True
                    output.flush()
                    os.fsync(output.fileno())
            except BaseException as exc:
                archive_capture["error"] = f"{type(exc).__name__}: {exc}"

        collection_error: BaseException | None = None
        readers: list[threading.Thread] = []
        started_readers: list[threading.Thread] = []
        process: subprocess.Popen[bytes] | None = None
        try:
            process = self.docker.popen(
                archive_argv[1:],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            try:
                if process.stdout is None or process.stderr is None:
                    raise OutputViolation(
                        "Docker output helper lacks bounded stdout/stderr pipes"
                    )
                readers = [
                    threading.Thread(
                        target=drain_archive,
                        args=(process.stdout,),
                        name="foundation-lm-output-helper-archive",
                        daemon=True,
                    ),
                    threading.Thread(
                        target=drain_helper_stderr,
                        args=(process.stderr,),
                        name="foundation-lm-output-helper-stderr",
                        daemon=True,
                    ),
                ]
                for reader in readers:
                    reader.start()
                    started_readers.append(reader)
                deadline = time.monotonic() + 120
                while process.poll() is None:
                    if (
                        archive_capture["bytes"] > archive_limit
                        or archive_capture["truncated"]
                    ):
                        process.kill()
                        raise OutputViolation(
                            "Docker output archive exceeds its declared byte budget"
                        )
                    if capture["bytes"] > HELPER_LOG_LIMIT_BYTES:
                        process.kill()
                        raise OutputViolation(
                            "Docker output helper exceeded its stderr byte limit"
                        )
                    if capture["error"] or archive_capture["error"]:
                        process.kill()
                        raise OutputViolation("Docker output helper capture failed")
                    if self._container_state(keeper) != "running":
                        process.kill()
                        raise OutputViolation(
                            "volume keeper stopped during output collection"
                        )
                    if time.monotonic() > deadline:
                        process.kill()
                        raise OutputViolation(
                            "Docker output archive collection timed out"
                        )
                    time.sleep(0.05)
            finally:
                if process.poll() is None:
                    process.kill()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=10)
                for index, stream in enumerate((process.stdout, process.stderr)):
                    reader = readers[index] if index < len(readers) else None
                    if reader is not None and reader in started_readers:
                        reader.join(timeout=10)
                        if reader.is_alive() and stream is not None:
                            stream.close()
                            reader.join(timeout=10)
                    elif stream is not None:
                        stream.close()
        except BaseException as exc:
            collection_error = exc
        metadata = {
            "schema_version": 1,
            "observed_bytes": capture["bytes"],
            "full_sha256": capture["sha256"].hexdigest(),
            "truncated": capture["truncated"],
            "capture_error": capture["error"],
        }
        try:
            _atomic_journal(helper_stderr_meta_path, metadata)
        except BaseException as exc:
            helper_stderr_meta_path.with_name(
                f".{helper_stderr_meta_path.name}.{os.getpid()}.tmp"
            ).unlink(missing_ok=True)
            suffix = f"metadata {type(exc).__name__}: {exc}"
            capture["error"] = (
                f"{capture['error']}; {suffix}" if capture["error"] else suffix
            )
        if collection_error is not None:
            raise collection_error
        assert process is not None
        if any(reader.is_alive() for reader in readers):
            raise OutputViolation("Docker output helper pipe reader did not terminate")
        if capture["error"] or archive_capture["error"]:
            raise OutputViolation(
                "Docker output helper capture failed: "
                f"archive={archive_capture['error']!r} stderr={capture['error']!r}"
            )
        if self._container_state(keeper) != "running":
            raise OutputViolation("volume keeper stopped before output collection completed")
        if (
            archive_capture["bytes"] > archive_limit
            or archive_capture["truncated"]
            or path.stat().st_size > archive_limit
        ):
            raise OutputViolation("Docker output archive exceeds its declared byte budget")
        if capture["bytes"] > HELPER_LOG_LIMIT_BYTES or capture["truncated"]:
            raise OutputViolation("Docker output helper exceeded its stderr byte limit")
        helper_error = _read_bounded_file(
            helper_stderr_path, HELPER_LOG_LIMIT_BYTES, "output-helper stderr"
        )
        if process.returncode != 0:
            rendered = helper_error[:2048].decode("utf-8", "replace").strip()
            raise OutputViolation(
                "Docker could not archive the isolated output volume; "
                f"stderr_sha256={capture['sha256'].hexdigest()} "
                f"stderr_bytes={capture['bytes']} stderr={rendered!r}"
            )
        if helper_error:
            raise OutputViolation(
                "Docker output helper emitted unexpected stderr; "
                f"stderr_sha256={capture['sha256'].hexdigest()} "
                f"stderr_bytes={capture['bytes']}"
            )
        removed = self.docker.run(
            ["container", "rm", collector], check=False,
        )
        if removed.returncode != 0:
            raise OutputViolation("output archive helper could not be removed")
        helper_stderr_path.unlink()
        helper_stderr_meta_path.unlink()

    def _new_receipt(
        self, request: Mapping[str, Any], *, started_at: str, ended_at: str,
        state: str, exit_status: int | None, timed_out: bool, flooded: bool,
        stdout_path: Path, stderr_path: Path, output_inventory: list[dict[str, Any]],
        cleanup: Mapping[str, Any], error: str | None, recovered: bool,
        create_argv: Sequence[str],
    ) -> dict[str, Any]:
        stdout_bytes = (
            _read_bounded_file(stdout_path, DEFAULT_LOG_LIMIT_BYTES, "child stdout")
            if stdout_path.exists()
            else b""
        )
        stderr_bytes = (
            _read_bounded_file(stderr_path, DEFAULT_LOG_LIMIT_BYTES, "child stderr")
            if stderr_path.exists()
            else b""
        )

        def child_log_descriptor(path: Path, retained: bytes) -> dict[str, Any]:
            metadata_path = path.with_name(f"{path.name}.json")
            metadata: dict[str, Any] = {
                "schema_version": 1,
                "observed_bytes": len(retained),
                "full_sha256": sha256_bytes(retained),
                "truncated": False,
                "capture_error": (
                    "child-log metadata absent; full observation is unverified"
                    if path.exists() and not metadata_path.exists()
                    else None
                ),
            }
            if metadata_path.exists():
                try:
                    if metadata_path.stat().st_size > 64 * 1024:
                        raise ExecutorError("child-log metadata exceeds 65536 bytes")
                    candidate = strict_json(
                        metadata_path.read_bytes(), "child-log metadata"
                    )
                    if not isinstance(candidate, dict) or set(candidate) != {
                        "schema_version", "observed_bytes", "full_sha256",
                        "truncated", "capture_error",
                    }:
                        raise ExecutorError("child-log metadata keys drifted")
                    if (
                        candidate.get("schema_version") != 1
                        or isinstance(candidate.get("observed_bytes"), bool)
                        or not isinstance(candidate.get("observed_bytes"), int)
                        or candidate["observed_bytes"] < len(retained)
                        or not isinstance(candidate.get("full_sha256"), str)
                        or not SHA256_RE.fullmatch(candidate["full_sha256"])
                        or not isinstance(candidate.get("truncated"), bool)
                        or not (
                            candidate.get("capture_error") is None
                            or isinstance(candidate.get("capture_error"), str)
                        )
                    ):
                        raise ExecutorError("child-log metadata values are invalid")
                    if not candidate["truncated"] and (
                        candidate["observed_bytes"] != len(retained)
                        or candidate["full_sha256"] != sha256_bytes(retained)
                    ):
                        raise ExecutorError(
                            "complete child-log metadata differs from retained bytes"
                        )
                    if candidate["truncated"] and (
                        candidate["observed_bytes"] <= len(retained)
                        or len(retained) != DEFAULT_LOG_LIMIT_BYTES
                    ):
                        raise ExecutorError(
                            "truncated child-log metadata is internally inconsistent"
                        )
                    metadata = candidate
                except (ExecutorError, OSError, KeyError, TypeError, ValueError) as exc:
                    metadata["capture_error"] = (
                        "child-log metadata unavailable: "
                        f"{type(exc).__name__}: {exc}"
                    )
            return {
                "path": path.name,
                "bytes": len(retained),
                "sha256": sha256_bytes(retained),
                "observed_bytes": metadata["observed_bytes"],
                "full_sha256": metadata["full_sha256"],
                "truncated": metadata["truncated"],
                "capture_error": metadata["capture_error"],
            }

        stdout_descriptor = child_log_descriptor(stdout_path, stdout_bytes)
        stderr_descriptor = child_log_descriptor(stderr_path, stderr_bytes)
        helper_stderr_path = stdout_path.with_name("output-helper.stderr")
        helper_stderr_meta_path = stdout_path.with_name("output-helper.stderr.json")
        helper_stderr_bytes = b""
        helper_metadata_error: str | None = None
        if helper_stderr_path.exists():
            try:
                with helper_stderr_path.open("rb") as stream:
                    helper_stderr_bytes = stream.read(HELPER_LOG_LIMIT_BYTES + 1)
                if len(helper_stderr_bytes) > HELPER_LOG_LIMIT_BYTES:
                    helper_stderr_bytes = helper_stderr_bytes[:HELPER_LOG_LIMIT_BYTES]
                    helper_metadata_error = "retained helper stderr exceeded its hard cap"
            except OSError as exc:
                helper_metadata_error = f"helper stderr unreadable: {exc}"
        helper_stderr_metadata: dict[str, Any] = {
            "schema_version": 1,
            "observed_bytes": len(helper_stderr_bytes),
            "full_sha256": sha256_bytes(helper_stderr_bytes),
            "truncated": False,
            "capture_error": (
                helper_metadata_error
                or (
                    "helper stderr metadata absent; full observation is unverified"
                    if helper_stderr_path.exists() and not helper_stderr_meta_path.exists()
                    else None
                )
            ),
        }
        if helper_stderr_meta_path.exists():
            try:
                if helper_stderr_meta_path.stat().st_size > 64 * 1024:
                    raise ExecutorError("helper stderr metadata exceeds 65536 bytes")
                candidate = strict_json(
                    helper_stderr_meta_path.read_bytes(),
                    "output helper stderr metadata",
                )
                if not isinstance(candidate, dict):
                    raise ExecutorError("helper stderr metadata is not an object")
                if set(candidate) != {
                    "schema_version", "observed_bytes", "full_sha256",
                    "truncated", "capture_error",
                }:
                    raise ExecutorError("helper stderr metadata keys drifted")
                if (
                    candidate.get("schema_version") != 1
                    or isinstance(candidate.get("observed_bytes"), bool)
                    or not isinstance(candidate.get("observed_bytes"), int)
                    or candidate["observed_bytes"] < 0
                    or not isinstance(candidate.get("full_sha256"), str)
                    or not SHA256_RE.fullmatch(candidate["full_sha256"])
                    or not isinstance(candidate.get("truncated"), bool)
                    or not (
                        candidate.get("capture_error") is None
                        or isinstance(candidate.get("capture_error"), str)
                    )
                ):
                    raise ExecutorError("helper stderr metadata values are invalid")
                retained_sha256 = sha256_bytes(helper_stderr_bytes)
                if candidate["observed_bytes"] < len(helper_stderr_bytes):
                    raise ExecutorError(
                        "helper stderr metadata reports fewer bytes than were retained"
                    )
                if not candidate["truncated"] and (
                    candidate["observed_bytes"] != len(helper_stderr_bytes)
                    or candidate["full_sha256"] != retained_sha256
                ):
                    raise ExecutorError(
                        "complete helper stderr metadata differs from retained bytes"
                    )
                if candidate["truncated"] and (
                    candidate["observed_bytes"] <= len(helper_stderr_bytes)
                    or len(helper_stderr_bytes) != HELPER_LOG_LIMIT_BYTES
                ):
                    raise ExecutorError(
                        "truncated helper stderr metadata is internally inconsistent"
                    )
                helper_stderr_metadata = candidate
            except (ExecutorError, OSError, KeyError, TypeError, ValueError) as exc:
                helper_stderr_metadata["capture_error"] = (
                    f"helper stderr metadata unavailable: {type(exc).__name__}: {exc}"
                )
        receipt = {
            "schema_version": 1, "kind": "living_mind_creditless_run",
            "receipt_id": "", "receipt_sha256": "",
            "request_id": request["request_id"],
            "request_sha256": request["request_sha256"],
            "idempotency_key": request["idempotency_key"],
            "authority": request["authority"], "identity": request["identity"],
            "command": {
                "id": request["command"]["id"],
                "command_record_sha256": request["command"]["command_record_sha256"],
                "image_digest": request["command"]["image_digest"],
                "argv": request["command"]["argv"],
            },
            "containment": {
                "backend": "docker_desktop_v1", "network": "none",
                "read_only_root": True, "non_root_user": NON_ROOT_USER,
                "capabilities_dropped": "ALL", "no_new_privileges": True,
                "host_bind_mounts": 0, "docker_socket": False, "devices": [],
                "input_volume_read_only": True, "output_volume": True,
                "tmpfs_keeper": True, "tmpfs_noexec": True,
                "input_helper_image_id": INPUT_HELPER_IMAGE_ID,
                "docker_binary": str(self.docker_binary),
                "docker_binary_sha256": self.docker_sha256,
                "git_binary": str(self.git_binary),
                "git_binary_sha256": self.git_sha256,
                "create_argv_sha256": sha256_bytes(canonical_bytes(list(create_argv))),
            },
            "started_at": started_at, "ended_at": ended_at,
            "state": state, "exit_status": exit_status, "timed_out": timed_out,
            "output_flooded": flooded, "recovered": recovered,
            "stdout": stdout_descriptor,
            "stderr": stderr_descriptor,
            "output_helper_stderr": {
                "path": "output-helper.stderr",
                "present": helper_stderr_path.exists(),
                "bytes": len(helper_stderr_bytes),
                "sha256": sha256_bytes(helper_stderr_bytes),
                "observed_bytes": helper_stderr_metadata["observed_bytes"],
                "full_sha256": helper_stderr_metadata["full_sha256"],
                "truncated": helper_stderr_metadata["truncated"],
                "capture_error": helper_stderr_metadata["capture_error"],
            },
            "output_inventory": output_inventory, "cleanup": dict(cleanup),
            "error": error, "credit": False,
        }
        return finalize_receipt(receipt)

    def execute(self, request_bytes: bytes) -> dict[str, Any]:
        self._preflight_storage()
        verify_docker_binary(self.docker_binary, self.docker_sha256)
        verify_trusted_executable(self.git_binary, self.git_sha256, "Git binary")
        request = verify_request(
            self.foundation_root, request_bytes,
            expected_context_sha256=self.expected_context_sha256,
            git_binary=self.git_binary,
        )
        container, volume = deterministic_resource_names(request)
        input_volume, collector, keeper = deterministic_input_resource_names(request)
        run_key = sha256_bytes(request["idempotency_key"].encode("utf-8"))
        run_dir = self.storage_root / run_key
        locks = self.storage_root / ".locks"
        locks.mkdir(mode=0o700, exist_ok=True)
        lock_path = locks / f"{run_key}.lock"
        descriptor = os.open(lock_path, os.O_RDWR | os.O_CREAT, 0o600)
        try:
            try:
                fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise ExecutorError("the idempotent execution is already owned") from exc
            receipt_path = run_dir / "receipt.json"
            if receipt_path.is_file():
                receipt = strict_json(receipt_path.read_bytes(), "stored receipt")
                verify_receipt_shape(receipt)
                verify_receipt_request_binding(receipt, request)
                seal_tree(run_dir)
                return receipt

            if run_dir.exists():
                journal_path = run_dir / "journal.json"
                if not journal_path.is_file():
                    raise ExecutorError("incomplete run directory lacks its operation journal")
                journal = strict_json(journal_path.read_bytes(), "operation journal")
                if journal.get("request_sha256") != request["request_sha256"]:
                    raise ExecutorError("idempotency key was reused for a different request")
                raise ExecutorError(
                    "interrupted execution requires explicit recover(); it will never consume the cohort twice"
                )

            if any((
                self._resource_exists("container", container),
                self._resource_exists("container", collector),
                self._resource_exists("container", keeper),
                self._resource_exists("volume", volume),
                self._resource_exists("volume", input_volume),
            )):
                raise PreflightError(
                    "deterministic Docker resources already exist without their operation journal"
                )

            journal_path = run_dir / "journal.json"
            journal = {
                "schema_version": 1, "request_sha256": request["request_sha256"],
                "container": container, "volume": volume,
                "input_volume": input_volume, "collector": collector,
                "keeper": keeper,
                "child_started": False,
                "state": "preparing", "updated_at": utc_now(),
            }
            created_run_dir = False
            try:
                run_dir.mkdir(mode=0o700)
                created_run_dir = True
                _write_new(run_dir / "request.json", request_bytes, 0o444)
                _atomic_journal(journal_path, journal)
            except BaseException:
                cleanup = self._cleanup(
                    container, volume, input_volume, collector, keeper
                )
                if created_run_dir and not cleanup["errors"]:
                    shutil.rmtree(run_dir, ignore_errors=False)
                raise

            stdout_path = run_dir / "stdout.bin"
            stderr_path = run_dir / "stderr.bin"
            output_dir = run_dir / "outputs"
            archive_path = run_dir / "output.tar"
            started_at = ""
            create_argv = build_docker_create_argv(
                self.docker_binary, request, container, volume, input_volume,
            )
            child_started = False
            try:
                image = self.docker.run([
                    "image", "inspect", "--format", "{{.Id}}",
                    request["command"]["image_digest"],
                ]).stdout.decode().strip()
                if image != request["command"]["image_digest"]:
                    raise PreflightError("local Docker image ID differs from the immutable digest")
                helper_image = self.docker.run([
                    "image", "inspect", "--format", "{{.Id}}",
                    INPUT_HELPER_IMAGE_ID,
                ]).stdout.decode().strip()
                if helper_image != INPUT_HELPER_IMAGE_ID:
                    raise PreflightError("local input-helper image differs from its frozen ID")
                self.docker.run(build_volume_create_argv(
                    self.docker_binary, request, volume,
                )[1:])
                self._verify_tmpfs_volume(
                    request, volume, input_volume=False
                )
                self.docker.run(build_input_volume_create_argv(
                    self.docker_binary, request, input_volume,
                )[1:])
                self._verify_tmpfs_volume(
                    request, input_volume, input_volume=True
                )
                keeper_argv = build_volume_keeper_argv(
                    self.docker_binary, keeper, input_volume, volume,
                )
                self.docker.run(keeper_argv[1:])
                if self._container_state(keeper) != "running":
                    raise PreflightError("volume keeper did not remain running")
                input_archive = build_input_archive(
                    self.foundation_root, request, git_binary=self.git_binary,
                )
                extract_argv = build_input_helper_argv(
                    self.docker_binary, collector, input_volume, mode="extract",
                )
                self.docker.run_input(extract_argv[1:], input_archive)
                removed = self.docker.run(
                    ["container", "rm", collector], check=False,
                )
                if removed.returncode != 0:
                    raise PreflightError("input extractor could not be removed")
                archive_argv = build_input_helper_argv(
                    self.docker_binary, collector, input_volume, mode="archive",
                )
                verified_archive = self.docker.run(archive_argv[1:]).stdout
                removed = self.docker.run(
                    ["container", "rm", collector], check=False,
                )
                if removed.returncode != 0:
                    raise PreflightError("input verifier could not be removed")
                verify_input_archive(verified_archive, request)
                if self._container_state(keeper) != "running":
                    raise PreflightError("volume keeper stopped during input preparation")
                self.docker.run(create_argv[1:])
                raw_inspection = self.docker.run(["container", "inspect", container]).stdout
                try:
                    inspection = json.loads(
                        raw_inspection.decode("utf-8"),
                        object_pairs_hook=_reject_duplicate_pairs,
                        parse_constant=_reject_nonfinite,
                    )
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    raise PreflightError(f"Docker returned invalid container inspection JSON: {exc}") from exc
                inspect_created_container(
                    inspection, request, container, volume, input_volume,
                )
                journal.update({"state": "child_created", "updated_at": utc_now()})
                _atomic_journal(journal_path, journal)

                started_at = utc_now()
                child_started = True
                journal.update({"state": "running", "child_started": True, "started_at": started_at, "updated_at": started_at})
                _atomic_journal(journal_path, journal)
                timed_out, flooded, exit_status = self._wait_attached(
                    container, stdout_path, stderr_path,
                    request["command"]["timeout_seconds"], keeper,
                )
                output_inventory: list[dict[str, Any]] = []
                error: str | None = None
                if not timed_out and not flooded:
                    try:
                        self._copy_output_archive(
                            volume, collector, keeper, archive_path,
                            request["command"]["output_contract"]["max_total_bytes"],
                        )
                        output_inventory = extract_validated_output_tar(
                            archive_path, output_dir, request["command"]["output_contract"],
                        )
                    except OutputViolation as exc:
                        error = str(exc)
                if timed_out:
                    error = "child exceeded its registered timeout"
                if flooded:
                    error = "child exceeded its stdout/stderr byte limit"
                if exit_status != 0 and error is None:
                    error = f"child exited with status {exit_status}"
                state = "complete" if error is None else "failed"
                ended_at = utc_now()
                expected_cleanup = {
                    "attempted": True, "container_removed": True,
                    "collector_removed": True, "keeper_removed": True,
                    "volume_removed": True,
                    "input_volume_removed": True, "errors": [],
                }
                provisional_error: str | None = None
                try:
                    provisional = self._new_receipt(
                        request, started_at=started_at, ended_at=ended_at, state=state,
                        exit_status=exit_status, timed_out=timed_out, flooded=flooded,
                        stdout_path=stdout_path, stderr_path=stderr_path,
                        output_inventory=output_inventory, cleanup=expected_cleanup,
                        error=error, recovered=False, create_argv=create_argv,
                    )
                    verify_receipt_shape(provisional)
                except BaseException as exc:
                    provisional_error = (
                        f"receipt construction failed before cleanup: "
                        f"{type(exc).__name__}: {exc}"
                    )
                finally:
                    cleanup = self._cleanup(
                        container, volume, input_volume, collector, keeper
                    )
                if provisional_error:
                    state = "failed"
                    error = (error + "; " if error else "") + provisional_error
                if cleanup["errors"]:
                    state = "failed"
                    error = (error + "; " if error else "") + "; ".join(cleanup["errors"])
                receipt = self._new_receipt(
                    request, started_at=started_at, ended_at=ended_at, state=state,
                    exit_status=exit_status, timed_out=timed_out, flooded=flooded,
                    stdout_path=stdout_path, stderr_path=stderr_path,
                    output_inventory=output_inventory, cleanup=cleanup,
                    error=error, recovered=False, create_argv=create_argv,
                )
                if cleanup["errors"]:
                    journal.update({
                        "state": "postlaunch_cleanup_failed",
                        "pending_receipt": receipt,
                        "cleanup": cleanup,
                        "updated_at": utc_now(),
                    })
                    _atomic_journal(journal_path, journal)
                    raise ExecutorError(
                        "post-launch cleanup requires explicit recover(): "
                        f"{cleanup['errors']}"
                    )
                _atomic_journal(receipt_path, receipt)
                journal.update({"state": "sealed", "receipt_sha256": receipt["receipt_sha256"], "updated_at": utc_now()})
                _atomic_journal(journal_path, journal)
                archive_path.unlink(missing_ok=True)
                seal_tree(run_dir)
                return receipt
            except BaseException as exc:
                if not child_started:
                    cleanup = self._cleanup(
                        container, volume, input_volume, collector, keeper
                    )
                    if not cleanup["errors"]:
                        # No child ran and positive absence was proved for all
                        # resources: leave no receipt and no false run fact.
                        shutil.rmtree(run_dir)
                        raise
                    journal.update({
                        "state": "prelaunch_cleanup_failed",
                        "cleanup": cleanup,
                        "error": f"{type(exc).__name__}: {exc}",
                        "updated_at": utc_now(),
                    })
                    _atomic_journal(journal_path, journal)
                    raise ExecutorError(
                        "pre-launch failure left custody resources requiring explicit "
                        f"recover(): {cleanup['errors']}"
                    ) from exc
                if journal.get("state") == "postlaunch_cleanup_failed":
                    raise
                # A post-launch failure is itself a durable run outcome.  Never
                # retry the cohort merely because the supervisor or Docker seam
                # failed while collecting it.
                with contextlib.suppress(BaseException):
                    if self._container_state(container) == "running":
                        self.docker.run(["container", "kill", container], check=False)
                stdout_path.touch(exist_ok=True)
                stderr_path.touch(exist_ok=True)
                archive_path.unlink(missing_ok=True)
                if output_dir.exists():
                    shutil.rmtree(output_dir)
                error = f"trusted supervisor failure after child launch: {type(exc).__name__}: {exc}"
                cleanup = self._cleanup(
                    container, volume, input_volume, collector, keeper
                )
                if cleanup["errors"]:
                    error += "; " + "; ".join(cleanup["errors"])
                receipt = self._new_receipt(
                    request, started_at=started_at or utc_now(), ended_at=utc_now(),
                    state="failed", exit_status=None, timed_out=False,
                    flooded=(exc.flooded if isinstance(exc, LogCollectionError) else False),
                    stdout_path=stdout_path, stderr_path=stderr_path,
                    output_inventory=[], cleanup=cleanup, error=error,
                    recovered=False, create_argv=create_argv,
                )
                if cleanup["errors"]:
                    journal.update({
                        "state": "postlaunch_cleanup_failed",
                        "pending_receipt": receipt,
                        "cleanup": cleanup,
                        "updated_at": utc_now(),
                    })
                    _atomic_journal(journal_path, journal)
                    raise ExecutorError(
                        "post-launch cleanup requires explicit recover(): "
                        f"{cleanup['errors']}"
                    ) from exc
                _atomic_journal(receipt_path, receipt)
                seal_tree(run_dir)
                return receipt
        finally:
            fcntl.flock(descriptor, fcntl.LOCK_UN)
            os.close(descriptor)

    def recover(self, request_bytes: bytes) -> dict[str, Any]:
        """Acquire the same idempotency fence as execute before recovery."""
        self._preflight_storage()
        request = validate_request_shape(strict_json(request_bytes, "run request"))
        run_key = sha256_bytes(request["idempotency_key"].encode("utf-8"))
        locks = self.storage_root / ".locks"
        locks.mkdir(mode=0o700, exist_ok=True)
        descriptor = os.open(locks / f"{run_key}.lock", os.O_RDWR | os.O_CREAT, 0o600)
        try:
            try:
                fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise ExecutorError("the idempotent execution is already owned") from exc
            return self._recover_unlocked(request_bytes)
        finally:
            fcntl.flock(descriptor, fcntl.LOCK_UN)
            os.close(descriptor)

    def _recover_unlocked(self, request_bytes: bytes) -> dict[str, Any]:
        """Fail closed after a supervisor crash without consuming the cohort twice.

        An exited child can be collected by a future extension.  The conservative
        v1 recovery kills any live child, removes named resources, and emits a
        creditless failed receipt.  It never re-launches the command.
        """
        self._preflight_storage()
        verify_docker_binary(self.docker_binary, self.docker_sha256)
        verify_trusted_executable(self.git_binary, self.git_sha256, "Git binary")
        request = verify_request(
            self.foundation_root, request_bytes,
            expected_context_sha256=self.expected_context_sha256,
            git_binary=self.git_binary,
        )
        container, volume = deterministic_resource_names(request)
        input_volume, collector, keeper = deterministic_input_resource_names(request)
        run_key = sha256_bytes(request["idempotency_key"].encode("utf-8"))
        run_dir = self.storage_root / run_key
        receipt_path = run_dir / "receipt.json"
        if receipt_path.is_file():
            receipt = strict_json(receipt_path.read_bytes(), "stored receipt")
            verify_receipt_shape(receipt)
            verify_receipt_request_binding(receipt, request)
            prior_cleanup = receipt.get("cleanup")
            if (
                not isinstance(prior_cleanup, dict)
                or prior_cleanup.get("errors")
                or not all(
                    prior_cleanup.get(key) is True
                    for key in (
                        "attempted", "container_removed", "collector_removed",
                        "keeper_removed", "volume_removed", "input_volume_removed",
                    )
                )
            ):
                cleanup = self._cleanup(
                    container, volume, input_volume, collector, keeper
                )
                if cleanup["errors"]:
                    raise ExecutorError(
                        f"sealed failed cleanup still requires recovery: {cleanup}"
                    )
            seal_tree(run_dir)
            return receipt
        journal_path = run_dir / "journal.json"
        if not journal_path.is_file():
            stored_request_path = run_dir / "request.json"
            if not stored_request_path.is_file():
                raise ExecutorError(
                    "journal-less run directory also lacks its exact stored request"
                )
            stored_request = strict_json(
                stored_request_path.read_bytes(), "stored interrupted request"
            )
            if (
                not isinstance(stored_request, dict)
                or stored_request.get("request_sha256") != request["request_sha256"]
                or canonical_bytes(stored_request) != request_bytes
            ):
                raise ExecutorError(
                    "journal-less run directory belongs to a different request"
                )
            cleanup = self._cleanup(
                container, volume, input_volume, collector, keeper
            )
            if cleanup["errors"]:
                raise ExecutorError(
                    "journal-less pre-launch recovery cannot prove resource absence: "
                    f"{cleanup}"
                )
            shutil.rmtree(run_dir)
            raise ExecutorError(
                "journal-less pre-launch operation was rolled back; no child ran"
            )
        journal = strict_json(journal_path.read_bytes(), "operation journal")
        if journal.get("request_sha256") != request["request_sha256"]:
            raise ExecutorError("recovery request differs from the interrupted operation")
        if not journal.get("child_started"):
            cleanup = self._cleanup(
                container, volume, input_volume, collector, keeper
            )
            if cleanup["errors"]:
                journal = dict(journal)
                journal.update({
                    "state": "prelaunch_cleanup_failed",
                    "cleanup": cleanup,
                    "updated_at": utc_now(),
                })
                _atomic_journal(run_dir / "journal.json", journal)
                raise ExecutorError(
                    f"pre-launch recovery still cannot prove resource absence: {cleanup}"
                )
            shutil.rmtree(run_dir)
            raise ExecutorError(
                "pre-launch operation was rolled back without a run receipt; "
                "all resource absences were positively proved"
            )
        if journal.get("state") == "postlaunch_cleanup_failed":
            pending = journal.get("pending_receipt")
            pending_error: str | None = None
            try:
                if not isinstance(pending, dict):
                    raise ExecutorError(
                        "cleanup-recovery journal lacks its pending receipt"
                    )
                verify_receipt_shape(pending)
                verify_receipt_request_binding(pending, request)
                if pending.get("state") != "failed":
                    raise ExecutorError(
                        "a cleanup-recovery pending receipt must be failed"
                    )
            except BaseException as exc:
                pending_error = f"{type(exc).__name__}: {exc}"
            finally:
                cleanup = self._cleanup(
                    container, volume, input_volume, collector, keeper
                )
            if pending_error:
                journal = dict(journal)
                journal.update({
                    "state": "postlaunch_receipt_failed",
                    "cleanup": cleanup,
                    "error": f"pending receipt could not be trusted: {pending_error}",
                    "updated_at": utc_now(),
                })
                _atomic_journal(run_dir / "journal.json", journal)
                raise ExecutorError(
                    "pending receipt was invalid; resources were cleaned or their "
                    "remaining custody was retained in the journal"
                )
            if cleanup["errors"]:
                journal = dict(journal)
                journal.update({
                    "cleanup": cleanup,
                    "updated_at": utc_now(),
                })
                _atomic_journal(run_dir / "journal.json", journal)
                raise ExecutorError(
                    f"post-launch cleanup still requires recovery: {cleanup}"
                )
            recovered_receipt = dict(pending)
            recovered_receipt["receipt_id"] = ""
            recovered_receipt["receipt_sha256"] = ""
            recovered_receipt["cleanup"] = cleanup
            recovered_receipt["recovered"] = True
            recovered_receipt["ended_at"] = utc_now()
            prior_error = recovered_receipt.get("error")
            recovered_receipt["error"] = (
                f"{prior_error}; cleanup recovered under the idempotency fence"
                if isinstance(prior_error, str) and prior_error
                else "cleanup recovered under the idempotency fence"
            )
            recovered_receipt = finalize_receipt(recovered_receipt)
            _atomic_journal(receipt_path, recovered_receipt)
            journal = dict(journal)
            journal.update({
                "state": "sealed",
                "receipt_sha256": recovered_receipt["receipt_sha256"],
                "cleanup": cleanup,
                "updated_at": utc_now(),
            })
            journal.pop("pending_receipt", None)
            _atomic_journal(run_dir / "journal.json", journal)
            (run_dir / "output.tar").unlink(missing_ok=True)
            seal_tree(run_dir)
            return recovered_receipt
        stdout_path = run_dir / "stdout.bin"
        stderr_path = run_dir / "stderr.bin"
        create_argv = build_docker_create_argv(
            self.docker_binary, request, container, volume, input_volume,
        )
        expected_cleanup = {
            "attempted": True, "container_removed": True,
            "collector_removed": True, "keeper_removed": True,
            "volume_removed": True,
            "input_volume_removed": True, "errors": [],
        }
        receipt_error: str | None = None
        try:
            state = self._container_state(container)
            if state == "running":
                killed = self.docker.run(
                    ["container", "kill", container], check=False
                )
                if killed.returncode != 0:
                    raise ExecutorError(
                        "Docker could not stop the interrupted child before recovery"
                    )
            stdout_path.touch(exist_ok=True)
            stderr_path.touch(exist_ok=True)
            provisional = self._new_receipt(
                request, started_at=journal.get("started_at", journal["updated_at"]),
                ended_at=utc_now(), state="failed", exit_status=None,
                timed_out=False, flooded=False, stdout_path=stdout_path,
                stderr_path=stderr_path, output_inventory=[], cleanup=expected_cleanup,
                error="trusted supervisor was interrupted after child launch",
                recovered=True, create_argv=create_argv,
            )
            verify_receipt_shape(provisional)
        except BaseException as exc:
            receipt_error = (
                "recovery preparation failed before cleanup: "
                f"{type(exc).__name__}: {exc}"
            )
        finally:
            cleanup = self._cleanup(
                container, volume, input_volume, collector, keeper
            )
        error = "trusted supervisor was interrupted after child launch"
        if receipt_error:
            error += "; " + receipt_error
        if cleanup["errors"]:
            error += "; " + "; ".join(cleanup["errors"])
        try:
            receipt = self._new_receipt(
                request, started_at=journal.get("started_at", journal["updated_at"]),
                ended_at=utc_now(), state="failed", exit_status=None,
                timed_out=False, flooded=False, stdout_path=stdout_path,
                stderr_path=stderr_path, output_inventory=[], cleanup=cleanup,
                error=error, recovered=True, create_argv=create_argv,
            )
            verify_receipt_shape(receipt)
        except BaseException as exc:
            journal = dict(journal)
            journal.update({
                "state": "postlaunch_receipt_failed",
                "cleanup": cleanup,
                "error": (
                    f"{error}; receipt construction failed after recovery cleanup: "
                    f"{type(exc).__name__}: {exc}"
                ),
                "updated_at": utc_now(),
            })
            _atomic_journal(run_dir / "journal.json", journal)
            raise ExecutorError(
                "recovery cleaned the interrupted run but could not seal its failed receipt"
            ) from exc
        if cleanup["errors"]:
            journal = dict(journal)
            journal.update({
                "state": "postlaunch_cleanup_failed",
                "pending_receipt": receipt,
                "cleanup": cleanup,
                "updated_at": utc_now(),
            })
            _atomic_journal(run_dir / "journal.json", journal)
            raise ExecutorError(
                f"post-launch recovery still cannot prove resource absence: {cleanup}"
            )
        _atomic_journal(receipt_path, receipt)
        journal = dict(journal)
        journal.update({
            "state": "sealed",
            "receipt_sha256": receipt["receipt_sha256"],
            "cleanup": cleanup,
            "updated_at": utc_now(),
        })
        _atomic_journal(run_dir / "journal.json", journal)
        (run_dir / "output.tar").unlink(missing_ok=True)
        seal_tree(run_dir)
        return receipt


def _required_environment(name: str) -> str:
    value = os.environ.get(name, "")
    if not value:
        raise SystemExit(f"missing trusted executor binding {name}")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="run one canonical Foundation request")
    parser.add_argument("request", help="canonical request JSON path")
    parser.add_argument("--recover", action="store_true", help="fail-close an interrupted child")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    if not sys.flags.isolated:
        raise SystemExit("trusted executor requires Python isolated mode (-I)")
    arguments = build_parser().parse_args(argv)
    request_path = Path(arguments.request)
    if not request_path.is_absolute() or request_path.is_symlink() or not request_path.is_file():
        raise SystemExit("request must be one absolute regular non-symlink file")
    executor_path = Path(__file__).resolve()
    expected_executor = _required_environment("FOUNDATION_TRUSTED_EXECUTOR_SHA256")
    if sha256_bytes(executor_path.read_bytes()) != expected_executor:
        raise SystemExit("trusted executor source digest drifted")
    executor = TrustedExecutor(
        foundation_root=Path(_required_environment("FOUNDATION_ROOT")),
        storage_root=Path(_required_environment("FOUNDATION_RUN_STORAGE")),
        docker_binary=Path(_required_environment("FOUNDATION_DOCKER_BIN")),
        docker_sha256=_required_environment("FOUNDATION_DOCKER_SHA256"),
        git_binary=Path(_required_environment("FOUNDATION_GIT_BIN")),
        git_sha256=_required_environment("FOUNDATION_GIT_SHA256"),
        expected_context_sha256=_required_environment("FOUNDATION_CONTEXT_SHA256"),
    )
    try:
        receipt = executor.recover(request_path.read_bytes()) if arguments.recover else executor.execute(
            request_path.read_bytes()
        )
    except ExecutorError as exc:
        raise SystemExit(str(exc)) from exc
    sys.stdout.buffer.write(canonical_bytes(receipt))
    return 0 if receipt["state"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
