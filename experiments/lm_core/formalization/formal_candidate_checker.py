#!/usr/bin/env python3
"""Future checker-image entry point for one sealed Lean candidate.

This file is bound by every formal-candidate request, but it is intentionally
not executable from the worker command center until a separately built and
reviewed Lean+Mathlib image is registered.  The image will invoke this entry
point with a materialized request and write one bounded, creditless result.
"""

from __future__ import annotations

import argparse
import errno
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import secrets
import selectors
import signal
import stat
import subprocess
import sys
import tempfile


DECLARATION_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_'.]*(?:\.[A-Za-z_][A-Za-z0-9_']*)+$")
MODULE_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*$")
NAME_RE_TEXT = r"[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*"
LAKE_EXECUTABLE = "/usr/local/bin/lake"


def canonical_bytes(value: object) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, allow_nan=False, sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8") + b"\n"


def checked_candidate(value: str) -> str:
    path = PurePosixPath(value)
    if (
        path.is_absolute()
        or value != path.as_posix()
        or path.suffix != ".lean"
        or any(part in {"", ".", ".."} for part in path.parts)
        or not (
            value.startswith("Foundation/")
            or value.startswith("experiments/lm_core/formalization/")
        )
    ):
        raise ValueError("candidate path is outside the frozen Lean prefixes")
    return value


def lean_module(path_text: str) -> str:
    """Return the module name for one already-validated project-relative source."""
    module = path_text.removesuffix(".lean").replace("/", ".")
    if not MODULE_RE.fullmatch(module):
        raise ValueError(f"candidate path does not map to a qualified Lean module: {path_text}")
    return module


def parse_axiom_allowlist(path: Path) -> set[str]:
    return {
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }


def _stop_diagnostic_group(process: subprocess.Popen[bytes]) -> None:
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        return
    except PermissionError as exc:
        # On macOS the writer may have exited with its last bytes still in
        # the pipe. Reap it, then check for descendants before accepting EPERM.
        if sys.platform != "darwin" or exc.errno != errno.EPERM or process.poll() is None:
            raise
        try:
            os.killpg(process.pid, 0)
        except ProcessLookupError:
            return
        raise


