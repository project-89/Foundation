#!/usr/bin/env python3
"""Launch one Claude Code worker with only the Foundation MCP tool surface.

Install this reviewed file outside every worker-writable tree and invoke it with
Python ``-I``.  Parallax may own the PTY and execution identifier, but may not
alter this argv.
"""

from __future__ import annotations

import hashlib
import fcntl
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
TOOLS = (
    "mcp__foundation_living_mind__foundation_status",
    "mcp__foundation_living_mind__experiment_context",
    "mcp__foundation_living_mind__work_claim",
    "mcp__foundation_living_mind__intake_record",
    "mcp__foundation_living_mind__source_read",
    "mcp__foundation_living_mind__source_search",
    "mcp__foundation_living_mind__patch_apply",
    "mcp__foundation_living_mind__registered_run",
    "mcp__foundation_living_mind__formal_candidate_seal",
    "mcp__foundation_living_mind__formal_candidate_check",
    "mcp__foundation_living_mind__work_release",
)
MCP_ENVIRONMENT = frozenset({
    "FOUNDATION_SESSION_ID",
    "FOUNDATION_WORK_ID",
    "FOUNDATION_CONTEXT_SHA256",
    "PARALLAX_EXECUTION_ID",
    "FOUNDATION_ROOT",
    "FOUNDATION_MCP_PYTHON_SHA256",
    "FOUNDATION_MCP_LAUNCHER_SHA256",
    "FOUNDATION_MCP_SERVER_SHA256",
    "FOUNDATION_CONTROL_SHA256",
    "FOUNDATION_MCP_LOCK_SHA256",
    "FOUNDATION_GIT_BIN",
    "FOUNDATION_GIT_SHA256",
    "FOUNDATION_RG_BIN",
    "FOUNDATION_RG_SHA256",
    "FOUNDATION_WORKER_MODEL",
    "FOUNDATION_WORKER_EFFORT",
})


def required(name: str) -> str:
    value = os.environ.get(name, "")
    if not value:
        raise SystemExit(f"missing trusted Claude launch binding {name}")
    return value


def pinned_file(path_text: str, digest_name: str, *, executable: bool = False) -> Path:
    raw = Path(path_text)
    if not raw.is_absolute():
        raise SystemExit(f"{path_text!r} is not an absolute path")
    path = raw.resolve()
    if not path.is_file() or (executable and not os.access(path, os.X_OK)):
        raise SystemExit(f"trusted Claude launch input is unavailable: {path}")
    expected = required(digest_name)
    if not SHA256_RE.fullmatch(expected):
        raise SystemExit(f"malformed trusted Claude launch digest {digest_name}")
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f"trusted Claude launch digest mismatch for {path}")
    return path


