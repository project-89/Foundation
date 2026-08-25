"""Deterministic external storage for large sealed scientific corpora.

Git carries the compact authority ledger. This module carries bulk bytes in a
content-addressed archive whose identity can be embedded in that ledger.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import tarfile
import tempfile
from typing import Any, Mapping, Sequence

from experiments.lm_core.command_center import work_objects


ARCHIVE_SCHEMA = "foundation-scientific-external-archive-v1"
HEX64 = re.compile(r"^[0-9a-f]{64}$")


class ArtifactStoreError(RuntimeError):
    """A corpus cannot be packed or verified without weakening custody."""


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _relative(value: Any) -> str:
    if not isinstance(value, str):
        raise ArtifactStoreError("archive inventory path is absent")
    path = PurePosixPath(value)
    if (
        path.is_absolute()
        or not path.parts
        or ".." in path.parts
        or path.as_posix() != value
        or any(part in {"", "."} for part in path.parts)
    ):
        raise ArtifactStoreError("archive inventory path is unsafe")
    return value


def _inventory(
    source: Path, rows: Sequence[Mapping[str, Any]]
) -> tuple[list[dict[str, Any]], int]:
    if source.is_symlink() or not source.is_dir():
        raise ArtifactStoreError("archive source is not a regular directory")
    normalized: list[dict[str, Any]] = []
    seen: set[str] = set()
    total = 0
    for row in rows:
        if not isinstance(row, Mapping) or set(row) != {
            "bytes", "path", "relative_path", "sha256"
        }:
            raise ArtifactStoreError("archive inventory row shape differs")
        relative = _relative(row.get("relative_path"))
        if relative in seen:
            raise ArtifactStoreError("archive inventory repeats a relative path")
        seen.add(relative)
        size = row.get("bytes")
        digest = str(row.get("sha256"))
        if (
            not isinstance(size, int)
            or isinstance(size, bool)
            or size < 0
            or HEX64.fullmatch(digest) is None
        ):
            raise ArtifactStoreError("archive inventory seal is malformed")
        path = source.joinpath(*PurePosixPath(relative).parts)
        try:
            info = path.stat(follow_symlinks=False)
        except OSError as exc:
            raise ArtifactStoreError(f"archive source file is unavailable: {relative}") from exc
        if (
            path.is_symlink()
            or not stat.S_ISREG(info.st_mode)
            or info.st_nlink != 1
            or info.st_mode & 0o222
            or info.st_size != size
        ):
            raise ArtifactStoreError(f"archive source file custody differs: {relative}")
        normalized.append({
            "bytes": size,
            "path": str(row["path"]),
            "relative_path": relative,
            "sha256": digest,
        })
        total += size
    if not normalized or normalized != sorted(normalized, key=lambda row: row["relative_path"]):
        raise ArtifactStoreError("archive inventory is empty or not sorted")
    return normalized, total


class _HashingWriter:
    def __init__(self, stream: Any) -> None:
        self.stream = stream
        self.digest = hashlib.sha256()
        self.bytes = 0

    def write(self, raw: bytes) -> int:
        written = self.stream.write(raw)
        if written != len(raw):
            raise ArtifactStoreError("short write to archive compressor")
        self.digest.update(raw)
        self.bytes += written
        return written

    def flush(self) -> None:
        self.stream.flush()


class _HashingReader:
    def __init__(self, stream: Any) -> None:
        self.stream = stream
        self.digest = hashlib.sha256()
        self.bytes = 0

    def read(self, size: int = -1) -> bytes:
        raw = self.stream.read(size)
        self.digest.update(raw)
        self.bytes += len(raw)
        return raw


def pack_corpus(
    *,
    source: Path,
    store_root: Path,
    inventory: Sequence[Mapping[str, Any]],
    timeout_seconds: float = 900.0,
) -> dict[str, Any]:
    """Pack one exact inventory into a deterministic content-addressed archive."""

    if not 1 <= timeout_seconds <= 900:
        raise ArtifactStoreError("archive timeout must be between 1 and 900 seconds")
    source = source.resolve(strict=True)
    rows, covered_bytes = _inventory(source, inventory)
    store_root.mkdir(parents=True, exist_ok=True)
    store_root = store_root.resolve(strict=True)
    if store_root.is_symlink() or not store_root.is_dir():
        raise ArtifactStoreError("artifact store root is not a regular directory")
    archive_dir = store_root / "sha256"
    archive_dir.mkdir(mode=0o700, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=".foundation-archive-", suffix=".tar.zst", dir=archive_dir
    )
    temporary = Path(temporary_name)
    process: subprocess.Popen[bytes] | None = None
    tar_digest = ""
    tar_bytes = 0
    try:
        with os.fdopen(descriptor, "wb", closefd=True) as output:
            process = subprocess.Popen(
                ["zstd", "-q", "-3", "-T1", "-c"],
                stdin=subprocess.PIPE,
                stdout=output,
                stderr=subprocess.PIPE,
            )
            if process.stdin is None:
                raise ArtifactStoreError("archive compressor stdin is unavailable")
            writer = _HashingWriter(process.stdin)
            with tarfile.open(fileobj=writer, mode="w|", format=tarfile.GNU_FORMAT) as archive:
                for row in rows:
                    relative = row["relative_path"]
                    path = source.joinpath(*PurePosixPath(relative).parts)
                    info = tarfile.TarInfo(name=relative)
                    info.size = row["bytes"]
                    info.mode = 0o444
                    info.uid = 0
                    info.gid = 0
                    info.uname = ""
                    info.gname = ""
                    info.mtime = 0
                    with path.open("rb") as handle:
                        verified = _HashingReader(handle)
                        archive.addfile(info, verified)
                    if verified.bytes != row["bytes"] or verified.digest.hexdigest() != row["sha256"]:
                        raise ArtifactStoreError(
                            f"archive source changed while packing: {relative}"
                        )
            writer.flush()
            process.stdin.close()
            process.stdin = None
            try:
                process.wait(timeout=timeout_seconds)
            except subprocess.TimeoutExpired as exc:
                process.kill()
                process.wait()
                raise ArtifactStoreError("archive compression exceeded its phase ceiling") from exc
            error = process.stderr.read() if process.stderr is not None else b""
            if process.stderr is not None:
                process.stderr.close()
            if process.returncode != 0:
                detail = error.decode("utf-8", errors="replace").strip() or "no detail"
                raise ArtifactStoreError(f"archive compression failed: {detail}")
            tar_digest = writer.digest.hexdigest()
            tar_bytes = writer.bytes
            output.flush()
            os.fsync(output.fileno())
        archive_sha256 = _sha256_file(temporary)
        archive_bytes = temporary.stat().st_size
        tested = subprocess.run(
            ["zstd", "-q", "-t", str(temporary)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            timeout=timeout_seconds,
            check=False,
        )
        if tested.returncode != 0:
            raise ArtifactStoreError("archive frame verification failed")
        destination = archive_dir / f"{archive_sha256}.tar.zst"
        if destination.exists():
            if destination.is_symlink() or not destination.is_file():
                raise ArtifactStoreError("content-addressed archive destination is unsafe")
            if destination.stat().st_size != archive_bytes or _sha256_file(destination) != archive_sha256:
                raise ArtifactStoreError("content-addressed archive destination differs")
            temporary.unlink()
        else:
            os.chmod(temporary, 0o444, follow_symlinks=False)
            os.replace(temporary, destination)
        binding = {
            "archive_bytes": archive_bytes,
            "archive_sha256": archive_sha256,
            "compression": "zstd-level-3-single-thread",
            "corpus_bytes": covered_bytes,
            "corpus_file_count": len(rows),
            "corpus_merkle": work_objects.merkle_binding(rows),
            "credit": False,
            "media_type": "application/zstd",
            "schema": ARCHIVE_SCHEMA,
            "storage_id": f"sha256:{archive_sha256}",
            "store_relative_path": f"sha256/{archive_sha256}.tar.zst",
            "tar_bytes": tar_bytes,
            "tar_sha256": tar_digest,
        }
        manifest = archive_dir / f"{archive_sha256}.json"
        raw = work_objects.stable_json_bytes(binding)
        if manifest.exists():
            if manifest.read_bytes() != raw:
                raise ArtifactStoreError("content-addressed archive manifest differs")
        else:
            manifest.write_bytes(raw)
            os.chmod(manifest, 0o444, follow_symlinks=False)
        return binding
    except BaseException:
        if process is not None and process.poll() is None:
            process.kill()
            process.communicate()
        if process is not None and process.stderr is not None:
            process.stderr.close()
        if temporary.exists():
            temporary.unlink()
        raise


def verify_archive(store_root: Path, binding: Mapping[str, Any], *, timeout_seconds: float = 900.0) -> Path:
    if not isinstance(binding, Mapping) or set(binding) != {
        "archive_bytes", "archive_sha256", "compression", "corpus_bytes",
        "corpus_file_count", "corpus_merkle", "credit", "media_type", "schema",
        "storage_id", "store_relative_path", "tar_bytes", "tar_sha256",
    }:
        raise ArtifactStoreError("external archive binding shape differs")
    digest = str(binding.get("archive_sha256"))
    if (
        HEX64.fullmatch(digest) is None
        or binding.get("schema") != ARCHIVE_SCHEMA
        or binding.get("credit") is not False
        or binding.get("storage_id") != f"sha256:{digest}"
        or binding.get("store_relative_path") != f"sha256/{digest}.tar.zst"
    ):
        raise ArtifactStoreError("external archive binding identity differs")
    path = store_root.resolve(strict=True) / str(binding["store_relative_path"])
    if path.is_symlink() or not path.is_file() or path.stat().st_size != binding.get("archive_bytes"):
        raise ArtifactStoreError("external archive file custody differs")
    if _sha256_file(path) != digest:
        raise ArtifactStoreError("external archive digest differs")
    result = subprocess.run(
        ["zstd", "-q", "-t", str(path)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        timeout=timeout_seconds,
        check=False,
    )
    if result.returncode != 0:
        raise ArtifactStoreError("external archive frame verification failed")
    return path
