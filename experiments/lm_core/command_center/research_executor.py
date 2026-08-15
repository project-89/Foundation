"""One-shot, non-retrying execution broker for registered Living Mind work."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import signal
import subprocess
import tempfile
import threading
import time
from typing import Any


class ExecutionError(RuntimeError):
    pass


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


def run_command(argv: list[str], cwd: Path, *, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        argv, cwd=cwd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False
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


def safe_environment(run_dir: Path) -> tuple[dict[str, str], dict[str, Any]]:
    home = run_dir / "home"
    temp = run_dir / "tmp"
    home.mkdir(mode=0o700, exist_ok=True)
    temp.mkdir(mode=0o700, exist_ok=True)
    environment = {
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_TERMINAL_PROMPT": "0",
        "HOME": str(home),
        "LANG": "C",
        "LC_ALL": "C",
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONHASHSEED": "0",
        "TMPDIR": str(temp),
        "TZ": "UTC",
    }
    public = {
        key: ("$RUN_HOME" if key == "HOME" else "$RUN_TMP" if key == "TMPDIR" else value)
        for key, value in environment.items()
    }
    return environment, {
        "variables": public,
        "sha256": hashlib.sha256(stable_json(public).encode()).hexdigest(),
    }


def _foundationctl(worktree: Path) -> Path:
    override = os.environ.get("FOUNDATIONCTL")
    return Path(override).resolve() if override else worktree / "foundationctl"


def foundation(worktree: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return run_command([str(_foundationctl(worktree)), *args], worktree, check=check)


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
    result[key] = truncated


def _prior_receipt_exists(runs_root: Path, command_id: str, authority_commit: str) -> bool:
    for path in runs_root.glob("*/receipt.json"):
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if value.get("command_id") == command_id and value.get("authority_commit") == authority_commit:
            return True
    return False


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
    timeout_seconds: float,
    max_output_bytes: int,
    min_free_bytes: int,
    allow_new_attempt: bool,
) -> tuple[int, dict[str, Any]]:
    if timeout_seconds <= 0 or timeout_seconds > 86400:
        raise ExecutionError("timeout must be > 0 and <= 86400 seconds")
    if max_output_bytes < 1024 or max_output_bytes > 1024**3:
        raise ExecutionError("output limit must be between 1 KiB and 1 GiB per stream")
    if min_free_bytes < 0:
        raise ExecutionError("minimum free disk must not be negative")
    if min(shutil.disk_usage(repo_root).free, shutil.disk_usage(tempfile.gettempdir()).free) < min_free_bytes:
        raise ExecutionError("insufficient free disk for an isolated execution worktree")

    work_id = spec["work_id"]
    command_id = command["command_id"]
    runs_root = coord_home / "research-runtime-v1" / "runs" / work_id
    if not allow_new_attempt and _prior_receipt_exists(runs_root, command_id, authority_commit):
        raise ExecutionError(
            "this command already has a receipt at the current authority; "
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
    session_id: str | None = None
    activity_started = False
    process: subprocess.Popen[Any] | None = None
    started_at = now()
    started_clock = time.monotonic()
    outcome, exit_code, term_signal = "launch_error", None, None
    cleanup: dict[str, Any] = {"activity_stopped": False, "handoff": False, "errors": []}
    environment, environment_record = safe_environment(run_dir)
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
        write_scope = sorted(set(spec.get("scope", {}).get("write_paths", [])))
        if not write_scope:
            raise ExecutionError("registered execution requires at least one explicit write path")
        session_args = [
            "session-start", "--actor", actor, "--provider", provider, "--model", model,
            "--packet", "LM-CORE-RIG", "--role", "builder", "--mode", "write",
            "--ttl-hours", str(max(1.0, min(24.0, timeout_seconds / 3600 + 1))),
        ]
        for path in write_scope:
            session_args.extend(["--path", path])
        session_result = foundation(worktree, *session_args)
        session_id = session_result.stdout.splitlines()[0].strip()
        foundation(
            worktree, "lm-work-activity-start", "--work", work_id,
            "--object-sha", spec["object_sha256"], "--actor", actor,
            "--session", session_id, "--state", "running",
            "--ttl-hours", str(max(1.0, min(24.0, timeout_seconds / 3600 + 1))),
        )
        activity_started = True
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
            result = foundation(
                worktree, "handoff", "--session", session_id,
                "--status", "complete" if outcome == "passed" else "failed",
                "--summary", f"researchctl run {run_id}: {outcome}",
                "--validation", f"command={command_id}", check=False,
            )
            cleanup["handoff"] = result.returncode == 0
            if result.returncode == 0:
                cleanup["handoff_event"] = result.stdout.strip()
            if result.returncode:
                cleanup["errors"].append(result.stderr.strip() or "handoff failed")

    finished_at = now()
    command_outcome = outcome
    if not cleanup["activity_stopped"] or not cleanup["handoff"] or cleanup["errors"]:
        outcome = "custody_error"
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
        "cleanup": cleanup,
        "command_outcome": command_outcome,
        "command_id": command_id,
        "credit": False,
        "cwd": command["cwd"],
        "duration_seconds": round(time.monotonic() - started_clock, 6),
        "exit_code": exit_code,
        "expected_environment_sha256": command["environment_sha256"],
        "finished_at": finished_at,
        "git_status": git_status,
        "outcome": outcome,
        "receipt_kind": "operational_execution_v1",
        "run_id": run_id,
        "schema_version": 1,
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