def acquire_execution_fence(directory_text: str, execution_id: str) -> int:
    """Hold one host-enforced lock for the complete one-shot worker lifetime."""
    directory = Path(directory_text)
    if (
        not directory.is_absolute()
        or directory.is_symlink()
        or not directory.is_dir()
        or directory.resolve() != directory
    ):
        raise SystemExit("execution fence directory must be one canonical directory")
    directory_stat = directory.stat()
    if directory_stat.st_uid != os.getuid() or directory_stat.st_mode & 0o077:
        raise SystemExit("execution fence directory must be current-user-owned mode 0700")
    name = hashlib.sha256(execution_id.encode("utf-8")).hexdigest() + ".lock"
    flags = os.O_RDWR | os.O_CREAT
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        descriptor = os.open(directory / name, flags, 0o600)
    except OSError as exc:
        raise SystemExit(f"cannot open execution fence: {exc}") from exc
    try:
        metadata = os.fstat(descriptor)
        if (
            not stat.S_ISREG(metadata.st_mode)
            or metadata.st_uid != os.getuid()
            or metadata.st_nlink != 1
            or stat.S_IMODE(metadata.st_mode) != 0o600
        ):
            raise SystemExit("execution fence is not one current-user-owned mode-0600 file")
        try:
            fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise SystemExit(f"execution id is already owned: {execution_id}") from exc
        holder = json.dumps(
            {"execution_id": execution_id, "launcher_pid": os.getpid()},
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8") + b"\n"
        os.ftruncate(descriptor, 0)
        os.write(descriptor, holder)
        os.fsync(descriptor)
        return descriptor
    except BaseException:
        os.close(descriptor)
        raise


def main() -> int:
    if not sys.flags.isolated:
        raise SystemExit("trusted Claude launcher requires Python isolated mode (-I)")
    claude = pinned_file(
        required("FOUNDATION_CLAUDE_BIN"),
        "FOUNDATION_CLAUDE_BIN_SHA256",
        executable=True,
    )
    config = pinned_file(
        required("FOUNDATION_CLAUDE_MCP_CONFIG"),
        "FOUNDATION_CLAUDE_MCP_CONFIG_SHA256",
    )
    try:
        config_value = json.loads(config.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"trusted Claude MCP config is invalid JSON: {exc}") from exc
    if set(config_value) != {"mcpServers"} or set(config_value["mcpServers"]) != {
        "foundation_living_mind"
    }:
        raise SystemExit("trusted Claude config must contain exactly one Foundation MCP server")
    server = config_value["mcpServers"]["foundation_living_mind"]
    if (
        not isinstance(server, dict)
        or set(server) != {"type", "command", "args", "env"}
        or server.get("type") != "stdio"
        or not isinstance(server.get("command"), str)
        or not Path(server["command"]).is_absolute()
        or not isinstance(server.get("args"), list)
        or len(server["args"]) != 2
        or server["args"][0] != "-I"
        or not isinstance(server["args"][1], str)
        or not Path(server["args"][1]).is_absolute()
        or not isinstance(server.get("env"), dict)
        or set(server["env"]) != MCP_ENVIRONMENT
    ):
        raise SystemExit("trusted Claude config has an unexpected server or environment shape")
    pinned_file(
        server["command"],
        "FOUNDATION_MCP_PYTHON_SHA256",
        executable=True,
    )
    pinned_file(server["args"][1], "FOUNDATION_MCP_LAUNCHER_SHA256")
    execution_id = server["env"]["PARALLAX_EXECUTION_ID"]
    if (
        not isinstance(execution_id, str)
        or not 1 <= len(execution_id.encode("utf-8")) <= 128
        or any(ord(character) < 33 or ord(character) == 127 for character in execution_id)
    ):
        raise SystemExit("trusted Claude config carries an invalid execution id")
    model = required("FOUNDATION_CLAUDE_MODEL")
    if len(model.encode("utf-8")) > 128 or any(ord(character) < 33 for character in model):
        raise SystemExit("FOUNDATION_CLAUDE_MODEL is invalid")
    effort = required("FOUNDATION_CLAUDE_EFFORT")
    if effort not in {"low", "medium", "high", "xhigh", "max"}:
        raise SystemExit("FOUNDATION_CLAUDE_EFFORT is invalid")
    if server["env"]["FOUNDATION_WORKER_MODEL"] != model:
        raise SystemExit("Claude model differs from the Foundation session binding")
    if server["env"]["FOUNDATION_WORKER_EFFORT"] != effort:
        raise SystemExit("Claude effort differs from the Foundation execution binding")
    fence_descriptor = acquire_execution_fence(
        required("FOUNDATION_EXECUTION_FENCE_DIR"), execution_id
    )
    argv = [
        str(claude),
        "--print",
        "--bare",
        "--tools", "",
        "--disable-slash-commands",
        "--no-chrome",
        "--strict-mcp-config",
        "--mcp-config", str(config),
        "--allowedTools", ",".join(TOOLS),
        "--model", model,
        "--effort", effort,
        "--permission-mode", "dontAsk",
        "--no-session-persistence",
    ]
    allowed_environment = {
        "HOME",
        "TMPDIR",
        "LANG",
        "LC_ALL",
        "TERM",
        "COLORTERM",
        "NO_COLOR",
        "USER",
        "LOGNAME",
        "ANTHROPIC_API_KEY",
        "ANTHROPIC_AUTH_TOKEN",
        "CLAUDE_CODE_OAUTH_TOKEN",
        "SSL_CERT_FILE",
        "SSL_CERT_DIR",
        "HTTPS_PROXY",
        "HTTP_PROXY",
        "ALL_PROXY",
        "NO_PROXY",
    }
    child_environment = {
        name: value
        for name, value in os.environ.items()
        if name in allowed_environment
    }
    child_environment["PATH"] = "/usr/bin:/bin"
    try:
        return subprocess.call(argv, env=child_environment)
    finally:
        fcntl.flock(fence_descriptor, fcntl.LOCK_UN)
        os.close(fence_descriptor)


if __name__ == "__main__":
    raise SystemExit(main())
