#!/usr/bin/env python3
"""Future checker-image entry point for one sealed Lean candidate.

This file is bound by every formal-candidate request, but it is intentionally
not executable from the worker command center until a separately built and
reviewed Lean+Mathlib image is registered.  The image will invoke this entry
point with a materialized request and write one bounded, creditless result.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile


DECLARATION_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_'.]*(?:\.[A-Za-z_][A-Za-z0-9_']*)+$")
MODULE_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*$")
DEFINING_MODULE_SENTINEL = "FOUNDATION_DEFINING_MODULE"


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


def bounded_run(argv: list[str], *, stdout_limit: int, stderr_limit: int) -> subprocess.CompletedProcess[bytes]:
    completed = subprocess.run(
        argv,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if len(completed.stdout) > stdout_limit or len(completed.stderr) > stderr_limit:
        raise SystemExit("Lean diagnostic output exceeded the sealed request bounds")
    return completed


def declaration_axioms(output: bytes, declaration: str) -> list[str]:
    text = output.decode("utf-8", errors="strict")
    match = re.search(
        rf"'{re.escape(declaration)}'\s+depends on axioms:\s*\[(.*?)\]",
        text,
        flags=re.DOTALL,
    )
    if match is None:
        raise SystemExit(f"Lean emitted no parseable axiom basis for {declaration}")
    return sorted({item.strip() for item in match.group(1).split(",") if item.strip()})


def declaration_defining_module(output: bytes, declaration: str) -> str:
    """Parse only the module identity emitted by Lean.findModuleOf?."""
    text = output.decode("utf-8", errors="strict")
    matches = re.findall(
        rf"{DEFINING_MODULE_SENTINEL}\s+{re.escape(declaration)}\s+"
        r"([A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*)",
        text,
    )
    if len(matches) != 1:
        raise SystemExit(
            f"Lean emitted {len(matches)} defining-module identities for {declaration}"
        )
    return matches[0]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate-manifest", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    request_bytes = args.candidate_manifest.read_bytes()
    request = json.loads(request_bytes.decode("utf-8"))
    if canonical_bytes(request) != request_bytes:
        raise SystemExit("candidate request is not canonical JSON")
    if request.get("profile", {}).get("version") != 2:
        raise SystemExit("candidate request does not bind formal checker profile v2")
    candidates = [checked_candidate(row["path"]) for row in request["candidate"]["sources"]]
    declarations = request["candidate"]["declarations"]
    if not declarations or any(not DECLARATION_RE.fullmatch(item) for item in declarations):
        raise SystemExit("candidate declaration manifest is empty or malformed")

    # The independently built checker image supplies these exact executables.
    # Their image digest and this source blob are bound by the outer request.
    stdout_limit = request["profile"]["max_stdout_bytes"]
    stderr_limit = request["profile"]["max_stderr_bytes"]
    diagnostics: list[dict[str, object]] = []
    for candidate in candidates:
        completed = bounded_run(
            ["/usr/local/bin/lake", "env", "lean", "--json", candidate],
            stdout_limit=stdout_limit,
            stderr_limit=stderr_limit,
        )
        diagnostics.append({
            "path": candidate,
            "exit_status": completed.returncode,
            "stdout_sha256": hashlib.sha256(completed.stdout).hexdigest(),
            "stderr_sha256": hashlib.sha256(completed.stderr).hexdigest(),
            "stdout_bytes": len(completed.stdout),
            "stderr_bytes": len(completed.stderr),
        })
        if completed.returncode != 0 or b"uses 'sorry'" in completed.stdout + completed.stderr:
            raise SystemExit(f"Lean candidate check failed for {candidate}")

    allowlist = parse_axiom_allowlist(Path("AXIOM_ALLOWLIST.txt"))
    declaration_diagnostics: list[dict[str, object]] = []
    imports = "\n".join([
        "import Lean",
        *(f"import {lean_module(path)}" for path in candidates),
    ])
    selected_modules: dict[str, str] = {}
    for candidate in candidates:
        module_name = lean_module(candidate)
        if module_name in selected_modules:
            raise SystemExit(f"multiple candidate sources map to Lean module {module_name}")
        selected_modules[module_name] = candidate
    module_probe = f'''\
open Lean Elab Command

elab "#foundation_defining_module " n:ident : command => do
  match ← Lean.findModuleOf? n.getId with
  | some moduleName =>
      logInfo m!"{DEFINING_MODULE_SENTINEL} {{n.getId}} {{moduleName}}"
  | none => throwError "Lean.findModuleOf? found no defining module for {{n.getId}}"
'''
    output_parent = args.output.resolve().parent
    output_parent.mkdir(parents=True, exist_ok=True)
    for declaration in declarations:
        probe_text = (
            f"{imports}\n\n{module_probe}\n"
            f"#foundation_defining_module {declaration}\n"
            f"#check {declaration}\n#print axioms {declaration}\n"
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
                ["/usr/local/bin/lake", "env", "lean", str(probe_path)],
                stdout_limit=stdout_limit,
                stderr_limit=stderr_limit,
            )
        finally:
            probe_path.unlink(missing_ok=True)
        combined = completed.stdout + completed.stderr
        if completed.returncode != 0 or b"uses 'sorry'" in combined:
            raise SystemExit(f"Lean declaration check failed for {declaration}")
        axioms = declaration_axioms(combined, declaration)
        defining_module = declaration_defining_module(combined, declaration)
        source_path = selected_modules.get(defining_module)
        if source_path is None:
            raise SystemExit(
                f"Lean declaration {declaration} is defined by unselected module "
                f"{defining_module}"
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
            "axioms": axioms,
            "stdout_sha256": hashlib.sha256(completed.stdout).hexdigest(),
            "stderr_sha256": hashlib.sha256(completed.stderr).hexdigest(),
            "stdout_bytes": len(completed.stdout),
            "stderr_bytes": len(completed.stderr),
        })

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
    args.output.write_bytes(canonical_bytes(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
