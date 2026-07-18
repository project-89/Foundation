#!/usr/bin/env python3
"""V3.3 checker-only verification of the inherited immutable v3.2 cohort.

No runner is present or authorized in this version. The full mode reads the
preserved v3.2 cohort, verifies all inherited identities, runs direct mutants
only in fresh temporary clones, and proves the official cohort unchanged. The
early write-controls mode exercises every content-write site without reading
the cohort. This checker grants no runtime, production, or rung credit.
"""

from __future__ import annotations

import argparse
import ast
import copy
import hashlib
import json
import pathlib as pathlib_module
import platform
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath
from typing import Any, Callable


SCHEMA = "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-3-CHECKER-CERTIFICATE-V1"
PASS_TOKEN = "ENGINE-PROJECTED-PAIR-ADAPTER-V3-3-CHECKER-CERTIFICATE-PASS"
WRITE_CONTROL_PASS_TOKEN = "ENGINE-PROJECTED-PAIR-ADAPTER-V3-3-WRITE-CONTROLS-PASS"
DIRECTORY = Path(__file__).resolve().parent
V3_2_DIRECTORY = DIRECTORY.parent / "engine_projected_pair_adapter_v3_2_evidence"
RUNNER = V3_2_DIRECTORY / "candidate_bound_evidence_runner_v3_2.sh"
V3_2_CHECKER = V3_2_DIRECTORY / "engine_projected_pair_adapter_v3_2_evidence_cert.py"
V3_2_INVOCATION = V3_2_DIRECTORY / "invocation.json"
V3_2_PLAN = V3_2_DIRECTORY / "PRE_RUN_PLAN.md"
V3_2_PATH_CONTROLS = V3_2_DIRECTORY / "PATH_PROVENANCE_CONTROL_RESULTS.json"
INVOCATION = DIRECTORY / "invocation.json"
PLAN = DIRECTORY / "PRE_RUN_PLAN.md"
WRITE_CONTROLS = DIRECTORY / "WRITE_SITE_CONTROL_RESULTS.json"
OFFICIAL_CHECKER_STDOUT = DIRECTORY / "official_checker.stdout.txt"
OFFICIAL_CHECKER_STDERR = DIRECTORY / "official_checker.stderr.txt"
V2_DIRECTORY = DIRECTORY.parent / "engine_projected_pair_adapter_v2"
V2_PATCH = V2_DIRECTORY / "engine_projected_pair_adapter_v2.patch"

FOUNDATION_BASE_COMMIT = "019103351f9428de91476ecd273b0d3810266185"
FOUNDATION_BASE_TREE = "3f12c06192a6347d54c1e2a1e4dbaeac155bc2ad"
V3_2_SOURCE_COMMIT = "2c45d18d374d386d4a89d0544e9dd6ac802ed935"
V3_2_SOURCE_TREE = "5a38771be5bddb5662bcaa11e4ad2f25304ad2b4"
V3_2_RUNNER_SHA256 = "cae4c9f06b9ab89ce5acf7ef0696395a6e618fc35907e78a84453c1369ce0995"
V3_2_RUNNER_BYTES = 24823
V3_2_FAILED_CHECKER_SHA256 = "fd957d3423739da0342d362e4387fc664af4c3344a0a268e196f200fa4fefce0"
V3_2_FAILED_CHECKER_BYTES = 64014
V3_2_MANIFEST_SHA256 = "7466b99635371193d381b562ad6b97965bfe1b3d7e6d6128b8398438613f73a6"
V3_2_MANIFEST_BYTES = 10292
V3_2_COHORT_DIGEST = "b251bf6a8dde2a7f3b6d1db4afcbbffb4653124ac1bb8f6109a04a3ced412737"
V3_2_FAILED_STDOUT = "/tmp/foundation-pair-adapter-v3-2-checker-official.2c45d18.stdout.txt"
V3_2_FAILED_STDOUT_SHA256 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
V3_2_FAILED_STDOUT_BYTES = 0
V3_2_FAILED_STDERR = "/tmp/foundation-pair-adapter-v3-2-checker-official.2c45d18.stderr.txt"
V3_2_FAILED_STDERR_SHA256 = "42782f17b44ec613fe9c3367e8e1459992f94e29b06b3f5c2f81b71df6be939a"
V3_2_FAILED_STDERR_BYTES = 1857

CHECKER_RELATIVE = (
    "certs/finite_gibbs_ep/engine_projected_pair_adapter_v3_3_checker/"
    "engine_projected_pair_adapter_v3_3_checker.py"
)
V3_2_DIRECTORY_RELATIVE = (
    "certs/finite_gibbs_ep/engine_projected_pair_adapter_v3_2_evidence"
)
V3_2_SOURCE_FILES = {
    "path_controls": {
        "path": f"{V3_2_DIRECTORY_RELATIVE}/PATH_PROVENANCE_CONTROL_RESULTS.json",
        "sha256": "8f43c69957cc208ea67b766073afd2a608f3938820ef0d7e442af7aecf343a74",
        "bytes": 951,
    },
    "pre_run_plan": {
        "path": f"{V3_2_DIRECTORY_RELATIVE}/PRE_RUN_PLAN.md",
        "sha256": "ae2c33e8c68303e4c819b25ad1cdc0ab3a68d11fb903554b078bff857de8f4e7",
        "bytes": 5833,
    },
    "runner": {
        "path": f"{V3_2_DIRECTORY_RELATIVE}/candidate_bound_evidence_runner_v3_2.sh",
        "sha256": V3_2_RUNNER_SHA256,
        "bytes": V3_2_RUNNER_BYTES,
    },
    "failed_checker": {
        "path": f"{V3_2_DIRECTORY_RELATIVE}/engine_projected_pair_adapter_v3_2_evidence_cert.py",
        "sha256": V3_2_FAILED_CHECKER_SHA256,
        "bytes": V3_2_FAILED_CHECKER_BYTES,
    },
    "invocation": {
        "path": f"{V3_2_DIRECTORY_RELATIVE}/invocation.json",
        "sha256": "0f87ccae556abe8e5f45d77c679de4077be233a29d74013726be61bbb534a8f0",
        "bytes": 3608,
    },
}

HOST_PYTHON_LITERAL = "/Applications/Xcode.app/Contents/Developer/Library/Frameworks/Python3.framework/Versions/3.9/bin/python3.9"
HOST_PYTHON_SHA256 = "6b24be8ba00c4abc8b3e7e2620bd710e2cf7a4312d00c147f8f05fbb6f3d297a"
HOST_PYTHON_BYTES = 102352
HOST_PYTHON_VERSION = "3.9.6 (default, Jan  9 2026, 11:03:41) \n[Clang 17.0.0 (clang-1700.6.4.2)]"
HOST_PYTHON_FRAMEWORK = "/Applications/Xcode.app/Contents/Developer/Library/Frameworks/Python3.framework/Versions/3.9/Python3"
HOST_PYTHON_FRAMEWORK_SHA256 = "f74249b0751a9b831c9109d8ebc1a7a80b002e485dcf31216e4e4bdf346a54f8"
HOST_PYTHON_FRAMEWORK_BYTES = 5831984
HOST_PYTHON_PATHLIB = "/Applications/Xcode.app/Contents/Developer/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/pathlib.py"
HOST_PYTHON_PATHLIB_SHA256 = "6b33d2d55c09aa9c607a528003ed8fe154894afaa977ec554e0a858240412b72"
HOST_PYTHON_PATHLIB_BYTES = 53285
HOST_PYTHON_HEXVERSION = 50923248
HOST_PYTHON_CACHE_TAG = "cpython-39"
HOST_PYTHON_COMPILER = "Clang 17.0.0 (clang-1700.6.4.2)"
MODERN_PYTHON_LITERAL = "/Users/parzival/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3.12"
MODERN_PYTHON_SHA256 = "eb9d74b9c7cfdfb2c9b91614edb2c3607360ba46c5aa7fc4557b3a4a23e97cff"
MODERN_PYTHON_BYTES = 49968
MODERN_PYTHON_VERSION = "3.12.13 (main, Mar  3 2026, 15:35:03) [Clang 21.1.4 ]"
EXPECTED_WRITE_SITE_IDS = (
    "json-record",
    "inventory-lines",
    "environment-toolchain-cwd",
    "environment-toolchain-release",
    "environment-execution-cwd",
    "cargo-list-bytes",
)
EXECUTED_WRITE_SITE_IDS: set[str] = set()

BASE_COMMIT = "8fead7f0ab1a9170225e3b14f7ad38b9bba31f72"
BASE_TREE = "dbb0c371259e40b00e7e48ab98c400bc6f7f0294"
PATCH_SHA256 = "084b6648a17282e3c161a9e0d5347c49eb1dc02410529f372a8d3759c3f8c7aa"
PATCH_BYTES = 43889
CARGO_TOML_SHA256 = "9d4d89cc64ac25997fa47462c58acd5b21299dc6611ebc5f6aaf6d240b57f2f2"
CARGO_LOCK_SHA256 = "83ae7b6606a79324e7973e2b7fdda5c9da4f9021a2f0a9315d3ace0a4a7bbbdd"
TOOLCHAIN_SHA256 = "9cbde07377abdce69bc9580adb0315d52e2a09d6494a2005550a7e6733d9688b"
TOOLCHAIN_RELEASE = "1.90.0"
RUSTC_COMMIT = "1159e78c4747b02ef996e55082b704c09b970588"
CARGO_COMMIT = "840b83a10fb0e039a83f4d70ad032892c287570a"
SOURCE_REPOSITORY = "/Users/parzival/workspace/oneirocom/project89/wayfaring"
OFFICIAL_OUTPUT = "/tmp/foundation-pair-adapter-v3-2-evidence-official.976becd"
CANONICAL_SOURCE_REPOSITORY = "/Users/parzival/workspace/oneirocom/project89/wayfaring"
CANONICAL_OFFICIAL_OUTPUT = "/private/tmp/foundation-pair-adapter-v3-2-evidence-official.976becd"
FOUNDATION_ROOT = "/Users/parzival/.codex/worktrees/7804/foundation"
RUNNER_RELATIVE = (
    "certs/finite_gibbs_ep/engine_projected_pair_adapter_v3_2_evidence/"
    "candidate_bound_evidence_runner_v3_2.sh"
)
CERT_RELATIVE = (
    "certs/finite_gibbs_ep/engine_projected_pair_adapter_v3_2_evidence/"
    "engine_projected_pair_adapter_v3_2_evidence_cert.py"
)
EXPECTED_RUNNER_COMMAND = (
    f"cd {FOUNDATION_ROOT} && bash {RUNNER_RELATIVE} "
    f"{SOURCE_REPOSITORY} {OFFICIAL_OUTPUT}"
)
EXPECTED_REPLAY_COMMAND = (
    f"{EXPECTED_RUNNER_COMMAND} && python3 {CERT_RELATIVE} --cohort {OFFICIAL_OUTPUT}"
)
EXPECTED_LITERAL_ARGV = [RUNNER_RELATIVE, SOURCE_REPOSITORY, OFFICIAL_OUTPUT]
EXPECTED_LITERAL_PATHS = {
    "runner": RUNNER_RELATIVE,
    "source_git_repository": SOURCE_REPOSITORY,
    "output_directory": OFFICIAL_OUTPUT,
}
EXPECTED_CANONICAL_PATHS = {
    "runner": f"{FOUNDATION_ROOT}/{RUNNER_RELATIVE}",
    "source_git_repository": CANONICAL_SOURCE_REPOSITORY,
    "output_directory": CANONICAL_OFFICIAL_OUTPUT,
}
CANONICALIZATION = {
    "schema": "FOUNDATION-PHYSICAL-PATH-CANONICALIZATION-V1",
    "runner_rule": "launch-cwd-plus-literal-dir-then-cd-P-pwd-P-plus-basename",
    "source_rule": "git-show-toplevel-then-cd-P-pwd-P",
    "output_rule": "require-absent-then-mkdir-p-then-cd-P-pwd-P",
    "checker_rule": "strict-existing-resolution-equals-recorded-canonical",
    "comparison_rule": "resolution-equivalence-not-lexical-equality",
}
EXPECTED_LAUNCH = {
    "literal_working_directory": FOUNDATION_ROOT,
    "canonical_working_directory": FOUNDATION_ROOT,
}
PROVENANCE_KEYS = (
    "required_argument_count",
    "literal_argv",
    "literal_paths",
    "canonical_paths",
    "canonicalization",
    "launch",
    "execution",
)
PATH_CONTROL_PASS_TOKEN = "ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-PATH-CONTROLS-PASS"
INVENTORY_COUNT = 438
INVENTORY_SHA256 = "f5a60ec4a5c0f2f9aa61a994f9b1f3566534bb22609ec24f66997febbfbfd621"
INVENTORY_BYTES = 22689
CRATE_PATH = "06_intelligence/coherence_lattice/lattice_engine"

