#!/usr/bin/env python3
"""Verify the evidence-only v3.2 cohort for the immutable v2 runtime candidate.

The heavy runner is intentionally absent from CI. This checker verifies a
runner-created cohort, exact layout and digests, in-crate toolchain provenance,
three independent 438-test inventories, direct resealed mutants, and optionally
the official Foundation runner receipt command. A separate early-exit mode
tests path provenance on disposable empty directories without reading a cohort
or invoking the runner. It grants no runtime or rung credit.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import shlex
import shutil
import subprocess
import tempfile
from pathlib import Path, PurePosixPath
from typing import Any, Callable


SCHEMA = "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-CERTIFICATE-V1"
PASS_TOKEN = "ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-CERTIFICATE-PASS"
DIRECTORY = Path(__file__).resolve().parent
RUNNER = DIRECTORY / "candidate_bound_evidence_runner_v3_2.sh"
INVOCATION = DIRECTORY / "invocation.json"
PLAN = DIRECTORY / "PRE_RUN_PLAN.md"
PATH_CONTROLS = DIRECTORY / "PATH_PROVENANCE_CONTROL_RESULTS.json"
OFFICIAL_CHECKER_STDOUT = DIRECTORY / "official_checker.stdout.txt"
OFFICIAL_CHECKER_STDERR = DIRECTORY / "official_checker.stderr.txt"
V2_DIRECTORY = DIRECTORY.parent / "engine_projected_pair_adapter_v2"
V2_PATCH = V2_DIRECTORY / "engine_projected_pair_adapter_v2.patch"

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


def write_json(path: Path, value: dict[str, Any]) -> None:
    path.write_text(
        json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )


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
    static_invocation = load_json(INVOCATION, "E_INVOCATION_JSON")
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


def clone_and_mutate(root: Path, mutation: Callable[[Path], None]) -> Path:
    temporary = Path(tempfile.mkdtemp(prefix="foundation-v3-2-evidence-mutant-"))
    target = temporary / "cohort"
    shutil.copytree(root, target)
    mutation(target)
    return target


def expect_kill(
    root: Path,
    mutant_id: str,
    expected_code: str,
    mutation: Callable[[Path], None],
    strict_live_paths: bool,
) -> dict[str, str]:
    target = clone_and_mutate(root, mutation)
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
        path.write_text("\n".join(new_lines) + "\n", encoding="ascii", newline="\n")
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
    environment_path.write_text(environment, encoding="utf-8", newline="\n")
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
    environment_path.write_text(environment, encoding="utf-8", newline="\n")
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
    environment_path.write_text(environment, encoding="utf-8", newline="\n")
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
    raw_path.write_bytes(data)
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


def verify_runner_sources(
    invocation: dict[str, Any],
    strict_live_paths: bool,
) -> dict[str, Any]:
    verify_invocation_record(invocation, strict_live_paths=strict_live_paths)
    patch = V2_PATCH.read_bytes()
    require(sha256(patch) == PATCH_SHA256 and len(patch) == PATCH_BYTES, "E_PATCH_IDENTITY", "v2 patch drift")
    runner = RUNNER.read_bytes()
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
    path_controls = load_json(PATH_CONTROLS, "E_PATH_CONTROL_RECORD")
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
        "runner_sha256": sha256(runner),
        "runner_bytes": len(runner),
        "patch_sha256": sha256(patch),
        "patch_bytes": len(patch),
        "arity_contract": "static-and-mutant-checked-without-runner-execution",
        "path_controls_sha256": sha256(PATH_CONTROLS.read_bytes()),
        "path_controls_bytes": len(PATH_CONTROLS.read_bytes()),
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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cohort", type=Path)
    parser.add_argument("--receipt-event", type=Path)
    parser.add_argument("--path-controls-only", action="store_true")
    args = parser.parse_args()

    if args.path_controls_only:
        require(args.cohort is None and args.receipt_event is None, "E_PATH_CONTROL_MODE", "control mode is exclusive")
        print(json.dumps(path_control_record(), sort_keys=True, separators=(",", ":")))
        print(PATH_CONTROL_PASS_TOKEN)
        return 0

    official_mode = args.cohort is not None
    strict_live_paths = official_mode
    invocation = load_json(INVOCATION, "E_INVOCATION_JSON")
    source_record = verify_runner_sources(invocation, strict_live_paths=strict_live_paths)
    cohort_root = args.cohort.resolve(strict=True) if official_mode else DIRECTORY
    cohort_record = verify_cohort(
        cohort_root,
        enforce_official_root=official_mode,
        strict_live_paths=strict_live_paths,
    )
    mutants = verify_mutants(cohort_root, invocation, strict_live_paths=strict_live_paths)
    require(mutants == EXPECTED_MUTANT_KILLS, "E_MUTANT_COUNT", repr(mutants))
    if args.cohort is None:
        verify_validation(cohort_root, source_record, cohort_record)
    receipt = None
    if args.receipt_event:
        receipt = verify_receipt_event(args.receipt_event, invocation)

    record = {
        "schema": SCHEMA,
        "verdict": "evidence-only-v3-2-candidate-awaiting-independent-review",
        "verification_mode": "strict-official-live" if official_mode else "durable-foundation-snapshot",
        "strict_live_paths": strict_live_paths,
        "resolved_cohort_root": str(Path(cohort_root).resolve(strict=True)),
        "source": source_record,
        "cohort": cohort_record,
        "mutants_killed": mutants,
        "receipt": receipt,
        "scope_limits": [
            "immutable v2 runtime semantics are not re-reviewed or promoted by this checker",
            "raw log bytes may vary honestly; normalized inventory and green outcomes are pinned",
            "no production integration, packet transition, BODY/LEARNING rung, science, language, or living-mind credit",
        ],
    }
    print(json.dumps(record, sort_keys=True, separators=(",", ":")))
    print(PASS_TOKEN)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (EvidenceFailure, OSError) as error:
        print(f"ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-CERTIFICATE-FAIL: {error}", file=__import__("sys").stderr)
        raise SystemExit(1)
