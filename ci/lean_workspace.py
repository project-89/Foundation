#!/usr/bin/env python3
"""Share pinned Lean dependencies without sharing branch-local build products.

Lake stores both dependency checkouts and this repository's build products
under ``.lake``.  Sharing that whole directory between worktrees lets one
branch overwrite another branch's OLean files.  This helper instead shares
only ``.lake/packages`` and leaves ``.lake/build`` local to each worktree.

The shared dependency directory is content-addressed by the exact
``lean-toolchain`` and ``lake-manifest.json`` bytes.  Operations which may
write Lake metadata are serialized with an advisory lock in the Git common
directory.  No command here deletes a populated cache.
"""

from __future__ import annotations

import argparse
from contextlib import contextmanager
import fcntl
import importlib.util
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
from typing import Callable, Iterator, Sequence

try:
    from ci import lean_cache
except ModuleNotFoundError:  # Direct ``python3 ci/lean_workspace.py`` execution.
    _CACHE_SPEC = importlib.util.spec_from_file_location(
        "foundation_lean_cache", Path(__file__).resolve().with_name("lean_cache.py")
    )
    if _CACHE_SPEC is None or _CACHE_SPEC.loader is None:
        raise RuntimeError("cannot load sibling ci/lean_cache.py")
    lean_cache = importlib.util.module_from_spec(_CACHE_SPEC)  # type: ignore[no-redef]
    _CACHE_SPEC.loader.exec_module(lean_cache)


SHARED_DIRECTORY = "foundation-lean-dependencies-v1"
LOCK_ENV = "FOUNDATION_LEAN_LOCK_KEY"
READY_FILE = "READY"
RECEIPT_FILE = "receipt.json"


class WorkspaceCacheError(RuntimeError):
    """A shared-workspace cache invariant failed."""


