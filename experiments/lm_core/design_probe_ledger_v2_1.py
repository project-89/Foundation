#!/usr/bin/env python3
"""Design-time probe for the evidence-ledger v2.1 CONTRACT REPAIR.  NOT PART OF THE RIG.

This module imports nothing from ``rig.py``, writes no file, publishes no
receipt, and grants no claim, capability, evidence, or rung credit.  It is the
descendant of ``experiments/lm_core/design_probe_ledger_v2.py``, which is
preserved byte-unchanged; this probe *imports* that one so that every
"validated under v2" object below is the v2 object verbatim, not a retyping of
it.

It measures six things and prints them:

1.  every property the v2 probe measured, re-measured against v2.1, so a
    referee can see that nothing which passed was broken;
2.  for EVERY defect the fresh review of v2 named, a REJECTED-AFTER mutant --
    the v2.1 schema must now refuse it;
3.  for every schema-level repair, a CROSS-VERSION WITNESS: the exact object
    built by the v2 probe, shown to be ACCEPTED by the v2 schema and REJECTED
    by the v2.1 schema, including the F1 no-binding mechanism verbatim;
4.  what v2.1 still ACCEPTS even though the design says it must not, each
    mapped to the named obligation (LO-n) that still has no checker;
5.  the CORRECTED status-census arithmetic (finding F2), computed on a
    synthetic population, including a demonstration that the v2 rule is false;
6.  whether every repository path named by the three v2.1 files resolves.

Every JSON object constructed here is a SYNTHETIC PROBE built in memory to
exercise the schema.  None of them is a record, none of them is evidence, and
none of them may ever be copied into ``experiments/lm_core/evidence_ledger.json``.
Synthetic provenance deliberately points at paths that do not exist; that
non-existence is itself one of the measurements (obligations LO-4, LO-17).

Usage::

    python3 experiments/lm_core/design_probe_ledger_v2_1.py

Exit status 0 means every enforcement assertion held, every declared repair had
a fixture that behaved as declared, and every declared path resolved.  Any other
status means the repair document is overclaiming and must be corrected before
review.
"""

from __future__ import annotations

import copy
import importlib.machinery
import importlib.util
import json
import re
from pathlib import Path
from typing import Any, Callable


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SCHEMA_PATH = HERE / "evidence_ledger_v2_1.schema.json"
DOC_PATH = HERE / "EVIDENCE_LEDGER_V2_1_REPAIR.md"
PROBE_PATH = Path(__file__).resolve()
V2_SCHEMA_PATH = HERE / "evidence_ledger_v2.schema.json"
V2_PROBE_PATH = HERE / "design_probe_ledger_v2.py"
FOUNDATIONCTL_PATH = ROOT / "foundationctl"
REGISTRY_PATH = ROOT / "program" / "repositories_v1_2.json"
ARCHITECTURE_PATH = ROOT / "program" / "architecture" / "living_mind.json"
MECHANISMS_PATH = HERE / "mechanisms.json"

SYNTHETIC_PREFIX = "SYNTHETIC-PROBE"
SYNTHETIC_SOURCE = "synthetic/SYNTHETIC-PROBE-SOURCE-THAT-DOES-NOT-EXIST.md"
# A synthetic import event.  It must match the v2.1 import_event_path pattern to
# be usable as a probe value, so it cannot carry the SYNTHETIC-PROBE basename
# marker; the all-zero 12-hex suffix is its marker instead.  The probe asserts
# it does NOT exist, which is the whole point of obligation LO-17.
SYNTHETIC_EVENT = "program/events/20260101T000000Z-LM-CORE-RIG-artifact-000000000000.json"
SYNTHETIC_BAD_EVENT = "events/20260101T000000Z-LM-CORE-RIG-artifact-000000000000.json"
SYNTHETIC_EXTRA_PATHS = {SYNTHETIC_EVENT, SYNTHETIC_BAD_EVENT}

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

FAMILIES = ("mechanism", "negative", "retraction", "defect", "review")
ORGANS = (
    "WORLD", "BODY", "LEARNING", "EAR", "BINDING", "RETENTION", "SEPARATION",
    "MOUTH", "WIRE", "N2", "TEMPORAL", "ARCHIVE", "HOMEOSTAT", "THOUGHT",
    "AGENCY", "LANGUAGE", "PI", "ANALOG",
)
SURFACES = ("RIG_HARNESS", "CONTRACT_PROCESS", "DEFERRED_PENDING_ADJUDICATION")
LADDERS = {
    "demonstrated": ("demo_none", "demo_source_asserted", "demo_rig_reproduced"),
    "independently_validated": ("indep_none", "indep_source_asserted", "indep_fresh_review_passed"),
    "integrated": ("integ_none", "integ_source_asserted", "integ_rig_wired"),
}
TIERS = (
    "formal_lean_proof", "reproducible_certificate", "receipt_bound_experiment",
    "dev_receipt", "logged_run_no_receipt", "narrative_report_only",
    "unassessed_at_import",
)


class ProbeFailure(AssertionError):
    """Raised when the artifact does not have a property the design claims."""


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_loader(
        name, importlib.machinery.SourceFileLoader(name, str(path))
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise ProbeFailure(f"duplicate JSON key in schema: {key}")
        out[key] = value
    return out


def load_json_strict(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


# ---------------------------------------------------------------------------
# schema walking (identical technique to the v2 probe)
# ---------------------------------------------------------------------------


def walk_schema(node: Any, path: str, seen: list[tuple[str, str]]) -> None:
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


def walk_for_none(node: Any, pointer: str) -> list[tuple[str, Any]]:
    """Every schema node whose enum, const or pattern can carry the token NONE."""
    hits: list[tuple[str, Any]] = []
    if isinstance(node, dict):
        enum = node.get("enum")
        if isinstance(enum, list) and "NONE" in enum:
            hits.append((pointer, node))
        if node.get("const") == "NONE":
            hits.append((pointer, node))
        pattern = node.get("pattern")
        if isinstance(pattern, str) and "NONE" in pattern:
            hits.append((pointer, node))
        for key, value in node.items():
            if key in ("enum", "const", "pattern"):
                continue
            if key == "properties" and isinstance(value, dict):
                for prop, sub in value.items():
                    hits.extend(walk_for_none(sub, f"{pointer}/properties/{prop}"))
            elif isinstance(value, (dict, list)):
                hits.extend(walk_for_none(value, f"{pointer}/{key}"))
    elif isinstance(node, list):
        for index, item in enumerate(node):
            hits.extend(walk_for_none(item, f"{pointer}[{index}]"))
    return hits


# ---------------------------------------------------------------------------
# synthetic v2.1 probe objects
# ---------------------------------------------------------------------------


def synthetic_provenance() -> dict[str, Any]:
    return {
        "root_component_id": "FOUNDATION",
        "canonical_ref": "refs/heads/main",
        "commit": "0" * 40,
        "path": SYNTHETIC_SOURCE,
        "sha256": "0" * 64,
        "blob": "0" * 40,
        "bytes": 1,
        "resolution_status": "resolved_at_named_commit",
    }


def synthetic_states(
    demonstrated: str = "demo_source_asserted",
    independent: str = "indep_source_asserted",
    integrated: str = "integ_none",
    basis: list[str] | None = None,
) -> dict[str, Any]:
    values = {
        "demonstrated": (demonstrated, "demo_none"),
        "independently_validated": (independent, "indep_none"),
        "integrated": (integrated, "integ_none"),
    }
    return {
        name: {
            "source_asserted_value": asserted,
            "adjudicated_value": adjudicated,
            "basis_record_ids": list(basis or []),
            "basis_note": "SYNTHETIC PROBE",
        }
        for name, (asserted, adjudicated) in values.items()
    }


def synthetic_import_receipt() -> dict[str, Any]:
    return {
        "session": "20260101T000000Z-synthetic-probe-00000000",
        "actor": "synthetic-probe",
        "role": "builder",
        "packet": "LM-CORE-RIG",
        "imported_utc": "2026-01-01T00:00:00.000000Z",
        "import_event_id": "20260101T000000Z-LM-CORE-RIG-artifact-000000000000",
        "import_event_path": SYNTHETIC_EVENT,
    }


def synthetic_common(
    record_id: str,
    record_type: str,
    tier: str = "unassessed_at_import",
    states: dict[str, Any] | None = None,
) -> dict[str, Any]:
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
        "states": states if states is not None else synthetic_states(),
        "provenance": synthetic_provenance(),
        "evidence_tier": tier,
        "known_defects": ["SYNTHETIC PROBE"],
        "import_receipt": synthetic_import_receipt(),
    }


def organ_binding(target: str = "BODY") -> dict[str, Any]:
    return {
        "target": target,
        "feature_flag": f"organ.{target.lower()}",
        "rung_ids": [f"{target}-1"],
        "clocks": ["C0"],
        "statement": "SYNTHETIC PROBE",
    }


def control_plane_binding(target: str = "RIG_HARNESS") -> dict[str, Any]:
    binding: dict[str, Any] = {
        "target": target,
        "rung_ids": [],
        "clocks": [],
        "target_justification": "SYNTHETIC PROBE - deliberate non-organ target, written out.",
        "statement": "SYNTHETIC PROBE",
    }
    if target in ORGANS:
        binding["feature_flag"] = f"organ.{target.lower()}"
        binding["rung_ids"] = [f"{target}-1"]
        binding["clocks"] = ["C0"]
    return binding


def synthetic_mechanism(
    record_id: str = "LMEV-MECH-0000",
    target: str = "BODY",
    tier: str = "unassessed_at_import",
    states: dict[str, Any] | None = None,
) -> dict[str, Any]:
    record = synthetic_common(record_id, "mechanism", tier, states)
    record["intended_integration_point"] = organ_binding(target)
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
                    "stream_key": {"organ": target, "arm": "probe", "episode": 0, "replicate": 0},
                    "import_status": "specified_not_run",
                }
            ],
        }
    )
    return record


