"""One-shot, non-retrying execution broker for registered Living Mind work."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import pwd
import re
import resource
import secrets
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import threading
import time
from typing import Any


class ExecutionError(RuntimeError):
    pass


BASE_EXECUTION_PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
FORMAL_EXECUTION_PATH = f"$ELAN_HOME/bin:{BASE_EXECUTION_PATH}"
SCIENTIFIC_MAX_STREAM_BYTES = 64 * 1024 * 1024
MAX_RUN_CONTROL_BYTES = 2 * 1024 * 1024


def _unique_json_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, item in pairs:
        if key in value:
            raise ValueError(f"duplicate JSON key: {key}")
        value[key] = item
    return value


def _reject_json_constant(token: str) -> None:
    raise ValueError(f"non-finite JSON token: {token}")


def stable_json(value: Any) -> str:
    return json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def atomic_json(path: Path, value: Any, *, exclusive: bool = False) -> None:
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if exclusive:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(stable_json(value))
            handle.flush()
            os.fsync(handle.fileno())
        return
    temporary = path.with_name(f".{path.name}.{secrets.token_hex(6)}.tmp")
    fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(stable_json(value))
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def seal_readonly(path: Path) -> None:
    os.chmod(path, 0o444, follow_symlinks=False)
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    parent = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(parent)
    finally:
        os.close(parent)


def run_command(
    argv: list[str],
    cwd: Path,
    *,
    check: bool = True,
    env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        argv,
        cwd=cwd,
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if check and result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "no output"
        raise ExecutionError(f"command failed ({result.returncode}): {' '.join(argv)}: {detail}")
    return result


def load_work_spec(repo_root: Path, work_id: str, object_sha: str) -> dict[str, Any]:
    path = (
        repo_root / "program" / "living_mind" / "work_objects" / work_id
        / "work_spec" / f"{object_sha}.json"
    )
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ExecutionError(f"cannot load active WorkSpec {path}: {exc}") from exc
    if record.get("work_id") != work_id or record.get("object_sha256") != object_sha:
        raise ExecutionError("active WorkSpec path and content disagree")
    return record


def choose_command(spec: dict[str, Any], command_id: str | None) -> dict[str, Any]:
    commands = spec.get("exact_commands", [])
    if command_id is None:
        if len(commands) != 1:
            ids = ", ".join(row.get("command_id", "?") for row in commands)
            raise ExecutionError(f"--command is required; registered commands: {ids}")
        return commands[0]
    matches = [row for row in commands if row.get("command_id") == command_id]
    if len(matches) != 1:
        raise ExecutionError(f"unknown or duplicate registered command {command_id!r}")
    return matches[0]


def safe_environment_profile(*, formal: bool = False) -> dict[str, Any]:
    """Return the public, path-independent execution environment contract."""
    public = {
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_TERMINAL_PROMPT": "0",
        "HOME": "$RUN_HOME",
        "LANG": "C",
        "LC_ALL": "C",
        "PATH": FORMAL_EXECUTION_PATH if formal else BASE_EXECUTION_PATH,
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONHASHSEED": "0",
        "TMPDIR": "$RUN_TMP",
        "TZ": "UTC",
    }
    if formal:
        public["ELAN_HOME"] = "$ELAN_HOME"
    return {
        "variables": public,
        "sha256": hashlib.sha256(stable_json(public).encode()).hexdigest(),
    }


def safe_environment(
    run_dir: Path, *, formal: bool = False
) -> tuple[dict[str, str], dict[str, Any]]:
    home = run_dir / "home"
    temp = run_dir / "tmp"
    home.mkdir(mode=0o700, exist_ok=True)
    temp.mkdir(mode=0o700, exist_ok=True)
    public = safe_environment_profile(formal=formal)
    login_home = Path(pwd.getpwuid(os.getuid()).pw_dir).resolve()
    elan_home = login_home / ".elan"
    if formal and (elan_home.is_symlink() or not elan_home.is_dir()):
        raise ExecutionError("formal execution requires a regular login-home .elan toolchain")
    environment = {}
    for key, value in public["variables"].items():
        if key == "HOME":
            environment[key] = str(home)
        elif key == "TMPDIR":
            environment[key] = str(temp)
        elif key == "ELAN_HOME":
            environment[key] = str(elan_home)
        elif key == "PATH":
            environment[key] = value.replace("$ELAN_HOME", str(elan_home))
        else:
            environment[key] = value
    return environment, public


def _foundationctl(worktree: Path) -> Path:
    override = os.environ.get("FOUNDATIONCTL")
    return Path(override).resolve() if override else worktree / "foundationctl"


def _control_plane_environment() -> dict[str, str]:
    """Make repository-local control-plane imports observational.

    The child experiment already receives the registered safe environment.
    These variables cover the broker's own ``foundationctl`` subprocesses,
    which otherwise run before and after the child and can seed ignored Python
    caches in its disposable worktree.
    """
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONNOUSERSITE"] = "1"
    return environment


def foundation(worktree: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return run_command(
        [str(_foundationctl(worktree)), *args],
        worktree,
        check=check,
        env=_control_plane_environment(),
    )


def foundation_input(
    worktree: Path, *args: str, input_text: str, check: bool = True
) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        [str(_foundationctl(worktree)), *args],
        cwd=worktree,
        input=input_text,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=_control_plane_environment(),
        check=False,
    )
    if check and result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip() or "no output"
        raise ExecutionError(
            f"foundationctl failed ({result.returncode}): {' '.join(args)}: {detail}"
        )
    return result


def _path_within(path: str, roots: list[str]) -> bool:
    value = PurePosixPath(path)
    return any(value == PurePosixPath(root) or PurePosixPath(root) in value.parents for root in roots)


def _candidate_receipt_root(spec: dict[str, Any]) -> str | None:
    """Return the one explicitly registered receipt root, or decline to guess."""
    work_id = str(spec["work_id"])
    roots = [
        str(path) for path in spec.get("scope", {}).get("write_paths", [])
        if work_id in str(path) and "receipt" in str(path).lower()
    ]
    return roots[0] if len(roots) == 1 else None


def _focused_receipt_relative_path(
    receipt_root: str, spec: dict[str, Any], command: dict[str, Any]
) -> str:
    """Bind a focused receipt path to its complete registered command authority.

    ``command_id`` is intentionally stable across corrective WorkSpec generations.
    It therefore remains the logical command identity, but cannot by itself name an
    immutable receipt.  The generation and full WorkSpec digest distinguish those
    separately authorized executions while making an exact replay resolve to the
    same path, where exclusive creation remains fail-closed.
    """
    command_id = command.get("command_id")
    generation = spec.get("generation")
    work_spec_sha256 = spec.get("object_sha256")
    if not isinstance(command_id, str) or re.fullmatch(
        r"[A-Z][A-Z0-9_-]{1,63}", command_id
    ) is None:
        raise ExecutionError("focused receipt requires a valid registered command id")
    if isinstance(generation, bool) or not isinstance(generation, int) or generation < 0:
        raise ExecutionError("focused receipt requires a valid WorkSpec generation")
    if not isinstance(work_spec_sha256, str) or re.fullmatch(
        r"[0-9a-f]{64}", work_spec_sha256
    ) is None:
        raise ExecutionError("focused receipt requires a valid WorkSpec digest")
    filename = (
        f"{command_id}.g{generation}.{work_spec_sha256}.operational.json"
    )
    return (PurePosixPath(receipt_root) / filename).as_posix()


def _changed_paths(worktree: Path) -> list[str]:
    tracked = run_command(
        ["git", "diff", "--name-only", "--no-renames", "-z", "HEAD"], worktree
    ).stdout.split("\0")
    untracked = run_command(
        ["git", "ls-files", "--others", "--exclude-standard", "-z"], worktree
    ).stdout.split("\0")
    return sorted(set(path for path in [*tracked, *untracked] if path))


def _candidate_inventory(worktree: Path, parent: str, commit: str) -> tuple[list[str], list[dict[str, Any]]]:
    output = run_command(
        ["git", "diff", "--name-status", "--no-renames", parent, commit], worktree
    ).stdout
    paths: list[str] = []
    inventory: list[dict[str, Any]] = []
    for line in output.splitlines() if output else []:
        status, path = line.split("\t", 1)
        change = {"A": "added", "M": "modified", "D": "deleted"}.get(status)
        if change is None:
            raise ExecutionError(f"unsupported Candidate change kind {status!r}")
        paths.append(path)
        item: dict[str, Any] = {
            "path": path, "change": change, "mode": None, "git_blob": None,
            "sha256": None, "bytes": None,
        }
        if change != "deleted":
            entry = run_command(["git", "ls-tree", commit, "--", path], worktree).stdout.strip()
            match = re.fullmatch(r"([0-7]{6}) blob ([0-9a-f]{40,64})\t(.+)", entry)
            if match is None or match.group(3) != path:
                raise ExecutionError(f"Candidate path is not a regular Git blob: {path}")
            shown = subprocess.run(
                ["git", "show", f"{commit}:{path}"],
                cwd=worktree,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )
            if shown.returncode != 0:
                raise ExecutionError(
                    f"cannot read Candidate blob {path}: {shown.stderr.decode(errors='replace').strip()}"
                )
            raw = shown.stdout
            item.update({
                "mode": match.group(1), "git_blob": match.group(2),
                "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw),
            })
        inventory.append(item)
    return sorted(paths), sorted(inventory, key=lambda row: row["path"])


def _output_record(path: Path) -> dict[str, Any]:
    return {"bytes": path.stat().st_size, "path": str(path), "sha256": sha256_file(path)}


def _terminate_group(pid: int, *, grace_seconds: float = 3.0) -> None:
    try:
        os.killpg(pid, signal.SIGTERM)
    except (ProcessLookupError, PermissionError):
        return
    deadline = time.monotonic() + grace_seconds
    while time.monotonic() < deadline:
        status = subprocess.run(
            ["ps", "-p", str(pid), "-o", "stat="],
            text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False,
        )
        if status.returncode != 0 or status.stdout.strip().startswith("Z"):
            return
        time.sleep(0.05)
    try:
        os.killpg(pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


def _terminate_descendants(pgid: int) -> None:
    """Do not let a command leave background children after its leader exits."""
    try:
        os.killpg(pgid, signal.SIGTERM)
        time.sleep(0.05)
        os.killpg(pgid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


def _drain_stream(stream: Any, path: Path, max_bytes: int, result: dict[str, bool], key: str) -> None:
    written = 0
    truncated = False
    with path.open("wb") as handle:
        while True:
            chunk = stream.read(64 * 1024)
            if not chunk:
                break
            remaining = max(0, max_bytes - written)
            if remaining:
                handle.write(chunk[:remaining])
                written += min(len(chunk), remaining)
            if len(chunk) > remaining:
                truncated = True
        os.fchmod(handle.fileno(), 0o444)
        handle.flush()
        os.fsync(handle.fileno())
    directory = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
    result[key] = truncated


def public_environment_entries(environment_record: dict[str, Any]) -> list[dict[str, str]]:
    """Encode the public executor profile without leaking run-local paths."""

    variables = environment_record.get("variables")
    if not isinstance(variables, dict) or any(
        not isinstance(name, str) or not isinstance(value, str)
        for name, value in variables.items()
    ):
        raise ExecutionError("executor environment record is malformed")
    if hashlib.sha256(stable_json(variables).encode()).hexdigest() != environment_record.get(
        "sha256"
    ):
        raise ExecutionError("executor environment record digest mismatch")
    return [
        {
            "name": name,
            "value": variables[name],
            "value_sha256": hashlib.sha256(variables[name].encode("utf-8")).hexdigest(),
        }
        for name in sorted(variables)
    ]


def _run_attempt_records(runs_root: Path) -> list[dict[str, Any]]:
    if not runs_root.exists():
        return []
    if runs_root.is_symlink() or not runs_root.is_dir():
        raise ExecutionError("research run registry is not a regular directory")
    records: list[dict[str, Any]] = []
    for run_dir in sorted(runs_root.iterdir()):
        if run_dir.is_symlink() or not run_dir.is_dir():
            raise ExecutionError("research run registry contains an unsafe attempt path")
        receipt_path = run_dir / "receipt.json"
        state_path = run_dir / "state.json"
        parsed: dict[str, dict[str, Any]] = {}
        for label, path in (("receipt", receipt_path), ("state", state_path)):
            if not path.exists():
                continue
            info = path.stat(follow_symlinks=False)
            if (
                path.is_symlink()
                or not stat.S_ISREG(info.st_mode)
                or info.st_nlink != 1
                or info.st_size <= 0
                or info.st_size > MAX_RUN_CONTROL_BYTES
            ):
                raise ExecutionError(f"research {label} residue is not a safe regular file")
            try:
                value = json.loads(
                    path.read_text(encoding="utf-8"),
                    object_pairs_hook=_unique_json_object,
                    parse_constant=_reject_json_constant,
                )
            except (OSError, json.JSONDecodeError, ValueError) as exc:
                raise ExecutionError(
                    f"research {label} residue is malformed; exact recovery is required"
                ) from exc
            if not isinstance(value, dict) or not isinstance(value.get("command_id"), str):
                raise ExecutionError(
                    f"research {label} residue lacks a command identity; recovery is required"
                )
            parsed[label] = value
        if not parsed:
            raise ExecutionError("research run directory has no receipt/state; recovery is required")
        if (
            "receipt" in parsed
            and "state" in parsed
            and parsed["receipt"]["command_id"] != parsed["state"]["command_id"]
        ):
            raise ExecutionError("research receipt/state command identities disagree")
        records.append(parsed["receipt"] if "receipt" in parsed else parsed["state"])
    return records


def _prior_receipt_exists(runs_root: Path, command_id: str) -> bool:
    """Return whether this logical command has already consumed its one shot.

    A main-branch advance does not make an experiment new.  Authority identity is
    still recorded in each receipt, but retry permission is an explicit operator
    choice rather than an accidental consequence of another registration commit.
    """
    for value in _run_attempt_records(runs_root):
        if value.get("execution_mode") == "candidate_readiness":
            continue
        if value.get("command_id") == command_id:
            return True
    return False


def executed_command_ids(coord_home: Path, work_id: str) -> list[str]:
    runs_root = coord_home / "research-runtime-v1" / "runs" / work_id
    command_ids: set[str] = set()
    for value in _run_attempt_records(runs_root):
        if value.get("execution_mode") == "candidate_readiness":
            continue
        command_id = value.get("command_id")
        if isinstance(command_id, str) and command_id:
            command_ids.add(command_id)
    return sorted(command_ids)


def _needs_lean_cache(spec: dict[str, Any]) -> bool:
    scheduling = spec.get("controls", {}).get("scheduling", {})
    return scheduling.get("resource_class") == "formalization"


def _clone_tree_copy_on_write(source: Path, target: Path) -> str:
    """Clone a large cache without silently falling back to a physical copy."""
    attempts = (
        (["cp", "-cR", str(source), str(target)], "clonefile"),
        (["cp", "-a", "--reflink=always", str(source), str(target)], "reflink"),
    )
    failures: list[str] = []
    for argv, method in attempts:
        result = subprocess.run(
            argv,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if result.returncode == 0:
            return method
        failures.append(result.stderr.strip() or f"exit {result.returncode}")
    raise ExecutionError(
        "verified Lean cache cannot be cloned copy-on-write; refusing a physical "
        f"Mathlib copy: {'; '.join(failures)}"
    )


def prepare_lean_cache(
    repo_root: Path, worktree: Path, spec: dict[str, Any]
) -> dict[str, Any]:
    """Seed a formal run from the verified local cache, never from the network."""
    if not _needs_lean_cache(spec):
        return {"status": "not_required"}
    source = repo_root / ".lake"
    target = worktree / ".lake"
    if source.is_symlink() or not source.is_dir():
        raise ExecutionError("formal execution requires a regular verified canonical .lake cache")
    if target.exists() or target.is_symlink():
        raise ExecutionError("isolated formal worktree unexpectedly already contains .lake")
    verifier = repo_root / "ci" / "lean_cache.py"
    before = run_command(
        [sys.executable, "-B", str(verifier), "--repo", str(repo_root), "verify"],
        repo_root,
        check=False,
    )
    if before.returncode != 0:
        raise ExecutionError(
            "canonical Lean cache failed verification: "
            + (before.stderr.strip() or before.stdout.strip() or f"exit {before.returncode}")
        )
    method = _clone_tree_copy_on_write(source, target)
    after = run_command(
        [sys.executable, "-B", str(verifier), "--repo", str(worktree), "verify"],
        worktree,
        check=False,
    )
    if after.returncode != 0:
        raise ExecutionError(
            "copy-on-write Lean cache failed isolated verification: "
            + (after.stderr.strip() or after.stdout.strip() or f"exit {after.returncode}")
        )
    return {
        "clone_method": method,
        "source_verification": before.stdout.strip(),
        "status": "verified_copy_on_write",
        "worktree_verification": after.stdout.strip(),
    }


def seal_candidate(
    *,
    worktree: Path,
    spec: dict[str, Any],
    command: dict[str, Any],
    authority_commit: str,
    authority_tree: str,
    actor: str,
    session_id: str,
    context_sha256: str,
    command_outcome: str,
    exit_code: int | None,
    stdout_path: Path,
    stderr_path: Path,
    actual_environment: dict[str, Any],
) -> dict[str, Any]:
    """Seal and publish one honest single-command Candidate.

    Multi-command work needs a group executor so every receipt can be committed in
    one Candidate tree.  Declining that case is safer than inventing cross-run
    custody.
    """
    if len(spec.get("exact_commands", [])) != 1:
        return {
            "status": "deferred",
            "reason": "multi_command_work_requires_group_executor",
        }
    receipt_root = _candidate_receipt_root(spec)
    if receipt_root is None:
        return {
            "status": "deferred",
            "reason": "exactly_one_dedicated_receipt_write_root_required",
        }
    if command_outcome not in {"passed", "failed", "timeout", "stopped"}:
        return {"status": "deferred", "reason": "command_did_not_reach_a_sealable_outcome"}
    if actual_environment.get("sha256") != command.get("environment_sha256"):
        return {
            "status": "deferred",
            "reason": "actual_environment_does_not_match_registered_environment",
        }

    write_roots = sorted(set(str(path) for path in spec["scope"]["write_paths"]))
    escaped = [path for path in _changed_paths(worktree) if not _path_within(path, write_roots)]
    if escaped:
        raise ExecutionError(f"Candidate changes escape registered write scope: {escaped}")

    normalized_exit = (
        exit_code if isinstance(exit_code, int) and 0 <= exit_code <= 255
        else 124 if command_outcome == "timeout"
        else 130 if command_outcome == "stopped"
        else 1
    )
    stdout = _output_record(stdout_path)
    stderr = _output_record(stderr_path)
    receipt_relative = _focused_receipt_relative_path(receipt_root, spec, command)
    receipt_file = worktree / receipt_relative
    focused_record = {
        "actual_environment": actual_environment,
        "argv": command["argv"],
        "authority_commit": authority_commit,
        "authority_tree": authority_tree,
        "command_id": command["command_id"],
        "command_outcome": command_outcome,
        "cwd": command["cwd"],
        "exit_code": normalized_exit,
        "expected_environment_sha256": command["environment_sha256"],
        "passed": normalized_exit == 0,
        "producer": {
            "actor_id": actor,
            "context_sha256": context_sha256,
            "role": "producer",
            "session_id": session_id,
        },
        "receipt_kind": "focused_command_receipt_v1",
        "schema_version": 1,
        "stderr": {key: stderr[key] for key in ("bytes", "sha256")},
        "stdout": {key: stdout[key] for key in ("bytes", "sha256")},
        "work_id": spec["work_id"],
        "work_spec_sha256": spec["object_sha256"],
    }
    atomic_json(receipt_file, focused_record, exclusive=True)

    escaped = [path for path in _changed_paths(worktree) if not _path_within(path, write_roots)]
    if escaped:
        raise ExecutionError(f"Candidate changes escape registered write scope: {escaped}")
    candidate_paths = _changed_paths(worktree)
    if candidate_paths:
        run_command(["git", "add", "-A", "--", *candidate_paths], worktree)
    staged = run_command(["git", "diff", "--cached", "--name-only", "-z"], worktree).stdout
    if not staged:
        raise ExecutionError("Candidate has no staged source or evidence")
    run_command(
        ["git", "commit", "-m", f"research: candidate {spec['work_id']} {command['command_id']}"],
        worktree,
    )
    candidate_commit = run_command(["git", "rev-parse", "HEAD"], worktree).stdout.strip()
    candidate_tree = run_command(["git", "rev-parse", "HEAD^{tree}"], worktree).stdout.strip()
    changed_paths, inventory = _candidate_inventory(worktree, authority_commit, candidate_commit)
    receipt_raw = receipt_file.read_bytes()
    candidate: dict[str, Any] = {
        "candidate_commit": candidate_commit,
        "candidate_tree": candidate_tree,
        "changed_paths": changed_paths,
        "clean_main_seal": {
            "candidate_parent_commit": authority_commit,
            "candidate_parent_tree": authority_tree,
            "is_clean": True,
            "main_commit": authority_commit,
            "main_tree": authority_tree,
            "status_porcelain_bytes": 0,
            "status_porcelain_sha256": hashlib.sha256(b"").hexdigest(),
        },
        "content_inventory": inventory,
        "display_id": spec["display_id"],
        "focused_receipts": [{
            "argv_sha256": hashlib.sha256(stable_json(command["argv"]).encode()).hexdigest(),
            "command_id": command["command_id"],
            "environment_sha256": command["environment_sha256"],
            "exit_code": normalized_exit,
            "passed": normalized_exit == 0,
            "receipt_bytes": len(receipt_raw),
            "receipt_path": receipt_relative,
            "receipt_sha256": hashlib.sha256(receipt_raw).hexdigest(),
            "stderr_bytes": stderr["bytes"],
            "stderr_sha256": stderr["sha256"],
            "stdout_bytes": stdout["bytes"],
            "stdout_sha256": stdout["sha256"],
        }],
        "object_sha256": "",
        "object_type": "candidate",
        "predecessor_digests": [spec["object_sha256"]],
        "prepublication_commit": candidate_commit,
        "prepublication_tree": candidate_tree,
        "producer": {
            "actor_id": actor,
            "context_sha256": context_sha256,
            "role": "producer",
            "session_id": session_id,
        },
        "schema_version": 2,
        "work_id": spec["work_id"],
        "work_spec_generation": spec["generation"],
        "work_spec_sha256": spec["object_sha256"],
    }
    preimage = dict(candidate)
    preimage.pop("object_sha256")
    candidate["object_sha256"] = hashlib.sha256(stable_json(preimage).encode()).hexdigest()
    publication_raw = foundation_input(
        worktree,
        "lm-work-object-publish",
        "--record-file",
        "-",
        input_text=stable_json(candidate),
    ).stdout
    try:
        publication = json.loads(publication_raw)
        published = publication["path"]
    except (json.JSONDecodeError, KeyError, TypeError) as exc:
        raise ExecutionError("Candidate publication returned no valid path") from exc
    if not isinstance(published, str) or not published:
        raise ExecutionError("Candidate publication returned no valid path")
    run_command(["git", "add", "--", published], worktree)
    run_command(
        ["git", "commit", "-m", f"research: publish Candidate {spec['work_id']}"],
        worktree,
    )
    return {
        "candidate_commit": candidate_commit,
        "candidate_object_sha256": candidate["object_sha256"],
        "candidate_tree": candidate_tree,
        "object_path": published,
        "publication_commit": run_command(["git", "rev-parse", "HEAD"], worktree).stdout.strip(),
        "status": "published",
    }


def execute_once(
    *,
    repo_root: Path,
    coord_home: Path,
    spec: dict[str, Any],
    command: dict[str, Any],
    authority_commit: str,
    authority_tree: str,
    actor: str,
    provider: str,
    model: str,
    context_sha256: str,
    timeout_seconds: float,
    max_output_bytes: int,
    min_free_bytes: int,
    allow_new_attempt: bool,
    seal_candidate_after_run: bool = True,
    scientific_readiness: bool = False,
) -> tuple[int, dict[str, Any]]:
    timeout_ceiling = 172800 if spec.get("gate") == "scientific" else 86400
    custody_ttl_ceiling = 49.0 if spec.get("gate") == "scientific" else 24.0
    if timeout_seconds <= 0 or timeout_seconds > timeout_ceiling:
        raise ExecutionError(
            f"timeout must be > 0 and <= {timeout_ceiling} seconds for this gate"
        )
    if max_output_bytes < 1024 or max_output_bytes > 1024**3:
        raise ExecutionError("output limit must be between 1 KiB and 1 GiB per stream")
    if min_free_bytes < 0:
        raise ExecutionError("minimum free disk must not be negative")
    if spec.get("gate") == "scientific" and seal_candidate_after_run and not scientific_readiness:
        raise ExecutionError(
            "scientific execution requires --no-seal-candidate and a pre-existing "
            "independent Candidate"
        )
    if scientific_readiness and (
        spec.get("gate") != "scientific" or not seal_candidate_after_run
    ):
        raise ExecutionError("scientific readiness requires a scientific Candidate-producing run")
    if spec.get("gate") == "scientific" and allow_new_attempt:
        raise ExecutionError("scientific execution is one-shot; retry override is forbidden")
    if spec.get("gate") == "scientific" and max_output_bytes > SCIENTIFIC_MAX_STREAM_BYTES:
        raise ExecutionError(
            "scientific stream limit exceeds the result publisher's fixed ceiling"
        )
    formal_environment = _needs_lean_cache(spec)
    expected_environment_record = safe_environment_profile(formal=formal_environment)
    if (
        spec.get("gate") == "scientific"
        and expected_environment_record.get("sha256")
        != command.get("environment_sha256")
    ):
        raise ExecutionError(
            "scientific environment contract mismatch; refusing to launch or consume a lease"
        )
    if min(shutil.disk_usage(repo_root).free, shutil.disk_usage(tempfile.gettempdir()).free) < min_free_bytes:
        raise ExecutionError("insufficient free disk for an isolated execution worktree")

    work_id = spec["work_id"]
    command_id = command["command_id"]
    runs_root = coord_home / "research-runtime-v1" / "runs" / work_id
    if not allow_new_attempt and _prior_receipt_exists(runs_root, command_id):
        raise ExecutionError(
            "this command already has a receipt; a main advance does not reset one-shot custody; "
            "an explicit --allow-new-attempt is required"
        )

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    nonce = secrets.token_hex(4)
    command_slug = re.sub(r"[^a-z0-9]+", "-", command_id.lower()).strip("-")[:24] or "command"
    run_id = f"{stamp}-{work_id[-8:]}-{command_slug}-{nonce}"
    run_dir = runs_root / run_id
    run_dir.mkdir(mode=0o700, parents=True, exist_ok=False)
    worktree = Path(tempfile.gettempdir()) / "foundation-research-runs" / run_id / "worktree"
    branch = f"codex/run-{work_id[-8:]}-{stamp.lower()}-{nonce}"
    stdout_path, stderr_path = run_dir / "stdout.txt", run_dir / "stderr.txt"
    state_path, receipt_path = run_dir / "state.json", run_dir / "receipt.json"
    stop_path = run_dir / "stop-request.json"
    session_role = (
        "builder"
        if scientific_readiness
        else "executor"
        if spec.get("gate") == "scientific"
        else "builder"
    )
    session_id: str | None = None
    activity_started = False
    process: subprocess.Popen[Any] | None = None
    started_at = now()
    started_clock = time.monotonic()
    usage_before = resource.getrusage(resource.RUSAGE_CHILDREN)
    outcome, exit_code, term_signal = "launch_error", None, None
    # No cleanup is owed until the corresponding custody object exists.  This
    # keeps a cache/preflight failure a launch_error instead of mislabelling it
    # as a custody failure.
    cleanup: dict[str, Any] = {"activity_stopped": True, "handoff": True, "errors": []}
    candidate_seal: dict[str, Any] = {"status": "not_attempted"}
    lifecycle_errors: list[str] = []
    environment, environment_record = safe_environment(
        run_dir, formal=formal_environment
    )
    if environment_record != expected_environment_record:  # pragma: no cover - invariant
        raise ExecutionError("execution environment profile changed during materialization")
    lean_cache: dict[str, Any] = {"status": "not_prepared"}
    output_truncated = {"stdout": False, "stderr": False}

    atomic_json(state_path, {
        "authority_commit": authority_commit, "branch": branch, "command_id": command_id,
        "run_id": run_id, "stage": "preparing", "work_id": work_id,
        "worktree": str(worktree),
    }, exclusive=True)
    try:
        worktree.parent.mkdir(mode=0o700, parents=True, exist_ok=False)
        run_command(
            ["git", "worktree", "add", "-b", branch, str(worktree), authority_commit],
            repo_root,
        )
        lean_cache = prepare_lean_cache(repo_root, worktree, spec)
        write_scope = sorted(set(spec.get("scope", {}).get("write_paths", [])))
        if not write_scope:
            raise ExecutionError("registered execution requires at least one explicit write path")
        session_args = [
            "session-start", "--actor", actor, "--provider", provider, "--model", model,
            "--packet", "LM-CORE-RIG", "--role", session_role, "--mode", "write",
            "--ttl-hours", str(
                max(1.0, min(custody_ttl_ceiling, timeout_seconds / 3600 + 1))
            ),
        ]
        for path in write_scope:
            session_args.extend(["--path", path])
        # The same producer session publishes the Candidate after committing
        # the registered output and focused receipt. Lease that exact object
        # namespace up front so a truthful publication does not make terminal
        # handoff look like a scope escape.
        if seal_candidate_after_run:
            session_args.extend([
                "--path", f"program/living_mind/work_objects/{work_id}/candidate",
            ])
        session_result = foundation(worktree, *session_args)
        session_id = session_result.stdout.splitlines()[0].strip()
        cleanup["handoff"] = False
        foundation(
            worktree, "lm-work-activity-start", "--work", work_id,
            "--object-sha", spec["object_sha256"], "--actor", actor,
            "--session", session_id, "--state", "running",
            "--ttl-hours", str(
                max(1.0, min(custody_ttl_ceiling, timeout_seconds / 3600 + 1))
            ),
        )
        activity_started = True
        cleanup["activity_stopped"] = False
        cwd = (worktree / command["cwd"]).resolve()
        if worktree.resolve() not in (cwd, *cwd.parents) or not cwd.is_dir():
            raise ExecutionError(f"registered cwd escapes or is absent: {command['cwd']}")
        process = subprocess.Popen(
            command["argv"], cwd=cwd, env=environment,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True,
        )
        assert process.stdout is not None and process.stderr is not None
        observed_process_start = subprocess.run(
            ["ps", "-p", str(process.pid), "-o", "lstart="],
            text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False,
        ).stdout.strip()
        observed_process_start_sha256 = (
            hashlib.sha256(observed_process_start.encode()).hexdigest()
            if observed_process_start else None
        )
        stdout_thread = threading.Thread(
            target=_drain_stream,
            args=(process.stdout, stdout_path, max_output_bytes, output_truncated, "stdout"),
            daemon=True,
        )
        stderr_thread = threading.Thread(
            target=_drain_stream,
            args=(process.stderr, stderr_path, max_output_bytes, output_truncated, "stderr"),
            daemon=True,
        )
        stdout_thread.start()
        stderr_thread.start()
        try:
            atomic_json(state_path, {
                "authority_commit": authority_commit, "branch": branch, "command_id": command_id,
                "pid": process.pid, "process_start_sha256": observed_process_start_sha256,
                "run_id": run_id,
                "session_id": session_id,
                "stage": "running", "started_at": started_at, "work_id": work_id,
                "worktree": str(worktree),
            })
            try:
                exit_code = process.wait(timeout=timeout_seconds)
                if stop_path.exists():
                    outcome = "stopped"
                elif exit_code == 0:
                    outcome = "passed"
                else:
                    outcome = "failed"
            except subprocess.TimeoutExpired:
                outcome = "timeout"
                _terminate_group(process.pid)
                exit_code = process.wait()
            except KeyboardInterrupt:
                outcome = "stopped"
                _terminate_group(process.pid)
                exit_code = process.wait()
        finally:
            if process.poll() is not None:
                _terminate_descendants(process.pid)
            stdout_thread.join(timeout=5)
            stderr_thread.join(timeout=5)
            process.stdout.close()
            process.stderr.close()
        if isinstance(exit_code, int) and exit_code < 0:
            term_signal = -exit_code
        if seal_candidate_after_run and session_id:
            try:
                candidate_seal = seal_candidate(
                    worktree=worktree,
                    spec=spec,
                    command=command,
                    authority_commit=authority_commit,
                    authority_tree=authority_tree,
                    actor=actor,
                    session_id=session_id,
                    context_sha256=context_sha256,
                    command_outcome=outcome,
                    exit_code=exit_code,
                    stdout_path=stdout_path,
                    stderr_path=stderr_path,
                    actual_environment=environment_record,
                )
            except (ExecutionError, OSError, subprocess.SubprocessError) as exc:
                candidate_seal = {"status": "error", "reason": str(exc)}
                lifecycle_errors.append(str(exc))
    except (ExecutionError, OSError, subprocess.SubprocessError) as exc:
        cleanup["errors"].append(str(exc))
        if process and process.poll() is None:
            _terminate_group(process.pid)
            exit_code = process.wait()
    finally:
        if activity_started and session_id:
            result = foundation(
                worktree, "lm-work-activity-stop", "--work", work_id,
                "--object-sha", spec["object_sha256"], "--actor", actor,
                "--session", session_id, check=False,
            )
            cleanup["activity_stopped"] = result.returncode == 0
            if result.returncode:
                cleanup["errors"].append(result.stderr.strip() or "activity stop failed")
        if session_id:
            handoff_outcome = "candidate_error" if lifecycle_errors else outcome
            result = foundation(
                worktree, "handoff", "--session", session_id,
                "--status", "complete" if handoff_outcome == "passed" else "failed",
                "--summary", f"researchctl run {run_id}: {handoff_outcome}",
                "--validation", f"command={command_id}", check=False,
            )
            cleanup["handoff"] = result.returncode == 0
            if result.returncode == 0:
                cleanup["handoff_event"] = result.stdout.strip()
                event = worktree / result.stdout.strip()
                if event.is_file():
                    committed = run_command(
                        ["git", "add", "--", result.stdout.strip()], worktree, check=False
                    )
                    if committed.returncode == 0:
                        committed = run_command(
                            ["git", "commit", "-m", f"research: close execution {run_id}"],
                            worktree,
                            check=False,
                        )
                    cleanup["handoff_event_committed"] = committed.returncode == 0
                    if committed.returncode != 0:
                        lifecycle_errors.append(
                            committed.stderr.strip() or "handoff event commit failed"
                        )
            if result.returncode:
                cleanup["errors"].append(result.stderr.strip() or "handoff failed")

    finished_at = now()
    usage_after = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu_seconds = max(
        0.0,
        (usage_after.ru_utime + usage_after.ru_stime)
        - (usage_before.ru_utime + usage_before.ru_stime),
    )
    peak_rss_bytes = int(usage_after.ru_maxrss)
    if sys.platform != "darwin":
        peak_rss_bytes *= 1024
    command_outcome = outcome
    if not cleanup["activity_stopped"] or not cleanup["handoff"] or cleanup["errors"]:
        outcome = "custody_error"
    elif lifecycle_errors:
        outcome = "candidate_error"
    git_status = []
    final_commit = final_tree = None
    if worktree.exists():
        status_result = run_command(["git", "status", "--porcelain"], worktree, check=False)
        git_status = status_result.stdout.splitlines()
        final_commit = run_command(["git", "rev-parse", "HEAD"], worktree).stdout.strip()
        final_tree = run_command(["git", "rev-parse", "HEAD^{tree}"], worktree).stdout.strip()
    receipt = {
        "actual_environment": environment_record,
        "argv": command["argv"],
        "authority_commit": authority_commit,
        "authority_tree": authority_tree,
        "branch": branch,
        "candidate_seal": candidate_seal,
        "cleanup": cleanup,
        "command_outcome": command_outcome,
        "command_id": command_id,
        "credit": False,
        "cwd": command["cwd"],
        "duration_seconds": round(time.monotonic() - started_clock, 6),
        "execution_mode": (
            "candidate_readiness"
            if scientific_readiness
            else "scientific_execution"
            if spec.get("gate") == "scientific"
            else "engineering_execution"
        ),
        "executor": {
            "actor_id": actor,
            "context_sha256": context_sha256,
            "execution_id": run_id,
            "role": session_role,
            "session_id": session_id,
        },
        "exit_code": exit_code,
        "expected_environment_sha256": command["environment_sha256"],
        "finished_at": finished_at,
        "git_status": git_status,
        "lifecycle_errors": lifecycle_errors,
        "lean_cache": lean_cache,
        "model": model,
        "outcome": outcome,
        "provider": provider,
        "receipt_kind": "operational_execution_v2",
        "resources": {
            "cpu_seconds": round(cpu_seconds, 6),
            "peak_rss_bytes": peak_rss_bytes,
            "wall_seconds": round(time.monotonic() - started_clock, 6),
        },
        "run_id": run_id,
        "schema_version": 2,
        "session_id": session_id,
        "signal": term_signal,
        "source_commit_after": final_commit,
        "source_tree_after": final_tree,
        "started_at": started_at,
        "stderr": _output_record(stderr_path) if stderr_path.exists() else None,
        "stderr_truncated": output_truncated["stderr"],
        "stdout": _output_record(stdout_path) if stdout_path.exists() else None,
        "stdout_truncated": output_truncated["stdout"],
        "timeout_seconds": timeout_seconds,
        "work_id": work_id,
        "work_spec_sha256": spec["object_sha256"],
        "worktree": str(worktree),
    }
    receipt_sha = hashlib.sha256(stable_json(receipt).encode()).hexdigest()
    receipt["receipt_sha256"] = receipt_sha
    atomic_json(receipt_path, receipt, exclusive=True)
    seal_readonly(receipt_path)
    atomic_json(state_path, {
        "command_id": command_id, "outcome": outcome, "receipt": str(receipt_path),
        "run_id": run_id, "stage": "finished", "work_id": work_id,
        "worktree": str(worktree),
    })
    code = 0 if outcome == "passed" else 124 if outcome == "timeout" else 130 if outcome == "stopped" else 1
    return code, receipt


def execution_status(coord_home: Path, work_id: str | None = None) -> list[dict[str, Any]]:
    root = coord_home / "research-runtime-v1" / "runs"
    if not root.is_dir():
        return []
    work_dirs = [root / work_id] if work_id else sorted(path for path in root.iterdir() if path.is_dir())
    values = []
    for work_dir in work_dirs:
        if not work_dir.is_dir():
            continue
        for run_dir in sorted((path for path in work_dir.iterdir() if path.is_dir()), reverse=True):
            source = run_dir / "receipt.json" if (run_dir / "receipt.json").exists() else run_dir / "state.json"
            try:
                value = json.loads(source.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            values.append(value)
    return values


def stop_execution(coord_home: Path, work_id: str, run_id: str | None, actor: str, reason: str) -> dict[str, Any]:
    if not actor.strip() or not reason.strip():
        raise ExecutionError("stop requires a nonempty actor and reason")
    active = [row for row in execution_status(coord_home, work_id) if row.get("stage") == "running"]
    if run_id:
        active = [row for row in active if row.get("run_id") == run_id]
    if len(active) != 1:
        raise ExecutionError(f"expected exactly one active run, found {len(active)}")
    state = active[0]
    selected = state["run_id"]
    run_dir = coord_home / "research-runtime-v1" / "runs" / work_id / selected
    request = {
        "actor": actor, "at": now(), "reason": reason, "run_id": selected,
        "schema_version": 1, "work_id": work_id,
    }
    request["request_sha256"] = hashlib.sha256(stable_json(request).encode()).hexdigest()
    process = subprocess.run(
        ["ps", "-p", str(state["pid"]), "-o", "lstart="],
        text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False,
    )
    expected = state.get("process_start_sha256")
    actual = hashlib.sha256(process.stdout.strip().encode()).hexdigest()
    if process.returncode != 0 or not expected or actual != expected:
        raise ExecutionError("active run PID no longer matches its registered executable")
    atomic_json(run_dir / "stop-request.json", request, exclusive=True)
    _terminate_group(int(state["pid"]))
    return request
