#!/usr/bin/env python3
"""Design-time probe for the evidence-ledger v2 contract.  NOT PART OF THE RIG.

This module imports nothing from ``rig.py``, writes no file, publishes no
receipt, and grants no claim, capability, evidence, or rung credit.  It exists
so that a referee does not have to take the design document's word for anything.
It measures three things and prints them:

1.  what the v2 schema mechanically ENFORCES under the pinned primary validator
    (``foundationctl.schema_errors``);
2.  what the v2 schema ACCEPTS even though the design says it must not, each
    mapped to the named obligation (LO-n) that still has no checker; and
3.  whether every repository path named by the design resolves.

Every JSON object constructed here is a SYNTHETIC PROBE built in memory to
exercise the schema.  None of them is a record, none of them is evidence, and
none of them may ever be copied into ``experiments/lm_core/evidence_ledger.json``.
Synthetic provenance deliberately points at a path that does not exist; that
non-existence is itself one of the measurements (obligation LO-4).

Usage::

    python3 experiments/lm_core/design_probe_ledger_v2.py

Exit status 0 means every enforcement assertion held and every declared path
resolved.  Any other status means the design document is overclaiming and must
be corrected before review.
"""

from __future__ import annotations

import copy
import importlib.machinery
import importlib.util
import json
import re
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SCHEMA_PATH = HERE / "evidence_ledger_v2.schema.json"
SPEC_PATH = HERE / "EVIDENCE_LEDGER_V2_DESIGN.md"
PROBE_PATH = Path(__file__).resolve()
FOUNDATIONCTL_PATH = ROOT / "foundationctl"

SYNTHETIC_PREFIX = "SYNTHETIC-PROBE"
SYNTHETIC_SOURCE = "synthetic/SYNTHETIC-PROBE-SOURCE-THAT-DOES-NOT-EXIST.md"

PRIMARY_KEYWORDS = {
    "type", "const", "enum", "minLength", "pattern", "format",
    "minItems", "uniqueItems", "items", "required", "properties",
    "additionalProperties",
}
FORBIDDEN_KEYWORDS = {
    "$ref", "$defs", "allOf", "anyOf", "oneOf", "not", "if", "then", "else",
    "maxItems", "maxLength", "propertyNames", "patternProperties",
    "dependentRequired", "contains",
}
ANNOTATION_KEYWORDS = {"description", "title", "$schema", "$id"}

PATH_TOKEN = re.compile(r"[A-Za-z0-9_][A-Za-z0-9._/-]*/[A-Za-z0-9._/-]*\.(?:json|py|md|lean|txt|toml|sh|yaml)")
URL = re.compile(r"https?://\S+")


class ProbeFailure(AssertionError):
    """Raised when the artifact does not have a property the design claims."""


