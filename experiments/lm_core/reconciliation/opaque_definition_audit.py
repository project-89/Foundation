#!/usr/bin/env python3
"""Fail-closed validator for an opaque-definition audit manifest.

The validator is deliberately independent of the audited Lean modules.  For a
sealed manifest, its command-line path owns a content-traced Lake build, runs
the bound Lean probe into a private temporary report, checks compiled-module
identity across that probe, and then verifies the reviewed source inventory,
classification, axiom bases, and dependency frontier.  Caller-supplied reports
are accepted only by the Python API for hostile synthetic tests.  Routine unit
tests exercise the cheap bound-source and source/card inventory layer; the
fresh-build command-line path is an explicit seal/review action, not an
automatically wired CI target.  Raw caller-supplied semantic reports can be
validated for hostile tests but can never produce a certification receipt.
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
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[3]
DEFAULT_MANIFEST = Path(__file__).with_name(
    "target_causal_two_step_opaque_audit.json"
)
SEMANTIC_PROBE = Path("Tools/OpaqueDefinitionAudit.lean")
COMMON_REQUIRED_SEALED_BINDINGS = {
    "AXIOM_ALLOWLIST.txt",
    "Tools/OpaqueDefinitionAudit.lean",
    "experiments/lm_core/reconciliation/opaque_definition_audit.py",
    "experiments/lm_core/tests/test_opaque_definition_audit.py",
    "lake-manifest.json",
    "lakefile.toml",
    "lean-toolchain",
}

SCHEMA_VERSION = 2
MANIFEST_KIND = "opaque_definition_audit_manifest"
SEMANTIC_REPORT_KIND = "opaque_definition_audit_semantic_report"
ROLE_VOCABULARY = (
    "primitive_data",
    "derived_quantity",
    "empirical_bridge",
    "selection_premise",
    "runtime_receipt",
    "theorem_conclusion",
    "prospective_selector",
    "derived_phase_action",
    "derived_clr_field",
    "guard_predicate",
    "guarded_executor",
    "comparison_fixture",
    "ablation_fixture",
    "documentary_metadata",
)
DECLARATION_KINDS = {
    "abbrev",
    "class",
    "def",
    "inductive",
    "instance",
    "opaque",
    "structure",
    "theorem",
}

MANIFEST_KEYS = {
    "audit_id",
    "cards",
    "fresh_build_target",
    "kernel_theorems",
    "kind",
    "load_bearing_source_paths",
    "placeholders",
    "role_vocabulary",
    "schema_version",
    "scopes",
    "source_bindings",
    "status",
}
SOURCE_BINDING_KEYS = {"bytes", "git_blob_oid", "path", "sha256"}
SCOPE_KEYS = {"exemptions", "module", "namespace", "source_path"}
EXEMPTION_KEYS = {"declaration", "reason"}
CARD_KEYS = {
    "causal_stage",
    "code",
    "declarations",
    "opaque_description",
    "reveal",
    "role",
}
DECLARATION_KEYS = {
    "expected_audited_dependencies",
    "expected_external_foundation_dependencies",
    "forbidden_dependencies",
    "kind",
    "name",
    "required_dependencies",
}
KERNEL_THEOREM_KEYS = {"declaration", "expected_axioms"}
PLACEHOLDER_KEYS = {"id", "reason"}

REPORT_KEYS = {
    "audit_id",
    "cards",
    "declarations",
    "fresh_build_target",
    "kind",
    "load_bearing_source_paths",
    "schema_version",
    "scopes",
    "source_bindings",
}
REPORT_SCOPE_KEYS = {"declarations", "module", "namespace"}
REPORT_CARD_KEYS = {"code", "declarations", "role"}
REPORT_DECLARATION_KEYS = {
    "audited_transitive_dependencies",
    "axioms",
    "external_direct_foundation_dependencies",
    "kind",
    "name",
}

HEX40 = re.compile(r"[0-9a-f]{40}\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
AUDIT_ID = re.compile(r"[A-Z0-9][A-Z0-9._-]+\Z")
ROW_ID = re.compile(r"([A-Z][A-Z0-9]*)_([0-9]{3})\Z")
LEAN_SEGMENT = re.compile(r"[A-Za-z_][A-Za-z0-9_']*\Z")
SOURCE_DECLARATION = re.compile(
    r"^\s*(?:@\[[^\]\n]*\]\s*)*"
    r"(?P<access>(?:(?:public|private|local|scoped)\s+)*)"
    r"(?:(?:noncomputable|unsafe|protected)\s+)*"
    r"(?P<kind>abbrev|class|def|inductive|instance|lemma|opaque|structure|theorem)"
    r"\s+(?P<name>[A-Za-z_][A-Za-z0-9_']*)(?![A-Za-z0-9_'.])"
)
SOURCE_DECLARATION_HEAD = re.compile(
    r"^\s*(?:@\[[^\]\n]*\]\s*)*"
    r"(?:(?:public|private|local|scoped|noncomputable|unsafe|protected)\s+)*"
    r"(?:abbrev|axiom|class|constant|def|example|inductive|instance|lemma|opaque|structure|theorem)\b"
)
SOURCE_NAMESPACE = re.compile(
    r"^\s*namespace\s+"
    r"(?P<name>[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*)\s*$"
)
SOURCE_BLOCK = re.compile(
    r"^\s*(?:(?:public|private|local|scoped|noncomputable|unsafe|protected)\s+)*"
    r"(?P<kind>section|mutual)"
    r"(?:\s+(?P<name>[A-Za-z_][A-Za-z0-9_']*))?\s*$"
)
SOURCE_END = re.compile(
    r"^\s*end(?:\s+(?P<name>"
    r"[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*"
    r"))?\s*$"
)


class AuditError(ValueError):
    """Raised when an audit artifact is malformed, stale, or uncertifiable."""


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    value: dict[str, Any] = {}
    for key, item in pairs:
        if key in value:
            raise AuditError(f"duplicate JSON key: {key!r}")
        value[key] = item
    return value


def canonical_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    ).encode("utf-8")


def read_canonical_json(path: Path) -> dict[str, Any]:
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise AuditError(f"cannot read {path}: {exc}") from exc
    try:
        value = json.loads(
            raw.decode("utf-8"), object_pairs_hook=_reject_duplicate_keys
        )
    except UnicodeDecodeError as exc:
        raise AuditError(f"{path} is not UTF-8: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise AuditError(f"{path} is not valid JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise AuditError(f"{path} must contain one JSON object")
    if raw != canonical_bytes(value):
        raise AuditError(
            f"{path} is not canonical pretty JSON (sorted keys, indent 2, final newline)"
        )
    return value


def _object(value: Any, context: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise AuditError(f"{context} must be an object")
    return value


def _array(value: Any, context: str) -> list[Any]:
    if not isinstance(value, list):
        raise AuditError(f"{context} must be an array")
    return value


def _string(value: Any, context: str) -> str:
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise AuditError(f"{context} must be a non-empty, trimmed string")
    return value


def _integer(value: Any, context: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise AuditError(f"{context} must be an integer")
    return value


def _exact_keys(value: dict[str, Any], expected: set[str], context: str) -> None:
    actual = set(value)
    if actual != expected:
        missing = sorted(expected - actual)
        extra = sorted(actual - expected)
        raise AuditError(
            f"{context} keys must be exact; missing={missing}, extra={extra}"
        )


def _string_list(value: Any, context: str) -> list[str]:
    result = [
        _string(item, f"{context}[{index}]")
        for index, item in enumerate(_array(value, context))
    ]
    if result != sorted(set(result)):
        raise AuditError(f"{context} must be sorted and duplicate-free")
    return result


def _lean_name(value: Any, context: str) -> str:
    name = _string(value, context)
    if not all(LEAN_SEGMENT.fullmatch(segment) for segment in name.split(".")):
        raise AuditError(f"{context} is not a supported fully qualified Lean name")
    return name


def _lean_name_list(value: Any, context: str) -> list[str]:
    names = _string_list(value, context)
    for index, name in enumerate(names):
        _lean_name(name, f"{context}[{index}]")
    return names


def _pattern(value: Any, context: str) -> str:
    pattern = _string(value, context)
    base = pattern[:-2] if pattern.endswith(".*") else pattern
    _lean_name(base, context)
    if "*" in base:
        raise AuditError(f"{context} permits only an optional terminal .* wildcard")
    return pattern


def _pattern_list(value: Any, context: str) -> list[str]:
    patterns = _string_list(value, context)
    for index, pattern in enumerate(patterns):
        _pattern(pattern, f"{context}[{index}]")
    return patterns


def _repository_relative_path(value: Any, context: str) -> str:
    path = _string(value, context)
    pure = PurePosixPath(path)
    if (
        pure.is_absolute()
        or path != pure.as_posix()
        or not pure.parts
        or any(part in {"", ".", ".."} for part in pure.parts)
        or "\\" in path
    ):
        raise AuditError(f"{context} must be a normalized repository-relative path")
    return path


def _repository_relative_path_list(value: Any, context: str) -> list[str]:
    paths = _string_list(value, context)
    for index, path in enumerate(paths):
        _repository_relative_path(path, f"{context}[{index}]")
    return paths


def _validate_row_sequence(rows: list[dict[str, Any]], key: str, context: str) -> None:
    values = [row[key] for row in rows]
    if values != sorted(set(values)):
        raise AuditError(f"{context} must be sorted by {key} and duplicate-free")
    by_prefix: dict[str, list[int]] = {}
    for index, value in enumerate(values):
        match = ROW_ID.fullmatch(_string(value, f"{context}[{index}].{key}"))
        if match is None:
            raise AuditError(f"{context}[{index}].{key} must match PREFIX_001")
        by_prefix.setdefault(match.group(1), []).append(int(match.group(2)))
    for prefix, numbers in by_prefix.items():
        expected = list(range(1, len(numbers) + 1))
        if numbers != expected:
            raise AuditError(
                f"{context} prefix {prefix} must be contiguous from 001; got {numbers}"
            )


def _validate_source_binding_shape(binding: Any, context: str) -> dict[str, Any]:
    row = _object(binding, context)
    _exact_keys(row, SOURCE_BINDING_KEYS, context)
    _repository_relative_path(row["path"], f"{context}.path")
    size = _integer(row["bytes"], f"{context}.bytes")
    if size < 0:
        raise AuditError(f"{context}.bytes must be nonnegative")
    sha256 = _string(row["sha256"], f"{context}.sha256")
    git_blob_oid = _string(row["git_blob_oid"], f"{context}.git_blob_oid")
    if HEX64.fullmatch(sha256) is None:
        raise AuditError(f"{context}.sha256 must be lowercase hexadecimal")
    if HEX40.fullmatch(git_blob_oid) is None:
        raise AuditError(f"{context}.git_blob_oid must be lowercase hexadecimal")
    return row


def _validate_source_bindings(value: Any, context: str) -> list[dict[str, Any]]:
    rows = [
        _validate_source_binding_shape(item, f"{context}[{index}]")
        for index, item in enumerate(_array(value, context))
    ]
    paths = [row["path"] for row in rows]
    if paths != sorted(set(paths)):
        raise AuditError(f"{context} must be sorted by path and duplicate-free")
    return rows


def _validate_exemption(value: Any, context: str) -> dict[str, Any]:
    row = _object(value, context)
    _exact_keys(row, EXEMPTION_KEYS, context)
    _lean_name(row["declaration"], f"{context}.declaration")
    _string(row["reason"], f"{context}.reason")
    return row


def _validate_scope(value: Any, context: str) -> dict[str, Any]:
    row = _object(value, context)
    _exact_keys(row, SCOPE_KEYS, context)
    namespace = _lean_name(row["namespace"], f"{context}.namespace")
    module = _lean_name(row["module"], f"{context}.module")
    source_path = _repository_relative_path(
        row["source_path"], f"{context}.source_path"
    )
    expected_source_path = module.replace(".", "/") + ".lean"
    if source_path != expected_source_path:
        raise AuditError(
            f"{context}.source_path must be the canonical source for its module: "
            f"{expected_source_path}"
        )
    exemptions = [
        _validate_exemption(item, f"{context}.exemptions[{index}]")
        for index, item in enumerate(_array(row["exemptions"], f"{context}.exemptions"))
    ]
    names = [item["declaration"] for item in exemptions]
    if names != sorted(set(names)):
        raise AuditError(f"{context}.exemptions must be sorted and duplicate-free")
    for name in names:
        if not name.startswith(namespace + "."):
            raise AuditError(f"exemption {name} lies outside namespace {namespace}")
    return row


def _validate_declaration(value: Any, context: str) -> dict[str, Any]:
    row = _object(value, context)
    _exact_keys(row, DECLARATION_KEYS, context)
    _lean_name(row["name"], f"{context}.name")
    kind = _string(row["kind"], f"{context}.kind")
    if kind not in DECLARATION_KINDS:
        raise AuditError(f"{context}.kind is unsupported: {kind}")
    _lean_name_list(
        row["expected_audited_dependencies"],
        f"{context}.expected_audited_dependencies",
    )
    _lean_name_list(
        row["expected_external_foundation_dependencies"],
        f"{context}.expected_external_foundation_dependencies",
    )
    _pattern_list(row["required_dependencies"], f"{context}.required_dependencies")
    _pattern_list(row["forbidden_dependencies"], f"{context}.forbidden_dependencies")
    return row


def _validate_card(value: Any, context: str) -> dict[str, Any]:
    row = _object(value, context)
    _exact_keys(row, CARD_KEYS, context)
    _string(row["code"], f"{context}.code")
    role = _string(row["role"], f"{context}.role")
    if role not in ROLE_VOCABULARY:
        raise AuditError(f"{context}.role is not in the fixed vocabulary: {role}")
    stage = _integer(row["causal_stage"], f"{context}.causal_stage")
    if stage < 0:
        raise AuditError(f"{context}.causal_stage must be nonnegative")
    _string(row["opaque_description"], f"{context}.opaque_description")
    _string(row["reveal"], f"{context}.reveal")
    declarations = [
        _validate_declaration(item, f"{context}.declarations[{index}]")
        for index, item in enumerate(
            _array(row["declarations"], f"{context}.declarations")
        )
    ]
    names = [item["name"] for item in declarations]
    if not declarations or names != sorted(set(names)):
        raise AuditError(
            f"{context}.declarations must be non-empty, sorted, and duplicate-free"
        )
    return row


def _validate_kernel_theorem(value: Any, context: str) -> dict[str, Any]:
    row = _object(value, context)
    _exact_keys(row, KERNEL_THEOREM_KEYS, context)
    _lean_name(row["declaration"], f"{context}.declaration")
    _lean_name_list(row["expected_axioms"], f"{context}.expected_axioms")
    return row


def _validate_placeholder(value: Any, context: str) -> dict[str, Any]:
    row = _object(value, context)
    _exact_keys(row, PLACEHOLDER_KEYS, context)
    _string(row["id"], f"{context}.id")
    _string(row["reason"], f"{context}.reason")
    return row


def validate_manifest_shape(value: Any) -> dict[str, Any]:
    manifest = _object(value, "manifest")
    _exact_keys(manifest, MANIFEST_KEYS, "manifest")
    if manifest["schema_version"] != SCHEMA_VERSION:
        raise AuditError(f"manifest.schema_version must be {SCHEMA_VERSION}")
    if manifest["kind"] != MANIFEST_KIND:
        raise AuditError(f"manifest.kind must be {MANIFEST_KIND!r}")
    audit_id = _string(manifest["audit_id"], "manifest.audit_id")
    if AUDIT_ID.fullmatch(audit_id) is None:
        raise AuditError("manifest.audit_id must be an uppercase stable identifier")
    status = _string(manifest["status"], "manifest.status")
    if status not in {"provisional", "sealed"}:
        raise AuditError("manifest.status must be provisional or sealed")
    if manifest["role_vocabulary"] != list(ROLE_VOCABULARY):
        raise AuditError("manifest.role_vocabulary must equal the fixed role vocabulary")
    fresh_build_target = _lean_name(
        manifest["fresh_build_target"], "manifest.fresh_build_target"
    )
    load_bearing_source_paths = _repository_relative_path_list(
        manifest["load_bearing_source_paths"],
        "manifest.load_bearing_source_paths",
    )

    source_bindings = _validate_source_bindings(
        manifest["source_bindings"], "manifest.source_bindings"
    )
    source_paths = {row["path"] for row in source_bindings}

    scopes = [
        _validate_scope(item, f"manifest.scopes[{index}]")
        for index, item in enumerate(_array(manifest["scopes"], "manifest.scopes"))
    ]
    scope_keys = [(row["module"], row["namespace"]) for row in scopes]
    if scope_keys != sorted(set(scope_keys)):
        raise AuditError(
            "manifest.scopes must be sorted by (module, namespace) and duplicate-free"
        )
    modules = [row["module"] for row in scopes]
    if len(modules) != len(set(modules)):
        raise AuditError("manifest.scopes may name each compiled module only once")
    if scopes and fresh_build_target not in set(modules):
        raise AuditError(
            "manifest.fresh_build_target must name one exact scoped module"
        )
    for row in scopes:
        if row["source_path"] not in source_paths:
            raise AuditError(
                f"scope {(row['module'], row['namespace'])} names an unbound source "
                f"{row['source_path']}"
            )

    cards = [
        _validate_card(item, f"manifest.cards[{index}]")
        for index, item in enumerate(_array(manifest["cards"], "manifest.cards"))
    ]
    _validate_row_sequence(cards, "code", "manifest.cards")
    declarations: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {}
    for card in cards:
        for declaration in card["declarations"]:
            name = declaration["name"]
            if name in declarations:
                raise AuditError(f"declaration classified more than once: {name}")
            declarations[name] = (card, declaration)
            if not any(
                name.startswith(scope["namespace"] + ".") for scope in scopes
            ):
                raise AuditError(
                    f"classified declaration {name} lies outside every audit namespace"
                )
    wrong_theorem_roles = sorted(
        name
        for name, (card, declaration) in declarations.items()
        if declaration["kind"] == "theorem"
        and card["role"] != "theorem_conclusion"
    )
    if wrong_theorem_roles:
        raise AuditError(
            "all theorem declarations must live on theorem_conclusion cards: "
            f"{wrong_theorem_roles}"
        )

    exemptions = {
        exemption["declaration"]
        for scope in scopes
        for exemption in scope["exemptions"]
    }
    overlap = sorted(set(declarations) & exemptions)
    if overlap:
        raise AuditError(f"declarations cannot be both classified and exempt: {overlap}")

    declaration_names = set(declarations)
    for name, (_card, declaration) in declarations.items():
        audited = set(declaration["expected_audited_dependencies"])
        external = set(declaration["expected_external_foundation_dependencies"])
        if name in audited or name in external:
            raise AuditError(f"{name} cannot list itself as a dependency")
        unknown_audited = sorted(audited - declaration_names)
        if unknown_audited:
            raise AuditError(
                f"{name} has expected audited dependencies outside the inventory: "
                f"{unknown_audited}"
            )
        bad_external = sorted(
            dependency
            for dependency in external
            if not dependency.startswith("Foundation.") or dependency in declaration_names
        )
        if bad_external:
            raise AuditError(
                f"{name} has invalid expected external Foundation dependencies: "
                f"{bad_external}"
            )

    kernel_theorems = [
        _validate_kernel_theorem(item, f"manifest.kernel_theorems[{index}]")
        for index, item in enumerate(
            _array(manifest["kernel_theorems"], "manifest.kernel_theorems")
        )
    ]
    theorem_names = [row["declaration"] for row in kernel_theorems]
    if theorem_names != sorted(set(theorem_names)):
        raise AuditError(
            "manifest.kernel_theorems must be sorted by declaration and duplicate-free"
        )
    classified_theorems = sorted(
        name for name, (_card, declaration) in declarations.items()
        if declaration["kind"] == "theorem"
    )
    unknown_kernel_theorems = sorted(set(theorem_names) - set(classified_theorems))
    if unknown_kernel_theorems:
        raise AuditError(
            "manifest.kernel_theorems contains declarations not classified as theorems: "
            f"{unknown_kernel_theorems}"
        )
    wrong_kernel_roles = sorted(
        name
        for name in theorem_names
        if declarations[name][0]["role"] != "theorem_conclusion"
    )
    if wrong_kernel_roles:
        raise AuditError(
            "kernel theorems must live on theorem_conclusion cards: "
            f"{wrong_kernel_roles}"
        )

    placeholders = [
        _validate_placeholder(item, f"manifest.placeholders[{index}]")
        for index, item in enumerate(
            _array(manifest["placeholders"], "manifest.placeholders")
        )
    ]
    _validate_row_sequence(placeholders, "id", "manifest.placeholders")
    if status == "provisional":
        if not placeholders:
            raise AuditError("a provisional manifest must enumerate its blockers")
    else:
        if placeholders:
            raise AuditError("a sealed manifest cannot contain placeholders")
        if not source_bindings or not scopes or not cards:
            raise AuditError(
                "a sealed manifest requires source bindings, scopes, and cards"
            )
        if not kernel_theorems:
            raise AuditError("a sealed manifest requires at least one kernel theorem")
        if not load_bearing_source_paths:
            raise AuditError(
                "a sealed manifest requires explicit load-bearing source paths"
            )
        missing_load_bearing_bindings = sorted(
            set(load_bearing_source_paths) - source_paths
        )
        if missing_load_bearing_bindings:
            raise AuditError(
                "manifest.load_bearing_source_paths contains unbound paths: "
                f"{missing_load_bearing_bindings}"
            )
        missing_scoped_sources = sorted(
            {row["source_path"] for row in scopes} - set(load_bearing_source_paths)
        )
        if missing_scoped_sources:
            raise AuditError(
                "scoped sources must be declared load-bearing: "
                f"{missing_scoped_sources}"
            )
        missing_bindings = sorted(
            COMMON_REQUIRED_SEALED_BINDINGS - source_paths
        )
        if missing_bindings:
            raise AuditError(
                "a sealed manifest is missing required audit/build custody bindings: "
                f"{missing_bindings}"
            )
        expected_bound_paths = (
            COMMON_REQUIRED_SEALED_BINDINGS | set(load_bearing_source_paths)
        )
        if source_paths != expected_bound_paths:
            raise AuditError(
                "sealed source bindings must equal common custody plus declared "
                "load-bearing sources; "
                f"missing={sorted(expected_bound_paths - source_paths)}, "
                f"unlabeled={sorted(source_paths - expected_bound_paths)}"
            )
    return manifest


def _safe_repository_file(root: Path, relative: str) -> Path:
    pure = PurePosixPath(relative)
    cursor = root.resolve()
    for part in pure.parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise AuditError(f"source path traverses a symlink: {relative}")
    try:
        resolved = cursor.resolve(strict=True)
        resolved.relative_to(root.resolve())
    except (OSError, ValueError) as exc:
        raise AuditError(f"source path escapes or is missing: {relative}") from exc
    if not resolved.is_file():
        raise AuditError(f"source binding is not a regular file: {relative}")
    return resolved


def _git_blob_oid(content: bytes) -> str:
    header = f"blob {len(content)}\0".encode("ascii")
    return hashlib.sha1(header + content).hexdigest()


def verify_source_bindings(root: Path, manifest: dict[str, Any]) -> None:
    for binding in manifest["source_bindings"]:
        path = _safe_repository_file(root, binding["path"])
        content = path.read_bytes()
        observed = {
            "bytes": len(content),
            "git_blob_oid": _git_blob_oid(content),
            "sha256": hashlib.sha256(content).hexdigest(),
        }
        for field, actual in observed.items():
            if binding[field] != actual:
                raise AuditError(
                    f"source binding mismatch for {binding['path']} field {field}: "
                    f"expected={binding[field]!r}, actual={actual!r}"
                )


def _strip_lean_comments_and_strings(source: str, context: str) -> str:
    """Blank comments/strings while preserving line boundaries and code columns."""
    output = list(source)
    index = 0
    block_depth = 0
    in_line_comment = False
    in_string = False
    escaped = False
    while index < len(source):
        current = source[index]
        following = source[index + 1] if index + 1 < len(source) else ""
        if in_line_comment:
            if current == "\n":
                in_line_comment = False
            else:
                output[index] = " "
            index += 1
            continue
        if block_depth:
            if current == "/" and following == "-":
                output[index] = output[index + 1] = " "
                block_depth += 1
                index += 2
            elif current == "-" and following == "/":
                output[index] = output[index + 1] = " "
                block_depth -= 1
                index += 2
            else:
                if current != "\n":
                    output[index] = " "
                index += 1
            continue
        if in_string:
            if current != "\n":
                output[index] = " "
            if escaped:
                escaped = False
            elif current == "\\":
                escaped = True
            elif current == '"':
                in_string = False
            index += 1
            continue
        if current == "-" and following == "-":
            output[index] = output[index + 1] = " "
            in_line_comment = True
            index += 2
        elif current == "/" and following == "-":
            output[index] = output[index + 1] = " "
            block_depth = 1
            index += 2
        elif current == '"':
            output[index] = " "
            in_string = True
            index += 1
        else:
            index += 1
    if block_depth:
        raise AuditError(f"unterminated Lean block comment in {context}")
    if in_string:
        raise AuditError(f"unterminated Lean string in {context}")
    return "".join(output)


def source_declaration_inventory(
    root: Path, scope: dict[str, Any]
) -> dict[str, str]:
    relative = scope["source_path"]
    source = _safe_repository_file(root, relative).read_text(encoding="utf-8")
    stripped = _strip_lean_comments_and_strings(source, relative)
    inventory: dict[str, str] = {}
    namespace_parts: list[str] = []
    # (kind, source label, number of namespace segments introduced)
    blocks: list[tuple[str, str | None, int]] = []
    for line_number, line in enumerate(stripped.splitlines(), start=1):
        namespace_match = SOURCE_NAMESPACE.match(line)
        if namespace_match is not None:
            label = namespace_match.group("name")
            introduced = label.split(".")
            namespace_parts.extend(introduced)
            blocks.append(("namespace", label, len(introduced)))
            continue
        if line.lstrip().startswith("namespace"):
            raise AuditError(
                f"unsupported Lean namespace command at {relative}:{line_number}"
            )

        block_match = SOURCE_BLOCK.match(line)
        if block_match is not None:
            kind = block_match.group("kind")
            label = block_match.group("name")
            if kind == "mutual" and label is not None:
                raise AuditError(
                    f"unsupported named mutual block at {relative}:{line_number}"
                )
            blocks.append((kind, label, 0))
            continue

        end_match = SOURCE_END.match(line)
        if end_match is not None:
            if not blocks:
                raise AuditError(
                    f"unmatched Lean end command at {relative}:{line_number}"
                )
            kind, label, introduced = blocks.pop()
            end_label = end_match.group("name")
            if end_label is not None:
                accepted_labels = {label} if label is not None else set()
                if label is not None:
                    accepted_labels.add(label.rsplit(".", 1)[-1])
                if end_label not in accepted_labels:
                    raise AuditError(
                        f"mismatched Lean end label {end_label!r} for {kind} "
                        f"{label!r} at {relative}:{line_number}"
                    )
            if kind == "namespace":
                if introduced <= 0 or introduced > len(namespace_parts):
                    raise AuditError(
                        f"invalid namespace stack at {relative}:{line_number}"
                    )
                del namespace_parts[-introduced:]
            continue
        if line.lstrip().startswith("end"):
            raise AuditError(
                f"unsupported Lean end command at {relative}:{line_number}"
            )

        match = SOURCE_DECLARATION.match(line)
        if match is None:
            if SOURCE_DECLARATION_HEAD.match(line):
                raise AuditError(
                    f"unsupported or anonymous source declaration at "
                    f"{relative}:{line_number}"
                )
            continue
        access = set(match.group("access").split())
        unsupported_access = sorted(access & {"private", "local", "scoped"})
        if unsupported_access:
            raise AuditError(
                f"unsupported source declaration access {unsupported_access} at "
                f"{relative}:{line_number}; audited declarations must be public"
            )
        current_namespace = ".".join(namespace_parts)
        scope_namespace = scope["namespace"]
        if not (
            current_namespace == scope_namespace
            or current_namespace.startswith(scope_namespace + ".")
        ):
            raise AuditError(
                f"public source declaration lies outside scoped namespace "
                f"{scope_namespace}: {relative}:{line_number} in "
                f"{current_namespace or '<root>'}"
            )
        name = f"{current_namespace}.{match.group('name')}"
        if name in inventory:
            raise AuditError(f"duplicate public source declaration {name}")
        kind = match.group("kind")
        inventory[name] = "theorem" if kind == "lemma" else kind
    if blocks:
        rendered = [f"{kind}:{label or '<anonymous>'}" for kind, label, _ in blocks]
        raise AuditError(
            f"unterminated Lean namespace/block stack in {relative}: {rendered}"
        )
    return inventory


def verify_source_declaration_inventory(
    root: Path, manifest: dict[str, Any]
) -> dict[tuple[str, str], list[str]]:
    classified: dict[str, dict[str, Any]] = {
        declaration["name"]: declaration
        for card in manifest["cards"]
        for declaration in card["declarations"]
    }
    observed_all: dict[str, tuple[str, str]] = {}
    observed_kinds: dict[str, str] = {}
    observed_by_scope: dict[tuple[str, str], list[str]] = {}
    for scope in manifest["scopes"]:
        observed = source_declaration_inventory(root, scope)
        scope_key = (scope["module"], scope["namespace"])
        observed_by_scope[scope_key] = sorted(observed)
        for name, kind in observed.items():
            if name in observed_all:
                raise AuditError(
                    f"source declaration {name} appears in both "
                    f"{observed_all[name]} and "
                    f"{(scope['module'], scope['source_path'])}"
                )
            observed_all[name] = (scope["module"], scope["source_path"])
            observed_kinds[name] = kind

    missing = sorted(set(classified) - set(observed_all))
    unclassified = sorted(set(observed_all) - set(classified))
    if missing or unclassified:
        raise AuditError(
            "source declaration inventory mismatch across module-qualified scopes; "
            f"missing={missing}, unclassified={unclassified}"
        )
    for name in sorted(classified):
        if classified[name]["kind"] != observed_kinds[name]:
            raise AuditError(
                f"source declaration kind mismatch for {name}: "
                f"manifest={classified[name]['kind']}, source={observed_kinds[name]}"
            )
    return observed_by_scope


def read_axiom_allowlist(path: Path) -> set[str]:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise AuditError(f"cannot read axiom allowlist {path}: {exc}") from exc
    allowed = {
        line.strip()
        for line in lines
        if line.strip() and not line.lstrip().startswith("#")
    }
    if not allowed:
        raise AuditError(f"axiom allowlist {path} is empty")
    return allowed


def _matches_pattern(declaration: str, pattern: str) -> bool:
    if pattern.endswith(".*"):
        prefix = pattern[:-2]
        return declaration == prefix or declaration.startswith(prefix + ".")
    return declaration == pattern


def _report_card_projection(manifest: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {
            "code": card["code"],
            "declarations": [row["name"] for row in card["declarations"]],
            "role": card["role"],
        }
        for card in manifest["cards"]
    ]


def validate_semantic_report(
    manifest: dict[str, Any],
    report_value: Any,
    allowed_axioms: set[str],
    source_scope_inventory: dict[tuple[str, str], list[str]],
) -> None:
    report = _object(report_value, "semantic report")
    _exact_keys(report, REPORT_KEYS, "semantic report")
    if report["schema_version"] != SCHEMA_VERSION:
        raise AuditError(f"semantic report schema_version must be {SCHEMA_VERSION}")
    if report["kind"] != SEMANTIC_REPORT_KIND:
        raise AuditError(f"semantic report kind must be {SEMANTIC_REPORT_KIND!r}")
    if report["audit_id"] != manifest["audit_id"]:
        raise AuditError("semantic report audit_id does not match the manifest")
    if report["fresh_build_target"] != manifest["fresh_build_target"]:
        raise AuditError(
            "semantic report fresh_build_target does not match the manifest"
        )
    report_load_bearing = _repository_relative_path_list(
        report["load_bearing_source_paths"],
        "semantic report.load_bearing_source_paths",
    )
    if report_load_bearing != manifest["load_bearing_source_paths"]:
        raise AuditError(
            "semantic report load-bearing source paths do not match the manifest"
        )
    report_sources = _validate_source_bindings(
        report["source_bindings"], "semantic report.source_bindings"
    )
    if report_sources != manifest["source_bindings"]:
        raise AuditError("semantic report source bindings do not match the manifest")

    report_scopes = []
    for index, item in enumerate(
        _array(report["scopes"], "semantic report.scopes")
    ):
        context = f"semantic report.scopes[{index}]"
        row = _object(item, context)
        _exact_keys(row, REPORT_SCOPE_KEYS, context)
        _lean_name(row["namespace"], f"{context}.namespace")
        _lean_name(row["module"], f"{context}.module")
        _lean_name_list(row["declarations"], f"{context}.declarations")
        report_scopes.append(row)
    report_scope_keys = [
        (row["module"], row["namespace"]) for row in report_scopes
    ]
    if report_scope_keys != sorted(set(report_scope_keys)):
        raise AuditError(
            "semantic report scopes must be sorted by (module, namespace) "
            "and duplicate-free"
        )
    manifest_scope_keys = [
        (row["module"], row["namespace"]) for row in manifest["scopes"]
    ]
    if report_scope_keys != manifest_scope_keys:
        raise AuditError("semantic report scopes do not match the manifest")
    for row in report_scopes:
        scope_key = (row["module"], row["namespace"])
        expected = source_scope_inventory[scope_key]
        if row["declarations"] != expected:
            missing = sorted(set(expected) - set(row["declarations"]))
            misplaced = sorted(set(row["declarations"]) - set(expected))
            raise AuditError(
                f"semantic scope/source ownership mismatch for {scope_key}; "
                f"missing={missing}, misplaced={misplaced}"
            )

    classified_names = {
        declaration["name"]
        for card in manifest["cards"]
        for declaration in card["declarations"]
    }
    scoped_owner: dict[str, tuple[str, str]] = {}
    for row in report_scopes:
        scope_key = (row["module"], row["namespace"])
        for name in row["declarations"]:
            if name in scoped_owner:
                raise AuditError(
                    f"semantic declaration {name} appears in scopes "
                    f"{scoped_owner[name]} and {scope_key}"
                )
            scoped_owner[name] = scope_key
    missing = sorted(classified_names - set(scoped_owner))
    unclassified = sorted(set(scoped_owner) - classified_names)
    if missing or unclassified:
        raise AuditError(
            "module-qualified semantic scope coverage mismatch; "
            f"missing={missing}, unclassified={unclassified}"
        )

    report_cards = []
    for index, item in enumerate(_array(report["cards"], "semantic report.cards")):
        context = f"semantic report.cards[{index}]"
        row = _object(item, context)
        _exact_keys(row, REPORT_CARD_KEYS, context)
        _string(row["code"], f"{context}.code")
        _string(row["role"], f"{context}.role")
        _lean_name_list(row["declarations"], f"{context}.declarations")
        report_cards.append(row)
    if report_cards != _report_card_projection(manifest):
        raise AuditError(
            "semantic report card/role/declaration projection does not match the manifest"
        )

    report_declarations: dict[str, dict[str, Any]] = {}
    rows = _array(report["declarations"], "semantic report.declarations")
    for index, item in enumerate(rows):
        context = f"semantic report.declarations[{index}]"
        row = _object(item, context)
        _exact_keys(row, REPORT_DECLARATION_KEYS, context)
        name = _lean_name(row["name"], f"{context}.name")
        kind = _string(row["kind"], f"{context}.kind")
        if kind not in DECLARATION_KINDS:
            raise AuditError(f"{context}.kind is unsupported: {kind}")
        audited_dependencies = _lean_name_list(
            row["audited_transitive_dependencies"],
            f"{context}.audited_transitive_dependencies",
        )
        external_dependencies = _lean_name_list(
            row["external_direct_foundation_dependencies"],
            f"{context}.external_direct_foundation_dependencies",
        )
        bad_dependencies = [
            dependency
            for dependency in audited_dependencies + external_dependencies
            if not dependency.startswith("Foundation.")
        ]
        if bad_dependencies:
            raise AuditError(
                f"{context} contains non-Foundation dependencies: {bad_dependencies}"
            )
        if name in audited_dependencies or name in external_dependencies:
            raise AuditError(f"{context} contains a self dependency")
        axioms = _lean_name_list(row["axioms"], f"{context}.axioms")
        forbidden_axioms = sorted(set(axioms) - allowed_axioms)
        if forbidden_axioms:
            raise AuditError(
                f"{name} uses axioms outside AXIOM_ALLOWLIST.txt: {forbidden_axioms}"
            )
        if name in report_declarations:
            raise AuditError(f"duplicate semantic declaration row: {name}")
        report_declarations[name] = row
    row_names = list(report_declarations)
    if row_names != sorted(row_names):
        raise AuditError("semantic report declarations must be sorted by name")
    scoped_names = {
        name for scope in report_scopes for name in scope["declarations"]
    }
    if set(report_declarations) != scoped_names:
        raise AuditError(
            "semantic declaration rows must cover the scoped declaration inventory exactly"
        )

    manifest_declarations: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {}
    for card in manifest["cards"]:
        for declaration in card["declarations"]:
            manifest_declarations[declaration["name"]] = (card, declaration)
    audited_names = set(manifest_declarations)
    stages = {
        name: card["causal_stage"]
        for name, (card, _declaration) in manifest_declarations.items()
    }
    for name, (card, expected) in manifest_declarations.items():
        actual = report_declarations[name]
        kind_matches = actual["kind"] == expected["kind"] or (
            expected["kind"] == "instance" and actual["kind"] in {"def", "theorem"}
        )
        if not kind_matches:
            raise AuditError(
                f"declaration kind mismatch for {name}: "
                f"manifest={expected['kind']}, report={actual['kind']}"
            )
        actual_audited = actual["audited_transitive_dependencies"]
        actual_external = actual["external_direct_foundation_dependencies"]
        unknown_audited = sorted(set(actual_audited) - audited_names)
        if unknown_audited:
            raise AuditError(
                f"semantic report marks unaudited declarations as audited dependencies "
                f"for {name}: {unknown_audited}"
            )
        misclassified_external = sorted(set(actual_external) & audited_names)
        if misclassified_external:
            raise AuditError(
                f"semantic report marks audited declarations as external dependencies "
                f"for {name}: {misclassified_external}"
            )
        if actual_audited != expected["expected_audited_dependencies"]:
            raise AuditError(
                f"audited dependency drift for {name}: "
                f"manifest={expected['expected_audited_dependencies']}, "
                f"report={actual_audited}"
            )
        if actual_external != expected["expected_external_foundation_dependencies"]:
            raise AuditError(
                f"external Foundation dependency drift for {name}: "
                f"manifest={expected['expected_external_foundation_dependencies']}, "
                f"report={actual_external}"
            )
        dependencies = set(actual_audited) | set(actual_external)
        for pattern in expected["required_dependencies"]:
            if not any(_matches_pattern(dependency, pattern) for dependency in dependencies):
                raise AuditError(f"required dependency {pattern} is absent from {name}")
        for pattern in expected["forbidden_dependencies"]:
            matches = sorted(
                dependency
                for dependency in dependencies
                if _matches_pattern(dependency, pattern)
            )
            if matches:
                raise AuditError(
                    f"forbidden dependency {pattern} reached by {name}: {matches}"
                )
        for dependency in actual_audited:
            dependency_card = manifest_declarations[dependency][0]
            if (
                dependency_card["code"] != card["code"]
                and stages[dependency] >= card["causal_stage"]
            ):
                raise AuditError(
                    f"causal-stage back edge: {name} at stage {card['causal_stage']} "
                    f"depends on {dependency} at stage {stages[dependency]}"
                )

    kernel_rows = {
        row["declaration"]: row for row in manifest["kernel_theorems"]
    }
    for name, row in kernel_rows.items():
        actual = report_declarations[name]
        if actual["kind"] != "theorem":
            raise AuditError(f"kernel theorem row {name} does not name a theorem")
        if actual["axioms"] != row["expected_axioms"]:
            raise AuditError(
                f"axiom drift for {name}: manifest={row['expected_axioms']}, "
                f"report={actual['axioms']}"
            )


def validate_repository(
    root: Path,
    manifest_path: Path,
    semantic_report_path: Path | None = None,
    *,
    provisional_shape_only: bool = False,
) -> dict[str, Any]:
    manifest = validate_manifest_shape(read_canonical_json(manifest_path))
    verify_source_bindings(root, manifest)
    source_scope_inventory = verify_source_declaration_inventory(root, manifest)
    if manifest["status"] == "provisional":
        if not provisional_shape_only:
            blockers = ", ".join(row["id"] for row in manifest["placeholders"])
            raise AuditError(
                "provisional manifest cannot certify; unresolved placeholders: "
                + blockers
            )
        if semantic_report_path is not None:
            raise AuditError("a provisional shape check cannot consume a semantic report")
        return {
            "audit_id": manifest["audit_id"],
            "certified": False,
            "placeholders": len(manifest["placeholders"]),
            "status": "provisional_shape_valid",
        }
    if provisional_shape_only:
        raise AuditError("--validate-provisional-shape is invalid for a sealed manifest")
    if semantic_report_path is None:
        raise AuditError("a sealed manifest requires a Lean semantic report")
    report = read_canonical_json(semantic_report_path)
    allowed_axioms = read_axiom_allowlist(root / "AXIOM_ALLOWLIST.txt")
    validate_semantic_report(
        manifest, report, allowed_axioms, source_scope_inventory
    )
    return {
        "audit_id": manifest["audit_id"],
        "cards": len(manifest["cards"]),
        "certified": False,
        "declarations": sum(len(card["declarations"]) for card in manifest["cards"]),
        "status": "semantic_report_validated",
    }


def _bounded_process_failure(
    label: str, completed: subprocess.CompletedProcess[str]
) -> AuditError:
    combined = (completed.stdout + "\n" + completed.stderr).strip()
    if len(combined) > 6000:
        combined = combined[-6000:]
    return AuditError(
        f"{label} failed with exit {completed.returncode}: {combined}"
    )


def _run_checked(argv: list[str], root: Path, label: str) -> None:
    try:
        completed = subprocess.run(
            argv,
            cwd=root,
            check=False,
            capture_output=True,
            text=True,
            timeout=1800,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise AuditError(f"{label} could not complete: {exc}") from exc
    if completed.returncode != 0:
        raise _bounded_process_failure(label, completed)


def _compiled_module_identity(root: Path, relative: Path) -> dict[str, Any]:
    absolute = _safe_repository_file(root, relative.as_posix())
    content = absolute.read_bytes()
    return {
        "bytes": len(content),
        "path": relative.as_posix(),
        "sha256": hashlib.sha256(content).hexdigest(),
    }


def compiled_module_paths(manifest: dict[str, Any]) -> tuple[Path, ...]:
    """Return exact local olean custody paths for every audited module."""
    return tuple(
        Path(".lake/build/lib/lean")
        / Path(*scope["module"].split(".")).with_suffix(".olean")
        for scope in manifest["scopes"]
    )


def generate_fresh_semantic_report(
    root: Path, manifest_path: Path, output_path: Path
) -> list[dict[str, Any]]:
    """Content-build the exact module, run the bound probe, and record oleans.

    This is the only CLI path to a sealed result.  The public validation API
    accepts a report for hostile unit fixtures, but the command-line seal never
    accepts a caller-supplied semantic JSON artifact.
    """
    manifest = validate_manifest_shape(read_canonical_json(manifest_path))
    module_paths = compiled_module_paths(manifest)
    _run_checked(
        ["lake", "build", manifest["fresh_build_target"]],
        root,
        f"fresh {manifest['audit_id']} Lake build",
    )
    before = [
        _compiled_module_identity(root, relative)
        for relative in module_paths
    ]
    _run_checked(
        [
            "lake",
            "env",
            "lean",
            "--run",
            SEMANTIC_PROBE.as_posix(),
            "--",
            "--manifest",
            str(manifest_path.resolve()),
            "--output",
            str(output_path.resolve()),
        ],
        root,
        "compiled opaque-definition semantic probe",
    )
    after = [
        _compiled_module_identity(root, relative)
        for relative in module_paths
    ]
    if before != after:
        raise AuditError("compiled module identity changed while the probe was running")
    return after


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--validate-provisional-shape",
        action="store_true",
        help="validate an explicitly non-certifying provisional manifest shape",
    )
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.validate_provisional_shape:
            result = validate_repository(
                args.root,
                args.manifest,
                provisional_shape_only=True,
            )
        else:
            manifest = validate_manifest_shape(read_canonical_json(args.manifest))
            verify_source_bindings(args.root, manifest)
            verify_source_declaration_inventory(args.root, manifest)
            if manifest["status"] != "sealed":
                result = validate_repository(args.root, args.manifest)
            else:
                with tempfile.TemporaryDirectory(
                    prefix="opaque-definition-audit-"
                ) as temporary:
                    # One canonical snapshot owns build target, probe input,
                    # and final validation.  A caller cannot swap manifests
                    # between those three custody steps.
                    snapshot_path = Path(temporary) / "manifest.json"
                    snapshot_path.write_bytes(canonical_bytes(manifest))
                    report_path = Path(temporary) / "semantic-report.json"
                    compiled_modules = generate_fresh_semantic_report(
                        args.root, snapshot_path, report_path
                    )
                    result = validate_repository(
                        args.root, snapshot_path, report_path
                    )
                    if result["status"] != "semantic_report_validated":
                        raise AuditError(
                            "fresh semantic report did not reach the validated state"
                        )
                    result = {
                        **result,
                        "certified": True,
                        "compiled_modules": compiled_modules,
                        "status": "sealed",
                    }
    except AuditError as exc:
        print(f"opaque-definition audit: FAIL: {exc}", file=sys.stderr)
        return 1
    if result["certified"]:
        print(
            "opaque-definition audit: PASS: "
            f"{result['audit_id']} ({result['cards']} cards, "
            f"{result['declarations']} declarations)"
        )
        for binding in result["compiled_modules"]:
            print(
                "compiled module: "
                f"{binding['path']} bytes={binding['bytes']} "
                f"sha256={binding['sha256']}"
            )
    else:
        print(
            "opaque-definition audit: SHAPE ONLY, NOT CERTIFIED: "
            f"{result['audit_id']} ({result['placeholders']} placeholders)"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