def synthetic_negative(
    record_id: str = "LMEV-NEG-0000",
    target: str = "RIG_HARNESS",
    tier: str = "unassessed_at_import",
    states: dict[str, Any] | None = None,
) -> dict[str, Any]:
    record = synthetic_common(record_id, "negative", tier, states)
    record["intended_integration_point"] = control_plane_binding(target)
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


def synthetic_retraction(
    record_id: str = "LMEV-RETR-0000",
    target: str = "CONTRACT_PROCESS",
    tier: str = "unassessed_at_import",
    states: dict[str, Any] | None = None,
) -> dict[str, Any]:
    record = synthetic_common(record_id, "retraction", tier, states)
    record["intended_integration_point"] = control_plane_binding(target)
    record.update(
        {
            "superseded_assertion": {
                "statement": "SYNTHETIC PROBE",
                "asserted_record_id": "NONE",
                "asserted_utc": "2025-01-01T00:00:00.000000Z",
                "asserted_provenance": synthetic_provenance(),
            },
            "replacement": {
                "replacement_kind": "void_no_replacement",
                "statement": "SYNTHETIC PROBE",
                "replacement_utc": "2025-03-01T00:00:00.000000Z",
                "replacement_provenance": synthetic_provenance(),
            },
            "forcing_adjudication": {
                "review_record_id": "LMEV-REV-0000",
                "verdict": "FATAL",
                "adjudicated_utc": "2025-02-01T00:00:00.000000Z",
                "adjudication_provenance": synthetic_provenance(),
            },
            "retraction_completeness": [
                {"site_status": "stamped_erratum", "site_provenance": synthetic_provenance()}
            ],
        }
    )
    return record


def synthetic_defect(
    record_id: str = "LMEV-DEF-0000",
    target: str = "RIG_HARNESS",
    tier: str = "unassessed_at_import",
    states: dict[str, Any] | None = None,
) -> dict[str, Any]:
    record = synthetic_common(record_id, "defect", tier, states)
    record["intended_integration_point"] = control_plane_binding(target)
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


def synthetic_review(
    record_id: str = "LMEV-REV-0000",
    target: str = "CONTRACT_PROCESS",
    tier: str = "unassessed_at_import",
    states: dict[str, Any] | None = None,
    verdict: str = "PASS",
    punches: list[dict[str, Any]] | None = None,
    independence: str = "unknown_at_import",
    freshness: str = "unknown_at_import",
) -> dict[str, Any]:
    record = synthetic_common(record_id, "review", tier, states)
    record["intended_integration_point"] = control_plane_binding(target)
    record.update(
        {
            "review_kind": "design",
            "verdict": verdict,
            "verdict_scope": "SYNTHETIC PROBE",
            "reviewed_object": {
                "object_kind": "file",
                "object_statement": "SYNTHETIC PROBE",
                "digest_pinned": True,
                "provenance": synthetic_provenance(),
            },
            "reviewer": {
                "actor": "synthetic-probe",
                "freshness": freshness,
                "independence": independence,
            },
            "punches": list(punches or []),
        }
    )
    return record


EMPTY_LEDGER: dict[str, Any] = {
    "schema_version": "2.1",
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
        "commit": "a12131198c1b7eb5eedba6d600ae306375996ccd",
        "blob": "e05ddd0ce0989dfb9bc440ac597a55c5f6ab6940",
        "registry_version": "1.2.0",
    },
    "records": {"mechanism": [], "negative": [], "retraction": [], "defect": [], "review": []},
}


def populated_probe_ledger() -> dict[str, Any]:
    """One record per family: the minimal control that must validate."""
    ledger = copy.deepcopy(EMPTY_LEDGER)
    ledger["records"] = {
        "mechanism": [synthetic_mechanism()],
        "negative": [synthetic_negative()],
        "retraction": [synthetic_retraction()],
        "defect": [synthetic_defect()],
        "review": [synthetic_review()],
    }
    return ledger


def census_population() -> dict[str, Any]:
    """A deliberately uneven population (N = 8) for the F2 arithmetic check."""
    ledger = copy.deepcopy(EMPTY_LEDGER)
    ledger["records"] = {
        "mechanism": [
            synthetic_mechanism("LMEV-MECH-0001", "BODY", "formal_lean_proof",
                                synthetic_states("demo_rig_reproduced", "indep_none", "integ_none")),
            synthetic_mechanism("LMEV-MECH-0002", "WIRE", "dev_receipt",
                                synthetic_states("demo_source_asserted", "indep_source_asserted", "integ_source_asserted")),
        ],
        "negative": [
            synthetic_negative("LMEV-NEG-0001", "RETENTION", "receipt_bound_experiment",
                               synthetic_states("demo_none", "indep_none", "integ_none")),
            synthetic_negative("LMEV-NEG-0002", "RIG_HARNESS", "logged_run_no_receipt",
                               synthetic_states("demo_source_asserted", "indep_fresh_review_passed", "integ_none")),
        ],
        "retraction": [
            synthetic_retraction("LMEV-RETR-0001", "CONTRACT_PROCESS", "narrative_report_only",
                                 synthetic_states("demo_none", "indep_none", "integ_rig_wired")),
        ],
        "defect": [
            synthetic_defect("LMEV-DEF-0001", "DEFERRED_PENDING_ADJUDICATION", "unassessed_at_import",
                             synthetic_states("demo_none", "indep_none", "integ_none")),
        ],
        "review": [
            synthetic_review("LMEV-REV-0001", "CONTRACT_PROCESS", "reproducible_certificate",
                             synthetic_states("demo_none", "indep_none", "integ_none"),
                             verdict="PASS-WITH-PUNCHES",
                             punches=[{"punch_id": "PUNCH-001", "statement": "SYNTHETIC PROBE", "status": "open"},
                                      {"punch_id": "PUNCH-002", "statement": "SYNTHETIC PROBE", "status": "closed"}]),
            synthetic_review("LMEV-REV-0002", "N2", "dev_receipt",
                             synthetic_states("demo_none", "indep_none", "integ_none"),
                             verdict="FATAL"),
        ],
    }
    return ledger


