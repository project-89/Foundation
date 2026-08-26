#!/usr/bin/env python3
"""Acquire and verify the pinned Mathlib cache without implicit network access.

The ordinary gate only calls ``verify``.  Network access is confined to the
explicit ``acquire`` command, while ``assert-forensic`` proves that a scheduled
source rebuild did not inherit precompiled Mathlib artifacts.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from typing import Callable, Sequence


SCHEMA_VERSION = 1
CACHE_KEY_DOMAIN = b"foundation-lean-cache-v1\0"
CACHE_KEY_PREFIX = "foundation-lean-v1-"
INPUT_PATHS = ("lean-toolchain", "lake-manifest.json")
MARKER_DIRECTORY = Path(".lake/foundation-cache")
MATHLIB_ARTIFACT_ROOT = Path(
    ".lake/packages/mathlib/.lake/build/lib/lean"
)
ACQUIRE_ARGV = ("lake", "exe", "cache", "get")
PREFLIGHT_ARGV = (
    "lake",
    "--rehash",
    "--no-build",
    "--no-cache",
    "build",
    "@mathlib/Mathlib",
)
MIN_MATHLIB_OLEANS = 1000
OFFLINE_ENV = "FOUNDATION_OFFLINE"
SHARED_LOCK_ENV = "FOUNDATION_LEAN_LOCK_KEY"


class CacheError(RuntimeError):
    """A cache invariant failed."""


def stable_json(value: object) -> str:
    return json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def _reject_duplicate_pairs(pairs: list[tuple[str, object]]) -> dict[str, object]:
    value: dict[str, object] = {}
    for key, item in pairs:
        if key in value:
            raise CacheError(f"duplicate JSON key: {key}")
        value[key] = item
    return value


def _read_regular_bytes(path: Path) -> bytes:
    if path.is_symlink() or not path.is_file():
        raise CacheError(f"required regular file is missing: {path}")
    return path.read_bytes()


def _file_identity(repo: Path, relative: str) -> dict[str, object]:
    payload = _read_regular_bytes(repo / relative)
    return {
        "bytes": len(payload),
        "path": relative,
        "sha256": hashlib.sha256(payload).hexdigest(),
    }


def cache_identity(repo: Path) -> dict[str, object]:
    inputs = [_file_identity(repo, relative) for relative in INPUT_PATHS]
    manifest_bytes = _read_regular_bytes(repo / "lake-manifest.json")
    try:
        manifest = json.loads(
            manifest_bytes, object_pairs_hook=_reject_duplicate_pairs
        )
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise CacheError(f"invalid lake-manifest.json: {exc}") from exc
    packages = manifest.get("packages") if isinstance(manifest, dict) else None
    mathlib = [
        package
        for package in packages or []
        if isinstance(package, dict) and package.get("name") == "mathlib"
    ]
    if len(mathlib) != 1 or not isinstance(mathlib[0].get("rev"), str):
        raise CacheError("lake-manifest.json must bind exactly one mathlib revision")

    digest = hashlib.sha256()
    digest.update(CACHE_KEY_DOMAIN)
    for item in inputs:
        relative = str(item["path"]).encode("utf-8")
        payload = _read_regular_bytes(repo / str(item["path"]))
        digest.update(len(relative).to_bytes(4, "big"))
        digest.update(relative)
        digest.update(len(payload).to_bytes(8, "big"))
        digest.update(payload)
    return {
        "algorithm": "sha256-length-prefixed-v1",
        "inputs": inputs,
        "key": CACHE_KEY_PREFIX + digest.hexdigest(),
        "mathlib_rev": mathlib[0]["rev"],
    }


def verify_package_checkouts(repo: Path) -> None:
    manifest_bytes = _read_regular_bytes(repo / "lake-manifest.json")
    try:
        manifest = json.loads(
            manifest_bytes, object_pairs_hook=_reject_duplicate_pairs
        )
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise CacheError(f"invalid lake-manifest.json: {exc}") from exc
    if not isinstance(manifest, dict) or manifest.get("packagesDir") != ".lake/packages":
        raise CacheError("lake-manifest.json must use packagesDir .lake/packages")
    packages = manifest.get("packages")
    if not isinstance(packages, list) or not packages:
        raise CacheError("lake-manifest.json has no dependency packages")
    seen: set[str] = set()
    for package in packages:
        if not isinstance(package, dict) or package.get("type") != "git":
            raise CacheError("only exact Git dependency packages are supported")
        name = package.get("name")
        revision = package.get("rev")
        if (
            not isinstance(name, str)
            or not name
            or "/" in name
            or name in {".", ".."}
            or name in seen
            or not isinstance(revision, str)
            or len(revision) != 40
            or any(char not in "0123456789abcdef" for char in revision)
        ):
            raise CacheError("lake-manifest.json has an invalid package identity")
        seen.add(name)
        package_root = repo / ".lake/packages" / name
        if package_root.is_symlink() or not package_root.is_dir():
            raise CacheError(f"dependency checkout is missing: {package_root}")
        head = _read_regular_bytes(package_root / ".git/HEAD")
        if head != (revision + "\n").encode("ascii"):
            raise CacheError(
                f"dependency checkout {name} is not detached at manifest revision {revision}"
            )


def artifact_census(repo: Path) -> dict[str, object]:
    root = repo / MATHLIB_ARTIFACT_ROOT
    if root.is_symlink() or not root.is_dir():
        raise CacheError(f"Mathlib cache artifact root is missing: {root}")

    mathlib_root = root / "Mathlib.olean"
    mathlib_modules = root / "Mathlib"
    candidates = [mathlib_root]
    if mathlib_modules.is_dir() and not mathlib_modules.is_symlink():
        candidates.extend(mathlib_modules.rglob("*.olean"))
    entries: list[tuple[str, int, bytes]] = []
    for artifact in candidates:
        if artifact.is_symlink() or not artifact.is_file():
            raise CacheError(f"Mathlib artifact is not a regular file: {artifact}")
        relative = artifact.relative_to(root).as_posix()
        hash_file = Path(str(artifact) + ".hash")
        hash_bytes = _read_regular_bytes(hash_file)
        if not hash_bytes or len(hash_bytes) > 1024:
            raise CacheError(f"invalid Lake hash metadata: {hash_file}")
        entries.append((relative, artifact.stat().st_size, hash_bytes))
    entries.sort(key=lambda entry: entry[0].encode("utf-8"))
    if len(entries) < MIN_MATHLIB_OLEANS:
        raise CacheError(
            "Mathlib cache is incomplete: "
            f"found {len(entries)} .olean artifacts, require at least {MIN_MATHLIB_OLEANS}"
        )
    if not any(relative == "Mathlib.olean" for relative, _, _ in entries):
        raise CacheError("Mathlib cache is incomplete: Mathlib.olean is missing")

    digest = hashlib.sha256()
    total_bytes = 0
    for relative, size, hash_bytes in entries:
        encoded = relative.encode("utf-8")
        digest.update(len(encoded).to_bytes(4, "big"))
        digest.update(encoded)
        digest.update(size.to_bytes(8, "big"))
        digest.update(len(hash_bytes).to_bytes(4, "big"))
        digest.update(hash_bytes)
        total_bytes += size
    return {
        "artifact_count": len(entries),
        "artifact_root": MATHLIB_ARTIFACT_ROOT.as_posix(),
        "lake_metadata_census_sha256": digest.hexdigest(),
        "total_olean_bytes": total_bytes,
    }


def marker_path(repo: Path, identity: dict[str, object]) -> Path:
    return repo / MARKER_DIRECTORY / f"{identity['key']}.json"


def receipt(repo: Path) -> dict[str, object]:
    return {
        "acquisition": {
            "argv": list(ACQUIRE_ARGV),
            "network": "explicit_acquire_only",
        },
        "artifacts": artifact_census(repo),
        "identity": cache_identity(repo),
        "schema_version": SCHEMA_VERSION,
    }


def write_receipt(repo: Path, value: dict[str, object]) -> Path:
    destination = marker_path(repo, value["identity"])
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = stable_json(value).encode("utf-8")
    with tempfile.NamedTemporaryFile(
        dir=destination.parent, prefix=".receipt-", delete=False
    ) as handle:
        temporary = Path(handle.name)
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    try:
        os.chmod(temporary, 0o600)
        os.replace(temporary, destination)
        directory_fd = os.open(destination.parent, os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
    finally:
        if temporary.exists():
            temporary.unlink()
    return destination


def _lake_preflight(
    repo: Path,
    runner: Callable[..., subprocess.CompletedProcess[object]],
) -> None:
    # Prevent Lake's workspace loader from cloning or fetching before its
    # no-build/no-cache check: every manifest checkout must already exist at
    # its exact detached revision.
    verify_package_checkouts(repo)
    completed = runner(PREFLIGHT_ARGV, cwd=repo, check=False)
    if completed.returncode != 0:
        raise CacheError(
            "Lake reports that the exact Mathlib target is not already built "
            f"(offline preflight exit {completed.returncode})"
        )


def verify(
    repo: Path,
    *,
    runner: Callable[..., subprocess.CompletedProcess[object]] = subprocess.run,
) -> dict[str, object]:
    identity = cache_identity(repo)
    path = marker_path(repo, identity)
    payload = _read_regular_bytes(path)
    try:
        value = json.loads(payload, object_pairs_hook=_reject_duplicate_pairs)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise CacheError(f"invalid cache receipt {path}: {exc}") from exc
    if stable_json(value).encode("utf-8") != payload:
        raise CacheError(f"cache receipt is not canonical stable JSON: {path}")
    if not isinstance(value, dict) or set(value) != {
        "acquisition", "artifacts", "identity", "schema_version"
    }:
        raise CacheError(f"cache receipt has an unknown schema: {path}")
    if value["schema_version"] != SCHEMA_VERSION:
        raise CacheError(f"cache receipt schema version mismatch: {path}")
    if value["identity"] != identity:
        raise CacheError(f"cache receipt input identity mismatch: {path}")
    if value["acquisition"] != {
        "argv": list(ACQUIRE_ARGV),
        "network": "explicit_acquire_only",
    }:
        raise CacheError(f"cache receipt acquisition contract mismatch: {path}")
    # Lake rehashes the actual artifacts instead of trusting adjacent `.hash`
    # files, refuses every rebuild, and has remote artifact caching disabled.
    # This proves completeness and refreshes the small hashes consumed below,
    # so a same-size OLean mutation cannot hide behind stale metadata.
    _lake_preflight(repo, runner)
    current_artifacts = artifact_census(repo)
    if value["artifacts"] != current_artifacts:
        raise CacheError(f"Mathlib artifact census differs from cache receipt: {path}")
    return value


def _offline_requested() -> bool:
    raw = os.environ.get(OFFLINE_ENV, "0")
    if raw in {"0", "false", "False", ""}:
        return False
    if raw in {"1", "true", "True"}:
        return True
    raise CacheError(f"{OFFLINE_ENV} must be 0 or 1")


def acquire(
    repo: Path,
    *,
    offline: bool = False,
    runner: Callable[..., subprocess.CompletedProcess[object]] = subprocess.run,
) -> dict[str, object]:
    if offline or _offline_requested():
        return verify(repo, runner=runner)
    # A content-addressed CI restore is already an acquisition.  Its receipt
    # and artifact census must verify before we skip the network command.
    try:
        return verify(repo, runner=runner)
    except CacheError:
        pass
    completed = runner(ACQUIRE_ARGV, cwd=repo, check=False)
    if completed.returncode != 0:
        raise CacheError(
            f"explicit cache acquisition failed with exit {completed.returncode}"
        )
    _lake_preflight(repo, runner)
    value = receipt(repo)
    write_receipt(repo, value)
    return value


def assert_forensic(repo: Path) -> None:
    lake_dir = repo / ".lake"
    if (
        lake_dir.is_symlink()
        or (lake_dir.exists() and not lake_dir.is_dir())
        or (lake_dir.is_dir() and any(lake_dir.iterdir()))
    ):
        raise CacheError(
            "forensic rebuild inherited repository-local Lake state; use a fresh "
            "checkout with an absent or empty .lake directory"
        )


def assert_shared_cache_lock(repo: Path) -> None:
    """Reject standalone writers when ``.lake/packages`` is shared.

    The workspace helper holds the advisory lock and places the exact cache key
    in the child environment.  A repository-local cache needs no cross-worktree
    serialization, while a symlinked dependency cache must never be rehashed or
    acquired by a bare command.
    """

    packages = repo / ".lake/packages"
    if packages.is_symlink():
        expected = str(cache_identity(repo)["key"])
        if os.environ.get(SHARED_LOCK_ENV) != expected:
            raise CacheError(
                "shared .lake/packages requires the workspace lock; run "
                "'python3 ci/lean_workspace.py lake ...' or a repository gate"
            )


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("key")
    acquire_parser = subparsers.add_parser("acquire")
    acquire_parser.add_argument("--offline", action="store_true")
    subparsers.add_parser("verify")
    subparsers.add_parser("assert-forensic")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    repo = args.repo.resolve()
    try:
        if args.command == "key":
            print(cache_identity(repo)["key"])
        elif args.command == "acquire":
            assert_shared_cache_lock(repo)
            value = acquire(repo, offline=args.offline)
            print(
                "Mathlib cache ready:",
                value["identity"]["key"],
                f"({value['artifacts']['artifact_count']} artifacts)",
            )
        elif args.command == "verify":
            assert_shared_cache_lock(repo)
            value = verify(repo)
            print(
                "Mathlib cache verified:",
                value["identity"]["key"],
                f"({value['artifacts']['artifact_count']} artifacts)",
            )
        else:
            assert_forensic(repo)
            print("Forensic rebuild precondition verified: no Mathlib cache artifacts")
    except CacheError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        if args.command in {"verify", "acquire"}:
            if (repo / ".lake/packages").is_symlink():
                print(
                    "Use 'python3 ci/lean_workspace.py lake ...' so the shared "
                    "cache remains serialized.",
                    file=sys.stderr,
                )
            else:
                print(
                    "Run 'python3 ci/lean_cache.py acquire' with network access, "
                    "or restore the exact content-addressed cache before retrying.",
                    file=sys.stderr,
                )
        return 42
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