def bounded_run(
    argv: list[str],
    *,
    stdout_limit: int,
    stderr_limit: int,
    env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[bytes]:
    process = subprocess.Popen(
        argv,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=env,
        start_new_session=True,
    )
    assert process.stdout is not None
    assert process.stderr is not None
    streams = selectors.DefaultSelector()
    stdout = bytearray()
    stderr = bytearray()
    streams.register(process.stdout, selectors.EVENT_READ, (stdout, stdout_limit))
    streams.register(process.stderr, selectors.EVENT_READ, (stderr, stderr_limit))
    try:
        while streams.get_map():
            for key, _ in streams.select(timeout=0.1):
                buffer, limit = key.data
                chunk = os.read(
                    key.fileobj.fileno(),
                    min(65536, max(1, limit - len(buffer) + 1)),
                )
                if not chunk:
                    streams.unregister(key.fileobj)
                    key.fileobj.close()
                    continue
                buffer.extend(chunk)
                if len(buffer) > limit:
                    _stop_diagnostic_group(process)
                    process.wait()
                    raise SystemExit(
                        "Lean diagnostic output exceeded the sealed request bounds"
                    )
        return subprocess.CompletedProcess(
            argv,
            process.wait(),
            stdout=bytes(stdout),
            stderr=bytes(stderr),
        )
    finally:
        streams.close()
        for pipe in (process.stdout, process.stderr):
            if not pipe.closed:
                pipe.close()


def lake_base_environment(
    *, stdout_limit: int, stderr_limit: int
) -> tuple[dict[str, str], str]:
    """Return Lake's clean base path and exact pinned Lean executable."""
    clean_env = os.environ.copy()
    clean_env.pop("LEAN_PATH", None)
    clean_env.pop("LEAN", None)
    completed = bounded_run(
        [
            LAKE_EXECUTABLE,
            "env",
            sys.executable,
            "-I",
            "-S",
            "-c",
            "import json,os,sys;sys.stdout.write(json.dumps("
            "{'lean':os.environ.get('LEAN',''),'lean_path':os.environ.get('LEAN_PATH','')},"
            "sort_keys=True,separators=(',',':')))",
        ],
        stdout_limit=stdout_limit,
        stderr_limit=stderr_limit,
        env=clean_env,
    )
    if completed.returncode != 0 or completed.stderr:
        raise SystemExit("Lake could not resolve the pinned base Lean environment")
    try:
        resolved = json.loads(completed.stdout.decode("utf-8", errors="strict"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit("Lake emitted a malformed pinned Lean environment") from exc
    if not isinstance(resolved, dict) or set(resolved) != {"lean", "lean_path"}:
        raise SystemExit("Lake emitted an incomplete pinned Lean environment")
    lean_binary = resolved["lean"]
    lean_path = resolved["lean_path"]
    if (
        not isinstance(lean_binary, str)
        or not Path(lean_binary).is_absolute()
        or not Path(lean_binary).is_file()
    ):
        raise SystemExit("Lake emitted a non-absolute or missing Lean executable")
    if not isinstance(lean_path, str):
        raise SystemExit("Lake emitted a malformed base LEAN_PATH")
    if not lean_path or "\n" in lean_path or "\r" in lean_path:
        raise SystemExit("Lake emitted a malformed base LEAN_PATH")
    path_parts = lean_path.split(os.pathsep)
    if any(not part or not Path(part).is_absolute() for part in path_parts):
        raise SystemExit("Lake emitted a non-absolute base LEAN_PATH")
    clean_env["LEAN_PATH"] = lean_path
    clean_env["LEAN"] = lean_binary
    return clean_env, lean_binary


def probe_tokens(nonce: str) -> tuple[str, str, str, str, str, str]:
    if not re.fullmatch(r"[0-9a-f]{32}", nonce):
        raise ValueError("formal probe nonce is malformed")
    return (
        f"#foundation_probe_{nonce}",
        f"FOUNDATION_MODULE_{nonce}",
        f"FOUNDATION_OLEAN_{nonce}",
        f"FOUNDATION_AXIOM_{nonce}",
        f"FOUNDATION_AXIOM_COUNT_{nonce}",
        f"FOUNDATION_AXIOMS_END_{nonce}",
    )


def declaration_axioms(
    output: bytes,
    declaration: str,
    axiom_sentinel: str,
    count_sentinel: str,
    end_sentinel: str,
) -> list[str]:
    text = output.decode("utf-8", errors="strict")
    endings = re.findall(
        rf"{re.escape(end_sentinel)}\s+{re.escape(declaration)}(?:\s|$)",
        text,
    )
    if len(endings) != 1:
        raise SystemExit(
            f"Lean emitted {len(endings)} trusted axiom terminators for {declaration}"
        )
    counts = re.findall(
        rf"{re.escape(count_sentinel)}\s+{re.escape(declaration)}\s+([0-9]+)(?:\s|$)",
        text,
    )
    if len(counts) != 1:
        raise SystemExit(
            f"Lean emitted {len(counts)} trusted axiom counts for {declaration}"
        )
    axioms = re.findall(
        rf"{re.escape(axiom_sentinel)}\s+{re.escape(declaration)}\s+"
        rf"({NAME_RE_TEXT})(?:\s|$)",
        text,
    )
    if len(axioms) != len(set(axioms)):
        raise SystemExit(f"Lean emitted duplicate trusted axioms for {declaration}")
    if int(counts[0]) != len(axioms):
        raise SystemExit(f"Lean emitted unparseable trusted axioms for {declaration}")
    return sorted(axioms)


def declaration_defining_module(
    output: bytes, declaration: str, module_sentinel: str
) -> str:
    """Parse only the module identity emitted by Lean.findModuleOf?."""
    text = output.decode("utf-8", errors="strict")
    matches = re.findall(
        rf"{re.escape(module_sentinel)}\s+{re.escape(declaration)}\s+"
        r"([A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*)",
        text,
    )
    if len(matches) != 1:
        raise SystemExit(
            f"Lean emitted {len(matches)} defining-module identities for {declaration}"
        )
    return matches[0]


def declaration_olean_path(
    output: bytes, declaration: str, olean_sentinel: str
) -> str:
    text = output.decode("utf-8", errors="strict")
    matches = re.findall(
        rf"{re.escape(olean_sentinel)}\s+{re.escape(declaration)}\s+([^\r\n]+)",
        text,
    )
    if len(matches) != 1:
        raise SystemExit(
            f"Lean emitted {len(matches)} physical olean identities for {declaration}"
        )
    return matches[0].strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate-manifest", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    request_bytes = args.candidate_manifest.read_bytes()
    request = json.loads(request_bytes.decode("utf-8"))
    if canonical_bytes(request) != request_bytes:
        raise SystemExit("candidate request is not canonical JSON")
    if request.get("profile", {}).get("version") != 3:
        raise SystemExit("candidate request does not bind formal checker profile v3")
    candidates = [checked_candidate(row["path"]) for row in request["candidate"]["sources"]]
    declarations = request["candidate"]["declarations"]
    if not declarations or any(not DECLARATION_RE.fullmatch(item) for item in declarations):
        raise SystemExit("candidate declaration manifest is empty or malformed")

    # The independently built checker image supplies these exact executables.
    # Their image digest and this source blob are bound by the outer request.
    stdout_limit = request["profile"]["max_stdout_bytes"]
    stderr_limit = request["profile"]["max_stderr_bytes"]
    output_limit = request["profile"]["max_output_bytes"]
    output_parent = args.output.resolve().parent
    output_parent.mkdir(parents=True, exist_ok=True)
    base_lean_env, lean_executable = lake_base_environment(
        stdout_limit=stdout_limit,
        stderr_limit=stderr_limit,
    )
    diagnostics: list[dict[str, object]] = []
    selected_modules: dict[str, str] = {}
    for candidate in candidates:
        module_name = lean_module(candidate)
        if module_name in selected_modules:
            raise SystemExit(f"multiple candidate sources map to Lean module {module_name}")
        selected_modules[module_name] = candidate
    allowlist = parse_axiom_allowlist(Path("AXIOM_ALLOWLIST.txt"))
    declaration_diagnostics: list[dict[str, object]] = []
    imports = "\n".join([
        "import Lean",
        *(f"import {module_name}" for module_name in selected_modules),
    ])
    probe_nonce = secrets.token_hex(16)
    (
        probe_command,
        module_sentinel,
        olean_sentinel,
        axiom_sentinel,
        axiom_count_sentinel,
        axiom_end_sentinel,
    ) = probe_tokens(probe_nonce)
    module_probe = f'''\
open Lean Elab Command

elab "{probe_command} " n:ident : command => do
  let declName := n.getId
  match ← Lean.findModuleOf? n.getId with
  | some moduleName =>
      logInfo m!"{module_sentinel} {{declName}} {{moduleName}}"
      let oleanPath ← Lean.findOLean moduleName
      logInfo m!"{olean_sentinel} {{declName}} {{oleanPath}}"
  | none => throwError "Lean.findModuleOf? found no defining module for {{n.getId}}"
  let axiomNames ← Lean.collectAxioms declName
  logInfo m!"{axiom_count_sentinel} {{declName}} {{axiomNames.size}}"
  for axiomName in axiomNames do
    logInfo m!"{axiom_sentinel} {{declName}} {{axiomName}}"
  logInfo m!"{axiom_end_sentinel} {{declName}}"
'''
    module_outputs: dict[str, dict[str, object]] = {}
    with tempfile.TemporaryDirectory(prefix="formal-olean-", dir=output_parent) as temporary:
        olean_root = Path(temporary)
        lean_env = base_lean_env.copy()
        lean_env["LEAN_PATH"] = f"{olean_root}{os.pathsep}{base_lean_env['LEAN_PATH']}"
        olean_paths: dict[str, Path] = {}
        for module_name in selected_modules:
            olean_relative = Path(*module_name.split(".")).with_suffix(".olean")
            olean_path = olean_root / olean_relative
            olean_path.parent.mkdir(parents=True, exist_ok=True)
            olean_path.write_bytes(b"")
            olean_paths[module_name] = olean_path
        total_olean_bytes = 0
        for module_name, candidate in selected_modules.items():
            olean_path = olean_paths[module_name]
            olean_relative = olean_path.relative_to(olean_root)
            completed = bounded_run(
                [
                    lean_executable,
                    "--json",
                    "-o",
                    str(olean_path),
                    candidate,
                ],
                stdout_limit=stdout_limit,
                stderr_limit=stderr_limit,
                env=lean_env,
            )
            combined = completed.stdout + completed.stderr
            if completed.returncode != 0 or b"uses 'sorry'" in combined:
                raise SystemExit(f"Lean candidate check failed for {candidate}")
            try:
                olean_metadata = olean_path.lstat()
            except OSError as exc:
                raise SystemExit(f"Lean emitted no regular olean for {candidate}: {exc}") from exc
            if olean_path.is_symlink() or not stat.S_ISREG(olean_metadata.st_mode):
                raise SystemExit(f"Lean emitted no regular olean for {candidate}")
            olean_bytes = olean_path.read_bytes()
            total_olean_bytes += len(olean_bytes)
            if total_olean_bytes > output_limit:
                raise SystemExit("compiled olean tree exceeded the sealed output bound")
            module_output = {
                "path": candidate,
                "defining_module": module_name,
                "olean_path": olean_relative.as_posix(),
                "olean_sha256": hashlib.sha256(olean_bytes).hexdigest(),
                "olean_bytes": len(olean_bytes),
                "exit_status": completed.returncode,
                "stdout_sha256": hashlib.sha256(completed.stdout).hexdigest(),
                "stderr_sha256": hashlib.sha256(completed.stderr).hexdigest(),
                "stdout_bytes": len(completed.stdout),
                "stderr_bytes": len(completed.stderr),
            }
            diagnostics.append(module_output)
            module_outputs[module_name] = module_output
            olean_path.chmod(0o400)

        for declaration in declarations:
            probe_text = (
                f"{imports}\n\n{module_probe}\n"
                f"{probe_command} {declaration}\n"
            )
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                suffix=".lean",
                prefix="formal-declaration-probe-",
                dir=output_parent,
                delete=False,
            ) as probe_file:
                probe_file.write(probe_text)
                probe_path = Path(probe_file.name)
            try:
                completed = bounded_run(
                    [lean_executable, str(probe_path)],
                    stdout_limit=stdout_limit,
                    stderr_limit=stderr_limit,
                    env=lean_env,
                )
            finally:
                probe_path.unlink(missing_ok=True)
            combined = completed.stdout + completed.stderr
            if completed.returncode != 0 or b"uses 'sorry'" in combined:
                raise SystemExit(f"Lean declaration check failed for {declaration}")
            axioms = declaration_axioms(
                combined,
                declaration,
                axiom_sentinel,
                axiom_count_sentinel,
                axiom_end_sentinel,
            )
            defining_module = declaration_defining_module(
                combined, declaration, module_sentinel
            )
            source_path = selected_modules.get(defining_module)
            if source_path is None:
                raise SystemExit(
                    f"Lean declaration {declaration} is defined by unselected module "
                    f"{defining_module}"
                )
            resolved_olean_path = declaration_olean_path(
                combined, declaration, olean_sentinel
            )
            expected_olean_path = (
                olean_root / str(module_outputs[defining_module]["olean_path"])
            )
            resolved_olean = Path(resolved_olean_path)
            if (
                not resolved_olean.is_absolute()
                or resolved_olean.resolve(strict=True)
                != expected_olean_path.resolve(strict=True)
            ):
                raise SystemExit(
                    f"Lean declaration {declaration} resolved outside the selected olean tree"
                )
            forbidden_axioms = sorted(set(axioms) - allowlist)
            if forbidden_axioms or "sorryAx" in axioms:
                raise SystemExit(
                    f"Lean declaration {declaration} uses forbidden axioms: {forbidden_axioms}"
                )
            declaration_diagnostics.append({
                "declaration": declaration,
                "source_path": source_path,
                "defining_module": defining_module,
                "olean_sha256": module_outputs[defining_module]["olean_sha256"],
                "olean_bytes": module_outputs[defining_module]["olean_bytes"],
                "axioms": axioms,
                "stdout_sha256": hashlib.sha256(completed.stdout).hexdigest(),
                "stderr_sha256": hashlib.sha256(completed.stderr).hexdigest(),
                "stdout_bytes": len(completed.stdout),
                "stderr_bytes": len(completed.stderr),
            })

        for module_name, module_output in module_outputs.items():
            olean_path = olean_root / str(module_output["olean_path"])
            try:
                olean_metadata = olean_path.lstat()
                observed_olean = olean_path.read_bytes()
            except OSError as exc:
                raise SystemExit(
                    f"compiled olean changed during provenance checks for {module_name}: {exc}"
                ) from exc
            if (
                olean_path.is_symlink()
                or not stat.S_ISREG(olean_metadata.st_mode)
                or len(observed_olean) != module_output["olean_bytes"]
                or hashlib.sha256(observed_olean).hexdigest()
                != module_output["olean_sha256"]
            ):
                raise SystemExit(
                    f"compiled olean changed during provenance checks for {module_name}"
                )

    result = {
        "schema_version": 1,
        "kind": "living_mind_creditless_formal_check_result",
        "request_id": request["request_id"],
        "candidate_sources": candidates,
        "declarations": declarations,
        "diagnostics": diagnostics,
        "compiled": True,
        "declarations_verified": True,
        "declaration_diagnostics": declaration_diagnostics,
        "credit": False,
        "promotion": False,
        "theorem_status_granted": False,
    }
    result_bytes = canonical_bytes(result)
    if len(result_bytes) > output_limit:
        raise SystemExit("formal checker result exceeded the sealed output bound")
    args.output.write_bytes(result_bytes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