def _run_git_common_dir(repo: Path) -> Path:
    completed = subprocess.run(
        (
            "git",
            "-C",
            str(repo),
            "rev-parse",
            "--path-format=absolute",
            "--git-common-dir",
        ),
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if completed.returncode != 0:
        raise WorkspaceCacheError(
            "cannot resolve the Git common directory: " + completed.stderr.strip()
        )
    return Path(completed.stdout.strip()).resolve()


def shared_root(repo: Path, override: Path | None = None) -> Path:
    if override is not None:
        return override.expanduser().resolve()
    return _run_git_common_dir(repo) / SHARED_DIRECTORY


def cache_entry(repo: Path, root: Path) -> tuple[dict[str, object], Path]:
    identity = lean_cache.cache_identity(repo)
    return identity, root / str(identity["key"])


def lock_path(repo: Path, root: Path) -> Path:
    identity, _ = cache_entry(repo, root)
    return root / "locks" / f"{identity['key']}.lock"


def _ensure_directory(path: Path) -> None:
    if path.is_symlink() or (path.exists() and not path.is_dir()):
        raise WorkspaceCacheError(f"expected a real directory, found: {path}")
    path.mkdir(parents=True, exist_ok=True)


def _atomic_write(path: Path, payload: bytes, mode: int = 0o600) -> None:
    _ensure_directory(path.parent)
    temporary = path.parent / f".{path.name}.tmp-{os.getpid()}"
    if temporary.exists() or temporary.is_symlink():
        raise WorkspaceCacheError(f"refusing to replace temporary path: {temporary}")
    descriptor = os.open(
        temporary,
        os.O_CREAT | os.O_EXCL | os.O_WRONLY,
        mode,
    )
    try:
        with os.fdopen(descriptor, "wb", closefd=True) as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
        directory_fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
    finally:
        if temporary.exists() or temporary.is_symlink():
            temporary.unlink()


@contextmanager
def exclusive_lock(repo: Path, root: Path) -> Iterator[Path]:
    path = lock_path(repo, root)
    _ensure_directory(path.parent)
    flags = os.O_CREAT | os.O_RDWR
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    descriptor = os.open(path, flags, 0o600)
    try:
        with os.fdopen(descriptor, "a+b", closefd=True) as handle:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            yield path
    except OSError as exc:
        raise WorkspaceCacheError(f"cannot lock shared Lean cache {path}: {exc}") from exc


def _read_entry_receipt(
    repo: Path, entry: Path, *, require_ready: bool = True
) -> dict[str, object]:
    identity = lean_cache.cache_identity(repo)
    ready = entry / READY_FILE
    if require_ready:
        try:
            ready_payload = lean_cache._read_regular_bytes(ready)
        except lean_cache.CacheError as exc:
            raise WorkspaceCacheError(f"shared cache is not ready: {entry}") from exc
        if ready_payload != (str(identity["key"]) + "\n").encode("ascii"):
            raise WorkspaceCacheError(f"shared cache readiness key mismatch: {ready}")

    receipt_path = entry / RECEIPT_FILE
    try:
        payload = lean_cache._read_regular_bytes(receipt_path)
        value = json.loads(
            payload, object_pairs_hook=lean_cache._reject_duplicate_pairs
        )
    except (lean_cache.CacheError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise WorkspaceCacheError(
            f"invalid shared cache receipt {receipt_path}: {exc}"
        ) from exc
    if lean_cache.stable_json(value).encode("utf-8") != payload:
        raise WorkspaceCacheError(
            f"shared cache receipt is not canonical stable JSON: {receipt_path}"
        )
    if not isinstance(value, dict) or value.get("identity") != identity:
        raise WorkspaceCacheError(f"shared cache identity mismatch: {receipt_path}")
    if value.get("schema_version") != lean_cache.SCHEMA_VERSION:
        raise WorkspaceCacheError(f"shared cache receipt schema mismatch: {receipt_path}")
    packages = entry / "packages"
    if packages.is_symlink() or not packages.is_dir():
        raise WorkspaceCacheError(f"shared dependency directory is missing: {packages}")
    return value


def _symlink_target(path: Path) -> Path:
    raw = Path(os.readlink(path))
    if not raw.is_absolute():
        raw = path.parent / raw
    return raw.resolve()


def _prepare_lake_directory(repo: Path, replace_legacy: bool) -> str | None:
    lake = repo / ".lake"
    if lake.is_symlink():
        target = _symlink_target(lake)
        if not replace_legacy:
            raise WorkspaceCacheError(
                f"{lake} shares the entire Lake directory with {target}; "
                "rerun with --quarantine-local to replace only that legacy link"
            )
        # Removing a symlink does not remove any target data.  The reported
        # target is enough to recreate the legacy link if rollback is needed.
        lake.unlink()
        lake.mkdir(mode=0o700)
        return str(target)
    if lake.exists() and not lake.is_dir():
        raise WorkspaceCacheError(f"repository .lake is not a directory: {lake}")
    lake.mkdir(mode=0o700, exist_ok=True)
    return None


def _quarantine_path(lake: Path, identity: dict[str, object]) -> Path:
    quarantine = lake / "unshared-dependency-caches"
    _ensure_directory(quarantine)
    stem = str(identity["key"])[-12:]
    candidate = quarantine / stem
    suffix = 1
    while candidate.exists() or candidate.is_symlink():
        candidate = quarantine / f"{stem}-{suffix}"
        suffix += 1
    return candidate


def _install_packages_link(
    repo: Path,
    entry: Path,
    identity: dict[str, object],
    *,
    quarantine_local: bool,
) -> list[str]:
    lake = repo / ".lake"
    destination = lake / "packages"
    desired = (entry / "packages").resolve()
    quarantined: list[str] = []

    if destination.is_symlink():
        current = _symlink_target(destination)
        if current == desired:
            return quarantined
        if not quarantine_local:
            raise WorkspaceCacheError(
                f"{destination} points to {current}, not exact cache {desired}"
            )
        quarantine = _quarantine_path(lake, identity)
        destination.rename(quarantine)
        quarantined.append(str(quarantine))
    elif destination.exists():
        if destination.is_dir() and not any(destination.iterdir()):
            destination.rmdir()
        elif quarantine_local:
            quarantine = _quarantine_path(lake, identity)
            destination.rename(quarantine)
            quarantined.append(str(quarantine))
        else:
            raise WorkspaceCacheError(
                f"{destination} is populated; rerun with --quarantine-local "
                "to move it aside without deleting it"
            )

    temporary = lake / f".packages-link-{os.getpid()}"
    if temporary.exists() or temporary.is_symlink():
        raise WorkspaceCacheError(f"refusing to replace temporary path: {temporary}")
    os.symlink(desired, temporary, target_is_directory=True)
    try:
        os.replace(temporary, destination)
    finally:
        if temporary.exists() or temporary.is_symlink():
            temporary.unlink()
    return quarantined


def link_shared(
    repo: Path,
    root: Path,
    *,
    if_ready: bool = False,
    quarantine_local: bool = False,
) -> dict[str, object]:
    identity, entry = cache_entry(repo, root)
    if not (entry / READY_FILE).is_file():
        if if_ready:
            return {
                "entry": str(entry),
                "linked": False,
                "quarantined": [],
                "reason": "no ready shared cache",
            }
        raise WorkspaceCacheError(
            f"no ready shared cache for {identity['key']}; run 'migrate' once "
            "from a warm worktree"
        )
    value = _read_entry_receipt(repo, entry)
    legacy_target = _prepare_lake_directory(repo, quarantine_local)
    quarantined = _install_packages_link(
        repo,
        entry,
        identity,
        quarantine_local=quarantine_local,
    )
    lean_cache.write_receipt(repo, value)
    return {
        "entry": str(entry),
        "legacy_lake_target": legacy_target,
        "linked": True,
        "quarantined": quarantined,
    }


def migrate_shared(
    repo: Path,
    root: Path,
    *,
    offline: bool = False,
) -> dict[str, object]:
    identity, entry = cache_entry(repo, root)
    if (entry / READY_FILE).is_file():
        return link_shared(repo, root)
    if entry.exists() or entry.is_symlink():
        raise WorkspaceCacheError(
            f"incomplete shared cache entry requires inspection before retry: {entry}"
        )

    lake = repo / ".lake"
    if lake.is_symlink() or (lake.exists() and not lake.is_dir()):
        raise WorkspaceCacheError(
            "migrate requires a worktree-local .lake directory, not a legacy symlink"
        )
    lake.mkdir(mode=0o700, exist_ok=True)

    # This is the only network-capable step.  It also seals and rehash-verifies
    # the source cache before any rename occurs.
    value = lean_cache.acquire(repo, offline=offline)
    source = lake / "packages"
    if source.is_symlink() or not source.is_dir():
        raise WorkspaceCacheError(
            f"acquisition did not produce a real dependency directory: {source}"
        )

    _ensure_directory(root)
    if source.stat().st_dev != root.stat().st_dev:
        raise WorkspaceCacheError(
            "shared root and source cache are on different filesystems; refusing "
            "a copy-based migration"
        )
    entry.mkdir(mode=0o700)
    _atomic_write(
        entry / RECEIPT_FILE,
        lean_cache.stable_json(value).encode("utf-8"),
    )

    moved = False
    linked = False
    try:
        source.rename(entry / "packages")
        moved = True
        os.symlink((entry / "packages").resolve(), source, target_is_directory=True)
        linked = True
        # Verify again through the worktree-facing path before publishing READY.
        lean_cache.verify(repo)
        _atomic_write(
            entry / READY_FILE,
            (str(identity["key"]) + "\n").encode("ascii"),
            mode=0o444,
        )
    except Exception:
        # Until READY exists this operation is reversible.  Restore the source
        # directory rather than leave the sole warm cache hidden in an entry.
        if linked and source.is_symlink():
            source.unlink()
        central_packages = entry / "packages"
        if moved and central_packages.is_dir() and not source.exists():
            central_packages.rename(source)
        receipt_path = entry / RECEIPT_FILE
        if receipt_path.exists():
            receipt_path.unlink()
        if entry.exists() and entry.is_dir() and not any(entry.iterdir()):
            entry.rmdir()
        raise

    return {
        "entry": str(entry),
        "linked": True,
        "migrated_without_copy": True,
        "quarantined": [],
    }


def status(repo: Path, root: Path) -> dict[str, object]:
    identity, entry = cache_entry(repo, root)
    packages = repo / ".lake/packages"
    return {
        "entry": str(entry),
        "identity": identity,
        "local_packages_kind": (
            "symlink"
            if packages.is_symlink()
            else "directory"
            if packages.is_dir()
            else "absent"
        ),
        "local_packages_target": (
            str(_symlink_target(packages)) if packages.is_symlink() else None
        ),
        "ready": (entry / READY_FILE).is_file(),
        "root": str(root),
    }


def verify_shared(repo: Path, root: Path) -> dict[str, object]:
    """Link and rehash-verify one worktree while holding the shared lock."""

    def captured_runner(argv, *, cwd, check):
        return subprocess.run(
            argv,
            cwd=cwd,
            check=check,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )

    with exclusive_lock(repo, root):
        linked = link_shared(repo, root)
        value = lean_cache.verify(repo, runner=captured_runner)
    return {
        "artifact_count": value["artifacts"]["artifact_count"],
        "entry": linked["entry"],
        "identity": value["identity"],
        "local_build_shared": False,
        "status": "verified_shared_dependencies",
    }


def _normalized_command(argv: Sequence[str]) -> list[str]:
    command = list(argv)
    if command and command[0] == "--":
        command = command[1:]
    if not command:
        raise WorkspaceCacheError("a command is required after '--'")
    return command


def run_locked(
    repo: Path,
    root: Path,
    argv: Sequence[str],
    *,
    verify_dependencies: bool = False,
    runner: Callable[..., subprocess.CompletedProcess[object]] = subprocess.run,
) -> int:
    command = _normalized_command(argv)
    identity = lean_cache.cache_identity(repo)
    if os.environ.get(LOCK_ENV) == str(identity["key"]):
        raise WorkspaceCacheError(
            "nested Lean workspace wrapper is forbidden; the outer formal runner "
            "already holds the lock, so invoke the registered Lake command directly"
        )
    with exclusive_lock(repo, root):
        link_shared(repo, root, if_ready=True)
        if verify_dependencies:
            lean_cache.verify(repo)
        environment = os.environ.copy()
        environment[LOCK_ENV] = str(identity["key"])
        completed = runner(command, cwd=repo, env=environment, check=False)
        if completed.returncode < 0:
            child_signal = -completed.returncode
            signal.signal(child_signal, signal.SIG_DFL)
            os.kill(os.getpid(), child_signal)
            return 128 + child_signal  # pragma: no cover - kill should not return
        return completed.returncode


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--shared-root", type=Path)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("path")
    subparsers.add_parser("status")
    subparsers.add_parser("verify")
    link_parser = subparsers.add_parser("link")
    link_parser.add_argument("--if-ready", action="store_true")
    link_parser.add_argument("--quarantine-local", action="store_true")
    migrate_parser = subparsers.add_parser("migrate")
    migrate_parser.add_argument("--offline", action="store_true")
    locked_parser = subparsers.add_parser("lock-run")
    locked_parser.add_argument("argv", nargs=argparse.REMAINDER)
    lake_parser = subparsers.add_parser("lake")
    lake_parser.add_argument("argv", nargs=argparse.REMAINDER)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    repo = args.repo.expanduser().resolve()
    root = shared_root(repo, args.shared_root)
    try:
        if args.command == "path":
            _, entry = cache_entry(repo, root)
            print(entry)
        elif args.command == "status":
            print(lean_cache.stable_json(status(repo, root)), end="")
        elif args.command == "verify":
            print(lean_cache.stable_json(verify_shared(repo, root)), end="")
        elif args.command == "link":
            with exclusive_lock(repo, root):
                result = link_shared(
                    repo,
                    root,
                    if_ready=args.if_ready,
                    quarantine_local=args.quarantine_local,
                )
            print(lean_cache.stable_json(result), end="")
        elif args.command == "migrate":
            with exclusive_lock(repo, root):
                result = migrate_shared(repo, root, offline=args.offline)
            print(lean_cache.stable_json(result), end="")
        elif args.command == "lock-run":
            return run_locked(repo, root, args.argv)
        else:
            return run_locked(
                repo,
                root,
                ("lake", *args.argv),
                verify_dependencies=True,
            )
    except (WorkspaceCacheError, lean_cache.CacheError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 42
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
