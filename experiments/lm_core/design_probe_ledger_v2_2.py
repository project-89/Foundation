#!/usr/bin/env python3
"""Design-time probe for the evidence-ledger v2.2 CONTRACT REPAIR.  NOT PART OF THE RIG.

This module imports nothing from ``rig.py``, writes no file, publishes no
receipt, and grants no claim, capability, evidence, or rung credit.  It is the
descendant of ``experiments/lm_core/design_probe_ledger_v2_1.py``, which is
preserved byte-unchanged, as is its own ancestor
``experiments/lm_core/design_probe_ledger_v2.py``.  This probe *imports* both,
so every "validated under v2" and "validated under v2.1" object below is that
object verbatim rather than a retyping of it.

It measures, in order:

1.  every property the v2 and v2.1 probes measured, re-measured against v2.2,
    so a referee can see that nothing which passed was broken;
2.  the STRUCTURAL DIFF v2.1 -> v2.2, asserted to be exactly the declared
    change set -- the mechanical form of "only the changes the review requires";
3.  for every v2.2 schema repair, a mutant the v2.2 schema REJECTS;
4.  CROSS-VERSION WITNESSES in two directions: objects the v2 schema accepted
    and v2.2 refuses, and objects the v2.1 schema accepted whose faithful v2.2
    translation v2.2 refuses;
5.  what v2.2 still ACCEPTS even though the design says it must not, each mapped
    to a named obligation (LO-n) -- and, for the four obligations this repair
    introduces, a REFERENCE PREDICATE that flags the fixture, so the obligation
    is a specification rather than a gesture;
6.  the CENSUS as REAL MATRICES: every cell checked against an independent
    recount, per-column totals and grand totals checked under each census's
    declared SHAPE, and the v2.1 single-formula rule proved false on the
    partitioned censuses;
7.  the token-survival claim, enumerated and checked position by position;
8.  whether every repository path named by the three v2.2 files resolves.

Every JSON object constructed here is a SYNTHETIC PROBE built in memory to
exercise the schema.  None of them is a record, none of them is evidence, and
none of them may ever be copied into ``experiments/lm_core/evidence_ledger.json``.
Synthetic provenance deliberately points at paths that do not exist; that
non-existence is itself one of the measurements (obligations LO-4, LO-17, LO-25).

Usage::

    python3 experiments/lm_core/design_probe_ledger_v2_2.py

Exit status 0 means every enforcement assertion held, every declared repair had
a fixture that behaved as declared, and every declared path resolved.  Any other
status means the repair document is overclaiming and must be corrected before
review.
"""

from __future__ import annotations

import copy
import hashlib
import importlib.machinery
import importlib.util
import json
import re
from pathlib import Path
from typing import Any, Callable


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SCHEMA_PATH = HERE / "evidence_ledger_v2_2.schema.json"
DOC_PATH = HERE / "EVIDENCE_LEDGER_V2_2_REPAIR.md"
PROBE_PATH = Path(__file__).resolve()
V2_SCHEMA_PATH = HERE / "evidence_ledger_v2.schema.json"
V21_SCHEMA_PATH = HERE / "evidence_ledger_v2_1.schema.json"
V2_PROBE_PATH = HERE / "design_probe_ledger_v2.py"
V21_PROBE_PATH = HERE / "design_probe_ledger_v2_1.py"
FOUNDATIONCTL_PATH = ROOT / "foundationctl"
REGISTRY_PATH = ROOT / "program" / "repositories_v1_2.json"
ARCHITECTURE_PATH = ROOT / "program" / "architecture" / "living_mind.json"
MECHANISMS_PATH = HERE / "mechanisms.json"

SYNTHETIC_PREFIX = "SYNTHETIC-PROBE"
SYNTHETIC_SOURCE = "synthetic/SYNTHETIC-PROBE-SOURCE-THAT-DOES-NOT-EXIST.md"
# A synthetic import event.  It must match the import_event_path pattern to be
# usable as a probe value, so it cannot carry the SYNTHETIC-PROBE basename
# marker; the all-zero 12-hex suffix is its marker instead.  The probe asserts
# it does NOT exist, which is the whole point of obligations LO-17 and LO-25.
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

# FIVE record families; SEVEN storage arrays.  The review family is partitioned
# by its immutable verdict.  Keeping the two words distinct is the whole point.
FAMILIES = ("mechanism", "negative", "retraction", "defect", "review")
ARRAYS = ("mechanism", "negative", "retraction", "defect",
          "review_pass", "review_pass_with_punches", "review_fatal")
REVIEW_ARRAYS = ("review_pass", "review_pass_with_punches", "review_fatal")
ARRAY_FAMILY = {name: ("review" if name.startswith("review") else name) for name in ARRAYS}
ARRAY_VERDICT = {
    "review_pass": "PASS",
    "review_pass_with_punches": "PASS-WITH-PUNCHES",
    "review_fatal": "FATAL",
}
CONTROL_PLANE_ARRAYS = tuple(name for name in ARRAYS if name != "mechanism")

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
FIX_STATES = ("open", "fixed", "wont_fix", "superseded", "unknown_at_import")
VERDICTS = ("FATAL", "PASS-WITH-PUNCHES", "PASS")
PUNCH_STATES = ("open", "closed", "unknown_at_import")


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


