#!/usr/bin/env python3
"""Exercise the real stdio MCP handshake against one launch-bound worker."""

from __future__ import annotations

import argparse
import difflib
import json
import os
import sys
from pathlib import Path

import anyio
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


EXPECTED_TOOLS = [
    "experiment_context",
    "formal_candidate_check",
    "formal_candidate_seal",
    "foundation_status",
    "intake_record",
    "patch_apply",
    "registered_run",
    "source_read",
    "source_search",
    "work_claim",
    "work_release",
]


def structured_result(result: object) -> dict[str, object]:
    value = getattr(result, "structured_content", None)
    if isinstance(value, dict):
        return value
    for block in getattr(result, "content", []):
        text = getattr(block, "text", None)
        if isinstance(text, str):
            try:
                decoded = json.loads(text)
            except json.JSONDecodeError:
                continue
            if isinstance(decoded, dict):
                return decoded
    raise RuntimeError("MCP tool result contained no structured JSON object")


async def handshake(launcher: Path, exercise_broker: bool) -> dict[str, object]:
    parameters = StdioServerParameters(
        command=os.environ.get("FOUNDATION_MCP_PYTHON", sys.executable),
        args=["-I", str(launcher)],
        env=dict(os.environ),
    )
    async with stdio_client(parameters) as streams:
        async with ClientSession(*streams) as session:
            initialized = await session.initialize()
            listing = await session.list_tools()
            tools = sorted(listing.tools, key=lambda tool: tool.name)
            names = [tool.name for tool in tools]
            if names != EXPECTED_TOOLS:
                raise RuntimeError(
                    f"MCP tool surface drifted: expected={EXPECTED_TOOLS} actual={names}"
                )
            if any(tool.annotations is None for tool in tools):
                raise RuntimeError("every MCP tool must publish action annotations")
            status = await session.call_tool("foundation_status", {})
            if status.is_error:
                raise RuntimeError("foundation_status failed during the MCP handshake")
            report: dict[str, object] = {
                "protocol_version": initialized.protocol_version,
                "server_name": initialized.server_info.name,
                "server_version": initialized.server_info.version,
                "instructions_present": bool(initialized.instructions),
                "tools": names,
                "read_only_tools": sorted(
                    tool.name
                    for tool in tools
                    if tool.annotations and tool.annotations.read_only_hint
                ),
                "status_call_passed": True,
            }
            if exercise_broker:
                context = await session.call_tool("experiment_context", {})
                if context.is_error:
                    raise RuntimeError("experiment_context failed across MCP")
                claim_result = await session.call_tool(
                    "work_claim", {"idempotency_key": "mcp-handshake-claim"}
                )
                if claim_result.is_error:
                    raise RuntimeError(f"work_claim failed across MCP: {claim_result.content!r}")
                claim = structured_result(claim_result)
                run_result = await session.call_tool(
                    "registered_run",
                    {
                        "command_id": "LM-EXECUTOR-CANARY",
                        "idempotency_key": "mcp-handshake-run",
                    },
                )
                if run_result.is_error:
                    raise RuntimeError("registered_run failed across MCP")
                registered_run = structured_result(run_result)
                formal_seal_result = await session.call_tool(
                    "formal_candidate_seal",
                    {
                        "candidate_paths": [
                            "experiments/lm_core/formalization/formal_candidate_fixture.lean"
                        ],
                        "declarations": [
                            "FormalCandidateFixture.zero_eq_zero"
                        ],
                        "idempotency_key": "mcp-handshake-formal-seal",
                    },
                )
                if formal_seal_result.is_error:
                    raise RuntimeError("formal_candidate_seal failed across MCP")
                formal_seal = structured_result(formal_seal_result)
                formal_check_result = await session.call_tool(
                    "formal_candidate_check",
                    {"request_id": formal_seal["request_id"]},
                )
                if formal_check_result.is_error:
                    raise RuntimeError("formal_candidate_check failed across MCP")
                formal_check = structured_result(formal_check_result)
                path_text = "docs/research/LIVING_MIND.md"
                read_result = await session.call_tool(
                    "source_read",
                    {"path": path_text, "start_line": 1, "end_line": 1000},
                )
                if read_result.is_error:
                    raise RuntimeError("source_read failed across MCP")
                read = structured_result(read_result)
                source_bytes = str(read["content"]).encode("utf-8")
                intake_result = await session.call_tool(
                    "intake_record",
                    {
                        "proposal": {
                            "source_path": path_text,
                            "provenance_label": "agent_observation",
                            "summary": "Real MCP transport intake fixture.",
                            "atoms": [{
                                "kind": "observation",
                                "text": "The real MCP intake tool was exercised through stdio.",
                                "source_spans": [{
                                    "byte_start": 0,
                                    "byte_end": min(64, len(source_bytes)),
                                }],
                                "mapping_suggestions": {
                                    "organ_ids": [],
                                    "rung_ids": [],
                                    "claim_ids": [],
                                    "formal_declarations": [],
                                    "work_ids": [os.environ["FOUNDATION_WORK_ID"]],
                                },
                                "relations": {"duplicate_of": [], "contradicts": []},
                            }],
                            "supplied_answer_risks": [],
                        },
                        "idempotency_key": "mcp-handshake-intake",
                    },
                )
                if intake_result.is_error:
                    raise RuntimeError("intake_record failed across MCP")
                intake = structured_result(intake_result)
                search_result = await session.call_tool(
                    "source_search",
                    {"query": "Living Mind", "path": path_text, "max_results": 20},
                )
                if search_result.is_error:
                    raise RuntimeError("source_search failed across MCP")
                search = structured_result(search_result)
                old_text = str(read["content"])
                new_text = old_text + "\nMCP broker integration marker.\n"
                unified = "".join(difflib.unified_diff(
                    old_text.splitlines(keepends=True),
                    new_text.splitlines(keepends=True),
                    fromfile=f"a/{path_text}",
                    tofile=f"b/{path_text}",
                ))
                patch = f"diff --git a/{path_text} b/{path_text}\n{unified}"
                patch_result = await session.call_tool(
                    "patch_apply",
                    {
                        "patch": patch,
                        "preimages": {path_text: read["sha256"]},
                        "idempotency_key": "mcp-handshake-patch",
                    },
                )
                if patch_result.is_error:
                    raise RuntimeError("patch_apply failed across MCP")
                release_result = await session.call_tool(
                    "work_release",
                    {
                        "status": "paused",
                        "summary": "MCP transport exercised the bounded broker",
                        "idempotency_key": "mcp-handshake-release",
                    },
                )
                if release_result.is_error:
                    raise RuntimeError(
                        f"work_release failed across MCP: {release_result.content!r}"
                    )
                report["broker"] = {
                    "claim": claim,
                    "registered_run": registered_run,
                    "formal_seal": formal_seal,
                    "formal_check": formal_check,
                    "read": read,
                    "intake": intake,
                    "search": search,
                    "patch": structured_result(patch_result),
                    "release": structured_result(release_result),
                }
            return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("launcher", type=Path)
    parser.add_argument("--exercise-broker", action="store_true")
    args = parser.parse_args()
    print(json.dumps(
        anyio.run(handshake, args.launcher, args.exercise_broker),
        indent=2,
        sort_keys=True,
    ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
