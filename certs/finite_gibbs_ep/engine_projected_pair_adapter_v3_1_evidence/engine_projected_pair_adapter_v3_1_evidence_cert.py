#!/usr/bin/env python3
"""Verify the evidence-only v3.1 cohort for the immutable v2 runtime candidate.

The heavy runner is intentionally absent from CI. This checker verifies a
runner-created cohort, exact layout and digests, in-crate toolchain provenance,
three independent 438-test inventories, direct resealed mutants, and optionally
the official Foundation runner receipt command. It grants no runtime or rung
credit.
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


SCHEMA = "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-1-EVIDENCE-CERTIFICATE-V1"
PASS_TOKEN = "ENGINE-PROJECTED-PAIR-ADAPTER-V3-1-EVIDENCE-CERTIFICATE-PASS"
DIRECTORY = Path(__file__).resolve().parent
RUNNER = DIRECTORY / "candidate_bound_evidence_runner_v3_1.sh"
INVOCATION = DIRECTORY / "invocation.json"
PLAN = DIRECTORY / "PRE_RUN_PLAN.md"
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
OFFICIAL_OUTPUT = "/tmp/foundation-pair-adapter-v3-1-evidence-official.1c410314"
FOUNDATION_ROOT = "/Users/parzival/.codex/worktrees/7804/foundation"
RUNNER_RELATIVE = (
    "certs/finite_gibbs_ep/engine_projected_pair_adapter_v3_1_evidence/"
    "candidate_bound_evidence_runner_v3_1.sh"
)
CERT_RELATIVE = (
    "certs/finite_gibbs_ep/engine_projected_pair_adapter_v3_1_evidence/"
    "engine_projected_pair_adapter_v3_1_evidence_cert.py"
)
EXPECTED_RUNNER_COMMAND = (
    f"cd {FOUNDATION_ROOT} && bash {RUNNER_RELATIVE} "
    f"{SOURCE_REPOSITORY} {OFFICIAL_OUTPUT}"
)
EXPECTED_REPLAY_COMMAND = (
    f"{EXPECTED_RUNNER_COMMAND} && python3 {CERT_RELATIVE} --cohort {OFFICIAL_OUTPUT}"
)
INVENTORY_COUNT = 438
INVENTORY_SHA256 = "f5a60ec4a5c0f2f9aa61a994f9b1f3566534bb22609ec24f66997febbfbfd621"
INVENTORY_BYTES = 22689
CRATE_PATH = "06_intelligence/coherence_lattice/lattice_engine"

RUN_IDS = (
    "v3-1-focused-pair-debug",
    "v3-1-focused-window-debug",
    "v3-1-focused-counters-debug",
    "v3-1-focused-pair-release",
    "v3-1-focused-window-release",
    "v3-1-focused-counters-release",
    "v3-1-full-library-list",
    "v3-1-full-library-seeded-01",
    "v3-1-full-library-seeded-02",
)
FULL_RUN_IDS = ("v3-1-full-library-seeded-01", "v3-1-full-library-seeded-02")
INVENTORY_PATHS = (
    "final/inventory/v3-1-full-library-test-inventory.txt",
    "final/inventory/v3-1-full-library-list.txt",
    "final/inventory/v3-1-full-library-seeded-01.txt",
    "final/inventory/v3-1-full-library-seeded-02.txt",
)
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


def parse_runner_tokens(command: str, code: str) -> tuple[str, list[str]]:
    try:
        tokens = shlex.split(command)
    except ValueError as error:
        raise EvidenceFailure(code, f"shell parse failed: {error}") from error
    require(tokens[:3] == ["cd", FOUNDATION_ROOT, "&&"], code, "working-directory prefix drift")
    require(len(tokens) >= 5 and tokens[3] == "bash", code, "bash runner invocation absent")
    return tokens[4], tokens[5:]


def verify_invocation_record(record: dict[str, Any]) -> None:
    require(
        record.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-1-EVIDENCE-INVOCATION-V1",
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
    require(runner_token == RUNNER_RELATIVE, "E_INVOCATION_RUNNER", runner_token)
    require(arguments == [SOURCE_REPOSITORY, OFFICIAL_OUTPUT], "E_INVOCATION_ARGUMENTS", repr(arguments))
    require(record.get("required_argument_count") == 2, "E_INVOCATION_ARGUMENTS", "count drift")
    require(
        record.get("argument_order") == ["SOURCE_GIT_REPOSITORY", "OUTPUT_DIRECTORY"],
        "E_INVOCATION_ARGUMENTS",
        "order drift",
    )
    require(record.get("source_git_repository") == SOURCE_REPOSITORY, "E_INVOCATION_SOURCE", "source drift")
    require(record.get("output_directory") == OFFICIAL_OUTPUT, "E_INVOCATION_OUTPUT", "output drift")
    require(record.get("runner_command") == EXPECTED_RUNNER_COMMAND, "E_INVOCATION_COMMAND", "command drift")
    require(record.get("replay_command") == EXPECTED_REPLAY_COMMAND, "E_INVOCATION_COMMAND", "replay drift")
    require(record.get("runtime_base_commit") == BASE_COMMIT, "E_INVOCATION_BASE", "commit drift")
    require(record.get("runtime_base_tree") == BASE_TREE, "E_INVOCATION_BASE", "tree drift")


def expected_command(run_id: str) -> list[str]:
    base = ["cargo", "test", "--locked", "--offline", "--no-default-features", "--lib"]
    if run_id == "v3-1-full-library-list":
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
    raw_expected = {"v3-1-environment.log"}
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


def verify_toolchain(root: Path, manifest: dict[str, Any]) -> str:
    toolchain = load_json(root / "final/toolchain.json", "E_TOOLCHAIN_RECORD")
    require(
        toolchain.get("schema") == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-1-TOOLCHAIN-V1",
        "E_TOOLCHAIN_RECORD",
        "schema drift",
    )
    cwd = str(toolchain.get("capture_cwd", ""))
    require(
        cwd.startswith("/tmp/foundation-pair-adapter-v3-1-run.") and cwd.endswith("/" + CRATE_PATH),
        "E_TOOLCHAIN_CWD",
        cwd,
    )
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

    environment = (root / "raw/v3-1-environment.log").read_text(encoding="utf-8")
    required_lines = (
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
            status.get("schema") == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-1-EVIDENCE-RUN-V1",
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
        "v3-1-focused-pair-debug": (8, 430),
        "v3-1-focused-window-debug": (1, 437),
        "v3-1-focused-counters-debug": (1, 437),
        "v3-1-focused-pair-release": (8, 430),
        "v3-1-focused-window-release": (1, 437),
        "v3-1-focused-counters-release": (1, 437),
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

    listed, listed_data = parse_cargo_list(root / "raw/v3-1-full-library-list.stdout.log")
    require(listed == canonical_names, "E_LIST_INVENTORY", "list/full mismatch")
    require(listed_data == canonical_data, "E_INVENTORY_DIVERGENCE", "list/full canonical bytes differ")


def verify_final_invocation(root: Path, manifest: dict[str, Any]) -> None:
    invocation = load_json(root / "final/invocation.json", "E_FINAL_INVOCATION")
    require(
        invocation.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-1-EVIDENCE-RUNNER-INVOCATION-V1",
        "E_FINAL_INVOCATION",
        "schema drift",
    )
    argv = invocation.get("argv")
    require(isinstance(argv, list) and len(argv) == 3, "E_RECEIPT_INVOCATION_ARITY", repr(argv))
    require(Path(str(argv[0])).resolve() == RUNNER, "E_FINAL_INVOCATION", "runner path drift")
    require(argv[1:] == [SOURCE_REPOSITORY, OFFICIAL_OUTPUT], "E_FINAL_INVOCATION", "argv drift")
    require(invocation.get("required_argument_count") == 2, "E_RECEIPT_INVOCATION_ARITY", "count drift")
    require(invocation.get("source_git_repository") == SOURCE_REPOSITORY, "E_FINAL_INVOCATION", "source drift")
    require(invocation.get("output_directory") == OFFICIAL_OUTPUT, "E_FINAL_INVOCATION", "output drift")
    manifest_invocation = manifest.get("invocation", {})
    require(manifest_invocation.get("required_argument_count") == 2, "E_RECEIPT_INVOCATION_ARITY", "manifest count")
    require(manifest_invocation.get("source_git_repository") == SOURCE_REPOSITORY, "E_FINAL_INVOCATION", "manifest source")
    require(manifest_invocation.get("output_directory") == OFFICIAL_OUTPUT, "E_FINAL_INVOCATION", "manifest output")


def cohort_digest(root: Path) -> str:
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MANIFEST_JSON")
    records = list(manifest.get("files", []))
    data = manifest_path.read_bytes()
    records.append({"path": "final/evidence_manifest.json", "sha256": sha256(data), "bytes": len(data)})
    encoded = json.dumps(records, sort_keys=True, separators=(",", ":")).encode("ascii")
    return sha256(encoded)


def verify_cohort(root: Path) -> dict[str, Any]:
    root = root.resolve()
    verify_layout(root)
    manifest = load_json(root / "final/evidence_manifest.json", "E_MANIFEST_JSON")
    require(
        manifest.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-1-EVIDENCE-MANIFEST-V1",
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
    verify_final_invocation(root, manifest)
    candidate_cwd = verify_toolchain(root, manifest)
    verify_statuses(root, manifest, candidate_cwd)
    verify_focused_outputs(root)
    verify_inventories(root, manifest)
    verify_manifest_files(root, manifest)
    return {
        "cohort_digest": cohort_digest(root),
        "manifest_sha256": sha256((root / "final/evidence_manifest.json").read_bytes()),
        "environment_sha256": sha256((root / "raw/v3-1-environment.log").read_bytes()),
        "toolchain_sha256": sha256((root / "final/toolchain.json").read_bytes()),
        "inventory_sha256": INVENTORY_SHA256,
        "inventory_count": INVENTORY_COUNT,
        "run_count": len(RUN_IDS),
    }


def reseal_manifest(root: Path) -> None:
    manifest_path = root / "final/evidence_manifest.json"
    manifest = load_json(manifest_path, "E_MUTANT_SETUP")
    manifest["files"] = [file_record(path, root) for path in expected_cohort_paths(root)]
    write_json(manifest_path, manifest)


def clone_and_mutate(root: Path, mutation: Callable[[Path], None]) -> Path:
    temporary = Path(tempfile.mkdtemp(prefix="foundation-v3-1-evidence-mutant-"))
    target = temporary / "cohort"
    shutil.copytree(root, target)
    mutation(target)
    return target


def expect_kill(root: Path, mutant_id: str, expected_code: str, mutation: Callable[[Path], None]) -> dict[str, str]:
    target = clone_and_mutate(root, mutation)
    try:
        verify_cohort(target)
    except EvidenceFailure as error:
        require(error.code == expected_code, "E_MUTANT_WRONG_KILL", f"{mutant_id}: {error.code} != {expected_code}")
        return {"id": mutant_id, "killed_by": error.code}
    raise EvidenceFailure("E_MUTANT_SURVIVED", mutant_id)


def mutate_flat_raw(root: Path) -> None:
    run_id = "v3-1-full-library-seeded-01"
    status_path = root / f"runs/{run_id}.status.json"
    status = load_json(status_path, "E_MUTANT_SETUP")
    source = root / status["stdout"]["path"]
    target = root / source.name
    source.replace(target)
    status["stdout"]["path"] = target.name
    write_json(status_path, status)
    reseal_manifest(root)


def mutate_flat_status(root: Path) -> None:
    run_id = "v3-1-focused-pair-debug"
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
        ("final/inventory/v3-1-full-library-seeded-02.txt",),
    )


def mutate_inventory_pin(root: Path) -> None:
    replace_inventory_lines(root, lambda lines, _index: sorted(lines[:-1] + ["zz_mutant::pinned_name"]))


def mutate_toolchain_cwd(root: Path) -> None:
    old = load_json(root / "final/toolchain.json", "E_MUTANT_SETUP")["capture_cwd"]
    new = "/tmp/ambient-toolchain-capture"
    toolchain = load_json(root / "final/toolchain.json", "E_MUTANT_SETUP")
    toolchain["capture_cwd"] = new
    write_json(root / "final/toolchain.json", toolchain)
    environment_path = root / "raw/v3-1-environment.log"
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
    environment_path = root / "raw/v3-1-environment.log"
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
    run_id = "v3-1-focused-window-debug"
    status_path = root / f"runs/{run_id}.status.json"
    status = load_json(status_path, "E_MUTANT_SETUP")
    status["stdout"]["path"] = f"raw/{run_id}.stderr.log"
    write_json(status_path, status)
    reseal_manifest(root)



def rewrite_list_stdout(root: Path, transform: Callable[[bytes], bytes]) -> None:
    run_id = "v3-1-full-library-list"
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

def verify_mutants(root: Path, invocation: dict[str, Any]) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    one_argument = copy.deepcopy(invocation)
    one_argument["runner_command"] = EXPECTED_RUNNER_COMMAND.replace(
        f" {SOURCE_REPOSITORY} {OFFICIAL_OUTPUT}", f" {OFFICIAL_OUTPUT}"
    )
    try:
        verify_invocation_record(one_argument)
    except EvidenceFailure as error:
        require(error.code == "E_RECEIPT_INVOCATION_ARITY", "E_MUTANT_WRONG_KILL", error.code)
        records.append({"id": "receipt-one-argument", "killed_by": error.code})
    else:
        raise EvidenceFailure("E_MUTANT_SURVIVED", "receipt-one-argument")

    records.extend(
        [
            expect_kill(root, "flat-raw-log", "E_LAYOUT_RAW", mutate_flat_raw),
            expect_kill(root, "flat-status", "E_LAYOUT_RUNS", mutate_flat_status),
            expect_kill(root, "inventory-missing", "E_LAYOUT_INVENTORY", mutate_inventory_missing),
            expect_kill(root, "inventory-431", "E_INVENTORY_COUNT", mutate_inventory_431),
            expect_kill(root, "inventory-duplicate", "E_INVENTORY_DUPLICATE", mutate_inventory_duplicate),
            expect_kill(root, "inventory-divergence", "E_INVENTORY_DIVERGENCE", mutate_inventory_divergence),
            expect_kill(root, "inventory-pin-drift", "E_INVENTORY_PIN", mutate_inventory_pin),
            expect_kill(root, "ambient-toolchain-cwd", "E_TOOLCHAIN_CWD", mutate_toolchain_cwd),
            expect_kill(root, "wrong-toolchain-release", "E_TOOLCHAIN_PIN", mutate_toolchain_release),
            expect_kill(root, "status-path-alias", "E_STATUS_PATH", mutate_status_path),
            expect_kill(root, "list-extra-fake-footer", "E_LIST_LINE_COUNT", mutate_list_extra_footer),
            expect_kill(root, "list-incomplete-final-record", "E_LIST_INCOMPLETE", mutate_list_incomplete),
            expect_kill(root, "list-malformed-record", "E_LIST_GRAMMAR", mutate_list_malformed),
            expect_kill(root, "list-duplicate-record", "E_LIST_DUPLICATE", mutate_list_duplicate),
        ]
    )
    return records


def verify_runner_sources(invocation: dict[str, Any]) -> dict[str, Any]:
    verify_invocation_record(invocation)
    patch = V2_PATCH.read_bytes()
    require(sha256(patch) == PATCH_SHA256 and len(patch) == PATCH_BYTES, "E_PATCH_IDENTITY", "v2 patch drift")
    runner = RUNNER.read_bytes()
    syntax = subprocess.run(["bash", "-n", str(RUNNER)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    require(syntax.returncode == 0, "E_RUNNER_SYNTAX", syntax.stderr.decode("utf-8", "replace"))
    source = runner.decode("utf-8")
    for sentinel in (
        'if [[ "$#" -ne 2 ]]',
        'mkdir -p "$output_directory/raw" "$output_directory/runs" "$output_directory/final/inventory"',
        'cd "$candidate_crate"',
        'toolchain_capture_cwd=$(pwd -P)',
        'run_inventory_list || overall_exit=$?',
        'v3-1-full-library-test-inventory.txt',
        'manifest_path = root / "final" / "evidence_manifest.json"',
        'if len(list_lines) != expected_count:',
    ):
        require(sentinel in source, "E_RUNNER_SOURCE", f"missing {sentinel}")
    one_argument = subprocess.run(
        ["bash", str(RUNNER), SOURCE_REPOSITORY],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    require(one_argument.returncode == 64, "E_RUNNER_ARITY_CONTROL", f"exit={one_argument.returncode}")
    require(not one_argument.stdout, "E_RUNNER_ARITY_CONTROL", "unexpected stdout")
    require(b"SOURCE_GIT_REPOSITORY OUTPUT_DIRECTORY" in one_argument.stderr, "E_RUNNER_ARITY_CONTROL", "usage drift")
    return {
        "runner_sha256": sha256(runner),
        "runner_bytes": len(runner),
        "patch_sha256": sha256(patch),
        "patch_bytes": len(patch),
        "one_argument_exit": one_argument.returncode,
    }


def verify_validation(root: Path, source_record: dict[str, Any], cohort_record: dict[str, Any]) -> None:
    validation = load_json(DIRECTORY / "validation.json", "E_VALIDATION_JSON")
    require(
        validation.get("schema")
        == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-1-EVIDENCE-VALIDATION-V1",
        "E_VALIDATION_SCHEMA",
        "schema drift",
    )
    artifacts = validation.get("artifacts", {})
    required = {
        "pre_run_plan": PLAN,
        "runner": RUNNER,
        "invocation": INVOCATION,
        "certificate": Path(__file__).resolve(),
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
    require(validation.get("results", {}).get("mutants_killed") == 15, "E_VALIDATION_MUTANTS", "mutant count drift")
    require(validation.get("results", {}).get("run_count") == len(RUN_IDS), "E_VALIDATION_RUNS", "run count drift")
    require(source_record["runner_sha256"] == artifacts["runner"]["sha256"], "E_VALIDATION_ARTIFACT", "runner source drift")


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
    args = parser.parse_args()

    invocation = load_json(INVOCATION, "E_INVOCATION_JSON")
    source_record = verify_runner_sources(invocation)
    cohort_root = args.cohort.resolve() if args.cohort else DIRECTORY
    cohort_record = verify_cohort(cohort_root)
    mutants = verify_mutants(cohort_root, invocation)
    require(len(mutants) == 15, "E_MUTANT_COUNT", str(len(mutants)))
    if args.cohort is None:
        verify_validation(cohort_root, source_record, cohort_record)
    receipt = None
    if args.receipt_event:
        receipt = verify_receipt_event(args.receipt_event, invocation)

    record = {
        "schema": SCHEMA,
        "verdict": "evidence-only-v3-1-candidate-awaiting-independent-review",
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
        print(f"ENGINE-PROJECTED-PAIR-ADAPTER-V3-1-EVIDENCE-CERTIFICATE-FAIL: {error}", file=__import__("sys").stderr)
        raise SystemExit(1)