RUN_IDS = (
    "v3-2-focused-pair-debug",
    "v3-2-focused-window-debug",
    "v3-2-focused-counters-debug",
    "v3-2-focused-pair-release",
    "v3-2-focused-window-release",
    "v3-2-focused-counters-release",
    "v3-2-full-library-list",
    "v3-2-full-library-seeded-01",
    "v3-2-full-library-seeded-02",
)
FULL_RUN_IDS = ("v3-2-full-library-seeded-01", "v3-2-full-library-seeded-02")
INVENTORY_PATHS = (
    "final/inventory/v3-2-full-library-test-inventory.txt",
    "final/inventory/v3-2-full-library-list.txt",
    "final/inventory/v3-2-full-library-seeded-01.txt",
    "final/inventory/v3-2-full-library-seeded-02.txt",
)
EXPECTED_MUTANT_KILLS = [
    {"id": "receipt-one-argument", "killed_by": "E_RECEIPT_INVOCATION_ARITY"},
    {"id": "flat-raw-log", "killed_by": "E_LAYOUT_RAW"},
    {"id": "flat-status", "killed_by": "E_LAYOUT_RUNS"},
    {"id": "inventory-missing", "killed_by": "E_LAYOUT_INVENTORY"},
    {"id": "inventory-431", "killed_by": "E_INVENTORY_COUNT"},
    {"id": "inventory-duplicate", "killed_by": "E_INVENTORY_DUPLICATE"},
    {"id": "inventory-divergence", "killed_by": "E_INVENTORY_DIVERGENCE"},
    {"id": "inventory-pin-drift", "killed_by": "E_INVENTORY_PIN"},
    {"id": "ambient-toolchain-cwd", "killed_by": "E_TOOLCHAIN_CWD"},
    {"id": "wrong-toolchain-release", "killed_by": "E_TOOLCHAIN_PIN"},
    {"id": "status-path-alias", "killed_by": "E_STATUS_PATH"},
    {"id": "literal-argv-silent-normalization", "killed_by": "E_PATH_LITERAL_ARGV"},
    {"id": "canonical-output-alteration", "killed_by": "E_PATH_CANONICAL_PIN"},
    {"id": "missing-literal-representation", "killed_by": "E_PATH_LITERAL_FIELD"},
    {"id": "manifest-provenance-drift", "killed_by": "E_PATH_MANIFEST_DRIFT"},
    {"id": "execution-cwd-drift", "killed_by": "E_CANDIDATE_CWD"},
    {"id": "list-extra-fake-footer", "killed_by": "E_LIST_LINE_COUNT"},
    {"id": "list-incomplete-final-record", "killed_by": "E_LIST_INCOMPLETE"},
    {"id": "list-malformed-record", "killed_by": "E_LIST_GRAMMAR"},
    {"id": "list-duplicate-record", "killed_by": "E_LIST_DUPLICATE"},
]
GREEN_PATTERN = re.compile(r"^test ([A-Za-z0-9_:]+) \.\.\. ok$")
LIST_PATTERN = re.compile(rb"([A-Za-z0-9_:]+): test")


class EvidenceFailure(RuntimeError):
    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message


