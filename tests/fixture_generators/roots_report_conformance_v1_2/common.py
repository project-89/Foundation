"""Shared primitives for the ROOTS/REPORT CONFORMANCE v1.2 fixture cohort.

Design-only module. It executes read-only Git queries, captures their raw
process output verbatim, and content-binds each execution record under a single
digest. Nothing in this cohort may hand-author a search result, a count, a
commit, a tree, or a rendered report byte: every such value is derived here from
captured process bytes.

Canonical serialization (the digest preimage everywhere in this cohort):

    json.dumps(obj, sort_keys=True, separators=(",", ":"),
               ensure_ascii=False).encode("utf-8")

File bytes on disk are pretty-printed with the same key ordering plus a single
trailing newline; file digests in the freeze manifest are taken over the exact
file bytes, never over a re-serialization.
"""

from __future__ import annotations

import base64
import datetime as _dt
import hashlib
import json
import os
import subprocess
from pathlib import Path
from typing import Any, Iterable, Sequence

CANONICAL_REF = "refs/heads/main"

# Environment forced on every captured execution so the captured bytes do not
# depend on the operator's Git configuration, locale, or timezone.  The
# inherited PATH is deliberately NOT overridden (the tool must still be
# locatable) and is therefore NOT bound -- see the preregistration's open items.
ENV_OVERRIDES = {
    "LC_ALL": "C",
    "LANG": "C",
    "TZ": "UTC",
    "GIT_CONFIG_GLOBAL": "/dev/null",
    "GIT_CONFIG_SYSTEM": "/dev/null",
    "GIT_TERMINAL_PROMPT": "0",
    "GIT_OPTIONAL_LOCKS": "0",
    "GIT_PAGER": "cat",
    "PAGER": "cat",
}


# --------------------------------------------------------------------------
# serialization / digests
# --------------------------------------------------------------------------

def canon(obj: Any) -> bytes:
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def digest_obj(obj: Any) -> str:
    return hashlib.sha256(canon(obj)).hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def unb64(text: str) -> bytes:
    return base64.b64decode(text.encode("ascii"))


def write_json(path: Path, obj: Any) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    path.write_bytes(text.encode("utf-8"))
    return path


def read_json(path: Path) -> Any:
    return json.loads(path.read_bytes().decode("utf-8"))


def json_pointer(doc: Any, pointer: str) -> Any:
    """RFC 6901 resolution. Raises KeyError/IndexError/TypeError when absent."""
    if pointer == "":
        return doc
    if not pointer.startswith("/"):
        raise ValueError(f"not a JSON Pointer: {pointer!r}")
    current = doc
    for raw in pointer.split("/")[1:]:
        token = raw.replace("~1", "/").replace("~0", "~")
        if isinstance(current, list):
            current = current[int(token)]
        elif isinstance(current, dict):
            current = current[token]
        else:
            raise TypeError(f"pointer {pointer!r} descends into a scalar")
    return current


def set_json_pointer(doc: Any, pointer: str, value: Any) -> Any:
    """Return the previous value after replacing the pointed-at location."""
    parent_pointer, _, last_raw = pointer.rpartition("/")
    parent = json_pointer(doc, parent_pointer)
    token = last_raw.replace("~1", "/").replace("~0", "~")
    if isinstance(parent, list):
        index = int(token)
        previous = parent[index]
        parent[index] = value
    else:
        previous = parent[token]
        parent[token] = value
    return previous


def del_json_pointer(doc: Any, pointer: str) -> Any:
    parent_pointer, _, last_raw = pointer.rpartition("/")
    parent = json_pointer(doc, parent_pointer)
    token = last_raw.replace("~1", "/").replace("~0", "~")
    if isinstance(parent, list):
        return parent.pop(int(token))
    return parent.pop(token)


# --------------------------------------------------------------------------
# rendering (constraint 6: report bytes must equal these bytes exactly)
# --------------------------------------------------------------------------

VALUE_RENDERERS = ("raw_string", "decimal_int")


def render_value(value: Any, renderer: str) -> bytes:
    """The complete, total definition of 'canonical rendered bytes' in v1.2."""
    if renderer == "raw_string":
        if not isinstance(value, str):
            raise TypeError("raw_string renderer requires a JSON string")
        return value.encode("utf-8")
    if renderer == "decimal_int":
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("decimal_int renderer requires a JSON integer")
        return str(value).encode("ascii")
    raise ValueError(f"unknown value renderer {renderer!r}")


def value_type_of(value: Any) -> str:
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, str):
        return "string"
    if isinstance(value, float):
        return "number"
    if value is None:
        return "null"
    if isinstance(value, list):
        return "array"
    return "object"


# --------------------------------------------------------------------------
# execution capture
# --------------------------------------------------------------------------