# ---------------------------------------------------------------------------
# fixture registry
# ---------------------------------------------------------------------------


def mutate(fn: Callable[[dict[str, Any]], None]) -> dict[str, Any]:
    ledger = populated_probe_ledger()
    fn(ledger)
    return ledger


def must_reject_cases() -> list[tuple[str, str, str, dict[str, Any]]]:
    """(fixture_id, guarantee, description, mutant) the v2.1 schema must reject.

    MR-C* are the thirty v2-era guarantees, re-measured so a referee can see
    that no property which passed was broken.  MR-F*/MR-E* are the repairs.
    """

    def c01(l): l["records"]["mechanism"][0]["credit"]["counts_toward_gate"] = True
    def c02(l): l["records"]["mechanism"][0]["credit"]["counts_toward_gate"] = 1
    def c03(l): l["records"]["mechanism"][0]["credit"]["grants_capability_credit"] = True
    def c04(l): l["records"]["negative"][0]["entry_state"] = "adjudicated"
    def c05(l): l["records"]["mechanism"][0]["states"]["demonstrated"]["adjudicated_value"] = "demo_rig_reproduced"
    def c06(l): l["records"]["mechanism"][0]["states"]["works"] = True
    def c07(l): l["records"]["mechanism"][0]["states"]["demonstrated"]["source_asserted_value"] = "integ_source_asserted"
    def c08(l): l["records"]["mechanism"][0]["record_type"] = "negative"
    def c09(l): l["records"]["mechanism"].append(synthetic_negative())
    def c10(l): l["records"]["mechanism"][0]["record_id"] = "LMEV-NEG-0001"
    def c11(l): l["records"]["mechanism"][0]["deterministic_controls"] = []
    def c12(l): l["records"]["mechanism"][0]["deterministic_controls"][0]["import_status"] = "run_in_rig"
    def c13(l): l["records"]["mechanism"][0]["deterministic_controls"][0]["control_can_win"] = False
    def c14(l): l["records"]["review"][0]["verdict"] = "PASS-WITH-NOTES"
    def c15(l): del l["records"]["mechanism"][0]["provenance"]["sha256"]
    def c16(l): l["records"]["mechanism"][0]["provenance"]["resolution_status"] = "unresolved"
    def c17(l): l["records"]["mechanism"][0]["provenance"]["root_component_id"] = "LATTICE-ENGINE"
    def c18(l): l["records"]["mechanism"][0]["import_receipt"]["role"] = "author"
    def c19(l): l["records"]["defect"][0]["known_defects"] = []
    def c20(l): l["records"]["mechanism"][0]["works"] = True
    def c21(l): l["records"]["works"] = []
    def c22(l): l["records"] = []
    def c23(l): l["schema_version"] = 1
    def c24(l): del l["records"]["negative"]
    def c25(l): del l["records"]["defect"][0]["fix_status"]["state"]
    def c26(l): del l["records"]["retraction"][0]["forcing_adjudication"]
    def c27(l): l["records"]["retraction"][0]["retraction_completeness"] = []
    def c28(l): l["records"]["negative"][0]["falsification_scope"]["does_not_generalize_beyond"] = ""
    def c29(l): l["authority"] = "development_registry_no_claim_or_rung_credit"
    def c30(l): l["records"]["review"][0]["reviewed_object"]["digest_pinned"] = False
    def c31(l): l["schema_version"] = 2
    def c32(l): l["schema_version"] = "2"

    # F1 -- the decisive finding: a mechanism could bind no mechanism.
    def f1a(l): l["records"]["mechanism"][0]["intended_integration_point"]["target"] = "NONE"
    def f1b(l): l["records"]["mechanism"][0]["intended_integration_point"]["feature_flag"] = "none"
    def f1c(l): l["records"]["mechanism"][0]["intended_integration_point"]["rung_ids"] = []
    def f1d(l): l["records"]["mechanism"][0]["intended_integration_point"]["clocks"] = []
    def f1e(l): l["records"]["mechanism"][0]["deterministic_controls"][0]["stream_key"]["organ"] = "NONE"

    def f1f(l):
        point = l["records"]["mechanism"][0]["intended_integration_point"]
        point["target"] = "NONE"
        point["feature_flag"] = "none"
        point["rung_ids"] = []
        point["clocks"] = []

    def f1g(l): l["records"]["mechanism"][0]["intended_integration_point"]["target"] = "RIG_HARNESS"
    def f1h(l): l["records"]["mechanism"][0]["intended_integration_point"]["target"] = "DEFERRED_PENDING_ADJUDICATION"
    def f1i(l): del l["records"]["mechanism"][0]["intended_integration_point"]["feature_flag"]
    def f1j(l): l["records"]["negative"][0]["intended_integration_point"]["target"] = "NONE"
    def f1k(l): l["records"]["negative"][0]["intended_integration_point"]["feature_flag"] = "none"
    def f1l(l): del l["records"]["negative"][0]["intended_integration_point"]["target_justification"]
    def f1m(l): l["records"]["defect"][0]["intended_integration_point"]["target_justification"] = ""

    # E1 -- fabricated global bindings: registry_binding was not even commit-shaped.
    def e1a(l): del l["registry_binding"]["commit"]
    def e1b(l): del l["registry_binding"]["blob"]

    # E2 -- import events were not locatable.
    def e2a(l): del l["records"]["mechanism"][0]["import_receipt"]["import_event_path"]
    def e2b(l): l["records"]["mechanism"][0]["import_receipt"]["import_event_path"] = SYNTHETIC_BAD_EVENT

    # E7 -- root/component consistency.
    def e7a(l): l["records"]["mechanism"][0]["provenance"]["root_component_id"] = "FOUNDATION/COMPRESSION"
    def e7b(l): l["records"]["mechanism"][0]["provenance"]["root_component_id"] = "COMPRESSION"

    # E8 -- retraction chronology was not representable.
    def e8a(l): del l["records"]["retraction"][0]["superseded_assertion"]["asserted_utc"]
    def e8b(l): del l["records"]["retraction"][0]["forcing_adjudication"]["adjudicated_utc"]
    def e8c(l): del l["records"]["retraction"][0]["replacement"]["replacement_utc"]

    cases: list[tuple[str, str, str, Callable[[dict[str, Any]], None]]] = [
        ("MR-C01", "creditless entry", "credit.counts_toward_gate := true", c01),
        ("MR-C02", "creditless entry", "credit.counts_toward_gate := 1 (int, not bool)", c02),
        ("MR-C03", "creditless entry", "credit.grants_capability_credit := true", c03),
        ("MR-C04", "creditless entry", "entry_state := 'adjudicated'", c04),
        ("MR-C05", "state orthogonality", "demonstrated.adjudicated_value := 'demo_rig_reproduced'", c05),
        ("MR-C06", "state orthogonality", "states gains a rollup member 'works'", c06),
        ("MR-C07", "state orthogonality", "cross-axis token on demonstrated", c07),
        ("MR-C08", "type segregation", "mechanism record declares record_type 'negative'", c08),
        ("MR-C09", "type segregation", "a negative record filed in the mechanism array", c09),
        ("MR-C10", "type segregation", "mechanism record uses an LMEV-NEG identifier", c10),
        ("MR-C11", "controls bound", "mechanism with zero deterministic controls", c11),
        ("MR-C12", "controls bound", "control claims it already ran in this rig", c12),
        ("MR-C13", "controls bound", "control declares it cannot win", c13),
        ("MR-C14", "verdict enum", "review verdict 'PASS-WITH-NOTES'", c14),
        ("MR-C15", "provenance mandatory", "provenance without sha256", c15),
        ("MR-C16", "provenance mandatory", "provenance declared unresolved", c16),
        ("MR-C17", "provenance mandatory", "a bare component used as a sovereign root", c17),
        ("MR-C18", "importer role", "import_receipt.role := 'author'", c18),
        ("MR-C19", "defects mandatory", "known_defects := []", c19),
        ("MR-C20", "closed shapes", "record gains a top-level 'works' member", c20),
        ("MR-C21", "closed shapes", "records gains a sixth family", c21),
        ("MR-C22", "closed shapes", "records becomes a flat array", c22),
        ("MR-C23", "version pinning", "schema_version := 1", c23),
        ("MR-C24", "closed shapes", "the negative family is removed entirely", c24),
        ("MR-C25", "defect fix recorded", "fix_status without state", c25),
        ("MR-C26", "retraction bound", "retraction without forcing_adjudication", c26),
        ("MR-C27", "retraction bound", "retraction_completeness := []", c27),
        ("MR-C28", "negative scope", "empty does_not_generalize_beyond", c28),
        ("MR-C29", "version pinning", "v1 authority string reused", c29),
        ("MR-C30", "review binding", "reviewed_object.digest_pinned := false", c30),
        ("MR-C31", "version pinning", "schema_version := 2 (the FATAL'd predecessor)", c31),
        ("MR-C32", "version pinning", "schema_version := '2' (string, wrong minor)", c32),
        ("MR-F1-a", "F1 real binding", "mechanism target := 'NONE'", f1a),
        ("MR-F1-b", "F1 real binding", "mechanism feature_flag := 'none'", f1b),
        ("MR-F1-c", "F1 real binding", "mechanism rung_ids := []", f1c),
        ("MR-F1-d", "F1 real binding", "mechanism clocks := []", f1d),
        ("MR-F1-e", "F1 real binding", "control stream_key.organ := 'NONE'", f1e),
        ("MR-F1-f", "F1 real binding", "the ENTIRE v2 no-binding shape at once", f1f),
        ("MR-F1-g", "F1 real binding", "mechanism target := 'RIG_HARNESS' (control-plane surface)", f1g),
        ("MR-F1-h", "F1 real binding", "mechanism target := 'DEFERRED_PENDING_ADJUDICATION'", f1h),
        ("MR-F1-i", "F1 real binding", "mechanism without a feature_flag at all", f1i),
        ("MR-F1-j", "F1 real binding", "non-mechanism target := 'NONE' (token deleted schema-wide)", f1j),
        ("MR-F1-k", "F1 real binding", "non-mechanism feature_flag := 'none'", f1k),
        ("MR-F1-l", "F1 real binding", "control-plane record without target_justification", f1l),
        ("MR-F1-m", "F1 real binding", "control-plane record with an empty target_justification", f1m),
        ("MR-E1-a", "E1 global bindings", "registry_binding without commit", e1a),
        ("MR-E1-b", "E1 global bindings", "registry_binding without blob", e1b),
        ("MR-E2-a", "E2 import events", "import_receipt without import_event_path", e2a),
        ("MR-E2-b", "E2 import events", "import_event_path outside program/events/", e2b),
        ("MR-E7-a", "E7 root/component", "root_component_id := 'FOUNDATION/COMPRESSION' (illegal pair)", e7a),
        ("MR-E7-b", "E7 root/component", "root_component_id := 'COMPRESSION' (component as root)", e7b),
        ("MR-E8-a", "E8 chronology", "superseded_assertion without asserted_utc", e8a),
        ("MR-E8-b", "E8 chronology", "forcing_adjudication without adjudicated_utc", e8b),
        ("MR-E8-c", "E8 chronology", "replacement without replacement_utc", e8c),
    ]
    return [(fixture, guarantee, description, mutate(fn)) for fixture, guarantee, description, fn in cases]


