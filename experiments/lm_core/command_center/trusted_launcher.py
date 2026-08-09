#!/usr/bin/env python3
"""Hash-gated launcher to install outside every worker-writable tree.

The strict profile invokes this file with Python ``-I`` from a read-only,
coordinator-owned location.  It authenticates the executable Foundation broker
closure before importing any Foundation Python.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import re
import sys


SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def required(name: str) -> str:
    value = os.environ.get(name, "")
    if not value:
        raise SystemExit(f"missing trusted launch binding {name}")
    return value


def regular_bytes(path: Path) -> bytes:
    if path.is_symlink() or not path.is_file():
        raise SystemExit(f"trusted launch input is not a regular non-symlink file: {path}")
    return path.read_bytes()


def verify(path: Path, environment_name: str) -> None:
    expected = required(environment_name)
    if not SHA256_RE.fullmatch(expected):
        raise SystemExit(f"malformed trusted launch digest {environment_name}")
    actual = hashlib.sha256(regular_bytes(path)).hexdigest()
    if actual != expected:
        raise SystemExit(
            f"trusted launch digest mismatch for {path}: expected {expected}, found {actual}"
        )


def canonical_executable(path_text: str, label: str) -> Path:
    path = Path(path_text)
    if (
        not path.is_absolute()
        or path.is_symlink()
        or path.resolve() != path
        or not path.is_file()
        or not os.access(path, os.X_OK)
    ):
        raise SystemExit(f"{label} must be one absolute canonical executable")
    return path


def main() -> int:
    if not sys.flags.isolated:
        raise SystemExit("trusted launcher requires Python isolated mode (-I)")
    raw_root = required("FOUNDATION_ROOT")
    root = Path(raw_root)
    if not root.is_absolute() or root.is_symlink() or root.resolve() != root:
        raise SystemExit("FOUNDATION_ROOT must be one absolute canonical non-symlink path")
    server = root / "experiments/lm_core/command_center/mcp_server.py"
    control = root / "foundationctl"
    lock = root / "experiments/lm_core/command_center/requirements-mcp.lock"
    git = canonical_executable(required("FOUNDATION_GIT_BIN"), "FOUNDATION_GIT_BIN")
    rg = canonical_executable(required("FOUNDATION_RG_BIN"), "FOUNDATION_RG_BIN")
    verify(Path(sys.executable).resolve(), "FOUNDATION_MCP_PYTHON_SHA256")
    verify(server, "FOUNDATION_MCP_SERVER_SHA256")
    verify(control, "FOUNDATION_CONTROL_SHA256")
    verify(lock, "FOUNDATION_MCP_LOCK_SHA256")
    verify(git, "FOUNDATION_GIT_SHA256")
    verify(rg, "FOUNDATION_RG_SHA256")
    forwarded = (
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
    )
    child_environment = {name: required(name) for name in forwarded}
    model = child_environment["FOUNDATION_WORKER_MODEL"]
    effort = child_environment["FOUNDATION_WORKER_EFFORT"]
    if len(model.encode("utf-8")) > 128 or any(ord(character) < 33 for character in model):
        raise SystemExit("FOUNDATION_WORKER_MODEL is invalid")
    if effort not in {"low", "medium", "high", "xhigh", "max"}:
        raise SystemExit("FOUNDATION_WORKER_EFFORT is invalid")
    child_environment.update({
        "PATH": "/usr/bin:/bin",
        "LANG": "C",
        "LC_ALL": "C",
        "PYTHONUTF8": "1",
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_TERMINAL_PROMPT": "0",
    })
    if os.environ.get("TMPDIR"):
        child_environment["TMPDIR"] = os.environ["TMPDIR"]
    os.chdir(root)
    os.execve(sys.executable, [sys.executable, "-I", str(server)], child_environment)
    return 127


if __name__ == "__main__":
    raise SystemExit(main())
