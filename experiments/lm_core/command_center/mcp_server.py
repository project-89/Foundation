#!/usr/bin/env python3
"""Thin stdio MCP facade over Foundation's Living Mind command center.

One process is one worker capability. Identity comes only from the launch
environment; model-supplied tool arguments cannot select an actor, session,
packet, work item, authority commit, or context receipt.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.machinery
import json
import os
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[3]
FOUNDATIONCTL_PATH = ROOT / "foundationctl"


def load_control_plane() -> Any:
    return importlib.machinery.SourceFileLoader(
        "foundation_command_center_control_plane", str(FOUNDATIONCTL_PATH)
    ).load_module()


def required_environment(name: str) -> str:
    value = os.environ.get(name, "")
    if not value:
        raise RuntimeError(f"missing immutable launch binding {name}")
    return value


class ServerState:
    def __init__(self) -> None:
        self.control = load_control_plane()
        self.session_id = required_environment("FOUNDATION_SESSION_ID")
        self.work_id = required_environment("FOUNDATION_WORK_ID")
        self.context_sha256 = required_environment("FOUNDATION_CONTEXT_SHA256")
        self.execution_id = required_environment("PARALLAX_EXECUTION_ID")
        self.claim_id = os.environ.get("FOUNDATION_CLAIM_ID", "")
        self.context = self.control.validated_living_mind_command_context()
        self.bundle = self.control.living_mind_work_context(self.work_id, self.context)
        if self.bundle["context_sha256"] != self.context_sha256:
            raise RuntimeError("launch context receipt differs from current Foundation authority")

    def require_claim(self) -> str:
        if not self.claim_id:
            raise RuntimeError("work_claim must succeed before this tool is available")
        return self.claim_id

    def scoped_key(self, suffix: str) -> str:
        if not suffix or len(suffix.encode("utf-8")) > 128:
            raise RuntimeError("operation key suffix must contain 1..128 UTF-8 bytes")
        return f"{self.execution_id}:{suffix}"


def build_server() -> Any:
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError as exc:
        raise RuntimeError(
            "the optional MCP runtime is unavailable; install it outside the Foundation authority tree"
        ) from exc

    state = ServerState()
    mcp = FastMCP("foundation-living-mind")

    @mcp.tool()
    def foundation_status() -> dict[str, Any]:
        """Return this worker's immutable authority and work binding."""
        return {
            "authority": state.bundle["authority"],
            "work": state.bundle["work"],
            "context_sha256": state.context_sha256,
            "session_id": state.session_id,
            "claim_id": state.claim_id or None,
            "scientific_execution_enabled": False,
        }

    @mcp.tool()
    def experiment_context() -> dict[str, Any]:
        """Return the exact content-addressed context fixed at launch."""
        return state.bundle

    @mcp.tool()
    def work_claim(idempotency_key: str) -> dict[str, Any]:
        """Claim the fixed work item; caller identity is never a tool argument."""
        response = state.control.claim_living_mind_work(
            state.context,
            state.work_id,
            state.session_id,
            state.context_sha256,
            state.scoped_key(idempotency_key),
        )
        state.claim_id = response["id"]
        return response

    @mcp.tool()
    def source_read(
        path: str = "",
        handle: str = "",
        start_line: int = 1,
        end_line: int = 400,
    ) -> dict[str, Any]:
        """Read bounded UTF-8 source by scoped path or immutable context handle."""
        return state.control.living_mind_source_read(
            state.context,
            state.require_claim(),
            state.session_id,
            path_text=path or None,
            handle=handle or None,
            start_line=start_line,
            end_line=end_line,
        )

    @mcp.tool()
    def source_search(
        query: str,
        path: str = "",
        max_results: int = 100,
    ) -> dict[str, Any]:
        """Literal-search only inside the registered work scopes."""
        return state.control.living_mind_source_search(
            state.context,
            state.require_claim(),
            state.session_id,
            query,
            path_text=path or None,
            max_results=max_results,
        )

    @mcp.tool()
    def patch_apply(patch: str, idempotency_key: str) -> dict[str, Any]:
        """Apply one bounded text-only patch through the active claim and lease."""
        return state.control.apply_living_mind_patch(
            state.context,
            state.require_claim(),
            state.session_id,
            state.context_sha256,
            patch,
            state.scoped_key(idempotency_key),
        )

    @mcp.tool()
    def command_run(command_id: str, idempotency_key: str) -> dict[str, Any]:
        """Run one exact registered read-only command; raw argv is unavailable."""
        return state.control.run_living_mind_command(
            state.context,
            state.require_claim(),
            state.session_id,
            state.context_sha256,
            command_id,
            state.scoped_key(idempotency_key),
        )

    @mcp.tool()
    def work_release(status: str, summary: str, idempotency_key: str) -> dict[str, Any]:
        """Close the ephemeral claim; durable Foundation handoff remains separate."""
        response = state.control.release_living_mind_work(
            state.context,
            state.require_claim(),
            state.session_id,
            status,
            summary,
            state.scoped_key(idempotency_key),
        )
        state.claim_id = ""
        return response

    return mcp


def self_check() -> int:
    control = load_control_plane()
    expected = {
        "FOUNDATION_SESSION_ID",
        "FOUNDATION_WORK_ID",
        "FOUNDATION_CONTEXT_SHA256",
        "PARALLAX_EXECUTION_ID",
    }
    source = Path(__file__).read_text(encoding="utf-8")
    if any(name not in source for name in expected):
        raise RuntimeError("MCP immutable launch bindings drifted")
    if "actor" in {
        "path", "handle", "query", "patch", "command_id", "status", "summary", "idempotency_key"
    }:
        raise RuntimeError("caller-controlled identity entered the MCP surface")
    manifest = {
        "server_source_sha256": hashlib.sha256(source.encode("utf-8")).hexdigest(),
        "foundationctl_sha256": hashlib.sha256(FOUNDATIONCTL_PATH.read_bytes()).hexdigest(),
        "tools": [
            "foundation_status", "experiment_context", "work_claim", "source_read",
            "source_search", "patch_apply", "command_run", "work_release",
        ],
        "scientific_execution_enabled": False,
        "identity_arguments_exposed": False,
    }
    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        return self_check()
    build_server().run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