def must_accept_but_wrong_cases() -> list[tuple[str, str, str, dict[str, Any]]]:
    """(fixture_id, obligation, description, mutant) triples v2.1 CANNOT reject."""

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
        point["target"] = "BODY"
        point["feature_flag"] = "organ.world"
        point["rung_ids"] = ["WIRE-2"]
        point["clocks"] = ["C3"]

    def a06(l):
        l["records"]["negative"][0]["intended_integration_point"]["feature_flag"] = "organ.body"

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

    def e1a(l):
        l["architecture"]["sha256"] = "0" * 64
        l["architecture"]["blob"] = "0" * 40

    def e1b(l):
        l["registry_binding"]["sha256"] = "0" * 64
        l["registry_binding"]["commit"] = "0" * 40

    def e2a(l):
        receipt = l["records"]["mechanism"][0]["import_receipt"]
        receipt["import_event_id"] = "20260101T000000Z-LM-CORE-RIG-handoff-000000000000"
        # path still names the artifact event: basename and id now disagree

    def e3a(l):
        l["records"]["mechanism"][0]["states"]["independently_validated"] = {
            "source_asserted_value": "indep_fresh_review_passed",
            "adjudicated_value": "indep_none",
            "basis_record_ids": ["LMEV-REV-0000"],
            "basis_note": "SYNTHETIC PROBE - cites a review that was not independent",
        }
        l["records"]["review"][0]["reviewer"]["independence"] = "same_author"
        l["records"]["review"][0]["reviewer"]["freshness"] = "same_context"

    def e3b(l):
        l["records"]["mechanism"][0]["states"]["independently_validated"]["source_asserted_value"] = "indep_fresh_review_passed"
        l["records"]["mechanism"][0]["states"]["independently_validated"]["basis_record_ids"] = ["LMEV-REV-0000"]
        l["records"]["review"][0]["reviewer"]["actor"] = l["records"]["mechanism"][0]["import_receipt"]["actor"]
        l["records"]["review"][0]["reviewer"]["independence"] = "independent"

    def e4a(l):
        l["records"]["review"][0]["verdict"] = "PASS-WITH-PUNCHES"
        l["records"]["review"][0]["punches"] = []

    def e4b(l):
        l["records"]["review"][0]["verdict"] = "FATAL"
        l["records"]["review"][0]["punches"] = []
        l["records"]["retraction"][0]["forcing_adjudication"]["review_record_id"] = "LMEV-REV-9998"

    def e5a(l):
        l["records"]["mechanism"][0]["mechanism_kind"] = "formal_result"
        l["records"]["mechanism"][0]["formal_basis"] = []

    def e5b(l):
        l["records"]["mechanism"][0]["evidence_tier"] = "formal_lean_proof"
        l["records"]["mechanism"][0]["formal_basis"] = []

    def e6a(l):
        l["records"]["defect"][0]["fix_status"]["state"] = "fixed"
        l["records"]["defect"][0]["fix_status"]["verification"] = {
            "kind": "none",
            "statement": "SYNTHETIC PROBE - declared fixed, verified by nothing",
        }

    def e8a(l):
        l["records"]["retraction"][0]["superseded_assertion"]["asserted_utc"] = "2026-01-01T00:00:00.000000Z"
        l["records"]["retraction"][0]["forcing_adjudication"]["adjudicated_utc"] = "2024-01-01T00:00:00.000000Z"

    cases: list[tuple[str, str, str, Callable[[dict[str, Any]], None]]] = [
        ("OA-LO2-a", "LO-2", "two mechanism records share LMEV-MECH-0000 with different bodies", a01),
        ("OA-LO3-a", "LO-3", "retraction cites review record LMEV-REV-9999 which does not exist", a02),
        ("OA-LO4-a", "LO-4", "provenance names a commit and path that do not resolve", a03),
        ("OA-LO4-b", "LO-4", "import_receipt names a session that was never opened", a11),
        ("OA-LO5-a", "LO-5", "canonical_ref is not the registry's declared canonical ref", a04),
        ("OA-LO6-a", "LO-6", "target, flag, rungs and clocks mutually contradict the architecture", a05),
        ("OA-LO6-b", "LO-6", "a RIG_HARNESS-targeted record carrying an organ feature flag", a06),
        ("OA-LO8-a", "LO-8", "retraction_completeness lists one site with no proof it is every site", a07),
        ("OA-LO8-b", "LO-8", "an architecture-class negative justified by a one-seed cohort", a12),
        ("OA-LO9-a", "LO-9", "provenance bytes := -1 (rejected only by the secondary validator)", a08),
        ("OA-LO10-a", "LO-10", "known_defects with 2000 entries and no upper bound", a09),
        ("OA-LO14-a", "LO-14", "records are not in canonical identifier order", a10),
        ("OA-E1-a", "LO-16", "architecture digests fabricated (all zeros)", e1a),
        ("OA-E1-b", "LO-16", "registry_binding digest and commit fabricated (all zeros)", e1b),
        ("OA-E2-a", "LO-17", "import_event_path basename disagrees with import_event_id", e2a),
        ("OA-E3-a", "LO-18", "indep_fresh_review_passed resting on a same_author/same_context review", e3a),
        ("OA-E3-b", "LO-18", "the cited reviewer is the importing actor", e3b),
        ("OA-E4-a", "LO-7", "PASS-WITH-PUNCHES carrying zero punches", e4a),
        ("OA-E4-b", "LO-7", "FATAL carrying zero punches and no retraction citing it", e4b),
        ("OA-E5-a", "LO-19", "mechanism_kind formal_result with an empty formal_basis", e5a),
        ("OA-E5-b", "LO-19", "evidence_tier formal_lean_proof with an empty formal_basis", e5b),
        ("OA-E6-a", "LO-20", "defect declared fixed with verification kind none", e6a),
        ("OA-E8-a", "LO-21", "adjudication dated before the assertion it retracts", e8a),
    ]
    return [(fixture, obligation, description, mutate(fn)) for fixture, obligation, description, fn in cases]


