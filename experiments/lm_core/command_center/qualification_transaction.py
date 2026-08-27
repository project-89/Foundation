"""Reusable exact-byte engineering qualification transaction.

This replaces manifest-embedded staging and cache-census programs.  A caller
names one base commit, one donor commit, the exact donor paths, and focused test
modules.  The transaction accepts either a complete base preimage or a complete
already-activated donor postimage, never a mixture.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
from typing import Any, Sequence


COMMIT_RE = re.compile(r"^[0-9a-f]{40,64}$")
MODULE_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*$")
UNIT_BOOTSTRAP = """\
import pathlib,sys,unittest
assert sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_user_site
root=pathlib.Path(sys.argv[1]).resolve();module=sys.argv[2]
sys.path.insert(0,str(root))
suite=unittest.defaultTestLoader.loadTestsFromName(module)
result=unittest.TextTestRunner(verbosity=1).run(suite)
raise SystemExit(0 if result.wasSuccessful() else 1)
"""


class QualificationError(RuntimeError):
    """The bounded qualification transaction is invalid or failed."""


def stable_json(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()


def run(
    argv: Sequence[str], root: Path, *, check: bool = True, binary: bool = False
) -> subprocess.CompletedProcess[Any]:
    completed = subprocess.run(
        list(argv),
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=not binary,
        check=False,
    )
    if check and completed.returncode != 0:
        stderr = completed.stderr
        stdout = completed.stdout
        if binary:
            stderr = stderr.decode(errors="replace")
            stdout = stdout.decode(errors="replace")
        detail = str(stderr).strip() or str(stdout).strip() or "no output"
        raise QualificationError(
            f"command failed ({completed.returncode}): {' '.join(argv)}: {detail}"
        )
    return completed


def git(root: Path, *args: str, check: bool = True) -> str:
    return run(["git", *args], root, check=check).stdout


def safe_path(raw: str) -> str:
    value = PurePosixPath(raw)
    if not raw or value.is_absolute() or ".." in value.parts or value.as_posix() != raw:
        raise QualificationError(f"unsafe repository path: {raw!r}")
    return raw


def blob_identity(root: Path, revision: str, path: str) -> dict[str, Any] | None:
    entry = git(root, "ls-tree", revision, "--", path).strip()
    if not entry:
        return None
    match = re.fullmatch(r"([0-7]{6}) blob ([0-9a-f]{40,64})\t(.+)", entry)
    if match is None or match.group(3) != path:
        raise QualificationError(f"non-blob or ambiguous Git identity: {revision}:{path}")
    raw = run(["git", "show", f"{revision}:{path}"], root, binary=True).stdout
    return {
        "bytes": len(raw),
        "git_blob": match.group(2),
        "mode": match.group(1),
        "path": path,
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def index_identity(root: Path, path: str) -> dict[str, Any] | None:
    entry = git(root, "ls-files", "--stage", "--", path).strip()
    if not entry:
        return None
    match = re.fullmatch(r"([0-7]{6}) ([0-9a-f]{40,64}) 0\t(.+)", entry)
    if match is None or match.group(3) != path:
        raise QualificationError(f"non-stage-zero or ambiguous index identity: {path}")
    raw = run(["git", "show", f":{path}"], root, binary=True).stdout
    return {
        "bytes": len(raw),
        "git_blob": match.group(2),
        "mode": match.group(1),
        "path": path,
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def worktree_identity(root: Path, path: str) -> dict[str, Any] | None:
    target = root / path
    try:
        metadata = target.lstat()
    except FileNotFoundError:
        return None
    if target.is_symlink() or not target.is_file() or metadata.st_nlink != 1:
        raise QualificationError(f"worktree path is not a single-link regular file: {path}")
    raw = target.read_bytes()
    mode = "100755" if metadata.st_mode & stat.S_IXUSR else "100644"
    hashed = subprocess.run(
        ["git", "hash-object", "--stdin"],
        cwd=root,
        input=raw,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if hashed.returncode != 0:
        raise QualificationError(hashed.stderr.decode(errors="replace").strip())
    return {
        "bytes": len(raw),
        "git_blob": hashed.stdout.decode().strip(),
        "mode": mode,
        "path": path,
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def cache_census(root: Path, cache_roots: Sequence[str]) -> dict[str, Any]:
    entries: list[dict[str, Any]] = []
    for relative in sorted(set(safe_path(path) for path in cache_roots)):
        scan_root = root / relative
        if not scan_root.is_dir() or scan_root.is_symlink():
            raise QualificationError(f"cache census root is absent or unsafe: {relative}")
        for directory, names, files in os.walk(scan_root, followlinks=False):
            names.sort()
            files.sort()
            directory_path = Path(directory)
            in_cache = "__pycache__" in directory_path.relative_to(scan_root).parts
            for name in names:
                path = directory_path / name
                if name != "__pycache__" and not in_cache:
                    continue
                metadata = path.lstat()
                item_relative = path.relative_to(root).as_posix()
                if path.is_symlink() or not path.is_dir():
                    raise QualificationError(f"unsafe cache directory: {item_relative}")
                entries.append({
                    "kind": "directory",
                    "mode": stat.S_IMODE(metadata.st_mode),
                    "path": item_relative,
                })
            for name in files:
                path = directory_path / name
                if not in_cache and path.suffix not in {".pyc", ".pyo"}:
                    continue
                metadata = path.lstat()
                item_relative = path.relative_to(root).as_posix()
                if path.is_symlink() or not path.is_file() or metadata.st_nlink != 1:
                    raise QualificationError(f"unsafe cache file: {item_relative}")
                raw = path.read_bytes()
                entries.append({
                    "bytes": len(raw),
                    "kind": "file",
                    "mode": stat.S_IMODE(metadata.st_mode),
                    "path": item_relative,
                    "sha256": hashlib.sha256(raw).hexdigest(),
                })
    entries.sort(key=lambda item: (item["path"], item["kind"]))
    raw = stable_json(entries)
    return {"entries": entries, "sha256": hashlib.sha256(raw).hexdigest()}


def exact_paths(root: Path, paths: Sequence[str], expected: Sequence[dict[str, Any]]) -> None:
    for path, identity in zip(paths, expected, strict=True):
        if index_identity(root, path) != identity or worktree_identity(root, path) != identity:
            raise QualificationError(f"index/worktree postimage mismatch: {path}")


def run_tests(root: Path, modules: Sequence[str]) -> None:
    for module in modules:
        if MODULE_RE.fullmatch(module) is None:
            raise QualificationError(f"invalid unittest module: {module!r}")
        completed = subprocess.run(
            [sys.executable, "-I", "-B", "-c", UNIT_BOOTSTRAP, str(root), module],
            cwd=root,
            stdout=None,
            stderr=None,
            check=False,
        )
        if completed.returncode != 0:
            raise QualificationError(f"focused unittest module failed: {module}")


def qualify(
    *,
    root: Path,
    base: str,
    donor: str,
    paths: Sequence[str],
    tests: Sequence[str],
    cache_roots: Sequence[str],
) -> dict[str, Any]:
    root = root.resolve()
    if COMMIT_RE.fullmatch(base) is None or COMMIT_RE.fullmatch(donor) is None:
        raise QualificationError("base and donor must be full Git object identities")
    if not paths or len(paths) != len(set(paths)) or list(paths) != sorted(paths):
        raise QualificationError("qualification paths must be nonempty, sorted, and unique")
    safe_paths = [safe_path(path) for path in paths]
    if git(root, "status", "--porcelain").strip():
        raise QualificationError("qualification requires a clean starting worktree")
    head = git(root, "rev-parse", "HEAD").strip()
    preimages = [blob_identity(root, base, path) for path in safe_paths]
    postimages = [blob_identity(root, donor, path) for path in safe_paths]
    if any(identity is None for identity in postimages):
        raise QualificationError("donor omits a requested postimage")
    if any(before == after for before, after in zip(preimages, postimages, strict=True)):
        raise QualificationError("qualification path has no base-to-donor change")
    head_images = [blob_identity(root, head, path) for path in safe_paths]
    if head_images == preimages:
        mode = "staged_transplant"
        run(
            ["git", "restore", "--source", donor, "--staged", "--worktree", "--", *safe_paths],
            root,
        )
    elif head_images == postimages:
        mode = "already_activated"
    else:
        raise QualificationError("HEAD is a mixed or foreign source state")
    expected = [identity for identity in postimages if identity is not None]
    exact_paths(root, safe_paths, expected)
    staged = sorted(filter(None, git(root, "diff", "--cached", "--name-only", "-z").split("\0")))
    expected_staged = safe_paths if mode == "staged_transplant" else []
    if staged != expected_staged:
        raise QualificationError("staged path set differs from qualification mode")
    if git(root, "diff", "--name-only").strip() or git(
        root, "ls-files", "--others", "--exclude-standard"
    ).strip():
        raise QualificationError("unexpected unstaged or untracked path before tests")
    run(["git", "diff", "--cached", "--check"], root)
    before_cache = cache_census(root, cache_roots)
    run_tests(root, tests)
    after_cache = cache_census(root, cache_roots)
    if after_cache != before_cache:
        raise QualificationError("Python cache census changed during qualification")
    exact_paths(root, safe_paths, expected)
    staged_after = sorted(
        filter(None, git(root, "diff", "--cached", "--name-only", "-z").split("\0"))
    )
    if staged_after != expected_staged or git(root, "diff", "--name-only").strip() or git(
        root, "ls-files", "--others", "--exclude-standard"
    ).strip():
        raise QualificationError("Git state changed outside the exact qualification inventory")
    return {
        "base": base,
        "cache_census_sha256": before_cache["sha256"],
        "donor": donor,
        "mode": mode,
        "passed": True,
        "paths": list(safe_paths),
        "tests": list(tests),
    }


def parser() -> argparse.ArgumentParser:
    value = argparse.ArgumentParser(description=__doc__)
    value.add_argument("--repo-root", required=True)
    value.add_argument("--base", required=True)
    value.add_argument("--donor", required=True)
    value.add_argument("--path", action="append", required=True, dest="paths")
    value.add_argument("--test", action="append", required=True, dest="tests")
    value.add_argument("--cache-root", action="append", required=True, dest="cache_roots")
    return value


def require_exact_runtime() -> None:
    if not (
        sys.flags.isolated
        and sys.flags.dont_write_bytecode
        and sys.flags.no_user_site
    ):
        raise QualificationError(
            "qualification transaction requires isolated no-bytecode Python"
        )


def main(argv: Sequence[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        require_exact_runtime()
        result = qualify(
            root=Path(args.repo_root),
            base=args.base,
            donor=args.donor,
            paths=args.paths,
            tests=args.tests,
            cache_roots=args.cache_roots,
        )
    except (QualificationError, OSError) as exc:
        print(f"QUALIFICATION_FAILED: {exc}", file=sys.stderr)
        return 1
    sys.stdout.buffer.write(stable_json(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
