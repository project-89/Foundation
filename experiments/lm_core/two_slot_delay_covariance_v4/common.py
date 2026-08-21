#!/usr/bin/env python3
"""Shared custody primitives for the V4 scientific runner and validator.

This module is intentionally narrower than the experiment.  It owns strict JSON,
RFC-8785-compatible hashing for the value domain used by V4, the frozen float-array
encoding, external execution-authority validation, one-shot lease consumption, and
append-only content-addressed output.  It does not instantiate a scientific RNG.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import os
import re
import stat
import struct
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
FREEZE_PATH = ROOT / "docs/TWO_SLOT_DELAY_COVARIANCE_V4_FREEZE_DRAFT_2026-08-20.json"
MANIFEST_PATH = ROOT / "docs/TWO_SLOT_DELAY_COVARIANCE_V4_SEED_MANIFEST_DRAFT_2026-08-20.jsonl"
CHECKER_PATH = HERE / "check_freeze.py"
RUNNER_PATH = HERE / "runner.py"
VALIDATOR_PATH = HERE / "validate_results.py"
MODEL_PATH = HERE / "model.py"
LOCK_PATH = HERE / "requirements-science.lock"
AUTH_SCHEMA_PATH = HERE / "execution_authorization.schema.json"

AUTH_SCHEMA = "two-slot-delay-covariance-v4-execution-authorization-v1"
AUTH_CLAIM_ID = "two-slot-delay-covariance-v4-scientific-execution-authority-v1"
LEASE_SCHEMA = "two-slot-delay-covariance-v4-lease-consumption-v1"
CHUNK_SCHEMA = "two-slot-delay-covariance-v4-raw-chunk-v1"
CHUNK_INDEX_SCHEMA = "two-slot-delay-covariance-v4-chunk-index-v1"
RESULT_SCHEMA = "two-slot-delay-covariance-v4-results-v1"
OUTPUT_MANIFEST_SCHEMA = "two-slot-delay-covariance-v4-output-manifest-v1"
HEX40 = re.compile(r"[0-9a-f]{40}")
HEX64 = re.compile(r"[0-9a-f]{64}")
WORK_ID = re.compile(r"lmw2-[0-9a-f]{32}")
SAFE_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}")
ARRAY_MAGIC = b"F64LEv1\0"
I64_ARRAY_MAGIC = b"I64LEv1\0"
LEDGER_GENESIS_SHA256 = "84b4a8371e4f08eb8a7f21c3a1dd38dae9bad0c87dae2927405e0af1bc0784ab"
INDEX_GENESIS_SHA256 = hashlib.sha256(b"two-slot-delay-covariance-v4-chunk-index-v1\0").hexdigest()
EXPECTED_ENVIRONMENT = {
    "python_implementation": "CPython",
    "python_version": "3.12.11",
    "numpy_version": "2.2.6",
    "float_model": "IEEE-754 binary64",
    "rng": "numpy.random.Generator(PCG64)",
    "thread_count": 1,
    "blas_threads": 1,
}


class V4Error(RuntimeError):
    """A fail-closed contract, custody, execution, or validation error."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise V4Error(message)


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def _reject_constant(token: str) -> None:
    raise V4Error(f"non-finite JSON token is forbidden: {token}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    answer: dict[str, Any] = {}
    for key, value in pairs:
        if key in answer:
            raise V4Error(f"duplicate JSON key is forbidden: {key}")
        answer[key] = value
    return answer


def parse_json_bytes(raw: bytes, label: str) -> Any:
    try:
        return json.loads(
            raw,
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise V4Error(f"invalid JSON in {label}: {exc}") from exc


def load_json(path: Path, label: str) -> dict[str, Any]:
    require(path.is_absolute(), f"{label} path must be absolute")
    require(path.exists() and not path.is_symlink(), f"{label} must be a present non-symlink")
    info = path.stat(follow_symlinks=False)
    require(
        stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
        f"{label} must be a singly linked regular file",
    )
    value = parse_json_bytes(path.read_bytes(), label)
    require(isinstance(value, dict), f"{label} must be a JSON object")
    return value


def stable_governance_bytes(value: Mapping[str, Any]) -> bytes:
    """Foundation v2 object canonicalization (not RFC 8785)."""

    try:
        return (
            json.dumps(
                dict(value),
                indent=2,
                sort_keys=True,
                ensure_ascii=False,
                allow_nan=False,
            )
            + "\n"
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise V4Error(f"non-finite governance object: {exc}") from exc


def governance_object_sha256(value: Mapping[str, Any]) -> str:
    preimage = dict(value)
    preimage.pop("object_sha256", None)
    return sha256_bytes(stable_governance_bytes(preimage))


def _jcs_number(value: float) -> str:
    """Render an IEEE-754 number with the RFC-8785/ECMAScript thresholds.

    Python's ``repr`` already supplies a shortest round-tripping coefficient.
    This function only applies ECMAScript's fixed/scientific threshold and
    exponent spelling.  V4 hashes no value outside binary64.
    """

    require(math.isfinite(value), "JCS forbids non-finite numbers")
    require(not (value == 0.0 and math.copysign(1.0, value) < 0), "JCS input contains negative zero")
    if value == 0.0:
        return "0"
    sign = "-" if value < 0 else ""
    text = repr(abs(value)).lower()
    if "e" in text:
        coefficient, exponent_text = text.split("e", 1)
        exponent = int(exponent_text)
    else:
        coefficient, exponent = text, 0
    if "." in coefficient:
        whole, fraction = coefficient.split(".", 1)
    else:
        whole, fraction = coefficient, ""
    digits = (whole + fraction).lstrip("0") or "0"
    decimal_exponent = exponent - len(fraction)
    scientific_exponent = decimal_exponent + len(digits) - 1
    if -6 <= scientific_exponent < 21:
        point = len(digits) + decimal_exponent
        if point <= 0:
            rendered = "0." + "0" * (-point) + digits
        elif point >= len(digits):
            rendered = digits + "0" * (point - len(digits))
        else:
            rendered = digits[:point] + "." + digits[point:]
        if "." in rendered:
            rendered = rendered.rstrip("0").rstrip(".")
        return sign + rendered
    coefficient_out = digits[0]
    if len(digits) > 1:
        coefficient_out += "." + digits[1:].rstrip("0")
        coefficient_out = coefficient_out.rstrip(".")
    exponent_out = f"+{scientific_exponent}" if scientific_exponent >= 0 else str(scientific_exponent)
    return sign + coefficient_out + "e" + exponent_out


def jcs_bytes(value: Any) -> bytes:
    """Canonical JSON bytes for V4's closed JSON value domain."""

    def encode(item: Any) -> str:
        if item is None:
            return "null"
        if item is True:
            return "true"
        if item is False:
            return "false"
        if isinstance(item, int) and not isinstance(item, bool):
            require(-(2**53) + 1 <= item <= (2**53) - 1, "JCS integer exceeds exact binary64 range")
            return str(item)
        if isinstance(item, float):
            return _jcs_number(item)
        if isinstance(item, str):
            return json.dumps(item, ensure_ascii=False, separators=(",", ":"))
        if isinstance(item, (list, tuple)):
            return "[" + ",".join(encode(child) for child in item) + "]"
        if isinstance(item, dict):
            require(all(isinstance(key, str) for key in item), "JCS object keys must be strings")
            require(all(all(ord(char) < 128 for char in key) for key in item), "V4 JCS keys must remain ASCII")
            return "{" + ",".join(
                encode(key) + ":" + encode(item[key]) for key in sorted(item)
            ) + "}"
        raise V4Error(f"value is outside the V4 JCS domain: {type(item).__name__}")

    return encode(value).encode("utf-8")


def jcs_sha256(value: Any) -> str:
    return sha256_bytes(jcs_bytes(value))


def pcg64_state_sha256(value: Mapping[str, Any]) -> str:
    """Hash a PCG64 state without smuggling 128-bit integers into JSON.

    RFC 8785 numbers are IEEE-754 values and therefore cannot losslessly carry
    PCG64's 128-bit state and increment.  The successor runner freezes those two
    words as zero-padded 32-nybble lowercase hexadecimal strings before JCS.
    """

    _exact_keys(value, {"bit_generator", "state", "has_uint32", "uinteger"}, "PCG64 state")
    require(value["bit_generator"] == "PCG64", "wrong bit-generator state")
    inner = value["state"]
    require(isinstance(inner, dict), "PCG64 inner state is not an object")
    _exact_keys(inner, {"state", "inc"}, "PCG64 inner state")
    state_word = inner["state"]
    increment = inner["inc"]
    require(type(state_word) is int and 0 <= state_word < 2**128, "PCG64 state word is outside u128")
    require(type(increment) is int and 0 <= increment < 2**128, "PCG64 increment is outside u128")
    require(type(value["has_uint32"]) is int and value["has_uint32"] in {0, 1}, "PCG64 has_uint32 invalid")
    require(type(value["uinteger"]) is int and 0 <= value["uinteger"] < 2**32, "PCG64 uinteger invalid")
    normalized = {
        "bit_generator": "PCG64",
        "state_u128_hex": f"{state_word:032x}",
        "increment_u128_hex": f"{increment:032x}",
        "has_uint32": value["has_uint32"],
        "uinteger": value["uinteger"],
    }
    return jcs_sha256(normalized)


def f64le_bytes(array: Any) -> bytes:
    """Encode a NumPy array under the exact frozen F64LEv1 contract."""

    import numpy as np

    value = np.asarray(array, dtype=np.float64, order="C")
    require(value.flags.c_contiguous, "float array is not C-contiguous")
    require(bool(np.isfinite(value).all()), "float array contains NaN or infinity")
    require(not bool(np.signbit(value[value == 0.0]).any()), "float array contains negative zero")
    header = bytearray(ARRAY_MAGIC)
    header.extend(struct.pack(">Q", value.ndim))
    for dimension in value.shape:
        header.extend(struct.pack(">Q", dimension))
    little = value.astype("<f8", copy=False)
    return bytes(header) + little.tobytes(order="C")


def parse_f64le(payload: bytes) -> tuple[tuple[int, ...], bytes]:
    require(payload.startswith(ARRAY_MAGIC), "float blob has wrong magic")
    cursor = len(ARRAY_MAGIC)
    require(len(payload) >= cursor + 8, "float blob is truncated before rank")
    rank = struct.unpack(">Q", payload[cursor : cursor + 8])[0]
    cursor += 8
    require(rank <= 8, "float blob rank is implausible")
    require(len(payload) >= cursor + 8 * rank, "float blob is truncated before shape")
    shape = tuple(
        struct.unpack(">Q", payload[cursor + 8 * index : cursor + 8 * (index + 1)])[0]
        for index in range(rank)
    )
    cursor += 8 * rank
    count = math.prod(shape)
    require(len(payload) == cursor + 8 * count, "float blob byte count disagrees with shape")
    raw = payload[cursor:]
    for offset in range(0, len(raw), 8):
        bits = int.from_bytes(raw[offset : offset + 8], "little")
        exponent = (bits >> 52) & 0x7FF
        mantissa = bits & ((1 << 52) - 1)
        require(exponent != 0x7FF, "float blob contains NaN or infinity")
        require(bits != 1 << 63, "float blob contains negative zero")
        del mantissa
    return shape, raw


def parse_i64le(payload: bytes) -> tuple[tuple[int, ...], bytes]:
    """Validate the frozen little-endian signed-integer array envelope."""

    require(payload.startswith(I64_ARRAY_MAGIC), "integer blob has wrong magic")
    cursor = len(I64_ARRAY_MAGIC)
    require(len(payload) >= cursor + 8, "integer blob is truncated before rank")
    rank = struct.unpack(">Q", payload[cursor : cursor + 8])[0]
    cursor += 8
    require(rank <= 8, "integer blob rank is implausible")
    require(len(payload) >= cursor + 8 * rank, "integer blob is truncated before shape")
    shape = tuple(
        struct.unpack(">Q", payload[cursor + 8 * index : cursor + 8 * (index + 1)])[0]
        for index in range(rank)
    )
    cursor += 8 * rank
    count = math.prod(shape)
    require(len(payload) == cursor + 8 * count, "integer blob byte count disagrees with shape")
    return shape, payload[cursor:]


def strict_relative_path(root: Path, text: str, label: str) -> Path:
    require(isinstance(text, str) and text, f"{label} must be a non-empty path string")
    relative = Path(text)
    require(not relative.is_absolute(), f"{label} must be repository-relative")
    require(".." not in relative.parts, f"{label} may not contain '..'")
    require(relative.as_posix() == text, f"{label} must use one normalized POSIX spelling")
    root = root.resolve(strict=True)
    cursor = root
    for component in relative.parts:
        cursor = cursor / component
        require(not cursor.is_symlink(), f"{label} traverses a symlink")
    resolved = cursor.resolve(strict=False)
    require(root == resolved or root in resolved.parents, f"{label} escapes repository")
    return resolved


def _exact_keys(value: Mapping[str, Any], expected: Iterable[str], label: str) -> None:
    expected_set = set(expected)
    require(set(value) == expected_set, f"{label} keys differ: expected {sorted(expected_set)}, got {sorted(value)}")


def validate_static_contract(*, hostile: bool = True) -> dict[str, Any]:
    """Run the reviewed static checker in-process without drawing a seed."""

    spec = importlib.util.spec_from_file_location("v4_static_freeze_checker", CHECKER_PATH)
    require(spec is not None and spec.loader is not None, "cannot load static freeze checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    freeze = module.load_freeze()
    module.check_topology(freeze)
    module.check_maps(freeze)
    module.check_operational_contract(freeze)
    module.check_arms_and_gates(freeze)
    module.check_statistics_and_status(freeze)
    module.check_contract_seals(freeze)
    rows, digest = module.check_seed_manifest(freeze)
    module.check_prose_and_lean(freeze)
    mutant_count = module.hostile_mutant_self_test(freeze) if hostile else 0
    if hostile:
        require(mutant_count == 36, "frozen hostile mutant census is not exactly 36")
    return {
        "freeze": freeze,
        "manifest_rows": rows,
        "manifest_sha256": digest,
        "hostile_mutants_rejected": mutant_count,
        "scientific_seed_instantiated": False,
    }


def _validate_governance_object(path: Path, expected_type: str, expected_sha: str) -> dict[str, Any]:
    value = load_json(path, expected_type)
    require(value.get("object_type") == expected_type, f"wrong {expected_type} object_type")
    require(value.get("object_sha256") == expected_sha, f"{expected_type} embedded digest mismatch")
    require(governance_object_sha256(value) == expected_sha, f"{expected_type} object digest mismatch")
    require(path.name == f"{expected_sha}.json", f"{expected_type} path is not content-addressed")
    try:
        relative = path.relative_to(ROOT).as_posix()
    except ValueError as exc:
        raise V4Error(f"{expected_type} object is outside the Foundation repository") from exc
    tracked = subprocess.run(
        ["git", "cat-file", "-e", f"HEAD:{relative}"],
        cwd=ROOT,
        capture_output=True,
        check=False,
    )
    require(tracked.returncode == 0, f"{expected_type} object is not tracked at HEAD")
    committed = subprocess.run(
        ["git", "show", f"HEAD:{relative}"],
        cwd=ROOT,
        capture_output=True,
        check=False,
    )
    require(
        committed.returncode == 0 and committed.stdout == path.read_bytes(),
        f"{expected_type} working bytes differ from HEAD",
    )
    return value


def _load_work_objects_module() -> Any:
    """Load the frozen v2 authority checker without trusting ``sys.path``."""

    path = ROOT / "experiments/lm_core/command_center/work_objects.py"
    spec = importlib.util.spec_from_file_location("v4_governance_work_objects", path)
    require(spec is not None and spec.loader is not None, "cannot load Living Mind v2 authority checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _validate_authorization_candidate_binding(
    authorization_relative: str,
    authorization_raw: bytes,
    value: Mapping[str, Any],
    work: Mapping[str, Any],
    decision: Mapping[str, Any],
) -> dict[str, Any]:
    """Require the exact external authorization to be a decided Candidate payload."""

    module = _load_work_objects_module()
    try:
        checked = module.check_work(
            ROOT,
            str(value["work_id"]),
            object_sha=str(value["decision_sha256"]),
            verify_git=True,
        )
    except Exception as exc:
        raise V4Error(f"execution-authority closure is invalid: {exc}") from exc
    projection = checked.get("projection", {})
    require(checked.get("verdict") == "PASS", "execution-authority closure did not pass")
    require(projection.get("stage") == "complete", "execution-authority work is not complete")
    require(projection.get("blockers") == [], "execution-authority closure has blockers")
    launch = projection.get("launch_context", {})
    require(
        launch.get("decision_sha256") == value["decision_sha256"],
        "execution-authority Decision is not the active terminal Decision",
    )
    candidate_sha = launch.get("candidate_sha256")
    require(HEX64.fullmatch(candidate_sha or "") is not None, "execution-authority Candidate is absent")
    candidate_path = (
        ROOT
        / "program/living_mind/work_objects"
        / str(value["work_id"])
        / "candidate"
        / f"{candidate_sha}.json"
    )
    candidate = _validate_governance_object(candidate_path, "candidate", str(candidate_sha))
    require(
        candidate.get("work_spec_sha256") == value["work_spec_sha256"],
        "authorization Candidate binds another WorkSpec",
    )
    inventory = [
        row
        for row in candidate.get("content_inventory", [])
        if isinstance(row, dict) and row.get("path") == authorization_relative
    ]
    require(len(inventory) == 1, "authorization receipt is not one exact Candidate inventory path")
    row = inventory[0]
    require(
        row.get("sha256") == sha256_bytes(authorization_raw)
        and row.get("bytes") == len(authorization_raw)
        and row.get("mode") == "100644"
        and row.get("change") in {"added", "modified"},
        "authorization Candidate inventory seal differs from supplied bytes",
    )
    candidate_commit = candidate.get("candidate_commit")
    integration_commit = decision.get("integration_commit")
    require(HEX40.fullmatch(candidate_commit or "") is not None, "authorization Candidate commit is invalid")
    require(HEX40.fullmatch(integration_commit or "") is not None, "authorization Decision has no integration commit")
    shown = subprocess.run(
        ["git", "show", f"{candidate_commit}:{authorization_relative}"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(
        shown.returncode == 0 and shown.stdout == authorization_raw,
        "authorization Candidate bytes differ from supplied receipt",
    )
    ancestral = subprocess.run(
        ["git", "merge-base", "--is-ancestor", str(candidate_commit), str(integration_commit)],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    require(ancestral.returncode == 0, "authorization Candidate is not integrated by its Decision")
    head_copy = subprocess.run(
        ["git", "show", f"HEAD:{authorization_relative}"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(
        head_copy.returncode == 0 and head_copy.stdout == authorization_raw,
        "authorization receipt is not tracked byte-exact at HEAD",
    )
    write_scope = set(work.get("scope", {}).get("write_paths", []))
    require(
        authorization_relative in write_scope,
        "WorkSpec does not write-authorize its authorization receipt",
    )
    return candidate


@dataclass(frozen=True)
class Authorization:
    path: Path
    sha256: str
    value: dict[str, Any]
    work_spec: dict[str, Any]
    decision: dict[str, Any]
    output_path: Path
    lease_claim_path: Path


def validate_authorization(
    authorization_path: Path,
    authorization_sha256: str,
    *,
    expected_output: Path | None = None,
    verify_runtime_environment: bool = True,
    post_execution: bool = False,
) -> Authorization:
    """Validate a distinct, governed, content-bound execution authorization.

    The authorization is not self-authority.  It must bind a complete v2 Decision
    for a prior execution-authority WorkSpec.  That Decision must grant the exact
    claim ID below, and the WorkSpec must cover every read/write path used here.
    """

    require(HEX64.fullmatch(authorization_sha256) is not None, "authorization SHA-256 must be lowercase hex")
    authorization_path = authorization_path.resolve(strict=True)
    raw = authorization_path.read_bytes()
    require(sha256_bytes(raw) == authorization_sha256, "authorization file SHA-256 mismatch")
    value = load_json(authorization_path, "execution authorization")
    _exact_keys(
        value,
        {
            "schema",
            "execution_authorized",
            "scientific_seed_use_authorized",
            "credit",
            "one_shot",
            "authorization_id",
            "work_id",
            "work_spec_sha256",
            "decision_sha256",
            "decision_path",
            "required_claim_id",
            "lease",
            "bindings",
            "environment",
            "claim_ceiling",
            "receipt_sha256",
        },
        "execution authorization",
    )
    require(value["schema"] == AUTH_SCHEMA, "wrong authorization schema")
    require(value["execution_authorized"] is True, "execution is not authorized")
    require(value["scientific_seed_use_authorized"] is True, "scientific seed use is not authorized")
    require(value["credit"] is False, "execution authorization cannot grant scientific credit")
    require(value["one_shot"] is True, "authorization is not one-shot")
    require(SAFE_ID.fullmatch(value["authorization_id"] or "") is not None, "invalid authorization ID")
    require(WORK_ID.fullmatch(value["work_id"] or "") is not None, "invalid authorization work ID")
    for key in ("work_spec_sha256", "decision_sha256"):
        require(HEX64.fullmatch(value[key] or "") is not None, f"invalid {key}")
    require(value["required_claim_id"] == AUTH_CLAIM_ID, "wrong authorization claim ID")
    embedded = value["receipt_sha256"]
    require(HEX64.fullmatch(embedded or "") is not None, "invalid embedded authorization digest")
    preimage = dict(value)
    preimage.pop("receipt_sha256")
    require(jcs_sha256(preimage) == embedded, "authorization self-digest mismatch")

    work_path = ROOT / "program/living_mind/work_objects" / value["work_id"] / "work_spec" / f"{value['work_spec_sha256']}.json"
    work = _validate_governance_object(work_path, "work_spec", value["work_spec_sha256"])
    require(work.get("work_id") == value["work_id"], "authorization WorkSpec work_id mismatch")
    controls = work.get("controls", {})
    require(controls.get("require_clean_main_candidate") is True, "execution WorkSpec does not require clean-main Candidate")
    require(controls.get("require_immutable_run_receipt") is True, "execution WorkSpec does not require an immutable run receipt")
    require(controls.get("require_separate_executor") is True, "execution WorkSpec does not require a separate executor")
    scheduling = controls.get("scheduling", {})
    require(scheduling.get("resource_class") == "experiment_heavy", "execution WorkSpec is not scheduler-classed experiment_heavy")
    work_claims = [
        item
        for item in work.get("claim_ceiling", [])
        if isinstance(item, dict) and item.get("claim_id") == AUTH_CLAIM_ID
    ]
    require(len(work_claims) == 1 and work_claims[0].get("max_rung") == 0, "execution WorkSpec lacks the exact Rung-0 authority claim")
    decision_path = strict_relative_path(ROOT, value["decision_path"], "decision_path")
    expected_decision_path = (
        ROOT
        / "program/living_mind/work_objects"
        / value["work_id"]
        / "decision"
        / f"{value['decision_sha256']}.json"
    )
    require(decision_path == expected_decision_path, "Decision path is not the canonical content-addressed path")
    decision = _validate_governance_object(decision_path, "decision", value["decision_sha256"])
    require(decision.get("work_id") == value["work_id"], "authorization Decision work_id mismatch")
    require(decision.get("work_spec_sha256") == value["work_spec_sha256"], "Decision does not bind WorkSpec")
    require(decision.get("disposition") == "complete", "authorization Decision is not complete")
    effects = decision.get("credit_effects")
    require(isinstance(effects, list), "authorization Decision has no credit_effects")
    matching_effects = [
        effect for effect in effects
        if isinstance(effect, dict)
        and effect.get("claim_id") == AUTH_CLAIM_ID
        and effect.get("effect") == "grant"
    ]
    require(len(matching_effects) == 1, "Decision does not grant exactly one execution-authority claim")
    require(matching_effects[0].get("scope") == work.get("scope"), "Decision execution-authority scope differs from WorkSpec")

    bindings = value["bindings"]
    _exact_keys(
        bindings,
        {
            "freeze_path",
            "freeze_sha256",
            "seed_manifest_path",
            "seed_manifest_sha256",
            "seed_manifest_rows",
            "seed_namespace",
            "unit_ids",
            "implementation_sha256_by_path",
            "lock_path",
            "lock_sha256",
            "raw_phase_tolerance",
            "max_output_bytes",
        },
        "authorization bindings",
    )
    static = validate_static_contract(hostile=True)
    freeze = static["freeze"]
    expected_bindings = {
        "freeze_path": str(FREEZE_PATH.relative_to(ROOT)),
        "freeze_sha256": sha256_file(FREEZE_PATH),
        "seed_manifest_path": str(MANIFEST_PATH.relative_to(ROOT)),
        "seed_manifest_sha256": static["manifest_sha256"],
        "seed_manifest_rows": static["manifest_rows"],
        "seed_namespace": freeze["seed_contract"]["namespace"],
        "unit_ids": freeze["seed_contract"]["unit_ids"],
        "implementation_sha256_by_path": {
            str(path.relative_to(ROOT)): sha256_file(path)
            for path in (
                Path(__file__).resolve(),
                MODEL_PATH,
                RUNNER_PATH,
                VALIDATOR_PATH,
                CHECKER_PATH,
                AUTH_SCHEMA_PATH,
            )
        },
        "lock_path": str(LOCK_PATH.relative_to(ROOT)),
        "lock_sha256": sha256_file(LOCK_PATH),
    }
    for key, expected in expected_bindings.items():
        require(bindings.get(key) == expected, f"authorization binding mismatch: {key}")
    tolerance = bindings["raw_phase_tolerance"]
    require(type(tolerance) is float and 0.0 <= tolerance <= 1e-12, "raw phase tolerance is not frozen in [0,1e-12]")
    quota = bindings["max_output_bytes"]
    require(type(quota) is int and quota == 16_000_000_000, "output quota must be exactly 16,000,000,000 bytes")

    environment = value["environment"]
    require(environment == EXPECTED_ENVIRONMENT, "authorization environment differs from frozen environment")
    if verify_runtime_environment:
        import platform
        import numpy as np

        observed = {
            "python_implementation": platform.python_implementation(),
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "float_model": "IEEE-754 binary64" if sys.float_info.radix == 2 and sys.float_info.mant_dig == 53 else "other",
            "rng": "numpy.random.Generator(PCG64)",
            "thread_count": 1,
            "blas_threads": 1,
        }
        require(observed == EXPECTED_ENVIRONMENT, f"INVALID-ENVIRONMENT: {observed!r}")
        required_env = {
            "PYTHONHASHSEED": "0",
            "PYTHONNOUSERSITE": "1",
            "TZ": "UTC",
            "LANG": "C",
            "LC_ALL": "C",
            "OMP_NUM_THREADS": "1",
            "OPENBLAS_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1",
            "VECLIB_MAXIMUM_THREADS": "1",
            "NUMEXPR_NUM_THREADS": "1",
        }
        mismatch = {key: os.environ.get(key) for key, expected in required_env.items() if os.environ.get(key) != expected}
        require(not mismatch, f"INVALID-ENVIRONMENT variables: {mismatch!r}")

    lease = value["lease"]
    _exact_keys(
        lease,
        {"lease_id", "not_before_utc", "expires_at_utc", "output_directory", "lease_claim_path"},
        "authorization lease",
    )
    require(SAFE_ID.fullmatch(lease["lease_id"] or "") is not None, "invalid lease ID")
    require(
        isinstance(lease["not_before_utc"], str)
        and isinstance(lease["expires_at_utc"], str)
        and lease["not_before_utc"].endswith("Z")
        and lease["expires_at_utc"].endswith("Z"),
        "lease timestamps must use canonical UTC Z spelling",
    )
    try:
        not_before = datetime.fromisoformat(lease["not_before_utc"].replace("Z", "+00:00"))
        expires = datetime.fromisoformat(lease["expires_at_utc"].replace("Z", "+00:00"))
    except (TypeError, ValueError) as exc:
        raise V4Error("lease timestamps are not ISO-8601") from exc
    now = datetime.now(timezone.utc)
    require(not_before.tzinfo is not None and expires.tzinfo is not None, "lease timestamps must be timezone-aware")
    require(
        not_before.utcoffset().total_seconds() == 0 and expires.utcoffset().total_seconds() == 0,
        "lease timestamps must be UTC",
    )
    if not post_execution:
        require(not_before <= now < expires, "execution lease is not currently live")
    require(expires > not_before and (expires - not_before).total_seconds() <= 172800, "lease window exceeds 48 hours")
    output = strict_relative_path(ROOT, lease["output_directory"], "output_directory")
    claim = strict_relative_path(ROOT, lease["lease_claim_path"], "lease_claim_path")
    require(output != claim and output not in claim.parents and claim not in output.parents, "output and lease claim paths overlap")
    if expected_output is not None:
        require(output == expected_output.resolve(strict=False), "CLI output path differs from authorized output")
    if post_execution:
        require(output.exists() and not output.is_symlink(), "authorized output path is unavailable")
        require(claim.exists() and not claim.is_symlink(), "one-shot lease consumption receipt is unavailable")
        require(stat.S_ISDIR(output.stat(follow_symlinks=False).st_mode), "authorized output is not a directory")
        claim_info = claim.stat(follow_symlinks=False)
        require(
            stat.S_ISREG(claim_info.st_mode)
            and claim_info.st_nlink == 1
            and claim_info.st_mode & 0o222 == 0,
            "lease consumption receipt is not a sealed singly linked regular file",
        )
        expected_claim = {
            "schema": LEASE_SCHEMA,
            "authorization_id": value["authorization_id"],
            "authorization_sha256": authorization_sha256,
            "lease_id": value["lease"]["lease_id"],
            "work_id": value["work_id"],
            "work_spec_sha256": value["work_spec_sha256"],
            "decision_sha256": value["decision_sha256"],
            "output_directory": value["lease"]["output_directory"],
            "seed_manifest_sha256": value["bindings"]["seed_manifest_sha256"],
            "authority": "single_frozen_v4_execution_only_no_scientific_credit",
        }
        require(claim.read_bytes() == jcs_bytes(expected_claim) + b"\n", "lease consumption receipt differs from authorization")
    else:
        require(not output.exists(), "authorized output path already exists")
        require(not claim.exists(), "one-shot lease was already consumed")
    output_scope = work.get("scope", {}).get("write_paths", [])
    require(lease["output_directory"] in output_scope, "WorkSpec does not write-authorize output directory")
    require(lease["lease_claim_path"] in output_scope, "WorkSpec does not write-authorize lease claim")
    read_scope = set(work.get("scope", {}).get("read_paths", []))
    try:
        authorization_relative = authorization_path.relative_to(ROOT).as_posix()
    except ValueError as exc:
        raise V4Error("execution authorization must be a repository-scoped governed path") from exc
    required_reads = {
        authorization_relative,
        bindings["freeze_path"],
        bindings["seed_manifest_path"],
        bindings["lock_path"],
        *bindings["implementation_sha256_by_path"],
        value["decision_path"],
    }
    require(required_reads <= read_scope, "WorkSpec read scope omits a bound execution input")
    _validate_authorization_candidate_binding(
        authorization_relative,
        raw,
        value,
        work,
        decision,
    )
    ceilings = value["claim_ceiling"]
    require(
        ceilings
        == {
            "maximum": "One governed execution of the frozen finite five-label reciprocal two-slot toy.",
            "forbidden": freeze["claim_ceiling"]["forbidden"],
        },
        "authorization claim ceiling drifted",
    )
    return Authorization(authorization_path, authorization_sha256, value, work, decision, output, claim)


def consume_lease(authorization: Authorization) -> dict[str, Any]:
    claim = {
        "schema": LEASE_SCHEMA,
        "authorization_id": authorization.value["authorization_id"],
        "authorization_sha256": authorization.sha256,
        "lease_id": authorization.value["lease"]["lease_id"],
        "work_id": authorization.value["work_id"],
        "work_spec_sha256": authorization.value["work_spec_sha256"],
        "decision_sha256": authorization.value["decision_sha256"],
        "output_directory": authorization.value["lease"]["output_directory"],
        "seed_manifest_sha256": authorization.value["bindings"]["seed_manifest_sha256"],
        "authority": "single_frozen_v4_execution_only_no_scientific_credit",
    }
    raw = jcs_bytes(claim) + b"\n"
    path = authorization.lease_claim_path
    require(path.parent.exists() and not path.parent.is_symlink(), "lease-claim parent is unavailable")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        descriptor = os.open(path, flags, 0o444)
    except OSError as exc:
        raise V4Error("one-shot lease cannot be consumed") from exc
    with os.fdopen(descriptor, "wb") as handle:
        os.fchmod(handle.fileno(), 0o444)
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())
    info = path.lstat()
    require(
        stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
        "lease consumption receipt is not a singly linked regular file",
    )
    require(path.read_bytes() == raw, "lease consumption receipt changed after publication")
    return {**claim, "path": str(path.relative_to(ROOT)), "sha256": sha256_bytes(raw), "bytes": len(raw)}


def publish_no_replace(path: Path, raw: bytes, *, mode: int = 0o444) -> None:
    require(path.is_absolute(), "publication path must be absolute")
    require(path.parent.exists() and not path.parent.is_symlink(), "publication parent is unavailable")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        descriptor = os.open(path, flags, mode)
    except OSError as exc:
        raise V4Error(f"append-only publication failed: {path}") from exc
    with os.fdopen(descriptor, "wb") as handle:
        os.fchmod(handle.fileno(), mode)
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())
    info = path.lstat()
    require(
        stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
        f"published path is not a singly linked regular file: {path}",
    )
    require(path.read_bytes() == raw, f"published bytes changed: {path}")


class AppendOnlyStore:
    """Content-addressed blobs plus a hash-chained immutable chunk ledger."""

    def __init__(self, root: Path, max_bytes: int):
        self.root = root.resolve(strict=False)
        require(not self.root.exists(), "output directory already exists")
        self.root.mkdir(parents=True, exist_ok=False)
        self.blobs = self.root / "blobs"
        self.chunks = self.root / "chunks"
        self.blobs.mkdir()
        self.chunks.mkdir()
        self.index = self.root / "chunk-index.jsonl"
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_APPEND
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        descriptor = os.open(self.index, flags, 0o600)
        try:
            info = os.fstat(descriptor)
            require(
                stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                "chunk index is not a singly linked regular file",
            )
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
        self.previous_index_sha256 = INDEX_GENESIS_SHA256
        self.sequence = 0
        self.max_bytes = max_bytes
        self.total_payload_bytes = 0
        self.sealed = False

    def _charge(self, size: int) -> None:
        self.total_payload_bytes += size
        require(self.total_payload_bytes <= self.max_bytes, "output quota exceeded")

    def put_blob(self, payload: bytes, *, kind: str) -> dict[str, Any]:
        require(not self.sealed, "append-only store is already sealed")
        require(SAFE_ID.fullmatch(kind) is not None, "invalid blob kind")
        digest = sha256_bytes(payload)
        relative = Path("blobs") / f"{digest}.bin"
        path = self.root / relative
        if path.exists():
            info = path.stat(follow_symlinks=False)
            require(
                not path.is_symlink()
                and stat.S_ISREG(info.st_mode)
                and info.st_nlink == 1
                and info.st_mode & 0o222 == 0
                and path.read_bytes() == payload,
                "content-addressed blob collision",
            )
        else:
            self._charge(len(payload))
            publish_no_replace(path, payload)
        return {"path": relative.as_posix(), "sha256": digest, "bytes": len(payload), "kind": kind}

    def put_f64(self, array: Any, *, kind: str) -> dict[str, Any]:
        return self.put_blob(f64le_bytes(array), kind=kind)

    def append_chunk(self, body: Mapping[str, Any]) -> dict[str, Any]:
        require(not self.sealed, "append-only store is already sealed")
        require("chunk_sha256" not in body and "sequence" not in body, "chunk body contains reserved field")
        core = {
            "schema": CHUNK_SCHEMA,
            "sequence": self.sequence,
            "previous_chunk_index_sha256": self.previous_index_sha256,
            **dict(body),
        }
        chunk_sha = jcs_sha256(core)
        value = {**core, "chunk_sha256": chunk_sha}
        raw = jcs_bytes(value) + b"\n"
        relative = Path("chunks") / f"{self.sequence:06d}-{chunk_sha}.json"
        self._charge(len(raw))
        publish_no_replace(self.root / relative, raw)
        index_core = {
            "schema": CHUNK_INDEX_SCHEMA,
            "sequence": self.sequence,
            "chunk_path": relative.as_posix(),
            "chunk_sha256": chunk_sha,
            "chunk_bytes": len(raw),
            "previous_index_sha256": self.previous_index_sha256,
        }
        index_sha = jcs_sha256(index_core)
        index_record = {**index_core, "index_sha256": index_sha}
        index_raw = jcs_bytes(index_record) + b"\n"
        self._charge(len(index_raw))
        flags = os.O_WRONLY | os.O_APPEND
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        descriptor = os.open(self.index, flags)
        try:
            info = os.fstat(descriptor)
            require(
                stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                "chunk index changed type while appending",
            )
            written = 0
            while written < len(index_raw):
                count = os.write(descriptor, index_raw[written:])
                require(count > 0, "short chunk-index write")
                written += count
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
        self.previous_index_sha256 = index_sha
        self.sequence += 1
        return {"path": relative.as_posix(), "sha256": chunk_sha, "bytes": len(raw), "index_sha256": index_sha}

    def seal_index(self) -> dict[str, Any]:
        require(not self.sealed, "chunk index was already sealed")
        require(self.index.exists() and not self.index.is_symlink(), "chunk index is unavailable")
        flags = os.O_RDONLY
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        descriptor = os.open(self.index, flags)
        try:
            info = os.fstat(descriptor)
            require(
                stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                "chunk index changed type before sealing",
            )
            os.fchmod(descriptor, 0o444)
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
        self.sealed = True
        raw = self.index.read_bytes()
        return {"path": "chunk-index.jsonl", "sha256": sha256_bytes(raw), "bytes": len(raw)}


def read_jsonl(path: Path, label: str) -> list[dict[str, Any]]:
    require(path.exists() and not path.is_symlink(), f"{label} is missing or symlinked")
    info = path.stat(follow_symlinks=False)
    require(
        stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_mode & 0o222 == 0,
        f"{label} is not a sealed singly linked regular file",
    )
    rows: list[dict[str, Any]] = []
    with path.open("rb") as handle:
        for number, raw in enumerate(handle, 1):
            require(raw.endswith(b"\n") and raw != b"\n", f"{label} line {number} is not one canonical record")
            value = parse_json_bytes(raw, f"{label}:{number}")
            require(isinstance(value, dict), f"{label} line {number} is not an object")
            require(jcs_bytes(value) + b"\n" == raw, f"{label} line {number} is not canonical JCS")
            rows.append(value)
    return rows


def verify_blob(root: Path, descriptor: Mapping[str, Any], *, expected_kind: str | None = None) -> bytes:
    _exact_keys(descriptor, {"path", "sha256", "bytes", "kind"}, "blob descriptor")
    if expected_kind is not None:
        require(descriptor["kind"] == expected_kind, "blob kind mismatch")
    require(HEX64.fullmatch(descriptor["sha256"] or "") is not None, "invalid blob SHA-256")
    path = strict_relative_path(root, descriptor["path"], "blob path")
    require(path.parent == root / "blobs", "blob is outside the content-addressed store")
    require(path.name == f"{descriptor['sha256']}.bin", "blob path is not content-addressed")
    require(path.exists() and not path.is_symlink(), "blob is missing or symlinked")
    info = path.stat(follow_symlinks=False)
    require(
        stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_mode & 0o222 == 0,
        "blob is not a sealed singly linked regular file",
    )
    raw = path.read_bytes()
    require(len(raw) == descriptor["bytes"], "blob byte count mismatch")
    require(sha256_bytes(raw) == descriptor["sha256"], "blob digest mismatch")
    return raw


def utc_now_text() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