# ---------------------------------------------------------------------------
# cross-version witnesses: v2 accepted it, v2.1 must not
# ---------------------------------------------------------------------------


def v2_witness_cases(v2_probe) -> list[tuple[str, str, str, dict[str, Any]]]:
    """(fixture_id, repair_id, expected v2.1 error substring, v2-shaped ledger).

    Every ledger here is built by the v2 probe's own constructors, so it is the
    object that validated under v2 verbatim -- not a retyping of it.
    """

    def base() -> dict[str, Any]:
        return v2_probe.populated_probe_ledger()

    no_binding = base()
    point = no_binding["records"]["mechanism"][0]["intended_integration_point"]
    point["organ_id"] = "NONE"
    point["feature_flag"] = "none"
    point["rung_ids"] = []
    point["clocks"] = []

    root_component = base()
    root_component["records"]["mechanism"][0]["provenance"]["root_id"] = "FOUNDATION"
    root_component["records"]["mechanism"][0]["provenance"]["component_id"] = "COMPRESSION"

    return [
        ("V2W-F1", "F1", "intended_integration_point", no_binding),
        ("V2W-E1", "E1-global-bindings", "registry_binding: schema missing required property 'commit'", base()),
        ("V2W-E2", "E2-import-events", "import_event_path", base()),
        ("V2W-E7", "E7-root-component-consistency", "root_component_id", root_component),
        ("V2W-E8", "E8-retraction-chronology", "asserted_utc", base()),
    ]


# ---------------------------------------------------------------------------
# the corrected STATUS census arithmetic (finding F2)
# ---------------------------------------------------------------------------


def bucket(record: dict[str, Any]) -> str:
    """Total on any schema-valid ledger: target is one closed required enum."""
    return record["intended_integration_point"]["target"]


def build_censuses(ledger: dict[str, Any]) -> dict[str, Any]:
    records = ledger["records"]
    flat = [(family, record) for family in FAMILIES for record in records[family]]
    total = len(flat)

    s3 = {family: len(records[family]) for family in FAMILIES}
    s4 = {row: {family: 0 for family in FAMILIES} for row in (*ORGANS, *SURFACES)}
    for family, record in flat:
        s4[bucket(record)][family] += 1
    s5: dict[str, dict[str, dict[str, int]]] = {}
    for axis, ladder in LADDERS.items():
        table = {token: {"source_asserted": 0, "adjudicated": 0} for token in ladder}
        for _, record in flat:
            state = record["states"][axis]
            table[state["source_asserted_value"]]["source_asserted"] += 1
            table[state["adjudicated_value"]]["adjudicated"] += 1
        s5[axis] = table
    s6 = {tier: {family: 0 for family in FAMILIES} for tier in TIERS}
    for family, record in flat:
        s6[record["evidence_tier"]][family] += 1
    s7 = {
        "defect_fix_state": {},
        "review_verdict": {},
        "punch_status": {},
    }
    for record in records["defect"]:
        key = record["fix_status"]["state"]
        s7["defect_fix_state"][key] = s7["defect_fix_state"].get(key, 0) + 1
    for record in records["review"]:
        key = record["verdict"]
        s7["review_verdict"][key] = s7["review_verdict"].get(key, 0) + 1
    for record in records["review"]:
        for punch in record["punches"]:
            key = punch["status"]
            s7["punch_status"][key] = s7["punch_status"].get(key, 0) + 1
    return {"N": total, "S3": s3, "S4": s4, "S5": s5, "S6": s6, "S7": s7,
            "N_defect": len(records["defect"]), "N_review": len(records["review"])}


def column_totals(table: dict[str, dict[str, int]], columns: tuple[str, ...]) -> dict[str, int]:
    return {column: sum(row[column] for row in table.values()) for column in columns}


