#!/usr/bin/env python3
"""Launch one Claude Code worker with only the Foundation MCP tool surface.

Install this reviewed file outside every worker-writable tree and invoke it with
Python ``-I``.  Parallax may own the PTY and execution identifier, but may not
alter this argv.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import sys


SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
TOOLS = (
    "mcp__foundation_living_mind__foundation_status",
    "mcp__foundation_living_mind__experiment_context",
    "mcp__foundation_living_mind__work_claim",
    "mcp__foundation_living_mind__source_read",
    "mcp__foundation_living_mind__source_search",
    "mcp__foundation_living_mind__patch_apply",
    "mcp__foundation_living_mind__work_release",
)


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
    expected_environment = {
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
    }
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
        or set(server["env"]) != expected_environment
    ):
        raise SystemExit("trusted Claude config has an unexpected server or environment shape")
    pinned_file(
        server["command"],
        "FOUNDATION_MCP_PYTHON_SHA256",
        executable=True,
    )
    pinned_file(server["args"][1], "FOUNDATION_MCP_LAUNCHER_SHA256")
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
        "--permission-mode", "dontAsk",
        "--no-session-persistence",
    ]
    os.execv(str(claude), argv)
    return 127


if __name__ == "__main__":
    raise SystemExit(main())