def require(condition: bool, code: str, message: str) -> None:
    if not condition:
        raise EvidenceFailure(code, message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_record(path: Path, root: Path) -> dict[str, Any]:
    data = path.read_bytes()
    return {
        "path": path.relative_to(root).as_posix(),
        "sha256": sha256(data),
        "bytes": len(data),
    }


def load_json(path: Path, code: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise EvidenceFailure(code, f"cannot read {path}: {error}") from error
    require(isinstance(value, dict), code, f"{path} is not a JSON object")
    return value


def write_bytes_exact(path: Path, data: bytes, site_id: str) -> None:
    require(site_id in EXPECTED_WRITE_SITE_IDS, "E_WRITE_SITE", site_id)
    written = path.write_bytes(data)
    require(written == len(data), "E_WRITE_BYTES", f"{site_id}: {written} != {len(data)}")
    require(path.read_bytes() == data, "E_WRITE_VERIFY", site_id)
    EXECUTED_WRITE_SITE_IDS.add(site_id)


def write_text_lf(path: Path, text: str, encoding: str, site_id: str) -> None:
    require("\r" not in text, "E_WRITE_NEWLINE", f"{site_id}: CR input")
    try:
        data = text.encode(encoding, errors="strict")
    except UnicodeError as error:
        raise EvidenceFailure("E_WRITE_ENCODING", f"{site_id}: {error}") from error
    write_bytes_exact(path, data, site_id)


def write_json(path: Path, value: dict[str, Any]) -> None:
    write_text_lf(
        path,
        json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n",
        "utf-8",
        "json-record",
    )


def interpreter_identity() -> dict[str, Any]:
    executable_literal = sys.executable
    executable = Path(executable_literal).resolve(strict=True)
    pathlib_path = Path(str(pathlib_module.__file__)).resolve(strict=True)
    executable_data = executable.read_bytes()
    pathlib_data = pathlib_path.read_bytes()
    return {
        "implementation": platform.python_implementation(),
        "version": sys.version,
        "version_info": [
            sys.version_info.major,
            sys.version_info.minor,
            sys.version_info.micro,
            sys.version_info.releaselevel,
            sys.version_info.serial,
        ],
        "hexversion": sys.hexversion,
        "cache_tag": sys.implementation.cache_tag,
        "compiler": platform.python_compiler(),
        "executable_literal": executable_literal,
        "executable_canonical": str(executable),
        "executable_sha256": sha256(executable_data),
        "executable_bytes": len(executable_data),
        "pathlib_canonical": str(pathlib_path),
        "pathlib_sha256": sha256(pathlib_data),
        "pathlib_bytes": len(pathlib_data),
    }


def source_write_audit() -> dict[str, Any]:
    source_data = Path(__file__).read_bytes()
    try:
        source_text = source_data.decode("utf-8")
        tree = ast.parse(source_text, filename=str(Path(__file__).resolve()))
    except (UnicodeDecodeError, SyntaxError) as error:
        raise EvidenceFailure("E_WRITE_SOURCE_AUDIT", str(error)) from error
    write_text_lines: list[int] = []
    write_bytes_lines: list[int] = []
    literal_site_ids: set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        if isinstance(node.func, ast.Attribute) and node.func.attr == "write_text":
            write_text_lines.append(node.lineno)
        if isinstance(node.func, ast.Attribute) and node.func.attr == "write_bytes":
            write_bytes_lines.append(node.lineno)
        if isinstance(node.func, ast.Name) and node.func.id in {"write_text_lf", "write_bytes_exact"}:
            if node.args and isinstance(node.args[-1], ast.Constant) and isinstance(node.args[-1].value, str):
                site_id = node.args[-1].value
                if site_id in EXPECTED_WRITE_SITE_IDS:
                    literal_site_ids.add(site_id)
    require(not write_text_lines, "E_WRITE_TEXT_API", repr(write_text_lines))
    require(len(write_bytes_lines) == 1, "E_WRITE_BYTES_API", repr(write_bytes_lines))
    require(
        literal_site_ids == set(EXPECTED_WRITE_SITE_IDS),
        "E_WRITE_SITE_STATIC_SET",
        repr(sorted(literal_site_ids)),
    )
    return {
        "source_sha256": sha256(source_data),
        "source_bytes": len(source_data),
        "path_write_text_call_count": 0,
        "path_write_bytes_call_count": 1,
        "literal_site_ids": sorted(literal_site_ids),
    }


def expect_write_control(
    control_id: str,
    expected_code: str,
    operation: Callable[[], None],
) -> dict[str, str]:
    try:
        operation()
    except EvidenceFailure as error:
        require(error.code == expected_code, "E_WRITE_CONTROL_WRONG_KILL", f"{control_id}: {error.code}")
        return {"id": control_id, "killed_by": error.code}
    raise EvidenceFailure("E_WRITE_CONTROL_SURVIVED", control_id)


def write_control_record() -> dict[str, Any]:
    audit = source_write_audit()
    EXECUTED_WRITE_SITE_IDS.clear()
    temporary_path = ""
    with tempfile.TemporaryDirectory(prefix="foundation-v3-3-write-controls-", dir="/tmp") as literal_root:
        temporary_path = literal_root
        root = Path(literal_root)
        expected: dict[str, bytes] = {
            "json-record": b'{"alpha":1,"beta":"two"}\n',
            "inventory-lines": b"alpha::one\nbeta::two\n",
            "environment-toolchain-cwd": b"candidate_crate=/private/tmp/candidate\n",
            "environment-toolchain-release": b"toolchain_channel=1.90.0\n",
            "environment-execution-cwd": b"cwd=/private/tmp/candidate\n",
            "cargo-list-bytes": b"alpha::one: test\nbeta::two: test\n",
        }
        observed: list[dict[str, Any]] = []
        for index, site_id in enumerate(EXPECTED_WRITE_SITE_IDS):
            path = root / f"{index:02d}-{site_id}.dat"
            if site_id == "json-record":
                write_json(path, {"beta": "two", "alpha": 1})
            elif site_id == "cargo-list-bytes":
                write_bytes_exact(path, expected[site_id], "cargo-list-bytes")
            else:
                encoding = "ascii" if site_id == "inventory-lines" else "utf-8"
                write_text_lf(path, expected[site_id].decode(encoding), encoding, site_id)
            data = path.read_bytes()
            require(data == expected[site_id], "E_WRITE_CONTROL_BYTES", site_id)
            require(b"\r" not in data and data.endswith(b"\n"), "E_WRITE_CONTROL_NEWLINE", site_id)
            observed.append({"id": site_id, "sha256": sha256(data), "bytes": len(data)})

        controls = [
            expect_write_control(
                "reject-carriage-return",
                "E_WRITE_NEWLINE",
                lambda: write_text_lf(root / "reject-cr", "bad\r\n", "utf-8", "inventory-lines"),
            ),
            expect_write_control(
                "reject-nonascii-inventory",
                "E_WRITE_ENCODING",
                lambda: write_text_lf(root / "reject-encoding", "snowman=\u2603\n", "ascii", "inventory-lines"),
            ),
            expect_write_control(
                "reject-unknown-site",
                "E_WRITE_SITE",
                lambda: write_bytes_exact(root / "reject-site", b"x\n", "unknown-site"),
            ),
        ]
        require(
            EXECUTED_WRITE_SITE_IDS == set(EXPECTED_WRITE_SITE_IDS),
            "E_WRITE_SITE_EXECUTION_SET",
            repr(sorted(EXECUTED_WRITE_SITE_IDS)),
        )
    require(bool(temporary_path) and not Path(temporary_path).exists(), "E_WRITE_CONTROL_CLEANUP", temporary_path)
    return {
        "schema": "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-3-WRITE-CONTROL-RUN-V1",
        "pass_token": WRITE_CONTROL_PASS_TOKEN,
        "checker_source": audit,
        "interpreter": interpreter_identity(),
        "write_sites_exercised": observed,
        "negative_controls": controls,
        "temporary_root_removed": True,
        "cohort_read": False,
        "runner_executions": 0,
        "official_checker_execution_budget_consumed": False,
    }


def safe_relative(value: str, code: str) -> PurePosixPath:
    path = PurePosixPath(value)
    require(not path.is_absolute(), code, f"absolute path: {value}")
    require(value == path.as_posix(), code, f"noncanonical path: {value}")
    require(".." not in path.parts and "." not in path.parts, code, f"traversal path: {value}")
    require(bool(path.parts), code, "empty relative path")
    return path


def ensure_no_symlinks(root: Path) -> None:
    for path in root.rglob("*"):
        require(not path.is_symlink(), "E_PATH_SYMLINK", str(path))


def strict_physical_directory(value: str) -> str:
    path = Path(value)
    require(path.is_absolute(), "E_PATH_LITERAL_FIELD", "path is not absolute")
    try:
        resolved = path.resolve(strict=True)
    except FileNotFoundError as error:
        raise EvidenceFailure("E_PATH_MISSING", "literal path does not exist") from error
    require(resolved.is_dir(), "E_PATH_LITERAL_FIELD", "literal path is not a directory")
    return str(resolved)


def resolve_runner(literal: str, canonical_launch_cwd: str) -> str:
    launch = Path(canonical_launch_cwd)
    candidate = Path(literal)
    if not candidate.is_absolute():
        candidate = launch / candidate
    try:
        resolved = candidate.resolve(strict=True)
    except FileNotFoundError as error:
        raise EvidenceFailure("E_PATH_MISSING", "literal runner does not exist") from error
    require(resolved.is_file(), "E_PATH_LITERAL_FIELD", "literal runner is not a file")
    return str(resolved)


def resolve_source(literal: str) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", literal, "rev-parse", "--show-toplevel"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
    except OSError as error:
        raise EvidenceFailure("E_PATH_SOURCE_GIT", str(error)) from error
    require(result.returncode == 0, "E_PATH_SOURCE_GIT", "literal source is not a Git worktree")
    try:
        top = result.stdout.decode("utf-8").strip()
    except UnicodeDecodeError as error:
        raise EvidenceFailure("E_PATH_SOURCE_GIT", "non-UTF-8 Git top-level") from error
    require(bool(top), "E_PATH_SOURCE_GIT", "empty Git top-level")
    return strict_physical_directory(top)


def require_resolution(literal: str, canonical: str, code: str) -> None:
    observed = strict_physical_directory(literal)
    require(observed == canonical, code, "literal path resolves elsewhere")


def expected_static_projection() -> dict[str, Any]:
    return {
        "required_argument_count": 2,
        "literal_argv": list(EXPECTED_LITERAL_ARGV),
        "literal_paths": dict(EXPECTED_LITERAL_PATHS),
        "canonical_paths": dict(EXPECTED_CANONICAL_PATHS),
        "canonicalization": dict(CANONICALIZATION),
        "launch": dict(EXPECTED_LAUNCH),
    }


def projection(record: dict[str, Any], include_execution: bool) -> dict[str, Any]:
    keys = PROVENANCE_KEYS if include_execution else PROVENANCE_KEYS[:-1]
    return {key: copy.deepcopy(record.get(key)) for key in keys}


def verify_path_provenance(
    record: dict[str, Any],
    enforce_static: bool = True,
    strict_live_paths: bool = True,
) -> None:
    literal_argv = record.get("literal_argv")
    literal_paths = record.get("literal_paths")
    canonical_paths = record.get("canonical_paths")
    launch = record.get("launch")
    require(
        isinstance(literal_argv, list) and len(literal_argv) == 3
        and all(isinstance(item, str) and item for item in literal_argv),
        "E_PATH_LITERAL_ARGV",
        "literal argv missing or malformed",
    )
    require(isinstance(literal_paths, dict), "E_PATH_LITERAL_FIELD", "literal paths missing")
    require(isinstance(canonical_paths, dict), "E_PATH_CANONICAL_FIELD", "canonical paths missing")
    require(isinstance(launch, dict), "E_PATH_LAUNCH", "launch paths missing")
    require(
        literal_paths
        == {
            "runner": literal_argv[0],
            "source_git_repository": literal_argv[1],
            "output_directory": literal_argv[2],
        },
        "E_PATH_LITERAL_FIELD",
        "named literals disagree with literal argv",
    )
    require(record.get("canonicalization") == CANONICALIZATION, "E_PATH_RULE", "rule drift")
    if enforce_static:
        expected = expected_static_projection()
        require(literal_argv == expected["literal_argv"], "E_PATH_LITERAL_ARGV", "sealed literal argv drift")
        require(literal_paths == expected["literal_paths"], "E_PATH_LITERAL_FIELD", "sealed literals drift")
        require(canonical_paths == expected["canonical_paths"], "E_PATH_CANONICAL_PIN", "sealed canonicals drift")
        require(launch == expected["launch"], "E_PATH_LAUNCH", "sealed launch drift")
    if strict_live_paths:
        canonical_launch = str(launch.get("canonical_working_directory", ""))
        require(
            strict_physical_directory(str(launch.get("literal_working_directory", ""))) == canonical_launch,
            "E_PATH_LAUNCH",
            "launch working directories resolve differently",
        )
        require(
            resolve_runner(literal_argv[0], canonical_launch) == canonical_paths.get("runner"),
            "E_PATH_RUNNER_RESOLUTION",
            "literal runner resolves elsewhere",
        )
        require(
            resolve_source(literal_argv[1]) == canonical_paths.get("source_git_repository"),
            "E_PATH_SOURCE_RESOLUTION",
            "literal source resolves elsewhere",
        )
        require_resolution(
            literal_argv[2],
            str(canonical_paths.get("output_directory", "")),
            "E_PATH_OUTPUT_RESOLUTION",
        )


def expect_control(control_id: str, expected_code: str, operation: Callable[[], None]) -> dict[str, str]:
    try:
        operation()
    except EvidenceFailure as error:
        require(error.code == expected_code, "E_PATH_CONTROL_WRONG_KILL", f"{control_id}: {error.code}")
        return {"id": control_id, "killed_by": error.code}
    raise EvidenceFailure("E_PATH_CONTROL_SURVIVED", control_id)


def path_control_record() -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="foundation-v3-2-path-controls-a-", dir="/tmp") as literal_a:
        with tempfile.TemporaryDirectory(prefix="foundation-v3-2-path-controls-b-", dir="/tmp") as literal_b:
            canonical_a = strict_physical_directory(literal_a)
            canonical_b = strict_physical_directory(literal_b)
            require(literal_a != canonical_a, "E_PATH_ALIAS_CONTROL", "expected macOS /tmp physical alias")
            require_resolution(literal_a, canonical_a, "E_PATH_OUTPUT_RESOLUTION")

            def legacy_lexical_equality() -> None:
                require(literal_a == canonical_a, "E_V3_1_FALSE_EQUALITY", "valid aliases compare unequal")

            def coordinated_move() -> None:
                require(literal_b == literal_a, "E_PATH_LITERAL_ARGV", "sealed literal moved")
                require(canonical_b == canonical_a, "E_PATH_CANONICAL_PIN", "sealed canonical moved")

            expected_projection = {
                "literal_argv": ["runner", "source", literal_a],
                "canonical_paths": {"output_directory": canonical_a},
            }
            manifest_projection = copy.deepcopy(expected_projection)
            manifest_projection["canonical_paths"]["output_directory"] = canonical_b

            controls = [
                {"id": "tmp-private-tmp-resolution-equivalence", "accepted_by": "resolution-equivalence"},
                expect_control(
                    "v3-1-lexical-equality",
                    "E_V3_1_FALSE_EQUALITY",
                    legacy_lexical_equality,
                ),
                expect_control(
                    "different-existing-target",
                    "E_PATH_OUTPUT_RESOLUTION",
                    lambda: require_resolution(literal_a, canonical_b, "E_PATH_OUTPUT_RESOLUTION"),
                ),
                expect_control(
                    "missing-target",
                    "E_PATH_MISSING",
                    lambda: require_resolution(f"{literal_a}/missing", f"{canonical_a}/missing", "E_PATH_OUTPUT_RESOLUTION"),
                ),
                expect_control(
                    "literal-only-alteration",
                    "E_PATH_OUTPUT_RESOLUTION",
                    lambda: require_resolution(literal_b, canonical_a, "E_PATH_OUTPUT_RESOLUTION"),
                ),
                expect_control(
                    "canonical-only-alteration",
                    "E_PATH_OUTPUT_RESOLUTION",
                    lambda: require_resolution(literal_a, canonical_b, "E_PATH_OUTPUT_RESOLUTION"),
                ),
                expect_control("coordinated-move", "E_PATH_LITERAL_ARGV", coordinated_move),
                expect_control(
                    "manifest-only-provenance-drift",
                    "E_PATH_MANIFEST_DRIFT",
                    lambda: require(
                        manifest_projection == expected_projection,
                        "E_PATH_MANIFEST_DRIFT",
                        "manifest projection differs",
                    ),
                ),
            ]
    return {
        "schema": "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-PATH-CONTROLS-V1",
        "control_count": len(controls),
        "controls": controls,
        "heavy_runner_invoked": False,
        "cohort_read": False,
    }


def parse_runner_tokens(command: str, code: str) -> tuple[str, list[str]]:
    try:
        tokens = shlex.split(command)
    except ValueError as error:
        raise EvidenceFailure(code, f"shell parse failed: {error}") from error
    require(tokens[:3] == ["cd", FOUNDATION_ROOT, "&&"], code, "working-directory prefix drift")
    require(len(tokens) >= 5 and tokens[3] == "bash", code, "bash runner invocation absent")
    return tokens[4], tokens[5:]


def verify_invocation_record(record: dict[str, Any], strict_live_paths: bool = True) -> None:
    require(
        record.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-INVOCATION-V1",
        "E_INVOCATION_SCHEMA",
        "schema drift",
    )
    runner_token, arguments = parse_runner_tokens(
        str(record.get("runner_command", "")), "E_RECEIPT_INVOCATION_PARSE"
    )
    require(
        len(arguments) == 2,
        "E_RECEIPT_INVOCATION_ARITY",
        f"expected source and output arguments, observed {len(arguments)}",
    )
    require([runner_token, *arguments] == record.get("literal_argv"), "E_INVOCATION_ARGUMENTS", "command/literal argv drift")
    require(runner_token == RUNNER_RELATIVE, "E_INVOCATION_RUNNER", runner_token)
    require(arguments == [SOURCE_REPOSITORY, OFFICIAL_OUTPUT], "E_INVOCATION_ARGUMENTS", repr(arguments))
    require(record.get("required_argument_count") == 2, "E_INVOCATION_ARGUMENTS", "count drift")
    require(
        record.get("argument_order") == ["SOURCE_GIT_REPOSITORY", "OUTPUT_DIRECTORY"],
        "E_INVOCATION_ARGUMENTS",
        "order drift",
    )
    static_projection = {
        **projection(record, include_execution=False),
        "launch": {
            "literal_working_directory": record.get("working_directory"),
            "canonical_working_directory": record.get("canonical_working_directory"),
        },
    }
    verify_path_provenance(static_projection, strict_live_paths=strict_live_paths)
    require(record.get("runner_command") == EXPECTED_RUNNER_COMMAND, "E_INVOCATION_COMMAND", "command drift")
    require(record.get("replay_command") == EXPECTED_REPLAY_COMMAND, "E_INVOCATION_COMMAND", "replay drift")
    require(record.get("runtime_base_commit") == BASE_COMMIT, "E_INVOCATION_BASE", "commit drift")
    require(record.get("runtime_base_tree") == BASE_TREE, "E_INVOCATION_BASE", "tree drift")


def expected_command(run_id: str) -> list[str]:
    base = ["cargo", "test", "--locked", "--offline", "--no-default-features", "--lib"]
    if run_id == "v3-2-full-library-list":
        return base + ["--", "--list", "--format", "terse", "--test-threads=1"]
    if run_id.endswith("-release"):
        base.append("--release")
    if "focused-pair" in run_id:
        base.append("projected_pair_batch")
    elif "focused-window" in run_id:
        base.append("test_ep_window_every_early_exit_clears_prior_fire")
    elif "focused-counters" in run_id:
        base.append("test_ep_all_counters_saturate_at_u64_boundaries")
    return base + ["--", "--test-threads=1"]


def expected_cohort_paths(root: Path) -> list[Path]:
    paths: list[Path] = []
    for relative_root in (Path("raw"), Path("runs"), Path("final/inventory")):
        paths.extend(path for path in (root / relative_root).rglob("*") if path.is_file())
    paths.extend([root / "final/invocation.json", root / "final/toolchain.json"])
    return sorted(paths, key=lambda path: path.relative_to(root).as_posix())


def verify_layout(root: Path) -> None:
    ensure_no_symlinks(root)
    for directory in ("raw", "runs", "final", "final/inventory"):
        require((root / directory).is_dir(), f"E_LAYOUT_{directory.split('/')[0].upper()}", directory)
    require(not list(root.glob("*.log")), "E_LAYOUT_RAW", "flat log found")
    require(not list(root.glob("*.status.json")), "E_LAYOUT_RUNS", "flat status found")
    raw_expected = {"v3-2-environment.log"}
    for run_id in RUN_IDS:
        raw_expected.update({f"{run_id}.stdout.log", f"{run_id}.stderr.log"})
    raw_observed = {path.name for path in (root / "raw").iterdir() if path.is_file()}
    require(raw_observed == raw_expected, "E_LAYOUT_RAW", f"raw exact-set drift: {sorted(raw_observed ^ raw_expected)}")
    runs_expected = {f"{run_id}.status.json" for run_id in RUN_IDS}
    runs_observed = {path.name for path in (root / "runs").iterdir() if path.is_file()}
    require(runs_observed == runs_expected, "E_LAYOUT_RUNS", f"runs exact-set drift: {sorted(runs_observed ^ runs_expected)}")
    inventory_expected = {Path(path).name for path in INVENTORY_PATHS}
    inventory_observed = {path.name for path in (root / "final/inventory").iterdir() if path.is_file()}
    require(
        inventory_observed == inventory_expected,
        "E_LAYOUT_INVENTORY",
        f"inventory exact-set drift: {sorted(inventory_observed ^ inventory_expected)}",
    )
    final_expected = {"evidence_manifest.json", "invocation.json", "toolchain.json", "inventory"}
    final_observed = {path.name for path in (root / "final").iterdir()}
    require(final_observed == final_expected, "E_LAYOUT_FINAL", f"final exact-set drift: {sorted(final_observed ^ final_expected)}")


def parse_inventory(path: Path) -> tuple[list[str], bytes]:
    require(path.is_file(), "E_INVENTORY_MISSING", str(path))
    data = path.read_bytes()
    try:
        text = data.decode("ascii")
    except UnicodeDecodeError as error:
        raise EvidenceFailure("E_INVENTORY_ENCODING", str(error)) from error
    require(data.endswith(b"\n"), "E_INVENTORY_CANONICAL", "missing final LF")
    names = text.splitlines()
    require(len(names) == INVENTORY_COUNT, "E_INVENTORY_COUNT", f"observed {len(names)}")
    require(len(set(names)) == INVENTORY_COUNT, "E_INVENTORY_DUPLICATE", "duplicate name")
    require(names == sorted(names), "E_INVENTORY_CANONICAL", "not C-sorted")
    require(all(re.fullmatch(r"[A-Za-z0-9_:]+", name) for name in names), "E_INVENTORY_CANONICAL", "invalid name")
    return names, data


def verify_toolchain(
    root: Path,
    manifest: dict[str, Any],
    candidate_cwd: str,
    strict_live_paths: bool,
) -> str:
    toolchain = load_json(root / "final/toolchain.json", "E_TOOLCHAIN_RECORD")
    require(
        toolchain.get("schema") == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-TOOLCHAIN-V1",
        "E_TOOLCHAIN_RECORD",
        "schema drift",
    )
    cwd = str(toolchain.get("capture_cwd", ""))
    require(
        cwd == candidate_cwd,
        "E_TOOLCHAIN_CWD",
        cwd,
    )
    require(
        cwd.startswith("/private/tmp/foundation-pair-adapter-v3-2-run.")
        and cwd.endswith("/" + CRATE_PATH),
        "E_CANDIDATE_CWD",
        cwd,
    )
    if strict_live_paths:
        require(strict_physical_directory(cwd) == cwd, "E_CANDIDATE_CWD", "candidate CWD is not physical")
    require(toolchain.get("inside_reconstructed_candidate") is True, "E_TOOLCHAIN_CWD", "inside flag false")
    require(toolchain.get("toolchain_file") == "rust-toolchain.toml", "E_TOOLCHAIN_PIN", "file drift")
    require(toolchain.get("toolchain_file_sha256") == TOOLCHAIN_SHA256, "E_TOOLCHAIN_PIN", "file hash drift")
    require(toolchain.get("channel") == TOOLCHAIN_RELEASE, "E_TOOLCHAIN_PIN", "channel drift")
    require(toolchain.get("rustc") == {"release": TOOLCHAIN_RELEASE, "commit": RUSTC_COMMIT}, "E_TOOLCHAIN_RELEASE", "rustc drift")
    require(toolchain.get("cargo") == {"release": TOOLCHAIN_RELEASE, "commit": CARGO_COMMIT}, "E_TOOLCHAIN_RELEASE", "cargo drift")
    manifest_toolchain = manifest.get("toolchain", {})
    require(manifest_toolchain.get("capture_cwd") == cwd, "E_TOOLCHAIN_CWD", "manifest cwd drift")
    require(manifest_toolchain.get("inside_reconstructed_candidate") is True, "E_TOOLCHAIN_CWD", "manifest inside false")
    require(manifest_toolchain.get("file_sha256") == TOOLCHAIN_SHA256, "E_TOOLCHAIN_PIN", "manifest pin drift")
    require(manifest_toolchain.get("channel") == TOOLCHAIN_RELEASE, "E_TOOLCHAIN_PIN", "manifest channel drift")
    require(manifest_toolchain.get("rustc_release") == TOOLCHAIN_RELEASE, "E_TOOLCHAIN_RELEASE", "manifest rustc release")
    require(manifest_toolchain.get("rustc_commit") == RUSTC_COMMIT, "E_TOOLCHAIN_RELEASE", "manifest rustc commit")
    require(manifest_toolchain.get("cargo_release") == TOOLCHAIN_RELEASE, "E_TOOLCHAIN_RELEASE", "manifest cargo release")
    require(manifest_toolchain.get("cargo_commit") == CARGO_COMMIT, "E_TOOLCHAIN_RELEASE", "manifest cargo commit")

    environment = (root / "raw/v3-2-environment.log").read_text(encoding="utf-8")
    required_lines = (
        f"literal_source_repository={SOURCE_REPOSITORY}",
        f"canonical_source_repository={CANONICAL_SOURCE_REPOSITORY}",
        f"literal_output_directory={OFFICIAL_OUTPUT}",
        f"canonical_output_directory={CANONICAL_OFFICIAL_OUTPUT}",
        f"candidate_crate={cwd}",
        f"toolchain_capture_cwd={cwd}",
        f"toolchain_file_sha256={TOOLCHAIN_SHA256}",
        f"toolchain_channel={TOOLCHAIN_RELEASE}",
        "CARGO_INCREMENTAL=0",
        "LC_ALL=C",
        "TZ=UTC",
        "RUST_TEST_THREADS=1",
        "RAYON_NUM_THREADS=1",
        "CARGO_TERM_COLOR=never",
        f"release: {TOOLCHAIN_RELEASE}",
        f"commit-hash: {RUSTC_COMMIT}",
        f"commit-hash: {CARGO_COMMIT}",
    )
    for line in required_lines:
        require(line in environment, "E_TOOLCHAIN_LOG", f"missing {line}")
    require(environment.count("rustc_identity_begin") == 1, "E_TOOLCHAIN_LOG", "rustc marker drift")
    require(environment.count("cargo_identity_begin") == 1, "E_TOOLCHAIN_LOG", "cargo marker drift")
    return cwd


def verify_manifest_files(root: Path, manifest: dict[str, Any]) -> None:
    records = manifest.get("files")
    require(isinstance(records, list), "E_MANIFEST_FILES", "files is not a list")
    observed: dict[str, dict[str, Any]] = {}
    for record in records:
        require(isinstance(record, dict), "E_MANIFEST_FILES", "malformed record")
        path_text = str(record.get("path", ""))
        safe_relative(path_text, "E_MANIFEST_PATH")
        require(path_text not in observed, "E_MANIFEST_DUPLICATE", path_text)
        observed[path_text] = record
    expected_paths = [path.relative_to(root).as_posix() for path in expected_cohort_paths(root)]
    require(sorted(observed) == expected_paths, "E_MANIFEST_EXACT_SET", "manifest/cohort exact-set drift")
    for path_text in expected_paths:
        path = root / path_text
        data = path.read_bytes()
        record = observed[path_text]
        require(record.get("sha256") == sha256(data), "E_MANIFEST_DIGEST", path_text)
        require(record.get("bytes") == len(data), "E_MANIFEST_DIGEST", path_text)


def verify_statuses(root: Path, manifest: dict[str, Any], candidate_cwd: str) -> dict[str, dict[str, Any]]:
    require(tuple(manifest.get("run_ids", [])) == RUN_IDS, "E_RUN_IDS", "run order drift")
    statuses: dict[str, dict[str, Any]] = {}
    used_streams: set[str] = set()
    for run_id in RUN_IDS:
        path = root / "runs" / f"{run_id}.status.json"
        status = load_json(path, "E_STATUS_JSON")
        require(
            status.get("schema") == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-RUN-V1",
            "E_STATUS_SCHEMA",
            run_id,
        )
        require(status.get("id") == run_id, "E_STATUS_ID", run_id)
        require(status.get("exit_code") == 0, "E_STATUS_EXIT", run_id)
        require(status.get("cwd") == candidate_cwd, "E_STATUS_CWD", run_id)
        require(status.get("command") == expected_command(run_id), "E_STATUS_COMMAND", run_id)
        for stream in ("stdout", "stderr"):
            item = status.get(stream, {})
            expected_path = f"raw/{run_id}.{stream}.log"
            require(item.get("path") == expected_path, "E_STATUS_PATH", f"{run_id}:{stream}")
            safe_relative(expected_path, "E_STATUS_PATH")
            require(expected_path not in used_streams, "E_STATUS_ALIAS", expected_path)
            used_streams.add(expected_path)
            data = (root / expected_path).read_bytes()
            require(item.get("sha256") == sha256(data), "E_STATUS_DIGEST", f"{run_id}:{stream}")
            require(item.get("bytes") == len(data), "E_STATUS_DIGEST", f"{run_id}:{stream}")
        manifest_status = manifest.get("statuses", {}).get(run_id, {})
        require(manifest_status.get("status_path") == f"runs/{run_id}.status.json", "E_STATUS_PATH", run_id)
        require(manifest_status.get("stdout_path") == f"raw/{run_id}.stdout.log", "E_STATUS_PATH", run_id)
        require(manifest_status.get("stderr_path") == f"raw/{run_id}.stderr.log", "E_STATUS_PATH", run_id)
        statuses[run_id] = status
    return statuses


def verify_focused_outputs(root: Path) -> None:
    expected = {
        "v3-2-focused-pair-debug": (8, 430),
        "v3-2-focused-window-debug": (1, 437),
        "v3-2-focused-counters-debug": (1, 437),
        "v3-2-focused-pair-release": (8, 430),
        "v3-2-focused-window-release": (1, 437),
        "v3-2-focused-counters-release": (1, 437),
    }
    for run_id, (passed, filtered) in expected.items():
        stdout = (root / "raw" / f"{run_id}.stdout.log").read_text(encoding="utf-8")
        require(stdout.count(f"running {passed} test" + ("s" if passed != 1 else "")) == 1, "E_FOCUSED_COUNT", run_id)
        summary = (
            f"test result: ok. {passed} passed; 0 failed; 0 ignored; 0 measured; "
            f"{filtered} filtered out;"
        )
        require(stdout.count(summary) == 1, "E_FOCUSED_RESULT", run_id)



def parse_cargo_list(path: Path) -> tuple[list[str], bytes]:
    raw = path.read_bytes()
    require(bool(raw), "E_LIST_EMPTY", str(path))
    require(b"\x00" not in raw and b"\r" not in raw, "E_LIST_ENCODING", "expected ASCII LF-only records")
    require(raw.endswith(b"\n"), "E_LIST_INCOMPLETE", "missing final LF")
    parts = raw.split(b"\n")
    require(parts[-1] == b"", "E_LIST_INCOMPLETE", "incomplete final record")
    lines = parts[:-1]
    require(len(lines) == INVENTORY_COUNT, "E_LIST_LINE_COUNT", f"observed {len(lines)}")
    names: list[bytes] = []
    for index, line in enumerate(lines, 1):
        match = LIST_PATTERN.fullmatch(line)
        require(match is not None, "E_LIST_GRAMMAR", f"line {index}")
        name = match.group(1)
        require(bool(name), "E_LIST_EMPTY_NAME", f"line {index}")
        names.append(name)
    require(len(set(names)) == INVENTORY_COUNT, "E_LIST_DUPLICATE", "duplicate list name")
    canonical = b"".join(name + b"\n" for name in sorted(names))
    return [name.decode("ascii") for name in sorted(names)], canonical

def verify_inventories(root: Path, manifest: dict[str, Any]) -> None:
    parsed = [parse_inventory(root / path) for path in INVENTORY_PATHS]
    canonical_names, canonical_data = parsed[0]
    require(all(names == canonical_names and data == canonical_data for names, data in parsed[1:]), "E_INVENTORY_DIVERGENCE", "inventory files differ")
    require(len(canonical_data) == INVENTORY_BYTES, "E_INVENTORY_PIN", f"bytes={len(canonical_data)}")
    require(sha256(canonical_data) == INVENTORY_SHA256, "E_INVENTORY_PIN", sha256(canonical_data))
    inventory_record = manifest.get("inventory", {})
    require(inventory_record.get("count") == INVENTORY_COUNT, "E_INVENTORY_COUNT", "manifest count")
    require(inventory_record.get("sha256") == INVENTORY_SHA256, "E_INVENTORY_PIN", "manifest hash")
    require(inventory_record.get("canonical_path") == INVENTORY_PATHS[0], "E_LAYOUT_INVENTORY", "canonical path")
    require(inventory_record.get("run_paths") == list(INVENTORY_PATHS[1:]), "E_LAYOUT_INVENTORY", "run paths")
    require(inventory_record.get("runs_equal") is True, "E_INVENTORY_DIVERGENCE", "manifest equality false")

    for run_id in FULL_RUN_IDS:
        stdout = (root / "raw" / f"{run_id}.stdout.log").read_text(encoding="utf-8")
        names = [match.group(1) for line in stdout.splitlines() if (match := GREEN_PATTERN.fullmatch(line))]
        require(len(names) == INVENTORY_COUNT, "E_FULL_COUNT", run_id)
        require(len(set(names)) == INVENTORY_COUNT, "E_FULL_DUPLICATE", run_id)
        require(sorted(names) == canonical_names, "E_FULL_INVENTORY", run_id)
        require(stdout.count(f"running {INVENTORY_COUNT} tests") == 1, "E_FULL_COUNT", run_id)
        summary = (
            f"test result: ok. {INVENTORY_COUNT} passed; 0 failed; 0 ignored; "
            "0 measured; 0 filtered out;"
        )
        require(stdout.count(summary) == 1, "E_FULL_RESULT", run_id)

    listed, listed_data = parse_cargo_list(root / "raw/v3-2-full-library-list.stdout.log")
    require(listed == canonical_names, "E_LIST_INVENTORY", "list/full mismatch")
    require(listed_data == canonical_data, "E_INVENTORY_DIVERGENCE", "list/full canonical bytes differ")


def verify_final_invocation(
    root: Path,
    manifest: dict[str, Any],
    static_invocation: dict[str, Any],
    strict_live_paths: bool,
) -> str:
    invocation = load_json(root / "final/invocation.json", "E_FINAL_INVOCATION")
    require(
        invocation.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-RUNNER-INVOCATION-V1",
        "E_FINAL_INVOCATION",
        "schema drift",
    )
    verify_path_provenance(invocation, strict_live_paths=strict_live_paths)
    static_projection = projection(static_invocation, include_execution=False)
    static_projection["launch"] = {
        "literal_working_directory": static_invocation.get("working_directory"),
        "canonical_working_directory": static_invocation.get("canonical_working_directory"),
    }
    require(
        projection(invocation, include_execution=False) == static_projection,
        "E_PATH_STATIC_FINAL_DRIFT",
        "sealed invocation and final invocation disagree",
    )
    require(
        manifest.get("invocation_provenance") == projection(invocation, include_execution=True),
        "E_PATH_MANIFEST_DRIFT",
        "manifest and final invocation disagree",
    )
    execution = invocation.get("execution")
    require(isinstance(execution, dict), "E_CANDIDATE_CWD", "execution record missing")
    candidate_cwd = str(execution.get("canonical_candidate_crate", ""))
    require(bool(candidate_cwd), "E_CANDIDATE_CWD", "candidate CWD missing")
    require(
        candidate_cwd.startswith("/private/tmp/foundation-pair-adapter-v3-2-run.")
        and candidate_cwd.endswith("/" + CRATE_PATH),
        "E_CANDIDATE_CWD",
        "candidate CWD shape drift",
    )
    if strict_live_paths:
        require(strict_physical_directory(candidate_cwd) == candidate_cwd, "E_CANDIDATE_CWD", "candidate CWD is not physical")
    return candidate_cwd


def cohort_digest(root: Path) -> str:
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MANIFEST_JSON")
    records = list(manifest.get("files", []))
    data = manifest_path.read_bytes()
    records.append({"path": "final/evidence_manifest.json", "sha256": sha256(data), "bytes": len(data)})
    encoded = json.dumps(records, sort_keys=True, separators=(",", ":")).encode("ascii")
    return sha256(encoded)


def verify_cohort(
    root: Path,
    enforce_official_root: bool = True,
    strict_live_paths: bool = True,
) -> dict[str, Any]:
    root = root.resolve(strict=True)
    if enforce_official_root:
        require(str(root) == CANONICAL_OFFICIAL_OUTPUT, "E_PATH_COHORT_ROOT", "cohort root drift")
    verify_layout(root)
    manifest = load_json(root / "final/evidence_manifest.json", "E_MANIFEST_JSON")
    require(
        manifest.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-MANIFEST-V1",
        "E_MANIFEST_SCHEMA",
        "schema drift",
    )
    require(manifest.get("complete") is True, "E_MANIFEST_INCOMPLETE", "complete flag false")
    require(manifest.get("layout") == ["raw", "runs", "final/inventory"], "E_MANIFEST_LAYOUT", "layout drift")
    runtime = manifest.get("runtime_base", {})
    require(runtime.get("commit") == BASE_COMMIT, "E_BASE_IDENTITY", "commit drift")
    require(runtime.get("tree") == BASE_TREE, "E_BASE_IDENTITY", "tree drift")
    require(runtime.get("cargo_toml_sha256") == CARGO_TOML_SHA256, "E_BASE_IDENTITY", "Cargo.toml drift")
    require(runtime.get("cargo_lock_sha256") == CARGO_LOCK_SHA256, "E_BASE_IDENTITY", "Cargo.lock drift")
    require(manifest.get("candidate_patch") == {"sha256": PATCH_SHA256, "bytes": PATCH_BYTES}, "E_PATCH_IDENTITY", "patch drift")
    require(manifest.get("runner_sha256") == sha256(RUNNER.read_bytes()), "E_RUNNER_IDENTITY", "runner drift")
    static_invocation = load_json(V3_2_INVOCATION, "E_INVOCATION_JSON")
    candidate_cwd = verify_final_invocation(
        root,
        manifest,
        static_invocation,
        strict_live_paths,
    )
    verify_toolchain(root, manifest, candidate_cwd, strict_live_paths)
    verify_statuses(root, manifest, candidate_cwd)
    verify_focused_outputs(root)
    verify_inventories(root, manifest)
    verify_manifest_files(root, manifest)
    return {
        "cohort_digest": cohort_digest(root),
        "manifest_sha256": sha256((root / "final/evidence_manifest.json").read_bytes()),
        "environment_sha256": sha256((root / "raw/v3-2-environment.log").read_bytes()),
        "toolchain_sha256": sha256((root / "final/toolchain.json").read_bytes()),
        "inventory_sha256": INVENTORY_SHA256,
        "inventory_count": INVENTORY_COUNT,
        "run_count": len(RUN_IDS),
        "canonical_candidate_crate": candidate_cwd,
    }


def reseal_manifest(root: Path) -> None:
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["files"] = [file_record(path, root) for path in expected_cohort_paths(root)]
    write_json(manifest_path, manifest)


def expect_kill(
    root: Path,
    mutant_id: str,
    expected_code: str,
    mutation: Callable[[Path], None],
    strict_live_paths: bool,
) -> dict[str, str]:
    with tempfile.TemporaryDirectory(prefix="foundation-v3-3-evidence-mutant-", dir="/tmp") as temporary:
        target = Path(temporary) / "cohort"
        shutil.copytree(root, target)
        mutation(target)
        try:
            verify_cohort(
                target,
                enforce_official_root=False,
                strict_live_paths=strict_live_paths,
            )
        except EvidenceFailure as error:
            require(error.code == expected_code, "E_MUTANT_WRONG_KILL", f"{mutant_id}: {error.code} != {expected_code}")
            return {"id": mutant_id, "killed_by": error.code}
        raise EvidenceFailure("E_MUTANT_SURVIVED", mutant_id)


def mutate_flat_raw(root: Path) -> None:
    run_id = "v3-2-full-library-seeded-01"
    status_path = root / f"runs/{run_id}.status.json"
    status = load_json(status_path, "E_MUTANT_SETUP")
    source = root / status["stdout"]["path"]
    target = root / source.name
    source.replace(target)
    status["stdout"]["path"] = target.name
    write_json(status_path, status)
    reseal_manifest(root)


def mutate_flat_status(root: Path) -> None:
    run_id = "v3-2-focused-pair-debug"
    source = root / f"runs/{run_id}.status.json"
    target = root / source.name
    source.replace(target)
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["statuses"][run_id]["status_path"] = target.name
    write_json(manifest_path, manifest)
    reseal_manifest(root)


def mutate_inventory_missing(root: Path) -> None:
    (root / INVENTORY_PATHS[0]).unlink()
    reseal_manifest(root)


def replace_inventory_lines(root: Path, transform: Callable[[list[str], int], list[str]], selected: tuple[str, ...] = INVENTORY_PATHS) -> None:
    for index, relative in enumerate(selected):
        path = root / relative
        lines = path.read_text(encoding="ascii").splitlines()
        new_lines = transform(lines, index)
        write_text_lf(
            path,
            "\n".join(new_lines) + "\n",
            "ascii",
            "inventory-lines",
        )
    reseal_manifest(root)


def mutate_inventory_431(root: Path) -> None:
    replace_inventory_lines(root, lambda lines, _index: lines[:431])


def mutate_inventory_duplicate(root: Path) -> None:
    replace_inventory_lines(root, lambda lines, _index: sorted(lines[:-1] + [lines[0]]))


def mutate_inventory_divergence(root: Path) -> None:
    replace_inventory_lines(
        root,
        lambda lines, _index: sorted(lines[:-1] + ["zz_mutant::divergent"]),
        ("final/inventory/v3-2-full-library-seeded-02.txt",),
    )


def mutate_inventory_pin(root: Path) -> None:
    replace_inventory_lines(root, lambda lines, _index: sorted(lines[:-1] + ["zz_mutant::pinned_name"]))


def mutate_toolchain_cwd(root: Path) -> None:
    old = load_json(root / "final/toolchain.json", "E_MUTANT_SETUP")["capture_cwd"]
    new = "/tmp/ambient-toolchain-capture"
    toolchain = load_json(root / "final/toolchain.json", "E_MUTANT_SETUP")
    toolchain["capture_cwd"] = new
    write_json(root / "final/toolchain.json", toolchain)
    environment_path = root / "raw/v3-2-environment.log"
    environment = environment_path.read_text(encoding="utf-8").replace(f"candidate_crate={old}", f"candidate_crate={new}").replace(f"toolchain_capture_cwd={old}", f"toolchain_capture_cwd={new}")
    write_text_lf(
        environment_path,
        environment,
        "utf-8",
        "environment-toolchain-cwd",
    )
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["toolchain"]["capture_cwd"] = new
    write_json(manifest_path, manifest)
    reseal_manifest(root)


def mutate_toolchain_release(root: Path) -> None:
    toolchain_path = root / "final/toolchain.json"
    toolchain = load_json(toolchain_path, "E_MUTANT_SETUP")
    toolchain["channel"] = "1.89.0"
    toolchain["rustc"]["release"] = "1.89.0"
    toolchain["cargo"]["release"] = "1.89.0"
    write_json(toolchain_path, toolchain)
    environment_path = root / "raw/v3-2-environment.log"
    environment = environment_path.read_text(encoding="utf-8").replace("1.90.0", "1.89.0")
    write_text_lf(
        environment_path,
        environment,
        "utf-8",
        "environment-toolchain-release",
    )
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["toolchain"]["channel"] = "1.89.0"
    manifest["toolchain"]["rustc_release"] = "1.89.0"
    manifest["toolchain"]["cargo_release"] = "1.89.0"
    write_json(manifest_path, manifest)
    reseal_manifest(root)


def mutate_status_path(root: Path) -> None:
    run_id = "v3-2-focused-window-debug"
    status_path = root / f"runs/{run_id}.status.json"
    status = load_json(status_path, "E_MUTANT_SETUP")
    status["stdout"]["path"] = f"raw/{run_id}.stderr.log"
    write_json(status_path, status)
    reseal_manifest(root)


def mutate_literal_silently_normalized(root: Path) -> None:
    invocation_path = root / "final/invocation.json"
    invocation = load_json(invocation_path, "E_MUTANT_SETUP")
    canonical_output = invocation["canonical_paths"]["output_directory"]
    invocation["literal_argv"][2] = canonical_output
    invocation["literal_paths"]["output_directory"] = canonical_output
    write_json(invocation_path, invocation)
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["invocation_provenance"] = projection(invocation, include_execution=True)
    write_json(manifest_path, manifest)
    reseal_manifest(root)


def mutate_canonical_output(root: Path) -> None:
    invocation_path = root / "final/invocation.json"
    invocation = load_json(invocation_path, "E_MUTANT_SETUP")
    invocation["canonical_paths"]["output_directory"] = str(root.resolve(strict=True))
    write_json(invocation_path, invocation)
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["invocation_provenance"] = projection(invocation, include_execution=True)
    write_json(manifest_path, manifest)
    reseal_manifest(root)


def mutate_missing_literal_representation(root: Path) -> None:
    invocation_path = root / "final/invocation.json"
    invocation = load_json(invocation_path, "E_MUTANT_SETUP")
    invocation.pop("literal_paths")
    write_json(invocation_path, invocation)
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["invocation_provenance"] = projection(invocation, include_execution=True)
    write_json(manifest_path, manifest)
    reseal_manifest(root)


def mutate_manifest_provenance(root: Path) -> None:
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["invocation_provenance"]["canonical_paths"]["output_directory"] = str(root.resolve(strict=True))
    write_json(manifest_path, manifest)
    reseal_manifest(root)


def mutate_execution_cwd(root: Path) -> None:
    invocation_path = root / "final/invocation.json"
    invocation = load_json(invocation_path, "E_MUTANT_SETUP")
    old = invocation["execution"]["canonical_candidate_crate"]
    new = str(root.resolve(strict=True))
    invocation["execution"]["canonical_candidate_crate"] = new
    write_json(invocation_path, invocation)
    toolchain_path = root / "final/toolchain.json"
    toolchain = load_json(toolchain_path, "E_MUTANT_SETUP")
    toolchain["capture_cwd"] = new
    write_json(toolchain_path, toolchain)
    environment_path = root / "raw/v3-2-environment.log"
    environment = environment_path.read_text(encoding="utf-8").replace(old, new)
    write_text_lf(
        environment_path,
        environment,
        "utf-8",
        "environment-execution-cwd",
    )
    for run_id in RUN_IDS:
        status_path = root / "runs" / f"{run_id}.status.json"
        status = load_json(status_path, "E_MUTANT_SETUP")
        status["cwd"] = new
        write_json(status_path, status)
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["invocation_provenance"] = projection(invocation, include_execution=True)
    manifest["toolchain"]["capture_cwd"] = new
    write_json(manifest_path, manifest)
    reseal_manifest(root)



def rewrite_list_stdout(root: Path, transform: Callable[[bytes], bytes]) -> None:
    run_id = "v3-2-full-library-list"
    raw_path = root / f"raw/{run_id}.stdout.log"
    data = transform(raw_path.read_bytes())
    write_bytes_exact(raw_path, data, "cargo-list-bytes")
    status_path = root / f"runs/{run_id}.status.json"
    status = load_json(status_path, "E_MUTANT_SETUP")
    status["stdout"]["sha256"] = sha256(data)
    status["stdout"]["bytes"] = len(data)
    write_json(status_path, status)
    reseal_manifest(root)


def mutate_list_extra_footer(root: Path) -> None:
    rewrite_list_stdout(root, lambda data: data + b"438 tests, 0 benchmarks\n")


def mutate_list_incomplete(root: Path) -> None:
    rewrite_list_stdout(root, lambda data: data[:-1])


def mutate_list_malformed(root: Path) -> None:
    def transform(data: bytes) -> bytes:
        parts = data.split(b"\n")
        parts[0] = b"malformed cargo list record"
        return b"\n".join(parts)
    rewrite_list_stdout(root, transform)


def mutate_list_duplicate(root: Path) -> None:
    def transform(data: bytes) -> bytes:
        parts = data.split(b"\n")
        parts[-2] = parts[0]
        return b"\n".join(parts)
    rewrite_list_stdout(root, transform)

def verify_mutants(
    root: Path,
    invocation: dict[str, Any],
    strict_live_paths: bool,
) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    one_argument = copy.deepcopy(invocation)
    one_argument["runner_command"] = EXPECTED_RUNNER_COMMAND.replace(
        f" {SOURCE_REPOSITORY} {OFFICIAL_OUTPUT}", f" {OFFICIAL_OUTPUT}"
    )
    try:
        verify_invocation_record(one_argument, strict_live_paths=strict_live_paths)
    except EvidenceFailure as error:
        require(error.code == "E_RECEIPT_INVOCATION_ARITY", "E_MUTANT_WRONG_KILL", error.code)
        records.append({"id": "receipt-one-argument", "killed_by": error.code})
    else:
        raise EvidenceFailure("E_MUTANT_SURVIVED", "receipt-one-argument")

    records.extend(
        [
            expect_kill(root, "flat-raw-log", "E_LAYOUT_RAW", mutate_flat_raw, strict_live_paths),
            expect_kill(root, "flat-status", "E_LAYOUT_RUNS", mutate_flat_status, strict_live_paths),
            expect_kill(root, "inventory-missing", "E_LAYOUT_INVENTORY", mutate_inventory_missing, strict_live_paths),
            expect_kill(root, "inventory-431", "E_INVENTORY_COUNT", mutate_inventory_431, strict_live_paths),
            expect_kill(root, "inventory-duplicate", "E_INVENTORY_DUPLICATE", mutate_inventory_duplicate, strict_live_paths),
            expect_kill(root, "inventory-divergence", "E_INVENTORY_DIVERGENCE", mutate_inventory_divergence, strict_live_paths),
            expect_kill(root, "inventory-pin-drift", "E_INVENTORY_PIN", mutate_inventory_pin, strict_live_paths),
            expect_kill(root, "ambient-toolchain-cwd", "E_TOOLCHAIN_CWD", mutate_toolchain_cwd, strict_live_paths),
            expect_kill(root, "wrong-toolchain-release", "E_TOOLCHAIN_PIN", mutate_toolchain_release, strict_live_paths),
            expect_kill(root, "status-path-alias", "E_STATUS_PATH", mutate_status_path, strict_live_paths),
            expect_kill(
                root,
                "literal-argv-silent-normalization",
                "E_PATH_LITERAL_ARGV",
                mutate_literal_silently_normalized,
                strict_live_paths,
            ),
            expect_kill(root, "canonical-output-alteration", "E_PATH_CANONICAL_PIN", mutate_canonical_output, strict_live_paths),
            expect_kill(
                root,
                "missing-literal-representation",
                "E_PATH_LITERAL_FIELD",
                mutate_missing_literal_representation,
                strict_live_paths,
            ),
            expect_kill(root, "manifest-provenance-drift", "E_PATH_MANIFEST_DRIFT", mutate_manifest_provenance, strict_live_paths),
            expect_kill(root, "execution-cwd-drift", "E_CANDIDATE_CWD", mutate_execution_cwd, strict_live_paths),
            expect_kill(root, "list-extra-fake-footer", "E_LIST_LINE_COUNT", mutate_list_extra_footer, strict_live_paths),
            expect_kill(root, "list-incomplete-final-record", "E_LIST_INCOMPLETE", mutate_list_incomplete, strict_live_paths),
            expect_kill(root, "list-malformed-record", "E_LIST_GRAMMAR", mutate_list_malformed, strict_live_paths),
            expect_kill(root, "list-duplicate-record", "E_LIST_DUPLICATE", mutate_list_duplicate, strict_live_paths),
        ]
    )
    return records


def git_capture(arguments: list[str], code: str) -> str:
    result = subprocess.run(
        ["git", "-C", FOUNDATION_ROOT, *arguments],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    require(result.returncode == 0, code, result.stderr.decode("utf-8", "replace").strip())
    try:
        return result.stdout.decode("ascii").strip()
    except UnicodeDecodeError as error:
        raise EvidenceFailure(code, "non-ASCII Git output") from error


def verify_v3_2_source_files() -> dict[str, dict[str, Any]]:
    observed: dict[str, dict[str, Any]] = {}
    for artifact_id, expected in V3_2_SOURCE_FILES.items():
        path = Path(FOUNDATION_ROOT) / str(expected["path"])
        data = path.read_bytes()
        record = {"path": expected["path"], "sha256": sha256(data), "bytes": len(data)}
        require(record == expected, "E_V3_2_SOURCE_IDENTITY", artifact_id)
        observed[artifact_id] = record
    return observed


def verify_runner_sources(
    invocation: dict[str, Any],
    strict_live_paths: bool,
) -> dict[str, Any]:
    verify_invocation_record(invocation, strict_live_paths=strict_live_paths)
    source_files = verify_v3_2_source_files()
    require(
        git_capture(["rev-parse", f"{V3_2_SOURCE_COMMIT}^{{tree}}"], "E_V3_2_SOURCE_SEAL")
        == V3_2_SOURCE_TREE,
        "E_V3_2_SOURCE_SEAL",
        "source tree drift",
    )
    git_capture(["merge-base", "--is-ancestor", V3_2_SOURCE_COMMIT, "HEAD"], "E_V3_2_SOURCE_SEAL")
    git_capture(
        ["diff", "--quiet", V3_2_SOURCE_COMMIT, "--", V3_2_DIRECTORY_RELATIVE],
        "E_V3_2_SOURCE_DRIFT",
    )
    patch = V2_PATCH.read_bytes()
    require(sha256(patch) == PATCH_SHA256 and len(patch) == PATCH_BYTES, "E_PATCH_IDENTITY", "v2 patch drift")
    runner = RUNNER.read_bytes()
    require(
        sha256(runner) == V3_2_RUNNER_SHA256 and len(runner) == V3_2_RUNNER_BYTES,
        "E_RUNNER_IDENTITY",
        "v3.2 runner drift",
    )
    syntax = subprocess.run(["bash", "-n", str(RUNNER)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    require(syntax.returncode == 0, "E_RUNNER_SYNTAX", syntax.stderr.decode("utf-8", "replace"))
    source = runner.decode("utf-8")
    for sentinel in (
        'if [[ "$#" -ne 2 ]]',
        'literal_runner_argv0="$0"',
        'literal_source_repository="$1"',
        'literal_output_directory="$2"',
        'if [[ -e "$literal_output_directory" || -L "$literal_output_directory" ]]',
        'mkdir -p "$output_directory/raw" "$output_directory/runs" "$output_directory/final/inventory"',
        'candidate_crate="$(unset CDPATH; cd -P -- "$materialization_root/$crate_path" && pwd -P)"',
        'cd "$candidate_crate"',
        'toolchain_capture_cwd=$candidate_crate',
        'run_inventory_list || overall_exit=$?',
        'v3-2-full-library-test-inventory.txt',
        'manifest_path = root / "final" / "evidence_manifest.json"',
        'if len(list_lines) != expected_count:',
    ):
        require(sentinel in source, "E_RUNNER_SOURCE", f"missing {sentinel}")
    path_controls = load_json(V3_2_PATH_CONTROLS, "E_PATH_CONTROL_RECORD")
    expected_controls = [
        {"id": "tmp-private-tmp-resolution-equivalence", "accepted_by": "resolution-equivalence"},
        {"id": "v3-1-lexical-equality", "killed_by": "E_V3_1_FALSE_EQUALITY"},
        {"id": "different-existing-target", "killed_by": "E_PATH_OUTPUT_RESOLUTION"},
        {"id": "missing-target", "killed_by": "E_PATH_MISSING"},
        {"id": "literal-only-alteration", "killed_by": "E_PATH_OUTPUT_RESOLUTION"},
        {"id": "canonical-only-alteration", "killed_by": "E_PATH_OUTPUT_RESOLUTION"},
        {"id": "coordinated-move", "killed_by": "E_PATH_LITERAL_ARGV"},
        {"id": "manifest-only-provenance-drift", "killed_by": "E_PATH_MANIFEST_DRIFT"},
    ]
    require(
        path_controls
        == {
            "schema": "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-PATH-CONTROLS-V1",
            "control_count": len(expected_controls),
            "controls": expected_controls,
            "heavy_runner_invoked": False,
            "cohort_read": False,
        },
        "E_PATH_CONTROL_RECORD",
        "pre-seal control record drift",
    )
    return {
        "source_seal": {"commit": V3_2_SOURCE_COMMIT, "tree": V3_2_SOURCE_TREE},
        "directory": V3_2_DIRECTORY_RELATIVE,
        "files": source_files,
        "runner_sha256": sha256(runner),
        "runner_bytes": len(runner),
        "patch_sha256": sha256(patch),
        "patch_bytes": len(patch),
        "arity_contract": "static-and-mutant-checked-without-runner-execution",
        "path_controls_sha256": sha256(V3_2_PATH_CONTROLS.read_bytes()),
        "path_controls_bytes": len(V3_2_PATH_CONTROLS.read_bytes()),
    }


def verify_validation(root: Path, source_record: dict[str, Any], cohort_record: dict[str, Any]) -> None:
    validation = load_json(DIRECTORY / "validation.json", "E_VALIDATION_JSON")
    require(
        validation.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-VALIDATION-V1",
        "E_VALIDATION_SCHEMA",
        "schema drift",
    )
    artifacts = validation.get("artifacts", {})
    required = {
        "pre_run_plan": PLAN,
        "path_provenance_controls": PATH_CONTROLS,
        "runner": RUNNER,
        "invocation": INVOCATION,
        "certificate": Path(__file__).resolve(),
        "official_checker_stdout": OFFICIAL_CHECKER_STDOUT,
        "official_checker_stderr": OFFICIAL_CHECKER_STDERR,
        "cohort_manifest": root / "final/evidence_manifest.json",
        "toolchain_provenance": root / "final/toolchain.json",
        "inventory": root / INVENTORY_PATHS[0],
    }
    for artifact_id, path in required.items():
        data = path.read_bytes()
        expected = artifacts.get(artifact_id, {})
        require(expected.get("sha256") == sha256(data), "E_VALIDATION_ARTIFACT", artifact_id)
        require(expected.get("bytes") == len(data), "E_VALIDATION_ARTIFACT", artifact_id)
    require(validation.get("runtime_base") == {"commit": BASE_COMMIT, "tree": BASE_TREE}, "E_VALIDATION_BASE", "base drift")
    require(validation.get("v2_patch") == {"sha256": PATCH_SHA256, "bytes": PATCH_BYTES}, "E_VALIDATION_PATCH", "patch drift")
    require(validation.get("official_invocation", {}).get("runner_command") == EXPECTED_RUNNER_COMMAND, "E_VALIDATION_INVOCATION", "runner command drift")
    require(validation.get("official_invocation", {}).get("replay_command") == EXPECTED_REPLAY_COMMAND, "E_VALIDATION_INVOCATION", "replay command drift")
    require(validation.get("results", {}).get("cohort_digest") == cohort_record["cohort_digest"], "E_VALIDATION_COHORT", "cohort digest drift")
    require(validation.get("results", {}).get("mutants_killed") == 20, "E_VALIDATION_MUTANTS", "mutant count drift")
    require(validation.get("results", {}).get("run_count") == len(RUN_IDS), "E_VALIDATION_RUNS", "run count drift")
    require(validation.get("results", {}).get("official_runner_exit") == 0, "E_VALIDATION_RUNS", "runner exit drift")
    require(validation.get("results", {}).get("official_checker_exit") == 0, "E_VALIDATION_RUNS", "checker exit drift")
    require(source_record["runner_sha256"] == artifacts["runner"]["sha256"], "E_VALIDATION_ARTIFACT", "runner source drift")
    provenance = validation.get("path_provenance", {})
    require(provenance.get("official_strict_resolution_passed") is True, "E_VALIDATION_PROVENANCE", "strict proof absent")
    require(provenance.get("literal_output_directory") == OFFICIAL_OUTPUT, "E_VALIDATION_PROVENANCE", "literal output drift")
    require(provenance.get("canonical_output_directory") == CANONICAL_OFFICIAL_OUTPUT, "E_VALIDATION_PROVENANCE", "canonical output drift")
    require(provenance.get("literal_and_canonical_lexically_distinct") is True, "E_VALIDATION_PROVENANCE", "alias distinction absent")
    require(
        provenance.get("canonical_candidate_crate") == cohort_record["canonical_candidate_crate"],
        "E_VALIDATION_PROVENANCE",
        "candidate CWD drift",
    )
    require(provenance.get("all_command_cwds_equal") is True, "E_VALIDATION_PROVENANCE", "CWD equality absent")
    stdout = OFFICIAL_CHECKER_STDOUT.read_text(encoding="utf-8")
    stderr = OFFICIAL_CHECKER_STDERR.read_bytes()
    stdout_lines = stdout.splitlines()
    require(len(stdout_lines) == 2 and stdout_lines[1] == PASS_TOKEN, "E_VALIDATION_CHECKER_LOG", "PASS token absent")
    try:
        official_record = json.loads(stdout_lines[0])
    except json.JSONDecodeError as error:
        raise EvidenceFailure("E_VALIDATION_CHECKER_LOG", "official checker JSON malformed") from error
    require(
        official_record.get("verification_mode") == "strict-official-live",
        "E_VALIDATION_CHECKER_LOG",
        "official checker mode drift",
    )
    require(
        official_record.get("strict_live_paths") is True,
        "E_VALIDATION_CHECKER_LOG",
        "official strictness flag drift",
    )
    require(
        official_record.get("resolved_cohort_root") == CANONICAL_OFFICIAL_OUTPUT,
        "E_VALIDATION_CHECKER_LOG",
        "official cohort root drift",
    )
    require(
        official_record.get("source") == source_record,
        "E_VALIDATION_CHECKER_LOG",
        "official source identity drift",
    )
    require(
        official_record.get("cohort") == cohort_record,
        "E_VALIDATION_CHECKER_LOG",
        "official checker cohort drift",
    )
    require(
        official_record.get("mutants_killed") == EXPECTED_MUTANT_KILLS,
        "E_VALIDATION_CHECKER_LOG",
        "official mutant record drift",
    )
    require(stderr == b"", "E_VALIDATION_CHECKER_LOG", "official checker stderr not empty")


def verify_receipt_event(path: Path, invocation: dict[str, Any]) -> dict[str, Any]:
    event = load_json(path, "E_RECEIPT_EVENT")
    payload = event.get("payload", {})
    require(event.get("kind") == "artifact", "E_RECEIPT_EVENT", "not artifact event")
    command = str(payload.get("command", ""))
    runner_token, arguments = parse_runner_tokens(command, "E_RECEIPT_INVOCATION_PARSE")
    require(len(arguments) == 2, "E_RECEIPT_INVOCATION_ARITY", f"observed {len(arguments)}")
    require(command == invocation["runner_command"], "E_RECEIPT_INVOCATION_COMMAND", "event command drift")
    require(runner_token == RUNNER_RELATIVE, "E_RECEIPT_INVOCATION_COMMAND", "runner path drift")
    require(arguments == [SOURCE_REPOSITORY, OFFICIAL_OUTPUT], "E_RECEIPT_INVOCATION_ARGUMENTS", repr(arguments))
    data = RUNNER.read_bytes()
    require(payload.get("path") == RUNNER_RELATIVE, "E_RECEIPT_PATH", "runner path drift")
    require(payload.get("sha256") == sha256(data), "E_RECEIPT_DIGEST", "runner hash drift")
    require(payload.get("bytes") == len(data), "E_RECEIPT_DIGEST", "runner bytes drift")
    return {"id": event.get("id"), "content_sha256": event.get("content_sha256")}


def verify_file_identity(path: Path, record: dict[str, Any], code: str) -> dict[str, Any]:
    data = path.read_bytes()
    observed = {"path": record.get("path"), "sha256": sha256(data), "bytes": len(data)}
    require(observed == record, code, str(record.get("path", path)))
    return observed


def official_interpreter_record() -> dict[str, Any]:
    observed = interpreter_identity()
    expected_observed = {
        "implementation": "CPython",
        "version": HOST_PYTHON_VERSION,
        "version_info": [3, 9, 6, "final", 0],
        "hexversion": HOST_PYTHON_HEXVERSION,
        "cache_tag": HOST_PYTHON_CACHE_TAG,
        "compiler": HOST_PYTHON_COMPILER,
        "executable_literal": HOST_PYTHON_LITERAL,
        "executable_canonical": HOST_PYTHON_LITERAL,
        "executable_sha256": HOST_PYTHON_SHA256,
        "executable_bytes": HOST_PYTHON_BYTES,
        "pathlib_canonical": HOST_PYTHON_PATHLIB,
        "pathlib_sha256": HOST_PYTHON_PATHLIB_SHA256,
        "pathlib_bytes": HOST_PYTHON_PATHLIB_BYTES,
    }
    require(observed == expected_observed, "E_PYTHON_IDENTITY", repr(observed))
    framework = Path(HOST_PYTHON_FRAMEWORK).read_bytes()
    require(
        sha256(framework) == HOST_PYTHON_FRAMEWORK_SHA256
        and len(framework) == HOST_PYTHON_FRAMEWORK_BYTES,
        "E_PYTHON_FRAMEWORK_IDENTITY",
        HOST_PYTHON_FRAMEWORK,
    )
    return {
        **expected_observed,
        "framework": {
            "path": HOST_PYTHON_FRAMEWORK,
            "sha256": HOST_PYTHON_FRAMEWORK_SHA256,
            "bytes": HOST_PYTHON_FRAMEWORK_BYTES,
        },
        "stdlib_pathlib": {
            "path": HOST_PYTHON_PATHLIB,
            "sha256": HOST_PYTHON_PATHLIB_SHA256,
            "bytes": HOST_PYTHON_PATHLIB_BYTES,
        },
    }


def verify_write_control_results(invocation: dict[str, Any]) -> dict[str, Any]:
    binding = invocation.get("preseal_write_controls")
    require(isinstance(binding, dict), "E_WRITE_CONTROL_BINDING", "binding missing")
    control_file = binding.get("results")
    require(isinstance(control_file, dict), "E_WRITE_CONTROL_BINDING", "results identity missing")
    require(control_file.get("path") == f"{CHECKER_RELATIVE.rsplit('/', 1)[0]}/WRITE_SITE_CONTROL_RESULTS.json", "E_WRITE_CONTROL_BINDING", "results path drift")
    verify_file_identity(WRITE_CONTROLS, control_file, "E_WRITE_CONTROL_BINDING")
    record = load_json(WRITE_CONTROLS, "E_WRITE_CONTROL_RECORD")
    require(
        record.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-3-WRITE-CONTROL-RESULTS-V1",
        "E_WRITE_CONTROL_RECORD",
        "schema drift",
    )
    checker_data = Path(__file__).read_bytes()
    require(
        record.get("checker_source")
        == {"sha256": sha256(checker_data), "bytes": len(checker_data)},
        "E_WRITE_CONTROL_SOURCE",
        "checker source drift",
    )
    runs = record.get("runs")
    require(isinstance(runs, list) and len(runs) == 2, "E_WRITE_CONTROL_RUNS", "expected two interpreters")
    expected_interpreters = {
        "host-cpython-3.9.6": {
            "implementation": "CPython",
            "version": HOST_PYTHON_VERSION,
            "version_info": [3, 9, 6, "final", 0],
            "executable_canonical": HOST_PYTHON_LITERAL,
            "executable_sha256": HOST_PYTHON_SHA256,
            "executable_bytes": HOST_PYTHON_BYTES,
            "pathlib_canonical": HOST_PYTHON_PATHLIB,
            "pathlib_sha256": HOST_PYTHON_PATHLIB_SHA256,
            "pathlib_bytes": HOST_PYTHON_PATHLIB_BYTES,
        },
        "bundled-cpython-3.12.13": {
            "implementation": "CPython",
            "version": MODERN_PYTHON_VERSION,
            "version_info": [3, 12, 13, "final", 0],
            "executable_canonical": MODERN_PYTHON_LITERAL,
            "executable_sha256": MODERN_PYTHON_SHA256,
            "executable_bytes": MODERN_PYTHON_BYTES,
        },
    }
    observed_ids: list[str] = []
    for run in runs:
        require(isinstance(run, dict), "E_WRITE_CONTROL_RUNS", "malformed run")
        run_id = str(run.get("id", ""))
        observed_ids.append(run_id)
        expected_interpreter = expected_interpreters.get(run_id)
        require(expected_interpreter is not None, "E_WRITE_CONTROL_INTERPRETER", run_id)
        require(run.get("exit_code") == 0, "E_WRITE_CONTROL_EXIT", run_id)
        stdout_record = run.get("stdout")
        stderr_record = run.get("stderr")
        require(isinstance(stdout_record, dict) and isinstance(stderr_record, dict), "E_WRITE_CONTROL_LOG", run_id)
        stdout_path = Path(FOUNDATION_ROOT) / str(stdout_record.get("path", ""))
        stderr_path = Path(FOUNDATION_ROOT) / str(stderr_record.get("path", ""))
        verify_file_identity(stdout_path, stdout_record, "E_WRITE_CONTROL_LOG")
        verify_file_identity(stderr_path, stderr_record, "E_WRITE_CONTROL_LOG")
        require(stderr_path.read_bytes() == b"", "E_WRITE_CONTROL_LOG", f"{run_id} stderr")
        stdout_lines = stdout_path.read_text(encoding="utf-8").splitlines()
        require(
            len(stdout_lines) == 2 and stdout_lines[1] == WRITE_CONTROL_PASS_TOKEN,
            "E_WRITE_CONTROL_LOG",
            f"{run_id} PASS token",
        )
        try:
            run_record = json.loads(stdout_lines[0])
        except json.JSONDecodeError as error:
            raise EvidenceFailure("E_WRITE_CONTROL_LOG", f"{run_id}: malformed JSON") from error
        require(run_record == run.get("record"), "E_WRITE_CONTROL_LOG", f"{run_id} embedded record")
        require(
            run_record.get("schema")
            == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-3-WRITE-CONTROL-RUN-V1",
            "E_WRITE_CONTROL_SCHEMA",
            run_id,
        )
        require(run_record.get("checker_source") == source_write_audit(), "E_WRITE_CONTROL_SOURCE", run_id)
        require(
            [item.get("id") for item in run_record.get("write_sites_exercised", [])]
            == list(EXPECTED_WRITE_SITE_IDS),
            "E_WRITE_SITE_EXECUTION_SET",
            run_id,
        )
        require(
            run_record.get("negative_controls")
            == [
                {"id": "reject-carriage-return", "killed_by": "E_WRITE_NEWLINE"},
                {"id": "reject-nonascii-inventory", "killed_by": "E_WRITE_ENCODING"},
                {"id": "reject-unknown-site", "killed_by": "E_WRITE_SITE"},
            ],
            "E_WRITE_CONTROL_NEGATIVES",
            run_id,
        )
        require(run_record.get("cohort_read") is False, "E_WRITE_CONTROL_SCOPE", run_id)
        require(run_record.get("runner_executions") == 0, "E_WRITE_CONTROL_SCOPE", run_id)
        require(
            run_record.get("official_checker_execution_budget_consumed") is False,
            "E_WRITE_CONTROL_SCOPE",
            run_id,
        )
        interpreter = run_record.get("interpreter")
        require(isinstance(interpreter, dict), "E_WRITE_CONTROL_INTERPRETER", run_id)
        for key, expected_value in expected_interpreter.items():
            require(interpreter.get(key) == expected_value, "E_WRITE_CONTROL_INTERPRETER", f"{run_id}:{key}")
    require(observed_ids == list(expected_interpreters), "E_WRITE_CONTROL_RUNS", repr(observed_ids))
    require(binding.get("runner_executions") == 0, "E_EXECUTION_BUDGET", "control runner count")
    require(binding.get("cohort_read") is False, "E_EXECUTION_BUDGET", "control cohort read")
    return {
        "results_sha256": sha256(WRITE_CONTROLS.read_bytes()),
        "results_bytes": len(WRITE_CONTROLS.read_bytes()),
        "interpreter_runs": observed_ids,
        "write_sites": list(EXPECTED_WRITE_SITE_IDS),
    }


def verify_failed_v3_2_execution(invocation: dict[str, Any]) -> dict[str, Any]:
    record = invocation.get("v3_2_failed_checker_execution")
    require(isinstance(record, dict), "E_V3_2_FAILURE_BINDING", "record missing")
    stdout_path = Path(V3_2_FAILED_STDOUT)
    stderr_path = Path(V3_2_FAILED_STDERR)
    stdout = stdout_path.read_bytes()
    stderr = stderr_path.read_bytes()
    expected = {
        "execution_count": 1,
        "exit_code": 1,
        "checker_source": {
            "path": V3_2_SOURCE_FILES["failed_checker"]["path"],
            "sha256": V3_2_FAILED_CHECKER_SHA256,
            "bytes": V3_2_FAILED_CHECKER_BYTES,
        },
        "stdout": {
            "literal_path": V3_2_FAILED_STDOUT,
            "canonical_path": str(stdout_path.resolve(strict=True)),
            "sha256": V3_2_FAILED_STDOUT_SHA256,
            "bytes": V3_2_FAILED_STDOUT_BYTES,
        },
        "stderr": {
            "literal_path": V3_2_FAILED_STDERR,
            "canonical_path": str(stderr_path.resolve(strict=True)),
            "sha256": V3_2_FAILED_STDERR_SHA256,
            "bytes": V3_2_FAILED_STDERR_BYTES,
        },
        "failure_class": "Python-3.9-Path.write_text-newline-keyword-TypeError",
    }
    require(record == expected, "E_V3_2_FAILURE_BINDING", "invocation failure record drift")
    require(sha256(stdout) == V3_2_FAILED_STDOUT_SHA256 and len(stdout) == 0, "E_V3_2_FAILED_LOG", "stdout drift")
    require(
        sha256(stderr) == V3_2_FAILED_STDERR_SHA256 and len(stderr) == V3_2_FAILED_STDERR_BYTES,
        "E_V3_2_FAILED_LOG",
        "stderr drift",
    )
    require(
        b"write_text() got an unexpected keyword argument 'newline'" in stderr,
        "E_V3_2_FAILED_LOG",
        "expected Python 3.9 traceback absent",
    )
    return expected


def verify_manifest_binding_boundary(root: Path) -> dict[str, Any]:
    manifest_path = root / "final/evidence_manifest.json"
    data = manifest_path.read_bytes()
    require(
        sha256(data) == V3_2_MANIFEST_SHA256 and len(data) == V3_2_MANIFEST_BYTES,
        "E_MANIFEST_IDENTITY",
        "v3.2 manifest drift",
    )
    manifest = load_json(manifest_path, "E_MANIFEST_JSON")
    runtime = manifest.get("runtime_base", {})
    toolchain = manifest.get("toolchain", {})
    inventory = manifest.get("inventory", {})
    bound = {
        "runtime_base": {
            "commit": runtime.get("commit"),
            "tree": runtime.get("tree"),
            "cargo_toml_sha256": runtime.get("cargo_toml_sha256"),
            "cargo_lock_sha256": runtime.get("cargo_lock_sha256"),
        },
        "candidate_patch": manifest.get("candidate_patch"),
        "runner_sha256": manifest.get("runner_sha256"),
        "toolchain": {
            "file_sha256": toolchain.get("file_sha256"),
            "channel": toolchain.get("channel"),
            "rustc_release": toolchain.get("rustc_release"),
            "rustc_commit": toolchain.get("rustc_commit"),
            "cargo_release": toolchain.get("cargo_release"),
            "cargo_commit": toolchain.get("cargo_commit"),
        },
        "inventory": {
            "count": inventory.get("count"),
            "sha256": inventory.get("sha256"),
            "canonical_path": inventory.get("canonical_path"),
            "runs_equal": inventory.get("runs_equal"),
        },
    }
    expected_bound = {
        "runtime_base": {
            "commit": BASE_COMMIT,
            "tree": BASE_TREE,
            "cargo_toml_sha256": CARGO_TOML_SHA256,
            "cargo_lock_sha256": CARGO_LOCK_SHA256,
        },
        "candidate_patch": {"sha256": PATCH_SHA256, "bytes": PATCH_BYTES},
        "runner_sha256": V3_2_RUNNER_SHA256,
        "toolchain": {
            "file_sha256": TOOLCHAIN_SHA256,
            "channel": TOOLCHAIN_RELEASE,
            "rustc_release": TOOLCHAIN_RELEASE,
            "rustc_commit": RUSTC_COMMIT,
            "cargo_release": TOOLCHAIN_RELEASE,
            "cargo_commit": CARGO_COMMIT,
        },
        "inventory": {
            "count": INVENTORY_COUNT,
            "sha256": INVENTORY_SHA256,
            "canonical_path": INVENTORY_PATHS[0],
            "runs_equal": True,
        },
    }
    require(bound == expected_bound, "E_MANIFEST_BINDING_SCOPE", repr(bound))
    checker_identity_keys: list[str] = []
    non_identity_checker_rules: list[str] = []
    stack: list[Any] = [manifest]
    while stack:
        item = stack.pop()
        if isinstance(item, dict):
            for key, value in item.items():
                normalized_key = str(key).lower()
                if normalized_key == "checker_rule":
                    non_identity_checker_rules.append(str(key))
                elif "checker" in normalized_key or "certificate" in normalized_key:
                    checker_identity_keys.append(str(key))
                stack.append(value)
        elif isinstance(item, list):
            stack.extend(item)
    checker_files = [
        str(item.get("path", ""))
        for item in manifest.get("files", [])
        if isinstance(item, dict)
        and ("checker" in str(item.get("path", "")).lower() or "certificate" in str(item.get("path", "")).lower())
    ]
    require(
        non_identity_checker_rules == ["checker_rule"],
        "E_MANIFEST_CHECKER_SCOPE",
        repr(non_identity_checker_rules),
    )
    require(
        not checker_identity_keys and not checker_files,
        "E_MANIFEST_CHECKER_SCOPE",
        repr(checker_identity_keys + checker_files),
    )
    require(V3_2_FAILED_CHECKER_SHA256.encode("ascii") not in data, "E_MANIFEST_CHECKER_SCOPE", "checker SHA bound")
    require(V3_2_FAILED_STDERR_SHA256.encode("ascii") not in data, "E_MANIFEST_CHECKER_SCOPE", "stderr SHA bound")
    require(V3_2_SOURCE_COMMIT.encode("ascii") not in data, "E_MANIFEST_CHECKER_SCOPE", "Foundation source seal bound")
    return {
        "manifest": {"sha256": sha256(data), "bytes": len(data)},
        "binds": bound,
        "does_not_bind": {
            "failed_checker_source_identity": True,
            "failed_checker_execution_logs": True,
            "foundation_v3_2_source_seal": True,
            "checker_identity_key_count": 0,
            "checker_or_certificate_file_count": 0,
            "non_identity_path_resolution_keys": ["checker_rule"],
        },
    }


def cohort_snapshot(root: Path) -> dict[str, Any]:
    ensure_no_symlinks(root)
    records = [file_record(path, root) for path in sorted(root.rglob("*")) if path.is_file()]
    encoded = json.dumps(records, sort_keys=True, separators=(",", ":")).encode("ascii")
    return {"file_count": len(records), "digest": sha256(encoded), "files": records}


def verify_v3_3_invocation(record: dict[str, Any], cohort_literal: Path) -> dict[str, Any]:
    require(
        record.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-3-CHECKER-ONLY-INVOCATION-V1",
        "E_V3_3_INVOCATION_SCHEMA",
        "schema drift",
    )
    require(record.get("mode") == "checker-only-inherited-v3-2-cohort", "E_V3_3_INVOCATION_MODE", "mode drift")
    require(
        record.get("foundation_recovery_base")
        == {"commit": FOUNDATION_BASE_COMMIT, "tree": FOUNDATION_BASE_TREE},
        "E_V3_3_FOUNDATION_BASE",
        "base drift",
    )
    checker_data = Path(__file__).read_bytes()
    require(
        record.get("new_checker")
        == {
            "path": CHECKER_RELATIVE,
            "sha256": sha256(checker_data),
            "bytes": len(checker_data),
            "schema": SCHEMA,
            "pass_token": PASS_TOKEN,
        },
        "E_V3_3_CHECKER_IDENTITY",
        "checker drift",
    )
    interpreter = official_interpreter_record()
    require(record.get("official_interpreter") == interpreter, "E_PYTHON_IDENTITY", "invocation interpreter drift")
    budget = record.get("execution_budget")
    require(
        budget
        == {
            "runner_executions_authorized": 0,
            "runner_executions_in_v3_3": 0,
            "official_checker_executions_authorized": 1,
            "official_checker_executions_required": 1,
            "preseal_control_executions_total": 6,
            "preseal_final_source_control_runs": 2,
            "preseal_superseded_source_control_runs": 4,
            "preseal_controls_read_official_cohort": False,
            "preseal_controls_consume_official_checker_budget": False,
        },
        "E_EXECUTION_BUDGET",
        repr(budget),
    )
    inherited = record.get("inherited_cohort")
    require(isinstance(inherited, dict), "E_INHERITED_COHORT_BINDING", "record missing")
    require(inherited.get("literal_path") == OFFICIAL_OUTPUT, "E_INHERITED_COHORT_BINDING", "literal path drift")
    require(inherited.get("canonical_path") == CANONICAL_OFFICIAL_OUTPUT, "E_INHERITED_COHORT_BINDING", "canonical path drift")
    require(
        inherited.get("canonicalization")
        == {
            "rule": "Path.resolve(strict=True)",
            "comparison": "resolution-equivalence-not-lexical-equality",
        },
        "E_INHERITED_COHORT_BINDING",
        "canonicalization drift",
    )
    require(str(cohort_literal) == OFFICIAL_OUTPUT, "E_INHERITED_COHORT_LITERAL", str(cohort_literal))
    require(str(cohort_literal.resolve(strict=True)) == CANONICAL_OFFICIAL_OUTPUT, "E_INHERITED_COHORT_CANONICAL", str(cohort_literal))
    require(
        inherited.get("manifest")
        == {"path": "final/evidence_manifest.json", "sha256": V3_2_MANIFEST_SHA256, "bytes": V3_2_MANIFEST_BYTES},
        "E_INHERITED_COHORT_BINDING",
        "manifest drift",
    )
    require(
        inherited.get("cohort_digest")
        == {
            "sha256": V3_2_COHORT_DIGEST,
            "algorithm": "sha256(canonical-json(manifest.files-in-recorded-order + manifest-file-record);sort_keys,separators)",
        },
        "E_INHERITED_COHORT_BINDING",
        "cohort digest drift",
    )
    execution = record.get("official_execution")
    require(isinstance(execution, dict), "E_V3_3_EXECUTION_BINDING", "record missing")
    checker_absolute = f"{FOUNDATION_ROOT}/{CHECKER_RELATIVE}"
    expected_argv = [HOST_PYTHON_LITERAL, checker_absolute, "--cohort", OFFICIAL_OUTPUT]
    require(execution.get("literal_argv") == expected_argv, "E_V3_3_EXECUTION_BINDING", "argv drift")
    observed_argv = [sys.executable, str(Path(sys.argv[0]).resolve(strict=True)), *sys.argv[1:]]
    require(observed_argv == expected_argv, "E_V3_3_EXECUTION_BINDING", repr(observed_argv))
    require(execution.get("working_directory") == FOUNDATION_ROOT, "E_V3_3_EXECUTION_BINDING", "cwd binding drift")
    require(str(Path.cwd().resolve(strict=True)) == FOUNDATION_ROOT, "E_V3_3_EXECUTION_CWD", str(Path.cwd()))
    stdout_record = execution.get("stdout")
    stderr_record = execution.get("stderr")
    require(isinstance(stdout_record, dict) and isinstance(stderr_record, dict), "E_V3_3_EXECUTION_BINDING", "log paths missing")
    for stream, log_record in (("stdout", stdout_record), ("stderr", stderr_record)):
        literal = str(log_record.get("literal_path", ""))
        canonical = str(log_record.get("canonical_path", ""))
        require(literal.startswith("/tmp/foundation-pair-adapter-v3-3-checker-official."), "E_V3_3_EXECUTION_BINDING", stream)
        require(str(Path(literal).resolve(strict=True)) == canonical, "E_V3_3_EXECUTION_BINDING", f"{stream} resolution")
    expected_command = (
        f"cd {FOUNDATION_ROOT} && {HOST_PYTHON_LITERAL} {checker_absolute} --cohort {OFFICIAL_OUTPUT} "
        f"> {stdout_record['literal_path']} 2> {stderr_record['literal_path']}"
    )
    require(execution.get("shell_command") == expected_command, "E_V3_3_EXECUTION_BINDING", "command drift")
    controls = verify_write_control_results(record)
    failed = verify_failed_v3_2_execution(record)
    return {
        "interpreter": interpreter,
        "write_controls": controls,
        "failed_v3_2_execution": failed,
        "official_execution": execution,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cohort", type=Path)
    parser.add_argument("--write-controls-only", action="store_true")
    args = parser.parse_args()

    if args.write_controls_only:
        require(args.cohort is None, "E_WRITE_CONTROL_MODE", "control mode is exclusive")
        print(json.dumps(write_control_record(), sort_keys=True, separators=(",", ":")))
        print(WRITE_CONTROL_PASS_TOKEN)
        return 0

    require(args.cohort is not None, "E_V3_3_MODE", "--cohort is required")
    invocation = load_json(INVOCATION, "E_V3_3_INVOCATION_JSON")
    v3_3_provenance = verify_v3_3_invocation(invocation, args.cohort)
    v3_2_invocation = load_json(V3_2_INVOCATION, "E_INVOCATION_JSON")
    source_record = verify_runner_sources(v3_2_invocation, strict_live_paths=True)
    require(
        invocation.get("inherited_v3_2_source") == source_record,
        "E_V3_2_SOURCE_BINDING",
        "v3.2 source record drift",
    )
    cohort_root = args.cohort.resolve(strict=True)
    before_snapshot = cohort_snapshot(cohort_root)
    cohort_record = verify_cohort(
        cohort_root,
        enforce_official_root=True,
        strict_live_paths=True,
    )
    require(cohort_record.get("manifest_sha256") == V3_2_MANIFEST_SHA256, "E_MANIFEST_IDENTITY", "manifest SHA drift")
    require(cohort_record.get("cohort_digest") == V3_2_COHORT_DIGEST, "E_COHORT_DIGEST", "cohort digest drift")
    require(before_snapshot.get("file_count") == 35, "E_COHORT_FILE_COUNT", repr(before_snapshot.get("file_count")))
    manifest_boundary = verify_manifest_binding_boundary(cohort_root)
    inherited = invocation.get("inherited_cohort", {})
    require(inherited.get("file_count") == 35, "E_INHERITED_COHORT_BINDING", "file count drift")
    for artifact_id, relative in (
        ("final_invocation", "final/invocation.json"),
        ("toolchain", "final/toolchain.json"),
        ("inventory", INVENTORY_PATHS[0]),
    ):
        expected = inherited.get(artifact_id)
        require(isinstance(expected, dict), "E_INHERITED_COHORT_BINDING", artifact_id)
        verify_file_identity(cohort_root / relative, expected, "E_INHERITED_COHORT_BINDING")
    mutants = verify_mutants(cohort_root, v3_2_invocation, strict_live_paths=True)
    require(mutants == EXPECTED_MUTANT_KILLS, "E_MUTANT_COUNT", repr(mutants))
    cohort_record_after = verify_cohort(
        cohort_root,
        enforce_official_root=True,
        strict_live_paths=True,
    )
    after_snapshot = cohort_snapshot(cohort_root)
    require(cohort_record_after == cohort_record, "E_OFFICIAL_COHORT_MUTATED", "semantic verification drift")
    require(after_snapshot == before_snapshot, "E_OFFICIAL_COHORT_MUTATED", "byte snapshot drift")

    record = {
        "schema": SCHEMA,
        "verdict": "checker-only-v3-3-evidence-pass-awaiting-independent-review",
        "verification_mode": "strict-read-only-inherited-v3-2-cohort",
        "strict_live_paths": True,
        "literal_cohort_root": str(args.cohort),
        "resolved_cohort_root": str(cohort_root),
        "v3_3_provenance": v3_3_provenance,
        "inherited_v3_2_source": source_record,
        "inherited_v3_2_cohort": cohort_record,
        "manifest_binding_boundary": manifest_boundary,
        "official_cohort_before": before_snapshot,
        "official_cohort_after": after_snapshot,
        "official_cohort_unchanged": True,
        "mutants_killed": mutants,
        "execution_accounting": {
            "v3_3_runner_executions": 0,
            "v3_3_official_checker_executions": 1,
            "mutants_confined_to_fresh_temporary_clones": True,
        },
        "scope_limits": [
            "this checker-only amendment does not execute the v3.2 runner",
            "the inherited v3.2 manifest does not bind the failed checker identity or failure logs",
            "runtime semantic repairs remain candidate evidence and are not applied to production",
            "no packet transition, promotion, BODY/LEARNING rung, science, language, or living-mind credit",
        ],
    }
    print(json.dumps(record, sort_keys=True, separators=(",", ":")))
    print(PASS_TOKEN)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (EvidenceFailure, OSError) as error:
        print(f"ENGINE-PROJECTED-PAIR-ADAPTER-V3-3-CHECKER-CERTIFICATE-FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