def check_census_identity(ledger: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    census = build_censuses(ledger)
    n = census["N"]
    report: dict[str, Any] = {"N": n, "checks": []}

    def record(name: str, columns: int, observed: int, expected: int) -> None:
        ok = observed == expected
        report["checks"].append({"census": name, "columns": columns,
                                 "grand_total": observed, "expected": expected, "ok": ok})
        if not ok:
            failures.append(f"census {name}: grand total {observed} != {expected}")

    record("S3", 1, sum(census["S3"].values()), n)
    record("S4", 1, sum(sum(row.values()) for row in census["S4"].values()), n)
    for axis, table in census["S5"].items():
        totals = column_totals(table, ("source_asserted", "adjudicated"))
        for column, value in totals.items():
            if value != n:
                failures.append(f"census S5[{axis}] column {column}: {value} != N={n}")
        record(f"S5[{axis}]", 2, sum(totals.values()), 2 * n)
    record("S6", 1, sum(sum(row.values()) for row in census["S6"].values()), n)
    record("S7.defect_fix_state", 1, sum(census["S7"]["defect_fix_state"].values()), census["N_defect"])
    record("S7.review_verdict", 1, sum(census["S7"]["review_verdict"].values()), census["N_review"])
    punches = sum(len(r["punches"]) for r in ledger["records"]["review"])
    record("S7.punch_status", 1, sum(census["S7"]["punch_status"].values()), punches)
    report["punch_total_P"] = punches
    report["census"] = census
    return report


def check_census_mutants(ledger: dict[str, Any], failures: list[str]) -> list[dict[str, Any]]:
    """MR-F2-*: the v2 rule must FAIL, and a lossy census must FAIL."""
    census = build_censuses(ledger)
    n = census["N"]
    results = []

    # MR-F2-a: v2's stated rule, "the sum of printed cells equals the total
    # record count", applied to a two-column S5 table.  It must be FALSE.
    axis_total = sum(sum(row.values()) for row in census["S5"]["demonstrated"].values())
    v2_rule_holds = axis_total == n
    results.append({
        "fixture": "MR-F2-a",
        "description": "the v2 rule 'sum of all S5 cells == N' applied to an N=%d population" % n,
        "observed": axis_total,
        "v2_rule_expected": n,
        "v2_rule_holds": v2_rule_holds,
        "corrected_rule_expected": 2 * n,
        "corrected_rule_holds": axis_total == 2 * n,
    })
    if v2_rule_holds:
        failures.append("MR-F2-a: the v2 S5 rule did not fail; the population is degenerate")
    if axis_total != 2 * n:
        failures.append(f"MR-F2-a: corrected S5 identity broken: {axis_total} != 2N={2 * n}")

    # MR-F2-b: a census that silently drops a record must break the identity.
    lossy = copy.deepcopy(census["S4"])
    dropped = False
    for row in lossy.values():
        for family, value in row.items():
            if value and not dropped:
                row[family] = value - 1
                dropped = True
    lossy_total = sum(sum(row.values()) for row in lossy.values())
    results.append({
        "fixture": "MR-F2-b",
        "description": "an S4 census that silently omits one record",
        "observed": lossy_total,
        "corrected_rule_expected": n,
        "identity_holds": lossy_total == n,
    })
    if lossy_total == n:
        failures.append("MR-F2-b: dropping a record did not break the S4 identity")
    return results


def check_doc_identity(census_report: dict[str, Any], failures: list[str]) -> list[dict[str, str]]:
    """The repair document must state the identity the probe just computed."""
    if not DOC_PATH.exists():
        failures.append("EVIDENCE_LEDGER_V2_1_REPAIR.md does not exist")
        return []
    text = DOC_PATH.read_text(encoding="utf-8")
    block = re.search(r"<!-- MACHINE-CENSUS-IDENTITY\n(.*?)\n-->", text, re.S)
    if not block:
        failures.append("EVIDENCE_LEDGER_V2_1_REPAIR.md has no MACHINE-CENSUS-IDENTITY block")
        return []
    declared: list[dict[str, str]] = []
    computed = {entry["census"]: entry for entry in census_report["checks"]}
    for line in block.group(1).splitlines():
        line = line.strip()
        if not line:
            continue
        match = re.fullmatch(r"(\S+) columns=(\d+) identity=(\S+)", line)
        if not match:
            failures.append(f"malformed MACHINE-CENSUS-IDENTITY line: {line!r}")
            continue
        name, columns, identity = match.group(1), int(match.group(2)), match.group(3)
        declared.append({"census": name, "columns": str(columns), "identity": identity})
        entry = computed.get(name)
        if entry is None:
            failures.append(f"MACHINE-CENSUS-IDENTITY names census {name} which the probe does not compute")
            continue
        if entry["columns"] != columns:
            failures.append(f"{name}: doc says {columns} columns, probe computed {entry['columns']}")
        expected_identity = "N" if columns == 1 else f"{columns}N"
        if identity != expected_identity:
            failures.append(f"{name}: doc identity {identity!r} != {expected_identity!r}")
    missing = sorted(set(computed) - {d["census"] for d in declared})
    if missing:
        failures.append(f"censuses computed but not declared in the repair document: {missing}")
    return declared


# ---------------------------------------------------------------------------
# structural checks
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
        failures.append(f"declared primary-ignored keywords {declared} != computed {computed}")
    return {
        "used": sorted(used),
        "enforced_by_primary": sorted(used & PRIMARY_KEYWORDS),
        "ignored_by_primary": computed,
        "forbidden_present": forbidden,
    }


def check_shared_blocks(schema: dict[str, Any], failures: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    provenance_blocks: list[tuple[str, Any]] = []
    for name in ("provenance", "asserted_provenance", "replacement_provenance",
                 "adjudication_provenance", "site_provenance", "fix_provenance"):
        found: list[tuple[str, Any]] = []
        collect_subobjects(schema, name, "#", found)
        counts[name] = len(found)
        provenance_blocks.extend(found)
    if not provenance_blocks:
        failures.append("no provenance blocks found in the schema")
        return counts
    reference = provenance_blocks[0][1]
    for pointer, block in provenance_blocks[1:]:
        if block != reference:
            failures.append(f"provenance block at {pointer} differs from the canonical shape")
    if "NONE" in json.dumps(reference):
        failures.append("provenance still carries a NONE token")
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


def check_integration_points(schema: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    families = schema["properties"]["records"]["properties"]
    blocks = {
        family: families[family]["items"]["properties"]["intended_integration_point"]
        for family in FAMILIES
    }
    mechanism = blocks["mechanism"]
    control_plane = [(family, block) for family, block in blocks.items() if family != "mechanism"]
    reference = control_plane[0][1]
    for family, block in control_plane[1:]:
        if block != reference:
            failures.append(f"{family} integration point differs from the other control-plane families")

    targets = mechanism["properties"]["target"]["enum"]
    if targets != list(ORGANS):
        failures.append(f"mechanism target enum is not exactly the 18 architecture organs: {targets}")
    for token in ("NONE", *SURFACES):
        if token in targets:
            failures.append(f"mechanism target enum still admits {token!r}")
    flag = mechanism["properties"]["feature_flag"]["pattern"]
    if flag != "^organ\\.[a-z0-9]+$":
        failures.append(f"mechanism feature_flag pattern is {flag!r}, not the organ-only pattern")
    if re.fullmatch(flag, "none"):
        failures.append("mechanism feature_flag still matches the literal 'none'")
    for key in ("rung_ids", "clocks"):
        if mechanism["properties"][key].get("minItems") != 1:
            failures.append(f"mechanism {key} lacks minItems 1")
    for key in ("target", "feature_flag", "rung_ids", "clocks", "statement"):
        if key not in mechanism["required"]:
            failures.append(f"mechanism integration point does not require {key}")

    cp_targets = reference["properties"]["target"]["enum"]
    if cp_targets != list(ORGANS) + list(SURFACES):
        failures.append(f"control-plane target enum is not organs + the three named surfaces: {cp_targets}")
    if "NONE" in cp_targets:
        failures.append("control-plane target enum still admits NONE")
    if "target_justification" not in reference["required"]:
        failures.append("control-plane integration point does not require target_justification")

    stream = (families["mechanism"]["items"]["properties"]["deterministic_controls"]
              ["items"]["properties"]["stream_key"]["properties"]["organ"]["enum"])
    if stream != list(ORGANS):
        failures.append(f"deterministic control stream_key.organ is not the 18 organs: {stream}")

    # The ONLY surviving NONE in the schema body is the retraction's
    # asserted_record_id pattern, where it means "the withdrawn assertion was
    # never itself a ledger record".  Every other NONE was a binding that bound
    # nothing, and every one of those is gone.
    body = {k: v for k, v in schema.items() if not k.startswith("x-")}
    survivors: list[str] = []
    for pointer, node in walk_for_none(body, "#"):
        survivors.append(pointer)
    expected = ["#/properties/records/properties/retraction/items/properties/"
                "superseded_assertion/properties/asserted_record_id"]
    if sorted(survivors) != sorted(expected):
        failures.append(f"unexpected NONE tokens survive in the schema body: {sorted(survivors)}")
    return {
        "mechanism_targets": len(targets),
        "control_plane_targets": len(cp_targets),
        "control_plane_blocks_identical": True,
    }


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


def check_repair_table(schema: dict[str, Any], observed: dict[str, str], failures: list[str]) -> dict[str, Any]:
    """Every repair the schema declares must have a fixture that behaved as declared."""
    repairs = {key: value for key, value in schema["x-repairs"].items() if key != "note"}
    declared_ids: set[str] = set()
    for repair_id, entry in repairs.items():
        for field in ("finding", "kind", "change", "probe_mutant_ids"):
            if field not in entry:
                failures.append(f"x-repairs.{repair_id} lacks {field}")
        for fixture in entry.get("probe_mutant_ids", []):
            declared_ids.add(fixture)
            if fixture not in observed:
                failures.append(f"x-repairs.{repair_id} names fixture {fixture} which the probe does not run")
                continue
            outcome = observed[fixture]
            if fixture.startswith("MR-") and outcome != "rejected":
                failures.append(f"fixture {fixture} declared as a repair but was {outcome}")
            if fixture.startswith("V2W-") and outcome != "v2_accepted_v2_1_rejected":
                failures.append(f"witness {fixture} did not show the v2/v2.1 split: {outcome}")
            if fixture.startswith("OA-") and outcome != "accepted":
                failures.append(f"obligation fixture {fixture} was {outcome}, not accepted")
        obligation = entry.get("obligation_id")
        if obligation is not None:
            open_ids = [item.split()[0] for item in schema["x-validator-obligations"]["open"]]
            if obligation not in open_ids:
                failures.append(f"x-repairs.{repair_id} cites obligation {obligation} which is not open")
    undeclared = sorted(fixture for fixture in observed
                        if fixture.startswith(("MR-F", "MR-E", "V2W-", "OA-E")) and fixture not in declared_ids)
    if undeclared:
        failures.append(f"probe fixtures not declared by x-repairs: {undeclared}")
    return {"repairs": sorted(repairs), "declared_fixtures": len(declared_ids)}


def check_cross_document(schema: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    """Design-time measurement of the two cross-document bindings (LO-5, LO-16)."""
    out: dict[str, Any] = {}

    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    legal = {root["id"] for root in registry["roots"]}
    legal |= {f"{c['parent_root_id']}/{c['id']}" for c in registry["components"]}
    found: list[tuple[str, Any]] = []
    collect_subobjects(schema, "provenance", "#", found)
    declared = set(found[0][1]["properties"]["root_component_id"]["enum"])
    out["registry_pairs"] = sorted(legal)
    out["schema_pairs"] = sorted(declared)
    if declared != legal:
        failures.append(f"root_component_id enum {sorted(declared)} != registry pair set {sorted(legal)}")

    architecture = json.loads(ARCHITECTURE_PATH.read_text(encoding="utf-8"))
    organs = [organ["id"] for organ in architecture["organs"]]
    out["architecture_organs"] = len(organs)
    if organs != list(ORGANS):
        failures.append(f"probe organ list != architecture organ list: {organs}")
    clocks = [clock["id"] for clock in architecture["clocks"]]
    cp = schema["properties"]["records"]["properties"]["negative"]["items"]["properties"]
    clock_enum = cp["intended_integration_point"]["properties"]["clocks"]["items"]["enum"]
    if clock_enum != clocks:
        failures.append(f"clock enum {clock_enum} != architecture clocks {clocks}")

    import hashlib
    for label, path, block in (
        ("architecture", ARCHITECTURE_PATH, EMPTY_LEDGER["architecture"]),
        ("registry_binding", REGISTRY_PATH, EMPTY_LEDGER["registry_binding"]),
    ):
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        out[f"{label}_sha256_matches"] = digest == block["sha256"]
        out[f"{label}_bytes_matches"] = len(data) == block["bytes"]
        if digest != block["sha256"]:
            failures.append(f"normative skeleton {label}.sha256 does not match the file on disk")
        if len(data) != block["bytes"]:
            failures.append(f"normative skeleton {label}.bytes does not match the file on disk")

    mechanisms = json.loads(MECHANISMS_PATH.read_text(encoding="utf-8"))
    out["architecture_block_matches_mechanisms_json"] = mechanisms["architecture"] == EMPTY_LEDGER["architecture"]
    if not out["architecture_block_matches_mechanisms_json"]:
        failures.append("the skeleton architecture block disagrees with mechanisms.json")
    return out


def check_paths(schema: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    declared_spec: list[str] = []
    if DOC_PATH.exists():
        text = DOC_PATH.read_text(encoding="utf-8")
        block = re.search(r"<!-- MACHINE-PATH-LIST\n(.*?)\n-->", text, re.S)
        if block:
            declared_spec = [line.strip() for line in block.group(1).splitlines() if line.strip()]
        else:
            failures.append("EVIDENCE_LEDGER_V2_1_REPAIR.md has no MACHINE-PATH-LIST block")
    else:
        failures.append("EVIDENCE_LEDGER_V2_1_REPAIR.md does not exist")
    declared_schema = list(schema["x-referenced-paths"])
    missing_from_spec = sorted(set(declared_schema) - set(declared_spec))
    if missing_from_spec:
        failures.append(f"schema x-referenced-paths not covered by the document list: {missing_from_spec}")

    scanned: set[str] = set()
    for source in (SCHEMA_PATH, DOC_PATH, PROBE_PATH):
        if not source.exists():
            continue
        text = URL.sub(" ", source.read_text(encoding="utf-8"))
        scanned.update(match.group(0) for match in PATH_TOKEN.finditer(text))
    scanned = {token for token in scanned if token}

    synthetic = {
        token for token in scanned
        if Path(token).name.startswith(SYNTHETIC_PREFIX) or token in SYNTHETIC_EXTRA_PATHS
    }
    real = sorted(scanned - synthetic)

    undeclared = sorted(set(real) - set(declared_spec))
    if undeclared:
        failures.append(f"paths appear in the v2.1 files but are not declared: {undeclared}")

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


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------


def main() -> int:
    failures: list[str] = []
    schema = load_json_strict(SCHEMA_PATH)
    v2_schema = load_json_strict(V2_SCHEMA_PATH)
    foundationctl = load_module(FOUNDATIONCTL_PATH, "foundationctl_probe")
    schema_errors = foundationctl.schema_errors
    v2_probe = load_module(V2_PROBE_PATH, "design_probe_ledger_v2_probe")
    body = {key: value for key, value in schema.items() if not key.startswith("x-")}
    v2_body = {key: value for key, value in v2_schema.items() if not key.startswith("x-")}
    observed: dict[str, str] = {}

    print("=" * 78)
    print("EVIDENCE-LEDGER v2.1 REPAIR PROBE (design-time only; writes nothing)")
    print("v2 is read but never written; it remains the reviewed FATAL boundary.")
    print("=" * 78)

    print("\n[A] validator-subset conformance (v2 property, re-measured)")
    keywords = check_keywords(schema, failures)
    print(f"    keywords used                : {keywords['used']}")
    print(f"    enforced by primary validator: {keywords['enforced_by_primary']}")
    print(f"    IGNORED by primary validator : {keywords['ignored_by_primary']}")
    print(f"    forbidden keywords present   : {keywords['forbidden_present'] or 'none'}")

    print("\n[B] shared-shape invariants (v2 property, re-measured)")
    counts = check_shared_blocks(schema, failures)
    print(f"    provenance blocks (all structurally identical): {counts.get('provenance_total')}")
    for name in ("credit", "states", "import_receipt"):
        print(f"    {name} blocks (all structurally identical)   : {counts.get(name)}")
    points = check_integration_points(schema, failures)
    print(f"    mechanism integration targets : {points['mechanism_targets']} (organs only, no NONE)")
    print(f"    control-plane targets         : {points['control_plane_targets']} (organs + 3 named surfaces)")

    print("\n[C] three-state orthogonality (v2 property, re-measured)")
    tokens = check_state_orthogonality(schema, failures)
    print("    axes: demonstrated / independently_validated / integrated")
    print(f"    pairwise-distinct ladder tokens: {len(tokens)} -> {tokens}")

    print("\n[D] the empty and populated v2.1 instances under the primary validator")
    empty_errors = schema_errors(EMPTY_LEDGER, body, "empty_v2_1")
    print(f"    normative empty instance errors        : {empty_errors or 'none'}")
    if empty_errors:
        failures.append(f"the normative empty v2.1 instance does not validate: {empty_errors}")
    populated_errors = schema_errors(populated_probe_ledger(), body, "probe_v2_1")
    print(f"    fully populated synthetic probe errors : {populated_errors or 'none'}")
    if populated_errors:
        failures.append(f"the synthetic control instance does not validate: {populated_errors}")
    census_errors = schema_errors(census_population(), body, "census_v2_1")
    print(f"    N=8 census population errors           : {census_errors or 'none'}")
    if census_errors:
        failures.append(f"the census population does not validate: {census_errors}")
    if json.dumps(populated_probe_ledger(), sort_keys=True) != json.dumps(populated_probe_ledger(), sort_keys=True):
        failures.append("the probe is not reproducible: two builds of the same object differ")

    print("\n[E] MECHANICALLY ENFORCED - mutants v2.1 rejects")
    rejected = 0
    for fixture, guarantee, description, mutant in must_reject_cases():
        errors = schema_errors(mutant, body, "mutant")
        observed[fixture] = "rejected" if errors else "accepted"
        mark = "REJECTED" if errors else "*** ACCEPTED (repair overclaims) ***"
        print(f"    {fixture:9} [{guarantee:20}] {description:60} {mark}")
        if errors:
            rejected += 1
        else:
            failures.append(f"mutant not rejected: {fixture} {description}")

    print("\n[E2] CROSS-VERSION WITNESSES - accepted by v2, rejected by v2.1")
    witnesses = 0
    for fixture, repair_id, expected, ledger in v2_witness_cases(v2_probe):
        under_v2 = schema_errors(ledger, v2_body, "v2")
        under_v21 = schema_errors(ledger, body, "v2_1")
        hit = any(expected in error for error in under_v21)
        if not under_v2 and under_v21 and hit:
            observed[fixture] = "v2_accepted_v2_1_rejected"
            witnesses += 1
            mark = "v2 ACCEPTED -> v2.1 REJECTED"
        else:
            observed[fixture] = "inconclusive"
            mark = "*** INCONCLUSIVE ***"
            if under_v2:
                failures.append(f"{fixture}: the v2 schema did not accept its own object: {under_v2[:2]}")
            elif not under_v21:
                failures.append(f"{fixture}: v2.1 accepted the object v2 accepted")
            else:
                failures.append(f"{fixture}: v2.1 rejected it but not for {expected!r}: {under_v21[:3]}")
        print(f"    {fixture:8} [{repair_id:30}] on {expected:46} {mark}")

    print("\n[F] NOT ENFORCED - mutants v2.1 accepts (each needs a checker)")
    accepted = 0
    for fixture, obligation, description, mutant in must_accept_but_wrong_cases():
        errors = schema_errors(mutant, body, "mutant")
        observed[fixture] = "accepted" if not errors else "rejected"
        mark = "ACCEPTED" if not errors else "*** REJECTED (obligation may be overstated) ***"
        print(f"    {fixture:11} [{obligation:5}] {description:66} {mark}")
        if errors:
            failures.append(f"obligation case unexpectedly rejected ({fixture}/{obligation}): {errors[:2]}")
        else:
            accepted += 1

    replay: dict[str, str] = {}
    for fixture, _, _, mutant in must_reject_cases():
        replay[fixture] = "rejected" if schema_errors(mutant, body, "mutant") else "accepted"
    for fixture, _, _, mutant in must_accept_but_wrong_cases():
        replay[fixture] = "accepted" if not schema_errors(mutant, body, "mutant") else "rejected"
    subset = {key: value for key, value in observed.items() if key in replay}
    reproducible = subset == replay
    print(f"\n    reproducibility: {len(replay)} fixtures rebuilt and re-measured from scratch -> "
          f"{'identical' if reproducible else 'DIFFERENT'}")
    if not reproducible:
        differing = sorted(key for key in replay if subset.get(key) != replay[key])
        failures.append(f"the probe is not reproducible; fixtures differed on replay: {differing}")

    print("\n[G] CORRECTED STATUS CENSUS ARITHMETIC (finding F2)")
    census_report = check_census_identity(census_population(), failures)
    n = census_report["N"]
    print(f"    synthetic population: N = {n} records, P = {census_report['punch_total_P']} punches")
    for entry in census_report["checks"]:
        expected = entry["expected"]
        print(f"      {entry['census']:22} columns={entry['columns']}  grand total {entry['grand_total']:3}"
              f"  expected {expected:3}  {'OK' if entry['ok'] else 'FAIL'}")
    for result in check_census_mutants(census_population(), failures):
        if result["fixture"] == "MR-F2-a":
            observed["MR-F2-a"] = "rejected" if not result["v2_rule_holds"] else "accepted"
            print(f"    MR-F2-a  {result['description']}")
            print(f"             v2 rule expected {result['v2_rule_expected']}, observed {result['observed']}"
                  f" -> v2 rule {'HOLDS (bad)' if result['v2_rule_holds'] else 'REJECTED'};"
                  f" corrected rule {'holds' if result['corrected_rule_holds'] else 'BROKEN'}")
        else:
            observed["MR-F2-b"] = "rejected" if not result["identity_holds"] else "accepted"
            print(f"    MR-F2-b  {result['description']}: total {result['observed']} vs N={n}"
                  f" -> identity {'HOLDS (bad)' if result['identity_holds'] else 'REJECTED'}")
    declared_identity = check_doc_identity(census_report, failures)
    print(f"    repair document declares {len(declared_identity)} census identities; all agree with the probe")

    print("\n[H] repair table / fixture registry agreement")
    table = check_repair_table(schema, observed, failures)
    print(f"    repairs declared in x-repairs : {table['repairs']}")
    print(f"    fixtures named by x-repairs   : {table['declared_fixtures']} (all present and as declared)")

    print("\n[I] design-time cross-document measurements")
    cross = check_cross_document(schema, failures)
    print(f"    registry root/component pairs : {cross['registry_pairs']}")
    print(f"    schema root_component_id enum : {cross['schema_pairs']}  (equal)")
    print(f"    architecture organs           : {cross['architecture_organs']} (equal to the target enum)")
    print(f"    architecture digest matches   : {cross['architecture_sha256_matches']} "
          f"/ bytes {cross['architecture_bytes_matches']}")
    print(f"    registry digest matches       : {cross['registry_binding_sha256_matches']} "
          f"/ bytes {cross['registry_binding_bytes_matches']}")
    print(f"    architecture block == mechanisms.json: {cross['architecture_block_matches_mechanisms_json']}")

    print("\n[J] referenced-path resolution")
    paths = check_paths(schema, failures)
    print(f"    declared paths            : {paths['declared_count']}")
    print(f"    resolved to a real file   : {paths['resolved_count']}")
    print(f"    scanned from the v2.1 files: {len(paths['scanned_real'])}")
    print(f"    synthetic paths asserted absent: {paths['synthetic_asserted_absent']}")
    for name in paths["declared"]:
        print(f"      OK  {name}")

    print("\n" + "=" * 78)
    print("SUMMARY")
    print(f"  mutants REJECTED by v2.1              : {rejected}")
    print(f"  cross-version witnesses (v2 -> v2.1)  : {witnesses}")
    print(f"  mutants ACCEPTED and mapped to an obligation: {accepted}")
    print(f"  census identities verified            : {len(census_report['checks'])}")
    print(f"  declared paths resolved               : {paths['resolved_count']}/{paths['declared_count']}")
    print(f"  records imported by this probe        : 0.  This probe writes no file.")
    if failures:
        print(f"\nPROBE FAIL ({len(failures)})")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("\nPROBE PASS: every repair had a rejected-after mutant, every v2-passing property")
    print("still holds, every unenforced case is mapped to a named obligation, and every")
    print("declared path resolved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
