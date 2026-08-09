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
    verify(Path(sys.executable).resolve(), "FOUNDATION_MCP_PYTHON_SHA256")
    verify(server, "FOUNDATION_MCP_SERVER_SHA256")
    verify(control, "FOUNDATION_CONTROL_SHA256")
    verify(lock, "FOUNDATION_MCP_LOCK_SHA256")
    os.chdir(root)
    os.execv(sys.executable, [sys.executable, "-I", str(server)])
    return 127


if __name__ == "__main__":
    raise SystemExit(main())