def load_schema_errors():
    """Import the pinned primary validator without importing it as a package."""
    spec = importlib.util.spec_from_loader(
        "foundationctl_probe",
        importlib.machinery.SourceFileLoader("foundationctl_probe", str(FOUNDATIONCTL_PATH)),
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.schema_errors


def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise ProbeFailure(f"duplicate JSON key in schema: {key}")
        out[key] = value
    return out


# ---------------------------------------------------------------------------
# schema walking
# ---------------------------------------------------------------------------


def walk_schema(node: Any, path: str, seen: list[tuple[str, str]]) -> None:
    """Collect (json-pointer, keyword) for every schema keyword actually used."""
    if not isinstance(node, dict):
        return
    for key, value in node.items():
        if key == "properties" and isinstance(value, dict):
            seen.append((path, key))
            for prop, subschema in value.items():
                walk_schema(subschema, f"{path}/properties/{prop}", seen)
        elif key == "items" and isinstance(value, dict):
            seen.append((path, key))
            walk_schema(value, f"{path}/items", seen)
        elif key == "additionalProperties" and isinstance(value, dict):
            seen.append((path, key))
            walk_schema(value, f"{path}/additionalProperties", seen)
        else:
            seen.append((path, key))


def collect_subobjects(node: Any, name: str, path: str, found: list[tuple[str, Any]]) -> None:
    """Collect every schema node that sits under a property called ``name``."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "properties" and isinstance(value, dict):
                for prop, subschema in value.items():
                    if prop == name:
                        found.append((f"{path}/properties/{prop}", subschema))
                    collect_subobjects(subschema, name, f"{path}/properties/{prop}", found)
            elif isinstance(value, (dict, list)):
                collect_subobjects(value, name, f"{path}/{key}", found)
    elif isinstance(node, list):
        for index, item in enumerate(node):
            collect_subobjects(item, name, f"{path}[{index}]", found)


# ---------------------------------------------------------------------------
# synthetic probe objects
# ---------------------------------------------------------------------------


def synthetic_provenance() -> dict[str, Any]:
    return {
        "root_id": "FOUNDATION",
        "component_id": "NONE",
        "canonical_ref": "refs/heads/main",
        "commit": "0" * 40,
        "path": SYNTHETIC_SOURCE,
        "sha256": "0" * 64,
        "blob": "0" * 40,
        "bytes": 1,
        "resolution_status": "resolved_at_named_commit",
    }


def synthetic_common(record_id: str, record_type: str) -> dict[str, Any]:
    axis = {
        "demonstrated": ("demo_source_asserted", "demo_none"),
        "independently_validated": ("indep_source_asserted", "indep_none"),
        "integrated": ("integ_none", "integ_none"),
    }
    return {
        "record_id": record_id,
        "record_type": record_type,
        "title": "SYNTHETIC PROBE - not a record",
        "statement": "SYNTHETIC PROBE - not a record",
        "scope_ceiling": "SYNTHETIC PROBE - establishes nothing.",
        "entry_state": "legacy_discovered_unadjudicated",
        "credit": {
            "authority": "legacy_import_no_claim_capability_or_rung_credit",
            "counts_toward_gate": False,
            "grants_capability_credit": False,
            "grants_claim_credit": False,
            "grants_rung_credit": False,
            "promotes_packet_stage": False,
        },
        "states": {
            name: {
                "source_asserted_value": asserted,
                "adjudicated_value": adjudicated,
                "basis_record_ids": [],
                "basis_note": "SYNTHETIC PROBE",
            }
            for name, (asserted, adjudicated) in axis.items()
        },
        "provenance": synthetic_provenance(),
        "evidence_tier": "unassessed_at_import",
        "known_defects": ["SYNTHETIC PROBE"],
        "intended_integration_point": {
            "kind": "organ_rung",
            "organ_id": "BODY",
            "feature_flag": "organ.body",
            "rung_ids": ["BODY-1"],
            "clocks": ["C0"],
            "statement": "SYNTHETIC PROBE",
        },
        "import_receipt": {
            "session": "20260101T000000Z-synthetic-probe-00000000",
            "actor": "synthetic-probe",
            "role": "builder",
            "packet": "LM-CORE-RIG",
            "imported_utc": "2026-01-01T00:00:00.000000Z",
            "import_event_id": "20260101T000000Z-LM-CORE-RIG-artifact-000000000000",
        },
    }


def synthetic_mechanism() -> dict[str, Any]:
    record = synthetic_common("LMEV-MECH-0000", "mechanism")
    record.update(
        {
            "claim_id": "LM-BODY-RECIPROCAL",
            "mechanism_kind": "formal_result",
            "formal_basis": [],
            "empirical_artifacts": [],
            "deterministic_controls": [
                {
                    "control_id": "CTL-0000",
                    "control_kind": "ablation",
                    "statement": "SYNTHETIC PROBE",
                    "expected_outcome_if_mechanism_absent": "SYNTHETIC PROBE",
                    "control_can_win": True,
                    "stream_key": {"organ": "BODY", "arm": "probe", "episode": 0, "replicate": 0},
                    "import_status": "specified_not_run",
                }
            ],
        }
    )
    return record


def synthetic_negative() -> dict[str, Any]:
    record = synthetic_common("LMEV-NEG-0000", "negative")
    record["intended_integration_point"]["kind"] = "rig_harness"
    record.update(
        {
            "negative_kind": "no_effect_under_control",
            "falsified_statement": "SYNTHETIC PROBE",
            "falsification_scope": {
                "scope_kind": "single_configuration",
                "scope_statement": "SYNTHETIC PROBE",
                "does_not_generalize_beyond": "SYNTHETIC PROBE",
                "cohort_statement": "SYNTHETIC PROBE",
            },
            "positive_control": {"present": "unknown_at_import", "statement": "SYNTHETIC PROBE"},
            "bears_on_record_ids": [],
        }
    )
    return record


def synthetic_retraction() -> dict[str, Any]:
    record = synthetic_common("LMEV-RETR-0000", "retraction")
    record["intended_integration_point"]["kind"] = "contract_process"
    record.update(
        {
            "superseded_assertion": {
                "statement": "SYNTHETIC PROBE",
                "asserted_record_id": "NONE",
                "asserted_provenance": synthetic_provenance(),
            },
            "replacement": {
                "replacement_kind": "void_no_replacement",
                "statement": "SYNTHETIC PROBE",
                "replacement_provenance": synthetic_provenance(),
            },
            "forcing_adjudication": {
                "review_record_id": "LMEV-REV-0000",
                "verdict": "FATAL",
                "adjudication_provenance": synthetic_provenance(),
            },
            "retraction_completeness": [
                {"site_status": "stamped_erratum", "site_provenance": synthetic_provenance()}
            ],
        }
    )
    return record


def synthetic_defect() -> dict[str, Any]:
    record = synthetic_common("LMEV-DEF-0000", "defect")
    record["intended_integration_point"]["kind"] = "rig_harness"
    record.update(
        {
            "defect_surface": "instrument",
            "severity": "unassessed",
            "fix_status": {
                "state": "unknown_at_import",
                "fix_provenance": synthetic_provenance(),
                "verification": {"kind": "none", "statement": "SYNTHETIC PROBE"},
            },
            "invalidates_record_ids": [],
        }
    )
    return record


def synthetic_review() -> dict[str, Any]:
    record = synthetic_common("LMEV-REV-0000", "review")
    record["intended_integration_point"]["kind"] = "contract_process"
    record.update(
        {
            "review_kind": "design",
            "verdict": "PASS",
            "verdict_scope": "SYNTHETIC PROBE",
            "reviewed_object": {
                "object_kind": "file",
                "object_statement": "SYNTHETIC PROBE",
                "digest_pinned": True,
                "provenance": synthetic_provenance(),
            },
            "reviewer": {
                "actor": "synthetic-probe",
                "freshness": "unknown_at_import",
                "independence": "unknown_at_import",
            },
            "punches": [],
        }
    )
    return record


EMPTY_LEDGER: dict[str, Any] = {
    "schema_version": 2,
    "kind": "mechanism_evidence_ledger",
    "authority": "legacy_discovered_unadjudicated_import_no_claim_capability_or_rung_credit",
    "packet": "LM-CORE-RIG",
    "architecture": {
        "blob": "b58d752cabd814add187fc45d2c06a008cc4a099",
        "bytes": 245384,
        "commit": "a12131198c1b7eb5eedba6d600ae306375996ccd",
        "id": "LM-ARCH-V3",
        "path": "program/architecture/living_mind.json",
        "sha256": "19762f8f4c655ec931e9823bf7ffdd89b89b981d46cc48dfea5c3599a6e418d9",
        "version": "3.5.1-scout-profile-semantic-seal",
    },
    "registry_binding": {
        "path": "program/repositories_v1_2.json",
        "sha256": "1889a9f899b1c801e07122d718b125d7fa5e45b7b0180e0e8d2b93537173e890",
        "bytes": 8073,
        "registry_version": "1.2.0",
    },
    "records": {"mechanism": [], "negative": [], "retraction": [], "defect": [], "review": []},
}


def populated_probe_ledger() -> dict[str, Any]:
    ledger = copy.deepcopy(EMPTY_LEDGER)
    ledger["records"] = {
        "mechanism": [synthetic_mechanism()],
        "negative": [synthetic_negative()],
        "retraction": [synthetic_retraction()],
        "defect": [synthetic_defect()],
        "review": [synthetic_review()],
    }
    return ledger


# ---------------------------------------------------------------------------
# mutants
# ---------------------------------------------------------------------------


def mutate(fn) -> dict[str, Any]:
    ledger = populated_probe_ledger()
    fn(ledger)
    return ledger


def must_reject_cases() -> list[tuple[str, str, dict[str, Any]]]:
    """(guarantee, description, mutant) triples the schema must reject."""

    def m01(l):
        l["records"]["mechanism"][0]["credit"]["counts_toward_gate"] = True

    def m02(l):
        l["records"]["mechanism"][0]["credit"]["counts_toward_gate"] = 1

    def m03(l):
        l["records"]["mechanism"][0]["credit"]["grants_capability_credit"] = True

    def m04(l):
        l["records"]["negative"][0]["entry_state"] = "adjudicated"

    def m05(l):
        l["records"]["mechanism"][0]["states"]["demonstrated"]["adjudicated_value"] = "demo_rig_reproduced"

    def m06(l):
        l["records"]["mechanism"][0]["states"]["works"] = True

    def m07(l):
        l["records"]["mechanism"][0]["states"]["demonstrated"]["source_asserted_value"] = "integ_source_asserted"

    def m08(l):
        l["records"]["mechanism"][0]["record_type"] = "negative"

    def m09(l):
        l["records"]["mechanism"].append(synthetic_negative())

    def m10(l):
        l["records"]["mechanism"][0]["record_id"] = "LMEV-NEG-0001"

    def m11(l):
        l["records"]["mechanism"][0]["deterministic_controls"] = []

    def m12(l):
        l["records"]["mechanism"][0]["deterministic_controls"][0]["import_status"] = "run_in_rig"

    def m13(l):
        l["records"]["mechanism"][0]["deterministic_controls"][0]["control_can_win"] = False

    def m14(l):
        l["records"]["review"][0]["verdict"] = "PASS-WITH-NOTES"

    def m15(l):
        del l["records"]["mechanism"][0]["provenance"]["sha256"]

    def m16(l):
        l["records"]["mechanism"][0]["provenance"]["resolution_status"] = "unresolved"

    def m17(l):
        l["records"]["mechanism"][0]["provenance"]["root_id"] = "COMPRESSION"

    def m18(l):
        l["records"]["mechanism"][0]["import_receipt"]["role"] = "author"

    def m19(l):
        l["records"]["defect"][0]["known_defects"] = []

    def m20(l):
        l["records"]["mechanism"][0]["works"] = True

    def m21(l):
        l["records"]["works"] = []

    def m22(l):
        l["records"] = []

    def m23(l):
        l["schema_version"] = 1

    def m24(l):
        del l["records"]["negative"]

    def m25(l):
        del l["records"]["defect"][0]["fix_status"]["state"]

    def m26(l):
        del l["records"]["retraction"][0]["forcing_adjudication"]

    def m27(l):
        l["records"]["retraction"][0]["retraction_completeness"] = []

    def m28(l):
        l["records"]["negative"][0]["falsification_scope"]["does_not_generalize_beyond"] = ""

    def m29(l):
        l["authority"] = "development_registry_no_claim_or_rung_credit"

    def m30(l):
        l["records"]["review"][0]["reviewed_object"]["digest_pinned"] = False

    return [
        ("creditless entry", "credit.counts_toward_gate := true", mutate(m01)),
        ("creditless entry", "credit.counts_toward_gate := 1 (int, not bool)", mutate(m02)),
        ("creditless entry", "credit.grants_capability_credit := true", mutate(m03)),
        ("creditless entry", "entry_state := 'adjudicated'", mutate(m04)),
        ("state orthogonality", "demonstrated.adjudicated_value := 'demo_rig_reproduced'", mutate(m05)),
        ("state orthogonality", "states gains a rollup member 'works'", mutate(m06)),
        ("state orthogonality", "cross-axis token on demonstrated", mutate(m07)),
        ("type segregation", "mechanism record declares record_type 'negative'", mutate(m08)),
        ("type segregation", "a negative record filed in the mechanism array", mutate(m09)),
        ("type segregation", "mechanism record uses an LMEV-NEG identifier", mutate(m10)),
        ("controls bound", "mechanism with zero deterministic controls", mutate(m11)),
        ("controls bound", "control claims it already ran in this rig", mutate(m12)),
        ("controls bound", "control declares it cannot win", mutate(m13)),
        ("verdict enum", "review verdict 'PASS-WITH-NOTES'", mutate(m14)),
        ("provenance mandatory", "provenance without sha256", mutate(m15)),
        ("provenance mandatory", "provenance declared unresolved", mutate(m16)),
        ("provenance mandatory", "component id used as a sovereign root id", mutate(m17)),
        ("importer role", "import_receipt.role := 'author'", mutate(m18)),
        ("defects mandatory", "known_defects := []", mutate(m19)),
        ("closed shapes", "record gains a top-level 'works' member", mutate(m20)),
        ("closed shapes", "records gains a sixth family", mutate(m21)),
        ("closed shapes", "records becomes a flat array", mutate(m22)),
        ("version pinning", "schema_version := 1", mutate(m23)),
        ("closed shapes", "the negative family is removed entirely", mutate(m24)),
        ("defect fix recorded", "fix_status without state", mutate(m25)),
        ("retraction bound", "retraction without forcing_adjudication", mutate(m26)),
        ("retraction bound", "retraction_completeness := []", mutate(m27)),
        ("negative scope", "empty does_not_generalize_beyond", mutate(m28)),
        ("version pinning", "v1 authority string reused", mutate(m29)),
        ("review binding", "reviewed_object.digest_pinned := false", mutate(m30)),
    ]


def must_accept_but_wrong_cases() -> list[tuple[str, str, dict[str, Any]]]:
    """(obligation, description, mutant) triples the schema CANNOT reject."""

    def a01(l):
        clone = copy.deepcopy(l["records"]["mechanism"][0])
        clone["title"] = "SYNTHETIC PROBE - colliding identifier, different body"
        l["records"]["mechanism"].append(clone)

    def a02(l):
        l["records"]["retraction"][0]["forcing_adjudication"]["review_record_id"] = "LMEV-REV-9999"

    def a03(l):
        pass  # the baseline provenance already points at a path that does not exist

    def a04(l):
        l["records"]["mechanism"][0]["provenance"]["canonical_ref"] = "refs/heads/not-the-registry-ref"

    def a05(l):
        point = l["records"]["mechanism"][0]["intended_integration_point"]
        point["organ_id"] = "BODY"
        point["feature_flag"] = "organ.world"
        point["rung_ids"] = ["WIRE-2"]
        point["clocks"] = ["C3"]

    def a06(l):
        l["records"]["review"][0]["verdict"] = "PASS-WITH-PUNCHES"
        l["records"]["review"][0]["punches"] = []

    def a07(l):
        l["records"]["retraction"][0]["retraction_completeness"] = [
            {"site_status": "corrected", "site_provenance": synthetic_provenance()}
        ]

    def a08(l):
        l["records"]["mechanism"][0]["provenance"]["bytes"] = -1

    def a09(l):
        l["records"]["defect"][0]["known_defects"] = [f"SYNTHETIC PROBE {i}" for i in range(2000)]

    def a10(l):
        first = copy.deepcopy(l["records"]["mechanism"][0])
        first["record_id"] = "LMEV-MECH-0009"
        second = copy.deepcopy(l["records"]["mechanism"][0])
        second["record_id"] = "LMEV-MECH-0001"
        l["records"]["mechanism"] = [first, second]

    def a11(l):
        l["records"]["mechanism"][0]["import_receipt"]["session"] = "20990101T000000Z-nobody-deadbeef"

    def a12(l):
        l["records"]["negative"][0]["falsification_scope"]["scope_kind"] = "architecture_class"
        l["records"]["negative"][0]["falsification_scope"]["cohort_statement"] = "n = 1, one seed"

    return [
        ("LO-2", "two mechanism records share LMEV-MECH-0000 with different bodies", mutate(a01)),
        ("LO-3", "retraction cites review record LMEV-REV-9999 which does not exist", mutate(a02)),
        ("LO-4", "provenance names a commit and path that do not resolve", mutate(a03)),
        ("LO-5", "canonical_ref is not the registry's declared canonical ref", mutate(a04)),
        ("LO-6", "organ, feature flag, rungs and clocks mutually contradict the architecture", mutate(a05)),
        ("LO-7", "PASS-WITH-PUNCHES carrying zero punches", mutate(a06)),
        ("LO-8", "retraction_completeness lists one site with no proof it is every site", mutate(a07)),
        ("LO-9", "provenance bytes := -1 (rejected only by the secondary validator)", mutate(a08)),
        ("LO-10", "known_defects with 2000 entries and no upper bound", mutate(a09)),
        ("LO-14", "records are not in canonical identifier order", mutate(a10)),
        ("LO-4", "import_receipt names a session that was never opened", mutate(a11)),
        ("LO-8", "an architecture-class negative justified by a one-seed cohort", mutate(a12)),
    ]


# ---------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------


def check_keywords(schema: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    body = {key: value for key, value in schema.items() if not key.startswith("x-")}
    seen: list[tuple[str, str]] = []
    walk_schema(body, "#", seen)
    used = {keyword for _, keyword in seen}
    forbidden = sorted(used & FORBIDDEN_KEYWORDS)
    if forbidden:
        failures.append(f"schema uses keywords the primary validator cannot read: {forbidden}")
    ignored = sorted(used - PRIMARY_KEYWORDS - ANNOTATION_KEYWORDS)
    declared = sorted(schema["x-validator-contract"]["keywords_used_here_that_the_primary_validator_ignores"])
    computed = sorted(set(ignored) | (used & ANNOTATION_KEYWORDS))
    if declared != computed:
        failures.append(
            f"declared primary-ignored keywords {declared} != computed {computed}"
        )
    return {
        "used": sorted(used),
        "enforced_by_primary": sorted(used & PRIMARY_KEYWORDS),
        "ignored_by_primary": computed,
        "forbidden_present": forbidden,
    }


def check_shared_blocks(schema: dict[str, Any], failures: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for name in ("provenance", "asserted_provenance", "replacement_provenance",
                 "adjudication_provenance", "site_provenance", "fix_provenance"):
        found: list[tuple[str, Any]] = []
        collect_subobjects(schema, name, "#", found)
        counts[name] = len(found)
    provenance_blocks: list[tuple[str, Any]] = []
    for name in counts:
        collect_subobjects(schema, name, "#", provenance_blocks)
    if not provenance_blocks:
        failures.append("no provenance blocks found in the schema")
        return counts
    reference = provenance_blocks[0][1]
    for pointer, block in provenance_blocks[1:]:
        if block != reference:
            failures.append(f"provenance block at {pointer} differs from the canonical shape")
    for name in ("credit", "states", "import_receipt"):
        found = []
        collect_subobjects(schema, name, "#", found)
        counts[name] = len(found)
        if found:
            ref = found[0][1]
            for pointer, block in found[1:]:
                if block != ref:
                    failures.append(f"{name} block at {pointer} differs from the canonical shape")
    counts["provenance_total"] = len(provenance_blocks)
    return counts


def check_state_orthogonality(schema: dict[str, Any], failures: list[str]) -> list[str]:
    found: list[tuple[str, Any]] = []
    collect_subobjects(schema, "states", "#", found)
    if not found:
        failures.append("states block missing")
        return []
    block = found[0][1]
    axes = block["properties"]
    if sorted(axes) != ["demonstrated", "independently_validated", "integrated"]:
        failures.append(f"states axes are not the three required ones: {sorted(axes)}")
    if block.get("additionalProperties") is not False:
        failures.append("states does not forbid additional members; a rollup could be added")
    tokens: list[str] = []
    for name, axis in axes.items():
        values = axis["properties"]["source_asserted_value"]["enum"]
        tokens.extend(values)
        adjudicated = axis["properties"]["adjudicated_value"].get("const")
        if adjudicated not in values:
            failures.append(f"{name} adjudicated const {adjudicated!r} is not in its own ladder")
    if len(tokens) != len(set(tokens)):
        failures.append("state ladders share tokens; a value could migrate between axes")
    return tokens


def check_paths(schema: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    declared_spec: list[str] = []
    if SPEC_PATH.exists():
        text = SPEC_PATH.read_text(encoding="utf-8")
        block = re.search(r"<!-- MACHINE-PATH-LIST\n(.*?)\n-->", text, re.S)
        if block:
            declared_spec = [line.strip() for line in block.group(1).splitlines() if line.strip()]
        else:
            failures.append("EVIDENCE_LEDGER_V2_DESIGN.md has no MACHINE-PATH-LIST block")
    else:
        failures.append("EVIDENCE_LEDGER_V2_DESIGN.md does not exist")
    declared_schema = list(schema["x-referenced-paths"])
    missing_from_spec = sorted(set(declared_schema) - set(declared_spec))
    if missing_from_spec:
        failures.append(f"schema x-referenced-paths not covered by the spec list: {missing_from_spec}")

    scanned: set[str] = set()
    for source in (SCHEMA_PATH, SPEC_PATH, PROBE_PATH):
        if not source.exists():
            continue
        text = URL.sub(" ", source.read_text(encoding="utf-8"))
        scanned.update(match.group(0) for match in PATH_TOKEN.finditer(text))
    scanned = {token for token in scanned if token}

    synthetic = {token for token in scanned if Path(token).name.startswith(SYNTHETIC_PREFIX)}
    real = sorted(scanned - synthetic)

    undeclared = sorted(set(real) - set(declared_spec))
    if undeclared:
        failures.append(f"paths appear in the design but are not declared: {undeclared}")

    unresolved = sorted(name for name in declared_spec if not (ROOT / name).is_file())
    if unresolved:
        failures.append(f"declared paths that do not resolve to a file: {unresolved}")

    resolved_synthetic = sorted(name for name in synthetic if (ROOT / name).exists())
    if resolved_synthetic:
        failures.append(f"synthetic probe paths must NOT exist but do: {resolved_synthetic}")

    return {
        "declared": sorted(declared_spec),
        "declared_count": len(declared_spec),
        "resolved_count": len(declared_spec) - len(unresolved),
        "scanned_real": real,
        "synthetic_asserted_absent": sorted(synthetic),
    }


def main() -> int:
    failures: list[str] = []
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    schema_errors = load_schema_errors()
    body = {key: value for key, value in schema.items() if not key.startswith("x-")}

    print("=" * 78)
    print("EVIDENCE-LEDGER v2 DESIGN PROBE (design-time only; writes nothing)")
    print("=" * 78)

    print("\n[A] validator-subset conformance")
    keywords = check_keywords(schema, failures)
    print(f"    keywords used                : {keywords['used']}")
    print(f"    enforced by primary validator: {keywords['enforced_by_primary']}")
    print(f"    IGNORED by primary validator : {keywords['ignored_by_primary']}")
    print(f"    forbidden keywords present   : {keywords['forbidden_present'] or 'none'}")

    print("\n[B] shared-shape invariants")
    counts = check_shared_blocks(schema, failures)
    print(f"    provenance blocks (all structurally identical): {counts.get('provenance_total')}")
    for name in ("credit", "states", "import_receipt"):
        print(f"    {name} blocks (all structurally identical)   : {counts.get(name)}")

    print("\n[C] three-state orthogonality")
    tokens = check_state_orthogonality(schema, failures)
    print(f"    axes: demonstrated / independently_validated / integrated")
    print(f"    pairwise-distinct ladder tokens: {len(tokens)} -> {tokens}")

    print("\n[D] the empty v2 instance under the primary validator")
    empty_errors = schema_errors(EMPTY_LEDGER, body, "empty_v2")
    print(f"    errors: {empty_errors or 'none'}")
    if empty_errors:
        failures.append(f"the normative empty v2 instance does not validate: {empty_errors}")
    populated_errors = schema_errors(populated_probe_ledger(), body, "probe_v2")
    print(f"    fully populated synthetic probe errors: {populated_errors or 'none'}")
    if populated_errors:
        failures.append(f"the synthetic control instance does not validate: {populated_errors}")

    print("\n[E] MECHANICALLY ENFORCED - mutants the schema rejects")
    for guarantee, description, mutant in must_reject_cases():
        errors = schema_errors(mutant, body, "mutant")
        mark = "REJECTED" if errors else "*** ACCEPTED (design overclaims) ***"
        print(f"    [{guarantee:22}] {description:62} {mark}")
        if not errors:
            failures.append(f"mutant not rejected: {description}")

    print("\n[F] NOT ENFORCED - mutants the schema accepts (each needs a checker)")
    for obligation, description, mutant in must_accept_but_wrong_cases():
        errors = schema_errors(mutant, body, "mutant")
        mark = "ACCEPTED" if not errors else "*** REJECTED (obligation may be overstated) ***"
        print(f"    [{obligation:5}] {description:70} {mark}")
        if errors:
            failures.append(f"obligation case unexpectedly rejected ({obligation}): {description} -> {errors}")

    print("\n[G] referenced-path resolution")
    paths = check_paths(schema, failures)
    print(f"    declared paths            : {paths['declared_count']}")
    print(f"    resolved to a real file   : {paths['resolved_count']}")
    print(f"    scanned from design text  : {len(paths['scanned_real'])}")
    print(f"    synthetic paths asserted absent: {paths['synthetic_asserted_absent']}")
    for name in paths["declared"]:
        print(f"      OK  {name}")

    print("\n" + "=" * 78)
    if failures:
        print(f"PROBE FAIL ({len(failures)})")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("PROBE PASS: every enforcement assertion held and every declared path resolved.")
    print("Records imported by this probe: 0.  This probe writes no file.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