def utc_now_iso() -> str:
    return (
        _dt.datetime.now(_dt.timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def timestamp_source() -> dict[str, str]:
    if os.environ.get("SOURCE_DATE_EPOCH"):
        epoch = int(os.environ["SOURCE_DATE_EPOCH"])
        stamp = (
            _dt.datetime.fromtimestamp(epoch, _dt.timezone.utc)
            .isoformat()
            .replace("+00:00", "Z")
        )
        return {"source": "SOURCE_DATE_EPOCH", "captured_utc": stamp}
    return {"source": "process wall clock, UTC, second resolution", "captured_utc": utc_now_iso()}


def tool_identity(name: str, version_argv: Sequence[str], cwd: Path) -> dict[str, Any]:
    env = dict(os.environ)
    env.update(ENV_OVERRIDES)
    proc = subprocess.run(
        list(version_argv), cwd=str(cwd), env=env, capture_output=True
    )
    if proc.returncode != 0:
        raise RuntimeError(f"tool version probe failed: {version_argv}")
    which = subprocess.run(
        ["/usr/bin/env", "which", name], cwd=str(cwd), env=env, capture_output=True
    )
    executable_sha256 = None
    resolved = which.stdout.decode("utf-8", "replace").strip()
    if which.returncode == 0 and resolved:
        real = Path(resolved).resolve()
        if real.is_file():
            executable_sha256 = sha256_file(real)
    return {
        "name": name,
        "version_argv": list(version_argv),
        "version_stdout": proc.stdout.decode("utf-8", "replace"),
        "version_stdout_sha256": sha256_bytes(proc.stdout),
        "executable_sha256": executable_sha256,
        "executable_binding_scope": (
            "host-observed; the executable digest is not portable evidence and "
            "is recorded for local reproduction only. The portable tool binding "
            "is version_stdout_sha256."
        ),
    }


def argv_digest(argv: Sequence[str]) -> str:
    """Digest of the raw argv byte vector (NUL-joined, NUL-terminated)."""
    joined = b"".join(arg.encode("utf-8") + b"\0" for arg in argv)
    return sha256_bytes(joined)


EXECUTION_DIGEST_EXCLUDES = {"execution_digest"}


def execution_digest(record: dict[str, Any]) -> str:
    core = {k: v for k, v in record.items() if k not in EXECUTION_DIGEST_EXCLUDES}
    return digest_obj(core)


def capture(
    execution_id: str,
    purpose: str,
    cwd_root_id: str,
    cwd: Path,
    argv: Sequence[str],
    tool: dict[str, Any],
    stdin_bytes: bytes = b"",
) -> dict[str, Any]:
    """Run one read-only process and preserve its raw result verbatim."""
    env = dict(os.environ)
    env.update(ENV_OVERRIDES)
    started = utc_now_iso()
    proc = subprocess.run(
        list(argv),
        cwd=str(cwd),
        env=env,
        input=stdin_bytes,
        capture_output=True,
    )
    finished = utc_now_iso()
    record: dict[str, Any] = {
        "execution_id": execution_id,
        "purpose": purpose,
        "cwd_root_id": cwd_root_id,
        "cwd_host_path_recorded": False,
        "tool": tool,
        "env_overrides": dict(ENV_OVERRIDES),
        "env_inherited_bound": False,
        "argv": list(argv),
        "argv_sha256": argv_digest(argv),
        "stdin_b64": b64(stdin_bytes),
        "stdin_bytes": len(stdin_bytes),
        "stdin_sha256": sha256_bytes(stdin_bytes),
        "started_utc": started,
        "finished_utc": finished,
        "exit_status": proc.returncode,
        "stdout_b64": b64(proc.stdout),
        "stdout_bytes": len(proc.stdout),
        "stdout_sha256": sha256_bytes(proc.stdout),
        "stderr_b64": b64(proc.stderr),
        "stderr_bytes": len(proc.stderr),
        "stderr_sha256": sha256_bytes(proc.stderr),
    }
    record["execution_digest"] = execution_digest(record)
    return record


# --------------------------------------------------------------------------
# tool contracts: how raw bytes become counts (never typed by a human)
# --------------------------------------------------------------------------

GIT_GREP_CONTRACT = "git-grep-fixed-string-count-nul-v1"
GIT_LS_TREE_CONTRACT = "git-ls-tree-recursive-nul-name-only-v1"


def parse_git_grep_counts(commit: str, stdout: bytes) -> dict[str, Any]:
    """Parse `git grep -c -z -I --no-color -F -e <q> <commit>` output.

    Record separator is b"\\n"; each record is b"<commit>:<path>\\0<count>".
    """
    results: list[dict[str, Any]] = []
    prefix = (commit + ":").encode("utf-8")
    for record in stdout.split(b"\n"):
        if not record:
            continue
        head, sep, tail = record.partition(b"\0")
        if not sep:
            raise ValueError("malformed git grep -z record: missing NUL separator")
        if not head.startswith(prefix):
            raise ValueError("git grep record is not prefixed by the searched commit")
        path = head[len(prefix):].decode("utf-8")
        results.append({"path": path, "matching_line_count": int(tail.decode("ascii"))})
    results.sort(key=lambda item: item["path"])
    return {
        "tool_contract": GIT_GREP_CONTRACT,
        "matching_file_count": len(results),
        "matching_line_count": sum(item["matching_line_count"] for item in results),
        "results": results,
    }


def parse_ls_tree_entries(stdout: bytes) -> dict[str, Any]:
    """Parse `git ls-tree -r -z --name-only <commit> -- <path>` output."""
    raw = stdout.split(b"\0")
    entries = [chunk.decode("utf-8") for chunk in raw if chunk]
    entries.sort()
    return {
        "tool_contract": GIT_LS_TREE_CONTRACT,
        "tracked_entry_count": len(entries),
        "entries": entries,
    }


def single_line(stdout: bytes) -> str:
    text = stdout.decode("utf-8")
    lines = [line for line in text.split("\n") if line]
    if len(lines) != 1:
        raise ValueError(f"expected exactly one output line, got {len(lines)}")
    return lines[0]


# --------------------------------------------------------------------------
# git-grep outcome mapping (VO-10): the tool contract's exit-status semantics
# --------------------------------------------------------------------------

def grep_outcome_ok(exit_status: int, matching_file_count: int) -> bool:
    if exit_status == 0:
        return matching_file_count >= 1
    if exit_status == 1:
        return matching_file_count == 0
    return False


def repo_relative(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def iter_strings(node: Any) -> Iterable[str]:
    if isinstance(node, str):
        yield node
    elif isinstance(node, list):
        for item in node:
            yield from iter_strings(item)
    elif isinstance(node, dict):
        for key, item in node.items():
            yield key
            yield from iter_strings(item)
