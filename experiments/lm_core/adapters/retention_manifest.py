#!/usr/bin/env python3
"""Build and validate the RETENTION v1.4--v1.6 execution manifest.

This is build tooling, not a scientific runner.  It never accepts or derives a
seed and never imports the retention input generator.  Its only job is to bind
the frozen protocol, executable source, interpreter, installed NumPy closure,
process command lines, working directory, environment, and component registry
into one canonical JSON line.

Official post-commit validation should set ``require_committed_sources=True``.
The looser mode exists only so fixture/build tests can inspect a source cohort
before the cohort and its manifest are committed together.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

import numpy as np

from .retention_reader import PUBLIC_CONSTANTS, READER_ID
from .retention_writer import WRITER_ID


ROOT = Path(__file__).resolve().parents[3]
LM_CORE = Path(__file__).resolve().parents[1]
MANIFEST_KIND = "lm_core_retention_execution_manifest_v1_6"
SCHEMA_VERSION = 1

PROTOCOL_PINS: tuple[tuple[str, str], ...] = (
    (
        "experiments/lm_core/dev/RETENTION_PREREG_V1_4_EXECUTABLE_CLOSURE.md",
        "92f24840c4b87d629575da5ac398723c257e6da8",
    ),
    (
        "experiments/lm_core/dev/RETENTION_PREREG_V1_5_CAUSAL_REPAIR.md",
        "f5a60907714ae47df06576e2b7ddf3f2b4d6cfc3",
    ),
    (
        "experiments/lm_core/dev/RETENTION_PREREG_V1_6_BODY_DIRECTION.md",
        "e01629adb5c3971f779afe137d0e8afe9d329c26",
    ),
)

SOURCE_PATHS: dict[str, str] = {
    "retention_manifest": "experiments/lm_core/adapters/retention_manifest.py",
    "retention_writer": "experiments/lm_core/adapters/retention_writer.py",
    "retention_reader": "experiments/lm_core/adapters/retention_reader.py",
    "retention_inputs": "experiments/lm_core/adapters/retention_inputs.py",
    "retention_trace": "experiments/lm_core/adapters/retention_trace.py",
    "retention_causal_seam": "experiments/lm_core/adapters/retention_causal_seam.py",
    "retention_causal_replay": "experiments/lm_core/adapters/retention_causal_replay.py",
    "retention_qualification": "experiments/lm_core/adapters/retention_qualification.py",
    "retention_cohort_runner": "experiments/lm_core/adapters/retention_cohort_runner.py",
    "retention_trace_walker": "experiments/lm_core/tests/retention_trace_walker.py",
    "rig": "experiments/lm_core/rig.py",
    "u1_body": "experiments/lm_core/adapters/u1_body.py",
    "u1_causal_seam": "experiments/lm_core/adapters/u1_causal_seam.py",
}

SANITIZED_ENVIRONMENT: dict[str, str] = {
    "LANG": "C",
    "LC_ALL": "C",
    "PYTHONHASHSEED": "0",
    "PYTHONNOUSERSITE": "1",
    "TZ": "UTC",
}
CANONICAL_IO = "sorted-strict-json-one-line-utf8-v1"
NETWORK_POLICY = "empty-network-no-service-intent-not-os-enforced"
HEX_OBJECT_ID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
HEX64 = re.compile(r"[0-9a-f]{64}")


class RetentionManifestError(RuntimeError):
    """The retention execution identity is incomplete, ambiguous, or stale."""


def _reject_constant(token: str) -> None:
    raise RetentionManifestError(f"non-finite JSON token is forbidden: {token}")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise RetentionManifestError(f"duplicate JSON key is forbidden: {key}")
        result[key] = value
    return result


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
        raise RetentionManifestError(f"value is not canonical JSON: {error}") from error


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _git(root: Path, *args: str, stdin: bytes | None = None) -> bytes:
    completed = subprocess.run(
        ["git", *args],
        cwd=root,
        input=stdin,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode != 0:
        raise RetentionManifestError(
            f"git {' '.join(args)} failed: "
            f"{completed.stderr.decode('utf-8', errors='replace').strip()}"
        )
    return completed.stdout


def _canonical_root(root: Path) -> Path:
    try:
        resolved = root.resolve(strict=True)
    except OSError as error:
        raise RetentionManifestError(f"repository root does not resolve: {root}") from error
    top = Path(_git(resolved, "rev-parse", "--show-toplevel").decode().strip()).resolve()
    if top != resolved:
        raise RetentionManifestError(
            f"repository root must be the canonical Git top level: {resolved} != {top}"
        )
    return resolved


def _relative_path(value: Any, *, label: str) -> str:
    if not isinstance(value, str) or not value or "\\" in value:
        raise RetentionManifestError(f"{label} must be a nonempty POSIX repository path")
    path = Path(value)
    if path.is_absolute() or value != path.as_posix() or ".." in path.parts or "." in path.parts:
        raise RetentionManifestError(f"{label} is not a canonical repository-relative path")
    return value


def _regular_file(root: Path, relative: str, *, label: str) -> Path:
    candidate = root / relative
    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root)
    except (OSError, ValueError) as error:
        raise RetentionManifestError(f"{label} does not resolve inside the repository") from error
    # A source alias is machine-dependent even when it happens to resolve inside
    # this checkout.  Require every path component beneath the root to be literal.
    cursor = root
    for part in Path(relative).parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise RetentionManifestError(f"{label} traverses a symbolic link: {relative}")
    if not resolved.is_file():
        raise RetentionManifestError(f"{label} is not a regular file: {relative}")
    return resolved


def _blob_id(root: Path, raw: bytes) -> str:
    value = _git(root, "hash-object", "--stdin", stdin=raw).decode().strip()
    if HEX_OBJECT_ID.fullmatch(value) is None:
        raise RetentionManifestError("git returned a malformed blob identity")
    return value


def _file_identity(root: Path, relative: str) -> dict[str, Any]:
    relative = _relative_path(relative, label="source path")
    raw = _regular_file(root, relative, label="source path").read_bytes()
    return {
        "path": relative,
        "blob": _blob_id(root, raw),
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
    }


def numpy_closure_identity() -> dict[str, Any]:
    """Hash the installed NumPy distribution without mutable bytecode caches.

    Paths entering the closure hash are distribution-relative.  Host installation
    directories therefore cannot alias one another in the digest, while every
    immutable regular distribution file contributes its bytes.
    """

    distribution = importlib.metadata.distribution("numpy")
    records: list[dict[str, Any]] = []
    total = 0
    for entry in sorted(distribution.files or (), key=lambda item: str(item)):
        relative = str(entry)
        if "__pycache__" in relative or relative.endswith((".pyc", ".pyo")):
            continue
        path = Path(distribution.locate_file(entry))
        if not path.is_file() or path.is_symlink():
            continue
        raw = path.read_bytes()
        total += len(raw)
        records.append(
            {"path": relative, "bytes": len(raw), "sha256": sha256_bytes(raw)}
        )
    return {
        "version": np.__version__,
        "file_count": len(records),
        "bytes": total,
        "closure_sha256": sha256_bytes(canonical_bytes(records)),
    }


def _protocol_identity(root: Path, path: str, commit: str) -> dict[str, Any]:
    path = _relative_path(path, label="protocol path")
    if HEX_OBJECT_ID.fullmatch(commit) is None:
        raise RetentionManifestError(f"protocol commit is malformed: {commit}")
    resolved_commit = _git(root, "rev-parse", f"{commit}^{{commit}}").decode().strip()
    if resolved_commit != commit:
        raise RetentionManifestError(f"protocol commit is not an exact object ID: {commit}")
    _git(root, "merge-base", "--is-ancestor", commit, "HEAD")
    blob = _git(root, "rev-parse", f"{commit}:{path}").decode().strip()
    raw = _git(root, "show", f"{commit}:{path}")
    current = _regular_file(root, path, label="protocol path").read_bytes()
    if current != raw:
        raise RetentionManifestError(f"working protocol bytes drifted from {commit}: {path}")
    return {
        "path": path,
        "commit": commit,
        "blob": blob,
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
    }


def _interpreter_identity(interpreter: Path) -> dict[str, Any]:
    executable = interpreter.absolute()
    if executable != Path(sys.executable).absolute():
        raise RetentionManifestError(
            "interpreter argument must be the interpreter executing the manifest builder"
        )
    if not executable.exists():
        raise RetentionManifestError("interpreter executable does not exist")
    try:
        realpath = executable.resolve(strict=True)
    except OSError as error:
        raise RetentionManifestError("interpreter does not resolve") from error
    if not realpath.is_file():
        raise RetentionManifestError("interpreter realpath is not a regular file")
    raw = realpath.read_bytes()
    return {
        # ``executable`` preserves the exact virtual-environment entry point that
        # determines Python's prefix and installed closure; ``realpath`` binds the
        # underlying binary bytes.  Both are absolute and both are validated.
        "executable": str(executable),
        "realpath": str(realpath),
        "version": sys.version,
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
    }


def component_registry(manifest: Mapping[str, Any]) -> dict[str, Any]:
    """Return the exact seed/truth-free registry sealed before mechanism use."""

    sources = manifest["sources"]
    runtime = manifest["runtime"]
    return {
        "writer": {
            "id": WRITER_ID,
            "source_sha256": sources["retention_writer"]["sha256"],
            "stdin_schema_id": "retention-writer-request-v1.6",
            "stdout_schema_id": "retention-writer-proposal-v1.6",
        },
        "readers": {
            decoder: {
                "id": READER_ID,
                "decoder": decoder,
                "source_sha256": sources["retention_reader"]["sha256"],
                "stdin_schema_id": "retention-reader-request-v1.6",
                "stdout_schema_id": "retention-reader-output-v1.6",
            }
            for decoder in ("functional", "direct", "theta")
        },
        "interpreter": runtime["interpreter"],
        "numpy": runtime["numpy"],
        "protocols": manifest["protocols"],
        "decoder_constants": PUBLIC_CONSTANTS,
    }


def build_manifest(
    *,
    root: Path = ROOT,
    protocol_pins: Sequence[tuple[str, str]] = PROTOCOL_PINS,
    source_paths: Mapping[str, str] = SOURCE_PATHS,
    interpreter: Path = Path(sys.executable),
) -> dict[str, Any]:
    """Derive a manifest from exact local bytes without executing science."""

    root = _canonical_root(root)
    if dict(source_paths) != SOURCE_PATHS:
        raise RetentionManifestError("source path registry differs from the frozen v1.6 set")
    if tuple(protocol_pins) != PROTOCOL_PINS:
        raise RetentionManifestError("protocol pin registry differs from the frozen v1.6 set")
    sources = {
        key: _file_identity(root, path) for key, path in sorted(source_paths.items())
    }
    protocols = [_protocol_identity(root, path, commit) for path, commit in protocol_pins]
    interpreter_identity = _interpreter_identity(interpreter)
    writer_path = str((root / sources["retention_writer"]["path"]).resolve())
    reader_path = str((root / sources["retention_reader"]["path"]).resolve())
    lm_core = (root / "experiments/lm_core").resolve()
    runtime = {
        "interpreter": interpreter_identity,
        "numpy": numpy_closure_identity(),
        "writer_argv": [interpreter_identity["executable"], writer_path],
        "reader_argv": [interpreter_identity["executable"], reader_path],
        "cwd": str(lm_core),
        "environment": dict(SANITIZED_ENVIRONMENT),
        "canonical_io": CANONICAL_IO,
        "network_policy": NETWORK_POLICY,
    }
    manifest: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "kind": MANIFEST_KIND,
        "sources": sources,
        "protocols": protocols,
        "runtime": runtime,
        "component_registry_sha256": "",
    }
    manifest["component_registry_sha256"] = sha256_bytes(
        canonical_bytes(component_registry(manifest))
    )
    validate_manifest(manifest, root=root, require_committed_sources=False)
    return manifest


def _expect_exact_keys(value: Any, keys: set[str], *, label: str) -> Mapping[str, Any]:
    if not isinstance(value, dict) or set(value) != keys:
        raise RetentionManifestError(f"{label} has unexpected fields")
    return value


def validate_manifest(
    manifest: Mapping[str, Any],
    *,
    root: Path = ROOT,
    require_committed_sources: bool,
    source_revision: str = "HEAD",
) -> None:
    """Recompute every binding and fail closed on drift or path ambiguity."""

    root = _canonical_root(root)
    top = _expect_exact_keys(
        manifest,
        {
            "schema_version",
            "kind",
            "sources",
            "protocols",
            "runtime",
            "component_registry_sha256",
        },
        label="manifest",
    )
    if top["schema_version"] != SCHEMA_VERSION or top["kind"] != MANIFEST_KIND:
        raise RetentionManifestError("manifest version or kind mismatch")

    sources = top["sources"]
    if not isinstance(sources, dict) or set(sources) != set(SOURCE_PATHS):
        raise RetentionManifestError("manifest source set mismatch")
    for key, frozen_path in SOURCE_PATHS.items():
        identity = _expect_exact_keys(
            sources[key], {"path", "blob", "bytes", "sha256"}, label=f"source {key}"
        )
        if identity["path"] != frozen_path:
            raise RetentionManifestError(f"source path drift: {key}")
        if type(identity["bytes"]) is not int or identity["bytes"] < 0:
            raise RetentionManifestError(f"source byte count is invalid: {key}")
        if not isinstance(identity["sha256"], str) or HEX64.fullmatch(identity["sha256"]) is None:
            raise RetentionManifestError(f"source SHA-256 is invalid: {key}")
        if (
            not isinstance(identity["blob"], str)
            or HEX_OBJECT_ID.fullmatch(identity["blob"]) is None
        ):
            raise RetentionManifestError(f"source blob identity is invalid: {key}")
        measured = _file_identity(root, frozen_path)
        if dict(identity) != measured:
            raise RetentionManifestError(f"source byte identity drift: {key}")
        if require_committed_sources:
            committed_blob = _git(
                root, "rev-parse", f"{source_revision}:{frozen_path}"
            ).decode().strip()
            if committed_blob != identity["blob"]:
                raise RetentionManifestError(
                    f"source is not the exact {source_revision} blob: {key}"
                )

    protocols = top["protocols"]
    if not isinstance(protocols, list) or len(protocols) != len(PROTOCOL_PINS):
        raise RetentionManifestError("manifest protocol list mismatch")
    for item, (path, commit) in zip(protocols, PROTOCOL_PINS, strict=True):
        _expect_exact_keys(
            item, {"path", "commit", "blob", "bytes", "sha256"}, label="protocol"
        )
        measured = _protocol_identity(root, path, commit)
        if dict(item) != measured:
            raise RetentionManifestError(f"protocol identity drift: {path}")

    runtime = _expect_exact_keys(
        top["runtime"],
        {
            "interpreter",
            "numpy",
            "writer_argv",
            "reader_argv",
            "cwd",
            "environment",
            "canonical_io",
            "network_policy",
        },
        label="runtime",
    )
    interpreter = _expect_exact_keys(
        runtime["interpreter"],
        {"executable", "realpath", "version", "bytes", "sha256"},
        label="interpreter",
    )
    expected_interpreter = _interpreter_identity(Path(sys.executable))
    if dict(interpreter) != expected_interpreter:
        raise RetentionManifestError("interpreter identity drift")
    expected_writer = str((root / SOURCE_PATHS["retention_writer"]).resolve())
    expected_reader = str((root / SOURCE_PATHS["retention_reader"]).resolve())
    expected_cwd = str((root / "experiments/lm_core").resolve())
    if runtime["writer_argv"] != [expected_interpreter["executable"], expected_writer]:
        raise RetentionManifestError("writer argv drift")
    if runtime["reader_argv"] != [expected_interpreter["executable"], expected_reader]:
        raise RetentionManifestError("reader argv drift")
    if runtime["cwd"] != expected_cwd:
        raise RetentionManifestError("runtime cwd drift")
    if runtime["environment"] != SANITIZED_ENVIRONMENT:
        raise RetentionManifestError("runtime environment drift")
    if runtime["canonical_io"] != CANONICAL_IO or runtime["network_policy"] != NETWORK_POLICY:
        raise RetentionManifestError("runtime I/O or network policy drift")
    if runtime["numpy"] != numpy_closure_identity():
        raise RetentionManifestError("NumPy installed closure identity drift")
    digest = top["component_registry_sha256"]
    if not isinstance(digest, str) or HEX64.fullmatch(digest) is None:
        raise RetentionManifestError("component registry digest is malformed")
    if digest != sha256_bytes(canonical_bytes(component_registry(top))):
        raise RetentionManifestError("component registry digest mismatch")


def load_manifest(
    path: Path,
    *,
    root: Path = ROOT,
    require_committed_sources: bool,
    require_committed_manifest: bool = False,
    source_revision: str = "HEAD",
) -> dict[str, Any]:
    raw = path.read_bytes()
    if not raw or not raw.endswith(b"\n") or raw.count(b"\n") != 1:
        raise RetentionManifestError("manifest must be exactly one JSON line")
    try:
        value = json.loads(
            raw[:-1].decode("utf-8"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except (UnicodeError, json.JSONDecodeError) as error:
        raise RetentionManifestError(f"manifest is not strict JSON: {error}") from error
    if not isinstance(value, dict) or canonical_bytes(value) + b"\n" != raw:
        raise RetentionManifestError("manifest is not canonical JSON")
    validate_manifest(
        value,
        root=root,
        require_committed_sources=require_committed_sources,
        source_revision=source_revision,
    )
    if require_committed_manifest:
        canonical_root = _canonical_root(root)
        try:
            relative = path.resolve(strict=True).relative_to(canonical_root).as_posix()
        except (OSError, ValueError) as error:
            raise RetentionManifestError(
                "committed manifest must resolve inside the repository"
            ) from error
        if _regular_file(canonical_root, relative, label="manifest path") != path.resolve():
            raise RetentionManifestError("manifest path is not canonical")
        committed = _git(canonical_root, "show", f"{source_revision}:{relative}")
        object_type = _git(
            canonical_root, "cat-file", "-t", f"{source_revision}:{relative}"
        ).decode().strip()
        if object_type != "blob" or committed != raw:
            raise RetentionManifestError(
                f"manifest is not the exact {source_revision} blob"
            )
    return value


def write_manifest(path: Path, manifest: Mapping[str, Any]) -> None:
    """Create, fsync, and retain one immutable canonical manifest."""

    if path.exists():
        raise RetentionManifestError("manifest output path must be absent")
    raw = canonical_bytes(manifest) + b"\n"
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        # Preserve a partial output as a custody scar; never overwrite or erase it.
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    generate = subparsers.add_parser("generate")
    generate.add_argument("--output", type=Path, required=True)
    validate = subparsers.add_parser("validate")
    validate.add_argument("--manifest", type=Path, required=True)
    validate.add_argument("--require-committed", action="store_true")
    validate.add_argument("--source-revision", default="HEAD")
    args = parser.parse_args(argv)
    if args.command == "generate":
        manifest = build_manifest()
        write_manifest(args.output, manifest)
        print(
            json.dumps(
                {
                    "bytes": len(canonical_bytes(manifest)) + 1,
                    "component_registry_sha256": manifest["component_registry_sha256"],
                    "kind": manifest["kind"],
                    "sha256": sha256_bytes(canonical_bytes(manifest) + b"\n"),
                },
                separators=(",", ":"),
                sort_keys=True,
            )
        )
        return 0
    loaded = load_manifest(
        args.manifest,
        require_committed_sources=args.require_committed,
        require_committed_manifest=args.require_committed,
        source_revision=args.source_revision,
    )
    print(
        json.dumps(
            {
                "component_registry_sha256": loaded["component_registry_sha256"],
                "kind": loaded["kind"],
                "valid": True,
            },
            separators=(",", ":"),
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
