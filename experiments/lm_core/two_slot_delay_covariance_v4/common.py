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
PREREG_PATH = ROOT / "docs/TWO_SLOT_DELAY_COVARIANCE_V4_PREREG_DRAFT_2026-08-20.md"
MANIFEST_PATH = ROOT / "docs/TWO_SLOT_DELAY_COVARIANCE_V4_SEED_MANIFEST_DRAFT_2026-08-20.jsonl"
CHECKER_PATH = HERE / "check_freeze.py"
RUNNER_PATH = HERE / "runner.py"
VALIDATOR_PATH = HERE / "validate_results.py"
MODEL_PATH = HERE / "model.py"
LOCK_PATH = HERE / "requirements-science.lock"
AUTH_SCHEMA_PATH = HERE / "execution_authorization.schema.json"
README_PATH = HERE / "README.md"
TEST_INIT_PATH = HERE / "tests/__init__.py"
TEST_PATH = HERE / "tests/test_v4_runner.py"
EXACT_RUNTIME_PATH = ROOT / "experiments/lm_core/run_exact_python.sh"

AUTH_SCHEMA = "two-slot-delay-covariance-v4-engineering-authority-envelope-v2"
AUTH_CLAIM_ID = "two-slot-delay-covariance-v4-engineering-authority-envelope-v2"
AUTH_SUCCESSOR_CLAIM_ID = "two-slot-ep-v4-noncircular-authorization-source-successor-only"
SCIENTIFIC_CLAIM_ID = "two-slot-delay-covariance-v4-scientific-execution-v2"
LEASE_SCHEMA = "two-slot-delay-covariance-v4-lease-consumption-v2"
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
RUNNER_SOURCE_AUTHORITY = {
    "work_id": "lmw2-932e54ed8357e50f44547afe454726fc",
    "work_spec_sha256": "db853daf71f0d08572f412a1eb65c10663a55f1f9817216a43ff6947ef4fd9ac",
    "decision_sha256": "a78f7deac0a989c1ade45da5b63dc61f810d0933633f31499fd4db7f78cbf592",
}
FORMAL_BASIS_AUTHORITY = {
    "work_id": "lmw2-c53d99e0e8e3e94ed47cc920ea3461c1",
    "work_spec_sha256": "c5842e1bdd642cae1fa32d97a4897d623d0bcfcc5d5cbfa9edf4fb7ff77eec4e",
    "decision_sha256": "0d5c924097595946d741a070aad26fce3bc297094178a4be7dfbda5a57ed94de",
}
REQUIRED_BASE_AUTHORITIES = [RUNNER_SOURCE_AUTHORITY, FORMAL_BASIS_AUTHORITY]
FAILED_PREDECESSOR = {
    "work_id": "lmw2-925beb8c8ed53b91396edfc4f05f4b8a",
    "work_spec_sha256": "2cf33718e8b89827ec2467c2d5329ad9ef609541b41ad2bfd147e7a49eb580ca",
    "candidate_sha256": "e436057d94aa1243d28db4035bbb775830d4d5c83923263c0e905c0b40f9e16a",
    "candidate_file_sha256": "9ad715e14144efb8c2aef03a80c3c0407a9747b59947c2abef7a376c4b7ae854",
    "focused_receipt_sha256": "b5316b8e11c9a5ee2b1c7b541fbaee31bfa0b5dbb45be6438be36e5b97a68549",
    "closed_tip": "2f6247e4b5ccadc3d298b1bbc3692d69360bfab3",
    "credit": False,
    "failure": "ambient Python 3.14 lacked NumPy; eight of fourteen synthetic tests failed",
}
EXACT_RUNTIME = {
    "wrapper_path": "experiments/lm_core/run_exact_python.sh",
    "wrapper_sha256": "1be600491a5b4e6fa5382bfea4cff5f0d120313739d7f72be0ac397e17746de6",
    "wrapper_bytes": 1433,
    "python_sha256": "7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2",
}
SCIENTIFIC_REQUIRED_REVIEWS = ["contract", "prereg", "software", "result"]
OUTPUT_ROOT_RELATIVE = "experiments/lm_core/results/two_slot_delay_covariance_v4"
LEASE_ROOT_RELATIVE = "experiments/lm_core/execution_leases/two_slot_delay_covariance_v4"
MAX_LEASE_SECONDS = 172800
MAX_OUTPUT_BYTES = 16_000_000_000
RESEARCH_ENVIRONMENT_SHA256 = "42fe4e9f1d758c56dee4bfb7ebe608ba376bde88e6c1e697b4108aa290845deb"
LAUNCH_ENV_KEYS = (
    "EP_V4_ENGINEERING_DECISION_SHA256",
    "EP_V4_SCIENTIFIC_DISPLAY_ID",
    "EP_V4_LEASE_ID",
    "EP_V4_LEASE_NONCE",
    "EP_V4_LEASE_NOT_BEFORE_UTC",
    "EP_V4_LEASE_EXPIRES_AT_UTC",
)
THREAD_ENVIRONMENT = {
    "OMP_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "VECLIB_MAXIMUM_THREADS": "1",
    "NUMEXPR_NUM_THREADS": "1",
}
SCIENTIFIC_LAUNCHER = (
    "import pathlib,runpy,sys;root=pathlib.Path.cwd();"
    "auth=(root/sys.argv[1]).resolve();out=(root/sys.argv[3]).resolve();"
    "sys.argv=[sys.argv[0],'--scientific','--authorization',str(auth),"
    "'--authorization-sha256',sys.argv[2],'--out-dir',str(out)];"
    "runpy.run_path(str(root/'experiments/lm_core/two_slot_delay_covariance_v4/runner.py'),"
    "run_name='__main__')"
)
ENGINEERING_CLAIM_MAXIMUM = (
    "A credit-false static engineering envelope for at most one later governed V4 "
    "scientific WorkSpec; this envelope alone authorizes no execution or scientific seed use."
)
SCIENTIFIC_CLAIM_MAXIMUM = (
    "One governed execution of the frozen finite five-label reciprocal two-slot toy."
)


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