def canonical_bytes(value: Any) -> bytes:
    """The canonicalization pinned by import_receipt.record_substance_sha256.

    Sorted keys, tight separators, no ASCII escaping.  It coincides with RFC
    8785 over the value space this contract admits: strings, booleans and
    non-negative integers.  No float is representable anywhere in the schema,
    which is the only place the two canonicalizations would diverge.
    """
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha256_of(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


# ---------------------------------------------------------------------------
# schema walking (identical technique to the v2 and v2.1 probes)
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


def walk_for_bare_tokens(node: Any, pointer: str) -> list[str]:
    """Every schema node whose enum, const or pattern carries a BARE NONE/none.

    The three axis nulls demo_none / indep_none / integ_none are compound
    tokens and are deliberately NOT matched: the word-boundary test below
    treats '_' as a word character, exactly as the design document states.
    """
    bare = re.compile(r"(?<![A-Za-z0-9_])(NONE|none)(?![A-Za-z0-9_])")
    hits: list[str] = []
    if isinstance(node, dict):
        enum = node.get("enum")
        if isinstance(enum, list) and any(isinstance(v, str) and bare.search(v) for v in enum):
            hits.append(pointer)
        const = node.get("const")
        if isinstance(const, str) and bare.fullmatch(const):
            hits.append(pointer)
        pattern = node.get("pattern")
        if isinstance(pattern, str) and bare.search(pattern):
            hits.append(pointer)
        for key, value in node.items():
            if key in ("enum", "const", "pattern", "description", "title"):
                continue
            if key == "properties" and isinstance(value, dict):
                for prop, sub in value.items():
                    hits.extend(walk_for_bare_tokens(sub, f"{pointer}/properties/{prop}"))
            elif isinstance(value, (dict, list)):
                hits.extend(walk_for_bare_tokens(value, f"{pointer}/{key}"))
    elif isinstance(node, list):
        for index, item in enumerate(node):
            hits.extend(walk_for_bare_tokens(item, f"{pointer}[{index}]"))
    return hits


def resolve_pointer(schema: dict[str, Any], pointer: str) -> Any:
    node: Any = schema
    for part in pointer.lstrip("#").strip("/").split("/"):
        if not part:
            continue
        node = node[part]
    return node


# ---------------------------------------------------------------------------
# synthetic v2.2 probe objects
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
    """The digests are placeholders until finalize_record fills the real one.

    import_event_binding is deliberately fabricated (all zeros): the event it
    names does not exist, and that the schema still accepts the fabrication is
    fixture OA-R5-a, mapped to obligation LO-25.
    """
    return {
        "session": "20260101T000000Z-synthetic-probe-00000000",
        "actor": "synthetic-probe",
        "role": "builder",
        "packet": "LM-CORE-RIG",
        "imported_utc": "2026-01-01T00:00:00.000000Z",
        "import_event_id": "20260101T000000Z-LM-CORE-RIG-artifact-000000000000",
        "import_event_path": SYNTHETIC_EVENT,
        "import_event_binding": {"sha256": "0" * 64, "blob": "0" * 40, "bytes": 1},
        "record_substance_sha256": "0" * 64,
        "ledger_sha256_before": "0" * 64,
    }


def finalize_record(record: dict[str, Any], ledger_before: str) -> dict[str, Any]:
    """Fill the two digests a real importer would compute (R5).

    record_substance_sha256 covers the record with its own import_receipt
    REMOVED -- that exclusion is what breaks the cycle "the receipt binds the
    event, the event binds the record".  The probe computes it here to show the
    canonicalization is well defined and deterministic; whether the value is
    TRUE of any file on disk is obligation LO-25.
    """
    substance = {key: value for key, value in record.items() if key != "import_receipt"}
    record["import_receipt"]["record_substance_sha256"] = sha256_of(substance)
    record["import_receipt"]["ledger_sha256_before"] = ledger_before
    return record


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
    supersedes: str = "NONE",
) -> dict[str, Any]:
    record = synthetic_common(record_id, "retraction", tier, states)
    record["intended_integration_point"] = control_plane_binding(target)
    record.update(
        {
            "superseded_assertion": {
                "statement": "SYNTHETIC PROBE",
                "asserted_record_id": supersedes,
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


def punch(number: int, status: str) -> dict[str, Any]:
    return {"punch_id": f"PUNCH-{number:03d}", "statement": "SYNTHETIC PROBE", "status": status}


EMPTY_LEDGER: dict[str, Any] = {
    "schema_version": "2.2",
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
    "records": {name: [] for name in ARRAYS},
}

# The ledger state every synthetic record declares it was appended to.  Using
# the empty skeleton makes the value deterministic and demonstrates that
# ledger_sha256_before is computable without self-reference.
EMPTY_LEDGER_SHA256 = sha256_of(EMPTY_LEDGER)


def finalized(record: dict[str, Any]) -> dict[str, Any]:
    return finalize_record(record, EMPTY_LEDGER_SHA256)


def populated_probe_ledger() -> dict[str, Any]:
    """One record per storage array: the minimal control that must validate."""
    ledger = copy.deepcopy(EMPTY_LEDGER)
    ledger["records"] = {
        "mechanism": [finalized(synthetic_mechanism())],
        "negative": [finalized(synthetic_negative())],
        "retraction": [finalized(synthetic_retraction())],
        "defect": [finalized(synthetic_defect())],
        "review_pass": [finalized(synthetic_review("LMEV-REV-0000", verdict="PASS"))],
        "review_pass_with_punches": [finalized(synthetic_review(
            "LMEV-REV-0001", verdict="PASS-WITH-PUNCHES", punches=[punch(1, "open")]))],
        "review_fatal": [finalized(synthetic_review("LMEV-REV-0002", verdict="FATAL",
                                                    punches=[punch(1, "open")]))],
    }
    return ledger


def census_population() -> dict[str, Any]:
    """A deliberately uneven population (N = 9, P = 4) for the census check."""
    ledger = copy.deepcopy(EMPTY_LEDGER)
    ledger["records"] = {
        "mechanism": [
            finalized(synthetic_mechanism("LMEV-MECH-0001", "BODY", "formal_lean_proof",
                                          synthetic_states("demo_rig_reproduced", "indep_none", "integ_none"))),
            finalized(synthetic_mechanism("LMEV-MECH-0002", "WIRE", "dev_receipt",
                                          synthetic_states("demo_source_asserted", "indep_source_asserted", "integ_source_asserted"))),
        ],
        "negative": [
            finalized(synthetic_negative("LMEV-NEG-0001", "RETENTION", "receipt_bound_experiment",
                                         synthetic_states("demo_none", "indep_none", "integ_none"))),
            finalized(synthetic_negative("LMEV-NEG-0002", "RIG_HARNESS", "logged_run_no_receipt",
                                         synthetic_states("demo_source_asserted", "indep_fresh_review_passed", "integ_none"))),
        ],
        "retraction": [
            finalized(synthetic_retraction("LMEV-RETR-0001", "CONTRACT_PROCESS", "narrative_report_only",
                                           synthetic_states("demo_none", "indep_none", "integ_rig_wired"))),
        ],
        "defect": [
            finalized(synthetic_defect("LMEV-DEF-0001", "DEFERRED_PENDING_ADJUDICATION", "unassessed_at_import",
                                       synthetic_states("demo_none", "indep_none", "integ_none"))),
        ],
        "review_pass": [
            finalized(synthetic_review("LMEV-REV-0001", "CONTRACT_PROCESS", "reproducible_certificate",
                                       synthetic_states("demo_none", "indep_none", "integ_none"),
                                       verdict="PASS", punches=[punch(1, "closed")])),
        ],
        "review_pass_with_punches": [
            finalized(synthetic_review("LMEV-REV-0002", "N2", "dev_receipt",
                                       synthetic_states("demo_none", "indep_none", "integ_none"),
                                       verdict="PASS-WITH-PUNCHES",
                                       punches=[punch(1, "open"), punch(2, "closed")])),
        ],
        "review_fatal": [
            finalized(synthetic_review("LMEV-REV-0003", "CONTRACT_PROCESS", "narrative_report_only",
                                       synthetic_states("demo_none", "indep_none", "integ_none"),
                                       verdict="FATAL", punches=[punch(1, "open")])),
        ],
    }
    return ledger


def flatten(ledger: dict[str, Any]) -> list[tuple[str, str, dict[str, Any]]]:
    """(storage array, record family, record) for every record in the ledger."""
    return [
        (name, ARRAY_FAMILY[name], record)
        for name in ARRAYS
        for record in ledger["records"][name]
    ]


# ---------------------------------------------------------------------------
# REFERENCE PREDICATES for the obligations this repair introduces
#
# None of these is the validator.  Each is the smallest complete statement of
# what the named obligation's checker must do, executable here so that the
# obligation is a specification a builder can implement and a referee can test,
# rather than a sentence in a table.
# ---------------------------------------------------------------------------


def lo22_duplicate_control_ids(ledger: dict[str, Any]) -> list[str]:
    """LO-22: control_id unique BY KEY within a mechanism record."""
    violations: list[str] = []
    for record in ledger["records"]["mechanism"]:
        seen: dict[str, Any] = {}
        for control in record["deterministic_controls"]:
            key = control["control_id"]
            if key in seen and seen[key] != control:
                violations.append(f"{record['record_id']}: {key} names two different controls")
            seen.setdefault(key, control)
    return violations


def lo23_duplicate_punch_ids(ledger: dict[str, Any]) -> list[str]:
    """LO-23: punch_id unique BY KEY within a review record."""
    violations: list[str] = []
    for name in REVIEW_ARRAYS:
        for record in ledger["records"][name]:
            seen: dict[str, Any] = {}
            for item in record["punches"]:
                key = item["punch_id"]
                if key in seen and seen[key] != item:
                    violations.append(f"{record['record_id']}: {key} names two different punches")
                seen.setdefault(key, item)
    return violations


def lo24_retraction_graph(ledger: dict[str, Any]) -> list[str]:
    """LO-24: the retraction graph is irreflexive and acyclic."""
    edges: dict[str, str] = {}
    violations: list[str] = []
    for record in ledger["records"]["retraction"]:
        source = record["record_id"]
        target = record["superseded_assertion"]["asserted_record_id"]
        if target == "NONE":
            continue
        if target == source:
            violations.append(f"{source}: retraction supersedes itself")
            continue
        edges[source] = target
    colour: dict[str, int] = {}

    def visit(node: str, stack: list[str]) -> None:
        colour[node] = 1
        nxt = edges.get(node)
        if nxt is not None:
            if colour.get(nxt) == 1:
                cycle = stack[stack.index(nxt):] if nxt in stack else [nxt]
                violations.append("retraction cycle: " + " -> ".join([*cycle, nxt]))
            elif colour.get(nxt, 0) == 0:
                visit(nxt, [*stack, nxt])
        colour[node] = 2

    for node in edges:
        if colour.get(node, 0) == 0:
            visit(node, [node])
    return sorted(set(violations))


def lo25_import_event_content(ledger: dict[str, Any]) -> list[str]:
    """LO-25: the import event and the record digests must be TRUE of the bytes."""
    violations: list[str] = []
    for _, _, record in flatten(ledger):
        receipt = record["import_receipt"]
        event = ROOT / receipt["import_event_path"]
        if not event.is_file():
            violations.append(f"{record['record_id']}: import event {receipt['import_event_path']} does not exist")
            continue
        data = event.read_bytes()
        binding = receipt["import_event_binding"]
        if hashlib.sha256(data).hexdigest() != binding["sha256"]:
            violations.append(f"{record['record_id']}: import_event_binding.sha256 does not match the event file")
        if len(data) != binding["bytes"]:
            violations.append(f"{record['record_id']}: import_event_binding.bytes does not match the event file")
        substance = {key: value for key, value in record.items() if key != "import_receipt"}
        if sha256_of(substance) != receipt["record_substance_sha256"]:
            violations.append(f"{record['record_id']}: record_substance_sha256 does not re-derive")
    return violations


def lo25_substance_digests_recompute(ledger: dict[str, Any]) -> list[str]:
    """The half of LO-25 that IS checkable without the event file on disk."""
    violations: list[str] = []
    for _, _, record in flatten(ledger):
        substance = {key: value for key, value in record.items() if key != "import_receipt"}
        if sha256_of(substance) != record["import_receipt"]["record_substance_sha256"]:
            violations.append(f"{record['record_id']}: record_substance_sha256 does not re-derive")
        if record["import_receipt"]["ledger_sha256_before"] != EMPTY_LEDGER_SHA256:
            violations.append(f"{record['record_id']}: ledger_sha256_before is not the declared base state")
    return violations


REFERENCE_PREDICATES = {
    "LO-22": lo22_duplicate_control_ids,
    "LO-23": lo23_duplicate_punch_ids,
    "LO-24": lo24_retraction_graph,
    "LO-25": lo25_import_event_content,
}


# ---------------------------------------------------------------------------
# fixture registry
# ---------------------------------------------------------------------------


def mutate(fn: Callable[[dict[str, Any]], None]) -> dict[str, Any]:
    ledger = populated_probe_ledger()
    fn(ledger)
    return ledger


def must_reject_cases() -> list[tuple[str, str, str, dict[str, Any]]]:
    """(fixture_id, guarantee, description, mutant) the v2.2 schema must reject.

    MR-C* are the carried-forward guarantees from v2 and v2.1, re-measured so a
    referee can see that no property which passed was broken.  MR-F*/MR-E* are
    the v2.1 repairs, re-measured.  MR-R* are the v2.2 repairs.
    """

    def c01(l): l["records"]["mechanism"][0]["credit"]["counts_toward_gate"] = True
    def c02(l): l["records"]["mechanism"][0]["credit"]["counts_toward_gate"] = 1
    def c03(l): l["records"]["mechanism"][0]["credit"]["grants_capability_credit"] = True
    def c04(l): l["records"]["negative"][0]["entry_state"] = "adjudicated"
    def c05(l): l["records"]["mechanism"][0]["states"]["demonstrated"]["adjudicated_value"] = "demo_rig_reproduced"
    def c06(l): l["records"]["mechanism"][0]["states"]["works"] = True
    def c07(l): l["records"]["mechanism"][0]["states"]["demonstrated"]["source_asserted_value"] = "integ_source_asserted"
    def c08(l): l["records"]["mechanism"][0]["record_type"] = "negative"
    def c09(l): l["records"]["mechanism"].append(finalized(synthetic_negative()))
    def c10(l): l["records"]["mechanism"][0]["record_id"] = "LMEV-NEG-0001"
    def c11(l): l["records"]["mechanism"][0]["deterministic_controls"] = []
    def c12(l): l["records"]["mechanism"][0]["deterministic_controls"][0]["import_status"] = "run_in_rig"
    def c13(l): l["records"]["mechanism"][0]["deterministic_controls"][0]["control_can_win"] = False
    def c14(l): l["records"]["review_pass"][0]["verdict"] = "PASS-WITH-NOTES"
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
    def c30(l): l["records"]["review_pass"][0]["reviewed_object"]["digest_pinned"] = False
    def c31(l): l["schema_version"] = 2
    def c32(l): l["schema_version"] = "2"
    def c33(l): l["schema_version"] = "2.1"
    def c34(l): del l["records"]["review_fatal"]

    # F1 -- a mechanism could bind no mechanism (v2 review, repaired in v2.1).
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
    def f1n(l): l["records"]["review_fatal"][0]["intended_integration_point"]["target"] = "NONE"

    # E1/E2/E7/E8 -- the other v2 findings, re-measured.
    def e1a(l): del l["registry_binding"]["commit"]
    def e1b(l): del l["registry_binding"]["blob"]
    def e2a(l): del l["records"]["mechanism"][0]["import_receipt"]["import_event_path"]
    def e2b(l): l["records"]["mechanism"][0]["import_receipt"]["import_event_path"] = SYNTHETIC_BAD_EVENT
    def e7a(l): l["records"]["mechanism"][0]["provenance"]["root_component_id"] = "FOUNDATION/COMPRESSION"
    def e7b(l): l["records"]["mechanism"][0]["provenance"]["root_component_id"] = "COMPRESSION"
    def e8a(l): del l["records"]["retraction"][0]["superseded_assertion"]["asserted_utc"]
    def e8b(l): del l["records"]["retraction"][0]["forcing_adjudication"]["adjudicated_utc"]
    def e8c(l): del l["records"]["retraction"][0]["replacement"]["replacement_utc"]

    # R4 -- verdict semantics completed by verdict-typed sibling arrays.
    def r4a(l): l["records"]["review_pass"][0]["punches"] = [punch(1, "open")]
    def r4b(l): l["records"]["review_pass"][0]["punches"] = [punch(1, "unknown_at_import")]
    def r4c(l): l["records"]["review_pass"][0]["verdict"] = "FATAL"
    def r4d(l): l["records"]["review_fatal"][0]["verdict"] = "PASS"
    def r4e(l): l["records"]["review_pass_with_punches"][0]["punches"] = []
    def r4f(l): l["records"]["review_pass"][0]["punches"] = [punch(1, "closed"), punch(2, "open")]

    # R5 -- import events must be content-bound.
    def r5a(l): del l["records"]["mechanism"][0]["import_receipt"]["import_event_binding"]
    def r5b(l): del l["records"]["mechanism"][0]["import_receipt"]["record_substance_sha256"]
    def r5c(l): del l["records"]["mechanism"][0]["import_receipt"]["ledger_sha256_before"]
    def r5d(l): l["records"]["mechanism"][0]["import_receipt"]["import_event_binding"]["commit"] = "0" * 40
    def r5e(l): l["records"]["mechanism"][0]["import_receipt"]["record_substance_sha256"] = "not-a-digest"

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
        ("MR-C14", "verdict vocabulary", "review verdict 'PASS-WITH-NOTES'", c14),
        ("MR-C15", "provenance mandatory", "provenance without sha256", c15),
        ("MR-C16", "provenance mandatory", "provenance declared unresolved", c16),
        ("MR-C17", "provenance mandatory", "a bare component used as a sovereign root", c17),
        ("MR-C18", "importer role", "import_receipt.role := 'author'", c18),
        ("MR-C19", "defects mandatory", "known_defects := []", c19),
        ("MR-C20", "closed shapes", "record gains a top-level 'works' member", c20),
        ("MR-C21", "closed shapes", "records gains an eighth array", c21),
        ("MR-C22", "closed shapes", "records becomes a flat array", c22),
        ("MR-C23", "version pinning", "schema_version := 1", c23),
        ("MR-C24", "closed shapes", "the negative family is removed entirely", c24),
        ("MR-C25", "defect fix recorded", "fix_status without state", c25),
        ("MR-C26", "retraction bound", "retraction without forcing_adjudication", c26),
        ("MR-C27", "retraction bound", "retraction_completeness := []", c27),
        ("MR-C28", "negative scope", "empty does_not_generalize_beyond", c28),
        ("MR-C29", "version pinning", "v1 authority string reused", c29),
        ("MR-C30", "review binding", "reviewed_object.digest_pinned := false", c30),
        ("MR-C31", "version pinning", "schema_version := 2 (integer)", c31),
        ("MR-C32", "version pinning", "schema_version := '2'", c32),
        ("MR-C33", "version pinning", "schema_version := '2.1' (the FATAL'd predecessor)", c33),
        ("MR-C34", "closed shapes", "a review storage array is removed entirely", c34),
        ("MR-F1-a", "F1 real binding", "mechanism target := 'NONE'", f1a),
        ("MR-F1-b", "F1 real binding", "mechanism feature_flag := 'none'", f1b),
        ("MR-F1-c", "F1 real binding", "mechanism rung_ids := []", f1c),
        ("MR-F1-d", "F1 real binding", "mechanism clocks := []", f1d),
        ("MR-F1-e", "F1 real binding", "control stream_key.organ := 'NONE'", f1e),
        ("MR-F1-f", "F1 real binding", "the ENTIRE v2 no-binding shape at once", f1f),
        ("MR-F1-g", "F1 real binding", "mechanism target := 'RIG_HARNESS' (control-plane surface)", f1g),
        ("MR-F1-h", "F1 real binding", "mechanism target := 'DEFERRED_PENDING_ADJUDICATION'", f1h),
        ("MR-F1-i", "F1 real binding", "mechanism without a feature_flag at all", f1i),
        ("MR-F1-j", "F1 real binding", "non-mechanism target := 'NONE'", f1j),
        ("MR-F1-k", "F1 real binding", "non-mechanism feature_flag := 'none'", f1k),
        ("MR-F1-l", "F1 real binding", "control-plane record without target_justification", f1l),
        ("MR-F1-m", "F1 real binding", "control-plane record with an empty target_justification", f1m),
        ("MR-F1-n", "F1 real binding", "target := 'NONE' in a NEW v2.2 review array", f1n),
        ("MR-E1-a", "E1 global bindings", "registry_binding without commit", e1a),
        ("MR-E1-b", "E1 global bindings", "registry_binding without blob", e1b),
        ("MR-E2-a", "E2 import events", "import_receipt without import_event_path", e2a),
        ("MR-E2-b", "E2 import events", "import_event_path outside program/events/", e2b),
        ("MR-E7-a", "E7 root/component", "root_component_id := 'FOUNDATION/COMPRESSION'", e7a),
        ("MR-E7-b", "E7 root/component", "root_component_id := 'COMPRESSION' (component as root)", e7b),
        ("MR-E8-a", "E8 chronology", "superseded_assertion without asserted_utc", e8a),
        ("MR-E8-b", "E8 chronology", "forcing_adjudication without adjudicated_utc", e8b),
        ("MR-E8-c", "E8 chronology", "replacement without replacement_utc", e8c),
        ("MR-R4-a", "R4 verdict semantics", "a PASS review carrying an OPEN punch", r4a),
        ("MR-R4-b", "R4 verdict semantics", "a PASS review carrying an unknown-at-import punch", r4b),
        ("MR-R4-c", "R4 verdict semantics", "a record in review_pass declaring verdict FATAL", r4c),
        ("MR-R4-d", "R4 verdict semantics", "a record in review_fatal declaring verdict PASS", r4d),
        ("MR-R4-e", "R4 verdict semantics", "PASS-WITH-PUNCHES carrying zero punches (was LO-7)", r4e),
        ("MR-R4-f", "R4 verdict semantics", "a PASS review with one closed and one open punch", r4f),
        ("MR-R5-a", "R5 event content bound", "import_receipt without import_event_binding", r5a),
        ("MR-R5-b", "R5 event content bound", "import_receipt without record_substance_sha256", r5b),
        ("MR-R5-c", "R5 event content bound", "import_receipt without ledger_sha256_before", r5c),
        ("MR-R5-d", "R5 event content bound", "import_event_binding carrying an extra member", r5d),
        ("MR-R5-e", "R5 event content bound", "record_substance_sha256 that is not a digest", r5e),
    ]
    return [(fixture, guarantee, description, mutate(fn)) for fixture, guarantee, description, fn in cases]


def must_accept_but_wrong_cases() -> list[tuple[str, str, str, dict[str, Any]]]:
    """(fixture_id, obligation, description, mutant) triples v2.2 CANNOT reject."""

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
        l["records"]["review_pass"][0]["reviewer"]["independence"] = "same_author"
        l["records"]["review_pass"][0]["reviewer"]["freshness"] = "same_context"

    def e3b(l):
        l["records"]["mechanism"][0]["states"]["independently_validated"]["source_asserted_value"] = "indep_fresh_review_passed"
        l["records"]["mechanism"][0]["states"]["independently_validated"]["basis_record_ids"] = ["LMEV-REV-0000"]
        l["records"]["review_pass"][0]["reviewer"]["actor"] = l["records"]["mechanism"][0]["import_receipt"]["actor"]
        l["records"]["review_pass"][0]["reviewer"]["independence"] = "independent"

    def e4b(l):
        l["records"]["review_fatal"][0]["punches"] = []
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

    # --- the four obligations this repair introduces ------------------------

    def r1a(l):
        controls = l["records"]["mechanism"][0]["deterministic_controls"]
        clone = copy.deepcopy(controls[0])
        clone["statement"] = "SYNTHETIC PROBE - same control_id, different control"
        clone["control_kind"] = "shuffle"
        controls.append(clone)

    def r2a(l):
        punches = l["records"]["review_pass_with_punches"][0]["punches"]
        clone = copy.deepcopy(punches[0])
        clone["statement"] = "SYNTHETIC PROBE - same punch_id, different punch"
        clone["status"] = "closed"
        punches.append(clone)

    def r3a(l):
        record = l["records"]["retraction"][0]
        record["superseded_assertion"]["asserted_record_id"] = record["record_id"]

    def r3b(l):
        first = l["records"]["retraction"][0]
        first["record_id"] = "LMEV-RETR-0001"
        first["superseded_assertion"]["asserted_record_id"] = "LMEV-RETR-0002"
        second = copy.deepcopy(first)
        second["record_id"] = "LMEV-RETR-0002"
        second["superseded_assertion"]["asserted_record_id"] = "LMEV-RETR-0001"
        l["records"]["retraction"] = [first, second]

    def r5a(l):
        pass  # the baseline already fabricates the event digests; the event does not exist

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
        ("OA-E4-b", "LO-7", "FATAL carrying zero punches and no retraction citing it", e4b),
        ("OA-E5-a", "LO-19", "mechanism_kind formal_result with an empty formal_basis", e5a),
        ("OA-E5-b", "LO-19", "evidence_tier formal_lean_proof with an empty formal_basis", e5b),
        ("OA-E6-a", "LO-20", "defect declared fixed with verification kind none", e6a),
        ("OA-E8-a", "LO-21", "adjudication dated before the assertion it retracts", e8a),
        ("OA-R1-a", "LO-22", "one mechanism, two DIFFERENT controls sharing CTL-0000", r1a),
        ("OA-R2-a", "LO-23", "one review, two DIFFERENT punches sharing PUNCH-001", r2a),
        ("OA-R3-a", "LO-24", "a retraction that supersedes ITSELF", r3a),
        ("OA-R3-b", "LO-24", "two retractions that supersede each other (2-cycle)", r3b),
        ("OA-R5-a", "LO-25", "import_event_binding digests fabricated for an event that does not exist", r5a),
    ]
    return [(fixture, obligation, description, mutate(fn)) for fixture, obligation, description, fn in cases]


# ---------------------------------------------------------------------------
# cross-version witnesses
# ---------------------------------------------------------------------------


def v2_witness_cases(v2_probe) -> list[tuple[str, str, str, dict[str, Any]]]:
    """(fixture_id, repair_id, expected v2.2 error substring, v2-shaped ledger).

    Preserved from the v2.1 probe unchanged in intent: every ledger here is
    built by the v2 probe's own constructors, so it is the object that
    validated under v2 verbatim.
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


def translate_v21_to_v22(ledger: dict[str, Any], upgrade_receipts: bool = True) -> dict[str, Any]:
    """The FAITHFUL translation of a v2.1 instance into v2.2 shape.

    Only two things change: the version pin, and the single review array is
    split into the three verdict arrays by each record's own verdict.  When
    upgrade_receipts is true the three R5 digests are added, so the ONLY thing
    a v2.2 rejection can be about is the defect under test.  When it is false,
    the missing content binding IS the defect under test.
    """
    out = copy.deepcopy(ledger)
    out["schema_version"] = "2.2"
    reviews = out["records"].pop("review")
    bucket_of = {verdict: name for name, verdict in ARRAY_VERDICT.items()}
    for name in REVIEW_ARRAYS:
        out["records"][name] = []
    for record in reviews:
        out["records"][bucket_of[record["verdict"]]].append(record)
    out["records"] = {name: out["records"][name] for name in ARRAYS}
    if upgrade_receipts:
        for _, _, record in flatten(out):
            receipt = record["import_receipt"]
            receipt["import_event_binding"] = {"sha256": "0" * 64, "blob": "0" * 40, "bytes": 1}
            receipt["ledger_sha256_before"] = "0" * 64
            substance = {key: value for key, value in record.items() if key != "import_receipt"}
            receipt["record_substance_sha256"] = sha256_of(substance)
    return out


def v21_witness_cases(v21_probe) -> list[tuple[str, str, str, dict[str, Any], dict[str, Any]]]:
    """(fixture_id, repair_id, expected v2.2 error substring, v2.1 object, its v2.2 translation).

    Every v2.1 object here is built by the v2.1 probe's own constructors.  The
    measurement is two-sided: the v2.1 schema ACCEPTS the object, and the
    faithful v2.2 translation of the same object is REJECTED by v2.2 for the
    stated reason.
    """
    pass_with_open_punch = v21_probe.populated_probe_ledger()
    pass_with_open_punch["records"]["review"][0]["verdict"] = "PASS"
    pass_with_open_punch["records"]["review"][0]["punches"] = [
        {"punch_id": "PUNCH-001", "statement": "SYNTHETIC PROBE", "status": "open"}
    ]

    pwp_without_punches = v21_probe.populated_probe_ledger()
    pwp_without_punches["records"]["review"][0]["verdict"] = "PASS-WITH-PUNCHES"
    pwp_without_punches["records"]["review"][0]["punches"] = []

    uncontent_bound = v21_probe.populated_probe_ledger()

    return [
        ("V21W-R4-a", "R4-pass-with-open-punch", "punches[0].status: schema const must be 'closed'",
         pass_with_open_punch, translate_v21_to_v22(pass_with_open_punch)),
        ("V21W-R4-b", "R4-pass-with-open-punch", "punches: schema array shorter than minItems",
         pwp_without_punches, translate_v21_to_v22(pwp_without_punches)),
        ("V21W-R5-a", "R5-import-event-content-binding", "import_event_binding",
         uncontent_bound, translate_v21_to_v22(uncontent_bound, upgrade_receipts=False)),
    ]


# ---------------------------------------------------------------------------
# the census, as REAL MATRICES (finding R-CENSUS)
# ---------------------------------------------------------------------------


def bucket(record: dict[str, Any]) -> str:
    """Total on any schema-valid ledger: target is one closed required enum."""
    return record["intended_integration_point"]["target"]


def build_matrix(
    population: list[tuple[str, str, dict[str, Any]]],
    rows: tuple[str, ...] | list[str],
    columns: tuple[str, ...] | list[str],
    cell_of: Callable[[str, str, dict[str, Any]], tuple[str, str]] | None = None,
    cells_of: Callable[[str, str, dict[str, Any]], list[tuple[str, str]]] | None = None,
) -> tuple[dict[str, dict[str, int]], list[tuple[str, str]]]:
    """Accumulate a census as a real matrix and return it with its assignments."""
    matrix = {row: {column: 0 for column in columns} for row in rows}
    assignments: list[tuple[str, str]] = []
    for array, family, record in population:
        if cell_of is not None:
            places = [cell_of(array, family, record)]
        else:
            places = cells_of(array, family, record)  # type: ignore[misc]
        for row, column in places:
            matrix[row][column] += 1
            assignments.append((row, column))
    return matrix, assignments


def recount_cell(
    population: list[tuple[str, str, dict[str, Any]]],
    row: str,
    column: str,
    cell_of: Callable[[str, str, dict[str, Any]], tuple[str, str]] | None,
    cells_of: Callable[[str, str, dict[str, Any]], list[tuple[str, str]]] | None,
) -> int:
    """An INDEPENDENT recount of one cell: filter, do not accumulate."""
    total = 0
    for array, family, record in population:
        places = [cell_of(array, family, record)] if cell_of is not None else cells_of(array, family, record)  # type: ignore[misc]
        total += sum(1 for place in places if place == (row, column))
    return total


def census_specs(ledger: dict[str, Any]) -> list[dict[str, Any]]:
    """Every census in the STATUS derivation, with its declared shape."""
    records = ledger["records"]
    population = flatten(ledger)
    n = len(population)
    n_defect = len(records["defect"])
    n_review = sum(len(records[name]) for name in REVIEW_ARRAYS)
    punch_population = [
        ("punch", "punch", item)
        for name in REVIEW_ARRAYS
        for record in records[name]
        for item in record["punches"]
    ]
    p = len(punch_population)

    specs: list[dict[str, Any]] = [
        {
            "census": "S3", "shape": "partitioned", "rows": list(FAMILIES),
            "columns": ["count"], "denominator": "N", "denominator_value": n,
            "population": population,
            "cell_of": lambda a, f, r: (f, "count"),
        },
        {
            "census": "S4", "shape": "partitioned", "rows": [*ORGANS, *SURFACES],
            "columns": list(FAMILIES), "denominator": "N", "denominator_value": n,
            "population": population,
            "cell_of": lambda a, f, r: (bucket(r), f),
        },
    ]
    for axis, ladder in LADDERS.items():
        specs.append({
            "census": f"S5[{axis}]", "shape": "replicated", "rows": list(ladder),
            "columns": ["source_asserted", "adjudicated"],
            "denominator": "N", "denominator_value": n,
            "population": population,
            "cells_of": (lambda axis_name: lambda a, f, r: [
                (r["states"][axis_name]["source_asserted_value"], "source_asserted"),
                (r["states"][axis_name]["adjudicated_value"], "adjudicated"),
            ])(axis),
        })
    specs.append({
        "census": "S6", "shape": "partitioned", "rows": list(TIERS),
        "columns": list(FAMILIES), "denominator": "N", "denominator_value": n,
        "population": population,
        "cell_of": lambda a, f, r: (r["evidence_tier"], f),
    })
    specs.append({
        "census": "S7.defect_fix_state", "shape": "partitioned", "rows": list(FIX_STATES),
        "columns": ["count"], "denominator": "N_defect", "denominator_value": n_defect,
        "population": [("defect", "defect", r) for r in records["defect"]],
        "cell_of": lambda a, f, r: (r["fix_status"]["state"], "count"),
    })
    specs.append({
        "census": "S7.review_verdict", "shape": "partitioned", "rows": list(VERDICTS),
        "columns": ["count"], "denominator": "N_review", "denominator_value": n_review,
        "population": [(name, "review", r) for name in REVIEW_ARRAYS for r in records[name]],
        "cell_of": lambda a, f, r: (r["verdict"], "count"),
    })
    specs.append({
        "census": "S7.punch_status", "shape": "partitioned", "rows": list(PUNCH_STATES),
        "columns": ["count"], "denominator": "P", "denominator_value": p,
        "population": punch_population,
        "cell_of": lambda a, f, r: (r["status"], "count"),
    })
    return specs


def measure_censuses(ledger: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    """Build every census as a matrix and test it CELL BY CELL."""
    report: dict[str, Any] = {"censuses": [], "cells_checked": 0}
    for spec in census_specs(ledger):
        name = spec["census"]
        rows, columns = spec["rows"], spec["columns"]
        cell_of = spec.get("cell_of")
        cells_of = spec.get("cells_of")
        matrix, assignments = build_matrix(spec["population"], rows, columns, cell_of, cells_of)
        d = spec["denominator_value"]
        c = len(columns)

        # 1. every cell against an independent recount
        cells = 0
        for row in rows:
            for column in columns:
                observed = matrix[row][column]
                expected = recount_cell(spec["population"], row, column, cell_of, cells_of)
                cells += 1
                if observed != expected:
                    failures.append(f"{name}: cell [{row}][{column}] = {observed}, recount says {expected}")
        report["cells_checked"] += cells

        # 2. per-column totals and the grand total, under the DECLARED shape
        column_totals = {column: sum(matrix[row][column] for row in rows) for column in columns}
        grand = sum(column_totals.values())
        if spec["shape"] == "replicated":
            expected_columns = {column: d for column in columns}
            expected_grand = c * d
        else:
            classes: dict[str, int] = {column: 0 for column in columns}
            for _, column in assignments:
                classes[column] += 1
            expected_columns = classes
            expected_grand = d
            if sum(classes.values()) != d:
                failures.append(f"{name}: partition classes sum to {sum(classes.values())}, not D={d}")
        for column, expected in expected_columns.items():
            if column_totals[column] != expected:
                failures.append(f"{name}: column {column} totals {column_totals[column]}, expected {expected}")
        if grand != expected_grand:
            failures.append(f"{name}: grand total {grand}, expected {expected_grand}")

        # 3. each record lands in exactly the number of cells its shape allows
        units = len(spec["population"])
        expected_assignments = units * (c if spec["shape"] == "replicated" else 1)
        if len(assignments) != expected_assignments:
            failures.append(
                f"{name}: {len(assignments)} cell assignments for {units} units under "
                f"shape {spec['shape']}, expected {expected_assignments}"
            )

        report["censuses"].append({
            "census": name, "shape": spec["shape"], "columns": c,
            "denominator": spec["denominator"], "denominator_value": d,
            "rows": len(rows), "cells": cells,
            "column_totals": column_totals, "grand_total": grand,
            "expected_grand_total": expected_grand,
            "v2_1_formula": c * d,
            "v2_1_formula_holds": grand == c * d,
            "matrix": matrix,
        })
    return report


def census_mutants(ledger: dict[str, Any], report: dict[str, Any], failures: list[str]) -> list[dict[str, Any]]:
    """MR-F2-*: the v2 rule fails, the v2.1 rule fails, and a collapsed scalar is blind."""
    by_name = {entry["census"]: entry for entry in report["censuses"]}
    results: list[dict[str, Any]] = []
    n = by_name["S3"]["denominator_value"]

    # MR-F2-a: the v2 rule, "the sum of all printed cells equals N", on a
    # two-column REPLICATED table.  It must be FALSE.
    s5 = by_name["S5[demonstrated]"]
    results.append({
        "fixture": "MR-F2-a",
        "description": f"v2 rule 'sum of all S5 cells == N' on the N={n} population",
        "observed": s5["grand_total"], "rule_expected": n,
        "rule_holds": s5["grand_total"] == n,
        "corrected_expected": 2 * n,
        "corrected_holds": s5["grand_total"] == 2 * n,
    })
    if s5["grand_total"] == n:
        failures.append("MR-F2-a: the v2 S5 rule did not fail; the population is degenerate")
    if s5["grand_total"] != 2 * n:
        failures.append(f"MR-F2-a: replicated identity broken: {s5['grand_total']} != 2N")

    # MR-F2-b: the v2.1 rule, "a c-column census totals c*N", on a five-column
    # PARTITIONED table.  It must be FALSE -- this is the finding.
    for name in ("S4", "S6"):
        entry = by_name[name]
        results.append({
            "fixture": "MR-F2-b",
            "description": f"v2.1 rule '{name} totals c*N' with c={entry['columns']}, N={n}",
            "observed": entry["grand_total"], "rule_expected": entry["v2_1_formula"],
            "rule_holds": entry["v2_1_formula_holds"],
            "corrected_expected": n, "corrected_holds": entry["grand_total"] == n,
        })
        if entry["v2_1_formula_holds"]:
            failures.append(f"MR-F2-b: the v2.1 rule did not fail on {name}; it should predict {entry['v2_1_formula']}")
        if entry["grand_total"] != n:
            failures.append(f"MR-F2-b: partitioned identity broken on {name}: {entry['grand_total']} != N")

    # MR-F2-c: a census that MISFILES one record into the wrong family column.
    # The collapsed scalar the v2.1 probe checked is BLIND to it; the matrix
    # test is not.  This is the mechanical form of "the v2.1 probe never tested
    # the specified table".
    misfiled = copy.deepcopy(by_name["S4"]["matrix"])
    moved = None
    for row, cells in misfiled.items():
        for column, value in cells.items():
            if value and moved is None:
                other = next(c for c in cells if c != column)
                cells[column] = value - 1
                cells[other] += 1
                moved = (row, column, other)
    scalar = sum(sum(cells.values()) for cells in misfiled.values())
    true_columns = by_name["S4"]["column_totals"]
    misfiled_columns = {column: sum(misfiled[row][column] for row in misfiled) for column in true_columns}
    detected = misfiled_columns != true_columns
    results.append({
        "fixture": "MR-F2-c",
        "description": f"S4 with one record misfiled from {moved[1]} to {moved[2]} in row {moved[0]}",
        "collapsed_scalar": scalar, "collapsed_scalar_blind": scalar == n,
        "matrix_test_detects": detected,
    })
    if scalar != n:
        failures.append("MR-F2-c: the misfile changed the collapsed scalar; it is not a pure misfile")
    if not detected:
        failures.append("MR-F2-c: the per-column test did not detect a misfiled record")

    # MR-F2-d: a census that silently DROPS one record must break the identity
    # under both shapes.
    lossy = copy.deepcopy(by_name["S4"]["matrix"])
    dropped = False
    for cells in lossy.values():
        for column, value in cells.items():
            if value and not dropped:
                cells[column] = value - 1
                dropped = True
    lossy_total = sum(sum(cells.values()) for cells in lossy.values())
    results.append({
        "fixture": "MR-F2-d",
        "description": "an S4 census that silently omits one record",
        "observed": lossy_total, "corrected_expected": n,
        "identity_holds": lossy_total == n,
    })
    if lossy_total == n:
        failures.append("MR-F2-d: dropping a record did not break the S4 identity")
    return results


def check_declared_identities(schema: dict[str, Any], report: dict[str, Any], failures: list[str]) -> int:
    """Schema, repair document and computed census must state ONE identity."""
    declared = {entry["census"]: entry for entry in schema["x-census-identities"]["censuses"]}
    computed = {entry["census"]: entry for entry in report["censuses"]}
    if set(declared) != set(computed):
        failures.append(
            f"schema declares censuses {sorted(declared)} but the probe computes {sorted(computed)}"
        )
    for name, entry in declared.items():
        got = computed.get(name)
        if got is None:
            continue
        if entry["shape"] != got["shape"]:
            failures.append(f"{name}: schema shape {entry['shape']!r} != computed {got['shape']!r}")
        if entry["columns"] != got["columns"]:
            failures.append(f"{name}: schema columns {entry['columns']} != computed {got['columns']}")
        if entry["denominator"] != got["denominator"]:
            failures.append(f"{name}: schema denominator {entry['denominator']} != computed {got['denominator']}")
        if len(entry["rows"]) != got["rows"]:
            failures.append(f"{name}: schema declares {len(entry['rows'])} rows, probe computed {got['rows']}")
        if sorted(entry["column_labels"]) != sorted(got["column_totals"]):
            failures.append(f"{name}: schema column labels {entry['column_labels']} != computed {sorted(got['column_totals'])}")

    if not DOC_PATH.exists():
        failures.append("EVIDENCE_LEDGER_V2_2_REPAIR.md does not exist")
        return 0
    text = DOC_PATH.read_text(encoding="utf-8")
    block = re.search(r"<!-- MACHINE-CENSUS-IDENTITY\n(.*?)\n-->", text, re.S)
    if not block:
        failures.append("EVIDENCE_LEDGER_V2_2_REPAIR.md has no MACHINE-CENSUS-IDENTITY block")
        return 0
    seen: set[str] = set()
    for line in block.group(1).splitlines():
        line = line.strip()
        if not line:
            continue
        match = re.fullmatch(
            r"(\S+) shape=(replicated|partitioned) columns=(\d+) denominator=(\S+) grand_total=(\S+)", line
        )
        if not match:
            failures.append(f"malformed MACHINE-CENSUS-IDENTITY line: {line!r}")
            continue
        name, shape, columns, denominator, grand = match.groups()
        seen.add(name)
        entry = declared.get(name)
        got = computed.get(name)
        if entry is None or got is None:
            failures.append(f"MACHINE-CENSUS-IDENTITY names census {name} which is not declared/computed")
            continue
        if shape != entry["shape"]:
            failures.append(f"{name}: document shape {shape!r} != schema {entry['shape']!r}")
        if int(columns) != entry["columns"]:
            failures.append(f"{name}: document columns {columns} != schema {entry['columns']}")
        if denominator != entry["denominator"]:
            failures.append(f"{name}: document denominator {denominator} != schema {entry['denominator']}")
        expected_grand = (
            f"{entry['columns']}{entry['denominator']}" if shape == "replicated" and entry["columns"] > 1
            else entry["denominator"]
        )
        if grand != expected_grand:
            failures.append(f"{name}: document grand_total {grand!r} != derived {expected_grand!r}")
        numeric = got["denominator_value"] * (entry["columns"] if shape == "replicated" else 1)
        if got["grand_total"] != numeric:
            failures.append(f"{name}: computed grand total {got['grand_total']} != {numeric}")
    missing = sorted(set(declared) - seen)
    if missing:
        failures.append(f"censuses declared by the schema but absent from the document block: {missing}")
    return len(seen)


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


def check_family_partition(schema: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    """FIVE families in SEVEN arrays: the partition must not become a sixth family."""
    arrays = schema["properties"]["records"]["properties"]
    if list(arrays) != list(ARRAYS):
        failures.append(f"storage arrays {list(arrays)} != {list(ARRAYS)}")
    if schema["properties"]["records"]["required"] != list(ARRAYS):
        failures.append("records.required does not list every storage array")

    types = {name: arrays[name]["items"]["properties"]["record_type"]["const"] for name in ARRAYS}
    patterns = {name: arrays[name]["items"]["properties"]["record_id"]["pattern"] for name in ARRAYS}
    if sorted(set(types.values())) != sorted(FAMILIES):
        failures.append(f"record_type consts {sorted(set(types.values()))} != the five families")
    if len(set(patterns.values())) != len(FAMILIES):
        failures.append(f"{len(set(patterns.values()))} distinct record_id patterns for {len(FAMILIES)} families")
    for name in REVIEW_ARRAYS:
        if types[name] != "review":
            failures.append(f"{name} declares record_type {types[name]!r}, not 'review'")
        if patterns[name] != patterns["review_pass"]:
            failures.append(f"{name} does not share the review record_id space")
        verdict = arrays[name]["items"]["properties"]["verdict"]
        if verdict.get("const") != ARRAY_VERDICT[name]:
            failures.append(f"{name}.verdict is not const {ARRAY_VERDICT[name]!r}")

    # the three review arrays must differ ONLY where the partition says they do
    allowed = {"#/description", "#/items/properties/verdict", "#/items/properties/punches"}
    reference = arrays["review_pass"]
    for name in REVIEW_ARRAYS[1:]:
        for pointer in diff_pointers(reference, arrays[name]):
            bare = pointer.split(" ")[0]
            if not any(bare == item or bare.startswith(item + "/") for item in allowed):
                failures.append(f"review arrays diverge outside the partition at {pointer} ({name})")

    # the PASS array cannot represent an open or unknown punch
    status = arrays["review_pass"]["items"]["properties"]["punches"]["items"]["properties"]["status"]
    if status.get("const") != "closed":
        failures.append("review_pass punch status is not const 'closed'")
    if arrays["review_pass_with_punches"]["items"]["properties"]["punches"].get("minItems") != 1:
        failures.append("review_pass_with_punches does not require at least one punch")
    if "minItems" in arrays["review_fatal"]["items"]["properties"]["punches"]:
        failures.append("review_fatal carries minItems, which makes LO-7's retraction branch unrepresentable")
    return {"arrays": len(ARRAYS), "families": len(set(types.values())),
            "id_spaces": len(set(patterns.values()))}


def check_integration_points(schema: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    arrays = schema["properties"]["records"]["properties"]
    blocks = {
        name: arrays[name]["items"]["properties"]["intended_integration_point"]
        for name in ARRAYS
    }
    mechanism = blocks["mechanism"]
    control_plane = [(name, block) for name, block in blocks.items() if name != "mechanism"]
    reference = control_plane[0][1]
    for name, block in control_plane[1:]:
        if block != reference:
            failures.append(f"{name} integration point differs from the other control-plane arrays")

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
    if "target_justification" not in reference["required"]:
        failures.append("control-plane integration point does not require target_justification")

    stream = (arrays["mechanism"]["items"]["properties"]["deterministic_controls"]
              ["items"]["properties"]["stream_key"]["properties"]["organ"]["enum"])
    if stream != list(ORGANS):
        failures.append(f"deterministic control stream_key.organ is not the 18 organs: {stream}")
    return {
        "mechanism_targets": len(targets),
        "control_plane_targets": len(cp_targets),
        "control_plane_blocks_identical": True,
    }


def check_token_survivals(schema: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    """SC-R6-a / SC-R6-b: the NARROW claim, checked instead of asserted."""
    body = {key: value for key, value in schema.items() if not key.startswith("x-")}
    found = sorted(set(walk_for_bare_tokens(body, "#")))
    declared = sorted({entry["pointer"] for entry in schema["x-token-survivals"]["survivals"]})
    survivals_ok = found == declared
    if not survivals_ok:
        failures.append(
            f"bare NONE/none occurrences {found} != x-token-survivals {declared}"
        )

    binding_ok = True
    checked = 0
    for entry in schema["x-binding-positions"]["positions"]:
        pointer = entry["pointer"]
        pointers = (
            [pointer.replace("<control-plane family>", name) for name in CONTROL_PLANE_ARRAYS]
            if "<control-plane family>" in pointer else [pointer]
        )
        for concrete in pointers:
            try:
                node = resolve_pointer(schema, concrete)
            except (KeyError, TypeError):
                failures.append(f"x-binding-positions names {concrete} which does not resolve")
                binding_ok = False
                continue
            checked += 1
            hits = walk_for_bare_tokens(node, concrete)
            if hits:
                failures.append(f"binding position {concrete} admits a bare NONE/none token")
                binding_ok = False
            if concrete in declared:
                failures.append(f"{concrete} is declared BOTH a binding position and a token survival")
                binding_ok = False
    return {"found": found, "declared": declared, "survivals_ok": survivals_ok,
            "binding_positions_checked": checked, "binding_ok": binding_ok}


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


def diff_pointers(a: Any, b: Any, path: str = "#") -> list[str]:
    """Leaf-level structural diff, used twice: v2.1 -> v2.2, and review array drift."""
    out: list[str] = []
    if isinstance(a, dict) and isinstance(b, dict):
        for key in sorted(set(a) | set(b)):
            if key not in a:
                out.append(f"{path}/{key} [added]")
            elif key not in b:
                out.append(f"{path}/{key} [removed]")
            else:
                out.extend(diff_pointers(a[key], b[key], f"{path}/{key}"))
    elif a != b:
        out.append(f"{path} [changed]")
    return out


DECLARED_CHANGE_PREFIXES = (
    "#/$id", "#/title", "#/description",
    "#/properties/schema_version/const",
    "#/properties/records/description",
    "#/properties/records/required",
    "#/properties/records/properties/review",
    "#/properties/records/properties/review_pass",
    "#/properties/records/properties/review_pass_with_punches",
    "#/properties/records/properties/review_fatal",
    "#/x-supersedes", "#/x-repairs", "#/x-validator-contract",
    "#/x-validator-obligations", "#/x-referenced-paths",
    "#/x-family-partition", "#/x-binding-positions",
    "#/x-token-survivals", "#/x-census-identities",
)
RECEIPT_CHANGE = re.compile(
    r"^#/properties/records/properties/(mechanism|negative|retraction|defect)"
    r"/items/properties/import_receipt(/|$)"
)


def check_version_diff(v21: dict[str, Any], v22: dict[str, Any], failures: list[str]) -> dict[str, Any]:
    """"Only the changes the review requires", as a computation."""
    pointers = diff_pointers(v21, v22)
    unexpected: list[str] = []
    for pointer in pointers:
        bare = pointer.split(" ")[0]
        if RECEIPT_CHANGE.match(bare):
            continue
        if any(bare == prefix or bare.startswith(prefix + "/") for prefix in DECLARED_CHANGE_PREFIXES):
            continue
        unexpected.append(pointer)
    if unexpected:
        failures.append(f"v2.1 -> v2.2 changed {len(unexpected)} undeclared places: {unexpected[:8]}")
    return {"total": len(pointers), "unexpected": unexpected}


def check_repair_table(schema: dict[str, Any], observed: dict[str, str], failures: list[str]) -> dict[str, Any]:
    """Every repair the schema declares must have a fixture that behaved as declared."""
    repairs = {key: value for key, value in schema["x-repairs"].items() if key != "note"}
    declared_ids: set[str] = set()
    expected_outcome = {
        "MR-": "rejected",
        "V2W-": "v2_accepted_v2_2_rejected",
        "V21W-": "v2_1_accepted_v2_2_rejected",
        "OA-": "accepted",
        "SC-": "verified",
    }
    for repair_id, entry in repairs.items():
        for field in ("finding", "kind", "change", "probe_mutant_ids"):
            if field not in entry:
                failures.append(f"x-repairs.{repair_id} lacks {field}")
        for fixture in entry.get("probe_mutant_ids", []):
            declared_ids.add(fixture)
            if fixture not in observed:
                failures.append(f"x-repairs.{repair_id} names fixture {fixture} which the probe does not run")
                continue
            prefix = next((p for p in expected_outcome if fixture.startswith(p)), None)
            if prefix is None:
                failures.append(f"fixture {fixture} has no recognised prefix")
                continue
            if observed[fixture] != expected_outcome[prefix]:
                failures.append(
                    f"fixture {fixture} is {observed[fixture]}, expected {expected_outcome[prefix]}"
                )
        obligation = entry.get("obligation_id")
        if obligation is not None:
            open_ids = [item.split()[0] for item in schema["x-validator-obligations"]["open"]]
            if obligation not in open_ids:
                failures.append(f"x-repairs.{repair_id} cites obligation {obligation} which is not open")
    undeclared = sorted(
        fixture for fixture in observed
        if fixture.startswith(("MR-F", "MR-E", "MR-R", "V2W-", "V21W-", "OA-E", "OA-R", "SC-"))
        and fixture not in declared_ids
    )
    if undeclared:
        failures.append(f"probe fixtures not declared by x-repairs: {undeclared}")

    # Every OPEN obligation must have at least one fixture pointing at it,
    # EXCEPT the five that are properties of code rather than of an instance --
    # LO-1 (no validator is wired), LO-11 (no consumer may conjoin the axes),
    # LO-12 (the renderer's totality, measured in section [I] instead), LO-13
    # (migration of rig.py and render_status.py) and LO-15 (a guard test on the
    # schema's own property set).  No ledger instance can exhibit or fail them.
    open_ids = [item.split()[0] for item in schema["x-validator-obligations"]["open"]]
    mapped = {obligation for _, obligation, _, _ in must_accept_but_wrong_cases()}
    unmapped = sorted(set(open_ids) - mapped - {"LO-1", "LO-11", "LO-12", "LO-13", "LO-15"})
    if unmapped:
        failures.append(f"open obligations with no fixture: {unmapped}")
    return {"repairs": sorted(repairs), "declared_fixtures": len(declared_ids),
            "open_obligations": len(open_ids)}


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
            failures.append("EVIDENCE_LEDGER_V2_2_REPAIR.md has no MACHINE-PATH-LIST block")
    else:
        failures.append("EVIDENCE_LEDGER_V2_2_REPAIR.md does not exist")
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
        failures.append(f"paths appear in the v2.2 files but are not declared: {undeclared}")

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
    v21_schema = load_json_strict(V21_SCHEMA_PATH)
    foundationctl = load_module(FOUNDATIONCTL_PATH, "foundationctl_probe")
    schema_errors = foundationctl.schema_errors
    v2_probe = load_module(V2_PROBE_PATH, "design_probe_ledger_v2_probe")
    v21_probe = load_module(V21_PROBE_PATH, "design_probe_ledger_v2_1_probe")
    body = {key: value for key, value in schema.items() if not key.startswith("x-")}
    v2_body = {key: value for key, value in v2_schema.items() if not key.startswith("x-")}
    v21_body = {key: value for key, value in v21_schema.items() if not key.startswith("x-")}
    observed: dict[str, str] = {}

    print("=" * 78)
    print("EVIDENCE-LEDGER v2.2 REPAIR PROBE (design-time only; writes nothing)")
    print("v2 and v2.1 are read but never written; both remain reviewed FATAL boundaries.")
    print("=" * 78)

    print("\n[A] validator-subset conformance (v2/v2.1 property, re-measured)")
    keywords = check_keywords(schema, failures)
    print(f"    keywords used                : {keywords['used']}")
    print(f"    enforced by primary validator: {keywords['enforced_by_primary']}")
    print(f"    IGNORED by primary validator : {keywords['ignored_by_primary']}")
    print(f"    forbidden keywords present   : {keywords['forbidden_present'] or 'none'}")

    print("\n[B] shared-shape invariants (v2/v2.1 property, re-measured)")
    counts = check_shared_blocks(schema, failures)
    print(f"    provenance blocks (all structurally identical): {counts.get('provenance_total')}")
    for name in ("credit", "states", "import_receipt"):
        print(f"    {name} blocks (all structurally identical)   : {counts.get(name)}")
    points = check_integration_points(schema, failures)
    print(f"    mechanism integration targets : {points['mechanism_targets']} (organs only)")
    print(f"    control-plane targets         : {points['control_plane_targets']} (organs + 3 named surfaces)")

    print("\n[C] five families, seven arrays (R4) and three-state orthogonality")
    partition = check_family_partition(schema, failures)
    print(f"    storage arrays                : {partition['arrays']}")
    print(f"    record families (record_type) : {partition['families']}")
    print(f"    record_id spaces              : {partition['id_spaces']}")
    tokens = check_state_orthogonality(schema, failures)
    print("    axes: demonstrated / independently_validated / integrated")
    print(f"    pairwise-distinct ladder tokens: {len(tokens)} -> {tokens}")

    print("\n[C2] token survivals -- the NARROW claim of R6, checked position by position")
    survivals = check_token_survivals(schema, failures)
    observed["SC-R6-a"] = "verified" if survivals["survivals_ok"] else "failed"
    observed["SC-R6-b"] = "verified" if survivals["binding_ok"] else "failed"
    print(f"    SC-R6-a  bare NONE/none in the schema body : {len(survivals['found'])} occurrence(s)")
    for pointer in survivals["found"]:
        print(f"             {pointer}")
    print(f"             declared in x-token-survivals      : {'EXACT MATCH' if survivals['survivals_ok'] else 'MISMATCH'}")
    print(f"    SC-R6-b  binding positions checked         : {survivals['binding_positions_checked']}"
          f" -> {'none admits NONE/none' if survivals['binding_ok'] else 'A BINDING POSITION ADMITS ONE'}")

    print("\n[D] structural diff v2.1 -> v2.2 (only the changes the review requires)")
    diff = check_version_diff(v21_schema, schema, failures)
    print(f"    leaf differences            : {diff['total']}")
    print(f"    outside the declared change set: {len(diff['unexpected'])}")

    print("\n[E] the empty, populated and census v2.2 instances under the primary validator")
    empty_errors = schema_errors(EMPTY_LEDGER, body, "empty_v2_2")
    print(f"    normative empty instance errors        : {empty_errors or 'none'}")
    if empty_errors:
        failures.append(f"the normative empty v2.2 instance does not validate: {empty_errors}")
    populated_errors = schema_errors(populated_probe_ledger(), body, "probe_v2_2")
    print(f"    fully populated synthetic probe errors : {populated_errors or 'none'}")
    if populated_errors:
        failures.append(f"the synthetic control instance does not validate: {populated_errors}")
    census_errors = schema_errors(census_population(), body, "census_v2_2")
    print(f"    N=9 census population errors           : {census_errors or 'none'}")
    if census_errors:
        failures.append(f"the census population does not validate: {census_errors}")
    substance = lo25_substance_digests_recompute(populated_probe_ledger())
    print(f"    record_substance_sha256 re-derives for every record: {'yes' if not substance else substance}")
    if substance:
        failures.append(f"the probe's own substance digests do not re-derive: {substance}")

    print("\n[F] MECHANICALLY ENFORCED - mutants v2.2 rejects")
    rejected = 0
    for fixture, guarantee, description, mutant in must_reject_cases():
        errors = schema_errors(mutant, body, "mutant")
        observed[fixture] = "rejected" if errors else "accepted"
        mark = "REJECTED" if errors else "*** ACCEPTED (repair overclaims) ***"
        print(f"    {fixture:9} [{guarantee:22}] {description:62} {mark}")
        if errors:
            rejected += 1
        else:
            failures.append(f"mutant not rejected: {fixture} {description}")

    print("\n[G] CROSS-VERSION WITNESSES - accepted by v2, rejected by v2.2")
    witnesses = 0
    for fixture, repair_id, expected, ledger in v2_witness_cases(v2_probe):
        under_v2 = schema_errors(ledger, v2_body, "v2")
        under_v22 = schema_errors(ledger, body, "v2_2")
        hit = any(expected in error for error in under_v22)
        if not under_v2 and under_v22 and hit:
            observed[fixture] = "v2_accepted_v2_2_rejected"
            witnesses += 1
            mark = "v2 ACCEPTED -> v2.2 REJECTED"
        else:
            observed[fixture] = "inconclusive"
            mark = "*** INCONCLUSIVE ***"
            if under_v2:
                failures.append(f"{fixture}: the v2 schema did not accept its own object: {under_v2[:2]}")
            elif not under_v22:
                failures.append(f"{fixture}: v2.2 accepted the object v2 accepted")
            else:
                failures.append(f"{fixture}: v2.2 rejected it but not for {expected!r}: {under_v22[:3]}")
        print(f"    {fixture:9} [{repair_id:32}] on {expected:52} {mark}")

    print("\n[G2] CROSS-VERSION WITNESSES - accepted by v2.1, rejected by v2.2 after faithful translation")
    for fixture, repair_id, expected, v21_object, translated in v21_witness_cases(v21_probe):
        under_v21 = schema_errors(v21_object, v21_body, "v2_1")
        under_v22 = schema_errors(translated, body, "v2_2")
        hit = any(expected in error for error in under_v22)
        if not under_v21 and under_v22 and hit:
            observed[fixture] = "v2_1_accepted_v2_2_rejected"
            witnesses += 1
            mark = "v2.1 ACCEPTED -> v2.2 REJECTED"
        else:
            observed[fixture] = "inconclusive"
            mark = "*** INCONCLUSIVE ***"
            if under_v21:
                failures.append(f"{fixture}: the v2.1 schema did not accept its own object: {under_v21[:2]}")
            elif not under_v22:
                failures.append(f"{fixture}: v2.2 accepted the translation of an object v2.1 accepted")
            else:
                failures.append(f"{fixture}: v2.2 rejected it but not for {expected!r}: {under_v22[:3]}")
        print(f"    {fixture:10} [{repair_id:32}] on {expected:52} {mark}")

    print("\n[H] NOT ENFORCED - objects v2.2 accepts (each needs a checker)")
    accepted = 0
    for fixture, obligation, description, mutant in must_accept_but_wrong_cases():
        errors = schema_errors(mutant, body, "mutant")
        observed[fixture] = "accepted" if not errors else "rejected"
        mark = "ACCEPTED" if not errors else "*** REJECTED (obligation may be overstated) ***"
        predicate = REFERENCE_PREDICATES.get(obligation)
        note = ""
        if predicate is not None:
            hits = predicate(mutant)
            clean = predicate(populated_probe_ledger()) if obligation != "LO-25" else []
            note = f"  reference predicate: {len(hits)} violation(s)"
            if not hits:
                failures.append(f"{fixture}: the {obligation} reference predicate did not flag it")
            if clean:
                failures.append(f"{fixture}: the {obligation} reference predicate false-positives on the clean population: {clean}")
        print(f"    {fixture:11} [{obligation:5}] {description:64} {mark}{note}")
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

    print("\n[I] THE CENSUS AS REAL MATRICES (finding R-CENSUS)")
    population = census_population()
    report = measure_censuses(population, failures)
    print(f"    population: N = {len(flatten(population))} records; "
          f"{report['cells_checked']} cells checked against an independent recount")
    print(f"    {'census':28} {'shape':12} {'cols':>4} {'D':>10} {'grand':>6} {'expect':>7} {'c*D':>5}  per-column totals")
    for entry in report["censuses"]:
        totals = ",".join(f"{k}={v}" for k, v in entry["column_totals"].items())
        print(f"    {entry['census']:28} {entry['shape']:12} {entry['columns']:>4} "
              f"{entry['denominator']+'='+str(entry['denominator_value']):>10} "
              f"{entry['grand_total']:>6} {entry['expected_grand_total']:>7} {entry['v2_1_formula']:>5}  {totals}")
    for result in census_mutants(population, report, failures):
        observed.setdefault(result["fixture"], "rejected")
        if result["fixture"] == "MR-F2-c":
            print(f"    MR-F2-c  {result['description']}")
            print(f"             collapsed scalar {result['collapsed_scalar']} -> the v2.1 probe's test "
                  f"{'PASSES (blind)' if result['collapsed_scalar_blind'] else 'fails'}; "
                  f"matrix test {'DETECTS it' if result['matrix_test_detects'] else 'MISSES it'}")
        elif result["fixture"] == "MR-F2-d":
            print(f"    MR-F2-d  {result['description']}: total {result['observed']} vs "
                  f"{result['corrected_expected']} -> identity "
                  f"{'HOLDS (bad)' if result['identity_holds'] else 'BROKEN as required'}")
        else:
            print(f"    {result['fixture']}  {result['description']}: observed {result['observed']}, "
                  f"rule predicted {result['rule_expected']} -> rule "
                  f"{'HOLDS (bad)' if result['rule_holds'] else 'FALSIFIED'}; corrected identity "
                  f"{'holds' if result['corrected_holds'] else 'BROKEN'}")
    identities = check_declared_identities(schema, report, failures)
    print(f"    schema, repair document and probe agree on {identities} census identities")

    print("\n[J] repair table / fixture registry agreement")
    table = check_repair_table(schema, observed, failures)
    print(f"    repairs declared in x-repairs : {table['repairs']}")
    print(f"    fixtures named by x-repairs   : {table['declared_fixtures']} (all present and as declared)")
    print(f"    open obligations              : {table['open_obligations']}")

    print("\n[K] design-time cross-document measurements")
    cross = check_cross_document(schema, failures)
    print(f"    registry root/component pairs : {cross['registry_pairs']}")
    print(f"    schema root_component_id enum : {cross['schema_pairs']}  (equal)")
    print(f"    architecture organs           : {cross['architecture_organs']} (equal to the target enum)")
    print(f"    architecture digest matches   : {cross['architecture_sha256_matches']} "
          f"/ bytes {cross['architecture_bytes_matches']}")
    print(f"    registry digest matches       : {cross['registry_binding_sha256_matches']} "
          f"/ bytes {cross['registry_binding_bytes_matches']}")
    print(f"    architecture block == mechanisms.json: {cross['architecture_block_matches_mechanisms_json']}")

    print("\n[L] referenced-path resolution")
    paths = check_paths(schema, failures)
    print(f"    declared paths            : {paths['declared_count']}")
    print(f"    resolved to a real file   : {paths['resolved_count']}")
    print(f"    scanned from the v2.2 files: {len(paths['scanned_real'])}")
    print(f"    synthetic paths asserted absent: {paths['synthetic_asserted_absent']}")
    for name in paths["declared"]:
        print(f"      OK  {name}")

    print("\n" + "=" * 78)
    print("SUMMARY")
    print(f"  mutants REJECTED by v2.2              : {rejected}")
    print(f"  cross-version witnesses (v2 and v2.1) : {witnesses}")
    print(f"  objects ACCEPTED and mapped to an obligation: {accepted}")
    print(f"  census cells checked cell-by-cell     : {report['cells_checked']}")
    print(f"  census identities agreed three ways   : {identities}")
    print(f"  declared paths resolved               : {paths['resolved_count']}/{paths['declared_count']}")
    print(f"  records imported by this probe        : 0.  This probe writes no file.")
    if failures:
        print(f"\nPROBE FAIL ({len(failures)})")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("\nPROBE PASS: every repair had a fixture that behaved as declared, every property")
    print("that passed under v2 or v2.1 still holds, every unenforced case is mapped to a")
    print("named obligation, every census was tested as a real matrix, and every declared")
    print("path resolved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