_ROUTER_WORK_CHECK_CACHE: dict[tuple[str, str | None], dict[str, Any]] = {}


def _check_work_via_foundationctl(
    work_id: str,
    *,
    object_sha: str | None = None,
) -> dict[str, Any]:
    """Use the policy-bound command router for current v2 authority checks.

    The activation certificate intentionally binds an older ``foundationctl``.
    Current routers are accepted only by the exact Git-bound recovery bridge in
    ``foundationctl``; importing ``work_objects.py`` directly bypasses that
    bridge and therefore rejects the same clean repository.  Keep EP V4 on the
    supported authority path instead of duplicating or weakening recovery here.
    """

    key = (work_id, object_sha)
    cached = _ROUTER_WORK_CHECK_CACHE.get(key)
    if cached is not None:
        return cached
    argv = [
        str(ROOT / "foundationctl"),
        "lm-work-object-check",
        "--work",
        work_id,
    ]
    if object_sha is not None:
        argv.extend(["--object-sha", object_sha])
    completed = subprocess.run(
        argv,
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(
        completed.returncode == 0,
        f"policy-bound authority check failed for {work_id} (exit {completed.returncode})",
    )
    try:
        checked = json.loads(completed.stdout)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise V4Error(f"policy-bound authority check returned invalid JSON for {work_id}") from exc
    require(isinstance(checked, dict), "policy-bound authority check is not an object")
    require(checked.get("work_id") == work_id, "policy-bound authority check work_id mismatch")
    require(
        checked.get("object_sha256") == object_sha,
        "policy-bound authority check object target mismatch",
    )
    _ROUTER_WORK_CHECK_CACHE[key] = checked
    return checked


def _decision_path(identity: Mapping[str, Any]) -> str:
    return (
        "program/living_mind/work_objects/"
        f"{identity['work_id']}/decision/{identity['decision_sha256']}.json"
    )


def _work_spec_path(work_id: str, work_spec_sha256: str) -> Path:
    return (
        ROOT
        / "program/living_mind/work_objects"
        / work_id
        / "work_spec"
        / f"{work_spec_sha256}.json"
    )


def _expected_bindings(static: Mapping[str, Any]) -> dict[str, Any]:
    freeze = static["freeze"]
    implementation_paths = (
        README_PATH,
        Path(__file__).resolve(),
        AUTH_SCHEMA_PATH,
        MODEL_PATH,
        RUNNER_PATH,
        TEST_INIT_PATH,
        TEST_PATH,
        VALIDATOR_PATH,
        CHECKER_PATH,
    )
    return {
        "freeze_path": str(FREEZE_PATH.relative_to(ROOT)),
        "freeze_sha256": sha256_file(FREEZE_PATH),
        "prereg_path": str(PREREG_PATH.relative_to(ROOT)),
        "prereg_sha256": sha256_file(PREREG_PATH),
        "seed_manifest_path": str(MANIFEST_PATH.relative_to(ROOT)),
        "seed_manifest_sha256": static["manifest_sha256"],
        "seed_manifest_rows": static["manifest_rows"],
        "seed_namespace": freeze["seed_contract"]["namespace"],
        "unit_ids": freeze["seed_contract"]["unit_ids"],
        "implementation_sha256_by_path": {
            str(path.relative_to(ROOT)): sha256_file(path) for path in implementation_paths
        },
        "lock_path": str(LOCK_PATH.relative_to(ROOT)),
        "lock_sha256": sha256_file(LOCK_PATH),
        "raw_phase_tolerance": 1e-12,
        "max_output_bytes": MAX_OUTPUT_BYTES,
    }


def _validate_source_authority_identities(value: Any) -> list[dict[str, str]]:
    require(isinstance(value, list) and len(value) == 3, "engineering envelope must bind exactly three source authorities")
    identities: list[dict[str, str]] = []
    for index, row in enumerate(value):
        require(isinstance(row, dict), f"source authority[{index}] is not an object")
        _exact_keys(row, {"work_id", "work_spec_sha256", "decision_sha256"}, f"source authority[{index}]")
        require(WORK_ID.fullmatch(row["work_id"] or "") is not None, f"source authority[{index}] work_id is invalid")
        require(HEX64.fullmatch(row["work_spec_sha256"] or "") is not None, f"source authority[{index}] WorkSpec is invalid")
        require(HEX64.fullmatch(row["decision_sha256"] or "") is not None, f"source authority[{index}] Decision is invalid")
        identities.append(dict(row))
    require(
        identities == sorted(identities, key=lambda row: row["work_id"]),
        "source authorities are not deterministically ordered",
    )
    require(len({row["work_id"] for row in identities}) == 3, "source authority work IDs are not unique")
    require(
        all(base in identities for base in REQUIRED_BASE_AUTHORITIES),
        "engineering envelope omits the frozen runner or formal authority",
    )
    return identities


def _validate_engineering_envelope(value: Mapping[str, Any]) -> dict[str, Any]:
    """Validate the acyclic static envelope; it deliberately contains no own Decision."""

    circular = {
        "work_id",
        "work_spec_sha256",
        "decision_sha256",
        "decision_path",
        "candidate_sha256",
        "review_sha256",
    }
    require(not (set(value) & circular), "engineering envelope contains circular future authority")
    _exact_keys(
        value,
        {
            "schema",
            "engineering_authority_only",
            "execution_authorized",
            "scientific_seed_use_authorized",
            "credit",
            "one_shot",
            "envelope_id",
            "required_claim_id",
            "required_source_authorities",
            "failed_predecessor",
            "launch_nonce_sha256",
            "bindings",
            "exact_runtime",
            "environment",
            "launch_policy",
            "claim_ceiling",
            "envelope_sha256",
        },
        "engineering authority envelope",
    )
    require(value["schema"] == AUTH_SCHEMA, "wrong engineering envelope schema")
    require(value["engineering_authority_only"] is True, "envelope is not engineering-only")
    require(value["execution_authorized"] is False, "engineering envelope falsely self-authorizes execution")
    require(
        value["scientific_seed_use_authorized"] is False,
        "engineering envelope falsely self-authorizes scientific seeds",
    )
    require(value["credit"] is False, "engineering envelope cannot grant scientific credit")
    require(value["one_shot"] is True, "engineering envelope is not one-shot")
    require(SAFE_ID.fullmatch(value["envelope_id"] or "") is not None, "invalid envelope ID")
    require(value["required_claim_id"] == AUTH_CLAIM_ID, "wrong engineering authority claim ID")
    _validate_source_authority_identities(value["required_source_authorities"])
    require(value["failed_predecessor"] == FAILED_PREDECESSOR, "failed predecessor scar drifted")
    require(
        HEX64.fullmatch(value["launch_nonce_sha256"] or "") is not None,
        "launch nonce commitment is not lowercase SHA-256",
    )
    embedded = value["envelope_sha256"]
    require(HEX64.fullmatch(embedded or "") is not None, "invalid embedded envelope digest")
    preimage = dict(value)
    preimage.pop("envelope_sha256")
    require(jcs_sha256(preimage) == embedded, "engineering envelope self-digest mismatch")

    static = validate_static_contract(hostile=True)
    bindings = value["bindings"]
    _exact_keys(
        bindings,
        {
            "freeze_path",
            "freeze_sha256",
            "prereg_path",
            "prereg_sha256",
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
        "engineering envelope bindings",
    )
    require(bindings == _expected_bindings(static), "engineering envelope static bindings drifted")
    require(value["exact_runtime"] == EXACT_RUNTIME, "engineering envelope exact runtime drifted")
    require(
        EXACT_RUNTIME_PATH.is_file()
        and not EXACT_RUNTIME_PATH.is_symlink()
        and stat.S_IMODE(EXACT_RUNTIME_PATH.stat().st_mode) == 0o755
        and EXACT_RUNTIME_PATH.stat().st_size == EXACT_RUNTIME["wrapper_bytes"]
        and sha256_file(EXACT_RUNTIME_PATH) == EXACT_RUNTIME["wrapper_sha256"],
        "exact runtime wrapper bytes drifted",
    )
    require(value["environment"] == EXPECTED_ENVIRONMENT, "engineering envelope environment drifted")
    require(
        value["launch_policy"]
        == {
            "scientific_claim_id": SCIENTIFIC_CLAIM_ID,
            "scientific_gate": "scientific",
            "resource_class": "experiment_heavy",
            "required_review_kinds": SCIENTIFIC_REQUIRED_REVIEWS,
            "require_immutable_run_receipt": True,
            "require_separate_executor": True,
            "max_lease_seconds": MAX_LEASE_SECONDS,
            "lease_nonce_hex_bytes": 32,
            "output_root": OUTPUT_ROOT_RELATIVE,
            "lease_claim_root": LEASE_ROOT_RELATIVE,
            "max_output_bytes": MAX_OUTPUT_BYTES,
        },
        "engineering envelope launch policy drifted",
    )
    freeze = static["freeze"]
    require(
        value["claim_ceiling"]
        == {
            "engineering_maximum": ENGINEERING_CLAIM_MAXIMUM,
            "scientific_maximum": SCIENTIFIC_CLAIM_MAXIMUM,
            "forbidden": freeze["claim_ceiling"]["forbidden"],
        },
        "engineering envelope claim ceiling drifted",
    )
    return dict(value)


def _validate_engineering_authority_records(
    authorization_relative: str,
    authorization_raw: bytes,
    value: Mapping[str, Any],
    work: Mapping[str, Any],
    candidate: Mapping[str, Any],
    decision: Mapping[str, Any],
) -> None:
    """Bind the envelope to a completed engineering lineage without self-reference."""

    work_id = str(work.get("work_id"))
    work_sha = str(work.get("object_sha256"))
    decision_sha = str(decision.get("object_sha256"))
    candidate_sha = str(candidate.get("object_sha256"))
    require(work.get("gate") == "engineering", "authority envelope WorkSpec is not engineering")
    controls = work.get("controls", {})
    require(controls.get("require_clean_main_candidate") is True, "authority WorkSpec lacks clean-main custody")
    require(controls.get("require_immutable_run_receipt") is False, "authority WorkSpec is not static engineering")
    require(controls.get("require_separate_executor") is False, "authority WorkSpec incorrectly claims a scientific executor")
    require(controls.get("required_review_kinds") == ["software"], "authority WorkSpec review policy drifted")
    require(
        controls.get("scheduling", {}).get("resource_class") == "infrastructure",
        "authority WorkSpec resource class is not infrastructure",
    )
    source_authorities = _validate_source_authority_identities(value["required_source_authorities"])
    require(work.get("dependencies") == source_authorities, "authority WorkSpec dependencies drifted")
    successor_authorities = [row for row in source_authorities if row not in REQUIRED_BASE_AUTHORITIES]
    require(len(successor_authorities) == 1, "authority envelope has no unique source-successor Decision")
    successor = successor_authorities[0]
    for identity in source_authorities:
        source_work = _validate_governance_object(
            _work_spec_path(identity["work_id"], identity["work_spec_sha256"]),
            "work_spec",
            identity["work_spec_sha256"],
        )
        source_decision_path = (
            ROOT
            / "program/living_mind/work_objects"
            / identity["work_id"]
            / "decision"
            / f"{identity['decision_sha256']}.json"
        )
        source_decision = _validate_governance_object(
            source_decision_path,
            "decision",
            identity["decision_sha256"],
        )
        require(source_work.get("work_id") == identity["work_id"], "source authority WorkSpec work_id mismatch")
        require(source_decision.get("work_id") == identity["work_id"], "source authority Decision work_id mismatch")
        require(
            source_decision.get("work_spec_sha256") == identity["work_spec_sha256"]
            and source_decision.get("disposition") == "complete",
            "source authority Decision is not complete for its WorkSpec",
        )
        try:
            checked_source = _check_work_via_foundationctl(
                identity["work_id"],
                object_sha=identity["decision_sha256"],
            )
        except Exception as exc:
            raise V4Error(f"source-authority closure is invalid: {exc}") from exc
        require(
            checked_source.get("verdict") == "PASS"
            and checked_source.get("projection", {}).get("stage") == "complete"
            and checked_source.get("projection", {}).get("blockers") == [],
            "source-authority closure is not complete and clean",
        )
        if identity == successor:
            effects = [
                effect
                for effect in source_decision.get("credit_effects", [])
                if isinstance(effect, dict)
                and effect.get("claim_id") == AUTH_SUCCESSOR_CLAIM_ID
                and effect.get("effect") == "grant"
            ]
            require(len(effects) == 1, "source-successor Decision lacks the exact authorization-source claim")
            required_successor_paths = {
                str(README_PATH.relative_to(ROOT)),
                str(Path(__file__).resolve().relative_to(ROOT)),
                str(AUTH_SCHEMA_PATH.relative_to(ROOT)),
                str(TEST_PATH.relative_to(ROOT)),
            }
            require(
                required_successor_paths <= set(effects[0].get("scope", {}).get("write_paths", [])),
                "source-successor Decision scope omits a corrected authorization artifact",
            )
            integration_commit = str(source_decision.get("integration_commit"))
            require(HEX40.fullmatch(integration_commit) is not None, "source-successor integration commit is invalid")
            for relative in required_successor_paths:
                shown_source = subprocess.run(
                    ["git", "show", f"{integration_commit}:{relative}"],
                    cwd=ROOT,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
                require(
                    shown_source.returncode == 0 and shown_source.stdout == (ROOT / relative).read_bytes(),
                    f"source-successor integration bytes drifted: {relative}",
                )
    claims = work.get("claim_ceiling", [])
    require(
        claims
        == [{"claim_id": AUTH_CLAIM_ID, "max_rung": 0, "statement": ENGINEERING_CLAIM_MAXIMUM}],
        "authority WorkSpec claim ceiling drifted",
    )
    require(candidate.get("work_id") == work_id, "authority Candidate work_id mismatch")
    require(candidate.get("work_spec_sha256") == work_sha, "authority Candidate WorkSpec mismatch")
    require(decision.get("work_id") == work_id, "authority Decision work_id mismatch")
    require(decision.get("work_spec_sha256") == work_sha, "authority Decision WorkSpec mismatch")
    require(decision.get("disposition") == "complete", "authority Decision is not complete")
    require(candidate_sha in decision.get("causal_inputs", []), "authority Decision omits Candidate causality")
    effects = [
        row
        for row in decision.get("credit_effects", [])
        if isinstance(row, dict)
        and row.get("claim_id") == AUTH_CLAIM_ID
        and row.get("effect") == "grant"
    ]
    require(len(effects) == 1, "authority Decision does not grant exactly one engineering claim")
    require(effects[0].get("scope") == work.get("scope"), "authority Decision scope differs from WorkSpec")

    inventory = [
        row
        for row in candidate.get("content_inventory", [])
        if isinstance(row, dict) and row.get("path") == authorization_relative
    ]
    require(len(inventory) == 1, "engineering envelope is not one exact Candidate inventory path")
    row = inventory[0]
    require(
        row.get("sha256") == sha256_bytes(authorization_raw)
        and row.get("bytes") == len(authorization_raw)
        and row.get("mode") == "100644"
        and row.get("change") in {"added", "modified"},
        "engineering envelope Candidate seal differs from supplied bytes",
    )
    require(
        authorization_relative in set(work.get("scope", {}).get("write_paths", [])),
        "authority WorkSpec does not write-authorize the engineering envelope",
    )
    candidate_commit = str(candidate.get("candidate_commit"))
    integration_commit = str(decision.get("integration_commit"))
    require(HEX40.fullmatch(candidate_commit) is not None, "authority Candidate commit is invalid")
    require(HEX40.fullmatch(integration_commit) is not None, "authority Decision integration commit is invalid")
    shown = subprocess.run(
        ["git", "show", f"{candidate_commit}:{authorization_relative}"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(shown.returncode == 0 and shown.stdout == authorization_raw, "authority Candidate bytes differ")
    ancestral = subprocess.run(
        ["git", "merge-base", "--is-ancestor", candidate_commit, integration_commit],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    require(ancestral.returncode == 0, "authority Candidate is not integrated by its Decision")
    try:
        checked = _check_work_via_foundationctl(work_id, object_sha=decision_sha)
    except Exception as exc:
        raise V4Error(f"engineering-authority closure is invalid: {exc}") from exc
    projection = checked.get("projection", {})
    launch = projection.get("launch_context", {})
    require(checked.get("verdict") == "PASS", "engineering-authority closure did not pass")
    require(projection.get("stage") == "complete", "engineering-authority work is not complete")
    require(projection.get("blockers") == [], "engineering-authority closure has blockers")
    require(launch.get("candidate_sha256") == candidate_sha, "engineering Candidate is not active")
    require(launch.get("decision_sha256") == decision_sha, "engineering Decision is not active")


def _discover_engineering_authority(
    authorization_relative: str,
    authorization_raw: bytes,
    value: Mapping[str, Any],
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Find the sole completed Candidate/Decision that adopted these exact envelope bytes."""

    candidates: list[tuple[dict[str, Any], Path]] = []
    root = ROOT / "program/living_mind/work_objects"
    for path in sorted(root.glob("lmw2-*/candidate/*.json")):
        raw_candidate = load_json(path.resolve(), "candidate")
        inventory = raw_candidate.get("content_inventory", [])
        if any(
            isinstance(row, dict)
            and row.get("path") == authorization_relative
            and row.get("sha256") == sha256_bytes(authorization_raw)
            and row.get("bytes") == len(authorization_raw)
            for row in inventory
        ):
            candidate_sha = str(raw_candidate.get("object_sha256"))
            candidates.append((_validate_governance_object(path.resolve(), "candidate", candidate_sha), path))
    require(len(candidates) == 1, "engineering envelope has no unique governed Candidate")
    candidate, _ = candidates[0]
    work_id = str(candidate.get("work_id"))
    work_sha = str(candidate.get("work_spec_sha256"))
    require(WORK_ID.fullmatch(work_id) is not None, "engineering Candidate work_id is invalid")
    require(HEX64.fullmatch(work_sha) is not None, "engineering Candidate WorkSpec is invalid")
    work = _validate_governance_object(_work_spec_path(work_id, work_sha), "work_spec", work_sha)

    try:
        checked = _check_work_via_foundationctl(work_id, object_sha=decision_sha)
    except Exception as exc:
        raise V4Error(f"engineering-authority closure is invalid: {exc}") from exc
    projection = checked.get("projection", {})
    decision_sha = str(projection.get("launch_context", {}).get("decision_sha256"))
    require(HEX64.fullmatch(decision_sha) is not None, "engineering authority has no terminal Decision")
    decision_path = root / work_id / "decision" / f"{decision_sha}.json"
    decision = _validate_governance_object(decision_path, "decision", decision_sha)
    _validate_engineering_authority_records(
        authorization_relative,
        authorization_raw,
        value,
        work,
        candidate,
        decision,
    )
    return work, candidate, decision


@dataclass(frozen=True)
class ScientificLaunch:
    engineering_decision_sha256: str
    scientific_display_id: str
    lease_id: str
    nonce: str
    not_before_utc: str
    expires_at_utc: str


def _scientific_launch_from_environment(environment: Mapping[str, str] | None = None) -> ScientificLaunch:
    source = os.environ if environment is None else environment
    missing = [key for key in LAUNCH_ENV_KEYS if not source.get(key)]
    require(not missing, f"scientific WorkSpec launch environment is incomplete: {missing}")
    return ScientificLaunch(
        engineering_decision_sha256=str(source["EP_V4_ENGINEERING_DECISION_SHA256"]),
        scientific_display_id=str(source["EP_V4_SCIENTIFIC_DISPLAY_ID"]),
        lease_id=str(source["EP_V4_LEASE_ID"]),
        nonce=str(source["EP_V4_LEASE_NONCE"]),
        not_before_utc=str(source["EP_V4_LEASE_NOT_BEFORE_UTC"]),
        expires_at_utc=str(source["EP_V4_LEASE_EXPIRES_AT_UTC"]),
    )


def _validate_launch_identity(
    launch: ScientificLaunch,
    engineering_decision: Mapping[str, Any],
    scientific_work: Mapping[str, Any],
) -> None:
    require(
        HEX64.fullmatch(launch.engineering_decision_sha256) is not None,
        "invalid engineering Decision identity",
    )
    require(
        launch.engineering_decision_sha256 == engineering_decision.get("object_sha256"),
        "scientific WorkSpec names the wrong engineering Decision",
    )
    require(SAFE_ID.fullmatch(launch.scientific_display_id) is not None, "invalid scientific display ID")
    require(
        scientific_work.get("display_id") == launch.scientific_display_id,
        "wrong scientific WorkSpec display ID",
    )


def _validate_lease(
    launch: ScientificLaunch,
    value: Mapping[str, Any],
    *,
    expected_output: Path | None,
    post_execution: bool,
) -> tuple[dict[str, str], Path, Path]:
    require(SAFE_ID.fullmatch(launch.lease_id) is not None, "invalid lease ID")
    require(HEX64.fullmatch(launch.nonce) is not None, "lease nonce must be 32 lowercase-hex bytes")
    require(
        sha256_bytes(launch.nonce.encode("ascii")) == value["launch_nonce_sha256"],
        "lease nonce does not open the engineering envelope commitment",
    )
    require(launch.lease_id == f"ep-v4-{launch.nonce}", "lease ID is not derived from its nonce")
    require(
        launch.not_before_utc.endswith("Z") and launch.expires_at_utc.endswith("Z"),
        "lease timestamps must use canonical UTC Z spelling",
    )
    try:
        not_before = datetime.fromisoformat(launch.not_before_utc.replace("Z", "+00:00"))
        expires = datetime.fromisoformat(launch.expires_at_utc.replace("Z", "+00:00"))
    except (TypeError, ValueError) as exc:
        raise V4Error("lease timestamps are not ISO-8601") from exc
    require(not_before.tzinfo is not None and expires.tzinfo is not None, "lease timestamps must be timezone-aware")
    require(
        not_before.utcoffset().total_seconds() == 0 and expires.utcoffset().total_seconds() == 0,
        "lease timestamps must be UTC",
    )
    require(
        expires > not_before and (expires - not_before).total_seconds() <= MAX_LEASE_SECONDS,
        "lease window exceeds 48 hours",
    )
    if not post_execution:
        require(not_before <= datetime.now(timezone.utc) < expires, "execution lease is not currently live")
    lease = {
        "lease_id": launch.lease_id,
        "nonce": launch.nonce,
        "not_before_utc": launch.not_before_utc,
        "expires_at_utc": launch.expires_at_utc,
        "output_directory": f"{OUTPUT_ROOT_RELATIVE}/{launch.nonce}",
        "lease_claim_path": f"{LEASE_ROOT_RELATIVE}/{launch.nonce}.json",
    }
    output = strict_relative_path(ROOT, lease["output_directory"], "output_directory")
    claim = strict_relative_path(ROOT, lease["lease_claim_path"], "lease_claim_path")
    require(output != claim and output not in claim.parents and claim not in output.parents, "output and lease claim paths overlap")
    if expected_output is not None:
        require(output == expected_output.resolve(strict=False), "CLI output path differs from scientific WorkSpec")
    return lease, output, claim


def _expected_scientific_argv(
    launch: ScientificLaunch,
    authorization_relative: str,
    authorization_sha256: str,
    output_relative: str,
) -> list[str]:
    launch_environment = {
        "EP_V4_ENGINEERING_DECISION_SHA256": launch.engineering_decision_sha256,
        "EP_V4_SCIENTIFIC_DISPLAY_ID": launch.scientific_display_id,
        "EP_V4_LEASE_ID": launch.lease_id,
        "EP_V4_LEASE_NONCE": launch.nonce,
        "EP_V4_LEASE_NOT_BEFORE_UTC": launch.not_before_utc,
        "EP_V4_LEASE_EXPIRES_AT_UTC": launch.expires_at_utc,
    }
    return [
        "/usr/bin/env",
        *(f"{key}={launch_environment[key]}" for key in LAUNCH_ENV_KEYS),
        *(f"{key}={value}" for key, value in THREAD_ENVIRONMENT.items()),
        EXACT_RUNTIME["wrapper_path"],
        "-c",
        SCIENTIFIC_LAUNCHER,
        authorization_relative,
        authorization_sha256,
        output_relative,
    ]


def _validate_scientific_work_spec(
    work: Mapping[str, Any],
    launch: ScientificLaunch,
    engineering_work: Mapping[str, Any],
    engineering_decision: Mapping[str, Any],
    authorization_relative: str,
    authorization_sha256: str,
    value: Mapping[str, Any],
    lease: Mapping[str, str],
) -> None:
    _validate_launch_identity(launch, engineering_decision, work)
    require(work.get("gate") == "scientific", "launch WorkSpec is not scientific")
    controls = work.get("controls", {})
    require(controls.get("require_clean_main_candidate") is True, "scientific WorkSpec lacks clean-main custody")
    require(controls.get("require_immutable_run_receipt") is True, "scientific WorkSpec lacks an immutable RunReceipt")
    require(controls.get("require_separate_executor") is True, "scientific WorkSpec lacks a separate executor")
    require(
        controls.get("required_review_kinds") == SCIENTIFIC_REQUIRED_REVIEWS,
        "scientific WorkSpec review policy drifted",
    )
    require(
        controls.get("scheduling", {}).get("resource_class") == "experiment_heavy",
        "scientific WorkSpec is not scheduler-classed experiment_heavy",
    )
    engineering_dependency = {
        "work_id": engineering_work["work_id"],
        "work_spec_sha256": engineering_work["object_sha256"],
        "decision_sha256": engineering_decision["object_sha256"],
    }
    require(work.get("dependencies") == [engineering_dependency], "scientific WorkSpec does not depend only on the engineering Decision")
    claims = work.get("claim_ceiling", [])
    require(
        claims
        == [{"claim_id": SCIENTIFIC_CLAIM_ID, "max_rung": 0, "statement": SCIENTIFIC_CLAIM_MAXIMUM}],
        "scientific WorkSpec claim ceiling drifted",
    )
    scientific_work_id = str(work.get("work_id"))
    scientific_work_spec_sha256 = str(work.get("object_sha256"))
    require(WORK_ID.fullmatch(scientific_work_id) is not None, "scientific WorkSpec work_id is invalid")
    require(HEX64.fullmatch(scientific_work_spec_sha256) is not None, "scientific WorkSpec digest is invalid")
    receipt_root = f"experiments/lm_core/reconciliation/v2_receipts/{scientific_work_id}"
    require(
        set(work.get("scope", {}).get("write_paths", []))
        == {lease["output_directory"], lease["lease_claim_path"], receipt_root},
        "scientific WorkSpec write scope is not the exact output/lease/receipt envelope",
    )
    bindings = value["bindings"]
    required_reads = {
        authorization_relative,
        bindings["freeze_path"],
        bindings["prereg_path"],
        bindings["seed_manifest_path"],
        bindings["lock_path"],
        EXACT_RUNTIME["wrapper_path"],
        *bindings["implementation_sha256_by_path"],
        _decision_path(
            {
                "work_id": engineering_work["work_id"],
                "decision_sha256": engineering_decision["object_sha256"],
            }
        ),
    }
    require(
        required_reads <= set(work.get("scope", {}).get("read_paths", [])),
        "scientific WorkSpec read scope omits a bound launch input",
    )
    commands = work.get("exact_commands", [])
    require(len(commands) == 1, "scientific WorkSpec must have exactly one command")
    command = commands[0]
    require(command.get("cwd") == ".", "scientific WorkSpec cwd drifted")
    require(command.get("command_id") == "RUN_EP_V4_SCIENTIFIC_EXACT", "scientific command ID drifted")
    require(command.get("environment_sha256") == RESEARCH_ENVIRONMENT_SHA256, "scientific executor environment drifted")
    require(
        command.get("argv")
        == _expected_scientific_argv(
            launch,
            authorization_relative,
            authorization_sha256,
            lease["output_directory"],
        ),
        "scientific WorkSpec exact command does not bind the authority/lease/output tuple",
    )


def _discover_scientific_work_spec(
    launch: ScientificLaunch,
    engineering_work: Mapping[str, Any],
    engineering_decision: Mapping[str, Any],
    authorization_relative: str,
    authorization_sha256: str,
    value: Mapping[str, Any],
    lease: Mapping[str, str],
) -> dict[str, Any]:
    """Select one later WorkSpec without asking it to embed its own digest."""

    matches: list[dict[str, Any]] = []
    root = ROOT / "program/living_mind/work_objects"
    for path in sorted(root.glob("lmw2-*/work_spec/*.json")):
        raw = load_json(path.resolve(), "work_spec")
        if raw.get("display_id") != launch.scientific_display_id:
            continue
        work_sha = str(raw.get("object_sha256"))
        work = _validate_governance_object(path.resolve(), "work_spec", work_sha)
        _validate_scientific_work_spec(
            work,
            launch,
            engineering_work,
            engineering_decision,
            authorization_relative,
            authorization_sha256,
            value,
            lease,
        )
        matches.append(work)
    require(len(matches) == 1, "scientific display ID does not select one exact WorkSpec")
    return matches[0]


@dataclass(frozen=True)
class Authorization:
    path: Path
    sha256: str
    value: dict[str, Any]
    work_spec: dict[str, Any]
    decision: dict[str, Any]
    output_path: Path
    lease_claim_path: Path


def _lease_claim(authorization: Authorization) -> dict[str, Any]:
    return {
        "schema": LEASE_SCHEMA,
        "authorization_id": authorization.value["authorization_id"],
        "authorization_sha256": authorization.sha256,
        "lease_id": authorization.value["lease"]["lease_id"],
        "lease_nonce": authorization.value["lease"]["nonce"],
        "engineering_work_id": authorization.value["engineering_work_id"],
        "engineering_work_spec_sha256": authorization.value["engineering_work_spec_sha256"],
        "engineering_decision_sha256": authorization.value["decision_sha256"],
        "work_id": authorization.value["work_id"],
        "work_spec_sha256": authorization.value["work_spec_sha256"],
        "output_directory": authorization.value["lease"]["output_directory"],
        "seed_manifest_sha256": authorization.value["bindings"]["seed_manifest_sha256"],
        "authority": "engineering-decision-plus-scientific-work-spec-one-shot-no-credit",
    }


def validate_authorization(
    authorization_path: Path,
    authorization_sha256: str,
    *,
    expected_output: Path | None = None,
    verify_runtime_environment: bool = True,
    post_execution: bool = False,
) -> Authorization:
    """Validate an acyclic engineering envelope plus a live scientific WorkSpec.

    The tracked envelope never names its own future Candidate, Review, or Decision.
    Its completed engineering Decision is discovered from exact Candidate custody.
    A later scientific WorkSpec then names that already-complete Decision and binds
    the one-shot nonce, lease interval, exact command, output, and RunReceipt policy.
    """

    require(HEX64.fullmatch(authorization_sha256) is not None, "authorization SHA-256 must be lowercase hex")
    authorization_path = authorization_path.resolve(strict=True)
    raw = authorization_path.read_bytes()
    require(sha256_bytes(raw) == authorization_sha256, "engineering envelope file SHA-256 mismatch")
    envelope = _validate_engineering_envelope(load_json(authorization_path, "engineering authority envelope"))
    try:
        authorization_relative = authorization_path.relative_to(ROOT).as_posix()
    except ValueError as exc:
        raise V4Error("engineering authority envelope must be a repository-scoped governed path") from exc
    head_copy = subprocess.run(
        ["git", "show", f"HEAD:{authorization_relative}"],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(head_copy.returncode == 0 and head_copy.stdout == raw, "engineering envelope is not tracked byte-exact at HEAD")
    engineering_work, _, engineering_decision = _discover_engineering_authority(
        authorization_relative,
        raw,
        envelope,
    )
    launch = _scientific_launch_from_environment()
    lease, output, claim = _validate_lease(
        launch,
        envelope,
        expected_output=expected_output,
        post_execution=post_execution,
    )
    work = _discover_scientific_work_spec(
        launch,
        engineering_work,
        engineering_decision,
        authorization_relative,
        authorization_sha256,
        envelope,
        lease,
    )
    try:
        checked = _check_work_via_foundationctl(
            str(work["work_id"]),
            object_sha=str(work["object_sha256"]),
        )
    except Exception as exc:
        raise V4Error(f"scientific WorkSpec closure is invalid: {exc}") from exc
    projection = checked.get("projection", {})
    require(checked.get("verdict") == "PASS", "scientific WorkSpec closure did not pass")
    require(projection.get("stage") == "execution_ready", "scientific WorkSpec is not execution-ready")
    require(projection.get("blockers") == [], "scientific WorkSpec closure has blockers")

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
            **THREAD_ENVIRONMENT,
        }
        mismatch = {key: os.environ.get(key) for key, expected in required_env.items() if os.environ.get(key) != expected}
        require(not mismatch, f"INVALID-ENVIRONMENT variables: {mismatch!r}")

    runtime_value = dict(envelope)
    runtime_value.update(
        {
            "authorization_id": envelope["envelope_id"],
            "engineering_work_id": engineering_work["work_id"],
            "engineering_work_spec_sha256": engineering_work["object_sha256"],
            "work_id": work["work_id"],
            "work_spec_sha256": work["object_sha256"],
            "decision_sha256": launch.engineering_decision_sha256,
            "lease": lease,
        }
    )
    authorization = Authorization(
        authorization_path,
        authorization_sha256,
        runtime_value,
        work,
        engineering_decision,
        output,
        claim,
    )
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
        require(claim.read_bytes() == jcs_bytes(_lease_claim(authorization)) + b"\n", "lease consumption receipt differs")
    else:
        require(not output.exists(), "authorized output path already exists")
        require(not claim.exists(), "one-shot lease was already consumed")
    return authorization


def consume_lease(authorization: Authorization) -> dict[str, Any]:
    claim = _lease_claim(authorization)
    raw = jcs_bytes(claim) + b"\n"
    path = authorization.lease_claim_path
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    require(
        path.parent.is_dir() and not path.parent.is_symlink(),
        "lease-claim parent is unavailable",
    )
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
    try:
        relative = path.relative_to(ROOT).as_posix()
    except ValueError:
        relative = str(path)
    return {**claim, "path": relative, "sha256": sha256_bytes(raw), "bytes": len(raw)}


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
